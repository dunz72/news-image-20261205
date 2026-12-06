#!/usr/bin/env python3
"""Ship the pre-rendered entry.png to the grader output directory.

Stdlib only: the grading image ships without Pillow, so this script
renders nothing. The picture is produced locally by render.py and
stored in this repo as entry.png, next to a one-line summary in
entry.txt. This file only copies the picture into
$MAKEFUN_OUTPUT_DIR after checking it: PNG magic bytes, a real IHDR
chunk at exactly 1024 by 1024, the 1 MiB size ceiling, the expected
SHA-256 digest, and a non-empty summary naming 5 December 2026.
"""
import hashlib
import os
import sys

EXPECTED_SHA256 = "e0c35fdab9631c8839b10f154faa14fb6a29bb712b8707f0ff3e3c50e0861982"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
DAY_LABEL = "5 December 2026"
FILE_NAME = "entry.png"
SUMMARY_NAME = "entry.txt"


def abort(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_bytes(path, what):
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:
        abort("cannot read %s (%s): %s" % (what, path, exc))


def read_text(path, what):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError as exc:
        abort("cannot read %s (%s): %s" % (what, path, exc))


def verify_picture(blob):
    if blob[:8] != PNG_MAGIC:
        abort("entry.png lacks the PNG signature")
    if len(blob) < 33 or blob[12:16] != b"IHDR":
        abort("entry.png has no IHDR chunk")
    width = int.from_bytes(blob[16:20], "big")
    height = int.from_bytes(blob[20:24], "big")
    if width != 1024 or height != 1024:
        abort("entry.png is %dx%d, expected 1024x1024" % (width, height))
    if len(blob) > MAX_BYTES:
        abort("entry.png is %d bytes, above the 1 MiB limit" % len(blob))
    digest = hashlib.sha256(blob).hexdigest()
    if digest != EXPECTED_SHA256:
        abort("entry.png sha256 mismatch: got %s" % digest)
    return digest


def verify_summary(text):
    summary = text.strip()
    if not summary:
        abort("entry.txt is empty")
    if DAY_LABEL not in summary:
        abort("entry.txt does not name the day (5 December 2026)")
    return summary


def run():
    base = os.path.dirname(os.path.abspath(__file__))
    blob = read_bytes(os.path.join(base, FILE_NAME), "entry.png")
    digest = verify_picture(blob)
    summary = verify_summary(read_text(os.path.join(base, SUMMARY_NAME), "entry.txt"))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, FILE_NAME)
    try:
        with open(target, "wb") as handle:
            handle.write(blob)
    except OSError as exc:
        abort("cannot write %s: %s" % (target, exc))
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(blob), digest))
    print("day: " + summary)


if __name__ == "__main__":
    run()
