<?php
/**
 * Theorie · CBR car theory (B) practice — CONCEPT, to be reviewed before it's linked from the home page.
 * Theory in the 8 CBR topics, random priority junctions, random rule questions and a mock exam
 * (50 questions, 30 minutes, 44 to pass). Dutch / English switch. Nothing is saved.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$theorie = load_json('theorie.json') ?? not_found();

page_start('Theorie · CBR car theory', [
    'back'        => '/extra.php',
    'og_title'    => 'Theorie-examen auto · CBR practice',
    'description' => 'Practise the Dutch car theory exam (CBR, licence B): theory in 8 topics, random priority junctions and a mock exam — in Dutch or English.',
    'og_image'    => 'theorie',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/spel.css', '/assets/css/theorie.css'],
    'scripts'     => ['/assets/js/theorie.js'],
]);
?>
  <main id="main" class="theorie" data-theorie="<?= h(json_encode($theorie, JSON_UNESCAPED_UNICODE)) ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Theorie · Car licence B</p>
        <h1 class="display-small"><span lang="nl">Theorie-examen auto</span></h1>
        <p class="body-large en">Practise for the CBR theory exam. Every question is generated at random — no two tests are the same.</p>
<?php if (($theorie['status'] ?? '') === 'concept'): ?>
        <p class="th-concept body-medium"><?= icon('lightbulb') ?> <span><b>Concept</b> — this page is still being checked. Always compare with official CBR material.</span></p>
<?php endif; ?>
        <div class="spel-mode th-lang" role="group" aria-label="Taal · Language">
          <button type="button" class="spel-mode__btn state-layer th-lang__btn" data-lang="nl" aria-pressed="true">Nederlands</button>
          <button type="button" class="spel-mode__btn state-layer th-lang__btn" data-lang="en" aria-pressed="false">English</button>
        </div>
<?php if (!empty($theorie['compare']['order'])): ?>
        <label class="th-cmp">
          <span class="label-large th-cmp__label">Vergelijk met · Compare with</span>
          <select class="text-field th-cmp__select">
            <option value="">— Niet vergelijken · No comparison —</option>
<?php foreach ($theorie['compare']['order'] as $key): $r = $theorie['compare'][$key] ?? null; if (!$r) { continue; } ?>
            <option value="<?= h($key) ?>"><?= h($r['name']['nl']) ?><?= $r['name']['nl'] !== $r['name']['en'] ? ' · ' . h($r['name']['en']) : '' ?></option>
<?php endforeach; ?>
          </select>
        </label>
<?php endif; ?>
      </div>
    </section>

    <div class="container lesson-body">
      <div class="spel-tabs th-tabs" role="tablist" aria-label="Theorie">
        <button type="button" class="spel-tab state-layer" role="tab" data-tab="theorie" aria-selected="true"><?= icon('menu_book') ?><span><span lang="nl">Theorie</span> <span class="spel-tab__en">Theory</span></span></button>
        <button type="button" class="spel-tab state-layer" role="tab" data-tab="voorrang" aria-selected="false" tabindex="-1"><?= icon('shuffle') ?><span><span lang="nl">Voorrang</span> <span class="spel-tab__en">Priority</span></span></button>
        <button type="button" class="spel-tab state-layer" role="tab" data-tab="oefenen" aria-selected="false" tabindex="-1"><?= icon('quiz') ?><span><span lang="nl">Oefenen</span> <span class="spel-tab__en">Practise</span></span></button>
        <button type="button" class="spel-tab state-layer" role="tab" data-tab="examen" aria-selected="false" tabindex="-1"><?= icon('school') ?><span><span lang="nl">Examen</span> <span class="spel-tab__en">Mock exam</span></span></button>
      </div>

      <div class="spel-panel" id="panel-theorie" role="tabpanel"><div class="th-theory"></div></div>

      <div class="spel-panel" id="panel-voorrang" role="tabpanel" hidden>
        <div class="th-bar"><span class="score label-large th-score"></span>
          <button type="button" class="btn btn--filled state-layer th-next" data-mode="voorrang"><?= icon('casino') ?> Nieuw kruispunt · New junction</button></div>
        <div class="th-prio"></div>
      </div>

      <div class="spel-panel" id="panel-oefenen" role="tabpanel" hidden>
        <div class="th-bar"><span class="score label-large th-score"></span>
          <button type="button" class="btn btn--filled state-layer th-next" data-mode="oefenen"><?= icon('casino') ?> Nieuwe vraag · New question</button></div>
        <div class="th-mix"></div>
      </div>

      <div class="spel-panel" id="panel-examen" role="tabpanel" hidden><div class="th-exam"></div></div>
    </div>
  </main>
<?php
page_end();
