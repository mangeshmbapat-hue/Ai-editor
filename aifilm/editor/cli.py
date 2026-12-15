"""`python3 -m aifilm.editor` (alias `mann`): Mann, the AI video editor's command line.

Flow: doctor -> ingest -> transcribe -> assets -> suggest -> [owner: approve-style, lock-script]
-> autocut (draft EDL) -> Mann refines -> storyboard -> [owner: approve] -> render -> qc -> deliver.
Corrections: status tells whole vs part; part -> storyboard --changed + preview-part -> approve --clips -> render.
Style lab: fetch -> analyze-style -> publish-style.
"""

import argparse
import json
import sys
from pathlib import Path

from ..core import ProductionError
from . import craft as C
from . import edl as E
from . import engine as G
from . import media as M
from . import render as R
from . import style as S
from . import tools as T


def parser():
    root = argparse.ArgumentParser(prog="mann", description="Mann: AI video editor (FFmpeg, Whisper, yt-dlp, Hyperframes)")
    c = root.add_subparsers(dest="command", required=True)
    c.add_parser("doctor", help="Check which editing tools are installed")
    p = c.add_parser("ingest", help="Copy the owner's raw files into <edit>/raw and record probe + sha256")
    p.add_argument("edit")
    p.add_argument("files", nargs="+")
    p.add_argument("--link", action="store_true", help="Symlink instead of copying (large footage)")
    p = c.add_parser("transcribe", help="Whisper transcript + word-timed phone captions")
    p.add_argument("media")
    p.add_argument("out_dir")
    p.add_argument("--model", default="small")
    p.add_argument("--language", help="e.g. hi, en; omit to auto-detect")
    p.add_argument("--max-words", type=int, default=4)
    p = c.add_parser("scenes", help="List detected cuts in a video")
    p.add_argument("video")
    p.add_argument("--threshold", type=float, default=0.3)
    p = c.add_parser("validate", help="Validate <edit>/edl.json and print the timeline")
    p.add_argument("edit")
    p = c.add_parser("assets", help="Analyse every ingested file (shots, motion, colour, audio, beats); cached by hash")
    p.add_argument("edit")
    p = c.add_parser("suggest", help="Smart engine: best styles, unique ideas, hooks and problems for this footage")
    p.add_argument("edit")
    p.add_argument("--aspect", choices=sorted(G.SIZES))
    p = c.add_parser("autocut", help="Draft edl.json from the footage in a catalog style")
    p.add_argument("edit")
    p.add_argument("--style", required=True)
    p.add_argument("--seconds", type=float)
    p.add_argument("--aspect", choices=sorted(G.SIZES))
    p = c.add_parser("beats", help="Tempo and beat times of a music file")
    p.add_argument("audio")
    p = c.add_parser("library-scan", help="Index a reusable music/SFX/LUT/overlay folder")
    p.add_argument("folder")
    p = c.add_parser("styles", help="List the 50 catalog styles")
    p.add_argument("--family")
    p = c.add_parser("craft", help="The craft rulebook: cuts, continuity, eyelines, composition, typography, colour, safe zones, sound...")
    p.add_argument("--domain")
    p = c.add_parser("craft-check", help="Automatic craft checks on <edit>/edl.json (also run by storyboard and qc)")
    p.add_argument("edit")
    p.add_argument("--no-contrast", action="store_true", help="Skip sampling frames for text contrast")
    c.add_parser("pairings", help="Font pairings (Devanagari support verified)")
    c.add_parser("themes", help="Colour themes")
    p = c.add_parser("fonts-install", help="Fetch open-licensed fonts from npm (@fontsource), merge Latin+Devanagari, install")
    p.add_argument("families", nargs="*")
    p.add_argument("--pairing")
    p.add_argument("--weights", default="400,700")
    p = c.add_parser("approve-style", help="Owner decision 1: record the finalised style")
    p.add_argument("edit")
    p.add_argument("slug")
    p.add_argument("--words", required=True)
    p = c.add_parser("lock-script", help="Owner decision 2: lock the script file (its hash is checked before storyboard)")
    p.add_argument("edit")
    p.add_argument("file", help="Path inside the edit folder, e.g. SCRIPT.md")
    p.add_argument("--words", required=True)
    p = c.add_parser("status", help="What still needs the owner: nothing, some parts, or the whole video")
    p.add_argument("edit")
    p = c.add_parser("storyboard", help="Numbered frames + STORYBOARD.md (owner decision 3); --changed/--only for one-part corrections")
    p.add_argument("edit")
    p.add_argument("--two", action="store_true", help="Two frames per clip (start and end)")
    p.add_argument("--only", help="Comma-separated clip ids: a part storyboard")
    p.add_argument("--changed", action="store_true", help="Whole storyboard if a global setting changed, else only the changed clips")
    p = c.add_parser("preview-part", help="Quick 720p video of the corrected part (plus neighbours) for the owner's check")
    p.add_argument("edit")
    p.add_argument("--clips", required=True)
    p = c.add_parser("approve", help="Record the owner's explicit approval (their exact words)")
    p.add_argument("edit")
    p.add_argument("--words", required=True)
    p.add_argument("--clips", help="Approve only these corrected clips (comma-separated)")
    p.add_argument("--final", action="store_true", help="Approve the final cut instead of the storyboard")
    p = c.add_parser("render", help="Render the approved EDL to renders/master.mp4 (+ 720p preview)")
    p.add_argument("edit")
    p.add_argument("--no-preview", action="store_true")
    p.add_argument("--quality", choices=["draft", "standard", "best"], default="standard",
                   help="Encoder speed/quality: draft (fastest), standard (default), best (slowest, smallest files)")
    p = c.add_parser("qc", help="Measure the master against the EDL, editor/rules.json and the style target")
    p.add_argument("edit")
    p.add_argument("--frames", type=float, default=1.5, help="Also export QC frames every N seconds (0 = none)")
    p = c.add_parser("fetch", help="Download a reference video with yt-dlp (for style study)")
    p.add_argument("url")
    p.add_argument("dest")
    p = c.add_parser("analyze-style", help="Break down a reference video's editing style")
    p.add_argument("video")
    p.add_argument("workdir")
    p.add_argument("--name", required=True)
    p.add_argument("--threshold", type=float, default=0.3)
    p.add_argument("--transcript", help="SRT of the reference, for speech rate")
    p = c.add_parser("publish-style", help="Save a finished STYLE_SHEET.md + targets to editor/styles/<slug>/")
    p.add_argument("workdir")
    p.add_argument("slug")
    p = c.add_parser("mg-new", help="Scaffold a Hyperframes motion-graphics composition in <edit>/mg/<name>")
    p.add_argument("edit")
    p.add_argument("name")
    p.add_argument("--resolution", default="portrait")
    p = c.add_parser("mg-render", help="Render <edit>/mg/<name> to a .mov with alpha for an overlay")
    p.add_argument("edit")
    p.add_argument("name")
    p.add_argument("--opaque", action="store_true", help="Render .mp4 without alpha")
    p = c.add_parser("faceless-stills", help="Faceless Editor: turn the still images in <edit>/raw into still clips the EDL can cut and move")
    p.add_argument("edit")
    p.add_argument("--seconds", type=float, default=8.0)
    p.add_argument("--aspect", default="9:16")
    p = c.add_parser("faceless-plan", help="Faceless Editor: draft edl.json from the voiceover's word timings and the visuals, in the house style")
    p.add_argument("edit")
    p.add_argument("--voice", required=True, help="voiceover file inside the edit, e.g. raw/vo.mp3")
    p.add_argument("--words", required=True, help="word timings: transcribe JSON or studio/word_timing.py output")
    p.add_argument("--visuals", nargs="*", help="visual clips in story order (default: every video in raw/, sorted)")
    p.add_argument("--cta", help="the end-card line the owner gave for this video")
    p.add_argument("--title", help="the hook text on screen in the first second (default: the first sentence)")
    p.add_argument("--music", help="music file inside the edit")
    p.add_argument("--captions", action="store_true", help="burn a word-highlight subtitle track; only when the owner asks for subtitles (owner rule 2026-11-10)")
    p.add_argument("--aspect", default="9:16")
    p.add_argument("--end-card", type=float, default=5.0)
    p.add_argument("--theme", help="colour theme for the whole video (faceless-themes lists them)")
    p.add_argument("--texts", help="JSON file {scene number: on-screen words} with the editor's own text picks")
    p = c.add_parser("cutout", help="Faceless Editor: background-removed PNG of a real photo (rembg)")
    p.add_argument("src")
    p.add_argument("out")
    p = c.add_parser("faceless-card", help="Faceless Editor: real-photo cutout on the theme gradient, with soft shadow and reflection")
    p.add_argument("src")
    p.add_argument("out")
    p.add_argument("--theme")
    p.add_argument("--width", type=float, default=0.68)
    p.add_argument("--photo", action="store_true", help="full-bleed place/scene photo with theme bands instead of a cutout")
    p.add_argument("--panel", choices=["top", "center", "bottom"], help="frosted-glass panel where the text will sit")
    p = c.add_parser("faceless-themes", help="Faceless Editor: list the colour themes")
    p = c.add_parser("faceless-level", help="Faceless Editor: put music and every SFX at the owner's voice-first levels and drop banned FX")
    p.add_argument("edit")
    p = c.add_parser("anim-new", help="Animation Editor: build anim/<name>/ (HTML + house motion runtime) from a scene spec.json")
    p.add_argument("edit")
    p.add_argument("spec", help="scene list JSON (see editor/styles/animation-product-promo/spec.example.json)")
    p.add_argument("--name", default="promo")
    p = c.add_parser("anim-themes", help="Animation Editor: the four learned colour themes")
    p.add_argument("--brand", help="derive a theme from this brand colour (#rrggbb)")
    p.add_argument("--base", default="lavender")
    p = c.add_parser("anim-storyboard", help="Animation Editor: one frame per scene + STORYBOARD.md for the owner's approval")
    p.add_argument("edit")
    p.add_argument("--name", default="promo")
    p = c.add_parser("anim-approve", help="Animation Editor: record the owner's storyboard approval (their exact words) for this exact spec")
    p.add_argument("edit")
    p.add_argument("--name", default="promo")
    p.add_argument("--words", required=True)
    p = c.add_parser("anim-render", help="Animation Editor: render the approved animation to renders/<name>.mp4")
    p.add_argument("edit")
    p.add_argument("--name", default="promo")
    p.add_argument("--audio", help="music bed inside the edit, e.g. raw/bed.wav (levelled to -14 LUFS, stops 2.4 s before the end)")
    p.add_argument("--fps", type=int, default=30)
    p = c.add_parser("shoot-prep", help="SHOOT format: phone footage -> constant-rate all-intra H.264 <stem>.prep.mp4 + <stem>.prep.wav")
    p.add_argument("edit")
    p.add_argument("footage", help="edit-relative source, e.g. raw/take1.mov")
    p.add_argument("--fps", default="auto", help="auto (keep 24/25/30, halve 50/60, else 30) or a rate like 30")
    p.add_argument("--gop", type=int, default=1, help="keyframe interval in frames (1 = all-intra, fastest exact seeks)")
    p.add_argument("--crf", type=int, default=16)
    p.add_argument("--out", help="edit-relative output path without extension (default raw/<stem>.prep)")
    p = c.add_parser("shoot-subs", help="SHOOT format: subtitle band per segment from the face track -> <out>.json + <out>.js (window.SUBS)")
    p.add_argument("edit")
    p.add_argument("plan", help="edit-relative plan JSON: {footage, segments:[{start,end,mode}], split_line, split:{shift,scale}}")
    p.add_argument("--out", required=True, help="edit-relative output without extension, e.g. anim/<name>/subs")
    p = c.add_parser("shoot-check", help="SHOOT format: no visible subtitle on the tracked face or the animation (anim/subcheck.cjs)")
    p.add_argument("page")
    p.add_argument("--size", default="1080x1920")
    p.add_argument("--faces", required=True, help="face track JSON from reframe.track (<edit>/analysis/*-faces-v*.json)")
    p.add_argument("--step", type=float, default=0.1)
    return root


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        cmd = args.command
        if cmd == "doctor":
            result = T.doctor()
        elif cmd == "ingest":
            result = T.ingest(args.edit, args.files, args.link)
        elif cmd == "transcribe":
            result = T.transcribe(args.media, args.out_dir, args.model, args.language, args.max_words)
        elif cmd == "scenes":
            result = {"cuts": M.scene_cuts(args.video, args.threshold)}
        elif cmd == "validate":
            edl = E.load(args.edit)
            rows, total = E.timeline(edl)
            result = {"total": total, "pace": E.pace(edl), "timeline": rows, "storyboard_approved": E.approved(args.edit, edl)}
        elif cmd == "assets":
            result = G.assets(args.edit)
        elif cmd == "suggest":
            r = G.suggest(args.edit, args.aspect)
            result = {"suggestions": str(Path(args.edit) / "SUGGESTIONS.md"), "recommended": r["recommended"], "experiment": r["experiment"],
                      "problems": r["problems"]}
        elif cmd == "autocut":
            result = G.autocut(args.edit, args.style, args.seconds, args.aspect)
        elif cmd == "beats":
            result = G.beats(args.audio)
        elif cmd == "library-scan":
            result = {"indexed": len(G.library_scan(args.folder))}
        elif cmd == "styles":
            result = [{"slug": s["slug"], "name": s["name"], "family": s["family"], "best_for": s["best_for"]}
                      for s in G.catalog() if not args.family or s["family"] == args.family]
        elif cmd == "craft":
            result = [{"id": r["id"], "domain": r["domain"], "name": r["name"], "check": r["check"], "how": r["how"]} for r in C.rules(args.domain)]
        elif cmd == "craft-check":
            findings = C.check(args.edit, E.load(args.edit), sample_contrast=not args.no_contrast)
            print(json.dumps(findings, indent=2, ensure_ascii=False))
            return 1 if any(f["result"] == "fail" for f in findings) else 0
        elif cmd == "pairings":
            result = C.data()["font_pairings"]
        elif cmd == "themes":
            result = C.data()["colour_themes"]
        elif cmd == "fonts-install":
            from . import fonts as F
            if args.pairing:
                result = F.install_pairing(C.pairing(args.pairing))
            else:
                result = [f for fam in args.families for f in F.install(fam, [int(w) for w in args.weights.split(",")])]
        elif cmd == "approve-style":
            if not (R.STYLES / args.slug / "style.json").exists():
                G.style(args.slug)
            result = E.approve_style(args.edit, args.slug, args.words)
        elif cmd == "lock-script":
            result = E.lock_script(args.edit, args.file, args.words)
        elif cmd == "status":
            edl = E.load(args.edit)
            result = E.status(args.edit, edl)
        elif cmd == "storyboard":
            only = [x.strip() for x in args.only.split(",")] if args.only else None
            if args.changed and not only:
                st = E.status(args.edit, E.load(args.edit))
                if st["scope"] == "none":
                    print(json.dumps({"scope": "none", "message": "Nothing changed since the owner's approval"}, indent=2))
                    return 0
                only = st["changed_clips"] if st["scope"] == "part" else None
            rec = E.storyboard(args.edit, 2 if args.two else 1, only)
            name = "part/PART.md" if only else "STORYBOARD.md"
            result = {"scope": rec["scope"], "storyboard": str(Path(args.edit) / "storyboard" / name),
                      "frames": [f["file"] for f in rec["frames"]], "pace": rec["pace"], "changes": rec["changes_since_previous"]}
        elif cmd == "preview-part":
            result = R.preview_part(args.edit, [x.strip() for x in args.clips.split(",")])
        elif cmd == "approve":
            clips = [x.strip() for x in args.clips.split(",")] if args.clips else None
            result = E.approve(args.edit, args.words, kind="final" if args.final else "storyboard", clips=clips)
        elif cmd == "render":
            result = R.render(args.edit, preview=not args.no_preview, quality=args.quality)
        elif cmd == "qc":
            rec = R.qc(args.edit)
            frames = R.contact_frames(args.edit, args.frames) if args.frames else []
            result = {"passed": rec["passed"], "checks": rec["checks"], "qc_frames": len(frames), "report": str(Path(args.edit) / "renders" / "QC.md")}
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return 0 if rec["passed"] else 1
        elif cmd == "fetch":
            result = {"file": T.fetch(args.url, args.dest)}
        elif cmd == "analyze-style":
            a = S.analyze(args.video, args.workdir, args.name, args.threshold, args.transcript)
            result = {"draft": str(Path(args.workdir) / "STYLE_SHEET.draft.md"), "targets": S.targets(a), "frames": len(a["frames"])}
        elif cmd == "publish-style":
            result = {"saved": str(S.publish(args.workdir, R.STYLES, args.slug))}
        elif cmd == "faceless-stills":
            from . import faceless as FL
            result = {"stills": FL.stills(args.edit, args.seconds, args.aspect)}
        elif cmd == "faceless-plan":
            from . import faceless as FL
            result = FL.plan(args.edit, args.voice, args.words, args.visuals, args.cta, args.title, args.captions, args.music,
                             args.aspect, args.end_card, theme_name=args.theme,
                             texts=json.loads(Path(args.texts).read_text(encoding="utf-8")) if args.texts else None)
        elif cmd == "cutout":
            from . import faceless as FL
            result = {"cutout": FL.cutout(args.src, args.out)}
        elif cmd == "faceless-card":
            from . import faceless as FL
            result = {"card": FL.photo_card(args.src, args.out, args.theme) if args.photo else FL.card(args.src, args.out, args.theme, width=args.width, panel=args.panel)}
        elif cmd == "faceless-themes":
            from . import faceless as FL
            result = {k: {"name": v["name"], "use": v["use"]} for k, v in FL.themes()["themes"].items()}
        elif cmd == "faceless-level":
            from . import faceless as FL
            result = FL.level(args.edit)
        elif cmd.startswith("anim-"):
            from . import animation as AN
            if cmd == "anim-new":
                result = AN.anim_new(args.edit, args.spec, args.name)
            elif cmd == "anim-themes":
                result = AN.theme_from_brand(args.brand, args.base) if args.brand else AN.THEMES
            elif cmd == "anim-storyboard":
                result = AN.storyboard(args.edit, args.name)
            elif cmd == "anim-approve":
                result = AN.anim_approve(args.edit, args.name, args.words)
            else:
                result = AN.anim_render(args.edit, args.name, args.audio, args.fps)
        elif cmd.startswith("shoot-"):
            from . import shoot as SH
            if cmd == "shoot-prep":
                result = SH.prep_footage(args.edit, args.footage, args.fps, args.gop, args.crf, args.out)
            elif cmd == "shoot-subs":
                result = SH.subtitle_plan(args.edit, args.plan, args.out)
            else:
                result = SH.subcheck(args.page, args.size, args.faces, args.step)
                print(result["report"])
                return 0 if result["ok"] else 1
        elif cmd == "mg-new":
            result = {"composition": T.mg_new(args.edit, args.name, args.resolution)}
        elif cmd == "mg-render":
            result = {"file": T.mg_render(args.edit, args.name, alpha=not args.opaque)}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except ProductionError as exc:
        print("error: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
