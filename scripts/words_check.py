#!/usr/bin/env python3
"""Re-transcribe a finished video and diff it against the script, word for word.

Example: python words_check.py final.mp4 script.txt

Both sides are normalised (lowercase, no punctuation or apostrophes) before the diff.
Prints MISSING (in the script, not heard), EXTRA (heard, not in the script) and
SWAPPED (one word replaced by another), each with the video time. Exit code 1 on any difference.
"""
import argparse
import difflib
import sys

from _common import get_model, load_audio, need_file, norm_words, transcribe_audio


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("script", help="script text file")
    ap.add_argument("--model", default="small.en", help="faster-whisper model (default small.en)")
    a = ap.parse_args()
    need_file(a.video)
    with open(need_file(a.script)) as f:
        want = norm_words(f.read())
    heard_raw = transcribe_audio(get_model(a.model), load_audio(a.video), None, a.model)
    heard, times = [], []
    for w in heard_raw:
        for tok in norm_words(w["word"]):
            heard.append(tok)
            times.append(w["start"])
    sm = difflib.SequenceMatcher(None, want, heard, autojunk=False)
    diffs = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        diffs += 1
        at = f"{times[j1]:.2f}s" if j1 < len(times) else "end"
        if op == "delete":
            print(f"MISSING near {at}: {' '.join(want[i1:i2])}")
        elif op == "insert":
            print(f"EXTRA   at {at}: {' '.join(heard[j1:j2])}")
        else:
            print(f"SWAPPED at {at}: script '{' '.join(want[i1:i2])}' -> heard '{' '.join(heard[j1:j2])}'")
    print(f"script {len(want)} words, heard {len(heard)} words, {diffs} difference(s), match {sm.ratio():.1%}")
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
