# Posting plan

Nothing goes public without the owner's yes. Get it once per batch ("Post today's 10 as planned?") and again if anything in the batch changes.

## Daily rhythm

| When | Who | What |
|---|---|---|
| Morning | Claude | Make today's batch (see SKILL.md), hand over the folder and posting sheet |
| Morning | Owner | Watch the videos at speed, say yes or ask for changes |
| Through the day | Owner or scheduler | Post one video every 1.5-3 hours (10 a day: about 8 am to 11 pm in the audience's time zone) |
| Evening | Owner | Reply to comments for 10-15 minutes |
| Next day | Owner, then Claude | Owner shares views at 24-48 hours; Claude logs them in `results.md` and adjusts the mix |

Best first times to test: 7-9 am, 12-2 pm, 6-10 pm in the audience's main time zone. Keep what the owner's own analytics show works.

## Ways to post (official routes only)

1. **The owner posts by hand** from the TikTok or YouTube app. Safest; best for the first 2 weeks.
2. **Built-in schedulers:** TikTok Studio on the web can schedule posts ahead; YouTube Studio can schedule uploads at a set time. Claude prepares the files, titles, captions and times in `posting-sheet.csv`; the owner uploads and schedules.
3. **An approved third-party scheduler** the owner chooses and connects themselves (for example Buffer, Later, Metricool). They hold the connection; Claude only prepares the files.
4. **APIs, for owners who are comfortable with code:**
   - **YouTube Data API** `videos.insert`, authorised by the owner with OAuth on their own Google Cloud project. The current docs list 100 upload calls a day for this method. Upload as private or scheduled, and let the owner check before it goes public.
   - **TikTok Content Posting API** needs a registered developer app. Until TikTok audits the app, everything it posts is private (TikTok's "Get Started" docs). Most owners are better off with option 2 or 3.

Never use tools that log in with the owner's password, browser bots that click Post in bulk, or services that sell views, likes or followers.

## The posting sheet

`render_batch.py` writes `posting-sheet.csv` with: file, length, format, title, on-screen text, caption, hashtags and status. Before handing over, fill in a suggested time for each row, spaced through the day. For YouTube, add a title (under 60 characters, usually the on-screen title in sentence case).

## What to track (owner shares, Claude logs)

- Views at 24 and 48 hours, average watch time or "viewed vs swiped" (TikTok) / "viewed vs swiped away" (YouTube), shares, follows.
- Median views per format over the last 7 days. Make more of the best format and fewer of the weakest.
- If median views fall for 5 days in a row after adding more posts a day, go back to the last level that worked.
