#!/usr/bin/env python3
"""Write the one-line late excuse to the competition output directory.

Deterministic: no randomness, no clock, no network. Every run writes the
same bytes to <output>/entry.txt.

The line lives in entry.txt next to this script so the text has one home;
EXCUSE is a byte-identical fallback if the script is run on its own.
"""

import os
import pathlib

EXCUSE = (
    "Sorry, ten minutes behind — the dog heard my keys, assumed walk, "
    "and I'm not strong enough to disappoint him."
)

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"


def excuse() -> str:
    try:
        line = SOURCE.read_text(encoding="utf-8").strip()
    except OSError:
        line = ""
    return line or EXCUSE


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(excuse() + "\n", encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
