#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
Deterministic: the output is a fixed literal, identical on every run.
"""

import os

ENTRY = "The single best upgrade: black garlic oil, garlic charred until inky and sweet, turning the broth smoky and bitter-edged like a real ramen shop."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
