---
name: reel-editor
description: The plain workhorse for short-form video - cut and caption a talking-head clip into a clean reel, or do a hook recut that moves the strongest line to the front. Use for "edit this reel", "just cut and caption it", "tighten this video", "give me hook options for this clip", "recut this so it opens stronger".
---

# Reel editor

Read `video-edit-rules` first. Its rules apply to every step here.

Two jobs. Pick from the request.

| The user wants | Job |
|---|---|
| A clean edited reel from a raw clip | Cut and caption |
| The same clip, but opening on a stronger line | Hook recut |

For a styled reel with scenes, use `talking-head-reel`. For ads, use `ad-video-editor`.
For a reel edited like a video the user loves, use `copy-a-style`. For a style they saved or a ready-made one ("edit this in Show Every Line"), use `style-library`.

**Copy the editing, not the colours.** When the user shows a reference, look at its moves 0.125 seconds apart before you choose a font.

## Cut and caption

The goal: a tight, clean reel with every word captioned.
The test: no dead air, no clipped word, every caption on screen and on its sound.

1. **Transcribe.** `python $KIT/scripts/transcribe.py source/clip.mp4 -o work/words.json`.
2. **Script.** Write the kept lines with timestamps in `work/script.md`. Mark the takes to drop: false starts, repeats, "um", "let me say that again".
3. **Plan the cuts.** Inside a thought, cut pauses longer than 0.15 s down to about 0.08 s. Between thoughts, keep 0.25 to 0.4 s.
4. **Check the cuts.** `python $KIT/scripts/silence_cuts.py source/clip.mp4 work/cuts.json`. Move flagged cuts to the safe point.
5. **Cut.** Join the pieces with ffmpeg, re-encoding so cuts are frame-exact. Add a 10 ms audio fade at each join to stop clicks.
6. **Check the joins.** `python $KIT/scripts/edge_check.py work/cut.mp4 work/joins.json`.
7. **Frame.** Crop to 1080x1920 around the smoothed face track. Change framing at each cut (1.0x, 1.15x, 1.32x) so joins do not jump.
8. **Captions.** 2 to 5 words per group, bold sans, white, under the chin, Title Case (or the brand's case). Build them as one HTML layer from `$KIT/templates/` and render with HyperFrames.
9. **Sound.** Voice at -14 LUFS. No effects unless the brand file asks. A bed only if the user wants one, 20 LU under.
10. **Measure the edit.** `python $KIT/scripts/style_scan.py out/<file>.mp4 --out work/scan`. Open `shots.jpg` and the move sheets. If the picture sits still for more than 2 s, give that line a push-in, a cut or a graphic that does what it says. With a reference, add `--against <its scan.json>`.
11. **Gate.** Run the quality gate in `video-edit-rules`, section 13.

Defaults when there is no brand file:

| Setting | Value |
|---|---|
| Caption font | Inter 800 (free) |
| Caption size | 78 px, line height 1.0 |
| Caption colour | white, shadow 0 2px 10px rgba(0,0,0,.5) |
| Caption top | 60 px below the chin, never above y 1000 |
| Hero word | none, unless the user asks |
| Output | 1080x1920, source frame rate, H.264 yuv420p, AAC 192k |

## Hook recut

The goal: the same clip, opening on the line most likely to stop a scroll.
The test: the new opening makes sense alone, and the rest still flows.

1. **Transcribe and read** the whole clip.
2. **Find hook candidates.** Look for lines that work alone: a bold claim, a surprising number, a clear contrast, a sharp question with an answer later in the clip, the end of a story told first.
3. **Pick 3.** For each, write the new order in `work/hooks.md`:

```
Hook A (cold open from 0:21.4): "I stopped posting every day and my reach doubled."
Then: 0:00.0 - 0:21.3, 0:24.9 - end.
Line removed from its old place: yes, so it does not play twice.
```

4. **Check the flow.** Read each new order aloud from the transcript. The line after the hook must follow it. If it does not, add the shortest bridge line the speaker actually says, or pick another hook.
5. **Keep the payoff.** If the hook was the payoff, the clip now needs another ending. Find the next complete line that closes the point. Leave 0.4 to 0.8 s of air.
6. **Show the 3 options** as text with times. Wait for the user's pick, or build all 3 if asked.
7. **Cut and caption** each chosen order with the steps above.
8. **Name** each file by its hook: `out/<slug>-hookA-v01.mp4`.

Never change the words. Only the order changes. A recut is a test beside the original, not a replacement for an approved cut.

## Fix notes

When the user sends notes on a version:

1. Number them in `work/notes-vNN.md`, in their words.
2. Fix only those notes.
3. Render the next version.
4. Reply with each note number and what changed.
5. Add each general note as a rule in the brand file (see `brand-kit`).

## Report

- File, length, first line.
- Lines removed, with reason.
- Hook options and which was built.
- Sound list, if any.
- The quality gate result, and anything not checked.
