# 04 — Breakout

You already know how to bounce a ball off a paddle. This project is about
managing many objects at once, and about the game being in different states.

## Build this

A paddle at the bottom, a wall of bricks at the top, a ball that destroys bricks.

**Requirements**

- Paddle moves left and right with the arrow keys
- Ball bounces off the walls, the ceiling, the paddle, and the bricks
- Bricks disappear when hit and add to the score
- Three lives; losing the ball off the bottom costs one
- Clearing every brick loads the next level
- At least two levels with different layouts
- Title screen, playing, game over, and level complete are distinct states

## The new idea: sprite groups

Doing this with a plain list of bricks works, but pygame has a better tool:

```python
class Brick(pygame.sprite.Sprite):
    def __init__(self, x, y, colour):
        super().__init__()
        self.image = pygame.Surface((BRICK_WIDTH, BRICK_HEIGHT))
        self.image.fill(colour)
        self.rect = self.image.get_rect(topleft=(x, y))

bricks = pygame.sprite.Group()
bricks.add(Brick(10, 10, RED))

bricks.draw(screen)                                   # draws all of them
hit = pygame.sprite.spritecollide(ball, bricks, True)  # True removes what it hits
```

A `Sprite` is any object with an `image` and a `rect`. A `Group` draws, updates,
and collision-checks all of them together. `spritecollide` returns the list of
things that were hit, so you can score them.

## The genuinely hard part

Pong only ever needed the ball's horizontal direction flipped. A brick can be hit
from any side, and you have to work out which.

The standard trick: compare how far the ball overlaps the brick horizontally
versus vertically. Whichever overlap is smaller is the side it came through, so
that's the axis to reverse.

```python
overlap_x = min(ball.rect.right - brick.rect.left, brick.rect.right - ball.rect.left)
overlap_y = min(ball.rect.bottom - brick.rect.top, brick.rect.bottom - ball.rect.top)
```

Get this wrong and the ball will occasionally slide along the underside of a row
doing something clearly insane. That's a good bug to sit with for a while.

## The other new idea: game states

Pong had one screen. This has several, and scattering `if game_over:` checks
through the loop turns to spaghetti quickly. Give the game an explicit state:

```python
class State(Enum):
    TITLE = auto()
    PLAYING = auto()
    LEVEL_COMPLETE = auto()
    GAME_OVER = auto()
```

Then update and draw based on the current state. This is a **finite state
machine**, you'll meet it again in project 06 for animation, and it's a pattern
that shows up everywhere from UI code to network protocols.

## Levels as data, not code

Describe a layout as text rather than hard-coding brick positions:

```python
LEVEL_ONE = [
    "RRRRRRRRRR",
    "OOOOOOOOOO",
    "..YYYYYY..",
    "..GGGGGG..",
]
```

Then write one function that turns any such list into bricks. Adding a level
becomes typing a new pattern instead of writing new code. Separating data from
the code that interprets it is one of those ideas that keeps paying off for the
rest of your career.

## Stretch goals

- Power-ups that fall when certain bricks break: wider paddle, multi-ball, slow ball
- Bricks that need two hits, drawn cracked after the first
- Particles when a brick breaks
- Load levels from a text file, so you can add levels without touching Python
- A level editor. Ambitious, and very satisfying.

## Done when

You can play from the title screen, clear a level, advance, lose all three lives,
and get back to the title screen without restarting the program.
