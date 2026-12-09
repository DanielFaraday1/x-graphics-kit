"""Before/after histograms (Ali Abdaal's second channel). Story: the new era's videos bunch far to the left of the old
era's. Two histograms of views per upload on one log axis, each era labelled by three of its real thumbnails, the
typical value marked on each, the new era in red glass."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from _kit import kit
V = kit()
d = json.load(open(os.path.join(HERE, "data.json")))
ch = V.channel(d["channel_id"])
ups = d["uploads"]
new = [x for x in ups if V.age_years(x["age_txt"]) < 1 and x["views"] >= 100]
old = [x for x in ups if V.age_years(x["age_txt"]) >= 2]
ERAS = [("2022 to 2024", old, "i", ["sdd4BST87ks", "jOgqIbeLXkE", "GbKo6aSc5mU"], d["two_plus_years_ago"]["n"]),
        ("Since May 2026", new, "r", ["wYFU_ehteGE", "uSfux9xtr5I", "zdT1YNR0Qqk"], d["since_may_2026"]["n"])]

W, rowH, X0, X1 = 920, 250, 20, 900
step = 0.25; nb = 18; bw = (X1 - X0) / nb
counts = {name: V.log_hist([x["views"] for x in vs], 100, step, nb)[1] for name, vs, *_ in ERAS}
mx = max(max(c) for c in counts.values())
g = ov = labels = ""
for k, (name, vs, kind, ids, n) in enumerate(ERAS):
    base = 40 + (k + 1) * rowH
    for i, c in enumerate(counts[name]):
        hh = c / mx * (rowH - 60)
        if c: g += (V.grect(X0 + i * bw + 4, base - hh, bw - 8, hh, 6, "r") if kind == "r" else
                    f'<rect x="{X0 + i * bw + 4:.1f}" y="{base - hh:.1f}" width="{bw - 8:.1f}" height="{hh:.1f}" rx="6" fill="rgba(242,241,236,0.32)"/>')
    g += V.line(X0, base, X1, base, V.HAIR)
    med = V.median([x["views"] for x in vs]); xm = X0 + (math.log10(med) - 2) / step * bw
    g += V.line(xm, base - rowH + 46, xm, base, V.INK, 3)
    red = f"color:{V.RED};" if kind == "r" else ""
    ov += V.label(xm, base - rowH + 26, f'<span style="font-size:40px;font-weight:600;{red}">{V.fmt(med)}</span>', 40)
    labels += (f'<div style="height:{rowH}px;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:14px;">'
               f'<div style="font-size:28px;font-weight:600;{red}">{name}</div><div style="font-size:24px;color:{V.SOFT};margin:4px 0 14px;">{n} videos</div>'
               f'<div style="display:flex;gap:8px;">{"".join(V.tile(i, 118, r=7) for i in ids)}</div></div>')
for v, lab in ((1e3, "1K"), (1e4, "10K"), (1e5, "100K"), (1e6, "1M")):
    g += V.text(X0 + (math.log10(v) - 2) / step * bw, 40 + 2 * rowH + 34, lab, 26, V.DIM, "middle")
left = f'<div style="width:380px;">{V.avatar(ch["avatar"], 56)}<div>{labels}</div></div>'
chart = V.stage(W, 40 + 2 * rowH + 50, V.at(0, 0, V.svg(W, 40 + 2 * rowH + 50, g)) + ov)
V.build(HERE, story="Since May, Ali Abdaal's second channel posts more but each video gets far fewer views.", body=V.row(left, chart, gap=20, align="flex-start"), shows="""Ali Abdaal's second channel. Two histograms of views per upload on one
log axis. Top: 2022 to 2024, dim bars, labelled by three interview thumbnails from that era, with its usual views marked. Bottom: since May 27,
red glass bars bunched to the left, labelled by three of the new solo lessons, with its much lower usual views marked in red.""")
