<?php
/**
 * Zinnenmixer · Sentence mixer game.
 * The learner records single words in their own voice; the game splices those
 * recordings into random (but grammatical) sentences to translate with word tiles.
 * Recordings are stored only in this browser (IndexedDB), never on the server.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$game   = load_json('spel.json') ?? not_found();
$duo    = load_json('spel-duo.json') ?? ['words' => [], 'templates' => [], 'kinds' => []];   // Duolingo words that fit sentences
$themes = load_json('themes.json') ?? ['themes' => []];

// Only words from lessons that are finished ("ready").
$ready = [];
$lessonMeta = [];
foreach ($themes['themes'] as $theme) {
    foreach ($theme['lessons'] as $l) {
        $lessonMeta[$l['id']] = $l;
        if (!empty($l['ready'])) { $ready[$l['id']] = true; }
    }
}
$words = array_values(array_filter($game['words'], fn($w) => isset($ready[$w['lesson']])));
foreach ($words as &$w) { $w['id'] = audio_slug($w['nl']); }
unset($w);
$byLesson = [];
foreach ($words as $w) { $byLesson[$w['lesson']][] = $w; }

page_start('Zinnenmixer · Sentence mixer', [
    'og_title'    => 'Zinnenmixer · Dutch sentence game',
    'description' => 'Record Dutch words in your own voice — the game mixes them into new sentences to translate, type or write down.',
    'og_image'    => 'spel',
    'back'    => '/spellen',
    'styles'  => ['/assets/css/lesson.css', '/assets/css/uitspraak.css', '/assets/css/spel.css'],
    'scripts' => ['/assets/js/woorden.js', '/assets/js/stem.js', '/assets/js/spel.js'],
    'unlock'  => 'zinnenmixer',
]);
?>
  <main id="main" class="spel"
        data-words="<?= h(json_encode($words, JSON_UNESCAPED_UNICODE)) ?>"
        data-templates="<?= h(json_encode($game['templates'], JSON_UNESCAPED_UNICODE)) ?>"
        data-profile-templates="<?= h(json_encode($game['profile']['templates'] ?? [], JSON_UNESCAPED_UNICODE)) ?>"
        data-duo="<?= h(json_encode(['words' => $duo['words'], 'templates' => $duo['templates'], 'kinds' => $duo['kinds']], JSON_UNESCAPED_UNICODE)) ?>"
        data-profile-words="<?= h(json_encode($game['profile']['helpers'] ?? [], JSON_UNESCAPED_UNICODE)) ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Spel · Game</p>
        <h1 class="display-small"><span lang="nl">Zinnenmixer</span></h1>
        <p class="body-large en">Record words in your own voice — the game mixes them into new sentences for you to translate.</p>
      </div>
    </section>

    <div class="container lesson-body">
      <p class="spel-unsupported card body-large" hidden>Recording needs a secure (https) connection and a browser with microphone support.</p>

      <div class="spel-tabs" role="tablist" aria-label="Zinnenmixer">
        <button type="button" class="spel-tab state-layer" role="tab" id="tab-spelen" data-tab="spelen" aria-controls="panel-spelen" aria-selected="true"><?= icon('casino') ?><span><span lang="nl">Spelen</span> <span class="spel-tab__en">Play</span></span></button>
        <button type="button" class="spel-tab state-layer" role="tab" id="tab-opnemen" data-tab="opnemen" aria-controls="panel-opnemen" aria-selected="false" tabindex="-1"><?= icon('mic') ?><span><span lang="nl">Woorden</span> <span class="spel-tab__en">Words</span></span><span class="spel-tab__badge label-small"><span class="spel-count">0</span>/<span class="spel-total"><?= count($words) ?></span></span></button>
        <button type="button" class="spel-tab state-layer" role="tab" id="tab-overig" data-tab="overig" aria-controls="panel-overig" aria-selected="false" tabindex="-1"><?= icon('translate') ?><span><span lang="nl">Overig</span> <span class="spel-tab__en">Other</span></span><span class="spel-tab__badge label-small" hidden><span class="spel-ocount">0</span>/<span class="spel-ototal">0</span></span></button>
        <button type="button" class="spel-tab state-layer" role="tab" id="tab-profiel" data-tab="profiel" aria-controls="panel-profiel" aria-selected="false" tabindex="-1"><?= icon('face') ?><span><span lang="nl">Over jou</span> <span class="spel-tab__en">About you</span></span></button>
      </div>

      <div class="spel-panel" id="panel-spelen" role="tabpanel" aria-labelledby="tab-spelen">
        <!-- Step 2: play -->
        <section class="lesson-section" id="spelen">
          <header class="section-head lesson-section__head">
            <h2 class="headline-medium" lang="nl">Wat zeg je?</h2>
            <p class="body-large en">Listen to yourself, then translate — with tiles, by typing, or write down the Dutch (dictee).</p>
          </header>
          <p class="spel-personal-hint body-medium" hidden></p>
          <div class="card spel-game">
            <div class="spel-game__empty"><p class="body-large">Record a few words first — for example <b lang="nl">ik, ben, een, vrouw, man</b> — and the first sentences appear.</p>
            <button type="button" class="btn btn--filled state-layer" data-goto-tab="opnemen"><?= icon('mic') ?> Woorden opnemen · Record words</button></div>
            <div class="spel-game__play" hidden>
              <div class="drill__top">
                <button type="button" class="icon-btn icon-btn--filled icon-btn--xl state-layer spel-listen" aria-label="Luister · Listen"><?= icon('volume_up') ?></button>
                <div class="drill__meta">
                  <span class="score label-large spel-score">0 / 0 goed</span>
                  <span class="spel-personal label-large" hidden><?= icon('face') ?> Over jou · About you</span>
                  <button type="button" class="btn btn--text btn--sm state-layer spel-show-nl"><?= icon('visibility') ?> Toon Nederlands · Show Dutch</button>
                </div>
              </div>
              <p class="spel-nl headline-small" lang="nl" hidden></p>
              <div class="spel-mode" role="group" aria-label="Antwoorden met · Answer with">
                <button type="button" class="spel-mode__btn state-layer" data-mode="tiles" aria-pressed="true"><?= icon('view_module') ?> <span class="spel-mode__txt"><span lang="nl">Tegels</span> <span class="spel-mode__en">Tiles</span></span></button>
                <button type="button" class="spel-mode__btn state-layer" data-mode="type" data-unlock="spel-typen" aria-pressed="false"><?= icon('keyboard') ?> <span class="spel-mode__txt"><span lang="nl">Engels typen</span> <span class="spel-mode__en">Type English</span></span></button>
                <button type="button" class="spel-mode__btn state-layer" data-mode="dictee" data-unlock="spel-dictee" aria-pressed="false"><?= icon('hearing') ?> <span class="spel-mode__txt"><span lang="nl">Dictee</span> <span class="spel-mode__en">Type Dutch</span></span></button>
              </div>
              <div class="spel-tilebox">
                <div class="spel-answer" aria-label="Jouw vertaling · Your translation" aria-live="polite"></div>
                <div class="spel-tiles" role="group" aria-label="Woorden · Words"></div>
              </div>
              <label class="spel-typebox" hidden>
                <span class="label-large"><span class="spel-typebox__label">Typ de Engelse vertaling · Type the English translation </span><span class="body-medium en spel-typebox__small">(small typos are fine)</span></span>
                <input class="text-field spel-input" type="text" autocomplete="off" autocapitalize="sentences" spellcheck="false" enterkeyhint="done">
              </label>
              <div class="spel-feedback"></div>
              <div class="spel-actions">
                <button type="button" class="btn btn--filled state-layer spel-check"><?= icon('check') ?> Controleer · Check</button>
                <button type="button" class="btn btn--tonal state-layer spel-next"><?= icon('casino') ?> Nieuwe zin · New sentence</button>
              </div>
            </div>
          </div>
        </section>
      </div>

      <div class="spel-panel" id="panel-opnemen" role="tabpanel" aria-labelledby="tab-opnemen">
        <!-- Step 1: record words -->
        <section class="lesson-section" id="opnemen">
          <header class="section-head lesson-section__head">
            <h2 class="headline-medium" lang="nl">Neem je woorden op</h2>
            <p class="body-large en">Tap <?= btn_glyph('mic', 'audio-btn--record', 'Neem op · Record') ?> and say the word — it stops by itself when you stop talking.
              You don't need all of them: the game uses whatever you've recorded.</p>
            <p class="spel-progress score label-large"><span class="spel-count">0</span> / <span class="spel-total"><?= count($words) ?></span> opgenomen · recorded</p>
            <p class="spel-locked-note body-medium en" hidden></p>
          </header>
  <?php foreach ($byLesson as $lessonId => $list): $meta = $lessonMeta[$lessonId]; ?>
          <details class="card spel-group" open>
            <summary class="title-medium"><?= h($meta['number']) ?> <span lang="nl"><?= h($meta['nl']) ?></span>
              <span class="en body-medium">— <span class="spel-group-count" data-lesson="<?= h($lessonId) ?>">0</span> / <?= count($list) ?></span></summary>
            <ul class="spel-words">
  <?php foreach ($list as $w): ?>
              <li class="spel-word" data-id="<?= h($w['id']) ?>" data-lesson="<?= h($lessonId) ?>">
                <span class="spel-word__text"><b lang="nl"><?= h($w['nl']) ?></b> <span class="en"><?= h($w['en']) ?></span></span>
                <button type="button" class="icon-btn icon-btn--sm audio-btn--record state-layer spel-rec" aria-label="Neem op · Record: <?= h($w['nl']) ?>"><?= icon('mic') ?><?= icon('stop', 'icon icon--stop') ?></button>
                <button type="button" class="icon-btn icon-btn--sm icon-btn--tonal state-layer spel-play" aria-label="Luister naar jezelf · Play your recording: <?= h($w['nl']) ?>" disabled><?= icon('face') ?></button>
              </li>
  <?php endforeach; ?>
            </ul>
          </details>
  <?php endforeach; ?>
        </section>

      </div>

      <div class="spel-panel" id="panel-overig" role="tabpanel" aria-labelledby="tab-overig" hidden>
        <!-- Other words: imported (Duolingo / own list) words the game doesn't have yet -->
        <section class="lesson-section" id="overig">
          <header class="section-head lesson-section__head">
            <h2 class="headline-medium" lang="nl">Overige woorden</h2>
            <p class="body-large en">Words you imported from Duolingo (or your own list) that aren't in the game yet.
              They don't fit into sentences, so once recorded they come up as <b>single words</b> to translate.</p>
            <p class="spel-progress spel-oprogress score label-large" hidden><span><span class="spel-ocount">0</span> / <span class="spel-ototal">0</span> opgenomen · recorded</span></p>
          </header>
          <div class="card spel-overig-empty body-large" hidden>
            <p>No imported words yet — or all of them are already in the game. Import your Duolingo words on the progress page.</p>
            <a class="btn btn--tonal state-layer" href="/voortgang#woorden"><?= icon('save') ?> Importeren · Import</a>
          </div>
          <div class="spel-overig"></div>
        </section>
      </div>

      <div class="spel-panel" id="panel-profiel" role="tabpanel" aria-labelledby="tab-profiel">
        <!-- Profile -->
        <section class="lesson-section" id="profiel">
          <header class="section-head lesson-section__head">
            <p class="label-large eyebrow">Jouw profiel · Your profile (optional)</p>
            <h2 class="headline-medium" lang="nl">Over jou</h2>
            <p class="body-large en">Fill in what you like — the game then also mixes sentences about <b>you</b>: "Ik woon in …", "Ik ben … jaar".
              Leave anything empty that you'd rather not use.</p>
          </header>
          <form class="card profiel-form" autocomplete="off">
            <label class="profiel-field"><span class="label-large"><span lang="nl">Naam</span> · Name</span>
              <input class="text-field" name="naam" maxlength="30" placeholder="bijv. · e.g. Sam"></label>
            <label class="profiel-field"><span class="label-large"><span lang="nl">Ik ben …</span> · I am …</span>
              <select class="text-field" name="ik">
                <option value="">— <?= h('liever niet · rather not say') ?></option>
                <option value="man">een man · a man</option>
                <option value="vrouw">een vrouw · a woman</option>
                <option value="non-binair">non-binair · non-binary</option>
              </select></label>
            <label class="profiel-field"><span class="label-large"><span lang="nl">Ik kom uit …</span> · I'm from …</span>
              <input class="text-field" name="herkomst" maxlength="30" placeholder="bijv. · e.g. Manchester"></label>
            <label class="profiel-field"><span class="label-large"><span lang="nl">Ik ben geboren in …</span> · I was born in …</span>
              <input class="text-field" name="geboren" maxlength="30" placeholder="bijv. · e.g. Leeds"></label>
            <label class="profiel-field"><span class="label-large"><span lang="nl">Ik woon in …</span> · I live in …</span>
              <input class="text-field" name="woonplaats" maxlength="30" placeholder="bijv. · e.g. Utrecht"></label>
            <label class="profiel-field"><span class="label-large"><span lang="nl">Leeftijd</span> · Age</span>
              <input class="text-field" name="leeftijd" type="number" min="1" max="129" inputmode="numeric" placeholder="bijv. · e.g. 30"></label>
            <button type="submit" class="btn btn--filled state-layer profiel-save"><?= icon('check') ?> Bewaar · Save</button>
          </form>
          <div class="profiel-words-wrap" hidden>
            <p class="body-large en">Now record your own words — say them in Dutch, as written:</p>
            <ul class="spel-words profiel-words"></ul>
          </div>
        </section>


        <aside class="card legend spel-privacy">
          <div class="legend__item">
            <span class="icon-btn icon-btn--sm legend__btn legend__btn--plain" aria-hidden="true"><?= icon('lock') ?></span>
            <p class="body-large">Your recordings and profile stay <b>only in this browser on this device</b>. They are never uploaded.
              <button type="button" class="btn btn--text btn--sm state-layer spel-clear"><?= icon('delete') ?> Wis alles · Delete recordings &amp; profile</button></p>
          </div>
        </aside>
      </div>
    </div>
  </main>
<?php
page_end();
