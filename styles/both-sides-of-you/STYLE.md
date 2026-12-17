# Both Sides Of You
You sit small in the middle, and each line runs up to your head on the left and comes out on the right.

Footage: Talking head. One person talks to the camera.
Fits: Teaching, honest talks, personal brands, long talking shots with no cuts.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

## The one rule
The person is the middle of every sentence and every drawing. Half goes on the left, half on the right, level with the mouth, and the only way across is behind the head.

## Order of shots
One locked shot. It only changes size on a cut between two ideas: wide, closer, wide. No push-in, no drift, no other footage.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | every word | It is there at once, whole, and stays where it is. The left half ends 180 px from the middle of the face, the right half starts 180 px from it | 0 | hard |
| 2 | "backwards" | The two halves change sides behind the head. The left one rises 87 px on the way, the right one dips 66 px, so they do not touch | 0.56, starts 0.12 after the word | power2.inOut |
| 3 | the first drawing | The room goes down to half its light. The speaker keeps the light | 0, on the cut | hard |
| 4 | "mine" | A ring is drawn at Mon. A dot pulls a thin line out of it, goes behind the head and comes out on the other side | 0.3, then 0.94 | power2.inOut |
| 5 | "Friday" | The dot lands in a ring at Fri. The ring jumps from 13 to 25 and settles at 19. Mon goes down to 35% | 0.16, then 0.3 | power2.out |
| 6 | "pick" | Seven small words come up 12 px in a half circle round the head, one every 0.035 s | 0.16 each | power2.out |
| 7 | "one" | They go out one after the other, one every 0.045 s. One stays | 0.14 each | power2.in |
| 8 | "big thing" | The word that stays grows to 150%, and a thin ring is drawn round it by hand | 0.42, then 0.55 | power3.inOut, power2.inOut |
| 9 | "guard your" | A line is drawn over the head from one side of the desk to the other. Each day lights up as the line gets there | 1.0 | power2.inOut |
| 10 | after "mornings" | "a call" and then "an email" drift in, stop at the line and fade back. The line gets 2.4 times thicker for a moment | 0.4 in, 0.5 out | power2.in, power2.out |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Film wide, with the speaker small in the middle and empty wall on both sides. "Most people plan" builds up to the head on the left, "their week backwards" goes on from the right. On "backwards" the two halves change sides behind the head. "On Friday": a line leaves Mon, goes round behind the head and lands on Fri. "Pick one": seven small tasks hang round the head and go out one by one until one is left, with a ring round it. "Guard your mornings": one line closes over the head like a dome with the five days on it, and a call and an email stop at it.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new word on every spoken word. One drawing for each idea, and it stays until the idea is over. A cut every 2 to 5 seconds here, 10 to 30 seconds in a long video.

## Captions
The sentence is the caption. 1 to 4 words on each side, all small letters, no box.

## Sound
A quiet, warm beat all the way. A soft pen under each line and a light tick when something lands. Nothing else. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No words over the face or the chest. No cards, no boxes, no big type, no colour accents. Do not move the camera inside an idea. Not more than one drawing at a time. Not for a podcast shot with two people: the sentence needs one head in the middle.

## The skin (swap it for the brand)
Fonts: Inter Medium, all small letters. Sentence 60 px, small labels 45 px, lines 4 px thick.
Colours: White #FFFFFF, Dark room #04060A. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=6:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
