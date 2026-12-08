#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty
"Why Every Variable Is Now data2: The One-Liner".

The program validates the entry against the competition gate
(1-200 characters, a single line, not only whitespace) and writes
it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only.
"""

import os
import sys

ENTRY = (
    "I renamed every variable to data2 because now a single Find All "
    "returns the entire program, and no refactor can ever miss a "
    "reference again."
)


def main() -> int:
    entry = ENTRY

    # Gate checks, mirroring the sealed scorer:
    # UTF-8 text of 1 to 200 characters, not only white space, one line.
    if not entry or entry != entry.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if entry.strip() == "":
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(entry) <= 200:
        print(
            f"error: entry is {len(entry)} characters, must be 1-200",
            file=sys.stderr,
        )
        return 1
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"error: entry is not valid UTF-8 text: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")

    # Read the file back and re-check it, so a write failure or a
    # stray character cannot slip through unnoticed.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written.rstrip("\n") != entry or written.count("\n") != 1:
        print("error: written file does not match the entry", file=sys.stderr)
        return 1

    print(f"Wrote {len(entry)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
