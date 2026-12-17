# Hand Over The Lens, Tall
The speaker hides the cut with his own hand, tall. The palm covers the lens, the frame goes black, and the hand pulls away somewhere else, while the crop follows his face.

Footage: Daily life. Clips from your day: places, hands, walking. Also works for: Talking head.
Fits: Travel Reels, a day in your life, stories that jump place, hooks with movement.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
Every change of place is carried by the palm, and the cut sits in the black. In the tall crop the frame slides with his face, so his head stays in the middle while he reaches.

## Order of shots
Locked wide shots of you in each place, cropped tall. Each ends with your hand on the lens or starts with it pulling away.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the reach | He stretches to the lens until the palm covers it, at twice the speed | about 0.7 | steady, sped up |
| 2 | the black | One or two black frames between the palms; the cut sits inside the black | 0.04 to 0.08 | hard |
| 3 | the pull-away | The palm pulls back in the new place, at twice the speed | about 0.8 | steady, sped up |
| 4 | the follow crop | The tall crop slides with his face, measured from the clip, 12 times a second | whole video | steps |
| 5 | a whip between two places | Both shots ride one strip sideways and are smeared while fast | 0.24 | power3.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Tall. A man at a dusk desk reaches to the lens on "backwards" and the palm closes it. A palm pulls back in a tram street and he smiles: "So I plan mine on Friday." A whip takes us to a night train for "Pick one big thing", where his palm closes the lens on "thing". It opens at a dawn desk with a mug: "Guard your mornings."

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One place every 2 to 3 seconds. A hand cut on each change of place.

## Captions
Two lines low in the frame, word by word, no box. Gone before each hand cut..

## Sound
A low thump as the palm closes, a paper brush as it pulls away, a click on the whip, one ding at the end.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not cut on the face. No fade to black. No still crop while he moves sideways.

## The skin (swap it for the brand)
Fonts: Inter Semibold, 76 px.
Colours: White #FFFFFF, Shade at the bottom, black to clear. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=4:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
