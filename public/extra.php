<?php
/**
 * Extra · Extras — handy things that aren't lessons or games: the dictionary, the car theory practice (beta)
 * and the sources page. Always open (no milestones).
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

page_start('Extra · Extras', [
    'back'        => '/',
    'og_title'    => 'Extra · Dutch dictionary, car theory and more — Leer NL',
    'description' => 'Handy extras: a Dutch–English dictionary, Dutch car theory practice (beta) and where everything on the site comes from.',
    'og_image'    => 'extra',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/spellen.css'],
]);
?>
  <main id="main" class="spellen extra">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Extra · Extras</p>
        <h1 class="display-small"><span lang="nl">Extra</span></h1>
        <p class="body-large en">Handy things next to the lessons and games — always open, no points needed.</p>
      </div>
    </section>

    <div class="container spellen-body">
      <div class="level-grid">
        <a class="card card--interactive level-card practice-card practice-card--dict" href="/woordenboek.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="flower"/></svg>
            <?= icon('menu_book', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Woordenboek</span> <span class="en title-medium">· Dictionary</span></h2>
          <p class="body-large">Look up any Dutch or English word: the words from the lessons with audio, your Duolingo words, and 20,000 more.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Opzoeken · Look up <?= icon('arrow_forward') ?></span>
        </a>
        <a class="card card--interactive level-card practice-card practice-card--review" href="/theorie.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="clover4"/></svg>
            <?= icon('quiz', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Theorie-examen</span> <span class="en title-medium">· Car theory</span> <span class="extra-beta label-medium">Beta</span></h2>
          <p class="body-large">Practise for the Dutch car theory exam (CBR, licence B): priority at junctions, rules and a mock exam — in Dutch, with English help.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Oefenen · Practise <?= icon('arrow_forward') ?></span>
        </a>
        <a class="card card--interactive level-card practice-card practice-card--pron" href="/bronnen.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="sunny"/></svg>
            <?= icon('lightbulb', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Bronnen</span> <span class="en title-medium">· Sources</span></h2>
          <p class="body-large">Where everything comes from: the books and courses that inspired the lessons, the dictionary, songs, fonts and tools.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Bekijken · View <?= icon('arrow_forward') ?></span>
        </a>
      </div>
    </div>
  </main>
<?php page_end(); ?>
