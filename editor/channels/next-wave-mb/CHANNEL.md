# Next Wave MB: channel sheet

The owner's own Instagram channel (brief 2026-12-28): daily reels in which she explains newspaper news on camera. She sends the recorded footage and says what kind of reel it is. We return the finished edit.

## Fixed for every reel (owner)
- **Size:** 9:16, 1080x1920. Never ask.
- **Top half:** her recorded camera video, for the whole reel.
- **Bottom half:** visuals about what she is saying at that moment, for the whole reel, changing with her words.
- **Logo:** the circle logo (`logo-circle.png`) in the top corner.
- **Music:** a light bed that never covers her voice.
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
- Logo 168 px wide, top right, 44 px from the side and 116 px from the top. It goes to the top left only if her face would come under it (`NW.logo`).
- Instagram's own caption and buttons cover the bottom of a reel. Keep words, faces and key action between y 960 and y 1540, and left of x 960. Let the background run to the bottom edge.
- Type: Baloo 2 ExtraBold for Hindi and Latin, Dela Gothic One (the logo's face) for big English words.
- Music: an original or licensed bed 18 LU under her voice, ducked while she speaks. No sound effects.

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
7. Check: `node aifilm/editor/anim/overlap.cjs <page> --size 1080x1920 --step 0.1`, and look at every storyboard frame yourself.
8. **Storyboard gate.** `ae anim-storyboard <edit> --name reel`, with a frame for every beat. Send low-resolution numbered frames (540x960) in an even grid, each with its time and her words. The logo is already on them so that she approves the exact picture. **Stop.**
9. On her OK, `ae anim-approve` with her exact words. For a correction, change only that part and show that part again.
10. Mix `raw/mix.wav` (her voice plus the bed), then `ae anim-render <edit> --name reel --audio raw/mix.wav`. Check lip-sync, loudness (-14 LUFS, -1 dBTP) and frames against the storyboard.
11. Deliver the MP4 only. Add a row to the log.

## Template
`template/` runs on the same page pipeline as the other editors. Its four scenes (lion and rabbit, loan, court, samosa) are demo art for the layout, not reel content. The two demo pictures are from `editor/library/stock/`: "Supreme Court of India, inside buildings 02" by Pinakpani and "Samosa with Chutney" by Gaurav Dhwaj Khadka, both CC BY-SA 4.0 from Wikimedia Commons, resized. The fonts are under the OFL.

## Log
| Date | Reel | Type and look | Her verdict |
|---|---|---|---|
