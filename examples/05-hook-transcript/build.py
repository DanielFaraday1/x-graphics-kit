"""Hook breakdown (Alex Hormozi, "4 Paths"). Story: what the first 20 seconds of a big video actually do.
The video as a real card on the left; its opening lines on the right, one row per timestamp, with the phrases that do
the work tagged in glass: red = the pain or stakes, ink = proof, blue = the promise. Quotes are checked against the
real transcript (transcript.txt, from YouTube's "Show transcript" panel)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from _kit import kit
V = kit()
P = V.phrase
VID = "sL16tsGafcQ"
v = V.video(VID); ch = V.channel(v["channel_id"]); tr = V.transcript(VID, HERE)
rows = V.check_quotes([
    (0,  [P("Poor people stay poor because they want a "), P("fast way to get rich", "red"), P(".")], "Pain"),
    (2,  [P("the richest people that I know pick one of these "), P("four paths", "blue"), P(", play it for a decade")], "Promise"),
    (12, [P("no president, no economy is going to make you rich. "), P("You have to do that for yourself.", "red")], "Pain"),
    (19, [P("how to "), P("pick the right path at the right time for you", "blue")], "Promise"),
], tr)
card = V.vcard(dict(v, avatar=ch["avatar"]), width=500, vt_style="font-size:24px;")
V.build(HERE, story="Hormozi's first 20 seconds name the pain, prove he knows, and promise the answer.", body=V.row(card, V.transcript_rows(rows, width=820, font=30, ts_w=150), gap=70),
        data=dict(video=v, channel=ch, rows=[(r[0], [list(p) for p in r[1]], r[2]) for r in rows]),
        shows=f"""Hormozi's "{v['title']}" ({V.fmt(v['views'])} views) as a video card, beside its first 20 seconds in four timestamped rows.
Tagged in glass: "fast way to get rich" and "You have to do that for yourself." red (the pain), "the richest people that I know" ink (proof),
"four paths" and "pick the right path at the right time for you" blue (the promise).""")
