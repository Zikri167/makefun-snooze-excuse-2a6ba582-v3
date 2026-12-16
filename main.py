#!/usr/bin/env python3
"""Write a one-line excuse for hitting snooze."""

import os

EXCUSE = (
    "I can't just quit sleep; snooze is my two weeks' notice, "
    "served in nine-minute shifts."
)


def main() -> None:
    text = EXCUSE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
