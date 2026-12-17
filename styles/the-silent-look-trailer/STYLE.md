# The Silent Look Trailer
A few words, one huge red word, then the camera creeps in on a silent face.

Footage: Podcast or interview. Two people talk to each other.
Fits: Podcasts and interviews with sharp opinions.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
The silence is the edit. After each hit of words there is a shot with no words, where the camera moves in on the look.

## Order of shots
Guest with words, host silent, guest with words, host with words, guest silent. Hard cuts.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | a shot with words | The picture grows from 100% to 104% | 2 to 3 s | none |
| 2 | each small phrase | It appears on the word | 0 | hard |
| 3 | the red word | It goes from 110% to 100%, from its left edge | 0.18 | power3.out |
| 4 | the silent look | No words. The picture grows from 104% to 116% | 1.2 to 1.6 | none |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
The words, people and numbers in the sample are made up.
Add black bars top and bottom. Put the person on one side and the words on the other. Say one line with one huge red word. Cut to the listener with no words and push in three times faster than before. Then land the second line. End on the guest's face, with no words, still moving in.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
2 to 3 seconds for a line. 1.2 to 1.6 seconds for a silent look.

## Captions
1 to 4 words at a time beside the face. Only the word that matters is red.

## Sound
Clean voices over a low drone that slowly rises. One hit on each red word. 

## Never
No words on the silent shots. Not more than one red word in a line. Do not cut the look short.

## The skin (swap it for the brand)
Fonts: Inter Bold 75 px for the small words. Instrument Serif Italic and League Gothic, both 354 px, for the red word.
Colours: Red #F0281E, White #FFFFFF, Black bars #000000.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
