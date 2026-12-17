# Hand Over The Lens
The speaker hides the cut with his own hand. The palm covers the lens, the frame goes black, and the hand pulls away somewhere else.

Footage: Daily life. Clips from your day: places, hands, walking. Also works for: Talking head.
Fits: Travel, a day in your life, a story that jumps place or time, hooks that need movement without graphics.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
Every change of place is carried by the palm. Cut on black, never on a face. The reach and the pull-away run at twice the speed, so the hand move is quick and the black lasts only a frame or two.

## Order of shots
Locked shots of you in each place, looking into the lens. Each ends with your hand on the lens or starts with it pulling away.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the reach | He stretches one arm to the lens until the palm covers it, at twice the speed | about 0.7 | steady, sped up |
| 2 | the black | One or two frames of black between two palms. The cut sits inside the black | 0.04 to 0.08 | hard |
| 3 | the pull-away | The palm pulls back from the lens in the new place and he is already smiling, at twice the speed | about 0.8 | steady, sped up |
| 4 | a whip between two places | Both shots ride one strip sideways, the old one out to the left and the new one in from the right, smeared sideways while they are fast | 0.24 | power3.inOut |
| 5 | every word | The caption word is simply there on the voice and goes before the palm reaches the lens | 0 | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Wide. A man at a dusk desk says nothing; the voice tells it. On "backwards" he reaches to the lens and the palm closes it. The next shot opens on a palm in a busy street with trams, and it pulls back to show him smiling: "So I plan mine on Friday." The street whips out to the left and a night train whips in from the right for "Pick one big thing". On "thing" his palm closes the lens again, and it opens on him at a dawn desk with a mug: "Guard your mornings."

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One place every 2 to 3 seconds. A hand cut on each change of place, a whip when two places sit in one sentence.

## Captions
The sentence at the bottom middle, word by word, no box. It goes before each hand cut..

## Sound
A quiet beat. A low thump as the palm closes the lens, a soft paper brush as it pulls away, a small click on the whip, one ding at the end.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not cut on the face. Do not fade to black: the black must come from the hand. Do not let the hand cover the face while he talks. No dip, flash or zoom on the hand cut.

## The skin (swap it for the brand)
Fonts: Inter Semibold, 52 px.
Colours: White #FFFFFF, Shade at the bottom, black to clear. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=4:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
