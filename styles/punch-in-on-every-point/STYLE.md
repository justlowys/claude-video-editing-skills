# Punch In On Every Point
The shot jumps closer on every stressed word, and each word box shoves the last one up.

Footage: Talking head. One person talks to the camera.
Fits: Strong opinions, news, business commentary.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

## The one rule
Every stressed word is a hit. The camera jumps one step closer with no movement between steps, and the box lands on the same frame.

## Order of shots
Face in four jumps, face wide, switch page, face in two jumps, freeze frame on yellow, face in three jumps. All hard cuts.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | each stressed word | The same shot cuts to the next size up: 100, 110, 120, 136%. Each step creeps 1.2% closer until the next | 0 (a cut) | none |
| 2 | each phrase | A box goes from 150% to 100% on the word. The box above moves up 156 px in the same moment | 0.13 and 0.12 | power4.out |
| 3 | "backwards" | The yellow box lands mirrored at 170%, shakes the frame 18 px, then flips the right way round | 0.13, then 0.2 starting 0.3 later | power4.out, power3.inOut |
| 4 | "on Friday" | A knob moves a little, goes back, then slams across the switch. The page jumps to 132% and shakes 24 px | 0.16, 0.2, then 0.13 | power4.in on the slam |
| 5 | "big thing" | The video freezes. The person is cut out in black and white on plain yellow, and grows 8%. Two boxes slam in at 140 and 190% | 0.58 | none |
| 6 | "guard your" and "mornings" | One box flies in from the left edge, one from the right. They meet with a 21 px shake | 0.16 and 0.15 | power4.out |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Take most colour out of the footage. Cut the same shot into steps: 100%, 110%, 120%, 136%, one step per stressed word, then back to wide. A black box lands on each phrase and pushes the last box up. The key word is larger, in yellow, and shakes the frame. "On Friday": a big switch slams from Monday to Friday. "Big thing": the shot freezes and the room turns yellow. Last line: two boxes shut like doors.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Something hits every 0.4 to 0.8 seconds. Nothing eases between hits.

## Captions
Only key phrases, in stacked boxes. One yellow box per sentence.

## Sound
One hard hit on each box and each jump. A shutter on the freeze. A drum beat under it. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No smooth zooms. Not more than one yellow box on screen. No box on the mouth, so keep the steps below 140%.

## The skin (swap it for the brand)
Fonts: Montserrat ExtraBold, capitals. Boxes 114 px, the key box 156 px.
Colours: Yellow #FFD400, Black #0A0A0A, Off white #E8E6E1, The footage nearly grey. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=5:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
