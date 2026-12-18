"""Ta-Da! The Lopsided Loaf.

A tiny, earnest kitchen robot, dusted in flour, proudly holds up one
enormous, hilariously lopsided sourdough loaf: one half ballooned into a
golden dome, the other collapsed into pale, wrinkly folds.

The entry program validates the shipped 1024x1024 picture and writes it
to /output/entry.png exactly as the bounty gate expects. It uses only
the Python standard library, reads nothing from the network, and is
fully deterministic: two runs produce byte-identical output.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024


def read_asset(path):
    with open(path, "rb") as handle:
        return handle.read()


def png_dimensions(data):
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("asset is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("asset PNG has no IHDR chunk first")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def validate(data):
    if len(data) > MAX_BYTES:
        raise ValueError("entry image exceeds the 1 MiB gate")
    width, height = png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry image is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if b"IEND" not in data[-32:]:
        raise ValueError("entry image PNG is truncated (no IEND)")
    return width, height


def write_entry(data):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "wb") as handle:
        handle.write(data)
    os.chmod(OUTPUT_FILE, 0o644)


def main():
    data = read_asset(ASSET)
    width, height = validate(data)
    write_entry(data)
    digest = hashlib.sha256(data).hexdigest()
    print(
        "Ta-Da! The Lopsided Loaf: wrote %s (%dx%d, %d bytes, sha256 %s)"
        % (OUTPUT_FILE, width, height, len(data), digest)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
