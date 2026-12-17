#!/usr/bin/env python3
"""The approved publisher banner (1950 x 1300) rebuilt with cutout.py.
Run: python3 publisher_banner.py <output.png>   (with cutout.py in ../scripts or next to this file)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
from cutout import *

c = canvas(1950, 1300)
rays(c, (1465, 670))
slab(c, [(1054, 0), (1025, 110), (945, 410), (990, 440), (875, 810), (920, 835), (805, 1190), (769, 1300)])
halftone(c, (0, 670, 700, 1300))
title = cutout_title(["ART", "TONY", "TONE"], max_size=(880, 680))
c.alpha_composite(title, (85, (c.height - title.height) // 2 + 60))
dialogue(c, ["GAMES", "TOOLS", "ASSETS"], left_x=1335, right_x=1615, top=530, step=215, size=92)
paste(c, rotated(die(), 16), (1165, 300))
paste(c, rotated(heart(), -10), (1775, 300))
paste(c, rotated(card(), -14), (1815, 1030))
save(c, sys.argv[1] if len(sys.argv) > 1 else "publisher_banner.png")
