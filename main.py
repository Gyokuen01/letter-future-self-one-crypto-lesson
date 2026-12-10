#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

A deterministic entry for the make.fun bounty
"Letter to Your Future Self: One Crypto Lesson".

The program writes one short letter to /output/entry.txt: a single
remembered moment, what it cost, and what the future self should hold
on to. The text is fixed in this file, so every run produces the exact
same bytes.
"""

import os
import sys

LETTER = (
    "Dear Future Me,\n"
    "\n"
    "Remember the night you sold at 2 a.m. because a stranger's chart "
    "screamed crash — and woke to the price higher than where you "
    "sold? You paid for panic with real money, then paid again in shame, "
    "checking the chart hourly for a week.\n"
    "\n"
    "The lesson was never about the coin: fear you borrow from strangers "
    "is still your debt.\n"
    "\n"
    "So before you sell anything again, sleep on it. If the reason is "
    "still true in the morning, it was yours. If not, it never was.\n"
    "\n"
    "Keep this letter. — Me"
)

MAX_CHARS = 500


def main() -> int:
    text = LETTER
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            "letter is %d characters, outside the 1-%d gate"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("letter is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(out_path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("round-trip check failed: written bytes differ", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (out_path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
