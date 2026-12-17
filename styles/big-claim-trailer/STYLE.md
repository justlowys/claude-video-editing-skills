# Big Claim Trailer
The boldest question and answer, cut like a trailer. Then a card with the guest's name, and the talk starts.

Footage: Podcast or interview. Two people talk to each other.
Fits: Podcasts and interviews with a strong guest story.
Made for YouTube, 16:9. Sizes are for 1920 x 1080.

## Run it
`example.html` is this style, working. `example.mp4` shows the result. `scan.json` holds its numbers.
1. Copy this folder to `work/`. Change the four settings at the top of the script in `example.html`: the second each word starts, the second each sentence starts, where the face and the hair are, and the size of the clip.
2. Change the words, then run `python "$KIT/motion/render_edit.py" work/example.html --footage <your clip> --out out/test-v01.mp4`.

**The clips.** This style is cut from several clips. Replace the files in `assets/` with the user's own, and change `data-media-start` (where it starts in that clip), `data-start` and `data-duration` in `example.html`. The `--footage` clip only gives the voice.

## The one rule
Stay on a face for one full line. One small line sets it up, one huge word lands it. Old words blur out as new ones land.

## Order of shots
Host asks, guest answers, the listener's face, the name card, black (0.35 s), the wide shot of both. Hard cuts on the end of each line.

## The moves
Every move starts on a spoken word, 2 frames early, so it is readable as the word is heard.

| # | Set off by | What happens | Seconds | Easing |
|---|---|---|---|---|
| 1 | each shot | The picture grows from 100% to 103 or 105% | the whole shot | none |
| 2 | each small line | It appears on the word, beside the face | 0 | hard |
| 3 | each huge word | It goes from 112% to 100% on the word | 0.16 | power3.out |
| 4 | the next line | The old words blur by 14 px, rise 39 px and fade | 0.3 | power2.in |
| 5 | the guest is introduced | Cut to the name card. The name goes from 110% to 100%, an old printed text slides 150 px behind it, and a falling line draws itself | 1.5, 1.8 and 1.2 | power2.out, none, power2.inOut |
| 6 | on the card | The whole card jumps sideways by 21 to 27 px for two frames, twice. A thin black line jumps to a new height six times | 0.08 each | steps |
| 7 | the end | Black, with no sound, then the wide shot | 0.35 | hard |

Easing names are GSAP names: "out" is fast then slow, "in" is slow then fast, "inOut" is slow, fast, slow. "back" goes a little too far and settles. "none" is a steady speed. "hard" is an instant change. "steps" is frame by frame.

## Worked line (our sample)
The words, people and numbers in the sample are made up.
Take some colour out of the footage and darken the empty side for the words. Give each person their own word colour. One small line, then one huge word that lands a little too big and settles. Cut to the listener. Then a name card that looks like an old printed page that jumps and flickers. Go to black, then open on the wide shot.

On another line, keep the rule and the kind of move. Ask what this line would look like if it happened, and let the same move act that out.

## Pace
1.5 to 3 seconds on each face. 1.8 seconds on the card.

## Captions
One small line and one huge word beside the face. None once the talk starts.

## Sound
Clean voices over a low drone. One deep hit on each huge word. Short silence before the talk. 

## Never
Do not give the whole answer away. Not more than two sizes of words on screen. Use only lines the guest really said.

## The skin (swap it for the brand)
Fonts: Inter SemiBold 75 px for the small words. Montserrat Black 150 px and League Gothic 246 px for the big ones.
Colours: Yellow #F7CF5F, White #FFFFFF, Coral #E8635C, Old paper #B9A481.
The skin can change. The moves cannot.

## Check before you show it
1. Take frames 0.15 seconds apart. Does each move start on its word?
2. Cover the words. Can you still tell what the line means from the movement?
3. Full hair in every shot and window, with clear space above it. Nothing on the eyes, nose or mouth.
4. No made-up names, numbers or screens.
