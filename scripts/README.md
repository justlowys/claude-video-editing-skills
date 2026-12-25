# Scripts

Small command-line checks for short-form video edits. Python 3.10+. Every script has `--help`, takes no keys, and exits 1 when a check fails.

## Install

```
pip install faster-whisper "opencv-python<5" numpy pillow playwright && playwright install chromium
```

Also install ffmpeg (includes ffprobe): `brew install ffmpeg` on macOS, `sudo apt install ffmpeg` on Debian or Ubuntu. Whisper models download on first use (default `small.en`, about 250 MB).

## Scripts

- `transcribe.py` word-level timings, local: `python scripts/transcribe.py clip.mp4 -o words.json --model small.en`
- `silence_cuts.py` checks each cut sits in a quiet gap, prints the nearest safe time: `python scripts/silence_cuts.py raw.mp4 cuts.json --floor-db 25 --min-ms 40`
- `edge_check.py` transcribes the audio just before and after each join: `python scripts/edge_check.py final.mp4 joins.json --window 0.5 --script script.txt`
- `frame_scan.py` flags flash, blank, frozen and double-jump frames, and prints codec, size, fps: `python scripts/frame_scan.py final.mp4 --out report.json`
- `layout_check.py` steps an HTML page timeline and checks text position, Title Case and overflow: `python scripts/layout_check.py index.html --duration 12 --step 0.1 --face-box 375,480,330,475`
- `loudness.py` measures LUFS and true peak, optionally fixes: `python scripts/loudness.py final.mp4 --target -14 --peak -1.5 --fix final_loud.mp4`
- `words_check.py` re-transcribes the finished video and diffs it with the script: `python scripts/words_check.py final.mp4 script.txt`

`_common.py` holds shared helpers; keep it next to the scripts.

## File formats

- `cuts.json`: `[1.52, 4.1, [6.0, 9.3]]`. A number is a cut time. A `[start, end]` pair is a kept piece; both ends are checked.
- `joins.json`: `[3.2, 7.85]`, times in seconds in the finished video.
- `words.json`: `[{"word": "Hello", "start": 0.12, "end": 0.48}]`.
- `layout_check.py` needs a page that exposes a GSAP timeline as `window.__timelines.main` (HyperFrames), `window.__timeline`, or plain `gsap.globalTimeline`. It seeks with `totalTime(t, false)`.
