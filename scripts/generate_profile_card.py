from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

# Edit these values when you want to refresh the card, then run this script.
METRICS = {
    "contributions": "539",
    "repos": "07",
    "platforms": "03",
    "release": "1.6",
    "release_sub": "v1.6.0 · Oct 2026",
}
from html import escape

# ── Pixel wordmark: 5×9 glyphs ─────────────────────────────
GLYPHS = {
    "A": [
        "01110", "11011", "11011", "11011", "11111",
        "11011", "11011", "11011", "11011",
    ],
    "H": [
        "11011", "11011", "11011", "11011", "11111",
        "11011", "11011", "11011", "11011",
    ],
    "I": [
        "11111", "00100", "00100", "00100", "00100",
        "00100", "00100", "00100", "11111",
    ],
    "N": [
        "11011", "11111", "11111", "11011", "11011",
        "11011", "11011", "11011", "11011",
    ],
    "E": [
        "11111", "11000", "11000", "11000", "11110",
        "11000", "11000", "11000", "11111",
    ],
    "Y": [
        "11011", "11011", "11011", "01110", "00100",
        "00100", "00100", "00100", "00100",
    ],
    "G": [
        "01111", "11000", "11000", "11000", "11011",
        "11011", "11011", "11011", "01111",
    ],
    " ": [
        "00000", "00000", "00000", "00000", "00000",
        "00000", "00000", "00000", "00000",
    ],
}


def wordmark_rects(text, x, y, px, color):
    rects = []
    cx = x
    for ch in text:
        glyph = GLYPHS[ch]
        for row, bits in enumerate(glyph):
            for col, bit in enumerate(bits):
                if bit == "1":
                    rects.append(
                        f'<rect x="{cx + col * px}" y="{y + row * px}" width="{px}" height="{px}" fill="{color}"/>'
                    )
        cx += 6 * px
    return rects, cx


# ── Pixel avatar: 28×28, horizontal run-length ────────────
im = Image.open(ROOT / "assets/avatar.jpg").convert("RGB")
w, h = im.size
s = min(w, h)
im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2))
im = im.resize((28, 28), Image.LANCZOS)
im = im.quantize(colors=24, method=Image.MEDIANCUT).convert("RGB")
pix = im.load()

AVATAR_PX = 4


def avatar_rects(x, y):
    rects = []
    for row in range(28):
        col = 0
        while col < 28:
            color = pix[col, row]
            run = 1
            while col + run < 28 and pix[col + run, row] == color:
                run += 1
            rects.append(
                f'<rect x="{x + col * AVATAR_PX}" y="{y + row * AVATAR_PX}" width="{run * AVATAR_PX}" height="{AVATAR_PX}" fill="#{color[0]:02X}{color[1]:02X}{color[2]:02X}"/>'
            )
            col += run
    return rects


# ── Palettes ───────────────────────────────────────────────
LIGHT = {
    "bg": "#FAF9F5", "ink": "#0A0A0A", "sub": "#3F3F46", "muted": "#71717A",
    "accent": "#00A3CC", "secondary": "#2370E8", "tertiary": "#2BA676",
    "highlight": "#F5B700", "pattern_bg": "#7CC4FA", "pattern_fg": "#4CA4EC",
    "bar_bg": "#0A0A0A", "bar_fg": "#FAF9F5",
}
DARK = {
    "bg": "#101115", "ink": "#F4F4F6", "sub": "#B4B6C2", "muted": "#7C8091",
    "accent": "#38BDF8", "secondary": "#60A5FA", "tertiary": "#22C98A",
    "highlight": "#F5B700", "pattern_bg": "#14243A", "pattern_fg": "#1F3C63",
    "bar_bg": "#F4F4F6", "bar_fg": "#101115",
}


def build(p):
    W, H = 846, 300
    out = []
    a = out.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">')
    a('<title id="t">ahine Yang — student, reader, builder of Chapterbound</title>')
    a('<desc id="d">A Swiss Bauhaus pixel profile card: monumental pixel wordmark, pixel avatar in a blue checker frame, one-line build status and four contribution metrics.</desc>')
    a('<defs>')
    a(f'<pattern id="checker" width="16" height="16" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="{p["pattern_bg"]}"/><rect x="8" y="8" width="8" height="8" fill="{p["pattern_fg"]}"/></pattern>')
    a('<style>')
    a('@keyframes calmCursor { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0.12; } }')
    a('.cursor { animation: calmCursor 1.3s steps(1, end) infinite; }')
    a('@media (prefers-reduced-motion: reduce) { .cursor { animation: none !important; opacity: 1; } }')
    a('</style>')
    a('</defs>')

    a(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{p["bg"]}"/>')
    a(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" fill="none" stroke="{p["ink"]}" stroke-width="2"/>')

    # top meta
    a(f'<text x="24" y="24" font-family="Arial Black, Helvetica Neue, Arial, sans-serif" font-size="11.5" font-weight="900" fill="{p["ink"]}" letter-spacing="0.4">AHINE YANG</text>')
    a(f'<text x="112" y="24" font-family="Helvetica Neue, Arial, sans-serif" font-size="11.5" fill="{p["muted"]}">(student · reader · builder)</text>')
    a(f'<text x="822" y="24" text-anchor="end" font-family="Cascadia Code, Consolas, monospace" font-size="10.5" font-weight="700" fill="{p["accent"]}">github.com/ssking77686</text>')
    a(f'<rect x="24" y="36" width="798" height="1.5" fill="{p["ink"]}"/>')

    # description
    a(f'<text x="24" y="60" font-family="Helvetica Neue, Arial, sans-serif" font-size="14" font-weight="700" fill="{p["ink"]}">Building Chapterbound — a local-first EPUB reader with an RPG-style compendium.</text>')
    a(f'<text x="24" y="80" font-family="Helvetica Neue, Arial, sans-serif" font-size="12" fill="{p["sub"]}">TypeScript · React · epub.js · Tauri v2 · Capacitor · IndexedDB  —  one codebase, three shells.</text>')

    # wordmark
    rects, end_x = wordmark_rects("AHINE YANG", 24, 98, 8, p["ink"])
    out.extend(rects)
    a(f'<rect x="{end_x + 2}" y="{98 + 8 * 7}" width="16" height="16" fill="{p["highlight"]}"/>')
    a(f'<rect x="{end_x + 20}" y="{98 + 8 * 7}" width="7" height="7" fill="{p["secondary"]}"/>')

    # avatar frame
    fx, fy = 648, 82
    fw = 136
    a(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fw}" fill="url(#checker)" stroke="{p["ink"]}" stroke-width="2"/>')
    ax, ay = fx + 12, fy + 12
    a(f'<rect x="{ax}" y="{ay}" width="{28*AVATAR_PX}" height="{28*AVATAR_PX}" fill="{p["bg"]}"/>')
    out.extend(avatar_rects(ax, ay))
    a(f'<rect x="{ax}" y="{ay}" width="{28*AVATAR_PX}" height="{28*AVATAR_PX}" fill="none" stroke="{p["ink"]}" stroke-width="1"/>')
    a(f'<text x="{fx + fw/2}" y="{fy + fw + 18}" text-anchor="middle" font-family="Cascadia Code, Consolas, monospace" font-size="9.5" fill="{p["muted"]}">(ahine yang)</text>')

    # CLI bar
    bar_x, bar_y, bar_w, bar_h = 24, 184, 600, 28
    a(f'<rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" fill="{p["bar_bg"]}"/>')
    a(f'<text x="36" y="{bar_y + 18}" font-family="Cascadia Code, Consolas, monospace" font-size="11.5" fill="{p["bar_fg"]}"><tspan fill="{p["accent"]}" font-weight="700">$</tspan> currently building Chapterbound — books, but make it a little magical</text>')
    a(f'<rect class="cursor" x="536" y="{bar_y + 8}" width="9" height="13" fill="{p["accent"]}"/>')

    # metrics
    cols = [
        (24, METRICS["contributions"], "CONTRIBUTIONS", "last 12 months", p["highlight"]),
        (226, METRICS["repos"], "PUBLIC REPOS", "on GitHub", p["secondary"]),
        (428, METRICS["platforms"], "PLATFORMS", "web · desktop · android", p["tertiary"]),
        (630, METRICS["release"], "LATEST RELEASE", METRICS["release_sub"], p["accent"]),
    ]
    for cx, value, label, sub, color in cols:
        a(f'<rect x="{cx}" y="244" width="182" height="2" fill="{p["ink"]}"/>')
        a(f'<rect x="{cx}" y="260" width="10" height="10" fill="{color}"/>')
        a(f'<text x="{cx + 22}" y="278" font-family="Arial Black, Helvetica Neue, Arial, sans-serif" font-size="22" font-weight="900" fill="{p["ink"]}">{value}</text>')
        a(f'<text x="{cx + 78}" y="269" font-family="Helvetica Neue, Arial, sans-serif" font-size="11.5" font-weight="700" fill="{p["ink"]}">{label}</text>')
        a(f'<text x="{cx + 78}" y="284" font-family="Helvetica Neue, Arial, sans-serif" font-size="9.5" fill="{p["muted"]}">{sub}</text>')

    a('</svg>')
    return "\n".join(out)


with open(ROOT / "assets/swiss-hero-light.svg", "w", encoding="utf-8") as f:
    f.write(build(LIGHT))
with open(ROOT / "assets/swiss-hero-dark.svg", "w", encoding="utf-8") as f:
    f.write(build(DARK))
print("written")
