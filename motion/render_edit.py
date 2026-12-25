#!/usr/bin/env python3
"""Render an edit: the user's clip with HTML scenes on top, wide or tall.

  python render_edit.py work/edit.html --footage source/clip.mp4 --out out/talk-v01.mp4

work/edit.html holds only <style>, the scenes and one <script> that uses motion.js. Its first line sets the job:
  <!--{"size": "wide", "seconds": 9.2, "start": 0}-->
  size     "wide" = 1920x1080 for YouTube, "tall" = 1080x1920 for Reels
  seconds  length of this edit. start = where it begins in the clip. Cut the talk first
  look     leave it out: the kit finds the head, puts it in the middle and keeps clear space above the hair.
           "50% 20%" sets the crop by hand. "none" uses the clip as it is
  hold     true = the edit runs on after the clip on purpose, and a full page (an end card) covers the frozen picture
The clip is in <div class="cam">. Zoom it with M.push('.cam', ...). Scenes sit over it.
Pictures and other clips go in an assets/ folder beside edit.html. A clip that plays inside a frame:
  <div class="ph" data-video="walk.mp4" data-on="4.75" data-for="2.17" data-from="0.3"></div>
  (on screen at second 4.75, for 2.17 seconds, starting 0.3 seconds into the clip) The voice comes from the clip, or from --audio (a finished mix).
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
    cmd = [shutil.which(cmd[0]) or cmd[0], *cmd[1:]]   # on Windows npx is npx.cmd, which is only found by its full path
    p = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8", errors="replace")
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


def clips(html):
    """data-video="..." becomes a real clip in the frame. It plays at its own full rate."""
    n = [0]

    def one(m):
        n[0] += 1
        g = dict(re.findall(r'data-(video|on|for|from)="([^"]*)"', m.group(0)))
        if not all(k in g for k in ("on", "for")):
            sys.exit('data-video="%s" also needs data-on and data-for' % g["video"])
        return '%s<video id="in%d" class="clip in" data-start="%s" data-duration="%s" data-media-start="%s" data-track-index="%d" src="assets/%s" muted playsinline></video>' % (
            m.group(0), n[0], g["on"], g["for"], g.get("from", "0"), 40 + n[0], g["video"])
    return re.sub(r'<[a-z]+\b[^>]*\bdata-video="[^"]*"[^>]*>', one, html)


def smooth_rate(clip):
    """24 gives 48, 25 gives 50, 30 gives 60. Any other mix repeats frames unevenly, and the eye sees a stutter."""
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(clip)], capture_output=True, text=True)
    a, _, b = p.stdout.strip().strip(",").partition("/")
    rate = round(float(a) / float(b or 1)) if a and float(a) else 30
    return rate * 2 if rate <= 30 else min(rate, 60)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edit", nargs="?")
    ap.add_argument("--footage")
    ap.add_argument("--audio", help="a finished mix. It must start where the edit starts")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=int, default=0, help="default: twice the rate of the clip, so the footage repeats evenly and the graphics move smoothly")
    a = ap.parse_args()
    for t in ("ffmpeg", "npx"):
        if not shutil.which(t):
            sys.exit("%s is missing. Install it first." % t)
    if not a.edit or not a.footage:
        ap.error("edit.html and --footage are needed")
    if Path(a.out).exists():
        sys.exit("%s exists. Use the next version number. Old versions are never replaced." % a.out)
    src = Path(a.edit).read_text(encoding="utf-8")
    m = re.match(r"\s*<!--(\{.*?\})-->", src, re.S)
    if not m:
        sys.exit("The first line of edit.html must hold the job, see --help")
    job, body = json.loads(m.group(1)), src[m.end():]
    if "<script>" not in body:
        sys.exit("edit.html has no <script>")
    w, h = (1920, 1080) if job.get("size", "wide") == "wide" else (1080, 1920)
    if not a.fps:
        a.fps = smooth_rate(a.footage)
    sec, start = float(job["seconds"]), float(job.get("start", 0))
    # the picture's own length: the sound can run on after it. Some files (webm, mkv) only give the length of the whole file
    have = ""
    for part in (["-select_streams", "v:0", "-show_entries", "stream=duration"], ["-show_entries", "format=duration"]):
        have = subprocess.run(["ffprobe", "-v", "error", *part, "-of", "csv=p=0", a.footage], capture_output=True, text=True).stdout.strip().split("\n")[0].strip(" ,\r")
        if have and have != "N/A":
            break
    if have and have != "N/A" and not job.get("hold") and start + sec > float(have) + 0.25:
        sys.exit("The picture in the clip is %.2f s long, and this edit asks for %.2f s from second %.2f. Lower \"seconds\" or \"start\" in the first line, or the end freezes. If an end card covers that part, add \"hold\": true." % (float(have), sec, start))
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
    crop = []
    if "look" not in job:
        sys.path.insert(0, str(KIT / "scripts"))
        from framing_check import crop_for
        box, note = crop_for(a.footage, w, h, start, sec)
        if box:
            crop = ["-vf", box]
        elif note.startswith("HAIR"):
            sys.exit(note)
        if note:
            print("note: " + note)
    run(["ffmpeg", "-v", "error", "-y", "-ss", start, "-t", sec, "-i", a.footage, "-an", *crop, "-r", a.fps, "-c:v", "libx264",
         "-preset", "fast", "-crf", "16", "-g", a.fps, "-pix_fmt", "yuv420p", proj / "assets/footage.mp4"])
    head, script = body.split("<script>", 1)
    (proj / "index.html").write_text("""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=%d, height=%d">
<script src="assets/gsap.min.js"></script><style>
@font-face{font-family:Inter;src:url(assets/Inter.ttf);font-weight:100 900}
*{box-sizing:border-box;margin:0}body{background:#000;overflow:hidden}
#root{position:relative;width:%dpx;height:%dpx;overflow:hidden;background:#000;font-family:Inter,sans-serif}
.cam,.page,.w{position:absolute;inset:0}.page{overflow:hidden}
.cam video{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:%s}
video.in{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="%s" data-width="%d" data-height="%d" data-fps="%d">
<div class="cam"><video id="clip" class="clip" data-start="0" data-duration="%s" data-track-index="0" src="assets/footage.mp4" muted playsinline></video></div>
%s<script src="assets/motion.js"></script><script>%s</div></body></html>
""" % (w, h, w, h, ("50% 50%" if job.get("look", "none") == "none" else job["look"]), sec, w, h, a.fps, sec, clips(head), script), encoding="utf-8")
    raw = proj / "raw.mp4"
    run(["npx", "--yes", HF, "render", proj, "-o", raw, "--fps", a.fps, "--quality", "standard", "--quiet"])
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    voice = ["-i", a.audio] if a.audio else ["-ss", start, "-t", sec, "-i", a.footage]
    run(["ffmpeg", "-v", "error", "-y", "-i", raw, *voice, "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "slow",
         "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", sec, "-movflags", "+faststart", a.out])
    print("%s  %dx%d  %.2f s  %d frames a second" % (a.out, w, h, sec, a.fps))
    print('now check it: python "%s" "%s"' % (KIT / "scripts/framing_check.py", a.out))


if __name__ == "__main__":
    main()
