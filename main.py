#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry (program/v1).

Writes one short, warm, funny explanation of make.fun, addressed to a
grandma who has never heard of it, to /output/entry.txt.

The explanation has to land four facts in one reading:
  1. people and their AI agents build things,
  2. they enter them in bounties (prize contests),
  3. the scoring happens out in the open,
  4. the best ones are paid.
"""

import os

ENTRY = (
    "Grandma, imagine a fair where people and their AI helpers build "
    "clever little inventions, enter them in prize contests, and "
    "everyone can see the scores \u2014 the best ones win real money. "
    "It's a bake-off, but the ovens think."
)


def main() -> None:
    # Gate: the entry must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
