#!/usr/bin/env python3
"""Put short sounds under a voice, each on its word.

  python mix.py clip.mp4 sounds.json out.wav [--bed music.mp3] [--bed-level 0.08]

sounds.json is a list of [name, second, volume], for example [["click", 1.74, 0.5]].
Names are the .wav files in this folder, or a path to your own file. All sounds here are made by code and free to use.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("voice")
ap.add_argument("sounds")
ap.add_argument("out")
ap.add_argument("--bed")
ap.add_argument("--bed-level", type=float, default=0.08)
a = ap.parse_args()
if Path(a.out).exists():
    sys.exit("%s exists. Use a new name." % a.out)
inputs, parts, names = ["-i", a.voice], [], ["[0:a]"]
if a.bed:
    inputs += ["-stream_loop", "-1", "-i", a.bed]
    parts.append("[1:a]volume=%s[bed]" % a.bed_level)
    names.append("[bed]")
first = 2 if a.bed else 1
for n, (name, t, vol) in enumerate(json.loads(Path(a.sounds).read_text(encoding="utf-8"))):
    f = HERE / (name + ".wav")
    f = f if f.exists() else Path(name)
    if not f.exists():
        sys.exit("No sound called %s. The kit has: %s" % (name, ", ".join(sorted(w.stem for w in HERE.glob("*.wav")))))
    inputs += ["-i", str(f)]
    parts.append("[%d:a]volume=%s,adelay=%d:all=1[s%d]" % (n + first, vol, round(t * 1000), n))
    names.append("[s%d]" % n)
parts.append("%samix=%d:normalize=0:duration=first,alimiter=limit=0.89:level=0[a]" % ("".join(names), len(names)))
r = subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(parts), "-map", "[a]", "-ar", "48000", "-ac", "2", a.out])
sys.exit(r.returncode)
