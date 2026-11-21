# Scene templates

Twenty vertical motion-graphic scenes (1080x1920, 30 fps). You put your own words, colours and fonts into one, run one command, and get an MP4.
The scenes are HTML and GSAP, rendered to video with [HyperFrames](https://www.npmjs.com/package/hyperframes).

![All 20 templates, T01 top left to T20 bottom right](overview.png)

Each template is a short talking-head moment. Your speaker shows with a caption. Then the picture hard-cuts to a full graphic on a spoken word.
You can run every template with no footage at all. It then sits on a plain background in your theme.

## What you need

- Python 3.9 or newer (standard library only for `build.py`)
- `ffmpeg` and `ffprobe` on your PATH
- Node.js with `npx`. HyperFrames is fetched by `npx` and pinned to version 0.8.214 in `build.py`.
- An internet connection on the opening build. It downloads GSAP 3.14.2 from jsDelivr once and caches it in `.cache/`.
- Only for `check_layout.py`: `pip install playwright`, plus Chrome (see "Check the layout").

## Quick start

```bash
cd templates

# 1. No footage: a template on the plain theme background
python build.py T03 --out out/T03.mp4

# 2. On your own talking-head clip
python build.py T03 --footage my-clip.mp4 --out out/T03.mp4

# 3. Your words, your timing, a theme, a soft pop on each scene entrance
python build.py T03 --footage my-clip.mp4 --start 12.4 --words words.json --fields fields.json \
  --theme light --pop my-soft-pop.wav --out out/T03.mp4

python build.py --list        # every template with its fields
python build.py T03 --no-render   # write the HyperFrames project only (.build/T03)
```

Any clip size works. It is scaled to fill 1080x1920 and centre-cropped, and the voice is taken from it.

## Pick a template

| ID | Technique | Use it when | Fields (the words you change) |
|---|---|---|---|
| T01 | Italic lead-in and a flip-in hero word, corner brackets, drawn underline | The turn of an argument: "Here is the idea" | `cap_lead` `cap_big` `scene_lead` `scene_h1` `scene_h2` |
| T02 | Word swap: one line blurs up and out, the next rises in | You contrast what most people do with what you do | `cap_lead` `cap_big` `cap_small` `a_hero` `a_sup` `b_lead` `b_hero` |
| T03 | Number counter tile that counts up to your figure | You say a number and want it to land | `cap_lead` `cap_big` `cap_small` `tile_label` `tile_value` `bot` `tile_tag` |
| T04 | Before and after split screen, old word struck through | A clear before and after in one line | `cap_lead` `cap_big` `cap_small` `top_lead` `top_hero` `bot_lead` `bot_hero` |
| T05 | Timeline with three steps joined by a drawn line | A process in three steps | `cap_big` `cap_small` `i1_t1` `i1_t2` `i2_t1` `i2_t2` `i3_t1` `i3_t2` |
| T06 | Checklist card, a green tick lands on each item | A list of three things the viewer needs | `cap_lead` `cap_big` `card_head` `it1_t1` `it2_t1` `it2_t2` `it3_t1` `it3_t2` |
| T07 | Chart with two curves drawing in, one gap marked | Something takes longer than people expect | `cap_lead` `cap_big` `pill` `cap2` `hd` `ft_lead` `ft_hero` |
| T08 | Glass quote card over the blurred speaker | A line you want to quote | `cap_lead` `cap_big` `pill` `q_lead` `q_h1` `q_h2` |
| T09 | Phone with a generic chat: messages, typing dots, a reply | A late-night search or a message exchange | `cap_big` `cap_small` `chat_name` `msg` `chat_tag` |
| T10 | Wall of four icon tiles dropping in | Four options or four areas | `cap_lead` `cap_big` `cap_small` `pill` `hd` `t1` `t2` `t3` `t4` |
| T11 | Cut-out speaker over a colour wash, three pills joined by lines | Two causes lead to one result | `p1` `p2` `p3` `cap` |
| T12 | Document with rows that tick off one by one, then a badge | Something is done and kept in order | `cap_big` `cap_small` `doc_lead` `doc_hero` `pl` |
| T13 | Two comparison cards with an "Or" between | An either-or question | `cap_lead` `cap_big` `cap_small` `hd_lead` `hd_hero` `card_a` `or` `card_b_sup` `card_b` |
| T14 | Calendar of 30 dots filling in, last one ringed | Something that repeats on a schedule | `cap_lead` `cap_big` `cap_small` `hd_lead` `hd_hero` `cal_title` |
| T15 | Giant word behind the speaker's head (cut-out) | One word that must hit hard | `c1_lead` `c1_big` `c2_small` `c2_big` `g1` `g2` `c3_small` `c3_big` |
| T16 | Glass frame under the chin with corner brackets | A closing promise while the speaker stays on screen | `cap_lead` `cap_big` `gf_lead1` `gf_h1` `gf_lead2` `gf_h2` |
| T17 | Node diagram: two goals joined to the speaker in a circle | Two things happen at the same time | `cap_lead` `cap_big` `cap_small` `na_t1` `na_t2` `nb_t1` `nb_t2` `ft_lead` `ft_hero` |
| T18 | Document with a red stamp, then back to the speaker | Something is final or closed | `c1_lead` `doc_hero` `stamp` `c2_small1` `c2_big` `c2_small2` `c3_small` `c3_big` |
| T19 | Progress bar that fills, then a red part marked, with line items | Part of a total is already spoken for | `cap_lead` `cap_big` `cap_small` `hd_lead` `hd_hero` `ow` `d1` `d2` `d3` |
| T20 | Your own B-roll with a label pill and a three-line title | You have a clip to show while you talk | `cap_big` `cap_small` `qp` `bt_lead` `bt_hero` `bt_sup` (plus `--broll clip.mp4`) |

T11 and T15 use a cut-out of your speaker. With footage, `build.py` runs `hyperframes remove-background` on it (it downloads a model on its initial run).
Without footage, or if the cut-out fails, the colour wash and the text still render, without a person.
Use T11 and T15 for paid ads only. On organic content the rules in `video-edit-rules` say no cut-outs over a new background.

## Change the words

Three ways, from easiest to most hands-on.

1. **`--fields fields.json`.** A flat JSON file with only the fields you change. Keys must match the template.

   ```json
   { "tile_label": "Monthly Revenue", "tile_value": "$48,500", "bot": "And Climbing" }
   ```

   `build.py` stops with a list of valid names if a key is wrong. All text is Title Case. Keep a line about as long as the placeholder, or it may leave the safe area (see below).
2. **The SPEC block** at the top of `scenes/Txx.html` holds the default `fields`. Edit it to make your own default.
3. **The scene HTML and CSS** below the SPEC block, if you want to change layout.

Fields marked in the SPEC `spoken` list are words you say. Each of their words pops on its own cue. Fields such as `tile_tag`, `card_head`, `doc_lead` and `chat_tag` are labels that are not spoken.

## Timing: with and without a word list

Without `--words`, every template uses its own timing from the SPEC `timing` block (seconds from the start). That works with no footage, or when you just want the look.

With `--words words.json`, each spoken field starts on the matching word of your clip, so graphics land on the sound.

```json
[ { "word": "Look", "start": 0.30, "end": 0.55 },
  { "word": "At",   "start": 0.62, "end": 0.80 } ]
```

- Times are seconds in your footage file. `build.py` subtracts `--start`.
- Accepted shapes: a list, `{ "words": [...] }`, or Whisper style `{ "segments": [ { "words": [...] } ] }`. The word text can be called `word`, `w` or `text`. The start can be `start`, `on` or `t`.
- Say the words in the order of the SPEC `spoken` list. A field starts on word number (all words in earlier fields). So if you write a longer line, later fields shift to match. If you say different words from the ones on screen, change the fields to match.
- If you do not pass `--duration`, the scene ends 0.6 s after the last word it needs.

Graphics land 2 frames before the sound. Scenes cut on the spoken word, never on a pause.

## Themes

`kit/theme.css` holds every colour as a token. Nothing else in the kit holds a colour.

| Theme | Look |
|---|---|
| `charcoal` (default) | Dark charcoal scenes, off-white text, one violet accent |
| `light` | Warm off-white scenes with dark text and a blue accent |
| `bold` | Pure black scenes with one loud yellow accent |

```bash
python build.py T05 --theme light
```

Make your own: copy a `[data-theme="..."]` block in `kit/theme.css`, rename it, change the values, then pass `--theme yourname`. You only need to list the tokens that differ from the default.

Main tokens: `--sky` is the accent (numbers, time, links). `--red` marks a problem or cost, `--green` marks the fix or result. `--on-sky` is the text colour on an accent fill. `--scene-bg` and `--scene-light` are the two full-screen backgrounds. `--plain-bg` is the stand-in for footage. `--paper` and `--ink` are cards and the text on them. The name `--navy` stays for "the base dark" even when the colour is not navy.

Fonts: change the two `@font-face` lines at the top of `kit/kit.css` and drop the files into `kit/fonts/`. Copy the two filenames in `build.py` too (search for `Inter.ttf`).

## Fonts and licences

- **Inter** (`kit/fonts/Inter.ttf`) for all bold text. SIL Open Font License 1.1, copyright The Inter Project Authors. Licence: `kit/fonts/OFL-Inter.txt`.
- **Playfair Display Italic** (`kit/fonts/PlayfairDisplay-Italic.ttf`) for the italic serif lead-ins. SIL Open Font License 1.1, copyright The Playfair Display Project Authors. Licence: `kit/fonts/OFL-PlayfairDisplay.txt`. Both licences were read from the font files' own name tables.
- **GSAP 3.14.2** is not copied into this repo. `build.py` downloads it from `https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js` into `.cache/` and copies it into each build. GSAP is under the GreenSock standard licence, so check it fits your use.

## Layout rules

- All text sits between y 220 and y 1470.
- Below y 1100 the right 140 px stay clear (social app buttons).
- Text is Title Case. Nothing sits on the speaker's face or hair while the footage shows.
- Caption pills hang under the end of their line and never cover a letter.
- Set the speaker's eye height with `--eye-y` if your framing differs from the default 710. The camera moves keep the eyes at the same place.

### Check the layout

```bash
pip install playwright
python check_layout.py              # all 20, default theme
python check_layout.py T03 --theme light
```

It builds each scene, plays the live page every 0.1 s and reports any line outside the safe area, any text in the right zone, any text that is not Title Case, and pills over letters.
It looks for Chrome in `--chrome`, then `$CHROME_PATH`, then the copy HyperFrames downloads (`~/.cache/hyperframes/chrome`), then Playwright's own. Run it after you change any text.

### Previews

```bash
python make_previews.py             # previews/T01.png ... T20.png and overview.png
```

This uses `hyperframes snapshot` and ffmpeg. `previews/T01.mp4` is a full render of T01 with no footage, made by `python build.py T01 --out previews/T01.mp4`.

## Sound

The builder is voice only. It takes the voice from your footage and levels it to -14 LUFS with a true peak of -1.5 dBTP or lower. No sound effects or music ship with this repo, because the licence of any sound we could bundle is unknown.

Want a soft pop on each scene entrance? Pass your own file: `--pop my-soft-pop.wav`. The builder sets its level at least 20 dB under the voice (mean level and peak both). It is placed one frame before each entrance. With no footage there is no voice, so `--pop` is ignored and the MP4 has no audio track.

## The motion table

Every template uses only these moves. Edit them in `kit/kit.js` (`D` and `EZ`).

| Move | Time | Ease |
|---|---|---|
| Word pop, 2 frames before the sound | 0.24 s | back.out(1.7), rises 14 to 18 px, scale from .9 |
| Hero rise | 0.42 s | power3.out, rises 46 px, blur 10 px clears |
| Flip in | 0.55 s | back.out(1.4), rotates in from -98 degrees on the x axis |
| Caption pill | 0.34 s | back.out(1.6), slides 70 px, turns from -9 to -3 degrees |
| Chip or scene pill | 0.36 s | back.out(1.5), slides 90 px, scale from .86 |
| Card or document | 0.42 s | back.out(1.3), rises 140 px, scale from .94 |
| Word swap | 0.20 s out, 0.40 s in | power2.in out, power3.out in |
| Stroke draw | 0.90 s (chart lines 1.30 s) | power2.inOut |
| Tick | 0.30 s | back.out(2.2), scale 0 to 1 |
| Exit | 0.22 s | power2.in, scale .94 |
| Blur return to the speaker | 0.45 s | power3.out, starts at blur 36 px |
| Count-up | 0.85 to 1.1 s | power2.out |
| Background drift | the whole scene | linear, glow scales .9 to 1.08, dots rise 40 px |

Rules of thumb: one overshoot at most, nothing loops, and every graphic holds for about 1 s after it lands. A scene never holds still, so the glow and dots drift.

## Type sizes

Caption hero 162 px (118 px for long words), support 74 px, italic lead 86 px. Scene titles: italic lead 112 px, bold hero 200 to 250 px. Pill text 58 px bold with a 42 px second line. Captions are white with a soft shadow and no box, and always sit under the chin.

## Build traps (learned the hard way)

- A CSS filter that newly appears in the middle of a clip on a layer holding video renders one dark frame. Give that layer `blur(0.1px)` at frame 0 (T08, T18, T20 do this).
- A frozen last frame of the speaker reads as a glitch. Either end the clip on live footage, or cover the tail with a full-screen scene. `build.py` does not add a frozen tail.
- Put the words of a pill or any flex row inside one inner span, or the flex gap spaces them twice. The kit gives each word its own gap (`.w + .w`), so a text field must not be a direct flex child. Wrap it in a span.
- Scene scripts must run after the markup and after `kit.js`. `build.py` inserts `kit.js` right before the scene script for this reason. Do not move it to the head.
- Set a root `data-motion-blur="on"` for smooth movers and `off` on footage, dots and glow. Blur on those costs render time and adds nothing.
- The timeline must be paused and registered as `window.__timelines["main"]`. `K.done()` does both. HyperFrames reads the animation from there.

## Files

```
build.py          the builder
check_layout.py   the layout gate
make_previews.py  stills and overview.png
kit/              theme.css, kit.css, kit.js, fonts/
scenes/           T01.html ... T20.html (SPEC block, markup, scene script)
previews/         one PNG per template, plus a rendered T01.mp4
overview.png      all 20 on one sheet
```

MIT licensed, like the rest of this repo. The fonts keep their own OFL licences.
