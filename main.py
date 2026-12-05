#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line (max 140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line: autocorrect turns a 3 PM meeting into a 3 AM one in the email
to the boss, the boss replies "See you then", and the speaker now works
nights. A real small betrayal by a program: one digit, one reply, one
ruined sleep schedule.
"""

import os
import sys

ENTRY = (
    "Autocorrect changed 'meeting at 3' to 'meeting at 3 AM' in the "
    "email to my boss. He replied: 'See you then.' I now work nights."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never write beside the program: the output dir must not be the
    # directory this script lives in.
    here = os.path.dirname(os.path.abspath(__file__))
    if os.path.abspath(out_dir) == here:
        print("refusing to write entry.txt beside the program", file=sys.stderr)
        return 1
    # The gate: UTF-8 text, 1 to 140 characters, one line, not only whitespace.
    if not (1 <= len(ENTRY) <= 140):
        print(f"entry is {len(ENTRY)} chars, must be 1-140", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and verify byte-for-byte.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != ENTRY.encode("utf-8"):
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
