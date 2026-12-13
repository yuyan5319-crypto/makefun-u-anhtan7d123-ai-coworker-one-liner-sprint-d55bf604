#!/usr/bin/env python3
"""Write one funny line about an AI coworker to /output/entry.txt."""

import os
import re
from pathlib import Path

LINE = (
    "My AI coworker finished a week's work by 9:04, then asked me to "
    "verify that Tuesday exists."
)


def check(line: str) -> None:
    """Gate: UTF-8 text of 1 to 120 characters, not only white space.

    Also keep it to one physical line and one sentence, as the brief
    asks for a single one-liner.
    """
    assert line.strip(), "line must not be blank"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert 1 <= len(line) <= 120, f"line is {len(line)} characters, cap is 120"
    endings = re.findall(r"[.!?](?:\s|$)", line)
    assert len(endings) == 1, f"line must be one sentence, found {len(endings)}"
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read back and re-check what actually landed on disk.
    written = target.read_text(encoding="utf-8")
    assert written == LINE + "\n", "written text differs from the line"
    check(written.rstrip("\n"))


if __name__ == "__main__":
    main()
