# Style sheet: EarnEdits style (the client's After Effects style)

Slug `ae-client-motion` · family **motion graphics** · owner: After Effects Editor (`.claude/agents/after-effects-editor.md`, `/after-effects-editor`).

The owner's client wants reels edited like the creator **EarnEdits**, who makes everything in After Effects. When the owner says **"EarnEdits jaisa edit karo"** (or "unedits wala style"), use this sheet: it is a **bank** of looks, scenes, backgrounds, text styles and moves learned from EarnEdits reels. EarnEdits edits every reel differently, so do not copy one reel. For each line of the VO, pick creatively from the bank the scene, background, cutout treatment, text and transition that fits the words best, and keep the whole reel lively. The owner will not specify any of it (owner rule 2026-12-09). Started 2026-12-09; everything here comes from the owner's samples (`SAMPLES.md`). Never copy EarnEdits' handle, watermark, ads or end cards.

**Looks in the bank:**
- **Look 1, AI-realistic history short** (sample 1): photo-real AI scenes, dark vintage grade, touch reactions, blueprint grid text. Sections below, up to "Look 2".
- **Look 2, paper-collage money explainer** (sample 2, the owner's "best reel"): a new textured backdrop every ~1.7 s, sticker cutouts, flat-lay desks with props, bold mixed type, always-on subtitles. See "Look 2".

# Look 1: AI-realistic history short (sample 1)

## The owner's brief for this look (2026-12-09, in their words, short)
1. Theme: dark, vintage, cinematic. Bright is also fine, but keep it **realistic**.
2. Realistic AI people and hands do the action the VO says. "The first touch screen": a real-looking man touches an old screen and light spreads inside it, it "comes alive". **Anything touched reacts the way it really would.**
3. A smartphone appears in a hand and suddenly cracks. The phone is real-looking with proper lighting, time and date on the lock screen. No fake-looking props.
4. A calendar: the date changes because **a realistic hand pulls the page off**. Every calendar date change works this way.
5. A portrait (E.A. Johnson): only the head moves, very slowly, and the name comes with it.
6. "Touchscreen system": the person is shown drawing/sketching it with a pen, a machine below, the process on paper. Make these from a plain photo; the owner will not supply action photos.
7. A realistic hand touches the screen and moves; light and crack-like lines follow the finger. Use this kind of hand.
8. "Phones, games, scrolling": each word changes with a vintage effect, and each shows its own scene (phone, someone gaming, a girl scrolling with reels floating beside her). White text on the blue grid looks good.
9. The aeroplane: text first, then the plane, then zoom out to the controllers, then push in to the radar; when the radar is in focus everything behind goes blurred and dark and text comes on top.
10. A phone pops up over the text and **drops into a jeans pocket without breaking the sequence**.
11. AE camera: text comes, slides aside, the man's photo comes in; at the end of his line the whole screen blurs and new text comes.
12. A screen (TV/monitor) with video tracked inside it, text underneath.

## Measured: sample 1
- 480x864, 30 fps, 9:16 (deliver 1080x1920). Story 30.3 s, VO 2.76 words/s, loudness −14.1 LUFS.
- Cut detector: 36 "shots" at 0.2, but most are blur and zoom frames. **Scenes counted by hand: 14 in 30.3 s, one every ~2.2 s** (shortest 1.4 s, longest 5.4 s).
- Scene changes land on the VO: within ±0.15 s of the first word of the new idea ("In 1965" 2.92 → cut 2.83; "British" 4.32 → 4.33; "It used" 8.56 → 8.67; "But" 12.64 → 12.73; "It was" 16.56 → 16.57; "At the time" 20.90 → 20.93; "Decades" 24.96 → 25.27).
- Palette varies by scene; recurring: warm vintage browns #7d5147/#bf937e, dark slate #2e3a40, blueprint blue #315fa1 (lighter #717faa on the second grid), sky blue #2d8acc. Text white #f4f9ff, accent yellow-orange ~#f0a91e.

## Timeline: sample 1
| Time | VO | Picture | Motion / AE technique |
|---|---|---|---|
| 0.0–1.6 | The first touchscreen wasn't made… | AI man in a 1960s study touching an old terminal | Starts close and fast-pulls back to wide in 0.4 s (zoom-out from a punch-in). Title "THE / FIRST / TOUCHSCREEN" types per word on its word. Green electric light branches out from the fingertip across the screen from 0.6 s and keeps crawling. |
| 1.6–2.8 | …for smartphones | Hand holds a red iPhone-style phone, lock screen 9:41, green curtain | Hard cut; at 2.0 s a 0.2 s motion-blur shake and the screen is cracked (spider crack from the centre). |
| 2.8–4.3 | In 1965 | Calendar card "THE YEAR IS 1964" on a peach wall | A suited hand peels and pulls the 1964 page down (0.3 s) to reveal 1965; the page drops out of frame. Slow pull back, then the card slides left out of frame. |
| 4.3–6.2 | British engineer E.A. Johnson | AI portrait at a 1960s console | Hard cut, one blur frame (defocus pulse ~0.1 s), slow push in; head turns very slightly. Name tag: red rounded box, white bold caps "E.A JOHNSON", pops in on "Johnson" (box first, text wipes in left to right over ~0.3 s), tracks with the push. |
| 6.2–8.6 | developed an early touchscreen system | Same man drawing a "Touchscreen Interface" diagram on a big paper pad, pen moving, oscilloscope on the desk | AI video: pen moves, slow push in. |
| 8.6–12.6 | It used a transparent conductive surface… | Old terminal screen with a woven mesh, knobs | Tilt down/settle; a realistic hand enters from the bottom, a finger touches and moves, green glowing lines spread from the finger on the mesh. |
| 12.6–14.5 | But this technology wasn't designed for | Bright blueprint-blue grid, the camera tilting in 3D | White heavy condensed caps, word by word, each word slides in from the right with motion blur and lands; the line drifts with the camera. |
| 14.5–16.5 | phones, games, or scrolling | Real-looking clips: hand with an orange phone; hands gaming on a phone; girl with red hair scrolling, small reel screens floating beside her | Hard cut on each word. One lowercase white italic serif word at frame centre ("phones", "games", "scrolling"), small, soft glow. |
| 16.5–17.4 | It was built for | Sky with clouds, a plane flying up through | "IT WAS" white, "BUILT FOR" yellow-orange, word by word; plane flies in from bottom left. |
| 17.4–19.2 | air traffic controllers | Same sky becomes the window of a control room; controllers at radar consoles | One continuous zoom-out (~0.6 s, ease-out) reveals the sky was the window. Text and plane stay locked to the window layer. |
| 19.2–20.9 | radar displays more quickly | Radar screen | Push in to the radar (ease-in-out ~0.8 s); everything around goes dark and blurred, the old text fades back to ~20 % ghost; "RADAR DISPLAYS" yellow, "MORE QUICKLY" white, word by word, above the radar. Radar sweep keeps turning. |
| 20.9–23.7 | At the time nobody imagined | Lighter blueprint grid | Big white heavy caps, three lines stacked, word by word with slide and blur; then the grid and text dim to grey as a phone pops up (scale up from small + slight rotate) in front. |
| 23.7–25.3 | …would fit into everyone's pocket | Close-up of a jeans back pocket | The phone continues its fall straight into the pocket on the cut: same angle and motion, so it reads as one move (match cut on motion). |
| 25.3–26.5 | Decades later | Plain light-grey studio wall | White heavy caps "DECADES / LATER", word by word; then the camera pans right: text slides off to the top right while the man's photo slides in from the left. |
| 26.5–29.0 | the same idea would become | Old E.A. Johnson portrait, colourised, leaning on his terminal | Slow push; head barely moves. |
| 29.0–30.3 | one of the most important features of modern smartphones | Same, fully blurred | Gaussian blur over ~0.3 s; text builds in the centre: small caps line "MOST IMPORTANT FEATURES OF" word by word, then big "MODERN", then "SMARTPHONES". Out: circular iris wipe to black. |
| 30.4–40.8 | (creator ad) | Retro monitor on black | Not copied. Technique: a website screen recording tracked into a CRT monitor, camera slowly drifts, text above, URL below. |

## 1. Keyframes and easing
- Every move is eased; nothing linear except the radar sweep. Pull-backs and pushes are strong ease-out (fast start, long settle): 0.4–0.8 s.
- Every still holds with a slow push (~3–5 % over the scene). No frame is frozen.
- Arrivals use one frame of motion blur, never a bounce or overshoot.

## 2. Layers and composition
- Scenes are single photo-real frames or AI clips, with text and small graphic layers on top.
- Text is often parented to the scene (moves with the camera: plane scene, "Decades later" pan).
- Depth: background (blurred or not), subject, text, then the top layers (popping phone).

## 3. Text animation, type and colour
- **Main type:** heavy condensed grotesk all caps (Anton/Bebas-like weight but wider: closest free fonts **Archivo Black / Anton**), white #f4f9ff. Size 6–11 % of frame height for the hero word, 3–4 % for the lead-in line.
- **Accent:** yellow-orange ~#f0a91e for the key phrase ("BUILT FOR", "RADAR DISPLAYS").
- **Title on the opening scene:** chunky vintage display caps (rounded slab, cream with a slight texture), centred top.
- **Animator:** one word at a time on its spoken word (~0.05–0.1 s after the word start), each word sliding in ~0.25 s from the right or rising from below, with motion blur and an opacity ramp. Lines stack; earlier lines stay.
- **Single-word cutaways:** white italic serif, lowercase, small, centre ("phones", "games", "scrolling").
- **Name tag:** red rounded rectangle (~#e4252f), white bold caps, beside the head.
- **Out:** text dims to ~20 % ghost when a new layer takes over, or leaves with the camera.

## 4. Shape layers
- Glow lines: green branching electric light (#4ff08a-ish) crawling from a touch point. In code: SVG paths with trim-path draw and a glow filter.

## 5. Masks and mattes
- Calendar page peel (reveal under the torn page).
- Iris wipe (circle mask) to close.

## 6. Camera and depth
- 2.5D camera: big zoom-out reveal (sky → window), push-in to a screen detail, pan that swaps text for a person.
- **Focus pull:** when the camera reaches the detail, the rest is blurred and darkened (radar), or the whole frame blurs to become a text background (Johnson end).
- **Screen replace:** footage tracked into a monitor or TV screen.

- **Camera journey (owner rule 2026-12-09, the most missed thing in the Trump reel):** build related beats as one big 2.5D canvas and let the camera travel through it instead of cutting. Text fills the screen first; the camera zooms out from the text and lands on a photo; then it moves off the photo to the next thing (a plane, a screen, a map). Plan at least one such journey per 10 s of VO, and give every scene a camera move (push, pull, pan, focus pull). Too little camera movement reads as "not After Effects".

## 7. Effects
- Motion blur on every fast move; a 1–2 frame defocus pulse on some hard cuts.
- Phone crack overlay with a short shake.
- Dark vignette; warm vintage grade on 1960s scenes; clean bright grade on modern ones.

## 8. Transitions
- Mostly hard cuts on the VO word, plus a 1-frame blur.
- Match cut on motion (phone pops up → falls into pocket).
- Camera pan between text and a person.
- Circle iris wipe at the end.

## 9. Timing, music and SFX
- VO-driven, every visual on its word. Music and SFX: a soft bed under the VO; individual SFX *not measured yet* (the owner did not mention them).

## AI-made scenes
Most of this look is photo-real AI pictures with only **slight movement**. The owner does not ask for full AI video clips (2026-12-09). The studio has no image-generation API; the owner uses Gemini.
- **The owner's photos:** the owner sends plain photos (for example, a front photo of a person). A front photo can be used as it is.
- **Free stock first** (owner rule 2026-12-09): hands, machines, laptops, phones, radar screens, money, coins, props and textures come from the studio library `editor/library/stock/` or Wikimedia Commons and NASA via `studio/stock_library.py`. Use free licences only, credit every picture, and check each one by eye.
- **New pose or action that free stock cannot show** (a specific person touching a computer, drawing with a pen, holding a phone): the editor cannot paint a new photo-real picture itself. It writes one exact Gemini prompt per scene (photo to attach, pose, action, setting, era, light, 9:16). The owner makes the picture in Gemini and sends it back. Never present a code composite as a generated photo.
- **Slight movement in code**, on every picture:
  - head move: **none in code.** Three code tests (3° tilt, 16° turn, ±5° sway) were all rejected by the owner (2026-12-09). Portraits stay still with a slow push; real head motion only from a Gemini video the owner makes.
  - hand: a hand layer slides in or moves a little
  - slow push of 3–5 %
  - effects for the touched thing (glow, crack, page pull)


## Practice 1 (2026-12-09): what rebuilding 20.9–30.7 s taught
Rebuilt in code (`kit/practice-s1-end.html`, plates by `kit/make_plates.py`) and compared side by side with the sample, frame by frame, until the moves matched.
- **Word-by-word text:** Archivo Black caps; each line fitted to ~0.92 of the frame width so the block is justified (big word = wide line). Each word slides in from the right by ~1.4× its font size, scales 0.75→1, ease-out 0.28 s, with a faint 3-copy trail as motion blur; it lands 0.03–0.05 s after its word.
- **Blueprint grid:** a perspective plane (top width 0.82→0.72 of the bottom over 3 s), ~36 px cells at 1080 wide, every 4th line brighter, slow 8 % zoom with a slight turn, dark vignette.
- **Phone pop over text:** the grid and text dim to grey (#969eb2) in 0.3 s; the phone (~0.32 W wide, at ~0.40 W, 0.52 H) scales in over 0.45 s with a small overshoot and blur, then drifts and turns from −14° to +12° over 1.25 s. Use **the same phone picture** as the next shot, so the cut reads as one move.
- **Drop into the pocket:** three layers: pocket background (phone painted out), the phone, the pocket front (everything below the opening curve, as a matte). The phone scales 1.2→1, drops ~110 px and turns 6° in 0.3 s ease-out around a pivot on the pocket line, blurred at first, then a 7 px settle bounce.
- **"Decades later" is one camera move over one picture**, not two shots: the text sits on the empty wall of the portrait. The camera starts 2× zoomed on the wall, with the man's shoulder just in the bottom-left corner. It creeps for 0.85 s, then pans down-left to the full picture in ~0.36 s, accelerating. The text rides along and ends small in the top right, then fades in 0.25 s.
- **Blur to text:** the blur is fully on (~15 px at 1080, 8 % darker) ~0.3 s before the first word of the new line, so it starts ~0.35 s before that word.
- **Iris:** a black circle grows from the centre in 0.25 s and reveals the next shot inside it.


# Look 2: paper-collage money explainer (sample 2, 2026-12-09)
A 41.5 s story (English VO, Warren Buffett's cash pile), then the creator's ad from 41.5 s (not copied). The owner calls this EarnEdits' best reel: learn every frame.

## Measured
- 480x864, 30 fps, 9:16. VO 2.8 words/s, loudness −14 LUFS.
- **Scenes counted by hand: ~25 in 41.5 s, one every ~1.7 s** (the detector's 13 cuts per 10 s counts number flips and swings). Every scene is a different backdrop; nothing repeats except the dark porthole move.
- Cut on the first word of the new idea, within ±0.1 s.
- **Always-on subtitles** (unlike look 1): the spoken phrase in small white semibold sans on a dark translucent rounded box, centred at ~0.75 H, ~3–4 % of H, changing phrase by phrase. They sit on top of everything.
- Colours: poster red #d11316, deep red #872429, warm yellow #f9b90f, blue paper #2b57c6 / #24459b, Greek blue #07336e, mat green #465e35, black chalk #212121, cream card #f6edde.

## Timeline
| Time | VO | Scene and background | Moves |
|---|---|---|---|
| 0.0–1.1 | Warren Buffett has | Flat-lay desk on grid paper (dollar bills, notebooks, a blue card) with a tablet showing a big-head caricature of him on green grass, speech bubble | Slow push into the tablet |
| 1.1–3.9 | $381 billion in | His **sticker cutout** (thick white border, big head) on white; then **red-and-white wavy op-art rings grow out from behind him** to fill the frame (0.1–0.3 s), slowly breathing | Cutout pops in; head moves a little; "300" in black heavy type on a torn white paper label below; on "381" a **red sticker "81" slaps over "00"** (0.15 s, slight overshoot and tilt); "billion dollars" **writes on in yellow handwriting** across the top (~0.5 s) |
| 3.9–5.2 | cash | **Cash fan wipe**: a fan of B&W $100 bills sweeps in rotating from the right and fills the frame, holds turning slowly | Out: bills fly out, a single bill slides diagonally across, revealing the next scene |
| 5.2–8.6 | That's more money than the whole country of Greece makes | **Greek flag flat-lay**: the flag as tablecloth, pens laid as a frame round the centre, coins, an olive bowl, a Greek stamp, props in the corners | Words stack word by word in the centre in heavy white distressed caps (THEN THE / WHOLE / COUNTRY / OF / GREECE); on "Greece makes" a **white paper card with a 3D blue relief map of Greece** slides in from the left, tilted ~−8° → −4°, and lands over the text (~0.4 s). The map is in **blue because blue is Greece's colour** |
| 8.6–10.3 | But he's not spending it | Real photo of him smiling, holding a $1 bill, dark brick-library wall | Yellow heavy caps BUT HE IS NOT / SPENDING IT, word by word, sliding in at the bottom |
| 10.3–11.0 | For nearly | Counter: "one / 1" on red, "two / 2" on grey, "three / 3" on black, a hard cut per beat | Word above with red rules, huge numeral, small tally 1-2-3 at the right, square grid at the left filling up |
| 11.0–12.0 | three years | White | Slot-machine digits roll to a big red "3" between black and grey digits; THREE YEARS below |
| 12.0–13.1 | he's been selling | **3D paper studio**: blue backdrop, potted plants, his full-body cutout standing, **gold coins floating** near and far (near ones blurred) | Coins drift (parallax); HE'S BEEN / SELLING word by word over him |
| 13.1–15.3 | even as the S&P 500 | Same blue set; a **chalkboard on a string swings in on a nail** | Pendulum swing settles (about −12° → +6° → −3° → 0 over ~0.7 s); S&P 500 appears letter by letter |
| 15.3–17.6 | went up 80% | **Porthole push**: a dark tube ring sweeps in from the right; the camera pushes through it and the board is now seen inside a round dark porthole | WENT UP fades in word by word; red "80" then "%" pop in with a red 3D edge |
| 17.6–20.5 | So while everyone else is buying, he's waiting | Green cutting-mat desk (clock, keyboard, folder, pen) | **Real hands slide and deal bills** in stop-motion steps; on "waiting" one hand rests flat on the money |
| 20.5–22.6 | Why? Because he's done this before | Porthole push again into the hand on the bill | A **red tag "WHY"** (yellow text, black edge) sits on the palm and stays; BECAUSE HE'S DONE / THIS BEFORE word by word |
| 22.6–25.4 | In 1999 and 2007 | Grainy blue paper | Classic serif: "In" / "And" in white, years in pink serif on dark green boxes, word by word, gentle float |
| 25.4–26.0 | he waited | Maroon damask wall, his portrait in a gold frame | HE (grey) → WAITED (white) at the bottom |
| 26.0–27.0 | then bought big | Fast **zoom out**: the frame is inside a ring of $100 bills | Square pixel type in black boxes: THEN, BOUGHT, then a huge BIG |
| 27.0–29.5 | when prices crashed. And now, the market | Black chalk texture | Square pixel type, each word fading grey → white; CRASHED in red; & NOW THE / MARKET with a red underline |
| 29.5–31.8 | is at 230% | Green grid paper | **Pixel number tiles** (white tiles, red edge) build digit by digit 2 → 20 → 200; the middle tile hops and flips 0 → 3 = 230; PERCENT types on below |
| 31.8–33.1 | of the US economy | Same | A **postage stamp "US"** (stars, serrated edge) slides in tilted from the bottom left, and a politician's **head cutout peeks** from behind it |
| 33.1–35.0 | That's very high | Red gradient | Yellow heavy caps THAT'S / VERY / HIGH, each line bigger, word by word |
| 35.0–36.4 | So he's sitting on cash | His photo on blue | **The top of his head lifts like a lid, revealing a pile of gold coins inside**; yellow caps BUT HE'S / SITTING / ON CASH |
| 36.4–37.1 | waiting | Black | WAITING in red heavy caps, wiped on letter by letter |
| 37.1–40.0 | The real question is, do prices fall first | Wooden desk flat-lay: clipboard with white paper, headphones, tins | Black marker handwriting writes on word by word; on "do prices fall" **two hands rise from the bottom, palms up**, and **coins fall and bounce** from the top |
| 40.0–41.5 | or does he start buying? | Same | A **yellow card slides up** over the clipboard; OR DOES HE / START / BUYING in white heavy caps, BUYING fading in |

## Rules for look 2
- **A new backdrop for every idea**, chosen for its meaning: money → bills, a desk with cash or cash fans; a country → its flag as a flat-lay and its map; time → a counter; a market → a chalkboard; danger → red; waiting → black.
- **Flat-lays**, seen from straight above: a textured surface (grid paper, cutting mat, wood, a flag) with real props round the edges (pens, coins, clocks, keyboards, folders, headphones, stamps, food) framing an empty centre for the text. Props drift slightly.
- **Cutouts** get a thick white sticker border. Backgrounds can grow **from behind** a cutout (op-art rings). Collage gags are welcome (a head that opens to show coins, a head peeking from behind a stamp).
- **Maps** come printed on a white paper card that slides in, as a 3D relief in the country's main colour (Greece blue).
- **Type changes with the scene**, never one font for the whole reel: heavy white caps (distressed on textures), yellow heavy caps on red or dark, classic serif with coloured boxes, square pixel type, black marker handwriting, yellow script. Words come one by one on their spoken word.
- **Numbers are built**: stickers slapped over digits, digit tiles that flip, slot-machine rolls, counters that change the background per beat.
- **Transitions**: mostly hard cuts with no effect (the owner noted this). Special ones: push into a screen, cash fan wipe, dark porthole push, fast zoom out to reveal a ring of objects.
- **Everything keeps moving**: floating coins, a breathing background, drifting props, slow pushes.
- **Hands**: real hand cutouts that move in stop-motion steps (dealing bills, resting, rising palms up). Moving a hand picture in steps works in code; the hand pictures come from free stock (Commons), the owner or Gemini.

## Practice 2 (2026-12-09): what rebuilding sample 2, 0–5.6 s taught
Rebuilt in code (`kit/practice-s2-opening.html`) and matched side by side with the original.
- **Op-art rings follow the cutout's own outline.** They are bands of the distance from the cutout's edge (band ~78 px at 1080), with a slow big wobble, red #ac1420 and cream #ece8e1. Each band has a dark shadow on its inner edge, so the rings read as stacked cut paper. They grow out from the cutout in ~0.3 s, keep drifting outward slowly and breathe ±2 %.
- **After the reveal the camera pushes in ~26 % in 0.5 s** (ease-out), then keeps creeping. The cutout fills about 40 % of the frame height.
- **Number label:** torn white paper strip under the feet (~0.74 H before the push), black Archivo Black digits. The subtitle box overlaps its top edge. The red sticker with white digits lands over the changed digits: scale 1.5→1, rotation −10°→−3°, 0.16 s with overshoot.
- **Handwriting:** yellow script (Caveat SemiBold, ~185 px, slight −2° tilt) about 0.95 of the frame wide at ~0.23 H. It writes left to right in 0.35 s.
- **Cash fan wipe:** in from the top right, turned ~40°, scaling 1.25→1.06, in 0.22 s; it holds with a slow 3° turn. It leaves on a **hard cut** to the next scene, where one big bill flies across from the left to the bottom right in 0.35 s.
- **Subtitle box:** Inter SemiBold ~46 px, white on rgba(38,38,40,.78), radius 10, at 0.755 H.
- Sticker cutouts here have a red border (sample 2); a white border is also used. Match the border colour to the scene.

## Move library
| Move | Seen in | Duration | Values | Easing | Notes |
|---|---|---|---|---|---|
| Punch-out reveal | s1 0.0 | 0.4 s | scale 1.6 → 1.0 | strong ease-out | opening scene |
| Touch light-up | s1 0.6, 10.5 | from touch, keeps crawling | green branching lines from the touch point | — | the touched thing reacts |
| Phone crack | s1 2.0 | 0.2 s | shake + motion blur, cracked screen after | — | on the word |
| Calendar page pull | s1 3.0 | 0.3 s | a hand pulls the old page down; it falls out | ease-in | every date change |
| Name tag | s1 5.6 | 0.3 s | red box pops, text wipes in left→right | ease-out | tracks with the push |
| Portrait hold | s1 4.3, 26.5 | whole scene | still picture, slow push ~4 % (the sample's head sway is AI video) | ease-out | no code head motion |
| Word-by-word slide | s1 12.7, 16.6, 21.0, 25.3, 29.0 | 0.25 s per word | slide in from the right + blur + fade | ease-out | stays stacked |
| Italic cutaway word | s1 14.5–16.5 | the word's length | small white italic serif, centre | fade | one per cut |
| Zoom-out reveal | s1 17.4 | 0.6 s | sky → control room window | ease-out | text locked to the sky |
| Push-in + focus pull | s1 19.2 | 0.8 s | push to the radar, rest blurred + darkened | ease-in-out | old text to 20 % ghost |
| Pop-up → pocket drop | s1 22.8–23.7 | 0.9 s | scale-up pop, then a fall that continues across the cut | ease-in on the fall | match cut |
| Camera over one picture | s1 25.3–26.5 | 0.85 s creep + 0.36 s pan | start 2× on the wall with the text, end on the full picture; the text rides along | ease-out creep, accelerating pan | `kit/practice-s1-end.html` camDecades |
| Blur to text | s1 29.0 | 0.3 s | whole frame blur ~20 px, text builds on top | ease-out | end of a line |
| Iris reveal | s1 30.3 | 0.25 s | a circle grows from the centre showing the next shot | linear | end |
| Screen replace | s1 30.4 (ad) | — | video tracked into a monitor screen | — | technique only |
| Sticker number slap | s2 2.0 | 0.15 s | a red sticker digit group lands over the old digits, scale 1.3→1, ~5° tilt | overshoot | numbers |
| Background grows behind a cutout | s2 1.2 | 0.3 s | op-art rings scale up from the cutout outward, then breathe ±2 % | ease-out | openings |
| Handwriting write-on | s2 3.4, 37.2 | ~0.5 s per phrase | stroke reveal, yellow script or black marker | linear | |
| Cash fan wipe | s2 3.9–5.2 | 0.2 s in, 0.3 s out | B&W bill fan rotates in and fills the frame; bills fly out to reveal the next scene | ease-out / ease-in | money |
| Map card slide | s2 7.5 | 0.4 s | white card with the relief map in the country's colour, from the left, −8°→−4° | ease-out | countries |
| Background-per-beat counter | s2 10.3 | one beat each | red → grey → black backgrounds, numeral 1/2/3 | hard cuts | counts |
| Slot-machine digits | s2 11.0 | 0.3 s | digits roll vertically and land | ease-out | |
| Pendulum sign swing | s2 13.1 | 0.7 s | −12° → +6° → −3° → 0 around a nail | damped | boards and signs |
| Porthole push | s2 15.3, 20.5 | 0.35 s | a dark tube ring sweeps in, the camera pushes through, the next shot sits inside a round vignette | ease-in-out | emphasis |
| Stop-motion hands | s2 17.6 | 3–4 steps a second | hand cutouts move bills in held steps | hold frames | desks |
| Tag on an object | s2 20.6 | 0.1 s pop | red tag with yellow word, sticks to the object | pop | questions |
| Pixel digit tiles | s2 29.5 | 0.1 s per tile | white tiles, red edge; one tile hops and flips to change a digit | pop | big numbers |
| Stamp + peeking head | s2 31.8 | 0.4 s | serrated stamp slides in tilted; a head cutout peeks from behind | ease-out | countries, people |
| Head lid gag | s2 35.3 | 0.5 s | the top of the head cutout lifts and tilts; a pile of coins shows inside | ease-out | "sitting on cash" style lines |
| Rising hands + falling coins | s2 38.4 | 0.4 s, then bounce | hand cutouts rise from the bottom; coins fall with a bounce | gravity | questions about money |
| Card slide-up | s2 40.0 | 0.3 s | a yellow card slides up over the scene with the closing question | ease-out | endings |


## What code can and cannot rebuild
- Can: every camera move, push, pan, zoom-out reveal, focus pull, blur, text animator, name tag, glow line draw, crack overlay, page peel, iris wipe, phone pop and drop, screen replace on a still or a slow-moving shot.
- Needs an AI image/video generator: realistic people doing the action, hands touching or pulling, a person drawing with a pen, gaming and scrolling clips, natural head turns.
- Hard: camera tracking on moving footage, rendered 3D models.


# House rules from the first client reel (Trump reel, 2026-12-09)
The owner corrected the first EarnEdits job and then praised it. These hold for every EarnEdits job:
- Spread every photo the owner gives across the reel, each one in a different treatment. Never repeat the same treatment, and never crop the person out of a given photo.
- Nothing overlaps anything. No text or effect sits over a face, another text or a photo. When text would hit a face, move the photo up or make it bigger.
- Every cutout stands on the frame edge or on a surface. Never let one float in the air.
- Every background has something going on. Behind a TV personality: an aura (the person's big photo faded, turning studio beams, bokeh). Behind a plain colour: the person's photo faded in duotone. Behind a colour cutout: a big black-and-white photo. Never use a plain black background for years or questions; use a themed one (election navy with stars and stripes, a grey faded flag, Greek blue with drifting question marks).
- Cash is the EarnEdits cash fan: many single B&W $100 bills on one pivot sweep in together, fill the frame, hold turning slowly, then a hard cut and one bill flies across. Money on a desk is single-note cutouts. Never use a pile photo.
- Show viral or social moments on a real hand holding a phone. Notifications from WhatsApp, X, Instagram, YouTube, Facebook and Telegram pour in fast, each one saying the name, and a badge counts up.
- "Worldwide" gets a real spinning Earth icon. A world-impact ending shows the whole world map: it grows from small, then red rays with arrowheads go out from the country, with pins and a few tags that never touch. The camera does not pan across the map.
- The owner's show image (for example a TV show title card) goes inside the TV.
- Each element lands on its VO word and holds steady to be read. Nothing rushes.
- Before the final render, send a rough low-MB preview MP4 (540x960): no zip and no final.
