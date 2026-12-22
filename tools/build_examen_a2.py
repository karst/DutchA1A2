"""Examen A2 — question banks for the five parts (reference generator; writes public/data/examen-a2.json).
Format after the A2 inburgeringsexamen as described on inburgeren.nl (checked 2026-12-22): Lezen 65 min, Luisteren 45 min,
KNM 45 min (computer), Schrijven 4 tasks in 40 min (pen and paper), Spreken 35 min (computer). Question counts and pass
marks are unofficial (inburgering.org): Lezen 25 (18 right), Luisteren 25 (18), KNM 40 (28).
All texts, names and questions are written for this site; KNM facts are the ones already sourced in the A2 lessons."""
import json, os
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data", "examen-a2.json")

def Q(q, options, a, en, wnl, wen): return {"q": q, "options": options, "a": a, "en": en, "why": {"nl": wnl, "en": wen}}
def T(title, en, kind, lines, questions): return {"title": title, "en": en, "kind": kind, "lines": lines, "questions": questions}

lezen = [
  T("Een brief van de gemeente", "A letter from the municipality", "brief", [
    "Gemeente Groningen · Afdeling Burgerzaken",
    "Onderwerp: Uw paspoort is klaar",
    "Beste mevrouw Brooks,",
    "Uw nieuwe paspoort is klaar. U kunt het ophalen bij de balie in het Stadhuis. Dat kan alleen op afspraak. Maak een afspraak op onze website of bel 14 050.",
    "Neem uw oude paspoort mee. Haalt u het paspoort niet binnen drie maanden op? Dan wordt het vernietigd en moet u een nieuw paspoort aanvragen en opnieuw betalen.",
    "Met vriendelijke groet, Team Burgerzaken"], [
    Q("Wat moet mevrouw Brooks doen?", ["een afspraak maken en het paspoort ophalen", "een nieuw paspoort aanvragen", "een pasfoto opsturen"], 0, "What must Ms. Brooks do?", "Het paspoort is klaar; ophalen op afspraak.", "Make an appointment and pick it up."),
    Q("Wat moet ze meenemen?", ["haar oude paspoort", "een pasfoto", "haar huurcontract"], 0, "What must she bring?", "Neem uw oude paspoort mee.", "Her old passport."),
    Q("Wat gebeurt er als ze het paspoort na vier maanden wil ophalen?", ["Het paspoort is vernietigd.", "Ze betaalt een boete van €10.", "Ze krijgt het met de post."], 0, "What happens if she wants to pick it up after four months?", "Na drie maanden wordt het vernietigd.", "After three months it's destroyed.")]),
  T("Vacature", "Job ad", "advertentie", [
    "Bakkerij Van Dijk zoekt een verkoopmedewerker (m/v/x)",
    "20–24 uur per week · werken op zaterdag is verplicht",
    "Wat vragen wij? Je bent vriendelijk, je spreekt Nederlands (niveau A2 is genoeg) en je bent 's ochtends vanaf 6.30 uur beschikbaar.",
    "Wat bieden wij? Een contract voor een jaar, korting op ons brood en een leuk team.",
    "Solliciteren? Stuur een korte e-mail met je cv naar werken@bakkerijvandijk.example vóór 15 januari."], [
    Q("Hoeveel uur per week is de baan?", ["20 tot 24 uur", "38 uur", "6 tot 8 uur"], 0, "How many hours a week?", "20–24 uur per week.", "20 to 24 hours."),
    Q("Welke dag moet je altijd werken?", ["zaterdag", "zondag", "maandag"], 0, "Which day must you always work?", "Werken op zaterdag is verplicht.", "Saturday."),
    Q("Wat is NIET nodig voor deze baan?", ["een rijbewijs", "Nederlands op niveau A2", "vroeg beginnen"], 0, "What is NOT needed?", "Een rijbewijs staat er niet in.", "A driver's license isn't mentioned."),
    Q("Hoe solliciteer je?", ["met een e-mail en je cv", "langskomen in de winkel", "bellen met de baas"], 0, "How do you apply?", "Stuur een e-mail met je cv.", "Email with your CV.")]),
  T("Bericht van school", "Message from school", "e-mail", [
    "Beste ouders en verzorgers van groep 5,",
    "Volgende week donderdag gaan we met de klas naar de kinderboerderij. We vertrekken om 9.00 uur met de fiets en zijn om 14.30 uur terug op school.",
    "Wilt u uw kind een lunchpakket en een drinkfles meegeven? Een fietshelm is niet verplicht, maar wel fijn.",
    "We zoeken nog twee ouders die mee willen fietsen. Kunt u helpen? Stuur dan een berichtje via de schoolapp.",
    "Groetjes, juf Esther"], [
    Q("Hoe gaat de klas naar de kinderboerderij?", ["met de fiets", "met de bus", "lopend"], 0, "How does the class go?", "We vertrekken met de fiets.", "By bike."),
    Q("Wat moeten de kinderen meenemen?", ["eten en drinken", "geld voor de lunch", "een fietshelm (verplicht)"], 0, "What must the children bring?", "Een lunchpakket en een drinkfles.", "Food and drink."),
    Q("Wat vraagt juf Esther aan de ouders?", ["of twee ouders mee kunnen fietsen", "of ze geld willen geven", "of ze de kinderen om 9.00 uur ophalen"], 0, "What does she ask the parents?", "Ze zoekt twee ouders die mee willen fietsen.", "Two parents to bike along."),
    Q("Hoe laat zijn de kinderen terug op school?", ["om half drie", "om twee uur", "om negen uur"], 0, "What time are they back?", "14.30 uur = half drie.", "2:30 p.m.")]),
  T("Briefje in de lift", "Note in the elevator", "mededeling", [
    "Beste bewoners,",
    "Op dinsdag 12 maart werkt de lift niet van 8.00 tot 16.00 uur. Er komt een monteur voor groot onderhoud.",
    "Woont u hoog en is traplopen moeilijk voor u? Bel dan de huismeester, Ahmed, op 06-12345678 (voorbeeldnummer). Hij helpt u graag met boodschappen.",
    "Onze excuses voor het ongemak. — Woonstichting Het Dak"], [
    Q("Waarom werkt de lift niet?", ["Er is onderhoud.", "De lift is kapot gemaakt.", "Er is geen stroom."], 0, "Why doesn't the elevator work?", "Er komt een monteur voor onderhoud.", "Maintenance."),
    Q("Wie kan de huismeester bellen?", ["bewoners voor wie traplopen moeilijk is", "alle bezoekers", "de monteur"], 0, "Who can call the caretaker?", "Als traplopen moeilijk voor u is.", "Residents who can't easily take the stairs."),
    Q("Hoe lang werkt de lift niet?", ["acht uur", "een hele week", "twee uur"], 0, "How long is it out?", "Van 8.00 tot 16.00 uur = acht uur.", "Eight hours.")]),
  T("Folder van de huisartsenpraktijk", "Leaflet from the GP practice", "folder", [
    "Huisartsenpraktijk De Linde — zo bereikt u ons",
    "Afspraak maken: bel tussen 8.00 en 10.00 uur, of gebruik de app.",
    "Herhaalrecept: bestel het via de app of de receptenlijn. Het ligt na twee werkdagen klaar bij uw apotheek.",
    "'s Avonds, 's nachts en in het weekend: bel de huisartsenpost. Bij levensgevaar: bel 112."], [
    Q("Wanneer kun je bellen voor een afspraak?", ["'s ochtends van 8 tot 10 uur", "de hele dag", "alleen in het weekend"], 0, "When can you call for an appointment?", "Tussen 8.00 en 10.00 uur.", "8–10 a.m."),
    Q("Waar haal je een herhaalrecept op?", ["bij de apotheek", "bij de huisarts", "bij de huisartsenpost"], 0, "Where do you pick up a repeat prescription?", "Het ligt klaar bij uw apotheek.", "At the pharmacy."),
    Q("Je hebt op zaterdagavond hoge koorts. Je belt …", ["de huisartsenpost", "112", "de praktijk om 8.00 uur"], 0, "Saturday evening, high fever: you call …", "In het weekend: de huisartsenpost. 112 alleen bij levensgevaar.", "The out-of-hours GP service."),
    Q("Na hoeveel tijd ligt een herhaalrecept klaar?", ["na twee werkdagen", "meteen", "na een week"], 0, "When is it ready?", "Na twee werkdagen.", "After two working days.")]),
  T("Een appje van een collega", "A text from a colleague", "bericht", [
    "Hoi! Ik ben ziek, ik heb griep 🤒. Kun jij morgen mijn dienst van 13.00 tot 17.00 uur overnemen? Dan werk ik volgende week zaterdag voor jou.",
    "Laat je het vóór 20.00 uur weten? Dan kan ik de planning nog aanpassen. Bedankt!! Groetjes, Lotte"], [
    Q("Wat vraagt Lotte?", ["of de collega morgen voor haar werkt", "of de collega haar naar de dokter brengt", "of de collega zaterdag vrij is"], 0, "What does Lotte ask?", "Kun jij mijn dienst overnemen?", "To take over her shift."),
    Q("Wat biedt Lotte aan?", ["Ze werkt volgende week zaterdag voor de collega.", "Ze betaalt de collega extra.", "Ze neemt taart mee."], 0, "What does Lotte offer?", "Dan werk ik volgende week zaterdag voor jou.", "To work Saturday in return."),
    Q("Wanneer wil Lotte een antwoord?", ["vóór acht uur 's avonds", "morgen om één uur", "volgende week"], 0, "When does she want an answer?", "Vóór 20.00 uur.", "Before 8 p.m.")]),
  T("Regels van de bibliotheek", "Library rules", "folder", [
    "Bibliotheek Stad · Lid worden",
    "Kinderen tot 18 jaar zijn gratis lid. Volwassenen betalen een abonnement per jaar.",
    "Je mag een boek drie weken lenen. Je kunt het twee keer verlengen via de website. Breng je een boek te laat terug? Dan betaal je een kleine boete per dag.",
    "Elke dinsdagavond is er een Taalcafé: gratis Nederlands praten met vrijwilligers. Je hoeft geen lid te zijn."], [
    Q("Wie betaalt niets voor een abonnement?", ["kinderen tot 18 jaar", "iedereen", "mensen die Nederlands leren"], 0, "Who pays nothing?", "Kinderen tot 18 jaar zijn gratis lid.", "Children under 18."),
    Q("Hoe lang mag je een boek lenen zonder verlengen?", ["drie weken", "twee weken", "een maand"], 0, "How long without renewing?", "Drie weken.", "Three weeks."),
    Q("Wat is waar over het Taalcafé?", ["Je hoeft geen lid te zijn.", "Je betaalt per keer.", "Het is op zaterdag."], 0, "What's true about the Language Café?", "Je hoeft geen lid te zijn; het is gratis.", "No membership needed.")]),
  T("Een mail van de verhuurder", "An email from the landlord", "e-mail", [
    "Onderwerp: Controle cv-ketel",
    "Beste huurder,",
    "Op maandag 3 februari tussen 8.00 en 12.00 uur komt een monteur de cv-ketel in uw woning controleren. Dit is verplicht en kost u niets.",
    "Bent u niet thuis? Laat dan de sleutel achter bij een buur en zet de naam van de buur in een mail aan ons. Past de datum helemaal niet? Bel ons dan vóór 27 januari voor een nieuwe afspraak.",
    "Met vriendelijke groet, Verhuurbedrijf Thuis aan de Gracht"], [
    Q("Waarom komt de monteur?", ["om de cv-ketel te controleren", "om de keuken te repareren", "om de meterstand op te nemen"], 0, "Why is the technician coming?", "Hij controleert de cv-ketel.", "To check the boiler."),
    Q("Hoeveel kost de controle voor de huurder?", ["niets", "€ 50", "dat staat er niet"], 0, "What does it cost the tenant?", "Het kost u niets.", "Nothing."),
    Q("De huurder is niet thuis. Wat kan hij doen?", ["de sleutel bij een buur laten en dat mailen", "niets, de monteur komt later terug", "de deur open laten"], 0, "Not home: what can the tenant do?", "Sleutel bij een buur + naam mailen.", "Leave the key with a neighbor and email."),
    Q("Tot wanneer kun je een andere afspraak maken?", ["tot 27 januari", "tot 3 februari", "tot 12.00 uur"], 0, "Until when can you reschedule?", "Bel vóór 27 januari.", "Before January 27.")]),
  T("Bericht in de wijkkrant", "Item in the neighborhood paper", "krant", [
    "Burendag in de Oosterparkwijk",
    "Op zaterdag 27 september is het weer Burendag. Van 11.00 tot 16.00 uur is er van alles te doen op het grasveld bij het buurthuis: een rommelmarkt, spelletjes voor kinderen en soep voor iedereen.",
    "Wil je iets verkopen op de rommelmarkt? Een plekje is gratis, maar je moet je wel van tevoren aanmelden bij het buurthuis.",
    "Bij regen gaat alles door in het buurthuis zelf. Iedereen is welkom, ook als je net in de wijk woont!"], [
    Q("Waar is de Burendag?", ["op het grasveld bij het buurthuis", "in het stadhuis", "in de school"], 0, "Where is the event?", "Op het grasveld bij het buurthuis.", "On the field by the community center."),
    Q("Wat moet je doen als je iets wilt verkopen?", ["je van tevoren aanmelden", "een plekje betalen", "om 16.00 uur komen"], 0, "What if you want to sell something?", "Je moet je van tevoren aanmelden.", "Sign up in advance."),
    Q("Wat gebeurt er als het regent?", ["Het gaat door in het buurthuis.", "Het gaat niet door.", "Het is een week later."], 0, "What if it rains?", "Bij regen in het buurthuis zelf.", "It moves inside.")]),
  T("Een formulier van de sportclub", "A sports club form", "formulier", [
    "Aanmelden bij Hockeyclub De Vliegers",
    "Contributie: jeugd € 180 per jaar, volwassenen € 260 per jaar (voorbeeldbedragen). Je betaalt in twee delen: in september en in januari.",
    "Elk lid helpt drie keer per seizoen in de kantine. Kun je dat niet? Dan betaal je € 30 extra.",
    "Je mag eerst drie keer gratis meetrainen. Daarna beslis je of je lid wordt."], [
    Q("Wanneer betaal je de contributie?", ["in twee delen: september en januari", "elke maand", "één keer, in juni"], 0, "When do you pay the fee?", "In september en in januari.", "In two parts."),
    Q("Wat moet elk lid doen?", ["drie keer per seizoen in de kantine helpen", "elke week trainen", "een nieuw lid zoeken"], 0, "What must every member do?", "Drie keer per seizoen in de kantine.", "Help in the canteen three times."),
    Q("Wat mag je eerst doen?", ["drie keer gratis meetrainen", "een maand gratis lid zijn", "de kantine gratis gebruiken"], 0, "What may you do first?", "Drie keer gratis meetrainen.", "Train three times for free.")]),
]

KNM = {
 "Werk en inkomen": [
  Q("Je vakantiegeld is minstens … van je brutoloon.", ["8%", "2%", "25%"], 0, "Your holiday allowance is at least … of your gross pay.", "Minstens 8%, meestal in mei of juni.", "At least 8%."),
  Q("Je bent ziek. Wat mag je werkgever NIET vragen?", ["welke ziekte je hebt", "hoe lang je ongeveer ziek bent", "welk werk een collega moet overnemen"], 0, "What may your employer NOT ask?", "De ziekte en de oorzaak zijn privé (13.9).", "The illness is private."),
  Q("Hoeveel wettelijke vakantiedagen heb je minstens per jaar?", ["4 keer het aantal uren dat je per week werkt", "altijd 10 dagen", "1 dag per maand"], 0, "Legal vacation days per year?", "4 × je uren per week (14.9).", "4 × weekly hours."),
  Q("Wat is netto loon?", ["het geld dat je echt op je rekening krijgt", "je loon vóór belasting", "je vakantiegeld"], 0, "What is net pay?", "Netto = na belasting en premies.", "What you actually get."),
  Q("Hoe lang betaalt je werkgever maximaal (een deel van) je loon als je ziek bent?", ["twee jaar", "zes weken", "tien jaar"], 0, "Max. sick pay period?", "Maximaal 2 jaar, minstens 70% (13.9).", "Up to two years."),
  Q("Je wordt op je werk gediscrimineerd. Met wie kun je eerst praten?", ["met een vertrouwenspersoon", "met de koning", "met de Belastingdienst"], 0, "Discriminated at work: who can you talk to first?", "Vertrouwenspersoon, je werkgever of Discriminatie.nl (14.10).", "A confidential adviser."),
  Q("Je begint een eigen bedrijf. Waar schrijf je het in?", ["bij de Kamer van Koophandel (KvK)", "bij de huisarts", "bij de bibliotheek"], 0, "You start a business. Where do you register?", "Inschrijven in het Handelsregister van de KvK (14.12).", "The Chamber of Commerce."),
  Q("Mag je werkgever ouderschapsverlof weigeren?", ["nee", "ja, altijd", "alleen in december"], 0, "May your employer refuse parental leave?", "Nee, je hebt er recht op (14.9).", "No.")],
 "Omgangsvormen, waarden en normen": [
  Q("Je bent op een verjaardag. Wat zeg je tegen de moeder van de jarige?", ["Gefeliciteerd met je zoon!", "Beterschap!", "Prettige feestdagen!"], 0, "At a birthday, to the mother of the birthday person:", "Je feliciteert ook de familie (18.1).", "Congratulate the family."),
  Q("Je komt tien minuten te laat voor een afspraak. Wat is beleefd?", ["even een berichtje sturen", "niets zeggen", "de afspraak niet meer doen"], 0, "You're ten minutes late. What's polite?", "Even laten weten (18.1).", "Let them know."),
  Q("Wat staat er in artikel 1 van de Grondwet?", ["Iedereen in Nederland wordt in gelijke gevallen gelijk behandeld.", "Iedereen moet stemmen.", "Iedereen moet Nederlands spreken."], 0, "What's in Article 1?", "Gelijke behandeling, discriminatie is verboden (18.3).", "Equal treatment."),
  Q("Mogen twee mannen in Nederland met elkaar trouwen?", ["ja", "nee", "alleen in Amsterdam"], 0, "May two men marry?", "Ja, sinds 2001 (18.3).", "Yes, since 2001."),
  Q("Wat doen veel mensen op 4 mei om 20.00 uur?", ["twee minuten stil zijn", "vuurwerk afsteken", "oranje kleren dragen"], 0, "What happens on May 4 at 8 p.m.?", "Dodenherdenking: twee minuten stilte (17.8).", "Two minutes of silence."),
  Q("Een collega zegt: 'Dat vind ik geen goed plan.' Dat is meestal …", ["eerlijk bedoeld", "een belediging", "een grap"], 0, "A colleague is blunt. That's usually …", "Nederlanders zijn vaak direct (18.1).", "Meant honestly."),
  Q("Mag je in Nederland zeggen wat je denkt?", ["ja, maar je mag niet bedreigen of discrimineren", "nee", "alleen thuis"], 0, "May you say what you think?", "Vrijheid van meningsuiting, met grenzen (18.3).", "Yes, within limits."),
  Q("Je wilt met een vriendin koffie drinken. Wat is normaal?", ["samen een datum prikken in de agenda", "onaangekondigd langskomen om 23.00 uur", "niet vragen"], 0, "Coffee with a friend: what's normal?", "Afspraken in de agenda (18.1).", "Plan a date.")],
 "Wonen": [
  Q("Hoeveel borg mag een verhuurder maximaal vragen?", ["twee keer de kale huur per maand", "een jaar huur", "zoveel als hij wil"], 0, "Max. deposit?", "Maximaal 2 maanden kale huur (12.2).", "Two months' basic rent."),
  Q("Je gaat verhuizen. Wie moet je je nieuwe adres doorgeven?", ["de gemeente", "de koning", "de huisarts alleen"], 0, "You move. Who must you tell?", "Doorgeven aan de gemeente (BRP), 4 weken voor tot 5 dagen na (12.11).", "The municipality."),
  Q("Waarom zijn de afvalregels niet overal hetzelfde?", ["Elke gemeente maakt eigen regels.", "Het waterschap beslist per straat.", "Er zijn geen regels."], 0, "Why do trash rules differ?", "Afval is een taak van de gemeente (12.6).", "Each municipality decides."),
  Q("Waar gooi je glazen potten en flessen?", ["in de glasbak", "bij het restafval", "in de papierbak"], 0, "Where do glass jars go?", "In de glasbak (12.6).", "Glass container."),
  Q("De verwarming in je huurhuis is kapot. Wie bel je?", ["de verhuurder", "de politie", "de gemeente"], 0, "Heating broken in your rental: who do you call?", "Groot onderhoud is voor de verhuurder (12.7).", "The landlord."),
  Q("Wat zijn servicekosten?", ["kosten voor extra's, zoals de schoonmaak van de trap", "de prijs van je huis", "een boete"], 0, "What are service charges?", "Extra kosten naast de kale huur (12.2).", "Extra costs on top of rent."),
  Q("Batterijen en verfresten zijn …", ["klein chemisch afval (kca)", "gft", "papier"], 0, "Batteries and paint are …", "Kca apart inleveren (12.6).", "Small chemical waste."),
  Q("Je buren maken elke nacht veel lawaai. Wat doe je eerst?", ["vriendelijk met de buren praten", "meteen 112 bellen", "de muur verven"], 0, "Noisy neighbors: what first?", "Eerst zelf praten (12.9).", "Talk to them kindly.")],
 "Gezondheid en gezondheidszorg": [
  Q("Je bent ziek, maar het is geen spoed. Wie bel je eerst?", ["de huisarts", "112", "het ziekenhuis"], 0, "Sick, not urgent: who first?", "Eerst de huisarts (13.1).", "Your GP."),
  Q("Wanneer bel je 112?", ["bij levensgevaar", "voor een herhaalrecept", "voor een afspraak bij de tandarts"], 0, "When do you call 112?", "Alleen bij levensgevaar of spoed (13.3).", "Life-threatening emergencies."),
  Q("Voor welke zorg betaal je GEEN eigen risico?", ["de huisarts", "een ziekenhuisopname", "medicijnen van de apotheek"], 0, "No deductible for …", "Huisarts valt buiten het eigen risico (13.6).", "The GP."),
  Q("Moet je een zorgverzekering hebben als je in Nederland woont en werkt?", ["ja, een basisverzekering is verplicht", "nee", "alleen boven 65"], 0, "Is health insurance compulsory?", "Basisverzekering verplicht (13.6).", "Yes."),
  Q("De tandartscontrole voor volwassenen zit …", ["niet in de basisverzekering", "altijd in de basisverzekering", "in de huur"], 0, "Adult dental checkup is …", "Niet in het basispakket; aanvullend verzekeren kan (13.7).", "Not in the basic package."),
  Q("Het is zondag en je kind heeft hoge koorts. Je belt …", ["de huisartsenpost", "de school", "de apotheek"], 0, "Sunday, child with high fever: you call …", "Buiten kantoortijd: huisartsenpost (13.3).", "Out-of-hours GP."),
  Q("Waar lees je hoe je een medicijn moet gebruiken?", ["in de bijsluiter", "op de kassabon", "in de huurovereenkomst"], 0, "Where do you read how to use a medicine?", "De bijsluiter (13.4).", "The leaflet."),
  Q("Wat heb je meestal nodig voor medicijnen bij de apotheek?", ["een recept van de dokter", "een stempas", "een DigiD-code"], 0, "What do you usually need?", "Een recept (13.4).", "A prescription.")],
 "Geschiedenis en geografie": [
  Q("Hoeveel provincies heeft Nederland?", ["12", "50", "7"], 0, "How many provinces?", "12 provincies (17.3).", "12."),
  Q("Wat is de hoofdstad van Nederland?", ["Amsterdam", "Den Haag", "Utrecht"], 0, "Capital of the Netherlands?", "Amsterdam; de regering zit in Den Haag (18.5).", "Amsterdam."),
  Q("Wat vieren we op 5 mei?", ["de bevrijding in 1945", "de verjaardag van de koning", "Sinterklaas"], 0, "May 5 celebrates …", "Bevrijdingsdag (17.8).", "Liberation."),
  Q("Wanneer was Nederland bezet door Duitsland?", ["1940–1945", "1914–1918", "1600–1700"], 0, "When was NL occupied?", "1940–1945 (17.8).", "1940–1945."),
  Q("De Gouden Eeuw was in de …", ["17e eeuw", "20e eeuw", "12e eeuw"], 0, "The Golden Age was the …", "De 1600s (17.8).", "17th century."),
  Q("Je reist met OVpay. Wat moet je doen?", ["in- en uitchecken met dezelfde pas", "alleen inchecken", "een kaartje kopen bij de chauffeur"], 0, "Traveling with OVpay:", "In- en uitchecken met dezelfde pas (17.1).", "Check in and out with the same card."),
  Q("Welke kleur moet het achterlicht van je fiets hebben?", ["rood", "wit", "blauw"], 0, "Rear bike light color?", "Rood achter, wit of geel voor (17.2).", "Red."),
  Q("Wie zorgt voor de dijken en het waterpeil?", ["het waterschap", "de school", "de huisarts"], 0, "Who manages dikes and water levels?", "Het waterschap (18.5).", "The water board.")],
 "Instanties": [
  Q("Waarmee log je in bij de overheid, bijvoorbeeld bij de Belastingdienst?", ["DigiD", "je pinpas", "je stempas"], 0, "How do you log in to government sites?", "Met DigiD (15.2).", "DigiD."),
  Q("Je bank belt en vraagt je pincode. Wat doe je?", ["Niets geven en ophangen: een bank vraagt nooit je pincode.", "De code geven.", "De code mailen."], 0, "Your 'bank' asks for your PIN:", "Fraude! Een bank vraagt nooit codes (15.7).", "Hang up — it's fraud."),
  Q("Je fiets is gestolen, maar er is geen spoed. Welk nummer bel je?", ["0900-8844", "112", "14 050"], 0, "Bike stolen, no emergency:", "Politie geen spoed: 0900-8844, of online aangifte (15.10).", "0900-8844."),
  Q("Je inkomen verandert en je krijgt toeslagen. Wat moet je doen?", ["de verandering doorgeven", "niets", "pas na vijf jaar iets zeggen"], 0, "Your income changes and you get allowances:", "Wijzigingen doorgeven, anders moet je misschien terugbetalen (15.6).", "Report the change."),
  Q("Waar vraag je een paspoort of ID-kaart aan?", ["bij de gemeente", "bij de politie", "bij de bank"], 0, "Where do you apply for a passport?", "Bij de gemeente (15.1).", "The municipality."),
  Q("Welke verzekering is verplicht als je een auto hebt?", ["WA-verzekering", "reisverzekering", "inboedelverzekering"], 0, "Compulsory for car owners?", "WA is verplicht (15.9).", "Liability insurance."),
  Q("Je krijgt een verkeersboete en vindt hem onterecht. Wat kun je doen?", ["bezwaar maken (in beroep gaan) vóór de datum in de brief", "de brief weggooien", "dubbel betalen"], 0, "An unfair traffic fine:", "In beroep bij de officier van justitie, dan nog niet betalen (15.3).", "Appeal before the deadline."),
  Q("Wat is je BSN?", ["je persoonlijke nummer bij de overheid", "je bankpas", "je huisnummer"], 0, "What's a BSN?", "Burgerservicenummer (15.4).", "Your citizen service number.")],
 "Staatsinrichting en rechtsstaat": [
  Q("Heeft de koning politieke macht?", ["nee, de ministers zijn verantwoordelijk", "ja, hij maakt alle wetten", "ja, hij kiest de burgemeesters zelf"], 0, "Does the king have political power?", "Nee (18.5).", "No."),
  Q("Hoeveel leden heeft de Tweede Kamer?", ["150", "75", "12"], 0, "Members of the Tweede Kamer?", "150 (18.5).", "150."),
  Q("Wie kiest de leden van de Eerste Kamer?", ["de leden van de Provinciale Staten", "alle inwoners rechtstreeks", "de koning"], 0, "Who elects the Eerste Kamer?", "De Provinciale Staten (18.5).", "The provincial councils."),
  Q("Een Amerikaan woont twee jaar legaal in Nederland. Voor welke verkiezing mag hij stemmen?", ["het waterschap", "de Tweede Kamer", "de gemeenteraad"], 0, "American, 2 years legal residence: may vote for …", "Waterschap met geldige verblijfsvergunning; gemeenteraad pas na 5 jaar (18.6).", "The water board."),
  Q("Wat neem je mee naar het stembureau?", ["je stempas en een geldig identiteitsbewijs", "alleen je pinpas", "niets"], 0, "What do you bring to vote?", "Stempas + ID (18.6).", "Voting pass + ID."),
  Q("Wie beslist in jouw gemeente over afval en parken?", ["de gemeenteraad (met burgemeester en wethouders)", "de Eerste Kamer", "de koning"], 0, "Who decides on trash and parks locally?", "De gemeente (18.5).", "The municipality."),
  Q("Is stemmen verplicht in Nederland?", ["nee", "ja", "alleen voor de Tweede Kamer"], 0, "Is voting compulsory?", "Nee (18.6).", "No."),
  Q("Wat is de belangrijkste wet van Nederland?", ["de Grondwet", "de cao", "het huurcontract"], 0, "The most important law?", "De Grondwet (18.3).", "The Constitution.")],
 "Onderwijs en opvoeding": [
  Q("Vanaf welke leeftijd moeten kinderen naar school (leerplicht)?", ["5 jaar", "7 jaar", "3 jaar"], 0, "Compulsory school starts at …", "Leerplicht vanaf 5 jaar (16.2).", "Age 5."),
  Q("Je wilt een week op vakantie buiten de schoolvakantie. Mag dat?", ["nee, alleen in uitzonderingen met toestemming", "ja, altijd", "ja, als je het de juf vertelt"], 0, "Vacation outside school holidays?", "Niet toegestaan; verlof alleen bij uitzonderingen (16.2).", "Not allowed."),
  Q("Moet je de ouderbijdrage betalen?", ["nee, die is vrijwillig", "ja, anders mag je kind niet naar school", "ja, € 500 per jaar"], 0, "Must you pay the parental contribution?", "Vrijwillig; elk kind mag meedoen (16.3).", "No, it's voluntary."),
  Q("Hoeveel groepen heeft de basisschool?", ["8 (groep 1 tot en met 8)", "12", "4"], 0, "How many groups in primary school?", "Groep 1–8 (16.1).", "8."),
  Q("Mogen ouders hun kind slaan als straf?", ["nee, geweld in de opvoeding is verboden", "ja", "alleen thuis"], 0, "May parents hit their child as punishment?", "Verboden sinds 2007 (16.7).", "No."),
  Q("Je hebt een diploma uit de VS. Waar kun je laten zien wat het waard is in Nederland?", ["bij het IDW (Nuffic/SBB)", "bij de huisarts", "bij de KvK"], 0, "Foreign diploma evaluation:", "Internationale Diplomawaardering (16.10).", "IDW."),
  Q("Wie krijgt in groep 8 een schooladvies?", ["elk kind", "alleen kinderen met hoge cijfers", "niemand"], 0, "Who gets a school advice in group 8?", "Elk kind krijgt een schooladvies (16.1).", "Every child."),
  Q("Tot welke leeftijd moet je naar school als je nog geen startkwalificatie (havo, vwo of mbo-2) hebt?", ["18 jaar", "14 jaar", "25 jaar"], 0, "Until what age without a basic qualification?", "Kwalificatieplicht tot 18 (16.2).", "18.")],
}

schrijven = {
  "form": {"title": "Opdracht 1 · Formulier", "en": "Task 1 · Fill in a form",
    "intro": "Je wilt lid worden van de bibliotheek. Vul het formulier in. Je mag een verzonnen adres gebruiken.",
    "fields": [["Voornaam", "first name"], ["Achternaam", "last name"], ["Geboortedatum (dd-mm-jjjj)", "date of birth, day first"], ["Straat en huisnummer", "street and number"], ["Postcode en woonplaats", "postcode and town"], ["E-mailadres", "email"], ["Waarom wil je lid worden?", "why you want to join — one sentence"]],
    "model": ["Taylor", "Brooks", "12-04-1997", "Van Lieflandlaan 8", "3571 AB Utrecht", "taylor@voorbeeld.nl", "Ik wil Nederlandse boeken lezen en naar het Taalcafé gaan."],
    "check": ["Datum: eerst de dag, dan de maand (12-04-1997).", "Postcode: 4 cijfers + 2 letters.", "De laatste vraag in een hele zin, met een hoofdletter en een punt."]},
  "tasks": [
    {"title": "Een e-mail aan je verhuurder", "en": "An email to your landlord",
     "intro": "De kraan in je keuken lekt al een week. Schrijf een e-mail aan je verhuurder (meneer De Boer). Schrijf: wat het probleem is, sinds wanneer, en wanneer je thuis bent voor een monteur. Gebruik u.",
     "model": "Beste meneer De Boer,\n\nDe kraan in mijn keuken lekt al een week. Er staat elke ochtend water op de vloer. Kunt u een monteur sturen? Ik ben op maandag en woensdag de hele dag thuis.\n\nMet vriendelijke groet,\nTaylor Brooks",
     "check": ["Aanhef met de naam (Beste meneer De Boer,)", "Het probleem + sinds wanneer", "Wanneer je thuis bent", "u, en een nette afsluiting (Met vriendelijke groet,)"]},
    {"title": "Een berichtje aan een collega", "en": "A message to a colleague",
     "intro": "Je bent ziek en kunt morgen niet werken. Stuur een berichtje aan je collega Sem. Vraag of hij je dienst kan overnemen en zeg wat je terugdoet.",
     "model": "Hoi Sem, ik ben ziek en kan morgen niet werken. Kun jij mijn dienst van 9.00 tot 13.00 uur overnemen? Dan werk ik volgende week een keer voor jou. Laat je het even weten? Groetjes, Taylor",
     "check": ["Wat er is (ziek, morgen niet werken)", "Een duidelijke vraag", "Wat je terugdoet", "Informeel is goed: je/jij, Groetjes"]},
    {"title": "Een briefje voor de buren", "en": "A note for the neighbors",
     "intro": "Je geeft zaterdagavond een feestje voor je verjaardag. Schrijf een briefje voor de buren. Schrijf wanneer het is, tot hoe laat, en nodig ze uit.",
     "model": "Beste buren,\n\nZaterdag 14 juni vier ik mijn verjaardag. Vanaf 20.00 uur komen er vrienden en het kan wat drukker zijn. Om 0.00 uur zetten we de muziek zachter. Jullie zijn ook van harte welkom!\n\nGroeten, Taylor (nummer 8)",
     "check": ["De dag en de tijd", "Tot hoe laat / rekening houden met de buren", "Een uitnodiging", "Je naam en huisnummer"]},
    {"title": "Een klacht aan een webwinkel", "en": "A complaint to a webshop",
     "intro": "Je hebt online een jas besteld. Je hebt een verkeerde maat gekregen. Schrijf een e-mail: wat je hebt besteld, wat er mis is, en wat je wilt.",
     "model": "Geachte heer, mevrouw,\n\nOp 2 november heb ik bij u een winterjas besteld in maat M (bestelnummer 55120). Ik heb maat XL gekregen. Ik wil de jas graag ruilen voor maat M. Kunt u mij laten weten hoe ik de jas kan terugsturen?\n\nMet vriendelijke groet,\nTaylor Brooks",
     "check": ["Formeel: Geachte heer, mevrouw / u", "Wat en wanneer besteld (met nummer)", "Wat er mis is", "Wat je wilt (ruilen of geld terug)"]},
    {"title": "Een e-mail aan de juf", "en": "An email to the teacher",
     "intro": "Je dochter Lisa moet donderdag naar de tandarts en komt om 10.30 uur op school. Schrijf een korte e-mail aan juf Esther.",
     "model": "Beste juf Esther,\n\nLisa moet donderdag om 9.00 uur naar de tandarts. Ze komt daarna, om ongeveer 10.30 uur, op school. Ik breng haar zelf.\n\nMet vriendelijke groet,\nTaylor Brooks",
     "check": ["Wie, wanneer en waarom", "Hoe laat Lisa komt", "Aanhef en afsluiting"]},
    {"title": "Een kaartje voor een vriendin", "en": "A card for a friend",
     "intro": "Je vriendin Mirjam is geslaagd voor haar examen. Schrijf een kaartje: feliciteer haar en stel voor om iets samen te doen.",
     "model": "Lieve Mirjam,\n\nGefeliciteerd met je diploma! Wat knap van je. Zullen we volgende week samen uit eten gaan om het te vieren? Ik trakteer!\n\nLiefs, Taylor",
     "check": ["Een felicitatie", "Een voorstel (Zullen we …?)", "Informele aanhef en groet"]}]}

spreken = [
  {"prompt": "Je collega vraagt: 'Wat heb je dit weekend gedaan?' Vertel twee dingen.", "en": "Your colleague asks what you did this weekend. Tell two things.", "model": "Zaterdag heb ik boodschappen gedaan en 's avonds heb ik met vrienden gegeten. Zondag ben ik gaan fietsen."},
  {"prompt": "Je belt de huisarts. Je hebt al drie dagen koorts. Wat zeg je?", "en": "You call the GP: three days of fever.", "model": "Goedemorgen, u spreekt met Taylor Brooks. Ik heb al drie dagen koorts en ik hoest veel. Kan ik vandaag langskomen?"},
  {"prompt": "Je staat op het station. Je wilt weten van welk spoor de trein naar Zwolle vertrekt. Wat vraag je?", "en": "Ask which platform the train to Zwolle leaves from.", "model": "Pardon, van welk spoor vertrekt de trein naar Zwolle?"},
  {"prompt": "Een buurvrouw vraagt of je zaterdag haar planten water wilt geven. Je kunt niet. Wat zeg je?", "en": "Your neighbor asks you to water her plants on Saturday. You can't.", "model": "Wat jammer, zaterdag kan ik niet, want dan ben ik in Groningen. Misschien kan ik zondag wel?"},
  {"prompt": "Vertel iets over je werk of je opleiding: wat doe je, en wat vind je ervan?", "en": "Tell about your work or studies and what you think of it.", "model": "Ik werk als ontwerper. Ik werk vier dagen per week, vaak thuis. Ik vind mijn werk leuk, omdat ik creatief kan zijn."},
  {"prompt": "Je bent in een winkel. De broek is te klein. Vraag of je een grotere maat kunt krijgen.", "en": "Ask for a bigger size.", "model": "Deze broek is te klein. Heeft u hem ook in een grotere maat?"},
  {"prompt": "Een vriend vraagt: 'Wat vind je van het weer in Nederland?' Geef je mening en een reden.", "en": "Give your opinion about Dutch weather with a reason.", "model": "Ik vind het weer niet zo goed, want het regent vaak en het waait hard. Maar de zomer is wel fijn, omdat het niet te warm is."},
  {"prompt": "Je wilt een afspraak verzetten bij de kapper. Bel en zeg waarom.", "en": "Call to move your hairdresser appointment and say why.", "model": "Hallo, met Taylor. Ik heb morgen om 14.00 uur een afspraak, maar ik moet werken. Kan ik de afspraak verzetten naar vrijdag?"},
  {"prompt": "Vertel over een feestdag in Amerika en vergelijk die met een Nederlandse feestdag.", "en": "Compare an American and a Dutch holiday.", "model": "In Amerika vieren we Thanksgiving in november. Dan eten we kalkoen met de familie. In Nederland is Koningsdag een groot feest: iedereen draagt oranje en er is een vrijmarkt."},
  {"prompt": "Je nieuwe collega vraagt waar je woont. Beschrijf je huis en je buurt.", "en": "Describe your home and neighborhood.", "model": "Ik woon in een appartement in Utrecht, op de tweede verdieping. Het heeft twee kamers en een klein balkon. De buurt is rustig en er is een park dichtbij."},
  {"prompt": "Je bent ziek en belt je werk. Wat zeg je? (Let op: je hoeft niet te zeggen wat je hebt.)", "en": "Call in sick (you don't have to say what you have).", "model": "Goedemorgen, met Taylor. Ik ben ziek en kan vandaag niet komen werken. Ik denk dat ik morgen weer beter ben."},
  {"prompt": "Een vriendin wil naar het strand, maar het gaat regenen. Stel iets anders voor.", "en": "Suggest something else because of rain.", "model": "Het gaat morgen regenen. Zullen we naar een museum gaan? Daarna kunnen we koffie drinken in de stad."},
  {"prompt": "Vertel wat je volgend jaar wilt doen of leren.", "en": "Tell what you want to do or learn next year.", "model": "Volgend jaar wil ik mijn Nederlands nog beter maken. Ik ga ook mijn rijbewijs halen, want dan kan ik makkelijker naar mijn werk."},
  {"prompt": "Je ziet op straat dat iemand van de fiets is gevallen. Hij heeft pijn aan zijn been. Wat zeg je tegen hem?", "en": "Someone fell off their bike. What do you say?", "model": "Gaat het? Heeft u pijn? Blijf maar even zitten. Zal ik iemand bellen?"},
  {"prompt": "Leg uit hoe je in Nederland met de trein reist.", "en": "Explain how to travel by train in the Netherlands.", "model": "Je checkt in op het station met je bankpas of OV-pas. Dan stap je in de trein. Op het station waar je uitstapt, check je uit met dezelfde pas."},
  {"prompt": "Je bent op een verjaardag en je kent niemand. Stel jezelf voor en stel een vraag.", "en": "Introduce yourself at a party and ask a question.", "model": "Hoi, ik ben Taylor, een vriendin van Mirjam. Ik kom uit Amerika en ik woon nu in Utrecht. Hoe ken jij Mirjam?"},
]

parts = [
  {"key": "lezen", "slot": 1, "nl": "Lezen", "en": "Reading", "minutes": 65, "n": 25, "pass": 0.72, "graded": True,
   "intro": "Lees de teksten en kies het goede antwoord. Op het echte examen mag je bij Lezen een papieren woordenboek (Van Dale NT2) gebruiken.",
   "introEn": "Read the texts and choose the right answer. 25 questions in 65 minutes; a pass needs 18 right."},
  {"key": "luisteren", "slot": 2, "nl": "Luisteren", "en": "Listening", "minutes": 45, "n": 25, "pass": 0.72, "graded": True,
   "intro": "Luister en kies wat je hoort. Je kunt elk fragment vaker beluisteren.",
   "introEn": "Listen and choose what you hear. 25 questions in 45 minutes; a pass needs 18 right. The real exam uses short films."},
  {"key": "knm", "slot": 3, "nl": "KNM", "en": "Knowledge of Dutch society", "minutes": 45, "n": 40, "pass": 0.7, "graded": True,
   "intro": "Kennis van de Nederlandse Maatschappij: 40 vragen over werk, wonen, zorg, geschiedenis, instanties, politiek, school en omgangsvormen.",
   "introEn": "40 questions in 45 minutes; a pass needs 28 right. On the real exam each question comes with a short film; here you read the situation."},
  {"key": "schrijven", "nl": "Schrijven", "en": "Writing", "minutes": 40, "graded": False,
   "intro": "Vier opdrachten: een formulier en drie korte teksten. Daarna vergelijk je met een voorbeeld en kijk je jezelf na.",
   "introEn": "Four tasks in 40 minutes, like the real exam (there it's on paper). Not graded here: compare with the model answer and check yourself."},
  {"key": "spreken", "nl": "Spreken", "en": "Speaking", "minutes": 35, "graded": False,
   "intro": "Acht situaties. Zeg je antwoord hardop — je kunt het opnemen en terugluisteren. Daarna zie je een voorbeeldantwoord.",
   "introEn": "Eight situations in 35 minutes. Speak your answer out loud; you can record and play it back (the recording stays on this page only). Not graded here."},
]

doc = {"_readme": "Examen A2 banks, written by tools/build_examen_a2.py. Each visit picks a fresh set: Lezen texts until 25 questions, KNM 5 per theme, Luisteren 25 recorded listening clips from the A2 lessons (part hidden until there are enough), Schrijven the form + 3 tasks, Spreken 8 situations.",
       "parts": parts, "lezen": lezen, "knm": [dict(q, theme=t) for t, qs in KNM.items() for q in qs], "schrijven": schrijven, "spreken": spreken}
with open(OUT, "w") as f: f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("lezen", sum(len(t["questions"]) for t in lezen), "questions in", len(lezen), "texts · knm", sum(len(v) for v in KNM.values()), "· schrijven", len(schrijven["tasks"]), "· spreken", len(spreken))
