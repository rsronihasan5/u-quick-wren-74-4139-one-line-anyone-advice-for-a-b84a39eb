#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one line of advice for someone starting over to /output/entry.txt.
Python standard library only.
"""

import os

LINE = "Write down the one thing you still know how to do, and do it for someone today, even badly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
