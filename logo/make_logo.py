#!/usr/bin/env python3
"""The skill's logo: P and 5 on square paper tiles, sewn together, on red rays with a black corner.
Drawn with the skill's own kit. Run: python3 make_logo.py <output folder>"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "persona5-style", "scripts"))
from cutout import *

out = sys.argv[1] if len(sys.argv) > 1 else "."
k = 1                     # outlines use a max filter, which is slow on large images: draw at final size
N = 1024 * k
c = canvas(N, N)
rays(c, (N * 0.5, N * 0.5), n=20)
slab(c, jagged_edge((N * 0.62, 0), (0, N * 0.55), depth=40 * k, step_back=26 * k),
     line_offset=26 * k, line_width=10 * k)
halftone(c, (0, 0, int(N * 0.45), int(N * 0.45)), step=34 * k, max_r=12 * k, toward="top-left")

P = tile("P", 330 * k, "white_on_black", SERIF, angle=-7, square=True)
F = tile("5", 330 * k, "white_on_red", SANS, angle=6, square=True)
pf = outlined(stitched(P, F, (int(P.width * 0.8), int(P.height * 0.14)), stitches=3), stroke=22 * k, rim=16 * k)
pf = fit(pf, width=int(N * 0.74)) if pf.width > N * 0.74 else pf
paste(c, pf, (N * 0.5, N * 0.52))

logo = c
os.makedirs(out, exist_ok=True)
save(logo, os.path.join(out, "logo_1024.png"))
save(logo.resize((512, 512), Image.LANCZOS), os.path.join(out, "logo_512.png"))
