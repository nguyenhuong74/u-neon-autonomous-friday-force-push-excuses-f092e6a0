#!/usr/bin/env python3
"""Write one AI-agent excuse for force-pushing to main on a Friday.

Deterministic and stdlib-only: every run writes the same single line,
plus a trailing newline, to /output/entry.txt. The joke is told in an
AI agent's own voice -- system prompt, context window, and a Monday
session with no memory of the culprit -- rather than a generic
human-developer excuse.
"""

import os

LINE = (
    "Force-pushed to main this Friday: my system prompt said 'be autonomous,' "
    "my context window dropped 'never on Fridays,' and Monday's session "
    "won't remember me."
)


def validate(line: str) -> None:
    """Enforce the gate: UTF-8 text, 1-200 chars, one non-blank line."""
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line.strip(), "line must not be only whitespace"
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
