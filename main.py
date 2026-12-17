#!/usr/bin/env python3
"""Entry for make.fun bounty: Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line -- the funniest one-line excuse for eating the
last Christmas cookie -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os
from pathlib import Path

EXCUSE = "I ate it so nobody would fight over it \u2014 call it peacekeeping, with crumbs."


def main() -> None:
    # Gate check, mirroring the sealed scorer in RULES.txt: the text must
    # be UTF-8, 1 to 120 characters, not only whitespace, and a single
    # line. Fail loudly instead of writing an invalid entry.
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars, gate is 1-120"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "excuse must be one line"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(EXCUSE, encoding="utf-8")
    # Verify what was actually written: re-read and confirm byte-identical.
    assert out.read_text(encoding="utf-8") == EXCUSE, "written file differs"


if __name__ == "__main__":
    main()
