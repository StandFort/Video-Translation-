# Episode 01 — Full production sheet: narration + ChatGPT + Magnific

For each script beat: the **narration** line to record, split into **clips of 5 seconds or less**, each with a pair of prompts:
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
  - **Every clip 5 s or shorter.** Generate 5 s clips and trim each one to its narration chunk
  - **Native audio off**, or mute it in the edit. You're using your own music and sound effects.
- **If a shot fails,** simplify the motion prompt and re-roll on Kling 3.0. Don't switch models; a different model changes the look.
- **Start + end frame:** if Kling 3.0 offers an end-frame upload, use it for the before → after beats: S17 (lamp on → off), S44 (half-built → finished tower), S74 (city lit → dark), S83 (gate closed → open). Make the end image in ChatGPT as "the same scene, with only this one change".

### D. General tips
- **One camera move + one simple action per clip.** The more you ask for, the more the figures warp.
- **Max 5 s per clip.** Beats with more narration are already split into clips (S01a, S01b, …), each covering about 13 spoken words. Cut on the sentence breaks shown. A clip marked **Reuse image** uses an image you've already made, with a new camera move, so no new ChatGPT image is needed.
- If faces start appearing on the mannequins, add: *"figures remain faceless mannequins"*.
- **Don't ask Magnific for text.** Every "Edit text" line below gets added in your video editor.
- Violence is only ever implied: chases, doors, shadows, sound. Never ask for physical contact.

---

## COLD OPEN

**S01** — 4 clips
- **Narration:** It's the last week of December 2020. LuBian is one of the biggest bitcoin mining pools in the world. Earlier that year, it controlled almost six percent of the entire bitcoin network's computing power.
- **Clip S01a** (~3 s): *"It's the last week of December 2020."*
  - **ChatGPT:** `Vast dark warehouse filled with endless rows of bitcoin mining machines on metal racks, tiny green and blue status LEDs, hanging cable bundles, big industrial fans on the wall. Two WORKER mannequins walk down the central aisle away from camera. Cold blue haze, light shafts from high windows.`
  - **Magnific:** `Slow dolly forward down the central aisle. Status LEDs blink, fans spin, the two workers keep walking away. Haze drifts through the light shafts.`
- **Clip S01b** (~5 s): *"LuBian is one of the biggest bitcoin mining pools in the world."*
  - **ChatGPT:** `Wide exterior at night of a huge industrial bitcoin-mining facility: long metal sheds glowing from inside, power lines, an electrical substation, cold mist.`
  - **Magnific:** `Slow drone push toward the sheds; steam drifts from the roof vents.`
- **Clip S01c** (~2 s): *"Earlier that year,"*
  - **ChatGPT:** `Close-up of a single bitcoin mining rig's front panel: rows of green status LEDs, a spinning ventilation fan, bundled cables. Cold blue light, haze.`
  - **Magnific:** `Slow slide along the rig. LEDs blink in waves; the fan spins.`
- **Clip S01d** (~5 s): *"it controlled almost six percent of the entire bitcoin network's computing power."*
  - **ChatGPT:** `A globe made of thin glowing lines floating in darkness, with one small slice of the ring around it lit brightly.`
  - **Magnific:** `Slow orbit around the globe; the lit slice pulses.`
- **Edit text:** DECEMBER 2020 · LUBIAN MINING POOL

**S02** — 2 clips
- **Narration:** Then, in a matter of hours, almost all of its bitcoin is gone. Around 127,000 coins. At the time, roughly three and a half billion dollars.
- **Clip S02a** (~5 s): *"Then, in a matter of hours, almost all of its bitcoin is gone."*
  - **ChatGPT:** `Control room inside the mining warehouse at night: a wall of monitors all glowing red with blank warning panels. One ANALYST mannequin stands frozen in front of them, red light across the body. Dark room, haze.`
  - **Magnific:** `Slow push-in toward the analyst. Screens pulse red. The analyst slowly raises one hand to the head.`
- **Clip S02b** (~5 s): *"Around 127,000 coins. At the time, roughly three and a half billion dollars."*
  - **ChatGPT:** `Close-up of one monitor in the dark control room showing a blank glowing bar draining from full to empty. Red glow across the desk, a cold coffee cup.`
  - **Magnific:** `Slow push-in. The glowing bar drains to empty; red light pulses.`
- **Edit text:** ≈127,000 BTC · ≈$3.5 BILLION

**S03** — 3 clips
- **Narration:** LuBian never announces the theft. Instead, it does something strange. More than fifteen hundred times, it sends tiny payments to the thief's addresses. Each one carries a message, asking for the money back.
- **Clip S03a** (~4 s): *"LuBian never announces the theft. Instead, it does something strange."*
  - **ChatGPT:** `Dim office at night. A mannequin sits alone at a desk typing on a laptop whose screen glows cyan. Papers everywhere, a window with distant city lights. Small glowing particles drift up from the laptop into the dark like fireflies.`
  - **Magnific:** `Static camera with a slight drift right. The figure types, pauses, presses a key. Glowing particles rise from the screen and fade into the darkness.`
- **Clip S03b** (~5 s): *"More than fifteen hundred times, it sends tiny payments to the thief's addresses."*
  - **ChatGPT:** Reuse image from S03a (no new image)
  - **Magnific:** `Slow push-in toward the laptop screen. Glowing particles rise in steady bursts, one after another.`
- **Clip S03c** (~4 s): *"Each one carries a message, asking for the money back."*
  - **ChatGPT:** `Close-up of a laptop screen glowing cyan with a blank message box and a blinking cursor; the typing hands at the bottom edge of the frame.`
  - **Magnific:** `The fingers type; the cursor blinks; the glow brightens as a message sends.`
- **Edit text:** 1,516 MESSAGES

**S04** — 2 clips
- **Narration:** Nobody answers. And the stolen coins don't move. Not for months. Not for years. (beat)
- **Clip S04a** (~3 s): *"Nobody answers. And the stolen coins don't move."*
  - **ChatGPT:** `An abandoned room: a closed laptop on a dusty desk, cobwebs, morning light through half-closed blinds, dust floating in the light beams.`
  - **Magnific:** `Very slow push-in. Time-lapse feel: the shadows of the blinds sweep across the desk as days pass. Dust drifts.`
- **Clip S04b** (~2 s): *"Not for months. Not for years."*
  - **ChatGPT:** `A wall calendar in the abandoned room: curling pages, dust, light through the blinds. No readable text.`
  - **Magnific:** `Time-lapse: calendar pages flip and fall; the light sweeps across the wall.`
- **Edit text:** 2021 · 2022 · 2023 · 2024

**S05** — 2 clips
- **Narration:** Almost five years later, they finally turn up, in the last place anyone would expect: the custody of the United States government.
- **Clip S05a** (~3 s): *"Almost five years later, they finally turn up,"*
  - **ChatGPT:** `Close-up of a small blank hardware crypto wallet lying in an open evidence box lined with dark foam; a gloved mannequin hand reaches in. Single beam of light.`
  - **Magnific:** `Slow push-in. The gloved hand lifts the device into the beam of light.`
- **Clip S05b** (~5 s): *"in the last place anyone would expect: the custody of the United States government."*
  - **ChatGPT:** `Massive neoclassical government building at dawn, wide stone steps, tall columns, wet pavement, morning mist. Two mannequins in dark suits walk up the steps carrying a black briefcase. No flags or text.`
  - **Magnific:** `Slow crane up and push-in. The two figures climb the steps. Mist drifts across the pavement.`

**S06** — 3 clips
- **Narration:** By then, they're worth around fifteen billion dollars. And U.S. prosecutors say the coins belong to a 38-year-old tycoon who has been treated like royalty in Cambodia.
- **Clip S06a** (~3 s): *"By then, they're worth around fifteen billion dollars."*
  - **ChatGPT:** `A vast vault filled with neat stacks of gold bars and banknote bricks under cold spotlights, dust in the air.`
  - **Magnific:** `Slow dolly forward past the stacks. Spotlights glint off the gold.`
- **Clip S06b** (~4 s): *"And U.S. prosecutors say the coins belong to a 38-year-old tycoon"*
  - **ChatGPT:** `Night. Penthouse office at the top of a skyscraper, floor-to-ceiling windows over a glittering tropical city. THE TYCOON stands at the window seen from behind, hands in pockets. Warm interior lamps, reflections in the glass.`
  - **Magnific:** `Slow dolly-in toward the tycoon's back. City lights twinkle. He turns his head slightly to one side.`
- **Clip S06c** (~3 s): *"who has been treated like royalty in Cambodia."*
  - **ChatGPT:** `Night. THE TYCOON steps out of a black luxury car onto a red carpet, bodyguards beside him, photographers' flashes.`
  - **Magnific:** `Slow push-in. The tycoon buttons his jacket as camera flashes pop.`
- **Edit text:** ≈ $15,000,000,000

**S07** — 3 clips
- **Narration:** They accuse him of building his fortune on an empire of walled compounds, filled with people forced to scam strangers around the world. He denies it all.
- **Clip S07a** (~5 s): *"They accuse him of building his fortune on an empire of walled compounds,"*
  - **ChatGPT:** `Aerial night view of a walled compound of concrete high-rise blocks in a tropical landscape: high perimeter walls with razor wire, guard towers with searchlights, hundreds of lit windows, palm trees, haze.`
  - **Magnific:** `Slow drone fly-over moving forward. Searchlight beams sweep across the walls. Windows flicker.`
- **Clip S07b** (~4 s): *"filled with people forced to scam strangers around the world."*
  - **ChatGPT:** `Night, seen from outside through a barred window of a compound building: a long room of WORKER mannequins at glowing screens, a GUARD standing at the door.`
  - **Magnific:** `Slow push toward the barred window. Screens flicker; the guard turns his head.`
- **Clip S07c** (~2 s): *"He denies it all."*
  - **ChatGPT:** `Close-up of THE TYCOON's hand resting calmly on a polished desk beside a gold pen, warm lamp light.`
  - **Magnific:** `Static. The fingers tap the desk once, slowly.`

**S08**
- **Narration:** But the bitcoin will turn out to be the least of his problems. (beat)
- **ChatGPT:** `Same penthouse as before. THE TYCOON now faces the camera, backlit by the city. A phone on the glass desk in front of him glows red.`
- **Magnific:** `Slow push-in on the tycoon. The phone lights up red and vibrates; he looks down at it.`

**SPONSOR** — (your sponsor read; no prompts)

**S09** — 6 clips
- **Narration:** This video covers allegations of human trafficking, forced labour and violence. Chen Zhi and the Prince Group deny all wrongdoing, and he hasn't been convicted of any crime. Our research is based on court filings, government statements, reports by Amnesty International and the UN, and investigative journalism. We weren't able to independently verify every detail. Sources are in the description.
- **Clip S09a** (~4 s): *"This video covers allegations of human trafficking, forced labour and violence."*
  - **ChatGPT:** `Dark archive room: tall shelves of case files and binders, one desk with a lamp lighting a neat stack of documents. Dust in the lamp beam.`
  - **Magnific:** `Slow lateral track along the shelves toward the desk. Dust floats in the lamp light.`
- **Clip S09b** (~3 s): *"Chen Zhi and the Prince Group deny all wrongdoing,"*
  - **ChatGPT:** `Close-up of a stack of court documents on the archive desk: blank pages, a paperclip, lamp light, dust.`
  - **Magnific:** `Slow push-in. A page edge lifts in a draft; dust drifts.`
- **Clip S09c** (~3 s): *"and he hasn't been convicted of any crime."*
  - **ChatGPT:** `An empty defendant's chair in a dim courtroom, a single shaft of light, no symbols.`
  - **Magnific:** `Very slow push-in on the empty chair.`
- **Clip S09d** (~3 s): *"Our research is based on court filings,"*
  - **ChatGPT:** `The archive room from above: a long table with open binders, printed reports and a laptop, one desk lamp.`
  - **Magnific:** `Slow crane down over the table.`
- **Clip S09e** (~5 s): *"government statements, reports by Amnesty International and the UN, and investigative journalism."*
  - **ChatGPT:** `A fan of printed reports and newspapers spread across the archive table, blank covers, lamp light.`
  - **Magnific:** `Slow lateral slide across the documents.`
- **Clip S09f** (~5 s): *"We weren't able to independently verify every detail. Sources are in the description."*
  - **ChatGPT:** `A desk lamp in the dark archive switching on over an open notebook and a pen, warm light pooling.`
  - **Magnific:** `The lamp flickers on. Slow push-in.`
- **Edit text:** warning and sources text

**TITLE**
- **ChatGPT:** `Ground-level view of a compound's steel gate at night in heavy rain. A single red lamp above the gate, razor wire on top, puddles reflecting red.`
- **Magnific:** `Static camera. Rain falls, the red lamp flickers, the gate shudders slightly.`
- **Edit text:** episode title

## CHAPTER 1 — WRONG NUMBER

**S10**
- **Narration:** Elkhart, Kansas. A small town in the far southwest corner of the state.
- **ChatGPT:** `Small rural town main street on the American plains at golden hour: low brick buildings, power lines, pickup trucks, a tall grain elevator in the distance, a flat endless horizon. A few mannequin townspeople on the sidewalk.`
- **Magnific:** `Slow pan right along the main street. A pickup truck drives past, townspeople walk.`
- **Edit text:** ELKHART, KANSAS

**S11** — 3 clips
- **Narration:** Shan Hanes is the CEO of the local bank, Heartland Tri-State. He's married to a schoolteacher, and they have three daughters. He's exactly the kind of person a small town trusts with its money.
- **Clip S11a** (~4 s): *"Shan Hanes is the CEO of the local bank, Heartland Tri-State."*
  - **ChatGPT:** `Interior of a small-town bank: wood panelling, teller counter, warm afternoon light. THE BANKER shakes hands with an elderly mannequin customer wearing a cap.`
  - **Magnific:** `Slow push-in. They shake hands; the banker pats the customer's shoulder.`
- **Clip S11b** (~4 s): *"He's married to a schoolteacher, and they have three daughters."*
  - **ChatGPT:** `Close-up of a simple wooden photo frame on the banker's desk: a faceless mannequin couple with three young daughters posing in a park.`
  - **Magnific:** `Very slow push-in on the frame. Warm lamp light flickers softly.`
- **Clip S11c** (~5 s): *"He's exactly the kind of person a small town trusts with its money."*
  - **ChatGPT:** `The small-town bank's exterior on a sunny day. An elderly mannequin couple walks in through the front door; pickup trucks parked outside.`
  - **Magnific:** `Slow pan. The couple walk in; the door swings shut behind them.`
- **Edit text:** SHAN HANES — CEO, HEARTLAND TRI-STATE BANK

**S12** — 3 clips
- **Narration:** In late 2022, according to federal prosecutors, Hanes is targeted by a scam. And not just any scam. Investigators have a name for this one. In Chinese, *sha zhu pan.* In English: pig butchering.
- **Clip S12a** (~5 s): *"In late 2022, according to federal prosecutors, Hanes is targeted by a scam."*
  - **ChatGPT:** `THE BANKER alone in his small office in the evening, desk lamp on, looking down at a phone whose glow lights him. A family photo frame on the desk (blank figures).`
  - **Magnific:** `Slow push-in. The phone screen brightens; he tilts his head, then starts typing a reply.`
- **Clip S12b** (~5 s): *"And not just any scam. Investigators have a name for this one."*
  - **ChatGPT:** `Dim investigations office: an investigator mannequin at a whiteboard draws a large blank circle; case photos are pinned around it.`
  - **Magnific:** `The investigator finishes the circle and taps it twice with the marker.`
- **Clip S12c** (~3 s): *"In Chinese, *sha zhu pan.* In English: pig butchering."*
  - **ChatGPT:** `Close-up of the banker's phone lying on his desk, the screen glowing with a blank chat layout and a new-message light.`
  - **Magnific:** `Static. The phone lights up with a new message and buzzes.`
- **Edit text:** 杀猪盘 sha zhu pan → PIG BUTCHERING

**S13** — 2 clips
- **Narration:** The name describes the method. First, you fatten the pig. Then, you slaughter it.
- **Clip S13a** (~2 s): *"The name describes the method."*
  - **ChatGPT:** `An empty farm pen inside a dark barn at night, a feeding trough, straw, a single bare bulb hanging from a wire, long shadows.`
  - **Magnific:** `The bulb swings slowly and the shadows sway. Slow push-in.`
- **Clip S13b** (~3 s): *"First, you fatten the pig. Then, you slaughter it."*
  - **ChatGPT:** `A heavy meat hook hanging from a beam above the empty barn pen, lit by a single bulb.`
  - **Magnific:** `The hook sways slowly; its shadow stretches and shrinks.`
- **Edit text:** FATTEN. / SLAUGHTER.

**S14** — 4 clips
- **Narration:** It usually starts with a message from a stranger. A wrong number, a friendly hello on social media. The stranger becomes a friend. Good morning messages. Photos of meals and sunsets. Someone who asks how your day went, and remembers the answer.
- **Clip S14a** (~3 s): *"It usually starts with a message from a stranger."*
  - **ChatGPT:** `Cosy living room at night. A middle-aged mannequin sits on a sofa under a warm lamp, holding a phone, a cup of tea on the side table.`
  - **Magnific:** `The phone lights up and buzzes. The figure picks it up and reads. Slow push-in.`
- **Clip S14b** (~3 s): *"A wrong number, a friendly hello on social media."*
  - **ChatGPT:** `Over-the-shoulder close-up of the sofa mannequin's phone: a blank chat thread with small photo thumbnails of sunsets and meals.`
  - **Magnific:** `The thumb scrolls through the photos. Slow push-in.`
- **Clip S14c** (~5 s): *"The stranger becomes a friend. Good morning messages. Photos of meals and sunsets."*
  - **ChatGPT:** `Close-up of the phone in the sofa mannequin's hand: a blank chat with a sunrise photo and a small heart reaction. No text.`
  - **Magnific:** `A new photo message slides in; the thumb taps a heart.`
- **Clip S14d** (~4 s): *"Someone who asks how your day went, and remembers the answer."*
  - **ChatGPT:** `Same living room in the morning. The mannequin holds the phone and tilts its head back as if laughing; a coffee mug, warm sunlight.`
  - **Magnific:** `The figure tilts its head back, then starts typing a reply.`
- **Edit text:** chat bubbles · "Illustration"

**S15** — 3 clips
- **Narration:** Then, almost casually, money comes up. The new friend has been doing very well trading crypto. There's an app. They could show you how.
- **Clip S15a** (~2 s): *"Then, almost casually, money comes up."*
  - **ChatGPT:** `Over-the-shoulder close-up of a mannequin holding a smartphone. The screen shows a blank app layout with a rising green line chart, no text.`
  - **Magnific:** `Slow push toward the phone. The green line on screen grows upward as the thumb scrolls.`
- **Clip S15b** (~4 s): *"The new friend has been doing very well trading crypto."*
  - **ChatGPT:** `Close-up of the phone screen showing the new friend's lifestyle photo: a yacht deck at sunset with champagne glasses.`
  - **Magnific:** `The thumb swipes to the next luxury photo. Slow push-in.`
- **Clip S15c** (~3 s): *"There's an app. They could show you how."*
  - **ChatGPT:** `Close-up of a phone screen showing a sleek blank trading-app layout with a big green upward chart and a glowing button shape. No text.`
  - **Magnific:** `The chart line pulses upward; a finger taps the button. Slow push-in.`

**S16** — 4 clips
- **Narration:** The app looks real. You put money in and the balance goes up. You can even take a little out, just to check. That first withdrawal is the hook: real money, paid out on purpose, so you'll trust everything that comes next.
- **Clip S16a** (~5 s): *"The app looks real. You put money in and the balance goes up."*
  - **ChatGPT:** `Same living room. The figure now leans over a laptop on the coffee table, the screen glowing green, eager posture.`
  - **Magnific:** `The figure leans in and clicks; the screen brightens green. Slight dolly-in.`
- **Clip S16b** (~4 s): *"You can even take a little out, just to check."*
  - **ChatGPT:** `Close-up of the laptop screen glowing with a blank green success panel; in the foreground the figure's hand closes into a small fist.`
  - **Magnific:** `The screen flashes green; the hand clenches in a small celebration.`
- **Clip S16c** (~3 s): *"That first withdrawal is the hook: real money,"*
  - **ChatGPT:** `A baited fishing hook hanging on a line in dark water, lit by a single beam from above.`
  - **Magnific:** `The hook sways slowly in the water; particles drift past.`
- **Clip S16d** (~4 s): *"paid out on purpose, so you'll trust everything that comes next."*
  - **ChatGPT:** `The living room: the mannequin sits back comfortably on the sofa, the laptop's green glow on it, a mug of tea in hand.`
  - **Magnific:** `Slow push-in. The figure takes a relaxed sip and nods.`
- **Edit text:** THE HOOK

**S17** — 4 clips
- **Narration:** So you put in more. And when you try to take it all out, suddenly there's a tax to pay first. Then a fee. Then the app stops loading. The money was never invested. Every dollar went straight to the people on the other end. (beat)
- **Clip S17a** (~5 s): *"So you put in more. And when you try to take it all out,"*
  - **ChatGPT:** `Living room at night, lamp dimmer. The mannequin sits at the laptop holding a bank card, papers spread across the coffee table.`
  - **Magnific:** `The figure types the card details. Slow push-in.`
- **Clip S17b** (~4 s): *"suddenly there's a tax to pay first. Then a fee."*
  - **ChatGPT:** `Close-up of the laptop screen showing a large blank red warning panel; the figure's hand frozen above the trackpad.`
  - **Magnific:** `The red panel pulses; the hand slowly pulls back.`
- **Clip S17c** (~4 s): *"Then the app stops loading. The money was never invested."*
  - **ChatGPT:** `Close-up of the laptop screen: a glowing loading-spinner ring on a dark blank page.`
  - **Magnific:** `The spinner keeps turning; the screen slowly dims.`
- **Clip S17d** (~4 s): *"Every dollar went straight to the people on the other end."*
  - **ChatGPT:** `Same living room late at night, the lamp off. Only the laptop screen glows red. The figure is slumped with head in hands.`
  - **Magnific:** `Slow pull-back. The screen flickers red; the figure lowers its head further into its hands.`

**S18** — 3 clips
- **Narration:** Hanes doesn't just lose his own money. Between May and July 2023, prosecutors say, he makes ten wire transfers out of the bank, to crypto wallets controlled by the scammers.
- **Clip S18a** (~5 s): *"Hanes doesn't just lose his own money. Between May and July 2023,"*
  - **ChatGPT:** `The small-town bank at night, empty except THE BANKER at a computer. Single desk lamp, blinds half closed, papers stacked, a wall clock.`
  - **Magnific:** `Slow dolly-in from the doorway. He types and clicks; the screen glow pulses with each click.`
- **Clip S18b** (~4 s): *"prosecutors say, he makes ten wire transfers out of the bank,"*
  - **ChatGPT:** `Close-up of the banker's finger pressing the Enter key on an old office keyboard, monitor glow on the hand, a stack of blank wire forms beside it.`
  - **Magnific:** `The finger presses Enter; the screen glow pulses.`
- **Clip S18c** (~3 s): *"to crypto wallets controlled by the scammers."*
  - **ChatGPT:** `Ten thin streaks of light shoot from a small-town bank building across the night sky toward a dark horizon.`
  - **Magnific:** `The light streaks launch one after another into the distance.`
- **Edit text:** MAY–JULY 2023 · 10 WIRE TRANSFERS

**S19**
- **Narration:** In total: forty-seven point one million dollars.
- **ChatGPT:** `Inside a small bank vault, the heavy door wide open, metal shelves completely empty, a single overhead light, dust in the air.`
- **Magnific:** `Slow push into the empty vault. The light flickers once.`
- **Edit text:** $47,100,000

**S20** — 2 clips
- **Narration:** And that's not all. Prosecutors say he lies to the bank's board, its investors and its employees about where the money went.
- **Clip S20a** (~5 s): *"And that's not all. Prosecutors say he lies to the bank's board,"*
  - **ChatGPT:** `The banker alone in a dim hallway outside the boardroom, adjusting his tie, a strip of light under the closed door.`
  - **Magnific:** `He straightens his tie and reaches for the door handle.`
- **Clip S20b** (~4 s): *"its investors and its employees about where the money went."*
  - **ChatGPT:** `Small boardroom: six mannequins seated around a table, THE BANKER standing at the head of the table with an open-palm gesture. Blinds, afternoon light.`
  - **Magnific:** `Slow orbit around the table. The banker gestures calmly; seated figures nod.`

**S21** — 2 clips
- **Narration:** On July 28th, 2023, regulators shut Heartland Tri-State down. The FDIC absorbs the forty-seven million dollar loss. Investors lose nine million more.
- **Clip S21a** (~3 s): *"On July 28th, 2023, regulators shut Heartland Tri-State down."*
  - **ChatGPT:** `The bank's exterior in the morning. Mannequins in plain dark windbreakers carry cardboard boxes out of the front door; a small crowd of townspeople watches from across the street.`
  - **Magnific:** `Static wide shot. The officials walk out carrying boxes; the townspeople turn to each other.`
- **Clip S21b** (~5 s): *"The FDIC absorbs the forty-seven million dollar loss. Investors lose nine million more."*
  - **ChatGPT:** `A small-town diner booth in the morning: a few mannequins reading blank newspapers, one with its head in its hands.`
  - **Magnific:** `Slow push-in. One figure lowers the newspaper and rubs its forehead.`
- **Edit text:** JULY 28, 2023 — BANK CLOSED

**S22** — 3 clips
- **Narration:** Hanes pleads guilty to embezzlement. In August 2024, a judge sentences him to more than twenty-four years in federal prison. That's twenty-nine months more than prosecutors asked for.
- **Clip S22a** (~3 s): *"Hanes pleads guilty to embezzlement. In August 2024,"*
  - **ChatGPT:** `Close-up of the banker's hands resting on a wooden courtroom table, fingers interlocked, soft overhead light.`
  - **Magnific:** `Static. The fingers slowly tighten.`
- **Clip S22b** (~5 s): *"a judge sentences him to more than twenty-four years in federal prison."*
  - **ChatGPT:** `Federal courtroom, wood panelling, soft overhead light. THE BANKER stands at the defendant's table beside a lawyer; the judge sits at the high bench in the background.`
  - **Magnific:** `Slow push-in on the banker. He lowers his head.`
- **Clip S22c** (~3 s): *"That's twenty-nine months more than prosecutors asked for."*
  - **ChatGPT:** `Low-angle shot of the judge mannequin at the high bench raising a gavel, dramatic overhead light.`
  - **Magnific:** `The judge brings the gavel down. Slight push-in.`
- **Edit text:** 293 MONTHS (24+ YEARS)

**S23** — 4 clips
- **Narration:** There's no evidence the people who scammed Shan Hanes had anything to do with the Prince Group. But his case shows what this kind of scam can do. And he's far from alone.
- **Clip S23a** (~3 s): *"There's no evidence the people who scammed Shan Hanes"*
  - **ChatGPT:** `The banker's empty office in the evening: chair pushed back, a phone lying face-down on the desk.`
  - **Magnific:** `Very slow push-in. The phone buzzes once on the desk.`
- **Clip S23b** (~3 s): *"had anything to do with the Prince Group."*
  - **ChatGPT:** `A pinboard with two separate groups of photos, a small-town bank on the left and a walled compound on the right, no string connecting them.`
  - **Magnific:** `Slow pan from one group to the other across the empty gap.`
- **Clip S23c** (~4 s): *"But his case shows what this kind of scam can do."*
  - **ChatGPT:** `Aerial dusk view of the tiny Kansas town fading into a vast dark plain, a few lights coming on.`
  - **Magnific:** `Slow drone pull-back and rise. Lights flicker on.`
- **Clip S23d** (~2 s): *"And he's far from alone."*
  - **ChatGPT:** `Aerial night view of a big city grid: thousands of windows, many glowing faint cyan with phone light.`
  - **Magnific:** `Slow drone rise revealing more and more glowing windows.`
- **Edit text:** No known link to Prince Group

**S24** — 3 clips
- **Narration:** In 2024, the FBI recorded 5.8 billion dollars in reported losses to cryptocurrency investment fraud in the U.S. Nearly a third of all crypto fraud losses came from people over sixty.
- **Clip S24a** (~4 s): *"In 2024, the FBI recorded 5.8 billion dollars in reported losses"*
  - **ChatGPT:** `A dark suburban street at night, seen from above. Many house windows each show a faint cyan phone glow and a mannequin inside.`
  - **Magnific:** `Slow crane up revealing more and more houses with glowing windows.`
- **Clip S24b** (~3 s): *"to cryptocurrency investment fraud in the U.S."*
  - **ChatGPT:** `Aerial night view of a continent made of city lights, scattered points pulsing cyan.`
  - **Magnific:** `Slow drone pull-back; the cyan points pulse.`
- **Clip S24c** (~5 s): *"Nearly a third of all crypto fraud losses came from people over sixty."*
  - **ChatGPT:** `An elderly mannequin couple at a kitchen table at night, a tablet glowing between them, bills and papers spread out.`
  - **Magnific:** `Slow push-in. One figure puts a hand on the other's shoulder.`
- **Edit text:** $5.8 BILLION · ~30% FROM PEOPLE OVER 60

**S25**
- **Narration:** So who's sending all those messages? (beat)
- **ChatGPT:** `A long dark office. In the foreground, the back of a WORKER holding a phone; only screens light the room.`
- **Magnific:** `Slow push toward the worker's back. The phone screen glows brighter.`

## CHAPTER 2 — GOLDEN FORTUNE

**S26** — 2 clips
- **Narration:** It usually starts with a job ad. Customer service, maybe marketing. Good salary. Free housing. Flights paid.
- **Clip S26a** (~3 s): *"It usually starts with a job ad."*
  - **ChatGPT:** `A small apartment in a busy Asian city at night. The RECRUIT sits on a bed looking at a laptop that shows a blank job-listing layout. Neon light through the window, a half-packed bag on the floor.`
  - **Magnific:** `Push-in. The recruit leans forward, nods, and reaches for the bag.`
- **Clip S26b** (~4 s): *"Customer service, maybe marketing. Good salary. Free housing. Flights paid."*
  - **ChatGPT:** `Close-up of the recruit's laptop: a glossy blank job-listing page with photos of a modern office and a rooftop pool. No text.`
  - **Magnific:** `The page scrolls slowly; the cursor hovers over a button.`
- **Edit text:** job ad · "Illustration"

**S27** — 3 clips
- **Narration:** People answer ads like these from across Asia and beyond. They fly in. Someone meets them at the airport. They're driven to a complex behind high walls. And then, survivors say, their passports are taken.
- **Clip S27a** (~5 s): *"People answer ads like these from across Asia and beyond. They fly in."*
  - **ChatGPT:** `A passenger jet landing at dusk at a tropical airport, palm trees, heat haze.`
  - **Magnific:** `The plane touches down; slow pan following it.`
- **Clip S27b** (~5 s): *"Someone meets them at the airport. They're driven to a complex behind high walls."*
  - **ChatGPT:** `Night, outside a tropical airport arrivals area. The RECRUIT with backpack and suitcase steps toward a dark minivan whose side door is held open by a mannequin in a black polo shirt.`
  - **Magnific:** `Static camera. The recruit climbs in, the door slides shut, the van pulls away.`
- **Clip S27c** (~3 s): *"And then, survivors say, their passports are taken."*
  - **ChatGPT:** `Close-up: a GUARD's hand drops a passport with a blank cover onto a stack of others in an open metal box on a desk.`
  - **Magnific:** `The passport lands on the stack; the hand closes the lid.`

**S28** — 4 clips
- **Narration:** They're given quotas: a number of people to contact, an amount of money to bring in. They're told they owe a debt for the cost of getting them there. And the debt only grows.
- **Clip S28a** (~2 s): *"They're given quotas:"*
  - **ChatGPT:** `Huge open-plan office: rows of desks with dual monitors, dozens of WORKER mannequins typing, fluorescent tube lighting, barred windows. A GUARD walks slowly between the rows. A blank whiteboard at the front.`
  - **Magnific:** `Slow dolly along the aisle following the guard. The workers keep typing; one fluorescent tube flickers.`
- **Clip S28b** (~5 s): *"a number of people to contact, an amount of money to bring in."*
  - **ChatGPT:** `Close-up of a worker's monitor in the dark: a blank target bar and rows of contact cards, no text.`
  - **Magnific:** `The contact cards scroll; the target bar fills slowly.`
- **Clip S28c** (~5 s): *"They're told they owe a debt for the cost of getting them there."*
  - **ChatGPT:** `Close-up at a scam-floor desk: a GUARD's hand drops a thick folder beside a WORKER's keyboard; the worker looks up. Monitor glow.`
  - **Magnific:** `The folder lands on the desk; the worker slowly looks up.`
- **Clip S28d** (~2 s): *"And the debt only grows."*
  - **ChatGPT:** `Close-up of a worn notebook page with a column of handwritten numbers, each crossed out and replaced by a bigger one. No readable text.`
  - **Magnific:** `A hand crosses out the last number and writes a bigger one.`
- **Edit text:** quota board

**S29** — 3 clips
- **Narration:** In 2023, the UN human rights office estimates that around one hundred thousand people in Cambodia may be held in situations where they're forced to run online scams.
- **Clip S29a** (~3 s): *"In 2023, the UN human rights office estimates"*
  - **ChatGPT:** `Aerial view at dusk of a sprawling district of fenced compounds and dormitory blocks stretching to the horizon, lights coming on.`
  - **Magnific:** `Slow drone pull-back revealing more and more compounds.`
- **Clip S29b** (~4 s): *"that around one hundred thousand people in Cambodia may be held"*
  - **ChatGPT:** `Aerial night view of hundreds of small lit dormitory windows across a compound, each with a tiny mannequin shape inside.`
  - **Magnific:** `Slow drone push across the windows.`
- **Clip S29c** (~3 s): *"in situations where they're forced to run online scams."*
  - **ChatGPT:** `A crowded dormitory corridor at night: dozens of WORKER mannequins standing in a line while a GUARD walks past counting them.`
  - **Magnific:** `Slow track along the line as the guard walks past each figure.`
- **Edit text:** ~100,000 · UN OHCHR, 2023

**S30** — 2 clips
- **Narration:** Much of it is centred on Sihanoukville, a coastal city that boomed with casinos, then emptied out, leaving behind half-finished towers and walled compounds.
- **Clip S30a** (~5 s): *"Much of it is centred on Sihanoukville, a coastal city that boomed with casinos,"*
  - **ChatGPT:** `Coastal city at dusk: half-finished concrete skyscrapers with exposed floors, idle cranes, a few casino buildings glowing red and gold, an empty highway in the foreground.`
  - **Magnific:** `Slow pan left across the skyline. Casino lights blink; clouds drift.`
- **Clip S30b** (~4 s): *"then emptied out, leaving behind half-finished towers and walled compounds."*
  - **ChatGPT:** `Street level in the half-empty city at dusk: an abandoned unfinished concrete tower with rebar sticking out, litter blowing across an empty road.`
  - **Magnific:** `Slow tilt up the empty tower; litter blows across the street.`
- **Edit text:** SIHANOUKVILLE, CAMBODIA

**S31** — 2 clips
- **Narration:** In early 2024, Radio Free Asia publishes an investigation into one of those compounds. It's called Golden Fortune.
- **Clip S31a** (~5 s): *"In early 2024, Radio Free Asia publishes an investigation into one of those compounds."*
  - **ChatGPT:** `Newsroom at night. A reporter mannequin at a desk covered in printed maps and blank satellite photos of a compound; a pinboard with red string; desk lamp.`
  - **Magnific:** `Slow push-in. The reporter pins a photo to the board and runs a finger along the red string.`
- **Clip S31b** (~2 s): *"It's called Golden Fortune."*
  - **ChatGPT:** `Night: the entrance of a large walled compound with a grand ornamental gate lit gold, guards outside. No signs.`
  - **Magnific:** `Slow push toward the gate; the gold lights flicker.`
- **Edit text:** GOLDEN FORTUNE · Radio Free Asia, 2024

**S32** — 2 clips
- **Narration:** Fourteen people who live nearby talk to its reporters, including current and former employees. Their accounts line up.
- **Clip S32a** (~3 s): *"Fourteen people who live nearby talk to its reporters,"*
  - **ChatGPT:** `Dusty red-earth roadside next to a long, high compound wall with razor wire. Three local mannequins stand beside parked motorbikes, one pointing at the wall. Palm trees, late afternoon light.`
  - **Magnific:** `Slow track right. One figure points; the others turn to look.`
- **Clip S32b** (~3 s): *"including current and former employees. Their accounts line up."*
  - **ChatGPT:** `Dusk at the roadside: a reporter's hand holds out a voice recorder toward a local resident mannequin, who points at the wall.`
  - **Magnific:** `The resident gestures toward the wall while the recorder light blinks.`
- **Edit text:** 14 RESIDENTS

**S33** — 3 clips
- **Narration:** They say they've seen security guards violently subdue workers who tried to escape, and drag them back inside. There's reportedly a fifty-dollar bounty for every escaped worker brought back.
- **Clip S33a** (~5 s): *"They say they've seen security guards violently subdue workers who tried to escape,"*
  - **ChatGPT:** `Night, along the base of the compound wall. One WORKER runs toward camera-left; two GUARDS with flashlights chase from behind, beams cutting through the dust.`
  - **Magnific:** `Handheld tracking shot. The worker runs; the guards chase with swinging flashlight beams. No physical contact.`
- **Clip S33b** (~2 s): *"and drag them back inside."*
  - **ChatGPT:** `Night: a heavy compound door slamming shut, a GUARD's back turned, a flashlight beam on the ground.`
  - **Magnific:** `The door swings shut; the flashlight beam swings away.`
- **Clip S33c** (~4 s): *"There's reportedly a fifty-dollar bounty for every escaped worker brought back."*
  - **ChatGPT:** `Night at the compound gate: close-up of one hand passing a few folded banknotes to a GUARD's gloved hand, flashlight glow.`
  - **Magnific:** `The banknotes are handed over. Slow push-in.`
- **Edit text:** $50 BOUNTY PER ESCAPEE (reported)

**S34** — 2 clips
- **Narration:** One current employee describes a building called B1. That's where, they say, disobedient workers are held, and punished. (beat)
- **Clip S34a** (~3 s): *"One current employee describes a building called B1."*
  - **ChatGPT:** `Inside a concrete building: a narrow corridor lined with metal doors. At the end, one door is slightly open with red light spilling out; a GUARD stands beside it. The letters "B1" are stencilled on the wall.`
  - **Magnific:** `Slow push down the corridor toward the door. The bulb flickers; the guard turns its head toward camera.`
- **Clip S34b** (~4 s): *"That's where, they say, disobedient workers are held, and punished."*
  - **ChatGPT:** `A bare concrete cell: a single chair, a small barred window high on the wall, red light glowing under the door. No people.`
  - **Magnific:** `Very slow push-in; the red light under the door flickers.`
- **Edit text:** B1 (if the image text comes out wrong)

**S35** — 2 clips
- **Narration:** So who runs Golden Fortune? RFA's reporting links it to one of Cambodia's most powerful companies: the Prince Group.
- **Clip S35a** (~2 s): *"So who runs Golden Fortune?"*
  - **ChatGPT:** `Close-up of the reporter's pinboard: photos of a compound connected by red string to one blank card in the centre.`
  - **Magnific:** `Slow push along the red string to the centre card.`
- **Clip S35b** (~5 s): *"RFA's reporting links it to one of Cambodia's most powerful companies: the Prince Group."*
  - **ChatGPT:** `Night. A modern glass skyscraper with a decorative golden spire, towering over a tropical city. No logo.`
  - **Magnific:** `Slow tilt up the tower as its floors light up one by one.`
- **Edit text:** PRINCE GROUP

**S36** — 3 clips
- **Narration:** A Prince Group spokesperson tells RFA the company built Golden Fortune, but only at the request of a client. The spokesperson won't say who. The group also denies owning or managing the compound.
- **Clip S36a** (~4 s): *"A Prince Group spokesperson tells RFA the company built Golden Fortune,"*
  - **ChatGPT:** `Corporate press room: a spokesperson mannequin in a suit at a podium with no logo, microphones, out-of-focus reporters in the foreground.`
  - **Magnific:** `Slow push-in. The spokesperson makes a dismissive hand gesture; camera flashes pop.`
- **Clip S36b** (~5 s): *"but only at the request of a client. The spokesperson won't say who."*
  - **ChatGPT:** `Close-up of the spokesperson at the podium raising one hand to stop questions, microphones in the foreground.`
  - **Magnific:** `The spokesperson raises a hand; the microphones lean in.`
- **Clip S36c** (~3 s): *"The group also denies owning or managing the compound."*
  - **ChatGPT:** `Close-up of the spokesperson's hand closing a leather folder on the podium, camera flashes reflected in the wood.`
  - **Magnific:** `The hand closes the folder; flashes pop.`
- **Edit text:** "Built at a client's request"

**S37** — 4 clips
- **Narration:** A year later, in June 2025, Amnesty International publishes its own investigation into Cambodia's scam compounds. It documents at least fifty-three of them and interviews fifty-eight survivors. Nine of them are children.
- **Clip S37a** (~2 s): *"A year later, in June 2025,"*
  - **ChatGPT:** `Modest office with soft window light. A researcher mannequin with a notebook interviews a survivor mannequin seated across a small table, survivor's back to camera, a recorder on the table.`
  - **Magnific:** `Slow orbit. The researcher writes notes; the survivor gestures slowly.`
- **Clip S37b** (~4 s): *"Amnesty International publishes its own investigation into Cambodia's scam compounds."*
  - **ChatGPT:** `A thick printed report with a blank cover landing on a desk, a researcher's hand on it. No logo.`
  - **Magnific:** `The report lands on the desk; the hand slides it forward.`
- **Clip S37c** (~4 s): *"It documents at least fifty-three of them and interviews fifty-eight survivors."*
  - **ChatGPT:** `A row of worn backpacks and shoes lined up against a bare wall in a shelter, some of them child-sized. Soft morning light.`
  - **Magnific:** `Very slow lateral track along the row.`
- **Clip S37d** (~2 s): *"Nine of them are children."*
  - **ChatGPT:** `A small, child-sized pair of worn sandals on a concrete floor in soft morning light.`
  - **Magnific:** `Very slow push-in.`
- **Edit text:** 53 COMPOUNDS · 58 SURVIVORS · 9 CHILDREN

**S38** — 2 clips
- **Narration:** Forty say they were tortured or ill-treated. In thirty-two cases, Amnesty concludes, what happened meets the international legal definition of slavery.
- **Clip S38a** (~4 s): *"Forty say they were tortured or ill-treated. In thirty-two cases,"*
  - **ChatGPT:** `Dark dormitory with rows of metal bunk beds. One small barred window lets in a beam of moonlight. A single WORKER sits on the edge of a lower bunk, head bowed.`
  - **Magnific:** `Very slow push-in. The moonlight beam drifts; the figure stays still, shoulders rising with breath.`
- **Clip S38b** (~4 s): *"Amnesty concludes, what happened meets the international legal definition of slavery."*
  - **ChatGPT:** `Close-up of a heavy chain and padlock on a dormitory door, a thin sliver of red light through the gap.`
  - **Magnific:** `The padlock sways slightly; the red light flickers.`
- **Edit text:** 40 · 32

**S39**
- **Narration:** The report's title says it plainly: *"I was someone else's property."*
- **ChatGPT:** `Close-up of a WORKER's hands resting on a desk next to a phone; a lanyard with a blank ID card lies beside them. Harsh fluorescent light.`
- **Magnific:** `Static. The fingers slowly curl into a fist.`
- **Edit text:** the quote

**S40** — 3 clips
- **Narration:** One survivor tells Amnesty there's no point asking the police for help. They *"work for the compound,"* and report requests for help straight back to the bosses.
- **Clip S40a** (~5 s): *"One survivor tells Amnesty there's no point asking the police for help."*
  - **ChatGPT:** `Night, inside a compound building: a WORKER peeks through a gap in a curtain at a police pickup with blue lights outside the gate.`
  - **Magnific:** `The figure slowly draws the curtain back a little; blue lights flash outside.`
- **Clip S40b** (~3 s): *"They *"work for the compound,"* and report requests"*
  - **ChatGPT:** `Night, at the compound gate. A police pickup truck with flashing blue lights is parked by the gate; a police mannequin chats casually with a GUARD.`
  - **Magnific:** `Slow push-in. The police officer and guard shake hands; blue light washes over the wall.`
- **Clip S40c** (~3 s): *"for help straight back to the bosses."*
  - **ChatGPT:** `The compound office: a GUARD picks up a ringing desk phone, a police radio on the desk beside him.`
  - **Magnific:** `The guard lifts the phone, listens, and turns his head toward the door.`
- **Edit text:** the quote

**S41** — 2 clips
- **Narration:** Golden Fortune is just one compound. U.S. prosecutors will later claim the Prince Group was behind at least ten. (beat)
- **Clip S41a** (~2 s): *"Golden Fortune is just one compound."*
  - **ChatGPT:** `Dawn, seen from a hill: one walled compound alone in a misty valley.`
  - **Magnific:** `Slow push-in through the mist.`
- **Clip S41b** (~5 s): *"U.S. prosecutors will later claim the Prince Group was behind at least ten."*
  - **ChatGPT:** `High aerial night view over a dark tropical landscape: ten scattered walled compounds glowing in the darkness, connected by thin roads.`
  - **Magnific:** `Slow drone rise and tilt down, revealing all the compounds.`
- **Edit text:** AT LEAST 10 (alleged)

## CHAPTER 3 — THE PRINCE

**S42**
- **Narration:** Chen Zhi is born in 1987, in Fujian province, in southeastern China.
- **ChatGPT:** `A coastal town in southeastern China in the late 1980s: misty green hills, tiled rooftops, fishing boats in a harbour, morning light.`
- **Magnific:** `Slow pan across the rooftops. Boats bob; mist drifts.`
- **Edit text:** 1987 — FUJIAN, CHINA

**S43** — 2 clips
- **Narration:** According to his company's own biography, he gets his start running an internet café and gaming centres in the city of Fuzhou.
- **Clip S43a** (~5 s): *"According to his company's own biography, he gets his start running an internet café"*
  - **ChatGPT:** `A glossy corporate brochure on a marble table, its cover showing a blank portrait shape of a young man in a suit. No text.`
  - **Magnific:** `Slow push-in; a page lifts and turns in a breeze.`
- **Clip S43b** (~3 s): *"and gaming centres in the city of Fuzhou."*
  - **ChatGPT:** `A crowded early-2000s internet café: rows of bulky CRT monitors glowing, young mannequins gaming with headphones, smoky haze. A young mannequin stands behind the counter watching the room.`
  - **Magnific:** `Slow dolly toward the counter. Monitors flicker; the gamers click.`
- **Edit text:** FUZHOU · "Illustration"

**S44** — 2 clips
- **Narration:** By the early 2010s, he's in Cambodia. And at just twenty-seven, he founds the Prince Group. ⚠
- **Clip S44a** (~3 s): *"By the early 2010s, he's in Cambodia."*
  - **ChatGPT:** `Sunrise over a construction site. THE TYCOON, younger, stands in a suit looking up at a half-built skyscraper with cranes; a South-East Asian city skyline behind.`
  - **Magnific:** `Time-lapse: the cranes swing and the building rises floor by floor while the camera slowly pushes in.`
- **Clip S44b** (~3 s): *"And at just twenty-seven, he founds the Prince Group."*
  - **ChatGPT:** `THE TYCOON, younger, cuts a ribbon at a grand building opening; officials clap, confetti in the air. No logos or text.`
  - **Magnific:** `The ribbon is cut; confetti falls; the crowd applauds.`
- **Edit text:** FOUNDED AT 27

**S45** — 2 clips
- **Narration:** On paper, it's everything a modern conglomerate should be. Real estate. Banking. An airline. Gleaming towers and polished promotional videos about building a new Cambodia.
- **Clip S45a** (~5 s): *"On paper, it's everything a modern conglomerate should be. Real estate. Banking."*
  - **ChatGPT:** `Luxury corporate lobby: marble floors, gold accents, a large blank screen on the wall, a model airliner in a glass case, mannequins in suits walking through.`
  - **Magnific:** `Smooth steadicam glide across the lobby. People walk past; the screen glows.`
- **Clip S45b** (~5 s): *"An airline. Gleaming towers and polished promotional videos about building a new Cambodia."*
  - **ChatGPT:** `In the corporate lobby, a giant screen plays a promo film of a skyline at sunrise with a plane flying over; mannequins in suits watch.`
  - **Magnific:** `The image on the screen glows and shifts; the viewers turn their heads.`

**S46** — 4 clips
- **Narration:** Chen becomes a Cambodian citizen. He's granted the title *Neak Oknha*, an honour reserved for the country's wealthiest benefactors. He moves in the highest political circles, and is reported to have served as an adviser to Cambodia's top leaders. ⚠
- **Clip S46a** (~5 s): *"Chen becomes a Cambodian citizen. He's granted the title *Neak Oknha*,"*
  - **ChatGPT:** `A neutral government room with no flags: THE TYCOON stands with right hand raised before an official mannequin, a document on the table.`
  - **Magnific:** `Slow push-in. The tycoon lowers his hand and signs the document.`
- **Clip S46b** (~3 s): *"an honour reserved for the country's wealthiest benefactors."*
  - **ChatGPT:** `Formal ceremony hall with chandeliers. THE TYCOON receives a medal from an older mannequin official; rows of seated guests; photographers at the side.`
  - **Magnific:** `Slow push-in. The medal is placed, camera flashes pop, guests applaud.`
- **Clip S46c** (~3 s): *"He moves in the highest political circles,"*
  - **ChatGPT:** `Rooftop reception at night: THE TYCOON in conversation with a circle of older mannequins in suits, glasses in hand, city lights behind.`
  - **Magnific:** `Slow orbit around the group; glasses clink.`
- **Clip S46d** (~5 s): *"and is reported to have served as an adviser to Cambodia's top leaders."*
  - **ChatGPT:** `A long, dark government corridor: THE TYCOON walks beside two older officials, aides following.`
  - **Magnific:** `Tracking shot walking alongside them.`
- **Edit text:** NEAK OKNHA

**S47** — 2 clips
- **Narration:** To the outside world, he's a self-made success story. A young man who arrived with nothing, and built an empire.
- **Clip S47a** (~3 s): *"To the outside world, he's a self-made success story."*
  - **ChatGPT:** `Magazine-cover-style portrait: THE TYCOON posing confidently in his penthouse, the city behind, dramatic lighting. No text.`
  - **Magnific:** `Slow orbit around the tycoon. He adjusts his cufflink.`
- **Clip S47b** (~4 s): *"A young man who arrived with nothing, and built an empire."*
  - **ChatGPT:** `A young mannequin with one small suitcase stands at the edge of a dusty construction site at sunrise, a skyline of cranes ahead.`
  - **Magnific:** `Slow push-in from behind; the figure starts walking forward.`

**S48**
- **Narration:** But in Washington and London, investigators are building a very different picture. (beat)
- **ChatGPT:** `Investigations office at night: analyst mannequins at desks with monitors, a large corkboard covered in blank photos, maps and red string.`
- **Magnific:** `Slow track along the desks. One analyst stands and pins a new photo to the board.`

## CHAPTER 4 — FOLLOW THE MONEY

**S49** — 2 clips
- **Narration:** October 14th, 2025. Brooklyn, New York. Federal prosecutors unseal an indictment against Chen Zhi, also known as "Vincent."
- **Clip S49a** (~2 s): *"October 14th, 2025. Brooklyn, New York."*
  - **ChatGPT:** `Exterior of a modern federal courthouse in New York on a grey, rainy day. News cameras on tripods and reporter mannequins holding umbrellas outside.`
  - **Magnific:** `Slow push toward the entrance. Rain falls; reporters shift under umbrellas.`
- **Clip S49b** (~5 s): *"Federal prosecutors unseal an indictment against Chen Zhi, also known as "Vincent.""*
  - **ChatGPT:** `Inside the courthouse: a prosecutor mannequin places a thick sealed document on a clerk's counter under fluorescent light.`
  - **Magnific:** `The document is set down and the clerk stamps it.`
- **Edit text:** OCT 14, 2025 — BROOKLYN

**S50** — 3 clips
- **Narration:** The charges: wire fraud conspiracy and money laundering conspiracy. If he's convicted, he faces up to forty years in prison. He isn't in custody. ⚠
- **Clip S50a** (~3 s): *"The charges: wire fraud conspiracy and money laundering conspiracy."*
  - **ChatGPT:** `Close-up of a thick legal document on a prosecutor's desk under lamp light, a fountain pen beside it, a mannequin hand holding a heavy stamp above it. No readable text.`
  - **Magnific:** `The hand brings the stamp down on the document. Slight push-in.`
- **Clip S50b** (~4 s): *"If he's convicted, he faces up to forty years in prison."*
  - **ChatGPT:** `THE TYCOON's empty penthouse office at night: the chair empty, a phone ringing on the desk, city lights behind.`
  - **Magnific:** `Static. The phone lights up and buzzes; no one answers.`
- **Clip S50c** (~2 s): *"He isn't in custody."*
  - **ChatGPT:** `Night: a tropical villa behind high gates, every light on, security guards at the gate.`
  - **Magnific:** `Slow push toward the gate; a guard paces.`
- **Edit text:** UNITED STATES v. CHEN ZHI · charges · Max 40 years · "Allegations"

**S51** — 3 clips
- **Narration:** Prosecutors allege that under Chen's direction, the Prince Group trafficked thousands of migrant workers into at least ten fortified compounds across Cambodia, and forced them to run scams.
- **Clip S51a** (~2 s): *"Prosecutors allege that under Chen's direction,"*
  - **ChatGPT:** `Dim conference room: a prosecutor mannequin in a suit points at a large wall map covered in red pins.`
  - **Magnific:** `The prosecutor taps one pin on the map. Slow push-in.`
- **Clip S51b** (~3 s): *"the Prince Group trafficked thousands of migrant workers"*
  - **ChatGPT:** `Night. Buses arrive at a floodlit compound gate; a line of WORKER mannequins with bags files in under the watch of GUARDS.`
  - **Magnific:** `Slow pan following the line of figures walking through the gate.`
- **Clip S51c** (~5 s): *"into at least ten fortified compounds across Cambodia, and forced them to run scams."*
  - **ChatGPT:** Reuse image from S28a (no new image)
  - **Magnific:** `Slow push down the rows of typing workers; one worker looks up toward the camera.`

**S52** — 2 clips
- **Narration:** Golden Fortune is named in the indictment. Prosecutors say its construction was overseen around 2019 by one of Chen's co-conspirators.
- **Clip S52a** (~3 s): *"Golden Fortune is named in the indictment."*
  - **ChatGPT:** `Close-up of a thick legal document on a desk with a red tab marking one page, lamp light. No readable text.`
  - **Magnific:** `A hand flips to the marked page. Slow push-in.`
- **Clip S52b** (~5 s): *"Prosecutors say its construction was overseen around 2019 by one of Chen's co-conspirators."*
  - **ChatGPT:** `Daytime construction site of a large walled compound: cranes, scaffolding, concrete walls going up, workers in hard hats. A foreman mannequin in a suit studies blueprints.`
  - **Magnific:** `Slow push-in. Cranes swing; the foreman points at the plan.`
- **Edit text:** GOLDEN FORTUNE — c. 2019

**S53** — 2 clips
- **Narration:** People living near the compounds, prosecutors say, saw escaped workers *"beaten until they are barely alive."*
- **Clip S53a** (~3 s): *"People living near the compounds, prosecutors say,"*
  - **ChatGPT:** `Night. A villager mannequin looks out from the dark window of a small wooden house; across the road, the compound wall is lit by a harsh floodlight.`
  - **Magnific:** `Slow push over the villager's shoulder toward the wall. The floodlight flickers; shadows move across the wall in the distance.`
- **Clip S53b** (~3 s): *"saw escaped workers *"beaten until they are barely alive."*"*
  - **ChatGPT:** `Night: the compound wall under a floodlight, long shadows of figures moving across it. No physical contact visible.`
  - **Magnific:** `Shadows move across the wall; the floodlight flickers.`
- **Edit text:** the quote

**S54** — 2 clips
- **Narration:** And the money is staggering. At its peak, prosecutors claim, the operation brought in as much as thirty million dollars a day.
- **Clip S54a** (~4 s): *"And the money is staggering. At its peak, prosecutors claim,"*
  - **ChatGPT:** `Close-up of a money-counting machine riffling banknotes, motion blur, warm light.`
  - **Magnific:** `Notes riffle through the machine at high speed.`
- **Clip S54b** (~5 s): *"the operation brought in as much as thirty million dollars a day."*
  - **ChatGPT:** `Cash-counting room: tables with money-counting machines and stacks of banknotes, mannequins in shirts counting, hanging lamps, a GUARD at the door.`
  - **Magnific:** `Slow dolly. The counting machines whir and the bills flutter.`
- **Edit text:** UP TO $30,000,000 / DAY (alleged)

**S55** — 4 clips
- **Narration:** But Chen, they allege, is no distant figurehead. They say he directed the compounds' operations, and kept ledgers of bribes. In one example, a three-million-dollar yacht was allegedly bought in 2019 for a senior official of an unnamed foreign government.
- **Clip S55a** (~3 s): *"But Chen, they allege, is no distant figurehead."*
  - **ChatGPT:** `THE TYCOON walks down an aisle of the scam floor at night; workers bent over screens, GUARDS stepping aside for him.`
  - **Magnific:** `Tracking shot following the tycoon down the aisle.`
- **Clip S55b** (~5 s): *"They say he directed the compounds' operations, and kept ledgers of bribes."*
  - **ChatGPT:** `Close-up of a leather-bound ledger open on a desk: rows of unreadable handwritten lines, a fountain pen, lamp light.`
  - **Magnific:** `A hand writes a new line. Slow push-in.`
- **Clip S55c** (~4 s): *"In one example, a three-million-dollar yacht was allegedly bought in 2019"*
  - **ChatGPT:** `A yacht showroom: a gleaming white motor yacht under spotlights, a salesman mannequin gesturing toward it.`
  - **Magnific:** `Slow orbit around the yacht's bow; spotlights glint.`
- **Clip S55d** (~3 s): *"for a senior official of an unnamed foreign government."*
  - **ChatGPT:** `Luxury motor yacht at night in a marina with warm lights. Two mannequins in suits on the deck shake hands; one hands over a briefcase.`
  - **Magnific:** `Slow orbit. The handshake, the briefcase changes hands, water ripples.`
- **Edit text:** LEDGERS OF BRIBES · $3M YACHT (alleged)

**S56** — 3 clips
- **Narration:** Then there's the most chilling detail. Prosecutors allege Chen personally approved the beating of a man believed to be causing trouble at a compound. With one condition: that he not be *"beaten to death."* (beat)
- **Clip S56a** (~5 s): *"Then there's the most chilling detail. Prosecutors allege Chen personally approved the beating"*
  - **ChatGPT:** `A dark corridor with light leaking from an office doorway; THE TYCOON's long shadow stretches across the floor.`
  - **Magnific:** `The shadow shifts slightly. Slow push-in.`
- **Clip S56b** (~4 s): *"of a man believed to be causing trouble at a compound."*
  - **ChatGPT:** `Dim office. THE TYCOON sits behind a large desk holding a phone to his ear; a GUARD stands waiting in front of the desk. A single desk lamp.`
  - **Magnific:** `Slow push-in. The tycoon listens, then raises one finger as if giving an instruction; the guard nods.`
- **Clip S56c** (~4 s): *"With one condition: that he not be *"beaten to death."*"*
  - **ChatGPT:** `A dark corridor in the compound: a single bulb swinging, a closed metal door at the end.`
  - **Magnific:** `The bulb swings and the shadows sway. Very slow push-in.`
- **Edit text:** the quote

**S57**
- **Narration:** So how do you move that much scam money without anyone noticing?
- **ChatGPT:** `A dark room. Stacks of cash on a table beside an open laptop. The edges of the cash dissolve into glowing golden particles.`
- **Magnific:** `The cash dissolves into particles that stream into the laptop screen.`

**S58**
- **Narration:** According to prosecutors, part of the answer is bitcoin mining.
- **ChatGPT:** `Low-angle close-up of bitcoin mining machines: spinning fans, blinking LEDs, cables, cool blue light.`
- **Magnific:** `Slow slide along the racks. Fans spin, LEDs blink.`

**S59** — 4 clips
- **Narration:** Here's why that matters. Every bitcoin transaction is recorded on the blockchain, a public ledger anyone can read. Think of it as a bank statement for the entire world, with account numbers instead of names. If stolen bitcoin moves, investigators can follow it.
- **Clip S59a** (~2 s): *"Here's why that matters."*
  - **ChatGPT:** `A giant glowing ledger book floating in a dark void, its pages filled with endless lines of light (no readable text). Small mannequin figures stand around it looking up.`
  - **Magnific:** `The pages turn slowly and the light lines scroll. The camera orbits.`
- **Clip S59b** (~5 s): *"Every bitcoin transaction is recorded on the blockchain, a public ledger anyone can read."*
  - **ChatGPT:** `A long chain of transparent glowing blocks stretching into the distance in a dark void.`
  - **Magnific:** `Light pulses travel along the chain from block to block.`
- **Clip S59c** (~4 s): *"Think of it as a bank statement for the entire world,"*
  - **ChatGPT:** `A giant transparent page made of light hangs over a city at night; faint lines of light flow between buildings. No text.`
  - **Magnific:** `Lines of light travel between the buildings. Slow drone forward.`
- **Clip S59d** (~5 s): *"with account numbers instead of names. If stolen bitcoin moves, investigators can follow it."*
  - **ChatGPT:** `Close-up of a glowing ledger page: rows of long blurred codes instead of names, one row highlighted. No readable text.`
  - **Magnific:** `A highlight sweeps down the rows and stops on one.`
- **Edit text:** THE BLOCKCHAIN = A PUBLIC LEDGER

**S60** — 2 clips
- **Narration:** But newly mined bitcoin is different. It's like freshly printed cash. It has no history, so it looks clean.
- **Clip S60a** (~4 s): *"But newly mined bitcoin is different. It's like freshly printed cash."*
  - **ChatGPT:** `A printing press in a dark room producing crisp, brightly glowing banknote sheets, clean and new.`
  - **Magnific:** `Sheets slide out of the press. Slow push-in.`
- **Clip S60b** (~3 s): *"It has no history, so it looks clean."*
  - **ChatGPT:** `Close-up of a single crisp glowing banknote on a clean white surface, perfectly lit, no marks.`
  - **Magnific:** `Slow orbit around the note; light glints across it.`
- **Edit text:** NEWLY MINED = NO HISTORY

**S61** — 4 clips
- **Narration:** Prosecutors allege the Prince Group used mining operations to make scam money look like it came from mining. The bitcoin ended up in wallets they say Chen personally controlled. And from there, they say, it bought a London townhouse, a yacht and fine art.
- **Clip S61a** (~3 s): *"Prosecutors allege the Prince Group used mining operations"*
  - **ChatGPT:** `A dark river of tarnished coins flows into a mining warehouse on the left and pours out on the right as bright clean gold coins.`
  - **Magnific:** `The coins flow in dark and out bright; the camera tracks left to right.`
- **Clip S61b** (~4 s): *"to make scam money look like it came from mining."*
  - **ChatGPT:** `Close-up: dark tarnished coins drop into a glowing machine hopper and slide out the other side shining gold.`
  - **Magnific:** `The coins fall in dark and slide out bright.`
- **Clip S61c** (~5 s): *"The bitcoin ended up in wallets they say Chen personally controlled. And from there,"*
  - **ChatGPT:** `A small blank hardware wallet glowing faintly on THE TYCOON's penthouse desk, his hand resting beside it.`
  - **Magnific:** `The device's light pulses. Slow push-in.`
- **Clip S61d** (~5 s): *"they say, it bought a London townhouse, a yacht and fine art."*
  - **ChatGPT:** `Elegant London townhouse interior at night, rain on tall windows, large abstract paintings in gold frames. THE TYCOON admires one painting, glass in hand.`
  - **Magnific:** `Slow track. Rain streaks down the windows; the tycoon turns away from the painting.`

**S62** — 4 clips
- **Narration:** And on the same day as the indictment, the Justice Department files to seize the contents of those wallets: 127,271 bitcoin, worth around fifteen billion dollars. It calls this the largest forfeiture action in its history.
- **Clip S62a** (~3 s): *"And on the same day as the indictment,"*
  - **ChatGPT:** `Rain at the top of the courthouse steps: one agent mannequin hands a sealed evidence envelope to another.`
  - **Magnific:** `The envelope changes hands; rain falls.`
- **Clip S62b** (~4 s): *"the Justice Department files to seize the contents of those wallets:"*
  - **ChatGPT:** `A federal office: a prosecutor mannequin signs a legal document while an agent waits holding a sealed evidence bag.`
  - **Magnific:** `The pen signs; the agent takes the document.`
- **Clip S62c** (~3 s): *"127,271 bitcoin, worth around fifteen billion dollars."*
  - **ChatGPT:** `High-security vault room: a massive round steel vault door wide open, revealing racks of small glowing hardware devices. Two agent mannequins in suits stand inside.`
  - **Magnific:** `Slow push-in through the vault door. Lights switch on row by row.`
- **Clip S62d** (~4 s): *"It calls this the largest forfeiture action in its history."*
  - **ChatGPT:** `The vault from the doorway: agent mannequins stand among the racks while a photographer takes evidence photos.`
  - **Magnific:** `Camera flashes go off; slow pull-back out of the vault.`
- **Edit text:** 127,271 BTC · ≈$15B · LARGEST FORFEITURE IN DOJ HISTORY

**S63**
- **Narration:** But how did the U.S. government get its hands on Chen Zhi's bitcoin? (beat)
- **ChatGPT:** `An agent mannequin alone in a dim office, looking at a monitor that shows a blank glowing network graph, chin in hand.`
- **Magnific:** `Slow push-in. The graph lines glow; the agent leans back in the chair.`

## CHAPTER 5 — THE MISSING BITCOIN

**S64**
- **Narration:** Remember LuBian, the mining pool robbed in December 2020?
- **ChatGPT:** `The same mining warehouse as the opening, now abandoned: machines dark, dust everywhere, cables hanging, a single shaft of light.`
- **Magnific:** `Slow dolly forward. Dust drifts through the light shaft.`
- **Edit text:** chapter card

**S65** — 3 clips
- **Narration:** For almost five years, the theft is a secret. Then, in August 2025, the blockchain analytics firm Arkham Intelligence goes digging through old transactions, and finds it.
- **Clip S65a** (~5 s): *"For almost five years, the theft is a secret. Then, in August 2025,"*
  - **ChatGPT:** Reuse image from S04a (no new image)
  - **Magnific:** `Slow push-in; time-lapse light sweeps across the desk again and again.`
- **Clip S65b** (~4 s): *"the blockchain analytics firm Arkham Intelligence goes digging through old transactions,"*
  - **ChatGPT:** `Modern analytics office at night. The ANALYST sits at a triple-monitor setup showing glowing network-graph visuals (no text), coffee cups around.`
  - **Magnific:** `Push-in. The analyst scrolls, stops, and suddenly leans toward the screen.`
- **Clip S65c** (~2 s): *"and finds it."*
  - **ChatGPT:** `Close-up of the ANALYST's monitor: a glowing network graph in which one huge node lights up red.`
  - **Magnific:** `The red node pulses and grows brighter.`
- **Edit text:** ARKHAM INTELLIGENCE — AUG 2025

**S66** — 4 clips
- **Narration:** Arkham calls it the biggest crypto theft in history. Its analysis suggests the attacker may have exploited weak security in the way LuBian generated its private keys, the secret codes that control bitcoin. That explanation isn't settled. ⚠
- **Clip S66a** (~3 s): *"Arkham calls it the biggest crypto theft in history."*
  - **ChatGPT:** `Wide shot of the analytics office: the ANALYST stands and waves two colleagues over; they hurry to the screens.`
  - **Magnific:** `The colleagues walk up and lean toward the screens.`
- **Clip S66b** (~4 s): *"Its analysis suggests the attacker may have exploited weak security"*
  - **ChatGPT:** `Macro shot of a glowing digital padlock made of light, with hairline cracks spreading across it. Dark background.`
  - **Magnific:** `The cracks spread and the padlock shatters into particles.`
- **Clip S66c** (~3 s): *"in the way LuBian generated its private keys,"*
  - **ChatGPT:** `Close-up of an old server rack with blank labels, one drive light blinking red.`
  - **Magnific:** `The red light blinks. Slow push-in.`
- **Clip S66d** (~4 s): *"the secret codes that control bitcoin. That explanation isn't settled."*
  - **ChatGPT:** `Close-up of a glowing key made of light, slightly bent and glitching, floating in darkness.`
  - **Magnific:** `The key flickers and glitches. Slow orbit.`
- **Edit text:** WEAK KEY GENERATION? (unconfirmed)

**S67** — 2 clips
- **Narration:** Then comes the twist. According to reporting since, the coins taken from LuBian belonged to Chen Zhi.
- **Clip S67a** (~2 s): *"Then comes the twist."*
  - **ChatGPT:** `THE TYCOON in his penthouse at night, looking at a tablet whose red glow lights him; the city behind.`
  - **Magnific:** `Slow push-in. The tycoon puts the tablet down hard on the desk.`
- **Clip S67b** (~5 s): *"According to reporting since, the coins taken from LuBian belonged to Chen Zhi."*
  - **ChatGPT:** `An analyst's pinboard: a photo of a mining warehouse connected by red string to a photo of THE TYCOON.`
  - **Magnific:** `Slow push along the string from the warehouse to the tycoon.`

**S68** — 2 clips
- **Narration:** And they appear to be the very same bitcoin the U.S. government now says it holds.
- **Clip S68a** (~3 s): *"And they appear to be the very same bitcoin"*
  - **ChatGPT:** `Split composition: on the left, the dark abandoned mining warehouse; on the right, a bright government vault. A stream of glowing particles flows from left to right across the frame.`
  - **Magnific:** `The particles flow left to right; the camera tracks with them.`
- **Clip S68b** (~3 s): *"the U.S. government now says it holds."*
  - **ChatGPT:** `Inside a government vault: one small hardware wallet in a clear evidence case under a spotlight.`
  - **Magnific:** `Very slow push-in on the case.`

**S69** — 2 clips
- **Narration:** Which raises an obvious question. If someone stole Chen Zhi's bitcoin in 2020, who was it?
- **Clip S69a** (~2 s): *"Which raises an obvious question."*
  - **ChatGPT:** `An anonymous hooded mannequin sits in a pitch-dark room facing three blank glowing monitors, seen from behind.`
  - **Magnific:** `Slow push-in. The monitors switch off one by one.`
- **Clip S69b** (~4 s): *"If someone stole Chen Zhi's bitcoin in 2020, who was it?"*
  - **ChatGPT:** `An anonymous hooded mannequin seen from behind, walking away down a dark rainy alley, a laptop bag on the shoulder.`
  - **Magnific:** `The figure walks away and disappears into the dark.`

**S70** — 4 clips
- **Narration:** In November 2025, a Chinese government cybersecurity agency, the National Computer Virus Emergency Response Center, offers an answer. It claims the hack was a state-level operation. Most likely, it says, by the United States.
- **Clip S70a** (~3 s): *"In November 2025, a Chinese government cybersecurity agency,"*
  - **ChatGPT:** `Generic government cybersecurity operations centre: a huge video wall of blank glowing panels, rows of analyst mannequins, blue light. No flags or text.`
  - **Magnific:** `Slow crane down over the rows. The screens pulse.`
- **Clip S70b** (~4 s): *"the National Computer Virus Emergency Response Center, offers an answer."*
  - **ChatGPT:** `Exterior of a large modern government building at night, no flags or text, many windows lit blue.`
  - **Magnific:** `Slow push-in; lights come on floor by floor.`
- **Clip S70c** (~3 s): *"It claims the hack was a state-level operation."*
  - **ChatGPT:** `A hand places a thick blank report on a long conference table in front of rows of seated officials, blue light.`
  - **Magnific:** `The report is set down; the officials lean in.`
- **Clip S70d** (~3 s): *"Most likely, it says, by the United States."*
  - **ChatGPT:** `A world map made of glowing lines on a dark screen; a red arrow draws from one continent toward North America.`
  - **Magnific:** `The red arrow draws itself across the map.`
- **Edit text:** CVERC report, Nov 2025

**S71** — 3 clips
- **Narration:** Its argument: ordinary hackers cash out fast. Whoever took these coins sat on them for years. That, the report says, is *"clearly inconsistent with the nature of ordinary hackers."*
- **Clip S71a** (~3 s): *"Its argument: ordinary hackers cash out fast."*
  - **ChatGPT:** `Cheap motel room at night. A hooded mannequin types quickly on a laptop; bags of cash lie open on the bed.`
  - **Magnific:** `Fast push-in. The hacker types quickly and glances over a shoulder.`
- **Clip S71b** (~3 s): *"Whoever took these coins sat on them for years."*
  - **ChatGPT:** `The same motel room, now still: the laptop closed, bags of cash untouched on the bed, dust gathering.`
  - **Magnific:** `Time-lapse: light moves across the room while nothing else moves.`
- **Clip S71c** (~5 s): *"That, the report says, is *"clearly inconsistent with the nature of ordinary hackers."*"*
  - **ChatGPT:** `A thick printed report on a desk with one line highlighted, a finger tapping it. No readable text.`
  - **Magnific:** `The finger taps the highlighted line twice.`
- **Edit text:** the quote

**S72** — 4 clips
- **Narration:** The U.S. rejects the accusation. Many crypto analysts are sceptical of it too. But the court filings made public so far don't spell out exactly how the government came to control the coins. ⚠
- **Clip S72a** (~2 s): *"The U.S. rejects the accusation."*
  - **ChatGPT:** `Generic government press briefing room with no seals. A spokesperson mannequin at a podium; journalists seated in rows.`
  - **Magnific:** `Slow push-in. The spokesperson shakes their head and raises a palm.`
- **Clip S72b** (~3 s): *"Many crypto analysts are sceptical of it too."*
  - **ChatGPT:** `Two analyst mannequins at a café table with laptops; one looks at the screen and shakes its head.`
  - **Magnific:** `One analyst shakes its head; the other shrugs.`
- **Clip S72c** (~3 s): *"But the court filings made public so far"*
  - **ChatGPT:** `A stack of court filings with whole paragraphs blacked out by redaction bars, lamp light.`
  - **Magnific:** `Slow push-in across the redacted pages.`
- **Clip S72d** (~5 s): *"don't spell out exactly how the government came to control the coins."*
  - **ChatGPT:** `A locked filing-cabinet drawer with a padlock in a dark records room, a single light above.`
  - **Magnific:** `Slow push-in; the light flickers.`
- **Edit text:** U.S.: rejects claim

**S73** — 2 clips
- **Narration:** Was it a hack? A seizure? A deal with someone on the inside? For now, we don't know. (beat)
- **Clip S73a** (~2 s): *"Was it a hack? A seizure?"*
  - **ChatGPT:** `A dark corridor ending in three doors, each lit by a different colour (cyan, white, red). One mannequin stands in front of them, seen from behind.`
  - **Magnific:** `Slow push toward the doors. The figure looks left, then right.`
- **Clip S73b** (~5 s): *"A deal with someone on the inside? For now, we don't know."*
  - **ChatGPT:** `The same corridor: the red-lit third door slowly closing on its own.`
  - **Magnific:** `The red door swings shut and the corridor goes dark.`
- **Edit text:** HACK? · SEIZURE? · INSIDER?

**S74** — 2 clips
- **Narration:** And by the time anyone starts asking, Chen Zhi has bigger things to worry about.
- **Clip S74a** (~3 s): *"And by the time anyone starts asking,"*
  - **ChatGPT:** `THE TYCOON at his penthouse window at night, seen from behind; the city glittering below.`
  - **Magnific:** `Slow push-in. The city lights go dark district by district.`
- **Clip S74b** (~3 s): *"Chen Zhi has bigger things to worry about."*
  - **ChatGPT:** `THE TYCOON's phone on the glass desk lighting up again and again with calls, the city dark behind.`
  - **Magnific:** `The phone buzzes repeatedly across the glass.`

## CHAPTER 6 — THE FALL

**S75** — 4 clips
- **Narration:** The same day the indictment is unsealed, the U.S. Treasury designates the Prince Group a transnational criminal organization. Together with the United Kingdom, it sanctions 146 people and entities. In Britain, Chen's assets are frozen.
- **Clip S75a** (~3 s): *"The same day the indictment is unsealed,"*
  - **ChatGPT:** `A classical government building in the morning, columns, wide steps, no flags or text. Mannequin officials walk down the steps carrying folders.`
  - **Magnific:** `Slow crane up over the building.`
- **Clip S75b** (~4 s): *"the U.S. Treasury designates the Prince Group a transnational criminal organization."*
  - **ChatGPT:** `Close-up of an official document being signed with a fountain pen at a wooden desk. No readable text, no seals.`
  - **Magnific:** `The pen signs with a flourish; slight push-in.`
- **Clip S75c** (~4 s): *"Together with the United Kingdom, it sanctions 146 people and entities."*
  - **ChatGPT:** `A long table with two rows of officials in suits facing each other, signing and exchanging documents. No flags.`
  - **Magnific:** `Pens move; documents are passed across the table.`
- **Clip S75d** (~2 s): *"In Britain, Chen's assets are frozen."*
  - **ChatGPT:** `A London street at night in the rain: an officer mannequin tapes a blank notice to the front door of an elegant townhouse.`
  - **Magnific:** `The officer smooths the notice onto the door; rain falls.`
- **Edit text:** 146 SANCTIONED · chapter card

**S76** — 2 clips
- **Narration:** In Cambodia, where Chen has been an honoured figure, the pressure keeps building. In December 2025, his Cambodian citizenship is revoked by royal decree.
- **Clip S76a** (~5 s): *"In Cambodia, where Chen has been an honoured figure, the pressure keeps building."*
  - **ChatGPT:** `A modern government building at dusk in a tropical city, no flags or text; mannequins in suits leave carrying folders.`
  - **Magnific:** `Slow push-in as the figures walk down the steps.`
- **Clip S76b** (~4 s): *"In December 2025, his Cambodian citizenship is revoked by royal decree."*
  - **ChatGPT:** `Close-up of a passport-style booklet with a blank cover (no emblem) on a wooden table; a mannequin hand holds a rubber stamp over an official document beside it.`
  - **Magnific:** `The stamp comes down; red ink spreads. Slow push-in.`
- **Edit text:** DEC 2025 — CITIZENSHIP REVOKED

**S77** — 3 clips
- **Narration:** Then, in early January 2026, Cambodian authorities announce they've arrested Chen Zhi and two other Chinese nationals, and sent them to China, at Beijing's request.
- **Clip S77a** (~2 s): *"Then, in early January 2026,"*
  - **ChatGPT:** `Night: a convoy of unmarked black SUVs with flashing lights speeding along a tropical highway.`
  - **Magnific:** `Tracking shot alongside the convoy; lights flash.`
- **Clip S77b** (~5 s): *"Cambodian authorities announce they've arrested Chen Zhi and two other Chinese nationals,"*
  - **ChatGPT:** `A government press conference in a tropical capital: an official mannequin at a podium with no logos or flags, cameras and microphones.`
  - **Magnific:** `The official speaks and gestures; camera flashes pop.`
- **Clip S77c** (~3 s): *"and sent them to China, at Beijing's request."*
  - **ChatGPT:** `Night airport tarmac in the rain. A private jet with its stairs down and door lit. Two police mannequins escort THE TYCOON, head lowered and hands in front, toward the stairs.`
  - **Magnific:** `Tracking shot alongside them as they walk to the stairs and climb. Rain falls.`
- **Edit text:** JAN 2026

**S78**
- **Narration:** Not to the United States, where he's been indicted. To China. (beat)
- **ChatGPT:** `Inside the jet cabin at night. THE TYCOON sits by a window; a police mannequin sits opposite. Dim cabin lights.`
- **Magnific:** `Slow push-in. The plane banks; light from the window sweeps across the tycoon.`

**S79** — 3 clips
- **Narration:** In July 2026, Chinese authorities formally arrest him. Prosecutors there pursue allegations including fraud and illegal gambling. And they add a new charge: intentional injury.
- **Clip S79a** (~3 s): *"In July 2026, Chinese authorities formally arrest him."*
  - **ChatGPT:** `Austere detention interview room: bare walls, a metal table. THE TYCOON, in plain clothes, sits alone under a single ceiling light.`
  - **Magnific:** `Very slow push-in. The light flickers once.`
- **Clip S79b** (~3 s): *"Prosecutors there pursue allegations including fraud and illegal gambling."*
  - **ChatGPT:** `Close-up: an official document slides across a metal table toward THE TYCOON's still hands, single overhead light.`
  - **Magnific:** `The document slides across; the hands don't move.`
- **Clip S79c** (~3 s): *"And they add a new charge: intentional injury."*
  - **ChatGPT:** `Close-up of a stamped charge sheet on a metal table, a pen beside it, harsh overhead light. No readable text.`
  - **Magnific:** `A second stamp comes down on the sheet.`
- **Edit text:** JULY 2026 — FORMALLY ARRESTED IN CHINA

**S80** — 4 clips
- **Narration:** In the most serious cases, under Chinese law, that charge can carry the death penalty. Earlier that year, Chinese state media reported that eleven members of the Ming family, a crime clan linked to scam centres in Myanmar, had been executed.
- **Clip S80a** (~3 s): *"In the most serious cases, under Chinese law,"*
  - **ChatGPT:** `Empty courtroom at night with no national symbols. A single spotlight on the empty defendant's box; dust in the air.`
  - **Magnific:** `Slow push toward the empty box. The spotlight slowly dims.`
- **Clip S80b** (~4 s): *"that charge can carry the death penalty. Earlier that year,"*
  - **ChatGPT:** `A judge's gavel resting on its block in a dark courtroom under a single cold spotlight.`
  - **Magnific:** `Very slow push-in; dust drifts through the light.`
- **Clip S80c** (~4 s): *"Chinese state media reported that eleven members of the Ming family,"*
  - **ChatGPT:** `A row of eleven empty chairs facing a bare wall under a single cold spotlight, dust in the air.`
  - **Magnific:** `Very slow lateral track along the chairs.`
- **Clip S80d** (~5 s): *"a crime clan linked to scam centres in Myanmar, had been executed."*
  - **ChatGPT:** `Aerial night view of a riverside border town of casinos and walled compounds, jungle hills behind.`
  - **Magnific:** `Slow drone fly-over.`
- **Edit text:** INTENTIONAL INJURY · "11" (Ming family)

**S81** — 6 clips
- **Narration:** Meanwhile, the money is being chased around the world. In May 2026, a Hong Kong court freezes around nine billion Hong Kong dollars in assets linked to Chen and his associates. In June, the U.S. sanctions another thirty-five people and companies. In October, Cambodia freezes nearly a billion U.S. dollars in Prince Group assets. Prince Bank is put into liquidation.
- **Clip S81a** (~5 s): *"Meanwhile, the money is being chased around the world. In May 2026,"*
  - **ChatGPT:** `A dense harbour city skyline at night, glittering towers, no logos.`
  - **Magnific:** `Slow pan across the harbour skyline.`
- **Clip S81b** (~4 s): *"a Hong Kong court freezes around nine billion Hong Kong dollars"*
  - **ChatGPT:** `Close-up of a hand stamping a document that sits on top of a stack of blank bank statements, red ink.`
  - **Magnific:** `The stamp comes down. Slight push-in.`
- **Clip S81c** (~3 s): *"in assets linked to Chen and his associates."*
  - **ChatGPT:** `Close-up of a stack of documents beside blank photos of luxury properties; a hand clips a red tag onto the stack.`
  - **Magnific:** `The hand clips the red tag onto the stack.`
- **Clip S81d** (~4 s): *"In June, the U.S. sanctions another thirty-five people and companies."*
  - **ChatGPT:** Reuse image from S75a (no new image)
  - **Magnific:** `Slow pull-back from the building as clouds move overhead.`
- **Clip S81e** (~5 s): *"In October, Cambodia freezes nearly a billion U.S. dollars in Prince Group assets."*
  - **ChatGPT:** `A tropical city's financial district at dusk: a bank tower whose lights go out floor by floor. No logos.`
  - **Magnific:** `The tower's lights go dark floor by floor.`
- **Clip S81f** (~2 s): *"Prince Bank is put into liquidation."*
  - **ChatGPT:** `A modern bank branch at night, closed. A metal shutter is coming down over the entrance; a GUARD chains the glass doors.`
  - **Magnific:** `Static camera. The shutter slides down; the guard locks the chain.`
- **Edit text:** HK$9B · +35 SANCTIONED · ~$1B · PRINCE BANK LIQUIDATED

**S82** — 3 clips
- **Narration:** At the time of this video, Chen Zhi hasn't been convicted of anything, in any country. Whether he'll ever face the American charges is an open question. ⚠ *update before publishing* (beat)
- **Clip S82a** (~2 s): *"At the time of this video,"*
  - **ChatGPT:** `The detention room seen from the open doorway: THE TYCOON's back, seated and motionless.`
  - **Magnific:** `Static camera. The door slowly swings closed in front of the camera.`
- **Clip S82b** (~4 s): *"Chen Zhi hasn't been convicted of anything, in any country."*
  - **ChatGPT:** `Close-up of a case file on a desk with a blank tab, a cup of cold coffee, lamp light.`
  - **Magnific:** `Slow push-in; the lamp flickers once.`
- **Clip S82c** (~4 s): *"Whether he'll ever face the American charges is an open question."*
  - **ChatGPT:** `An empty courtroom in New York at night: an empty defendant's chair, the gallery dark, a single light.`
  - **Magnific:** `Very slow push toward the empty chair.`
- **Edit text:** Not convicted in any country (as of publication)

**S83** — 4 clips
- **Narration:** As for the compounds: in January 2026, Amnesty reports that thousands of people have been released from, or escaped, at least seventeen compounds in a matter of weeks. Many are left with no support and no way home.
- **Clip S83a** (~3 s): *"As for the compounds: in January 2026,"*
  - **ChatGPT:** `Dawn. A compound gate stands wide open. A group of WORKER mannequins carrying bags walks out onto a dusty road, some looking back. Warm low sun.`
  - **Magnific:** `Slow pull-back as the group walks away from the gate.`
- **Clip S83b** (~4 s): *"Amnesty reports that thousands of people have been released from,"*
  - **ChatGPT:** `A shelter yard: a researcher mannequin listens to a group of released workers sitting on plastic chairs.`
  - **Magnific:** `The researcher writes in a notebook; one worker gestures.`
- **Clip S83c** (~4 s): *"or escaped, at least seventeen compounds in a matter of weeks."*
  - **ChatGPT:** `Midday heat: a crowd of released WORKERS sits on the ground outside a closed gate with no flags, bags beside them.`
  - **Magnific:** `Slow pan across the waiting crowd; one figure stands up.`
- **Clip S83d** (~4 s): *"Many are left with no support and no way home."*
  - **ChatGPT:** `A lone WORKER with a bag walks along an empty highway in heat haze.`
  - **Magnific:** `Static wide shot. The figure walks slowly away into the haze.`
- **Edit text:** JAN 2026 — 17+ COMPOUNDS

**S84** — 3 clips
- **Narration:** By June, Amnesty says evidence suggests many compounds have simply sidestepped the crackdown. Of seventy-three survivors it interviewed, not one has been officially recognised as a trafficking victim.
- **Clip S84a** (~5 s): *"By June, Amnesty says evidence suggests many compounds have simply sidestepped the crackdown."*
  - **ChatGPT:** `A different compound at night, every window still lit, fog. A minivan's headlights approach the gate.`
  - **Magnific:** `Static wide shot. The headlights sweep, the gate opens, the van drives in.`
- **Clip S84b** (~2 s): *"Of seventy-three survivors it interviewed,"*
  - **ChatGPT:** `Close-up of a small stack of notebooks and a voice recorder on a desk, rain on the window behind.`
  - **Magnific:** `Rain streaks down the window. Slow push-in.`
- **Clip S84c** (~4 s): *"not one has been officially recognised as a trafficking victim."*
  - **ChatGPT:** `Close-up of an empty government form on a clipboard, its signature box blank, lying on a waiting-room chair.`
  - **Magnific:** `Very slow push-in.`
- **Edit text:** 73 SURVIVORS — 0 RECOGNISED

**S85** — 3 clips
- **Narration:** One man is in custody. The industry he's accused of building is still running. And somewhere right now, someone is typing a friendly message to a stranger.
- **Clip S85a** (~2 s): *"One man is in custody."*
  - **ChatGPT:** `The dark scam floor from above: rows and rows of glowing screens stretching into the distance.`
  - **Magnific:** `Slow crane up revealing the endless rows.`
- **Clip S85b** (~3 s): *"The industry he's accused of building is still running."*
  - **ChatGPT:** `Close-up of one WORKER's monitor in the scam office: a chat window open, the cursor blinking. No readable text.`
  - **Magnific:** `The cursor blinks; a new message bubble pops in.`
- **Clip S85c** (~5 s): *"And somewhere right now, someone is typing a friendly message to a stranger."*
  - **ChatGPT:** `The scam office floor at night, rows of workers typing. In the close foreground, one WORKER's hands type on a phone.`
  - **Magnific:** `Slow push toward the phone in the foreground. The thumbs type; the background figures keep working.`
- **Edit text:** chat bubble "Hi, is this Sarah?"

**S86** — 4 clips
- **Narration:** If you think you're being targeted by a scam like this, stop sending money and report it. In the U.S., you can file a report with the FBI at ic3.gov. We've included more resources in the description, including organisations that support survivors of trafficking.
- **Clip S86a** (~4 s): *"If you think you're being targeted by a scam like this,"*
  - **ChatGPT:** `The cosy living room from earlier, now in the morning: a phone lies face-down on the coffee table, sunlight through the curtains.`
  - **Magnific:** `Static camera. The phone buzzes once; sunlight flickers through the curtains.`
- **Clip S86b** (~2 s): *"stop sending money and report it."*
  - **ChatGPT:** `Close-up: a hand puts a phone face-down on a table and pushes it away.`
  - **Magnific:** `The hand pushes the phone away and lifts off.`
- **Clip S86c** (~5 s): *"In the U.S., you can file a report with the FBI at ic3.gov."*
  - **ChatGPT:** `Close-up of a hand picking up the phone in the morning light and typing into a blank form layout.`
  - **Magnific:** `The thumb types. Slow push-in.`
- **Clip S86d** (~5 s): *"We've included more resources in the description, including organisations that support survivors of trafficking."*
  - **ChatGPT:** `A support-centre room in soft daylight: two mannequins talk across a table with cups of tea, blank posters on the wall.`
  - **Magnific:** `Slow push-in; one figure reaches across and rests a hand on the other's.`
- **Edit text:** ic3.gov · resources in description

**END** — reuse the TITLE gate shot or the S83 dawn shot, with the end card.
