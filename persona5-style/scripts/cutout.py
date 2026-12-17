#!/usr/bin/env python3
"""Drawing kit for the cut-out promo style: red rays, a black jagged slab, ransom-note letters,
slanted paper labels with a cyan offset, and sticker-cut objects with a black outline and a white rim.

Copy this file next to the script that uses it (a project should not depend on files in ~/.claude).
Needs Python 3.8+ and Pillow 10.1+. No network access, no other packages.

    from cutout import *
    c = canvas(1950, 1300)
    rays(c, (1450, 650))
    slab(c, [(1050, 0), (960, 380), (1010, 410), (880, 860), (930, 890), (800, 1300)])
    halftone(c, (0, 700, 700, 1300))
    title = cutout_title(["ART", "TONY", "TONE"], max_size=(880, 680))
    c.alpha_composite(title, (85, 300))
    dialogue(c, ["GAMES", "TOOLS", "ASSETS"], left_x=1335, right_x=1615, top=530, step=215, size=92)
    save(c, "out/banner.png")
"""
import math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops

RED, DARK_RED, BLACK, WHITE, CYAN = (228, 0, 18), (186, 0, 14), (14, 12, 14), (250, 250, 250), (40, 220, 235)
DOT = (48, 44, 48)       # halftone dots on black
GREY = (200, 200, 205)   # the only mid tone, for metal and small details

rng = random.Random(5)   # fixed seed: the same letters every run, so a liked title stays liked


# ---------------------------------------------------------------- fonts
# Looked up in this order: a fonts/ folder next to this file, fontconfig (Linux), common files on
# Windows and macOS, then Pillow's built-in font. Drop TTF or OTF files into fonts/ to choose your own.
import os, glob
_HERE = os.path.dirname(os.path.abspath(__file__))
_SYSTEM_DIRS = ["C:/Windows/Fonts", "/Library/Fonts", "/System/Library/Fonts", "/System/Library/Fonts/Supplemental",
                os.path.expanduser("~/Library/Fonts"), "/usr/share/fonts", os.path.expanduser("~/.local/share/fonts")]


def _search(names):
    for d in [os.path.join(_HERE, "fonts")] + _SYSTEM_DIRS:
        for n in names:
            hits = glob.glob(os.path.join(d, "**", n), recursive=True)
            if hits:
                return hits[0]
    return None


def find_font(pattern, fallback=None, files=()):
    """A font file for a fontconfig pattern, or for one of the given file names, or fallback."""
    hit = _search(files) if files else None
    if hit:
        return hit
    try:
        out = subprocess.run(["fc-match", "-f", "%{file}", pattern], capture_output=True, text=True).stdout.strip()
        if out and os.path.exists(out):
            return out
    except OSError:
        pass
    return fallback


SANS = find_font("Open Sans:extrabold", None, ["OpenSans-ExtraBold.ttf", "ariblk.ttf", "Arial Black.ttf", "arialbd.ttf",
                                               "Arial Bold.ttf", "DejaVuSans-Bold.ttf"])
SEMI_PATH = find_font("Open Sans:semibold", SANS, ["OpenSans-SemiBold.ttf", "arial.ttf", "Arial.ttf", "DejaVuSans.ttf"])
SERIF = find_font("C059:bold", SANS, ["C059-Bold.otf", "georgiab.ttf", "Georgia Bold.ttf", "timesbd.ttf",
                                      "Times New Roman Bold.ttf", "DejaVuSerif-Bold.ttf"])
MONO = find_font("DejaVu Sans Mono:bold", SANS, ["DejaVuSansMono-Bold.ttf", "consolab.ttf", "courbd.ttf", "Menlo.ttc"])
LETTER_FONTS = sorted({p for p in [  # ransom letters: a mix of heavy sans and bold serif
    SANS, SERIF,
    find_font("P052:bold", SERIF, ["P052-Bold.otf", "pala.ttf", "Palatino.ttc"]),
    find_font("Nimbus Sans:bold", SANS, ["NimbusSans-Bold.otf", "impact.ttf", "Impact.ttf"]),
    find_font("Nimbus Sans Narrow:bold", SANS, ["NimbusSansNarrow-Bold.otf", "arialnb.ttf", "Arial Narrow Bold.ttf"]),
    find_font("Liberation Serif:bold", SERIF, ["LiberationSerif-Bold.ttf", "timesbd.ttf"]),
] if p})


def font(size, path=None):
    path = path or SANS
    if path:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return ImageFont.load_default(size)  # Pillow 10.1 or later


# ---------------------------------------------------------------- basics
def canvas(w, h, color=RED):
    return Image.new("RGBA", (w, h), color + (255,))


def rotated(img, angle):
    return img.rotate(angle, Image.BICUBIC, expand=True)


def paste(c, img, center):
    c.alpha_composite(img, (round(center[0] - img.width / 2), round(center[1] - img.height / 2)))


def fit(img, height=None, width=None):
    s = height / img.height if height else width / img.width
    return img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))), Image.LANCZOS)


def save(c, path):
    c.convert("RGB").save(path)
    print(path, c.size)


# ---------------------------------------------------------------- background
def rays(c, center, n=28, color=DARK_RED):
    """Every other ray of a sunburst, darker. The base color is the canvas color."""
    d = ImageDraw.Draw(c)
    cx, cy = center
    r = 2 * (c.width + c.height)
    for i in range(0, n, 2):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        d.polygon([(cx, cy), (cx + r * math.cos(a0), cy + r * math.sin(a0)),
                   (cx + r * math.cos(a1), cy + r * math.sin(a1))], fill=color + (255,))


def slab(c, edge, side="left", line_offset=34, line_width=10):
    """A black area cut by a jagged edge, with a white line just outside it.
    edge: points from the top of the canvas to the bottom (or left to right for side="top")."""
    d = ImageDraw.Draw(c)
    w, h = c.size
    if side == "left":
        d.polygon([(0, 0)] + edge + [(0, h)], fill=BLACK + (255,))
        d.line([(x + line_offset, y) for x, y in edge], fill=WHITE + (255,), width=line_width)
    elif side == "right":
        d.polygon([(w, 0)] + edge + [(w, h)], fill=BLACK + (255,))
        d.line([(x - line_offset, y) for x, y in edge], fill=WHITE + (255,), width=line_width)
    elif side == "top":
        d.polygon([(0, 0)] + edge + [(w, 0)], fill=BLACK + (255,))
        d.line([(x, y + line_offset) for x, y in edge], fill=WHITE + (255,), width=line_width)


def jagged_edge(start, end, notches=(0.3, 0.65), depth=45, step_back=30):
    """Points for slab(): a straight cut from start to end with small notches, as if cut by hand
    in a few strokes. depth pushes each notch outward (to the right of the direction of travel)."""
    (x0, y0), (x1, y1) = start, end
    dx, dy = x1 - x0, y1 - y0
    length = math.hypot(dx, dy) or 1
    ux, uy = dx / length, dy / length
    nx, ny = -uy, ux  # left of travel
    pts = [start]
    for f in notches:
        ax, ay = x0 + dx * f, y0 + dy * f
        pts.append((ax, ay))
        pts.append((ax - nx * depth + ux * step_back, ay - ny * depth + uy * step_back))
    pts.append(end)
    return pts


def halftone(c, box, step=30, max_r=11, toward="bottom-left", color=DOT):
    """Dots that grow toward one corner of box (x0, y0, x1, y1). They land only on black pixels,
    so the box may overlap the red side."""
    layer = Image.new("RGBA", c.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = (int(v) for v in box)
    step = max(4, int(step))
    for y in range(y0, y1 + step, step):
        for x in range(x0, x1, step):
            fy = (y - y0) / max(1, y1 - y0)
            fx = (x - x0) / max(1, x1 - x0)
            if "right" in toward:
                fx = 1 - fx
            if "top" in toward:
                fy = 1 - fy
            r = max(0.0, fy * max_r - fx * max_r * 0.75)
            if r > 0.6:
                d.ellipse([x - r, y - r, x + r, y + r], fill=color + (255,))
    r_, g_, b_ = c.convert("RGB").split()
    mask = ImageChops.multiply(ImageChops.multiply(r_.point(lambda v: 255 if v < 40 else 0),
                                                   g_.point(lambda v: 255 if v < 40 else 0)),
                               b_.point(lambda v: 255 if v < 40 else 0))
    mask = ImageChops.multiply(mask, layer.getchannel("A"))
    c.paste(layer, (0, 0), mask)


# ---------------------------------------------------------------- ransom-note letters
def tile(ch, size, style=None, font_path=None, angle=None, square=False):
    """One letter on its own scrap of paper, in a random font and style unless given."""
    style = style or rng.choice(["white_on_black", "black_on_white", "white_on_red", "black_on_white", "white_on_black"])
    f = font(size, font_path or (rng.choice(LETTER_FONTS) if LETTER_FONTS else None))
    box = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), ch, font=f, anchor="ls")
    w, h = box[2] - box[0], box[3] - box[1]
    pad = int(size * 0.16)
    padx = pad + (max(w, h) - w) // 2 if square else pad
    pady = pad + (max(w, h) - h) // 2 if square else pad
    img = Image.new("RGBA", (w + 2 * padx + 20, h + 2 * pady + 20), (0, 0, 0, 0))
    g = ImageDraw.Draw(img)
    j = lambda v: v + rng.randint(-int(size * 0.06), int(size * 0.06))
    x0, y0, x1, y1 = 10, 10, img.width - 10, img.height - 10
    quad = [(j(x0), j(y0)), (j(x1), j(y0)), (j(x1), j(y1)), (j(x0), j(y1))]
    paper, ink = {"white_on_black": (BLACK, WHITE), "black_on_white": (WHITE, BLACK), "white_on_red": (RED, WHITE)}[style]
    edge = WHITE if paper == BLACK else BLACK
    g.polygon(quad, fill=paper + (255,), outline=edge + (255,), width=max(2, size // 46))
    g.text((x0 + padx - box[0], y1 - pady), ch, font=f, fill=ink + (255,), anchor="ls")
    return rotated(img, rng.uniform(-9, 9) if angle is None else angle)


def word(text, size, gap=-6):
    tiles = [tile(ch, int(size * rng.uniform(0.86, 1.12))) if ch != " " else None for ch in text]
    space = int(size * 0.35)
    width = sum(t.width if t else space for t in tiles) + gap * (len(tiles) - 1)
    height = max(t.height for t in tiles if t) + 30
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    x = 0
    for t in tiles:
        if t is None:
            x += space + gap
            continue
        img.alpha_composite(t, (x, (height - t.height) // 2 + rng.randint(-size // 18, size // 18)))
        x += t.width + gap
    return img


def cutout_title(lines, sizes=None, step=70, overlap=25, angle=5, max_size=None):
    """Lines of ransom letters, each line stepped to the right, the whole block tilted.
    The first line is usually larger (sizes default 230 then 170)."""
    sizes = sizes or [230] + [170] * (len(lines) - 1)
    words = [word(t, s) for t, s in zip(lines, sizes)]
    w = max(wd.width + i * step for i, wd in enumerate(words))
    h = sum(wd.height for wd in words) - overlap * (len(words) - 1)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    y = 0
    for i, wd in enumerate(words):
        img.alpha_composite(wd, (i * step, y))
        y += wd.height - overlap
    img = rotated(img, angle)
    if max_size:
        s = min(1.0, max_size[0] / img.width, max_size[1] / img.height)
        img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    return img


def stitched(a, b, offset, stitches=4, size=None, color=WHITE):
    """Two pictures sewn together: b is placed at offset over a, and short stitches cross the seam
    (the left edge of b). Good for monograms that should look joined or baked together."""
    w = max(a.width, offset[0] + b.width) + 20
    h = max(a.height, offset[1] + b.height) + 20
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    img.alpha_composite(a, (10, 10))
    img.alpha_composite(b, (10 + offset[0], 10 + offset[1]))
    g = ImageDraw.Draw(img)
    size = size or b.height // 9
    x = 10 + offset[0] + size * 0.6
    y0, y1 = 10 + max(0, offset[1]) + b.height * 0.18, 10 + min(a.height, offset[1] + b.height) - b.height * 0.18
    for i in range(stitches):
        y = y0 + (y1 - y0) * i / max(1, stitches - 1)
        seg = [(x - size, y - size * 0.45), (x + size, y + size * 0.45)]
        g.line(seg, fill=BLACK + (255,), width=max(3, size // 2) + 6)
        g.line(seg, fill=color + (255,), width=max(3, size // 2))
    return img


# ---------------------------------------------------------------- slanted labels
def label(text, size, paper=WHITE, ink=BLACK, accent=CYAN, angle=6, side="left", text_font=None):
    """A parallelogram of paper with heavy text and a flat offset shadow in the accent color.
    side="right" mirrors the slant and the shadow, for the answering line of a dialogue."""
    f = text_font or font(size)
    tw = ImageDraw.Draw(Image.new("L", (1, 1))).textlength(text, font=f)
    w, h, s = int(tw + size * 0.8), int(size * 1.6), int(size * 0.6)
    o = max(6, size // 5)  # shadow offset
    img = Image.new("RGBA", (w + s + o + 20, h + o + 20), (0, 0, 0, 0))
    g = ImageDraw.Draw(img)
    if accent:
        g.polygon([(s + 10 + o, 10 + o), (w + s + 10 + o, 10 + o), (w + 10 + o, h + 10 + o), (10 + o, h + 10 + o)],
                  fill=accent + (255,))
    g.polygon([(s + 10, 10), (w + s + 10, 10), (w + 10, h + 10), (10, h + 10)], fill=paper + (255,))
    if side == "right":
        img = ImageOps.mirror(img)
        g = ImageDraw.Draw(img)
    cx = img.width / 2 - (o / 2 if side != "right" else -o / 2)
    g.text((cx, 10 + h / 2), text, font=f, fill=ink + (255,), anchor="mm")
    return rotated(img, -angle if side == "right" else angle)


def dialogue(c, words, left_x, right_x, top, step, size, **kw):
    """Labels stacked top to bottom, alternating left and right, like two people talking.
    No speech-bubble tails: the alternation alone carries it."""
    for i, t in enumerate(words):
        side = "left" if i % 2 == 0 else "right"
        paste(c, label(t, size, side=side, **kw), (left_x if side == "left" else right_x, top + i * step))


# ---------------------------------------------------------------- stickers
def sticker(mask, fill, ink=BLACK, stroke=14, rim=8):
    """A filled shape with a black outline and a thin white rim, from a mask (L image).
    Returns (image, pad): pad is where the mask's (0, 0) lands in the image."""
    pad = stroke + rim + 2
    big = Image.new("L", (mask.width + 2 * pad, mask.height + 2 * pad), 0)
    big.paste(mask, (pad, pad))
    grow = lambda m, n: m.filter(ImageFilter.MaxFilter(n * 2 + 1)) if n else m
    img = Image.new("RGBA", big.size, (0, 0, 0, 0))
    if rim:
        img.paste(WHITE + (255,), (0, 0), grow(big, stroke + rim))
    img.paste(ink + (255,), (0, 0), grow(big, stroke))
    img.paste(fill + (255,), (0, 0), big)
    return img, pad


def outlined(img, stroke=14, rim=8, ink=BLACK, threshold=40):
    """Puts any RGBA picture (a product shot, a sprite) inside the sticker outline.
    MaxFilter is slow on large images: scale the picture to its final size first."""
    mask = img.getchannel("A").point(lambda a: 255 if a > threshold else 0)
    base, pad = sticker(mask, WHITE, ink, stroke, rim)
    base.paste((0, 0, 0, 0), (pad, pad), mask)  # clear the white fill, keep outline and rim
    base.alpha_composite(img, (pad, pad))
    return base


def paper(w, h, color=WHITE, edge=BLACK, jitter=14, edge_width=6):
    """A scrap of paper: a slightly uneven quad with an outline. Put pictures on it."""
    img = Image.new("RGBA", (w + 2 * jitter + 10, h + 2 * jitter + 10), (0, 0, 0, 0))
    j = lambda v: v + rng.randint(-jitter, jitter)
    x0, y0, x1, y1 = jitter + 5, jitter + 5, jitter + 5 + w, jitter + 5 + h
    ImageDraw.Draw(img).polygon([(j(x0), j(y0)), (j(x1), j(y0)), (j(x1), j(y1)), (j(x0), j(y1))],
                                fill=color + (255,), outline=edge + (255,), width=edge_width)
    return img


def shape(size, draw):
    """Draws a mask four times larger and shrinks it, for smooth edges. draw(d, k) scales by k."""
    m = Image.new("L", (size[0] * 4, size[1] * 4), 0)
    draw(ImageDraw.Draw(m), 4)
    return m.resize(size, Image.LANCZOS)


def pixels(rows, colors, n):
    """Pixel art as a sticker: the outline follows the shape, each cell keeps its color."""
    w, h = len(rows[0]) * n, len(rows) * n
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    for y, row in enumerate(rows):
        for x, v in enumerate(row):
            if v != ".":
                md.rectangle([x * n, y * n, x * n + n - 1, y * n + n - 1], fill=255)
    img, pad = sticker(mask, WHITE, stroke=12, rim=8)
    g = ImageDraw.Draw(img)
    for y, row in enumerate(rows):
        for x, v in enumerate(row):
            if v != ".":
                g.rectangle([pad + x * n, pad + y * n, pad + x * n + n - 1, pad + y * n + n - 1], fill=colors[v] + (255,))
    return img


def arrow(length, thickness=46, head=110, fill=BLACK):
    """A fat arrow sticker pointing right. Rotate it as needed."""
    def draw(d, k):
        t, hd, L = thickness * k, head * k, length * k
        d.polygon([(0, hd / 2 - t / 2), (L - hd * 0.9, hd / 2 - t / 2), (L - hd * 0.9, 0), (L, hd / 2),
                   (L - hd * 0.9, hd), (L - hd * 0.9, hd / 2 + t / 2), (0, hd / 2 + t / 2)], fill=255)
    return sticker(shape((length, head), draw), fill, ink=WHITE if fill == BLACK else BLACK, stroke=8, rim=0)[0]


# ---------------------------------------------------------------- game things (liked: die, playing card, pixel heart)
def die(size=180):
    img, p = sticker(shape((size, size), lambda d, k: d.rounded_rectangle([0, 0, size * k, size * k], size * 0.19 * k, fill=255)), WHITE)
    g = ImageDraw.Draw(img)
    r = size / 12
    for x, y in [(50, 50), (90, 90), (130, 130), (130, 50), (50, 130)]:  # five, on a 180 grid
        cx, cy = p + x * size / 180, p + y * size / 180
        g.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BLACK)
    return img


def heart(cell=30):
    return pixels([".##.##.", "#######", "#######", ".#####.", "..###..", "...#..."], {"#": RED}, cell)


def suit(g, kind, cx, cy, r, col):
    if kind == "diamond":
        g.polygon([(cx, cy - r), (cx + r * 0.72, cy), (cx, cy + r), (cx - r * 0.72, cy)], fill=col)
    elif kind in ("heart", "spade"):
        sgn = 1 if kind == "heart" else -1
        rr = r * 0.52
        for dx in (-rr * 0.95, rr * 0.95):
            g.ellipse([cx + dx - rr, cy - sgn * r * 0.35 - rr, cx + dx + rr, cy - sgn * r * 0.35 + rr], fill=col)
        g.polygon([(cx - r, cy - sgn * r * 0.2), (cx + r, cy - sgn * r * 0.2), (cx, cy + sgn * r)], fill=col)
        if kind == "spade":
            g.polygon([(cx, cy + r * 0.2), (cx + r * 0.35, cy + r * 1.1), (cx - r * 0.35, cy + r * 1.1)], fill=col)
    elif kind == "club":
        rr = r * 0.45
        for dx, dy in [(0, -r * 0.5), (-r * 0.5, r * 0.1), (r * 0.5, r * 0.1)]:
            g.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr, cy + dy + rr], fill=col)
        g.polygon([(cx, cy), (cx + r * 0.35, cy + r * 1.1), (cx - r * 0.35, cy + r * 1.1)], fill=col)


def card(rank="A", kind="diamond", w=160, h=240):
    img, p = sticker(shape((w, h), lambda d, k: d.rounded_rectangle([0, 0, w * k, h * k], 18 * k, fill=255)), WHITE)
    g = ImageDraw.Draw(img)
    col = RED if kind in ("diamond", "heart") else BLACK
    suit(g, kind, p + w / 2, p + h / 2, w * 0.24, col)
    f = font(int(w * 0.25), SERIF)
    g.text((p + w * 0.12, p + h * 0.05), rank, font=f, fill=col)
    g.text((p + w * 0.88, p + h * 0.95), rank, font=f, fill=col, anchor="rd")
    return img


# ---------------------------------------------------------------- code
CODE_COLORS = {"": WHITE, "k": (255, 120, 130), "t": CYAN, "n": (255, 200, 90), "c": (150, 140, 160)}


def code_panel(lines, size=44, pad=50, angle=0):
    """Code on a black slip with a white outline. lines: lists of (text, kind) with kind in CODE_COLORS:
    "" plain, "k" member, "t" type, "n" literal or keyword, "c" comment."""
    f = font(size, MONO)
    meas = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = max(sum(meas.textlength(s, font=f) for s, _ in ln) for ln in lines)
    lh = int(size * 1.7)
    p = paper(int(w + 2 * pad), lh * len(lines) + 2 * pad - int(size * 0.6), BLACK, WHITE, jitter=8, edge_width=8)
    g = ImageDraw.Draw(p)
    for i, ln in enumerate(lines):
        x = 13 + pad
        for s, kind in ln:
            g.text((x, 13 + pad + i * lh), s, font=f, fill=CODE_COLORS[kind] + (255,))
            x += meas.textlength(s, font=f)
    return rotated(p, angle) if angle else p
