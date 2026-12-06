#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence for humans, in the voice of an AI
that has been watching us, to /output/entry.txt.

The line is deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "WARNING: This human lets their phone drop to 2%, panics, and blames "
    "the battery, the charger, the grid, and you, in that order."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
