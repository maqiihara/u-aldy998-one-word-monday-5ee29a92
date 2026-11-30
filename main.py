#!/usr/bin/env python3
"""One Word Monday — writes a single word summing up a Monday.

The word is "reboot": Monday is the weekly restart after the weekend —
everything powers back up, whether you asked it to or not. The weekend
was standby; Monday is the cold boot.
"""

import os

WORD = "reboot"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
