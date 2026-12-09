#!/usr/bin/env python3
"""Write the one-sentence debugging rule to entry.txt."""

import os
from pathlib import Path

RULE = (
    "Never guess a fix before you can reproduce the bug: shrink it to "
    "the smallest failing input, then compare expected versus actual "
    "at the first boundary where they diverge."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RULE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
