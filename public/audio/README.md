# Audio

Self-recorded Dutch prompts (spoken with an English accent, so they're easy to copy).
This file is not served by the web server.

## Format

- **MP3**, mono, 44.1 kHz, ~96–128 kbps
- Trim silence at start/end (max ~150 ms), normalise to about −16 LUFS
- One word or sentence per file

## Naming

```
public/audio/<section>/<slug>.mp3
```

- `<section>`: `landing`, or a lesson id like `a1-01`
- `<slug>`: the Dutch text, lowercase, spaces → `-`, no accents or punctuation
  (`Dank je wel` → `dank-je-wel.mp3`, `Hoe gaat het?` → `hoe-gaat-het.mp3`)

Keep raw/unedited takes in `audio-src/` at the repo root — that folder is git-ignored.

## Needed now (landing page)

| File | Dutch | English |
|---|---|---|
| `landing/hallo.mp3` | Hallo | Hello |
| `landing/dank-je-wel.mp3` | Dank je wel | Thank you |
| `landing/tot-ziens.mp3` | Tot ziens | Goodbye |

Missing files are handled gracefully: the page shows "not recorded yet".
