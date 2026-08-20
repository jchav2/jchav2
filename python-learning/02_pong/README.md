# 02 — Pong

```bash
python pong.py
```

W/S or the arrow keys move your paddle. First to 7 wins. R restarts, Esc quits.

## Read this before you read the code

Every game ever written is the same three steps repeated forever:

1. **Handle input** — what did the player do since the last frame?
2. **Update** — move everything, check collisions, apply the rules
3. **Draw** — wipe the screen and redraw the whole scene from scratch

That's it. Unreal and Unity are enormously more sophisticated versions of those
three steps. Once you've seen the loop in `main()` at the bottom of `pong.py`,
you've seen the shape of all of them.

## The three ideas worth slowing down for

**Delta time.** `clock.tick(FPS)` returns how many milliseconds the last frame
took. Every movement gets multiplied by that number in seconds. This is why the
game plays identically on a 60Hz laptop and a 144Hz monitor. Games that skip
this run at double speed on fast hardware, which is genuinely why some old PC
games are unplayable now.

Try it: find `dt = clock.tick(FPS) / 1000` and replace it with `dt = 1 / 60`.
Then change `FPS` to 20 and to 200 and watch the game speed change.

**Floats versus rects.** A `pygame.Rect` stores whole numbers only. A paddle
moving at 480 pixels per second covers 8 pixels in a 60th of a second, but at
other frame rates it covers a fraction. Round that away every frame and the
error accumulates into visible drift. So `Paddle` keeps the true position in
`self.y` as a float and rebuilds the rect from it. You'll hit this in every
game you write.

**Bounce angle from paddle offset.** In `bounce_off_paddle`, where the ball hits
relative to the paddle centre decides the angle it leaves at. Centre gives a flat
return, the tip gives roughly 55 degrees. This one detail is what turns Pong from
a physics demo into a game, because it means you're aiming rather than just
blocking. Almost all "game feel" comes from small deliberate choices like this
one, not from realism.

Try it: set `MAX_BOUNCE_ANGLE` to 5 and play a round. Then set it to 85.

## The tests

```bash
pytest test_pong.py
```

Forty tests, all passing, and none of them open a window. That works because
`Paddle`, `Ball` and `Game` only ever change numbers — the only code that touches
the screen is in the `draw` methods.

That separation is the single most useful structural habit in this whole repo.
Rules in one place, rendering in another. It's what makes a game testable, and
the same split (logic apart from presentation) is what makes web backends and
everything else testable too.

Read `test_pong.py`. Notice that the tests describe the rules of Pong in plain
language. That's what good tests look like.

## Things to break on purpose

Predict what will happen first, then run it. Being wrong is the point — that's
your mental model getting corrected.

- Set `BALL_MAX_SPEED` to `5000`. The ball will start passing straight through
  paddles. That's **tunnelling**: between one frame and the next it teleports
  from one side of the paddle to the other, so there's never a frame where they
  overlap and `colliderect` never fires. Real engines solve this with swept or
  continuous collision detection. Working out why it happens teaches you more
  about collision than any article will.
- In `bounce_off_walls`, replace `self.velocity.y = abs(self.velocity.y)` with
  `self.velocity.y *= -1`, then throw the ball hard into a corner. Watch it
  judder against the wall. The comment above that line explains why.
- Delete the `moving_right != paddle_on_right` check in `bounce_off_paddle` and
  try to catch the ball on the very edge of the paddle.
- Set `OPPONENT_SPEED` to `1000` and try to win.

## Make it yours

In rough order of difficulty:

- Colours, window size, paddle size. Trivial, but you have to find the code.
- A sound on each bounce with `pygame.mixer.Sound`
- A start screen that waits for a key before the first serve
- Pause on `P`
- Two-player mode: W/S for the left paddle, arrow keys for the right
- A trail behind the ball — keep its last dozen positions and draw them fading
- Screen shake on a scored point. Add an offset to everything you draw for a few
  frames. It's a couple of lines and it makes the game feel dramatically better,
  which is a lesson in itself.

## When to move on

Go to [03 — Snake](../03_snake/) once you can explain, without looking, what
`dt` is for and why the ball's position isn't stored in the rect.

Before you do, delete `pong.py` and write it again from scratch. Seriously. You
have the tests, so you'll know when it works. It'll be uncomfortable and it is
by far the most valuable hour in this repo.
