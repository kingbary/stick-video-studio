# Scene library (`scripts/kit.py`)

Every scene is a function that returns a drawing for one beat. It draws itself in over the beat's length, so short beats look snappy and long beats look calm. Import the ones you use at the top of the batch file:

```python
from kit import one, two, big, count, vs, bars, dots, race, jar, leaky, bridge, stairs, rocket, axe, bamboo, shovels, calendar, circle_people, wave, YEL
```

`header` is a short ALL-CAPS label drawn above the scene (keep it under about 20 characters). Pass `None` for no label.

## People

| Scene | Arguments | Use it for |
|---|---|---|
| `one(header, pose, prop, prop_label, tagtxt, walk, bounce, hcol)` | pose: `stand` `up` `point` `hold` `shrug` `down` `both`; prop: `cup` `phone` `phonecheck` `house` `bag` `jar` `box`; `tagtxt` = a label box above the person | One person doing something. `one("SEND THIS", "point", "phone", hcol=YEL)` is the standard last beat. |
| `two(header, ltag, rtag, lpose, rpose, lprop, rprop, lpl, rpl, divider, rbounce, hcol)` | tags above each person; `divider=True` draws a line between them | Comparisons: today vs future, friend 1 vs friend 2, keep vs cut. |
| `circle_people(header, n, mid)` | n small figures in a ring around a label | "Most people...", the 5 people you spend time with. |

## Numbers

| Scene | Arguments | Use it for |
|---|---|---|
| `big(main, sub, col)` | huge text, optional grey line under it | Naming the idea: `big("LIFESTYLE CREEP")`. Keep `main` under 18 characters. |
| `count(v0, v1, header, sub, fmt, col)` | number counts from v0 to v1; `fmt="{:.0f}"` for plain numbers, default is dollars | Any money or time figure. |
| `vs(lname, lval, rname, rval, header, fmt, rcol)` | two counters side by side | Before/after, him/her, saved/spent. |
| `bars(header, n, growth, flat, arrow_on)` | a bar chart building up | Growth, compounding (`growth=1.27`), spending that follows income (`flat=True`). |
| `dots(n, header, cols, fill_to)` | n dots appear; first `fill_to` are yellow | Counting things: 10 holes, 1 in 5 people. |
| `calendar(header, days, mark, slip)` | grid of days, `mark` days crossed out, `slip` = index of a red one | Streaks, 30-day challenges, work days. |
| `wave(header, dip_at, label_dip)` | a line that rises, dips, then climbs | The dip, the J-curve, results that come late. |

## Challenges and races

| Scene | Arguments | Use it for |
|---|---|---|
| `race(header, a, b, a2, b2, back, winner, tagtxt)` | two figures on a 0-30 track moving from a/b to a2/b2; `winner=True` raises a flag; `back=True` draws a setback arrow | Best-friend challenges, progress over weeks. |

## Metaphor props

| Scene | Arguments | Use it for |
|---|---|---|
| `jar(header, fill, label, who, coins)` | person next to a coin jar filling to `fill` (0-1) | Saving, paying yourself first. |
| `leaky(header, leak, label)` | bucket with drips | Money leaks, habits draining progress. |
| `bridge(header, planks, walk)` | a bridge built plank by plank | Building something step by step. |
| `stairs(header, steps, reach, stop)` | figure climbing steps toward GOAL; `stop=True` stops early | Progress, quitting before the top. |
| `rocket(header, lift)` | a rocket that lifts off | Launch, the hardest part is leaving the ground. |
| `axe(header, sharp)` | figure with an axe and a tree; `sharp=True` sharpening | Work smart vs hard. |
| `bamboo(header, grow, years)` | bamboo that grows only when `grow=True` | Patience, results after years. |
| `shovels(header, crowd, seller)` | a crowd digging and one figure selling shovels | Business ideas, picks-and-shovels thinking. |

## Choosing scenes

- Change the scene every beat. Use 5 or more types per video.
- Put the number on screen at the moment it is spoken (`count`, `vs`).
- Use `big()` for the idea's name, not for every sentence (at most 3 per video).
- Long headers collide with drawings; keep them short.

## Adding a new scene

Write a function in a new file (for example `scripts/myscenes.py`) using the primitives in `engine.py` (`line`, `circle`, `rect`, `text`, `counter`, `tag`, `arrow`, `fig`, `ground`). Each primitive takes the local time `t` and a start time `t0`, so things draw themselves in. The canvas is 1080x1920; keep drawings between y=850 and y=1400 so they don't hit the title (top) or captions (y=1600). Pattern:

```python
from engine import line, circle, text, fig, ground, WHITE, YEL
def ladder(header=None, rungs=6):
    def f(d, t, du):
        ground(d, t, 0)
        for i in range(rungs):
            line(d, t, 440, 1330 - i * 70, 640, 1330 - i * 70, 0.2 + i * 0.1, 0.2)
        fig(d, t, 300, 1330, 0.0, ra=150)
        if header: text(d, t, 540, 800, header, 56, 0.3)
    return f
```

Render one test beat and look at a frame before using a new scene in a batch.
