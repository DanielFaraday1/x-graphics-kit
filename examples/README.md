# Example graphics: the standard

Every new graphic starts by copying the closest example. Each folder has `graphic.png` (the full card),
`graphic-phone.png` (how X shows it on a phone), `data.json` (the real data behind it) and `notes.md`
(the story and what it shows). Look at `graphic.png` before picking.

| Folder | Layout | Use it when the story is… | Code |
|---|---|---|---|
| `01-hit-rate-grid` | every upload as a small thumbnail, hits lit and the rest dim; glass "15 of 87" pill; the biggest hit as a video card with its pill | "N of M" (a hit rate, how rare a breakout is) | `build.py` |
| `02-yearly-glass-range` | one glass range bar per year; peak in red, latest in ink; facepile of the channels behind it | a trend over years across many channels | `build.py` |
| `03-beeswarm-outliers` | every upload as a dot; the one huge video as its real card at its place on the line | "this one is far outside the usual" | `build.py` |
| `04-before-after-histograms` | two histograms, each era labelled by three of its real thumbnails | before vs after a change on one channel | `build.py` |
| `05-hook-transcript` | the video card beside its first 20 seconds; glass tags for the pain, proof and promise | what a hook says and does | `build.py` |
| `06-open-loops` | timestamped opening lines with questions tagged blue; glass markers that open and stay open | why people keep watching | `build.py` |
| `07-video-pair` | two real video cards side by side, one with a red pill, one dimmed | two videos that look alike but did very differently | `graphic_build.py` |
| `10-podium` | a line of cards in upload order, each raised by its score, joined by a line behind them | "one video spiked, the rest sit at 1x" | `more.py` section 10 |
| `11-share-bar` | one bar split into the few hits and the many others | "a few videos brought most of the views" | `more.py` section 11 |
| `12-cumulative` | cumulative views as steps, each big step a real thumbnail with its pill | "a few uploads make the year" | `more.py` section 12 |
| `13-lengths` | columns by video length, each capped by a real video of that length | which video length gets the most views | `more.py` section 13 |
| `14-codie-eight` | a set of thumbnails each placed at its views, each with its pill | how a group of similar videos spread out | `more.py` section 14 |
| `15-codie-settings` | each setting as a glass pill with its result pill | "this choice barely changes results" | `more.py` section 15 |
| `16-subs-vs-views` | scatter with channel avatars as the dots, two highlighted | "same size, very different views" | `more.py` section 16 |
| `17-ali-restart` | a normal video card from each era, side by side | before vs after, the simple version | `more.py` section 17 |
| `18-martell-give-me` | a format as a glass pill over its videos, everything else as dots | "this one format beats everything else" | `more.py` section 18 |
| `19-codie-hero` | one big video card, one pill | the point is about one video | `more.py` section 19 |

Rebuild any of them from the repo root with `python3 examples/<folder>/build.py`, or
`python3 examples/more.py` for 10 to 19. The data is frozen in `data.json`, so a rebuild matches the picture
except where a creator has since changed a thumbnail.
