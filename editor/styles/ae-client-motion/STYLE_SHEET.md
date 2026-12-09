# Style sheet: AE client motion

Slug `ae-client-motion` · family **motion graphics** · owner: AE Editor (`.claude/agents/ae-editor.md`).

The owner's client makes all their videos in After Effects. This sheet records that client's style so the AE Editor can rebuild it in code. Started 2026-12-09. Everything here must come from the owner's samples (`SAMPLES.md`); anything marked *not seen yet* is learned from a sample, never guessed. **Status: no samples yet, not approved.**

## 1. Keyframes and easing
*not seen yet*

## 2. Layers and composition
*not seen yet*

## 3. Text animation, type and colour
*not seen yet*

## 4. Shape layers
*not seen yet*

## 5. Masks and mattes
*not seen yet*

## 6. Camera and depth
*not seen yet*

## 7. Effects
*not seen yet*

## 8. Transitions
*not seen yet*

## 9. Timing, music and SFX
*not seen yet*

## Move library
One row per move learned, with exact values so MAKE can reuse it.

| Move | Seen in | Duration (frames @ fps) | Values | Easing | Notes |
|---|---|---|---|---|---|

## What code can and cannot rebuild
- Can: 2D and 2.5D keyframed motion with any easing curve, per-letter and per-word text animators, trim-path line draws, shape and mask reveals, parallax camera moves, blur, glow, motion blur, grain, light leaks, transitions, beat-synced timing.
- Hard or not possible here: rendered 3D models (Element 3D, Cinema 4D), camera tracking on moving footage, frame-accurate rotoscoping of complex footage, third-party plugin looks (Trapcode Particular and similar) only as close approximations.
