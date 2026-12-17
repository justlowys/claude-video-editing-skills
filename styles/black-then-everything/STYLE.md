# Black, Then Everything
The voice talks over a black screen. On the drop, a burst of short shots plays under one line that never moves.

Footage: Daily life. Clips from your day: places, hands, walking. Also works for: No face.
Fits: Hooks for Reels, a feeling or a big idea, voice over daily life, no-face Reels.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
Hold back, then give everything. Words only on black until the drop. On the drop the shots change every 0.22 s and the line stays still in the same place.

## Order of shots
Black first, then daily-life shots of 0.22 s, then 0.43 s, then one held shot.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the black | Words come in one at a time with the voice, small and quiet | 2.54 | hard |
| 2 | the drop | Ten shots of 0.22 s each under one still line | 2.2 | hard |
| 3 | the slow-down | Five shots of 0.43 s each under the next line | 2.17 | hard |
| 4 | the last shot | One held shot that settles from 108% | 2.33 | power1.out |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Tall. Black, and only the voice: "Most people plan their week backwards", one small word at a time in the middle. On "So" the drop hits: ten shots in 2.2 seconds, a walk, coffee, a desk at golden hour, a café, a night skyline, a pen, a selfie, rain, a doorway, a street, while "So I plan mine on Friday." sits still in the lower third. "Pick one big thing" slows to five shots of 0.43 s. "Guard your mornings" holds one dawn shot that settles slowly.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
About 2.5 s of black, then 4 to 5 cuts a second, then 2 a second, then one held shot.

## Captions
One whole line at a time, in the lower third, still while the shots change under it..

## Sound
No music on the black. A hit on the drop, a tick on each fast cut, a shutter on each slower cut, a thud on the last shot.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No music before the drop. Do not move the line during the burst. No transitions between the burst shots. No words over a face.

## The skin (swap it for the brand)
Fonts: Inter Medium 54 px on black, Inter Semibold 66 px over the shots.
Colours: White #FFFFFF, Soft white #E9E9E9, Black #000000. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=5:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
