<?php
/**
 * SO (schriftelijke overhoring: quiz after a theme) and toets (test after a third of a level).
 * Included by les.php when the themes.json entry has kind "so" or "toets". The questions are picked
 * at random on every page load (test_questions() in layout.php); assets/js/toets.js runs the test,
 * grades it on the Dutch 1–10 scale and stores the result like a lesson (progress + points).
 * Expects $themes, $meta and $id from les.php.
 */
declare(strict_types=1);

$test   = $meta['lesson'];
$theme  = $meta['theme'];
$isSo   = $test['kind'] === 'so';
$n      = (int) ($test['questions'] ?? 15);
$pass   = (float) ($test['pass'] ?? 0.5);
$need   = (int) ceil($pass * $n - 1e-9);
$order  = lesson_order($themes);
$pos    = array_search($id, array_column($order, 'id'), true);
$next   = $pos === false ? null : ($order[$pos + 1] ?? null);
$requires = lesson_requires($themes, $id);
$back   = theme_url($theme['id']);
$set    = empty($test['parts']) ? test_questions($themes, $test) : exam_parts($themes, $test);   // Examen A2: five parts
$covers = array_map(fn($c) => 'Thema ' . $c, $test['covers'] ?? []);
$hasParts = !empty($test['parts']);
$coversNl = count($covers) > 1 ? implode(', ', array_slice($covers, 0, -1)) . ' en ' . end($covers) : ($covers[0] ?? '');

page_start($test['nl'], [
    'og_title'    => $test['nl'] . ' · ' . ($isSo ? 'Quiz' : 'Test'),
    'description' => $hasParts
        ? $test['en'] . ' — five parts like the inburgeringsexamen: Lezen, Luisteren, KNM, Schrijven and Spreken, each with its own timer. Dutch ' . $theme['level'] . '.'
        : $test['en'] . ' — ' . $n . ' questions, pass with a 5.5 (' . $need . ' of ' . $n . ' right). Dutch ' . $theme['level'] . '.',
    'og_image'    => $id,
    'back'    => $back,
    'styles'  => ['/assets/css/lesson.css', '/assets/css/toets.css'],
    'scripts' => ['/assets/js/toets.js'],
    'unlock'  => class_unlock($theme),
]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow"><?= h(theme_label($theme)) ?> · <?= h($theme['nl']) ?> · <?= $isSo ? 'SO · Quiz' : ($test['kind'] === 'examen' ? 'Examen · Exam' : 'Toets · Test') ?></p>
        <h1 class="display-small"><span lang="nl"><?= h($test['nl']) ?></span></h1>
        <p class="body-large en"><?= h($test['en']) ?></p>
<?php if ($hasParts): ?>
        <ul class="goals body-medium">
          <li><?= icon('task_alt') ?><span lang="nl">Vijf onderdelen, net als het inburgeringsexamen A2: Lezen, Luisteren, KNM, Schrijven en Spreken</span></li>
          <li><?= icon('task_alt') ?><span>Each part has its own timer and pass mark (Lezen and Luisteren 18 of 25, KNM 28 of 40). Your exam grade is the average of the graded parts; you pass the exam when you pass every graded part.</span></li>
          <li><?= icon('task_alt') ?><span>Schrijven and Spreken can't be graded by a computer: you compare with a model answer and check yourself. The exam counts 5× in your <a href="/cijfers">cijferlijst</a>. Redo any part, with new questions, to raise your grade.</span></li>
        </ul>
<?php else: ?>
        <ul class="goals body-medium">
          <li><?= icon('task_alt') ?><span lang="nl"><?= $n ?> vragen over <?= h($coversNl) ?>: lezen, luisteren, woorden en zinnen</span></li>
          <li><?= icon('task_alt') ?><span>Pass with a <b>5.5</b> or higher: <b><?= $need ?> of <?= $n ?></b> right (<?= (int) round($pass * 100) ?>%)<?= $isSo ? '' : ' — the same bar as the A2 inburgering reading and listening exams' ?></span></li>
          <li><?= icon('task_alt') ?><span>Your best grade goes into your <a href="/cijfers">cijferlijst</a> (a SO counts once, a toets 3×, an exam 5×). It doesn't lock anything — redo it any time, with new questions, to raise your grade.</span></li>
        </ul>
<?php endif; ?>
      </div>
    </section>

    <div class="container lesson-body toets" id="toets"
         data-id="<?= h($id) ?>" data-kind="<?= h($test['kind']) ?>" data-n="<?= $n ?>" data-pass="<?= h((string) $pass) ?>" data-need="<?= $need ?>"
         data-name="<?= h($test['nl']) ?>" data-back="<?= h($back) ?>"
         data-weight="<?= test_weight($test['kind']) ?>"
         data-requires="<?= h(json_encode($requires, JSON_UNESCAPED_UNICODE)) ?>"
         data-next="<?= h($next ? json_encode($next, JSON_UNESCAPED_UNICODE) : 'null') ?>">
      <noscript><p class="body-large">Turn on JavaScript to take the test.</p></noscript>
    </div>
    <script type="application/json" id="toets-data"><?= json_encode($set, JSON_UNESCAPED_UNICODE | JSON_HEX_TAG | JSON_HEX_AMP) ?></script>
  </main>
<?php
page_end();
