<?php
/**
 * A1 overview: every theme of the A1 path as a drawer (<details>) with its lessons.
 * Drawers of themes you've already opened start open; locked or upcoming themes start closed
 * (set by app.js from the lesson progress). Grid: 3–4 side by side on desktop, stacked on phones.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$themes = load_json('themes.json') ?? not_found();
$boek   = load_json('boek.json') ?? ['themes' => []];
$built  = [];
foreach ($themes['themes'] as $t) { $built[(string) $t['id']] = $t; }

$shapes = ['cookie9', 'sunny', 'clover4', 'flower', 'cookie9', 'sunny'];
$short  = fn(string $en) => trim(explode(' — ', $en)[0]);
$totalReady = 0;
foreach ($themes['themes'] as $t) {
    if (($t['level'] ?? '') === 'A1' && ($t['kind'] ?? '') !== 'extra') {
        $totalReady += count(array_filter($t['lessons'], fn($l) => !empty($l['ready']) && !is_test($l)));
    }
}

/** One lesson row inside a drawer (same data attributes as the theme page, so app.js paints it). */
function a1_row(array $themes, array $lesson, int $i, bool $extra): string
{
    if (empty($lesson['ready'])) {
        return '          <li><div class="lesson-row lesson-row--sm card is-locked" aria-disabled="true">'
            . '<span class="lesson-row__num" aria-hidden="true"><svg viewBox="0 0 100 100"><path data-shape="circle"/></svg><span>' . h($lesson['number']) . '</span></span>'
            . '<span class="lesson-row__text"><span class="title-medium nl" lang="nl">' . h($lesson['nl']) . '</span>'
            . '<span class="body-small en">' . h($lesson['en']) . ' · binnenkort · coming soon</span></span>' . icon('lock') . '</div></li>' . "\n";
    }
    $req = $extra ? null : lesson_requires($themes, $lesson['id']);
    return '          <li><a class="lesson-row lesson-row--sm card card--interactive state-layer" href="' . h(lesson_url($lesson['id'])) . '"'
        . ' data-lesson-row="' . h($lesson['id']) . '" data-requires="' . h($req['id'] ?? '') . '"' . (is_test($lesson) ? ' data-test data-n="' . (int) $lesson['questions'] . '" data-pass="' . h((string) $lesson['pass']) . '"' : '') . '>'
        . '<span class="lesson-row__num" aria-hidden="true"><svg viewBox="0 0 100 100"><path data-shape="' . ['cookie9', 'sunny', 'clover4', 'flower'][$i % 4] . '"/></svg><span>' . h($lesson['number']) . '</span></span>'
        . '<span class="lesson-row__text"><span class="title-medium nl" lang="nl">' . h($lesson['nl']) . '</span>'
        . '<span class="body-small en">' . h($lesson['en']) . ' <span class="lesson-row__state label-small"></span></span></span>'
        . icon('chevron_right', 'icon lesson-row__status') . '</a></li>' . "\n";
}

page_start('A1 · Beginner', [
    'og_title'    => 'A1 · Beginner — all themes',
    'description' => 'All A1 themes in one place: ' . $totalReady . ' Dutch lessons with audio for English speakers, opening one by one.',
    'og_image'    => 'a1',
    'back' => '/', 'styles' => ['/assets/css/lesson.css', '/assets/css/a1.css']]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">A1 · Beginner · Starter</p>
        <h1 class="display-small"><span lang="nl">Alle thema's</span> <span class="en headline-small">· All themes</span></h1>
        <p class="body-large en"><span class="progress-count">0</span> / <?= $totalReady ?> lessen gedaan · lessons done. Themes you've opened start unfolded; tap a theme to open or close it.</p>
      </div>
    </section>

    <section class="a1-section">
      <div class="container">
        <div class="a1-grid">
<?php foreach ($boek['themes'] as $bi => $bt):
    $t = $built[(string) $bt['id']] ?? null;
    $shape = $shapes[$bi % count($shapes)];
    if (!$t): ?>
          <div class="a1-theme a1-theme--soon card" aria-disabled="true">
            <div class="a1-theme__head">
              <span class="a1-theme__num" aria-hidden="true"><svg viewBox="0 0 100 100"><path data-shape="circle"/></svg><span><?= h((string) $bt['id']) ?></span></span>
              <span class="a1-theme__text"><span class="label-medium">Thema <?= h((string) $bt['id']) ?></span>
                <span class="title-large" lang="nl"><?= h($bt['nl']) ?></span>
                <span class="body-small en"><?= h($bt['en']) ?> · binnenkort · coming soon</span></span>
              <?= icon('lock', 'icon a1-theme__chev') ?>
            </div>
          </div>
<?php continue; endif;
    $ready = count(array_filter($t['lessons'], fn($l) => !empty($l['ready']) && !is_test($l)));
    $first = null;
    foreach ($t['lessons'] as $l) { if (!empty($l['ready'])) { $first = $l; break; } }
    $firstReq = $first ? lesson_requires($themes, $first['id']) : null; ?>
          <details class="a1-theme card" data-a1-theme="<?= h((string) $t['id']) ?>" data-requires="<?= h($firstReq['id'] ?? '') ?>">
            <summary class="a1-theme__head state-layer">
              <span class="a1-theme__num" aria-hidden="true"><svg viewBox="0 0 100 100"><path data-shape="<?= $shape ?>"/></svg><span><?= h((string) $t['id']) ?></span></span>
              <span class="a1-theme__text"><span class="label-medium"><?= h(theme_label($t)) ?></span>
                <span class="title-large" lang="nl"><?= h($t['nl']) ?></span>
                <span class="body-small en"><?= h($short($t['en'])) ?> · <span data-theme-count>0</span> / <?= $ready ?></span></span>
              <?= icon('expand_more', 'icon a1-theme__chev') ?>
            </summary>
            <div class="ms-bar a1-theme__bar" aria-hidden="true"><span data-p="0"></span></div>
            <ol class="lesson-list" role="list">
<?php foreach ($t['lessons'] as $i => $l) { echo a1_row($themes, $l, $i, false); } ?>
            </ol>
            <a class="btn btn--text btn--sm state-layer a1-theme__page" href="<?= h(theme_url($t['id'])) ?>">Thema-pagina · Theme page <?= icon('arrow_forward') ?></a>
          </details>
<?php endforeach;
foreach ($themes['themes'] as $t):
    if (($t['kind'] ?? '') !== 'extra') { continue; }
    $ready = count(array_filter($t['lessons'], fn($l) => !empty($l['ready']))); ?>
          <details class="a1-theme a1-theme--review card" data-a1-theme="<?= h((string) $t['id']) ?>" data-extra>
            <summary class="a1-theme__head state-layer" data-unlock="<?= h(class_unlock($t) ?? '') ?>">
              <span class="a1-theme__num" aria-hidden="true"><svg viewBox="0 0 100 100"><path data-shape="clover4"/></svg><span><?= h((string) $t['id']) ?></span></span>
              <span class="a1-theme__text"><span class="label-medium"><?= h(theme_label($t)) ?> · Extra</span>
                <span class="title-large" lang="nl"><?= h($t['nl']) ?></span>
                <span class="body-small en"><?= h($short($t['en'])) ?> · <span data-theme-count>0</span> / <?= $ready ?></span></span>
              <?= icon('expand_more', 'icon a1-theme__chev') ?>
            </summary>
            <div class="ms-bar a1-theme__bar" aria-hidden="true"><span data-p="0"></span></div>
            <ol class="lesson-list" role="list">
<?php foreach ($t['lessons'] as $i => $l) { echo a1_row($themes, $l, $i, true); } ?>
            </ol>
            <a class="btn btn--text btn--sm state-layer a1-theme__page" href="<?= h(theme_url($t['id'])) ?>">Thema-pagina · Theme page <?= icon('arrow_forward') ?></a>
          </details>
<?php endforeach; ?>
        </div>
        <p class="lesson-list__foot body-medium">Lessons open one by one: finish the exercises of a lesson to open the next one. Your progress stays only in this browser.
          <a class="btn btn--text btn--sm state-layer" href="/voortgang"><?= icon('devices') ?> Naar een ander apparaat · To another device</a>
          <a class="btn btn--text btn--sm state-layer" href="/cijfers"><?= icon('grading') ?> Cijferlijst · Grades</a></p>
      </div>
    </section>
  </main>
<?php
page_end();
