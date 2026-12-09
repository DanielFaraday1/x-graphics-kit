"""Free YouTube data with no API key: YouTube's own logged-out web endpoints (innertube).

    import yt_free as F
    F.search("alex hormozi", n=20)        -> [{id, title, channel, channel_id, views, views_txt, age_txt, dur}]
    F.panel("VIDEO_ID")                   -> the logged-out suggested panel, same fields (views parsed from text)
    F.video("VIDEO_ID")                   -> {id, title, channel, channel_id, views, length_s, published, keywords}
    F.uploads("UC...", n=60)              -> a channel's long-form uploads, newest first, [{id, title, views, age_txt, dur}]
    F.median_views(rows)                  -> median of the views field

Everything is cached on disk (graphics/cache/yt_free/) so re-runs are free and stable. Views from search and panels
are YouTube's rounded text ("1.2M views"); `video()` gives the exact count. Panels and searches are as served today.
"""
import hashlib
import json
import os
import re
import statistics
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache", "yt_free")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36"
CTX = {"client": {"clientName": "WEB", "clientVersion": "2.20260922.06.00", "hl": "en", "gl": "US"}}


def _cached(key, fn, fresh=False):
    os.makedirs(CACHE, exist_ok=True)
    fp = os.path.join(CACHE, hashlib.sha1(key.encode()).hexdigest()[:20] + ".json")
    if os.path.exists(fp) and not fresh:
        return json.load(open(fp))
    out = fn()
    json.dump(out, open(fp, "w"))
    return out


def _post(endpoint, body, tries=4):
    body = dict(body, context=CTX)
    for i in range(tries):
        try:
            req = urllib.request.Request(f"https://www.youtube.com/youtubei/v1/{endpoint}?prettyPrint=false",
                                         data=json.dumps(body).encode(),
                                         headers={"User-Agent": UA, "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def _walk(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                yield v
            yield from _walk(v, key)
    elif isinstance(o, list):
        for v in o:
            yield from _walk(v, key)


def _text(t):
    if not t:
        return ""
    if "simpleText" in t:
        return t["simpleText"]
    return "".join(r.get("text", "") for r in t.get("runs", []))


def num(s):
    """'1.2M views' -> 1200000; '15,203 views' -> 15203."""
    s = (s or "").replace(",", "").strip()
    m = re.match(r"([\d.]+)\s*([KMB]?)", s)
    if not m:
        return 0
    return int(float(m.group(1)) * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(2)])


def _from_video_renderer(v):
    cid = ""
    for be in _walk(v.get("ownerText", {}), "browseId"):
        cid = be
        break
    vt = _text(v.get("viewCountText")) or _text(v.get("shortViewCountText"))
    return dict(id=v.get("videoId"), title=_text(v.get("title")), channel=_text(v.get("ownerText") or v.get("longBylineText")),
                channel_id=cid, views_txt=vt, views=num(vt), age_txt=_text(v.get("publishedTimeText")),
                dur=_text(v.get("lengthText")))


def _from_lockup(lk):
    md = lk.get("metadata", {}).get("lockupMetadataViewModel", {})
    rows = [[p.get("text", {}).get("content", "") for p in r.get("metadataParts", [])]
            for r in md.get("metadata", {}).get("contentMetadataViewModel", {}).get("metadataRows", [])]
    cid = ""
    for be in _walk(md.get("image", {}), "browseId"):
        cid = be
        break
    if rows and rows[0] and re.search(r"views?$|watching$", rows[0][0]):
        rows = [[""]] + rows  # a channel's own tab has no channel row: the first row is already views and age
    vt = rows[1][0] if len(rows) > 1 and rows[1] else ""
    return dict(id=lk.get("contentId"), title=md.get("title", {}).get("content", ""),
                channel=(rows[0][0] if rows and rows[0] else ""), channel_id=cid, views_txt=vt, views=num(vt),
                age_txt=(rows[1][1] if len(rows) > 1 and len(rows[1]) > 1 else ""), dur="")


def search(q, n=20, fresh=False):
    """Top results of a YouTube search (videos only), as served logged out today."""
    def run():
        d = _post("search", {"query": q})
        out = [_from_video_renderer(v) for v in _walk(d, "videoRenderer")]
        out += [_from_lockup(lk) for lk in _walk(d, "lockupViewModel") if lk.get("contentType") == "LOCKUP_CONTENT_TYPE_VIDEO"]
        seen, res = set(), []
        for r in out:
            if r["id"] and r["id"] not in seen:
                seen.add(r["id"])
                res.append(r)
        return res
    return _cached("search:" + q, run, fresh)[:n]


def panel(vid, fresh=False):
    """The logged-out suggested panel beside a video, in order."""
    def run():
        d = _post("next", {"videoId": vid})
        sec = d.get("contents", {}).get("twoColumnWatchNextResults", {}).get("secondaryResults", {})
        out = [_from_lockup(lk) for lk in _walk(sec, "lockupViewModel") if lk.get("contentType") == "LOCKUP_CONTENT_TYPE_VIDEO"]
        out += [_from_video_renderer(v) for v in _walk(sec, "compactVideoRenderer")]
        return [r for r in out if r["id"]]
    return _cached("panel:" + vid, run, fresh)


def video(vid, fresh=False):
    """Exact stats for one video from the player endpoint."""
    def run():
        d = _post("player", {"videoId": vid})
        vd = d.get("videoDetails", {})
        mf = d.get("microformat", {}).get("playerMicroformatRenderer", {})
        return dict(id=vid, title=vd.get("title", ""), channel=vd.get("author", ""), channel_id=vd.get("channelId", ""),
                    views=int(vd.get("viewCount", 0) or 0), length_s=int(vd.get("lengthSeconds", 0) or 0),
                    published=(mf.get("publishDate") or "")[:10], keywords=vd.get("keywords", []))
    return _cached("video:" + vid, run, fresh)


def uploads(channel_id, n=60, long_only=True, fresh=False):
    """A channel's uploads from its Videos tab (long-form), newest first, with rounded view counts."""
    def run():
        d = _post("browse", {"browseId": channel_id, "params": "EgZ2aWRlb3PyBgQKAjoA"})
        rows = [_from_video_renderer(v) for v in _walk(d, "videoRenderer")]
        rows += [_from_lockup(lk) for lk in _walk(d, "lockupViewModel") if lk.get("contentType") == "LOCKUP_CONTENT_TYPE_VIDEO"]
        token = next(iter(_walk(d, "continuationCommand")), {}).get("token")
        pages = 0
        while token and len(rows) < 300 and pages < 10:
            c = _post("browse", {"continuation": token})
            new = [_from_video_renderer(v) for v in _walk(c, "videoRenderer")]
            new += [_from_lockup(lk) for lk in _walk(c, "lockupViewModel") if lk.get("contentType") == "LOCKUP_CONTENT_TYPE_VIDEO"]
            if not new:
                break
            rows += new
            token = next(iter(_walk(c, "continuationCommand")), {}).get("token")
            pages += 1
        seen, out = set(), []
        for r in rows:
            if r["id"] and r["id"] not in seen:
                seen.add(r["id"])
                out.append(r)
        return out
    rows = _cached("uploads:" + channel_id, run, fresh)
    return rows[:n] if n else rows


def median_views(rows):
    v = [r["views"] for r in rows if r.get("views")]
    return statistics.median(v) if v else 0
