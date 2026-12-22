<?php
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$themes = load_json('themes.json') ?? not_found();
$t = preg_replace('/[^a-z0-9]/', '', strtolower((string) ($_GET['t'] ?? '1')));
$theme = null;
foreach ($themes['themes'] as $candidate) {
    if ((string) $candidate['id'] === $t) {
        $theme = $candidate;
    }
}
if (!$theme && $t === 'h') {      // the old review track is Thema 9 now
    header('Location: ' . theme_url(9), true, 301);
    exit;
}
if (!$theme) {
    not_found();
}

$ready = count(array_filter($theme['lessons'], fn($l) => !empty($l['ready']) && !is_test($l)));

$extra = ($theme['kind'] ?? '') === 'extra';
page_start(theme_label($theme) . ': ' . $theme['nl'], [
    'og_title'    => theme_label($theme) . ' · ' . $theme['nl'],
    'description' => $theme['en'] . ' — ' . $ready . ' Dutch ' . $theme['level'] . ' lessons with audio, for English speakers.',
    'og_image'    => 'thema-' . $theme['id'],
    'back' => ($theme['level'] ?? 'A1') === 'A2' ? '/a2' : '/a1', 'styles' => ['/assets/css/lesson.css'],
    'unlock' => class_unlock($theme)]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow"><?= h($theme['level']) ?> · <?= h(theme_label($theme)) ?><?= $extra ? ' · Extra' : '' ?></p>
        <h1 class="display-small"><span lang="nl"><?= h($theme['nl']) ?></span></h1>
        <p class="body-large en"><?= h($theme['en']) ?> — <span class="progress-count">0</span> / <?= $ready ?> lessen gedaan · lessons done</p>
      </div>
    </section>

    <section class="lesson-list-section">
      <div class="container">
        <ol class="lesson-list" role="list">
<?php foreach ($theme['lessons'] as $i => $lesson): ?>
<?php if (!empty($lesson['ready'])): $req = lesson_requires($themes, $lesson['id']); ?>
          <li>
            <a class="lesson-row card card--interactive state-layer" href="<?= h(lesson_url($lesson['id'])) ?>"
               data-lesson-row="<?= h($lesson['id']) ?>" data-requires="<?= h($req['id'] ?? '') ?>"<?= is_test($lesson) ? ' data-test data-n="' . (int) $lesson['questions'] . '" data-pass="' . h((string) $lesson['pass']) . '"' : '' ?>>
              <span class="lesson-row__num" aria-hidden="true">
                <svg viewBox="0 0 100 100"><path data-shape="<?= ['cookie9', 'sunny', 'clover4', 'flower'][$i % 4] ?>"/></svg>
                <span><?= h($lesson['number']) ?></span>
              </span>
              <span class="lesson-row__text">
                <span class="title-large nl" lang="nl"><?= h($lesson['nl']) ?></span>
                <span class="body-medium en"><?= h($lesson['en']) ?> <span class="lesson-row__state label-medium"></span></span>
              </span>
              <?= icon('chevron_right', 'icon lesson-row__status') ?>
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
        <p class="lesson-list__foot body-medium"><?= $extra
            ? 'An extra theme with practice for everything you know from A1: all its lessons are open — do them in any order, as often as you like. You don\'t need it to start A2. Your progress stays only in this browser.'
            : 'Lessons open one by one: finish the exercises of a lesson to open the next one. After each theme comes a SO (a short quiz, a 5.5 = half right); after Thema 3 and 5 a toets (a 5.5 = 72% right). They do not lock anything: your grades go into your cijferlijst, and you can redo them any time. Your progress stays only in this browser.' ?>
          <button type="button" class="btn btn--text btn--sm state-layer progress-reset"><?= icon('replay') ?> Voortgang wissen · Reset progress</button>
          <a class="btn btn--text btn--sm state-layer" href="/voortgang"><?= icon('devices') ?> Naar een ander apparaat · To another device</a>
<?php if (!$extra): ?>          <a class="btn btn--text btn--sm state-layer" href="/cijfers"><?= icon('grading') ?> Cijferlijst · Grades</a>
<?php endif; ?></p>
      </div>
    </section>
  </main>
<?php
page_end();
