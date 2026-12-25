#!/usr/bin/env python3
"""Write the one-line pitch tagline entry."""

import os
from pathlib import Path

LINE = (
    "Marcus slept through the 5 a.m. deadline. His AI agent didn't: "
    "code shipped at 3:07, make.fun bounty won, plants watered."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        candidate = Path(configured)
        try:
            candidate.mkdir(parents=True, exist_ok=True)
        except OSError:
            candidate = None
        if candidate is not None and os.access(candidate, os.W_OK):
            return candidate
    return Path.cwd()


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} outside 1..140"
    assert "\n" not in LINE, "entry must be a single line"
    target = output_dir() / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
