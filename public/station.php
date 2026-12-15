<?php
/**
 * Op tijd! · Get there on time. Five simplified places — Utrecht Centraal (train), Schiphol (gates),
 * the new bus station at Groningen Hoofdstation, Amsterdam metro 52 and Utrecht tram 22 — plus
 * journeys that chain them together. Listen to Dutch announcements (built from recorded pieces, like
 * real announcements) or read the screens, and get to the right platform, gate, stop or bus in time.
 * Nothing is saved.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$station = load_json('station.json') ?? not_found();
// Which pieces are recorded already, per audio folder (the game shows the text when a piece is missing).
$have = [];
foreach (station_audio_groups($station) as $folder => $needs) {
    $have[$folder] = [];
    foreach ($needs['native'] as $slug => $text) {
        if (is_file(AUDIO_DIR . '/' . audio_file($folder, (string)$slug, 'native'))) { $have[$folder][] = (string)$slug; }
    }
}
$have['letters'] = [];
foreach (STATION_LETTERS as $name) {
    if (is_file(AUDIO_DIR . '/' . audio_file('letters', $name, 'native'))) { $have['letters'][] = $name; }
}

page_start('Op tijd! · Travel game', [
    'back'        => '/spellen',
    'og_title'    => 'Op tijd! · Dutch travel game',
    'description' => 'Train, plane, bus, metro and tram: listen to Dutch announcements, read the screens and get to the right platform, gate or stop before you miss it.',
    'og_image'    => 'station',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/station.css'],
    'scripts'     => ['/assets/js/station-core.js', '/assets/js/station-trein.js', '/assets/js/station-schiphol.js',
                      '/assets/js/station-bus.js', '/assets/js/station-rit.js', '/assets/js/station-reizen.js', '/assets/js/station.js'],
    'unlock'      => 'station',
]);
?>
  <main id="main" class="station"
        data-station="<?= h(json_encode($station, JSON_UNESCAPED_UNICODE)) ?>"
        data-have="<?= h(json_encode($have)) ?>"
        data-letters="<?= h(json_encode(STATION_LETTERS)) ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Spel · Game</p>
        <h1 class="display-small"><span lang="nl">Op tijd!</span></h1>
        <p class="body-large en st-intro">Listen to the announcements and get to the right platform before your train leaves.</p>
      </div>
    </section>

    <div class="container lesson-body">
      <div class="st-places" role="tablist" aria-label="Waar ben je? · Where are you?"></div>

      <div class="st-journeys" hidden></div>
      <div class="card st-jstrip" hidden></div>

      <div class="st-game">
        <div class="st-levels st-levels--main" role="group" aria-label="Niveau · Level"></div>
        <p class="st-level-info body-medium en"></p>

        <div class="st-top">
          <div class="card st-ticket" aria-live="polite">
            <span class="label-medium st-ticket__label"></span>
            <b class="title-large st-ticket__train" lang="nl">—</b>
            <span class="body-medium st-ticket__en en"></span>
          </div>
          <div class="card st-clock" aria-label="Klok · Clock">
            <span class="label-medium"><span lang="nl">Tijd</span> · Time</span>
            <b class="st-clock__time">--:--</b>
            <div class="st-speed" role="group" aria-label="Snelheid · Game speed">
              <button type="button" class="st-speed__btn state-layer" data-speed="1" aria-pressed="true" title="Normaal · Normal speed">1×</button>
              <button type="button" class="st-speed__btn state-layer" data-speed="2" aria-pressed="false" title="Sneller · 2× faster">2×</button>
              <button type="button" class="st-speed__btn state-layer" data-speed="4" aria-pressed="false" title="Veel sneller · 4× faster">4×</button>
            </div>
          </div>
          <div class="st-actions">
            <button type="button" class="btn btn--filled state-layer st-start"><?= icon('play_arrow') ?> <span>Start</span></button>
            <button type="button" class="btn btn--filled state-layer st-act" hidden></button>
            <button type="button" class="btn btn--tonal state-layer st-replay" disabled><?= icon('replay') ?> Herhaal omroep · Repeat</button>
            <button type="button" class="btn btn--text btn--sm state-layer st-subs" aria-pressed="false"><?= icon('visibility') ?> Tekst · Text</button>
          </div>
        </div>

        <div class="st-sub card" aria-live="polite" hidden>
          <span class="st-sub__icon" aria-hidden="true"><?= icon('volume_up') ?></span>
          <div class="st-sub__body">
            <p class="st-sub__nl body-large" lang="nl"></p>
            <p class="st-sub__en body-medium en"></p>
            <p class="st-sub__missing body-medium" hidden>(Nog niet opgenomen · not recorded yet — read along instead.)</p>
          </div>
        </div>

        <div class="st-stage">
          <div class="st-left">
            <div class="card st-map-wrap">
              <svg class="st-map" viewBox="0 0 1000 640" role="img" aria-label="Plattegrond · Map"></svg>
              <div class="st-result" hidden></div>
            </div>
            <div class="st-go"></div>
          </div>
          <div class="card st-board">
            <h2 class="title-medium st-board__title" lang="nl">Vertrek · Departures</h2>
            <div class="st-screen" hidden>
              <span class="label-medium st-screen__small"></span>
              <b class="st-screen__big" lang="nl"></b>
              <span class="st-screen__lamp" hidden></span>
            </div>
            <div class="st-linemap" hidden></div>
            <table class="st-board__table body-medium">
              <thead><tr></tr></thead>
              <tbody></tbody>
            </table>
            <p class="st-board__note body-medium en"></p>
          </div>
        </div>

        <aside class="card info-card st-help">
          <div class="info-card__icon" aria-hidden="true"><?= icon('lightbulb') ?></div>
          <div class="info-card__body"></div>
        </aside>
      </div>
    </div>
  </main>
<?php
page_end();
