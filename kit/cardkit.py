import json
"""Card helpers for the content-graphics template. Import, fill VID with video dicts
(id,title,channel,views,dur,avatar), build cards, then call write_out(cards, out_dir).
Render with render(out_dir). Lives in the project so it survives scratchpad wipes."""
import html, os, re, subprocess, glob
from concurrent.futures import ThreadPoolExecutor

TPL = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "template.html")).read()
HEAD = TPL.split("<body>")[0]
SCRIPT = "<script>" + TPL.split("<script>")[-1]
VID = {}
def _find_chrome():
    """Google Chrome (or Chromium / Edge / Brave) for headless rendering, on Mac, Windows or Linux."""
    import shutil
    if os.environ.get("CHROME"): return os.environ["CHROME"]
    for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              os.path.expanduser("~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
              "/Applications/Chromium.app/Contents/MacOS/Chromium",
              "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"):
        if os.path.exists(p): return p
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        if shutil.which(n): return shutil.which(n)
    return None

CHROME = _find_chrome()

_EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F]+")
def esc(s):
    s = re.sub(r"\s{2,}", " ", _EMOJI.sub(" ", s)).strip()
    return html.escape(s.replace(" \u2014 ", ": ").replace("\u2014", ": ").replace(" \u2013 ", ": "), quote=False)

NO_MAXRES = {"q3tAKeJbYc8"}

_MAXRES_FP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache", "maxres_ok.json")
_SEED = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache-seed", "maxres_ok.json")
if not os.path.exists(_MAXRES_FP) and os.path.exists(_SEED):
    import shutil; os.makedirs(os.path.dirname(_MAXRES_FP), exist_ok=True); shutil.copy(_SEED, _MAXRES_FP)
_MAXRES = json.load(open(_MAXRES_FP)) if os.path.exists(_MAXRES_FP) else {}

def _ok(id, name):
    """YouTube answers a missing size with a 404 that still carries a grey placeholder image, so an
    onerror fallback never fires and the card shows a grey box. Check once with HEAD and cache the answer."""
    key = id if name == "maxresdefault" else f"{id}/{name}"
    if key not in _MAXRES:
        import urllib.request, urllib.error
        try:
            with urllib.request.urlopen(urllib.request.Request(f"https://i.ytimg.com/vi/{id}/{name}.jpg", method="HEAD"), timeout=15) as r:
                _MAXRES[key] = r.status == 200
        except Exception:
            _MAXRES[key] = False
        os.makedirs(os.path.dirname(_MAXRES_FP), exist_ok=True)
        json.dump(_MAXRES, open(_MAXRES_FP, "w"))
    return _MAXRES[key]

def maxres_ok(id):
    return id not in NO_MAXRES and _ok(id, "maxresdefault")

def thumb_url(id):
    """The biggest thumbnail YouTube has: maxresdefault (1280x720), else sddefault (640x480), else
    hqdefault (480x360). Never mqdefault or default: they're 320px and blur (Daniel, 1 Nov 2026).
    sd and hq are 4:3 with black bars, so the .thumb box crops them to 16:9 with object-fit: cover."""
    if maxres_ok(id):
        return f"https://i.ytimg.com/vi/{id}/maxresdefault.jpg"
    if _ok(id, "sddefault"):
        return f"https://i.ytimg.com/vi/{id}/sddefault.jpg"
    return f"https://i.ytimg.com/vi/{id}/hqdefault.jpg"

def thumb(id, hi=True):
    return f'<img src="{thumb_url(id)}" style="object-fit:cover;">'

def vcard(id, sm=False, off=False, note=None, red=False, vt_style="", note_style=""):
    v = VID[id]
    cls = "lg vcard" + (" sm" if sm else "") + (" off" if off else "")
    ns = f' style="{note_style}"' if note_style else ""
    n = f'<div class="note{" red" if red else ""}"{ns}>{esc(note)}</div>' if note else ""
    return (f'<div class="{cls}"><div class="thumb" style="aspect-ratio:16/9;">{thumb(id, not sm)}<div class="dur">{v["dur"]}</div></div>'
            f'<div class="meta"><div class="vt" style="{vt_style}">{esc(v["title"])}</div>'
            f'<div class="vm"><img src="{v["avatar"]}"><span>{esc(v["channel"])} &middot; {v["views"]} views</span></div>{n}</div></div>')

def card(body, amb=None, soft=False, body_style=""):
    a = '<div class="amb soft"></div>' if soft or not amb else f'<div class="amb" style="background-image:url(https://i.ytimg.com/vi/{amb}/mqdefault.jpg);"></div>'
    return (f'<div class="card">{a}<div class="grain"></div><div class="pad">'
            f'<div class="body" style="{body_style}">{body}</div></div><div class="vig"></div></div>')

CURSOR = '<svg class="cursor" viewBox="0 0 80 92" style="right:-50px;top:150px;width:130px;"><path d="M12 6 L12 72 L28 57 L38 82 L50 77 L40 53 L62 53 Z" fill="#fff" stroke="#0f0f0f" stroke-width="5" stroke-linejoin="round"/></svg>'

def specimen(ids, notes=None, reds=None, offs=None):
    n = len(ids); notes = notes or [None]*n; reds = reds or [False]*n; offs = offs or [False]*n
    inner = "".join(f'<div style="flex:1;">{vcard(i, note=t, red=r, off=o)}</div>' for i, t, r, o in zip(ids, notes, reds, offs))
    return card(inner, amb=ids[0], body_style="flex-direction:row;gap:36px;align-items:center;")

def run(ids, offs=None):
    """A chronological strip of small cards with the view count set large under each."""
    offs = offs or [False]*len(ids)
    inner = "".join(f'<div style="flex:1;min-width:0;">{vcard(i, sm=True, off=o, note=VID[i]["views"] + " views", vt_style="font-size:16px;", note_style="font-size:24px;font-weight:600;margin-top:10px;")}</div>' for i, o in zip(ids, offs))
    return card(f'<div style="display:flex;gap:14px;width:1460px;margin:0 -30px;align-items:flex-start;">{inner}</div>', amb=ids[0])

def compare(lid, rid, lh, rh, loff=True, lred=True):
    return card(f'<div style="display:flex;gap:56px;align-items:flex-start;width:1400px;"><div style="flex:1;"><div class="h{" red" if lred else ""}">{esc(lh)}</div>{vcard(lid, off=loff)}</div>'
                f'<div style="flex:1;"><div class="h">{esc(rh)}</div>{vcard(rid)}</div></div>', amb=rid)

def hero(id, big, label="views"):
    v = VID[id]
    return card(f'<div class="lg vcard" style="width:960px;"><div class="thumb" style="height:526px;">{thumb(id)}<div class="dur">{v["dur"]}</div></div>'
                f'<div class="meta" style="display:flex;align-items:center;justify-content:space-between;gap:30px;"><div><div class="vt" style="font-size:26px;">{esc(v["title"])}</div>'
                f'<div class="vm"><img src="{v["avatar"]}"><span style="font-size:17px;">{esc(v["channel"])} &middot; {v["views"]} views</span></div></div>'
                f'<div style="display:flex;align-items:baseline;gap:12px;flex:none;"><span style="font-size:64px;font-weight:600;line-height:1;letter-spacing:-0.03em;">{big}</span><span style="font-size:22px;font-weight:500;color:rgba(242,241,236,0.6);">{label}</span></div></div></div>', amb=id)

def single(id, note=None):
    v = VID[id]
    n = f'<div class="note">{esc(note)}</div>' if note else ""
    return card(f'<div style="width:1000px;position:relative;"><div class="lg vcard"><div class="thumb" style="height:549px;">{thumb(id)}<div class="dur">{v["dur"]}</div></div>'
                f'<div class="meta"><div class="vt" style="font-size:28px;">{esc(v["title"])}</div><div class="vm"><img src="{v["avatar"]}"><span style="font-size:18px;">{esc(v["channel"])} &middot; {v["views"]} views</span></div>{n}</div></div>{CURSOR}</div>', amb=id)

def extreme(lo, hi_, mult):
    def ev(id, dim):
        v = VID[id]
        return (f'<div class="lg vcard" style="display:flex;align-items:center;gap:22px;padding:12px;"><div class="thumb" style="width:240px;height:135px;flex:none;">{thumb(id, False)}</div>'
                f'<div class="meta" style="padding:0 8px 0 0;"><div class="{"dim" if dim else ""}" style="font-size:48px;font-weight:600;line-height:1;">{v["views"]} <span style="font-size:22px;font-weight:500;">views</span></div>'
                f'<div class="vm" style="margin-top:12px;"><img src="{v["avatar"]}"><span>{esc(v["channel"])} &middot; {v["dur"]}</span></div></div></div>')
    return card(f'<div style="width:600px;flex:none;display:flex;flex-direction:column;gap:20px;">{ev(lo, True)}{ev(hi_, False)}</div>'
                f'<div style="font-size:400px;font-weight:500;line-height:0.8;letter-spacing:-0.05em;">{mult}&times;</div>', amb=hi_, body_style="flex-direction:row;gap:120px;")


def outlier(mult, size=64, hot=None, scale=False, label="outlier"):
    """The outlier-score pill from the template (.op). mult is a number (42.1) or text ("42.1x").
    Colour carries magnitude (Daniel, 13 Oct 2026): .cool blue under 5x, .warm soft coral 5x to under 20x,
    .hot deep red 20x and up. hot=True/False forces red/blue. scale=True also grows the pill with the multiple
    (size is the size of a 5x pill), for cards comparing very different scores."""
    v = float(str(mult).rstrip("x\u00d7 ")) if not isinstance(mult, (int, float)) else float(mult)
    txt = f"{v:.1f}x".replace(".0x", "x") if v < 100 else f"{v:.0f}x"
    if hot is None:
        cls = "cool" if v < 5 else ("warm" if v < 20 else "hot")
    else:
        cls = "hot" if hot else "cool"
    if scale:
        import math
        size = int(size * max(0.7, min(1.9, 0.7 + 0.42 * math.log10(max(v, 1)) / math.log10(5) * 0.7)))
    return f'<span class="op {cls}" style="font-size:{size}px;"><b>{txt}</b><span>{label}</span></span>'

def bigstat(num, label):
    return card(f'<div style="font-size:340px;font-weight:500;line-height:0.85;letter-spacing:-0.04em;">{num}</div><div style="width:60px;height:1px;background:rgba(242,241,236,0.3);margin:44px 0 34px;"></div><div style="font-size:34px;font-weight:500;color:rgba(242,241,236,0.75);text-align:center;max-width:1100px;">{label}</div>', soft=True)

def twocol(lh, lt, rh, rt, lred=False):
    return card(f'<div style="display:flex;gap:80px;align-items:flex-start;width:1400px;"><div style="flex:1;"><div class="h {"red" if lred else "dim"}" style="padding-bottom:18px;border-bottom:1px solid rgba(242,241,236,0.14);margin-bottom:36px;">{lh}</div><div class="dim" style="font-size:40px;font-weight:500;line-height:1.25;">{lt}</div></div>'
                f'<div style="width:1px;align-self:stretch;background:rgba(242,241,236,0.14);"></div>'
                f'<div style="flex:1;"><div class="h" style="padding-bottom:18px;border-bottom:1px solid rgba(242,241,236,0.14);margin-bottom:36px;">{rh}</div><div style="font-size:40px;font-weight:500;line-height:1.25;">{rt}</div></div></div>', soft=True)

def write_out(cards, out, height=900):
    os.makedirs(out + "/cards", exist_ok=True)
    css = f"<style>html,body{{margin:0;background:#000;width:1600px;height:{height}px;overflow:hidden;}}.ws{{padding:0;min-height:0;width:1600px;}}</style>"
    deck = [HEAD, '<body><div class="ws"><div class="stack">']
    for k in sorted(cards):
        deck.append(f'<div class="slot"><div class="cap"><b>{k}</b></div>{cards[k]}</div>')
        open(f"{out}/cards/{k}.html", "w").write(HEAD + css + '<body><div class="ws">' + cards[k] + "</div>" + SCRIPT)
    deck.append("</div></div>" + SCRIPT)
    open(f"{out}/deck.html", "w").write("\n".join(deck))

def render(out, only=None, workers=5, height=900):
    names = only or sorted(os.path.basename(f)[:-5] for f in glob.glob(f"{out}/cards/*.html"))
    if not CHROME:
        raise SystemExit("Google Chrome not found. Install it from https://www.google.com/chrome/ and try again.")
    def shot(n):
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=16000", f"--window-size=1600,{height}", "--force-device-scale-factor=2",
                        f"--screenshot={out}/{n}.png", f"file://{out}/cards/{n}.html"], capture_output=True)
    with ThreadPoolExecutor(workers) as ex: list(ex.map(shot, names))
    missing = [n for n in names if not os.path.exists(f"{out}/{n}.png")]
    if missing:
        raise SystemExit(f"Chrome didn't render {', '.join(missing)}. Quit any stuck Chrome windows and run the build again.")
    files = sorted(f for f in glob.glob(f"{out}/*.png") if "contact" not in f)
    try:
        from PIL import Image, ImageDraw
    except ImportError:  # no Pillow on this machine: the cards still render, just no contact sheet
        return len(files)
    W, H, per = 800, 450, 8
    for s in range(0, len(files), per):
        chunk = files[s:s+per]; rows = (len(chunk) + 1) // 2
        sheet = Image.new("RGB", (2*W + 60, rows*(H + 40) + 20), "black"); d = ImageDraw.Draw(sheet)
        for i, f in enumerate(chunk):
            x = 20 + (i % 2)*(W + 20); y = 20 + (i // 2)*(H + 40)
            sheet.paste(Image.open(f).convert("RGB").resize((W, H)), (x, y)); d.text((x, y + H + 8), os.path.basename(f)[:-4], fill=(160, 160, 160))
        sheet.save(f"{out}/contact-{s//per + 1}.png")
    return len(files)
