# Glow Word Behind You
One glowing word burns behind your head while small words cut fast in front.

Footage: Talking head. One person talks to the camera.
Fits: Creative work, editors, makers, calm confident brands.
Made for Reels, TikTok and Shorts, 9:16. Sizes are for 1080 x 1920.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**First cut the speaker out.** This style needs the speaker without the background: `npx hyperframes@0.8.214 remove-background <your clip> -o assets/speaker-cut.webm`. Look at the hair on a few frames before you go on.

**The other clips.** The files in `assets/` are samples. Replace them with the user's own, and change `data-media-start`, `data-start` and `data-duration` in `example.html`.

## The one rule
The slow thing is behind, the fast thing is in front. The glow word is a lamp: it can flicker and die. The small words lock together from two sides.

## Order of shots
Face with the glow word, two life shots, a card (0.2 s), face with a new glow word, the picture wall (0.4 s), a life shot. The dive joins the last two.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | the start | The glow word goes from a 30 px blur to sharp, behind the head | 0.35 | none |
| 2 | each small phrase | The serif half slides in 225 px from the left, the bold half 225 px from the right. They stop dead | 0.18 | power4.out |
| 3 | "backwards" | The glow flickers six times in 0.4 s (100, 25, 90, 10, 70, 15%) and stays at 12% | 0.4 | steps |
| 4 | "backwards" | The word in front starts mirrored and turns the right way | 0.24 | power3.inOut |
| 5 | "pick" | A plain card with "No. 1", then back to the face | 0.2 | hard |
| 6 | "one" | A new glow word comes on from a 36 px blur and grows to 112% | 0.3, then 1.4 | none |
| 7 | the end of the sentence | Nine pictures slide in: two columns from above or below, the middle one the other way | 0.2 | power3.out |
| 8 | 0.16 s later | The camera dives into the middle picture, 306%, and it becomes the next full shot | 0.24 | power3.in |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
Cut the speaker out and put one huge glowing word behind the head. In front, each phrase is a thin slanted serif and a bold word that slide in from opposite sides and lock. "Backwards": the glow stutters like a bad lamp and dies, and the word comes in mirrored and turns. Flash a plain card with "No. 1". A wall of nine pictures slides in, and the camera dives into the middle one. That picture is the next shot.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
Small words change every 0.5 to 1 second. The glow word stays for 2 seconds.

## Captions
1 to 3 words in two fonts. They are the caption.

## Sound
A low note when a glow word comes on. A short buzz on the flicker. Shutter clicks on the card and the picture wall. `sounds.json` holds every sound of the sample as [name, second, volume]. Mix it: `python "$KIT/sounds/mix.py" <your clip> sounds.json out.wav`, then give `out.wav` to `--audio`.

## Never
Not two glow words at once. Do not let a hand or the head hide the whole glow word. No glow on the small words.

## The skin (swap it for the brand)
Fonts: Inter Bold 354 to 450 px with a glow. Instrument Serif Italic 255 px with Inter Bold 144 px.
Colours: Glow #FFFBE6, Warm light #FFDF8A, White #FFFFFF, Card #F3F1EA. A little film grain sits on the sample: add it last with the ffmpeg filter `noise=alls=7:allf=t`.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
