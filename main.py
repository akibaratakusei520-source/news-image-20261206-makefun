"""Copy the finished poster into the grader's output directory.

Reads entry.png from this repository, checks it is a well-formed PNG that
fits the competition limits (at most 1024x1024 pixels, at most 1 MiB), and
writes the same bytes to MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Standard library only; no network, no randomness, no side effects beyond
the one output file.
"""

import os
import struct
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
TARGET_NAME = "entry.png"
MAX_SIDE = 1024
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


class PosterProblem(Exception):
    """Raised when the bundled poster fails a gate check."""


def here() -> Path:
    return Path(__file__).resolve().parent


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def read_source() -> bytes:
    source = here() / SOURCE_NAME
    if not source.is_file():
        raise PosterProblem(f"bundled poster missing: {source}")
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise PosterProblem(
            f"bundled poster is {len(data)} bytes, over the {MAX_BYTES} byte cap"
        )
    return data


def png_dimensions(data: bytes) -> tuple[int, int]:
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        raise PosterProblem("bundled poster does not start with a PNG signature")
    chunk_len, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or chunk_len != 13:
        raise PosterProblem("bundled poster's first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width < 1 or height < 1:
        raise PosterProblem(f"bundled poster has impossible size {width}x{height}")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise PosterProblem(
            f"bundled poster is {width}x{height}, over the {MAX_SIDE}x{MAX_SIDE} cap"
        )
    return width, height


def deliver(data: bytes) -> Path:
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / TARGET_NAME
    target.write_bytes(data)
    return target


def run() -> int:
    try:
        payload = read_source()
        width, height = png_dimensions(payload)
    except PosterProblem as problem:
        print(f"poster rejected: {problem}", file=sys.stderr)
        return 1
    target = deliver(payload)
    print(
        f"poster delivered: {target} "
        f"({width}x{height}, {len(payload)} bytes)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
