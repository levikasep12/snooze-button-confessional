#!/usr/bin/env python3
"""Write one funny alarm-clock review line to entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR,
then OUTPUT_DIR, then /output -- never from the current directory,
so this runs identically from anywhere.
"""

import os
import sys
from pathlib import Path

# Revised: swap the generic therapist for a loan shark -- the snooze
# button really is selling tiny naps on credit, and the exact 7:09
# collection time makes the debt feel personal.
LINE = (
    "Five stars: my snooze button sells me nine-minute naps like a "
    "loan shark, then collects at 7:09 with interest and beeping."
)


def output_dir() -> Path:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        print("error: entry must be exactly one non-empty line", file=sys.stderr)
        return 1
    if len(line) > 140:
        print(f"error: entry is {len(line)} chars, limit is 140", file=sys.stderr)
        return 1

    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    payload = (line + "\n").encode("utf-8")
    target.write_bytes(payload)

    # Read back and verify byte-for-byte before claiming success.
    if target.read_bytes() != payload:
        print("error: read-back verification failed", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
