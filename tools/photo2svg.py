#!/usr/bin/env python3
"""Turn a photo into a single-colour 24x24 SVG icon.

Usage:
  python3 tools/photo2svg.py photos/caldaia.jpg icons/caldaia.svg [--threshold 0-255] [--invert] [--blur 3] [--min-area 0.002]

The subject should stand out from a plain background. By default the darker
part becomes the icon; use --invert if the subject is lighter than the background.
"""
import argparse
import sys

import cv2
import numpy as np
import potrace

SIZE = 24.0
PAD = 1.0  # keep a 1px margin like Material Design icons
WORK = 512  # working resolution for tracing


def load_mask(path, threshold, invert, blur):
    img = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if img is None:
        sys.exit(f"cannot read {path}")
    if img.ndim == 3 and img.shape[2] == 4:  # transparent PNG: use alpha
        mask = img[:, :, 3] > 127
    else:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
        if blur:
            gray = cv2.GaussianBlur(gray, (blur | 1, blur | 1), 0)
        if threshold is None:
            _, bw = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        else:
            _, bw = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY)
        mask = bw == 0  # dark = subject
    if invert:
        mask = ~mask
    return mask.astype(np.uint8)


def crop_square(mask):
    ys, xs = np.nonzero(mask)
    if not len(xs):
        sys.exit("empty mask: try another --threshold or --invert")
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    side = max(x1 - x0, y1 - y0)
    canvas = np.zeros((side, side), np.uint8)
    ox, oy = (side - (x1 - x0)) // 2, (side - (y1 - y0)) // 2
    canvas[oy:oy + y1 - y0, ox:ox + x1 - x0] = mask[y0:y1, x0:x1]
    canvas = cv2.resize(canvas * 255, (WORK, WORK), interpolation=cv2.INTER_AREA)
    canvas = cv2.morphologyEx(canvas, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    canvas = cv2.morphologyEx(canvas, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    return canvas > 127


def trace(mask, min_area):
    bmp = potrace.Bitmap(~mask)  # potracer treats False as filled
    plist = bmp.trace(turdsize=int(min_area * WORK * WORK), alphamax=1.0, opticurve=True, opttolerance=0.2)
    scale = (SIZE - 2 * PAD) / WORK
    f = lambda p: f"{p.x * scale + PAD:.2f} {p.y * scale + PAD:.2f}"
    parts = []
    for curve in plist:
        parts.append(f"M{f(curve.start_point)}")
        for seg in curve.segments:
            if seg.is_corner:
                parts.append(f"L{f(seg.c)}L{f(seg.end_point)}")
            else:
                parts.append(f"C{f(seg.c1)} {f(seg.c2)} {f(seg.end_point)}")
        parts.append("Z")
    return "".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--threshold", type=int)
    ap.add_argument("--invert", action="store_true")
    ap.add_argument("--blur", type=int, default=3)
    ap.add_argument("--min-area", type=float, default=0.002, help="drop specks smaller than this share of the image")
    a = ap.parse_args()
    d = trace(crop_square(load_mask(a.src, a.threshold, a.invert, a.blur)), a.min_area)
    with open(a.dst, "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path fill-rule="evenodd" d="{d}"/></svg>\n')
    print(f"{a.dst}: {len(d)} chars")


if __name__ == "__main__":
    main()
