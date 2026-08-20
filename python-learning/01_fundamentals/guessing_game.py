"""A number guessing game.

Read this top to bottom, run it, then start changing things. The README has
suggestions for changes worth making.
"""

import json
import random
from pathlib import Path

LOWEST = 1
HIGHEST = 100

# Path(__file__) is this file's location, so the score file lands next to the
# script no matter which directory you run it from.
SCORE_FILE = Path(__file__).parent / "best_score.json"


def load_best_score():
    """Return the fewest guesses ever recorded, or None if there's no record yet."""
    if not SCORE_FILE.exists():
        return None

    # A corrupt or hand-edited file shouldn't crash the game, so treat an
    # unreadable score the same as no score at all.
    try:
        data = json.loads(SCORE_FILE.read_text())
        return data["best_score"]
    except (json.JSONDecodeError, KeyError):
        return None


def save_best_score(score):
    SCORE_FILE.write_text(json.dumps({"best_score": score}))


def ask_for_guess():
    """Keep asking until the player types a number in range, then return it."""
    while True:
        raw = input(f"Your guess ({LOWEST}-{HIGHEST}): ")

        # int() raises ValueError on anything that isn't a whole number, so
        # rather than trying to validate the text ourselves we just try the
        # conversion and handle the failure.
        try:
            guess = int(raw)
        except ValueError:
            print("  That isn't a whole number. Try again.")
            continue

        if not LOWEST <= guess <= HIGHEST:
            print(f"  Out of range. Pick something between {LOWEST} and {HIGHEST}.")
            continue

        return guess


def play_round():
    """Play a single game. Returns how many guesses it took."""
    secret = random.randint(LOWEST, HIGHEST)
    guesses = 0

    while True:
        guess = ask_for_guess()
        guesses += 1

        if guess < secret:
            print("  Too low.")
        elif guess > secret:
            print("  Too high.")
        else:
            print(f"\nGot it! {secret} in {guesses} guesses.")
            return guesses


def main():
    print("I'm thinking of a number.\n")

    best = load_best_score()
    if best is not None:
        print(f"Your record is {best} guesses. Beat it.\n")

    while True:
        guesses = play_round()

        if best is None or guesses < best:
            best = guesses
            save_best_score(best)
            print("That's a new record.")

        again = input("\nPlay again? (y/n) ").strip().lower()
        if again != "y":
            print("Later.")
            break

        print()


# This guard means the game only starts when you run this file directly.
# If another file imports it, the functions become available without a game
# suddenly launching. Every Python script you write should use this.
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl-C and Ctrl-D reach the program as exceptions. Catching them
        # turns an alarming traceback into a normal-looking exit.
        print("\nLater.")
