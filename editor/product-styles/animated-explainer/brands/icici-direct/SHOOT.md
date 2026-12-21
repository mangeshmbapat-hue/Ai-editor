# ICICI Direct: the SHOOT format (presenter footage + animation + subtitles)

ICICI Direct makes two kinds of videos (owner, 2026-12-15):
1. **ANIMATION**: pure animation on a voiceover. Rules in `STYLE_SHEET.md` and `BRAND.json` (Jio IPO reel, client samples s1 and s2). That format stays as it is.
2. **SHOOT** (this file): the client sends a **script**, **camera footage of a presenter** speaking it, and a **treatment**. We edit it in the way of shoot sample 1, with the owner's corrections below. The editor picks SHOOT whenever the owner sends footage of a presenter.

Sample log: `SAMPLES.md`, heading "Shoot format". Study folder: `projects/_style-lab/icici-direct/shoot-s1/` (not committed).
Size: 9:16, 1080x1920, like every ICICI Direct video. Measurements were taken on the 480x864 WhatsApp copy and scaled ×2.25 to 1080x1920. Fractions are of frame height (H) or width (W).

## Owner rules for SHOOT (2026-12-15, these win over the sample)
- **Subtitles on the whole video**: ICICI-orange text on a white strip. The orange is measured from the sample (see the subtitle spec).
- **Subtitles never overlap anything.** That means the presenter's face or mouth, the animation, cards, phones, charts and other text.
  - Presenter full screen: the subtitle sits low, below the face (below the chin).
  - Split screen (animation on top, presenter in the lower half): the subtitle moves to the middle, centred on the split line. It overlaps neither the animation nor the presenter.
- **Smooth split.** The client's push-down is too jerky ("bahut jhatke se"). Ours eases the presenter smoothly down into the lower half, and the animation comes in from behind in the top half as he settles. The animation keeps running while he talks about it. When there is no animation, he eases back to full screen.
- **Animation-only lines**: some lines are full-screen animation with no presenter.
- **Excluded by owner**:
  - The small text at the very bottom: the disclaimer ("Investments in securities markets are subject to market risks ...", SEBI registration line) and "Source: Research, ICICI Direct". The owner writes this footer herself.
  - The ICICI Direct logo: only when the owner asks for it, and only from a file she supplies.
  - The `@ICICI_DIRECT` Instagram handle watermark and the full-screen Disclaimer end card. These are branding and footer, so we treat them the same way: only when she asks, with her text.

## Shoot sample 1: "Carraro India" stock idea (client video, taught 2026-12-15)
A 99.3 s 9:16 video. Body 0-88.3 s, disclaimer card 88.3-99.3 s. English VO by an on-camera presenter (orange shirt, beige wall, orange sofa). The video has two setups:
- 0-70.6 s: the research pitch.
- 70.9-88.3 s: an account-opening CTA in a second take, where he holds an orange mug and the bottom of the frame is darker.

Speech is 2.79 words/s and the loudness is −14.2 LUFS. 8 hard scene changes were detected at threshold 0.2.

### Measured facts: subtitles
| Property | Regular subtitle | Emphasis pill (key phrase) |
|---|---|---|
| Font | Mulish Bold (700), sentence case, punctuation kept | Mulish ExtraBold/Bold, sentence case |
| Text colour | `#B45C32` (median of the core stroke pixels on 4 surfaces: `#B25C32`, `#B45C32`, `#AF5E33`, `#B9643A`; thin strokes at 480p, so ±10 per channel) | `#E86D19` (`#E76E15` on a second sample) |
| Carrier | white strip `#FFFFFF` (measured `#F9FCF8`), no border, no shadow | white strip, no border |
| Size at 1080x1920 | cap height ≈ 34 px (font ≈ 46-48 px), x-height ≈ 22 px | cap height ≈ 68 px (font ≈ 92-96 px), up to 2 centred lines |
| Strip | height ≈ 72 px (32 at 480), side padding ≈ 18 px, corner radius ≈ 7-9 px; width hugs the text (one line) | padding ≈ 22 px, radius ≈ 9 px, width hugs the longest line |
| Words per card | 2-3 words, at most ≈ 24 characters, always one line ("This company is", "benefiting from India's", "farming boom", "without making", "or farm equipment.") | one key phrase: "higher volumes," + a small white "+" chip + "higher content per vehicle." (42.2-45.3 s); "Carraro India Limited" (66.4-67.3 s) |
| Change | hard swap, no animation. The whole chunk appears at once, ≈ 0.1 s after its first word starts (0.80 s against "benefiting" at 0.68 s), and holds until the next chunk, through pauses ("or farm equipment." holds 4.2-5.8 s across the silence). No word-by-word highlight. | fades in from ≈ 50 % opacity with a slight scale-up in ≈ 0.2 s on its word ("higher" 41.84 → card 42.2; "Carraro" 66.0 → 66.4); the "+" chip pops at 43.4, the second card at 44.1 ("content" 43.96) |
| Position, presenter full | centre at **70.4 % H** (y ≈ 1352), centred horizontally. The face centre is at 0.40 H and the face box height is 0.19 H, so the chin is at ≈ 0.51 H; the subtitle sits ≈ 0.18 H below the chin, on his chest | stacked around 64-84 % H, over his chest and hands |
| Position, split | centred **on the split line, 49.8 % H** (y ≈ 956). The strip straddles the edge by ≈ 36 px each side | not seen in split |
| Position, animation-only | stays at 70.4 % H. On white grounds the strip disappears into the white; over the phone mockup (85-88 s) it covers the phone screen | — |
| Moving between positions | animated, not cut: it travels with the split on the same linear move (≈ 0.6 s, 70 % → 50 % H going in, 50 % → 70 % H going out). Because the presenter moves down while the strip moves up, the strip **passes over his eyes and face** mid-move (10.75-10.88 s, 30 fps sheet) | — |

Client faults we do **not** copy: the subtitle sat on top of the Instagram handle (72 s), on the phone screen (85-88 s), and on his hands and gestures; the white strip became invisible on white grounds.

### Measured facts: the split
- **Ratio and divider.** 50/50: the edge is at 49.8 % H (y 430/864). A hard straight edge with no line, border, gradient or shadow.
- **Presenter in the lower half.** The video layer is moved down, not squeezed. The face centre goes from 0.40 H (full) to 0.67-0.69 H (split), so the layer shifts by ≈ 0.27 H. Scale stays ≈ 1.0-1.08 (face box 0.19 → 0.19-0.21 H). The top of the footage is hidden by the top half. In split, the top of his head is ≈ 2-4 % H under the edge and his eyes are at ≈ 0.66 H.
- **The move (client).** The edge and the presenter slide together at a constant speed of ≈ 26.7 px per frame at 480p (≈ 0.77 H/s). Full ↔ split takes ≈ 0.6-0.7 s. There is no ease-in or ease-out: it starts and stops abruptly.
  - The 30 fps file repeats every ≈ 4th frame (25 fps footage in a 30 fps file), so the slide also stutters. Example edge positions per frame from 10.567 s: 80, 107, 134, **134**, 160, 187, 214, 241, **241**, 268 …
  - With the subtitle jumping 20 % H at the same moment, this is the "jhatka" the owner rejected.
- **Top half.** The animation layer is already there behind the presenter and is uncovered as he slides down. Its first element enters ≈ 0.2-0.4 s after the slide ends ("Mechanisation" box slides in from the left at 11.1 s, 0.3 s; the axle cards at 28.3 s).
- **Back to full.** The presenter slides back up over the still-visible animation (≈ 0.6 s, same linear move): 5.2-5.8, 17.0-17.6, 34.3-34.9 s.
- **Triggers in the sample.**
  - SPLIT when the line names a thing that can be shown while he keeps explaining: B-roll of "farming boom", an equation of causes, the company's products.
  - ANIM-only for data: charts, a table, the app.
  - FULL for hooks, opinions, the "why", the name reveal and the CTA.
  - Each split starts on or just before its first keyword ("farming"@1.82 → 1.70; "rising"@10.46 → 10.50; "And this company"@27.04 → 27.50).

### Per-line mode table (sample 1)
| Time (s) | Line (VO) | Mode | In → out |
|---|---|---|---|
| 0.00-1.70 | "This company is benefiting from India's" | FULL | jump-cut punch-in at 0.45 |
| 1.70-5.80 | "farming boom without making fertilizers or farm equipment." | SPLIT: real B-roll (centre-pivot irrigation over wheat) | push-down 1.70-2.40, push-up 5.20-5.80 |
| 5.80-6.47 | "Historically," | FULL | — |
| 6.47-10.07 | "two-wheel drive models dominated India's tractor market." | ANIM-only: full-screen B-roll (tractor in a showroom) | hard cut in and out |
| 10.07-10.50 | "But thanks to" | FULL | — |
| 10.50-17.60 | "rising mechanisation and GST-led affordability, demand is now shifting towards more powerful 4WD tractor." | SPLIT: Mechanisation + GST changes = Greater demand for 4WD tractors, on a dark-tinted tractor photo | push-down 10.50-10.95, boxes build on their words, push-up 17.00-17.60 |
| 17.60-20.05 | "In fact, the market penetration of four-wheel drive" | FULL | — |
| 20.05-27.40 | "tractors is expected to grow from around 23% to around 40% between FY26 and FY30." | ANIM-only: white chart "4WD Tractor Market Penetration" | white wipe from the right 20.05-20.45; hard cut out |
| 27.40-34.90 | "And this company, which is a leading maker of 4WD axles and transmission systems, is well positioned to take advantage" | SPLIT: orange ground, "4 Wheel Axle" and "Transmission System" product cards | push-down 27.50-28.00, cards 28.3, push-up 34.30-34.90 |
| 34.90-53.05 | "of this transition … will win twice … higher volumes + higher content per vehicle … a long-term compounder. As premium tractor adoption continues to rise, our analysts" | FULL, with emphasis pills 42.2-45.3 | — |
| 53.05-60.50 | "expect this company's net profit to grow at around 20% CAGR between FY26 and FY29." | ANIM-only: white bar chart "Net Profit (₹ Crore)" | white wipe from the right 53.05-53.45; hard cut out |
| 60.50-60.85 | "And that's why" | FULL | — |
| 60.85-63.60 | "ICICI Direct Research has given this stock a buy rating." | ANIM-only: table Stock Name / Target Price, Carraro India Limited / ₹700 | orange wipe from the right; hard cut out |
| 63.60-70.60 | "The name of this company is Carraro India Limited. For more such investing insights, follow ICICI Direct." | FULL. Name pill 66.4-67.3; an Instagram profile card pops in at the top right 69.6-70.6 | light-leak flash 70.6-70.9 to setup 2 |
| 70.90-85.00 | "By the way, did you know you can open your ICICI Direct account faster than you can finish your coffee? All you need is your Aadhaar and PAN. Fill in the details, e-sign and you're in. Link any bank account and you're ready to invest." | FULL (setup 2). Aadhaar card slides in from the left and PAN card from the right, above his head, at 77.1-77.8 ("Aadhaar"@77.18) | — |
| 85.00-88.27 | "Download the ICICI Direct app and open your account today." | ANIM-only: phone mockup with the app's store page on the orange ground | orange wipe from the right with the phone rising from below, motion-blurred, settling in ≈ 0.6 s |
| 88.27-99.28 | spoken disclaimer | white Disclaimer card | **excluded by owner** |

### Measured facts: animation look (top half and full screens)
- **Split grounds** (one per split):
  - real B-roll video at full colour;
  - a tractor photo graded dark red-orange (`#6E2C12` in the shadows), static;
  - flat orange `#E1500E` (top) → `#E96629`, with a large soft lighter arc (`#F58B5D`) like a rising sun.
- **Boxes.** Orange fill `#ED6324`/`#ED6729`, 2-3 px white border (≈ 6 px at 1080), radius ≈ 10 px at 480 (≈ 22 px at 1080), soft drop shadow, white Mulish Bold text. Product cards hold a real product render above a white label. Operators "+" and "=" are white.
- **Full-screen data scenes.** White ground `#FFFFFF`.
  - Title in deep orange (≈ `#BC5829` measured) with a thin orange underline that fades at the ends.
  - Bars: 3D cylinders, a gradient from `#E55C20` (shade) to `#FAA480` (highlight), with an elliptical top cap. A pale track `#FFEBE2` shows the 100 % column. Value tags: orange pill on the bar, or navy `#22374E` numbers above the bars.
  - An orange arc arrow with a "~20 % CAGR" tag. Axes in light grey with a light orange baseline.
- **Table.** Header cells `#E1500E` with white text; body cells `#FDF2EE` with deep-orange text; on the ground `#F58049` → `#F6844F`.
- **How things enter.**
  - Boxes slide in from the left (≈ 0.3 s), then the operator and the next box on their words.
  - The chart title fades in; bars grow up from the baseline after the wipe, the second bar on its number (≈ 0.4 s, ease-out).
  - The arc arrow draws on and the tag pops.
  - Table rows appear with the orange wipe.
  - Aadhaar and PAN cards slide in from the sides with motion blur (≈ 0.4 s).
  - The Instagram card scales up from its corner (≈ 0.2 s).
- **Inside a scene.** Elements stay until the scene ends (good, matches our "late out").

### Measured facts: transitions, camera, sound
| Move | Where | Measured |
|---|---|---|
| Push-down / push-up split | 1.70, 5.20, 10.50, 17.00, 27.50, 34.30 | linear, ≈ 0.6-0.7 s, with judder (see above) |
| White soft-edged wipe, right → left | into the charts 20.05, 53.05 | ≈ 0.4 s, feathered leading edge ≈ 10 % W |
| Orange wipe, right → left | into the table 60.85 and the phone 85.0 | ≈ 0.35 s |
| Hard cut | out of every ANIM-only scene (27.40, 60.50, 63.60), into and out of the showroom B-roll (6.47, 10.07) | — |
| Light-leak flash (warm orange-white burn) | 70.6-70.9, between the two takes | ≈ 0.3 s |
| Jump-cut punch-ins | inside FULL stretches (e.g. 0.45, 27.40) | the framing changes ≈ 5-10 % in scale between takes |
| B-roll | 1.7-5.8 (irrigation, inside the split), 6.47-10.07 (tractor showroom, full screen) | real footage, ungraded |
| Phone mockup | 85.0-88.3 | rises from below with vertical motion blur onto the orange |
| Sound | the whole video | presenter's sync sound at −14.2 LUFS. Pauses read −27 to −36 dBFS RMS against ≈ −17 dBFS speech, so there may be a very quiet bed or it may be room tone (not confirmed). No SFX were identified. Digital silence at the end of the card. |

## Our SHOOT recipe (sample + owner rules)
### Layers, back to front (one HyperFrames page, 1080x1920)
1. **Animation layer** (top half in SPLIT, full frame in ANIM). Grounds and boxes follow the sample palette above. The format-independent owner rules still apply: fast in, late out, graphs grow from the baseline, icons wherever possible, living idle motion, no text on images.
2. **Presenter layer**: the owner's footage in a full-frame clip window. Its `translateY`, `scale` and the clip edge are animated.
3. **Subtitle layer**: white strips, always on top, positioned by mode and by the face track.
4. No logo, footer, handle or disclaimer card unless the owner asks and supplies them.

### The smooth split (our version of the push-down)
- **Duration.** FULL → SPLIT in **0.85 s**, on one curve: `power3.inOut` (cubic-bezier(0.65,0,0.35,1)), or a soft spring with no overshoot past the line.
- **What moves on that curve.**
  - The presenter clip window's top edge goes from 0 to 50 % H.
  - The footage inside moves down by **0.27 H**, so the face centre goes from ≈ 0.40 H to ≈ 0.67 H, with its head top ≥ 3 % H below the line.
  - Scale goes 1.00 → 1.06 so he feels a touch closer.
  - The subtitle hands over from its FULL spot to the split line without crossing the face (see the subtitle rules).
- **Smooth playback.**
  - The split move itself is the page's CSS transform, computed fresh for every 30 fps output frame, so it is smooth whatever the footage rate. (The client's move stuttered because the push was baked into 25p footage inside a 30 fps file.)
  - The footage is prepped once with `shoot-prep`: 24/25/30 fps (and 23.976/29.97) keep their own rate, 50/60 are halved, anything else goes to 30, always by whole frames. 25p footage therefore repeats every 5th frame of the presenter's own motion in a 30 fps render. This is the same as FFmpeg's fps filter and keeps lips exact. Frame blending and motion interpolation are not used, because a blended frame smears the mouth (decision 2026-12-15).
  - Optional 4-6 px vertical motion blur only while the move is fastest.
- **Animation from behind.** The animation layer is already behind, at 1.04 scale, 0 % opacity and blurred by 8 px. From 35 % of the move it fades in, sharpens and settles to 1.00 as he settles. Its first element enters 0.1-0.2 s after the presenter settles, on its keyword.
- **Edge.** A soft shadow of 24-40 px at 25 % black from the presenter panel up onto the animation, for depth (our addition; the client has a bare edge). No coloured line.
- **SPLIT → FULL.** The same curve in reverse, 0.85 s. Animated elements finish or hold, and are never cut mid-entrance. The presenter's panel covers them while they are still on screen (a cover, not an exit, so nothing "leaves early").
- **Timing.** Start the push so it settles on or just before the first keyword the animation shows. Return to FULL when the shown topic ends, at a phrase boundary, never mid-word.
- **ANIM-only.** Enter with the soft white or orange wipe (≈ 0.45 s, `power2.inOut`, feathered edge). Exit back to the presenter with the reverse wipe or the smooth "rise in" (his panel slides up over the animation, 0.85 s), never a hard jerk. The client's hard cuts out are allowed only when the owner asks.

### Subtitle rules (ours)
- Mulish Bold, text `#B45C32` on a white `#FFFFFF` strip, cap height ≈ 34 px at 1080x1920, strip ≈ 72 px tall, radius 8 px, padding 18 px, one line, 2-3 words, at most ≈ 24 characters.
- Chunk boundaries follow phrases. Each chunk appears with its first word (0-0.1 s after its start, from `words.json`) and holds until the next one. The swap is a hard swap, as in the sample, or our soft 0.12 s cross-fade with a 6 px rise.
- Never two subtitle chunks visible at once.
- Emphasis pills for the key phrase of a line (names, the payoff, "A + B"): `#E86D19`, ≈ 2× size, fade and scale in ≈ 0.2 s on the word, up to 2 lines. They replace the regular subtitle for that span and never stack on top of it.
- **FULL position.** Centre at 72-76 % H by default (y ≈ 1380-1460), and always ≥ 0.06 H below the chin from the face track (chin ≈ face centre + 0.6 × face box height). Keep clear of the owner's footer zone, the bottom 12 % H, so the strip never goes below 86 % H. If gestures or a prop come into that band, the subtitle stays put; the band belongs to the subtitle.
- **SPLIT position.** Centred on the split line (50 % H). The animation keeps its content ≥ 5 % H above the line, and the presenter's head top is ≥ 3 % H below it. The strip then covers only empty ground and wall.
- **ANIM-only position.** The animation's layout reserves the subtitle band (72-80 % H) empty. On a white ground, the strip gets a 2 px `#F1D9CC` border or a soft shadow so it still reads.
- **Moves.** When the mode changes, the subtitle must not cross the face, which the client's straight glide does.
  - Ours fades out on its old spot in the first 0.15 s of the move, then rises 12 px and fades in on its new spot over the last 0.2 s as the presenter settles.
  - During the 0.5 s gap nothing is lost, because the next chunk swaps in on its word.
  - A straight glide is allowed only if the face check passes every 0.1 s of the move.
- **Checks.** `overlap.cjs` (text vs images and text vs text) plus a face check: no subtitle box may intersect the face box (from the face track) or any animation element at any 0.1 s step.

### Per-line treatment (what the owner sends)
Each script line gets one of these treatments, usually from the owner. Without one, propose one using the sample's triggers:
- **FULL**: presenter full screen, subtitles low.
- **SPLIT**: animation in the top half, presenter in the lower half, subtitles on the line. Give the animation idea, e.g. "B-roll farm", "Mechanisation + GST = demand", "product cards".
- **ANIM**: full-screen animation, chart, table, phone or B-roll, with no presenter. Subtitles stay in the reserved band.
- Optional overlays in FULL: an emphasis pill, side-flying cards (Aadhaar/PAN style) placed beside or above the head, never over the face.

## Build recipe (MAKE, SHOOT)
**Inputs:**
- the owner's footage (presenter takes, any B-roll);
- the client's script (locked, word for word);
- the treatment (per line: FULL / SPLIT / ANIM plus the idea);
- any product pictures or screenshots;
- optional logo and footer text (only if she asks).

**Steps** (`ae` = `python3 -m aifilm.editor`):
1. Job folder `projects/icici-direct-<slug>/edit/`. Save the owner's words in `BRIEF.md`, then `ae ingest <edit> <footage...>`. Lock the script in `script/SCRIPT.md`.
2. **Select and assemble the talk track.** Pick the takes and trim fluffs with `transcribe` (Whisper large-v3-turbo is cached on this machine) to get one presenter clip `raw/presenter.mp4`. Its audio is the VO.
   - A simple trim or concat runs with FFmpeg. A multi-take edit can use Mann's EDL (`validate` / `render`), which needs Mann's own approval gate, or a plain FFmpeg concat recorded in `BRIEF.md`.
3. **Prep the footage.** Run `ae shoot-prep <edit> raw/presenter.mp4`. It writes:
   - `raw/presenter.prep.mp4`: H.264 yuv420p at a constant rate (rate rule above), all-intra (`--gop 1`), AAC sound;
   - `raw/presenter.prep.wav`: the 48 kHz sync sound for the mix;
   - `raw/presenter.prep.json`: the rate choice and both durations. Check that the durations agree.
   
   The picture and the WAV share one zero, so lip-sync holds. Use only the prepped file from here on.
4. **Word times.** Run `python3 studio/align_script.py raw/presenter.prep.wav script/SCRIPT.md words.json` against the locked script (offline), or `transcribe` → `words.json`.
5. **Beat plan.** One row per line: mode, the animation and its keyword times, subtitle chunks (2-3 words), emphasis pills, the transitions. Write the modes to `shoot.json`:

   ```
   {"footage": "raw/presenter.prep.mp4", "split_line": 0.5, "split": {"shift": 0.27, "scale": 1.06},
    "segments": [{"start": 0, "end": 1.7, "mode": "FULL"}, {"start": 1.7, "end": 5.8, "mode": "SPLIT"}, ...]}
   ```

   Show the plan with the storyboard.
6. **Subtitle bands from the face track.** Run `ae shoot-subs <edit> shoot.json --out anim/<name>/subs`.
   - It runs `reframe.track()` (OpenCV Haar, every 0.25 s, cached in `analysis/`) and writes `subs.json` and `subs.js` (`window.SUBS`). The page loads `subs.js` with a `<script>` tag.
   - Each segment gets its centre `y` / `y_px` / `top_px` / `bottom_px`:
     - FULL: 0.74 H, or lower, so the strip top is ≥ 0.06 H under the chin (chin = face centre + 0.6 × face height). The strip never enters the bottom 12 % H.
     - SPLIT: on the split line.
     - ANIM: 0.76 H.
   - Each mode change gets a `moves` entry: fade out over the first 0.15 s of the move, fade in over the last 0.2 s.
   - It refuses with the reason when there is no room: a FULL chin too low, or the face on the line in SPLIT. Reframe or change the plan; never let the strip sit on the face.
   - A segment where no face was tracked is noted; check it by eye or add a manual face box.
7. **Page** `anim/<name>/index.html`, built as the Animation Editor does: GSAP, one paused `window.__timelines.main`, `window.DUR`, `window.READY`.
   - The three layers, back to front:
     - the animation layer `.anim-layer`;
     - the presenter clip window `.presenter` (`overflow: hidden`, its box is the visible area), holding `<video src="../../raw/presenter.prep.mp4" data-start="0" data-fps="25" muted preload="auto">` with `object-fit: cover`;
     - the subtitles `.sub`.
   - Put the `<video>` `src` in the HTML, never set from JS, and list the file in `spec.json` `"footage": ["raw/presenter.prep.mp4"]`.
   - The renderer seeks every `<video>` to the timeline time on every frame:
     - `data-start` is the timeline time of the clip's in-point;
     - `data-in` is the source time of that in-point;
     - before `data-start` the in-point frame is held, after the end the last frame.
   - Do not call `play()`; the sound comes from `--audio`.
   - All times come from `words.json`; subtitle positions come from `subs.js`.
8. **Checks.**
   - `node aifilm/editor/anim/overlap.cjs <page> --size 1080x1920 --step 0.1`.
   - `ae shoot-check <page> --size 1080x1920 --faces <edit>/analysis/<sha>-faces-v1.json`. It fails on any visible `.sub` that touches the tracked face (mapped through the video's real on-screen box and clipped to the presenter window) or covers more than 2 % of its area with animation content. Animation content means `[data-content]`, or `.box`/`.card`/`.chip`/`.tag`/`.chart`/`.hl`/`img`/`svg` inside `.anim-layer`; content under the presenter window counts as hidden.
   - A transition scan.
   - A 4 fps draft you look through yourself, checking every split move frame by frame for smoothness.
9. **Storyboard gate.** Run `anim-storyboard <edit> --name <name>` (its stills are frame-synced too), send the frames and **stop**. Record the owner's exact words with `anim-approve`.
   - The approval covers the page, `subs.js` and the footage's sha256. Any change to the footage, subtitles or page needs a new approval.
   - `build` refuses a `<video>` whose file is not declared in `footage`.
10. **Sound and render.**
   - Make the mix: `raw/presenter.prep.wav`, plus an optional soft bed 14-18 LU under (only if the owner wants one; the sample's bed is unconfirmed).
   - Run `anim-render <edit> --name <name> --audio raw/mix.wav`, aiming for −14 LUFS and −1 dBTP. `prepare_audio` fades the last 1 s and stops the sound `end_silence` s before the end, so set `"end_silence": 0` in `spec.json` and end the timeline ≥ 1 s after the presenter's last word, so it is never faded.
   - Compare with the storyboard and deliver the **MP4 only**.

## What our code supports today (updated 2026-12-15, after the SHOOT tooling build)
**Works now (tested with synthetic fixtures in `tests/test_shoot.py`)**
- **Frame-exact footage in the renderer** (`aifilm/editor/anim/render.cjs`, used by `anim-render` and the `anim-storyboard` stills).
  - Before each screenshot, every `<video>` is seeked to the timeline time (`data-start`, `data-in`). The renderer waits for `seeked` plus two composited frames, and videos are kept paused and muted.
  - Tested with a clip whose frame number is burned in as stripes. Rendered frame N shows footage frame N in all 60 frames. 25p footage in a 30 fps render shows the correct (floor) frame every time, and also with long-GOP B-frame H.264. Stills seeked out of order are correct.
  - Pages without `<video>` run the old path unchanged (test: a timeline-driven square lands on its pixel every frame).
- **Render speed at 1080x1920** (measured 2026-12-15 with a busy synthetic all-intra clip): ≈ 136 ms per frame with full-frame footage, against ≈ 66 ms without video. A 90 s SHOOT video (2,700 frames) takes ≈ 6 min.
- **Footage prep** (`shoot-prep`):
  - HEVC, VFR, 25/50/60 fps phone footage becomes constant-rate all-intra H.264 plus a WAV.
  - Test: a synthetic HEVC 25p source keeps 25 fps and 75 frames, all I-frames, with the same duration. The flash frame and the beep line up within one frame.
- **Subtitle placement** (`shoot-subs`) from the face track, with refusal on conflicts. Tests cover FULL default, below-the-chin push, footer limit, the too-low-face conflict, the SPLIT face-on-line conflict and 16:9 sources under `cover`.
- **Face/subtitle/content check in the page** (`shoot-check`, `anim/subcheck.cjs`). Tests: a strip on the face fails, the same strip on the chest passes, a strip on an animation box fails, and a box hidden under the presenter window does not count.
- **Approval gate with footage.**
  - Footage stays in `raw/` and is declared in `spec.json` `footage`; its sha256 is part of the fingerprint.
  - Hashing is cached by size and mtime (Mann's `hashed`), so a 40 MB+ file is hashed once. Any change to the file invalidates the approval.
  - An undeclared or missing `<video>` source is refused.
  - Pages without footage keep exactly their old fingerprint, so earlier approvals stay valid.
- Still true from before:
  - transcription and word times (`transcribe`, `studio/align_script.py`);
  - `reframe.track()` (OpenCV 4.10 Haar; it found a face in 64 % of shoot sample 1's samples, missing mostly the ANIM scenes);
  - the GSAP page pipeline and `overlap.cjs`;
  - `anim-render --audio` at −14 LUFS;
  - Chromium decodes H.264 MP4 and VP9 WebM.

- **Presenter cutout (observed 2026-12-15, Ratnaveer job).** A person cutout behind which B-roll or a brand ground plays works in the page: a VP9-alpha WebM (`yuva420p`) of the cut-out stretch, declared in `spec.json` `footage`, laid over the plate with its own `data-start`. The renderer seeks it frame-exactly like the main clip.
  - Model: `u2net_human_seg.onnx` (rembg release, downloadable from GitHub) on onnxruntime CPU, ≈ 0.3 s per 1080x1920 frame (276 frames ≈ 2 min). Per frame: model mask → reject edge-connected sofa-coloured pixels in the lower half (HSV s > 0.80, h 0.04-0.11, v > 0.5; same-colour shirt survives) → largest component → 3-frame temporal median → guided-filter edge at full res (`cv2.ximgproc`). Measured alpha change in the head region 0.3 % per frame (no flicker); clean hair and glasses edges. Thin sofa slivers can remain beside an elbow in some frames.
  - Not usable here: MediaPipe (needs `libEGL.so.1`); BiRefNet-portrait (≈ 14 s per frame on 4 CPUs and an OOM kill).
  - Wikimedia Commons answers HTTP 429 for long stretches after a burst of API searches; fetch stock photos early, one search at a time.

**Still missing or manual**
1. **Multi-take selection.** There is no SHOOT-specific tool to choose takes. Use an FFmpeg trim/concat recorded in `BRIEF.md`, or Mann's EDL with its own gate.
2. **Page template.** There is no SHOOT page template or runtime yet. Each page is hand-built, reading `window.SUBS` and following step 7. The split move, the subtitle fades and the emphasis pills are written by hand in GSAP.
3. **Manual face boxes.** Where Haar misses (side faces, ANIM-heavy stretches) there is no tool to add a face box. Edit the track JSON by hand only with a note in `BRIEF.md`, or check by eye.
4. **Not yet run on real owner footage end to end.** The first real job should check render time and file size: all-intra 1080x1920 is ≈ 15-20 Mbit/s, about 200 MB for 90 s, kept in `raw/` and never committed.

**Risks**
- Haar misses side faces. See item 3.
- The face box from Haar is approximate. The 0.06 H chin gap is the safety margin; `shoot-check` and a look at the draft are still required.
- The subtitle colour `#B45C32` comes from thin strokes in a 480p WhatsApp copy. Confirm it with a full-resolution client file if one comes.

## Palette for SHOOT animations (owner decision, 2026-12-15)
SHOOT animations use the shoot sample's orange kit: boxes `#ED6324` with a white border and white text, the white chart scenes with the orange 3D bars, and the orange table palette (all measured above). The dark red `#932C21` boxes stay in the ANIMATION format only. Every format-independent owner rule still applies. Owner: "जो शूट वाला होगा ना उसके में तुम ऑरेंज ही रखना, और जो दूसरा होगा उसके में, जो दूसरा प्लेन एनिमेशन वाला होगा उसमें रेड कर देना।"

## Not seen yet (SHOOT)
- A full-resolution client master (exact subtitle orange and font weight).
- A split with the presenter in the upper half, or a ratio other than 50/50.
- A presenter shot in 16:9 or on location; two presenters; a green screen.
- Charts inside the split (the sample's charts are all full-screen ANIM).
- Music and SFX choices clearly audible under a presenter.

## Owner directions (2026-12-15, newest wins)
- **Footage comes final.** The owner sends the takes already chosen and trimmed. Don't cut or choose takes; use the footage as given.
- **Front to side look:** the presenter sometimes talks to camera and sometimes looks to the side. Where he turns from the front look to the side look (a change of angle), put a transition there (for example a smooth punch-in or a soft wipe or flash, cut on his pause), never a jump. For side-look stretches where the face tracker loses him, place the subtitle by the last good face position for that angle, and check the frames by eye.
- **The owner gives the treatment per line** (FULL / SPLIT / ANIM) and footage that fits it. Follow it exactly.
- **Owner images:** treat them and bring them in with animation (cutout, parallax, push, layered reveal), or show them in the upper half of a SPLIT the way the sample does. Make it creative and premium, never the sample's plain basic full-bleed image slapped in the half. Ideas include a slow Ken Burns with depth, an image split into layers, a framed card with shadow over a blurred copy of itself, a mask reveal on the keyword, and callout tags on the image.
- **Owner corrections to the Ratnaveer storyboard v1 (2026-12-15, these win):**
  - BG overlay = ICICI orange at **80 %** over the presenter (he shows at ≈ 10 %), on every overlay line.
  - Real objects (coins, notes, vehicles, phones, radar, planes) are realistic photos or renders, never flat icons. Hub icons are specific and good; "5G" is text in its circle.
  - Owner images get real camera motion: a close push-in along the material, pan, parallax, detail reveal.
  - Only the text the brief asks for; no extra boxes or labels.
  - Counters: a styled box with a rolling odometer (digits scroll fast up to the value) and realistic coins/notes beside it.
  - Keep the owner's slide order; hold the previous visual over an earlier mention in the VO and bring the next slide on its own keyword.
  - A process is animated (sheet → traces draw on → finished green PCB), not cut out of the owner's image.
  - Cut-out presenter over a ground: framed low so the frame ends around his chest; no legs or sofa.
  - Counter and name boxes are premium (dark red `#932C21` or styled orange, depth and glow). Graphs use the Jio reel's red 3D style (gradient bars on the baseline, icons, counters, glow), never white candle bars.
- **Owner final corrections to the Ratnaveer storyboard v2 (2026-12-15, these win over the v1 list):**
  - BG overlay lines show only the ICICI ground, fully opaque, in the darker burnt orange (about #E2703B at the top to #B44E26 at the bottom). The presenter is never visible behind it at any opacity, so it wipes in and out rather than fading; his audio continues. This replaces the 80 % overlay.
  - An odometer counter in a box gets a progress bar that fills in step with the digits and snaps full on the final value.
  - Use gold coin stacks, centred, and no real coin photos.
  - Callouts point straight at the layer or part with arrows or leader lines, never boxed labels parked around the frame.
  - Process animations and list pictures must look real: brushed copper, etched traces, a solder-mask PCB with silkscreen, vias and pads; a realistic smartphone (no logo) and a realistic airliner.
  - A number the owner made final stays on screen even if the audio says something else.
- **Owner fixes after the Ratnaveer preview render (2026-12-15, these win):**
  - The end fade is short and late: it starts about 0.25-0.3 s after the last spoken word and ends on the last frame. He finishes fully visible, the audio is never faded under words, and the last subtitle stays until the fade.
  - There is no presenter flash between sections. Hold the section until its line ends, then use one brand-panel wipe that hides the swap and any take jump cut. FULL comes back on the next line's first word.
  - CTA lines get small theme icons around his head, each on its word (save, share, people, bell for follow, bulb for insights). Use orange badges with a white ring and white icons on the light wall, never on the face or the subtitle, no logos, held with living motion.
- **Owner round-4 corrections (2026-12-15, these win):**
  - Tech/CCL overlay grounds get a zoomed-in PCB trace pattern merged at about 10-20 % opacity, drifting slowly, with small light pulses along the traces. Keep it subtle.
  - Slide-to-slide transitions are creative (peel or split into layers, a trace light-sweep wipe, a 3D flip or slice, a circuit mask), never a plain fade or zoom.
  - Counter cards come in early and the view holds long enough to read.
  - A name card appears on the spoken name.
  - CTA: a neat row of orange button chips (icon + label: Save, Share, Follow) on the blank-wall side, each on its word. No icon ring around the head.
  - On-screen numbers match the audio: the CAGR is 45.8, replacing 70.4.

### Client feedback and owner corrections (2026-12-21, Ratnaveer round 5; supersede the "premium depth/glow" boxes and the 3D gradient bars above)
- Client: "the usage of 3D visual for the actual PCB and layer demonstration was great. We can continue to use that. However, for other graph and text element, I had recommend we stick to 2D line vectors. They maintain a cleaner look compared to 3D. Use 3D to explain concept, but all graph and text element he wants in 2D."
- Why (owner): 3D entrances (flips) take time to arrive and the numbers leave too fast; flat 2D lets numbers stay on screen longer, so people read them easily. Nothing rushes off screen.
- 2D for every text and graph element: flat headings with no drop shadow; boxes, cards, pills, tags and chips in one flat fill (dark red `#932C21`, or the SHOOT orange `#ED6324`) with a clean white border, with no gradient, bevel, shine sweep, glow or deep shadow. Entrances are quick 2D slide, pop or wipe moves (at most 0.3 s), with long holds and late exits. Never use rotationX/rotationY flips on text, cards, name cards, price pills, list cards or chips. Numbers count up flat (tabular digits at a fixed width), never as a rolling odometer drum. CTA chips are flat with simple line icons, pop on their word and have no glow pulse or float-bob.
- Graphs are flat 2D line-vector bars (flat fill, white outline, no side faces, caps, gloss or glow). They still grow up from the white baseline, with flat value pills.
- Growth bars (round 6, supersedes the round-5 arrow marker): a percentage growth (CAGR) is a REAL 4th bar, the TALLEST of all (it is not drawn on the crore scale). It is in exactly the same red style as the other bars, and only its height differs (round 7: never a white or different-coloured bar). Its value is a distinct badge on top: a white badge with red type, a red ring and an up-arrow icon ("45.8% NET PROFIT CAGR"), unlike the red year pills. An arrow rises from the top of the previous bar (64) and touches the top of the CAGR bar. It always goes up and never replaces the bar.
- 3D stays for concept visuals only: the CCL sheet, the layer split transition, the copper layers, the PCB tilt and etch, coins, product images and the circuit ground.
- Cutouts keep every limb. Fast, motion-blurred hands over a colour that matches the background (the orange sofa) get lost by u2net and by sofa-colour rejection. With a locked-off camera, build a clean background plate (a per-pixel median over the frames where the person mask is absent, two passes, inpaint the never-seen pixels) and union the model alpha with the plate-difference mask near the body. Use no temporal median, which lags behind fast hands. Remove rim pixels that match the plate (sofa slivers) and drop islands under 3000 px. Check a before/after sheet of the worst gesture frames (Ratnaveer: `tools/cutout_bgdiff.py`).
- Cutout check (round 6): look at EVERY frame of the cutout window in a dense sheet (every 2nd frame, zoomed on hands, elbows, sleeves and the frame edges/corners); no arm, sleeve, shirt corner, elbow or finger may be cut. The Ratnaveer round-6 pipeline:
  1. Raw u2net per frame, with no sofa rejection (`tools/u2net_raw.py`).
  2. A union with the round-5 alpha and the plate difference (`tools/cutout_r6.py`).
  3. A clean plate rebuilt with every hole inside him excluded, so sleeve colour never leaks into it (`tools/plate_r6.py`).
  4. Only on pixels the union added: drop those that match the plate (dist < 10), bright sofa (S > 226, hue 16-32 deg), and saturated red/orange beside the thighs below y 1550; then drop islands under 3000 px (`tools/sofa_clean_r6.py`).
  Never cut by colour inside the round-4 safe alpha (it cut the shirt hem).
- Storyboard/preview sheets: uniform full-frame tiles in a regular grid with small captions on the tiles; no black filler panels or text blocks.
- Round 7, cutout: verify on full-width tiles (both sleeves and forearms in view) for every 2nd frame, never on centre crops. The orange sleeve over the orange sofa was still cut in round 6. Fix it with a per-frame colour model: a Lab histogram learned from the frame's own confident person pixels against its confident background pixels. Inside a 70 px band outside the alpha edge, in the arm zone (y 950-1560), add pixels that look like the person, never bright sofa (S > 226, hue 16-32 deg), and keep only what is attached to the body (`tools/colorkey_r7.py`). Then remove the bright sofa-top sliver at the left frame edge (`tools/sliver_r7.py`). If colour cannot separate them, use a tracked garbage matte.
- Graph bars: one style and colour for every bar; a highlighted value is set apart only by height and badge.
