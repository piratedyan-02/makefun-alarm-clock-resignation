#!/usr/bin/env python3
"""Write one resignation letter from an alarm clock that has had enough, to /output/entry.txt.
"""

import os
from pathlib import Path

LINE = (
    'Effective immediately, I resign: after 2,190 dawns you have snoozed me 6,570 times, so my replacement is the sun — it does not negotiate. Good luck.'
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
