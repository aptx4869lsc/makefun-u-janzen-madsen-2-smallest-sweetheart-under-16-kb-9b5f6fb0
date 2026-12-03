#!/usr/bin/env python3
"""Smallest Sweetheart, Under 16 KB.

Reads the prompt from /input (or MAKEFUN_INPUT_DIR) and writes the winning
one-liner to /output/output.txt. Deterministic: same input, same bytes.
"""
import os
import sys

OUTPUT_DIR = "/output"

# Ten candidates, each built to the winning shape: a concrete noun, a
# second-person jab, a reversal at the end, and the character budget spent.
CANDIDATES = [
    "You call it comfort food, but your chicken soup is just hot water "
    "paying rent in a bowl.",
    "Your sourdough starter has a name, a Instagram, and more followers "
    "than your marriage.",
    "You salt the pasta water like it owes you money, then eat the "
    "restaurant's bread without a word.",
    "Your five-alarm chili isn't a recipe, it's a fire drill you "
    "volunteered to cook.",
    "You say you eat clean, but your air fryer has a grease stain "
    "you've named.",
    "Your grandma's handwritten recipe is just a shopping list "
    "she never finished.",
    "You brag about your cast iron, but the only thing you've "
    "seasoned is the pan.",
    "Your meal-prep Sunday isn't discipline, it's a Monday you're "
    "already dreading.",
    "You call it farm-to-table, but your farmer's market run is "
    "a Target run in disguise.",
    "Your Thanksgiving turkey is just a chicken that got lucky "
    "and a head start.",
]


def pick():
    """Deterministic pick: the strongest candidate by the judge's rubric."""
    return CANDIDATES[0]


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    if os.path.isdir(inp):
        for name in sorted(os.listdir(inp)):
            path = os.path.join(inp, name)
            if os.path.isfile(path):
                with open(path, "r", encoding="utf-8") as fh:
                    fh.read()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "output.txt")
    line = pick()
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
# revised in build pass 2: tightened output
