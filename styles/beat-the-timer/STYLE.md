# Beat The Timer
A clock races to zero, and every tip has to land before it gets there.

Footage: Talking head. One person talks to the camera.
Fits: Fast tips, answers, experts with no time to edit.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
The clock makes the viewer stay. It runs the whole time, kicks on every tip, and the last tip lands just before zero.

## Order of shots
One shot, cut back to wide on every tip.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | all the time | Sixty seconds run out in 8.4. The digits change every 0.14 s and the red bar shrinks | 8.4 | none |
| 2 | each tip | The old label falls flat, the new one snaps up from lying flat | 0.1 and 0.24 | power2.in, back.out(2) |
| 3 | the same moment | The clock jumps 24 px up, grows 6% and bounces down | 0.07 and 0.3 | power2.out, bounce.out |
| 4 | through each tip | The shot creeps from 102% to 119%, then cuts back to 102% on the next tip | the whole tip | none |
| 5 | zero | The digits go green, the clock shakes 14 px, and the label goes green and jumps 8% | 0.4 | steps |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
One straight shot, no other footage. Put a big timer on the desk at the bottom and a thin red bar at the top. The digits race from 1:00 to 0:00 while the bar shrinks. Each tip turns over on a red label like a flap board, the clock jumps, and the shot goes back to wide. It creeps in again until the next tip. At zero the clock and the label turn green: done in time.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One tip every 2 to 2.5 seconds. The digits never rest.

## Captions
None. The label names the tip, 2 to 5 words.

## Sound
A quiet tick twice a second. A click when the label turns. A bell at zero. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Never stop the clock. Do not let it reach zero before the last tip. Not more than 5 tips.

## The skin (swap it for the brand)
Fonts: Inter ExtraBold, capitals, 93 px. IBM Plex Mono 147 px on the clock.
Colours: Red #E01F1F, White #FFFFFF, Done green #12A15F.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
