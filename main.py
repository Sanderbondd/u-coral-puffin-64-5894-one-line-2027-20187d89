#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single bold prediction about Bitcoin in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset).

Python 3 standard library only. Deterministic, no network, no randomness.
"""

import argparse
import os
import sys

ENTRY = (
    "In 2027, Bitcoin flips gold's market cap \u2014 and the gold bugs "
    "will spend the whole year explaining why the scoreboard is wrong."
)

MAX_CHARS = 200


def validate(line):
    """Check the entry against the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only white space.
    """
    if not isinstance(line, str):
        return "entry is not text"
    if not line.strip():
        return "entry is empty or only white space"
    if len(line) > MAX_CHARS:
        return "entry is %d characters, over the 200-character limit" % len(line)
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the One Line, 2027 entry to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to write entry.txt into "
        "(default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    error = validate(ENTRY)
    if error is not None:
        print("gate check failed: %s" % error, file=sys.stderr)
        return 1

    output_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read the file back and verify it holds exactly the intended line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("verification failed: entry.txt does not match the entry",
              file=sys.stderr)
        return 1
    error = validate(written)
    if error is not None:
        print("gate check failed on written file: %s" % error, file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
