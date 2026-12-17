#!/usr/bin/env python3
"""One layout that adapts to any size: wide, tall or square.
A cut-out title on the black side, a few words as a dialogue on the red side, small objects in the corners.

Run: python3 any_size.py <out.png> <width> <height> --title "LINE ONE/LINE TWO" --words "ONE,TWO,THREE"
     [--things die,heart,card]

Wide (landscape): black slab on the left, words on the right.
Tall (portrait):  black slab across the top, words below it.
Square:           black corner from the top left, words toward the bottom right.
"""
import argparse, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
from cutout import *

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("width", type=int)
ap.add_argument("height", type=int)
ap.add_argument("--title", default="YOUR/NAME")
ap.add_argument("--words", default="GAMES,TOOLS,ASSETS")
ap.add_argument("--things", default="die,heart,card")
a = ap.parse_args()

W, H = a.width, a.height
u = min(W, H) / 1080  # one unit: sizes are written for a 1080 px short side
lines = a.title.upper().split("/")
words = [x.strip().upper() for x in a.words.split(",") if x.strip()]
things = [x.strip() for x in a.things.split(",") if x.strip()]
ratio = W / H
shape_ = "wide" if ratio >= 1.2 else "tall" if ratio <= 1 / 1.2 else "square"

c = canvas(W, H)


def fitted_label(text, size, max_w, side):
    img = label(text, max(10, int(size)), side=side)
    return fit(img, width=max_w) if img.width > max_w else img


def place_words(box, size):
    """Stacks the words in box (x0, y0, x1, y1), alternating left and right."""
    x0, y0, x1, y1 = box
    n = len(words)
    if not n:
        return
    step = (y1 - y0) / n
    size = min(size, step / 2.2)
    shift = (x1 - x0) * 0.12
    for i, t in enumerate(words):
        side = "left" if i % 2 == 0 else "right"
        lb = fitted_label(t, size, (x1 - x0) * 0.8, side)
        cx = (x0 + x1) / 2 + (-shift if side == "left" else shift)
        paste(c, lb, (cx, y0 + step * (i + 0.5)))


def place_things(spots):
    makers = {"die": lambda: die(int(180 * u * 0.75)), "heart": lambda: heart(max(4, int(30 * u * 0.75))),
              "card": lambda: card(w=int(160 * u * 0.75), h=int(240 * u * 0.75))}
    angles = {"die": 16, "heart": -10, "card": -14}
    for name, spot in zip(things, spots):
        if name in makers:
            paste(c, rotated(makers[name](), angles[name]), spot)


if shape_ == "wide":
    cut = W * 0.5
    rays(c, (W * 0.75, H * 0.52))
    slab(c, jagged_edge((cut + 0.05 * W, 0), (cut - 0.09 * W, H), depth=45 * u, step_back=30 * u),
         line_offset=34 * u, line_width=max(2, int(10 * u)))
    halftone(c, (0, int(H * 0.55), int(W * 0.36), H), step=max(8, int(30 * u)), max_r=11 * u)
    title = cutout_title(lines, max_size=(W * 0.42, H * 0.62))
    c.alpha_composite(title, (int(W * 0.04), int((H - title.height) / 2 + H * 0.05)))
    place_words((cut + 0.02 * W, H * 0.27, W * 0.94, H * 0.82), 84 * u)
    place_things([(cut + 0.11 * W, H * 0.16), (W * 0.91, H * 0.16), (W * 0.93, H * 0.85)])

elif shape_ == "tall":
    cut = H * 0.46
    rays(c, (W * 0.5, H * 0.75))
    slab(c, jagged_edge((0, cut + 0.04 * H), (W, cut - 0.06 * H), depth=-40 * u, step_back=30 * u),
         side="top", line_offset=30 * u, line_width=max(2, int(10 * u)))
    halftone(c, (int(W * 0.55), 0, W, int(H * 0.25)), step=max(8, int(30 * u)), max_r=11 * u, toward="top-right")
    title = cutout_title(lines, max_size=(W * 0.86, cut * 0.7))
    c.alpha_composite(title, (int((W - title.width) / 2), int(cut * 0.55 - title.height / 2)))
    place_words((W * 0.06, cut + H * 0.07, W * 0.94, H * 0.82), 92 * u)
    place_things([(W * 0.14, H * 0.92), (W * 0.5, H * 0.93), (W * 0.86, H * 0.91)])

else:  # square
    rays(c, (W * 0.68, H * 0.68))
    slab(c, jagged_edge((W * 0.86, 0), (0, H * 0.74), depth=40 * u, step_back=26 * u),
         line_offset=30 * u, line_width=max(2, int(10 * u)))
    halftone(c, (0, int(H * 0.3), int(W * 0.3), int(H * 0.7)), step=max(8, int(26 * u)), max_r=9 * u)
    title = cutout_title(lines, max_size=(W * 0.62, H * 0.42))
    c.alpha_composite(title, (int(W * 0.05), int(H * 0.08)))
    place_words((W * 0.42, H * 0.52, W * 0.96, H * 0.92), 80 * u)
    place_things([(W * 0.9, H * 0.11), (W * 0.11, H * 0.9)])

save(c, a.out)
