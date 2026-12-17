# Show Every Line
Every line gets acted out on screen, and the camera never stops moving.
Footage: Talking head. One person talks to the camera. Also works for: Screen demo.
Made for YouTube, 16:9. Sizes below are for 1920 x 1080. `example.html` is the same style as a tall Reel, and it runs: `python "$KIT/motion/render_edit.py" example.html --footage <your clip> --out out/test-v01.mp4`. `example.mp4` shows the result. `scan.json` holds the numbers of the wide version.

## The one rule
For each line, ask: "What would it look like if this happened?" Build that. If a graphic only repeats the words, cut it.

## Order of shots
Speaker, page, speaker, screen, page, page with the speaker in a round window. Hard cuts only. A cut lands on the start of a sentence, or in the pause before it.
- First 30 seconds: a new picture about every 2 seconds. After that, every 2 to 5 seconds.
- Speaker shots are clean: no text. Full hair shows, with clear space above it. Push in 2 to 3% over the shot, straight line, no easing.

## The moves
Every move starts on a spoken word. Start it 2 frames early, so it is readable as the word is heard.

| # | Move | Set off by | Start state | End state | Seconds | Easing |
|---|---|---|---|---|---|---|
| 1 | Page opens close up | the cut | zoomed to 235% on the headline | 100% | 0.85 | very fast, then long slow stop (expo out) |
| 2 | Page keeps drifting | end of move 1 | 100% | 95%, or 104% on the next page | until the cut | straight line |
| 3 | Handwritten first line | first word | covered from the right | fully uncovered, left to right | 0.5 | straight line |
| 4 | Pill grows | the word that starts the key phrase | a small blob, 16% of the width, half size | full pill | 0.55 | fast then slow (power3 out) |
| 5 | Words in the pill | each word as it is said | 70 px to the left, invisible | in place | 0.28 each | power3 out |
| 6 | Headline words | each word as it is said | invisible, soft (9 px blur), 15 px low | sharp, in place | 0.24 each, start 0.1 early so the next word is already faint | power2 out |
| 7 | Cards or pictures arrive | just before the phrase | 225 px low, or 630 px right and 225 px low, invisible | in place | 0.38 to 0.5, one every 0.06 (cards) or 0.13 (pictures) | small overshoot for cards, power3 out for pictures |
| 8 | Headline makes room | pictures start to come in | middle of the page | top of the page | 0.62 | slow, fast, slow (power3 in-out) |
| 9 | Box grows from a line | the named thing | a thin line at the left edge | full box | 0.22 to 0.26, then its words wipe in for 0.3, starting 0.08 later | power3 out, words in a straight line |
| 10 | Screen zoom before the click | first word about that part | whole screen | 210% on the part you name, then creep to 220% | 0.5 | power3 in-out |
| 11 | Mouse click | 0.02 to 0.04 before the box grows | mouse at 100% | 82% and back | 0.06 down, 0.06 up | none |

Real clips play inside the picture frames at full speed (`data-video`). They never freeze.
Something new moves every quarter to half a second inside a page.

## Worked lines (our sample)
Line: "Most people plan their week backwards, so I plan mine on Friday. Pick one big thing. Guard your mornings."
- "backwards" (1.74 s): five day cards, Mon to Fri, swap order in 0.5 s. Left cards arc 95 px up, right cards arc 95 px down, Wednesday stays. They now read Fri to Mon. The line did what it said.
- "on Friday" (3.86 s): cut to a calendar. Zoom to Friday in 0.5 s while the mouse travels there in 0.4 s. Click at 4.24 s. At 4.28 s the box "Plan next week" grows in.
- "one big thing" (4.86 to 5.76 s): three pictures slide in. On "thing" the outer two move 70 px out, shrink to 84% and fade to 28% in 0.36 s. The middle one grows to 120% in 0.42 s with a small overshoot. A box "THIS ONE" grows on it at 5.94 s.
- "Guard your mornings" (6.92 s): open at 134% on Monday, pull back to 100% in 1.15 s. Five "Blocked" boxes grow, one every 0.13 s. At 7.98 s a card "Call?" falls in, hits them, bounces off 0.5 s later and lands below. The boxes shake 18 px for 0.3 s.

## Look (a skin: swap it for the brand)
One pale page with a soft darker edge, one strong colour, one clean bold font. Sample: page #F4F7F2 to #D6E0D6, green #176B4D, text #131C17. Inter Medium 138 px, key words ExtraBold Italic in the strong colour. Caveat Bold 138 px for handwriting. Pill 1164 x 186 px, words 102 px.
Round speaker window: 375 px wide, 10 px white ring, bottom left, hair inside the circle.

## Sound
Voice in front. A quiet slow beat under it, about 18 dB lower. Tick (under 0.05 s) when a box lands. Click on each mouse press. One low knock when something hits. The sample also has soft air sounds on page changes. Leave them out if the brand does not want them.

## Once per video
Before 0:30, show one card with the whole plan in numbered boxes. The short sample does not show this.

## Check before you show it
1. Take frames 0.15 seconds apart. No graphic may stand still for more than half a second.
2. Cover the words. Can you still tell what each line means from the movement?
3. Full hair in every shot and in the round window. No text on the face.
4. No real names, numbers or screens that are made up.

Tested: the wide version was approved, and the tall version was built with this plugin's code only.
