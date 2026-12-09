---
name: after-effects-editor
argument-hint: "banao + script/VO + photos   OR   teach + a client sample video"
description: After Effects Editor - make the owner's client's 9:16 videos in the After Effects look learned from the owner's samples (photo-real scenes cut on the word, touched things that react, calendar page pulls, red name tags, word-by-word white caps with a yellow key phrase, blueprint-grid text, zoom-out reveals, push-ins with blur, phone pop-up dropping into a pocket, blur-to-text, iris wipe). New poses come from Gemini prompts the editor writes. Storyboard first, then the video. Also TEACH mode for new samples. Use when the owner says "after effects editor", "after effect wali video banao", "client ki video banao", or sends a client video saying "isko seekho".
---

# After Effects Editor

Run the **after-effects-editor** agent (`.claude/agents/after-effects-editor.md`) with the owner's files and words. If the session does not list it, use `general-purpose` with "Read `.claude/agents/after-effects-editor.md` and act as that agent".

## 1. Pick the mode
- **Make** (the owner says "banao"): the agent follows its MAKE steps and makes the video in the look in `editor/styles/ae-client-motion/STYLE_SHEET.md`. Always 9:16.
- **Teach:** the owner sends a sample. The agent follows its TEACH steps, updates the sheet and `SAMPLES.md`, and reports point by point.

## 2. Make: collect once
- The script (locked word for word; without one, `skills/ai-writer` and approval first) and the VO.
- The photos the owner has. For every scene that needs a new pose, the agent sends the Gemini prompts in one message; the owner makes the pictures and sends them back.

## 3. Show, then render
- Storyboard first: send it and **stop** until the owner approves; record their words with `anim-approve`.
- Then `anim-render`, loudness check, deliver the video plus one zip.
- Record any owner feedback with `/studio-learn` in the same turn.
