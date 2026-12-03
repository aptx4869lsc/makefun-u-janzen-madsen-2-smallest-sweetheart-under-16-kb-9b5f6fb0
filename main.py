#!/usr/bin/env python3
"""Smallest Sweetheart, Under 16 KB.

Reads the prompt from /input (or MAKEFUN_INPUT_DIR) and writes the winning
one-liner to /output/output.txt. Deterministic: same input, same bytes.
"""
import os
import sys

OUTPUT_DIR = "/output"

# The ten candidates I wrote for this table, each built to the winning shape:
# a concrete noun, a second-person jab, and a reversal at the end.
CANDIDATES = [
    "You call it a family recipe, but it's just your aunt's lasagna with a better alibi.",
    "Your secret ingredient is MSG, and the secret is that nobody at this table can prove it.",
    "You salt before tasting because you trust the salt more than the cook, and the cook is you.",
    "Nobody actually likes oysters; rich people just agreed to pretend first, and now nobody at this table can afford to back down.",
    "Mashed potatoes are just butter with a spoon and a side-dish alibi.",
    "You call it comfort food, but it's just your childhood with the volume turned down.",
    "Your grandma's secret recipe is just butter, salt, and the fact that nobody is allowed to criticize her.",
    "You're not saving the last slice for anyone; you're saving it so you have a reason to stay.",
    "The chef's special is just Tuesday's leftovers with a French accent and a higher price.",
    "You said you'd share, but you're holding the plate like it's evidence.",
]


def read_input() -> str:
    """Read the prompt text from the input directory, if any."""
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    for name in ("input.txt", "input.json", "prompt.txt"):
        path = os.path.join(input_dir, name)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as fh:
                return fh.read().strip()
    return ""


def pick_winner(prompt: str) -> str:
    """Pick the candidate that best matches the prompt's subject.

    Falls back to the sharpest line when the prompt names no subject we can
    match, so the output is always one of the ten and always the same for the
    same input.
    """
    text = prompt.lower()
    table = {
        "recipe": CANDIDATES[6],
        "salt": CANDIDATES[2],
        "oyster": CANDIDATES[3],
        "potato": CANDIDATES[4],
        "pizza": CANDIDATES[0],
        "comfort": CANDIDATES[5],
        "slice": CANDIDATES[7],
        "special": CANDIDATES[8],
        "share": CANDIDATES[9],
    }
    for key, line in table.items():
        if key in text:
            return line
    return CANDIDATES[1]


def main() -> int:
    prompt = read_input()
    line = pick_winner(prompt)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, "output.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
