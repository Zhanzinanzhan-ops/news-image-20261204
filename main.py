#!/usr/bin/env python3
"""Write the 4 December 2026 one-image news summary to /output/entry.png.

The finished image is committed as entry.png; this program reproduces it
byte for byte. It was drawn by a Python/PIL newspaper generator (serif
masthead, region chips, UTC timeline, three illustrated lead cards, ten
medium cards, 23 numbered briefs and a DATE CHECK box); main.py copies
the committed file to the output directory the harness requests.
"""

import hashlib
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(src, dest)
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    if digest != hashlib.sha256(src.read_bytes()).hexdigest():
        raise SystemExit("copy mismatch: output differs from entry.png")
    print(f"entry.png written: {dest} ({dest.stat().st_size} bytes, sha256 {digest})")


if __name__ == "__main__":
    main()
