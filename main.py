"""The Cat Clearly Did Not Knock Over That Mug.

Ships the finished 1024x1024 picture beside this file and copies it to
/output/entry.png. Standard library only, so it runs under the grader's
python3 -P -s exactly as it runs here: no imports beyond os/shutil, and
the source path is resolved from this file, never from sys.path.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
