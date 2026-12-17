# Crash In, Then Creep
The opening hits on the first beat with one fast zoom that slows to a stop. After that no shot is ever still: every shot creeps in a little, and the travel shots are joined by a flash or a whip.

Footage: Talking head. One person talks to the camera. Also works for: Daily life.
Fits: Openings of travel, vlog and story videos, the first 30 seconds of any long video.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
Start with energy, then never let a shot sit dead. One crash zoom on the first beat. Every shot after it pushes in about one tenth at an even speed and starts again at the next cut. Joins between places are a flash or a whip, never a fade.

## Order of shots
Talking head plus travel and daily shots. Every shot pushes in; the first one crashes in.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the first beat | The frame zooms from full width to 1.62 times in a few frames and slows to a stop on the face, with a little blur at the start | 0.4 | power4.out |
| 2 | every shot after it | A steady push in of about 10 to 12% over the whole shot. It starts again at the next cut | the whole shot | none |
| 3 | walking shots | Handheld shake of 2 to 4 px, a new position every frame | whole shot | steps |
| 4 | a flash join | The frame goes white for two frames, then the new shot | 0.08 | hard |
| 5 | a whip join | Both shots ride one strip sideways and are smeared while fast | 0.22 | power3.inOut |
| 6 | the title word | One big word lands with the flash from 125% and then creeps back with the shot | 0.2, then 0.6 | power4.out, none |
| 7 | a key word | The talking shot steps closer on the cut | 0 | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Wide. He starts small and on the beat the frame slams in to nearly twice the size and slows to a stop on "most people". "Plan their week": a walking shot from behind, creeping, with a little handheld shake. On "backwards" a white flash opens the same walk played in reverse, with BACKWARDS across it. "So I plan mine" creeps in on him, and "Friday" steps closer. "Pick one": a whip throws him out to the left and the coffee shot in from the right. "Big thing": another whip to him writing at golden hour, creeping. "Guard your mornings" creeps slowly to the end.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A cut every 0.8 to 2 seconds in the opening, slower after. The crash only once.

## Captions
The sentence at the bottom, word by word. One big title word at most..

## Sound
A beat from the start. A hit and a low boom on the crash, a pop on the flash, a click on each whip, a thud on each return to the speaker.. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No crash zoom after the opening. No still shot. No fades or slides between places. No zoom so tight that the hair leaves the frame.

## The skin (swap it for the brand)
Fonts: Inter Semibold 50 px for the line. Inter Extra Bold 150 px for the one title word.
Colours: White #FFFFFF, Flash #FFFFFF, Shade at the bottom, black to clear. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=5:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
