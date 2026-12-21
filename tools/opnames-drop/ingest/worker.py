"""One take → one MP3, with the functions of tools/audio/import_studio.py in the same order as its main() loop:

    x, sr  = read_wav(take)
    before = stats(resample(x, sr, SR_OUT))
    y      = resample(reduce_noise(x, sr, profile, reduction, sensitivity, bands), sr, SR_OUT)
    y, lim = limit(y * 10 ** ((target − stats(y).loud) / 20))
    after  = stats(y);  write_mp3(y, …)

Nothing of the DSP is reimplemented here. Runs in worker processes (spawned), so everything it needs comes in as
arguments; the MP3 is written to the staging folder and moved into public/audio by the main process.
"""
import os, sys

_I = None


def init(studio_file, path_env):
    """Worker-process start: same PATH (ffmpeg) and the same import_studio.py as the main process."""
    global _I
    os.environ["PATH"] = path_env
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if here not in sys.path:
        sys.path.insert(0, here)
    from ingest import runtime
    runtime.hide_consoles()
    _I = runtime.load_studio(studio_file)


def process(job):
    I = _I
    nr = job["nr"]
    with open(job["wav"], "rb") as fh:
        x, sr = I.read_wav(fh.read())
    if sr != job["profile_sr"]:
        raise ValueError(f"sample rate {sr} differs from its noise profile ({job['profile_sr']})")
    before = I.stats(I.resample(x, sr, I.SR_OUT))
    y = I.resample(I.reduce_noise(x, sr, job["profile"], nr["reduction_db"], nr["sensitivity"], int(nr["smoothing_bands"]),
                                  attack=nr["attack"], release=nr["release"]), sr, I.SR_OUT)
    s = I.stats(y)
    if not s:
        raise ValueError("take too short to measure")
    g = 10 ** ((job["target"] - s["loud"]) / 20)
    y, lim = I.limit(y * g, ceiling_db=job["ceiling"])
    after = I.stats(y)
    os.makedirs(os.path.dirname(job["tmp"]), exist_ok=True)
    I.write_mp3(y, job["tmp"])
    return {"floor_raw": before["floor"] if before else None, "floor": after["floor"], "loud": after["loud"],
            "hf8k": after["hf8k"], "lead": after["lead"], "trail": after["trail"], "limiter": lim}
