# SPDX-License-Identifier: MIT
"""World's Worst Alarm Clock: Wake the Cat.

Writes one caption-free funny image to the output directory: a frantic
twin-bell alarm clock throwing a megaphone, mallet, cymbals, siren and a
spilled bucket of water at a giant orange cat that sleeps on blissfully
in earmuffs. The artwork ships in this repository as entry.png (1024x1024,
under 1 MiB) and this program reproduces it byte for byte on every run.
"""

import os
import shutil
import sys

# The grader runs this file with python3 -P -s, so resolve every path from
# this file's own location, never from the working directory.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "entry.png")


def output_path() -> str:
    """Where the graded image goes: MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE_IMAGE):
        print(f"missing artwork: {SOURCE_IMAGE}", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, dest)
    # Outputs are collected as another user, so leave the file readable.
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
