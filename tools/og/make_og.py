"""
Link-preview images (Open Graph) for Discord, Telegram, WhatsApp …  → public/assets/og/*.png (1200×630).
One per lesson + landing, theme pages, pronunciation page and Zinnenmixer, in the site's own style.

Re-run after adding or renaming lessons:
    pip install --break-system-packages pillow fonttools brotli
    python3 tools/og/make_og.py
"""
import json, math, os, sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "assets", "og")
S = 2                                   # draw at 2× and scale down = smooth edges
W, H = 1200, 630

C = dict(bg="#fff8f5", primary="#a04100", pc="#ffdbcb", onpc="#341100", text="#231a15", muted="#53443c",
         tc="#d7e2ff", ontc="#001a40", line="#f6e5dc")

# Static instances of the site's variable font (Roboto Flex)
_fonts = {}
def font(size, wght=400, wdth=100):
    key = (wght, wdth)
    if key not in _fonts:
        path = f"/tmp/robotoflex-{wght}-{wdth}.ttf"
        if not os.path.exists(path):
            f = TTFont(os.path.join(PUB, "assets", "fonts", "roboto-flex-latin.woff2")); f.flavor = None
            instantiateVariableFont(f, {"wght": wght, "wdth": wdth, "opsz": 144 if wght >= 700 else 14}, inplace=True)
            f.save(path)
        _fonts[key] = path
    return ImageFont.truetype(_fonts[key], size * S)

SHAPES = {"cookie9": (9, .07), "sunny": (8, .045), "clover4": (4, .16), "flower": (6, .13), "softBurst": (12, .05)}
def shape(d, cx, cy, r, name, fill):
    lobes, amp = SHAPES[name]
    pts = []
    for i in range(720):
        t = i / 720 * 2 * math.pi
        rr = r * (1 + amp * math.cos(lobes * t)) / (1 + amp)
        pts.append(((cx + rr * math.cos(t - math.pi / 2)) * S, (cy + rr * math.sin(t - math.pi / 2)) * S))
    d.polygon(pts, fill=fill)

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        nxt = (cur + " " + w).strip()
        if d.textlength(nxt, font=f) <= width * S or not cur: cur = nxt
        else: lines.append(cur); cur = w
    return lines + [cur] if cur else lines

def card(name, eyebrow, title, sub, badge, shape_name="cookie9", badge_colors=("pc", "onpc")):
    img = Image.new("RGB", (W * S, H * S), C["bg"])
    d = ImageDraw.Draw(img)
    # big badge shape on the right, bleeding off the edge a little
    fill, on = C[badge_colors[0]], C[badge_colors[1]]
    shape(d, 950, 330, 265, shape_name, fill)
    size = 150 if len(badge) <= 3 else 110 if len(badge) <= 5 else 84
    bf = font(size, 850, 115)
    bw = d.textlength(badge, font=bf)
    asc, desc = bf.getmetrics()
    d.text((950 * S - bw / 2, 330 * S - (asc - desc * .2) / 2 - 6 * S), badge, font=bf, fill=on)
    # brand
    shape(d, 88, 84, 30, "cookie9", C["primary"])
    bf2 = font(40, 800, 115)
    d.text((132 * S, 60 * S), "Leer", font=bf2, fill=C["text"])
    d.text((132 * S + d.textlength("Leer ", font=bf2), 60 * S), "NL", font=bf2, fill=C["primary"])
    # texts
    x, y, width = 60, 190, 600
    ef = font(28, 700, 100)
    d.text((x * S, y * S), eyebrow, font=ef, fill=C["primary"]); y += 52
    tsize = 76
    while True:
        tf = font(tsize, 820, 110)
        lines = wrap(d, title, tf, width)
        if len(lines) <= 2 or tsize <= 52: break
        tsize -= 6
    for ln in lines[:3]:
        d.text((x * S, y * S), ln, font=tf, fill=C["text"]); y += tsize * 1.12
    y += 14
    sf = font(32, 420, 100)
    for ln in wrap(d, sub, sf, width)[:3]:
        d.text((x * S, y * S), ln, font=sf, fill=C["muted"]); y += 44
    # footer
    ff = font(24, 600, 100)
    d.text((x * S, (H - 70) * S), "Dutch A1–A2 for English speakers", font=ff, fill=C["muted"])
    img.resize((W, H), Image.LANCZOS).save(os.path.join(OUT, name + ".png"))
    print("  og/" + name + ".png")

def main():
    os.makedirs(OUT, exist_ok=True)
    themes = json.load(open(os.path.join(PUB, "data", "themes.json")))
    card("home", "A1–A2 · voor Engelstaligen", "Leer Nederlands",
         "Learn Dutch basics with short audio lessons — listen, repeat, practise.", "Hallo!", "cookie9")
    card("uitspraak", "Uitspraak · Pronunciation", "Alle klanken",
         "Every Dutch letter and sound — listen, then say it yourself.", "ui", "sunny", ("tc", "ontc"))
    card("spel", "Spel · Game", "Zinnenmixer",
         "Record words in your own voice — the game mixes them into new sentences.", "mix", "softBurst", ("tc", "ontc"))
    card("station", "Spel · Game", "Op tijd!",
         "Train, plane, bus, metro and tram: listen, read the screens and get there in time.", "7b", "softBurst", ("tc", "ontc"))
    card("voortgang", "Voortgang · Progress", "Voortgang meenemen",
         "Move your lessons, profile and recordings between phone and computer with one small file.", "1:1", "sunny", ("pc", "onpc"))
    card("theorie", "Theorie · CBR · Licence B", "Theorie-examen",
         "Practise the Dutch car theory exam: random priority junctions, rules and a mock exam.", "B", "clover4", ("tc", "ontc"))
    card("spellen", "Spel · Game · Spelling", "Spellen",
         "Play with the Dutch you know: a sentence mixer, a station game and a crossword.", "spel", "softBurst", ("tc", "ontc"))
    card("liedjes", "Spel · Luisteren · Listening", "Liedjes",
         "Dutch songs with the words running along with the video. Tap any word for its meaning.", "la la", "sunny", ("tc", "ontc"))
    card("woordenboek", "Woordenboek · Dictionary", "Woordenboek",
         "Look up Dutch and English words — lesson words with pronunciation and audio, plus your Duolingo words.", "a-z", "flower", ("tc", "ontc"))
    card("extra", "Extra · Extras", "Extra",
         "Handy extras: the Dutch–English dictionary, Dutch car theory practice (beta) and where everything comes from.", "+", "flower", ("pc", "onpc"))
    card("kruiswoord", "Spel · Game", "Kruiswoordpuzzel",
         "A new Dutch crossword every time, made from the words you know. English clue, Dutch answer.", "IJS", "clover4", ("pc", "onpc"))
    card("cijfers", "Cijfers · Grades", "Cijferlijst",
         "Your grades for every quiz (SO), test (toets) and exam, from 1 to 10 — with the weighted average.", "7,5", "clover4", ("tc", "ontc"))
    card("a2", "A2 · Basis · Elementary", "A2 — alle thema's",
         "Work, home, health, agencies, school and everyday life — the next step after A1.", "A2", "sunny", ("tc", "ontc"))
    card("a1", "A1 · Beginner · Starter", "Alle thema's",
         "Every A1 theme in one place — open a theme and pick up where you left off.", "A1", "cookie9")
    for theme in themes["themes"]:
        review = theme.get("kind") == "review"
        label = "Herhaling" if review else f"Thema {theme['id']}"
        colors = ("tc", "ontc") if review else ("pc", "onpc")
        if review:
            card(f"thema-{theme['id']}", f"{theme['level']} · Herhaling · Review", "Herhaling",
                 "Go over what you learned in class: verbs, de or het, word order — with lots of practice.", "H", "sunny", colors)
        else:
            card(f"thema-{theme['id']}", f"{theme['level']} · {label}", theme["nl"], theme["en"], str(theme["id"]), "cookie9")
        for i, l in enumerate(theme["lessons"]):
            if not l.get("ready"): continue
            if l.get("kind") in ("so", "toets"):   # SO / toets: no lesson number; tertiary colours
                kindLabel = "SO · Quiz" if l["kind"] == "so" else "Toets · Test"
                card(l["id"], f"{label} · {theme['nl']} · {kindLabel}", l["nl"], l["en"], l["number"], "clover4", ("tc", "ontc"))
                continue
            eyebrow = f"{label} · Les {l['number']}" if review else f"{label} · {theme['nl']} · Les {l['number']}"
            card(l["id"], eyebrow, l["nl"], l["en"], l["number"], ["cookie9", "sunny", "clover4", "flower"][i % 4], colors)

if __name__ == "__main__":
    main()
