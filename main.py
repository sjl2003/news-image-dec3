#!/usr/bin/env python3
"""Entry program for make.fun bounty 'Sum up 3 December's world news in one image'.

Deterministic, no network: copies the bundled infographic (entry.png,
1024x1024 PNG, held in this repository) to /output/entry.png.
Running it twice writes the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
