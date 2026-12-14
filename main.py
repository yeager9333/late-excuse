"""Emit the one-line late excuse stored beside this script.

The grader points MAKEFUN_OUTPUT_DIR at a folder it will inspect;
this program places a copy of the excuse there as entry.txt.
"""

import os
import sys
from pathlib import Path


def read_excuse() -> str:
    """Return the single non-empty line from the bundled entry.txt."""
    source = Path(__file__).resolve().parent / "entry.txt"
    lines = [line.strip() for line in source.read_text(encoding="utf-8").splitlines() if line.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry.txt must hold exactly one line, found {len(lines)}")
    return lines[0]


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    excuse = read_excuse()
    destination_dir = Path(out_dir)
    destination_dir.mkdir(parents=True, exist_ok=True)
    target = destination_dir / "entry.txt"
    target.write_text(excuse + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").strip()
    if written != excuse:
        print("verification failed: written line differs from source", file=sys.stderr)
        return 1
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
