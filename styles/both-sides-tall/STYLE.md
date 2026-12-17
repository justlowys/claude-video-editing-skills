# Both Sides, Tall
A wide shot floats in a black tall frame, and each line runs into your head and out the other side.

Footage: Talking head. One person talks to the camera.
Fits: Short honest talks, mindset, personal brands, one clear thought.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

## The one rule
The person is the middle of every sentence and every drawing. Half goes on the left, half on the right, level with the mouth, and the only way across is behind the head.

## Order of shots
One locked wide shot in the middle of the tall frame, 1080 x 608. It only changes size on a cut between two ideas. The best version is one take with no cut at all.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | every word | It is there at once, whole, and stays where it is. The left half ends 112 px from the middle of the face, the right half starts 112 px from it | 0 | hard |
| 2 | "backwards" | The two halves change sides behind the head. The left one rises 49 px on the way, the right one dips 37 px | 0.56, starts 0.12 after the word | power2.inOut |
| 3 | the first drawing | The room goes down to half its light. The speaker keeps the light | 0, on the cut | hard |
| 4 | "mine on Friday" | A dot pulls a thin line out of a ring at Mon, goes behind the head and lands in a ring at Fri | 0.94 | power2.inOut |
| 5 | "pick one" | Six small words come up round the head, one every 0.035 s, then go out one by one until one is left | 0.16 in, 0.14 out | power2.out, power2.in |
| 6 | "big thing" | The word that stays grows to 135%, and a thin ring is drawn round it by hand | 0.42, then 0.55 | power3.inOut, power2.inOut |
| 7 | "guard your" | A line is drawn over the head from side to side. Each day lights up as the line gets there | 1.0 | power2.inOut |
| 8 | after "mornings" | "a call" and then "an email" drift in, stop at the line and fade back | 0.4 in, 0.5 out | power2.in, power2.out |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Keep the shot wide (16:9) and put it in the middle of a tall black frame. The black makes people lean in. "Most people plan" builds up to the head on the left, "their week backwards" goes on from the right, and on "backwards" the halves change sides behind the head. "On Friday": a line goes from Mon round behind the head to Fri. "Pick one": six small tasks go out until one is left. "Guard your mornings": a line closes over the head like a dome, and a call and an email stop at it. For a fast Reel, leave the drawings out: one take and the words on both sides are enough.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new word on every spoken word. 10 to 35 seconds in all, one thought, no hello.

## Captions
The sentence is the caption. 1 to 4 words on each side, all small letters, no box.

## Sound
A quiet, warm beat under the voice. A soft pen under each line. No hits. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Do not crop the shot to fill the tall frame. No words over the face, the chest or the black. No push-in. No second font. Not for a podcast shot with two people: the sentence needs one head in the middle.

## The skin (swap it for the brand)
Fonts: Inter Medium, all small letters. Sentence 38 px, small labels 35 px, lines 3 px thick.
Colours: White #FFFFFF, Black #000000, Dark room #04060A. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=6:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
