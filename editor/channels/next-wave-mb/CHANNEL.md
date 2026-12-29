# Next Wave MB: channel sheet

The owner's own Instagram channel (brief 2026-12-28). We make two things for it:
- **Reels:** daily, she explains newspaper news on camera. She sends the footage and says what kind of reel it is.
- **Carousels:** 4 or 5 slides on one topic. She sends the topic and the colours. See "Carousels" below.

## Approved look (owner, 2026-12-28)
From the layout sample she picked the **explainer** and **food** frames as the style to keep:
- Explainer: deep blue ground (`#101a4d`, `#17256b`), flat white and yellow drawings, a bold white and yellow headline, and a **row of buildings along the bottom**.
- Food: the real picture inside a **square, rounded, white-bordered frame** on a warm ground, with its name in bold above it, never on the picture.

Use this flat, bold look first. Other looks still come in when she names them.

## Fixed for every reel (owner)
- **Size:** 9:16, 1080x1920. Never ask.
- **Top half:** her recorded camera video, for the whole reel.
- **Bottom half:** visuals about what she is saying at that moment, for the whole reel, changing with her words.
- **Logo:** the circle logo (`logo-circle.png`) in the top corner.
- **Music:** a light bed that never covers the voice, unless she says no music for that reel (as on 2026-12-29).
- **Trim (owner, 2026-12-29):** start on the first spoken word and end when the presenter stops, cutting only the silent start and end. Leave everything between untouched. Finish with a fade to black.
- **Picture and sound:** only a light colour correction, and none if the phone picture is already good. Light noise reduction on the voice if it needs it.
- **Subtitles, when she asks:** every spoken word in Hindi, white, on a see-through grey rounded box with the room showing through it.
- **Cartoon stories:** everything in the bottom half is drawn cartoon, in the flat, outlined look of the lion-and-rabbit frame in `template/` (2026-12-29). No photographs, no cut-out animals or people, no "painted" photos. Characters are whole and stand on the ground, never half a body in the air. People are whole cartoon characters with a drawn face (later the same day she rejected silhouettes); never a real person's face. Animals look adult and natural, not like a toy. When she gives a picture of a character, use that exact picture in every scene (the same drawing, but posed for the scene: sitting, walking with moving legs, head up or down, never standing the same way in every scene; sitting means the rump flat on the ground, legs folded and paws resting, and the face shows what the line says: sad, crying, worried, happy; `cartoon/rig_bear.py` shows how one side view was cut and bent) and never redraw it or add another version. A stock-site preview is fine in the storyboard; the final video needs the licensed file. Machines and places need real detail. When she sends the newspaper cutting of the story, show the real cutting, moving left to right so that the whole headline and picture are seen. Show exactly what the presenter says, as he says it; do not ask about it. Drawn bear, trees, places and silhouettes to reuse: `cartoon/toon.js`.
- **Check the footage against her brief first.** On 2026-12-29 the brief described a tiger story but the uploaded clip told a bear-in-a-temple story.
- **Order of work:** low-resolution storyboard first, then her OK, then the finished edit.

## Reel types (she names the type; mix them over time)
The look changes from reel to reel. One reel may mix types where the words call for it.

| She says | Bottom half | Build it with |
|---|---|---|
| Story (kahani) | A cartoon that acts out the story as she tells it: the same characters all through, with faces, expressions, movement and real places. She named the earlier "Mangesh life story" cartoon as the level to match or beat. **That file is not in this repo** (searched 2026-12-28), so ask her for it once and study it before the first story reel | Hand-drawn SVG characters in the page; `.claude/skills/katha-video`, `.claude/skills/daksh-ai` for technique |
| Explainer (finance, business) | Buildings, graphs, money, icons and numbers that build on their word | `editor/product-styles/animated-explainer/STYLE_SHEET.md`, `editor/styles/voiceover-explainer/` |
| Vox | Paper cutouts, torn edges, red and yellow marks | `editor/styles/vox-paper-cutout/` |
| Crime | Animated places, maps, timelines, evidence boards | Vox or explainer looks |
| Food and drink | Real pictures of the food | Her pictures first, then `editor/library/stock/`, then free-licensed stock with credit |
| Animation | Motion graphics in one theme | `editor/product-styles/animated-explainer/STYLE_SHEET.md` |

If she does not name a type, choose the one that fits and say which one with the storyboard. Do not repeat the previous reel's look; the log at the end shows what was used.

## Editor's choices (ours, change them when she says so)
- A 10 px yellow line (`#ffe500`, the logo's colour) on the join between the halves.
- Logo 104 px wide (she found 168 px much too big, 2026-12-29), top right, 44 px from the side and 52 px from the top (she asked for it higher, 2026-12-29). It goes to the top left only if her face would come under it (`NW.logo`).
- Instagram's own caption and buttons cover the bottom of a reel. Keep words, faces and key action between y 960 and y 1540, and left of x 960. Let the background run to the bottom edge.
- Type: Baloo 2 ExtraBold for Hindi and Latin, Dela Gothic One (the logo's face) for big English words.
- Music: an original or licensed bed 18 LU under her voice, ducked while she speaks. No sound effects.

## Her background (owner, 2026-12-29)
When her recording's background is poor, or is the same as in recent reels, it may be replaced with a good professional one.
- **Only when she says so for that reel** (owner, 2026-12-29). Never change it on your own.
- Use a generic studio, office, bookshelf, newsroom or plain gradient, slightly blurred, matched to her light and colour. Never a named or recognisable place she was not in, and no channel's or company's logo.
- Pictures come from free-licensed sources (stock library, Pexels, Pixabay, Commons), not Google image results, because those are usually copyrighted.
- Cutout method: "Presenter cutout" in `editor/product-styles/animated-explainer/brands/icici-direct/SHOOT.md` (`u2net_human_seg`). Check hair, fingers and flicker on full-width frames. If the edge is not clean, keep her real background and blur or grade it instead.
- **Framing (owner, 2026-12-29):** never use the whole background picture. The presenter shows only from the head to just below the shoulders, so zoom into the part that would really be behind someone sitting there, and leave out floors, sofas, pillows and table tops.
- **Her two backgrounds** (sent in chat, kept out of git; ask for them again if they are missing). Crops `x0,y0,x1,y1` for the 1080x960 top half:
  - Bookshelf with the black lamp (1920x1080): `40,52,858,779`. Shelves and lamp only, no pillows. Blur 3.2 px.
  - Plant room (1000x747): `300,4,930,564`. Plants and half the shelf, no floor. Blur 2.6 px. Cover the "SAIGON" lettering on the map. The file is small, so ask for a larger one.
  - Rough sample size that fitted: head top at y 215, head about 420 px tall with hair and beard, soft shadow behind. Waiting for her verdict.
- `rembg` `isnet-general-use` with alpha matting gave a clean cutout on a still photo. Not yet tested on her moving footage.

## Carousels
**Owner's rules:** one topic, 4 or 5 slides. The person the topic is about appears as a picture, with related things and icons. Some words big and bold, some small. She gives the topic and the colours. **Carousels are real** ("crousel real honge", 2026-12-28): real photos of the person, places and things, never drawn or cartoon art. Icons stay small and only support the photo. Storyboard first.

**Ours:** 1080x1350 (4:5). Bold white and accent type on a deep ground, square white frames, a real city photo along the bottom, with her colours in the theme variables. Slide 1 is the hook with the real photo of the person or thing, the middle slides give one idea each, and the last asks a question or gives the next step.  The circle logo is top right on every slide, larger on the last.

**References she sent (2026-12-28), the kind of carousel she means:** https://www.instagram.com/p/Dgoj6UJEthD/ and https://www.instagram.com/p/DhaMg_EpTay/ . 4-5 pictures back to back on one subject. She names the font and the style for each carousel; follow them exactly. **Not studied yet:** Instagram was blocked in that session, so do not claim to know their look until the slides have been seen.

1. Make `projects/next-wave-<date>-<slug>/carousel/` and save her words in `BRIEF.md`.
2. Research the topic. Every fact, number, name and quote on a slide needs a source in `FACTS.md`; leave out what cannot be confirmed.
3. Write the slide words: at most about 6 big words and 2 short small lines per slide.
4. The person's picture: hers first, then a free-licensed photo with credit. Never an invented face for a real person.
5. Copy `carousel/` (keep its `../template/assets` paths working), replace the demo words and art, and run `node render.cjs index.html out --draft`.
6. Send `storyboard.png` with the sources and **stop**. Her OK covers both the words and the pictures; save it word for word in `BRIEF.md`.
7. After the OK, run `node render.cjs index.html out` and send the slide PNGs in order. Any change to the words needs her OK again.

The five slides in `carousel/index.html` are demo content. Their pictures come from `editor/library/stock/`: "Mumbai Skyline at Night.jpg" by Cididity Hat (CC BY-SA 3.0); "₹2000 Indian Rupee Banknote.jpg" by Ravi Dwivedi (CC BY-SA 4.0); "Coins of the Indian rupee.png" by ChiK (CC BY-SA 4.0); "Citizen SLD-100NR calculator.jpg" by LoMit (CC BY-SA 4.0).

## Studio rules that apply
- No subtitles unless she asks for that reel. Key words and numbers in the bottom half are fine.
- No text over any picture, cutout or face.
- Every sentence has a visual that shows what it says. A new picture or change about every 2 to 3 s, held long enough to read.
- She sends final takes: do not cut or reorder her words. Mention a fluff or a long gap and let her decide.
- Show only names, numbers and prices she says. If one looks wrong, tell her with the storyboard; do not change it silently.
- Crime and court news: never draw or show a real accused or victim's face unless she supplies the picture, never show gore, and write "आरोप" (alleged) unless she says it is proven.
- She posts the reel herself. Never publish.

## Make a reel (`ae` = `python3 -m aifilm.editor`)
1. Make `projects/next-wave-<date>-<slug>/edit/`. Save her words in `BRIEF.md`, then `ae ingest <edit> <footage>`.
2. `ae shoot-prep <edit> raw/<file>`, then name the outputs `raw/presenter.prep.mp4` and `raw/presenter.prep.wav`. If she records in several clips, join them in her order first.
3. `ae transcribe` for the words and their times. Correct misheard Hindi words, names and numbers by ear and context; if a name or number stays unclear, ask her that one thing.
4. Take her face position from `reframe.track()` (median box). A sideways 16:9 recording is cropped around her.
5. Copy `template/` to `anim/reel/`. Set the footage size, frame rate and face in `NW.fit`. If it returns `soft: true`, the zoom is above 1.25x: use a looser fit. Set the duration to the footage.
6. Write the beat plan: time, her words, what the bottom half shows. Then replace the demo scenes and delete the `demo-*` pictures. Time everything from the word times.
7. The very first frame (t = 0) must already show the first picture, never an empty or black lower half: put a storyboard frame at 0. A place that appears twice (such as the temple with its murti) looks the same both times. Check: `node aifilm/editor/anim/overlap.cjs <page> --size 1080x1920 --step 0.1`, and look at every storyboard frame yourself.
8. **Storyboard gate.** `ae anim-storyboard <edit> --name reel`, with a frame for every beat. Send low-resolution numbered frames (540x960) in an even grid, each with its time and her words. The logo is already on them so that she approves the exact picture. **Stop.**
9. On her OK, `ae anim-approve` with her exact words. For a correction, change only that part and show that part again.
10. Mix `raw/mix.wav` (her voice plus the bed), then `ae anim-render <edit> --name reel --audio raw/mix.wav`. Check lip-sync, loudness (-14 LUFS, -1 dBTP) and frames against the storyboard.
11. Deliver the MP4 only. Add a row to the log.

## Fixed for every reel (owner, 2026-12-29)
The bear reel is the model. Without asking again: her video on top and the cartoon below, half and half; logo at the same size and place (104 px, 52 px from the top, 44 px from the side); Hindi subtitles in the same white-on-see-through-grey box; the presenter grade below; only the pauses at the start and end cut; first picture on screen from frame 0; fade to black at the end; storyboard first. The cartoon should get a little better each time.

## Presenter grade
Her rule (2026-12-29): the presenter must look sharp, bright and rich in colour with deeper blacks, never washed out, over-exposed (she asked for the exposure down once), blurry or yellow. Crop and scale the footage once with ffmpeg to its exact 1080x960 size, so the page shows it 1:1. The chain she accepted for the first reel's phone footage (crop is for that framing):

```
crop=1215:1080:400:0,hqdn3d=1.2:1:4:4,scale=1080:960:flags=lanczos,format=gbrp,curves=master='0/0 0.06/0.02 0.25/0.215 0.5/0.49 0.75/0.735 0.92/0.885 1/0.95':blue='0/0 0.5/0.53 1/1':red='0/0 0.5/0.49 1/0.99',cas=0.55,format=yuv444p,vibrance=intensity=0.18,eq=saturation=1.08,unsharp=11:11:0.3:3:3:0,unsharp=5:5:0.8:3:3:0
```

## Template
`template/` runs on the same page pipeline as the other editors. Its four scenes (lion and rabbit, loan, court, samosa) are demo art for the layout, not reel content. The two demo pictures are from `editor/library/stock/`: "Supreme Court of India, inside buildings 02" by Pinakpani and "Samosa with Chutney" by Gaurav Dhwaj Khadka, both CC BY-SA 4.0 from Wikimedia Commons, resized. The fonts are under the OFL.

## Log
| Date | Reel | Type and look | Her verdict |
|---|---|---|---|
| 2026-12-29 | Bear in the temple (65 s) | Cartoon story, her newspaper cutting, bear picture from her | Storyboard approved after five rounds; accepted 2026-12-29 after two rounds of video corrections ("thk h") |
