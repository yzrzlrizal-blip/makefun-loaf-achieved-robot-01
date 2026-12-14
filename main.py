"""Loaf Achieved, Board and All: flour-dusted robot picture entry.

When MAKEFUN_OUTPUT_DIR is set, byte-copies the committed entry.png
there exactly as committed (pure stdlib, no image libraries). The
gate is a whole PNG of at most 1 MiB and 1024 by 1024 pixels; the
size is checked here, the pixels were fixed at build time.
"""

import os
import struct
import sys
from pathlib import Path

ENTRY_NAME = "entry.png"
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def load_entry(folder: Path) -> bytes:
    """Return the raw bytes of the committed picture."""
    return (folder / ENTRY_NAME).read_bytes()


def check_gate(raw: bytes) -> tuple[int, int]:
    """Confirm PNG signature, byte cap, and pixel dimensions."""
    if not raw.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG")
    if len(raw) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(raw)} bytes, over {MAX_BYTES}")
    width, height = struct.unpack(">II", raw[16:24])
    if width > 1024 or height > 1024:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")
    return width, height


def write_output(raw: bytes) -> Path | None:
    """Byte-copy the picture into MAKEFUN_OUTPUT_DIR when it is set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not output_dir:
        return None
    destination = Path(output_dir) / ENTRY_NAME
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    return destination


def main() -> int:
    folder = Path(__file__).resolve().parent
    raw = load_entry(folder)
    width, height = check_gate(raw)
    write_output(raw)
    sys.stdout.write(f"entry.png: {width}x{height}, {len(raw)} bytes\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
