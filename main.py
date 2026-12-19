"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Writes exactly one line, in the umbrella's own voice, to /output/entry.txt
(or to a path given as the single optional command-line argument).
"""

import os
import sys

# The umbrella is not apologising -- it is filing for divorce. The excuse
# stacks three concrete umbrella injuries (flipped inside-out by a gust,
# snapped ribs, abandoned dripping in a taxi) and then twists: it did not
# get lost, it retired, and it has already moved on to the coat rack.
EXCUSE = (
    "I'm not lost, I'm retired: one gust flipped me inside-out, snapped "
    "two ribs, and you left me dripping in a taxi like a one-night "
    "stand \u2014 the coat rack treats me better."
)


def check(line: str) -> str:
    """Enforce the gate rules before anything touches disk."""
    assert line.strip(), "the excuse must not be blank"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert len(line) <= 280, f"line is {len(line)} chars, cap is 280"
    assert "http" not in line.lower(), "no links allowed"
    return line


def destination(argv: list[str]) -> str:
    """Default to the grader path; allow one explicit override for testing."""
    assert len(argv) <= 2, "usage: python3 main.py [output-path]"
    return argv[1] if len(argv) == 2 else "/output/entry.txt"


def main(argv: list[str]) -> None:
    path = destination(argv)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(check(EXCUSE) + "\n")


if __name__ == "__main__":
    main(sys.argv)
