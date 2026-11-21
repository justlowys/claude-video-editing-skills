---
name: longform-to-clips
description: Choose and cut the best short clips from a long recording (YouTube video, coaching call, webinar, interview). Transcript first, then each clip written as a script with exact words, order and timestamps, opening on the strongest line and ending on a full payoff with a beat of air. Use for "clip this video", "find the best moments", "cut this call into reels".
---

# Long recording to clips

Read `video-edit-rules` first. Its rules apply to every step here.

The goal: clips that each make one complete point, from the strongest line to a clean payoff.
The test: each clip makes sense to a stranger with no context, opens on a line worth stopping for, and ends on a finished thought.

This skill picks and cuts the moments. For the look, hand each clip to `podcast-clips`, `talking-head-reel` or `reel-editor`.

## Step 1. Get the recording

1. Copy the file to `source/long.mp4`. For a link, confirm the user owns it or has the right to clip it, then use yt-dlp.
2. Probe it with ffprobe. Note length, size, frame rate.
3. For long files, make a light proxy for analysis: `ffmpeg -i source/long.mp4 -vf scale=-2:540 -c:v libx264 -crf 28 -c:a aac work/proxy.mp4`. Cut finals from the original.

## Step 2. Transcript first

1. Transcribe: `python $KIT/scripts/transcribe.py source/long.mp4 -o work/words.json`.
2. Label speakers if there is more than one. Separate mic tracks are best. Otherwise use voice embeddings or ask the user to name who speaks at three timestamps.
3. Read the whole transcript before you choose. The best line is often 20 minutes in.

## Step 3. Map the recording

Write `work/map.md`. One row per topic block:

| Start | End | Speaker | Topic | Best line in it | Notes |
|---|---|---|---|---|---|

Mark lines that work alone: a strong claim, a story with an end, a number with a reason, a before and after, a mistake and what fixed it, a sharp answer to a common question.

## Step 4. Choose the clips

Score each candidate from 1 to 5 on four things:

1. **Opening**: does one line stop a scroll on its own?
2. **Complete**: is there one point with a clear end?
3. **Clear alone**: does it need no setup from earlier in the recording?
4. **Fit**: does it match what the user wants to be known for?

Keep candidates that score 16 or more. Rank them. Show the top list with times and opening lines. Wait for the user's pick if they want one. Otherwise take the top 3 to 5.

## Step 5. Write each clip as a script

Write `work/clips/clip-NN.md` before you cut anything.

```
Clip 03: "Most people quit in week two"
Target length: 38 s
1. [12:41.20 - 12:44.05] Most people quit in week two, and it is not because of the plan.
2. [12:31.10 - 12:36.80] I have watched maybe four hundred people start this.
3. [12:44.40 - 12:52.90] It is because nobody told them week two feels worse than week one.
...
8. [13:10.30 - 13:14.60] So if week two feels bad, you are right on time.
Air: 0.6 s after line 8.
```

Rules for the script:

- Exact words, as spoken. No paraphrase.
- Open on the strongest line. Moving it from later in the clip is fine (a cold open).
- Keep only the lines the point needs. Drop detours, filler and "as I said earlier".
- Lines may change order only when the meaning stays the same. Never stitch two sentences into a claim neither one makes.
- End on the payoff: the line that answers or lands the point.
- Leave 0.4 to 0.8 s of air after the last word.
- Never end on a question, a setup, or half a thought.
- Read 30 to 60 s before and after the moment. The real payoff is often just past where you first stopped.

Show the scripts to the user. Wait for an OK before you cut.

## Step 6. Cut

1. Write each line's cut points to `work/clips/clip-NN-cuts.json`.
2. Check them by level: `python $KIT/scripts/silence_cuts.py source/long.mp4 work/clips/clip-NN-cuts.json`. Move any flagged cut to the safe point it suggests.
3. Between separate thoughts, keep 0.25 to 0.4 s of the real pause. Tight joins only inside a thought.
4. Cut from the original file, re-encoding at the cut points so every cut is frame-exact.
5. Check the joins: `python $KIT/scripts/edge_check.py work/clips/clip-NN-raw.mp4 work/clips/clip-NN-joins.json`.
6. Re-transcribe the cut and compare it with the script word for word. Fix any leaked word or clipped edge.

## Step 7. Hand off for the look

- Podcast or interview on one wide camera: `podcast-clips`.
- One person to camera: `talking-head-reel`.
- Plain cut and captions: `reel-editor`.
- Paid ad: `ad-video-editor`.

## People in the recording

- Only clip people who agreed to be clipped. If unsure, ask.
- Never make a guest or client look bad. Leave an unflattering line out.
- No number, name or result on screen that nobody said.

## Report

For each clip:

- File, length, first and last line.
- Source in and out times of every line.
- Its score and why it made the cut.
- The edge check and word check results.
