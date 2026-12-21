<?php
/**
 * /debug — NOT linked anywhere (noindex). For the author and for testing:
 *  - points & milestones: add/remove points, force milestones open, reset;
 *  - lessons: mark lessons done / not done (the old "cheat" buttons live here now);
 *  - recordings (was /opnames.php): every audio file the site expects, per page/lesson and per version
 * (Dutch without accent / English accent), whether it exists yet, and a downloadable
 * recording script (?script=1) with only the missing lines.
 */
declare(strict_types=1);
require __DIR__ . '/../includes/layout.php';

$themes = load_json('themes.json') ?? not_found();

$VARIANTS = [
    'native' => ['nl' => 'Zonder accent', 'en' => 'Dutch, no accent — for listening', 'suffix' => 'nl', 'icon' => 'hearing'],
    'accent' => ['nl' => 'Met accent', 'en' => 'English accent — for repeating', 'suffix' => 'accent', 'icon' => 'record_voice_over'],
];

// Collect groups: pronunciation page first, then lessons.
$groups = [];
$groups[] = ['id' => 'landing', 'title' => 'Startpagina · Landing page', 'needs' => landing_audio_needs()];
$uitspraak = load_json('uitspraak.json');
if ($uitspraak) {
    $groups[] = ['id' => 'uitspraak', 'title' => 'Uitspraak · Pronunciation page (sound + example word)', 'needs' => uitspraak_audio_needs($uitspraak)];
    $groups[] = ['id' => 'letters', 'title' => 'Letters · Letter names for "Spel je naam"', 'needs' => letters_audio_needs($uitspraak)];
    $groups[] = ['id' => 'klanken', 'title' => 'Klanken · Words for the sound drill "Wat hoor je?"', 'needs' => drill_audio_needs($uitspraak)];
}
$station = load_json('station.json');
if ($station) {
    $titles = ['station' => 'Op tijd! · Treinstation: train announcements + numbers 0–59 (announcer voice; say a = "aa", b = "bee")',
               'schiphol' => 'Op tijd! · Schiphol: airport announcements (announcer voice)',
               'metro' => 'Op tijd! · Metro (and tram): announcements inside the vehicle',
               'tram' => 'Op tijd! · Tram: stop names and tram phrases',
               'bus' => 'Op tijd! · Buses (Groningen 3, Harderwijk, \'s-Hertogenbosch): stop names and bus phrases'];
    foreach (station_audio_groups($station) as $folder => $needs) {
        $groups[] = ['id' => $folder, 'title' => $titles[$folder] ?? ('Op tijd! · ' . $folder), 'needs' => $needs];
    }
}
foreach ($themes['themes'] as $theme) {
    foreach ($theme['lessons'] as $meta) {
        $lesson = load_json('lessons/' . $meta['id'] . '.json');
        if ($lesson) {
            $groups[] = ['id' => $meta['id'], 'title' => $meta['number'] . ' ' . $meta['nl'], 'needs' => lesson_audio_needs($lesson)];
        }
    }
}

$total = 0;
$done = 0;
foreach ($groups as &$g) {
    foreach ($g['needs'] as $variant => $items) {
        $rows = [];
        foreach ($items as $slug => $text) {
            $exists = is_file(AUDIO_DIR . '/' . audio_file($g['id'], $slug, $variant));
            $rows[] = ['text' => $text, 'slug' => audio_name((string)$slug), 'file' => basename(audio_file($g['id'], $slug, $variant)), 'exists' => $exists,
                       'mtime' => $exists ? filemtime(AUDIO_DIR . '/' . audio_file($g['id'], $slug, $variant)) : 0,
                       'url' => '/audio/' . audio_file($g['id'], $slug, $variant)];
            $total++;
            $done += $exists ? 1 : 0;
        }
        $g['rows'][$variant] = $rows;
    }
}
unset($g);

// CLI for tools/audio/review.py: `php public/debug/index.php lines` → every expected line as JSON.
if (PHP_SAPI === 'cli' && ($argv[1] ?? '') === 'lines') {
    $out = [];
    foreach ($groups as $g) {
        foreach ($g['rows'] ?? [] as $variant => $rows) {
            foreach ($rows as $r) { $out[] = ['group' => $g['id'], 'title' => $g['title'], 'variant' => $variant, 'slug' => $r['slug'], 'text' => $r['text'], 'path' => audio_file($g['id'], $r['slug'], $variant), 'exists' => $r['exists']]; }
        }
    }
    echo json_encode($out, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

// Plain-text recording script with only the missing lines.
if (isset($_GET['script'])) {
    $all = $_GET['script'] === 'all';
    header('Content-Type: text/plain; charset=utf-8');
    header('Content-Disposition: attachment; filename="opnamescript' . ($all ? '-alles' : '') . '.txt"');
    echo "OPNAMESCRIPT · RECORDING SCRIPT — " . ($all ? "EVERYTHING (re-record all)" : "only lines that are still missing") . "\n";
    echo "Make one recording per block and name the file as shown after the arrow.\n";
    echo "Each block says which VOICE to use:\n";
    echo "  VOICE: DUTCH  = natural Dutch, no accent (used where they LISTEN)\n";
    echo "  VOICE: ACCENT = Dutch with a strong English accent (used where they REPEAT)\n";
    echo "Read the lines in order, about 1 second of silence between lines.\n";
    echo "Reading the === titles aloud is fine, they get skipped.\n";
    foreach ($groups as $g) {
        foreach ($VARIANTS as $variant => $v) {
            $missing = array_values(array_filter($g['rows'][$variant] ?? [], fn($r) => $all || !$r['exists']));
            if (!$missing) {
                continue;
            }
            $voice = $variant === 'native' ? 'VOICE: DUTCH (no accent)' : 'VOICE: ACCENT (English accent)';
            echo "\n=== {$g['title']} — {$voice} — " . count($missing) . " lines → {$g['id']}-{$v['suffix']}.wav ===\n";
            foreach ($missing as $i => $r) {
                printf("%3d. %s\n", $i + 1, $r['text']);
            }
        }
    }
    exit;
}

$lessonList = [];
foreach ($themes['themes'] as $t) {
    foreach ($t['lessons'] as $l) {
        if (!empty($l['ready'])) $lessonList[] = ['id' => $l['id'], 'number' => $l['number'], 'nl' => $l['nl'], 'theme' => theme_label($t)];
    }
}
// Recording studio: every line the site expects, per group and voice (the studio records them one by one)
$studio = [];
foreach ($groups as $g) {
    $lines = [];
    foreach ($VARIANTS as $variant => $v) {
        foreach ($g['rows'][$variant] ?? [] as $r) { $lines[] = [$variant, $r['slug'], $r['text'], $r['exists'] ? $r['mtime'] : 0]; }   // 4th = file time (0 = missing)
    }
    if ($lines) { $studio[] = ['id' => $g['id'], 'title' => $g['title'], 'lines' => $lines]; }
}

// Review list (tools/audio/review.py → data/audio-review.json): flagged / redo / approved recordings with their
// line text and a control sample of the same set and voice, for /debug › Controleren.
$review = load_json('audio-review.json') ?? ['files' => [], 'controls' => [], 'reasons' => []];
$lineOf = [];
foreach ($groups as $g) {
    foreach ($g['rows'] ?? [] as $variant => $rows) {
        foreach ($rows as $r) { $lineOf[audio_file($g['id'], $r['slug'], $variant)] = ['group' => $g['id'], 'title' => $g['title'], 'variant' => $variant, 'slug' => $r['slug'], 'text' => $r['text']]; }
    }
}
$reviewItems = [];
foreach ($review['files'] as $path => $e) {
    if (!in_array($e['status'], ['check', 'redo', 'ok-user', 'ok-claude'], true) || !isset($lineOf[$path])) { continue; }
    $L = $lineOf[$path];
    $ctrl = $review['controls'][$L['group'] . '|' . $L['variant']] ?? null;
    $reviewItems[] = $L + ['path' => $path, 'hash' => $e['hash'], 'status' => $e['status'], 'reasons' => $e['reasons'] ?? [], 'dloud' => $e['dloud'] ?? 0,
        'note' => $e['note'] ?? '', 'control' => $ctrl && isset($lineOf[$ctrl]) ? ['path' => $ctrl, 'text' => $lineOf[$ctrl]['text']] : null];
}
$reviewOpen = count(array_filter($reviewItems, fn($i) => $i['status'] === 'check'));

page_start('Debug', ['back' => '/', 'noindex' => true,
    'styles' => ['/assets/css/lesson.css', '/assets/css/debug.css'],
    'scripts' => ['/assets/js/debug.js', '/assets/js/voortgang-format.js', '/assets/js/studio.js', '/assets/js/review.js']]);
?>
  <main id="main" class="debug" data-lessons="<?= h(json_encode($lessonList, JSON_UNESCAPED_UNICODE)) ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow"><?= icon('bug_report') ?> Debug · Voor de maker</p>
        <h1 class="display-small">Debug</h1>
        <p class="body-large en">Only for testing. Everything here changes this browser only.</p>
      </div>
    </section>

    <div class="container">
      <div class="dbg-tabs" role="tablist" aria-label="Debug">
        <button type="button" class="dbg-tab state-layer" role="tab" id="tab-cheats" data-tab="cheats" aria-controls="panel-cheats" aria-selected="true"><?= icon('lock_open') ?><span><span lang="nl">Cheats</span> <span class="dbg-tab__en">Points · lessons</span></span></button>
        <button type="button" class="dbg-tab state-layer" role="tab" id="tab-studio" data-tab="studio" aria-controls="panel-studio" aria-selected="false" tabindex="-1"><?= icon('mic') ?><span><span lang="nl">Opnamestudio</span> <span class="dbg-tab__en">Record</span></span></button>
        <button type="button" class="dbg-tab state-layer" role="tab" id="tab-opnames" data-tab="opnames" aria-controls="panel-opnames" aria-selected="false" tabindex="-1"><?= icon('graphic_eq') ?><span><span lang="nl">Opnames</span> <span class="dbg-tab__en">Checklist · <?= $done ?>/<?= $total ?></span></span></button>
        <button type="button" class="dbg-tab state-layer" role="tab" id="tab-controle" data-tab="controle" aria-controls="panel-controle" aria-selected="false" tabindex="-1"><?= icon('hearing') ?><span><span lang="nl">Controleren</span> <span class="dbg-tab__en">Check · <span class="review-tab-count"><?= $reviewOpen ?></span></span></span></button>
      </div>
    </div>

    <div class="dbg-panel" id="panel-cheats" role="tabpanel" aria-labelledby="tab-cheats">
    <div class="container lesson-body dbg">
      <section class="card dbg-card" id="punten">
        <h2 class="title-large"><?= icon('star') ?> Punten · Points</h2>
        <p class="body-large dbg-total">…</p>
        <div class="dbg-row">
          <button type="button" class="btn btn--tonal btn--sm state-layer" data-add="100">+100</button>
          <button type="button" class="btn btn--tonal btn--sm state-layer" data-add="500">+500</button>
          <button type="button" class="btn btn--tonal btn--sm state-layer" data-add="1000">+1000</button>
          <button type="button" class="btn btn--tonal btn--sm state-layer" data-add="-100">−100</button>
          <button type="button" class="btn btn--text btn--sm state-layer" data-debug-reset>Debug-punten op 0 · Reset debug points</button>
        </div>
        <div class="dbg-row">
          <button type="button" class="btn btn--text btn--sm state-layer" data-clear-awarded>Verdiende punten wissen · Clear earned points</button>
          <button type="button" class="btn btn--text btn--sm state-layer" data-clear-seen>"Eerder gehaald" wissen · Forget reached-before (toasts show again)</button>
        </div>
      </section>

      <section class="card dbg-card" id="mijlpalen">
        <h2 class="title-large"><?= icon('emoji_events') ?> Mijlpalen forceren · Force milestones</h2>
        <p class="body-medium en">"Geforceerd" opens a milestone regardless of points. Milestones per theme are spread over the whole A1 book (data/boek.json); "≈" = estimated because that theme isn't built yet. Once reached, a milestone stays open.</p>
        <div class="dbg-row">
          <button type="button" class="btn btn--filled btn--sm state-layer" data-force-all><?= icon('lock_open') ?> Alles ontgrendelen · Unlock all</button>
          <button type="button" class="btn btn--text btn--sm state-layer" data-force-none>Forceren wissen · Clear forced</button>
        </div>
        <ul class="dbg-list dbg-milestones"></ul>
      </section>

      <section class="card dbg-card" id="lessen">
        <h2 class="title-large"><?= icon('school') ?> Lessen · Lessons</h2>
        <p class="body-medium en">Mark lessons done or not done (opens the next lesson in the chain). Done-by-debug lessons only give the lesson bonus.</p>
        <div class="dbg-row">
          <button type="button" class="btn btn--tonal btn--sm state-layer" data-lessons-all>Alles klaar · All done</button>
          <button type="button" class="btn btn--text btn--sm state-layer" data-lessons-none>Alles wissen · Clear all</button>
        </div>
        <ul class="dbg-list dbg-lessons"></ul>
      </section>
    </div>
    </div>

    <div class="dbg-panel" id="panel-studio" role="tabpanel" aria-labelledby="tab-studio" hidden>
    <section class="lesson-hero dbg-panel__hero" id="studio">
      <div class="container">
        <h2 class="display-small">Opnamestudio</h2>
        <p class="body-large en">Record the site's audio here, one line at a time — instead of a long session in Audacity.
          Each take stops by itself after a short silence and plays back right away. Takes stay in this browser until you export them as a zip
          (raw sound + a silent take for the noise profile); noise reduction and loudness are done when the zip is added to the site.</p>
      </div>
    </section>
    <div class="container lesson-body studio" data-studio="<?= h(json_encode($studio, JSON_UNESCAPED_UNICODE)) ?>">
      <p class="studio-unsupported card body-large" hidden>Recording needs a secure (https) connection and a browser with microphone support.</p>

      <section class="card dbg-card studio-step" id="studio-mic">
        <h2 class="title-large"><?= icon('mic') ?> 1 · Microfoon · Microphone</h2>
        <p class="body-medium en">The studio asks the browser for the <b>raw</b> microphone: no noise suppression, no echo cancellation, no automatic volume.
          Use the same microphone every session, so all recordings sound alike.</p>
        <div class="studio-row">
          <button type="button" class="btn btn--filled state-layer studio-mic-on"><?= icon('mic') ?> Microfoon aan · Turn on microphone</button>
          <label class="studio-field" hidden><span class="label-large">Microfoon · Microphone</span> <select class="text-field studio-device"></select></label>
        </div>
        <ul class="studio-checks body-medium" hidden></ul>
        <div class="studio-help card" hidden></div>
      </section>

      <section class="card dbg-card studio-step" id="studio-silence">
        <h2 class="title-large"><?= icon('graphic_eq') ?> 2 · Stilte · Silent take (noise profile)</h2>
        <p class="body-medium en">At the start of every session: 5 seconds of the room without talking. This is the noise profile for noise reduction
          (12 dB, sensitivity 6, frequency smoothing 0) — like Audacity's "Get Noise Profile".</p>
        <div class="studio-row">
          <button type="button" class="btn btn--filled state-layer studio-silence-go" disabled><?= icon('graphic_eq') ?> Neem 5 s stilte op · Record 5 s of silence</button>
          <span class="studio-silence-state label-large"></span>
        </div>
      </section>

      <section class="card dbg-card studio-step" id="studio-rec">
        <h2 class="title-large"><?= icon('record_voice_over') ?> 3 · Opnemen · Record</h2>
        <!-- the real controls (state for studio.js) are hidden; the bubbles below set them -->
        <div hidden>
          <select class="studio-group"></select>
          <select class="studio-variant"><option value="native">native</option><option value="accent">accent</option></select>
          <input type="checkbox" class="studio-missing" checked>
        </div>
        <div class="studio-bubbles">
          <div class="studio-picker">
            <button type="button" class="studio-pill studio-pill--group state-layer" aria-haspopup="true" aria-expanded="false">
              <span class="studio-pill__label label-small">Groep · Group</span>
              <span class="studio-pill__value title-medium"></span>
              <span class="studio-pill__badge label-medium"></span>
              <?= icon('expand_more', 'icon studio-pill__chev') ?>
            </button>
            <div class="studio-menu card" hidden></div>
          </div>
          <div class="studio-seg" role="radiogroup" aria-label="Stem · Voice">
            <button type="button" class="studio-seg__btn state-layer" role="radio" data-variant="native" aria-checked="true"><?= icon('hearing') ?> DUTCH <span class="label-small">.nl</span></button>
            <button type="button" class="studio-seg__btn state-layer" role="radio" data-variant="accent" aria-checked="false"><?= icon('record_voice_over') ?> ACCENT</button>
          </div>
          <button type="button" class="studio-chip state-layer studio-missing-chip" aria-pressed="true"><?= icon('check') ?> Alleen wat ontbreekt · Only missing</button>
        </div>
        <p class="studio-summary body-medium" role="status" hidden></p>
        <div class="studio-card">
          <p class="label-large studio-pos"></p>
          <div class="studio-reel" aria-label="Zinnen · Lines (tap one to go there)">
            <ol class="studio-reel__track" role="list"></ol>
          </div>
          <p class="body-medium studio-file"><code></code></p>
          <div class="studio-row studio-controls">
            <button type="button" class="icon-btn icon-btn--filled icon-btn--xl audio-btn--record state-layer studio-rec-btn" disabled aria-label="Neem op · Record (spatie · space)"><?= icon('mic') ?><?= icon('stop', 'icon icon--stop') ?></button>
            <button type="button" class="btn btn--tonal state-layer studio-play" disabled><?= icon('face') ?> Terugluisteren · Play back</button>
            <button type="button" class="btn btn--text state-layer studio-prev"><?= icon('arrow_back') ?> <span class="studio-prev__label">Vorige · Back</span></button>
            <button type="button" class="btn btn--filled state-layer studio-next"><?= icon('arrow_forward') ?> <span class="studio-next__label">Volgende · Next</span></button>
          </div>
          <div class="studio-meter" aria-hidden="true"><span></span></div>
          <p class="studio-msg body-medium" role="status"></p>
          <p class="body-small en studio-keys">Scroll or swipe the list, or tap the line above or below; after a good take it moves on by itself. Past the last line you go on to the next set. Keys: <kbd>space</kbd> record / stop · <kbd>↓</kbd> / <kbd>enter</kbd> next · <kbd>↑</kbd> / <kbd>backspace</kbd> back · <kbd>p</kbd> play back</p>
        </div>
      </section>

      <section class="card dbg-card studio-step" id="studio-export">
        <h2 class="title-large"><?= icon('download') ?> 4 · Exporteren · Export</h2>
        <p class="studio-count body-medium"></p>
        <div class="studio-row">
          <button type="button" class="btn btn--filled state-layer studio-export-go"><?= icon('download') ?> Download zip</button>
          <span class="studio-export-review body-small" hidden></span>
          <button type="button" class="btn btn--tonal state-layer studio-cleanup" hidden><?= icon('check') ?> <span>Ruim op · Clean up</span></button>
          <button type="button" class="btn btn--text state-layer studio-clear"><?= icon('delete') ?> Wis alle opnames · Delete all takes</button>
        </div>
        <ol class="studio-takes body-medium"></ol>
      </section>
    </div>
    </div>

    <div class="dbg-panel" id="panel-controle" role="tabpanel" aria-labelledby="tab-controle" hidden>
    <section class="lesson-hero dbg-panel__hero">
      <div class="container">
        <h2 class="headline-medium"><span lang="nl">Opnames controleren</span> <span class="en title-medium">· Check recordings</span></h2>
        <p class="body-large en">Claude measured every recording on the site and lists the ones where something may be off (cut-off start, noise, much louder/softer than the rest of the set, shorter or longer than expected), with a <b>control sample</b> from the same set and voice to compare. Listen, then mark it <b>Goed</b> (fine) or <b>Opnieuw</b> (redo). Redo lines show up as a set in the Opnamestudio. Send the export to Claude so the marks are saved for good — files that are fine are never measured again unless they change.</p>
      </div>
    </section>
    <div class="container lesson-body review" data-review="<?= h(json_encode(['items' => $reviewItems, 'reasons' => $review['reasons'] ?? (object) [], 'updated' => $review['updated'] ?? ''], JSON_UNESCAPED_UNICODE)) ?>">
      <div class="review-bar">
        <div class="studio-seg review-filter" role="radiogroup" aria-label="Toon · Show">
          <button type="button" class="studio-seg__btn state-layer" role="radio" data-filter="check" aria-checked="true">Te controleren <span class="review-n label-small"></span></button>
          <button type="button" class="studio-seg__btn state-layer" role="radio" data-filter="redo" aria-checked="false">Opnieuw <span class="review-n label-small"></span></button>
          <button type="button" class="studio-seg__btn state-layer" role="radio" data-filter="ok" aria-checked="false">Goed <span class="review-n label-small"></span></button>
        </div>
        <button type="button" class="btn btn--filled state-layer review-export"><?= icon('download') ?> Exporteer · Export <span class="review-pending"></span></button>
      </div>
      <p class="body-medium review-note"></p>
      <ol class="review-list" role="list"></ol>
    </div>
    </div>

    <div class="dbg-panel" id="panel-opnames" role="tabpanel" aria-labelledby="tab-opnames" hidden>
    <section class="lesson-hero dbg-panel__hero" id="opnames">
      <div class="container">
        <h2 class="display-small">Opnames</h2>
        <p class="body-large en"><?= $done ?> / <?= $total ?> recordings done.
          Every text has two versions: <b><?= icon('hearing') ?> zonder accent</b> (a Dutch speaker, used for listening) and
          <b><?= icon('record_voice_over') ?> met accent</b> (English accent, used for repeating).</p>
        <p class="rec-actions"><a class="btn btn--filled state-layer" href="/debug/?script=1"><?= icon('mic') ?> Opnamescript · Missing lines</a>
          <a class="btn btn--tonal state-layer" href="/debug/?script=all"><?= icon('replay') ?> Alles · Everything (re-record)</a></p>
      </div>
    </section>
    <div class="container lesson-body">
<?php foreach ($groups as $g): ?>
      <section class="card rec-card">
        <h2 class="title-large"><?= h($g['title']) ?></h2>
<?php foreach ($VARIANTS as $variant => $v):
    $rows = $g['rows'][$variant] ?? [];
    if (!$rows) { continue; }
    $ok = count(array_filter($rows, fn($r) => $r['exists'])); ?>
        <details class="rec-variant"<?= $ok < count($rows) ? ' open' : '' ?>>
          <summary class="title-medium"><?= icon($v['icon']) ?> <?= h($v['nl']) ?> · <span class="en"><?= h($v['en']) ?></span>
            — <?= $ok ?> / <?= count($rows) ?> <span class="en body-medium">(<?= h($g['id']) ?>-<?= h($v['suffix']) ?>.wav)</span></summary>
          <ol class="rec-list body-medium">
<?php foreach ($rows as $r): ?>
            <li class="<?= $r['exists'] ? 'is-done' : '' ?>">
              <?= icon($r['exists'] ? 'check_circle' : 'mic') ?>
              <span class="rec-list__text" lang="nl"><?= h($r['text']) ?></span>
              <span class="rec-list__file">
                <code><?= h($r['file']) ?></code>
<?php if ($r['exists']): ?>
                <button type="button" class="icon-btn icon-btn--tonal audio-btn rec-play state-layer" data-audio="<?= h($r['url']) ?>"
                        aria-label="Speel af · Play: <?= h($r['file']) ?>" title="<?= h($r['url']) ?>"><?= icon('play_arrow', 'icon icon--speaker') ?><?= icon('graphic_eq', 'icon icon--eq') ?></button>
<?php endif; ?>
              </span>
            </li>
<?php endforeach; ?>
          </ol>
        </details>
<?php endforeach; ?>
      </section>
<?php endforeach; ?>
    </div>
    </div>
  </main>
<?php
page_end();
