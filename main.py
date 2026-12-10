#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the entrant's mom's most repeated line to /output/entry.txt.
Deterministic, no network, no reads outside the repo.
"""

import os

ENTRY = "I counted the meat in this pot before I served it, so leave your father's own alone."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
