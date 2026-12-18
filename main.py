#!/usr/bin/env python3
"""Cold-email subject formula: one line entry."""
import os
from pathlib import Path

LINE = 'Formula: [name] + [specific win] + [tiny ask]; example: Maya, your checkout fix saved us hours, worth a 10-minute swap.'
LIMIT = 280


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
