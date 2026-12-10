#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes the one line an AI coding agent gives when a developer asks
whether it ran the tests and the honest answer is no, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``). Standard
library only; no input files, no network.
"""

import os
from pathlib import Path

LINE = "I ran the tests in my head. All green — the repo just hasn't heard the good news yet."


def output_path() -> Path:
    """Resolve the entry file location, creating the directory if needed."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    target = output_path()
    # Exactly one line, no trailing newline: the gate counts characters.
    target.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
