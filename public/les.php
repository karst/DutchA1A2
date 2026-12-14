<?php
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$id = (string) ($_GET['id'] ?? '');
if (!preg_match('/^(t\d{1,2}|h\d)-\d{2}$/', $id)) {
    not_found();
}
$themes = load_json('themes.json') ?? not_found();
$meta   = find_lesson_meta($themes, $id);
$lesson = load_json("lessons/$id.json");
if (!$meta || !$lesson || empty($meta['lesson']['ready'])) {
    not_found('Deze les is er nog niet · This lesson is not ready yet.');
}

$theme   = $meta['theme'];
$lessons = array_values(array_filter($theme['lessons'], fn($l) => !empty($l['ready'])));
$pos     = array_search($id, array_column($lessons, 'id'), true);
$prev    = $lessons[$pos - 1] ?? null;
$next    = $lessons[$pos + 1] ?? null;
$back    = '/thema.php?t=' . rawurlencode((string) $theme['id']);
$requires = lesson_requires($themes, $id);
$before   = [];
$order    = lesson_order($themes);
if (in_array($id, array_column($order, 'id'), true)) {
    foreach ($order as $l) {
        if ($l['id'] === $id) { break; }
        $before[] = $l['id'];
    }
}

page_start($lesson['number'] . ' ' . $lesson['nl'], [
    'og_title'    => 'Les ' . $lesson['number'] . ' · ' . $lesson['nl'],
    'description' => $lesson['en'] . ' — ' . theme_label($theme) . ' (' . $theme['nl'] . '), Dutch '
                   . $theme['level'] . '.' . (!empty($lesson['goals']) ? ' ' . implode(' · ', $lesson['goals']) . '.' : ''),
    'og_image'    => $id,
    'back'    => $back,
    'styles'  => ['/assets/css/lesson.css', '/assets/css/uitspraak.css'],
    'scripts' => ['/assets/js/lesson.js'],
]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow"><?= h(theme_label($theme)) ?><?= ($theme['kind'] ?? '') === 'review' ? '' : ' · ' . h($theme['nl']) ?> · Les <?= h($lesson['number']) ?></p>
        <h1 class="display-small"><span lang="nl"><?= h($lesson['nl']) ?></span></h1>
        <p class="body-large en"><?= h($lesson['en']) ?></p>
<?php if (!empty($lesson['uitspraak'])): ?>
        <p><a class="lesson-chip state-layer" href="/uitspraak.php#<?= h($lesson['uitspraak']) ?>"><?= icon('record_voice_over') ?> Alle klanken · All sounds on the pronunciation page</a></p>
<?php endif; ?>
<?php if (!empty($lesson['goals'])): ?>
        <ul class="goals body-medium">
<?php foreach ($lesson['goals'] as $goal): ?>
          <li><?= icon('task_alt') ?><span><?= h($goal) ?></span></li>
<?php endforeach; ?>
        </ul>
<?php endif; ?>
      </div>
    </section>

    <div class="container lesson-body" id="lesson"
         data-src="/data/lessons/<?= h($id) ?>.json" data-id="<?= h($id) ?>" data-number="<?= h($lesson['number']) ?>"
         data-requires="<?= h(json_encode($requires, JSON_UNESCAPED_UNICODE)) ?>"
         data-before="<?= h(json_encode($before)) ?>"
         data-next="<?= h($next ? json_encode(['id' => $next['id'], 'number' => $next['number']]) : 'null') ?>">
      <noscript><p class="body-large">Turn on JavaScript to use the lessons.</p></noscript>
    </div>

    <nav class="container lesson-nav" aria-label="Lessen · Lessons">
<?php if ($prev): ?>
      <a class="btn btn--tonal state-layer" href="/les.php?id=<?= h($prev['id']) ?>"><?= icon('arrow_back') ?> <?= h($prev['number']) ?></a>
<?php else: ?>
      <a class="btn btn--tonal state-layer" href="<?= h($back) ?>"><?= icon('arrow_back') ?> <?= h(theme_label($theme)) ?></a>
<?php endif; ?>
<?php if ($next): ?>
      <a class="btn btn--filled state-layer" href="/les.php?id=<?= h($next['id']) ?>">Volgende les · <?= h($next['number']) ?> <?= icon('arrow_forward') ?></a>
<?php else: ?>
      <a class="btn btn--filled state-layer" href="<?= h($back) ?>">Klaar! · Done <?= icon('check') ?></a>
<?php endif; ?>
    </nav>
  </main>
<?php
page_end();
