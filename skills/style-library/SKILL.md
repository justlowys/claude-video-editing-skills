---
name: style-library
description: The user's own folder of editing styles. Save a copied or approved edit as a style with its moves and its working code, list the styles, pick one for a new video by name, and keep the version history of each edit. Use for "save this style", "add this video to my templates", "what styles do I have", "edit this in the <name> style", "go back to version 3", "try other music".
---

# Style library

The goal: the user likes an edit once, and can have it again on any video by saying its name.

`KIT` below means the folder of this plugin: `${CLAUDE_PLUGIN_ROOT}`.

## Where styles live

- **Ready-made styles:** `$KIT/styles/<name>/`. Read only. An update replaces them.
- **Short recipes for all ready-made styles:** `$KIT/styles/RECIPES.md`. Use it to choose. Then open the style folder for `STYLE.md` and the working `example.html`.
- **Sounds:** `$KIT/sounds/`. The style's `sounds.json` lists what plays and when. `mix.py` lays them under the voice.
- **The user's own styles:** `~/video-styles/<name>/`. Make the folder on first use. These survive updates.

Both use the same files:

| File | What it holds |
|---|---|
| `STYLE.md` | The moves, in the format below |
| `example.html` | One scene that works, with the motion code |
| `example.mp4` | 10 seconds that show it. The user's own footage only |
| `scan.json` | The numbers from `style_scan.py`, so later edits can be compared |
| `stack.md` | What built it: tools, commands, fonts and their licences |

## STYLE.md

Name the style after what the editing does ("Show Every Line"), never after a colour or a person.

1. **The signature:** one sentence.
2. **Footage and fits:** talking head, podcast or interview, screen demo, daily life or no face. Then which topics, and YouTube or Reels.
3. **The moves, in order:** the trigger word, the start and end state, the seconds, the easing, the gap, the sound.
4. **One worked line:** a spoken line and exactly what happens on screen.
5. **Pace:** shot length in the first 30 seconds and after. The longest time the screen may stay still.
6. **Between shots:** how it goes from the speaker to a graphic and back.
7. **Never:** what breaks the style.
8. **The skin:** which colours and fonts to swap for the user's own.

Test it before you call it saved: use ONLY this folder to build 5 seconds on a new line. If you must guess, a detail is missing. Add it.

## Save a style

- **From an edit the user approved:** copy its moves, its code and its scan.
- **From a video they like:** run `copy-a-style` first. Save only after the user says yes to the 10-second test.
- Ask what they like about it, in one line, and write their words at the top.

## Use a style

1. Look at the footage first. Take a few frames and decide what it is: talking head (one person talks to the camera), podcast or interview (two people talk), screen demo, daily life clips, or no face.
   Then list only the styles whose "Footage" line matches, best match first, with one line each: name, signature, fits. If the user is not sure, pick the one that fits the video and say why.
   If they ask for a style made for other footage, say so in one sentence and offer the nearest one that matches. Build theirs if they still want it.
2. Read its whole folder. Start from `example.html`. Do not write the motion again from a description.
3. Plan one visual for each line, then make a 10-second test.
4. Compare with the saved `scan.json`:
   `python "$KIT/scripts/style_scan.py" out/<file>.mp4 --out work/check --against <style>/scan.json`

## Versions

Each edit has a `VERSIONS.md`. Add a row for each render. Never overwrite a file.

| Version | File | What changed | What the user said | State |
|---|---|---|---|---|
| v02 | `out/talk-v02.mp4` | Robot shot holds 1 s longer | "0:07 cuts away too quickly" | fixed |

- Write the user's note in their own words, with its time in the video.
- "Go back to version 3" means: copy version 3 to a new number and work from that.
- When the user gives the same note on two videos, it is taste. Add it to the style's "Never" or "Moves".

## Music and borrowed clips

- For the music, cut the same 20 seconds with 2 or 3 tracks, and let the user pick by ear. Change only the music between them.
- Keep the voice clear. Music drops when the person speaks.
- List every clip, picture, sound and track that is not the user's in `SOURCES.md`: what it is, where it came from, its licence, and the time it appears. No licence known means it does not go in the final video.
