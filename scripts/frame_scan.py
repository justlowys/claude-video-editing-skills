#!/usr/bin/env python3
"""Scan a video for frame-level bugs and print its technical facts.

Example: python frame_scan.py final.mp4 --out report.json

Flags:
  flash   a bright (near-white) burst of at most --flash-max frames whose neighbours are much darker
  blank   black or single-colour frames
  hold    frozen picture: no change for at least --hold-sec seconds
  jump2   two big frame changes in a row (A, B, C where B is a one-frame wrong crop or stray frame)
Also reports codec, pixel format, size, fps, duration. Exit code 1 if anything is flagged.
Frames are compared at low resolution on luma (0-255 mean absolute difference).
"""
import argparse
import json
import sys

from _common import die, need_file, need_tool, probe


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--out", default=None, help="write the report as JSON")
    ap.add_argument("--white", type=float, default=235, help="mean luma at or above this is near-white (default 235)")
    ap.add_argument("--flash-max", type=int, default=3, help="longest white burst, in frames, still called a flash (default 3)")
    ap.add_argument("--black", type=float, default=12, help="mean luma at or below this is blank (default 12)")
    ap.add_argument("--flat-std", type=float, default=4, help="luma std at or below this is blank (default 4)")
    ap.add_argument("--hold-sec", type=float, default=0.5, help="frozen stretch length to flag (default 0.5)")
    ap.add_argument("--hold-eps", type=float, default=0.15, help="mean abs diff under this means unchanged (default 0.15)")
    ap.add_argument("--jump", type=float, default=30, help="mean abs diff over this is a big change (default 30)")
    a = ap.parse_args()
    need_file(a.video)
    try:
        import cv2
        import numpy as np
    except ImportError:
        die("opencv-python and numpy are required. Run: pip install opencv-python numpy")
    need_tool("ffprobe")
    info = probe(a.video)
    vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not vs:
        die("no video stream")
    num, _, den = vs.get("avg_frame_rate", "0/1").partition("/")
    fps = float(num) / float(den or 1) if float(den or 1) else 0.0
    meta = {"codec": vs.get("codec_name"), "pix_fmt": vs.get("pix_fmt"), "width": vs.get("width"),
            "height": vs.get("height"), "fps": round(fps, 3), "duration": float(info["format"].get("duration", 0))}
    print("video: {codec} {pix_fmt} {width}x{height} {fps} fps {duration:.2f}s".format(**meta))
    cap = cv2.VideoCapture(a.video)
    if not cap.isOpened():
        die("OpenCV could not open the video")
    fps = fps or cap.get(cv2.CAP_PROP_FPS) or 30
    mean, std, diff, prev, i = [], [], [], None, 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        g = cv2.cvtColor(cv2.resize(fr, (96, 170), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype("float32")
        mean.append(float(g.mean()))
        std.append(float(g.std()))
        diff.append(0.0 if prev is None else float(np.abs(g - prev).mean()))
        prev = g
        i += 1
    cap.release()
    n = len(mean)
    meta["frames"] = n
    print(f"{n} frames read")
    flags = []

    def runs(mask):
        out, s = [], None
        for k, v in enumerate(mask + [False]):
            if v and s is None:
                s = k
            elif not v and s is not None:
                out.append((s, k - 1))
                s = None
        return out

    t = lambda k: round(k / fps, 3)
    for s, e in runs([m >= a.white for m in mean]):
        before = mean[s - 1] if s > 0 else None
        after = mean[e + 1] if e + 1 < n else None
        neigh = [v for v in (before, after) if v is not None]
        if e - s + 1 <= a.flash_max and neigh and min(neigh) < a.white - 30:
            flags.append({"type": "flash", "start": t(s), "end": t(e + 1), "frames": e - s + 1})
    for s, e in runs([(m <= a.black) or (sd <= a.flat_std and m < a.white) for m, sd in zip(mean, std)]):
        flags.append({"type": "blank", "start": t(s), "end": t(e + 1), "frames": e - s + 1})
    need = max(2, int(round(a.hold_sec * fps)))
    for s, e in runs([d <= a.hold_eps for d in diff]):
        if s == 0:
            s = 1
        if e - s + 1 >= need and not any(f["type"] == "blank" and f["start"] <= t(s) < f["end"] for f in flags):
            flags.append({"type": "hold", "start": t(s - 1), "end": t(e + 1), "frames": e - s + 2})
    for k in range(1, n - 1):
        if diff[k] > a.jump and diff[k + 1] > a.jump:
            # A, B, C: B is frame k; skip when the change is only a flash/blank already flagged
            flags.append({"type": "jump2", "start": t(k), "end": t(k + 1), "frame": k,
                          "diffs": [round(diff[k], 1), round(diff[k + 1], 1)]})
    flags.sort(key=lambda f: f["start"])
    for f in flags:
        rest = {k: v for k, v in f.items() if k not in ("type", "start", "end")}
        print(f"FLAG {f['type']:6s} {f['start']:8.3f}s - {f['end']:8.3f}s  {rest}")
    print(f"{len(flags)} flag(s)")
    if a.out:
        with open(a.out, "w") as f:
            json.dump({"meta": meta, "flags": flags}, f, indent=1)
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
