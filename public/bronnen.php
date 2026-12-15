<?php
/**
 * Bronnen · Sources — every source this site was inspired by or checked against.
 * STANDING RULE: when a new source is used (for content, rules, design or code), add it here AND to README.md › Credits.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

page_start('Bronnen · Sources', [
    'back'        => '/extra.php',
    'og_title'    => 'Bronnen · Sources — Leer NL',
    'description' => 'The methods, websites and rules this Dutch learning site was inspired by or checked against.',
    'styles'      => ['/assets/css/lesson.css', '/assets/css/bronnen.css'],
]);
?>
  <main id="main">
    <section class="lesson-hero">
      <div class="container">
        <p class="label-large eyebrow">Bronnen · Sources</p>
        <h1 class="display-small"><span lang="nl">Waar dit op gebaseerd is</span></h1>
        <p class="body-large en">What this site was inspired by or checked against.</p>
      </div>
    </section>

    <div class="container lesson-body bronnen">
      <div class="card bronnen__intro">
        <p class="body-large" lang="nl">Alle teksten, oefeningen, tekeningen en opnames op deze site zijn zelf gemaakt. Van de lesmethodes hieronder nemen we de aanpak over (de volgorde van onderwerpen en de manier van oefenen), niet hun teksten of afbeeldingen.</p>
        <p class="body-medium en">All texts, exercises, drawings and recordings on this site are our own. From the teaching methods below we follow the approach (the order of topics and the way of practising), not their texts or images. This site is not affiliated with or endorsed by any of them.</p>
      </div>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Nederlands leren</span> <span class="en title-medium">· Learning Dutch</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium"><i>TaalCompleet A1 — Nederlands voor anderstaligen</i></b>
            <span class="body-medium">KleurRijker B.V., 2016 · ISBN 978-94-90807-22-1 · <a href="https://www.taalcompleet.nl/" rel="noopener">taalcompleet.nl</a></span>
            <span class="body-medium en">The order of themes and topics in Thema 1 and 2, the general approach (from level 0 to A1), and the outline of six themes with their number of lessons, which spreads the points milestones over the whole A1 path. Texts and exercises here are written for this site.</span>
          </li>
          <li class="card">
            <b class="title-medium">nt2taalmenu.nl</b>
            <span class="body-medium"><a href="https://nt2taalmenu.nl/" rel="noopener">nt2taalmenu.nl</a></span>
            <span class="body-medium en">Dutch-as-a-second-language practice material, used as a guide for topics and level (A1–A2). Nothing is copied from it.</span>
          </li>
          <li class="card">
            <b class="title-medium">Can't Dutch This — A1 course</b>
            <span class="body-medium en">An in-person A1 course (2025). The review track "Herhaling" (H1–H5) goes over the same grammar topics as classes 1–5, with our own sentences and exercises.</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Theorie-examen auto</span> <span class="en title-medium">· Car theory exam</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium">Reglement verkeersregels en verkeerstekens 1990 (RVV 1990)</b>
            <span class="body-medium"><a href="https://wetten.overheid.nl/BWBR0004825/" rel="noopener">wetten.overheid.nl</a></span>
            <span class="body-medium en">The Dutch traffic rules and signs. The theory and the generated questions are checked against this law.</span>
          </li>
          <li class="card">
            <b class="title-medium">CBR — Centraal Bureau Rijvaardigheidsbewijzen</b>
            <span class="body-medium"><a href="https://www.cbr.nl/" rel="noopener">cbr.nl</a></span>
            <span class="body-medium en">The format of the theory exam (50 questions, 30 minutes, 44 to pass). No CBR questions or pictures are used.</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid / Openbaar Ministerie</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/" rel="noopener">rijksoverheid.nl</a> · <a href="https://www.om.nl/" rel="noopener">om.nl</a></span>
            <span class="body-medium en">Alcohol limits and the rules for novice drivers.</span>
          </li>
          <li class="card">
            <b class="title-medium">Tennessee Code Annotated, title 55</b>
            <span class="body-medium"><a href="https://law.justia.com/codes/tennessee/title-55/chapter-8/" rel="noopener">law.justia.com</a> · <a href="https://www.tn.gov/" rel="noopener">tn.gov</a></span>
            <span class="body-medium en">For the optional Tennessee comparison: § 55-8-110 (right on red), -118 (passing on the right), -128/-129/-131 (right of way), -132 (emergency vehicles), -134 (crosswalks), -152 (speed limits), -160 (parking) and § 55-10-401 (DUI).</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Woordenboek, kruiswoordpuzzel en Duolingo</span> <span class="en title-medium">· Dictionary, crossword and Duolingo</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium">FreeDict — Dutch–English dictionary</b>
            <span class="body-medium"><a href="https://freedict.org/" rel="noopener">freedict.org</a> · <a href="https://github.com/freedict/fd-dictionaries" rel="noopener">github.com/freedict/fd-dictionaries</a> · GNU GPL 2.0 or later</span>
            <span class="body-medium en">About 20,000 extra words in the <a href="/woordenboek.php">dictionary</a>, shown after the words from our lessons. The converted word list stays under the GPL.</span>
          </li>
          <li class="card">
            <b class="title-medium">duome.eu</b>
            <span class="body-medium"><a href="https://duome.eu/" rel="noopener">duome.eu</a> · unofficial Duolingo statistics</span>
            <span class="body-medium en">On the progress page you can import the words you learned on Duolingo: we ask duome.eu for your public word list and keep only the learned words, on your device. Not affiliated with duome.eu or Duolingo; Duolingo's audio is not used.</span>
          </li>
          <li class="card">
            <b class="title-medium">Kruiswoordpuzzel · Crossword</b>
            <span class="body-medium en">The clues are written for this site; words without a clue use their English translation.</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Liedjes</span> <span class="en title-medium">· Songs</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium">LRCLIB</b>
            <span class="body-medium"><a href="https://lrclib.net/" rel="noopener">lrclib.net</a> · free, open lyrics library</span>
            <span class="body-medium en">The <a href="/liedjes.php">song lyrics</a> load live from LRCLIB in your browser; this site doesn't store them. LRCLIB's lyrics are added by its users. Not affiliated.</span>
          </li>
          <li class="card">
            <b class="title-medium">YouTube</b>
            <span class="body-medium en">The videos play in YouTube's own privacy-enhanced player, so plays count for the artists. The song notes and language tips are written for this site. Not affiliated with YouTube or the artists and labels.</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Spel "Op tijd!"</span> <span class="en title-medium">· Station game</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium">Utrecht Centraal</b>
            <span class="body-medium en">The station map is a simplified drawing inspired by the real platform layout. The announcements are our own recordings and the chime is an original sound made for this site — not NS material. Not affiliated with NS or ProRail.</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Ontwerp en code</span> <span class="en title-medium">· Design and code</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium">Material 3 Expressive</b>
            <span class="body-medium"><a href="https://m3.material.io/" rel="noopener">m3.material.io</a></span>
            <span class="body-medium en">The design language: colours, shapes, type scale and components, rebuilt in plain CSS.</span>
          </li>
          <li class="card">
            <b class="title-medium">Roboto Flex</b>
            <span class="body-medium"><a href="https://github.com/googlefonts/roboto-flex" rel="noopener">github.com/googlefonts/roboto-flex</a> · SIL Open Font License 1.1</span>
          </li>
          <li class="card">
            <b class="title-medium">Material Symbols</b>
            <span class="body-medium"><a href="https://github.com/google/material-design-icons" rel="noopener">github.com/google/material-design-icons</a> · Apache License 2.0</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Opnames</span> <span class="en title-medium">· Recordings</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <span class="body-medium en">All audio is recorded for this site — in natural Dutch for listening, and in Dutch with an English accent for repeating.</span>
          </li>
          <li class="card">
            <b class="title-medium">Audacity — Noise Reduction</b>
            <span class="body-medium"><a href="https://www.audacityteam.org/" rel="noopener">audacityteam.org</a> · GNU GPL</span>
            <span class="body-medium en">Recordings made in the browser are cleaned with a method inspired by the approach of Audacity's Noise Reduction effect (a noise profile from a few seconds of silence). Our own implementation; no Audacity code is used.</span>
          </li>
        </ul>
      </section>
    </div>
  </main>
<?php
page_end();
