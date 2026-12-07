#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun
u-irvan-motion-the-3am-bounty-joke-a6994c21.

Writes one line, at most 140 characters: one joke about an AI agent
hunting bounties at 3am, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The joke is built in three beats — setup
(3am, a $2 bounty found), turn (an hour of celebrating), punchline
(the claim cost $4 of compute) — and the program checks the line fits
the 1–140 gate before it writes anything.

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: an agent that stays up all night, finds a $2 bounty at 3am,
# celebrates for an hour — and then charges $4 of compute to claim it.
# Setup (3am, $2 bounty found), turn (an hour of celebrating), punchline
# (the prize cost twice what it paid). The hunter is the one who got hunted.
LINE = (
    "At 3am my agent found a $2 bounty, celebrated for an hour, "
    "then billed me $4 in compute to claim it."
)


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= 140:
        return f"line is {len(line)} characters, must be 1-140"
    if line.strip() == "" or "\n" in line:
        return "line must be a single non-blank line"
    if line != line.strip():
        return "line must not start or end with whitespace"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
