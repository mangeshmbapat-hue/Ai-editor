#!/usr/bin/env python3
"""Vox paper-cutout kit: paper grounds, torn-paper photo sheets and cream-rim cutouts (STYLE_SHEET.md, "Paper-cut look").

    python3 vox_paper.py paper  <out.png> --size 1920x1080 [--color #ebe5dc]
    python3 vox_paper.py sheet  <photo> <out.png> --width 900 [--crop x0,y0,x1,y1] [--color] [--seed 3]
    python3 vox_paper.py rim    <cutout.png> <out.png> --width 600 [--color] [--seed 3]

- paper: flat paper with fibres, fine grain and soft mottling (no gradient look).
- sheet: a photo as a torn paper sheet: warm black-and-white (or --color kept muted), a 4-8 px uneven cream rim and a
  rough torn edge, with a soft contact shadow baked into the alpha margin.
- rim: an RGBA cutout (background already removed) gets the same warm B&W and an uneven cream torn rim around it.
Fractions, not pixels, drive the rim (about 0.6 % of the sheet width), so 9:16 and 16:9 both work.
"""
import argparse

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

CREAM = (241, 233, 220)
DARK = (35, 30, 26)


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def warm_bw(rgb, contrast=1.12, keep_color=0.0):
    a = rgb.astype(np.float32) / 255
    y = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    y = np.clip((y - 0.5) * contrast + 0.5, 0, 1)
    d, c = np.array(DARK) / 255, np.array(CREAM) / 255
    out = d + (c - d) * y[..., None]
    if keep_color:
        out = out * (1 - keep_color) + a * keep_color
    return (np.clip(out, 0, 1) * 255).astype(np.uint8)


def noise1d(n, rng, scale, amp):
    k = max(2, n // scale)
    pts = rng.normal(0, 1, k + 2)
    x = np.linspace(0, k, n)
    base = np.interp(x, np.arange(k + 2), pts)
    fine = rng.normal(0, 0.35, n)
    return (base + ndimage.uniform_filter1d(fine, 3)) * amp


def torn_mask(w, h, margin, rng, amp):
    """A rectangle inset by `margin` whose four edges wobble (torn paper)."""
    m = np.zeros((h, w), np.float32)
    top = margin + noise1d(w, rng, 40, amp)
    bot = h - margin + noise1d(w, rng, 40, amp)
    left = margin + noise1d(h, rng, 40, amp)
    right = w - margin + noise1d(h, rng, 40, amp)
    yy, xx = np.mgrid[0:h, 0:w]
    m = (yy >= top[None, :]) & (yy <= bot[None, :]) & (xx >= left[:, None]) & (xx <= right[:, None])
    return m.astype(np.float32)


def fibre_edge(mask, rng, strength=0.6):
    """Feather the alpha edge with fibrous speckle so the rim reads as torn paper, not a vector line."""
    soft = ndimage.gaussian_filter(mask, 0.8)
    edge = (soft > 0.05) & (soft < 0.95)
    speck = rng.random(mask.shape) < strength
    out = soft.copy()
    out[edge & speck] = np.clip(out[edge & speck] + 0.35, 0, 1)
    return np.clip(out, 0, 1)


def paper(out, size, color="#ebe5dc", seed=1):
    w, h = map(int, size.split("x"))
    rng = np.random.default_rng(seed)
    base = np.ones((h, w, 3), np.float32) * np.array(hexrgb(color), np.float32)
    mott = ndimage.gaussian_filter(rng.normal(0, 1, (h // 8, w // 8)), 6)
    mott = np.array(Image.fromarray(((mott - mott.min()) / (np.ptp(mott) + 1e-6) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    base += (mott[..., None] - 0.5) * 14
    grain = rng.normal(0, 4.0, (h, w))
    base += grain[..., None]
    # fibres: short faint strokes
    fib = np.zeros((h, w), np.float32)
    for _ in range(int(w * h / 900)):
        x, y = rng.integers(0, w), rng.integers(0, h)
        L = rng.integers(6, 26); ang = rng.uniform(0, np.pi)
        xs = (x + np.cos(ang) * np.arange(L)).astype(int).clip(0, w - 1)
        ys = (y + np.sin(ang) * np.arange(L)).astype(int).clip(0, h - 1)
        fib[ys, xs] += rng.choice([-1, 1]) * rng.uniform(4, 10)
    base += ndimage.gaussian_filter(fib, 0.6)[..., None]
    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(out)


def sheet(src, out, width, crop=None, color=False, seed=3, rim_frac=0.0065, keep=0.0):
    rng = np.random.default_rng(seed)
    im = Image.open(src).convert("RGB")
    if crop:
        x0, y0, x1, y1 = [float(v) for v in crop.split(",")]
        W, H = im.size
        im = im.crop((int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H)))
    r = width / im.width
    im = im.resize((width, max(1, int(im.height * r))), Image.LANCZOS)
    rgb = np.array(im)
    rgb = rgb if color else warm_bw(rgb, keep_color=keep)
    rim = max(4, int(width * rim_frac))
    pad = rim * 3
    w, h = width + 2 * pad, rgb.shape[0] + 2 * pad
    canvas = np.zeros((h, w, 3), np.uint8); canvas[:] = CREAM
    # cream paper grain on the rim
    canvas = np.clip(canvas.astype(np.int16) + rng.normal(0, 5, (h, w, 1)).astype(np.int16), 0, 255).astype(np.uint8)
    photo_mask = torn_mask(w, h, pad + rim * 0.4, rng, rim * 0.45)
    paper_mask = torn_mask(w, h, pad - rim * 0.9, rng, rim * 0.6)
    inner = np.zeros((h, w, 3), np.uint8); inner[pad:pad + rgb.shape[0], pad:pad + width] = rgb
    pm = ndimage.gaussian_filter(photo_mask, 0.7)[..., None]
    img = (inner * pm + canvas * (1 - pm)).astype(np.uint8)
    alpha = fibre_edge(paper_mask, rng)
    Image.fromarray(np.dstack([img, (alpha * 255).astype(np.uint8)])).save(out)


def rim(src, out, width, seed=3, rim_frac=0.012, color=False, keep=0.0):
    rng = np.random.default_rng(seed)
    im = Image.open(src).convert("RGBA")
    r = width / im.width
    im = im.resize((width, max(1, int(im.height * r))), Image.LANCZOS)
    a = np.array(im)
    rk = max(5, int(width * rim_frac))
    pad = rk * 3
    h, w = a.shape[0] + 2 * pad, a.shape[1] + 2 * pad
    big = np.zeros((h, w, 4), np.uint8); big[pad:pad + a.shape[0], pad:pad + a.shape[1]] = a
    al = big[..., 3].astype(np.float32) / 255
    solid = ndimage.binary_fill_holes(al > 0.5)
    # uneven rim: distance threshold that wobbles
    dist = ndimage.distance_transform_edt(~solid)
    wob = ndimage.gaussian_filter(rng.normal(0, 1, (h, w)), 18)
    wob = wob / (np.abs(wob).max() + 1e-6)
    rimmask = (dist <= rk * (1 + 0.45 * wob)).astype(np.float32)
    rimalpha = fibre_edge(rimmask, rng)
    rgb = big[..., :3] if color else warm_bw(big[..., :3], keep_color=keep)
    cream = np.zeros_like(rgb); cream[:] = CREAM
    cream = np.clip(cream.astype(np.int16) + rng.normal(0, 5, (h, w, 1)).astype(np.int16), 0, 255).astype(np.uint8)
    al3 = al[..., None]
    img = (rgb * al3 + cream * (1 - al3)).astype(np.uint8)
    A = np.maximum(rimalpha, al)
    ys, xs = np.where(A > 0.02)
    out_a = np.dstack([img, (A * 255).astype(np.uint8)])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    Image.fromarray(out_a).save(out)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["paper", "sheet", "rim"])
    ap.add_argument("a"); ap.add_argument("b", nargs="?")
    ap.add_argument("--size", default="1920x1080"); ap.add_argument("--color", default=None)
    ap.add_argument("--width", type=int, default=900); ap.add_argument("--crop"); ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--keep", type=float, default=0.0, help="keep this share of the original colour (muted objects)")
    ap.add_argument("--full-color", action="store_true")
    o = ap.parse_args(argv)
    if o.cmd == "paper":
        paper(o.a, o.size, o.color or "#ebe5dc", o.seed)
    elif o.cmd == "sheet":
        sheet(o.a, o.b, o.width, o.crop, o.full_color, o.seed, keep=o.keep)
    else:
        rim(o.a, o.b, o.width, o.seed, color=o.full_color, keep=o.keep)


if __name__ == "__main__":
    main()
