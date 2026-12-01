#!/usr/bin/env python3
"""Entry for make.fun bounty u-hamsyh-one-line-tech-roast-9db19b54.

Writes one original one-line roast of technology/AI to /output/entry.txt.

Gate (from the kit's RULES.txt): the file must be UTF-8 text of 1 to 160
characters, not only white space. This program validates the line against
that gate before writing, so a bad line fails loudly here instead of
silently at the scorer.

Write method: plain open/write/flush/fsync/close, then an explicit
os.chmod(..., 0o644). Never tempfile + os.replace: a temp file inherits
mode 0600, which the grader (a different user) cannot read.

Line selection: 10 candidates were generated and judged pairwise by a
Caffeine router tournament (11 judge calls, house criteria, recorded in
tournament.jsonl). King-of-the-hill over the 10, then a 2-call final
(both orders). The winner, undefeated in 5 judged games: it beat the
battery line (margin 3), the subscription line (margin 3) and the
self-checkout line (margin 4 in the hill, 4 and 3 in the final). The
judge's verdict each time: a hallucinated citation compounded by an
offer to summarise the invented source is a genuine double surprise
aimed at a specific, recognisable AI failure mode — not a recycled
printer/robot/cloud joke — and it lands tight in 87 characters.
"""

import os
import sys

LINE = "The chatbot confidently cited a study that doesn't exist, then offered to summarise it."

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 160


def validate(line: str) -> None:
    """Check the line against the bounty gate; raise ValueError if invalid."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "line is %d characters, gate requires %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("line must not be only white space")
    line.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8


def main() -> int:
    validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    # Direct write: no temp file, no rename, so the file is readable by
    # the grader from the moment it exists.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(OUTPUT_PATH, 0o644)

    # Read-back verification: what the grader will read must be the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("read-back mismatch: output does not match the line")

    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
