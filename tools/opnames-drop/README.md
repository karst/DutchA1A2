# opnames-ingest (Windows app)

Drag a `leernl-opnames-*.zip` from `/debug` › Opnamestudio onto the window and press **Process**. The app does what
`tools/audio/import_studio.py` does: same Audacity-style noise reduction, same loudness matching and limiter, same
44.1 kHz / 112 kbps MP3s in `public/audio/<group>/<slug>[.nl].mp3`. Then check the files and push them in GitHub Desktop.

## How it works

1. **Check the zip**: real zip, no damaged files, no paths that leave the zip folder, at least one `stilte/*.wav` and
   one `audio/<group>/*.wav`, group and slug names that are valid site names. `manifest.json` and `beoordeling.txt`
   are not read unless you turn them on in the config.
2. **Unpack** the parts it uses to `<repo>/.tmp/opnames/<zip name>/` (git-ignored). It stays there until you press
   **Clean staging** or process the same zip again.
3. **Denoise and level** every take in parallel worker processes. The denoiser is the repo's own
   `tools/audio/import_studio.py`, loaded from the repo folder at run time (the log shows its hash), so a change
   there applies without rebuilding. The noise profile is the newest `stilte/*.wav`.
4. **Write** each MP3 to the staging folder first, then move it into `public/audio/` in one step, so a crash never
   leaves a half-written file behind.
5. **Review list**: every new file is rated for `/debug` › Controleren (`public/data/audio-review.json`), the
   way `tools/audio/review.py rate` does it — see below.
6. **Log**: a short line per file in the window; the full log (noise floor before/after, loudness, high frequencies,
   silence before/after, limiter) goes to `<repo>/.tmp/opnames/last-run.log`.

Guardrails:
- **Windows reserved names**: a file name whose part before the first dot is `CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`
  or `LPT1`–`LPT9` can't be checked out on Windows. Such a take is renamed with `reserved_renames` (`nul` → `0`, like
  `station/0.nl.mp3`) or gets a `_` suffix, or is skipped when `reserved_name_action` is `"skip"`. You get a warning
  in the log either way.
- **No duplicates**: two takes that would write the same file (also after a rename, e.g. `nul` and `0`), or names that
  only differ in upper/lower case, are written once; the other one is skipped with a warning.
- **Existing files** are left alone unless you turn on *Overwrite existing files*. Lines with status `redo` in
  `public/data/audio-review.json` may always be replaced (as `import_studio.py` does).
- The app never lists or reads `public/audio/` or `public/assets/og/`; it only checks whether the one file it is about
  to write already exists (the review measurement is done on its own copy in the staging folder).
- One run per repo at a time (a lock file in `.tmp/opnames/`).

### Review list
`review.py rate` asks PHP for every line the site expects and measures the files that are new or changed. The app
already knows which files are new (it just wrote them), so it needs no PHP: each worker measures its MP3 with
`review.py`'s own `measure()` right after encoding, and at the end the same `reasons_for()` flags (start/end cut off,
noise, ±5 dB from the set, shorter/longer than the text, clipping) and the same marks rule (your OK/redo on an
unchanged file is kept) are applied. On the 429 Thema 2/4 files of 21 Dec 2026 this gave exactly the same statuses,
reasons and loudness as `review.py rate`. Flagged files are listed in the log and appear on `/debug` › Controleren
after you push. Only `review.py rate` removes entries of files that no longer exist. With `use_beoordeling` on, the
zip's marks are applied first (`review.py apply`), as `import_studio.py` does.

Not in this app (yet): `loudness_check.py`. The window is built from tabs
(`TABS` in `gui/app.py`), so tabs for `tools/audio/loudness_check.py`, `tools/build_dictionary.py`,
`tools/og/make_og.py` or `tools/test/*.mjs` can be added later.

## Settings: `opnames.config.json`

Written next to `opnames-ingest.exe` on the first start; read again before every run, so you don't need to restart
or rebuild after editing it. The repo folder and the *Overwrite* switch are saved from the window.

| key | default | what it does |
| --- | --- | --- |
| `repo` | `G:\GitHub\DutchA1A2` | the repo folder |
| `noise_reduction` | 12 dB, sensitivity 6, smoothing 0, attack 0.02, release 0.10 | passed to `reduce_noise()` |
| `target_loudness` | Dutch −20.93, accent −20.42 | K-weighted level of the voiced part, the site median `import_studio.py` measured on 21 Dec 2026 |
| `limiter_ceiling_db` | −1.0 | peak limiter ceiling |
| `include_accent` | true | also process `<slug>.wav` (ACCENT voice), not only `*.nl.wav` |
| `use_manifest` | false | true = each take gets its own session's silent take and settings from `manifest.json`, exactly like `import_studio.py` |
| `use_beoordeling` | false | true = apply the zip's `beoordeling.txt` marks to `audio-review.json` first, and let lines marked OPNIEUW be replaced |
| `review_rate` | true | rate the new files in `audio-review.json` (review list) |
| `respect_review_redo` | true | lines with status `redo` in `audio-review.json` may be replaced |
| `overwrite_existing` | false | replace files that already exist |
| `reserved_name_action` / `reserved_renames` | `"rename"` / `{"nul": "0"}` | see Guardrails |
| `workers` | 0 | parallel processes; 0 = CPU cores − 1 |
| `ffmpeg` | `""` | path to ffmpeg.exe; empty = the bundled copy, `ffmpeg.exe` next to the app, or PATH |
| `max_zip_mb` | 4096 | refuse bigger zips |

`import_studio.py` measures the site median from `public/audio/t1-*/` on every run. This app may not read
`public/audio/`, so it uses the stored `target_loudness`. If the site's level ever changes, measure it again with
`python -c "import sys; sys.path.insert(0,'tools/audio'); import import_studio as I; print(I.site_reference('native')['loud'], I.site_reference('accent')['loud'])"`.

## Build `opnames-ingest.exe`

1. Install Python 3.10 or newer from python.org (the default install includes Tk).
2. Get ffmpeg for Windows (e.g. the "essentials" build from gyan.dev) and put `ffmpeg.exe` in
   `tools\opnames-drop\vendor\` (git-ignored). Without it, `build.bat` uses ffmpeg from PATH if it finds the real
   program, or builds without ffmpeg; then put `ffmpeg.exe` next to the .exe.
3. Double-click `tools\opnames-drop\build.bat`. It makes `.venv`, installs `requirements.txt`, runs the checks in
   `tests\test_pipeline.py` and builds `tools\opnames-drop\dist\opnames-ingest.exe` (git-ignored).

The .exe bundles Python, numpy, scipy, CustomTkinter, tkinterdnd2 (drag & drop), ffmpeg and a copy of
`import_studio.py` (only used if the repo folder has none). It is built without UPX compression, which some virus
scanners flag; if Windows SmartScreen still warns on first start, choose *More info → Run anyway*.

From source, without building: `pip install -r requirements.txt`, then `python tools\opnames-drop\opnames_ingest.py`
(window) or `python tools\opnames-drop\opnames_ingest.py --cli path\to\zip` (log in the terminal).

## Files

```
opnames_ingest.py     start (window, or --cli)
ingest/config.py      opnames.config.json
ingest/zipcheck.py    zip checks + unpacking
ingest/names.py       Windows reserved-name guard
ingest/runtime.py     loads the repo's import_studio.py, finds ffmpeg, hides console windows
ingest/worker.py      one take → one MP3 (import_studio.py's steps, in its order)
ingest/review_step.py review list update with review.py's functions
ingest/pipeline.py    the run: staging, parallel workers, moving files, review list, log, summary
gui/app.py            the window (tabs)
tests/test_pipeline.py  checks: output byte-identical to import_studio.py, guards, refusals
build.bat, requirements.txt
```
