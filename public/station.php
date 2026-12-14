<?php
/**
 * Op tijd! · Station game at (a simplified) Utrecht Centraal.
 * Listen to Dutch announcements (built from recorded pieces, like real station announcements)
 * and walk to the right platform before your train leaves. Nothing is saved.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$station = load_json('station.json') ?? not_found();
// Which pieces are recorded already (the game shows the text when a piece is missing).
$have = [];
foreach (station_audio_needs($station)['native'] as $slug => $text) {
    if (is_file(AUDIO_DIR . '/' . audio_file('station', $slug, 'native'))) { $have[] = $slug; }
}

page_start('Op tijd! · Station game', [
    'back'        => '/spellen.php',
    'og_title'    => 'Op tijd! · Dutch station game',
    'description' => 'Utrecht Centraal: listen to Dutch train announcements and get to the right platform before your train leaves.',
    'og_image'    => 'station',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/station.css'],
    'scripts'     => ['/assets/js/station.js'],
    'unlock'      => 'station',
]);
?>
  <main id="main" class="station"
        data-station="<?= h(json_encode($station, JSON_UNESCAPED_UNICODE)) ?>"
        data-have="<?= h(json_encode($have)) ?>">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Spel · Game</p>
        <h1 class="display-small"><span lang="nl">Op tijd!</span></h1>
        <p class="body-large en">Utrecht Centraal. Listen to the announcements and get to the right platform before your train leaves.</p>
      </div>
    </section>

    <div class="container lesson-body">
      <div class="st-levels" role="group" aria-label="Niveau · Level"></div>
      <p class="st-level-info body-medium en"></p>

      <div class="st-top">
        <div class="card st-ticket" aria-live="polite">
          <span class="label-medium st-ticket__label"><?= icon('task_alt') ?> <span lang="nl">Jouw trein</span> · Your train</span>
          <b class="title-large st-ticket__train" lang="nl">—</b>
          <span class="body-medium st-ticket__en en"></span>
        </div>
        <div class="card st-clock" aria-label="Klok · Clock">
          <span class="label-medium"><span lang="nl">Tijd</span> · Time</span>
          <b class="st-clock__time">--:--</b>
        </div>
        <div class="st-actions">
          <button type="button" class="btn btn--filled state-layer st-start"><?= icon('play_arrow') ?> <span>Start</span></button>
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
          <svg class="st-map" viewBox="0 0 1000 640" role="img" aria-label="Plattegrond van het station · Station map"></svg>
          <div class="st-result" hidden></div>
        </div>
        <div class="st-go">
          <p class="label-large"><span lang="nl">Loop naar spoor</span> · Walk to platform</p>
          <div class="st-go__buttons" role="group" aria-label="Loop naar spoor · Walk to platform"></div>
        </div>
        </div>
        <div class="card st-board">
          <h2 class="title-medium"><span lang="nl">Vertrek</span> · Departures</h2>
          <table class="st-board__table body-medium">
            <thead><tr><th lang="nl">Tijd</th><th lang="nl">Naar</th><th lang="nl">Spoor</th><th lang="nl">Opm.</th></tr></thead>
            <tbody></tbody>
          </table>
          <p class="st-board__note body-medium en"></p>
        </div>
      </div>



      <aside class="card info-card st-help">
        <div class="info-card__icon" aria-hidden="true"><?= icon('lightbulb') ?></div>
        <div class="info-card__body">
          <h2 class="title-large"><span lang="nl">Woorden op het station</span> <span class="en title-medium">· Station words</span></h2>
          <p class="body-large"><b lang="nl">spoor</b> = platform/track · <b lang="nl">vertrekt</b> = departs · <b lang="nl">in plaats van</b> = instead of ·
            <b lang="nl">vertraging</b> = delay · <b lang="nl">rijdt niet</b> = isn't running · <b lang="nl">overstappen</b> = to change trains ·
            <b lang="nl">reizigers</b> = passengers · <b lang="nl">ongeveer</b> = about.</p>
          <p class="body-large">Platforms have an <b>a</b> part (near the hall) and a <b>b</b> part (further down). 7b means: track 7, the far end.
            Times are said as two numbers: <span lang="nl">veertien twaalf</span> = 14:12.</p>
        </div>
      </aside>
    </div>
  </main>
<?php
page_end();
