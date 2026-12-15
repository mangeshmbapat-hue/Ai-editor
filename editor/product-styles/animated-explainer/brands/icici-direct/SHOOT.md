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
  - Render at the footage's real frame rate with no pulldown. 25 fps footage is conformed or resampled once, with frame blending if needed, never with repeated frames during the move.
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

**Steps:**
1. Job folder `projects/icici-direct-<slug>/edit/`. Save the owner's words in `BRIEF.md`, then `python3 -m aifilm.editor ingest <edit> <footage...>`. Lock the script in `script/SCRIPT.md`.
2. **Select and assemble the talk track.** Pick the takes and trim fluffs with `transcribe` (Whisper large-v3-turbo is cached on this machine) to get a single presenter clip `raw/presenter.mp4`. Its audio is the VO.
   - A simple trim or concat runs with FFmpeg. A multi-take edit can use Mann's EDL (`validate` / `render`), which needs Mann's own approval gate, or a plain FFmpeg concat recorded in `BRIEF.md`.
3. **Word times.** Use `python3 studio/align_script.py raw/presenter.wav script/SCRIPT.md words.json` against the locked script (offline), or `transcribe` → `words.json`.
4. **Face track.**

   ```
   python3 -c "from aifilm.editor import reframe; reframe.track('<edit>', 'raw/presenter.mp4')"
   ```

   This gives the face centre and size every 0.25 s (OpenCV Haar, cached in `<edit>/analysis/`). Turn it into the chin line and the FULL subtitle y per chunk.
5. **Beat plan.** One row per line: mode, the animation and its keyword times, subtitle chunks (2-3 words), emphasis pills, the transitions. Show it with the storyboard.
6. **Page** `anim/<name>/index.html`, built as the Animation Editor does: GSAP, one paused `window.__timelines.main`, `window.DUR`, `window.READY`.
   - The presenter is a `<video>` (H.264 or VP9, muted, `preload="auto"`) inside the clip window, with the three layers above.
   - All times come from `words.json`.
7. **Checks.** `overlap.cjs` at 0.1 s, the face/subtitle check, a transition scan, and a 4 fps draft you look through yourself, checking every split move frame by frame for smoothness.
8. **Storyboard gate.** Run `anim-storyboard <edit> --name <name>`, send the frames and **stop**. Record the owner's exact words with `anim-approve`. Any change needs a new approval.
9. **Sound and render.**
   - Make the mix: presenter audio from the footage, plus an optional soft bed 14-18 LU under (only if the owner wants one; the sample's bed is unconfirmed).
   - `anim-render <edit> --name <name> --audio raw/mix.wav`, aiming for −14 LUFS and −1 dBTP.
   - Compare with the storyboard and deliver the **MP4 only**.

## What our code supports today (checked 2026-12-15)
**Works now**
- Transcription and word times: `transcribe` (Whisper large-v3-turbo and small are cached locally) and `studio/align_script.py`.
- Face track: `reframe.track()` (OpenCV 4.10 Haar). On this sample it found a face in 64 % of the 0.25 s samples (the misses are mostly ANIM scenes).
- The hand-built GSAP page pipeline, `anim-storyboard` / `anim-approve` / `anim-render` with the approval fingerprint, and `overlap.cjs`.
- Audio: `anim-render --audio` muxes a WAV and brings it to −14 LUFS.
- Video in the page's browser: the local Playwright Chromium decodes and seeks both H.264 MP4 and VP9 WebM in a `<video>` element. Tested 2026-12-15 on a 3 s clip of this sample: both loaded, and a seek took ≈ 55-57 ms.
- Mann's FFmpeg engine: EDL cuts, simple zoom ramps, picture-in-picture inserts, full-frame overlays and ASS subtitles. It cannot animate a split push or a moving clip window.

**Missing (needs building before the first SHOOT render)**
1. **Video frame sync in `aifilm/editor/anim/render.cjs`.** It seeks only the GSAP timeline and screenshots. It does not set the `<video>` time for each frame or wait for `seeked` and the decoded frame, so footage would play at the wrong frame or freeze. This needs a small per-frame hook, used by both the `--stills` storyboard and the full render: set `currentTime` from the timeline for every `video[data-start]`, then await `seeked`. Footage must be encoded with short GOPs or all-intra so seeks are frame-exact.
2. **Render speed.** About 60 ms per seek plus a screenshot is fine (a 90 s video is ≈ 2,700 frames), but it is not measured at 1080x1920.
3. **Face-aware subtitle placement and a face/subtitle overlap check.** The face track exists, but nothing turns it into subtitle y positions or tests subtitle vs face. `overlap.cjs` does not know about `<video>` content.
4. **25 → 30 fps conform without judder.** Not wrapped in a tool. An FFmpeg `minterpolate`/`framerate` conform works but is untested here.
5. **Fingerprint size.** `anim_fingerprint` hashes every file under `anim/<name>/`. Large footage there works but is slow. Referencing `raw/` footage by hash would be better.
6. **Multi-take selection.** There is no SHOOT-specific tool to choose takes. Mann's EDL can do it but carries its own gate.

**Risks**
- The owner's footage codec or frame rate (phone HEVC, 25 fps, VFR) needs a conform to constant 30 fps H.264 first.
- Haar misses side faces. Use a manual face box per shot where the track is missing.
- Lip-sync drift if the conform changes duration. Keep the audio from the same conformed file.
- The subtitle colour `#B45C32` comes from thin strokes in a 480p WhatsApp copy. Confirm it with a full-resolution client file if one comes.

## Open question for the owner
- **Palette for SHOOT animations.**
  - The client shoot uses orange boxes `#ED6324` with white borders, white chart scenes and deep-orange text.
  - Our ANIMATION format uses dark red `#932C21` boxes, white text and the orange gradient.
  - Recommendation: follow the shoot sample's palette inside SHOOT videos. It matches the presenter's orange set and the client's own shoot look, and every format-independent owner rule still applies. Until she answers, the sample palette is the default for SHOOT only.

## Not seen yet (SHOOT)
- A full-resolution client master (exact subtitle orange and font weight).
- A split with the presenter in the upper half, or a ratio other than 50/50.
- A presenter shot in 16:9 or on location; two presenters; a green screen.
- Charts inside the split (the sample's charts are all full-screen ANIM).
- Music and SFX choices clearly audible under a presenter.
