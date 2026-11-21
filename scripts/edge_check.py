#!/usr/bin/env python3
"""Hear both sides of every join: transcribe the audio just before and just after.

Example: python edge_check.py final.mp4 joins.json --window 0.5 --script script.txt

joins.json is a list of times in seconds (or objects with a "time" key). For each
join the script cuts [t-window, t] and [t, t+window], transcribes each alone and
prints the words, so you can compare them with the script. A word cut in half
shows up as a wrong or partial word. With --script, any word not found in the
script is flagged and the exit code is 1.
"""
import argparse
import json
import sys

from _common import get_model, load_audio, need_file, norm_words, transcribe_audio

SR = 16000


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("joins", help="joins.json")
    ap.add_argument("--window", type=float, default=0.5, help="seconds each side (default 0.5)")
    ap.add_argument("--script", default=None, help="script text file; flags words not in it")
    ap.add_argument("--model", default="small.en", help="faster-whisper model (default small.en)")
    ap.add_argument("--out", default=None, help="optional JSON report")
    a = ap.parse_args()
    need_file(a.video)
    need_file(a.joins)
    with open(a.joins) as f:
        joins = [float(j["time"]) if isinstance(j, dict) else float(j) for j in json.load(f)]
    allowed = None
    if a.script:
        with open(need_file(a.script)) as f:
            allowed = set(norm_words(f.read()))
    model = get_model(a.model)
    audio = load_audio(a.video, SR)
    n = len(audio)
    report, flagged = [], 0
    for t in joins:
        i0, i1, i2 = (int(max(0, t - a.window) * SR), int(t * SR), min(n, int((t + a.window) * SR)))
        row = {"time": t}
        for side, seg in (("before", audio[i0:i1]), ("after", audio[i1:i2])):
            words = transcribe_audio(model, seg, None, a.model) if len(seg) > SR * 0.1 else []
            text = " ".join(w["word"] for w in words)
            bad = [w["word"] for w in words if allowed is not None and not (set(norm_words(w["word"])) <= allowed)]
            row[side] = text
            row[side + "_flagged"] = bad
            flagged += len(bad)
        report.append(row)
        print(f"{t:8.3f}s  BEFORE: {row['before'] or '(silence)'}  |  AFTER: {row['after'] or '(silence)'}")
        for side in ("before", "after"):
            if row[side + "_flagged"]:
                print(f"           not in script ({side}): {', '.join(row[side + '_flagged'])}")
    if a.out:
        with open(a.out, "w") as f:
            json.dump(report, f, indent=1)
    if allowed is not None:
        print(f"{flagged} word(s) flagged")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
