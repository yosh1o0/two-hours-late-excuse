"""Write a two-hours-late excuse to entry.txt."""

import os
from pathlib import Path

LINE = "Boss, my alarm never went off, I just woke up, and I am on my way right now."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
