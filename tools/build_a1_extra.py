"""Extra A1 themes (reference generator; edit the JSON directly afterwards): Thema 9 "Alles op een rij" — t9-06 … t9-14
(t9-01 … t9-05 are the former review lessons H1–H5) — and Thema 10 "Extra oefenen" — t10-01 … t10-05.
The topics of 9.6–9.14 follow the order of the Can't Dutch This A1 Moduleboek (lessons 5–7 + bonus); all texts, names,
sentences and exercises are written for this site."""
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

# Topics of 9.6–9.14 follow the order of the Can't Dutch This A1 Moduleboek (lessons 5–7 + bonus); every text,
# sentence and name here is our own. Thema 10 is extra practice: deze/die/dit/dat, the Tweede Kamer (live poll graph),
# the minimum wage (live table) and informal words.

# ---------------------------------------------------------------- 9.6
lessons["t9-06"] = dict(number="9.6", nl="Ik ruim de keuken op", en="Separable verbs in every tense",
  goals=["Split a separable verb: ik ruim … op", "Use it in the past: ik ruimde … op", "Make the participle: opgeruimd, meegenomen, uitgegaan"],
  sections=[
    vocab([V("opruimen", "to tidy up", "OP-rœy-muh"), V("meenemen", "to take along", "MAY-nay-muh"), V("afwassen", "to do the dishes", "AF-wah-suh"),
           V("uitgaan", "to go out", "ŒYT-khaan"), V("opstaan", "to get up", "OP-staan"), V("aankomen", "to arrive", "AAN-koh-muh"),
           V("opeten", "to eat up", "OP-ay-tuh"), V("terugkomen", "to come back", "tuh-RUKH-koh-muh"), V("uitstappen", "to get off (a bus, train)", "ŒYT-stah-puh"),
           V("afmaken", "to finish", "AF-mah-kuh")]),
    info("Een werkwoord in twee stukken", "A verb in two pieces", tableNl=True, table=[
      ["", "nu", "vroeger", "voltooid"], ["opruimen", "ik ruim … op", "ik ruimde … op", "ik heb … opgeruimd"],
      ["meenemen", "ik neem … mee", "ik nam … mee", "ik heb … meegenomen"], ["uitgaan", "ik ga … uit", "ik ging … uit", "ik ben … uitgegaan"],
      ["opstaan", "ik sta … op", "ik stond … op", "ik ben … opgestaan"]], paragraphs=[
      "Some verbs have a small front part: op, mee, af, uit, aan, terug … In the dictionary they're one word: opruimen. In a normal sentence they split: the verb goes to place 2, the small part goes to the very end: Ik ruim mijn kamer op.",
      "Past tense: the same split. Ik ruimde gisteren mijn kamer op. Ik nam een tas mee.",
      "Perfect tense: the pieces come back together, with ge- in the middle: op + ge + ruimd = opgeruimd. Hebben or zijn? The same as the plain verb: gaan → ik ben gegaan, so uitgaan → ik ben uitgegaan.",
      "With a second verb (willen, moeten, gaan …) the whole verb stays together at the end: Ik moet mijn kamer opruimen.",
      "Stress: the front part gets the stress: OPruimen, MEEnemen, UITgaan."],
      examples=[("Ik sta om zeven uur op.", "I get up at seven."), ("Gisteren ruimde ik de keuken op.", "Yesterday I tidied the kitchen."), ("We zijn zaterdag uitgegaan.", "We went out on Saturday.")]),
    text("Zondag", "Sunday", [
      L("Wat heb je gisteren gedaan?", "What did you do yesterday?", "Rik"),
      L("Ik ben met vrienden uitgegaan. We kwamen pas om twee uur thuis.", "I went out with friends. We didn't get home until two.", "Jolien"),
      L("En vandaag?", "And today?", "Rik"),
      L("Vandaag sta ik laat op. Daarna ruim ik de woonkamer op en was ik af.", "Today I'm getting up late. Then I'll tidy the living room and do the dishes.", "Jolien"),
      L("Neem je vanavond je gitaar mee? We spelen om acht uur.", "Will you bring your guitar tonight? We're playing at eight.", "Rik"),
      L("Ja, ik neem hem mee. Tot vanavond!", "Yes, I'll bring it. See you tonight!", "Jolien")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Jolien is gisteren uitgegaan.", True, "Jolien went out yesterday.", "Ja, met vrienden.", "Yes, with friends."),
      TF("Jolien staat vandaag vroeg op.", False, "Jolien gets up early today.", "Nee, ze staat laat op.", "No, late."),
      TF("Jolien neemt haar gitaar mee.", True, "Jolien brings her guitar.", "Ja: Ik neem hem mee.", "Yes."),
      TF("Ze spelen om zes uur.", False, "They play at six.", "Nee, om acht uur.", "No, at eight.")]),
    conj([
      ("Ik ___ de keuken ___.", "opruimen", ["ruim", "op"], "I tidy the kitchen.", "ik ruim … op", "Verb in place 2, op at the end."),
      ("Hoe laat ___ jij ___?", "opstaan", ["sta", "op"], "What time do you get up?", "Vraag: sta jij … op.", "Question: no -t after jij."),
      ("Wij ___ de trein in Utrecht ___.", "uitstappen", ["stappen", "uit"], "We get off the train in Utrecht.", "wij stappen … uit", "wij stappen … uit"),
      ("Gisteren ___ ik een taart ___. (meenemen, vroeger)", "meenemen", ["nam", "mee"], "Yesterday I brought a cake.", "nemen → nam (vroeger).", "Past of nemen: nam."),
      ("Ik heb de keuken ___.", "opruimen", "opgeruimd", "I have tidied the kitchen.", "op + ge + ruimd.", "ge- in the middle."),
      ("Zij is gisteren ___.", "uitgaan", "uitgegaan", "She went out yesterday.", "uit + ge + gaan; met zijn.", "With zijn, like gaan."),
      ("Wanneer ___ de trein ___?", "aankomen", ["komt", "aan"], "When does the train arrive?", "de trein komt … aan", "komt … aan")]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik ruim morgen de zolder op.", "Ik opruim morgen de zolder.", "Ik ruim op morgen de zolder."], 0, "I'll tidy the attic tomorrow.", ("Het kleine stuk gaat naar het eind.", "The small part goes to the end.")),
      CH(None, ["Ik moet de garage opruimen.", "Ik moet de garage ruimen op.", "Ik moet op de garage ruimen."], 0, "I have to tidy the garage.", ("Met moeten blijft het werkwoord heel, aan het eind.", "With moeten it stays whole, at the end.")),
      CH(None, ["Ik heb alles meegenomen.", "Ik heb alles gemeenomen.", "Ik heb alles meegenemen."], 0, "I took everything along.", ("mee + ge + nomen.", "mee + ge + nomen.")),
      CH(None, ["We zijn laat thuisgekomen.", "We hebben laat thuisgekomen."], 0, "We came home late.", ("komen → zijn.", "komen takes zijn."))]),
    order([(["ik", "was", "na", "het", "eten", "af"], "Ik was na het eten af.", "I do the dishes after dinner."),
           (["wanneer", "kom", "je", "terug"], "Wanneer kom je terug?", "When are you coming back?"),
           (["ik", "ben", "om", "zes", "uur", "opgestaan"], "Ik ben om zes uur opgestaan.", "I got up at six.")]),
    say([("Say what time you get up.", "Ik sta om … uur op."), ("Say what you'll bring to a party.", "Ik neem … mee."), ("Say when you last went out.", "Ik ben … uitgegaan.")]),
  ])

# ---------------------------------------------------------------- 9.7
lessons["t9-07"] = dict(number="9.7", nl="Mag ik een koffie?", en="At a café: ordering in Dutch",
  goals=["Tell the waiter you're learning Dutch and ask to keep speaking Dutch", "Order a drink and something to eat, with oat milk or without sugar", "Ask for the restroom and the check, and pay by card"],
  sections=[
    vocab([V("de ober", "the waiter", "duh OH-bur"), V("bestellen", "to order", "buh-STEL-luh"), V("de havermelk", "oat milk", "duh HAH-vur-melk"),
           V("zonder suiker", "without sugar", "ZON-dur SŒY-kur"), V("de wc", "the restroom", "duh way-SAY"), V("de rekening", "the check · bill", "duh RAY-kuh-ning"),
           V("pinnen", "to pay by card", "PIN-nuh"), V("het glas", "the glass", "ut KHLAHS"), V("de bitterbal", "the crispy meat snack ball", "duh BIT-tur-bahl"),
           V("komt eraan", "coming right up", "komt ur-AAN")]),
    info("Ik leer Nederlands!", "I'm learning Dutch!", paragraphs=[
      "Many Dutch people switch to English as soon as they hear an accent — to be friendly. If you want to practice, say it first: Ik leer Nederlands. Kunnen we Nederlands spreken? (I'm learning Dutch. Can we speak Dutch?) Most people will happily slow down.",
      "Ordering: Mag ik een koffie? / Ik wil graag een thee. / Voor mij een biertje, alstublieft. Asking: Heeft u ook havermelk? Is er iets zonder vlees?",
      "Paying: Mag ik de rekening? (May I have the check?) Kan ik pinnen? (Can I pay by card?) Many places only take cards. A tip isn't required; rounding up or a few euros for good service is common, not the 15–20% of the US.",
      "Useful: Waar is de wc? Nog een, graag! (Another one, please!) Proost! (Cheers!)"],
      examples=[("Ik leer Nederlands. Kunnen we Nederlands spreken?", "I'm learning Dutch. Can we speak Dutch?"), ("Mag ik een koffie met havermelk?", "May I have a coffee with oat milk?"), ("Mag ik de rekening?", "May I have the check?")]),
    text("In het café", "At the café", [
      L("Goedemiddag! Wat mag het zijn?", "Good afternoon! What can I get you?", "ober"),
      L("Goedemiddag. Ik leer Nederlands. Kunnen we Nederlands spreken?", "Good afternoon. I'm learning Dutch. Can we speak Dutch?", "Taylor"),
      L("Prima! Wat neem je?", "Great! What will you have?", "ober"),
      L("Mag ik een cappuccino met havermelk, zonder suiker?", "May I have a cappuccino with oat milk, without sugar?", "Taylor"),
      L("Komt eraan. Wil je er iets bij? We hebben appeltaart.", "Coming right up. Would you like something with it? We have apple pie.", "ober"),
      L("Lekker, graag. En waar is de wc?", "Nice, yes please. And where's the restroom?", "Taylor"),
      L("Achterin, links.", "At the back, on the left.", "ober"),
      L("Mag ik de rekening? Kan ik pinnen?", "May I have the check? Can I pay by card?", "Taylor"),
      L("Ja hoor. Dat is dan zeven euro vijftig.", "Sure. That'll be seven fifty.", "ober")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor wil Nederlands spreken.", True, "Taylor wants to speak Dutch.", "Ja: Kunnen we Nederlands spreken?", "Yes."),
      TF("Taylor wil suiker in de koffie.", False, "Taylor wants sugar.", "Nee, zonder suiker.", "No, without sugar."),
      TF("De wc is achterin, rechts.", False, "The restroom is at the back, on the right.", "Nee, links.", "No, on the left."),
      TF("Taylor betaalt met de pinpas.", True, "Taylor pays by card.", "Ja: Kan ik pinnen? — Ja hoor.", "Yes.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("Je wilt Nederlands oefenen met de ober.", ["Ik leer Nederlands. Kunnen we Nederlands spreken?", "Spreekt u Engels?", "Ik begrijp het niet."], 0, None, ("Zeg het eerst!", "Say it first!")),
      CH("Je wilt betalen.", ["Mag ik de rekening?", "Mag ik de wc?", "Proost!"], 0, None, ("de rekening = the check.", "the check.")),
      CH("Je drinkt geen koemelk.", ["Heeft u ook havermelk?", "Nog een, graag!", "Komt eraan."], 0, None, ("havermelk = oat milk.", "oat milk.")),
      CH("De ober zegt: 'Komt eraan.' Dat betekent:", ["It's coming right up.", "It's sold out.", "Come here."], 0, None, ("komt eraan.", "coming right up.")),
      CH("Je wilt nog een drankje.", ["Nog een, graag!", "De rekening, graag!", "Tot ziens!"], 0, None, ("nog een = another one.", "another one."))]),
    match("Wat hoort bij elkaar?", "What goes together?", [["de rekening", "the check"], ["pinnen", "to pay by card"], ["zonder suiker", "without sugar"], ["de wc", "the restroom"], ["Proost!", "Cheers!"], ["de ober", "the waiter"]]),
    order([(["mag", "ik", "een", "glas", "water"], "Mag ik een glas water?", "May I have a glass of water?"),
           (["kunnen", "we", "Nederlands", "spreken"], "Kunnen we Nederlands spreken?", "Can we speak Dutch?")]),
    say([("Tell the waiter you're learning Dutch.", "Ik leer Nederlands. Kunnen we Nederlands spreken?"), ("Order your favorite drink.", "Mag ik een …?"), ("Ask for the check.", "Mag ik de rekening?")]),
  ])

# ---------------------------------------------------------------- 9.8
lessons["t9-08"] = dict(number="9.8", nl="Wanneer, hoe en waar?", en="Word order: time – manner – place",
  goals=["Put the middle part in order: time, manner, place", "Put the other verbs at the very end", "Place the person you give something to"],
  sections=[
    info("Links – midden – rechts", "Left – middle – right", tableNl=True, table=[
      ["links", "midden: wanneer · hoe · waar", "rechts"], ["Ik fiets", "morgen · met Sanne · naar school.", ""],
      ["Wij gaan", "vanavond · samen · in de stad", "eten."], ["Hij heeft", "gisteren · hard · op kantoor", "gewerkt."]], paragraphs=[
      "You know the three parts (9.3): left = subject + the verb that changes; right = the other verbs; middle = everything else.",
      "In the middle, a good order is: WHEN (time) – HOW (manner, with whom) – WHERE (place). Ik ga morgen met de trein naar Gent. English often says it the other way around: I'm going to Ghent by train tomorrow.",
      "Start with the time? Then the verb comes right after it, before the subject (inversion): Morgen ga ik met de trein naar Gent.",
      "Giving something to someone: Ik geef mijn moeder een boek (person first, no aan) or Ik geef een boek aan mijn moeder (with aan, person after the thing). Both are fine.",
      "A question with a question word: question word – verb – subject – rest: Waarom ga je morgen naar Gent?"],
      examples=[("We eten vanavond samen thuis.", "We're eating at home together tonight."), ("Vanavond eten we samen thuis.", "Tonight we're eating at home together."), ("Ik heb Sanne een kaart gestuurd.", "I sent Sanne a card.")]),
    text("Plannen voor de week", "Plans for the week", [
      L("Maandag werk ik thuis.", "On Monday I work from home.", "Stan"),
      L("Dinsdag fiets ik met Fatma naar de markt.", "On Tuesday I bike to the market with Fatma.", "Stan"),
      L("Woensdag ga ik na het werk snel naar de sportschool.", "On Wednesday I quickly go to the gym after work.", "Stan"),
      L("Donderdag geef ik mijn zus haar cadeau.", "On Thursday I give my sister her present.", "Stan"),
      L("En vrijdag? Vrijdag doe ik helemaal niets!", "And Friday? On Friday I do absolutely nothing!", "Stan")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Stan werkt maandag op kantoor.", False, "Stan works at the office on Monday.", "Nee, thuis.", "No, at home."),
      TF("Dinsdag fietst Stan met Fatma.", True, "On Tuesday Stan bikes with Fatma.", "Ja, naar de markt.", "Yes, to the market."),
      TF("Woensdag gaat Stan voor het werk naar de sportschool.", False, "On Wednesday Stan goes to the gym before work.", "Nee, na het werk.", "No, after work."),
      TF("Vrijdag doet Stan niets.", True, "On Friday Stan does nothing.", "Ja.", "Yes.")]),
    order([(["ik", "ga", "morgen", "met", "de", "bus", "naar", "Delft"], "Ik ga morgen met de bus naar Delft.", "I'm going to Delft by bus tomorrow."),
           (["morgen", "ga", "ik", "met", "de", "bus", "naar", "Delft"], "Morgen ga ik met de bus naar Delft.", "Tomorrow I'm going to Delft by bus."),
           (["we", "hebben", "gisteren", "samen", "in", "het", "park", "gegeten"], "We hebben gisteren samen in het park gegeten.", "We ate in the park together yesterday."),
           (["ik", "geef", "mijn", "vader", "een", "boek"], "Ik geef mijn vader een boek.", "I'm giving my father a book."),
           (["waarom", "moet", "je", "vandaag", "zo", "vroeg", "weg"], "Waarom moet je vandaag zo vroeg weg?", "Why do you have to leave so early today?")]),
    choice("Welke zin klinkt het best?", "Which sentence sounds best?", [
      CH(None, ["Ik werk vandaag thuis.", "Ik werk thuis vandaag."], 0, "I work at home today.", ("Eerst wanneer, dan waar.", "Time before place.")),
      CH(None, ["Zij fietst elke dag met haar zoon naar school.", "Zij fietst naar school met haar zoon elke dag."], 0, "She bikes her son to school every day.", ("Wanneer – hoe – waar.", "Time – manner – place.")),
      CH(None, ["Vanavond kijken we een film.", "Vanavond we kijken een film."], 0, "Tonight we're watching a movie.", ("Tijd eerst → werkwoord, dan onderwerp.", "Time first → verb, then subject.")),
      CH(None, ["Ik heb de sleutel aan Mo gegeven.", "Ik heb gegeven de sleutel aan Mo."], 0, "I gave the key to Mo.", ("Het deelwoord staat aan het eind.", "The participle goes at the end."))]),
    say([("Say what you're doing tomorrow, with time – how – where.", "Morgen ga ik met … naar …"), ("Say what you did yesterday.", "Gisteren heb ik …"), ("Say what you give a friend for their birthday.", "Ik geef mijn vriend …")]),
  ])

# ---------------------------------------------------------------- 9.9
lessons["t9-09"] = dict(number="9.9", nl="Eén fiets, twee fietsen", en="Plurals: -en, -s or -'s",
  goals=["Make most plurals with -en", "Know when it's -s or -'s", "Keep the vowel sound right in the plural"],
  sections=[
    info("Meer dan één", "More than one", tableNl=True, table=[
      ["regel", "één", "meer"], ["meestal -en", "de fiets", "de fietsen"], ["kort klinkergeluid: dubbele medeklinker", "de bus", "de bussen"],
      ["lang klinkergeluid: één klinker", "het boek · de boom", "de boeken · de bomen"], ["f → v, s → z", "de brief · het huis", "de brieven · de huizen"],
      ["-el, -em, -en, -er, -je → -s", "de tafel · het meisje", "de tafels · de meisjes"], ["eindigt op a, i, o, u, y → -'s", "de oma · de baby", "de oma's · de baby's"],
      ["veel woorden op -ie → -s", "de vakantie", "de vakanties"], ["woorden uit een andere taal", "het café · de tram", "de cafés · de trams"]], paragraphs=[
      "Most nouns get -en. Plural words are always de: het boek → de boeken.",
      "Keep the sound the same (5.4, 5.6): a short vowel needs a double consonant (de bus → bussen); a long vowel in an open syllable needs only one letter (de boom → bomen).",
      "-s after endings that would sound odd with -en: -el, -em, -en, -er, -je (tafels, bezems, keukens, kamers, meisjes) and many words from English or French (cafés, trams).",
      "-'s (with an apostrophe) after a single a, i, o, u or y at the end, so the vowel stays long: oma's, taxi's, foto's, menu's, baby's.",
      "A few are irregular — just learn them: het kind → de kinderen, het ei → de eieren, de stad → de steden."]),
    choice("Wat is het meervoud?", "What's the plural?", [
      CH("de tafel", ["de tafels", "de tafelen", "de tafel's"], 0, None, ("-el → -s.", "-el → -s.")),
      CH("de foto", ["de foto's", "de fotos", "de fotoen"], 0, None, ("eindigt op o → -'s.", "Ends in o → -'s.")),
      CH("de kat", ["de katten", "de katen", "de kats"], 0, None, ("kort: dubbele t.", "Short vowel: double t.")),
      CH("de maan", ["de manen", "de maanen", "de maans"], 0, None, ("lang, open lettergreep: één a.", "Long vowel: one a.")),
      CH("het huis", ["de huizen", "de huisen", "het huizen"], 0, None, ("s → z, en meervoud = de.", "s → z; plural is de.")),
      CH("de brief", ["de brieven", "de briefen", "de briefs"], 0, None, ("f → v.", "f → v.")),
      CH("het meisje", ["de meisjes", "de meisjen", "de meisje's"], 0, None, ("-je → -s.", "-je → -s.")),
      CH("het kind", ["de kinderen", "de kinden", "de kinds"], 0, None, ("onregelmatig.", "Irregular.")),
      CH("de vakantie", ["de vakanties", "de vakantiën", "de vakantie's"], 0, None, ("-ie → -s.", "-ie → -s.")),
      CH("de baby", ["de baby's", "de babys", "de babyen"], 0, None, ("eindigt op y → -'s.", "Ends in y → -'s."))]),
    text("Op de markt", "At the market", [
      L("Twee kilo appels, alstublieft. En vier citroenen.", "Two kilos of apples, please. And four lemons.", "Kiki"),
      L("Verder nog iets?", "Anything else?", "verkoper"),
      L("Ja, een bos bloemen voor mijn oma's. Ik heb er twee!", "Yes, a bunch of flowers for my grandmas. I have two!", "Kiki"),
      L("Leuk! Wilt u ook twee tassen?", "Nice! Would you like two bags too?", "verkoper"),
      L("Nee, dank u. Ik heb mijn eigen tassen bij me.", "No, thanks. I have my own bags with me.", "Kiki")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Kiki koopt vier citroenen.", True, "Kiki buys four lemons.", "Ja.", "Yes."),
      TF("Kiki heeft één oma.", False, "Kiki has one grandma.", "Nee, ze heeft er twee.", "No, two."),
      TF("Kiki neemt twee tassen van de verkoper.", False, "Kiki takes two bags from the seller.", "Nee, ze heeft eigen tassen.", "No, her own bags.")]),
    spell([("bussen", "the buses"), ("bomen", "the trees"), ("lessen", "the lessons")]),
    match("Eén en meer", "One and more", [["het ei", "de eieren"], ["de stad", "de steden"], ["de kamer", "de kamers"], ["de pen", "de pennen"], ["het menu", "de menu's"], ["de les", "de lessen"]],
      instruction="Tap a singular, then its plural."),
    say([("Say how many brothers or sisters you have.", "Ik heb twee broers."), ("Name three things in plural in your room.", "Ik heb … , … en …"), ("Order four apples at the market.", "Vier appels, alstublieft.")]),
  ])

# ---------------------------------------------------------------- 9.10
lessons["t9-10"] = dict(number="9.10", nl="Ik, mij, mijn", en="Pronouns: subject, object and possessive",
  goals=["Use the right form: ik / mij / mijn, hij / hem / zijn …", "Choose the stressed or short form: jij or je, mij or me", "Use ons or onze"],
  sections=[
    info("Alle vormen", "All the forms", tableNl=True, table=[
      ["wie doet het?", "aan wie? (object)", "van wie? (bezit)"], ["ik", "mij / me", "mijn"], ["jij / je", "jou / je", "jouw / je"], ["u", "u", "uw"],
      ["hij", "hem", "zijn"], ["zij / ze", "haar", "haar"], ["het", "het", "—"], ["die / hen (non-binair)", "hen / die", "hun / diens"],
      ["wij / we", "ons", "ons / onze"], ["jullie", "jullie", "jullie"], ["zij / ze", "hen / hun / ze", "hun"]], paragraphs=[
      "Who does it (subject): Ik bel. Who it happens to (object): Hij belt mij. Whose it is (possessive): Dat is mijn telefoon.",
      "Many forms have a stressed and a short one, just like in speech: jij/je, wij/we, zij/ze, mij/me. Use the short one normally and the long one for stress or contrast: Waar woon je? — In Utrecht. En jij? (stress on jij).",
      "ons or onze: ons with a het-word (ons huis), onze with a de-word or a plural (onze tuin, onze kinderen). Trick: de-word and onze both end in e.",
      "Non-binary people often use die/hen/hun (more in A2, lesson 18.3). If you're not sure, just ask."],
      examples=[("Hij geeft haar zijn fiets.", "He gives her his bike."), ("Kun je me helpen? — Ik help jou altijd!", "Can you help me? — I always help you!"), ("Dit is ons huis en dat is onze tuin.", "This is our house and that's our yard.")]),
    choice("Kies de goede vorm", "Choose the right form", [
      CH("Ik zie ___ morgen. (hij)", ["hem", "hij", "zijn"], 0, None, ("object: hem.", "Object: hem.")),
      CH("Is dit ___ jas? (jij)", ["jouw", "jou", "jij"], 0, None, ("bezit: jouw.", "Possessive: jouw.")),
      CH("Zij belt ___ elke dag. (ik)", ["me", "mijn", "ik"], 0, None, ("object: me / mij.", "Object: me.")),
      CH("Dat is ___ auto. (wij, de auto)", ["onze", "ons"], 0, None, ("de-woord → onze.", "de-word → onze.")),
      CH("Dat is ___ huis. (wij, het huis)", ["ons", "onze"], 0, None, ("het-woord → ons.", "het-word → ons.")),
      CH("Waar is Fatma? Ik heb ___ niet gezien.", ["haar", "zij", "hun"], 0, None, ("object van zij: haar.", "Object of zij: haar.")),
      CH("Mijn buren zijn op vakantie. Ik geef ___ planten water.", ["hun", "hen", "ze"], 0, None, ("bezit: hun.", "Possessive: hun.")),
      CH("Ik woon in Utrecht. En ___? (stress)", ["jij", "je"], 0, None, ("Met nadruk: jij.", "Stressed: jij."))]),
    text("De verhuizing", "The move", [
      L("Is dit jouw doos of mijn doos?", "Is this your box or my box?", "Lisanne"),
      L("Dat is mijn doos. Jouw dozen staan in de gang.", "That's my box. Your boxes are in the hallway.", "Ties"),
      L("En de lamp? Is die van ons?", "And the lamp? Is it ours?", "Lisanne"),
      L("Nee, die is van mijn broer. Ik geef hem de lamp morgen terug.", "No, it's my brother's. I'll give him the lamp back tomorrow.", "Ties"),
      L("Oké. Help je me even met onze bank?", "Okay. Will you help me with our couch for a second?", "Lisanne"),
      L("Natuurlijk help ik je!", "Of course I'll help you!", "Ties")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De dozen van Lisanne staan in de gang.", True, "Lisanne's boxes are in the hallway.", "Ja: Jouw dozen staan in de gang.", "Yes."),
      TF("De lamp is van Lisanne.", False, "The lamp is Lisanne's.", "Nee, van de broer van Ties.", "No, Ties's brother's."),
      TF("Ties helpt Lisanne met de bank.", True, "Ties helps Lisanne with the couch.", "Ja.", "Yes.")]),
    conj([
      ("Ken jij Mo? Ja, ik ken ___ goed. (hij)", "hij", "hem", "Do you know Mo? Yes, I know him well.", "object: hem.", "Object: hem."),
      ("Dit is ___ kat. (zij, enkelvoud)", "zij", "haar", "This is her cat.", "bezit: haar.", "Possessive: haar."),
      ("Kom je bij ___ eten? (wij)", "wij", "ons", "Are you coming to eat at our place?", "object: ons.", "Object: ons."),
      ("Jullie hebben ___ fietsen buiten gezet. (jullie)", "jullie", "jullie", "You put your bikes outside.", "jullie = jullie.", "Same form.")]),
    say([("Say whose phone this is.", "Dit is mijn telefoon."), ("Ask a friend to help you.", "Kun je me helpen?"), ("Describe your home with ons/onze.", "Ons huis is … en onze tuin is …")]),
  ])

# ---------------------------------------------------------------- 9.11
lessons["t9-11"] = dict(number="9.11", nl="Nooit, niemand, nergens", en="Saying no: niet, geen, nooit, niemand, nergens, niets",
  goals=["Use niet and geen", "Use nooit, niemand, nergens, niets and niet meer", "Put niet in the right place"],
  sections=[
    vocab([V("niet", "not", "NEET"), V("geen", "no · not a · not any", "KHAYN"), V("nooit", "never", "NOYT"), V("niemand", "nobody", "NEE-mahnt"),
           V("nergens", "nowhere", "NER-khuns"), V("niets", "nothing", "NEETS"), V("niet meer", "not anymore", "neet MAYR"), V("nog niet", "not yet", "nokh NEET")]),
    info("Nee zeggen", "Saying no", paragraphs=[
      "geen = not + een, or no + a noun without de/het: Ik heb geen auto. Ik drink geen koffie.",
      "niet = everything else: Ik kom niet. Het is niet koud. Ik heb de auto niet.",
      "Where does niet go? Usually between the middle and the end: Ik heb de brief niet gelezen. But niet comes BEFORE a direction or place with a preposition: Ik ga vandaag niet naar school.",
      "The other no-words go where you'd put niet: Ik heb hem nooit gezien. Ik heb niemand gebeld. Ik kan mijn sleutels nergens vinden. Er is niets in de koelkast.",
      "Only one no-word per sentence! Not 'ik zie niet niemand' but Ik zie niemand. (English: I don't see anybody / I see nobody.)"],
      examples=[("Ik heb vandaag niemand gesproken.", "I haven't spoken to anyone today."), ("Ik rook niet meer.", "I don't smoke anymore."), ("Ik ben nog nooit in Amsterdam geweest.", "I've never been to Amsterdam.")]),
    text("Een slechte dag", "A bad day", [
      L("Wat is er? Je kijkt niet blij.", "What's wrong? You don't look happy.", "Marloes"),
      L("Ik kan mijn telefoon nergens vinden.", "I can't find my phone anywhere.", "Jasper"),
      L("Heb je hem niet in je tas gestopt?", "Didn't you put it in your bag?", "Marloes"),
      L("Nee, daar zit niets in. En niemand heeft hem gezien.", "No, there's nothing in there. And nobody has seen it.", "Jasper"),
      L("Ik bel je even … Hoor je dat? Hij ligt onder de bank!", "I'll call you … Do you hear that? It's under the couch!", "Marloes"),
      L("O nee! Daar kijk ik nooit.", "Oh no! I never look there.", "Jasper")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Jasper kan zijn telefoon niet vinden.", True, "Jasper can't find his phone.", "Ja, nergens.", "Yes, nowhere."),
      TF("De telefoon zit in zijn tas.", False, "The phone is in his bag.", "Nee, er zit niets in de tas.", "No, nothing in the bag."),
      TF("De telefoon ligt onder de bank.", True, "The phone is under the couch.", "Ja.", "Yes.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("Ik heb ___ tijd.", ["geen", "niet", "nooit"], 0, None, ("geen + zelfstandig naamwoord.", "geen + noun.")),
      CH("Er is ___ thuis. (nobody)", ["niemand", "niets", "nergens"], 0, None, ("niemand = nobody.", "nobody.")),
      CH("Ik heb ___ gegeten. (nothing)", ["niets", "niemand", "geen"], 0, None, ("niets = nothing.", "nothing.")),
      CH("Ik woon ___ in Amsterdam. (not anymore)", ["niet meer", "nog niet", "nooit"], 0, None, ("niet meer = not anymore.", "not anymore.")),
      CH("Ik heb mijn huiswerk ___ gemaakt. (not yet)", ["nog niet", "niet meer", "niets"], 0, None, ("nog niet = not yet.", "not yet.")),
      CH("Ik vind mijn sleutels ___. (nowhere)", ["nergens", "niemand", "nooit"], 0, None, ("nergens = nowhere.", "nowhere."))]),
    choice("Waar staat niet?", "Where does niet go?", [
      CH(None, ["Ik ga morgen niet naar school.", "Ik ga morgen naar school niet."], 0, "I'm not going to school tomorrow.", ("niet voor naar + plaats.", "niet before a direction.")),
      CH(None, ["Ik heb de film niet gezien.", "Ik heb niet de film gezien."], 0, "I haven't seen the movie.", ("niet voor het deelwoord.", "niet before the participle.")),
      CH(None, ["Ik zie niemand.", "Ik zie niet niemand."], 0, "I don't see anybody.", ("Eén nee-woord!", "Only one no-word!"))]),
    order([(["ik", "ben", "nog", "nooit", "in", "Parijs", "geweest"], "Ik ben nog nooit in Parijs geweest.", "I've never been to Paris."),
           (["ik", "heb", "vandaag", "niemand", "gebeld"], "Ik heb vandaag niemand gebeld.", "I haven't called anyone today.")]),
    say([("Say something you never eat.", "Ik eet nooit …"), ("Say you don't have a car.", "Ik heb geen auto."), ("Say you haven't done something yet.", "Ik heb … nog niet …")]),
  ])

# ---------------------------------------------------------------- 9.12
lessons["t9-12"] = dict(number="9.12", nl="Een mooi huis, de mooie tuin", en="Adjectives: with or without -e",
  goals=["Add -e to an adjective before a noun", "Know the one exception: een + het-word", "Leave the -e off after the verb"],
  sections=[
    info("Wanneer een -e?", "When an -e?", tableNl=True, table=[
      ["", "de-woord", "het-woord"], ["de / het", "de mooie tuin", "het mooie huis"], ["een", "een mooie tuin", "een mooi huis  ← geen -e!"],
      ["mijn, jouw, ons …", "mijn mooie tuin", "mijn mooie huis"], ["geen", "geen mooie tuin", "geen mooi huis"], ["meervoud", "mooie tuinen", "mooie huizen"],
      ["na het werkwoord", "De tuin is mooi.", "Het huis is mooi."]], paragraphs=[
      "Before a noun, an adjective almost always gets -e: de grote stad, een rode fiets, mijn nieuwe telefoon.",
      "The one exception: a het-word with een, geen, elk, welk, zo'n or veel — or with no article at all: een groot huis, geen warm water, lekker brood.",
      "After a verb (zijn, worden, vinden …) there's never an -e: Het huis is groot.",
      "Spelling: keep the sound (9.9): groot → grote, dik → dikke, lief → lieve, grijs → grijze."],
      examples=[("We hebben een klein huis met een grote tuin.", "We have a small house with a big yard."), ("Het oude station is mooi.", "The old station is beautiful."), ("Ik drink graag warme melk.", "I like drinking warm milk.")]),
    choice("Met of zonder -e?", "With or without -e?", [
      CH("een ___ huis (groot)", ["groot", "grote"], 0, None, ("een + het-woord: geen -e.", "een + het-word: no -e.")),
      CH("de ___ fiets (nieuw)", ["nieuwe", "nieuw"], 0, None, ("de-woord: -e.", "de-word: -e.")),
      CH("het ___ boek (dik)", ["dikke", "dik"], 0, None, ("het + woord: -e (en dubbele k).", "het: -e (double k).")),
      CH("De koffie is ___. (warm)", ["warm", "warme"], 0, None, ("na het werkwoord: geen -e.", "After the verb: no -e.")),
      CH("mijn ___ jas (blauw)", ["blauwe", "blauw"], 0, None, ("mijn: altijd -e.", "After mijn: -e.")),
      CH("geen ___ weer (mooi)", ["mooi", "mooie"], 0, None, ("geen + het-woord: geen -e.", "geen + het-word: no -e.")),
      CH("___ appels (rood, meervoud)", ["rode", "rood"], 0, None, ("meervoud: -e.", "Plural: -e.")),
      CH("een ___ man (lief)", ["lieve", "lief"], 0, None, ("de man → -e; f → v.", "de-word → -e; f → v."))]),
    text("Mijn nieuwe huis", "My new home", [
      L("Ik woon sinds kort in een oud huis in het centrum.", "I recently moved into an old house in the center.", "Hanneke"),
      L("Het heeft een kleine keuken, maar een grote woonkamer.", "It has a small kitchen but a big living room.", "Hanneke"),
      L("Achter het huis is een mooie tuin met een hoge boom.", "Behind the house is a beautiful yard with a tall tree.", "Hanneke"),
      L("Mijn oude bank past niet, dus ik zoek een nieuwe bank.", "My old couch doesn't fit, so I'm looking for a new couch.", "Hanneke"),
      L("De buren zijn heel aardig!", "The neighbors are very nice!", "Hanneke")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Hanneke woont in een nieuw huis.", False, "Hanneke lives in a new house.", "Nee, in een oud huis.", "No, an old house."),
      TF("De keuken is klein.", True, "The kitchen is small.", "Ja, een kleine keuken.", "Yes."),
      TF("Hanneke zoekt een nieuwe bank.", True, "Hanneke is looking for a new couch.", "Ja.", "Yes.")]),
    conj([
      ("Ik heb een ___ fiets gekocht. (rood)", "rood", "rode", "I bought a red bike.", "de fiets → rode.", "de-word → -e."),
      ("Dat is een ___ idee! (goed)", "goed", "goed", "That's a good idea!", "een + het idee: geen -e.", "een + het-word: no -e."),
      ("Het ___ meisje heet Liv. (klein)", "klein", "kleine", "The little girl is called Liv.", "het + woord: -e.", "het + noun: -e."),
      ("Mijn kamer is ___. (groot)", "groot", "groot", "My room is big.", "na zijn: geen -e.", "After zijn: no -e.")]),
    say([("Describe your home with two adjectives.", "Ik woon in een … huis met een … keuken."), ("Describe your favorite piece of clothing.", "Ik draag graag mijn … jas."), ("Say what the weather is like.", "Het weer is …")]),
  ])

# ---------------------------------------------------------------- 9.13
lessons["t9-13"] = dict(number="9.13", nl="Er is, er staat, ervan", en="The little word er",
  goals=["Use er + verb to say that something is somewhere: Er staat een fiets voor de deur", "Use er for 'there' instead of naming the place", "Use er + preposition for 'it': ervan, erin, ermee"],
  sections=[
    info("Drie keer er", "Three ways to use er", paragraphs=[
      "1. Er + verb + something new (een, iemand, two, many …): Er staat een fiets voor de deur. (There's a bike in front of the door.) Er zijn veel toeristen in de stad. Er belt iemand.",
      "2. er = there, when the place is already known: Ben je ooit in Rome geweest? — Ja, ik ben er vorig jaar geweest. (Er goes right after the verb.)",
      "3. er + preposition = it/them with things: van het → ervan, in het → erin, met het → ermee, op het → erop. Hou je van pizza? — Ja, ik hou ervan! In a longer sentence the two parts split: Ik heb er niets van gehoord.",
      "For people you don't use er: Ik denk aan mijn moeder → Ik denk aan haar. For things: Ik denk aan mijn huiswerk → Ik denk eraan."],
      examples=[("Er ligt een brief op de tafel.", "There's a letter on the table."), ("Woon je in Utrecht? Ja, ik woon er al twee jaar.", "Do you live in Utrecht? Yes, I've lived there for two years."), ("Wat vind je ervan?", "What do you think of it?")]),
    text("Wat staat er in de koelkast?", "What's in the fridge?", [
      L("Is er nog melk?", "Is there any milk left?", "Liv"),
      L("Ja, er staat een pak in de deur.", "Yes, there's a carton in the door.", "Floris"),
      L("En eieren? Ik wil pannenkoeken bakken.", "And eggs? I want to make pancakes.", "Liv"),
      L("Er liggen er nog drie. Is dat genoeg?", "There are three left. Is that enough?", "Floris"),
      L("Ja, daar kan ik er zes van maken. Hou je ervan?", "Yes, I can make six from those. Do you like them?", "Liv"),
      L("Ik ben er gek op!", "I'm crazy about them!", "Floris")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Er is geen melk meer.", False, "There's no milk left.", "Nee, er staat een pak in de deur.", "No, there's a carton."),
      TF("Er liggen nog drie eieren.", True, "There are three eggs left.", "Ja.", "Yes."),
      TF("Floris houdt niet van pannenkoeken.", False, "Floris doesn't like pancakes.", "Nee, hij is er gek op.", "No, he's crazy about them.")]),
    choice("Kies de goede zin", "Choose the right sentence", [
      CH("There's a cat in the yard.", ["Er zit een kat in de tuin.", "De kat zit er tuin.", "Het is een kat in de tuin."], 0, None, ("Er + werkwoord + iets nieuws.", "er + verb + something new.")),
      CH("Ben je in Gent geweest? — Yes, I was there last year.", ["Ja, ik ben er vorig jaar geweest.", "Ja, ik ben daar er geweest.", "Ja, er ik ben geweest."], 0, None, ("er = there, na het werkwoord.", "er after the verb.")),
      CH("Hou je van koffie? — Yes, I love it.", ["Ja, ik hou ervan.", "Ja, ik hou van het.", "Ja, ik hou het."], 0, None, ("van het → ervan.", "van het → ervan.")),
      CH("Denk je aan je oma? — Yes, I'm thinking of her.", ["Ja, ik denk aan haar.", "Ja, ik denk eraan."], 0, None, ("Persoon: geen er.", "A person: no er.")),
      CH("Wat doe je met die doos? — I'm putting books in it.", ["Ik doe er boeken in.", "Ik doe boeken in het.", "Ik doe het boeken."], 0, None, ("in het → er … in.", "in it → er … in."))]),
    order([(["er", "staat", "een", "fiets", "voor", "de", "deur"], "Er staat een fiets voor de deur.", "There's a bike in front of the door."),
           (["ik", "woon", "er", "al", "vijf", "jaar"], "Ik woon er al vijf jaar.", "I've lived there for five years.")]),
    say([("Say what's on your table right now.", "Er ligt … op mijn tafel."), ("Say how long you've lived in your town, with er.", "Ik woon er al …"), ("Say what you think of Dutch food.", "Ik vind het … / Ik hou ervan.")]),
  ])

# ---------------------------------------------------------------- 9.14
lessons["t9-14"] = dict(number="9.14", nl="Schrijven, schreef, geschreven", en="Irregular verbs in groups",
  goals=["See the patterns in irregular verbs", "Remember the past and the participle of the most common ones", "Use them in sentences"],
  sections=[
    info("Groepjes", "Groups", tableNl=True, table=[
      ["klank", "nu", "vroeger", "voltooid"], ["ij → ee → ee", "schrijven · kijken · blijven", "schreef · keek · bleef", "geschreven · gekeken · gebleven"],
      ["ie / ui → oo → o", "kiezen · vliegen · sluiten", "koos · vloog · sloot", "gekozen · gevlogen · gesloten"],
      ["i → o → o", "drinken · vinden · zingen", "dronk · vond · zong", "gedronken · gevonden · gezongen"],
      ["ee → a → oo", "nemen · breken · spreken", "nam · brak · sprak", "genomen · gebroken · gesproken"],
      ["ee / i → a → ee", "lezen · geven · eten · liggen", "las · gaf · at · lag", "gelezen · gegeven · gegeten · gelegen"],
      ["a / oo → ie → a / oo", "slapen · lopen · vallen", "sliep · liep · viel", "geslapen · gelopen · gevallen"],
      ["los · on their own", "doen · kopen · denken · weten · zijn · hebben", "deed · kocht · dacht · wist · was · had", "gedaan · gekocht · gedacht · geweten · geweest · gehad"]], paragraphs=[
      "Irregular verbs aren't random: many follow a sound pattern. If you know schrijven → schreef → geschreven, you can guess kijken → keek → gekeken and blijven → bleef → gebleven.",
      "Plural in the past: add -en and keep the sound: ik schreef → wij schreven, ik nam → wij namen (one a: open syllable), ik dronk → wij dronken.",
      "Hebben or zijn in the perfect: the same rules as 9.5 — blijven, vallen, gaan, komen take zijn; most others hebben.",
      "Tip: say the three forms out loud as a little rhyme: kijken, keek, gekeken."]),
    conj([
      ("Gisteren ___ ik een lange brief. (schrijven)", "schrijven", "schreef", "Yesterday I wrote a long letter.", "ij → ee: schreef.", "ij → ee."),
      ("We hebben een film ___. (kijken)", "kijken", "gekeken", "We watched a movie.", "kijken → gekeken.", "ij → ee in the participle too."),
      ("Hij ___ een glas water. (drinken, vroeger)", "drinken", "dronk", "He drank a glass of water.", "i → o: dronk.", "i → o."),
      ("Ik heb mijn sleutels ___. (vinden)", "vinden", "gevonden", "I found my keys.", "vinden → gevonden.", "i → o."),
      ("Zij ___ de bus naar huis. (nemen, vroeger)", "nemen", "nam", "She took the bus home.", "ee → a: nam.", "ee → a."),
      ("Wij ___ gisteren een boek. (lezen, vroeger)", "lezen", "lazen", "We read a book yesterday.", "lezen → las → lazen (meervoud).", "Plural: lazen."),
      ("Ik heb slecht ___. (slapen)", "slapen", "geslapen", "I slept badly.", "slapen → geslapen.", "Participle keeps aa sound."),
      ("Wat heb je ___? (kopen)", "kopen", "gekocht", "What did you buy?", "kopen → kocht → gekocht.", "On its own."),
      ("Ik ___ het antwoord niet. (weten, vroeger)", "weten", "wist", "I didn't know the answer.", "weten → wist.", "On its own.")]),
    choice("Welke vorm hoort erbij?", "Which form belongs?", [
      CH("blijven — bleef — ?", ["gebleven", "geblijfd", "geblaven"], 0, None, ("ij → ee → ee.", "ij → ee → ee.")),
      CH("vliegen — ? — gevlogen", ["vloog", "vliegde", "vlag"], 0, None, ("ie → oo.", "ie → oo.")),
      CH("zingen — zong — ?", ["gezongen", "gezingd", "gezangen"], 0, None, ("i → o → o.", "i → o → o.")),
      CH("spreken — ? — gesproken", ["sprak", "spreekte", "sprok"], 0, None, ("ee → a.", "ee → a.")),
      CH("lopen — liep — ?", ["gelopen", "geliepen", "geloopt"], 0, None, ("oo → ie → oo.", "oo → ie → oo.")),
      CH("doen — ? — gedaan", ["deed", "doede", "dood"], 0, None, ("los: deed.", "On its own: deed."))]),
    match("Nu en vroeger", "Now and in the past", [["kijken", "keek"], ["kiezen", "koos"], ["vinden", "vond"], ["geven", "gaf"], ["vallen", "viel"], ["denken", "dacht"]],
      instruction="Tap a verb, then its past form."),
    text("Mijn vakantie", "My vacation", [
      L("Vorig jaar vloog ik naar Spanje.", "Last year I flew to Spain.", "Taylor"),
      L("Ik bleef twee weken in Valencia.", "I stayed in Valencia for two weeks.", "Taylor"),
      L("Elke dag at ik paella en las ik een boek op het strand.", "Every day I ate paella and read a book on the beach.", "Taylor"),
      L("Ik sprak een beetje Spaans en schreef veel kaartjes.", "I spoke a little Spanish and wrote lots of postcards.", "Taylor"),
      L("Ik heb heerlijk geslapen!", "I slept wonderfully!", "Taylor")]),
    say([("Say what you ate yesterday.", "Gisteren at ik …"), ("Say what you read or watched last week.", "Vorige week heb ik … gelezen / gekeken."), ("Say the three forms of schrijven.", "schrijven, schreef, geschreven")]),
  ])

def live(source, title, en, paragraphs=None):
    d = {"type": "live", "source": source, "title": title, "en": en}
    if paragraphs: d["paragraphs"] = paragraphs
    return d

# ---------------------------------------------------------------- 10.1
lessons["t10-01"] = dict(number="10.1", nl="Deze of die?", en="This and that: deze, die, dit, dat",
  goals=["Point at things: deze/dit (close) and die/dat (further away)", "Pick the form for de-words and het-words", "Use them on their own: Deze is mooi"],
  sections=[
    vocab([V("deze", "this · these (de-words, plural)", "DAY-zuh"), V("die", "that · those (de-words, plural)", "DEE"), V("dit", "this (het-words)", "DIT"),
           V("dat", "that (het-words)", "DAHT"), V("hier", "here", "HEER"), V("daar", "there", "DAAHR"), V("welke", "which (de-words, plural)", "WEL-kuh"), V("welk", "which (het-words)", "WELK")]),
    info("Dichtbij of verder weg?", "Close by or further away?", tableNl=True, table=[
      ["", "dichtbij · here", "verder weg · there"], ["de-woord: de fiets", "deze fiets", "die fiets"], ["het-woord: het boek", "dit boek", "dat boek"],
      ["meervoud: de fietsen, de boeken", "deze fietsen · deze boeken", "die fietsen · die boeken"]], paragraphs=[
      "Trick: the de-forms end in -e (de, deze, die); the het-forms end in -t (het, dit, dat). Plural words are always de-words, so: deze/die.",
      "The same trick works for onze/ons (9.10): onze fiets (de), ons boek (het).",
      "On their own, pointing at a thing: Deze is te duur. (This one is too expensive.) Die vind ik leuker. (I like that one better.) Choose deze/die or dit/dat by the word you mean: de jas → Deze is te groot.",
      "Careful: Dit is …, Dat is …, Het is … introduce something — then you always use dit/dat/het, also for de-words and plurals: Dit is mijn fiets. Dat zijn mijn schoenen.",
      "Welke/welk follows the same rule: welke fiets?, welk boek?"],
      examples=[("Deze appels zijn lekker.", "These apples are tasty."), ("Wil je dit boek of dat boek?", "Do you want this book or that book?"), ("Dit is mijn broer.", "This is my brother.")]),
    text("In de schoenenwinkel", "At the shoe store", [
      L("Kan ik u helpen?", "Can I help you?", "verkoper"),
      L("Ja, graag. Hoeveel kosten deze schoenen?", "Yes, please. How much are these shoes?", "Jasmijn"),
      L("Die kosten zestig euro. Maar kijk, dat paar daar is in de uitverkoop.", "Those are sixty euros. But look, that pair over there is on sale.", "verkoper"),
      L("Die zwarte? Mag ik die passen?", "The black ones? May I try them on?", "Jasmijn"),
      L("Natuurlijk. Welke maat heeft u?", "Of course. What size are you?", "verkoper"),
      L("Maat 39. … Deze zitten perfect! Dit is een goede dag.", "Size 39. … These fit perfectly! This is a good day.", "Jasmijn")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De eerste schoenen kosten zestig euro.", True, "The first shoes cost sixty euros.", "Ja: Die kosten zestig euro.", "Yes."),
      TF("Jasmijn past de zwarte schoenen.", True, "Jasmijn tries on the black shoes.", "Ja.", "Yes."),
      TF("Jasmijn heeft maat 41.", False, "Jasmijn is a size 41.", "Nee, maat 39.", "No, 39.")]),
    choice("Deze, die, dit of dat?", "Deze, die, dit or dat?", [
      CH("___ fiets hier is van mij. (de fiets, dichtbij)", ["Deze", "Dit", "Dat"], 0, None, ("de-woord, dichtbij → deze.", "de-word, close → deze.")),
      CH("___ huis daar is te koop. (het huis, ver)", ["Dat", "Die", "Deze"], 0, None, ("het-woord, ver → dat.", "het-word, far → dat.")),
      CH("___ boeken hier zijn nieuw. (meervoud, dichtbij)", ["Deze", "Dit", "Dat"], 0, None, ("meervoud → deze.", "Plural → deze.")),
      CH("Vind je ___ kind daar lief? (het kind, ver)", ["dat", "die", "dit"], 0, None, ("het-woord, ver → dat.", "het-word, far → dat.")),
      CH("___ is mijn zus. (introduce)", ["Dit", "Deze", "Die"], 0, None, ("Dit is … stelt iemand voor.", "Dit is … introduces.")),
      CH("Welke jas neem je? ___ hier! (de jas)", ["Deze", "Dit"], 0, None, ("de jas → deze.", "de-word → deze.")),
      CH("___ zijn mijn ouders. (introduce, plural)", ["Dat", "Die", "Deze"], 0, None, ("Dat zijn … stelt voor, ook bij meervoud.", "Dat zijn … also for plural.")),
      CH("___ broek is te klein. (de broek, ver)", ["Die", "Dat", "Dit"], 0, None, ("de-woord, ver → die.", "de-word, far → die."))]),
    match("De of het?", "de or het?", [["deze stoel", "de stoel"], ["dit raam", "het raam"], ["die tafel", "de tafel"], ["dat bed", "het bed"], ["deze kopjes", "de kopjes"], ["dit glas", "het glas"]],
      instruction="Tap a word with deze/die/dit/dat, then its article."),
    say([("Point at something close and say what it costs.", "Deze … kost …"), ("Say which one you want: this book or that book.", "Ik wil dit boek."), ("Introduce a friend.", "Dit is …")]),
  ])

# ---------------------------------------------------------------- 10.2
lessons["t10-02"] = dict(number="10.2", nl="Dit of dat? Nog meer oefenen", en="Extra training: deze, die, dit, dat, welk(e), ons/onze",
  goals=["Choose deze/die/dit/dat fast, without thinking", "Use welk/welke and ons/onze with the same trick", "Hear and use them in short dialogues"],
  sections=[
    info("Snel kiezen", "Choosing fast", paragraphs=[
      "Step 1: de or het? Plural = always de. Step 2: close (here) or further (there)?",
      "de + close = deze · de + far = die · het + close = dit · het + far = dat. Same family: welke / welk, onze / ons, elke / elk.",
      "Not sure if it's de or het? Check the dictionary page (Woordenboek): every noun shows its article."]),
    choice("Ronde 1", "Round 1", [
      CH("___ koffie hier is koud. (de koffie)", ["Deze", "Dit"], 0, None, ("de → deze.", "de → deze.")),
      CH("___ water daar is schoon. (het water)", ["Dat", "Die"], 0, None, ("het, ver → dat.", "het, far → dat.")),
      CH("Ik woon in ___ straat. (de straat, hier)", ["deze", "dit"], 0, None, ("de → deze.", "de → deze.")),
      CH("___ appartement daar is groot. (het appartement)", ["Dat", "Die"], 0, None, ("het, ver → dat.", "het, far → dat.")),
      CH("Ken je ___ mensen daar? (meervoud)", ["die", "dat"], 0, None, ("meervoud, ver → die.", "Plural, far → die.")),
      CH("___ bier is lekker! (het bier, hier)", ["Dit", "Deze"], 0, None, ("het, dichtbij → dit.", "het, close → dit."))]),
    choice("Ronde 2: welk(e) en ons/onze", "Round 2: which, our", [
      CH("___ trein neem je? (de trein)", ["Welke", "Welk"], 0, None, ("de → welke.", "de → welke.")),
      CH("___ nummer heb je? (het nummer)", ["Welk", "Welke"], 0, None, ("het → welk.", "het → welk.")),
      CH("Dit is ___ huis. (wij, het huis)", ["ons", "onze"], 0, None, ("het → ons.", "het → ons.")),
      CH("Dat is ___ kat. (wij, de kat)", ["onze", "ons"], 0, None, ("de → onze.", "de → onze.")),
      CH("___ kinderen zijn op school. (wij, meervoud)", ["Onze", "Ons"], 0, None, ("meervoud → onze.", "Plural → onze.")),
      CH("___ dag fiets ik naar mijn werk. (elke/elk, de dag)", ["Elke", "Elk"], 0, None, ("de dag → elke.", "de → elke."))]),
    text("Op de rommelmarkt", "At the flea market", [
      L("Hoeveel kost deze lamp?", "How much is this lamp?", "Taylor"),
      L("Die is vijf euro. En dat kastje daar is tien.", "That one's five euros. And that little cabinet over there is ten.", "verkoopster"),
      L("Welk kastje? Dat witte?", "Which cabinet? That white one?", "Taylor"),
      L("Ja. Dit is ons laatste kastje, de rest is al weg.", "Yes. This is our last cabinet, the rest is gone already.", "verkoopster"),
      L("Ik neem de lamp en het kastje. Mag het samen voor twaalf euro?", "I'll take the lamp and the cabinet. Can I have both for twelve euros?", "Taylor"),
      L("Vooruit, voor twaalf euro!", "Oh, go on then, twelve euros!", "verkoopster")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De lamp kost vijf euro.", True, "The lamp costs five euros.", "Ja.", "Yes."),
      TF("Het kastje is zwart.", False, "The cabinet is black.", "Nee, wit.", "No, white."),
      TF("Taylor betaalt twaalf euro voor alles.", True, "Taylor pays twelve euros for everything.", "Ja.", "Yes.")]),
    order([(["deze", "schoenen", "zijn", "te", "klein"], "Deze schoenen zijn te klein.", "These shoes are too small."),
           (["welk", "boek", "lees", "je", "nu"], "Welk boek lees je nu?", "Which book are you reading now?"),
           (["dat", "is", "onze", "nieuwe", "buurvrouw"], "Dat is onze nieuwe buurvrouw.", "That's our new neighbor.")]),
    listen("Wat hoor je?", "What do you hear?", [("Deze is te duur.", ["Deze is te duur.", "Dit is te duur.", "Die is te duur."], 0), ("Dat boek is van mij.", ["Dat boek is van mij.", "Dit boek is van mij.", "Die boek is van mij."], 0), ("Welke wil je?", ["Welke wil je?", "Welk wil je?", "Wie wil je?"], 0)]),
    say([("Ask how much this jacket costs.", "Hoeveel kost deze jas?"), ("Ask which train you need.", "Welke trein moet ik nemen?"), ("Show someone your home.", "Dit is ons huis.")]),
  ])

# ---------------------------------------------------------------- 10.3
lessons["t10-03"] = dict(number="10.3", nl="150 zetels", en="How the Tweede Kamer works — with today's polls",
  goals=["Know what the Tweede Kamer is: 150 seats, chosen by voters", "Understand majority (76), coalition and poll", "Read the seat graph with today's numbers"],
  sections=[
    vocab([V("de Tweede Kamer", "the House of Representatives", "duh TVAY-duh KAH-mur"), V("de zetel", "the seat", "duh ZAY-tul"), V("de partij", "the (political) party", "duh pahr-TEI"),
           V("de verkiezing", "the election", "duh vur-KEE-zing"), V("stemmen", "to vote", "STEM-muh"), V("de meerderheid", "the majority", "duh MAYR-dur-heit"),
           V("de coalitie", "the coalition (parties that govern together)", "duh koh-ah-LEE-tsee"), V("de peiling", "the (opinion) poll", "duh PEI-ling")]),
    info("Hoe werkt het?", "How does it work?", paragraphs=[
      "De Tweede Kamer heeft 150 zetels (seats). Every few years — in principle every four years — Dutch citizens vote. A party gets seats for its share of the votes.",
      "Meer dan de helft = 76 zetels: a majority. No party ever gets that alone, so several parties work together: a coalitie. Together they form the government with ministers.",
      "Between elections, polling companies ask people: 'What would you vote today?' That's a peiling. A poll is not an election — just a picture of today.",
      "Who may vote for the Tweede Kamer: Dutch citizens of 18 and older. More about who may vote where in A2 (lesson 18.6)."],
      examples=[("De Tweede Kamer heeft honderdvijftig zetels.", "The House has 150 seats."), ("Voor een meerderheid heb je zesenzeventig zetels nodig.", "For a majority you need 76 seats."), ("Deze partij staat hoog in de peilingen.", "This party is high in the polls.")]),
    live("peilingen", "De zetels in een halve cirkel", "The seats in a half circle", [
      "Every dot is one seat. Switch between today's poll average and the seats from the last election. The numbers come in automatically and change when new polls come out."]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De Tweede Kamer heeft 150 zetels.", True, "The Tweede Kamer has 150 seats.", "Ja.", "Yes."),
      TF("Voor een meerderheid heb je 50 zetels nodig.", False, "For a majority you need 50 seats.", "Nee, 76: meer dan de helft van 150.", "No, 76."),
      TF("Een peiling is een verkiezing.", False, "A poll is an election.", "Nee, een peiling is alleen een vraag aan een groep mensen.", "No, just a survey."),
      TF("Partijen die samen regeren, heten een coalitie.", True, "Parties that govern together are called a coalition.", "Ja.", "Yes.")]),
    choice("Rekenen met zetels", "Counting seats", [
      CH("Partij A heeft 40 zetels, partij B 30. Hebben ze samen een meerderheid?", ["Nee, 70 is minder dan 76.", "Ja, 70 is genoeg."], 0, None, ("40 + 30 = 70 < 76.", "70 < 76.")),
      CH("Drie partijen hebben 35, 25 en 20 zetels. Samen?", ["80 — een meerderheid", "70 — geen meerderheid", "60 — geen meerderheid"], 0, None, ("35 + 25 + 20 = 80 ≥ 76.", "80 ≥ 76.")),
      CH("Hoe zeg je 76?", ["zesenzeventig", "zevenenzestig", "zestig zeven"], 0, None, ("6 + 70: zes-en-zeventig.", "six-and-seventy.")),
      CH("Hoe zeg je 150?", ["honderdvijftig", "vijftighonderd", "honderdvijf"], 0, None, ("honderd + vijftig.", "hundred + fifty."))]),
    match("Wat hoort bij elkaar?", "What goes together?", [["de zetel", "the seat"], ["de peiling", "the poll"], ["stemmen", "to vote"], ["de meerderheid", "the majority"], ["de partij", "the party"], ["de verkiezing", "the election"]]),
    say([("Say how many seats the Tweede Kamer has.", "De Tweede Kamer heeft honderdvijftig zetels."), ("Say how many seats you need for a majority.", "Je hebt zesenzeventig zetels nodig."), ("Say which party is biggest in today's polls, using the graph.", "In de peilingen is … het grootst.")]),
  ])

# ---------------------------------------------------------------- 10.4
lessons["t10-04"] = dict(number="10.4", nl="Wat verdien je?", en="The minimum wage: amounts and percentages — always up to date",
  goals=["Read a table with ages, percentages and amounts", "Say amounts and percentages in Dutch", "Know the words bruto, netto, per uur"],
  sections=[
    vocab([V("het minimumloon", "the minimum wage", "ut MEE-nee-mum-lohn"), V("verdienen", "to earn", "vur-DEE-nuh"), V("per uur", "per hour", "pur UUR"),
           V("bruto", "gross (before tax)", "BRUU-toh"), V("netto", "net (what you get)", "NET-toh"), V("het procent", "the percent", "ut proh-SENT"),
           V("de leeftijd", "the age", "duh LAYF-teit"), V("het salaris", "the salary · pay", "ut sah-LAH-ris")]),
    info("Het minimumloon", "The minimum wage", paragraphs=[
      "Every employer must pay at least the minimum wage. It's set per hour — there's no fixed monthly minimum anymore. The government raises it twice a year (1 January and 1 July).",
      "From 21 you get the full amount (100%). Younger workers get a percentage of it: the younger, the lower.",
      "bruto = before tax (the number in the table); netto = what lands in your bank account.",
      "Saying money: € 15,29 = vijftien euro negenentwintig. Saying percentages: 87,5% = zevenentachtig komma vijf procent."]),
    live("minimumloon", "Het minimumloon nu", "The minimum wage right now", [
      "This table comes straight from the government's website and updates itself. The percentage is worked out from the 21+ amount. Try the calculator below."]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het minimumloon is een bedrag per uur.", True, "The minimum wage is an amount per hour.", "Ja.", "Yes."),
      TF("Een werknemer van 18 krijgt het hele bedrag.", False, "An 18-year-old gets the full amount.", "Nee, pas vanaf 21 jaar.", "No, only from 21."),
      TF("Bruto is wat je echt op je rekening krijgt.", False, "Gross is what you actually get in your account.", "Nee, dat is netto.", "No, that's net."),
      TF("Het minimumloon gaat twee keer per jaar omhoog.", True, "The minimum wage goes up twice a year.", "Ja, op 1 januari en 1 juli.", "Yes.")]),
    choice("Hoe zeg je het?", "How do you say it?", [
      CH("€ 12,50", ["twaalf euro vijftig", "twaalf komma vijftig procent", "honderdvijfentwintig euro"], 0, None, ("euro + centen.", "euros + cents.")),
      CH("50%", ["vijftig procent", "vijf procent", "vijftig euro"], 0, None, ("vijftig procent.", "fifty percent.")),
      CH("€ 9,75", ["negen euro vijfenzeventig", "negen euro zevenenvijftig", "negentig euro vijf"], 0, None, ("75 = vijfenzeventig.", "75 = five-and-seventy.")),
      CH("Je werkt 10 uur voor € 12 per uur. Hoeveel verdien je?", ["honderdtwintig euro", "tweeëntwintig euro", "twaalfhonderd euro"], 0, None, ("10 × 12 = 120.", "10 × 12 = 120."))]),
    match("Wat hoort bij elkaar?", "What goes together?", [["bruto", "before tax"], ["netto", "after tax"], ["per uur", "per hour"], ["verdienen", "to earn"], ["het salaris", "the pay"], ["de leeftijd", "the age"]]),
    say([("Say how old you are and what the table says for your age.", "Ik ben … jaar. Het minimumloon is … per uur."), ("Say the amount € 15,50.", "vijftien euro vijftig"), ("Ask a colleague what they earn — politely.", "Mag ik vragen wat je verdient?")]),
  ])

# ---------------------------------------------------------------- 10.5
lessons["t10-05"] = dict(number="10.5", nl="Vet, chill, gezellig!", en="Informal words you hear every day",
  goals=["Understand common informal words: vet, chill, balen, blut …", "Know when they fit (friends) and when not (work, officials)", "React like a local: Lekker bezig! Helaas pindakaas!"],
  sections=[
    vocab([V("vet / gaaf", "cool · awesome", "VET / KHAAF"), V("chill", "relaxed · nice", "TSJIL"), V("chillen", "to hang out", "TSJIL-luh"),
           V("balen", "to be bummed", "BAH-luh"), V("blut", "broke (no money)", "BLUT"), V("brak", "hungover · wrecked", "BRAHK"),
           V("de vrijmibo", "Friday afternoon drinks with colleagues", "duh VREI-mee-boh"), V("gezellig", "cozy · fun · nice to be with", "khuh-ZEL-lukh"),
           V("Lekker bezig!", "Well done! · Keep it up!", "LEK-kur BAY-zukh"), V("Helaas pindakaas!", "Too bad! (playful)", "hay-LAAHS PIN-dah-kaahs"), V("Sowieso!", "Definitely! · For sure!", "soh-wee-ZOH")]),
    info("Wanneer zeg je het?", "When do you say it?", paragraphs=[
      "These words are informal. Use them with friends, classmates and close colleagues — not in a job interview, at the gemeente or in a letter.",
      "Gezellig is the most Dutch word of all: a nice evening, a cozy café, a fun person — all gezellig. Het was gezellig! is the standard thing to say after a visit.",
      "Vrijmibo = vrijdagmiddagborrel: drinks with colleagues on Friday afternoon.",
      "Some street words can sound rude to older people or in serious situations. If you're not sure, use the normal word: leuk instead of vet, jammer instead of balen."]),
    text("Een appje van Mo", "A text from Mo", [
      L("Hé! Vet dat je zaterdag komt!", "Hey! Awesome that you're coming on Saturday!", "Mo"),
      L("Sowieso! Maar ik ben een beetje blut, dus geen dure dingen.", "For sure! But I'm a bit broke, so nothing expensive.", "Taylor"),
      L("Geen probleem. We gaan gewoon chillen in het park.", "No problem. We're just going to hang out in the park.", "Mo"),
      L("Chill! En vrijdag heb ik vrijmibo, dus misschien ben ik een beetje brak.", "Nice! And on Friday I have drinks with work, so I might be a bit wrecked.", "Taylor"),
      L("Haha, helaas pindakaas! Het wordt toch gezellig.", "Haha, too bad! It'll be fun anyway.", "Mo")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft veel geld.", False, "Taylor has a lot of money.", "Nee, Taylor is blut.", "No, broke."),
      TF("Ze gaan zaterdag naar het park.", True, "They're going to the park on Saturday.", "Ja, chillen in het park.", "Yes."),
      TF("Vrijdag heeft Taylor een borrel met collega's.", True, "On Friday Taylor has drinks with colleagues.", "Ja, vrijmibo.", "Yes.")]),
    choice("Formeel of informeel?", "Formal or informal?", [
      CH("Bij een sollicitatiegesprek zeg je over je vorige baan:", ["Het was een leuke baan.", "Het was een vette baan."], 0, None, ("Formeel: leuk.", "Formal: leuk.")),
      CH("Je vriend heeft een nieuwe fiets. Je zegt:", ["Vet!", "Geachte heer, gefeliciteerd."], 0, None, ("Informeel is goed bij vrienden.", "Informal is fine with friends.")),
      CH("Na een avond bij vrienden zeg je:", ["Het was gezellig!", "Ik was blut!"], 0, None, ("Het was gezellig!", "Standard thank-you.")),
      CH("Je collega heeft hard gewerkt. Je zegt:", ["Lekker bezig!", "Helaas pindakaas!"], 0, None, ("Lekker bezig = well done.", "Well done.")),
      CH("De trein is weg. Je vriend zegt: 'Balen!' Dat betekent:", ["What a bummer!", "Great!", "Hurry up!"], 0, None, ("balen = bummed.", "bummed."))]),
    match("Wat hoort bij elkaar?", "What goes together?", [["blut", "broke"], ["chillen", "to hang out"], ["balen", "to be bummed"], ["Sowieso!", "For sure!"], ["gezellig", "cozy, fun"], ["vet", "awesome"]]),
    say([("Say a visit was fun.", "Het was gezellig!"), ("Tell a friend their new shoes are cool.", "Vet, je nieuwe schoenen!"), ("Say you're broke this week.", "Ik ben deze week blut.")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
