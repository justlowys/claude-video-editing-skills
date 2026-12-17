# Props In The Room
Big solid objects stand in the room behind you and act out the line.

Footage: Talking head. One person talks to the camera.
Fits: Explaining a system, steps or a comparison.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

## The one rule
The objects are real things in the room. They stand behind the person, throw shadows, have weight, and bump into each other.

## Order of shots
One shot of the room the whole time. Only the size and the position of the speaker change, on the sentence cuts.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | "their week" | Five cards (324 x 495 px) rise 630 px from below, last day first, one every 0.1 s. Each is turned a little, up to 18 degrees at the ends | 0.5 each | power3.out |
| 2 | "backwards" | A small label appears at the bottom left | 0 | hard |
| 3 | while the speaker sets it up | The cards tip back 16 degrees and return, one every 0.12 s, like dominoes that do not fall | 0.2 each way | sine.inOut |
| 4 | "Friday" | One card lifts 51 px, grows to 106% and turns yellow | 0.32 | back.out(1.5) |
| 5 | "pick" | The other cards fall out of the frame, one every 0.05 s | 0.45 | power2.in |
| 6 | "one big" | The yellow card travels 1320 px across, behind the speaker, and grows to 130% | 0.55 | power3.inOut |
| 7 | "big thing" | It turns right round and shows the words on its back | 0.46 | power2.inOut |
| 8 | "your" and "mornings" | A red card flies in, hits the yellow card and falls, spinning 60 to 70 degrees. The yellow card is knocked 27 px and swings back | 0.26 in, 0.62 down | power2.in, elastic.out(1, 0.5) |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Cut the speaker out, so objects can stand between them and the wall. Five day cards rise from the floor, last day first. They tip one after another while you talk. On "Friday" one card lifts and turns yellow. On "one big thing" the others drop, and that card travels behind you, turns round and shows "One big thing" on its back. On "guard", red cards fly in and bounce off it.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Something moves every 1 to 2 seconds. Small moves in between, so the objects never look like a picture.

## Captions
None. A small black label with a white line names what just happened.

## Sound
A soft thud when something lands. A hard one when a card bounces off. Ticks on the domino move. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No flat graphics on top of the person. No object in front of the face. No object without a shadow.

## The skin (swap it for the brand)
Fonts: Inter Bold. Objects 69 px, labels 66 px, the main object 81 px.
Colours: Card grey #E9E6DF, Yellow #FFCF4A, Red #E0574A, Near black #0D0F12.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
