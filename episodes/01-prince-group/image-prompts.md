# Episode 01 — ChatGPT image prompts

> **Superseded:** this file is for the old flat-silhouette style. For the 3D mannequin look, use `prompts-higgsfield.md`.

## How to use this

1. **Paste the STYLE BLOCK first in every new ChatGPT chat**, then one layer prompt at a time. Keep one chat per scene set so it stays consistent.
2. Each scene set has 2–4 **layers**. Generate each layer as a **separate image**. Separate layers are what let the animation give depth (parallax) and move figures.
3. Back, mid and front layers must line up with each other. Use the same framing words ("eye level, wide shot, horizon at 60% height") in each one, as written below.
4. Save files as `SC##_layer.png` (e.g. `SC03_back.png`, `SC03_mid.png`, `SC03_front.png`, `SC03_fig_guard.png`) in `episodes/01-prince-group/art/`.
5. Anything marked **code** is drawn by the animation tool (phones, chats, documents, maps, numbers). No ChatGPT image is needed for those.

---

## STYLE BLOCK (paste once per chat)

```
You are making layers for an animated documentary in a consistent silhouette style. Rules for every image:
- Flat 2D cinematic silhouette illustration, documentary mood, 16:9, high resolution.
- All people and foreground objects are SOLID PURE BLACK silhouettes: no faces, no interior detail, no outlines.
- Backgrounds are smooth atmospheric gradients in a limited palette: deep navy #0E1424, slate blue #2E3A5C, fog grey #8A93A8.
- Accent colours ONLY where I ask: warm window/lamp orange #FFB060, alarm red #E0303A, screen-glow cyan #7FD3FF.
- Depth through haze: far things lighter and lower-contrast, near things darker.
- No text, letters, logos, flags, signs, watermarks or recognisable real people or brands.
- When I say "LAYER ON TRANSPARENT", output ONLY the described elements on a transparent background (PNG). If you can't do transparency, use a flat pure #00FF00 green background instead.
Confirm, then wait for my layer requests.
```

---

## Scene sets

### SC01 — Victim at night (phone glow)
- **back:** `Wide interior of a quiet suburban living room at night, seen from eye level. Large window on the right showing a dark navy sky and distant streetlights. Soft gradient wall, no detail. Leave the lower third empty. Horizon line at 60% height.`
- **mid (LAYER ON TRANSPARENT):** `Black silhouette of a sofa and a side table with a lamp casting a warm orange #FFB060 pool of light, positioned centre-left, same eye-level framing.`
- **fig (LAYER ON TRANSPARENT):** `Black silhouette of one adult sitting on a sofa, side view, looking down at a phone held in both hands. The phone screen is a small cyan #7FD3FF rectangle that lights the figure's hands. Full body visible.`
- **fig2 (LAYER ON TRANSPARENT):** `Same adult silhouette, older (slightly hunched), sitting at a kitchen table, side view, with a laptop open; the laptop screen glows cyan #7FD3FF.`

### SC02 — Scam floor
- **back:** `Long, low-ceilinged open-plan office receding to a vanishing point, harsh fluorescent ceiling strips, barred windows on the left wall showing night. Grey-blue gradient, haze toward the back. No people.`
- **mid (LAYER ON TRANSPARENT):** `Rows of desks receding into the distance, each with 2 monitors glowing cyan #7FD3FF, and black silhouettes of seated workers hunched forward, typing. Dozens of figures, smaller toward the back.`
- **front (LAYER ON TRANSPARENT):** `Close foreground: the back of one seated worker silhouette in the lower-right corner, large, with a phone in one hand and a monitor glow on the shoulder. Out-of-focus feel.`
- **fig_guard (LAYER ON TRANSPARENT):** `Black silhouette of a standing guard walking, side view, arms behind back, full body.`

### SC03 — Compound exterior at night
- **back:** `Night sky gradient navy to fog grey, low clouds, faint distant city glow on the horizon. Horizon at 65% height.`
- **mid (LAYER ON TRANSPARENT):** `Cluster of 6–10 storey concrete buildings in silhouette with grids of small windows, about a third lit orange #FFB060, a few lit cyan. Some balconies enclosed with bars. Horizon at 65% height.`
- **front (LAYER ON TRANSPARENT):** `High perimeter wall across the full width with coils of razor wire on top, one guard tower on the left with a single spotlight beam, a closed metal gate in the centre lit by one red #E0303A lamp.`

### SC04 — Sihanoukville-style coastal city
- **back:** `Dusk sky over the sea, navy to slate with a thin last band of light at the horizon. Calm sea in the lower third.`
- **mid (LAYER ON TRANSPARENT):** `Skyline silhouette of half-finished high-rise towers with exposed floors, tower cranes standing idle, a few garish casino buildings with blocks of red and cyan light. Generic, no signs.`
- **front (LAYER ON TRANSPARENT):** `Foreground of overgrown empty lots, a chain-link fence and a lone streetlight, all black silhouette.`

### SC05 — Arrival (airport road / van)
- **back:** `Night highway receding into darkness, palm trees and flat land, faint airport lights far behind. Wide shot.`
- **mid (LAYER ON TRANSPARENT):** `Black silhouette of a minivan, side view, facing right, with two faint orange-lit windows showing small passenger silhouettes inside.`
- **fig (LAYER ON TRANSPARENT):** `Black silhouette of a young adult with a backpack and a rolling suitcase, standing, side view facing right, full body.`

### SC06 — Dormitory
- **back:** `Cramped concrete room, one small high window with bars and moonlight coming through as a pale beam.`
- **mid (LAYER ON TRANSPARENT):** `Two rows of metal bunk beds in black silhouette, with a few seated or lying figures, hanging laundry.`

### SC07 — Corridor (implied violence; never show it)
- **back:** `Long narrow concrete corridor with a single bare bulb, doors along both sides, vanishing point centre. Dim, grey-blue.`
- **fig (LAYER ON TRANSPARENT):** `Large black silhouette of a guard standing at the end of a corridor holding a baton loosely at his side, seen from the front, full body. Long shadow.`
- **door (LAYER ON TRANSPARENT):** `One black door, half open, with a thin red #E0303A light spilling out of the gap.`

### SC08 — Internet café, Fuzhou, 2000s (illustration)
- **back:** `Small, dim internet café interior from the 2000s, rows of bulky CRT monitors glowing cyan, haze, low ceiling.`
- **fig (LAYER ON TRANSPARENT):** `Black silhouette of a young man in his late teens standing behind a counter, side view, looking over the room.`

### SC09 — Corporate tower (Prince-style HQ, generic)
- **back:** `Night city sky gradient with soft haze.`
- **mid (LAYER ON TRANSPARENT):** `One tall glass skyscraper silhouette, centred, many lit floors in warm orange, a spire on top, smaller towers on either side. Generic, no logo.`
- **fig (LAYER ON TRANSPARENT):** `Black silhouette of a man in a tailored suit standing at a floor-to-ceiling window, seen from behind, hands in pockets, looking out over the city.`

### SC10 — Gala / power
- **back:** `Grand ballroom with chandeliers glowing warm orange, soft bokeh, high ceiling.`
- **mid (LAYER ON TRANSPARENT):** `Crowd of formal-dress silhouettes holding glasses, in groups, mid-distance.`
- **fig (LAYER ON TRANSPARENT):** `Two black silhouettes in suits shaking hands, side view, centre, one younger and one older. Full body.`

### SC11 — US federal courthouse (generic)
- **back:** `Overcast dawn sky gradient.`
- **mid (LAYER ON TRANSPARENT):** `Generic modern federal courthouse building in black silhouette, tall facade, wide steps, flagpole with no flag details.`
- **front (LAYER ON TRANSPARENT):** `Street-level foreground: a lamp post, a parked car and two news-camera tripods with silhouette camera operators.`

### SC12 — Yacht
- **back:** `Night sea and sky, moon low with a reflection streak.`
- **mid (LAYER ON TRANSPARENT):** `Black silhouette of a large luxury motor yacht, side view, a few warm orange portholes lit.`

### SC13 — London townhouse in rain
- **back:** `Dark rainy night sky, fog grey haze.`
- **mid (LAYER ON TRANSPARENT):** `Row of tall 4-storey terraced townhouses in black silhouette, one central house with tall windows lit warm orange, wrought-iron railings, wet street reflections.`

### SC14 — Bitcoin mining farm
- **back:** `Huge dark warehouse interior, long vanishing point, haze.`
- **mid (LAYER ON TRANSPARENT):** `Endless rows of metal racks packed with mining machines in black silhouette, tiny cyan and green status lights, cable bundles hanging, large industrial fans on the right wall.`

### SC15 — Screens in the dark (the 2020 heist / the Arkham analyst)
- **back:** `Completely dark room, only the glow of screens on the far wall, cyan haze.`
- **fig (LAYER ON TRANSPARENT):** `Black silhouette of an anonymous person seen from behind, hooded, sitting before three large monitors. Monitors are plain glowing cyan rectangles, no text.`
- **fig2 (LAYER ON TRANSPARENT):** `Same room, but a black silhouette of an analyst seen from behind with no hood, short hair, leaning in toward the monitors, one hand on the chin.`

### SC16 — Government building (sanctions)
- **back:** `Morning sky gradient, pale.`
- **mid (LAYER ON TRANSPARENT):** `Generic neoclassical government building with columns, black silhouette, wide, no flags or text.`

### SC17 — Night airport tarmac (handover)
- **back:** `Night airport tarmac, distant runway lights, wet ground reflecting lights.`
- **mid (LAYER ON TRANSPARENT):** `Black silhouette of a mid-size jet with stairs down, door open with orange light.`
- **fig (LAYER ON TRANSPARENT):** `Three black silhouettes walking toward the right: two uniformed officers either side of one man in a plain jacket with head lowered, side view.`

### SC18 — Courtroom (generic, no national symbols)
- **back:** `Dim courtroom seen from the gallery, high judge's bench in the distance with a single overhead light, rows of empty benches.`
- **fig (LAYER ON TRANSPARENT):** `Lone black silhouette of a man standing in a defendant's box, seen from behind, flanked by two guards.`

### SC19 — Gate at dawn (survivors released)
- **back:** `Dawn sky with a faint warm band at the horizon, dusty road leading away.`
- **mid (LAYER ON TRANSPARENT):** `Compound gate wide open in a high wall with razor wire.`
- **fig (LAYER ON TRANSPARENT):** `Small group of 6–8 black silhouettes walking away down the road carrying bags, some looking back, side view.`

### SC20 — Small-town Kansas bank
- **back:** `Wide flat prairie horizon at dusk, huge sky gradient from slate blue to a thin warm band, a tall grain elevator silhouette far in the distance. Horizon at 65% height.`
- **mid (LAYER ON TRANSPARENT):** `Small-town main street in black silhouette: a modest one-storey brick bank building with a flat roof and two front windows, power lines and poles, a pickup truck parked outside. No signs or text.`
- **window (LAYER ON TRANSPARENT):** `The same bank's front windows only, lit warm orange #FFB060, with a black silhouette of a man in shirt sleeves seated at a desk, looking at a phone that glows cyan.`
- **board (LAYER ON TRANSPARENT):** `Interior: black silhouettes of 6 people seated around a long boardroom table under a single hanging lamp, one man standing at the head of the table. Side view.`

### SC21 — Outside the compound wall (locals' view)
- **back:** `Dusk sky, dusty red-earth road running alongside a long high wall, palm trees, haze. Eye level, horizon at 60% height.`
- **mid (LAYER ON TRANSPARENT):** `A long concrete perimeter wall with razor wire, running from the left edge into the distance, one guard post with a single light.`
- **fig (LAYER ON TRANSPARENT):** `Small black silhouettes of 3 local residents beside parked motorbikes at the roadside, one pointing toward the wall. Side view, full body.`
- **chase (LAYER ON TRANSPARENT):** `One small black silhouette running left along the base of a wall, and two guard silhouettes running after them from the right. Side view, full body, small in frame.`

---

## Drawn by code (no ChatGPT needed)
| ID | What |
|---|---|
| UI_CHAT | Phone chat screen: bubbles typing in, read receipts, timestamps |
| UI_APP | Fake trading app: balance counter climbing, green chart, then "Withdrawal pending" and "Tax required" pop-ups, then a spinner forever |
| UI_DOC | Indictment and report pages: blurred legal text, highlighted quote lines, red circles, "ALLEGED" stamp |
| UI_STAT | Big number reveals: $15,000,000,000, 127,271 BTC, $5.8B, 100,000, $30M/DAY |
| UI_MAP | Dark world map: Cambodia pulse, routes to the US/UK/China, Hong Kong |
| UI_CHAIN | Blockchain view: wallets as nodes, 127k BTC draining in a 2-hour timer, then "dormant" years ticking |
| UI_TITLE | Title card, chapter cards, "Illustration" and "Allegations" labels, end card |

---

## Thumbnail (generate separately at 1280x720)
```
Using the same silhouette style: a black silhouette of a man in a suit seen from behind, standing on the balcony of a glass skyscraper at night. Far below him, a walled compound with razor wire and hundreds of tiny lit windows. One strong red #E0303A glow rising from the compound lights the underside of the balcony. High contrast, dark, cinematic. Leave the left 40% of the frame emptier for text.
```
Text to add (by code or in an editor): **$15 BILLION** (big, white), with a small red tag: **SCAM EMPIRE**.

## Title options
1. The $15 Billion Scam Empire Hiding in Plain Sight
2. The Prince of Scams: How a Cambodian Tycoon Was Accused of Running a Slave-Labour Empire
3. The Biggest Seizure in US History Has a Mystery
4. "Sorry, Wrong Number": The $15 Billion Text Message

Option 3 leads with the bitcoin mystery and carries the lowest legal risk.
