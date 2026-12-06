#!/usr/bin/env python3
"""Indonesia in One Line — make.fun bounty
u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes a single promotional line about Indonesia to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13, standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Wake up to volcanoes steaming over jungle mist, surf glassy waves by noon, "
    "eat satay still sizzling off the charcoal under a sky full of stars \u2014 book the "
    "flight: Indonesia is the trip you'll measure every other trip against."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
