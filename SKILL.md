---
name: stick-video-studio
description: Makes faceless stick-figure explainer videos (white line drawings on black, big title, yellow captions, voiceover, 9:16, 60-80s) in code with no paid tools, writes a daily batch of up to 10 with captions and hashtags, guides the owner through setting up and warming up a TikTok or YouTube channel by hand, gives a posting plan through official routes, and estimates earnings from current payout rules. Use when someone asks for stick-figure or doodle videos, a faceless money or mindset channel, a daily batch of Shorts or TikToks, "make my videos for today", or how much such a channel could earn.
---

# Stick Video Studio

Make 60-80 second faceless explainer videos in the "stick figures on black" style that money, mindset and psychology channels use on TikTok and YouTube Shorts. Everything is drawn and animated by Python code, so a video costs nothing to make. Up to 10 a day, each one original.

You (Claude) do the writing, drawing, rendering and planning. The account owner does anything that happens inside their TikTok or YouTube account: creating it, warming it up, and pressing post (or approving each post). That split keeps the account safe; see "Ground rules".

## What you need

- Code execution with Python 3, `ffmpeg`, `numpy`, `pillow` (all standard). Optional `piper-tts` for the voice.
- The files in this skill: `scripts/engine.py` (draws and renders), `scripts/kit.py` (25 ready scenes), `scripts/render_batch.py` (renders a day, checks originality, writes the posting sheet), `scripts/estimate_earnings.py`, and `examples/`.

## First run: set up (do once, about 10 minutes)

1. **Copy the skill folder** to a working folder, for example `~/stick-studio/`. Create `batches/`, `out/` and `voices/` inside it.
2. **Install the voice** (free, offline):
   ```bash
   pip install piper-tts
   cd ~/stick-studio/voices
   curl -L -O https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/en_US-ryan-high.onnx
   curl -L -O https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/en_US-ryan-high.onnx.json
   ```
   If the download is blocked in your environment, ask the owner to download those two files on their own device and upload them into the chat, then put both in `voices/`. Other voices: browse `rhasspy/piper-voices` (for example `en_GB-alan-medium`, `en_US-lessac-high` for a female voice).
   No voice at all? The renderer still works: it makes silent videos timed for narration and writes a `.voiceover.txt` script and a `.srt` caption file for each, so the owner can add a voice in CapCut (text-to-speech) or record their own.
3. **Test render** the two template videos:
   ```bash
   python3 scripts/render_batch.py examples/template_batch.py out/test --handle @theirhandle
   ```
   Extract a contact sheet and look at it before you show the owner:
   `ffmpeg -i out/test/01-*.mp4 -vf "fps=1/5,scale=270:-1,tile=5x3" -frames:v 1 sheet.jpg`
4. **Interview the owner** (one question at a time, only what you can't work out): which platform (TikTok, YouTube Shorts, or both), which niche (default: money, mindset and psychology, which pays the most per view), their handle, the country they live in (decides which payout programs they can join, see `references/earnings.md`), and how many videos a day they want to start with.
5. **Account setup and warm-up**: walk them through `references/account-setup.md`. They do every step in the app themselves; you give the checklist and the profile text.

## The daily batch (the routine)

Run this each day, or when the owner says "make today's videos".

1. **Pick topics.** Read `topic-history.txt` (every title already made) and the last batch's results if the owner shared view counts. Pick N new topics, mixing the five formats in `references/script-formula.md` (for 10 a day: 3 money truths, 2 best-friend challenges, 2 parables, 2 business or psychology stories, 1 "number that shocks"). Never reuse a title, a hook, or the same parable with new words. Lean toward the format with the best median views over the last 7 days.
2. **Write each script** as beats: one spoken sentence + one scene per beat. 15-17 beats, 175-200 words, so the video runs 64-75 seconds with the voice. Structure, hooks and examples are in `references/script-formula.md`. Every number you state must be correct; do the maths.
3. **Choose scenes** for each beat from `references/scene-library.md`. Use at least 5 different scene types per video and change scene every beat.
4. **Write the batch file** `batches/YYYY-MM-DD.py` in the same shape as `examples/template_batch.py`: for each video `slug`, `TYPE`, `TITLE` (1-2 lines, 3-5 words, ALL CAPS), `SUBTITLE` (ALL CAPS, under 35 characters), `CAPTION` (one line, curiosity or a question), `TAGS` (4-6 hashtags, niche first), `THUMB` (thumbnail: `dict(lines=[...], scene=...)`, 2 short lines that tease the video without repeating the title or overclaiming, plus one simple scene with header `None`), `BEATS`.
5. **Check, then render:**
   ```bash
   python3 scripts/render_batch.py batches/YYYY-MM-DD.py out/YYYY-MM-DD --check
   python3 scripts/render_batch.py batches/YYYY-MM-DD.py out/YYYY-MM-DD --handle @theirhandle
   ```
   The check flags videos under 1 minute, repeated titles or hooks, too few scene types and an unbalanced mix. Fix every flag before rendering. Rendering takes about 20-40 seconds per video.
6. **Look before you hand over.** Make a contact sheet of each video and check that nothing overlaps, text fits, and numbers on screen match the narration. Look at each thumbnail (`.jpg`) too, also shrunk to about 200px wide; redo only thumbnails with `--thumbs`. Re-render any that fail.
7. **Hand over** the folder: the MP4s, a `.jpg` thumbnail for each, `captions-and-hashtags.md`, and `posting-sheet.csv` (file, length, title, caption, hashtags, suggested post time). Say plainly that nothing has been posted.
8. **Posting** follows `references/posting.md`: the owner posts, schedules in TikTok Studio or YouTube Studio, or connects an official scheduler. Spread posts through the day, never all at once.
9. **Learn.** When the owner shares views 24-48 hours later, note the median per format in a `results.md` file, and shift tomorrow's mix toward what works.

## Ground rules (state these to the owner in your own words when relevant)

- **No fake engagement, ever.** Do not write or run scripts that log into the account, scroll, like, follow, comment or watch to "warm it up", and do not use bots, view services or engagement groups. TikTok and YouTube treat that as inauthentic activity and can restrict, demonetise or ban the account. Warm-up is real use by the owner; you guide it with a checklist.
- **Post only through official routes:** the owner's app or web studio, the platforms' own schedulers, the YouTube Data API or TikTok Content Posting API authorised by the owner, or an approved scheduler they choose. Get the owner's yes for each batch before anything is published. Never ask for or store their password.
- **Every video must be original.** Ten near-identical videos a day can be flagged as repetitive or mass-produced content, which loses monetisation on both platforms (YouTube's inauthentic content rules; TikTok's Creator Rewards needs original, high-quality content). Each video gets a new topic, a new script, its own scenes, and a real lesson or correct number. The renderer varies the background pad per video; you vary everything else.
- **Length matters for pay:** TikTok's Creator Rewards only pays on videos of 1 minute or longer. YouTube Shorts can run up to 3 minutes. Aim for 64-75 seconds.
- **AI disclosure:** if the platform asks whether content is AI-generated, answer honestly. Stick drawings aren't realistic, but the voice may be synthetic; TikTok's "AI-generated content" toggle is the safe choice when a synthetic voice is used.
- **No promises about money.** Earnings depend on eligibility, country, views and the niche. Use `references/earnings.md` and `scripts/estimate_earnings.py`, call every number an estimate, and say where it came from.
- **Ramp up.** Start a new account at 2-3 posts a day for the first 2 weeks, then grow toward 10 only while quality holds and views per video don't fall. More posts with lower quality earns less, not more.

## Earnings estimate

When the owner asks what they could earn:
```bash
python3 scripts/estimate_earnings.py --per-day 10 --views 500 5000 15000
```
It prints monthly ranges for TikTok Creator Rewards and YouTube Shorts at low, typical and strong median views, applies the eligibility gates, and lists the sources. Explain the gates first (followers, views, country), then the numbers. Read `references/earnings.md` for the figures, their dates and sources, and recheck them on the web if they are more than 6 months old.

## Files

- `scripts/thumbnail.py`: makes the 1080x1920 thumbnail for each video (runs automatically with every render).
- `references/script-formula.md`: the five formats, beat structure, hooks, captions, originality rules, example scripts.
- `references/scene-library.md`: every scene in `kit.py` with arguments and when to use it, plus how to add a new scene.
- `references/account-setup.md`: TikTok and YouTube setup and the owner's warm-up checklist.
- `references/posting.md`: daily posting plan, official posting routes, what to track.
- `references/earnings.md`: payout programs, eligibility, published rate ranges, sources.
- `examples/template_batch.py`: two complete 64-78 second videos to copy.
- `examples/example_batch_day1.py`: ten more scripts as a style reference (these run 49-61s, so lengthen them before reuse).
