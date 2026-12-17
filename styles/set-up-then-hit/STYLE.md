# Set Up, Then Hit
A thin quiet line sets it up. A heavy word hits, and does what it says.

Footage: Talking head. One person talks to the camera. Also works for: Podcast or interview.
Fits: Coaches, experts, most talking Reels.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
Every sentence is a set-up and a hit. The set-up is soft and wipes on. The hit slams, the camera steps in, and the word acts out its meaning.

## Order of shots
Face in three steps, light card, face in two steps, dark card. The cards slide up from below in 0.2 s.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the quiet line | It is uncovered from left to right | 0.35 to 0.6 | none |
| 2 | the hit word | It goes from 135 to 170% down to 100%, on the word | 0.13 | power4.out |
| 3 | each hit | The same shot cuts one step closer: 102, 110, 120% | 0 (a cut) | none |
| 4 | "backwards" | The word comes in one letter at a time, last letter first, one every 0.045 s. Each runs in 225 px from the left | 0.2 each | power3.out |
| 5 | a new card | It slides up from below like a shutter | 0.2 | power3.out |
| 6 | "Friday" | "Monday" has a red line through it. "Friday" slams in and knocks it up to half size and 45% strength. A green line is drawn under "Friday" | 0.16 and 0.3 | power4.out, power2.inOut |
| 7 | "one big thing" | "Ten Things" is struck out, tilts 9 degrees and falls 840 px. The big word lands in its place | 0.14, 0.2, 0.13 | power2.in, power4.out |
| 8 | "mornings" | The word slams and the card shakes 15 px. A green line draws a wall round it, and the word pulls in to 94% | 0.13, 0.6, 0.2 | power4.out, power2.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Put a thin italic line low on the chest, then slam the key word under it. Step the camera closer on each hit. "Backwards" arrives with its last letter first. A clean card slides up: "Monday" lands, gets struck out, and "Friday" knocks it up out of the way. "Ten Things" is struck out and falls, and "Big Thing" lands. A dark card shuts over you, and a green line builds a wall round "Mornings".

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
One set-up and one hit about every second.

## Captions
The set-up and the hit are the captions. 1 to 3 words each.

## Sound
A light tick on the quiet line. A hit on the heavy word. A pen scratch on each drawn line. Paper on each card. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Not two heavy words at once. No hit without a set-up. No words on the mouth.

## The skin (swap it for the brand)
Fonts: Playfair Display Italic 90 px with Inter ExtraBold 156 px. The hit on a plain card 210 to 285 px.
Colours: Paper #F3F1EC, Ink #15161A, Red #E0483E, Green #1F9D5C.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
