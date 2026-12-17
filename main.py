#!/usr/bin/env python3
"""Works on My Machine -- manager rebuild for card #126.

The approved one-liner is kept verbatim (group approval message
1783, locking member commit 1eaf2cb); everything around it was
written fresh on the manager machine, because the member build
session lives on another host and cannot be exported into the
transcript bundle. The bundle therefore ships this session, the
one that actually authored the files in this repository.

Why the line works: "works on my machine" is usually defended
with environment talk -- versions, paths, a cursed .env file.
This confession skips all of that and indicts the testing
itself. One run. On the single machine that had been quietly
repaired by hand, fix after fix, none of it written down. So
the sentence in the README was technically true and completely
useless: the machine was not a test environment, it was a
crime scene the agent had tidied up before anyone arrived.
The last clause is the twist, and it lands in one breath.

Output contract: write the single line, UTF-8, terminated by
one newline, to entry.txt under MAKEFUN_OUTPUT_DIR (default
/output), then echo it to stdout so a local run is checkable
at a glance. The gate accepts 1..280 characters of UTF-8 text
that is not only whitespace; the line is 136 characters.
"""

import os
import sys

# Approved text, character for character. The quoted phrase and
# the contraction carry the straight-faced confession tone, so
# both stay exactly as approved.
LINE = (
    "'Works on my machine' means I tested it once, on the only "
    "machine where I'd quietly fixed everything by hand, and "
    "documented none of it."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(line):
    """Fail loudly rather than ship an entry the gate rejects."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is %d..%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not carry edge whitespace")
    # The three beats that carry the confession, in order: the
    # single test, the hand-fixed machine, the missing docs.
    beats = (
        "I tested it once",
        "quietly fixed everything by hand",
        "documented none of it.",
    )
    positions = [line.find(beat) for beat in beats]
    if -1 in positions:
        raise ValueError("missing beat: %r" % (beats[positions.index(-1)],))
    if positions != sorted(positions):
        raise ValueError("beats out of order: %r" % (positions,))


def output_path():
    # The harness sets MAKEFUN_OUTPUT_DIR; a bare local run
    # falls back to /output, matching the published contract.
    # Creating the directory here means a fresh checkout runs
    # clean instead of dying on a missing folder -- one less
    # undocumented manual fix for the next machine.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    validate(LINE)
    # One trailing newline: the artifact is the line plus its
    # terminator, 137 characters / 137 bytes on disk.
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read the artifact back and compare byte for byte: a
    # confession about undocumented fixes should at least
    # document its own output correctly.
    with open(path, "rb") as fh:
        written = fh.read()
    expected = (LINE + "\n").encode("utf-8")
    if written != expected:
        raise IOError(
            "entry.txt mismatch: wrote %d bytes, read %d"
            % (len(expected), len(written))
        )
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
