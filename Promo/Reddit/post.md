# Reddit: image post

**Images (gallery):** `Images/1_hook_1920x1080.png`, `Images/2_makes_1920x1080.png`

**Where:** r/ClaudeAI (flair: Showcase or similar), r/ClaudeCode. Later, if the rules allow self-promotion: r/IndieDev, r/gamedev on its self-promotion day.
Read each subreddit's rules first; some only allow links in comments or on certain days.

## Title

I made an agent skill that draws Persona 5-style graphics as code, so they don't look AI-generated

## Body

I needed store images and a publisher banner for a Unity asset. Every AI-generated version looked the same (glow, gradients, a slogan nobody would say), so I had Claude draw them as Python code instead, in a cut-out style inspired by the Persona 5 menus.

After a lot of revisions I turned the rules and the drawing code into a skill:

- **Any size.** Give pixels, or just say "a YouTube thumbnail" or "an X header" and the agent looks up the size and safe area. One layout adapts to wide, tall and square.
- **An anti-slop list.** No gradients, glows, filler shapes, vague slogans or fake detail. Depth comes from outlines and overlap.
- **Revisions are edits.** "Move the title down a bit" changes one number and re-renders.
- **Runs locally.** Python and Pillow only. No image models, no API keys, no network calls.

Limits: the palette is fixed (red, black and white, with one accent you can swap), and it is for flat graphic layouts, not illustrations. It is a fan-made style, not affiliated with Atlus or SEGA, and it doesn't use any of the game's assets or fonts.

Free and open source: [GitHub link]
If you'd like to support it, it is also on Agensi: [Agensi link]

Feedback is welcome, especially sizes or platforms I should add to the size table.

## Alt text

1. Red and black image with cut-out letters reading "NOT AI SLOP" and labels "Persona 5 style", "Any size", "One prompt".
2. "What it makes": a banner, a thumbnail, a post, a square image and an icon in the same style.

## Before posting

- Replace [GitHub link] and [Agensi link]. If the subreddit doesn't allow links in posts, put it in the first comment.
