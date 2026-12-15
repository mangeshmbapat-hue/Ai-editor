#!/usr/bin/env node
/* SHOOT-format QC (owner rule 2026-12-15): a subtitle never sits on the presenter's face or on the animation.
 *   node subcheck.cjs <page.html> --size 1080x1920 --faces <edit>/analysis/<sha>-faces-v1.json [--step 0.1]
 *        [--subs .sub] [--video ".presenter video"] [--window .presenter] [--content "<selector>"]
 * Seeks the timeline every `step` s. For every visible subtitle box (`--subs`, opacity > 0.35):
 *  - FACE: the tracked face box (reframe.track: centre + height, chin = centre + 0.6 x height) mapped through the video
 *    element's on-screen box (CSS transforms and object-fit cover/contain/fill included) and clipped to the presenter
 *    window. Source time = t - data-start + data-in; the nearest face sample within 0.3 s is used. Any overlap is reported.
 *  - CONTENT: visible animation elements (`--content`, smaller than 60 % of the frame: grounds are ignored). The part of an
 *    element under the presenter window is treated as hidden (SHOOT layer order: animation behind the presenter).
 *    Overlap above 2 % of the subtitle's area is reported.
 * Exit code 1 when anything overlaps. Pages need no change beyond the class names. */
'use strict';
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const opt = { size: '1080x1920', step: '0.1', subs: '.sub', video: '.presenter video', window: '.presenter',
  content: '[data-content], .anim-layer img, .anim-layer svg, .anim-layer .box, .anim-layer .card, .anim-layer .chip, .anim-layer .tag, .anim-layer .chart, .anim-layer .hl' }, pos = [];
const a = process.argv.slice(2); for (let i = 0; i < a.length; i++) { if (a[i].startsWith('--')) opt[a[i].slice(2)] = a[++i]; else pos.push(a[i]); }
if (pos.length !== 1 || !opt.faces) { console.error('usage: node subcheck.cjs <page.html> --size WxH --faces faces.json [--step 0.1]'); process.exit(2); }
const [W, H] = opt.size.split('x').map(Number);
const track = JSON.parse(fs.readFileSync(opt.faces, 'utf8'));
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto('file://' + path.resolve(pos[0])); await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  await p.evaluate(async sel => { const v = document.querySelector(sel) || document.querySelector('video'); if (!v || v.readyState >= 1) return;
    await new Promise(r => { v.addEventListener('loadedmetadata', r, { once: true }); v.addEventListener('error', r, { once: true }); setTimeout(r, 30000); }); }, opt.video);
  const dur = await p.evaluate(() => window.DUR); const hits = {};
  const steps = Math.floor(dur / +opt.step + 1e-6);
  for (let k = 0; k <= steps; k++) {
    const t = +(k * +opt.step).toFixed(3);
    const r = await p.evaluate(([t, o, track, W, H]) => {
      window.__timelines.main.seek(t, false);
      const vis = n => { let q = 1; for (let e = n; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e); if (c.visibility === 'hidden' || c.display === 'none') return 0; q *= +c.opacity; } return q; };
      const R = n => { const r = n.getBoundingClientRect(); return { l: r.left, t: r.top, r: r.right, b: r.bottom }; };
      const inter = (p, q) => { const l = Math.max(p.l, q.l), tt = Math.max(p.t, q.t), r = Math.min(p.r, q.r), bb = Math.min(p.b, q.b); return r > l && bb > tt ? { l, t: tt, r, b: bb } : null; };
      const area = x => x ? (x.r - x.l) * (x.b - x.t) : 0;
      const view = { l: 0, t: 0, r: W, b: H };
      const subs = [...document.querySelectorAll(o.subs)].filter(n => vis(n) > 0.35 && n.textContent.trim());
      if (!subs.length) return [];
      const win = document.querySelector(o.window); const winBox = win && vis(win) > 0.35 ? inter(R(win), view) : null;
      // the face, on screen
      let face = null; const v = document.querySelector(o.video) || document.querySelector('video');
      if (v && vis(v) > 0.35) {
        const st = t - parseFloat(v.dataset.start || '0') + parseFloat(v.dataset.in || '0');
        let best = null; for (const s of track.samples || []) if (s.face && Math.abs(s.t - st) <= 0.3 && (!best || Math.abs(s.t - st) < Math.abs(best.t - st))) best = s;
        if (best) {
          const vb = v.getBoundingClientRect(), sw = v.videoWidth || track.width, sh = v.videoHeight || track.height;
          const fit = getComputedStyle(v).objectFit; let dw = vb.width, dh = vb.height;
          if (fit === 'cover' || fit === 'contain') { const k = (fit === 'cover' ? Math.max : Math.min)(vb.width / sw, vb.height / sh); dw = sw * k; dh = sh * k; }
          const ox = vb.left + (vb.width - dw) / 2, oy = vb.top + (vb.height - dh) / 2;
          const [cx, cy, size] = best.face, fh = size * dh, fw = size * sh / sw * dw;
          const box = { l: ox + cx * dw - fw / 2, t: oy + cy * dh - fh / 2, r: ox + cx * dw + fw / 2, b: oy + cy * dh + 0.6 * fh };
          face = inter(box, winBox || view);
        }
      }
      const content = [...document.querySelectorAll(o.content)].filter(n => { const r = n.getBoundingClientRect(); return vis(n) > 0.35 && r.width > 4 && r.width * r.height < W * H * 0.6; });
      const out = [];
      for (const s of subs) { const sb = R(s), A = area(sb); if (!A) continue; const label = s.textContent.trim().slice(0, 30);
        if (face && area(inter(sb, face)) > 0) out.push(label + '  ON  FACE');
        for (const c of content) { if (c.contains(s) || s.contains(c)) continue; const x = inter(sb, R(c)); if (!x) continue;
          const hidden = winBox ? area(inter(x, winBox)) : 0;
          if (area(x) - hidden > A * 0.02) out.push(label + '  ON  ' + (c.getAttribute('data-content') || c.getAttribute('src') || (c.className && c.className.baseVal !== undefined ? c.className.baseVal : c.className) || c.tagName).toString().slice(0, 40)); } }
      return out; }, [t, opt, track, W, H]);
    r.forEach(x => { (hits[x] = hits[x] || []).push(t); });
  }
  const keys = Object.keys(hits);
  keys.forEach(x => console.log(x.padEnd(80), hits[x][0] + '-' + hits[x][hits[x].length - 1] + ' s'));
  console.log(keys.length ? keys.length + ' subtitle overlaps' : 'no subtitle on the face or the animation');
  await b.close(); process.exit(keys.length ? 1 : 0);
})();
