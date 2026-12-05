# Episode 01 — Image + motion prompts (ChatGPT → Magnific)

One pair of prompts per script beat (`[S##]` in `script.md`):
1. **ChatGPT**: makes the still image (the first frame).
2. **Magnific**: animates that image.

Use this file instead of `image-prompts.md`, which was for the earlier flat-silhouette style. This file matches the
3D faceless-mannequin look of your reference image.

---

## Step 0 — set up once

### A. Style block: paste at the start of every ChatGPT chat
```
Style rules for every image in this project:
- Cinematic 3D render, like a still from a high-end animated documentary. 16:9 landscape.
- All people are faceless, smooth, matte light-grey mannequin figures: no eyes, nose, mouth or hair. Their clothes are the same grey material unless I give a colour.
- Realistic, detailed environments. Moody volumetric lighting with haze and light shafts. Desaturated cool palette, with warm practical lights (lamps, windows) and occasional red accent lights.
- Shallow depth of field, 35mm lens look.
- No readable text, logos, flags, seals, brand names or real people. Leave screens, papers and signs blank unless I say otherwise.
- Keep subjects fully inside the frame with some space around them, so the image can be animated.
Confirm, then wait for my scene prompts.
```

### B. Recurring characters: make a reference sheet first
Generate this once, then **attach it to every later prompt that uses one of these characters** in ChatGPT, and in Magnific too if your model accepts a reference image:
```
Character reference sheet, same style, plain grey studio background, each character shown full-body front and side:
1. THE TYCOON: slim young mannequin, dark charcoal tailored suit, white open-collar shirt, gold wristwatch.
2. THE BANKER: middle-aged, slightly heavier mannequin, white short-sleeve dress shirt, loosened dark tie, grey slacks, glasses.
3. WORKER: young slim mannequin, plain grey t-shirt, lanyard with a blank ID card.
4. GUARD: broad mannequin in a black uniform, black cap, radio on the shoulder, baton on the belt.
5. RECRUIT: young mannequin with a backpack and a rolling suitcase.
6. ANALYST: mannequin in a dark knit sweater.
```

### C. Magnific settings: use ONE model for every shot
- **Model: Kling 3.0** for all 86 beats. It's strong at human movement, and Magnific describes it as keeping characters "locked in", which is what keeps the mannequins consistent from shot to shot.
- **Lock these settings and never change them mid-episode:**
  - Mode: **image-to-video**, with the ChatGPT image as the start frame
  - Aspect ratio **16:9**, resolution **1080p**
  - The same quality tier for every clip (pick it once, after testing)
  - The same clip length for every clip (5 s; use a second clip for long beats)
  - **Native audio off**, or mute it in the edit. You're using your own music and sound effects.
- **If a shot fails,** simplify the motion prompt and re-roll on Kling 3.0. Don't switch models; a different model changes the look.
- **Start + end frame:** if Kling 3.0 offers an end-frame upload, use it for the before → after beats: S17 (lamp on → off), S44 (half-built → finished tower), S74 (city lit → dark), S83 (gate closed → open). Make the end image in ChatGPT as "the same scene, with only this one change".

### D. General tips
- **One camera move + one simple action per clip.** The more you ask for, the more the figures warp.
- Clips are short (about 5 s) and most beats run about 10 s of narration. For long beats, either generate a longer clip, or make a **second clip from the same image with a different camera move** and cut between them.
- If faces start appearing on the mannequins, add: *"figures remain faceless mannequins"*.
- **Don't ask Magnific for text.** Every "Edit text" line below gets added in editing (I can do that part).
- Violence is only ever implied: chases, doors, shadows, sound. Never ask for physical contact.

---

## COLD OPEN

**S01** — *"It's the last week of December 2020. LuBian…"*
- **ChatGPT:** `Vast dark warehouse filled with endless rows of bitcoin mining machines on metal racks, tiny green and blue status LEDs, hanging cable bundles, big industrial fans on the wall. Two WORKER mannequins walk down the central aisle away from camera. Cold blue haze, light shafts from high windows.`
- **Magnific:** `Slow dolly forward down the central aisle. Status LEDs blink, fans spin, the two workers keep walking away. Haze drifts through the light shafts.`
- **Edit text:** DECEMBER 2020 · LUBIAN MINING POOL

**S02** — *"…almost all of its bitcoin is gone."*
- **ChatGPT:** `Control room inside the mining warehouse at night: a wall of monitors all glowing red with blank warning panels. One ANALYST mannequin stands frozen in front of them, red light across the body. Dark room, haze.`
- **Magnific:** `Slow push-in toward the analyst. Screens pulse red. The analyst slowly raises one hand to the head.`
- **Edit text:** ≈127,000 BTC · ≈$3.5 BILLION

**S03** — *"LuBian never announces the theft… asking for the money back."*
- **ChatGPT:** `Dim office at night. A mannequin sits alone at a desk typing on a laptop whose screen glows cyan. Papers everywhere, a window with distant city lights. Small glowing particles drift up from the laptop into the dark like fireflies.`
- **Magnific:** `Static camera with a slight drift right. The figure types, pauses, presses a key. Glowing particles rise from the screen and fade into the darkness.`
- **Edit text:** 1,516 MESSAGES

**S04** — *"Nobody answers. And the stolen coins don't move."*
- **ChatGPT:** `An abandoned room: a closed laptop on a dusty desk, cobwebs, morning light through half-closed blinds, dust floating in the light beams.`
- **Magnific:** `Very slow push-in. Time-lapse feel: the shadows of the blinds sweep across the desk as days pass. Dust drifts.`
- **Edit text:** 2021 · 2022 · 2023 · 2024

**S05** — *"…the custody of the United States government."*
- **ChatGPT:** `Massive neoclassical government building at dawn, wide stone steps, tall columns, wet pavement, morning mist. Two mannequins in dark suits walk up the steps carrying a black briefcase. No flags or text.`
- **Magnific:** `Slow crane up and push-in. The two figures climb the steps. Mist drifts across the pavement.`

**S06** — *"By then, they're worth around fifteen billion dollars…"*
- **ChatGPT:** `Night. Penthouse office at the top of a skyscraper, floor-to-ceiling windows over a glittering tropical city. THE TYCOON stands at the window seen from behind, hands in pockets. Warm interior lamps, reflections in the glass.`
- **Magnific:** `Slow dolly-in toward the tycoon's back. City lights twinkle. He turns his head slightly to one side.`
- **Edit text:** ≈ $15,000,000,000

**S07** — *"They accuse him of building his fortune on… walled compounds…"*
- **ChatGPT:** `Aerial night view of a walled compound of concrete high-rise blocks in a tropical landscape: high perimeter walls with razor wire, guard towers with searchlights, hundreds of lit windows, palm trees, haze.`
- **Magnific:** `Slow drone fly-over moving forward. Searchlight beams sweep across the walls. Windows flicker.`

**S08** — *"But the bitcoin will turn out to be the least of his problems."*
- **ChatGPT:** `Same penthouse as before. THE TYCOON now faces the camera, backlit by the city. A phone on the glass desk in front of him glows red.`
- **Magnific:** `Slow push-in on the tycoon. The phone lights up red and vibrates; he looks down at it.`

**SPONSOR** — (your sponsor read; no prompts)

**S09** — *(content warning and sources)*
- **ChatGPT:** `Dark archive room: tall shelves of case files and binders, one desk with a lamp lighting a neat stack of documents. Dust in the lamp beam.`
- **Magnific:** `Slow lateral track along the shelves toward the desk. Dust floats in the lamp light.`
- **Edit text:** warning and sources text

**TITLE**
- **ChatGPT:** `Ground-level view of a compound's steel gate at night in heavy rain. A single red lamp above the gate, razor wire on top, puddles reflecting red.`
- **Magnific:** `Static camera. Rain falls, the red lamp flickers, the gate shudders slightly.`
- **Edit text:** episode title

---

## CHAPTER 1 — WRONG NUMBER

**S10** — *"Elkhart, Kansas."*
- **ChatGPT:** `Small rural town main street on the American plains at golden hour: low brick buildings, power lines, pickup trucks, a tall grain elevator in the distance, a flat endless horizon. A few mannequin townspeople on the sidewalk.`
- **Magnific:** `Slow pan right along the main street. A pickup truck drives past, townspeople walk.`
- **Edit text:** ELKHART, KANSAS

**S11** — *"Shan Hanes is the CEO of the local bank…"*
- **ChatGPT:** `Interior of a small-town bank: wood panelling, teller counter, warm afternoon light. THE BANKER shakes hands with an elderly mannequin customer wearing a cap.`
- **Magnific:** `Slow push-in. They shake hands; the banker pats the customer's shoulder.`
- **Edit text:** SHAN HANES — CEO, HEARTLAND TRI-STATE BANK

**S12** — *"In late 2022… pig butchering."*
- **ChatGPT:** `THE BANKER alone in his small office in the evening, desk lamp on, looking down at a phone whose glow lights him. A family photo frame on the desk (blank figures).`
- **Magnific:** `Slow push-in. The phone screen brightens; he tilts his head, then starts typing a reply.`
- **Edit text:** 杀猪盘 sha zhu pan → PIG BUTCHERING

**S13** — *"First, you fatten the pig. Then, you slaughter it."*
- **ChatGPT:** `An empty farm pen inside a dark barn at night, a feeding trough, straw, a single bare bulb hanging from a wire, long shadows.`
- **Magnific:** `The bulb swings slowly and the shadows sway. Slow push-in.`
- **Edit text:** FATTEN. / SLAUGHTER.

**S14** — *"It usually starts with a message from a stranger…"*
- **ChatGPT:** `Cosy living room at night. A middle-aged mannequin sits on a sofa under a warm lamp, holding a phone, a cup of tea on the side table.`
- **Magnific:** `The phone lights up and buzzes. The figure picks it up and reads. Slow push-in.`
- **Edit text:** chat bubbles · "Illustration"

**S15** — *"Then, almost casually, money comes up…"*
- **ChatGPT:** `Over-the-shoulder close-up of a mannequin holding a smartphone. The screen shows a blank app layout with a rising green line chart, no text.`
- **Magnific:** `Slow push toward the phone. The green line on screen grows upward as the thumb scrolls.`

**S16** — *"The app looks real… That first withdrawal is the hook."*
- **ChatGPT:** `Same living room. The figure now leans over a laptop on the coffee table, the screen glowing green, eager posture.`
- **Magnific:** `The figure leans in and clicks; the screen brightens green. Slight dolly-in.`
- **Edit text:** THE HOOK

**S17** — *"So you put in more… Then the app stops loading."*
- **ChatGPT:** `Same living room late at night, the lamp off. Only the laptop screen glows red. The figure is slumped with head in hands.`
- **Magnific:** `Slow pull-back. The screen flickers red; the figure lowers its head further into its hands.`

**S18** — *"Hanes doesn't just lose his own money… ten wire transfers…"*
- **ChatGPT:** `The small-town bank at night, empty except THE BANKER at a computer. Single desk lamp, blinds half closed, papers stacked, a wall clock.`
- **Magnific:** `Slow dolly-in from the doorway. He types and clicks; the screen glow pulses with each click.`
- **Edit text:** MAY–JULY 2023 · 10 WIRE TRANSFERS

**S19** — *"In total: forty-seven point one million dollars."*
- **ChatGPT:** `Inside a small bank vault, the heavy door wide open, metal shelves completely empty, a single overhead light, dust in the air.`
- **Magnific:** `Slow push into the empty vault. The light flickers once.`
- **Edit text:** $47,100,000

**S20** — *"…he lies to the bank's board, its investors and its employees…"*
- **ChatGPT:** `Small boardroom: six mannequins seated around a table, THE BANKER standing at the head of the table with an open-palm gesture. Blinds, afternoon light.`
- **Magnific:** `Slow orbit around the table. The banker gestures calmly; seated figures nod.`

**S21** — *"On July 28th, 2023, regulators shut Heartland Tri-State down."*
- **ChatGPT:** `The bank's exterior in the morning. Mannequins in plain dark windbreakers carry cardboard boxes out of the front door; a small crowd of townspeople watches from across the street.`
- **Magnific:** `Static wide shot. The officials walk out carrying boxes; the townspeople turn to each other.`
- **Edit text:** JULY 28, 2023 — BANK CLOSED

**S22** — *"…more than twenty-four years in federal prison."*
- **ChatGPT:** `Federal courtroom, wood panelling, soft overhead light. THE BANKER stands at the defendant's table beside a lawyer; the judge sits at the high bench in the background.`
- **Magnific:** `Slow push-in on the banker. He lowers his head.`
- **Edit text:** 293 MONTHS (24+ YEARS)

**S23** — *"There's no evidence the people who scammed Shan Hanes had anything to do with the Prince Group…"*
- **ChatGPT:** `The banker's empty office in the evening: chair pushed back, a phone lying face-down on the desk.`
- **Magnific:** `Very slow push-in. The phone buzzes once on the desk.`
- **Edit text:** No known link to Prince Group

**S24** — *"In 2024, the FBI recorded 5.8 billion dollars…"*
- **ChatGPT:** `A dark suburban street at night, seen from above. Many house windows each show a faint cyan phone glow and a mannequin inside.`
- **Magnific:** `Slow crane up revealing more and more houses with glowing windows.`
- **Edit text:** $5.8 BILLION · ~30% FROM PEOPLE OVER 60

**S25** — *"So who's sending all those messages?"*
- **ChatGPT:** `A long dark office. In the foreground, the back of a WORKER holding a phone; only screens light the room.`
- **Magnific:** `Slow push toward the worker's back. The phone screen glows brighter.`

---

## CHAPTER 2 — GOLDEN FORTUNE

**S26** — *"It usually starts with a job ad…"*
- **ChatGPT:** `A small apartment in a busy Asian city at night. The RECRUIT sits on a bed looking at a laptop that shows a blank job-listing layout. Neon light through the window, a half-packed bag on the floor.`
- **Magnific:** `Push-in. The recruit leans forward, nods, and reaches for the bag.`
- **Edit text:** job ad · "Illustration"

**S27** — *"They fly in… And then, survivors say, their passports are taken."*
- **ChatGPT:** `Night, outside a tropical airport arrivals area. The RECRUIT with backpack and suitcase steps toward a dark minivan whose side door is held open by a mannequin in a black polo shirt.`
- **Magnific:** `Static camera. The recruit climbs in, the door slides shut, the van pulls away.`

**S28** — *"They're given quotas… And the debt only grows."*
- **ChatGPT:** `Huge open-plan office: rows of desks with dual monitors, dozens of WORKER mannequins typing, fluorescent tube lighting, barred windows. A GUARD walks slowly between the rows. A blank whiteboard at the front.`
- **Magnific:** `Slow dolly along the aisle following the guard. The workers keep typing; one fluorescent tube flickers.`
- **Edit text:** quota board

**S29** — *"…around one hundred thousand people in Cambodia…"*
- **ChatGPT:** `Aerial view at dusk of a sprawling district of fenced compounds and dormitory blocks stretching to the horizon, lights coming on.`
- **Magnific:** `Slow drone pull-back revealing more and more compounds.`
- **Edit text:** ~100,000 · UN OHCHR, 2023

**S30** — *"…Sihanoukville, a coastal city that boomed with casinos, then emptied out…"*
- **ChatGPT:** `Coastal city at dusk: half-finished concrete skyscrapers with exposed floors, idle cranes, a few casino buildings glowing red and gold, an empty highway in the foreground.`
- **Magnific:** `Slow pan left across the skyline. Casino lights blink; clouds drift.`
- **Edit text:** SIHANOUKVILLE, CAMBODIA

**S31** — *"In early 2024, Radio Free Asia publishes an investigation… Golden Fortune."*
- **ChatGPT:** `Newsroom at night. A reporter mannequin at a desk covered in printed maps and blank satellite photos of a compound; a pinboard with red string; desk lamp.`
- **Magnific:** `Slow push-in. The reporter pins a photo to the board and runs a finger along the red string.`
- **Edit text:** GOLDEN FORTUNE · Radio Free Asia, 2024

**S32** — *"Fourteen people who live nearby talk to its reporters…"*
- **ChatGPT:** `Dusty red-earth roadside next to a long, high compound wall with razor wire. Three local mannequins stand beside parked motorbikes, one pointing at the wall. Palm trees, late afternoon light.`
- **Magnific:** `Slow track right. One figure points; the others turn to look.`
- **Edit text:** 14 RESIDENTS

**S33** — *"…security guards violently subdue workers who tried to escape… fifty-dollar bounty…"*
- **ChatGPT:** `Night, along the base of the compound wall. One WORKER runs toward camera-left; two GUARDS with flashlights chase from behind, beams cutting through the dust.`
- **Magnific:** `Handheld tracking shot. The worker runs; the guards chase with swinging flashlight beams. No physical contact.`
- **Edit text:** $50 BOUNTY PER ESCAPEE (reported)

**S34** — *"…a building called B1…"*
- **ChatGPT:** `Inside a concrete building: a narrow corridor lined with metal doors. At the end, one door is slightly open with red light spilling out; a GUARD stands beside it. The letters "B1" are stencilled on the wall.`
- **Magnific:** `Slow push down the corridor toward the door. The bulb flickers; the guard turns its head toward camera.`
- **Edit text:** B1 (if the image text comes out wrong)

**S35** — *"…one of Cambodia's most powerful companies: the Prince Group."*
- **ChatGPT:** `Night. A modern glass skyscraper with a decorative golden spire, towering over a tropical city. No logo.`
- **Magnific:** `Slow tilt up the tower as its floors light up one by one.`
- **Edit text:** PRINCE GROUP

**S36** — *"A Prince Group spokesperson tells RFA the company built Golden Fortune…"*
- **ChatGPT:** `Corporate press room: a spokesperson mannequin in a suit at a podium with no logo, microphones, out-of-focus reporters in the foreground.`
- **Magnific:** `Slow push-in. The spokesperson makes a dismissive hand gesture; camera flashes pop.`
- **Edit text:** "Built at a client's request"

**S37** — *"…Amnesty International publishes its own investigation…"*
- **ChatGPT:** `Modest office with soft window light. A researcher mannequin with a notebook interviews a survivor mannequin seated across a small table, survivor's back to camera, a recorder on the table.`
- **Magnific:** `Slow orbit. The researcher writes notes; the survivor gestures slowly.`
- **Edit text:** 53 COMPOUNDS · 58 SURVIVORS · 9 CHILDREN

**S38** — *"Forty say they were tortured… slavery."*
- **ChatGPT:** `Dark dormitory with rows of metal bunk beds. One small barred window lets in a beam of moonlight. A single WORKER sits on the edge of a lower bunk, head bowed.`
- **Magnific:** `Very slow push-in. The moonlight beam drifts; the figure stays still, shoulders rising with breath.`
- **Edit text:** 40 · 32

**S39** — *"I was someone else's property."*
- **ChatGPT:** `Close-up of a WORKER's hands resting on a desk next to a phone; a lanyard with a blank ID card lies beside them. Harsh fluorescent light.`
- **Magnific:** `Static. The fingers slowly curl into a fist.`
- **Edit text:** the quote

**S40** — *"…the police 'work for the compound'…"*
- **ChatGPT:** `Night, at the compound gate. A police pickup truck with flashing blue lights is parked by the gate; a police mannequin chats casually with a GUARD.`
- **Magnific:** `Slow push-in. The police officer and guard shake hands; blue light washes over the wall.`
- **Edit text:** the quote

**S41** — *"…at least ten."*
- **ChatGPT:** `High aerial night view over a dark tropical landscape: ten scattered walled compounds glowing in the darkness, connected by thin roads.`
- **Magnific:** `Slow drone rise and tilt down, revealing all the compounds.`
- **Edit text:** AT LEAST 10 (alleged)

---

## CHAPTER 3 — THE PRINCE

**S42** — *"Chen Zhi is born in 1987, in Fujian province…"*
- **ChatGPT:** `A coastal town in southeastern China in the late 1980s: misty green hills, tiled rooftops, fishing boats in a harbour, morning light.`
- **Magnific:** `Slow pan across the rooftops. Boats bob; mist drifts.`
- **Edit text:** 1987 — FUJIAN, CHINA

**S43** — *"…an internet café and gaming centres in the city of Fuzhou."*
- **ChatGPT:** `A crowded early-2000s internet café: rows of bulky CRT monitors glowing, young mannequins gaming with headphones, smoky haze. A young mannequin stands behind the counter watching the room.`
- **Magnific:** `Slow dolly toward the counter. Monitors flicker; the gamers click.`
- **Edit text:** FUZHOU · "Illustration"

**S44** — *"By the early 2010s, he's in Cambodia… he founds the Prince Group."*
- **ChatGPT:** `Sunrise over a construction site. THE TYCOON, younger, stands in a suit looking up at a half-built skyscraper with cranes; a South-East Asian city skyline behind.`
- **Magnific:** `Time-lapse: the cranes swing and the building rises floor by floor while the camera slowly pushes in.`
- **Edit text:** FOUNDED AT 27

**S45** — *"Real estate. Banking. An airline…"*
- **ChatGPT:** `Luxury corporate lobby: marble floors, gold accents, a large blank screen on the wall, a model airliner in a glass case, mannequins in suits walking through.`
- **Magnific:** `Smooth steadicam glide across the lobby. People walk past; the screen glows.`

**S46** — *"…the title Neak Oknha…"*
- **ChatGPT:** `Formal ceremony hall with chandeliers. THE TYCOON receives a medal from an older mannequin official; rows of seated guests; photographers at the side.`
- **Magnific:** `Slow push-in. The medal is placed, camera flashes pop, guests applaud.`
- **Edit text:** NEAK OKNHA

**S47** — *"To the outside world, he's a self-made success story."*
- **ChatGPT:** `Magazine-cover-style portrait: THE TYCOON posing confidently in his penthouse, the city behind, dramatic lighting. No text.`
- **Magnific:** `Slow orbit around the tycoon. He adjusts his cufflink.`

**S48** — *"But in Washington and London, investigators are building a very different picture."*
- **ChatGPT:** `Investigations office at night: analyst mannequins at desks with monitors, a large corkboard covered in blank photos, maps and red string.`
- **Magnific:** `Slow track along the desks. One analyst stands and pins a new photo to the board.`

---

## CHAPTER 4 — FOLLOW THE MONEY

**S49** — *"October 14th, 2025. Brooklyn, New York…"*
- **ChatGPT:** `Exterior of a modern federal courthouse in New York on a grey, rainy day. News cameras on tripods and reporter mannequins holding umbrellas outside.`
- **Magnific:** `Slow push toward the entrance. Rain falls; reporters shift under umbrellas.`
- **Edit text:** OCT 14, 2025 — BROOKLYN

**S50** — *"The charges: wire fraud conspiracy and money laundering conspiracy…"*
- **ChatGPT:** `Close-up of a thick legal document on a prosecutor's desk under lamp light, a fountain pen beside it, a mannequin hand holding a heavy stamp above it. No readable text.`
- **Magnific:** `The hand brings the stamp down on the document. Slight push-in.`
- **Edit text:** UNITED STATES v. CHEN ZHI · charges · Max 40 years · "Allegations"

**S51** — *"…trafficked thousands of migrant workers into at least ten fortified compounds…"*
- **ChatGPT:** `Night. Buses arrive at a floodlit compound gate; a line of WORKER mannequins with bags files in under the watch of GUARDS.`
- **Magnific:** `Slow pan following the line of figures walking through the gate.`

**S52** — *"Golden Fortune is named in the indictment… around 2019…"*
- **ChatGPT:** `Daytime construction site of a large walled compound: cranes, scaffolding, concrete walls going up, workers in hard hats. A foreman mannequin in a suit studies blueprints.`
- **Magnific:** `Slow push-in. Cranes swing; the foreman points at the plan.`
- **Edit text:** GOLDEN FORTUNE — c. 2019

**S53** — *"…'beaten until they are barely alive.'"*
- **ChatGPT:** `Night. A villager mannequin looks out from the dark window of a small wooden house; across the road, the compound wall is lit by a harsh floodlight.`
- **Magnific:** `Slow push over the villager's shoulder toward the wall. The floodlight flickers; shadows move across the wall in the distance.`
- **Edit text:** the quote

**S54** — *"…as much as thirty million dollars a day."*
- **ChatGPT:** `Cash-counting room: tables with money-counting machines and stacks of banknotes, mannequins in shirts counting, hanging lamps, a GUARD at the door.`
- **Magnific:** `Slow dolly. The counting machines whir and the bills flutter.`
- **Edit text:** UP TO $30,000,000 / DAY (alleged)

**S55** — *"…ledgers of bribes… a three-million-dollar yacht…"*
- **ChatGPT:** `Luxury motor yacht at night in a marina with warm lights. Two mannequins in suits on the deck shake hands; one hands over a briefcase.`
- **Magnific:** `Slow orbit. The handshake, the briefcase changes hands, water ripples.`
- **Edit text:** LEDGERS OF BRIBES · $3M YACHT (alleged)

**S56** — *"…that he not be 'beaten to death.'"*
- **ChatGPT:** `Dim office. THE TYCOON sits behind a large desk holding a phone to his ear; a GUARD stands waiting in front of the desk. A single desk lamp.`
- **Magnific:** `Slow push-in. The tycoon listens, then raises one finger as if giving an instruction; the guard nods.`
- **Edit text:** the quote

**S57** — *"So how do you move that much scam money without anyone noticing?"*
- **ChatGPT:** `A dark room. Stacks of cash on a table beside an open laptop. The edges of the cash dissolve into glowing golden particles.`
- **Magnific:** `The cash dissolves into particles that stream into the laptop screen.`

**S58** — *"…part of the answer is bitcoin mining."*
- **ChatGPT:** `Low-angle close-up of bitcoin mining machines: spinning fans, blinking LEDs, cables, cool blue light.`
- **Magnific:** `Slow slide along the racks. Fans spin, LEDs blink.`

**S59** — *"Every bitcoin transaction is recorded on the blockchain…"*
- **ChatGPT:** `A giant glowing ledger book floating in a dark void, its pages filled with endless lines of light (no readable text). Small mannequin figures stand around it looking up.`
- **Magnific:** `The pages turn slowly and the light lines scroll. The camera orbits.`
- **Edit text:** THE BLOCKCHAIN = A PUBLIC LEDGER

**S60** — *"But newly mined bitcoin is… like freshly printed cash."*
- **ChatGPT:** `A printing press in a dark room producing crisp, brightly glowing banknote sheets, clean and new.`
- **Magnific:** `Sheets slide out of the press. Slow push-in.`
- **Edit text:** NEWLY MINED = NO HISTORY

**S61** — *"…a London townhouse, a yacht and fine art."*
- **ChatGPT:** `Elegant London townhouse interior at night, rain on tall windows, large abstract paintings in gold frames. THE TYCOON admires one painting, glass in hand.`
- **Magnific:** `Slow track. Rain streaks down the windows; the tycoon turns away from the painting.`

**S62** — *"…127,271 bitcoin… the largest forfeiture action in its history."*
- **ChatGPT:** `High-security vault room: a massive round steel vault door wide open, revealing racks of small glowing hardware devices. Two agent mannequins in suits stand inside.`
- **Magnific:** `Slow push-in through the vault door. Lights switch on row by row.`
- **Edit text:** 127,271 BTC · ≈$15B · LARGEST FORFEITURE IN DOJ HISTORY

**S63** — *"But how did the U.S. government get its hands on Chen Zhi's bitcoin?"*
- **ChatGPT:** `An agent mannequin alone in a dim office, looking at a monitor that shows a blank glowing network graph, chin in hand.`
- **Magnific:** `Slow push-in. The graph lines glow; the agent leans back in the chair.`

---

## CHAPTER 5 — THE MISSING BITCOIN

**S64** — *"Remember LuBian…?"*
- **ChatGPT:** `The same mining warehouse as the opening, now abandoned: machines dark, dust everywhere, cables hanging, a single shaft of light.`
- **Magnific:** `Slow dolly forward. Dust drifts through the light shaft.`
- **Edit text:** chapter card

**S65** — *"…Arkham Intelligence goes digging through old transactions, and finds it."*
- **ChatGPT:** `Modern analytics office at night. The ANALYST sits at a triple-monitor setup showing glowing network-graph visuals (no text), coffee cups around.`
- **Magnific:** `Push-in. The analyst scrolls, stops, and suddenly leans toward the screen.`
- **Edit text:** ARKHAM INTELLIGENCE — AUG 2025

**S66** — *"…weak security in the way LuBian generated its private keys…"*
- **ChatGPT:** `Macro shot of a glowing digital padlock made of light, with hairline cracks spreading across it. Dark background.`
- **Magnific:** `The cracks spread and the padlock shatters into particles.`
- **Edit text:** WEAK KEY GENERATION? (unconfirmed)

**S67** — *"…the coins taken from LuBian belonged to Chen Zhi."*
- **ChatGPT:** `THE TYCOON in his penthouse at night, looking at a tablet whose red glow lights him; the city behind.`
- **Magnific:** `Slow push-in. The tycoon puts the tablet down hard on the desk.`

**S68** — *"…the very same bitcoin the U.S. government now says it holds."*
- **ChatGPT:** `Split composition: on the left, the dark abandoned mining warehouse; on the right, a bright government vault. A stream of glowing particles flows from left to right across the frame.`
- **Magnific:** `The particles flow left to right; the camera tracks with them.`

**S69** — *"If someone stole Chen Zhi's bitcoin in 2020, who was it?"*
- **ChatGPT:** `An anonymous hooded mannequin sits in a pitch-dark room facing three blank glowing monitors, seen from behind.`
- **Magnific:** `Slow push-in. The monitors switch off one by one.`

**S70** — *"…the National Computer Virus Emergency Response Center…"*
- **ChatGPT:** `Generic government cybersecurity operations centre: a huge video wall of blank glowing panels, rows of analyst mannequins, blue light. No flags or text.`
- **Magnific:** `Slow crane down over the rows. The screens pulse.`
- **Edit text:** CVERC report, Nov 2025

**S71** — *"…ordinary hackers cash out fast…"*
- **ChatGPT:** `Cheap motel room at night. A hooded mannequin types quickly on a laptop; bags of cash lie open on the bed.`
- **Magnific:** `Fast push-in. The hacker types quickly and glances over a shoulder.`
- **Edit text:** the quote

**S72** — *"The U.S. rejects the accusation…"*
- **ChatGPT:** `Generic government press briefing room with no seals. A spokesperson mannequin at a podium; journalists seated in rows.`
- **Magnific:** `Slow push-in. The spokesperson shakes their head and raises a palm.`
- **Edit text:** U.S.: rejects claim

**S73** — *"Was it a hack? A seizure? A deal with someone on the inside?"*
- **ChatGPT:** `A dark corridor ending in three doors, each lit by a different colour (cyan, white, red). One mannequin stands in front of them, seen from behind.`
- **Magnific:** `Slow push toward the doors. The figure looks left, then right.`
- **Edit text:** HACK? · SEIZURE? · INSIDER?

**S74** — *"…Chen Zhi has bigger things to worry about."*
- **ChatGPT:** `THE TYCOON at his penthouse window at night, seen from behind; the city glittering below.`
- **Magnific:** `Slow push-in. The city lights go dark district by district.`

---

## CHAPTER 6 — THE FALL

**S75** — *"…the U.S. Treasury designates the Prince Group a transnational criminal organization…"*
- **ChatGPT:** `A classical government building in the morning, columns, wide steps, no flags or text. Mannequin officials walk down the steps carrying folders.`
- **Magnific:** `Slow crane up over the building.`
- **Edit text:** 146 SANCTIONED · chapter card

**S76** — *"…his Cambodian citizenship is revoked by royal decree."*
- **ChatGPT:** `Close-up of a passport-style booklet with a blank cover (no emblem) on a wooden table; a mannequin hand holds a rubber stamp over an official document beside it.`
- **Magnific:** `The stamp comes down; red ink spreads. Slow push-in.`
- **Edit text:** DEC 2025 — CITIZENSHIP REVOKED

**S77** — *"…arrested Chen Zhi and two other Chinese nationals, and sent them to China…"*
- **ChatGPT:** `Night airport tarmac in the rain. A private jet with its stairs down and door lit. Two police mannequins escort THE TYCOON, head lowered and hands in front, toward the stairs.`
- **Magnific:** `Tracking shot alongside them as they walk to the stairs and climb. Rain falls.`
- **Edit text:** JAN 2026

**S78** — *"Not to the United States… To China."*
- **ChatGPT:** `Inside the jet cabin at night. THE TYCOON sits by a window; a police mannequin sits opposite. Dim cabin lights.`
- **Magnific:** `Slow push-in. The plane banks; light from the window sweeps across the tycoon.`

**S79** — *"In July 2026, Chinese authorities formally arrest him…"*
- **ChatGPT:** `Austere detention interview room: bare walls, a metal table. THE TYCOON, in plain clothes, sits alone under a single ceiling light.`
- **Magnific:** `Very slow push-in. The light flickers once.`
- **Edit text:** JULY 2026 — FORMALLY ARRESTED IN CHINA

**S80** — *"…that charge can carry the death penalty…"*
- **ChatGPT:** `Empty courtroom at night with no national symbols. A single spotlight on the empty defendant's box; dust in the air.`
- **Magnific:** `Slow push toward the empty box. The spotlight slowly dims.`
- **Edit text:** INTENTIONAL INJURY · "11" (Ming family)

**S81** — *"Meanwhile, the money is being chased around the world…"*
- **ChatGPT:** `A modern bank branch at night, closed. A metal shutter is coming down over the entrance; a GUARD chains the glass doors.`
- **Magnific:** `Static camera. The shutter slides down; the guard locks the chain.`
- **Edit text:** HK$9B · +35 SANCTIONED · ~$1B · PRINCE BANK LIQUIDATED

**S82** — *"…Chen Zhi hasn't been convicted of anything…"*
- **ChatGPT:** `The detention room seen from the open doorway: THE TYCOON's back, seated and motionless.`
- **Magnific:** `Static camera. The door slowly swings closed in front of the camera.`
- **Edit text:** Not convicted in any country (as of publication)

**S83** — *"…thousands of people have been released from, or escaped…"*
- **ChatGPT:** `Dawn. A compound gate stands wide open. A group of WORKER mannequins carrying bags walks out onto a dusty road, some looking back. Warm low sun.`
- **Magnific:** `Slow pull-back as the group walks away from the gate.`
- **Edit text:** JAN 2026 — 17+ COMPOUNDS

**S84** — *"…many compounds have simply sidestepped the crackdown…"*
- **ChatGPT:** `A different compound at night, every window still lit, fog. A minivan's headlights approach the gate.`
- **Magnific:** `Static wide shot. The headlights sweep, the gate opens, the van drives in.`
- **Edit text:** 73 SURVIVORS — 0 RECOGNISED

**S85** — *"…someone is typing a friendly message to a stranger."*
- **ChatGPT:** `The scam office floor at night, rows of workers typing. In the close foreground, one WORKER's hands type on a phone.`
- **Magnific:** `Slow push toward the phone in the foreground. The thumbs type; the background figures keep working.`
- **Edit text:** chat bubble "Hi, is this Sarah?"

**S86** — *"If you think you're being targeted by a scam like this…"*
- **ChatGPT:** `The cosy living room from earlier, now in the morning: a phone lies face-down on the coffee table, sunlight through the curtains.`
- **Magnific:** `Static camera. The phone buzzes once; sunlight flickers through the curtains.`
- **Edit text:** ic3.gov · resources in description

**END** — reuse the TITLE gate shot or the S83 dawn shot, with the end card.
