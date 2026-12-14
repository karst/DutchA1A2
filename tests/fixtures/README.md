# Progress file fixtures

Frozen `.leernl` files made by real versions of the site. **Never edit or delete them** — they prove that
files people already saved keep working. `tools/test/progress-file.mjs` imports every file here.

| File | Made by | Contents |
|---|---|---|
| `v1-sample.leernl` | format version 1 (2026-12-14), export button in the browser | lessons t1-01, t1-02, h1-01 · profile "Sam" · recordings ik, ben, hallo, me-sam (4800 samples @ 48 kHz) |
| `v1-sample-deflate.leernl` | same file, unzipped and zipped again with compression | same |

| `v2-sample.leernl` | format version 2 (2026-12-14, adds `punten.json`), export button in the browser | same lessons, profile and recordings · points: t1-01 exercises 1 → 5 and 2 → 3 right, legacy t1-02, debug +100, forced palet-tulp, colour tulp |

| `v3-sample.leernl` | format version 3 (2026-12-14, adds `woorden.json`), written by the browser's format code from `v2-sample` | same as v2 · imported words: Duolingo user "Voorbeeld_User" (appel, fiets, gezellig) + pasted list (stroopwafel, hagelslag) |

`duome-sample.html` — part of a real duome.eu profile + word list (skills 1–3 and four words of skill 40), anonymised
(made-up username and id, no avatar or Duolingo audio links). Checks the word-list reader in `public/assets/js/woorden.js`.

When the format version goes up, add a `v<N>-sample.leernl` made by the new version (and keep these).
