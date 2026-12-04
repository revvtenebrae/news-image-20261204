#!/usr/bin/env python3
"""News-image entry for make.fun bounty news-image-20261204 (Python 3.13,
standard library only).

The poster is the entry.png beside this file: an original front page,
"The World in One Day - Friday 4 December 2026", drawn deterministically
during the build session with a Pillow script (system fonts, no network, no
randomness). This program checks that the file is exactly that poster
(whole PNG, at most 1 MiB, 1024x1024, expected sha256) and copies it to the
output directory as entry.png.

Run locally with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "f5fa4d403d7f3dbe2c8ce4e7c496eee8df518c1bcefc2c2887470b12d1e1e98e"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576


def check_png(path):
    """Return a list of gate problems with the PNG at path (empty = fine)."""
    problems = []
    with open(path, "rb") as f:
        head = f.read(33)
        f.seek(0, os.SEEK_END)
        size = f.tell()
    if size > MAX_BYTES:
        problems.append("picture cap: entry.png is %d bytes (max %d)"
                        % (size, MAX_BYTES))
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        problems.append("picture: entry.png is not a PNG")
        return problems
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        problems.append("picture cap: entry.png is %dx%d pixels "
                        "(expected %dx%d)"
                        % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT))
    with open(path, "rb") as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        problems.append("picture: entry.png bytes differ from the poster "
                        "built for this entry (sha256 mismatch)")
    if not data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"):
        problems.append("picture: entry.png does not end with a whole IEND "
                        "chunk")
    # Walk every PNG chunk and check its CRC, so a truncated or corrupt
    # file is caught here instead of at the gate.
    pos = 8
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        if pos + 12 + length > len(data):
            problems.append("picture: entry.png chunk %r is truncated"
                            % ctype.decode("latin-1"))
            break
        crc = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])[0]
        if zlib.crc32(ctype + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF != crc:
            problems.append("picture: entry.png chunk %r fails its CRC"
                            % ctype.decode("latin-1"))
            break
        pos += 12 + length
        if ctype == b"IEND":
            if pos != len(data):
                problems.append("picture: entry.png has bytes after IEND")
            break
    else:
        problems.append("picture: entry.png has no IEND chunk")
    return problems


def main():
    problems = check_png(SOURCE)
    if problems:
        for line in problems:
            print("main.py: " + line, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # Re-read the copy and verify it byte-for-byte, so a partial or
    # corrupt write is caught here instead of silently shipped.
    with open(dest, "rb") as f:
        copied = f.read()
    if (len(copied) != os.path.getsize(SOURCE)
            or hashlib.sha256(copied).hexdigest() != EXPECTED_SHA256):
        print("main.py: copied entry.png failed verification "
              "(sha256/size mismatch)", file=sys.stderr)
        return 1
    print("main.py: copied entry.png (%d bytes, %dx%d) to %s"
          % (os.path.getsize(SOURCE), EXPECTED_WIDTH, EXPECTED_HEIGHT,
             out_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
