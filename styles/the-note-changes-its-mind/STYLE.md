# The Note Changes Its Mind
Real moments go by, and a small note in the corner types, deletes and corrects itself.

Footage: Daily life. Clips from your day: places, hands, walking. Also works for: No face.
Fits: Day-in-the-life, travel, behind the scenes, quiet stories.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
The note is a person thinking. It writes one thing, stops, deletes it, and writes the true thing.

## Order of shots
Three shots under half a second, one of 1.2 s, one of 2.2 s, the face, two quick shots, one long. Hard cuts. The quick ones all push the same way, so they feel like one move.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | each quick shot | The picture grows from 106% to 114% | 0.34 to 0.46 | none |
| 2 | the long shot | The picture pulls back slowly from 112% to 102% | 1.2 | none |
| 3 | "plan their week" | The note types "planning the week", one letter every 0.045 s | 0.8 | steps |
| 4 | "backwards" | It deletes that, one letter every 0.026 s, and types "already late" at the same speed | 0.75 | steps |
| 5 | "pick one" | A list of four things deletes itself from the end, one letter every 0.034 s, until one is left | 0.65 | steps |
| 6 | "mornings" | "on" is deleted and "off" is typed, slowly, one letter every 0.16 s | 0.8 | steps |
| 7 | all the time | The cursor blinks, 0.4 s on and 0.4 s off | all | steps |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Run short real-life shots in a rhythm: quick, quick, quick, long. Keep a two-line note in the top left corner: a time, and a thought with a blinking cursor. On the word that turns the sentence, delete the thought letter by letter and type the honest one. "Pick one": a list deletes itself down to one item. Last line: "phone: on" becomes "phone: off".

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Quick, quick, quick, long. Then the same again.

## Captions
None. Only the note: a time or place on line one, a thought of 2 to 4 words on line two.

## Sound
Real sound from each place. Soft key sounds while it types, and one click at the end. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No pops or slides on the note. Not more than two lines. Do not explain the shot. Say what the person thinks.

## The skin (swap it for the brand)
Fonts: Inter Medium, small letters. 69 px.
Colours: White #FFFFFF, Natural film colour. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=7:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
