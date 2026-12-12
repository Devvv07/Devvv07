#!/usr/bin/env python3
"""Prepare a portrait for ASCII conversion. Usage: python scripts/prep_photo.py PHOTO [OUTPUT]"""
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
import sys
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit("Usage: python scripts/prep_photo.py PHOTO [OUTPUT]")
source = Path(sys.argv[1])
output = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("assets/source-prepped.png")
if not source.exists():
    raise SystemExit(f"Photo not found: {source}")

image = Image.open(source).convert("RGB")
# Center-crop to a portrait-ish frame while retaining the face as much as possible.
w, h = image.size
target_ratio = 0.78
ratio = w / h
if ratio > target_ratio:
    new_w = int(h * target_ratio)
    left = max(0, (w - new_w) // 2)
    image = image.crop((left, 0, left + new_w, h))
else:
    new_h = int(w / target_ratio)
    top = max(0, (h - new_h) // 3)
    if top + new_h > h:
        top = h - new_h
    image = image.crop((0, top, w, top + new_h))

image = ImageOps.grayscale(image)
image = ImageOps.autocontrast(image, cutoff=1)
image = ImageEnhance.Contrast(image).enhance(1.35)
image = ImageEnhance.Sharpness(image).enhance(1.2)
image.thumbnail((900, 1200))
output.parent.mkdir(parents=True, exist_ok=True)
image.save(output)
print(f"Prepared portrait: {output}")
