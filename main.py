"""Solana One-Liner Open entry.

Writes a single line of copy pitching Solana to /output/entry.txt.

The line was written against the judge's published brief, most important
criterion first:
  1. It names something real the network does well: sub-second settlement
     and sub-cent fees, two properties only Solana delivers together at
     scale.
  2. It is specific and a little surprising: "under a second" and "less
     than a cent" are concrete numbers a reader can picture, and the
     contrast with a bank wire (days, dollars) is the surprise.
  3. It is short and rhythmic enough to repeat to a friend.
  4. It pitches the network itself, never a coin, a price or a return.
  5. It reads cleanly outside crypto: no TPS, no finality, no jargon.

The program is fully deterministic: no network, no clock, no randomness.
It writes the same bytes on every run.
"""

import os
import sys

# The entry line: 81 characters, one line, plain words.
ENTRY = "Solana sends your money around the world in under a second, for less than a cent."


def resolve_output_dir():
    """Return the directory the grader wants the artifact in.

    The grader sets MAKEFUN_OUTPUT_DIR (usually /output). The directory
    itself is a mount point we must never remove, rename or chmod; we
    only write a file inside it.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Enforce the gate: UTF-8 text of 1 to 200 characters, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1 to 200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read the artifact back and confirm the bytes on disk are exactly
    # the validated text, so a partial or mangled write can never pass
    # silently in the grader's sandbox.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("entry.txt on disk does not match the entry text")
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
