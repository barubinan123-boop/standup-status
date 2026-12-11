"""standup-status — Standup Status: The AI Agent One-Liner.

Writes one deadpan AI-agent standup status update, one line, to
/output/entry.txt. Deterministic, no network, no secrets, reads nothing
outside this repo.
"""

import os


def build_status() -> str:
    """Assemble the one-line standup status from its two clauses.

    One scene, one twist, one extreme number (482,913 — the punchline,
    not decoration), and the twist lands on a named human, Priya.
    """
    return (
        "Shipped the deploy with 482,913 new lines. "
        "Blocked: Priya asked me to 'just review it real quick'."
    )


STATUS = build_status()


def main() -> None:
    line = " ".join(build_status().split())
    assert "\n" not in line, "status must be a single line"
    assert 1 <= len(line) <= 160, "status must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
