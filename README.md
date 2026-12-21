# Persona5 Style

<img src="logo/logo_512.png" width="160" alt="Persona5 Style logo">

An agent skill that gives AI designs one clear style: Persona 5-inspired ransom-note letters,
slanted paper labels, sticker-cut objects, sunbursts and jagged black slabs in red, black and
white. You tell your agent what the design is for, and it writes a short Python script that builds
it in code at the right size. Every change you ask for is then a quick edit and a new render.

| Without the skill | With the skill |
|---|---|
| ![The same thumbnail made without the skill](docs/without_skill.png) | ![The same thumbnail made with the skill](docs/with_skill.png) |

The same agent and the same request, once without the skill and once with it.

![Publisher banner](persona5-style/assets/previews/banner.png)

| Thumbnail (1280 x 720) | Post (1080 x 1350) | Square (1080 x 1080) |
|---|---|---|
| ![Thumbnail](persona5-style/assets/previews/thumbnail_1280x720.png) | ![Post](persona5-style/assets/previews/post_1080x1350.png) | ![Square](persona5-style/assets/previews/square_1080x1080.png) |

| Icon (160 x 160) |
|---|
| ![Icon](persona5-style/assets/previews/icon.png) |

The banner and the icon were made for a real publisher page and package. The three in the middle
row came from one script at three sizes.

## What it makes

You can ask for any image in this style, for example:

- Thumbnails, posters and announcements
- Banners and headers
- Social posts and stories
- Title cards
- Store pages
- Icons and avatars

**Size.** Give the size in pixels, or just name the place ("a YouTube thumbnail", "my Steam
capsule", "an X header"). The agent looks up the current size and safe area for that place, then
draws the image in exactly that shape, so nothing gets cropped when you upload it.

**Why it doesn't look generic.** The skill carries both the style rules and a list of what makes
AI designs look generic, and the agent avoids all of it. That means:

- no gradients, glows or lens flares
- no filler shapes
- no vague slogans
- no fake detail

It also carries the lessons from many rounds of real feedback, so the first draft is already close.

## Install

The skill is the `persona5-style` folder. Install the whole folder and keep its name.

**Agensi: support the project**

The same skill is on Agensi. If you'd like to support it, get it there and your agent installs it
for you, with no folders to copy: https://www.agensi.io/skills/persona-5-style

**Claude Code**

- For all your projects: copy the folder to `~/.claude/skills/`, so the file ends up at
  `~/.claude/skills/persona5-style/SKILL.md`.
- For one project: copy it to `.claude/skills/` inside that project.

Start a new session. The skill loads when you ask for an image in this style.

**Claude apps (claude.ai, desktop)**

Upload `persona5-style.zip` in the skills section of the settings. Code execution must be on.

**Other agents that read SKILL.md** (Codex CLI, OpenClaw and others)

Copy the folder to the agent's skills folder, as its documentation describes.

## Requirements

- Python 3.8 or later
- Pillow 10.1 or later: `pip install pillow`

Nothing else is needed. The drawing script makes no network calls. To find sizes the agent may use
its own web search, if it has one.

**Fonts.** The intended look uses a heavy sans (Open Sans ExtraBold) for the labels, and a mix of
heavy sans and bold serif fonts for the cut-out letters.

- The script finds fonts by itself on Linux, Windows and macOS.
- To choose your own, put TTF or OTF files in `persona5-style/scripts/fonts/`.
- If it finds no font at all, it still works with Pillow's built-in font. The result is just plainer.

## Use

Ask in your own words, for example:

- "Make a YouTube thumbnail in Persona 5 style: BOSS RUSH NIGHT, live tonight at 8 PM."
- "An Instagram post announcing our update: NEW UPDATE, new levels, new bosses, out now."
- "A banner for my X profile with my studio name, MOONLIT GAMES."
- "Store images for my Unity package in the cut-out style. The screenshots are in `Screens/`."
- "A 512x512 avatar: the letters M and G sewn together."

Then ask for changes the way you'd ask a designer:

- "move the title down a bit"
- "make the labels bigger"
- "swap the die for a coffee cup"

**Without an agent.** The drawing kit is a plain Python module, so you can run the examples
yourself:

```
python3 persona5-style/assets/examples/any_size.py thumb.png 1280 720 --title "BOSS RUSH/NIGHT" --words "LIVE,TONIGHT,8 PM"
python3 persona5-style/assets/examples/publisher_banner.py banner.png
```

## Folder layout

```
persona5-style/
  SKILL.md                      the style, the rules against generic looks, sizes and the agent's workflow
  scripts/cutout.py             the drawing kit: background, letters, labels, stickers, objects
  assets/examples/              any_size.py, publisher_banner.py
  assets/previews/              the images above
```

## Style note

This is a fan-made style inspired by the menus of Persona 5. It is not affiliated with Atlus or
SEGA. The skill draws everything itself and doesn't use the game's logos, characters, symbols or
fonts.

## License

MIT. See [LICENSE](LICENSE).
