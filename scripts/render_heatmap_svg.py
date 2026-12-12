#!/usr/bin/env python3
"""Render data/contributions.json as an animated SVG contribution calendar."""
import json
from pathlib import Path
from datetime import date

DATA = Path("data/contributions.json")
OUT = Path("contrib-heatmap.svg")
PALETTE = ["#102016", "#14532D", "#16803D", "#22C55E", "#7CFF9B"]
if not DATA.exists():
    raise SystemExit("Missing data/contributions.json. Run scripts/fetch_contributions.py first.")
payload = json.loads(DATA.read_text(encoding="utf-8"))
days = payload["days"]
# Normalize to complete Sunday-start weeks; GitHub returns a rolling year.
first = date.fromisoformat(days[0]["date"])
start = first.toordinal() - ((first.weekday() + 1) % 7)
lookup = {d["date"]: d for d in days}
cell, gap, left, top = 12, 4, 28, 48
weeks = (len(days) + 6) // 7
width = left * 2 + weeks * (cell + gap)
height = 150
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
    '<rect width="100%" height="100%" rx="12" fill="#050A07" stroke="#245C36"/>',
    f'<text x="24" y="25" fill="#7CFF9B" font-family="monospace" font-size="14">devvv07@github:~$ contributions --year</text>',
    f'<text x="24" y="41" fill="#8CA995" font-family="monospace" font-size="10">{payload.get("total", 0):,} contributions // current streak: {payload.get("current_streak", 0)} days</text>'
]
for i, d in enumerate(days):
    dt = date.fromisoformat(d["date"])
    col = (dt.toordinal() - start) // 7
    row = (dt.toordinal() - start) % 7
    x, y = left + col * (cell + gap), top + row * (cell + gap)
    level = max(0, min(4, int(d.get("level", 0))))
    delay = (col * 7 + row) * 0.012
    svg.append(
        f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{PALETTE[level]}" opacity="0">'
        f'<animate attributeName="opacity" from="0" to="1" begin="{delay:.3f}s" dur=".25s" fill="freeze"/>'
        f'<title>{d["date"]}: {d.get("count", 0)} contributions</title></rect>'
    )
legend_y = top + 7 * (cell + gap) + 4
svg.append(f'<text x="{left}" y="{legend_y+12}" fill="#8CA995" font-family="monospace" font-size="10">LESS</text>')
for i, color in enumerate(PALETTE):
    svg.append(f'<rect x="{left+36+i*18}" y="{legend_y}" width="12" height="12" rx="3" fill="{color}"/>')
svg.append(f'<text x="{left+140}" y="{legend_y+12}" fill="#8CA995" font-family="monospace" font-size="10">MORE</text>')
svg.append('</svg>')
OUT.write_text("\\n".join(svg), encoding="utf-8")
print(f"Wrote {OUT}")
