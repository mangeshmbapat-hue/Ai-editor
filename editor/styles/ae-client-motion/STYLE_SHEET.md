# Style sheet: AE client motion

Slug `ae-client-motion` · family **motion graphics** · owner: After Effects Editor (`.claude/agents/after-effects-editor.md`, `/after-effects-editor`).

The owner's client makes all their videos in After Effects. This sheet records that client's style so the After Effects Editor can rebuild it. Started 2026-12-09. Everything here comes from the owner's samples (`SAMPLES.md`); anything marked *not seen yet* is learned from a sample, never guessed. **Status: 1 sample learned; the owner asked for this editor to make videos on request (2026-12-09).**

Name for this look: **look 1, AI-realistic history short.** A 30 s English VO history fact ("the first touchscreen") told with photo-real AI scenes, each scene cut on the spoken idea, with After Effects camera moves, word-by-word bold type and blur-to-text holds. The owner says the client wants **the same kind of video** (2026-12-09).

Sample 1 is 40.8 s. The story is 0–30.3 s. From 30.4 s it is the creator's own ad (a retro monitor on black playing their website, URL in green, Instagram logo). That ad is trimmed from measurement and never copied; only its *screen-replace inside a monitor* technique is learned (§6).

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
- **New pose or action** (the person touching a computer, drawing with a pen, holding a phone): the editor cannot paint a new photo-real picture itself. It writes one exact Gemini prompt per scene (photo to attach, pose, action, setting, era, light, 9:16). The owner makes the picture in Gemini and sends it back. Never present a code composite as a generated photo.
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

## What code can and cannot rebuild
- Can: every camera move, push, pan, zoom-out reveal, focus pull, blur, text animator, name tag, glow line draw, crack overlay, page peel, iris wipe, phone pop and drop, screen replace on a still or a slow-moving shot.
- Needs an AI image/video generator: realistic people doing the action, hands touching or pulling, a person drawing with a pen, gaming and scrolling clips, natural head turns.
- Hard: camera tracking on moving footage, rendered 3D models.
