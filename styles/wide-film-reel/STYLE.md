# Wide Film Reel
A sideways shot in a tall feed, graded like a film, with one huge word on the chest.

Footage: Talking head. One person talks to the camera. Also works for: Daily life.
Fits: Personal brands, big promises, life and work stories.
Made for Reels, TikTok and Shorts, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
A new shot and a new word land together on the beat. The word always sits in the same place, so the eye never moves.

## Order of shots
Face, city, face, hands, face, face, street, face, city. A hard cut on every beat.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | every cut | The small line and the huge word go from a 27 px blur and 112% to sharp and 100% | 0.2, starts 2 frames early | power3.out |
| 2 | until the next cut | The word grows on to 105% | 1.0 | none |
| 3 | each shot | The picture grows by 3% on a face, by 10% on a life shot | the whole shot | none |
| 4 | the word that turns the line | It is orange. The others are white | 0 | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Keep it 16:9, so it plays with black above and below. Mix tight face shots with city, hands and street shots, one per word. Put the same dark, warm grade on all of them. A small line and one huge word land on each cut, from a blur to sharp, then keep growing. Every second or third word is orange.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new shot every 0.8 to 1.3 seconds, on the beat.

## Captions
1 to 4 words at a time, a small line over one huge word.

## Sound
Music leads. A low hit on each orange word. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not move the word around the frame. It is smaller on a phone than a tall video, so no small words. Not two orange words in a row.

## The skin (swap it for the brand)
Fonts: Inter ExtraBold, capitals, 300 px, very tight. Small line Inter Bold 75 px tucked on top.
Colours: White #FFFFFF, Orange #FF5A12, Dark warm grade. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=8:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
