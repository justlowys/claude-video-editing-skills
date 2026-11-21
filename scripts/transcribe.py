#!/usr/bin/env python3
"""Word-level transcript with timings, local (faster-whisper).

Example: python transcribe.py clip.mp4 -o words.json --model small.en
Output: JSON list of {"word": str, "start": seconds, "end": seconds}.
"""
import argparse
import json
import sys

from _common import get_model, load_audio, need_file, transcribe_audio


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", help="video or audio file")
    ap.add_argument("-o", "--out", default="words.json", help="output JSON (default words.json)")
    ap.add_argument("--model", default="small.en", help="faster-whisper model (default small.en)")
    ap.add_argument("--language", default=None, help="language code; default en for .en models, else auto")
    a = ap.parse_args()
    need_file(a.video)
    words = transcribe_audio(get_model(a.model), load_audio(a.video), a.language, a.model)
    with open(a.out, "w") as f:
        json.dump(words, f, indent=1)
    print(f"{len(words)} words -> {a.out}")
    print(" ".join(w["word"] for w in words))
    return 0


if __name__ == "__main__":
    sys.exit(main())
