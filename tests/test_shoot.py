"""SHOOT format tests (ICICI Direct presenter footage). SYNTHETIC fixtures only: FFmpeg lavfi clips whose frame number
is burned in as 8 black/white stripes (bit k of the frame number = stripe k), a sine beep, made-up face tracks and
tiny hand-written pages. No owner or client footage is used."""

import json
import math
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from aifilm.core import ProductionError, write_json
from aifilm.editor import animation as A
from aifilm.editor import shoot as S
from aifilm.editor.cli import main

RENDER = Path(A.__file__).resolve().parent / "anim" / "render.cjs"
HAVE_FFMPEG = all(shutil.which(x) for x in ("ffmpeg", "ffprobe"))
HAVE_RENDER = HAVE_FFMPEG and bool(shutil.which("node")) and subprocess.run(
    ["node", "-e", "require('playwright')"], capture_output=True).returncode == 0
STRIPES = "geq=lum='255*mod(floor(N/pow(2\\,floor(X*8/W)))\\,2)':cb=128:cr=128"


def counter_clip(path, fps=30, secs=3, w=256, h=32, extra=()):
    """SYNTHETIC: frame N shows N in binary as 8 vertical stripes."""
    src = "color=c=black:s={}x{}:r={}:d={},format=yuv444p,{}".format(w, h, fps, secs, STRIPES)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", src] + list(extra) +
                   ["-pix_fmt", "yuv420p", str(path)], check=True)


def read_counters(video, w, h, row=16):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                         capture_output=True, check=True).stdout
    n = w * h
    out = []
    for i in range(len(raw) // n):
        line = raw[i * n + row * w:i * n + (row + 1) * w]
        out.append(sum(1 << k for k in range(8) if line[k * (w // 8) + w // 16] > 128))
    return out


def video_page(path, clip, start=0.5, fps=30, dur=2.0):
    path.write_text("""<!doctype html><html><body style="margin:0;background:#000">
<video src="{}" data-start="{}" data-fps="{}" muted preload="auto" style="position:absolute;left:0;top:0;width:256px;height:32px"></video>
<script>/* SYNTHETIC test page */ window.__timelines={{main:{{seek(){{}}}}}};window.DUR={};window.READY=true;</script></body></html>""".format(
        clip, start, fps, dur), encoding="utf-8")


@unittest.skipUnless(HAVE_RENDER, "needs node, Playwright's Chromium and FFmpeg")
class FrameSyncTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def render(self, page, out, extra=()):
        r = subprocess.run(["node", str(RENDER), str(page), str(out), "--size", "256x64"] + list(extra), capture_output=True, text=True, timeout=600)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_rendered_frame_n_shows_video_frame_n(self):
        counter_clip(self.tmp / "c30.mp4", 30, extra=["-c:v", "libx264", "-g", "1", "-crf", "10"])
        video_page(self.tmp / "p.html", "c30.mp4", start=0.5)
        self.render(self.tmp / "p.html", self.tmp / "o.mp4")
        got = read_counters(self.tmp / "o.mp4", 256, 64)
        self.assertEqual(len(got), 60)
        self.assertEqual(got, [max(0, i - 15) for i in range(60)])  # held in-point before data-start, then frame-exact

    def test_25p_footage_in_a_30_fps_render_and_long_gop(self):
        counter_clip(self.tmp / "c25.mp4", 25, extra=["-c:v", "libx264", "-g", "50", "-bf", "3", "-crf", "10"])
        video_page(self.tmp / "p.html", "c25.mp4", start=0.5, fps=25)
        self.render(self.tmp / "p.html", self.tmp / "o.mp4")
        got = read_counters(self.tmp / "o.mp4", 256, 64)
        self.assertEqual(got, [math.floor(max(0.0, i / 30.0 - 0.5) * 25 + 1e-9) for i in range(60)])

    def test_stills_seek_in_any_order(self):
        counter_clip(self.tmp / "c30.mp4", 30, extra=["-c:v", "libx264", "-g", "1", "-crf", "10"])
        video_page(self.tmp / "p.html", "c30.mp4", start=0.0)
        self.render(self.tmp / "p.html", self.tmp / "s", ["--stills", "1.5,0.2,1.0"])
        for i, frame in enumerate((45, 6, 30)):
            png = self.tmp / "s_{:02d}.png".format(i + 1)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(png), str(self.tmp / "x.mp4")], check=True)
            self.assertEqual(read_counters(self.tmp / "x.mp4", 256, 64)[0], frame)

    def test_page_without_video_is_unchanged(self):
        page = self.tmp / "n.html"
        page.write_text("""<!doctype html><html><body style="margin:0;background:#000"><div id=d style="position:absolute;top:16px;width:32px;height:32px;background:#fff"></div>
<script>/* SYNTHETIC */ window.__timelines={main:{seek(t){document.getElementById('d').style.left=Math.round(t*100)+'px'}}};window.DUR=1;window.READY=true;</script></body></html>""",
                        encoding="utf-8")
        self.render(page, self.tmp / "n.mp4")
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(self.tmp / "n.mp4"), "-f", "rawvideo", "-pix_fmt", "gray", "-"],
                             capture_output=True, check=True).stdout
        n = 256 * 64
        self.assertEqual(len(raw) // n, 30)
        for i in range(30):  # the white square's left edge follows the timeline seek, frame by frame
            row = raw[i * n + 32 * 256:i * n + 33 * 256]
            left = next(x for x in range(256) if row[x] > 128)
            self.assertLessEqual(abs(left - round(i / 30.0 * 100)), 1, i)


@unittest.skipUnless(HAVE_FFMPEG, "needs FFmpeg")
class PrepTest(unittest.TestCase):
    def test_choose_rate(self):
        self.assertEqual(S.choose_rate("25/1", "25/1")[0], 25)
        self.assertEqual(S.choose_rate("30000/1001", "30000/1001")[0], S.Fraction(30000, 1001))
        self.assertEqual(S.choose_rate("50/1", "50/1")[0], 25)
        self.assertEqual(S.choose_rate("60/1", "59.94")[0], S.Fraction(30000, 1001))  # 59.94 halves to NTSC 29.97
        self.assertEqual(S.choose_rate("60/1", "60/1")[0], 30)
        rate, why = S.choose_rate("90000/1", "27.3")
        self.assertEqual(rate, 30)
        self.assertIn("no blending", why)

    def test_hevc_25p_keeps_rate_duration_and_lip_sync(self):
        tmp = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, tmp)
        edit = tmp / "edit"; (edit / "raw").mkdir(parents=True)
        # SYNTHETIC phone-like source: HEVC 25 fps, black with a white flash at 1.00-1.08 s, a beep at the same time
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=black:s=320x568:r=25:d=3,format=yuv420p,"
                        "drawbox=c=white:t=fill:enable='between(t,1.0,1.079)'",
                        "-f", "lavfi", "-i", "sine=f=1000:d=3:sample_rate=48000,volume=enable='not(between(t,1.0,1.08))':volume=0",
                        "-c:v", "libx265", "-x265-params", "log-level=error", "-tag:v", "hvc1", "-c:a", "aac", "-shortest",
                        str(edit / "raw" / "take.mp4")], check=True)
        res = S.prep_footage(edit, "raw/take.mp4")
        self.assertEqual(res["fps"], "25")
        self.assertEqual(res["video"], "raw/take.prep.mp4")
        self.assertLess(abs(res["duration_prepped"] - res["duration_source"]), 0.05)
        probe = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                           "stream=codec_name,pix_fmt,avg_frame_rate:frame=pict_type", "-of", "json",
                                           str(edit / "raw/take.prep.mp4")], capture_output=True, text=True, check=True).stdout)
        st = probe["streams"][0]
        self.assertEqual((st["codec_name"], st["pix_fmt"], st["avg_frame_rate"]), ("h264", "yuv420p", "25/1"))
        self.assertTrue(all(f["pict_type"] == "I" for f in probe["frames"]))  # all-intra
        self.assertEqual(len(probe["frames"]), 75)
        # lip sync: the flash frame and the beep onset agree within one frame
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(edit / "raw/take.prep.mp4"), "-vf", "scale=16:16",
                              "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
        flash = next(i for i in range(len(raw) // 256) if raw[i * 256 + 136] > 128) / 25.0
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(edit / res["audio"]), "-f", "s16le", "-ac", "1", "-"],
                             capture_output=True, check=True).stdout
        import array
        samples = array.array("h", pcm)
        beep = next(i for i, v in enumerate(samples) if abs(v) > 3000) / 48000.0
        self.assertAlmostEqual(flash, 1.0, delta=0.041)
        self.assertAlmostEqual(beep, flash, delta=0.041)


class FootageGateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, self.tmp)
        self.edit = self.tmp / "edit"
        self.proj = A.project_dir(self.edit, "shoot"); self.proj.mkdir(parents=True)
        (self.edit / "raw").mkdir()
        (self.edit / "raw" / "presenter.prep.mp4").write_bytes(b"SYNTHETIC footage v1" * 1000)
        self.gsap = mock.patch.object(A, "vendor_gsap", lambda p: None); self.gsap.start(); self.addCleanup(self.gsap.stop)

    def write(self, footage, src="../../raw/presenter.prep.mp4"):
        (self.proj / "page.html").write_text('<html><video src="{}" data-start="0"></video>SYNTHETIC</html>'.format(src), encoding="utf-8")
        spec = {"composition": "page.html", "aspect": "9:16", "duration": 5, "storyboard": [{"t": 1, "what": "beat"}]}
        if footage is not None:
            spec["footage"] = footage
        write_json(self.proj / "spec.json", spec)

    def approve(self):
        (self.proj / "storyboard").mkdir(exist_ok=True); (self.proj / "storyboard" / "STORYBOARD.md").write_text("synthetic", encoding="utf-8")
        A.anim_approve(self.edit, "shoot", "SYNTHETIC test approval")

    def test_fingerprint_changes_when_footage_changes(self):
        self.write(["raw/presenter.prep.mp4"])
        A.build(self.edit, "shoot")
        self.approve()
        A.require_anim_approval(self.edit, "shoot")
        before = A.anim_fingerprint(self.edit, "shoot")
        self.assertEqual(before, A.anim_fingerprint(self.edit, "shoot"))
        (self.edit / "raw" / "presenter.prep.mp4").write_bytes(b"SYNTHETIC footage v2, re-cut" * 1000)
        self.assertNotEqual(before, A.anim_fingerprint(self.edit, "shoot"))
        with self.assertRaises(ProductionError):
            A.require_anim_approval(self.edit, "shoot")

    def test_large_footage_is_hashed_once(self):
        big = self.edit / "raw" / "presenter.prep.mp4"
        with big.open("wb") as f:
            f.truncate(40 * 1024 * 1024)  # SYNTHETIC sparse 40 MB file
        self.write(["raw/presenter.prep.mp4"])
        first = A.anim_fingerprint(self.edit, "shoot")
        with mock.patch.object(A.E, "file_hash", side_effect=AssertionError("re-hashed")):
            self.assertEqual(first, A.anim_fingerprint(self.edit, "shoot"))

    def test_undeclared_or_missing_footage_is_refused(self):
        self.write(None)
        with self.assertRaises(ProductionError):
            A.build(self.edit, "shoot")
        with self.assertRaises(ProductionError):
            A.anim_fingerprint(self.edit, "shoot")
        self.write(["raw/presenter.prep.mp4"], src="../../raw/other.mp4")
        with self.assertRaises(ProductionError):
            A.build(self.edit, "shoot")
        self.write(["raw/gone.mp4"], src="../../raw/gone.mp4")
        with self.assertRaises(ProductionError):
            A.build(self.edit, "shoot")

    def test_page_without_video_keeps_its_old_fingerprint(self):
        (self.proj / "page.html").write_text("<html>SYNTHETIC no video</html>", encoding="utf-8")
        spec = {"composition": "page.html", "aspect": "9:16", "duration": 5, "storyboard": [{"t": 1, "what": "beat"}]}
        write_json(self.proj / "spec.json", spec)
        old = A.fingerprint({"spec": spec, "files": {"page.html": A.file_hash(self.proj / "page.html")}})
        self.assertEqual(A.anim_fingerprint(self.edit, "shoot"), old)


def track(face, secs=6, w=1080, h=1920):
    """SYNTHETIC face track in reframe.track's format."""
    return {"width": w, "height": h, "samples": [{"t": i * 0.25 + 0.125, "face": face} for i in range(int(secs * 4))]}


def overlaps(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


class SubtitlePlacementTest(unittest.TestCase):
    PLAN = {"segments": [{"start": 0, "end": 2, "mode": "FULL"}, {"start": 2, "end": 4, "mode": "SPLIT"}, {"start": 4, "end": 6, "mode": "ANIM"}]}

    def strip(self, row):
        return (0.3, row["top_px"] / 1920.0, 0.7, row["bottom_px"] / 1920.0)

    def test_full_defaults_and_split_line(self):
        r = S.place_subtitles(track([0.5, 0.40, 0.19]), self.PLAN)
        full, split, anim = r["segments"]
        self.assertTrue(r["ok"], r["problems"])
        self.assertEqual(full["y"], 0.74)
        self.assertTrue(0.72 <= full["y"] <= 0.76)
        self.assertEqual(split["y"], 0.5)
        self.assertEqual(anim["y"], 0.76)
        self.assertEqual(len(r["moves"]), 2)
        self.assertEqual(r["moves"][0]["fade_out"], [2.0, 2.15])
        self.assertEqual(r["moves"][0]["fade_in"], [2.65, 2.85])

    def test_low_face_pushes_the_subtitle_below_the_chin_and_out_of_the_face(self):
        face = [0.5, 0.60, 0.20]
        r = S.place_subtitles(track(face), {"segments": [{"start": 0, "end": 6, "mode": "FULL"}]})
        row = r["segments"][0]
        zone = S.face_zone(face, 1080, 1920, 1080, 1920)
        self.assertTrue(r["ok"])
        self.assertGreaterEqual(row["top_px"] / 1920.0 + 1e-6, zone[3] + S.CHIN_GAP)
        self.assertFalse(overlaps(self.strip(row), zone))
        self.assertLessEqual(row["bottom_px"], round(1920 * (1 - S.FOOTER)))  # never in the footer zone

    def test_face_too_low_is_a_conflict_not_a_subtitle_on_the_mouth(self):
        r = S.place_subtitles(track([0.5, 0.78, 0.18]), {"segments": [{"start": 0, "end": 6, "mode": "FULL"}]})
        self.assertFalse(r["ok"])
        self.assertIn("reframe", r["problems"][0])

    def test_split_face_on_the_line_is_flagged(self):
        r = S.place_subtitles(track([0.5, 0.20, 0.19]), {"segments": [{"start": 0, "end": 6, "mode": "SPLIT"}], "split": {"shift": 0.27, "scale": 1.0}})
        self.assertFalse(r["ok"])

    def test_landscape_source_is_mapped_through_cover(self):
        # SYNTHETIC 16:9 source shown with object-fit cover in 9:16: vertical fractions map 1:1, horizontal are widened
        zone = S.face_zone([0.5, 0.5, 0.2], 1920, 1080, 1080, 1920)
        self.assertAlmostEqual(zone[1], 0.4)
        self.assertAlmostEqual(zone[3], 0.62)

    def test_subtitle_plan_writes_json_and_js(self):
        tmp = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, tmp)
        write_json(tmp / "plan.json", dict(self.PLAN, footage="raw/presenter.prep.mp4"))
        with mock.patch("aifilm.editor.reframe.track", return_value=track([0.5, 0.4, 0.19])):
            out = S.subtitle_plan(tmp, "plan.json", "anim/shoot/subs")
        self.assertTrue(out["js"].endswith("subs.js"))
        js = (tmp / "anim/shoot/subs.js").read_text(encoding="utf-8")
        self.assertTrue(js.startswith("window.SUBS = "))
        self.assertEqual(json.loads((tmp / "anim/shoot/subs.json").read_text())["segments"][1]["y_px"], 960)
        with mock.patch("aifilm.editor.reframe.track", return_value=track([0.5, 0.8, 0.19])):
            with self.assertRaises(ProductionError):
                S.subtitle_plan(tmp, "plan.json", "anim/shoot/subs")


@unittest.skipUnless(HAVE_RENDER, "needs node, Playwright's Chromium and FFmpeg")
class SubCheckTest(unittest.TestCase):
    def test_flags_subtitle_on_face_and_content_only(self):
        tmp = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, tmp)
        counter_clip(tmp / "v.mp4", 30, secs=2, w=270, h=480, extra=["-c:v", "libx264", "-g", "1"])
        faces = tmp / "faces.json"
        faces.write_text(json.dumps(track([0.5, 0.40, 0.19], secs=2, w=270, h=480)), encoding="utf-8")

        def page(sub_top, box_top):
            p = tmp / "p{}_{}.html".format(sub_top, box_top)
            p.write_text("""<!doctype html><html><body style="margin:0;width:270px;height:480px;overflow:hidden;background:#000">
<div class="anim-layer" style="position:absolute;inset:0"><div class="box" style="position:absolute;left:60px;top:{b}px;width:150px;height:40px;background:#ED6324">Box</div></div>
<div class="presenter" style="position:absolute;left:0;top:240px;width:270px;height:240px;overflow:hidden">
<video src="v.mp4" data-start="0" muted style="position:absolute;left:0;top:0;width:270px;height:480px;object-fit:cover"></video></div>
<div class="sub" style="position:absolute;left:70px;top:{s}px;width:130px;height:18px;background:#fff;color:#B45C32;font-size:12px">SYNTHETIC sub</div>
<script>window.__timelines={{main:{{seek(){{}}}}}};window.DUR=1;window.READY=true;</script></body></html>""".format(s=sub_top, b=box_top), encoding="utf-8")
            return p

        # SPLIT: the presenter window is the lower half and the footage moved down with it, so the tracked face
        # (0.40 H of the source) is at 240 + 192 = 432 px; the subtitle on the line (231-249 px) is clear of it.
        ok = S.subcheck(page(231, 100), "270x480", faces, 0.5)
        self.assertTrue(ok["ok"], ok["report"])
        on_box = S.subcheck(page(110, 100), "270x480", faces, 0.5)
        self.assertFalse(on_box["ok"])
        self.assertIn("ON", on_box["report"])
        under_window = S.subcheck(page(231, 400), "270x480", faces, 0.5)  # a box hidden behind the presenter does not count
        self.assertTrue(under_window["ok"], under_window["report"])

    def test_flags_subtitle_on_the_face_in_full(self):
        tmp = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, tmp)
        counter_clip(tmp / "v.mp4", 30, secs=2, w=270, h=480, extra=["-c:v", "libx264", "-g", "1"])
        faces = tmp / "faces.json"
        faces.write_text(json.dumps(track([0.5, 0.40, 0.19], secs=2, w=270, h=480)), encoding="utf-8")
        for top, clean in ((200, False), (355, True)):  # face 0.40 H = 192 px, chin 0.514 H; the FULL band ~0.74 H
            p = tmp / "f{}.html".format(top)
            p.write_text("""<!doctype html><html><body style="margin:0;background:#000">
<div class="presenter" style="position:absolute;inset:0;overflow:hidden"><video src="v.mp4" data-start="0" muted style="width:270px;height:480px;object-fit:cover"></video></div>
<div class="sub" style="position:absolute;left:70px;top:{}px;width:130px;height:18px;background:#fff">SYNTHETIC sub</div>
<script>window.__timelines={{main:{{seek(){{}}}}}};window.DUR=1;window.READY=true;</script></body></html>""".format(top), encoding="utf-8")
            r = S.subcheck(p, "270x480", faces, 0.5)
            self.assertEqual(r["ok"], clean, r["report"])
            if not clean:
                self.assertIn("FACE", r["report"])

    def test_cli_exit_code(self):
        tmp = Path(tempfile.mkdtemp()); self.addCleanup(shutil.rmtree, tmp)
        p = tmp / "p.html"
        p.write_text("""<html><body><div class="sub">SYNTHETIC</div><script>window.__timelines={main:{seek(){}}};window.DUR=0.2;window.READY=true;</script></body></html>""", encoding="utf-8")
        faces = tmp / "f.json"; faces.write_text(json.dumps({"width": 1, "height": 1, "samples": []}), encoding="utf-8")
        self.assertEqual(main(["shoot-check", str(p), "--size", "200x200", "--faces", str(faces)]), 0)


if __name__ == "__main__":
    unittest.main()
