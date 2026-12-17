# One Shape Tells It
One block stays on an empty page and turns into each new idea.

Footage: Talking head. One person talks to the camera.
Fits: Founders, advisers, software, anything that sells trust.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
Use one shape for the whole graphic. It never leaves and nothing new pops in. To show a new idea, the same shape moves, grows, flattens or splits.

## Order of shots
Face (1 s), page, face (0.9 s), page for the next 5 s without a cut, face at the end. Hard cuts. The block waits where it stopped, so the page after the face shot starts from the same place.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the cut to the page | The whole page grows from 100% to 102% and never stops | until the cut | none |
| 2 | "backwards" | The block (264 px wide) slides from the last slot to the first, 1200 px to the left. The label under its new slot goes from grey to black | 0.95, starts 0.24 before the word | power3.inOut |
| 3 | "on Friday" | The same block slides back to the last slot | 0.95, ends 0.45 after the word starts | power3.inOut |
| 4 | "pick one" | The other four slots shrink to 70% and fade, one every 0.05 s | 0.4 each | power2.in |
| 5 | "one big" | The block moves to the middle and grows to 1080 x 552 px, corners from 36 to 60 px. The old word fades out in 0.2 s, the new one rises 24 px into place | 0.85 | power3.inOut |
| 6 | the line hangs | The block keeps growing to 1224 x 630 px, and its words to 114% | 1.0 | sine.inOut |
| 7 | "guard your" | The block flattens into a bar over all five days, 1464 x 264 px | 0.75 | power3.inOut |
| 8 | "mornings" | Four gaps cut down through the bar from the top, one every 0.12 s, and it becomes five blocks. "Morning" rises 15 px into each one, 0.1 s apart | 0.4 and 0.3 | power3.inOut, power2.out |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Put one dark block on an empty page with five grey day slots. "Backwards": the block slides from Friday to Monday. "On Friday": it slides back. "One big thing": the other days shrink away and the block grows to fill the middle. "Guard your mornings": it flattens over all five days, then splits into five. Go back to the full face between ideas and at the end.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Slow and even. One move of about 1 second on each phrase, and a very slow zoom in between. The page is never fully still.

## Captions
None. At most three words sit inside the block, and they change when the block changes.

## Sound
One soft thud when the block arrives. Four light ticks when it splits. Almost no music. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No second graphic beside the block. No pops, bounces or shakes. No cut while the block is moving.

## The skin (swap it for the brand)
Fonts: Inter Medium. Words in the block 60 px, the main words 132 px, letter spacing -4%.
Colours: Page #F4F4F2, Block #141414, Grey slots #E6E6E3, Grey text #8A8A88.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
