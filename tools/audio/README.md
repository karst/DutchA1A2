# Audio pipeline (not part of the website image)

Standing rules for every recording on the site:

- **Same loudness everywhere:** every clip is -18 LUFS (EBU R128), verified on the finished MP3 (±0.3 LU, fallback gentle peak compression for hard consonants). All files together stay within ~0.6 LU.
- **Hum removal:** high-pass 60 Hz (4th order) + narrow double notches at 41/81/122/204/231 Hz (the fan in the recording room). No broadband noise reduction — it dulls s/f/ch.
- Mono, 44.1 kHz, 112 kbps MP3, 0.1 s lead-in / 0.12 s tail with soft fades.

```
pip install --break-system-packages pyloudnorm numpy scipy
python3 process.py <recording.wav> <lines.txt> <public/audio/folder> <native|accent> [--ideal 2]
```

`lines.txt` = the lines in script order (from `/opnames.php?script=all`). `--ideal 2` for lines spoken in two parts ("oe — boek").
Pieces are grouped into lines by `align.py` (cuts at the longest pauses; spoken titles at the start are skipped automatically).
