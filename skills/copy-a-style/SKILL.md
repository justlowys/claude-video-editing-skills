---
name: copy-a-style
description: Copy the editing style of any video, YouTube (wide, long) or Reel, TikTok and Short (tall), onto the user's own footage. Measures the pace, the moves and the sound of the model, writes them as a style, builds a 10-second test, and compares the two by numbers. Use for "copy this editing style", "edit mine like this video", "make my YouTube look like this", "I love this edit", or a video file or link with the user's own clip.
---

# Copy a style

The goal: the user's own video, edited the way the model is edited.
The test: hide the colours and fonts. A viewer who knows the model still says "that is the same editor".

A style is the EDITING: the pace, what each line turns into, how things enter and leave, what moves on which word, how shots connect, and the sound on each move. Colours and fonts are a skin. Use the user's own.

For a frame-exact copy of one short Reel, use `copy-a-reel`. For the cut, caption and sound rules, read `video-edit-rules`.

`KIT` below means the folder of this plugin: `${CLAUDE_PLUGIN_ROOT}`.

In every command here, `python` means `~/video-styles/.venv/bin/python` when that file exists (on Windows `~/video-styles/.venv/Scripts/python.exe` in Git Bash, `%USERPROFILE%\video-styles\.venv\Scripts\python.exe` in the Command Prompt). The kit's packages are installed there. Without it, use `python3` (a Mac has no `python`).

## 1. Get two files

- **The model:** a video file. For a long video, take the part the user loves, 30 to 120 seconds. Include the opening.
- **The footage:** the user's own clip with clean voice. Look at one frame first. Run `python "$KIT/scripts/framing_check.py" source/clip.mp4 --find`. If the hair already touches the top edge, no edit can bring it back: say so, and ask for another take or a wider original.

If the user gives only a link, ask for the file, or a screen recording of that part with sound. Do not work around a site's download or robot check.
Study the model only to learn the method. Never put its footage, voice, music, logo or words in the user's video.

Make a folder for the edit: `source/`, `work/`, `out/`, and `VERSIONS.md`.

## 2. Measure the editing

```
python "$KIT/scripts/style_scan.py" source/model.mp4 --out work/model
```

It finds each shot and each move, and makes picture sheets. Open all of them:

- `opening.jpg` shows the first 10 seconds, four frames a second. Start here.
- `shots.jpg` shows what is on screen, shot by shot.
- `move-NN.jpg` shows frames 0.125 seconds apart. This is where the editing is. Frames one second apart show only the look.

The tool can miss a cut between two pages of the same colour, and count a flash as a cut. Check its shot list against `shots.jpg` and correct it.

A speaker who waves a hand counts as a move too. Those sheets are not editing: skip them. If a move you care about has no sheet, run it again on that part with `--start`, `--length` and `--gap 0.1`.

Get the words: `python "$KIT/scripts/transcribe.py" source/model.mp4 -o work/model-words.json`.
No sound in the model? Tell the user. Ask for a copy with sound, because the words set off the moves. Without it, copy the pace and the pictures, and say that the trigger words are a guess.

## 3. Write down the moves

Make a table in `work/moves.md`. One row for each move. Fill every column from the sheets and the words, not from memory.

| Column | Example |
|---|---|
| The line | "Everyone does it backwards" |
| Trigger word | "backwards", at 3.10 s |
| What the line turns into | The week flips round |
| Start state, end state | Upright at full size, then mirrored |
| Seconds and easing | 0.45 s, fast then slow |
| Gap between items | 0.15 s |
| What the camera does | Pulls back from 130% to 100% |
| Sound | Soft whoosh, starts 2 frames early |

Then answer these in one line each:

1. What does this editor do with a line that nobody else does? This is the signature. Without it, you copied nothing.
2. How long can the screen stay still?
3. How does it go from the speaker to a graphic and back?
4. How do the first 30 seconds differ from the rest?
5. What does this editor never do?

You cannot hear. Measure the level of the sound at each move, and ask the user what the sound is like: a whoosh, a click, a low hit, music or nothing. Mark it "from the user".

Show the user the table and the five answers in plain words. Keep going unless they object.

## 4. Turn it into their video

1. Cut the talk first. Take out false starts and long pauses. Follow `video-edit-rules`.
2. Take the first 10 seconds. For each line, ask: "What would this look like if it happened on screen?" Use the model's moves on the user's own words. Do not copy the model's pictures.
3. Set the frame: 1920x1080 for YouTube, 1080x1920 for Reels. On tall video, keep text out of the top 14% and the bottom 20%.
4. Keep the user's fonts and colours. With none, pick one clean font and one strong colour.
5. Build the graphics in one `work/edit.html` and render it over the clip:
   `python "$KIT/motion/render_edit.py" work/edit.html --footage source/cut.mp4 --out out/test-v01.mp4`
   The moves are ready in `$KIT/motion/motion.js`. `$KIT/styles/show-every-line/example.html` is a whole working edit. Start from a folder in `$KIT/styles/` when one is close. Every sample except `show-every-line` has `"look": "none"` in its first line and places the head itself. Keep that line: without it the picture is cropped twice and the face is stretched. Do not crop the clip. Tell the sample where your speaker is, in the settings at the top of its script. Run `python "$KIT/scripts/framing_check.py" source/clip.mp4 --find` and use its two numbers:
   - `CW` = 720 x the clip's width / its height (1280 for 16:9, 405 for 9:16). `ROOM` = 0. The 140 in the sample is for our own clip and stretches yours.
   - `HEAD` = `[middle of the face % x CW / 100, height of the middle of the face]`, and `HAIR` = MINUS (highest hair % x 7.2), for a clip scaled to 720 high. Hair at 19.2% is `-138`. Without the minus a black band shows above the speaker. Read the height of the face from one frame. One entry for each sentence.
   Sound: write `work/sounds.json` as `[["click", 1.74, 0.5], ...]`, one entry for each move, then
   `python "$KIT/sounds/mix.py" source/cut.mp4 work/sounds.json out/mix-v01.wav` and add `--audio out/mix-v01.wav` to the render. The names are the `.wav` files in `$KIT/sounds/`.
6. Match the colour and light of all clips first (exposure, then white balance, then contrast), so cutaways look like one video.
7. Put each word on screen as it is said. Keep text off the face.
8. The speaker sits in the middle, with all of the hair and clear space above it. The renderer does this by itself. In a side panel or a circle, the head sits in the middle of that panel. Beside a graphic, it keeps one place: never jump sideways between cuts.
9. Smooth: leave `--fps` out. The renderer uses twice the rate of the clip (24 gives 48, 30 gives 60). Never put a 24 clip in a 30 video. Clips inside frames are real video (`data-video`), never a row of stills.

Then check it, before anyone sees it:
`python "$KIT/scripts/framing_check.py" out/test-v01.mp4` (add `--side` when the speaker sits beside a graphic).
It measures stutter, space above the hair, and the middle. Fix every FAIL and render again. Never show a clip that fails. Then open frames from each shot and look: the tool only sees faces that look at the camera.

Use only real numbers, names and screenshots. If the line needs proof the user did not give, ask for it.

## 5. Compare by numbers

```
python "$KIT/scripts/style_scan.py" out/test-v01.mp4 --out work/v01 --against work/model/scan.json
```

Compare like with like: scan the same length from the same part of the model (`--start`, `--length`). An opening is faster than the middle.
It marks each measure "ok" or "OFF". Fix every OFF, or say why it is right for this footage.

Numbers are not enough. Put one move sheet of the model beside one of yours and check:

- Does the signature show in the first 10 seconds?
- Does each graphic DO what the line says, or only repeat the words?
- Does anything sit dead for longer than the model allows?

If a graphic only repeats the words, cut it or rebuild it.

## 6. Show 10 seconds, then do the rest

Show the test and say: the file, the score, and what is still different. Wait for a yes before you edit the whole video. A wrong style costs 10 seconds here, not 10 minutes.

Write each version and each note in `VERSIONS.md` (see `style-library`). Never overwrite an old version.

After the yes, offer to save the style with `style-library`, so the next video starts from it.
