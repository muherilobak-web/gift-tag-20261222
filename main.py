#!/usr/bin/env python3
"""Write the gift-tag entry to /output/entry.txt."""

import os

ENTRY = "For Dad — Christmas socks. Yours keep vanishing with the man who sleeps in our attic on Tuesdays."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
