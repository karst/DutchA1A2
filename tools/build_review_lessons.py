"""
Review track (Herhaling) h1-01 … h1-05 — repetition of the in-person A1 course (Can't Dutch This, classes 1–5):
sounds & introducing yourself · numbers, time & present tense · future with gaan, de/het, word order ·
past simple & prepositions · present perfect.
All texts are original (invented people), written to follow the class topics — no course texts copied.
Reference only: after generating, edit public/data/lessons/h1-*.json directly.
"""
import json, os

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data", "lessons")

def V(nl, en, say=None, note=None):
    d = {"nl": nl, "en": en}
    if say: d["say"] = say
    if note: d["note"] = note
    return d

def why(nl, en): return {"nl": nl, "en": en}

def TF(q, a, en, wnl, wen): return {"q": q, "a": a, "en": en, "why": why(wnl, wen)}
def CH(q, options, a, en=None, wnl=None, wen=None):
    d = {"q": q, "options": options, "a": a}
    if en: d["en"] = en
    if wnl: d["why"] = why(wnl, wen)
    return d
def CJ(q, verb, a, en, wnl=None, wen=None):
    d = {"q": q, "verb": verb, "a": a, "en": en}
    if wnl: d["why"] = why(wnl, wen)
    return d
def OR(words, a, en, wnl=None, wen=None):
    d = {"words": words, "a": a, "en": en}
    if wnl: d["why"] = why(wnl, wen)
    return d
def LI(audio, options, a): return {"audio": audio, "options": options, "a": a}
def SAY(prompt, nl): return {"prompt": prompt, "nl": nl}

lessons = {}

# ---------------------------------------------------------------- H1
lessons["h1-01"] = {
 "id": "h1-01", "number": "H1", "nl": "Klanken en kennismaken", "en": "Sounds and introducing yourself",
 "goals": ["Know when to write one vowel or two (open and closed syllables)",
           "Hear and say ui, oe, eu, ei/ij and au/ou",
           "Introduce yourself: name, age, where you're from, work and hobbies"],
 "sections": [
  {"type": "vocab", "title": "Woorden", "en": "Words", "items": [
    V("de man", "the man", "duh MAHN"), V("de mannen", "the men", "duh MAHN-nuh"),
    V("de maan", "the moon", "duh MAAHN"), V("de manen", "the moons", "duh MAAH-nuh"),
    V("de boom", "the tree", "duh BOHM"), V("de bomen", "the trees", "duh BOH-muh"),
    V("ik loop", "I walk", "ik LOHP"), V("lopen", "to walk", "LOH-puh"),
    V("het huis", "the house", "ut HOWS", "ui: no English sound — say 'ow' with round lips"),
    V("de keuken", "the kitchen", "duh KUR-kuh"), V("de koe", "the cow", "duh KOO"), V("moe", "tired", "MOO"),
    V("het ei", "the egg", "ut EY"), V("blauw", "blue", "BLOW"), V("de vrouw", "the woman", "duh VROW"),
    V("lachen", "to laugh", "LAH-khuh", "ch = the rough 'kh' sound, like g"), V("zeggen", "to say", "ZEKH-khuh"),
  ]},
  {"type": "vocab", "title": "Over jezelf", "en": "About yourself", "items": [
    V("de leeftijd", "the age", "duh LAYF-teyt"), V("het werk", "the work, the job", "ut VERK"),
    V("de hobby", "the hobby", "duh HOB-bee"), V("koken", "to cook", "KOH-kuh"), V("lezen", "to read", "LAY-zuh"),
    V("hardlopen", "to run, to jog", "HAHRT-loh-puh"), V("fietsen", "to cycle", "FEET-suh"),
    V("Hoe heet je?", "What's your name?", "hoo HAYT yuh"), V("Hoe oud ben je?", "How old are you?", "hoo OWT ben yuh"),
    V("Waar kom je vandaan?", "Where are you from?", "vaahr KOM yuh fun-DAAHN"),
    V("Wat doe je voor werk?", "What do you do for work?", "vut DOO yuh fohr VERK"),
    V("Leuk je te ontmoeten!", "Nice to meet you!", "LURK yuh tuh ont-MOO-tuh"),
  ]},
  {"type": "info", "title": "Eén klinker of twee?", "en": "One vowel or two?",
   "paragraphs": [
     "A syllable is open when it ends in a vowel (ma-nen) and closed when it ends in a consonant (man, maan).",
     "Long sound in a closed syllable → write two vowels: maan, boom, loop.",
     "Long sound in an open syllable → one vowel is enough: ma-nen, bo-men, lo-pen.",
     "Short sound → always one vowel in a closed syllable. To keep it closed in a longer word, double the consonant: man → man-nen.",
     "The sound never changes — long stays long, short stays short, also in plurals and verbs. Only the spelling follows the sound."],
   "table": [["", "Lang · long", "Kort · short"],
             ["gesloten · closed", "maan, boom, loop", "man, bom, kip"],
             ["open · in a longer word", "ma-nen, bo-men, lo-pen", "man-nen, bom-men, kip-pen"]],
   "examples": [V("de maan — de manen", "the moon — the moons"), V("de man — de mannen", "the man — the men"),
                V("de boom — de bomen", "the tree — the trees"), V("ik loop — wij lopen", "I walk — we walk")]},
  {"type": "info", "title": "Klinkercombinaties", "en": "Vowel combinations",
   "paragraphs": ["Two vowels together can make a new sound. ei and ij sound the same, and so do au and ou — you just have to learn which word uses which."],
   "tableNl": True,
   "table": [["", "Klinkt als · sounds like", "Voorbeeld · example"],
             ["oe", "'oo' in 'choose'", "de koe, moe"],
             ["ui", "no English sound — 'ow' with round lips", "het huis"],
             ["eu", "'ur' in 'nurse', with round lips", "de keuken"],
             ["ei / ij", "'ay' in 'day', a bit wider", "het ei, het ijs"],
             ["au / ou", "'ow' in 'how'", "blauw, de vrouw"]],
   "examples": [V("het huis", "the house"), V("de keuken", "the kitchen"), V("het ei", "the egg"), V("blauw", "blue")]},
  {"type": "text", "title": "Hoi, ik ben Lotte", "en": "Hi, I'm Lotte", "lines": [
    {"nl": "Hoi! Ik ben Lotte.", "en": "Hi! I'm Lotte."},
    {"nl": "Ik ben vierendertig jaar.", "en": "I'm thirty-four."},
    {"nl": "Ik kom uit Canada, maar ik woon in Den Haag.", "en": "I'm from Canada, but I live in The Hague."},
    {"nl": "Ik werk als kok in een restaurant.", "en": "I work as a cook in a restaurant."},
    {"nl": "Mijn hobby's zijn hardlopen en lezen.", "en": "My hobbies are running and reading."},
    {"nl": "En jij? Hoe heet jij?", "en": "And you? What's your name?"}]},
  {"type": "exercise", "kind": "truefalse", "title": "Waar of niet waar?", "en": "True or not true?",
   "instruction": "About Lotte.", "items": [
    TF("Lotte komt uit Canada.", True, "Lotte is from Canada.", "Ja, ze komt uit Canada.", "Yes, she's from Canada."),
    TF("Lotte woont in Canada.", False, "Lotte lives in Canada.", "Nee, ze woont in Den Haag.", "No, she lives in The Hague."),
    TF("Lotte is vierendertig jaar.", True, "Lotte is 34.", "Ja: vier-en-dertig = 34.", "Yes: four-and-thirty = 34."),
    TF("Lotte werkt in een restaurant.", True, "Lotte works in a restaurant.", "Ja, ze werkt als kok.", "Yes, she works as a cook."),
    TF("Lotte houdt van tennis.", False, "Lotte loves tennis.", "Nee, haar hobby's zijn hardlopen en lezen.", "No, her hobbies are running and reading.")]},
  {"type": "text", "title": "Een eerste gesprek", "en": "A first conversation", "lines": [
    {"who": "Tom", "nl": "Hallo, hoe gaat het met je?", "en": "Hello, how are you?"},
    {"who": "Yara", "nl": "Het gaat goed, dankjewel. En met jou?", "en": "I'm well, thanks. And you?"},
    {"who": "Tom", "nl": "Ook goed! Hoe heet je?", "en": "Good too! What's your name?"},
    {"who": "Yara", "nl": "Ik heet Yara. Leuk je te ontmoeten!", "en": "I'm Yara. Nice to meet you!"},
    {"who": "Tom", "nl": "Waar kom je vandaan?", "en": "Where are you from?"},
    {"who": "Yara", "nl": "Ik kom uit Brazilië. Wat doe jij voor werk?", "en": "I'm from Brazil. What do you do for work?"},
    {"who": "Tom", "nl": "Ik studeer in Utrecht.", "en": "I study in Utrecht."},
    {"who": "Yara", "nl": "Leuk! Tot ziens!", "en": "Nice! See you!"}]},
  {"type": "exercise", "kind": "choice", "title": "Eén of twee?", "en": "One vowel or two?",
   "instruction": "Choose the right spelling.", "items": [
    CH("Ik ___ naar huis.", ["loop", "lop"], 0, "I walk home.", "Lange oo in een gesloten lettergreep: twee o's — loop.", "Long oo in a closed syllable: two o's."),
    CH("Wij ___ naar huis.", ["loopen", "lopen"], 1, "We walk home.", "lo-pen: open lettergreep, dus één o.", "lo-pen: open syllable, so one o is enough."),
    CH("Eén boom, twee ___.", ["bomen", "boomen", "bommen"], 0, "One tree, two trees.", "bo-men: open en lang, één o.", "bo-men: open and long, one o. Bommen are bombs!"),
    CH("Eén man, twee ___.", ["manen", "mannen"], 1, "One man, two men.", "De korte a blijft kort: man-nen, met dubbele n.", "The short a stays short: double the n. Manen are moons!"),
    CH("De ___ is wit.", ["man", "maan"], 1, "The moon is white.", "Lange aa in een gesloten lettergreep: maan.", "Long aa in a closed syllable: maan."),
    CH("Eén kip, twee ___.", ["kippen", "kipen"], 0, "One chicken, two chickens.", "Korte i: kip-pen, met dubbele p.", "Short i: double the p.")]},
  {"type": "exercise", "kind": "listen", "title": "Lang of kort?", "en": "Long or short?",
   "instruction": "Listen and choose the word you hear.", "items": [
    LI("de maan", ["de maan", "de man"], 0), LI("de mannen", ["de manen", "de mannen"], 1),
    LI("de bomen", ["de bomen", "de bommen"], 0), LI("de man", ["de maan", "de man"], 1)]},
  {"type": "exercise", "kind": "match", "title": "Vraag en antwoord", "en": "Question and answer",
   "instruction": "Tap a question, then the answer that fits.", "pairs": [
    ["Hoe heet je?", "Ik heet Yara."], ["Hoe oud ben je?", "Ik ben 28 jaar."],
    ["Waar kom je vandaan?", "Ik kom uit Brazilië."], ["Waar woon je?", "Ik woon in Utrecht."],
    ["Wat doe je voor werk?", "Ik werk als kok."], ["Wat zijn je hobby's?", "Koken en lezen."]]},
  {"type": "exercise", "kind": "order", "title": "Zinsbouw", "en": "Word order",
   "instruction": "Tap the words in the right order.", "items": [
    OR(["hoe", "oud", "ben", "je"], ["Hoe oud ben je?"], "How old are you?"),
    OR(["waar", "kom", "je", "vandaan"], ["Waar kom je vandaan?"], "Where are you from?"),
    OR(["wat", "doe", "je", "voor", "werk"], ["Wat doe je voor werk?"], "What do you do for work?"),
    OR(["mijn", "hobby's", "zijn", "koken", "en", "lezen"], ["Mijn hobby's zijn koken en lezen.", "Mijn hobby's zijn lezen en koken."], "My hobbies are cooking and reading."),
    OR(["leuk", "je", "te", "ontmoeten"], ["Leuk je te ontmoeten!"], "Nice to meet you!")]},
  {"type": "exercise", "kind": "say", "title": "Stel jezelf voor", "en": "Introduce yourself — out loud",
   "items": [SAY("Say your name.", "Ik heet Lotte."), SAY("Say how old you are (34).", "Ik ben vierendertig jaar."),
             SAY("Say where you're from.", "Ik kom uit Canada."), SAY("Say what your hobbies are.", "Mijn hobby's zijn koken en lezen."),
             SAY("Say: Nice to meet you!", "Leuk je te ontmoeten!")]},
  {"type": "exercise", "kind": "repeat", "title": "Zeg na", "en": "Repeat after me", "items": [
    V("het huis", "the house"), V("de keuken", "the kitchen"), V("de koe", "the cow"),
    V("het ei", "the egg"), V("blauw", "blue"), V("de vrouw", "the woman")]},
 ]}

# ---------------------------------------------------------------- H2
lessons["h1-02"] = {
 "id": "h1-02", "number": "H2", "nl": "Tellen, tijd en de tegenwoordige tijd", "en": "Numbers, the clock and the present tense",
 "goals": ["Count to 100: zesenveertig = six-and-forty",
           "Tell the time: kwart over, half, kwart voor",
           "Conjugate verbs in the present: ik werk, jij werkt, wij werken"],
 "sections": [
  {"type": "vocab", "title": "Getallen", "en": "Numbers", "items": [
    V("eenentwintig", "21", "EYN-en-TVIN-tukh"), V("tweeëntwintig", "22", "TVAY-en-TVIN-tukh", "ë: a new syllable starts here"),
    V("vijfendertig", "35", "VEYF-en-DER-tukh"), V("vierenveertig", "44", "VEER-en-VAYR-tukh"),
    V("zesenzestig", "66", "ZES-en-ZES-tukh"), V("achtentachtig", "88", "AKHT-en-TAKH-tukh"), V("honderd", "100", "HON-durt")]},
  {"type": "info", "title": "Tellen tot 100", "en": "Counting to 100",
   "paragraphs": ["From 21, Dutch says the units first: 46 = zes-en-veertig (six-and-forty). Written as one word.",
                  "When the first number ends in e, write ë: tweeëntwintig, drieëndertig.",
                  "Careful: vier (4) has ie, but veertig (40) has ee. And it's tachtig (80), not achtig."],
   "examples": [V("zesenveertig", "46"), V("drieëndertig", "33"), V("negenennegentig", "99")]},
  {"type": "vocab", "title": "Werkwoorden", "en": "Verbs", "items": [
    V("werken", "to work", "VER-kuh"), V("studeren", "to study", "stew-DAY-ruh"), V("wonen", "to live", "VOH-nuh"),
    V("reizen", "to travel", "REY-zuh"), V("blijven", "to stay", "BLEY-vuh"), V("leren", "to learn", "LAY-ruh"),
    V("praten", "to talk", "PRAAH-tuh"), V("eten", "to eat", "AY-tuh"), V("nemen", "to take", "NAY-muh"),
    V("geven", "to give", "KHAY-vuh"), V("zien", "to see", "ZEEN"), V("willen", "to want", "VIL-luh"),
    V("kunnen", "can, to be able to", "KUHN-nuh"), V("moeten", "must, to have to", "MOO-tuh"), V("mogen", "may, to be allowed to", "MOH-khuh")]},
  {"type": "vocab", "title": "Wanneer en waar?", "en": "When and where?", "items": [
    V("vandaag", "today", "fun-DAAHKH"), V("nu", "now", "NEW"), V("morgen", "tomorrow", "MOR-khuh"),
    V("vanavond", "tonight", "fun-AAH-vont"), V("samen", "together", "SAAH-muh"), V("de winkel", "the shop", "duh VIN-kul"),
    V("de collega", "the colleague", "duh kol-LAY-khaah"), V("de universiteit", "the university", "duh ew-nee-ver-see-TEYT")]},
  {"type": "info", "title": "Hoe laat is het?", "en": "What time is it?",
   "paragraphs": ["Whole hours: 08:00 = acht uur.",
                  "Quarter past and quarter to: 08:15 = kwart over acht, 08:45 = kwart voor negen.",
                  "Half points to the NEXT hour: 08:30 = half negen — 'half to nine'.",
                  "Minutes: 12:10 = tien over twaalf, 12:50 = tien voor één."],
   "examples": [V("Hoe laat is het?", "What time is it?"), V("Het is half negen.", "It's half past eight."),
                V("Het is kwart voor negen.", "It's quarter to nine.")]},
  {"type": "info", "title": "De tegenwoordige tijd", "en": "The present tense",
   "paragraphs": ["Find the stem: the infinitive minus -en. werken → werk.",
                  "ik = stem · jij, u, hij, zij, het = stem + t · wij, jullie, zij (they) = the infinitive.",
                  "Keep the sound the same: studeren → ik studeer (long ee, so two e's). hebben → ik heb (no double letter at the end).",
                  "A stem never ends in z or v: reizen → ik reis, blijven → ik blijf.",
                  "Questions start with the verb. With jij/je the t falls off: jij werkt → werk jij? The same when the sentence starts with something else: Vandaag werk jij."],
   "tableNl": True,
   "table": [["", "werken", "studeren", "reizen"],
             ["ik", "werk", "studeer", "reis"],
             ["jij / u", "werkt", "studeert", "reist"],
             ["hij / zij / het", "werkt", "studeert", "reist"],
             ["wij / jullie / zij", "werken", "studeren", "reizen"]],
   "examples": [V("Ik werk vandaag.", "I'm working today."), V("Werk jij vandaag?", "Are you working today?"),
                V("Vandaag werk ik.", "Today I'm working."), V("Zij studeert in Utrecht.", "She studies in Utrecht.")]},
  {"type": "info", "title": "Onregelmatig", "en": "Irregular verbs to learn by heart",
   "paragraphs": ["These verbs don't follow the rule. You use them all the time, so learn them by heart."],
   "tableNl": True,
   "table": [["", "zijn", "hebben", "gaan", "kunnen"],
             ["ik", "ben", "heb", "ga", "kan"],
             ["jij / u", "bent", "hebt (u heeft)", "gaat", "kunt / kan"],
             ["hij / zij / het", "is", "heeft", "gaat", "kan"],
             ["wij / jullie / zij", "zijn", "hebben", "gaan", "kunnen"]],
   "examples": [V("Zij heeft een fiets.", "She has a bike."), V("Wij zijn moe.", "We are tired.")]},
  {"type": "text", "title": "De dag van Sam", "en": "Sam's day", "lines": [
    {"nl": "Sam woont in Rotterdam.", "en": "Sam lives in Rotterdam."},
    {"nl": "Hij werkt in een winkel.", "en": "He works in a shop."},
    {"nl": "Vandaag werkt hij van negen tot vijf.", "en": "Today he works from nine to five."},
    {"nl": "Om half één eet hij samen met een collega.", "en": "At half past twelve he eats with a colleague."},
    {"nl": "Zijn vriendin Noor studeert aan de universiteit.", "en": "His girlfriend Noor studies at the university."},
    {"nl": "Vanavond koken ze samen.", "en": "Tonight they cook together."},
    {"nl": "Morgen reist Noor naar Gent.", "en": "Tomorrow Noor travels to Ghent."}]},
  {"type": "exercise", "kind": "conjugate", "title": "Vervoegen", "en": "Conjugate",
   "instruction": "Type the right form of the verb.", "items": [
    CJ("Ik ___ in Rotterdam.", "wonen", ["woon"], "I live in Rotterdam.", "ik = stam. Lange oo, dus twee o's: woon.", "ik = stem. Long oo, so two o's."),
    CJ("Jij ___ vandaag.", "werken", ["werkt"], "You work today.", "jij = stam + t: werkt.", "jij = stem + t."),
    CJ("Zij ___ aan de universiteit.", "studeren", ["studeert"], "She studies at the university.", "zij (één persoon) = stam + t: studeer + t.", "zij (she) = stem + t."),
    CJ("Wij ___ samen.", "eten", ["eten"], "We eat together.", "wij = de infinitief: eten.", "wij = the infinitive."),
    CJ("Hij ___ naar Gent.", "reizen", ["reist"], "He travels to Ghent.", "De stam van reizen is reis (geen z aan het eind). Hij: reis + t.", "The stem of reizen is reis — no z at the end. Then + t."),
    CJ("Ik ___ vanavond thuis.", "blijven", ["blijf"], "I'm staying home tonight.", "De stam is blijf: een v wordt een f aan het eind.", "The stem is blijf: v becomes f at the end."),
    CJ("___ jij morgen?", "werken", ["Werk"], "Are you working tomorrow?", "Een vraag begint met het werkwoord. Bij jij valt de t weg: werk jij?", "A question starts with the verb. With jij the t falls off."),
    CJ("Morgen ___ ik naar Amsterdam.", "gaan", ["ga"], "Tomorrow I'm going to Amsterdam.", "gaan is onregelmatig: ik ga.", "gaan is irregular: ik ga."),
    CJ("Jullie ___ een kind.", "hebben", ["hebben"], "You (all) have a child.", "jullie = de infinitief: hebben.", "jullie = the infinitive."),
    CJ("Zij ___ moe.", "zijn", ["is"], "She is tired.", "zij (één persoon): is.", "zij (she) is."),
    CJ("Hij ___ een fiets.", "hebben", ["heeft"], "He has a bike.", "Onregelmatig: hij heeft.", "Irregular: hij heeft.")]},
  {"type": "exercise", "kind": "order", "title": "Zinsbouw", "en": "Word order",
   "instruction": "Tap the words in the right order.", "items": [
    OR(["werk", "jij", "vandaag"], ["Werk jij vandaag?"], "Are you working today?", "Een vraag: eerst het werkwoord, dan jij — zonder t.", "A question: the verb first, then jij — without the t."),
    OR(["vandaag", "werk", "ik"], ["Vandaag werk ik.", "Ik werk vandaag."], "Today I'm working.", "Begin je met vandaag? Dan eerst het werkwoord en dan ik.", "Start with vandaag? Then the verb comes before ik."),
    OR(["waar", "woon", "je", "nu"], ["Waar woon je nu?"], "Where do you live now?"),
    OR(["morgen", "reist", "Noor", "naar", "Gent"], ["Morgen reist Noor naar Gent.", "Noor reist morgen naar Gent."], "Tomorrow Noor travels to Ghent."),
    OR(["studeert", "zij", "in", "Utrecht"], ["Studeert zij in Utrecht?"], "Does she study in Utrecht?", "Een vraag zonder vraagwoord begint met het werkwoord.", "A yes/no question starts with the verb."),
    OR(["vanavond", "koken", "we", "samen"], ["Vanavond koken we samen.", "We koken vanavond samen."], "Tonight we cook together.")]},
  {"type": "exercise", "kind": "choice", "title": "Hoe laat is het?", "en": "What time is it?", "items": [
    CH("Het is 08:30.", ["half acht", "half negen", "acht uur dertig"], 1, None, "Half wijst naar het volgende uur: half negen.", "Half points to the next hour: 'half to nine'."),
    CH("Het is 09:15.", ["kwart over negen", "kwart voor negen", "kwart over tien"], 0, None, "Een kwartier na negen: kwart over negen.", "Fifteen minutes after nine."),
    CH("Het is 07:45.", ["kwart voor zeven", "kwart over zeven", "kwart voor acht"], 2, None, "Nog een kwartier tot acht uur: kwart voor acht.", "Fifteen minutes before eight."),
    CH("Het is 12:10.", ["tien over twaalf", "tien voor twaalf", "tien over één"], 0, None, "Tien minuten na twaalf: tien over twaalf.", "Ten minutes after twelve."),
    CH("Het is 13:30.", ["half één", "half twee", "half drie"], 1, None, "13:30 is 1:30 PM: half twee.", "1:30 PM: 'half to two'."),
    CH("Het is 16:50.", ["tien voor vier", "tien over vijf", "tien voor vijf"], 2, None, "Nog tien minuten tot vijf uur (5 PM): tien voor vijf.", "Ten minutes before five (PM).")]},
  {"type": "exercise", "kind": "listen", "title": "Welk getal hoor je?", "en": "Which number do you hear?", "items": [
    LI("vierendertig", ["34", "43"], 0), LI("drieënveertig", ["34", "43"], 1),
    LI("zesenzeventig", ["67", "76"], 1), LI("achtentachtig", ["88", "38"], 0)]},
  {"type": "exercise", "kind": "match", "title": "Zoek bij elkaar", "en": "Find the pairs",
   "instruction": "Tap a Dutch verb, then its English meaning.", "pairs": [
    ["werken", "to work"], ["reizen", "to travel"], ["blijven", "to stay"], ["praten", "to talk"],
    ["nemen", "to take"], ["geven", "to give"], ["zien", "to see"], ["leren", "to learn"]]},
  {"type": "exercise", "kind": "say", "title": "Praat zelf", "en": "Your turn — say it out loud", "items": [
    SAY("Say: I'm working today.", "Ik werk vandaag."), SAY("Ask a friend: Are you working tomorrow?", "Werk jij morgen?"),
    SAY("Say: It's half past seven (7:30).", "Het is half acht."), SAY("Say: We live together.", "Wij wonen samen.")]},
 ]}

# ---------------------------------------------------------------- H3
lessons["h1-03"] = {
 "id": "h1-03", "number": "H3", "nl": "Ik ga … · de of het?", "en": "The future with gaan, de/het and word order",
 "goals": ["Talk about plans: ik ga + infinitive (ik ga zwemmen)",
           "Choose de or het with a few handy rules",
           "Build sentences: left – middle – right"],
 "sections": [
  {"type": "vocab", "title": "Plannen", "en": "Plans", "items": [
    V("het weekend", "the weekend", "ut VEEK-ent"), V("zaterdag", "Saturday", "ZAAH-tur-dahkh"), V("zondag", "Sunday", "ZON-dahkh"),
    V("overmorgen", "the day after tomorrow", "OH-vur-mor-khuh"), V("volgend jaar", "next year", "VOL-khunt YAAHR"),
    V("de zomer", "the summer", "duh ZOH-mur"), V("de zee", "the sea", "duh ZAY"), V("zwemmen", "to swim", "ZVEM-muh"),
    V("slapen", "to sleep", "SLAAH-puh"), V("rusten", "to rest", "RUHS-tuh"), V("bezoeken", "to visit", "buh-ZOO-kuh"),
    V("de vriend", "the friend", "duh VREENT"), V("het restaurant", "the restaurant", "ut res-toh-RAHNT"), V("het park", "the park", "ut PAHRK")]},
  {"type": "info", "title": "De toekomst met gaan", "en": "The future with gaan",
   "paragraphs": ["To say what you're going to do: subject + gaan + infinitive.",
                  "Only gaan changes. The infinitive goes to the very end of the sentence."],
   "tableNl": True,
   "table": [["", "gaan", "+ infinitief"], ["ik", "ga", "zwemmen"], ["jij / u", "gaat", "werken"],
             ["hij / zij / het", "gaat", "slapen"], ["wij / jullie / zij", "gaan", "eten"]],
   "examples": [V("Ik ga zwemmen.", "I'm going to swim."), V("Wij gaan zaterdag in een restaurant eten.", "On Saturday we're going to eat in a restaurant."),
                V("Wat ga je morgen doen?", "What are you going to do tomorrow?"), V("Ga jij in het weekend werken?", "Are you going to work at the weekend?")]},
  {"type": "info", "title": "Links – midden – rechts", "en": "Left – middle – right",
   "paragraphs": ["Left: the subject + the verb that changes (ik ga).",
                  "Middle: the rest — first when, then where (morgen · in het park).",
                  "Right: the other verbs (lopen).",
                  "Start with the time? Then the verb and subject swap places: Morgen ga ik in het park lopen."],
   "table": [["Links · left", "Midden · middle", "Rechts · right"],
             ["Ik ga", "morgen in het park", "lopen."],
             ["Wij gaan", "in de zomer in de zee", "zwemmen."],
             ["Morgen ga ik", "in het park", "lopen."]],
   "examples": [V("Ik ga morgen in het park lopen.", "Tomorrow I'm going to walk in the park."),
                V("Morgen ga ik in het park lopen.", "Tomorrow I'm going to walk in the park.")]},
  {"type": "vocab", "title": "De of het?", "en": "De or het?", "items": [
    V("het meisje", "the girl", "ut MEY-shuh"), V("het bloempje", "the little flower", "ut BLOOM-pyuh"),
    V("het Nederlands", "Dutch (the language)", "ut NAY-dur-lahnts"), V("de appel", "the apple", "duh AHP-pul"),
    V("de banaan", "the banana", "duh baah-NAAHN"), V("de ober", "the waiter", "duh OH-bur"),
    V("de brandweerman", "the firefighter", "duh BRAHNT-vayr-mahn"), V("de kinderen", "the children", "duh KIN-dur-uh")]},
  {"type": "info", "title": "De of het?", "en": "De or het?",
   "paragraphs": ["There's no rule for every word, but these help:",
                  "Het: small words ending in -je, -tje or -pje (het meisje, het bloempje) and languages (het Nederlands, het Engels).",
                  "De: all plurals (de kinderen), fruit, vegetables and trees (de appel, de banaan), and most words for people (de ober, de vriend).",
                  "Een (a, an) is the same for de- and het-words.",
                  "About two out of three words are de-words: if you have to guess, guess de."],
   "examples": [V("het meisje — de meisjes", "the girl — the girls"), V("het Engels", "English (the language)")]},
  {"type": "text", "title": "Wat ga je doen?", "en": "What are you going to do?", "lines": [
    {"who": "Daan", "nl": "Hoi Mila, hoe gaat het?", "en": "Hi Mila, how are you?"},
    {"who": "Mila", "nl": "Goed, dankjewel! En met jou?", "en": "Good, thanks! And you?"},
    {"who": "Daan", "nl": "Ook goed. Wat ga je in het weekend doen?", "en": "Good too. What are you going to do at the weekend?"},
    {"who": "Mila", "nl": "Zaterdag ga ik mijn oma bezoeken.", "en": "On Saturday I'm going to visit my grandma."},
    {"who": "Daan", "nl": "Leuk! En zondag?", "en": "Nice! And on Sunday?"},
    {"who": "Mila", "nl": "Zondag ga ik rusten en lezen.", "en": "On Sunday I'm going to rest and read."},
    {"who": "Daan", "nl": "Ik ga zondag in het park lopen. Ga je mee?", "en": "I'm going to walk in the park on Sunday. Do you want to come?"},
    {"who": "Mila", "nl": "Ja, leuk! Hoe laat?", "en": "Yes, nice! What time?"},
    {"who": "Daan", "nl": "Om tien uur.", "en": "At ten o'clock."}]},
  {"type": "exercise", "kind": "truefalse", "title": "Waar of niet waar?", "en": "True or not true?", "items": [
    TF("Mila gaat zaterdag naar haar oma.", True, "Mila is going to her grandma on Saturday.", "Ja: zaterdag gaat ze haar oma bezoeken.", "Yes: on Saturday she's going to visit her grandma."),
    TF("Mila gaat zondag werken.", False, "Mila is going to work on Sunday.", "Nee, ze gaat rusten en lezen.", "No, she's going to rest and read."),
    TF("Daan gaat zondag in het park lopen.", True, "Daan is going to walk in the park on Sunday.", "Ja, en Mila gaat mee.", "Yes, and Mila is coming along."),
    TF("Ze gaan om negen uur lopen.", False, "They're going for a walk at nine.", "Nee, om tien uur.", "No, at ten o'clock.")]},
  {"type": "exercise", "kind": "choice", "title": "De of het?", "en": "De or het?", "items": [
    CH("___ meisje", ["de", "het"], 1, "the girl", "Het woord eindigt op -je: het meisje.", "It ends in -je: het."),
    CH("___ banaan", ["de", "het"], 0, "the banana", "Fruit: de banaan.", "Fruit: de."),
    CH("___ Nederlands", ["de", "het"], 1, "Dutch (the language)", "Een taal: het Nederlands.", "A language: het."),
    CH("___ kinderen", ["de", "het"], 0, "the children", "Meervoud is altijd de.", "Plurals are always de."),
    CH("___ ober", ["de", "het"], 0, "the waiter", "De meeste woorden voor personen: de.", "Most words for people: de."),
    CH("___ bloempje", ["de", "het"], 1, "the little flower", "Het eindigt op -pje: het bloempje.", "It ends in -pje: het."),
    CH("___ appels", ["de", "het"], 0, "the apples", "Meervoud: de appels.", "Plural: de."),
    CH("___ Engels", ["de", "het"], 1, "English (the language)", "Een taal: het Engels.", "A language: het.")]},
  {"type": "exercise", "kind": "conjugate", "title": "Wat ga je doen?", "en": "Conjugate gaan",
   "instruction": "Type the missing word.", "items": [
    CJ("Ik ___ morgen zwemmen.", "gaan", ["ga"], "I'm going to swim tomorrow.", "ik ga", "ik ga"),
    CJ("Jij ___ in het weekend werken.", "gaan", ["gaat"], "You're going to work at the weekend.", "jij gaat", "jij gaat"),
    CJ("Wij ___ zaterdag in een restaurant eten.", "gaan", ["gaan"], "We're going to eat in a restaurant on Saturday.", "wij gaan", "wij gaan"),
    CJ("___ jij morgen werken?", "gaan", ["Ga"], "Are you going to work tomorrow?", "Een vraag: ga jij — de t valt weg.", "A question: ga jij — the t falls off."),
    CJ("Hij gaat vanavond ___.", "slapen", ["slapen"], "He's going to sleep tonight.", "Het tweede werkwoord blijft de infinitief: slapen.", "The second verb stays the infinitive."),
    CJ("Zij gaat haar oma ___.", "bezoeken", ["bezoeken"], "She's going to visit her grandma.", "Na gaan: de infinitief, aan het eind.", "After gaan: the infinitive, at the end."),
    CJ("Morgen ___ wij naar het park.", "gaan", ["gaan"], "Tomorrow we're going to the park.", "wij gaan — na morgen eerst het werkwoord.", "wij gaan — after morgen the verb comes first."),
    CJ("Mila en Daan ___ zondag lopen.", "gaan", ["gaan"], "Mila and Daan are going for a walk on Sunday.", "Mila en Daan = zij (meer personen): gaan.", "Mila and Daan = they: gaan.")]},
  {"type": "exercise", "kind": "order", "title": "Links – midden – rechts", "en": "Word order",
   "instruction": "Tap the words in the right order.", "items": [
    OR(["ik", "ga", "morgen", "zwemmen"], ["Ik ga morgen zwemmen.", "Morgen ga ik zwemmen."], "I'm going to swim tomorrow.", "Het tweede werkwoord (zwemmen) staat aan het eind.", "The second verb goes to the end."),
    OR(["wat", "ga", "je", "morgen", "doen"], ["Wat ga je morgen doen?"], "What are you going to do tomorrow?"),
    OR(["zaterdag", "gaan", "we", "in", "een", "restaurant", "eten"], ["Zaterdag gaan we in een restaurant eten.", "We gaan zaterdag in een restaurant eten."], "On Saturday we're going to eat in a restaurant."),
    OR(["hij", "gaat", "volgend", "jaar", "in", "Londen", "studeren"], ["Hij gaat volgend jaar in Londen studeren.", "Volgend jaar gaat hij in Londen studeren."], "He's going to study in London next year.", "Eerst wanneer (volgend jaar), dan waar (in Londen), en studeren aan het eind.", "First when, then where, and the infinitive at the end."),
    OR(["in", "de", "zomer", "ga", "ik", "in", "de", "zee", "zwemmen"], ["In de zomer ga ik in de zee zwemmen.", "Ik ga in de zomer in de zee zwemmen."], "In summer I'm going to swim in the sea."),
    OR(["ga", "je", "mee", "naar", "het", "park"], ["Ga je mee naar het park?"], "Are you coming along to the park?")]},
  {"type": "exercise", "kind": "listen", "title": "Nu of straks?", "en": "Now or later?",
   "instruction": "Listen. Is it happening now, or is it a plan?", "items": [
    LI("Ik ga zwemmen.", ["I swim.", "I'm going to swim."], 1), LI("Wij gaan eten.", ["We're going to eat.", "We eat."], 0),
    LI("Hij gaat slapen.", ["He sleeps.", "He's going to sleep."], 1), LI("Ik zwem.", ["I swim.", "I'm going to swim."], 0)]},
  {"type": "exercise", "kind": "say", "title": "Praat zelf", "en": "Your turn — say it out loud", "items": [
    SAY("Say that you're going to work tomorrow.", "Ik ga morgen werken."),
    SAY("Ask a friend what they're going to do at the weekend.", "Wat ga je in het weekend doen?"),
    SAY("Say: On Saturday I'm going to visit a friend.", "Zaterdag ga ik een vriend bezoeken."),
    SAY("Say: I'm going to rest.", "Ik ga rusten.")]},
 ]}

# ---------------------------------------------------------------- H4
lessons["h1-04"] = {
 "id": "h1-04", "number": "H4", "nl": "Gisteren werkte ik", "en": "The past simple and prepositions",
 "goals": ["Make the past simple of regular verbs: werkte, studeerde",
           "Use soft sexy ketchup to choose -te or -de",
           "Know the most important irregular past forms and prepositions"],
 "sections": [
  {"type": "vocab", "title": "Toen", "en": "Back then", "items": [
    V("gisteren", "yesterday", "KHIS-tur-uh"), V("vorige week", "last week", "VOH-ri-khuh VAYK"), V("vorig jaar", "last year", "VOH-rukh YAAHR"),
    V("het feestje", "the party", "ut FAYS-yuh"), V("dansen", "to dance", "DAHN-suh"), V("wachten", "to wait", "VAHKH-tuh"),
    V("de brug", "the bridge", "duh BRUHKH"), V("het station", "the station", "ut stah-SHON"), V("de trein", "the train", "duh TREYEN"),
    V("tijdens", "during", "TEY-duns"), V("na", "after", "NAAH"), V("daarna", "after that, then", "DAAHR-naah")]},
  {"type": "info", "title": "Regelmatig: -te of -de?", "en": "Regular verbs: -te or -de?",
   "paragraphs": ["Take the stem: werken → werk.",
                  "Does the stem end in a letter from soft sexy ketchup (s, f, t, x, k, ch, p)? Add -te (one person) or -ten (more people). Otherwise add -de or -den.",
                  "werk ends in k → ik werkte, wij werkten. studeer ends in r → ik studeerde, wij studeerden.",
                  "Look at the infinitive for z and v: reizen and leven take -de, even though the stem ends in s or f → reisde, leefde.",
                  "In the past, ik, jij and hij all have the same form — no extra t."],
   "tableNl": True,
   "table": [["", "werken", "studeren", "fietsen", "reizen"],
             ["ik / jij / hij / zij", "werkte", "studeerde", "fietste", "reisde"],
             ["wij / jullie / zij", "werkten", "studeerden", "fietsten", "reisden"]],
   "examples": [V("Ik werkte gisteren.", "I worked yesterday."), V("Wij fietsten naar huis.", "We cycled home."),
                V("Zij studeerde in Gent.", "She studied in Ghent.")]},
  {"type": "info", "title": "Onregelmatig", "en": "Irregular — learn by heart",
   "paragraphs": ["Some verbs change their vowel in the past. These are the ones you'll need most:"],
   "tableNl": True,
   "table": [["", "ik / jij / hij", "wij / jullie / zij"],
             ["zijn", "was", "waren"], ["hebben", "had", "hadden"], ["gaan", "ging", "gingen"],
             ["eten", "at", "aten"], ["zien", "zag", "zagen"], ["kunnen", "kon", "konden"],
             ["willen", "wilde", "wilden"], ["moeten", "moest", "moesten"], ["slapen", "sliep", "sliepen"], ["geven", "gaf", "gaven"]],
   "examples": [V("Ik was moe.", "I was tired."), V("Wij aten samen.", "We ate together."), V("Hij ging naar het station.", "He went to the station.")]},
  {"type": "vocab", "title": "Voorzetsels", "en": "Prepositions", "items": [
    V("in", "in", "IN"), V("op", "on", "OP"), V("onder", "under", "ON-dur"), V("boven", "above", "BOH-vuh"),
    V("achter", "behind", "AHKH-tur"), V("voor", "in front of, before", "VOHR"), V("naast", "next to", "NAAHST"),
    V("tussen", "between", "TUHS-suh"), V("houden van", "to love", "HOW-duh fahn"), V("kijken naar", "to look at", "KEY-kuh naahr"),
    V("luisteren naar", "to listen to", "LOWS-tur-uh naahr"), V("wachten op", "to wait for", "VAHKH-tuh op"), V("denken aan", "to think of", "DENG-kuh aahn")]},
  {"type": "info", "title": "Voorzetsels", "en": "Prepositions",
   "paragraphs": ["Where: in, op (on), onder (under), boven (above), achter (behind), voor (in front of), naast (next to), tussen (between).",
                  "Time: op for days, om for clock times — op maandag om vijf uur.",
                  "Some verbs come with their own preposition. Learn them as one: houden van, kijken naar, luisteren naar, wachten op, denken aan."],
   "examples": [V("De kat zit onder de tafel.", "The cat is under the table."), V("Op maandag om vijf uur.", "On Monday at five o'clock."),
                V("Ik wacht op de trein.", "I'm waiting for the train."), V("Ik denk aan jou.", "I'm thinking of you.")]},
  {"type": "text", "title": "Het feestje", "en": "The party", "lines": [
    {"nl": "Gisteren was het feestje van Iris.", "en": "Yesterday was Iris's party."},
    {"nl": "Ik fietste na mijn werk naar haar huis.", "en": "After work I cycled to her house."},
    {"nl": "Eerst aten we pizza in de tuin.", "en": "First we ate pizza in the garden."},
    {"nl": "Daarna dansten we tot twaalf uur.", "en": "Then we danced until twelve."},
    {"nl": "Mijn vriend Ravi wachtte op de laatste trein.", "en": "My friend Ravi waited for the last train."},
    {"nl": "Ik was heel moe, maar het was een leuk feestje.", "en": "I was very tired, but it was a fun party."}]},
  {"type": "exercise", "kind": "truefalse", "title": "Waar of niet waar?", "en": "True or not true?", "items": [
    TF("Het feestje was gisteren.", True, "The party was yesterday.", "Ja: gisteren was het feestje van Iris.", "Yes: Iris's party was yesterday."),
    TF("Ik ging met de trein naar Iris.", False, "I went to Iris by train.", "Nee, ik fietste naar haar huis.", "No, I cycled to her house."),
    TF("We aten pizza.", True, "We ate pizza.", "Ja, in de tuin.", "Yes, in the garden."),
    TF("Ravi wachtte op de bus.", False, "Ravi waited for the bus.", "Nee, hij wachtte op de trein.", "No, he waited for the train.")]},
  {"type": "exercise", "kind": "choice", "title": "-te of -de?", "en": "-te or -de?",
   "instruction": "Soft sexy ketchup: s, f, t, x, k, ch, p → -te. Otherwise → -de.", "items": [
    CH("werken → ik ___", ["werkte", "werkde"], 0, None, "werk eindigt op k: -te.", "werk ends in k: -te."),
    CH("studeren → ik ___", ["studeerte", "studeerde"], 1, None, "studeer eindigt op r — die zit niet in soft sexy ketchup: -de.", "studeer ends in r — not in soft sexy ketchup: -de."),
    CH("dansen → wij ___", ["dansten", "dansden"], 0, None, "dans eindigt op s: -ten.", "dans ends in s: -ten."),
    CH("wonen → hij ___", ["woonte", "woonde"], 1, None, "woon eindigt op n: -de.", "woon ends in n: -de."),
    CH("fietsen → jij ___", ["fietste", "fietsde"], 0, None, "fiets eindigt op t: -te.", "fiets ends in t: -te."),
    CH("reizen → zij ___", ["reiste", "reisde"], 1, "she travelled", "Kijk naar reizen: een z → -de.", "Look at the infinitive: reizen has a z, so -de."),
    CH("koken → wij ___", ["kookten", "kookden"], 0, None, "kook eindigt op k: -ten.", "kook ends in k: -ten."),
    CH("leren → ik ___", ["leerde", "leerte"], 0, None, "leer eindigt op r: -de.", "leer ends in r: -de.")]},
  {"type": "exercise", "kind": "conjugate", "title": "Gisteren …", "en": "Yesterday … (past simple)",
   "instruction": "Type the verb in the past simple.", "items": [
    CJ("Gisteren ___ ik tot zes uur.", "werken", ["werkte"], "Yesterday I worked until six.", "werk + te: werkte.", "werk + te."),
    CJ("Vorig jaar ___ zij in Gent.", "studeren", ["studeerde"], "Last year she studied in Ghent.", "studeer + de: studeerde.", "studeer + de."),
    CJ("Wij ___ naar het station.", "fietsen", ["fietsten"], "We cycled to the station.", "Wij: fiets + ten.", "wij: fiets + ten."),
    CJ("Ik ___ heel moe.", "zijn", ["was"], "I was very tired.", "Onregelmatig: ik was.", "Irregular: ik was."),
    CJ("Jullie ___ een leuk feestje.", "hebben", ["hadden"], "You had a fun party.", "Onregelmatig: jullie hadden.", "Irregular: jullie hadden."),
    CJ("Hij ___ naar huis.", "gaan", ["ging"], "He went home.", "Onregelmatig: hij ging.", "Irregular: hij ging."),
    CJ("Wij ___ pizza in de tuin.", "eten", ["aten"], "We ate pizza in the garden.", "Onregelmatig: wij aten.", "Irregular: wij aten."),
    CJ("Ravi ___ op de trein.", "wachten", ["wachtte"], "Ravi waited for the train.", "wacht eindigt op t: wacht + te = wachtte, met twee t's.", "wacht ends in t: wacht + te = wachtte, with two t's."),
    CJ("Gisteren ___ ik een film.", "zien", ["zag"], "Yesterday I saw a film.", "Onregelmatig: ik zag.", "Irregular: ik zag.")]},
  {"type": "exercise", "kind": "choice", "title": "Welk voorzetsel?", "en": "Which preposition?", "items": [
    CH("Wij hebben les ___ maandag.", ["op", "om", "in"], 0, "We have class on Monday.", "Dagen: op maandag.", "Days: op."),
    CH("De les begint ___ zeven uur.", ["op", "om", "in"], 1, "The class starts at seven.", "Een tijd op de klok: om.", "A clock time: om."),
    CH("Ik wacht ___ de bus.", ["op", "aan", "naar"], 0, "I'm waiting for the bus.", "wachten op", "wachten op = to wait for"),
    CH("Zij kijkt ___ de film.", ["naar", "op", "van"], 0, "She's watching the film.", "kijken naar", "kijken naar = to look at, to watch"),
    CH("Ik hou ___ koken.", ["van", "aan", "op"], 0, "I love cooking.", "houden van", "houden van = to love"),
    CH("Hij denkt ___ zijn moeder.", ["aan", "van", "naar"], 0, "He's thinking of his mother.", "denken aan", "denken aan = to think of")]},
  {"type": "exercise", "kind": "order", "title": "Zinsbouw", "en": "Word order",
   "instruction": "Tap the words in the right order.", "items": [
    OR(["gisteren", "werkte", "ik", "tot", "zes", "uur"], ["Gisteren werkte ik tot zes uur.", "Ik werkte gisteren tot zes uur."], "Yesterday I worked until six."),
    OR(["wij", "aten", "pizza", "in", "de", "tuin"], ["Wij aten pizza in de tuin.", "In de tuin aten wij pizza."], "We ate pizza in the garden."),
    OR(["waar", "studeerde", "je"], ["Waar studeerde je?"], "Where did you study?"),
    OR(["op", "maandag", "fietste", "zij", "naar", "school"], ["Op maandag fietste zij naar school.", "Zij fietste op maandag naar school."], "On Monday she cycled to school."),
    OR(["hij", "wachtte", "op", "de", "trein"], ["Hij wachtte op de trein."], "He waited for the train.")]},
  {"type": "exercise", "kind": "listen", "title": "Nu of vroeger?", "en": "Now or in the past?", "items": [
    LI("Ik werk in Utrecht.", ["nu · now", "vroeger · in the past"], 0), LI("Ik werkte in Utrecht.", ["nu · now", "vroeger · in the past"], 1),
    LI("Hij woont in Gent.", ["nu · now", "vroeger · in the past"], 0), LI("Hij woonde in Gent.", ["nu · now", "vroeger · in the past"], 1)]},
  {"type": "exercise", "kind": "say", "title": "Praat zelf", "en": "Your turn — say it out loud", "items": [
    SAY("Say: Yesterday I was tired.", "Gisteren was ik moe."), SAY("Say: We danced until twelve.", "Wij dansten tot twaalf uur."),
    SAY("Ask: Where did you study?", "Waar studeerde jij?"), SAY("Say: I'm waiting for the train.", "Ik wacht op de trein.")]},
 ]}

# ---------------------------------------------------------------- H5
lessons["h1-05"] = {
 "id": "h1-05", "number": "H5", "nl": "Ik heb gewerkt", "en": "The present perfect: hebben or zijn",
 "goals": ["Make the present perfect: hebben/zijn + ge- … -t/-d",
           "Choose hebben or zijn",
           "Put the past participle at the end of the sentence"],
 "sections": [
  {"type": "vocab", "title": "Voltooide deelwoorden", "en": "Past participles", "items": [
    V("gewerkt", "worked", "khuh-VERKT"), V("gestudeerd", "studied", "khuh-stew-DAYRT"), V("gefietst", "cycled", "khuh-FEETST"),
    V("gewoond", "lived", "khuh-VOHNT"), V("gereisd", "travelled", "khuh-REYST"), V("gegeten", "eaten", "khuh-KHAY-tuh"),
    V("gezien", "seen", "khuh-ZEEN"), V("gegaan", "gone", "khuh-KHAAHN"), V("geweest", "been", "khuh-VAYST"),
    V("gehad", "had", "khuh-HAHT"), V("gedaan", "done", "khuh-DAAHN"), V("gebleven", "stayed", "khuh-BLAY-vuh"),
    V("geworden", "become", "khuh-VOR-duh"), V("gelezen", "read", "khuh-LAY-zuh"), V("geslapen", "slept", "khuh-SLAAH-puh"),
    V("bezocht", "visited", "buh-ZOKHT", "bezoeken: no extra ge- (it starts with be-)")]},
  {"type": "info", "title": "Zo maak je het deelwoord", "en": "How to make the past participle",
   "paragraphs": ["1. Take the stem: werken → werk.",
                  "2. Soft sexy ketchup again: stem ends in s, f, t, x, k, ch or p → add -t. Otherwise → add -d.",
                  "3. Put ge- in front: gewerkt, gestudeerd. Reizen has a z → gereisd.",
                  "4. No double letter at the end: wachten → gewacht.",
                  "5. Verbs that start with be-, ver-, ge- or her- get no extra ge-: betalen → betaald, vertellen → verteld.",
                  "The helper (hebben or zijn) is the verb that changes; the participle goes to the end."],
   "tableNl": True,
   "table": [["infinitief", "stam", "+ t / d", "deelwoord"],
             ["werken", "werk", "k → t", "gewerkt"], ["fietsen", "fiets", "t → t", "gefietst"],
             ["studeren", "studeer", "r → d", "gestudeerd"], ["wonen", "woon", "n → d", "gewoond"],
             ["reizen", "reis", "z → d", "gereisd"]],
   "examples": [V("Ik heb gewerkt.", "I have worked."), V("Zij heeft in Gent gestudeerd.", "She studied in Ghent."),
                V("Wij hebben in Utrecht gewoond.", "We lived in Utrecht.")]},
  {"type": "info", "title": "Hebben of zijn?", "en": "Hebben or zijn?",
   "paragraphs": ["Most verbs use hebben: ik heb gewerkt, wij hebben gegeten.",
                  "Use zijn with zijn, blijven and worden: ik ben geweest, ik ben gebleven, zij is moeder geworden.",
                  "Use zijn when something changes state: zij is verhuisd (she has moved house).",
                  "Use zijn for movement to a place, from A to B: ik ben naar Utrecht gefietst. No destination? Then hebben: ik heb gefietst."],
   "table": [["hebben", "zijn"], ["Ik heb gewerkt.", "Ik ben thuis gebleven."], ["Wij hebben gegeten.", "Hij is naar huis gegaan."],
             ["Ik heb een uur gefietst.", "Ik ben naar Utrecht gefietst."]],
   "examples": [V("Ik ben naar Utrecht gefietst.", "I cycled to Utrecht."), V("Ik heb een uur gefietst.", "I cycled for an hour."),
                V("Wij zijn thuis gebleven.", "We stayed at home.")]},
  {"type": "info", "title": "Onregelmatig", "en": "Irregular — learn by heart",
   "paragraphs": ["Many irregular participles end in -en. These are the most common:"],
   "tableNl": True,
   "table": [["infinitief", "deelwoord", "hulpwerkwoord · helper"],
             ["zijn", "geweest", "zijn"], ["hebben", "gehad", "hebben"], ["gaan", "gegaan", "zijn"],
             ["eten", "gegeten", "hebben"], ["zien", "gezien", "hebben"], ["doen", "gedaan", "hebben"],
             ["lezen", "gelezen", "hebben"], ["slapen", "geslapen", "hebben"], ["blijven", "gebleven", "zijn"],
             ["komen", "gekomen", "zijn"], ["worden", "geworden", "zijn"], ["bezoeken", "bezocht", "hebben"]]},
  {"type": "text", "title": "Wat heb je gedaan?", "en": "What did you do?", "lines": [
    {"who": "Sanne", "nl": "Hoi Bram! Hoe was je weekend?", "en": "Hi Bram! How was your weekend?"},
    {"who": "Bram", "nl": "Heel leuk! Ik ben naar Antwerpen gegaan.", "en": "Great! I went to Antwerp."},
    {"who": "Sanne", "nl": "Wat heb je daar gedaan?", "en": "What did you do there?"},
    {"who": "Bram", "nl": "Ik heb een museum bezocht en lekker gegeten.", "en": "I visited a museum and had good food."},
    {"who": "Sanne", "nl": "Leuk! Waar heb je geslapen?", "en": "Nice! Where did you sleep?"},
    {"who": "Bram", "nl": "In een hotel. En jij?", "en": "In a hotel. And you?"},
    {"who": "Sanne", "nl": "Ik ben thuis gebleven. Ik heb gelezen en veel geslapen.", "en": "I stayed at home. I read and slept a lot."},
    {"who": "Bram", "nl": "Ook lekker!", "en": "That's nice too!"}]},
  {"type": "exercise", "kind": "truefalse", "title": "Waar of niet waar?", "en": "True or not true?", "items": [
    TF("Bram is naar Antwerpen gegaan.", True, "Bram went to Antwerp.", "Ja, in het weekend.", "Yes, at the weekend."),
    TF("Bram heeft een museum bezocht.", True, "Bram visited a museum.", "Ja, en hij heeft lekker gegeten.", "Yes, and he had good food."),
    TF("Bram heeft bij een vriend geslapen.", False, "Bram slept at a friend's place.", "Nee, in een hotel.", "No, in a hotel."),
    TF("Sanne is ook naar Antwerpen gegaan.", False, "Sanne went to Antwerp too.", "Nee, Sanne is thuis gebleven.", "No, Sanne stayed at home.")]},
  {"type": "exercise", "kind": "choice", "title": "Hebben of zijn?", "en": "Hebben or zijn?", "items": [
    CH("Ik ___ gisteren gewerkt.", ["heb", "ben"], 0, "I worked yesterday.", "De meeste werkwoorden gaan met hebben.", "Most verbs use hebben."),
    CH("Wij ___ thuis gebleven.", ["hebben", "zijn"], 1, "We stayed at home.", "blijven gaat altijd met zijn.", "blijven always uses zijn."),
    CH("Hij ___ naar Utrecht gefietst.", ["heeft", "is"], 1, "He cycled to Utrecht.", "Van A naar B (naar Utrecht): zijn.", "From A to B (to Utrecht): zijn."),
    CH("Hij ___ een uur gefietst.", ["heeft", "is"], 0, "He cycled for an hour.", "Geen plek waar hij naartoe gaat: hebben.", "No destination: hebben."),
    CH("Zij ___ moeder geworden.", ["heeft", "is"], 1, "She has become a mother.", "worden gaat met zijn.", "worden uses zijn."),
    CH("Jullie ___ lekker gegeten.", ["hebben", "zijn"], 0, "You had good food.", "eten: hebben.", "eten: hebben."),
    CH("Ik ___ in Parijs geweest.", ["heb", "ben"], 1, "I have been to Paris.", "zijn → ik ben geweest.", "zijn → ik ben geweest.")]},
  {"type": "exercise", "kind": "choice", "title": "-t of -d?", "en": "-t or -d?", "items": [
    CH("werken → ik heb ___", ["gewerkt", "gewerkd"], 0, None, "werk eindigt op k: -t.", "werk ends in k: -t."),
    CH("studeren → ik heb ___", ["gestudeert", "gestudeerd"], 1, None, "studeer eindigt op r: -d.", "studeer ends in r: -d."),
    CH("wonen → wij hebben ___", ["gewoont", "gewoond"], 1, None, "woon eindigt op n: -d.", "woon ends in n: -d."),
    CH("fietsen → ik heb ___", ["gefietst", "gefietsd"], 0, None, "fiets eindigt op t: -t.", "fiets ends in t: -t."),
    CH("reizen → zij heeft ___", ["gereist", "gereisd"], 1, None, "Kijk naar reizen: een z → -d.", "Look at the infinitive: reizen has a z → -d."),
    CH("koken → hij heeft ___", ["gekookt", "gekookd"], 0, None, "kook eindigt op k: -t.", "kook ends in k: -t."),
    CH("betalen → ik heb ___", ["gebetaald", "betaald"], 1, "I have paid", "be- aan het begin: geen ge-.", "Starts with be-: no ge-.")]},
  {"type": "exercise", "kind": "conjugate", "title": "Maak de zin af", "en": "Finish the sentence",
   "instruction": "Type the helper verb and the past participle (2 words).", "items": [
    CJ("Ik ___ gisteren ___.", "werken", ["heb", "gewerkt"], "I worked yesterday.", "hebben + gewerkt (werk → k → t).", "hebben + gewerkt (k → t)."),
    CJ("Wij ___ in Utrecht ___.", "wonen", ["hebben", "gewoond"], "We lived in Utrecht.", "hebben + gewoond (n → d).", "hebben + gewoond (n → d)."),
    CJ("Zij ___ naar huis ___.", "gaan", ["is", "gegaan"], "She went home.", "Naar huis = van A naar B: zijn. gaan → gegaan.", "Going home = from A to B: zijn. gaan → gegaan."),
    CJ("Jij ___ lekker ___.", "eten", ["hebt", "gegeten"], "You had good food.", "jij hebt + gegeten.", "jij hebt + gegeten."),
    CJ("Hij ___ thuis ___.", "blijven", ["is", "gebleven"], "He stayed at home.", "blijven gaat met zijn: hij is gebleven.", "blijven uses zijn."),
    CJ("Ik ___ een mooie film ___.", "zien", ["heb", "gezien"], "I saw a beautiful film.", "zien → gezien, met hebben.", "zien → gezien, with hebben."),
    CJ("___ jij in Antwerpen ___?", "zijn", ["Ben", "geweest"], "Have you been to Antwerp?", "Een vraag: ben jij … geweest? zijn gaat met zijn.", "A question: ben jij … geweest?"),
    CJ("Wij ___ naar Gent ___.", "fietsen", ["zijn", "gefietst"], "We cycled to Ghent.", "Naar Gent = van A naar B: zijn. fiets → t → gefietst.", "To Ghent = from A to B: zijn.")]},
  {"type": "exercise", "kind": "order", "title": "Het deelwoord aan het eind", "en": "The participle at the end",
   "instruction": "Tap the words in the right order.", "items": [
    OR(["ik", "heb", "gisteren", "hard", "gewerkt"], ["Ik heb gisteren hard gewerkt.", "Gisteren heb ik hard gewerkt."], "I worked hard yesterday.", "Het voltooid deelwoord staat aan het eind.", "The past participle goes to the end."),
    OR(["wij", "zijn", "naar", "Antwerpen", "gegaan"], ["Wij zijn naar Antwerpen gegaan.", "Naar Antwerpen zijn wij gegaan."], "We went to Antwerp."),
    OR(["heb", "jij", "de", "film", "gezien"], ["Heb jij de film gezien?"], "Have you seen the film?"),
    OR(["zij", "heeft", "twee", "jaar", "in", "Gent", "gewoond"], ["Zij heeft twee jaar in Gent gewoond."], "She lived in Ghent for two years."),
    OR(["vorige", "week", "ben", "ik", "thuis", "gebleven"], ["Vorige week ben ik thuis gebleven.", "Ik ben vorige week thuis gebleven."], "Last week I stayed at home.")]},
  {"type": "exercise", "kind": "listen", "title": "Wat hoor je?", "en": "What do you hear?", "items": [
    LI("Ik heb gegeten.", ["I have eaten.", "I have been."], 0), LI("Ik ben geweest.", ["I have eaten.", "I have been."], 1),
    LI("Hij is gebleven.", ["He stayed.", "He went."], 0), LI("Hij is gegaan.", ["He stayed.", "He went."], 1)]},
  {"type": "exercise", "kind": "say", "title": "Praat zelf", "en": "Your turn — say it out loud", "items": [
    SAY("Say: I worked yesterday.", "Ik heb gisteren gewerkt."), SAY("Ask: What did you do at the weekend?", "Wat heb je in het weekend gedaan?"),
    SAY("Say: I stayed at home.", "Ik ben thuis gebleven."), SAY("Say: We went to Antwerp.", "Wij zijn naar Antwerpen gegaan.")]},
 ]}

if __name__ == "__main__":
    for lid, data in lessons.items():
        with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
            f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        print(lid, len(data["sections"]), "sections")
