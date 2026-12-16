#!/usr/bin/env python3
"""Write the 2024 TODO alibi to /output/entry.txt."""

import os

ENTRY = (
    "TODO(2024): delete print('HERE2'). I asked for approval, the prompt "
    "timed out, and re-asking means admitting there was a HERE1, a HERE3, "
    "and a HERE_FINAL."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
