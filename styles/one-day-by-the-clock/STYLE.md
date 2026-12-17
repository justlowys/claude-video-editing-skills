# One Day, By The Clock
Every place is a jump in time, and a big clock rolls through the hours to get there.

Footage: Daily life. Clips from your day: places, hands, walking.
Fits: Day in the life, travel, behind the scenes, a founder at work.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
The clock is the cut. When the place changes, the four digits roll like drums to the new time and stop in the middle of the shot.

## Order of shots
Hands (1.3 s), talking to the camera in two shots (3.3 s, no clock), cafe, street, home, night. About 1 second each. Cuts on the beat.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the first frame | The last digit rolls from 06:38 to 06:41 | 1.05 | power3.inOut |
| 2 | each cut to a new place | All four digits roll from the old time to the new one. The last digit goes one full turn more and stops last, the first digit stops 18% sooner | 0.55 to 0.6, starts on the cut | power3.inOut |
| 3 | each shot | The picture grows from about 103% to 109%. The night shot pulls back from 126% to 118% | the whole shot | none |
| 4 | the last second | Only the last digit turns, by one minute | 0.35 | power3.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
The words, people and numbers in the sample are made up.
Open on the hands, seen through their own eyes, while the clock rolls to the first time. Then one longer shot where they talk to the camera, with no clock. Then run through the day: cut to a new place, and the digits roll to the new time. End on a quiet night shot, where the clock ticks over by one last minute.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Fast shots of about 1 second, cut on the beat. One longer shot where they talk.

## Captions
None. Only the time, bottom left.

## Sound
Real sound from each place: water, street, cafe, door. Three light ticks while the digits roll. One easy beat, low when they talk. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
The light must match the time on the clock. No clock while they talk. No time that did not happen.

## The skin (swap it for the brand)
Fonts: Inter ExtraBold, very tight, 276 px.
Colours: White #FFFFFF, Natural daylight, Warm lamp light at night.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
