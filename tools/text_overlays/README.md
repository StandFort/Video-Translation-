# Text overlays

Every on-screen text animation for the episode, rendered as transparent clips to drop on top of
the footage in the editor.

- `S##_<name>.mov`: ProRes 4444 with alpha (`yuva444p10le`), 1920×1080, 24 fps, BT.709
- `S##_<name>_preview.mp4`: the same clip over dark grey, for a quick check
- `S##_<name>_black.mp4`: the same clip over pure black, for CapCut or any editor that ignores
  alpha. Put it on a track above the footage and set its blend mode to Screen (CapCut desktop:
  Video → Basic → Blend → Mode: Screen): the black disappears. Clips with a dark panel (warning,
  chat, notifications, panels) lose the panel in Screen mode, so they read best over dark shots.
- `S##_<name>_sfx.wav`: the clip's sound effects on their own (they're also inside the .mov and MP4s)
- `contact_sheet.png`: every overlay at its fully-on frame, with the title-safe area dashed

## Sound effects

Every clip carries its own sound effects, timed to the frame each element appears. They are
synthesised in `sfx.py` (no samples, nothing to license): a soft tick for captions, labels and
list items, keyboard clicks for typed text, fast ticks and a lock while numbers count up, a thud
for stamps, a low hit for the title and chapter cards, a quiet whoosh for red rules and
cross-fades, soft pops for chat bubbles and two soft tones for notifications.

In `overlays.yaml` (on one entry, or in `defaults:` for all): `sfx: false` for a silent clip,
`sfx_volume_db: -3` to make it quieter, or `sfx_<kind>_db` for one kind (for example
`sfx_key_db: -4`). In CapCut you can also lower or mute a clip's audio.

Rendered files go to `out/` (git-ignored). Don't commit them.

## Setup (once)

```
pip install -r requirements.txt
python fetch_fonts.py      # only needed if fonts/ is empty
```

You also need `ffmpeg` (and `ffprobe`) on your PATH, or set the `FFMPEG` environment variable to its full path.

## Render

```
python render.py S19                 # every overlay of beat S19
python render.py S10_chapter S13     # specific overlays and/or beats
python render.py --all               # everything (about 10 minutes)
python render.py --list              # ids and durations
python render.py --sheet             # contact sheet + layout check only (seconds)
python render.py --alpha-test S19_total   # overlays the .mov on bright yellow and checks the alpha
python render.py --black-mp4 --all   # only remake the _black.mp4 files from the existing .mov files
```

Every run rebuilds `out/contact_sheet.png` and prints a layout check: text outside the
title-safe area (96 px left/right, 72 px top, 80 px bottom) or elements that overlap.

## Change a text or a timing

Everything lives in `overlays.yaml`. Find the entry by its id, edit it, re-render that beat:

```yaml
  - id: S19_total
    template: big_number
    value: "$47,100,000"
    hold: 4            # seconds fully on (default: max(2 s, words ÷ 3))
```

Timing keys that work on any entry (they override the `defaults:` block at the top):

| key | meaning |
|---|---|
| `hold` | seconds the overlay stays fully on after it has animated in |
| `duration` | total clip length in seconds instead (wins over `hold`) |
| `stagger` | seconds between items that appear one after another (lists, number rows, stamps, panel lines, notifications) |
| `fade_in`, `fade_out` | frames (default 12 and 10) |
| `drift` | pixels the entrance drifts up (default 12) |
| `count_duration` | big-number count-up, seconds (default 1.75) |
| `type_cps` | quote typewriter speed, characters per second (default 22) |
| `typing` | chat: seconds of typing indicator before an incoming message; per message too |
| `delay` | chat: seconds before a message starts (default: the previous message's reading time) |

Inline colour/font changes inside any text: `{grey:...}`, `{red:...}`, `{white:...}`,
`{mono:...}`, `{medium:...}`, `{regular:...}`. Quote a YAML string if it contains a colon,
a `#` or braces. Straight quotes and apostrophes are turned into curly ones automatically.

## Templates

| template | use | main fields |
|---|---|---|
| `title` | title card, 150 px, red rule | `text` |
| `chapter` | rule draws, title fades up, then CHAPTER n | `kicker`, `title` |
| `caption` | mono date line / Inter line / small source; lower left, or top right (right-aligned) with `position: top-right`, which the date and place captions use | `kicker`, `text`, `source`, `position` |
| `name_tag` | lower-left name + role | `name`, `role` |
| `tag` | top-left grey label with red dot only | `text` |
| `big_number` | counts up, label under it; one or several in a row | `value`, `label`, `color: red`, or `numbers: [...]`, `source` |
| `quote` | typewriter, red cursor, attribution | `text`, `attribution` |
| `stamp` | scale 1.06 → 1.00, 2-frame shake | `words: [{text, color}]` |
| `list` | items one after another | `items`, `layout: row/column`, `style` |
| `crossfade` | first part, hold 1 s, cross-fade to the next | `parts` |
| `chat` | generic chat bubbles + typing indicator | `messages: [{from: in/out, text}]`, `position` |
| `notification` | stacked app notifications, optional red underline + label | `items`, `underline`, `label` |
| `panel` | 60 % black panel with lines (one can count up) | `lines`, `align`, `stagger`, `max_width` |
| `text` / `explainer` | centred line(s); explainer sits low with a red rule | `text`, `style`, `position` |

Any entry can also take `tag:` (one or a list), for the top-left "Illustration", "Allegations",
"(alleged)", "(reported)", "(unconfirmed)" labels. Never drop those tags.

## Style

Fonts (all SIL Open Font License, in `fonts/` with their licence files): Barlow Condensed
SemiBold/Bold, Inter Regular/Medium, IBM Plex Mono, Source Serif 4 Italic, Noto Sans SC, and
Noto Emoji for the chat emoji (monochrome, so it stays in the palette).
Colours: text `#ECEBE6`, secondary `#A4A39E`, accent `#E0303A`, panels black at 60 %,
chat bubbles `#2A2C30` (incoming) / `#3A3D42` (outgoing). Text over footage has a
0 2 px 12 px black 60 % shadow. Sizes and the motion rules are in `templates.py` (`STYLES`).

## How it works

`textengine.py` shapes text with HarfBuzz (kerning, tabular figures, fallback to Noto Sans SC
and Noto Emoji) and rasterises it with FreeType at sub-pixel positions. `templates.py` builds
each overlay from animated elements. `render.py` composites frames in premultiplied float, then
writes straight-alpha 16-bit RGBA to ffmpeg (`prores_ks -profile:v 4444 -pix_fmt yuva444p10le`)
and an 8-bit preview to x264. Frames that don't change are encoded from the same buffer.
