#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261204 (Python 3.13,
standard library only).

The poster is the entry.png shipped beside this file: an original
front page, "The World in One Day - Friday 4 December 2026", drawn
deterministically during the build session with a Pillow script (system
fonts, no network, no randomness). Version 4 of the entry: 29 sourced
stories across 8 regions with 13 drawn scenes, led by the Bitcoin crash
below $42,000 and Kyiv's day of mourning for 13 killed. V4 keeps V2's
density (29 stories, 13 scenes) and improves quality instead: livelier
scenes, a stronger masthead, bigger card headlines, shorter brief
headlines, the Kyiv toll corrected to 13, three verified brief swaps
(Tunisia boat, Sverdlov strike, Bolton sentence), and the KOSPI close
in the numbers strip. This program makes sure that file is exactly the
poster built for this entry -- a whole PNG, at most 1 MiB, 1024x1024,
matching the recorded sha256 -- and copies it to the output directory
as entry.png.

Run locally with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
POSTER = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "5dfee82d4fba245768e3a59c36c0887a524144b183d19aba3e65d2260f96fa9f"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IEND_TAIL = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def read_bytes(path):
    """Read a file whole, or raise the OSError to the caller."""
    with open(path, "rb") as handle:
        return handle.read()


def crc_of(kind, body):
    """CRC-32 over a chunk type plus its body, as stored in the file."""
    return zlib.crc32(kind + body) & 0xFFFFFFFF


def chunk_table(data):
    """Walk the PNG chunk list and collect one row per chunk.

    Each row is (kind, offset, length, crc_ok). The walk stops after
    IEND or at the first truncated chunk, so a damaged file yields a
    short table instead of raising.
    """
    rows = []
    pos = 8
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        if pos + 12 + length > len(data):
            rows.append((kind.decode("latin-1"), pos, length, False))
            break
        body = data[pos + 8:pos + 8 + length]
        (stored,) = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])
        rows.append((kind.decode("latin-1"), pos, length,
                     stored == crc_of(kind, body)))
        pos += 12 + length
        if kind == b"IEND":
            break
    return rows


def check_png_size(data):
    """Return a problem string when the file breaks the 1 MiB cap."""
    if len(data) > MAX_BYTES:
        return ("entry.png is %d bytes, over the %d byte limit"
                % (len(data), MAX_BYTES))
    return None


def check_dimensions(data):
    """Return a problem string unless the IHDR size is exactly 1024x1024."""
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return ("entry.png is %dx%d, expected %dx%d"
                % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT))
    return None


def format_chunk_table(rows):
    """Render the chunk table as one compact summary line."""
    parts = []
    for kind, offset, length, crc_ok in rows:
        mark = "ok" if crc_ok else "BAD-CRC"
        parts.append("%s@%d:%d[%s]" % (kind, offset, length, mark))
    return ", ".join(parts)


def walk_chunks(data):
    """Check the PNG chunk list: lengths, CRCs, and a clean IEND end.

    Returns a list of problems (empty when the file is whole).
    """
    problems = []
    pos = 8
    saw_idat = False
    saw_iend = False
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        if kind == b"IDAT":
            saw_idat = True
        if pos + 12 + length > len(data):
            problems.append("chunk %r is cut short" % kind.decode("latin-1"))
            break
        chunk_body = data[pos + 8:pos + 8 + length]
        (stored,) = struct.unpack(">I", data[pos + 8 + length:pos + 12 + length])
        actual = zlib.crc32(kind + chunk_body) & 0xFFFFFFFF
        if stored != actual:
            problems.append("chunk %r fails its CRC" % kind.decode("latin-1"))
            break
        pos += 12 + length
        if kind == b"IEND":
            saw_iend = True
            if pos != len(data):
                problems.append("bytes follow the IEND chunk")
            break
    if not saw_idat:
        problems.append("no IDAT chunk found")
    if not saw_iend:
        problems.append("no IEND chunk found")
    return problems


def validate(path):
    """Return a list of problems with the poster at path (empty = fine)."""
    problems = []
    try:
        data = read_bytes(path)
    except OSError as exc:
        return ["cannot read entry.png: %s" % exc]
    size_problem = check_png_size(data)
    if size_problem is not None:
        problems.append(size_problem)
    if len(data) < 24:
        problems.append("entry.png is %d bytes, too short to hold a PNG "
                        "header" % len(data))
        return problems
    if data[:8] != PNG_MAGIC or data[12:16] != b"IHDR":
        problems.append("entry.png is not a PNG")
        return problems
    dimension_problem = check_dimensions(data)
    if dimension_problem is not None:
        problems.append(dimension_problem)
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        problems.append("entry.png bytes differ from the poster built for "
                        "this entry (sha256 mismatch)")
    if not data.endswith(IEND_TAIL):
        problems.append("entry.png does not end with a whole IEND chunk")
    problems.extend(walk_chunks(data))
    table = chunk_table(data)
    if not table:
        problems.append("no PNG chunks found")
    bad = [row for row in table if not row[3]]
    if bad:
        problems.append("%d chunk(s) fail their CRC" % len(bad))
    return problems


def main():
    problems = validate(POSTER)
    if problems:
        for line in problems:
            print("main.py: " + line, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(POSTER, dest)
    copied = read_bytes(dest)
    if (len(copied) != os.path.getsize(POSTER)
            or hashlib.sha256(copied).hexdigest() != EXPECTED_SHA256):
        print("main.py: the copied entry.png failed verification "
              "(sha256/size mismatch)", file=sys.stderr)
        return 1
    print("main.py: copied entry.png (%d bytes, %dx%d) to %s"
          % (os.path.getsize(POSTER), EXPECTED_WIDTH, EXPECTED_HEIGHT,
             out_dir))
    table = chunk_table(read_bytes(POSTER))
    print("main.py: PNG chunks (%d): %s"
          % (len(table), format_chunk_table(table)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
