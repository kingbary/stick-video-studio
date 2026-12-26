"""Rough monthly earnings estimate for a stick-video channel. ESTIMATES ONLY, not a promise.

Usage: python3 estimate_earnings.py --per-day 10 --views 500 5000 15000 [--days 30]
  --views = median views per video to model (low / typical / strong)

Rates and rules come from references/earnings.md (looked up December 2026). Recheck them if older than 6 months.
"""
import argparse

# ---- figures (see references/earnings.md for sources) ----
TIKTOK_RPM = (0.40, 1.00)          # USD per 1,000 qualified views, creator-reported range (Fourthwall, Aug 2026)
TIKTOK_QUALIFIED_SHARE = (0.5, 0.7) # ASSUMPTION: share of public views that qualify (For You feed, 5s+, unique). TikTok doesn't publish this.
SHORTS_RPM = (0.07, 0.20)          # USD per 1,000 views, median range in most niches (AIR Media-Tech, Nov 2026)
SHORTS_RPM_US = 0.33               # US audience average (same source)
SHORTS_GATE_90D = 10_000_000       # Shorts ad revenue needs 10M Shorts views in 90 days from Feb 1, 2027 (Tubefilter / Metricool)
TIKTOK_GATE_30D = 100_000          # Creator Rewards needs 100K views in last 30 days + 10K followers + supported country + 18+

def money(a, b): return f"${a:,.0f} - ${b:,.0f}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-day", type=int, default=10); ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--views", type=float, nargs="+", default=[500, 5000, 15000])
    a = ap.parse_args()
    n = a.per_day * a.days
    print(f"ESTIMATE ONLY. {a.per_day} videos/day x {a.days} days = {n} videos/month.\n")
    for v in a.views:
        total = n * v
        print(f"--- Median {v:,.0f} views per video -> {total:,.0f} views/month ---")
        # TikTok
        q_lo, q_hi = total * TIKTOK_QUALIFIED_SHARE[0], total * TIKTOK_QUALIFIED_SHARE[1]
        tk = (q_lo / 1000 * TIKTOK_RPM[0], q_hi / 1000 * TIKTOK_RPM[1])
        gate = "views gate met" if total >= TIKTOK_GATE_30D else "BELOW the 100K views/30 days gate: $0 until it's met"
        print(f"TikTok Creator Rewards: {money(*tk)}/month  ({gate}; also needs 10K followers, 18+, a supported country, videos 1 min+)")
        # YouTube Shorts
        yt = (total / 1000 * SHORTS_RPM[0], total / 1000 * SHORTS_RPM[1])
        us = total / 1000 * SHORTS_RPM_US
        g90 = total * 3
        if g90 >= SHORTS_GATE_90D:
            note = f"{g90:,.0f} views per 90 days meets the 10M Shorts gate that starts Feb 1, 2027"
        else:
            note = f"{g90:,.0f} views per 90 days is BELOW the 10M Shorts gate: from Feb 1, 2027 Shorts ads pay $0 at this level"
        print(f"YouTube Shorts ads:     {money(*yt)}/month (mostly-US audience: about ${us:,.0f})  [{note}; also needs Partner Program entry]")
        print()
    print("Not included: brand deals, affiliate links, your own product. For small channels these can add more than platform payouts.")
    print("Sources and dates: references/earnings.md")

if __name__ == "__main__":
    main()
