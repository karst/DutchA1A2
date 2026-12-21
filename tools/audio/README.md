# Audio pipeline (not part of the website image)

Standing rules for every recording on the site:

- **Same level across sessions:** one gain per recording (WAV), so words from one session keep their natural differences. The gain puts the room noise at -54 dBFS in every session (the reference point), while the session's speech stays between -20.5 and -18 LUFS (a clean, e.g. noise-reduced, recording is not pushed above -18 just because its noise is low). Soft single-word redo's are lifted to at least -20.5 LUFS. `--drop-db N` (default 12) sets how far below the median a piece may be before it counts as breath; use 20 when soft words (h-, k-) get dropped.
- **Hum removal:** high-pass 60 Hz (4th order) + narrow double notches at 41/81/122/204/231 Hz (the fan in the recording room). No broadband noise reduction — it dulls s/f/ch.
- Mono, 44.1 kHz, 112 kbps MP3, 0.1 s lead-in / 0.12 s tail with soft fades.

```
pip install --break-system-packages pyloudnorm numpy scipy
python3 process.py <recording.wav> <lines.txt> <public/audio/folder> <native|accent> [--ideal 2]
```

`lines.txt` = the lines in script order (from `/opnames.php?script=all`). `--ideal 2` for lines spoken in two parts ("oe — boek").
Pieces are grouped into lines by `align.py` (cuts at the longest pauses; spoken titles at the start are skipped automatically).
- **Spelled words** (B-A-K-K-E-R): every letter is its own piece. `--merge 0.6` joins pieces less than 0.6 s apart (after dropping breaths), so a spelled word stays one clip. Pauses between lines should be longer than that.
- **Manual grouping:** `--groups 13x1,3,4x1,2` = pieces per line in order, for dialogues with long pauses inside a line. List the pieces first (see process.py) and check the durations.

## Noise reduction on existing clips (`denoise_existing.py`)
All clips recorded before lesson 1.15 only had the fan hum removed. On 15 Dec 2026 they got the same noise
reduction as browser recordings (Audacity-style: 12 dB, sensitivity 6, smoothing 0), with a noise profile per
session (folder + voice) from the quiet moments of its clips. Room noise went from about −54.6 to −61.9 dBFS
(lesson 1.15, cleaned in Audacity: −62.7); speech level and high frequencies unchanged. 1.15 was skipped.

The same day the clips were rebuilt from the original session WAVs (`rebuild_from_sessions.py`): every clip is
found in its session by cross-correlation (all 670 matched, median score 0.999), the same span is cut after
de-hum + noise reduction (profile = room tone in the session's pauses), and the clip's own gain, fades and limiter
are redone with one MP3 encode. Without noise reduction this reproduces the old files (correlation median 0.9995),
so cuts and loudness are unchanged. Result: room noise −62.4 dBFS, high frequencies exactly as before.

## Windows-safe file names
Windows can't check out a file whose name before the first dot is CON, PRN, AUX, NUL, COM1–9 or LPT1–9, so the
recording of "nul" is stored as `0.nl.mp3` / `0.mp3` (others would get a `_` suffix). The rule is `audio_name()` in
`public/includes/layout.php`, copied in lesson.js, uitspraak.js, station-core.js, import_studio.py and process.py;
only file names change, word and lesson ids stay. CI runs `node tools/test/audio-names.mjs`, which fails on any such
name in the repo or among the expected recordings, and when the copies of the rule differ.
