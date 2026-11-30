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
    mark = "M7.62 13.38L7.13 12.84L6.71 12.24L6.37 11.60L6.10 10.92L5.92 10.21L5.82 9.49L5.80 8.76L5.88 8.03L6.03 7.32L6.27 6.63L6.59 5.97L6.98 5.36L7.45 4.79L7.97 4.29L8.56 3.84L9.19 3.48L9.85 3.18L10.55 2.97L11.27 2.84L12.00 2.80L12.73 2.84L13.45 2.97L14.15 3.18L14.81 3.48L15.44 3.84L16.03 4.29L16.55 4.79L17.02 5.36L17.41 5.97L17.73 6.63L17.97 7.32L18.12 8.03L18.20 8.76L18.18 9.49L18.08 10.21L17.90 10.92L17.63 11.60L17.29 12.24L16.87 12.84L16.38 13.38L14.40 15.60L9.60 15.60Z M9.32 8.03L9.43 7.76L9.57 7.50L9.74 7.27L9.93 7.04L10.14 6.84L10.37 6.67L10.61 6.51L10.87 6.38L11.14 6.28L11.42 6.21L11.71 6.16L12.00 6.15L12.29 6.16L12.58 6.21L12.86 6.28L13.13 6.38L13.39 6.51L13.63 6.67L13.86 6.84L14.07 7.04L14.26 7.27L14.43 7.50L14.57 7.76L14.68 8.03L15.71 7.65L15.56 7.28L15.36 6.93L15.13 6.60L14.87 6.29L14.58 6.01L14.27 5.76L13.93 5.55L13.56 5.37L13.19 5.23L12.80 5.13L12.40 5.07L12.00 5.05L11.60 5.07L11.20 5.13L10.81 5.23L10.44 5.37L10.07 5.55L9.73 5.76L9.42 6.01L9.13 6.29L8.87 6.60L8.64 6.93L8.44 7.28L8.29 7.65Z M11.45 9.80L11.45 13.80L12.55 13.80L12.55 9.80Z M14.10 16.40L14.23 16.42L14.35 16.47L14.45 16.55L14.53 16.65L14.58 16.77L14.60 16.90L14.60 17.10L14.58 17.23L14.53 17.35L14.45 17.45L14.35 17.53L14.23 17.58L14.10 17.60L9.90 17.60L9.77 17.58L9.65 17.53L9.55 17.45L9.47 17.35L9.42 17.23L9.40 17.10L9.40 16.90L9.42 16.77L9.47 16.65L9.55 16.55L9.65 16.47L9.77 16.42L9.90 16.40Z M14.10 18.20L14.23 18.22L14.35 18.27L14.45 18.35L14.53 18.45L14.58 18.57L14.60 18.70L14.60 18.90L14.58 19.03L14.53 19.15L14.45 19.25L14.35 19.33L14.23 19.38L14.10 19.40L9.90 19.40L9.77 19.38L9.65 19.33L9.55 19.25L9.47 19.15L9.42 19.03L9.40 18.90L9.40 18.70L9.42 18.57L9.47 18.45L9.55 18.35L9.65 18.27L9.77 18.22L9.90 18.20Z M12.90 20.00L13.03 20.02L13.15 20.07L13.25 20.15L13.33 20.25L13.38 20.37L13.40 20.50L13.40 20.70L13.38 20.83L13.33 20.95L13.25 21.05L13.15 21.13L13.03 21.18L12.90 21.20L11.10 21.20L10.97 21.18L10.85 21.13L10.75 21.05L10.67 20.95L10.62 20.83L10.60 20.70L10.60 20.50L10.62 20.37L10.67 20.25L10.75 20.15L10.85 20.07L10.97 20.02L11.10 20.00Z"  # own generic bulb, not a product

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
