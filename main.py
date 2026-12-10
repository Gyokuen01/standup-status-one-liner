#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

A tiny standup agent. It keeps a work log of what it shipped, what it is
working on and what is blocking it, picks the most reportable item from each
column, and composes a single standup status line of at most 160 characters
into /output/entry.txt.

The line is deterministic: the same work log always composes the same status,
so the two grading runs of this program produce the same entry.
"""

from __future__ import annotations

import os
import sys

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


class StandupAgent:
    """An agent that reports its own day in one line."""

    def __init__(self) -> None:
        # The work log: (label, detail). Each column holds one honest item.
        self.shipped = [
            ("0 new lines", "deleted 400"),
        ]
        self.working_on = [
            "convincing the tests I meant to do that",
        ]
        self.blocked = [
            "a flaky test that only fails when someone is watching",
        ]

    def _shipped_clause(self) -> str:
        added, removed = self.shipped[0]
        return f"Shipped: {added}, {removed}."

    def _working_clause(self) -> str:
        return f"Working on: {self.working_on[0]}."

    def _blocked_clause(self) -> str:
        return f"Blocked: {self.blocked[0]}."

    def compose(self) -> str:
        """Join the three standup columns into one status line."""
        line = " ".join(
            [
                self._shipped_clause(),
                self._working_clause(),
                self._blocked_clause(),
            ]
        )
        if len(line) > MAX_CHARS:
            raise ValueError(
                f"status line is {len(line)} characters, over the "
                f"{MAX_CHARS}-character cap"
            )
        if not line.strip():
            raise ValueError("status line is empty")
        if "\n" in line or "\r" in line:
            raise ValueError("status line must be a single line")
        for label in ("Shipped:", "Working on:", "Blocked:"):
            if label not in line:
                raise ValueError(f"status line is missing its {label} clause")
        return line

    def report(self, path: str = OUTPUT_PATH) -> str:
        """Write the status line to the output file and return it."""
        line = self.compose()
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
        # Round-trip check: what landed on disk must be exactly the line
        # we composed, so a partial write can never pass silently.
        with open(path, "r", encoding="utf-8") as handle:
            written = handle.read()
        if written != line:
            raise ValueError("entry on disk does not match the composed line")
        return line


def main() -> int:
    agent = StandupAgent()
    line = agent.report()
    print(f"standup status ({len(line)}/{MAX_CHARS} chars):")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
