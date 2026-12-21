"""The run: validate → unpack to .tmp/opnames/ → noise profile → takes in parallel → move MP3s into public/audio.

`run(cfg, zip_path, emit, cancel)` is GUI-free. emit(kind, **data) receives:
    log(text, level)            level: info | warn | error
    progress(done, total, name)
    finished(summary)           summary: dict with processed, skipped, failed, renamed, ... and log path
"""
import datetime, json, os, re, shutil, time, traceback, wave
from concurrent.futures import ProcessPoolExecutor, as_completed
import multiprocessing as mp

from . import names, review_step, runtime, worker, zipcheck


def stage_root(repo):
    return os.path.join(repo, ".tmp", "opnames")


def clean_stage(repo):
    """Delete the staging folders (unpacked zips, encoded MP3s); keeps last-run.log."""
    root = stage_root(repo)
    n = 0
    if os.path.isdir(root):
        for e in os.listdir(root):
            p = os.path.join(root, e)
            if os.path.isdir(p):
                shutil.rmtree(p); n += 1
    return n


class RunLock:
    """Only one run per repo at a time (two windows would empty each other's staging folder).
    An OS file lock, so it is released by itself if the app crashes."""
    def __init__(self, root):
        os.makedirs(root, exist_ok=True)
        self.fh = open(os.path.join(root, "run.lock"), "a+")
        try:
            if os.name == "nt":
                import msvcrt
                self.fh.seek(0); msvcrt.locking(self.fh.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            self.fh.close()
            raise RuntimeError("another opnames-ingest run is busy with this repo")

    def release(self):
        try:
            if os.name == "nt":
                import msvcrt
                self.fh.seek(0); msvcrt.locking(self.fh.fileno(), msvcrt.LK_UNLCK, 1)
        except OSError:
            pass
        self.fh.close()


class Log:
    def __init__(self, path, emit):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.path, self.emit = path, emit
        self.fh = open(path, "w", encoding="utf-8")

    def __call__(self, text, level="info", ui=True):
        stamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.fh.write(f"{stamp} {level.upper():5} {text}\n"); self.fh.flush()
        if ui:
            self.emit("log", text=text, level=level)

    def close(self):
        self.fh.close()


def _redo_set(repo, cfg, plan, log):
    redo = set()
    if cfg["use_beoordeling"] and plan.beoordeling:
        txt = open(plan.beoordeling, encoding="utf-8").read()
        marks = re.findall(r"^(OK|OPNIEUW)\t(\S+\.mp3)", txt, re.M)
        redo |= {p for k, p in marks if k == "OPNIEUW"}
        log(f"beoordeling.txt: {sum(k == 'OK' for k, _ in marks)} × OK, {sum(k == 'OPNIEUW' for k, _ in marks)} × OPNIEUW")
    rev = os.path.join(repo, "public", "data", "audio-review.json")
    if cfg["respect_review_redo"] and os.path.exists(rev):
        with open(rev, encoding="utf-8") as fh:
            redo |= {p for p, e in json.load(fh).get("files", {}).items() if e.get("status") == "redo"}
    return redo


def _profiles(I, plan, cfg, log):
    """{session id or None: (wav bytes path)} → computed lazily per (source, sample rate)."""
    cache = {}

    def get(member_path, sr):
        key = (member_path, sr)
        if key not in cache:
            with open(member_path, "rb") as fh:
                x, nsr = I.read_wav(fh.read())
            if nsr != sr:
                log(f"silent take {os.path.basename(member_path)} is {nsr} Hz, take is {sr} Hz — silent take resampled", "warn")
                x = I.resample(x, nsr, sr)
            cache[key] = I.noise_profile(x, sr)
        return cache[key]
    return get


def run(cfg, zip_path, emit, cancel=None):
    repo = os.path.abspath(cfg["repo"])
    t0 = time.time()
    summary = dict(processed=0, skipped=0, failed=0, renamed=0, total=0, cancelled=False, error="",
                   repo=repo, log=os.path.join(stage_root(repo), "last-run.log"), written=[])
    problem = runtime.check_repo(repo)
    if problem:
        summary["error"] = problem
        emit("log", text=problem, level="error"); emit("finished", summary=summary); return summary
    try:
        lock = RunLock(stage_root(repo))
    except RuntimeError as e:
        summary["error"] = str(e)
        emit("log", text=str(e), level="error"); emit("finished", summary=summary); return summary
    log = Log(summary["log"], emit)
    try:
        _run(cfg, repo, zip_path, emit, cancel, log, summary)
    except zipcheck.ZipProblem as e:
        summary["error"] = str(e); log(f"Zip refused: {e}", "error")
    except Exception as e:                                  # anything unexpected: full trace in the log file
        summary["error"] = f"{type(e).__name__}: {e}"
        log(summary["error"], "error"); log(traceback.format_exc(), "error", ui=False)
    summary["seconds"] = round(time.time() - t0, 1)
    log(f"Done in {summary['seconds']} s — processed {summary['processed']}, skipped {summary['skipped']}, "
        f"failed {summary['failed']}, renamed {summary['renamed']}" + (" (stopped)" if summary["cancelled"] else ""))
    log.close()
    lock.release()
    emit("finished", summary=summary)
    return summary


def _run(cfg, repo, zip_path, emit, cancel, log, summary):
    log(f"Zip: {zip_path}")
    plan = zipcheck.inspect(zip_path, cfg)
    for w in plan.warnings:
        log(w, "warn")
    log(f"{len(plan.takes)} recording(s), {len(plan.silences)} silent take(s), {plan.ignored} other file(s) ignored")

    ff = runtime.find_ffmpeg(cfg.get("ffmpeg", ""))
    if not ff:
        raise RuntimeError("ffmpeg not found — put ffmpeg.exe next to opnames-ingest.exe or set \"ffmpeg\" in opnames.config.json")
    log(f"ffmpeg: {ff} ({runtime.use_ffmpeg(ff)})")
    spath, origin = runtime.studio_path(repo)
    I = runtime.load_studio(spath)
    log(f"Denoiser: {origin} import_studio.py (sha256 {runtime.sha(spath)})")

    zipcheck.unpack(plan, stage_root(repo))
    log(f"Unpacked to {plan.stage}")
    nr = dict(cfg["noise_reduction"])
    manifest = {}
    if cfg["use_manifest"]:
        manifest = json.load(open(plan.manifest, encoding="utf-8"))
        if manifest.get("format") != "leernl-opnames":
            raise zipcheck.ZipProblem("manifest.json is not an Opnamestudio manifest")
        mnr = manifest.get("settings", {}).get("noiseReduction", {})
        nr.update({k: float(mnr[m]) for k, m in (("reduction_db", "reductionDb"), ("sensitivity", "sensitivity"), ("smoothing_bands", "smoothingBands")) if m in mnr})
        log("Using manifest.json: every take gets its own session's silent take")
    else:
        log(f"Noise profile: {os.path.basename(plan.silences[-1][0])} (newest silent take)")
    log(f"Noise reduction {nr['reduction_db']:g} dB, sensitivity {nr['sensitivity']:g}, smoothing {int(nr['smoothing_bands'])} bands")

    silence_of = {m: p for m, p in plan.silences}
    session_file = {s["id"]: s["file"] for s in manifest.get("sessions", [])}
    take_session = {t["file"]: t["session"] for t in manifest.get("takes", [])}
    profile = _profiles(I, plan, cfg, log)
    R, rpath = None, os.path.join(repo, "tools", "audio", "review.py")
    if cfg.get("review_rate", True) or (cfg["use_beoordeling"] and plan.beoordeling):
        if os.path.isfile(rpath):
            R = runtime.load_review(rpath)
        else:
            log("tools/audio/review.py not found — no review list update", "warn")
    redo = _redo_set(repo, cfg, plan, log)
    if R is not None and cfg["use_beoordeling"] and plan.beoordeling:
        review_step.apply_marks(R, plan.beoordeling)          # marks are about the current files: before writing
        log("beoordeling.txt marks applied to public/data/audio-review.json")
    rate = R is not None and cfg.get("review_rate", True)
    rated = []
    audio = os.path.join(repo, "public", "audio")

    jobs, used = [], {}
    summary["total"] = len(plan.takes)
    for t in plan.takes:
        slug, warn = names.guard(t.slug, cfg["reserved_name_action"], cfg["reserved_renames"])
        if warn:
            log(f"{t.label}: {warn}", "warn")
        if slug is None:
            summary["skipped"] += 1; continue
        fname = slug + (".nl.mp3" if t.variant == "native" else ".mp3")
        key = f"{t.group}/{fname}"
        if key.lower() in used:
            log(f"{t.label}: would write {key}, which {used[key.lower()]} also writes — skipped", "warn")
            summary["skipped"] += 1; continue
        used[key.lower()] = t.label
        dest = os.path.join(audio, t.group, fname)
        if os.path.exists(dest) and not cfg["overwrite_existing"] and key not in redo:
            log(f"{key}: already on the site — skipped (turn on overwrite_existing to replace)")
            summary["skipped"] += 1; continue
        with wave.open(t.path) as w:
            sr = w.getframerate()
        if cfg["use_manifest"]:
            sess = take_session.get(t.member)
            src = silence_of.get(session_file.get(sess, ""))
            if not src:
                log(f"{t.label}: no silent take for its session in manifest.json — skipped", "warn")
                summary["failed"] += 1; continue
        else:
            src = plan.silences[-1][1]
        jobs.append(dict(take=t, key=key, line=dict(path=key, group=t.group, variant=t.variant, text=t.slug.replace("-", " ")), dest=dest, renamed=slug != t.slug, replace=key in redo and os.path.exists(dest),
                         job=dict(key=key, wav=t.path, profile=profile(src, sr), profile_sr=sr, nr=nr,
                                  target=float(cfg["target_loudness"][t.variant]), ceiling=float(cfg["limiter_ceiling_db"]),
                                  tmp=os.path.join(plan.stage, "_encoded", t.group, fname))))
    done = summary["skipped"] + summary["failed"]
    emit("progress", done=done, total=summary["total"], name="")
    if not jobs:
        log("Nothing to process.", "warn"); return

    n = int(cfg.get("workers") or 0) or max(1, (os.cpu_count() or 2) - 1)
    n = min(n, len(jobs))
    log(f"Processing {len(jobs)} take(s) with {n} worker(s)…")

    def finish(item, res=None, err=None):
        nonlocal done
        done += 1
        t = item["take"]
        if err is not None:
            summary["failed"] += 1
            log(f"{t.label}: FAILED — {err}", "error")
        else:
            os.makedirs(os.path.dirname(item["dest"]), exist_ok=True)
            os.replace(item["job"]["tmp"], item["dest"])          # whole file or nothing: no half-written MP3s
            summary["processed"] += 1
            summary["renamed"] += item["renamed"]
            summary["written"].append(item["key"])
            if res.get("rated"):
                rated.append((item["line"], res["rated"]))
            note = " (redo, replaced)" if item["replace"] else ""
            if res["limiter"] < -0.05: note += f" (limiter {res['limiter']:.1f} dB)"
            log(f"{item['key']:44} floor {res['floor_raw']:6.1f}→{res['floor']:6.1f}  loud {res['loud']:6.1f}  "
                f"hf8k {res['hf8k']:6.1f}  lead {res['lead']:.2f}  trail {res['trail']:.2f}{note}", ui=False)
            emit("log", text=f"{item['key']}  ·  {res['loud']:.1f} LUFS{note}", level="info")
        emit("progress", done=done, total=summary["total"], name=t.label)

    if n == 1:
        worker.init(spath, os.environ["PATH"], rpath if rate else "")
        for item in jobs:
            if cancel and cancel.is_set():
                summary["cancelled"] = True; break
            try:
                finish(item, worker.process(item["job"]))
            except Exception as e:
                finish(item, err=f"{type(e).__name__}: {e}")
    else:
        ctx = mp.get_context("spawn")
        with ProcessPoolExecutor(max_workers=n, mp_context=ctx, initializer=worker.init,
                                 initargs=(spath, os.environ["PATH"], rpath if rate else "")) as pool:
            futs = {pool.submit(worker.process, item["job"]): item for item in jobs}
            for f in as_completed(futs):
                item = futs[f]
                if cancel and cancel.is_set() and not summary["cancelled"]:
                    summary["cancelled"] = True
                    for g in futs:
                        g.cancel()
                    log("Stopping: takes already running finish, the rest is left out", "warn")
                if f.cancelled():
                    continue
                try:
                    finish(item, f.result())
                except Exception as e:
                    finish(item, err=f"{type(e).__name__}: {e}")
    if rate and rated:
        counts, flagged = review_step.update(R, rated)
        summary["review"] = counts
        summary["flagged"] = len(flagged)
        log(f"Review list: {len(rated)} file(s) rated — {counts.get('ok-auto', 0)} fine, {len(flagged)} to check on "
            "/debug › Controleren" + (f", {sum(v for k, v in counts.items() if k not in ('ok-auto', 'check'))} kept your earlier mark" if any(k not in ('ok-auto', 'check') for k in counts) else ""))
        for path, reasons, d in flagged:
            log(f"  check  {path}: {', '.join(R.REASONS[r][1] for r in reasons)} ({d:+.1f} dB vs set)", "warn")
    elif summary["processed"] and not rate:
        log("Review list not updated (review_rate is off) — run tools/audio/review.py rate later")
