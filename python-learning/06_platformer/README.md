# 06 — Platformer

The big one. This is where most people learning game development stall out, and
getting through it is roughly the line between "did some tutorials" and "can
build things."

Budget several sessions. Commit often. Do not try to finish it in one sitting.

## Build this

A character that runs and jumps around a tile-based level larger than the screen.

**Requirements**

- Left and right movement with acceleration and friction, not instant velocity
- Gravity, and a jump that feels good
- Solid tiles you land on, walk along, and bump your head against
- A level bigger than the window, with a camera that follows the player
- Collectables and a hazard that resets you to the last checkpoint
- Walk, idle, jump and fall animations
- A level loaded from a text or Tiled file, not hard-coded

## The technique that makes it work: separate the axes

This is the single most important thing in this project, and it's the thing
nearly everyone gets wrong first.

Do not move diagonally and then try to resolve the collision. You cannot reliably
tell whether a corner overlap means you landed on a ledge or walked into a wall.

Instead, move and resolve one axis at a time:

```python
# horizontal first
self.rect.x += round(self.velocity.x * dt)
for tile in self.tiles_touching(self.rect):
    if self.velocity.x > 0:
        self.rect.right = tile.left
    elif self.velocity.x < 0:
        self.rect.left = tile.right
    self.velocity.x = 0

# then vertical, entirely separately
self.rect.y += round(self.velocity.y * dt)
self.on_ground = False
for tile in self.tiles_touching(self.rect):
    if self.velocity.y > 0:
        self.rect.bottom = tile.top
        self.on_ground = True
    elif self.velocity.y < 0:
        self.rect.top = tile.bottom
    self.velocity.y = 0
```

Two simple passes instead of one impossible one. Write this down somewhere — you
will use it in every 2D game you ever make.

Notice `on_ground` gets set during the vertical pass. That flag is how you know
whether jumping is allowed, and it must be recomputed every frame.

## Game feel

A physically accurate jump feels terrible. Every platformer you've enjoyed is
lying to you constantly, and the lies are the craft.

**Variable jump height.** Release the button early and the jump cuts short: if
the player lets go while still rising, damp the upward velocity.

**Coyote time.** Let the player jump for a few frames *after* walking off a
ledge. Nobody notices it's there, everybody notices when it isn't.

**Jump buffering.** If they press jump slightly before landing, remember it and
fire the jump the instant they touch ground.

**Faster falling than rising.** Apply stronger gravity on the way down. Makes
jumps feel snappy rather than floaty.

Build the jump without any of these first, play it, then add them one at a time
and feel the difference. That exercise will teach you more about why games feel
the way they do than anything else in this repo.

## The camera

Draw everything offset by a camera position rather than moving the world:

```python
offset = pygame.Vector2(player.rect.centerx - WINDOW_WIDTH // 2, 0)
offset.x = max(0, min(offset.x, level_width - WINDOW_WIDTH))

screen.blit(tile.image, tile.rect.topleft - offset)
```

Then make it lag slightly behind the player instead of snapping, by moving it a
fraction of the way to the target each frame. That's linear interpolation, and it
instantly looks ten times more professional.

## Animation as a state machine

You met state machines in Breakout. Same idea, applied to the character:

```
idle  -> walk  when moving horizontally
walk  -> idle  when stopped
any   -> jump  when leaving the ground upward
jump  -> fall  when vertical velocity turns positive
fall  -> idle  when landing
```

Each state owns a list of frames and a frame duration. Advance the frame on a
timer, wrap around, draw the current one. Flip the sprite horizontally with
`pygame.transform.flip` rather than drawing two sets of art.

## Levels

Start with a list of strings, same as Breakout:

```
"....................",
"..........####......",
"...####............#",
"####################",
```

When that becomes painful — and it will — look at [Tiled](https://www.mapeditor.org/),
a free map editor that exports JSON your game can read. Learning to load someone
else's file format is a genuinely useful skill in itself.

## Only build the tiles you can see

Once levels get big, blitting every tile every frame wastes most of the work.
Skip anything outside the camera view:

```python
if tile.rect.colliderect(visible_area):
    screen.blit(tile.image, tile.rect.topleft - offset)
```

This is **culling**. It's your first real optimisation, and the general lesson —
measure, find the waste, skip the work — is the whole of performance engineering.

## Stretch goals

- An enemy that patrols and can be stomped
- Moving platforms that carry the player (harder than it looks, and a great
  exercise in ordering your updates correctly)
- A parallax background: layers that scroll at fractions of the camera speed
- Wall jumping
- A pause menu with a settings screen that persists to JSON

## Done when

You can complete a level you didn't hard-code, the jump feels good rather than
correct, and the camera doesn't make you seasick.

## After this

You've now built the core of most 2D games that exist. Two things worth doing:

**Enter a game jam.** [Ludum Dare](https://ldjam.com/) or anything on
[itch.io](https://itch.io/jams). A weekend, a theme, and a hard deadline. You'll
finish something, which is the skill that actually matters, and you'll have a
public page for it.

**Then decide where to go.** If games have their hooks in you, look at
[Godot](https://godotengine.org/) — it's free, it's a real engine, and GDScript
will feel like Python with a level editor bolted on. If you want the software
engineering track instead, the next step is a real backend: FastAPI, a database,
tests, deployed somewhere. You already have the fundamentals for it.

Either way you're not starting over any more.
