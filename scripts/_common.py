"""Shared helpers for the video scripts. Not a command; imported by the others."""
import json
import re
import shutil
import subprocess
import sys


def die(msg, code=2):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def need_tool(name):
    path = shutil.which(name)
    if not path:
        die(f"'{name}' not found on PATH. Install ffmpeg (it ships ffprobe): "
            "macOS `brew install ffmpeg`, Debian/Ubuntu `sudo apt install ffmpeg`.")
    return path


def need_file(path):
    import os
    if not os.path.isfile(path):
        die(f"file not found: {path}")
    return path


def run(cmd, check=True):
    p = subprocess.run(cmd, capture_output=True)
    if check and p.returncode != 0:
        die(f"command failed: {' '.join(map(str, cmd[:6]))} ...\n{p.stderr.decode(errors='replace')[-800:]}")
    return p


def probe(video):
    need_tool("ffprobe")
    p = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", video])
    return json.loads(p.stdout)


def load_audio(video, sr=16000, start=None, dur=None):
    """Return mono float32 numpy array at sr Hz (optionally a window)."""
    import numpy as np
    need_tool("ffmpeg")
    cmd = ["ffmpeg", "-v", "error"]
    if start is not None:
        cmd += ["-ss", f"{max(start, 0):.3f}"]
    if dur is not None:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-i", video, "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]
    look = run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", video])
    if not look.stdout.strip():
        die("this file has no sound: %s. Ask for a copy with sound, or work from the pictures only." % video)
    p = run(cmd)
    return np.frombuffer(p.stdout, dtype="float32")


def get_model(name):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        die("faster-whisper is not installed. Run: pip install faster-whisper")
    return WhisperModel(name, device="cpu", compute_type="int8")


def transcribe_audio(model, audio, language=None, name="small.en"):
    """audio: float32 array at 16 kHz. Returns [{word,start,end}]."""
    if language is None and name.endswith(".en"):
        language = "en"
    segs, _ = model.transcribe(audio, word_timestamps=True, language=language,
                               vad_filter=False, condition_on_previous_text=False)
    out = []
    for s in segs:
        for w in s.words or []:
            out.append({"word": w.word.strip(), "start": round(float(w.start), 3),
                        "end": round(float(w.end), 3)})
    return out


def norm_words(text):
    """Lowercase, drop punctuation and apostrophes, split on whitespace/hyphens."""
    text = text.lower().replace("’", "'").replace("‘", "'")
    text = text.replace("'", "")
    text = re.sub(r"[^a-z0-9%$\s]", " ", text)
    return text.split()
