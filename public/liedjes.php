<?php
/**
 * Liedjes · Songs — listen to Dutch songs with the lyrics running along.
 * Lyrics are NOT stored here: the browser loads them live from LRCLIB (lrclib.net, CORS).
 * Video: YouTube's privacy-enhanced player (youtube-nocookie.com). Search uses /yt.php when the
 * server has a YOUTUBE_API_KEY, otherwise the learner pastes a YouTube link.
 * This page has its own Content-Security-Policy (docker/apache.conf) that allows those hosts.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$songs  = load_json('liedjes.json')['songs'] ?? [];
$themes = load_json('themes.json') ?? ['themes' => []];
$own    = array_map(fn($e) => ['nl' => $e['nl'], 'en' => $e['en'], 'lesson' => $e['lesson'], 'num' => $e['num']], own_dictionary($themes));
// Same check as yt.php: only a real-looking Google API key turns on YouTube search (else: paste a link)
$hasKey = (bool)preg_match('/^AIza[0-9A-Za-z_\-]{35}$/', trim((string)(getenv('YOUTUBE_API_KEY') ?: '')));

page_start('Liedjes · Dutch songs', [
    'back'        => '/spellen.php',
    'og_title'    => 'Liedjes · Learn Dutch with songs',
    'description' => 'Dutch songs with the lyrics running along with the video. Tap any word for its meaning.',
    'og_image'    => 'liedjes',
    'styles'      => ['/assets/css/liedjes.css'],
    'scripts'     => ['/assets/js/woorden.js', '/assets/js/liedjes.js'],
]);
?>
  <main id="main" class="ld"
        data-songs="<?= h(json_encode($songs, JSON_UNESCAPED_UNICODE)) ?>"
        data-own="<?= h(json_encode($own, JSON_UNESCAPED_UNICODE)) ?>"
        data-yt="<?= $hasKey ? '1' : '0' ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Spel · Luisteren · Listening</p>
        <h1 class="display-small"><span lang="nl">Liedjes</span></h1>
        <p class="body-large en">Listen to Dutch songs with the words running along. Tap any word to see what it means.</p>
      </div>
    </section>

    <div class="container ld-body">
      <!-- ===== Player (hidden until a song is picked) ===== -->
      <section class="ld-player" hidden aria-label="Speler · Player">
        <div class="ld-player__head">
          <button type="button" class="btn btn--text btn--sm state-layer ld-close"><?= icon('arrow_back') ?> Alle liedjes · All songs</button>
          <div class="ld-player__title">
            <h2 class="headline-small"></h2>
            <p class="body-medium en ld-player__artist"></p>
          </div>
        </div>
        <div class="ld-stage">
          <div class="ld-video card"><div id="ld-yt"></div><p class="ld-video__msg body-medium" hidden></p></div>
          <div class="ld-lyrics card" aria-live="off">
            <div class="ld-lyrics__bar">
              <span class="label-large ld-status"></span>
              <span class="ld-tools">
                <button type="button" class="icon-btn icon-btn--sm state-layer ld-earlier" title="Tekst eerder · Lyrics earlier (−0.5 s)" aria-label="Tekst eerder · Lyrics earlier">−</button>
                <span class="label-medium ld-offset" title="Verschuiving · Offset">0.0 s</span>
                <button type="button" class="icon-btn icon-btn--sm state-layer ld-later" title="Tekst later · Lyrics later (+0.5 s)" aria-label="Tekst later · Lyrics later">+</button>
                <button type="button" class="btn btn--tonal btn--sm state-layer ld-sync-start"><?= icon('graphic_eq') ?> Synchroniseren · Sync</button>
                <button type="button" class="btn btn--outlined btn--sm state-layer ld-tr-toggle" aria-pressed="false" title="Woord voor woord vertalen · Word-by-word English"><?= icon('translate') ?> Vertaling · Translation</button>
              </span>
            </div>
            <div class="ld-tr-bar" hidden>
              <p class="body-small en ld-tr-note">Word by word from our dictionary, not a real translation. Blank? Type your own meaning and press Enter — it's saved to Mijn woorden.</p>
              <div class="ld-tr-view" role="group" aria-label="Toon · Show">
                <button type="button" class="ld-tr-view__btn state-layer" data-view="nl" aria-pressed="true"><span lang="nl">Nederlands</span></button>
                <button type="button" class="ld-tr-view__btn state-layer" data-view="en" aria-pressed="false">English</button>
              </div>
            </div>
            <ol class="ld-lines" lang="nl"></ol>
          </div>
        </div>

        <div class="ld-sync card" hidden>
          <p class="title-medium"><span lang="nl">Tik mee</span> · Tap along</p>
          <p class="body-medium en">The song starts from the beginning. Tap <b>Nu · Now</b> (or press the space bar) exactly when each highlighted line starts. Made a mistake? Tap <b>Terug · Back</b>.</p>
          <div class="ld-sync__row">
            <button type="button" class="btn btn--filled state-layer ld-sync-tap"><?= icon('check') ?> Nu · Now</button>
            <button type="button" class="btn btn--tonal state-layer ld-sync-undo"><?= icon('backspace') ?> Terug · Back</button>
            <button type="button" class="btn btn--text state-layer ld-sync-stop"><?= icon('stop') ?> Klaar · Done</button>
          </div>
          <div class="ld-sync__out" hidden>
            <p class="body-medium en">These timings work on this device until you leave the page. To add them to the song list for everyone, copy the code and send it to whoever runs this site.</p>
            <textarea class="ld-sync__code" rows="3" readonly></textarea>
            <button type="button" class="btn btn--tonal btn--sm state-layer ld-sync-copy"><?= icon('check') ?> Kopiëren · Copy</button>
          </div>
        </div>

        <div class="ld-info">
          <section class="card ld-about"><h3 class="title-medium"><span lang="nl">Over dit liedje</span> · About</h3><p class="body-medium ld-about__nl" lang="nl"></p><p class="body-medium en ld-about__en"></p></section>
          <section class="card ld-notes"><h3 class="title-medium"><span lang="nl">Taaltips</span> · Language tips</h3><ul class="ld-notes__list"></ul></section>
        </div>
        <p class="body-small en ld-credit">Lyrics: <a href="https://lrclib.net" target="_blank" rel="noopener">LRCLIB</a> (loaded live, not stored here) · Video: YouTube · Word meanings: our dictionary.
          <a class="ld-yt-link" href="#" target="_blank" rel="noopener">Open op YouTube</a></p>
      </section>

      <!-- ===== Song list ===== -->
      <section class="ld-pick">
        <h2 class="headline-small"><span lang="nl">Uitgekozen liedjes</span> <span class="en title-medium">· Handpicked songs</span></h2>
        <ul class="ld-songs">
<?php foreach ($songs as $s): ?>
          <li><button type="button" class="card card--interactive ld-song state-layer" data-song="<?= h($s['id']) ?>">
            <span class="ld-song__icon" aria-hidden="true"><?= icon('play_arrow') ?></span>
            <span class="ld-song__text"><b class="title-medium" lang="nl"><?= h($s['title']) ?></b>
              <span class="body-medium en"><?= h($s['artist']) ?> · <?= (int)$s['year'] ?></span></span>
            <span class="label-medium ld-song__level"><?= h($s['level'] ?? '') ?></span>
          </button></li>
<?php endforeach; ?>
        </ul>
      </section>

      <!-- ===== Search any song ===== -->
      <section class="ld-find card">
        <h2 class="headline-small"><span lang="nl">Zoek een liedje</span> <span class="en title-medium">· Find any Dutch song</span></h2>
        <p class="body-medium en">Search the free lyrics library LRCLIB. Not every song is there, and the timing may be off — you can fix it with the sync tool.</p>
        <form class="ld-find__form" autocomplete="off">
          <label class="ld-field"><span class="visually-hidden">Titel of artiest · Title or artist</span>
            <input class="ld-input ld-q" type="search" placeholder="bijv. · e.g. Zoutelande BLØF" enterkeyhint="search" required></label>
          <button type="submit" class="btn btn--filled state-layer"><?= icon('search') ?> Zoeken · Search</button>
        </form>
        <ul class="ld-results" aria-live="polite"></ul>
        <div class="ld-video-pick" hidden>
          <p class="title-small ld-video-pick__for"></p>
          <ul class="ld-ytresults"></ul>
          <form class="ld-link-form" autocomplete="off">
            <label class="ld-field"><span class="body-medium en">Paste a YouTube link to this song:</span>
              <input class="ld-input ld-link" type="url" inputmode="url" placeholder="https://www.youtube.com/watch?v=…"></label>
            <button type="submit" class="btn btn--tonal state-layer"><?= icon('play_arrow') ?> Afspelen · Play</button>
          </form>
        </div>
      </section>
    </div>

    <div class="ld-word" role="dialog" aria-modal="false" aria-label="Woord · Word" hidden>
      <button type="button" class="icon-btn icon-btn--sm state-layer ld-word__close" aria-label="Sluiten · Close"><?= icon('close') ?></button>
      <p class="ld-word__nl headline-small" lang="nl"></p>
      <p class="ld-word__from body-small en"></p>
      <p class="ld-word__en body-large"></p>
      <div class="ld-word__actions">
        <a class="btn btn--text btn--sm state-layer ld-word__dict" href="/woordenboek.php"><?= icon('menu_book') ?> Woordenboek</a>
        <button type="button" class="btn btn--tonal btn--sm state-layer ld-word__add"><?= icon('star') ?> Mijn woorden · Save</button>
      </div>
    </div>
  </main>
<?php page_end(); ?>
