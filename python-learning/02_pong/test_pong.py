"""Tests for pong.py.

Run them with:

    pytest test_pong.py

These all pass already - they're here as an example, not an exercise. Read them.

The interesting thing is that they run without ever opening a window. That's
possible because `Paddle`, `Ball` and `Game` only ever change numbers, and the
only code that touches the screen lives in the `draw` methods. Separating the
rules of a game from the drawing of it is what makes it testable, and it's a
habit worth forming now.

When you get to Snake, write tests like these before you write the game.
"""

import math

import pygame
import pytest

from pong import (
    BALL_MAX_SPEED,
    BALL_SIZE,
    BALL_SPEEDUP,
    BALL_START_SPEED,
    MAX_BOUNCE_ANGLE,
    PADDLE_HEIGHT,
    PADDLE_INSET,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    Ball,
    Game,
    Paddle,
)


class NoKeysPressed:
    """Stand-in for pygame.key.get_pressed() with nothing held down.

    Python doesn't care what type this is as long as it supports the one
    operation the code actually performs on it.
    """

    def __getitem__(self, key):
        return False


@pytest.fixture
def left_paddle():
    return Paddle(PADDLE_INSET)


@pytest.fixture
def right_paddle():
    return Paddle(WINDOW_WIDTH - PADDLE_INSET)


@pytest.fixture
def ball():
    return Ball()


class TestPaddle:
    def test_moves_down_by_speed_times_time(self, left_paddle):
        start = left_paddle.y
        left_paddle.move(1, 0.5)
        assert left_paddle.y == pytest.approx(start + left_paddle.speed * 0.5)

    def test_moves_up(self, left_paddle):
        start = left_paddle.y
        left_paddle.move(-1, 0.5)
        assert left_paddle.y == pytest.approx(start - left_paddle.speed * 0.5)

    def test_stays_put_with_no_direction(self, left_paddle):
        start = left_paddle.y
        left_paddle.move(0, 0.5)
        assert left_paddle.y == start

    def test_cannot_leave_the_top_of_the_screen(self, left_paddle):
        left_paddle.move(-1, 10)
        assert left_paddle.rect.top >= 0

    def test_cannot_leave_the_bottom_of_the_screen(self, left_paddle):
        left_paddle.move(1, 10)
        assert left_paddle.rect.bottom <= WINDOW_HEIGHT

    def test_rect_follows_the_float_position(self, left_paddle):
        left_paddle.move(1, 0.1)
        assert left_paddle.rect.centery == round(left_paddle.y)


class TestBallServe:
    def test_starts_in_the_centre(self, ball):
        ball.serve(1)
        assert ball.pos.x == pytest.approx(WINDOW_WIDTH / 2)
        assert ball.pos.y == pytest.approx(WINDOW_HEIGHT / 2)

    def test_serves_right(self, ball):
        ball.serve(1)
        assert ball.velocity.x > 0

    def test_serves_left(self, ball):
        ball.serve(-1)
        assert ball.velocity.x < 0

    def test_starts_at_the_configured_speed(self, ball):
        ball.serve(1)
        assert ball.speed == pytest.approx(BALL_START_SPEED)


class TestBallMovement:
    def test_position_advances_by_velocity_times_time(self, ball):
        ball.pos = pygame.Vector2(100, 100)
        ball.velocity = pygame.Vector2(200, -100)
        ball.move(0.5)
        assert ball.pos.x == pytest.approx(200)
        assert ball.pos.y == pytest.approx(50)

    def test_a_longer_frame_moves_further(self, ball):
        ball.pos = pygame.Vector2(100, 100)
        ball.velocity = pygame.Vector2(200, 0)

        ball.move(0.1)
        after_short_frame = ball.pos.x

        ball.pos = pygame.Vector2(100, 100)
        ball.move(0.2)

        assert ball.pos.x > after_short_frame


class TestWallBounce:
    def test_bounces_off_the_top(self, ball):
        ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, 0)
        ball.velocity = pygame.Vector2(100, -200)

        assert ball.bounce_off_walls() is True
        assert ball.velocity.y > 0

    def test_bounces_off_the_bottom(self, ball):
        ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT)
        ball.velocity = pygame.Vector2(100, 200)

        assert ball.bounce_off_walls() is True
        assert ball.velocity.y < 0

    def test_no_bounce_in_open_space(self, ball):
        ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)
        ball.velocity = pygame.Vector2(100, 200)

        assert ball.bounce_off_walls() is False
        assert ball.velocity.y == 200

    def test_horizontal_speed_survives_the_bounce(self, ball):
        ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, 0)
        ball.velocity = pygame.Vector2(150, -200)
        ball.bounce_off_walls()
        assert ball.velocity.x == 150

    def test_ball_is_pushed_back_inside_the_screen(self, ball):
        ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, -20)
        ball.velocity = pygame.Vector2(100, -200)
        ball.bounce_off_walls()
        assert ball.pos.y == pytest.approx(BALL_SIZE / 2)


class TestPaddleBounce:
    def _place_on(self, ball, paddle, offset_y=0, speed=BALL_START_SPEED):
        """Put the ball on a paddle, travelling into it."""
        ball.pos = pygame.Vector2(paddle.rect.centerx, paddle.rect.centery + offset_y)
        direction = 1 if paddle.rect.centerx > WINDOW_WIDTH / 2 else -1
        ball.velocity = pygame.Vector2(direction * speed, 0)
        ball._sync_rect()

    def test_reverses_direction(self, ball, right_paddle):
        self._place_on(ball, right_paddle)
        assert ball.bounce_off_paddle(right_paddle) is True
        assert ball.velocity.x < 0

    def test_speeds_up(self, ball, right_paddle):
        self._place_on(ball, right_paddle)
        ball.bounce_off_paddle(right_paddle)
        assert ball.speed == pytest.approx(BALL_START_SPEED * BALL_SPEEDUP)

    def test_speed_is_capped(self, ball, right_paddle):
        self._place_on(ball, right_paddle, speed=BALL_MAX_SPEED)
        ball.bounce_off_paddle(right_paddle)
        assert ball.speed == pytest.approx(BALL_MAX_SPEED)

    def test_hitting_above_centre_sends_it_upward(self, ball, right_paddle):
        self._place_on(ball, right_paddle, offset_y=-PADDLE_HEIGHT / 4)
        ball.bounce_off_paddle(right_paddle)
        assert ball.velocity.y < 0

    def test_hitting_below_centre_sends_it_downward(self, ball, right_paddle):
        self._place_on(ball, right_paddle, offset_y=PADDLE_HEIGHT / 4)
        ball.bounce_off_paddle(right_paddle)
        assert ball.velocity.y > 0

    def test_hitting_dead_centre_sends_it_flat(self, ball, right_paddle):
        self._place_on(ball, right_paddle)
        ball.bounce_off_paddle(right_paddle)
        assert ball.velocity.y == pytest.approx(0)

    def test_edge_hits_are_steeper_than_centre_hits(self, ball, right_paddle):
        self._place_on(ball, right_paddle, offset_y=PADDLE_HEIGHT / 8)
        ball.bounce_off_paddle(right_paddle)
        shallow = abs(ball.velocity.y)

        self._place_on(ball, right_paddle, offset_y=PADDLE_HEIGHT / 2)
        ball.bounce_off_paddle(right_paddle)
        steep = abs(ball.velocity.y)

        assert steep > shallow

    def test_the_left_paddle_sends_it_right(self, ball, left_paddle):
        self._place_on(ball, left_paddle)
        assert ball.bounce_off_paddle(left_paddle) is True
        assert ball.velocity.x > 0

    def test_left_paddle_also_steers_downward_below_centre(self, ball, left_paddle):
        self._place_on(ball, left_paddle, offset_y=PADDLE_HEIGHT / 4)
        ball.bounce_off_paddle(left_paddle)
        assert ball.velocity.y > 0

    def test_no_bounce_when_already_travelling_away(self, ball, right_paddle):
        ball.pos = pygame.Vector2(right_paddle.rect.centerx, right_paddle.rect.centery)
        ball.velocity = pygame.Vector2(-BALL_START_SPEED, 0)
        ball._sync_rect()

        assert ball.bounce_off_paddle(right_paddle) is False
        assert ball.velocity.x == -BALL_START_SPEED

    def test_no_bounce_when_nowhere_near(self, ball, right_paddle):
        ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)
        ball.velocity = pygame.Vector2(BALL_START_SPEED, 0)
        ball._sync_rect()

        assert ball.bounce_off_paddle(right_paddle) is False

    def test_ball_ends_up_clear_of_the_paddle(self, ball, right_paddle):
        self._place_on(ball, right_paddle)
        ball.bounce_off_paddle(right_paddle)
        assert ball.rect.right <= right_paddle.rect.left + 1

    def test_the_bounce_angle_never_exceeds_the_limit(self, ball, right_paddle):
        # The very tip of the paddle, still just touching. Here the raw offset
        # works out greater than 1, so without the clamp in bounce_off_paddle
        # the ball would leave at a steeper angle than the limit allows.
        tip = PADDLE_HEIGHT / 2 + BALL_SIZE / 2 - 1
        self._place_on(ball, right_paddle, offset_y=tip)

        assert ball.bounce_off_paddle(right_paddle) is True

        angle = abs(math.degrees(math.asin(ball.velocity.y / ball.speed)))
        assert angle <= MAX_BOUNCE_ANGLE + 0.001


class TestScoring:
    def _run_a_frame(self, game):
        game.serve_timer = 0
        game.update(1 / 60, NoKeysPressed())

    def test_player_scores_when_the_ball_leaves_the_right_side(self):
        game = Game()
        game.ball.pos = pygame.Vector2(WINDOW_WIDTH + 50, WINDOW_HEIGHT / 2)
        game.ball.velocity = pygame.Vector2(100, 0)
        game.ball._sync_rect()

        self._run_a_frame(game)

        assert game.player_score == 1
        assert game.opponent_score == 0

    def test_opponent_scores_when_the_ball_leaves_the_left_side(self):
        game = Game()
        game.ball.pos = pygame.Vector2(-50, WINDOW_HEIGHT / 2)
        game.ball.velocity = pygame.Vector2(-100, 0)
        game.ball._sync_rect()

        self._run_a_frame(game)

        assert game.opponent_score == 1
        assert game.player_score == 0

    def test_the_ball_returns_to_the_centre_after_a_point(self):
        game = Game()
        game.ball.pos = pygame.Vector2(WINDOW_WIDTH + 50, WINDOW_HEIGHT / 2)
        game.ball.velocity = pygame.Vector2(100, 0)
        game.ball._sync_rect()

        self._run_a_frame(game)

        assert game.ball.pos.x == pytest.approx(WINDOW_WIDTH / 2)

    def test_a_pause_is_added_before_the_next_serve(self):
        game = Game()
        game.ball.pos = pygame.Vector2(WINDOW_WIDTH + 50, WINDOW_HEIGHT / 2)
        game.ball.velocity = pygame.Vector2(100, 0)
        game.ball._sync_rect()

        self._run_a_frame(game)

        assert game.serve_timer > 0

    def test_the_ball_is_frozen_during_the_pause(self):
        game = Game()
        game.serve_timer = 1.0
        before = pygame.Vector2(game.ball.pos)

        game.update(1 / 60, NoKeysPressed())

        assert game.ball.pos == before

    def test_reaching_the_winning_score_ends_the_game(self):
        game = Game()
        game.player_score = 6
        game.ball.pos = pygame.Vector2(WINDOW_WIDTH + 50, WINDOW_HEIGHT / 2)
        game.ball.velocity = pygame.Vector2(100, 0)
        game.ball._sync_rect()

        self._run_a_frame(game)

        assert game.winner == "You win"

    def test_nothing_moves_once_someone_has_won(self):
        game = Game()
        game.winner = "You win"
        game.serve_timer = 0
        game.ball.velocity = pygame.Vector2(500, 0)
        before = pygame.Vector2(game.ball.pos)

        game.update(1 / 60, NoKeysPressed())

        assert game.ball.pos == before


class TestOpponent:
    def test_chases_the_ball_downward(self):
        game = Game()
        game.serve_timer = 0
        game.ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, WINDOW_HEIGHT - 50)
        game.ball.velocity = pygame.Vector2(0, 0)
        game.ball._sync_rect()

        before = game.opponent.y
        game.update(1 / 60, NoKeysPressed())

        assert game.opponent.y > before

    def test_chases_the_ball_upward(self):
        game = Game()
        game.serve_timer = 0
        game.ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, 50)
        game.ball.velocity = pygame.Vector2(0, 0)
        game.ball._sync_rect()

        before = game.opponent.y
        game.update(1 / 60, NoKeysPressed())

        assert game.opponent.y < before

    def test_holds_still_when_already_lined_up(self):
        game = Game()
        game.serve_timer = 0
        game.ball.pos = pygame.Vector2(WINDOW_WIDTH / 2, game.opponent.rect.centery)
        game.ball.velocity = pygame.Vector2(0, 0)
        game.ball._sync_rect()

        before = game.opponent.y
        game.update(1 / 60, NoKeysPressed())

        assert game.opponent.y == before
