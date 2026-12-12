#!/usr/bin/env python3
"""Convert assets/source-prepped.png into a self-typing monochrome SVG."""
from PIL import Image
from pathlib import Path
import html

SOURCE = Path("assets/source-prepped.png")
OUTPUT = Path("avi-ascii.svg")
COLS, ROWS = 92, 58
RAMP = " .`-:=+*csh#%@"
CELL_W, CELL_H = 8.0, 13.0
FG = "#7CFF9B"
BG = "#050A07"

if not SOURCE.exists():
    raise SystemExit("Missing assets/source-prepped.png. Run scripts/prep_photo.py first.")

img = Image.open(SOURCE).convert("L").resize((COLS, ROWS))
pixels = img.load()
lines = []
for y in range(ROWS):
    chars = []
    for x in range(COLS):
        brightness = pixels[x, y]
        idx = int((255 - brightness) / 255 * (len(RAMP) - 1))
        chars.append(RAMP[max(0, min(len(RAMP)-1, idx))])
    lines.append("".join(chars))

width, height = COLS * CELL_W + 24, ROWS * CELL_H + 28
parts = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
    f'<rect width="100%" height="100%" rx="10" fill="{BG}"/>',
    f'<text x="12" y="18" fill="{FG}" font-family="monospace" font-size="10">devvv07@github:~$ ./portrait.sh</text>',
    '<g font-family="monospace" font-size="10.5" xml:space="preserve">'
]
for i, line in enumerate(lines):
    y = 34 + i * CELL_H
    safe = html.escape(line)
    parts.append(
        f'<text x="12" y="{y:.1f}" fill="{FG}" opacity="0">'
        f'<set attributeName="opacity" to="1" begin="{i*0.075:.3f}s" fill="freeze"/>'
        f'<tspan>{safe}</tspan></text>'
    )
parts += ['</g>', '</svg>']
OUTPUT.write_text("\n".join(parts), encoding="utf-8")
print(f"Wrote {OUTPUT}")
