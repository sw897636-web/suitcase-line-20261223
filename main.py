# SPDX-License-Identifier: MIT
"""One line from a suitcase after the trip, written to the output directory."""
import os

LINE = "My zipper pull is bent where you yanked me shut over three sweaters. In July. For a beach."
assert 1 <= len(LINE) <= 160 and "\n" not in LINE, "entry must be one line of 1-160 characters"
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
