<?php
/**
 * Recording checklist: lists every audio file the lessons expect,
 * whether it exists yet, and a recording script for what's missing.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$themes = load_json('themes.json') ?? not_found();
$rows = [];
$totalMissing = 0;
$total = 0;
foreach ($themes['themes'] as $theme) {
    foreach ($theme['lessons'] as $meta) {
        $lesson = load_json('lessons/' . $meta['id'] . '.json');
        if (!$lesson) {
            continue;
        }
        $items = [];
        foreach (lesson_audio_texts($lesson) as $slug => $text) {
            $file = $meta['id'] . '/' . $slug . '.mp3';
            $exists = is_file(AUDIO_DIR . '/' . $file);
            $items[] = ['text' => $text, 'file' => $file, 'exists' => $exists];
            $total++;
            $totalMissing += $exists ? 0 : 1;
        }
        $rows[] = ['meta' => $meta, 'items' => $items];
    }
}

page_start('Opnames · Recordings', ['back' => '/', 'styles' => ['/assets/css/lesson.css']]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Voor de maker · For the author</p>
        <h1 class="display-small">Opnames</h1>
        <p class="body-large en"><?= $total - $totalMissing ?> / <?= $total ?> recordings done. Record one file per lesson, in this order,
          with about one second of silence between lines.</p>
      </div>
    </section>
    <div class="container lesson-body">
<?php foreach ($rows as $row):
    $missing = array_filter($row['items'], fn($i) => !$i['exists']); ?>
      <section class="card rec-card">
        <h2 class="title-large"><?= h($row['meta']['number']) ?> <span lang="nl"><?= h($row['meta']['nl']) ?></span></h2>
        <p class="body-medium en"><?= count($row['items']) - count($missing) ?> / <?= count($row['items']) ?> klaar · done — folder <code>public/audio/<?= h($row['meta']['id']) ?>/</code></p>
        <ol class="rec-list body-medium">
<?php foreach ($row['items'] as $item): ?>
          <li class="<?= $item['exists'] ? 'is-done' : '' ?>">
            <?= icon($item['exists'] ? 'check_circle' : 'mic') ?>
            <span class="rec-list__text" lang="nl"><?= h($item['text']) ?></span>
            <code><?= h(basename($item['file'])) ?></code>
          </li>
<?php endforeach; ?>
        </ol>
      </section>
<?php endforeach; ?>
    </div>
  </main>
<?php
page_end();
