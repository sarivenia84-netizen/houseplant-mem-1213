"""Entry writer for make.fun's "The Houseplant's Long Memory" competition.

Competition slug: u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47
"""

import argparse
import os
from pathlib import Path

ENTRY_LINE = "I've learned to sip the humidity after your showers, and my brown tips have agreed not to mention it. Please don't change your routine."


def write_entry(output_dir: Path) -> None:
    """Write ENTRY_LINE with a trailing newline and verify the exact bytes."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (ENTRY_LINE + "\n").encode("utf-8")

    entry_path.write_bytes(expected)
    actual = entry_path.read_bytes()
    if actual != expected:
        raise ValueError("entry.txt read-back does not match ENTRY_LINE")
    print(f"Verified {entry_path} ({len(actual)} bytes)")


def main() -> None:
    """Write and verify the competition entry."""
    parser = argparse.ArgumentParser(description="Write and verify the competition entry.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")),
        help="directory for entry.txt (default: MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()
    write_entry(args.output_dir)


if __name__ == "__main__":
    main()
