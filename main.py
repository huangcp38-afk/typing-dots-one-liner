"""Typing dots, then nothing: one thought, one personal detail."""
import os
from pathlib import Path

LINE = (
    "Three dots for two minutes, then nothing — she's either drafting "
    "our breakup or asleep in my hoodie, phone on her face again."
)

assert len(LINE) <= 140, len(LINE)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
