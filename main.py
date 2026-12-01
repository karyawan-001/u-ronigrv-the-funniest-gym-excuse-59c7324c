"""The Funniest Gym Excuse — entry program.

Reads the one-line excuse from entry.txt shipped in this repository and
writes it to /output/entry.txt, where the sealed scorer gates it (UTF-8,
1 to 200 characters) and the house judge compares it head to head.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        line = f.read().strip()
    if not line:
        print("entry.txt is empty", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"entry is {len(line)} chars, gate needs 1-200", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
