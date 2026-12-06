#!/usr/bin/env python3
"""Copy the bundled entry.png to the output directory (standard library only)."""
import os
import shutil
from pathlib import Path


def validate_png(path: Path) -> None:
    """Reject a truncated or wrongly sized image before copying it."""
    header = path.read_bytes()[:24]
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError(f"{path.name} is not a complete PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"{path.name} is {width}x{height}, expected 1024x1024")


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    validate_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
