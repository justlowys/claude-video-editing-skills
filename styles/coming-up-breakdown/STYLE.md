# Coming Up Breakdown
The best moment plays first, stops dead before the answer, then the real session starts at the board.

Footage: Podcast or interview. Two people talk to each other.
Fits: Coaching calls, business breakdowns, live advice.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
Show the question that stings, and cut before the advice. Then start again slowly, so the viewer has to wait for it.

## Order of shots
Close, closer, wide, black (0.9 s), then one long wide shot that moves in on the board.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the preview | The first shot grows 2%. The second starts at 116% and grows to 120% | 1.9 and 1.35 | none |
| 2 | the advice is about to come | Cut to black in the middle of the thought. The label and the sound stop | 0.9 | hard |
| 3 | the session starts | The picture and the writing grow together from 100% to 120%, towards the board | 3.35 | sine.inOut |
| 4 | each number, as it is said | It is written on the board, left to right | 0.35 to 0.6 | none |
| 5 | the heading | A line is drawn under it | 0.25 | power2.inOut |
| 6 | the worst number | A red circle is drawn round it, and the next line is written in red | 0.35 | power2.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
The words, people and numbers in the sample are made up.
Play the sharpest question with "Coming up..." in the corner. Cut to a tighter shot, then to the wide shot. Go to black for one second and stop the sound. Then open on the wide shot of both people and the board. The camera walks slowly to the board while each number is written, and the worst one gets a red circle.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Preview: a cut every 1.5 to 2 seconds. The talk: long shots with one slow move.

## Captions
None. Only the corner label in the preview, and the notes on the board.

## Sound
A beat under the preview. It stops dead with one deep hit. Then only the room and the marker. 

## Never
Do not let the answer into the preview. No graphics in the talk except the board. Use only real numbers.

## The skin (swap it for the brand)
Fonts: Montserrat Black Italic 63 px, capitals, for the corner label. Caveat Bold 90 px for the board.
Colours: White #FFFFFF, Marker blue #1C2A52, Marker red #C22A22, Dark studio.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
