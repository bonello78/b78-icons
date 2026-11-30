#!/usr/bin/env python3
"""Build the project artwork in docs/ from the icons in icons/.

    python3 tools/brand.py

Writes icon.svg, logo.svg, logo-dark.svg, showcase.svg, social-preview.svg
and a PNG next to each one. Needs cairosvg (pip install cairosvg) and the
Inter font for the PNGs.
"""
import re
from pathlib import Path

import cairosvg

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ICONS = ROOT / "icons"

NAVY_A, NAVY_B = "#1b2440", "#0e1322"
AMBER = "#ffb547"
FRAME = "#5b6a8c"
INK, INK_SOFT = "#121829", "#596278"
PAPER, PAPER_SOFT = "#f3f5fa", "#aab3c8"


def icon_paths():
    out = {}
    for f in sorted(ICONS.glob("*.svg")):
        out[f.stem] = " ".join(re.findall(r'\sd="([^"]+)"', f.read_text()))
    return out


def tile(x, y, size, glyph, rx=None):
    """Dark rounded tile with viewfinder corners and a lit glyph: the project mark."""
    s = size / 256
    rx = 56 * s if rx is None else rx
    c = 30 * s  # corner arm length
    m = 46 * s  # corner inset
    w = 9 * s
    corners = []
    for cx, cy, dx, dy in ((m, m, 1, 1), (size - m, m, -1, 1), (size - m, size - m, -1, -1), (m, size - m, 1, -1)):
        corners.append(f'M{x+cx+dx*c:.1f} {y+cy:.1f}H{x+cx:.1f}V{y+cy+dy*c:.1f}')
    g = 128 * s / 24  # 24-grid glyph scaled to 128 px of a 256 tile
    gx, gy = x + 64 * s, y + 66 * s
    return f'''
 <rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{rx:.1f}" fill="url(#bg)"/>
 <circle cx="{x+size/2:.1f}" cy="{y+size*0.56:.1f}" r="{size*0.30:.1f}" fill="url(#glow)"/>
 <path d="{' '.join(corners)}" fill="none" stroke="{FRAME}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>
 <path transform="translate({gx:.1f} {gy:.1f}) scale({g:.3f})" fill="{AMBER}" d="{glyph}"/>'''


DEFS = f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY_A}"/><stop offset="1" stop-color="{NAVY_B}"/></linearGradient>
  <radialGradient id="glow"><stop offset="0" stop-color="{AMBER}" stop-opacity=".28"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
 </defs>'''


def write(name, svg, width, height):
    (DOCS / f"{name}.svg").write_text(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=str(DOCS / f"{name}.png"), output_width=width, output_height=height)


def main():
    DOCS.mkdir(exist_ok=True)
    icons = icon_paths()
    mark = icons["kartell-fly"]

    write("icon", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256">{DEFS}{tile(0, 0, 256, mark)}\n</svg>\n', 512, 512)

    for name, title, sub in (("logo", INK, INK_SOFT), ("logo-dark", PAPER, PAPER_SOFT)):
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 256">{DEFS}{tile(0, 0, 256, mark)}
 <text x="300" y="138" font-family="Inter" font-weight="700" font-size="104" fill="{title}" letter-spacing="-2">B78 Icons</text>
 <text x="304" y="200" font-family="Inter" font-weight="500" font-size="38" fill="{sub}">Home Assistant icons from real photos</text>
</svg>
'''
        write(name, svg, 1080, 256)

    # showcase: every icon on its own tile, with its name
    cols, cell, gap = 5, 200, 32
    rows = -(-len(icons) // cols)
    w = cols * cell + (cols + 1) * gap
    h = rows * (cell + 44) + gap * 2
    parts = []
    for i, (name, d) in enumerate(icons.items()):
        x = gap + (i % cols) * (cell + gap)
        y = gap + (i // cols) * (cell + 44)
        parts.append(f'''
 <rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="36" fill="url(#bg)"/>
 <path transform="translate({x+28} {y+28}) scale({(cell-56)/24:.3f})" fill="{AMBER}" d="{d}"/>
 <text x="{x+cell/2}" y="{y+cell+30}" text-anchor="middle" font-family="Inter" font-weight="500" font-size="{min(20, 330 / len("b78:" + name)):.1f}" fill="{PAPER_SOFT}">b78:{name}</text>''')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{DEFS}\n <rect width="{w}" height="{h}" fill="#0b0f1a"/>{"".join(parts)}\n</svg>\n'
    write("showcase", svg, w, h)

    # social preview, 1280x640 as GitHub asks
    strip = list(icons.values())[:6]
    row = "".join(
        f'<path transform="translate({400 + i*120} {420}) scale({72/24:.3f})" fill="{AMBER if i % 2 == 0 else PAPER_SOFT}" d="{d}"/>'
        for i, d in enumerate(strip)
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640">{DEFS}
 <rect width="1280" height="640" fill="url(#bg)"/>
 <g>{tile(88, 168, 256, mark)}</g>
 <text x="400" y="262" font-family="Inter" font-weight="700" font-size="92" fill="{PAPER}" letter-spacing="-2">B78 Icons</text>
 <text x="402" y="324" font-family="Inter" font-weight="400" font-size="34" fill="{PAPER_SOFT}">Home Assistant icons drawn from real photos</text>
 <text x="402" y="378" font-family="Inter" font-weight="500" font-size="28" fill="{AMBER}">b78: prefix · thin line · HACS / Marketplace</text>
 {row}
</svg>
'''
    write("social-preview", svg, 1280, 640)


if __name__ == "__main__":
    main()
