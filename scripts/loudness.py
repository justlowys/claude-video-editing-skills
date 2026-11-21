#!/usr/bin/env python3
"""Measure integrated loudness (LUFS) and true peak, optionally fix to target.

Example: python loudness.py final.mp4 --target -14 --peak -1.5 --fix final_loud.mp4

Measures with ffmpeg loudnorm (EBU R128). PASS when integrated loudness is within
--tol LU of --target and true peak is at or under --peak. With --fix, runs a two-pass
loudnorm (linear where possible), copies the video stream, writes AAC 256k, then measures
the new file. Exit code 1 if the final file (fixed file with --fix, else the input) fails.
"""
import argparse
import json
import re
import sys

from _common import die, need_file, need_tool, probe, run


def measure(path, target, peak, lra=11):
    af = f"loudnorm=I={target}:TP={peak}:LRA={lra}:print_format=json"
    p = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", af, "-f", "null", "-"])
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p.stderr.decode(errors="replace"), re.S)
    if not m:
        die("could not read loudnorm output (does the file have audio?)")
    d = json.loads(m.group(0))
    out = {}
    for k, v in d.items():
        try:
            out[k] = float(v)
        except ValueError:
            out[k] = v
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--target", type=float, default=-14, help="integrated LUFS target (default -14)")
    ap.add_argument("--peak", type=float, default=-1.5, help="true peak ceiling in dBTP (default -1.5)")
    ap.add_argument("--tol", type=float, default=1.0, help="LUFS tolerance (default 1.0)")
    ap.add_argument("--fix", metavar="OUT", default=None, help="write a corrected copy here")
    a = ap.parse_args()
    need_file(a.video)
    need_tool("ffmpeg")
    if not any(s["codec_type"] == "audio" for s in probe(a.video)["streams"]):
        die("no audio stream")

    def report(label, m):
        ok = abs(m["input_i"] - a.target) <= a.tol and m["input_tp"] <= a.peak
        print(f"{label}: {m['input_i']:.1f} LUFS, true peak {m['input_tp']:.1f} dBTP, LRA {m['input_lra']:.1f} "
              f"(target {a.target} +/-{a.tol}, peak <= {a.peak})  {'PASS' if ok else 'FAIL'}")
        return ok

    m = measure(a.video, a.target, a.peak)
    ok = report("input", m)
    if not a.fix:
        return 0 if ok else 1
    # Linear gain cannot reach the target without passing the peak ceiling: let loudnorm limit dynamically.
    linear = m["input_tp"] + (a.target - m["input_i"]) <= a.peak
    if not linear:
        print("note: linear gain would pass the peak ceiling; using dynamic loudnorm (limiter)")
    af = (f"loudnorm=I={a.target}:TP={a.peak}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
          f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"
          f":linear={str(linear).lower()}:print_format=summary")
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", a.video, "-map", "0:v?", "-map", "0:a:0",
         "-c:v", "copy", "-af", af, "-ar", "48000", "-c:a", "aac", "-b:a", "256k", a.fix])
    print(f"wrote {a.fix}")
    return 0 if report("output", measure(a.fix, a.target, a.peak)) else 1


if __name__ == "__main__":
    sys.exit(main())
