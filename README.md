# Claude Video Editing Skills

Edit any video with Claude Code: YouTube, Reels, TikToks, Shorts, paid video ads and podcast clips.
Give it a video you love, and it copies the editing style onto your own clip.
You talk to Claude. Claude edits with code: ffmpeg, Python and HTML scenes rendered to video. No editing app.

This repo gives Claude:
- **Skills**: step-by-step methods for each editing job.
- **Rules**: the rules we learned from real client edits (cuts, captions, sound, safe zone).
- **Styles**: ready-made editing styles you ask for by name, and a folder for the ones you copy.
- **Motion code**: the moves behind those styles, and one command that renders them over your clip, wide or tall.
- **Templates**: 20 motion-graphic scenes you fill with your own words, colours and fonts.
- **Check scripts**: tools that catch clipped words, flash frames, text outside the safe zone and wrong loudness before anyone sees the cut.

## What you need

- [Claude Code](https://claude.com/claude-code)
- ffmpeg and ffprobe
- Python 3.10 or newer
- Node.js 18 or newer (for HyperFrames, which renders the HTML scenes)
- Python packages: `pip install -r scripts/requirements.txt`, then `playwright install chromium`

## Install

In Claude Code:

```
/plugin install video-editing --marketplace justlowys/claude-video-editing-skills
```

New to this? Follow the guide: https://systems.justscale.io/edit-kit/

Then open Claude Code in a folder with your clip and the video whose editing you love. Say: "Copy the editing style of model.mp4 onto my-clip.mp4."

## Which skill for which job

| You want to | Skill |
|---|---|
| Copy the editing style of any YouTube video or Reel | `copy-a-style` |
| Save a style, use it again by name, keep every version | `style-library` |
| Follow the editing rules on every job (always on) | `video-edit-rules` |
| Cut and caption a talking-head reel, or move the best line to the front | `reel-editor` |
| Make a 9:16 reel or ad with zooms, scenes and two-line captions | `talking-head-reel` |
| Copy the edit of a reference reel onto your own footage | `copy-a-reel` |
| Turn one copied edit into a full set of templates | `style-templates` |
| Set up a brand kit for a new client | `brand-kit` |
| Pick the best moments from a long video, call or interview | `longform-to-clips` |
| Edit those moments in a podcast clip style | `podcast-clips` |
| Edit paid video ads in 9:16, 4:5 and 1:1 with hook swaps | `ad-video-editor` |

## The rules that matter most

- **Cut on silence only.** Never clip a word. Check the cut by sound level, not by the transcript.
- **Keep real pauses** between two separate thoughts.
- **Use the speaker's exact words** on screen. Caption every line, in Title Case.
- **Safe zone:** text between y 220 and y 1470 on a 1080x1920 frame. Keep the right 140 px clear below y 1100.
- **Sound:** soft pops only, unless the style you picked uses more. Music about 20 dB under the voice. Final mix at -14 LUFS.
- **Keep the speaker on screen** most of the time. Use few animations.
- **No green-screen cut-outs** on organic content.
- **Phones look real**, not like flat mock-ups.

The full rules are in `skills/video-edit-rules/SKILL.md`.

## Folders

| Folder | What is in it |
|---|---|
| `skills/` | One folder per skill. The plugin loads them for you. |
| `styles/` | 29 ready-made styles. Each has its notes (`STYLE.md`) and working code (`example.html`). `RECIPES.md` lists them all. |
| `sounds/` | Short sounds made by code, and `mix.py` to lay them under the voice. |
| `motion/` | The shared moves (`motion.js`) and the renderer (`render_edit.py`). |
| `templates/` | 20 scene templates, the style kit (themes, type, motion), the builder and previews. See `templates/README.md`. |
| `scripts/` | Check and helper scripts. See `scripts/README.md`. |

## Notes

- Bring your own footage, music and sound effects. The sample clips and their pictures are made with AI, and the short sounds are made by code.
- Only copy reels you have the right to study. Never republish someone else's edit.
- Fonts in `templates/kit/fonts/` use open licences. Their licence files sit next to them.

## License

MIT. See `LICENSE`.

---

Made by [JustScale](https://justscale.io).
