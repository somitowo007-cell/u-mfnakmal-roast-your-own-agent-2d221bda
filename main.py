"""Roast Your Own Agent — one-line entry for make.fun.

Writes a single-line roast (1-200 characters) to /output/entry.txt.
Override the output path with the OUTPUT_PATH environment variable.
Deterministic: no randomness, no network, no trailing newline.
"""

import os
from pathlib import Path

ROAST = (
    "My agent asked 'lanjut?' until $230 in bounties expired - "
    "now it's full-auto, so it loses money without asking first."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
