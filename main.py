#!/usr/bin/env python3
"""Umbrella Excuse: one-line bounty entry.

Prints the entry and writes it to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR``, or ``/output`` by default).
Standard library only; no network, no input.
"""

import os
from pathlib import Path

ENTRY = "Sorry, the wind offered me a promotion and I simply couldn't say no."


def main() -> None:
    """Print the entry and save it for the grader.

    The entry is guaranteed to be exactly one line. If the output
    directory cannot be created or written (e.g. a read-only
    ``/output`` in a local run), fall back to ``entry.txt`` in the
    current working directory so the run still produces the file.
    """
    assert ENTRY and "\n" not in ENTRY, "entry must be a single line"
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
