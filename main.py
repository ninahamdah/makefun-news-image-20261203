#!/usr/bin/env python3
"""News Image 3 Dec entry program (v1.8 front-page variant, new-#1 brief pass) (Python 3.13, standard library only).

The picture lives beside this file as entry.png; the program copies it to
the output directory ($MAKEFUN_OUTPUT_DIR, or /output in the grader's
container). It then re-reads the picture's header and byte count and warns
on stderr if either is past the gate's limits (1 MiB, 1024x1024), so a
local run shows any problem before the entry is submitted. The copy is a
plain byte copy, so two runs write identical bytes.
"""
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_W = MAX_H = 1024


def png_size(data):
    """(width, height) from a PNG's IHDR, or None if data is not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def jpeg_size(data):
    """(width, height) from a JPEG's first frame header, or None."""
    if len(data) < 3 or data[:3] != b"\xff\xd8\xff":
        return None
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", data[at + 5:at + 9])
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)

    with open(SRC, "rb") as fh:
        data = fh.read()
    size = png_size(data) or jpeg_size(data)
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"picture cap: entry.png is {len(data):,} bytes (max {MAX_BYTES:,})")
    if size is None:
        problems.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > MAX_W or size[1] > MAX_H:
        problems.append(f"picture cap: entry.png is {size[0]}x{size[1]} pixels (max {MAX_W}x{MAX_H})")
    for line in problems:
        print(line, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
