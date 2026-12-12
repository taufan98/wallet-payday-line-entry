#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes exactly one line to /output/entry.txt: what the wallet itself
would honestly say the day after payday, naming what emptied it.
"""

import os

LINE = (
    "Friday you stuffed me with payday; by Monday it's $64 'small treat' "
    "sushi, a $41 cousin-wedding envelope, dawn rent autopay, and $2.83 "
    "begging for bus fare."
)


def validate(line: str) -> None:
    """Fail loudly unless the line passes the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only white space, on one line.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
