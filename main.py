"""Write the entry picture: a tiny flour-dusted kitchen robot proudly
holding a hilariously lopsided sourdough loaf.

The picture ships in this repository as assets/entry.jpg (1024x1024 JPEG,
under the 1 MiB gate); the program copies it byte for byte to
/output/entry.png, which the gate accepts as a whole JPEG image.
"""

import os
import shutil
import sys

# Keep this repository importable when run as `python3 -P -s main.py`.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def check_gate(path: str) -> None:
    """Fail loudly rather than ship a picture the gate would refuse:
    a whole JPEG of at most 1 MiB, starting with the JPEG magic bytes."""
    size = os.path.getsize(path)
    if size > 1_048_576:
        raise SystemExit(f"entry picture is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as handle:
        magic = handle.read(2)
    if magic != b"\xff\xd8":
        raise SystemExit("entry picture is not a JPEG")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "entry.jpg")
    check_gate(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
