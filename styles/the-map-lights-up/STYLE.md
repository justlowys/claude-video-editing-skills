# The Map Lights Up
The whole map is there from the start, almost invisible. Each box lights up as you name it.

Footage: Talking head. One person talks to the camera.
Fits: Lessons, processes, before and after.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
The viewer sees how big the map is before you start, then you light one box at a time. The page camera goes to the box you name. At the end everything is lit.

## Order of shots
The speaker stays on the right all the time and the map on the left. No full-screen cuts.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the first frame | The full map at 100% size and 10% strength. The camera moves to the first box at 150% | 0.6 | power3.inOut |
| 2 | each thing you name | The box goes from 10% to full strength, from 94% to 100% size, up 12 px | 0.16 and 0.34 | back.out(2.2) |
| 3 | "backwards" | The arrow between two boxes turns 180 degrees and goes red. The box it left shakes 12 px | 0.42 | back.inOut(1.6) |
| 4 | the next sentence | The boxes you are done with fade to 20%. The camera moves to the next row | 0.3 and 0.6 | power3.inOut |
| 5 | "one big thing" | The camera drops with a new arrow, at 160%. The large green box grows from 70 to 104%. Everything else is dark. The camera keeps creeping to 168% | 0.62, 0.4, then 1.1 | power3.inOut, back.out(1.8), none |
| 6 | "mornings" | A green line draws a wall round the box | 0.5 | power2.inOut |
| 7 | the end of the line | The camera pulls back to 100%, and every box lights again, one every 0.06 s | 0.75 | power3.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Put the map on the left 60% of the frame and the speaker on the right. Show the full map at 10% strength. On each name, light that box and move the page camera to it at 150%. Dim what you are done with to 20%. "Backwards": the arrow swings round and turns red. "Guard": a wall draws itself round the box. At the end, pull back and light the whole map.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One box on every phrase. The page camera moves every 1 to 1.5 seconds and creeps in between.

## Captions
None. The boxes hold the key words, 1 to 3 in each.

## Sound
A light tick when a box lights. A click when the arrow turns. A soft pop on the main box. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not build the map from nothing. Not more than 7 boxes. Do not light a box before you name it.

## The skin (swap it for the brand)
Fonts: Inter Bold 75 px heading, SemiBold 57 px in boxes, 81 px in the main box.
Colours: Paper #F6F3EA, Ink #1C1B19, Red #C0392B, Green #1F7A4D.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
