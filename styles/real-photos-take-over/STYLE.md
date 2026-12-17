# Real Photos Take Over
Every cut lands too close and the whole frame, words included, settles back. Real photos carry the points: one shoves the last one out, and a window grows while photos flick inside it.

Footage: Talking head. One person talks to the camera. Also works for: No face.
Fits: Stories with real places and people, proof, lists of moments, explainers with photos, no-face Reels.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
The camera has one move: land at 1.3 to 1.5 times and settle back. The photos tell the story, the words name it, and everything lands together.

## Order of shots
Talking head, real photos and one daily clip. Each shot is held 0.7 to 1.5 seconds.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | every cut | The frame lands at 1.3 to 1.55 times its size and the whole thing settles back, words included | 0.95 | expo.out |
| 2 | the shove | The next photo slides in from the right over the last one, smeared sideways while it is fast, and the last one moves 190 px left | 0.46 | expo.out |
| 3 | every word | Wipes on from left to right with a soft edge | 0.26 | power1.out |
| 4 | "pick" | A 10 counts down to 1, one number every 0.042 s, blurred until the last | 0.42 | steps |
| 5 | "big thing" | A flat card in the other colour | 0.69 | expo.out |
| 6 | "guard your mornings" | A window grows from half size without a stop while the photo inside changes every 0.22 s | 1.5 | power2.out |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Tall. "Most people" lands close on him and settles. A photo of rows of desks takes over, then a photo of one man walking the other way shoves it out from the right, smeared sideways. "So I plan mine" is him again. "On Friday": a pale page with a small clip growing in a window. "Pick": a 10 counts down to 1 behind a huge faint 1. "Big thing" is a flat card that flips colour. A writer's photo, then "Guard your mornings": a window grows without a stop while five photos flick inside it.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new photo or shot on every stressed word, about every 0.7 seconds.

## Captions
Big and small words built into each shot, never a caption line..

## Sound
A quiet bed. A thud on each landing, a shutter on each photo, ticks under the count.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No zoom in after the settle. No slides except the shove. No more than one window at a time. No stock-looking photos with text in them.

## The skin (swap it for the brand)
Fonts: Inter Bold 84 to 136 px for the big words, Inter Medium 44 px for the small ones.
Colours: Deep green #12382B, Paper #EFF1E2, White on photos. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=6:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
