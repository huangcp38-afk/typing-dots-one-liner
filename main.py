"""Emit the typing-dots one-liner for the make.fun entry.

The program is deliberately tiny: one sentence, one output file.
"""

import os

SENTENCE = (
    "Two minutes of typing dots, then silence — she's either drafting "
    "our breakup or asleep in my hoodie, phone on her face again."
)
MAX_CHARS = 140


def destination() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def emit() -> None:
    assert len(SENTENCE) <= MAX_CHARS, len(SENTENCE)
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    emit()
