<?php
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$themes = load_json('themes.json') ?? not_found();
$t = (int) ($_GET['t'] ?? 1);
$theme = null;
foreach ($themes['themes'] as $candidate) {
    if ((int) $candidate['id'] === $t) {
        $theme = $candidate;
    }
}
if (!$theme) {
    not_found();
}

$ready = count(array_filter($theme['lessons'], fn($l) => !empty($l['ready'])));

page_start('Thema ' . $theme['id'] . ': ' . $theme['nl'], ['back' => '/', 'styles' => ['/assets/css/lesson.css']]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow"><?= h($theme['level']) ?> · Thema <?= (int) $theme['id'] ?></p>
        <h1 class="display-small"><span lang="nl"><?= h($theme['nl']) ?></span></h1>
        <p class="body-large en"><?= h($theme['en']) ?> — <?= $ready ?> / <?= count($theme['lessons']) ?> lessen klaar · lessons ready</p>
      </div>
    </section>

    <section class="lesson-list-section">
      <div class="container">
        <ol class="lesson-list" role="list">
<?php foreach ($theme['lessons'] as $i => $lesson): ?>
<?php if (!empty($lesson['ready'])): ?>
          <li>
            <a class="lesson-row card card--interactive state-layer" href="/les.php?id=<?= h($lesson['id']) ?>">
              <span class="lesson-row__num" aria-hidden="true">
                <svg viewBox="0 0 100 100"><path data-shape="<?= ['cookie9', 'sunny', 'clover4', 'flower'][$i % 4] ?>"/></svg>
                <span><?= h($lesson['number']) ?></span>
              </span>
              <span class="lesson-row__text">
                <span class="title-large nl" lang="nl"><?= h($lesson['nl']) ?></span>
                <span class="body-medium en"><?= h($lesson['en']) ?></span>
              </span>
              <?= icon('chevron_right') ?>
            </a>
          </li>
<?php else: ?>
          <li>
            <div class="lesson-row card is-locked" aria-disabled="true">
              <span class="lesson-row__num" aria-hidden="true">
                <svg viewBox="0 0 100 100"><path data-shape="circle"/></svg>
                <span><?= h($lesson['number']) ?></span>
              </span>
              <span class="lesson-row__text">
                <span class="title-large nl" lang="nl"><?= h($lesson['nl']) ?></span>
                <span class="body-medium en"><?= h($lesson['en']) ?> · binnenkort · coming soon</span>
              </span>
              <?= icon('lock') ?>
            </div>
          </li>
<?php endif; ?>
<?php endforeach; ?>
        </ol>
      </div>
    </section>
  </main>
<?php
page_end();
