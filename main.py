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


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "entry.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
