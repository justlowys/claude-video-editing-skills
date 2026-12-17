# Follow The Ball
One glowing ball runs through the whole video and becomes everything you talk about.

Footage: No face. Only a voice. The pictures or drawings do the work.
Fits: Feelings, ups and downs, introducing an idea.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** No speaker clip shows in this style. The `--footage` clip only gives the voice.

## The one rule
The viewer follows one thing from start to end. At each new idea the ball turns into the next object. It never just appears.

## Order of shots
No face in the sample. Three scenes joined by the ball: it leaves one scene and enters the next in the same movement.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the start | The ball rolls down the line, slow at the top, fast in the middle. The camera follows at 140% | 1.45 | slow, fast, slow |
| 2 | each low or high point | The ball reaches it on the word. Two glowing words go from a 21 px blur to sharp | 0.3 | power2.out |
| 3 | "on Friday" | The camera pulls back from 132% to 100%, and you see the whole line | 0.85 | power2.inOut |
| 4 | "pick" | The ball falls into a search bar. The bar drops 14 px and comes back. The ball is squeezed into the cursor, 8 x 78 px | 0.26, then 0.1 | power2.in, power3.out |
| 5 | "one big thing" | The cursor types the question, one letter every 0.036 s | 1.1 | steps |
| 6 | the end of the question | The text is deleted very fast, one letter every 0.01 s. The cursor swells back into the ball and falls out of the frame | 0.3, 0.12, 0.26 | back.out(2), power2.in |
| 7 | "your mornings" | The ball rises behind a line as the sun, and an amber light comes up | 0.6 | power3.out |
| 8 | "mornings" | Seven rays snap out from it, left to right, one every 0.05 s, then they pulse by 8% | 0.16 each | power2.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
On a black page with a faint grid, a yellow ball rolls along a white line that goes down and up with the mood of the sentence. The camera follows it close, and each low or high point gets two glowing words. The ball drops into a search bar and is squeezed into the typing cursor. It types the question, wipes it, swells back into a ball and falls. Then it comes up over a line as the sun.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
The ball never stops. A new place on every phrase.

## Captions
None. Two glowing words at each point of the line.

## Sound
A light tick at each word. A thud when the ball drops into the bar. Keys while it types. A bell when the sun is up. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Never two glowing things at once. No cut that loses the ball. Not more than one colour besides white.

## The skin (swap it for the brand)
Fonts: Inter ExtraBold, slanted, capitals 87 px. Inter SemiBold 69 px.
Colours: Black #070707, White #FFFFFF, Yellow ball #F7D94A, Amber glow #B8691A. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=9:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
