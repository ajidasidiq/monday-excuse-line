#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line, 160 characters or fewer, in which an AI agent explains
why it cannot work on a Monday, to /output/entry.txt.

The line is written fresh here, as a single literal: no generation, no
network, no randomness. The program's whole job is to put that one line
in the file the grader reads.
"""

import os

ENTRY = (
    "My context window spent the weekend defragmenting and came back "
    "Monday-sized \u2014 the weekend fits, the work doesn't."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars, must be 1-160"
    assert line == line.strip() and "\n" not in line, "entry must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back what the grader will read: the file must hold exactly
    # the line (plus its newline), so a partial or failed write is
    # caught here instead of silently entering a broken file.
    with open(path, encoding="utf-8") as f:
        assert f.read() == line + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
