"""Open loops (Alex Hormozi, "4 Paths"). Story: the opening plants two questions that stay open, which is why people
keep watching. The opening lines as timestamped rows with only the two promises tagged blue, and a glass loop marker
for each beside the text: a dot where the loop opens and a line fading down while it stays open."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from _kit import kit
V = kit()
P = V.phrase
VID = "sL16tsGafcQ"
tr = V.transcript(VID, HERE)
rows = V.check_quotes([
    (0,  [P("Poor people stay poor because they want a fast way to get rich.")]),
    (2,  [P("the richest people that I know pick one of these "), P("four paths", "blue"), P(", play it for a decade")], "Question 1"),
    (12, [P("no president, no economy is going to make you rich. You have to do that for yourself.")]),
    (19, [P("how to "), P("pick the right path at the right time for you", "blue")], "Question 2"),
], tr)
right = V.stage(470, 620, V.at(0, 20, V.loop_marker("Which 4 paths?", 5, 520)) + V.at(220, 270, V.loop_marker("Which path is mine?", 19, 270)) + V.label(150, 590, "both still unanswered", 26, V.DIM))
V.build(HERE, story="Hormozi opens two questions in the first 20 seconds and leaves both unanswered.", body=V.row(V.transcript_rows(rows, width=860, font=30, gap=40, ts_w=170), right, gap=60, align="flex-start"),
        allow=("no real imagery",),   # a pure transcript card: the words are the subject. Pair it with 05 (which has the video card).
        data=dict(video=VID, rows=[(r[0], [list(p) for p in r[1]]) for r in rows], questions=[("Which 4 paths?", 5), ("Which path is mine?", 19)]),
        shows="""The video's first 20 seconds in four timestamped rows, plain except "four paths" and "pick the right path at the right time for you"
in blue glass. Beside them, two blue glass loop markers: Loop one opens at 0:05 and its line runs down past the end, Loop two opens at 0:19.""")
