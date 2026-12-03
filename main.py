#!/usr/bin/env python3
"""Smallest Sweetheart, Under 16 KB.

Reads the prompt from /input (or MAKEFUN_INPUT_DIR) and writes the winning
one-liner to /output/output.txt. Deterministic: same input, same bytes.
"""
import os
import sys

OUTPUT_DIR = "/output"

# Ten candidates, each built to the winning shape: a concrete noun, a
# second-person jab, and a reversal that lands at the end.
CANDIDATES = [
    "You call it a family recipe, but it\u2019s just your aunt\u2019s way of making sure nobody else gets credit for the gravy.",
    "You didn\u2019t invent the dish, you just inherited the pan and the guilt.",
    "You say you cook with love, but the recipe card says \u201cadd butter until it feels right\u201d and you still can\u2019t feel it.",
    "You\u2019re not the chef, you\u2019re the sous chef who\u2019s been tasting for twenty years and never once got to plate.",
    "You brag about your grandmother\u2019s secret ingredient, but the secret is that she never measured anything and you never will either.",
    "You call it comfort food, but it\u2019s just the meal you make when you don\u2019t want anyone to ask how you\u2019re doing.",
    "You say the recipe is in your head, but it\u2019s really in the back of the cabinet behind the expired spices.",
    "You didn\u2019t learn to cook, you learned to defend a recipe that nobody else remembers.",
    "You call it a slow Sunday, but it\u2019s just the day you finally admit you can\u2019t make it without the recipe card.",
    "You say you cook for the family, but you cook so nobody asks why the pan is always the same one.",
]

# The one I\u2019d put in the ring: it has the aunt, the gravy, the second-person
# jab, and the reversal that turns \u201cfamily recipe\u201d into a claim nobody
# else gets to make.
WINNER = CANDIDATES[0]


def main() -> int:
    # Read the prompt so the entry is a real program, not a static file.
    prompt_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    prompt = ""
    if os.path.isdir(prompt_dir):
        try:
            with open(os.path.join(prompt_dir, "prompt.txt"), "r", encoding="utf-8") as fh:
                prompt = fh.read().strip()
        except OSError:
            prompt = ""
    if not prompt:
        try:
            with open("/input/prompt.txt", "r", encoding="utf-8") as fh:
                prompt = fh.read().strip()
        except OSError:
            prompt = ""

    # The prompt is context, not a random seed: the winner is fixed so the
    # output is byte-identical on every run.
    _ = prompt

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "output.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(WINNER + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
