#!/usr/bin/env python3
"""Grader entrypoint for news-image-20261205 (final).

Copies the committed front-page image (art/entry.png) to the output
directory as entry.png. Standard library only, no network, and the
same bytes on every run. The image sums up world news of Saturday,
5 December 2026; art/make_image.py renders it at build time.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "art", "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))
