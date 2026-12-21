---
name: persona5-style
description: Makes Persona 5-style graphic designs with one clear style that do not look AI-generated: red, black and white, ransom-note letters, slanted paper labels, sticker-cut objects, sunbursts and jagged black slabs, drawn as code with Python and Pillow at any size. Use it for any image in this style (posters, thumbnails, banners, headers, social posts, announcements, title cards, store pages, icons), or when asked for "Persona 5 style", "P5 style", "cut-out style", "ransom-note letters" or images that are "not AI slop".
---

# Persona 5-style graphics, without the AI look

The goal is content that looks designed by a person: flat, loud, hand-cut, with real words and a
clear message. The look follows the menus of Persona 5: a red sunburst, a black slab cut by a jagged
diagonal, letters cut from different papers, slanted white labels, and objects like stickers.
Take the style, never the assets: no logos, stars, calling cards, characters, screenshots or fonts
from the game, and do not call the result official.

Everything is drawn by code, so each change the user asks for is a small edit and a new render.
`scripts/cutout.py` has every piece. Copy it next to the script you write for the user; their
project must not depend on files inside the skill folder.

**Needs:** Python 3.8+ and Pillow 10.1+ (`pip install pillow`). No network access. Fonts are found
automatically (see the top of `cutout.py`); TTF/OTF files in `scripts/fonts/` take priority. The
intended fonts are a heavy sans (Open Sans ExtraBold) for labels and a mix of heavy sans and bold
serif for the cut-out letters.

## 1. Find the size

- **The user gives pixels:** use them exactly.
- **The user names a place** ("a YouTube thumbnail", "my Steam page", "an X header", "a poster for
  print"): look up the current official size, aspect ratio, safe area (parts hidden by a profile
  picture, buttons or cropping on phones) and file limits. Use web search when it is available and
  prefer the platform's own help pages; say where the numbers came from. Without search, use the
  table below and say the numbers may be out of date.
- **Unclear:** ask which place it is for. If they have no preference, 1920 x 1080 for screens and
  1080 x 1350 for phone feeds.
- Draw at the exact size and shape the upload crops to; never rely on the user zooming a crop.
  For print, ask for the paper size and use 300 DPI.
- Keep text and objects inside the safe area.

Reference sizes (checked December 2026; verify before use):

| Place | Size | Notes |
|---|---|---|
| YouTube thumbnail | 1280 x 720 | the time stamp covers the bottom right |
| YouTube channel banner | 2560 x 1440 | safe area 1546 x 423 in the middle |
| X (Twitter) header | 1500 x 500 | the profile picture covers the bottom left |
| LinkedIn personal banner | 1584 x 396 | the profile picture covers the left |
| Instagram post | 1080 x 1350 (4:5) or 1080 x 1080 | the grid shows the middle 3:4 |
| Instagram / TikTok story or reel cover | 1080 x 1920 | keep 250 px clear at top and bottom |
| Discord server banner | 960 x 540 | |
| Twitch offline screen | 1920 x 1080 | |
| Steam header capsule | 920 x 430 | |
| Steam main capsule | 1232 x 706 | |
| Steam library capsule | 600 x 900 | |
| itch.io cover | 630 x 500 | |
| Unity Asset Store icon / card / cover | 160 x 160 / 420 x 280 / 1950 x 1300 | |
| Unity Asset Store screenshot | 2400 x 1600 | |
| Unity publisher banner | 1950 x 1300 | the upload crops to 3:2 |

## 2. Decide the content

- **One message per image.** A short title (1-3 lines, a few words each) in cut-out letters, and at
  most 3-4 short words or phrases in labels. Ask for the text if it is not given; do not invent
  claims, dates or prices.
- **Objects that belong to the subject.** For games: a die, a playing card, a pixel heart
  (`die()`, `card()`, `heart()`). For other subjects, draw simple flat objects the same way with
  `shape()`, `pixels()` and `sticker()`: one color fill, black outline, white rim. Two or three
  objects, small, near corners.
- **Real pictures** (product shots, screenshots, photos the user gives) go on `paper()` scraps or
  get `outlined()`. Pick the scrap color so the picture stays visible.

## 3. Lay it out by shape

`assets/examples/any_size.py` does this for any size; start from it and adjust:

- **Wide** (landscape): black slab on the left ~45-50 %, title on it a little below the middle,
  labels on the red side, objects in its corners.
- **Tall** (portrait, stories): black slab across the top ~45 %, title on it, labels below,
  objects along the bottom.
- **Square:** black corner cut from the top left, title in it, labels toward the bottom right.
- **Screenshots and information images:** a black band across the top with a big label as the
  headline and one line of plain white text, content on the red below.

## The look

**Colors.** Red `(228,0,18)`, dark red rays `(186,0,14)`, black `(14,12,14)`, white `(250,250,250)`,
cyan `(40,220,235)` only as the label shadow and in code. One grey for small details. Nothing else
in the layout; pictures keep their own colors. If the user wants another accent, swap the cyan and
keep the rest.

**Background.** `rays()` from a point on the red side. `slab()` with `jagged_edge()`: a straight cut
with a couple of small notches, and a white line just outside it. `halftone()` dots growing toward
a corner of the black area (they land only on black).

**Title.** `cutout_title()`: one tile per letter, random font (heavy sans and bold serif mixed),
random paper (white on black, black on white, white on red), small random tilt; each line stepped
right; the whole block tilted 5°; the first line larger. The seed is fixed (`rng = Random(5)`) so
a title that was liked does not change on the next render.

**Labels.** `label()`: white parallelogram, heavy black text, cyan offset shadow, 6° tilt.
Several words: `dialogue()`, stacked and alternating left and right like two people talking, the
right ones mirrored. No speech-bubble tails. Clear space between labels.

**Stickers.** Everything placed on the art has a black outline (~14 px at 1080) and a white rim
(~8 px): `sticker()` for drawn shapes, `outlined()` for pictures.

**Icons and avatars.** Two square letter tiles sewn together: `tile(..., square=True)` for each
letter (first white on black in a bold serif, second white on red in heavy sans, tilted opposite
ways), joined with `stitched()` so the stitches cross the seam and not a letter, then `outlined()`
on red rays. Draw at 4x and shrink.

## Not AI slop

These are why generated images look generated. Avoid all of them:

- Gradients, glows, lens flares, bokeh, soft drop shadows, glossy or 3D-rendered surfaces.
- Glowing "tech" backgrounds, abstract waves, particles, random light streaks.
- Filler: monograms or initials put there only to fill space, decorative shapes with no meaning,
  a burst or blob behind text. Leave the space or use words that say something.
- Vague slogans ("Unleash your potential"). Use the user's real words.
- Everything centered and symmetric. Use the diagonal cut, tilts and stepped lines.
- Many fonts and colors at once. Two font families, the five colors above.
- Fake detail: unreadable small text, fake UI, made-up logos.

Depth comes only from overlap, outlines and the flat cyan offset.

## Rules learned from real revisions

- A profile or publisher banner shows the person or studio (name, what they make, a few objects),
  not one product.
- Store images explain the product at a glance: show it working, one short headline per image.
- Check every picture against its background: an outline or glow the same color as the background
  disappears.
- Titles sit a bit below the vertical middle of their area, not against the top edge.
- Nothing overlaps unless it is meant to; check labels against objects after every change.
- When the shape has to change, extend the background and keep the layout.
- Rejected as centerpieces: a gamepad, a wrench, a fan of cards, a sword and shield, an arcade
  stick, a treasure chest. Small objects in corners worked better than one big centerpiece.
- When the user is unsure, render options as separate full-size files and let them pick.
- When a change is vague ("a bit bigger", "a bit lower"), change it by 10-20 % and show the result.

## Workflow

1. Find the size (section 1) and the text (section 2).
2. Copy `scripts/cutout.py` next to a new script for the user; start from `any_size.py` or the
   example closest to the request.
3. Render to a scratch folder and look at every image yourself before showing it: clipping,
   overlap, unreadable text, the safe area, pictures that vanish into the background.
4. Show it, then apply each change the user asks for as a small edit and render again.
5. Copy the final images where the user wants them, keep the script with them, and say what
   changed in a short list.

## Examples

- `assets/examples/any_size.py`: title, dialogue labels and corner objects at any size.
  `python3 any_size.py out.png 1280 720 --title "BOSS RUSH/NIGHT" --words "LIVE,TONIGHT,8 PM"`
- `assets/examples/publisher_banner.py`: a finished publisher banner, 1950 x 1300.
- `assets/previews/`: images these scripts produced, and an icon made with `stitched()`.
