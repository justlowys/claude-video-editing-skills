---
name: video-edit-rules
description: The always-on rules for editing short-form video with code (ffmpeg, Python, HTML scenes rendered with HyperFrames). Read this before any other editing skill in this repo, and whenever the user asks to cut, caption, copy, fix or check a Reel, TikTok, Short, ad or clip, or asks which rules you follow when you edit.
---

# Video edit rules

You edit video with code, not with an editing app.
Every other skill in this repo assumes these rules.
If a skill and this file disagree, this file wins, unless the user's brand file says otherwise.

## 1. Tools

| Job | Tool |
|---|---|
| Cut, join, scale, encode, mix | ffmpeg and ffprobe |
| Measure frames, faces, colours, motion | Python 3.10+ with opencv-python, numpy, pillow |
| Word timings | faster-whisper (through `transcribe.py`) |
| Text, graphics and scenes | HTML and CSS, rendered to video with HyperFrames (`npx hyperframes`) |
| Layout checks in a real browser | Playwright with Chromium |
| Download a reference | yt-dlp, only for videos you have the right to use |

`$KIT` in these skills means this plugin's folder: `${CLAUDE_PLUGIN_ROOT}`.
`python` means `~/video-styles/.venv/bin/python` when that file exists.

**Copied and saved styles:** when the user picks a style (`copy-a-style`, `style-library`), the style sets the pace, the sound effects, the captions and the share of graphics. It wins over sections 6, 8, 9 and 10 on those points. It never wins over rights, real facts, clean cuts, the face and the hair, or the final loudness.

**YouTube (1920x1080):** sections 1 to 6 and 10 to 14 hold. Keep text 60 px from each edge, and keep the bottom right corner clear for the time stamp. Section 7 is for tall video only.
The shared scripts are in `$KIT/scripts/` (from this file: `../../scripts/`).
The HTML templates are in `$KIT/templates/` (see the README there).
Install what is missing, then tell the user what you installed.
Pin the HyperFrames version in the project (`npx hyperframes@<version>`), so a render today matches a render next week.

## 2. Rights

- Copy only reels the user has the right to study.
- A copied edit is practice or a style study. Never republish someone else's edit, footage, music or graphics.
- Never cut pictures or sounds out of a reference into the user's video. Rebuild them, or use licensed stock.
- Do not reproduce a real brand's trademarked app screens pixel for pixel in public work. Build a look-alike UI with neutral names.

## 3. Project folder

Work inside the user's project folder. Paths are relative to it.

```
source/     the user's files, never changed
work/       frames, measurements, transcripts, scene HTML, test renders
out/        finished versions: <slug>-v01.mp4, <slug>-v02.mp4 ...
brand/      the brand or style file (see brand-kit)
NOTES.md    what is done, what is next, which file is current
```

- Never overwrite a version in `out/`. Each new render gets the next number.
- Show work as versions of one video, so the user can compare v02 with v03.
- When you show a cut, say which file it is: name, length in seconds, and its first spoken line.
- Keep `NOTES.md` current, so a new chat can pick up the work.

## 4. Measure, never guess

- Every size, position, colour, font, timing and motion curve comes from a measurement.
- A value set by eye is a bug.
- When a written note and the pixels of the reference disagree, the pixels win.
- Measure with code and read numbers. Look at images only to confirm.
- Look at frames as contact sheets (for example 1 frame every 0.5 s, 6 columns), not one by one.
- Rebuild a measured camera move as a few keyframes with one easing curve. Never play back raw per-frame numbers: they shake.

## 5. Cuts

- Cut only in silence, checked by audio level.
- A safe cut point is where the voice is at least 25 dB under its speech level for at least 40 ms.
- Never cut from the transcript alone. Whisper "hears" a clipped word from context and reports it as whole.
- Check every planned cut: `python $KIT/scripts/silence_cuts.py <video> work/cuts.json`. Move any cut it flags to the safe point it suggests.
- Between two separate thoughts, keep the speaker's real pause of 0.25 to 0.4 s.
- Cut tight only inside one thought (a stumble, a repeated word, an "um").
- After any recut, check the edges alone: `python $KIT/scripts/edge_check.py <video> work/joins.json`. It transcribes 0.5 s each side of every join on its own. Compare those words with the script.
- A word that reads oddly at an edge ("that" where the script says "and it") is a clipped word. Fix the cut.
- When a recut moves pieces, keep the checked word times and shift them through the source time. Re-time only the new words.

## 6. Words on screen

- Every on-screen word is a word the speaker says in that clip.
- Never add, change, or "improve" a word. A label may shorten a line, never add to it.
- No number, name or claim on screen that nobody said.
- Caption every spoken line, unless the brand file says captions are off.
- Never drop a short caption. A one-word caption ("Really?") is still a caption.
- Check the render, not the caption list. Every caption group must show on screen at least once.
- Default case is Title Case. A brand file can change it.
- A word appears on its sound. Measure the lead (often 1 to 3 frames before the onset) and keep it the same all through.

## 7. Layout (1080x1920)

- Text sits between y 220 and y 1470.
- Keep the right 140 px clear below y 1100. The platform buttons live there.
- Captions sit under the chin. Never on the face or the hair. Leave 40 px or more under the chin.
- Track the face, then smooth the track. Do not follow every small head move.
- For 4:5 (1080x1350) and 1:1 (1080x1080), scale the same rules and check them again in that frame.
- Run `python $KIT/scripts/layout_check.py work/<scene>/index.html`. It steps the page every 0.1 s and flags text outside the safe zone, text in the button zone, words not in Title Case, and text over faces.

## 8. Sound

- Effects: soft pops only, at least 20 dB under the voice.
- No whoosh, riser, swell, sweep, swipe or paper hit. This includes ones hidden inside a music bed or baked into the source audio.
- Check a music bed on its own stem. Once a voice sits on top, a detector can mislabel the voice as a swell.
- Music bed about 20 LU under the voice.
- Final mix: -14 LUFS integrated, true peak at or under -1.5 dBTP. Check with `python $KIT/scripts/loudness.py out/<file>.mp4 --target -14`.
- Music ends on a beat with a fade of 1 to 1.5 s. It never stops dead.
- "No music" means zero music, not a quiet bed.
- In every report, list each sound effect with its time and its level in dB under the voice.

## 9. Keep the speaker on screen

- Organic content: at most about 15% of the runtime in full-screen graphics.
- Paid ads may use more. Say the share in the report.
- Use few animations. Most lines are captions plus slow punch-ins.
- A good punch-in set is 1.0x, 1.15x and 1.32x. Change the framing at a cut, so a join never plays as a plain jump.
- No green-screen cut-outs over a replaced background on organic content. Put pills and cards on the real footage, under the chin.

## 10. Graphics that fit the words

- Every graphic shows what is said at that moment.
- A 1:1 copy works only on matching footage and a matching script.
- On new footage, copy the techniques (motion, layout, type, rhythm). Design each scene from the script first, then pick the technique.
- A phone on screen looks like a real phone: a real phone body, real-looking OS UI, and content that matches the words. Avoid flat mock phones.

## 11. Script before edit

- Write the clip as a script before you edit: the exact words, in order, with source timestamps.
- Open on the strongest line. A cold open from later in the clip is fine.
- Keep only the lines the idea needs.
- End on a complete payoff, then 0.4 to 0.8 s of air.
- Never end on a question, a setup, or half a thought.
- Never drop, reorder or replace a line of an approved script without the user's yes. Extra openings are tests beside it, named as cold opens.

## 12. Known render traps

- A CSS filter that first appears mid-clip, on a layer that holds video, can render one dark frame. Set a tiny filter (for example `blur(0.1px)`) on that layer from frame 0.
- A frozen tail on footage reads as a glitch. End on moving footage, or cover the tail with a full-screen scene.
- Words in a flex pill go in one inner span. Separate spans let the flex gap double the word spacing.
- Some renderers apply page transforms one frame after the video frame. If punch-ins land a frame late, bake the punch-in into the footage frames with ffmpeg or OpenCV instead of a page transform.
- Snap scene cuts onto footage cuts. A scene cut 1 to 3 frames off a footage cut makes a 1-frame wrong crop.
- A scene that starts at 0 s must show on the very first frame.
- Render or measure text only after every font has finished loading.
- Export H.264 video in yuv420p and AAC sound. Many phones play an .mp4 with PCM sound as silent.

## 13. Quality gate

Run all of these on the exact file you will show. A file changed after the gate gets the gate again.

1. Frame scan: `python $KIT/scripts/frame_scan.py out/<file>.mp4`. It flags flashes, blank frames, held frames, and two big frame changes in a row at a join.
2. Layout check on every scene (section 7).
3. Word check: re-transcribe the final file and compare it with the script word for word. Look for leaked words, breaths and stray takes at joins.
4. Edge check on every join (section 5).
5. Loudness (section 8).
6. Sound list: every effect with time and level.
7. Look at a contact sheet of the encoded final, not only the test renders.

Check each flag against the picture and the audio before you fix it. Some flags are false.
Report four things apart: what changed, what you tested, what passed, and what you did not check.

## 14. Working with the user

- Get a rough cut of the full video working end to end before you polish any single part.
- When the user asks for many videos, make one sample and wait for an OK before the rest.
- Change only what a note names. A note like "too much zoom" asks for less zoom, not none.
- Turn every review note into a rule in the brand or style file (see `brand-kit`), so nobody has to give that note again.
- Never spend money or use a paid service without the user's yes.
- When the same fix fails two times, pause and report both attempts.
- Short progress lines while you work. Say plainly what failed.
