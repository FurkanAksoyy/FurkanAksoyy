"""Interlinear-gloss header and coda SVGs for the GitHub profile.

Widths are measured with Gelasio, which is metric-compatible with Georgia,
so column spacing matches what most visitors will actually see.
"""
import sys
from html import escape as esc
from PIL import ImageFont

OUT = sys.argv[1]
FONT_DIR = "/usr/share/fonts/truetype/google-fonts/ofl/gelasio/"
REG = FONT_DIR + "Gelasio[wght].ttf"
ITA = FONT_DIR + "Gelasio-Italic[wght].ttf"

THEMES = {
    # GitHub's own text colors, so the header sits on the page instead of on a card
    "light": dict(ink="#1f2328", muted="#59636e", rule="#d1d9e0", acc="#a0412a"),
    "dark": dict(ink="#e6edf3", muted="#8b949e", rule="#30363d", acc="#e8896b"),
}
SERIF = "Georgia, Gelasio, Cambria, 'Times New Roman', serif"

SRC_PX, GL_PX = 23, 17


def width(text, path, px):
    return ImageFont.truetype(path, px).getlength(text)


def is_label(s):
    return (s.isupper() and s != "SQL") or s[:1].isdigit()


def gloss_width(g):
    w = 0
    for chunk in g.replace(".", "-").split("-"):
        w += width(chunk.upper(), REG, GL_PX * 0.8) if is_label(chunk) else width(chunk, REG, GL_PX)
    return w + width("-", REG, GL_PX) * (g.count("-") + g.count("."))


def col_width(src, gl):
    return max(width(src, ITA, SRC_PX), gloss_width(gl)) * 1.06 + 26


def morph(word, acc):
    return f'<tspan fill="{acc}">-</tspan>'.join(esc(p) for p in word.split("-"))


def gloss(g, acc):
    out = []
    for part in g.split("-"):
        segs = [f'<tspan class="sc">{esc(s.lower())}</tspan>' if is_label(s) else esc(s)
                for s in part.split(".")]
        out.append('<tspan class="sc">.</tspan>'.join(segs))
    return f'<tspan fill="{acc}">-</tspan>'.join(out)


def example(num, rows, translation, x0, y0, t, row_gap=76):
    out = [f'<text x="{x0}" y="{y0}" class="num">({num})</text>']
    y = y0
    for row in rows:
        x = x0 + 54
        for src, gl in row:
            out.append(f'<text x="{x:.0f}" y="{y}" class="src">{morph(src, t["acc"])}</text>')
            out.append(f'<text x="{x:.0f}" y="{y + 29}" class="gl">{gloss(gl, t["acc"])}</text>')
            x += col_width(src, gl)
        y += row_gap
    lines = translation if isinstance(translation, list) else [translation]
    for i, line in enumerate(lines):
        txt = ("‘" if i == 0 else "") + esc(line) + ("’" if i == len(lines) - 1 else "")
        out.append(f'<text x="{x0 + 54}" y="{y - row_gap + 66 + i * 22}" class="tr">{txt}</text>')
    return "\n".join(out)


STYLE = """
text {{ font-family: {serif}; fill: {ink}; }}
.name {{ font-size: 42px; }}
.meta {{ font-size: 13.5px; fill: {muted}; letter-spacing: 1.6px; }}
.num {{ font-size: 19px; fill: {muted}; }}
.src {{ font-size: 23px; font-style: italic; }}
.gl {{ font-size: 17px; }}
.sc {{ font-variant: small-caps; letter-spacing: .5px; }}
.tr {{ font-size: 18px; fill: {muted}; }}
.foot {{ font-size: 14px; fill: {muted}; }}
.foot .sc {{ fill: {ink}; }}
.foot.big {{ font-size: 15.5px; }}
.head {{ font-size: 15px; letter-spacing: 2.6px; fill: {ink}; }}
"""

HEAD = [("Türkçe", "Turkish"), ("soru-lar-ı", "question-PL-ACC"), ("SQL-e", "SQL-DAT"),
        ("çevir-en", "translate-PTCP"), ("sistem-ler", "system-PL"), ("kur-uyor-um.", "build-PROG-1SG")]
HEAD_TR = "I build systems that turn Turkish questions into SQL."
CODA = [("Boş", "free"), ("zaman-ım-da", "time-1SG.POSS-LOC"), ("satranç", "chess"),
        ("oyna-r,", "play-AOR"), ("felsefe", "philosophy"), ("oku-r-um.", "read-AOR-1SG")]
CODA_TR = "In my free time I play chess and read philosophy."
LABEL = "Furkan Aksoy. Türkçe soruları SQL'e çeviren sistemler kuruyorum. " + HEAD_TR
CODA_LABEL = "Boş zamanımda satranç oynar, felsefe okurum. " + CODA_TR


KEY = [("1SG", "first person singular"), ("ACC", "accusative"), ("AOR", "aorist"), ("DAT", "dative"),
       ("LOC", "locative"), ("PL", "plural"), ("POSS", "possessive"), ("PROG", "progressive"),
       ("PTCP", "participle")]


def key(items):
    return " · ".join(f'<tspan class="sc">{a.lower()}</tspan> {b}' for a, b in items)


def svg(w, h, label, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}">\n<style>{STYLE.format(serif=SERIF, **t)}</style>\n'
            f'{body}\n</svg>\n')


def header_wide(t):
    # key moved to the coda as end matter; header now ends on the translation
    W, H = 960, 266
    body = "\n".join([
        '<text x="2" y="68" class="name">Furkan Aksoy</text>',
        f'<text x="{W - 2}" y="50" class="meta" text-anchor="end">SOFTWARE ENGINEER</text>',
        f'<text x="{W - 2}" y="70" class="meta" text-anchor="end">MALTEPE UNIVERSITY ’26 · ISTANBUL</text>',
        f'<line x1="2" y1="98" x2="{W - 2}" y2="98" stroke="{t["rule"]}"/>',
        example(1, [HEAD], HEAD_TR, 2, 158, t),
    ])
    return svg(W, H, LABEL, body, t)


def header_narrow(t):
    # drawn at 400 so a 340px phone column scales it by ~0.85, not ~0.63
    W, H = 400, 424
    body = "\n".join([
        '<text x="2" y="52" class="name">Furkan Aksoy</text>',
        '<text x="3" y="80" class="meta">SOFTWARE ENGINEER · MALTEPE ’26</text>',
        f'<line x1="2" y1="104" x2="{W - 2}" y2="104" stroke="{t["rule"]}"/>',
        example(1, [HEAD[:2], HEAD[2:4], HEAD[4:]], ["I build systems that turn Turkish", "questions into SQL."],
                2, 154, t, row_gap=70),
    ])
    return svg(W, H, LABEL, body, t)


def coda_wide(t):
    W, H = 960, 196
    body = "\n".join([
        f'<line x1="2" y1="14" x2="{W - 2}" y2="14" stroke="{t["rule"]}"/>',
        example(2, [CODA], CODA_TR, 2, 60, t),
        f'<text x="2" y="164" class="foot"><tspan class="sc">abbreviations</tspan></text>',
        f'<text x="2" y="186" class="foot">{key(KEY)}</text>',
    ])
    return svg(W, H, CODA_LABEL, body, t)


def coda_narrow(t):
    # abbreviations a size larger than on desktop, two per line, so they stay readable on a phone
    groups = [KEY[i:i + 2] for i in range(0, len(KEY), 2)]
    y0 = 326
    W, H = 400, y0 + 24 * len(groups) + 18
    lines = [f'<line x1="2" y1="14" x2="{W - 2}" y2="14" stroke="{t["rule"]}"/>',
             example(2, [CODA[:2], CODA[2:4], CODA[4:]], ["In my free time I play chess", "and read philosophy."],
                     2, 60, t, row_gap=70),
             f'<text x="2" y="{y0}" class="foot big"><tspan class="sc">abbreviations</tspan></text>']
    for n, g in enumerate(groups, 1):
        lines.append(f'<text x="2" y="{y0 + 24 * n}" class="foot big">{key(g)}</text>')
    body = "\n".join(lines)
    return svg(W, H, CODA_LABEL, body, t)


SECTIONS = ["Work", "Papers", "Community"]


def section_head(name, t):
    # small-caps serif label with a short accent rule, drawn at natural size (no width=100%)
    W, H = 240, 44
    body = "\n".join([
        f'<line x1="2" y1="9" x2="26" y2="9" stroke="{t["acc"]}" stroke-width="1.5"/>',
        f'<text x="2" y="30" class="head">{esc(name.upper())}</text>',
    ])
    return svg(W, H, name, body, t)


for name, t in THEMES.items():
    # GitHub's theme switcher ignores max-width in <picture> media queries,
    # so only the wide layouts are used. The narrow builders are kept for reference.
    for fn, f in [("header", header_wide), ("coda", coda_wide)]:
        open(f"{OUT}/{fn}-{name}.svg", "w").write(f(t))
    for s in SECTIONS:
        open(f"{OUT}/h-{s.lower()}-{name}.svg", "w").write(section_head(s, t))
print("ok")
