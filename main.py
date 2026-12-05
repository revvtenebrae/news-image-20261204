#!/usr/bin/env python3
"""Entry program for the make.fun bounty news-image-20261204 (V6).

The World in One Day - Friday 4 December 2026: a 1024x1024 newspaper
front page with 23 sourced stories, 13 drawn scenes and a world map
panel with numbered markers, following the pattern the current Top 5
uses - fewer stories, a map and a date check. The story content is
V2's list, word for word, reduced from 29 to 23 by dropping the six
most local items, with V5's two factual corrections kept (Kyiv mourns
13, day of mourning 4 December; KOSPI -5.01% in the closing strip).

This program checks the bundled entry.png thoroughly - PNG magic,
chunk table with CRCs, IHDR geometry (1024x1024, 8-bit RGB,
non-interlaced), a decompressed-pixel-data size check, a minimum
IDAT size so a near-blank image cannot pass, and the recorded sha256
- then copies it to the output directory as entry.png. Standard
library only, no network, no randomness.
"""
import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

IMAGE_FILE = "entry.png"
SIZE_LIMIT = 1_048_576
WANT_WIDTH = 1024
WANT_HEIGHT = 1024
WANT_DEPTH = 8
WANT_COLOUR = 2
# A genuine 1024x1024 front page carries far more compressed image
# data than this floor; anything below it is not our poster.
IDAT_FLOOR = 10_000
# Raw scanlines for 1024x1024 RGB at 8 bits: one filter byte per row
# plus three bytes per pixel.
RAW_PIXEL_BYTES = WANT_HEIGHT * (1 + WANT_WIDTH * 3)
# Filled in once the final poster render is sealed (second pass below).
RECORDED_SHA256 = "3af83ffeeea8445dee66524cc2c4137b799fa4a936594f28433d88b9315beff4"

MAGIC = b"\x89PNG\r\n\x1a\n"


class PosterError(Exception):
    """A structural defect in the bundled PNG."""


class Chunk:
    """One PNG chunk: its name, payload and stored-CRC verdict."""

    def __init__(self, name, payload, crc_ok):
        self.name = name
        self.payload = payload
        self.crc_ok = crc_ok


def scan_chunks(blob):
    """Walk the PNG chunk table, yielding Chunk objects in file order.

    Raises PosterError on a bad magic, a truncated header or a chunk
    that runs past the end of the file.
    """
    if len(blob) < 8 or blob[:8] != MAGIC:
        raise PosterError("bad PNG magic bytes")
    cursor = 8
    while cursor < len(blob):
        if cursor + 8 > len(blob):
            raise PosterError("truncated chunk header at byte %d" % cursor)
        (size,) = struct.unpack(">I", blob[cursor:cursor + 4])
        name = blob[cursor + 4:cursor + 8].decode("latin-1")
        body_start = cursor + 8
        body_end = body_start + size
        if body_end + 4 > len(blob):
            raise PosterError("chunk %s overruns the file" % name)
        payload = blob[body_start:body_end]
        (stored,) = struct.unpack(">I", blob[body_end:body_end + 4])
        expect = zlib.crc32(name.encode("latin-1") + payload) & 0xFFFFFFFF
        yield Chunk(name, payload, stored == expect)
        cursor = body_end + 4


def read_header(payload):
    """Decode an IHDR payload into a dict of its fields."""
    if len(payload) != 13:
        raise PosterError("IHDR payload is %d bytes, expected 13"
                          % len(payload))
    width, height, depth, colour = struct.unpack(">IIBB", payload[:10])
    comp, filt, interlace = struct.unpack(">BBB", payload[10:13])
    return {"width": width, "height": height, "depth": depth,
            "colour": colour, "compression": comp, "filter": filt,
            "interlace": interlace}


def check_poster(blob):
    """Return (errors, info). Empty errors means the poster is valid."""
    errors = []
    info = {}
    if len(blob) > SIZE_LIMIT:
        errors.append("poster is %d bytes, over the 1 MiB limit"
                      % len(blob))
    digest = hashlib.sha256(blob).hexdigest()
    info["sha256"] = digest
    if RECORDED_SHA256 != "PLACEHOLDER" and digest != RECORDED_SHA256:
        errors.append("sha256 %s does not match the recorded value %s"
                      % (digest, RECORDED_SHA256))
    try:
        chunks = list(scan_chunks(blob))
    except PosterError as exc:
        return errors + [str(exc)], info
    info["chunks"] = [c.name for c in chunks]
    bad_crc = [c.name for c in chunks if not c.crc_ok]
    if bad_crc:
        errors.append("chunks with bad CRC: %s" % ", ".join(bad_crc))
    if not chunks or chunks[0].name != "IHDR":
        errors.append("first chunk is not IHDR")
    if not chunks or chunks[-1].name != "IEND":
        errors.append("last chunk is not IEND")
    if sum(1 for c in chunks if c.name == "IHDR") != 1:
        errors.append("poster must contain exactly one IHDR chunk")
    if "IEND" in info["chunks"] and info["chunks"].index("IEND") != len(chunks) - 1:
        errors.append("chunks found after IEND")
    if len(chunks) < 3:
        errors.append("chunk table has only %d chunks" % len(chunks))
    idat_total = 0
    raw = bytearray()
    for chunk in chunks:
        if chunk.name == "IDAT":
            idat_total += len(chunk.payload)
            raw.extend(chunk.payload)
    if idat_total == 0:
        errors.append("no IDAT image data found")
    elif idat_total < IDAT_FLOOR:
        errors.append("IDAT payload is only %d bytes, too small for a "
                      "real 1024x1024 poster" % idat_total)
    if chunks and chunks[0].name == "IHDR":
        try:
            head = read_header(chunks[0].payload)
        except PosterError as exc:
            errors.append(str(exc))
            head = None
        if head is not None:
            if (head["width"], head["height"]) != (WANT_WIDTH, WANT_HEIGHT):
                errors.append("image is %dx%d, expected %dx%d"
                              % (head["width"], head["height"],
                                 WANT_WIDTH, WANT_HEIGHT))
            if head["depth"] != WANT_DEPTH:
                errors.append("bit depth is %d, expected 8"
                              % head["depth"])
            if head["colour"] != WANT_COLOUR:
                errors.append("colour type is %d, expected 2 (RGB)"
                              % head["colour"])
            if (head["compression"], head["filter"],
                    head["interlace"]) != (0, 0, 0):
                errors.append("IHDR compression/filter/interlace is "
                              "%d/%d/%d, expected 0/0/0"
                              % (head["compression"], head["filter"],
                                 head["interlace"]))
            if (head["width"], head["height"]) == (WANT_WIDTH, WANT_HEIGHT) \
                    and head["colour"] == WANT_COLOUR \
                    and head["depth"] == WANT_DEPTH:
                try:
                    pixels = zlib.decompress(bytes(raw))
                except zlib.error as exc:
                    errors.append("IDAT data does not decompress: %s" % exc)
                else:
                    if len(pixels) != RAW_PIXEL_BYTES:
                        errors.append("decompressed image is %d bytes, "
                                      "expected %d for 1024x1024 RGB"
                                      % (len(pixels), RAW_PIXEL_BYTES))
    return errors, info


def run():
    here = Path(__file__).resolve().parent
    source = here / IMAGE_FILE
    if not source.is_file():
        print("missing %s next to main.py" % IMAGE_FILE, file=sys.stderr)
        return 1
    blob = source.read_bytes()
    errors, info = check_poster(blob)
    if errors:
        for problem in errors:
            print("INVALID: " + problem, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / IMAGE_FILE
    target.write_bytes(blob)
    print("chunks: %s" % " ".join(info["chunks"]))
    print("wrote %s %d bytes sha256=%s"
          % (target, len(blob), info["sha256"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
