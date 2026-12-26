"""Template batch: copy this file to batches/YYYY-MM-DD.py and replace the videos.
Each video: 15-17 beats, 175-200 words total -> about 64-75 seconds with a voice (TikTok pays only on 1 min+).
Every beat = (one spoken sentence, one scene from kit.py). Change the scene every beat.
"""
from kit import one, two, big, count, vs, bars, dots, race, jar, leaky, bridge, stairs, rocket, axe, bamboo, shovels, calendar, circle_people, wave, YEL

VIDEOS = [
# TYPE: money truth
dict(slug="01-the-coffee-that-cost-a-car", TYPE="money truth",
 TITLE=["THE COFFEE THAT", "COST A CAR"], SUBTITLE="SMALL LEAKS. BIG BILL.",
 CAPTION="It was never just one coffee.", TAGS="#money #personalfinance #moneytips #savingmoney #budgeting",
 BEATS=[
 ("Every morning, she buys the same five dollar coffee on the way to work.", one("EVERY MORNING", "hold", "cup", "$5")),
 ("It feels like nothing. It is only five dollars.", big("ONLY $5?")),
 ("But she works about twenty two days a month.", calendar("22 WORK DAYS", 30, 22)),
 ("That is one hundred and ten dollars, every single month.", count(0, 110, "EVERY MONTH")),
 ("Over one year, it adds up to more than thirteen hundred dollars.", count(110, 1320, "ONE YEAR")),
 ("Her friend makes the same coffee at home for fifty cents.", two("SAME COFFEE", "$5.00", "$0.50", "hold", "hold", "cup", "cup")),
 ("Her friend puts the difference into a savings jar instead.", jar("THE DIFFERENCE", 0.6, "SAVED")),
 ("After five years, the coffee habit has cost about six thousand dollars.", vs("COFFEE", 6000, "JAR", 6000, "AFTER 5 YEARS")),
 ("That is the price of a used car, poured into paper cups.", one("A USED CAR", "shrug", "box", "CAR")),
 ("This is not about never buying coffee again.", big("NOT NEVER")),
 ("It is about knowing what your small habits really cost.", leaky("SMALL HOLES")),
 ("Pick one daily spend, and multiply it by two hundred and fifty.", big("x 250", "WORK DAYS IN A YEAR")),
 ("If that number shocks you, you just found free money.", count(0, 1320, "FREE MONEY", None, "${:,.0f}", YEL)),
 ("You do not need a bigger salary to find it. You need a closer look.", big("LOOK CLOSER")),
 ("Keep the habits you love. Cut the ones you don't even notice.", two(None, "KEEP", "CUT", "up", "point", divider=True)),
 ("Send this to the friend who always has a coffee in their hand.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
# TYPE: parable
dict(slug="02-the-well-he-dug-twice", TYPE="parable",
 TITLE=["THE WELL HE", "DUG TWICE"], SUBTITLE="WHY STARTING OVER COSTS SO MUCH",
 CAPTION="Stop digging ten shallow wells.", TAGS="#mindset #motivation #discipline #focus #selfimprovement",
 BEATS=[
 ("A man needed water, so he started digging a well.", one("HE STARTED DIGGING", "down")),
 ("After three days, there was no water, so he moved and started again.", calendar("DAY 3", 30, 3)),
 ("The new spot looked better. He dug for three more days.", one("A BETTER SPOT", "point", walk=True)),
 ("Still dry. So he moved again.", big("STILL DRY")),
 ("By the end of the month, he had dug ten holes.", dots(10, "10 HOLES", cols=5)),
 ("Each one was only a few feet deep.", stairs("A FEW FEET EACH", 7, 2, stop=True)),
 ("His neighbour picked one spot, and kept digging for thirty days.", race("30 DAYS, ONE SPOT", 0, 0, 3, 30)),
 ("On day twenty six, he hit water.", count(0, 26, "DAY", None, "{:.0f}", YEL)),
 ("Both men did the same amount of work.", two("SAME WORK", "10 HOLES", "1 WELL", "shrug", "up", rbounce=True)),
 ("Only one of them went deep enough for it to pay off.", bars("DEPTH WINS", 6, growth=1.5)),
 ("Most people do this with businesses, diets and skills.", circle_people("SOUND FAMILIAR?", 5, "YOU")),
 ("They quit right before the part where it starts working.", wave("THE DIP", 0.45, "QUIT HERE")),
 ("Picking a new idea feels like progress. Usually it is just a new shallow hole.", big("NEW IS NOT DEEP")),
 ("Pick one well. Give it ninety days before you judge it.", calendar("90 DAYS", 30, 30)),
 ("Depth is boring for a while. Then it is the only thing that pays.", rocket("THEN IT PAYS")),
 ("Send this to the friend who starts a new plan every Monday.", one("SEND THIS", "point", "phone", hcol=YEL)),
 ]),
]
