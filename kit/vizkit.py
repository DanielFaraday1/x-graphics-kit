"""vizkit: the one shared kit for content graphics. Every graphic is built with it.

It gathers the helpers behind Daniel's reference graphics (the Matt Gray "15 of 87" grid, the Dan Martell beeswarm,
the Ali Abdaal histograms, the yearly glass range bars, the transcript hook), which used to live in separate lane
folders and so never reached new work. See examples/ for each one rebuilt on this kit.

    import os, sys
    HERE = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, <x-graphics-kit>/kit)    # or use examples/_kit.py, which finds it
    import vizkit as V

    ch = V.channel("Dan Martell")                     # handle, name or UC id -> {id, name, subs_txt, avatar}
    ups = V.uploads(ch["id"])                         # long-form Videos tab, newest first, with dur and length_s
    V.add_outliers(ups)                               # views / median of the 30 neighbours, as "os"
    body = V.chan(ch["name"], ch["avatar"]) + ...     # build the card from real thumbnails, avatars and video cards
    V.build(HERE, body, data=dict(...), shows="What it shows ...")   # lint -> render -> graphic.png, data.json, notes

Data: free logged-out YouTube endpoints through yt_free.py, cached in kit/cache/ (re-runs are free and stable).
Images: real thumbnails (maxres -> sd -> hq, never the grey placeholder) and =s900 channel avatars.
Everything visual uses the house template: dot-grid background, YouTube Sans Dark, ink, 42% dim, glass red highlights.
"""
import html as _html, json, math, os, re, shutil, statistics, sys, time, urllib.request

_G = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _G)
import cardkit as K  # noqa: E402
import yt_free as F  # noqa: E402

INK = "#F2F1EC"; DIM = "rgba(242,241,236,0.42)"; SOFT = "rgba(242,241,236,0.55)"; FAINT = "rgba(242,241,236,0.10)"
HAIR = "rgba(242,241,236,0.16)"; RED = "#F0463C"
TODAY = time.strftime("%Y-%m-%d")
_CACHE = os.path.join(_G, "cache")
os.makedirs(_CACHE, exist_ok=True)
for _f in ("channels.json", "videos.json", "thumbq.json", "maxres_ok.json"):   # first run: start from the shipped seed
    _seed = os.path.join(_G, "cache-seed", _f)
    if os.path.exists(_seed) and not os.path.exists(os.path.join(_CACHE, _f)): shutil.copy(_seed, os.path.join(_CACHE, _f))
esc = K.esc


def _jcache(name):
    fp = os.path.join(_CACHE, name)
    return fp, (json.load(open(fp)) if os.path.exists(fp) else {})


def _jsave(fp, updates):
    """Merge updates into a shared cache file under a lock and write it atomically, so builds running in parallel
    never drop each other's entries or leave a half-written file."""
    import fcntl
    with open(fp + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        db = json.load(open(fp)) if os.path.exists(fp) else {}
        db.update(updates)
        tmp = f"{fp}.{os.getpid()}.tmp"
        json.dump(db, open(tmp, "w"), indent=0)
        os.replace(tmp, fp)


# ============================== numbers ==============================
def fmt(n):
    """6072398 -> 6.1M, 18200 -> 18K, 4400 -> 4.4K."""
    n = float(n)
    for d, s in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if n >= d:
            x = n / d + 1e-9
            return (f"{x:.1f}".rstrip("0").rstrip(".") if x < 10 or (s == "M" and x < 100) else f"{x:.0f}") + s
    return f"{int(n)}"


def median(xs):
    xs = [x for x in xs if x]
    return statistics.median(xs) if xs else 0


def dur(s):
    s = int(s); h, m, sec = s // 3600, s % 3600 // 60, s % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"


def age_years(t):
    """YouTube's age text ("3 weeks ago", "2 years ago") in years."""
    m = re.search(r"(\d+)\s+(second|minute|hour|day|week|month|year)", t or "")
    if not m: return 0
    k = {"second": 0, "minute": 0, "hour": 0, "day": 1, "week": 7, "month": 30.4, "year": 365}[m.group(2)]
    return int(m.group(1)) * k / 365


# ============================== data ==============================
def channel(q):
    """A channel from a UC id, an @handle or a name: {id, name, subs_txt, subs, videos_txt, avatar (=s900)}."""
    fp, db = _jcache("channels.json")
    if q in db: return db[q]
    cid = q if re.match(r"^UC[\w-]{22}$", q) else None
    if not cid and q.startswith("@"):
        page = urllib.request.urlopen(urllib.request.Request(f"https://www.youtube.com/{q}", headers={"User-Agent": F.UA}), timeout=20).read().decode("utf8", "ignore")
        # the page's own channel, not the first id on it (that can be a linked or collab channel, e.g. "InGenius by Veritasium")
        m = (re.search(r'<link rel="canonical" href="https://www\.youtube\.com/channel/(UC[\w-]{22})"', page)
             or re.search(r'"channelMetadataRenderer":\{[^{}]*?"externalId":"(UC[\w-]{22})"', page)
             or re.search(r'"externalId":"(UC[\w-]{22})"', page))
        cid = m.group(1) if m else None
    if not cid:
        hits = [r for r in F.search(q, n=20) if r.get("channel_id")]
        exact = [r for r in hits if r["channel"].lower() == q.lower()]
        cid = (exact or hits)[0]["channel_id"] if hits else None
    if not cid: raise SystemExit(f"channel not found: {q}")
    d = F._cached("browse0:" + cid, lambda: F._post("browse", {"browseId": cid, "params": "EgZ2aWRlb3PyBgQKAjoA"}))
    s = json.dumps(d)
    sub = re.search(r'"content": "([\d.,]+[KMB]?) subscribers"', s); vids = re.search(r'"content": "([\d,.]+[KMB]?) videos"', s)
    av = re.findall(r'"(https://yt3\.googleusercontent\.com/[^"]+?)=s\d+[^"]*"', s) or re.findall(r'"(https://yt3\.ggpht\.com/[^"]+?)=s\d+[^"]*"', s)
    name = re.search(r'"pageTitle": "([^"]+)"', s) or re.search(r'"title": "([^"]+)"', s)
    out = dict(id=cid, name=name.group(1) if name else q, subs_txt=sub.group(1) if sub else "", subs=F.num(sub.group(1)) if sub else 0,
               videos_txt=vids.group(1) if vids else "", avatar=(av[0] + "=s900-c-k-c0x00ffffff-no-rj") if av else "")
    db[q] = db[cid] = out; _jsave(fp, {q: out, cid: out})
    return out


def uploads(cid, maxn=300):
    """Long-form Videos tab, newest first, up to maxn: {id, title, views (rounded), age_txt, dur, length_s}.
    Views here are YouTube's rounded text ("11M"): use V.video(id) for exact counts before any share or total.
    Stops at maxn (300) without saying so: raise maxn for a claim about a whole channel."""
    def parse(d):
        out = []
        for lk in F._walk(d, "lockupViewModel"):
            if lk.get("contentType") != "LOCKUP_CONTENT_TYPE_VIDEO": continue
            r = F._from_lockup(lk); t = re.findall(r'"text": "(\d+:\d+(?::\d+)?)"', json.dumps(lk.get("contentImage", {})))
            secs = 0
            for p in (t[0].split(":") if t else []): secs = secs * 60 + int(p)
            r["dur"] = t[0] if t else ""; r["length_s"] = secs; out.append(r)
        return out

    def run():
        d = F._post("browse", {"browseId": cid, "params": "EgZ2aWRlb3PyBgQKAjoA"}); rows = parse(d)
        tok = next(iter(F._walk(d, "continuationCommand")), {}).get("token"); pages = 0
        while tok and len(rows) < maxn and pages < 20:
            time.sleep(1.0); c = F._post("browse", {"continuation": tok}); new = parse(c)
            if not new: break
            rows += new; tok = next(iter(F._walk(c, "continuationCommand")), {}).get("token"); pages += 1
        seen, out = set(), []
        for r in rows:
            if r["id"] not in seen: seen.add(r["id"]); out.append(r)
        return out
    return F._cached("uploadsdur:" + cid, run)[:maxn]   # same cache key as the 13 Oct lanes, so their data stays frozen


_MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


def video(vid):
    """Exact views, title, channel, length and publish date. Player endpoint first, watch-page data as fallback.
    Empty or throttled answers are never cached."""
    fp, db = _jcache("videos.json")
    if vid in db: return db[vid]
    out = None
    try:
        d = F._post("player", {"videoId": vid}); vd = d.get("videoDetails", {}); mf = d.get("microformat", {}).get("playerMicroformatRenderer", {})
        if vd.get("title") and mf.get("publishDate"):
            out = dict(id=vid, title=vd["title"], channel=vd.get("author", ""), channel_id=vd.get("channelId", ""),
                       views=int(vd.get("viewCount", 0) or 0), length_s=int(vd.get("lengthSeconds", 0) or 0), published=mf["publishDate"][:10])
    except Exception:
        pass
    if not out:
        s = json.dumps(F._post("next", {"videoId": vid}))
        dt = re.findall(r'"dateText": \{"simpleText": "([^"]+)"', s); vc = re.findall(r'"viewCount": \{"simpleText": "([\d,]+) views?"', s)
        ti = re.findall(r'"title": \{"runs": \[\{"text": "([^"]+)"', s); ow = re.findall(r'"ownerText": \{"runs": \[\{"text": "([^"]+)"', s)
        m = re.search(r"([A-Z][a-z]{2}) (\d{1,2}), (\d{4})", dt[0]) if dt else None
        if not (m and vc): raise RuntimeError(f"no data for video {vid}")
        out = dict(id=vid, title=json.loads(f'"{ti[0]}"') if ti else "", channel=ow[0] if ow else "", channel_id="", views=int(vc[0].replace(",", "")),
                   length_s=0, published=f"{m.group(3)}-{_MON[m.group(1)]:02d}-{int(m.group(2)):02d}")
    out["fetched"] = TODAY; db[vid] = out; _jsave(fp, {vid: out})
    return out


def watch_markers(vid):
    """YouTube's public "most replayed" heatmap and the description chapters for a video, from the logged-out
    watch-page data. Returns {heat: [(start_s, dur_s, intensity 0-1)], chapters: [(start_s, title)]}. Cached.
    NEVER put this on a card (Daniel, 30 Oct 2026: readers can't tell what "most replayed" means). Research only."""
    fp, db = _jcache("markers.json")
    if vid in db: return db[vid]
    d = F._post("next", {"videoId": vid})
    heat = []
    for m in F._walk(d, "macroMarkersListEntity"):
        ml = m.get("markersList", {})
        if ml.get("markerType") == "MARKER_TYPE_HEATMAP":
            heat = [(int(x["startMillis"]) / 1000, int(x["durationMillis"]) / 1000, float(x.get("intensityScoreNormalized", 0))) for x in ml.get("markers", [])]
    chapters, seen = [], set()
    for c in F._walk(d, "chapterRenderer"):
        t = F._text(c.get("title")); st = c.get("timeRangeStartMillis", 0) / 1000
        if (st, t) not in seen: seen.add((st, t)); chapters.append((st, t))
    out = dict(heat=heat, chapters=sorted(chapters), fetched=TODAY)
    db[vid] = out; _jsave(fp, {vid: out})
    return out


def add_outliers(rows, k=15, key="views"):
    """Outlier score per video: its views over the median of the k uploads either side (rows in upload order,
    newest-first is fine). Adds "os". This is the score Daniel's outlier pills show."""
    vals = [r.get(key) or 0 for r in rows]
    for i, r in enumerate(rows):
        w = [v for v in vals[max(0, i - k):i] + vals[i + 1:i + 1 + k] if v]
        m = median(w)
        r["os"] = (r[key] / m) if m and r.get(key) else None
    return rows


BROWSER_TRANSCRIPT_JS = ("[...document.querySelectorAll('ytd-transcript-segment-renderer, transcript-segment-view-model')]"
                         ".map(s=>s.innerText.replace(/\\s+/g,' ')).join('\\n')")


def transcript(vid, folder=None, lang="en"):
    """The video's captions as [(seconds, text)].
    1. <folder>/transcript.txt if it exists: one "m:ss text" line per caption (YouTube's "Show transcript" panel).
    2. yt-dlp (auto or manual subtitles), cached in kit/cache/.
    YouTube often blocks logged-out caption downloads. Then open the video in a browser, click "Show transcript", run
    BROWSER_TRANSCRIPT_JS in the page and save its output as <folder>/transcript.txt. Never type a transcript from memory."""
    if folder and os.path.exists(os.path.join(folder, "transcript.txt")):
        out = []
        for l in open(os.path.join(folder, "transcript.txt")):
            m = re.match(r"\s*(?:(\d+):)?(\d+):(\d{2})\s+(.*)", l)
            if m: out.append(((int(m.group(1) or 0) * 3600 + int(m.group(2)) * 60 + int(m.group(3))), m.group(4).strip()))
        return out
    fp = os.path.join(_CACHE, f"transcript_{vid}_{lang}.json")
    if os.path.exists(fp): return [tuple(x) for x in json.load(open(fp))]
    import glob, subprocess, tempfile
    tmp = tempfile.mkdtemp()
    subprocess.run([sys.executable, "-m", "yt_dlp", "--skip-download", "--write-auto-subs", "--write-subs", "--sub-langs", lang,
                    "--sub-format", "json3", "-o", os.path.join(tmp, "%(id)s"), f"https://www.youtube.com/watch?v={vid}"], capture_output=True)
    files = glob.glob(os.path.join(tmp, "*.json3"))
    if not files:
        raise RuntimeError(f"no captions for {vid} (YouTube blocked the download). Open https://www.youtube.com/watch?v={vid}, "
                           f"click 'Show transcript', run vizkit.BROWSER_TRANSCRIPT_JS in the page, save the output as transcript.txt in the post folder.")
    out = []
    for e in json.load(open(files[0])).get("events", []):
        t = "".join(s.get("utf8", "") for s in e.get("segs", []) or []).replace("\n", " ").strip()
        if t: out.append((round(e.get("tStartMs", 0) / 1000, 1), t))
    json.dump(out, open(fp, "w")); shutil.rmtree(tmp, ignore_errors=True)
    return out


def ts(sec):
    sec = int(sec); return f"{sec // 60}:{sec % 60:02d}"


# ============================== images ==============================
def turl(vid):
    """Best real thumbnail URL. A missing maxresdefault answers 404 with a grey placeholder image (Chrome never fires
    onerror), so check status once: maxres, then sd, then hq. Cached in kit/cache/thumbq.json."""
    fp, db = _jcache("thumbq.json")
    if vid not in db:
        q = "hqdefault"
        for cand in ("maxresdefault", "sddefault"):
            try:
                with urllib.request.urlopen(urllib.request.Request(f"https://i.ytimg.com/vi/{vid}/{cand}.jpg", method="HEAD"), timeout=15) as r:
                    if r.status == 200: q = cand; break
            except Exception:
                pass
        db[vid] = q; _jsave(fp, {vid: q})
    return f"https://i.ytimg.com/vi/{vid}/{db[vid]}.jpg"


def mq(vid):
    """Small-tile thumbnail (320x180, always exists). Use for grids of 20+."""
    return f"https://i.ytimg.com/vi/{vid}/mqdefault.jpg"


# ============================== HTML pieces ==============================
def img(url, w, h, r=10, op=1, style=""):
    return (f'<div style="width:{w}px;height:{h}px;border-radius:{r}px;overflow:hidden;background:#000;flex:none;opacity:{op};{style}">'
            f'<img src="{url}" style="width:100%;height:100%;object-fit:cover;display:block;"></div>')


def tile(vid, w, op=1, r=None, small=False, dur_txt=None, style=""):
    """A bare 16:9 thumbnail, no title or meta. op<1 dims it (lit vs dim grids use op=0.18)."""
    h = round(w * 9 / 16); r = r if r is not None else max(4, min(12, round(w * 0.06)))
    d = f'<div class="dur" style="font-size:{MIN_FONT}px;">{dur_txt}</div>' if dur_txt and w >= 260 else ""   # too small to read below 260px
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{r}px;overflow:hidden;background:#000;flex:none;opacity:{op};{style}">'
            f'<img src="{mq(vid) if small else turl(vid)}" style="width:100%;height:100%;object-fit:cover;display:block;">{d}</div>')


def grid(vids, lit, cols=10, w=80, gap=6, dim=0.18):
    """Every video as a small thumbnail in order, the ones in `lit` at full strength, the rest dimmed. No titles."""
    cells = "".join(tile(v, w, op=1 if v in lit else dim, small=True, r=5) for v in vids)
    return f'<div style="display:grid;grid-template-columns:repeat({cols},{w}px);gap:{gap}px;">{cells}</div>'


def avatar(url, size=56, op=1, style=""):
    return f'<img src="{url}" style="width:{size}px;height:{size}px;border-radius:50%;object-fit:cover;display:block;flex:none;opacity:{op};{style}">'


def chan(name, avatar_url, size=56, font=30, color=INK, weight=500, gap=16):
    """Avatar + channel name on one line (top-left of a single-creator card)."""
    return (f'<div style="display:flex;align-items:center;gap:{gap}px;">{avatar(avatar_url, size)}'
            f'<span style="font-size:{font}px;font-weight:{weight};color:{color};white-space:nowrap;">{esc(name)}</span></div>')


def facepile(urls, size=46, overlap=0.22, op=0.92):
    """Overlapping avatars: who is in the data (under an axis, beside a stat)."""
    s = "".join(f'<img src="{u}" style="width:{size}px;height:{size}px;border-radius:50%;object-fit:cover;display:block;'
                f'margin-left:{0 if i == 0 else -round(size * overlap)}px;box-shadow:0 0 0 3px #1c1a18;opacity:{op};position:relative;z-index:{len(urls) - i};">'
                for i, u in enumerate(urls))
    return f'<div style="display:flex;align-items:center;">{s}</div>'


def vcard(v, width=470, note=None, note_red=False, sm=False, off=False, title=True, vt_style="", style="", pill=None, pill_kind="red"):
    """The house YouTube video card in liquid glass. v: {id, title, channel, views, dur or length_s, avatar}.
    Give the key video of a card this, not a bare thumbnail."""
    cls = "lg vcard" + (" sm" if sm else "") + (" off" if off else "")
    d = v.get("dur") or (dur(v["length_s"]) if v.get("length_s") else "")
    views = v["views"] if isinstance(v["views"], str) else fmt(v["views"])
    n = (f'<div class="note" style="font-size:26px;margin-top:12px;color:{RED if note_red else INK};">{esc(note)}</div>') if note else ""
    t = f'<div class="vt" style="{vt_style}">{esc(v["title"])}</div>' if title else ""
    return (f'<div class="{cls}" style="width:{width}px;flex:none;{style}"><div class="thumb" style="aspect-ratio:16/9;"><img src="{turl(v["id"])}">'
            + (f'<div class="dur">{d}</div>' if d else "")
            + (f'<div style="position:absolute;left:{max(8, round(width * .03))}px;top:{max(8, round(width * .03))}px;z-index:2;">{pill_html(pill, pill_kind, max(30, round(width * .075)))}</div>' if pill else "")
            + '</div>'
            f'<div class="meta">{t}<div class="vm"><img src="{v["avatar"]}"><span>{esc(v["channel"])} &middot; {views} views</span></div>{n}</div></div>')


def pill_html(text, kind="red", size=42):
    """The pill on a video card's thumbnail. A multiple ("6.2x", 6.2) is always the original tiered outlier pill:
    blue under 5x, coral 5x to 20x, red 20x and up (Daniel, 23 Nov 2026: "We shouldn't change that element at all").
    Anything else falls back to the glass highlight chip."""
    t = str(text).strip()
    if re.fullmatch(r"\d+(?:\.\d+)?\s*[x\u00d7]?", t):
        return K.outlier(t, size, label="")
    return hpill(t, kind, size)


def gpill(text, size=44):
    """The key number in a liquid glass pill ("15 of 87"). Glass refracts the dot grid; use once per card."""
    return (f'<span class="lg" style="display:inline-block;border-radius:999px;padding:{size * .12:.0f}px {size * .62:.0f}px {size * .2:.0f}px;'
            f'font-size:{size}px;font-weight:600;line-height:1.1;white-space:nowrap;">{text}</span>')


def hpill(text, kind="red", size=42):
    """A number in a gradient glass highlight chip (the "16x" chip). kind: red (the thing to worry about), ink, blue."""
    color = "#141210" if kind == "ink" else "#fff"
    return (f'<span class="gl-{kind}" style="display:inline-block;border-radius:{size * .3:.0f}px;padding:{size * .07:.0f}px {size * .38:.0f}px {size * .17:.0f}px;'
            f'font-size:{size}px;font-weight:700;line-height:1;color:{color};white-space:nowrap;">{esc(text)}</span>')


def outlier(mult, size=64, label="his normal views", **kw):
    """The gradient outlier pill, worded for strangers: "6.5x his normal views" (Daniel, 30 Oct 2026: "outlier" is
    jargon). Pass label="her normal views" / "their normal views" to match the creator. Tiered blue/coral/red by size."""
    return K.outlier(mult, size, label=label, **kw)


def at(x, y, inner, w=None, h=None, cls="", style=""):
    """Absolutely positioned block inside a stage()."""
    c = f' class="{cls}"' if cls else ""
    size = (f"width:{w:.1f}px;" if w is not None else "") + (f"height:{h:.1f}px;" if h is not None else "")
    return f'<div{c} style="position:absolute;left:{x:.1f}px;top:{y:.1f}px;{size}{style}">{inner}</div>'


def label(x, y, s, size=24, color=DIM, anchor="middle", weight=500, style=""):
    """HTML text centred on (x, y); anchor start/middle/end."""
    tx = {"middle": "-50%", "start": "0", "end": "-100%"}[anchor]
    return (f'<div style="position:absolute;left:{x:.1f}px;top:{y:.1f}px;transform:translate({tx},-50%);font-size:{size}px;'
            f'font-weight:{weight};color:{color};white-space:nowrap;line-height:1;{style}">{s}</div>')


def stage(w, h, inner, style=""):
    return f'<div style="position:relative;width:{w}px;height:{h}px;{style}">{inner}</div>'


def row(*parts, gap=64, align="center"):
    return f'<div style="display:flex;align-items:{align};gap:{gap}px;">{"".join(parts)}</div>'


def col(*parts, gap=26, align="flex-start"):
    return f'<div style="display:flex;flex-direction:column;align-items:{align};gap:{gap}px;">{"".join(parts)}</div>'


# ============================== SVG pieces ==============================
GLDEFS = ('<defs>'
          '<linearGradient id="glr" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#F7737C"/><stop offset="0.45" stop-color="#EF4D58"/><stop offset="1" stop-color="#E6303D"/></linearGradient>'
          '<linearGradient id="glb" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0" stop-color="#7DBDF7"/><stop offset="0.5" stop-color="#5BA6F1"/><stop offset="1" stop-color="#4690E8"/></linearGradient>'
          '<linearGradient id="gli" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="0.55" stop-color="#EDEBE5"/><stop offset="1" stop-color="#D9D6CE"/></linearGradient>'
          '<linearGradient id="glsheen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.45"/><stop offset="0.5" stop-color="#fff" stop-opacity="0"/></linearGradient>'
          '</defs>')


def svg(w, h, inner, style=""):
    """An SVG layer; GLDEFS are included so gdot/grect work."""
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'style="display:block;overflow:visible;font-family:\'YouTube Sans Dark\',sans-serif;{style}">{GLDEFS}{inner}</svg>')


def text(x, y, s, size=24, fill=INK, anchor="start", weight=500):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{esc(str(s))}</text>'


def line(x1, y1, x2, y2, stroke=FAINT, w=1, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{w}" {extra}/>'


def circle(x, y, r, fill=DIM):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}"/>'


def gdot(x, y, r, kind="r"):
    """A glass marker (gradient, rim, sheen). kind r/b/i. Highlighted points are always this, never a flat red dot."""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="url(#gl{kind})" stroke="rgba(255,255,255,0.35)" stroke-width="1"/>'
            f'<ellipse cx="{x:.1f}" cy="{y - r * .42:.1f}" rx="{r * .62:.1f}" ry="{r * .38:.1f}" fill="url(#glsheen)"/>')


def grect(x, y, w, h, rx=6, kind="r"):
    """A glass bar or cell. Highlighted bars are always this, never a flat red block."""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="url(#gl{kind})" stroke="rgba(255,255,255,0.22)" stroke-width="1"/>'
            f'<rect x="{x + 1:.1f}" y="{y + 1:.1f}" width="{max(w - 2, 0):.1f}" height="{max(min(h * .45, 14) - 1, 0):.1f}" rx="{max(rx - 1, 0)}" fill="url(#glsheen)" opacity="0.8"/>')


def lin(d0, d1, r0, r1):
    return lambda v: r0 + (v - d0) / (d1 - d0) * (r1 - r0)


def logs(d0, d1, r0, r1):
    a, b = math.log10(d0), math.log10(d1)
    return lambda v: r0 + (math.log10(max(v, d0)) - a) / (b - a) * (r1 - r0)


def beeswarm(values, xf, y0, r=6, gap=1.4):
    """Deterministic beeswarm around baseline y0: [(x, y)] in the order given."""
    placed = []
    for v in values:
        x = xf(v); dy = 0; k = 0
        while True:
            y = y0 + dy
            if all((x - px) ** 2 + (y - py) ** 2 >= (2 * r + gap) ** 2 for px, py in placed): break
            k += 1; dy = ((k + 1) // 2) * (2 * r + gap) * 0.5 * (1 if k % 2 else -1)
        placed.append((x, y))
    return placed


def log_hist(values, lo=100, step=0.25, n=18):
    """Counts per log10 bin from lo upward (step 0.25 = four bins per 10x). Returns (edges, counts)."""
    edges = [lo * 10 ** (i * step) for i in range(n + 1)]
    counts = [0] * n
    for v in values:
        for i in range(n):
            if edges[i] <= v < edges[i + 1]: counts[i] += 1; break
    return edges, counts


# ============================== transcript hook ==============================
TX_KINDS = ("red", "blue", "ink")


def phrase(text, kind=None):
    """A spoken phrase; kind None = plain dim, or red / blue / ink to tag it in glass."""
    return (text, kind)


def check_quotes(rows, tr):
    """Every phrase on the card must be in the real transcript, word for word (case and punctuation aside)."""
    norm = lambda t: re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", t.lower())).strip()
    full = norm(" ".join(t for _, t in tr))
    bad = [t for r in rows for t, _k in r[1] if norm(t) and norm(t) not in full]
    if bad: raise LintError("not in the transcript, word for word: " + " | ".join(bad))
    return rows


def transcript_rows(rows, width=880, font=28, ts_w=96, gap=34):
    """A video's opening lines, one row per timestamp, with the lines that do the work tagged in glass.
    rows: [(seconds, [phrase(...), ...], "Role")]. Give every tagged row its role ("Pain", "Proof", "Promise", "How"):
    it's written in the left column in the tag's colour, so no colour needs a key. One tag kind per row."""
    out = []
    for row in rows:
        sec, parts = row[0], row[1]; role = row[2] if len(row) > 2 else None
        line_html = ""
        for t, kind in parts:
            if kind:
                fg = "#141210" if kind == "ink" else "#fff"; nw = "white-space:nowrap;" if len(t) <= 26 else ""
                line_html += (f'<span data-q class="gl-{kind}" style="display:inline;border-radius:8px;padding:1px 9px 4px;font-weight:600;color:{fg};'
                              f'-webkit-box-decoration-break:clone;box-decoration-break:clone;{nw}">{_html.escape(t, quote=False)}</span>')
            else:
                line_html += f'<span data-q style="color:{SOFT};">{_html.escape(t, quote=False)}</span>'
        kind = next((k for _, k in parts if k), None)
        rc = {"red": RED, "blue": "#5BA6F1", "ink": INK}.get(kind, SOFT)
        left = (f'<div style="font-size:{font}px;font-weight:700;color:{rc};line-height:1.2;">{esc(role)}</div>' if role else "") + \
               f'<div style="font-size:{max(MIN_FONT, font * .8):.0f}px;color:{DIM};font-variant-numeric:tabular-nums;">{ts(sec)}</div>'
        out.append(f'<div style="display:flex;gap:28px;align-items:baseline;"><div style="width:{ts_w}px;flex:none;">{left}</div>'
                   f'<div style="font-size:{font}px;line-height:1.75;font-weight:500;">{line_html}</div></div>')
    return f'<div style="width:{width}px;display:flex;flex-direction:column;gap:{gap}px;">{"".join(out)}</div>'


def loop_marker(label_txt, sec, height, kind="b"):
    """A glass dot with a fading line down: an open loop that starts at `sec` and stays open below it."""
    col_ = {"b": "#5BA6F1", "r": "#EF4D58", "i": INK}[kind]
    return (f'<div style="position:relative;width:240px;height:{height}px;">'
            f'<div style="position:absolute;left:0;top:0;">{svg(36, 36, gdot(18, 18, 14, kind))}</div>'
            f'<div style="position:absolute;left:16px;top:36px;width:4px;height:{height - 36}px;border-radius:2px;'
            f'background:linear-gradient(180deg,{col_},rgba(0,0,0,0));"></div>'
            f'<div style="position:absolute;left:54px;top:2px;font-size:26px;font-weight:600;color:{col_};white-space:nowrap;">{esc(label_txt)}</div>'
            f'<div style="position:absolute;left:54px;top:40px;font-size:24px;color:{DIM};">{ts(sec)}</div></div>')


def timeline(segments, total, width=1200, kinds=None, big=None):
    """When things happen in a video, as a YouTube-style progress bar split into labelled parts (from the transcript).
    segments: [(start_s, label)], each running to the next start (the last one to `total`). kinds: {label: "red"|"ink"|"blue"},
    unlisted parts are dim. big: (start_s, text) puts one big glass chip above that point (the number the story is about).
    Labels sit on the bar's parts in plain words, timestamps under them: no legend, nothing to decode."""
    kinds = kinds or {}
    xf = lin(0, total, 0, width); bar_y, bar_h = 170, 64
    out = ""
    for k, (st, lab) in enumerate(segments):
        en = segments[k + 1][0] if k + 1 < len(segments) else total
        x, w = xf(st), max(xf(en) - xf(st) - 6, 6); kind = kinds.get(lab)
        cls = f' class="gl-{kind}"' if kind else ""
        bg = "" if kind else "background:rgba(242,241,236,0.18);"
        out += f'<div{cls} style="position:absolute;left:{x:.1f}px;top:{bar_y}px;width:{w:.1f}px;height:{bar_h}px;border-radius:16px;{bg}"></div>'
        col_ = RED if kind == "red" else (INK if kind else SOFT)
        out += label(x + w / 2, bar_y - 40, esc(lab), 42 if kind else 36, col_, weight=600 if kind else 500)
        out += label(x + 4, bar_y + bar_h + 38, ts(st), 30, DIM, "start")
    out += label(width, bar_y + bar_h + 38, ts(total), 30, DIM, "end")
    if big:
        bx = xf(big[0]); out += label(bx + 56, bar_y - 120, hpill(big[1], "red", 64), 64, INK)
    return stage(width, bar_y + bar_h + 80, out)


# ============================== lint + build ==============================
class LintError(SystemExit):
    pass


MIN_FONT = 24   # px on the 1600-wide card; X shows it about 4x smaller on a phone


def lint(body):
    """Daniel's hard rules, checked in code so a card that tells instead of shows never renders.
    Returns a list of problems (empty = pass)."""
    p = []
    imgs = len(re.findall(r'<img\s[^>]*src="(?:https://i\.ytimg\.com|https://yt3\.|https://yt3\.ggpht|file://)', body))
    if imgs == 0:
        p.append("no real imagery: every card needs real thumbnails, a video card or avatars (show, don't tell)")
    flat = re.findall(r'(?:background(?:-color)?\s*:\s*(?:#F0463C|#f0463c|rgb\(240,\s*70,\s*60\))|<(?:rect|circle|path)[^>]*fill="#F0463C")', body)
    if flat:
        p.append(f"{len(flat)} flat red fill(s): highlights are glass (gl-red class, grect, gdot, hpill), never a flat red block")
    body_nq = re.sub(r"<span data-q[^>]*>[^<]*</span>", " ", body)     # quoted transcript words are the subject, not captions
    body_nq = re.sub(r"<text data-q[^>]*>[^<]*</text>", " ", body_nq)  # same for SVG labels that are the subject (e.g. note names in a graph)
    body_nq = re.sub(r'<div class="vt"[^>]*>[^<]*</div>', " ", body_nq)  # video titles are part of the card, not captions (23 Nov 2026)
    visible = _html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script|defs)[\s\S]*?</\1>", " ", body_nq)))
    if "—" in visible or "×" in visible:
        p.append("em dash or x sign in visible text: use a comma or full stop, and outlier pills for multiples")
    words = [w for w in re.findall(r"[A-Za-z][A-Za-z'’]+", visible) if w.lower() not in ("views", "k", "m")]
    if len(words) > 60:
        p.append(f"{len(words)} words of visible text: cut to the story (titles in one video card at most, no captions or legends)")
    small = sorted({int(float(n)) for n in re.findall(r'font-size(?::\s*|=")(\d+(?:\.\d+)?)(?:px|")', body) if float(n) < MIN_FONT})
    if small:
        p.append(f"text smaller than {MIN_FONT}px ({', '.join(map(str, small))}px): it can't be read on a phone. Make it bigger or cut it")
    jargon = sorted({w.lower() for w in re.findall(r"\b(outliers?|loops?|median|percentiles?|replayed|heatmap|p10|p90|index)\b", visible, re.I)})
    if jargon:
        p.append(f"jargon on the card ({', '.join(jargon)}): use words a stranger knows (\"6.5x his normal views\", \"typical\", \"question\")")
    if 'class="gl-' in body and "data-q" in body and "font-weight:700;color:" not in body:
        p.append("transcript tags with no role label: pass each tagged row's role (\"Proof\", \"How\") so no colour needs a key")
    if 'class="note"' in body:
        p.append("a note inside a video card: never change the card (Daniel, 22 Nov 2026). Show the result as the outlier pill on the thumbnail: vcard(..., pill=\"25x\")")
    if re.search(r"\btypical\b", visible, re.I):
        p.append("the word 'typical' on the card: nobody says 'typical views'. Show the result as the outlier pill on the video instead")
    if re.search(r'class="(?:h|kicker|title)"', body):
        p.append("a header or title on the card: cards have no header; the post says the point")
    return p


def build(folder, body, data=None, shows=None, soft=True, allow=(), story=None, theme=None, height=900):
    """Lint the card, render folder/graphic.png (3200x1800) and graphic-phone.png (how X shows it on a phone), write
    data.json and the "Story" and "What it shows" parts of notes.md.
    story (required): the one sentence a stranger should get from the card in 2 seconds, in plain words. Then do the
    glance test (SKILL.md step 7): someone who hasn't seen the story looks only at graphic-phone.png and says what it
    shows; if that isn't the story, redesign.
    allow: lint problems to accept on purpose, matched by how they start (e.g. allow=("no real imagery",)), only when Daniel asked.
    Keeps the previous graphic as graphic-v1.png the first time it's replaced."""
    if not story or len(story.split()) < 4:
        raise LintError("build() needs story=: the one plain sentence a stranger should get from this card at a glance")
    problems = [x for x in lint(body) if not any(x.startswith(a) for a in allow)]
    if problems:
        raise LintError("content-graphics lint failed for " + folder + ":\n  - " + "\n  - ".join(problems))
    out = os.path.join(folder, "_render")
    if os.path.exists(os.path.join(out, "graphic.png")): os.remove(os.path.join(out, "graphic.png"))   # never ship a stale render
    # Keynote (light) is the house look (Daniel, 3 Dec 2026: "I thought the new content graphics framework was like white").
    # Only the white look ships in this kit.
    theme = theme or "keynote"   # this kit is the white (keynote) look only
    c = K.card(body, soft=soft)
    if height != 900:   # a taller card, e.g. a full prompt (Daniel, 3 Dec 2026); X articles show it full width
        c = c.replace('<div class="card">', f'<div class="card" style="height:{height}px;">', 1)
    if theme and theme != "dark":
        foot = ""
        if theme == "keynote":   # AttentionLabs mark, bottom centre (Daniel, 22 Nov 2026)
            mark = os.path.join(_G, "brand", "attentionlabs-mark-dark.png")
            foot = (f'<div class="brandfoot"><img src="file://{mark}" style="height:30px;width:auto;display:block;">'
                    f'<span>AttentionLabs</span></div>')
        c = re.sub(r'<div class="card"', f'<div class="card {theme}"', c, 1)
        c = re.sub(r'(<div class="card [a-z]+"[^>]*>)', lambda m: m.group(1) + foot, c, 1)
    K.write_out({"graphic": c}, out, height=height)
    K.render(out, only=["graphic"], height=height)
    g = os.path.join(folder, "graphic.png"); v1 = os.path.join(folder, "graphic-v1.png")
    if os.path.exists(g) and not os.path.exists(v1): shutil.copy(g, v1)
    shutil.copy(os.path.join(out, "graphic.png"), g)
    try:
        from PIL import Image
        Image.open(g).convert("RGB").resize((600, round(600 * height / 1600)), Image.LANCZOS).save(os.path.join(folder, "graphic-phone.png"))
    except ImportError:
        pass
    if data is not None:
        json.dump(data, open(os.path.join(folder, "data.json"), "w"), indent=1, ensure_ascii=False, default=str)
    if shows:
        fp = os.path.join(folder, "notes.md"); old = open(fp).read() if os.path.exists(fp) else ""
        old = re.sub(r"## (?:Story|What it shows)\n[\s\S]*?(?=\n## |\Z)", "", old).rstrip()
        open(fp, "w").write((old + "\n\n" if old else "") + "## Story\n" + story.strip() + "\n\n## What it shows\n" + shows.strip() + "\n")
    return g


def deliver(folder, name=None):
    """Copy the finished graphic.png to ~/Desktop/Content Graphics/<name>.png (name defaults to the folder name) and
    show it in Finder, so the writer always knows where the finished file is. Call this only after the glance test passes."""
    src = os.path.join(folder, "graphic.png")
    if not os.path.exists(src): raise SystemExit(f"no graphic.png in {folder}: run the build first")
    dest_dir = os.path.expanduser("~/Desktop/Content Graphics"); os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, (name or os.path.basename(os.path.abspath(folder))) + ".png")
    shutil.copy(src, dest)
    if sys.platform == "darwin":
        import subprocess; subprocess.run(["open", "-R", dest])
    return dest
