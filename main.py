#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes the tournament-champion changelog line to
``$MAKEFUN_OUTPUT_DIR/entry.txt``.

Python 3.13 stdlib only. Deterministic: the same bytes on every run.
"""

import os
import sys

# Tournament champion (20 candidates, pairwise bracket, judged against the
# published brief in weight order). 112 characters, inside the 160 limit.
ENTRY = (
    "v3.0.0 \u2014 Chair officially reclassified as wardrobe. "
    "Seat capacity reduced from 1 person to 0, plus 14 shirts."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
