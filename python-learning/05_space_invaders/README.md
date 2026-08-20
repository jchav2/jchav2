# 05 — Space Invaders

Everything so far has had a fixed cast of objects. Here things are created and
destroyed constantly, which is a different kind of problem.

This is also where the game stops looking programmer-made, because you'll use
real images and sound.

## Build this

A ship at the bottom, a grid of aliens marching side to side and descending,
bullets in both directions.

**Requirements**

- Ship moves left and right, fires upward with space
- A fire cooldown, so holding space doesn't emit a solid beam
- Aliens move as a block, reverse direction and drop when either edge is reached
- The block speeds up as aliens are destroyed
- Aliens fire back at random
- Destructible barriers to hide behind
- Lives, score, and waves that get harder
- Sound on shooting, on hits, and on death

## The new idea: object lifecycle

Bullets are the first things you'll create at runtime and need to destroy. Get
this wrong and you leak objects until the game crawls.

```python
bullets = pygame.sprite.Group()
bullets.add(Bullet(ship.rect.centerx, ship.rect.top))
```

Every bullet needs to remove itself once it leaves the screen. Sprites can do
this themselves — `self.kill()` removes a sprite from every group it belongs to:

```python
class Bullet(pygame.sprite.Sprite):
    def update(self, dt):
        self.y += self.velocity * dt
        self.rect.centery = round(self.y)
        if self.rect.bottom < 0 or self.rect.top > WINDOW_HEIGHT:
            self.kill()
```

Print `len(bullets)` every few seconds while you play. If it only ever grows,
you've found the bug that this section exists to warn you about.

## Cooldowns

Same accumulator idea as Snake's tick, used for a different purpose:

```python
self.cooldown = max(0, self.cooldown - dt)

if firing and self.cooldown == 0:
    self.shoot()
    self.cooldown = FIRE_INTERVAL
```

## Loading images and sound

```python
image = pygame.image.load("assets/alien.png").convert_alpha()
sound = pygame.mixer.Sound("assets/shoot.wav")
sound.set_volume(0.4)
sound.play()
```

`convert_alpha()` matters. It converts the image to the display's pixel format
once, at load time, instead of converting on every single blit. Forget it and a
busy scene will crawl for no obvious reason. Call it on every image you load.

Load each asset exactly once at startup, never inside the game loop.

For free art and audio: [OpenGameArt](https://opengameart.org/),
[Kenney](https://kenney.nl/assets) (excellent and public domain), and
[freesound](https://freesound.org/). For sound effects,
[jsfxr](https://sfxr.me/) generates retro blips in your browser in seconds.

## Sprite sheets

Rather than one file per frame, artists ship one image containing a grid of
frames. Cut a region out with `subsurface`:

```python
sheet = pygame.image.load("assets/explosion.png").convert_alpha()
frame = sheet.subsurface(pygame.Rect(x * 32, 0, 32, 32))
```

Store the frames in a list and step through them on a timer. That's animation,
and it's the groundwork for project 06.

## Moving the alien block

Don't give each alien its own movement logic. Move them all by the same amount,
then ask whether any of them has touched an edge. If so, reverse the shared
direction and drop every alien down a row. One decision for the whole formation
is much easier to reason about than fifty independent ones.

## Stretch goals

- An explosion animation instead of aliens blinking out
- A UFO that crosses the top occasionally for bonus points
- Barriers that erode pixel by pixel where they're hit (harder than it sounds,
  and a good excuse to learn `Surface` pixel manipulation)
- A high score table saved to disk
- A title screen with the aliens marching behind the menu

## Done when

You can play several waves, the game gets harder, nothing leaks, and it makes
noise. Then send the folder to someone and watch them play it — you'll learn
more from thirty seconds of that than from an hour of your own testing.
