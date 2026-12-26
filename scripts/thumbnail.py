"""Vertical (1080x1920) JPG thumbnail for one video: 2-3 huge words over one finished drawing.

Optional per video in the batch file:
  THUMB=dict(lines=["PAYING $50?", "IT'S A TRAP"], scene=leaky(None))   # last line is yellow
Without THUMB it uses TITLE and the first beat's scene. Pass header=None in thumbnail scenes.
"""
from PIL import Image, ImageDraw
import kit
from engine import W, H, FB, WHITE, YEL, font

MARGIN = 70
TOP, BOTTOM = 270, 1560   # keep clear of the edges, where apps crop or overlay text
MAX_BYTES = 2_000_000

def _fit(d, s, biggest=230):
    size = biggest
    while size > 60 and d.textlength(s, font=font(FB, size)) > W - 2 * MARGIN: size -= 4
    return size

def make(v, out):
    th = v.get("THUMB") or {}
    lines = th.get("lines") or v["TITLE"]
    scene = th.get("scene") or v["BEATS"][0][1]
    img = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(img)
    y = TOP
    for i, s in enumerate(lines):
        size = _fit(d, s)
        d.text((W / 2, y), s, font=font(FB, size), fill=YEL if i == len(lines) - 1 else WHITE, anchor="mt")
        y += int(size * 1.0) + 24
    # draw the finished scene on its own canvas, trim it, then enlarge it into the space left
    art = Image.new("RGB", (W, H), (0, 0, 0))
    ground, kit.ground = kit.ground, lambda *a, **k: None   # the full-width ground line would keep the figures small
    try: scene(ImageDraw.Draw(art), 6.0, 6.0)
    finally: kit.ground = ground
    box = art.getbbox()
    if box:
        art = art.crop(box); top = y + 60
        k = min((W - 2 * MARGIN) / art.width, (BOTTOM - top) / art.height, 2.2)
        art = art.resize((int(art.width * k), int(art.height * k)), Image.LANCZOS)
        img.paste(art, ((W - art.width) // 2, top + (BOTTOM - top - art.height) // 2))
    for q in (93, 85, 75):
        img.save(out, quality=q)
        with open(out, "rb") as f:
            if len(f.read()) < MAX_BYTES: break
    return out
