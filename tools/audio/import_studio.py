#!/usr/bin/env python3
"""Turn an Opnamestudio zip (/debug#studio) into the site's audio files.

    python3 tools/audio/import_studio.py leernl-opnames-….zip            # writes public/audio/<group>/<slug>[.nl].mp3
    python3 tools/audio/import_studio.py zip --out /tmp/check --force    # elsewhere / overwrite existing files
    python3 tools/audio/import_studio.py zip --dry-run                   # only the report

Per take:
 1. Noise reduction like Audacity's Noise Reduction effect, with the session's silent take as noise profile and the
    author's settings: reduction 12 dB, sensitivity 6.00, frequency smoothing 0 bands, "Reduce".
    (Same method as Audacity: 2048-sample Hann windows, 4 steps per window, per-frequency mean noise power from the
    profile; a frequency is "noise" when the second-greatest power in ~0.05 s around it stays below
    mean × 10^(sensitivity/10); noise is turned down by the reduction amount, with Audacity's attack 0.02 s / release 0.10 s.)
 2. Loudness: the voiced part's K-weighted level (ITU-R BS.1770, the "LUFS" weighting — how loud it sounds, not just
    how much energy it has) matched to the median of the files already on the site (same voice). Every take gets the
    same target, so pieces that are played one after another (station announcements) sound equally loud. Peaks above
    −1 dBFS are caught by a short limiter instead of turning the whole take down (that left loud takes too quiet).
 3. 44.1 kHz mono MP3 at 112 kbps — the format of the existing files.
Then every file is measured (noise floor, speech level, high frequencies, silence before/after) next to the existing set.
Needs: numpy, ffmpeg.
"""
import argparse, io, json, os, re, subprocess, sys, wave, zipfile, glob
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
AUDIO = os.path.join(ROOT, "public", "audio")
SR_OUT = 44100

# Windows can't check out a file named nul.nl.mp3 (CON, PRN, AUX, NUL, COM1–9, LPT1–9 before the first dot), so such
# slugs get another file name. Keep in sync with audio_name() in public/includes/layout.php.
AUDIO_RESERVED = {"nul": "0"}
def audio_name(slug):
    return (AUDIO_RESERVED.get(slug) or slug + "_") if re.fullmatch(r"con|prn|aux|nul|com[1-9]|lpt[1-9]", slug) else slug

# ---------------------------------------------------------------- io
def read_wav(data: bytes):
    w = wave.open(io.BytesIO(data))
    n, ch, sw, sr = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
    x = np.frombuffer(w.readframes(n), dtype={1: np.int8, 2: np.int16, 4: np.int32}[sw]).astype(np.float64)
    x /= float(2 ** (8 * sw - 1))
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    return x, sr

def load_any(path, sr=SR_OUT):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)

def resample(x, sr_in, sr_out):
    if sr_in == sr_out: return x
    p = subprocess.run(["ffmpeg", "-v", "quiet", "-f", "f64le", "-ar", str(sr_in), "-ac", "1", "-i", "-", "-af", "aresample=resampler=soxr",
                        "-ar", str(sr_out), "-f", "f64le", "-"], input=x.astype(np.float64).tobytes(), capture_output=True)
    return np.frombuffer(p.stdout, dtype=np.float64)

def write_mp3(x, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-f", "f32le", "-ar", str(SR_OUT), "-ac", "1", "-i", "-",
                    "-codec:a", "libmp3lame", "-b:a", "112k", "-ar", str(SR_OUT), "-ac", "1", path],
                   input=x.astype(np.float32).tobytes(), check=True)

# ---------------------------------------------------------------- Audacity-style noise reduction
WIN, STEPS = 2048, 4
HOP = WIN // STEPS

def _frames(x):
    pad = np.concatenate([np.zeros(WIN), x, np.zeros(WIN)])
    n = 1 + (len(pad) - WIN) // HOP
    idx = np.arange(WIN)[None, :] + HOP * np.arange(n)[:, None]
    return pad[idx], len(pad)

def noise_profile(noise, sr):
    f, _ = _frames(noise)
    f = f[STEPS:-STEPS] if len(f) > 2 * STEPS + 2 else f          # skip the zero padding at the ends
    spec = np.fft.rfft(f * np.hanning(WIN), axis=1)
    return (np.abs(spec) ** 2).mean(0)                             # mean power per frequency bin

def reduce_noise(x, sr, profile, reduction_db=12.0, sensitivity=6.0, smoothing_bands=0, attack=0.02, release=0.10):
    win = np.hanning(WIN)
    f, padlen = _frames(x)
    spec = np.fft.rfft(f * win, axis=1)
    power = np.abs(spec) ** 2
    thresh = profile * 10 ** (sensitivity / 10.0)
    # "second greatest" of the windows within ±0.025 s (Audacity: minimum signal time 0.05 s)
    k = max(3, int(round(0.05 * sr / HOP)) | 1)
    half = k // 2
    padp = np.pad(power, ((half, half), (0, 0)), mode="edge")
    stack = np.stack([padp[i:i + len(power)] for i in range(k)], axis=0)
    second = np.sort(stack, axis=0)[-2]
    floor = 10 ** (-reduction_db / 20.0)
    gain = np.where(second > thresh, 1.0, floor)
    # attack (before a sound) and release (after it), as in Audacity: gains rise/fall at most this fast per step
    a_step = floor ** (1.0 / max(1.0, attack * sr / HOP))
    r_step = floor ** (1.0 / max(1.0, release * sr / HOP))
    for i in range(len(gain) - 2, -1, -1):  gain[i] = np.maximum(gain[i], gain[i + 1] * a_step)
    for i in range(1, len(gain)):           gain[i] = np.maximum(gain[i], gain[i - 1] * r_step)
    if smoothing_bands > 0:                 # (author uses 0; kept for completeness) geometric mean over ±bands
        lg = np.log(gain); kern = np.ones(2 * smoothing_bands + 1) / (2 * smoothing_bands + 1)
        gain = np.exp(np.apply_along_axis(lambda r: np.convolve(r, kern, mode="same"), 1, lg))
    out_f = np.fft.irfft(spec * gain, n=WIN, axis=1) * win
    y = np.zeros(padlen); norm = np.zeros(padlen)
    for i in range(len(out_f)):
        y[i * HOP:i * HOP + WIN] += out_f[i]; norm[i * HOP:i * HOP + WIN] += win ** 2
    y = y / np.maximum(norm, 1e-8)
    return y[WIN:WIN + len(x)]

# ---------------------------------------------------------------- measuring
def k_weight(x, sr=SR_OUT):
    """ITU-R BS.1770 K-weighting: high shelf (+4 dB above ~1.5 kHz, the head) and high-pass (~38 Hz)."""
    from scipy.signal import lfilter
    def shelf(G=3.99984385397, Q=0.7071752369554193, fc=1681.9744509555319):
        A = 10 ** (G / 40); w0 = 2 * np.pi * fc / sr; al = np.sin(w0) / (2 * Q); c = np.cos(w0)
        b = [A * ((A + 1) + (A - 1) * c + 2 * np.sqrt(A) * al), -2 * A * ((A - 1) + (A + 1) * c), A * ((A + 1) + (A - 1) * c - 2 * np.sqrt(A) * al)]
        a = [(A + 1) - (A - 1) * c + 2 * np.sqrt(A) * al, 2 * ((A - 1) - (A + 1) * c), (A + 1) - (A - 1) * c - 2 * np.sqrt(A) * al]
        return np.array(b) / a[0], np.array(a) / a[0]
    def highpass(Q=0.5003270373253953, fc=38.13547087613982):
        w0 = 2 * np.pi * fc / sr; al = np.sin(w0) / (2 * Q); c = np.cos(w0)
        b = [(1 + c) / 2, -(1 + c), (1 + c) / 2]; a = [1 + al, -2 * c, 1 - al]
        return np.array(b) / a[0], np.array(a) / a[0]
    for b, a in (shelf(), highpass()): x = lfilter(b, a, x)
    return x

def limit(x, sr=SR_OUT, ceiling_db=-1.0, attack=0.003, release=0.08):
    """Gain only comes down around peaks above the ceiling (look-ahead = attack), then recovers."""
    thr = 10 ** (ceiling_db / 20); env = np.abs(x)
    if env.max() <= thr: return x, 0.0
    need = np.minimum(1.0, thr / np.maximum(env, 1e-9))
    la = max(1, int(attack * sr))
    g = np.minimum.reduce([np.roll(need, -k) for k in range(la)])          # look ahead: start before the peak
    rel = np.exp(-1 / (release * sr)); out = g.copy()
    for i in range(1, len(out)): out[i] = min(g[i], out[i - 1] + (1 - out[i - 1]) * (1 - rel))
    return x * out, 20 * np.log10(out.min())

def stats(x, sr=SR_OUT):
    fr = int(sr * 0.02); n = len(x) // fr
    if n < 5: return None
    f = x[:n * fr].reshape(n, fr); rms = np.sqrt((f ** 2).mean(1)); rdb = 20 * np.log10(np.maximum(rms, 1e-9))
    floor, top = np.percentile(rdb, 10), np.percentile(rdb, 95)
    speech = rdb > top - 20
    sp = 20 * np.log10(max(np.sqrt((f[speech] ** 2).mean()), 1e-9))
    kf = k_weight(x, sr)[:n * fr].reshape(n, fr)
    loud = -0.691 + 10 * np.log10(max((kf[speech] ** 2).mean(), 1e-12))     # K-weighted level of the voiced frames
    act = np.where(rdb > floor + 10)[0]
    seg = f[speech].ravel(); spec = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; fq = np.fft.rfftfreq(len(seg), 1 / sr)
    return dict(speech=sp, loud=loud, floor=floor, peak=20 * np.log10(max(np.abs(x).max(), 1e-9)),
                hf8k=10 * np.log10(spec[fq > 8000].sum() / spec.sum() + 1e-12),
                lead=act[0] * 0.02 if len(act) else 0, trail=(n - 1 - act[-1]) * 0.02 if len(act) else 0, dur=len(x) / sr)

def site_reference(variant):
    pat = "*.nl.mp3" if variant == "native" else "*.mp3"
    files = [p for p in sorted(glob.glob(os.path.join(AUDIO, "t1-*", pat))) if variant == "native" or not p.endswith(".nl.mp3")]
    files = files[::max(1, len(files) // 60)]
    rows = [s for s in (stats(load_any(p)) for p in files) if s]
    if not rows: return None
    return {k: float(np.median([r[k] for r in rows])) for k in rows[0]}

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("zip"); ap.add_argument("--out", default=AUDIO, help="audio folder (default: public/audio)")
    ap.add_argument("--force", action="store_true", help="overwrite files that already exist")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    z = zipfile.ZipFile(a.zip)
    m = json.loads(z.read("manifest.json"))
    if m.get("format") != "leernl-opnames": sys.exit("not an Opnamestudio zip")
    nr = m.get("settings", {}).get("noiseReduction", {})
    red, sens, bands = float(nr.get("reductionDb", 12)), float(nr.get("sensitivity", 6)), int(nr.get("smoothingBands", 0))
    profiles = {}
    for s in m["sessions"]:
        x, sr = read_wav(z.read(s["file"])); profiles[s["id"]] = (noise_profile(x, sr), sr)
    # Marks from /debug › Controleren travel in the same zip (beoordeling.txt). They're applied to the review list
    # BEFORE the new audio is written (they're about the files on the site now); lines marked OPNIEUW — in this zip or
    # earlier (status "redo") — may be overwritten by their new take without --force.
    review_txt = z.read("beoordeling.txt").decode("utf-8") if "beoordeling.txt" in z.namelist() else ""
    marks = re.findall(r"^(OK|OPNIEUW)\t(\S+\.mp3)", review_txt, re.M)
    redo = {p for k, p in marks if k == "OPNIEUW"}
    rev_json = os.path.join(ROOT, "public", "data", "audio-review.json")
    if os.path.exists(rev_json):
        redo |= {p for p, e in json.load(open(rev_json)).get("files", {}).items() if e.get("status") == "redo"}
    live = os.path.abspath(a.out) == os.path.abspath(AUDIO) and not a.dry_run
    if marks:
        print(f"beoordeling.txt: {sum(k == 'OK' for k, _ in marks)} × OK, {sum(k == 'OPNIEUW' for k, _ in marks)} × OPNIEUW" + ("" if live else " (not applied: dry run / --out)"))
        if live:
            import review, tempfile
            with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as fh: fh.write(review_txt)
            review.cmd_apply(fh.name); os.unlink(fh.name)
    refs = {}
    print(f"{len(m['takes'])} takes, {len(m['sessions'])} session(s) · noise reduction {red:g} dB, sensitivity {sens:g}, smoothing {bands} bands\n")
    print(f"{'file':52} {'floor raw→nr':>13} {'LUFS*':>7} {'hf8k':>6} {'lead':>5} {'trail':>5}  note")
    written = skipped = 0
    for t in m["takes"]:
        x, sr = read_wav(z.read(t["file"]))
        prof, psr = profiles[t["session"]]
        if psr != sr: sys.exit(f"{t['file']}: sample rate differs from its silent take")
        before = stats(resample(x, sr, SR_OUT))
        y = resample(reduce_noise(x, sr, prof, red, sens, bands), sr, SR_OUT)
        ref = refs.get(t["variant"]) or refs.setdefault(t["variant"], site_reference(t["variant"]) or {"speech": -19.6})
        s = stats(y); g = 10 ** ((ref["loud"] - s["loud"]) / 20)
        y, lim = limit(y * g)                                                    # never above −1 dBFS
        after = stats(y)
        dest = os.path.join(a.out, t["group"], audio_name(t["slug"]) + (".nl.mp3" if t["variant"] == "native" else ".mp3"))
        note = "; ".join(t.get("warnings") or []) + (f" (limiter {lim:.1f} dB)" if lim < -0.05 else "")
        key = f"{t['group']}/{os.path.basename(dest)}"
        if os.path.exists(dest) and not a.force and key not in redo: note = ("exists, skipped (--force) " + note).strip(); skipped += 1
        elif not a.dry_run:
            write_mp3(y, dest); written += 1
            if key in redo: note = ("redo, replaced " + note).strip()
        rel = os.path.relpath(dest, ROOT) if dest.startswith(ROOT) else dest
        print(f"{rel[-52:]:52} {before['floor']:6.1f}→{after['floor']:6.1f} {after['loud']:7.1f} {after['hf8k']:6.1f} {after['lead']:5.2f} {after['trail']:5.2f}  {note}")
    for v, r in refs.items():
        print(f"\nsite median ({v}): floor {r['floor']:.1f} · loudness {r['loud']:.1f} LUFS* (*voiced part only) · hf8k {r['hf8k']:.1f} · lead {r['lead']:.2f} · trail {r['trail']:.2f}")
    print(f"\n{written} written, {skipped} skipped" + (" (dry run)" if a.dry_run else ""))
    if live and written:                       # rule: rate every batch (only new/changed files are measured)
        import review
        print("\nreview.py rate:"); review.cmd_rate(False)

if __name__ == "__main__":
    main()
