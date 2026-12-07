# Client brand: ICICI Direct (animated explainer)

Owner rule 2026-12-07: every ICICI Direct video uses these colours. Values sampled from the owner's reference banner; machine-readable copy in `BRAND.json`.

| Role | Colour | Rule |
|---|---|---|
| Ground | orange gradient `#ED7F22` (top) → `#EA7C22` → `#E16A25` → `#D75624` (bottom) | the only background, every scene; light movement comes from soft white glows and drifting particles, never a new ground colour |
| Text | white `#FFFFFF` | all text white; emphasis by weight, size, a soft white glow, or white on a red carrier |
| Icons | white `#FFFFFF` | white line icons (5-7 px strokes at 1080p) or white solids |
| Boxes | dark red `#932C21` (button pixel `#962B1F`, average `#912D23`), shadow `#6E1F17` | every box, card, chip, pill, chart panel, button and label carrier |
| Charts | white lines and bars, white grid at 25-35 % | in a red panel or on the orange; green/red candles are replaced by white (up) and red-box (down) bars |
| Imagery | realistic soft cutouts (gold coins, money bags, buildings, people) | keep their natural colours; no text on any image |

Wipes: a red `#932C21` circle wipe, orange ground underneath. One type family, bold geometric sans. Built on look A's structure (`../../STYLE_SHEET.md`), recoloured to this brand.
Aspect: set per video; the first ICICI Direct video (2026-12-07) is 9:16, 1080x1920.

## Motion (owner, 2026-12-07)
- Fast in, late out: every text, icon, graph and image enters quickly on its word with a clear entrance (pop, rise, draw-on, counter), then holds until the scene change so it can be read; nothing leaves early.
- Risk and warning scenes: a red siren light behind the warning icon (a rotating red beam plus a pulsing red glow).

## Owner corrections after the first render (2026-12-07, newest wins)
- Hold every slide until it is readable; never transition early. Merge beats so content stays on screen.
- No overlap between consecutive slides: the outgoing slide is fully gone before incoming text/icons appear, or a clean wipe. Never two texts superimposed.
- Graphs grow upward from on the white baseline; nothing from below it.
- More icons: revenue gets cash/rupee-note/wallet icons, profit coins, shares certificates.
- Backgrounds vary: split slides (white lower half, orange top; white text only on the orange or on red boxes, red tags and red chart lines on the white), full orange slides, and every 3-4 slides the real telecom-tower photo large at about 10 % opacity merged into the ground. Other background imagery only when it matches the VO at that moment.
- Charts creative: 3D gradient bars, icons on top, glow, value tags, people stacking. Certificates look real (double border, gold seal, depth, fan). Checklist items get an animated green tick (#2EAD5B) in a side column (owner exception).
- Deliver the MP4 only.

## Living motion (owner, 2026-12-07, storyboard v2 approval)
- The tower photo layer moves very slowly for its whole section: scale 1.00 to 1.06, a small upward and sideways pan, linear.
- Every held element (text block, chip, card, icon ring, badge, photo) floats gently while on screen (about 3 px sideways and 6 px vertical, 3-5 s cycles, each on its own phase), on the CSS `translate` property so entrances, holds and exits stay exactly as approved. Bars and other SVG parts on a baseline never float.
- No wipe covers readable text: the outgoing scene's content blurs out just before its wipe disc starts; the wipe's orange cover clears before the next slide's first text comes up.
