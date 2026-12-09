"""q450: the two Codie Sanchez videos the post names, as two real YouTube cards. Both were filmed inside a real
business: the junk-removal ride-along (her biggest video of her last 60, 6.2x her normal) and the tree-removal job
(the lowest of the 8 filmed inside a business, 0.4x). Multiple = views / median views of her last 60 long videos
(263,100). Every value is asserted against data.json (YouTube Data API, fetched 2026-11-19).
A first version (two piles, all 8 business thumbnails against all 47 desk thumbnails) was dropped: two of the 47 desk
thumbnails carry censored swear words, and a pile with tiles removed would no longer be the real count.
Run: cd queue/items/q450 && python3 graphic_build.py"""
import json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "graphic-build")
sys.path.insert(0, HERE)
from graphic_common import V, vcard, meta, mult_txt, pill

D = json.load(open(os.path.join(HERE, "data.json")))
biz = [v for v in D["videos"] if v["setting"] == "business"]
assert len(biz) == 8 == D["summary"]["business"]["count"]
A = max(D["videos"], key=lambda v: v["views"]); B = min(biz, key=lambda v: v["views"])
assert A["id"] == "TCEpNv4gUQo" and A["setting"] == "business" and A["x_channel_median"] == 6.2
assert B["id"] == "9-9MeEZcyKk" and B["x_channel_median"] == 0.37
assert 16.5 < A["views"] / B["views"] < 17.5          # the post's "about seventeen times apart"
for v in (A, B):
    assert V.turl(v["id"]).endswith("maxresdefault.jpg"), v["id"]
av = V.channel(D["channel"]["id"])["avatar"]; ch = D["channel"]["title"]
W = 600
ca = vcard(A["id"], A["title"], meta(ch, A["views"], A["published"]), av, W, pl=pill(mult_txt(A["x_channel_median"]), "red", 34, 10), ts=28, ms=24, av=44)
cb = vcard(B["id"], B["title"], meta(ch, B["views"], B["published"]), av, W, pl=pill(mult_txt(B["x_channel_median"]), "ink", 34, 10), glass=False, op=0.5, ts=28, ms=24, av=44)
cap = f'<div style="font-size:34px;font-weight:500;color:{V.INK};margin:0 0 30px 6px;">Both filmed inside a real business.</div>'
body = f'<div><div style="display:flex;gap:80px;align-items:flex-start;">{ca}<div style="padding-top:12px;">{cb}</div></div></div>'
os.makedirs(OUT, exist_ok=True)
V.build(OUT, body,
        story="Two Codie Sanchez videos both filmed inside a real business: one got 6.2x her normal views, the other 0.4x.",
        shows=f"{A['title']} | {meta(ch, A['views'], A['published'])} | {mult_txt(A['x_channel_median'])}\n"
              f"{B['title']} | {meta(ch, B['views'], B['published'])} | {mult_txt(B['x_channel_median'])}")
shutil.copy(os.path.join(OUT, "graphic.png"), os.path.join(HERE, "graphic.png"))
