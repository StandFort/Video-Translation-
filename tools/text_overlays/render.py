"""Render the text overlays listed in overlays.yaml.

    python render.py S19              every overlay of beat S19 (S19_total.mov ...)
    python render.py S10_chapter S13  specific overlays and/or beats
    python render.py --all            everything
    python render.py --list           list overlay ids and durations
    python render.py --sheet          only rebuild the contact sheet and run the layout checks
    python render.py --alpha-test S19_total   overlay a rendered .mov on a bright image and check alpha
    python render.py --black-mp4 --all        only remake the _black.mp4 files from the existing .mov files

Each overlay gives out/<id>.mov (ProRes 4444 with alpha, 1920x1080, 24 fps),
out/<id>_preview.mp4 (the same over dark grey) and out/<id>_black.mp4 (over pure black, for
CapCut: put it above the footage and set its blend mode to Screen). Every run also rebuilds
out/contact_sheet.png.
"""
from __future__ import annotations

import argparse
import math
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import sfx  # noqa: E402
import templates  # noqa: E402
from textengine import FONT_DIR, H, W, hex_rgb  # noqa: E402

FFMPEG = os.environ.get("FFMPEG", "ffmpeg")

BUILTIN_DEFAULTS = {
    "fade_in": 12, "fade_out": 10, "drift": 12, "min_hold": 2.0, "words_per_second": 3.0,
    "count_duration": 1.75, "type_cps": 22, "cursor_linger": 1.0, "list_stagger": 0.5,
    "stamp_stagger": 1.25, "typing": 1.0, "crossfade_hold": 1.0, "crossfade_frames": 12, "rule_frames": 10,
}


# --------------------------------------------------------------------------- spec

def load_spec(path: Path):
    with open(path, encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    defaults = dict(BUILTIN_DEFAULTS)
    defaults.update(data.get("defaults") or {})
    fps = int(data.get("fps", 24))
    entries, seen = [], set()
    for raw in data["overlays"]:
        if "id" not in raw or "template" not in raw:
            raise SystemExit(f"overlays.yaml: every entry needs an id and a template: {raw}")
        if raw["id"] in seen:
            raise SystemExit(f"overlays.yaml: duplicate id {raw['id']}")
        seen.add(raw["id"])
        e = dict(defaults)
        e.update(raw)
        e["fps"] = fps
        entries.append(e)
    return data, entries


def select(entries, targets):
    chosen = []
    for t in targets:
        hits = [e for e in entries if e["id"] == t or e["id"].split("_")[0] == t]
        if not hits:
            raise SystemExit(f"No overlay matches '{t}'. Use --list to see the ids.")
        chosen += [h for h in hits if h not in chosen]
    return chosen


# --------------------------------------------------------------------------- encoding

COLOR_TAGS = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]


AAC = ["-c:a", "aac", "-b:a", "192k"]


def encoders(mov: Path, mp4: Path | None, fps: int, log, wav: Path):
    """ffmpeg processes fed with frames on stdin; the sound effects come from `wav`."""
    audio_in = ["-i", str(wav), "-map", "0:v", "-map", "1:a"]
    mov_cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
               "-f", "rawvideo", "-pix_fmt", "rgba64le", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", *audio_in,
               "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int",
               "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", "-alpha_bits", "16",
               "-vendor", "apl0", *COLOR_TAGS, "-c:a", "pcm_s16le", "-r", str(fps), str(mov)]
    procs = [subprocess.Popen(mov_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log)]
    if mp4 is not None:
        mp4_cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", *audio_in,
                   "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p",
                   "-c:v", "libx264", "-preset", "medium", "-crf", "17", *COLOR_TAGS, *AAC,
                   "-movflags", "+faststart", "-r", str(fps), str(mp4)]
        procs.append(subprocess.Popen(mp4_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=log))
    return procs


def black_mp4(mov: Path, mp4: Path, fps: int):
    """The finished .mov over pure black as an H.264 MP4, for editors that ignore alpha (CapCut).
    Above the footage with blend mode Screen, black adds nothing and the text shows."""
    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={fps}", "-i", str(mov),
           "-filter_complex", "[1:v]format=yuva444p10le[o];[0:v][o]overlay=format=yuv444:shortest=1,format=yuv420p[v]",
           "-map", "[v]", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "16", *COLOR_TAGS, *AAC,
           "-movflags", "+faststart", "-r", str(fps), str(mp4)]
    subprocess.run(cmd, check=True)
    return mp4


def to_rgba64(frame):
    a = frame[..., 3:4]
    rgb = np.zeros((H, W, 3), np.float32)
    np.divide(frame[..., :3], a, out=rgb, where=a > 1e-6)  # straight (un-premultiplied) alpha
    out = np.empty((H, W, 4), np.uint16)
    out[..., :3] = np.clip(rgb, 0, 1) * 65535 + 0.5
    out[..., 3] = np.clip(frame[..., 3], 0, 1) * 65535 + 0.5
    return out.tobytes()


def over_bg(frame, bg):
    rgb = frame[..., :3] + np.asarray(bg, np.float32) * (1 - frame[..., 3:4])
    return (np.clip(rgb, 0, 1) * 255 + 0.5).astype(np.uint8)


def render_entry(entry, out_dir: str, preview: bool, bg):
    t0 = time.time()
    ov = templates.build(entry)
    out = Path(out_dir)
    mov, mp4 = out / f"{ov.id}.mov", (out / f"{ov.id}_preview.mp4") if preview else None
    wav = out / f"{ov.id}_sfx.wav"
    sfx.write_wav(wav, sfx.soundtrack(ov, entry))
    with tempfile.TemporaryFile() as log:
        procs = encoders(mov, mp4, ov.fps, log, wav)
        last, b16, b8 = None, None, None
        try:
            for f in range(ov.duration):
                sig, states = ov.frame(f)
                if sig != last:
                    fr = ov.compose(states)
                    b16 = to_rgba64(fr)
                    b8 = over_bg(fr, bg).tobytes() if preview else None
                    last = sig
                procs[0].stdin.write(b16)
                if preview:
                    procs[1].stdin.write(b8)
        finally:
            for p in procs:
                p.stdin.close()
            codes = [p.wait() for p in procs]
        if any(codes):
            log.seek(0)
            raise RuntimeError(f"ffmpeg failed for {ov.id}: {log.read().decode(errors='replace')}")
    if preview:
        black_mp4(mov, out / f"{ov.id}_black.mp4", ov.fps)
    return ov.id, ov.duration / ov.fps, time.time() - t0


# --------------------------------------------------------------------------- checks + contact sheet

SAFE = (templates.SAFE_L, templates.SAFE_T, templates.SAFE_R, templates.SAFE_B)
SOLID = 0.65  # alpha above the 60 % shadow: counts as text / panel, not shadow


def solid_box(layer):
    if layer is None:
        return None
    a = layer.img[..., 3] > SOLID
    if not a.any():
        return None
    ys, xs = np.nonzero(a)
    return (layer.x + xs.min(), layer.y + ys.min(), layer.x + xs.max() + 1, layer.y + ys.max() + 1)


def overlaps(a, b, slack=2):
    return a[0] < b[2] - slack and b[0] < a[2] - slack and a[1] < b[3] - slack and b[1] < a[3] - slack


def check_overlay(ov):
    """Problems at the fully-on frame: text outside the title-safe area, or elements overlapping."""
    problems = []
    _, states = ov.frame(ov.full_on)
    boxes = []
    for el, op, dx, dy, sc, key, layer in states:
        b = solid_box(layer)
        if b is None:
            continue
        b = (b[0] + dx, b[1] + dy, b[2] + dx, b[3] + dy)
        boxes.append((el.label, b))
        if b[0] < SAFE[0] - 0.5 or b[1] < SAFE[1] - 0.5 or b[2] > SAFE[2] + 0.5 or b[3] > SAFE[3] + 0.5:
            problems.append(f"{el.label} outside title-safe area: box {tuple(round(v) for v in b)}")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            (la, a), (lb, b) = boxes[i], boxes[j]
            if "panel" in (la, lb):
                continue
            if overlaps(a, b):
                problems.append(f"{la} overlaps {lb}")
    return problems


def sheet_font(size):
    return ImageFont.truetype(str(FONT_DIR / "Inter-Medium.ttf"), size)


def contact_sheet(entries, path: Path, bg):
    cols, tw, th, lab = 5, 480, 270, 40
    gap = 16
    rows = math.ceil(len(entries) / cols)
    sheet = Image.new("RGB", (cols * (tw + gap) + gap, rows * (th + lab + gap) + gap + 60), (12, 12, 13))
    d = ImageDraw.Draw(sheet)
    d.text((gap, 18), f"Text overlays: {len(entries)} clips at their fully-on frame (dashed box = title-safe area)",
           fill=(200, 200, 200), font=sheet_font(22))
    report = {}
    for i, e in enumerate(entries):
        ov = templates.build(e)
        report[ov.id] = check_overlay(ov)
        img = Image.fromarray(over_bg(ov.render(ov.full_on), bg)).resize((tw, th), Image.LANCZOS)
        g = ImageDraw.Draw(img)
        s = tw / W
        x0, y0, x1, y1 = (v * s for v in SAFE)
        for k in range(int(x0), int(x1), 8):
            g.line([(k, y0), (k + 4, y0)], fill=(90, 90, 90))
            g.line([(k, y1), (k + 4, y1)], fill=(90, 90, 90))
        for k in range(int(y0), int(y1), 8):
            g.line([(x0, k), (x0, k + 4)], fill=(90, 90, 90))
            g.line([(x1, k), (x1, k + 4)], fill=(90, 90, 90))
        r, c = divmod(i, cols)
        px, py = gap + c * (tw + gap), 60 + gap + r * (th + lab + gap)
        sheet.paste(img, (px, py))
        flag = "  !" if report[ov.id] else ""
        d.text((px, py + th + 8), f"{ov.id}   {ov.duration / ov.fps:.1f} s{flag}",
               fill=(230, 90, 90) if flag else (190, 190, 190), font=sheet_font(18))
    sheet.save(path)
    return report


def alpha_test(mov: Path, out_png: Path, at: float):
    """Overlay the .mov on a bright yellow image and check that the background shows through."""
    bright = (242, 208, 75)
    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "lavfi", "-i", f"color=c=0x{bright[0]:02X}{bright[1]:02X}{bright[2]:02X}:s={W}x{H}:r=24",
           "-ss", str(at), "-i", str(mov),
           "-filter_complex", "[1:v]format=yuva444p10le[o];[0:v][o]overlay=format=auto:shortest=1,format=rgb24",
           "-frames:v", "1", str(out_png)]
    subprocess.run(cmd, check=True)
    img = np.asarray(Image.open(out_png).convert("RGB")).astype(int)
    corners = [img[5, 5], img[5, W - 6], img[H - 6, 5], img[H - 6, W - 6], img[H // 2, 40]]
    ok = all(np.abs(c - bright).max() <= 2 for c in corners)
    probe = subprocess.run([FFMPEG.replace("ffmpeg", "ffprobe"), "-v", "error", "-select_streams", "v:0",
                            "-show_entries", "stream=codec_name,profile,pix_fmt,width,height,r_frame_rate",
                            "-of", "default=nw=1", str(mov)], capture_output=True, text=True)
    return ok, corners, probe.stdout.strip()


# --------------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Render transparent text overlays from overlays.yaml")
    ap.add_argument("targets", nargs="*", help="beat (S19) or overlay id (S10_chapter)")
    ap.add_argument("--all", action="store_true", help="render every overlay")
    ap.add_argument("--list", action="store_true", help="list overlays and durations")
    ap.add_argument("--sheet", action="store_true", help="only rebuild the contact sheet + checks")
    ap.add_argument("--no-preview", action="store_true", help="skip the _preview.mp4 and _black.mp4 files")
    ap.add_argument("--black-mp4", action="store_true",
                    help="only remake <id>_black.mp4 from the existing .mov files (no re-render)")
    ap.add_argument("--alpha-test", metavar="ID", help="check the alpha of a rendered overlay")
    ap.add_argument("--jobs", type=int, default=max(1, min(3, (os.cpu_count() or 2) // 2)))
    ap.add_argument("--spec", default=str(HERE / "overlays.yaml"))
    ap.add_argument("--out", default=None, help="output folder (default: output_dir in overlays.yaml)")
    args = ap.parse_args()

    data, entries = load_spec(Path(args.spec))
    out_dir = Path(args.out or data.get("output_dir", "out"))
    if not out_dir.is_absolute():
        out_dir = HERE / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    bg = hex_rgb(str(data.get("preview_background", "#1E1E20")))

    if args.list:
        for e in entries:
            ov = templates.build(e)
            print(f"{ov.id:28s} {e['template']:13s} {ov.duration / ov.fps:5.1f} s")
        return 0

    if args.alpha_test:
        mov = out_dir / f"{args.alpha_test}.mov"
        if not mov.exists():
            raise SystemExit(f"{mov} not found: render it first")
        e = select(entries, [args.alpha_test])[0]
        ov = templates.build(e)
        png = out_dir / f"alpha_test_{args.alpha_test}.png"
        ok, corners, probe = alpha_test(mov, png, ov.full_on / ov.fps)
        print(probe)
        print("background pixels:", [tuple(int(v) for v in c) for c in corners])
        print("ALPHA OK: background is fully transparent" if ok else "ALPHA PROBLEM: background is not clean")
        print("wrote", png)
        return 0 if ok else 1

    if args.black_mp4:
        todo = entries if args.all else select(entries, args.targets) if args.targets else None
        if not todo:
            raise SystemExit("--black-mp4 needs --all or overlay ids / beats")
        missing = [e["id"] for e in todo if not (out_dir / f"{e['id']}.mov").exists()]
        if missing:
            raise SystemExit(f"render these first, their .mov is missing: {', '.join(missing)}")
        t0 = time.time()
        with ThreadPoolExecutor(max(1, args.jobs * 2)) as pool:
            futs = {pool.submit(black_mp4, out_dir / f"{e['id']}.mov", out_dir / f"{e['id']}_black.mp4",
                                e["fps"]): e["id"] for e in todo}
            for fu in as_completed(futs):
                print(f"  {fu.result().name}")
        print(f"{len(todo)} black MP4(s) in {time.time() - t0:.0f} s")
        return 0

    todo = []
    if not args.sheet:
        if args.all:
            todo = entries
        elif args.targets:
            todo = select(entries, args.targets)
        else:
            ap.print_help()
            return 1

    if todo:
        print(f"rendering {len(todo)} overlay(s) to {out_dir} with {args.jobs} job(s)")
        t0 = time.time()
        if args.jobs > 1 and len(todo) > 1:
            with ProcessPoolExecutor(args.jobs) as pool:
                futs = [pool.submit(render_entry, e, str(out_dir), not args.no_preview, bg) for e in todo]
                for fu in as_completed(futs):
                    oid, secs, took = fu.result()
                    print(f"  {oid:28s} {secs:5.1f} s   ({took:.0f} s to render)")
        else:
            for e in todo:
                oid, secs, took = render_entry(e, str(out_dir), not args.no_preview, bg)
                print(f"  {oid:28s} {secs:5.1f} s   ({took:.0f} s to render)")
        print(f"done in {time.time() - t0:.0f} s")

    report = contact_sheet(entries, out_dir / "contact_sheet.png", bg)
    bad = {k: v for k, v in report.items() if v}
    print(f"contact sheet: {out_dir / 'contact_sheet.png'}")
    if bad:
        print("layout warnings:")
        for k, v in bad.items():
            for p in v:
                print(f"  {k}: {p}")
    else:
        print("layout check: everything inside the title-safe area, no overlaps")
    return 0


if __name__ == "__main__":
    sys.exit(main())
