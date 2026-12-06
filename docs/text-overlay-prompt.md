I'm making a Fern-style true-crime documentary on YouTube (dark, restrained, investigative). The footage is 3D faceless grey mannequins in moody scenes, made in Magnific (Nano Banana images, Kling 3.0 video). I edit the video myself. **Your job: build every on-screen text animation as transparent overlay clips** that I drop on top of the footage in my editor.

Repo: StandFort/Video-Translation- (my project files are on branch `claude/fern-animation-workflow-m3iekc`; the script is `episodes/01-prince-group/script.md` and the shot-by-shot sheet is `episodes/01-prince-group/production-sheet.md`). Work on your own branch. Put code in `tools/text_overlays/`. **Don't commit rendered video files**; send them to me as files instead.

## What to build
1. A small renderer (Python + Pillow/numpy + ffmpeg is fine, or HTML/CSS captured with Playwright if you prefer the typography). It reads one editable spec file, `tools/text_overlays/overlays.yaml`, with one entry per overlay (beat id, template, text, timing), and renders:
   - `S##_<name>.mov`: **ProRes 4444 with alpha** (`-c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le`), 1920×1080, **24 fps**
   - `S##_<name>_preview.mp4`: the same overlay over a dark grey background, so I can check it quickly
   - one contact sheet PNG of all overlays at their "fully on" frame
   - CLI: `python render.py S19` for one, `python render.py --all` for everything
2. Reusable templates, defined in the text style below.
3. Default timing: animate in, hold for a reading time of at least 2 s or (words ÷ 3) s, whichever is longer, animate out. Total clip length is the hold plus in/out. Every timing value is editable in the YAML.

## Text style (follow exactly; it must look the same in every overlay)
**Fonts** (all free for commercial use, OFL; download from Google Fonts into `tools/text_overlays/fonts/`):
- **Barlow Condensed** SemiBold/Bold: chapter cards, title, big numbers, stamps
- **Inter** Regular/Medium: captions, labels, body text, chat bubbles
- **IBM Plex Mono** Regular: dates, times, BTC amounts, data readouts
- **Source Serif 4** Italic: quotes
- **Noto Sans SC**: the Chinese characters in S12

**Colours** (nothing else):
- Text off-white `#ECEBE6`
- Secondary text grey `#A4A39E`
- One accent, signal red `#E0303A`: underlines, the "alleged" tag dot, stamps, the cursor
- Panels and chat bubbles: black `#000000` at 55–65% opacity, radius 10 px
- Readability shadow on all text over footage: 0 2 px 12 px black at 60%

**Sizes at 1920×1080** (title-safe margins: 96 px left/right, 80 px bottom, 72 px top):
- Chapter card: small line "CHAPTER 2" Barlow Condensed 34 px, letter-spacing 0.2 em, grey; title "GOLDEN FORTUNE" 120 px, off-white, centred; a 2 px red rule, 120 px wide, between them
- Title card: 150 px, centred, with one red rule
- Location/date caption: lower-left. Line 1 in IBM Plex Mono 30 px grey (date); line 2 in Inter Medium 40 px off-white (place). Example: "DECEMBER 2020" / "LuBian mining pool"
- Name tag (lower-left): name in Inter Medium 42 px, role on a second line in Inter 28 px grey
- Big number: centred, Barlow Condensed Bold 180 px, tabular numerals, with a label under it in Inter 32 px grey
- Quote: centred, max 1300 px wide, Source Serif 4 Italic 60 px, curly quotes; attribution under it in Inter 28 px grey ("— Amnesty International report, 2025")
- Labels/tags ("Illustration", "Allegations", "(alleged)", "(reported)", "(unconfirmed)"): top-left, Inter Medium 24 px, grey, with a small red dot before it
- Stamp words (FATTEN. / SLAUGHTER. / REVOKED): Barlow Condensed Bold 200 px; SLAUGHTER. and REVOKED in red
- Chat bubbles: a generic phone-chat look. **Don't imitate iMessage, WhatsApp or any real app.** Inter 30 px; incoming bubbles dark grey `#2A2C30`, outgoing `#3A3D42`; a three-dot typing indicator

**Motion** (restrained; nothing bouncy, no flashy transitions):
- Default in: fade 0→100% over 12 frames + drift up 12 px, ease-out. Out: fade over 10 frames.
- Captions and labels: fade only
- Big numbers: count up over 1.5–2 s with ease-out, digits on tabular figures so they don't jitter, then hold
- Quotes: typewriter at ~22 characters/sec with a thin red blinking cursor that disappears 1 s after typing ends
- Chapter cards: red rule draws left to right (10 frames), then the title fades up, then the small "CHAPTER n" line
- Stamps: scale 1.06 → 1.00 over 5 frames, opacity snaps on, a tiny 2-frame 3 px shake, no blur
- Lists like "2021 · 2022 · 2023 · 2024" or "HACK? · SEIZURE? · INSIDER?": each item appears one after another, 0.5 s apart
- Arrows like "杀猪盘 sha zhu pan → PIG BUTCHERING": the first part appears, holds 1 s, then cross-fades to the second
- Respect sentence case everywhere except chapter titles, title card and stamps (all caps)

## Overlays to make (beat → text)
Keep these words exactly as written. The "(alleged)", "(reported)" and "(unconfirmed)" tags are legally important; never drop them.

- TITLE: THE $15 BILLION SCAM EMPIRE (title card, over a rain shot)
- S01: caption: DECEMBER 2020 / LuBian mining pool
- S02: big number: ≈127,000 BTC, label "≈ $3.5 billion at the time"
- S03: big number: 1,516, label "messages asking for the bitcoin back"
- S04: list: 2021 · 2022 · 2023 · 2024
- S06: big number: ≈ $15,000,000,000
- S09: warning card (centred, Inter 34 px, max 1200 px wide, on a 60% black panel): "This video covers allegations of human trafficking, forced labour and violence. Chen Zhi and the Prince Group deny all wrongdoing, and he hasn't been convicted of any crime. Our research is based on court filings, government statements, reports by Amnesty International and the UN, and investigative journalism. We weren't able to independently verify every detail. Sources are in the description."
- S10: chapter card: CHAPTER 1 / WRONG NUMBER; then caption: ELKHART, KANSAS
- S11: name tag: Shan Hanes / CEO, Heartland Tri-State Bank
- S12: 杀猪盘 · sha zhu pan → PIG BUTCHERING
- S13: stamps: FATTEN. then SLAUGHTER. (red)
- S14: label "Illustration" + chat: incoming "Hi, is this Sarah?" → outgoing "Sorry, wrong number" → incoming "Oh no, so sorry! I'm Mia 😊" → incoming "Good morning ☀️"
- S15: chat: incoming "I've been doing really well with crypto lately 😊" → incoming "I could show you how, if you like?"
- S16: app notification panel "Withdrawal successful · $100" then a red underline + label THE HOOK
- S17: app notification panels one after another: "Withdrawal pending" → "Tax payment required: 20%" → "Verification deposit required"
- S18: caption: MAY–JULY 2023 / 10 wire transfers
- S19: big number: $47,100,000
- S21: caption: JULY 28, 2023 / Bank closed
- S22: big number: 293 months, label "more than 24 years in federal prison"
- S23: label: "No known link to the Prince Group"
- S24: big number: $5.8 billion, label "crypto investment fraud losses, 2024 (FBI)"; then second number: ~30%, label "of crypto fraud losses came from people over 60"
- S26: chapter card: CHAPTER 2 / GOLDEN FORTUNE; then label "Illustration" + job-ad panel: "Customer service · High salary · Free housing · Flights paid"
- S28: label "Illustration" + panel: "Target: 20 contacts / day" and "Debt: $3,000 → $4,500" (the debt number counts up)
- S29: big number: ~100,000, label "people in Cambodia may be held and forced to run scams (UN OHCHR, 2023)"
- S30: caption: SIHANOUKVILLE / Cambodia
- S31: caption: 2024 / Golden Fortune compound; small source line "Radio Free Asia"
- S32: big number: 14, label "local residents and workers"
- S33: big number: $50, label "bounty per escaped worker" + tag "(reported)"
- S34: label: B1
- S35: caption-style name: PRINCE GROUP
- S36: quote: "Built at a client's request." — Prince Group spokesperson, to RFA
- S37: three numbers in a row, appearing one by one: 53 compounds · 58 survivors · 9 children; source "Amnesty International, 2025"
- S38: two numbers: 40, "tortured or ill-treated" · 32, "cases met the legal definition of slavery" (the 32 in red); source "Amnesty International, 2025"
- S39: quote: "I was someone else's property." — Title of Amnesty International's 2025 report
- S40: quote: "…work for the compound." — Survivor, to Amnesty International
- S41: big number: at least 10, label "fortified scam compounds" + tag "(alleged)"
- S42: chapter card: CHAPTER 3 / THE PRINCE; then caption: 1987 / Fujian, China
- S43: label "Illustration" + caption: FUZHOU
- S44: label: "Founded the Prince Group at 27"
- S46: caption: NEAK OKNHA / Honorary title
- S49: chapter card: CHAPTER 4 / FOLLOW THE MONEY; then caption: OCT 14, 2025 / Brooklyn, New York
- S50: panel: "United States v. Chen Zhi" / "Wire fraud conspiracy · Money laundering conspiracy" / "Maximum: 40 years"; plus label "Allegations"
- S52: caption: c. 2019 / Golden Fortune construction
- S53: quote: "…beaten until they are barely alive." — U.S. authorities, citing local residents
- S54: big number: $30,000,000 / day, label "at its peak" + tag "(alleged)"
- S55: two labels: "Ledgers of bribes" · "$3M yacht for a foreign official" + tag "(alleged)"
- S56: quote: "…not 'beaten to death.'" — Instruction attributed to Chen Zhi by U.S. prosecutors
- S59: explainer label: The blockchain = a public ledger
- S60: explainer label: Newly mined bitcoin = no history
- S62: big number: 127,271 BTC, label "≈ $15 billion · largest forfeiture action in DOJ history"
- S64: chapter card: CHAPTER 5 / THE MISSING BITCOIN
- S65: caption: AUG 2025 / Arkham Intelligence
- S66: label: "Weak key generation?" + tag "(unconfirmed)"
- S70: caption: NOV 2025 / CVERC report (China)
- S71: quote: "…clearly inconsistent with the nature of ordinary hackers." — CVERC report, 2025
- S72: label: "U.S.: rejects the claim"
- S73: list: HACK? · SEIZURE? · INSIDER?
- S75: chapter card: CHAPTER 6 / THE FALL; then big number: 146, label "people and entities sanctioned"
- S76: caption: DEC 2025 / Cambodian citizenship revoked; then stamp: REVOKED (red)
- S77: caption: JAN 2026 / Sent to China
- S79: caption: JULY 2026 / Formally arrested in China
- S80: label: "New charge: intentional injury"; then big number: 11, label "Ming family members executed (Chinese state media)"
- S81: list, one by one: HK$9B frozen (May) · 35 more sanctioned (June) · ~$1B frozen (Oct) · Prince Bank liquidated
- S82: label: "Not convicted of any crime in any country (as of publication)"
- S83: caption: JAN 2026 / Thousands released from 17+ compounds
- S84: two numbers: 73, "survivors interviewed" · 0, "recognised as trafficking victims" (the 0 in red)
- S85: chat: incoming "Hi, is this Sarah?" (with typing indicator first)
- S86: end panel: "Think you're being targeted? Stop sending money and report it." / "U.S.: ic3.gov" / "More resources in the description"
- END: "Sources in the description"

## Before you finish
- Render everything, check the contact sheet for overlaps, clipped text or anything outside the title-safe area, and fix it.
- Make sure the alpha is right: the background must be fully transparent in the .mov files (test by overlaying one on a bright image with ffmpeg).
- Send me the .mov files, the preview .mp4s and the contact sheet, and tell me how to change a text or a timing and re-render.
