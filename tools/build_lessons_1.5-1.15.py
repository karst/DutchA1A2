import json, os
OUT = "/home/claude/dutcha1a2/public/data/lessons"

def V(nl, en, say, note=None):
    d = {"nl": nl, "en": en, "say": say}
    if note: d["note"] = note
    return d
def L(nl, en, who=None):
    d = {"nl": nl, "en": en}
    if who: d = {"who": who, **d}
    return d
H = lambda h: {"heading": h}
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
def say(items, title="Praat zelf", en="Your turn — say it out loud"):
    return ex("say", title, en, items=[{"prompt": p, "nl": n} for p, n in items])
def repeat(words, title="Zeg na", en="Repeat — listen, then say it"):
    return ex("repeat", title, en, items=[{"nl": w} for w in words])
def listen(title, en, items, instruction="Tap the speaker, then choose what you hear."):
    return ex("listen", title, en, instruction, items=[{"audio": a, "options": o, "a": i} for a, o, i in items])
def match(title, en, pairs, instruction="Tap a Dutch word, then its English meaning."):
    return ex("match", title, en, instruction, pairs=pairs)

lessons = {}

# ---------------------------------------------------------------- 1.5
lessons["t1-05"] = dict(number="1.5", nl="A, b, c", en="The alphabet and spelling your name", uitspraak="alfabet",
  goals=["Know the Dutch letter names", "Spell your name: 'Hoe spel je dat?'", "Know the vowels (klinkers) and consonants (medeklinkers)"],
  sections=[
    vocab([V("het alfabet", "the alphabet", "ut AHL-fah-bet"), V("de letter", "the letter", "duh LET-tur"),
           V("de hoofdletter", "the capital letter", "duh HOHFT-let-tur"), V("de kleine letter", "the small letter", "duh KLEYE-nuh LET-tur"),
           V("de klinker", "the vowel", "duh KLINK-ur", "a, e, i, o, u (and y)"), V("de medeklinker", "the consonant", "duh MAY-duh-klink-ur"),
           V("spellen", "to spell", "SPEL-luh"), V("Hoe spel je dat?", "How do you spell that?", "hoo SPEL yuh DAHT"),
           V("de voornaam", "the first name", "duh VOHR-naahm"), V("de achternaam", "the surname", "duh AHKH-tur-naahm")]),
    info("Het alfabet", "The alphabet", paragraphs=[
      "The Dutch alphabet has 26 letters, the same as English — but most letter names sound different. J sounds like 'yay', G like 'khay', E like 'ay', I like 'ee'.",
      "Klinkers (vowels): a, e, i, o, u, y. Medeklinkers (consonants): all the other letters.",
      "The ij is spelled as one letter in names: 'lange ij' (long ij). Hear every letter, and spell your own name, on the pronunciation page."]),
    text("Aan de telefoon", "On the phone", [
      L("Goedemorgen. Wat is uw naam?", "Good morning. What is your name?", "Mevrouw Jansen"),
      L("Mijn naam is Tom Bakker.", "My name is Tom Bakker.", "Tom"),
      L("Hoe spelt u dat?", "How do you spell that? (formal)", "Mevrouw Jansen"),
      L("B-A-K-K-E-R.", "B-A-K-K-E-R.", "Tom"),
      L("En uw voornaam?", "And your first name?", "Mevrouw Jansen"),
      L("T-O-M.", "T-O-M.", "Tom"),
      L("Dank u wel, meneer Bakker.", "Thank you, Mr Bakker.", "Mevrouw Jansen")]),
    listen("Welke letter hoor je?", "Which letter do you hear?", [
      ("gee", ["G", "H", "J"], 0), ("jee", ["G", "J", "Y"], 1), ("haa", ["A", "H", "K"], 1), ("ie", ["E", "I", "Y"], 1),
      ("ee", ["A", "E", "I"], 1), ("uu", ["U", "Q", "W"], 0), ("wee", ["V", "W", "Y"], 1), ("kuu", ["K", "Q", "U"], 1)]),
    listen("Welk woord hoor je?", "Which word is spelled?", [
      ("B-O-E-K", ["boek", "boom", "broer"], 0), ("Z-U-S", ["zon", "zus", "zoon"], 1),
      ("O-M-A", ["opa", "oma", "oom"], 1), ("V-A-D-E-R", ["vader", "water", "moeder"], 0)],
      instruction="Listen to the spelling, then choose the word."),
    ex("choice", "Klinker of medeklinker?", "Vowel or consonant?", items=[
      CH(l, ["klinker", "medeklinker"], 0 if l in "aeiou" else 1, None,
         (f"{l} is een {'klinker' if l in 'aeiou' else 'medeklinker'}.", f"{l} is a {'vowel' if l in 'aeiou' else 'consonant'}."))
      for l in ["a", "b", "e", "k", "o", "s", "u", "t"]]),
    ex("spell", "Maak goede woorden", "Make the right words", "Tap the letters in the right order.", items=[
      {"a": "letter", "hint": "letter"}, {"a": "klinker", "hint": "vowel"}, {"a": "spellen", "hint": "to spell"},
      {"a": "voornaam", "hint": "first name"}, {"a": "alfabet", "hint": "alphabet"}]),
    say([("Ask: How do you spell that?", "Hoe spel je dat?"),
         ("Spell the name Julia.", "J-U-L-I-A."),
         ("Spell the name Bakker.", "B-A-K-K-E-R.")]),
  ])

# ---------------------------------------------------------------- 1.6
lessons["t1-06"] = dict(number="1.6", nl="Ik, jij, wij", en="Personal pronouns",
  goals=["Use ik, jij, u, hij, zij, wij, jullie", "Know when to say u (formal)", "Know the short forms je, ze, we"],
  sections=[
    vocab([V("ik", "I", "IK"), V("jij / je", "you (informal)", "YEY / yuh"), V("u", "you (formal)", "EW", "say 'ee' with round lips"),
           V("hij", "he", "HEY"), V("zij / ze", "she", "ZEY / zuh"), V("het", "it", "UT"), V("wij / we", "we", "VEY / vuh"),
           V("jullie", "you (more people)", "YUL-lee"), V("zij / ze", "they", "ZEY / zuh"), V("spreken", "to speak", "SPRAY-kuh"),
           V("wonen", "to live", "VOH-nuh")]),
    info("Ik, jij, wij", "Who is who?", tableNl=True, table=[
      ["", "Eén persoon · one person", "Meer personen · more people"],
      ["1", "ik — I", "wij / we — we"],
      ["2", "jij / je — you · u — you (formal)", "jullie — you · u — you (formal)"],
      ["3", "hij — he · zij / ze — she · het — it", "zij / ze — they"]],
      paragraphs=["Jij and je both mean 'you'. Jij gets more stress; je is the short, everyday form. The same goes for wij/we and zij/ze.",
                  "Say u to people you don't know well, to older people and at work. Say jij to friends, family and children.",
                  "Zij can mean 'she' or 'they' — the verb tells you which: zij is (she is), zij zijn (they are)."]),
    text("Wie is wie?", "Who is who?", [
      L("Ik ben Noor.", "I am Noor."), L("Jij bent Sam.", "You are Sam."), L("U bent mevrouw De Vries.", "You are Mrs De Vries. (formal)"),
      L("Hij komt uit Ierland.", "He comes from Ireland."), L("Zij is een vrouw.", "She is a woman."),
      L("Wij wonen in Utrecht.", "We live in Utrecht."), L("Jullie spreken Nederlands.", "You (all) speak Dutch."),
      L("Zij hebben twee kinderen.", "They have two children.")]),
    match("Zoek bij elkaar", "Find the pairs", [["ik", "I"], ["jij", "you (one friend)"], ["u", "you (formal)"], ["hij", "he"],
      ["zij is", "she is"], ["wij", "we"], ["jullie", "you (more people)"], ["zij zijn", "they are"]]),
    ex("choice", "Welk woord is weg?", "Which word is missing?", items=[
      CH("Peter komt uit Engeland. ___ woont in Leiden.", ["Hij", "Zij", "Wij"], 0, "Peter comes from England. He lives in Leiden.", ("Peter is een man: hij.", "Peter is a man: hij (he).")),
      CH("Mijn dochter heet Sara. ___ is 10 jaar.", ["Hij", "Zij", "Jullie"], 1, "My daughter is called Sara. She is 10.", ("Sara is een meisje: zij.", "Sara is a girl: zij (she).")),
      CH("Anna en ik zijn getrouwd. ___ hebben een zoon.", ["Wij", "Jullie", "Hij"], 0, "Anna and I are married. We have a son.", ("Anna en ik = wij.", "Anna and I = wij (we).")),
      CH("Goedemorgen, meneer. Hoe heet ___ ?", ["u", "ik", "hij"], 0, "Good morning, sir. What is your name?", ("Tegen een meneer zeg je u.", "To a man you don't know you say u (formal you).")),
      CH("Tom en Lisa, ___ spreken goed Nederlands!", ["wij", "jullie", "ik"], 1, "Tom and Lisa, you speak Dutch well!", ("Je praat tegen Tom en Lisa: jullie.", "You're talking to Tom and Lisa: jullie (you, plural).")),
      CH("Mijn ouders wonen in Spanje. ___ komen uit Madrid.", ["Zij", "Wij", "Jij"], 0, "My parents live in Spain. They come from Madrid.", ("Mijn ouders = zij.", "My parents = zij (they)."))]),
    ex("choice", "Jij of u?", "Informal or formal?", items=[
      CH("Je praat met je zus.", ["jij", "u"], 0, "You're talking to your sister.", ("Je zus ken je goed: jij.", "You know your sister well: jij.")),
      CH("Je praat met de dokter.", ["jij", "u"], 1, "You're talking to the doctor.", ("De dokter: u. Dat is formeel.", "The doctor: u. That's formal.")),
      CH("Je praat met een kind.", ["jij", "u"], 0, "You're talking to a child.", ("Tegen een kind zeg je jij.", "To a child you say jij.")),
      CH("Je praat met een oude meneer.", ["jij", "u"], 1, "You're talking to an old man.", ("Tegen oudere mensen zeg je u.", "To older people you say u."))]),
    say([("Say: We live in the Netherlands.", "Wij wonen in Nederland."),
         ("Say: He comes from England.", "Hij komt uit Engeland."),
         ("Ask a man politely where he lives.", "Waar woont u?")]),
  ])

# ---------------------------------------------------------------- 1.7
lessons["t1-07"] = dict(number="1.7", nl="Fiets, boek, trein", en="The sounds ie, oe, ei/ij", uitspraak="combinaties",
  goals=["Hear and say ie (fiets), oe (boek) and ei/ij (trein, ijs)", "Know that ei and ij sound the same", "Don't mix up oe and uu"],
  sections=[
    info("Tweetekenklanken", "Sounds spelled with two letters", tableNl=True, table=[
      ["Klank · Sound", "Woord · Word", "Sounds a bit like …"],
      ["ie", "fiets", "'ee' in 'see'"],
      ["oe", "boek", "'oo' in 'food' — not the same as uu (muur)!"],
      ["ei", "trein", "between 'ay' in 'day' and 'eye'"],
      ["ij", "ijs", "exactly the same sound as ei"]],
      paragraphs=["ei and ij sound the same — you just have to learn which spelling a word uses."]),
    vocab([V("de fiets", "the bicycle", "duh FEETS"), V("het boek", "the book", "ut BOOK"), V("de trein", "the train", "duh TREYEN"),
           V("het ijs", "the ice cream · the ice", "ut EYES"), V("de koe", "the cow", "duh KOO"), V("het bier", "the beer", "ut BEER"),
           V("tien", "ten", "TEEN"), V("fijn", "nice · pleasant", "FEYEN"), V("hier", "here", "HEER"), V("niet", "not", "NEET"),
           V("de dijk", "the dike", "duh DEYEK")]),
    listen("Wat hoor je?", "Which sound do you hear?", [
      ("tien", ["ie — fiets", "oe — boek", "ei/ij — trein"], 0), ("moet", ["ie — fiets", "oe — boek", "ei/ij — trein"], 1),
      ("fijn", ["ie — fiets", "oe — boek", "ei/ij — trein"], 2), ("hier", ["ie — fiets", "oe — boek", "ei/ij — trein"], 0),
      ("toen", ["ie — fiets", "oe — boek", "ei/ij — trein"], 1), ("geit", ["ie — fiets", "oe — boek", "ei/ij — trein"], 2),
      ("koe", ["ie — fiets", "oe — boek", "ei/ij — trein"], 1), ("mijn", ["ie — fiets", "oe — boek", "ei/ij — trein"], 2)]),
    listen("Welk woord hoor je?", "Which word do you hear?", [
      ("zien", ["zien", "zoen"], 0), ("boer", ["bier", "boer"], 1), ("kijk", ["kijk", "koek"], 0),
      ("doek", ["dijk", "doek"], 1), ("biet", ["biet", "bijt"], 0), ("zoet", ["ziet", "zoet"], 1)]),
    repeat(["koe", "moet", "niet", "tien", "toen", "zoet", "trein", "fijn", "hier", "hoek", "bijt", "ijs"]),
    ex("choice", "ei of ij?", "Which spelling?", "Both sound the same — which one is right?", items=[
      CH("de tr__n (train)", ["ei", "ij"], 0, None, ("Goed is: de trein.", "Correct: de trein.")),
      CH("het __s (ice cream)", ["ei", "ij"], 1, None, ("Goed is: het ijs.", "Correct: het ijs.")),
      CH("f__n (nice)", ["ei", "ij"], 1, None, ("Goed is: fijn.", "Correct: fijn.")),
      CH("de g__t (goat)", ["ei", "ij"], 0, None, ("Goed is: de geit.", "Correct: de geit."))]),
  ])

# ---------------------------------------------------------------- 1.8
lessons["t1-08"] = dict(number="1.8", nl="Hoe gaat het?", en="How are you?",
  goals=["Ask how someone is doing", "Say how you are: goed, het gaat wel, niet goed", "Ask back: En met jou? / En met u?"],
  sections=[
    vocab([V("Hoe gaat het?", "How are you?", "hoo KHAAHT ut"), V("goed", "good · fine", "KHOOT"),
           V("Het gaat wel.", "It's okay.", "ut KHAAHT VEL"), V("Het gaat niet goed.", "I'm not doing well.", "ut KHAAHT neet KHOOT"),
           V("En met jou?", "And you? (informal)", "en met YOW"), V("En met u?", "And you? (formal)", "en met EW"),
           V("Met mij ook.", "Me too · I'm fine too.", "met MEY ohk"), V("Hoe is het?", "How's it going?", "hoo IS ut"),
           V("ziek", "ill · sick", "ZEEK"), V("Beterschap!", "Get well soon!", "BAY-tur-skhahp")]),
    text("Hoe gaat het?", "How are you?", [
      H("Goed · Good"),
      L("Hoi Bram! Hoe gaat het?", "Hi Bram! How are you?", "Lisa"), L("Goed! En met jou?", "Good! And you?", "Bram"),
      L("Met mij ook.", "I'm fine too.", "Lisa"),
      H("Het gaat wel · Okay"),
      L("Dag mevrouw Kok. Hoe gaat het met u?", "Hello Mrs Kok. How are you?", "Meneer Smit"),
      L("Het gaat wel. En met u?", "It's okay. And you?", "Mevrouw Kok"), L("Goed, dank u.", "Good, thank you.", "Meneer Smit"),
      H("Niet goed · Not well"),
      L("Hoi Eva, hoe is het?", "Hi Eva, how's it going?", "Omar"),
      L("Het gaat niet goed. Ik ben ziek.", "I'm not doing well. I'm ill.", "Eva"), L("O nee! Beterschap!", "Oh no! Get well soon!", "Omar")]),
    ex("truefalse", "Waar of niet waar?", "True or false?", items=[
      TF("Met Bram gaat het goed.", True, "Bram is doing well.", "Ja, Bram zegt: goed!", "Yes, Bram says: good!"),
      TF("Met mevrouw Kok gaat het goed.", False, "Mrs Kok is doing well.", "Nee, het gaat wel met mevrouw Kok.", "No, Mrs Kok says: het gaat wel (it's okay)."),
      TF("Eva is ziek.", True, "Eva is ill.", "Ja, Eva is ziek. Het gaat niet goed.", "Yes, Eva is ill. She's not doing well."),
      TF("Met Lisa gaat het niet goed.", False, "Lisa is not doing well.", "Nee, Lisa zegt: met mij ook. Het gaat goed.", "No, Lisa says 'me too' — she's fine."),
      TF("Meneer Smit zegt u tegen mevrouw Kok.", True, "Mr Smit says u (formal) to Mrs Kok.", "Ja: hoe gaat het met u?", "Yes: hoe gaat het met u? (formal)")]),
    ex("choice", "Welk woord is weg?", "Which word is missing?", items=[
      CH("A: Hoe ___ het?\nB: Goed!", ["gaat", "met", "ook"], 0, "A: How are you? B: Good!"),
      CH("A: Hoe gaat het?\nB: Goed. En met ___?", ["jou", "ik", "wij"], 0, "A: How are you? B: Good. And you?"),
      CH("A: Het gaat goed.\nB: Met mij ___.", ["ook", "niet", "hoe"], 0, "A: I'm fine. B: Me too."),
      CH("A: Hoe gaat het?\nB: Het gaat ___ goed. Ik ben ziek.", ["niet", "ook", "wel"], 0, "A: How are you? B: Not well. I'm ill.",
         ("Ik ben ziek, dus: het gaat niet goed.", "I'm ill, so: het gaat niet goed (not well).")),
      CH("A: Hoe gaat het met ___, meneer?\nB: Goed, dank u.", ["u", "jij", "ik"], 0, "A: How are you, sir? B: Good, thank you.",
         ("Tegen een meneer zeg je u.", "To a man you don't know you say u (formal)."))]),
    match("Zoek bij elkaar", "Find the pairs", [["Hoe gaat het?", "How are you?"], ["Goed!", "Good!"], ["Het gaat wel.", "It's okay."],
      ["Het gaat niet goed.", "I'm not doing well."], ["En met jou?", "And you?"], ["Met mij ook.", "Me too."], ["Beterschap!", "Get well soon!"]]),
    say([("Ask a friend how they are.", "Hoe gaat het?"), ("Say you're fine and ask back.", "Goed! En met jou?"),
         ("Say: it's okay.", "Het gaat wel."), ("Your friend is ill. What do you say?", "Beterschap!")]),
  ])

# ---------------------------------------------------------------- 1.9
lessons["t1-09"] = dict(number="1.9", nl="Letter, woord, zin", en="Letter, word, sentence",
  goals=["Know the words letter, woord and zin", "A sentence starts with a capital letter and ends with a full stop", "Names start with a capital letter too"],
  sections=[
    vocab([V("de letter", "the letter", "duh LET-tur"), V("het woord", "the word", "ut VOHRT"), V("de zin", "the sentence", "duh ZIN"),
           V("de hoofdletter", "the capital letter", "duh HOHFT-let-tur"), V("de punt", "the full stop", "duh PUHNT")]),
    info("Een zin", "A sentence", paragraphs=[
      "Een zin begint met een hoofdletter. — A sentence starts with a capital letter.",
      "Een zin eindigt met een punt. — A sentence ends with a full stop.",
      "Een naam begint ook met een hoofdletter: Sam, Utrecht, Nederland. — Names start with a capital letter too.",
      "Watch out: unlike English, Dutch doesn't use capitals for days, months or 'ik' (I): 'Ik' only gets a capital at the start of a sentence."],
      examples=[("Ik woon in Nederland.", "I live in the Netherlands.")]),
    ex("choice", "Letter, woord of zin?", "Letter, word or sentence?", items=[
      CH("K", ["letter", "woord", "zin"], 0, None, ("K is een letter.", "K is a letter.")),
      CH("man", ["letter", "woord", "zin"], 1, None, ("man is een woord.", "man is a word.")),
      CH("Ik heb drie kinderen.", ["letter", "woord", "zin"], 2, None, ("Hoofdletter, woorden, punt: een zin.", "Capital letter, words, full stop: a sentence.")),
      CH("p", ["letter", "woord", "zin"], 0, None, ("p is een letter.", "p is a letter.")),
      CH("kinderen", ["letter", "woord", "zin"], 1, None, ("kinderen is een woord.", "kinderen is a word.")),
      CH("Hij heet Mark.", ["letter", "woord", "zin"], 2, None, ("Dit is een zin.", "This is a sentence.")),
      CH("wij", ["letter", "woord", "zin"], 1, None, ("wij is een woord.", "wij is a word."))]),
    ex("choice", "Welke zin is goed?", "Which sentence is written correctly?", items=[
      CH(None, ["ik woon in utrecht.", "Ik woon in Utrecht.", "Ik woon in utrecht"], 1, None,
         ("Hoofdletter aan het begin, Utrecht is een naam, en een punt aan het eind.", "Capital at the start, Utrecht is a name, and a full stop at the end.")),
      CH(None, ["Mijn broer heet mano.", "mijn broer heet Mano.", "Mijn broer heet Mano."], 2, None,
         ("Mano is een naam: hoofdletter.", "Mano is a name: capital letter.")),
      CH(None, ["Wij komen uit Portugal.", "wij komen uit portugal.", "Wij komen uit Portugal"], 0, None,
         ("Hoofdletter, Portugal met hoofdletter, en een punt.", "Capital, Portugal with a capital, and a full stop.")),
      CH(None, ["Sam komt uit engeland.", "Sam komt uit Engeland.", "sam komt uit Engeland."], 1, None,
         ("Sam en Engeland zijn namen: hoofdletters.", "Sam and Engeland are names: capitals."))]),
    ex("choice", "Hoeveel woorden?", "How many words?", items=[
      CH("Ik ben getrouwd met Sam.", ["4", "5", "6"], 1, None, ("Ik – ben – getrouwd – met – Sam: 5 woorden.", "5 words.")),
      CH("Wij wonen in Almere.", ["4", "5", "6"], 0, None, ("Wij – wonen – in – Almere: 4 woorden.", "4 words."))]),
  ])

# ---------------------------------------------------------------- 1.10
lessons["t1-10"] = dict(number="1.10", nl="Familie (2)", en="Family (2)",
  goals=["Name more family: oom, tante, neef, nicht", "In-laws: schoonzus, zwager", "Grandchildren: het kleinkind, de kleinkinderen"],
  sections=[
    vocab([V("de oom", "the uncle", "duh OHM"), V("de tante", "the aunt", "duh TAHN-tuh"),
           V("de neef", "the nephew · the (male) cousin", "duh NAYF", "neef = nephew AND male cousin"),
           V("de nicht", "the niece · the (female) cousin", "duh NIKHT", "nicht = niece AND female cousin"),
           V("de schoonzus", "the sister-in-law", "duh SKHOHN-zuhs"), V("de zwager", "the brother-in-law", "duh ZVAAH-khur"),
           V("het kleinkind", "the grandchild", "ut KLEYEN-kint"), V("de kleinkinderen", "the grandchildren", "duh KLEYEN-kin-duh-ruh"),
           V("mijn", "my", "mine")]),
    text("De familie van Daan", "Daan's family", [
      L("Ik ben Daan.", "I am Daan.", "Daan"), L("Mijn moeder heeft een zus: Ilse.", "My mother has a sister: Ilse.", "Daan"),
      L("Ilse is mijn tante.", "Ilse is my aunt.", "Daan"), L("Ilse is getrouwd met Rob.", "Ilse is married to Rob.", "Daan"),
      L("Rob is mijn oom.", "Rob is my uncle.", "Daan"),
      L("Ilse en Rob hebben een zoon en een dochter: Thijs en Fleur.", "Ilse and Rob have a son and a daughter: Thijs and Fleur.", "Daan"),
      L("Thijs is mijn neef.", "Thijs is my cousin.", "Daan"), L("Fleur is mijn nicht.", "Fleur is my cousin.", "Daan"),
      L("Mijn broer Joris is getrouwd met Sanne.", "My brother Joris is married to Sanne.", "Daan"),
      L("Sanne is mijn schoonzus.", "Sanne is my sister-in-law.", "Daan"),
      L("Mijn zus Lotte is getrouwd met Mehmet.", "My sister Lotte is married to Mehmet.", "Daan"),
      L("Mehmet is mijn zwager.", "Mehmet is my brother-in-law.", "Daan"),
      L("Joris en Sanne hebben twee kinderen.", "Joris and Sanne have two children.", "Daan"),
      L("Mijn ouders hebben vier kleinkinderen.", "My parents have four grandchildren.", "Daan")]),
    ex("truefalse", "Waar of niet waar?", "True or false?", items=[
      TF("Ilse is de tante van Daan.", True, "Ilse is Daan's aunt.", "Ja, Ilse is de zus van zijn moeder.", "Yes, Ilse is his mother's sister."),
      TF("Rob is de broer van Daan.", False, "Rob is Daan's brother.", "Nee, Rob is de oom van Daan. Joris is zijn broer.", "No, Rob is Daan's uncle. Joris is his brother."),
      TF("Thijs is de neef van Daan.", True, "Thijs is Daan's cousin.", "Ja, Thijs is de zoon van zijn tante.", "Yes, Thijs is his aunt's son."),
      TF("Fleur is de zus van Daan.", False, "Fleur is Daan's sister.", "Nee, Fleur is de nicht van Daan. Lotte is zijn zus.", "No, Fleur is Daan's cousin. Lotte is his sister."),
      TF("Sanne is de schoonzus van Daan.", True, "Sanne is Daan's sister-in-law.", "Ja, Sanne is getrouwd met zijn broer.", "Yes, Sanne is married to his brother."),
      TF("Mehmet is getrouwd met Fleur.", False, "Mehmet is married to Fleur.", "Nee, Mehmet is getrouwd met Lotte.", "No, Mehmet is married to Lotte.")]),
    ex("choice", "Man of vrouw?", "Man or woman?", items=[
      CH(w, ["man", "vrouw"], 0 if g == "man" else 1, None, (f"Een {w[3:]} is een {g}.", f"A{'n' if e[0] in 'au' else ''} {e} is a {'man' if g == 'man' else 'woman'}."))
      for w, g, e in [("de oom", "man", "uncle"), ("de tante", "vrouw", "aunt"), ("de neef", "man", "nephew"),
                      ("de nicht", "vrouw", "niece"), ("de schoonzus", "vrouw", "sister-in-law"), ("de zwager", "man", "brother-in-law")]]),
    ex("choice", "Welk woord is weg?", "Which word is missing?", items=[
      CH("De broer van mijn vader is mijn ___ .", ["oom", "neef", "opa"], 0, "My father's brother is my uncle.", ("De broer van je vader of moeder = je oom.", "Your parent's brother = your uncle.")),
      CH("De zus van mijn moeder is mijn ___ .", ["tante", "nicht", "oma"], 0, "My mother's sister is my aunt.", ("De zus van je vader of moeder = je tante.", "Your parent's sister = your aunt.")),
      CH("De dochter van mijn tante is mijn ___ .", ["nicht", "zus", "tante"], 0, "My aunt's daughter is my cousin.", ("De dochter van je tante = je nicht.", "Your aunt's daughter = your nicht (cousin).")),
      CH("De man van mijn zus is mijn ___ .", ["zwager", "broer", "oom"], 0, "My sister's husband is my brother-in-law.", ("De man van je zus = je zwager.", "Your sister's husband = your zwager.")),
      CH("De kinderen van mijn kinderen zijn mijn ___ .", ["kleinkinderen", "neven", "ouders"], 0, "My children's children are my grandchildren.", ("Kinderen van je kinderen = kleinkinderen.", "Your children's children = grandchildren."))]),
    match("Zoek bij elkaar", "Find the pairs", [["de oom", "the uncle"], ["de tante", "the aunt"], ["de neef", "the nephew"], ["de nicht", "the niece"],
      ["de schoonzus", "the sister-in-law"], ["de zwager", "the brother-in-law"], ["het kleinkind", "the grandchild"]]),
    say([("Say: My uncle is called Rob.", "Mijn oom heet Rob."), ("Say: I have an aunt in England.", "Ik heb een tante in Engeland."),
         ("Say: My parents have four grandchildren.", "Mijn ouders hebben vier kleinkinderen.")]),
  ])

# ---------------------------------------------------------------- 1.11
lessons["t1-11"] = dict(number="1.11", nl="Huis, neus, touw", en="The sounds ui, eu, au/ou", uitspraak="combinaties",
  goals=["Hear and say ui (huis), eu (neus) and au/ou (touw, auto)", "Know that au and ou sound the same", "Practise these sounds, which English doesn't have"],
  sections=[
    info("Nieuwe klanken", "New sounds", tableNl=True, table=[
      ["Klank · Sound", "Woord · Word", "How to make it"],
      ["ui", "huis", "no English sound: start with the 'u' of 'hut', round your lips and glide toward uu"],
      ["eu", "neus", "no English sound: say 'ay' and round your lips tightly"],
      ["au / ou", "auto, touw", "'ow' in 'how', with rounder lips — au and ou sound the same"]],
      paragraphs=["ui and eu don't exist in English, so they take practice. The pronunciation page has a mouth drawing for each — and you can record yourself and compare."]),
    vocab([V("het huis", "the house", "ut HOWS", "ui: see the tip above"), V("de neus", "the nose", "duh NURS"), V("het touw", "the rope", "ut TOW"),
           V("de auto", "the car", "duh OW-toh"), V("de tuin", "the garden", "duh TOWN"), V("de keuken", "the kitchen", "duh KUR-kuh"),
           V("leuk", "nice · fun", "LURK"), V("blauw", "blue", "BLOW"), V("koud", "cold", "KOWT"), V("uit", "out · from", "OWT")]),
    listen("Wat hoor je?", "Which sound do you hear?", [
      ("huis", ["ui — huis", "eu — neus", "au/ou — touw"], 0), ("leuk", ["ui — huis", "eu — neus", "au/ou — touw"], 1),
      ("koud", ["ui — huis", "eu — neus", "au/ou — touw"], 2), ("tuin", ["ui — huis", "eu — neus", "au/ou — touw"], 0),
      ("deur", ["ui — huis", "eu — neus", "au/ou — touw"], 1), ("blauw", ["ui — huis", "eu — neus", "au/ou — touw"], 2),
      ("uit", ["ui — huis", "eu — neus", "au/ou — touw"], 0), ("keuken", ["ui — huis", "eu — neus", "au/ou — touw"], 1)]),
    listen("Welk woord hoor je?", "Which word do you hear?", [
      ("luik", ["luik", "leuk"], 0), ("deuk", ["duik", "deuk"], 1), ("huid", ["huid", "hout"], 0),
      ("saus", ["suis", "saus"], 1), ("kuit", ["kuit", "koud"], 0), ("neus", ["nuis", "neus"], 1)]),
    repeat(["huis", "neus", "touw", "auto", "tuin", "keuken", "blauw", "koud", "leuk", "uit", "bruin", "jouw"]),
    ex("choice", "au of ou?", "Which spelling?", "Both sound the same — which one is right?", items=[
      CH("de __to (car)", ["au", "ou"], 0, None, ("Goed is: de auto.", "Correct: de auto.")),
      CH("k__d (cold)", ["au", "ou"], 1, None, ("Goed is: koud.", "Correct: koud.")),
      CH("bl__w (blue)", ["au", "ou"], 0, None, ("Goed is: blauw.", "Correct: blauw.")),
      CH("het t__w (rope)", ["au", "ou"], 1, None, ("Goed is: het touw.", "Correct: het touw."))]),
  ])

# ---------------------------------------------------------------- 1.12
lessons["t1-12"] = dict(number="1.12", nl="Ik ben, jij bent, hij is, wij zijn", en="The verb zijn (to be)",
  goals=["Use all forms of zijn: ben, bent, is, zijn", "Ask a question: Ben jij …?", "Spot mistakes with zijn"],
  sections=[
    info("zijn — to be", "The verb zijn", tableNl=True, table=[
      ["", "zijn"], ["ik", "ben"], ["jij / je", "bent — but in a question: ben jij?"], ["u", "bent"],
      ["hij / zij / het", "is"], ["wij / we", "zijn"], ["jullie", "zijn"], ["zij / ze", "zijn"]],
      paragraphs=["In a question the verb comes first, and jij loses the t: Jij bent Kees → Ben jij Kees?"],
      examples=[("Ik ben Noor.", "I am Noor."), ("Ben jij Sam?", "Are you Sam?"), ("Hij is mijn broer.", "He is my brother."), ("Wij zijn getrouwd.", "We are married.")]),
    vocab([V("ik ben", "I am", "ik BEN"), V("jij bent", "you are", "yey BENT"), V("u bent", "you are (formal)", "ew BENT"),
           V("hij is", "he is", "hey IS"), V("zij is", "she is", "zey IS"), V("wij zijn", "we are", "vey ZEYN"),
           V("jullie zijn", "you are (plural)", "YUL-lee ZEYN"), V("zij zijn", "they are", "zey ZEYN")], title="Alle vormen", en="All forms"),
    ex("choice", "Welk woord is weg?", "Which word is missing?", items=[
      CH("Ik ___ Karin.", ["ben", "bent", "is"], 0, "I am Karin.", ("ik → ben", "ik → ben")),
      CH("Hij ___ mijn broer.", ["ben", "is", "zijn"], 1, "He is my brother.", ("hij → is", "hij → is")),
      CH("Jij ___ Fatima.", ["ben", "bent", "zijn"], 1, "You are Fatima.", ("jij → bent", "jij → bent")),
      CH("Wij ___ op school.", ["ben", "is", "zijn"], 2, "We are at school.", ("wij → zijn", "wij → zijn")),
      CH("U ___ mijn oma.", ["ben", "bent", "zijn"], 1, "You are my grandma.", ("u → bent", "u → bent")),
      CH("Jullie ___ broer en zus.", ["ben", "bent", "zijn"], 2, "You are brother and sister.", ("jullie → zijn", "jullie → zijn")),
      CH("Zij ___ een vrouw.", ["ben", "is", "zijn"], 1, "She is a woman.", ("Eén vrouw: zij is.", "One woman (she): zij is.")),
      CH("Zij ___ Tim en Lisa.", ["ben", "is", "zijn"], 2, "They are Tim and Lisa.", ("Twee mensen: zij zijn.", "Two people (they): zij zijn.")),
      CH("___ jij Kees?", ["Ben", "Bent", "Is"], 0, "Are you Kees?", ("Een vraag: ben jij? (zonder t)", "A question: ben jij? (no t)"))]),
    ex("choice", "Goed of fout?", "Is the sentence right or wrong?", items=[
      CH("Ik zijn Lamar.", ["goed", "fout"], 1, None, ("Goed is: Ik ben Lamar.", "Correct: Ik ben Lamar.")),
      CH("Jullie is mijn ouders.", ["goed", "fout"], 1, None, ("Goed is: Jullie zijn mijn ouders.", "Correct: Jullie zijn mijn ouders.")),
      CH("Wij zijn Jet en Jan.", ["goed", "fout"], 0, None, ("Ja, wij → zijn.", "Yes, wij → zijn.")),
      CH("Jij bent mijn zus.", ["goed", "fout"], 0, None, ("Ja, jij → bent.", "Yes, jij → bent.")),
      CH("Zij bent mijn oma.", ["goed", "fout"], 1, None, ("Goed is: Zij is mijn oma.", "Correct: Zij is mijn oma.")),
      CH("Bent jij getrouwd?", ["goed", "fout"], 1, None, ("Goed is: Ben jij getrouwd? (vraag: zonder t)", "Correct: Ben jij getrouwd? (question: no t)")),
      CH("U bent meneer Salmani.", ["goed", "fout"], 0, None, ("Ja, u → bent.", "Yes, u → bent."))]),
    say([("Say: I am married.", "Ik ben getrouwd."), ("Ask: Are you Sam?", "Ben jij Sam?"), ("Say: We are brother and sister.", "Wij zijn broer en zus.")]),
  ])

# ---------------------------------------------------------------- 1.13
lessons["t1-13"] = dict(number="1.13", nl="Waar kom je vandaan?", en="Where are you from?",
  goals=["Ask and say where someone is from", "Talk about your family: het gezin, de jongen, het meisje", "Say no with geen: Ik heb geen kinderen"],
  sections=[
    vocab([V("Waar kom je vandaan?", "Where are you from?", "VAAHR kom yuh vahn-DAAHN"), V("het gezin", "the family (parents + children)", "ut khuh-ZIN"),
           V("de jongen", "the boy", "duh YONG-uh"), V("het meisje", "the girl", "ut MEY-shuh"), V("de baby", "the baby", "duh BAY-bee"),
           V("groot", "big", "KHROHT"), V("klein", "small", "KLEYEN"), V("ja", "yes", "YAAH"), V("nee", "no", "NAY"),
           V("leuk", "nice · fun", "LURK"), V("hier", "here", "HEER"), V("geen", "no · not a", "KHAYN", "Ik heb geen kinderen = I don't have children"),
           V("praten", "to talk", "PRAAH-tuh")]),
    text("Waar kom je vandaan?", "Where are you from?", [
      L("Hoi, ik ben Noa. Hoe heet jij?", "Hi, I'm Noa. What's your name?", "Noa"), L("Ik heet Amir.", "My name is Amir.", "Amir"),
      L("Waar kom je vandaan, Amir?", "Where are you from, Amir?", "Noa"), L("Ik kom uit Syrië. En jij?", "I'm from Syria. And you?", "Amir"),
      L("Ik kom uit Nederland. Ik woon hier in Zwolle.", "I'm from the Netherlands. I live here in Zwolle.", "Noa"),
      L("Leuk! Heb je kinderen?", "Nice! Do you have children?", "Amir"),
      L("Ja, ik heb twee kinderen: een jongen en een meisje.", "Yes, I have two children: a boy and a girl.", "Noa"),
      L("Ik heb een groot gezin: vier kinderen!", "I have a big family: four children!", "Amir"),
      L("Heb je familie in Nederland?", "Do you have family in the Netherlands?", "Noa"),
      L("Nee, ik heb hier geen familie.", "No, I don't have any family here.", "Amir")]),
    ex("truefalse", "Waar of niet waar?", "True or false?", items=[
      TF("Amir komt uit Syrië.", True, "Amir is from Syria.", "Ja, Amir komt uit Syrië.", "Yes, Amir is from Syria."),
      TF("Noa woont in Zwolle.", True, "Noa lives in Zwolle.", "Ja, Noa woont in Zwolle.", "Yes, Noa lives in Zwolle."),
      TF("Noa heeft drie kinderen.", False, "Noa has three children.", "Nee, Noa heeft twee kinderen: een jongen en een meisje.", "No, Noa has two children: a boy and a girl."),
      TF("Amir heeft een klein gezin.", False, "Amir has a small family.", "Nee, Amir heeft een groot gezin: vier kinderen.", "No, Amir has a big family: four children."),
      TF("Amir heeft familie in Nederland.", False, "Amir has family in the Netherlands.", "Nee, Amir heeft hier geen familie.", "No, Amir has no family here.")]),
    ex("choice", "Welk woord is weg?", "Which word is missing?", items=[
      CH("Waar kom je ___? Ik kom uit Soedan.", ["vandaan", "klein", "praten"], 0, "Where are you from? I'm from Sudan."),
      CH("Heb je kinderen? Nee, ik heb ___ kinderen.", ["geen", "ja", "hier"], 0, "Do you have children? No, I don't have children.",
         ("Nee … geen: Ik heb geen kinderen.", "No … geen: I have no children.")),
      CH("Heb je familie in Nederland? ___, mijn broer woont in Den Haag.", ["Ja", "Nee", "Geen"], 0, "Do you have family in the Netherlands? Yes, my brother lives in The Hague.",
         ("Mijn broer woont hier, dus: ja.", "My brother lives here, so: yes.")),
      CH("Een baby is niet groot. Een baby is ___ .", ["klein", "leuk", "hier"], 0, "A baby isn't big. A baby is small.",
         ("Niet groot = klein.", "Not big = small.")),
      CH("Een jongen en een meisje zijn twee ___ .", ["kinderen", "ouders", "opa's"], 0, "A boy and a girl are two children.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de jongen", "the boy"], ["het meisje", "the girl"], ["de baby", "the baby"], ["groot", "big"],
      ["klein", "small"], ["ja", "yes"], ["nee", "no"], ["leuk", "nice"]]),
    say([("Ask someone where they are from.", "Waar kom je vandaan?"), ("Say: I don't have children.", "Ik heb geen kinderen."),
         ("Say: I have a big family.", "Ik heb een groot gezin.")]),
  ])

# ---------------------------------------------------------------- 1.14
lessons["t1-14"] = dict(number="1.14", nl="Wie? Wat? Waar?", en="Question words: who, what, where",
  goals=["Ask questions with wie, wat and waar", "Tell a question from an answer", "A question ends with ? — an answer with ."],
  sections=[
    vocab([V("wie", "who", "VEE"), V("wat", "what", "VAHT"), V("waar", "where", "VAAHR"), V("de vraag", "the question", "duh VRAAHKH"),
           V("het antwoord", "the answer", "ut AHNT-vohrt"), V("het vraagteken", "the question mark", "ut VRAAHKH-tay-kuh")]),
    info("Vraag en antwoord", "Question and answer", tableNl=True, table=[
      ["Vraag · Question", "Antwoord · Answer"], ["Wie ben jij?", "Ik ben Linda. — wie = a person"],
      ["Wat hoor je?", "Ik hoor een trein. — wat = a thing"], ["Waar woon jij?", "Ik woon in Utrecht. — waar = a place"]],
      paragraphs=["Een vraag begint met een hoofdletter en eindigt met een vraagteken: ?", "Een antwoord begint met een hoofdletter en eindigt met een punt: .",
                  "Careful: 'Wat is je naam?' — Dutch says wat (what), just like English."],
      examples=[("Wie ben jij?", "Who are you?"), ("Wat hoor je?", "What do you hear?"), ("Waar woon jij?", "Where do you live?")]),
    ex("choice", "Vraag of antwoord?", "Question or answer?", items=[
      CH(q, ["vraag", "antwoord"], 0 if q.endswith("?") else 1, None,
         ("Er staat een vraagteken: een vraag." if q.endswith("?") else "Er staat een punt: een antwoord.",
          "It ends with a question mark: a question." if q.endswith("?") else "It ends with a full stop: an answer."))
      for q in ["Waar woon je?", "Mijn naam is Paula.", "Wie bent u?", "Kees is mijn neef.", "Waar kom je vandaan?", "Wij zijn getrouwd."]]),
    ex("choice", "Wie, wat of waar?", "Who, what or where?", items=[
      CH("___ woon jij? — Ik woon in Lelystad.", ["Wie", "Wat", "Waar"], 2, "Where do you live? I live in Lelystad.", ("Lelystad is een plaats: waar.", "Lelystad is a place: waar (where).")),
      CH("___ ben jij? — Ik ben Bart.", ["Wie", "Wat", "Waar"], 0, "Who are you? I'm Bart.", ("Bart is een persoon: wie.", "Bart is a person: wie (who).")),
      CH("___ hoor jij? — Ik hoor een trein.", ["Wie", "Wat", "Waar"], 1, "What do you hear? I hear a train.", ("Een trein is een ding: wat.", "A train is a thing: wat (what).")),
      CH("___ is zij? — Zij is Vera.", ["Wie", "Wat", "Waar"], 0, "Who is she? She is Vera.", ("Vera is een persoon: wie.", "Vera is a person: wie (who).")),
      CH("___ kom je vandaan? — Ik kom uit Eritrea.", ["Wie", "Wat", "Waar"], 2, "Where are you from? I'm from Eritrea.", ("Eritrea is een land: waar.", "Eritrea is a country: waar (where).")),
      CH("___ is je naam? — Mijn naam is Ruth.", ["Wie", "Wat", "Waar"], 1, "What is your name? My name is Ruth.", ("Wat is je naam? Net als in het Engels.", "Wat is je naam? Just like English: what."))]),
    ex("choice", "Wat is een goed antwoord?", "What is a good answer?", items=[
      CH("Waar woon jij?", ["Emma.", "In Rotterdam.", "Een vrouw."], 1, "Where do you live?", ("Waar → een plaats: in Rotterdam.", "Where → a place: in Rotterdam.")),
      CH("Wat is je naam?", ["In Arnhem.", "Naomi.", "Mijn opa."], 1, "What is your name?", ("Je naam: Naomi.", "Your name: Naomi.")),
      CH("Wie is hij?", ["Jeroen.", "In Rotterdam.", "Een bus."], 0, "Who is he?", ("Wie → een persoon: Jeroen.", "Who → a person: Jeroen.")),
      CH("Wat hoor je?", ["Een trein.", "Uit Afghanistan.", "In Den Haag."], 0, "What do you hear?", ("Wat → een ding: een trein.", "What → a thing: a train."))]),
    say([("Ask: Who are you?", "Wie ben jij?"), ("Ask: Where do you live?", "Waar woon jij?"), ("Ask: What is your name?", "Wat is je naam?")]),
  ])

# ---------------------------------------------------------------- 1.15
lessons["t1-15"] = dict(number="1.15", nl="Ik heb, jij hebt, hij heeft, wij hebben", en="The verb hebben (to have)",
  goals=["Use all forms of hebben: heb, hebt, heeft, hebben", "Ask: Heb jij …?", "Choose between hebben (to have) and zijn (to be)"],
  sections=[
    info("hebben — to have", "The verb hebben", tableNl=True, table=[
      ["", "hebben"], ["ik", "heb"], ["jij / je", "hebt — but in a question: heb jij?"], ["u", "hebt or heeft (both are fine)"],
      ["hij / zij / het", "heeft"], ["wij / we", "hebben"], ["jullie", "hebben"], ["zij / ze", "hebben"]],
      paragraphs=["hebben = to have · zijn = to be. Ik heb een broer (I have a brother) — Ik ben een man (I am a man).",
                  "In a question jij loses the t: Jij hebt een fiets → Heb jij een fiets?"],
      examples=[("Ik heb een auto.", "I have a car."), ("Heb jij een fiets?", "Do you have a bike?"), ("Zij heeft een broer.", "She has a brother."), ("Wij hebben twee kinderen.", "We have two children.")]),
    vocab([V("ik heb", "I have", "ik HEP"), V("jij hebt", "you have", "yey HEPT"), V("u hebt", "you have (formal)", "ew HEPT"),
           V("hij heeft", "he has", "hey HAYFT"), V("zij heeft", "she has", "zey HAYFT"), V("wij hebben", "we have", "vey HEB-buh"),
           V("jullie hebben", "you have (plural)", "YUL-lee HEB-buh"), V("zij hebben", "they have", "zey HEB-buh")], title="Alle vormen", en="All forms"),
    ex("choice", "Welk woord is weg?", "Which word is missing?", items=[
      CH("Ik ___ een auto.", ["heb", "hebt", "heeft"], 0, "I have a car.", ("ik → heb", "ik → heb")),
      CH("Zij ___ een broer.", ["heb", "heeft", "hebben"], 1, "She has a brother.", ("Eén persoon (zij): heeft.", "One person (she): heeft.")),
      CH("Wij ___ vier kleinkinderen.", ["heeft", "hebt", "hebben"], 2, "We have four grandchildren.", ("wij → hebben", "wij → hebben")),
      CH("___ jij een fiets?", ["Heb", "Hebt", "Heeft"], 0, "Do you have a bike?", ("Een vraag: heb jij? (zonder t)", "A question: heb jij? (no t)")),
      CH("Jullie ___ een zoon.", ["hebben", "heeft", "heb"], 0, "You have a son.", ("jullie → hebben", "jullie → hebben")),
      CH("Fadi ___ een fiets.", ["heb", "heeft", "hebben"], 1, "Fadi has a bike.", ("Fadi = hij → heeft", "Fadi = he → heeft")),
      CH("U ___ een mooi huis.", ["hebt", "heb", "hebben"], 0, "You have a beautiful house.", ("u → hebt (of heeft)", "u → hebt (or heeft)"))]),
    ex("choice", "Hebben of zijn?", "To have or to be?", items=[
      CH("Ik ___ een leuk huis.", ["heb", "ben"], 0, "I have a nice house.", ("Een huis hebben: ik heb.", "To have a house: ik heb.")),
      CH("Zij ___ een vrouw.", ["heeft", "is"], 1, "She is a woman.", ("Zij is een vrouw (to be).", "Zij is een vrouw: she IS a woman.")),
      CH("Hij ___ een vrouw.", ["heeft", "is"], 0, "He has a wife.", ("Hij heeft een vrouw: he has a wife.", "Hij heeft een vrouw: he HAS a wife.")),
      CH("Wij ___ Els en Niels.", ["hebben", "zijn"], 1, "We are Els and Niels.", ("Wij zijn Els en Niels (to be).", "We ARE Els and Niels.")),
      CH("Mijn moeder ___ klein.", ["heeft", "is"], 1, "My mother is small.", ("Klein zijn: mijn moeder is klein.", "To be small: is.")),
      CH("Mijn kinderen ___ groot.", ["hebben", "zijn"], 1, "My children are big.", ("Groot zijn: mijn kinderen zijn groot.", "To be big: zijn.")),
      CH("___ jullie een fiets?", ["Hebben", "Zijn"], 0, "Do you have a bike?", ("Een fiets hebben: hebben jullie?", "To have a bike: hebben."))]),
    ex("choice", "Goed of fout?", "Is the sentence right or wrong?", items=[
      CH("Ik heeft een zus.", ["goed", "fout"], 1, None, ("Goed is: Ik heb een zus.", "Correct: Ik heb een zus.")),
      CH("Jij hebt twee kinderen.", ["goed", "fout"], 0, None, ("Ja, jij → hebt.", "Yes, jij → hebt.")),
      CH("Wij heeft een auto.", ["goed", "fout"], 1, None, ("Goed is: Wij hebben een auto.", "Correct: Wij hebben een auto.")),
      CH("U heeft zes kleinkinderen.", ["goed", "fout"], 0, None, ("Ja, u heeft of u hebt: allebei goed.", "Yes — u heeft and u hebt are both fine.")),
      CH("Jullie heb een pen.", ["goed", "fout"], 1, None, ("Goed is: Jullie hebben een pen.", "Correct: Jullie hebben een pen.")),
      CH("Ik hebben een dochter.", ["goed", "fout"], 1, None, ("Goed is: Ik heb een dochter.", "Correct: Ik heb een dochter."))]),
    say([("Answer: Heb jij een broer? (yes)", "Ja, ik heb een broer."), ("Answer: Heb jij een auto? (no)", "Nee, ik heb geen auto."),
         ("Ask: Do you have children?", "Heb jij kinderen?")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
