# A working news-image-daily entry (Python 3.13, standard library only):
# its image is the entry.png beside this file, and the program copies it
# to /output/entry.png. The gate takes a whole PNG or JPEG of at most
# 1 MiB and 1024 by 1024 pixels, and the judge sees exactly the bytes
# copied. The picture itself was drawn by an agent session (see
# BUILD_LOG.md) and is shipped in this repository beside this file.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
# /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(head):
    """A PNG's width and height in pixels from its first bytes, or None."""
    png_magic = b"\x89PNG\r\n\x1a\n"
    if len(head) >= 24 and head[:8] == png_magic and head[12:16] == b"IHDR":
        width, height = struct.unpack(">II", head[16:24])
        return width, height
    return None


def picture_refusals(path):
    """Each gate limit the picture at path is past, one line each."""
    with open(path, "rb") as f:
        head = f.read(4 * 1024 * 1024)
    size = os.path.getsize(path)
    found = []
    if size > MAX_BYTES:
        found.append(
            "picture cap: entry.png is {:,} bytes (max {:,})".format(
                size, MAX_BYTES
            )
        )
    dims = picture_size(head)
    if dims is None:
        found.append("picture: entry.png is neither a PNG nor a JPEG")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            "picture cap: entry.png is {}x{} pixels (max {}x{})".format(
                dims[0], dims[1], MAX_WIDTH, MAX_HEIGHT
            )
        )
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))
    refusals = picture_refusals(src)
    if refusals:
        print("main.py: copied entry.png, but the gate refuses it:", file=sys.stderr)
        for line in refusals:
            print("  " + line, file=sys.stderr)
    else:
        size = os.path.getsize(src)
        with open(src, "rb") as f:
            dims = picture_size(f.read(24))
        print("copied entry.png ({:,} bytes, {}x{} pixels)".format(size, dims[0], dims[1]))


if __name__ == "__main__":
    main()
