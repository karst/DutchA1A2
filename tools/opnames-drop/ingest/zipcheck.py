"""Validate a leernl-opnames-*.zip and unpack the parts we use into the staging folder.

Layout written by the Opnamestudio (public/assets/js/studio.js):
    manifest.json · beoordeling.txt (optional) · stilte/<session>.wav · audio/<group>/<slug>.nl.wav | <slug>.wav
manifest.json and beoordeling.txt are only unpacked when the config enables them.
"""
import fnmatch, os, posixpath, re, shutil, zipfile
from dataclasses import dataclass, field

from . import names

NAME_PATTERN = "leernl-opnames-*.zip"


class ZipProblem(Exception):
    pass


@dataclass
class Take:
    member: str          # path inside the zip
    group: str           # public/audio/<group>/
    slug: str
    variant: str         # "native" (Dutch voice, .nl.mp3) or "accent" (.mp3)
    path: str = ""       # unpacked file in the staging folder

    @property
    def label(self):
        return f"{self.group}/{self.slug}{'.nl' if self.variant == 'native' else ''}"


@dataclass
class Plan:
    zip_path: str
    stage: str
    silences: list = field(default_factory=list)     # [(member, unpacked path)], oldest → newest
    takes: list = field(default_factory=list)
    manifest: str = ""                               # unpacked path, only when enabled
    beoordeling: str = ""
    warnings: list = field(default_factory=list)
    ignored: int = 0


def _clean(member):
    m = member.replace("\\", "/")
    if m.startswith("/") or re.match(r"^[A-Za-z]:", m):
        raise ZipProblem(f"absolute path in zip: {member!r}")
    parts = [p for p in m.split("/") if p not in ("", ".")]
    if any(p == ".." for p in parts):
        raise ZipProblem(f"path leaves the zip folder: {member!r}")
    return "/".join(parts)


def inspect(zip_path, cfg):
    """Read the zip's table of contents (nothing unpacked yet) and decide what to process."""
    if not os.path.isfile(zip_path):
        raise ZipProblem(f"file not found: {zip_path}")
    if not zipfile.is_zipfile(zip_path):
        raise ZipProblem("not a zip file")
    plan = Plan(zip_path=os.path.abspath(zip_path), stage="")
    if not fnmatch.fnmatch(os.path.basename(zip_path).lower(), NAME_PATTERN):
        plan.warnings.append(f"file name doesn't look like {NAME_PATTERN} — checking its contents anyway")
    with zipfile.ZipFile(zip_path) as z:
        infos = [i for i in z.infolist() if not i.is_dir()]
        total = sum(i.file_size for i in infos)
        if total > cfg["max_zip_mb"] * 1024 * 1024:
            raise ZipProblem(f"zip unpacks to {total / 1e6:.0f} MB (limit {cfg['max_zip_mb']} MB in opnames.config.json)")
        bad = z.testzip()
        if bad:
            raise ZipProblem(f"zip is damaged (first bad file: {bad})")
        seen = {}
        for i in infos:
            m = _clean(i.filename)
            low = m.lower()
            parts = m.split("/")
            if low == "manifest.json":
                if cfg["use_manifest"]: plan.manifest = m
            elif low == "beoordeling.txt":
                if cfg["use_beoordeling"]: plan.beoordeling = m
            elif len(parts) == 2 and parts[0] == "stilte" and low.endswith(".wav"):
                plan.silences.append(m)
            elif len(parts) == 3 and parts[0] == "audio" and low.endswith(".wav"):
                group, fname = parts[1], parts[2]
                native = low.endswith(".nl.wav")
                slug = fname[: -len(".nl.wav")] if native else fname[: -len(".wav")]
                if not native and not cfg["include_accent"]:
                    plan.ignored += 1; continue
                if not names.SAFE.match(group) or names.is_reserved(group):
                    plan.warnings.append(f"{m}: folder name '{group}' isn't a safe site folder name — skipped"); continue
                if not names.SAFE.match(slug):
                    plan.warnings.append(f"{m}: '{slug}' isn't a site slug (a–z, 0–9, -) — skipped"); continue
                t = Take(member=m, group=group, slug=slug, variant="native" if native else "accent")
                key = t.label.lower()
                if key in seen:
                    plan.warnings.append(f"{m}: same line as {seen[key]} — skipped"); continue
                seen[key] = m
                plan.takes.append(t)
            else:
                plan.ignored += 1
    if cfg["use_manifest"] and not plan.manifest:
        raise ZipProblem("use_manifest is on, but the zip has no manifest.json")
    if not plan.silences:
        raise ZipProblem("no silent take (stilte/*.wav) in the zip — the noise profile comes from it")
    if not plan.takes:
        raise ZipProblem("no recordings (audio/<group>/*.wav) in the zip")
    # session ids are ISO times (2026-12-20T13-05-22-123Z), so name order = time order; zip date as tie-break
    with zipfile.ZipFile(zip_path) as z:
        plan.silences.sort(key=lambda m: (posixpath.basename(m), z.getinfo(_orig(z, m)).date_time))
    return plan


def _orig(z, clean):
    for i in z.infolist():
        if _clean(i.filename) == clean:
            return i.filename
    raise KeyError(clean)


def unpack(plan, stage_root):
    """Unpack the members we use into <stage_root>/<zip name>/ (emptied first: a re-run starts clean)."""
    stem = os.path.splitext(os.path.basename(plan.zip_path))[0]
    stage = os.path.join(stage_root, re.sub(r"[^A-Za-z0-9._-]+", "_", stem))
    real_root = os.path.realpath(stage_root)
    if os.path.realpath(stage) == real_root or not os.path.realpath(stage).startswith(real_root + os.sep):
        raise ZipProblem("staging folder name is unsafe")
    if os.path.isdir(stage):
        shutil.rmtree(stage)
    os.makedirs(stage)
    plan.stage = stage
    wanted = list(plan.silences) + [t.member for t in plan.takes] + [m for m in (plan.manifest, plan.beoordeling) if m]
    with zipfile.ZipFile(plan.zip_path) as z:
        by_clean = {_clean(i.filename): i for i in z.infolist() if not i.is_dir()}
        out = {}
        for m in wanted:
            dest = os.path.join(stage, *m.split("/"))
            if not os.path.realpath(dest).startswith(os.path.realpath(stage) + os.sep):
                raise ZipProblem(f"unsafe path: {m}")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with z.open(by_clean[m]) as src, open(dest, "wb") as dst:
                shutil.copyfileobj(src, dst)
            out[m] = dest
    plan.silences = [(m, out[m]) for m in plan.silences]
    for t in plan.takes:
        t.path = out[t.member]
    plan.manifest = out.get(plan.manifest, "")
    plan.beoordeling = out.get(plan.beoordeling, "")
    return plan
