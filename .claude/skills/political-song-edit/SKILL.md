---
name: political-song-edit
argument-hint: "[make|teach] + rap song + clips/photos [+ 9:16|16:9] [+ Hindi|Roman]  OR  a political rap edit to learn from"
description: Political Song Editor - edit the owner's BJP and Modi rap songs from the owner's own clips and photos in the looks learned from the owner's samples - Look B red pop-poster (sample 2, 16:9; the owner's next song is made exactly in it) or Look A vintage B&W (sample 1) - (cuts on the beat, a new look on every chorus, halftone and red duotone face close-ups, freeze with movement, selective saffron colour, silhouettes, cutouts over a big faded face, collages, tilted photo cards, split frames, white tracking boxes on the body with zoomed insets, heavy rounded serif lyrics in saffron, maroon, black, white and pink landing on the sung word, vintage grain and light leaks). TEACH mode learns each new sample. Use when the owner says "political song editor", "rap song edit karo", "Modi rap video banao", or sends a political rap edit saying "isko seekho".
---

# Political song edit

Run the **political-song-editor** agent (`.claude/agents/political-song-editor.md`) with the owner's files and words. If the session does not list it, use `general-purpose` with "Read `.claude/agents/political-song-editor.md` and act as that agent".

## 1. Pick the mode
- **Teach:** the owner sends a reference edit. The agent follows its TEACH steps, updates `editor/styles/political-song/` and `SAMPLES.md`, and reports what it learned and what is still *not seen yet*.
- **Make:** the owner sends a rap song plus clips and photos. The agent follows its MAKE steps.

## 2. Collect, once (Make)
- The song (the owner's own) and its lyrics. Without lyrics, transcribe the song and have the owner confirm the words.
- The look: Look B (red pop-poster) for the owner's next song; after that, the look the owner names, asking if none is named.
- The size: 9:16 or 16:9. The lyric script: Devanagari or Roman. Ask if either is not given.
- All clips and photos. The editor uses only these; it never makes AI faces or AI video of a real person.

## 3. Build, check and show
- The plan, the pre-processed footage, the composition and the self-checks.
- Then the **storyboard**. Send it and **stop** until the owner approves. Record their words with `anim-approve`.

## 4. Render and deliver
- `anim-render` with the song. Compare with the storyboard. Send the video and one zip.
- Record any owner feedback with `/studio-learn` in the same turn.
