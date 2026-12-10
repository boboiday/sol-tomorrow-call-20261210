#!/usr/bin/env python3
"""One-line SOL call for the make.fun bounty."""

import os
from pathlib import Path

CALL = (
    "SOL drops to $56.80 tomorrow as traders front-run Forward Industries' "
    "2.44 million unstaked SOL, selling spot before that supply reaches OTC desks."
)


def destination() -> Path:
    override = os.environ.get("ENTRY_OUTPUT")
    return Path(override) if override else Path("/output/entry.txt")


def main() -> None:
    # A sharp call should fit on one breath; refuse anything bloated.
    if not 1 <= len(CALL) <= 160:
        raise SystemExit(f"call is {len(CALL)} chars, outside the 1-160 window")
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
