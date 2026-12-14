"""Thema 2 · De school — lessons t2-01 … t2-15 (reference generator; edit the JSON directly afterwards).
Topics and order follow the approach of TaalCompleet A1, thema 2. All texts, names, sentences and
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

# ---------------------------------------------------------------- 2.1
lessons["t2-01"] = dict(number="2.1", nl="Naar school", en="Going to school",
  goals=["Name the people and places at school: de docent, de cursist, de klas", "Say where you go: naar binnen, naar buiten, naar school", "Use gaan and zeggen: hij gaat, zij zegt"],
  sections=[
    vocab([V("de school", "the school", "duh SKHOHL", "sch = s + the throaty g"), V("de docent", "the teacher", "duh doh-SENT"),
           V("de cursist", "the learner (in a course)", "duh kur-SIST"), V("de cursisten", "the learners", "duh kur-SIS-tuh"),
           V("naar", "to (a place)", "NAAHR"), V("binnen", "inside", "BIN-nuh"), V("buiten", "outside", "BOW-tuh"),
           V("gaan · hij gaat", "to go · he goes", "KHAAHN · hey KHAAHT"), V("lopen", "to walk", "LOH-puh"),
           V("zeggen · zij zegt", "to say · she says", "ZEKH-khuh · zey ZEKHT"), V("praten", "to talk", "PRAAH-tuh"),
           V("samen", "together", "SAAH-muh"), V("de pauze", "the break", "duh POW-zuh"), V("welkom", "welcome", "VEL-kom"),
           V("groot", "big", "KHROHT"), V("klein", "small", "KLEYN")]),
    text("De eerste dag", "The first day", [
      L("Noor gaat naar school.", "Noor goes to school."), L("De school is klein.", "The school is small."),
      L("Noor gaat naar binnen.", "Noor goes inside."),
      L("De docent zegt: 'Goedemorgen! Welkom! Ik ben Daan.'", "The teacher says: 'Good morning! Welcome! I am Daan.'"),
      L("'Hallo, ik heet Noor,' zegt Noor.", "'Hello, my name is Noor,' says Noor."),
      L("'Hallo Noor!' zeggen de cursisten.", "'Hello Noor!' say the learners."),
      L("Dan is het pauze.", "Then it is break time."), L("De cursisten lopen naar buiten.", "The learners walk outside."),
      L("Ze praten samen.", "They talk together.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De school is groot.", False, "The school is big.", "Nee, de school is klein.", "No, the school is small."),
      TF("De docent heet Daan.", True, "The teacher is called Daan.", "Ja, hij zegt: 'Ik ben Daan.'", "Yes, he says: 'I am Daan.'"),
      TF("Noor zegt: 'Welkom!'", False, "Noor says: 'Welcome!'", "Nee, de docent zegt 'Welkom!'", "No, the teacher says 'Welcome!'"),
      TF("De cursisten zeggen: 'Hallo Noor!'", True, "The learners say: 'Hello Noor!'", "Ja, dat zeggen de cursisten.", "Yes, that's what the learners say."),
      TF("In de pauze lopen de cursisten naar binnen.", False, "In the break the learners walk inside.", "Nee, ze lopen naar buiten.", "No, they walk outside."),
      TF("De cursisten praten samen.", True, "The learners talk together.", "Ja, ze praten samen.", "Yes, they talk together.")], "About Noor's first day."),
    match("Zoek bij elkaar", "Find the pairs", [["de school", "the school"], ["de docent", "the teacher"], ["de cursist", "the learner"],
      ["binnen", "inside"], ["buiten", "outside"], ["de pauze", "the break"], ["samen", "together"], ["lopen", "to walk"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Sem ___ naar school.", ["gaat", "groot", "buiten"], 0, "Sem goes to school.", ("Sem gaat: hij gaat.", "Sem goes: hij gaat.")),
      CH("De docent ___: 'Goedemiddag!'", ["naar", "zegt", "samen"], 1, "The teacher says: 'Good afternoon!'", ("De docent zegt iets.", "The teacher says something: zegt.")),
      CH("Het is pauze. We gaan naar ___.", ["buiten", "welkom", "docent"], 0, "It's break time. We go outside.", ("In de pauze gaan we naar buiten.", "In the break we go outside: naar buiten.")),
      CH("De cursisten praten ___.", ["samen", "gaat", "klein"], 0, "The learners talk together.", ("Ze praten samen: together.", "They talk together: samen.")),
      CH("De school is niet klein. De school is ___.", ["groot", "binnen", "pauze"], 0, "The school is not small. The school is big.", ("Niet klein = groot.", "Not small = big: groot.")),
      CH("'___!' zegt de docent. 'Kom binnen.'", ["Welkom", "Samen", "Buiten"], 0, "'Welcome!' says the teacher. 'Come in.'", ("Je zegt 'Welkom!' tegen nieuwe mensen.", "You say 'Welkom!' to new people."))]),
    choice("Wat is de goede vorm van zijn?", "Which form of zijn?", [
      CH("Ik ___ cursist.", ["ben", "bent", "is"], 0, "I am a learner.", ("ik → ben", "ik → ben")),
      CH("Jij ___ de docent.", ["ben", "bent", "zijn"], 1, "You are the teacher.", ("jij → bent", "jij → bent")),
      CH("Het ___ pauze.", ["ben", "is", "zijn"], 1, "It is break time.", ("het → is", "het → is")),
      CH("Wij ___ cursisten.", ["is", "bent", "zijn"], 2, "We are learners.", ("wij → zijn", "wij → zijn")),
      CH("De school ___ groot.", ["is", "zijn", "ben"], 0, "The school is big.", ("De school = het (één ding) → is", "The school = one thing → is"))]),
    spell([("school", "school"), ("binnen", "inside"), ("buiten", "outside"), ("pauze", "break"), ("samen", "together")]),
    say([("Say: I am going to school.", "Ik ga naar school."), ("Welcome a new learner.", "Welkom!"),
         ("Say: We are talking together.", "Wij praten samen.")]),
  ])

# ---------------------------------------------------------------- 2.2
NUM = [("nul", "NUL"), ("één", "AYN"), ("twee", "TVAY"), ("drie", "DREE"), ("vier", "VEER"), ("vijf", "VEYF"), ("zes", "ZES"),
       ("zeven", "ZAY-vuh"), ("acht", "AHKHT"), ("negen", "NAY-khuh"), ("tien", "TEEN"), ("elf", "ELF"), ("twaalf", "TVAAHLF"),
       ("dertien", "DER-teen"), ("veertien", "VAYR-teen"), ("vijftien", "VEYF-teen"), ("zestien", "ZES-teen"),
       ("zeventien", "ZAY-vuh-teen"), ("achttien", "AHKH-teen"), ("negentien", "NAY-khuh-teen"), ("twintig", "TVIN-tukh")]
lessons["t2-02"] = dict(number="2.2", nl="Eén, twee, drie", en="Numbers 0 to 20",
  goals=["Count from 0 to 20", "Hear the difference between dertien (13) and dertig (30)", "Ask and answer: Hoeveel …?"],
  sections=[
    info("De getallen 0 t/m 20", "Numbers 0 to 20", tableNl=True, table=[["", "0–10", "", "11–20"]] + [
      [f"{i}", NUM[i][0], f"{i + 11}" if i + 11 <= 20 else "", NUM[i + 11][0] if i + 11 <= 20 else ""] for i in range(11)],
      paragraphs=["een = a (een boek, a book) · één = one. The accents only show that you mean the number.",
                  "13 to 19 work like English: dertien (thirteen), veertien (fourteen) … Watch out: 14 is veertien, with ee — not viertien.",
                  "t/m = tot en met = up to and including."],
      examples=[("Wij hebben drie kinderen.", "We have three children."), ("Hij heeft twee broers.", "He has two brothers."),
                ("In de klas zijn twaalf cursisten.", "There are twelve learners in the class.")]),
    vocab([V(n, str(i), s) for i, (n, s) in enumerate(NUM)] + [V("het getal", "the number", "ut khuh-TAHL"),
           V("hoeveel", "how many · how much", "hoo-VAYL")], title="Tellen", en="Counting"),
    listen("Welk getal hoor je?", "Which number do you hear?", [
      ("dertien", ["3", "13", "30"], 1), ("twaalf", ["2", "12", "20"], 1), ("negentien", ["9", "19", "90"], 1), ("acht", ["8", "18", "80"], 0),
      ("veertien", ["4", "14", "40"], 1), ("elf", ["11", "12", "1"], 0), ("zes", ["6", "7", "16"], 0), ("twintig", ["2", "12", "20"], 2)]),
    choice("Kies het goede getal", "Choose the right number", [
      CH(n, [str(o) for o in opts], opts.index(v), None, (f"{n} = {v}", f"{n} = {v}"))
      for n, v, opts in [("zeventien", 17, [7, 17, 70]), ("vijf", 5, [4, 5, 6]), ("vijftien", 15, [15, 16, 50]), ("nul", 0, [0, 1, 10]),
                         ("achttien", 18, [8, 18, 80]), ("drie", 3, [3, 13, 30]), ("tien", 10, [1, 10, 11]), ("negen", 9, [6, 9, 19])]]),
    choice("Wat komt erna?", "What comes next?", [
      CH("één, twee, drie, ___", ["vier", "vijf", "zes"], 0, "one, two, three, …", ("Na drie komt vier.", "After three comes four.")),
      CH("zes, zeven, acht, ___", ["tien", "negen", "elf"], 1, "six, seven, eight, …", ("Na acht komt negen.", "After eight comes nine.")),
      CH("tien, elf, ___", ["twaalf", "twintig", "dertien"], 0, "ten, eleven, …", ("Na elf komt twaalf.", "After eleven comes twelve.")),
      CH("twaalf, dertien, ___", ["vierteen", "veertien", "viertien"], 1, "twelve, thirteen, …", ("14 = veertien (met ee).", "14 = veertien — spelled with ee.")),
      CH("zeventien, achttien, ___", ["negentien", "negen", "twintig"], 0, "seventeen, eighteen, …", ("Na achttien komt negentien.", "After eighteen comes nineteen.")),
      CH("twee, vier, zes, ___", ["zeven", "acht", "tien"], 1, "two, four, six, …", ("Steeds twee erbij: acht.", "Always add two: eight."))]),
    text("Hoeveel?", "How many?", [
      L("Amira heeft vier kinderen.", "Amira has four children."), L("Lucas heeft één zus en twee broers.", "Lucas has one sister and two brothers."),
      L("In de klas zijn vijftien cursisten.", "There are fifteen learners in the class."),
      L("Het woord 'school' heeft zes letters.", "The word 'school' has six letters.")]),
    choice("Hoeveel?", "How many?", [
      CH("Hoeveel kinderen heeft Amira?", ["twee", "vier", "zes"], 1, "How many children does Amira have?", ("Amira heeft vier kinderen.", "Amira has four children.")),
      CH("Hoeveel broers heeft Lucas?", ["één", "twee", "drie"], 1, "How many brothers does Lucas have?", ("Lucas heeft twee broers.", "Lucas has two brothers.")),
      CH("Hoeveel letters heeft het woord 'pauze'?", ["vier", "vijf", "zes"], 1, "How many letters does 'pauze' have?", ("p-a-u-z-e: vijf letters.", "p-a-u-z-e: five letters.")),
      CH("Hoeveel letters heeft het woord 'docent'?", ["vijf", "zes", "zeven"], 1, "How many letters does 'docent' have?", ("d-o-c-e-n-t: zes letters.", "d-o-c-e-n-t: six letters."))]),
    spell([("twaalf", "12"), ("veertien", "14"), ("zeven", "7"), ("negen", "9"), ("twintig", "20")]),
    say([("Count from one to five.", "Eén, twee, drie, vier, vijf."), ("Say: I have two brothers.", "Ik heb twee broers."),
         ("Ask: How many children do you have?", "Hoeveel kinderen heb je?")]),
  ])

# ---------------------------------------------------------------- 2.3
lessons["t2-03"] = dict(number="2.3", nl="De cursisten leren Nederlands", en="Learning Dutch in class",
  goals=["Name what you do in class: lezen, schrijven, luisteren, spreken", "Name the things you use: het boek, de pen, het bord", "Understand what the teacher asks you to do"],
  sections=[
    vocab([V("leren", "to learn", "LAY-ruh"), V("luisteren (naar)", "to listen (to)", "LOWS-tuh-ruh"), V("lezen", "to read", "LAY-zuh"),
           V("schrijven · hij schrijft", "to write · he writes", "SKHREY-vuh · hey SKHREYFT"), V("spreken", "to speak", "SPRAY-kuh"),
           V("maken", "to make · to do (an exercise)", "MAAH-kuh"), V("het woord", "the word", "ut VOHRT"), V("de tekst", "the text", "duh TEKST"),
           V("het boek", "the book", "ut BOOK"), V("de pen", "the pen", "duh PEN"), V("het bord", "the board", "ut BORT"),
           V("de opdracht", "the exercise · the task", "duh OP-drahkht"), V("de computer", "the computer", "duh kom-PYOO-tur")]),
    text("In de les", "In the lesson", [
      L("Wij leren Nederlands.", "We are learning Dutch."), L("We luisteren naar de docent.", "We listen to the teacher."),
      L("De docent schrijft een woord op het bord.", "The teacher writes a word on the board."),
      L("Wij schrijven het woord met een pen.", "We write the word with a pen."),
      L("We lezen een tekst in het boek.", "We read a text in the book."),
      L("Dan maken we een opdracht op de computer.", "Then we do an exercise on the computer."),
      L("We spreken samen Nederlands.", "We speak Dutch together.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De cursisten leren Engels.", False, "The learners are learning English.", "Nee, ze leren Nederlands.", "No, they are learning Dutch."),
      TF("De docent schrijft op het bord.", True, "The teacher writes on the board.", "Ja, een woord op het bord.", "Yes, a word on the board."),
      TF("De cursisten schrijven met een pen.", True, "The learners write with a pen.", "Ja, met een pen.", "Yes, with a pen."),
      TF("Ze lezen de tekst op de computer.", False, "They read the text on the computer.", "Nee, ze lezen de tekst in het boek.", "No, they read the text in the book."),
      TF("Ze maken een opdracht op de computer.", True, "They do an exercise on the computer.", "Ja, op de computer.", "Yes, on the computer.")]),
    match("Wat doe je?", "What do you do?", [["leren", "to learn"], ["luisteren", "to listen"], ["lezen", "to read"], ["schrijven", "to write"],
      ["spreken", "to speak"], ["maken", "to make · to do"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Wij ___ een boek.", ["lezen", "luisteren", "spreken"], 0, "We read a book.", ("Een boek lees je: lezen.", "You read a book: lezen.")),
      CH("Jullie schrijven met een ___.", ["bord", "pen", "tekst"], 1, "You write with a pen.", ("Je schrijft met een pen.", "You write with a pen.")),
      CH("De docent schrijft op het ___.", ["bord", "boek", "woord"], 0, "The teacher writes on the board.", ("Voor de klas: het bord.", "At the front of the class: the board.")),
      CH("De cursisten ___ naar de docent.", ["maken", "luisteren", "lezen"], 1, "The learners listen to the teacher.", ("Luisteren naar iemand: listen to someone.", "luisteren naar = to listen to.")),
      CH("Ik maak de ___ op de computer.", ["pen", "opdracht", "bord"], 1, "I do the exercise on the computer.", ("Een opdracht maak je.", "You do (maken) an exercise.")),
      CH("Mijn zus en ik ___ samen Nederlands.", ["spreken", "schrijft", "luistert"], 0, "My sister and I speak Dutch together.", ("Twee mensen (wij): spreken.", "Two people (we): spreken.")),
      CH("Het ___ 'docent' heeft zes letters.", ["woord", "boek", "bord"], 0, "The word 'docent' has six letters.", ("'docent' is een woord.", "'docent' is a word."))]),
    spell([("tekst", "text"), ("bord", "board"), ("boek", "book"), ("opdracht", "exercise"), ("schrijven", "to write")]),
    say([("Say: We are learning Dutch.", "Wij leren Nederlands."), ("Say: I am reading a text.", "Ik lees een tekst."),
         ("Say: I write with a pen.", "Ik schrijf met een pen.")]),
  ])

# ---------------------------------------------------------------- 2.4
DAYS = [("maandag", "Monday", "MAAHN-dahkh"), ("dinsdag", "Tuesday", "DINS-dahkh"), ("woensdag", "Wednesday", "VOONS-dahkh"),
        ("donderdag", "Thursday", "DON-dur-dahkh"), ("vrijdag", "Friday", "VREY-dahkh"), ("zaterdag", "Saturday", "ZAAH-tur-dahkh"),
        ("zondag", "Sunday", "ZON-dahkh")]
lessons["t2-04"] = dict(number="2.4", nl="De dagen van de week", en="The days of the week",
  goals=["Know the seven days: maandag … zondag", "Say vandaag (today) and morgen (tomorrow)", "Read a simple agenda"],
  sections=[
    vocab([V(n, e, s) for n, e, s in DAYS] + [V("de dag · de dagen", "the day · the days", "duh DAHKH · duh DAAH-khuh"),
           V("de week", "the week", "duh VAYK"), V("het weekend", "the weekend", "ut VEEK-ent"), V("vandaag", "today", "vahn-DAAHKH"),
           V("morgen", "tomorrow", "MOR-khuh"), V("de agenda", "the diary · the planner", "duh ah-KHEN-dah")]),
    info("Een week heeft zeven dagen", "A week has seven days", paragraphs=[
      "Days of the week have no capital letter in Dutch: maandag, not Maandag (unlike English Monday).",
      "Every day ends in -dag (day). Het weekend = zaterdag en zondag.",
      "Use op or nothing: Ik ga maandag naar school or Ik ga op maandag naar school — both mean I go to school on Monday."],
      examples=[("Het is vandaag dinsdag.", "Today is Tuesday."), ("Morgen is het woensdag.", "Tomorrow is Wednesday.")]),
    text("De agenda van Lucas", "Lucas's diary", [
      L("Maandag: naar school.", "Monday: to school."), L("Dinsdag: werken.", "Tuesday: work."),
      L("Woensdag: naar school.", "Wednesday: to school."), L("Donderdag: naar oma.", "Thursday: to grandma's."),
      L("Vrijdag: naar school.", "Friday: to school."), L("Zaterdag: naar Utrecht.", "Saturday: to Utrecht."),
      L("Zondag: thuis.", "Sunday: at home.")], instruction="Read Lucas's week."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lucas gaat maandag naar school.", True, "Lucas goes to school on Monday.", "Ja, maandag: naar school.", "Yes, Monday: to school."),
      TF("Lucas gaat vier dagen naar school.", False, "Lucas goes to school four days a week.", "Nee, drie dagen: maandag, woensdag en vrijdag.", "No, three days: Monday, Wednesday and Friday."),
      TF("Dinsdag werkt Lucas.", True, "On Tuesday Lucas works.", "Ja, dinsdag: werken.", "Yes, Tuesday: work."),
      TF("Lucas gaat zondag naar oma.", False, "Lucas goes to grandma's on Sunday.", "Nee, donderdag. Zondag is hij thuis.", "No, Thursday. On Sunday he's at home."),
      TF("Een week heeft zeven dagen.", True, "A week has seven days.", "Ja, maandag tot en met zondag.", "Yes, Monday through Sunday."),
      TF("Het weekend is vrijdag en zaterdag.", False, "The weekend is Friday and Saturday.", "Nee, het weekend is zaterdag en zondag.", "No, the weekend is Saturday and Sunday.")]),
    match("Zoek bij elkaar", "Find the pairs", [[n, e] for n, e, _ in DAYS]),
    choice("Wat komt erna?", "Which day comes next?", [
      CH("Het is vandaag maandag. Morgen is het ___.", ["dinsdag", "woensdag", "zondag"], 0, "Today is Monday. Tomorrow is …", ("Na maandag komt dinsdag.", "After Monday comes Tuesday.")),
      CH("Het is vandaag woensdag. Morgen is het ___.", ["dinsdag", "donderdag", "vrijdag"], 1, "Today is Wednesday. Tomorrow is …", ("Na woensdag komt donderdag.", "After Wednesday comes Thursday.")),
      CH("Het is vandaag zaterdag. Morgen is het ___.", ["zondag", "maandag", "vrijdag"], 0, "Today is Saturday. Tomorrow is …", ("Na zaterdag komt zondag.", "After Saturday comes Sunday.")),
      CH("Het is vandaag zondag. Morgen is het ___.", ["zaterdag", "maandag", "dinsdag"], 1, "Today is Sunday. Tomorrow is …", ("Na zondag begint de week weer: maandag.", "After Sunday the week starts again: Monday.")),
      CH("Morgen is het vrijdag. Vandaag is het ___.", ["donderdag", "zaterdag", "woensdag"], 0, "Tomorrow is Friday. Today is …", ("Voor vrijdag komt donderdag.", "Before Friday comes Thursday."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Een ___ heeft zeven dagen.", ["week", "weekend", "agenda"], 0, "A week has seven days.", ("Een week = zeven dagen.", "A week = seven days.")),
      CH("Het ___ is zaterdag en zondag.", ["weekend", "morgen", "vandaag"], 0, "The weekend is Saturday and Sunday.", ("Zaterdag en zondag = het weekend.", "Saturday and Sunday = the weekend.")),
      CH("Ik schrijf het in mijn ___.", ["agenda", "dag", "week"], 0, "I write it in my diary.", ("Je schrijft afspraken in je agenda.", "You write plans in your diary: agenda.")),
      CH("Het is ___ dinsdag. Morgen is het woensdag.", ["vandaag", "morgen", "week"], 0, "Today is Tuesday. Tomorrow is Wednesday.", ("Vandaag = today.", "vandaag = today.")),
      CH("Ik ga drie ___ naar school.", ["dagen", "dag", "agenda"], 0, "I go to school three days a week.", ("Drie = meer dan één: dagen.", "Three = more than one: dagen."))]),
    spell([("maandag", "Monday"), ("woensdag", "Wednesday"), ("vrijdag", "Friday"), ("zondag", "Sunday"), ("vandaag", "today")]),
    say([("Say: Today is Monday.", "Het is vandaag maandag."), ("Say: Tomorrow is Tuesday.", "Morgen is het dinsdag."),
         ("Say: I go to school on Wednesday.", "Ik ga woensdag naar school.")]),
  ])

# ---------------------------------------------------------------- 2.5
lessons["t2-05"] = dict(number="2.5", nl="Hoeveel? Wanneer?", en="Question words (2): how many, when",
  goals=["Ask questions with hoeveel (how many) and wanneer (when)", "Choose the right question word: wie, wat, waar, hoeveel, wanneer", "Give a good answer to a question"],
  sections=[
    info("Vraagwoorden", "Question words", tableNl=True, table=[
      ["Vraag · Question", "Je vraagt naar … · You ask about …", "Voorbeeld · Example"],
      ["wie?", "a person · who", "Wie is de docent? — Daan."], ["wat?", "a thing · what", "Wat lees je? — Een boek."],
      ["waar?", "a place · where", "Waar woon je? — In Gouda."], ["hoeveel?", "a number · how many", "Hoeveel kinderen heb je? — Twee."],
      ["wanneer?", "a day or time · when", "Wanneer ga je naar school? — Op maandag."]],
      paragraphs=["After the question word comes the verb, then the person: Wanneer ga jij naar school? (When go you to school?)"]),
    vocab([V("de vraag", "the question", "duh VRAAHKH"), V("het antwoord", "the answer", "ut AHNT-vohrt"),
           V("hoeveel", "how many · how much", "hoo-VAYL"), V("wanneer", "when", "vahn-NAYR"),
           V("Hoeveel kinderen heb je?", "How many children do you have?", "hoo-VAYL KIN-dur-uh HEP yuh"),
           V("Wanneer ga je naar school?", "When do you go to school?", "vahn-NAYR KHAA yuh naahr SKHOHL")]),
    choice("Welk vraagwoord?", "Which question word?", [
      CH("___ kinderen heb jij? — Ik heb drie kinderen.", ["Hoeveel", "Wanneer", "Waar"], 0, "How many children do you have?", ("Het antwoord is een getal: hoeveel.", "The answer is a number: hoeveel.")),
      CH("___ ga je naar oma? — Op zaterdag.", ["Wie", "Wanneer", "Hoeveel"], 1, "When are you going to grandma's?", ("Het antwoord is een dag: wanneer.", "The answer is a day: wanneer.")),
      CH("___ woont de docent? — In Amersfoort.", ["Waar", "Wat", "Wanneer"], 0, "Where does the teacher live?", ("Een plaats: waar.", "A place: waar.")),
      CH("___ is de docent? — Mevrouw Bos.", ["Wat", "Wie", "Hoeveel"], 1, "Who is the teacher?", ("Een persoon: wie.", "A person: wie.")),
      CH("___ lees je? — Een tekst.", ["Wat", "Waar", "Wie"], 0, "What are you reading?", ("Een ding: wat.", "A thing: wat.")),
      CH("___ dagen heeft een week? — Zeven.", ["Wanneer", "Hoeveel", "Wie"], 1, "How many days does a week have?", ("Een getal: hoeveel.", "A number: hoeveel.")),
      CH("___ is het weekend? — Op zaterdag en zondag.", ["Wanneer", "Waar", "Wat"], 0, "When is the weekend?", ("Dagen: wanneer.", "Days: wanneer.")),
      CH("___ ben je? — Op school.", ["Wie", "Waar", "Hoeveel"], 1, "Where are you?", ("Een plaats: waar.", "A place: waar."))]),
    choice("Wat is een goed antwoord?", "What is a good answer?", [
      CH("Wanneer ga je naar school?", ["Op dinsdag en donderdag.", "In Haarlem.", "Twee."], 0, "When do you go to school?", ("Wanneer → een dag.", "When → a day.")),
      CH("Hoeveel broers heb jij?", ["Op maandag.", "Eén.", "Mijn broer."], 1, "How many brothers do you have?", ("Hoeveel → een getal.", "How many → a number.")),
      CH("Waar is de docent?", ["Binnen.", "Vandaag.", "Vijf."], 0, "Where is the teacher?", ("Waar → een plaats: binnen.", "Where → a place: inside.")),
      CH("Wie is dat?", ["Morgen.", "Een pen.", "Mijn zus."], 2, "Who is that?", ("Wie → een persoon.", "Who → a person.")),
      CH("Wat schrijf je?", ["Een woord.", "Op vrijdag.", "Twaalf."], 0, "What are you writing?", ("Wat → een ding: een woord.", "What → a thing: a word.")),
      CH("Hoeveel dagen ga je naar school?", ["Op school.", "Drie dagen.", "Ja."], 1, "How many days do you go to school?", ("Hoeveel → een getal: drie.", "How many → a number: three."))]),
    order([(["wanneer", "ga", "je", "naar", "school"], "Wanneer ga je naar school?", "When do you go to school?"),
           (["hoeveel", "kinderen", "heb", "je"], "Hoeveel kinderen heb je?", "How many children do you have?"),
           (["waar", "woont", "de", "docent"], "Waar woont de docent?", "Where does the teacher live?"),
           (["wie", "is", "de", "docent"], "Wie is de docent?", "Who is the teacher?")]),
    say([("Ask: When do you go to school?", "Wanneer ga je naar school?"), ("Ask: How many sisters do you have?", "Hoeveel zussen heb je?"),
         ("Answer: When do you go to school? (on Monday)", "Op maandag.")]),
  ])

# ---------------------------------------------------------------- 2.6
TENS = [("twintig", "20", "TVIN-tukh"), ("dertig", "30", "DER-tukh"), ("veertig", "40", "VAYR-tukh"), ("vijftig", "50", "VEYF-tukh"),
        ("zestig", "60", "ZES-tukh"), ("zeventig", "70", "ZAY-vun-tukh"), ("tachtig", "80", "TAHKH-tukh"), ("negentig", "90", "NAY-khun-tukh"),
        ("honderd", "100", "HON-durt")]
lessons["t2-06"] = dict(number="2.6", nl="Twintig, dertig, veertig", en="Numbers 20 to 100",
  goals=["Count in tens: twintig, dertig … honderd", "Say numbers like 24 the Dutch way: vier-en-twintig", "Hear the difference between 34 and 43"],
  sections=[
    info("De getallen 20 t/m 100", "Numbers 20 to 100", paragraphs=[
      "From 21 Dutch says the ones first, then the tens — like the old English 'four-and-twenty': 24 = vierentwintig (vier + en + twintig).",
      "It's written as one word. When two vowels meet you write ë: tweeëntwintig (22), drieëndertig (33).",
      "Careful: dertien = 13, dertig = 30. -tien is 'teen', -tig is 'ty'.",
      "Tip for English speakers: say the last digit first. 86 → zes-en-tachtig."],
      tableNl=True, table=[["Woord · Word", "Getal · Number"]] + [[n, d] for n, d, _ in TENS],
      examples=[("eenentwintig", "21"), ("vijfendertig", "35"), ("achtenveertig", "48"), ("negenennegentig", "99")]),
    vocab([V(n, d, s) for n, d, s in TENS] + [V("vierentwintig", "24", "VEER-un-tvin-tukh"), V("tweeëntwintig", "22", "TVAY-un-tvin-tukh"),
           V("vijfendertig", "35", "VEYF-un-der-tukh"), V("zesentachtig", "86", "ZES-un-tahkh-tukh")], title="Tientallen", en="Tens"),
    listen("Welk getal hoor je?", "Which number do you hear?", [
      ("vierentwintig", ["24", "42", "44"], 0), ("vijfendertig", ["35", "53", "55"], 0), ("zesentachtig", ["68", "86", "66"], 1),
      ("drieënveertig", ["34", "43", "33"], 1), ("zeventig", ["17", "70", "77"], 1), ("tachtig", ["18", "80", "88"], 1),
      ("negenenvijftig", ["59", "95", "99"], 0), ("honderd", ["10", "100", "1000"], 1)]),
    choice("Hoeveel is het?", "How much is it?", [
      CH("Hoeveel is 20 + 30?", ["veertig", "vijftig", "zestig"], 1, "How much is 20 + 30?", ("20 + 30 = 50 = vijftig.", "20 + 30 = 50 = vijftig.")),
      CH("Hoeveel is 40 + 40?", ["tachtig", "achttien", "zeventig"], 0, "How much is 40 + 40?", ("80 = tachtig (niet achttien!).", "80 = tachtig (not achttien = 18!).")),
      CH("Hoeveel is 15 + 15?", ["dertien", "dertig", "twintig"], 1, "How much is 15 + 15?", ("30 = dertig. Dertien is 13.", "30 = dertig. dertien is 13.")),
      CH("Hoeveel is 50 + 50?", ["honderd", "negentig", "vijftig"], 0, "How much is 50 + 50?", ("100 = honderd.", "100 = honderd.")),
      CH("Hoeveel is 20 + 5?", ["vijfentwintig", "twintigvijf", "vijftwintig"], 0, "How much is 20 + 5?", ("Eerst vijf, dan en, dan twintig: vijfentwintig.", "First five, then 'en', then twenty.")),
      CH("Hoeveel is 60 + 7?", ["zestigzeven", "zevenenzestig", "zesenzeventig"], 1, "How much is 60 + 7?", ("67 = zeven-en-zestig.", "67 = seven-and-sixty."))]),
    choice("Goed of fout?", "Right or wrong?", [
      CH("45 = vijfenveertig", GF, 0, None, ("Ja: vijf-en-veertig.", "Yes: five-and-forty.")),
      CH("67 = zesenzeventig", GF, 1, None, ("Fout. 67 = zevenenzestig. Zesenzeventig is 76.", "Wrong. 67 = zevenenzestig; zesenzeventig is 76.")),
      CH("22 = tweeëntwintig", GF, 0, None, ("Ja, met ë: tweeëntwintig.", "Yes, with ë: tweeëntwintig.")),
      CH("90 = negentien", GF, 1, None, ("Fout. 90 = negentig. Negentien is 19.", "Wrong. 90 = negentig; negentien is 19.")),
      CH("31 = eenendertig", GF, 0, None, ("Ja: een-en-dertig.", "Yes: one-and-thirty."))]),
    spell([("dertig", "30"), ("veertig", "40"), ("tachtig", "80"), ("zeventig", "70"), ("honderd", "100")]),
    say([("Say the number 25.", "vijfentwintig"), ("Say the number 99.", "negenennegentig"), ("Say the number 42.", "tweeënveertig")]),
  ])

# ---------------------------------------------------------------- 2.7
lessons["t2-07"] = dict(number="2.7", nl="Wat zegt u?", en="When you don't understand",
  goals=["Say that you don't understand: Sorry, ik begrijp het niet", "Ask: Wat zegt u? Wat betekent dat? Hoe schrijf je dat?", "Ask someone to speak slowly"],
  sections=[
    vocab([V("moeilijk", "difficult", "MOOY-luk"), V("veel", "a lot · many", "VAYL"), V("de mensen", "the people", "duh MEN-suh"),
           V("snel", "fast", "SNEL"), V("langzaam", "slow · slowly", "LAHNG-zaahm"), V("sorry", "sorry", "SOR-ree"),
           V("begrijpen · ik begrijp", "to understand · I understand", "buh-KHREY-puh · ik buh-KHREYP"),
           V("betekenen · het betekent", "to mean · it means", "buh-TAY-kuh-nuh · ut buh-TAY-kunt"),
           V("Wat zeg je?", "What did you say? (informal)", "vat ZEKH yuh"), V("Wat zegt u?", "Pardon? (formal)", "vat ZEKHT ew"),
           V("Wat is dat?", "What is that?", "vat IS daht"), V("Wat betekent dat?", "What does that mean?", "vat buh-TAY-kunt daht"),
           V("Hoe schrijf je dat?", "How do you write that?", "hoo SKHREYF yuh daht"),
           V("Kunt u langzaam praten?", "Can you speak slowly, please?", "KUNT ew LAHNG-zaahm PRAAH-tuh"),
           V("Sorry, ik begrijp het niet.", "Sorry, I don't understand.", "SOR-ree ik buh-KHREYP ut NEET")], title="Woorden en zinnen", en="Words and phrases"),
    info("Nederlands is moeilijk!", "Dutch is difficult!", paragraphs=[
      "You have to learn a lot of words, and many people talk fast. That's normal — use these phrases.",
      "Wat zeg je? / Wat zegt u? = 'Pardon?'. Use u with people you don't know.",
      "ik begrijp het niet = I don't understand (literally: I understand it not). Niet goes after het."]),
    text("In de les", "In class", [
      L("Maak opdracht tien in het boek.", "Do exercise ten in the book.", "Docent"), L("Sorry, wat zegt u?", "Sorry, pardon?", "Iris"),
      L("Maak opdracht tien in het boek.", "Do exercise ten in the book.", "Docent"), L("Wat betekent 'opdracht'?", "What does 'opdracht' mean?", "Iris"),
      L("Opdracht betekent 'exercise'.", "Opdracht means 'exercise'.", "Docent"), L("O, ik begrijp het. Dank u wel!", "Oh, I understand. Thank you!", "Iris")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("You didn't hear what your friend said.", ["Wat zeg je?", "Hoe schrijf je dat?", "Wat is dat?"], 0, None, ("Je hoort het niet: Wat zeg je?", "You didn't hear it: Wat zeg je?")),
      CH("You don't know what a word means.", ["Wat zegt u?", "Wat betekent dat?", "Sorry!"], 1, None, ("Een woord niet kennen: Wat betekent dat?", "Unknown word: Wat betekent dat?")),
      CH("You want to know the spelling.", ["Hoe schrijf je dat?", "Wat is dat?", "Wat zeg je?"], 0, None, ("Spelling: Hoe schrijf je dat?", "Spelling: Hoe schrijf je dat?")),
      CH("The doctor talks too fast.", ["Wat betekent dat?", "Kunt u langzaam praten?", "Hoe schrijf je dat?"], 1, None, ("Te snel: Kunt u langzaam praten?", "Too fast: Kunt u langzaam praten?")),
      CH("You see a thing and don't know the word.", ["Wat is dat?", "Wat zegt u?", "Wie is dat?"], 0, None, ("Een ding: Wat is dat?", "A thing: Wat is dat?")),
      CH("You don't understand the question.", ["Ik begrijp het niet.", "Ik schrijf het niet.", "Ik spreek het."], 0, None, ("Niet begrijpen: Ik begrijp het niet.", "Not understanding: Ik begrijp het niet."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Nederlands leren is ___.", ["moeilijk", "mensen", "sorry"], 0, "Learning Dutch is difficult.", ("Moeilijk = difficult.", "moeilijk = difficult.")),
      CH("___, ik begrijp het niet.", ["Sorry", "Snel", "Veel"], 0, "Sorry, I don't understand.", ("Sorry, ik begrijp het niet.", "Sorry, I don't understand.")),
      CH("Veel ___ praten snel.", ["mensen", "moeilijk", "betekent"], 0, "Many people talk fast.", ("Mensen = people.", "mensen = people.")),
      CH("Wat ___ 'samen'?", ["betekent", "begrijp", "snel"], 0, "What does 'samen' mean?", ("Wat betekent …?", "Wat betekent …? = What does … mean?")),
      CH("Je moet ___ woorden leren.", ["veel", "snel", "sorry"], 0, "You have to learn a lot of words.", ("Veel woorden = a lot of words.", "veel = a lot of.")),
      CH("Hij praat te ___. Ik begrijp het niet.", ["snel", "veel", "moeilijk"], 0, "He talks too fast. I don't understand.", ("Te snel praten.", "Talking too fast: te snel."))]),
    order([(["ik", "begrijp", "het", "niet"], "Ik begrijp het niet.", "I don't understand."),
           (["wat", "betekent", "dat"], "Wat betekent dat?", "What does that mean?"),
           (["hoe", "schrijf", "je", "dat"], "Hoe schrijf je dat?", "How do you write that?"),
           (["kunt", "u", "langzaam", "praten"], "Kunt u langzaam praten?", "Can you speak slowly?")]),
    say([("Say you don't understand.", "Sorry, ik begrijp het niet."), ("Ask what a word means.", "Wat betekent dat?"),
         ("Ask someone to speak slowly (formal).", "Kunt u langzaam praten?")]),
  ])

# ---------------------------------------------------------------- 2.8
lessons["t2-08"] = dict(number="2.8", nl="In de klas", en="In the classroom",
  goals=["Name things in the classroom: het potlood, de gum, het papier", "Say what people do: zitten, staan, zien", "Ask: Hoe spel je dat?"],
  sections=[
    vocab([V("de klas", "the class · the classroom", "duh KLAHS"), V("zitten", "to sit", "ZIT-tuh"), V("staan · hij staat", "to stand · he stands", "STAAHN · hey STAAHT"),
           V("zien · ik zie", "to see · I see", "ZEEN · ik ZEE"), V("het potlood", "the pencil", "ut POT-loht"), V("de gum", "the eraser · the rubber", "duh KHUM"),
           V("het papier", "the paper", "ut pah-PEER"), V("de tafel", "the table", "duh TAAH-ful"), V("de stoel", "the chair", "duh STOOL"),
           V("de deur", "the door", "duh DUR"), V("makkelijk", "easy", "MAHK-kuh-luk"), V("beginnen", "to begin · to start", "buh-KHIN-nuh"),
           V("het ding · de dingen", "the thing · the things", "ut DING · duh DING-uh"), V("Hoe spel je dat?", "How do you spell that?", "hoo SPEL yuh daht")]),
    text("Wat zie je in de klas?", "What do you see in the classroom?", [
      L("Ik zit in de klas.", "I'm sitting in the classroom."), L("De docent staat voor de klas.", "The teacher stands in front of the class."),
      L("Ik zie een tafel, een stoel en een deur.", "I see a table, a chair and a door."),
      L("Op de tafel zie ik papier, een potlood en een gum.", "On the table I see paper, a pencil and an eraser."),
      L("De les begint.", "The lesson begins."), L("'Hoe spel je potlood?' vraagt Milan.", "'How do you spell potlood?' asks Milan."),
      L("'P-O-T-L-O-O-D,' zegt de docent.", "'P-O-T-L-O-O-D,' says the teacher."), L("De opdracht is makkelijk.", "The exercise is easy.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De docent zit.", False, "The teacher is sitting.", "Nee, de docent staat voor de klas.", "No, the teacher stands in front of the class."),
      TF("Op de tafel is een gum.", True, "There's an eraser on the table.", "Ja: papier, een potlood en een gum.", "Yes: paper, a pencil and an eraser."),
      TF("Milan spelt 'potlood'.", False, "Milan spells 'potlood'.", "Nee, Milan vraagt het. De docent spelt het.", "No, Milan asks. The teacher spells it."),
      TF("De opdracht is moeilijk.", False, "The exercise is difficult.", "Nee, de opdracht is makkelijk.", "No, the exercise is easy."),
      TF("Ik zie een deur.", True, "I see a door.", "Ja: een tafel, een stoel en een deur.", "Yes: a table, a chair and a door.")]),
    match("Zoek bij elkaar", "Find the pairs", [["het potlood", "the pencil"], ["de gum", "the eraser"], ["het papier", "the paper"],
      ["de tafel", "the table"], ["de stoel", "the chair"], ["zitten", "to sit"], ["staan", "to stand"], ["makkelijk", "easy"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Wij ___ in de klas.", ["zitten", "staat", "zie"], 0, "We sit in the classroom.", ("Wij zitten.", "wij → zitten.")),
      CH("De docent ___ voor de klas.", ["zitten", "staat", "begin"], 1, "The teacher stands in front of the class.", ("Hij staat.", "hij → staat.")),
      CH("Ik schrijf met een ___.", ["potlood", "stoel", "deur"], 0, "I write with a pencil.", ("Schrijven met een potlood.", "You write with a pencil.")),
      CH("Ik ___ de docent.", ["zie", "zitten", "makkelijk"], 0, "I see the teacher.", ("Ik zie = I see.", "ik zie = I see.")),
      CH("De opdracht is niet moeilijk. De opdracht is ___.", ["makkelijk", "papier", "klein"], 0, "The exercise is not difficult. It's easy.", ("Niet moeilijk = makkelijk.", "Not difficult = easy: makkelijk.")),
      CH("Om negen uur ___ de les.", ["begint", "zitten", "staan"], 0, "At nine o'clock the lesson begins.", ("De les begint.", "The lesson begins: begint."))]),
    listen("Welk woord wordt gespeld?", "Which word is spelled?", [
      ("P-A-P-I-E-R", ["papier", "potlood", "pauze"], 0), ("G-U-M", ["gum", "gaan", "groot"], 0),
      ("K-L-A-S", ["klein", "klas", "kies"], 1), ("S-T-O-E-L", ["staan", "stoel", "school"], 1)],
      instruction="Listen to the spelling, then choose the word."),
    spell([("potlood", "pencil"), ("papier", "paper"), ("tafel", "table"), ("stoel", "chair"), ("makkelijk", "easy")]),
    say([("Ask: How do you spell that?", "Hoe spel je dat?"), ("Say: I see a table and a chair.", "Ik zie een tafel en een stoel."),
         ("Say: The exercise is easy.", "De opdracht is makkelijk.")]),
  ])

# ---------------------------------------------------------------- 2.9
lessons["t2-09"] = dict(number="2.9", nl="Een opdracht maken", en="Doing an exercise",
  goals=["Understand Dutch instructions in a course book", "Know rondje, kruisje, streep and lijn", "Use moeten: je moet …"],
  sections=[
    vocab([V("moeten · je moet", "must · you have to", "MOO-tuh · yuh MOOT"), V("kiezen · kies", "to choose · choose!", "KEE-zuh · KEES"),
           V("het antwoord", "the answer", "ut AHNT-vohrt"), V("goed", "right · good", "KHOOT"), V("fout", "wrong", "FOWT"),
           V("het rondje", "the circle", "ut RON-tyuh"), V("het kruisje", "the cross · the tick", "ut KROWS-yuh"),
           V("de streep", "the line (under a word)", "duh STRAYP"), V("de lijn", "the line (between things)", "duh LEYN"),
           V("zetten", "to put · to place", "ZET-tuh"), V("trekken", "to draw (a line) · to pull", "TREK-kuh"),
           V("typen", "to type", "TEE-puh"), V("het plaatje", "the picture", "ut PLAAHT-yuh"), V("invullen · vul in", "to fill in · fill in!", "IN-vul-luh · vul IN")]),
    info("Opdrachten in het Nederlands", "Instructions in Dutch", tableNl=True, table=[
      ["Je leest · You read", "Je doet · You do"],
      ["Kies het goede antwoord.", "Choose the right answer."], ["Zet een rondje om het goede antwoord.", "Circle the right answer."],
      ["Zet een kruisje.", "Put a cross / tick in the box."], ["Zet een streep onder het woord.", "Underline the word."],
      ["Trek een lijn. · Zoek bij elkaar.", "Draw a line. · Match the pairs."], ["Vul in.", "Fill in (the gaps)."],
      ["Typ het woord.", "Type the word."], ["Lees · Luister · Schrijf op.", "Read · Listen · Write down."]],
      paragraphs=["Course books and tests (also the inburgering exam) use these instructions — worth knowing by heart.",
                  "moeten = must / have to: Je moet een rondje zetten = You have to draw a circle."]),
    choice("Wat moet je doen?", "What do you have to do?", [
      CH("Zet een kruisje.", ["Put a cross in the box.", "Draw a circle.", "Type a word."], 0, None, ("Een kruisje = ×.", "kruisje = a small cross ×.")),
      CH("Zet een rondje om het antwoord.", ["Underline the answer.", "Circle the answer.", "Cross out the answer."], 1, None, ("Een rondje = ○.", "rondje = a circle ○.")),
      CH("Zet een streep onder het woord.", ["Underline the word.", "Write the word.", "Read the word."], 0, None, ("Een streep onder = underline.", "streep onder = underline.")),
      CH("Trek een lijn.", ["Draw a line.", "Pull the door.", "Draw a picture."], 0, None, ("Een lijn trekken = draw a line.", "lijn trekken = draw a line.")),
      CH("Vul in.", ["Fill in.", "Look up.", "Listen."], 0, None, ("Invullen = fill in.", "invullen = fill in.")),
      CH("Kies het goede antwoord.", ["Write the answer.", "Choose the right answer.", "Say the answer."], 1, None, ("Kiezen = choose.", "kiezen = to choose.")),
      CH("Typ het woord.", ["Spell the word.", "Type the word.", "Say the word."], 1, None, ("Typen = type.", "typen = to type.")),
      CH("Kijk naar het plaatje.", ["Look at the picture.", "Draw a picture.", "Find the picture."], 0, None, ("Een plaatje = a picture.", "plaatje = picture."))]),
    match("Zoek bij elkaar", "Find the pairs", [["het rondje", "the circle ○"], ["het kruisje", "the cross ×"], ["de streep", "the underline"],
      ["de lijn", "the line"], ["kiezen", "to choose"], ["typen", "to type"], ["het plaatje", "the picture"], ["fout", "wrong"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Je ___ het goede antwoord kiezen.", ["moet", "moeten", "kies"], 0, "You have to choose the right answer.", ("Je moet: jij → moet.", "jij/je → moet.")),
      CH("Wij ___ veel opdrachten maken.", ["moet", "moeten", "maakt"], 1, "We have to do a lot of exercises.", ("Wij moeten.", "wij → moeten.")),
      CH("Zet een ___ om het goede antwoord.", ["rondje", "lijn", "plaatje"], 0, "Put a circle around the right answer.", ("Een rondje om iets heen.", "A circle goes around something.")),
      CH("Het antwoord is niet goed. Het is ___.", ["fout", "makkelijk", "klein"], 0, "The answer is not right. It's wrong.", ("Niet goed = fout.", "Not right = fout.")),
      CH("Ik ___ de zin op de computer.", ["typ", "trek", "kies"], 0, "I type the sentence on the computer.", ("Op de computer typ je.", "On a computer you type.")),
      CH("Trek een ___ van het woord naar het plaatje.", ["lijn", "rondje", "kruisje"], 0, "Draw a line from the word to the picture.", ("Van A naar B: een lijn.", "From A to B: a line."))]),
    order([(["je", "moet", "een", "rondje", "zetten"], "Je moet een rondje zetten.", "You have to draw a circle."),
           (["kies", "het", "goede", "antwoord"], "Kies het goede antwoord.", "Choose the right answer."),
           (["zet", "een", "streep", "onder", "het", "woord"], "Zet een streep onder het woord.", "Underline the word.")]),
    say([("Say: I have to do an exercise.", "Ik moet een opdracht maken."), ("Say: The answer is wrong.", "Het antwoord is fout."),
         ("Say: Choose the right answer.", "Kies het goede antwoord.")]),
  ])

# ---------------------------------------------------------------- 2.10
MONTHS = [("januari", "January", "yah-new-AAH-ree"), ("februari", "February", "fay-brew-AAH-ree"), ("maart", "March", "MAAHRT"),
          ("april", "April", "ah-PRIL"), ("mei", "May", "MEY"), ("juni", "June", "YEW-nee"), ("juli", "July", "YEW-lee"),
          ("augustus", "August", "ow-KHUS-tus"), ("september", "September", "sep-TEM-bur"), ("oktober", "October", "ok-TOH-bur"),
          ("november", "November", "noh-VEM-bur"), ("december", "December", "day-SEM-bur")]
lessons["t2-10"] = dict(number="2.10", nl="De maanden van het jaar", en="The months of the year",
  goals=["Know the twelve months", "Say and read a date: 3 maart, 12-05", "Know that the Dutch write the day before the month"],
  sections=[
    vocab([V(n, e, s) for n, e, s in MONTHS] + [V("het jaar", "the year", "ut YAAHR"), V("de maand · de maanden", "the month · the months", "duh MAAHNT · duh MAAHN-duh"),
           V("de datum", "the date", "duh DAAH-tum"), V("eerste", "first", "AYR-stuh"), V("laatste", "last", "LAAHT-stuh"),
           V("de verjaardag", "the birthday", "duh vur-YAAHR-dahkh")]),
    info("Datums", "Dates", paragraphs=[
      "Een jaar heeft twaalf maanden. Months have no capital letter: maart, not Maart.",
      "Dutch dates go day – month – year: 4-7-2026 is 4 July 2026, not April 7! (In the US you'd write 7/4/2026.)",
      "Say a date as a normal number + month: 1 mei = één mei, 25 december = vijfentwintig december.",
      "Wat is de datum? — Het is vandaag 3 maart. (What's the date? — Today is 3 March.)"],
      examples=[("Januari is de eerste maand.", "January is the first month."), ("December is de laatste maand.", "December is the last month."),
                ("Mijn verjaardag is in juli.", "My birthday is in July.")]),
    match("Zoek bij elkaar", "Find the pairs", [[n, e] for n, e, _ in MONTHS[:8]]),
    choice("Welke maand komt erna?", "Which month comes next?", [
      CH("januari, februari, ___", ["maart", "mei", "april"], 0, None, ("Na februari komt maart.", "After February comes March.")),
      CH("april, mei, ___", ["juli", "juni", "maart"], 1, None, ("Na mei komt juni.", "After May comes June.")),
      CH("juni, juli, ___", ["augustus", "september", "april"], 0, None, ("Na juli komt augustus.", "After July comes August.")),
      CH("september, oktober, ___", ["december", "november", "januari"], 1, None, ("Na oktober komt november.", "After October comes November.")),
      CH("november, december, ___", ["januari", "februari", "oktober"], 0, None, ("Na december begint het jaar weer: januari.", "After December the year starts again: January."))]),
    choice("Wat is de datum?", "What is the date?", [
      CH("12-05", ["twaalf mei", "vijf december"], 0, None, ("Eerst de dag, dan de maand: 12 mei.", "Day first, then month: 12 May.")),
      CH("04-07", ["vier juli", "zeven april"], 0, None, ("Dag 4, maand 7 (juli).", "Day 4, month 7 (July).")),
      CH("31-12", ["eenendertig december", "twaalf maart"], 0, None, ("Dag 31, maand 12: de laatste dag van het jaar.", "Day 31, month 12: the last day of the year.")),
      CH("01-03", ["één maart", "drie januari"], 0, None, ("Dag 1, maand 3 (maart).", "Day 1, month 3 (March).")),
      CH("10-11", ["tien november", "elf oktober"], 0, None, ("Dag 10, maand 11 (november).", "Day 10, month 11 (November)."))],
      instruction="Dutch dates: day – month."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Een jaar heeft twaalf maanden.", True, "A year has twelve months.", "Ja, twaalf.", "Yes, twelve."),
      TF("Januari is de laatste maand.", False, "January is the last month.", "Nee, januari is de eerste maand.", "No, January is the first month."),
      TF("December is de laatste maand.", True, "December is the last month.", "Ja.", "Yes."),
      TF("Februari heeft dertig dagen.", False, "February has thirty days.", "Nee, 28 (of 29) dagen.", "No, 28 (or 29) days."),
      TF("Maandag is een maand.", False, "Monday is a month.", "Nee, maandag is een dag.", "No, Monday is a day.")]),
    listen("Welke maand hoor je?", "Which month do you hear?", [
      ("juni", ["juni", "juli"], 0), ("juli", ["juni", "juli"], 1), ("maart", ["maart", "mei"], 0), ("augustus", ["april", "augustus"], 1)]),
    spell([("maart", "March"), ("juni", "June"), ("augustus", "August"), ("datum", "date"), ("laatste", "last")]),
    say([("Say: Today is the first of May.", "Het is vandaag één mei."), ("Say: My birthday is in July.", "Mijn verjaardag is in juli."),
         ("Ask: What is the date?", "Wat is de datum?")]),
  ])

# ---------------------------------------------------------------- 2.11
lessons["t2-11"] = dict(number="2.11", nl="In de pauze", en="In the break: something to drink",
  goals=["Offer and ask for a drink: Wil je koffie?", "Say yes or no politely: Ja, graag. · Nee, dank je.", "Use alsjeblieft and dank je wel"],
  sections=[
    vocab([V("de koffie", "the coffee", "duh KOF-fee"), V("de thee", "the tea", "duh TAY"), V("de melk", "the milk", "duh MELK"),
           V("de suiker", "the sugar", "duh SOW-kur"), V("het water", "the water", "ut VAAH-tur"), V("drinken", "to drink", "DRINK-uh"),
           V("willen · ik wil", "to want · I want", "VIL-luh · ik VIL"), V("Wil je wat drinken?", "Would you like something to drink?", "VIL yuh vat DRINK-uh"),
           V("Ja, graag.", "Yes, please.", "YAA KHRAAHKH"), V("Nee, dank je.", "No, thank you.", "NAY DAHNK yuh"),
           V("alsjeblieft", "please · here you are", "AHL-shuh-bleeft"), V("dank je wel", "thank you", "DAHNK yuh vel"),
           V("op school", "at school", "op SKHOHL")]),
    text("Koffie of thee?", "Coffee or tea?", [
      L("Hoi Tariq! Het is pauze. Wil je wat drinken?", "Hi Tariq! It's break time. Would you like something to drink?", "Lotte"),
      L("Ja, graag.", "Yes, please.", "Tariq"), L("Koffie of thee?", "Coffee or tea?", "Lotte"), L("Thee, graag.", "Tea, please.", "Tariq"),
      L("Met suiker?", "With sugar?", "Lotte"), L("Nee, dank je. Wel met melk.", "No, thanks. With milk, though.", "Tariq"),
      L("Alsjeblieft, thee met melk.", "Here you are, tea with milk.", "Lotte"), L("Dank je wel!", "Thank you!", "Tariq")]),
    info("Ja, graag · Nee, dank je", "Yes please · No thanks", paragraphs=[
      "Ja, graag = yes, please. Nee, dank je = no, thanks. Formal (u): Nee, dank u.",
      "Alsjeblieft has two jobs: 'please' when you ask (Koffie, alsjeblieft) and 'here you are' when you give something (Alsjeblieft, je koffie). English speakers often forget the second one!",
      "With u it's alstublieft: Alstublieft, meneer."]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het is pauze.", True, "It's break time.", "Ja, Lotte zegt: 'Het is pauze.'", "Yes, Lotte says so."),
      TF("Tariq wil koffie.", False, "Tariq wants coffee.", "Nee, Tariq wil thee.", "No, Tariq wants tea."),
      TF("Tariq wil suiker.", False, "Tariq wants sugar.", "Nee, dank je: geen suiker.", "No thanks: no sugar."),
      TF("Tariq wil melk.", True, "Tariq wants milk.", "Ja: wel met melk.", "Yes: with milk."),
      TF("Tariq zegt: 'Dank je wel!'", True, "Tariq says: 'Thank you!'", "Ja, hij krijgt thee en zegt dank je wel.", "Yes, he gets tea and says thank you.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("Wil je koffie? (yes)", ["Ja, graag.", "Nee, dank je.", "Alsjeblieft."], 0, "Would you like coffee?", ("Ja = ja, graag.", "Yes → Ja, graag.")),
      CH("Wil je suiker? (no)", ["Ja, graag.", "Nee, dank je.", "Dank je wel."], 1, "Would you like sugar?", ("Nee → nee, dank je.", "No → Nee, dank je.")),
      CH("You give your friend a cup of tea.", ["Alsjeblieft.", "Dank je wel.", "Nee, dank je."], 0, None, ("Iets geven: alsjeblieft.", "Giving something: alsjeblieft.")),
      CH("You get a cup of coffee.", ["Alsjeblieft.", "Dank je wel.", "Graag."], 1, None, ("Iets krijgen: dank je wel.", "Getting something: dank je wel.")),
      CH("Waar ben je in de pauze?", ["Op school.", "In school.", "Met school."], 0, "Where are you in the break?", ("Op school = at school.", "at school = op school.")),
      CH("Koffie of thee?", ["Thee, graag.", "Ja, dank je.", "Alsjeblieft, koffie?"], 0, "Coffee or tea?", ("Je kiest: thee, graag.", "You choose: Thee, graag."))]),
    listen("Wat hoor je?", "What do you hear?", [
      ("de koffie", ["de koffie", "de thee", "de melk"], 0), ("de suiker", ["de suiker", "de school", "de melk"], 0),
      ("de melk", ["de thee", "de melk", "het water"], 1), ("het water", ["de koffie", "het water", "de suiker"], 1)]),
    order([(["wil", "je", "wat", "drinken"], "Wil je wat drinken?", "Would you like something to drink?"),
           (["koffie", "met", "melk", "graag"], "Koffie met melk, graag.", "Coffee with milk, please."),
           (["nee", "dank", "je"], "Nee, dank je.", "No, thank you.")]),
    say([("Offer someone a drink.", "Wil je wat drinken?"), ("Answer: Wil je thee? (yes)", "Ja, graag."),
         ("Give someone their coffee.", "Alsjeblieft."), ("Say thank you.", "Dank je wel!")]),
  ])

# ---------------------------------------------------------------- 2.12
lessons["t2-12"] = dict(number="2.12", nl="Woorden met -ch of -sch", en="The sounds ch and sch", uitspraak="medeklinkers",
  goals=["Say ch like the Dutch g (in the throat)", "Say sch as s + ch — not 'sh' and not 'sk'", "Hear ch and sch in words"],
  sections=[
    info("ch en sch", "ch and sch", tableNl=True, table=[
      ["Je ziet · You see", "Je zegt · You say", "Woorden · Words"],
      ["ch", "the throaty g sound (like Scottish 'loch')", "acht · lachen · licht · nacht · dochter · opdracht"],
      ["sch", "s + ch: s-ch", "school · schrijven · schoen · schip · schaap"]],
      paragraphs=["ch never sounds like English 'ch' (church) in Dutch words: acht sounds like 'ahkht'.",
                  "school is not 'skool' and not 'shool': say s, then the throaty ch: s-khool.",
                  "At the very end of a word, -isch sounds like 'ies': praktisch = prak-ties. You'll see that later."]),
    vocab([V("acht", "eight", "AHKHT"), V("lachen", "to laugh", "LAH-khuh"), V("het licht", "the light", "ut LIKHT"), V("de nacht", "the night", "duh NAHKHT"),
           V("de opdracht", "the exercise", "duh OP-drahkht"), V("de school", "the school", "duh SKHOHL"), V("schrijven", "to write", "SKHREY-vuh"),
           V("de schoen", "the shoe", "duh SKHOON"), V("het schip", "the ship", "ut SKHIP"), V("het schaap", "the sheep", "ut SKHAAHP"),
           V("schoon", "clean", "SKHOHN")]),
    repeat([("acht", "eight"), ("lachen", "to laugh"), ("de nacht", "the night"), ("de school", "the school"), ("schrijven", "to write"),
            ("de schoen", "the shoe"), ("het schaap", "the sheep"), ("schoon", "clean")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("schoen", ["schoen", "zoen"], 0), ("schaap", ["schaap", "slaap"], 0),
      ("lachen", ["lachen", "laken"], 0), ("nacht", ["nacht", "nat"], 0)],
      instruction="Listen: do you hear ch or sch?"),
    tf("Waar of niet waar?", "True or not true?", [
      TF("In 'school' hoor je s en ch.", True, "In 'school' you hear s and ch.", "Ja: s-ch-ool.", "Yes: s-ch-ool."),
      TF("Je zegt 'school' als het Engelse 'shoe'.", False, "You say 'school' like English 'shoe'.", "Nee, geen sh: s + ch.", "No, no 'sh': s + ch."),
      TF("ch klinkt als de Nederlandse g.", True, "ch sounds like the Dutch g.", "Ja, achter in je keel.", "Yes, at the back of your throat."),
      TF("In 'acht' hoor je een k.", False, "In 'acht' you hear a k.", "Nee, je hoort ch: ahkht.", "No, you hear ch: ahkht."),
      TF("In 'schrijven' zeg je 'sk'.", False, "In 'schrijven' you say 'sk'.", "Nee: s + ch, s-chrijven.", "No: s + ch.")]),
    choice("ch of sch?", "ch or sch?", [
      CH("de ___oen (shoe)", ["ch", "sch"], 1, None, ("schoen", "schoen")), CH("a___t (8)", ["ch", "sch"], 0, None, ("acht", "acht")),
      CH("___ool (school)", ["ch", "sch"], 1, None, ("school", "school")), CH("do___ter (daughter)", ["ch", "sch"], 0, None, ("dochter", "dochter")),
      CH("___rijven (to write)", ["ch", "sch"], 1, None, ("schrijven", "schrijven")), CH("li___t (light)", ["ch", "sch"], 0, None, ("licht", "licht"))]),
    spell([("acht", "eight"), ("school", "school"), ("nacht", "night"), ("schoen", "shoe"), ("schrijven", "to write")]),
    say([("Say: eight", "acht"), ("Say: I'm going to school.", "Ik ga naar school."), ("Try: Eight sheep go to school.", "Acht schapen gaan naar school.")]),
  ])

# ---------------------------------------------------------------- 2.13
lessons["t2-13"] = dict(number="2.13", nl="Ik drink, hij drinkt, wij drinken", en="Present tense of regular verbs (1)",
  goals=["Find the ik-form (stem) of a verb: drinken → drink", "Add -t for jij, u, hij and zij: jij drinkt", "Use the whole verb for wij, jullie, zij: wij drinken"],
  sections=[
    info("Regelmatige werkwoorden", "Regular verbs", tableNl=True, table=[
      ["", "drinken", "werken", "luisteren"], ["ik", "drink", "werk", "luister"], ["jij / je", "drinkt (drink jij?)", "werkt", "luistert"],
      ["u", "drinkt", "werkt", "luistert"], ["hij / zij / het", "drinkt", "werkt", "luistert"],
      ["wij / we", "drinken", "werken", "luisteren"], ["jullie", "drinken", "werken", "luisteren"], ["zij / ze", "drinken", "werken", "luisteren"]],
      paragraphs=["zijn and hebben are irregular. Most verbs are regular and follow one pattern.",
                  "ik-vorm (the stem) = the whole verb minus -en: drink(en) → drink.",
                  "jij, u, hij, zij, het: stem + t → drinkt. wij, jullie, zij (they): the whole verb → drinken.",
                  "In a question with jij the verb comes first and loses the t: Drink jij koffie?"],
      examples=[("Ik drink koffie.", "I drink coffee."), ("Hij werkt vandaag.", "He works today."), ("Wij luisteren naar de docent.", "We listen to the teacher."),
                ("Drink jij thee?", "Do you drink tea?")]),
    vocab([V("drinken", "to drink", "DRINK-uh"), V("werken", "to work", "VER-kuh"), V("luisteren", "to listen", "LOWS-tuh-ruh"),
           V("typen", "to type", "TEE-puh"), V("begrijpen", "to understand", "buh-KHREY-puh"), V("kijken", "to look · to watch", "KEY-kuh"),
           V("helpen", "to help", "HEL-puh"), V("de ik-vorm", "the I-form (stem)", "duh IK-vorm"), V("het hele werkwoord", "the whole verb (infinitive)", "ut HAY-luh VERK-vohrt")]),
    conj([("Ik ___ koffie.", "drinken", "drink", "I drink coffee.", "ik = ik-vorm: drink.", "ik = stem: drink."),
          ("Hij ___ thee.", "drinken", "drinkt", "He drinks tea.", "hij = ik-vorm + t: drinkt.", "hij = stem + t."),
          ("Wij ___ melk.", "drinken", "drinken", "We drink milk.", "wij = hele werkwoord: drinken.", "wij = whole verb."),
          ("Jij ___ vandaag.", "werken", "werkt", "You work today.", "jij = ik-vorm + t: werkt.", "jij = stem + t."),
          ("Jullie ___ op maandag.", "werken", "werken", "You work on Mondays.", "jullie = hele werkwoord.", "jullie = whole verb."),
          ("Ik ___ naar de docent.", "luisteren", "luister", "I listen to the teacher.", "ik = ik-vorm: luister.", "ik = stem: luister."),
          ("Zij ___ naar de docent.", "luisteren", ["luistert", "luisteren"], "She listens / they listen to the teacher.", "Eén vrouw: luistert. Meer mensen: luisteren.", "She: luistert. They: luisteren."),
          ("U ___ de zin.", "typen", "typt", "You type the sentence.", "u = ik-vorm + t: typt.", "u = stem + t: typt."),
          ("Ik ___ het niet.", "begrijpen", "begrijp", "I don't understand it.", "ik = ik-vorm: begrijp.", "ik = stem: begrijp."),
          ("Hij ___ naar het bord.", "kijken", "kijkt", "He looks at the board.", "hij = ik-vorm + t: kijkt.", "hij = stem + t: kijkt.")]),
    choice("Goed of fout?", "Right or wrong?", [
      CH("Ik drinkt koffie.", GF, 1, None, ("Fout. Ik drink koffie (geen t).", "Wrong. ik → drink (no t).")),
      CH("Zij werkt vandaag.", GF, 0, None, ("Goed: zij (she) → werkt.", "Right: she → werkt.")),
      CH("Wij luistert naar de docent.", GF, 1, None, ("Fout. Wij luisteren.", "Wrong. wij → luisteren.")),
      CH("Drinkt jij thee?", GF, 1, None, ("Fout. In een vraag: Drink jij thee?", "Wrong. In a question: Drink jij?")),
      CH("Jullie begrijpen het.", GF, 0, None, ("Goed: jullie → begrijpen.", "Right: jullie → begrijpen.")),
      CH("Hij help de vrouw.", GF, 1, None, ("Fout. Hij helpt (ik-vorm + t).", "Wrong. hij → helpt."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik ___ de zin niet.", ["begrijp", "begrijpt", "begrijpen"], 0, "I don't understand the sentence.", ("ik → begrijp", "ik → begrijp")),
      CH("Jij ___ het niet goed.", ["luister", "luistert", "luisteren"], 1, "You aren't listening well.", ("jij → luistert", "jij → luistert")),
      CH("U ___ het woord goed.", ["typ", "typt", "typen"], 1, "You type the word correctly.", ("u → typt", "u → typt")),
      CH("Eva en Ruben ___ veel koffie.", ["drink", "drinkt", "drinken"], 2, "Eva and Ruben drink a lot of coffee.", ("Twee mensen (zij) → drinken.", "Two people (they) → drinken.")),
      CH("___ jij naar de docent?", ["Kijk", "Kijkt", "Kijken"], 0, "Are you looking at the teacher?", ("Vraag met jij: kijk jij (zonder t).", "Question with jij: no t.")),
      CH("Wij ___ de docent.", ["help", "helpt", "helpen"], 2, "We help the teacher.", ("wij → helpen", "wij → helpen"))]),
    order([(["drink", "jij", "koffie"], "Drink jij koffie?", "Do you drink coffee?"),
           (["werken", "jullie", "vandaag"], "Werken jullie vandaag?", "Are you working today?"),
           (["hij", "luistert", "naar", "de", "docent"], "Hij luistert naar de docent.", "He listens to the teacher.")]),
    say([("Say: I drink tea.", "Ik drink thee."), ("Say: She works on Monday.", "Zij werkt op maandag."), ("Ask: Do you drink coffee?", "Drink jij koffie?")]),
  ])

# ---------------------------------------------------------------- 2.14
lessons["t2-14"] = dict(number="2.14", nl="Begrijp je het?", en="Do you get it? Working in class",
  goals=["Use weten (to know): ik weet het niet", "Talk about a text: de titel, de bladzijde", "Say goed or fout, and ask: Welke bladzijde?"],
  sections=[
    vocab([V("de les", "the lesson", "duh LES"), V("kijken (naar)", "to look (at)", "KEY-kuh"), V("goed · fout", "right · wrong", "KHOOT · FOWT"),
           V("weg", "gone · missing", "VEKH"), V("de titel", "the title", "duh TEE-tul"), V("de bladzijde", "the page", "duh BLAHT-zey-duh"),
           V("de puzzel", "the puzzle", "duh PUZ-zul"), V("weten · ik weet", "to know · I know", "VAY-tuh · ik VAYT"),
           V("Ik weet het niet.", "I don't know.", "ik VAYT ut NEET"), V("welk · welke", "which", "VELK · VEL-kuh"),
           V("Klopt!", "That's right!", "KLOPT")]),
    info("Weten of begrijpen?", "To know or to understand?", paragraphs=[
      "weten = to know (a fact): Ik weet het antwoord. — begrijpen = to understand: Ik begrijp de tekst.",
      "weten is a bit irregular: ik weet, jij weet, hij weet (no extra t!), wij weten.",
      "welke with de-words, welk with het-words: Welke bladzijde? Welk boek? (You'll learn de and het later.)"],
      examples=[("Ik weet het niet.", "I don't know."), ("Begrijp je het?", "Do you understand?"), ("Welke bladzijde is het?", "Which page is it?")]),
    text("We lezen een tekst", "We read a text", [
      L("We lezen vandaag een tekst. Welke bladzijde is het, Sofie?", "Today we're reading a text. Which page is it, Sofie?", "Docent"),
      L("Ik weet het niet.", "I don't know.", "Sofie"), L("Bladzijde vijfentwintig.", "Page twenty-five.", "Milan"),
      L("Goed, Milan. Wat is de titel van de tekst?", "Right, Milan. What is the title of the text?", "Docent"),
      L("De titel is 'Een dag op school'.", "The title is 'A day at school'.", "Sofie"), L("Klopt! Begrijp je de tekst, Sofie?", "That's right! Do you understand the text, Sofie?", "Docent"),
      L("Ja, ik begrijp het.", "Yes, I understand it.", "Sofie"), L("Mooi. Nu maken we de puzzel.", "Good. Now we'll do the puzzle.", "Docent")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Sofie weet de bladzijde.", False, "Sofie knows the page.", "Nee, ze zegt: 'Ik weet het niet.'", "No, she says: 'I don't know.'"),
      TF("De tekst staat op bladzijde vijfentwintig.", True, "The text is on page 25.", "Ja, Milan zegt het.", "Yes, Milan says so."),
      TF("De titel is 'Een dag op school'.", True, "The title is 'A day at school'.", "Klopt!", "That's right!"),
      TF("Sofie begrijpt de tekst niet.", False, "Sofie doesn't understand the text.", "Nee, ze zegt: 'Ja, ik begrijp het.'", "No, she says she understands it."),
      TF("Na de tekst maken ze een puzzel.", True, "After the text they do a puzzle.", "Ja: 'Nu maken we de puzzel.'", "Yes: 'Now we'll do the puzzle.'")]),
    choice("Weten of begrijpen?", "Know or understand?", [
      CH("Ik ___ het antwoord niet. (know)", ["weet", "begrijp"], 0, "I don't know the answer.", ("Een feit weten: weet.", "Knowing a fact: weet.")),
      CH("Ik ___ de tekst. (understand)", ["weet", "begrijp"], 1, "I understand the text.", ("Begrijpen = understand.", "begrijpen = to understand.")),
      CH("Hij ___ het niet. (knows)", ["weet", "weett"], 0, "He doesn't know.", ("Hij weet — geen extra t.", "hij weet — no extra t.")),
      CH("Wij ___ de titel. (know)", ["weet", "weten"], 1, "We know the title.", ("wij → weten", "wij → weten")),
      CH("___ je de opdracht? (understand)", ["Weet", "Begrijp"], 1, "Do you understand the exercise?", ("Begrijp je …? = Do you understand …?", "Begrijp je …? = Do you understand?"))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("De tekst staat op ___ twaalf.", ["bladzijde", "titel", "les"], 0, "The text is on page twelve.", ("Een getal bij een boek: bladzijde.", "A number in a book: page.")),
      CH("Het antwoord is niet goed. Het is ___.", ["fout", "weg", "titel"], 0, "The answer isn't right. It's wrong.", ("Niet goed = fout.", "Not right = fout.")),
      CH("Mijn pen is ___. Ik zie hem niet.", ["weg", "fout", "goed"], 0, "My pen is gone. I can't see it.", ("Weg = gone, missing.", "weg = gone, missing.")),
      CH("De ___ begint om negen uur.", ["les", "titel", "puzzel"], 0, "The lesson starts at nine.", ("De les begint.", "The lesson begins.")),
      CH("___ bladzijde is het?", ["Welke", "Welk", "Wie"], 0, "Which page is it?", ("de bladzijde → welke.", "de-word → welke.")),
      CH("De cursisten ___ naar het bord.", ["kijken", "kijkt", "kijk"], 0, "The learners look at the board.", ("Meer mensen → kijken.", "More people → kijken."))]),
    listen("Welke bladzijde?", "Which page?", [
      ("bladzijde achtendertig", ["38", "83", "28"], 0), ("bladzijde zeventien", ["7", "17", "70"], 1),
      ("bladzijde vierenvijftig", ["45", "54", "44"], 1), ("bladzijde negentig", ["19", "90", "99"], 1)]),
    say([("Say you don't know.", "Ik weet het niet."), ("Ask which page it is.", "Welke bladzijde is het?"), ("Say: I understand it.", "Ik begrijp het.")]),
  ])

# ---------------------------------------------------------------- 2.15
lessons["t2-15"] = dict(number="2.15", nl="Alsjeblieft, dank je wel", en="Please, thank you, you're welcome",
  goals=["Say the right thing when you ask, give, get or help", "Use the polite forms: alstublieft, dank u wel", "Ask for help: Wil je mij helpen?"],
  sections=[
    vocab([V("vragen · hij vraagt", "to ask · he asks", "VRAAH-khuh · hey VRAAHKHT"), V("geven · hij geeft", "to give · he gives", "KHAY-vuh · hey KHAYFT"),
           V("krijgen · hij krijgt", "to get · he gets", "KREY-khuh · hey KREYKHT"), V("helpen", "to help", "HEL-puh"), V("iemand", "someone", "EE-mahnt"),
           V("bedankt", "thanks", "buh-DAHNKT"), V("Graag gedaan.", "You're welcome.", "KHRAAHKH khuh-DAAHN"),
           V("alstublieft", "please · here you are (formal)", "AHL-stew-bleeft"), V("dank u wel", "thank you (formal)", "DAHNK ew vel"),
           V("Mag ik …?", "May I have …? · Can I …?", "MAHKH ik"), V("Wil je mij helpen?", "Will you help me?", "VIL yuh mey HEL-puh")]),
    info("Wat zeg je?", "What do you say?", tableNl=True, table=[
      ["Je … · You …", "jij (informal)", "u (formal)"],
      ["vraagt iets · ask for something", "…, alsjeblieft. · Ja, graag.", "…, alstublieft."],
      ["geeft iets · give something", "Alsjeblieft.", "Alstublieft."],
      ["krijgt iets · get something", "Dank je wel. · Bedankt.", "Dank u wel."],
      ["helpt iemand · help someone, they thank you", "Graag gedaan.", "Graag gedaan."]]),
    text("In de kantine", "In the canteen", [
      L("Mag ik een koffie, alstublieft?", "May I have a coffee, please?", "Eva"), L("Alstublieft, een koffie.", "Here you are, a coffee.", "Medewerker"),
      L("Dank u wel.", "Thank you.", "Eva"), L("Graag gedaan.", "You're welcome.", "Medewerker"),
      L("Eva, wil je mij helpen? Ik begrijp de opdracht niet.", "Eva, will you help me? I don't understand the exercise.", "Ruben"),
      L("Ja hoor. Kijk, je moet een rondje zetten.", "Sure. Look, you have to draw a circle.", "Eva"),
      L("O ja! Bedankt, Eva.", "Oh yes! Thanks, Eva.", "Ruben"), L("Graag gedaan!", "You're welcome!", "Eva")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Eva vraagt een thee.", False, "Eva asks for a tea.", "Nee, ze vraagt een koffie.", "No, she asks for a coffee."),
      TF("Eva zegt 'u' tegen de medewerker.", True, "Eva says 'u' to the staff member.", "Ja: alstublieft, dank u wel.", "Yes: alstublieft, dank u wel."),
      TF("Ruben begrijpt de opdracht.", False, "Ruben understands the exercise.", "Nee, hij begrijpt de opdracht niet.", "No, he doesn't understand it."),
      TF("Eva helpt Ruben.", True, "Eva helps Ruben.", "Ja: 'Kijk, je moet een rondje zetten.'", "Yes, she explains it."),
      TF("Ruben zegt: 'Graag gedaan.'", False, "Ruben says: 'You're welcome.'", "Nee, Ruben zegt 'Bedankt'. Eva zegt 'Graag gedaan'.", "No, Ruben says thanks; Eva says you're welcome.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("You give your friend a book.", ["Alsjeblieft.", "Dank je wel.", "Graag gedaan."], 0, None, ("Iets geven: alsjeblieft.", "Giving: alsjeblieft.")),
      CH("A friend gives you a pen.", ["Alsjeblieft.", "Bedankt!", "Graag gedaan."], 1, None, ("Iets krijgen: bedankt / dank je wel.", "Getting: bedankt.")),
      CH("You helped someone. They say 'Dank je wel!'", ["Alsjeblieft.", "Graag gedaan.", "Ja, graag."], 1, None, ("Na 'dank je wel': graag gedaan.", "After a thank-you: graag gedaan.")),
      CH("You hand the doctor a form.", ["Alstublieft.", "Alsjeblieft.", "Bedankt."], 0, None, ("Tegen de dokter: u → alstublieft.", "To the doctor (u): alstublieft.")),
      CH("A shop assistant gives you your change.", ["Graag gedaan.", "Dank u wel.", "Alstublieft."], 1, None, ("Iets krijgen, formeel: dank u wel.", "Getting something, formal: dank u wel.")),
      CH("You need help with an exercise.", ["Wil je mij helpen?", "Graag gedaan.", "Mag ik?"], 0, None, ("Hulp vragen: Wil je mij helpen?", "Asking for help: Wil je mij helpen?")),
      CH("You'd like a glass of water in a café.", ["Mag ik een water, alstublieft?", "Alsjeblieft, water.", "Graag gedaan, water."], 0, None, ("Vragen: Mag ik …, alstublieft?", "Asking: Mag ik …, alstublieft?"))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Hij ___ zijn zus een boek.", ["geeft", "krijgt", "vraagt"], 0, "He gives his sister a book.", ("Iets aan iemand geven: geeft.", "Giving something to someone: geeft.")),
      CH("Zij ___ een cadeau van haar moeder.", ["geeft", "krijgt", "helpt"], 1, "She gets a present from her mother.", ("Van iemand krijgen: krijgt.", "Getting from someone: krijgt.")),
      CH("Wil je mij ___?", ["helpen", "geeft", "bedankt"], 0, "Will you help me?", ("Wil je mij helpen?", "Will you help me?")),
      CH("Ik zie ___ in de klas.", ["iemand", "graag", "bedankt"], 0, "I see someone in the classroom.", ("Iemand = someone.", "iemand = someone.")),
      CH("'Dank je wel!' — '___ gedaan!'", ["Graag", "Bedankt", "Alsjeblieft"], 0, "'Thank you!' — 'You're welcome!'", ("Graag gedaan = you're welcome.", "Graag gedaan = you're welcome."))]),
    order([(["wil", "je", "mij", "helpen"], "Wil je mij helpen?", "Will you help me?"),
           (["mag", "ik", "een", "koffie", "alstublieft"], "Mag ik een koffie, alstublieft?", "May I have a coffee, please?"),
           (["graag", "gedaan"], "Graag gedaan.", "You're welcome.")]),
    say([("Ask for a tea, politely.", "Mag ik een thee, alstublieft?"), ("Say thank you to a stranger.", "Dank u wel."),
         ("Someone thanks you. Answer.", "Graag gedaan."), ("Ask a classmate for help.", "Wil je mij helpen?")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
