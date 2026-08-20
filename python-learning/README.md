# Python Learning

A self-paced path from "I forgot everything" back to writing real software, using
small games as the motivation and Python as the language.

The idea is simple: each folder is one project, each project adds exactly one new
hard thing, and you finish every project before starting the next one. Finishing
five small things teaches you more than abandoning one big thing.

## Setup

You need Python 3.10 or newer. Check what you have:

```bash
python3 --version
```

Create a virtual environment and install the dependencies. A virtual environment
is a per-project sandbox for packages so projects can't break each other — get in
the habit now, every real Python project uses one.

```bash
# from inside this folder
python3 -m venv .venv

# activate it (macOS / Linux)
source .venv/bin/activate

# activate it (Windows PowerShell)
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

You'll know it worked because your terminal prompt gets a `(.venv)` prefix. You
need to activate it again in each new terminal session.

To leave the virtual environment, run `deactivate`.

## The path

Work through these in order. Each folder has its own README explaining what
you're building and which concepts it teaches.

| # | Project | New concepts |
|---|---------|--------------|
| 01 | [Fundamentals](01_fundamentals/) | Variables, loops, functions, input, dictionaries, file I/O |
| 02 | [Pong](02_pong/) | The game loop, rendering, input, collision, delta time |
| 03 | [Snake](03_snake/) | Grid logic, growing data structures, self-collision, timers |
| 04 | [Breakout](04_breakout/) | Sprite groups, bounce angles, levels, game states |
| 05 | [Space Invaders](05_space_invaders/) | Spawning, object lifecycles, sound, sprite sheets |
| 06 | [Platformer](06_platformer/) | Gravity, tile maps, scrolling camera, animation state machines |

Projects 01 and 02 include working code to read and run. From 03 onward you get a
spec and a list of hints, and you write the code yourself. That transition is
deliberate — copying tutorials feels productive but teaches very little.

## How to actually use this

**Type the code, don't paste it.** Reading code you didn't write creates a strong
illusion of understanding. Retyping it forces you to notice every line.

**Rebuild from memory.** After you get a project working, delete it and build it
again from scratch without looking. It will be uncomfortable and it is the single
highest-value thing in this whole repo.

**Break it on purpose.** Change a number, delete a line, and predict what will
happen before you run it. Being wrong is the point — that's where your mental
model gets corrected.

**Commit often.** Small commits with real messages. Git fluency is expected of
every engineer and the only way to get it is repetition.

```bash
git add .
git commit -m "Add paddle collision to pong"
```

**Keep scope tiny.** The classic beginner failure is starting an ambitious RPG,
building three systems, and quietly abandoning it. Every project here is
finishable in a weekend on purpose.

## Running things

```bash
# run a project
python 02_pong/pong.py

# run the tests
pytest
```

## Reference

Free, and genuinely worth the time:

- [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) — best general starting point
- [Invent Your Own Computer Games with Python](https://inventwithpython.com/invent4thed/) — games specifically
- [Making Games with Python & Pygame](https://inventwithpython.com/pygame/) — deeper pygame
- [pygame-ce docs](https://pyga.me/docs/) — the actual API reference
- [Clear Code](https://www.youtube.com/@ClearCode) on YouTube — structured full builds
- [DaFluffyPotato](https://www.youtube.com/@DaFluffyPotato) on YouTube — how someone really works

## A note on pygame vs pygame-ce

You'll see both names. `pygame-ce` is the actively maintained community fork and
is what `requirements.txt` installs. It's a drop-in replacement that still imports
as `import pygame`, so every tutorial written for the original works unchanged.
Don't install both in the same environment — they conflict.

## When you've finished the path

Enter a game jam. [Ludum Dare](https://ldjam.com/), [GMTK Jam](https://itch.io/jam/gmtk-jam),
or any of the constant jams on [itch.io](https://itch.io/jams). A hard deadline and
a theme is the best forcing function there is for actually shipping something, and
at the end you have a real released game with a public page.
