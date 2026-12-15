---
name: icici-direct
argument-hint: "[make|teach] + VO (+ images/logo)  OR  presenter footage + script + treatment (SHOOT)  OR  an ICICI Direct sample video to learn from"
description: The ICICI Direct Editor for the owner's client ICICI Direct. MAKE mode turns the owner's voiceover into an ICICI Direct explainer in the client's brand (orange gradient ground, white text and icons, dark red boxes), with a storyboard first and the MP4 on OK. Two formats: ANIMATION (pure animation on a VO) and SHOOT (presenter footage + script + treatment: subtitles on a white strip, smooth splits with animation on top, animation-only lines). TEACH mode breaks down each ICICI Direct sample the owner sends (backgrounds, text entrances, animation, systems/UI, graphs) into the client sheet. Use when the owner says "ICICI Direct ki video banao", "ICICI ka explainer", "icici direct editor", or sends an ICICI Direct sample to learn from.
---

# ICICI Direct

Run the **icici-direct-editor** agent (`.claude/agents/icici-direct-editor.md`) with the owner's files and words. If the session does not list it, use `general-purpose` with "Read `.claude/agents/icici-direct-editor.md` and act as that agent".

## 1. Pick the format
- **ANIMATION**: a VO or script with no presenter footage. Uses `STYLE_SHEET.md` and `BRAND.json`.
- **SHOOT**: footage of a presenter (with the client's script and a treatment per line: FULL / SPLIT / ANIM). Uses `editor/product-styles/animated-explainer/brands/icici-direct/SHOOT.md`. Footage of a presenter always means SHOOT.

## 2. Pick the mode
- **Teach:** the owner sends ICICI Direct sample videos. The agent follows its TEACH steps, updates `editor/product-styles/animated-explainer/brands/icici-direct/` and `SAMPLES.md`, and reports what it learned.
- **Make:** the owner sends a VO (ANIMATION) or presenter footage + script + treatment (SHOOT) for a new ICICI Direct video. The agent follows the MAKE steps for that format.

## 3. Collect, once (Make)
- ANIMATION: the VO (locked as the script), the ICICI Direct logo file if available, any images, and music if the client has one. Size is always 9:16.
- SHOOT: the presenter footage, the client's script, the treatment per line (FULL / SPLIT / ANIM), product pictures. Do not add the logo, the handle or the footer or disclaimer text unless the owner asks and supplies them.

## 4. Storyboard first
- Send the contact sheets and **stop** until the owner approves. Record their exact words with `anim-approve`.

## 5. Render and deliver
- `anim-render`, check loudness and frames, and send the **MP4 only**.
- Record any owner feedback with `/studio-learn` in the same turn and in the client sheet.
