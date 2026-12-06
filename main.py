#!/usr/bin/env python3
"""Entry program for make.fun's 'Sum up 6 December's world news in one image'.

Entry date: Sunday 6 December 2026.

The picture is entry.png beside this file, drawn by draw_poster.py; the
program copies it to the output directory the grader names
($MAKEFUN_OUTPUT_DIR, or /output inside the grader's container).
Standard library only, no network, deterministic: both runs write the
same bytes.

Limits enforced before copying: entry.png must be at most 1 MiB
(1048576 bytes) and at most 1024x1024 pixels.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

MAX_BYTES = 1048576
MAX_DIM = 1024


def check_png(path):
    """Read the PNG header and reject files that break the size limits."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path}: not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError(f"{path}: missing IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(
            f"{path}: dimensions {width}x{height} exceed the "
            f"{MAX_DIM}x{MAX_DIM} limit"
        )
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError(f"{path}: over the 1 MiB limit")
    return width, height


os.makedirs(OUT, exist_ok=True)
src = os.path.join(HERE, "entry.png")
width, height = check_png(src)
dst = os.path.join(OUT, "entry.png")
shutil.copyfile(src, dst)
assert os.path.getsize(src) == os.path.getsize(dst), "copy size mismatch"
assert open(dst, "rb").read(8) == b"\x89PNG\r\n\x1a\n", "not a PNG"
print("wrote", dst, os.path.getsize(dst), "bytes", f"({width}x{height})")
