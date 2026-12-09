"""Beeswarm, fewest marks (Daniel, 22 Nov 2026: "far too much text and convolution"). Story: one 58-second video sits
miles to the right of everything else Dan Martell makes. Every upload is a dot on a log views axis (no axis drawn);
a hairline marks his typical; the biggest video is its own real thumbnail at its place on the line. Two numbers, no words."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from _kit import kit
V = kit()
d = json.load(open(os.path.join(HERE, "data.json"))); ch = d["channel"]; u = d["uploads"]
V.add_outliers(u)
top = max(u, key=lambda x: x["views"])
rest = [x for x in u if x is not top and x["views"]]
typical = V.median([x["views"] for x in u if x["views"]])
W, y0 = 1360, 230
xf = V.logs(800, 2.4e7, 0, W - 200)
g = "".join(V.circle(x, y, 5.5, "rgba(242,241,236,0.30)") for x, y in V.beeswarm(sorted(x["views"] for x in rest), xf, y0, r=5.5, gap=1.6))
tx = xf(typical)
g += V.line(tx, y0 - 110, tx, y0 + 110, V.INK, 1.5)
TW = 300; hx = xf(top["views"])
CW = 400
ov = V.at(hx - CW / 2, y0 - 175, V.vcard(dict(top, channel=ch["name"], avatar=ch["avatar"]), width=CW, pill=f'{top["os"]:.0f}x'))
V.build(HERE, story=f"One 58-second Dan Martell video got {top['os']:.0f}x his normal views, far outside everything else he posts.",
        body=V.stage(W, 480, V.at(0, 0, V.svg(W, 480, g)) + ov),
        shows=f"""{len(u)} {ch['name']} long-form uploads as a beeswarm on a log views axis (axis not drawn). A hairline at his median
({V.fmt(typical)} views), unlabelled. His biggest video, "{top['title']}" ({top['dur']}, {V.fmt(top['views'])} views), is drawn as its real thumbnail
as his normal video card at its own place on the line, with its outlier pill (views / median of its 30 neighbouring uploads).""")
