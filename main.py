#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence describing the one best real-world
upgrade for a packet of instant noodles to /output/entry.txt.

Entry for make.fun bounty
u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.
Python 3.13 standard library only; no network, no secrets.
"""

import os

SENTENCE = (
    "Toast the dry noodle block in sesame oil until golden before boiling, "
    "so every strand turns nutty, crisp-edged and steeped in savoury broth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
