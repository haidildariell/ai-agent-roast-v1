"""Write one roast line about overhyped AI agents to /output/entry.txt.

Stdlib only. No network, no dynamic code.
The roast is a single fixed string; the program only writes it out.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def get_roast():
    return (
        'Eleven agents in a swarm, and their combined output today was '
        'a to-do list titled "Step 1: plan."'
    )


def validate_roast(text):
    if len(text) > MAX_CHARS:
        raise ValueError("roast exceeds 160 characters")
    core = text[:-1] if text.endswith('"') else text
    if text.count(".") != 1 or not core.endswith("."):
        raise ValueError("roast must be exactly one sentence")


def main():
    text = get_roast().strip()
    validate_roast(text)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
