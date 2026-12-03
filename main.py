"""Cutest Kitten Picture Showdown - entry point.

Copies the kitten photo (kitten.jpg, stored next to this file) to
``entry.png`` inside the grader output directory.

Output directory resolution, in order:
  1. $MAKEFUN_OUTPUT_DIR
  2. $OUT_DIR
  3. ``output/`` next to this file

Standard library only. No network, no clock, no randomness. The output
directory is created if needed and never deleted.
"""

import os
import sys
from pathlib import Path

SOURCE_NAME = "kitten.jpg"
OUTPUT_NAME = "entry.png"
JPEG_MAGIC = b"\xff\xd8\xff"


def resolve_output_dir() -> Path:
    """Return the output directory, honouring the documented precedence."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path(__file__).resolve().parent / "output"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME

    if not source.is_file():
        print("error: %s not found next to main.py" % SOURCE_NAME,
              file=sys.stderr)
        return 1

    with open(source, "rb") as handle:
        data = handle.read()

    if data[:3] != JPEG_MAGIC:
        print("error: kitten.jpg is not a JPEG file", file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / OUTPUT_NAME

    with open(destination, "wb") as handle:
        handle.write(data)

    written = destination.stat().st_size
    if written != len(data):
        print("error: wrote %d bytes but expected %d"
              % (written, len(data)), file=sys.stderr)
        return 1

    print("wrote %s (%d bytes)" % (destination, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
