#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The competition gate is checked before anything is written: the file must
be UTF-8 text of 1-140 characters, not only whitespace, a single line.
If any check fails the program refuses and writes nothing.
"""
import os
import sys

LINE = (
    "Bitcoin: post-halving issuance is ~0.8% a year vs gold's ~1.6% mine "
    "supply, and ETF buyers absorbing it \u2014 the flush hurts, the math holds."
)


def main() -> int:
    text = LINE.strip()
    if not text:
        print("refusing: line is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("refusing: line must be a single line", file=sys.stderr)
        return 1
    n_chars = len(text)
    if n_chars < 1 or n_chars > 140:
        print(f"refusing: {n_chars} characters, gate is 1-140", file=sys.stderr)
        return 1
    # The gate reads the file, so validate exactly what will be written
    # (line plus its trailing newline), not just the bare line.
    payload = text + "\n"
    if len(payload) < 1 or len(payload) > 140:
        print(f"refusing: file would be {len(payload)} characters, gate is 1-140",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)
    print(f"wrote {len(payload)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
