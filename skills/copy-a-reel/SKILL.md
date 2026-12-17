---
name: copy-a-reel
description: Recreate a short-form edit (Reel, TikTok, Short) exactly on new footage: measure the model frame by frame, rebuild it, then compare side by side and close every gap. Use when the user shares a reel link or file and wants the same edit, asks to find or cut the a-roll an edit was made from, wants a copy checked against the original, or sends numbered notes on a copy.
---

# Copy a reel

Read `video-edit-rules` first. Its rules apply to every step here.

The goal: a video that cuts, moves, looks and sounds like the model edit, frame for frame.
To use an editing style on new words, or to copy a YouTube video, use `copy-a-style` instead.
The test: a side-by-side and a per-frame difference score show no gap the user can see.

Only copy reels the user has the right to study. A copy is for practice or for building a style. Never post it as your own.

## Words used here

- **Model edit**: the finished reel you copy. Saved as `source/model.mp4`.
- **Footage**: the raw camera file you cut from. Saved as `source/footage.mp4`.
- **Shot**: the span between two picture cuts in the model edit.
- **Gap list**: the numbered list of every difference between the model and your build.

## Step 1. Get the model edit

1. If the user gives a file, copy it to `source/model.mp4`.
2. If the user gives a link, confirm they have the right to use it, then download the best quality: `yt-dlp -f "bv*+ba/b" -o source/model.mp4 <url>`.
3. Probe it: `ffprobe -v error -show_streams -of json source/model.mp4`. Write the size, frame rate, length and audio rate in `NOTES.md`.
4. Find the real frame rate. Hash each frame and count runs of identical frames. A 30 fps file where every second frame repeats is a 15 fps edit.
5. Trim anything that is not the edit: intro cards, end screens, split-screen panels, platform overlays. Write the trim in `NOTES.md`.

## Step 2. Find and cut the matching footage

Skip this step when the user hands you footage that is already cut to match.

1. Transcribe both: `python $KIT/scripts/transcribe.py source/model.mp4 -o work/model-words.json` and the same for the footage.
2. Match each spoken line of the model to the footage by its words.
3. Line each piece up to the frame by cross-correlating the two audio tracks (mono, 16 kHz, a 2 s window around the line). Keep the offset with the highest peak.
4. Check three lines by eye. Mouth shapes must match on the same frame.
5. Write `work/pieces.json`: for each piece, the footage in and out time and the model in time.
6. Check each cut point by level: `python $KIT/scripts/silence_cuts.py source/footage.mp4 work/pieces.json`. A model cut can sit inside a word. Copy it as it is, but note it.

If no footage matches, say so. Offer the `style-templates` route instead: copy the techniques onto the user's own footage.

## Step 3. Map the shots

Start with `python $KIT/scripts/style_scan.py source/model.mp4 --out work/model`. It lists the shots and moves, and makes sheets with frames 0.125 s apart. Check its cuts by eye, then do the steps below.

1. Find every picture cut in the model: a jump in frame difference above about 3x the median of its neighbours.
2. Write `work/shots.json`. One entry per shot: start frame, end frame, what is on screen (footage, scene, b-roll), and the words spoken.
3. Make one contact sheet per shot (every 3rd frame) in `work/sheets/`.
4. Show the user the shot list as a short table. Keep going unless they object.

## Step 4. Measure each shot

For each shot, write `work/measure/shot-NN.json`. Measure, do not describe.

| What | How to measure it |
|---|---|
| Camera (crop or zoom) | Match model frames to footage frames by scale and offset (ORB features or template match). Record scale, x, y per frame. Fit 2 to 4 keyframes and an easing curve. |
| Text box | Threshold the text colour. Take the bounding box, the cap height, the line gap, the letter spacing. |
| Font | Render free candidates over a sharp frame. Match x-height first, then the shapes of a, g, R and the digits. Pick the closest free font at the same ink width. |
| Colour | Sample 5x5 px patches from flat areas on 3 frames. Take the median. Write the hex. |
| Motion | Track the element's box frame by frame. Record start, end, overshoot, and the frame it settles. |
| Word timing | Frames between the word's sound onset and its first visible pixel. |
| Sound | Mark each effect: time, length, level in dB under the voice. The rules in `video-edit-rules` still limit what you may use. |

The model is often soft from compression. Measure positions on the sharpest frame of each shot.

## Step 5. Build shot by shot

1. Set the output to the model's size and real frame rate.
2. Map footage frames evenly. Never skip or double a source frame at random.
3. Build the camera from the fitted keyframes. Bake punch-ins into the footage frames when the renderer applies page transforms late.
4. Build text and graphics as HTML scenes in `work/scenes/shot-NN/index.html`. Use the measured values only.
5. Source missing pictures from licensed stock or rebuild them in HTML. Never crop them out of the model.
6. Render each shot alone at low quality first: `npx hyperframes render work/scenes/shot-NN`.
7. Build only the opening 2 seconds first. Put them beside the model, get a yes, and only then build the rest.

## Step 6. Compare

1. Stack the model and your build side by side, same frames: `ffmpeg -i source/model.mp4 -i out/<slug>-vNN.mp4 -filter_complex hstack work/compare/side-by-side.mp4`.
2. Score each frame. Compute SSIM per frame on a grey 540-wide copy of both. Plot it. Every dip under the shot's median marks a gap.
3. For each dip, make a 3-frame strip: model, yours, and the absolute difference.
4. Write the gap list in `work/gaps.md`. One line per gap: the time, the property that is off (when, where, how big, typeface, colour, movement or audio), and the measured numbers on both sides.

## Step 7. Fix loop

1. Fix every gap on the list in one round.
2. Render the next version. Never overwrite the last one.
3. Compare again. Add new gaps. Strike fixed ones.
4. Stop when the list is empty, or when the remaining gaps come from the source (softness, compression).
5. If one gap survives two rounds, stop and tell the user what you tried.

When the user sends their own numbered fixes, treat their list as the gap list. Fix those items only.

## Before you show it

- Run the quality gate in `video-edit-rules`, section 13.
- Check that nothing jitters: the camera curve is smooth on every frame.
- Check that every word lands on its sound with the same lead as the model.
- Say which file you show: name, length, first spoken line.
- Report which fonts you picked and why, and which colours you sampled.

## After a good copy

A matched copy is a measured style. Hand it to `style-templates` to make more scenes in the same style on new words. Hand it to `brand-kit` to save the numbers as a style file.
