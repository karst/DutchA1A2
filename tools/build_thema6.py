"""Thema 6 · Kleding — lessons t6-01 … t6-15 (reference generator; edit the JSON directly afterwards).
The order of topics is inspired by the approach of TaalCompleet A1, thema 6. All texts, names, sentences,
dialogues and exercises are written for this site (no book texts, names or exercise sentences copied).
Shop opening hours: rijksoverheid.nl (Winkeltijdenwet; see Bronnen)."""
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

# ---------------------------------------------------------------- 6.1
lessons["t6-01"] = dict(number="6.1", nl="De jas, de broek, de schoenen", en="Clothes",
  goals=["Name clothes: de jas, de broek, de trui, het T-shirt …", "Say what someone has: Zij heeft een rode tas", "Make plurals of clothes: de truien, de sokken"],
  sections=[
    vocab([V("de kleren · de kleding", "the clothes · clothing", "duh KLAY-ruh · duh KLAY-ding"), V("de jas", "the coat · the jacket", "duh YAHS"),
           V("de broek", "the pants · the trousers", "duh BROOK"), V("de trui", "the sweater", "duh TROW"), V("de rok", "the skirt", "duh ROK"),
           V("het T-shirt", "the T-shirt", "ut TEE-shurt"), V("het overhemd", "the (dress) shirt", "ut OH-vur-hemt"), V("het hemd", "the undershirt · the tank top", "ut HEMT"),
           V("het vest", "the cardigan · the zip-up", "ut VEST", "het vest is NOT a vest!"), V("de onderbroek", "the underpants", "duh ON-dur-brook"),
           V("de sok · de sokken", "the sock · the socks", "duh SOK · duh SOK-kuh"), V("de schoen · de schoenen", "the shoe · the shoes", "duh SKHOON · duh SKHOO-nuh"),
           V("de tas", "the bag · the purse", "duh TAHS")]),
    text("Wouter pakt zijn koffer", "Wouter packs his suitcase", [
      L("Wouter gaat een weekend naar zijn ouders in Groningen. Hij pakt zijn koffer.", "Wouter is going to his parents' in Groningen for a weekend. He's packing his suitcase."),
      L("Twee T-shirts, een overhemd en een blauwe trui.", "Two T-shirts, a dress shirt and a blue sweater."),
      L("Drie onderbroeken en drie paar sokken.", "Three pairs of underpants and three pairs of socks."),
      L("Een broek heeft hij al aan. Hij neemt nog een zwarte broek mee.", "He's already wearing pants. He's bringing another pair of black pants."),
      L("Het is koud in het noorden. Hij doet ook zijn grijze vest in de koffer.", "It's cold in the north. He also puts his gray cardigan in the suitcase."),
      L("Zijn dikke jas en zijn bruine schoenen doet hij aan.", "He puts on his thick coat and his brown shoes."),
      L("Zijn vriendin Dewi kijkt. 'Heb je ook een tas voor je laptop?' 'O ja!'", "His girlfriend Dewi watches. 'Do you have a bag for your laptop too?' 'Oh, right!'")],
      "aanhebben/aandoen = to wear/put on: Hij heeft een broek aan. Hij doet zijn jas aan. More in 6.5."),
    info("Kleren", "Clothes words", paragraphs=[
      "de broek is ONE pair of pants: een broek, twee broeken. Same for een onderbroek (one pair of underpants).",
      "het vest is a cardigan or zip-up sweater — not a waistcoat. het hemd is an undershirt; a shirt with buttons is het overhemd.",
      "Colors before a word get -e (3.7): een blauwe trui, een zwarte broek, bruine schoenen. With het-words after een: een blauw vest (no -e)!",
      "de kleren and de kleding both mean 'clothes'. Kleding is a bit more formal, the word you see in shops."],
      examples=[("Ik heb een nieuwe jas.", "I have a new coat."), ("Zij heeft een groen vest.", "She has a green cardigan."), ("Waar zijn mijn sokken?", "Where are my socks?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Wouter gaat naar zijn ouders.", True, "Wouter is going to his parents'.", "Ja, in Groningen.", "Yes, in Groningen."),
      TF("Hij neemt drie T-shirts mee.", False, "He takes three T-shirts.", "Nee, twee T-shirts.", "No, two."),
      TF("Hij heeft een blauwe trui.", True, "He has a blue sweater.", "Ja, een blauwe trui.", "Yes."),
      TF("Het vest van Wouter is grijs.", True, "Wouter's cardigan is gray.", "Ja, zijn grijze vest.", "Yes."),
      TF("Zijn jas doet hij in de koffer.", False, "He puts his coat in the suitcase.", "Nee, die doet hij aan.", "No, he wears it."),
      TF("Dewi vergeet haar tas.", False, "Dewi forgets her bag.", "Nee, Wouter vergeet bijna de tas voor zijn laptop.", "No, Wouter almost forgets his laptop bag.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de jas", "the coat"], ["de broek", "the pants"], ["de trui", "the sweater"], ["de rok", "the skirt"],
      ["het overhemd", "the dress shirt"], ["het vest", "the cardigan"], ["de sokken", "the socks"], ["de schoenen", "the shoes"]]),
    choice("Wat is het?", "What is it?", [
      CH("Je draagt het onder je broek.", ["de onderbroek", "de jas", "de tas"], 0, "You wear it under your pants.", ("onder = under.", "under.")),
      CH("Je draagt ze in je schoenen.", ["de sokken", "de truien", "de rokken"], 0, "You wear them in your shoes.", ("Sokken.", "Socks.")),
      CH("Het heeft knopen en een kraag. Mannen dragen het vaak op hun werk.", ["het overhemd", "het hemd", "de rok"], 0, "It has buttons and a collar. Men often wear it at work.", ("het overhemd.", "a dress shirt.")),
      CH("Buiten is het koud. Je doet het aan over je trui.", ["de jas", "het T-shirt", "de sok"], 0, "It's cold outside. You put it on over your sweater.", ("de jas.", "the coat.")),
      CH("Je laptop, je telefoon en je sleutels gaan erin.", ["de tas", "de broek", "het vest"], 0, "Your laptop, phone and keys go in it.", ("de tas.", "the bag."))]),
    conj([("Ik ___ een rode jas.", "hebben", "heb", "I have a red coat.", "ik → heb", "ik → heb"),
          ("Het meisje ___ nieuwe schoenen.", "hebben", "heeft", "The girl has new shoes.", "het meisje = zij → heeft", "she → heeft"),
          ("Mijn broers ___ geen warme sokken.", "hebben", "hebben", "My brothers don't have warm socks.", "zij → hebben", "they → hebben"),
          ("___ jij een warme jas?", "hebben", "Heb", "Do you have a warm coat?", "Vraag: heb jij — zonder t.", "no t."),
          ("U ___ een mooie tas.", "hebben", "heeft", "You have a nice bag.", "u → heeft", "u → heeft")]),
    spell([("truien", "sweaters"), ("rokken", "skirts"), ("broeken", "pants"), ("jassen", "coats"), ("tassen", "bags")], "Schrijf het meervoud", "Write the plural"),
    say([("Say what you're wearing: a blue sweater.", "Ik heb een blauwe trui aan."), ("Ask: Where are my shoes?", "Waar zijn mijn schoenen?"),
         ("Say: I have a new coat.", "Ik heb een nieuwe jas.")]),
  ])

# ---------------------------------------------------------------- 6.2
lessons["t6-02"] = dict(number="6.2", nl="De en het", en="The two words for 'the': de and het",
  goals=["Know that every word has de or het", "Use de for all plurals and het for all small words (-je)", "Learn each new word together with de or het"],
  sections=[
    vocab([V("het lidwoord", "the article (de, het, een)", "ut LIT-vohrt"), V("het verkleinwoord", "the diminutive (small word with -je)", "ut vur-KLEYN-vohrt"),
           V("het broekje", "the shorts · the little pants", "ut BROOK-yuh"), V("het tasje", "the little bag · handbag", "ut TAHS-yuh"),
           V("het rokje", "the short skirt", "ut ROK-yuh"), V("het huisje", "the little house · cottage", "ut HOWS-yuh")]),
    info("De of het?", "de or het?", paragraphs=[
      "English has one word for 'the'. Dutch has two: de and het. About two thirds of the words take de.",
      "There's no full rule — learn every new word WITH its article: de jas, het vest, de broek, het overhemd. That's why our word lists always show de or het.",
      "Two rules you can trust: 1. Every plural takes de: het raam → de ramen, het bed → de bedden. 2. Every small word with -je (verkleinwoord) takes het: de jas → het jasje, de kop → het kopje.",
      "Good to know: words for people are almost always de: de man, de vrouw, de jongen. Exceptions: het kind, het meisje (that's a -je word!).",
      "een works for both: een jas, een vest.",
      "Not sure? Look it up in the dictionary (het woordenboek) — in ours too."],
      table=[["de-woorden", "het-woorden"], ["de man", "het kind"], ["de stoel", "het raam"], ["de jas", "het vest"], ["de trui", "het overhemd"], ["de keuken", "het bed"], ["de dag", "het jaar"]], tableNl=True,
      examples=[("de jas – het jasje", "the coat – the little jacket"), ("het raam – de ramen", "the window – the windows"), ("de kop – het kopje", "the mug – the cup")]),
    choice("De of het?", "de or het?", [
      CH("… boek", ["de", "het"], 1, None, ("het boek.", "het boek.")), CH("… boeken", ["de", "het"], 0, None, ("Meervoud: altijd de.", "Plural: always de.")),
      CH("… kopje", ["de", "het"], 1, None, ("-je: altijd het.", "-je: always het.")), CH("… vrouw", ["de", "het"], 0, None, ("Een persoon: meestal de.", "A person: mostly de.")),
      CH("… meisje", ["de", "het"], 1, None, ("-je: het meisje.", "-je: het.")), CH("… overhemd", ["de", "het"], 1, None, ("het overhemd.", "het.")),
      CH("… sokken", ["de", "het"], 0, None, ("Meervoud: de.", "Plural: de.")), CH("… kind", ["de", "het"], 1, None, ("het kind — leer dit apart!", "het kind — learn it.")),
      CH("… trui", ["de", "het"], 0, None, ("de trui.", "de.")), CH("… T-shirt", ["de", "het"], 1, None, ("het T-shirt.", "het.")),
      CH("… huisje", ["de", "het"], 1, None, ("-je: het.", "-je: het.")), CH("… kinderen", ["de", "het"], 0, None, ("Meervoud: de.", "Plural: de."))]),
    choice("Maak het klein", "Make it small", [
      CH("de tas → … tasje", ["de", "het"], 1, None, ("Verkleinwoord: het.", "Diminutive: het.")),
      CH("de jas → het …", ["jasje", "jassie", "jasje's"], 0, None, ("jas + je = jasje.", "jasje.")),
      CH("de boom → het …", ["boompje", "boomje", "bommetje"], 0, None, ("Na m: -pje (boompje).", "After m: -pje.")),
      CH("het huis → de …", ["huizen", "huisjes", "huizes"], 0, None, ("Meervoud van huis: huizen.", "Plural of huis.")),
      CH("de kop → het …", ["kopje", "koppie", "kopjes"], 0, None, ("kop + je = kopje.", "kopje."))]),
    listen("Wat hoor je?", "What do you hear?", [
      ("het tasje", ["de tas", "het tasje"], 1), ("de broeken", ["het broekje", "de broeken"], 1), ("het rokje", ["het rokje", "de rok"], 0),
      ("de huizen", ["het huisje", "de huizen"], 1)]),
    say([("Say: the bag, the little bag.", "de tas, het tasje"), ("Say: the house, the houses.", "het huis, de huizen"),
         ("Say: the child, the children.", "het kind, de kinderen")]),
  ])

# ---------------------------------------------------------------- 6.3
lessons["t6-03"] = dict(number="6.3", nl="Kleding kopen", en="Buying clothes",
  goals=["Ask in a clothes shop: Mag ik deze broek passen?", "Say what's wrong: Hij is te groot. Heeft u een maat kleiner?", "Use mogen: mag ik …?"],
  sections=[
    vocab([V("de medewerker · de verkoper", "the shop assistant · the salesperson", "duh MAY-duh-ver-kur · duh vur-KOH-pur"), V("het feest", "the party", "ut FAYST"),
           V("trouwen", "to get married", "TROW-wuh"), V("de bloes", "the blouse", "duh BLOOS"), V("de knoop · de knopen", "the button · the buttons", "duh KNOHP · duh KNOH-puh"),
           V("de maat", "the size", "duh MAAHT"), V("passen · ik pas", "to try on · to fit · I try on", "PAHS-suh · ik PAHS"), V("de paskamer", "the fitting room", "duh PAHS-kaah-mur"),
           V("te groot · te klein", "too big · too small", "tuh KHROHT · tuh KLEYN"), V("mogen · ik mag", "may · to be allowed · I may", "MOH-khuh · ik MAHKH"),
           V("Een moment, alstublieft.", "One moment, please.", "un moh-MENT ahl-stew-BLEEFT"), V("Kan ik u helpen?", "Can I help you?", "KAHN ik ew HEL-puh")]),
    text("Hanna zoekt een jurk", "Hanna is looking for a dress", [
      L("Goedemiddag! Kan ik u helpen?", "Good afternoon! Can I help you?", "verkoper"),
      L("Ja, graag. Mijn broer gaat trouwen. Ik zoek iets moois voor het feest.", "Yes, please. My brother is getting married. I'm looking for something nice for the party.", "Hanna"),
      L("Deze groene bloes is nieuw. En deze zwarte broek past er goed bij.", "This green blouse is new. And these black pants go well with it.", "verkoper"),
      L("Mooi! Mag ik ze passen?", "Nice! May I try them on?", "Hanna"),
      L("Natuurlijk. De paskamer is daar, achterin.", "Of course. The fitting room is over there, in the back.", "verkoper"),
      L("Even later … 'De bloes past goed. Maar de broek is te lang. Heeft u hem korter?'", "A little later … 'The blouse fits well. But the pants are too long. Do you have them shorter?'", "Hanna"),
      L("Een moment, alstublieft … Alstublieft, deze is korter. Zelfde maat, 38.", "One moment, please … Here you go, these are shorter. Same size, 38.", "verkoper"),
      L("Ja, deze past! Ik neem allebei.", "Yes, this one fits! I'll take both.", "Hanna")]),
    info("Mag ik passen?", "Shopping for clothes", paragraphs=[
      "mogen = may / to be allowed: ik mag, jij mag, hij mag, wij mogen. Mag ik … ? is a polite way to ask: Mag ik deze broek passen?",
      "passen means two things: to try on (Mag ik passen?) and to fit (De bloes past goed).",
      "te = too: te groot, te klein, te duur, te lang.",
      "Sizes: women's clothes in the Netherlands use European sizes (36, 38, 40 …), not US sizes. Ask: Welke maat heeft u? Labels often show both S/M/L and a number.",
      "Ik neem … = I'll take …: Ik neem de rode."],
      examples=[("Mag ik deze trui passen?", "May I try on this sweater?"), ("De jas is te klein.", "The coat is too small."), ("Heeft u een maat groter?", "Do you have a size bigger?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Hanna gaat trouwen.", False, "Hanna is getting married.", "Nee, haar broer gaat trouwen.", "No, her brother is."),
      TF("Hanna zoekt kleding voor een feest.", True, "Hanna is looking for clothes for a party.", "Ja, voor het trouwfeest.", "Yes, for the wedding party."),
      TF("De bloes is groen.", True, "The blouse is green.", "Ja, een groene bloes.", "Yes."),
      TF("De broek is te kort.", False, "The pants are too short.", "Nee, te lang.", "No, too long."),
      TF("Hanna koopt alleen de bloes.", False, "Hanna only buys the blouse.", "Nee: 'Ik neem allebei.'", "No, both.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de paskamer", "the fitting room"], ["de maat", "the size"], ["passen", "to try on"], ["de knopen", "the buttons"],
      ["het feest", "the party"], ["trouwen", "to get married"], ["de bloes", "the blouse"], ["de medewerker", "the shop assistant"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik wil deze jurk passen. Is de ___ vrij?", ["paskamer", "maat", "knoop"], 0, "I want to try on this dress. Is the fitting room free?", ("Passen doe je in de paskamer.", "Fitting room.")),
      CH("Welke ___ heeft u? — Medium.", ["maat", "feest", "knoop"], 0, "What size are you? — Medium.", ("Een maat is een getal of S, M, L.", "Size.")),
      CH("Mijn overhemd mist twee …", ["knopen", "maten", "feesten"], 0, "My shirt is missing two …", ("knopen = buttons.", "buttons.")),
      CH("___ ik even uw pen gebruiken?", ["Mag", "Past", "Trouw"], 0, "May I use your pen for a moment?", ("Mag ik …? = May I …?", "May I.")),
      CH("De schoenen zijn ___ klein. Ik heb maat 42, niet 40.", ["te", "mag", "past"], 0, "The shoes are too small.", ("te = too.", "too.")),
      CH("Esther en Tim gaan in mei …", ["trouwen", "passen", "mogen"], 0, "Esther and Tim are getting married in May.", ("trouwen = to get married.", "marry."))]),
    conj([("___ ik deze rok passen?", "mogen", "Mag", "May I try on this skirt?", "ik → mag", "ik → mag"),
          ("Jij ___ ook iets kiezen.", "mogen", "mag", "You may choose something too.", "jij → mag (geen t!)", "jij → mag (no t!)"),
          ("De kinderen ___ niet in de paskamer spelen.", "mogen", "mogen", "The children may not play in the fitting room.", "zij → mogen", "they → mogen"),
          ("De trui ___ goed.", "passen", "past", "The sweater fits well.", "de trui = hij → pas + t", "it → past")]),
    order([(["mag", "ik", "deze", "broek", "passen"], "Mag ik deze broek passen?", "May I try on these pants?"),
           (["heeft", "u", "een", "maat", "groter"], "Heeft u een maat groter?", "Do you have a size bigger?"),
           (["de", "jas", "is", "te", "klein"], "De jas is te klein.", "The coat is too small.")]),
    say([("Ask if you may try on the blouse.", "Mag ik de bloes passen?"), ("Ask where the fitting room is.", "Waar is de paskamer?"),
         ("Say the pants are too big.", "De broek is te groot."), ("Say you'll take it.", "Ik neem hem.")]),
  ])

# ---------------------------------------------------------------- 6.4
lessons["t6-04"] = dict(number="6.4", nl="Woorden met -ooi, -aai of -oei", en="The sounds ooi, aai and oei",
  goals=["Read ooi, aai and oei", "Say them: you write -ooi, you say 'ooj'", "Spell common words: mooi, saai, doei"],
  sections=[
    vocab([V("mooi", "beautiful · nice", "MOHY"), V("ooit", "ever · once", "OHYT"), V("gooien", "to throw", "KHOH-yuh"), V("de fooi", "the tip (money)", "duh FOHY"),
           V("saai", "boring", "SAAHY"), V("de haai", "the shark", "duh HAAHY"), V("zwaaien", "to wave", "ZVAAH-yuh"),
           V("doei", "bye", "DOOY"), V("de koe · de koeien", "the cow · the cows", "duh KOO · duh KOO-yuh"), V("bloeien", "to bloom", "BLOO-yuh")]),
    info("ooi, aai, oei", "Three vowel + i combinations", paragraphs=[
      "You see -ooi, -aai or -oei. You say -ooj, -aaj, -oej: the i sounds like an English y at the end.",
      "ooi: mooi, ooit, gooien, fooi. aai: saai, haai, zwaaien. oei: doei, koeien, bloeien.",
      "Don't mix them up with ui (huis) or ij (wijn) — those are one sound.",
      "In Dutch restaurants a tip (fooi) is not expected like in the US: service is included. People often round up or leave a few euros if they liked it."],
      examples=[("Wat een mooie jas!", "What a beautiful coat!"), ("De film is saai.", "The movie is boring."), ("Doei! Tot morgen!", "Bye! See you tomorrow!")]),
    repeat([("mooi", "beautiful"), ("ooit", "ever"), ("fooi", "tip"), ("saai", "boring"), ("haai", "shark"), ("zwaaien", "to wave"),
            ("doei", "bye"), ("bloeien", "to bloom"), ("koeien", "cows")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("mooi", ["mooi", "maai", "moei"], 0), ("haai", ["hooi", "haai", "hoei"], 1), ("doei", ["dooi", "daai", "doei"], 2),
      ("gooien", ["gooien", "gaaien", "goeien"], 0), ("zwaaien", ["zwooien", "zwaaien", "zwoeien"], 1), ("bloeien", ["blooien", "blaaien", "bloeien"], 2)]),
    choice("ooi, aai of oei?", "ooi, aai or oei?", [
      CH("Wat een m___ jurk!", ["ooi", "aai", "oei"], 0, "What a beautiful dress!", ("mooi.", "mooi.")),
      CH("De les is niet leuk. Hij is s___.", ["ooi", "aai", "oei"], 1, "The class isn't fun. It's boring.", ("saai.", "saai.")),
      CH("D___! Tot ziens!", ["ooi", "aai", "oei"], 2, "Bye! See you!", ("doei.", "doei.")),
      CH("Ben je ___t in Amsterdam geweest?", ["ooi", "aai", "oei"], 0, "Have you ever been to Amsterdam?", ("ooit.", "ooit.")),
      CH("In het voorjaar bl___en de tulpen.", ["ooi", "aai", "oei"], 2, "In spring the tulips bloom.", ("bloeien.", "bloeien.")),
      CH("Het kind zw___t naar oma.", ["ooi", "aai", "oei"], 1, "The child waves to grandma.", ("zwaait.", "zwaait."))]),
    spell([("mooi", "beautiful"), ("saai", "boring"), ("doei", "bye"), ("fooi", "tip"), ("zwaaien", "to wave")]),
    say([("Say something is beautiful.", "Wat mooi!"), ("Say the movie is boring.", "De film is saai."), ("Say goodbye casually.", "Doei!")]),
  ], uitspraak="combinaties")

# ---------------------------------------------------------------- 6.5
lessons["t6-05"] = dict(number="6.5", nl="Wat draagt zij?", en="What is she wearing?",
  goals=["Say what people wear: Zij draagt een jurk. Hij heeft een pak aan.", "Use kort/korte, lang/lange, net/nette", "Talk about work and free days: Ik ben vrij"],
  sections=[
    vocab([V("dragen · ik draag", "to wear · to carry · I wear", "DRAAH-khuh · ik DRAAHKH"), V("aanhebben · ik heb … aan", "to have on · to wear", "AAHN-heb-buh · ik HEP … AAHN"),
           V("de jurk", "the dress", "duh YUHRK"), V("de laars · de laarzen", "the boot · the boots", "duh LAAHRS · duh LAAHR-zuh"), V("het pak", "the suit", "ut PAHK"),
           V("net · nette", "neat · dressy · smart", "NET · NET-tuh"), V("kort · korte", "short", "KORT · KOR-tuh"), V("lang · lange", "long", "LAHNG · LAHNG-uh"),
           V("het werk", "the work · the job", "ut VERK"), V("vrij", "free · off (not working)", "VREY"), V("allebei", "both", "ahl-luh-BEY")]),
    text("Drie mensen, drie keer andere kleren", "Three people, three sets of clothes", [
      L("Ayla heeft een sollicitatiegesprek. Ze draagt een nette broek, een witte bloes en zwarte schoenen.", "Ayla has a job interview. She's wearing dressy pants, a white blouse and black shoes."),
      L("Sven gaat naar zijn werk in de bouw. Hij heeft een oude spijkerbroek en grote laarzen aan.", "Sven is going to his job in construction. He's wearing old jeans and big boots."),
      L("Femke en haar zus zijn vandaag vrij. Het is warm.", "Femke and her sister are off today. It's warm."),
      L("Ze hebben allebei een korte jurk aan. Ze gaan naar het strand.", "They're both wearing short dresses. They're going to the beach."),
      L("En de man van Femke? Die draagt een pak. Hij moet vandaag wél werken.", "And Femke's husband? He's wearing a suit. He does have to work today.")],
      "het sollicitatiegesprek = the job interview. de spijkerbroek = jeans. wél (with an accent) stresses 'does': he DOES have to work."),
    info("Hij draagt een pak", "Wearing and describing", paragraphs=[
      "Two ways to say what someone wears: Zij draagt een jurk. = Zij heeft een jurk aan. aanhebben splits: heeft … aan.",
      "dragen also means to carry: Ik draag de tas.",
      "Adjectives before a word usually get -e: een korte jurk, lange laarzen, nette kleren. Only after een with a het-word there is no -e: een net pak, een lang overhemd, een kort jasje.",
      "After the verb: no -e: De jurk is kort. Het pak is net.",
      "vrij = off work or free: Ik ben vrij op zaterdag. allebei = both of them: Ze zijn allebei vrij."],
      examples=[("Zij draagt lange laarzen.", "She's wearing long boots."), ("Hij heeft een pak aan.", "He's wearing a suit."), ("Wij zijn allebei vrij.", "We're both off.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Ayla draagt een jurk.", False, "Ayla is wearing a dress.", "Nee, een nette broek en een bloes.", "No, dressy pants and a blouse."),
      TF("Sven heeft laarzen aan.", True, "Sven is wearing boots.", "Ja, grote laarzen.", "Yes, big boots."),
      TF("Femke werkt vandaag.", False, "Femke works today.", "Nee, ze is vrij.", "No, she's off."),
      TF("Femke en haar zus dragen allebei een korte jurk.", True, "Femke and her sister both wear short dresses.", "Ja.", "Yes."),
      TF("De man van Femke draagt een pak.", True, "Femke's husband wears a suit.", "Ja, hij moet werken.", "Yes, he has to work.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de jurk", "the dress"], ["de laarzen", "the boots"], ["het pak", "the suit"], ["net", "dressy"],
      ["kort", "short"], ["lang", "long"], ["vrij", "off (work)"], ["allebei", "both"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Op zondag werk ik niet. Dan ben ik …", ["vrij", "net", "lang"], 0, "On Sunday I don't work. Then I'm …", ("vrij = off.", "off.")),
      CH("Het regent. Ik doe mijn ___ aan.", ["laarzen", "jurk", "werk"], 0, "It's raining. I put on my boots.", ("Laarzen bij regen.", "Boots in the rain.")),
      CH("Voor een bruiloft draag je ___ kleren.", ["nette", "korte", "vrije"], 0, "For a wedding you wear dressy clothes.", ("nette kleren.", "dressy clothes.")),
      CH("Hij ___ een blauw overhemd aan.", ["heeft", "draagt", "is"], 0, "He's wearing a blue shirt.", ("heeft … aan.", "heeft … aan.")),
      CH("Zij ___ een rode jurk.", ["draagt", "heeft aan", "is"], 0, "She's wearing a red dress.", ("draagt (zonder aan).", "draagt — no aan.")),
      CH("Ik heb twee broers. Ze wonen ___ in Utrecht.", ["allebei", "vrij", "net"], 0, "I have two brothers. They both live in Utrecht.", ("allebei = both.", "both.")),
      CH("In de zomer draag ik een ___ broek.", ["korte", "kort", "lang"], 0, "In summer I wear shorts.", ("de broek: een korte broek (-e).", "de-word: korte."))]),
    conj([("Ik ___ vandaag een rok.", "dragen", "draag", "I'm wearing a skirt today.", "ik → draag", "ik → draag"),
          ("Hij ___ altijd een pak.", "dragen", "draagt", "He always wears a suit.", "hij → draag + t", "he → draagt"),
          ("Wij ___ allebei een jas.", "dragen", "dragen", "We're both wearing a coat.", "wij → dragen (één a: dra-gen)", "wij → dragen"),
          ("___ jij een muts?", "dragen", "Draag", "Are you wearing a hat?", "Vraag: draag jij — zonder t.", "no t.")]),
    order([(["zij", "heeft", "een", "jurk", "aan"], "Zij heeft een jurk aan.", "She's wearing a dress."),
           (["ik", "draag", "lange", "laarzen"], "Ik draag lange laarzen.", "I'm wearing long boots."),
           (["wij", "zijn", "allebei", "vrij"], "Wij zijn allebei vrij.", "We're both off.")]),
    say([("Say what you're wearing today.", "Ik heb een spijkerbroek en een trui aan."), ("Say you're off on Saturday.", "Op zaterdag ben ik vrij."),
         ("Ask: What are you wearing to the party?", "Wat draag jij naar het feest?")]),
  ])

# ---------------------------------------------------------------- 6.6
lessons["t6-06"] = dict(number="6.6", nl="Welk? Welke?", en="Which? welk and welke",
  goals=["Ask with welk + het-word: Welk vest?", "Ask with welke + de-word or plural: Welke jas? Welke schoenen?", "Answer: Ik wil de rode."],
  sections=[
    vocab([V("welk", "which (+ het-word)", "VELK"), V("welke", "which (+ de-word · plural)", "VEL-kuh"), V("kiezen · ik kies", "to choose · I choose", "KEE-zuh · ik KEES"),
           V("liever", "rather · prefer", "LEE-vur")]),
    info("Welk of welke?", "Which: welk or welke", paragraphs=[
      "You know wie, wat, waar, hoeveel, wanneer and waarom. welk/welke = which: you choose from a few things.",
      "welke + de-word: Welke jas? Welke broek? Welke kleur?",
      "welk + het-word: Welk vest? Welk T-shirt? Welk jaar?",
      "welke + every plural: Welke schoenen? Welke sokken? (plurals are always de!)",
      "Answer without repeating the word: Welke jas wil je? — De lange. / Welk vest? — Het blauwe."],
      table=[["vraag · question", "antwoord · answer"], ["Welke tas is van jou?", "De bruine tas is van mij."], ["Welk overhemd draag je?", "Het witte."], ["Welke schoenen koop je?", "Ik koop de zwarte schoenen."]], tableNl=True),
    choice("Welk of welke?", "welk or welke?", [
      CH("___ jas is van jou?", ["Welk", "Welke"], 1, "Which coat is yours?", ("de jas → welke.", "de-word → welke.")),
      CH("___ T-shirt neem je?", ["Welk", "Welke"], 0, "Which T-shirt are you taking?", ("het T-shirt → welk.", "het-word → welk.")),
      CH("___ sokken zijn schoon?", ["Welk", "Welke"], 1, "Which socks are clean?", ("Meervoud → welke.", "Plural → welke.")),
      CH("___ dag ben je vrij?", ["Welk", "Welke"], 1, "Which day are you off?", ("de dag → welke.", "welke.")),
      CH("___ huis is van jullie?", ["Welk", "Welke"], 0, "Which house is yours?", ("het huis → welk.", "welk.")),
      CH("___ kleur vind je mooi?", ["Welk", "Welke"], 1, "Which color do you like?", ("de kleur → welke.", "welke.")),
      CH("___ boek lees je?", ["Welk", "Welke"], 0, "Which book are you reading?", ("het boek → welk.", "welk.")),
      CH("___ kinderen spelen buiten?", ["Welk", "Welke"], 1, "Which children are playing outside?", ("Meervoud → welke.", "welke."))]),
    choice("Welk vraagwoord?", "Which question word?", [
      CH("___ draagt een hoed? — Mijn oom.", ["Wie", "Welke", "Waar"], 0, "Who's wearing a hat? — My uncle.", ("Een persoon: wie.", "wie.")),
      CH("___ broeken heb je? — Vijf.", ["Hoeveel", "Welk", "Wanneer"], 0, "How many pants do you have? — Five.", ("hoeveel.", "hoeveel.")),
      CH("___ jurk koop je? — De gele.", ["Welke", "Welk", "Wie"], 0, "Which dress are you buying? — The yellow one.", ("de jurk → welke.", "welke.")),
      CH("___ is mijn sjaal? — In de kast.", ["Waar", "Welk", "Wat"], 0, "Where's my scarf? — In the closet.", ("waar.", "waar.")),
      CH("___ ga je trouwen? — In juni.", ["Wanneer", "Welke", "Waarom"], 0, "When are you getting married? — In June.", ("wanneer.", "wanneer."))]),
    listen("Welk of welke?", "Which do you hear?", [
      ("Welke tas wil je?", ["welk", "welke"], 1), ("Welk vest is dat?", ["welk", "welke"], 0), ("Welke maat heeft u?", ["welk", "welke"], 1),
      ("Welk boek is van jou?", ["welk", "welke"], 0)]),
    order([(["welke", "schoenen", "wil", "je"], "Welke schoenen wil je?", "Which shoes do you want?"),
           (["welk", "vest", "is", "van", "jou"], "Welk vest is van jou?", "Which cardigan is yours?"),
           (["ik", "wil", "de", "rode"], "Ik wil de rode.", "I want the red one.")]),
    say([("Ask which coat is hers.", "Welke jas is van jou?"), ("Ask which T-shirt you should take.", "Welk T-shirt neem ik?"),
         ("Say you want the black ones.", "Ik wil de zwarte.")]),
  ])

# ---------------------------------------------------------------- 6.7
lessons["t6-07"] = dict(number="6.7", nl="Welke sieraden draagt zij?", en="Accessories and jewelry",
  goals=["Name accessories: de hoed, de muts, de sjaal, de handschoenen, de bril", "Name jewelry: de ring, de ketting, de oorbellen, het horloge", "Say where you wear them: om je nek, aan je handen"],
  sections=[
    vocab([V("het sieraad · de sieraden", "the piece of jewelry · jewelry", "ut SEE-raaht · duh SEE-raah-duh"), V("de hoed", "the hat (with a brim)", "duh HOOT"),
           V("de muts", "the beanie · the knit hat", "duh MUHTS"), V("de sjaal", "the scarf", "duh SHAAHL"), V("de handschoen · de handschoenen", "the glove · the gloves", "duh HAHNT-skhoon · duh HAHNT-skhoo-nuh"),
           V("de bril", "the glasses", "duh BRIL", "one bril = one pair of glasses"), V("de hoofddoek", "the headscarf", "duh HOHFT-dook"), V("de ring", "the ring", "duh RING"),
           V("het horloge", "the watch", "ut hor-LOH-zhuh"), V("de ketting", "the necklace · the chain", "duh KET-ting"), V("de armband", "the bracelet", "duh AHRM-bahnt"),
           V("de oorbel · de oorbellen", "the earring · the earrings", "duh OHR-bel · duh OHR-bel-luh")]),
    text("Een winterdag", "A winter day", [
      L("Het is december en het vriest. Oma Riet gaat naar de markt.", "It's December and freezing. Grandma Riet is going to the market."),
      L("Ze doet een dikke muts op haar hoofd en een warme sjaal om haar nek.", "She puts a thick knit hat on her head and a warm scarf around her neck."),
      L("Aan haar handen draagt ze rode handschoenen.", "On her hands she wears red gloves."),
      L("Ze heeft ook haar bril op, want ze leest het boodschappenlijstje.", "She's also wearing her glasses, because she's reading the shopping list."),
      L("Om haar arm draagt ze een oud horloge van haar moeder.", "On her wrist she wears an old watch that was her mother's."),
      L("En haar mooie gouden ketting? Die draagt ze alleen op een feest.", "And her beautiful gold necklace? She only wears that to a party.")]),
    info("Op, om, aan, in", "Where do you wear it?", paragraphs=[
      "op je hoofd: een hoed, een muts. Op je neus: een bril. Een bril is one pair of glasses: Ik heb een bril (I wear glasses).",
      "om je nek: een sjaal, een ketting. Om je arm: een horloge, een armband. Om je vinger: een ring. Om je hoofd: een hoofddoek.",
      "aan je handen: handschoenen. In je oren: oorbellen.",
      "opdoen / ophebben for things on your head: Ze doet haar muts op. Hij heeft een bril op.",
      "het horloge is pronounced the French way: hor-LO-zhuh."],
      examples=[("Ik draag een ring om mijn vinger.", "I wear a ring on my finger."), ("Hij heeft een bril op.", "He's wearing glasses."), ("Doe je muts op!", "Put your hat on!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het is warm buiten.", False, "It's warm outside.", "Nee, het vriest.", "No, it's freezing."),
      TF("Oma draagt een muts.", True, "Grandma is wearing a knit hat.", "Ja, een dikke muts.", "Yes."),
      TF("Haar handschoenen zijn blauw.", False, "Her gloves are blue.", "Nee, rood.", "No, red."),
      TF("Oma heeft een bril op.", True, "Grandma has her glasses on.", "Ja, voor het boodschappenlijstje.", "Yes."),
      TF("Oma draagt haar gouden ketting naar de markt.", False, "Grandma wears her gold necklace to the market.", "Nee, alleen op een feest.", "Only to a party.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de muts", "the knit hat"], ["de sjaal", "the scarf"], ["de handschoenen", "the gloves"], ["de bril", "the glasses"],
      ["de ring", "the ring"], ["het horloge", "the watch"], ["de ketting", "the necklace"], ["de oorbellen", "the earrings"]]),
    choice("Op, om, aan of in?", "op, om, aan or in?", [
      CH("Mijn trouwring zit ___ mijn vinger.", ["om", "op", "in"], 0, "My wedding ring is on my finger.", ("om je vinger.", "om: it goes around.")),
      CH("Opa leest de krant. Hij heeft zijn bril ___.", ["op", "om", "aan"], 0, "Grandpa is reading the paper. He has his glasses on.", ("een bril op (je neus).", "op.")),
      CH("Brr! Ik doe een sjaal ___ mijn nek.", ["om", "op", "in"], 0, "Brr! I put a scarf around my neck.", ("om je nek.", "around.")),
      CH("Ze draagt grote, gouden oorbellen ___ haar oren.", ["in", "om", "aan"], 0, "She wears big gold earrings in her ears.", ("in je oren.", "in.")),
      CH("Ik kijk op mijn horloge. Het zit ___ mijn arm.", ["om", "op", "in"], 0, "I look at my watch. It's on my wrist.", ("om je arm.", "around your wrist.")),
      CH("Het vriest. Doe je handschoenen ___!", ["aan", "om", "in"], 0, "It's freezing. Put your gloves on!", ("handschoenen aandoen.", "aan.")),
      CH("Mijn buurvrouw draagt een blauwe hoofddoek ___ haar hoofd.", ["om", "in", "aan"], 0, "My neighbor wears a blue headscarf.", ("om je hoofd.", "around.")),
      CH("De zon schijnt. Ik zet een hoed ___.", ["op", "om", "in"], 0, "The sun is shining. I put on a hat.", ("een hoed op.", "op."))]),
    spell([("muts", "knit hat"), ("sjaal", "scarf"), ("bril", "glasses"), ("ring", "ring"), ("ketting", "necklace"), ("horloge", "watch")]),
    say([("Say you wear glasses.", "Ik heb een bril."), ("Tell a child to put on a hat.", "Doe je muts op!"),
         ("Say you wear a watch.", "Ik draag een horloge.")]),
  ])

# ---------------------------------------------------------------- 6.8
lessons["t6-08"] = dict(number="6.8", nl="De rok is kapot", en="Returning something broken",
  goals=["Say what's wrong: Er zit een gat in. Hij is kapot.", "Ask to exchange: Kan ik hem ruilen?", "Use even, jammer, dezelfde and een ogenblik"],
  sections=[
    vocab([V("kapot", "broken · torn", "kah-POT"), V("het gat", "the hole", "ut KHAHT"), V("ruilen · ik ruil", "to exchange · to swap · I exchange", "ROW-luh · ik ROWL"),
           V("werken · ik werk", "to work · I work", "VER-kuh · ik VERK"), V("sturen · ik stuur", "to send · I send", "STEW-ruh · ik STEWR"),
           V("dezelfde", "the same", "duh-ZELF-duh"), V("even", "for a moment · just", "AY-vuh"), V("jammer", "a pity · too bad", "YAHM-mur"),
           V("wel", "(stresses yes: does · is)", "VEL"), V("heel", "whole · not broken", "HAYL", "also: very"), V("meenemen · ik neem … mee", "to take along · I take along", "MAY-nay-muh · ik NAYM … MAY"),
           V("Een ogenblik, alstublieft.", "Just a moment, please.", "un OH-khun-blik ahl-stew-BLEEFT")]),
    text("Pieter in de winkel", "Pieter at the store", [
      L("Pieter heeft gisteren een trui gekocht. Thuis ziet hij een gat in de mouw.", "Pieter bought a sweater yesterday. At home he sees a hole in the sleeve."),
      L("Hij neemt de trui en de bon mee naar de winkel.", "He takes the sweater and the receipt back to the store."),
      L("Goedemorgen. Deze trui is kapot. Er zit een gat in. Kan ik hem ruilen?", "Good morning. This sweater is damaged. There's a hole in it. Can I exchange it?", "Pieter"),
      L("O, wat vervelend. Heeft u de bon? … Ja. Een ogenblik, alstublieft. Ik kijk even.", "Oh, how annoying. Do you have the receipt? … Yes. Just a moment, please. I'll have a look.", "medewerker"),
      L("Ik heb dezelfde trui nog in maat L, maar alleen in het grijs. Groen is op.", "I still have the same sweater in size L, but only in gray. Green is sold out.", "medewerker"),
      L("Jammer, ik vind groen mooier. Kan ik ook mijn geld terugkrijgen?", "Too bad, I like green better. Can I get my money back too?", "Pieter"),
      L("Dat kan wel. Of ik kijk even in onze andere winkel. Dan sturen ze een groene naar u.", "That's possible. Or I'll have a quick look at our other store. Then they'll send you a green one.", "medewerker"),
      L("Ja, graag! Dan wacht ik.", "Yes, please! Then I'll wait.", "Pieter")]),
    info("Kapot of heel?", "Broken or whole", paragraphs=[
      "kapot = broken, torn, not working: De telefoon is kapot. De rok is kapot. The opposite is heel: De rok is weer heel.",
      "Er zit een gat in = There's a hole in it.",
      "even softens a request: Ik kijk even. Mag ik even …? It makes things sound quick and friendly.",
      "wel answers 'no' with 'yes it is/does': Dat kan niet. — Dat kan wél! Also: Het kan wel (it is possible).",
      "Always keep the receipt (de bon) if you might want to exchange something. Many shops exchange with the receipt — ask the shop what its rules are.",
      "meenemen splits: Ik neem de bon mee. Neem je de trui mee?"],
      examples=[("Mijn fiets is kapot.", "My bike is broken."), ("Kan ik deze broek ruilen?", "Can I exchange these pants?"), ("Wat jammer!", "What a pity!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De trui van Pieter heeft een gat.", True, "Pieter's sweater has a hole.", "Ja, in de mouw.", "Yes, in the sleeve."),
      TF("Pieter heeft de bon niet.", False, "Pieter doesn't have the receipt.", "Nee, hij neemt de bon mee.", "He brings it."),
      TF("In de winkel is de trui er nog in het groen.", False, "The shop still has the sweater in green.", "Nee, alleen in het grijs.", "No, only gray."),
      TF("Pieter vindt groen mooier dan grijs.", True, "Pieter likes green better than gray.", "Ja.", "Yes."),
      TF("Pieter neemt de grijze trui mee.", False, "Pieter takes the gray sweater.", "Nee, hij wacht op een groene.", "No, he waits for a green one.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik kan niet bellen. Mijn telefoon is …", ["kapot", "heel", "even"], 0, "I can't call. My phone is …", ("kapot = broken.", "broken.")),
      CH("De broek is te klein. Ik wil hem …", ["ruilen", "sturen", "werken"], 0, "The pants are too small. I want to exchange them.", ("ruilen = exchange.", "exchange.")),
      CH("Er zit een ___ in mijn sok.", ["gat", "bon", "ogenblik"], 0, "There's a hole in my sock.", ("een gat = a hole.", "a hole.")),
      CH("Ik ___ een kaart naar mijn oma.", ["stuur", "ruil", "werk"], 0, "I'm sending a card to my grandma.", ("sturen = send.", "send.")),
      CH("Jij hebt een blauwe tas en ik ook! We hebben ___ tas.", ["dezelfde", "jammer", "even"], 0, "You have a blue bag and so do I! We have the same bag.", ("dezelfde = the same.", "the same.")),
      CH("Je kunt niet komen? Wat …!", ["jammer", "heel", "kapot"], 0, "You can't come? What a pity!", ("jammer = a pity.", "a pity.")),
      CH("Mijn zus ___ in een ziekenhuis.", ["werkt", "ruilt", "stuurt"], 0, "My sister works at a hospital.", ("werken = to work.", "work.")),
      CH("Wacht ___, ik kom eraan!", ["even", "jammer", "heel"], 0, "Wait a moment, I'm coming!", ("even = for a moment.", "a moment."))]),
    conj([("Ik ___ de schoenen.", "ruilen", "ruil", "I'm exchanging the shoes.", "ik → ruil", "ik → ruil"),
          ("De winkel ___ de jas naar mijn huis.", "sturen", "stuurt", "The store sends the coat to my house.", "de winkel = hij → stuur + t", "it → stuurt"),
          ("Hij ___ een paraplu mee.", "meenemen", "neemt", "He takes an umbrella along.", "hij neemt … mee", "neemt … mee"),
          ("Wij ___ in de winkel.", "werken", "werken", "We work in the shop.", "wij → werken", "wij → werken")]),
    order([(["kan", "ik", "deze", "trui", "ruilen"], "Kan ik deze trui ruilen?", "Can I exchange this sweater?"),
           (["er", "zit", "een", "gat", "in"], "Er zit een gat in.", "There's a hole in it."),
           (["ik", "neem", "de", "bon", "mee"], "Ik neem de bon mee.", "I'm bringing the receipt.")]),
    say([("Say the skirt is torn.", "De rok is kapot."), ("Ask if you can exchange it.", "Kan ik hem ruilen?"),
         ("Say: what a pity!", "Wat jammer!")]),
  ])

# ---------------------------------------------------------------- 6.9
lessons["t6-09"] = dict(number="6.9", nl="Ik wil, jij wil, hij wil, wij willen", en="The verb willen (to want)",
  goals=["Use every form of willen", "Know: jij wil or jij wilt (both fine), u wilt, hij wil — no t!", "Put the second verb at the end: Ik wil een jas kopen"],
  sections=[
    vocab([V("willen · ik wil", "to want · I want", "VIL-luh · ik VIL"), V("Wat wil je?", "What do you want?", "vaht VIL yuh"), V("graag", "gladly · (like to)", "KHRAAHKH")]),
    info("willen", "The verb willen", tableNl=True, table=[["willen", ""], ["ik", "wil"], ["jij · je", "wil / wilt"], ["vraag · question", "wil jij?"], ["u", "wilt"], ["hij · zij · het", "wil"], ["wij · jullie · zij", "willen"]], paragraphs=[
      "willen is irregular, like zijn, hebben, komen and gaan.",
      "hij/zij wil: NO t! Hij wil een nieuwe fiets.",
      "jij: both jij wil and jij wilt are correct. In a question: Wil jij …?  u: always wilt — Wilt u de bon?",
      "With a second verb, that verb goes to the end: Ik wil een jas kopen. Wij willen morgen naar de markt gaan.",
      "Ik wil … can sound blunt in a shop. Ik wil graag … or Mag ik … is friendlier."],
      examples=[("Ik wil graag een kopje thee.", "I'd like a cup of tea."), ("Hij wil niet mee.", "He doesn't want to come along."), ("Wilt u nog iets?", "Would you like anything else?")]),
    text("Een berichtje van Bo", "A text from Bo", [
      L("Hoi Tim! Ik wil zaterdag naar de stad. Ik wil een nieuwe winterjas kopen. Wil jij mee?", "Hi Tim! I want to go downtown on Saturday. I want to buy a new winter coat. Do you want to come along?", "Bo"),
      L("Ja, leuk! Mijn zus wil ook mee. Ze wil schoenen kijken.", "Yes, fun! My sister wants to come too. She wants to look at shoes.", "Tim"),
      L("Super. Willen jullie daarna ook pannenkoeken eten?", "Great. Do you two want to eat pancakes afterwards too?", "Bo"),
      L("Natuurlijk willen we dat! 😄", "Of course we do!", "Tim")]),
    choice("Is de zin goed of fout?", "Is the sentence right or wrong?", [
      CH("Hij wilt een kopje koffie.", GF, 1, "He wants a cup of coffee.", ("Fout: hij wil — zonder t.", "Wrong: hij wil, no t.")),
      CH("Wij willen naar huis.", GF, 0, "We want to go home.", ("Goed: wij willen.", "Right.")),
      CH("Wilt u de bon?", GF, 0, "Would you like the receipt?", ("Goed: u wilt.", "Right.")),
      CH("Jullie wil een ijsje.", GF, 1, "You (all) want an ice cream.", ("Fout: jullie willen.", "Wrong: jullie willen.")),
      CH("Ik wil morgen kleren kopen.", GF, 0, "I want to buy clothes tomorrow.", ("Goed: kopen aan het eind.", "Right: kopen at the end.")),
      CH("Ik wil kopen een jas.", GF, 1, "I want to buy a coat.", ("Fout: Ik wil een jas kopen.", "Wrong: the 2nd verb goes last.")),
      CH("Jij wilt een nieuwe tas.", GF, 0, "You want a new bag.", ("Goed: jij wil of jij wilt.", "Right: both forms are OK.")),
      CH("Mijn ouders wil een hond.", GF, 1, "My parents want a dog.", ("Fout: mijn ouders = zij → willen.", "Wrong: they → willen."))]),
    conj([("Ik ___ een nieuwe trui.", "willen", "wil", "I want a new sweater.", "ik → wil", "ik → wil"),
          ("Lieke ___ naar het feest.", "willen", "wil", "Lieke wants to go to the party.", "Lieke = zij → wil (geen t!)", "she → wil (no t!)"),
          ("___ u iets drinken?", "willen", "Wilt", "Would you like something to drink?", "u → wilt", "u → wilt"),
          ("Wij ___ graag helpen.", "willen", "willen", "We'd like to help.", "wij → willen", "wij → willen"),
          ("___ jij thee of koffie?", "willen", "Wil", "Do you want tea or coffee?", "Vraag: wil jij.", "wil jij?"),
          ("De kinderen ___ buiten spelen.", "willen", "willen", "The children want to play outside.", "zij → willen", "they → willen")]),
    order([(["ik", "wil", "een", "jas", "kopen"], "Ik wil een jas kopen.", "I want to buy a coat."),
           (["wil", "jij", "mee"], "Wil jij mee?", "Do you want to come along?"),
           (["hij", "wil", "niet", "naar", "school"], "Hij wil niet naar school.", "He doesn't want to go to school.")]),
    say([("Say you'd like a cup of tea.", "Ik wil graag een kopje thee."), ("Ask a friend if they want to come along.", "Wil je mee?"),
         ("Say what you want to buy.", "Ik wil nieuwe schoenen kopen.")]),
  ])

# ---------------------------------------------------------------- 6.10
lessons["t6-10"] = dict(number="6.10", nl="De tijd", en="Time: hours, minutes and parts of the day",
  goals=["Know the words: het uur, de minuut, de seconde, het kwartier, het half uur", "Know the parts of the day: de ochtend, de middag, de avond, de nacht", "Ask the time: Hoe laat is het?"],
  sections=[
    vocab([V("de tijd", "the time", "duh TEYT"), V("de klok", "the clock", "duh KLOK"), V("het uur", "the hour · o'clock", "ut EWR"),
           V("het half uur", "half an hour", "ut HAHLF ewr"), V("het kwartier", "the quarter of an hour", "ut kvahr-TEER"), V("de minuut", "the minute", "duh mee-NEWT"),
           V("de seconde", "the second", "duh suh-KON-duh"), V("de ochtend", "the morning", "duh OKH-tunt"), V("de middag", "the afternoon", "duh MID-dahkh"),
           V("de avond", "the evening", "duh AAH-vont"), V("de nacht", "the night", "duh NAHKHT"), V("'s nachts", "at night", "SNAHKHTS"),
           V("duren · het duurt", "to last · it takes", "DEW-ruh · ut DEWRT"), V("Hoe laat is het?", "What time is it?", "hoo LAAHT is ut")]),
    info("Het uur, de minuut, de seconde", "Units of time", paragraphs=[
      "60 minuten = een uur. 30 minuten = een half uur. 15 minuten = een kwartier (a quarter of an hour). 60 seconden = een minuut.",
      "Hoe laat is het? = What time is it? Het is acht uur. Note: Dutch says uur after the number, never 'uren': drie uur.",
      "Dutch timetables, shops and appointments use the 24-hour clock: 20:00 = 8 PM. Often written with a dot: 20.00 uur. The clocks next to each time show the 12-hour version.",
      "In speech people often use the 12-hour clock and add the part of the day: 7:00 = zeven uur 's ochtends, 19:00 = zeven uur 's avonds.",
      "duren = to last: De les duurt een uur. Hoe lang duurt de film?"],
      examples=[("Het is elf uur.", "It's eleven o'clock."), ("De film duurt anderhalf uur.", "The movie lasts an hour and a half."), ("Ik ben er over een kwartier.", "I'll be there in a quarter of an hour.")]),
    info("De dag", "The parts of the day", paragraphs=[
      "De ochtend: from 6:00 to 12:00. Ik ontbijt om 9:00 — negen uur 's ochtends.",
      "De middag: from 12:00 to 18:00. De school is uit om 16:00 — vier uur 's middags.",
      "De avond: from 18:00 to midnight. Ik kijk tv om 20:00 — acht uur 's avonds.",
      "De nacht: from midnight to 6:00. Om 4:00 slaapt iedereen — vier uur 's nachts.",
      "Careful: de middag is the whole afternoon, not just noon. 12:00 is 'twaalf uur 's middags'."]),
    text("Hoe laat?", "What time?", [
      L("Lieke, hoe laat is het?", "Lieke, what time is it?", "Bo"), L("Het is kwart voor negen. Waarom?", "It's quarter to nine. Why?", "Lieke"),
      L("De film begint om negen uur!", "The movie starts at nine!", "Bo"), L("Nog vijftien minuten. Dat is genoeg.", "Fifteen more minutes. That's enough.", "Lieke"),
      L("Hoe lang duurt de film?", "How long is the movie?", "Bo"), L("Twee uur. Om elf uur 's avonds zijn we klaar.", "Two hours. We'll be done at eleven at night.", "Lieke")]),
    choice("Kies het goede antwoord", "Choose the right answer", [
      CH("Hoeveel minuten heeft een kwartier?", ["vijftien", "dertig", "zestig"], 0, "How many minutes in a quarter of an hour?", ("15 minuten.", "15 minutes.")),
      CH("Hoeveel minuten heeft een half uur?", ["vijftien", "dertig", "zestig"], 1, "How many minutes in half an hour?", ("30 minuten.", "30 minutes.")),
      CH("Hoeveel seconden heeft een minuut?", ["zestig", "honderd", "twaalf"], 0, "How many seconds in a minute?", ("60 seconden.", "60 seconds.")),
      CH("Het is 21:00. Is het ochtend, middag, avond of nacht?", ["de ochtend", "de middag", "de avond", "de nacht"], 2, None, ("21:00 = negen uur 's avonds.", "9 PM: evening.")),
      CH("Het is 3:00. Is het ochtend, middag, avond of nacht?", ["de ochtend", "de middag", "de avond", "de nacht"], 3, None, ("3:00 = drie uur 's nachts.", "3 AM: night.")),
      CH("Het is 10:00. Is het ochtend, middag, avond of nacht?", ["de ochtend", "de middag", "de avond", "de nacht"], 0, None, ("10:00 = tien uur 's ochtends.", "10 AM: morning.")),
      CH("Het is 15:00. Is het ochtend, middag, avond of nacht?", ["de ochtend", "de middag", "de avond", "de nacht"], 1, None, ("15:00 = drie uur 's middags.", "3 PM: afternoon.")),
      CH("Het is 0:00. Hoe heet dat ook?", ["middernacht", "de middag", "de ochtend"], 0, None, ("0:00 = middernacht (twaalf uur 's nachts).", "Midnight."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik kijk op de ___. Het is vier uur.", ["klok", "tijd", "nacht"], 0, "I look at the clock. It's four o'clock.", ("de klok.", "the clock.")),
      CH("De les ___ twee uur.", ["duurt", "laat", "klok"], 0, "The class lasts two hours.", ("duren.", "lasts.")),
      CH("Hoe ___ is het? — Zes uur.", ["laat", "lang", "tijd"], 0, "What time is it? — Six o'clock.", ("Hoe laat is het?", "What time?")),
      CH("Ik slaap ___.", ["'s nachts", "de middag", "het kwartier"], 0, "I sleep at night.", ("'s nachts.", "at night.")),
      CH("Ik heb geen ___. Ik moet naar mijn werk!", ["tijd", "klok", "uur"], 0, "I don't have time. I have to go to work!", ("tijd = time.", "time."))]),
    listen("Welke tijd hoor je?", "Which time do you hear?", [
      ("zeven uur 's avonds", ["7:00", "19:00", "17:00"], 1), ("twee uur 's nachts", ["2:00", "14:00", "12:00"], 0), ("tien uur 's ochtends", ["10:00", "22:00", "12:00"], 0),
      ("vier uur 's middags", ["4:00", "14:00", "16:00"], 2), ("elf uur 's avonds", ["11:00", "23:00", "21:00"], 1)]),
    say([("Ask what time it is.", "Hoe laat is het?"), ("Say it's eight in the morning.", "Het is acht uur 's ochtends."),
         ("Say the class lasts one hour.", "De les duurt een uur.")]),
  ])

# ---------------------------------------------------------------- 6.11
lessons["t6-11"] = dict(number="6.11", nl="Is de winkel open?", en="Opening hours and shopping online",
  goals=["Read opening hours: maandag 12:00–18:00, zondag gesloten", "Use open, dicht and gesloten", "Talk about buying online: bestellen, brengen, ophalen"],
  sections=[
    vocab([V("open", "open", "OH-pun"), V("dicht · gesloten", "closed", "DIKHT · khuh-SLOH-tuh"), V("de openingstijden", "the opening hours", "duh OH-puh-nings-tey-duh"),
           V("de feestdag · de feestdagen", "the (public) holiday", "duh FAYST-dahkh · duh FAYST-daah-khuh"), V("behalve", "except", "buh-HAHL-vuh"),
           V("toch", "still · anyway", "TOKH"), V("online", "online", "ON-line"), V("bestellen · ik bestel", "to order · I order", "buh-STEL-luh · ik buh-STEL"),
           V("brengen · ik breng", "to bring · to deliver · I bring", "BRENG-uh · ik BRENG"), V("ophalen · ik haal … op", "to pick up · I pick up", "OP-haah-luh · ik HAAHL … OP"),
           V("de spullen", "the stuff · the things", "duh SPUHL-luh")]),
    text("Sportwinkel Snel", "Snel sports shop", [
      L("Openingstijden Sportwinkel Snel", "Opening hours Snel sports shop"),
      L("maandag 11:00–18:00 · dinsdag t/m zaterdag 9:00–17:30 · vrijdag koopavond tot 21:00 · zondag 12:00–17:00", "Monday 11 AM–6 PM · Tuesday through Saturday 9 AM–5:30 PM · Friday late shopping until 9 PM · Sunday noon–5 PM"),
      L("Alle feestdagen dicht, behalve Tweede Paasdag.", "Closed on all public holidays, except Easter Monday."),
      L("Te laat? Onze webshop is nooit dicht.", "Too late? Our web shop never closes."),
      L("De bezorger brengt uw pakje binnen twee dagen. Liever zelf ophalen? Dat kan gratis in de winkel.", "The courier delivers your package within two days. Rather pick it up yourself? You can, for free, in the shop.")],
      "t/m = tot en met = up to and including. de bezorger = the delivery person. het pakje = the package."),
    info("Wanneer zijn winkels open?", "When are shops open?", paragraphs=[
      "By law, Dutch shops may be open on weekdays and Saturday between 6:00 and 22:00. Most shops are open roughly 9:00–18:00; supermarkets often longer.",
      "Sunday: it depends on the town (de gemeente). In many cities shops are open on Sunday afternoon; in some towns they stay closed.",
      "Many towns have one evening for late shopping (de koopavond), often Thursday or Friday until 21:00.",
      "Shops are often closed on Monday morning and on holidays like Eerste Kerstdag (December 25). Check the opening hours on the door or online.",
      "dicht and gesloten both mean closed. behalve = except: Elke dag open, behalve op zondag. toch = still/anyway: Het regent, maar ik ga toch."],
      examples=[("De winkel is open van 9:00 tot 18:00.", "The shop is open from 9 to 6."), ("Op zondag is de bakker dicht.", "On Sunday the bakery is closed."), ("Ik bestel het online.", "I'll order it online.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Op maandag gaat de winkel om 11:00 open.", True, "On Monday the shop opens at 11:00.", "Ja: maandag 11:00–18:00.", "Yes."),
      TF("Op zondag is de winkel dicht.", False, "The shop is closed on Sunday.", "Nee, zondag 12:00–17:00 open.", "No, open noon to 5."),
      TF("Op vrijdag kun je tot 21:00 winkelen.", True, "On Friday you can shop until 21:00.", "Ja, koopavond.", "Yes, late shopping."),
      TF("Op zaterdag gaat de winkel om 18:00 dicht.", False, "On Saturday the shop closes at 18:00.", "Nee, om 17:30.", "No, at 17:30."),
      TF("De webshop is altijd open.", True, "The web shop is always open.", "Ja, nooit dicht.", "Yes, never closed."),
      TF("Ophalen in de winkel kost geld.", False, "Picking up in the shop costs money.", "Nee, het is gratis.", "No, it's free.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Kan ik vanavond nog brood kopen? — Nee, de bakker is al …", ["dicht", "open", "online"], 0, "Can I still buy bread tonight? — No, the bakery is already closed.", ("dicht = closed.", "closed.")),
      CH("Ik heb geen tijd voor de winkel. Ik ___ de schoenen online.", ["bestel", "breng", "haal"], 0, "I don't have time for the shop. I order the shoes online.", ("bestellen = to order.", "order.")),
      CH("De supermarkt is elke dag open, ___ op Eerste Kerstdag.", ["behalve", "toch", "dicht"], 0, "The supermarket is open every day, except on Christmas Day.", ("behalve = except.", "except.")),
      CH("De jas is duur, maar ik koop hem …", ["toch", "behalve", "gesloten"], 0, "The coat is expensive, but I'm buying it anyway.", ("toch = anyway.", "anyway.")),
      CH("Ik ___ mijn pakje op bij de supermarkt.", ["haal", "bestel", "breng"], 0, "I pick up my package at the supermarket.", ("ophalen: ik haal … op.", "pick up.")),
      CH("Mijn kamer is vol. Ik heb te veel …", ["spullen", "feestdagen", "openingstijden"], 0, "My room is full. I have too much stuff.", ("de spullen = stuff.", "stuff.")),
      CH("Koningsdag is een …", ["feestdag", "openingstijd", "spul"], 0, "King's Day is a holiday.", ("een feestdag.", "a holiday."))]),
    conj([("Ik ___ een nieuwe telefoon.", "bestellen", "bestel", "I'm ordering a new phone.", "ik → bestel", "ik → bestel"),
          ("De postbode ___ het pakje.", "brengen", "brengt", "The mail carrier brings the package.", "hij → breng + t", "he → brengt"),
          ("Wij ___ de kinderen om 15:00 op.", "ophalen", "halen", "We pick up the children at 15:00.", "wij halen … op", "wij halen … op"),
          ("___ jij de spullen op?", "ophalen", "Haal", "Are you picking up the things?", "Vraag: haal jij … op?", "haal jij … op?")]),
    order([(["is", "de", "winkel", "op", "zondag", "open"], "Is de winkel op zondag open?", "Is the shop open on Sunday?"),
           (["wat", "zijn", "de", "openingstijden"], "Wat zijn de openingstijden?", "What are the opening hours?"),
           (["ik", "haal", "het", "morgen", "op"], "Ik haal het morgen op.", "I'll pick it up tomorrow.")]),
    say([("Ask what the opening hours are.", "Wat zijn de openingstijden?"), ("Ask if the shop is open on Sunday.", "Is de winkel op zondag open?"),
         ("Say you'll order it online.", "Ik bestel het online.")]),
  ])

# ---------------------------------------------------------------- 6.12
def T(t, opts, a, why_nl, why_en): return CH(f"Het is {t}. Hoe zeg je het?", opts, a, None, (why_nl, why_en))
lessons["t6-12"] = dict(number="6.12", nl="Hoe laat is het? (1)", en="Telling time (1): over, voor and kwart",
  goals=["Say the time with over and voor: vijf over twee, tien voor drie", "Use kwart over and kwart voor", "Understand that in speech Dutch uses 12-hour times"],
  sections=[
    vocab([V("over", "past (after the hour)", "OH-vur"), V("voor", "to (before the hour)", "VOHR"), V("kwart over", "quarter past", "KVAHRT OH-vur"),
           V("kwart voor", "quarter to", "KVAHRT VOHR"), V("precies", "exactly", "pruh-SEES")]),
    info("Over en voor", "Past and to", paragraphs=[
      "Up to a quarter past the hour, count minutes OVER (past) the hour: 18:05 = vijf over zes. 18:15 = kwart over zes.",
      "From a quarter to, count minutes VOOR (to) the NEXT hour: 18:45 = kwart voor zeven. 18:55 = vijf voor zeven.",
      "The minutes in between (:20 to :40) use half — that's 6.15. Wait for it, it's tricky!",
      "In speech, Dutch uses the 12-hour clock: 18:10 is 'tien over zes', not 'tien over achttien'. Add 's avonds if it's not clear.",
      "Hoe laat is het? — Het is precies drie uur. (exactly three)"],
      table=[["tijd · time", "zo zeg je het · you say"], ["18:00", "zes uur"], ["18:05", "vijf over zes"], ["18:10", "tien over zes"], ["18:15", "kwart over zes"],
             ["18:45", "kwart voor zeven"], ["18:50", "tien voor zeven"], ["18:55", "vijf voor zeven"]], tableNl=True),
    choice("Hoe zeg je het?", "How do you say it?", [
      T("9:05", ["vijf over negen", "vijf voor negen", "negen over vijf"], 0, "5 minuten na negen: vijf over negen.", "Five past nine."),
      T("16:15", ["kwart voor vier", "kwart over vier", "kwart over zestien"], 1, "kwart over vier (16 = vier uur 's middags).", "Quarter past four."),
      T("7:50", ["tien over acht", "tien voor acht", "tien voor zeven"], 1, "10 minuten voor acht.", "Ten to eight."),
      T("11:45", ["kwart voor twaalf", "kwart over elf", "kwart voor elf"], 0, "15 minuten voor twaalf.", "Quarter to twelve."),
      T("20:10", ["tien over acht", "tien voor acht", "tien over twintig"], 0, "20:00 = acht uur 's avonds: tien over acht.", "Ten past eight."),
      T("5:55", ["vijf voor zes", "vijf over vijf", "vijf voor vijf"], 0, "5 minuten voor zes.", "Five to six."),
      T("13:00", ["één uur", "dertien uur", "kwart over één"], 0, "13:00 = één uur 's middags.", "One o'clock.")]),
    choice("Waar of niet waar?", "True or not true?", [
      CH("Het is 18:50. 'Het is tien over zes.'", ["waar", "niet waar"], 1, None, ("Niet waar: tien voor zeven.", "Not true: ten to seven.")),
      CH("Het is 10:15. 'Het is kwart over tien.'", ["waar", "niet waar"], 0, None, ("Waar.", "True.")),
      CH("Het is 22:45. 'Het is kwart over elf.'", ["waar", "niet waar"], 1, None, ("Niet waar: kwart voor elf.", "Not true: quarter to eleven.")),
      CH("Het is 3:05. 'Het is vijf over drie.'", ["waar", "niet waar"], 0, None, ("Waar.", "True.")),
      CH("Het is 12:55. 'Het is vijf voor één.'", ["waar", "niet waar"], 0, None, ("Waar.", "True."))]),
    listen("Welke tijd hoor je?", "Which time do you hear?", [
      ("kwart over drie", ["3:15", "3:45", "2:45"], 0), ("tien voor vijf", ["5:10", "4:50", "5:50"], 1), ("vijf over elf", ["11:05", "10:55", "5:11"], 0),
      ("kwart voor negen", ["9:15", "8:45", "9:45"], 1), ("tien over zeven", ["7:10", "6:50", "10:07"], 0)]),
    order([(["het", "is", "kwart", "over", "acht"], "Het is kwart over acht.", "It's quarter past eight."),
           (["hoe", "laat", "begint", "de", "les"], "Hoe laat begint de les?", "What time does class start?"),
           (["de", "bus", "komt", "om", "tien", "voor", "negen"], "De bus komt om tien voor negen.", "The bus comes at ten to nine.")]),
    say([("Say it's quarter past three.", "Het is kwart over drie."), ("Say it's ten to six.", "Het is tien voor zes."),
         ("Ask what time it is.", "Hoe laat is het?")]),
  ])

# ---------------------------------------------------------------- 6.13
lessons["t6-13"] = dict(number="6.13", nl="Duizend, miljoen, miljard", en="Big numbers",
  goals=["Count in hundreds and thousands: honderd, tweehonderd, duizend", "Say years and prices: negentienhonderd, vijftienhonderd euro", "Use ongeveer (about) and precies (exactly)"],
  sections=[
    vocab([V("honderd", "a hundred", "HON-durt"), V("duizend", "a thousand", "DOW-zunt"), V("miljoen", "a million", "mil-YOON"), V("miljard", "a billion", "mil-YAHRT"),
           V("het getal · de getallen", "the number · the numbers", "ut khuh-TAHL · duh khuh-TAHL-luh"), V("ongeveer", "about · approximately", "on-khuh-VAYR"),
           V("precies", "exactly", "pruh-SEES")]),
    info("Grote getallen", "Big numbers", paragraphs=[
      "100 honderd (not 'een honderd'), 103 honderddrie, 140 honderdveertig, 135 honderdvijfendertig, 300 driehonderd, 750 zevenhonderdvijftig.",
      "1.000 duizend, 3.000 drieduizend, 20.000 twintigduizend, 600.000 zeshonderdduizend, 1.000.000 een miljoen, 1.000.000.000 een miljard.",
      "Numbers are written as one long word: 365 = driehonderdvijfenzestig.",
      "Dutch writes a DOT for thousands and a COMMA for decimals — the opposite of English: 2.500 = two thousand five hundred; € 3,50 = three euros fifty.",
      "1.100 to 1.900 and years are often said in hundreds: 1.200 = twaalfhonderd; the year 1984 = negentienhonderdvierentachtig; 2026 = tweeduizendzesentwintig.",
      "ongeveer = about: Het concert duurt ongeveer twee uur. precies = exactly: Het kost precies € 20,-."],
      examples=[("De fiets kost vierhonderd euro.", "The bike costs four hundred euros."), ("Ik ben geboren in negentienhonderdnegentig.", "I was born in 1990."), ("Het is ongeveer duizend kilometer.", "It's about a thousand kilometers.")]),
    choice("Kies het goede getal", "Choose the right number", [
      CH("driehonderd", ["30", "300", "3.000"], 1, None, ("drie × honderd = 300.", "300.")), CH("tweeduizend", ["200", "2.000", "20.000"], 1, None, ("2.000.", "2,000.")),
      CH("honderdzeventien", ["107", "117", "170"], 1, None, ("100 + 17 = 117.", "117.")), CH("vijfhonderdtachtig", ["580", "518", "508"], 0, None, ("500 + 80.", "580.")),
      CH("twaalfhonderd", ["120", "1.200", "12.000"], 1, None, ("12 × 100 = 1.200.", "1,200.")), CH("veertigduizend", ["4.000", "40.000", "400.000"], 1, None, ("40 × 1.000.", "40,000.")),
      CH("drie miljoen", ["3.000", "3.000.000", "3.000.000.000"], 1, None, ("miljoen = 1.000.000.", "million.")),
      CH("negenhonderdnegenennegentig", ["999", "990", "909"], 0, None, ("900 + 99.", "999."))]),
    choice("Hoe zeg je het?", "How do you say it?", [
      CH("250", ["tweehonderdvijftig", "vijftigtweehonderd", "tweevijftig"], 0, None, ("twee-honderd-vijftig.", "two hundred fifty.")),
      CH("€ 1.800", ["achttienhonderd euro", "honderdtachtig euro", "achttien euro"], 0, None, ("1.800 = achttienhonderd (of duizend achthonderd).", "1,800.")),
      CH("1999 (het jaar)", ["negentienhonderdnegenennegentig", "duizend negenhonderd negen", "negentien negen negen"], 0, None, ("Jaren zeg je in honderden.", "Years in hundreds.")),
      CH("€ 2,75", ["twee euro vijfenzeventig", "tweeduizend vijfenzeventig", "tweehonderd vijfenzeventig"], 0, None, ("De komma = decimalen: € 2,75.", "Comma = decimals."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("De reis duurt 58 minuten. Dat is ___ een uur.", ["ongeveer", "precies", "getal"], 0, "The trip takes 58 minutes. That's about an hour.", ("ongeveer = about.", "about.")),
      CH("De tas kost € 30,00. Dat is ___ dertig euro.", ["precies", "ongeveer", "miljard"], 0, "The bag costs €30.00. That's exactly thirty euros.", ("precies = exactly.", "exactly.")),
      CH("7 is een …", ["getal", "miljoen", "precies"], 0, "7 is a …", ("het getal = number.", "number.")),
      CH("Duizend keer duizend is een …", ["miljoen", "miljard", "honderd"], 0, "A thousand times a thousand is a …", ("1.000 × 1.000 = 1.000.000.", "million."))]),
    listen("Welk getal hoor je?", "Which number do you hear?", [
      ("honderdvijftig", ["115", "150", "1.500"], 1), ("drieduizend", ["300", "3.000", "30.000"], 1), ("zeshonderdtwintig", ["620", "602", "6.020"], 0),
      ("tweeënhalf miljoen", ["2.500", "250.000", "2.500.000"], 2), ("negentienhonderd", ["900", "1.900", "19.000"], 1)]),
    say([("Say how much your phone cost, e.g. €400.", "Mijn telefoon kost vierhonderd euro."), ("Say the year you were born.", "Ik ben geboren in negentienhonderdvijfennegentig."),
         ("Say it's about a thousand euros.", "Het is ongeveer duizend euro.")]),
  ])

# ---------------------------------------------------------------- 6.14
lessons["t6-14"] = dict(number="6.14", nl="Kleren wassen", en="Doing the laundry",
  goals=["Talk about laundry: wassen, ophangen, droog, schoon, vies", "Read the temperature: op dertig graden", "Use zelf, alles, apart and meteen"],
  sections=[
    vocab([V("wassen · ik was", "to wash · I wash", "VAHS-suh · ik VAHS"), V("de wasmachine", "the washing machine", "duh VAHS-mah-shee-nuh"), V("vies", "dirty", "VEES"),
           V("schoon", "clean", "SKHOHN"), V("donker · donkere", "dark", "DON-kur · DON-kuh-ruh"), V("licht · wit", "light · white", "LIKHT · VIT"),
           V("de graad · de graden", "the degree · degrees", "duh KHRAAHT · duh KHRAAH-duh"), V("ophangen · ik hang … op", "to hang up · I hang up", "OP-hahng-uh · ik HAHNG … OP"),
           V("droog", "dry", "DROHKH"), V("nat", "wet", "NAHT"), V("zelf", "(my)self · on your own", "ZELF"), V("alles", "everything", "AHL-lus"),
           V("apart", "separately", "ah-PAHRT"), V("meteen", "right away · immediately", "muh-TAYN")]),
    text("Een roze T-shirt", "A pink T-shirt", [
      L("Noa is vijftien. Ze wast vandaag voor het eerst zelf haar kleren.", "Noa is fifteen. Today she's washing her own clothes for the first time."),
      L("Ze doet alles in de wasmachine: witte T-shirts, een spijkerbroek en haar nieuwe rode trui.", "She puts everything in the washing machine: white T-shirts, jeans and her new red sweater."),
      L("Ze draait de knop op zestig graden. Warm is goed, denkt ze.", "She turns the dial to sixty degrees. Hot is good, she thinks."),
      L("Na twee uur haalt ze de was eruit. Help! Haar witte T-shirts zijn roze!", "After two hours she takes the laundry out. Help! Her white T-shirts are pink!"),
      L("Mama lacht. 'Rode en witte kleren was je apart, Noa. En die trui op dertig graden.'", "Mom laughs. 'You wash red and white clothes separately, Noa. And that sweater at thirty degrees.'"),
      L("'En nu?' 'Hang alles meteen op. Morgen is het droog. Roze is ook mooi!'", "'And now?' 'Hang everything up right away. It'll be dry tomorrow. Pink is nice too!'")]),
    info("Op veertig graden", "Laundry tips", paragraphs=[
      "Dutch washing machines use Celsius: 30 °C (86 °F) for colors, 40 °C (104 °F) for most clothes, 60 °C (140 °F) for towels and sheets. Op dertig graden = at thirty degrees.",
      "Many Dutch homes have no dryer: people hang their laundry up (ophangen) on a drying rack (het droogrek) or a line.",
      "ophangen splits: Ik hang de was op.",
      "zelf = myself/yourself: Ik doe het zelf. alles = everything. apart = separately. meteen = right away.",
      "vies ↔ schoon (dirty ↔ clean), nat ↔ droog (wet ↔ dry), donker ↔ licht (dark ↔ light)."],
      examples=[("Ik was mijn kleren op veertig graden.", "I wash my clothes at forty degrees."), ("Ik hang de was meteen op.", "I hang the laundry up right away."), ("Mijn jas is vies.", "My coat is dirty.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Noa wast vaak zelf haar kleren.", False, "Noa often washes her own clothes.", "Nee, vandaag voor het eerst.", "No, it's her first time."),
      TF("De trui van Noa is rood.", True, "Noa's sweater is red.", "Ja, haar nieuwe rode trui.", "Yes."),
      TF("Noa wast op dertig graden.", False, "Noa washes at thirty degrees.", "Nee, op zestig graden.", "No, sixty."),
      TF("De witte T-shirts zijn nu roze.", True, "The white T-shirts are pink now.", "Ja, door de rode trui.", "Yes, because of the red sweater."),
      TF("Mama is boos.", False, "Mom is angry.", "Nee, ze lacht.", "No, she laughs.")]),
    match("Zoek het tegenovergestelde", "Find the opposite", [["vies", "schoon"], ["nat", "droog"], ["donker", "licht"], ["oud", "nieuw"], ["open", "dicht"], ["vol", "leeg"]],
      "Tap a word, then its opposite."),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Je broek is ___ . Doe hem in de wasmachine.", ["vies", "schoon", "droog"], 0, "Your pants are dirty. Put them in the washing machine.", ("vies → wassen.", "dirty → wash.")),
      CH("Ik ga niet naar de kapper. Ik knip mijn haar …", ["zelf", "apart", "alles"], 0, "I don't go to the hairdresser. I cut my hair myself.", ("zelf = myself.", "myself.")),
      CH("Het regent. De was is nog …", ["nat", "droog", "schoon"], 0, "It's raining. The laundry is still wet.", ("nat = wet.", "wet.")),
      CH("De dokter belt. Ik bel ___ terug.", ["meteen", "apart", "zelf"], 0, "The doctor calls. I call back right away.", ("meteen = right away.", "right away.")),
      CH("Ik heb honger. Ik eet ___ op!", ["alles", "apart", "zelf"], 0, "I'm hungry. I'll eat everything!", ("alles = everything.", "everything.")),
      CH("Mijn kleren zijn nat. Ik hang ze …", ["op", "aan", "mee"], 0, "My clothes are wet. I hang them up.", ("ophangen: ik hang ze op.", "hang up.")),
      CH("Ik was de wollen trui op dertig …", ["graden", "minuten", "keer"], 0, "I wash the wool sweater at thirty degrees.", ("graden.", "degrees."))]),
    conj([("Ik ___ mijn kleren op zaterdag.", "wassen", "was", "I wash my clothes on Saturday.", "ik → was", "ik → was"),
          ("Mijn vader ___ de handdoeken op zestig graden.", "wassen", "wast", "My dad washes the towels at sixty degrees.", "hij → was + t", "he → wast"),
          ("Wij ___ de was buiten op.", "ophangen", "hangen", "We hang the laundry up outside.", "wij hangen … op", "wij hangen … op"),
          ("Zij ___ de jas in de kast.", "hangen", "hangt", "She hangs the coat in the closet.", "zij → hang + t", "she → hangt")]),
    order([(["ik", "was", "de", "handdoeken", "op", "zestig", "graden"], "Ik was de handdoeken op zestig graden.", "I wash the towels at sixty degrees."),
           (["was", "rode", "kleren", "apart"], "Was rode kleren apart.", "Wash red clothes separately."),
           (["is", "de", "was", "al", "droog"], "Is de was al droog?", "Is the laundry dry yet?")]),
    say([("Say your T-shirt is dirty.", "Mijn T-shirt is vies."), ("Say you'll hang the laundry up right away.", "Ik hang de was meteen op."),
         ("Say you do it yourself.", "Ik doe het zelf.")]),
  ])

# ---------------------------------------------------------------- 6.15
lessons["t6-15"] = dict(number="6.15", nl="Hoe laat is het? (2)", en="Telling time (2): half",
  goals=["Say half: 14:30 = half drie (half before three!)", "Say the minutes around half: vijf voor half, tien over half", "Ask and tell the time in a conversation"],
  sections=[
    vocab([V("half", "half (before the next hour)", "HAHLF"), V("voor half", "… to half (before :30)", "vohr HAHLF"), V("over half", "… past half (after :30)", "OH-vur HAHLF"),
           V("Hoe laat begint …?", "What time does … start?", "hoo LAAHT buh-KHINT"), V("Om hoe laat?", "At what time?", "om hoo LAAHT")]),
    info("Half drie = 2:30!", "half: the big trap for English speakers", paragraphs=[
      "This is the one to remember: Dutch half points to the NEXT hour. Half drie is half an hour BEFORE three: 14:30, half past two in the afternoon. Not half past three!",
      "Think: 'half on the way to three'. 15:30 = half vier. 8:30 = half negen. 12:30 = half één.",
      "Around half, count from half: 14:25 = vijf voor half drie. 14:35 = vijf over half drie.",
      "And :20 and :40 too: 14:20 = tien voor half drie. 14:40 = tien over half drie. (Some people say twintig over twee — you'll hear both.)",
      "All together: :00 uur · :05 vijf over · :10 tien over · :15 kwart over · :20 tien voor half · :25 vijf voor half · :30 half · :35 vijf over half · :40 tien over half · :45 kwart voor · :50 tien voor · :55 vijf voor."],
      table=[["tijd · time", "zo zeg je het · you say"], ["15:00", "drie uur"], ["15:20", "tien voor half vier"], ["15:25", "vijf voor half vier"], ["15:30", "half vier"],
             ["15:35", "vijf over half vier"], ["15:40", "tien over half vier"]], tableNl=True),
    choice("Hoe zeg je het?", "How do you say it?", [
      T("16:30", ["half vier", "half vijf", "half zestien"], 1, "Half naar vijf: half vijf.", "Half on the way to five: half vijf."),
      T("9:30", ["half negen", "half tien", "negen en half"], 1, "Half naar tien: half tien.", "half tien = 9:30."),
      T("12:30", ["half twaalf", "half één", "half dertien"], 1, "Half naar één: half één.", "half één = 12:30."),
      T("7:25", ["vijf voor half acht", "vijf over zeven", "vijf voor half zeven"], 0, "5 minuten voor half acht.", "Five before half-to-eight."),
      T("19:35", ["vijf over half acht", "vijf over half zeven", "vijf voor acht"], 0, "5 minuten na half acht.", "Five past half-to-eight."),
      T("10:20", ["tien voor half elf", "tien over tien", "tien voor half tien"], 0, "10 minuten voor half elf (ook: twintig over tien).", "Also: twintig over tien."),
      T("21:40", ["tien over half tien", "tien over half elf", "tien voor half tien"], 0, "10 minuten na half tien.", "Ten past half-to-ten.")]),
    choice("Welke tijd is het?", "Which time is it?", [
      CH("half drie 's middags", ["14:30", "15:30", "13:30"], 0, None, ("half drie = 14:30.", "2:30 PM.")),
      CH("vijf voor half zes 's avonds", ["17:25", "17:35", "18:25"], 0, None, ("17:25.", "5:25 PM.")),
      CH("tien over half acht 's ochtends", ["7:40", "8:40", "7:20"], 0, None, ("7:40.", "7:40 AM.")),
      CH("half elf 's avonds", ["22:30", "23:30", "21:30"], 0, None, ("22:30.", "10:30 PM.")),
      CH("vijf over half één 's middags", ["12:35", "13:35", "12:25"], 0, None, ("12:35.", "12:35 PM."))]),
    listen("Welke tijd hoor je?", "Which time do you hear?", [
      ("half vier", ["3:30", "4:30", "4:00"], 0), ("vijf voor half negen", ["8:25", "8:35", "9:25"], 0), ("tien over half twee", ["2:40", "1:40", "2:20"], 1),
      ("half zeven", ["6:30", "7:30", "7:00"], 0), ("vijf over half elf", ["11:35", "10:35", "10:25"], 1)]),
    text("Een afspraak", "Making plans", [
      L("Zullen we zaterdag samen naar de markt gaan?", "Shall we go to the market together on Saturday?", "Femke"), L("Leuk! Hoe laat?", "Fun! What time?", "Dewi"),
      L("Om half tien?", "At half past nine?", "Femke"), L("Hmm, kan het later? Om kwart over tien?", "Hmm, can it be later? At quarter past ten?", "Dewi"),
      L("Prima. Ik kom om vijf over tien bij jou.", "Fine. I'll come to your place at five past ten.", "Femke"), L("Top. Tot zaterdag!", "Great. See you Saturday!", "Dewi")],
      "Femke first suggests 9:30 (half tien), then they meet at 10:15. Zullen we …? = Shall we …?"),
    say([("Say it's half past two (2:30).", "Het is half drie."), ("Ask what time the class starts.", "Hoe laat begint de les?"),
         ("Say you'll come at 19:25.", "Ik kom om vijf voor half acht.")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
