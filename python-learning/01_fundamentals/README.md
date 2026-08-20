# 01 — Fundamentals

No graphics yet. The goal here is to get the basics back into your fingers before
you add the complexity of a rendering loop on top.

This should not take long. You have a CS degree — most of this is recall, not
learning from zero. Don't linger.

## What's in here

**`guessing_game.py`** is complete and working. Read it, run it, then change it.

```bash
python guessing_game.py
```

It's about 90 lines and it covers loops, conditionals, functions, handling bad
user input, and reading and writing a JSON file. That's a real slice of everyday
Python.

**`exercises.py`** is a set of unimplemented functions. **`test_exercises.py`**
contains tests for them that currently fail.

```bash
pytest test_exercises.py
```

You'll see a wall of red. Implement one function, run the tests again, watch one
turn green. Repeat until everything passes.

This is deliberately your first exposure to tests, because writing code against a
failing test is how a lot of professional work actually feels, and it's a much
better feedback loop than squinting at output and guessing.

## Concepts this covers

- Variables, types, and f-strings
- `if` / `elif` / `else`
- `for` and `while` loops
- Functions, arguments, return values
- Lists, dictionaries, and sets, and when each one is the right choice
- `try` / `except` for input that isn't what you expected
- Reading and writing files, and JSON
- Running and reading tests

## Things to try once it all passes

Take `guessing_game.py` and change it:

- Let the player pick the difficulty, which changes the number range
- Cap the number of guesses and add a lose condition
- Flip it around so *you* think of a number and the program guesses it — make it
  guess efficiently by halving the range each time. This is binary search, and
  writing it here will make it stick better than any lecture did.
- Track a full history of games in the JSON file rather than just the best score

## When to move on

Move to [02 — Pong](../02_pong/) when the tests pass and you can write a function
that takes arguments and returns a value without stopping to think about the
syntax. You do not need to feel confident. You need to feel unblocked.
