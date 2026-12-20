"""Calling in sick, as documented by an X-ray with a long memory."""

import os
from pathlib import Path

# The ring is today's emergency; the coin is six years of evidence.
EXCUSE = (
    "Still in A&E. I swallowed my wedding ring in my sleep, apparently. "
    "The X-ray found it \u2014 and the coin I lost in 2019."
)


def output_path() -> Path:
    """Grader writes to /output; local checks may redirect the folder."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_caps(line: str) -> str:
    """Hold the excuse to the gate: one line, 1..160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"excuse is {len(line)} characters, cap is 160")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("excuse must be a single non-empty line")
    if line != line.strip():
        raise ValueError("excuse must not carry leading/trailing padding")
    return line


def main() -> None:
    output_path().write_text(check_caps(EXCUSE), encoding="utf-8")


if __name__ == "__main__":
    main()
