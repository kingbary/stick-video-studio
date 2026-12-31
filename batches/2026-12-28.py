"""2026-12-28: 2 videos for YouTube Shorts.
Maths (video 1): saving $1 on day 1, $2 on day 2 ... totals n(n+1)/2: day 7 = 28, day 10 = 55, day 20 = 210, day 30 = 465.
Video 2 is an illustrative story about the sunk cost fallacy; its numbers are examples, not statistics.
"""
from kit import one, two, big, count, vs, bars, race, jar, leaky, bridge, calendar, circle_people, YEL

VIDEOS = [
dict(slug="01-one-dollar-more-every-day", TYPE="best-friend challenge", TITLE=["$1 MORE", "EVERY DAY"], SUBTITLE="THE BEST FRIEND SAVING RACE",
 YT_TITLE="$1 More Every Day: The 30-Day Saving Race",
 THUMB=dict(lines=["DAY 1: $1", "DAY 30: $465"], scene=jar(None, 0.95, "", coins=0)),
 CAPTION="Who quits first, you or your best friend? 👀", TAGS="#money #savingmoney #savingschallenge #bestfriend #challenge",
 BEATS=[
 ("You and your best friend both swear you will start saving. So make it a race.", two("THE RACE", "YOU", "FRIEND", "up", "up")),
 ("There is only one rule.", big("ONE RULE")),
 ("On day one, you each save one dollar.", jar("DAY 1", 0.15, "$1", coins=1)),
 ("On day two, two dollars. On day three, three. One dollar more every day.", bars("$1 MORE EACH DAY", 10, flat=True, arrow_on=False)),
 ("The first week feels like a joke. You have twenty eight dollars.", count(0, 28, "DAY 7", "SAVED")),
 ("By day ten, you are putting in ten, and you have fifty five.", vs("TODAY", 10, "TOTAL", 55, "DAY 10")),
 ("Then it starts to bite. Day fifteen costs fifteen dollars, and you really want takeout.", one("DAY 15", "shrug", "bag", "FOOD")),
 ("This is the part where one of you wants to quit.", race("WHO QUITS?", 10, 10, 18, 15)),
 ("But if you keep going, day twenty puts you at two hundred and ten.", count(55, 210, "DAY 20", "SAVED")),
 ("And the last ten days add more than the first twenty put together.", vs("FIRST 20 DAYS", 210, "LAST 10 DAYS", 255)),
 ("After thirty days, you each have four hundred and sixty five dollars.", count(210, 465, "DAY 30", "EACH", col=YEL)),
 ("Nobody got a raise. You just never skipped a day.", calendar("NO SKIPPED DAYS", 30, 30)),
 ("Too much? Go up by fifty cents instead. You still finish with over two hundred and thirty.", count(0, 232.5, "HALF SIZE", "50 CENTS MORE A DAY", "${:,.2f}")),
 ("Whoever skips first buys dinner. But even the loser ends up with savings.", two("LOSER BUYS DINNER", "WINNER", "LOSER", "up", "shrug")),
 ("Send this to the friend you would love to beat.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
dict(slug="02-he-hated-the-movie", TYPE="psychology", TITLE=["HE HATED", "THE MOVIE"], SUBTITLE="SO WHY DID HE STAY?",
 YT_TITLE="He Hated the Movie. So Why Did He Stay?",
 THUMB=dict(lines=["BAD MOVIE?", "JUST LEAVE"], scene=one(None, "shrug", tagtxt="BUT I PAID $15")),
 CAPTION="What are you still paying for, just because you already paid? 🎬", TAGS="#psychology #mindset #sunkcost #decisionmaking #money",
 BEATS=[
 ("Twenty minutes into the movie, he knew it was terrible.", one("20 MINUTES IN", "shrug", tagtxt="THIS IS BAD")),
 ("But he had paid fifteen dollars for the ticket.", count(0, 15, "THE TICKET")),
 ("So he stayed for two more hours, to get his money's worth.", one("SO HE STAYED", "down", tagtxt="2 MORE HOURS")),
 ("Here is the problem. The fifteen dollars was gone either way.", two("GONE EITHER WAY", "STAY: -$15", "LEAVE: -$15", divider=True)),
 ("Staying did not save his money. It cost him his evening too.", leaky("WHAT HE LOST", True, "HIS EVENING")),
 ("This is called the sunk cost trap.", big("SUNK COST TRAP")),
 ("You keep paying for something, only because you have already paid for it.", bars("PAYING MORE", 8, flat=True)),
 ("And it happens far outside the cinema.", circle_people("IT IS EVERYWHERE", 5, "YOU")),
 ("It is the old car you keep fixing, because you just fixed it last month.", one("ONE MORE REPAIR", "hold", "box", "OLD CAR")),
 ("Say you have spent two thousand on repairs, and the next one costs fifteen hundred.", vs("SPENT", 2000, "NEXT BILL", 1500, "THE CAR")),
 ("The two thousand is gone. The real question is whether the car is worth fifteen hundred more.", one("WORTH IT TODAY?", "point", "box", "$1,500?")),
 ("It is also the job, or the plan, you stopped believing in years ago.", two("STILL HERE", "THE JOB", "THE PLAN", "down", "down")),
 ("So ask one thing. If I had not started this, would I start it today?", big("START IT TODAY?", "IF YOU HAD NOT ALREADY")),
 ("If the answer is yes, keep going with a clear head.", bridge("YES? KEEP GOING", 8)),
 ("If the answer is no, leaving is not failing. It is saving what you have left.", jar("NO? SAVE THE REST", 0.7, "TIME + MONEY")),
 ("Send this to the friend who finishes every bad movie.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
]
