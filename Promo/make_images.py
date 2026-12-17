#!/usr/bin/env python3
"""Images for the persona5-style skill posts (Instagram, LinkedIn, Reddit), drawn with the skill itself.
Run: python3 make_images.py
Writes into Instagram/Images, LinkedIn/Images and Reddit/Images next to this file.
"""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(HERE, "..", "persona5-style")
sys.path.insert(0, os.path.join(SKILL, "scripts"))
from cutout import *

WORK = tempfile.mkdtemp(prefix="p5promo_")
EX = os.path.join(SKILL, "assets", "examples")


def run(*args):
    subprocess.run([sys.executable, "-I", *args], check=True, stdout=subprocess.DEVNULL)


# ---------------------------------------------------------------- example images made by the skill
same = ["--title", "BOSS RUSH/NIGHT", "--words", "LIVE,TONIGHT,8 PM"]
run(f"{EX}/any_size.py", f"{WORK}/thumb.png", "1280", "720", *same)
run(f"{EX}/any_size.py", f"{WORK}/tall.png", "1080", "1350", *same)
run(f"{EX}/any_size.py", f"{WORK}/square.png", "1080", "1080", *same)
run(f"{EX}/any_size.py", f"{WORK}/post.png", "1080", "1350", "--title", "NEW/UPDATE",
    "--words", "NEW LEVELS,NEW BOSSES,OUT NOW", "--things", "heart,die,card")
run(f"{EX}/any_size.py", f"{WORK}/jam.png", "1080", "1080", "--title", "GAME/JAM",
    "--words", "48 HOURS,ONE THEME", "--things", "die,heart")
run(f"{EX}/publisher_banner.py", f"{WORK}/banner.png")
ex = {n: Image.open(f"{WORK}/{n}.png").convert("RGBA") for n in ["thumb", "tall", "square", "post", "jam", "banner"]}
ex["logo"] = Image.open(os.path.join(HERE, "..", "logo", "logo_1024.png")).convert("RGBA")


# ---------------------------------------------------------------- pieces
def on_paper(img, height, color=WHITE, pad=18, angle=0):
    img = fit(img, height)
    p = paper(img.width + 2 * pad, img.height + 2 * pad, color, BLACK if color == WHITE else WHITE, jitter=8)
    p.alpha_composite(img, ((p.width - img.width) // 2, (p.height - img.height) // 2))
    return rotated(p, angle)


def scissors(h=300):
    """Open scissors, blades up: grey blades, red handles."""
    w = int(h * 0.75)
    cx, py = w / 2, h * 0.52  # pivot

    def blades(d, k):
        d.polygon([((cx - 22) * k, (py + 30) * k), ((cx + 8) * k, (py + 40) * k), (w * 0.12 * k, 0)], fill=255)
        d.polygon([((cx + 22) * k, (py + 30) * k), ((cx - 8) * k, (py + 40) * k), (w * 0.88 * k, 0)], fill=255)

    def rings(d, k, fill=255):
        r = h * 0.17
        for x in (cx - r * 1.05, cx + r * 1.05):
            d.ellipse([(x - r) * k, (h - 2 * r) * k, (x + r) * k, h * k], fill=fill)
            d.ellipse([(x - r * 0.5) * k, (h - r * 1.5) * k, (x + r * 0.5) * k, (h - r * 0.5) * k], fill=0)

    both = shape((w, h), lambda d, k: (blades(d, k), rings(d, k)))
    img, pad = sticker(both, GREY, stroke=max(6, h // 24), rim=max(4, h // 36))
    handles = shape((w, h), rings)
    img.paste(RED + (255,), (pad, pad), handles)
    g = ImageDraw.Draw(img)
    r = h * 0.035
    g.ellipse([pad + cx - r, pad + py - r, pad + cx + r, pad + py + r], fill=BLACK)
    return img


def band(c, title, sub, size=72):
    """Black band across the top with a big label and one line of plain text."""
    w = c.width
    u = min(w, c.height) / 1080
    edge = jagged_edge((0, 330 * u), (w, 285 * u), depth=-30 * u, step_back=24 * u)
    slab(c, edge, side="top", line_offset=22 * u, line_width=max(3, int(8 * u)))
    halftone(c, (int(w * 0.6), 0, w, int(230 * u)), step=int(26 * u), max_r=9 * u, toward="top-right")
    lb = label(title, int(size * u), angle=3)
    c.alpha_composite(lb, (int(50 * u), int(40 * u)))
    if sub:
        ImageDraw.Draw(c).text((int(80 * u), int(40 * u + lb.height + 34 * u)), sub,
                               font=font(int(36 * u), SEMI_PATH), fill=WHITE + (255,), anchor="lm")


def small(t, size, side="left"):
    return label(t, size, side=side, angle=4)


def out(platform, name, c):
    d = os.path.join(HERE, platform, "Images")
    os.makedirs(d, exist_ok=True)
    save(c, os.path.join(d, name))


# ---------------------------------------------------------------- tall (1080 x 1350): hook
def hook_tall():
    c = canvas(1080, 1350)
    rays(c, (540, 1000))
    slab(c, jagged_edge((0, 640), (1080, 540), depth=-40, step_back=30), side="top", line_offset=30)
    halftone(c, (560, 0, 1080, 330), toward="top-right")
    t = cutout_title(["NOT", "AI SLOP"], sizes=[230, 200], max_size=(900, 470))
    c.alpha_composite(t, ((1080 - t.width) // 2, 70))
    for i, (w_, side) in enumerate([("PERSONA 5 STYLE", "left"), ("ANY SIZE", "right"), ("ONE PROMPT", "left")]):
        paste(c, label(w_, 70, side=side), (470 if side == "left" else 640, 760 + i * 165))
    paste(c, rotated(scissors(200), 20), (950, 1200))
    paste(c, rotated(heart(18), -10), (130, 1255))
    return c


# ---------------------------------------------------------------- tall: what it makes
def makes_tall():
    c = canvas(1080, 1350)
    rays(c, (540, 900))
    band(c, "WHAT IT MAKES", "Banners, thumbnails, posts, icons. Any size you name.")
    paste(c, on_paper(ex["banner"], 330, angle=-3), (300, 520))
    paste(c, on_paper(ex["thumb"], 250, BLACK, angle=3), (790, 500))
    paste(c, on_paper(ex["post"], 440, angle=2), (220, 1040))
    paste(c, on_paper(ex["jam"], 330, BLACK, angle=-3), (590, 980))
    paste(c, on_paper(ex["logo"], 220, angle=4), (930, 1170))
    return c


# ---------------------------------------------------------------- tall: one script, any size
def sizes_tall():
    c = canvas(1080, 1350)
    rays(c, (540, 900))
    band(c, "ONE SCRIPT, ANY SIZE", "Name the place or give pixels. The layout adapts.")
    paste(c, on_paper(ex["thumb"], 360, angle=-2), (540, 560))
    paste(c, small("1280 x 720", 38), (330, 770))
    paste(c, on_paper(ex["tall"], 420, BLACK, angle=3), (290, 1065))
    paste(c, small("1080 x 1350", 38, "right"), (300, 1305))
    paste(c, on_paper(ex["square"], 360, angle=-3), (780, 1035))
    paste(c, small("1080 x 1080", 38), (800, 1250))
    return c


# ---------------------------------------------------------------- tall: what it avoids
def avoids_tall():
    c = canvas(1080, 1350)
    rays(c, (540, 900))
    band(c, "WHAT IT AVOIDS", "The things that make images look generated.")
    items = ["NO GRADIENTS", "NO GLOWS", "NO FILLER SHAPES", "NO VAGUE SLOGANS", "NO FAKE DETAIL"]
    for i, t in enumerate(items):
        side = "left" if i % 2 == 0 else "right"
        paste(c, label(t, 62, side=side), (450 if side == "left" else 630, 470 + i * 175))
    return c


# ---------------------------------------------------------------- tall: how it works
def how_tall():
    c = canvas(1080, 1350)
    rays(c, (540, 900))
    band(c, "HOW IT WORKS", "Ask in your own words, then revise.")
    for i, (t, side) in enumerate([("1  ASK", "left"), ("2  IT DRAWS", "right"), ("3  YOU REVISE", "left")]):
        paste(c, label(t, 60, side=side), (380 if side == "left" else 700, 450 + i * 150))
    panel = code_panel([
        [("> ", "c"), ("Make a YouTube thumbnail:", "")],
        [("  ", ""), ("BOSS RUSH NIGHT, live at 8 PM", "n")],
        [("> ", "c"), ("move the title down a bit", "")],
    ], size=34, angle=-1.5)
    paste(c, panel, (540, 1000))
    paste(c, label("FREE ON GITHUB  ·  LINK IN BIO", 46, BLACK, WHITE, angle=3), (540, 1240))
    return c


# ---------------------------------------------------------------- wide (1920 x 1080) for Reddit
def hook_wide():
    c = canvas(1920, 1080)
    rays(c, (1450, 560))
    slab(c, jagged_edge((1010, 0), (790, 1080)))
    halftone(c, (0, 560, 700, 1080))
    t = cutout_title(["NOT", "AI SLOP"], sizes=[230, 200], max_size=(760, 560))
    c.alpha_composite(t, (70, (1080 - t.height) // 2 + 50))
    dialogue(c, ["PERSONA 5 STYLE", "ANY SIZE", "ONE PROMPT"], left_x=1340, right_x=1520, top=330, step=200, size=74)
    paste(c, rotated(scissors(220), 18), (1770, 880))
    paste(c, rotated(heart(22), -10), (1790, 150))
    return c


def makes_wide():
    c = canvas(1920, 1080)
    rays(c, (960, 800))
    band(c, "WHAT IT MAKES", "Every image here is drawn by code from a short prompt. Sizes adapt to the place.")
    paste(c, on_paper(ex["banner"], 380, angle=-3), (340, 620))
    paste(c, on_paper(ex["thumb"], 280, BLACK, angle=3), (860, 520))
    paste(c, on_paper(ex["post"], 470, angle=2), (1290, 700))
    paste(c, on_paper(ex["jam"], 330, BLACK, angle=-3), (1700, 560))
    paste(c, on_paper(ex["logo"], 230, angle=4), (870, 900))
    return c


slides = [hook_tall(), makes_tall(), sizes_tall(), avoids_tall(), how_tall()]
for i, s in enumerate(slides, 1):
    out("Instagram", f"{i}_{['hook', 'makes', 'sizes', 'avoids', 'how'][i - 1]}_1080x1350.png", s)
out("LinkedIn", "1_hook_1080x1350.png", slides[0])
out("LinkedIn", "2_makes_1080x1350.png", slides[1])
out("Reddit", "1_hook_1920x1080.png", hook_wide())
out("Reddit", "2_makes_1920x1080.png", makes_wide())
