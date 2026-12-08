import json
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

with open(ROOT / "data/contributions.json", "r", encoding="utf-8") as f:
    payload = json.load(f)

items = sorted(payload["contributions"], key=lambda x: x["date"])
items = [
    {"date": datetime.strptime(x["date"], "%Y-%m-%d").date(), "count": int(x["count"])}
    for x in items
]
first = items[0]["date"]
start = first - timedelta(days=(first.weekday() + 1) % 7)
weeks = (items[-1]["date"] - start).days // 7 + 1
weekly = [0] * weeks
for x in items:
    weekly[(x["date"] - start).days // 7] += x["count"]

total = sum(weekly)
peak = max(weekly)
months = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
month_marks = []
y, m = first.year, first.month
while (y, m) <= (items[-1]["date"].year, items[-1]["date"].month):
    d = date(y, m, 1)
    if d >= first:
        week = (d - start).days // 7
        month_marks.append((week, months[m - 1]))
    m += 1
    if m > 12:
        m = 1
        y += 1

W, H = 1000, 240
L, R, T, B = 76, 964, 72, 196


def build(palette):
    ink = palette["ink"]
    muted = palette["muted"]
    grid = palette["grid"]
    accent = palette["accent"]
    fill = palette["fill"]
    highlight = palette["highlight"]

    def px(i):
        return L + i * (R - L) / max(1, weeks - 1)

    def py(v):
        return B - (v / max(1, peak)) * (B - T)

    out = []
    a = out.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">')
    a('<title id="t">Contribution activity (preview snapshot)</title>')
    a('<desc id="d">A flat weekly contribution area chart for ssking77686, generated locally from public contribution data.</desc>')
    a(f'<text x="36" y="32" font-family="Arial Black, Helvetica Neue, Arial, sans-serif" font-size="14" font-weight="900" fill="{ink}" letter-spacing="0.4">CONTRIBUTION ACTIVITY</text>')
    a(f'<text x="36" y="50" font-family="Cascadia Code, Consolas, monospace" font-size="9" fill="{muted}" letter-spacing="1.2">SSKING77686 · LAST 12 MONTHS · {total} TOTAL</text>')
    a(f'<text x="964" y="32" text-anchor="end" font-family="Cascadia Code, Consolas, monospace" font-size="8" fill="{muted}" letter-spacing="1.4">STATIC SNAPSHOT</text>')

    # grid
    for k in range(5):
        v = peak * k / 4
        yv = py(v)
        a(f'<line x1="{L}" y1="{yv:.1f}" x2="{R}" y2="{yv:.1f}" stroke="{grid}" stroke-width="1" opacity="0.8"/>')
        a(f'<text x="{L - 10}" y="{yv + 3:.1f}" text-anchor="end" font-family="Cascadia Code, Consolas, monospace" font-size="7.5" fill="{muted}">{int(round(v))}</text>')

    # area + line
    pts = " ".join(f"{px(i):.1f},{py(v):.1f}" for i, v in enumerate(weekly))
    area = f"{L},{B} " + pts + f" {R},{B}"
    a(f'<polygon points="{area}" fill="{accent}" opacity="{fill}"/>')
    a(f'<polyline points="{pts}" fill="none" stroke="{accent}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')

    # peak dot
    pi = weekly.index(peak)
    a(f'<circle cx="{px(pi):.1f}" cy="{py(peak):.1f}" r="3.6" fill="{highlight}"/>')
    a(f'<circle cx="{px(pi):.1f}" cy="{py(peak):.1f}" r="7" fill="none" stroke="{highlight}" stroke-opacity="0.35"/>')

    # months
    for week, label in month_marks:
        x = px(week)
        if x > R - 8:
            x = R - 8
        a(f'<text x="{x:.1f}" y="218" font-family="Cascadia Code, Consolas, monospace" font-size="7.5" fill="{muted}" letter-spacing="0.6">{label}</text>')

    a(f'<text x="36" y="232" font-family="Cascadia Code, Consolas, monospace" font-size="8" fill="{muted}" letter-spacing="1.2">WEEKLY CONTRIBUTIONS</text>')
    a(f'<text x="964" y="232" text-anchor="end" font-family="Cascadia Code, Consolas, monospace" font-size="8" fill="{muted}" letter-spacing="1.2">STATIC SVG · MANUALLY UPDATED</text>')
    a('</svg>')
    return "\n".join(out)


dark = {"ink": "#E6EDF3", "muted": "#8B949E", "grid": "#21262D", "accent": "#38BDF8", "fill": "0.15", "highlight": "#F5B700"}
light = {"ink": "#1F2328", "muted": "#59636E", "grid": "#D0D7DE", "accent": "#0969DA", "fill": "0.10", "highlight": "#D97706"}

with open(ROOT / "assets/activity-dark.svg", "w", encoding="utf-8") as f:
    f.write(build(dark))
with open(ROOT / "assets/activity-light.svg", "w", encoding="utf-8") as f:
    f.write(build(light))
print("weekly max", peak, "weeks", weeks, "total", total)
