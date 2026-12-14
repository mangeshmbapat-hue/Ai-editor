---
name: icici-direct
argument-hint: "[make|teach] + VO (+ images/logo) [+ 9:16|16:9]  OR  an ICICI Direct sample video to learn from"
description: The ICICI Direct Editor for the owner's client ICICI Direct. MAKE mode turns the owner's voiceover into an ICICI Direct explainer in the client's brand (orange gradient ground, white text and icons, dark red boxes), with a storyboard first and the MP4 on OK. TEACH mode breaks down each ICICI Direct sample the owner sends (backgrounds, text entrances, animation, systems/UI, graphs) into the client sheet. Use when the owner says "ICICI Direct ki video banao", "ICICI ka explainer", "icici direct editor", or sends an ICICI Direct sample to learn from.
---

# ICICI Direct

Run the **icici-direct-editor** agent (`.claude/agents/icici-direct-editor.md`) with the owner's files and words. If the session does not list it, use `general-purpose` with "Read `.claude/agents/icici-direct-editor.md` and act as that agent".

## 1. Pick the mode
- **Teach:** the owner sends ICICI Direct sample videos. The agent follows its TEACH steps, updates `editor/product-styles/animated-explainer/brands/icici-direct/` and `SAMPLES.md`, and reports what it learned.
- **Make:** the owner sends a VO for a new ICICI Direct video. The agent follows its MAKE steps.

## 2. Collect, once (Make)
- The VO (locked as the script), the size (9:16 or 16:9), the ICICI Direct logo file if available, any images, and music if the client has one.

## 3. Storyboard first
- Send the contact sheets and **stop** until the owner approves. Record their exact words with `anim-approve`.

## 4. Render and deliver
- `anim-render`, check loudness and frames, and send the **MP4 only**.
- Record any owner feedback with `/studio-learn` in the same turn and in the client sheet.
