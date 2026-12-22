<?php
/**
 * Uitspraak · Pronunciation guide: alphabet, vowels, vowel combinations, consonants.
 * Every item has two recordings: Dutch speaker (listen) and English accent (repeat).
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';
require __DIR__ . '/includes/mouth.php';

$data   = load_json('uitspraak.json') ?? not_found();
$themes = load_json('themes.json') ?? ['themes' => []];

// Letter names for the "spell your name" tool: a => "aa", ..., plus "ij" => "lange ij"
$letters = [];
foreach ($data['sections'] as $sec) {
    foreach ($sec['items'] as $it) {
        if (isset($it['name'])) { $letters[mb_strtolower(mb_substr($it['show'], 0, 1))] = $it['name']; }
    }
}
foreach ($data['spelling']['extra'] ?? [] as $x) { $letters[$x['key']] = $x['name']; }
$pairs = $data['drill']['pairs'] ?? [];

$lessonLink = function (string $id) use ($themes): string {
    $meta = find_lesson_meta($themes, $id);
    if (!$meta) {
        return '';
    }
    $l = $meta['lesson'];
    $label = h($l['number']) . ' <span lang="nl">' . h($l['nl']) . '</span>';
    if (!empty($l['ready'])) {
        return '<a class="lesson-chip state-layer" href="' . h(lesson_url($id)) . '">' . icon('school') . $label . '</a>';
    }
    return '<span class="lesson-chip is-locked" title="Binnenkort · Coming soon">' . icon('lock') . $label . '</span>';
};

page_start('Uitspraak · Pronunciation', [
    'og_title' => 'Uitspraak · Dutch pronunciation',
    'description' => 'Every Dutch letter and sound, with examples — listen to it in Dutch, then say it yourself.',
    'og_image' => 'uitspraak',
    'back' => '/', 'styles' => ['/assets/css/lesson.css', '/assets/css/uitspraak.css'], 'scripts' => ['/assets/js/uitspraak.js']]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Uitspraak · Pronunciation</p>
        <h1 class="display-small"><span lang="nl">Zo klinkt Nederlands</span></h1>
        <p class="body-large en">Every letter and sound of Dutch, each with an example word and two recordings.</p>
      </div>
    </section>

    <div class="container lesson-body">
      <aside class="card legend">
        <div class="legend__item">
          <span class="icon-btn icon-btn--tonal audio-btn--native icon-btn--sm legend__btn" aria-hidden="true"><?= icon('hearing') ?></span>
          <p class="body-large"><b lang="nl">Luister</b> · Listen — a Dutch speaker, the way you'll hear it in the Netherlands.</p>
        </div>
        <div class="legend__item">
          <span class="icon-btn audio-btn--accent icon-btn--sm legend__btn" aria-hidden="true"><?= icon('record_voice_over') ?></span>
          <p class="body-large"><b lang="nl">Zeg na</b> · Repeat — the same, said with an English accent, so it's easy to copy.</p>
        </div>
        <div class="legend__item">
          <span class="icon-btn audio-btn--record icon-btn--sm legend__btn" aria-hidden="true"><?= icon('mic') ?></span>
          <p class="body-large"><b lang="nl">Neem op</b> · Record yourself — then hear your try next to the Dutch speaker. Nothing is saved.</p>
        </div>
        <div class="legend__item">
          <span class="icon-btn icon-btn--sm legend__btn legend__btn--plain" aria-hidden="true"><?= icon('slow_motion_video') ?></span>
          <p class="body-large"><b lang="nl">Langzaam</b> · Slow — switch it on in the menu (☰, under the list of pages) and every recording plays at 75% speed.</p>
        </div>
      </aside>

      <nav class="section-chips" aria-label="Onderdelen · Sections">
<?php foreach ($data['sections'] as $s): ?>
        <a class="btn btn--tonal btn--sm state-layer" href="#<?= h($s['id']) ?>" lang="nl"><?= h($s['nl']) ?></a>
<?php endforeach; ?>
        <a class="btn btn--filled btn--sm state-layer" href="#spellen"><?= icon('spellcheck') ?> Spel je naam</a>
        <a class="btn btn--filled btn--sm state-layer" href="#oefenen"><?= icon('hearing') ?> Wat hoor je?</a>
      </nav>

<?php foreach ($data['sections'] as $s): ?>
      <section class="lesson-section pron-section" id="<?= h($s['id']) ?>">
        <header class="section-head lesson-section__head">
          <p class="label-large eyebrow"><?= h($s['en']) ?></p>
          <h2 class="headline-medium" lang="nl"><?= h($s['nl']) ?></h2>
          <?php if (!empty($s['intro'])): ?><p class="body-large en"><?= h($s['intro']) ?></p><?php endif; ?>
<?php if (!empty($s['lessons'])): ?>
          <div class="lesson-chips"><span class="label-large en">Oefen · Practise:</span><?php foreach ($s['lessons'] as $id) { echo $lessonLink($id); } ?></div>
<?php endif; ?>
        </header>

        <div class="pron-grid<?= ($s['style'] ?? '') === 'letters' ? ' pron-grid--letters' : '' ?>">
<?php foreach ($s['items'] as $i => $it): ?>
          <article class="card pron-card<?= ($s['style'] ?? '') === 'letters' ? ' pron-card--letter' : '' ?>">
            <div class="pron-card__top">
              <span class="pron-card__show" lang="nl" aria-hidden="true">
                <svg viewBox="0 0 100 100"><path data-shape="<?= ['cookie9', 'sunny', 'clover4', 'flower', 'softBurst'][$i % 5] ?>"/></svg>
                <span><?= h($it['show']) ?></span>
              </span>
              <div class="pron-card__btns">
                <?= audio_pair('uitspraak', $it['nl']) ?>
                <button type="button" class="icon-btn icon-btn--sm audio-btn--record state-layer record-btn"
                        data-compare="/audio/<?= h(audio_file('uitspraak', audio_slug($it['nl']), 'native')) ?>"
                        aria-label="Neem jezelf op · Record yourself: <?= h($it['nl']) ?>" title="Neem op · Record yourself"><?= icon('mic') ?><?= icon('stop', 'icon icon--stop') ?></button>
              </div>
            </div>
<?php if (isset($it['name'])): ?>
            <p class="pron-card__name"><span class="visually-hidden">Letter name: </span><b lang="nl"><?= h($it['name']) ?></b> <span class="say-hint">Say: <b><?= h($it['say']) ?></b></span></p>
            <p class="pron-card__word body-large"><span lang="nl" class="nl"><?= h($it['word']) ?></span> <span class="en">· <?= h($it['en']) ?></span></p>
<?php else: ?>
            <p class="pron-card__word body-large"><span lang="nl" class="nl"><?= h($it['word']) ?></span> <span class="en">· <?= h($it['en']) ?></span></p>
            <p class="say-hint body-medium">Say: <b><?= h($it['say']) ?></b></p>
<?php endif; ?>
<?php if (!empty($it['tip'])): ?>
            <p class="pron-card__tip body-medium"><?= h($it['tip']) ?></p>
<?php endif; ?>
<?php if (!empty($it['mouth'])): ?>
            <details class="mouth-details">
              <summary class="label-large"><?= icon('face') ?> Zo doe je het · How to make this sound</summary>
              <?= mouth_svg($it['mouth']) ?>
            </details>
<?php endif; ?>
<?php if (!empty($it['lesson'])): ?>
            <div class="pron-card__lesson"><?= $lessonLink($it['lesson']) ?></div>
<?php endif; ?>
          </article>
<?php endforeach; ?>
        </div>
      </section>
<?php if ($s['id'] === 'alfabet'): ?>
      <section class="lesson-section pron-section" id="spellen">
        <header class="section-head lesson-section__head">
          <p class="label-large eyebrow">Spell your name — Dutch style</p>
          <h2 class="headline-medium" lang="nl">Spel je naam</h2>
          <p class="body-large en">Type a name and hear it spelled with the Dutch letter names, like at the doctor's or on the phone: "Hoe spel je dat?" <?= h($data['spelling']['note'] ?? '') ?></p>
          <div class="lesson-chips"><span class="label-large en">Oefen · Practise:</span><?= $lessonLink('t1-05') ?></div>
        </header>
        <div class="card spell-tool" data-letters="<?= h(json_encode($letters, JSON_UNESCAPED_UNICODE)) ?>">
          <form class="spell-tool__form">
            <label class="visually-hidden" for="spell-input">Naam · Name</label>
            <input id="spell-input" class="text-field" type="text" maxlength="40" autocomplete="off" spellcheck="false" placeholder="Julia van Dijk" value="Julia van Dijk">
            <button type="submit" class="btn btn--filled state-layer"><?= icon('spellcheck') ?> Spel · Spell</button>
            <button type="button" class="btn btn--tonal state-layer spell-tool__stop" hidden><?= icon('stop') ?> Stop</button>
          </form>
          <ol class="spell-tool__letters" aria-live="polite"></ol>
        </div>
      </section>
<?php endif; ?>
<?php endforeach; ?>

      <section class="lesson-section pron-section" id="oefenen">
        <header class="section-head lesson-section__head">
          <p class="label-large eyebrow">Sound drill — train your ears</p>
          <h2 class="headline-medium" lang="nl">Wat hoor je?</h2>
          <p class="body-large en">A Dutch speaker says one of two words that differ in just one sound. Which one did you hear? It keeps going as long as you like — nothing is saved.</p>
        </header>
        <div class="card drill" data-pairs="<?= h(json_encode($pairs, JSON_UNESCAPED_UNICODE)) ?>">
          <div class="drill__top">
            <button type="button" class="icon-btn icon-btn--filled icon-btn--xl state-layer drill__play" aria-label="Luister · Listen"><?= icon('volume_up') ?></button>
            <div class="drill__meta">
              <span class="drill__sound label-large"></span>
              <span class="score label-large drill__score">0 / 0 goed</span>
            </div>
          </div>
          <div class="options drill__options" role="group"></div>
          <p class="drill__feedback body-large" aria-live="polite"></p>
          <button type="button" class="btn btn--tonal state-layer drill__next"><?= icon('skip_next') ?> Volgende · Next</button>
        </div>
      </section>
    </div>
  </main>
<?php
page_end();
