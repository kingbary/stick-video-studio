"""2026-12-26: 2 videos for YouTube Shorts.
Maths (video 1): $2,000 at 24% APR, charged 2% a month, no new spending, fixed payment.
Source (video 2): Gilovich, Medvec & Savitsky (2000), "The spotlight effect in social judgment", study 1:
wearers guessed about 46% of the room noticed the shirt; about 23% did.
"""
from kit import one, two, big, count, vs, dots, jar, leaky, bridge, calendar, circle_people, YEL

VIDEOS = [
dict(slug="01-the-50-dollar-payment-trap", TYPE="money truth", TITLE=["THE $50", "PAYMENT TRAP"], SUBTITLE="WHY THE DEBT BARELY MOVES",
 YT_TITLE="The $50 Payment Trap",
 THUMB=dict(lines=["PAYING $50?", "IT'S A TRAP"], scene=leaky(None, True, "YOUR MONEY")),
 CAPTION="Do you know the interest rate on your card? Check tonight. 💳", TAGS="#money #creditcard #debtfree #personalfinance #moneytips",
 BEATS=[
 ("She owed two thousand dollars on one credit card.", one("ONE CARD", "hold", "box", "$2,000")),
 ("Every month, she paid fifty dollars and felt responsible.", one(None, "up", "phonecheck", tagtxt="PAID $50")),
 ("Six months later, she checked the balance. It had barely moved.", count(2000, 1937, "6 MONTHS LATER", "STILL OWED")),
 ("She had paid three hundred dollars. So where did it go?", one("PAID $300", "shrug", tagtxt="WHERE?")),
 ("Her card charged twenty four percent a year. That is about two percent a month.", big("2% A MONTH", "24% A YEAR")),
 ("Two percent of two thousand is forty dollars of interest.", count(0, 40, "FIRST MONTH", "INTEREST")),
 ("So from her first fifty dollars, only ten touched the debt.", vs("INTEREST", 40, "DEBT", 10, "HER FIRST $50")),
 ("It is like filling a bucket with a hole in it.", leaky("WHERE IT GOES", True, "$50 A MONTH")),
 ("Even with no new spending, that card takes almost seven years to clear.", count(0, 6.8, "TO CLEAR IT", "YEARS", "{:.1f}")),
 ("And she pays back more than four thousand dollars.", count(2000, 4064, "TOTAL PAID", "FOR A $2,000 DEBT")),
 ("Now watch what happens if she pays one hundred instead.", one("NOW TRY $100", "point", "phone", "$100")),
 ("The debt is gone in twenty six months.", calendar("26 MONTHS", 26, 26)),
 ("The interest drops from about two thousand dollars to under six hundred.", vs("AT $50", 2064, "AT $100", 580, "INTEREST PAID")),
 ("So open your card app tonight, and find your interest rate.", one("TONIGHT", "hold", "phone", "APR?")),
 ("Then pay anything you can above the minimum. The extra goes at the debt itself.", jar("PAY EXTRA", 0.8, "PAID OFF")),
 ("Send this to the friend who only ever pays the minimum.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
dict(slug="02-who-noticed-the-t-shirt", TYPE="psychology", TITLE=["WHO NOTICED", "THE T-SHIRT?"], SUBTITLE="THE SPOTLIGHT EFFECT",
 YT_TITLE="Who Noticed the T-Shirt?",
 THUMB=dict(lines=["IS EVERYONE", "STARING?"], scene=circle_people(None, 6, "YOU")),
 CAPTION="What would you do if nobody was watching? 👀", TAGS="#psychology #mindset #confidence #spotlighteffect #socialanxiety",
 BEATS=[
 ("A student had to walk into a room wearing an embarrassing T-shirt.", one("DON'T LOOK", "down", tagtxt="BAD SHIRT", walk=True)),
 ("The room was already full of other students.", circle_people("FULL ROOM", 6, "YOU")),
 ("Then researchers at Cornell asked one question. How many people noticed your shirt?", big("HOW MANY?", "PEOPLE NOTICED YOUR SHIRT")),
 ("On average, the students guessed almost half the room.", dots(100, "THE GUESS: 46%", 10, 46)),
 ("The real number was less than a quarter.", dots(100, "THE TRUTH: 23%", 10, 23)),
 ("They felt watched by twice as many people as really noticed.", vs("FELT LIKE", 46, "REALLY", 23, "OUT OF 100", "{:.0f}")),
 ("Psychologists call this the spotlight effect.", big("SPOTLIGHT EFFECT")),
 ("You live inside your own head, so your mistakes feel enormous.", one("IN YOUR HEAD", "shrug", tagtxt="MY MISTAKE")),
 ("But everyone else is busy worrying about themselves.", two("MEANWHILE", "MY HAIR?", "MY SHOES?", "shrug", "shrug")),
 ("Now think about what this fear has already cost you.", leaky("WHAT IT COSTS", True, "CHANCES")),
 ("The question you did not ask. The video you never posted.", one("NEVER POSTED", "hold", "phone", "DRAFT")),
 ("The raise you never brought up, because you might sound silly.", two("NEVER ASKED", "YOU", "BOSS", "down", "stand", divider=True)),
 ("So next time you feel every eye on you, cut that number in half.", count(46, 23, "CUT IT IN HALF", None, "{:.0f}%", YEL)),
 ("Then do the scary thing anyway.", bridge("DO IT ANYWAY", 8)),
 ("Most people will not notice. The few who do will probably forget by dinner.", one("BY DINNER", "up", "cup", bounce=True)),
 ("You are not on a stage. You are free.", big("YOU ARE FREE")),
 ("Send this to the friend who is still replaying something they said last week.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
]
