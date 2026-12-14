<?php
/**
 * Spellen · Games — one place for all games ("spel" = both "game" and "spelling").
 * The page itself is always open; each game card shows its own lock until its milestone is reached.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

page_start('Spellen · Games', [
    'back'        => '/',
    'og_title'    => 'Spellen · Dutch games — Leer NL',
    'description' => 'Play with the Dutch you know: a sentence mixer in your own voice, a train-station listening game and a crossword.',
    'og_image'    => 'spellen',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/spellen.css'],
]);
?>
  <main id="main" class="spellen">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Spel · Game <span class="en">— and in Dutch, <i lang="nl">spellen</i> also means "to spell"</span></p>
        <h1 class="display-small"><span lang="nl">Spellen</span></h1>
        <p class="body-large en">Play with the Dutch you know. New games open as you collect points in the lessons.</p>
      </div>
    </section>

    <div class="container spellen-body">
      <div class="level-grid">
        <a class="card card--interactive level-card practice-card practice-card--game" data-unlock="zinnenmixer" href="/spel.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="cookie9"/></svg>
            <?= icon('casino', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Zinnenmixer</span> <span class="en title-medium">· Sentence mixer</span></h2>
          <p class="body-large">Record words in your own voice — the game mixes them into new sentences to translate, type or write down.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Spelen · Play <?= icon('arrow_forward') ?></span>
        </a>
        <a class="card card--interactive level-card practice-card practice-card--station" data-unlock="station" href="/station.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="softBurst"/></svg>
            <?= icon('train', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Op tijd!</span> <span class="en title-medium">· Station game</span></h2>
          <p class="body-large">Utrecht Centraal: listen to the Dutch announcements and get to the right platform before your train leaves.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Instappen · Board <?= icon('arrow_forward') ?></span>
        </a>
        <a class="card card--interactive level-card practice-card practice-card--puzzle" data-unlock="kruiswoord" href="/kruiswoord.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="clover4"/></svg>
            <?= icon('grid_on', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Kruiswoordpuzzel</span> <span class="en title-medium">· Crossword</span></h2>
          <p class="body-large">A new crossword every time, made from the words you know: read the English clue, type the Dutch word.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Puzzelen · Solve <?= icon('arrow_forward') ?></span>
        </a>
        <a class="card card--interactive level-card practice-card practice-card--songs" href="/liedjes.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="sunny"/></svg>
            <?= icon('volume_up', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Liedjes</span> <span class="en title-medium">· Songs</span></h2>
          <p class="body-large">Dutch songs with the words running along with the video. Tap any word to see what it means.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Luisteren · Listen <?= icon('arrow_forward') ?></span>
        </a>
        <a class="card card--interactive level-card practice-card practice-card--dict" href="/woordenboek.php">
          <div class="level-badge" aria-hidden="true">
            <svg viewBox="0 0 100 100"><path data-shape="flower"/></svg>
            <?= icon('menu_book', 'icon icon--xl practice-card__icon') ?>
          </div>
          <h2 class="headline-medium"><span class="nl" lang="nl">Woordenboek</span> <span class="en title-medium">· Dictionary</span></h2>
          <p class="body-large">Not a game, but handy while playing: look up any Dutch or English word.</p>
          <span class="btn btn--filled state-layer practice-card__cta">Opzoeken · Look up <?= icon('arrow_forward') ?></span>
        </a>
      </div>
      <p class="body-medium en spellen-note">Locked games show how many points they need. You earn points with every correct answer in the lessons — see <a href="/#mijlpalen">Mijlpalen · Milestones</a>.</p>
    </div>
  </main>
<?php page_end(); ?>
