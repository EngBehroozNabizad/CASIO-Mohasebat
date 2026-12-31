#!/usr/bin/env python3
"""Structural and render-level checks for the Persian exam booklet PDF."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageStat

pdf = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/EXAM_STUDY_BOOKLET.pdf")
if not pdf.is_file() or pdf.stat().st_size < 5000:
    raise SystemExit("FAIL: PDF missing or implausibly small")

info = subprocess.run(["pdfinfo", str(pdf)], check=True, text=True, capture_output=True).stdout
match = re.search(r"^Pages:\s+(\d+)", info, re.M)
if not match:
    raise SystemExit("FAIL: page count unavailable")
pages = int(match.group(1))
if pages < 1:
    raise SystemExit("FAIL: PDF has no pages")

text = subprocess.run(["pdftotext", str(pdf), "-"], check=True, text=True, capture_output=True).stdout
persian_chars = len(re.findall(r"[\u0600-\u06ff]", text))
if persian_chars < 300:
    raise SystemExit(f"FAIL: extracted Persian text too short ({persian_chars})")

fonts = subprocess.run(["pdffonts", str(pdf)], check=True, text=True, capture_output=True).stdout
if "Amiri" not in fonts:
    raise SystemExit("FAIL: expected Amiri font is not embedded/referenced")

with tempfile.TemporaryDirectory(prefix="booklet-render-") as tmp:
    prefix = str(Path(tmp) / "page")
    subprocess.run(["pdftoppm", "-png", "-r", "90", str(pdf), prefix], check=True, capture_output=True)
    images = sorted(Path(tmp).glob("page-*.png"))
    if len(images) != pages:
        raise SystemExit(f"FAIL: rendered {len(images)} images for {pages} pages")
    for page_no, path in enumerate(images, 1):
        with Image.open(path).convert("L") as im:
            stat = ImageStat.Stat(im)
            nonwhite = sum(1 for p in im.resize((120, 160)).getdata() if p < 245) / (120 * 160)
            if stat.stddev[0] < 2.0 or nonwhite < 0.001:
                raise SystemExit(f"FAIL: page {page_no} appears blank")

print(f"PASS: pages={pages}; rendered_pages={len(images)}; extracted_persian_chars={persian_chars}; Amiri_font=present")
print(f"PDF_BYTES={pdf.stat().st_size}")
