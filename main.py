"""Nightstand ballot box: the snooze button counted the votes."""

import os
from pathlib import Path

BALLOT = (
    "You hit snooze nine times and called it 'five more minutes'"
    "—I accepted the majority vote, adjourned the alarm, "
    "and slept in with you."
)


def adjourn_morning() -> str:
    """Return the clock's ruling after the ninth snooze (quorum reached)."""
    return BALLOT


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    ruling = adjourn_morning()
    (out_dir / "entry.txt").write_text(ruling + "\n", encoding="utf-8")
    print(ruling)


if __name__ == "__main__":
    main()
