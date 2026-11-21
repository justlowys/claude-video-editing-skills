#!/usr/bin/env python3
"""One still frame per template (previews/Txx.png, 540x960) and a 5x4 grid (overview.png).
Uses `hyperframes snapshot` (no Playwright needed) and ffmpeg.
Usage: python make_previews.py [T01 T02 ...] [--theme light]"""
import argparse, glob, json, os, pathlib, re, shutil, subprocess, tempfile
from _common import HERE, build_project

HF = ["npx", "--yes", "hyperframes@0.8.214"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--theme", default="charcoal")
    ap.add_argument("--at", type=float, help="second to capture (default: 0.45 s before the end)")
    a = ap.parse_args()
    ids = [i.upper() for i in a.ids] or [f"T{n:02d}" for n in range(1, 21)]
    outdir = os.path.join(HERE, "previews")
    pathlib.Path(outdir).mkdir(parents=True, exist_ok=True)
    tmp = tempfile.mkdtemp()
    for tid in ids:
        index = build_project(tid, a.theme)
        dur = float(re.search(r"window\.DUR = ([\d.]+)", open(index).read()).group(1))
        spec = json.loads(re.search(r"<!--SPEC(.*?)-->", open(os.path.join(HERE, "scenes", tid + ".html")).read(), re.S).group(1))
        at = a.at if a.at is not None else spec.get("still", max(0.0, dur - 0.45))
        shot = os.path.join(tmp, tid)
        subprocess.run(HF + ["snapshot", os.path.dirname(index), "--at", f"{at:.2f}", "--no-end", "--keep", "-o", shot],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        png = glob.glob(os.path.join(shot, "at-*.png"))[0]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", png, "-vf", "scale=540:960:flags=lanczos", os.path.join(outdir, tid + ".png")], check=True)
        print("still", tid, f"at {at:.2f} s")
    # grid, 5 columns x 4 rows, in template order (T01 top left, T05 top right, T20 bottom right)
    thumbs = os.path.join(tmp, "thumbs")
    pathlib.Path(thumbs).mkdir(parents=True)
    for f in sorted(glob.glob(os.path.join(outdir, "T??.png"))):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", "scale=270:480:flags=lanczos", os.path.join(thumbs, os.path.basename(f))], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-pattern_type", "glob", "-i", os.path.join(thumbs, "T??.png"),
                    "-vf", "tile=5x4:padding=8:color=0x101010", "-frames:v", "1", os.path.join(HERE, "overview.png")], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print("overview.png written")


if __name__ == "__main__":
    main()
