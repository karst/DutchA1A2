"""Checks for opnames-ingest (no window needed):

    python tools/opnames-drop/tests/test_pipeline.py

1. With use_manifest on, the MP3s are byte-identical to `tools/audio/import_studio.py --out` on the same zip
   (same denoiser, same order of steps) — serial and with 2 worker processes.
2. Default mode: the newest stilte/*.wav is the noise profile; existing files are skipped; nul → 0; staging + log.
3. Zips with unsafe paths or without silent takes are refused. Reserved-name guard.
Builds its own test zip from two site recordings with added room noise; writes only to a temp folder.
"""
import io, json, os, shutil, subprocess, sys, tempfile, wave, zipfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(APP, "..", ".."))
sys.path.insert(0, APP)
sys.path.insert(0, os.path.join(REPO, "tools", "audio"))
import import_studio as I                                         # noqa: E402
from ingest import config, names, pipeline, runtime, zipcheck      # noqa: E402

SR = 48000
rng = np.random.default_rng(7)


def wav_bytes(x):
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    return b.getvalue()


def noisy(path, level):
    x = I.load_any(os.path.join(REPO, "public", "audio", path), SR)
    return x + rng.normal(0, level, len(x))


def make_zip(path, extra=None, silences=True):
    sessions = [("2026-12-20T10-00-00-000Z", 0.004), ("2026-12-21T09-30-00-000Z", 0.0015)]   # newest = quieter room
    takes = [("station", "spoor", "native", "station/acht.nl.mp3"),
             ("t1-01", "hallo", "accent", "t1-01/hallo.mp3"),
             ("station", "nul", "native", "station/vier.nl.mp3"),
             ("station", "bestaat-al", "native", "station/een.nl.mp3")]
    m = {"format": "leernl-opnames", "version": 1, "settings": {"noiseReduction": {"reductionDb": 12, "sensitivity": 6, "smoothingBands": 0}},
         "sessions": [{"id": s, "file": f"stilte/{s}.wav", "sampleRate": SR} for s, _ in sessions], "takes": []}
    with zipfile.ZipFile(path, "w") as z:
        for i, (g, slug, v, src) in enumerate(takes):
            sess, lvl = sessions[i % 2]
            f = f"audio/{g}/{slug}{'.nl' if v == 'native' else ''}.wav"
            z.writestr(f, wav_bytes(noisy(src, lvl)))
            m["takes"].append({"group": g, "variant": v, "slug": slug, "file": f, "session": sess, "warnings": []})
        if silences:
            for s, lvl in sessions:
                z.writestr(f"stilte/{s}.wav", wav_bytes(rng.normal(0, lvl, SR * 5)))
        z.writestr("manifest.json", json.dumps(m))
        z.writestr("beoordeling.txt", "OPNIEUW\tstation/bestaat-al.nl.mp3\tx\n")
        for k, v in (extra or {}).items():
            z.writestr(k, v)


def fake_repo(root):
    os.makedirs(os.path.join(root, "tools", "audio"))
    for f in ("import_studio.py", "review.py"):
        shutil.copy(os.path.join(REPO, "tools", "audio", f), os.path.join(root, "tools", "audio"))
    os.makedirs(os.path.join(root, "public", "audio", "station"))
    os.makedirs(os.path.join(root, "public", "data"))
    with open(os.path.join(root, "public", "data", "audio-review.json"), "w", encoding="utf-8") as fh:
        json.dump({"version": 1, "controls": {}, "files": {
            "station/bestaat-al.nl.mp3": {"hash": "aaaaaaaaaaaa", "dur": 1.0, "loud": -20.5, "floor": -60, "dloud": 0, "status": "ok-user", "by": "user", "date": "2026-12-20"},
            "station/ouder.nl.mp3": {"hash": "bbbbbbbbbbbb", "dur": 1.0, "loud": -20.0, "floor": -60, "dloud": 0, "status": "ok-auto", "by": "measure", "date": "2026-12-20"}}}, fh)
    open(os.path.join(root, "public", "audio", "station", "bestaat-al.nl.mp3"), "wb").write(b"old")
    return root


def cfg_for(repo, **kw):
    c = config._merge(config.DEFAULTS, {})
    c.update(repo=repo, workers=1); c.update(kw)
    return c


def run(c, z):
    logs = []
    s = pipeline.run(c, z, lambda k, **d: logs.append(d.get("text", "")) if k == "log" else None)
    return s, logs


def main():
    for stream in (sys.stdout, sys.stderr):    # Windows console may be cp1252: print "→" without crashing
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    ff = runtime.find_ffmpeg(config.load().get("ffmpeg", "") if os.path.exists(config.config_path()) else "") \
        or runtime.find_ffmpeg(os.path.join(APP, "vendor", "ffmpeg.exe"))
    if not ff:
        sys.exit("ffmpeg not found (PATH, vendor\\ffmpeg.exe or \"ffmpeg\" in opnames.config.json)")
    runtime.use_ffmpeg(ff)
    tmp = tempfile.mkdtemp(prefix="opnames-test-")
    try:
        z = os.path.join(tmp, "leernl-opnames-2026-12-21-1200.zip")
        make_zip(z)

        # 1 — identical to import_studio.py (it measures the site median; give the app exactly those numbers)
        ref_out = os.path.join(tmp, "ref")
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")    # Windows pipes default to cp1252 (no "→")
        r = subprocess.run([sys.executable, os.path.join(REPO, "tools", "audio", "import_studio.py"), z, "--out", ref_out],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
        assert r.returncode == 0, r.stderr
        targets = {v: I.site_reference(v)["loud"] for v in ("native", "accent")}
        for workers in (1, 2):
            repo = fake_repo(os.path.join(tmp, f"repo{workers}"))
            s, logs = run(cfg_for(repo, use_manifest=True, target_loudness=targets, workers=workers,
                                  reserved_name_action="skip", overwrite_existing=True), z)
            assert not s["error"] and s["failed"] == 0, (s, logs)
            for key in ("station/spoor.nl.mp3", "t1-01/hallo.mp3", "station/bestaat-al.nl.mp3"):
                a = open(os.path.join(ref_out, key), "rb").read()
                b = open(os.path.join(repo, "public", "audio", key), "rb").read()
                assert a == b, f"{key} differs from import_studio.py (workers={workers})"
            assert s["skipped"] == 1 and not os.path.exists(os.path.join(repo, "public", "audio", "station", "nul.nl.mp3"))
            print(f"ok  identical to import_studio.py, workers={workers}: {s['processed']} files, {s['skipped']} skipped (nul)")

        # 2 — default mode
        repo = fake_repo(os.path.join(tmp, "repo-default"))
        s, logs = run(cfg_for(repo), z)
        assert not s["error"], logs
        assert any("2026-12-21T09-30-00-000Z.wav (newest silent take)" in l for l in logs), logs
        audio = os.path.join(repo, "public", "audio")
        assert open(os.path.join(audio, "station", "bestaat-al.nl.mp3"), "rb").read() == b"old"     # not overwritten
        assert os.path.exists(os.path.join(audio, "station", "0.nl.mp3")) and not os.path.exists(os.path.join(audio, "station", "nul.nl.mp3"))
        assert (s["processed"], s["skipped"], s["failed"], s["renamed"]) == (3, 1, 0, 1), s
        assert os.path.exists(os.path.join(repo, ".tmp", "opnames", "last-run.log"))
        stage = os.path.join(repo, ".tmp", "opnames", "leernl-opnames-2026-12-21-1200")
        assert os.path.isdir(os.path.join(stage, "audio")) and not os.path.exists(os.path.join(stage, "manifest.json"))
        assert not os.path.exists(os.path.join(stage, "beoordeling.txt"))
        print("ok  default mode: newest silent take, existing kept, nul → 0, manifest/beoordeling not unpacked, log written")
        # review list: same measurements and flags as review.py, marks on unchanged files kept, old entries kept
        import hashlib
        sys.path.insert(0, os.path.join(repo, "tools", "audio"))
        from ingest import runtime as RT
        R = RT.load_review(os.path.join(repo, "tools", "audio", "review.py"))
        db = json.load(open(os.path.join(repo, "public", "data", "audio-review.json"), encoding="utf-8"))
        for key, text in (("station/spoor.nl.mp3", "spoor"), ("t1-01/hallo.mp3", "hallo"), ("station/0.nl.mp3", "nul")):
            e = db["files"][key]
            p = os.path.join(audio, key)
            assert e["hash"] == hashlib.md5(open(p, "rb").read()).hexdigest()[:12], key
            m = R.measure({"path": p})
            assert (e["dur"], e["loud"], e["floor"]) == (m["dur"], m["loud"], m["floor"]), key
            assert e["status"] in ("ok-auto", "check") and e["by"] == "measure"
        assert db["files"]["station/bestaat-al.nl.mp3"]["status"] == "ok-user"      # not rewritten: untouched
        assert "station/ouder.nl.mp3" in db["files"] and db["controls"].get("station|native")
        assert s["review"] and "flagged" in s
        print(f"ok  review list: 3 files rated like review.py ({s['review']}), earlier marks and entries kept")
        s2, _ = run(cfg_for(repo, use_beoordeling=True), z)                   # OPNIEUW line may be replaced
        assert open(os.path.join(audio, "station", "bestaat-al.nl.mp3"), "rb").read() != b"old"
        e = json.load(open(os.path.join(repo, "public", "data", "audio-review.json"), encoding="utf-8"))["files"]["station/bestaat-al.nl.mp3"]
        assert e["by"] == "measure" and e["hash"] != "aaaaaaaaaaaa", e      # marked OPNIEUW → replaced → rated again
        assert pipeline.clean_stage(repo) == 1 and os.path.exists(os.path.join(repo, ".tmp", "opnames", "last-run.log"))
        print("ok  beoordeling.txt OPNIEUW replaces when enabled; clean_stage keeps the log")

        # 3 — refusals and guards
        bad = os.path.join(tmp, "leernl-opnames-bad.zip")
        make_zip(bad, extra={"../../evil.wav": b"x"})
        try:
            zipcheck.inspect(bad, cfg_for(repo)); raise AssertionError("zip-slip not refused")
        except zipcheck.ZipProblem as e:
            print("ok  refused:", e)
        nos = os.path.join(tmp, "leernl-opnames-nosilence.zip")
        make_zip(nos, silences=False)
        s, logs = run(cfg_for(repo), nos)
        assert "silent take" in s["error"], s
        print("ok  refused:", s["error"])
        assert names.guard("nul", "rename", {"nul": "0"}) [0] == "0"
        assert names.guard("com1", "rename", {})[0] == "com1_" and names.guard("prn", "rename", {"prn": "aux"})[0] is None
        assert names.guard("aux", "skip", {})[0] is None and names.guard("auxje", "skip", {})[0] == "auxje"
        assert names.is_reserved("LPT9.nl.mp3") and names.is_reserved("con.mp3") and not names.is_reserved("console.mp3")
        print("ok  reserved-name guard")
        print("\nall checks passed")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
