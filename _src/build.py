#!/usr/bin/env python3
"""Builds ../index.html from data.py. Run: python3 _src/build.py"""
import html, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from data import *  # noqa

E = html.escape
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote_plus(q)

KIDS = {"all": ("All ages", "k-all"), "3+": ("Kids 3+", "k-ok"), "4+": ("Kids 4+", "k-ok"),
        "5+": ("Kids 5+", "k-ok"), "8+": ("Kids 8+", "k-mid"), "10+": ("Kids 10+", "k-mid"),
        "12+": ("12+", "k-mid"), "adults": ("Adults", "k-no")}

def kid(k):
    label, cls = KIDS[k]
    return f'<span class="kid {cls}">{"👶 " if k=="all" else ""}{E(label)}</span>'

def ext(url, label="More info ↗"):
    return f'<a class="card-link" href="{E(url)}" target="_blank" rel="noopener">{E(label)}</a>' if url else ""

# ── sections ──
def hotels():
    chips = '<button class="chip on" data-area="all">All areas</button>' + "".join(
        f'<button class="chip" data-area="{k}">{E(v)}</button>' for k, v in AREAS.items())
    cards = []
    for name, area, stars, price, note in HOTELS:
        st = f'<span class="stars">{"★"*int(stars)}</span>' if stars else ""
        pr = f'<span class="price">from €{price}</span>' if price else ""
        q = name + (" Chamonix" if area != "houches" else " Les Houches")
        cards.append(f'''<div class="h-card" data-area="{area}">
  <div class="h-top"><h4>{E(name)}</h4>{st}</div>
  <p class="h-area">📍 {E(AREAS[area])}</p>
  <p class="h-note">{E(note)}</p>
  <div class="h-foot">{pr}<a href="{maps(q)}" target="_blank" rel="noopener">Map & website ↗</a></div>
</div>''')
    return chips, "\n".join(cards)

def bnb():
    def li(rows, badge):
        return "\n".join(f'''<div class="b-row"><div><strong>{E(n)}</strong> <span class="muted">· {E(v)}</span>{badge}<br><span class="small">{E(d)}</span></div>
<a href="{maps(n + ' ' + v)}" target="_blank" rel="noopener">Map ↗</a></div>''' for n, v, d in rows)
    search = "".join(f'<a class="btn btn-ghost sm" href="{E(u)}" target="_blank" rel="noopener">{E(t)} ↗</a>' for t, u in BNB_SEARCH)
    return li(BNB_OFFICIAL, ""), li(BNB_OTHER, ""), search

def dine_cards(rows, show_hours=True):
    out = []
    for name, where, what, hours in rows:
        h = f'<p class="hours">🕖 {E(hours)}</p>' if hours else '<p class="hours muted">🕖 Check today\'s hours on the map</p>'
        out.append(f'''<div class="d-card"><h4>{E(name)}</h4><p class="h-area">📍 {E(where)}</p><p>{E(what)}</p>{h}
<a class="card-link" href="{maps(name + ' Chamonix')}" target="_blank" rel="noopener">Map, menu & hours ↗</a></div>''')
    return "\n".join(out)

def quick():
    out = []
    for cat, rows in DINE_QUICK.items():
        items = "".join(f'<li><a href="{maps(n + " Chamonix")}" target="_blank" rel="noopener"><strong>{E(n)}</strong></a> <span class="muted">· {E(w)}</span><br><span class="small">{E(d)}</span></li>' for n, w, d in rows)
        out.append(f'<div class="q-col"><h4>{E(cat)}</h4><ul>{items}</ul></div>')
    return "\n".join(out)

def acts(rows):
    return "\n".join(f'''<div class="a-card"><div class="a-icon">{ic}</div><div><div class="a-head"><h4>{E(t)}</h4>{kid(k)}</div>
<p>{E(d)}</p>{ext(u)}</div></div>''' for ic, t, k, d, u in rows)

def icons():
    return "\n".join(f'''<div class="i-card"><div class="i-alt">{E(alt)}</div><h4>{E(n)}</h4><p class="i-kids">👨‍👩‍👧 {E(kids)}</p><p>{E(d)}</p>{ext(u)}</div>''' for n, alt, kids, d, u in ICONS)

def hikes():
    lvl = {"Easy": "l-easy", "Moderate": "l-mod", "Hard": "l-hard"}
    return "\n".join(f'''<div class="hk-card"><div class="hk-top"><h4>{E(n)}</h4><span class="lvl {lvl[l]}">{E(l)}</span></div>
<div class="hk-meta"><span>🚡 {E(s)}</span><span>⏱ {E(t)}</span>{kid(k)}</div><p>{E(d)}</p></div>''' for n, s, t, l, k, d in HIKES)

def trips():
    return "\n".join(f'''<div class="t-row"><div class="t-time">🚗 {E(t)}</div><div><h4>{E(p)}</h4><p>{E(d)}</p></div>{kid(k)}</div>''' for p, t, k, d in TRIPS)

def history():
    return "\n".join(f'<div class="tl-item"><div class="tl-year">{E(y)}</div><div><h4>{E(t)}</h4><p>{E(d)}</p></div></div>' for y, t, d in HISTORY)

chips, hotel_cards = hotels()
bnb_off, bnb_oth, bnb_search = bnb()
IG = f"https://instagram.com/{INSTAGRAM}"

page = open(os.path.join(os.path.dirname(__file__), "template.html"), encoding="utf-8").read()
for k, v in {
    "{{IG}}": IG, "{{IGH}}": "@" + INSTAGRAM, "{{SEASON}}": SEASON, "{{UPDATED}}": UPDATED,
    "{{HOTEL_CHIPS}}": chips, "{{HOTELS}}": hotel_cards, "{{HOTEL_COUNT}}": str(len(HOTELS)),
    "{{BNB_OFF}}": bnb_off, "{{BNB_OTH}}": bnb_oth, "{{BNB_SEARCH}}": bnb_search,
    "{{DINE_FINE}}": dine_cards(DINE_FINE), "{{DINE_SAVOY}}": dine_cards(DINE_SAVOY), "{{DINE_QUICK}}": quick(),
    "{{WINTER}}": acts(WINTER), "{{SUMMER}}": acts(SUMMER), "{{ICONS}}": icons(),
    "{{HIKES}}": hikes(), "{{TRIPS}}": trips(), "{{HISTORY}}": history(),
}.items():
    page = page.replace(k, v)
assert "{{" not in page, page[page.index("{{"):page.index("{{")+40]
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
print("index.html written,", len(page), "bytes")
