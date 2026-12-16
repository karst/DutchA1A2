"""Thema 7 · Reizen — lessons t7-01 … t7-13 (reference generator; edit the JSON directly afterwards).
The order of topics is inspired by the approach of TaalCompleet A1, thema 7. All texts, names, sentences,
dialogues, maps, timetables and exercises are written for this site (no book texts, names or exercise sentences copied).
Traffic facts (speed limits, red light, bike path) as in data/theorie.json (RVV 1990, Rijksoverheid — see Bronnen)."""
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
def T(t, opts, a, why_nl, why_en): return CH(f"Het is {t}. Hoe zeg je het?", opts, a, None, (why_nl, why_en))

# ---------------------------------------------------------------- 7.1
lessons["t7-01"] = dict(number="7.1", nl="Ik ga op reis", en="Ways to travel",
  goals=["Name ways to travel: de fiets, de bus, de tram, de trein …", "Say how you go: Ik ga met de fiets", "Use reizen and nemen: Ik neem de trein"],
  sections=[
    vocab([V("reizen · ik reis", "to travel · I travel", "REY-zuh · ik REYS"), V("de fiets", "the bike", "duh FEETS"), V("de bus", "the bus", "duh BUHS"),
           V("de tram", "the streetcar · the tram", "duh TREM"), V("de metro", "the subway · the metro", "duh MAY-troh"), V("de auto", "the car", "duh OW-toh"),
           V("de trein", "the train", "duh TREYN"), V("het station", "the (train) station", "ut stah-SHON"), V("de boot", "the boat", "duh BOHT"),
           V("het vliegtuig", "the airplane", "ut VLEEKH-towkh"), V("nemen · ik neem", "to take · I take", "NAY-muh · ik NAYM"), V("laat", "late", "LAAHT")]),
    text("Hoe gaan zij naar hun werk?", "How do they get to work?", [
      L("Maartje woont in Utrecht. Ze gaat elke dag met de fiets naar haar werk. Tien minuten. Lekker!", "Maartje lives in Utrecht. She bikes to work every day. Ten minutes. Lovely!"),
      L("Ilias woont in Almere en werkt in Amsterdam. Hij neemt de trein en daarna de metro.", "Ilias lives in Almere and works in Amsterdam. He takes the train and then the subway."),
      L("Wessel heeft een auto. Maar hij staat vaak in de file. Dan komt hij te laat.", "Wessel has a car. But he's often stuck in traffic. Then he's late."),
      L("Rosa woont op Texel. Ze neemt elke week de boot naar Den Helder.", "Rosa lives on Texel. Every week she takes the ferry to Den Helder."),
      L("En in de zomer? Dan reizen ze allemaal met het vliegtuig naar Spanje!", "And in the summer? Then they all fly to Spain!")],
      "de file = the traffic jam (more in 7.7). te laat = late (too late)."),
    info("Met de fiets", "How you travel", paragraphs=[
      "Dutch says met (with): met de fiets, met de bus, met de trein, met het vliegtuig. English says 'by bike', 'by bus'.",
      "nemen = to take: Ik neem de bus. Neem jij de trein? It's irregular: ik neem, hij neemt, wij nemen (one e — ne-men).",
      "Lopen = walking: Ik ga lopend or Ik loop.",
      "The Netherlands has more bikes than people. Bike paths (fietspaden) are everywhere — more in 7.3.",
      "de metro: Amsterdam and Rotterdam have one. The tram runs in Amsterdam, Rotterdam, Den Haag and Utrecht."],
      examples=[("Ik ga met de fiets naar de les.", "I bike to class."), ("Hij neemt de tram.", "He takes the tram."), ("Wij reizen met de trein.", "We travel by train.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Maartje fietst naar haar werk.", True, "Maartje bikes to work.", "Ja, tien minuten.", "Yes, ten minutes."),
      TF("Ilias neemt de bus.", False, "Ilias takes the bus.", "Nee, de trein en de metro.", "No, train and subway."),
      TF("Wessel komt soms te laat.", True, "Wessel is sometimes late.", "Ja, door de file.", "Yes, because of traffic."),
      TF("Rosa neemt de boot.", True, "Rosa takes the boat.", "Ja, naar Den Helder.", "Yes, to Den Helder."),
      TF("In de zomer gaan ze met de auto naar Spanje.", False, "In summer they drive to Spain.", "Nee, met het vliegtuig.", "No, they fly.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de fiets", "the bike"], ["de trein", "the train"], ["de tram", "the streetcar"], ["de metro", "the subway"],
      ["de boot", "the boat"], ["het vliegtuig", "the airplane"], ["de auto", "the car"], ["het station", "the station"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("De trein vertrekt van het …", ["station", "vliegtuig", "fiets"], 0, "The train leaves from the …", ("Treinen: op het station.", "Trains: the station.")),
      CH("Naar New York ga je met het …", ["vliegtuig", "tram", "fiets"], 0, "You go to New York by …", ("Over de oceaan: het vliegtuig.", "Over the ocean: by plane.")),
      CH("Wij ___ de bus naar de stad.", ["nemen", "reizen", "laat"], 0, "We take the bus downtown.", ("nemen = take.", "take.")),
      CH("Ik heb geen auto. Ik ga ___ de fiets.", ["met", "op", "in"], 0, "I don't have a car. I go by bike.", ("met de fiets.", "met = by.")),
      CH("De bus komt niet op tijd. Hij is te …", ["laat", "station", "reis"], 0, "The bus isn't on time. It's late.", ("te laat = late.", "late.")),
      CH("Een ___ heeft twee wielen en geen motor.", ["fiets", "auto", "boot"], 0, "A … has two wheels and no engine.", ("De fiets.", "The bike."))]),
    conj([("Ik ___ elke dag de trein.", "nemen", "neem", "I take the train every day.", "ik → neem", "ik → neem"),
          ("Zij ___ de metro.", "nemen", "neemt", "She takes the subway.", "zij → neem + t", "she → neemt"),
          ("Wij ___ met de boot.", "reizen", "reizen", "We travel by boat.", "wij → reizen", "wij → reizen"),
          ("Hij ___ veel voor zijn werk.", "reizen", "reist", "He travels a lot for his job.", "hij → reis + t (s blijft s)", "he → reist")]),
    order([(["ik", "ga", "met", "de", "fiets", "naar", "school"], "Ik ga met de fiets naar school.", "I bike to school."),
           (["neem", "jij", "de", "tram"], "Neem jij de tram?", "Are you taking the tram?")]),
    say([("Say how you go to work or class.", "Ik ga met de bus naar mijn werk."), ("Say you take the train.", "Ik neem de trein."),
         ("Ask a friend how they travel.", "Hoe reis jij?")]),
  ])

# ---------------------------------------------------------------- 7.2
lessons["t7-02"] = dict(number="7.2", nl="Hoe?", en="Questions with hoe: hoe laat, hoelang, hoe vaak …",
  goals=["Ask with hoe: Hoe ga je naar huis?", "Use hoe laat, hoelang, hoe vaak, hoe oud, hoe duur", "Know: hoelang (time) vs hoe lang (length)"],
  sections=[
    vocab([V("hoe", "how", "HOO"), V("hoe laat", "what time", "hoo LAAHT"), V("hoelang", "how long (time)", "hoo-LAHNG"), V("hoe vaak", "how often", "hoo VAAHK"),
           V("hoe oud", "how old", "hoo OWT"), V("hoe duur", "how expensive", "hoo DEWR"), V("de lengte", "the length · height (of a person)", "duh LENG-tuh"),
           V("vertrekken · het vertrekt", "to leave · it leaves", "vur-TREK-kuh · ut vur-TREKT")]),
    info("Vragen met hoe", "Questions with hoe", paragraphs=[
      "You know wie, wat, waar, hoeveel, wanneer, waarom and welk(e). hoe = how: Hoe ga je naar je werk? — Met de bus.",
      "hoe + another word makes a new question: hoe laat (what time), hoe vaak (how often), hoe oud (how old), hoe duur (how expensive), hoe warm (how warm).",
      "Watch the spelling: hoelang (one word) asks about TIME: Hoelang duurt de reis? — Twee uur. hoe lang (two words) asks about LENGTH: Hoe lang ben jij? — 1,75 meter.",
      "Height: Dutch people are among the tallest in the world, and say it in meters: 1,75 m ≈ 5 ft 9."],
      table=[["vraag · question", "antwoord · answer"], ["Hoe ga je naar de les?", "Met de tram."], ["Hoe laat vertrekt de bus?", "Om 8:20."], ["Hoelang duurt de film?", "Twee uur."],
             ["Hoe vaak sport je?", "Twee keer per week."], ["Hoe oud is je dochter?", "Zes jaar."], ["Hoe duur is het kaartje?", "Vier euro."]], tableNl=True),
    choice("Wat is een goed antwoord?", "Which answer fits?", [
      CH("Hoe ga je naar het strand?", ["met de fiets", "om drie uur", "elke week"], 0, "How are you going to the beach?", ("Hoe = op welke manier.", "How = in what way.")),
      CH("Hoe laat begint de les?", ["om 19:30", "met de bus", "twee keer"], 0, "What time does class start?", ("hoe laat → een tijd.", "a time.")),
      CH("Hoelang duurt de reis naar Parijs?", ["ongeveer drie uur", "om negen uur", "€ 80"], 0, "How long is the trip to Paris?", ("hoelang → hoeveel tijd.", "how much time.")),
      CH("Hoe vaak ga je naar de sportschool?", ["drie keer per week", "met de auto", "in de stad"], 0, "How often do you go to the gym?", ("hoe vaak → hoeveel keer.", "how many times.")),
      CH("Hoe oud is je opa?", ["82 jaar", "1,80 meter", "twee uur"], 0, "How old is your grandpa?", ("hoe oud → jaren.", "years.")),
      CH("Hoe duur is de jas?", ["€ 120", "twee weken", "op zaterdag"], 0, "How expensive is the coat?", ("hoe duur → een prijs.", "a price.")),
      CH("Hoe lang is je zoon?", ["1,40 meter", "acht jaar", "elke dag"], 0, "How tall is your son?", ("hoe lang → een lengte.", "a length."))]),
    choice("Welk vraagwoord?", "Which question word?", [
      CH("___ vertrekt de trein? — Om 10:14.", ["Hoe laat", "Hoe vaak", "Hoe oud"], 0, "What time does the train leave?", ("Een tijd: hoe laat.", "A time.")),
      CH("___ kinderen heb je? — Twee.", ["Hoeveel", "Hoe", "Hoelang"], 0, "How many children do you have?", ("Een aantal: hoeveel.", "A number.")),
      CH("___ woon je al in Nederland? — Drie jaar.", ["Hoelang", "Hoe laat", "Hoe duur"], 0, "How long have you lived in the Netherlands?", ("Tijd: hoelang.", "Time: hoelang.")),
      CH("___ ga je naar je werk? — Met de trein.", ["Hoe", "Waar", "Wie"], 0, "How do you get to work?", ("hoe.", "hoe.")),
      CH("___ bel je je moeder? — Elke zondag.", ["Hoe vaak", "Hoe laat", "Hoe lang"], 0, "How often do you call your mother?", ("hoe vaak.", "hoe vaak."))]),
    order([(["hoe", "laat", "vertrekt", "de", "bus"], "Hoe laat vertrekt de bus?", "What time does the bus leave?"),
           (["hoelang", "duurt", "de", "reis"], "Hoelang duurt de reis?", "How long does the trip take?"),
           (["hoe", "vaak", "neem", "jij", "de", "trein"], "Hoe vaak neem jij de trein?", "How often do you take the train?")]),
    say([("Ask what time the train leaves.", "Hoe laat vertrekt de trein?"), ("Ask how long the trip takes.", "Hoelang duurt de reis?"),
         ("Ask how someone goes home.", "Hoe ga je naar huis?")]),
  ])

# ---------------------------------------------------------------- 7.3
lessons["t7-03"] = dict(number="7.3", nl="Regels in het verkeer", en="Traffic rules",
  goals=["Understand traffic words: het verkeer, de weg, het fietspad, het stoplicht", "Read speed signs: 50 in town, 80 outside, 100–130 on the highway", "Use moeten and mogen with rules"],
  sections=[
    vocab([V("het verkeer", "the traffic", "ut vur-KAYR"), V("de regel · de regels", "the rule · the rules", "duh RAY-khul · duh RAY-khuls"),
           V("het bord · de borden", "the sign · the signs", "ut BORT · duh BOR-duh", "also: the plate"), V("de weg", "the road · the way", "duh VEKH"),
           V("de snelweg", "the highway · the freeway", "duh SNEL-vekh"), V("het fietspad", "the bike path", "ut FEETS-paht"), V("het stoplicht", "the traffic light", "ut STOP-likht"),
           V("het zebrapad", "the crosswalk", "ut ZAY-brah-paht"), V("rijden · ik rijd", "to drive · to ride · I drive", "REY-duh · ik REYT"),
           V("stoppen", "to stop", "STOP-puh"), V("de kilometer", "the kilometer", "duh kee-loh-MAY-tur"), V("Let op!", "Watch out!", "let OP")]),
    text("Op de weg", "On the road", [
      L("Victor woont pas een maand in Nederland. Hij leert de regels in het verkeer.", "Victor has only lived in the Netherlands for a month. He's learning the traffic rules."),
      L("In de stad mag je met de auto 50 kilometer per uur rijden.", "In town you may drive 50 kilometers an hour."),
      L("Buiten de stad is het meestal 80. Op de snelweg overdag vaak 100, 's avonds soms 130.", "Outside town it's usually 80. On the highway often 100 during the day, sometimes 130 in the evening."),
      L("Het stoplicht is rood? Dan moet je stoppen. Ook op de fiets!", "The light is red? Then you have to stop. On a bike too!"),
      L("Fietsers rijden op het fietspad. Auto's mogen daar niet rijden.", "Cyclists ride on the bike path. Cars may not drive there."),
      L("Bij een zebrapad: let op! Mensen die oversteken gaan voor.", "At a crosswalk: watch out! People crossing go first.")],
      "oversteken = to cross (the street). voorgaan = to go first."),
    info("Hoe snel mag je rijden?", "Speed limits for cars", paragraphs=[
      "Without other signs: in town (de bebouwde kom, the area after the town-name sign) 50 km/h · outside town 80 km/h · on the highway (de autosnelweg) 130 km/h. Signs can set other limits — on many highways it's 100 km/h during the day (6:00–19:00).",
      "km/h, not mph: 50 km/h ≈ 31 mph, 80 ≈ 50 mph, 100 ≈ 62 mph, 130 ≈ 81 mph.",
      "No right turn on red in the Netherlands (unlike most of the US): red means stop, also for bikes.",
      "Want to know more? The theory page (Theorie-examen) has all the rules."],
      examples=[("Je mag hier 50 kilometer per uur rijden.", "You may drive 50 km/h here."), ("Het stoplicht is rood. Je moet stoppen.", "The light is red. You have to stop."), ("Let op! Een fietser!", "Watch out! A cyclist!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("In de stad mag je met de auto 80 rijden.", False, "In town you may drive 80.", "Nee, 50 kilometer per uur.", "No, 50."),
      TF("Op de snelweg is het overdag vaak 100.", True, "On the highway it's often 100 during the day.", "Ja.", "Yes."),
      TF("Bij rood mag een fiets doorrijden.", False, "At red a bike may keep going.", "Nee, ook fietsers moeten stoppen.", "No, cyclists must stop too."),
      TF("Auto's mogen op het fietspad rijden.", False, "Cars may drive on the bike path.", "Nee.", "No."),
      TF("Bij een zebrapad gaan voetgangers voor.", True, "At a crosswalk pedestrians go first.", "Ja.", "Yes.")]),
    match("Zoek bij elkaar", "Find the pairs", [["het verkeer", "the traffic"], ["de snelweg", "the highway"], ["het fietspad", "the bike path"], ["het stoplicht", "the traffic light"],
      ["het zebrapad", "the crosswalk"], ["het bord", "the sign"], ["rijden", "to drive"], ["Let op!", "Watch out!"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Om 8:00 is het druk in het …", ["verkeer", "zebrapad", "bord"], 0, "At 8:00 traffic is busy.", ("druk in het verkeer.", "busy traffic.")),
      CH("Op dat ___ staat: 30.", ["bord", "fietspad", "stoplicht"], 0, "That sign says 30.", ("Een bord met een getal.", "A sign.")),
      CH("Het licht is oranje. Je moet …", ["stoppen", "rijden", "letten"], 0, "The light is yellow. You have to stop.", ("Oranje = stoppen als het kan.", "Yellow: stop if you can.")),
      CH("Amsterdam – Utrecht is ongeveer 40 …", ["kilometer", "regels", "borden"], 0, "Amsterdam–Utrecht is about 40 kilometers.", ("kilometer.", "kilometers.")),
      CH("In Nederland ___ je rechts.", ["rijdt", "stopt", "let"], 0, "In the Netherlands you drive on the right.", ("rijden.", "drive.")),
      CH("Een school! ___ kinderen.", ["Let op:", "Stop:", "Rijd:"], 0, "A school! Watch out: children.", ("Let op = watch out.", "Watch out."))]),
    conj([("Ik ___ elke dag naar Rotterdam.", "rijden", "rijd", "I drive to Rotterdam every day.", "ik → rijd (met d!)", "ik → rijd (with d!)"),
          ("De tram ___ naar het centrum.", "rijden", "rijdt", "The tram goes to the center.", "hij → rijd + t = rijdt", "it → rijdt"),
          ("Bij rood ___ wij.", "stoppen", "stoppen", "At red we stop.", "wij → stoppen", "wij → stoppen")]),
    say([("Warn someone: watch out!", "Let op!"), ("Say you have to stop at red.", "Bij rood moet je stoppen."),
         ("Say you may drive 50 here.", "Je mag hier vijftig kilometer per uur rijden.")]),
  ])

# ---------------------------------------------------------------- 7.4
lessons["t7-04"] = dict(number="7.4", nl="Ik kan, wij kunnen – ik mag, wij mogen", en="kunnen (can) and mogen (may)",
  goals=["Use every form of kunnen: ik kan, jij kan/kunt, wij kunnen", "Use every form of mogen: ik mag, wij mogen", "Know the difference: kunnen = able, mogen = allowed"],
  sections=[
    vocab([V("kunnen · ik kan", "can · to be able to · I can", "KUHN-nuh · ik KAHN"), V("mogen · ik mag", "may · to be allowed to · I may", "MOH-khuh · ik MAHKH"),
           V("fietsen", "to cycle · to ride a bike", "FEET-suh"), V("zwemmen", "to swim", "ZVEM-muh")]),
    info("kunnen en mogen", "The verbs kunnen and mogen", tableNl=True, table=[["", "kunnen", "mogen"], ["ik", "kan", "mag"], ["jij · je", "kan / kunt", "mag"], ["vraag", "kun jij? / kan jij?", "mag jij?"],
        ["u", "kunt (kan)", "mag"], ["hij · zij · het", "kan", "mag"], ["wij · jullie · zij", "kunnen", "mogen"]], paragraphs=[
      "You know zijn, hebben, komen, gaan and willen. kunnen and mogen are irregular too.",
      "kunnen = can, to be able to: Ik kan zwemmen. Kun jij fietsen?",
      "mogen = may, to be allowed to: Je mag hier niet parkeren. Mag ik iets vragen?",
      "hij kan, hij mag: no t! jij: kan and kunt are both correct; in a question Kun jij …? or Kan jij …?",
      "A second verb goes to the end: Ik kan morgen niet komen. Wij mogen hier niet fietsen."],
      examples=[("Ik kan goed koken.", "I can cook well."), ("Mag ik hier zitten?", "May I sit here?"), ("Kinderen mogen niet autorijden.", "Children aren't allowed to drive.")]),
    choice("Kunnen of mogen?", "Able or allowed?", [
      CH("Mijn dochter is twee. Ze ___ nog niet lezen.", ["kan", "mag"], 0, "My daughter is two. She can't read yet.", ("Ze is niet in staat: kunnen.", "Not able: kunnen.")),
      CH("Hier staat een bord: je ___ hier niet parkeren.", ["kan", "mag"], 1, "There's a sign: you may not park here.", ("Een regel: mogen.", "A rule: mogen.")),
      CH("___ ik het raam open doen? Het is warm.", ["Kan", "Mag"], 1, "May I open the window? It's warm.", ("Toestemming vragen: mag ik.", "Asking permission: mag.")),
      CH("Hij ___ heel goed zwemmen.", ["kan", "mag"], 0, "He can swim very well.", ("Een vaardigheid: kunnen.", "A skill: kunnen.")),
      CH("In de bibliotheek ___ je niet hard praten.", ["kunt", "mag"], 1, "In the library you may not talk loudly.", ("Een regel: mogen.", "A rule.")),
      CH("Ik heb mijn bril niet. Ik ___ het bord niet lezen.", ["kan", "mag"], 0, "I don't have my glasses. I can't read the sign.", ("Niet in staat: kunnen.", "Not able."))]),
    choice("Is de zin goed of fout?", "Is the sentence right or wrong?", [
      CH("Hij kunt goed zingen.", GF, 1, "He can sing well.", ("Fout: hij kan.", "Wrong: hij kan.")), CH("Wij mogen vandaag eerder weg.", GF, 0, "We may leave earlier today.", ("Goed.", "Right.")),
      CH("Mag jij morgen komen?", GF, 0, "Are you allowed to come tomorrow?", ("Goed.", "Right.")), CH("Jullie kan hier wachten.", GF, 1, "You can wait here.", ("Fout: jullie kunnen.", "Wrong: jullie kunnen.")),
      CH("U kunt hier betalen.", GF, 0, "You can pay here.", ("Goed: u kunt.", "Right.")), CH("Zij magt niet roken.", GF, 1, "She may not smoke.", ("Fout: zij mag.", "Wrong: zij mag."))]),
    conj([("___ jij al fietsen?", "kunnen", "Kun", "Can you ride a bike yet?", "Vraag: kun jij (of kan jij).", "kun jij?"),
          ("Ik ___ morgen niet komen.", "kunnen", "kan", "I can't come tomorrow.", "ik → kan", "ik → kan"),
          ("De kinderen ___ buiten spelen.", "mogen", "mogen", "The children may play outside.", "zij → mogen", "they → mogen"),
          ("___ ik even je pen gebruiken?", "mogen", "Mag", "May I use your pen?", "ik → mag", "ik → mag"),
          ("Mijn broer ___ goed koken.", "kunnen", "kan", "My brother can cook well.", "hij → kan (geen t)", "he → kan (no t)"),
          ("Wij ___ hier niet fietsen.", "mogen", "mogen", "We may not cycle here.", "wij → mogen", "wij → mogen")]),
    order([(["ik", "kan", "goed", "zwemmen"], "Ik kan goed zwemmen.", "I can swim well."), (["mag", "ik", "hier", "zitten"], "Mag ik hier zitten?", "May I sit here?"),
           (["je", "mag", "hier", "niet", "parkeren"], "Je mag hier niet parkeren.", "You may not park here.")]),
    say([("Ask if you may sit here.", "Mag ik hier zitten?"), ("Say what you can do well.", "Ik kan goed koken."), ("Ask a friend if they can ride a bike.", "Kun jij fietsen?")]),
  ])

# ---------------------------------------------------------------- 7.5
lessons["t7-05"] = dict(number="7.5", nl="De kaart van Nederland", en="The map of the Netherlands",
  goals=["Name the directions: het noorden, het oosten, het zuiden, het westen, het midden", "Know the twelve provinces and some capitals", "Say where a place is: Groningen ligt in het noorden"],
  sections=[
    vocab([V("de kaart", "the map", "duh KAAHRT"), V("het land", "the country", "ut LAHNT"), V("de provincie · de provincies", "the province · the provinces", "duh proh-VIN-see · duh proh-VIN-sees"),
           V("de hoofdstad", "the capital", "duh HOHFT-staht"), V("het noorden", "the north", "ut NOHR-duh"), V("het oosten", "the east", "ut OHS-tuh"),
           V("het zuiden", "the south", "ut ZOW-duh"), V("het westen", "the west", "ut VES-tuh"), V("het midden", "the middle · the center", "ut MID-duh"),
           V("het eiland · de eilanden", "the island · the islands", "ut EY-lahnt · duh EY-lahn-duh"), V("liggen · het ligt", "to lie · to be located · it is", "LIKH-khuh · ut LIKHT"),
           V("belangrijk", "important", "buh-LAHNG-reyk"), V("naartoe", "to (there)", "naahr-TOO")]),
    text("Rosa laat de kaart zien", "Rosa shows the map", [
      L("Rosa's vriendin Kim komt uit Ohio. Ze is twee weken in Nederland. Rosa pakt een kaart.", "Rosa's friend Kim is from Ohio. She's in the Netherlands for two weeks. Rosa gets a map."),
      L("Kijk, Kim. Ik woon hier, op Texel. Dat is een eiland in het noorden.", "Look, Kim. I live here, on Texel. That's an island in the north.", "Rosa"),
      L("En waar is Amsterdam? Dat is toch de hoofdstad?", "And where's Amsterdam? That's the capital, right?", "Kim"),
      L("Ja. Amsterdam ligt in Noord-Holland, in het westen. Maar de regering zit in Den Haag.", "Yes. Amsterdam is in North Holland, in the west. But the government is in The Hague.", "Rosa"),
      L("Is Nederland groot?", "Is the Netherlands big?", "Kim"),
      L("Nee hoor! Met de trein ben je in drie uur van Groningen in Maastricht. Dat is helemaal in het zuiden.", "Not at all! By train you get from Groningen to Maastricht in three hours. That's all the way in the south.", "Rosa"),
      L("En dit stuk in het midden, Flevoland?", "And this part in the middle, Flevoland?", "Kim"),
      L("Dat was vroeger water! Nu wonen daar mensen. Het is de jongste provincie.", "That used to be water! Now people live there. It's the youngest province.", "Rosa")],
      "toch = right? (asking to confirm). De jongste = the youngest."),
    info("De twaalf provincies", "The twelve provinces and their capitals", tableNl=True, table=[["provincie", "hoofdstad", "waar?"],
        ["Groningen", "Groningen", "noorden"], ["Friesland", "Leeuwarden", "noorden"], ["Drenthe", "Assen", "noorden"], ["Overijssel", "Zwolle", "oosten"],
        ["Gelderland", "Arnhem", "oosten"], ["Flevoland", "Lelystad", "midden"], ["Utrecht", "Utrecht", "midden"], ["Noord-Holland", "Haarlem", "westen"],
        ["Zuid-Holland", "Den Haag", "westen"], ["Zeeland", "Middelburg", "zuiden"], ["Noord-Brabant", "'s-Hertogenbosch", "zuiden"], ["Limburg", "Maastricht", "zuiden"]], paragraphs=[
      "A province is a bit like a US state, but much smaller and with less power. The whole country is about the size of Maryland and Delaware together.",
      "in het noorden = in the north. Groningen ligt in het noorden. Cities and countries 'lie': liggen.",
      "Five Wadden Islands have villages: Texel, Vlieland, Terschelling, Ameland and Schiermonnikoog. Texel is the biggest.",
      "'s-Hertogenbosch is usually called Den Bosch."]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Kim komt uit Amerika.", True, "Kim is from America.", "Ja, uit Ohio.", "Yes, from Ohio."),
      TF("Texel ligt in het zuiden.", False, "Texel is in the south.", "Nee, in het noorden.", "No, in the north."),
      TF("Amsterdam ligt in Noord-Holland.", True, "Amsterdam is in North Holland.", "Ja, in het westen.", "Yes, in the west."),
      TF("Van Groningen naar Maastricht is tien uur met de trein.", False, "Groningen to Maastricht is ten hours by train.", "Nee, ongeveer drie uur.", "No, about three."),
      TF("Flevoland was vroeger water.", True, "Flevoland used to be water.", "Ja, het is de jongste provincie.", "Yes, the youngest province.")]),
    choice("Kies het goede antwoord", "Choose the right answer", [
      CH("Wat is Texel?", ["een eiland", "een provincie", "een hoofdstad"], 0, "What is Texel?", ("Texel is een Waddeneiland.", "An island.")),
      CH("Wat is Limburg?", ["een provincie", "een eiland", "een land"], 0, "What is Limburg?", ("Limburg is een provincie.", "A province.")),
      CH("Wat is de hoofdstad van Friesland?", ["Leeuwarden", "Assen", "Zwolle"], 0, None, ("Leeuwarden.", "Leeuwarden.")),
      CH("Waar ligt Zeeland?", ["in het zuiden", "in het noorden", "in het oosten"], 0, "Where is Zeeland?", ("In het zuidwesten, aan de zee.", "In the southwest.")),
      CH("Wat is België?", ["een land", "een provincie", "een eiland"], 0, "What is Belgium?", ("België is een land.", "A country.")),
      CH("Waar ligt Gelderland?", ["in het oosten", "in het westen", "op een eiland"], 0, "Where is Gelderland?", ("In het oosten.", "In the east."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik weet de weg niet. Ik kijk op de …", ["kaart", "provincie", "hoofdstad"], 0, "I don't know the way. I look at the map.", ("de kaart = the map.", "map.")),
      CH("Je hebt een afspraak? Dan is op tijd komen …", ["belangrijk", "eiland", "midden"], 0, "You have an appointment? Then being on time is important.", ("belangrijk = important.", "important.")),
      CH("Ga je naar Texel? Hoe ga je …? — Met de boot.", ["naartoe", "midden", "land"], 0, "Are you going to Texel? How are you getting there?", ("Hoe ga je naartoe = how do you get there.", "how do you get there.")),
      CH("De zon komt op in het …", ["oosten", "westen", "midden"], 0, "The sun rises in the …", ("oosten = east.", "east.")),
      CH("Utrecht ligt in het ___ van Nederland.", ["midden", "eiland", "land"], 0, "Utrecht is in the middle of the Netherlands.", ("het midden.", "the middle."))]),
    say([("Say where you live in the Netherlands.", "Ik woon in het midden van Nederland."), ("Say the capital is Amsterdam.", "De hoofdstad is Amsterdam."),
         ("Say Groningen is in the north.", "Groningen ligt in het noorden.")]),
  ])

# ---------------------------------------------------------------- 7.6
lessons["t7-06"] = dict(number="7.6", nl="Op de doos, achter de doos, in de doos", en="Prepositions of place",
  goals=["Say where something is: op, onder, in, naast, voor, achter, tussen", "Use boven, aan, over, uit and tegenover", "Answer: Waar is de kat?"],
  sections=[
    vocab([V("op", "on", "OP"), V("onder", "under", "ON-dur"), V("in", "in", "IN"), V("naast", "next to", "NAAHST"), V("voor", "in front of", "VOHR"),
           V("achter", "behind", "AKH-tur"), V("tussen", "between", "TUHS-suh"), V("boven", "above", "BOH-vuh"), V("aan", "on (hanging) · at", "AAHN"),
           V("over", "over · across", "OH-vur"), V("uit", "out of", "OWT"), V("tegenover", "across from · opposite", "TAY-khun-oh-vur"),
           V("de plaats", "the place", "duh PLAAHTS"), V("springen", "to jump", "SPRING-uh")]),
    text("Waar is Poes?", "Where is Poes?", [
      L("Hidde zoekt zijn kat Poes. 'Poes! Waar ben je?'", "Hidde is looking for his cat Poes. 'Poes! Where are you?'"),
      L("Hij kijkt onder het bed. Niets. Achter de bank. Ook niets.", "He looks under the bed. Nothing. Behind the couch. Nothing either."),
      L("Op de kast staan alleen boeken. In de keuken zit Poes ook niet.", "On the shelf there are only books. Poes isn't in the kitchen either."),
      L("Dan hoort hij iets. In de doos tussen de stoel en de tafel!", "Then he hears something. In the box between the chair and the table!"),
      L("Poes springt uit de doos, over de stoel en gaat naast Hidde zitten.", "Poes jumps out of the box, over the chair and sits down next to Hidde."),
      L("Boven de tafel hangt de lamp. Aan de muur hangt een foto van … Poes.", "Above the table hangs the lamp. On the wall hangs a photo of … Poes.")]),
    info("Waar is het?", "Where is it?", paragraphs=[
      "op = on top of · onder = under · in = in · naast = next to · voor = in front of · achter = behind · tussen = between (two things).",
      "boven = above (not touching): De lamp hangt boven de tafel. aan = hanging on: De foto hangt aan de muur.",
      "over = across, over (moving): De kat springt over de stoel. uit = out of: De kat springt uit de doos.",
      "tegenover = across from: De bakker is tegenover de bank.",
      "Dutch often uses staan, liggen, zitten or hangen instead of 'is' (3.12): Het boek ligt op tafel. De lamp hangt boven de tafel."],
      examples=[("De kat zit onder de tafel.", "The cat is under the table."), ("De bank is tegenover het station.", "The bank is across from the station."), ("De klok hangt aan de muur.", "The clock is on the wall.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("Mijn telefoon ligt ___ tafel. Ik zie hem bovenop.", ["op", "onder", "uit"], 0, "My phone is on the table.", ("op = bovenop.", "on top.")),
      CH("De schoenen staan ___ het bed. Je ziet ze niet goed.", ["onder", "boven", "over"], 0, "The shoes are under the bed.", ("onder.", "under.")),
      CH("Ik zit ___ mijn twee zussen.", ["tussen", "naast", "uit"], 0, "I'm sitting between my two sisters.", ("tussen = between twee mensen.", "between.")),
      CH("De lamp hangt ___ de bank.", ["boven", "onder", "in"], 0, "The lamp hangs above the couch.", ("boven = above.", "above.")),
      CH("De apotheek is ___ de supermarkt: aan de andere kant van de straat.", ["tegenover", "in", "onder"], 0, "The pharmacy is across from the supermarket.", ("tegenover = across from.", "across.")),
      CH("De hond springt ___ het water.", ["uit", "onder", "tussen"], 0, "The dog jumps out of the water.", ("uit = out of.", "out of.")),
      CH("De kalender hangt ___ de muur.", ["aan", "op", "tussen"], 0, "The calendar hangs on the wall.", ("hangen aan de muur.", "aan.")),
      CH("Het vliegtuig vliegt ___ de stad.", ["over", "in", "aan"], 0, "The plane flies over the city.", ("over = across, over.", "over."))]),
    match("Het tegenovergestelde", "Opposites", [["op", "onder"], ["voor", "achter"], ["in", "uit"], ["boven", "onder"], ["dichtbij", "ver"]], "Tap a word, then its opposite."),
    order([(["de", "kat", "zit", "onder", "de", "tafel"], "De kat zit onder de tafel.", "The cat is under the table."),
           (["de", "foto", "hangt", "aan", "de", "muur"], "De foto hangt aan de muur.", "The photo is on the wall."),
           (["ik", "woon", "naast", "de", "bakker"], "Ik woon naast de bakker.", "I live next to the bakery.")]),
    say([("Say your phone is on the table.", "Mijn telefoon ligt op tafel."), ("Ask where the cat is.", "Waar is de kat?"),
         ("Say you live across from a park.", "Ik woon tegenover een park.")]),
  ])

# ---------------------------------------------------------------- 7.7
lessons["t7-07"] = dict(number="7.7", nl="In de file", en="Stuck in traffic",
  goals=["Say you're late: Ik sta in de file. Ik ben te laat.", "Ask someone to pass a message on: Wil je het doorgeven?", "Use dus, alvast and tot straks"],
  sections=[
    vocab([V("de file", "the traffic jam", "duh FEE-luh"), V("onderweg", "on the way", "on-dur-VEKH"), V("de collega", "the colleague · coworker", "duh kol-LAY-khah"),
           V("te laat", "late (too late)", "tuh LAAHT"), V("de plek", "the spot · the place", "duh PLEK"), V("doorgeven", "to pass on (a message)", "DOHR-khay-vuh"),
           V("alvast", "already · in the meantime", "ahl-VAHST"), V("dus", "so (therefore)", "DUHS"), V("snappen · ik snap", "to get it · to understand", "SNAHP-puh · ik SNAHP"),
           V("denken · ik denk", "to think · I think", "DEN-kuh · ik DENK"), V("Tot straks!", "See you later (today)!", "tot STRAHKS"), V("prima", "fine · great", "PREE-mah")]),
    text("Olivia komt later", "Olivia will be late", [
      L("Het is vrijdagavond. Olivia rijdt naar het verjaardagsfeest van haar collega Gijs. Maar ze staat in de file bij Utrecht.", "It's Friday evening. Olivia is driving to her coworker Gijs's birthday party. But she's stuck in traffic near Utrecht."),
      L("Hoi Gijs! Ik ben onderweg, maar ik sta stil. Er is een ongeluk op de snelweg.", "Hi Gijs! I'm on the way, but I'm not moving. There's been an accident on the highway.", "Olivia"),
      L("Vervelend! Hoe laat ben je er, denk je?", "How annoying! What time will you be here, do you think?", "Gijs"),
      L("Ik denk om half negen. Dus een uur later. Begin maar alvast met eten!", "Around half past eight, I think. So an hour later. Go ahead and start eating!", "Olivia"),
      L("Prima, ik geef het door aan de anderen. Er is genoeg taart. Rij voorzichtig!", "Fine, I'll pass it on to the others. There's plenty of cake. Drive carefully!", "Gijs"),
      L("Doe ik. Tot straks!", "Will do. See you later!", "Olivia")],
      "stilstaan = to stand still. het ongeluk = the accident. voorzichtig = careful."),
    info("Ik sta in de file", "Being late", paragraphs=[
      "In traffic you 'stand': Ik sta in de file (I'm stuck in traffic). Dutch highways have numbers like A2, A12.",
      "te laat = late: Ik ben te laat. Op tijd = on time. Being on time matters a lot in the Netherlands — call or text if you'll be late.",
      "doorgeven splits: Ik geef het door. Wil je het doorgeven?",
      "dus = so: Ik ben ziek, dus ik kom niet. alvast = already, ahead of time: Begin maar alvast! (Go ahead and start!)",
      "Tot straks = see you later (the same day). Tot morgen = see you tomorrow. Snap je het? = Do you get it?"],
      examples=[("Sorry, ik ben te laat. Ik stond in de file.", "Sorry I'm late. I was stuck in traffic."), ("Begin maar alvast.", "Go ahead and start."), ("Ik snap het niet.", "I don't get it.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Olivia gaat naar haar werk.", False, "Olivia is going to work.", "Nee, naar een verjaardagsfeest.", "No, to a birthday party."),
      TF("Er is een ongeluk op de snelweg.", True, "There's an accident on the highway.", "Ja, daarom staat ze stil.", "Yes, that's why she's stuck."),
      TF("Olivia is een half uur te laat.", False, "Olivia is half an hour late.", "Nee, een uur.", "No, an hour."),
      TF("Gijs geeft het door aan de anderen.", True, "Gijs passes it on to the others.", "Ja.", "Yes."),
      TF("De anderen moeten wachten met eten.", False, "The others have to wait to eat.", "Nee, ze mogen alvast beginnen.", "No, they may start.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik bel je als ik ___ ben. Ik ben dan in de trein.", ["onderweg", "alvast", "prima"], 0, "I'll call you when I'm on the way.", ("onderweg = on the way.", "on the way.")),
      CH("Er zijn veel auto's op de snelweg. Er is een …", ["file", "plek", "collega"], 0, "There are lots of cars on the highway. There's a traffic jam.", ("de file.", "traffic jam.")),
      CH("Het regent, ___ ik neem een paraplu mee.", ["dus", "alvast", "prima"], 0, "It's raining, so I'm taking an umbrella.", ("dus = so.", "so.")),
      CH("De les begint om 9:00. Het is 9:20. Ik ben …", ["te laat", "prima", "onderweg"], 0, "Class starts at 9:00. It's 9:20. I'm late.", ("te laat.", "late.")),
      CH("Ik werk in een team met vijf …", ["collega's", "files", "plekken"], 0, "I work in a team with five coworkers.", ("collega's.", "coworkers.")),
      CH("Is deze ___ vrij? — Ja, ga zitten.", ["plek", "file", "collega"], 0, "Is this seat free?", ("de plek = the spot.", "spot.")),
      CH("Zullen we om acht uur eten? — …!", ["Prima", "Dus", "Alvast"], 0, "Shall we eat at eight? — Fine!", ("prima = fine.", "fine."))]),
    order([(["ik", "sta", "in", "de", "file"], "Ik sta in de file.", "I'm stuck in traffic."), (["wil", "je", "het", "doorgeven"], "Wil je het doorgeven?", "Could you pass it on?"),
           (["ik", "ben", "ziek", "dus", "ik", "kom", "niet"], "Ik ben ziek, dus ik kom niet.", "I'm sick, so I'm not coming.")]),
    say([("Say you're stuck in traffic.", "Ik sta in de file."), ("Say you're half an hour late.", "Ik ben een half uur te laat."), ("Say see you later.", "Tot straks!")]),
  ])

# ---------------------------------------------------------------- 7.8
lessons["t7-08"] = dict(number="7.8", nl="Waar is het station?", en="Asking the way",
  goals=["Ask the way: Weet u de weg naar het station?", "Understand directions: rechtdoor, linksaf, rechtsaf, oversteken", "Say if it's far: Het is dichtbij / ver"],
  sections=[
    vocab([V("de weg", "the way · the road", "duh VEKH"), V("rechtdoor", "straight ahead", "rekht-DOHR"), V("linksaf", "(turn) left", "links-AHF"), V("rechtsaf", "(turn) right", "rekhts-AHF"),
           V("links · rechts", "left · right", "LINKS · REKHTS"), V("oversteken", "to cross (the street)", "OH-vur-stay-kuh"), V("het kruispunt", "the intersection", "ut KROWS-puhnt"),
           V("eerst", "first", "AYRST"), V("bij", "at · by · near", "BEY"), V("ver", "far", "VER"), V("dichtbij", "close by · near", "dikht-BEY")]),
    text("Wessel zoekt het museum", "Wessel looks for the museum", [
      L("Wessel is in Leiden. Hij zoekt het museum. Hij vraagt de weg aan een vrouw.", "Wessel is in Leiden. He's looking for the museum. He asks a woman for directions."),
      L("Pardon, weet u de weg naar het museum?", "Excuse me, do you know the way to the museum?", "Wessel"),
      L("Ja hoor. U gaat hier rechtdoor tot de brug. Daar gaat u linksaf.", "Sure. Go straight ahead here to the bridge. There you turn left.", "de vrouw"),
      L("Bij het tweede kruispunt moet u oversteken. Het museum is aan de rechterkant.", "At the second intersection you need to cross. The museum is on the right-hand side.", "de vrouw"),
      L("Is het ver?", "Is it far?", "Wessel"), L("Nee, het is dichtbij. Vijf minuten lopen.", "No, it's close. Five minutes' walk.", "de vrouw"),
      L("Dank u wel!", "Thank you!", "Wessel"), L("Graag gedaan. Veel plezier!", "You're welcome. Have fun!", "de vrouw")]),
    info("Rechtdoor, linksaf, rechtsaf", "Giving directions", paragraphs=[
      "rechtdoor = straight ahead. linksaf = turn left. rechtsaf = turn right. links / rechts = on the left / right: De bakker is links.",
      "eerst … daarna … = first … then …: Eerst rechtdoor, daarna rechtsaf.",
      "Asking politely: Pardon, weet u de weg naar …? or Waar is …, alstublieft?",
      "oversteken splits: U steekt de straat over. Bij het kruispunt = at the intersection. de eerste / tweede / derde straat (3.9).",
      "dichtbij = close; ver = far. Distances are in meters and kilometers: 500 meter ≈ a third of a mile."],
      examples=[("Weet u de weg naar het station?", "Do you know the way to the station?"), ("Ga hier rechtsaf.", "Turn right here."), ("Het is niet ver.", "It isn't far.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Wessel vraagt de weg aan een man.", False, "Wessel asks a man for directions.", "Nee, aan een vrouw.", "No, a woman."),
      TF("Eerst moet hij rechtdoor gaan.", True, "First he has to go straight ahead.", "Ja, tot de brug.", "Yes, to the bridge."),
      TF("Bij de brug gaat hij rechtsaf.", False, "At the bridge he turns right.", "Nee, linksaf.", "No, left."),
      TF("Het museum is aan de linkerkant.", False, "The museum is on the left.", "Nee, aan de rechterkant.", "No, on the right."),
      TF("Het museum is dichtbij.", True, "The museum is close by.", "Ja, vijf minuten lopen.", "Yes, five minutes.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("De straat is druk. Kijk goed voor je …", ["oversteekt", "linksaf", "dichtbij"], 0, "The street is busy. Look carefully before you cross.", ("oversteken.", "cross.")),
      CH("Bij het ___ staan vier stoplichten.", ["kruispunt", "rechtdoor", "eerst"], 0, "There are four traffic lights at the intersection.", ("het kruispunt.", "intersection.")),
      CH("Amerika is heel ___ van Nederland.", ["ver", "dichtbij", "rechtdoor"], 0, "America is very far from the Netherlands.", ("ver = far.", "far.")),
      CH("De supermarkt is ___, op de hoek van mijn straat.", ["dichtbij", "ver", "linksaf"], 0, "The supermarket is close, on my street corner.", ("dichtbij = close.", "close.")),
      CH("___ ga ik boodschappen doen, daarna koken.", ["Eerst", "Bij", "Ver"], 0, "First I go grocery shopping, then cook.", ("eerst = first.", "first.")),
      CH("Ik woon ___ het park.", ["bij", "eerst", "rechtsaf"], 0, "I live near the park.", ("bij = near.", "near."))]),
    listen("Waar moet je heen?", "Which way?", [("Ga hier linksaf.", ["left", "right", "straight ahead"], 0), ("U gaat rechtdoor.", ["left", "right", "straight ahead"], 2),
      ("Neem de tweede straat rechtsaf.", ["left", "right", "straight ahead"], 1), ("Bij het stoplicht gaat u linksaf.", ["left", "right", "straight ahead"], 0)]),
    order([(["weet", "u", "de", "weg", "naar", "het", "station"], "Weet u de weg naar het station?", "Do you know the way to the station?"),
           (["ga", "bij", "het", "kruispunt", "rechtsaf"], "Ga bij het kruispunt rechtsaf.", "Turn right at the intersection."),
           (["is", "het", "ver"], "Is het ver?", "Is it far?")]),
    say([("Ask the way to the station politely.", "Pardon, weet u de weg naar het station?"), ("Say: go straight ahead and then left.", "Ga rechtdoor en dan linksaf."),
         ("Ask if it's far.", "Is het ver?")]),
  ])

# ---------------------------------------------------------------- 7.9
lessons["t7-09"] = dict(number="7.9", nl="Woorden opzoeken", en="Looking up words",
  goals=["Find the dictionary form: werkt → werken, bussen → bus", "Use the alphabet to look things up", "Choose the right meaning: één woord, meer betekenissen"],
  sections=[
    vocab([V("opzoeken", "to look up", "OP-zoo-kuh"), V("het woordenboek", "the dictionary", "ut VOHR-duh-book"), V("het alfabet", "the alphabet", "ut AHL-fah-bet"),
           V("de betekenis", "the meaning", "duh buh-TAY-kuh-nis"), V("het werkwoord", "the verb", "ut VERK-vohrt"), V("de vorm", "the form", "duh VORM"),
           V("kort · kortste", "short · shortest", "KORT · KORT-stuh"), V("heel · hele", "whole · entire", "HAYL · HAY-luh")]),
    info("Hoe zoek je een woord op?", "How to look up a word", paragraphs=[
      "Don't know a word? Look it up (opzoeken) in a dictionary or online. Words are in alphabetical order (het alfabet, Thema 1).",
      "Verbs are listed as the whole verb (the infinitive, with -en): Zij fietst → look up fietsen. Ik ga → gaan. Hij heeft → hebben.",
      "Other words are listed in their shortest form: the singular, without -e or -je: de treinen → trein, een rode jas → rood, het kopje → kop.",
      "Many words have more than one meaning. Read the whole sentence and pick the meaning that fits.",
      "Our own Woordenboek (in the menu) works the same way — and you can listen to every word."],
      table=[["je leest · you read", "je zoekt · you look up"], ["Hij fietst naar huis.", "fietsen"], ["Wij kochten brood.", "kopen"], ["De bussen zijn vol.", "bus"],
             ["Ik heb rode schoenen.", "rood · schoen"], ["Mag ik een glaasje water?", "glas"]], tableNl=True),
    choice("Welk woord zoek je op?", "Which word do you look up?", [
      CH("Sven leest de krant.", ["lezen", "leest", "lees"], 0, "Sven reads the paper.", ("Werkwoord: het hele werkwoord, lezen.", "Verb: the infinitive.")),
      CH("De treinen zijn te laat.", ["trein", "treinen", "treintje"], 0, "The trains are late.", ("Kortste vorm: trein.", "Shortest form.")),
      CH("Ik heb een groene fiets.", ["groen", "groene", "groener"], 0, "I have a green bike.", ("Zonder -e: groen.", "Without -e.")),
      CH("Wij wonen in een huisje.", ["huis", "huisje", "huizen"], 0, "We live in a little house.", ("Zonder -je: huis.", "Without -je.")),
      CH("Hij neemt de bus.", ["nemen", "neemt", "neem"], 0, "He takes the bus.", ("Werkwoord: nemen.", "Infinitive.")),
      CH("De kinderen spelen buiten.", ["kind", "kinderen", "kindje"], 0, "The children play outside.", ("Enkelvoud: kind.", "Singular.")),
      CH("Zij draagt mooie laarzen.", ["laars", "laarzen", "laarsje"], 0, "She's wearing nice boots.", ("Enkelvoud: laars (z wordt s).", "Singular: laars."))]),
    choice("Welke betekenis past?", "Which meaning fits?", [
      CH("Ik zit op de bank en kijk tv.", ["couch", "bank (money)"], 0, None, ("Thuis, tv kijken: de bank = couch.", "At home: couch.")),
      CH("Ik haal geld bij de bank.", ["couch", "bank (money)"], 1, None, ("Geld: de bank.", "Money: bank.")),
      CH("Ik zet het bord op tafel.", ["plate", "sign"], 0, None, ("Op tafel: een bord om van te eten.", "On the table: a plate.")),
      CH("Op het bord staat: 50.", ["plate", "sign"], 1, None, ("Een verkeersbord.", "A traffic sign.")),
      CH("Hij draagt een zwart pak.", ["suit", "carton"], 0, None, ("Kleding: een pak.", "Clothing: suit.")),
      CH("Ik koop een pak melk.", ["suit", "carton"], 1, None, ("Melk: een pak = carton.", "Milk: carton.")),
      CH("De film duurt lang.", ["long (time)", "tall"], 0, None, ("Tijd: lang = a long time.", "Time.")),
      CH("Mijn broer is lang: 1,95 meter.", ["long (time)", "tall"], 1, None, ("Een mens: lang = tall.", "A person: tall."))]),
    say([("Ask what a word means.", "Wat betekent dit woord?"), ("Say you'll look it up.", "Ik zoek het op."), ("Ask how you write it.", "Hoe schrijf je dat?")]),
  ])

# ---------------------------------------------------------------- 7.10
lessons["t7-10"] = dict(number="7.10", nl="Voor het eten, op donderdag, om negen uur", en="Prepositions of time",
  goals=["Use om with clock times and op with days and dates", "Use in with months and years, van … tot for a period", "Use voor, na, over, tijdens and sinds"],
  sections=[
    vocab([V("om", "at (a clock time)", "OM"), V("op", "on (a day or date)", "OP"), V("in", "in (a month or year)", "IN"), V("van … tot", "from … to", "vahn … TOT"),
           V("voor", "before", "VOHR"), V("na", "after", "NAAH"), V("over", "in (time from now)", "OH-vur"), V("tijdens", "during", "TEY-duns"), V("sinds", "since · for", "SINTS")]),
    info("Om, op, in", "Which word with which time?", paragraphs=[
      "om + clock time: om negen uur, om 14:30.",
      "op + day or date: op maandag, op 3 mei, op Koningsdag.",
      "in + month, year or season: in juni, in 2025, in de zomer.",
      "van … tot = from … to: Ik werk van 9:00 tot 17:00.",
      "voor = before, na = after: Ik was mijn handen voor het eten. Ik drink koffie na het eten.",
      "over = in (from now): De trein komt over tien minuten. tijdens = during: Ik lees tijdens de reis. sinds = since: Ik woon hier sinds 2024."],
      examples=[("De les begint om 19:00.", "Class starts at 7 PM."), ("Op zaterdag ben ik vrij.", "On Saturday I'm off."), ("Ik ben jarig in april.", "My birthday is in April.")]),
    text("De week van Teuntje", "Teuntje's week", [
      L("Teuntje werkt in een bakkerij. Ze begint elke dag om zes uur. Vroeg!", "Teuntje works in a bakery. She starts at six every day. Early!"),
      L("Op maandag en dinsdag werkt ze van 6:00 tot 14:00.", "On Monday and Tuesday she works from 6 a.m. to 2 p.m. (14:00)."),
      L("Op woensdag heeft ze Nederlandse les. Tijdens de pauze drinkt ze thee met de andere cursisten.", "On Wednesday she has Dutch class. During the break she drinks tea with the other students."),
      L("Na de les gaat ze naar de sportschool.", "After class she goes to the gym."),
      L("Ze woont sinds 2023 in Nederland. In augustus gaat ze op vakantie naar haar familie.", "She's lived in the Netherlands since 2023. In August she's going to visit her family."),
      L("Nog maar acht maanden! Over acht maanden ziet ze haar moeder weer.", "Only eight more months! In eight months she'll see her mother again.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("De film begint ___ acht uur.", ["om", "op", "in"], 0, "The movie starts at eight.", ("Klokkijd: om.", "Clock time: om.")),
      CH("Mijn verjaardag is ___ 12 juli.", ["op", "om", "in"], 0, "My birthday is on July 12.", ("Datum: op.", "Date: op.")),
      CH("We gaan ___ de zomer naar Italië.", ["in", "op", "om"], 0, "We're going to Italy in the summer.", ("Seizoen: in.", "Season: in.")),
      CH("De winkel is open ___ 9:00 tot 18:00.", ["van", "om", "sinds"], 0, "The shop is open from 9 to 6.", ("van … tot.", "from … to.")),
      CH("Ik poets mijn tanden ___ het ontbijt.", ["na", "om", "op"], 0, "I brush my teeth after breakfast.", ("na = after.", "after.")),
      CH("Je mag niet bellen ___ het autorijden.", ["tijdens", "sinds", "op"], 0, "You may not make calls while driving.", ("tijdens = during.", "during.")),
      CH("De bus komt ___ vijf minuten.", ["over", "na", "sinds"], 0, "The bus comes in five minutes.", ("over = in (from now).", "in.")),
      CH("Ik heb ___ gisteren hoofdpijn.", ["sinds", "over", "om"], 0, "I've had a headache since yesterday.", ("sinds = since.", "since.")),
      CH("Ik heb les ___ dinsdag.", ["op", "in", "om"], 0, "I have class on Tuesday.", ("Dag: op.", "Day: op.")),
      CH("Ze is geboren ___ 1998.", ["in", "op", "om"], 0, "She was born in 1998.", ("Jaar: in.", "Year: in."))]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Teuntje begint elke dag om zes uur.", True, "Teuntje starts at six every day.", "Ja.", "Yes."),
      TF("Op woensdag werkt ze in de bakkerij.", False, "On Wednesday she works at the bakery.", "Nee, dan heeft ze les.", "No, she has class."),
      TF("Tijdens de pauze drinkt ze koffie.", False, "During the break she drinks coffee.", "Nee, thee.", "No, tea."),
      TF("Ze woont sinds 2023 in Nederland.", True, "She's lived here since 2023.", "Ja.", "Yes."),
      TF("Ze ziet haar moeder over acht maanden.", True, "She'll see her mother in eight months.", "Ja, in augustus.", "Yes, in August.")]),
    order([(["de", "les", "begint", "om", "negen", "uur"], "De les begint om negen uur.", "Class starts at nine."),
           (["ik", "werk", "van", "maandag", "tot", "vrijdag"], "Ik werk van maandag tot vrijdag.", "I work from Monday to Friday."),
           (["de", "trein", "komt", "over", "tien", "minuten"], "De trein komt over tien minuten.", "The train comes in ten minutes.")]),
    say([("Say your class starts at seven.", "Mijn les begint om zeven uur."), ("Say when your birthday is.", "Ik ben jarig op 12 juli."),
         ("Say how long you've lived here.", "Ik woon hier sinds 2025.")]),
  ])

# ---------------------------------------------------------------- 7.11
lessons["t7-11"] = dict(number="7.11", nl="Op het station", en="At the train station",
  goals=["Read a departure board: vertrektijd, naar, via, spoor", "Understand vertrekken, aankomen, missen, halen", "Use wachten, rennen and gelukkig"],
  sections=[
    vocab([V("het bord", "the board · the sign", "ut BORT"), V("de vertrektijd", "the departure time", "duh vur-TREK-teyt"), V("vertrekken · de trein vertrekt", "to leave · the train leaves", "vur-TREK-kuh"),
           V("aankomen · de trein komt aan", "to arrive · the train arrives", "AAHN-koh-muh"), V("het spoor", "the track · the platform", "ut SPOHR"), V("via", "via · through", "VEE-yah"),
           V("de kant", "the side", "duh KAHNT"), V("wachten", "to wait", "VAHKH-tuh"), V("rennen", "to run", "REN-nuh"), V("missen · ik mis", "to miss · I miss", "MIS-suh · ik MIS"),
           V("halen", "to catch (a train) · to make it", "HAAH-luh"), V("gelukkig", "luckily · happy", "khuh-LUHK-kukh")]),
    text("Een ander spoor", "A different track", [
      L("Bram staat op station Utrecht Centraal. Het is 9:00. Hij moet naar Zwolle en kijkt op het bord.", "Bram is at Utrecht Centraal. It's 9:00. He has to go to Zwolle and looks at the board."),
      L("9:04 · Zwolle · via Amersfoort · spoor 19.", "9:04 · Zwolle · via Amersfoort · track 19."),
      L("Hij wacht bij spoor 19 en drinkt een kopje koffie. Dan hoort hij: 'De trein naar Zwolle vertrekt van spoor 5.'", "He waits at track 19 with a cup of coffee. Then he hears: 'The train to Zwolle leaves from track 5.'"),
      L("Spoor 5 is aan de andere kant van het station! Bram rent de trap af.", "Track 5 is on the other side of the station! Bram runs down the stairs."),
      L("Gelukkig: de deuren zijn nog open. Hij haalt de trein net!", "Luckily the doors are still open. He just catches the train!"),
      L("Zijn vriendin Femke heeft minder geluk. Zij mist haar trein naar Groningen en moet een half uur wachten.", "His friend Femke is less lucky. She misses her train to Groningen and has to wait half an hour."),
      L("De trein van Bram komt om 10:00 aan in Zwolle. Precies op tijd.", "Bram's train arrives in Zwolle at 10:00. Right on time.")],
      "These times and tracks are made up for this story — check real times in the NS app or on 9292.nl. de trap = the stairs."),
    info("Het bord op het station", "Reading the departure board", paragraphs=[
      "A board shows: de vertrektijd (departure time) · naar (destination: the last station) · via (stations on the way) · spoor (track) — sometimes with a and b: spoor 5a and 5b are two ends of one platform.",
      "vertrekken = to leave; aankomen = to arrive (splits: De trein komt om 10:30 aan).",
      "de trein halen = to catch the train (in time). de trein missen = to miss it.",
      "Dutch stations are big: track 19 can be on the other side (de andere kant) of the station. Leave a few minutes early!",
      "Want to practise this? Play Op tijd! (in the menu) — a game at a Dutch station."],
      examples=[("De trein vertrekt van spoor 7.", "The train leaves from track 7."), ("Ik mis de trein!", "I'm missing the train!"), ("Gelukkig is de bus er nog.", "Luckily the bus is still there.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Bram gaat naar Amersfoort.", False, "Bram is going to Amersfoort.", "Nee, naar Zwolle (via Amersfoort).", "No, to Zwolle via Amersfoort."),
      TF("De trein vertrekt toch van spoor 5.", True, "The train leaves from track 5 after all.", "Ja, niet van spoor 19.", "Yes, not track 19."),
      TF("Bram mist de trein.", False, "Bram misses the train.", "Nee, hij haalt hem net.", "No, he just catches it."),
      TF("Femke moet een half uur wachten.", True, "Femke has to wait half an hour.", "Ja, ze mist haar trein.", "Yes, she misses her train."),
      TF("Bram komt om 10:00 aan in Zwolle.", True, "Bram arrives in Zwolle at 10:00.", "Ja, precies op tijd.", "Yes, right on time.")]),
    match("Zoek bij elkaar", "Find the pairs", [["vertrekken", "to leave"], ["aankomen", "to arrive"], ["missen", "to miss"], ["halen", "to catch"], ["wachten", "to wait"],
      ["rennen", "to run"], ["het spoor", "the track"], ["gelukkig", "luckily"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Hoe laat komt de trein …?", ["aan", "via", "mist"], 0, "What time does the train arrive?", ("aankomen: komt … aan.", "arrive.")),
      CH("De bus stopt aan de andere ___ van de straat.", ["kant", "bord", "spoor"], 0, "The bus stops on the other side of the street.", ("de kant = side.", "side.")),
      CH("Ik ben te laat. Ik ___ de bus.", ["mis", "haal", "wacht"], 0, "I'm late. I miss the bus.", ("missen.", "miss.")),
      CH("Ik reis van Utrecht ___ Amersfoort naar Zwolle.", ["via", "kant", "aan"], 0, "I travel from Utrecht via Amersfoort to Zwolle.", ("via.", "via.")),
      CH("De trein gaat over twee minuten! ___!", ["Ren", "Wacht", "Mis"], 0, "The train leaves in two minutes! Run!", ("rennen.", "run.")),
      CH("Ik was ziek, maar ___ ben ik weer beter.", ["gelukkig", "via", "kant"], 0, "I was sick, but luckily I'm better again.", ("gelukkig = luckily.", "luckily.")),
      CH("De vertrektijden staan op het …", ["bord", "spoor", "kant"], 0, "The departure times are on the board.", ("het bord.", "board."))]),
    conj([("De trein ___ om 9:04.", "vertrekken", "vertrekt", "The train leaves at 9:04.", "hij → vertrek + t", "it → vertrekt"),
          ("Wij ___ op de bus.", "wachten", "wachten", "We're waiting for the bus.", "wij → wachten", "wij → wachten"),
          ("Ik ___ de trein net niet.", "halen", "haal", "I just don't catch the train.", "ik → haal", "ik → haal"),
          ("De trein ___ om 10:30 ___.", "aankomen", "komt aan", "The train arrives at 10:30.", "komt … aan", "komt … aan")]),
    say([("Ask which track the train leaves from.", "Van welk spoor vertrekt de trein?"), ("Say you missed the train.", "Ik mis de trein."),
         ("Ask what time the train arrives.", "Hoe laat komt de trein aan?")]),
  ])

# ---------------------------------------------------------------- 7.12
lessons["t7-12"] = dict(number="7.12", nl="Mijn auto, jouw auto, onze auto", en="Possessives: mijn, jouw, zijn, haar, ons/onze …",
  goals=["Use all the possessives: mijn, jouw/je, uw, zijn, haar, ons/onze, jullie, hun", "Choose onze (de-word, plural) or ons (het-word)", "Answer: Van wie is de tas?"],
  sections=[
    vocab([V("mijn", "my", "MEYN"), V("jouw · je", "your (informal)", "YOW · yuh"), V("uw", "your (formal)", "EW"), V("zijn", "his", "ZEYN"), V("haar", "her", "HAAHR"),
           V("ons · onze", "our", "ONS · ON-zuh"), V("jullie", "your (more people)", "YUHL-lee"), V("hun", "their", "HUHN"), V("Van wie is …?", "Whose is …?", "vahn VEE is")]),
    info("Van wie is het?", "Whose is it?", tableNl=True, table=[["", "", ""], ["ik", "mijn auto", "mijn huis"], ["jij", "jouw / je auto", "jouw / je huis"], ["u", "uw auto", "uw huis"],
        ["hij", "zijn auto", "zijn huis"], ["zij", "haar auto", "haar huis"], ["wij", "onze auto", "ons huis"], ["jullie", "jullie auto", "jullie huis"], ["zij (meer)", "hun auto", "hun huis"]], paragraphs=[
      "Only 'our' changes: onze with de-words and all plurals (onze auto, onze kinderen), ons with het-words (ons huis).",
      "jouw and je mean the same; jouw gets stress: Is dit jouw jas of mijn jas?",
      "zijn = his (also the verb 'to be'!). haar = her (also 'hair'!). Context helps.",
      "hun = their: Mijn buren hebben een hond. Het is hun hond.",
      "Van wie is de tas? — Van mij. Van jou. Van hem. Van haar. Van ons. Van hen."],
      examples=[("Dit is onze dochter.", "This is our daughter."), ("Dat is ons huis.", "That's our house."), ("Van wie is deze fiets? — Van mijn buurman.", "Whose bike is this? — My neighbor's.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ilias rijdt op ___ nieuwe fiets naar school.", ["zijn", "haar", "hun"], 0, "Ilias rides his new bike to school.", ("Ilias = hij → zijn.", "he → his.")),
      CH("Rosa woont op Texel. ___ huis staat bij de zee.", ["Haar", "Zijn", "Jouw"], 0, "Rosa lives on Texel. Her house is by the sea.", ("Rosa = zij → haar.", "she → her.")),
      CH("Wij hebben een tuin. Het is ___ tuin.", ["onze", "ons", "hun"], 0, "We have a garden. It's our garden.", ("de tuin → onze.", "de-word → onze.")),
      CH("Wij hebben een appartement. Het is ___ appartement.", ["ons", "onze", "jullie"], 0, "We have an apartment. It's our apartment.", ("het appartement → ons.", "het-word → ons.")),
      CH("Is dit de auto van je ouders? — Ja, het is ___ auto.", ["hun", "haar", "zijn"], 0, "Is this your parents' car? — Yes, it's their car.", ("Mijn ouders = zij → hun.", "they → their.")),
      CH("Meneer, is dit ___ paraplu?", ["uw", "jullie", "hun"], 0, "Sir, is this your umbrella?", ("Meneer → u → uw.", "formal → uw.")),
      CH("Jullie hebben een hond. Het is ___ hond.", ["jullie", "hun", "onze"], 0, "You (all) have a dog. It's your dog.", ("jullie → jullie.", "jullie.")),
      CH("Dit zijn Bo en Mees. Het zijn ___ kinderen. (wij)", ["onze", "ons", "hun"], 0, "These are Bo and Mees. They're our children.", ("Meervoud → onze.", "Plural → onze."))]),
    choice("Van wie is het?", "Whose is it?", [
      CH("Ik heb een bril.", ["Het is mijn bril.", "Het is jouw bril.", "Het is haar bril."], 0, None, ("ik → mijn.", "mijn.")),
      CH("Jij hebt een sjaal.", ["Het is jouw sjaal.", "Het is zijn sjaal.", "Het is uw sjaal."], 0, None, ("jij → jouw.", "jouw.")),
      CH("Femke en Bo hebben een auto.", ["Het is hun auto.", "Het is haar auto.", "Het is jullie auto."], 0, None, ("zij (meer) → hun.", "hun.")),
      CH("Mevrouw heeft een kat.", ["Het is haar kat.", "Het is zijn kat.", "Het is hun kat."], 0, None, ("mevrouw = zij → haar.", "haar."))]),
    conj([("Wij gaan met ___ auto. (wij)", "onze/ons", "onze", "We're going in our car.", "de auto → onze", "de-word → onze"),
          ("Wij gaan naar ___ huis. (wij)", "onze/ons", "ons", "We're going to our house.", "het huis → ons", "het-word → ons")]),
    say([("Introduce your partner, child or friend.", "Dit is mijn vriend."), ("Ask whose bag it is.", "Van wie is de tas?"), ("Say it's our house.", "Dat is ons huis.")]),
  ])

# ---------------------------------------------------------------- 7.13
lessons["t7-13"] = dict(number="7.13", nl="Met de bus", en="Taking the bus",
  goals=["Read a bus timetable: maandag t/m vrijdag, zaterdag, zondag", "Use instappen, uitstappen, de halte, de chauffeur", "Use net, eindelijk, volgende and blijven"],
  sections=[
    vocab([V("de halte · de bushalte", "the stop · the bus stop", "duh HAHL-tuh"), V("de chauffeur", "the driver", "duh shoh-FEUR"), V("instappen", "to get on", "IN-stahp-puh"),
           V("uitstappen", "to get off", "OWT-stahp-puh"), V("hangen · het hangt", "to hang · it hangs", "HAHNG-uh"), V("vanavond", "tonight · this evening", "vahn-AAH-vont"),
           V("blijven · ik blijf", "to stay · I stay", "BLEY-vuh · ik BLEYF"), V("slapen · ik slaap", "to sleep · I sleep", "SLAAH-puh · ik SLAAHP"),
           V("net", "just (a moment ago)", "NET", "also: neat"), V("volgend · volgende", "next", "VOL-khunt · VOL-khun-duh"), V("eindelijk", "finally", "EYN-duh-luk"),
           V("t/m (tot en met)", "through · up to and including", "tot en MET")]),
    text("Hidde in de bus", "Hidde on the bus", [
      L("Hidde werkt vandaag in een andere stad. Om 17:30 staat hij bij de bushalte. Er hangt een bord: lijn 26, maandag t/m vrijdag elk kwartier.", "Hidde is working in another town today. At 5:30 p.m. (17:30) he's at the bus stop. There's a sign: line 26, Monday through Friday every quarter of an hour."),
      L("Daar komt de bus al! Eerst stappen er drie mensen uit. Dan stapt Hidde in.", "There's the bus already! First three people get off. Then Hidde gets on."),
      L("Hij houdt zijn bankpas bij de paal. Piep! Dan vraagt hij de chauffeur:", "He holds his bank card to the card reader. Beep! Then he asks the driver:"),
      L("Goedemiddag. Waar moet ik uitstappen voor het station?", "Good afternoon. Where do I get off for the station?", "Hidde"),
      L("Bij de halte Stationsplein. Dat is de vijfde halte. Ik zeg het wel even.", "At the Stationsplein stop. That's the fifth stop. I'll let you know.", "chauffeur"),
      L("Het is druk in de bus. Hidde staat naast de deur. Na twintig minuten zegt de chauffeur: 'De volgende halte is Stationsplein.'", "The bus is crowded. Hidde stands by the door. After twenty minutes the driver says: 'The next stop is Stationsplein.'"),
      L("Eindelijk! Hidde drukt op de knop en stapt uit. Vanavond blijft hij lekker thuis. Hij is moe en gaat vroeg slapen.", "Finally! Hidde presses the button and gets off. Tonight he's staying home. He's tired and goes to sleep early.")],
      "druk = busy, crowded. de knop = the button. Line, stops and times are made up."),
    info("Instappen en uitstappen", "On the bus", paragraphs=[
      "instappen = to get on, uitstappen = to get off. They split: Ik stap in. Hij stapt bij de volgende halte uit.",
      "Let people get off first (eerst uitstappen), then get on. Many people say hello (Goedemiddag!) to the driver.",
      "Timetables: maandag t/m vrijdag = Monday through Friday (t/m = tot en met, including Friday). Sundays and holidays often have fewer buses.",
      "net = just (a moment ago): De bus is net weg. eindelijk = finally. volgende = next: de volgende halte.",
      "blijven = to stay: Ik blijf thuis. Ze blijft slapen = She stays over."],
      examples=[("Waar moet ik uitstappen?", "Where do I have to get off?"), ("De bus is net weg.", "The bus just left."), ("Eindelijk! Daar is de bus.", "Finally! There's the bus.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lijn 26 rijdt maandag t/m vrijdag elk kwartier.", True, "Line 26 runs every quarter hour Monday through Friday.", "Ja, dat staat op het bord.", "Yes, it's on the sign."),
      TF("Hidde stapt in voor de andere mensen uitstappen.", False, "Hidde gets on before the others get off.", "Nee, eerst stappen er drie mensen uit.", "No, first three people get off."),
      TF("Hidde moet bij de vijfde halte uitstappen.", True, "Hidde has to get off at the fifth stop.", "Ja, bij Stationsplein.", "Yes, at Stationsplein."),
      TF("Er zijn veel lege plekken in de bus.", False, "There are lots of empty seats on the bus.", "Nee, het is druk.", "No, it's crowded."),
      TF("Hidde gaat vanavond uit eten.", False, "Hidde goes out to dinner tonight.", "Nee, hij blijft thuis.", "No, he stays home.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Wacht hier op de bus. Dit is de …", ["halte", "chauffeur", "volgende"], 0, "Wait here for the bus. This is the stop.", ("de halte.", "stop.")),
      CH("De ___ rijdt de bus.", ["chauffeur", "halte", "kant"], 0, "The driver drives the bus.", ("de chauffeur.", "driver.")),
      CH("Ik ben moe. Ik ga …", ["slapen", "instappen", "hangen"], 0, "I'm tired. I'm going to sleep.", ("slapen.", "sleep.")),
      CH("Het regent. Ik ___ vandaag thuis.", ["blijf", "stap", "hang"], 0, "It's raining. I'm staying home today.", ("blijven.", "stay.")),
      CH("De winkel is open van maandag ___ zaterdag.", ["t/m", "net", "eindelijk"], 0, "The shop is open Monday through Saturday.", ("t/m = tot en met.", "through.")),
      CH("Twee jaar wachten, en ___ heb ik een huis!", ["eindelijk", "net", "vanavond"], 0, "Two years of waiting, and finally I have a house!", ("eindelijk = finally.", "finally.")),
      CH("Je bent te laat. De trein is ___ weg.", ["net", "volgende", "eindelijk"], 0, "You're late. The train just left.", ("net = just.", "just.")),
      CH("Ik stap bij de ___ halte uit.", ["volgende", "net", "vanavond"], 0, "I get off at the next stop.", ("volgende = next.", "next."))]),
    conj([("Ik ___ bij het station ___.", "uitstappen", "stap uit", "I get off at the station.", "stap … uit", "stap … uit"),
          ("Wij ___ achter in de bus ___.", "instappen", "stappen in", "We get on at the back of the bus.", "wij stappen … in", "wij stappen … in"),
          ("Mijn zus ___ vannacht bij ons.", "blijven", "blijft", "My sister is staying with us tonight.", "zij → blijf + t", "she → blijft"),
          ("De baby ___ nog.", "slapen", "slaapt", "The baby is still sleeping.", "hij → slaap + t", "it → slaapt")]),
    order([(["waar", "moet", "ik", "uitstappen"], "Waar moet ik uitstappen?", "Where do I have to get off?"),
           (["de", "bus", "is", "net", "weg"], "De bus is net weg.", "The bus just left."),
           (["hoe", "laat", "gaat", "de", "volgende", "bus"], "Hoe laat gaat de volgende bus?", "What time is the next bus?")]),
    say([("Ask the driver if this bus goes to the station.", "Gaat deze bus naar het station?"), ("Ask where you have to get off.", "Waar moet ik uitstappen?"),
         ("Say you're staying home tonight.", "Ik blijf vanavond thuis.")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
