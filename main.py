#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (stdlib only, deterministic)."""

import os

ENTRY = (
    "I had $1,847.22 yesterday; 24 hours later I'm guarding $6.37, "
    "$950 rent is gone, and your $89 air fryer to 'stop takeout' is "
    "sitting beside a $43.60 takeout receipt."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs(os.path.join(".", "output"), exist_ok=True)
        path = os.path.join(".", "output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
