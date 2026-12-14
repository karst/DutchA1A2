"""
Recording pipeline (standing rule): de-hum/denoise -> split on pauses -> take last N clips
-> per clip: pad + fades -> loudness to TARGET LUFS (EBU R128) with true-peak-safe limiting
-> MP3 -> re-measure the MP3 and report.

usage: python3 process.py <src.wav> <lines.txt> <outdir> <native|accent> [--only N] [--dry]
"""
import sys, os, subprocess, re, json
import numpy as np
import pyloudnorm as pyln
sys.path.insert(0, "/home/claude/audiowork")
from seg import clean
from align import align, check

SR = 44100
TARGET = -18.0          # LUFS, same for every clip on the site (±0.3 verified on the MP3)
CEILING_DB = -1.5       # dBFS limiter ceiling
def _notch(f, w):  # applied twice for depth; fan tones drift a little, so a few Hz wide
    return f"bandreject=f={f}:width_type=h:w={w},bandreject=f={f}:width_type=h:w={w}"
FILTER = ",".join([
    "pan=mono|c0=0.5*c0+0.5*c1",
    "highpass=f=60:poles=2", "highpass=f=60:poles=2",   # everything below the voice
    _notch(41, 6), _notch(81, 5), _notch(122, 6),        # fan drone 41 Hz + harmonics
    _notch(204, 6), _notch(231, 6),                      # other fan tones
])
meter = pyln.Meter(SR)

def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def run(cmd, inp=None):
    return subprocess.run(cmd, input=inp, capture_output=True, check=True).stdout

def denoise(src, tmp):
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", FILTER, "-ar", str(SR), "-c:a", "pcm_f32le", tmp])

def read_f32(path):
    return np.frombuffer(run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), dtype=np.float32).copy()

def lufs(x):
    pad = np.zeros(max(0, int(0.5 * SR) - len(x)), dtype=np.float32)
    return meter.integrated_loudness(np.concatenate([x, pad]).astype(np.float64))

def limit(x):
    out = run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
               "-af", f"alimiter=limit={10 ** (CEILING_DB / 20):.4f}:attack=3:release=40:level=false",
               "-f", "f32le", "-"], x.astype(np.float32).tobytes())
    return np.frombuffer(out, dtype=np.float32).copy()

def compress(x):
    """Gentle peak compression (only used when a clip can't reach the target because of sharp peaks)."""
    out = run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
               "-af", "acompressor=threshold=0.1:ratio=3:attack=2:release=60:knee=4",
               "-f", "f32le", "-"], x.astype(np.float32).tobytes())
    return np.frombuffer(out, dtype=np.float32).copy()

def normalise(x):
    gain_db = TARGET - lufs(x)
    for _ in range(4):
        y = limit(x * 10 ** (gain_db / 20))
        diff = TARGET - lufs(y)
        if abs(diff) < 0.2:
            break
        gain_db += diff
    return y

def fade(x, a=0.03, b=0.06):
    x = x.copy(); na, nb = int(a * SR), int(b * SR)
    x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb)
    return x

def encode(x, out):
    run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
         "-c:a", "libmp3lame", "-b:a", "112k", out], x.astype(np.float32).tobytes())

def main():
    src, lines, outdir, variant = sys.argv[1:5]
    only = int(sys.argv[sys.argv.index("--only") + 1]) if "--only" in sys.argv else None
    dry = "--dry" in sys.argv
    texts = [t for t in open(lines).read().split("\n") if t.strip()]
    if only is not None:
        texts = [texts[only - 1]]
    tmp = "/tmp/denoised.wav"
    denoise(src, tmp)
    ideal = int(sys.argv[sys.argv.index("--ideal") + 1]) if "--ideal" in sys.argv else 1
    if len(texts) == 1:
        segs = clean(tmp, gap=3.0)                      # one line: everything is one clip
        groups, header = [(segs[0][0], segs[-1][1], len(segs))], 0
    else:
        segs = clean(tmp, gap=0.25)
        # drop breaths / clicks: pieces far quieter than the speech in this recording
        from seg import vol
        means = [vol(tmp, a, b)[0] for a, b in segs]
        med = float(np.median(means))
        dropped = [round(b - a, 2) for (a, b), m in zip(segs, means) if m < med - 12]
        segs = [sg for sg, m in zip(segs, means) if m >= med - 12]
        if dropped:
            print(f"  ignored {len(dropped)} quiet piece(s) (breath/noise), durations {dropped}")
        header, groups = align(segs, len(texts), ideal=ideal)
    sizes = [c for *_, c in groups]
    print(f"{os.path.basename(src)}: {len(segs)} pieces -> {len(groups)} lines (header pieces skipped: {header}; "
          f"parts per line: " + ", ".join(f"{k}x{sizes.count(k)}" for k in (1, 2, 3) if sizes.count(k)) + ")")
    x = read_f32(tmp)
    report = []
    for (a, b, _), t in zip(groups, texts):
        clip = fade(x[max(0, int((a - 0.1) * SR)): int((b + 0.12) * SR)])
        name = f"{slug(t)}{'.nl' if variant == 'native' else ''}.mp3"
        report.append((t, round(b - a, 2), name))
        if dry:
            continue
        os.makedirs(outdir, exist_ok=True)
        out = os.path.join(outdir, name)
        src_clip = clip
        for attempt in range(2):                 # 2nd attempt: tame sharp peaks (hard k/t/p) first
            gain_db = TARGET - lufs(src_clip)
            for _ in range(6):                   # correct until the finished MP3 is on target
                encode(limit(src_clip * 10 ** (gain_db / 20)), out)
                diff = TARGET - lufs(read_f32(out))
                if abs(diff) <= 0.3:
                    break
                gain_db += diff
            if abs(diff) <= 0.3:
                break
            src_clip = compress(clip)
    louds = []
    for t, d, n in report:
        L = lufs(read_f32(os.path.join(outdir, n))) if not dry else float("nan")
        louds.append(L)
        print(f"  {d:5.2f}s  {t:<28} -> {n:<34} {L:6.1f} LUFS")
    if not dry:
        print(f"  loudness range: {min(louds):.1f} .. {max(louds):.1f} LUFS (target {TARGET})")

if __name__ == "__main__":
    main()
