"""Pong.

The hello world of game programming. Everything here shows up again in every
game you'll ever write: a loop that runs forever, input read each frame, state
updated by how much time has passed, and the whole scene redrawn from scratch.

Run it:

    python pong.py

W/S or the arrow keys move your paddle. First to 7 wins. R restarts, Esc quits.
"""

import math
import random
import sys

import pygame

# ---------------------------------------------------------------------------
# Configuration
#
# Constants live at the top so you can tune the game without hunting through
# the code. Change these. Making the ball absurdly fast teaches you more about
# collision detection than reading about it will.
# ---------------------------------------------------------------------------

WINDOW_WIDTH = 900
WINDOW_HEIGHT = 600
FPS = 60

PADDLE_WIDTH = 14
PADDLE_HEIGHT = 100
PADDLE_SPEED = 480  # pixels per second
PADDLE_INSET = 40  # distance from the side wall

BALL_SIZE = 14
BALL_START_SPEED = 380
BALL_SPEEDUP = 1.05  # multiplier applied on every paddle hit
BALL_MAX_SPEED = 900
MAX_BOUNCE_ANGLE = 55  # degrees away from horizontal

OPPONENT_SPEED = 400  # slower than yours, so the game is winnable
OPPONENT_DEADZONE = 10  # stops the AI paddle jittering when already lined up

SERVE_DELAY = 0.8  # seconds of pause before each serve
WINNING_SCORE = 7

BACKGROUND = (18, 18, 22)
FOREGROUND = (235, 235, 240)
DIM = (70, 70, 80)


class Paddle:
    def __init__(self, x, speed=PADDLE_SPEED):
        self.speed = speed

        # A Rect can only hold whole numbers. At 60 frames per second a paddle
        # moves a fractional number of pixels per frame, and rounding that away
        # every frame would make movement drift and stutter. So the real
        # position lives here as a float and the Rect is derived from it.
        self.y = WINDOW_HEIGHT / 2

        self.rect = pygame.Rect(0, 0, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.rect.center = (x, round(self.y))

    def move(self, direction, dt):
        """Move up (-1), down (+1), or not at all (0), scaled by elapsed time."""
        self.y += direction * self.speed * dt

        half = PADDLE_HEIGHT / 2
        self.y = max(half, min(WINDOW_HEIGHT - half, self.y))

        self.rect.centery = round(self.y)

    def draw(self, surface):
        pygame.draw.rect(surface, FOREGROUND, self.rect, border_radius=4)


class Ball:
    def __init__(self):
        self.pos = pygame.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)
        self.velocity = pygame.Vector2()
        self.rect = pygame.Rect(0, 0, BALL_SIZE, BALL_SIZE)
        self.serve(random.choice((-1, 1)))

    @property
    def speed(self):
        return self.velocity.length()

    def serve(self, direction):
        """Reset to the centre and launch. direction is -1 for left, +1 for right."""
        self.pos = pygame.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)

        angle = math.radians(random.uniform(-25, 25))
        self.velocity = pygame.Vector2(
            direction * BALL_START_SPEED * math.cos(angle),
            BALL_START_SPEED * math.sin(angle),
        )

        self._sync_rect()

    def _sync_rect(self):
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    def move(self, dt):
        # Multiplying by dt is what makes the game run at the same speed on a
        # 60Hz laptop and a 144Hz monitor. Without it, everything moves a fixed
        # amount per frame and a faster machine plays a faster game.
        self.pos += self.velocity * dt
        self._sync_rect()

    def bounce_off_walls(self):
        """Bounce off the top and bottom edges. Returns True if it bounced."""
        half = BALL_SIZE / 2

        if self.pos.y - half <= 0:
            self.pos.y = half
            # Forcing the sign instead of flipping it (self.velocity.y *= -1)
            # matters: if the ball ever ends up slightly inside the wall, a
            # flip would reverse it again next frame and it would vibrate in
            # place forever. This can only ever send it away from the wall.
            self.velocity.y = abs(self.velocity.y)
            self._sync_rect()
            return True

        if self.pos.y + half >= WINDOW_HEIGHT:
            self.pos.y = WINDOW_HEIGHT - half
            self.velocity.y = -abs(self.velocity.y)
            self._sync_rect()
            return True

        return False

    def bounce_off_paddle(self, paddle):
        """Bounce off a paddle if touching it. Returns True if it bounced."""
        if not self.rect.colliderect(paddle.rect):
            return False

        paddle_on_right = paddle.rect.centerx > WINDOW_WIDTH / 2
        moving_right = self.velocity.x > 0

        # Ignore the hit if the ball is already travelling away. Without this,
        # a ball that clips the edge of a paddle can register a collision on
        # consecutive frames and get stuck flipping direction inside it.
        if moving_right != paddle_on_right:
            return False

        # Where the ball struck relative to the paddle centre, from -1 at the
        # top to +1 at the bottom. This is what gives Pong its feel: hit with
        # the end of the paddle and the ball flies off at a sharp angle, hit
        # dead centre and it comes back flat. Steering the ball with paddle
        # placement is the entire skill of the game.
        offset = (self.pos.y - paddle.rect.centery) / (PADDLE_HEIGHT / 2)
        offset = max(-1.0, min(1.0, offset))

        angle = math.radians(offset * MAX_BOUNCE_ANGLE)
        speed = min(self.speed * BALL_SPEEDUP, BALL_MAX_SPEED)
        direction = -1 if paddle_on_right else 1

        self.velocity = pygame.Vector2(
            direction * speed * math.cos(angle),
            speed * math.sin(angle),
        )

        # Nudge the ball clear of the paddle so it can't collide again next frame.
        if paddle_on_right:
            self.pos.x = paddle.rect.left - BALL_SIZE / 2
        else:
            self.pos.x = paddle.rect.right + BALL_SIZE / 2

        self._sync_rect()
        return True

    def draw(self, surface):
        pygame.draw.rect(surface, FOREGROUND, self.rect, border_radius=3)


class Game:
    """Holds all the game state and the rules that change it.

    Keeping state in one object rather than scattering it through globals is
    what lets you add a pause screen or a restart later without unpicking
    everything.
    """

    def __init__(self):
        self.player = Paddle(PADDLE_INSET)
        self.opponent = Paddle(WINDOW_WIDTH - PADDLE_INSET, speed=OPPONENT_SPEED)
        self.ball = Ball()
        self.player_score = 0
        self.opponent_score = 0
        self.serve_timer = SERVE_DELAY
        self.winner = None

    def update(self, dt, keys):
        if self.winner is not None:
            return

        self._update_player(dt, keys)

        # Freeze the ball briefly after a point so the next rally doesn't start
        # before you've registered what happened.
        if self.serve_timer > 0:
            self.serve_timer -= dt
            return

        self.ball.move(dt)
        self.ball.bounce_off_walls()
        self.ball.bounce_off_paddle(self.player)
        self.ball.bounce_off_paddle(self.opponent)

        self._update_opponent(dt)
        self._check_for_score()

    def _update_player(self, dt, keys):
        direction = 0
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            direction -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            direction += 1
        self.player.move(direction, dt)

    def _update_opponent(self, dt):
        difference = self.ball.pos.y - self.opponent.rect.centery
        if abs(difference) < OPPONENT_DEADZONE:
            return
        self.opponent.move(1 if difference > 0 else -1, dt)

    def _check_for_score(self):
        if self.ball.rect.right < 0:
            self.opponent_score += 1
            self._point_scored(serve_towards=1)
        elif self.ball.rect.left > WINDOW_WIDTH:
            self.player_score += 1
            self._point_scored(serve_towards=-1)

    def _point_scored(self, serve_towards):
        self.serve_timer = SERVE_DELAY
        self.ball.serve(serve_towards)

        if self.player_score >= WINNING_SCORE:
            self.winner = "You win"
        elif self.opponent_score >= WINNING_SCORE:
            self.winner = "You lose"

    def draw(self, surface, font, small_font):
        surface.fill(BACKGROUND)
        self._draw_net(surface)

        self.player.draw(surface)
        self.opponent.draw(surface)
        self.ball.draw(surface)

        score = font.render(
            f"{self.player_score}   {self.opponent_score}", True, FOREGROUND
        )
        surface.blit(score, score.get_rect(midtop=(WINDOW_WIDTH // 2, 24)))

        if self.winner is not None:
            self._draw_banner(surface, font, small_font)

    def _draw_net(self, surface):
        for y in range(0, WINDOW_HEIGHT, 30):
            pygame.draw.rect(surface, DIM, (WINDOW_WIDTH // 2 - 2, y, 4, 16))

    def _draw_banner(self, surface, font, small_font):
        message = font.render(self.winner, True, FOREGROUND)
        prompt = small_font.render("press R to play again", True, DIM)

        centre = (WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)
        surface.blit(message, message.get_rect(center=centre))
        surface.blit(
            prompt, prompt.get_rect(center=(centre[0], centre[1] + 50))
        )


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Pong")

    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 64)
    small_font = pygame.font.Font(None, 28)

    game = Game()

    while True:
        # clock.tick caps the frame rate and returns how long the last frame
        # took in milliseconds. Divide by 1000 to get seconds, and that number
        # is what every piece of movement gets multiplied by.
        dt = clock.tick(FPS) / 1000

        # Three phases, every frame, forever: handle input, update the world,
        # draw the world. Every game engine you ever touch is a fancier version
        # of these three lines.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_r:
                    game = Game()

        game.update(dt, pygame.key.get_pressed())

        game.draw(screen, font, small_font)
        pygame.display.flip()


if __name__ == "__main__":
    main()
