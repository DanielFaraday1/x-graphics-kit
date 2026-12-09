"""Examples 10 to 19: ten more white graphics (Daniel, 22 Nov 2026: "Can you maybe do 10 or so more graphics?"), fewest marks, real data only.
Run: python3 examples/more.py. Each graphic lands in examples/<nn-name>/. Copy the section closest to your story."""
import json, math, os, statistics as S, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "kit"))
import vizkit as V

EX = HERE
J = lambda p: json.load(open(p))
m = J(os.path.join(EX, "03-beeswarm-outliers/data.json")); MU = m["uploads"]; MCH = m["channel"]
V.add_outliers(MU)
g = J(os.path.join(EX, "01-hit-rate-grid/data.json")); GV = sorted(g["videos"], key=lambda x: x["published"]); GCH = g["channel"]
a = J(os.path.join(EX, "04-before-after-histograms/data.json"))
q = J(os.path.join(HERE, "07-video-pair/data.json")); QV = q["videos"]
CAV = "https://yt3.googleusercontent.com/yFw8DI2FmldbPj4_RJy15oPzxI7oos16H2LLJ62Ow9EtdjwXpSgFbhrFLq5VcBWvTUWTf-ac=s900-c-k-c0x00ffffff-no-rj"
AAV = V.channel(a["channel_id"])["avatar"]
INK, GREY, RED = V.INK, "rgba(242,241,236,0.55)", V.RED


def out(name):
    d = os.path.join(HERE, name); os.makedirs(d, exist_ok=True); return d


def card(vid, title, ch, av, views_txt, w, pill=None, kind="red", dur=None, style="", off=False):
    """Our video card (liquid glass) with the multiplier pill over the thumbnail, top left."""
    p = f'<div style="position:absolute;left:{w*0.03:.0f}px;top:{w*0.03:.0f}px;">{V.pill_html(pill, kind, max(30, int(w*0.075)))}</div>' if pill else ""
    dd = f'<div class="dur" style="font-size:24px;">{dur}</div>' if dur and w >= 400 else ""
    return (f'<div class="lg vcard{" off" if off else ""}" style="width:{w}px;flex:none;{style}"><div class="thumb" style="aspect-ratio:16/9;position:relative;">'
            f'<img src="{V.turl(vid)}">{dd}{p}</div><div class="meta"><div class="vt" style="font-size:{max(24, int(w*0.047))}px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{V.esc(title)}</div>'
            f'<div class="vm"><img src="{av}" style="width:{max(34, int(w*0.07))}px;height:{max(34, int(w*0.07))}px;"><span style="font-size:{max(24, int(w*0.042))}px;">{V.esc(ch)} &middot; {views_txt} views</span></div></div></div>')


def big(txt, size=96, color=INK, weight=500):
    return f'<span style="font-size:{size}px;font-weight:{weight};letter-spacing:-0.03em;line-height:1;color:{color};">{txt}</span>'


def small(txt, size=30, color=GREY):
    return f'<span style="font-size:{size}px;color:{color};">{txt}</span>'


def mult(x):
    return f"{x:.0f}x" if x >= 10 else f"{x:.1f}x"


built = []

# 10 line of cards (Daniel, 23 Nov 2026): his uploads in date order, each card raised by its outlier score so the height
# says why; a solid line joins the card centres BEHIND the cards (nothing extra on a card but its pill); the row runs off
# both edges, so it reads as a slice of a longer channel. Same channel on every card, so the meta shows avatar + views only.
i37 = max(range(len(MU)), key=lambda i: MU[i]["os"] if MU[i]["title"].startswith("Give me 58") else -1)
win = list(reversed(MU[max(0, i37 - 5): i37 + 6]))                       # MU is newest first: oldest -> newest
LW, LG, LY0, LK = 250, 30, 355, 215
def lcard(v):
    # solid backing the card's own shape, so the line behind never shows through the glass (the card itself is unchanged)
    return (f'<div style="border-radius:22px;background:#F2F2F4;"><div class="lg vcard{" off" if v["os"] < 5 else ""}" style="width:{LW}px;flex:none;"><div class="thumb" style="aspect-ratio:16/9;position:relative;">'
            f'<img src="{V.turl(v["id"])}"><div class="dur" style="font-size:24px;">{v["dur"]}</div>'
            f'<div style="position:absolute;left:9px;top:9px;z-index:2;">{V.pill_html(mult(v["os"]), size=34)}</div></div>'
            f'<div class="meta"><div class="vt" style="font-size:24px;">{V.esc(v["title"])}</div>'
            f'<div class="vm"><img src="{MCH["avatar"]}" style="width:34px;height:34px;"><span style="font-size:24px;">{V.fmt(v["views"])} views</span></div></div></div></div>')
pos = [(k * (LW + LG), LY0 - LK * math.log10(max(v["os"], 0.15))) for k, v in enumerate(win)]
path = " ".join(f"{'M' if j == 0 else 'L'}{x + LW / 2:.1f},{y + 150:.1f}" for j, (x, y) in enumerate(pos))
body = f'<svg style="position:absolute;left:0;top:0;overflow:visible;" width="10" height="10"><path d="{path}" stroke="#F2F1EC" stroke-width="5" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>'
body += "".join(V.at(x, y, lcard(v)) for (x, y), v in zip(pos, win))
d = out("10-podium")
V.build(d, V.stage(len(win) * (LW + LG) - LG, 790, body), story="Dan Martell's uploads in order: the line climbs to 37x on one video and falls back to about 1x on the rest.",
        data=dict(window=win, source="examples/03 data.json, fetched 2026-10-12; outlier = views / median of the 30 neighbouring uploads"),
        shows=f"{len(win)} of his uploads in date order as video cards, each raised by its outlier score (log scale), a line joining the card centres behind them, the row running off both edges.")
built.append(d)

# 11 share bar: 15 of Matt Gray's 87 videos brought two thirds of his views
tot = sum(x["views"] for x in GV); hits = [x for x in GV if x["os"] >= 5]; share = sum(x["views"] for x in hits) / tot
seg = sorted(GV, key=lambda x: (x["os"] < 5, -x["views"])); W = 1300; X = 0; svg = ""
for v in seg:
    w = W * v["views"] / tot
    svg += V.grect(X, 0, max(w - 2, 1.2), 120, 10, "r") if v["os"] >= 5 else f'<rect x="{X:.1f}" y="0" width="{max(w - 2, 1.2):.1f}" height="120" rx="6" fill="rgba(242,241,236,0.30)"/>'
    X += w
hw = W * share
body = V.at(0, 140, V.svg(W, 120, svg))
body += V.at(0, 40, f'<div style="display:flex;align-items:center;gap:16px;">{V.avatar(GCH["avatar"], 52)}{big(f"{round(share*100)}%", 72, RED)}{small(f"of his views from {len(hits)} videos", 32, INK)}</div>')
body += V.at(hw + 16, 290, small(f"{len(GV) - len(hits)} other videos", 30), w=W - hw)
for k, v in enumerate(sorted(hits, key=lambda x: -x["views"])[:3]):
    body += V.at(k * 450, 330, card(v["id"], v["title"], "Matt Gray", GCH["avatar"], V.fmt(v["views"]), 400, mult(v["os"])))
d = out("11-share-bar")
V.build(d, V.stage(W, 690, body), story=f"{len(hits)} of Matt Gray's {len(GV)} videos brought {round(share*100)}% of his views.",
        data=dict(total=tot, hits=len(hits), share=share, source="examples/01 data.json, fetched 2026-10-12; hit = 5x+ the median of its 30 neighbours"),
        shows=f"One bar split into his {len(GV)} uploads, each segment's width = its share of his {V.fmt(tot)} total views. The {len(hits)} that took off are red glass on the left; his three biggest as video cards with their outlier pills under the bar.")
built.append(d)

# 12 cumulative views: a few uploads make the year (Matt Gray). No totals: the steps carry real thumbnails with outlier pills
cum = []; c = 0
for v in GV: c += v["views"]; cum.append(c)
W, H = 1300, 520; n = len(GV)
px = lambda i: W * i / (n - 1); py = lambda val: H - H * val / cum[-1]
path = "M" + " L".join(f"{px(i):.1f},{py(cv):.1f}" for i, cv in enumerate(cum))
svg = (f'<path d="{path} L{W},{H} L0,{H} Z" fill="rgba(242,241,236,0.10)"/><path d="{path}" fill="none" stroke="#F2F1EC" stroke-width="3" stroke-linejoin="round"/>'
       f'<line x1="0" y1="{H}" x2="{W}" y2="{H}" stroke="rgba(242,241,236,0.16)"/>')
body = V.at(0, 40, V.svg(W, H, svg))
for v in sorted(GV, key=lambda x: -x["views"])[:3]:
    i = GV.index(v); x, y = px(i), py(cum[i]) + 40
    body += V.at(x - 8, y - 8, f'<div class="gl-red" style="width:16px;height:16px;border-radius:50%;"></div>')
    body += V.at(x + 28, y - 34, V.tile(v["id"], 122, r=9) + f'<div style="position:absolute;left:6px;top:6px;">{V.hpill(mult(v["os"]), "red", 24)}</div>', w=122)
body += V.at(W - 60, 0, V.avatar(GCH["avatar"], 56))
d = out("12-cumulative")
V.build(d, V.stage(W, H + 40, body), story="Matt Gray's views climb in a few big steps, each one a single video that took off.",
        data=dict(cumulative=cum, source="examples/01 data.json, fetched 2026-10-12"),
        shows=f"Running total of views across his {n} uploads in date order, no axis or total. His three biggest videos sit as thumbnails with their outlier pills at the steps they made.")
built.append(d)

# 13 lengths: Dan Martell's views by video length. Columns to scale, each capped by the real video at that length's median
B = [("under 10 min", 0, 10), ("10 to 20 min", 10, 20), ("20 to 40 min", 20, 40), ("over 40 min", 40, 1e9)]
items = []
for lab, lo, hi in B:
    xs = sorted((x for x in MU if lo <= x["length_s"] / 60 < hi), key=lambda x: x["views"])
    items.append((S.median(x["views"] for x in xs), lab, xs[len(xs) // 2]))
win = max(range(4), key=lambda i: items[i][0]); vmax = items[win][0]
CW, GAP, FL, MH = 270, 50, 640, 260; body = ""
for i, (val, lab, v) in enumerate(items):
    x = i * (CW + GAP); h = MH * val / vmax; top = FL - h; hero = i == win
    body += V.at(x + 50, top, f'<div class="{"gl-red" if hero else ""}" style="width:{CW - 100}px;height:{h:.0f}px;border-radius:22px 22px 0 0;{"" if hero else "background:rgba(242,241,236,0.20);"}"></div>')
    body += V.at(x, top - 300, card(v["id"], v["title"], "Dan Martell", MCH["avatar"], v["views_txt"].replace(" views", ""), CW, off=not hero), w=CW, h=290,
                 style="display:flex;align-items:flex-end;")
    body += V.at(x - 20, FL + 22, f'<div style="text-align:center;">{small(lab, 28, INK if hero else GREY)}</div>', w=CW + 40)
d = out("13-lengths")
V.build(d, V.stage(4 * CW + 3 * GAP, FL + 70, body), story="Dan Martell's 20 to 40 minute videos get the most views.",
        data=dict(buckets=[(lab, val, v["id"]) for val, lab, v in items], source="examples/03 data.json, fetched 2026-10-12"),
        shows="Median views per length bucket as columns to scale, each capped by the real video card at that median (its views in the card's own meta line). The winner is red glass; the others' cards dimmed.")
built.append(d)

# 14 Codie: eight videos filmed inside a business, each thumbnail on its views, each with its outlier pill
biz = sorted([x for x in QV if x["setting"] == "business"], key=lambda x: -x["views"])
TW, GAP, FL, MH = 150, 18, 600, 400; body = ""
for i, v in enumerate(biz):
    x = i * (TW + GAP); h = MH * v["views"] / biz[0]["views"]; top = FL - h; hero = i == 0
    body += V.at(x + 10, top, f'<div class="{"gl-red" if hero else ""}" style="width:{TW - 20}px;height:{max(h, 4):.0f}px;border-radius:14px 14px 0 0;{"" if hero else "background:rgba(242,241,236,0.20);"}"></div>')
    body += V.at(x, top - TW * 9 / 16 - 10, V.tile(v["id"], TW, r=9) + f'<div style="position:absolute;left:5px;top:5px;">{V.hpill(mult(v["x_channel_median"]), "red" if v["x_channel_median"] >= 1 else "ink", 24)}</div>', w=TW)
W8 = len(biz) * (TW + GAP) - GAP
body += V.at(0, 40, V.avatar(CAV, 54))
d = out("14-codie-eight")
V.build(d, V.stage(W8, FL + 20, body), story="Eight Codie Sanchez videos filmed inside a business range from 0.4x to 6.2x her normal views.",
        data=dict(videos=biz, source="queue item q450 data.json, YouTube Data API, fetched 2026-11-19"),
        shows="Her 8 business-setting videos (of her last 60) in order of views, each thumbnail on a column to scale with its outlier pill (views / median of her last 60).")
built.append(d)

# 15 Codie: where she films barely moves her results. Each setting as a glass pill, its median outlier score as a pill
summ = q["summary"]; groups = [("business", "Inside a business"), ("desk", "At a desk"), ("street", "On the street")]
body = ""; CWg = 380
for i, (k, lab) in enumerate(groups):
    vs = sorted([x for x in QV if x["setting"] == k], key=lambda x: -x["views"])[:3]
    x = i * (CWg + 70)
    body += V.at(x, 0, f'<div style="display:flex;justify-content:center;">{V.gpill(lab, 34)}</div>', w=CWg)
    stack = "".join(V.at(30 + j * 40, 30 + j * 26, V.tile(v["id"], 260, r=12), style=f"z-index:{3 - j};transform:rotate({(j - 1) * 4}deg);") for j, v in enumerate(vs))
    body += V.at(x, 90, f'<div style="position:relative;width:{CWg}px;height:250px;">{stack}</div>')
    body += V.at(x, 380, f'<div style="display:flex;justify-content:center;">{V.hpill(mult(summ[k]["median_x_channel"]), "ink", 44)}</div>', w=CWg)
d = out("15-codie-settings")
V.build(d, V.stage(3 * CWg + 140, 450, body), story="Where Codie Sanchez films barely changes her results: about 1x her normal views in every setting.",
        data=dict(summary={k: summ[k] for k, _ in groups}, source="queue item q450 data.json, fetched 2026-11-19; setting tagged by hand"),
        shows="Three setting groups from her last 60 videos: each a glass pill over its three biggest thumbnails, with the group's median outlier score as a pill (0.9x, 1.0x, 1.0x).")
built.append(d)

# 16 scatter: subscribers vs typical views, channel avatars as the dots
ch = [c for c in J(os.path.join(HERE, "_data/channels.json"))["channels"] if c["name"] != "Codie Sanchez"]
W, H = 1250, 520
xf = V.logs(30_000, 3e7, 0, W); yf = lambda v: H - (math.log10(v) - math.log10(5_000)) / (math.log10(5e6) - math.log10(5_000)) * H
svg = f'<line x1="0" y1="{H}" x2="{W}" y2="{H}" stroke="rgba(242,241,236,0.16)"/><line x1="0" y1="0" x2="0" y2="{H}" stroke="rgba(242,241,236,0.16)"/>'
for t, lab in ((1e5, "100K"), (1e6, "1M"), (1e7, "10M")):
    svg += V.text(xf(t), H + 40, lab, 24, "rgba(242,241,236,0.5)", "middle", 400)
body = V.at(0, 40, V.svg(W, H + 60, svg))
hi = {"GaryVee", "Chris Williamson"}
for c in ch:
    x, y = xf(c["subs"]), yf(c["typical"]) + 40; s = 64 if c["name"] in hi else 46
    body += V.at(x - s / 2, y - s / 2, V.avatar(c["avatar"], s, style=f'box-shadow:0 0 0 {4 if c["name"] in hi else 2}px {"#F0463C" if c["name"] in hi else "#fff"},0 10px 20px -8px rgba(0,0,0,.25);'))
    if c["name"] in hi:
        lx = x - 330 if c["name"] == "Chris Williamson" else x + 44
        body += V.at(lx, y - (78 if c["name"] == "Chris Williamson" else 30), f'<div style="text-align:{"right" if c["name"] == "Chris Williamson" else "left"};">{small(c["name"], 26, INK)}<div>{small(V.fmt(c["typical"]) + " views", 26, RED)}</div></div>', w=290)
body += V.at(W - 200, H + 84, small("subscribers", 24), w=200, style="text-align:right;")
body += V.at(14, 0, small("views per video", 24))
d = out("16-subs-vs-views")
gv = next(c for c in ch if c["name"] == "GaryVee"); cw = next(c for c in ch if c["name"] == "Chris Williamson")
V.build(d, V.stage(W, H + 120, body), story=f"GaryVee and Chris Williamson have about the same subscribers, but Chris gets {cw['typical'] / gv['typical']:.0f}x the views.",
        data=dict(channels=ch, source="_data/channels.json (vizkit logged-out endpoints)"),
        shows="15 business channels as their avatars: subscribers across (log), typical views per video up (log, median of last 30 long-form uploads). GaryVee and Chris Williamson highlighted.", allow=("jargon",))
built.append(d)

# 17 Ali: the restart. The upload at each era's median, as his normal video cards: views shown the YouTube way
ups = a["uploads"]
old_e = [x for x in ups if V.age_years(x["age_txt"]) >= 2]; new_e = [x for x in ups if V.age_years(x["age_txt"]) < 1 and x["views"] >= 100]
def at_median(L, avoid=()):
    med = S.median(x["views"] for x in L)
    return sorted((x for x in L if x["id"] not in avoid), key=lambda x: abs(x["views"] - med))[0]
vo = at_median(old_e); vn = at_median(new_e, avoid=("wYFU_ehteGE", "ZQstJwXPaLU"))
CW = 520
body = V.at(0, 0, card(vo["id"], vo["title"], "Ali Abdaal", AAV, V.fmt(vo["views"]), CW))
body += V.at(CW + 160, 0, card(vn["id"], vn["title"], "Ali Abdaal", AAV, V.fmt(vn["views"]), CW))
body += V.at(CW + 40, 120, '<svg width="80" height="40" viewBox="0 0 80 40"><path d="M6 20 L70 20 M58 8 L72 20 L58 32" stroke="#F2F1EC" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
body += V.at(0, 478, f'<div style="text-align:center;">{small("2022 to 2024", 28)}</div>', w=CW)
body += V.at(CW + 160, 478, f'<div style="text-align:center;">{small("since May 2026", 28, RED)}</div>', w=CW)
d = out("17-ali-restart")
V.build(d, V.stage(2 * CW + 160, 520, body), story="Ali Abdaal's second channel: a normal video got 27K views before the restart and 4.4K after it.",
        data=dict(old=vo, new=vn, source="examples/04 data.json, fetched 2026-10-12; each card is the upload at its era's median views"),
        shows=f"Two of his video cards, unchanged: the upload at the median of 2022 to 2024 ({V.fmt(vo['views'])} views) and the upload at the median since May 2026 ({V.fmt(vn['views'])} views), an arrow between, the era under each.")
built.append(d)

# 18 Martell: the "Give me N seconds" format as a pill, its six videos with their outlier pills, everything else as dots
sp = sorted([x for x in MU if x["length_s"] < 120 and x["title"].lower().startswith("give me")], key=lambda x: -x["views"])
rest = [x for x in MU if x not in sp]
TW = 220; G = 16
tiles = ""
for n_, v in enumerate(sp):
    tx, ty = (n_ % 3) * (TW + G), (n_ // 3) * (TW * 9 / 16 + G)
    tiles += V.at(tx, ty, V.tile(v["id"], TW, r=12) + f'<div style="position:absolute;left:10px;top:10px;">{V.hpill(mult(v["os"]), "red" if v["os"] >= 1 else "ink", 30)}</div>', w=TW)
GW = 3 * TW + 2 * G; GH = 2 * (TW * 9 / 16) + G
dots = "".join('<span style="display:inline-block;width:13px;height:13px;border-radius:50%;margin:3.5px;background:#C4C5CB;"></span>' for _ in rest)
body = V.at(0, 0, f'<div style="display:flex;justify-content:center;">{V.gpill("Give me N seconds", 40)}</div>', w=GW)
body += V.at(0, 100, f'<div style="position:relative;width:{GW}px;height:{GH:.0f}px;">{tiles}</div>')
body += V.at(GW + 140, 0, f'<div style="display:flex;justify-content:center;">{V.gpill(f"His other {len(rest)} videos", 40)}</div>', w=560)
body += V.at(GW + 140, 100 + (GH - 300) / 2, f'<div style="width:560px;line-height:0;">{dots}</div>')
d = out("18-martell-give-me")
V.build(d, V.stage(GW + 700, 100 + GH, body), story="Four of Dan Martell's six Give me N seconds videos took off, far above everything else he posts.",
        data=dict(special=sp, source="examples/03 data.json, fetched 2026-10-12; pills = views / median of the 30 neighbouring uploads"),
        shows=f"The format as a glass pill over his {len(sp)} 'Give me N seconds' thumbnails, each with its outlier pill; his other {len(rest)} uploads as one grey dot each under a matching pill.")
built.append(d)

# 19 hero: Codie's biggest video, one card, one pill
A = next(x for x in QV if x["id"] == "TCEpNv4gUQo")
body = V.at(0, 70, card(A["id"], A["title"], "Codie Sanchez", CAV, "1.6M", 700, "6.2x", dur=A["dur"]))
for k, vid in enumerate(["MkP37sMi4KY", "yBefMa8LydA"]):
    v = next(x for x in QV if x["id"] == vid)
    body += V.at(740, k * 365, card(v["id"], v["title"], "Codie Sanchez", CAV, V.fmt(v["views"]), 420, f'{v["x_channel_median"]:.1f}x', kind="ink", off=True))

d = out("19-codie-hero")
V.build(d, V.stage(1160, 700, body), story="Codie Sanchez's gas station video got 6.2x her normal views; her usual videos sit at 1x.",
        data=dict(video=A, typical=263100, source="queue item q450 data.json, fetched 2026-11-19"),
        shows="One big video card with its outlier pill (views / the median of her last 60 long videos, 263,100), beside two of her ordinary videos at 1.0x, smaller and dimmed.")
built.append(d)
print("\n".join(built))
