"""Build public/data/freedict-nl-en.json from the FreeDict Dutch-English dictionary.

Source: https://github.com/freedict/fd-dictionaries (nld-eng/nld-eng.tei), FreeDict, GPL-2.0-or-later.
Usage:  python3 tools/build_dictionary.py path/to/nld-eng.tei

Output: {"source": …, "licence": …, "entries": [[nl, en], …]} sorted by Dutch word.
`en` = senses joined with "; ", translations inside one sense with ", ".
Translations whose spaces were lost in the source ("brandofCain", "goonfoot") are dropped
(checked against the wordfreq English list; build-time only).
"""
import json, re, sys, html, os

from wordfreq import zipf_frequency  # build-time only (pip install wordfreq)

GLUED = re.compile(r"[a-z][A-Z]")


def clean(q: str) -> str | None:
    q = re.sub(r"\s+", " ", html.unescape(q).strip())
    if not q or GLUED.search(q):
        return None
    # A single long word that English doesn't know is almost always a phrase whose spaces were lost.
    if " " not in q and len(q) >= 8 and zipf_frequency(q, "en") == 0:
        return None
    return q


def main(src: str) -> None:
    s = open(src, encoding="utf-8").read()
    out = {}
    for e in re.findall(r"<entry\b.*?</entry>", s, re.S):
        orth = re.search(r"<orth>(.*?)</orth>", e, re.S)
        if not orth:
            continue
        nl = html.unescape(orth.group(1)).strip().replace("\u0133", "ij").replace("\u0132", "IJ")   # ĳ ligature → ij
        senses = []
        for sense in re.findall(r"<sense\b.*?</sense>", e, re.S) or [e]:
            qs = [c for c in (clean(q) for q in re.findall(r"<quote>(.*?)</quote>", sense, re.S)) if c]
            qs = list(dict.fromkeys(qs))
            if qs:
                senses.append(", ".join(qs))
        if not senses:
            continue
        prev = out.get(nl)
        out[nl] = (prev + "; " if prev else "") + "; ".join(senses)
    entries = sorted(out.items(), key=lambda kv: (kv[0].lower(), kv[0]))
    doc = {
        "source": "FreeDict Dutch-English dictionary (nld-eng 0.2), https://freedict.org",
        "licence": "GNU General Public License 2.0 or later",
        "entries": [[k, v] for k, v in entries],
    }
    dst = os.path.join(os.path.dirname(__file__), "..", "public", "data", "freedict-nl-en.json")
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, separators=(",", ":"))
    print(len(entries), "entries →", os.path.getsize(dst) // 1024, "KB")


if __name__ == "__main__":
    main(sys.argv[1])
