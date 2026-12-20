"""The Getaway Driver: wordless snack-heist picture for make.fun.

Copies the bundled entry.png (read from beside this file) into the
output directory the grader provides via MAKEFUN_OUTPUT_DIR.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise FileNotFoundError(f"bundled picture missing: {source}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    if os.path.getsize(destination) != os.path.getsize(source):
        raise OSError("copied picture does not match the bundled original")


if __name__ == "__main__":
    main()
