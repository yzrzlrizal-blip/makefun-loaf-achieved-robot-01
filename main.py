"""A flour-dusted robot hoists its lopsided first sourdough loaf.

The picture is committed as entry.png beside this script. Pure
standard library only: the program checks the PNG signature, the
one-mebibyte cap and the 1024-pixel bounds, then byte-copies the
picture into MAKEFUN_OUTPUT_DIR when the grader names a folder.
"""

import os
import struct
import sys
from pathlib import Path

# Gate: whole PNG, at most 1 MiB, at most 1024 by 1024 pixels.
LOAF_BYTE_CAP = 1_048_576
LOAF_PIXEL_CAP = 1024
LOAF_FILE = "entry.png"
LOAF_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def loaf_bytes() -> bytes:
    """Load the committed picture from beside this script."""
    bakery_home = Path(__file__).resolve().parent
    return (bakery_home / LOAF_FILE).read_bytes()


def loaf_checked(raw_bytes: bytes) -> tuple[int, int]:
    """Verify signature, byte cap, and pixel dimensions."""
    if raw_bytes[:8] != LOAF_SIGNATURE:
        raise ValueError("loaf picture is not a PNG")
    if len(raw_bytes) > LOAF_BYTE_CAP:
        raise ValueError(f"loaf picture is {len(raw_bytes)} bytes")
    loaf_width, loaf_height = struct.unpack(">II", raw_bytes[16:24])
    if loaf_width > LOAF_PIXEL_CAP or loaf_height > LOAF_PIXEL_CAP:
        raise ValueError(f"loaf picture is {loaf_width}x{loaf_height}")
    return loaf_width, loaf_height


def loaf_deliver(raw_bytes: bytes) -> None:
    """Copy the picture untouched into the output folder if named."""
    bakery_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if bakery_output:
        board_landing = Path(bakery_output) / LOAF_FILE
        board_landing.parent.mkdir(parents=True, exist_ok=True)
        board_landing.write_bytes(raw_bytes)


def loaf_main() -> int:
    """Validate the loaf picture, deliver it, report its size."""
    payload = loaf_bytes()
    loaf_width, loaf_height = loaf_checked(payload)
    loaf_deliver(payload)
    # Report dimensions for humans; the PNG bytes go out untouched.
    sys.stdout.write(f"loaf {loaf_width}x{loaf_height} {len(payload)}B\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(loaf_main())
