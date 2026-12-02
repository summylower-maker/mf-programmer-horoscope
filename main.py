#!/usr/bin/env python3
"""Entry point: write the one-line entry to /output/entry.txt."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.txt"
    dst = out_dir / "entry.txt"
    # Normalize: exactly one trailing newline, however entry.txt ends.
    text = src.read_text(encoding="utf-8").rstrip("\r\n")
    dst.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
