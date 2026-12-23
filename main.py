"""The Cat Clearly Did Not Knock Over That Mug.

Ships the finished 1024x1024 picture beside this file and copies it to
/output/entry.png. Standard library only, so it runs under the grader's
python3 -P -s exactly as it runs here: no imports beyond os/shutil, and
the source path is resolved from this file, never from sys.path.
"""

import os
import shutil


def check_picture(source):
    """Refuse to ship anything the gate would reject outright."""
    size = os.path.getsize(source)
    if size == 0 or size > 1048576:
        raise ValueError(f"entry picture is {size} bytes, gate allows 1..1048576")
    with open(source, "rb") as handle:
        magic = handle.read(8)
    is_jpeg = magic[:3] == b"\xff\xd8\xff"
    is_png = magic == b"\x89PNG\r\n\x1a\n"
    if not (is_jpeg or is_png):
        raise ValueError("entry picture is neither a whole JPEG nor a PNG")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_picture(source)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
