# The Cursor Does The Work
Nothing appears by itself. A cursor clicks, drags and pulls every change on the screen.

Footage: Screen demo. You show an app, a page or a tool. Also works for: Talking head.
Fits: Software, AI tools, tutorials.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
If something changes on the screen, the cursor did it. The screen camera gets there before the click.

## Order of shots
Full face (0.8 s), then the screen for the rest, with the speaker in a box at the bottom left. The screen is one shot with camera moves.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the cut to the screen | The camera goes from the whole window to 150% on the part you name | 0.65 | power3.inOut |
| 2 | "backwards" | The cursor clicks a block. A ring opens at the click, and the block turns red with a line drawn under it | 0.4 and 0.25 | power2.out |
| 3 | "mine on" | The cursor grabs the block. It lifts to 106%, tilts 3 degrees and gets a deep shadow | 0.12 | power1.out |
| 4 | "on Friday" | The cursor carries it 1224 px across the week and drops it. The camera goes along at 160%. It turns blue as it lands | 0.62, then 0.14 | power2.inOut, power3.out |
| 5 | "big thing" | The cursor grabs the bottom edge of one block and pulls it from 90 to 435 px high. The other blocks slide away as it reaches them | 0.55 | power2.inOut |
| 6 | "guard your mornings" | The cursor goes along the row and clicks each day, one every 0.24 s. A green block lands on each click, from 116% to 100% | 0.2 each | power3.out |
| 7 | after the line | A call pops up. The cursor goes to "Decline" and clicks. The call drops away, and the block behind it jumps 8% | 0.22 in, 0.2 out | back.out(1.8), power2.in |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Show the app in one window on a soft blurred background, with the speaker in a small upright box in the corner. Zoom to the part you name before the click. "On Friday": the cursor picks a block up on Monday, carries it across the week and drops it on Friday. "One big thing": it pulls the edge of one block down, and the others make way. "Guard your mornings": one click on each day. Then a call pops up, and one click sends it away.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One action on each phrase. The camera or the cursor moves all the time.

## Captions
None. The words on the screen are large enough to read.

## Sound
A click on every press. A soft thud when something is dropped. Nothing else. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No change without the cursor. No loading or waiting. No words on the screen that are too small after the zoom.

## The skin (swap it for the brand)
Fonts: Inter SemiBold. Words on the screen at least 60 px after the zoom.
Colours: White #FFFFFF, Blue #2F6FED, Red #E0433A, Green #D9F2E3.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
