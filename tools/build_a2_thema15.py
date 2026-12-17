"""A2 · Thema 15 "Instanties en geld" — lessons t15-01 … t15-13 (reference generator; edit the JSON directly afterwards).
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

# ---------------------------------------------------------------- 15.1
lessons["t15-01"] = dict(number="15.1", nl="Aan de balie van de gemeente", en="At the municipality: appointments, ID and your driver's license",
  goals=["Make an appointment at the gemeente and say what you need", "Know what the gemeente does: BRP, passport/ID card, driver's license", "Know the rule for a US driver's license: 185 days, then a Dutch one"],
  sections=[
    vocab([V("de balie", "the counter · desk", "duh BAAH-lee"), V("het gemeentehuis", "the town hall", "ut khuh-MAYN-tuh-hows"), V("de identiteitskaart (ID-kaart)", "the ID card", "duh ee-den-tee-TEITS-kaahrt"),
           V("het paspoort", "the passport", "ut PAHS-pohrt"), V("het rijbewijs", "the driver's license", "ut REI-buh-veis"), V("aanvragen", "to apply for", "AAHN-vraah-khuh"),
           V("ophalen", "to pick up", "OP-haah-luh"), V("de pasfoto", "the passport photo", "duh PAHS-foh-toh"), V("omwisselen", "to exchange", "OM-vis-suh-luh"),
           V("het uittreksel", "the extract (official copy)", "ut OWT-trek-sul"), V("geldig · verlopen", "valid · expired", "KHEL-dukh · vur-LOH-puh"), V("legitimeren", "to show ID", "lay-khee-tee-MAY-ruh")]),
    info("Wat regel je bij de gemeente?", "What do you arrange at the municipality?", paragraphs=[
      "The gemeente (municipality) keeps the BRP — your registration and address (12.11). It also issues Dutch passports and ID cards, extracts from the BRP (uittreksel), and driver's licenses. For most things you make an afspraak (appointment) online first.",
      "In the Netherlands everyone 14 and older must be able to show a valid ID when asked (legitimatieplicht) — a passport, ID card, residence permit or Dutch driver's license.",
      "A driver's license from outside the EU/EFTA (like a US one) is valid for only 185 days after you start living here. After that you need a Dutch license. You can only exchange it without exams if your country is on the RDW's list (or with the 30% ruling for knowledge migrants); the US isn't on it, so most Americans take the CBR theory and practical exams. Tip: the theory page on this site helps with that!"],
      examples=[("Ik wil een afspraak maken voor een uittreksel.", "I'd like to make an appointment for an extract."), ("Is mijn rijbewijs nog geldig?", "Is my driver's license still valid?"), ("Wanneer kan ik mijn paspoort ophalen?", "When can I pick up my passport?")]),
    text("Aan de balie", "At the desk", [
      L("Goedemorgen, waarmee kan ik u helpen?", "Good morning, how can I help you?", "medewerker"),
      L("Goedemorgen. Ik heb een afspraak om tien over tien. Ik heb een uittreksel uit de BRP nodig voor mijn werk.", "Good morning. I have an appointment at ten past ten. I need an extract from the BRP for my job.", "Taylor"),
      L("Mag ik uw paspoort zien? … Dank u. Dat kost € 16,10. U kunt pinnen.", "May I see your passport? … Thank you. That's €16.10. You can pay by card.", "medewerker"),
      L("En nog een vraag: ik heb een Amerikaans rijbewijs. Kan ik dat hier omwisselen?", "And another question: I have an American driver's license. Can I exchange it here?", "Taylor"),
      L("Hoe lang woont u al in Nederland?", "How long have you lived in the Netherlands?", "medewerker"),
      L("Een jaar.", "A year.", "Taylor"),
      L("Dan mag u er al een tijd niet meer mee rijden. Een Amerikaans rijbewijs kunt u meestal niet omwisselen. U moet dan examen doen bij het CBR.", "Then you haven't been allowed to drive with it for a while. You usually can't exchange an American license. You'll have to take the CBR exam.", "medewerker")],
      "The price in this dialogue is made up — fees differ per gemeente and per year."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft geen afspraak.", False, "Taylor has no appointment.", "Nee, om tien over tien.", "No, at 10:10."),
      TF("Taylor heeft een uittreksel nodig voor het werk.", True, "Taylor needs an extract for work.", "Ja.", "Yes."),
      TF("Taylor kan met de pinpas betalen.", True, "Taylor can pay by card.", "Ja: U kunt pinnen.", "Yes."),
      TF("Taylor mag nog met het Amerikaanse rijbewijs rijden.", False, "Taylor may still drive with the US license.", "Nee, na 185 dagen niet meer.", "No, not after 185 days."),
      TF("Taylor moet waarschijnlijk examen doen bij het CBR.", True, "Taylor probably has to take the CBR exam.", "Ja.", "Yes.")]),
    choice("Wat past?", "What fits?", [
      CH("Hoe lang mag je met een rijbewijs van buiten de EU rijden als je hier woont?", ["185 dagen", "10 jaar", "altijd"], 0, None, ("185 dagen.", "185 days.")),
      CH("Wie houdt je adres bij in de BRP?", ["de gemeente", "de bank", "de huisarts"], 0, None, ("De gemeente.", "The municipality.")),
      CH("Je paspoort is niet meer geldig. Het is …", ["verlopen", "verloren", "verhuisd"], 0, None, ("verlopen = expired.", "expired.")),
      CH("Iemand vraagt: 'Kunt u zich legitimeren?' Je laat zien:", ["je paspoort of ID-kaart", "je loonstrook", "je pinpas"], 0, None, ("Een geldig identiteitsbewijs.", "Valid ID."))]),
    review([
      CH("Om tien over tien = … (6.12)", ["10:10", "9:50", "10:50"], 0, None, ("tien over tien.", "10:10.")),
      CH("Hoe lang woont u ___ in Nederland? (11.1)", ["al", "sinds", "geleden"], 0, None, ("al.", "al.")),
      CH("Ik heb mijn verhuizing ___. (12.11)", ["doorgegeven", "doorgegeefd", "gedoorgeven"], 0, None, ("door + ge + geven.", "doorgegeven.")),
      CH("Ik wil een afspraak maken ___ een paspoort aan te vragen. (14.11)", ["om", "omdat", "voor"], 0, None, ("om … te.", "om.")),
      CH("Als je hier woont, ___ je een Nederlands rijbewijs nodig. (14.8)", ["heb", "je hebt"], 0, None, ("Na als-bijzin: werkwoord.", "Verb first."))]),
    say([("Say you have an appointment at 10:10.", "Ik heb een afspraak om tien over tien."), ("Say you'd like to apply for an ID card.", "Ik wil een ID-kaart aanvragen."), ("Ask if you can exchange your driver's license.", "Kan ik mijn rijbewijs omwisselen?")]),
  ])

# ---------------------------------------------------------------- 15.2
lessons["t15-02"] = dict(number="15.2", nl="DigiD en de Berichtenbox", en="DigiD and MijnOverheid: your digital government",
  goals=["Know what DigiD is and that you keep it secret", "Know that official mail often arrives in the Berichtenbox of MijnOverheid", "Understand login words: inloggen, wachtwoord, sms-code, app"],
  sections=[
    vocab([V("DigiD", "Dutch government login", "DEE-khee-DAY"), V("inloggen", "to log in", "IN-lokh-khuh"), V("het wachtwoord", "the password", "ut VAHKHT-vohrt"),
           V("de gebruikersnaam", "the username", "duh khuh-BROW-kurs-naahm"), V("de code", "the code", "duh KOH-duh"), V("MijnOverheid", "my government (portal)", "mein-OH-vur-heit"),
           V("de Berichtenbox", "the (government) message box", "duh buh-RIKH-tuh-boks"), V("de melding", "the notification", "duh MEL-ding"), V("activeren", "to activate", "ahk-tee-VAY-ruh"),
           V("het BSN", "citizen service number", "ut bay-es-EN", "burgerservicenummer"), V("geheim", "secret", "khuh-HEIM"), V("de machtiging", "the authorization", "duh MAHKH-tuh-khing")]),
    info("Je digitale sleutel", "Your digital key", paragraphs=[
      "DigiD is your personal login for the Dutch government and many organizations: the Belastingdienst, the gemeente, DUO, your health insurer, UWV. You apply for it on digid.nl; you need a BSN and an address in the BRP. Most people use the DigiD app.",
      "Your BSN (burgerservicenummer) is your personal number for the government — like a US Social Security number. It's on your passport, ID card or residence permit. Only give it to organizations that really need it.",
      "MijnOverheid is the government's website where you see your details and your Berichtenbox: many official letters arrive there instead of on paper. Turn on e-mail notifications so you don't miss them.",
      "DigiD is personal: never let someone else log in for you and never give your codes to anyone. If someone needs to arrange things for you, they can ask for a machtiging (authorization)."],
      examples=[("Log in met DigiD.", "Log in with DigiD."), ("Ik heb een bericht in mijn Berichtenbox.", "I have a message in my Berichtenbox."), ("Wat is uw BSN?", "What is your citizen service number?")]),
    text("Een nieuw bericht", "A new message", [
      L("Je hebt een nieuw bericht in de Berichtenbox van MijnOverheid. Log in om het te lezen.", "You have a new message in the MijnOverheid Berichtenbox. Log in to read it.", "e-mail"),
      L("Hé, wat is dit? Moet ik op de link klikken?", "Hey, what's this? Should I click the link?", "Taylor"),
      L("Liever niet. Ga zelf naar mijnoverheid.nl en log in met de DigiD-app. Dan weet je zeker dat het echt is.", "Better not. Go to mijnoverheid.nl yourself and log in with the DigiD app. Then you know for sure it's real.", "Sam"),
      L("Oké … ah, het is van de Belastingdienst. Ik moet aangifte doen voor 1 mei.", "Okay … ah, it's from the Belastingdienst. I have to file a tax return before May 1.", "Taylor"),
      L("Dat doen we samen. Ik heb vorig jaar ook aangifte gedaan.", "We'll do it together. I filed a return last year too.", "Sam")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor krijgt een brief op papier.", False, "Taylor gets a paper letter.", "Nee, een bericht in de Berichtenbox.", "No, in the Berichtenbox."),
      TF("Sam zegt: klik meteen op de link.", False, "Sam says: click the link right away.", "Nee: ga zelf naar de website.", "No, go to the site yourself."),
      TF("Het bericht is van de Belastingdienst.", True, "The message is from the tax office.", "Ja.", "Yes."),
      TF("Je mag je DigiD-codes aan een vriend geven.", False, "You may give your DigiD codes to a friend.", "Nee, DigiD is persoonlijk en geheim.", "No, personal and secret.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Waar staat je BSN?", ["op je paspoort of ID-kaart", "op je pinpas", "op je rijbewijs uit de VS"], 0, None, ("Op je identiteitsbewijs.", "On your ID.")),
      CH("Met DigiD log je in bij …", ["de Belastingdienst en de gemeente", "Netflix", "de supermarkt"], 0, None, ("Overheid en zorg.", "Government.")),
      CH("Je partner moet iets voor jou regelen. Wat vraag je aan?", ["een machtiging", "jouw wachtwoord", "een nieuwe DigiD op zijn naam"], 0, None, ("Machtiging.", "Authorization.")),
      CH("Je krijgt een mail met een link: 'Log nu in, anders blokkeren we uw DigiD!' Wat doe je?", ["Niet klikken; zelf naar digid.nl gaan", "Meteen klikken", "Je codes terugmailen"], 0, None, ("Waarschijnlijk phishing.", "Probably phishing."))]),
    review([
      CH("Ik moet aangifte doen ___ 1 mei. (2.10)", ["voor", "na", "op"], 0, None, ("voor = before.", "before.")),
      CH("Ik heb vorig jaar aangifte ___. (14.4: doen)", ["gedaan", "gedoet", "gedoen"], 0, None, ("doen → gedaan.", "gedaan.")),
      CH("Log in ___ het bericht te lezen. (14.11)", ["om", "omdat", "als"], 0, None, ("om … te.", "om.")),
      CH("___ je twijfelt, klik dan niet. (14.8)", ["Als", "Om", "Of"], 0, None, ("als = if.", "if.")),
      CH("Ik log ___ met de app. (11.3: inloggen)", ["in", "op", "aan"], 0, None, ("inloggen.", "in."))]),
    say([("Say you have a new message in your Berichtenbox.", "Ik heb een nieuw bericht in mijn Berichtenbox."), ("Say you log in with DigiD.", "Ik log in met DigiD."), ("Tell a friend not to click the link.", "Klik niet op de link!")]),
  ])

# ---------------------------------------------------------------- 15.3
lessons["t15-03"] = dict(number="15.3", nl="Een brief van een instantie", en="Reading an official letter: a traffic fine",
  goals=["Find the key facts in an official letter: who, what, how much, before when", "Know the parts: kenmerk, betalingskenmerk, datum, onderwerp", "Know what to do if you disagree (in time!)"],
  sections=[
    vocab([V("de afzender", "the sender", "duh AHF-zen-dur"), V("het onderwerp", "the subject", "ut ON-dur-verp"), V("het kenmerk", "the reference", "ut KEN-merk"),
           V("het betalingskenmerk", "the payment reference", "ut buh-TAAH-lings-ken-merk"), V("de boete", "the fine", "duh BOO-tuh"), V("de overtreding", "the violation", "duh oh-vur-TRAY-ding"),
           V("de administratiekosten", "the administration fee", "duh aht-mee-nee-STRAAH-see-kos-tuh"), V("de verhoging", "the increase", "duh vur-HOH-khing"), V("betalen vóór", "pay before", "buh-TAAH-luh VOHR"),
           V("in beroep gaan", "to appeal", "in buh-ROOP khaahn"), V("de betalingsregeling", "the payment plan", "duh buh-TAAH-lings-ray-khuh-ling"), V("de aanmaning", "the reminder (demand)", "duh AAHN-maah-ning")]),
    text("De brief (voorbeeld)", "The letter (example)", [
      L("Afzender: Centraal Boetebureau (voorbeeld)", "Sender: Central Fines Office (example)", "brief"),
      L("Onderwerp: verkeersboete — Datum: 3 maart", "Subject: traffic fine — Date: March 3", "brief"),
      L("Overtreding: fietsen zonder licht, op 12 februari om 22.40 uur, Groningen.", "Violation: cycling without lights, on February 12 at 10:40 p.m., Groningen.", "brief"),
      L("Door u te betalen: € 74,00 (inclusief € 9,00 administratiekosten).", "Amount due: €74.00 (including €9.00 administration fee).", "brief"),
      L("Betaal vóór 28 april op rekening NL00 BANK 0000 0000 00 met betalingskenmerk 1234 5678 9012 3456.", "Pay before April 28 to account NL00 BANK 0000 0000 00 with payment reference 1234 5678 9012 3456.", "brief"),
      L("Betaalt u niet op tijd? Dan wordt het bedrag hoger.", "Don't pay on time? Then the amount goes up.", "brief"),
      L("Niet eens met de boete? Betaal dan nog niet. Ga binnen zes weken in beroep bij de officier van justitie.", "Disagree with the fine? Then don't pay yet. Appeal to the public prosecutor within six weeks.", "brief")],
      "A made-up example letter with fake numbers. The amount is invented — real fine amounts change every year."),
    info("Zo lees je een officiële brief", "How to read an official letter", paragraphs=[
      "Look for four things first: WHO sends it (afzender), WHAT it's about (onderwerp), HOW MUCH (bedrag), BEFORE WHEN (vóór … / uiterlijk …). Then: what do they want you to do?",
      "Kenmerk = their reference for your case — mention it if you call or write. Betalingskenmerk = the number you MUST type with your bank transfer, otherwise they can't match your payment.",
      "Real traffic fines come from the CJIB (Centraal Justitieel Incassobureau). Usually you have 8 weeks to pay. If you pay late, the law adds 50% (first reminder) and then 100% more (second reminder) — a € 100 fine can become € 300. Can't pay at once? Ask for a betalingsregeling (payment plan).",
      "Disagree? You can appeal to the officier van justitie (public prosecutor) within 6 weeks of the date on the letter. During the appeal you don't have to pay yet. Do it in time!",
      "Watch out for fake letters and e-mails: check the account and the sender, and log in via the official website yourself (15.2)."],
      examples=[("Vóór welke datum moet ik betalen?", "Before what date do I have to pay?"), ("Wat is het betalingskenmerk?", "What's the payment reference?"), ("Ik ben het niet eens met de boete.", "I don't agree with the fine.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De boete is voor fietsen zonder licht.", True, "The fine is for cycling without lights.", "Ja.", "Yes."),
      TF("De overtreding was 's middags.", False, "The violation was in the afternoon.", "Nee, om 22.40 uur: 's avonds.", "No, 10:40 p.m."),
      TF("De administratiekosten zitten in het bedrag.", True, "The admin fee is included.", "Ja: inclusief € 9,00.", "Yes."),
      TF("Je moet betalen vóór 28 april.", True, "You must pay before April 28.", "Ja.", "Yes."),
      TF("Als je in beroep gaat, moet je eerst betalen.", False, "If you appeal, you must pay first.", "Nee: betaal dan nog niet.", "No, don't pay yet."),
      TF("Als je te laat betaalt, wordt de boete lager.", False, "If you pay late, the fine gets lower.", "Nee, hoger.", "No, higher.")]),
    choice("Wat is het?", "What is it?", [
      CH("Het nummer dat je bij je betaling moet zetten:", ["het betalingskenmerk", "je BSN", "je pincode"], 0, None, ("betalingskenmerk.", "payment reference.")),
      CH("Wie stuurt in het echt verkeersboetes?", ["het CJIB", "de gemeente", "de RDW"], 0, None, ("CJIB.", "CJIB.")),
      CH("Een boete van € 100 niet betaald na twee aanmaningen. Hoeveel kan het worden?", ["€ 300", "€ 110", "€ 100"], 0, None, ("+50%, daarna +100%.", "+50% then +100%.")),
      CH("Je kunt niet alles in één keer betalen. Je vraagt …", ["een betalingsregeling", "een aanmaning", "een kenmerk"], 0, None, ("betalingsregeling.", "payment plan.")),
      CH("Binnen hoeveel weken ga je in beroep?", ["6 weken", "6 dagen", "6 maanden"], 0, None, ("6 weken.", "6 weeks."))]),
    review([
      CH("22.40 uur = … (6.15)", ["10:40 p.m.", "10:40 a.m.", "8:40 p.m."], 0, None, ("22 = 10 's avonds.", "10:40 p.m.")),
      CH("Ik ben het niet eens, ___ betaal ik nog niet. (14.6)", ["dus", "maar", "of"], 0, None, ("dus + inversie.", "dus.")),
      CH("Als je te laat betaalt, ___ de boete hoger. (14.8)", ["wordt", "de boete wordt"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("€ 74,00 = … (4.10)", ["vierenzeventig euro", "zevenenveertig euro", "zeventig euro vier"], 0, None, ("74.", "74.")),
      CH("De brief is ___ de gemeente. (7.12: from)", ["van", "voor", "bij"], 0, None, ("van = from.", "from."))]),
    say([("Ask before what date you have to pay.", "Vóór welke datum moet ik betalen?"), ("Say you don't agree with the fine.", "Ik ben het niet eens met de boete."), ("Ask if you can pay in installments.", "Kan ik een betalingsregeling krijgen?")]),
  ])

# ---------------------------------------------------------------- 15.4
lessons["t15-04"] = dict(number="15.4", nl="Een formulier invullen", en="Filling in a form",
  goals=["Understand form fields: voornamen, achternaam, geboortedatum, BSN …", "Write dates and names the Dutch way", "Know common instructions: aankruisen, doorhalen, ondertekenen"],
  sections=[
    vocab([V("de voornamen", "the first names", "duh VOHR-naah-muh"), V("de achternaam", "the last name", "duh AHKH-tur-naahm"), V("de geboortedatum", "the date of birth", "duh khuh-BOHR-tuh-daah-tuhm"),
           V("de geboorteplaats", "the place of birth", "duh khuh-BOHR-tuh-plaahts"), V("de nationaliteit", "the nationality", "duh nah-shoh-nah-lee-TEIT"), V("de burgerlijke staat", "the marital status", "duh BUHR-khur-luh-kuh STAAHT"),
           V("gehuwd · ongehuwd", "married · unmarried", "khuh-HUUWT · ON-khuh-huuwt"), V("aankruisen", "to tick (a box)", "AAHN-krow-suh"), V("doorhalen wat niet van toepassing is", "cross out what doesn't apply", "DOHR-haah-luh vaht neet vahn TOO-pah-sing is"),
           V("de handtekening", "the signature", "duh HAHNT-tay-kuh-ning"), V("in blokletters", "in capital letters", "in BLOK-let-turs"), V("het tussenvoegsel", "the name prefix (van, de …)", "ut TUHS-sun-vookh-sul")]),
    info("Formulieren in Nederland", "Forms in the Netherlands", paragraphs=[
      "Date of birth: day–month–year (2.10): 12-04-1997 = April 12, 1997. Many forms want DD-MM-JJJJ (J = jaar).",
      "Names: Dutch forms often have a separate box for the tussenvoegsel — van, de, van der: Jan van den Berg → voornaam Jan, tussenvoegsel van den, achternaam Berg. In alphabetical lists he's under B!",
      "Voornamen = ALL your first names, as on your passport (Taylor Morgan, not just Taylor). Roepnaam = the name people call you.",
      "Instructions: Kruis aan = tick. Doorhalen wat niet van toepassing is = cross out what doesn't apply (ja/nee). Invullen in blokletters = CAPITALS. Ondertekenen = sign."],
      examples=[("Vul uw voornamen in zoals in uw paspoort.", "Fill in your first names as in your passport."), ("Kruis aan wat van toepassing is.", "Tick what applies."), ("Datum en handtekening", "Date and signature")]),
    text("Een formulier van de bibliotheek", "A library form", [
      L("Voornamen: TAYLOR MORGAN — Achternaam: BROOKS", "First names: TAYLOR MORGAN — Last name: BROOKS", "formulier"),
      L("Geboortedatum: 12-04-1997 — Geboorteplaats: Columbus (VS)", "Date of birth: 04-12-1997 — Place of birth: Columbus (US)", "formulier"),
      L("Adres: Van Lieflandlaan 8, 3571 AB Utrecht", "Address: Van Lieflandlaan 8, 3571 AB Utrecht", "formulier"),
      L("Ik wil een abonnement: ☒ volwassene ☐ jongere (tot 18 jaar)", "I want a membership: ☒ adult ☐ youth (under 18)", "formulier"),
      L("Nieuwsbrief per e-mail: ja / nee (doorhalen wat niet van toepassing is)", "Newsletter by e-mail: yes / no (cross out what doesn't apply)", "formulier"),
      L("Datum: 20-01 — Handtekening: T. Brooks", "Date: 01-20 — Signature: T. Brooks", "formulier")],
      "Made-up details (the postcode too)."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft twee voornamen.", True, "Taylor has two first names.", "Ja: Taylor Morgan.", "Yes."),
      TF("Taylor is geboren op 4 december.", False, "Taylor was born on December 4.", "Nee: 12-04 = 12 april.", "No: April 12."),
      TF("Taylor kiest een abonnement voor jongeren.", False, "Taylor chooses a youth membership.", "Nee, volwassene is aangekruist.", "No, adult."),
      TF("Je schrijft de naam in blokletters.", True, "You write the name in capitals.", "Ja.", "Yes.")]),
    choice("Wat vul je in?", "What do you fill in?", [
      CH("Lisa van der Meer — achternaam (zonder tussenvoegsel):", ["Meer", "van der Meer", "Lisa"], 0, None, ("Tussenvoegsel apart: van der.", "Prefix separate.")),
      CH("Geboren op 3 juli 1990. Geboortedatum:", ["03-07-1990", "07-03-1990", "1990-03-07"], 0, None, ("Dag-maand-jaar.", "Day-month-year.")),
      CH("Burgerlijke staat — je bent getrouwd:", ["gehuwd", "ongehuwd", "gescheiden"], 0, None, ("getrouwd = gehuwd.", "married.")),
      CH("'Kruis aan' betekent:", ["zet een kruisje (☒)", "streep door", "teken"], 0, None, ("aankruisen = tick (2.9).", "tick.")),
      CH("'Ondertekenen' betekent:", ["je handtekening zetten", "je naam in blokletters", "de datum schrijven"], 0, None, ("sign.", "sign."))]),
    review([
      CH("Kruisje, rondje, streep — dat leerde je in … (2.9)", ["2.9", "5.5", "7.3"], 0, None, ("2.9 Kruisje, rondje, streep.", "2.9.")),
      CH("Ik schrijf me ___ bij de bibliotheek. (13.2)", ["in", "op", "aan"], 0, None, ("zich inschrijven.", "in.")),
      CH("Wat is uw ___? (15.2: citizen number)", ["BSN", "btw", "cao"], 0, None, ("burgerservicenummer.", "BSN.")),
      CH("Ik ben ___ in Columbus. (13.5: geboren)", ["geboren", "gebaard", "geboorde"], 0, None, ("Ik ben geboren.", "I was born.")),
      CH("Ik wil een abonnement ___ boeken te lenen. (14.11)", ["om", "omdat", "voor"], 0, None, ("om … te.", "om."))]),
    say([("Spell your last name in Dutch.", "Mijn achternaam is … : B-R-O-O-K-S."), ("Say your date of birth.", "Ik ben geboren op …"), ("Ask where you have to sign.", "Waar moet ik tekenen?")]),
  ])

# ---------------------------------------------------------------- 15.5
lessons["t15-05"] = dict(number="15.5", nl="Ik werkte, ik woonde", en="The simple past of regular verbs",
  goals=["Make the simple past: stem + -te(n) or -de(n)", "Use 't kofschip again to choose t or d", "Know when Dutch uses the simple past (telling a story) vs. the perfect tense"],
  sections=[
    info("De verleden tijd (regelmatig)", "The simple past (regular)", tableNl=True, table=[
      ["", "werken (k → -te)", "wonen (n → -de)"], ["ik / jij / hij / zij / u", "werkte", "woonde"], ["wij / jullie / zij", "werkten", "woonden"]], paragraphs=[
      "Take the stem (ik-form) and add -te or -de. Plural: -ten or -den.",
      "Which one? The same 't kofschip rule as the participle (11.11): if the stem ends in t, k, f, s, ch or p (the consonants in 't kofschip) → -te. Otherwise → -de. werk → werkte, maak → maakte, fiets → fietste; woon → woonde, speel → speelde, regel → regelde.",
      "Careful with v/z verbs (3.11): verhuizen → stem verhuis but the infinitive has z → verhuisde (z isn't in 't kofschip). leven → leefde.",
      "Stem already ends in t or d? Then you get double: wachten → wachtte, antwoorden → antwoordde (you hear just one).",
      "When? In speech Dutch mostly uses the perfect tense (Ik heb gewerkt). The simple past is used to tell a story or describe how things were: Vroeger woonde ik in Ohio. Ik werkte toen in een café."],
      examples=[("Vroeger woonde ik in Amerika.", "I used to live in America."), ("Gisteren werkte ik tot zes uur.", "Yesterday I worked until six."), ("We verhuisden in maart.", "We moved in March.")]),
    text("Vroeger en nu", "Then and now", [
      L("Vroeger woonde ik in Columbus, Ohio. Ik werkte als ontwerper bij een groot bedrijf.", "I used to live in Columbus, Ohio. I worked as a designer at a big company."),
      L("Ik reisde elke dag met de auto naar mijn werk. Dat duurde vijftig minuten!", "I traveled to work by car every day. That took fifty minutes!"),
      L("In het weekend speelde ik basketbal en kookte ik met vrienden.", "On weekends I played basketball and cooked with friends."),
      L("Toen ontmoette ik mijn partner. Twee jaar later verhuisden we naar Utrecht.", "Then I met my partner. Two years later we moved to Utrecht."),
      L("Nu fiets ik in tien minuten naar mijn werk. Wat een verschil!", "Now I cycle to work in ten minutes. What a difference!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor woonde vroeger in Ohio.", True, "Taylor used to live in Ohio.", "Ja, in Columbus.", "Yes."),
      TF("Taylor ging met de fiets naar het werk in Amerika.", False, "Taylor cycled to work in America.", "Nee, met de auto.", "No, by car."),
      TF("De reis duurde vijftig minuten.", True, "The trip took fifty minutes.", "Ja.", "Yes."),
      TF("Taylor speelde voetbal.", False, "Taylor played soccer.", "Nee, basketbal.", "No, basketball.")]),
    choice("-te of -de?", "-te or -de?", [
      CH("Ik maak___ eten. (maken)", ["maakte", "maakde"], 0, None, ("k in 't kofschip → -te.", "k → -te.")),
      CH("Wij speel___ buiten. (spelen)", ["speelden", "speelten"], 0, None, ("l niet in 't kofschip → -den.", "l → -den.")),
      CH("Hij fiets___ naar huis. (fietsen)", ["fietste", "fietsde"], 0, None, ("s → -te.", "s → -te.")),
      CH("Ze verhuis___ in mei. (verhuizen)", ["verhuisde", "verhuiste"], 0, None, ("Infinitief met z → -de.", "z → -de.")),
      CH("Ik wacht___ op de bus. (wachten)", ["wachtte", "wachte", "wachtde"], 0, None, ("t + te = tte.", "tte.")),
      CH("Jullie woon___ in Groningen. (wonen)", ["woonden", "woonten"], 0, None, ("n → -den.", "n → -den."))]),
    conj([("Vroeger ___ ik in een café. (werken)", "werken", "werkte", "I used to work in a café.", "werk + te", "werk + te"),
          ("We ___ elke zaterdag tennis. (spelen)", "spelen", "speelden", "We played tennis every Saturday.", "speel + den", "speel + den"),
          ("Hij ___ me gisteren. (bellen)", "bellen", "belde", "He called me yesterday.", "bel + de", "bel + de"),
          ("Ze ___ vijf jaar in Spanje. (wonen)", "wonen", "woonde", "She lived in Spain for five years.", "woon + de", "woon + de"),
          ("Ik ___ de rekening. (betalen)", "betalen", "betaalde", "I paid the bill.", "betaal + de", "betaal + de")]),
    review([
      CH("Ik heb gewerkt = ik ___ (perfectum vs. verleden tijd)", ["werkte", "werkt", "werken"], 0, None, ("Twee vormen voor het verleden.", "Two past forms.")),
      CH("'t kofschip: welke letters geven -t/-te? (11.11)", ["t k f s ch p", "b d g l m n"], 0, None, ("'t kofschip.", "t k f s ch p.")),
      CH("v wordt f: leven → ik leef. Verleden tijd: (3.11)", ["leefde", "leefte", "leevde"], 0, None, ("Infinitief met v → -de.", "-de.")),
      CH("Twee jaar ___ verhuisden we. (11.1: later)", ["later", "geleden", "sinds"], 0, "Two years later we moved.", ("later = later.", "later.")),
      CH("Nu fiets ik naar mijn werk, ___ dat is sneller. (14.6)", ["want", "omdat", "dus"], 0, None, ("want + gewone volgorde.", "want."))]),
    say([("Say where you used to live.", "Vroeger woonde ik in …"), ("Say what work you used to do.", "Vroeger werkte ik als …"), ("Say what you played as a child.", "Als kind speelde ik …")]),
  ])

# ---------------------------------------------------------------- 15.6
lessons["t15-06"] = dict(number="15.6", nl="De Belastingdienst", en="Taxes and allowances (toeslagen)",
  goals=["Know what aangifte inkomstenbelasting is", "Know the four toeslagen and that you report changes yourself", "Understand that you may have to pay back toeslag"],
  sections=[
    vocab([V("de Belastingdienst", "the tax office", "duh buh-LAHS-ting-deenst"), V("de belasting", "the tax", "duh buh-LAHS-ting"), V("aangifte doen", "to file a return", "AAHN-khif-tuh doon"),
           V("de inkomstenbelasting", "income tax", "duh IN-kom-stuh-buh-lahs-ting"), V("de toeslag", "the allowance", "duh TOO-slahkh"), V("de huurtoeslag", "rent allowance", "duh HUUR-too-slahkh"),
           V("de zorgtoeslag", "health care allowance", "duh ZORKH-too-slahkh"), V("het kindgebonden budget", "child budget (allowance)", "ut KINT-khuh-bon-duh buhd-ZHET"), V("de kinderopvangtoeslag", "childcare allowance", "duh KIN-dur-op-vahng-too-slahkh"),
           V("terugbetalen", "to pay back", "tuh-RUHKH-buh-taah-luh"), V("terugkrijgen", "to get back", "tuh-RUHKH-krey-khuh"), V("het inkomen", "the income", "ut IN-koh-muh")]),
    info("Belasting en toeslagen", "Taxes and allowances", paragraphs=[
      "Most employees pay income tax automatically through loonheffing (14.7). Once a year you may get a letter or Berichtenbox message asking you to file an aangifte inkomstenbelasting (often before May 1) — sometimes you get money back, sometimes you pay extra. The Belastingdienst fills in a lot for you already (vooraf ingevulde aangifte).",
      "Toeslagen (allowances) help with costs if your income (and savings) aren't too high. There are four: zorgtoeslag (health insurance), huurtoeslag (rent, for an independent rental home), kinderopvangtoeslag (childcare) and kindgebonden budget (children under 18). You apply via Mijn toeslagen with DigiD.",
      "Toeslag is an advance (voorschot) based on your expected income. Does your income or situation change? Report it yourself right away — otherwise you may have to pay a lot back later.",
      "Watch out for fake websites that offer to apply for you for a fee; use the official toeslagen.nl."],
      examples=[("Ik moet aangifte doen.", "I have to file a tax return."), ("Heb ik recht op zorgtoeslag?", "Am I entitled to health care allowance?"), ("Mijn inkomen is veranderd.", "My income has changed.")]),
    text("Samen aan de keukentafel", "Together at the kitchen table", [
      L("Kijk, de aangifte is al bijna helemaal ingevuld.", "Look, the return is almost completely filled in already.", "Sam"),
      L("Echt? In Amerika deed ik dat altijd met een speciaal programma.", "Really? In America I always did it with special software.", "Taylor"),
      L("Hier controleer je vooral of alles klopt. Je loon, je bankrekening …", "Here you mainly check that everything is right. Your wages, your bank account …", "Sam"),
      L("En krijg ik geld terug?", "And do I get money back?", "Taylor"),
      L("Een klein beetje: € 84. En weet je dat je zorgtoeslag hebt gekregen? Je verdient nu meer, dus je moet dat doorgeven.", "A little bit: €84. And you know you received health care allowance? You earn more now, so you have to report that.", "Sam"),
      L("O nee, anders moet ik het terugbetalen!", "Oh no, otherwise I'll have to pay it back!", "Taylor")],
      "The amount is made up."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De aangifte is al bijna ingevuld.", True, "The return is almost filled in.", "Ja, de vooraf ingevulde aangifte.", "Yes."),
      TF("Taylor deed in Amerika aangifte op papier.", False, "Taylor filed on paper in America.", "Nee, met een speciaal programma.", "No, software."),
      TF("Taylor krijgt € 84 terug.", True, "Taylor gets €84 back.", "Ja.", "Yes."),
      TF("Taylor verdient minder dan vorig jaar.", False, "Taylor earns less than last year.", "Nee, meer.", "No, more."),
      TF("Taylor moet de nieuwe situatie doorgeven.", True, "Taylor must report the new situation.", "Ja, anders terugbetalen.", "Yes.")]),
    choice("Welke toeslag?", "Which allowance?", [
      CH("Hulp bij de kosten van je zorgverzekering:", ["zorgtoeslag", "huurtoeslag", "kinderopvangtoeslag"], 0, None, ("zorg.", "health.")),
      CH("Hulp bij de huur van je appartement:", ["huurtoeslag", "zorgtoeslag", "kindgebonden budget"], 0, None, ("huur.", "rent.")),
      CH("Hulp bij de kosten van de crèche:", ["kinderopvangtoeslag", "huurtoeslag", "zorgtoeslag"], 0, None, ("opvang.", "childcare.")),
      CH("Je gaat meer verdienen. Wat doe je?", ["Het meteen doorgeven", "Niets", "Wachten tot volgend jaar"], 0, None, ("Anders terugbetalen.", "Report it.")),
      CH("Waar vraag je toeslag aan?", ["Mijn toeslagen (toeslagen.nl) met DigiD", "een website die geld vraagt", "de supermarkt"], 0, None, ("Officiële site.", "Official site."))]),
    review([
      CH("Vroeger ___ ik in Ohio. (15.5)", ["woonde", "woonte", "woon"], 0, None, ("woon + de.", "woonde.")),
      CH("Je verdient meer, ___ je moet het doorgeven. (14.6)", ["dus", "of", "want"], 0, None, ("dus.", "so.")),
      CH("Ik ___ zorgtoeslag gekregen. (14.4)", ["heb", "ben"], 0, None, ("krijgen → hebben.", "heb.")),
      CH("Het eigen risico is in 2027 … (13.6)", ["€ 400", "€ 84"], 0, None, ("€ 400.", "€400.")),
      CH("Log in met ___. (15.2)", ["DigiD", "je pincode", "je BSN alleen"], 0, None, ("DigiD.", "DigiD."))]),
    say([("Say you have to file a tax return.", "Ik moet aangifte doen."), ("Ask if you're entitled to rent allowance.", "Heb ik recht op huurtoeslag?"), ("Say your income has changed.", "Mijn inkomen is veranderd.")]),
  ])

# ---------------------------------------------------------------- 15.7
lessons["t15-07"] = dict(number="15.7", nl="Bij de bank", en="Banking: account, payments and fraud",
  goals=["Talk about a bank account, debit card and paying (pinnen, iDEAL, Tikkie)", "Recognize bank fraud: the bank never asks for your codes or to move money", "Know what to do if something feels wrong"],
  sections=[
    vocab([V("de bankrekening", "the bank account", "duh BAHNK-ray-kuh-ning"), V("het rekeningnummer (IBAN)", "the account number", "ut RAY-kuh-ning-nuhm-mur"), V("de pinpas", "the debit card", "duh PIN-pahs"),
           V("pinnen", "to pay by card · withdraw cash", "PIN-nuh"), V("de pincode", "the PIN", "duh PIN-koh-duh"), V("overmaken", "to transfer (money)", "OH-vur-maah-kuh"),
           V("het betaalverzoek", "the payment request", "ut buh-TAAHL-vur-zook"), V("de creditcard", "the credit card", "duh KRE-dit-kahrt"), V("de oplichter", "the scammer", "duh OP-likh-tur"),
           V("verdacht", "suspicious", "vur-DAHKHT"), V("blokkeren", "to block", "blok-KAY-ruh"), V("de fraude", "the fraud", "duh FROW-duh")]),
    info("Betalen in Nederland", "Paying in the Netherlands", paragraphs=[
      "Almost everyone pays with a pinpas (debit card) or phone: pinnen. Credit cards are less common — some shops and supermarkets don't take them. Online you pay with iDEAL (from your own bank account).",
      "Splitting a bill with friends? People send a betaalverzoek (payment request), often with Tikkie or the bank app. Very Dutch: even small amounts!",
      "FRAUD — remember: your bank never calls, texts or e-mails to ask for your PIN or login codes, never asks you to move money to a 'safe account' (kluisrekening — it doesn't exist), and never sends someone to pick up your card. Scammers can even fake the bank's phone number (spoofing).",
      "Doubt? Hang up and call your bank yourself on the official number. Report attempts to the Fraudehelpdesk, and if you lost money: tell your bank right away and report it to the police (15.10)."],
      examples=[("Kan ik hier pinnen?", "Can I pay by card here?"), ("Ik stuur je een betaalverzoek.", "I'll send you a payment request."), ("Ik vertrouw dit niet.", "I don't trust this.")]),
    text("Een vreemd telefoontje", "A strange phone call", [
      L("Goedemiddag, u spreekt met de afdeling veiligheid van uw bank. Er is iets mis met uw rekening.", "Good afternoon, this is your bank's security department. There's something wrong with your account.", "beller"),
      L("O? Wat dan?", "Oh? What?", "Taylor"),
      L("Criminelen proberen geld van u te stelen. U moet uw geld nu snel overmaken naar een veilige rekening.", "Criminals are trying to steal money from you. You need to transfer your money to a safe account quickly now.", "beller"),
      L("Een veilige rekening? Dat vertrouw ik niet. Ik hang op en bel zelf mijn bank.", "A safe account? I don't trust that. I'm hanging up and calling my bank myself.", "Taylor"),
      L("Nee, wacht! U moet het nu doen, anders bent u alles kwijt!", "No, wait! You have to do it now, or you'll lose everything!", "beller"),
      L("—", "—"),
      L("Goed dat u heeft opgehangen. Dit was een oplichter. Wij vragen nooit om geld over te maken.", "Good that you hung up. That was a scammer. We never ask you to transfer money.", "echte bank")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De beller was echt van de bank.", False, "The caller was really from the bank.", "Nee, een oplichter.", "No, a scammer."),
      TF("De beller zegt dat Taylor snel moet zijn.", True, "The caller says Taylor must be quick.", "Ja — haast is een alarmsignaal.", "Yes — urgency is a red flag."),
      TF("Taylor maakt het geld over.", False, "Taylor transfers the money.", "Nee, Taylor hangt op.", "No."),
      TF("Een bank vraagt nooit om geld naar een 'veilige rekening' over te maken.", True, "A bank never asks you to move money to a 'safe account'.", "Ja, zo'n rekening bestaat niet.", "Right.")]),
    choice("Echt of nep?", "Real or fake?", [
      CH("Een sms: 'Uw pas verloopt. Klik hier en vul uw pincode in.'", ["nep", "echt"], 0, None, ("Een bank vraagt nooit je pincode.", "Never your PIN.")),
      CH("Een beller: 'Een koerier komt uw oude pinpas ophalen.'", ["nep", "echt"], 0, None, ("De bank haalt nooit je pas op.", "Never.")),
      CH("Een vriend stuurt een Tikkie van € 12,50 voor de pizza die jullie samen aten.", ["echt (waarschijnlijk)", "nep"], 0, None, ("Normaal betaalverzoek.", "Normal request.")),
      CH("Je twijfelt over een telefoontje van 'de bank'. Wat doe je?", ["ophangen en zelf het officiële nummer bellen", "je codes geven", "geld overmaken"], 0, None, ("Zelf terugbellen.", "Call back yourself.")),
      CH("Je bent toch geld kwijt. Eerst …", ["je bank bellen en aangifte doen", "niets doen", "nog meer geld overmaken"], 0, None, ("Bank + politie.", "Bank + police."))]),
    review([
      CH("Ik ___ op en bel zelf mijn bank. (11.3: ophangen)", ["hang", "ophang", "hangt"], 0, None, ("hang … op.", "hang … op.")),
      CH("Goed dat u heeft ___. (14.4: ophangen)", ["opgehangen", "geophangen", "opgehangd"], 0, None, ("op + ge + hangen.", "opgehangen.")),
      CH("Ik vertrouw het niet, ___ ik bel de bank. (14.6)", ["dus", "of", "maar"], 0, None, ("dus.", "so.")),
      CH("€ 12,50 = … (4.10)", ["twaalf euro vijftig", "honderdvijfentwintig euro", "twaalf vijftig cent"], 0, None, ("12,50.", "12.50.")),
      CH("Kan ik hier ___? (4.15: pay by card)", ["pinnen", "pinpas", "pincode"], 0, None, ("pinnen.", "pay by card."))]),
    say([("Ask if you can pay by card.", "Kan ik hier pinnen?"), ("Tell a caller you don't trust it and you'll call the bank yourself.", "Dat vertrouw ik niet. Ik bel zelf mijn bank."), ("Say you'll send a payment request.", "Ik stuur je een betaalverzoek.")]),
  ])

# ---------------------------------------------------------------- 15.8
lessons["t15-08"] = dict(number="15.8", nl="Ik ging, ik kwam, ik zag", en="The simple past of irregular verbs",
  goals=["Learn the most common irregular past forms", "Tell a short story in the past", "Know the three forms: gaan – ging – gegaan"],
  sections=[
    info("Onregelmatige verleden tijd", "Irregular simple past", tableNl=True, table=[
      ["infinitief", "ik/hij (ev.)", "wij/zij (mv.)", "voltooid deelwoord"], ["zijn", "was", "waren", "geweest"], ["hebben", "had", "hadden", "gehad"],
      ["gaan", "ging", "gingen", "gegaan"], ["komen", "kwam", "kwamen", "gekomen"], ["zien", "zag", "zagen", "gezien"], ["doen", "deed", "deden", "gedaan"],
      ["krijgen", "kreeg", "kregen", "gekregen"], ["eten · drinken", "at · dronk", "aten · dronken", "gegeten · gedronken"], ["vallen · lopen", "viel · liep", "vielen · liepen", "gevallen · gelopen"], ["nemen", "nam", "namen", "genomen"], ["zeggen", "zei", "zeiden", "gezegd"], ["kunnen · moeten · willen", "kon · moest · wilde", "konden · moesten · wilden", "gekund · gemoeten · gewild"]], paragraphs=[
      "The most-used Dutch verbs are irregular in the past. They often change the vowel and get no -te/-de: ik ging, ik kwam.",
      "Plural: add -en (with spelling changes): kwam → kwamen, nam → namen, was → waren (!).",
      "Learn the three forms together, like in English (go – went – gone): gaan – ging – gegaan. You know many participles already from 13.5 and 14.4.",
      "You've seen was, had and moest since 13.8 — now you know them properly."],
      examples=[("Gisteren ging ik naar de gemeente.", "Yesterday I went to the municipality."), ("Ik had geen afspraak, dus ik moest wachten.", "I didn't have an appointment, so I had to wait."), ("Toen kwam er een vriendelijke man.", "Then a friendly man came.")]),
    text("Een rare dag", "A strange day", [
      L("Gisteren was een rare dag. Ik ging 's ochtends naar de bank, want ik had een nieuwe pinpas nodig.", "Yesterday was a strange day. In the morning I went to the bank, because I needed a new debit card."),
      L("Maar de bank was dicht! Ik zag een bordje: 'Wij zijn verhuisd.'", "But the bank was closed! I saw a sign: 'We have moved.'"),
      L("Ik nam de bus naar het nieuwe adres. Daar kreeg ik meteen een nieuwe pas.", "I took the bus to the new address. There I got a new card right away."),
      L("Daarna kwam ik een oude collega tegen. We dronken koffie en zij zei: 'Je Nederlands is echt goed geworden!'", "After that I ran into an old colleague. We had coffee and she said: 'Your Dutch has gotten really good!'"),
      L("Dus het was toch een goede dag.", "So it was a good day after all.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor ging naar de bank voor een nieuwe pinpas.", True, "Taylor went to the bank for a new card.", "Ja.", "Yes."),
      TF("De bank was open.", False, "The bank was open.", "Nee, dicht — verhuisd.", "No, closed."),
      TF("Taylor fietste naar het nieuwe adres.", False, "Taylor cycled to the new address.", "Nee, Taylor nam de bus.", "No, the bus."),
      TF("De oude collega zei iets aardigs.", True, "The old colleague said something nice.", "Ja, over het Nederlands van Taylor.", "Yes.")]),
    conj([("Gisteren ___ ik naar de markt. (gaan)", "gaan", "ging", "Yesterday I went to the market.", "gaan → ging", "ging"),
          ("Wij ___ te laat. (komen)", "komen", "kwamen", "We came late.", "komen → kwamen", "kwamen"),
          ("Het ___ koud. (zijn)", "zijn", "was", "It was cold.", "zijn → was", "was"),
          ("Ze ___ een cadeau. (krijgen)", "krijgen", "kreeg", "She got a present.", "krijgen → kreeg", "kreeg"),
          ("Wat ___ je? (zeggen)", "zeggen", "zei", "What did you say?", "zeggen → zei", "zei"),
          ("Jullie ___ geen tijd. (hebben)", "hebben", "hadden", "You had no time.", "hebben → hadden", "hadden"),
          ("Ik ___ de trein van 8 uur. (nemen)", "nemen", "nam", "I took the 8 o'clock train.", "nemen → nam", "nam"),
          ("We ___ een film. (zien)", "zien", "zagen", "We saw a film.", "zien → zagen", "zagen")]),
    choice("Welke vorm?", "Which form?", [
      CH("Vroeger ___ ik geen fiets. (hebben)", ["had", "hebde", "heb"], 0, None, ("hebben → had.", "had.")),
      CH("Wij ___ heel blij. (zijn)", ["waren", "wasen", "zijnden"], 0, None, ("zijn → waren.", "waren.")),
      CH("Wat ___ jullie gisteren? (doen)", ["deden", "doeden", "deed"], 0, None, ("doen → deden.", "deden.")),
      CH("Ik ___ niet komen, ik was ziek. (kunnen)", ["kon", "kunde", "kan"], 0, None, ("kunnen → kon.", "kon."))]),
    review([
      CH("Ik ___ in Columbus. (15.5: wonen)", ["woonde", "won", "woonte"], 0, None, ("regelmatig: woonde.", "woonde.")),
      CH("Ik ben naar de bank ___. (13.5)", ["gegaan", "geging", "gaan"], 0, None, ("gaan → gegaan.", "gegaan.")),
      CH("De bank was dicht, ___ ik nam de bus. (14.6)", ["dus", "of", "want"], 0, None, ("dus.", "so.")),
      CH("Toen ik binnenkwam, ___ ik een oude collega. (14.8: toen)", ["zag", "ik zag"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Een bank vraagt nooit je … (15.7)", ["pincode", "naam"], 0, None, ("pincode.", "PIN."))]),
    say([("Say where you went yesterday.", "Gisteren ging ik naar …"), ("Say what you had for dinner yesterday.", "Gisteren at ik …"), ("Tell what you saw last weekend.", "Vorig weekend zag ik …")]),
  ])

# ---------------------------------------------------------------- 15.9
lessons["t15-09"] = dict(number="15.9", nl="Goed verzekerd", en="Insurance: what's required and what's smart",
  goals=["Know the difference between required and optional insurance", "Know aansprakelijkheid (liability) and inboedel (contents)", "Report damage to your insurer"],
  sections=[
    vocab([V("de verzekering", "the insurance", "duh vur-ZAY-kuh-ring"), V("de verzekeraar", "the insurer", "duh vur-ZAY-kuh-raahr"), V("verplicht", "required · mandatory", "vur-PLIKHT"),
           V("de aansprakelijkheidsverzekering (AVP)", "personal liability insurance", "duh aahn-SPRAAH-kuh-luk-heits-vur-zay-kuh-ring"), V("de inboedelverzekering", "contents insurance", "duh IN-boo-dul-vur-zay-kuh-ring"), V("de reisverzekering", "travel insurance", "duh REIS-vur-zay-kuh-ring"),
           V("de autoverzekering (WA)", "car liability insurance", "duh OW-toh-vur-zay-kuh-ring"), V("de schade", "the damage", "duh SKHAAH-duh"), V("schade melden", "to report damage", "SKHAAH-duh MEL-duh"),
           V("de dekking", "the coverage", "duh DEK-king"), V("de inbraak", "the burglary", "duh IN-braahk"), V("per ongeluk", "by accident", "pur ON-khuh-luhk")]),
    info("Verplicht of verstandig?", "Required or smart?", tableNl=True, table=[
      ["verzekering", "wat?", "verplicht?"], ["zorgverzekering (basis)", "doktersrekeningen (13.6)", "ja"], ["autoverzekering (WA)", "schade die je met je auto aan anderen doet", "ja, als je een auto hebt"],
      ["aansprakelijkheid (AVP)", "schade die jij per ongeluk aan anderen of hun spullen doet", "nee, maar heel verstandig"], ["inboedel", "jouw spullen thuis: brand, water, inbraak", "nee"], ["reisverzekering", "kosten op reis", "nee"]], paragraphs=[
      "Health insurance is required (13.6), and if you own a car, car liability insurance (WA) is required too.",
      "A personal liability insurance (AVP) isn't required, but most people have one: it pays when you accidentally damage someone else's things or hurt someone — your kid's football through the neighbor's window, coffee on a friend's laptop. Parents are liable for damage by young children.",
      "Contents insurance (inboedel) covers your own things at home. Often you take AVP and inboedel together in a woonpakket.",
      "Damage? Report it to your insurer quickly, with photos and receipts. Burglary or theft: report it to the police too (15.10)."],
      examples=[("Ik heb per ongeluk de telefoon van mijn vriend laten vallen.", "I accidentally dropped my friend's phone."), ("Ben ik daarvoor verzekerd?", "Am I insured for that?"), ("Ik wil schade melden.", "I want to report damage.")]),
    text("Oeps!", "Oops!", [
      L("Joke, het spijt me heel erg. Mijn fiets viel om en raakte je auto. Er zit een kras op de deur.", "Joke, I'm really sorry. My bike fell over and hit your car. There's a scratch on the door.", "Taylor"),
      L("O nee … nou ja, het is een oude auto. Heb je een aansprakelijkheidsverzekering?", "Oh no … oh well, it's an old car. Do you have liability insurance?", "Joke"),
      L("Ja, gelukkig wel. Ik maak foto's en ik meld het vandaag bij mijn verzekeraar.", "Yes, luckily I do. I'll take photos and report it to my insurer today.", "Taylor"),
      L("Prima. Hier is mijn kenteken en mijn telefoonnummer.", "Fine. Here's my license plate and my phone number.", "Joke")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor reed tegen de auto van Joke.", False, "Taylor drove into Joke's car.", "Nee, de fiets viel om.", "No, the bike fell over."),
      TF("Er zit een kras op de deur.", True, "There's a scratch on the door.", "Ja.", "Yes."),
      TF("Taylor heeft een aansprakelijkheidsverzekering.", True, "Taylor has liability insurance.", "Ja, gelukkig.", "Yes."),
      TF("Een aansprakelijkheidsverzekering is verplicht.", False, "Liability insurance is required.", "Nee, niet verplicht, wel verstandig.", "No, but smart.")]),
    choice("Welke verzekering?", "Which insurance?", [
      CH("Er is ingebroken en je laptop is weg.", ["inboedel", "AVP", "zorg"], 0, None, ("Jouw spullen thuis → inboedel.", "Contents.")),
      CH("Je kind gooit per ongeluk een bal door het raam van de buren.", ["AVP (aansprakelijkheid)", "inboedel", "reis"], 0, None, ("Schade aan anderen → AVP.", "Liability.")),
      CH("Je hebt een auto. Welke is verplicht?", ["WA-autoverzekering", "reisverzekering", "inboedel"], 0, None, ("WA is verplicht.", "WA is required.")),
      CH("Je breekt op vakantie in Spanje je arm. Extra kosten:", ["reisverzekering (en zorgverzekering)", "inboedel", "AVP"], 0, None, ("Op reis.", "Travel.")),
      CH("Welke is voor iedereen verplicht?", ["de basis-zorgverzekering", "de inboedelverzekering", "de AVP"], 0, None, ("Zorg (13.6).", "Health."))]),
    review([
      CH("Mijn fiets ___ om. (15.8: vallen)", ["viel", "valde", "valt gehad"], 0, None, ("vallen → viel.", "viel.")),
      CH("Het spijt me heel ___.", ["erg", "veel", "graag"], 0, None, ("Het spijt me erg.", "erg.")),
      CH("Ik meld het ___ ik thuis ben. (14.8)", ["als", "om", "dus"], 0, None, ("als.", "when.")),
      CH("Heb je ___ verzekering? (8.9: yes/no with een)", ["een", "geen"], 0, None, ("Heb je een …?", "een.")),
      CH("de verzekering → twee … (12.10)", ["verzekeringen", "verzekerings", "verzekeringes"], 0, None, ("-en.", "-en."))]),
    say([("Say you're very sorry.", "Het spijt me heel erg."), ("Ask if you're insured for it.", "Ben ik daarvoor verzekerd?"), ("Say you want to report damage.", "Ik wil schade melden.")]),
  ])

# ---------------------------------------------------------------- 15.10
lessons["t15-10"] = dict(number="15.10", nl="Naar de politie", en="The police: 112, 0900-8844 and filing a report",
  goals=["Know when to call 112 and when 0900-8844", "Know the ways to make an aangifte (report): online, phone, at the station", "Describe what was stolen and when"],
  sections=[
    vocab([V("de politie", "the police", "duh poh-LEET-see"), V("de agent", "the police officer", "duh ah-KHENT"), V("het politiebureau", "the police station", "ut poh-LEET-see-buu-roh"),
           V("aangifte doen", "to file a (police) report", "AAHN-khif-tuh doon"), V("stelen · gestolen", "to steal · stolen", "STAY-luh · khuh-STOH-luh"), V("de diefstal", "the theft", "duh DEEF-stahl"),
           V("de inbraak", "the burglary", "duh IN-braahk"), V("de getuige", "the witness", "duh khuh-TOW-khuh"), V("het framenummer", "the frame number (bike)", "ut FRAYM-nuhm-mur"),
           V("verdacht", "suspicious", "vur-DAHKHT"), V("melden", "to report", "MEL-duh"), V("Geen spoed, wel politie", "No emergency, but police", "khayn SPOOT, vel poh-LEET-see")]),
    info("112 of 0900-8844?", "112 or 0900-8844?", tableNl=True, table=[
      ["situatie", "wat doe je?"], ["levensgevaar of een misdrijf dat NU gebeurt (heterdaad)", "112"], ["geen spoed, wel politie: vraag, melding, afspraak", "0900-8844"],
      ["aangifte van bijvoorbeeld fietsdiefstal of online oplichting", "online via politie.nl"], ["ernstigere zaken", "afspraak via 0900-8844, aangifte op het bureau"]], paragraphs=[
      "112 is for emergencies: when life is in danger or a crime is happening right now. See someone breaking into a car? Call 112.",
      "0900-8844 is the police number for everything that isn't urgent: 'Geen spoed, wel politie'. (It costs a little per minute plus normal call costs.)",
      "Aangifte doen = file an official report. For some crimes, like a stolen bike or online fraud, you can do it completely online on politie.nl (log in with DigiD). For more serious things you make an appointment and go to the station.",
      "Stolen bike? Write down your framenummer and keep the receipt — that helps a lot. Want to report something anonymously? Meld Misdaad Anoniem: 0800-7000."],
      examples=[("Mijn fiets is gestolen.", "My bike has been stolen."), ("Ik wil aangifte doen.", "I want to file a report."), ("Er wordt nu ingebroken bij de buren!", "Someone is breaking into the neighbors' house right now!")]),
    text("Fiets weg!", "Bike gone!", [
      L("Politie, goedemiddag. Waarmee kan ik u helpen?", "Police, good afternoon. How can I help you?", "politie (0900-8844)"),
      L("Mijn fiets is gestolen bij het station. Ik wil aangifte doen.", "My bike was stolen at the station. I want to file a report.", "Taylor"),
      L("Wanneer heeft u hem voor het laatst gezien?", "When did you last see it?", "politie (0900-8844)"),
      L("Vanochtend om half acht zette ik hem in de stalling. Om zes uur was hij weg.", "This morning at half past seven I put it in the bike parking. At six it was gone.", "Taylor"),
      L("Weet u het framenummer?", "Do you know the frame number?", "politie (0900-8844)"),
      L("Ja, ik heb een foto van de bon met het nummer.", "Yes, I have a photo of the receipt with the number.", "Taylor"),
      L("Mooi. Dan kunt u het beste online aangifte doen op politie.nl. Log in met DigiD en vul het formulier in.", "Great. Then you'd best file the report online on politie.nl. Log in with DigiD and fill in the form.", "politie (0900-8844)")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor belt 112.", False, "Taylor calls 112.", "Nee, 0900-8844: geen spoed.", "No, no emergency."),
      TF("De fiets stond in de stalling bij het station.", True, "The bike was in the parking at the station.", "Ja.", "Yes."),
      TF("Taylor zette de fiets om half negen neer.", False, "Taylor parked the bike at 8:30.", "Nee, om half acht.", "No, 7:30."),
      TF("Taylor weet het framenummer.", True, "Taylor knows the frame number.", "Ja, op de foto van de bon.", "Yes."),
      TF("Taylor moet naar het politiebureau.", False, "Taylor must go to the station.", "Nee, online aangifte.", "No, online.")]),
    choice("112 of 0900-8844?", "112 or 0900-8844?", [
      CH("Je ziet nu iemand inbreken in een huis.", ["112", "0900-8844"], 0, None, ("Heterdaad → 112.", "Happening now → 112.")),
      CH("Je fiets is vannacht gestolen.", ["0900-8844 of online", "112"], 0, None, ("Geen spoed.", "No emergency.")),
      CH("Er is een ernstig ongeluk met gewonden.", ["112", "0900-8844"], 0, None, ("Levensgevaar → 112.", "112.")),
      CH("Je hebt een vraag aan je wijkagent.", ["0900-8844", "112"], 0, None, ("Geen spoed.", "Non-urgent."))]),
    review([
      CH("Om zes uur ___ hij weg. (15.8)", ["was", "is geweest", "waren"], 0, None, ("zijn → was.", "was.")),
      CH("Ik ___ hem in de stalling. (15.5: zetten)", ["zette", "zetde", "zet"], 0, None, ("t → -te: zet + te.", "zette.")),
      CH("Mijn fiets is ___. (14.4: stelen)", ["gestolen", "gesteeld", "gestelen"], 0, None, ("stelen → gestolen.", "gestolen.")),
      CH("Wanneer belde je de huisartsenpost? (13.3)", ["avond, nacht, weekend", "levensgevaar"], 0, None, ("Buiten kantoortijd.", "Out of hours.")),
      CH("Log in ___ DigiD. (15.2)", ["met", "op", "van"], 0, None, ("met DigiD.", "with."))]),
    say([("Say your bike has been stolen.", "Mijn fiets is gestolen."), ("Say you want to file a report.", "Ik wil aangifte doen."), ("Say when and where you last saw it.", "Ik zag hem voor het laatst om … bij …")]),
  ])

# ---------------------------------------------------------------- 15.11
lessons["t15-11"] = dict(number="15.11", nl="Die, dat, daar, hem, ze", en="Words that point back",
  goals=["Use hem, haar, ze, het to refer to people and things", "Use die and dat at the start of a sentence: Die is te duur.", "Use daar (there) and er for places and things"],
  sections=[
    info("Terugverwijzen", "Pointing back", tableNl=True, table=[
      ["je bedoelt …", "voorwerp (na het werkwoord)", "begin van de zin"], ["een de-woord (de brief, de man)", "hem (dingen ook: hem)", "Die …"], ["een het-woord (het formulier)", "het", "Dat …"],
      ["meer dingen / mensen", "ze (of hen/hun voor mensen)", "Die …"], ["een vrouw", "haar", "Zij / Die …"], ["een plaats", "daar / er", "Daar …"]], paragraphs=[
      "Dutch doesn't have 'it' for everything: a de-word thing is hem (or die), a het-word thing is het (or dat). Waar is de brief? — Ik heb hem op tafel gelegd. Waar is het formulier? — Ik heb het al ingevuld.",
      "Very common in speech: start the answer with die or dat: Ken je die nieuwe bakker? — Ja, die is goed! Heb je het formulier? — Dat heb ik al gestuurd.",
      "daar = there (stressed): Ben je bij de gemeente geweest? — Ja, daar was het druk. er = there (unstressed): Ik ben er gisteren geweest.",
      "Things in the plural: ze. Heb je de sleutels? — Ja, ik heb ze."],
      examples=[("Waar is mijn paspoort? — Het ligt in de la.", "Where's my passport? — It's in the drawer."), ("Ken je Ayoub? — Ja, die werkt bij mij.", "Do you know Ayoub? — Yes, he works with me."), ("Heb je de brief gelezen? — Ja, ik heb hem gelezen.", "Did you read the letter? — Yes, I read it.")]),
    text("Alles kwijt", "Lost everything", [
      L("Sam, waar is de brief van de Belastingdienst? Ik kan hem niet vinden.", "Sam, where's the letter from the tax office? I can't find it.", "Taylor"),
      L("Die heb ik in de map gestopt. Daar zitten alle brieven.", "I put it in the folder. That's where all the letters are.", "Sam"),
      L("En het formulier van de bibliotheek?", "And the library form?", "Taylor"),
      L("Dat heb je gisteren al ingevuld. Het ligt op je bureau.", "You filled it in yesterday. It's on your desk.", "Sam"),
      L("O ja. En mijn sleutels?", "Oh right. And my keys?", "Taylor"),
      L("Die heb je in je hand, Taylor!", "You're holding them, Taylor!", "Sam")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De brief zit in de map.", True, "The letter is in the folder.", "Ja.", "Yes."),
      TF("Taylor heeft het formulier nog niet ingevuld.", False, "Taylor hasn't filled in the form yet.", "Nee, gisteren al.", "No, yesterday."),
      TF("Taylor heeft de sleutels in de hand.", True, "Taylor has the keys in hand.", "Ja, haha.", "Yes.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("Waar is de pinpas? — Ik heb ___ in mijn tas.", ["hem", "het", "ze"], 0, None, ("de pinpas → hem.", "de → hem.")),
      CH("Heb je het paspoort? — Ja, ik heb ___.", ["het", "hem", "die"], 0, None, ("het paspoort → het.", "het → het.")),
      CH("Ken je die buren? — Ja, ___ zijn heel aardig.", ["die", "dat", "het"], 0, None, ("Meervoud → die.", "Plural → die.")),
      CH("Was je bij het gemeentehuis? — Ja, ___ was het heel druk.", ["daar", "die", "dat"], 0, None, ("Plaats → daar.", "Place → daar.")),
      CH("Heb je de brieven? — Ja, ik heb ___ gelezen.", ["ze", "hem", "het"], 0, None, ("Meervoud → ze.", "Plural → ze.")),
      CH("Is het formulier klaar? — Ja, ___ heb ik gisteren gestuurd.", ["dat", "die", "hem"], 0, None, ("het-woord → dat.", "het → dat."))]),
    review([
      CH("Ik heb ___ boek gelezen. (11.9: this, het-word)", ["dit", "deze"], 0, None, ("het → dit.", "dit.")),
      CH("Ik heb het formulier ___. (15.4: invullen)", ["ingevuld", "geinvuld", "invulde"], 0, None, ("in + ge + vuld.", "ingevuld.")),
      CH("Die ___ ik in de map gestopt. (13.5)", ["heb", "ben"], 0, None, ("stoppen → hebben.", "heb.")),
      CH("Het ligt ___ je bureau. (12.8)", ["op", "in", "onder"], 0, None, ("op.", "on.")),
      CH("Gisteren ___ ik de brief. (15.8: krijgen)", ["kreeg", "krijgde", "krijg"], 0, None, ("krijgen → kreeg.", "kreeg."))]),
    say([("Answer: Where's the letter? (It's on the table.)", "Hij ligt op tafel."), ("Answer: Do you know the new neighbor? (Yes, he's nice.)", "Ja, die is aardig."), ("Answer: Have you filled in the form? (Yes, I did it yesterday.)", "Ja, dat heb ik gisteren gedaan.")]),
  ])

# ---------------------------------------------------------------- 15.12
lessons["t15-12"] = dict(number="15.12", nl="Lange woorden lezen", en="Reading long official words",
  goals=["Split long compound words into parts", "Know linking letters -s- and -en- in compounds", "Read official words like betalingsregeling and inkomstenbelasting quickly"],
  sections=[
    info("Lange woorden in stukjes", "Long words in pieces", tableNl=True, table=[
      ["woord", "stukjes", "betekenis"], ["betalingsregeling", "betaling · s · regeling", "payment plan"], ["inkomstenbelasting", "inkomsten · belasting", "income tax"],
      ["huisartsenpraktijk", "huisarts · en · praktijk", "GP practice"], ["rijbewijsaanvraag", "rijbewijs · aanvraag", "license application"], ["verzekeringsmaatschappij", "verzekering · s · maatschappij", "insurance company"],
      ["burgerservicenummer", "burger · service · nummer", "citizen service number"]], paragraphs=[
      "Official Dutch loves long words. Don't panic: look for words you know inside. The LAST part tells you what it is: a betalingsregeling is a kind of regeling (arrangement).",
      "Linking letters: often an -s- (betaling-s-regeling, verzekering-s-maatschappij) or -en- (huisarts-en-praktijk) between the parts. They don't change the meaning.",
      "Stress (13.12): compounds stress the first PART. Inside that part the normal rules still count, so be- stays unstressed: beTAlingsregeling, INkomstenbelasting, HUISartsenpraktijk.",
      "Dictionary tip (7.9): can't find the whole word? Look up the pieces."]),
    choice("Wat is het laatste stuk (het hoofdwoord)?", "What's the last part (the head word)?", [
      CH("zorgverzekeraar", ["verzekeraar", "zorg", "verzeker"], 0, "health insurer", ("Het laatste stuk zegt wat het is.", "Last part.")),
      CH("afvalkalender", ["kalender", "afval", "val"], 0, "waste calendar", ("kalender.", "calendar.")),
      CH("verhuisdoos", ["doos", "verhuis", "huis"], 0, "moving box", ("doos.", "box.")),
      CH("parkeervergunning", ["vergunning", "parkeer", "gunning"], 0, "parking permit", ("vergunning = permit.", "permit."))]),
    choice("Wat betekent het?", "What does it mean?", [
      CH("de huurtoeslagaanvraag", ["application for rent allowance", "rent increase", "allowance payment"], 0, None, ("huur · toeslag · aanvraag.", "rent · allowance · application.")),
      CH("de ziekmeldingsprocedure", ["procedure for calling in sick", "doctor's appointment", "sick pay"], 0, None, ("ziekmelding · s · procedure.", "sick report procedure.")),
      CH("de fietsenstalling", ["bike parking", "bike shop", "bike theft"], 0, None, ("fiets · en · stalling.", "bike parking.")),
      CH("de inschrijfdatum", ["the registration date", "the date of birth", "the registration form"], 0, None, ("inschrijf · datum.", "register · date."))]),
    repeat([("betalingsregeling", "payment plan"), ("inkomstenbelasting", "income tax"), ("burgerservicenummer", "citizen service number"), ("verzekeringsmaatschappij", "insurance company"), ("huisartsenpraktijk", "GP practice")]),
    spell([("aangifte", "report · tax return"), ("toeslag", "allowance"), ("rijbewijs", "driver's license")]),
    say([("Say: I want a payment plan.", "Ik wil een betalingsregeling."), ("Say: Here is my citizen service number.", "Hier is mijn burgerservicenummer."), ("Say: I'm calling the insurance company.", "Ik bel de verzekeringsmaatschappij.")]),
  ])

# ---------------------------------------------------------------- 15.13
lessons["t15-13"] = dict(number="15.13", nl="Luisteren: aan de balie", en="Listening: at the counter",
  goals=["Follow a conversation at a government counter", "Catch what you need to bring and the next step", "Review all of Thema 15"],
  sections=[
    vocab([V("het nummertje", "the queue ticket", "ut NUHM-mur-tyuh"), V("aan de beurt", "next (your turn)", "aahn duh BEURT"), V("meenemen", "to bring", "MAY-nay-muh"),
           V("ontbreken", "to be missing", "ont-BRAY-kuh"), V("opnieuw", "again", "op-NEEW"), V("de bevestiging", "the confirmation", "duh buh-VES-tuh-khing")]),
    text("Bij de gemeente", "At the municipality", [
      L("Nummer 47, balie 3 alstublieft.", "Number 47, counter 3 please.", "omroep"),
      L("Goedemorgen. Ik kom mijn nieuwe ID-kaart aanvragen.", "Good morning. I'm here to apply for my new ID card.", "Taylor"),
      L("Goedemorgen. Heeft u een pasfoto meegenomen?", "Good morning. Did you bring a passport photo?", "medewerker"),
      L("Ja, hier. En mijn oude paspoort.", "Yes, here. And my old passport.", "Taylor"),
      L("Hm, deze foto is te oud. Hij mag maximaal zes maanden oud zijn. Er zit een fotograaf om de hoek.", "Hm, this photo is too old. It can be at most six months old. There's a photographer around the corner.", "medewerker"),
      L("O, dat wist ik niet. Moet ik dan een nieuwe afspraak maken?", "Oh, I didn't know that. Do I have to make a new appointment then?", "Taylor"),
      L("Nee hoor. Als u binnen een uur terugkomt, help ik u meteen. U hoeft geen nieuw nummertje te trekken.", "No, no. If you come back within an hour, I'll help you right away. You don't need to take a new ticket.", "medewerker"),
      L("Super, dank u wel! Tot zo.", "Great, thank you! See you soon.", "Taylor")],
      "A made-up conversation."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor wil een nieuw paspoort.", False, "Taylor wants a new passport.", "Nee, een ID-kaart.", "No, an ID card."),
      TF("De pasfoto is te oud.", True, "The photo is too old.", "Ja, maximaal zes maanden.", "Yes, max six months."),
      TF("Taylor moet een nieuwe afspraak maken.", False, "Taylor must make a new appointment.", "Nee, binnen een uur terugkomen.", "No, come back within an hour."),
      TF("Er zit een fotograaf om de hoek.", True, "There's a photographer around the corner.", "Ja.", "Yes.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("Nummer 47, balie 3 alstublieft.", ["Nummer 47, balie 3 alstublieft.", "Nummer 74, balie 3 alstublieft.", "Nummer 47, balie 13 alstublieft."], 0),
      ("Hij mag maximaal zes maanden oud zijn.", ["Hij mag maximaal zes maanden oud zijn.", "Hij mag maximaal zes jaar oud zijn.", "Hij moet zes maanden oud zijn."], 0),
      ("U hoeft geen nieuw nummertje te trekken.", ["U hoeft geen nieuw nummertje te trekken.", "U moet een nieuw nummertje trekken.", "U hoeft geen nieuwe afspraak."], 0)]),
    review([
      CH("Een rijbewijs uit de VS mag je hier gebruiken voor … (15.1)", ["185 dagen", "5 jaar"], 0, None, ("185 dagen.", "185 days.")),
      CH("Wat is je BSN? (15.2)", ["burgerservicenummer", "bankrekening", "betalingskenmerk"], 0, None, ("BSN.", "BSN.")),
      CH("Een boete niet op tijd betaald: eerste verhoging … (15.3)", ["+50%", "+5%", "niets"], 0, None, ("+50%.", "+50%.")),
      CH("Vroeger ___ ik in Ohio. (15.5)", ["woonde", "woonte"], 0, None, ("woonde.", "woonde.")),
      CH("Een bank vraagt nooit … (15.7)", ["je pincode", "je naam"], 0, None, ("pincode.", "PIN.")),
      CH("Gisteren ___ ik naar de gemeente. (15.8)", ["ging", "gaande", "gegaan"], 0, None, ("ging.", "ging.")),
      CH("Fiets gestolen, geen spoed. Je … (15.10)", ["doet online aangifte / belt 0900-8844", "belt 112"], 0, None, ("Geen spoed.", "No emergency.")),
      CH("Waar is de brief? — Ik heb ___ gelezen. (15.11)", ["hem", "het", "ze"], 0, None, ("de brief → hem.", "hem."))], title="Herhaling Thema 15", en="Review of Theme 15"),
    say([("Say you're here to apply for an ID card.", "Ik kom een ID-kaart aanvragen."), ("Ask if you need to make a new appointment.", "Moet ik een nieuwe afspraak maken?"), ("Say you didn't know that.", "Dat wist ik niet.")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
