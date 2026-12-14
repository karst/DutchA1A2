<?php
/**
 * Uitspraak · Pronunciation guide: alphabet, vowels, vowel combinations, consonants.
 * Every item has two recordings: Dutch speaker (listen) and English accent (repeat).
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$data   = load_json('uitspraak.json') ?? not_found();
$themes = load_json('themes.json') ?? ['themes' => []];

$lessonLink = function (string $id) use ($themes): string {
    $meta = find_lesson_meta($themes, $id);
    if (!$meta) {
        return '';
    }
    $l = $meta['lesson'];
    $label = h($l['number']) . ' <span lang="nl">' . h($l['nl']) . '</span>';
    if (!empty($l['ready'])) {
        return '<a class="lesson-chip state-layer" href="/les.php?id=' . h($id) . '">' . icon('school') . $label . '</a>';
    }
    return '<span class="lesson-chip is-locked" title="Binnenkort · Coming soon">' . icon('lock') . $label . '</span>';
};

page_start('Uitspraak · Pronunciation', ['back' => '/', 'styles' => ['/assets/css/lesson.css', '/assets/css/uitspraak.css']]);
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
      </aside>

      <nav class="section-chips" aria-label="Onderdelen · Sections">
<?php foreach ($data['sections'] as $s): ?>
        <a class="btn btn--tonal btn--sm state-layer" href="#<?= h($s['id']) ?>" lang="nl"><?= h($s['nl']) ?></a>
<?php endforeach; ?>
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
              <?= audio_pair('uitspraak', $it['nl']) ?>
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
<?php if (!empty($it['lesson'])): ?>
            <div class="pron-card__lesson"><?= $lessonLink($it['lesson']) ?></div>
<?php endif; ?>
          </article>
<?php endforeach; ?>
        </div>
      </section>
<?php endforeach; ?>
    </div>
  </main>
<?php
page_end();
