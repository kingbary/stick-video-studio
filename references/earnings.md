# Earnings: rules, rates and sources

Looked up December 26, 2026. Platforms change these often. If this file is more than 6 months old, search the web for the current figures before quoting them. Every number below is an estimate or a published range, not a promise.

## TikTok Creator Rewards Program

**Who can join** (Fourthwall, "How Much Does TikTok Pay in 2026", Aug 13, 2026):
- 18 or older (19 in South Korea), personal account in good standing, real name and date of birth.
- At least **10,000 followers** and **100,000 video views in the last 30 days**.
- Live in a supported country. The article lists: **US, UK, France, Germany, Brazil, Japan, South Korea, Mexico**. Check TikTok Studio for the current list; outside these, the program isn't open.
- Apply in TikTok Studio; meeting the numbers doesn't enrol you automatically.

**Which videos earn:**
- Original, high-quality content you created.
- **At least 1 minute long** (this is why the skill aims for 64-75 seconds).
- Uploaded after you join, no ads or sponsored content.
- At least 1,000 qualified views from the For You feed.

**What counts as a qualified view:** from the For You feed, watched 5 seconds or more, one per account, not your own, not paid promotion, not fraudulent, not from a viewer who taps "Not interested". So qualified views are lower than the public view count.

**Rate:** creators commonly report about **$0.40 to $1.00 per 1,000 qualified views**. TikTok doesn't publish a fixed rate. (Fourthwall, Aug 2026.)

**Our assumption in the calculator:** 50-70% of public views qualify. TikTok doesn't publish this share; treat it as a guess.

## YouTube Partner Program (YPP) and Shorts

**Entry today** (YouTube Help, "YouTube Partner Program overview & eligibility"): live in a country where YPP is available, and get **1,000 subscribers plus either 4,000 public long-form watch hours in 12 months or 10 million public Shorts views in 90 days**. Shorts-feed watch time doesn't count toward the 4,000 hours. Creators must accept updated YPP terms by January 31, 2027 to keep monetising from February 1, 2027.

**Changes from February 1, 2027** (Tubefilter, Aug 10, 2026; Metricool):
- New applicants need **8,000 watch hours in 365 days or 20 million Shorts views in 90 days**. Channels already in YPP keep their place.
- **Shorts ad revenue only pays while a channel has 10 million Shorts views in the last 90 days.** Below that, Shorts ads pause and restart automatically when the channel climbs back above it. Long-form earnings continue.

**Shorts rate** (AIR Media-Tech, "YouTube Shorts RPM in 2026", Nov 11, 2026): median Shorts RPM of **$0.07 to $0.20 per 1,000 views** in most niches. By audience country: US about $0.33, UK about $0.17, Canada about $0.17, Germany about $0.16, India about $0.01. Shorts earn about 3-14% of what long-form earns per view.

**Long-form rate** (VloggingPro, "YouTube RPM 2026", no exact date): typical long-form RPM $1-5 overall; finance and investing $6-20; business $5-14; education $3-9. Creators keep 55% of long-form ad revenue.

**Long-form option:** a weekly 6-10 minute stick-figure video on one theme (for example "7 money rules nobody taught you"), written fresh, not a stitch of the week's Shorts. It builds watch hours, which Shorts don't.

## Other income the owner controls

Platform payouts start late and pay little per view. Most faceless channels also earn from affiliate links in the bio, a digital product (a budget template, a guide), sponsored posts once the audience is real, and a link to a newsletter. Mention these as options; don't promise amounts.

## How to present an estimate

1. Say which programs the owner can join, based on their country, age and current followers. If none yet, say what they need to reach first.
2. Run `python3 scripts/estimate_earnings.py --per-day N --views LOW TYPICAL STRONG`.
3. Give the range as "about $X to $Y a month, if videos average Z views and the account is accepted", and name the sources.
4. Point out the gates: on TikTok, nothing is paid until 10K followers and acceptance; on YouTube, Shorts ads pay nothing below 10M Shorts views in 90 days from Feb 1, 2027.

A real benchmark: a stick-figure money channel studied in December 2026 posted about 3.4 videos a day; after about 230 videos it had 46K followers and a median of about 15K views per video, with a handful above 300K. Most new channels start far lower.

## Sources

- Fourthwall, How Much Does TikTok Pay in 2026 (Aug 13, 2026): https://fourthwall.com/blog/how-much-does-tiktok-pay
- YouTube Help, YouTube Partner Program overview & eligibility: https://support.google.com/youtube/answer/72851
- Tubefilter, YouTube Partner Program ad eligibility requirements for Shorts (Aug 10, 2026): https://www.tubefilter.com/2026/08/10/youtube-partner-program-ad-eligibility-requirements-shorts/
- Metricool, YouTube Partner Program 2027 changes: https://metricool.com/youtube-partner-program-2027-changes/
- AIR Media-Tech, YouTube Shorts RPM in 2026 (Nov 11, 2026): https://air.io/en/monetization/what-rpm-can-you-expect-from-shorts-in-2026
- VloggingPro, YouTube RPM 2026: https://vloggingpro.com/youtube-rpm/
- TechCrunch, YouTube crackdown on mass-produced and repetitive videos (Jul 9, 2025): https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows
