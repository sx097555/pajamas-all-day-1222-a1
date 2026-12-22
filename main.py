#!/usr/bin/env python3
"""The funniest one-line excuse for wearing pajamas all day."""

import os

LINE = "I did put on real pants this morning, but my cat fell asleep on them, and waking her would make me the villain of this house."


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
