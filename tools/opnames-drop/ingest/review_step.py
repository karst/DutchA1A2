"""Review list (public/data/audio-review.json, /debug › Controleren) for the files this run wrote.

`python3 tools/audio/review.py rate` lists every expected line through PHP, finds the new/changed files and measures
them. This app already knows which files are new (it just wrote them), so it skips the PHP step and rates exactly
those, with review.py's own functions:
    measure()      — done in the worker right after encoding (see worker.py)
    reasons_for()  — the same flags: start/end cut, noise, ±5 dB from the set, shorter/longer than the text, clipping
    load()/save()  — the same JSON file and format; the user's marks on unchanged files are kept, as in cmd_rate
The text for the length check is the line's slug with spaces ("ik-ben-sam" → "ik ben sam"): the same letters and
digits as the real text, so the check gives the same result. Not done here (only review.py rate --all does it):
removing entries of files that no longer exist.
"""
import datetime
from collections import defaultdict


def variant_of(path):
    return "native" if path.endswith(".nl.mp3") else "accent"


def apply_marks(R, beoordeling_file):
    """The marks in the zip's beoordeling.txt, before new audio is written (as import_studio.py does)."""
    R.cmd_apply(beoordeling_file)


def update(R, rated):
    """rated: [(line, measurement)] with line = {path, group, variant, text}. Returns (counts, flagged paths)."""
    if not rated:
        return {}, []
    db = R.load()
    measured = {L["path"]: (L, m) for L, m in rated}
    touched = {(L["group"], L["variant"]) for L, _ in rated}

    def in_set(path, g, v):
        return path.split("/", 1)[0] == g and variant_of(path) == v

    # set medians over every rated file of the set: earlier measurements + this run
    med = {}
    for g, v in touched:
        louds = [m["loud"] for p, (L, m) in measured.items() if in_set(p, g, v)]
        louds += [e["loud"] for p, e in db["files"].items() if p not in measured and in_set(p, g, v) and "loud" in e]
        louds.sort()
        n = len(louds)
        med[(g, v)] = louds[n // 2] if n % 2 else (louds[n // 2 - 1] + louds[n // 2]) / 2
    today = datetime.date.today().isoformat()
    counts, flagged = defaultdict(int), []
    for path, (L, m) in measured.items():
        reasons, d = R.reasons_for(L, m, med[(L["group"], L["variant"])])
        old = db["files"].get(path, {})
        e = {k: m[k] for k in ("hash", "dur", "loud", "floor")}
        e["dloud"] = d
        if old.get("hash") == m["hash"] and old.get("status") in ("ok-user", "redo", "ok-claude"):
            e.update({k: old[k] for k in ("status", "by", "date", "note") if k in old})
        else:
            e.update(status="check" if reasons else "ok-auto", by="measure", date=today)
        if reasons:
            e["reasons"] = reasons
            if e["status"] == "check":
                flagged.append((path, reasons, d))
        db["files"][path] = e
        counts[e["status"]] += 1
    # control sample per touched set: a fine file closest to the set's median loudness
    for g, v in touched:
        cands = [(abs(e["loud"] - med[(g, v)]), p) for p, e in db["files"].items()
                 if in_set(p, g, v) and "loud" in e and e.get("status") in ("ok-auto", "ok-claude", "ok-user")]
        if cands:
            db.setdefault("controls", {})[f"{g}|{v}"] = min(cands)[1]
    db["reasons"] = {k: {"nl": a, "en": b} for k, (a, b) in R.REASONS.items()}
    R.save(db)
    return dict(counts), flagged
