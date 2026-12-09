"""Hit-rate grid (Matt Gray, "15 of 87"). Story: one creator's breakouts are a few lit tiles in a wall of dim ones.
Every upload in the window as a thumbnail in date order: the 5x+ outliers lit, the rest dimmed. The count in a glass
pill above, the biggest hit as a full video card beside it with the channel's typical views as its one note."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from _kit import kit
V = kit()
D = os.path.join(HERE, "data.json")

def fetch(name="Matt Gray", since="2025-10-01"):
    """How the data was found: every long-form upload, exact views and dates, outlier score vs its 30 neighbours."""
    ch = V.channel(name); ups = V.uploads(ch["id"])
    rows = [dict(V.video(u["id"]), length_s=u["length_s"]) for u in ups]
    rows.sort(key=lambda r: r["published"]); V.add_outliers(rows)
    vids = [dict(id=r["id"], title=r["title"], views=r["views"], os=r["os"], published=r["published"], length_s=r["length_s"])
            for r in rows if r["published"] >= since]
    json.dump(dict(channel=ch, videos=vids, source="vizkit (YouTube logged-out endpoints)", fetched=V.TODAY), open(D, "w"), indent=1)

if not os.path.exists(D): fetch()
d = json.load(open(D)); ch = d["channel"]; L = d["videos"]
hits = [v for v in L if v["os"] and v["os"] >= 5]
hero = max(hits, key=lambda v: v["views"])
typical = V.median([v["views"] for v in L])

left = V.col(V.row(V.gpill(f"{len(hits)} of {len(L)}", 44), f'<span style="font-size:34px;color:{V.INK};">videos took off</span>', gap=22), V.grid([v["id"] for v in L], {v["id"] for v in hits}, cols=10, w=94, gap=7))
card = V.vcard(dict(hero, channel=ch["name"], avatar=ch["avatar"]), width=580, pill=f"{hero['os']:.0f}x")
V.build(HERE, story=f"Only {len(hits)} of {ch['name']}'s {len(L)} videos took off, and his biggest got {hero['os']:.0f}x his normal views.", body=V.row(left, card, gap=64), shows=f"""Every {ch['name']} long-form upload in the window as {len(L)} thumbnails in date order. The {len(hits)} that got 5x+ his
normal views are lit, the rest dimmed, under a glass pill "{len(hits)} of {len(L)}". Beside it, his biggest hit as a video card:
"{hero['title']}", {V.fmt(hero['views'])} views, with its outlier pill ({hero["os"]:.0f}x: views over the median of its 30 neighbouring uploads).""")
