#!/usr/bin/env python3
"""Hot Take — make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line (1-199 characters): a controversial but true take on
AI coding agents, as a single unhedged sentence, to /output/entry.txt.

Pure Python standard library only.
"""

import os

ENTRY = (
    "AI coding agents didn't make junior developers faster; "
    "they turned senior engineers into babysitters for code "
    "nobody read but everyone shipped."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
