<?php
/**
 * Kruiswoordpuzzel · Crossword. A new grid every time, built in the browser from the words the
 * learner has unlocked (finished lessons + imported Duolingo/list words). English clue → Dutch word.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$themes = load_json('themes.json') ?? ['themes' => []];
$clues  = load_json('kruiswoord.json')['clues'] ?? [];

// People's names make poor crossword answers.
$names = [];
foreach ((load_json('spel.json')['words'] ?? []) as $w) {
    if (array_intersect($w['cats'] ?? [], ['name'])) { $names[mb_strtolower($w['nl'])] = true; }
}

$words = [];
$seen = [];
foreach (own_dictionary($themes) as $e) {
    $first = explode(' · ', $e['nl'])[0];
    $art = preg_match('/^(de|het)\s+(\S+)$/iu', $first, $m) ? mb_strtolower($m[1]) : null;
    $hw = rtrim($art ? $m[2] : $first, '.,!?');
    $key = mb_strtolower($hw);
    if (isset($names[$key]) || isset($seen[$key])) { continue; }
    if (!preg_match('/^\p{L}{3,12}$/u', $hw)) { continue; }          // single words only, 3–12 letters
    if (preg_match('/^\d/', $e['en'])) { continue; }                 // numbers: the clue would give it away
    $seen[$key] = true;
    $words[] = ['a' => $hw, 'en' => $e['en'], 'lesson' => $e['lesson'], 'art' => $art, 'clue' => $clues[$key] ?? null];
}

page_start('Kruiswoordpuzzel · Crossword', [
    'og_title'    => 'Kruiswoordpuzzel · Dutch crossword',
    'description' => 'A new Dutch crossword every time, made from the words you know. Read the English clue, type the Dutch word.',
    'og_image'    => 'kruiswoord',
    'back'    => '/spellen.php',
    'styles'  => ['/assets/css/kruiswoord.css'],
    'scripts' => ['/assets/js/woorden.js', '/assets/js/kruiswoord.js'],
    'unlock'  => 'kruiswoord',
]);
?>
  <main id="main" class="kw" data-words="<?= h(json_encode($words, JSON_UNESCAPED_UNICODE)) ?>" data-clues="<?= h(json_encode($clues, JSON_UNESCAPED_UNICODE)) ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Spel · Game</p>
        <h1 class="display-small"><span lang="nl">Kruiswoordpuzzel</span></h1>
        <p class="body-large en">Read the English clue and type the Dutch word. Every puzzle is new, made from the words you've unlocked.</p>
      </div>
    </section>

    <div class="container kw-body">
      <div class="kw-bar card">
        <div class="kw-size" role="group" aria-label="Grootte · Size">
          <button type="button" class="kw-size__btn state-layer" data-size="6" aria-pressed="false">Klein · Small</button>
          <button type="button" class="kw-size__btn state-layer" data-size="10" aria-pressed="true">Middel · Medium</button>
          <button type="button" class="kw-size__btn state-layer" data-size="15" aria-pressed="false">Groot · Large</button>
        </div>
        <button type="button" class="btn btn--tonal state-layer kw-new"><?= icon('shuffle') ?> Nieuwe puzzel · New puzzle</button>
      </div>

      <p class="kw-empty card body-large" hidden></p>

      <div class="kw-game" hidden>
        <div class="kw-current card" aria-live="polite">
          <span class="kw-current__num label-large"></span>
          <span class="kw-current__clue body-large"></span>
        </div>
        <div class="kw-gridwrap"><div class="kw-grid" role="grid" aria-label="Kruiswoordpuzzel · Crossword grid"></div></div>
        <div class="kw-actions">
          <button type="button" class="btn btn--filled state-layer kw-check"><?= icon('check') ?> Controleer · Check</button>
          <button type="button" class="btn btn--tonal state-layer kw-letter"><?= icon('lightbulb') ?> Letter</button>
          <button type="button" class="btn btn--tonal state-layer kw-art"><?= icon('lightbulb') ?> de / het?</button>
          <button type="button" class="btn btn--text state-layer kw-reveal"><?= icon('visibility') ?> Toon woord · Show word</button>
        </div>
        <p class="kw-feedback body-large" aria-live="polite"></p>
        <div class="kw-clues">
          <section class="kw-cluelist"><h2 class="title-medium"><span lang="nl">Horizontaal</span> · Across</h2><ol class="kw-across"></ol></section>
          <section class="kw-cluelist"><h2 class="title-medium"><span lang="nl">Verticaal</span> · Down</h2><ol class="kw-down"></ol></section>
        </div>
        <p class="body-small en kw-note">Tip: in Dutch crosswords <b>IJ</b> often takes one square — here every letter has its own square, so <i lang="nl">ijs</i> is I-J-S. Accents don't matter.</p>
      </div>
    </div>
  </main>
<?php page_end(); ?>
