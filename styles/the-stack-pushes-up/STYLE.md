# The Stack Pushes Up
Every new line comes in at the bottom and shoves the whole stack up.

Footage: Daily life. Clips from your day: places, hands, walking. Also works for: No face.
Fits: Mindset, stories, lines people want to save.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
The words are one moving stack. A new line pushes everything above it by exactly its own height, then stops dead. Each new phrase gets a new shot.

## Order of shots
Walk, the same walk in reverse, hands, desk, face for "one big thing" in two steps, then two life shots. Hard cuts on the phrase.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | each new line | The whole stack moves up by 132 px, or 195 px for a key line, and stops hard | 0.17 | power4.out |
| 2 | a key line | It also grows from 72% to 100% from its bottom edge | 0.2 | back.out(1.6) |
| 3 | the line before it | It fades to 62% | 0.2 | none |
| 4 | "backwards" | The shot under it runs in reverse | 0.8 | none |
| 5 | "one big thing" | Cut to the face, then one step closer (120%) on "big" | 0 (a cut) | none |
| 6 | the last line | The whole stack grows slowly to 105% | 1.6 | none |
| 7 | each shot | The picture grows by 6 to 8% | the whole shot | none |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Run life shots full frame, one per phrase. Put the first line low in the frame. Each new line enters under it and shoves the stack up in 4 frames. Lines already said fade to 62%, and the top of the stack fades away. Key lines are larger, in cream. For "backwards", play the walking shot in reverse.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new line every 0.4 to 1.2 seconds. A new shot every 0.5 to 1.7 seconds.

## Captions
The stack is the caption. 2 to 4 words in a line, every word said.

## Sound
A light tick on a normal line. A thud on a key line. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No lines that fade in or slide sideways. Not more than 3 or 4 lines in view. No stack over the face, so clip it lower on face shots.

## The skin (swap it for the brand)
Fonts: Inter ExtraBold, small letters. 126 px, key lines 192 px.
Colours: White #FFFFFF, Cream #FFE9B8, Darkened life shots. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=7:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
