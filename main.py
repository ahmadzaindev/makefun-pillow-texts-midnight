#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight (<=140 chars, ends with a period).

Candidates are scored by a deterministic heuristic mirroring the judge
brief: it must read as a midnight text from the thing you sleep on, the
pillow stays in character, the twist arrives fast and lands on the
closing period, and stock sleep jokes lose to a specific observation.
"""
import os

LIMIT = 140

CANDIDATES = [
    # Revision: merged the two finalists - the midnight-text opener and
    # cold-side grievance now set up the drool twist in one line.
    "u up? stop flipping me to the cold side - I have feelings, and one of them is currently your drool.",
    "u up? because you are drooling on my good side again and I have a 9 a.m. with the washing machine.",
    "We need to talk. You bought the fancy sheets for yourself and left me in this pillowcase since 2019.",
    "I counted: you checked your phone 14 times tonight. I am a pillow, not a waiting room for sleep.",
    "Please stop punching me into shape. I was already the shape. That is the whole job.",
    "new phone who dis. jk. it is me. the pillow you keep hugging instead of sleeping on.",
]

# Pillow-in-character grievances only a pillow could text.
PILLOW_VOICE = ("cold side", "drooling", "pillowcase", "punching me",
                "i am a pillow", "my good side")
# Specific, picturable details over generic sleep complaints.
SPECIFIC = ("drool", "washing machine", "since 2019", "14 times", "9 a.m.",
            "fancy sheets", "waiting room")
# The last beat should snap shut on the final period.
CLOSERS = ("your drool.", "washing machine.", "since 2019.",
           "waiting room for sleep.", "the whole job.")
# Well-worn sleep jokes the brief penalises.
STOCK = ("counting sheep", "sleep tight", "dream on", "rest assured",
         "sweet dreams", "head over heels")


def score(line):
    """Deterministic heuristic; higher is the stronger pillow text."""
    text = line.lower()
    points = 0
    # Gate in spirit: one line, finished with a period.
    if line.endswith("."):
        points += 3
    else:
        points -= 5
    # The pillow speaks as itself, first person, with a grievance.
    points += 2 * min(3, sum(1 for w in PILLOW_VOICE if w in text))
    if text.startswith(("stop", "u up", "we need", "please stop", "i counted")):
        points += 2
    # A concrete observation a generic joke could not make.
    points += 2 * min(2, sum(1 for w in SPECIFIC if w in text))
    # The cold-side flip is the pillow-specific ritual; drool as the
    # closing feeling is the freshest version of it.
    if "cold side" in text and "drool" in text:
        points += 5
    # Twist saved for the closing words.
    if any(text.endswith(c) for c in CLOSERS):
        points += 4
    # Midnight-text economy: short enough to read half-asleep.
    n = len(line)
    if 80 <= n <= 125:
        points += 2
    elif n < 60:
        points -= 1
    points -= 4 * sum(1 for s in STOCK if s in text)
    return points


def choose():
    valid = [c for c in CANDIDATES if 1 <= len(c) <= LIMIT and c.strip()]
    return max(valid, key=lambda c: (score(c), -len(c)))


def main():
    line = choose()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
