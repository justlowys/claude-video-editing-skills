# Focus Pull Film
The picture goes soft as the words go sharp, and the film bars close in on the big line.

Footage: Talking head. One person talks to the camera. Also works for: Daily life.
Fits: Stories, big promises, personal brands, luxury.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
The eye can look at one thing only: the picture or the words. When one goes out of focus, the other comes into focus, at the same moment.

## Order of shots
Film shot, the same shot in reverse, face, film shot, face with the words on the left, film shot. The bars hide every join, so cuts are hard.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the first frame | The bars open from 375 px to 123 px. The picture rides down with the top bar, so no head is cut | 0.9 | power2.out |
| 2 | each normal word | It goes from a 21 px blur to sharp, in place | 0.36 each | power2.out |
| 3 | "backwards" | The shot runs in reverse. The bars squeeze in to 255 px | 0.2 | power3.out |
| 4 | "backwards" | The picture blurs by 11 px, and the word goes from a 39 px blur and 108% to sharp and 100% | 0.25 and 0.42, together | power2.inOut, power2.out |
| 5 | the next sentence | The bars open back to 123 px | 0.5 | power2.out |
| 6 | "big thing" | The speaker blurs by 17 px, a 42% dark layer comes up, and two huge words go sharp on the left. They keep growing to 105% | 0.4, then 1.4 | power2.inOut, then none |
| 7 | "your mornings" | The bars close slowly to 378 px, until only the line is left, and stop | 1.5 | power2.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Play a full-frame film shot under black bars. On the key word, blur the picture and bring the word from blurred to sharp at the same time, while the bars close in. Open the bars again for the next line. For "backwards", play the walking shot in reverse. End with the bars closing slowly round the last line.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One shot per phrase, 0.8 to 2.2 seconds. Every shot moves in or out by 5 to 8%, in a straight line.

## Captions
Every word, in gold, centred. The key word alone, two to three times larger.

## Sound
One long low note on each big line. One shutter click when the film turns round. Fine grain on the picture. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No words over a sharp picture on the key line. No bars over a head. No pops or bounces.

## The skin (swap it for the brand)
Fonts: Gelasio Medium. Lines 102 to 138 px, the key words 213 to 285 px.
Colours: Gold #F3CF78, Black bars #000000, Warm dark #120A04. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=9:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
