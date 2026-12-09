"""Yearly glass range bars ("16x" then "9x"). Story: the gap between a channel's best and worst videos peaked in 2021
and shrank. One bar per year spanning the 10th to 90th percentile outlier score on a log axis, the peak year in red
glass, the latest in ink glass, each with its spread in a matching chip. The channels in the data as a facepile."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from _kit import kit
V = kit()
d = json.load(open(os.path.join(HERE, "data.json"))); rows = d["rows"]
peak = max(rows, key=lambda r: r["spread"]); last = rows[-1]

W, y0, y1, X0 = 1240, 70, 560, 40
lo, hi = math.log10(0.2), math.log10(8)
py = lambda r: y1 - (y1 - y0) * (math.log10(r) - lo) / (hi - lo)
cw = (W - X0) / len(rows)
s = ""
for i, r in enumerate(rows):
    cx = X0 + cw * (i + .5); top, bot = py(r["p90"]), py(r["p10"])
    kind = "red" if r is peak else ("ink" if r is last else None)
    s += V.at(cx - 36, top, "", w=72, h=bot - top, cls=f"gl-{kind}" if kind else "",
              style="border-radius:36px;" + ("" if kind else "background:rgba(242,241,236,0.20);"))
    s += V.label(cx, top - 44, V.hpill(f"{r['spread']:.0f}x", kind, 42) if kind else f'<span style="font-size:38px;font-weight:600;color:{V.SOFT};">{r["spread"]:.0f}x</span>', 42, V.INK)
    s += V.label(cx, y1 + 44, str(r["year"]), 26, V.INK if kind else V.DIM)
faces = V.facepile([c["avatar"] for c in d["channels"].values()], 46)
s += V.at(0, y1 + 92, f'<div style="display:flex;justify-content:center;align-items:center;">{faces}</div>', w=W, h=56)
V.build(HERE, story="The gap between a channel's best and worst videos peaked in 2021 and has shrunk since.", body=V.stage(W, 720, s), shows=f"""Six glass range bars, {rows[0]['year']} to {last['year']}, each spanning the typical worst-to-best outlier
score that year on a log axis with a dashed 1x line. {peak['year']} is red glass with a "{peak['spread']:.0f}x" chip; {last['year']} is ink glass
with "{last['spread']:.0f}x". The {len(d['channels'])} channels behind the {last['year']} bar sit under the axis as a facepile.""")
