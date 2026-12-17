# Split Screen
You talk in the bottom half, and the top half answers every line with a move.

Footage: Talking head. One person talks to the camera.
Fits: Explaining numbers, tips and steps.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
The top half is a small stage with simple shapes. Each phrase makes the shapes do something to each other: swap, eat, push.

## Order of shots
The split stays all the time. The top half changes scene on each sentence with a hard cut. The speaker's shot changes at the same time.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | "plan their week" | Five bars grow from the bottom, one every 0.07 s, 450 px down to 105 px | 0.4 | back.out(1.3) |
| 2 | "backwards" | The bars slide past each other and swap ends. The busy day is now last | 0.5 | power3.inOut |
| 3 | "on Friday" | Four bars sink to 30%. The last one shoots up to 125% and turns orange. The stage shakes 9 px | 0.4 | back.out(1.5) |
| 4 | "pick one" | An orange dot jumps to each small grey dot and eats it, one every 0.17 s. It grows after each bite | 0.16 and 0.08 | power2.inOut |
| 5 | "big thing" | The dot goes to the middle, swells to 534 px across, and a "1" pops up inside it. It keeps growing slowly | 0.34, then 0.85 | back.out(1.7), sine.inOut |
| 6 | "guard your" | An orange block labelled "Morning" drops in from above. "Everything else" is squashed into the lower half. The stage shakes 12 px | 0.28 and 0.16 | power3.in, power4.out |
| 7 | after "mornings" | The grey block pushes up 33 px, and the orange one slams it back down | 0.16, then 0.1 | power2.out, power4.in |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Split the frame in half, with the speaker below. The top half has plain shapes and one strong colour. "Plan their week": five bars grow, tall to short. "Backwards": the bars swap ends. "On Friday": the last bar shoots up in orange. "One big thing": one dot goes round, eats the small dots and grows with each bite. "Guard your mornings": an orange block drops in and pushes everything else down.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Something happens on the stage on every phrase, and between phrases too.

## Captions
One dark box on the line between the two halves. The key phrase only, from 125% to 100% in 0.13 s.

## Sound
A light pop on each bite. A thud when the bar shoots up and when the block lands. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No chart that only sits there. Not more than one strong colour. Keep the whole head inside the lower half.

## The skin (swap it for the brand)
Fonts: Inter Bold. Captions 78 px, the heading number 144 px.
Colours: Cream #F2EFE8, Orange #E2552D, Ink #17181B, Sand #D8D3C7.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
