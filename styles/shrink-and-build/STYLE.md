# Shrink And Build
You shrink to a side panel, and the idea builds itself in the space you leave.

Footage: Talking head. One person talks to the camera.
Fits: Teaching, how-to, comparing two ways.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
The page is one long sheet. The speaker steps aside to make room, each new idea pushes the last one off the top, and cards change places to show what the line means.

## Order of shots
Full face (0.3 s), then the page with the panel for the rest, then the full face. Pages change by pushing up, never by a cut.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the first words | The full frame shrinks into a panel of 324 x 594 px on the right, corners rounded | 0.55 | power3.inOut |
| 2 | each named thing | A card goes from 90% to 100% and up 21 px | 0.32 | back.out(1.7) |
| 3 | "backwards" | The two cards trade places, 756 px across. One goes 69 px over, the other 69 px under, each tilting 3 degrees. The arrow turns round | 0.5 | power3.inOut |
| 4 | each new sentence | The new page comes up from below and pushes the old one off the top | 0.5, starts 0.1 early | power3.inOut |
| 5 | "I plan mine" and "on Friday" | On a chart, the orange line draws itself and sinks. Then the blue line draws itself and climbs, and gets twice as thick. The orange one fades to 30% | 0.6 and 0.5 | power2.inOut |
| 6 | "big thing" | One row of the list jumps out and grows into an orange card. The other rows shrink and stack at the side, at half strength | 0.5 | back.out(1.3) |
| 7 | "mornings" | In each of five day columns, a green card comes in from the top and pushes the grey one down, one every 0.12 s | 0.24 | power3.out |
| 8 | the last word | The panel grows back to the full face | 0.5 | power3.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Start on the full face. Shrink it into an upright panel on the right, and the empty page is already behind it. Build the idea with cards, one per phrase. "Backwards": the two cards swap places, one over the other. Then two lines race on a chart. Then one row of a list jumps out and becomes the big card. Grow the panel back to the full face at the end.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new page on every sentence, and something moves inside it on every phrase.

## Captions
None. The titles and cards carry the key words.

## Sound
A paper sound when a page pushes up. A soft pop on each card. A pen sound while a line draws. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No hard cut between pages. Do not let a card cover the speaker. Not more than one orange card on a page.

## The skin (swap it for the brand)
Fonts: Fraunces Bold, soft, 117 px titles and 69 px cards. Inter SemiBold 36 px labels.
Colours: Cream #F9F7F4, Curve #EFE8E3, Ink #33302E, Orange #E0764E, Blue #58B8E6, Green #6FBF8B, Purple #8D7FD6.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
