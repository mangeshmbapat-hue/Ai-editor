# Style sheet: Political song (BJP / Modi rap edit)

Status: **learned**. The Measured section is from FFmpeg. Every other section is the Political Song Editor's observation from the frames of the owner's sample 1 (79 s, 9:16), measured at 2 fps and 10 fps plus full-resolution key frames, on 2026-12-10. Beat and onset numbers are from librosa on the sample's audio.

**Two looks.** This sheet holds two separate looks; never mix them in one video.
- **Look A: vintage B&W rap** (sample 1, 9:16): every section from "Measured" to "Do / don't" below.
- **Look B: red pop-poster** (sample 2, 16:9, 2026-12-11): the section "Look B" near the end. **The owner's next song is made exactly in Look B** (owner, 2026-12-11). After that, use the look the owner names; if the owner names none, ask.

## Measured (Look A, sample 1)

- Source: 79.0s, 720x1280, 30.0 fps, aspect 9:16
- Shots: 107 · shot length mean 0.74s, median 0.3s, range 0.07–9.2s
- Cuts per 10 s: 13.42 overall; per 10 s window: 3 13 18 8 5 9 13 37
- Hook: first cut at 0.067s · shots under 1 s: 80 · shots over 4 s: 1
- Palette: #070505 (23%), #2a201e (17%), #8c6f60 (16%), #e9e4df (16%), #5c3b37 (16%), #bea592 (12%)
- Luma mean 93.9 · saturation mean 0.23 · warmth (R−B) mean 22.65
- Loudness: -12.99 LUFS, true peak 0.04 dBTP, LRA 4.6
- Silences over 0.7 s: 0

## Targets for an edit in this style (machine-readable copy in style.json)

- Average shot 0.74s, cuts per 10 s 13.42, first cut by 0.067s
- Starting grade preset `teal-orange` (check against the frames; adjust or build a LUT)

- Starting grade: do **not** use one preset for the whole song. Use the three colour worlds below, switched per section.
- Tempo of the sample song: **136 BPM** (one beat = 0.44 s). Of 106 cuts, 65 land within 60 ms of an audio onset (a kick, snare or rap syllable) and 44 land within 80 ms of the beat grid. **Rule: cut on a hit or a sung syllable, never between them.**

## What the owner asked to be noticed (2026-12-10)
The owner's brief for this editor, in their words: every Modi photo is treated 3–4 different ways; sometimes a whole background is built inside one frame; sometimes a small face, sometimes a big face, a red face, a black-and-white face, many faces; a running video is split into 2 parts; close-ups; text arrives as the song goes; when he walks, squares sit on different parts of his body (hand, foot, face); a vintage overlay goes over everything. Note every layer: the overlay, the clip, the boxes, where and how text is written, how many collages, which text comes when, and the colour theme. All four of those are answered below.

## Layer stack (bottom to top), used in every section
1. **Ground:** one of black (#070505), white or cream canvas or paper texture (#ECEBEB to #F6E9C1, fine woven grain), crimson velvet or grunge (#610015 to #860016), saffron paint wash (#FC6602 to #FD8405), or warm yellow watercolour (#F6E9C1 with #FCB25E blooms).
2. **Background picture, optional:** a huge, faded, blown-up close-up of Modi's face or turban, B&W or red, at about 40–60 % opacity, behind the main subject (69–71 s, 20 s).
3. **Main clip or photo:** the owner's footage, in one of the treatments in the "Photo treatments" section below. It is full frame, a window with black bars (12–17 s: the picture fills about 80 % of the height and 64 px bars sit top and bottom at 720×1280), a centred card (white or canvas ground around it, 43–59 s), or a tilted photo card with a white grunge frame (38 s, 67 s).
4. **Cutout:** Modi or a crowd member cut out and standing on the bottom edge, in colour over a B&W background, or as a solid black silhouette (60 s).
5. **HUD layer, only in the tracking section:** thin white boxes, dashed circle arcs and small coordinate labels.
6. **Text** (see the typography section below). Text sometimes sits *behind* the cutout (layer 3.5): Modi's arm or turban crosses the letters (60.5 s, 69.2 s).
7. **Vintage overlay, always on:** film grain, dust, scratches and hair, plus red-orange light leaks that sweep vertically along the left or right edge (#B45C3A to #FF5A1F, screen blend, about 0.5–1 s per sweep). It is strongest in the dark sections and lighter on the white sections, but grain is never off. In the outro it adds film burn and frame-edge flicker.

## Hook and structure (sample 1, 79 s)
| Time | Section | Ground and colour world | Picture | Text |
|---|---|---|---|---|
| 0.0–7.4 | Intro, held on the beat build | dark | B&W stage: a small Modi at a white podium, the back of a huge B&W crowd filling the bottom third; red leaks sweep across | none (7.4 s of tension) |
| 7.4–9.2 | Chorus 1 | dark | same stage; a fan raises a hand in the foreground silhouette at 8.0 | **MODI / KAHI NAHI / JAAYEGA**, white, built line by line |
| 9.2–12.4 | Face close-ups | dark + red | extreme close-ups of eyes and face: halftone B&W, red duotone, half-black split; 0.3–0.5 s each | none |
| 12.4–17.0 | Tracking boxes | dark B&W window | walking and temple footage, white boxes on head, feet and hands, insets, dashed arcs | none |
| 17.0–19.4 | Chorus 2 | daylight colour (ghat and boat) | Modi on a boat, Howrah bridge | **MODI** orange + **KAHI NAHI** charcoal, carried by a film strip; **JAAYEGA** orange |
| 19.4–21.0 | Collage | cream paper + red blocks | big B&W portrait + small colour cutout at the bottom | none |
| 21.0–23.0 | Archive | sepia, faded colour | old photos of young Modi, 0.5 s each | none |
| 23.0–28.9 | Verse to the opponent | crimson, then grey grunge | the opponent's footage tinted red in a middle band; B&W cutout | white then pink lines: "Tumhara hi manch tha / tumhara hi khel tha / PAR SACH KE AAGE TUMHARA DAAV BHI FAIL THA / SAAMNE KHADE HOKE AANKHEIN JHUKA LO / KAAN KHOL KAR SUN LO" |
| 29.0–32.4 | Chorus 3 (hero) | B&W with one colour | India Gate walk: everything B&W except the saffron turban (selective colour); light rays behind the title | **MODI** maroon-black with a white stroke, glitch in |
| 32.4–35.0 | Chorus 4 | dark red crowd | colour cutout of Modi seated, clapping | **MODI** outline only + "kahin nahi jayega!" |
| 35.0–40.5 | Verse | B&W, dark book texture, colour, saffron | walk-outs, the lion-cub photo, a crowd card | "TUMNE SOCHA JHUKA DOGE / par SHER nahi jhukta / JANTA KA JO SAATH HAI WOH KABHI NAHI RUKTA!" |
| 40.0–49.0 | Verse (people) | white canvas + black band sections | split band of video, jets, a centred video card fading into white | "Tum gaali pe gaali do / woh kaam dikhata hai / Sapnon ke Bharat ko woh aage badhata hai! / Jan-jan ne yeh maan liya / har man ne yeh jaan liya / Desh ne yeh thaan liya" |
| 49.0–53.0 | Chorus 5 | white canvas | B&W Modi at the mic rises from the bottom after a 3D whip | **MODI** orange + **KAHI NAHI** black; "danke ki chot pe / seena thok ke / kehta hai" |
| 53.5–60.0 | Verse (work) | pure white | centred colour video cards | black + orange couplets: "Yeh sevak chaubees ghante dil mein rehta hai! / Sir utha ke dekh lo / jhukne wala zamaana gaya / Yeh Modi ka Bharat hai" |
| 60.0–71.5 | Final choruses, back to back | yellow watercolour, then face close-ups, black, red, black, B&W, saffron | silhouette, split faces, picture-in-text, tilted cards, colour cutout in front of the title | the chorus 4 times in 4 new looks, "KAAN KHOL KAR SUNO", "YEH DESH MODI KA HAI" |
| 71.5–79.0 | Outro frenzy | B&W, negative, red | 37 cuts in 10 s: halftone faces, a white negative flash, typewriter documents, an ink brush X over a portrait, sliding photo strips, film burn, fade to black | none |

**Structure rules**
- Open on one held, wide, dark, B&W establishing shot (5–8 s) while the beat builds. The first text is the chorus title on the drop.
- **Every return of the chorus gets a brand-new look.** The sample shows the same line ("Modi kahin nahi jayega") 9 times in 9 different ground, colour and type treatments. Never repeat one.
- Verse lines that attack the opponent go into the crimson world; verse lines about the people and the work go into the white or saffron world; the chorus and hero moments go into the dark B&W world with red leaks.
- The pace follows the song: slow in the intro (3 cuts per 10 s), fast in the face and tracking runs (13–18 per 10 s), calmer in verses where lyrics must be read (5–9 per 10 s), and a frenzy at the end (37 per 10 s).

## Cutting
- Hard cuts on the beat or the syllable; 80 of 107 shots are under 1 s, median 0.3 s.
- Face close-up runs: 0.3–0.5 s per face, each in a different treatment.
- Text-carrying shots hold until the line is fully sung and readable (1.5–3 s).
- Flash frames: a single inverted (negative) frame or a white blow-out frame as a hit, 1–2 frames (72.5 s).
- There are no jump cuts or J/L cuts; the song is the only audio.

## Camera and framing
- **Close-up and face crop:** crop the owner's clip to the eyes or face, 2–4× the original framing, and hold it still or with a slow push of about 3 % over the shot. Pick the eyes for the first one.
- **Face freeze with movement (owner's ask):** freeze one frame of the clip, then move the frozen still: a slow push (100→108 % over the shot), a drift of 20–40 px, or a 1–2 frame shake on the beat hit. Add a treatment (halftone, red duotone). The sample's close-up run (9.2–12.4 s) and the silhouette (60 s) are stills with motion this way. Code moves the whole frozen frame only; it never warps the face or fakes head motion.
- Wide hero shots (India Gate walk, crowd) stay wide; the camera does not move in them.
- Cutouts stand on the bottom edge of the frame.

## Photo treatments (one photo, 3–4 different ways)
Seen in sample 1. Use a different one each time a photo or clip of Modi appears; never the same treatment twice in a row.
1. **Halftone B&W close-up:** coarse dot screen (about 4–6 px cells at 720 w), high contrast (9.2 s, 12.0 s, 62 s).
2. **Red or orange duotone:** shadows near black, highlights #FF5A1F to #E9A08A, with a halftone (11.5 s, 63 s).
3. **Sepia or faded archive:** warm, low contrast, slight fade (21–23 s, 62 s).
4. **Selective colour:** the whole frame B&W except the saffron, turban or jacket (29–32 s, 33 s).
5. **Black silhouette** on watercolour paper, with the title behind his raised arm (60 s).
6. **Negative or inverted flash** for one or two frames, or held on a card (67 s, 72.5 s).
7. **Colour cutout over a B&W or red background**, standing on the bottom edge (33 s, 69 s).
8. **Big faded face behind, small cutout in front** ("small face, big face"), or two sizes of the same person in one collage (20 s, 69–70 s).
9. **Collage:** cream torn paper, 2–3 red torn rectangles (#B02A1E), a big B&W portrait, a second small cutout at the bottom, ink stains and a thin circle line (19.4–21 s).
10. **Tilted photo card:** rotated 3–6°, with a thick white grunge or glitter border, on saffron or black (38 s, 67 s).
11. **Picture inside the letters:** the title's letters filled with a photo, on black (64 s).
12. **Ink brush X:** a black paint stroke crossing a halftone portrait (74 s).
13. **Split frame:** the frame divided in 2 by a vertical seam; one side is one treatment and the other a second offset copy or another face, with a red band on the seam (10.5 s, 62.5 s). Also a horizontal band: video only in a middle strip on black, with a lyric band over it (41–43 s).
14. **Ghost double:** two offsets of the same face at about 50 % opacity (12.5 s).
- **Many faces:** the owner asked for "dher saare face". Sample 1 shows at most 2–3 faces in one frame (collage, ghost double). A grid or wall of many faces is *not seen yet*; ask for a sample before building it.

## Motion graphics: tracking boxes (12.4–17 s)
- B&W footage of Modi walking or praying, in a window with black bars.
- A thin white square box (2 px at 720 w, no fill) sits on one body part: head, then feet, then hand or face. It **jumps** to a new part every 0.3–0.6 s on the beat, and follows the part as he moves.
- Some boxes show an **inset**: the area inside the box, zoomed 2×, as a second white-framed window beside it (12.7 s, 13.4 s, 15.5 s).
- Thin dashed circle arcs (1 px, white, about 40 % opacity) sweep around the subject; tiny white monospaced coordinate labels sit at the box corners ("x: 694 y: 120", about 9 px).
- White corner brackets (L shapes) frame a photo card dropped into the shot (16.5 s).

## Typography and captions
**Font:** one family everywhere: a **heavy rounded old-style serif** in the Cooper Black kind (soft ball serifs, fat strokes). The chorus is in CAPS; verse lines are in Sentence case or lowercase. Free stand-in for code: **Fraunces Black with SOFT 100** (OFL), or **Cooper Black** only if the owner has a licence. Hindi in Devanagari is *not seen yet* (the owner says lines will be Hindi or Roman by song); proposed until a sample: a heavy rounded Devanagari such as **Yatra One** or **Rozha One** (OFL), to be confirmed.

**Size and layout (720×1280):**
- Chorus: **MODI** about 75–90 % of the frame width (cap height about 90–110 px); KAHI NAHI about 60 % of that size; JAAYEGA as wide as MODI on its own line. Stacked and centred, in the top third or the top half, never over the face.
- Verse: 2 lines, 30–45 px, centred top (over a video card or band) or centred middle on an empty ground.
- Lyric band: small lowercase, about 22 px, white on a full-width saffron band (#FE6300) 44 px tall in the middle of the frame (41–43 s).

**Colour (sampled hex):**
| Role | Colour |
|---|---|
| Chorus on dark | white #FFFFFF with a soft black drop shadow (about 6 px blur, 40 %) |
| Chorus on daylight or white | saffron orange #FF5A1F / #FF6A13 for **MODI**, charcoal #2C2624 or black for the rest |
| Chorus on cream or yellow | deep maroon #480607 |
| Hero chorus on B&W | maroon-black #190B0C fill + white outline stroke (about 4–6 px) + glow rays behind |
| Outline chorus | no fill, white stroke about 4 px (34 s) |
| Opponent verses on crimson | white, then candy pink #FFDAFC with a pink glow (#C364AA), or pink #FEA29F on red #9C0000 |
| Couplet on white | first line saffron #E2541A to #FF6A13, second line black #111 (or the reverse) |
| Verse on canvas | red #DD1D25 with a halftone or worn texture inside the letters (40 s) |
| Verse on grunge | maroon #5A0A14 + black |
| Key word | **SHER** in cream #F2E6C8 with a dark shadow, much bigger than its neighbours "par" and "nahi jhukta" |

**Stroke:** most text has no stroke. Use a thin white stroke (2–3 px) only where orange or dark text sits over a busy photo (18.5 s), a thick white stroke on the hero chorus, and outline-only once per song.

**Text animation (each lands on its sung word, 0–2 frames early):**
1. **Blur-scale-in:** starts at 150–180 % with heavy motion blur and settles in 0.2 s (6 frames), ease-out (MODI at 7.4, 17.3, 63.5 s).
2. **Line-by-line stack:** each new line joins under the last on its word; earlier lines stay.
3. **3D tilt fall:** the last line (JAAYEGA) swings in on the X axis from about 60° with a wobble, grey to white, over 0.4 s (8.4 s).
4. **Film strip:** a vertical strip of film frames with sprockets slides across and carries the next words, which settle in place as it leaves (17.6–18.0 s).
5. **Glitch in:** 2–4 frames of horizontal slice displacement and RGB split, then clean (29.2 s, 32.5 s).
6. **Wipe reveal**, left to right (24.0 s, 67.5 s).
7. **Horizontal motion-blur slide:** the word slides in from off frame with strong blur (27.5 s, 41.5 s, 44.0 s).
8. **Glow pop:** pink words appear one by one, each with a short glow bloom (25–26 s).
9. **3D whip spin:** the whole text block spins out on the Y axis and reveals the next shot (49.9 s).
10. **Behind the subject:** the title sits between the background and the cutout (60.5 s, 69.2 s).
11. **Picture inside the letters** (64 s).
12. **Rise and settle:** verse lines rise 20 px with blur to sharp in 0.15 s.
- Text leaves with a hard cut on the next beat, or blurs out in 3 frames. It never fades slowly.

## Transitions
- Hard cuts most of the time.
- On big hits: a 3D whip spin, a glitch slice, a white or negative flash frame, a light-leak flash.
- Film-strip pass, letterbox band open (the video strip grows from a line to a band), and a vertical seam split.
- Outro: sliding photo strips, film burn, fade to black over the last 1.5 s.

## Colour
Three colour worlds, switched by section:
- **Dark:** black, B&W picture, red-orange light leaks, white text.
- **Daylight or white:** canvas or paper white, saffron orange, charcoal or black text, colour footage in cards.
- **Crimson:** crimson velvet, red-tinted footage, white or pink text, for the opponent lines.

Saffron is the only bright colour in the whole song, and it is used on purpose: the turban, the jacket, the MODI word and the saffron paint. People in the dark world are B&W with high contrast and crushed blacks; grain is always present.

## Sound design
- The owner's rap song is the only audio; no added SFX were heard in the sample's mix that could be told apart from the song (the editor cannot listen; measured only). Ask the owner whether to add whooshes or hits.
- Master as delivered: about −13 LUFS, true peak near 0 dBTP, LRA 4.6 (a loud rap master). Keep the owner's song as it is; do not re-master.
- Picture hits follow the song: cuts on the kick or snare, text on the syllable, a flash on the drop.

## VFX
Film grain, dust, scratches, red-orange light leaks, halftone screens, duotones, selective colour, negative flashes, glitch slices with RGB split, light rays behind the title, ink brush strokes, film burn, and freeze frames with movement. There are no speed ramps in sample 1.

## Do / don't
**Do**
1. Give every chorus a brand-new look; never repeat a treatment back to back.
2. Treat each Modi picture a different way: halftone, duotone, selective colour, silhouette, cutout over a big faded face, collage, tilted card, split.
3. Cut on the beat and the syllable; let text land on its sung word.
4. Keep the vintage layer (grain, dust, light leaks) on every frame.
5. Use the one heavy rounded serif; saffron and maroon are the brand colours.

**Don't**
1. Never make a fake face, fake lip-sync or AI picture of Modi or any real person. Use only the footage and photos the owner gives (owner rule, 2026-12-10).
2. Never put text over the face.
3. Never put the sample's own clips, logos or creator handles into a video.
4. Look A only: never use a second display font or a script font. (Look B uses several fonts; see its section.)
5. Never let a verse line go by too fast to read (hold it at least 1.2 s).

## Look B: red pop-poster (sample 2, 2026-12-11)

Learned from the owner's sample 2 ("Modi kahi nahi jayega bro", 122.1 s, 1280×720, 25 fps). The owner's 2 fps contact sheets of the whole video were read, plus 10 fps strips of every text move and transition, 25 fps strips of the face freeze and the spin, and full-resolution key frames with sampled hex colours. Tempo and cut sync come from librosa. The owner's words: "jisme ek ek frame dekhna tum kese beats par katta hua h ... exactly mujhe is video ki tarah hi chahiye." **Make the next song exactly like this.** The owner will send a mix of clips and photos.

### Measured (FFmpeg + librosa)
- 168 shots · mean 0.73 s, median 0.30 s, range 0.08–7.32 s · 13.68 cuts per 10 s · 134 shots under 1 s, 3 over 4 s.
- Cuts per 10 s window: 4 12 17 25 5 11 21 5 17 23 16 11 0. The pattern is slow on the intro and the text-poster holds, fast on the verse runs (21–25), and calm (5) where a long line must be read.
- **Tempo 99 BPM (one beat = 0.60 s).** Of 167 cuts, 89 land within 60 ms of an audio onset (a kick, snare or syllable) and 51 within 80 ms of the beat grid. Rule: cut on the hit or the syllable.
- Palette: #0A0707 (19 %), #BC3319 (18 %), #402F2D (17 %), #BA998D (16 %), #E5DDDA (15 %), #72696A (15 %). Luma 101, saturation 0.34, warmth 42.9: much warmer and more saturated than Look A.
- Loudness of the delivered master: −8.35 LUFS, true peak +1.5 dBTP, LRA 2.6. Keep the owner's song as it is.
- **Letterbox on every frame:** black bars about 42 px top and bottom at 1280×720 (the picture is about 1280×636).

### Layer stack (bottom to top)
1. **Ground**, one of:
   - **Poster red #BF2500** (#C32813 in places), with a soft darker vignette at the edges and fine grain. This is the main world.
   - **Studio white**, light grey #EAEAEA with a soft grey vignette. Used for the "Dilli se", ink, map and heart sections.
   - Peach #FDD0A9 (the headline section).
   - **Red grid paper** #AE261C with thin, slightly wavy white grid lines at about 30 % (the outro).
   - Black #0C0706 for the opponent's dark world and one-frame flashes.
2. **Background picture**, one of:
   - The same running clip tinted red (multiply) and darkened about 40 %.
   - A **bigger, faded copy of the same running clip** at 25–35 % opacity, scaled to about 130 % and offset (the "Dilli se" shot).
   - The **big face**: an extreme close-up of Modi's eyes, red-multiplied at about 60 %, behind a polaroid.
3. **Main picture**: a cutout rotoscoped from a running clip, a full-frame clip, a polaroid or white-bordered card, or a video window.
4. **Echo copies**: 2–3 flat-coloured copies of the cutout behind it (see P3).
5. **Text.** It often sits *between* layers 2 and 3, so the person walks or stands in front of the letters.
6. **Props and stickers**: gold horns, 3D speaker woofers, an ornate gold mirror frame, a 3D red heart, an India map with a waving-flag texture, a magazine page, polaroid frames, torn red and white paper.
7. **HUD sprinkles** on most frames: 2–4 small white **×** and **+** marks (8–14 px) and tiny dashed "barcode" ticks (|||||||) that blink or jump on beats, plus thin white curved motion lines that sweep across the red.
8. **The orange MODI stamp**, the running brand motif. A small grunge-stamped orange word **MODI** (#E96B00 to #F5771A, condensed, distressed) pops on and off on every beat at random edges and corners, rotated 0° or 90°, 1–4 on screen at once. It appears on almost every red frame.
9. **Top layer**: film grain, the occasional VHS line-glitch frame, and the letterbox bars.

### Structure (sample 2, 122 s)
| Time | Section | Ground | Picture | Text |
|---|---|---|---|---|
| 0.00–0.12 | Thumbnail flash | poster art | the video's cover (3 frames) | cover title |
| 0.12–5.9 | **Intro on the horns** | red #BF2500 | two fans of gold **tutari horns** rise from the bottom corners (0.35–0.9 s, mirrored left and right), each over a fan of 5 tilted white-bordered photo cards playing video (cabinet group → building with guards → marching soldiers, the content swapping on the beat) | **BRO** stack: an outline stack that scrolls up, one line solid white (1.8–3.3 s); then **BEAT** in distressed white grunge caps, shaking, with small **BADHA** under it (4.3–5.9 s); MODI stamps popping |
| 5.9–6.0 | Glitch | | datamosh slice-glitch out of BEAT | |
| 6.0–9.9 | **"Dilli se" speaker** | studio white | cutout of Modi at the mics from a running clip, edges feathered into white; a **bigger faded copy of the same clip** behind at about 30 % | an orange brush stroke swipes across and leaves **Dilli se** (red #FE0001 heavy condensed, letters jittering in); **aayi aawaz** (small orange letters falling in along a slant); **ZARA** (orange grunge, top); thin red hand-drawn ellipse lines orbiting the words; music-note doodles; red paint drops; **two 3D red-and-black speaker woofers** spin in and pulse on the beat; **SPEAKER CHADHA** in red, circled by a red ellipse |
| 9.9–12.3 | **Chorus card** | white flash, then torn red paper | a torn red sheet peels across with a paper curl; underneath, crumpled grey-blue poster paper #AAB4BB plus red #C71712 and white torn paper; the Modi waving cutout (red-tinted jacket) appears out of a red-white smoke burst, then **yellow and red echo copies** trail behind his raised arm | **Modi kahi nahi / jayega bro**: white heavy geometric sans, lowercase, right-aligned, on the red |
| 12.3–13.3 | Opponent hook | dark crowd video | | **TUMSE YEH SHOR** types in with RGB glitch, then a **5-copy repeat stack** with the video showing through the letters |
| 13.3–15.0 | Opponent face | black | B&W cutout of the opponent's face, slow push | **TUMSE … SHOR NA** behind his head; **DAB PAYEGA BRO** double-outline under it |
| 15.0–16.8 | Opponent mic | dark B&W | | **JITNA BHI ZOR** outline-only, colour changing every beat (blue, orange, purple, yellow, RGB); it shrinks to the left with a red label **LAGAYEGA BRO**; a hand pushes in an **ornate gold mirror** with a B&W Devanagari poster "झूठ की गूंज" |
| 17.2–20.0 | **Naam wahi phir** run | clips | 6 shots under fixed text (opponent → Modi in colour → **face freeze**: B&W, then colour → silhouette on peach → close-up with held frames and 1-frame shakes → walk) | **NAAM WAHI PHIR** white grunge caps + **GOONJ JAYEGA BRO** red condensed with a white outline, letters glitching in |
| 20.0–22.0 | Torn paper wipe, chorus card again | | same chorus card as 9.9 | same |
| 22.0–24.5 | **Har din naya kuch** | red | **triptych**: the middle panel in true colour, the side panels red-multiplied copies or other clips; tricolour smoke behind; 6 Modi shots swap on the beat | **HAR DIN NAYA KUCH / KAR DIKHAYEGA BRO** white condensed caps; once as a red outline copy; it exits as a vertical letter scatter (H, O, R falling) |
| 25.0–26.6 | Opponent question | B&W stage | | a white paint blob grows into a speech bubble; **Tum bas sawal** types inside; a neon-green highlighter stroke underlines it with tiny **uthate raho** |
| 26.6–28.5 | **Woh apna jawab** | dark | double-exposure dissolve into dark hoodie shots; the background goes to black around the cutout | **WOH APNA JAWAB** white heavy italic, in with RGB split (a cyan-green copy and a red copy), then clean; held while shots change under it |
| 28.5–29.3 | **Banayega bro** | clip | 3 Modi shots | **BANAYEGA BRO** outline stack of 5 behind Modi's head |
| 29.3–30.9 | **Ink splash** | studio white | red watercolour ink blots bloom and spread; grey ink blots reveal a B&W photo inside a cream polaroid; red ink floods into a red ground | **CHAI KI DUKAN / DILLI KA SAFAR** yellow #F9E51B with a black outline, RGB glitch in; big white **SE** between them |
| 30.9–32.4 | Polaroid | red | a **video plays inside the tilted polaroid** (shots cut inside the frame on the beat) | same |
| 32.4–33.0 | **Spin to full** | | a tilted rectangle of an extreme eye close-up rotates about 20° and scales until it fills the frame, then goes red and dark | |
| 33.0–34.6 | Big face behind | red-multiplied eyes behind | the polaroid with Modi in front | **AANKHON MEIN SAPNA** RGB type-on → a motion-blurred wall of repeats → it settles; **IRAADON MEIN ASAR** white with a red outline under it |
| 34.6–35.1 | Flash | teal grunge | a giant cyan outline **SOUND START** passes; a cyan chevron wipe; **negative-inverted** full frame | |
| 35.1–37.7 | **Tumne lagaye the** | clip, then black | close-ups | small white heavy sans that changes container on every beat: a white bar → a 5-copy stack on a red box → a halftone red dot grid → alone → a red bar; **raahon mein taale** the same, ending on black |
| 37.7–38.5 | **Usne** | red | | two columns of **Usne** repeats rolling down |
| 38.6–41.6 | Raaste nikaale | red | a centred video window, then a white flash and a **collage of 1 big + 2 small video windows** of the crowd | **RAASTE NIKAALE** small, repeated in columns (a wall) |
| 40.0–41.8 | **Subah se raat** | the same running clip tinted red and darker | **Modi cut out of the running clip in true colour**, walking through the text | **SUBAH SE RAAT / WOH / KAAM PE LAGA** behind him; the fill colour cycles every 2–4 frames (white, cyan, green, purple, yellow, red), then locks white; **WOH** outline only |
| 41.8–47.0 | Opponent verse | red curtain / B&W | opponent cutout with a **pink echo copy** behind | **TUMHARA POORA DIN** letters drop in with RGB, **DIN** yellow swings in rotated; **NAAM PE LAGA** filled with the video, then an outline stack; **HAR EK DEBATE MEIN USKA HI ZIKR** white with black highlight blocks |
| 47.0–49.5 | Tumhe khud | grey B&W | | huge yellow **BRO** in outline repeats behind; a white torn-tape strip tears in with black grunge **TUMHE KHUD**, **SE ZYADA**, a red pin dot, a red ellipse and a yellow sticky tag **uski fikr** |
| 49.5–60.0 | **Second verse = first verse again** | | the chorus card, TUMSE, JITNA BHI ZOR, NAAM WAHI PHIR repeat **exactly** (same layouts, new clips in places) | |
| 60.0–62.0 | Fast run | colour clips | 7 shots in 2 s, whip and light-leak cuts | |
| 62.0–65.2 | **Jayega bro!** | red-tinted clip | **two mirrored cutouts** of Modi in uniform at left and right, flat cyan and lime blocks behind them | **jayega bro!** chunky yellow letters with a purple 3D extrusion and a black outline, bouncing in one by one; a giant yellow **!** first |
| 65.2–65.4 | Burn | | the cutouts blow out to cream silhouettes (overexposure burn) | |
| 65.4–69.0 | Hero walk | full colour | flag walk on the bridge, held 2.6 s with no text, then G20 shots | none (breathing room) |
| 69.0–71.0 | **MEME** | red | | white heavy **MEME** slams in from about 200 % with motion blur, then blasts off over the next clip; **TREND** teal letters behind the people |
| 73.4–75.9 | **Headline** | peach | a magazine page "Undoing 6 Decades in 6 Years" glitches in; a **B&W cutout from a running clip** of Modi talking stands in front; tilted photo cards slide in at the top right | **Tumhari bhi** white + **headline** yellow heavy with RGB split + **bhi naam** behind |
| 76.0–79.0 | Woh aage ki soche | red | torn white-bordered video cards slide in left and right | **WOH AAGE KI SOCHE,** white distressed condensed, with a white block wiping through it; **tum wahi makaam** small white under it |
| 79.0–82.0 | **India map** | studio white | a torn paper edge wipes; an India map with a waving tricolour texture; thin black orbit lines | **Desh ke liye** red, jitter type-on; **HAI SAPNE BADE** black label, letters jittering in |
| 81.0–83.3 | Mushkil ho raasta | red | the map in the middle, Modi cutouts in saffron turbans at both sides | **MUSHKIL HO RAASTA / PHIR BHI CHALE** white condensed with a red outline copy |
| 83.5–86.3 | **Dil ki baat** | studio white | a 3D glossy red heart swings in from the left | **Apni toh / seedhi si / dil ki baat** orange #FC6106 rounded heavy sans, letters spaced out then pulling together |
| 86.3–89.0 | **Khul ke hai saath** | B&W clip | **selective colour**: B&W walk, Modi in colour | **MODI KE SAATH HAI, / KHUL KE HAI SAATH** behind him, colour-cycling (orange, pink, blue, teal), one beat alone on black, then white |
| 89.0–92.7 | **Kaun hai bro? → Modi hai bro!** | red | Modi cutout at the right | **Kaun hai bro?** white heavy sans with a dark shadow; then a 3-line stack **Modi hai bro!** in yellow / white / orange, with **hai** in italic, glitching in |
| 92.7–94.2 | Josh abhi high | dark red-tinted clip | Modi cutout with a soft white glow; B&W crowd with Modi in colour | **JOSH ABHI HIGH HAI BRO!** repeat lines behind him |
| 94.2–96.0 | **Baat suno,** | red | | huge white condensed **Baat suno,** (about 90 % of the width) slams in; tiny **yeh yaad rakho** bouncing under it |
| 96.0–100.8 | **Picture abhi toh baaki hai bro** | red, flashing to black on the beat | | **PICTURE ABHI TOH** white wide caps typing in + a 3-line stack **BAAKI HAI BRO!** in white caps with a crackle pattern inside the letters; the ground flips red ↔ black on beats |
| 100.8–104.8 | Chorus card, then Har din naya kuch on bare red | | | |
| 105.0–110.0 | Third verse repeat | | JITNA BHI ZOR, NAAM WAHI PHIR | |
| 110.0–121.6 | **Outro** | red grid paper | a vertical 9:16 window in the middle third with side panels of red-multiplied copies; panels slide sideways; the window widens; the same crowd clip repeats 3× side by side; white flash; MODI stamps | none |

**Structure rules (Look B)**
- Open on the red ground with a prop build (horns and card fans), and use the outline repeat stack and a grunge word as the first text. The first real lyric scene follows at about 6 s on a **white** ground for contrast.
- **The chorus has one signature card** (torn red paper, crumpled blue-grey poster, a cutout with colour echoes, white lowercase heavy sans) and it **comes back the same each time** (10 s, 21 s, 49.5 s, 101 s), always entered by a white flash or a torn-paper peel. This is the opposite of Look A.
- Verse 2 and verse 3 **reuse the verse 1 layouts** for repeated lyric lines (TUMSE…, JITNA BHI ZOR, NAAM WAHI PHIR), with new clips where the owner has them.
- The opponent's lines go to the **dark / B&W** world with outline or glitch text. Modi's lines go to the **red** or **white** world with colour cutouts and bright text.
- Every 15–20 s, one "poster" moment of pure type on bare red (BEAT, MEME, Baat suno, Kaun hai bro, Baaki hai bro) gives the eye a rest, and one hero clip is held 2–3 s without text.

### Photo and video treatments (Look B)
Use a different one each time a picture appears; the owner's photos and clips are mixed.
- **P1 Cutout from a running clip**: rotoscope the person from the moving clip and keep the clip running. Behind the person goes their own clip tinted red (multiply) and darkened (40.0 s), or desaturated to B&W (86.3 s), or bare red, or black.
- **P2 Faded big copy behind**: the cutout, plus the same running clip behind at 25–35 % opacity, scaled to about 130 % and offset towards the empty side, on studio white (6.0 s).
- **P3 Colour echo copies** (the owner's "1 sticker 2-3 times behind itself in colour"): 2–3 flat-colour silhouettes of the same cutout (yellow #E3D04C, red #D02A2A, light pink or teal) behind it, offset 20–60 px up and towards the motion, each lagging the movement by 2–4 frames so the raised arm leaves a colour trail. They appear 0.3 s after the cutout lands (11.2–12.1 s). For the opponent, use one pink echo at about 50 % (42 s).
- **P4 Face freeze in a running clip**: let the clip run, freeze on the face for about 0.25 s in **B&W**, then snap the *same frozen frame* back to colour and let it run on (19.0–19.3 s). In close-ups, hold frames for 2 frames, then add a 1-frame shake (19.6–20.0 s). Code moves only the whole frame; never warp a face.
- **P5 Video inside a photo**: a cream polaroid (thick bottom border, 4–6° tilt, soft shadow) with a clip playing inside it that cuts on the beat while the frame stays (30.9–34.6 s).
- **P6 Spin to full**: a tilted rectangle holding an extreme close-up rotates about 20° and scales from about 40 % to fill the frame in 0.3–0.4 s (ease-in-out). It then becomes the red-multiplied big face in the background (32.4–33.0 s).
- **P7 Big face in the background**: an extreme close-up of the eyes or face, red multiply about 60 %, behind a polaroid or cutout and the text (33–34.6 s).
- **P8 Red triptych**: three vertical panels; the centre in true colour, the sides red-multiplied copies or other clips, with thin white curved lines across (22–24.5 s). The outro uses the same idea on red grid paper with a 9:16 centre window.
- **P9 Card fans with horns**: 5 white-bordered photo cards fanned like playing cards (each rotated about 8° more), with 5 gold horns fanned above them, mirrored left and right, rising from the bottom on the first beats (0.35–0.9 s).
- **P10 Ink splash reveal**: red watercolour ink blots bloom and spread on studio white; grey ink blots reveal a B&W photo inside a polaroid; then red ink floods the frame into the red ground (29.3–30.9 s).
- **P11 Negative flash**: a colour-inverted, teal-tinted frame for 0.4 s, entered by a cyan chevron wipe (34.6 s).
- **P12 Glow burn**: the cutouts blow out to cream silhouettes over 3–4 frames, then cut (65.2 s).
- **P13 Selective colour**: everything B&W except Modi (86.3 s, 93.2 s).
- **P14 Window collage**: 1 big + 2 small white-edged video windows on red (39.5 s). The same clip repeated 3× side by side (outro).
- **P15 Mirrored twin cutouts**: the same cutout at left and right (one flipped), with flat cyan and lime rectangles behind (62–65 s).
- **P16 Props**: an ornate gold mirror frame pushed in by a hand, holding a B&W poster; a magazine page with a talking cutout in front; an India map with a waving-flag texture and orbit lines; a glossy 3D red heart; 3D speaker woofers pulsing on the beat; gold horns. Build props as cutout PNGs; the owner's photos fill the frames.
- **P17 Opponent world**: B&W or red-tinted clips on black, an outline or glitch title, and the opponent's face cut out in front of the title.

### Typography (Look B)
Look B uses **several display fonts**: one family per line and at most two families in one frame. Free stand-ins (OFL) are given; replace them only if the owner licenses the originals.
| Role | Look | Free stand-in |
|---|---|---|
| Chorus | white heavy geometric sans, lowercase with capital M, tight tracking, right-aligned in 2 lines | **Poppins ExtraBold** / Montserrat ExtraBold |
| Verse caps lines (HAR DIN, NAAM WAHI PHIR, TUMSE, CHAI KI DUKAN, AANKHON, WOH AAGE KI SOCHE, JOSH, Baat suno) | heavy condensed caps | **Anton** or Bebas Neue (Oswald Bold for the cleaner lines) |
| Grunge words (BEAT, ZARA, WOH AAGE, the MODI stamp) | distressed condensed | Anton + a grunge alpha mask |
| WOH APNA JAWAB | heavy italic geometric sans | **Montserrat Black Italic** |
| Kaun hai bro? / Modi hai bro! | heavy rounded sans; "hai" in italic | Montserrat Black + Black Italic |
| jayega bro! | chunky retro display with a 3D extrusion | **Bowlby One** or Lilita One |
| Apni toh seedhi si dil ki baat, aayi aawaz | rounded friendly heavy | **Fredoka Bold** or Baloo 2 ExtraBold |
| PICTURE ABHI TOH, BRO outline, Tumne lagaye the | wide geometric caps | Montserrat ExtraBold |
| BAAKI HAI BRO! | condensed caps with a crackle/floral pattern inside the letters | Bebas Neue + a pattern fill |

**Sizes at 1280×720:** poster words (BEAT, MEME, Baat suno) are 70–90 % of the frame width. Chorus lines have a cap height of about 60 px. Verse lines have a cap height of 40–55 px. Small under-lines (yeh yaad rakho, uthate raho, aayi aawaz) are 14–22 px. Text sits in the middle band (y 35–65 %) or the upper third, never over a face; when a person stands in front, the letters pass behind the person.

**Colour (sampled hex):** white #FFFFFF (most); red #FE0001 (Dilli se, Desh ke liye); yellow #F9E51B / #FFE006 (CHAI KI DUKAN, headline, jayega bro, Modi hai bro line 1, DIN); orange #FC6106 / #F5771A (Apni toh, aayi aawaz, ZARA, Modi hai bro line 3); MODI stamp orange #E96B00; purple extrusion about #5B2A86 (jayega bro); neon-green highlighter about #B6F21E; teal and cyan about #2FB8C4 (SOUND START, TREND, the negative flash); black on white labels. Colour-cycling lines step through white → cyan → green → purple → yellow → red → orange → pink.

**Stroke (the owner's "text stroke m 4 5 bar"):**
- **Repeat stack**: the same line copied 4–6 times in a vertical stack at about 1.1× line height. One copy is solid white; the others are **outline only** (2–3 px white or coloured stroke), filled with the video, or faded. The stack scrolls up, or blinks in copy by copy on the beat, then collapses to one line. Seen with BRO, TUMSE YEH SHOR NA, BANAYEGA BRO, AANKHON MEIN SAPNA, Tumne lagaye the, NAAM PE LAGA, Usne, RAASTE NIKAALE, BAAKI HAI BRO and Modi hai bro!.
- **Outline-only words**: JITNA BHI ZOR, WOH, DAB PAYEGA BRO (a double outline), the background BRO.
- **Outlined fills**: a yellow fill with a black outline; white with a red outline (IRAADON MEIN ASAR, MUSHKIL…); red with a white outline (GOONJ JAYEGA BRO).

**Text animations (each lands on its sung word, 0–2 frames early):**
1. **Jitter type-on**: letters appear one by one, each overshooting in scale and baseline and settling in 3 frames (Dilli se, Desh ke liye, HAI SAPNE BADE).
2. **RGB glitch type-on**: each letter arrives with a cyan/red/yellow channel split for 2–4 frames, then turns white (TUMSE, NAAM WAHI PHIR, AANKHON, TUMHARA).
3. **Repeat stack** (above).
4. **Colour cycle**: the fill or the outline changes colour every 2–4 frames for about 1 s, then locks (JITNA BHI ZOR, SUBAH SE RAAT, KHUL KE HAI SAATH).
5. **Behind the cutout**: the line sits between the background clip and the person.
6. **Slam zoom**: from about 200 % with heavy blur to 100 % in 3–4 frames, then a 1–2 frame shake (MEME, BEAT, Baat suno).
7. **Letter drop and bounce** with rotation, chunky and extruded (jayega bro!; DIN swinging in on a pivot).
8. **Grunge shake**: ±4 px and ±2° every frame while it is held (BEAT).
9. **Brush reveal**: an orange brush stroke swipes across in 0.2 s and leaves the word behind.
10. **Torn tape label**: a white torn-paper strip tears in carrying black grunge text, with a yellow sticky tag, a red pin dot and a red hand-drawn ellipse.
11. **Paint-blob bubble**: a white paint blob grows (0.3 s), the text types inside, and a neon-green highlighter stroke draws under it.
12. **Container swap**: the same small line jumps every beat between a white bar, a red bar, a red square, a halftone red dot grid and bare (Tumne lagaye the / raahon mein taale).
13. **Letter scatter exit**: the letters fall out of the line into a vertical column and drop away.
14. **Small under-line bounce**: tiny words under a big line pop in one by one at different heights, then align.
15. **Fixed text, moving picture**: the line holds while 3–6 shots cut under it on the beat.
16. **Spaced to tight**: letters start widely tracked and pull together (Apni toh seedhi si).
- Text leaves on a hard cut, a glitch, a torn-paper peel or a letter scatter; it never fades slowly.

### Transitions (Look B)
Hard cuts on the beat most of the time, plus:
- Datamosh / slice glitch (BEAT → Dilli; debate → grey)
- a white flash of 1–3 frames (into each chorus card and into the collage)
- a **torn red paper peel** with a paper curl (into and out of the chorus)
- a whip pan with motion blur
- **spin to full** (P6)
- a letter scatter
- an ink bloom
- an overexposure burn
- a cyan chevron wipe
- a torn paper edge wipe (into the map)
- a light-leak double exposure (once, 27 s)
- the outro panel slides

### Colour (Look B)
- **Red is the world.** Poster red #BF2500 dominates. Modi clips stay in natural colour, warm and contrasty; side panels and background clips are red-multiplied.
- The white world (#EAEAEA) is for "message" scenes (Dilli se, ink, map, heart).
- The dark / B&W world is for the opponent.
- Accents: yellow, orange, saffron, neon green, cyan; there are many text colours, but each frame has at most 3.
- Grain is on every frame, but lighter than Look A; there are no vintage light leaks in Look B.

### Do / don't (Look B)
**Do**
1. Keep the letterbox bars, the MODI stamps, the × / + HUD marks and the grain on every frame.
2. Rotoscope the person out of the running clip and put the lyric behind them.
3. Bring the chorus back on the same red torn-paper card each time, with the colour echoes behind the cutout.
4. Use repeat stacks and outline text on the hooks, and RGB glitch type-ons on the verse lines.
5. Hold one hero clip without text every 15–20 s.

**Don't**
1. Never make a fake face, lip-sync or AI picture of a real person; only the owner's clips and photos (owner rule, 2026-12-10).
2. Never put text over a face; pass it behind the person instead.
3. Never use more than 2 fonts or 3 text colours in one frame.
4. Never mix Look A's vintage B&W treatments into a Look B video.
5. Never put the sample's own clips, cover art or handles into a video.

### Build notes (Look B)
- Rotoscoping: `studio/soft_cutout.py` per frame of each clip (or a matte from the clip if it fails), exported as a PNG sequence with alpha, so the page renderer can seek it.
- Props (horns, speakers, heart, mirror, map, polaroid, torn paper) go in `editor/styles/political-song/kit/look-b/` once built; none are built yet. Source each one from a free-licence image or draw it in code, and credit it in the kit.

## Not seen yet (ask for a sample)
- Devanagari (Hindi) **lyrics** in either look: the font, size and stroke. (Sample 2 shows Devanagari only inside a prop poster and a background sign.)
- Look B in 9:16. (Look A has only been seen in 9:16, Look B only in 16:9.)
- A grid or wall of many faces. (Sample 2 shows at most 3 windows, 3 repeated panels or 2 mirrored cutouts.)
- Whether whooshes or hits are added on top of the song (neither sample's mix can be told apart from the song).
