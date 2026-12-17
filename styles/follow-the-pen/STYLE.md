# Follow The Pen
A pen acts out each line on one sheet of paper, and the camera follows its tip.

Footage: Talking head. One person talks to the camera. Also works for: No face.
Fits: Teaching, how-to, breaking down a plan or a document.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
Nothing is on the page that the pen did not draw or the camera did not find. One sheet, no cuts on it. The camera goes where the pen goes.

## Order of shots
Face (1 s), the paper for 7.5 s without one cut, face. Every move on the paper is one camera move.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the cut to the paper | The sheet is already at 230% on the first heading, and creeps to 234% | 0.7 | none |
| 2 | before each drawing | The pen travels to where the line will start | 0.3 to 0.9, arrives on the word | power2.inOut |
| 3 | "backwards" | The pen draws a red arrow the wrong way, from the last day to the first. The line appears exactly under the tip. The camera moves with it at 245% | 0.66, plus 0.12 for the arrow head | slow, fast, slow |
| 4 | "on Friday" | Two green rings go round one day without lifting the pen. Camera at 265% | 0.62 | slow, fast, slow |
| 5 | "pick one" | The camera glides down the sheet. Two lines on the list are struck out in red | 0.2 and 0.22 | slow, fast, slow |
| 6 | "big thing" | A yellow marker wipes under the last line from left to right, with the pen at its edge | 0.42 | power1.inOut |
| 7 | "guard your" | A green fence goes round the whole row of mornings. Camera pulls out to 210% | 0.62 | slow, fast, slow |
| 8 | "mornings" | The pen writes "mornings are mine" below. The words are uncovered left to right while the pen wiggles up and down along the edge | 0.6 | none |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Photograph one sheet of paper and a pen. Cut to it close up, then stay on it. "Backwards": the pen draws an arrow from Friday to Monday while the camera moves with it. "On Friday": it rings Friday twice. "Pick one": it strikes out two lines and marks one in yellow. "Guard": it draws a fence round all five mornings and signs it. Then cut back to the face.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
The pen or the camera moves all the time. One drawing on each phrase.

## Captions
None. The handwriting on the sheet does it, a few words at a time.

## Sound
A paper sound on each cut. A real pen scratch under every stroke, as long as the stroke. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No line without the pen on its tip. No cut while on the sheet. No typed text on the paper.

## The skin (swap it for the brand)
Fonts: Caveat Bold for all writing, 69 to 81 px before the camera zooms in.
Colours: Paper photo, Ink #1B1A18, Red pen #B3271E, Green pen #1F7A4D, Marker #FFD93B. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=4:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
