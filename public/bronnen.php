<?php
/**
 * Bronnen · Sources — every source this site was inspired by or checked against.
 * STANDING RULE: when a new source is used (for content, rules, design or code), add it here AND to README.md › Credits.
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

page_start('Bronnen · Sources', [
    'back'        => '/extra',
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
            <span class="body-medium en">The order of themes and topics in Thema 1–8, the general approach (from level 0 to A1), and the outline of eight themes with their number of lessons, which spreads the points milestones over the whole A1 path. Texts and exercises here are written for this site.</span>
          </li>
          <li class="card">
            <b class="title-medium">nt2taalmenu.nl</b>
            <span class="body-medium"><a href="https://nt2taalmenu.nl/" rel="noopener">nt2taalmenu.nl</a></span>
            <span class="body-medium en">Dutch-as-a-second-language practice material, used as a guide for topics and level (A1–A2). Nothing is copied from it.</span>
          </li>
          <li class="card">
            <b class="title-medium">Eindtermen KNM inburgeringsexamen (2024)</b>
            <span class="body-medium"><i>Staatscourant</i> 2024, 15802 · <a href="https://zoek.officielebekendmakingen.nl/stcrt-2024-15802.pdf" rel="noopener">officielebekendmakingen.nl</a></span>
            <span class="body-medium en">The eight KNM themes (work, social conduct, housing, health, history and geography, agencies, the state, education) that the A2 themes follow. A2 is not based on a textbook; together with nt2taalmenu.nl's A2 grammar list it sets the order of topics. All A2 texts and exercises are written for this site.</span>
          </li>
          <li class="card">
            <b class="title-medium">inburgering.org</b>
            <span class="body-medium"><a href="https://inburgering.org/nl/inburgering-a2" rel="noopener">inburgering.org</a> · exam-practice site, not official</span>
            <span class="body-medium en">The pass marks of the A2 inburgering exams (reading and listening 18 of 25, KNM 28 of 40), used to set the pass mark of our toetsen at 72%, and the number of questions in the parts of our Examen A2. DUO sets the real cut-off for each exam version.</span>
          </li>
          <li class="card">
            <b class="title-medium">Inburgeren.nl (DUO)</b>
            <span class="body-medium"><a href="https://www.inburgeren.nl/en/taking-the-integration-exam/content-exams-a2-b1-b2.jsp" rel="noopener">Language exams A2, B1 and B2</a> · not affiliated with or endorsed by DUO</span>
            <span class="body-medium en">The five parts of the A2 inburgering exam and their times, which our Examen A2 follows: Lezen 65 minutes, Luisteren 45, KNM 45, Spreken 35 (on a computer) and Schrijven, 4 tasks in 40 minutes. All exam texts and questions on this site are our own.</span>
          </li>
          <li class="card">
            <b class="title-medium">Thuisarts.nl and Rijksoverheid — health care</b>
            <span class="body-medium"><a href="https://www.thuisarts.nl/dutch-healthcare/in-case-of-emergency" rel="noopener">thuisarts.nl</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/geneesmiddelen/waar-kan-ik-medicijnen-kopen" rel="noopener">rijksoverheid.nl</a></span>
            <span class="body-medium en">For Thema 5: when to call 112, your family doctor or the huisartsenpost, and where you can buy medicine with and without a prescription.</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid — shop opening hours</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/onderwerpen/ondernemen-en-innovatie/vraag-en-antwoord/wat-zijn-de-openingstijden-voor-winkels-op-doordeweekse-dagen-en-op-zaterdag" rel="noopener">rijksoverheid.nl</a></span>
            <span class="body-medium en">For Thema 6: the Winkeltijdenwet (shops may open 6:00–22:00 on weekdays and Saturday; Sunday opening is decided by each municipality).</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid, Het Juridisch Loket and municipalities — housing</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/vraag-en-antwoord/woning-huren/woning-huren-waarborgsom" rel="noopener">deposit</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/woning-huren/huur-opzeggen-woning" rel="noopener">giving notice</a> · <a href="https://www.juridischloket.nl/wonen-en-buren/huurwoning/huur-opzeggen/" rel="noopener">juridischloket.nl</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/gemeenten/hoe-kan-ik-mijn-verhuizing-doorgeven-aan-de-gemeente" rel="noopener">reporting a move</a> · <a href="https://gemeente.groningen.nl/file/haal-alles-uit-je-afval-afval-scheiden" rel="noopener">gemeente Groningen — afval scheiden</a> · <a href="https://zoek.officielebekendmakingen.nl/gmb-2024-63545.pdf" rel="noopener">Afvalstoffenverordening Groningen 2024</a></span>
            <span class="body-medium en">For A2 Thema 12: the maximum deposit (two months' basic rent since July 2023) and when it's paid back, the tenant's notice period (usually one month), reporting a move to the municipality (4 weeks before to 5 days after; BRP; fine up to €325), and waste sorting as done in the gemeente Groningen (pmd goes with the general waste and is sorted out later; kca separately).</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid and Autoriteit Persoonsgegevens — health care and insurance</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/vraag-en-antwoord/zorgverzekering/eigen-risico-zorgverzekering" rel="noopener">eigen risico</a> · <a href="https://www.rijksoverheid.nl/wetten-en-regelingen/productbeschrijvingen/verzekeringsplicht-zorgverzekering" rel="noopener">insurance obligation</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/zorgverzekering/misverstanden-zorgverzekering" rel="noopener">common misunderstandings</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/eerstelijnszorg/huisartsenpost-spoedeisende-hulp" rel="noopener">huisartsenpost and ER</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/zorgverzekering/krijg-ik-tandartskosten-vergoed" rel="noopener">dentist costs</a> · <a href="https://zoek.officielebekendmakingen.nl/stcrt-2016-21703.pdf" rel="noopener">De zieke werknemer (AP)</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/ziekteverzuim-van-het-werk/hoeveel-loon-krijg-ik-doorbetaald-als-ik-ziek-ben" rel="noopener">pay when sick</a> · <a href="https://www.juridischloket.nl/werk-en-inkomen/ziekte-en-zwangerschap/loondoorbetaling-bij-ziekte/" rel="noopener">juridischloket.nl</a> · <a href="https://www.uwv.nl/particulieren/ziek/ziek-met-werkgever/inkomen-tijdens-ziekte/detail/loondoorbetaling-tijdens-ziekte" rel="noopener">uwv.nl</a></span>
            <span class="body-medium en">For A2 Thema 13: the required basic insurance (within 4 months when you start working here), the eigen risico (€ 385 in 2026, € 400 from 2027) and what it doesn't apply to, when to call 112, your GP or the huisartsenpost, why to call before going to the ER, what the basic insurance pays at the dentist for adults, what an employer may and may not ask when you call in sick (not the illness or its cause), and pay during sickness (up to two years, at least 70%).</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid and Ondernemersplein — work</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/themas/werk/minimumloon/bedragen-minimumloon/bedragen-minimumloon-2027" rel="noopener">minimum wage 2027</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/vakantiedagen-en-vakantiegeld/op-hoeveel-vakantiedagen-heb-ik-recht" rel="noopener">vacation days</a> · <a href="https://ondernemersplein.overheid.nl/personeel/arbeidsvoorwaarden/vakantiegeld" rel="noopener">holiday pay</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/ouderschapsverlof/wanneer-heb-ik-recht-op-betaald-ouderschapsverlof" rel="noopener">parental leave</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/gelijke-behandeling-op-het-werk/wat-kan-ik-doen-als-ik-ongelijk-behandeld-word-bij-een-sollicitatie-of-op-het-werk" rel="noopener">unequal treatment</a> · <a href="https://www.rijksoverheid.nl/wetten-en-regelingen/productbeschrijvingen/klacht-indienen-over-discriminatie-bij-het-college-voor-de-rechten-van-de-mens" rel="noopener">reporting discrimination</a> · <a href="https://ondernemersplein.overheid.nl/inschrijven-bij-kvk/" rel="noopener">registering with KVK</a></span>
            <span class="body-medium en">For A2 Thema 14: the minimum wage per hour, vacation days (4 × weekly hours) and holiday pay (at least 8%), paid parental leave (9 of 26 weeks, 70% via UWV), what you can do about discrimination at work (Discriminatie.nl, College voor de Rechten van de Mens), and registering a business with the KvK.</span>
          </li>
          <li class="card">
            <b class="title-medium">RDW, OM, Belastingdienst, DNB, police — agencies and money</b>
            <span class="body-medium"><a href="https://www.rdw.nl/het-rijbewijs/buitenlands-rijbewijs/rijden-met-een-buitenlands-rijbewijs" rel="noopener">foreign driver's license</a> · <a href="https://om.nl/verkeer" rel="noopener">traffic fines (OM)</a> · <a href="https://www.juridischloket.nl/politie-en-justitie/verkeersovertredingen/bezwaar-verkeersboete/" rel="noopener">appealing a fine</a> · <a href="https://zoek.officielebekendmakingen.nl/kst-29279-835.pdf" rel="noopener">fine increases</a> · <a href="https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/toeslagen/hoe_werken_toeslagen/kan_ik_toeslag_krijgen" rel="noopener">toeslagen</a> · <a href="https://www.dnb.nl/betrouwbare-financiele-sector/tips-om-nepsites-verdachte-mails-en-telefoontjes-te-herkennen" rel="noopener">bank fraud (DNB)</a> · <a href="https://www.consumentenbond.nl/aansprakelijkheidsverzekering/vergelijker" rel="noopener">liability insurance</a> · <a href="https://www.juridischloket.nl/politie-en-justitie/aangifte/aangifte-doen/" rel="noopener">filing a police report</a></span>
            <span class="body-medium en">For A2 Thema 15: driving on a non-EU license (185 days, then exchange or CBR exams), paying and appealing a traffic fine (8 weeks to pay, +50% then +100%, appeal within 6 weeks), the four toeslagen, recognizing bank fraud, which insurance is required, and when to call 112 or 0900-8844. The example fine letter is made up; its layout follows a real letter, with no real names, numbers or amounts.</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid, Nuffic and the Staatsblad — school and raising children</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/onderwerpen/leerplicht/leerplicht-en-kwalificatieplicht" rel="noopener">leerplicht</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/financiering-onderwijs/is-de-vrijwillige-ouderbijdrage-op-de-basisschool-en-middelbare-school-verplicht" rel="noopener">voluntary parent contribution</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/kinderopvang/soorten-kinderopvang" rel="noopener">kinds of childcare</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/onderwijs-en-internationalisering/hoe-laat-ik-mijn-buitenlandse-diploma-in-nederland-waarderen-of-erkennen" rel="noopener">foreign diplomas</a> · <a href="https://nuffic.nl/en/subjects/diploma/credential-evaluation" rel="noopener">Nuffic / IDW</a> · <a href="https://www.rijksoverheid.nl/onderwerpen/inburgeren-in-nederland/nieuwe-wet-inburgering" rel="noopener">Wet inburgering 2021</a> · <a href="https://zoek.officielebekendmakingen.nl/stb-2007-145.pdf" rel="noopener">Stb. 2007, 145</a></span>
            <span class="body-medium en">For A2 Thema 16: compulsory education (5–16, kwalificatieplicht to 18), the voluntary parent contribution, kinds of childcare, credential evaluation via IDW and professional recognition, the integration law since 2022 (B1 within 3 years), and the 2007 law against violence in raising children.</span>
          </li>
          <li class="card">
            <b class="title-medium">OVpay, Rijksoverheid, CBS and KNMI — getting around</b>
            <span class="body-medium"><a href="https://www.ovpay.nl/" rel="noopener">OVpay</a> · <a href="https://www.treinreiziger.nl/nieuwe-ov-pas-is-nu-beschikbaar-eind-2027-definitief-einde-van-ov-chipkaart/" rel="noopener">end of the OV-chipkaart</a> · <a href="https://www.rijksoverheid.nl/vraag-en-antwoord/fiets/wat-zijn-de-regels-voor-fietsverlichting-en-reflectie-op-een-fiets" rel="noopener">bike lights</a> · <a href="https://www.hartvannederland.nl/infrastructuur/verkeer/artikelen/fietsboetes-2027-appen-op-fiets-duurder" rel="noopener">cycling fines 2027</a> · <a href="https://www.cbs.nl/nl-nl/cijfers/detail/86097NED" rel="noopener">provinces (CBS)</a> · <a href="https://www.knmi.nl/kennis-en-datacentrum/uitleg/knmi-waarschuwingen" rel="noopener">KNMI warnings</a> · <a href="https://www.rijksoverheid.nl/onderwerpen/tweede-wereldoorlog/nationale-herdenkingen" rel="noopener">4 May</a></span>
            <span class="body-medium en">For A2 Thema 17: checking in and out with OVpay (the OV-chipkaart stops at the end of 2027), bike lights and the phone ban on a bike, the 12 provinces and their capitals, KNMI weather codes, and Remembrance Day / Liberation Day. Speed limits come from the RVV 1990 (see the theory exam sources).</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid and Parlement.com — living together</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/onderwerpen/arbeidsovereenkomst-en-cao/vraag-en-antwoord/officiele-feestdagen" rel="noopener">holidays</a> · <a href="https://www.rijksoverheid.nl/themas/recht-veiligheid-en-defensie/vuurwerk/maatregelen-voor-minder-gewonden-en-schade-door-vuurwerk" rel="noopener">fireworks ban</a> · <a href="https://www.rijksoverheid.nl/actueel/nieuws/2023/01/17/non-discriminatiegronden-grondwet-uitgebreid-met-handicap-en-seksuele-gerichtheid" rel="noopener">Article 1</a> · <a href="https://www.rijksoverheid.nl/themas/familie-zorg-en-gezondheid/achttien-jaar-worden/vraag-en-antwoord/verkiezingen/wie-mag-stemmen" rel="noopener">who may vote</a> · <a href="https://www.parlement.com/kiesrecht" rel="noopener">voting rights (Parlement.com)</a> · <a href="https://www.rijksoverheid.nl/onderwerpen/parlement/zetelverdeling-parlement" rel="noopener">parliament</a> · <a href="https://www.rijksoverheid.nl/onderwerpen/bescherming-van-consumenten/vraag-en-antwoord/kopen-op-afstand-wat-is-belangrijk-om-te-weten" rel="noopener">buying online</a> · <a href="https://nos.nl/l/2441838" rel="noopener">Taalunie on inclusive language (NOS)</a> · <a href="https://neerlandistiek.nl/2023/06/de-leesbaarheid-van-non-binaire-voornaamwoorden" rel="noopener">non-binary pronouns (Neerlandistiek)</a></span>
            <span class="body-medium en">For A2 Thema 18: the official holidays of 2027, the consumer fireworks ban (since August 1, 2026), the text of Article 1 of the Constitution, who may vote in which election (March 17, 2027), the Tweede and Eerste Kamer, the 14 days you have to change your mind when you buy online, and the non-binary pronouns die/hen/hun that the Taalunie recognized in 2022 (also in the note in lesson 1.6).</span>
          </li>
          <li class="card">
            <b class="title-medium">Can't Dutch This — A1 course</b>
            <span class="body-medium en">An in-person A1 course (2025). Thema 9 "Alles op een rij" (the A1 review after the exam) is inspired by the approach of the course's Moduleboek: it goes over the same topics in the same order — sounds, the present, past and perfect tense, separable verbs, word order, plurals, pronouns, negation, adjectives, "er" and irregular verbs in groups — with our own sentences and exercises. Not affiliated with or endorsed by Can't Dutch This.</span>
          </li>
          <li class="card">
            <b class="title-medium">AllePeilingen.com and Wikipedia — polls</b>
            <span class="body-medium"><a href="https://www.allepeilingen.com/" rel="noopener">AllePeilingen.com</a> · data from <a href="https://nl.wikipedia.org/wiki/Peilingen_voor_de_Tweede_Kamerverkiezingen" rel="noopener">Wikipedia</a> (CC BY-SA) · not affiliated with or endorsed by AllePeilingen.com</span>
            <span class="body-medium en">Lesson 10.3 reads the poll average per party and the seats from the last election from AllePeilingen.com a few times a day, and draws them as a half circle of 150 seats. The site's numbers come from Wikipedia under CC BY-SA; we only show them, with a link back.</span>
          </li>
          <li class="card">
            <b class="title-medium">Rijksoverheid — minimum wage</b>
            <span class="body-medium"><a href="https://www.rijksoverheid.nl/onderwerpen/minimumloon/bedragen-minimumloon" rel="noopener">Bedragen minimumloon</a></span>
            <span class="body-medium en">Lesson 10.4 reads the current gross minimum wage per hour by age from the government's page once a day; the percentages are worked out from the amount for 21 and older.</span>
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
          <li class="card">
            <b class="title-medium">United States (general) — NHTSA, IIHS and state vehicle codes</b>
            <span class="body-medium"><a href="https://www.nhtsa.gov/" rel="noopener">nhtsa.gov</a> · <a href="https://www.iihs.org/research-areas/speed/speed-limit-laws" rel="noopener">iihs.org</a></span>
            <span class="body-medium en">For the optional general US comparison: alcohol limits (0.08, Utah 0.05, under 21), Move Over laws, maximum speed limits, right turn on red (and New York City), school bus stops, and the common parking distances in state codes such as Utah and Washington.</span>
          </li>
          <li class="card">
            <b class="title-medium">Canada — Ontario MTO Driver's Handbook, Highway Traffic Act and others</b>
            <span class="body-medium"><a href="https://www.ontario.ca/document/official-mto-drivers-handbook" rel="noopener">ontario.ca</a></span>
            <span class="body-medium en">For the optional Canada comparison: Ontario's handbook and Highway Traffic Act (right of way, right turn on red, emergency vehicles, pedestrian crossovers, parking, speed), the Manitoba Driver's Handbook, the House of Commons Justice Committee report on alcohol limits, SAAQ (Quebec) and CCSA.</span>
          </li>
          <li class="card">
            <b class="title-medium">United Kingdom — The Highway Code</b>
            <span class="body-medium"><a href="https://www.gov.uk/guidance/the-highway-code" rel="noopener">gov.uk/highway-code</a> · <a href="https://www.gov.uk/drink-drive-limit" rel="noopener">drink-drive limit</a> · <a href="https://www.gov.uk/speed-limits" rel="noopener">speed limits</a></span>
            <span class="body-medium en">For the optional UK comparison: rules 146 (unmarked crossroads), 163 and 268 (overtaking on the left), 219 (emergency vehicles), 243 (parking near junctions) and H2 (pedestrians), plus alcohol and speed limits.</span>
          </li>
          <li class="card">
            <b class="title-medium">Ireland — Road Traffic (Traffic and Parking) Regulations 1997</b>
            <span class="body-medium"><a href="https://revisedacts.lawreform.ie/eli/1997/si/182/revised/en/html" rel="noopener">revisedacts.lawreform.ie</a> · <a href="https://www.gov.ie/" rel="noopener">gov.ie</a> · <a href="https://www.rsa.ie/" rel="noopener">rsa.ie</a></span>
            <span class="body-medium en">For the optional Ireland comparison: art. 8 (yielding right of way), art. 10 (overtaking), art. 36 (parking), plus alcohol and speed limits.</span>
          </li>
          <li class="card">
            <b class="title-medium">Australia — Australian Road Rules and state rules</b>
            <span class="body-medium"><a href="https://www.ntc.gov.au/laws-and-regulations/australian-road-rules" rel="noopener">ntc.gov.au</a> · <a href="https://legislation.nsw.gov.au/view/html/inforce/current/sl-2014-758" rel="noopener">legislation.nsw.gov.au</a> · <a href="https://mylicence.sa.gov.au/" rel="noopener">mylicence.sa.gov.au</a> · <a href="https://www.nsw.gov.au/driving-boating-and-transport" rel="noopener">nsw.gov.au</a> · <a href="https://www.transport.nsw.gov.au/roadsafety" rel="noopener">transport.nsw.gov.au</a></span>
            <span class="body-medium en">For the optional Australia comparison: the national model Australian Road Rules, plus NSW and South Australia rules for giving way, overtaking, emergency vehicles (40 and 25 km/h), parking, speed and alcohol limits.</span>
          </li>
          <li class="card">
            <b class="title-medium">New Zealand — Road User Rule 2004 and the Road Code</b>
            <span class="body-medium"><a href="https://www.legislation.govt.nz/secondary-legislation/pco-drafted/2004/427/en/latest/" rel="noopener">legislation.govt.nz</a> · <a href="https://www.nzta.govt.nz/roadcode/" rel="noopener">nzta.govt.nz/roadcode</a> · <a href="https://www.transport.govt.nz/" rel="noopener">transport.govt.nz</a></span>
            <span class="body-medium en">For the optional New Zealand comparison: the give way rules, passing on the left, emergency vehicles, parking, speed and alcohol limits.</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Woordenboek, kruiswoordpuzzel en Duolingo</span> <span class="en title-medium">· Dictionary, crossword and Duolingo</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium">FreeDict — Dutch–English dictionary</b>
            <span class="body-medium"><a href="https://freedict.org/" rel="noopener">freedict.org</a> · <a href="https://github.com/freedict/fd-dictionaries" rel="noopener">github.com/freedict/fd-dictionaries</a> · GNU GPL 2.0 or later</span>
            <span class="body-medium en">About 20,000 extra words in the <a href="/woordenboek">dictionary</a>, shown after the words from our lessons. The converted word list stays under the GPL.</span>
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
            <span class="body-medium en">The <a href="/liedjes">song lyrics</a> load live from LRCLIB in your browser; this site doesn't store them. LRCLIB's lyrics are added by its users. Not affiliated.</span>
          </li>
          <li class="card">
            <b class="title-medium">YouTube</b>
            <span class="body-medium en">The videos play in YouTube's own privacy-enhanced player, so plays count for the artists. The song notes and language tips are written for this site. Not affiliated with YouTube or the artists and labels.</span>
          </li>
        </ul>
      </section>

      <section class="bronnen__group">
        <h2 class="headline-small"><span lang="nl">Spel "Op tijd!"</span> <span class="en title-medium">· Travel game</span></h2>
        <ul class="bronnen__list">
          <li class="card">
            <b class="title-medium">Utrecht Centraal</b>
            <span class="body-medium en">The station map is a simplified drawing inspired by the real platform layout. The announcements are our own recordings and the chime is an original sound made for this site — not NS material. Not affiliated with NS or ProRail.</span>
          </li>
          <li class="card">
            <b class="title-medium"><a href="https://9292.nl/">9292</a></b>
            <span class="body-medium en">Real departure times, platforms and travel times between stops (Utrecht Centraal and Groningen, 15 December 2026; bus 3 Groningen, trams 20/21/22 Utrecht). Stop orders also from <a href="https://transitapp.com/">Transit</a> and <a href="https://findit.city/">findit.city</a>. The game repeats these times every hour; the changes, delays and cancellations in the game are made up.</span>
          </li>
          <li class="card">
            <b class="title-medium"><a href="https://ocp.ns.nl/caas/v1/media/195582/data/1947740bc771f6d9e7c9e97a18053f49/lijnnummers-2027-download.pdf">NS lijnnummers 2027</a></b>
            <span class="body-medium en">The real train line numbers (IC5, S44 …) and routes from the 2027 timetable, in use since 13 December 2026. The random journeys use the full stop order of the lines they ride.</span>
          </li>
          <li class="card">
            <b class="title-medium"><span lang="nl">Pretparken</span> · Amusement parks</b>
            <span class="body-medium en">How to get there, from the parks' own pages: <a href="https://www.walibi.nl/en/route">Walibi Holland</a> (bus 247, the Walibi Express, from Harderwijk) and <a href="https://www.efteling.com/nl/adres-route/openbaar-vervoer">Efteling</a>, and from <a href="https://9292.nl/">9292</a> (16 December 2026): the stop letters at Harderwijk bus station, the 's-Hertogenbosch buses 531, 136 and 330 to the Efteling (531 with its real stops and times) and the departure minutes, travel times and platforms of the trains in the random journeys. Bus 247 only runs in the park season, so its stops come from <a href="https://en.wikipedia.org/wiki/Harderwijk_railway_station">Wikipedia</a> and its stop letter and times are estimates. Not affiliated with Walibi, Efteling, Arriva, RRReis, Bravo, NS or 9292.</span>
          </li>
          <li class="card">
            <b class="title-medium"><a href="https://news.schiphol.com/how-your-gate-number-is-selected/">Schiphol</a></b>
            <span class="body-medium en">A simplified drawing inspired by the real piers and the Schengen / non-Schengen areas. The flight numbers are real KLM and Transavia numbers (checked on <a href="https://www.schiphol.nl/en/departures/">schiphol.nl</a>); gates, times and announcements are made up for the game, and the chime is our own. Not affiliated with Royal Schiphol Group or any airline.</span>
          </li>
          <li class="card">
            <b class="title-medium"><a href="https://www.provinciegroningen.nl/actueel/nieuws/nieuwsartikel/opening-nieuwe-busstation/">Busstation Groningen Hoofdstation</a></b>
            <span class="body-medium en">Inspired by the new bus station on the south side of Groningen Hoofdstation (opened 28 June 2026, see also <a href="https://www.groningenspoorzone.nl/nieuws/nieuw-busstation-opent-deze-zomer-aan-de-zuidzijde-hoofdstation">Groningen Spoorzone</a>). The lines are real Qbuzz lines (<a href="https://www.ovbureau.nl/wp-content/uploads/2026/02/Vrijgave-definitieve-hoofdlijnen-dienstregeling-2026.pdf">OV-bureau Groningen Drenthe</a>, <a href="https://transitapp.com/en/region/netherlands/qbuzz">Transit</a>); stops follow the real station where we found them, the rest and the timetable are made up. Not affiliated with Qbuzz or OV-bureau Groningen Drenthe.</span>
          </li>
          <li class="card">
            <b class="title-medium">Metro 52 Amsterdam · Tram 22 Utrecht</b>
            <span class="body-medium en">Real stop names in the real order (<a href="https://en.wikipedia.org/wiki/Line_52_(Amsterdam_Metro)">Wikipedia: Line 52</a>, <a href="https://www.uu.nl/en/in-the-media/festive-start-of-tram-22">Utrecht University: tram 22</a>, <a href="https://en.wikipedia.org/wiki/Utrechtse_sneltram">Wikipedia: Utrechtse sneltram</a> for trams 20, 21 and 22). Drawings, timings and announcements are our own. Not affiliated with GVB, U-OV or Qbuzz.</span>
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
