# Same Spot, Tall
The phone never moves. Each cut lands in the same frame at another hour. On the list, the next hour wipes over the last one in a fifth of a second.

Footage: Daily life. Clips from your day: places, hands, walking. Also works for: No face.
Fits: Routines, habits, before and after, a week told in one place, voice over daily life.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
One place, one frame, many hours, cropped tall round the person. The light and the mood change; the place, the lens and the framing never do.

## Order of shots
One locked tall frame. Change the hour, never the place or the framing.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | every cut | The next hour lands in the same frame. The lit day on the week row jumps with it | 0 | hard |
| 2 | "backwards" | Four hours flick by, one every 0.125 s, the lit day running back | 0.125 each | hard |
| 3 | "one", "big", "thing" | The next hour wipes over the last one from left to right | 0.22 each | power2.inOut |
| 4 | "guard" | Dawn rises over the night from the bottom up | 0.46 | power3.inOut |
| 5 | "mornings" | The weekday letters light up one by one | 0.12 each | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Tall, cropped round the man at the desk. "Most people" at noon on the phone, "plan" a rainy yawn, "their week" late night, head in hands. On "backwards" four hours flick past and the lit day runs backwards. Dusk for "So I plan mine", golden hour for "on Friday". "Pick one big thing": noon, then gold, dusk and night each wipe across him from the left on "one", "big" and "thing". "Guard your mornings": dawn rises from the ground up.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new hour on every sentence or stressed word, a burst on the turn.

## Captions
The sentence in two lines above the week row, word by word, no box..

## Sound
A quiet beat. A shutter or paper brush on each new hour, ticks under the burst, one ding at the end.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not move the camera. Do not change the crop between hours. No fades. No text on the face.

## The skin (swap it for the brand)
Fonts: Inter Semibold 84 px for the line, Inter Bold 34 px for the week row.
Colours: White #FFFFFF, Dim day letters at 42% white, Shade at the bottom, black to clear. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=4:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
