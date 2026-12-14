<?php
/**
 * Voortgang · Progress — save everything this site keeps on the device to one ".leernl" file
 * (a ZIP) and load it on another device. Nothing goes to the server.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

page_start('Voortgang opslaan · Save progress', [
    'back'        => '/',
    'og_title'    => 'Voortgang opslaan · Save your progress — Leer NL',
    'description' => 'Move your lessons, profile and recordings between your phone and computer with one small file.',
    'og_image'    => 'voortgang',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/voortgang.css'],
    'scripts'     => ['/assets/js/voortgang-format.js', '/assets/js/voortgang.js'],
]);
?>
  <main id="main" class="voortgang">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Voortgang · Progress</p>
        <h1 class="display-small"><span lang="nl">Voortgang meenemen</span></h1>
        <p class="body-large en">Switch between your phone and computer: save your progress to one file here, open it on the other device.</p>
      </div>
    </section>

    <div class="container lesson-body vg">
      <aside class="card info-card">
        <div class="info-card__icon" aria-hidden="true"><?= icon('devices') ?></div>
        <div class="info-card__body">
          <p class="body-large" lang="nl">Deze site bewaart niets op de server. Je voortgang staat alleen op dit apparaat, in deze browser.</p>
          <p class="body-medium en">This site stores nothing on the server. Your progress lives only on this device, in this browser. The file below holds your finished lessons, your Zinnenmixer profile and your own recordings — your voice, so only share it with yourself.</p>
        </div>
      </aside>

      <section class="vg-block">
        <h2 class="headline-small"><span lang="nl">1. Opslaan</span> <span class="en title-medium">· Save</span></h2>
        <div class="card vg-card">
          <p class="label-large">Op dit apparaat · On this device</p>
          <ul class="vg-list vg-here"><li class="body-medium">…</li></ul>
          <div class="vg-actions">
            <button type="button" class="btn btn--filled state-layer vg-download"><?= icon('download') ?> Bestand opslaan · Save file</button>
            <button type="button" class="btn btn--tonal state-layer vg-share" hidden><?= icon('share') ?> Delen · Share</button>
          </div>
          <p class="body-medium en">You get a file like <code>leernl-voortgang-2026-12-14.leernl</code>. It's a normal ZIP file, so you can also open it to listen to your recordings.</p>
        </div>
      </section>

      <section class="vg-block">
        <h2 class="headline-small"><span lang="nl">2. Versturen naar je andere apparaat</span> <span class="en title-medium">· Send it to your other device</span></h2>
        <div class="card vg-card vg-tip">
          <p class="body-large" lang="nl"><b>Tip: Telegram — Bewaarde berichten</b></p>
          <p class="body-medium en"><b>Tip: Telegram "Saved Messages" (in Dutch: Bewaarde berichten).</b> It's a private chat with only yourself and works on every phone and computer. Send the file there (on a phone: tap <b>Delen · Share</b> and pick Telegram → Saved Messages; on a computer: drag the file into Saved Messages). On the other device, open Saved Messages, tap the file to download it, and pick it below.</p>
          <p class="body-medium en">Other ways work too: email it to yourself, AirDrop, Nearby Share, or a cloud folder (iCloud Drive, Google Drive, OneDrive).</p>
        </div>
      </section>

      <section class="vg-block">
        <h2 class="headline-small"><span lang="nl">3. Openen</span> <span class="en title-medium">· Load</span></h2>
        <div class="card vg-card vg-drop">
          <p class="body-large" lang="nl">Kies je <code>.leernl</code>-bestand.</p>
          <p class="body-medium en">Pick your <code>.leernl</code> file (or drop it here). You'll see what's in it first and choose what to import.</p>
          <input type="file" class="vg-file" hidden>
          <div class="vg-actions">
            <button type="button" class="btn btn--filled state-layer vg-pick"><?= icon('upload') ?> Bestand kiezen · Choose file</button>
          </div>
        </div>
        <div class="vg-preview" hidden></div>
      </section>
    </div>
  </main>
<?php
page_end();
