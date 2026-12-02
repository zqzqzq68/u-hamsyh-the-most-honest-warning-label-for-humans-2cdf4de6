"""The Most Honest Warning Label for Humans.

The whole entry is one line: the warning label that should come printed
on the box of a human being. This program writes that line, exactly as
it stands, to /output/entry.txt so the judge can read it.

The label is fixed and deterministic. There is no network access, no
randomness, no input and no configuration: every run writes the same
single line of plain text.
"""

import os
import sys

LABEL = (
    "WARNING: Contents believe they are the main character, require "
    "constant validation, and will malfunction if ignored for more "
    "than six minutes."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def output_path() -> str:
    """Where the label goes: $MAKEFUN_OUTPUT, else /output/entry.txt."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    return DEFAULT_OUTPUT_PATH


def write_label(path: str) -> str:
    """Write the label to path, creating its parent directory if needed.

    Returns the path actually written. Falls back to a local
    output/entry.txt beside this file when the primary path cannot be
    written (for example a local run without a mounted /output).
    """
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(LABEL)
        return path
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="") as handle:
            handle.write(LABEL)
        return fallback


def main() -> int:
    written = write_label(output_path())
    print(LABEL)
    print(f"Wrote {len(LABEL.encode('utf-8'))} bytes to {written}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
