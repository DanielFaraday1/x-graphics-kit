"""Shared card pieces, copied from q096/graphic-build/common.py with TODAY set to the fetch date (19 Nov 2026)."""
import datetime, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
import vizkit as V

INK, DIM = V.INK, V.DIM
TODAY = datetime.date(2026, 11, 19)


def yt_views(n):
    """View count as YouTube prints it: truncated, not rounded (61,726 -> 61K, 1,267 -> 1.2K, 2,067,460 -> 2M)."""
    n = int(n)
    for d, s in ((10**9, "B"), (10**6, "M"), (10**3, "K")):
        if n >= d:
            x = n / d
            if x < 10:
                t = int(x * 10) / 10
                return (f"{t:.1f}".rstrip("0").rstrip(".")) + s
            return f"{int(x)}{s}"
    return str(n)


def ago(pub):
    """YouTube's relative date as of 19 Nov 2026 (whole units, floored; same rule as the q005 and Leila builds)."""
    d = (TODAY - datetime.date.fromisoformat(pub[:10])).days
    if d >= 365: n, u = d // 365, "year"
    elif d >= 30: n, u = d // 30, "month"
    elif d >= 7: n, u = d // 7, "week"
    else: n, u = max(d, 1), "day"
    return f"{n} {u}{'s' if n != 1 else ''} ago"


def mult_txt(m):
    """3.61 -> 3.6x, 37.61 -> 38x, 1.02 -> 1x, 0.33 -> 0.3x."""
    return f"{int(m + 0.5)}x" if m >= 10 else f"{m:.1f}x".replace(".0x", "x")


def pill(text, kind, size, inset):
    return f'<div style="position:absolute;left:{inset}px;top:{inset}px;">{V.hpill(text, kind, size)}</div>'


def thumb(vid, w, pl="", op=1, r=12):
    h = round(w * 9 / 16)
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:{r}px;overflow:hidden;background:#000;flex:none;opacity:{op};">'
            f'<img src="{V.turl(vid)}" style="width:100%;height:100%;object-fit:cover;display:block;">{pl}</div>')


def vcard(vid, title, meta, avatar, W, pl="", glass=True, op=1, ts=30, ms=26, av=52):
    """YouTube home-feed card (the approved q005 layout): thumbnail, then avatar + title, then one meta line."""
    TW = W - 24 if glass else W
    cls = 'class="lg vcard" ' if glass else ""
    return (f'<div {cls}style="width:{W}px;opacity:{op};">{thumb(vid, TW, pl)}'
            f'<div style="display:flex;gap:16px;margin:18px 6px 8px;">'
            f'<img src="{avatar}" style="width:{av}px;height:{av}px;border-radius:50%;flex:none;">'
            f'<div style="min-width:0;"><div style="font-size:{ts}px;font-weight:600;line-height:1.25;color:{INK};display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{V.esc(title)}</div>'
            f'<div style="font-size:{ms}px;color:{DIM};margin-top:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{meta}</div></div></div></div>')


def srow(vid, title, meta, TW, textW, pl="", op=1, ts=26, ms=24):
    """YouTube's compact list row (sidebar / search on small screens): thumbnail left, title, one meta line."""
    return (f'<div style="display:flex;gap:22px;align-items:flex-start;opacity:{op};">{thumb(vid, TW, pl, r=10)}'
            f'<div style="width:{textW}px;padding-top:2px;"><div style="font-size:{ts}px;font-weight:600;line-height:1.22;color:{INK};'
            f'display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;">{V.esc(title)}</div>'
            f'<div style="font-size:{ms}px;color:{DIM};margin-top:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{meta}</div></div></div>')


def meta(channel, views, pub):
    return f"{V.esc(channel.strip())} &middot; {yt_views(views)} views &middot; {ago(pub)}"
