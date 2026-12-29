/* Next Wave MB layout: the owner on top, the visuals below. Everything is in the 1080x1920 frame. */
window.NW = {
  W: 1080, H: 1920, SPLIT: 960,
  /* Instagram's own interface sits over a reel: keep words, faces and key action out of these zones. */
  SAFE: { top: 120, bottom: 1540, left: 60, right: 960 },
  /* Fit the owner's footage into the top window from her face (fractions of the source: centre x, centre y, face height).
     The face ends about a third of the window tall with its centre at 46 %, and the footage always covers the window. */
  fit(video, src, face) {
    const W = this.W, H = this.SPLIT, cover = Math.max(W / src.w, H / src.h);
    const want = (0.34 * H) / (face.h * src.h), k = Math.min(Math.max(want, cover), cover * 1.6);
    const w = src.w * k, h = src.h * k, clamp = (v, lo) => Math.min(0, Math.max(lo, v));
    const x = clamp(W / 2 - face.x * w, W - w), y = clamp(0.46 * H - face.y * h, H - h);
    Object.assign(video.style, { position: 'absolute', width: w + 'px', height: h + 'px', left: x + 'px', top: y + 'px', objectFit: 'fill', maxWidth: 'none' });
    const box = { cx: x + face.x * w, cy: y + face.y * h, h: face.h * h };
    return { scale: k, soft: k > 1.25, face: box };
  },
  /* The logo sits top right; it moves to the top left only when the face would come under it. */
  logo(el, face) {
    const D = 104, m = 44, top = 116, hit = cx => face && Math.abs(face.cx - cx) < face.h * 0.45 + D / 2 && face.cy - face.h * 0.7 < top + D;
    const right = this.W - m - D / 2, left = m + D / 2, side = hit(right) && !hit(left) ? 'left' : 'right';
    Object.assign(el.style, { position: 'absolute', width: D + 'px', height: D + 'px', top: top + 'px', [side]: m + 'px' });
    return side;
  }
};
