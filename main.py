"""make.fun entry: write the finished entry image to /output/entry.png.

The picture is a 1024x1024 JPEG the build produced; this program only places it
where the harness asks for it, byte for byte, so both runs agree.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.jpg"
JPEG_MAGIC = b"\xff\xd8\xff"


def entry_image() -> Path:
    """The shipped picture, refused early if it is not the JPEG the build made."""
    if not IMAGE.is_file():
        raise SystemExit(f"missing picture: {IMAGE.name}")
    with IMAGE.open("rb") as handle:
        if handle.read(3) != JPEG_MAGIC:
            raise SystemExit(f"not a JPEG: {IMAGE.name}")
    return IMAGE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(entry_image(), target)
    if target.read_bytes()[:3] != JPEG_MAGIC:
        raise SystemExit("the written picture lost its JPEG header")


if __name__ == "__main__":
    main()
