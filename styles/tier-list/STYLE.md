# Tier List
The card hovers over the wrong row, changes its mind, then drops where it belongs.

Footage: Talking head. One person talks to the camera.
Fits: Opinions, tool reviews, comparing options.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

## The one rule
The doubt is the show. Before each card lands, it hangs over the wrong row, so the viewer guesses. Then it drops on the exact word.

## Order of shots
One shot. The speaker is above the board the whole time. The board creeps in by 3.5%.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | you name an item | A white card pops up from 70% to 100%, just above the board | 0.24 | back.out(1.8) |
| 2 | before the key word | The card hangs over a wrong row, at 60% size, 33 px above it, tilted 3 degrees. Then over a second one, tilted the other way | 0.3 each | power3.inOut |
| 3 | the key word | It drops into its row at 50% size and stands straight | 0.13, lands on the word | power4.in |
| 4 | the same moment | The row flashes white (75% to 0). The board drops 14 px and springs back | 0.5 and 0.3 | power2.out, elastic.out(1.2, 0.4) |
| 5 | the end | The worst item tilts 14 degrees, slips and falls off the board | 0.18, then 0.5 | power2.in |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Put the empty board, S to F, under the speaker from the first second, with the question on top. Each item pops up on a white card. It hovers over one or two wrong rows, lifted and tilted. On the key word it drops into its row. The row flashes and the whole board takes the hit. At the end the worst item falls off the board.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One item every 1.5 to 2.5 seconds here. 5 to 7 seconds each when you explain why.

## Captions
None. The title and the cards carry the words.

## Sound
A pop when a card comes up. A tick on each hover. A bell for a top place, a thud for a low one. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not drop a card before the word. Not more than 2 wrong rows for a card. Say your own opinion, not made-up scores.

## The skin (swap it for the brand)
Fonts: Inter ExtraBold. Title 75 px, cards 72 px.
Colours: Red #FF7F7F, Orange #FFBF7F, Yellow #FFDF80, Light green #BFE27F, Green #8FD0A8, Board #1B1C20.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
