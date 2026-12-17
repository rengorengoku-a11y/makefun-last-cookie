"""Write the one-line Last Cookie Excuse entry to entry.txt."""

import os
from pathlib import Path

LINE = (
    "I only ate it to check if Santa was allergic, "
    "then remembered Santa was me in Dad's boots at 11:47."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"entry must be 1-120 characters, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
