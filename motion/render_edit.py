#!/usr/bin/env python3
"""Render an edit: the user's clip with HTML scenes on top, wide or tall.

  python render_edit.py work/edit.html --footage source/clip.mp4 --out out/talk-v01.mp4
  python render_edit.py --strip source/walk.mp4 --out work/assets/walk.jpg     (a strip for M.live)

work/edit.html holds only <style>, the scenes and one <script> that uses motion.js. Its first line sets the job:
  <!--{"size": "wide", "seconds": 9.2, "start": 0}-->
  size     "wide" = 1920x1080 for YouTube, "tall" = 1080x1920 for Reels
  seconds  length of this edit. start = where it begins in the clip. Cut the talk first
  look     optional, where the crop sits, "50% 20%" by default. Keep all of the hair in the frame
The clip is in <div class="cam">. Zoom it with M.push('.cam', ...). Scenes sit over it.
Pictures go in an assets/ folder beside edit.html. The voice comes from the clip, or from --audio (a finished mix).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
HF = "hyperframes@0.8.214"
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"


def run(cmd):
    p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if p.returncode:
        sys.exit("failed: %s\n%s" % (" ".join(map(str, cmd[:5])), (p.stdout + p.stderr)[-1500:]))


def gsap():
    f = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "video-editing" / "gsap-3.14.2.min.js"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(GSAP, timeout=60) as r:
            data = r.read()
        f.write_bytes(data)
    return f


def strip(clip, out):
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-vf", "fps=12,scale=420:-2,tile=6x4", "-frames:v", "1", "-q:v", "4", out])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edit", nargs="?")
    ap.add_argument("--footage")
    ap.add_argument("--audio", help="a finished mix. It must start where the edit starts")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--strip", metavar="CLIP", help="make a 24-frame strip of CLIP and stop")
    a = ap.parse_args()
    for t in ("ffmpeg", "npx"):
        if not shutil.which(t):
            sys.exit("%s is missing. Install it first." % t)
    if a.strip:
        return strip(a.strip, a.out)
    if not a.edit or not a.footage:
        ap.error("edit.html and --footage are needed")
    if Path(a.out).exists():
        sys.exit("%s exists. Use the next version number. Old versions are never replaced." % a.out)
    src = Path(a.edit).read_text()
    m = re.match(r"\s*<!--(\{.*?\})-->", src, re.S)
    if not m:
        sys.exit("The first line of edit.html must hold the job, see --help")
    job, body = json.loads(m.group(1)), src[m.end():]
    if "<script>" not in body:
        sys.exit("edit.html has no <script>")
    w, h = (1920, 1080) if job.get("size", "wide") == "wide" else (1080, 1920)
    sec, start = float(job["seconds"]), float(job.get("start", 0))
    proj = Path(a.edit).resolve().parent / ".build"
    shutil.rmtree(proj, ignore_errors=True)
    (proj / "assets").mkdir(parents=True)
    mine = Path(a.edit).resolve().parent / "assets"
    if mine.is_dir():
        shutil.copytree(mine, proj / "assets", dirs_exist_ok=True)
    for f in (KIT / "templates/kit/fonts").glob("*.ttf"):
        shutil.copy(f, proj / "assets" / f.name)
    shutil.copy(gsap(), proj / "assets/gsap.min.js")
    shutil.copy(KIT / "motion/motion.js", proj / "assets/motion.js")
    run(["ffmpeg", "-v", "error", "-y", "-ss", start, "-t", sec, "-i", a.footage, "-an", "-r", a.fps, "-c:v", "libx264",
         "-preset", "fast", "-crf", "16", "-g", a.fps, "-pix_fmt", "yuv420p", proj / "assets/footage.mp4"])
    head, script = body.split("<script>", 1)
    (proj / "index.html").write_text("""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=%d, height=%d">
<script src="assets/gsap.min.js"></script><style>
@font-face{font-family:Inter;src:url(assets/Inter.ttf);font-weight:100 900}
*{box-sizing:border-box;margin:0}body{background:#000;overflow:hidden}
#root{position:relative;width:%dpx;height:%dpx;overflow:hidden;background:#000;font-family:Inter,sans-serif}
.cam,.page,.w{position:absolute;inset:0}.page{overflow:hidden}
.cam video{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:%s}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="%s" data-width="%d" data-height="%d" data-fps="%d">
<div class="cam"><video id="clip" class="clip" data-start="0" data-duration="%s" data-track-index="0" src="assets/footage.mp4" muted playsinline></video></div>
%s<script src="assets/motion.js"></script><script>%s</div></body></html>
""" % (w, h, w, h, job.get("look", "50% 20%"), sec, w, h, a.fps, sec, head, script))
    raw = proj / "raw.mp4"
    run(["npx", "--yes", HF, "render", proj, "-o", raw, "--fps", a.fps, "--quality", "standard", "--quiet"])
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    voice = ["-i", a.audio] if a.audio else ["-ss", start, "-t", sec, "-i", a.footage]
    run(["ffmpeg", "-v", "error", "-y", "-i", raw, *voice, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "slow",
         "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", sec, "-movflags", "+faststart", a.out])
    print("%s  %dx%d  %.2f s" % (a.out, w, h, sec))


if __name__ == "__main__":
    main()
