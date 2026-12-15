"""Thema 3 · Wonen — lessons t3-01 … t3-13 (reference generator; edit the JSON directly afterwards).
Topics and order follow the approach of TaalCompleet A1, thema 3. All texts, names, sentences and
exercises are written for this site (no book texts copied)."""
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

lessons = {}
UIUU = ["/ui/ — huis", "/uu/ — muur"]
OUOE = ["/ou/ — vrouw", "/oe/ — boek"]

# ---------------------------------------------------------------- 3.1
lessons["t3-01"] = dict(number="3.1", nl="Het huis", en="The house", uitspraak="combinaties",
  goals=["Name the parts of a house: het dak, de muur, het raam, de deur …", "Say where you live: in een huis, in een flat", "Learn every new word with de or het", "Hear the difference between ui and uu"],
  sections=[
    vocab([V("het huis", "the house", "ut HOWS"), V("de flat", "the apartment (building)", "duh FLET", "a flat = an apartment in a block"),
           V("het dak", "the roof", "ut DAHK"), V("de muur", "the wall", "duh MEWR"), V("het raam", "the window", "ut RAAHM"),
           V("de deur", "the door", "duh DUR"), V("het balkon", "the balcony", "ut bahl-KON"), V("de garage", "the garage", "duh khah-RAAH-zhuh"),
           V("de tuin", "the garden · the yard", "duh TOWN"), V("de schuur", "the shed", "duh SKHEWR"),
           V("wonen · ik woon", "to live · I live", "VOH-nuh · ik VOHN"), V("Waar woon je?", "Where do you live?", "VAAHR VOHN yuh")]),
    info("De of het?", "De or het — two words for 'the'", paragraphs=[
      "Dutch has two words for 'the': de and het. Most words are de-words: de deur, de tuin, de muur.",
      "Some are het-words: het huis, het dak, het raam. There's no easy rule, so learn every new word together with de or het.",
      "With more than one it is always de: de huizen, de ramen.",
      "een (a) is the same for both: een deur, een huis."],
      examples=[("Het huis heeft een tuin.", "The house has a garden."), ("De deur is groot.", "The door is big."), ("Ik woon in een flat.", "I live in an apartment building.")]),
    text("Waar woon je?", "Where do you live?", [
      L("Waar woon jij, Femke?", "Where do you live, Femke?", "Joris"), L("Ik woon in een flat in Utrecht.", "I live in an apartment building in Utrecht.", "Femke"),
      L("Heb je een tuin?", "Do you have a garden?", "Joris"), L("Nee, ik heb geen tuin. Ik heb een balkon.", "No, I don't have a garden. I have a balcony.", "Femke"),
      L("En jij? Woon jij ook in een flat?", "And you? Do you live in an apartment too?", "Femke"),
      L("Nee, ik woon in een huis in Leiden. Het huis is klein, maar de tuin is groot.", "No, I live in a house in Leiden. The house is small, but the garden is big.", "Joris"),
      L("Heb je ook een garage?", "Do you have a garage too?", "Femke"), L("Nee, ik heb geen auto. Mijn fiets staat in de schuur.", "No, I don't have a car. My bike is in the shed.", "Joris")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Femke woont in een huis.", False, "Femke lives in a house.", "Nee, Femke woont in een flat.", "No, Femke lives in an apartment building."),
      TF("Femke heeft een balkon.", True, "Femke has a balcony.", "Ja: 'Ik heb een balkon.'", "Yes: 'I have a balcony.'"),
      TF("Joris woont in Leiden.", True, "Joris lives in Leiden.", "Ja, in een huis in Leiden.", "Yes, in a house in Leiden."),
      TF("De tuin van Joris is klein.", False, "Joris's garden is small.", "Nee, het huis is klein. De tuin is groot.", "No, the house is small; the garden is big."),
      TF("Joris heeft een auto.", False, "Joris has a car.", "Nee: 'Ik heb geen auto.'", "No: 'I don't have a car.'"),
      TF("De fiets van Joris staat in de schuur.", True, "Joris's bike is in the shed.", "Ja, in de schuur.", "Yes, in the shed.")]),
    match("Zoek bij elkaar", "Find the pairs", [["het dak", "the roof"], ["de muur", "the wall"], ["het raam", "the window"], ["de deur", "the door"],
      ["de tuin", "the garden"], ["de schuur", "the shed"], ["het balkon", "the balcony"], ["de flat", "the apartment building"]]),
    choice("De of het?", "De or het?", [
      CH("___ huis", ["de", "het"], 1, "the house", ("Het huis.", "het huis")), CH("___ deur", ["de", "het"], 0, "the door", ("De deur.", "de deur")),
      CH("___ raam", ["de", "het"], 1, "the window", ("Het raam.", "het raam")), CH("___ tuin", ["de", "het"], 0, "the garden", ("De tuin.", "de tuin")),
      CH("___ dak", ["de", "het"], 1, "the roof", ("Het dak.", "het dak")), CH("___ muur", ["de", "het"], 0, "the wall", ("De muur.", "de muur")),
      CH("___ balkon", ["de", "het"], 1, "the balcony", ("Het balkon.", "het balkon")), CH("___ huizen (more houses)", ["de", "het"], 0, "the houses", ("Meer dan één: altijd de.", "More than one: always de."))]),
    choice("Wat is de goede vorm van hebben?", "Which form of hebben?", [
      CH("Wij ___ geen schuur.", ["heb", "heeft", "hebben"], 2, "We don't have a shed.", ("wij → hebben", "wij → hebben")),
      CH("Ik ___ een klein balkon.", ["heb", "hebt", "heeft"], 0, "I have a small balcony.", ("ik → heb", "ik → heb")),
      CH("Jij ___ een grote garage.", ["heb", "hebt", "hebben"], 1, "You have a big garage.", ("jij → hebt", "jij → hebt")),
      CH("Mijn flat ___ twee balkons.", ["heb", "heeft", "hebben"], 1, "My apartment has two balconies.", ("de flat = hij → heeft", "the flat = it → heeft")),
      CH("___ jij een schuur?", ["Heb", "Hebt", "Heeft"], 0, "Do you have a shed?", ("Vraag: heb jij — zonder t.", "Question: heb jij — the t falls off."))]),
    choice("Kies het goede antwoord", "Choose the right answer", [
      CH("Je gaat naar binnen door …", ["de deur", "het dak", "de muur"], 0, "You go inside through …", ("Door de deur ga je naar binnen.", "You go in through the door.")),
      CH("Je kijkt naar buiten door …", ["de schuur", "het raam", "de garage"], 1, "You look outside through …", ("Door het raam kijk je naar buiten.", "You look out through the window.")),
      CH("De auto staat in …", ["de garage", "het raam", "het balkon"], 0, "The car is in …", ("Een auto staat in de garage.", "A car goes in the garage.")),
      CH("Boven op het huis is …", ["de tuin", "het dak", "de deur"], 1, "On top of the house is …", ("Boven op het huis: het dak.", "On top of the house: the roof.")),
      CH("In de flat heb je geen tuin, maar wel een …", ["schuur", "balkon", "garage"], 1, "In the apartment you have no garden, but a …", ("Een flat heeft vaak een balkon.", "An apartment often has a balcony."))]),
    listen("Hoor je /ui/ of /uu/?", "Do you hear ui or uu?", [
      ("tuin", UIUU, 0), ("muur", UIUU, 1), ("schuur", UIUU, 1), ("buiten", UIUU, 0), ("uur", UIUU, 1), ("thuis", UIUU, 0), ("duur", UIUU, 1), ("huis", UIUU, 0)],
      "ui sounds a bit like 'ow' with rounded lips; uu is like 'ee' with rounded lips."),
    spell([("dak", "roof"), ("raam", "window"), ("deur", "door"), ("muur", "wall"), ("tuin", "garden"), ("schuur", "shed")]),
    say([("Say where you live: in a house.", "Ik woon in een huis."), ("Say: I don't have a garden.", "Ik heb geen tuin."),
         ("Ask: Do you have a balcony?", "Heb jij een balkon?")]),
  ])

# ---------------------------------------------------------------- 3.2
ZEG = [["", "zeggen", "spellen", "zitten"], ["ik", "zeg", "spel", "zit"], ["jij · je", "zegt", "spelt", "zit"], ["vraag · question", "zeg jij?", "spel jij?", "zit jij?"],
       ["u", "zegt", "spelt", "zit"], ["hij · zij · het", "zegt", "spelt", "zit"], ["wij · jullie · zij", "zeggen", "spellen", "zitten"]]
lessons["t3-02"] = dict(number="3.2", nl="Ik zeg, wij zeggen", en="Verbs with a short vowel: ik zeg, wij zeggen",
  goals=["Make the ik-form of verbs like zeggen, spellen and zitten", "Know the rule: a Dutch word never ends in two of the same consonants", "Use bellen and kennen"],
  sections=[
    vocab([V("zeggen · ik zeg", "to say · I say", "ZEKH-khuh · ik ZEKH"), V("spellen · ik spel", "to spell · I spell", "SPEL-luh · ik SPEL"),
           V("zitten · ik zit", "to sit · I sit", "ZIT-tuh · ik ZIT"), V("beginnen · ik begin", "to begin · I begin", "buh-KHIN-nuh · ik buh-KHIN"),
           V("bellen · ik bel", "to call (on the phone) · I call", "BEL-luh · ik BEL"), V("kennen · ik ken", "to know (a person) · I know", "KEN-nuh · ik KEN"),
           V("Hoe spel je dat?", "How do you spell that?", "HOO SPEL yuh DAHT")]),
    info("Ik zeg, wij zeggen", "Short vowel: one consonant in the ik-form", tableNl=True, table=ZEG, paragraphs=[
      "In 2.13 you made the ik-form: the verb minus -en. zeggen → zegg … but a Dutch word never ends in two of the same consonants (gg, ll, tt, nn). So you drop one: ik zeg.",
      "zeggen → ik zeg · spellen → ik spel · zitten → ik zit · beginnen → ik begin · bellen → ik bel · kennen → ik ken.",
      "Then the normal rules: jij/hij + t (zegt, spelt), and wij/jullie/zij get the whole verb (zeggen). zit + t is still zit: no tt at the end!"],
      examples=[("Ik zeg hallo.", "I say hello."), ("Zij spelt haar naam.", "She spells her name."), ("Wij zitten in de tuin.", "We're sitting in the garden.")]),
    text("Aan de telefoon", "On the phone", [
      L("Hoi Yara, met Bram!", "Hi Yara, it's Bram!", "Bram"), L("Hoi Bram! Ik zit in de tuin. En jij?", "Hi Bram! I'm sitting in the garden. And you?", "Yara"),
      L("Ik zit op het balkon. Zeg, ken jij Sven?", "I'm sitting on the balcony. Say, do you know Sven?", "Bram"),
      L("Ja, ik ken Sven. Hij woont in Leiden.", "Yes, I know Sven. He lives in Leiden.", "Yara"),
      L("Hoe spel je zijn naam? Met een v of een f?", "How do you spell his name? With a v or an f?", "Bram"),
      L("Met een v: S-V-E-N.", "With a v: S-V-E-N.", "Yara"), L("Dank je! Ik bel hem vanavond.", "Thanks! I'll call him tonight.", "Bram")],
      "On the phone Dutch people say 'met' + their name: Met Bram = It's Bram (speaking)."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Bram belt Yara.", True, "Bram calls Yara.", "Ja: 'Hoi Yara, met Bram!'", "Yes: 'Hi Yara, it's Bram!'"),
      TF("Yara zit op het balkon.", False, "Yara is sitting on the balcony.", "Nee, Yara zit in de tuin. Bram zit op het balkon.", "No, Yara is in the garden; Bram is on the balcony."),
      TF("Yara kent Sven.", True, "Yara knows Sven.", "Ja: 'Ik ken Sven.'", "Yes: 'I know Sven.'"),
      TF("Sven spel je met een f.", False, "You spell Sven with an f.", "Nee, met een v: S-V-E-N.", "No, with a v: S-V-E-N."),
      TF("Bram belt Sven vanavond.", True, "Bram calls Sven tonight.", "Ja: 'Ik bel hem vanavond.'", "Yes: 'I'll call him tonight.'")]),
    choice("Is de zin goed of fout?", "Is the sentence right or wrong?", [
      CH("Ik zegg hallo.", GF, 1, "I say hello.", ("Fout: ik zeg — nooit gg aan het eind.", "Wrong: ik zeg — never gg at the end.")),
      CH("Wij spellen zijn naam.", GF, 0, "We spell his name.", ("Goed: wij spellen.", "Right: wij spellen.")),
      CH("Hij zegt goedenavond.", GF, 0, "He says good evening.", ("Goed: hij zegt.", "Right: hij zegt.")),
      CH("Jij zitt in de tuin.", GF, 1, "You're sitting in the garden.", ("Fout: jij zit — zit + t = zit.", "Wrong: jij zit — no tt at the end.")),
      CH("Ik spell mijn naam.", GF, 1, "I spell my name.", ("Fout: ik spel.", "Wrong: ik spel.")),
      CH("De les begint om negen uur.", GF, 0, "The lesson starts at nine.", ("Goed: de les begint.", "Right: de les begint.")),
      CH("Jullie kennen mijn broer.", GF, 0, "You know my brother.", ("Goed: jullie kennen.", "Right: jullie kennen.")),
      CH("Ik bell mijn moeder.", GF, 1, "I call my mother.", ("Fout: ik bel.", "Wrong: ik bel."))]),
    conj([("Ik ___ niets.", "zeggen", "zeg", "I say nothing.", "ik → zeg", "ik → zeg"),
          ("Zij ___ haar naam.", "spellen", "spelt", "She spells her name.", "zij → spel + t", "she → spel + t"),
          ("Wij ___ op de bank.", "zitten", "zitten", "We're sitting on the couch.", "wij → hele werkwoord", "wij → the whole verb"),
          ("Hij ___ in de klas.", "zitten", "zit", "He's sitting in the classroom.", "hij → zit (geen tt)", "hij → zit (no tt)"),
          ("De les ___ om tien uur.", "beginnen", "begint", "The lesson starts at ten.", "de les = hij → begint", "the lesson = it → begint"),
          ("Ik ___ mijn zus.", "bellen", "bel", "I call my sister.", "ik → bel", "ik → bel"),
          ("___ jij Femke?", "kennen", "Ken", "Do you know Femke?", "Vraag: ken jij — zonder t.", "Question: ken jij — the t falls off."),
          ("Jullie ___ 'doei'.", "zeggen", "zeggen", "You say 'bye'.", "jullie → zeggen", "jullie → zeggen")]),
    order([(["ik", "zit", "in", "de", "tuin"], "Ik zit in de tuin.", "I'm sitting in the garden."),
           (["hoe", "spel", "je", "dat"], "Hoe spel je dat?", "How do you spell that?"),
           (["ik", "bel", "mijn", "moeder"], "Ik bel mijn moeder.", "I call my mother.")]),
    say([("Say: I'm sitting on the balcony.", "Ik zit op het balkon."), ("Ask: Do you know Joris?", "Ken jij Joris?"),
         ("Answer the phone as Sam.", "Met Sam.")]),
  ])

# ---------------------------------------------------------------- 3.3
lessons["t3-03"] = dict(number="3.3", nl="De kamers", en="The rooms",
  goals=["Name the rooms: de woonkamer, de keuken, de slaapkamer …", "Say where they are: boven, beneden", "Ask: Hoeveel kamers heeft het huis?"],
  sections=[
    vocab([V("de kamer", "the room", "duh KAAH-mur"), V("de woonkamer", "the living room", "duh VOHN-kaah-mur"), V("de keuken", "the kitchen", "duh KUR-kuh"),
           V("de slaapkamer", "the bedroom", "duh SLAAHP-kaah-mur"), V("de badkamer", "the bathroom", "duh BAHT-kaah-mur"),
           V("de wc", "the toilet", "duh vay-SAY", "w + c, said as letters"), V("de gang", "the hall", "duh KHAHNG"), V("de zolder", "the attic", "duh ZOL-dur"),
           V("boven", "upstairs · above", "BOH-vuh"), V("beneden", "downstairs · below", "buh-NAY-duh"), V("maar", "but", "MAAHR"),
           V("Hoeveel kamers?", "How many rooms?", "hoo-VAYL KAAH-murs")]),
    info("Een Nederlands huis", "A Dutch house", paragraphs=[
      "Many Dutch houses are narrow and tall: the woonkamer and keuken are beneden, the slaapkamers and badkamer boven, and on top under the roof is the zolder.",
      "The wc is often a tiny separate room — downstairs in the gang, not in the badkamer. Visiting? Ask: Waar is de wc?",
      "kamer + er: one kamer, two kamers. Words in -er, -el and -en get an s: de kamers, de zolders."],
      examples=[("De keuken is beneden.", "The kitchen is downstairs."), ("De slaapkamers zijn boven.", "The bedrooms are upstairs."), ("Waar is de wc?", "Where is the toilet?")]),
    text("Bij Mila thuis", "At Mila's place", [
      L("Leuk huis, Mila! Hoeveel kamers heeft het?", "Nice house, Mila! How many rooms does it have?", "Omar"),
      L("Vijf. Beneden zijn de woonkamer en de keuken.", "Five. Downstairs are the living room and the kitchen.", "Mila"),
      L("En waar is de wc?", "And where is the toilet?", "Omar"), L("De wc is ook beneden, in de gang.", "The toilet is downstairs too, in the hall.", "Mila"),
      L("Zijn de slaapkamers boven?", "Are the bedrooms upstairs?", "Omar"), L("Ja. Boven zijn twee slaapkamers en de badkamer.", "Yes. Upstairs are two bedrooms and the bathroom.", "Mila"),
      L("Heb je ook een zolder?", "Do you have an attic too?", "Omar"), L("Ja, maar de zolder is klein.", "Yes, but the attic is small.", "Mila")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De keuken is boven.", False, "The kitchen is upstairs.", "Nee, de keuken is beneden.", "No, the kitchen is downstairs."),
      TF("De wc is in de gang.", True, "The toilet is in the hall.", "Ja, beneden in de gang.", "Yes, downstairs in the hall."),
      TF("Het huis heeft drie slaapkamers.", False, "The house has three bedrooms.", "Nee, twee slaapkamers.", "No, two bedrooms."),
      TF("De badkamer is boven.", True, "The bathroom is upstairs.", "Ja, boven zijn de slaapkamers en de badkamer.", "Yes, upstairs with the bedrooms."),
      TF("Mila heeft geen zolder.", False, "Mila has no attic.", "Nee, ze heeft een zolder, maar hij is klein.", "No, she has one, but it's small.")]),
    choice("Welke kamer?", "Which room?", [
      CH("You sleep here.", ["de slaapkamer", "de keuken", "de gang"], 0, None, ("Slapen: in de slaapkamer.", "Sleeping: de slaapkamer.")),
      CH("You cook here.", ["de badkamer", "de keuken", "de zolder"], 1, None, ("Koken: in de keuken.", "Cooking: de keuken.")),
      CH("You take a shower here.", ["de woonkamer", "de gang", "de badkamer"], 2, None, ("Douchen: in de badkamer.", "Showering: de badkamer.")),
      CH("You sit on the couch and watch TV here.", ["de woonkamer", "de wc", "de zolder"], 0, None, ("In de woonkamer zit je samen.", "The living room.")),
      CH("At the very top, under the roof.", ["de gang", "de zolder", "de keuken"], 1, None, ("Onder het dak: de zolder.", "Under the roof: the attic.")),
      CH("You come in the front door and you're in …", ["de gang", "de slaapkamer", "de badkamer"], 0, None, ("Achter de voordeur is de gang.", "Behind the front door is the hall."))]),
    choice("Wat is de goede vorm van hebben of zijn?", "Which form of hebben or zijn?", [
      CH("Mijn flat ___ één slaapkamer.", ["heeft", "hebben", "is"], 0, "My apartment has one bedroom.", ("Het huis = het → heeft", "the house = it → heeft")),
      CH("De slaapkamers ___ boven.", ["is", "zijn", "heeft"], 1, "The bedrooms are upstairs.", ("Meer kamers → zijn", "More rooms → zijn")),
      CH("De keuken ___ beneden.", ["is", "zijn", "hebben"], 0, "The kitchen is downstairs.", ("Eén keuken → is", "One kitchen → is")),
      CH("Jullie ___ twee wc's.", ["heeft", "hebt", "hebben"], 2, "You have two toilets.", ("jullie → hebben", "jullie → hebben")),
      CH("Mijn opa en oma ___ geen garage.", ["heeft", "hebben", "zijn"], 1, "My grandpa and grandma don't have a garage.", ("opa en oma = zij → hebben", "grandpa and grandma = they → hebben"))]),
    match("Zoek bij elkaar", "Find the pairs", [["de woonkamer", "the living room"], ["de keuken", "the kitchen"], ["de slaapkamer", "the bedroom"],
      ["de badkamer", "the bathroom"], ["de gang", "the hall"], ["de zolder", "the attic"], ["boven", "upstairs"], ["beneden", "downstairs"]]),
    order([(["de", "keuken", "is", "beneden"], "De keuken is beneden.", "The kitchen is downstairs."),
           (["waar", "is", "de", "wc"], "Waar is de wc?", "Where is the toilet?"),
           (["mijn", "huis", "heeft", "drie", "slaapkamers"], "Mijn huis heeft drie slaapkamers.", "My house has three bedrooms.")]),
    say([("Ask where the toilet is.", "Waar is de wc?"), ("Say: The bedroom is upstairs.", "De slaapkamer is boven."),
         ("Ask: How many rooms does your house have?", "Hoeveel kamers heeft je huis?")]),
  ])

# ---------------------------------------------------------------- 3.4
lessons["t3-04"] = dict(number="3.4", nl="Ik wil me graag voorstellen", en="Meeting the neighbors", uitspraak="combinaties",
  goals=["Introduce yourself to a new neighbor", "Invite someone in: Kom binnen! Wil je een kopje koffie?", "Know that -je words are het-words", "Hear the difference between ou and oe"],
  sections=[
    vocab([V("de buurman", "the neighbor (man)", "duh BEWR-mahn"), V("de buurvrouw", "the neighbor (woman)", "duh BEWR-vrow"), V("de buren", "the neighbors", "duh BEW-ruh"),
           V("nieuw · nieuwe", "new", "NEEW · NEE-vuh"), V("de straat", "the street", "duh STRAAHT"),
           V("Ik wil me graag voorstellen.", "I'd like to introduce myself.", "ik VIL muh KHRAAHKH VOHR-stel-luh"),
           V("Kom binnen!", "Come in!", "kom BIN-nuh"), V("thuis", "at home", "TOWS"), V("alleen", "alone · only", "ah-LAYN"),
           V("gezellig", "cozy · fun · nice to be with", "khuh-ZEL-lukh"), V("het kopje", "the cup", "ut KOP-yuh"), V("een beetje", "a little · a bit", "un BAY-tyuh"),
           V("het koekje", "the cookie", "ut KOOK-yuh"), V("de vriend", "the friend · the boyfriend", "duh VREENT"), V("Zeg maar je.", "Just call me je.", "ZEKH maahr YUH")]),
    text("De nieuwe buurman", "The new neighbor", [
      L("Goedemiddag! Ik wil me graag voorstellen. Ik ben Sven, uw nieuwe buurman.", "Good afternoon! I'd like to introduce myself. I'm Sven, your new neighbor.", "Sven"),
      L("O, welkom in de straat! Ik ben Ilse. Zeg maar je. Kom binnen!", "Oh, welcome to the street! I'm Ilse. Just say je. Come in!", "Ilse"),
      L("Dank je!", "Thanks!", "Sven"), L("Wil je een kopje thee?", "Would you like a cup of tea?", "Ilse"), L("Ja, graag.", "Yes, please.", "Sven"),
      L("Met suiker?", "With sugar?", "Ilse"), L("Een beetje, graag.", "A little, please.", "Sven"), L("Wil je ook een koekje?", "Would you like a cookie too?", "Ilse"),
      L("Ja, lekker! Woon jij hier alleen?", "Yes, lovely! Do you live here alone?", "Sven"),
      L("Ja. En jij?", "Yes. And you?", "Ilse"), L("Ik woon samen met mijn vriend Kofi. Hij is nu niet thuis.", "I live together with my boyfriend Kofi. He's not home right now.", "Sven"),
      L("Gezellig! Kom samen een keer koffie drinken.", "How nice! Come over for coffee together some time.", "Ilse")]),
    info("Kennismaken met de buren", "Meeting the neighbors", paragraphs=[
      "In the Netherlands, when you move in, you often ring your neighbors' bell to introduce yourself: Ik wil me graag voorstellen.",
      "Sven starts with u (polite). Ilse says Zeg maar je — 'just call me je'. That's the friendly switch from u to je.",
      "Words that end in -je mean something small, and they are ALWAYS het-words: de kop → het kopje, de koek → het koekje, het huis → het huisje.",
      "gezellig has no English twin: cozy, fun, friendly, nice to be together. You'll hear it every day."],
      examples=[("Kom binnen!", "Come in!"), ("Een kopje koffie, graag.", "A cup of coffee, please."), ("Het is gezellig.", "It's nice and cozy.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Sven is de nieuwe buurman van Ilse.", True, "Sven is Ilse's new neighbor.", "Ja: 'Ik ben Sven, uw nieuwe buurman.'", "Yes, he says so."),
      TF("Sven drinkt koffie.", False, "Sven drinks coffee.", "Nee, hij drinkt thee.", "No, he drinks tea."),
      TF("Sven wil een beetje suiker.", True, "Sven wants a little sugar.", "Ja: 'Een beetje, graag.'", "Yes: 'A little, please.'"),
      TF("Ilse woont alleen.", True, "Ilse lives alone.", "Ja, Ilse woont alleen.", "Yes, Ilse lives alone."),
      TF("Kofi is thuis.", False, "Kofi is at home.", "Nee: 'Hij is nu niet thuis.'", "No: 'He's not home right now.'"),
      TF("Ilse zegt 'u' tegen Sven.", False, "Ilse says 'u' to Sven.", "Nee, Ilse zegt 'Zeg maar je.'", "No, she says 'just call me je'.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ilse is de ___ van Sven.", ["buurvrouw", "buurman", "straat"], 0, "Ilse is Sven's neighbor.", ("Ilse is een vrouw: de buurvrouw.", "Ilse is a woman: buurvrouw.")),
      CH("Ik woon in de Dorpsstraat. Het is een kleine ___.", ["straat", "koekje", "alleen"], 0, "I live on Dorpsstraat. It's a small street.", ("De Dorpsstraat is een straat.", "Dorpsstraat is a street.")),
      CH("Wil je een ___ koffie?", ["kopje", "beetje", "buurman"], 0, "Would you like a cup of coffee?", ("Een kopje koffie = a cup of coffee.", "a cup = een kopje.")),
      CH("Ik wil me graag ___. Ik ben Noa.", ["voorstellen", "nieuw", "thuis"], 0, "I'd like to introduce myself. I'm Noa.", ("Ik wil me graag voorstellen.", "I'd like to introduce myself.")),
      CH("Mijn zus is niet ___. Ze is op school.", ["thuis", "kopje", "gezellig"], 0, "My sister isn't home. She's at school.", ("Niet thuis = not at home.", "not at home = niet thuis.")),
      CH("Met suiker? — Ja, een ___, graag.", ["beetje", "koekje", "nieuwe"], 0, "With sugar? — Yes, a little, please.", ("Een beetje = a little.", "a little = een beetje.")),
      CH("Wij drinken thee en eten een ___.", ["koekje", "straat", "buurman"], 0, "We drink tea and eat a cookie.", ("Bij de thee: een koekje.", "With tea: a cookie."))]),
    choice("De of het?", "De or het?", [
      CH("___ kopje", ["de", "het"], 1, "the cup", ("-je → het", "-je → het")), CH("___ straat", ["de", "het"], 0, "the street", ("De straat.", "de straat")),
      CH("___ koekje", ["de", "het"], 1, "the cookie", ("-je → het", "-je → het")), CH("___ buurman", ["de", "het"], 0, "the neighbor", ("De buurman.", "de buurman")),
      CH("___ meisje", ["de", "het"], 1, "the girl", ("-je → het, ook bij een meisje!", "-je → het, even for a girl!"))]),
    listen("Hoor je /ou/ of /oe/?", "Do you hear ou or oe?", [
      ("blauw", OUOE, 0), ("koekje", OUOE, 1), ("vrouw", OUOE, 0), ("goed", OUOE, 1), ("oud", OUOE, 0), ("moeder", OUOE, 1), ("buurvrouw", OUOE, 0), ("boek", OUOE, 1)],
      "ou (and au) sound like 'ow' in English 'how'; oe sounds like 'oo' in 'book' or 'food'."),
    order([(["ik", "wil", "me", "graag", "voorstellen"], "Ik wil me graag voorstellen.", "I'd like to introduce myself."),
           (["wil", "je", "een", "kopje", "thee"], "Wil je een kopje thee?", "Would you like a cup of tea?"),
           (["ik", "woon", "niet", "alleen"], "Ik woon niet alleen.", "I don't live alone.")]),
    say([("Introduce yourself to a new neighbor (you're Sam).", "Ik wil me graag voorstellen. Ik ben Sam."), ("Invite someone in.", "Kom binnen!"),
         ("Offer a cup of coffee.", "Wil je een kopje koffie?"), ("Answer: a little sugar, please.", "Een beetje suiker, graag.")]),
  ])

# ---------------------------------------------------------------- 3.5
lessons["t3-05"] = dict(number="3.5", nl="De meubels", en="Furniture",
  goals=["Name the furniture: de tafel, de stoel, de bank, de kast, het bed …", "Say where things are with staan: De bank staat in de woonkamer", "Make plurals: stoel → stoelen"],
  sections=[
    vocab([V("de meubels", "the furniture", "duh MUR-buls"), V("de tafel", "the table", "duh TAAH-ful"), V("de stoel · de stoelen", "the chair · the chairs", "duh STOOL · duh STOO-luh"),
           V("de bank", "the couch", "duh BAHNK", "also: the bank (money)"), V("de lamp", "the lamp", "duh LAHMP"), V("de televisie · de tv", "the television · the TV", "duh tay-luh-VEE-zee · duh tay-VAY"),
           V("de kast", "the cupboard · the closet", "duh KAHST"), V("het bed", "the bed", "ut BET"), V("de douche", "the shower", "duh DOOSH"), V("het bad", "the bathtub", "ut BAHT"),
           V("staan · het staat", "to stand · it stands", "STAAHN · ut STAAHT")]),
    info("Waar staat de bank?", "Where is the couch?", paragraphs=[
      "Dutch says furniture 'stands': De bank staat in de woonkamer = The couch is in the living room. Waar staat de tafel? = Where is the table?",
      "staan is irregular: ik sta, jij staat, hij staat, wij staan.",
      "More than one: most words get -en (de stoel → de stoelen, de lamp → de lampen, de kast → de kasten, het bed → de bedden). Words in -el, -er get -s (de tafel → de tafels, het meubel → de meubels)."],
      examples=[("De tafel staat in de keuken.", "The table is in the kitchen."), ("Het bed staat in de slaapkamer.", "The bed is in the bedroom."), ("In de keuken staan vier stoelen.", "There are four chairs in the kitchen.")]),
    text("Mijn kamer", "My room", [
      L("Ik ben Fleur. Ik studeer in Groningen.", "I'm Fleur. I study in Groningen."), L("Ik woon op een kamer in een groot huis.", "I live in a rented room in a big house."),
      L("In mijn kamer staan een bed, een tafel en twee stoelen.", "In my room there's a bed, a table and two chairs."),
      L("De kast is klein. Ik heb geen bank.", "The closet is small. I don't have a couch."), L("Mijn lamp staat op de tafel.", "My lamp is on the table."),
      L("De keuken en de douche zijn beneden.", "The kitchen and the shower are downstairs."), L("Een bad heb ik niet.", "I don't have a bathtub.")]),
    info("Op kamers wonen", "Living in a student room", paragraphs=[
      "Many Dutch students live op kamers: they rent one room (een kamer) in a shared house and share the keuken, douche and wc with housemates."]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Fleur woont in een flat.", False, "Fleur lives in an apartment.", "Nee, ze woont op een kamer in een groot huis.", "No, she rents a room in a big house."),
      TF("In haar kamer staan twee stoelen.", True, "There are two chairs in her room.", "Ja: een bed, een tafel en twee stoelen.", "Yes: a bed, a table and two chairs."),
      TF("Fleur heeft een bank.", False, "Fleur has a couch.", "Nee: 'Ik heb geen bank.'", "No: 'I don't have a couch.'"),
      TF("De lamp staat op de tafel.", True, "The lamp is on the table.", "Ja, op de tafel.", "Yes, on the table."),
      TF("De douche is in haar kamer.", False, "The shower is in her room.", "Nee, de douche is beneden.", "No, the shower is downstairs.")]),
    choice("Kies het goede antwoord", "Choose the right answer", [
      CH("Waar zit je op?", ["een stoel", "een lamp", "een kast"], 0, "What do you sit on?", ("Op een stoel zit je.", "You sit on a chair.")),
      CH("Waar kijk je naar?", ["de douche", "de televisie", "het bed"], 1, "What do you watch?", ("Je kijkt naar de televisie.", "You watch television.")),
      CH("Wat staat niet in een slaapkamer?", ["het bed", "de kast", "het bad"], 2, "What's not in a bedroom?", ("Het bad staat in de badkamer.", "The bathtub is in the bathroom.")),
      CH("Wat zijn een kast en een bed?", ["kamers", "meubels", "deuren"], 1, "What are a closet and a bed?", ("Een kast en een bed zijn meubels.", "They're furniture.")),
      CH("Wat staat in de keuken?", ["een tafel", "een bad", "een bed"], 0, "What's in the kitchen?", ("In de keuken staat een tafel.", "A table is in the kitchen."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik slaap in mijn ___.", ["bed", "bank", "kast"], 0, "I sleep in my bed.", ("Slapen doe je in bed.", "You sleep in bed.")),
      CH("Wij eten aan de ___.", ["tafel", "douche", "lamp"], 0, "We eat at the table.", ("Eten aan de tafel.", "Eating at the table.")),
      CH("Ik zit op de ___ en kijk naar de tv.", ["bank", "kast", "deur"], 0, "I sit on the couch and watch TV.", ("Op de bank zitten = sitting on the couch.", "sitting on the couch = op de bank.")),
      CH("Waar zijn de kopjes? In de ___ in de keuken.", ["kast", "douche", "stoel"], 0, "Where are the cups? In the cupboard in the kitchen.", ("Kopjes staan in de kast.", "Cups go in the cupboard.")),
      CH("Ik zit in ___. Het water is warm.", ["het bad", "de lamp", "de tafel"], 0, "I'm in the bathtub. The water is warm.", ("In het bad zit je in het water.", "In the tub you sit in water.")),
      CH("De bank ___ in de woonkamer.", ["staat", "staan", "sta"], 0, "The couch is in the living room.", ("De bank = hij → staat", "the couch = it → staat")),
      CH("In de keuken ___ vier stoelen.", ["staat", "staan", "sta"], 1, "There are four chairs in the kitchen.", ("Vier stoelen → staan", "four chairs → staan"))]),
    match("Zoek bij elkaar", "Find the pairs", [["de tafel", "the table"], ["de stoel", "the chair"], ["de bank", "the couch"], ["de lamp", "the lamp"],
      ["de kast", "the closet"], ["het bed", "the bed"], ["de douche", "the shower"], ["het bad", "the bathtub"]]),
    spell([("meubels", "furniture"), ("tafel", "table"), ("bank", "couch"), ("kast", "cupboard"), ("douche", "shower"), ("lamp", "lamp")]),
    say([("Say: The couch is in the living room.", "De bank staat in de woonkamer."), ("Ask: Where is the table?", "Waar staat de tafel?"),
         ("Say: I don't have a bathtub.", "Ik heb geen bad.")]),
  ])

# ---------------------------------------------------------------- 3.6
WOON = [["", "wonen", "spreken"], ["ik", "woon", "spreek"], ["jij · je", "woont", "spreekt"], ["vraag · question", "woon jij?", "spreek jij?"],
        ["u", "woont", "spreekt"], ["hij · zij · het", "woont", "spreekt"], ["wij · jullie · zij", "wonen", "spreken"]]
lessons["t3-06"] = dict(number="3.6", nl="Ik woon, wij wonen", en="Verbs with a long vowel: ik woon, wij wonen",
  goals=["Make the ik-form of verbs like wonen, spreken and maken", "Know when to write o or oo, e or ee, a or aa", "Say which languages you speak"],
  sections=[
    vocab([V("wonen · ik woon", "to live · I live", "VOH-nuh · ik VOHN"), V("spreken · ik spreek", "to speak · I speak", "SPRAY-kuh · ik SPRAYK"),
           V("maken · ik maak", "to make · I make", "MAAH-kuh · ik MAAHK"), V("leren · ik leer", "to learn · I learn", "LAY-ruh · ik LAYR"),
           V("horen · ik hoor", "to hear · I hear", "HOH-ruh · ik HOHR"), V("de taal · de talen", "the language · the languages", "duh TAAHL · duh TAAH-luh"),
           V("Engels", "English", "ENG-uls"), V("Duits", "German", "DOWTS"), V("Frans", "French", "FRAHNS"), V("Spaans", "Spanish", "SPAAHNS"),
           V("Arabisch", "Arabic", "ah-RAAH-bees"), V("nog niet", "not yet", "NOKH NEET")]),
    info("Ik woon, wij wonen", "Long vowel: two letters in the ik-form", tableNl=True, table=WOON, paragraphs=[
      "wo-nen: the o is long, and at the end of a syllable one o is enough. In the ik-form a consonant comes after it (woon), so you write it twice: oo.",
      "wonen → ik woon · spreken → ik spreek · maken → ik maak · leren → ik leer · horen → ik hoor.",
      "jij woont, hij spreekt: still two letters. wij wonen, wij spreken: back to one.",
      "Short vowel (3.2): two consonants in the verb → one in the ik-form (zeggen → zeg). Long vowel: one letter in the verb → two in the ik-form (wonen → woon)."],
      examples=[("Ik woon in Utrecht.", "I live in Utrecht."), ("Spreek jij Engels?", "Do you speak English?"), ("Wij maken de opdracht.", "We're doing the exercise.")]),
    text("Welke talen spreek jij?", "Which languages do you speak?", [
      L("Hoi! Waar woon jij?", "Hi! Where do you live?", "Hanna"), L("Ik woon in Utrecht. En jij?", "I live in Utrecht. And you?", "Kofi"),
      L("Ik woon ook in Utrecht, maar ik kom uit Duitsland.", "I live in Utrecht too, but I'm from Germany.", "Hanna"),
      L("Dus je spreekt Duits?", "So you speak German?", "Kofi"), L("Ja, en een beetje Frans. Welke talen spreek jij?", "Yes, and a little French. Which languages do you speak?", "Hanna"),
      L("Ik kom uit Ghana. Ik spreek Engels en Twi.", "I'm from Ghana. I speak English and Twi.", "Kofi"), L("En Nederlands?", "And Dutch?", "Hanna"),
      L("Ik leer Nederlands. Ik spreek het nog niet goed!", "I'm learning Dutch. I don't speak it well yet!", "Kofi")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Kofi woont in Utrecht.", True, "Kofi lives in Utrecht.", "Ja: 'Ik woon in Utrecht.'", "Yes: 'I live in Utrecht.'"),
      TF("Hanna komt uit Frankrijk.", False, "Hanna is from France.", "Nee, Hanna komt uit Duitsland.", "No, Hanna is from Germany."),
      TF("Hanna spreekt een beetje Frans.", True, "Hanna speaks a little French.", "Ja: 'Ja, en een beetje Frans.'", "Yes: 'and a little French.'"),
      TF("Kofi spreekt Engels.", True, "Kofi speaks English.", "Ja: Engels en Twi.", "Yes: English and Twi."),
      TF("Kofi spreekt al goed Nederlands.", False, "Kofi already speaks Dutch well.", "Nee: 'Ik spreek het nog niet goed!'", "No: 'I don't speak it well yet!'")]),
    choice("Vul in: o of oo?", "Fill in: o or oo?", [
      CH("Femke w_nt in een flat.", ["o", "oo"], 1, "Femke lives in an apartment.", ("woont: na de oo komt nt → oo.", "woont: a consonant follows → oo.")),
      CH("Ik w_n in Leiden.", ["o", "oo"], 1, "I live in Leiden.", ("ik woon → oo.", "ik woon → oo.")),
      CH("Wij w_nen in een klein huis.", ["o", "oo"], 0, "We live in a small house.", ("wo-nen: o aan het eind van een klankgroep.", "wo-nen: one o at the end of a syllable.")),
      CH("Mijn zus w_nt in Spanje.", ["o", "oo"], 1, "My sister lives in Spain.", ("woont → oo.", "woont → oo.")),
      CH("Jullie w_nen in Delft.", ["o", "oo"], 0, "You live in Delft.", ("wo-nen → o.", "wo-nen → o.")),
      CH("Ik h_r je niet.", ["o", "oo"], 1, "I can't hear you.", ("ik hoor → oo.", "ik hoor → oo."))]),
    conj([("Ik ___ Engels.", "spreken", "spreek", "I speak English.", "ik → spreek (ee)", "ik → spreek (ee)"),
          ("Mijn buurman ___ Arabisch.", "spreken", "spreekt", "My neighbor speaks Arabic.", "mijn buurman = hij → spreek + t", "my neighbor = he → spreek + t"),
          ("Wij ___ in een groot huis.", "wonen", "wonen", "We live in a big house.", "wij → wonen", "wij → wonen"),
          ("Waar ___ jij?", "wonen", "woon", "Where do you live?", "Vraag: woon jij — zonder t.", "Question: woon jij — the t falls off."),
          ("Ik ___ de opdracht.", "maken", "maak", "I'm doing the exercise.", "ik → maak (aa)", "ik → maak (aa)"),
          ("Zij ___ Nederlands op school.", "leren", "leert", "She's learning Dutch at school.", "zij → leer + t", "she → leer + t"),
          ("Jullie ___ goed Frans.", "spreken", "spreken", "You speak French well.", "jullie → spreken", "jullie → spreken"),
          ("Ik ___ de docent niet.", "horen", "hoor", "I can't hear the teacher.", "ik → hoor (oo)", "ik → hoor (oo)")]),
    match("Welke taal?", "Which language?", [["Engels", "English"], ["Duits", "German"], ["Frans", "French"], ["Spaans", "Spanish"], ["Arabisch", "Arabic"], ["Nederlands", "Dutch"]]),
    order([(["ik", "spreek", "een", "beetje", "Nederlands"], "Ik spreek een beetje Nederlands.", "I speak a little Dutch."),
           (["welke", "talen", "spreek", "jij"], "Welke talen spreek jij?", "Which languages do you speak?"),
           (["wij", "wonen", "in", "een", "flat"], "Wij wonen in een flat.", "We live in an apartment.")]),
    say([("Say: I speak English and a little Dutch.", "Ik spreek Engels en een beetje Nederlands."), ("Ask: Do you speak English?", "Spreek jij Engels?"),
         ("Say: I'm learning Dutch.", "Ik leer Nederlands.")]),
  ])

# ---------------------------------------------------------------- 3.7
KL = [("rood", "red", "ROHT"), ("oranje", "orange", "oh-RAHN-yuh"), ("geel", "yellow", "KHAYL"), ("groen", "green", "KHROON"), ("blauw", "blue", "BLOW"),
      ("paars", "purple", "PAAHRS"), ("roze", "pink", "RAW-zuh"), ("wit", "white", "VIT"), ("zwart", "black", "ZVAHRT"), ("grijs", "gray", "KHREYS"), ("bruin", "brown", "BROWN")]
lessons["t3-07"] = dict(number="3.7", nl="De kleuren", en="Colors",
  goals=["Name eleven colors", "Ask and answer: Welke kleur is de bank? De bank is blauw.", "See when a color gets an -e: de blauwe bank"],
  sections=[
    vocab([V("de kleur", "the color", "duh KLUR")] + [V(n, e, s) for n, e, s in KL] + [V("Welke kleur is …?", "What color is …?", "VEL-kuh KLUR is"),
           V("mijn lievelingskleur", "my favorite color", "mein LEE-vuh-lings-klur")], title="Kleuren", en="Colors"),
    text("Mijn kamer", "My room", [
      L("Mijn kamer heeft veel kleuren.", "My room has lots of colors.", "Joris"), L("De muren zijn wit.", "The walls are white.", "Joris"),
      L("Mijn bed is groen en de kast is zwart.", "My bed is green and the closet is black.", "Joris"), L("Ik heb een rode bank en een gele lamp.", "I have a red couch and a yellow lamp.", "Joris"),
      L("De deur is blauw.", "The door is blue.", "Joris"), L("Mijn lievelingskleur is paars. Maar ik heb niets paars!", "My favorite color is purple. But I don't have anything purple!", "Joris")]),
    info("De bank is blauw — de blauwe bank", "When does a color get -e?", paragraphs=[
      "After is/zijn the color stays the same: De bank is blauw. De stoelen zijn zwart.",
      "Before a word it usually gets -e: de blauwe bank, een blauwe bank, de zwarte stoelen.",
      "Not with een + a het-word: een wit bed, een groen huis (but: het witte bed).",
      "Spelling follows the vowel rules: rood → rode, geel → gele (long, one letter), wit → witte (short, double t). Oranje and roze never change.",
      "Oranje is the color of the Dutch royal family and the national teams — on Koningsdag (King's Day, 27 April) the whole country wears orange."],
      examples=[("Welke kleur is de bank?", "What color is the couch?"), ("Ik heb een rode fiets.", "I have a red bike."), ("Het huis heeft een groene deur.", "The house has a green door.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De muren van Joris zijn wit.", True, "Joris's walls are white.", "Ja: 'De muren zijn wit.'", "Yes: 'The walls are white.'"),
      TF("Het bed is zwart.", False, "The bed is black.", "Nee, het bed is groen. De kast is zwart.", "No, the bed is green; the closet is black."),
      TF("Joris heeft een rode bank.", True, "Joris has a red couch.", "Ja, een rode bank.", "Yes, a red couch."),
      TF("De lamp is blauw.", False, "The lamp is blue.", "Nee, de lamp is geel.", "No, the lamp is yellow."),
      TF("Zijn lievelingskleur is paars.", True, "His favorite color is purple.", "Ja, paars.", "Yes, purple.")]),
    listen("Welke kleur hoor je?", "Which color do you hear?", [
      ("rood", ["rood", "roze", "oranje"], 0), ("geel", ["groen", "geel", "grijs"], 1), ("bruin", ["blauw", "bruin", "grijs"], 1),
      ("zwart", ["wit", "zwart", "paars"], 1), ("paars", ["paars", "roze", "rood"], 0), ("grijs", ["groen", "geel", "grijs"], 2), ("roze", ["rood", "roze", "oranje"], 1)]),
    match("Zoek bij elkaar", "Find the pairs", [[n, e] for n, e, _ in KL[:8]]),
    choice("Welke kleur?", "Which color?", [
      CH("Melk is …", ["wit", "zwart", "groen"], 0, "Milk is …", ("Melk is wit.", "Milk is white.")),
      CH("Gras in de tuin is …", ["paars", "groen", "roze"], 1, "Grass in the garden is …", ("Gras is groen.", "Grass is green.")),
      CH("Blauw + rood = …", ["oranje", "paars", "bruin"], 1, "Blue + red = …", ("Blauw en rood samen: paars.", "Blue and red make purple.")),
      CH("Rood + wit = …", ["roze", "grijs", "geel"], 0, "Red + white = …", ("Rood en wit samen: roze.", "Red and white make pink.")),
      CH("Zwart + wit = …", ["bruin", "grijs", "blauw"], 1, "Black + white = …", ("Zwart en wit samen: grijs.", "Black and white make gray.")),
      CH("Geel + blauw = …", ["groen", "rood", "oranje"], 0, "Yellow + blue = …", ("Geel en blauw samen: groen.", "Yellow and blue make green.")),
      CH("Op Koningsdag dragen veel mensen …", ["oranje", "grijs", "bruin"], 0, "On King's Day many people wear …", ("Oranje! De kleur van Nederland.", "Orange — the Dutch color."))]),
    choice("Met of zonder -e?", "With or without -e?", [
      CH("De bank is ___.", ["blauw", "blauwe"], 0, "The couch is blue.", ("Na is: geen -e.", "After is: no -e.")),
      CH("Ik heb een ___ fiets.", ["rood", "rode"], 1, "I have a red bike.", ("Voor een de-woord: rode (één o).", "Before a de-word: rode (one o).")),
      CH("Wij hebben een ___ huis.", ["groen", "groene"], 0, "We have a green house.", ("een + het-woord: geen -e.", "een + het-word: no -e.")),
      CH("De ___ stoelen staan in de keuken.", ["zwart", "zwarte"], 1, "The black chairs are in the kitchen.", ("de + kleur + woord: -e.", "de + color + word: -e.")),
      CH("Het bed is ___.", ["wit", "witte"], 0, "The bed is white.", ("Na is: geen -e.", "After is: no -e.")),
      CH("Ik zie een ___ lamp.", ["oranje", "oranjee"], 0, "I see an orange lamp.", ("Oranje verandert nooit.", "Oranje never changes."))]),
    spell([("rood", "red"), ("geel", "yellow"), ("blauw", "blue"), ("zwart", "black"), ("grijs", "gray"), ("oranje", "orange")], "Maak goede woorden met de letters", "Make the right words with the letters"),
    say([("Ask what color the couch is.", "Welke kleur is de bank?"), ("Say your favorite color is blue.", "Mijn lievelingskleur is blauw."),
         ("Say: My bike is black.", "Mijn fiets is zwart.")]),
  ])

# ---------------------------------------------------------------- 3.8
lessons["t3-08"] = dict(number="3.8", nl="De buurt", en="The neighborhood",
  goals=["Talk about where you live: in een stad, in een dorp", "Describe your neighborhood: veel winkels, een mooi park", "Say: Er zijn veel winkels."],
  sections=[
    vocab([V("de buurt", "the neighborhood", "duh BEWRT"), V("de stad", "the city · the town", "duh STAHT"), V("het dorp", "the village", "ut DORP"),
           V("het park", "the park", "ut PAHRK"), V("de winkel · de winkels", "the shop · the shops", "duh VIN-kul · duh VIN-kuls"),
           V("hoog", "high · tall", "HOHKH"), V("de verdieping", "the floor · the story", "duh vur-DEE-ping"), V("de lift", "the elevator", "duh LIFT"),
           V("de trap", "the stairs", "duh TRAHP"), V("veel", "a lot · many", "VAYL"), V("weinig", "little · few", "VEY-nukh"),
           V("mooi · mooie", "beautiful · pretty", "MOY · MOY-uh"), V("aardig", "nice · kind", "AAHR-dukh"), V("heel", "very", "HAYL"),
           V("Er zijn veel winkels.", "There are a lot of shops.", "ur ZEYN VAYL VIN-kuls")]),
    text("Waar woon jij?", "Where do you live?", [
      L("Ik woon in Rotterdam. Rotterdam is een grote stad.", "I live in Rotterdam. Rotterdam is a big city.", "Dewi"),
      L("Mijn flat is heel hoog: twintig verdiepingen!", "My apartment building is very tall: twenty floors!", "Dewi"),
      L("Ik ga met de lift naar boven.", "I take the elevator up.", "Dewi"), L("In mijn buurt zijn veel winkels.", "There are a lot of shops in my neighborhood.", "Dewi"),
      L("Ik woon in een dorp. Mijn dorp is klein.", "I live in a village. My village is small.", "Bram"),
      L("Er zijn weinig winkels, maar er is een mooi park.", "There are few shops, but there's a beautiful park.", "Bram"),
      L("Mijn huis heeft een trap naar de zolder.", "My house has stairs to the attic.", "Bram"), L("De buren zijn heel aardig.", "The neighbors are very nice.", "Bram")]),
    info("Er is · er zijn", "There is · there are", paragraphs=[
      "er is = there is (one thing): Er is een park. — er zijn = there are (more things): Er zijn veel winkels.",
      "Question: Is er een park? Zijn er veel winkels?",
      "veel = a lot, many, much · weinig = few, little. mooi gets -e like a color: een mooi park (het park), een mooie stad (de stad)."],
      examples=[("Er is een school in mijn straat.", "There's a school on my street."), ("Zijn er veel winkels in je buurt?", "Are there many shops in your neighborhood?")]),
    choice("Wie zegt het?", "Who says it?", [
      CH("Ik woon in een dorp.", ["Dewi", "Bram"], 1, "I live in a village.", ("Bram woont in een dorp.", "Bram lives in a village.")),
      CH("Ik ga met de lift naar boven.", ["Dewi", "Bram"], 0, "I take the elevator up.", ("Dewi woont in een hoge flat.", "Dewi lives in a tall building.")),
      CH("Er zijn veel winkels.", ["Dewi", "Bram"], 0, "There are a lot of shops.", ("In de stad van Dewi zijn veel winkels.", "Dewi's city has many shops.")),
      CH("Er is een mooi park.", ["Dewi", "Bram"], 1, "There's a beautiful park.", ("In het dorp van Bram is een park.", "Bram's village has a park.")),
      CH("De buren zijn heel aardig.", ["Dewi", "Bram"], 1, "The neighbors are very nice.", ("Dat zegt Bram.", "Bram says that."))]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Rotterdam is een klein dorp.", False, "Rotterdam is a small village.", "Nee, Rotterdam is een grote stad.", "No, it's a big city."),
      TF("De flat van Dewi heeft twintig verdiepingen.", True, "Dewi's building has twenty floors.", "Ja: twintig verdiepingen!", "Yes: twenty floors!"),
      TF("In het dorp van Bram zijn veel winkels.", False, "There are a lot of shops in Bram's village.", "Nee, er zijn weinig winkels.", "No, there are few shops."),
      TF("Bram heeft een zolder.", True, "Bram has an attic.", "Ja, een trap naar de zolder.", "Yes, stairs to the attic.")]),
    choice("Welk woord past niet?", "Which word doesn't belong?", [
      CH(None, ["de winkel", "het park", "de school", "het bed"], 3, None, ("Winkel, park, school: in de buurt. Een bed staat in huis.", "Shop, park, school: in the neighborhood. A bed is inside.")),
      CH(None, ["de lift", "de trap", "de verdieping", "de koffie"], 3, None, ("Lift, trap, verdieping: in een flat.", "Elevator, stairs, floor: in a building.")),
      CH(None, ["rood", "groen", "hoog", "blauw"], 2, None, ("Hoog is geen kleur.", "Hoog (tall) isn't a color.")),
      CH(None, ["de stad", "het dorp", "de keuken", "de buurt"], 2, None, ("De keuken is een kamer, geen plaats.", "A kitchen is a room, not a place to live.")),
      CH(None, ["de buurman", "de buurvrouw", "de buren", "de douche"], 3, None, ("Een douche is geen persoon.", "A shower isn't a person."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Mijn oma loopt niet graag. Ze neemt de ___.", ["lift", "park", "dorp"], 0, "My grandma doesn't like walking. She takes the elevator.", ("Niet lopen: de lift.", "No walking: the elevator.")),
      CH("Een ___ is kleiner dan een stad.", ["dorp", "flat", "trap"], 0, "A village is smaller than a city.", ("Een dorp is klein.", "A village is small.")),
      CH("In de stad zijn ___ mensen.", ["veel", "weinig", "hoog"], 0, "There are a lot of people in the city.", ("Een stad: veel mensen.", "A city: a lot of people.")),
      CH("Mijn buurvrouw zegt altijd hallo. Ze is heel ___.", ["aardig", "hoog", "weinig"], 0, "My neighbor always says hello. She's very nice.", ("Altijd hallo zeggen: aardig.", "Always saying hello: nice.")),
      CH("Mijn flat heeft maar drie verdiepingen. Hij is niet ___.", ["hoog", "mooi", "aardig"], 0, "My building only has three floors. It isn't tall.", ("Weinig verdiepingen: niet hoog.", "Few floors: not tall.")),
      CH("Ik neem de ___ naar boven. Ik loop graag.", ["trap", "lift", "winkel"], 0, "I take the stairs up. I like walking.", ("Lopen: de trap.", "Walking up: the stairs."))]),
    match("Zoek bij elkaar", "Find the pairs", [["de buurt", "the neighborhood"], ["de stad", "the city"], ["het dorp", "the village"], ["de winkels", "the shops"],
      ["de lift", "the elevator"], ["de trap", "the stairs"], ["hoog", "tall"], ["aardig", "nice"]]),
    say([("Say: I live in a city.", "Ik woon in een stad."), ("Ask: Are there many shops in your neighborhood?", "Zijn er veel winkels in je buurt?"),
         ("Say: My neighbors are very nice.", "Mijn buren zijn heel aardig.")]),
  ])

# ---------------------------------------------------------------- 3.9
ORD = [("eerste", "1e", "first", "AYR-stuh"), ("tweede", "2e", "second", "TVAY-duh"), ("derde", "3e", "third", "DER-duh"), ("vierde", "4e", "fourth", "VEER-duh"),
       ("vijfde", "5e", "fifth", "VEYF-duh"), ("zesde", "6e", "sixth", "ZES-duh"), ("zevende", "7e", "seventh", "ZAY-vun-duh"), ("achtste", "8e", "eighth", "AHKHT-stuh"),
       ("negende", "9e", "ninth", "NAY-khun-duh"), ("tiende", "10e", "tenth", "TEEN-duh")]
lessons["t3-09"] = dict(number="3.9", nl="Eerste, tweede, derde", en="First, second, third",
  goals=["Count in order: eerste, tweede, derde … tiende", "Say on which floor you live — and know the Dutch floors start at 0", "Use the order of days and months: maandag is de eerste dag"],
  sections=[
    info("Eerste, tweede, derde …", "Ordinal numbers", tableNl=True, table=[["", ""]] + [[o[1], o[0]] for o in ORD],
      paragraphs=["Most add -de: twee → tweede, vier → vierde, tien → tiende. Three are different: eerste (1e), derde (3e), achtste (8e).",
                  "From 20 on you add -ste: twintigste (20e), dertigste (30e).",
                  "You write them with a small e: 1e, 2e, 3e."],
      examples=[("Hij woont op de zevende verdieping.", "He lives on the seventh floor."), ("Januari is de eerste maand van het jaar.", "January is the first month of the year.")]),
    vocab([V(n, f"{s} · {e}", say) for n, s, e, say in ORD] + [V("de begane grond", "the ground floor", "duh buh-KHAAH-nuh KHRONT"),
           V("Op welke verdieping woon je?", "Which floor do you live on?", "op VEL-kuh vur-DEE-ping VOHN yuh")], title="Tellen in volgorde", en="Counting in order"),
    info("Let op: de verdiepingen!", "Watch out: the floors!", paragraphs=[
      "In the Netherlands the street level is de begane grond (the ground floor). De eerste verdieping is one floor UP — in the US you'd call that the 2nd floor!",
      "So 'Ik woon op de derde verdieping' means three floors above the street: the 4th floor in American terms.",
      "And the Dutch week starts on Monday: maandag is de eerste dag van de week, zondag de zevende."]),
    text("In de lift", "In the elevator", [
      L("Goedemorgen! Welke verdieping?", "Good morning! Which floor?", "Fleur"), L("De zevende, graag. En jij?", "The seventh, please. And you?", "Kofi"),
      L("Ik woon op de tweede.", "I live on the second.", "Fleur"), L("Dus jij bent mijn nieuwe buurvrouw niet. Die woont op de zevende.", "So you're not my new neighbor. She lives on the seventh.", "Kofi"),
      L("Nee, maar mijn zus woont op de zevende! Nummer 72.", "No, but my sister lives on the seventh! Number 72.", "Fleur"),
      L("O! Dan is zij mijn nieuwe buurvrouw. Ik woon op nummer 71.", "Oh! Then she is my new neighbor. I live at number 71.", "Kofi")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Kofi woont op de zevende verdieping.", True, "Kofi lives on the seventh floor.", "Ja: 'De zevende, graag.'", "Yes: 'The seventh, please.'"),
      TF("Fleur woont op de tweede verdieping.", True, "Fleur lives on the second floor.", "Ja: 'Ik woon op de tweede.'", "Yes: 'I live on the second.'"),
      TF("Fleur is de nieuwe buurvrouw van Kofi.", False, "Fleur is Kofi's new neighbor.", "Nee, de zus van Fleur is zijn nieuwe buurvrouw.", "No, Fleur's sister is."),
      TF("De zus van Fleur woont op nummer 71.", False, "Fleur's sister lives at number 71.", "Nee, op nummer 72. Kofi woont op 71.", "No, at 72. Kofi lives at 71.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Maart is de ___ maand van het jaar.", ["eerste", "tweede", "derde"], 2, "March is the … month of the year.", ("Maart is maand 3: de derde.", "March = month 3: derde.")),
      CH("Vrijdag is de ___ dag van de week.", ["vierde", "vijfde", "zesde"], 1, "Friday is the … day of the week.", ("ma 1, di 2, wo 3, do 4, vr 5: de vijfde.", "Mon 1 … Fri 5: vijfde.")),
      CH("Juni is de ___ maand van het jaar.", ["zesde", "zevende", "achtste"], 0, "June is the … month of the year.", ("Juni is maand 6: de zesde.", "June = month 6: zesde.")),
      CH("Zaterdag is de ___ dag van de week.", ["vierde", "vijfde", "zesde"], 2, "Saturday is the … day of the week.", ("Zaterdag is dag 6: de zesde.", "Saturday = day 6: zesde.")),
      CH("September is de ___ maand van het jaar.", ["achtste", "negende", "tiende"], 1, "September is the … month of the year.", ("September is maand 9: de negende.", "September = month 9: negende.")),
      CH("Zondag is de ___ dag van de week.", ["zesde", "zevende", "eerste"], 1, "Sunday is the … day of the week.", ("In Nederland: zondag is dag 7.", "In the Netherlands Sunday is day 7: zevende."))]),
    listen("Wat hoor je?", "What do you hear?", [
      ("zesde", ["6e", "7e", "8e"], 0), ("achtste", ["7e", "8e", "9e"], 1), ("derde", ["2e", "3e", "4e"], 1), ("vijfde", ["4e", "5e", "6e"], 1),
      ("eerste", ["1e", "2e", "3e"], 0), ("negende", ["7e", "9e", "10e"], 1)]),
    choice("Wat komt erna?", "What comes next?", [
      CH("eerste, tweede, ___", ["derde", "drieste", "driede"], 0, "first, second, …", ("3e = derde.", "3rd = derde.")),
      CH("zesde, zevende, ___", ["achtde", "achtste", "achste"], 1, "sixth, seventh, …", ("8e = achtste.", "8th = achtste.")),
      CH("vierde, vijfde, ___", ["zesde", "zeste", "zesste"], 0, "fourth, fifth, …", ("6e = zesde.", "6th = zesde.")),
      CH("achtste, negende, ___", ["tienste", "tiende", "tiendste"], 1, "eighth, ninth, …", ("10e = tiende.", "10th = tiende."))]),
    say([("Say you live on the second floor.", "Ik woon op de tweede verdieping."), ("Say: Monday is the first day of the week.", "Maandag is de eerste dag van de week."),
         ("In the elevator, ask for the third floor.", "De derde, graag.")]),
  ])

# ---------------------------------------------------------------- 3.10
lessons["t3-10"] = dict(number="3.10", nl="Te huur", en="For rent",
  goals=["Read a simple rental ad: plaats, aantal kamers, prijs", "Say prices with honderd: zevenhonderdvijftig euro", "Use zoeken, huren, druk, rustig, zonder"],
  sections=[
    vocab([V("zoeken · ik zoek", "to look for · I look for", "ZOO-kuh · ik ZOOK"), V("huren · ik huur", "to rent · I rent", "HEW-ruh · ik HEWR"),
           V("te huur", "for rent", "tuh HEWR"), V("de huur", "the rent", "duh HEWR"), V("de prijs", "the price", "duh PREYS"), V("per maand", "per month · a month", "per MAAHNT"),
           V("het aantal", "the number (of)", "ut AAHN-tahl"), V("de plaats", "the place · the town", "duh PLAAHTS"), V("zonder", "without", "ZON-dur"),
           V("nu", "now", "NEW"), V("druk", "busy · crowded", "DRUHK"), V("rustig", "quiet · calm", "RUHS-tukh"), V("het internet", "the internet", "ut IN-tur-net"),
           V("honderd", "a hundred", "HON-durt"), V("nog", "still", "NOKH")]),
    info("Honderd", "Hundreds", tableNl=True, table=[["", ""], ["100", "honderd"], ["200", "tweehonderd"], ["450", "vierhonderdvijftig"], ["750", "zevenhonderdvijftig"],
      ["900", "negenhonderd"], ["1000", "duizend"]], paragraphs=[
      "Just like English, but in one word and without 'one': 100 = honderd (not 'één honderd').",
      "Prices: € 750,- per maand = zevenhonderdvijftig euro per maand. The ,- means 'no cents'. Dutch uses a comma for cents: € 7,50 = zeven euro vijftig."]),
    text("Fleur zoekt een flat", "Fleur is looking for an apartment", [
      L("Fleur woont nu in een dorp.", "Fleur lives in a village now."), L("Het dorp is heel rustig, maar er zijn weinig winkels.", "The village is very quiet, but there are few shops."),
      L("Fleur wil in de stad wonen.", "Fleur wants to live in the city."), L("Ze zoekt een flat te huur in Utrecht.", "She's looking for an apartment for rent in Utrecht."),
      L("Op internet ziet ze een flat met twee kamers.", "On the internet she sees an apartment with two rooms."),
      L("De flat heeft geen balkon, maar wel een lift.", "The apartment has no balcony, but it does have an elevator."),
      L("De huur is negenhonderd euro per maand.", "The rent is nine hundred euros a month."),
      L("Fleur belt: 'Goedemiddag, is de flat nog te huur?'", "Fleur calls: 'Good afternoon, is the apartment still for rent?'")]),
    info("TE HUUR", "FOR RENT", tableNl=True, table=[["", ""], ["Plaats", "Utrecht"], ["Straat", "Lindelaan 18"], ["Verdieping", "3e"], ["Aantal kamers", "2"],
      ["Prijs", "€ 900,- per maand"], ["Balkon", "nee"], ["Lift", "ja"], ["Internet", "ja"]], paragraphs=["The ad Fleur finds (a made-up street)."]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Fleur woont nu in de stad.", False, "Fleur lives in the city now.", "Nee, ze woont nu in een dorp.", "No, she lives in a village now."),
      TF("In het dorp zijn weinig winkels.", True, "There are few shops in the village.", "Ja, weinig winkels.", "Yes, few shops."),
      TF("De flat heeft drie kamers.", False, "The apartment has three rooms.", "Nee, twee kamers.", "No, two rooms."),
      TF("De flat heeft een balkon.", False, "The apartment has a balcony.", "Nee, geen balkon, wel een lift.", "No balcony, but an elevator."),
      TF("De huur is € 900,- per maand.", True, "The rent is €900 a month.", "Ja, negenhonderd euro.", "Yes, nine hundred euros."),
      TF("De flat is op de derde verdieping.", True, "The apartment is on the third floor.", "Ja: verdieping 3e.", "Yes: 3rd floor (Dutch counting)."),
      TF("Er is geen lift.", False, "There's no elevator.", "Nee, er is wel een lift.", "No, there is an elevator.")]),
    listen("Wat is de prijs?", "What's the price?", [
      ("zevenhonderdvijftig euro", ["€ 570", "€ 750", "€ 715"], 1), ("negenhonderd euro", ["€ 19", "€ 90", "€ 900"], 2),
      ("vierhonderdvijfentwintig euro", ["€ 425", "€ 452", "€ 245"], 0), ("zeshonderd euro", ["€ 600", "€ 700", "€ 16"], 0),
      ("achthonderddertig euro", ["€ 813", "€ 830", "€ 380"], 1)]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Wij ___ een huis met drie slaapkamers.", ["zoeken", "zonder", "druk"], 0, "We're looking for a house with three bedrooms.", ("Een huis zoeken = looking for a house.", "zoeken = to look for.")),
      CH("Het is ___ acht uur. De les begint!", ["nu", "per", "prijs"], 0, "It's eight o'clock now. The lesson is starting!", ("nu = now.", "now = nu.")),
      CH("Op zaterdag zijn er veel mensen in de winkels. Het is ___.", ["druk", "rustig", "zonder"], 0, "On Saturday there are lots of people in the shops. It's busy.", ("Veel mensen = druk.", "Lots of people = busy: druk.")),
      CH("Een dorp is vaak ___: weinig mensen, weinig auto's.", ["rustig", "druk", "nu"], 0, "A village is often quiet: few people, few cars.", ("Weinig mensen = rustig.", "Few people = quiet: rustig.")),
      CH("Ik betaal € 700,- ___ maand.", ["per", "nu", "te"], 0, "I pay €700 a month.", ("per maand = a month.", "a month = per maand.")),
      CH("Wat is de ___? — € 400,-.", ["prijs", "plaats", "aantal"], 0, "What's the price? — €400.", ("Euro's: de prijs.", "Euros: the price.")),
      CH("Ik drink koffie ___ suiker.", ["zonder", "zoeken", "rustig"], 0, "I drink coffee without sugar.", ("zonder = without.", "without = zonder."))]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik zoek een flat met een lift.", "Ik zonder een flat met een lift."], 0, None, ("Ik zoek = I'm looking for.", "zoek = look for.")),
      CH(None, ["De straat is heel huur.", "De straat is heel rustig."], 1, None, ("Een straat kan rustig zijn.", "A street can be quiet: rustig.")),
      CH(None, ["Wat is de prijs van het huis?", "Wat is de nu van het huis?"], 0, None, ("de prijs = the price.", "the price = de prijs.")),
      CH(None, ["Het per slaapkamers is twee.", "Het aantal slaapkamers is twee."], 1, None, ("het aantal = the number of.", "the number of = het aantal.")),
      CH(None, ["Wij huren een kamer in Delft.", "Wij te huren een kamer in Delft."], 0, None, ("wij huren = we rent.", "we rent = wij huren."))]),
    say([("Say: I'm looking for an apartment.", "Ik zoek een flat."), ("Ask: Is the house still for rent?", "Is het huis nog te huur?"),
         ("Ask what the rent is a month.", "Wat is de huur per maand?"), ("Say the price: €750.", "Zevenhonderdvijftig euro.")]),
  ])

# ---------------------------------------------------------------- 3.11
SCHR = [["", "schrijven", "kiezen"], ["ik", "schrijf", "kies"], ["jij · je", "schrijft", "kiest"], ["vraag · question", "schrijf jij?", "kies jij?"],
        ["u", "schrijft", "kiest"], ["hij · zij · het", "schrijft", "kiest"], ["wij · jullie · zij", "schrijven", "kiezen"]]
lessons["t3-11"] = dict(number="3.11", nl="Ik schrijf, wij schrijven", en="v becomes f, z becomes s: ik schrijf, ik kies",
  goals=["Make the ik-form of verbs with v or z: schrijven → ik schrijf, kiezen → ik kies", "Use geven, lezen and verhuizen", "Talk about moving house"],
  sections=[
    vocab([V("schrijven · ik schrijf", "to write · I write", "SKHREY-vuh · ik SKHREYF"), V("kiezen · ik kies", "to choose · I choose", "KEE-zuh · ik KEES"),
           V("lezen · ik lees", "to read · I read", "LAY-zuh · ik LAYS"), V("geven · ik geef", "to give · I give", "KHAY-vuh · ik KHAYF"),
           V("verhuizen · ik verhuis", "to move (house) · I move", "vur-HOW-zuh · ik vur-HOWS"), V("het adres", "the address", "ut ah-DRES"),
           V("Echt?", "Really?", "EKHT")]),
    info("Ik schrijf, ik kies", "No v or z at the end", tableNl=True, table=SCHR, paragraphs=[
      "A Dutch word never ends in v or z. So in the ik-form: v → f and z → s.",
      "schrijven → ik schrijf · geven → ik geef · kiezen → ik kies · lezen → ik lees · verhuizen → ik verhuis.",
      "Then the normal rules: jij schrijft, hij kiest. With wij/jullie/zij the v and z come back: wij schrijven, wij kiezen.",
      "Combine with 3.6: le-zen has a long e → ik lees (two e's), ge-ven → ik geef."],
      examples=[("Ik schrijf met een pen.", "I write with a pen."), ("Welke kleur kies jij?", "Which color do you choose?"), ("Wij verhuizen in mei.", "We're moving in May.")]),
    text("Ik verhuis!", "I'm moving!", [
      L("Hoi Sven! Ik verhuis zaterdag.", "Hi Sven! I'm moving on Saturday.", "Yara"), L("Leuk! Waar ga je wonen?", "Great! Where are you going to live?", "Sven"),
      L("In Leiden. Ik kies vandaag de kleur voor mijn kamer.", "In Leiden. Today I'm choosing the color for my room.", "Yara"),
      L("Welke kleur kies je?", "Which color are you choosing?", "Sven"), L("Groen of blauw. Ik weet het nog niet.", "Green or blue. I don't know yet.", "Yara"),
      L("Kies groen! Ik geef je een lamp voor je nieuwe huis.", "Choose green! I'll give you a lamp for your new house.", "Sven"),
      L("Echt? Dank je wel!", "Really? Thank you!", "Yara"), L("Geef je mij je nieuwe adres?", "Will you give me your new address?", "Sven"),
      L("Ja, ik schrijf het op een papiertje.", "Yes, I'll write it on a slip of paper.", "Yara")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Yara verhuist zaterdag.", True, "Yara is moving on Saturday.", "Ja: 'Ik verhuis zaterdag.'", "Yes: 'I'm moving on Saturday.'"),
      TF("Yara gaat in Utrecht wonen.", False, "Yara is going to live in Utrecht.", "Nee, in Leiden.", "No, in Leiden."),
      TF("Yara weet de kleur al.", False, "Yara already knows the color.", "Nee: 'Ik weet het nog niet.'", "No: 'I don't know yet.'"),
      TF("Sven geeft Yara een lamp.", True, "Sven gives Yara a lamp.", "Ja, voor haar nieuwe huis.", "Yes, for her new house."),
      TF("Yara schrijft haar adres op een papiertje.", True, "Yara writes her address on a slip of paper.", "Ja, op een papiertje.", "Yes.")]),
    choice("Wat is de goede vorm?", "Which form is right?", [
      CH("Ik ___ een kaart aan mijn oma.", ["schrijv", "schrijf", "schrijft"], 1, "I write a card to my grandma.", ("ik → schrijf (v → f)", "ik → schrijf (v → f)")),
      CH("Wij ___ een nieuwe bank.", ["kies", "kiest", "kiezen"], 2, "We're choosing a new couch.", ("wij → kiezen", "wij → kiezen")),
      CH("Femke ___ de grijze stoel.", ["kies", "kiest", "kiezen"], 1, "Femke chooses the gray chair.", ("Femke = zij → kies + t", "Femke = she → kies + t")),
      CH("Ik ___ elke dag een beetje Nederlands.", ["lees", "leez", "lezen"], 0, "I read a little Dutch every day.", ("ik → lees (z → s)", "ik → lees (z → s)")),
      CH("Mijn buurman ___ mij een koekje.", ["geef", "geeft", "geven"], 1, "My neighbor gives me a cookie.", ("mijn buurman = hij → geef + t", "my neighbor = he → geef + t")),
      CH("Mijn ouders ___ een tafel voor de keuken.", ["kies", "kiest", "kiezen"], 2, "My parents are choosing a table for the kitchen.", ("mijn ouders = zij → kiezen", "my parents = they → kiezen"))]),
    conj([("Ik ___ een kaartje naar mijn moeder.", "schrijven", "schrijf", "I write a card to my mother.", "ik → schrijf", "ik → schrijf"),
          ("De kinderen ___ hun naam.", "schrijven", "schrijven", "The children write their names.", "de kinderen = zij → schrijven", "the children = they → schrijven"),
          ("Jij ___ altijd rood.", "kiezen", "kiest", "You always choose red.", "jij → kies + t", "jij → kies + t"),
          ("Ik ___ de grijze lamp.", "kiezen", "kies", "I choose the gray lamp.", "ik → kies (z → s)", "ik → kies (z → s)"),
          ("Mijn vader ___ elke avond.", "lezen", "leest", "My father reads every evening.", "mijn vader = hij → lees + t", "my father = he → lees + t"),
          ("Ik ___ mijn buurvrouw een kopje thee.", "geven", "geef", "I give my neighbor a cup of tea.", "ik → geef (v → f)", "ik → geef (v → f)"),
          ("Wanneer ___ jullie?", "verhuizen", "verhuizen", "When are you moving?", "jullie → verhuizen", "jullie → verhuizen"),
          ("Ik ___ naar Groningen.", "verhuizen", "verhuis", "I'm moving to Groningen.", "ik → verhuis (z → s)", "ik → verhuis (z → s)")]),
    order([(["ik", "verhuis", "naar", "Leiden"], "Ik verhuis naar Leiden.", "I'm moving to Leiden."),
           (["welke", "kleur", "kies", "jij"], "Welke kleur kies jij?", "Which color do you choose?"),
           (["ik", "schrijf", "mijn", "adres", "op", "het", "papier"], "Ik schrijf mijn adres op het papier.", "I write my address on the paper.")]),
    say([("Say: I'm moving on Saturday.", "Ik verhuis zaterdag."), ("Ask: Which color do you choose?", "Welke kleur kies jij?"),
         ("Say: I'm reading a book.", "Ik lees een boek.")]),
  ])

# ---------------------------------------------------------------- 3.12
lessons["t3-12"] = dict(number="3.12", nl="Ik ben mijn sleutel vergeten", en="I forgot my key",
  goals=["Say what's wrong: De deur is op slot. Ik kan mijn sleutel niet vinden.", "Use kunnen + another verb at the end", "Use liggen for things that lie flat"],
  sections=[
    vocab([V("de sleutel", "the key", "duh SLUR-tul"), V("op slot", "locked", "op SLOT"), V("vinden · ik vind", "to find · I find", "VIN-duh · ik VINT"),
           V("kunnen · ik kan", "can · I can", "KUN-nuh · ik KAHN"), V("vergeten · ik vergeet", "to forget · I forget", "vur-KHAY-tuh · ik vur-KHAYT"),
           V("liggen · het ligt", "to lie (flat) · it lies", "LIKH-khuh · ut LIKHT"), V("lachen · zij lacht", "to laugh · she laughs", "LAH-khuh · zey LAHKHT"),
           V("pakken · ik pak", "to take · to grab · I take", "PAHK-kuh · ik PAHK"), V("vaak", "often", "VAAHK"), V("de tas", "the bag", "duh TAHS"),
           V("Ik ben mijn sleutel vergeten.", "I forgot my key.", "ik ben mein SLUR-tul vur-KHAY-tuh")]),
    text("De deur is op slot", "The door is locked", [
      L("Bram komt thuis.", "Bram comes home."), L("Hij zoekt zijn sleutel in zijn tas.", "He looks for his key in his bag."),
      L("Hij kan de sleutel niet vinden.", "He can't find the key."), L("De deur is op slot.", "The door is locked."),
      L("Zijn sleutel ligt binnen, op de tafel in de keuken.", "His key is inside, on the table in the kitchen."),
      L("Bram belt zijn zus Mila. Zij heeft ook een sleutel van zijn huis.", "Bram calls his sister Mila. She has a key to his house too."),
      L("Mila komt en lacht: 'Je vergeet je sleutel vaak, Bram!'", "Mila comes and laughs: 'You often forget your key, Bram!'"),
      L("Ze pakt haar sleutel. De deur is open.", "She takes out her key. The door is open."), L("'Dank je wel, Mila!'", "'Thank you, Mila!'")]),
    info("Kunnen, liggen, van", "Can, lie, of", paragraphs=[
      "kunnen = can: ik kan, jij kunt (or kan), hij kan, wij kunnen. The other verb goes to the END: Ik kan de sleutel niet vinden. Kun jij mij helpen?",
      "liggen for things that lie flat: De sleutel ligt op de tafel. Things standing up: staan (De lamp staat op de tafel). People: Ik lig in bed.",
      "van shows whose something is: de sleutel van Bram = Bram's key. Een sleutel van zijn huis = a key to his house.",
      "Ik ben … vergeten = I forgot … — learn it as one phrase for now."],
      examples=[("Ik kan mijn sleutel niet vinden.", "I can't find my key."), ("De sleutel ligt in de tas.", "The key is in the bag."), ("Dat is de fiets van Mila.", "That's Mila's bike.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De deur van Bram is op slot.", True, "Bram's door is locked.", "Ja: 'De deur is op slot.'", "Yes, it's locked."),
      TF("De sleutel zit in zijn tas.", False, "The key is in his bag.", "Nee, de sleutel ligt binnen op de tafel.", "No, it's inside on the table."),
      TF("Bram belt zijn buurman.", False, "Bram calls his neighbor.", "Nee, hij belt zijn zus Mila.", "No, he calls his sister Mila."),
      TF("Mila heeft een sleutel van het huis van Bram.", True, "Mila has a key to Bram's house.", "Ja, zij heeft ook een sleutel.", "Yes, she has one too."),
      TF("Bram vergeet zijn sleutel vaak.", True, "Bram often forgets his key.", "Ja, dat zegt Mila — en ze lacht.", "Yes, Mila says so — and laughs.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik ___ mijn pen niet vinden.", ["kan", "pak", "lacht"], 0, "I can't find my pen.", ("kan + vinden aan het eind.", "can = kan, with vinden at the end.")),
      CH("De sleutel ___ op de tafel.", ["ligt", "lacht", "vaak"], 0, "The key is on the table.", ("Een sleutel ligt (plat).", "A key lies flat: ligt.")),
      CH("Ik kom ___ te laat. Sorry!", ["vaak", "slot", "van"], 0, "I'm often late. Sorry!", ("vaak = often.", "often = vaak.")),
      CH("Het is de fiets ___ mijn zus.", ["van", "kan", "op"], 0, "It's my sister's bike.", ("de fiets van mijn zus = my sister's bike.", "of = van.")),
      CH("Ik ga naar binnen. De deur is niet op ___.", ["slot", "vaak", "tas"], 0, "I go inside. The door isn't locked.", ("op slot = locked.", "locked = op slot.")),
      CH("Hij vertelt een grap. Iedereen ___.", ["lacht", "ligt", "pakt"], 0, "He tells a joke. Everyone laughs.", ("Een grap → lachen.", "A joke → laughing.")),
      CH("Ik ___ mijn tas en ga naar school.", ["pak", "lig", "vergeet"], 0, "I grab my bag and go to school.", ("pakken = to grab, to take.", "to grab = pakken."))]),
    choice("Staan of liggen?", "Stand or lie?", [
      CH("De lamp ___ op de tafel.", ["staat", "ligt"], 0, "The lamp is on the table.", ("Een lamp staat (rechtop).", "A lamp stands upright.")),
      CH("Mijn sleutel ___ in de tas.", ["staat", "ligt"], 1, "My key is in the bag.", ("Een sleutel ligt.", "A key lies flat.")),
      CH("De kast ___ in de slaapkamer.", ["staat", "ligt"], 0, "The closet is in the bedroom.", ("Meubels staan.", "Furniture stands.")),
      CH("Het boek ___ op de bank.", ["staat", "ligt"], 1, "The book is on the couch.", ("Plat op de bank: ligt.", "Flat on the couch: ligt.")),
      CH("Ik ___ in bed.", ["sta", "lig"], 1, "I'm lying in bed.", ("In bed lig je.", "In bed you lie: lig."))]),
    conj([("Wij ___ de sleutel niet vinden.", "kunnen", "kunnen", "We can't find the key.", "wij → kunnen", "wij → kunnen"),
          ("Ik ___ je niet helpen.", "kunnen", "kan", "I can't help you.", "ik → kan", "ik → kan"),
          ("Hij ___ zijn tas.", "pakken", "pakt", "He takes his bag.", "hij → pak + t (kk → k)", "he → pak + t (no kk)"),
          ("Ik ___ mijn telefoon niet.", "vinden", "vind", "I can't find my phone.", "ik → vind", "ik → vind"),
          ("Zij ___ vaak.", "lachen", "lacht", "She laughs often.", "zij → lach + t", "she → lach + t"),
          ("Ik ___ altijd mijn sleutel!", "vergeten", "vergeet", "I always forget my key!", "ik → vergeet (ee)", "ik → vergeet (ee)")]),
    say([("Say: I forgot my key.", "Ik ben mijn sleutel vergeten."), ("Say: The door is locked.", "De deur is op slot."),
         ("Say: I can't find my bag.", "Ik kan mijn tas niet vinden.")]),
  ])

# ---------------------------------------------------------------- 3.13
lessons["t3-13"] = dict(number="3.13", nl="Zinnen maken (1)", en="Making sentences (1): the verb in second place",
  goals=["Build a normal sentence: who/what + verb + the rest", "Know the rule: the verb is always in the second place", "Put words in the right order"],
  sections=[
    vocab([V("de zin · de zinnen", "the sentence · the sentences", "duh ZIN · duh ZIN-nuh"), V("de hoofdzin", "the main clause", "duh HOHFT-zin"),
           V("het werkwoord", "the verb", "ut VERK-vohrt"), V("wie of wat", "who or what", "VEE of VAHT"), V("de plaats", "the place · the position", "duh PLAAHTS")]),
    info("Het werkwoord op de tweede plaats", "The verb in second place", tableNl=True, table=[
      ["1 · wie of wat", "2 · werkwoord", "3 · rest"], ["Ik", "woon", "in een flat."], ["Mijn zus", "drinkt", "geen koffie."], ["De buren", "zijn", "heel aardig."],
      ["Wij", "hebben", "een grote tuin."], ["Sanne", "zoekt", "haar sleutel."]], paragraphs=[
      "A normal sentence is a hoofdzin. The werkwoord (verb) is ALWAYS in the second place. Place 1 is who or what (Ik, Mijn zus, De buren) — that can be more than one word!",
      "Then comes the rest: when, what, where.",
      "Coming up later: when place 1 is something else, the verb still stays second and ik moves behind it: Morgen kom ik. (English says 'Tomorrow I come' — Dutch doesn't!)"],
      examples=[("Thijs belt zijn moeder.", "Thijs calls his mother."), ("Het huis heeft drie kamers.", "The house has three rooms."), ("De lamp staat op de tafel.", "The lamp is on the table.")]),
    text("Een dag thuis", "A day at home", [
      L("Ik woon in een klein huis.", "I live in a small house."), L("Mijn huis heeft een mooie tuin.", "My house has a beautiful garden."),
      L("Ik zit vaak in de tuin.", "I often sit in the garden."), L("Mijn buurvrouw komt op zaterdag.", "My neighbor comes on Saturday."),
      L("We drinken samen een kopje koffie.", "We have a cup of coffee together."), L("Het is heel gezellig.", "It's very cozy.")]),
    choice("Welk woord is het werkwoord?", "Which word is the verb?", [
      CH("Ik woon in Utrecht.", ["Ik", "woon", "Utrecht"], 1, None, ("woon = het werkwoord, op plaats 2.", "woon is the verb, in place 2.")),
      CH("Sanne zoekt haar tas.", ["Sanne", "zoekt", "tas"], 1, None, ("zoekt = het werkwoord.", "zoekt is the verb.")),
      CH("Wij kijken naar de tv.", ["Wij", "kijken", "tv"], 1, None, ("kijken = het werkwoord.", "kijken is the verb.")),
      CH("Mo en Jesse verhuizen naar Delft.", ["Jesse", "verhuizen", "Delft"], 1, None, ("Mo en Jesse = plaats 1. verhuizen = plaats 2.", "Mo en Jesse is place 1; verhuizen is place 2.")),
      CH("De keuken is beneden.", ["keuken", "is", "beneden"], 1, None, ("is = het werkwoord.", "is is the verb.")),
      CH("Mijn buurvrouw drinkt thee.", ["buurvrouw", "drinkt", "thee"], 1, None, ("Mijn buurvrouw = plaats 1. drinkt = plaats 2.", "Mijn buurvrouw is place 1; drinkt is place 2."))]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik woon in een groot huis.", "Ik in een groot huis woon."], 0, None, ("Het werkwoord (woon) staat op plaats 2.", "The verb (woon) goes second.")),
      CH(None, ["Geel de lamp is.", "De lamp is geel."], 1, None, ("De lamp = plaats 1, is = plaats 2.", "De lamp first, then is.")),
      CH(None, ["Lieke zit op het balkon.", "Lieke op het balkon zit."], 0, None, ("zit op plaats 2.", "zit goes second.")),
      CH(None, ["Wij een flat huren.", "Wij huren een flat."], 1, None, ("huren op plaats 2.", "huren goes second.")),
      CH(None, ["Mijn tas ligt op de stoel.", "Op de stoel mijn tas ligt."], 0, None, ("Mijn tas = plaats 1, ligt = plaats 2.", "Mijn tas first, then ligt.")),
      CH(None, ["Een rode fiets Thijs heeft.", "Thijs heeft een rode fiets."], 1, None, ("Thijs = plaats 1, heeft = plaats 2.", "Thijs first, then heeft."))]),
    order([(["woont", "Lieke", "in", "een", "dorp"], "Lieke woont in een dorp.", "Lieke lives in a village."),
           (["belt", "zijn", "zus", "Daan"], "Daan belt zijn zus.", "Daan calls his sister."),
           (["Mo", "en", "Jesse", "in", "Delft", "wonen"], "Mo en Jesse wonen in Delft.", "Mo and Jesse live in Delft."),
           (["ik", "met", "een", "pen", "schrijf"], "Ik schrijf met een pen.", "I write with a pen."),
           (["op", "het", "balkon", "Sanne", "zit"], "Sanne zit op het balkon.", "Sanne is sitting on the balcony."),
           (["de", "buren", "heel", "aardig", "zijn"], "De buren zijn heel aardig.", "The neighbors are very nice."),
           (["is", "de", "keuken", "beneden"], "De keuken is beneden.", "The kitchen is downstairs."),
           (["thee", "Noa", "drinkt"], "Noa drinkt thee.", "Noa drinks tea.")]),
    say([("Say: I live in an apartment. My apartment has a balcony.", "Ik woon in een flat. Mijn flat heeft een balkon."), ("Say where you sit at home.", "Ik zit op de bank."),
         ("Say what your neighbor is like.", "Mijn buurman is aardig.")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
