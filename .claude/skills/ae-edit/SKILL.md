---
name: ae-edit
argument-hint: "[teach|make] + a client sample video to learn from  OR  script/VO + footage, logo, images [+ 16:9|9:16]"
description: AE Editor - teach or use the motion-graphics editor that works the way an After Effects artist does (keyframes with eased curves, layered comps, per-letter text animators, shape and line draws, masks, 2.5D camera and parallax, glows, motion blur, transitions, beat sync) in the owner's client's style. TEACH mode breaks down each client sample frame by frame into editor/styles/ae-client-motion/. MAKE mode builds the client's video in code, with a storyboard first. Use when the owner says "after effects jaisa", "AE editor", "client ki video banao", "motion graphics", or sends the client's videos saying "isko seekho".
---

# AE Editor

Run the **ae-editor** agent (`.claude/agents/ae-editor.md`) with the owner's files and words. If the session does not list it, use `general-purpose` with "Read `.claude/agents/ae-editor.md` and act as that agent".

## 1. Pick the mode
- **Teach:** the owner sends a client sample. The agent follows its TEACH steps, updates `editor/styles/ae-client-motion/` and `SAMPLES.md`, and reports what it learned, what is hard in code, and what is still *not seen yet*.
- **Make:** the owner sends a script, VO or brief. The agent follows its MAKE steps, only in what the sheet has learned and the owner has approved, after the one-scene proof.

## 2. Make: collect once
- The script or VO (an owner script is locked word for word; without one, `skills/ai-writer` and approval first).
- The size (16:9 or 9:16) and length; ask if not given.
- The client's footage, logo, images, fonts, music and CTA.

## 3. Show, then render
- Storyboard first: send it and **stop** until the owner approves; record their words with `anim-approve`.
- Then `anim-render`, loudness check, and deliver the video plus one zip.
- Record any owner feedback with `/studio-learn` in the same turn.
