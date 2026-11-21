#!/usr/bin/env python3
"""Check that every cut lands in a quiet gap (no clipped word, no click).

Example: python silence_cuts.py raw.mp4 cuts.json --floor-db 25 --min-ms 40

cuts.json is a list. Each item is either a time in seconds (a cut point in the
file you pass), or a [start, end] pair meaning a kept piece of that file: then
both its start and its end are checked (0 and the file end are skipped).
Method: 10 ms RMS envelope in dB. Speech level = 95th percentile of the envelope
(override with --speech-db). A cut passes when the window of --min-ms centred on
it is all at least --floor-db below the speech level. FAIL prints the nearest
safe time. Exit code 1 on any FAIL.
"""
import argparse
import json
import sys

import numpy as np

from _common import die, load_audio, need_file

HOP = 0.010  # seconds per envelope frame


def envelope_db(x, sr):
    n = int(sr * HOP)
    m = len(x) // n
    if m == 0:
        die("audio too short")
    fr = x[: m * n].reshape(m, n)
    rms = np.sqrt((fr ** 2).mean(axis=1) + 1e-12)
    return 20 * np.log10(rms)


def cut_points(data, dur):
    pts = []
    for item in data:
        if isinstance(item, (int, float)):
            pts.append(float(item))
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            for v in item:
                v = float(v)
                if 0.005 < v < dur - 0.005:
                    pts.append(v)
        elif isinstance(item, dict) and "time" in item:
            pts.append(float(item["time"]))
        else:
            die(f"unsupported cut entry: {item!r}")
    return pts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("cuts", help="cuts.json")
    ap.add_argument("--floor-db", type=float, default=25, help="dB under speech level that counts as quiet (default 25)")
    ap.add_argument("--min-ms", type=float, default=40, help="quiet must last at least this long around the cut (default 40)")
    ap.add_argument("--speech-db", type=float, default=None, help="speech level in dB (default: measured, 95th percentile)")
    a = ap.parse_args()
    need_file(a.video)
    need_file(a.cuts)
    sr = 16000
    x = load_audio(a.video, sr)
    db = envelope_db(x, sr)
    speech = a.speech_db if a.speech_db is not None else float(np.percentile(db, 95))
    quiet = db <= speech - a.floor_db
    k = max(1, int(round(a.min_ms / 1000 / HOP)))
    # valid[i]: frames i..i+k-1 are all quiet (window start index)
    c = np.convolve(quiet.astype(int), np.ones(k, dtype=int), mode="valid")
    valid = c == k
    dur = len(x) / sr
    with open(a.cuts) as f:
        pts = cut_points(json.load(f), dur)
    print(f"speech level {speech:.1f} dB, quiet threshold {speech - a.floor_db:.1f} dB, window {k * 10} ms")
    starts = np.nonzero(valid)[0]
    bad = 0
    for t in pts:
        i = int(round(t / HOP - k / 2))
        i = min(max(i, 0), len(valid) - 1)
        lvl = db[min(int(t / HOP), len(db) - 1)]
        if valid[i]:
            print(f"PASS {t:8.3f}s  level {lvl - speech:+.1f} dB vs speech")
            continue
        bad += 1
        if len(starts):
            j = starts[np.abs(starts - i).argmin()]
            safe = (j + k / 2) * HOP
            print(f"FAIL {t:8.3f}s  level {lvl - speech:+.1f} dB vs speech  nearest safe {safe:.3f}s (move {safe - t:+.3f}s)")
        else:
            print(f"FAIL {t:8.3f}s  no quiet gap of {k * 10} ms in the whole file")
    print(f"{len(pts) - bad}/{len(pts)} cuts pass")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
