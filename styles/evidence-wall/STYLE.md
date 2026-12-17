# Evidence Wall
The proof hangs on one long wall, and the camera follows the red string from piece to piece.

Footage: Talking head. One person talks to the camera. Also works for: No face.
Fits: Case studies, news, claims that need proof.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

## The one rule
It is one wall, and everything on it is connected. The camera never cuts. It travels along the string to the next piece and creeps in on it. At the end it pulls back and you see how it all fits.

## Order of shots
One camera move over the wall, with no cuts. The speaker stands in front, in the lower half.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the start | The camera goes from 125% to 100% on the first piece, then creeps to 108% | 0.5, then 1.9 | power3.out, none |
| 2 | each new sentence | The string draws itself to the next piece, and the camera travels with it | 0.52 and 0.56, starts 0.1 early | power2.inOut, power3.inOut |
| 3 | the string arrives | The piece swings on its pin: 5 degrees one way, 3 back, then rest | 0.9 | sine.inOut |
| 4 | "backwards" | A red stamp, "TOO LATE", slams on the photo from 210% to 100% | 0.13 | power4.out |
| 5 | "on Friday" | A red ring is drawn round one column of the calendar | 0.45 | power2.inOut |
| 6 | "big thing" | A yellow note slaps on from 180% to 100% | 0.13 | power4.out |
| 7 | "mornings" | A red ring goes round the phone in the last photo | 0.45 | power2.inOut |
| 8 | the last second | The camera pulls back to 40%, and you see the whole wall | 0.95 | power3.inOut |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Hang photos, a calendar page and notes on a dark wall, joined with pins and red string. Cut the speaker out below. On each sentence the string draws itself to the next piece and the camera goes with it. The piece swings on its pin. Mark each one by hand: a stamp, a red ring, a yellow note. Finish on the whole wall.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
A new piece on every sentence, a mark on every key word. The camera creeps when nothing else moves.

## Captions
1 to 3 words at a time, low on the chest.

## Sound
A low thud when the camera arrives. A pen scratch for each ring and string. A hard hit on the stamp. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
No made-up proof. Use the client's real photos, dates and papers. No cuts between pieces.

## The skin (swap it for the brand)
Fonts: Inter Bold. Captions 84 px. Caveat Bold for notes. The stamp is Inter ExtraBold 111 px.
Colours: Dark brown #15110D, Warm lamp #4A3018, Red string #E23B24, Paper #F5F1E6, Yellow note #FFD93B.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
