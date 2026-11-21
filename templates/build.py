#!/usr/bin/env python3
"""Build one scene template into an MP4.

  python build.py T01 --footage clip.mp4 --out out/T01.mp4
  python build.py T03 --footage clip.mp4 --words words.json --fields fields.json --theme light
  python build.py T09                       # no footage: plain theme background
  python build.py --list                    # every template and its text fields

What it does:
  1. reads scenes/<id>.html (the SPEC block holds the default text and timing)
  2. cuts your footage to 1080x1920, 30 fps (centre crop) and takes the voice from it
  3. wraps the scene with kit/ (theme, type, motion) into a HyperFrames project
  4. renders it with HyperFrames (version pinned below)
  5. mixes: your voice only, levelled to -14 LUFS, true peak -1.5 dBTP or lower.
     No sound effects or music are bundled. --pop adds a soft pop of YOUR choice on each scene entrance.
Needs: python 3.9+, ffmpeg and ffprobe on PATH, node with npx (HyperFrames is fetched by npx).
"""
import argparse, json, os, pathlib, re, shutil, subprocess, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
HF = ["npx", "--yes", "hyperframes@0.8.214"]          # pinned: the version these scenes were built and checked on
GSAP_URL = "https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"   # pinned, downloaded once into .cache/
FPS, SR, LEAD = 30, 48000, 2 / 30
DEFAULT_EYE_Y = 710


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def die(msg):
    sys.exit("build.py: " + msg)


# ---------------------------------------------------------------- scene spec
def load_scene(tid):
    path = os.path.join(HERE, "scenes", tid + ".html")
    if not os.path.exists(path):
        die(f"no scene {tid}. Run --list to see the 20 templates.")
    src = open(path, encoding="utf-8").read()
    m = re.search(r"<!--SPEC(.*?)-->", src, re.S)
    if not m:
        die(f"{path} has no SPEC block")
    return json.loads(m.group(1)), src[m.end():]


def list_templates():
    for n in range(1, 21):
        tid = f"T{n:02d}"
        spec, _ = load_scene(tid)
        print(f"{tid}  {spec['title']}  ({spec['duration']} s)")
        for k in spec["spoken"]:
            print(f"      {k}: {spec['fields'].get(k, '')!r}")
        extra = [k for k in spec["fields"] if k not in spec["spoken"]]
        for k in extra:
            print(f"      {k} (not spoken): {spec['fields'][k]!r}")


# ---------------------------------------------------------------- words
def load_words(path, start, limit):
    """Accepts a list or {"words": [...]} or Whisper-style {"segments": [{"words": [...]}]}.
    Each word: text in w/word/text, start in on/start/t, end in end/e. Times are seconds in your footage file."""
    data = json.load(open(path, encoding="utf-8"))
    if isinstance(data, dict):
        if "words" in data:
            data = data["words"]
        elif "segments" in data:
            data = [w for s in data["segments"] for w in s.get("words", [])]
        else:
            die("words.json: expected a list or an object with 'words' or 'segments'")
    out = []
    for x in data:
        w = next((x[k] for k in ("w", "word", "text", "punctuated_word") if k in x), None)
        on = next((x[k] for k in ("on", "start", "t", "begin") if k in x), None)
        en = next((x[k] for k in ("end", "e") if k in x), None)
        if w is None or on is None:
            die("words.json: each word needs text (w/word/text) and a start (on/start/t)")
        w = str(w).strip()
        if not w:
            continue
        t = float(on) - start
        if t < -0.05 or (limit is not None and t > limit):
            continue
        out.append({"w": w, "t": round(max(0.0, t), 3), "e": round((float(en) - start) if en is not None else t + 0.25, 3)})
    out.sort(key=lambda d: d["t"])
    return out


def field_starts(spec, fields, W):
    """Python copy of the timing rule in kit/kit.js (used to place the --pop sounds)."""
    words = lambda s: len(str(s).split())
    off, n = {}, 0
    for k in spec["spoken"]:
        off[k] = n
        n += words(fields.get(k, ""))
    start, prev = {}, 0.25
    for k in spec["spoken"]:
        start[k] = spec.get("timing", {}).get(k, prev)
        prev = start[k] + words(fields.get(k, "")) * 0.18 + 0.04
    return {k: (W[off[k]]["t"] if W and off[k] < len(W) else start[k]) for k in spec["spoken"]}, n


# ---------------------------------------------------------------- media
def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,duration:format=duration",
                          "-of", "json", path], capture_output=True, text=True, check=True).stdout
    j = json.loads(out)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), None)
    return dict(w=v["width"] if v else 0, h=v["height"] if v else 0, dur=float(j["format"].get("duration", 0)), audio=a is not None)


def cut_video(src, start, dur, out, plate):
    W, H = plate
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-i", src, "-t", f"{dur:.3f}", "-an",
         "-vf", f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1",
         "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-g", "15", "-movflags", "+faststart", out])


def cut_voice(src, start, dur, out):
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-i", src, "-t", f"{dur:.3f}", "-vn", "-ac", "2", "-ar", str(SR),
         "-c:a", "pcm_s16le", out])


def loudness(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    P = re.findall(r"Peak:\s+(-?[\d.]+|-?inf) dBFS", err)
    return (float(I[-1]) if I else None), (float(P[-1]) if P and "inf" not in P[-1] else None)


def levels(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    mean = float(re.search(r"mean_volume:\s+(-?[\d.]+)", err).group(1))
    peak = float(re.search(r"max_volume:\s+(-?[\d.]+)", err).group(1))
    return mean, peak


def mix(voice, dur, pops, pop_file, video, out, tmp):
    """voice -> -14 LUFS, optional soft pops 20 dB or more under the voice, limiter, true peak <= -1.5 dBTP."""
    I, _ = loudness(voice)
    if I is None:
        die("could not measure the voice loudness (is the footage silent?)")
    vg = -14.0 - I
    ins, filt, labs, n = ["-i", voice], f"[0:a]volume={vg:.2f}dB[v];", "[v]", 1
    if pop_file and pops:
        vm, vp = levels(voice)
        pm, pp = levels(pop_file)
        gain = min((vm + vg) - 20 - pm, (vp + vg) - 20 - pp)           # mean AND peak stay 20 dB under the voice
        for t in pops:
            ms = max(0, int((t - 1 / FPS) * 1000))
            ins += ["-i", pop_file]
            filt += f"[{n}:a]aresample={SR},volume={gain:.2f}dB,adelay={ms}|{ms}[p{n}];"
            labs += f"[p{n}]"
            n += 1
    filt += f"{labs}amix=inputs={n}:normalize=0:duration=longest,atrim=0:{dur:.3f}[m]"
    raw = os.path.join(tmp, "mix_raw.wav")
    run(["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", filt, "-map", "[m]", "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", raw])
    I2, _ = loudness(raw)
    G = -14.0 - I2 + 0.3
    fin = os.path.join(tmp, "mix.wav")
    for _ in range(6):
        run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
             f"aresample=192000,volume={G:.2f}dB,alimiter=limit=0.84:attack=1:release=60:level=false,aresample={SR}",
             "-c:a", "pcm_s16le", fin])
        I3, P3 = loudness(fin)
        if P3 is not None and P3 > -1.5:
            G -= (P3 + 1.6)                 # too hot: back off
        elif I3 is not None and abs(I3 + 14.0) > 0.15:
            G += (-14.0 - I3)               # off target: correct, then check the peak again
        else:
            break
    run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", fin, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
         "-shortest", "-movflags", "+faststart", out])
    return loudness(out)


# ---------------------------------------------------------------- page
def fetch_gsap():
    cache = os.path.join(HERE, ".cache")
    pathlib.Path(cache).mkdir(parents=True, exist_ok=True)
    p = os.path.join(cache, "gsap-3.14.2.min.js")
    if not os.path.exists(p):
        print("downloading GSAP 3.14.2 from jsDelivr (once)...")
        try:
            urllib.request.urlretrieve(GSAP_URL, p)
        except Exception as e:
            die(f"could not download {GSAP_URL}: {e}")
    return p


def make_page(tid, spec, body, fields, dur, W, theme, has_footage, has_cut, has_broll, eye_y):
    # remove media tags whose file does not exist for this build
    for need, have in (("cutout", has_cut), ("footage", has_footage), ("broll", has_broll)):
        if not have:
            body = re.sub(r'<video[^>]*data-needs="%s"[^>]*></video>' % need, "", body)
    cam_extra = ""
    m = re.search(r"<!--CAM-->(.*?)<!--/CAM-->", body, re.S)
    if m:
        cam_extra = m.group(1)
        body = body[:m.start()] + body[m.end():]
    base = ('<video id="spk" class="clip" data-start="0" data-duration="{D}" data-track-index="0" src="assets/base.mp4" muted playsinline></video>'
            if has_footage else '<div id="plain"></div>')
    head = f"""<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<title>{tid} {spec['title']}</title>
<script src="assets/gsap.min.js"></script>
<link rel="stylesheet" href="assets/theme.css"/><link rel="stylesheet" href="assets/kit.css"/>
<script>
window.F = {json.dumps(fields)};
window.SPOKEN = {json.dumps(spec['spoken'])};
window.TIMING = {json.dumps(spec.get('timing', {}))};
window.W = {json.dumps(W) if W else 'null'};
window.DUR = {dur:.4f};
window.EYE_Y = {eye_y};
</script>
</head><body>
<div id="root" data-theme="{theme}" data-composition-id="main" data-start="0" data-duration="{dur:.4f}" data-width="1080" data-height="1920" data-fps="30" data-motion-blur="on">
  <div id="cam" data-motion-blur="off">
    {base.replace('{D}', f'{dur:.4f}')}
    {cam_extra}
  </div>
"""
    # kit.js loads after the scene's markup (it fills the text fields) and before the scene's own script
    i = body.rindex("<script>")
    body = body[:i] + '<script src="assets/kit.js"></script>\n' + body[i:]
    return head + body.replace("{DUR}", f"{dur:.4f}") + "\n</div></body></html>\n"


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Build one scene template into an MP4.")
    ap.add_argument("template", nargs="?", help="T01 ... T20")
    ap.add_argument("--footage", help="your talking-head clip (any size; centre-cropped to 9:16). Without it the scene sits on a plain theme background.")
    ap.add_argument("--start", type=float, default=0.0, help="second of the footage where the scene starts (default 0)")
    ap.add_argument("--duration", type=float, help="scene length in seconds (default: from the template, or from your words)")
    ap.add_argument("--words", help="word timings JSON for the spoken section (see README)")
    ap.add_argument("--fields", help="JSON file with your own text for the template's fields")
    ap.add_argument("--theme", default="charcoal", help="charcoal (default), light, bold, or your own theme from kit/theme.css")
    ap.add_argument("--out", help="output file (default out/<id>.mp4)")
    ap.add_argument("--no-render", action="store_true", help="write the HyperFrames project and stop")
    ap.add_argument("--pop", help="your own soft pop sound (wav or mp3): placed at -20 dB or more under the voice on each scene entrance")
    ap.add_argument("--broll", help="your B-roll clip (used by T20)")
    ap.add_argument("--eye-y", type=int, default=DEFAULT_EYE_Y, help="height of the speaker's eyes in the 1080x1920 frame (default 710)")
    ap.add_argument("--draft", action="store_true", help="fast low-quality render")
    ap.add_argument("--project", help="where to write the HyperFrames project (default .build/<id>)")
    ap.add_argument("--list", action="store_true", help="list the templates and their fields")
    a = ap.parse_args()
    if a.list:
        return list_templates()
    if not a.template:
        ap.error("give a template id such as T01 (or --list)")
    tid = a.template.upper()
    spec, body = load_scene(tid)
    theme_css = open(os.path.join(HERE, "kit", "theme.css"), encoding="utf-8").read()
    if a.theme != "charcoal" and f'data-theme="{a.theme}"' not in theme_css:
        die(f"theme '{a.theme}' is not in kit/theme.css")

    fields = dict(spec["fields"])
    if a.fields:
        user = json.load(open(a.fields, encoding="utf-8"))
        user = user.get(tid, user) if isinstance(user.get(tid), dict) else user
        bad = [k for k in user if k not in fields]
        if bad:
            die(f"unknown field(s) {bad} for {tid}. Fields: {list(fields)}")
        fields.update({k: str(v) for k, v in user.items()})

    info = probe(a.footage) if a.footage else None
    if info:
        if not info["w"]:
            die("footage has no video stream")
        if a.start >= info["dur"]:
            die("--start is past the end of the footage")

    dur = a.duration or spec["duration"]
    W = None
    if a.words:
        W = load_words(a.words, a.start, None)
        if not W:
            die("no words fall after --start")
        if not a.duration:
            n = sum(len(str(fields[k]).split()) for k in spec["spoken"])
            last = W[min(n, len(W)) - 1]
            dur = max(2.0, last["e"] + 0.6)
    if info:
        avail = info["dur"] - a.start
        if dur > avail:
            print(f"note: footage has only {avail:.2f} s after --start, shortening the scene from {dur:.2f} s")
            dur = avail
    dur = round(dur * FPS) / FPS
    if W:
        W = [w for w in W if w["t"] < dur]

    proj = os.path.abspath(a.project or os.path.join(HERE, ".build", tid))
    if os.path.isdir(proj):
        shutil.rmtree(proj)
    assets = os.path.join(proj, "assets")
    pathlib.Path(assets).mkdir(parents=True)
    for src in ("theme.css", "kit.css", "kit.js"):
        shutil.copy(os.path.join(HERE, "kit", src), assets)
    for f in ("Inter.ttf", "PlayfairDisplay-Italic.ttf"):
        shutil.copy(os.path.join(HERE, "kit", "fonts", f), assets)
    shutil.copy(fetch_gsap(), os.path.join(assets, "gsap.min.js"))

    tmp = os.path.join(proj, "_tmp")
    pathlib.Path(tmp).mkdir(parents=True)
    has_cut = has_broll = False
    if info:
        plate = (1620, 2880) if info["h"] >= 2160 else (1080, 1920)
        cut_video(a.footage, a.start, dur, os.path.join(assets, "base.mp4"), plate)
        if spec.get("cutout"):
            small = os.path.join(tmp, "plate1080.mp4")
            run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(assets, "base.mp4"), "-vf", "scale=1080:1920", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", small])
            try:
                run(HF + ["remove-background", small, "-o", os.path.join(assets, "cut.webm"), "--quality", "best"])
                has_cut = True
            except Exception as e:
                print(f"warning: background removal failed ({e}); {tid} will show without the cut-out")
    if spec.get("broll") and a.broll:
        run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", a.broll, "-an", "-t", f"{dur:.3f}",
             "-vf", f"fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1",
             "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", "-g", "15", os.path.join(assets, "broll.mp4")])
        has_broll = True
    elif spec.get("broll"):
        print("note: no --broll given, T20 shows the plain background in its place")

    open(os.path.join(proj, "index.html"), "w", encoding="utf-8").write(
        make_page(tid, spec, body, fields, dur, W, a.theme, bool(info), has_cut, has_broll, a.eye_y))
    print(f"{tid} {spec['title']}: {dur:.2f} s, theme {a.theme}, {'footage' if info else 'plain background'}, {'your word timings' if W else 'template timing'}")
    print(f"project: {proj}")
    if a.no_render:
        return

    out = os.path.abspath(a.out or os.path.join("out", tid + ".mp4"))
    pathlib.Path(os.path.dirname(out)).mkdir(parents=True, exist_ok=True)
    vid = os.path.join(tmp, "video.mp4")
    run(HF + ["render", proj, "-o", vid, "--quality", "draft" if a.draft else "delivery", "--quiet"])

    if info and info["audio"]:
        voice = os.path.join(tmp, "voice.wav")
        cut_voice(a.footage, a.start, dur, voice)
        pops = []
        if a.pop:
            starts, _ = field_starts(spec, fields, W)
            pops = [starts[k] for k in spec.get("entrances", [])]
        I, P = mix(voice, dur, pops, a.pop, vid, out, tmp)
        print(f"-> {out}\n   {dur:.2f} s, {I} LUFS, true peak {P} dBTP" + (f", {len(pops)} pop(s)" if pops else ""))
    else:
        shutil.copy(vid, out)
        why = "no footage" if not info else "the footage has no audio"
        print(f"-> {out}\n   {dur:.2f} s, no audio track ({why})" + ("; --pop is ignored because there is no voice to sit under" if a.pop else ""))
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
