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
    'scripts'     => ['/assets/js/voortgang-format.js', '/assets/js/woorden.js', '/assets/js/voortgang.js', '/assets/js/woordenschat.js'],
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

      <section class="vg-block" id="woorden">
        <h2 class="headline-small"><span lang="nl">4. Je woordenschat</span> <span class="en title-medium">· Your vocabulary from Duolingo</span></h2>
        <div class="card vg-card ws">
          <p class="body-large en">Already know words from Duolingo? Add them here. They count as <b>unlocked</b> in the Zinnenmixer and the crossword,
            and show up in the <a href="/woordenboek.php">dictionary</a> as your words. They're kept on this device only (and in your progress file).</p>
          <ul class="vg-list ws-here"><li class="body-medium">…</li></ul>
          <form class="ws-duome" autocomplete="off">
            <label class="ws-field">
              <span class="label-large">Duolingo-gebruikersnaam · Duolingo username</span>
              <span class="ws-row">
                <input class="text-field ws-user" name="user" type="text" inputmode="text" autocapitalize="off" spellcheck="false" placeholder="bijv. · e.g. Hibiki_Specs" maxlength="40" pattern="[A-Za-z0-9_.\-]{1,40}" required>
                <button type="submit" class="btn btn--filled state-layer ws-fetch"><?= icon('download') ?> Ophalen · Fetch</button>
              </span>
            </label>
            <p class="body-small en">We ask <a href="https://duome.eu" target="_blank" rel="noopener">duome.eu</a> (an unofficial Duolingo statistics site) for your public word list. Only words you've <b>learned</b> are taken, and only from the Dutch course for English speakers. Your profile must be public on Duolingo.</p>
          </form>
          <div class="ws-result" hidden></div>
          <details class="ws-manual">
            <summary class="title-small">Lukt het niet? Plak je woordenlijst · Doesn't work? Paste a word list</summary>
            <div class="ws-manual__body">
              <p class="body-medium en">One word per line, like <code>appel - apple</code> (a translation is optional). You can copy the word list from your duome page or from a PDF of it.
                Or pick a saved duome page (<code>.html</code>, saved after opening the <b>Words</b> tab).</p>
              <textarea class="text-field ws-paste" rows="6" placeholder="appel - apple&#10;fiets - bike&#10;gezellig"></textarea>
              <div class="vg-actions">
                <button type="button" class="btn btn--tonal state-layer ws-add-list"><?= icon('check') ?> Lijst toevoegen · Add list</button>
                <button type="button" class="btn btn--text state-layer ws-pick-page"><?= icon('upload') ?> Opgeslagen pagina · Saved page</button>
                <input type="file" class="ws-page-file" accept=".html,.htm,text/html" hidden>
              </div>
            </div>
          </details>
          <div class="vg-actions">
            <a class="btn btn--text state-layer" href="/woordenboek.php"><?= icon('menu_book') ?> Woordenboek · Dictionary</a>
            <button type="button" class="btn btn--text state-layer ws-clear" hidden><?= icon('delete') ?> Woorden wissen · Remove imported words</button>
          </div>
        </div>
      </section>
    </div>
  </main>
<?php
page_end();
