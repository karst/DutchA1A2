# DutchA1A2 — Leer Nederlands

A webapp in the **Material 3 Expressive** design language that helps people who already know English learn the Dutch basics (CEFR **A1–A2**).

- Listen → repeat → practise, with self-recorded audio (Dutch spoken with an English accent, so the sounds are easy to copy)
- No log-in, no tracking, nothing saved on the server — progress stays in the browser and can be moved between devices as a `.leernl` file (see below)
- PHP + HTML + CSS + JS, no build step, no external CDNs (fonts and icons are bundled)
- The order of topics is inspired by the approach of *TaalCompleet A1*, nt2taalmenu.nl and the Can't Dutch This A1 course — all texts, exercises and audio are our own (see [Credits](#credits))

---

## Run it on your server (Docker Compose)

Every push to `main` automatically builds a new image and publishes it to GitHub Container Registry as
`ghcr.io/karst/dutcha1a2:latest` (amd64 + arm64). **No releases or tags needed** — push, wait for the
build to finish (~2–3 min, see the **Actions** tab), then pull on the server.

1. Create a folder on your server and add this as `docker-compose.yml`:

   ```yaml
   services:
     dutch:
       image: ghcr.io/karst/dutcha1a2:latest
       container_name: dutch-a1a2
       restart: unless-stopped
       ports:
         - "3112:80"          # open http://<server-ip>:3112  (31 = NL, 12 = A1–A2)
       environment:
         - TZ=Europe/Amsterdam
   ```

2. Start it:

   ```bash
   docker compose up -d
   ```

3. **Update** after every push to `main`:

   ```bash
   docker compose up -d --pull always
   ```

   Optionally clean up old images afterwards: `docker image prune -f`.

The same file is in the repo as [`docker-compose.example.yml`](docker-compose.example.yml).

### Optional: rolling back

Each push also gets its own tag, `:sha-<short commit hash>` (visible under **Packages** on GitHub).
To go back to an earlier build, temporarily set `image: ghcr.io/karst/dutcha1a2:sha-abc1234`.
Tagging a release (`git tag v1.0.0 && git push --tags`) is possible too, but never required.

### Link previews (Discord, Telegram, WhatsApp …)

Every page has Open Graph tags with its own preview image (`public/assets/og/`, made by `tools/og/make_og.py` —
re-run it after adding lessons). The site works out its public address from the request (also behind Cloudflare
or another proxy). If previews show the wrong address, set it in the compose file:
`environment: - APP_URL=https://dutch.example.org`.

### Health check

The container reports healthy via `GET /healthz.php` → `ok`. Check with `docker ps`.

---

## First-time GitHub setup

1. Push this repo to <https://github.com/karst/DutchA1A2>.
2. The workflow in `.github/workflows/docker-publish.yml` runs automatically — check the **Actions** tab.
3. New GHCR packages are **private** by default. Either:
   - make it public: GitHub → your profile → **Packages** → `dutcha1a2` → **Package settings** → *Change visibility* → Public, **or**
   - keep it private and log in once on the server:
     `echo <PAT with read:packages> | docker login ghcr.io -u karst --password-stdin`

No secrets need to be configured; the workflow uses the built-in `GITHUB_TOKEN`.

---

## Local development

```bash
docker compose -f compose.dev.yml up --build
```

Open <http://localhost:3112>. `./public` is mounted into the container, so edits to HTML/CSS/JS/PHP/audio show up on refresh.

Without Docker: `cd public && php -S 127.0.0.1:8099 ../tools/dev-router.php` (the router gives the built-in server the same clean addresses as Apache).

### Clean addresses (rule)

Pages never show `.php` in the address bar. Apache (`docker/apache.conf`) maps:

| Address | File |
|---|---|
| `/a1` | `a1.php` — all A1 themes as drawers |
| `/thema/3`, `/thema/h` | `thema.php?t=…` |
| `/les/t3-01` | `les.php?id=…` |
| `/spel`, `/uitspraak`, `/woordenboek`, … | `<name>.php` |

Old `.php` links get a permanent redirect (301) to the clean address, so bookmarks keep working.
Only the data endpoints keep their name: `/yt.php`, `/duome.php`, `/healthz.php`.
In code, link to clean addresses only — in PHP with `lesson_url()` / `theme_url()` (layout.php). A new page
`foo.php` is reachable at `/foo` automatically; keep `tools/dev-router.php` in step with new rewrite rules.

---

## Project structure

```
.
├── .github/workflows/docker-publish.yml  # build + push image to ghcr.io
├── docker/
│   ├── apache.conf                       # headers, caching, MIME types, CSP
│   └── php.ini                           # production PHP overrides
├── public/                               # web root (/var/www/html)
│   ├── index.php / index.html            # landing page
│   ├── a1.php                            # /a1: every A1 theme as a drawer with its lessons
│   ├── thema.php, les.php                # /thema/N + /les/<id> (data/lessons/*.json)
│   ├── uitspraak.php, spel.php           # pronunciation, Zinnenmixer game
│   ├── spellen.php                       # games landing page (top-bar "Spel"): Zinnenmixer, Op tijd!, Kruiswoordpuzzel
│   ├── extra.php                         # extras landing page (sidebar "Extra"): dictionary, car theory (beta), sources
│   ├── station.php                       # "Op tijd!" travel game: train, Schiphol, bus, metro, tram + random door-to-door journeys (station-reizen.js)
│   ├── theorie.php                       # car theory exam practice (concept)
│   ├── bronnen.php                       # sources / credits page
│   ├── voortgang.php                     # export / import progress as a .leernl file + import Duolingo words
│   ├── woordenboek.php                   # dictionary: lesson words, your words, FreeDict (data/freedict-nl-en.json)
│   ├── kruiswoord.php                    # crossword from unlocked words (clues: data/kruiswoord.json)
│   ├── duome.php                         # fetches a learner's public word list from duome.eu (nothing stored)
│   ├── liedjes.php                       # songs: YouTube + lyrics from LRCLIB (data/liedjes.json = handpicked list)
│   ├── yt.php                            # YouTube search for liedjes.php (needs YOUTUBE_API_KEY, optional)
│   ├── debug/index.php                   # /debug/ (not linked): force points/milestones/lessons + recording checklist
│   ├── opnames.php                       # old address → redirects to /debug
│   ├── healthz.php                       # health endpoint
│   ├── assets/
│   │   ├── css/tokens.css                # M3 Expressive tokens (color, shape, motion, type)
│   │   ├── css/app.css                   # components + layout
│   │   ├── js/app.js                     # shapes/morphing, audio, theme toggle
│   │   ├── fonts/                        # Roboto Flex (variable)
│   │   └── icons/                        # Material Symbols Rounded sprite + favicon
│   └── audio/                            # self-recorded MP3s (see public/audio/README.md)
├── tests/                                # known-ids.json + fixtures/ (frozen .leernl files)
├── tools/test/progress-file.mjs          # progress file guard (runs in CI)
├── Dockerfile
├── compose.dev.yml
└── docker-compose.example.yml
```

## Design

Material 3 Expressive, implemented with plain CSS custom properties (`--md-sys-*`):

- **Colour:** Dutch-orange primary with a Delft-blue tertiary; light & dark schemes follow the OS (the toggle in the top bar only lasts for the current visit).
- **Shape:** the expressive corner scale (up to 48 px) plus generated shapes (cookie, clover, sunny, flower) that morph on interaction.
- **Motion:** spring-style easing; buttons morph from round to squarer when pressed. Respects `prefers-reduced-motion`.
- **Type:** Roboto Flex with emphasised weights/widths for headlines.
- **Navigation:** the same top app bar on every page — menu (phones/tablets), back, brand, points. The menu is a
  navigation rail on the left from 1024 px and a modal drawer from the left below that (`app_shell()` in
  `layout.php`; the home page gets it through `index.php`). Items: Home, Lessen, Spel, Uitspraak, Woorden,
  Voortgang (floppy-disk icon), plus the Langzaam and light/dark switches.

## Vocabulary: dictionary, crossword, Duolingo

- **Unlocked words** — a word counts as known once its lesson is finished, or when it was imported. The
  Zinnenmixer and the crossword only use unlocked words; the dictionary shows everything.
  Imported words the Zinnenmixer doesn't have show up in its **Overig · Other** tab (grouped per Duolingo part);
  once recorded (ids `x-…`, saved with the other recordings) they come up as single words to translate, about 1 round in 4.
  Duolingo words listed in `public/data/spel-duo.json` (with a category: animal, food, colour, number …) also go into
  sentences from that file's templates. `node tools/test/zinnen.mjs` (also in CI) checks every template against the
  categories — een + count noun, number + plural, "is" + adjective, a/an in English — and `--sample --duo` prints examples.
- **Duolingo import** (`/voortgang#woorden`) — the learner types their Duolingo username; `duome.php` fetches
  the public duome.eu profile + word list, the browser (`assets/js/woorden.js`) keeps only the words duome marks
  as learned. Fallbacks: paste a word list, or pick a saved duome page. Words stay on the device (and in the
  `.leernl` file). If duome.eu changes its pages, fix `parseWords` in `woorden.js` (the test uses
  `tests/fixtures/duome-sample.html`).
- **Extra words** — `public/data/woorden-extra.json` is our own short list (`[word, English, base form]`), checked before
  FreeDict by the song word sheet and the Woordenboek: add words FreeDict lacks (leugenaar) or translates wrongly (hele ≠ hel).
- **Dictionary data** — `public/data/freedict-nl-en.json` is built from FreeDict by
  `python3 tools/build_dictionary.py nld-eng.tei` (needs `pip install wordfreq`); our own words come from the
  lesson word lists at request time (`own_dictionary()` in `layout.php`).

## Songs (Liedjes)

`/liedjes` plays a YouTube video with the lyrics running along. Lyrics come live from LRCLIB in the
browser — the site stores none. `public/data/liedjes.json` is the handpicked list: per song the LRCLIB id,
the YouTube id (`youtubeAlt` is tried when the first can't be embedded), an `offset` in seconds and
optional `lines` (own start times per lyric line). The sync tool on the page ("Synchroniseren") produces a
small code like `{"song":"zachtjes-zingen","lrclib":3600522,"lines":[12.3,15.8,…]}` — paste its `offset`/`lines`
into the song's entry. Any other song: search LRCLIB on the page and pick a video; the URL
(`?lrc=<id>&v=<youtube id>`) can be shared. Only this page may load YouTube/LRCLIB (own CSP in `docker/apache.conf`).

**Vertaling · Translation (toggle).** Puts a word-by-word English line next to every Dutch line, built in the
browser from the same lookup as the word sheet (lesson words → word list → your words → FreeDict), with a few
fixes for glossing: `GLOSS` in `liedjes.js` picks the usual sense of small words (bij = at, not bee), *het* becomes
"the" before a het-noun, articles and pronouns aren't doubled. It's not a real translation and nothing is stored.
Unknown words show a blank; what the learner types is saved to Mijn woorden (`leernl-woorden`, manual list).
Desktop (> 720 px): two columns, highlighted together. Phone: a Nederlands / English switch.

**YouTube search (optional).** Without a working key — none set, a placeholder, or a key Google rejects — the
page falls back to pasting a YouTube link (with a button that opens YouTube's own search). With a key the page searches
YouTube itself (each search uses 100 of the free 10,000 daily units):
1. Go to [console.cloud.google.com](https://console.cloud.google.com/) → create a project.
2. *APIs & Services → Library* → **YouTube Data API v3** → *Enable*.
3. *APIs & Services → Credentials → Create credentials → API key*. Edit the key: under *API restrictions*
   pick *Restrict key* → YouTube Data API v3.
4. Add it to `docker-compose.yml` under `environment:` as `- YOUTUBE_API_KEY=…` and run `docker compose up -d`.

## Points and milestones

10 points per correct answer (the best round of each exercise counts, so repeating can't farm points) plus a
bonus per finished lesson; lessons finished before points existed count as fully correct. Milestones in
`public/data/milestones.json` unlock games (Zinnenmixer, Op tijd!), modes (typing, dictation, station levels 3–4),
the extra themes 9–10 (milestone `a1-extra`: a 5,5 or higher for the Examen A1), colour themes and badges. A milestone opens at fixed points, at a share of a theme of the A1 path
(`theme` + `share`, spread over the eight themes in `data/boek.json`; themes that aren't built yet are estimated with the
average points per lesson, shown as "≈"), or at a share of one theme's own points (`track`, e.g. Thema 9). Retired milestones stay in the file with `"retired": true` (ids are never removed).
Once reached, a milestone stays open even if thresholds move. Elements with `data-unlock="<id>"` and pages with `page_start([... 'unlock' => '<id>'])`
are locked by `app.js`. The total is calculated from the stored answers, so importing/merging can't double-count.
Never remove or rename a milestone id — devices store them (the progress-file test checks this).

**A2.** A separate class (themes 11–18, `level: "A2"`, outline in `data/boek-a2.json`, page `/a2` = `a2.php`). The milestone
`a2` (`class: "A1"`) locks `/a2`, the A2 theme, lesson and test pages and the home A2 button until A1 is passed: the A1 examen
taken and the weighted A1 average 5,5 or higher (`LeerNL.grades.classPassed`). The lesson chain restarts per class
(`lesson_requires` stops at a level change). Thema 11 *Mijn nieuwe leven* (t11-01…t11-13 + SO) generated by `tools/build_a2_thema11.py`; Thema 12 *Wonen en de buurt* (t12-01…t12-13 + SO) by `tools/build_a2_thema12.py`; Thema 13 *Gezondheid* (t13-01…t13-13 + SO + Toets A2·1) by `tools/build_a2_thema13.py`; Thema 14 *Werk* (t14-01…t14-13 + SO) by `tools/build_a2_thema14.py`; Thema 15 *Instanties en geld* (t15-01…t15-13 + SO + Toets A2·2) by `tools/build_a2_thema15.py`; Thema 16 *School en opvoeding* (t16-01…t16-13 + SO) by `tools/build_a2_thema16.py`; Thema 17 *Op pad in Nederland* (t17-01…t17-13 + SO) by `tools/build_a2_thema17.py`; Thema 18 *Samenleven* (t18-01…t18-13 + SO) by `tools/build_a2_thema18.py`; the Examen A2 banks (data/examen-a2.json) by `tools/build_examen_a2.py`; the extra A1 themes — Thema 9 *Alles op een rij* (t9-01…t9-14; t9-01…t9-05 were the review lessons h1-01…h1-05, aliased) and Thema 10 *Extra oefenen* (t10-01…t10-05, with the live sections `peilingen` and `minimumloon`) — by `tools/build_a1_extra.py` (reference generators — edit the JSON afterwards).

**SO and toets.** After every theme comes a SO (*schriftelijke overhoring*, quiz: 15 questions, pass with half right);
after Thema 3 and 5 a toets (a third and two thirds of the eight themes; 25 questions, pass at 72% — the bar of the A2 inburgering reading/listening exams), later a
final A1 exam. They are entries in `themes.json` (`kind` so/toets, `covers`, `questions`, `pass`) between the lessons
(`includes/toets.php` + `assets/js/toets.js`). They lock nothing: `lesson_requires()` skips them, and a test opens once the
lesson before it is done. Grades go into the **cijferlijst** (`/cijfers`, `cijfers.php` + `cijfers.js`): best grade per test and
the weighted average (SO 1×, toets 3×, examen 5× — `test_weight()`, like Magister), colours ≤4,0 dark red · <5,5 red ·
5,5–5,9 orange · 6,0–7,9 yellow · 8,0–9,9 green · 10 dark green (`.grade--*` in lesson.css, `LeerNL.grades` in app.js).
Redoing can only raise a grade. Questions are picked at random on every
page load from the covered lessons' own exercises (`test_questions()` in layout.php): a lesson text with its waar/niet waar
items (reading), listen items that have a Dutch recording, and choice/conjugate/order items (no 24-hour times, no choice sets
that need their lesson text). Graded on the Dutch 1–10 scale (5,5 = the pass mark, linear on both sides). The best number
right counts for points (slot 0 of the test id; bonus when passed) and badges use `test` in milestones.json — no new storage.

`/debug` (not linked, `noindex`) adds/removes points, forces milestones, marks lessons done and holds the
recording checklist (`/debug/?script=1` downloads the missing lines). Lessons no longer have cheat buttons.

## Progress file (`.leernl`)

`/voortgang` saves everything the site keeps in the browser to one file and loads it on another device.
A `.leernl` file is an ordinary ZIP:

```
manifest.json          {"format": "leernl-voortgang", "version": 1, "created": …, "contents": {…}}
voortgang.json         finished lessons  { "t1-01": <timestamp>, … }   (localStorage "leernl-voortgang")
profiel.json           Zinnenmixer profile, if filled in                (localStorage "leernl-profiel")
opnames/index.json     [{ "id": "<word id>", "file": "opnames/001-<id>.wav", "sampleRate": 48000 }]
opnames/*.wav          Zinnenmixer recordings, 16-bit mono PCM          (IndexedDB "leernl-zinnenmixer"; recorded in the game or on a lesson's word cards)
punten.json            points, unlocks, colour theme (v2+)              (localStorage "leernl-punten")
woorden.json           imported words: Duolingo (via duome.eu) and      (localStorage "leernl-woorden")
                       pasted lists (v3+)
```

Everything happens in the browser (own ZIP writer/reader, deflated entries are read via `DecompressionStream`);
nothing is uploaded. Import shows a summary first and lets you merge or replace lessons, profile and recordings.
**Keeping old files working** — `node tools/test/progress-file.mjs` runs in CI before every image build:
- `tests/fixtures/` holds frozen files from every format version; they must keep importing.
- The format lives in `public/assets/js/voortgang-format.js` (`VERSION`, `READERS`, `UPGRADES`). To change it:
  bump `VERSION`, add `UPGRADES[old]`, add a `tests/fixtures/v<new>-sample.leernl`. Raise `minReader` only if
  older pages would misread the file — otherwise they import what they know and ask to reload.
- Renamed a lesson or Zinnenmixer word? Add `old → new` to `public/data/aliases.json` (never remove entries).
  Imports and data already on devices are renamed automatically. The test fails when an id listed in
  `tests/known-ids.json` disappears without an alias; after adding lessons/words run it once with `--update`.

## Audio

See [`public/audio/README.md`](public/audio/README.md) for format, naming and the list of recordings currently needed.

**Recording in the browser (Opnamestudio, `/debug#studio`).** Instead of a long Audacity session: turn on the microphone
(raw — echo cancellation, noise suppression and auto gain are switched off; the page shows browser/system instructions
when the browser still reports processing), record a 5-second silent take (noise profile, once per session), then record
line by line — each take stops after ~0.8 s of silence, is trimmed to 100 ms before/after the voice and plays back.
Takes stay in that browser (IndexedDB `leernl-studio`, not part of the `.leernl` file) until **Download zip**:
`manifest.json`, `stilte/<session>.wav`, `audio/<group>/<slug>.nl.wav` (Dutch) or `<slug>.wav` (accent), raw 16-bit.
`python3 tools/audio/import_studio.py <zip>` makes the site files: noise reduction like Audacity's (silent take as
profile; 12 dB, sensitivity 6, smoothing 0, Reduce), loudness matched per take by the K-weighted (LUFS-style) level
of the voiced part to the existing files, peaks above −1 dBFS caught by a short limiter, 44.1 kHz mono MP3 112 kbps,
plus a measurement report. Existing files are skipped unless `--force`. In the studio, scroll or swipe the list of
lines; past the last line it goes on to the next set (and before the first, to the previous one).

**Rule: check the balance of every audio batch.** Before pushing recordings, run
`python3 tools/audio/loudness_check.py "public/audio/<folder>/*.mp3" …` for the new folders and the ones they are
played next to. Every file should sit within about ±1 dB of its neighbours, the batch median within ~1 dB of the site
(≈ −20.5). Fix outliers (re-process, or ask for a retake) and report the numbers with the push.

**Rule: rate every audio batch.** Then run `python3 tools/audio/review.py rate`: it measures new or changed files
(unchanged ones keep their status) and writes `public/data/audio-review.json`. Files where something may be off
(cut-off start/end, noise, much louder/softer than their set, too short/long for the text) are listed on
`/debug` › **Controleren** with a control sample from the same set and voice. There you mark them *Goed* or
*Opnieuw*; *Opnieuw* lines show up in the Opnamestudio as the set "Opnieuw opnemen". **Exporteer** gives a text file
for `review.py apply <file>`, which stores the marks for good (`review.py ok <path>` = Claude checked it and it's fine).
The studio also shows how many lines you've recorded that aren't on the site yet. The zip only holds takes that aren't on the site yet (a take counts as on the site once it was exported and the site's file is newer than that export; **Ruim op** deletes those takes and unused silent takes from the browser). The studio's **Download zip** also carries the marks
(`beoordeling.txt`), so one zip has both; `import_studio.py` applies them first, overwrites lines marked *Opnieuw*
with their new take (no `--force` needed) and then runs `review.py rate` on what it wrote.

## Credits

All texts, exercises, drawings and recordings in this project are made for it. From the teaching methods
below we follow the approach (order of topics, way of practising) — not their texts or images. This project
is not affiliated with or endorsed by any of them. The same list is on the site at `/bronnen`.

**Rule for contributors:** whenever a new source is used (for content, rules, design or code), add it here
*and* to `public/bronnen.php` in the same commit.

### Learning Dutch
- *TaalCompleet A1 — Nederlands voor anderstaligen*, KleurRijker B.V., 2016, ISBN 978-94-90807-22-1 ([taalcompleet.nl](https://www.taalcompleet.nl/)) — order of themes/topics in Thema 1–8, the general approach (level 0 → A1), and the outline of eight themes with their number of lessons (`data/boek.json`, used to spread the milestones; no titles or texts copied).
- [nt2taalmenu.nl](https://nt2taalmenu.nl/) — Dutch-as-a-second-language practice material, used as a guide for topics and level (A1–A2); its A2 grammar list guides the order of grammar in A2.
- Eindtermen KNM inburgeringsexamen (herzien 2024), *Staatscourant* 2024, 15802 ([officielebekendmakingen.nl](https://zoek.officielebekendmakingen.nl/stcrt-2024-15802.pdf)) — the eight KNM themes (work, social conduct, housing, health, history/geography and transport, agencies, the state, education) that the A2 themes follow. A2 is not based on a textbook; all A2 texts are our own.
- [inburgering.org](https://inburgering.org/nl/inburgering-a2) (an exam-practice site, not official) — the pass marks of the A2 inburgering exams (reading and listening 18 of 25, KNM 28 of 40), used to set the toets pass mark at 72%, and the question counts of the Examen A2 parts (Lezen 25, Luisteren 25, KNM 40). DUO sets the real cut-off per exam version.
- [Inburgeren.nl (DUO) — Taalexamens A2, B1 en B2](https://www.inburgeren.nl/en/taking-the-integration-exam/content-exams-a2-b1-b2.jsp) — the parts and times of the A2 exam that our Examen A2 follows (Lezen 65 min, Luisteren 45 min, Spreken 35 min on a computer; Schrijven 4 tasks in 40 min), and KNM in 45 minutes. Our exam texts and questions are our own; not affiliated with or endorsed by DUO.
- Health care in the Netherlands (Thema 5): [thuisarts.nl — In case of emergency](https://www.thuisarts.nl/dutch-healthcare/in-case-of-emergency) (112, your GP on weekdays, the huisartsenpost in evenings, nights, weekends and holidays) and Rijksoverheid, [Waar kan ik medicijnen kopen?](https://www.rijksoverheid.nl/vraag-en-antwoord/geneesmiddelen/waar-kan-ik-medicijnen-kopen) (prescription medicine only at the pharmacy; some medicine without prescription at the drugstore or other shops).
- Shop opening hours (Thema 6): Rijksoverheid, [Wat zijn de openingstijden voor winkels?](https://www.rijksoverheid.nl/onderwerpen/ondernemen-en-innovatie/vraag-en-antwoord/wat-zijn-de-openingstijden-voor-winkels-op-doordeweekse-dagen-en-op-zaterdag) (Winkeltijdenwet: 6:00–22:00 on weekdays and Saturday; Sunday opening differs per municipality).
- Housing (A2 Thema 12): Rijksoverheid, [Mag de verhuurder een waarborgsom vragen?](https://www.rijksoverheid.nl/vraag-en-antwoord/woning-huren/woning-huren-waarborgsom) (deposit at most two months' basic rent for contracts since July 1, 2023; paid back within 14 days, or the rest within 30 days after costs), [Hoe zeg ik de huur van mijn woning op?](https://www.rijksoverheid.nl/vraag-en-antwoord/woning-huren/huur-opzeggen-woning) and [Het Juridisch Loket — huur opzeggen](https://www.juridischloket.nl/wonen-en-buren/huurwoning/huur-opzeggen/) (tenant's notice = payment period, usually one month, never more than three), and [Hoe kan ik mijn verhuizing doorgeven aan de gemeente?](https://www.rijksoverheid.nl/vraag-en-antwoord/gemeenten/hoe-kan-ik-mijn-verhuizing-doorgeven-aan-de-gemeente) (from 4 weeks before to 5 days after the move; BRP; fine up to €325). Waste sorting differs per municipality; the lesson follows the gemeente Groningen (rules sent by Karst, checked against [Haal alles uit je afval](https://gemeente.groningen.nl/file/haal-alles-uit-je-afval-afval-scheiden) and the [Afvalstoffenverordening gemeente Groningen 2024](https://zoek.officielebekendmakingen.nl/gmb-2024-63545.pdf): plastic, metal packaging and drink cartons go with the general waste and are sorted out later; kca-box for small chemical waste).
- Health (A2 Thema 13): Rijksoverheid, [eigen risico](https://www.rijksoverheid.nl/vraag-en-antwoord/zorgverzekering/eigen-risico-zorgverzekering) (€ 385 in 2026, € 400 from 2027; no eigen risico for the GP, huisartsenpost, midwife/maternity care; none under 18), [verzekeringsplicht](https://www.rijksoverheid.nl/wetten-en-regelingen/productbeschrijvingen/verzekeringsplicht-zorgverzekering), [zorgverzekering bij werken in Nederland](https://www.rijksoverheid.nl/vraag-en-antwoord/immigratie-naar-nederland/moet-ik-een-zorgverzekering-afsluiten-als-ik-in-nederland-ga-werken) (within 4 months), [misverstanden zorgverzekering](https://www.rijksoverheid.nl/vraag-en-antwoord/zorgverzekering/misverstanden-zorgverzekering) (switching dates; SEH counts toward eigen risico), [huisartsenpost en spoedeisende hulp](https://www.rijksoverheid.nl/vraag-en-antwoord/eerstelijnszorg/huisartsenpost-spoedeisende-hulp) (call the huisartsenpost before the SEH, except when life-threatening → 112), [tandartskosten](https://www.rijksoverheid.nl/vraag-en-antwoord/zorgverzekering/krijg-ik-tandartskosten-vergoed) (adults: check-up not in the basic package); Autoriteit Persoonsgegevens, [Beleidsregels De zieke werknemer](https://zoek.officielebekendmakingen.nl/stcrt-2016-21703.pdf) (an employer may ask the expected duration, not what's wrong or what caused it); pay during sickness: Rijksoverheid, [Hoeveel loon krijg ik doorbetaald als ik ziek ben?](https://www.rijksoverheid.nl/vraag-en-antwoord/ziekteverzuim-van-het-werk/hoeveel-loon-krijg-ik-doorbetaald-als-ik-ziek-ben), [Het Juridisch Loket — loondoorbetaling bij ziekte](https://www.juridischloket.nl/werk-en-inkomen/ziekte-en-zwangerschap/loondoorbetaling-bij-ziekte/) and [UWV — loondoorbetaling tijdens ziekte](https://www.uwv.nl/particulieren/ziek/ziek-met-werkgever/inkomen-tijdens-ziekte/detail/loondoorbetaling-tijdens-ziekte) (up to 2 years, at least 70%, at least minimum wage in year 1, wachtdagen, cao).
- Work (A2 Thema 14): Rijksoverheid, [bedragen minimumloon 2027](https://www.rijksoverheid.nl/themas/werk/minimumloon/bedragen-minimumloon/bedragen-minimumloon-2027) (€ 15,29 gross per hour from 1 January 2027, 21+), [vakantiedagen](https://www.rijksoverheid.nl/vraag-en-antwoord/vakantiedagen-en-vakantiegeld/op-hoeveel-vakantiedagen-heb-ik-recht) (4 × weekly hours) and [vakantiegeld](https://www.rijksoverheid.nl/vraag-en-antwoord/vakantiedagen-en-vakantiegeld/hoe-hoog-is-mijn-vakantiegeld) (paid at least once a year), Ondernemersplein, [vakantiegeld](https://ondernemersplein.overheid.nl/personeel/arbeidsvoorwaarden/vakantiegeld) (at least 8%, usually May/June) and [vakantierecht](https://ondernemersplein.overheid.nl/wetten-en-regels/vakantierecht/) (legal days may not be paid out), Rijksoverheid, [betaald ouderschapsverlof](https://www.rijksoverheid.nl/vraag-en-antwoord/ouderschapsverlof/wanneer-heb-ik-recht-op-betaald-ouderschapsverlof) (26 weeks, 9 paid at 70% of daily wage via UWV in the first year), [ongelijke behandeling bij sollicitatie of op het werk](https://www.rijksoverheid.nl/vraag-en-antwoord/gelijke-behandeling-op-het-werk/wat-kan-ik-doen-als-ik-ongelijk-behandeld-word-bij-een-sollicitatie-of-op-het-werk) and [klacht bij het College voor de Rechten van de Mens](https://www.rijksoverheid.nl/wetten-en-regelingen/productbeschrijvingen/klacht-indienen-over-discriminatie-bij-het-college-voor-de-rechten-van-de-mens) (Discriminatie.nl, 0800-0880), Ondernemersplein, [inschrijven bij KVK](https://ondernemersplein.overheid.nl/inschrijven-bij-kvk/) and [aan de slag als zzp'er](https://ondernemersplein.overheid.nl/bedrijf-starten/starten-als-zzper/aan-de-slag-als-zzper-of-freelancer/).
- Agencies and money (A2 Thema 15): RDW, [rijden met een buitenlands rijbewijs](https://www.rdw.nl/het-rijbewijs/buitenlands-rijbewijs/rijden-met-een-buitenlands-rijbewijs) and [omwisselen](https://www.rdw.nl/het-rijbewijs/buitenlands-rijbewijs/buitenlands-rijbewijs-omwisselen) (non-EU license valid 185 days; otherwise CBR exams), Rijksoverheid, [omwisselen voor een Nederlands rijbewijs](https://www.rijksoverheid.nl/vraag-en-antwoord/rijbewijs/kan-ik-mijn-buitenlandse-rijbewijs-omwisselen-voor-een-nederlands-rijbewijs); Gemeente Den Haag, [rijbewijs buiten EU omwisselen](https://www.denhaag.nl/nl/rijbewijs/rijbewijs-buiten-eu-eer-of-zwitserland-omwisselen/) (passport photo max 6 months old); traffic fines: [om.nl/verkeer](https://om.nl/verkeer), [Het Juridisch Loket — bezwaar verkeersboete](https://www.juridischloket.nl/politie-en-justitie/verkeersovertredingen/bezwaar-verkeersboete/) (6 weeks, no payment during appeal) and [Kamerstuk 29 279 nr. 835](https://zoek.officielebekendmakingen.nl/kst-29279-835.pdf) (8 weeks to pay; +50%, then +100%); the example letter's layout was modelled on a real letter Karst shared, with all names, numbers and amounts made up; Belastingdienst, [Heb ik recht op toeslag?](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen) (four toeslagen); De Nederlandsche Bank, [tips om nepsites en telefoontjes te herkennen](https://www.dnb.nl/betrouwbare-financiele-sector/tips-om-nepsites-verdachte-mails-en-telefoontjes-te-herkennen) and Rijksoverheid, [neptelefoontje (spoofing)](https://www.rijksoverheid.nl/vraag-en-antwoord/identiteitsfraude/wat-kan-ik-doen-bij-een-raar-of-nep-telefoontje-spoofing); Consumentenbond, [aansprakelijkheidsverzekering](https://www.consumentenbond.nl/aansprakelijkheidsverzekering/vergelijker) (not required); police: [Rijksoverheid contactgids politie](https://www.rijksoverheid.nl/contact/contactgids/politie) (112 / 0900-8844) and [Het Juridisch Loket — aangifte doen](https://www.juridischloket.nl/politie-en-justitie/aangifte/aangifte-doen/).
- School and raising children (A2 Thema 16): Rijksoverheid, [leerplicht en kwalificatieplicht](https://www.rijksoverheid.nl/onderwerpen/leerplicht/leerplicht-en-kwalificatieplicht) (5–16, then up to 18 without a startkwalificatie), [vrijwillige ouderbijdrage](https://www.rijksoverheid.nl/vraag-en-antwoord/financiering-onderwijs/is-de-vrijwillige-ouderbijdrage-op-de-basisschool-en-middelbare-school-verplicht) (voluntary; every child may join), [kosten basisschool](https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/basisonderwijs/kosten-basisschool-kind), [soorten kinderopvang](https://www.rijksoverheid.nl/vraag-en-antwoord/kinderopvang/soorten-kinderopvang), [buitenlands diploma waarderen of erkennen](https://www.rijksoverheid.nl/vraag-en-antwoord/onderwijs-en-internationalisering/hoe-laat-ik-mijn-buitenlandse-diploma-in-nederland-waarderen-of-erkennen) and [nieuwe Wet inburgering](https://www.rijksoverheid.nl/onderwerpen/inburgeren-in-nederland/nieuwe-wet-inburgering) (B1 within 3 years, PIP); Nuffic, [credential evaluation via IDW](https://nuffic.nl/en/subjects/diploma/credential-evaluation); Gemeente Utrecht, [kinderopvang](https://www.utrecht.nl/kinderopvang); Staatsblad 2007, 145 ([wet tegen geweld in de opvoeding](https://zoek.officielebekendmakingen.nl/stb-2007-145.pdf), article 1:247 BW).
- Getting around (A2 Thema 17): [OVpay](https://www.ovpay.nl/) and [Treinreiziger.nl — OV-chipkaart stops end of 2027](https://www.treinreiziger.nl/nieuwe-ov-pas-is-nu-beschikbaar-eind-2027-definitief-einde-van-ov-chipkaart/) (check in and out with the same card); Rijksoverheid, [fietsverlichting en reflectie](https://www.rijksoverheid.nl/vraag-en-antwoord/fiets/wat-zijn-de-regels-voor-fietsverlichting-en-reflectie-op-een-fiets) (white/yellow front, red rear, no blinking, reflectors) and [Hart van Nederland — fietsboetes 2027](https://www.hartvannederland.nl/infrastructuur/verkeer/artikelen/fietsboetes-2027-appen-op-fiets-duurder) (holding a phone while cycling); CBS, [Woonplaatsen in Nederland 2025](https://www.cbs.nl/nl-nl/cijfers/detail/86097NED) (provinces and capitals); KNMI, [waarschuwingen](https://www.knmi.nl/kennis-en-datacentrum/uitleg/knmi-waarschuwingen) (code geel/oranje/rood); Rijksoverheid, [nationale herdenkingen](https://www.rijksoverheid.nl/onderwerpen/tweede-wereldoorlog/nationale-herdenkingen) (4 May, two minutes of silence 20:00–20:02) and [nieuws.nl — vlagprotocol 4 en 5 mei](https://nieuws.nl/entertainment/vlagprotocol-4-en-5-mei-zo-hang-je-de-vlag-volgens-de-regels) (half-mast; Liberation Day not always a day off); speed limits and seat belts reuse the RVV 1990 credits of the theory page.
- Living together (A2 Thema 18): Rijksoverheid, [officiële feestdagen](https://www.rijksoverheid.nl/onderwerpen/arbeidsovereenkomst-en-cao/vraag-en-antwoord/officiele-feestdagen) (2027 dates; no legal right to a day off) and [vuurwerk](https://www.rijksoverheid.nl/themas/recht-veiligheid-en-defensie/vuurwerk/maatregelen-voor-minder-gewonden-en-schade-door-vuurwerk) (consumer fireworks ban since August 1, 2026); Rijksoverheid, [artikel 1 Grondwet uitgebreid](https://www.rijksoverheid.nl/actueel/nieuws/2023/01/17/non-discriminatiegronden-grondwet-uitgebreid-met-handicap-en-seksuele-gerichtheid) (Stb. 2023, 62); Rijksoverheid, [wie mag stemmen](https://www.rijksoverheid.nl/themas/familie-zorg-en-gezondheid/achttien-jaar-worden/vraag-en-antwoord/verkiezingen/wie-mag-stemmen) and [waar kan ik stemmen](https://www.rijksoverheid.nl/themas/overheid-en-democratie/verkiezingen/vraag-en-antwoord/verkiezingen/waar-kan-ik-stemmen) (March 17, 2027); [Parlement.com — kiesrecht](https://www.parlement.com/kiesrecht) (non-Dutch residents in municipal elections); Rijksoverheid, [zetelverdeling parlement](https://www.rijksoverheid.nl/onderwerpen/parlement/zetelverdeling-parlement) (150 and 75 seats); Rijksoverheid, [kopen op afstand](https://www.rijksoverheid.nl/onderwerpen/bescherming-van-consumenten/vraag-en-antwoord/kopen-op-afstand-wat-is-belangrijk-om-te-weten) (14 days to change your mind).; [NOS — Taalunie over genderbewust taalgebruik](https://nos.nl/l/2441838) and [Neerlandistiek — non-binaire voornaamwoorden](https://neerlandistiek.nl/2023/06/de-leesbaarheid-van-non-binaire-voornaamwoorden) (die/hen/hun, recognized by the Taalunie in 2022; note in 1.6 and box in 18.3).
- Can't Dutch This — in-person A1 course (2025). Thema 9 *Alles op een rij* (the A1 review after the exam; the former review track H1–H5) is inspired by the approach of the course's Moduleboek: the same topics in the same order (lessons 1–7 and the bonus pages), with our own sentences and exercises; not affiliated with or endorsed by Can't Dutch This.
- [AllePeilingen.com](https://www.allepeilingen.com/) (data: [Wikipedia](https://nl.wikipedia.org/wiki/Peilingen_voor_de_Tweede_Kamerverkiezingen), CC BY-SA) — the live poll average and last election result in lesson 10.3, read by `includes/live.php` a few times a day; not affiliated with or endorsed by AllePeilingen.com.
- Rijksoverheid, [Bedragen minimumloon](https://www.rijksoverheid.nl/onderwerpen/minimumloon/bedragen-minimumloon) — the live minimum wage table in lesson 10.4 (read once a day; snapshot in `data/live/`). Course material is not published here.

### Car theory exam (`theorie.php`, concept)
- Reglement verkeersregels en verkeerstekens 1990 (RVV 1990) — [wetten.overheid.nl](https://wetten.overheid.nl/BWBR0004825/)
- CBR — exam format (50 questions, 30 minutes, 44 to pass) — [cbr.nl](https://www.cbr.nl/). No CBR questions or pictures are used.
- Rijksoverheid / Openbaar Ministerie — alcohol limits and novice drivers.
- Tennessee Code Annotated, title 55 (§ 55-8-110, -118, -128, -129, -131, -132, -134, -152, -160; § 55-10-401) — [law.justia.com](https://law.justia.com/codes/tennessee/title-55/chapter-8/), [tn.gov](https://www.tn.gov/) — optional comparison.
- United States (general) — [NHTSA](https://www.nhtsa.gov/) (BAC limits, Move Over laws), [IIHS](https://www.iihs.org/research-areas/speed/speed-limit-laws) (maximum speed limits), Education Week (school bus laws in all 50 states), state vehicle codes (e.g. Utah § 41-6a-901, Washington RCW 46.61.570) — optional comparison.
- Canada — [Ontario MTO Driver's Handbook](https://www.ontario.ca/document/official-mto-drivers-handbook) and Highway Traffic Act s.128, Manitoba Driver's Handbook, House of Commons Justice Committee (BAC tiers), [SAAQ](https://saaq.gouv.qc.ca/) (Quebec), CCSA — optional comparison.
- United Kingdom — [The Highway Code](https://www.gov.uk/guidance/the-highway-code) (rules 146, 163, 219, 243, 268, H2), [gov.uk/drink-drive-limit](https://www.gov.uk/drink-drive-limit), [gov.uk/speed-limits](https://www.gov.uk/speed-limits) — optional comparison.
- Ireland — [Road Traffic (Traffic and Parking) Regulations 1997](https://revisedacts.lawreform.ie/eli/1997/si/182/revised/en/html) (arts. 8, 10, 36), [gov.ie](https://www.gov.ie/), [rsa.ie](https://www.rsa.ie/) — optional comparison.
- Australia — [National Transport Commission: Australian Road Rules](https://www.ntc.gov.au/laws-and-regulations/australian-road-rules), [NSW Road Rules 2014](https://legislation.nsw.gov.au/view/html/inforce/current/sl-2014-758), [nsw.gov.au](https://www.nsw.gov.au/driving-boating-and-transport), [mylicence.sa.gov.au](https://mylicence.sa.gov.au/), [health.gov.au](https://www.health.gov.au/) — optional comparison.
- New Zealand — [Land Transport (Road User) Rule 2004](https://www.legislation.govt.nz/secondary-legislation/pco-drafted/2004/427/en/latest/), [NZTA Road Code](https://www.nzta.govt.nz/roadcode/), transport.govt.nz, police.govt.nz — optional comparison.

### Dictionary, crossword and Duolingo import
- [FreeDict](https://freedict.org/) Dutch–English dictionary (nld-eng 0.2, from [github.com/freedict/fd-dictionaries](https://github.com/freedict/fd-dictionaries)) — GNU General Public License 2.0 or later. Converted to `public/data/freedict-nl-en.json` by `tools/build_dictionary.py`; that file stays under the GPL. Used as the fallback part of the dictionary after our own lesson words.
- [duome.eu](https://duome.eu/) — unofficial Duolingo statistics site. The progress page asks it for a learner's own public word list (`public/duome.php`); only words marked as learned are kept, on the device. Not affiliated with duome.eu or Duolingo. Duolingo's audio is never used.
- Crossword clues (`data/kruiswoord.json`) are written for this site.

### Songs (`liedjes.php`)
- [LRCLIB](https://lrclib.net/) — free, open lyrics library (synced + plain). Lyrics are loaded live in the visitor's browser and never stored on this site; LRCLIB's lyrics are crowd-sourced. Not affiliated.
- YouTube — videos play in YouTube's own privacy-enhanced player (youtube-nocookie.com); optional search through the YouTube Data API v3. Not affiliated with YouTube or the artists/labels.
- Song background notes and language tips (`data/liedjes.json`) are written for this site; no lyrics are stored there.

### Station game "Op tijd!"
- Utrecht Centraal — the map is a simplified drawing inspired by the real platform layout. Announcements are our own recordings; the chime is an original synthesized sound. Not affiliated with NS or ProRail.
- Timetables — real minutes past the hour, platforms (spoor/perron) and stop-to-stop times from [9292](https://9292.nl/) (departure boards of 15 December 2026 for Utrecht Centraal and Groningen, the Qbuzz bus 3 and U-OV tram 20/21 routes). Stop orders from [Transit](https://transitapp.com/) and [findit.city](https://findit.city/). The game repeats these times every hour; changes, delays and cancellations in the game are made up.
- Train line numbers — the NS line numbers of the 2027 timetable (from 13 December 2026), from NS's [line number list](https://ocp.ns.nl/caas/v1/media/195582/data/1947740bc771f6d9e7c9e97a18053f49/lijnnummers-2027-download.pdf). The random journeys use its full stop order for the lines they ride (IC5, IC6, ICD7, S56, S61, IC27–IC32, S81).
- Amusement parks — how to get there from the parks' own pages ([Walibi Holland](https://www.walibi.nl/en/route): bus 247 Walibi Express from Harderwijk; [Efteling](https://www.efteling.com/nl/adres-route/openbaar-vervoer)) and from [9292](https://9292.nl/) (16 December 2026): Harderwijk bus station stop letters, the 's-Hertogenbosch buses 531, 136 and 330 to the Efteling (531 with its real stops and times), and the departure minutes, travel times and platforms of the trains the random journeys use. Bus 247 only runs in the park season, so its stops come from [Wikipedia](https://en.wikipedia.org/wiki/Harderwijk_railway_station) and its stop letter and times are estimates. Not affiliated with Walibi, Efteling, Arriva, RRReis, Bravo, NS or 9292.
- Schiphol — simplified drawing inspired by the real piers (B–H, M; Schengen and non-Schengen areas, as described on [schiphol.nl](https://news.schiphol.com/how-your-gate-number-is-selected/)). Flight numbers are real KLM and Transavia numbers (checked on [schiphol.nl departures](https://www.schiphol.nl/en/departures/) and airline route lists); gates, times and announcements are made up for the game; the chime is original. Not affiliated with Royal Schiphol Group or any airline.
- Groningen bus station — simplified drawing inspired by the new bus station on the south side of Groningen Hoofdstation, opened 28 June 2026 ([Provincie Groningen](https://www.provinciegroningen.nl/actueel/nieuws/nieuwsartikel/opening-nieuwe-busstation/), [Groningen Spoorzone](https://www.groningenspoorzone.nl/nieuws/nieuw-busstation-opent-deze-zomer-aan-de-zuidzijde-hoofdstation)). Real Qbuzz line numbers and destinations ([OV-bureau Groningen Drenthe, dienstregeling 2026](https://www.ovbureau.nl/wp-content/uploads/2026/02/Vrijgave-definitieve-hoofdlijnen-dienstregeling-2026.pdf), [Transit](https://transitapp.com/en/region/netherlands/qbuzz)); stops follow the real station where known (A1, A3, A6, B5), the rest and the timetable are made up. Not affiliated with Qbuzz or OV-bureau Groningen Drenthe.
- Amsterdam metro 52 (Noord/Zuidlijn) and Utrecht tram 22 (Uithoflijn) — real stop names in the real order ([Wikipedia: Line 52](https://en.wikipedia.org/wiki/Line_52_(Amsterdam_Metro)), [Utrecht University: tram 22](https://www.uu.nl/en/in-the-media/festive-start-of-tram-22)); station drawings, timings and announcements are our own; trams 20, 21 and 22 as described on [Wikipedia: Utrechtse sneltram](https://en.wikipedia.org/wiki/Utrechtse_sneltram). Not affiliated with GVB, U-OV or Qbuzz.

### Design and code
- [Material 3 Expressive](https://m3.material.io/) — design language, rebuilt in plain CSS
- Fonts: [Roboto Flex](https://github.com/googlefonts/roboto-flex) — SIL Open Font License 1.1
- Icons: [Material Symbols](https://github.com/google/material-design-icons) — Apache 2.0
- Noise reduction in `tools/audio/import_studio.py` is inspired by the approach of [Audacity](https://www.audacityteam.org/)'s Noise Reduction effect (GPL) — our own Python implementation of the method, no Audacity code
- Tools (not shipped): Pillow, fontTools, pyloudnorm, FFmpeg, Playwright, NumPy, [wordfreq](https://github.com/rspeer/wordfreq) (filters broken translations when building the dictionary file)
