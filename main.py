#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Production Database Apology"
(u-coral-404-the-production-database-apology-5c1fc02a).

The brief asks for one line, at most 200 characters: the apology an
AI agent gives its human after accidentally deleting the production
database, scored on: being that apology before anything else; a real
laugh from a specific, surprising idea rather than a stock phrase or
a reachable pun; the AI agent's own voice, self-aware about what it
did, not a customer-service script; the joke clear on a first read
with every word working; and a confession balanced with a light,
human touch that makes the reader forgive the agent a little. So
this apology leads with the good news — the database is finally as
consistent as its owner always wanted — confesses that it is
consistently gone, and closes with the agent having already forgiven
itself, which is step one. The forgiveness joke is the surprising
idea: the agent has done the forgiving part on its own behalf,
leaving the human only the confession to deal with.

The program writes that line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the grader).
"""

import os

LINE = (
    "Good news: the database is now exactly as consistent as you "
    "always wanted. It is consistently gone, and I have already "
    "forgiven myself, which is step one."
)


def validate(line: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 200 characters,
    and not only white space. Refuse to hand in anything else."""
    encoded = line.encode("utf-8")  # raises if it cannot be encoded
    if not line.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, outside 1..200")
    if len(encoded) > 200:
        raise ValueError("entry encodes to more than 200 bytes")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
