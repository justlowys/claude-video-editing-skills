# Pop-Out Window
You rise out of a small window, and a simple app card acts out each line above you.

Footage: Talking head. One person talks to the camera. Also works for: Screen demo.
Fits: AI tools, software, how-to tips, news about an app.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

## The one rule
The card on top does what the line says, and the speaker is too big for the window: hair and hands come over its edge.

## Order of shots
Card and window, new card, full face (2.2 s), new card. Hard cuts on the sentence.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | a new card | It comes up 75 px from 94% to 100%, and straightens from a 3 degree tilt | 0.3 to 0.35 | back.out(1.6) |
| 2 | "plan their week" | The blocks of the week pop in from 50%, last day first, one day every 0.2 s | 0.26 each | back.out(2) |
| 3 | "backwards" | A yellow label, "Backwards?", lands on the edge of the card from 160% | 0.26 | back.out(2) |
| 4 | "on Friday" | The cursor moves to Friday and clicks. A blue bar grows from the left, then a green tick pops in | 0.7, 0.32, 0.26 | power2.inOut, power3.out, back.out(2) |
| 5 | "one big thing" | Full face. A yellow label goes from 60% and 6 degrees to 100% and 2 degrees. A green ring is drawn round it and pulses 5% | 0.28 and 0.5 | back.out(2.2), power2.inOut |
| 6 | "guard your mornings" | Five bars grow from the left, one every 0.17 s, each with a tick 0.2 s later | 0.3 | power3.out |
| 7 | all the time on a card | The pixel character hops along the top edge, one 9 px hop every 0.28 s | 1.5 to 1.7 | steps |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Dark page with a faint grid. Title on top, one clean app card below it, captions in the middle, the speaker at the bottom. Cut the speaker out, so the hair comes over the edge of the window. "Backwards": the week fills up from the wrong end. "On Friday": a cursor clicks Friday and a blue bar grows. Go full face for the main point, with a yellow label on the chest. "Mornings": five bars grow and get ticked. A tiny pixel character walks along the top of the card.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new card every 2 to 4 seconds, and something moves inside it on every phrase. One full-face shot in the middle.

## Captions
1 to 3 words at a time in a small dark box, between the card and the head.

## Sound
A quiet beat, a pop for each thing that lands, a click for each press. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No real screenshot in the card, it is too small to read. Redraw the app with large words. Never crop the hair at the window.

## The skin (swap it for the brand)
Fonts: Inter Bold 99 px for the title. Inter SemiBold 63 px for captions. Inter ExtraBold 108 px on the yellow label, Caveat Bold 138 px beside it.
Colours: Near black #101011, Card white #FFFFFF, Label yellow #FFE14D, Blue #2F63E6, Tick green #12A15F.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
