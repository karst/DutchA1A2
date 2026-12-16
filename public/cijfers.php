<?php
/**
 * Cijferlijst · Grades — every SO / toets / examen with your best grade and the weighted average
 * (SO 1×, toets 3×, examen 5×, like Magister at Dutch schools). Grades come from the points storage
 * (best number right per test), so nothing new is stored. assets/js/cijfers.js fills in the grades.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$themes = load_json('themes.json') ?? ['themes' => []];
$built  = [];
foreach ($themes['themes'] as $t) { $built[(string) $t['id']] = $t; }

// Per class: its outline and the planned tests — a SO after every theme, a toets after a third and two thirds, an exam at the end.
$levels = [
    'A1' => ['boek' => load_json('boek.json') ?? ['themes' => []], 'plan' => ['toets' => [3 => 'Toets A1 · 1', 5 => 'Toets A1 · 2'], 'examen' => [8 => 'Examen A1']]],
    'A2' => ['boek' => load_json('boek-a2.json') ?? ['themes' => []], 'plan' => ['toets' => [13 => 'Toets A2 · 1', 15 => 'Toets A2 · 2'], 'examen' => [18 => 'Examen A2']]],
];
$rows = [];   // theme id => list of rows
foreach ($levels as $lv => $L) {
$plan = $L['plan'];
foreach ($L['boek']['themes'] as $bt) {
    $tid = (string) $bt['id'];
    $have = [];
    foreach (($built[$tid]['lessons'] ?? []) as $l) {
        if (is_test($l) && !empty($l['ready'])) {
            $have[$l['kind']] = true;
            $rows[$tid][] = ['id' => $l['id'], 'kind' => $l['kind'], 'nl' => $l['nl'], 'en' => $l['en'], 'n' => (int) $l['questions'], 'pass' => (float) $l['pass']];
        }
    }
    if (empty($have['so'])) {
        $rows[$tid][] = ['kind' => 'so', 'nl' => 'SO Thema ' . $tid, 'en' => 'Quiz — Thema ' . $tid . ' (' . $bt['en'] . ')', 'soon' => true];
    }
    foreach (['toets', 'examen'] as $k) {
        if (isset($plan[$k][(int) $tid]) && empty($have[$k])) {
            $rows[$tid][] = ['kind' => $k, 'nl' => $plan[$k][(int) $tid], 'en' => $k === 'examen' ? "Final exam of $lv — all eight themes" : 'Test — everything up to Thema ' . $tid, 'soon' => true];
        }
    }
}
}
$kindLabel = ['so' => 'SO', 'toets' => 'Toets', 'examen' => 'Examen'];

page_start('Cijferlijst · Grades', [
    'back'        => '/a1',
    'og_title'    => 'Cijferlijst · Grades — Leer NL',
    'description' => 'Your grades for every quiz (SO), test (toets) and exam, with the weighted average — Dutch school style, from 1 to 10.',
    'og_image'    => 'cijfers',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/cijfers.css'],
    'scripts'     => ['/assets/js/cijfers.js'],
]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Cijfers · Grades</p>
        <h1 class="display-small"><span lang="nl">Cijferlijst</span></h1>
        <p class="body-large en">Like the grade book of a Dutch school: your best grade for every SO, toets and exam, and your average.</p>
      </div>
    </section>

    <div class="container lesson-body cijfers" id="cijfers">

      <section class="card cijfers-how">
        <h2 class="title-large"><span lang="nl">Hoe werkt het?</span> <span class="en title-medium">· How it works</span></h2>
        <ul class="body-medium">
          <li>Dutch grades go from <b>1</b> to <b>10</b>. A <b>5,5</b> or higher is a pass (<i lang="nl">een voldoende</i>); Dutch writes a comma, so 6,8 = 6.8.</li>
          <li>In the average a <b>SO</b> counts once, a <b>toets</b> 3 times and an <b>examen</b> 5 times.</li>
          <li>Nothing gets locked. Is a grade or your average too low? Redo the SO or toets — new questions every time. Only your best grade counts.</li>
        </ul>
        <p class="cijfers-legend body-small" aria-label="Kleuren · Colors">
          <span class="grade-chip grade--darkred">4,0</span><span class="grade-chip grade--red">5,4</span><span class="grade-chip grade--orange">5,5</span>
          <span class="grade-chip grade--yellow">6,0</span><span class="grade-chip grade--green">8,0</span><span class="grade-chip grade--darkgreen">10</span>
        </p>
      </section>

<?php foreach ($levels as $lv => $L): ?>
      <div class="cijfers-level" data-level="<?= h($lv) ?>"<?= $lv === 'A2' ? ' data-unlock="a2"' : '' ?>>
      <section class="card cijfers-avg" aria-live="polite">
        <div class="cijfers-avg__grade grade-chip" data-avg>—</div>
        <div class="cijfers-avg__body">
          <p class="label-large eyebrow"><?= h($lv) ?> · Gemiddelde · Average</p>
          <p class="headline-small" lang="nl" data-avg-nl><?= $lv === 'A2' ? 'Opent na A1' : 'Nog geen cijfers' ?></p>
          <p class="body-medium en" data-avg-en><?= $lv === 'A2' ? 'A2 opens when you finish A1 with an average of 5.5 or higher.' : 'Do a SO or toets — your grade shows up here.' ?></p>
        </div>
      </section>
<?php foreach ($L['boek']['themes'] as $bt): $tid = (string) $bt['id']; ?>
      <section class="cijfers-theme">
        <h2 class="title-large"><span class="label-large eyebrow"><?= h($lv) ?> · Thema <?= h($tid) ?></span> <span lang="nl"><?= h($bt['nl']) ?></span></h2>
        <ul class="cijfers-list" role="list">
<?php foreach ($rows[$tid] ?? [] as $r): $w = test_weight($r['kind']); ?>
<?php if (!empty($r['soon'])): ?>
          <li class="cijfers-row card is-soon">
            <span class="cijfers-row__kind label-medium"><?= h($kindLabel[$r['kind']]) ?></span>
            <span class="cijfers-row__text"><span class="title-medium" lang="nl"><?= h($r['nl']) ?></span><span class="body-small en"><?= h($r['en']) ?> · binnenkort · coming soon</span></span>
            <span class="cijfers-row__weight label-medium" title="Telt <?= $w ?>× · counts <?= $w ?>×">×<?= $w ?></span>
            <span class="grade-chip cijfers-row__grade">—</span>
          </li>
<?php else: ?>
          <li class="cijfers-row card" data-test-id="<?= h($r['id']) ?>" data-n="<?= $r['n'] ?>" data-pass="<?= h((string) $r['pass']) ?>" data-weight="<?= $w ?>">
            <span class="cijfers-row__kind label-medium"><?= h($kindLabel[$r['kind']]) ?></span>
            <a class="cijfers-row__text state-layer" href="<?= h(lesson_url($r['id'])) ?>"><span class="title-medium" lang="nl"><?= h($r['nl']) ?></span><span class="body-small en"><?= h($r['en']) ?> <span class="cijfers-row__state"></span></span></a>
            <span class="cijfers-row__weight label-medium" title="Telt <?= $w ?>× · counts <?= $w ?>×">×<?= $w ?></span>
            <span class="grade-chip cijfers-row__grade">—</span>
          </li>
<?php endif; ?>
<?php endforeach; ?>
        </ul>
      </section>
<?php endforeach; ?>
      </div>
<?php endforeach; ?>
      <p class="lesson-list__foot body-medium">Your grades stay only in this browser — they travel with your points in the progress file.
        <a class="btn btn--text btn--sm state-layer" href="/voortgang"><?= icon('devices') ?> Naar een ander apparaat · To another device</a></p>
    </div>
  </main>
<?php
page_end();
