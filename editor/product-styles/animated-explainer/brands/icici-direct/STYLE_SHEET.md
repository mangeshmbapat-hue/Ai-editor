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

Format note (owner, 2026-12-15): these dark red `#932C21` boxes are for the ANIMATION format. In the SHOOT format (presenter footage) boxes are orange `#ED6324` with a white border, per `SHOOT.md`.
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

## Client sample s1: "Understanding Commodity Expiry: End of Settlement (EOS)" (taught 2026-12-14)

Owner, 2026-12-14: "ye lo isme ek ek chiz note kro box color animation transition aese bhi rkhna": use this sample's boxes, colours, animation and transitions in ICICI Direct videos as well, alongside our own creativity. Study folder `projects/_style-lab/icici-direct/s1/` (not committed). The sample is 9:16, 720x1280, 30 fps, 53.1 s: body 0-40.0 s, end card 40.0-46.6 s, disclaimer 46.6-53.1 s. Its VO is a Spanish dub (Whisper large-v3-turbo detects `es`) while every on-screen word is English, so the visuals were timed to another language track; word-sync figures below are against the dub and are approximate (±0.3 s). Pixel sizes are measured at 720 wide, then given ×1.5 for 1080 wide.

### Measured facts
**Scenes and cuts** (`analyze-style`, threshold 0.2, plus 30 fps strips)
| # | Time | Scene | Ends with |
|---|---|---|---|
| 1 | 0-1.10 | Title card: "Understanding / **End of Settlement (EOS)** / in Commodity Trading", 3D render of a desk calendar ("Contract Expiry", 28 circled) on orange podium blocks with gold bars, an oil can, copper pipes, a grain sack and wheat; deeper red-orange ground | hard cut |
| 2 | 1.10-8.97 | Header "COMMODITY TRADING": 4 commodity icon discs → calendar card → Stage track → two red pills | hard cut (old content gone in 1 frame, header stays) |
| 3 | 8.97-18.0 | Same header: 3-step flow (Trading Session in Progress → Reaches EOS Checkpoint → Expiry), "MOVING TOWARD EXPIRY" timeline card, 3 big icon discs (EOS TIMELINE, MARGIN REQUIREMENTS, CUTOFF TIMINGS), red label "EOS - END OF SETTLEMENT" | label-rise wipe (18.0-19.1) |
| 4 | 18.9-28.72 | Red header "EOS - END OF SETTLEMENT": 4 stacked white cards, each with an orange icon disc and an animated progress track | hard cut |
| 5 | 28.72-40.03 | Same red header: 3-column table + red "Please note" panel + "LINK IN DESCRIPTION" pill (36.0) | hard cut |
| 6 | 40.03-46.6 | End card: ICICI Direct logo disc, "ICICI Direct" + verified tick, white YouTube bar (like, SUBSCRIBE, share, bell) with a cursor clicking | light-leak flash (46.5-46.9) |
| 7 | 46.6-53.1 | "DISCLAIMER" + full legal text, white on orange | end |
Shot lengths 1.1 / 7.9 / 9.0 / 9.7 / 11.3 / 6.6 / 6.5 s: very few cuts (0.75 per 10 s); each scene *builds up* over 8-11 s and holds everything until its cut.

**Colours** (PIL medians on full-res frames)
| Role | Hex | Where, share |
|---|---|---|
| Ground (body, end card, disclaimer) | `#EB791B` flat; top band `#DF6619` at y≈110 fading to `#E97719` by y≈250; bottom edge `#EE863B` | about 37-50 % of every body frame |
| Bokeh rings on the ground | `#EF8636`-ish soft discs/concentric rings, top-right and bottom-left corners, low contrast | always; drift slowly |
| Title-card ground | `#E46419` (top) → `#DD5C1A` → `#BE380F` → `#B52625` (bottom-right) | title only |
| Title highlight bar | `#8C241A` (≈ our `#932C21`), white text | title only |
| Client crimson carriers | `#BE2728`: red header bar, calendar header band, table header row, "Please note" panel, "How/When you trade" pills, YouTube subscribe button | about 10 % |
| White cards and pills | `#FFFFFF`; cards have a faint warm fade to `#FFF8F3`; empty track `#FAE3D1` | about 17 % (analysis palette `#F5E5DE`) |
| Text on white | maroon `#8A0F17` (titles, header "COMMODITY TRADING" reads `#AF2329`), very dark maroon `#46060F` (body), grey `#353432` (timeline body), amber `#C07022` (values: "Expiry Day", "Prior to last 3 trading days", weekend dates) | inside white cards only |
| Text on orange or red | white `#FFFFFF` | header bar, flow labels, italic icon labels, pills, footer, disclaimer |
| Icons | red/maroon glyphs (`#8A0F00`-`#9D1A20`) with orange fills inside white discs; white glyphs on orange discs (`#F49845` centre, white 3 px ring) | |
| Progress tracks | gradient `#EBAF7B` → `#DE7D1F` → `#A52F1C` (light orange to red), dots `#BC353A` with white rim | scene 4 |
| Header divider line | `#DB630F` hairline from both frame edges into the header bar | every header |
| Table rules | `#EBCDAA` | |

**Carriers and boxes** (720 px → 1080 px)
- Header bar (scenes 2-3): white, 548×76 (822×114), corner radius ≈6 (9), 2 px maroon border, centred at y≈172 (258); text bold uppercase maroon, cap height ≈30 (45). A hairline in `#DB630F` runs from each frame edge into the bar.
- Red header bar (scenes 4-5): `#BE2728`, 618×66 (927×99), radius ≈6, thin cream border, a soft bevel/inner light, bold uppercase white text with a faint drop shadow, same hairline to the edges.
- Info cards: white, 550 wide (825), 126 tall (189), radius ≈22 (33), soft warm drop shadow, 28 (42) gap; left an orange disc ≈76 (114) with white glyph and white rim; title maroon semibold ≈20 px (30); a progress track under the title with "Actively traded" (grey-maroon small) at the start and the end label in bold maroon.
- Calendar card: white, radius ≈24, `#BE2728` header band with white bold "Contract expiry", two white ring tabs on top, a second translucent white sheet rotated ≈4° behind it; weekday letters and weekend dates amber, weekdays maroon, the key date in a solid orange disc `#EE7C1A` with white numeral.
- Icon discs: white, ≈125 (188) diameter, thin orange inner ring, soft shadow; glyph in red/orange flat-with-shading style (gold bars, flame, oil barrel, copper pipe bundle, calendar-tick, percent, clock).
- Pills: `#BE2728` fully rounded, ≈62 (93) tall, white icon disc on the left, white text; the Stage pill is white with maroon text on a white track ending in a white flag disc.
- Table: white, radius ≈14 (21), `#BE2728` header row with white bold column heads, 3 columns (Category in maroon bold, variants in dark maroon regular, values in amber bold), `#EBCDAA` row rules; under it a `#BE2728` "Please note:" panel, radius ≈12, white bullets.
- "LINK IN DESCRIPTION": white bar like the header bar, maroon bold uppercase, hairline to the edges.

**Type**: one rounded geometric sans (Gilroy/Poppins-like). Headers bold uppercase; title "Understanding" regular sentence case over a bold highlight-bar line; card titles semibold title case; icon labels **bold italic uppercase white**, two lines (EOS / TIMELINE); body small regular. Only white text sits on the orange ground.

**Persistent elements**: ICICI Direct logo top-left in a red pill with a soft glow, ≈230×48 (345×72), on every frame including the title card and end card; SEBI line bottom-left ("Name of stock broker as registered with SEBI: ICICI Securities Limited / SEBI Registration number: INZ000183631"), white ≈14 px (21), on every frame except the title card.

**Entrances** (30 fps strips)
| Element | Move | Duration | Against the word |
|---|---|---|---|
| 4 commodity icon discs | slide in horizontally from outside the frame (left column from the left, right column from the right), ease-out, slight settle | 1.11-1.45 (≈0.35 s) | ahead of "materias primas" (1.84) |
| Calendar card | rises from ≈80 px (120) below with fade from ≈30 %, ease-out; at the same time the 4 icons shrink to ≈60 % and slide up into a row of four to make room | 2.95-3.50 (0.55 s) | "vencimiento" 3.00 |
| Key date "28" | orange disc pops in behind the numeral | 4.0-4.4 | "fecha … calendario" 3.98-4.44 |
| Stage track + flag | fades in | 4.2-4.4 | |
| "Stage" pill | grows from the left along the track | 5.6-5.9 | "etapa" 5.92 |
| Two red pills | fade + rise ≈20 px, the pair together | 7.1-7.8 | "cómo / cuándo" 6.94-7.30 |
| Timeline card | fade + rise | 8.97-9.5 | "A medida que" 8.80 |
| Flow steps | disc fades in, arrow draws left→right, next disc, 0.4-0.6 s apart | 9.0-10.5 | ahead of "vencimiento" 11.10 |
| Timeline dots/fill | track fills left→right, dots appear on it | 10.6-11.4 | |
| 3 big icon discs + italic labels | pop in one by one, 0.2 s stagger | 11.6-12.1 | "reglas … específicas" 12.24-13.12 (ahead) |
| Red label "EOS - END OF SETTLEMENT" | fade + small rise in the empty space under the icons | 15.6-15.9 | "EOS" 15.78 |
| 4 info cards | fade from ≈30 % + rise ≈30 px (45), stacked top to bottom | 19.0, 19.3, 19.7, 20.2 starts; each ≈0.45 s | "Dependiendo del contrato" 18.80-19.48 |
| Progress tracks in cards | fill left→right one card after another, the end label fades in as the fill arrives | 21.0-24.4, ≈0.7 s each | "antes de los últimos días … un día antes … mismo día" 22.0-27.4 |
| Table | appears on the cut with a short rise + fade; "Please note" panel fades in after | 28.72-29.2; panel 28.8-29.4 | "Consulte esta tabla" 28.84 |
| "LINK IN DESCRIPTION" | fade + rise | 36.0-36.3 | "clic … enlace" 36.86-37.36 (0.8 s ahead) |
| End card | logo disc + name in place; the white bar's red SUBSCRIBE button expands from a dot (40.3-41.0); a hand cursor clicks like, SUBSCRIBE (turns grey "SUBSCRIBED"), bell | 40.0-44.5 | "dele me gusta, comparta, suscríbase … campana" 41.9-44.7 |

**Exits and transitions**
- No animated exits: everything holds until the scene ends, then leaves on a hard cut (1 frame) while the header and logo stay. Content builds up inside one scene, so a scene grows from 1 to 4-6 elements before it cuts.
- **Label-rise wipe** (17.98-19.10, ≈1.1 s, ease-in-out): the red "EOS - END OF SETTLEMENT" label that came up at the bottom of scene 3 slides up to the header position; the old content is erased as the label passes it (content below the label is gone, content above remains), and at the top it covers the white "COMMODITY TRADING" header and becomes the new red header. The next scene's cards start fading in under it from 18.9. It names the new section and transitions in one move.
- **Light-leak flash** (46.5-46.9, ≈0.4 s): a yellow-white film burn sweeps over the end card to full white, then clears into the disclaimer.
- No circle wipes, no slides of whole scenes, no zooms.

**Living motion and camera**: held cards, icons, tables and headers do not move (frame difference 0.25/255 over 3 s); only the bokeh rings in the ground drift slowly. No camera moves. The title card is a static frame (difference 0.01).

**Systems/graphs in this sample**: no app or trading-terminal screens and no bar/line charts. Data is shown as infographic UI: a calendar card, a stage track with a flag, step flows with arrows, timeline tracks with dots, progress-track cards and a red-headed table.

**Audio**: no music under the title card (−91 dB); from the first scene a soft music bed sits under the VO (gaps −27 to −30 dB mean, VO −17.8 LUFS integrated, true peak −2.3 dBTP, LRA 4.4); a louder gap before the disclaimer (−23 dB) suggests a riser into the flash. VO pace 3.6 words/s (Spanish dub). The VO reads the CTA ("like, share, subscribe to ICICI Direct, press the bell") and the risk line ("investments in the securities market are subject to market risks, read all the related documents carefully before investing").

### Observations (how to use it)
- Their structure is "one section header + a building infographic": the header bar stays, the content area fills step by step on the words, and a section change is a hard cut or the label-rise wipe. This fits the owner's fast-in, late-out rule and the no-overlap rule naturally.
- The label-rise wipe is the most reusable transition: a new section name appears as a red label at the bottom of the current scene on its word, then rises to become the next header.
- Their kit for data: calendar with a highlighted date, step flow with arrows, progress-track cards, 3-column table with a red header row and a red "Please note" panel. Use these for dates, processes, rules and comparisons; keep our creative 3D charts for numbers.
- Commodity icon set: gold bars, flame (energy), oil barrel, copper pipe bundle, lightning (electricity), arrows up/down (options).
- Every video ends: CTA end card (logo, name, subscribe bar, cursor clicks) → light-leak flash → DISCLAIMER card read by the VO. The SEBI line stays on screen through the body.
- Cover/title card: a realistic 3D product render on orange podium blocks with a three-line title (regular / bold on a red highlight bar / regular).

### Where s1 differs from the owner's 2026-12-07 rules (pending the owner's answer; owner rules stay the default until then)
1. **Box colour.** The client's main boxes are white cards with maroon text and red headers; the owner's rule is every box dark red `#932C21` with white text. Recommendation: allow the client's white card kit (white card, `#BE2728` header band or header bar, maroon `#8A0F17` text, amber `#C07022` values) for calendars, info cards, tables and timelines, because the owner said "box color … aese bhi rkhna"; keep dark red `#932C21` carriers for chips, tags, title bars and chart panels, and keep white text everywhere on the orange.
2. **Red tone.** The client's crimson is `#BE2728`, brighter than our `#932C21` (which matches only their title highlight bar `#8C241A`). Recommendation: use `#BE2728` for headers, table heads, note panels and pills in s1-style scenes, `#932C21` for the rest.
3. **Text colour.** Inside white cards the client uses maroon, amber and grey text. Recommendation: allowed only inside white cards; on the orange ground and on red carriers text stays white.
4. **Icons.** The client uses red/orange glyphs inside white discs. Recommendation: allowed only inside white discs; icons directly on the orange or on red stay white.
5. **Idle motion.** The client's held elements are static. Keep the owner's rule (gentle float on every held element); it does not change layout or timing.
6. **Ground.** The client's ground is flat `#EB791B` with a darker top band and drifting bokeh rings, not our deeper bottom gradient. Both are orange; add theirs as a ground variant.
7. **Transitions.** The client uses hard cuts, the label-rise wipe and a light-leak flash, no circle wipes. Not a conflict ("aese bhi rkhna"): add them beside our red circle wipe, still never covering readable text.
8. **Logo.** Their logo is on every frame; our rule is the ICICI Direct logo only from a file the owner supplies. Ask the owner for the logo file before using it.

## Client sample s2: "Your watchlist, customised to your preferences" (taught 2026-12-14)

Owner, 2026-12-14 (Hindi, translated): "See how the LAPTOP is used and how the TEXT comes in: the text FONT, COLOUR, ANIMATION; the animation at the START; and how, when one thing comes out/pops forward, they BLUR the slide behind it while the animation behind keeps running. Note all of it and put it in our skill." Use the laptop (computer) scenes, the text style and the pop-over-blur from this sample in ICICI Direct videos, alongside our own creativity. Study folder `projects/_style-lab/icici-direct/s2/` (not committed): 30 fps frames `f30/`, sheets `sheets/` (`o30_*.png` opening and transitions, `ui5_a/b.png` screen UI, `pop_blur_steps.png`, `type_crops.png`), key frames `key/`, transcript `tr/`.
The sample is 9:16, 720x1280, 30 fps, 37.3 s: title card 0-2.03, body 2.03-30.9, CTA 25.4-30.9, light-leak flash 30.70-31.55, disclaimer 31.0-37.3. The VO is a Bengali dub (Whisper transcribes it as `hi` in Devanagari) while every on-screen word is English; word times below are against the dub (±0.3 s). Pixel sizes are measured at 720 wide, then ×1.5 for 1080 in brackets. The "laptop" the owner names is a desktop monitor (iMac-style); the recipe works for a laptop too.

### Measured facts
**Scenes and cuts** (`analyze-style` threshold 0.2 finds cuts at 2.03 and 6.23 only; 0.54 cuts per 10 s)
| # | Time | Scene | Ends with |
|---|---|---|---|
| 1 | 0-2.03 | Static title card: "Customise / **Your Watchlist** / on ICICI Direct" over a front-on monitor showing the watchlist settings panel with the cursor on Apply; ground gradient with faint candlestick chart lines at the edges | hard cut |
| 2 | 2.03-6.23 | Opening hook: 8 stock ticker cards fly in, then the headline "TIRED OF COMPLEX WATCHLISTS?" comes forward while the cards behind blur, wash lighter and keep tumbling (**pop-over-blur**) | hard cut |
| 3 | 6.23-25.07 | Product scene: white "INTRODUCING" label + hairline (on the cut), monitor rises in; title on the screen pops out of the monitor into a red box; the screen then demos the web platform (table, zoom into settings, toggles, drag, Apply, zoom out); "NEVER MISS A MARKET MOVE AGAIN!" rises onto the screen | fade to orange (25.07-25.53) |
| 4 | 25.2-27.85 | Logo moves from top-left to centre; "APPLY THE FILTERS & TRACK YOUR STOCKS YOUR WAY!" | glitch text swap (27.83-28.10) |
| 5 | 28.10-30.9 | "TRY THE NEW / **ICICI DIRECT WEBSITE** / NOW!" under the centred logo | light-leak flash (30.70-31.55) |
| 6 | 31.0-37.3 | "DISCLAIMER" + full legal text, white on orange, read by the VO | end |

**Colours** (PIL on full-res frames)
| Role | Hex | Where |
|---|---|---|
| Body ground | flat `#EB7A1C`; dark top band `#CF4A22` at y=10 fading to `#E37019` by y≈150 | scenes 2-6 |
| Bokeh spheres | large soft shaded orange balls (highlights ≈`#F08A3A`), top-right and bottom-left, drifting slowly (corner difference 2-5/255 over 2 s) | every body frame |
| Title-card ground | `#ED8026` (top) → `#E6732A` → `#D95E2D` (mid) → `#CE4A30` → `#C23735` (bottom), faint lighter candlestick bars and arcs at the edges | title only |
| Title highlight bar | `#9B3530` (≈ our `#932C21`), white text | title only |
| Crimson carriers | red title box `#BD2929`; INTRODUCING label border `#AB1F28`; hairline `#971B00`-`#AC3400` (2 px) | scene 3 |
| Crimson text | headline `#B12A31`; "NEVER MISS…" `#B12A33` on white; "ICICI DIRECT WEBSITE" `#C13225` directly on orange | scenes 2, 3, 5 |
| White label | `#FFFDFA` with `#AB1F28` 2-3 px border | INTRODUCING |
| Ticker cards | white `#FFFFFF`-`#F7FAF3`, letter disc and price `#B12A31`, orange change chip `#EA7A1D`, sparklines orange/maroon | scene 2 |
| Monitor | bezel `#0A0809`, silver chin `#DFDFDF` with a soft vertical gradient, stand `#99989B`, soft contact shadow | scenes 1, 3 |
| Screen UI | white table, brand-red top bar `#B9312A`, orange toggles/Apply button `#EB7A1C`, green/red figures | scenes 1, 3 |

**Type**: one geometric sans, most likely **Mulish** (spurless G, round C/O, flat-topped A; alternative Nunito Sans). Title card: "Customise" and "on ICICI Direct" Mulish Regular/Medium sentence case, cap height ≈30 px (45); "Your Watchlist" Mulish ExtraBold ≈34 px (51) white on a `#9B3530` highlight bar 440×101 (660×152) with radius ≈8. Headlines are **Black/ExtraBold uppercase**, 2-3 short lines, centred, tight leading (≈1.0), ≈77 % of frame width: "TIRED OF COMPLEX / WATCHLISTS?" cap height ≈36 (54); "WATCHLIST" ≈60 (90) over "CUSTOMISATION" ≈40 (60) in the red box (two sizes, same weight); "APPLY THE FILTERS / & / TRACK YOUR STOCKS / YOUR WAY!" ≈34 (51) white; "INTRODUCING" ExtraBold ≈30 (45) crimson in the white label. "DISCLAIMER" Regular ≈40 (60). Disclaimer body and footer Regular ≈13 px (20). No outlines; a very soft shadow only on the red box and labels.

**Persistent elements**: ICICI Direct logo top-left in its red pill with a soft glow (on the title card larger, ≈300×55); bottom-left footer from 2.03 to the end of the body: "Disclaimer: The securities are quoted as an example and not as a recommendation. / Name of stock broker as registered with SEBI: ICICI Securities Limited / SEBI Registration number: INZ000183631" (3 lines, white); on the disclaimer card only the last two lines.

**Opening (frame by frame, 30 fps)**
| Time | What happens | VO |
|---|---|---|
| 0-2.03 | Static title card (frame difference ≈0); no VO and no music until 1.6 (−91 dB) | VO starts 1.70 |
| 2.03 | Hard cut to the plain body ground, logo + footer already there | "संख्यार" 2.42 (numbers) |
| 2.07-2.80 | 8 ticker cards (NIFTY 50, SENSEX, RELIANCE, TCS, HDFCBANK, INFY, ICICIBANK, SBIN) slide in from the right edge, top card first, ≈0.07 s stagger, strong horizontal motion blur, ease-out; lower cards land a little more to the right (a diagonal staircase) and stay out of focus longer (depth of field) | "भीड़े" 2.88 (crowd) |
| 2.40-6.2 | Card prices and % chips **tick** to new values every few frames (24,807.33 → 24,797.31 → 24,792.33) | |
| 2.97-3.70 | Headline letters appear **one at a time in random order** (each ≈2 frames fade/pop, no movement), complete at 3.70 | "क्लान्त" 3.24 (tired) |
| 3.07-3.20 | Background blurs: Gaussian σ 0 → ≈2.5 px (720) in 0.13 s, reaching σ ≈3.5-4 px (≈6 px at 1080, CSS `blur(6px)`) by 4.0 | |
| 3.1-6.2 | Behind the sharp headline the cards keep moving: they multiply, tilt to about −15° and stream diagonally in depth (3D tumble), a ghost price-table texture appears in the ground, and the scene washes ≈15-20 % lighter (orange `#E8791C` → `#E77F47`); no darkening | "शेयरेर गतिविधि मिस" 4.22-5.34 |
| 3.70-6.23 | Headline holds 2.5 s, static, then a hard cut | |

**Pop-over-blur (the owner's "blur the slide behind")**: the front element (here the headline) never moves or scales; it is the background that changes: blur from 0 to `blur(4px)` in 0.13 s, then to `blur(6px)` over the next ≈0.8 s (1080 values), plus a white wash of 15-20 %, while the background animation keeps running underneath at full speed. Nothing darkens. The front text is crimson `#B12A31` on that lightened blur, without a box. The blur does not release: the scene leaves on a hard cut after a 2.5 s hold.

**Laptop / monitor scene (scenes 1 and 3)**
- The device: a front-on, flat (2D, no perspective tilt) silver desktop monitor, black bezel, thick silver chin, short stand and base with a soft oval contact shadow. Width ≈580 px of 720 (870 of 1080, 81 %), screen ≈575×275 (862×412), placed in the lower middle (screen top at y≈515 of 1280, 40 %).
- Entrance: on the 6.23 cut the monitor rises from below the frame (screen top at y≈664 at 6.30) with a long ease-out (expo): y 664 → 541 (6.9) → 505 (7.4) → 489 (7.9) → 486 (8.1), ≈1.8 s, no scale and no rotation. The "INTRODUCING" label and its hairline are on screen from the first frame of the cut.
- Screen title → red box: at 6.23 the screen shows only "WATCHLIST / CUSTOMISATION" in crimson on white. At 8.97-9.40 the title slides up out of the screen (clipped by the bezel) while a crimson `#BD2929` box with the same words in white rises out from behind the top of the monitor and settles above it (≈455×115, 683×173 at 1080), ease-out, 0.43 s; the screen meanwhile switches to the watchlist table. VO "customisation" 8.82.
- Screen content: the client's own web platform (red top bar with logo, NIFTY/BANK NIFTY chips, search; tabs; a dense table of symbols with LTP, % change, bid/offer, high/low, volume; green and red figures).
- UI animation inside the screen (the monitor stays still; only the screen content moves):
  - 10.0-10.4 and 22.0-23.0: hovering a row shows a small action bar (green B, red S, chart icons) on that row.
  - 11.4-11.8: **zoom inside the screen** ≈1.6× towards the right side, on "filter" 11.44, onto the "Watchlist" column-settings panel (list of columns with orange toggles, Reset and orange Apply buttons).
  - 13.8-15.6: a white arrow cursor moves to toggles and clicks them; each toggle flips orange → grey in ≈0.1 s; the table columns update. VO lists columns (LTP, % change, Open, High, Low, Volume) 14.1-18.2.
  - 16.2-16.8 and 20.6-21.2: cursor clicks Apply (button flashes); table values refresh.
  - 18.4-19.8: drag to reorder: the cursor drags the "High" row from the bottom to the top of the list; rows shift to make room.
  - 21.2-21.8: zoom back out to the full table, on "एक नज़रे देखुन" (see at a glance) 21.78.
  - Table numbers keep ticking throughout.
- 23.0-23.4: the screen goes white and "NEVER MISS A / MARKET MOVE / AGAIN!" (crimson Black caps, ≈28 px cap at 720) rises from the bottom of the screen, clipped by the bezel, ease-out 0.4 s; holds 1.7 s. VO "बाज़ारेर कोनो गतिविधि" 22.60, "मिस" 24.32.
- Exit 25.07-25.53: the whole scene (labels, box, monitor) fades to the orange in 0.45 s, the screen going pink first; at the same time the logo pill moves from top-left to the centre and scales ≈1.6× (25.2-25.9, ease-out).

**Text animation, rest of the film**
- Scene 4 text: fades in from blurred and transparent to sharp while rising ≈15 px (25.5-26.0, 0.5 s); holds 1.9 s.
- Glitch swap 27.83-28.10 (0.27 s): RGB-split fringes (cyan/yellow) and horizontal slice displacement; old and new text interleave in slices, then the new text is clean. VO "ICICI Direct-er नतुन website" 28.64: the new text lands 0.5 s before its words.
- Light-leak flash 30.70-31.55: a warm yellow-white burn grows from the left to near white at 30.93 (mean RGB 254,253,201), the disclaimer card is already underneath as it clears (same as s1).

**Timing against the VO**: every new element lands on or up to 0.5 s before its spoken phrase; holds run 1.7-2.5 s for headlines and 14 s for the UI demo; nothing leaves before the scene ends. VO pace ≈2.8 words/s (Bengali dub). The cuts land on the start of a VO phrase.

**Audio**: title card silent; then music bed under the VO (−19.7 dB mean over the demo), integrated −16.7 LUFS, true peak −0.0 dBTP, LRA 2.1 LU. The VO reads the risk line on the disclaimer.

**Graphs**: none; only sparklines on ticker cards and live-ticking numbers.

### Observations (how to use it)
- **Laptop UI scene recipe.** A clean front-on device (laptop or monitor) in the lower 55 % of a 9:16 frame, white label with hairline above it, rises in with a 1.8 s expo ease-out on a hard cut. The product name starts *on the screen*, then pops out of the top of the device into a crimson box above it as the screen switches to the UI. Then animate only the screen: hover bar on a row, zoom inside the screen onto the feature on its word, cursor clicks that flip toggles, drag to reorder, Apply, zoom out on "at a glance", and finish with a white screen whose tagline rises from the bottom edge. Build the UI ourselves in HTML (our own generic, brand-coloured watchlist/order screens) unless the owner supplies real ICICI Direct screenshots.
- **Pop-over-blur recipe.** Background layer (live animation: cards, tickers, charts) runs continuously; on the word, the front element appears and the background layer gets `filter: blur()` 0 → 4 px in 0.13 s, then 6 px over 0.8 s (1080), plus a 15-20 % white wash, no darkening, no stop of its animation. Hold the front element ≥2 s; leave on a hard cut or, in our films, a blur-out then cut. Use it for hooks and questions ("Tired of…?") and for any callout that must be read over a busy scene.
- **Letter-random reveal** for hook questions: letters appear one at a time in random order over ≈0.7 s.
- **Ticker cards**: white rounded cards with a letter disc, name, exchange, sparkline, price and a change chip; fly in from the right with a 0.07 s stagger and keep ticking.
- **Text kit**: Mulish (Black for headlines, Regular for supporting lines), uppercase 2-3-line stacks, one key word or phrase on a red bar or in a red box, white label with crimson border for kickers ("INTRODUCING").
- **Ending**: logo moves to centre → benefit line → glitch swap → CTA line → light-leak flash → disclaimer card read by the VO (s1 and s2 agree).

### Where s2 differs from the owner's rules (pending the owner's answer; owner rules stay the default until then)
1. **Crimson text.** The client sets text crimson on the whitened blur ("TIRED OF…"), on the white screen ("NEVER MISS…") and once directly on the orange ("ICICI DIRECT WEBSITE"). The owner's rule is all text white. Recommendation: crimson text only on white surfaces (screens, cards, labels) and on a pop-over-blur backdrop washed light enough to read; on the orange ground text stays white, and the key phrase goes on a red bar instead of turning crimson.
2. **Glitch swap superimposes two texts** for 0.27 s, against "never two texts superimposed". Recommendation: glitch the old text out fully, then glitch the new one in (no shared frame), ≈0.15 s each.
3. **Client UI and stock names.** Their screens are the real ICICI Direct platform and the cards name real stocks. Recommendation: rebuild a generic UI ourselves in brand colours (no copied screenshots) unless the owner supplies screenshots for the client's own video; stock names and prices only as examples, always with the footer line "The securities are quoted as an example and not as a recommendation".
4. **Device colours.** The monitor is silver/black, the UI white with green/red figures. Recommendation: allowed as a realistic object (like the natural colours of photos); every box *we* add around it stays red.
5. **Static holds.** The monitor and labels do not float. Keep the owner's float rule but move the whole device group together (screen, cursor and all) so the cursor never drifts off its target.
6. **Logo.** Logo on every frame and the logo-to-centre move need the owner's logo file (still not supplied).

## Owner decisions after samples 1 and 2 (2026-12-14, newest wins)
- The editor now makes ICICI Direct videos from three references: our own approved Jio IPO reel, client sample s1 and client sample s2. Use their recipes where the VO fits, together with our own creativity.
- Graphs: use the chart work already learned and approved in the Jio IPO reel (3D bars on the baseline, counters, tags, icons). There is no client graph sample yet, and none is needed.
- Red text: both are allowed. Red text can sit on the orange ground or on white surfaces. Choose whichever reads best in the scene; white on orange stays the default.
- Glitch swap: allowed, timed at the editor's judgment. Readability still comes first: no reader-facing text is left superimposed on another.
- Box colour and red tone: the editor picks per scene between dark red `#932C21` boxes with white text and the client's white cards with crimson `#BE2728` headers and maroon text.
- Owner assets and directions: pictures, logos, screenshots or instructions the owner gives are used exactly as she says, and they override the defaults here.
- Logo: the owner will supply the file. Until then, keep the white wordmark placeholder and flag it.
- Size: every ICICI Direct video is 9:16, 1080x1920 (owner, 2026-12-14). There is no need to ask.
