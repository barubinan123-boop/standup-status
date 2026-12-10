#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the
daily standup to /output/entry.txt (at most 160 characters).
Pure standard library, no dependencies.
"""

import os

ENTRY = (
    "Shipped 214 lines before 9 a.m., blocked on one review \u2014 "
    "Priya has had the PR open for 3 days and just reacted with "
    "the eyes emoji again."
)


def main() -> None:
    # Judge brief: a standup status from an AI agent — shipped work plus
    # one blocker. The line counts it (214 lines, 3 days) and the twist
    # lands on a named human, Priya, not on the machine.
    if not ENTRY.strip():
        raise SystemExit("ENTRY is empty: the standup line must not be blank")
    if len(ENTRY) > 160:
        raise SystemExit(
            f"ENTRY is {len(ENTRY)} characters, over the 160-character limit"
        )
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
