#!/usr/bin/env python3
"""Rebuild existing clips from the original session recordings, now with noise reduction.

    python3 tools/audio/rebuild_from_sessions.py --clips <dir with the current mp3s> --sessions <dir with session wavs>
           --out <audio dir> [--skip t1-15] [--check]

For every clip: find where it was cut from (cross-correlation against the de-hummed session recordings of the
same folder), then cut the same span from the session after noise reduction (Audacity-style: 12 dB, sensitivity 6,
smoothing 0, profile = the room tone in the pauses of that whole session), and redo the original steps:
the clip's own gain (least squares against the cut), 30/60 ms fades, −1.5 dBFS limiter, one MP3 encode (112 kbps).
Timing, cuts and loudness stay exactly as they were. Clips that can't be matched with confidence are left alone.
--check: rebuild WITHOUT noise reduction and report how closely that reproduces the current files.
"""
import argparse, glob, hashlib, os, sys
import numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, os.path.dirname(__file__))
import import_studio as I
from denoise_existing import quiet_profile
from process import FILTER, SR, fade, limit, run

def dehum(path):
    return np.frombuffer(run(["ffmpeg", "-v", "error", "-i", path, "-af", FILTER, "-ar", str(SR), "-f", "f32le", "-"]), dtype=np.float32).astype(np.float64)

def session_profile(x):
    """Noise profile = mean power per frequency of the session's room tone: analysis windows between the 20th and
    50th loudness percentile (pauses between lines). The very quietest windows (before the first word, almost
    digital silence) would underestimate the noise, so they're left out. Tested: ~10 dB off the noise, speech ±0.00 dB."""
    f, _ = I._frames(x)
    f = f[I.STEPS:-I.STEPS]
    en = (f ** 2).mean(1)
    lo, hi = np.percentile(en, [20, 50])
    keep = f[(en >= lo) & (en <= hi)]
    return (np.abs(np.fft.rfft(keep * np.hanning(I.WIN), axis=1)) ** 2).mean(0)

def best_match(clip, sess):
    """(normalised correlation, offset) of clip inside session."""
    if len(sess) < len(clip): return 0.0, 0
    c = fftconvolve(sess, clip[::-1], mode="valid")
    cs = np.concatenate([[0.0], np.cumsum(sess ** 2)])
    e = np.sqrt(np.maximum(cs[len(clip):] - cs[:-len(clip)], 1e-12))     # energy of every window (running sum)
    score = c / (e * np.linalg.norm(clip) + 1e-12)
    i = int(np.argmax(score))
    return float(score[i]), i

def candidates(folder, names):
    extra = {"uitspraak": ("e-pen", "u-bus", "i_-_ik"), "landing": ("hallo_dankjewel",), "letters": (), "klanken": ()}
    keys = (folder,) + extra.get(folder, ())
    return [n for n in names if n.startswith(keys)]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clips", required=True); ap.add_argument("--sessions", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--skip", nargs="*", default=[]); ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    # sessions: name without the upload prefix; identical files only once
    sessions, seen = {}, set()
    for p in sorted(glob.glob(os.path.join(a.sessions, "*.wav"))):
        h = hashlib.md5(open(p, "rb").read()).hexdigest()
        if h in seen: continue
        seen.add(h)
        name = os.path.basename(p)
        name = name[9:] if len(name) > 9 and name[8] == "-" else name
        sessions[name] = p
    cache = {}
    def load(name):
        if name not in cache:
            x = dehum(sessions[name])
            prof = session_profile(x)
            cache[name] = (x, None if a.check else I.reduce_noise(x, SR, prof, 12.0, 6.0, 0))
        return cache[name]
    done, kept, scores, fits = 0, [], [], []
    for folder in sorted(os.listdir(a.clips)):
        if folder in a.skip or not os.path.isdir(os.path.join(a.clips, folder)): continue
        cands = candidates(folder, list(sessions))
        for f in sorted(glob.glob(os.path.join(a.clips, folder, "*.mp3"))):
            clip = I.load_any(f, SR)
            accent = not f.endswith(".nl.mp3")
            order = sorted(cands, key=lambda n: (("accent" in n) != accent, n))   # same voice first
            best = (0.0, 0, None)
            for n in order:
                x, _ = load(n)
                s, off = best_match(clip, x)
                if s > best[0]: best = (s, off, n)
                if s > 0.97: break
            s, off, n = best
            rel = os.path.join(folder, os.path.basename(f))
            if s < 0.9:
                kept.append((rel, round(s, 3))); continue
            x, nr = load(n)
            seg = x[off:off + len(clip)]
            g = float(np.dot(clip, seg) / np.dot(seg, seg))
            # the limiter (and mp3 decoding) shift the sound by a few ms: measure that once and cut the source earlier/later
            y0 = limit(fade((seg * g).astype(np.float32)))
            m = min(len(y0), len(clip)); W = 2048
            cc = fftconvolve(clip[:m], y0[:m][::-1], mode="full")[m - 1 - W:m + W]
            lag = int(np.argmax(cc)) - W                      # >0: the clip is later than our rebuild
            off2 = max(0, off - lag)
            seg = x[off2:off2 + len(clip)]
            src = seg if a.check else nr[off2:off2 + len(clip)]
            y = limit(fade((src * g).astype(np.float32)))
            if a.check:
                fits.append(float(np.corrcoef(y[:len(clip)], clip[:len(y)])[0, 1]))
            else:
                I.write_mp3(y, os.path.join(a.out, rel))
            scores.append(s); done += 1
    print(f"rebuilt {done} clips · match score min {min(scores):.3f}, median {np.median(scores):.3f}")
    if fits: print(f"check without noise reduction: correlation with current files min {min(fits):.4f}, median {np.median(fits):.4f}")
    if kept: print(f"left alone (no confident match): {len(kept)} → {kept}")

if __name__ == "__main__":
    main()
