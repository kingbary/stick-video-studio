"""2026-12-29: 2 videos for YouTube Shorts.
Maths (video 1): $200 at each month end, compounded monthly. 7% a year vs 6% (7% minus a 1% fee).
40 years: 524,963 vs 398,298 (gap 126,665; paid in 96,000). 10 years: 34,617 vs 32,776. Illustration, not a forecast.
Video 2 is an original parable.
"""
from kit import one, two, big, count, vs, bars, dots, race, jar, leaky, stairs, calendar, circle_people, wave, YEL

VIDEOS = [
dict(slug="01-the-1-percent-that-took-126000", TYPE="number that shocks", TITLE=["THE 1% THAT", "TOOK $126,000"], SUBTITLE="THE FEE NOBODY NOTICES",
 YT_TITLE="The 1% Fee That Took $126,000",
 THUMB=dict(lines=["ONLY 1%?", "-$126,000"], scene=leaky(None, True, "YOUR FUTURE")),
 CAPTION="Do you know what fee you pay on your investments? 📉 Example only, not financial advice.", TAGS="#money #investing #personalfinance #compoundinterest #fees",
 BEATS=[
 ("Two sisters invest the same amount, in the same market, for the same forty years.", two("SAME EVERYTHING", "SISTER 1", "SISTER 2")),
 ("Each one puts in two hundred dollars a month.", jar("$200 A MONTH", 0.5, "INVESTED")),
 ("Say the market gives them both seven percent a year.", bars("7% A YEAR", 10, 1.27)),
 ("There is one difference. The second sister pays a one percent fee.", big("1% FEE", "EVERY YEAR")),
 ("One percent sounds like nothing. One dollar in every hundred.", dots(100, "1 IN 100", 10, 1)),
 ("After ten years, the gap is under two thousand dollars.", vs("NO FEE", 34617, "1% FEE", 32776, "YEAR 10")),
 ("But a fee does not only take money. It takes the growth that money would have made.", leaky("LOST GROWTH", True, "THE FEE")),
 ("Then the years stack up.", calendar("40 YEARS", 40, 40)),
 ("The first sister ends with about five hundred and twenty five thousand dollars.", count(0, 524963, "SISTER 1", "NO FEE")),
 ("The second ends with about three hundred and ninety eight thousand.", count(0, 398298, "SISTER 2", "1% FEE")),
 ("That tiny fee cost her more than one hundred and twenty six thousand dollars.", count(0, 126665, "THE FEE COST HER", None, col=YEL)),
 ("That is more than all the money she ever put in.", vs("SHE PUT IN", 96000, "FEE COST", 126665)),
 ("Real markets jump around, so this is only an example. But the fee comes out every year.", wave("EXAMPLE ONLY", 0.3, "BAD YEARS")),
 ("So look up your fund tonight, and find its expense ratio.", one("EXPENSE RATIO", "hold", "phone", "FEE?")),
 ("Send this to the friend who just started investing.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
dict(slug="02-he-carried-their-stones", TYPE="parable", TITLE=["HE CARRIED", "THEIR STONES"], SUBTITLE="WHY THE CLIMB FELT SO HARD",
 YT_TITLE="He Carried Everyone Else's Stones",
 THUMB=dict(lines=["ALWAYS", "SAY YES?"], scene=one(None, "shrug", "bag", "HEAVY")),
 CAPTION="Whose stones are you carrying right now? 🪨", TAGS="#mindset #boundaries #psychology #parable #lifelessons",
 BEATS=[
 ("A man set off to climb a mountain with an empty bag.", one("DAY ONE", "stand", "bag", "EMPTY")),
 ("At the first village, a stranger asked, can you carry this stone for me?", two("VILLAGE 1", "STRANGER", "HIM", "point", "stand")),
 ("It was only one stone. So he said yes.", big("YES", "IT IS ONLY ONE STONE")),
 ("At the next village, somebody else had a stone. He said yes again.", one("VILLAGE 2", "hold", "bag", "2")),
 ("By the tenth village, he was carrying ten stones.", dots(10, "10 STONES", 5)),
 ("Each one weighed five pounds. That is fifty pounds on his back.", count(5, 50, "ON HIS BACK", "POUNDS", "{:.0f}")),
 ("He climbed slower every day, and he blamed the mountain.", stairs("SLOWER", 5, 2, stop=True)),
 ("He thought, maybe I am just not strong enough.", one("NOT STRONG ENOUGH?", "down")),
 ("Then an old woman walked right past him.", race("SHE PASSED HIM", 12, 5, 13, 24)),
 ("She asked him one question. Which of those stones are yours?", big("WHICH ARE YOURS?")),
 ("He opened the bag and looked. Not one.", count(10, 0, "HIS OWN STONES", None, "{:.0f}", YEL)),
 ("The mountain was never the problem. He was carrying everyone else's load.", circle_people("EVERYONE'S LOAD", 6, "HIM")),
 ("Your stones might be favors, other people's moods, or work that is not your job.", one("YOUR STONES", "hold", "box", "FAVORS")),
 ("So before you say yes this week, try three words. Let me check.", big("LET ME CHECK", "BEFORE YOU SAY YES")),
 ("Then put down one stone that was never yours.", one("PUT ONE DOWN", "up", "bag", "LIGHT", bounce=True)),
 ("Send this to the friend who can never say no.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
]
