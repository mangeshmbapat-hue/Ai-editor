# Style sheet: Political song (BJP / Modi rap edit)

Status: **learned**. The Measured section is from FFmpeg. Every other section is the Political Song Editor's observation from the frames of the owner's sample 1 (79 s, 9:16), measured at 2 fps and 10 fps plus full-resolution key frames, on 2026-12-10. Beat and onset numbers are from librosa on the sample's audio.

## Measured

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
4. Never use a second display font or a script font.
5. Never let a verse line go by too fast to read (hold it at least 1.2 s).

## Not seen yet (ask for a sample)
- Devanagari (Hindi) lyrics in this style: the font, size and stroke.
- 16:9 layout (the owner wants both sizes on request).
- A grid or wall of many faces.
- Whether whooshes or hits are added on top of the song.
