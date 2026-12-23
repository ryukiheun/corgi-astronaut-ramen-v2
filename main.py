#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity — entry program.

Copies the bundled picture.png to /output/entry.png
(or $OUTPUT_DIR/entry.png when OUTPUT_DIR is set).
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "picture.png")
    if not os.path.isfile(src):
        print(f"missing picture: {src}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
