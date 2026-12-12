#!/usr/bin/env python3
"""Create the animated hacker-style developer info card."""
from pathlib import Path
import html

# Edit these values to personalize your card.
USERNAME = "devvv07"
NAME = "Dev Mohite"
EDUCATION = "B.Sc. Data Science"
UNIVERSITY = "Navrachana University"
STACK = "Python | Flask | MySQL"
FRONTEND = "HTML | CSS | JavaScript"
FOCUS = "AI | Data Science | ML"
STATUS = "Learning & building..."

W, H = 490, 460
GREEN, MUTED, BG = "#7CFF9B", "#8CA995", "#050A07"
rows = [
    ("USER", NAME), ("EDUCATION", EDUCATION), ("UNIVERSITY", UNIVERSITY),
    ("BACKEND", STACK), ("FRONTEND", FRONTEND), ("FOCUS", FOCUS),
    ("STATUS", STATUS)
]
svg = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
    f'<rect width="100%" height="100%" rx="12" fill="{BG}" stroke="{GREEN}" stroke-opacity=".55"/>',
    f'<rect x="1" y="1" width="{W-2}" height="36" rx="11" fill="#102016"/>',
    f'<text x="18" y="24" fill="{GREEN}" font-family="monospace" font-size="14">root@{USERNAME}:~# neofetch</text>',
    f'<text x="18" y="68" fill="{GREEN}" font-family="monospace" font-size="18" font-weight="bold">{html.escape(USERNAME)}</text>',
    f'<text x="18" y="91" fill="{MUTED}" font-family="monospace" font-size="12">DATA SCIENCE // DEVELOPER PROFILE</text>',
    f'<path d="M18 108 H472" stroke="{GREEN}" stroke-opacity=".45"/>'
]
for i, (key, value) in enumerate(rows):
    y = 145 + i * 39
    delay = 0.5 + i * 0.35
    svg.append(
        f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{delay:.2f}s" dur=".45s" fill="freeze"/>'
        f'<text x="20" y="{y}" fill="{GREEN}" font-family="monospace" font-size="13">{html.escape(key)}</text>'
        f'<text x="125" y="{y}" fill="{MUTED}" font-family="monospace" font-size="12">{html.escape(value)}</text></g>'
    )
svg += [
    f'<path d="M18 425 H472" stroke="{GREEN}" stroke-opacity=".45"/>',
    f'<text x="18" y="447" fill="{GREEN}" font-family="monospace" font-size="11">[ ACCESS GRANTED ]  [ KEEP BUILDING ]</text>',
    '</svg>'
]
Path("info-card.svg").write_text("\n".join(svg), encoding="utf-8")
print("Wrote info-card.svg")
