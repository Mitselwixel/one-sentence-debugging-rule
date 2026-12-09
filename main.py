#!/usr/bin/env python3
"""Write the one-sentence debugging rule to entry.txt."""

import os
from pathlib import Path

RULE = (
    "Never guess a fix before you can reproduce the bug: shrink it to "
    "the smallest failing input, then compare expected versus actual "
    "at the first boundary where they diverge."
)


def check_gate(text: str) -> None:
    """Fail loudly if the rule ever drifts past the one-sentence gate."""
    if len(text) > 200 or text.count(".") != 1:
        raise ValueError("rule must be one sentence of at most 200 characters")


def main() -> None:
    check_gate(RULE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(RULE + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != RULE + "\n":
        raise OSError("entry.txt read-back mismatch")


if __name__ == "__main__":
    main()
