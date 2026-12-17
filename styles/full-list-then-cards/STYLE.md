# Full List, Then Cards
Show the whole list first and scan it. Then each line opens into its own card.

Footage: Talking head. One person talks to the camera.
Fits: Tips, rules, lists people want to save.
Made for Reels, TikTok and Shorts, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
The viewer sees everything they will get in the first 2 seconds. Then the list opens, line by line, and each line becomes the full card.

## Order of shots
One open with the list, then one card per tip with the speaker beside it. Cards slide up, the speaker's shot cuts at the same time.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the first frame | Seven lines pop in, one every 0.1 s. "7 RULES" goes from a 24 px blur to sharp | 0.15 and 0.2 | power3.out, none |
| 2 | "backwards" | An orange bar (570 x 66 px) steps down the list, one line every 0.13 s, then jumps back to the top | 0.07 a step | power3.out |
| 3 | the end of the sentence | The bar grows into the left 60% of the frame and turns white. It is now the first card | 0.16 | power3.in |
| 4 | each next tip | The new card slides up 1080 px over the last one | 0.24, starts 0.08 early | power3.out |
| 5 | the same moment | The number square rolls in from 90 degrees and 40% | 0.3 | back.out(1.8) |
| 6 | each point on the card | The line is wiped on from its bullet, one every 0.38 s. The line before it fades to 50%. At the end all are full again | 0.24 | power2.out |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Blur the speaker. Run the full list down the left in 0.7 s, with a huge promise in the middle. An orange bar reads down the list, jumps back to line one, and grows until it is the first card. Now the speaker is sharp on the right. Each new card slides up over the last. Its number rolls in, and its lines wipe on one by one while the line before steps back.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
2.5 seconds for the open. Then one card every 2 to 2.5 seconds here, longer when you explain it.

## Captions
None. The card carries the words, at most 3 short lines.

## Sound
A light tick on each list line. Paper when a card slides up. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not open on the first tip without the list. Not more than 3 lines on a card. No text over the speaker.

## The skin (swap it for the brand)
Fonts: Inter ExtraBold 294 px on the open, 126 px on the card. Inter SemiBold 72 px lines.
Colours: Card #FAFAF8, Orange #FF5A12, Red #DD2F22, Ink #141518. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=4:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
