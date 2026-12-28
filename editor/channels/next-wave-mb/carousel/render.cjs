#!/usr/bin/env node
/* Next Wave MB carousel pictures.
 *   node render.cjs <index.html> <out-dir> --draft   storyboard.png: all slides small, in one row
 *   node render.cjs <index.html> <out-dir>           slide-1.png ... slide-N.png at 1080x1350 (after the owner's OK)
 * Refuses when a line of text runs out of its slide or two text blocks touch. */
'use strict';
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [page0, out] = process.argv.slice(2), draft = process.argv.includes('--draft');
if (!page0 || !out) { console.error('usage: node render.cjs <index.html> <out-dir> [--draft]'); process.exit(2); }
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 5400, height: 1350 }, deviceScaleFactor: draft ? 0.5 : 1 });
  await p.goto('file://' + path.resolve(page0)); await p.waitForFunction(() => window.READY === true, null, { timeout: 30000 });
  const bad = await p.evaluate(() => [...document.querySelectorAll('.slide')].flatMap((s, i) => {
    const S = s.getBoundingClientRect(), r = [...s.querySelectorAll('.big,.small')].map(e => { const g = document.createRange(); g.selectNodeContents(e); return { t: e.textContent.trim(), b: g.getBoundingClientRect() }; });
    const o = r.filter(q => q.b.left < S.left + 40 || q.b.right > S.right - 40 || q.b.bottom > S.bottom - 40).map(q => `slide ${i + 1}: "${q.t}" runs out of the slide`);
    r.forEach((a, k) => r.slice(k + 1).forEach(c => { if (a.b.left < c.b.right && c.b.left < a.b.right && a.b.top < c.b.bottom - 30 && c.b.top < a.b.bottom - 30) o.push(`slide ${i + 1}: "${a.t}" touches "${c.t}"`); }));
    return o;
  }));
  if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
  fs.mkdirSync(out, { recursive: true });
  if (draft) {
    await p.addStyleTag({ content: 'body{gap:40px;padding:40px;width:auto!important;height:auto!important;background:#eceae4!important}' });
    const n = await p.locator('.slide').count(); await p.setViewportSize({ width: n * 1120 + 40, height: 1430 });
    await p.screenshot({ path: path.join(out, 'storyboard.png') });
  } else { const s = await p.locator('.slide').all(); for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: path.join(out, `slide-${i + 1}.png`) }); }
  await b.close(); console.log('ok');
})();
