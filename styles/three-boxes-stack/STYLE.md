# Three Boxes Stack
On each beat a rounded clip drops into the next slot, top, middle, bottom, each with its word. Then the stack clears and one box holds the speaker. Then it stacks again.

Footage: Talking head. One person talks to the camera. Also works for: Daily life.
Fits: Lists of tips, three-part points, explainers, talking head with daily shots.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
Three slots, three beats, three words. The stack builds one box at a time and clears all at once, and the speaker always gets one box of their own.

## Order of shots
Talking head in one tall box, and daily clips in three wide slots of 640 by 300.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | every beat | A rounded clip drops 90 px into its slot and settles a little past, its word lands with it | 0.3 | back.out(1.6) |
| 2 | the clear | All three fall 120 px and fade together | 0.2 | power2.in |
| 3 | the one box | The speaker rises 60 px into one rounded box in the middle | 0.3 | power3.out |
| 4 | every word under the speaker | There at once, on the voice | 0 | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Tall, on near black. "Most people" drops a walking shot into the top slot, "plan their week" a desk shot into the middle, "backwards" a reversed walk into the bottom. The stack falls away and the speaker stands in one tall rounded box: "So I plan mine on Friday." Then "Pick one", "big", "thing." stack again with coffee, a golden desk and a night desk. "Guard your mornings" is the speaker in the one box.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Three drops a sentence, about one every 0.7 s. The speaker box holds a full sentence.

## Captions
The word for each slot sits on its clip, bottom left. The speaker's sentence sits under the box..

## Sound
A quiet beat. A thud on each drop, a paper brush on each clear.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No more than three slots. Do not drop two boxes on one beat. No borders or shadows on the boxes. No words over a face.

## The skin (swap it for the brand)
Fonts: Inter Bold 64 px on the clips, Inter Semibold 62 px under the speaker.
Colours: Near black #0D0D0D, White #FFFFFF.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
