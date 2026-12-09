# EarnEdits move library (After Effects Editor)

Owner rule (2026-12-09): "apne m sab dal lena ye chize library rkhna aesi videos ki taki kbhi bhi isme se utha ke dal sako".
Everything built for the client reels is kept here so the next video can take any piece straight from this library.
Code: `ae-moves.js` (canvas 2D, 1080x1920, pure functions of time T). Working example that uses every piece: `example-camera-reel.html` (the camera reel, owner preview 2).

## How to use
In a new page under `projects/<slug>/edit/anim/<name>/`, copy `ae-moves.js`, the two fonts and the assets you need. Define `W`, `H`, `let ctx`, `IMG`, `BC/BX` (offscreen canvas), then load `ae-moves.js`. Copy the `render()` from the example for whip pans, cut flashes and the vintage overlay.

## Text (owner rules)
| Piece | Call | Use |
|---|---|---|
| White premium text | `neon(text,x,y,size,T,t0,{lit})` | All filled text: pure white Montserrat 800, soft shadow, letters rise in about 0.3 s. Auto-fits the width. `lit` = an x position where a light passing through the words brightens them |
| Outline word | `outline(text,x,y,size,T,t0,col)` | One big stroke-only key word (Bowlby One SC). Kept as the sample does it |
| Text on a floor or wall | `floorText(text,y,size,T,t0,tilt)` | Text lying in perspective |
| Slot-roll digits | `digits(str,x,y,size,T,t0)` | Big numbers and counters |

## Characters and objects
| Piece | Call | Use |
|---|---|---|
| Hero-object mascot | `mascot(x,y,w,T,{pose,look,lookY,walk,rot,filter,eyes})` | Any object with code eyes (blink, look) and pink sneaker legs. Poses: `stand`, `lie`, `tripod`, `none`. Default image `IMG.cam` = `assets/camera_mascot.png`; change `EYES` for another frontal object photo |
| Eye / leg | `eye()`, `leg()` | Parts of the mascot, for any object |
| Bottle | `bottle(x,y,h,T)` | `assets/glass_bottle.png`, or a drawn clear bottle |
| Light through an object | `ripple(box,k,col)` | A glowing wavefront crawls through the object (femto-photography look); k 0→1 |
| Polaroid with X | in the example, scene "single shot" | Failed or empty shot |

## Backgrounds
| Piece | Call | Use |
|---|---|---|
| Lit coloured backdrop | `darkStudio(col)` | Studio backdrop in a colour. Owner: no near-black backgrounds; use mid colours like #5a4aa8, #2f6a86, #7a5236, #8a3468 |
| Photo cover | `cover(name,zoom,fx,fy,filter,dx,dy)` | A photo fills the frame at a focus point, with the vintage grade `GRADE` |
| Brick wall build | `bricks(T,t0,dur)` | Wall builds row by row, then the photo texture fades in. Build it BEHIND the subject with a smooth pull back (owner) |
| Edit timeline UI | `editUI(T,t0)` | Editing app: preview window plus clips filling the tracks |
| Film strip | `filmStrip(y,T,speed,h)` | Frames rushing past (frames per second, footage) |

## Effects and transitions
| Piece | Call | Use |
|---|---|---|
| Starburst | `starburst(x,y,r,col,T,t0)` | Behind the hero on key words |
| Light pulse / beam / glow | `pulse()`, `beam()`, `glow()` | Lasers, light moving, flashes |
| Speed lines | `speedLines(T,a)` | Speed |
| Sparkles | `sparkles(x,y,r,T,t0)` | Magic, wow |
| X-ray blink | `xray(T,[times])` then a blue filter | Same-frame swap on a 1–2 frame blink |
| Negative flash | `negFlash(T,t)` | Between beats (difference blend) |
| White flash | `whiteFlash(T,t)` | Cut accent |
| Whip pan | `WHIP` list in the example's `render()` | Blurred sideways swipe at a cut |
| Vintage overlay | `vintage(T)` | Every frame: vignette top and sides, grain, flicker |

## Assets here
- `assets/camera_mascot.png`: Canon AE-1 front, en:User:Cburnett, CC BY-SA 3.0, cut out, logo covered.
- `assets/glass_bottle.png`: "A purple glass bottle", Pixloom, CC BY-SA 4.0, cut out.
- Photos used by the example are in `editor/library/stock/` (credits in its CREDITS.json).
- Fonts: Montserrat and Bowlby One SC, both SIL Open Font License.

Add every new move that works in a client reel to `ae-moves.js` and to this table.
