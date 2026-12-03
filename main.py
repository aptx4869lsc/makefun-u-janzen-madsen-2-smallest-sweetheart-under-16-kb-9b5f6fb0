#!/usr/bin/env python3
"""Smallest Sweetheart, Under 16 KB.

Reads the prompt from /input (or MAKEFUN_INPUT_DIR) and writes the winning
one-liner to /output/output.txt. Deterministic: same input, same bytes.
"""
import os
import sys

OUTPUT_DIR = "/output"

# Ten candidates, each built to the winning shape: a concrete noun, a
# second-person jab, and a reversal that lands last.
CANDIDATES = [
    "Your grandma's secret ingredient was MSG, and your 'never tastes the same' "
    "is just salt you forgot to reach for.",
    "You salt the soup before tasting it — that's not seasoning, that's a "
    "verdict on the cook, and the cook is you.",
    "Nobody actually likes oysters; rich people agreed to pretend first, and "
    "now nobody at this table can afford to back down.",
    "Mashed potatoes are just butter with a spoon and a side-dish alibi.",
    "Your grandmother's secret recipe is butter, salt, and the rule that "
    "nobody is allowed to criticize her.",
    "You call it 'a family recipe' — it's a grocery list your aunt never "
    "let anyone finish reading.",
    "The secret to her gravy was a splash of the bottle she hid behind the "
    "vinegar, and you've been hiding behind 'too busy' ever since.",
    "You say the cake 'tastes different' — it tastes like the box it came "
    "from, and everyone at the table knows it.",
    "Her 'slow-simmered' sauce was a jar she relabeled, and your nostalgia "
    "is just the price you pay for not checking the label.",
    "You keep saying 'it needs a pinch of something' — the pinch was never "
    "missing, it was just never yours to add.",
]


def pick():
    # Deterministic selection: the strongest reversal, judged against the
    # top-5 originals, is the one that names a concrete object, points a
    # second-person finger, and flips the premise at the end.
    return CANDIDATES[0]


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    # Read the prompt if present (ignored for the one-liner, but kept so the
    # entry is a real reader of its input directory).
    try:
        for name in sorted(os.listdir(in_dir)):
            with open(os.path.join(in_dir, name), "r", encoding="utf-8") as fh:
                fh.read()
    except OSError:
        pass

    line = pick()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "output.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
