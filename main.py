"""Write one short late-for-work excuse to the make.fun output folder."""

import os
import sys
from pathlib import Path

TEXT = "I've been awake since six, I promise, I just got trapped in a very long thought about the dishwasher. Anyway. I'm late."


def output_dir() -> Path:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    return Path(named)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
