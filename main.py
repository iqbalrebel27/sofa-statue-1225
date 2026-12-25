"""A Statue in the Snowdrift — one wordless image.

A golden retriever sits bolt-upright like a guest of honor in a
snowdrift of exploded sofa-cushion fluff, torn cushion shells on
both sides, a fluff beard and wig, paws crossed, chin up, eyes
innocently elsewhere. It never touched the sofa. Obviously.

The artwork (output/entry.png, 1024x1024) was generated with an
image model for this entry; this script verifies the gate format
(stdlib only: PNG signature, IHDR dimensions, size cap).
"""
import struct
from pathlib import Path

ENTRY = Path(__file__).parent / "output" / "entry.png"
MAX_BYTES = 1024 * 1024


def check(path=ENTRY):
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width, height = struct.unpack(">II", data[16:24])
    assert (width, height) == (1024, 1024), f"size {width}x{height}"
    assert len(data) <= MAX_BYTES, f"{len(data)} bytes over 1 MiB"
    return width, height, len(data)


TITLE = "A Statue in the Snowdrift"
# Thumbnail read (3s): gold statue-dog center, white fluff everywhere,
# red torn cushions left/right. Second read: fluff beard + wig,
# crossed paws, side-eye. No text anywhere in the image.

if __name__ == "__main__":
    w, h, n = check()
    print(f"{TITLE}: entry.png OK: {w}x{h}, {n} bytes")
