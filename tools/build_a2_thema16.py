"""A2 · Thema 16 "School en opvoeding" — lessons t16-01 … t16-13 (reference generator; edit the JSON directly afterwards).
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

# ---------------------------------------------------------------- 16.1
lessons["t16-01"] = dict(number="16.1", nl="Naar school in Nederland", en="The Dutch school system",
  goals=["Know the steps: basisschool (groep 1–8), middelbare school (vmbo, havo, vwo), then mbo, hbo or universiteit", "Compare Dutch 'groepen' with US grades", "Talk about which school someone goes to"],
  sections=[
    vocab([V("de basisschool", "the primary school", "duh BAAH-sis-skhohl"), V("de groep", "the year (in primary school)", "duh KHROOP", "groep 3 ≈ US first grade"), V("de juf · de meester", "the teacher (f · m), primary school", "duh YUHF · duh MAY-stur"),
           V("de middelbare school", "the secondary school", "duh MID-dul-baah-ruh SKHOHL"), V("het vmbo", "pre-vocational secondary education (4 years)", "ut vay-em-bay-OH"), V("de havo", "senior general secondary (5 years)", "duh HAAH-voh"),
           V("het vwo", "pre-university secondary (6 years)", "ut vay-way-OH"), V("het mbo", "vocational college", "ut em-bay-OH"), V("het hbo", "university of applied sciences", "ut haah-bay-OH"),
           V("de universiteit", "the university", "duh uu-nee-ver-see-TEIT"), V("het schooladvies", "the school recommendation", "ut SKHOHL-aht-vees"), V("de brugklas", "the first year of secondary school", "duh BRUHKH-klahs")]),
    info("Van groep 1 tot de universiteit", "From year 1 to university", tableNl=True, table=[
      ["leeftijd", "school", "VS (ongeveer)"], ["4–12", "basisschool, groep 1–8", "pre-K – 6th grade"], ["12–16/18", "middelbare school: vmbo (4 jaar), havo (5 jaar), vwo (6 jaar)", "7th – 12th grade"],
      ["16+ / 17+ / 18+", "mbo · hbo · universiteit (wo)", "community college · college · university"]], paragraphs=[
      "Most children start at the basisschool on their 4th birthday — in groep 1. Groep 3 is when they learn to read: that's roughly US first grade. Teachers are called juf (f) or meester (m), with their first name: juf Annemiek.",
      "In groep 8 (age 11–12) the school gives a schooladvies (recommendation) for the level of secondary school, and children take a national test (the doorstroomtoets). Then they choose a middelbare school: vmbo (practical, 4 years), havo (5 years → hbo) or vwo (6 years → university). The first year is the brugklas.",
      "After vmbo many go to mbo (vocational college); havo leads to hbo; vwo leads to the universiteit. You can switch levels later — the routes connect.",
      "Big difference with the US: children choose a level at about 12, and secondary schools often only offer some levels."],
      examples=[("Mijn dochter zit in groep 5.", "My daughter is in 'groep 5' (about 3rd grade)."), ("Hij gaat naar de havo.", "He goes to havo."), ("Welk advies heeft ze gekregen?", "What recommendation did she get?")]),
    text("Op het schoolplein", "In the schoolyard", [
      L("Hoi Nadia! Welke klas zit Lisa nu in?", "Hi Nadia! What class is Lisa in now?", "Taylor"),
      L("Groep 5, bij juf Annemiek. En Sami is net vier geworden. Hij zit in groep 1!", "Groep 5, with juf Annemiek. And Sami just turned four. He's in groep 1!", "Nadia"),
      L("Al naar school met vier? In Amerika begint de first grade pas met zes.", "School at four already? In America first grade only starts at six.", "Taylor"),
      L("Groep 1 en 2 zijn vooral spelen en leren in de kring. Lezen leren ze in groep 3.", "Groep 1 and 2 are mostly playing and learning in a circle. They learn to read in groep 3.", "Nadia"),
      L("En daarna? Wanneer gaan ze naar de middelbare school?", "And after that? When do they go to secondary school?", "Taylor"),
      L("Na groep 8, dus rond hun twaalfde. Dan kiezen ze vmbo, havo of vwo. Best jong eigenlijk!", "After groep 8, so around twelve. Then they choose vmbo, havo or vwo. Pretty young, actually!", "Nadia")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lisa zit in groep 5.", True, "Lisa is in groep 5.", "Ja, bij juf Annemiek.", "Yes."),
      TF("Sami is zes jaar.", False, "Sami is six.", "Nee, net vier.", "No, just four."),
      TF("In groep 3 leren kinderen lezen.", True, "In groep 3 children learn to read.", "Ja.", "Yes."),
      TF("Kinderen gaan met 15 naar de middelbare school.", False, "Children go to secondary school at 15.", "Nee, rond hun twaalfde, na groep 8.", "No, around 12."),
      TF("Na het vwo kun je naar de universiteit.", True, "After vwo you can go to university.", "Ja.", "Yes.")]),
    choice("Welke school?", "Which school?", [
      CH("Een kind van 7 gaat naar de …", ["basisschool", "havo", "universiteit"], 0, None, ("4–12 jaar: basisschool.", "Primary school.")),
      CH("Zes jaar middelbare school, daarna de universiteit:", ["vwo", "vmbo", "mbo"], 0, None, ("vwo = 6 jaar.", "vwo.")),
      CH("Een praktische middelbare school van vier jaar:", ["vmbo", "vwo", "hbo"], 0, None, ("vmbo.", "vmbo.")),
      CH("Het eerste jaar van de middelbare school heet de …", ["brugklas", "kring", "groep 1"], 0, None, ("brugklas.", "first year.")),
      CH("Wie geeft het schooladvies?", ["de basisschool, in groep 8", "de gemeente", "de ouders alleen"], 0, None, ("De school, in groep 8.", "The school.")),
      CH("De leraar van groep 5 is een man. Je zegt:", ["meester + voornaam", "juf + voornaam", "professor"], 0, None, ("meester = male teacher.", "meester."))]),
    review([
      CH("Lisa is acht. Lisa is jarig: ze ___ negen. (13.5: worden)", ["wordt", "is", "heeft"], 0, None, ("worden: ze wordt negen.", "wordt.")),
      CH("Sami is net vier ___. (13.5)", ["geworden", "gewordt", "gewerd"], 0, None, ("worden → geworden.", "geworden.")),
      CH("De havo is ___ dan het vmbo. (13.11: lang)", ["langer", "langst", "meer lang"], 0, None, ("-er + dan.", "langer.")),
      CH("Ze kiezen een school ___ ze twaalf zijn. (14.8)", ["als", "om", "dus"], 0, None, ("als = when.", "als.")),
      CH("Vroeger ___ ik in Ohio naar school. (15.8: gaan)", ["ging", "gaande", "gaan"], 0, None, ("gaan → ging.", "ging."))]),
    say([("Say which groep a child is in.", "Mijn zoon zit in groep …"), ("Say when Dutch children start school.", "Kinderen gaan met vier jaar naar school."), ("Ask which secondary school someone goes to.", "Naar welke middelbare school gaat hij?")]),
  ])

# ---------------------------------------------------------------- 16.2
lessons["t16-02"] = dict(number="16.2", nl="Leerplicht en opvang", en="Compulsory education and childcare",
  goals=["Know the rules: leerplicht from 5 to 16, kwalificatieplicht up to 18", "Know that you can't take children out of school for a vacation", "Know the kinds of kinderopvang: kinderdagverblijf, bso, gastouder"],
  sections=[
    vocab([V("de leerplicht", "compulsory education", "duh LAYR-plikht"), V("leerplichtig", "of compulsory school age", "LAYR-plikh-tukh"), V("de leerplichtambtenaar", "the school attendance officer", "duh LAYR-plikht-ahm-tuh-naahr"),
           V("de schoolvakantie", "the school vacation", "duh SKHOHL-vah-kahn-see"), V("verlof aanvragen", "to request leave", "vur-LOF AAHN-vraah-khuh"), V("spijbelen", "to skip school", "SPEI-buh-luh"),
           V("de kinderopvang", "childcare", "duh KIN-dur-op-vahng"), V("het kinderdagverblijf", "the daycare center (0–4)", "ut KIN-dur-dahkh-vur-bleif", "also: de crèche"), V("de bso", "after-school care (4–12)", "duh bay-es-OH", "buitenschoolse opvang"),
           V("de gastouder", "the childminder", "duh KHAHST-ow-dur"), V("brengen en halen", "to drop off and pick up", "BRENG-uh en HAAH-luh"), V("de wachtlijst", "the waiting list", "duh VAHKHT-leist")]),
    info("Leerplicht", "Compulsory education", paragraphs=[
      "All children who live in the Netherlands must go to school from 5 to 16 (leerplicht) — also children with another nationality. It starts on the first day of the month after the 5th birthday; most kids start at 4 anyway. It lasts until the end of the school year in which they turn 16.",
      "From 16 to 18, young people without a startkwalificatie (a havo, vwo or mbo level 2 diploma) must keep learning: kwalificatieplicht.",
      "You may NOT take your child out of school for a vacation outside the school holidays, except in rare cases (e.g. a wedding, a funeral, or a job that makes holidays impossible) — you ask the school for verlof first. The leerplichtambtenaar of the gemeente checks attendance; parents can get a fine."]),
    info("Kinderopvang", "Childcare", paragraphs=[
      "Kinderdagverblijf (also crèche): daycare for children aged 0–4, usually open about 7:00–19:00. Bso (buitenschoolse opvang): before and after school and in school vacations, for ages 4–12. Gastouder: a childminder who looks after a few children at home.",
      "Childcare costs money. If the place is in the national register (LRK) and you work or study, you may get kinderopvangtoeslag (15.6). Popular places have a wachtlijst — register early, sometimes even before the baby is born!"],
      examples=[("Mijn zoon gaat drie dagen naar het kinderdagverblijf.", "My son goes to daycare three days a week."), ("Na school gaat ze naar de bso.", "After school she goes to after-school care."), ("Ik wil verlof aanvragen voor een bruiloft.", "I'd like to request leave for a wedding.")]),
    text("Een vraag aan de juf", "A question for the teacher", [
      L("Juf, mag Lisa in mei een week vrij? Mijn broer gaat trouwen in Marokko.", "Juf, may Lisa have a week off in May? My brother is getting married in Morocco.", "Nadia"),
      L("Voor een bruiloft kan dat soms. U moet wel een verlofformulier invullen, minstens acht weken van tevoren.", "For a wedding that's sometimes possible. But you have to fill in a leave form, at least eight weeks ahead.", "juf Annemiek"),
      L("En als we een week langer blijven, voor vakantie?", "And if we stay one week longer, for a vacation?", "Nadia"),
      L("Nee, dat mag niet. Vakantie kan alleen in de schoolvakanties. Anders moet ik het melden bij de leerplichtambtenaar.", "No, that's not allowed. Vacation is only possible in the school holidays. Otherwise I have to report it to the attendance officer.", "juf Annemiek"),
      L("Begrijpelijk. Dan vliegen we na de bruiloft meteen terug.", "Understood. Then we'll fly back right after the wedding.", "Nadia")],
      "The eight weeks is this made-up school's rule; schools set their own deadline."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Nadia wil verlof voor een bruiloft.", True, "Nadia wants leave for a wedding.", "Ja, haar broer trouwt.", "Yes."),
      TF("Ze moet een formulier invullen.", True, "She has to fill in a form.", "Ja, een verlofformulier.", "Yes."),
      TF("Een week extra vakantie mag ook.", False, "An extra week of vacation is allowed too.", "Nee, dat mag niet.", "No."),
      TF("De leerplicht begint met 5 jaar.", True, "Compulsory education starts at 5.", "Ja (5 tot 16).", "Yes."),
      TF("De bso is voor baby's.", False, "Bso is for babies.", "Nee, voor kinderen van 4 tot 12.", "No, ages 4–12.")]),
    choice("Wat past?", "What fits?", [
      CH("Een baby van 10 maanden gaat naar …", ["het kinderdagverblijf", "de bso", "groep 1"], 0, None, ("0–4: kinderdagverblijf.", "Daycare.")),
      CH("Een kind van 7 na schooltijd, ouders werken:", ["de bso", "het kinderdagverblijf", "de brugklas"], 0, None, ("bso = after school.", "bso.")),
      CH("Tot welke leeftijd is een kind leerplichtig?", ["16 (daarna kwalificatieplicht tot 18)", "12", "21"], 0, None, ("5–16.", "5–16.")),
      CH("Je wilt in oktober een week naar Spanje, buiten de herfstvakantie.", ["Dat mag niet.", "Dat mag altijd.", "Alleen met een briefje van de huisarts."], 0, None, ("Vakantie alleen in de schoolvakanties.", "Not allowed.")),
      CH("Wie controleert of kinderen naar school gaan?", ["de leerplichtambtenaar van de gemeente", "de politie", "de bso"], 0, None, ("leerplichtambtenaar.", "attendance officer."))]),
    review([
      CH("Mijn broer gaat ___ . (trouwen)", ["trouwen", "getrouwd", "trouwt"], 0, None, ("gaat + heel werkwoord.", "Infinitive.")),
      CH("Dat mag niet, ___ het geen schoolvakantie is. (13.8)", ["omdat", "want"], 0, None, ("Werkwoord aan het eind → omdat.", "omdat.")),
      CH("Welke toeslag helpt met de kosten van opvang? (15.6)", ["kinderopvangtoeslag", "huurtoeslag", "zorgtoeslag"], 0, None, ("kinderopvangtoeslag.", "childcare allowance.")),
      CH("Ik vul een formulier in ___ verlof te vragen. (14.11)", ["om", "omdat", "als"], 0, None, ("om … te.", "om.")),
      CH("Minstens acht weken ___ = at least eight weeks ahead. (14.8)", ["van tevoren", "geleden", "later"], 0, None, ("van tevoren = in advance.", "in advance."))]),
    say([("Ask if your child may have a day off for a wedding.", "Mag mijn kind een dag vrij voor een bruiloft?"), ("Say your child goes to after-school care.", "Na school gaat mijn kind naar de bso."), ("Say until what age children must go to school.", "Kinderen zijn leerplichtig tot hun zestiende.")]),
  ])

# ---------------------------------------------------------------- 16.3
lessons["t16-03"] = dict(number="16.3", nl="Een brief van school", en="A letter from school: trips, parents' evening and the parent contribution",
  goals=["Read a school newsletter or letter", "Find dates, times and what to bring", "Know that the ouderbijdrage is voluntary — every child may join"],
  sections=[
    vocab([V("de nieuwsbrief", "the newsletter", "duh NEEWS-breef"), V("de ouderavond", "the parents' evening", "duh OW-dur-aah-vont"), V("het schoolreisje", "the school trip", "ut SKHOHL-reis-yuh"),
           V("de ouderbijdrage", "the parent contribution", "duh OW-dur-bei-draah-khuh"), V("vrijwillig", "voluntary", "vrei-VIL-lukh"), V("de studiedag", "the teacher in-service day (no school)", "duh STUU-dee-dahkh"),
           V("de gymles", "the PE class", "duh KHIM-les"), V("de luizencontrole", "the head-lice check", "duh LOW-zuh-kon-troh-luh"), V("meenemen", "to bring", "MAY-nay-muh"),
           V("de hulpouder", "the parent volunteer", "duh HUHLP-ow-dur"), V("opgeven", "to sign up", "OP-khay-vuh"), V("de schoolgids", "the school guide", "duh SKHOHL-khits")]),
    text("Nieuwsbrief groep 5", "Newsletter groep 5", [
      L("Beste ouders en verzorgers,", "Dear parents and caregivers,", "nieuwsbrief"),
      L("Vrijdag 12 juni gaan we op schoolreisje naar dierentuin De Wilde Tuin. We vertrekken om 8.30 uur met de bus en zijn om 16.00 uur terug.", "On Friday, June 12 we're going on a school trip to the zoo De Wilde Tuin. We leave at 8:30 by bus and are back at 4 p.m.", "nieuwsbrief"),
      L("Neem mee: lunch, drinken en een regenjas. Geen snoep, graag!", "Bring: lunch, a drink and a raincoat. No candy, please!", "nieuwsbrief"),
      L("We zoeken nog drie hulpouders. Wilt u mee? Geef u op bij juf Annemiek.", "We're still looking for three parent volunteers. Would you like to come? Sign up with juf Annemiek.", "nieuwsbrief"),
      L("De vrijwillige ouderbijdrage voor het schoolreisje is € 25. Alle kinderen gaan mee, ook als u niet betaalt.", "The voluntary parent contribution for the school trip is €25. All children come along, also if you don't pay.", "nieuwsbrief"),
      L("Maandag 15 juni is er een studiedag: alle kinderen zijn vrij.", "Monday, June 15 is a teacher in-service day: all children are off.", "nieuwsbrief"),
      L("Met vriendelijke groet, juf Annemiek", "Kind regards, juf Annemiek", "nieuwsbrief")],
      "A made-up newsletter and a made-up zoo."),
    info("Wat je moet weten", "What you need to know", paragraphs=[
      "Primary schools are free: no tuition. Schools may ask a vrijwillige ouderbijdrage (voluntary contribution) for extras like a school trip or a sports day. It really is voluntary: you don't have to pay or explain why — and your child may ALWAYS join the activities, even if you don't pay.",
      "The schoolgids (school guide) explains what the contribution is used for, the holidays, the rules and who to contact.",
      "Typical school letters: schoolreisje, studiedag (no school!), ouderavond, luizencontrole after holidays, gym (bring sports clothes), and requests for hulpouders (volunteer parents) — very common, and a nice way to meet other parents.",
      "Times in letters are 24-hour: 16.00 uur = 4 p.m."],
      examples=[("Wat moet mijn kind meenemen?", "What does my child need to bring?"), ("Ik geef me op als hulpouder.", "I'm signing up as a parent volunteer."), ("Is de ouderbijdrage verplicht? — Nee, die is vrijwillig.", "Is the contribution required? — No, it's voluntary.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het schoolreisje is op vrijdag 12 juni.", True, "The trip is on Friday, June 12.", "Ja.", "Yes."),
      TF("De kinderen gaan met de trein.", False, "The children go by train.", "Nee, met de bus.", "No, by bus."),
      TF("De kinderen moeten lunch meenemen.", True, "The children must bring lunch.", "Ja, lunch, drinken en een regenjas.", "Yes."),
      TF("Kinderen gaan alleen mee als hun ouders € 25 betalen.", False, "Children only come if parents pay €25.", "Nee, alle kinderen gaan mee.", "No, all children go."),
      TF("Op maandag 15 juni is er geen school.", True, "There's no school on Monday, June 15.", "Ja, studiedag.", "Yes.")]),
    choice("Wat betekent het?", "What does it mean?", [
      CH("studiedag", ["no school for the children", "test day", "parents' evening"], 0, None, ("Kinderen zijn vrij.", "Kids are off.")),
      CH("hulpouder", ["parent who helps the school", "substitute teacher", "school nurse"], 0, None, ("hulp + ouder.", "parent volunteer.")),
      CH("vrijwillige ouderbijdrage", ["voluntary contribution", "school tuition", "fine"], 0, None, ("vrijwillig = voluntary.", "voluntary.")),
      CH("We vertrekken om 8.30 uur.", ["We leave at 8:30 a.m.", "We leave at 8:30 p.m.", "We arrive at 8:30."], 0, None, ("vertrekken = leave.", "leave.")),
      CH("Je betaalt de ouderbijdrage niet. Mag je kind mee op schoolreisje?", ["Ja, altijd.", "Nee.", "Alleen met een briefje."], 0, None, ("Elk kind mag mee.", "Always."))]),
    review([
      CH("16.00 uur = … (6.15)", ["4 p.m.", "6 p.m.", "4 a.m."], 0, None, ("16 = 4 's middags.", "4 p.m.")),
      CH("Ik geef ___ op als hulpouder. (13.2)", ["me", "mij zelf", "zich"], 0, None, ("ik → me.", "me.")),
      CH("We ___ om 8.30 uur. (vertrekken, wij)", ["vertrekken", "vertrekt", "vertrek"], 0, None, ("wij vertrekken.", "vertrekken.")),
      CH("Een brief lezen: kijk eerst naar wie, wat, wanneer en … (15.3)", ["hoeveel", "hoe oud", "welke kleur"], 0, None, ("Wie, wat, hoeveel, wanneer.", "How much.")),
      CH("Geen snoep, ___! (2.11)", ["graag", "gefeliciteerd", "sorry"], 0, None, ("graag = please (here).", "please."))]),
    say([("Ask what your child needs to bring.", "Wat moet mijn kind meenemen?"), ("Say you'd like to join the school trip as a volunteer.", "Ik ga graag mee als hulpouder."), ("Say there's no school on Monday.", "Maandag is er geen school.")]),
  ])

# ---------------------------------------------------------------- 16.4
lessons["t16-04"] = dict(number="16.4", nl="Het tienminutengesprek", en="The parent–teacher meeting",
  goals=["Understand what the teacher says about your child", "Ask questions about progress, behavior and friends", "Use words like goed meedoen, moeite hebben met, vooruitgaan"],
  sections=[
    vocab([V("het tienminutengesprek", "the (ten-minute) parent–teacher meeting", "ut teen-mee-NUU-tuh-khuh-sprek"), V("het rapport", "the report card", "ut rah-PORT"), V("vooruitgaan", "to make progress", "vohr-OWT-khaahn"),
           V("moeite hebben met", "to have trouble with", "MOO-ee-tuh HEB-buh met"), V("goed meedoen", "to participate well", "KHOOT MAY-doon"), V("de rekenles", "the math class", "duh RAY-kun-les"),
           V("het begrijpend lezen", "reading comprehension", "ut buh-KHREI-punt LAY-zuh"), V("zich concentreren", "to concentrate", "zikh kon-sen-TRAY-ruh"), V("verlegen", "shy", "vur-LAY-khuh"),
           V("de toets", "the test", "duh TOOTS"), V("oefenen", "to practice", "OO-fuh-nuh"), V("de bijles", "the tutoring", "duh BEI-les")]),
    text("Bij juf Annemiek", "With juf Annemiek", [
      L("Fijn dat u er bent. Lisa doet het goed. Ze is vrolijk en ze doet goed mee in de klas.", "Glad you're here. Lisa is doing well. She's cheerful and participates well in class.", "juf Annemiek"),
      L("Wat fijn om te horen! En hoe gaat het met rekenen?", "Great to hear! And how's math going?", "Nadia"),
      L("Rekenen gaat prima. Ze heeft wel moeite met begrijpend lezen. Ze leest snel, maar ze begrijpt niet altijd wat er staat.", "Math is fine. She does have trouble with reading comprehension. She reads fast, but doesn't always understand what it says.", "juf Annemiek"),
      L("Wat kunnen we thuis doen?", "What can we do at home?", "Nadia"),
      L("Elke dag een kwartier samen lezen. Stel vragen over het verhaal: wie, wat, waarom?", "Read together for fifteen minutes every day. Ask questions about the story: who, what, why?", "juf Annemiek"),
      L("Dat doen we. Heeft ze ook vriendinnen in de klas?", "We'll do that. Does she have friends in class too?", "Nadia"),
      L("Ja, ze speelt vaak met Fenna en Zoë. Over drie maanden zie ik u weer, dan bespreken we het rapport.", "Yes, she often plays with Fenna and Zoë. I'll see you again in three months; then we'll go over the report card.", "juf Annemiek")]),
    info("Op school praten over je kind", "Talking with school about your child", paragraphs=[
      "A tienminutengesprek is a short meeting (about 10 minutes!) with the teacher, a few times a year, often around the rapport (report card). Dutch teachers are usually direct and practical: what goes well, what's difficult, what you can do at home.",
      "Useful phrases: Hoe gaat het met …? · Waar heeft hij moeite mee? · Wat kunnen wij thuis doen? · Heeft ze vriendjes/vriendinnetjes? · Kunnen we een langer gesprek plannen?",
      "Secondary school: the contact person is the mentor (13.9). Dutch grades go from 1 to 10; 5.5 and up is a pass — just like your grades on this site!"],
      examples=[("Hoe gaat het met lezen?", "How is reading going?"), ("Waar heeft hij moeite mee?", "What does he struggle with?"), ("Wat kunnen wij thuis doen?", "What can we do at home?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lisa doet goed mee in de klas.", True, "Lisa participates well.", "Ja.", "Yes."),
      TF("Lisa heeft moeite met rekenen.", False, "Lisa struggles with math.", "Nee, rekenen gaat prima.", "No, math is fine."),
      TF("Lisa begrijpt niet altijd wat ze leest.", True, "Lisa doesn't always understand what she reads.", "Ja, begrijpend lezen is moeilijk.", "Yes."),
      TF("De juf zegt: elke dag een uur lezen.", False, "The teacher says: read an hour a day.", "Nee, een kwartier.", "No, fifteen minutes."),
      TF("Lisa heeft geen vriendinnen.", False, "Lisa has no friends.", "Nee, ze speelt met Fenna en Zoë.", "No.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("Je wilt weten wat moeilijk is voor je zoon.", ["Waar heeft hij moeite mee?", "Wat eet hij?", "Hoe laat is het?"], 0, None, ("moeite hebben met.", "trouble with.")),
      CH("Je wilt thuis helpen.", ["Wat kunnen wij thuis doen?", "Dat is niet mijn probleem.", "Wanneer is de vakantie?"], 0, None, ("Thuis helpen.", "Help at home.")),
      CH("Tien minuten is te kort.", ["Kunnen we een langer gesprek plannen?", "Ik ga weg.", "Dag!"], 0, None, ("Een langer gesprek.", "Longer meeting.")),
      CH("Een cijfer 6 op een toets is …", ["voldoende (genoeg)", "onvoldoende", "het hoogste cijfer"], 0, None, ("5,5 en hoger = voldoende.", "A pass."))]),
    review([
      CH("Lisa leest ___ dan vorig jaar. (13.11: goed)", ["beter", "goeder", "best"], 0, None, ("goed → beter.", "beter.")),
      CH("Een kwartier = … (6.12)", ["15 minuten", "25 minuten", "45 minuten"], 0, None, ("15.", "15.")),
      CH("Ze leest snel, ___ ze begrijpt het niet altijd. (14.6)", ["maar", "dus", "of"], 0, None, ("maar.", "but.")),
      CH("Ze ___ zich niet goed concentreren. (11.5)", ["kan", "kunnen", "kun"], 0, None, ("ze kan.", "kan.")),
      CH("Over drie maanden ___ ik u weer. (11.2: zien)", ["zie", "ik zie"], 0, None, ("Werkwoord op plaats 2.", "Verb second."))]),
    say([("Ask how your child is doing in math.", "Hoe gaat het met rekenen?"), ("Ask what you can do at home.", "Wat kunnen wij thuis doen?"), ("Say your child is a bit shy.", "Mijn kind is een beetje verlegen.")]),
  ])

# ---------------------------------------------------------------- 16.5
lessons["t16-05"] = dict(number="16.5", nl="Ik denk dat …", en="Clauses with dat, of and wanneer",
  goals=["Use dat (that) after verbs like denken, weten, zeggen, vinden", "Use of (whether/if) and question words in indirect questions", "Put the verb at the END of these clauses — like omdat and als"],
  sections=[
    info("Bijzinnen met dat, of en vraagwoorden", "Clauses with dat, of and question words", tableNl=True, table=[
      ["hoofdzin", "bijzin (werkwoord aan het eind)"], ["Ik denk", "dat Lisa goed meedoet."], ["Weet jij", "of de school morgen open is?"], ["Ik weet niet", "wanneer het schoolreisje is."],
      ["Kunt u zeggen", "waar de gymzaal is?"], ["De juf zegt", "dat we moeten oefenen."]], paragraphs=[
      "dat = that: Ik denk dat … · Ik weet dat … · Ze zegt dat … · Ik vind dat … (giving an opinion — more in Thema 18). English can drop 'that' (I think she's right); Dutch always says dat.",
      "of = whether/if, for a yes/no question inside a sentence: Weet jij of het morgen regent? (You saw this in 14.9.) Careful: 'if' as a condition is als (14.8).",
      "Question words (wie, wat, waar, wanneer, hoe, waarom, hoeveel …) can also start a clause: Ik weet niet waar mijn sleutels zijn. Polite tip: Weet u waar … is? is softer than Waar is …?",
      "In all of them the verb goes to the END (like omdat 13.8 and als 14.8). Two verbs? Both at the end: Ik denk dat ze morgen kan komen. Separable verbs join up: Ik weet niet hoe laat hij opstaat."],
      examples=[("Ik denk dat de juf gelijk heeft.", "I think the teacher is right."), ("Weet u of er morgen gym is?", "Do you know if there's PE tomorrow?"), ("Ik weet niet hoe laat de school begint.", "I don't know what time school starts.")]),
    text("Appjes in de oudergroep", "Messages in the parents' group chat", [
      L("Weet iemand of er morgen gym is? Lisa is haar gymschoenen kwijt.", "Does anyone know if there's PE tomorrow? Lisa has lost her gym shoes.", "Nadia"),
      L("Ik denk dat gym op donderdag is, niet op woensdag.", "I think PE is on Thursday, not Wednesday.", "Erik (vader van Fenna)"),
      L("Klopt. En weet je dat de schoolfoto's volgende week zijn?", "Right. And do you know the school photos are next week?", "Joyce"),
      L("Nee! Weet je ook welke dag?", "No! Do you know which day too?", "Nadia"),
      L("De juf schreef dat het dinsdag is. Ik weet niet hoe laat groep 5 aan de beurt is.", "The teacher wrote that it's Tuesday. I don't know what time groep 5's turn is.", "Joyce")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lisa is haar gymschoenen kwijt.", True, "Lisa lost her gym shoes.", "Ja.", "Yes."),
      TF("Erik denkt dat gym op woensdag is.", False, "Erik thinks PE is on Wednesday.", "Nee, op donderdag.", "No, Thursday."),
      TF("De schoolfoto's zijn volgende week.", True, "The school photos are next week.", "Ja, dinsdag.", "Yes."),
      TF("Joyce weet hoe laat groep 5 aan de beurt is.", False, "Joyce knows what time it's groep 5's turn.", "Nee, dat weet ze niet.", "No.")]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik denk dat ze ziek is.", "Ik denk dat ze is ziek.", "Ik denk ze is ziek."], 0, None, ("dat + werkwoord aan het eind.", "Verb at the end.")),
      CH(None, ["Weet jij of de les morgen begint?", "Weet jij of begint de les morgen?"], 0, None, ("of + werkwoord aan het eind.", "Verb at the end.")),
      CH(None, ["Ik weet niet waar de gymzaal is.", "Ik weet niet waar is de gymzaal."], 0, None, ("Vraagwoord-bijzin: werkwoord aan het eind.", "Verb at the end.")),
      CH(None, ["Ze zegt dat ze morgen kan komen.", "Ze zegt dat ze kan morgen komen."], 0, None, ("Twee werkwoorden aan het eind.", "Both verbs at the end.")),
      CH(None, ["Ik weet niet hoe laat hij opstaat.", "Ik weet niet hoe laat hij staat op."], 0, None, ("Scheidbaar werkwoord samen aan het eind.", "Separable verb rejoins."))]),
    choice("Dat, of of als?", "Dat, of or als?", [
      CH("Ik hoop ___ het morgen mooi weer is.", ["dat", "of", "als"], 0, None, ("hopen dat = hope that.", "that.")),
      CH("Vraag de juf ___ er morgen gym is.", ["of", "dat", "als"], 0, None, ("Ja/nee-vraag → of.", "whether.")),
      CH("___ het regent, blijven we binnen.", ["Als", "Of", "Dat"], 0, None, ("Voorwaarde → als.", "Condition → als.")),
      CH("Ik weet ___ je gelijk hebt.", ["dat", "of", "als"], 0, None, ("weten dat.", "that."))]),
    order([(["ik", "denk", "dat", "de", "juf", "gelijk", "heeft"], "Ik denk dat de juf gelijk heeft.", "I think the teacher is right."),
           (["weet", "u", "of", "er", "morgen", "gym", "is"], "Weet u of er morgen gym is?", "Do you know if there's PE tomorrow?"),
           (["ik", "weet", "niet", "waar", "de", "gymzaal", "is"], "Ik weet niet waar de gymzaal is.", "I don't know where the gym is.")]),
    review([
      CH("Ik blijf thuis, omdat ik ziek ___. (13.8)", ["ben", "is"], 0, None, ("ben aan het eind.", "ben.")),
      CH("Als ik tijd heb, ___ ik. (14.8)", ["kom", "ik kom"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Gisteren ___ Lisa een brief van school. (15.8: krijgen)", ["kreeg", "krijgde", "gekregen"], 0, None, ("krijgen → kreeg.", "kreeg.")),
      CH("Lisa is haar gymschoenen ___. (3.12)", ["kwijt", "weg gaan", "vergeten thuis"], 0, None, ("kwijt zijn.", "lost.")),
      CH("Weet ___ waar de gymzaal is? (polite, 5.8)", ["u", "jij", "jullie"], 0, None, ("Beleefd: u.", "u."))]),
    say([("Say you think the school is closed tomorrow.", "Ik denk dat de school morgen dicht is."), ("Ask the teacher if there's PE tomorrow.", "Weet u of er morgen gym is?"), ("Say you don't know where your keys are.", "Ik weet niet waar mijn sleutels zijn.")]),
  ])

# ---------------------------------------------------------------- 16.6
lessons["t16-06"] = dict(number="16.6", nl="Nederlands leren", en="Learning Dutch: courses, inburgering and the library",
  goals=["Know where you can learn Dutch: taalschool, taalcafé, bibliotheek (Taalhuis), online", "Know the basics of inburgering since 2022 (Wet inburgering 2021)", "Talk about your own learning"],
  sections=[
    vocab([V("de taalschool", "the language school", "duh TAAHL-skhohl"), V("de cursus", "the course", "duh KUHR-zuhs"), V("het taalcafé", "the language café", "ut TAAHL-kah-fay"),
           V("de bibliotheek", "the library", "duh bee-blee-oh-TAYK"), V("het Taalhuis", "the library's language help desk", "ut TAAHL-hows"), V("de vrijwilliger", "the volunteer", "duh vrei-VIL-luh-khur"),
           V("inburgeren", "to integrate (civic integration)", "IN-buhr-khuh-ruh"), V("inburgeringsplichtig", "required to integrate", "IN-buhr-khuh-rings-plikh-tukh"), V("het niveau", "the level", "ut nee-VOH"),
           V("het examen", "the exam", "ut ek-SAAH-muh"), V("slagen · zakken", "to pass · to fail (an exam)", "SLAAH-khuh · ZAHK-kuh"), V("de oefening", "the exercise", "duh OO-fuh-ning")]),
    info("Waar leer je Nederlands?", "Where do you learn Dutch?", paragraphs=[
      "Taalschool: a paid course in a group, often with a certificate. Taalcafé: informal — you practice speaking with volunteers, often free. Bibliotheek: many libraries have a Taalhuis where volunteers help you with Dutch, forms and computers, and you can borrow easy books. Plus apps and websites — like this one!",
      "Inburgering: some newcomers must take integration exams (inburgeringsplichtig) — it depends on your nationality and residence permit. DUO sends you a letter if it applies to you. Under the Wet inburgering 2021 (for people who became inburgeringsplichtig from January 1, 2022) the gemeente makes a personal plan with you (PIP), and the main goal is Dutch at level B1 within 3 years, combined with work or volunteering. If B1 really isn't possible after enough effort, it can be A2.",
      "Levels go A1 → A2 → B1 → B2 → C1 → C2. This site covers A1 and A2; B1 is the next step.",
      "Tip: speak Dutch even if people switch to English. Say: Mag het in het Nederlands? Ik wil oefenen."],
      examples=[("Ik volg een cursus Nederlands.", "I'm taking a Dutch course."), ("Mag het in het Nederlands? Ik wil oefenen.", "Can we speak Dutch? I want to practice."), ("Ik ben geslaagd!", "I passed!")]),
    text("In het taalcafé", "At the language café", [
      L("Welkom! Hoe lang leer je al Nederlands?", "Welcome! How long have you been learning Dutch?", "vrijwilliger Gerda"),
      L("Ongeveer anderhalf jaar. Ik heb een cursus gedaan en nu oefen ik veel met een website.", "About a year and a half. I took a course and now I practice a lot with a website.", "Taylor"),
      L("Wat vind je het moeilijkst?", "What do you find hardest?", "vrijwilliger Gerda"),
      L("Spreken. Als ik Nederlands praat, gaan mensen vaak over op Engels.", "Speaking. When I speak Dutch, people often switch to English.", "Taylor"),
      L("Dat hoor ik vaak! Zeg dan gewoon: 'Ik wil graag Nederlands oefenen.' Dat vinden de meeste mensen leuk.", "I hear that a lot! Then just say: 'I'd like to practice Dutch.' Most people like that.", "vrijwilliger Gerda"),
      L("Goed idee. Ik wil volgend jaar het A2-examen doen.", "Good idea. I want to take the A2 exam next year.", "Taylor"),
      L("Dan zie ik je hier elke dinsdag, hoop ik!", "Then I hope to see you here every Tuesday!", "vrijwilliger Gerda")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor leert al anderhalf jaar Nederlands.", True, "Taylor has been learning Dutch for a year and a half.", "Ja, ongeveer.", "Yes."),
      TF("Taylor vindt lezen het moeilijkst.", False, "Taylor finds reading hardest.", "Nee, spreken.", "No, speaking."),
      TF("Mensen gaan vaak over op Engels.", True, "People often switch to English.", "Ja.", "Yes."),
      TF("Het taalcafé is elke donderdag.", False, "The language café is every Thursday.", "Nee, dinsdag.", "No, Tuesday."),
      TF("Onder de Wet inburgering 2021 is het doel meestal niveau B1.", True, "Under the 2021 law the goal is usually B1.", "Ja, binnen 3 jaar.", "Yes, within 3 years.")]),
    choice("Wat past?", "What fits?", [
      CH("Gratis Nederlands praten met vrijwilligers:", ["een taalcafé", "een examen", "een taalschool (betaald)"], 0, None, ("taalcafé.", "language café.")),
      CH("Hulp bij taal en formulieren in de bibliotheek:", ["het Taalhuis", "de bso", "de huisarts"], 0, None, ("Taalhuis.", "Taalhuis.")),
      CH("Wie stuurt je een brief als je moet inburgeren?", ["DUO", "de bank", "de school"], 0, None, ("DUO.", "DUO.")),
      CH("Welk niveau komt na A2?", ["B1", "A3", "C1"], 0, None, ("A1, A2, B1, B2, C1, C2.", "B1.")),
      CH("Je bent niet geslaagd. Je bent …", ["gezakt", "gestopt", "verloren"], 0, None, ("zakken = fail.", "failed."))]),
    review([
      CH("Hoe lang leer je ___ Nederlands? (11.1)", ["al", "sinds", "geleden"], 0, None, ("al.", "al.")),
      CH("Ik ___ een cursus gedaan. (14.4)", ["heb", "ben"], 0, None, ("doen → hebben.", "heb.")),
      CH("Spreken vind ik het ___. (13.11: moeilijk)", ["moeilijkst", "moeilijker", "meest moeilijk"], 0, None, ("het + -st.", "moeilijkst.")),
      CH("Als ik Nederlands praat, ___ mensen over op Engels. (14.8)", ["gaan", "mensen gaan"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Ik denk ___ ik volgend jaar examen doe. (16.5)", ["dat", "of", "als"], 0, None, ("denken dat.", "dat."))]),
    say([("Say how long you've been learning Dutch.", "Ik leer al … Nederlands."), ("Ask someone to keep speaking Dutch with you.", "Mag het in het Nederlands? Ik wil oefenen."), ("Say what you find hardest.", "Ik vind … het moeilijkst.")]),
  ])

# ---------------------------------------------------------------- 16.7
lessons["t16-07"] = dict(number="16.7", nl="Opvoeden", en="Raising children: rules, screen time and help",
  goals=["Talk about rules at home: bedtijd, schermtijd, helpen in huis", "Know that violence in raising children is against the law in the Netherlands", "Know where parents can ask for advice (consultatiebureau, CJG)"],
  sections=[
    vocab([V("opvoeden", "to raise (children)", "OP-voo-duh"), V("de opvoeding", "the upbringing", "duh OP-voo-ding"), V("de regel", "the rule", "duh RAY-khul"),
           V("de bedtijd", "the bedtime", "duh BET-teit"), V("de schermtijd", "the screen time", "duh SKHERM-teit"), V("mogen · niet mogen", "to be allowed · not allowed", "MOH-khuh"),
           V("straffen", "to punish", "STRAHF-fuh"), V("belonen", "to reward", "buh-LOH-nuh"), V("zelfstandig", "independent", "zelf-STAHN-dukh"),
           V("het consultatiebureau", "the baby and toddler clinic", "ut kon-suhl-TAAH-see-buu-roh"), V("het CJG", "the youth and family center", "ut say-yay-KHAY", "Centrum voor Jeugd en Gezin"), V("de ruzie", "the fight · argument", "duh RUU-zee")]),
    info("Opvoeden in Nederland", "Raising children in the Netherlands", paragraphs=[
      "Many Dutch parents give children a lot of freedom and expect them to be zelfstandig (independent) early: kids often cycle to school alone from about 9–10, and help in the house. Parents usually talk and explain instead of just giving orders — but there are clear rules too, like bedtime and screen time.",
      "The law: since 2007 the Civil Code (article 1:247) says parents may not use physical or mental violence or any other humiliating treatment in raising their children. So no hitting, also not a 'small slap'.",
      "Free advice: the consultatiebureau (for babies and toddlers up to 4: growth, vaccinations, sleep, food) and the CJG or wijkteam of your gemeente for questions about parenting.",
      "Every family has its own rules — there's no single 'Dutch way'. In this lesson you just learn the words to talk about it."],
      examples=[("Om acht uur moet ze naar bed.", "She has to go to bed at eight."), ("Hij mag een uur per dag gamen.", "He's allowed to game for an hour a day."), ("Na het eten helpen de kinderen met afruimen.", "After dinner the kids help clear the table.")]),
    text("Regels in huis", "Rules at home", [
      L("Hoe doen jullie dat met schermtijd?", "How do you handle screen time?", "Nadia"),
      L("Op schooldagen mag Fenna een half uur op de tablet, in het weekend een uur.", "On school days Fenna may use the tablet for half an hour, on weekends an hour.", "Erik"),
      L("En houdt ze zich daaraan?", "And does she stick to it?", "Nadia"),
      L("Meestal wel. We zetten een wekker. Als ze klaar is, gaat de tablet in de kast.", "Usually. We set an alarm. When she's done, the tablet goes in the cupboard.", "Erik"),
      L("Bij ons is bedtijd het grootste probleem. Lisa wil altijd nog één verhaaltje!", "With us, bedtime is the biggest problem. Lisa always wants one more story!", "Nadia"),
      L("Herkenbaar! Wij lezen samen tot half acht, dan is het licht uit.", "Sounds familiar! We read together until half past seven, then lights out.", "Erik")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Fenna mag op schooldagen een uur op de tablet.", False, "Fenna may use the tablet an hour on school days.", "Nee, een half uur.", "No, half an hour."),
      TF("Erik zet een wekker.", True, "Erik sets an alarm.", "Ja.", "Yes."),
      TF("Bij Nadia is bedtijd een probleem.", True, "At Nadia's, bedtime is a problem.", "Ja, Lisa wil nog een verhaaltje.", "Yes."),
      TF("Bij Erik gaat het licht om half negen uit.", False, "At Erik's, lights go out at 8:30.", "Nee, om half acht.", "No, 7:30."),
      TF("In Nederland mogen ouders hun kinderen slaan.", False, "In the Netherlands parents may hit their children.", "Nee, geweld in de opvoeding is verboden (sinds 2007).", "No, banned since 2007.")]),
    choice("Wat past?", "What fits?", [
      CH("Vragen over je baby (groei, vaccinaties):", ["het consultatiebureau", "de bso", "de politie"], 0, None, ("consultatiebureau.", "baby clinic.")),
      CH("Vragen over opvoeding van je kind van 9:", ["het CJG / wijkteam van de gemeente", "de tandarts", "de KvK"], 0, None, ("CJG.", "CJG.")),
      CH("Je kind doet iets goeds en krijgt een sticker. Je …", ["beloont", "straft", "verbiedt"], 0, None, ("belonen = reward.", "reward.")),
      CH("De tijd dat je kind naar bed moet:", ["de bedtijd", "de schermtijd", "de speeltijd"], 0, None, ("bedtijd.", "bedtime.")),
      CH("Een kind van 10 fietst alleen naar school. Het is …", ["zelfstandig", "verlegen", "verboden"], 0, None, ("zelfstandig.", "independent."))]),
    review([
      CH("Fenna ___ een half uur op de tablet. (11.5)", ["mag", "magt", "mogen"], 0, None, ("ze mag.", "mag.")),
      CH("Als ze klaar is, ___ de tablet in de kast. (14.8)", ["gaat", "de tablet gaat"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Half acht = … (6.15)", ["7:30", "8:30", "8:00"], 0, None, ("Een half uur voor acht.", "7:30.")),
      CH("De tablet ___ in de kast. (12.4: upright vs flat)", ["ligt", "hangt", "zit"], 0, None, ("Plat → ligt.", "ligt.")),
      CH("Ik denk ___ regels belangrijk zijn. (16.5)", ["dat", "of"], 0, None, ("dat.", "dat."))]),
    say([("Say what time your child has to go to bed.", "Mijn kind moet om … naar bed."), ("Say how much screen time is allowed.", "Hij mag … per dag op de tablet."), ("Say where you can ask for parenting advice.", "Ik kan advies vragen bij het CJG.")]),
  ])

# ---------------------------------------------------------------- 16.8
lessons["t16-08"] = dict(number="16.8", nl="Een nieuwe tas, een groot huis", en="Adjectives: with or without -e",
  goals=["Know the full rule for adding -e to an adjective", "No -e only with: een + het-word (singular), or an adjective after the noun", "Spell the -e forms right (groot → grote, wit → witte)"],
  sections=[
    info("Wanneer -e?", "When -e?", tableNl=True, table=[
      ["", "de-woord", "het-woord"], ["de / het / deze / die / mijn …", "de nieuwe tas", "het nieuwe huis"], ["een", "een nieuwe tas", "een nieuw huis (geen -e!)"],
      ["geen lidwoord, meervoud", "nieuwe tassen", "nieuwe huizen"], ["na het werkwoord", "De tas is nieuw.", "Het huis is nieuw."]], paragraphs=[
      "You met this in 3.7 and 6.5. Here's the full rule: an adjective BEFORE a noun gets -e … except with een (or geen, elk, veel) + a singular het-word: een groot huis, geen warm water.",
      "Without an article in the singular: de-words get -e (lekkere koffie), het-words don't (lekker brood).",
      "AFTER the noun (with zijn, worden, blijven, lijken) there's never an -e: Het huis is groot. Mijn tas wordt oud.",
      "Spelling (12.10 rules): groot → grote (open syllable, one o), wit → witte (short vowel: double t), lief → lieve (f → v), grijs → grijze (s → z). Words ending in -en don't change: open → een open deur. Materials ending in -en neither: een houten stoel."],
      examples=[("een nieuwe schooltas", "a new school bag"), ("een groot schoolplein", "a big schoolyard"), ("De kinderen zijn blij.", "The children are happy.")]),
    text("Spullen voor het nieuwe schooljaar", "Things for the new school year", [
      L("Lisa heeft een nieuwe tas nodig. Haar oude tas is kapot.", "Lisa needs a new bag. Her old bag is broken."),
      L("Ze wil een blauwe tas met een groot vak voor haar boeken.", "She wants a blue bag with a big compartment for her books."),
      L("Sami heeft een klein bekertje en een rood broodtrommeltje gekregen.", "Sami got a small cup and a red lunchbox."),
      L("Op het nieuwe schoolplein staat een hoog klimrek. De kinderen zijn er heel blij mee.", "On the new schoolyard there's a tall climbing frame. The children are very happy with it."),
      L("Het lokaal van groep 5 is licht en ruim, met grote ramen.", "The groep 5 classroom is light and spacious, with big windows.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lisa's oude tas is kapot.", True, "Lisa's old bag is broken.", "Ja.", "Yes."),
      TF("Lisa wil een rode tas.", False, "Lisa wants a red bag.", "Nee, een blauwe.", "No, a blue one."),
      TF("Het klimrek is hoog.", True, "The climbing frame is tall.", "Ja.", "Yes."),
      TF("Het lokaal heeft kleine ramen.", False, "The classroom has small windows.", "Nee, grote ramen.", "No, big ones.")]),
    choice("Met of zonder -e?", "With or without -e?", [
      CH("een ___ huis (groot)", ["groot", "grote"], 0, None, ("een + het-woord → geen -e.", "een + het → no -e.")),
      CH("de ___ juf (nieuw)", ["nieuwe", "nieuw"], 0, None, ("de → -e.", "de → -e.")),
      CH("een ___ fiets (zwart)", ["zwarte", "zwart"], 0, None, ("de fiets → een zwarte fiets.", "de-word → -e.")),
      CH("Het boek is ___. (dik)", ["dik", "dikke"], 0, None, ("Na het werkwoord → geen -e.", "After the verb → no -e.")),
      CH("___ kinderen (blij)", ["blije", "blij"], 0, None, ("Meervoud → -e.", "Plural → -e.")),
      CH("het ___ lokaal (licht)", ["lichte", "licht"], 0, None, ("het → -e.", "het → -e.")),
      CH("een ___ meisje (lief)", ["lief", "lieve"], 0, None, ("het meisje (-je = het) → geen -e.", "-je = het → no -e.")),
      CH("___ koffie (warm)", ["warme", "warm"], 0, None, ("de koffie, zonder lidwoord → -e.", "de-word → -e."))]),
    conj([("een ___ tas (wit)", "wit", "witte", "a white bag", "korte klank: dubbele t", "Double t."),
          ("de ___ jongen (lief)", "lief", "lieve", "the sweet boy", "f → v", "f → v."),
          ("een ___ jas (grijs)", "grijs", "grijze", "a gray coat", "s → z", "s → z."),
          ("het ___ raam (groot)", "groot", "grote", "the big window", "open lettergreep: één o", "One o.")], title="Schrijf het goed", en="Spell it right"),
    review([
      CH("Lisa zit in groep 5. Dat is ongeveer … (16.1)", ["US 3rd grade", "US 5th grade", "kindergarten"], 0, None, ("Groep 3 ≈ first grade, dus groep 5 ≈ third grade.", "About 3rd grade.")),
      CH("Is het kind een de- of een het-woord? (12.10)", ["het", "de"], 0, None, ("het kind.", "het.")),
      CH("Het lokaal is ___ dan vorig jaar. (13.11: groot)", ["groter", "grootter", "grotest"], 0, None, ("groot → groter.", "groter.")),
      CH("Sami ___ een beker gekregen. (14.4)", ["heeft", "is"], 0, None, ("krijgen → hebben.", "heeft.")),
      CH("___ tas is van Lisa. (11.9: this, de-word)", ["Deze", "Dit"], 0, None, ("de tas → deze.", "deze."))]),
    say([("Describe your bag.", "Ik heb een … tas."), ("Describe your house with een.", "Ik woon in een … huis."), ("Say: The children are happy.", "De kinderen zijn blij.")]),
  ])

# ---------------------------------------------------------------- 16.9
lessons["t16-09"] = dict(number="16.9", nl="Feest op school", en="Celebrations at school: birthdays and Sinterklaas",
  goals=["Know the Dutch custom of trakteren (treating the class) on a birthday", "Know the basics of Sinterklaas (December 5) at school", "Talk about celebrations and compare with the US"],
  sections=[
    vocab([V("jarig zijn", "to have your birthday", "YAAH-rukh zein"), V("trakteren", "to treat (others)", "trahk-TAY-ruh"), V("de traktatie", "the treat", "duh trahk-TAAH-see"),
           V("de verjaardag", "the birthday", "duh vur-YAAHR-dahkh"), V("zingen", "to sing", "ZING-uh"), V("Sinterklaas", "Saint Nicholas", "sin-tur-KLAAHS"),
           V("pakjesavond", "gift evening (Dec. 5)", "PAHK-yus-aah-vont"), V("de schoen zetten", "to put out your shoe", "duh SKHOON ZET-tuh"), V("het surprise", "the crafted gift with a poem", "ut suhr-PREE-zuh"),
           V("het gedicht", "the poem", "ut khuh-DIKHT"), V("de pepernoten", "small spiced cookies", "duh PAY-pur-noh-tuh"), V("de lootjes trekken", "to draw names (secret gift)", "duh LOHT-yus TREK-kuh")]),
    info("Feesten op school", "Celebrations at school", paragraphs=[
      "Birthdays: in the Netherlands the birthday child brings a treat for the class (trakteren) — often something small and healthy-ish: fruit, crackers, a little toy. The class sings, and the child gets to wear a crown. Check the school's rules (many schools prefer healthy treats).",
      "Sinterklaas: the most important children's celebration. In mid-November Sinterklaas 'arrives' by boat; children put out their shoe (de schoen zetten) and find small gifts or sweets. On December 5 (pakjesavond) there are presents. At school there's a party; older children draw names (lootjes trekken) and make a surprise with a poem.",
      "Christmas comes after that, separately — so December has two celebrations!",
      "Compare: US kids also bring birthday treats sometimes, but Dutch trakteren is almost a rule. Sinterklaas is a bit like Santa, but on December 5 and with poems."],
      examples=[("Lisa is morgen jarig. Ze trakteert op fruitspiesjes.", "Lisa's birthday is tomorrow. She's treating the class to fruit skewers."), ("Gefeliciteerd met je verjaardag!", "Happy birthday!"), ("Wij hebben lootjes getrokken.", "We drew names.")]),
    text("Een berichtje van school", "A message from school", [
      L("Beste ouders,", "Dear parents,"),
      L("Is uw kind binnenkort jarig? Dan mag het trakteren. Wij vragen u om een kleine, gezonde traktatie, bijvoorbeeld fruit of rozijntjes.", "Is your child's birthday coming up? Then they may treat the class. We ask for a small, healthy treat, for example fruit or raisins."),
      L("Op 4 december vieren we Sinterklaas op school. De groepen 1 tot en met 4 krijgen bezoek van de Sint.", "On December 4 we celebrate Sinterklaas at school. Groepen 1 through 4 get a visit from the Sint."),
      L("De groepen 5 tot en met 8 hebben lootjes getrokken. Het cadeautje mag maximaal € 5 kosten. Vergeet het gedicht niet!", "Groepen 5 through 8 have drawn names. The gift may cost at most €5. Don't forget the poem!"),
      L("Die dag is school om 12.00 uur uit.", "That day school ends at noon.")],
      "A made-up message."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De school vraagt een gezonde traktatie.", True, "The school asks for a healthy treat.", "Ja, bijvoorbeeld fruit.", "Yes."),
      TF("Het Sinterklaasfeest op school is op 5 december.", False, "The school's Sinterklaas party is on December 5.", "Nee, op 4 december.", "No, the 4th."),
      TF("Groep 6 krijgt bezoek van de Sint.", False, "Groep 6 gets a visit from the Sint.", "Nee, groep 1 tot en met 4.", "No, groepen 1–4."),
      TF("Het cadeautje mag € 10 kosten.", False, "The gift may cost €10.", "Nee, maximaal € 5.", "No, max €5."),
      TF("Die dag is school om 12 uur uit.", True, "That day school ends at noon.", "Ja.", "Yes.")]),
    choice("Wat past?", "What fits?", [
      CH("Je kind is jarig en neemt iets lekkers mee voor de klas. Het …", ["trakteert", "trekt lootjes", "zet de schoen"], 0, None, ("trakteren.", "treat.")),
      CH("Pakjesavond is op …", ["5 december", "25 december", "31 december"], 0, None, ("5 december.", "December 5.")),
      CH("Een zelfgemaakt cadeau met een gedicht:", ["een surprise", "een traktatie", "een rapport"], 0, None, ("surprise.", "surprise.")),
      CH("Iedereen trekt een naam en koopt een cadeautje voor die persoon:", ["lootjes trekken", "trakteren", "zingen"], 0, None, ("lootjes trekken.", "draw names.")),
      CH("Wat zeg je tegen een jarige?", ["Gefeliciteerd!", "Beterschap!", "Sterkte!"], 0, None, ("Gefeliciteerd.", "Congratulations."))]),
    review([
      CH("Lisa is morgen ___. (12.9)", ["jarig", "verjaardag", "feest"], 0, None, ("jarig zijn.", "jarig.")),
      CH("Wij ___ lootjes getrokken. (14.4)", ["hebben", "zijn"], 0, None, ("trekken → hebben.", "hebben.")),
      CH("een ___ traktatie (gezond, de-woord) (16.8)", ["gezonde", "gezond"], 0, None, ("de-woord → -e.", "-e.")),
      CH("12.00 uur = … (6.15)", ["noon", "midnight", "2 p.m."], 0, None, ("12.00 = 12 uur 's middags.", "noon.")),
      CH("Ik denk ___ ze het cadeau leuk vindt. (16.5)", ["dat", "of", "als"], 0, None, ("dat.", "dat."))]),
    say([("Wish someone a happy birthday.", "Gefeliciteerd met je verjaardag!"), ("Say what your child is bringing as a treat.", "Mijn kind trakteert op …"), ("Say when pakjesavond is.", "Pakjesavond is op 5 december.")]),
  ])

# ---------------------------------------------------------------- 16.10
lessons["t16-10"] = dict(number="16.10", nl="Mijn diploma", en="Your education and getting a foreign diploma evaluated",
  goals=["Talk about your own education: what, where, which diploma", "Know that IDW (Nuffic and SBB) compares foreign diplomas with Dutch ones", "Know the difference between diplomawaardering and beroepserkenning"],
  sections=[
    vocab([V("de opleiding", "the education · program", "duh OP-ley-ding"), V("studeren", "to study (at college/university)", "stuu-DAY-ruh"), V("afstuderen", "to graduate", "AHF-stuu-day-ruh"),
           V("het diploma", "the diploma", "ut dee-PLOH-mah"), V("de bachelor · de master", "the bachelor's · master's", "duh BEH-tsuh-lur · duh MAHS-tur"), V("de diplomawaardering", "the credential evaluation", "duh dee-PLOH-mah-vaahr-duh-ring"),
           V("vergelijkbaar met", "comparable to", "vur-khuh-LEIK-baahr met"), V("de beroepserkenning", "professional recognition", "duh buh-ROOPS-ur-ken-ning"), V("het beroep", "the profession", "ut buh-ROOP"),
           V("legaliseren", "to legalize (a document)", "lay-khah-lee-ZAY-ruh"), V("aanvragen", "to apply for", "AAHN-vraah-khuh"), V("het niveau", "the level", "ut nee-VOH")]),
    info("Een buitenlands diploma", "A foreign diploma", paragraphs=[
      "A diplomawaardering (credential evaluation) describes which Dutch diploma your foreign diploma is comparable to. Nuffic (secondary and higher education) and SBB (vmbo/mbo level) make them; you apply via IDW (Internationale Diplomawaardering). It usually takes at least 6 weeks.",
      "Do you need one? For a job it's advice for the employer — only needed if the employer asks for it. For studying here, the school or university often arranges it for you.",
      "Some professions are protected (gereglementeerd): doctors, nurses, teachers, lawyers … For those you need beroepserkenning (professional recognition) — a diplomawaardering isn't enough.",
      "Sometimes you need a legalized diploma (an official stamp from the country that issued it) — check what the organization asks for."],
      examples=[("Ik heb in Amerika gestudeerd.", "I studied in America."), ("Mijn diploma is vergelijkbaar met een hbo-bachelor.", "My diploma is comparable to an hbo bachelor's."), ("Ik heb een diplomawaardering aangevraagd.", "I've applied for a credential evaluation.")]),
    text("Taylor vertelt", "Taylor tells", [
      L("Ik heb grafisch ontwerp gestudeerd aan een universiteit in Ohio. In 2018 ben ik afgestudeerd.", "I studied graphic design at a university in Ohio. I graduated in 2018."),
      L("Toen ik in Nederland kwam, wist ik niet wat mijn diploma hier waard was.", "When I came to the Netherlands, I didn't know what my diploma was worth here."),
      L("Ik heb via IDW een diplomawaardering aangevraagd. Na zeven weken kreeg ik de brief.", "I applied for a credential evaluation via IDW. After seven weeks I got the letter."),
      L("Mijn bachelor is vergelijkbaar met een Nederlandse bachelor op universitair niveau.", "My bachelor's is comparable to a Dutch bachelor's at university level."),
      L("Voor mijn werk als ontwerper heb ik geen beroepserkenning nodig. Dat is alleen voor beschermde beroepen.", "For my work as a designer I don't need professional recognition. That's only for protected professions.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft in Ohio gestudeerd.", True, "Taylor studied in Ohio.", "Ja, grafisch ontwerp.", "Yes."),
      TF("Taylor is in 2020 afgestudeerd.", False, "Taylor graduated in 2020.", "Nee, in 2018.", "No, 2018."),
      TF("De diplomawaardering duurde zeven weken.", True, "The evaluation took seven weeks.", "Ja.", "Yes."),
      TF("Taylor heeft beroepserkenning nodig.", False, "Taylor needs professional recognition.", "Nee, ontwerper is geen beschermd beroep.", "No.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Waar vraag je een diplomawaardering aan?", ["via IDW (Nuffic en SBB)", "bij de huisarts", "bij de KvK"], 0, None, ("IDW.", "IDW.")),
      CH("Een verpleegkundige uit het buitenland wil hier werken. Wat heeft zij nodig?", ["beroepserkenning", "alleen een cv", "een rijbewijs"], 0, None, ("Beschermd beroep → beroepserkenning.", "Protected profession.")),
      CH("Is een diplomawaardering voor een gewone baan verplicht?", ["Nee, alleen als de werkgever erom vraagt", "Ja, altijd"], 0, None, ("Het is een advies.", "It's advice.")),
      CH("'Vergelijkbaar met' betekent:", ["comparable to", "better than", "the same as"], 0, None, ("vergelijkbaar = comparable.", "comparable."))]),
    review([
      CH("In 2018 ___ ik afgestudeerd. (13.5)", ["ben", "heb"], 0, None, ("afstuderen → zijn (verandering).", "ben.")),
      CH("Toen ik in Nederland ___, … (15.8: komen)", ["kwam", "komde", "gekomen"], 0, None, ("komen → kwam.", "kwam.")),
      CH("Ik wist niet ___ mijn diploma waard was. (16.5)", ["wat", "dat", "als"], 0, None, ("Vraagwoord-bijzin.", "what.")),
      CH("Ik ___ via IDW een waardering aangevraagd. (14.4)", ["heb", "ben"], 0, None, ("aanvragen → hebben.", "heb.")),
      CH("Ik heb mijn diploma ___ voor mijn cv. (14.2: nodig)", ["nodig", "nodige", "noodzakelijk is"], 0, None, ("nodig hebben.", "nodig."))]),
    say([("Say what you studied and where.", "Ik heb … gestudeerd in …"), ("Say when you graduated.", "Ik ben in … afgestudeerd."), ("Ask where you can get your diploma evaluated.", "Waar kan ik mijn diploma laten waarderen?")]),
  ])

# ---------------------------------------------------------------- 16.11
lessons["t16-11"] = dict(number="16.11", nl="Informatie, situatie, universiteit", en="Sounds and spelling: -tie, -sie, -teit",
  uitspraak="medeklinkers",
  goals=["Say -tie as 'see' (or 'tsee'): informatie", "Say -sie as 'see' and -teit as 'teit'", "Know that these words come from French/Latin and are often like English"],
  sections=[
    info("-tie, -sie, -teit", "-tie, -sie, -teit", tableNl=True, table=[
      ["schrijf je", "zeg je", "voorbeelden", "Engels"], ["-tie", "-(t)see", "informatie, situatie, politie, traktatie", "-tion"], ["-sie", "-see", "televisie, versie, discussie", "-sion"],
      ["-teit", "-teit (klemtoon!)", "universiteit, kwaliteit, activiteit, nationaliteit", "-ty"]], paragraphs=[
      "Many words with -tion/-sion/-ty in English have -tie/-sie/-teit in Dutch: information → informatie, version → versie, university → universiteit.",
      "-tie usually sounds like 'tsee' or 'see': informatie = in-for-MAAH-tsee. After s it's a clear 'tie': kwestie = KWES-tee.",
      "-teit always gets the stress: uu-nee-ver-see-TEIT, kwah-lee-TEIT. It's a de-word: de universiteit.",
      "-tie and -sie words are de-words too, with plural -s: de situatie → de situaties, de versie → de versies."]),
    repeat([("informatie", "information"), ("situatie", "situation"), ("politie", "police"), ("traktatie", "treat"), ("televisie", "television"),
            ("discussie", "discussion"), ("universiteit", "university"), ("kwaliteit", "quality"), ("activiteit", "activity"), ("nationaliteit", "nationality")]),
    choice("Wat is het Nederlandse woord?", "What's the Dutch word?", [
      CH("information", ["informatie", "informasie", "informatiet"], 0, None, ("-tion → -tie.", "-tie.")),
      CH("television", ["televisie", "televitie", "televisjon"], 0, None, ("-sion → -sie.", "-sie.")),
      CH("quality", ["kwaliteit", "kwalitie", "qualiteit"], 0, None, ("-ty → -teit, qu → kw.", "-teit.")),
      CH("activity", ["activiteit", "activitie", "aktiviteit"], 0, None, ("activiteit.", "activiteit.")),
      CH("Waar is de klemtoon in 'universiteit'?", ["op -teit", "op uni-", "op -ver-"], 0, None, ("-teit krijgt altijd klemtoon.", "On -teit."))]),
    choice("Meervoud", "Plural", [
      CH("de situatie → twee …", ["situaties", "situatien", "situatie's"], 0, None, ("-ie → -s.", "-s.")),
      CH("de universiteit → twee …", ["universiteiten", "universiteits", "universiteit's"], 0, None, ("-teit → -en.", "-en.")),
      CH("de versie → twee …", ["versies", "versien", "versie's"], 0, None, ("-s.", "-s."))]),
    listen("Welk woord hoor je?", "Which word do you hear?", [
      ("activiteit", ["activiteit", "actie", "actief"], 0), ("informatie", ["informatie", "formulier", "informeel"], 0), ("nationaliteit", ["nationaliteit", "nationaal", "natie"], 0), ("discussie", ["discussie", "dictee", "diploma"], 0)]),
    spell([("politie", "police"), ("televisie", "television"), ("kwaliteit", "quality")]),
    say([("Say your nationality.", "Mijn nationaliteit is Amerikaans."), ("Ask for information.", "Mag ik wat informatie?"), ("Say where you studied (university).", "Ik heb aan de universiteit gestudeerd.")]),
  ])

# ---------------------------------------------------------------- 16.12
lessons["t16-12"] = dict(number="16.12", nl="Waar staat het werkwoord?", en="Verb positions: an overview",
  goals=["Review all verb positions you know: place 2, inversion, two verbs, perfect tense", "See the difference between main clauses and clauses with omdat/als/dat/of", "Build longer sentences correctly"],
  sections=[
    info("Alle regels op een rij", "All the rules in a row", tableNl=True, table=[
      ["zin", "regel", "voorbeeld"], ["hoofdzin", "werkwoord op plaats 2", "Lisa gaat morgen naar school."], ["inversie (11.2)", "iets anders op 1 → werkwoord 2, onderwerp 3", "Morgen gaat Lisa naar school."],
      ["twee werkwoorden (11.5)", "tweede werkwoord aan het eind", "Lisa wil morgen naar school gaan."], ["voltooide tijd (11.11, 13.5)", "deelwoord aan het eind", "Lisa is gisteren naar school gegaan."],
      ["scheidbaar (11.3)", "stukje aan het eind", "Lisa staat om zeven uur op."], ["vraag", "werkwoord op 1 (of na het vraagwoord)", "Gaat Lisa morgen? · Wanneer gaat Lisa?"],
      ["bijzin: omdat, als, dat, of, wanneer … (13.8, 14.8, 16.5)", "ALLE werkwoorden aan het eind", "… omdat Lisa morgen naar school wil gaan."], ["bijzin eerst", "dan werkwoord – onderwerp", "Als het regent, gaat Lisa met de bus."]], paragraphs=[
      "Main clause: the conjugated verb is ALWAYS in place 2 (place 1 can be the subject, a time, a place, or a whole clause).",
      "Other verbs (infinitive, participle, separable part) go to the end of the main clause.",
      "In a subordinate clause (after omdat, als, dat, of, question words, toen …) the conjugated verb ALSO goes to the end — all verbs together.",
      "en, maar, want, of (or) don't change anything; dus can cause inversion (14.6)."]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Morgen ga ik naar de ouderavond.", "Morgen ik ga naar de ouderavond."], 0, None, ("Inversie.", "Inversion.")),
      CH(None, ["Ik ben gisteren naar school gefietst.", "Ik ben gefietst gisteren naar school."], 0, None, ("Deelwoord aan het eind.", "Participle at the end.")),
      CH(None, ["Ik denk dat Lisa morgen wil komen.", "Ik denk dat Lisa wil morgen komen."], 0, None, ("Bijzin: alles aan het eind.", "All verbs at the end.")),
      CH(None, ["Als ik klaar ben, bel ik je op.", "Als ik ben klaar, ik bel je op."], 0, None, ("als … ben, bel ik … op.", "Verb end + inversion.")),
      CH(None, ["Waarom ben je niet gekomen?", "Waarom je bent niet gekomen?"], 0, None, ("Vraag: werkwoord na het vraagwoord.", "Verb after the question word.")),
      CH(None, ["Ik kom niet, want ik ben ziek.", "Ik kom niet, want ben ik ziek."], 0, None, ("want: gewone volgorde.", "Normal order after want."))]),
    order([(["morgen", "moet", "Lisa", "vroeg", "opstaan"], "Morgen moet Lisa vroeg opstaan.", "Tomorrow Lisa has to get up early."),
           (["ik", "weet", "niet", "of", "de", "juf", "er", "morgen", "is"], "Ik weet niet of de juf er morgen is.", "I don't know if the teacher is there tomorrow."),
           (["omdat", "het", "regende", "zijn", "we", "thuisgebleven"], "Omdat het regende zijn we thuisgebleven.", "Because it rained, we stayed home."),
           (["gisteren", "heb", "ik", "de", "juf", "gebeld"], "Gisteren heb ik de juf gebeld.", "Yesterday I called the teacher."),
           (["als", "je", "vragen", "hebt", "kun", "je", "het", "Taalhuis", "bellen"], "Als je vragen hebt kun je het Taalhuis bellen.", "If you have questions, you can call the Taalhuis.")]),
    conj([("Gisteren ___ ik naar de ouderavond ___. (gaan, voltooid)", "gaan", "ben gegaan", "Yesterday I went to the parents' evening.", "ben … gegaan", "ben … gegaan"),
          ("Ik denk dat Lisa morgen ___. (meegaan)", "meegaan", "meegaat", "I think Lisa is coming along tomorrow.", "Bijzin: meegaat aan het eind, samen", "Rejoins at the end."),
          ("Morgen ___ Sami om zeven uur ___. (opstaan)", "opstaan", "staat op", "Tomorrow Sami gets up at seven.", "staat … op", "staat … op.")], title="Vul in", en="Fill in"),
    review([
      CH("En, maar, want, of: verandert de volgorde? (14.6)", ["Nee", "Ja"], 0, None, ("Nee.", "No.")),
      CH("Na dus: … (14.6)", ["vaak inversie", "werkwoord aan het eind"], 0, None, ("dus + inversie.", "Inversion.")),
      CH("om … te + infinitief aan het eind (14.11):", ["Ik spaar om een fiets te kopen.", "Ik spaar om te kopen een fiets."], 0, None, ("te kopen aan het eind.", "At the end.")),
      CH("Toen ik klein ___, … (15.8: zijn)", ["was", "ben", "waren"], 0, None, ("ik was.", "was.")),
      CH("Ik zie ___ morgen. (15.11: him)", ["hem", "het", "die"], 0, None, ("hem = him.", "hem."))]),
    say([("Say what you did yesterday, starting with Gisteren.", "Gisteren heb ik …"), ("Say why you're learning Dutch with omdat.", "Ik leer Nederlands, omdat …"), ("Say what you'll do if it rains, starting with Als.", "Als het regent, …")]),
  ])

# ---------------------------------------------------------------- 16.13
lessons["t16-13"] = dict(number="16.13", nl="Luisteren: een gesprek op school", en="Listening: a talk at school",
  goals=["Follow a conversation between a parent and a mentor", "Catch the problem, the plan and the next appointment", "Review all of Thema 16"],
  sections=[
    vocab([V("de mentor", "the class teacher (secondary)", "duh MEN-tor"), V("het huiswerk", "the homework", "ut HOWS-verk"), V("de planner", "the planner (agenda)", "duh PLEN-nur"),
           V("achterlopen", "to fall behind", "AHKH-tur-loh-puh"), V("de cijfers", "the grades", "duh SEI-furs"), V("afspreken", "to agree · arrange", "AHF-spray-kuh")]),
    text("Bij de mentor", "With the mentor", [
      L("Goedemiddag, mevrouw Bakker. Fijn dat u kon komen. Het gaat over Yara, de nicht die bij u woont.", "Good afternoon, Mrs. Bakker. Glad you could come. It's about Yara, the niece who lives with you.", "mentor meneer Kramer"),
      L("Ja, ik maak me een beetje zorgen. Ze is vaak moe.", "Yes, I'm a bit worried. She's often tired.", "Nadia"),
      L("Ik zie dat ook. Haar cijfers voor wiskunde en Engels zijn goed, maar ze loopt achter met huiswerk.", "I see that too. Her grades for math and English are good, but she's falling behind with homework.", "mentor meneer Kramer"),
      L("Ze zegt dat ze te veel moet doen. Ze werkt ook twee avonden in de supermarkt.", "She says she has too much to do. She also works two evenings at the supermarket.", "Nadia"),
      L("Dat begrijp ik. Ik stel voor dat ze elke week haar planner met mij bespreekt. Dan maken we samen een planning.", "I understand. I suggest she goes over her planner with me every week. Then we make a schedule together.", "mentor meneer Kramer"),
      L("Goed idee. En als het dan nog niet beter gaat?", "Good idea. And if it's still not better then?", "Nadia"),
      L("Dan praten we over zes weken opnieuw. Ik stuur u een uitnodiging per mail.", "Then we'll talk again in six weeks. I'll send you an invitation by e-mail.", "mentor meneer Kramer")],
      "A made-up conversation."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Yara is de dochter van Nadia.", False, "Yara is Nadia's daughter.", "Nee, haar nicht.", "No, her niece."),
      TF("Yara is vaak moe.", True, "Yara is often tired.", "Ja.", "Yes."),
      TF("Haar cijfers voor wiskunde zijn slecht.", False, "Her math grades are bad.", "Nee, goed.", "No, good."),
      TF("Yara werkt twee avonden in de supermarkt.", True, "Yara works two evenings at the supermarket.", "Ja.", "Yes."),
      TF("Ze praten over zes weken opnieuw.", True, "They'll talk again in six weeks.", "Ja.", "Yes.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("Ik maak me een beetje zorgen.", ["Ik maak me een beetje zorgen.", "Ik maak me geen zorgen.", "Ik maak het een beetje beter."], 0),
      ("ze loopt achter met huiswerk", ["ze loopt achter met huiswerk", "ze loopt voor met huiswerk", "ze loopt naar huis"], 0),
      ("Dan praten we over zes weken opnieuw.", ["Dan praten we over zes weken opnieuw.", "Dan praten we over zes dagen opnieuw.", "Dan praten we niet meer."], 0)]),
    review([
      CH("Na groep 8 gaan kinderen naar de … (16.1)", ["middelbare school", "basisschool"], 0, None, ("middelbare school.", "secondary school.")),
      CH("Leerplicht: van … (16.2)", ["5 tot 16 jaar", "4 tot 12 jaar"], 0, None, ("5–16.", "5–16.")),
      CH("De ouderbijdrage is … (16.3)", ["vrijwillig", "verplicht"], 0, None, ("vrijwillig.", "voluntary.")),
      CH("Ik denk dat ze te moe ___. (16.5)", ["is", "zijn", "ben"], 0, None, ("ze is, aan het eind.", "is.")),
      CH("Geweld in de opvoeding is … (16.7)", ["verboden", "toegestaan"], 0, None, ("verboden sinds 2007.", "banned.")),
      CH("een ___ huis (groot) (16.8)", ["groot", "grote"], 0, None, ("een + het → geen -e.", "no -e.")),
      CH("Pakjesavond is op … (16.9)", ["5 december", "25 december"], 0, None, ("5 december.", "Dec 5.")),
      CH("de universiteit: waar is de klemtoon? (16.11)", ["-teit", "uni-"], 0, None, ("-teit.", "-teit."))], title="Herhaling Thema 16", en="Review of Theme 16"),
    say([("Say you're a bit worried about your child.", "Ik maak me een beetje zorgen over mijn kind."), ("Ask what you can do together.", "Wat kunnen we samen doen?"), ("Ask when you'll talk again.", "Wanneer praten we weer?")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
