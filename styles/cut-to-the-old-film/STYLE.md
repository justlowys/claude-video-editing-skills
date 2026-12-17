# Cut To The Old Film
On the word that looks back, a burn of light eats the clean shot and leaves a small rounded home movie. Photos flick in it on the beat. Then a hard cut back to now.

Footage: Talking head. One person talks to the camera. Also works for: Daily life.
Fits: Personal stories, the why behind a habit, before and after, anything that remembers.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
Now is clean, sharp and full frame. The past is small, warm, rounded and shaky. The burn is the only way into the past, and a hard cut is the only way out.

## Order of shots
Talking head, held still with a slow push. The memories are 4:3, about half the frame, in the middle of a dark warm room.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the burn | A hot orange light sweeps in from the right, peaks for two frames and leaves the memory behind it | 0.16 in, 0.3 out | power2.in, power2.out |
| 2 | the home movie | Small 4:3 box with 30 px corners, sepia and soft. It weaves 1 to 2 px and its light breathes every frame | whole memory | steps |
| 3 | the memory caption | One italic phrase under the box fades in | 0.3 | none |
| 4 | the photos | A white-bordered photo lands on the pile on each beat, from 112% and 14 px up, each at its own small tilt | 0.12 each, one every 0.16 | power3.out |
| 5 | back to now | A hard cut to the clean talking shot | 0 | hard |
| 6 | "Friday" | The talking shot steps closer | 0 | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Wide, a man talks to the camera. On "backwards" a hot light sweeps in from the right and leaves a small rounded 4:3 home movie of him coming home, warm and soft, wobbling a little, with "backwards." in italic under it. A hard cut takes us back to him. "So I plan mine on Friday" pushes in on "Friday". On "big" a second burn opens a pile of white-bordered photos; one lands on the pile on each beat, a little crooked, with "big thing." under it. "Guard your mornings" is clean, full frame, now.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One memory per story, 1 to 2 seconds. The rest is the person talking, with a push on the point.

## Captions
Plain sentence at the bottom while he talks. In the memory, one italic phrase under the box..

## Sound
A quiet beat. A low swell on the burn, projector ticks under the home movie, a shutter on each photo, a soft thud on the cut back.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No burn on the way out of a memory. Do not make the past full frame. No date stamps or fake labels. No more than two memories in a minute.

## The skin (swap it for the brand)
Fonts: Inter Semibold 50 px for the line. Gelasio Italic 58 px for the memory caption.
Colours: White #FFFFFF, Memory paper #F1E6D2, Dark room #0D0A07 to #2A2118, Burn #FFB347 and #E2470E, Photo border #F6F1E7. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=5:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
