# 03 — Snake

No code from here on. You get a specification and some hints, and you write it.

This is the point where the repo stops teaching you and starts letting you
struggle, because struggling is the part that works. Expect it to feel much
harder than Pong did. That feeling is not a sign you missed something.

## Build this

A snake moves on a grid, eating food and growing. It dies if it hits a wall or
itself.

**Requirements**

- A grid, roughly 30 by 20 cells, each cell about 24 pixels
- The snake moves one cell at a time on a fixed tick, not smoothly
- Arrow keys or WASD change direction
- Eating food grows the snake by one segment and spawns new food
- Food never spawns inside the snake
- Hitting a wall or your own body ends the game
- The score is on screen; a key restarts after death

## The new idea: time-based movement without delta time

Pong moved things a fractional distance every frame. Snake doesn't — it sits
still, then jumps a whole cell. So accumulate elapsed time and act when it
crosses a threshold:

```python
self.timer += dt
if self.timer >= MOVE_INTERVAL:
    self.timer -= MOVE_INTERVAL
    self.step()
```

Subtract the interval rather than resetting the timer to zero, or you throw away
the remainder every tick and the snake runs slightly slow.

## Hints

**Store the snake as a list of grid coordinates**, head first, not as pixels.
Convert to pixels only when drawing. Grid logic in grid units is far easier to
reason about, and it makes the whole thing testable.

**Moving is cheaper than it looks.** Insert a new head in the direction of
travel, and remove the tail — unless food was just eaten, in which case keep the
tail and the snake has grown by one. That's the entire growth mechanic.

`collections.deque` has `appendleft` and `pop`, which is exactly this shape.

**Self-collision** is just checking whether the new head coordinate already
exists in the body.

**Spawn food** by building the list of free cells and choosing from it, rather
than picking random cells until one is empty. The retry approach gets very slow
once the snake is long, and thinking about why is worth the detour.

## The bug you are definitely going to hit

Moving right, you press left, and the snake instantly reverses into itself and
dies. Blocking a direction exactly opposite to the current one seems to fix it —
but then, moving right, press up and left quickly within a single tick and it
still happens, because both key presses were applied before the snake moved.

The fix is to queue direction changes and apply at most one per tick. Getting
this right is the real lesson of Snake: input arrives faster than your game
updates, and you have to decide what that means.

## Write the tests first

You have `test_pong.py` as a model. Before writing the game, write tests for:

- moving right increments the head's x by one
- eating food increases the length by one
- not eating food keeps the length the same
- running into the body is detected as a collision
- running off the edge of the grid is detected
- food never spawns on a cell the snake occupies
- an instant reversal is rejected

Keep all of that logic in a `Snake` or `Board` class that never imports anything
about drawing. If your tests need a window, the design is wrong.

## Stretch goals

- Wrap around the edges instead of dying, as a toggle
- Speed up slightly with every piece of food
- A high score saved to JSON — you already did file I/O in project 01
- Obstacles in the middle of the board
- A second snake on WASD

## Done when

You've played a game to a real death without a crash, your tests pass, and the
reversal bug is properly fixed rather than mostly fixed.
