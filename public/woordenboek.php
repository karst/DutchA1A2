<?php
/**
 * Woordenboek · Dictionary. Search Dutch → English and English → Dutch.
 * Shows every word (never locked): the site's own lesson words first (with lesson, pronunciation
 * hint and audio), then the learner's imported words (device only), then FreeDict (GPL).
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$themes = load_json('themes.json') ?? ['themes' => []];
$own = own_dictionary($themes);

page_start('Woordenboek · Dictionary', [
    'og_title'    => 'Woordenboek · Dutch–English dictionary',
    'description' => 'Look up Dutch and English words: the words from the lessons with pronunciation and audio, your own Duolingo words, and a full Dutch–English dictionary.',
    'og_image'    => 'woordenboek',
    'back'    => '/',
    'styles'  => ['/assets/css/woordenboek.css'],
    'scripts' => ['/assets/js/woorden.js', '/assets/js/woordenboek.js'],
]);
?>
  <main id="main" class="wb" data-own="<?= h(json_encode($own, JSON_UNESCAPED_UNICODE)) ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Opzoeken · Look it up</p>
        <h1 class="display-small"><span lang="nl">Woordenboek</span></h1>
        <p class="body-large en">Type a Dutch or an English word. Words from the lessons come first — with the pronunciation and the audio.</p>
      </div>
    </section>

    <div class="container wb-body">
      <form class="wb-search card" role="search" action="#" autocomplete="off">
        <label class="wb-search__field">
          <?= icon('search') ?>
          <span class="visually-hidden">Zoek een woord · Search for a word</span>
          <input class="text-field wb-input" type="search" name="q" placeholder="huis, bicycle, gezellig …" autocapitalize="off" spellcheck="false" enterkeyhint="search">
        </label>
        <div class="wb-dir" role="group" aria-label="Richting · Direction">
          <button type="button" class="wb-dir__btn state-layer" data-dir="both" aria-pressed="true">NL ⇄ EN</button>
          <button type="button" class="wb-dir__btn state-layer" data-dir="nl" aria-pressed="false">NL → EN</button>
          <button type="button" class="wb-dir__btn state-layer" data-dir="en" aria-pressed="false">EN → NL</button>
        </div>
      </form>

      <p class="wb-status body-medium en" aria-live="polite"></p>
      <div class="wb-results"></div>

      <section class="wb-intro card">
        <h2 class="title-large"><?= icon('menu_book') ?> <span lang="nl">Wat zit erin?</span> <span class="en title-medium">· What's in it?</span></h2>
        <ul class="body-large wb-intro__list">
          <li><b><?= count($own) ?></b> words from the lessons, with a pronunciation hint and (where recorded) audio.</li>
          <li class="wb-intro__mine">Your own words from Duolingo or a word list — <a href="/voortgang.php#woorden">import them on the progress page</a>.</li>
          <li>About 20,000 more words from <a href="https://freedict.org" rel="noopener" target="_blank">FreeDict</a> (Dutch–English, GPL). Short translations, no pronunciation — good for a quick check.</li>
        </ul>
      </section>
    </div>
  </main>
<?php page_end(); ?>
