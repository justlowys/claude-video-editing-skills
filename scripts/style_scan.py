#!/usr/bin/env python3
"""Measure how a video is EDITED: shots, stillness and moves. Colours and fonts are not measured here.

Examples:
  python style_scan.py model.mp4 --out work/model
  python style_scan.py mine.mp4 --out work/mine --against work/model/scan.json

Writes into --out:
  scan.json      every shot and move with its time, and the totals
  opening.jpg    the first 10 seconds, four frames a second. Read this first: it shows the editing in order
  shots.jpg      one frame from each shot, with its time. A shot over 4 seconds gets one every 3 seconds
  move-NN.jpg    frames --gap seconds apart around big moves, taken from shots that look different
A person who waves a hand also counts as a move. Skip those sheets, and use --start for the part you want.
Frames one second apart show the look. Frames 0.125 seconds apart show the editing.
"""
import argparse
import json
import os
import sys

from _common import die, need_file

SW, SH = 160, 90


def scan(cv2, np, path, start, length):
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        die("OpenCV could not open the video")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    if start:
        cap.set(cv2.CAP_PROP_POS_MSEC, start * 1000)
    w, h = int(cap.get(3)), int(cap.get(4))
    size = (SW, SH) if w >= h else (SH, SW)
    prev, ph, diff, hist, looks = None, None, [0.0], [0.0], []
    while not length or len(diff) / fps < length:
        ok, fr = cap.read()
        if not ok:
            break
        small = cv2.resize(fr, size, interpolation=cv2.INTER_AREA)
        g = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY).astype("float32")
        hh = cv2.calcHist([small], [0, 1, 2], None, [8, 8, 8], [0, 256] * 3)
        hh = cv2.normalize(hh, None, norm_type=cv2.NORM_L1).flatten()
        if prev is not None:
            diff.append(float(np.abs(g - prev).mean()))
            hist.append(float(np.abs(hh - ph).sum() / 2))
        prev, ph = g, hh
        looks.append(hh.astype("float16"))
    cap.release()
    return fps, w, h, np.array(diff), np.array(hist), looks


def find_cuts(np, diff, hist, fps):
    """A cut is one frame that differs far more than the frames near it, in both position and colour."""
    cuts, r = [], max(3, int(fps * 0.2))
    for i in range(1, len(diff)):
        near = np.concatenate([diff[max(1, i - r):i], diff[i + 1:i + 1 + r]])
        base = float(np.median(near)) if len(near) else 0.0
        if diff[i] > 12 and diff[i] > 3.5 * base + 4 and hist[i] > 0.18:
            if not cuts or i - cuts[-1] > fps * 0.12:
                cuts.append(i)
    return cuts


def runs(mask):
    out, s = [], None
    for i, m in enumerate(list(mask) + [False]):
        if m and s is None:
            s = i
        elif not m and s is not None:
            out.append((s, i))
            s = None
    return out


def totals(np, a, b, diff, cuts, fps, still):
    d = diff[a:b]
    c = [x for x in cuts if a < x < b]
    edges = [a] + c + [b]
    lens = [(y - x) / fps for x, y in zip(edges, edges[1:])]
    quiet = runs(d < still)
    return {"seconds": round((b - a) / fps, 2), "shots": len(lens),
            "typical_shot": round(float(np.median(lens)), 2), "longest_shot": round(max(lens), 2),
            "still_share": round(float((d < still).mean()), 2),
            "longest_still": round(max([(y - x) / fps for x, y in quiet] or [0]), 2)}


def find_moves(np, diff, cuts, fps, still):
    """A move is a burst inside a shot: something enters, grows, slides or the camera jumps."""
    d = diff.copy()
    for c in cuts:
        d[max(0, c - 1):c + 2] = 0
    k = max(1, int(fps * 0.1))
    sm = np.convolve(d, np.ones(k) / k, "same")
    level = max(1.4, float(np.median(sm)) * 2.0)
    out = []
    for a, b in runs(sm > level):
        if (b - a) / fps >= 0.08:
            out.append({"start": round(a / fps, 2), "seconds": round((b - a) / fps, 2), "size": round(float(sm[a:b].max()), 1)})
    return out


def pick(np, moves, looks, cuts, fps, offset, want):
    """The biggest move from each kind of shot first, then from each shot. Without this, a speaker's hands fill every sheet."""
    used, kinds, shots, rest = [], [], {}, []
    for m in sorted(moves, key=lambda m: -m["size"]):
        i = min(len(looks) - 1, max(0, int((m["start"] - offset) * fps)))
        j = min(len(looks) - 1, i + int(m["seconds"] * fps))
        pair = [looks[i].astype("float32"), looks[j].astype("float32")]
        near = [k for k, u in enumerate(used) if all(np.abs(x - y).sum() / 2 < 0.55 for x, y in zip(pair, u))]
        shot = (near[0] if near else len(used), sum(c <= i for c in cuts))
        if not near:
            kinds.append(m)
            used.append(pair)
        elif shot not in shots:
            shots[shot] = m
        else:
            rest.append(m)
        shots.setdefault(shot, m)
    # kinds seen least come first, so a talking shot that repeats all through the video waits its turn
    count = [sum(k[0] == n for k in shots) for n in range(len(used))]
    second = [m for k, m in sorted(shots.items(), key=lambda kv: (count[kv[0][0]], -kv[1]["size"])) if m not in kinds]
    return sorted((kinds + second + rest)[:want], key=lambda m: m["start"])


def label(cv2, im, text):
    cv2.rectangle(im, (0, 0), (14 + 11 * len(text), 24), (0, 0, 0), -1)
    cv2.putText(im, text, (6, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)


def sheet(cv2, np, path, times, out, cols, scale=1.0):
    cap, ims = cv2.VideoCapture(path), []
    for t in times:
        cap.set(cv2.CAP_PROP_POS_MSEC, max(0, t) * 1000)
        ok, fr = cap.read()
        if not ok:
            continue
        w = int((420 if fr.shape[1] >= fr.shape[0] else 240) * scale)
        fr = cv2.resize(fr, (w, int(fr.shape[0] * w / fr.shape[1])), interpolation=cv2.INTER_AREA)
        label(cv2, fr, "%.2f" % t)
        ims.append(fr)
    cap.release()
    if not ims:
        return
    while len(ims) % cols:
        ims.append(np.zeros_like(ims[0]))
    rows = [np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]
    cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 84])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--out", required=True, help="folder for the results")
    ap.add_argument("--start", type=float, default=0, help="begin here, in seconds")
    ap.add_argument("--length", type=float, default=0, help="seconds to read (default: all)")
    ap.add_argument("--gap", type=float, default=0.125, help="seconds between frames in a move sheet (default 0.125)")
    ap.add_argument("--moves", type=int, default=8, help="how many of the biggest moves to show (default 8)")
    ap.add_argument("--still", type=float, default=0.8, help="a frame that changes less than this is still; slow drift counts as still (default 0.8)")
    ap.add_argument("--against", default=None, help="scan.json of the model, to compare with")
    a = ap.parse_args()
    need_file(a.video)
    try:
        import cv2
        import numpy as np
    except ImportError:
        die("opencv-python and numpy are required. Run: pip install opencv-python numpy")
    os.makedirs(a.out, exist_ok=True)
    fps, w, h, diff, hist, looks = scan(cv2, np, a.video, a.start, a.length)
    n = len(diff)
    if n < fps:
        die("less than one second of video was read")
    cuts = find_cuts(np, diff, hist, fps)
    moves = find_moves(np, diff, cuts, fps, a.still)
    edges = [0] + cuts + [n]
    rep = {"video": os.path.basename(a.video), "size": [w, h], "fps": round(fps, 3), "from": a.start,
           "all": totals(np, 0, n, diff, cuts, fps, a.still)}
    rep["all"]["moves_per_10s"] = round(len(moves) / (n / fps) * 10, 1)
    if n / fps > 45:
        rep["first_30s"] = totals(np, 0, int(30 * fps), diff, cuts, fps, a.still)
        rep["after_30s"] = totals(np, int(30 * fps), n, diff, cuts, fps, a.still)
    rep["shots"] = [{"start": round(a.start + x / fps, 2), "seconds": round((y - x) / fps, 2)} for x, y in zip(edges, edges[1:])]
    for m in moves:
        m["start"] = round(m["start"] + a.start, 2)
    rep["moves"] = moves
    json.dump(rep, open(os.path.join(a.out, "scan.json"), "w"), indent=1)

    mids, cols = [], 4 if w >= h else 6
    for x in rep["shots"]:
        k = 1 if x["seconds"] <= 4 else int(x["seconds"] // 3) + 1
        mids += [x["start"] + x["seconds"] * (q + 0.5) / k for q in range(k)]
    mids = mids[:80]
    sheet(cv2, np, a.video, [a.start + q * 0.25 for q in range(int(min(10, n / fps) * 4))], os.path.join(a.out, "opening.jpg"), 8, 0.5)
    sheet(cv2, np, a.video, mids, os.path.join(a.out, "shots.jpg"), cols)
    big = pick(np, moves, looks, cuts, fps, a.start, a.moves)
    for i, m in enumerate(big, 1):
        ts = [m["start"] - a.gap + k * a.gap for k in range(cols * 2)]
        sheet(cv2, np, a.video, ts, os.path.join(a.out, "move-%02d.jpg" % i), cols)

    names = [("typical_shot", "Typical shot, s"), ("longest_shot", "Longest shot, s"), ("still_share", "Share of still frames"),
             ("longest_still", "Longest still stretch, s"), ("moves_per_10s", "Moves in each 10 s")]
    model = None
    if a.against:
        need_file(a.against)
        model = json.load(open(a.against))["all"]
    print("%s  %dx%d  %.2f fps  %.1f s  %d shots" % (rep["video"], w, h, fps, n / fps, len(rep["shots"])))
    off = []
    for k, t in names:
        v = rep["all"][k]
        if model is None:
            print("  %-26s %s" % (t, v))
            continue
        m = model[k]
        room = {"typical_shot": max(0.4, m * 0.25), "longest_shot": max(1.0, m * 0.35), "still_share": 0.12,
                "longest_still": 0.4, "moves_per_10s": max(1.5, m * 0.3)}[k]
        ok = abs(v - m) <= room
        off += [] if ok else [t]
        print("  %-26s model %-7s yours %-7s %s" % (t, m, v, "ok" if ok else "OFF"))
    if model is not None:
        print("Match: %d of %d" % (len(names) - len(off), len(names)))
        sys.exit(1 if off else 0)


if __name__ == "__main__":
    main()
