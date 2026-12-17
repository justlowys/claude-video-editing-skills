# Windows Stack Behind You
Every point opens a new window behind your head and pushes the last one back.

Footage: Talking head. One person talks to the camera. Also works for: Screen demo.
Fits: Software, AI tools, tutorials, showing an app.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

## The one rule
The windows are a stack in space. The new one tips up from behind the head, and the old ones step back, smaller and darker. Nothing closes.

## Order of shots
One shot of the room all the time. The speaker stands in the lower half, and the windows fill the upper half.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | each new point | A window comes up 240 px from behind the head, tipped back 34 degrees, from 84% to 100% | 0.42 | back.out(1.2) |
| 2 | the same moment | The window before it moves up 75 to 93 px, shrinks to 90% and goes darker (62%). The one before that goes to 80% and 40% | 0.34 | power3.out |
| 3 | "backwards" | The red blocks slide to the other end of the week, one every 0.03 s | 0.46 | power3.inOut |
| 4 | "on Friday" | The red blocks fade to 16%. One blue block falls 195 px onto Friday and bounces | 0.4 | bounce.out |
| 5 | "big thing" | One row grows from 75 to 264 px high, and its words from 39 to 96 px. The other rows are pushed out, one to each side | 0.36 and 0.3 | back.out(1.4), power2.in |
| 6 | "mornings" | A notice flies in from the right and hits the window. The window moves 12 px. The notice goes grey, shrinks to 70% and sinks. Then a second one | 0.26 in, 0.24 out | power3.out, power2.in |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Cut the speaker out, so the windows can stand behind the head. First window: a week of red blocks. "Backwards": the blocks slide to the other end of the week. "On Friday": they fade, and one blue block drops on Friday. Second window: one row grows and squeezes the others out. Third window: "Do not disturb". Notices fly in, hit it, go grey and sink.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new window on every sentence. Something moves inside the front one on every phrase.

## Captions
1 to 3 words at a time on the chest.

## Sound
A pop when a window opens. A thud when a row grows. A beep and a click for each notice. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No window in front of the face. No tiny real screenshots. Redraw the app with a few large words.

## The skin (swap it for the brand)
Fonts: Inter SemiBold. Captions 87 px, the main row 96 px.
Colours: White #FFFFFF, Blue #2F6FED, Red #E0574A, Slate #2A3038.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
