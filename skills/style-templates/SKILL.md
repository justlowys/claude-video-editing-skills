---
name: style-templates
description: Turn one copied or measured edit into a full editing style - a set of reusable HTML scene templates in the same look, filled with the user's own words. Use to make N new templates in a style, delete or keep some, make more like the ones kept, edit a whole video with the kept set (no template used twice), or make colour themes of a style.
---

# Style templates

Read `video-edit-rules` first. Its rules apply to every step here.

The goal: a library of scenes that all look like one editor made them, ready to drop on new lines.
The test: a stranger watching three templates in a row says "same style", and every word on them is a word the speaker says.

One copied edit gives you a few scenes. A real video needs more. This skill grows the few into a set.

## What you need

- A measured style. Best: a 1:1 copy made with `copy-a-reel` and its `work/measure/` files. Next best: a brand style file from `brand-kit`.
- The user's footage or transcript, for the words.
- The generic templates in `$KIT/templates/` (read its README). Start from them. Do not write scenes from a blank page.

If there is no measured style yet, stop. Run `copy-a-style`, `copy-a-reel` or `brand-kit` first.
Each template needs its own move that acts out its line. Use `$KIT/motion/motion.js`. Save the finished set with `style-library`, so it has a name.

## Step 1. Write the style card

Pull every number from the measurements into `style/style.md`. One file, one source of truth.

| Section | Holds |
|---|---|
| Frame | size, frame rate, safe zone |
| Type | typeface and weight, pixel size, tracking, leading and capitalisation for each text style |
| Colour | each colour as a named token with its hex and its job (base, text, accent, warning) |
| Pieces | caption, pill, card, phone, chart, label: size, radius, shadow, padding |
| Motion | each move: duration in seconds, easing, distance, overshoot |
| Rhythm | words per caption, hold time after a graphic lands, share of runtime in scenes |
| Sound | allowed effects and their level under the voice |

Write the colour tokens as CSS variables in `style/theme.css`. Every template reads colours only from there. This makes colour themes a one-file swap.

## Step 2. Make a batch

The user asks for N templates (default 12).

1. Transcribe the user's footage: `python $KIT/scripts/transcribe.py source/<clip>.mp4 -o work/words.json`.
2. Pick N short lines, 2 to 4 s each. Each line must suit a scene: a list, a number, a before and after, a question, a single strong word.
3. Spread the batch over the scene kinds in the style. No more than 3 of one kind.
4. Build each as its own folder: `style/library/t01/index.html`, `t02/`, and so on.
5. Each template uses only tokens and moves from the style card. If you need a value that is not on the card, measure it or ask.
6. Run `python $KIT/scripts/layout_check.py style/library/tNN/index.html` on each.
7. Render each one: `npx hyperframes render style/library/tNN`.
8. Make two review files:
   - `style/review/all.mp4`: every template in a row, with its number burned in the top left for its first 0.5 s.
   - `style/review/grid.png`: one frame from each template, labelled with its number.
9. Stop. Ask the user which numbers to delete and which to keep.

## Step 3. Delete and keep

- Move deleted templates to `style/library/_removed/`. Do not erase them.
- Keep the numbers of the kept ones. Never renumber.
- Ask in one line what the user disliked about the deleted ones. Write the answer as a rule in `style/style.md` under "Do not".

## Step 4. Make more like the kept ones

The user says "make 6 more like 4 and 9".

1. Read the named templates. Write down what they share: scene kind, layout, the move, the density of text.
2. Make the new ones with new lines from the footage. Change the words and the layout detail, keep the shared traits.
3. Number them after the highest number so far (t13, t14 ...).
4. Render, review, stop and ask again, as in step 2.

## Step 5. Edit a full video with the kept set

1. Write the script first (rules section 11). Mark which lines get a scene.
2. Hold to the scene share in the rules: about 15% of runtime on organic content.
3. Match each marked line to the template whose scene kind fits the words. A list goes on a list scene. A number goes on a number scene.
4. Use each template at most once in one video. Track it in `work/template-use.json`. If you run out, make a new template in the style first.
5. Fill each template with the speaker's exact words from that line.
6. Snap each scene's in and out to a cut in the footage.
7. Everything else is captions and punch-ins on the footage, from the style card.
8. Render to `out/<slug>-v01.mp4`. Run the quality gate.

When the user names the result a keeper ("save it as the final"), copy it to `out/<slug>-final.mp4`. Keep every version.

## Step 6. Colour themes

1. Each theme is one file: `style/themes/<name>.css`, with the same token names as `theme.css`.
2. Make a theme from a brand colour: the accent is the brand hex. Build a light and a dark shade from it in OKLCH (lightness plus or minus 0.15, same hue).
3. Check text contrast: 4.5:1 or more for small text, 3:1 or more for big text.
4. Never recolour skin, photos or footage. Only tokens change.
5. Render the same video once per theme: `out/<slug>-<theme>-v01.mp4`.
6. Show one frame per theme side by side before you render full length.

## Rules for every template

- Only the speaker's words. No made-up labels, names or numbers.
- Each template works in 9:16. If the user runs 4:5 or 1:1, check the layout in those frames too.
- Once a graphic is fully in, leave it on screen for 1 s or more so people can read it.
- One overshoot at most. Nothing loops. Nothing pulses in size.
- Background moves slowly (a drift or a glow), so a scene never looks frozen.
- Every template states its scene kind, length and the tokens it uses in a comment at the top of its HTML.

## Report

- Numbers made, kept, removed.
- Rules added to `style/style.md` this round.
- Which template went on which line, in the full video.
- The quality gate result for each rendered file.
