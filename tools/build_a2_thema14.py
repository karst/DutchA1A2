"""A2 · Thema 14 "Werk" — lessons t14-01 … t14-13 (reference generator; edit the JSON directly afterwards).
A2 is built from public sources (KNM eindtermen 2024, nt2taalmenu.nl A2 grammar list), not from a textbook — see the
project doc plan-a2.md. All texts, names, sentences and exercises are written for this site."""
import json, os
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data", "lessons")

def V(nl, en, say, note=None):
    d = {"nl": nl, "en": en, "say": say}
    if note: d["note"] = note
    return d
def L(nl, en, who=None):
    d = {"nl": nl, "en": en}
    if who: d = {"who": who, **d}
    return d
W = lambda nl, en: {"nl": nl, "en": en}
def TF(q, a, en, wnl, wen): return {"q": q, "a": a, "en": en, "why": W(wnl, wen)}
def CH(q, options, a, en=None, why=None):
    d = {}
    if q is not None: d["q"] = q
    d["options"] = options; d["a"] = a
    if en: d["en"] = en
    if why: d["why"] = W(*why)
    return d
def vocab(items, title="Woorden", en="Words"): return {"type": "vocab", "title": title, "en": en, "items": items}
def text(title, en, lines, instruction=None):
    d = {"type": "text", "title": title, "en": en, "lines": lines}
    if instruction: d["instruction"] = instruction
    return d
def info(title, en, paragraphs=None, table=None, examples=None, tableNl=False):
    d = {"type": "info", "title": title, "en": en}
    if paragraphs: d["paragraphs"] = paragraphs
    if table: d["table"] = table; d["tableNl"] = tableNl
    if examples: d["examples"] = [W(a, b) for a, b in examples]
    return d
def ex(kind, title, en, instruction=None, **kw):
    d = {"type": "exercise", "kind": kind, "title": title, "en": en}
    if instruction: d["instruction"] = instruction
    d.update(kw); return d
def tf(title, en, items, instruction=None): return ex("truefalse", title, en, instruction, items=items)
def choice(title, en, items, instruction=None): return ex("choice", title, en, instruction, items=items)
def say(items, title="Praat zelf", en="Your turn — say it out loud"):
    return ex("say", title, en, items=[{"prompt": p, "nl": n} for p, n in items])
def repeat(words, title="Zeg na", en="Repeat — listen, then say it"):
    return ex("repeat", title, en, items=[{"nl": w, "en": e} for w, e in words])
def listen(title, en, items, instruction="Tap the speaker, then choose what you hear."):
    return ex("listen", title, en, instruction, items=[{"audio": a, "options": o, "a": i} for a, o, i in items])
def match(title, en, pairs, instruction="Tap a Dutch word, then its English meaning."):
    return ex("match", title, en, instruction, pairs=pairs)
def spell(items, title="Zet de letters goed", en="Put the letters in order"):
    return ex("spell", title, en, "Tap the letters in the right order.", items=[{"a": a, "hint": h} for a, h in items])
def order(items, title="Zinsbouw", en="Word order"):
    return ex("order", title, en, "Tap the words in the right order.",
              items=[{"words": w, "a": a if isinstance(a, list) else [a], "en": e} for w, a, e in items])
def conj(items, title="Vervoegen", en="Conjugate"):
    return ex("conjugate", title, en, "Type the right form of the verb.",
              items=[{"q": q, "verb": v, "a": a if isinstance(a, list) else [a], "en": e, "why": W(wn, we)} for q, v, a, e, wn, we in items])
GF = ["goed", "fout"]

def review(items, title="Weet je het nog?", en="Do you remember? — review of earlier lessons"):
    return ex("choice", title, en, "These come from earlier lessons. Can you still do them?", items=items)

lessons = {}

# ---------------------------------------------------------------- 14.1
lessons["t14-01"] = dict(number="14.1", nl="Gezocht!", en="Reading job ads",
  goals=["Read a job ad: functie, uren, salaris, eisen, aanbod", "Know bruto (gross) vs netto (net) and fulltime/parttime", "Know there's a legal minimum wage per hour"],
  sections=[
    vocab([V("de vacature", "the job opening · ad", "duh vah-kah-TUU-ruh"), V("de functie", "the position · job", "duh FUHNK-see"), V("fulltime · parttime", "full-time · part-time", "FOOL-taim · PAHRT-taim"),
           V("het salaris", "the salary", "ut sah-LAAH-ris"), V("bruto", "gross (before tax)", "BRUU-toh"), V("netto", "net (after tax)", "NET-toh"),
           V("de eis · de eisen", "the requirement(s)", "duh EYS"), V("de ervaring", "the experience", "duh ur-VAAH-ring"), V("het contract", "the contract", "ut kon-TRAHKT"),
           V("tijdelijk · vast", "temporary · permanent", "TEI-duh-luk · VAHST"), V("de werkgever", "the employer", "duh VERK-khay-vur"), V("de werknemer", "the employee", "duh VERK-nay-mur")]),
    text("Vacature", "Job opening", [
      L("Gezocht: medewerker klantenservice (24–32 uur per week)", "Wanted: customer service employee (24–32 hours a week)", "advertentie"),
      L("Bij Fietsplaats Utrecht help je klanten aan de telefoon, per mail en in de chat.", "At Fietsplaats Utrecht you help customers on the phone, by e-mail and in the chat.", "advertentie"),
      L("Wat vragen wij? Je spreekt Nederlands en Engels. Je bent vriendelijk en geduldig. Ervaring is een pluspunt, maar niet nodig.", "What do we ask? You speak Dutch and English. You're friendly and patient. Experience is a plus, but not required.", "advertentie"),
      L("Wat bieden wij? Een contract voor een jaar, daarna kans op een vast contract. Salaris € 2.650 bruto per maand bij 32 uur. Een fiets van de zaak!", "What do we offer? A one-year contract, then a chance of a permanent one. Salary €2,650 gross per month for 32 hours. A company bike!", "advertentie"),
      L("Reageren? Stuur je cv en een korte motivatie vóór 15 januari naar vacatures@fietsplaats.example.", "Interested? Send your CV and a short motivation before January 15 to vacatures@fietsplaats.example.", "advertentie")],
      "A made-up ad and company for practice."),
    info("Bruto, netto en het minimumloon", "Gross, net and minimum wage", paragraphs=[
      "Salaries in the Netherlands are usually given bruto per maand (gross per month), not per year like in the US. Netto is what's left after tax and premiums — what you actually get in your account (more in 14.7).",
      "Fulltime is usually 36–40 hours a week. Many Dutch people work parttime — 24 or 32 hours is very normal.",
      "There is a legal minimum wage per hour for everyone 21 and older: € 15,29 bruto per hour from January 1, 2027 (it's updated every January and July — check rijksoverheid.nl).",
      "Tijdelijk contract = temporary; vast contract = permanent ('voor onbepaalde tijd')."],
      examples=[("Hoeveel uur per week is de functie?", "How many hours a week is the job?"), ("Is het salaris bruto of netto?", "Is the salary gross or net?"), ("Is het een vast contract?", "Is it a permanent contract?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De functie is fulltime, 40 uur.", False, "The job is full-time, 40 hours.", "Nee, 24 tot 32 uur.", "No, 24–32 hours."),
      TF("Je moet Nederlands en Engels spreken.", True, "You must speak Dutch and English.", "Ja.", "Yes."),
      TF("Je moet ervaring hebben.", False, "You must have experience.", "Nee, dat is een pluspunt, niet nodig.", "No, a plus only."),
      TF("Het salaris is € 2.650 netto.", False, "The salary is €2,650 net.", "Nee, bruto.", "No, gross."),
      TF("Je krijgt meteen een vast contract.", False, "You get a permanent contract right away.", "Nee, eerst een jaar, daarna misschien vast.", "No, first one year."),
      TF("Je moet reageren vóór 15 januari.", True, "You must reply before January 15.", "Ja.", "Yes.")]),
    choice("Wat betekent het?", "What does it mean?", [
      CH("€ 2.650 bruto", ["before tax", "after tax", "per year"], 0, None, ("bruto = voor belasting.", "gross.")),
      CH("een vast contract", ["permanent", "temporary", "part-time"], 0, None, ("vast = permanent.", "permanent.")),
      CH("Ervaring is een pluspunt.", ["nice to have", "required", "not wanted"], 0, None, ("pluspunt = extra, niet nodig.", "a plus.")),
      CH("Wat vragen wij?", ["requirements", "salary", "address"], 0, None, ("eisen.", "requirements.")),
      CH("Het minimumloon in Nederland is …", ["per uur (21+)", "per jaar", "er is geen minimumloon"], 0, None, ("Een minimumloon per uur.", "Per hour."))]),
    order([(["hoeveel", "uur", "per", "week", "is", "de", "functie"], "Hoeveel uur per week is de functie?", "How many hours a week is the job?"),
           (["is", "het", "salaris", "bruto", "of", "netto"], "Is het salaris bruto of netto?", "Is the salary gross or net?")]),
    review([
      CH("Vóór 15 januari = … (2.10, US)", ["before January 15", "after January 15", "on January 15"], 0, None, ("vóór = before.", "before.")),
      CH("€ 2.650 zeg je als … (6.13)", ["tweeduizend zeshonderdvijftig euro", "twintig zesenvijftig euro", "tweehonderdvijfenzestig euro"], 0, None, ("2.650.", "2,650.")),
      CH("Je ___ Nederlands en Engels. (2.13)", ["spreekt", "spreek", "spreken"], 0, None, ("je spreekt.", "je spreekt.")),
      CH("Is het ___ vaste baan? (8.7)", ["een", "de", "het"], 0, None, ("een baan.", "een.")),
      CH("Ik werk ___ als docent. (11.1)", ["al twee jaar", "sinds twee jaar geleden"], 0, None, ("al + periode.", "al."))]),
    say([("Ask how many hours a week the job is.", "Hoeveel uur per week is de functie?"), ("Ask if the salary is gross or net.", "Is het salaris bruto of netto?"), ("Say you're looking for a part-time job.", "Ik zoek een parttime baan.")]),
  ])

# ---------------------------------------------------------------- 14.2
lessons["t14-02"] = dict(number="14.2", nl="Mijn cv", en="Writing a Dutch CV",
  goals=["Know the parts of a Dutch cv: personalia, werkervaring, opleiding, vaardigheden, talen", "Describe your work and studies in short phrases", "Know what you don't have to put on it"],
  sections=[
    vocab([V("het cv", "the CV · résumé", "ut say-VAY"), V("de personalia", "personal details", "duh per-soh-NAAH-lee-yah"), V("de werkervaring", "the work experience", "duh VERK-ur-vaah-ring"),
           V("de opleiding", "the education · training", "duh OP-ley-ding"), V("het diploma", "the diploma", "ut dee-PLOH-mah"), V("de vaardigheden", "the skills", "duh VAAHR-dukh-hay-duh"),
           V("de talen", "the languages", "duh TAAH-luh"), V("moedertaal", "native language", "MOO-dur-taahl"), V("de stage", "the internship", "duh STAAH-zhuh"),
           V("verantwoordelijk voor", "responsible for", "vur-ahnt-VOHR-duh-luk vohr"), V("heden", "present (now)", "HAY-duh"), V("de referentie", "the reference", "duh ray-fuh-REN-see")]),
    info("Een Nederlands cv", "A Dutch CV", paragraphs=[
      "A Dutch cv is usually 1–2 pages, newest first: personalia (name, phone, e-mail, city), a short profile, werkervaring, opleiding, vaardigheden, talen, sometimes hobby's.",
      "You don't have to give your age, nationality, religion, marital status or a photo. Leaving those out can help prevent unfair treatment (more in 14.10).",
      "Languages with a level: Engels — moedertaal · Nederlands — A2 (de cursus loopt).",
      "Dates: 2022 – heden = 2022 – present. Short phrases, no 'ik' needed: Verantwoordelijk voor klantcontact."]),
    text("Het cv van Taylor", "Taylor's CV", [
      L("Taylor Brooks — Utrecht — 06-12345678 — taylor@voorbeeld.nl", "Taylor Brooks — Utrecht — phone — e-mail"),
      L("Profiel: Grafisch ontwerper met acht jaar ervaring. Creatief, precies en goed in teamwerk.", "Profile: Graphic designer with eight years of experience. Creative, precise and good at teamwork."),
      L("Werkervaring: 2024 – heden: freelance ontwerper, Utrecht. 2018 – 2024: ontwerper bij een reclamebureau in Nashville (VS).", "Work experience: 2024 – present: freelance designer, Utrecht. 2018 – 2024: designer at an ad agency in Nashville (US)."),
      L("Opleiding: Bachelor Grafisch Ontwerp, Verenigde Staten, 2018.", "Education: Bachelor's in Graphic Design, United States, 2018."),
      L("Talen: Engels (moedertaal), Nederlands (A2, cursus loopt), Spaans (basis).", "Languages: English (native), Dutch (A2, course ongoing), Spanish (basic).")],
      "Made-up details; the phone number and e-mail are examples."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft acht jaar ervaring.", True, "Taylor has eight years of experience.", "Ja.", "Yes."),
      TF("Taylor werkt nu bij een reclamebureau in Nashville.", False, "Taylor now works at an ad agency in Nashville.", "Nee, dat was tot 2024. Nu freelance in Utrecht.", "No, until 2024."),
      TF("Nederlands is de moedertaal van Taylor.", False, "Dutch is Taylor's native language.", "Nee, Engels.", "No, English."),
      TF("Op een Nederlands cv moet een foto.", False, "A Dutch CV must have a photo.", "Nee, dat hoeft niet.", "No, not required.")]),
    choice("Waar staat het op je cv?", "Where does it go on your CV?", [
      CH("Bachelor Biologie, 2015", ["opleiding", "werkervaring", "talen"], 0, None, ("Een studie → opleiding.", "education.")),
      CH("2020 – heden: kok bij restaurant De Zon", ["werkervaring", "opleiding", "personalia"], 0, None, ("Werk → werkervaring.", "work experience.")),
      CH("Duits (basis)", ["talen", "vaardigheden", "opleiding"], 0, None, ("Een taal → talen.", "languages.")),
      CH("Je telefoonnummer en e-mail", ["personalia", "profiel", "referenties"], 0, None, ("Gegevens → personalia.", "personal details.")),
      CH("Moet je je geloof op je cv zetten?", ["Nee", "Ja"], 0, None, ("Dat hoeft niet.", "Not required."))]),
    review([
      CH("2018 – 2024 is in het … (13.5)", ["verleden", "heden"], 0, "past", ("Voorbij = verleden.", "past.")),
      CH("Ik werk ___ ontwerper. (11.1)", ["als", "een", "bij"], 0, None, ("werken als + beroep.", "als.")),
      CH("Ik ___ in 2018 mijn diploma gehaald. (11.11)", ["heb", "ben"], 0, None, ("halen → hebben.", "heb.")),
      CH("de taal → de … (12.10)", ["talen", "taalen", "taals"], 0, None, ("ta-len: open lettergreep.", "talen.")),
      CH("Taylor is precies. Taylor werkt ___ dan ik. (13.11)", ["preciezer", "preciesser", "meest precies"], 0, None, ("s → z: preciezer.", "preciezer."))]),
    say([("Say what you studied.", "Ik heb … gestudeerd."), ("Say how many years of experience you have.", "Ik heb … jaar ervaring."), ("Say which languages you speak.", "Ik spreek Engels en een beetje Nederlands.")]),
  ])

# ---------------------------------------------------------------- 14.3
lessons["t14-03"] = dict(number="14.3", nl="Solliciteren", en="Applying: the e-mail and the interview",
  goals=["Write a short application e-mail", "Answer common interview questions", "Ask your own questions at the end"],
  sections=[
    vocab([V("solliciteren (naar)", "to apply (for)", "so-lee-see-TAY-ruh"), V("de sollicitatie", "the application", "duh so-lee-see-TAAH-see"), V("de sollicitatiebrief", "the cover letter", "duh so-lee-see-TAAH-see-breef"),
           V("het sollicitatiegesprek", "the job interview", "ut so-lee-see-TAAH-see-khuh-sprek"), V("de motivatie", "the motivation", "duh moh-tee-VAAH-see"), V("de sterke punten", "the strengths", "duh STER-kuh PUHN-tuh"),
           V("uitnodigen", "to invite", "OWT-noh-duh-khuh"), V("de bijlage", "the attachment", "duh BEY-laah-khuh"), V("beschikbaar", "available", "buh-SKHIK-baahr"),
           V("Waarom wilt u hier werken?", "Why do you want to work here?", "VAAH-rom vilt uu heer VER-kuh"), V("zich voorstellen", "to introduce oneself", "zikh VOHR-stel-luh"), V("Ik kijk uit naar …", "I look forward to …", "ik KEIK OWT naahr")]),
    text("De e-mail", "The e-mail", [
      L("Onderwerp: Sollicitatie medewerker klantenservice", "Subject: Application customer service employee"), L("Beste heer, mevrouw,", "Dear Sir or Madam,"),
      L("Met veel interesse heb ik uw vacature gelezen. Graag solliciteer ik naar deze functie.", "I read your job ad with great interest. I would like to apply for this position."),
      L("Ik spreek Engels als moedertaal en mijn Nederlands wordt elke week beter. Ik ben vriendelijk en geduldig, en ik fiets elke dag!", "I'm a native English speaker and my Dutch gets better every week. I'm friendly and patient, and I cycle every day!"),
      L("In de bijlage vindt u mijn cv. Ik ben beschikbaar vanaf 1 februari.", "Please find my CV attached. I'm available from February 1."),
      L("Ik kijk uit naar uw reactie.", "I look forward to your reply."), L("Met vriendelijke groet, Taylor Brooks", "Kind regards, Taylor Brooks")]),
    text("In het gesprek", "In the interview", [
      L("Fijn dat u er bent. Wilt u zich eerst even voorstellen?", "Glad you're here. Would you first introduce yourself?", "Sanne de Wit"),
      L("Natuurlijk. Ik ben Taylor, ik kom uit de Verenigde Staten en ik woon twee jaar in Utrecht.", "Of course. I'm Taylor, I'm from the United States and I've lived in Utrecht for two years.", "Taylor"),
      L("Waarom wilt u bij ons werken?", "Why do you want to work for us?", "Sanne de Wit"),
      L("Ik help graag mensen en ik vind fietsen geweldig. En ik wil meer Nederlands spreken.", "I like helping people and I love bikes. And I want to speak more Dutch.", "Taylor"),
      L("Wat zijn uw sterke punten?", "What are your strengths?", "Sanne de Wit"),
      L("Ik ben geduldig en ik los graag problemen op.", "I'm patient and I like solving problems.", "Taylor"),
      L("Heeft u zelf nog vragen?", "Do you have any questions yourself?", "Sanne de Wit"),
      L("Ja: hoe ziet een normale werkdag eruit?", "Yes: what does a normal workday look like?", "Taylor")],
      "Sanne de Wit and the company are made up."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor stuurt het cv in de bijlage.", True, "Taylor sends the CV as an attachment.", "Ja.", "Yes."),
      TF("Taylor kan meteen beginnen.", False, "Taylor can start right away.", "Nee, vanaf 1 februari.", "No, from February 1."),
      TF("Taylor wil meer Nederlands spreken.", True, "Taylor wants to speak more Dutch.", "Ja.", "Yes."),
      TF("Taylor heeft geen vragen.", False, "Taylor has no questions.", "Nee, Taylor vraagt naar een normale werkdag.", "No.")]),
    choice("Wat is een goed antwoord?", "What's a good answer?", [
      CH("Wilt u zich even voorstellen?", ["Ik ben …, ik kom uit … en ik werk als …", "Nee.", "Wat wilt u weten?"], 0, None, ("Vertel kort wie je bent.", "Say who you are.")),
      CH("Waarom wilt u hier werken?", ["Omdat ik graag mensen help.", "Ik weet het niet.", "Voor het geld."], 0, None, ("Positief en concreet.", "Positive.")),
      CH("Wanneer kunt u beginnen?", ["Vanaf 1 februari.", "Om negen uur.", "Gisteren."], 0, None, ("Een datum.", "A date.")),
      CH("Hoe begin je een formele mail aan iemand die je niet kent?", ["Beste heer, mevrouw,", "Hoi!", "Hé jij,"], 0, None, ("Formeel (11.10).", "Formal."))]),
    order([(["graag", "solliciteer", "ik", "naar", "deze", "functie"], "Graag solliciteer ik naar deze functie.", "I'd like to apply for this position."),
           (["in", "de", "bijlage", "vindt", "u", "mijn", "cv"], "In de bijlage vindt u mijn cv.", "Please find my CV attached.")]),
    review([
      CH("Ik ___ uw vacature gelezen. (11.11)", ["heb", "ben"], 0, None, ("lezen → hebben.", "heb.")),
      CH("Ik woon ___ twee jaar in Utrecht. (11.1)", ["al", "sinds", "geleden"], 0, None, ("al.", "al.")),
      CH("Wilt u zich ___ voorstellen? (13.2)", ["even", "zich", "maar geen"], 0, None, ("even = just for a moment.", "even.")),
      CH("Ik solliciteer, omdat ik graag mensen ___. (13.8)", ["help", "helpt"], 0, None, ("ik help, aan het eind.", "help.")),
      CH("Beste heer, mevrouw = … (11.10)", ["Dear Sir or Madam", "Hi there", "Good luck"], 0, None, ("Formeel.", "Formal."))]),
    say([("Introduce yourself in a job interview.", "Ik ben …, ik kom uit … en ik woon … jaar in Nederland."), ("Say why you want to work there.", "Ik wil hier werken, omdat …"), ("Ask what a normal workday looks like.", "Hoe ziet een normale werkdag eruit?")]),
  ])

# ---------------------------------------------------------------- 14.4
lessons["t14-04"] = dict(number="14.4", nl="Ik heb het gevonden!", en="Irregular past participles",
  goals=["Learn the most common irregular participles", "See the vowel patterns: i–o (drinken–gedronken), ij–e (schrijven–geschreven)", "Use them with hebben or zijn"],
  sections=[
    info("Onregelmatige voltooide deelwoorden", "Irregular past participles", tableNl=True, table=[
      ["patroon", "werkwoord", "voltooid deelwoord"], ["i → o", "drinken · vinden · beginnen", "gedronken · gevonden · begonnen (zijn)"], ["ij → e", "schrijven · blijven · krijgen", "geschreven · gebleven (zijn) · gekregen"],
      ["ie → o", "bieden · verliezen", "geboden · verloren"], ["e → o", "spreken · nemen · helpen", "gesproken · genomen · geholpen"], ["e/ee → e", "lezen · geven · eten", "gelezen · gegeven · gegeten"],
      ["-acht", "denken · brengen · kopen · zoeken", "gedacht · gebracht · gekocht · gezocht"], ["helemaal anders", "zijn · hebben · gaan · zien · doen", "geweest · gehad · gegaan · gezien · gedaan"]], paragraphs=[
      "Regular verbs get ge-…-t/-d (11.11). Many everyday verbs are irregular — they usually end in -en and often change the vowel.",
      "There are patterns, but you mostly just learn them. Tip: learn three forms together: drinken – dronk – gedronken (the middle one is the simple past, Thema 15).",
      "Verbs that start with be-, ge-, ver-, ont-, her- get NO extra ge-: beginnen → begonnen, verliezen → verloren, ontvangen → ontvangen.",
      "hebben or zijn? Same rule as 13.5: movement to a place and change → zijn (Ik ben begonnen, Ik ben gebleven)."],
      examples=[("Ik heb een nieuwe baan gevonden!", "I've found a new job!"), ("Ze heeft een brief geschreven.", "She wrote a letter."), ("De vergadering is om negen uur begonnen.", "The meeting started at nine.")]),
    text("Goed nieuws", "Good news", [
      L("Raad eens: ik heb een baan gevonden!", "Guess what: I've found a job!", "Taylor"),
      L("Echt? Gefeliciteerd! Hoe is het gegaan?", "Really? Congratulations! How did it go?", "Romy"),
      L("Ik heb vorige week een brief geschreven en gisteren hebben ze me gebeld.", "I wrote a letter last week and yesterday they called me.", "Taylor"),
      L("En het gesprek?", "And the interview?", "Romy"),
      L("Ik heb met twee mensen gesproken. Ze hebben veel vragen gesteld, maar het ging goed.", "I spoke with two people. They asked lots of questions, but it went well.", "Taylor"),
      L("Heb je het contract al gekregen?", "Have you received the contract yet?", "Romy"),
      L("Ja! Ik heb het vanochtend gelezen en meteen getekend.", "Yes! I read it this morning and signed it right away.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft een baan gevonden.", True, "Taylor found a job.", "Ja.", "Yes."),
      TF("Taylor heeft met drie mensen gesproken.", False, "Taylor spoke with three people.", "Nee, met twee.", "No, two."),
      TF("Taylor heeft het contract nog niet gelezen.", False, "Taylor hasn't read the contract yet.", "Nee, vanochtend gelezen en getekend.", "No, read and signed.")]),
    conj([("Ik heb een baan ___. (vinden)", "vinden", "gevonden", "I found a job.", "vinden → gevonden", "i → o"),
          ("Ze heeft een mail ___. (schrijven)", "schrijven", "geschreven", "She wrote an e-mail.", "schrijven → geschreven", "ij → e"),
          ("We hebben Nederlands ___. (spreken)", "spreken", "gesproken", "We spoke Dutch.", "spreken → gesproken", "e → o"),
          ("Heb je het contract ___? (krijgen)", "krijgen", "gekregen", "Did you get the contract?", "krijgen → gekregen", "ij → e"),
          ("Ik heb aan jou ___. (denken)", "denken", "gedacht", "I thought of you.", "denken → gedacht", "-acht"),
          ("De les is al ___. (beginnen)", "beginnen", "begonnen", "The class has already started.", "be- → geen ge-", "No ge- after be-."),
          ("Wat heb je ___? (kopen)", "kopen", "gekocht", "What did you buy?", "kopen → gekocht", "-acht/-ocht"),
          ("Ik heb hem gisteren ___. (zien)", "zien", "gezien", "I saw him yesterday.", "zien → gezien", "zien → gezien")], title="Het voltooid deelwoord", en="The past participle"),
    choice("Welke vorm is goed?", "Which form is right?", [
      CH("Ik heb koffie …", ["gedronken", "gedrinkt", "gedronkt"], 0, None, ("drinken → gedronken.", "gedronken.")),
      CH("Ik heb mijn sleutel …", ["verloren", "geverloren", "verliesd"], 0, None, ("ver- → geen ge-.", "No ge-.")),
      CH("Wie heeft dat …?", ["gedaan", "gedoed", "gedoen"], 0, None, ("doen → gedaan.", "gedaan.")),
      CH("We hebben een cadeau …", ["gebracht", "gebrengd", "gebrocht"], 0, None, ("brengen → gebracht.", "gebracht.")),
      CH("Ik heb het boek …", ["gelezen", "geleest", "gelazen"], 0, None, ("lezen → gelezen.", "gelezen."))]),
    review([
      CH("Ik ___ naar het gesprek gefietst. (13.5)", ["ben", "heb"], 0, None, ("Naar een plaats → zijn.", "ben.")),
      CH("Ik heb gewerkt / Ik heb ge___ (11.11: wonen)", ["woond", "woont", "woonde"], 0, "gewoond", ("'t kofschip: n → -d.", "-d.")),
      CH("Ik heb je gisteren ___. (11.3: opbellen)", ["opgebeld", "geopbeld", "opgebelt"], 0, None, ("op + ge + beld.", "ge goes after op.")),
      CH("Gefeliciteerd! zeg je bij … (12.9)", ["goed nieuws", "slecht nieuws"], 0, None, ("Felicitatie.", "Good news.")),
      CH("Het ging goed, ___ het was spannend. (3.8)", ["maar", "want", "omdat"], 0, None, ("Tegenstelling → maar.", "but."))]),
    say([("Say you found a job.", "Ik heb een baan gevonden!"), ("Say you wrote an e-mail.", "Ik heb een e-mail geschreven."), ("Say what you ate and drank this morning.", "Vanochtend heb ik … gegeten en … gedronken.")]),
  ])

# ---------------------------------------------------------------- 14.5
lessons["t14-05"] = dict(number="14.5", nl="Mijn eerste werkdag", en="At work: colleagues, schedule, breaks and meetings",
  goals=["Understand a work schedule (rooster) and break times", "Talk with colleagues: small talk, asking for help", "Know Dutch work habits: lunch at your desk, direct feedback, overleg"],
  sections=[
    vocab([V("de collega", "the colleague", "duh ko-LAY-khah"), V("het rooster", "the schedule · roster", "ut ROH-stur"), V("de dienst", "the shift", "duh DEENST"),
           V("de pauze", "the break", "duh POW-zuh"), V("het overleg", "the meeting · consultation", "ut OH-vur-lekh"), V("de vergadering", "the (formal) meeting", "duh vur-KHAAH-duh-ring"),
           V("de leidinggevende", "the manager", "duh LEY-ding-khuh-vun-duh"), V("inwerken", "to train in (a new colleague)", "IN-ver-kuh"), V("de kantine", "the canteen", "duh kahn-TEE-nuh"),
           V("de broodjes", "the sandwiches · rolls", "duh BROHT-yus"), V("Kun je me even helpen?", "Can you help me for a moment?", "kuhn yuh muh AY-vuh HEL-puh"), V("ruilen", "to swap", "ROW-luh")]),
    text("Eerste dag bij Fietsplaats", "First day at Fietsplaats", [
      L("Welkom! Ik ben Jeroen, ik werk je in. Hier is je rooster voor deze week.", "Welcome! I'm Jeroen, I'll train you in. Here's your schedule for this week.", "Jeroen"),
      L("Dank je. Maandag begin ik om half negen?", "Thanks. On Monday I start at half past eight?", "Taylor"),
      L("Ja. Om tien uur is er overleg met het hele team, een kwartiertje. Om half één lunchen we in de kantine.", "Yes. At ten there's a short meeting with the whole team, fifteen minutes. At half past twelve we have lunch in the canteen.", "Jeroen"),
      L("Moet ik zelf lunch meenemen?", "Do I have to bring my own lunch?", "Taylor"),
      L("De meeste mensen nemen broodjes mee. Er is ook soep. Wil je koffie?", "Most people bring sandwiches. There's soup too. Would you like coffee?", "Jeroen"),
      L("Graag! En als ik iets niet weet?", "Yes please! And if I don't know something?", "Taylor"),
      L("Vraag het gewoon. Hier zeggen we het eerlijk, ook als iets niet goed gaat. Dat is niet onbeleefd bedoeld.", "Just ask. Here we say it honestly, even when something isn't going well. It's not meant rudely.", "Jeroen")]),
    info("Werken in Nederland", "Working in the Netherlands", paragraphs=[
      "Lunch is often short and simple: a sandwich (broodje) in the canteen, around 12:00–13:00. The big warm meal is dinner at home.",
      "Dutch colleagues are often direct: they give feedback openly and expect you to say what you think in an overleg. That's usually meant to help, not to be rude.",
      "Hierarchy is quite flat: you often say je and use first names, also with your manager — follow what others do.",
      "Times in a rooster are 24-hour: 08:30–17:00 = 8:30 a.m. – 5 p.m."],
      examples=[("Hoe laat begint mijn dienst?", "What time does my shift start?"), ("Kun je me even helpen?", "Can you help me for a moment?"), ("Mag ik volgende week met jou ruilen?", "Can I swap with you next week?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Jeroen werkt Taylor in.", True, "Jeroen trains Taylor in.", "Ja.", "Yes."),
      TF("Het overleg duurt een uur.", False, "The meeting lasts an hour.", "Nee, een kwartiertje.", "No, 15 minutes."),
      TF("Ze lunchen om 12:30.", True, "They have lunch at 12:30.", "Ja, om half één.", "Yes."),
      TF("Er is een warme maaltijd met vlees en aardappels.", False, "There's a hot meal with meat and potatoes.", "Nee, broodjes en soep.", "No, sandwiches and soup."),
      TF("Jeroen zegt: vraag het gewoon als je iets niet weet.", True, "Jeroen says: just ask if you don't know something.", "Ja.", "Yes.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("Je weet niet hoe het systeem werkt.", ["Kun je me even helpen?", "Ik ga naar huis.", "Gefeliciteerd!"], 0, None, ("Hulp vragen.", "Ask for help.")),
      CH("Je wilt je dienst van zaterdag met een collega wisselen.", ["Mag ik zaterdag met jou ruilen?", "Mag ik zaterdag vrij?", "Ik werk niet."], 0, None, ("ruilen = swap.", "swap.")),
      CH("Je collega zegt: 'Dit is niet goed, doe het anders.' Dat is …", ["normaal, direct", "heel boos", "een grap"], 0, None, ("Direct is normaal.", "Direct is normal.")),
      CH("Rooster: 13:00–21:30. Hoe laat stop je?", ["9:30 p.m.", "9:30 a.m.", "1:30 p.m."], 0, None, ("21:30 = half tien 's avonds.", "9:30 p.m."))]),
    order([(["hoe", "laat", "begint", "mijn", "dienst"], "Hoe laat begint mijn dienst?", "What time does my shift start?"),
           (["kun", "je", "me", "even", "helpen"], "Kun je me even helpen?", "Can you help me for a moment?")]),
    review([
      CH("Maandag ___ ik om half negen. (11.2)", ["begin", "ik begin"], 0, None, ("Werkwoord op plaats 2.", "Verb second.")),
      CH("Half één = … (6.15)", ["12:30", "1:30", "0:30 a.m."], 0, None, ("Een half uur voor één.", "12:30.")),
      CH("Ik neem broodjes ___. (11.3)", ["mee", "op", "aan"], 0, None, ("meenemen.", "mee.")),
      CH("Een kwartier = … (6.12)", ["15 minuten", "4 minuten", "45 minuten"], 0, None, ("kwart = een vierde uur.", "15 min.")),
      CH("Wil je koffie? — ___! (2.11)", ["Graag", "Gefeliciteerd", "Beterschap"], 0, None, ("Graag = yes please.", "Yes please."))]),
    say([("Ask what time your shift starts.", "Hoe laat begint mijn dienst?"), ("Ask a colleague for help.", "Kun je me even helpen?"), ("Ask to swap shifts.", "Mag ik met jou ruilen?")]),
  ])

# ---------------------------------------------------------------- 14.6
lessons["t14-06"] = dict(number="14.6", nl="En, maar, want, of, dus", en="Linking words with normal word order — and dus",
  goals=["Join two main clauses with en, maar, want, of (normal word order)", "Use dus (so): it takes inversion!", "Choose between want and omdat (13.8)"],
  sections=[
    info("Nevenschikkende voegwoorden", "Coordinating conjunctions", tableNl=True, table=[
      ["woord", "betekenis", "voorbeeld"], ["en", "and", "Ik werk parttime en ik studeer."], ["maar", "but", "Het werk is leuk, maar het salaris is laag."],
      ["want", "because", "Ik neem de fiets, want de bus is te laat."], ["of", "or", "Werk je vandaag thuis of ga je naar kantoor?"], ["dus", "so", "Ik ben ziek, dus ik blijf thuis. (of: dus blijf ik thuis)"]], paragraphs=[
      "After en, maar, want and of nothing changes: the second clause keeps normal order (subject – verb). They don't count as place 1.",
      "dus is different: it can count as place 1, so the verb comes right after it: …, dus blijf ik thuis. In speech you also hear …, dus ik blijf thuis. Both are understood; in writing use inversion.",
      "want vs omdat (13.8): same meaning, different order. want + normal order; omdat + verb at the end. You can't start a sentence with want.",
      "Same subject twice with en? You can leave it out: Ik werk en (ik) studeer."],
      examples=[("Ik wil solliciteren, maar mijn Nederlands is nog niet zo goed.", "I want to apply, but my Dutch isn't that good yet."), ("Het regent, dus ik neem de trein.", "It's raining, so I'm taking the train."), ("Wil je koffie of thee?", "Do you want coffee or tea?")]),
    text("Een appje aan Jeroen", "A text to Jeroen", [
      L("Hoi Jeroen, ik kom vandaag wat later, want mijn trein heeft vertraging.", "Hi Jeroen, I'll be a bit later today, because my train is delayed."),
      L("Ik ben er om tien uur, dus ik mis het overleg.", "I'll be there at ten, so I'll miss the meeting."),
      L("Kun jij aantekeningen maken, of zal ik het verslag lezen?", "Can you take notes, or shall I read the minutes?"),
      L("Sorry! Ik neem koffie mee voor het team en ik werk vanavond een half uurtje langer.", "Sorry! I'll bring coffee for the team and I'll work half an hour longer tonight."),
      L("Groetjes, Taylor", "Cheers, Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor komt later, want de trein heeft vertraging.", True, "Taylor is late because the train is delayed.", "Ja.", "Yes."),
      TF("Taylor is op tijd voor het overleg.", False, "Taylor is on time for the meeting.", "Nee, Taylor mist het overleg.", "No, misses it."),
      TF("Taylor werkt vanavond langer.", True, "Taylor works longer tonight.", "Ja, een half uurtje.", "Yes.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("Ik heb honger, ___ ik eet een broodje.", ["dus", "of", "maar"], 0, None, ("Gevolg → dus.", "Result → so.")),
      CH("Het werk is zwaar, ___ ik vind het leuk.", ["maar", "dus", "want"], 0, None, ("Tegenstelling → maar.", "Contrast → but.")),
      CH("Wil je vandaag ___ morgen werken?", ["of", "en", "want"], 0, None, ("Keuze → of.", "Choice → or.")),
      CH("Ik blijf thuis, ___ ik ben ziek.", ["want", "dus", "of"], 0, None, ("Reden → want.", "Reason → because.")),
      CH("Ik spreek Engels ___ een beetje Nederlands.", ["en", "maar", "dus"], 0, None, ("Toevoegen → en.", "and."))]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik ben moe, want ik heb slecht geslapen.", "Ik ben moe, want ik slecht heb geslapen."], 0, None, ("Na want: gewone volgorde.", "Normal order after want.")),
      CH(None, ["Het regent, dus neem ik de bus.", "Het regent, dus de bus neem ik."], 0, None, ("Na dus: werkwoord, dan onderwerp.", "Verb after dus.")),
      CH(None, ["Ik werk thuis, omdat het rustiger is.", "Ik werk thuis, omdat het is rustiger."], 0, None, ("Na omdat: werkwoord aan het eind.", "Verb at the end after omdat.")),
      CH(None, ["Ik kom niet, maar ik bel je morgen.", "Ik kom niet, maar bel ik je morgen."], 0, None, ("Na maar: gewone volgorde.", "Normal order after maar."))]),
    order([(["ik", "wil", "solliciteren", "maar", "ik", "heb", "geen", "cv"], "Ik wil solliciteren maar ik heb geen cv.", "I want to apply but I don't have a CV."),
           (["het", "regent", "dus", "ik", "neem", "de", "trein"], ["Het regent dus ik neem de trein.", "Het regent dus neem ik de trein."], "It's raining so I'm taking the train.")]),
    review([
      CH("Mijn trein ___ vertraging. (7.11)", ["heeft", "is", "doet"], 0, None, ("vertraging hebben.", "heeft.")),
      CH("Ik kom later, omdat de trein vertraging ___. (13.8)", ["heeft", "is"], 0, None, ("heeft aan het eind.", "heeft at the end.")),
      CH("Ik neem koffie ___ voor het team. (11.3)", ["mee", "aan", "op"], 0, None, ("meenemen.", "mee.")),
      CH("Groetjes = … (11.10)", ["informal goodbye in a message", "formal letter opening"], 0, None, ("Informeel.", "Informal.")),
      CH("Een half ___. (diminutive, 12.10: always het)", ["uurtje", "uurje", "uurtjes"], 0, "half an hour (a short one)", ("uur → uurtje.", "uurtje."))]),
    say([("Say you're late because the train is delayed (use want).", "Ik ben te laat, want de trein heeft vertraging."), ("Say it's raining, so you're taking the bus (use dus).", "Het regent, dus ik neem de bus."), ("Ask: Are you working at home or at the office?", "Werk je thuis of op kantoor?")]),
  ])

# ---------------------------------------------------------------- 14.7
lessons["t14-07"] = dict(number="14.7", nl="Mijn loonstrook", en="Your payslip: bruto, netto and holiday pay",
  goals=["Read the main lines of a payslip", "Know what loonheffing and vakantiegeld are", "Know your rights: at least 8% holiday pay and 4× your weekly hours in vacation time"],
  sections=[
    vocab([V("de loonstrook", "the payslip", "duh LOHN-strohk"), V("het brutoloon", "the gross wage", "ut BRUU-toh-lohn"), V("het nettoloon", "the net wage", "ut NET-toh-lohn"),
           V("de loonheffing", "payroll tax (tax + premiums)", "duh LOHN-hef-fing"), V("het vakantiegeld", "holiday pay", "ut vah-KAHN-see-khelt", "also: vakantiebijslag"), V("de pensioenpremie", "the pension contribution", "duh pen-SHOON-pray-mee"),
           V("de uitbetaling", "the payment", "duh OWT-buh-taah-ling"), V("inhouden", "to withhold · deduct", "IN-how-duh"), V("het uurloon", "the hourly wage", "ut UUR-lohn"),
           V("de reiskostenvergoeding", "the travel allowance", "duh REIS-kos-tuh-vur-khoo-ding"), V("de cao", "the collective labor agreement", "duh say-aah-OH"), V("het overwerk", "the overtime", "ut OH-vur-verk")]),
    text("Loonstrook januari", "Payslip January", [
      L("Werknemer: T. Brooks — 32 uur per week", "Employee: T. Brooks — 32 hours a week", "loonstrook"),
      L("Brutoloon: € 2.650,00", "Gross wage: €2,650.00", "loonstrook"),
      L("Pensioenpremie: – € 145,75", "Pension contribution: –€145.75", "loonstrook"),
      L("Loonheffing: – € 402,10", "Payroll tax: –€402.10", "loonstrook"),
      L("Reiskostenvergoeding: + € 48,00", "Travel allowance: +€48.00", "loonstrook"),
      L("Nettoloon: € 2.150,15", "Net wage: €2,150.15", "loonstrook"),
      L("Opgebouwd vakantiegeld (8%): € 212,00 — uitbetaling in mei", "Holiday pay built up (8%): €212.00 — paid out in May", "loonstrook")],
      "Made-up amounts for practice — real tax depends on your situation."),
    info("Wat staat erop?", "What's on it?", paragraphs=[
      "Bruto is what you earn before deductions. The employer withholds loonheffing (income tax + national insurance premiums) and often a pension contribution. What's left — plus allowances like travel costs — is netto, the amount in your bank account.",
      "Vakantiegeld (holiday pay): by law at least 8% of your gross wage. You build it up every month; most employers pay it out once a year, usually in May or June. Your payslip shows how much you've built up.",
      "Vacation time: by law at least 4 times your weekly working hours per year. 32 hours a week → 128 vacation hours (that's 4 weeks off). Many cao's give more. Your employer may not pay out these legal days instead of giving you time off.",
      "A cao (collective labor agreement) is an agreement for a whole sector — it often gives extra pay or days. Ask which cao you fall under.",
      "US comparison: no law there for paid vacation or holiday pay; here both are required."],
      examples=[("Wanneer krijg ik vakantiegeld?", "When do I get holiday pay?"), ("Hoeveel vakantie-uren heb ik?", "How many vacation hours do I have?"), ("Valt mijn baan onder een cao?", "Is my job covered by a cao?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het brutoloon is € 2.650.", True, "The gross wage is €2,650.", "Ja.", "Yes."),
      TF("Taylor krijgt € 2.650 op de bankrekening.", False, "Taylor gets €2,650 in the bank account.", "Nee, netto € 2.150,15.", "No, net €2,150.15."),
      TF("De reiskostenvergoeding komt erbij.", True, "The travel allowance is added.", "Ja: + € 48.", "Yes."),
      TF("Het vakantiegeld wordt elke maand uitbetaald.", False, "Holiday pay is paid out every month.", "Nee, in mei.", "No, in May."),
      TF("Met 32 uur per week heb je minstens 128 vakantie-uren.", True, "With 32 hours a week you have at least 128 vacation hours.", "Ja: 4 × 32 = 128.", "Yes: 4 × 32.")]),
    choice("Wat is het?", "What is it?", [
      CH("Het geld dat echt op je rekening komt:", ["netto", "bruto", "loonheffing"], 0, None, ("netto.", "net.")),
      CH("Belasting en premies die de werkgever inhoudt:", ["loonheffing", "vakantiegeld", "overwerk"], 0, None, ("loonheffing.", "payroll tax.")),
      CH("Minstens 8% extra, meestal in mei of juni:", ["vakantiegeld", "pensioen", "reiskosten"], 0, None, ("vakantiegeld.", "holiday pay.")),
      CH("Je werkt 40 uur per week. Hoeveel wettelijke vakantie-uren?", ["160", "40", "80"], 0, None, ("4 × 40 = 160.", "4 × 40.")),
      CH("Een afspraak voor een hele sector over loon en vrije dagen:", ["de cao", "de loonstrook", "de vacature"], 0, None, ("cao.", "cao."))]),
    review([
      CH("€ 2.150,15 = … (4.10)", ["tweeduizend honderdvijftig euro vijftien", "twee euro vijftien", "tweehonderdvijftien euro"], 0, None, ("2.150,15.", "2,150.15.")),
      CH("Ik krijg ___ vakantiegeld dan vorig jaar. (13.11: veel)", ["meer", "veeler", "meest"], 0, None, ("veel → meer.", "meer.")),
      CH("Ik heb het geld ___. (14.4: krijgen)", ["gekregen", "gekrijgd", "gekregt"], 0, None, ("krijgen → gekregen.", "gekregen.")),
      CH("Het salaris is goed, ___ de reistijd is lang. (14.6)", ["maar", "dus", "of"], 0, None, ("maar.", "but.")),
      CH("Het verplichte eigen risico betaal je aan de … (13.6)", ["zorgverzekeraar", "werkgever", "gemeente"], 0, None, ("zorgverzekeraar.", "insurer."))]),
    say([("Ask when you'll get holiday pay.", "Wanneer krijg ik vakantiegeld?"), ("Ask how many vacation hours you have.", "Hoeveel vakantie-uren heb ik?"), ("Say what your net salary is (make up a number).", "Mijn nettoloon is … euro.")]),
  ])

# ---------------------------------------------------------------- 14.8
lessons["t14-08"] = dict(number="14.8", nl="Als ik tijd heb …", en="als (if/when): another clause with the verb at the end",
  goals=["Use als for 'if' and for 'when(ever)'", "Put the verb at the end after als, like omdat", "Start with Als …, then verb–subject: Als ik tijd heb, kom ik"],
  sections=[
    info("Als + werkwoord aan het eind", "Als + verb at the end", tableNl=True, table=[
      ["", "bijzin", "hoofdzin"], ["als eerst", "Als ik tijd heb,", "kom ik."], ["als achter", "Ik kom,", "als ik tijd heb."], ["twee werkwoorden", "Als ik moet werken,", "kan ik niet komen."]], paragraphs=[
      "als = if (Als het regent, …) and also when/whenever for something that happens often or in the future (Als ik thuiskom, drink ik thee).",
      "Like omdat (13.8), als sends the verb to the END of its clause: als ik tijd HEB.",
      "Starting with the als-clause? It's place 1, so the main verb comes right after the comma: Als ik tijd heb, KOM ik.",
      "Careful: for one moment in the past Dutch uses toen, not als: Toen ik in Nederland aankwam, … (more in Thema 15).",
      "Very common at work: Als je vragen hebt, … · Als je ziek bent, … · Als het druk is, …"],
      examples=[("Als je vragen hebt, kun je me altijd bellen.", "If you have questions, you can always call me."), ("Als het druk is, werk ik over.", "When it's busy, I work overtime."), ("Ik help je, als ik klaar ben.", "I'll help you when I'm done.")]),
    text("Regels voor nieuwe medewerkers", "Rules for new staff", [
      L("Als je ziek bent, bel je vóór half negen je leidinggevende.", "If you're sick, call your manager before 8:30."),
      L("Als je later komt, stuur je een berichtje in de teamapp.", "If you're coming later, send a message in the team app."),
      L("Als je vrij wilt, vraag je het minstens twee weken van tevoren aan.", "If you want time off, request it at least two weeks in advance."),
      L("Als het druk is, kun je overwerken. Overuren worden uitbetaald.", "When it's busy, you can work overtime. Overtime is paid."),
      L("Als je vragen hebt, loop je gewoon even binnen.", "If you have questions, just drop by.")],
      "Made-up rules of a made-up company."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Als je ziek bent, stuur je een appje in de teamapp.", False, "If you're sick, you send a message in the team app.", "Nee, je belt je leidinggevende.", "No, you call your manager."),
      TF("Vrij vragen moet minstens twee weken van tevoren.", True, "Time off must be requested at least two weeks ahead.", "Ja.", "Yes."),
      TF("Overuren worden niet betaald.", False, "Overtime isn't paid.", "Nee, ze worden uitbetaald.", "No, they're paid.")]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Als ik tijd heb, kom ik.", "Als ik heb tijd, ik kom.", "Als ik tijd heb, ik kom."], 0, None, ("als … heb, kom ik.", "Verb end + inversion.")),
      CH(None, ["Ik bel je, als ik klaar ben.", "Ik bel je, als ik ben klaar."], 0, None, ("ben aan het eind.", "ben at the end.")),
      CH(None, ["Als het regent, neem ik de bus.", "Als het regent, ik neem de bus."], 0, None, ("Daarna: werkwoord eerst.", "Verb first.")),
      CH(None, ["Als je wilt, kun je thuiswerken.", "Als je wilt, je kunt thuiswerken."], 0, None, ("kun je.", "kun je.")),
      CH("Gisteren, één keer in het verleden:", ["Toen ik thuiskwam, was ik moe.", "Als ik thuiskwam, was ik moe."], 0, None, ("Eén moment in het verleden → toen.", "Past single moment → toen."))]),
    order([(["als", "ik", "tijd", "heb", "kom", "ik"], "Als ik tijd heb kom ik.", "If I have time, I'll come."),
           (["als", "je", "vragen", "hebt", "kun", "je", "me", "bellen"], "Als je vragen hebt kun je me bellen.", "If you have questions, you can call me."),
           (["ik", "help", "je", "als", "ik", "klaar", "ben"], "Ik help je als ik klaar ben.", "I'll help you when I'm done.")]),
    review([
      CH("Ik blijf thuis, omdat ik ziek ___. (13.8)", ["ben", "is", "zijn"], 0, None, ("ben aan het eind.", "ben.")),
      CH("Omdat het regent, ___ ik de bus. (13.8)", ["neem", "ik neem"], 0, None, ("Na de bijzin: werkwoord.", "Verb first.")),
      CH("Ik vraag vrij ___. (11.3: aanvragen)", ["aan", "op", "mee"], 0, None, ("aanvragen.", "aan.")),
      CH("Het is druk, ___ ik werk over. (14.6)", ["dus", "of", "maar"], 0, None, ("Gevolg → dus.", "so.")),
      CH("Je bent ziek. Je ___ het je leidinggevende laten weten. (11.5)", ["moet", "mag niet", "hoeft niet"], 0, None, ("moeten.", "moeten."))]),
    say([("Say: If I have time, I'll come.", "Als ik tijd heb, kom ik."), ("Say: If it rains, I take the train.", "Als het regent, neem ik de trein."), ("Tell a new colleague they can call you if they have questions.", "Als je vragen hebt, kun je me bellen.")]),
  ])

# ---------------------------------------------------------------- 14.9
lessons["t14-09"] = dict(number="14.9", nl="Vrij vragen", en="Time off: vacation and leave",
  goals=["Ask for vacation days politely", "Know the main kinds of leave: vakantie, bijzonder verlof, ouderschapsverlof", "Know the basics of paid parental leave"],
  sections=[
    vocab([V("vrij vragen", "to ask for time off", "VREI vraah-khuh"), V("het verlof", "the leave", "ut vur-LOF"), V("de vakantiedag", "the vacation day", "duh vah-KAHN-see-dahkh"),
           V("opnemen", "to take (leave)", "OP-nay-muh"), V("goedkeuren", "to approve", "KHOOT-keu-ruh"), V("het ouderschapsverlof", "parental leave", "ut OW-dur-skhahps-vur-lof"),
           V("het bijzonder verlof", "special leave (wedding, funeral …)", "ut bee-ZON-dur vur-LOF"), V("de feestdag", "the public holiday", "duh FAYST-dahkh"), V("de uitkering", "the benefit (payment)", "duh OWT-kay-ring"),
           V("het UWV", "employee insurance agency", "ut uu-way-VAY"), V("de vervanger", "the replacement · cover", "duh vur-VAHNG-ur"), V("tot en met", "up to and including", "tot en MET")]),
    text("Een mailtje aan de leidinggevende", "An e-mail to the manager", [
      L("Hoi Sanne,", "Hi Sanne,"),
      L("Mag ik van maandag 3 tot en met vrijdag 14 mei vrij? Mijn ouders komen uit Tennessee en we willen samen door Nederland reizen.", "May I have time off from Monday May 3 through Friday May 14? My parents are coming from Tennessee and we want to travel around the Netherlands together."),
      L("Dat zijn tien vakantiedagen. Jeroen kan mijn klanten overnemen, dat heb ik al met hem besproken.", "That's ten vacation days. Jeroen can take over my customers, I've already discussed it with him."),
      L("Laat je me weten of het goed is?", "Will you let me know if that's okay?"),
      L("Groetjes, Taylor", "Cheers, Taylor")]),
    info("Soorten verlof", "Kinds of leave", paragraphs=[
      "Vakantie: legally at least 4 × your weekly hours per year (14.7). You ask for it in advance; your employer may only say no for an important business reason.",
      "Public holidays (feestdagen) like Koningsdag or Tweede Kerstdag: whether you're free and paid depends on your contract or cao — there's no general law that gives everyone the day off.",
      "Bijzonder verlof (special leave) for a wedding, a funeral or a doctor's visit: depends on your cao or contract.",
      "Ouderschapsverlof (parental leave): each parent can take 26 times their weekly hours. 9 of those weeks are paid if you take them in the child's first year: you get a benefit from UWV of 70% of your daily wage (up to a maximum). Your employer may not refuse parental leave — you discuss together how to take it.",
      "Sick? That's not leave — you call in sick (13.9)."],
      examples=[("Mag ik volgende week vrijdag vrij?", "May I have next Friday off?"), ("Ik wil twee weken vakantie opnemen.", "I'd like to take two weeks of vacation."), ("Wie is mijn vervanger?", "Who's covering for me?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor wil in mei vrij.", True, "Taylor wants time off in May.", "Ja, 3 tot en met 14 mei.", "Yes."),
      TF("Taylor gaat naar Tennessee.", False, "Taylor is going to Tennessee.", "Nee, de ouders komen naar Nederland.", "No, the parents come here."),
      TF("Jeroen neemt de klanten over.", True, "Jeroen takes over the customers.", "Ja, dat is al besproken.", "Yes."),
      TF("Betaald ouderschapsverlof is 26 weken.", False, "Paid parental leave is 26 weeks.", "Nee: 26 weken verlof, waarvan 9 weken betaald.", "No: 9 of 26 are paid."),
      TF("Bij betaald ouderschapsverlof krijg je 70% van je dagloon van het UWV.", True, "During paid parental leave you get 70% of your daily wage from UWV.", "Ja (tot een maximum).", "Yes.")]),
    choice("Welk verlof?", "Which leave?", [
      CH("Je zus gaat trouwen.", ["bijzonder verlof (volgens je cao)", "ouderschapsverlof", "ziekmelden"], 0, None, ("Bruiloft → bijzonder verlof.", "Wedding → special leave.")),
      CH("Je hebt koorts.", ["je ziek melden", "vakantie opnemen", "bijzonder verlof"], 0, None, ("Ziek is geen verlof (13.9).", "Call in sick.")),
      CH("Je baby is drie maanden oud en je wilt meer thuis zijn.", ["ouderschapsverlof", "vakantie", "overwerk"], 0, None, ("ouderschapsverlof.", "parental leave.")),
      CH("Je gaat twee weken naar Spanje.", ["vakantiedagen opnemen", "ouderschapsverlof", "ziekmelden"], 0, None, ("vakantie.", "vacation.")),
      CH("Wie betaalt de uitkering bij betaald ouderschapsverlof?", ["het UWV", "de gemeente", "de zorgverzekeraar"], 0, None, ("UWV.", "UWV."))]),
    review([
      CH("3 tot en met 14 mei = … (2.4)", ["May 3 through 14", "May 3 to 13", "March 14"], 0, None, ("tot en met = including.", "through.")),
      CH("Dat heb ik al met hem ___. (14.4: bespreken)", ["besproken", "gebesproken", "bespreekt"], 0, None, ("be- → geen ge-; e → o.", "besproken.")),
      CH("Mag ik vrij, ___ mijn ouders komen? (13.8)", ["omdat", "want ik"], 0, None, ("omdat + bijzin.", "omdat.")),
      CH("Als ik vrij ben, ___ ik naar het strand. (14.8)", ["ga", "ik ga"], 0, None, ("Na als-bijzin: werkwoord.", "Verb first.")),
      CH("Laat je me weten ___ het goed is? (yes/no inside a sentence)", ["of", "als", "dat"], 0, "whether", ("of = whether (meer in 16.5).", "of = whether."))]),
    say([("Ask if you can have next Friday off.", "Mag ik volgende week vrijdag vrij?"), ("Say you want to take two weeks of vacation.", "Ik wil twee weken vakantie opnemen."), ("Say who will take over your work.", "… neemt mijn werk over.")]),
  ])

# ---------------------------------------------------------------- 14.10
lessons["t14-10"] = dict(number="14.10", nl="Gelijke behandeling", en="Discrimination at work: your rights and where to go",
  goals=["Know that employers may not treat people unequally because of origin, religion, gender, age and more", "Know the steps: talk to your employer, get advice, report it", "Know the words to describe what happened"],
  sections=[
    vocab([V("discriminatie", "discrimination", "dis-kree-mee-NAAH-see"), V("gelijke behandeling", "equal treatment", "khuh-LEI-kuh buh-HAHN-duh-ling"), V("ongelijk behandeld worden", "to be treated unequally", "ON-khuh-leik buh-HAHN-dult vor-duh"),
           V("de afkomst", "the origin · background", "duh AHF-komst"), V("het geloof", "the religion · faith", "ut khuh-LOHF"), V("de leeftijd", "the age", "duh LAYF-teit"),
           V("het geslacht", "the gender · sex", "ut khuh-SLAHKHT"), V("melden", "to report", "MEL-duh"), V("de klacht", "the complaint", "duh KLAHKHT"),
           V("de vertrouwenspersoon", "the confidential adviser", "duh vur-TROW-uns-per-sohn"), V("de ondernemingsraad (OR)", "the works council", "duh on-dur-NAY-mings-raaht"), V("het bewijs", "the evidence · proof", "ut buh-VEIS")]),
    info("Wat zegt de wet?", "What does the law say?", paragraphs=[
      "In the Netherlands it's against the law to treat people unequally at work or when they apply because of things like origin, skin color, religion, gender, sexual orientation, age, disability, nationality or working part-time. The Grondwet (constitution, article 1) says everyone must be treated equally in equal cases.",
      "What can you do? 1) First talk to your employer — maybe there's an internal complaints procedure or a vertrouwenspersoon (confidential adviser). The works council (OR) can also help. 2) Get advice: Discriminatie.nl (the local anti-discrimination offices, phone 0800-0880), the Juridisch Loket or a union. 3) File a complaint with the College voor de Rechten van de Mens (Netherlands Institute for Human Rights). Its judgment isn't legally binding, but employers usually follow it. You can also go to court.",
      "Write down what happened: date, time, who, what was said. Keep e-mails. That helps as evidence.",
      "Remember (14.2): you don't have to put your age, religion or nationality on your cv, and an employer may not ask about pregnancy in a job interview."],
      examples=[("Ik voel me ongelijk behandeld.", "I feel I've been treated unequally."), ("Ik wil dit melden.", "I want to report this."), ("Wanneer is het gebeurd?", "When did it happen?")]),
    text("Een gesprek met de vertrouwenspersoon", "A talk with the confidential adviser", [
      L("Fijn dat je bent gekomen. Wat is er gebeurd?", "Glad you came. What happened?", "vertrouwenspersoon"),
      L("Ik heb drie keer naar een hogere functie gesolliciteerd. Elke keer zei mijn leidinggevende: 'Jouw Nederlands is niet goed genoeg.'", "I applied three times for a higher position. Each time my manager said: 'Your Dutch isn't good enough.'", "Ayoub"),
      L("Is Nederlands belangrijk voor die functie?", "Is Dutch important for that job?", "vertrouwenspersoon"),
      L("Nee, alle vergaderingen zijn in het Engels. En een collega met hetzelfde Nederlands kreeg de baan wel.", "No, all meetings are in English. And a colleague with the same level of Dutch did get the job.", "Ayoub"),
      L("Heb je het opgeschreven? Data, wat er gezegd is?", "Have you written it down? Dates, what was said?", "vertrouwenspersoon"),
      L("Ja, en ik heb de e-mails bewaard.", "Yes, and I've kept the e-mails.", "Ayoub"),
      L("Goed. Eerst gaan we samen met je leidinggevende praten. Helpt dat niet, dan kun je advies vragen bij Discriminatie.nl of een klacht indienen bij het College voor de Rechten van de Mens.", "Good. First we'll talk with your manager together. If that doesn't help, you can get advice from Discriminatie.nl or file a complaint with the Netherlands Institute for Human Rights.", "vertrouwenspersoon")],
      "A made-up situation."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Ayoub heeft één keer gesolliciteerd.", False, "Ayoub applied once.", "Nee, drie keer.", "No, three times."),
      TF("De vergaderingen zijn in het Nederlands.", False, "The meetings are in Dutch.", "Nee, in het Engels.", "No, English."),
      TF("Ayoub heeft de e-mails bewaard.", True, "Ayoub kept the e-mails.", "Ja.", "Yes."),
      TF("De eerste stap is een gesprek met de leidinggevende.", True, "The first step is a talk with the manager.", "Ja, samen met de vertrouwenspersoon.", "Yes."),
      TF("Het oordeel van het College is juridisch bindend.", False, "The Institute's judgment is legally binding.", "Nee, maar werkgevers volgen het meestal.", "No, but usually followed.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Mag een werkgever je afwijzen omdat je moslim of joods bent?", ["Nee", "Ja"], 0, None, ("Geloof is een discriminatiegrond.", "Religion is protected.")),
      CH("Mag een werkgever in een sollicitatiegesprek vragen of je zwanger bent?", ["Nee", "Ja"], 0, None, ("Dat mag niet.", "Not allowed.")),
      CH("Waar kun je gratis advies krijgen over discriminatie?", ["Discriminatie.nl (0800-0880)", "de apotheek", "de KvK"], 0, None, ("Antidiscriminatiebureaus.", "Anti-discrimination offices.")),
      CH("Wat helpt als bewijs?", ["datum, tijd, wat er gezegd is, e-mails", "niets opschrijven", "alleen je gevoel"], 0, None, ("Schrijf alles op.", "Write it down.")),
      CH("Wat is meestal de eerste stap?", ["praten met je werkgever", "meteen naar de rechter", "ontslag nemen"], 0, None, ("Eerst intern proberen.", "Try internally first."))]),
    review([
      CH("Ik heb drie keer ___. (14.4/11.11: solliciteren)", ["gesolliciteerd", "gesolliciteert", "solliciteerd"], 0, None, ("'t kofschip: r → -d.", "-d.")),
      CH("Ik voel ___ ongelijk behandeld. (13.2)", ["me", "zich", "mij zelf"], 0, None, ("ik → me.", "me.")),
      CH("Als het niet helpt, ___ je een klacht indienen. (14.8)", ["kun", "je kunt"], 0, None, ("Na als-bijzin: werkwoord.", "Verb first.")),
      CH("Ik heb de e-mails ___. (bewaren)", ["bewaard", "gebewaard", "bewaart"], 0, None, ("be- → geen ge-.", "No ge-.")),
      CH("Je hoeft je leeftijd niet op je ___ te zetten. (14.2)", ["cv", "loonstrook", "rooster"], 0, None, ("cv.", "CV."))]),
    say([("Say you feel treated unequally.", "Ik voel me ongelijk behandeld."), ("Say you want to report something.", "Ik wil iets melden."), ("Ask where you can get advice.", "Waar kan ik advies krijgen?")]),
  ])

# ---------------------------------------------------------------- 14.11
lessons["t14-11"] = dict(number="14.11", nl="Ik spaar om een fiets te kopen", en="om … te: saying why (purpose)",
  goals=["Use om … te + infinitive for a purpose: in order to", "Put te + infinitive at the end", "Know om … te vs omdat"],
  sections=[
    info("Om … te + infinitief", "Om … te + infinitive", tableNl=True, table=[
      ["hoofdzin", "om", "…", "te + infinitief"], ["Ik spaar", "om", "een fiets", "te kopen."], ["Ik leer Nederlands", "om", "met mijn buren", "te praten."], ["Ze belt", "om", "zich ziek", "te melden."]], paragraphs=[
      "om … te + infinitive = (in order) to. It says WHY or WHAT FOR: Ik leer Nederlands om een baan te vinden.",
      "te + the infinitive go to the END. Separable verbs put te in the middle: om op te staan, om mee te nemen, om aan te vragen.",
      "You only use it when the subject is the same. Different subject? Use omdat or zodat: Ik leer Nederlands, omdat mijn partner Nederlands is.",
      "English often just says 'to' — Dutch needs om … te: I came to help → Ik kwam om te helpen."],
      examples=[("Ik ga naar de bibliotheek om te studeren.", "I'm going to the library to study."), ("Hij werkt over om meer te verdienen.", "He works overtime to earn more."), ("Ik bel om een afspraak te maken.", "I'm calling to make an appointment.")]),
    text("Waarom leer je Nederlands?", "Why are you learning Dutch?", [
      L("Ik leer Nederlands om met mijn schoonfamilie te praten.", "I'm learning Dutch to talk with my in-laws.", "Taylor"),
      L("Ik leer het om een betere baan te vinden.", "I'm learning it to find a better job.", "Ayoub"),
      L("Ik volg de cursus om mijn inburgeringsexamen te halen.", "I'm taking the course to pass my integration exam.", "Priya"),
      L("En ik? Ik leer Nederlands om de ondertitels niet meer te hoeven lezen!", "And me? I'm learning Dutch so I don't have to read the subtitles anymore!", "Melle")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor wil met de schoonfamilie praten.", True, "Taylor wants to talk with the in-laws.", "Ja.", "Yes."),
      TF("Ayoub wil een betere baan.", True, "Ayoub wants a better job.", "Ja.", "Yes."),
      TF("Priya leert Nederlands voor haar werk.", False, "Priya learns Dutch for her job.", "Nee, voor het inburgeringsexamen.", "No, for the exam.")]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik spaar om een auto te kopen.", "Ik spaar om te kopen een auto.", "Ik spaar een auto te kopen."], 0, None, ("om … te kopen aan het eind.", "te + infinitive at the end.")),
      CH(None, ["Ik bel om een afspraak te maken.", "Ik bel voor een afspraak te maken."], 0, None, ("om … te, niet voor … te.", "Not voor … te.")),
      CH(None, ["Ik ga vroeg naar bed om op tijd op te staan.", "Ik ga vroeg naar bed om op tijd te opstaan."], 0, None, ("Scheidbaar: op te staan.", "Separable: op te staan.")),
      CH("Andere persoon in de tweede zin:", ["Ik leer Nederlands, omdat mijn partner Nederlands is.", "Ik leer Nederlands om mijn partner Nederlands te zijn."], 0, None, ("Ander onderwerp → omdat.", "Different subject → omdat."))]),
    conj([("Ik ga naar de winkel om brood te ___. (kopen)", "kopen", "kopen", "I'm going to the shop to buy bread.", "om … te + heel werkwoord", "Infinitive."),
          ("Ik bel om mijn adres door te ___. (doorgeven)", "doorgeven", "geven", "I'm calling to pass on my address.", "door + te + geven", "te in the middle."),
          ("Ze komt om de lamp ___ ___. (ophangen)", "ophangen", "op te hangen", "She's coming to hang up the lamp.", "op + te + hangen", "op te hangen.")]),
    order([(["ik", "spaar", "om", "een", "fiets", "te", "kopen"], "Ik spaar om een fiets te kopen.", "I'm saving to buy a bike."),
           (["ik", "leer", "Nederlands", "om", "met", "mijn", "buren", "te", "praten"], "Ik leer Nederlands om met mijn buren te praten.", "I'm learning Dutch to talk with my neighbors.")]),
    review([
      CH("Ik werk over, ___ het druk is. (14.8: when)", ["als", "om", "of"], 0, None, ("als + bijzin.", "als.")),
      CH("Ik bel om me ziek te ___. (13.9)", ["melden", "meld", "gemeld"], 0, None, ("te + heel werkwoord.", "melden.")),
      CH("Ik spaar, ___ ik wil een fiets kopen. (14.6)", ["want", "omdat", "om"], 0, None, ("want + gewone volgorde.", "want.")),
      CH("Hij wil meer ___. (verdienen)", ["verdienen", "verdient", "verdiend"], 0, None, ("wil + heel werkwoord.", "Infinitive.")),
      CH("Ondertitels = …", ["subtitles", "headlines", "credits"], 0, None, ("onder + titel.", "subtitles."))]),
    say([("Say why you're learning Dutch (om … te).", "Ik leer Nederlands om …"), ("Say you're calling to make an appointment.", "Ik bel om een afspraak te maken."), ("Say you're saving to buy something.", "Ik spaar om … te kopen.")]),
  ])

# ---------------------------------------------------------------- 14.12
lessons["t14-12"] = dict(number="14.12", nl="Voor jezelf beginnen", en="Starting your own business: KvK and zzp",
  goals=["Know what a zzp'er is", "Know that you register a business with the KvK (Chamber of Commerce)", "Talk about your own plans"],
  sections=[
    vocab([V("de zzp'er", "the freelancer (self-employed, no staff)", "duh zet-zet-PAY-ur", "zelfstandige zonder personeel"), V("de ondernemer", "the entrepreneur", "duh on-dur-NAY-mur"), V("het bedrijf", "the company · business", "ut buh-DREIF"),
           V("de KvK", "the Chamber of Commerce", "duh kaah-vay-KAAH", "Kamer van Koophandel"), V("zich inschrijven", "to register", "zikh IN-skhrey-vuh"), V("de klant · de opdrachtgever", "the client", "duh KLAHNT · duh OP-drahkht-khay-vur"),
           V("de btw", "VAT (sales tax)", "duh bay-tay-VAY"), V("de factuur", "the invoice", "duh fahk-TUUR"), V("het uurtarief", "the hourly rate", "ut UUR-taah-reef"),
           V("de administratie", "the bookkeeping", "duh aht-mee-nee-STRAAH-see"), V("het ondernemingsplan", "the business plan", "ut on-dur-NAY-mings-plahn"), V("verzekeren", "to insure", "vur-ZAY-kuh-ruh")]),
    info("Een eigen bedrijf", "Your own business", paragraphs=[
      "Many people in the Netherlands work as a zzp'er: self-employed without staff (freelancer). Taylor is one (14.2).",
      "If you start a business, you must register in the Handelsregister of the KvK (Kamer van Koophandel). You make an appointment and bring your ID; you get a KvK number right away. The Belastingdienst then automatically sends you your btw (VAT) numbers.",
      "As a zzp'er you do it all yourself: your bookkeeping, your hourly rate, sending invoices, btw returns (often every quarter), and insurance. There's no employer paying you when you're sick (13.9) or giving you holiday pay (14.7) — you arrange that yourself.",
      "Good free help: ondernemersplein.nl and the KvK website. Facts and costs change — always check there."],
      examples=[("Ik wil voor mezelf beginnen.", "I want to start my own business."), ("Ik schrijf me in bij de KvK.", "I'm registering with the Chamber of Commerce."), ("Ik stuur de klant een factuur.", "I send the client an invoice.")]),
    text("Een droom", "A dream", [
      L("Ik wil later voor mezelf beginnen.", "Later on I want to start my own business.", "Priya"),
      L("O ja? Wat voor bedrijf?", "Oh really? What kind of business?", "Taylor"),
      L("Een kleine bakkerij met Indiase koekjes en Nederlandse taart.", "A small bakery with Indian cookies and Dutch cake.", "Priya"),
      L("Lekker! Wat moet je daarvoor regelen?", "Yummy! What do you need to arrange for that?", "Taylor"),
      L("Eerst schrijf ik een ondernemingsplan. Dan schrijf ik me in bij de KvK. En ik heb een vergunning en een verzekering nodig.", "First I'll write a business plan. Then I'll register with the KvK. And I need a permit and insurance.", "Priya"),
      L("Jij bent zzp'er, toch? Hoe vind je het?", "You're a freelancer, right? How do you like it?", "Priya"),
      L("Ik ben vrij en dat is fijn. Maar de administratie … daar word ik niet blij van!", "I'm free and that's nice. But the bookkeeping … that doesn't make me happy!", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Priya wil een restaurant beginnen.", False, "Priya wants to start a restaurant.", "Nee, een kleine bakkerij.", "No, a bakery."),
      TF("Priya schrijft eerst een ondernemingsplan.", True, "Priya first writes a business plan.", "Ja.", "Yes."),
      TF("Taylor vindt de administratie leuk.", False, "Taylor likes the bookkeeping.", "Nee, daar wordt Taylor niet blij van.", "No."),
      TF("Een zzp'er krijgt vakantiegeld van een werkgever.", False, "A freelancer gets holiday pay from an employer.", "Nee, een zzp'er heeft geen werkgever.", "No employer.")]),
    choice("Wat past?", "What fits?", [
      CH("Waar schrijf je een nieuw bedrijf in?", ["bij de KvK", "bij de huisarts", "bij het UWV"], 0, None, ("Handelsregister van de KvK.", "KvK.")),
      CH("Een rekening die je naar een klant stuurt:", ["een factuur", "een loonstrook", "een recept"], 0, None, ("factuur = invoice.", "invoice.")),
      CH("Wat je per uur vraagt als zzp'er:", ["je uurtarief", "je minimumloon", "je premie"], 0, None, ("uurtarief.", "hourly rate.")),
      CH("Na je inschrijving bij de KvK krijg je je btw-nummers van …", ["de Belastingdienst", "de gemeente", "de bank"], 0, None, ("Automatisch van de Belastingdienst.", "Tax office."))]),
    review([
      CH("Ik schrijf me in om een bedrijf te ___. (14.11)", ["beginnen", "begin", "begonnen"], 0, None, ("om … te + heel werkwoord.", "Infinitive.")),
      CH("Eerst schrijf ik een plan. ___ schrijf ik me in. (11.2)", ["Dan", "Dus ik", "Want"], 0, None, ("Dan + werkwoord.", "Dan + verb.")),
      CH("Een zzp'er is ziek. Wie betaalt? (13.9)", ["niemand automatisch — zelf regelen", "de werkgever 2 jaar"], 0, None, ("Geen werkgever.", "No employer.")),
      CH("Ik ben vrij, ___ de administratie is saai. (14.6)", ["maar", "dus", "of"], 0, None, ("maar.", "but.")),
      CH("Koekjes en taart zijn … (12.10: meervoud)", ["de koekjes, de taarten", "het koekjes, de taartes"], 0, None, ("Meervoud: altijd de.", "Plural: de."))]),
    say([("Say you want to start your own business later.", "Ik wil later voor mezelf beginnen."), ("Say what kind of business it would be.", "Ik wil een … beginnen."), ("Say you're registering with the KvK.", "Ik schrijf me in bij de KvK.")]),
  ])

# ---------------------------------------------------------------- 14.13
lessons["t14-13"] = dict(number="14.13", nl="Luisteren: het sollicitatiegesprek", en="Listening: a job interview",
  goals=["Follow a longer job interview", "Catch the facts: hours, start date, contract, salary", "Review all of Thema 14"],
  sections=[
    vocab([V("de proeftijd", "the probation period", "duh PROOF-teit"), V("het team", "the team", "ut TEEM"), V("thuiswerken", "to work from home", "TOWS-ver-kuh"),
           V("flexibel", "flexible", "flek-SEE-bul"), V("de reistijd", "the commute time", "duh REIS-teit"), V("het aanbod", "the offer", "ut AAHN-bot"), V("We nemen contact met u op.", "We'll get in touch with you.", "vuh NAY-muh kon-TAHKT met uu OP")]),
    text("Het gesprek", "The interview", [
      L("Goedemiddag, welkom. Heeft u het makkelijk kunnen vinden?", "Good afternoon, welcome. Did you find it easily?", "Sanne de Wit"),
      L("Ja hoor, ik ben op de fiets gekomen. Twintig minuten.", "Yes, I came by bike. Twenty minutes.", "Taylor"),
      L("Mooi. Deze functie is voor 32 uur, verdeeld over vier dagen. Eén dag per week kunt u thuiswerken.", "Nice. This job is 32 hours, spread over four days. One day a week you can work from home.", "Sanne de Wit"),
      L("Dat klinkt goed. Welke dagen zijn het?", "That sounds good. Which days are they?", "Taylor"),
      L("Dat is flexibel, maar op dinsdag hebben we altijd teamoverleg, dus dan bent u er.", "That's flexible, but on Tuesday we always have a team meeting, so you're in then.", "Sanne de Wit"),
      L("Prima. Wanneer zou ik kunnen beginnen?", "Fine. When could I start?", "Taylor"),
      L("Op 1 februari. U krijgt eerst een contract voor een jaar, met een proeftijd van een maand.", "On February 1. You first get a one-year contract, with a one-month probation period.", "Sanne de Wit"),
      L("En het salaris staat in de vacature?", "And the salary is in the ad?", "Taylor"),
      L("Ja, € 2.650 bruto per maand, plus 8% vakantiegeld en een reiskostenvergoeding. We nemen vrijdag contact met u op.", "Yes, €2,650 gross a month, plus 8% holiday pay and a travel allowance. We'll get in touch with you on Friday.", "Sanne de Wit")],
      "A made-up interview."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor is met de bus gekomen.", False, "Taylor came by bus.", "Nee, op de fiets.", "No, by bike."),
      TF("De functie is 32 uur, vier dagen.", True, "The job is 32 hours, four days.", "Ja.", "Yes."),
      TF("Taylor kan twee dagen thuiswerken.", False, "Taylor can work from home two days.", "Nee, één dag per week.", "No, one day."),
      TF("Op dinsdag is er teamoverleg.", True, "There's a team meeting on Tuesday.", "Ja.", "Yes."),
      TF("De proeftijd is een maand.", True, "The probation period is one month.", "Ja.", "Yes."),
      TF("Taylor hoort maandag of het gelukt is.", False, "Taylor hears on Monday whether it worked out.", "Nee, vrijdag.", "No, Friday.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("Eén dag per week kunt u thuiswerken.", ["Eén dag per week kunt u thuiswerken.", "Twee dagen per week kunt u thuiswerken.", "U kunt niet thuiswerken."], 0),
      ("op dinsdag hebben we altijd teamoverleg", ["op dinsdag hebben we altijd teamoverleg", "op donderdag hebben we altijd teamoverleg", "op dinsdag is er nooit overleg"], 0),
      ("We nemen vrijdag contact met u op.", ["We nemen vrijdag contact met u op.", "U belt ons vrijdag.", "We nemen maandag contact met u op."], 0)]),
    review([
      CH("Bruto is … (14.1)", ["before tax", "after tax"], 0, None, ("bruto = voor belasting.", "gross.")),
      CH("Ik heb een baan ___. (14.4: vinden)", ["gevonden", "gevindt", "vond"], 0, None, ("vinden → gevonden.", "gevonden.")),
      CH("Het is dinsdag, ___ ik ga naar kantoor. (14.6)", ["dus", "of", "want"], 0, None, ("Gevolg → dus.", "so.")),
      CH("Hoeveel vakantie-uren heb je minstens bij 32 uur per week? (14.7)", ["128", "32", "64"], 0, None, ("4 × 32.", "4 × 32.")),
      CH("Als ik de baan krijg, ___ ik op 1 februari. (14.8)", ["begin", "ik begin"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Betaald ouderschapsverlof: hoeveel weken? (14.9)", ["9 (van de 26)", "26", "52"], 0, None, ("9 van de 26 weken.", "9 of 26.")),
      CH("Ik leer Nederlands ___ een baan te vinden. (14.11)", ["om", "omdat", "voor"], 0, None, ("om … te.", "om."))], title="Herhaling Thema 14", en="Review of Theme 14"),
    say([("Ask which days you'd work.", "Welke dagen zou ik werken?"), ("Ask when you could start.", "Wanneer zou ik kunnen beginnen?"), ("Thank them at the end of the interview.", "Dank u wel voor het gesprek.")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
