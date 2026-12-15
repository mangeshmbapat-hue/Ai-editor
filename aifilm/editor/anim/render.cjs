#!/usr/bin/env node
/*
 * Render an Animation Editor composition (DOM + GSAP, window.__timelines.main) frame by frame in the
 * pre-installed headless Chromium and encode it with FFmpeg. Needs nothing from the network.
 *
 *   node render.cjs <index.html> <out.mp4> --size 1080x1080 [--fps 30] [--audio bed.wav] [--crf 16]
 *   node render.cjs <index.html> <out-prefix> --size 1080x1080 --stills 0.5,3,9.2   -> <out-prefix>_01.png, _02.png ...
 *
 * Footage (<video> elements, the SHOOT format): before every screenshot each <video> is seeked to the timeline time
 * and the renderer waits for 'seeked' plus the next composited frame, so frame N of the
 * render shows the footage frame for that time. Per-video attributes:
 *   data-start="12.5"  timeline time at which the clip's in-point shows (default 0)
 *   data-in="3.2"      source time of the in-point (default 0)
 *   data-fps="25"      the footage's frame rate (used to hold the true last frame at the end)
 * Each render frame at time t shows the footage frame whose display interval contains t (floor), so 25p footage in a
 * 30 fps render repeats every 5th frame exactly like FFmpeg's fps filter, with no blending and no drift.
 * Videos are kept paused and muted (the sound comes from --audio). Before data-start the in-point frame is held; past the
 * end the last frame is held. Pages without <video> run exactly as before (no extra waits).
 */
'use strict';
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');

const pos = [], opt = { fps: '30', size: '1080x1080', crf: '16' };
const argv = process.argv.slice(2);
for (let i = 0; i < argv.length; i++) { if (argv[i].startsWith('--')) opt[argv[i].slice(2)] = argv[++i]; else pos.push(argv[i]); }
if (pos.length !== 2) { console.error('usage: node render.cjs <index.html> <out.mp4|prefix> --size WxH [--fps 30] [--audio a.wav] [--stills 1,2]'); process.exit(2); }
const [W, H] = opt.size.split('x').map(Number), fps = +opt.fps;

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.resolve(pos[0]));
  try {
    await page.waitForFunction(() => window.READY === true && document.fonts.status === 'loaded', null, { timeout: 60000 });
  } catch (e) { console.error('page did not get ready: ' + (errors.join('\n') || e)); process.exit(1); }
  const dur = await page.evaluate(() => window.DUR);
  const videos = await page.evaluate(() => document.querySelectorAll('video').length);
  if (videos) {
    const bad = await page.evaluate(async () => {
      const vs = [...document.querySelectorAll('video')];
      for (const v of vs) { v.autoplay = false; v.muted = true; v.pause(); if (v.preload !== 'auto') { v.preload = 'auto'; v.load(); } }
      const ok = v => new Promise(res => {
        if (v.readyState >= 2) return res(null);
        const t = setTimeout(() => res((v.currentSrc || v.getAttribute('src') || 'video') + ': no frame after 60 s'), 60000);
        v.addEventListener('loadeddata', () => { clearTimeout(t); res(null); }, { once: true });
        v.addEventListener('error', () => { clearTimeout(t); res((v.currentSrc || v.getAttribute('src') || 'video') + ': cannot be decoded'); }, { once: true });
      });
      return (await Promise.all(vs.map(ok))).filter(Boolean);
    });
    if (bad.length) { console.error('footage did not load: ' + bad.join('; ')); process.exit(1); }
  }
  // Seek every <video> to the timeline time t and wait until that frame is painted.
  const syncVideos = t => page.evaluate(async t => {
    const vs = [...document.querySelectorAll('video')];
    await Promise.all(vs.map(v => new Promise(res => {
      v.pause();
      const start = parseFloat(v.dataset.start || '0'), inp = parseFloat(v.dataset.in || '0'), fps = parseFloat(v.dataset.fps || '0');
      // the frame on screen at time t (pts <= t); 1 ms past it so float rounding never shows the previous frame
      const eps = 0.001;
      const last = Math.max(0, (v.duration || 0) - (fps > 0 ? 1 / fps : 0.04)) + eps;
      const target = Math.min(Math.max(0, t - start) + inp + eps, last);
      if (Math.abs(v.currentTime - target) < 1e-6 && !v.seeking) return res();
      let done = false;
      const finish = () => { if (!done) { done = true; clearTimeout(guard); res(); } };
      const guard = setTimeout(finish, 5000);
      // 'seeked' means the target frame is decoded; two animation frames later it is composited. requestVideoFrameCallback
      // ends the wait sooner where it fires (headless Chromium does not fire it for a paused seek, measured 2026-12-15).
      v.addEventListener('seeked', () => {
        if (v.requestVideoFrameCallback) v.requestVideoFrameCallback(() => finish());
        requestAnimationFrame(() => requestAnimationFrame(finish));
      }, { once: true });
      v.currentTime = target;
    })));
  }, t);
  const shot = async t => {
    await page.evaluate(t => { window.__timelines.main.seek(t, false); }, t);
    if (videos) await syncVideos(t);
    return page.screenshot({ type: 'png' });
  };
  if (opt.stills) {
    const ts = opt.stills.split(',').map(Number);
    for (let i = 0; i < ts.length; i++) { const f = pos[1] + '_' + String(i + 1).padStart(2, '0') + '.png'; fs.writeFileSync(f, await shot(ts[i])); console.log(f); }
  } else {
    const n = Math.round(dur * fps);
    const args = ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-'];
    if (opt.audio) args.push('-i', opt.audio);
    args.push('-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', opt.crf, '-preset', 'medium', '-r', String(fps));
    if (opt.audio) args.push('-c:a', 'aac', '-b:a', '256k', '-t', String(dur));
    args.push('-movflags', '+faststart', pos[1]);
    const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = 0; i < n; i++) { const buf = await shot(i / fps); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end();
    const code = await new Promise(r => ff.on('close', r));
    if (code !== 0) { console.error('ffmpeg failed'); process.exit(1); }
    console.log(pos[1] + ' ' + n + ' frames');
  }
  if (errors.length) { console.error(errors.join('\n')); process.exit(1); }
  await browser.close();
})();
