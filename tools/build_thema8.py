"""Thema 8 · Vrije tijd — lessons t8-01 … t8-13 (reference generator; edit the JSON directly afterwards).
The order of topics is inspired by the approach of TaalCompleet A1, thema 8. All texts, names, sentences,
forms, postcards and exercises are written for this site (no book texts, names or exercise sentences copied)."""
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
def spell(items, title="Maak goede woorden", en="Make the right words"):
    return ex("spell", title, en, "Tap the letters in the right order.", items=[{"a": a, "hint": h} for a, h in items])
def order(items, title="Zinsbouw", en="Word order"):
    return ex("order", title, en, "Tap the words in the right order.",
              items=[{"words": w, "a": a if isinstance(a, list) else [a], "en": e} for w, a, e in items])
def conj(items, title="Vervoegen", en="Conjugate"):
    return ex("conjugate", title, en, "Type the right form of the verb.",
              items=[{"q": q, "verb": v, "a": a if isinstance(a, list) else [a], "en": e, "why": W(wn, we)} for q, v, a, e, wn, we in items])
GF = ["goed", "fout"]
VW = ["vraag · question", "zin · sentence"]
N123 = ["1", "2", "3"]

lessons = {}

# ---------------------------------------------------------------- 8.1
lessons["t8-01"] = dict(number="8.1", nl="De boerderij", en="Animals and the farm",
  goals=["Name animals: de hond, de kat, de koe, het paard, het schaap, het varken", "Talk about pets: Heb jij een huisdier?", "Use kwijt, overal and leven"],
  sections=[
    vocab([V("het dier · de dieren", "the animal · the animals", "ut DEER · duh DEE-ruh"), V("het huisdier", "the pet", "ut HOWS-deer"), V("de hond", "the dog", "duh HONT"),
           V("de kat", "the cat", "duh KAHT"), V("de boerderij", "the farm", "duh boor-duh-REY"), V("de boer", "the farmer", "duh BOOR"),
           V("de koe · de koeien", "the cow · the cows", "duh KOO · duh KOO-yuh"), V("het paard", "the horse", "ut PAAHRT"), V("het schaap · de schapen", "the sheep (one · more)", "ut SKHAAHP · duh SKHAAH-puh"),
           V("het varken", "the pig", "ut VAHR-kun"), V("de kip", "the chicken", "duh KIP"), V("leven", "to live (be alive)", "LAY-vuh"), V("kwijt", "lost · gone", "KVEYT"),
           V("overal", "everywhere", "oh-vur-AHL"), V("dik", "fat · thick", "DIK")]),
    text("Waar is Bobbie?", "Where is Bobbie?", [
      L("Esmee woont in de stad. Ze heeft een kat en een kleine hond, Bobbie.", "Esmee lives in the city. She has a cat and a small dog, Bobbie."),
      L("Op zaterdag gaat ze met Bobbie naar de boerderij van haar oom Joost.", "On Saturday she takes Bobbie to her uncle Joost's farm."),
      L("Joost heeft honderd koeien, twaalf schapen, kippen en één oud paard.", "Joost has a hundred cows, twelve sheep, chickens and one old horse."),
      L("Esmee helpt in de stal. Maar dan … Bobbie is kwijt!", "Esmee helps in the barn. But then … Bobbie is gone!"),
      L("Ze zoekt overal: bij de koeien, bij de kippen, achter de trekker.", "She looks everywhere: by the cows, by the chickens, behind the tractor."),
      L("Joost lacht. 'Kijk daar!' Bobbie ligt in het stro, naast het dikke varken. Ze slapen allebei.", "Joost laughs. 'Look there!' Bobbie is lying in the straw, next to the fat pig. They're both asleep.")],
      "de stal = the barn. de trekker = the tractor. het stro = the straw."),
    info("Dieren", "Animals", paragraphs=[
      "het schaap → de schapen (one a goes, 5.6). de koe → de koeien (with an extra i). het paard → de paarden.",
      "Most animals are de-words, but het paard, het schaap, het varken and het dier are het-words.",
      "kwijt = lost, gone: Mijn sleutels zijn kwijt. Ik ben mijn tas kwijt. (I've lost my bag.)",
      "The Netherlands has many dairy farms — you'll see black-and-white cows everywhere outside the cities."],
      examples=[("Heb jij een huisdier? — Ja, een kat.", "Do you have a pet? — Yes, a cat."), ("Ik ben mijn telefoon kwijt.", "I've lost my phone."), ("Ik zoek overal.", "I'm looking everywhere.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Esmee woont op een boerderij.", False, "Esmee lives on a farm.", "Nee, in de stad.", "No, in the city."),
      TF("Oom Joost heeft honderd koeien.", True, "Uncle Joost has a hundred cows.", "Ja.", "Yes."),
      TF("Joost heeft veel paarden.", False, "Joost has many horses.", "Nee, één oud paard.", "No, one old horse."),
      TF("Bobbie is kwijt.", True, "Bobbie is lost.", "Ja, Esmee zoekt overal.", "Yes, Esmee looks everywhere."),
      TF("Bobbie slaapt naast de kat.", False, "Bobbie sleeps next to the cat.", "Nee, naast het varken.", "No, next to the pig.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de hond", "the dog"], ["de kat", "the cat"], ["de koe", "the cow"], ["het paard", "the horse"],
      ["het schaap", "the sheep"], ["het varken", "the pig"], ["de kip", "the chicken"], ["de boerderij", "the farm"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Een koe geeft …", ["melk", "eieren", "wol"], 0, "A cow gives …", ("melk.", "milk.")), CH("Een kip geeft …", ["eieren", "melk", "brood"], 0, "A chicken gives …", ("eieren.", "eggs.")),
      CH("Ik kan mijn bril niet vinden. Hij is …", ["kwijt", "dik", "overal"], 0, "I can't find my glasses. They're lost.", ("kwijt = lost.", "lost.")),
      CH("In de lente zie je ___ bloemen.", ["overal", "kwijt", "dik"], 0, "In spring you see flowers everywhere.", ("overal = everywhere.", "everywhere.")),
      CH("Een kat en een hond zijn …", ["huisdieren", "boerderijen", "varkens"], 0, "A cat and a dog are pets.", ("huisdieren = pets.", "pets.")),
      CH("Mijn opa is 95. Hij ___ nog!", ["leeft", "woont", "kwijt"], 0, "My grandpa is 95. He's still alive!", ("leven = to be alive.", "alive."))]),
    spell([("hond", "dog"), ("koe", "cow"), ("paard", "horse"), ("schapen", "sheep (more)"), ("varken", "pig"), ("boerderij", "farm")]),
    say([("Say if you have a pet.", "Ik heb een kat."), ("Say you've lost your keys.", "Ik ben mijn sleutels kwijt."), ("Ask a friend if they have a pet.", "Heb jij een huisdier?")]),
  ])

# ---------------------------------------------------------------- 8.2
lessons["t8-02"] = dict(number="8.2", nl="Woorden leren", en="Ways to learn words",
  goals=["Know ways to learn new words", "Make a word web and write opposites", "Learn every noun with de or het"],
  sections=[
    vocab([V("onthouden", "to remember", "ont-HOW-duh"), V("het woordweb", "the word web · mind map", "ut VOHRT-vep"), V("de tegenstelling", "the opposite", "duh TAY-khun-stel-ling"),
           V("de tekening", "the drawing", "duh TAY-kuh-ning"), V("de woordenlijst", "the word list", "duh VOHR-duh-leyst"), V("herhalen", "to repeat · to review", "her-HAAH-luh"),
           V("weinig", "little · few", "VEY-nukh"), V("veel", "much · many", "VAYL")]),
    info("Hoe leer je nieuwe woorden?", "How do you learn new words?", paragraphs=[
      "A new language means thousands of new words. There's no single best way — try a few and keep what works for you.",
      "Look it up: in a dictionary or online. Ask someone: Wat betekent dat?",
      "Write it down: the word, de or het, and a short sentence. A sentence helps more than a translation alone.",
      "Make a word web (woordweb): put one word in the middle and connect words that belong to it. Or write opposites: groot ↔ klein, weinig ↔ veel.",
      "Draw it, say it out loud, put sticky notes on things at home (de deur, het raam …).",
      "Review often (herhalen): a little every day works better than a lot once a week. In this app the Zinnenmixer and the Woordenboek help."],
      examples=[("Hoe onthoud jij nieuwe woorden?", "How do you remember new words?"), ("Ik schrijf het woord op.", "I write the word down."), ("Ik herhaal de woorden elke dag.", "I review the words every day.")]),
    choice("De tegenstelling", "The opposite", [
      CH("groot ↔ …", ["klein", "dik", "lang"], 0, None, ("groot ↔ klein.", "big ↔ small.")), CH("veel ↔ …", ["weinig", "overal", "duur"], 0, None, ("veel ↔ weinig.", "much ↔ little.")),
      CH("ja ↔ …", ["nee", "jawel", "niet"], 0, None, ("ja ↔ nee.", "yes ↔ no.")), CH("de dag ↔ …", ["de nacht", "de ochtend", "de week"], 0, None, ("dag ↔ nacht.", "day ↔ night.")),
      CH("altijd ↔ …", ["nooit", "soms", "vaak"], 0, None, ("altijd ↔ nooit.", "always ↔ never.")), CH("beginnen ↔ …", ["stoppen", "starten", "spelen"], 0, None, ("beginnen ↔ stoppen.", "start ↔ stop.")),
      CH("vies ↔ …", ["schoon", "nat", "warm"], 0, None, ("vies ↔ schoon.", "dirty ↔ clean.")), CH("mooi ↔ …", ["lelijk", "saai", "jong"], 0, None, ("mooi ↔ lelijk.", "pretty ↔ ugly."))]),
    choice("Welk woord past in het woordweb?", "Which word fits the word web?", [
      CH("de keuken: de pan, het mes, de oven, …", ["de koelkast", "de koe", "de trui"], 0, None, ("In de keuken staat een koelkast.", "fridge.")),
      CH("de dokter: ziek, de pijn, het recept, …", ["de apotheek", "het strand", "de bal"], 0, None, ("apotheek.", "pharmacy.")),
      CH("de boerderij: de koe, het paard, de boer, …", ["het schaap", "het station", "de snelweg"], 0, None, ("schaap.", "sheep.")),
      CH("kleding: de broek, de jas, de trui, …", ["de rok", "de wortel", "het bord"], 0, None, ("rok.", "skirt."))]),
    say([("Ask what a word means.", "Wat betekent dat woord?"), ("Say you write new words down.", "Ik schrijf nieuwe woorden op."), ("Say you review every day.", "Ik herhaal elke dag.")]),
  ])

# ---------------------------------------------------------------- 8.3
lessons["t8-03"] = dict(number="8.3", nl="Sportclub De Sprinters", en="Joining a sports club",
  goals=["Read a club flyer: teams, training times, ages", "Use sport words: trainen, de wedstrijd, het team, spelen", "Use iedereen and vanaf"],
  sections=[
    vocab([V("sporten", "to do sports · to work out", "SPOR-tuh"), V("de club", "the club", "duh KLUHP"), V("het team", "the team", "ut TEEM"), V("trainen", "to practice · to train", "TRAY-nuh"),
           V("de wedstrijd", "the match · the game", "duh VET-streyt"), V("spelen", "to play", "SPAY-luh"), V("voetballen", "to play soccer", "VOOT-bahl-luh"),
           V("de dames · de heren", "the ladies · the gentlemen (women's · men's)", "duh DAAH-mus · duh HAY-ruh"), V("iedereen", "everyone", "ee-duh-RAYN"),
           V("vanaf", "from (… on)", "vahn-AHF"), V("de informatie", "the information", "duh in-for-MAAH-tsee")]),
    text("Sportclub De Sprinters", "De Sprinters sports club", [
      L("Wil je samen sporten? Word lid van atletiekclub De Sprinters!", "Want to work out together? Join athletics club De Sprinters!"),
      L("Iedereen is welkom: kinderen, dames en heren. Je traint in een groep met andere mensen.", "Everyone is welcome: children, women and men. You train in a group with other people."),
      L("Kinderen 6 t/m 11 jaar: woensdag 15:30–16:30.", "Children 6 through 11: Wednesday 3:30–4:30 p.m."),
      L("Jeugd 12 t/m 17 jaar: dinsdag en donderdag 18:00–19:00.", "Youth 12 through 17: Tuesday and Thursday 6–7 p.m."),
      L("Volwassenen vanaf 18 jaar: maandag en donderdag 19:30–21:00.", "Adults from 18: Monday and Thursday 7:30–9 p.m."),
      L("In het voorjaar zijn er wedstrijden, altijd op zondag. Meer informatie? Kijk op onze website.", "In spring there are competitions, always on Sunday. More information? Check our website.")],
      "lid worden = to become a member. de atletiek = track and field. volwassenen = adults. de jeugd = youth. A made-up club."),
    info("Sporten in Nederland", "Sports and clubs", paragraphs=[
      "Many Dutch people do sports at a club (de vereniging, de club): soccer, field hockey, tennis, running. Kids' teams are often run by volunteers — parents drive and wash the shirts.",
      "trainen = to practice; de wedstrijd = the game or match. Soccer is voetbal (the word 'soccer' isn't used). voetballen = to play soccer.",
      "Teams are by age and often split into dames (women) and heren (men).",
      "vanaf = from … on: vanaf 18 jaar (18 and older). iedereen = everyone — it takes a singular verb: Iedereen is welkom."],
      examples=[("Ik sport twee keer per week.", "I work out twice a week."), ("Ons team speelt zaterdag een wedstrijd.", "Our team plays a game on Saturday."), ("Iedereen is welkom.", "Everyone is welcome.")]),
    choice("Lees de folder", "Read the flyer", [
      CH("Pim is 9 jaar. Wanneer traint hij?", ["op woensdag", "op dinsdag en donderdag", "op maandag"], 0, "Pim is 9. When does he practice?", ("6 t/m 11: woensdag.", "6–11: Wednesday.")),
      CH("Fay is 15. Hoe vaak traint ze per week?", ["twee keer", "één keer", "drie keer"], 0, "Fay is 15. How often does she practice?", ("Dinsdag en donderdag.", "Tue and Thu.")),
      CH("Ricardo is 34. Hoe laat begint zijn training?", ["om 19:30", "om 18:00", "om 15:30"], 0, "Ricardo is 34. What time does his practice start?", ("Volwassenen: 19:30.", "Adults: 19:30 (7:30 p.m.).")),
      CH("Wanneer zijn de wedstrijden?", ["op zondag", "op woensdag", "op zaterdag"], 0, "When are the competitions?", ("Altijd op zondag.", "Always on Sunday."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Wij hebben morgen een ___ tegen een andere club.", ["wedstrijd", "informatie", "dame"], 0, "Tomorrow we have a game against another club.", ("wedstrijd.", "game.")),
      CH("De kinderen ___ buiten met een bal.", ["spelen", "trainen", "sporten"], 0, "The children play outside with a ball.", ("spelen.", "play.")),
      CH("De supermarkt is ___ 8:00 open.", ["vanaf", "iedereen", "team"], 0, "The supermarket is open from 8:00.", ("vanaf.", "from.")),
      CH("___ is welkom op het feest.", ["Iedereen", "Vanaf", "Team"], 0, "Everyone is welcome at the party.", ("iedereen.", "everyone.")),
      CH("Ons ___ heeft elf spelers.", ["team", "dame", "informatie"], 0, "Our team has eleven players.", ("team.", "team.")),
      CH("Ik wil fit worden. Ik ga drie keer per week …", ["sporten", "spelen", "dames"], 0, "I want to get fit. I'm going to work out three times a week.", ("sporten.", "work out."))]),
    conj([("Ik ___ op maandag.", "trainen", "train", "I practice on Monday.", "ik → train", "ik → train"), ("Mijn dochter ___ graag voetbal.", "spelen", "speelt", "My daughter likes playing soccer.", "zij → speel + t", "she → speelt"),
          ("___ jij vaak?", "sporten", "Sport", "Do you work out often?", "Vraag: sport jij — zonder t.", "no t.")]),
    say([("Ask how often someone works out.", "Hoe vaak sport jij?"), ("Say your team has a game on Saturday.", "Mijn team speelt zaterdag een wedstrijd."), ("Say everyone is welcome.", "Iedereen is welkom.")]),
  ])

# ---------------------------------------------------------------- 8.4
lessons["t8-04"] = dict(number="8.4", nl="Zinnen maken (2)", en="Sentences with two verbs",
  goals=["Put the first verb in second place", "Put the second verb at the end", "Use this with willen, kunnen, mogen, moeten and gaan"],
  sections=[
    vocab([V("de hoofdzin", "the main clause", "duh HOHFT-zin"), V("het werkwoord", "the verb", "ut VERK-vohrt"), V("aan het einde", "at the end", "ahn ut EYN-duh")]),
    info("Twee werkwoorden", "Two verbs in one sentence", paragraphs=[
      "You learned in 3.13: in a main clause the verb is in second place. Ik sport op zaterdag.",
      "With two verbs, the first one (the one you conjugate) stays in second place. The second verb is the whole verb (infinitive) and goes to the very end.",
      "This happens with willen, kunnen, mogen, moeten and gaan: Ik ga zaterdag sporten. Wij willen een hond kopen. Je mag hier niet fietsen.",
      "Starting with something else? The first verb still comes second, the subject right after it: Zaterdag ga ik sporten."],
      table=[["1", "2a: eerste werkwoord", "3: rest", "2b: tweede werkwoord"], ["Ik", "wil", "morgen", "zwemmen."], ["Zij", "moet", "vandaag", "werken."], ["Morgen", "ga", "ik naar de markt", "fietsen."], ["Wij", "kunnen", "niet", "komen."]], tableNl=True),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik wil vanavond pizza eten.", "Ik wil eten vanavond pizza.", "Ik vanavond wil pizza eten."], 0, None, ("eten aan het einde.", "Infinitive at the end.")),
      CH(None, ["Hij moet morgen vroeg opstaan.", "Hij moet opstaan morgen vroeg.", "Morgen hij moet vroeg opstaan."], 0, None, ("opstaan aan het einde.", "At the end.")),
      CH(None, ["Zaterdag gaan wij zwemmen.", "Zaterdag wij gaan zwemmen.", "Zaterdag gaan zwemmen wij."], 0, None, ("Na zaterdag: werkwoord, dan wij.", "Verb second, then wij.")),
      CH(None, ["Je mag hier niet roken.", "Je mag roken hier niet.", "Je hier mag niet roken."], 0, None, ("roken aan het einde.", "At the end.")),
      CH(None, ["Kun jij mij helpen?", "Kun jij helpen mij?", "Jij kun mij helpen?"], 0, None, ("Vraag: werkwoord eerst, helpen aan het einde.", "Question: verb first, infinitive last."))]),
    conj([("Ik ___ vrijdag naar de bioscoop gaan.", "willen", "wil", "I want to go to the movies on Friday.", "ik → wil (geen t)", "ik → wil"),
          ("Wij ___ morgen niet komen.", "kunnen", "kunnen", "We can't come tomorrow.", "wij → kunnen", "wij → kunnen"),
          ("Zij ___ een nieuwe fiets kopen.", "gaan", "gaat", "She's going to buy a new bike.", "zij → gaat", "she → gaat"),
          ("Jullie ___ hier wachten.", "moeten", "moeten", "You (all) have to wait here.", "jullie → moeten", "jullie → moeten")]),
    order([(["ik", "ga", "zaterdag", "voetballen"], "Ik ga zaterdag voetballen.", "I'm going to play soccer on Saturday."),
           (["morgen", "moet", "ik", "werken"], "Morgen moet ik werken.", "Tomorrow I have to work."),
           (["wil", "je", "koffie", "drinken"], "Wil je koffie drinken?", "Would you like to drink coffee?"),
           (["mijn", "zoon", "kan", "al", "fietsen"], "Mijn zoon kan al fietsen.", "My son can already ride a bike.")]),
    say([("Say what you're going to do on Saturday.", "Zaterdag ga ik zwemmen."), ("Say you have to work tomorrow.", "Morgen moet ik werken."), ("Ask if someone wants to come along.", "Wil je meegaan?")]),
  ])

# ---------------------------------------------------------------- 8.5
lessons["t8-05"] = dict(number="8.5", nl="Wat is je hobby?", en="Hobbies",
  goals=["Talk about hobbies: tekenen, zwemmen, dansen, muziek", "Use houden van: Ik houd van muziek", "Use weer (again) and gezond"],
  sections=[
    vocab([V("de hobby", "the hobby", "duh HOB-bee"), V("houden van", "to love · to like a lot", "HOW-duh vahn"), V("vertellen", "to tell", "vur-TEL-luh"), V("tekenen", "to draw", "TAY-kuh-nuh"),
           V("zwemmen", "to swim", "ZVEM-muh"), V("dansen", "to dance", "DAHN-suh"), V("de muziek", "the music", "duh mew-ZEEK"), V("de bal", "the ball", "duh BAHL"),
           V("de vriend · de vrienden", "the friend · the friends", "duh VREENT · duh VREEN-duh"), V("weer", "again", "VAYR", "also: the weather"), V("bewegen", "to move · to exercise", "buh-VAY-khuh"),
           V("gezond", "healthy", "khuh-ZONT")]),
    text("Mijn hobby", "My hobby", [
      L("Ahmet (28): 'Ik houd van koken! Elke zondag kook ik voor mijn vrienden. Vandaag maak ik weer soep.'", "Ahmet (28): 'I love cooking! Every Sunday I cook for my friends. Today I'm making soup again.'"),
      L("Ruth (61): 'Ik zwem drie keer per week. Bewegen is gezond, en in het water heb ik geen pijn in mijn knieën.'", "Ruth (61): 'I swim three times a week. Exercise is healthy, and in the water my knees don't hurt.'"),
      L("Noud (12): 'Mijn hobby is tekenen. Ik teken dieren: honden, paarden, alles!'", "Noud (12): 'My hobby is drawing. I draw animals: dogs, horses, everything!'"),
      L("Karin (40): 'Ik dans op dinsdag in een groep. En thuis luister ik de hele dag naar muziek.'", "Karin (40): 'I dance in a group on Tuesdays. And at home I listen to music all day.'")]),
    info("Ik houd van …", "I love …", paragraphs=[
      "houden van = to love, to like a lot: Ik houd van muziek. Hij houdt van voetbal. In speech often 'Ik hou van …' (without d).",
      "With a verb: Ik houd van koken / van zwemmen.",
      "weer = again: Vandaag regent het weer. (Careful: het weer = the weather!)",
      "bewegen = to move, exercise: Bewegen is gezond. gezond = healthy.",
      "vertellen = to tell: Vertel eens over je hobby! (Tell me about your hobby!)"],
      examples=[("Wat is je hobby?", "What's your hobby?"), ("Ik houd van dansen.", "I love dancing."), ("Fruit is gezond.", "Fruit is healthy.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Ahmet kookt elke zondag.", True, "Ahmet cooks every Sunday.", "Ja, voor zijn vrienden.", "Yes, for his friends."),
      TF("Ruth zwemt één keer per week.", False, "Ruth swims once a week.", "Nee, drie keer.", "No, three times."),
      TF("Ruth vindt bewegen gezond.", True, "Ruth thinks exercise is healthy.", "Ja.", "Yes."),
      TF("Noud tekent auto's.", False, "Noud draws cars.", "Nee, dieren.", "No, animals."),
      TF("Karin danst op dinsdag.", True, "Karin dances on Tuesday.", "Ja, in een groep.", "Yes, in a group.")]),
    choice("Welke zin betekent bijna hetzelfde?", "Which sentence means almost the same?", [
      CH("Esmee houdt van katten.", ["Esmee vindt katten heel leuk.", "Esmee heeft een kat.", "Esmee vindt katten vervelend."], 0, None, ("houden van = heel leuk vinden.", "love = like a lot.")),
      CH("Hardlopen is mijn hobby.", ["Ik loop graag hard.", "Ik loop nooit hard.", "Hardlopen is mijn werk."], 0, None, ("Een hobby doe je graag.", "A hobby is something you enjoy.")),
      CH("Groente is gezond.", ["Groente is goed voor je lichaam.", "Groente is lekker.", "Groente is duur."], 0, None, ("gezond = goed voor je lichaam.", "good for your body.")),
      CH("De bus is weer te laat.", ["De bus is nog een keer te laat.", "De bus is nooit te laat.", "De bus is op tijd."], 0, None, ("weer = nog een keer.", "again."))]),
    conj([("Ik ___ van muziek.", "houden", "houd", "I love music.", "ik → houd (of hou)", "ik → houd"), ("Mijn zus ___ heel mooi.", "tekenen", "tekent", "My sister draws really well.", "zij → teken + t", "she → tekent"),
          ("Wij ___ op zaterdag.", "dansen", "dansen", "We dance on Saturday.", "wij → dansen", "wij → dansen"), ("Hij ___ over zijn reis.", "vertellen", "vertelt", "He tells about his trip.", "hij → vertel + t", "he → vertelt")]),
    say([("Say what your hobby is.", "Mijn hobby is lezen."), ("Say you love music.", "Ik houd van muziek."), ("Ask someone about their hobby.", "Wat is jouw hobby?")]),
  ])

# ---------------------------------------------------------------- 8.6
lessons["t8-06"] = dict(number="8.6", nl="Een formulier invullen", en="Filling in a form",
  goals=["Fill in a form: voornaam, achternaam, adres, postcode, geboortedatum", "Write a Dutch address and postcode the right way", "Use daarom"],
  sections=[
    vocab([V("het formulier", "the form", "ut for-mew-LEER"), V("invullen", "to fill in · fill out", "IN-vuhl-luh"), V("zich inschrijven", "to sign up · to register", "zikh IN-skhrey-vuh"),
           V("de cursus", "the course · the class", "duh KUHR-zus"), V("starten", "to start", "STAHR-tuh"), V("het adres", "the address", "ut ah-DRES"), V("het huisnummer", "the house number", "ut HOWS-nuhm-mur"),
           V("de postcode", "the zip code · postcode", "duh POST-koh-duh"), V("de woonplaats", "the town you live in", "duh VOHN-plaahts"), V("het telefoonnummer", "the phone number", "ut tay-luh-FOHN-nuhm-mur"),
           V("het e-mailadres", "the email address", "ut EE-mayl-ah-dres"), V("de geboortedatum", "the date of birth", "duh khuh-BOHR-tuh-daah-tuhm"), V("daarom", "that's why · so", "DAAH-rom")]),
    text("Pim schrijft zich in", "Pim signs up", [
      L("Pim wil beter koken. Daarom wil hij een kookcursus doen bij de bibliotheek.", "Pim wants to cook better. That's why he wants to take a cooking class at the library."),
      L("Kookcursus 'Lekker en gezond' · 8 lessen · start op dinsdag 3 maart · elke dinsdag 19:00–21:00 · € 95", "Cooking class 'Tasty and healthy' · 8 lessons · starts Tuesday March 3 · every Tuesday 7–9 p.m. · €95"),
      L("Voornaam: Pim · Achternaam: de Graaf · Adres: Lindelaan 27 · Postcode: 5612 KT · Woonplaats: Eindhoven", "First name: Pim · Last name: de Graaf · Address: Lindelaan 27 · Postcode: 5612 KT · Town: Eindhoven"),
      L("Telefoonnummer: 06-12345678 · E-mailadres: pim.degraaf@voorbeeld.nl · Geboortedatum: 17-09-1993", "Phone: 06-12345678 · Email: pim.degraaf@voorbeeld.nl · Date of birth: 17-09-1993")],
      "Made-up person, address and numbers. de bibliotheek = the library. voorbeeld = example."),
    info("Een Nederlands adres", "Dutch addresses and dates", paragraphs=[
      "Street first, then the number: Lindelaan 27 (not 27 Lindelaan).",
      "A Dutch postcode is 4 digits + 2 letters: 5612 KT. It goes before the town: 5612 KT Eindhoven.",
      "Dates go day–month–year: 17-09-1993 is September 17, 1993. (In the US that would be 09-17-1993!)",
      "Mobile numbers start with 06. Many forms ask for your BSN (citizen service number) — only give it to official organizations.",
      "daarom = that's why: Ik wil beter Nederlands spreken. Daarom doe ik een cursus. After daarom the verb comes right away (daarom doe ik)."],
      examples=[("Wilt u dit formulier invullen?", "Would you fill in this form?"), ("Ik wil me inschrijven voor de cursus.", "I'd like to sign up for the class."), ("Wat is uw geboortedatum?", "What's your date of birth?")]),
    choice("Lees het formulier", "Read the form", [
      CH("Waarom doet Pim de cursus?", ["Hij wil beter koken.", "Hij werkt in de bibliotheek.", "Hij wil een formulier invullen."], 0, "Why is Pim taking the class?", ("Hij wil beter koken.", "To cook better.")),
      CH("Hoeveel lessen heeft de cursus?", ["8", "3", "95"], 0, "How many lessons?", ("8 lessen.", "8.")),
      CH("Wat is de postcode van Pim?", ["5612 KT", "27", "06-12345678"], 0, "What's Pim's postcode?", ("4 cijfers + 2 letters.", "4 digits + 2 letters.")),
      CH("Wanneer is Pim jarig?", ["17 september", "3 maart", "9 juli"], 0, "When is Pim's birthday?", ("17-09: dag eerst, dan maand.", "Day, then month.")),
      CH("Hoelang duurt elke les?", ["twee uur", "acht uur", "een half uur"], 0, "How long is each lesson?", ("19:00–21:00.", "7–9 p.m.: two hours."))]),
    match("Zoek bij elkaar", "Find the pairs", [["3512 JK", "de postcode"], ["Kerkstraat 8", "het adres"], ["06-98765432", "het telefoonnummer"], ["anna@voorbeeld.nl", "het e-mailadres"],
      ["02-04-1990", "de geboortedatum"], ["Utrecht", "de woonplaats"]], "Tap a value, then what it is."),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Je moet hier je naam …", ["invullen", "starten", "daarom"], 0, "You have to fill in your name here.", ("invullen.", "fill in.")),
      CH("De cursus ___ op 1 september.", ["start", "vult in", "schrijft"], 0, "The class starts on September 1.", ("starten.", "start.")),
      CH("Ik ben moe, ___ ga ik vroeg naar bed.", ["daarom", "want", "maar"], 0, "I'm tired, that's why I'm going to bed early.", ("daarom = that's why.", "that's why.")),
      CH("Ik wil me ___ voor de cursus.", ["inschrijven", "invullen", "starten"], 0, "I want to sign up for the class.", ("zich inschrijven = sign up.", "sign up."))]),
    say([("Say your first name and spell it.", "Mijn voornaam is Maria: M-A-R-I-A."), ("Say your date of birth the Dutch way.", "Mijn geboortedatum is 4 juli 1995."), ("Say you'd like to sign up.", "Ik wil me graag inschrijven.")]),
  ])

# ---------------------------------------------------------------- 8.7
lessons["t8-07"] = dict(number="8.7", nl="De broek, een broek – het paard, een paard", en="When to use een (and when not)",
  goals=["Use een for one thing that isn't known yet", "Use de/het for something known or specific", "Drop een with plurals and with things you can't count"],
  sections=[
    vocab([V("een", "a · an", "un"), V("tellen", "to count", "TEL-luh"), V("het lidwoord", "the article", "ut LIT-vohrt")]),
    info("Een, de, het – of niets", "a, the – or nothing", paragraphs=[
      "een = a/an: for one thing that's new or not specific: Ik zie een hond. Zij koopt een jurk.",
      "de/het = the: for something known or specific: De hond is groot. Het paard is bruin.",
      "Plural: no een (just like English 'some' or nothing): Ik koop schoenen. De schoenen zijn duur.",
      "Things you can't count (water, rijst, melk, muziek, geld): no een: Ik drink water. Hij heeft geld.",
      "English sometimes says 'a' where Dutch doesn't: Ik ben docent. (I'm a teacher.) Jobs after zijn have no een!"],
      table=[["", "nieuw · new", "bekend · known"], ["één ding", "Ik zie een paard.", "Het paard is mooi."], ["meer dingen", "Ik zie paarden.", "De paarden zijn mooi."], ["niet te tellen", "Ik drink thee.", "De thee is heet."]], tableNl=True),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Heb jij broers?", "Heb jij een broers?"], 0, None, ("Meervoud: geen een.", "Plural: no een.")), CH(None, ["Ik drink koffie.", "Ik drink een koffie."], 0, None, ("Koffie (als drank) tel je niet. In een café zeg je wel: Een koffie, graag!", "Uncountable; but ordering 'een koffie' is fine.")),
      CH(None, ["Mijn moeder is verpleegkundige.", "Mijn moeder is een verpleegkundige."], 0, None, ("Beroep na zijn: geen een.", "Job after zijn: no een.")),
      CH(None, ["Ik koop een fiets.", "Ik koop fiets."], 0, None, ("Eén ding, nieuw: een.", "One new thing: een.")),
      CH(None, ["Wij hebben een tuin.", "Wij hebben tuin."], 0, None, ("een tuin.", "een.")), CH(None, ["Zij eet rijst.", "Zij eet een rijst."], 0, None, ("Rijst tel je niet.", "Uncountable.")),
      CH(None, ["Hij speelt in een team.", "Hij speelt in team."], 0, None, ("een team.", "een.")), CH(None, ["Ik zie een koe. De koe eet gras.", "Ik zie de koe. Een koe eet gras."], 0, None, ("Eerst nieuw (een), dan bekend (de).", "New first (een), then known (de)."))]),
    choice("Een, de, het of niets?", "een, de, het or nothing?", [
      CH("Ik zie ___ meisje bij de bushalte.", ["een", "het", "—"], 0, "I see a girl at the bus stop.", ("Nieuw, één: een.", "New, one: een.")),
      CH("Wij hebben een kat. ___ kat heet Poes.", ["De", "Een", "Het"], 0, "We have a cat. The cat is called Poes.", ("Nu bekend: de kat.", "Now known: de kat.")),
      CH("Mijn broer is ___ kok.", ["—", "een", "de"], 0, "My brother is a cook.", ("Beroep na zijn: niets.", "Job after zijn: nothing.")),
      CH("Ik eet graag ___ appels.", ["—", "een", "het"], 0, "I like eating apples.", ("Meervoud, niet bekend: niets.", "Plural: nothing."))]),
    say([("Say you see a dog.", "Ik zie een hond."), ("Say what you are (job), without een.", "Ik ben docent."), ("Say you drink water.", "Ik drink water.")]),
  ])

# ---------------------------------------------------------------- 8.8
lessons["t8-08"] = dict(number="8.8", nl="Wat doe jij in het weekend?", en="The weekend",
  goals=["Talk about the weekend: op bezoek, uit eten, een dagje weg", "Name places: het museum, het strand, de zee, het restaurant", "Use als (when/if)"],
  sections=[
    vocab([V("het weekend", "the weekend", "ut VEE-kent"), V("op bezoek gaan", "to go visit", "op buh-ZOOK khaahn"), V("uit eten gaan", "to eat out", "owt AY-tuh khaahn"),
           V("het restaurant", "the restaurant", "ut res-toh-RAHNT"), V("zingen", "to sing", "ZING-uh"), V("het liedje", "the song", "ut LEET-yuh"), V("de radio", "the radio", "duh RAAH-dee-yoh"),
           V("het concert", "the concert", "ut kon-SERT"), V("het museum", "the museum", "ut mew-ZAY-yum"), V("de zee", "the sea", "duh ZAY"), V("het strand", "the beach", "ut STRAHNT"),
           V("een dagje weg", "a day out", "un DAHKH-yuh VEKH"), V("als", "if · when", "AHLS")]),
    text("Wat doe jij in het weekend?", "What do you do on the weekend?", [
      L("Fay (24): 'Op zaterdag ga ik op bezoek bij mijn ouders in Zwolle. Mijn vader kookt altijd. Gezellig!'", "Fay (24): 'On Saturday I visit my parents in Zwolle. My dad always cooks. Cozy!'"),
      L("Ricardo (35): 'Ik zing in een koor. Op zondag zingen we in de kerk. En ik luister veel naar de radio.'", "Ricardo (35): 'I sing in a choir. On Sunday we sing in church. And I listen to the radio a lot.'"),
      L("Ilse (58): 'Als het mooi weer is, ga ik een dagje weg. Naar de zee, of naar een museum in Amsterdam.'", "Ilse (58): 'When the weather is nice, I have a day out. To the sea, or to a museum in Amsterdam.'"),
      L("Joost (42): 'In het weekend werk ik op de boerderij. De koeien hebben geen weekend!'", "Joost (42): 'On weekends I work on the farm. The cows don't get a weekend!'")],
      "het koor = the choir. gezellig = cozy, nice, fun (a very Dutch word)."),
    info("Als het mooi weer is …", "als = if / when", paragraphs=[
      "op bezoek gaan bij = to visit someone: Ik ga op bezoek bij mijn oma. uit eten gaan = to eat out: We gaan uit eten in een restaurant.",
      "een dagje weg = a day trip: naar het strand, naar de zee, naar een museum.",
      "als = if/when: Als het regent, blijf ik thuis. In the als-part the verb goes to the end (regent). You'll practice this more in A2.",
      "The Netherlands is a small country: the coast is never very far away."],
      examples=[("In het weekend ga ik op bezoek bij mijn zus.", "On the weekend I visit my sister."), ("We gaan uit eten.", "We're eating out."), ("Als ik tijd heb, ga ik naar een museum.", "If I have time, I go to a museum.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Fay gaat op bezoek bij haar ouders.", True, "Fay visits her parents.", "Ja, in Zwolle.", "Yes, in Zwolle."),
      TF("Ricardo zingt in een koor.", True, "Ricardo sings in a choir.", "Ja.", "Yes."),
      TF("Ilse gaat altijd naar het strand.", False, "Ilse always goes to the beach.", "Nee, als het mooi weer is: naar de zee of een museum.", "Only when the weather is nice."),
      TF("Joost is in het weekend vrij.", False, "Joost is off on weekends.", "Nee, hij werkt op de boerderij.", "No, he works on the farm.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Wij koken niet. Wij gaan uit …", ["eten", "zingen", "bezoek"], 0, "We're not cooking. We're eating out.", ("uit eten.", "eat out.")),
      CH("Mijn tante is ziek. Ik ga op ___ bij haar.", ["bezoek", "strand", "museum"], 0, "My aunt is sick. I'm going to visit her.", ("op bezoek.", "visit.")),
      CH("In het ___ zie je oude schilderijen.", ["museum", "strand", "concert"], 0, "In the museum you see old paintings.", ("museum.", "museum.")),
      CH("___ het regent, neem ik de bus.", ["Als", "Op", "Weg"], 0, "If it rains, I take the bus.", ("als = if.", "if.")),
      CH("Ik luister naar een mooi …", ["liedje", "strand", "bezoek"], 0, "I'm listening to a nice song.", ("liedje.", "song.")),
      CH("Het is warm! We gaan zwemmen in de …", ["zee", "radio", "museum"], 0, "It's hot! We're going swimming in the sea.", ("zee.", "sea."))]),
    conj([("Ik ___ op bezoek bij mijn oma.", "gaan", "ga", "I'm visiting my grandma.", "ik → ga", "ik → ga"), ("Mijn dochter ___ de hele dag.", "zingen", "zingt", "My daughter sings all day.", "zij → zing + t", "she → zingt"),
          ("___ jullie zondag naar het strand?", "gaan", "Gaan", "Are you (all) going to the beach on Sunday?", "jullie → gaan", "jullie → gaan")]),
    say([("Say what you do on the weekend.", "In het weekend ga ik op bezoek bij vrienden."), ("Ask a friend about their weekend.", "Wat doe jij in het weekend?"), ("Say: if it's nice out, I go to the beach.", "Als het mooi weer is, ga ik naar het strand.")]),
  ])

# ---------------------------------------------------------------- 8.9
lessons["t8-09"] = dict(number="8.9", nl="Geen of niet", en="Saying no: geen or niet",
  goals=["Use geen instead of een, and with plurals or uncountable words without de", "Use niet in all other cases", "Answer questions with a full no-sentence"],
  sections=[
    vocab([V("geen", "no · not a · not any", "KHAYN"), V("niet", "not", "NEET")]),
    info("Geen of niet?", "geen or niet?", paragraphs=[
      "geen replaces een: Heb je een auto? — Nee, ik heb geen auto.",
      "geen also goes with plurals and uncountable words that have no de/het: Heb je kinderen? — Nee, ik heb geen kinderen. Drink je melk? — Nee, ik drink geen melk.",
      "niet in all other cases: with verbs, adjectives, de/het-words, names and places: Ik werk niet. Het is niet duur. Ik zie de bus niet. Ik woon niet in Utrecht.",
      "Where does niet go? Usually at the end, or before an adjective, a place (in, naar …) or the second verb: Ik kom morgen niet. Hij is niet ziek. Ik ga niet naar huis. Ik kan niet zwemmen."],
      table=[["vraag", "geen", "niet"], ["Heb je een fiets?", "Nee, ik heb geen fiets.", ""], ["Eet je vlees?", "Nee, ik eet geen vlees.", ""], ["Fiets je?", "", "Nee, ik fiets niet."],
             ["Is het koud?", "", "Nee, het is niet koud."], ["Zie je de kat?", "", "Nee, ik zie de kat niet."]], tableNl=True),
    choice("Geen of niet?", "geen or niet?", [
      CH("Ik heb ___ broer.", ["geen", "niet"], 0, "I don't have a brother.", ("een broer → geen broer.", "een → geen.")), CH("Het eten is ___ lekker.", ["geen", "niet"], 1, "The food isn't tasty.", ("Voor een bijvoeglijk naamwoord: niet.", "Before an adjective: niet.")),
      CH("Wij hebben ___ tijd.", ["geen", "niet"], 0, "We don't have time.", ("tijd (zonder de): geen.", "geen.")), CH("Ik vind de film ___ leuk.", ["geen", "niet"], 1, "I don't like the movie.", ("niet leuk.", "niet.")),
      CH("Zij drinkt ___ alcohol.", ["geen", "niet"], 0, "She doesn't drink alcohol.", ("alcohol: niet te tellen → geen.", "geen.")), CH("De bus komt ___.", ["geen", "niet"], 1, "The bus isn't coming.", ("Bij een werkwoord: niet.", "With a verb: niet.")),
      CH("Ik heb ___ huisdieren.", ["geen", "niet"], 0, "I don't have pets.", ("Meervoud zonder de: geen.", "Plural: geen.")), CH("Ik ken jouw zus ___.", ["geen", "niet"], 1, "I don't know your sister.", ("jouw zus: niet.", "niet.")),
      CH("Ik ga vandaag ___ naar mijn werk.", ["geen", "niet"], 1, "I'm not going to work today.", ("Voor naar: niet.", "Before naar: niet.")), CH("U mag hier ___ roken.", ["geen", "niet"], 1, "You may not smoke here.", ("Voor het tweede werkwoord: niet.", "Before the infinitive: niet."))]),
    choice("Is de zin goed of fout?", "Is the sentence right or wrong?", [
      CH("Ik drink niet koffie.", GF, 1, None, ("Fout: Ik drink geen koffie.", "Wrong: geen koffie.")), CH("Hij heeft geen auto.", GF, 0, None, ("Goed.", "Right.")),
      CH("Wij wonen geen in Rotterdam.", GF, 1, None, ("Fout: Wij wonen niet in Rotterdam.", "Wrong: niet in.")), CH("De winkel is niet open.", GF, 0, None, ("Goed.", "Right.")),
      CH("Zij houdt geen van sport.", GF, 1, None, ("Fout: Zij houdt niet van sport.", "Wrong: niet van.")), CH("Ik heb geen vragen.", GF, 0, None, ("Goed.", "Right."))]),
    order([(["nee", "ik", "heb", "geen", "kinderen"], "Nee, ik heb geen kinderen.", "No, I don't have children."), (["ik", "kom", "morgen", "niet"], "Ik kom morgen niet.", "I'm not coming tomorrow."),
           (["het", "is", "niet", "ver"], "Het is niet ver.", "It isn't far.")]),
    say([("Say you don't have a car.", "Ik heb geen auto."), ("Say you don't eat meat.", "Ik eet geen vlees."), ("Say it isn't cold.", "Het is niet koud.")]),
  ])

# ---------------------------------------------------------------- 8.10
lessons["t8-10"] = dict(number="8.10", nl="Op vakantie", en="On vacation: a postcard",
  goals=["Read and write a short postcard", "Use vacation words: de camping, de tent, het hotel, de berg", "Say what the weather is like"],
  sections=[
    vocab([V("de vakantie", "the vacation · the holiday", "duh vah-KAHN-see"), V("op vakantie gaan", "to go on vacation", "op vah-KAHN-see khaahn"), V("de ansichtkaart", "the postcard", "duh AHN-sikht-kaahrt"),
           V("de camping", "the campground", "duh KEM-ping"), V("de tent", "the tent", "duh TENT"), V("het hotel", "the hotel", "ut hoh-TEL"), V("de berg", "the mountain", "duh BERKH"),
           V("wandelen", "to walk · to hike", "VAHN-duh-luh"), V("de zon", "the sun", "duh ZON"), V("schijnen", "to shine", "SKHEY-nuh"), V("lekker", "nice · tasty", "LEK-kur"),
           V("de groeten", "greetings · regards", "duh KHROO-tuh"), V("tot ziens", "see you", "tot ZEENS")]),
    text("Een kaart uit Oostenrijk", "A postcard from Austria", [
      L("Lieve Esmee,", "Dear Esmee,"),
      L("Groeten uit Oostenrijk! Wij zijn op een camping bij een meer. We slapen in een kleine tent.", "Greetings from Austria! We're at a campground by a lake. We sleep in a small tent."),
      L("Overdag wandelen we in de bergen. De zon schijnt, maar 's avonds is het koud.", "During the day we hike in the mountains. The sun is shining, but in the evening it's cold."),
      L("Het eten is lekker: elke dag soep en brood. Vrijdag rijden we weer naar huis.", "The food is good: soup and bread every day. On Friday we drive home again."),
      L("Tot ziens! Veel groeten van Ruth en Noud", "See you! Lots of love, Ruth and Noud")],
      "het meer = the lake. overdag = during the day. 's avonds = in the evening."),
    info("Een kaart schrijven", "Writing a postcard", paragraphs=[
      "Start: Lieve (dear, for friends and family) or Beste (dear, a bit more neutral) + name.",
      "Say where you are and what you do: Wij zijn in … / We slapen in een hotel / We wandelen veel.",
      "The weather: De zon schijnt. Het regent. Het is warm / koud.",
      "End: Groeten / Veel groeten / Liefs (love) + your name. Tot ziens! (see you)",
      "Popular Dutch vacations: camping in France, skiing in Austria, a cottage at the coast, or a trip across the border to Germany or Belgium."],
      examples=[("Groeten uit Spanje!", "Greetings from Spain!"), ("Het weer is mooi.", "The weather is nice."), ("Veel groeten van …", "Lots of love from …")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Ruth en Noud zijn in een hotel.", False, "Ruth and Noud are in a hotel.", "Nee, op een camping.", "No, at a campground."),
      TF("Ze slapen in een tent.", True, "They sleep in a tent.", "Ja, een kleine tent.", "Yes, a small tent."),
      TF("Het is 's avonds warm.", False, "It's warm in the evening.", "Nee, 's avonds is het koud.", "No, it's cold."),
      TF("Ze gaan vrijdag naar huis.", True, "They go home on Friday.", "Ja.", "Yes.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Het is mooi weer. De zon …", ["schijnt", "regent", "wandelt"], 0, "It's nice out. The sun is shining.", ("schijnen.", "shine.")),
      CH("We slapen niet in een tent, maar in een …", ["hotel", "berg", "kaart"], 0, "We're not sleeping in a tent but in a hotel.", ("hotel.", "hotel.")),
      CH("In de ___ is het vaak koud.", ["bergen", "groeten", "tenten"], 0, "It's often cold in the mountains.", ("bergen.", "mountains.")),
      CH("___ Daan, groeten uit Italië!", ["Lieve", "Tot ziens", "Liefs"], 0, "Dear Daan, greetings from Italy!", ("Begin: Lieve.", "Start: Lieve.")),
      CH("Ik stuur oma een …", ["ansichtkaart", "camping", "berg"], 0, "I'm sending grandma a postcard.", ("ansichtkaart.", "postcard."))]),
    order([(["groeten", "uit", "frankrijk"], "Groeten uit Frankrijk!", "Greetings from France!"), (["wij", "slapen", "in", "een", "tent"], "Wij slapen in een tent.", "We sleep in a tent."),
           (["de", "zon", "schijnt", "elke", "dag"], "De zon schijnt elke dag.", "The sun shines every day.")]),
    say([("Say greetings from a country you like.", "Groeten uit Italië!"), ("Say the sun is shining.", "De zon schijnt."), ("End a postcard.", "Veel groeten van …")]),
  ])

# ---------------------------------------------------------------- 8.11
lessons["t8-11"] = dict(number="8.11", nl="Ik begrijp het niet", en="When you don't understand",
  goals=["Say you don't understand", "Ask someone to repeat, speak slowly or spell a word", "Ask what a word means"],
  sections=[
    vocab([V("begrijpen", "to understand", "buh-KHREY-puh"), V("herhalen", "to repeat", "her-HAAH-luh"), V("langzaam", "slow · slowly", "LAHNG-zaahm"), V("spellen", "to spell", "SPEL-luh"),
           V("betekenen", "to mean", "buh-TAY-kuh-nuh"), V("Pardon?", "Sorry? · Excuse me?", "par-DON"), V("nog een keer", "once more · again", "nokh un KAYR")]),
    text("Aan de telefoon", "On the phone", [
      L("Met Sportclub De Sprinters, u spreekt met Wim.", "De Sprinters sports club, Wim speaking.", "Wim"),
      L("Goedemiddag. Ik wil informatie over de training voor volwassenen.", "Good afternoon. I'd like information about the adult training.", "Kim"),
      L("Ja hoor. Die is op maandag en donderdag van half acht tot negen uur, op de atletiekbaan achter het zwembad.", "Sure. It's Monday and Thursday from seven-thirty to nine, on the track behind the swimming pool.", "Wim"),
      L("Pardon? Ik begrijp het niet. Kunt u wat langzamer praten?", "Sorry? I don't understand. Could you speak a bit more slowly?", "Kim"),
      L("Natuurlijk. Maandag … en … donderdag. Half acht.", "Of course. Monday … and … Thursday. Seven-thirty.", "Wim"),
      L("Dank u. En wat betekent 'atletiekbaan'?", "Thank you. And what does 'atletiekbaan' mean?", "Kim"),
      L("Dat is de baan waar je hardloopt. Een rondje is 400 meter.", "That's the track where you run. One lap is 400 meters.", "Wim"),
      L("O, nu begrijp ik het. Dank u wel!", "Oh, now I get it. Thank you!", "Kim")],
      "half acht = 7:30 (half before eight, see 6.15)."),
    info("Wat zeg je als je het niet begrijpt?", "Useful phrases", paragraphs=[
      "Pardon? / Sorry? — Ik begrijp het niet. / Ik versta u niet. (I can't hear/understand you.)",
      "Kunt u dat herhalen? / Nog een keer, alstublieft. (Once more, please.)",
      "Kunt u wat langzamer praten? (Could you speak more slowly?)",
      "Kunt u dat spellen? / Hoe schrijf je dat? (How do you spell that?)",
      "Wat betekent …? (What does … mean?) — Wat is … in het Engels?",
      "Tip: many Dutch people switch to English when they hear an accent. If you want to practice, say: Ik leer Nederlands. Kunnen we Nederlands praten?"],
      examples=[("Sorry, ik begrijp het niet.", "Sorry, I don't understand."), ("Kunt u dat spellen?", "Could you spell that?"), ("Wat betekent 'gezellig'?", "What does 'gezellig' mean?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Kim belt de sportclub.", True, "Kim calls the sports club.", "Ja, ze wil informatie.", "Yes, she wants information."),
      TF("Kim begrijpt Wim meteen.", False, "Kim understands Wim right away.", "Nee, hij praat te snel.", "No, he talks too fast."),
      TF("De training is op dinsdag.", False, "The training is on Tuesday.", "Nee, op maandag en donderdag.", "No, Monday and Thursday."),
      TF("Een rondje is 400 meter.", True, "One lap is 400 meters.", "Ja.", "Yes.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("De vrouw praat heel snel.", ["Kunt u wat langzamer praten?", "Kunt u dat spellen?", "Tot ziens!"], 0, "The woman talks very fast.", ("langzamer.", "slower.")),
      CH("Je kent het woord 'koor' niet.", ["Wat betekent 'koor'?", "Ik begrijp het.", "Pardon, waar is het koor?"], 0, "You don't know the word 'koor'.", ("Wat betekent …?", "What does … mean?")),
      CH("Je wilt een naam opschrijven.", ["Kunt u dat spellen?", "Kunt u dat herhalen?", "Wat betekent dat?"], 0, "You want to write down a name.", ("spellen.", "spell.")),
      CH("Je hoort het niet goed.", ["Pardon? Nog een keer, alstublieft.", "Dank u wel.", "Ik begrijp het."], 0, "You didn't hear it well.", ("nog een keer.", "once more.")),
      CH("De man praat Engels, maar je wilt Nederlands oefenen.", ["Ik leer Nederlands. Kunnen we Nederlands praten?", "Kunt u dat spellen?", "Wat betekent dat?"], 0, None, ("Zeg dat je Nederlands leert.", "Say you're learning Dutch."))]),
    say([("Say you don't understand.", "Sorry, ik begrijp het niet."), ("Ask someone to speak more slowly.", "Kunt u wat langzamer praten?"), ("Ask what a word means.", "Wat betekent dat?"), ("Ask someone to repeat.", "Kunt u dat herhalen?")]),
  ])

# ---------------------------------------------------------------- 8.12
lessons["t8-12"] = dict(number="8.12", nl="Dit, dat, deze, die", en="this, that, these, those",
  goals=["Use deze/die with de-words and plurals", "Use dit/dat with het-words", "Use dit and dat on their own: Dit is mijn broer"],
  sections=[
    vocab([V("dit", "this (het-word)", "DIT"), V("dat", "that (het-word)", "DAHT"), V("deze", "this · these (de-word, plural)", "DAY-zuh"), V("die", "that · those (de-word, plural)", "DEE"),
           V("hier", "here", "HEER"), V("daar", "there", "DAAHR")]),
    info("Dichtbij of ver weg?", "Near or far?", paragraphs=[
      "Near (hier): deze / dit. Far (daar): die / dat.",
      "de-words and all plurals: deze / die → deze hond, die hond, deze schoenen, die schoenen.",
      "het-words (singular): dit / dat → dit paard, dat paard. But plural: deze paarden, die paarden.",
      "On its own, to point at something or someone: Dit is mijn zus. Dat is mijn auto. Dit zijn mijn kinderen. (Always dit/dat here, even with plural or de-words!)"],
      table=[["", "hier (dichtbij)", "daar (ver)"], ["de-woord", "deze tas", "die tas"], ["het-woord", "dit huis", "dat huis"], ["meervoud", "deze tassen · deze huizen", "die tassen · die huizen"]], tableNl=True),
    choice("Kies het goede woord", "Choose the right word", [
      CH("___ fiets hier is van mij. (de fiets)", ["Deze", "Dit"], 0, "This bike here is mine.", ("de fiets → deze.", "de-word → deze.")),
      CH("___ huis daar is heel oud. (het huis)", ["Dat", "Die"], 0, "That house there is very old.", ("het huis, daar → dat.", "het, far → dat.")),
      CH("Wat kosten ___ schoenen hier?", ["deze", "dit"], 0, "What do these shoes here cost?", ("Meervoud → deze.", "Plural → deze.")),
      CH("Ik vind ___ boek hier heel leuk. (het boek)", ["dit", "deze"], 0, "I really like this book here.", ("het boek → dit.", "het → dit.")),
      CH("Zie je ___ man daar? (de man)", ["die", "dat"], 0, "Do you see that man there?", ("de man, daar → die.", "de, far → die.")),
      CH("___ paarden daar zijn van mijn oom.", ["Die", "Dat"], 0, "Those horses there are my uncle's.", ("Meervoud → die.", "Plural → die.")),
      CH("___ is mijn vriendin Fay.", ["Dit", "Deze"], 0, "This is my friend Fay.", ("Alleen: dit is …", "On its own: dit is …")),
      CH("___ zijn mijn ouders.", ["Dit", "Deze"], 0, "These are my parents.", ("Alleen: dit zijn …", "On its own: dit zijn …"))]),
    conj([("Ik wil graag ___ broek hier passen.", "deze/dit", "deze", "I'd like to try on these pants here.", "de broek → deze", "de → deze"),
          ("Is ___ kopje daar van jou?", "die/dat", "dat", "Is that cup there yours?", "het kopje → dat", "het → dat"),
          ("___ appels hier zijn lekker.", "deze/die", "Deze", "These apples here are tasty.", "Meervoud, hier → deze", "plural, here → deze")]),
    say([("Introduce a friend: This is …", "Dit is mijn vriend Ahmet."), ("Ask the price of these shoes.", "Wat kosten deze schoenen?"), ("Say that house there is pretty.", "Dat huis is mooi.")]),
  ])

# ---------------------------------------------------------------- 8.13
lessons["t8-13"] = dict(number="8.13", nl="Vrienden", en="Friends",
  goals=["Talk about friends and what you do together", "Use samen, kennen, elkaar and lachen", "Review: A1 is almost done!"],
  sections=[
    vocab([V("de vriend · de vriendin", "the friend (m · f)", "duh VREENT · duh vreen-DIN"), V("kennen", "to know (a person)", "KEN-nuh"), V("elkaar", "each other", "el-KAAHR"),
           V("samen", "together", "SAAH-muh"), V("lachen", "to laugh", "LAH-khuh"), V("praten", "to talk", "PRAAH-tuh"), V("eenzaam", "lonely", "AYN-zaahm"),
           V("de buurvrouw · de buurman", "the neighbor (f · m)", "duh BUUR-vrow · duh BUUR-mahn"), V("leuk", "nice · fun", "LUHK")]),
    text("Mijn beste vriendin", "My best friend", [
      L("Kim komt uit Ohio en woont nu twee jaar in Nederland. In het begin was ze soms eenzaam. Ze kende niemand.", "Kim is from Ohio and has lived in the Netherlands for two years. At first she was sometimes lonely. She didn't know anyone."),
      L("Nu heeft ze een beste vriendin: Rosa, haar buurvrouw. Ze kennen elkaar van de hardloopclub.", "Now she has a best friend: Rosa, her neighbor. They know each other from the running club."),
      L("Op donderdag lopen ze samen hard. Daarna drinken ze koffie en praten ze over alles.", "On Thursday they run together. Afterwards they have coffee and talk about everything."),
      L("Rosa leert Kim Nederlandse woorden. Kim leert Rosa Amerikaanse recepten. Ze lachen veel.", "Rosa teaches Kim Dutch words. Kim teaches Rosa American recipes. They laugh a lot."),
      L("'Een goede vriendin is belangrijk', zegt Kim. 'Zeker in een nieuw land.'", "'A good friend is important,' says Kim. 'Especially in a new country.'")],
      "was = was; kende = knew (past tense comes in A2). niemand = nobody."),
    info("Vrienden maken", "Making friends", paragraphs=[
      "kennen = to know a person or place: Ken jij Rosa? Ik ken Utrecht goed. (To know a fact is weten: Ik weet het niet.)",
      "elkaar = each other: Wij zien elkaar op zaterdag. samen = together: We koken samen.",
      "Dutch people often make friends through a club, school, work or the neighbors. A coffee date is usually planned ahead in the agenda!",
      "You've reached the end of A1 lessons — time for the SO and the final Examen A1."],
      examples=[("Hoe ken jij Rosa?", "How do you know Rosa?"), ("We kennen elkaar van school.", "We know each other from school."), ("Zullen we samen koffie drinken?", "Shall we have coffee together?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Kim woont al tien jaar in Nederland.", False, "Kim has lived in the Netherlands for ten years.", "Nee, twee jaar.", "No, two years."),
      TF("Rosa is de buurvrouw van Kim.", True, "Rosa is Kim's neighbor.", "Ja.", "Yes."),
      TF("Ze lopen op zaterdag samen hard.", False, "They run together on Saturday.", "Nee, op donderdag.", "No, on Thursday."),
      TF("Kim leert Rosa Amerikaanse recepten.", True, "Kim teaches Rosa American recipes.", "Ja.", "Yes."),
      TF("Kim vindt een goede vriendin niet belangrijk.", False, "Kim doesn't think a good friend is important.", "Nee, ze vindt het heel belangrijk.", "No, she thinks it's very important.")]),
    choice("Kennen of weten?", "kennen or weten?", [
      CH("___ jij mijn broer?", ["Ken", "Weet"], 0, "Do you know my brother?", ("Een persoon → kennen.", "A person → kennen.")),
      CH("Ik ___ niet hoe laat het is.", ["weet", "ken"], 0, "I don't know what time it is.", ("Een feit → weten.", "A fact → weten.")),
      CH("Wij ___ elkaar van het werk.", ["kennen", "weten"], 0, "We know each other from work.", ("elkaar kennen.", "kennen.")),
      CH("___ u waar het station is?", ["Weet", "Kent"], 0, "Do you know where the station is?", ("Een feit/vraag → weten.", "weten."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("We gaan ___ naar de film. Gezellig!", ["samen", "eenzaam", "elkaar"], 0, "We're going to the movie together.", ("samen.", "together.")),
      CH("Hij woont alleen en heeft geen vrienden. Hij is …", ["eenzaam", "samen", "leuk"], 0, "He lives alone and has no friends. He's lonely.", ("eenzaam.", "lonely.")),
      CH("De film is grappig. We ___ veel.", ["lachen", "praten", "kennen"], 0, "The movie is funny. We laugh a lot.", ("lachen.", "laugh.")),
      CH("We zien ___ elke week.", ["elkaar", "samen", "niet"], 0, "We see each other every week.", ("elkaar.", "each other."))]),
    say([("Ask how someone knows a friend.", "Hoe ken jij haar?"), ("Say you know each other from the club.", "We kennen elkaar van de club."), ("Invite a friend for coffee together.", "Zullen we samen koffie drinken?")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
