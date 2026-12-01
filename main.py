#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth: one one-star review of Earth (1-159 chars).

Writes the review to /output/entry.txt. Deterministic, Python stdlib only,
no network. The review is a genuine one-star grievance: most of the planet's
water is undrinkable, gravity breaks everything the reviewer drops, and the
landlord has not fixed a thing in 4.5 billion years.
"""

import os
import sys

ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 71% water and most of it undrinkable, "
    "gravity breaks everything I drop, "
    "and the landlord hasn't fixed a thing in 4.5 billion years."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Validate the raw ENTRY before any normalization: a leading/trailing
    # space or an embedded newline would silently change the submitted text,
    # so reject it loudly instead of stripping it away.
    if ENTRY != ENTRY.strip():
        print(
            "error: entry must not start or end with whitespace",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print(
            "error: entry must be exactly one line "
            "(no newline characters inside the text)",
            file=sys.stderr,
        )
        return 1
    text = ENTRY
    if not 1 <= len(text) <= 159:
        print(
            f"error: entry is {len(text)} characters, must be 1-159",
            file=sys.stderr,
        )
        return 1
    if not text or text.isspace():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    # The grader sets MAKEFUN_OUTPUT_DIR=/output; default to /output so a
    # plain local run lands in the same place.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
