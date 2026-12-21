#!/usr/bin/env python3
"""Rate the site's recordings and keep a review list (public/data/audio-review.json, shown on /debug › Controleren).

    python3 tools/audio/review.py rate              # measure new/changed files only (unchanged files keep their status)
    python3 tools/audio/review.py rate --all        # measure everything again
    python3 tools/audio/review.py apply FILE.txt    # the user's marks from /debug › Controleren › Exporteer
    python3 tools/audio/review.py ok PATH… --note "…"   # Claude checked a flagged file itself and finds it fine

Statuses (per audio path, with the file's hash, so a changed file is measured again):
    ok-auto    measured, nothing odd — not listed for review, never measured again while the file is unchanged
    check      measured, something may be off (reasons) → listed on /debug for the user
    ok-claude  flagged, but Claude looked again (measurements, neighbours) and finds it fine
    ok-user    the user listened and marked it fine
    redo       the user wants it re-recorded (shown as a set in the Opnamestudio)
The user's marks (ok-user, redo) always win and are kept until the file changes.
Each set (group + voice) gets a control sample: a file rated fine with the loudness closest to the set's median.

Needs: numpy, scipy, ffmpeg, php (reads the expected lines via `php public/debug/index.php lines`).
"""
import argparse, datetime, hashlib, json, os, re, subprocess, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from import_studio import k_weight  # noqa: E402

SR = 44100
OUT = os.path.join(ROOT, "public", "data", "audio-review.json")
REASONS = {
    "start": ("Begin mogelijk afgekapt", "Start may be cut off"),
    "end": ("Einde mogelijk afgekapt", "End may be cut off"),
    "noise": ("Veel ruis", "Noisy"),
    "loud": ("Veel harder dan de rest van de set", "Much louder than the rest of the set"),
    "soft": ("Veel zachter dan de rest van de set", "Much softer than the rest of the set"),
    "short": ("Korter dan verwacht — mist er een stuk?", "Shorter than expected — part missing?"),
    "long": ("Langer dan verwacht — extra geluid?", "Longer than expected — extra sound?"),
    "clip": ("Overstuurd", "Clipping"),
}


def expected_lines():
    r = subprocess.run(["php", os.path.join(ROOT, "public", "debug", "index.php"), "lines"], capture_output=True, text=True, cwd=ROOT)
    return json.loads(r.stdout)


def letters_of(text):
    """Rough amount of speech: letters, digits counted as a spoken number (~5 letters each)."""
    return len(re.sub(r"[^a-zA-ZëéïöüáèàÉ]", "", text)) + 5 * len(re.findall(r"\d", text))


def measure(L):
    p = os.path.join(ROOT, "public", "audio", L["path"])
    raw = open(p, "rb").read()
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                                     capture_output=True).stdout, dtype=np.int16).astype(float) / 32768
    n = int(.01 * SR)
    f = x[: len(x) // n * n].reshape(-1, n)
    r = 10 * np.log10((f ** 2).mean(1) + 1e-12)
    sp = r > r.max() - 20
    kf = k_weight(x)[: len(f) * n].reshape(-1, n)
    speech = 10 * np.log10((f[sp] ** 2).mean() + 1e-12)
    return dict(path=L["path"], hash=hashlib.md5(raw).hexdigest()[:12], dur=round(len(x) / SR, 2),
                loud=round(float(-0.691 + 10 * np.log10((kf[sp] ** 2).mean() + 1e-12)), 2),
                head=round(float(r[:2].max() - speech), 1), tail=round(float(r[-2:].max() - speech), 1),
                floor=round(float(np.percentile(r, 5)), 1), clip=int((np.abs(x) > .995).sum()), voiced=round(float(sp.sum() * .01), 2))


def reasons_for(L, m, set_median):
    R = []
    spelled = bool(re.search(r"\b[A-Za-z]-[A-Za-z]\b", L["text"]))
    n = max(letters_of(L["text"]), 1)
    exp = .13 if n < 3 else .084 if n < 8 else .059 if n < 20 else .048        # seconds of voice per letter (site medians)
    rate = m["voiced"] / n / exp
    d = m["loud"] - set_median
    if m["head"] > -18: R.append("start")
    if m["tail"] > -18: R.append("end")
    if m["floor"] > -45: R.append("noise")
    if d > 5: R.append("loud")
    if d < -5: R.append("soft")
    if rate < .45: R.append("short")
    if rate > 2.4 and not spelled: R.append("long")
    if m["clip"] > 3: R.append("clip")
    return R, round(d, 1)


def load():
    if os.path.exists(OUT):
        return json.load(open(OUT, encoding="utf-8"))
    return {"version": 1, "files": {}, "controls": {}}


def save(db):
    db["updated"] = datetime.date.today().isoformat()
    db["files"] = dict(sorted(db["files"].items()))
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(db, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def cmd_rate(all_files):
    db = load()
    lines = [L for L in expected_lines() if L["exists"]]
    by_path = {L["path"]: L for L in lines}
    todo = []
    for L in lines:
        e = db["files"].get(L["path"])
        h = hashlib.md5(open(os.path.join(ROOT, "public", "audio", L["path"]), "rb").read()).hexdigest()[:12]
        if all_files or not e or e.get("hash") != h or "loud" not in e:
            todo.append(L)
    with ProcessPoolExecutor(2) as ex:
        measured = {m["path"]: m for m in ex.map(measure, todo, chunksize=8)}
    # set medians use every file of the set (old measurements + new)
    sets = defaultdict(list)
    for L in lines:
        m = measured.get(L["path"]) or db["files"].get(L["path"])
        sets[(L["group"], L["variant"])].append(m["loud"])
    med = {k: float(np.median(v)) for k, v in sets.items()}
    today = datetime.date.today().isoformat()
    counts = defaultdict(int)
    for path, m in measured.items():
        L = by_path[path]
        R, d = reasons_for(L, m, med[(L["group"], L["variant"])])
        old = db["files"].get(path, {})
        e = {k: m[k] for k in ("hash", "dur", "loud", "floor")}
        e["dloud"] = d
        if old.get("hash") == m["hash"] and old.get("status") in ("ok-user", "redo", "ok-claude"):
            e.update({k: old[k] for k in ("status", "by", "date", "note") if k in old})   # keep marks on unchanged files
        else:
            e.update(status="check" if R else "ok-auto", by="measure", date=today)
        if R: e["reasons"] = R
        db["files"][path] = e
        counts[e["status"]] += 1
    for path in list(db["files"]):                  # files that no longer exist
        if path not in by_path: del db["files"][path]
    # control sample per set: a fine file closest to the set's median loudness
    db["controls"] = {}
    for (g, v), _ in sets.items():
        cands = [(abs(db["files"][L["path"]]["loud"] - med[(g, v)]), L["path"]) for L in lines
                 if L["group"] == g and L["variant"] == v and db["files"][L["path"]]["status"] in ("ok-auto", "ok-claude", "ok-user")]
        if cands: db["controls"][f"{g}|{v}"] = min(cands)[1]
    db["reasons"] = {k: {"nl": a, "en": b} for k, (a, b) in REASONS.items()}
    save(db)
    total = defaultdict(int)
    for e in db["files"].values(): total[e["status"]] += 1
    print(f"measured {len(measured)} file(s): {dict(counts)} · all files now: {dict(total)}")
    for path, e in db["files"].items():
        if e["status"] == "check" and path in measured:
            print(f"  check  {path:60} {', '.join(e.get('reasons', []))}  (loud {e['dloud']:+.1f} dB vs set)")


def cmd_apply(fn):
    """Lines like `OK<TAB>t1-03/kop.nl.mp3` / `OPNIEUW<TAB>…` (the export from /debug › Controleren)."""
    db = load(); today = datetime.date.today().isoformat(); n = defaultdict(int)
    for line in open(fn, encoding="utf-8"):
        m = re.match(r"^(OK|OPNIEUW|REDO)\s+(\S+\.mp3)", line.strip())
        if not m: continue
        path = m.group(2)
        if path not in db["files"]: print("unknown file:", path); continue
        st = "ok-user" if m.group(1) == "OK" else "redo"
        db["files"][path].update(status=st, by="user", date=today); n[st] += 1
    save(db); print("applied:", dict(n))


def cmd_ok(paths, note):
    db = load(); today = datetime.date.today().isoformat()
    for p in paths:
        if p not in db["files"]: print("unknown file:", p); continue
        if db["files"][p]["status"] in ("ok-user", "redo"): print("user mark kept:", p); continue
        db["files"][p].update(status="ok-claude", by="claude", date=today)
        if note: db["files"][p]["note"] = note
    save(db)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rate"); r.add_argument("--all", action="store_true")
    a = sub.add_parser("apply"); a.add_argument("file")
    o = sub.add_parser("ok"); o.add_argument("paths", nargs="+"); o.add_argument("--note", default="")
    args = ap.parse_args()
    if args.cmd == "rate": cmd_rate(args.all)
    elif args.cmd == "apply": cmd_apply(args.file)
    else: cmd_ok(args.paths, args.note)
