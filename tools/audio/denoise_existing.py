#!/usr/bin/env python3
"""Apply the Audacity-style noise reduction (12 dB, sensitivity 6, smoothing 0, Reduce) to audio already on the site.

    python3 tools/audio/denoise_existing.py --skip t1-15 [--out /tmp/check] [--dry-run]

The original session WAVs aren't kept, so the noise profile is built per recording session
(= one folder + one voice: *.nl.mp3 = Dutch, *.mp3 = accent) from the quietest moments of all its clips
(the 0.1 s of room tone before/after every word). Loudness is left as it is; peaks stay below −1 dBFS.
Same reduction code as tools/audio/import_studio.py, so old and new recordings match.
"""
import argparse, glob, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import import_studio as I

AUDIO = I.AUDIO

def quiet_profile(clips, sr):
    """Mean noise power per frequency from the quietest 15% of analysis windows in a session."""
    frames = []
    win = np.hanning(I.WIN)
    for x in clips:
        f, _ = I._frames(x)
        f = f[I.STEPS:-I.STEPS] if len(f) > 2 * I.STEPS + 2 else f
        frames.append(f)
    f = np.concatenate(frames)
    energy = (f ** 2).mean(1)
    keep = f[energy <= np.percentile(energy[energy > 0], 15)]
    return (np.abs(np.fft.rfft(keep * win, axis=1)) ** 2).mean(0), len(keep)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skip", nargs="*", default=[], help="folders to leave alone (already cleaned)")
    ap.add_argument("--out", default=AUDIO); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    rows = []
    for folder in sorted(os.listdir(AUDIO)):
        path = os.path.join(AUDIO, folder)
        if not os.path.isdir(path) or folder in a.skip: continue
        files = sorted(glob.glob(os.path.join(path, "*.mp3")))
        for voice, group in (("Dutch", [f for f in files if f.endswith(".nl.mp3")]), ("accent", [f for f in files if not f.endswith(".nl.mp3")])):
            if not group: continue
            clips = [I.load_any(f) for f in group]
            prof, n = quiet_profile(clips, I.SR_OUT)
            for f, x in zip(group, clips):
                y = I.reduce_noise(x, I.SR_OUT, prof, 12.0, 6.0, 0)
                peak = np.abs(y).max()
                if peak > 10 ** (-1 / 20): y *= 10 ** (-1 / 20) / peak
                b, s = I.stats(x), I.stats(y)
                if b and s: rows.append((folder, voice, b, s))
                if not a.dry_run:
                    I.write_mp3(y, os.path.join(a.out, folder, os.path.basename(f)))
            print(f"{folder:10} {voice:6} {len(group):3} clips · profile from {n} quiet windows")
    keys = ["floor", "speech", "hf8k"]
    print("\nmedian before → after (dB):")
    for k in keys:
        b = np.median([r[2][k] for r in rows]); s = np.median([r[3][k] for r in rows])
        print(f"  {k:7} {b:7.1f} → {s:7.1f}  ({s - b:+.1f})")
    print(f"  {len(rows)} clips" + (" (dry run)" if a.dry_run else ""))

if __name__ == "__main__":
    main()
