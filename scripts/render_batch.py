"""Render a day's batch of stick-figure videos and write the posting sheet.

Usage:
  python3 render_batch.py BATCH.py OUTDIR            # render every video in the batch
  python3 render_batch.py BATCH.py OUTDIR --only 3   # render just video 3 (1-based)
  python3 render_batch.py BATCH.py OUTDIR --check    # check scripts only, render nothing
  python3 render_batch.py BATCH.py OUTDIR --thumbs   # make only the thumbnails (seconds)
Options: --handle @name   (small grey handle at the bottom)
         --history FILE   (topics already used; default OUTDIR/../topic-history.txt)

BATCH.py defines VIDEOS = [dict(slug, TITLE=[..], SUBTITLE, CAPTION, TAGS, TYPE, BEATS=[(sentence, scene), ...]), ...]
Scenes come from kit.py (see references/scene-library.md).
"""
import sys, os, csv, types, argparse, importlib.util, datetime, re

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

def load(path):
    spec = importlib.util.spec_from_file_location("batch", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.VIDEOS

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower()).strip()

def check(videos, history):
    """Originality and length checks. Returns a list of problems (empty = fine)."""
    probs = []; seen_titles = set(); hooks = set(); used = {norm(h) for h in history}
    for n, v in enumerate(videos, 1):
        title = " ".join(v["TITLE"]); words = sum(len(s.split()) for s, _ in v["BEATS"])
        est = 0.6 + 0.8 + sum(max(1.6, len(s.split()) / 3.1) + 0.75 for s, _ in v["BEATS"])  # Piper speaks ~3.1-3.4 words/s
        if est < 61: probs.append(f"{n} {v['slug']}: about {est:.0f}s ({words} words). TikTok Creator Rewards needs 1 minute+. Add beats (aim 175-200 words, 15-17 beats).")
        if est > 170: probs.append(f"{n} {v['slug']}: about {est:.0f}s. Keep Shorts under 3 minutes; 60-90s is the sweet spot.")
        if norm(title) in seen_titles or norm(title) in used: probs.append(f"{n} {v['slug']}: title already used ({title}). Pick a new topic.")
        seen_titles.add(norm(title))
        hook = norm(v["BEATS"][0][0])[:40]
        if hook in hooks: probs.append(f"{n} {v['slug']}: opening line repeats another video's hook.")
        hooks.add(hook)
        scenes = {getattr(fn, "__qualname__", str(fn)).split(".")[0] for _, fn in v["BEATS"]}
        if len(scenes) < 4: probs.append(f"{n} {v['slug']}: only {len(scenes)} scene types. Use at least 4 different scenes so videos don't look identical.")
        for key in ("CAPTION", "TAGS"):
            if not v.get(key): probs.append(f"{n} {v['slug']}: missing {key}.")
    types_ = [v.get("TYPE", "?") for v in videos]
    for t in set(types_):
        if types_.count(t) > max(3, len(videos) // 3 + 1): probs.append(f"Too many '{t}' videos in one batch ({types_.count(t)}). Mix the formats.")
    return probs

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("batch"); ap.add_argument("outdir")
    ap.add_argument("--only", type=int); ap.add_argument("--check", action="store_true"); ap.add_argument("--thumbs", action="store_true")
    ap.add_argument("--handle", default=""); ap.add_argument("--history")
    a = ap.parse_args()
    videos = load(a.batch); os.makedirs(a.outdir, exist_ok=True)
    if a.thumbs:
        import thumbnail
        for n, v in enumerate(videos, 1):
            if not a.only or n == a.only: print("thumbnail:", thumbnail.make(v, os.path.join(a.outdir, v["slug"] + ".jpg")))
        return
    hist_path = a.history or os.path.join(os.path.dirname(os.path.abspath(a.outdir)), "topic-history.txt")
    history = open(hist_path).read().splitlines() if os.path.exists(hist_path) else []
    probs = check(videos, history)
    print("CHECK:", "all good" if not probs else "\n  " + "\n  ".join(probs))
    if a.check: return
    import engine, thumbnail
    print("voice:", engine.VOICE or "none found -> silent videos + .voiceover.txt scripts")
    rows = []
    for n, v in enumerate(videos, 1):
        if a.only and n != a.only: continue
        sc = types.SimpleNamespace(TITLE=v["TITLE"], SUBTITLE=v["SUBTITLE"], BEATS=v["BEATS"], HANDLE=a.handle)
        out = os.path.join(a.outdir, v["slug"] + ".mp4")
        dur = engine.render(sc, out, seed=n)
        thumbnail.make(v, os.path.join(a.outdir, v["slug"] + ".jpg"))
        flag = "" if dur >= engine.MIN_TIKTOK else "  <-- under 1 min, won't earn on TikTok Creator Rewards"
        print(f"{n:2d} {v['slug']}  {dur:.1f}s{flag}")
        rows.append(dict(n=n, file=v["slug"] + ".mp4", thumbnail=v["slug"] + ".jpg", seconds=round(dur, 1), type=v.get("TYPE", ""), title=" ".join(v["TITLE"]),
                         on_screen=" / ".join(v["TITLE"]) + " | " + v["SUBTITLE"], caption=v["CAPTION"], hashtags=v["TAGS"], status="ready - not posted"))
    if rows:
        with open(os.path.join(a.outdir, "posting-sheet.csv"), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        with open(os.path.join(a.outdir, "captions-and-hashtags.md"), "w") as f:
            f.write(f"# Batch {datetime.date.today()}: {len(rows)} videos, not posted\n\n")
            for r in rows:
                f.write(f"## {r['file']} ({r['seconds']}s)\n**Thumbnail:** {r['thumbnail']}\n\n**On screen:** {r['on_screen']}\n\n**Caption:**\n\n{r['caption']} {r['hashtags']}\n\n")
        with open(hist_path, "a") as f:
            for r in rows: f.write(r["title"] + "\n")
    print("done:", a.outdir)

if __name__ == "__main__":
    main()
