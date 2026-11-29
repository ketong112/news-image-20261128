#!/usr/bin/env python3
"""Entry program: copy the pre-rendered front page to the output path.

The image (1024x1024 PNG, drawn for 28 November 2026) lives in this
repository as entry.png; this program only copies its bytes, so it needs
no network and no third-party module, and two runs write identical bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    source = HERE / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png is missing from the repository root")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print("wrote %s (%d bytes)" % (target, target.stat().st_size))


if __name__ == "__main__":
    main()
