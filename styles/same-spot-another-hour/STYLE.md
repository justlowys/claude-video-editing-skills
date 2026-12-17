# Same Spot, Another Hour
The camera never moves. Every cut lands in the same frame at another hour, so only the light, the clothes and the mood change.

Footage: Daily life. Clips from your day: places, hands, walking. Also works for: No face.
Fits: Routines, habits, before and after, a week or a year told in one place, voice over daily life.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
One place, one frame, many hours. Line every shot up so the desk, the lamp and the window sit on the same pixels, and let the hour do the talking. Nothing on screen moves except the light and the person.

## Order of shots
One locked shot for the whole video. Change the hour, never the place, the lens or the framing.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | every cut | The next hour lands in the same frame, on the beat. The lit letter on the week row jumps with it | 0 | hard |
| 2 | "backwards" | Four hours flick by, night, gold, rain, noon, one every 0.125 s, and the lit day runs back S, F, T, T | 0.125 each | hard |
| 3 | "pick", "big", "thing" | The frame is cut into five upright strips. The middle strip stays the noon hour with him in it; a new hour fills an outer strip on each word | 0 each | hard |
| 4 | "guard" | Dawn opens over every strip from left to right, like the sun coming up | 0.44 | power3.inOut |
| 5 | "mornings" | The weekday letters light up one by one, Monday to Friday | 0.12 each | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Wide, a man at a desk in front of a city window, filmed at six hours from one locked spot. "Most people" is noon on the phone, "plan" is a rainy yawn, "their week" is late night with his head in his hands. On "backwards" four hours flick past in a quarter of a second each while the lit day on the week row runs backwards. "So I plan mine": dusk, arms folded. "On Friday": golden hour, he writes and smiles. "Pick one big thing": the frame splits into upright strips, one hour in each, and he keeps the wide middle strip. "Guard your mornings": dawn opens over all of them from the left.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new hour on every sentence or every stressed word, a burst of 4 to 6 hours on the turn of the story.

## Captions
The sentence, one word at a time, at the bottom middle. No box. A thin week row under it..

## Sound
A quiet beat. A soft shutter on each new hour, ticks under the burst, a low thud on the main cut, one small ding at the end. Nothing else.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not move the camera, zoom or drift. Do not change the framing between hours. No transitions between hours except the strips and the dawn wipe. No text on the face.

## The skin (swap it for the brand)
Fonts: Inter Semibold for the line, 58 px. Inter Bold for the week row, 29 px.
Colours: White #FFFFFF, Dim day letters at 42% white, Shade at the bottom, black to clear. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=4:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
