#!/usr/bin/env python3
"""Coffee machine Monday excuse entry."""

import os

LINE = "Sorry I'm slow \u2014 I spent all weekend as a decorative countertop appliance and I'm still emotionally in Sunday."


def main():
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError("entry must be one line of 1 to 160 characters")
    output_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
