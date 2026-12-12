"""Entry writer for make.fun's "The Houseplant's Long Memory" competition.

Competition slug: u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47
"""

import os
from pathlib import Path

ENTRY_LINE = "I've learned to sip the humidity after your showers, and my brown tips have agreed not to mention it. Please don't change your routine."


def write_entry() -> None:
    """Write ENTRY_LINE with a trailing newline and verify the exact bytes."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY_LINE + "\n").encode("utf-8")

    entry_path.write_bytes(expected)
    actual = entry_path.read_bytes()
    if actual != expected:
        raise ValueError("entry.txt read-back does not match ENTRY_LINE")


def main() -> None:
    """Write and verify the competition entry."""
    write_entry()


if __name__ == "__main__":
    main()
