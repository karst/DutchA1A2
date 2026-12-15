"""Loudness balance check (standing rule: run it for EVERY audio batch before pushing).
Measures the K-weighted level (BS.1770 weighting, the "LUFS" curve) of the voiced part of each MP3 and prints
per folder/pattern the median, the p10–p90 spread and the softest/loudest file.
    python3 tools/audio/loudness_check.py "public/audio/station/*.nl.mp3" "public/audio/schiphol/*.nl.mp3"
Aim: every new file within about ±1 dB of the others it is played next to, and the batch median within ~1 dB of
the site (≈ −20.5). Re-process outliers (import_studio.py --force) or ask for a retake; say what you found.
Needs: numpy, pyloudnorm, ffmpeg.
"""
import numpy as np, subprocess, glob, sys, pyloudnorm as pyln
SR=44100
def dec(p):
    r=subprocess.run(["ffmpeg","-v","quiet","-i",p,"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True); return np.frombuffer(r.stdout,dtype=np.int16).astype(float)/32768
meter=pyln.Meter(SR)
def kspeech(x):
    """K-weighted (BS.1770) level of the voiced part: frames within 20 dB of the loudest, 10 ms frames."""
    y=x.copy()
    for f in meter._filters.values(): y=f.apply_filter(y)
    n=int(.01*SR); fr=y[:len(y)//n*n].reshape(-1,n); r=10*np.log10((fr**2).mean(1)+1e-12)
    sp=r>r.max()-20; return -0.691+10*np.log10((fr[sp]**2).mean()+1e-12)
if __name__=="__main__":
    for pat in sys.argv[1:]:
        v=[(kspeech(dec(p)),p.split('/')[-1]) for p in sorted(glob.glob(pat))]
        if not v: print(pat, "no files"); continue
        a=np.array([x for x,_ in v]); v.sort()
        print(pat, len(a),"median",round(np.median(a),1),"spread p10–p90",round(np.percentile(a,10),1),round(np.percentile(a,90),1),"softest",v[0][1],round(v[0][0],1),"loudest",v[-1][1],round(v[-1][0],1))
