# One Line Draws It All
One line starts drawing and never stops. It becomes every idea you name.

Footage: No face. Only a voice. The pictures or drawings do the work.
Fits: Faceless pages, concepts, science, money ideas.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** No speaker clip shows in this style. The `--footage` clip only gives the voice.

## The one rule
It is one line from the first second to the last. Each drawing starts where the last one ended, and the tip never rests.

## Order of shots
No face and no cuts. One long camera move over one drawing, 3150 px wide.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | "most people plan" | The line draws a row with five ticks | 1.2 | none |
| 2 | "their week backwards" | It goes red and curves back over the top to the first day, with an arrow head | 0.94, lands just after the word | none |
| 3 | "I plan mine on Friday" | It goes green, runs under the week and rings the last day | 2.2 | none |
| 4 | "pick one big" | It leaves the ring, goes right and opens into a circle of 450 px. "one" pops up inside from 60% to 100% | 1.4 and 0.3 | none, back.out(1.8) |
| 5 | "thing" | A second green circle is drawn round the first | 1.0 | none |
| 6 | "guard your mornings" | It becomes a horizon with a sun on it, then three rays, then a square round them | 0.7, 0.2 each, 1.0 | none |
| 7 | all the time | The camera keeps the tip in view, between 100 and 125% | 0.8 to 2.0 a move | sine.inOut |
| 8 | the last second | The camera pulls back to 36%, and the line gets twice as thick, so the whole drawing can be read | 0.8 | power3.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
On black, a glowing dot draws one thin line. It draws the week as five ticks. "Backwards": it turns red and loops back to the start. "On Friday": it turns green, goes under the week and rings Friday. "One big thing": it opens into one big circle. "Mornings": it becomes a sun in a square. The camera follows the dot. At the end it pulls back, and you see that it was one line all along.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
The line moves all the time. One new drawing on every phrase.

## Captions
The spoken phrase, 2 to 5 words, at the bottom.

## Sound
A pen scratch under the line, long for long strokes. A bell on the big circle. One low note at the end. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No gap in the line. No icons that pop up. Not more than two colours besides white.

## The skin (swap it for the brand)
Fonts: Instrument Serif 138 px for titles. Inter SemiBold 81 px captions, IBM Plex Mono for labels.
Colours: Black #0A0A0B, White #FFFFFF, Green #7EE0A4, Red #FF6A55.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
