"""Thema 5 · De dokter — lessons t5-01 … t5-14 (reference generator; edit the JSON directly afterwards).
The order of topics is inspired by the approach of TaalCompleet A1, thema 5. All texts, names, sentences,
dialogues and exercises are written for this site (no book texts, names or exercise sentences copied).
Health-care facts: thuisarts.nl (Dutch healthcare in English) and rijksoverheid.nl (see Bronnen)."""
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

# ---------------------------------------------------------------- 5.1
lessons["t5-01"] = dict(number="5.1", nl="Hoofd, schouders, knie en teen", en="Parts of the body",
  goals=["Name the parts of the body: het hoofd, de arm, de buik, het been …", "Say one or more: één hand, twee handen", "Say what you do with them: Ik loop met mijn benen"],
  sections=[
    vocab([V("het lichaam", "the body", "ut LIKH-aahm"), V("de mens · de mensen", "the person · people", "duh MENS · duh MEN-suh"),
           V("het hoofd", "the head", "ut HOHFT"), V("de schouder · de schouders", "the shoulder · the shoulders", "duh SKHOW-dur · duh SKHOW-durs"),
           V("de arm · de armen", "the arm · the arms", "duh AHRM · duh AHR-muh"), V("de hand · de handen", "the hand · the hands", "duh HAHNT · duh HAHN-duh"),
           V("de vinger · de vingers", "the finger · the fingers", "duh VING-ur · duh VING-urs"), V("de buik", "the belly · the stomach", "duh BOWK"),
           V("de rug", "the back", "duh RUHKH"), V("de bil · de billen", "the buttock · the bottom", "duh BIL · duh BIL-luh"),
           V("het been · de benen", "the leg · the legs", "ut BAYN · duh BAY-nuh"), V("de knie · de knieën", "the knee · the knees", "duh KNEE · duh KNEE-yuh"),
           V("de voet · de voeten", "the foot · the feet", "duh VOOT · duh VOO-tuh"), V("de teen · de tenen", "the toe · the toes", "duh TAYN · duh TAY-nuh"),
           V("lopen · ik loop", "to walk · I walk", "LOH-puh · ik LOHP")]),
    text("Yoga met Noor", "Yoga with Noor", [
      L("Noor geeft yogales in de sporthal.", "Noor teaches a yoga class in the sports hall."),
      L("'Goedemorgen allemaal! We beginnen.'", "'Good morning, everyone! Let's begin.'", "Noor"),
      L("'Doe je armen omhoog. Je handen zijn boven je hoofd.'", "'Put your arms up. Your hands are above your head.'", "Noor"),
      L("'Nu naar beneden. Je vingers zijn op je tenen.'", "'Now down. Your fingers are on your toes.'", "Noor"),
      L("'Au! Ik kom niet bij mijn tenen!'", "'Ouch! I can't reach my toes!'", "Daan"),
      L("'Geen probleem, Daan. Je handen op je knieën is ook goed.'", "'No problem, Daan. Your hands on your knees is fine too.'", "Noor"),
      L("'Nu op één been staan. Je rug is recht.'", "'Now stand on one leg. Your back is straight.'", "Noor"),
      L("Na de les heeft Daan pijn in zijn schouders. Maar hij is blij.", "After class Daan's shoulders hurt. But he's happy.")],
      "omhoog = up, naar beneden = down. Au! is what you say when something hurts."),
    info("Eén hand, twee handen", "One and more", paragraphs=[
      "Most body words get -en for more than one: de arm → de armen, de hand → de handen, de voet → de voeten. You'll learn all the rules in 5.4, 5.6 and 5.10.",
      "Watch out: het been → de benen and de teen → de tenen lose one e. De knie → de knieën gets two dots: knie-en, two syllables.",
      "With body parts Dutch uses mijn, jouw, zijn, haar: Ik heb pijn in mijn rug. English does the same.",
      "het hoofd is 'the head'. Your face is het gezicht — that's 5.3."],
      examples=[("Daan heeft lange armen.", "Daan has long arms."), ("Mijn voeten zijn koud.", "My feet are cold."), ("Ik heb pijn in mijn schouder.", "My shoulder hurts.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Noor geeft de yogales.", True, "Noor teaches the yoga class.", "Ja, in de sporthal.", "Yes, in the sports hall."),
      TF("Eerst zijn de handen boven het hoofd.", True, "First the hands are above the head.", "Ja: 'Doe je armen omhoog.'", "Yes: arms up."),
      TF("Daan doet zijn handen op zijn buik.", False, "Daan puts his hands on his belly.", "Nee, op zijn knieën.", "No, on his knees."),
      TF("Ze staan op twee benen.", False, "They stand on two legs.", "Nee, op één been.", "No, on one leg."),
      TF("Daan komt niet bij zijn tenen.", True, "Daan can't reach his toes.", "Ja: 'Ik kom niet bij mijn tenen!'", "Right."),
      TF("Na de les heeft Daan pijn in zijn knieën.", False, "After class Daan's knees hurt.", "Nee, in zijn schouders.", "No, his shoulders.")]),
    match("Zoek bij elkaar", "Find the pairs", [["het hoofd", "the head"], ["de schouder", "the shoulder"], ["de buik", "the belly"], ["de rug", "the back"],
      ["het been", "the leg"], ["de knie", "the knee"], ["de voet", "the foot"], ["de teen", "the toe"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Mijn schoenen zijn te klein. Ik heb pijn aan mijn …", ["tenen", "oren", "schouders"], 0, "My shoes are too small. My … hurt.", ("Schoenen zitten om je voeten en tenen.", "Shoes are around your feet and toes.")),
      CH("Een ring draag je om je …", ["vinger", "knie", "rug"], 0, "You wear a ring on your …", ("Een ring zit om een vinger.", "A ring goes on a finger.")),
      CH("De stoel is hard. Au, mijn …!", ["billen", "tenen", "handen"], 0, "The chair is hard. Ouch, my …!", ("Op een stoel zit je op je billen.", "You sit on your bottom.")),
      CH("Ik draag een zware tas op mijn …", ["schouder", "teen", "knie"], 0, "I carry a heavy bag on my …", ("Een tas draag je op je schouder.", "A bag goes on your shoulder.")),
      CH("Een voet heeft vijf …", ["tenen", "vingers", "knieën"], 0, "A foot has five …", ("Aan je voet zitten tenen.", "Toes are on your foot.")),
      CH("Ik heb veel gegeten. Mijn ___ is vol.", ["buik", "rug", "arm"], 0, "I ate a lot. My … is full.", ("Eten gaat naar je buik.", "Food goes to your belly."))]),
    spell([("mens", "person"), ("buik", "belly"), ("hoofd", "head"), ("rug", "back"), ("schouder", "shoulder"), ("knie", "knee"), ("voet", "foot")]),
    order([(["mijn", "rug", "doet", "pijn"], "Mijn rug doet pijn.", "My back hurts."),
           (["doe", "je", "armen", "omhoog"], "Doe je armen omhoog.", "Put your arms up."),
           (["Daan", "staat", "op", "één", "been"], "Daan staat op één been.", "Daan is standing on one leg.")]),
    say([("Point to your head and say it.", "Dit is mijn hoofd."), ("Say: my knee hurts.", "Mijn knie doet pijn."),
         ("Say: Ouch, my toes!", "Au, mijn tenen!")]),
  ])

# ---------------------------------------------------------------- 5.2
def KT(word, opts, a, rule):
    return CH(word, opts, a, None, rule)
lessons["t5-02"] = dict(number="5.2", nl="Schou-der", en="Word stress: SCHOU-der",
  goals=["Hear which syllable is loudest: de klemtoon", "Know that most Dutch words stress the first syllable", "Know the common exceptions: be-, ge-, ver- and words like ba-NAAN"],
  sections=[
    vocab([V("de klemtoon", "the stress (on a syllable)", "duh KLEM-tohn"), V("de lettergreep · de lettergrepen", "the syllable · the syllables", "duh LET-tur-khrayp · duh LET-tur-khray-puh"),
           V("hoog · hoger", "high · higher", "HOHKH · HOH-khur"), V("de klank", "the sound", "duh KLAHNK"), V("leren", "to learn", "LAY-ruh"),
           V("het woordenboek", "the dictionary", "ut VOHR-duh-book")]),
    info("Waar ligt de klemtoon?", "Where's the stress?", paragraphs=[
      "In 4.14 you split words into syllables: schou-der, fa-mi-lie. In every word ONE syllable is a bit louder and higher. That's de klemtoon.",
      "Most Dutch words: stress on the FIRST syllable — SCHOU-der, VIN-ger, KEU-ken, ZA-ter-dag, BOO-ter-ham.",
      "Words that start with be-, ge- or ver- never stress that part: be-DANKT, ge-TROUWD, ver-KO-per.",
      "Many words from French or Latin stress the end: ci-TROEN, a-po-THEEK, ca-DEAU, res-tau-RANT. And some just have to be learned: me-di-CIJN, as-sis-TEN-te, ok-TO-ber.",
      "Not sure? A dictionary shows it — in our Woordenboek you can listen to every word."],
      examples=[("SCHOU-der", "shoulder"), ("a-po-THEEK", "pharmacy"), ("me-di-CIJN", "medicine"), ("be-TA-len", "to pay")]),
    repeat([("schouder", "SCHOU-der · shoulder"), ("vinger", "VIN-ger · finger"), ("keuken", "KEU-ken · kitchen"), ("boterham", "BO-ter-ham · slice of bread"),
            ("citroen", "ci-TROEN · lemon"), ("apotheek", "a-po-THEEK · pharmacy"), ("medicijn", "me-di-CIJN · medicine"), ("oktober", "ok-TO-ber · October"),
            ("betalen", "be-TA-len · to pay"), ("vergeten", "ver-GE-ten · to forget")]),
    listen("Waar ligt de klemtoon?", "Where's the stress?", [
      ("huisarts", ["HUIS-arts", "huis-ARTS"], 0), ("cadeau", ["CA-deau", "ca-DEAU"], 1), ("lichaam", ["LI-chaam", "li-CHAAM"], 0),
      ("ontbijt", ["ONT-bijt", "ont-BIJT"], 1), ("knoflook", ["KNOF-look", "knof-LOOK"], 0), ("bezoek", ["BE-zoek", "be-ZOEK"], 1),
      ("spinazie", ["SPI-na-zie", "spi-NA-zie"], 1), ("ziekenhuis", ["ZIE-ken-huis", "zie-ken-HUIS"], 0)],
      "Listen for the syllable that's a little louder and higher."),
    choice("Waar ligt de klemtoon?", "Where's the stress?", [
      KT("september", ["SEP-tem-ber", "sep-TEM-ber", "sep-tem-BER"], 1, ("sep-TEM-ber, net als de-CEM-ber.", "sep-TEM-ber, like de-CEM-ber.")),
      KT("gezellig", ["GE-zel-lig", "ge-ZEL-lig", "ge-zel-LIG"], 1, ("ge- heeft nooit de klemtoon: ge-ZEL-lig.", "ge- is never stressed.")),
      KT("internet", ["IN-ter-net", "in-TER-net"], 0, ("IN-ter-net: de eerste lettergreep.", "First syllable.")),
      KT("tomaat", ["TO-maat", "to-MAAT"], 1, ("to-MAAT: de klemtoon aan het eind.", "Stress at the end.")),
      KT("gebruiken", ["GE-brui-ken", "ge-BRUI-ken", "ge-brui-KEN"], 1, ("ge-BRUI-ken: ge- niet.", "Not on ge-.")),
      KT("lekker", ["LEK-ker", "lek-KER"], 0, ("LEK-ker: de eerste lettergreep.", "First syllable."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("In elk woord heeft één lettergreep de …", ["klemtoon", "klank", "letter"], 0, "In every word one syllable has the …", ("de klemtoon = stress.", "stress = klemtoon.")),
      CH("De klemtoon zeg je met een ___ klank.", ["hogere", "lange", "kleine"], 0, "You say the stressed syllable with a higher sound.", ("hoger = higher.", "higher = hoger.")),
      CH("Weet je de klemtoon niet? Kijk in je …", ["woordenboek", "lichaam", "klank"], 0, "Don't know the stress? Look in your …", ("Het woordenboek helpt.", "The dictionary helps."))]),
    say([("Say 'zaterdag' with the stress on ZA.", "ZA-ter-dag"), ("Say 'apotheek' with the stress at the end.", "a-po-THEEK"),
         ("Say 'assistente' the Dutch way.", "as-sis-TEN-te")]),
  ], uitspraak="klinkers")

# ---------------------------------------------------------------- 5.3
lessons["t5-03"] = dict(number="5.3", nl="Oren, ogen en neus", en="The face",
  goals=["Name the parts of the face: het oog, de neus, de mond, het oor …", "Say what you do with them: Ik kijk met mijn ogen", "Describe someone: Hij heeft een baard"],
  sections=[
    vocab([V("het gezicht", "the face", "ut khuh-ZIKHT"), V("het haar", "the hair", "ut HAAHR"), V("het oog · de ogen", "the eye · the eyes", "ut OHKH · duh OH-khuh"),
           V("het oor · de oren", "the ear · the ears", "ut OHR · duh OH-ruh"), V("de neus", "the nose", "duh NEUS"), V("de mond", "the mouth", "duh MONT"),
           V("de lip · de lippen", "the lip · the lips", "duh LIP · duh LIP-puh"), V("de tand · de tanden", "the tooth · the teeth", "duh TAHNT · duh TAHN-duh"),
           V("de wang · de wangen", "the cheek · the cheeks", "duh VAHNG · duh VAHNG-uh"), V("de kin", "the chin", "duh KIN"), V("de nek", "the neck (back)", "duh NEK"),
           V("de baard", "the beard", "duh BAAHRT"), V("de snor", "the mustache", "duh SNOR"), V("kijken · ik kijk", "to look · I look", "KEY-kuh · ik KEYK"),
           V("horen · ik hoor", "to hear · I hear", "HOH-ruh · ik HOHR"), V("praten · ik praat", "to talk · I talk", "PRAAH-tuh · ik PRAAHT")]),
    text("Wie is het?", "Who is it?", [
      L("Sem en Yara doen een spel. Sem zegt iets over een man. Yara raadt wie het is.", "Sem and Yara play a game. Sem says something about a man. Yara guesses who it is."),
      L("Hij heeft kort, zwart haar.", "He has short, black hair.", "Sem"), L("Heeft hij een baard?", "Does he have a beard?", "Yara"),
      L("Nee, geen baard. Wel een grote snor.", "No, no beard. But a big mustache.", "Sem"),
      L("En zijn ogen? Zijn die blauw?", "And his eyes? Are they blue?", "Yara"), L("Nee, bruin. En hij heeft rode wangen.", "No, brown. And he has red cheeks.", "Sem"),
      L("Ik weet het! Het is onze buurman, meneer Brink!", "I know! It's our neighbor, Mr. Brink!", "Yara"), L("Ja, goed zo!", "Yes, well done!", "Sem")],
      "raden = to guess. Wel = 'but … does': Geen baard, wel een snor."),
    info("Ik kijk met mijn ogen", "What do you do with them?", paragraphs=[
      "kijken met je ogen, horen met je oren, praten met je mond, eten met je mond en je tanden.",
      "het oog → de ogen and het oor → de oren lose one letter in the plural (you'll see why in 5.6).",
      "het haar (hair on your head) is singular in Dutch: Zij heeft lang haar. Not 'haren'!",
      "de nek is the back of your neck. Pijn in je nek = a stiff, sore neck."],
      examples=[("Oma hoort niet zo goed.", "Grandma doesn't hear very well."), ("Hij heeft een baard.", "He has a beard."), ("Zij heeft lang, bruin haar.", "She has long brown hair.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Sem en Yara doen een spel.", True, "Sem and Yara are playing a game.", "Ja, Yara raadt wie het is.", "Yes, Yara guesses."),
      TF("De man heeft lang haar.", False, "The man has long hair.", "Nee, kort, zwart haar.", "No, short black hair."),
      TF("De man heeft rode wangen.", True, "The man has red cheeks.", "Ja: 'hij heeft rode wangen'.", "Yes."),
      TF("Meneer Brink heeft een baard.", False, "Mr. Brink has a beard.", "Nee, hij heeft een snor.", "No, a mustache."),
      TF("Meneer Brink heeft bruine ogen.", True, "Mr. Brink has brown eyes.", "Ja: 'Nee, bruin.'", "Yes, brown.")]),
    match("Zoek bij elkaar", "Find the pairs", [["het oog", "the eye"], ["het oor", "the ear"], ["de neus", "the nose"], ["de mond", "the mouth"],
      ["de tanden", "the teeth"], ["de wang", "the cheek"], ["de baard", "the beard"], ["de snor", "the mustache"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("De muziek is hard. Ik doe mijn handen op mijn …", ["oren", "ogen", "kin"], 0, "The music is loud. I put my hands over my …", ("Muziek hoor je met je oren.", "You hear music with your ears.")),
      CH("Ik ben moe. Ik doe mijn ___ dicht.", ["ogen", "oren", "wangen"], 0, "I'm tired. I close my …", ("Moe: ogen dicht.", "Tired: eyes closed.")),
      CH("De tandarts kijkt in je …", ["mond", "neus", "nek"], 0, "The dentist looks in your …", ("Tanden zitten in je mond.", "Teeth are in your mouth.")),
      CH("Hij heeft zwart …", ["haar", "tand", "lip"], 0, "He has black …", ("zwart haar = black hair.", "black hair.")),
      CH("Het is koud! Mijn ___ is rood.", ["neus", "tand", "baard"], 0, "It's cold! My … is red.", ("In de kou wordt je neus rood.", "A cold red nose.")),
      CH("Een man met haar op zijn kin en wangen heeft een …", ["baard", "snor", "nek"], 0, "A man with hair on his chin and cheeks has a …", ("Dat is een baard.", "That's a beard."))]),
    conj([("Ik ___ met mijn ogen.", "kijken", "kijk", "I look with my eyes.", "ik → kijk", "ik → kijk"),
          ("Oma ___ niet goed.", "horen", "hoort", "Grandma doesn't hear well.", "oma = zij → hoor + t", "grandma = she → hoor + t"),
          ("Wij ___ Nederlands.", "praten", "praten", "We speak Dutch.", "wij → praten", "wij → praten"),
          ("___ jij de bel?", "horen", "Hoor", "Do you hear the doorbell?", "Vraag: hoor jij — zonder t.", "Question: no t."),
          ("Hij ___ veel.", "praten", "praat", "He talks a lot.", "hij → praat + t = praat (geen tt)", "he → praat: no tt")]),
    spell([("neus", "nose"), ("mond", "mouth"), ("baard", "beard"), ("snor", "mustache"), ("wang", "cheek"), ("gezicht", "face")]),
    say([("Say: I have brown eyes.", "Ik heb bruine ogen."), ("Describe your hair.", "Ik heb kort, zwart haar."),
         ("Ask: Does he have a beard?", "Heeft hij een baard?")]),
  ])

# ---------------------------------------------------------------- 5.4
lessons["t5-04"] = dict(number="5.4", nl="Voet – voeten, lip – lippen", en="Plurals with -en (1): short vowels",
  goals=["Make the plural with -en: één voet, twee voeten", "Double the consonant after a short vowel: één lip, twee lippen", "Know that plural words always take de"],
  sections=[
    vocab([V("het enkelvoud", "the singular (one)", "ut EN-kul-vowt"), V("het meervoud", "the plural (more)", "ut MAYR-vowt"),
           V("de klinker", "the vowel", "duh KLIN-kur"), V("de medeklinker", "the consonant", "duh MAY-duh-klin-kur"), V("kort", "short", "KORT"),
           V("het mes · de messen", "the knife · the knives", "ut MES · duh MES-suh"), V("de kop · de koppen", "the cup (mug) · the cups", "duh KOP · duh KOP-puh"),
           V("de bel · de bellen", "the bell · the bells", "duh BEL · duh BEL-luh"), V("de zus · de zussen", "the sister · the sisters", "duh ZUHS · duh ZUHS-suh")]),
    info("Het meervoud met -en", "The plural with -en", paragraphs=[
      "One thing is enkelvoud (singular); two or more is meervoud (plural). Most words get -en: de arm → de armen, de deur → de deuren, de vork → de vorken.",
      "Short vowel + one consonant at the end? Write that consonant twice: de lip → de lippen, het mes → de messen, de kop → de koppen, de bel → de bellen.",
      "Why? Remember 4.14: ko-pen would have a long o (and it's a different word: kopen = to buy!). The double p keeps the o short: kop-pen.",
      "Plural words always take de: het mes → de messen, het kind → de kinderen.",
      "Already two consonants? Nothing to double: de hand → de handen, de tand → de tanden."],
      examples=[("één arm – twee armen", "one arm – two arms"), ("één lip – twee lippen", "one lip – two lips"), ("één mes – zes messen", "one knife – six knives")]),
    choice("Eén of meer?", "One or more?", [
      CH("de handen", ["één · one", "meer · more"], 1, None, ("handen = meer dan één hand.", "More than one hand.")),
      CH("de mond", ["één · one", "meer · more"], 0, None, ("de mond: één.", "One mouth.")),
      CH("de vorken", ["één · one", "meer · more"], 1, None, ("vorken: -en = meervoud.", "-en: plural.")),
      CH("de kin", ["één · one", "meer · more"], 0, None, ("de kin: één.", "One chin.")),
      CH("de knieën", ["één · one", "meer · more"], 1, None, ("knieën: twee knieën.", "Two knees."))]),
    choice("Schrijf het meervoud", "Write the plural", [
      CH("één glas – zes …", ["glasen", "glazen", "glassen"], 1, None, ("Een uitzondering: glazen (de a wordt lang!). Leer dit woord apart.", "An exception: glazen. Learn it separately.")),
      CH("één vork – vier …", ["vorken", "vorkken", "vorks"], 0, None, ("rk: al twee medeklinkers.", "rk: nothing to double.")),
      CH("één kop – twee …", ["kopen", "koppen", "kops"], 1, None, ("Korte o: dubbele p. (kopen = to buy!)", "Short o: double p.")),
      CH("één bel – drie …", ["belen", "bellen", "bels"], 1, None, ("Korte e: dubbele l.", "Short e: double l.")),
      CH("één mes – vijf …", ["messen", "mesen", "mezen"], 0, None, ("Korte e: dubbele s.", "Short e: double s.")),
      CH("één pot – acht …", ["poten", "potten", "pots"], 1, None, ("Korte o: dubbele t.", "Short o: double t.")),
      CH("één stad – twee …", ["staden", "steden", "stadden"], 1, None, ("Een uitzondering: steden. Leer dit woord apart.", "An exception: steden.")),
      CH("één wolk – tien …", ["wolken", "wolkken", "wolks"], 0, None, ("lk: niets dubbel.", "lk: nothing to double."))]),
    listen("Eén of meer?", "One or more?", [
      ("de koppen", ["één · one", "meer · more"], 1), ("de vinger", ["één · one", "meer · more"], 0), ("de armen", ["één · one", "meer · more"], 1),
      ("de zussen", ["één · one", "meer · more"], 1), ("het mes", ["één · one", "meer · more"], 0), ("de lippen", ["één · one", "meer · more"], 1)]),
    spell([("armen", "arms"), ("lippen", "lips"), ("messen", "knives"), ("tanden", "teeth"), ("koppen", "cups"), ("zussen", "sisters")], "Schrijf het meervoud", "Write the plural"),
    say([("Say: I have two sisters.", "Ik heb twee zussen."), ("Say: one cup, two cups.", "één kop, twee koppen"),
         ("Say: one knife, five knives.", "één mes, vijf messen")]),
  ])

# ---------------------------------------------------------------- 5.5
lessons["t5-05"] = dict(number="5.5", nl="Een afspraak maken", en="Making an appointment",
  goals=["Call the doctor's office: Ik wil graag een afspraak maken", "Ask for another time: Kan het eerder? Kan het later?", "Use waarom and maar"],
  sections=[
    vocab([V("bellen · ik bel", "to call (phone) · I call", "BEL-luh · ik BEL"), V("de huisarts", "the family doctor · the GP", "duh HOWS-ahrts"),
           V("de tandarts", "the dentist", "duh TAHNT-ahrts"), V("de assistente", "the (doctor's) assistant", "duh ahs-sis-TEN-tuh"),
           V("de afspraak", "the appointment", "duh AHF-spraahk"), V("een afspraak maken", "to make an appointment", "un AHF-spraahk MAAH-kuh"),
           V("de controle", "the check-up", "duh kon-TRAW-luh"), V("de koorts", "the fever", "duh KOHRTS"), V("de pijn", "the pain", "duh PEYN"),
           V("waarom", "why", "vaah-ROM"), V("eerder", "earlier · sooner", "AYR-dur"), V("later", "later", "LAAH-tur"), V("maar", "but", "MAAHR")]),
    text("Thijs belt de huisarts", "Thijs calls his doctor", [
      L("Goedemorgen, huisartsenpraktijk De Linde, met Ilse.", "Good morning, De Linde family practice, Ilse speaking.", "assistente"),
      L("Goedemorgen, met Thijs Bakker. Ik wil graag een afspraak maken met de huisarts.", "Good morning, this is Thijs Bakker. I'd like to make an appointment with the doctor.", "Thijs"),
      L("Waarom wilt u een afspraak?", "Why do you want an appointment?", "assistente"),
      L("Ik heb pijn in mijn rug. Al vier dagen.", "I have pain in my back. For four days now.", "Thijs"),
      L("Heeft u ook koorts?", "Do you also have a fever?", "assistente"), L("Nee, geen koorts.", "No, no fever.", "Thijs"),
      L("Kunt u vrijdag om 11:45?", "Can you come on Friday at 11:45?", "assistente"),
      L("Hmm, kan het eerder? Ik heb veel pijn.", "Hmm, can it be sooner? I'm in a lot of pain.", "Thijs"),
      L("Vandaag om 15:15 kan ook.", "Today at 15:15 is possible too.", "assistente"),
      L("Ja, graag. Dank u wel!", "Yes, please. Thank you!", "Thijs"), L("Graag gedaan. Tot straks.", "You're welcome. See you later.", "assistente")]),
    info("Naar de huisarts", "Seeing a doctor in the Netherlands", paragraphs=[
      "Everyone in the Netherlands is registered with one family doctor (de huisarts) near home. You go there first — for almost everything.",
      "You call the practice and talk to the doctor's assistant (de assistente). She asks why you want to come and plans the appointment. Many practices want you to call early in the morning.",
      "Life-threatening? Call 112. Urgent but not life-threatening in the evening, at night, on a weekend or a holiday? Call de huisartsenpost (the out-of-hours GP service). Its number is on your GP's website.",
      "waarom = why. maar = but: Ik kan donderdag niet, maar vrijdag wel.",
      "Times: Dutch people say and write the 24-hour clock: om 15:15 (also written 15.15 uur). You'll learn the clock in Thema 6."],
      examples=[("Ik wil graag een afspraak maken.", "I'd like to make an appointment."), ("Kan het eerder?", "Can it be earlier?"), ("Kan het later?", "Can it be later?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Thijs belt de tandarts.", False, "Thijs calls the dentist.", "Nee, hij belt de huisarts.", "No, the family doctor."),
      TF("Thijs praat met de assistente.", True, "Thijs talks to the assistant.", "Ja, met Ilse.", "Yes, with Ilse."),
      TF("Thijs heeft pijn in zijn buik.", False, "Thijs has a stomachache.", "Nee, in zijn rug.", "No, in his back."),
      TF("Thijs heeft koorts.", False, "Thijs has a fever.", "Nee: 'Nee, geen koorts.'", "No fever."),
      TF("Thijs wil een afspraak eerder dan vrijdag.", True, "Thijs wants an appointment before Friday.", "Ja: 'Kan het eerder?'", "Yes: earlier."),
      TF("Thijs gaat vandaag om 15:15 naar de huisarts.", True, "Thijs goes to the doctor today at 15:15.", "Ja, vandaag om 15:15.", "Yes, today.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Mijn hoofd is heel warm: 39 graden! Ik heb …", ["koorts", "een afspraak", "een controle"], 0, "My head is very hot: 39 degrees! I have a …", ("39 graden = koorts.", "39 °C (102 °F) = fever.")),
      CH("Elk half jaar ga ik naar de tandarts voor een …", ["controle", "koorts", "pijn"], 0, "Every six months I go to the dentist for a …", ("een controle = check-up.", "a check-up.")),
      CH("Ik heb pijn in mijn tand. Ik bel de …", ["tandarts", "slager", "bakker"], 0, "I have a toothache. I call the …", ("Tanden: de tandarts.", "Teeth: the dentist.")),
      CH("Ik kan om 9:00 niet. Kan het …?", ["later", "waarom", "maar"], 0, "I can't make it at 9:00. Can it be later?", ("later = later.", "later.")),
      CH("___ wilt u een afspraak? — Ik heb pijn.", ["Waarom", "Maar", "Eerder"], 0, "Why do you want an appointment? — I'm in pain.", ("waarom = why.", "why = waarom.")),
      CH("Ik wil een ijsje, ___ ik heb geen geld.", ["maar", "waarom", "later"], 0, "I want an ice cream, but I have no money.", ("maar = but.", "but = maar."))]),
    order([(["ik", "wil", "graag", "een", "afspraak", "maken"], "Ik wil graag een afspraak maken.", "I'd like to make an appointment."),
           (["kan", "het", "eerder"], "Kan het eerder?", "Can it be earlier?"),
           (["waarom", "ga", "je", "naar", "de", "huisarts"], "Waarom ga je naar de huisarts?", "Why are you going to the doctor?")]),
    say([("Call the practice: say good morning and your name.", "Goedemorgen, met Alex."), ("Say you'd like an appointment.", "Ik wil graag een afspraak maken."),
         ("Say you have a fever.", "Ik heb koorts."), ("Ask if it can be later.", "Kan het later?")]),
  ])

# ---------------------------------------------------------------- 5.6
lessons["t5-06"] = dict(number="5.6", nl="Been – benen, huis – huizen", en="Plurals with -en (2): long vowels, f → v, s → z",
  goals=["Drop one vowel letter in the plural: één been, twee benen", "Change f into v: één neef, drie neven", "Change s into z: één huis, vier huizen"],
  sections=[
    vocab([V("lang", "long", "LAHNG"), V("de muur · de muren", "the wall · the walls", "duh MEWR · duh MEW-ruh"), V("het raam · de ramen", "the window · the windows", "ut RAAHM · duh RAAH-muh"),
           V("de neef · de neven", "the nephew · male cousin · nephews", "duh NAYF · duh NAY-vuh"), V("het huis · de huizen", "the house · the houses", "ut HOWS · duh HOW-zuh"),
           V("de brief · de brieven", "the letter · the letters", "duh BREEF · duh BREE-vuh"), V("de prijs · de prijzen", "the price · the prices", "duh PREYS · duh PREY-zuh"),
           V("de straat · de straten", "the street · the streets", "duh STRAAHT · duh STRAAH-tuh")]),
    info("Lange klinker in het meervoud", "Long vowels in the plural", paragraphs=[
      "Two of the same vowels (aa, ee, oo, uu) + one consonant at the end? In the plural one vowel goes: het jaar → de jaren, de week → de weken, het uur → de uren, het oor → de oren.",
      "The sound stays long! we-ken: the e ends the syllable, so one e is enough (4.14).",
      "Ends in f? Write v: de druif → de druiven, de brief → de brieven.",
      "Ends in s? Write z: de reis → de reizen, de kaas → de kazen. (Not always: de bus → de bussen. Short vowel = double s.)",
      "Two different vowels like oe, ui, ie don't change: de voet → de voeten, de knie → de knieën."],
      examples=[("één oor – twee oren", "one ear – two ears"), ("een brief – zes brieven", "a letter – six letters"), ("een reis – twee reizen", "a trip – two trips")]),
    choice("Schrijf het meervoud", "Write the plural", [
      CH("één teen – tien …", ["teenen", "tenen", "tennen"], 1, None, ("ee + n: één e weg → tenen.", "Drop one e: tenen.")),
      CH("één buur – drie …", ["buuren", "buren", "burren"], 1, None, ("uu + r: buren.", "buren.")),
      CH("één taart – twee …", ["taarten", "tarten", "taarrten"], 0, None, ("rt: twee medeklinkers, dus aa blijft: taarten.", "Two consonants after aa: it stays.")),
      CH("één boom – vijf …", ["boomen", "bomen", "bommen"], 1, None, ("bomen. (bommen = bombs!)", "bomen (bommen = bombs!).")),
      CH("één jaar – twee …", ["jaaren", "jaren", "jarren"], 1, None, ("jaren.", "jaren.")),
      CH("één druif – twintig …", ["druifen", "druiven", "druiffen"], 1, None, ("f wordt v: druiven.", "f becomes v.")),
      CH("één reis – drie …", ["reisen", "reizen", "reissen"], 1, None, ("s wordt z: reizen.", "s becomes z.")),
      CH("één roos – twaalf …", ["rozen", "roosen", "roozen"], 0, None, ("één o weg + s wordt z: rozen.", "Drop one o, s → z: rozen.")),
      CH("één kaas – vier …", ["kaasen", "kazen", "kaazen"], 1, None, ("kazen.", "kazen.")),
      CH("één week – zes …", ["weeken", "weken", "wekken"], 1, None, ("weken.", "weken."))]),
    listen("Wat hoor je?", "What do you hear?", [
      ("de benen", ["de bennen", "de benen"], 1), ("de ramen", ["de rammen", "de ramen"], 1), ("de pannen", ["de pannen", "de panen"], 0),
      ("de neven", ["de neven", "de nevven"], 0), ("de huizen", ["de huisen", "de huizen"], 1), ("de zussen", ["de zussen", "de zuzen"], 0)],
      "Short vowel: double consonant. Long vowel: one vowel letter."),
    spell([("benen", "legs"), ("ogen", "eyes"), ("ramen", "windows"), ("neven", "nephews"), ("huizen", "houses"), ("brieven", "letters")], "Schrijf het meervoud", "Write the plural"),
    say([("Say: I have two cousins (neven).", "Ik heb twee neven."), ("Say: The house has six windows.", "Het huis heeft zes ramen."),
         ("Say: one house, four houses.", "één huis, vier huizen")]),
  ])

# ---------------------------------------------------------------- 5.7
lessons["t5-07"] = dict(number="5.7", nl="Naar de dokter", en="Going to the doctor",
  goals=["Say what's wrong: Ik ben ziek. Ik heb last van mijn buik.", "Use -pijn words: hoofdpijn, buikpijn, rugpijn", "Understand where you get medicine: de apotheek"],
  sections=[
    vocab([V("ziek", "sick · ill", "ZEEK"), V("de dokter", "the doctor", "duh DOK-tur"), V("het probleem", "the problem", "ut proh-BLAYM"),
           V("last hebben van", "to be bothered by · to have trouble with", "LAHST HEB-buh vahn"), V("de hoofdpijn", "the headache", "duh HOHFT-peyn"),
           V("de buikpijn", "the stomachache", "duh BOWK-peyn"), V("het medicijn · de medicijnen", "the medicine · medicines", "ut may-dee-SEYN · duh may-dee-SEY-nuh"),
           V("nodig hebben", "to need", "NOH-dukh HEB-buh"), V("halen · ik haal", "to get · to fetch · I get", "HAAH-luh · ik HAAHL"),
           V("de apotheek", "the pharmacy", "duh ah-poh-TAYK"), V("het ziekenhuis", "the hospital", "ut ZEE-kuh-hows"), V("ander · andere", "other · different", "AHN-dur · AHN-duh-ruh"),
           V("soms", "sometimes", "SOMS"), V("bijvoorbeeld", "for example", "bey-VOHR-baylt")]),
    text("Iris is ziek", "Iris is sick", [
      L("Iris is ziek. Ze heeft al een week last van haar buik.", "Iris is sick. Her stomach has been bothering her for a week."),
      L("Ze maakt een afspraak met de huisarts.", "She makes an appointment with the doctor."),
      L("Goedemiddag. Wat is het probleem?", "Good afternoon. What's the problem?", "huisarts"),
      L("Ik heb buikpijn. En soms heb ik ook hoofdpijn.", "I have a stomachache. And sometimes I have a headache too.", "Iris"),
      L("Eet u goed? En drinkt u genoeg water?", "Are you eating well? And drinking enough water?", "huisarts"),
      L("Nee, niet zo goed.", "No, not very well.", "Iris"),
      L("U krijgt een medicijn. U kunt het halen bij de apotheek.", "You'll get a medicine. You can pick it up at the pharmacy.", "huisarts"),
      L("Is het na een week niet beter? Dan stuur ik u naar een andere dokter in het ziekenhuis.", "If it isn't better after a week, I'll send you to another doctor at the hospital.", "huisarts")]),
    info("Ik heb last van mijn buik", "Saying what's wrong", paragraphs=[
      "Three ways to say the same: Ik heb last van mijn buik. Ik heb pijn in mijn buik. Ik heb buikpijn.",
      "Stick pijn after the body part: hoofdpijn, buikpijn, rugpijn, nekpijn, keelpijn, kiespijn (toothache).",
      "The huisarts sends you to a specialist in the hospital only when it's needed — you don't go straight to the hospital yourself (except in an emergency).",
      "Medicine on a prescription is only sold at de apotheek (the pharmacy). More in 5.12.",
      "ander/andere: een andere dokter (de-word), een ander boek (het-word)."],
      examples=[("Ik ben ziek.", "I'm sick."), ("Ik heb last van mijn knie.", "My knee is bothering me."), ("Ik heb soms hoofdpijn.", "I sometimes have a headache.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Iris heeft last van haar buik.", True, "Iris's stomach is bothering her.", "Ja, al een week.", "Yes, for a week."),
      TF("Iris heeft altijd hoofdpijn.", False, "Iris always has a headache.", "Nee, soms.", "No, sometimes."),
      TF("Iris drinkt genoeg water.", False, "Iris drinks enough water.", "Nee: 'niet zo goed'.", "No, not very well."),
      TF("Iris haalt het medicijn bij de apotheek.", True, "Iris picks up the medicine at the pharmacy.", "Ja, bij de apotheek.", "Yes."),
      TF("Iris gaat nu naar het ziekenhuis.", False, "Iris is going to the hospital now.", "Nee, alleen als het na een week niet beter is.", "Only if it isn't better after a week.")]),
    choice("Welke zin betekent bijna hetzelfde?", "Which sentence means almost the same?", [
      CH("Mijn schouder doet pijn.", ["Ik heb last van mijn schouder.", "Ik heb een andere schouder."], 0, None, ("last hebben van ≈ pijn hebben.", "≈ pain.")),
      CH("Wim heeft rugpijn.", ["Wim heeft pijn in zijn rug.", "Wim heeft een rug."], 0, None, ("rugpijn = pijn in je rug.", "Pain in your back.")),
      CH("Ik ben niet ziek.", ["Ik ben gezond.", "Ik ben soms ziek."], 0, None, ("gezond = niet ziek.", "healthy = not sick.")),
      CH("Ik eet graag groente, bijvoorbeeld wortels.", ["Wortels vind ik lekker.", "Ik eet geen wortels."], 0, None, ("bijvoorbeeld = for example.", "for example.")),
      CH("Ik ga brood halen.", ["Ik ga brood kopen en mee naar huis nemen.", "Ik ga brood eten."], 0, None, ("halen = gaan en meenemen.", "fetch = go and get it."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Je haalt medicijnen bij de …", ["apotheek", "slager", "bakker"], 0, "You get medicine at the …", ("Medicijnen: de apotheek.", "Medicine: the pharmacy.")),
      CH("Ik heb koorts en hoofdpijn. Ik ben …", ["ziek", "soms", "ander"], 0, "I have a fever and a headache. I'm …", ("ziek = sick.", "sick.")),
      CH("Ik eet ___ vis, maar niet vaak.", ["soms", "ziek", "ander"], 0, "I sometimes eat fish, but not often.", ("soms = sometimes.", "sometimes.")),
      CH("Mijn computer is kapot. Dat is een groot …", ["probleem", "medicijn", "ziekenhuis"], 0, "My computer is broken. That's a big problem.", ("het probleem.", "the problem.")),
      CH("Hij heeft een operatie in het …", ["ziekenhuis", "apotheek", "probleem"], 0, "He's having an operation in the …", ("Operaties: in het ziekenhuis.", "Operations: the hospital."))]),
    order([(["ik", "heb", "last", "van", "mijn", "knie"], "Ik heb last van mijn knie.", "My knee is bothering me."),
           (["ik", "heb", "soms", "hoofdpijn"], "Ik heb soms hoofdpijn.", "I sometimes have a headache."),
           (["waar", "is", "de", "apotheek"], "Waar is de apotheek?", "Where is the pharmacy?")]),
    say([("Say you're sick.", "Ik ben ziek."), ("Say your back is bothering you.", "Ik heb last van mijn rug."),
         ("Say you have a stomachache.", "Ik heb buikpijn."), ("Say you're coming to pick up your medicine.", "Ik kom mijn medicijnen halen.")]),
  ])

# ---------------------------------------------------------------- 5.8
lessons["t5-08"] = dict(number="5.8", nl="Jij of u?", en="Informal jij or formal u?",
  goals=["Choose jij (informal) or u (formal)", "Use first name or meneer/mevrouw + last name", "Answer Hoe gaat het met je? and Hoe gaat het met u?"],
  sections=[
    vocab([V("zeggen tegen", "to say to · to call someone", "ZEKH-khuh TAY-khuh"), V("kennen · ik ken", "to know (a person) · I know", "KEN-nuh · ik KEN"),
           V("jong", "young", "YONG"), V("oud", "old", "OWT"), V("de voornaam", "the first name", "duh VOHR-naahm"), V("de achternaam", "the last name", "duh AKH-tur-naahm"),
           V("meneer", "Mr. · sir", "muh-NAYR"), V("mevrouw", "Mrs. · Ms. · ma'am", "muh-VROW"), V("Hoe gaat het met je?", "How are you? (informal)", "hoo KHAAHT ut met yuh"),
           V("Hoe gaat het met u?", "How are you? (formal)", "hoo KHAAHT ut met EW")]),
    text("Op straat en bij de dokter", "On the street and at the doctor's", [
      L("Hoi Kees!", "Hi Kees!", "Anouk"), L("Hoi Anouk! Hoe gaat het met je?", "Hi Anouk! How are you?", "Kees"),
      L("Goed! En met jou?", "Good! And you?", "Anouk"), L("Ook goed, dank je.", "Good too, thanks.", "Kees"),
      L("Een uur later is Anouk bij de huisarts.", "An hour later Anouk is at the doctor's."),
      L("Goedemiddag, mevrouw Smit.", "Good afternoon, Ms. Smit.", "huisarts"), L("Dag dokter.", "Hello, doctor.", "Anouk"),
      L("Hoe gaat het met u?", "How are you?", "huisarts"), L("Goed, dank u. Maar mijn knie niet.", "Fine, thank you. But my knee isn't.", "Anouk")],
      "Kees is Anouk's neighbor: they say jij/je. The doctor and Anouk say u."),
    info("Jij of u?", "Informal or formal?", tableNl=True, table=[["jij · je", "u"], ["kinderen", "mensen die oud zijn"], ["mensen die jong zijn", "mensen die je een beetje kent (de dokter, de buurvrouw van 80)"],
        ["mensen die je goed kent", "mensen die je niet kent"], ["voornaam: Hoi Kees!", "meneer / mevrouw + achternaam: Dag mevrouw Smit."]], paragraphs=[
      "Dutch has two words for 'you'. jij/je is informal; u is polite and formal.",
      "The Netherlands is quite informal: colleagues, shop staff your age and neighbors your age often say jij. When in doubt, start with u — people will tell you if jij is fine (Zeg maar jij!).",
      "With u the verb takes -t like hij: u heeft, u komt, u bent. Questions keep the t: Komt u ook?",
      "Last names with van, de, van der: in a sentence write a capital: mevrouw Van Dijk. With a first name: Lieke van Dijk."],
      examples=[("Hoe gaat het met je?", "How are you? (informal)"), ("Hoe gaat het met u?", "How are you? (formal)"), ("Zeg maar jij.", "Just call me jij.")]),
    choice("Wat zeg je: jij of u?", "Which do you use: jij or u?", [
      CH("de dokter in het ziekenhuis", ["jij", "u"], 1, None, ("Een dokter ken je een beetje: u.", "Someone you know a little: u.")),
      CH("je broer", ["jij", "u"], 0, None, ("Familie ken je goed: jij.", "Family: jij.")),
      CH("een kind van zes", ["jij", "u"], 0, None, ("Kinderen: jij.", "Children: jij.")),
      CH("een oude man op straat", ["jij", "u"], 1, None, ("Iemand die oud is en die je niet kent: u.", "Old and a stranger: u.")),
      CH("je beste vriendin", ["jij", "u"], 0, None, ("Iemand die je goed kent: jij.", "Someone you know well: jij.")),
      CH("de directeur van je school", ["jij", "u"], 1, None, ("Iemand met een belangrijke functie die je niet goed kent: u.", "Formal: u.")),
      CH("een andere cursist in de klas", ["jij", "u"], 0, None, ("In de klas zeg je meestal jij.", "In class you usually say jij."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Wat ___ jij ___ je juf: jij of u?", ["zeg … tegen", "ken … van", "ben … met"], 0, "What do you call your teacher: jij or u?", ("zeggen tegen = to call someone (jij/u).", "zeggen tegen.")),
      CH("Mijn ___ is Anouk.", ["voornaam", "achternaam", "oud"], 0, "My first name is Anouk.", ("Anouk is een voornaam.", "Anouk = first name.")),
      CH("De boom in het park is 300 jaar. Hij is heel …", ["oud", "jong", "kent"], 0, "The tree in the park is 300 years old. It's very …", ("300 jaar = oud.", "300 = old.")),
      CH("De baby is twee weken. Hij is heel …", ["jong", "oud", "achternaam"], 0, "The baby is two weeks old. He's very …", ("2 weken = jong.", "young.")),
      CH("Ik ___ mijn buurman niet goed.", ["ken", "zeg", "ben"], 0, "I don't know my neighbor well.", ("kennen = iemand kennen.", "know a person = kennen.")),
      CH("Hoe is uw …? — Van Dam.", ["achternaam", "voornaam", "jong"], 0, "What's your last name? — Van Dam.", ("Van Dam is een achternaam.", "A last name."))]),
    conj([("___ u uit Amerika?", "komen", "Komt", "Do you come from America?", "u → kom + t, ook in een vraag.", "u always takes t, also in a question."),
          ("___ jij uit Amerika?", "komen", "Kom", "Do you come from America?", "Vraag met jij: zonder t.", "jij-question: no t."),
          ("U ___ koorts.", "hebben", "heeft", "You have a fever.", "u → heeft (of hebt)", "u → heeft"),
          ("Ik ___ de buren nog niet.", "kennen", "ken", "I don't know the neighbors yet.", "ik → ken", "ik → ken"),
          ("___ u de weg?", "kennen", "Kent", "Do you know the way?", "u → kent", "u → kent")]),
    say([("Ask your doctor how they are.", "Hoe gaat het met u?"), ("Ask a friend how they are.", "Hoe gaat het met je?"),
         ("Tell someone to just call you jij.", "Zeg maar jij.")]),
  ])

# ---------------------------------------------------------------- 5.9
lessons["t5-09"] = dict(number="5.9", nl="Wat zijn uw klachten?", en="Telling the doctor your symptoms",
  goals=["Name common complaints: keelpijn, hoesten, griep, koorts", "Say how long: sinds maandag, al drie dagen", "Understand the doctor: het recept, Beterschap!"],
  sections=[
    vocab([V("de klacht · de klachten", "the complaint · the symptoms", "duh KLAHKHT · duh KLAHKH-tuh"), V("de keel", "the throat", "duh KAYL"),
           V("de spier · de spieren", "the muscle · the muscles", "duh SPEER · duh SPEE-ruh"), V("hoesten · ik hoest", "to cough · I cough", "HOOS-tuh · ik HOOST"),
           V("de griep", "the flu", "duh KHREEP"), V("het recept", "the prescription (also: recipe)", "ut ruh-SEPT"), V("sinds", "since", "SINTS"),
           V("nog", "still · yet · more", "NOKH"), V("erg", "very · bad", "ERKH"), V("natuurlijk", "of course", "nah-TEWR-luk"),
           V("waarschijnlijk", "probably", "vaahr-SKHEYN-luk"), V("Beterschap!", "Get well soon!", "BAY-tur-skhahp")]),
    text("Ravi bij de huisarts", "Ravi at the doctor's", [
      L("Goedemorgen, meneer Kumar. Wat zijn uw klachten?", "Good morning, Mr. Kumar. What are your symptoms?", "huisarts"),
      L("Ik heb pijn in mijn keel en ik hoest veel.", "My throat hurts and I cough a lot.", "Ravi"),
      L("Sinds wanneer?", "Since when?", "huisarts"), L("Sinds maandag. Ik heb ook pijn in mijn spieren.", "Since Monday. My muscles hurt too.", "Ravi"),
      L("Heeft u koorts?", "Do you have a fever?", "huisarts"), L("Ja, 38,5 graden.", "Yes, 38.5 degrees.", "Ravi"),
      L("Ik kijk even in uw keel … U heeft waarschijnlijk griep.", "Let me look in your throat … You probably have the flu.", "huisarts"),
      L("Heb ik medicijnen nodig?", "Do I need medicine?", "Ravi"),
      L("Nee. Drink veel water en blijf thuis. Na een week bent u waarschijnlijk weer beter. Heeft u nog vragen?", "No. Drink a lot of water and stay home. You'll probably be better in a week. Do you have any more questions?", "huisarts"),
      L("Nee, dank u.", "No, thank you.", "Ravi"), L("Beterschap!", "Get well soon!", "huisarts")]),
    info("Sinds maandag", "How long have you had it?", paragraphs=[
      "sinds = since: Ik ben ziek sinds maandag. Or with al: Ik hoest al drie dagen (I've been coughing for three days). Dutch uses the present tense here — not 'I have been'.",
      "38,5 graden: Dutch measures temperature in Celsius and writes a comma: 38,5 °C ≈ 101.3 °F. From about 38 °C you have koorts.",
      "het recept: with a prescription you get medicine at the pharmacy. Careful: het recept also means a cooking recipe (4.4)!",
      "Beterschap! = Get well soon! Say it to anyone who's sick.",
      "nog: Heeft u nog vragen? = Do you have any more questions? Ben je nog ziek? = Are you still sick?"],
      examples=[("Ik heb keelpijn sinds zondag.", "I've had a sore throat since Sunday."), ("Ik hoest al een week.", "I've been coughing for a week."), ("U heeft waarschijnlijk griep.", "You probably have the flu.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Ravi heeft pijn in zijn keel.", True, "Ravi's throat hurts.", "Ja, en hij hoest veel.", "Yes, and he coughs a lot."),
      TF("Ravi is ziek sinds vrijdag.", False, "Ravi has been sick since Friday.", "Nee, sinds maandag.", "No, since Monday."),
      TF("Ravi heeft geen koorts.", False, "Ravi has no fever.", "Nee, hij heeft 38,5 graden.", "He has 38.5 degrees."),
      TF("De dokter denkt: Ravi heeft griep.", True, "The doctor thinks Ravi has the flu.", "Ja, waarschijnlijk griep.", "Yes, probably flu."),
      TF("Ravi krijgt een recept.", False, "Ravi gets a prescription.", "Nee, hij heeft geen medicijnen nodig.", "No, no medicine needed."),
      TF("De dokter zegt: 'Beterschap!'", True, "The doctor says 'Get well soon!'", "Ja.", "Yes.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik heb pijn in mijn ___. Praten is moeilijk.", ["keel", "spier", "griep"], 0, "My throat hurts. Talking is hard.", ("Praten doe je met je keel.", "Talking uses your throat.")),
      CH("Na het sporten heb ik pijn in mijn …", ["spieren", "recept", "griep"], 0, "After sports my … hurt.", ("Spieren doen pijn na sport.", "Muscles hurt after sports.")),
      CH("Het is ___ koud vandaag: min tien graden!", ["erg", "sinds", "nog"], 0, "It's very cold today: minus ten degrees!", ("erg = heel.", "erg = very.")),
      CH("Mijn zus is ziek. Ik stuur haar een kaart: '…!'", ["Beterschap", "Natuurlijk", "Sinds"], 0, "My sister is sick. I send her a card: 'Get well soon!'", ("Beterschap! = get well soon.", "Get well soon.")),
      CH("De lucht is grijs. Het gaat ___ regenen.", ["waarschijnlijk", "sinds", "erg"], 0, "The sky is gray. It's probably going to rain.", ("waarschijnlijk = probably.", "probably.")),
      CH("Ik woon hier ___ 2024.", ["sinds", "nog", "erg"], 0, "I've lived here since 2024.", ("sinds = since.", "since.")),
      CH("Mag ik je pen lenen? — Ja, …!", ["natuurlijk", "beterschap", "klachten"], 0, "May I borrow your pen? — Yes, of course!", ("natuurlijk = of course.", "of course.")),
      CH("Ben je ___ ziek? — Nee, ik ben weer beter.", ["nog", "sinds", "erg"], 0, "Are you still sick? — No, I'm better again.", ("nog = still.", "still."))]),
    conj([("Wij ___ griep.", "hebben", "hebben", "We have the flu.", "wij → hebben", "wij → hebben"),
          ("Hij ___ vaak klachten.", "hebben", "heeft", "He often has complaints.", "hij → heeft", "hij → heeft"),
          ("Ik ___ een recept.", "hebben", "heb", "I have a prescription.", "ik → heb", "ik → heb"),
          ("U ___ waarschijnlijk koorts.", "hebben", "heeft", "You probably have a fever.", "u → heeft", "u → heeft"),
          ("___ je pijn in je keel?", "hebben", "Heb", "Does your throat hurt?", "Vraag met je: heb je.", "heb je?"),
          ("Ravi ___ veel.", "hoesten", "hoest", "Ravi coughs a lot.", "hij → hoest + t = hoest (geen tt)", "no tt: hoest")]),
    order([(["ik", "hoest", "al", "drie", "dagen"], "Ik hoest al drie dagen.", "I've been coughing for three days."),
           (["blijf", "vandaag", "maar", "thuis"], "Blijf vandaag maar thuis.", "Just stay home today."),
           (["heeft", "u", "ook", "pijn", "in", "uw", "spieren"], "Heeft u ook pijn in uw spieren?", "Do your muscles hurt too?")]),
    say([("Tell the doctor your throat hurts.", "Ik heb pijn in mijn keel."), ("Say you've been sick since Monday.", "Ik ben ziek sinds maandag."),
         ("Wish a sick friend well.", "Beterschap!")]),
  ])

# ---------------------------------------------------------------- 5.10
lessons["t5-10"] = dict(number="5.10", nl="Dokter – dokters", en="Plurals with -s",
  goals=["Use -s after -el, -em, -en, -er and -je: de dokters, de sleutels, de meisjes", "Choose -en or -s", "Know some odd plurals: de kinderen"],
  sections=[
    vocab([V("de sleutel · de sleutels", "the key · the keys", "duh SLEU-tul · duh SLEU-tuls"), V("het meisje · de meisjes", "the girl · the girls", "ut MEY-shuh · duh MEY-shus"),
           V("de jongen · de jongens", "the boy · the boys", "duh YONG-uh · duh YONG-uns"), V("de dokter · de dokters", "the doctor · the doctors", "duh DOK-tur · duh DOK-turs"),
           V("de bezem · de bezems", "the broom · the brooms", "duh BAY-zum · duh BAY-zums"), V("de oven · de ovens", "the oven · the ovens", "duh OH-vuh · duh OH-vuns"),
           V("het kind · de kinderen", "the child · the children", "ut KINT · duh KIN-duh-ruh")]),
    info("Meervoud met -s", "The plural with -s", paragraphs=[
      "In 5.4 and 5.6 you learned -en. Some words get -s instead.",
      "Words of two or more syllables ending in -el, -em, -en, -er: de tafel → de tafels, de bezem → de bezems, de deken → de dekens, de dokter → de dokters.",
      "Small words (verkleinwoorden) ending in -je: het doosje → de doosjes, het glaasje → de glaasjes, het huisje → de huisjes.",
      "Many words from English or French also take -s: de computer → de computers, de baby → de baby's, de auto → de auto's (an apostrophe after a, i, o, u, y).",
      "A few are just odd: het kind → de kinderen, het ei → de eieren. Learn them by heart."],
      examples=[("één tafel – drie tafels", "one table – three tables"), ("één dokter – twee dokters", "one doctor – two doctors"), ("één doosje – zes doosjes", "one little box – six little boxes")]),
    choice("-en of -s?", "-en or -s?", [
      CH("de pil…", ["-en", "-s"], 0, None, ("pillen: één lettergreep.", "One syllable: -en.")),
      CH("het lepeltje → de lepeltje…", ["-en", "-s"], 1, None, ("-je → -s: lepeltjes.", "-je: -s.")),
      CH("de druppel…", ["-en", "-s"], 1, None, ("-el → -s: druppels.", "-el: -s.")),
      CH("de bakker…", ["-en", "-s"], 1, None, ("bakkers.", "-er: -s.")),
      CH("de deken…", ["-en", "-s"], 1, None, ("-en → -s: dekens.", "-en: -s.")),
      CH("de neus…", ["-en", "-s"], 0, None, ("neuzen (s wordt z).", "-en (neuzen).")),
      CH("de kies…", ["-en", "-s"], 0, None, ("kiezen.", "-en (kiezen).")),
      CH("de schouder…", ["-en", "-s"], 1, None, ("schouders.", "-er: -s.")),
      CH("de tafel…", ["-en", "-s"], 1, None, ("tafels: -el → -s.", "-el: -s.")),
      CH("de klacht…", ["-en", "-s"], 0, None, ("klachten: één lettergreep.", "One syllable: -en.")),
      CH("de bezem…", ["-en", "-s"], 1, None, ("bezems: -em → -s.", "-em: -s.")),
      CH("de huisarts…", ["-en", "-s"], 0, None, ("huisartsen.", "-en."))]),
    choice("Schrijf het meervoud", "Write the plural", [
      CH("één doosje – acht …", ["doosjes", "doosjen", "doozen"], 0, None, ("-je → -s.", "-je → -s.")),
      CH("één spiegel – twee …", ["spiegelen", "spiegels", "spiegells"], 1, None, ("-el → -s.", "-el → -s.")),
      CH("één emmer – drie …", ["emmeren", "emmers", "emmerren"], 1, None, ("-er → -s.", "-er → -s.")),
      CH("één broertje – twee …", ["broertjes", "broertjen", "broeren"], 0, None, ("-je → -s.", "-je → -s.")),
      CH("één wortel – negen …", ["wortelen", "wortels", "wortells"], 1, None, ("wortels.", "wortels.")),
      CH("één jongen – vier …", ["jongens", "jongenen", "jongs"], 0, None, ("-en → -s: jongens.", "jongens.")),
      CH("één dochter – twee …", ["dochteren", "dochters", "dochterren"], 1, None, ("dochters.", "dochters.")),
      CH("één ei – zes …", ["eis", "eien", "eieren"], 2, None, ("Een raar woord: eieren (net als kinderen).", "Odd one: eieren."))]),
    spell([("dokters", "doctors"), ("sleutels", "keys"), ("meisjes", "girls"), ("jongens", "boys"), ("kinderen", "children")], "Schrijf het meervoud", "Write the plural"),
    say([("Say: I have two keys.", "Ik heb twee sleutels."), ("Say: The girls and the boys are at school.", "De meisjes en de jongens zijn op school."),
         ("Say how many children you see: three.", "Ik zie drie kinderen.")]),
  ])

# ---------------------------------------------------------------- 5.11
lessons["t5-11"] = dict(number="5.11", nl="Woorden met -oor, -eer of -eur", en="The sounds oor, eer and eur",
  goals=["Hear how r changes the vowel before it", "Say oor, eer and eur well", "Write words with oo, ee, eu + r"],
  sections=[
    vocab([V("hoor · ik hoor", "hear · I hear", "HOHR"), V("voor", "for · in front of", "VOHR"), V("meer", "more · lake", "MAYR"), V("de deur", "the door", "duh DEUR"),
           V("de kleur", "the color", "duh KLEUR"), V("de keer", "the time (once, twice)", "duh KAYR"), V("het oor", "the ear", "ut OHR"),
           V("de peer", "the pear", "duh PAYR")]),
    info("oo, ee en eu voor een r", "oo, ee and eu before r", paragraphs=[
      "Before an r, the vowels oo, ee and eu sound a little different: longer and more open, with no glide at the end.",
      "ee + r: meer, eerder, meneer, peer. The ee sounds close to the 'ai' in English 'air' — but shorter.",
      "oo + r: hoor, voor, oor, koorts. Close to English 'or' in 'door', with rounded lips.",
      "eu + r: deur, kleur. Round your lips as for oo, say ee: eu — then the r.",
      "The spelling doesn't change: you still write oo, ee and eu."],
      examples=[("Ik hoor het.", "I hear it."), ("Meneer, wilt u nog meer?", "Sir, would you like some more?"), ("De deur heeft een mooie kleur.", "The door has a nice color.")]),
    repeat([("oor", "ear"), ("boor", "drill"), ("koorts", "fever"), ("spoor", "track · platform"), ("peer", "pear"), ("leren", "to learn"), ("meneer", "sir"),
            ("wanneer", "when"), ("deur", "door"), ("kleur", "color"), ("geur", "smell"), ("keuren", "to inspect")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("deur", ["deur", "door"], 0), ("keer", ["keer", "kier"], 0), ("voor", ["vuur", "voor"], 1), ("peer", ["peer", "puur"], 0),
      ("kleur", ["kleur", "kleer"], 0), ("oor", ["uur", "oor"], 1)]),
    choice("oor, eer of eur?", "oor, eer or eur?", [
      CH("Ik heb k___ts: 39 graden.", ["oor", "eer", "eur"], 0, "I have a fever.", ("koorts.", "koorts.")),
      CH("De d___ is open.", ["oor", "eer", "eur"], 2, "The door is open.", ("deur.", "deur.")),
      CH("Wann___ kom je?", ["oor", "eer", "eur"], 1, "When are you coming?", ("wanneer.", "wanneer.")),
      CH("Welke kl___ heeft je fiets?", ["oor", "eer", "eur"], 2, "What color is your bike?", ("kleur.", "kleur.")),
      CH("Ik eet twee k___ per dag.", ["oor", "eer", "eur"], 1, "I eat twice a day.", ("keer.", "keer.")),
      CH("Wat is het antw___?", ["oor", "eer", "eur"], 0, "What's the answer?", ("antwoord.", "antwoord."))]),
    spell([("deur", "door"), ("kleur", "color"), ("meer", "more"), ("koorts", "fever"), ("meneer", "sir"), ("antwoord", "answer")]),
    say([("Say: When is the appointment?", "Wanneer is de afspraak?"), ("Say: Sir, the door is open.", "Meneer, de deur is open."),
         ("Say: I have a fever.", "Ik heb koorts.")]),
  ], uitspraak="klinkers")

# ---------------------------------------------------------------- 5.12
lessons["t5-12"] = dict(number="5.12", nl="Naar de apotheek", en="At the pharmacy",
  goals=["Name kinds of medicine: de pil, de zalf, de druppels", "Read how to use it: twee keer per dag één pil innemen", "Know where to buy medicine: apotheek, drogist, supermarkt"],
  sections=[
    vocab([V("de pil · de pillen", "the pill · the pills", "duh PIL · duh PIL-luh"), V("de zalf", "the ointment · the cream", "duh ZAHLF"),
           V("de druppel · de druppels", "the drop · the drops", "duh DRUHP-pul · duh DRUHP-puls"), V("het doosje", "the little box", "ut DOHS-yuh"),
           V("innemen · ik neem in", "to take (medicine) · I take", "IN-nay-muh · ik NAYM in"), V("smeren · ik smeer", "to rub (on) · to spread · I spread", "SMAY-ruh · ik SMAYR"),
           V("de huid", "the skin", "duh HOWT"), V("de drogist", "the drugstore", "duh droh-KHIST"), V("daar", "there", "DAAHR"),
           V("de keer · twee keer", "the time · twice", "duh KAYR · TVAY kayr"), V("per dag", "a day · per day", "pur DAHKH"), V("dagelijks", "daily", "DAAH-khuh-luks"),
           V("sommige", "some", "SOM-mi-khuh"), V("zonder", "without", "ZON-dur")]),
    text("Fleur bij de apotheek", "Fleur at the pharmacy", [
      L("Fleur heeft een recept van de huisarts voor haar zoon Mees. Ze gaat naar de apotheek.", "Fleur has a prescription from the doctor for her son Mees. She goes to the pharmacy."),
      L("Goedemiddag. Ik kom de medicijnen voor mijn zoon halen.", "Good afternoon. I've come to pick up the medicine for my son.", "Fleur"),
      L("Even kijken … Mees heeft druppels voor zijn oor en een zalf.", "Let me see … Mees has drops for his ear and an ointment.", "apotheker"),
      L("Hoe vaak moet hij de druppels gebruiken?", "How often should he use the drops?", "Fleur"),
      L("Drie keer per dag twee druppels in zijn oor. Het staat ook op het doosje.", "Two drops in his ear, three times a day. It's on the box too.", "apotheker"),
      L("En de zalf?", "And the ointment?", "Fleur"),
      L("Die smeert u 's avonds op zijn huid. Dagelijks, één week.", "You rub it on his skin in the evening. Daily, for one week.", "apotheker"),
      L("Ik wil ook graag paracetamol voor mezelf.", "I'd also like some paracetamol for myself.", "Fleur"),
      L("Natuurlijk. Daar heeft u geen recept voor nodig. Die kunt u ook bij de drogist kopen.", "Of course. You don't need a prescription for that. You can also buy it at the drugstore.", "apotheker")]),
    info("Waar koop je medicijnen?", "Where do you buy medicine?", paragraphs=[
      "Medicine on a prescription (het recept) you only get at the pharmacy (de apotheek). The pharmacist explains how to use it.",
      "Some medicine needs no prescription, like paracetamol: you buy it at the pharmacy, the drugstore (de drogist) — and some kinds also at the supermarket.",
      "innemen is a separable verb: Ik neem de pil in. Neem je de pillen in? In the infinitive it's one word: Je moet de pil innemen.",
      "twee keer per dag = twice a day. dagelijks = every day. Always read the box (het doosje) and the leaflet."],
      examples=[("Ik neem twee keer per dag een pil in.", "I take a pill twice a day."), ("Je smeert de zalf op je huid.", "You rub the ointment on your skin."), ("Daar is de apotheek.", "The pharmacy is over there.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Fleur haalt medicijnen voor haar dochter.", False, "Fleur picks up medicine for her daughter.", "Nee, voor haar zoon Mees.", "No, for her son Mees."),
      TF("Mees krijgt druppels voor zijn oor.", True, "Mees gets drops for his ear.", "Ja, en een zalf.", "Yes, and an ointment."),
      TF("De druppels gebruikt hij één keer per dag.", False, "He uses the drops once a day.", "Nee, drie keer per dag.", "No, three times a day."),
      TF("De zalf smeert Fleur op de huid van Mees.", True, "Fleur rubs the ointment on Mees's skin.", "Ja, 's avonds.", "Yes, in the evening."),
      TF("Voor paracetamol heb je een recept nodig.", False, "You need a prescription for paracetamol.", "Nee, dat kun je zonder recept kopen.", "No, it's sold without one.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de pillen", "the pills"], ["de zalf", "the ointment"], ["de druppels", "the drops"], ["de huid", "the skin"],
      ["de drogist", "the drugstore"], ["innemen", "to take (medicine)"], ["smeren", "to rub on"], ["dagelijks", "daily"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Mijn handen zijn droog. Ik smeer er een beetje ___ op.", ["zalf", "pil", "drogist"], 0, "My hands are dry. I rub a bit of … on them.", ("Zalf smeer je.", "Ointment is rubbed on.")),
      CH("Ik zwem ___ — elke dag.", ["dagelijks", "sommige", "daar"], 0, "I swim daily — every day.", ("dagelijks = elke dag.", "daily.")),
      CH("Waar is de bakker? — ___, naast de bank.", ["Daar", "Keer", "Sommige"], 0, "Where's the bakery? — There, next to the bank.", ("daar = there.", "there.")),
      CH("___ winkels zijn op zondag open, andere niet.", ["Sommige", "Dagelijks", "Daar"], 0, "Some shops are open on Sunday, others aren't.", ("sommige = some.", "some.")),
      CH("Ik eet drie ___ per dag.", ["keer", "huid", "doosje"], 0, "I eat three times a day.", ("drie keer = three times.", "three times.")),
      CH("Shampoo en tandpasta koop je bij de …", ["drogist", "slager", "huisarts"], 0, "You buy shampoo and toothpaste at the …", ("De drogist verkoopt ook shampoo.", "The drugstore.")),
      CH("De zon is sterk. Smeer je ___ in!", ["huid", "pil", "keer"], 0, "The sun is strong. Put cream on your skin!", ("Zonnebrand smeer je op je huid.", "Sunscreen on your skin."))]),
    conj([("Ik ___ de pil met water in.", "innemen", "neem", "I take the pill with water.", "ik neem … in", "ik neem … in"),
          ("Zij ___ de zalf op haar arm.", "smeren", "smeert", "She rubs the ointment on her arm.", "zij → smeer + t", "she → smeer + t"),
          ("Wij ___ de medicijnen bij de apotheek.", "halen", "halen", "We get the medicine at the pharmacy.", "wij → halen", "wij → halen"),
          ("___ jij de druppels?", "gebruiken", "Gebruik", "Do you use the drops?", "Vraag: gebruik jij — zonder t.", "no t.")]),
    say([("Ask where the pharmacy is.", "Waar is de apotheek?"), ("Say you're coming to pick up your medicine.", "Ik kom mijn medicijnen halen."),
         ("Ask how often you should take the pills.", "Hoe vaak moet ik de pillen innemen?")]),
  ])

# ---------------------------------------------------------------- 5.13
lessons["t5-13"] = dict(number="5.13", nl="Waarom?", en="Asking why: waarom … ? want …",
  goals=["Ask with waarom", "Answer with want + a normal sentence", "Use all question words: wie, wat, waar, hoeveel, wanneer, waarom"],
  sections=[
    vocab([V("waarom", "why", "vaah-ROM"), V("want", "because", "VAHNT"), V("wie", "who", "VEE"), V("wat", "what", "VAHT"), V("waar", "where", "VAAHR"),
           V("hoeveel", "how many · how much", "hoo-VAYL"), V("wanneer", "when", "vahn-NAYR")]),
    info("Vraagwoorden", "Question words", paragraphs=[
      "You know wie, wat, waar, hoeveel and wanneer from Thema 1 and 2. The question word comes first, then the verb: Wanneer kom je?",
      "waarom = why. Waarom ga je naar de dokter?",
      "Answer with want (because) + a normal sentence: Ik ga naar de dokter, want ik ben ziek. After want the verb stays in second place: want ik ben …",
      "Short answer is fine too: Waarom? — Ik ben ziek."],
      table=[["vraag · question", "antwoord · answer"], ["Wie is jouw huisarts?", "Dokter Visser."], ["Wat eet je vanavond?", "Pasta met groente."], ["Waar woont Mees?", "In Utrecht."],
             ["Hoeveel kinderen heb je?", "Ik heb twee kinderen."], ["Wanneer is je verjaardag?", "Op 14 juni."], ["Waarom blijf je thuis?", "Ik blijf thuis, want ik heb griep."]], tableNl=True),
    choice("Welk vraagwoord?", "Which question word?", [
      CH("___ belt er? — Mijn moeder.", ["Wie", "Wat", "Waar"], 0, "Who's calling? — My mother.", ("Een persoon: wie.", "A person: wie.")),
      CH("___ is de drogist? — In de Kerkstraat.", ["Waar", "Wanneer", "Hoeveel"], 0, "Where's the drugstore? — On Kerkstraat.", ("Een plek: waar.", "A place: waar.")),
      CH("___ drink je? — Thee met citroen.", ["Wat", "Wie", "Waarom"], 0, "What are you drinking?", ("wat.", "wat.")),
      CH("___ draag je een jas? — Het is koud.", ["Waarom", "Waar", "Wie"], 0, "Why are you wearing a coat? — It's cold.", ("Een reden: waarom.", "A reason: waarom.")),
      CH("___ broers heb je? — Drie.", ["Hoeveel", "Wanneer", "Wat"], 0, "How many brothers do you have?", ("Een getal: hoeveel.", "A number: hoeveel.")),
      CH("___ is de les? — Op dinsdag.", ["Wanneer", "Waar", "Waarom"], 0, "When is the class? — On Tuesday.", ("Een dag: wanneer.", "A day: wanneer.")),
      CH("___ kost de zalf? — Zes euro.", ["Hoeveel", "Wie", "Waar"], 0, "How much is the ointment?", ("Een prijs: hoeveel.", "A price: hoeveel.")),
      CH("___ lach je? — De film is grappig.", ["Waarom", "Wanneer", "Wat"], 0, "Why are you laughing?", ("waarom.", "waarom."))]),
    choice("Maak de zin af", "Finish the sentence", [
      CH("Ik open het raam, want …", ["het is warm.", "is het warm.", "warm het is."], 0, None, ("want + gewone volgorde: het is.", "want + normal order.")),
      CH("Ik koop een nieuwe fiets, want …", ["mijn oude fiets is kapot.", "is mijn oude fiets kapot.", "kapot mijn oude fiets is."], 0, None, ("want mijn oude fiets is …", "normal order.")),
      CH("Hij blijft thuis, want …", ["hij heeft griep.", "heeft hij griep.", "griep hij heeft."], 0, None, ("want hij heeft …", "want hij heeft …"))]),
    order([(["waarom", "ben", "je", "zo", "moe"], "Waarom ben je zo moe?", "Why are you so tired?"),
           (["ik", "ga", "slapen", "want", "ik", "ben", "moe"], "Ik ga slapen, want ik ben moe.", "I'm going to sleep, because I'm tired."),
           (["wanneer", "is", "je", "afspraak"], "Wanneer is je afspraak?", "When is your appointment?")]),
    say([("Ask a friend why they're laughing.", "Waarom lach je?"), ("Say you're staying home because you're sick.", "Ik blijf thuis, want ik ben ziek."),
         ("Ask: Who is your family doctor?", "Wie is je huisarts?")]),
  ])

# ---------------------------------------------------------------- 5.14
lessons["t5-14"] = dict(number="5.14", nl="Bij de tandarts", en="At the dentist",
  goals=["Name what the dentist talks about: de kies, het gaatje, het gebit", "Understand: Alles is in orde. Ik moet het gaatje vullen.", "Use misschien, helaas, elke and helemaal"],
  sections=[
    vocab([V("de kies · de kiezen", "the molar · the back teeth", "duh KEES · duh KEE-zuh"), V("het gaatje", "the cavity (little hole)", "ut KHAAHT-yuh"),
           V("de foto", "the X-ray · the photo", "duh FOH-toh"), V("poetsen · ik poets", "to brush (teeth) · I brush", "POOT-suh · ik POOTS"),
           V("vullen", "to fill", "VUHL-luh"), V("het gebit", "the teeth (all of them)", "ut khuh-BIT"), V("in orde", "okay · fine", "in OR-duh"),
           V("misschien", "maybe · perhaps", "mis-SKHEEN"), V("helaas", "unfortunately", "hay-LAAHS"), V("vervelend", "annoying · unpleasant", "vur-VAY-lunt"),
           V("elk · elke", "every · each", "ELK · EL-kuh"), V("helemaal", "completely · totally", "HAY-luh-maahl")]),
    text("Kees heeft kiespijn", "Kees has a toothache", [
      L("Kees heeft al twee dagen kiespijn. Hij belt tandarts Mulder en mag meteen komen.", "Kees has had a toothache for two days. He calls dentist Mulder and can come right away."),
      L("Dag meneer De Wit. Welke kies is het?", "Hello Mr. De Wit. Which molar is it?", "tandarts"),
      L("Links, onder. Ik kan helaas niet goed eten.", "Bottom left. Unfortunately I can't eat properly.", "Kees"),
      L("Even kijken … Ik zie een gaatje. Ik maak ook een foto.", "Let me see … I see a cavity. I'll take an X-ray too.", "tandarts"),
      L("Is het erg?", "Is it bad?", "Kees"),
      L("Nee hoor. De rest van uw gebit is in orde. Ik vul het gaatje vandaag.", "No, not at all. The rest of your teeth are fine. I'll fill the cavity today.", "tandarts"),
      L("Gelukkig! Misschien eet ik dan vanavond weer een appel.", "What a relief! Maybe I can eat an apple again tonight.", "Kees"),
      L("Eet vandaag liever iets zachts. En vergeet niet: poets elke ochtend en elke avond.", "Better eat something soft today. And don't forget: brush every morning and every evening.", "tandarts")]),
    info("Elk of elke?", "Grammar and tips", paragraphs=[
      "elke with de-words: elke dag, elke ochtend, elke avond. elk with het-words: elk jaar, elk kind. You'll learn de and het in 6.2.",
      "de tand = any tooth; de kies = a back tooth (molar). Kiespijn = toothache.",
      "Dutch dentists usually want a check-up (de controle) once or twice a year.",
      "helaas = unfortunately; misschien = maybe; helemaal = completely: Het is helemaal in orde (It's completely fine)."],
      examples=[("Ik poets elke dag mijn tanden.", "I brush my teeth every day."), ("Helaas heb ik een gaatje.", "Unfortunately I have a cavity."), ("Misschien kom ik morgen.", "Maybe I'll come tomorrow.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Kees heeft pijn in een kies.", True, "Kees has pain in a molar.", "Ja, links onder.", "Yes, bottom left."),
      TF("Kees moet een week wachten.", False, "Kees has to wait a week.", "Nee, hij mag meteen komen.", "No, he can come right away."),
      TF("De rest van zijn gebit is in orde.", True, "The rest of his teeth are fine.", "Ja, zegt de tandarts.", "Yes."),
      TF("De tandarts vult het gaatje morgen.", False, "The dentist fills the cavity tomorrow.", "Nee, vandaag.", "No, today."),
      TF("Kees moet vandaag een appel eten.", False, "Kees has to eat an apple today.", "Nee, liever iets zachts.", "No, something soft.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik heb last van mijn …", ["kies", "foto", "in orde"], 0, "My molar is bothering me.", ("kies.", "kies.")),
      CH("Ik ___ mijn tanden twee keer per dag.", ["poets", "vul", "misschien"], 0, "I brush my teeth twice a day.", ("poetsen = brush.", "brush.")),
      CH("Ik heb een ___ in mijn tand.", ["gaatje", "gebit", "elke"], 0, "I have a cavity in my tooth.", ("een gaatje.", "a cavity.")),
      CH("De fles is ___ leeg. Er is niets meer.", ["helemaal", "elke", "in orde"], 0, "The bottle is completely empty. There's nothing left.", ("helemaal = completely.", "completely.")),
      CH("Het regent. ___ gaan we morgen naar het strand.", ["Misschien", "Helaas", "Elke"], 0, "It's raining. Maybe we'll go to the beach tomorrow.", ("misschien = maybe.", "maybe.")),
      CH("De trein is ___ te laat.", ["helaas", "helemaal", "elke"], 0, "Unfortunately the train is late.", ("helaas = unfortunately.", "unfortunately.")),
      CH("Mijn telefoon is kapot. Wat ___!", ["vervelend", "in orde", "misschien"], 0, "My phone is broken. How annoying!", ("vervelend = annoying.", "annoying.")),
      CH("Ik sport ___ week twee keer.", ["elke", "elk", "helaas"], 0, "I exercise twice every week.", ("de week → elke week.", "de-word: elke.")),
      CH("Ik ga ___ jaar naar mijn familie in Amerika.", ["elk", "elke", "helemaal"], 0, "I visit my family in America every year.", ("het jaar → elk jaar.", "het-word: elk."))]),
    choice("Wat betekent het woord?", "What does the word mean?", [
      CH("poetsen", ["schoonmaken met een borstel", "een foto maken", "een gaatje vullen"], 0, None, ("Je poetst je tanden met een tandenborstel.", "Cleaning with a brush.")),
      CH("helaas", ["jammer genoeg", "gelukkig", "misschien"], 0, None, ("helaas = jammer genoeg.", "Unfortunately.")),
      CH("de kies", ["een tand achter in je mond", "een gaatje", "een foto van je tanden"], 0, None, ("Kiezen zitten achter in je mond.", "A back tooth."))]),
    conj([("Ik ___ elke avond mijn tanden.", "poetsen", "poets", "I brush my teeth every evening.", "ik → poets", "ik → poets"),
          ("De tandarts ___ het gaatje.", "vullen", "vult", "The dentist fills the cavity.", "hij → vul + t", "he → vul + t"),
          ("___ jij elke dag?", "poetsen", "Poets", "Do you brush every day?", "Vraag: poets jij — zonder t.", "no t.")]),
    say([("Say you have a toothache.", "Ik heb kiespijn."), ("Say you brush your teeth twice a day.", "Ik poets twee keer per dag mijn tanden."),
         ("React to bad news: how annoying!", "Wat vervelend!")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
