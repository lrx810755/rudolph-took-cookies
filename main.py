"""Santa, at the door, explaining himself (132 of 140 chars)."""

import os
from pathlib import Path

APOLOGY = (
    "Sorry, love: at 12:03 a.m. Mrs. Claus hid my boots, the elves "
    "struck for cocoa, and Rudolph only flew after I paid him your "
    "cookies."
)


def deliver() -> None:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(APOLOGY.encode("utf-8"))


if __name__ == "__main__":
    deliver()
