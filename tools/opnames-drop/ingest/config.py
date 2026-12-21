"""opnames.config.json — lives next to the .exe (or next to opnames_ingest.py when run from source).

Created with the defaults below on first start. Unknown keys are kept, missing keys get their default, so an older
config keeps working after an update. Edit it with any text editor; the app reads it again before every run.
"""
import copy, json, os, sys

DEFAULTS = {
    "repo": "G:\\GitHub\\DutchA1A2",

    # Noise reduction: the arguments passed to tools/audio/import_studio.py reduce_noise() — the same values the
    # Opnamestudio puts in its manifest (Audacity Noise Reduction: 12 dB, sensitivity 6, smoothing 0, attack/release).
    "noise_reduction": {"reduction_db": 12.0, "sensitivity": 6.0, "smoothing_bands": 0, "attack": 0.02, "release": 0.10},

    # Loudness target per voice (K-weighted level of the voiced part, as import_studio.py measures it).
    # import_studio.py measures the median of public/audio/t1-*/ on every run; this app may not read public/audio,
    # so it uses these stored values: that median as measured on 21 Dec 2026 (Dutch −20.93, accent −20.42).
    "target_loudness": {"native": -20.93, "accent": -20.42},
    "limiter_ceiling_db": -1.0,

    # Input
    "include_accent": True,          # also process audio/<group>/<slug>.wav (ACCENT voice), not only *.nl.wav
    "use_manifest": False,           # True: read manifest.json and give every take its own session's silent take
                                     #       and noise settings (exactly like import_studio.py). False: newest stilte/*.wav
    "use_beoordeling": False,        # True: apply the zip's beoordeling.txt marks to audio-review.json first (like
                                     #       import_studio.py) and let lines marked OPNIEUW be overwritten
    "respect_review_redo": True,
    "review_rate": True,             # rate the new files for /debug › Controleren (public/data/audio-review.json),
                                     # with tools/audio/review.py's measurements — like `review.py rate` after a batch     # lines with status "redo" in public/data/audio-review.json may be overwritten

    # Output
    "overwrite_existing": False,     # False = an existing public/audio file is left alone (like import_studio.py without --force)
    "reserved_name_action": "rename",               # "rename" or "skip" for CON, PRN, AUX, NUL, COM1–9, LPT1–9
    "reserved_renames": {"nul": "0"},                # rename map; a reserved stem not listed here gets a "_" suffix

    # Running
    "workers": 0,                    # parallel processes; 0 = number of CPU cores − 1
    "ffmpeg": "",                    # path to ffmpeg(.exe); empty = bundled copy, next to the .exe, or on PATH
    "max_zip_mb": 4096,              # refuse zips that unpack to more than this
    "window": {"geometry": ""},
}


def app_dir():
    """Folder of the .exe when frozen by PyInstaller, else the folder of opnames_ingest.py. Never the cwd."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def config_path():
    return os.path.join(app_dir(), "opnames.config.json")


def _merge(defaults, have):
    out = copy.deepcopy(have) if isinstance(have, dict) else {}
    for k, v in defaults.items():
        if k not in out:
            out[k] = copy.deepcopy(v)
        elif isinstance(v, dict) and isinstance(out[k], dict):
            out[k] = _merge(v, out[k])
    return out


def load(path=None):
    path = path or config_path()
    have = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            have = json.load(fh)              # a broken file raises: better than silently resetting it
    cfg = _merge(DEFAULTS, have)
    if cfg != have:
        save(cfg, path)
    return cfg


def save(cfg, path=None):
    path = path or config_path()
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(cfg, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)
