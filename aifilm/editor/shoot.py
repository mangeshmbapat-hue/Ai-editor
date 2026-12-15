"""SHOOT format helpers (presenter footage + animation + subtitles), used by the ICICI Direct Editor
(editor/product-styles/animated-explainer/brands/icici-direct/SHOOT.md).

- `prep_footage`: the owner's phone footage (HEVC, VFR, 25/50/60 fps) becomes a constant-rate H.264 file the page's
  <video> can seek frame-exactly (all-intra by default), plus the sync sound as a WAV for the mix.
- `place_subtitles` / `subtitle_plan`: from the face track (reframe.track) and the per-line modes, the subtitle band for
  every segment: FULL below the chin, SPLIT on the split line, ANIM in the reserved band. Writes JSON and a JS file
  (`window.SUBS = ...`) the page loads with a <script> tag (file:// pages cannot fetch JSON).
- `subcheck.cjs` (in anim/) checks the built page: no visible subtitle box on the tracked face or on animation content.

Frame-rate choice (2026-12-15): footage near 24/25/30 fps (and 29.97/23.976) keeps its own rate as constant frame rate;
50/60 fps is halved to 25/30 by dropping every other frame; anything else (true VFR, odd rates) goes to 30 with FFmpeg's
fps filter, which duplicates or drops whole frames. Never frame blending or motion interpolation: a blended frame smears the
mouth and reads as lip-sync judder. The 30 fps render seeks the footage by time (render.cjs), so 25p footage repeats every
5th frame there, exactly like the fps filter, while the page's own moves (the split push) stay smooth at 30 fps."""

import json
import re
import subprocess
from fractions import Fraction
from pathlib import Path

from ..core import inside, project_lock, read_json, require, write_json

KEEP_RATES = [Fraction(24000, 1001), Fraction(24), Fraction(25), Fraction(30000, 1001), Fraction(30)]
HALVE_RATES = [Fraction(48), Fraction(50), Fraction(60000, 1001), Fraction(60)]

FRAME = (1080, 1920)
STRIP_PX = 72              # strip height at 1080x1920 (SHOOT.md subtitle spec)
FULL_DEFAULT = 0.74        # FULL subtitle centre, 72-76 % H
CHIN_GAP = 0.06            # strip top at least this far below the chin
CHIN_FACTOR = 0.6          # chin = face centre + 0.6 x face box height (SHOOT.md)
FOOTER = 0.12              # the owner's footer zone: the strip never enters the bottom 12 % H
ANIM_BAND = 0.76           # ANIM-only subtitle centre, inside the reserved 72-80 % band
MOVE = 0.85                # the smooth split, s
FADE_OUT, FADE_IN = 0.15, 0.2
MODES = ("FULL", "SPLIT", "ANIM")


def _rate(text):
    try:
        f = Fraction(str(text))
    except (ValueError, ZeroDivisionError):
        return None
    return f if f > 0 else None


def choose_rate(r_frame_rate, avg_frame_rate):
    """The constant output rate for a source, and why (see the module docstring)."""
    r, avg = _rate(r_frame_rate), _rate(avg_frame_rate)
    src = avg or r
    require(src, "the footage has no frame rate")
    vfr = bool(r and avg and abs(float(r) - float(avg)) / float(r) > 0.01)
    near = lambda a, b: abs(float(a) - float(b)) / float(b) < 0.006
    best = min(KEEP_RATES + HALVE_RATES, key=lambda k: abs(float(src) - float(k)))
    if near(src, best) and best in KEEP_RATES:
        return best, "kept {} fps as constant frame rate{}".format(_fmt(best), " (source was variable)" if vfr else "")
    if near(src, best):
        return best / 2, "{} fps halved to {} fps (every other frame, no blending)".format(_fmt(best), _fmt(best / 2))
    return Fraction(30), "{:.3f} fps converted to 30 fps by duplicating/dropping whole frames (no blending)".format(float(src))


def _fmt(f):
    return str(f.numerator) if f.denominator == 1 else "{}/{}".format(f.numerator, f.denominator)


def _probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)], capture_output=True, text=True, timeout=120)
    require(r.returncode == 0, "ffprobe failed on {}: {}".format(path, r.stderr[-300:]))
    return json.loads(r.stdout)


def prep_footage(edit_root, rel, fps="auto", gop=1, crf=16, out=None):
    """raw/<stem>.prep.mp4 (H.264 yuv420p, constant rate, keyframe every `gop` frames, AAC sound) and raw/<stem>.prep.wav
    (48 kHz PCM) from one source file. Both start at the source's time 0, so the sound stays in sync with the picture."""
    root = Path(edit_root)
    src = inside(root, rel)
    require(src.is_file(), "Missing footage {}".format(rel))
    info = _probe(src)
    video = [s for s in info["streams"] if s.get("codec_type") == "video"]
    audio = [s for s in info["streams"] if s.get("codec_type") == "audio"]
    require(video, "{} has no video stream".format(rel))
    v = video[0]
    if fps == "auto":
        rate, why = choose_rate(v.get("r_frame_rate"), v.get("avg_frame_rate"))
    else:
        rate = _rate(fps)
        require(rate, "--fps must be auto or a number like 30 or 30000/1001")
        why = "forced to {} fps by the editor".format(_fmt(rate))
    require(int(gop) >= 1, "--gop must be 1 or more")
    stem = Path(rel).stem
    base = Path(out) if out else Path(rel).parent / (stem + ".prep")
    mp4_rel, wav_rel = str(base) + ".mp4", str(base) + ".wav"
    mp4, wav = inside(root, mp4_rel), inside(root, wav_rel)
    with project_lock(root):
        mp4.parent.mkdir(parents=True, exist_ok=True)
        # fps filter with start_time=0: whole frames only, and the picture starts at the same zero as the sound.
        # Rotation metadata from phones is applied by FFmpeg's autorotate before the filter.
        vf = "fps=fps={}:start_time=0:round=down,format=yuv420p".format(_fmt(rate))
        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map", "0:v:0", "-vf", vf, "-c:v", "libx264", "-preset", "medium",
               "-crf", str(crf), "-g", str(gop), "-keyint_min", str(gop), "-bf", "0" if int(gop) < 3 else "2", "-sc_threshold", "0",
               "-pix_fmt", "yuv420p", "-color_range", "tv", "-r", _fmt(rate), "-fps_mode", "cfr"]
        if audio:
            cmd += ["-map", "0:a:0", "-af", "aresample=async=1:first_pts=0", "-c:a", "aac", "-b:a", "256k"]
        cmd += ["-movflags", "+faststart", str(mp4)]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=7200)
        require(r.returncode == 0, "footage prep failed: " + r.stderr[-600:])
        result = {"source": rel, "video": mp4_rel,
                  "fps": _fmt(rate), "fps_choice": why, "gop": int(gop)}
        if audio:
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-map", "0:a:0", "-af", "aresample=async=1:first_pts=0",
                                "-ar", "48000", "-c:a", "pcm_s16le", str(wav)], capture_output=True, text=True, timeout=3600)
            require(r.returncode == 0, "audio extract failed: " + r.stderr[-400:])
            result["audio"] = wav_rel
        p_src, p_out = _probe(src), _probe(mp4)
        result["duration_source"] = round(float(p_src["format"].get("duration") or 0), 3)
        result["duration_prepped"] = round(float(p_out["format"].get("duration") or 0), 3)
        write_json(mp4.with_suffix(".json"), result)
    return result


# ---------- subtitle placement ----------

def cover_map(src_w, src_h, W, H):
    """Source fractions -> frame fractions for a full-frame <video> with object-fit: cover."""
    k = max(W / float(src_w), H / float(src_h))
    dw, dh = src_w * k, src_h * k
    ox, oy = (W - dw) / 2.0, (H - dh) / 2.0
    return lambda x, y: ((ox + x * dw) / W, (oy + y * dh) / H), dw / W, dh / H


def face_zone(face, src_w, src_h, W, H):
    """The face box in frame fractions (left, top, right, bottom), bottom = the chin line."""
    cx, cy, size = face
    to, fw, fh = cover_map(src_w, src_h, W, H)
    x, y = to(cx, cy)
    h = size * fh                                    # Haar boxes are square in source pixels
    half_w = 0.5 * size * src_h / float(src_w) * fw
    return (x - half_w, y - 0.5 * h, x + half_w, y + CHIN_FACTOR * h)


def place_subtitles(track, plan):
    """Pure: the subtitle centre for every segment of `plan` from the face `track` (reframe.track output).
    plan = {"segments": [{"start", "end", "mode": FULL|SPLIT|ANIM}], "split_line": 0.5, "frame": [1080, 1920],
            "split": {"shift": 0.27, "scale": 1.06}}  (split geometry of the presenter, frame-centred scale, then shift)."""
    W, H = plan.get("frame", FRAME)
    half = STRIP_PX / 1920.0 / 2.0                    # strip half-height as a fraction of H (the spec scales with H)
    line = float(plan.get("split_line", 0.5))
    geo = plan.get("split", {"shift": 0.27, "scale": 1.06})
    src_w, src_h = track.get("width", W), track.get("height", H)
    lowest = 1.0 - FOOTER - half                     # lowest allowed centre
    segs = plan.get("segments") or []
    require(segs, "the plan needs `segments` [{start, end, mode}]")
    out, problems = [], []
    for i, s in enumerate(segs):
        mode = str(s.get("mode", "")).upper()
        require(mode in MODES, "segment {}: mode must be FULL, SPLIT or ANIM".format(i + 1))
        t0, t1 = float(s["start"]), float(s["end"])
        require(t1 > t0, "segment {}: end must be after start".format(i + 1))
        faces = [face_zone(x["face"], src_w, src_h, W, H) for x in track.get("samples", [])
                 if x.get("face") and t0 - 0.25 <= x["t"] <= t1 + 0.25]
        row = {"start": t0, "end": t1, "mode": mode, "ok": True, "note": ""}
        if mode == "FULL":
            chin = max((f[3] for f in faces), default=None)
            y = FULL_DEFAULT if chin is None else max(FULL_DEFAULT, chin + CHIN_GAP + half)
            row["face_bottom"] = None if chin is None else round(chin, 4)
            if chin is None:
                row["note"] = "no face tracked in this segment: check the frame by eye"
            if y > lowest + 1e-9:
                row.update(ok=False, note="the chin is at {:.1%} H: no room for the subtitle above the footer; reframe the presenter".format(chin))
                y = lowest
        elif mode == "SPLIT":
            y = line
            sc, sh = float(geo.get("scale", 1.0)), float(geo.get("shift", 0.0))
            tops = [(f[1] - 0.5) * sc + 0.5 + sh for f in faces]
            top = min(tops, default=None)
            row["face_top"] = None if top is None else round(top, 4)
            if top is not None and top < line + half + 0.005:
                row.update(ok=False, note="the face top is at {:.1%} H in the split, on the subtitle: move him lower".format(top))
        else:
            y = ANIM_BAND
        row.update(y=round(y, 4), y_px=int(round(y * H)), top_px=int(round((y - half) * H)), bottom_px=int(round((y + half) * H)))
        if not row["ok"]:
            problems.append("{:.2f}-{:.2f} s {}: {}".format(t0, t1, mode, row["note"]))
        out.append(row)
    moves = []
    for a, b in zip(out, out[1:]):
        if a["y_px"] != b["y_px"]:
            t = b["start"]  # the move starts on the segment boundary and takes MOVE s
            moves.append({"t": t, "from_px": a["y_px"], "to_px": b["y_px"],
                          "fade_out": [round(t, 3), round(t + FADE_OUT, 3)], "fade_in": [round(t + MOVE - FADE_IN, 3), round(t + MOVE, 3)]})
    return {"frame": [W, H], "strip_px": STRIP_PX, "segments": out, "moves": moves, "ok": not problems, "problems": problems}


def subtitle_plan(edit_root, plan_file, out):
    """Face track of the plan's footage + place_subtitles -> <out>.json and <out>.js (`window.SUBS = {...}`)."""
    from . import reframe
    root = Path(edit_root)
    plan = read_json(inside(root, plan_file))
    require(plan.get("footage"), "the plan needs `footage`: the prepped presenter file, e.g. raw/presenter.prep.mp4")
    track = reframe.track(root, plan["footage"])
    result = place_subtitles(track, plan)
    result["footage"] = plan["footage"]
    base = inside(root, re.sub(r"\.(json|js)$", "", out))
    base.parent.mkdir(parents=True, exist_ok=True)
    write_json(base.with_suffix(".json"), result)
    base.with_suffix(".js").write_text("window.SUBS = " + json.dumps(result, ensure_ascii=False) + ";\n", encoding="utf-8")
    require(result["ok"], "subtitle placement conflicts (written to {}): {}".format(base.with_suffix(".json"), "; ".join(result["problems"])))
    return {"json": str(base.with_suffix(".json")), "js": str(base.with_suffix(".js")), "segments": len(result["segments"]), "moves": len(result["moves"])}


def subcheck(page, size, faces, step=0.1, extra=()):
    """Run anim/subcheck.cjs: no visible subtitle on the tracked face or on animation content."""
    here = Path(__file__).resolve().parent / "anim"
    cmd = ["node", str(here / "subcheck.cjs"), str(page), "--size", size, "--faces", str(faces), "--step", str(step)] + list(extra)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
    return {"ok": r.returncode == 0, "report": (r.stdout + r.stderr).strip()}
