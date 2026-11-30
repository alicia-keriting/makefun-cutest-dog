"""make.fun entry: write the finished entry image to /output/entry.png.

The picture is a 1024x1024 JPEG the build produced; this program only places it
where the harness asks for it, byte for byte, so both runs agree.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.jpg"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(IMAGE, out_dir / "entry.png")


if __name__ == "__main__":
    main()
