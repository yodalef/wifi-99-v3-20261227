#!/usr/bin/env python3
"""Writes the router's one-line excuse for dropping a download at 99%."""

import os

LIMIT = 180

ENTRY = (
    "At 99% I remembered every password you typed into me wrong, "
    "and decided the last percent was mine to keep."
)


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT}) to {path}")


if __name__ == "__main__":
    main()
