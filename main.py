#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261204 (V5).

The World in One Day - Friday 4 December 2026: a 1024x1024 newspaper
front page with 29 sourced stories and 13 drawn scenes. V5 keeps V2's
story content word for word (the highest-scoring version so far, dev
rate 0.980237) with only two factual updates - the Kyiv card now
mourns 13 with the day of mourning, and the closing strip adds the
KOSPI close - and improves only the visuals: a stronger masthead, a
livelier lead illustration, and more recognisable scenes.

This program validates the bundled entry.png (a whole PNG, at most
1 MiB, exactly 1024x1024, sha256 recorded below) and copies it to the
output directory as entry.png. Standard library only.
"""
import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

ENTRY_NAME = "entry.png"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
# Filled in once the final poster render is sealed.
EXPECTED_SHA256 = "f32f99ba915902dd26acc297254d2c665f4b316f18b68174ff10b8e3b5fcde7f"
# A real 1024x1024 front page compresses to far more than this; a
# near-blank PNG must not pass as the entry poster.
MIN_IDAT_BYTES = 10_000

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


class EntryProblem(Exception):
    """Raised when the bundled image fails a validation check."""


def walk_chunks(data):
    """Yield (name, payload, crc_ok) for every chunk in a PNG byte
    string, in file order. Raises EntryProblem on structural damage."""
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        raise EntryProblem("not a PNG file (bad magic bytes)")
    pos = 8
    while pos < len(data):
        if pos + 8 > len(data):
            raise EntryProblem("truncated chunk header at offset %d" % pos)
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        name = data[pos + 4:pos + 8].decode("latin-1")
        end = pos + 8 + length + 4
        if end > len(data):
            raise EntryProblem("truncated %s chunk at offset %d"
                               % (name, pos))
        payload = data[pos + 8:pos + 8 + length]
        (stored_crc,) = struct.unpack(">I", data[end - 4:end])
        expect = zlib.crc32(name.encode("latin-1") + payload) & 0xFFFFFFFF
        yield name, payload, stored_crc == expect
        pos = end


def inspect_png(data):
    """Return (problems, digest, chunk names). An empty problems list
    means the image is a valid entry poster."""
    problems = []
    if len(data) > MAX_BYTES:
        problems.append("file is %d bytes, over the 1 MiB limit"
                        % len(data))
    digest = hashlib.sha256(data).hexdigest()
    if EXPECTED_SHA256 and digest != EXPECTED_SHA256:
        problems.append("sha256 %s does not match the recorded %s"
                        % (digest, EXPECTED_SHA256))
    try:
        chunks = list(walk_chunks(data))
    except EntryProblem as exc:
        return problems + [str(exc)], digest, []
    names = [name for name, _payload, _ok in chunks]
    for name, _payload, ok in chunks:
        if not ok:
            problems.append("chunk %s has a bad CRC" % name)
    if not names or names[0] != "IHDR":
        problems.append("first chunk is not IHDR")
    if not names or names[-1] != "IEND":
        problems.append("last chunk is not IEND")
    idat_bytes = sum(len(p) for n, p, _o in chunks if n == "IDAT")
    if idat_bytes == 0:
        problems.append("no IDAT image data found")
    if 0 < idat_bytes < MIN_IDAT_BYTES:
        problems.append("IDAT payload is only %d bytes, too small for "
                        "a real 1024x1024 poster" % idat_bytes)
    if names and names[0] == "IHDR":
        ihdr = chunks[0][1]
        if len(ihdr) != 13:
            problems.append("IHDR is %d bytes, expected 13" % len(ihdr))
        else:
            width, height, depth, colour = struct.unpack(">IIBB",
                                                         ihdr[:10])
            compression, filter_method, interlace = struct.unpack(
                ">BBB", ihdr[10:13])
            if (compression, filter_method, interlace) != (0, 0, 0):
                problems.append("IHDR uses compression=%d filter=%d "
                                "interlace=%d, expected 0/0/0"
                                % (compression, filter_method, interlace))
            if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
                problems.append("image is %dx%d, expected %dx%d"
                                % (width, height, EXPECTED_WIDTH,
                                   EXPECTED_HEIGHT))
            if depth != 8:
                problems.append("bit depth is %d, expected 8" % depth)
            if colour != 2:
                problems.append("colour type is %d, expected 2 (RGB)"
                                % colour)
    return problems, digest, names


def main():
    here = Path(__file__).resolve().parent
    source = here / ENTRY_NAME
    if not source.is_file():
        print("missing %s next to main.py" % ENTRY_NAME, file=sys.stderr)
        return 1
    data = source.read_bytes()
    problems, digest, names = inspect_png(data)
    if problems:
        for problem in problems:
            print("INVALID: " + problem, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / ENTRY_NAME
    dest.write_bytes(data)
    print("chunks: %s" % " ".join(names))
    print("wrote %s %d bytes sha256=%s" % (dest, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
