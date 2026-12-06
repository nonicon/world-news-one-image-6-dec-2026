#!/usr/bin/env python3
"""Entry program that copies the pre-rendered front page into the output folder.

It relies solely on the standard library, allowing it to run in the
grading environment where no third-party packages are available. The
front-page image is rendered locally with Pillow by render.py and ships
as entry.png alongside this file. Before and after copying, the PNG
signature and IHDR dimensions are checked using struct.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
MAX_DIMENSION = 1024


def png_dimensions(data):
    """Return (width, height) from a PNG header, or raise ValueError."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with a PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk after the signature")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    width, height = png_dimensions(data)
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if not (1 <= width <= MAX_DIMENSION and 1 <= height <= MAX_DIMENSION):
        raise ValueError(f"entry.png is {width}x{height}, over the size limit")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    copied = destination.read_bytes()
    if copied != data:
        raise ValueError("copied entry.png differs from the shipped image")
    print(f"wrote {destination} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
