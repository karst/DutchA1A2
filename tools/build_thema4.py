"""Thema 4 · Eten en drinken — lessons t4-01 … t4-15 (reference generator; edit the JSON directly afterwards).
The order of topics is inspired by the approach of TaalCompleet A1, thema 4. All texts, names, sentences,
recipes, prices and exercises are written for this site (no book texts, names or exercise sentences copied)."""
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

# ---------------------------------------------------------------- 4.1
lessons["t4-01"] = dict(number="4.1", nl="Boodschappen doen", en="Grocery shopping",
  goals=["Name the shops: de supermarkt, de markt, de bakker, de slager", "Say what you buy where: Ik koop brood bij de bakker", "Use kopen: ik koop, hij koopt, wij kopen"],
  sections=[
    vocab([V("de boodschappen", "the groceries · the shopping", "duh BOHT-skhahp-puh"), V("boodschappen doen", "to go grocery shopping", "BOHT-skhahp-puh DOON"),
           V("kopen · ik koop", "to buy · I buy", "KOH-puh · ik KOHP"), V("de winkel", "the shop · the store", "duh VIN-kul"),
           V("de supermarkt", "the supermarket", "duh SEW-pur-mahrkt"), V("de markt", "the (outdoor) market", "duh MAHRKT"),
           V("de bakker", "the baker · the bakery", "duh BAHK-kur"), V("de slager", "the butcher · the butcher shop", "duh SLAAH-khur"),
           V("het brood", "the bread · the loaf", "ut BROHT"), V("het vlees", "the meat", "ut FLAYS"),
           V("de groente · de groenten", "the vegetable · the vegetables", "duh KHROON-tuh · duh KHROON-tuh"), V("de appel · de appels", "the apple · the apples", "duh AHP-pul · duh AHP-puls"),
           V("de boter", "the butter", "duh BOH-tur"), V("de suiker", "the sugar", "duh SOW-kur"), V("eerst", "first", "AYRST")]),
    info("Waar koop je wat?", "Where do you buy what?", paragraphs=[
      "de bakker is the baker AND the bakery; de slager is the butcher AND his shop. Ik ga naar de bakker = I'm going to the bakery.",
      "bij means 'at' a person or shop: Ik koop brood bij de bakker. Op is for the market: Ik koop appels op de markt. In is for inside a building: in de supermarkt.",
      "Almost every Dutch town has a weekly outdoor market (de markt) with vegetables, fruit, cheese, fish and flowers — often on Saturday.",
      "kopen has a long oo: ik koop, jij koopt, wij kopen (like wonen in 3.6)."],
      examples=[("Ik koop brood bij de bakker.", "I buy bread at the bakery."), ("Wij kopen groenten op de markt.", "We buy vegetables at the market."), ("Hij doet boodschappen in de supermarkt.", "He's doing the shopping at the supermarket.")]),
    text("Esra doet boodschappen", "Esra goes shopping", [
      L("Het is zaterdag. Esra doet boodschappen.", "It's Saturday. Esra is doing the shopping."),
      L("Eerst gaat ze naar de markt.", "First she goes to the market."), L("Daar koopt ze groenten en appels.", "There she buys vegetables and apples."),
      L("Dan gaat ze naar de bakker. Ze koopt een bruin brood.", "Then she goes to the bakery. She buys a loaf of brown bread."),
      L("Naar de slager gaat ze niet. Esra eet geen vlees.", "She doesn't go to the butcher. Esra doesn't eat meat."),
      L("In de supermarkt koopt ze boter, suiker en koffie.", "At the supermarket she buys butter, sugar and coffee."),
      L("Haar tas is nu heel zwaar!", "Her bag is very heavy now!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Esra doet boodschappen op zondag.", False, "Esra goes shopping on Sunday.", "Nee, het is zaterdag.", "No, it's Saturday."),
      TF("Op de markt koopt ze groenten.", True, "At the market she buys vegetables.", "Ja, groenten en appels.", "Yes, vegetables and apples."),
      TF("Ze koopt brood bij de slager.", False, "She buys bread at the butcher's.", "Nee, brood koop je bij de bakker.", "No, bread comes from the bakery."),
      TF("Esra eet geen vlees.", True, "Esra doesn't eat meat.", "Ja, daarom gaat ze niet naar de slager.", "Yes, so she skips the butcher."),
      TF("In de supermarkt koopt ze appels.", False, "At the supermarket she buys apples.", "Nee, daar koopt ze boter, suiker en koffie.", "No: butter, sugar and coffee."),
      TF("Haar tas is zwaar.", True, "Her bag is heavy.", "Ja, heel zwaar!", "Yes, very heavy!")]),
    match("Zoek bij elkaar", "Find the pairs", [["de bakker", "the bakery"], ["de slager", "the butcher"], ["de markt", "the market"], ["het brood", "the bread"],
      ["het vlees", "the meat"], ["de groenten", "the vegetables"], ["de boter", "the butter"], ["de suiker", "the sugar"]]),
    choice("Waar koop je het?", "Where do you buy it?", [
      CH("Ik koop vlees bij …", ["de bakker", "de slager", "de markt"], 1, "I buy meat at …", ("Vlees koop je bij de slager.", "Meat: the butcher.")),
      CH("Ik koop brood bij …", ["de bakker", "de slager"], 0, "I buy bread at …", ("Brood koop je bij de bakker.", "Bread: the bakery.")),
      CH("Ik koop appels op …", ["de bakker", "de markt", "de slager"], 1, "I buy apples at …", ("op de markt — op, want het is buiten.", "op de markt — outdoors, so op.")),
      CH("Brood, vlees, boter, koffie: alles in één winkel!", ["de supermarkt", "de bakker", "de slager"], 0, "Bread, meat, butter, coffee: everything in one shop!", ("In de supermarkt is alles.", "The supermarket has everything.")),
      CH("Ik ga ___ de markt.", ["naar", "bij", "van"], 0, "I'm going to the market.", ("gaan + naar: ik ga naar de markt.", "going to = gaan naar."))]),
    conj([("Ik ___ een brood.", "kopen", "koop", "I buy a loaf of bread.", "ik → koop (oo)", "ik → koop (oo)"),
          ("Esra ___ appels op de markt.", "kopen", "koopt", "Esra buys apples at the market.", "Esra = zij → koop + t", "Esra = she → koop + t"),
          ("Wij ___ boodschappen.", "doen", "doen", "We're doing the shopping.", "wij → doen", "wij → doen"),
          ("Hij ___ boodschappen op zaterdag.", "doen", "doet", "He does the shopping on Saturday.", "hij → doet", "hij → doet"),
          ("___ jij vlees bij de slager?", "kopen", "Koop", "Do you buy meat at the butcher's?", "Vraag: koop jij — zonder t.", "Question: koop jij — the t falls off."),
          ("Mijn ouders ___ alles in de supermarkt.", "kopen", "kopen", "My parents buy everything at the supermarket.", "mijn ouders = zij → kopen", "my parents = they → kopen")]),
    order([(["ik", "koop", "brood", "bij", "de", "bakker"], "Ik koop brood bij de bakker.", "I buy bread at the bakery."),
           (["wij", "doen", "boodschappen", "op", "zaterdag"], "Wij doen boodschappen op zaterdag.", "We do the shopping on Saturday."),
           (["waar", "koop", "jij", "vlees"], "Waar koop jij vlees?", "Where do you buy meat?")]),
    spell([("brood", "bread"), ("vlees", "meat"), ("bakker", "baker"), ("markt", "market"), ("boter", "butter"), ("suiker", "sugar")]),
    say([("Say: I'm doing the shopping.", "Ik doe boodschappen."), ("Say: I buy bread at the bakery.", "Ik koop brood bij de bakker."),
         ("Ask: Where do you buy vegetables?", "Waar koop jij groenten?")]),
  ])

# ---------------------------------------------------------------- 4.2
KOM = [["", "komen", "gaan", "staan"], ["ik", "kom", "ga", "sta"], ["jij · je", "komt", "gaat", "staat"], ["vraag · question", "kom jij?", "ga jij?", "sta jij?"],
       ["u", "komt", "gaat", "staat"], ["hij · zij · het", "komt", "gaat", "staat"], ["wij · jullie · zij", "komen", "gaan", "staan"]]
lessons["t4-02"] = dict(number="4.2", nl="Ik kom, wij komen – ik ga, wij gaan", en="Two irregular verbs: komen and gaan",
  goals=["Use every form of komen and gaan", "Know that staan goes just like gaan", "Say where you're going: naar huis, naar de markt"],
  sections=[
    vocab([V("komen · ik kom", "to come · I come", "KOH-muh · ik KOM"), V("gaan · ik ga", "to go · I go", "KHAAHN · ik KHAAH"),
           V("staan · ik sta", "to stand · I stand", "STAAHN · ik STAAH"), V("naar", "to (a place)", "NAAHR"), V("naar huis", "home (going home)", "naahr HOWS"),
           V("de stad", "the city · downtown", "duh STAHT"), V("Kom je ook?", "Are you coming too?", "KOM yuh OHK"), V("Tot zaterdag!", "See you Saturday!", "tot ZAAH-tur-dahkh")]),
    info("Ik kom, wij komen – ik ga, wij gaan", "Two irregular verbs", tableNl=True, table=KOM, paragraphs=[
      "You already know two irregular verbs: zijn and hebben. komen and gaan are almost regular — learn the ik-form and the rest follows the normal rules.",
      "komen: the oo in the verb becomes a short o: ik kom (not ik koom!), jij komt, wij komen.",
      "gaan: ik ga, jij gaat, wij gaan. staan goes exactly like gaan: ik sta, jij staat, wij staan.",
      "Question with jij: the t falls off — Kom jij ook? Ga jij naar huis?"],
      examples=[("Ik kom uit Amerika.", "I come from America."), ("Wij gaan naar de markt.", "We're going to the market."), ("Ga jij ook naar huis?", "Are you going home too?")]),
    text("Een berichtje", "A text message", [
      L("Hoi Teun! Ik ga zaterdag naar de markt in de stad. Kom je ook?", "Hi Teun! I'm going to the market downtown on Saturday. Are you coming too?", "Roos"),
      L("Ja, leuk! Gaat Isa ook mee?", "Yes, fun! Is Isa coming along too?", "Teun"),
      L("Nee, Isa gaat naar haar oma. Haar ouders komen ook.", "No, Isa is going to her grandma's. Her parents are coming too.", "Roos"),
      L("En Bas en Floor?", "And Bas and Floor?", "Teun"), L("Zij komen niet. Ze gaan zwemmen.", "They're not coming. They're going swimming.", "Roos"),
      L("Oké! Ik kom om tien uur naar jouw huis.", "Okay! I'll come to your house at ten.", "Teun"), L("Super. Tot zaterdag!", "Great. See you Saturday!", "Roos")],
      "mee means 'along': Ga je mee? = Are you coming along? You'll see it again in 4.15."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Roos gaat naar de markt.", True, "Roos is going to the market.", "Ja, zaterdag, in de stad.", "Yes, on Saturday, downtown."),
      TF("Teun komt niet.", False, "Teun isn't coming.", "Nee, Teun zegt: 'Ja, leuk!'", "No, Teun says yes."),
      TF("Isa gaat naar haar oma.", True, "Isa is going to her grandma's.", "Ja, naar haar oma.", "Yes, to her grandma's."),
      TF("Bas en Floor gaan naar de markt.", False, "Bas and Floor are going to the market.", "Nee, ze gaan zwemmen.", "No, they're going swimming."),
      TF("Teun komt naar het huis van Roos.", True, "Teun is coming to Roos's house.", "Ja: 'Ik kom om tien uur naar jouw huis.'", "Yes, at ten.")]),
    choice("Is de zin goed of fout?", "Is the sentence right or wrong?", [
      CH("Ik koom uit Canada.", GF, 1, "I come from Canada.", ("Fout: ik kom — met één o.", "Wrong: ik kom — one o.")),
      CH("Jullie gaan naar huis.", GF, 0, "You're going home.", ("Goed: jullie gaan.", "Right: jullie gaan.")),
      CH("Mijn zus gaan naar school.", GF, 1, "My sister goes to school.", ("Fout: mijn zus = zij → gaat.", "Wrong: my sister = she → gaat.")),
      CH("Komt jij morgen?", GF, 1, "Are you coming tomorrow?", ("Fout: kom jij? — zonder t.", "Wrong: kom jij? — no t.")),
      CH("Wij komen om negen uur.", GF, 0, "We're coming at nine.", ("Goed: wij komen.", "Right: wij komen.")),
      CH("Ik gaat naar de bakker.", GF, 1, "I'm going to the bakery.", ("Fout: ik ga.", "Wrong: ik ga.")),
      CH("De kinderen staan in de keuken.", GF, 0, "The children are standing in the kitchen.", ("Goed: de kinderen = zij → staan.", "Right: the children = they → staan.")),
      CH("U komt uit Engeland.", GF, 0, "You come from England.", ("Goed: u komt.", "Right: u komt."))]),
    conj([("Ik ___ naar de slager.", "gaan", "ga", "I'm going to the butcher's.", "ik → ga", "ik → ga"),
          ("Hij ___ uit Ierland.", "komen", "komt", "He comes from Ireland.", "hij → kom + t", "hij → kom + t"),
          ("Wij ___ morgen niet.", "komen", "komen", "We're not coming tomorrow.", "wij → komen", "wij → komen"),
          ("Jullie ___ naar de stad.", "gaan", "gaan", "You're going downtown.", "jullie → gaan", "jullie → gaan"),
          ("___ jij ook naar huis?", "gaan", "Ga", "Are you going home too?", "Vraag: ga jij — zonder t.", "Question: ga jij — no t."),
          ("Ik ___ uit de Verenigde Staten.", "komen", "kom", "I come from the United States.", "ik → kom (één o)", "ik → kom (one o)"),
          ("De fiets ___ in de schuur.", "staan", "staat", "The bike is in the shed.", "de fiets = hij → staat", "the bike = it → staat"),
          ("Mijn buren ___ zaterdag eten.", "komen", "komen", "My neighbors are coming to dinner on Saturday.", "mijn buren = zij → komen", "my neighbors = they → komen")]),
    order([(["ik", "ga", "naar", "huis"], "Ik ga naar huis.", "I'm going home."),
           (["kom", "jij", "ook"], "Kom jij ook?", "Are you coming too?"),
           (["wij", "gaan", "zaterdag", "naar", "de", "markt"], "Wij gaan zaterdag naar de markt.", "We're going to the market on Saturday.")]),
    say([("Say where you come from.", "Ik kom uit Amerika."), ("Say: I'm going to the supermarket.", "Ik ga naar de supermarkt."),
         ("Ask a friend: Are you coming too?", "Kom jij ook?")]),
  ])

# ---------------------------------------------------------------- 4.3
lessons["t4-03"] = dict(number="4.3", nl="Ontbijt, lunch en avondeten", en="Breakfast, lunch and dinner",
  goals=["Name the meals and the parts of the day: 's ochtends, 's middags, 's avonds", "Say what you eat and drink: Ik eet brood. Ik drink thee.", "Use dan (then) and of (or)"],
  sections=[
    vocab([V("het ontbijt", "breakfast", "ut ont-BEYT"), V("de lunch", "lunch", "duh LUHNSH"), V("het avondeten", "dinner (evening meal)", "ut AAH-vont-ay-tuh"),
           V("'s ochtends", "in the morning", "SOKH-tuns"), V("'s middags", "in the afternoon · at midday", "SMID-dahkhs"), V("'s avonds", "in the evening", "SAAH-vonts"),
           V("eten · ik eet", "to eat · I eat", "AY-tuh · ik AYT"), V("drinken · ik drink", "to drink · I drink", "DRIN-kuh · ik DRINK"),
           V("de aardappel · de aardappels", "the potato · the potatoes", "duh AAHRT-ahp-pul · duh AAHRT-ahp-puls"), V("de wijn", "the wine", "duh VEYN"),
           V("de hagelslag", "chocolate sprinkles (on bread)", "duh HAAH-khul-slahkh"), V("warm", "warm · hot (food)", "VAHRM"),
           V("dan", "then", "DAHN"), V("of", "or", "OF")]),
    info("Hoe eten Nederlanders?", "How do Dutch people eat?", paragraphs=[
      "het ontbijt: often bread (brood) with butter and cheese — or hagelslag, chocolate sprinkles on buttered bread. Yes, adults eat it too!",
      "de lunch: usually cold and simple — a few slices of bread from home, with a glass of milk. Many people eat lunch at work in 15–30 minutes.",
      "het avondeten: the one warm meal of the day, quite early: around 6 o'clock in the evening (6 PM). The classic: aardappels, groente en vlees.",
      "'s ochtends, 's middags, 's avonds: the 's is short for 'des' (of the). Say it together with the word: SOKH-tuns."],
      examples=[("'s Ochtends eet ik brood.", "In the morning I eat bread."), ("Wat eet jij 's avonds?", "What do you eat in the evening?"), ("Wil je thee of koffie?", "Would you like tea or coffee?")]),
    text("Wat eet Luuk?", "What does Luuk eat?", [
      L("Luuk eet 's ochtends twee boterhammen met hagelslag.", "In the morning Luuk eats two slices of bread with chocolate sprinkles."),
      L("Hij drinkt dan een kopje thee.", "He drinks a cup of tea with it."),
      L("'s Middags eet hij op zijn werk.", "In the afternoon he eats at work."), L("Hij eet brood met kaas van huis.", "He eats bread and cheese from home."),
      L("Om zes uur eet Luuk warm.", "At six o'clock Luuk has a hot meal."),
      L("Hij eet aardappels, groente en vis.", "He eats potatoes, vegetables and fish."),
      L("Hij drinkt water of een glas wijn.", "He drinks water or a glass of wine.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Luuk eet 's ochtends brood.", True, "Luuk eats bread in the morning.", "Ja, twee boterhammen met hagelslag.", "Yes, with chocolate sprinkles."),
      TF("Bij het ontbijt drinkt hij koffie.", False, "He drinks coffee at breakfast.", "Nee, hij drinkt thee.", "No, he drinks tea."),
      TF("'s Middags eet Luuk thuis.", False, "Luuk eats at home in the afternoon.", "Nee, hij eet op zijn werk.", "No, he eats at work."),
      TF("Om zes uur eet hij warm.", True, "He has a hot meal at six.", "Ja, aardappels, groente en vis.", "Yes: potatoes, vegetables and fish."),
      TF("Luuk eet 's avonds vlees.", False, "Luuk eats meat in the evening.", "Nee, hij eet vis.", "No, he eats fish."),
      TF("Bij het avondeten drinkt hij water of wijn.", True, "At dinner he drinks water or wine.", "Ja, water of een glas wijn.", "Yes, water or a glass of wine.")]),
    match("Zoek bij elkaar", "Find the pairs", [["het ontbijt", "breakfast"], ["de lunch", "lunch"], ["het avondeten", "dinner"], ["'s ochtends", "in the morning"],
      ["'s middags", "in the afternoon"], ["'s avonds", "in the evening"], ["de aardappels", "the potatoes"], ["de wijn", "the wine"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Het ontbijt eet je …", ["'s ochtends", "'s avonds"], 0, "You eat breakfast …", ("Het ontbijt = het eerste eten van de dag.", "Breakfast is the first meal of the day.")),
      CH("Het avondeten eet je …", ["'s middags", "'s avonds"], 1, "You eat dinner …", ("avond-eten: 's avonds.", "evening meal: 's avonds.")),
      CH("Wil je thee ___ koffie?", ["of", "dan", "warm"], 0, "Would you like tea or coffee?", ("of = or.", "or = of.")),
      CH("Eerst eet ik, ___ drink ik koffie.", ["dan", "of", "wijn"], 0, "First I eat, then I drink coffee.", ("dan = then.", "then = dan.")),
      CH("Veel Nederlanders eten 's avonds aardappels, groente en …", ["vlees", "hagelslag", "ontbijt"], 0, "Many Dutch people eat potatoes, vegetables and … in the evening.", ("Aardappels, groente en vlees: het klassieke avondeten.", "The classic Dutch dinner.")),
      CH("Een kind drinkt geen ___.", ["wijn", "water", "melk"], 0, "A child doesn't drink …", ("Wijn is alcohol: niet voor kinderen.", "Wine is alcohol: not for kids.")),
      CH("De soep is ___.", ["warm", "of", "dan"], 0, "The soup is hot.", ("Soep is warm.", "Soup is hot."))]),
    conj([("Ik ___ 's ochtends brood.", "eten", "eet", "I eat bread in the morning.", "ik → eet (ee)", "ik → eet (ee)"),
          ("Hij ___ 's middags op zijn werk.", "eten", "eet", "He eats at work in the afternoon.", "hij → eet + t = eet (geen tt!)", "he → eet: no tt at the end!"),
          ("Wij ___ om zes uur.", "eten", "eten", "We eat at six.", "wij → eten", "wij → eten"),
          ("Wat ___ jij bij het ontbijt?", "drinken", "drink", "What do you drink at breakfast?", "Vraag: drink jij — zonder t.", "Question: drink jij — no t."),
          ("Mijn moeder ___ geen wijn.", "drinken", "drinkt", "My mother doesn't drink wine.", "mijn moeder = zij → drink + t", "my mother = she → drink + t"),
          ("___ jullie samen?", "eten", "Eten", "Do you eat together?", "jullie → eten", "jullie → eten")]),
    order([(["'s", "ochtends", "eet", "ik", "brood"], "'s Ochtends eet ik brood.", "In the morning I eat bread."),
           (["ik", "drink", "thee", "of", "koffie"], ["Ik drink thee of koffie.", "Ik drink koffie of thee."], "I drink tea or coffee."),
           (["wat", "eet", "jij", "'s", "avonds"], "Wat eet jij 's avonds?", "What do you eat in the evening?")]),
    say([("Say what you eat in the morning.", "'s Ochtends eet ik brood."), ("Say what you drink at breakfast.", "Bij het ontbijt drink ik koffie."),
         ("Ask: What do you eat in the evening?", "Wat eet jij 's avonds?")]),
  ])

# ---------------------------------------------------------------- 4.4
SNIJ = [["", "snijden", "koken", "doen"], ["ik", "snijd", "kook", "doe"], ["jij · je", "snijdt", "kookt", "doet"], ["vraag · question", "snijd jij?", "kook jij?", "doe jij?"],
        ["u · hij · zij", "snijdt", "kookt", "doet"], ["wij · jullie · zij", "snijden", "koken", "doen"]]
lessons["t4-04"] = dict(number="4.4", nl="Soep koken", en="Making soup",
  goals=["Read a simple recipe: Wat heb je nodig?", "Say what you need: Ik heb een pan nodig", "Use snijden, koken and doen in a recipe"],
  sections=[
    vocab([V("de soep", "the soup", "duh SOOP"), V("koken · ik kook", "to cook · to boil · I cook", "KOH-kuh · ik KOHK"), V("snijden · ik snijd", "to cut · I cut", "SNEY-duh · ik SNEYT"),
           V("doen · ik doe", "to do · to put (in) · I do", "DOON · ik DOO"), V("nodig hebben", "to need", "NOH-dukh HEB-buh"), V("de pan", "the pan · the pot", "duh PAHN"),
           V("de liter", "the liter", "duh LEE-tur"), V("de ui · de uien", "the onion · the onions", "duh OW · duh OW-uh"), V("de wortel · de wortels", "the carrot · the carrots", "duh VOR-tul · duh VOR-tuls"),
           V("de kip", "the chicken", "duh KIP"), V("het zout", "the salt", "ut ZOWT"), V("de peper", "the pepper", "duh PAY-pur"),
           V("de minuut · de minuten", "the minute · the minutes", "duh mee-NEWT · duh mee-NEW-tuh"), V("klaar", "ready · done · finished", "KLAAHR"), V("het recept", "the recipe", "ut ruh-SEPT")]),
    text("Kippensoep van Merel", "Merel's chicken soup", [
      L("Wat heb je nodig? (voor 4 personen)", "What do you need? (for 4 people)"),
      L("Twee liter water, een stuk kip, drie wortels, twee uien, zout en peper.", "Two liters of water, a piece of chicken, three carrots, two onions, salt and pepper."),
      L("Je snijdt de uien en de wortels.", "You cut the onions and the carrots."),
      L("Je doet het water in een grote pan.", "You put the water in a big pot."),
      L("Dan doe je de kip, de uien en de wortels in de pan.", "Then you put the chicken, the onions and the carrots in the pot."),
      L("Je kookt de soep veertig minuten.", "You cook the soup for forty minutes."),
      L("Je doet ook een beetje zout en peper in de pan.", "You also put a little salt and pepper in the pot."),
      L("Na veertig minuten is de soep klaar!", "After forty minutes the soup is ready!")],
      "Recipes often use je for 'you' in general: Je snijdt de uien = You cut the onions."),
    info("Ik heb een pan nodig", "Need: nodig hebben", paragraphs=[
      "nodig hebben = to need. hebben is the verb in second place, nodig goes to the END: Ik heb een pan nodig. Wij hebben geen zout nodig.",
      "Question: Wat heb je nodig? = What do you need?",
      "snijden: ik snijd — you write a d but say a t. jij snijdt, hij snijdt: d + t, both written (you only hear one t).",
      "doen = to do, but in the kitchen also 'to put': Je doet het water in de pan.",
      "A liter is a little more than a US quart (1 l ≈ 1.06 qt)."],
      examples=[("Ik heb drie wortels nodig.", "I need three carrots."), ("Hij snijdt de uien.", "He cuts the onions."), ("De soep is klaar.", "The soup is ready.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Je hebt drie liter water nodig.", False, "You need three liters of water.", "Nee, twee liter water.", "No, two liters."),
      TF("Je hebt twee uien nodig.", True, "You need two onions.", "Ja, twee uien.", "Yes, two onions."),
      TF("Je snijdt de kip.", False, "You cut the chicken.", "Nee, je snijdt de uien en de wortels.", "No, you cut the onions and carrots."),
      TF("Het water doe je in een pan.", True, "You put the water in a pot.", "Ja, in een grote pan.", "Yes, in a big pot."),
      TF("De soep kookt twintig minuten.", False, "The soup cooks for twenty minutes.", "Nee, veertig minuten.", "No, forty minutes."),
      TF("Er gaat zout in de soep.", True, "Salt goes into the soup.", "Ja, een beetje zout en peper.", "Yes, a little salt and pepper.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik kook de soep in een ___.", ["pan", "liter", "ui"], 0, "I cook the soup in a pot.", ("Koken doe je in een pan.", "You cook in a pot.")),
      CH("Ik heb een mes nodig. Ik ___ de wortels.", ["snijd", "kook", "doe"], 0, "I need a knife. I cut the carrots.", ("Met een mes snijd je.", "A knife is for cutting.")),
      CH("De soep is ___. We kunnen eten!", ["klaar", "nodig", "zout"], 0, "The soup is ready. We can eat!", ("klaar = ready.", "ready = klaar.")),
      CH("Een uur heeft zestig ___.", ["minuten", "liters", "pannen"], 0, "An hour has sixty minutes.", ("60 minuten = 1 uur.", "60 minutes = 1 hour.")),
      CH("Ik heb twee ___ melk.", ["liter", "minuut", "pan"], 0, "I have two liters of milk.", ("Melk meet je in liters.", "Milk is measured in liters.")),
      CH("Ik heb geen tomaten ___.", ["nodig", "klaar", "kook"], 0, "I don't need tomatoes.", ("nodig hebben: nodig aan het eind.", "nodig goes at the end."))]),
    conj([("Ik ___ de uien.", "snijden", "snijd", "I cut the onions.", "ik → snijd (met d!)", "ik → snijd (keep the d!)"),
          ("Merel ___ de wortels.", "snijden", "snijdt", "Merel cuts the carrots.", "Merel = zij → snijd + t = snijdt", "Merel = she → snijd + t = snijdt"),
          ("Wij ___ vanavond soep.", "koken", "koken", "We're making soup tonight.", "wij → koken", "wij → koken"),
          ("Mijn vader ___ elke dag.", "koken", "kookt", "My father cooks every day.", "mijn vader = hij → kook + t", "my father = he → kook + t"),
          ("Ik ___ het zout in de pan.", "doen", "doe", "I put the salt in the pot.", "ik → doe", "ik → doe"),
          ("Wat ___ jij nodig?", "hebben", "heb", "What do you need?", "Vraag: heb jij — zonder t.", "Question: heb jij — no t.")]),
    order([(["ik", "heb", "een", "pan", "nodig"], "Ik heb een pan nodig.", "I need a pot."),
           (["je", "snijdt", "de", "uien"], "Je snijdt de uien.", "You cut the onions."),
           (["de", "soep", "is", "klaar"], "De soep is klaar.", "The soup is ready.")]),
    spell([("soep", "soup"), ("pan", "pot"), ("zout", "salt"), ("wortel", "carrot"), ("klaar", "ready"), ("liter", "liter")]),
    say([("Say: I need two onions.", "Ik heb twee uien nodig."), ("Ask: What do you need?", "Wat heb je nodig?"),
         ("Call out that the soup is ready.", "De soep is klaar!")]),
  ])

# ---------------------------------------------------------------- 4.5
lessons["t4-05"] = dict(number="4.5", nl="Aan tafel!", en="Dinner's ready!",
  goals=["Name what's on the table: het bord, het mes, de vork, de lepel, het glas", "Say what people say at dinner: Aan tafel! Eet smakelijk!", "Use roepen, zetten, op and allemaal"],
  sections=[
    vocab([V("Aan tafel!", "Dinner's ready! · Come to the table!", "ahn TAAH-ful"), V("het eten", "the food · the meal", "ut AY-tuh"),
           V("roepen · ik roep", "to call (out) · I call", "ROO-puh · ik ROOP"), V("zetten · ik zet", "to put (standing up) · I put", "ZET-tuh · ik ZET"),
           V("het bord · de borden", "the plate · the plates", "ut BORT · duh BOR-duh"), V("het mes", "the knife", "ut MES"), V("de vork", "the fork", "duh VORK"),
           V("de lepel", "the spoon", "duh LAY-pul"), V("het glas", "the glass", "ut KHLAHS"), V("Eet smakelijk!", "Enjoy your meal!", "AYT SMAAH-kuh-luk"),
           V("op", "finished · all gone", "OP", "Het eten is op = the food is all gone"), V("allemaal", "all · everyone", "AHL-luh-maahl"),
           V("het ijs · het ijsje", "the ice cream · the ice-cream cone", "ut EYS · ut EYS-yuh"), V("krijgen · ik krijg", "to get · I get", "KREY-khuh · ik KREYKH")]),
    text("Eten bij Vera", "Dinner at Vera's", [
      L("Vera roept de kinderen: 'Aan tafel! Het eten is klaar!'", "Vera calls the children: 'Dinner's ready!'"),
      L("Jop zet de borden op tafel.", "Jop puts the plates on the table."), L("Zijn zus Ruby legt de messen en de vorken op tafel.", "His sister Ruby puts the knives and forks on the table."),
      L("Vera zet de pannen op tafel.", "Vera puts the pots on the table."), L("Ze hebben allemaal een glas water.", "They all have a glass of water."),
      L("'Eet smakelijk!'", "'Enjoy your meal!'"),
      L("Ze eten rijst, kip en groente.", "They eat rice, chicken and vegetables."),
      L("Het eten is lekker. Na tien minuten is alles op.", "The food is delicious. After ten minutes everything is gone."),
      L("Jop en Ruby krijgen een ijsje. Dat eten ze met een lepel.", "Jop and Ruby get some ice cream. They eat it with a spoon.")]),
    info("Eet smakelijk!", "Table manners", paragraphs=[
      "Before you start, everyone says Eet smakelijk! (or just Smakelijk!). Wait until it's been said.",
      "zetten for things that will stand (borden, pannen, glazen): Ik zet de borden op tafel. Things that lie flat (messen, vorken) are leggen — like liggen in 3.12.",
      "Het eten is op = the food is all gone (eaten up). Op is a little word with many jobs!",
      "Dutch people keep the knife in the right hand and the fork in the left the whole meal — no switching like in the US.",
      "allemaal = all of them / everybody: Ze hebben allemaal een glas."],
      examples=[("Aan tafel!", "Dinner's ready!"), ("Ik zet de glazen op tafel.", "I put the glasses on the table."), ("De soep is op.", "The soup is all gone.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Vera roept de kinderen.", True, "Vera calls the children.", "Ja: 'Aan tafel!'", "Yes: 'Dinner's ready!'"),
      TF("Ruby zet de borden op tafel.", False, "Ruby puts the plates on the table.", "Nee, Jop zet de borden op tafel. Ruby legt de messen en vorken neer.", "No, Jop does the plates; Ruby the knives and forks."),
      TF("Ze drinken melk.", False, "They drink milk.", "Nee, ze hebben allemaal een glas water.", "No, they all have water."),
      TF("Ze eten rijst met kip.", True, "They eat rice with chicken.", "Ja, rijst, kip en groente.", "Yes, rice, chicken and vegetables."),
      TF("Na het eten krijgen de kinderen een ijsje.", True, "After dinner the children get ice cream.", "Ja, ze eten het met een lepel.", "Yes, with a spoon.")]),
    match("Zoek bij elkaar", "Find the pairs", [["het bord", "the plate"], ["het mes", "the knife"], ["de vork", "the fork"], ["de lepel", "the spoon"],
      ["het glas", "the glass"], ["het ijs", "the ice cream"], ["allemaal", "all"], ["roepen", "to call out"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Soep eet je met een ___.", ["lepel", "vork", "mes"], 0, "You eat soup with a spoon.", ("Soep: met een lepel.", "Soup: a spoon.")),
      CH("Vlees snijd je met een ___.", ["mes", "glas", "lepel"], 0, "You cut meat with a knife.", ("Snijden: met een mes.", "Cutting: a knife.")),
      CH("Ik drink water uit een ___.", ["glas", "bord", "vork"], 0, "I drink water from a glass.", ("Drinken: uit een glas.", "Drinking: a glass.")),
      CH("Het eten is klaar. ___!", ["Eet smakelijk", "Tot ziens", "Goedemorgen"], 0, "The food is ready. Enjoy your meal!", ("Voor het eten zeg je: Eet smakelijk!", "Before eating: Eet smakelijk!")),
      CH("Er is geen soep meer. De soep is ___.", ["op", "warm", "allemaal"], 0, "There's no more soup. The soup is all gone.", ("op = alles is weg.", "op = all gone.")),
      CH("Papa ___: 'Aan tafel!'", ["roept", "zet", "krijgt"], 0, "Dad calls out: 'Dinner's ready!'", ("Hij roept de kinderen.", "He calls the children.")),
      CH("Ik ___ de borden op tafel.", ["zet", "roep", "eet"], 0, "I put the plates on the table.", ("zetten = rechtop neerzetten.", "zetten = put down (standing).")),
      CH("Wij hebben ___ een lepel.", ["allemaal", "op", "klaar"], 0, "We all have a spoon.", ("allemaal = iedereen.", "allemaal = all of us."))]),
    conj([("Ik ___ de kinderen.", "roepen", "roep", "I call the children.", "ik → roep", "ik → roep"),
          ("Mama ___ de pan op tafel.", "zetten", "zet", "Mom puts the pot on the table.", "mama = zij → zet (geen tt!)", "mom = she → zet: no tt at the end!"),
          ("Wij ___ een ijsje.", "krijgen", "krijgen", "We get an ice cream.", "wij → krijgen", "wij → krijgen"),
          ("Jij ___ de glazen op tafel.", "zetten", "zet", "You put the glasses on the table.", "jij → zet + t = zet", "jij → zet: no tt"),
          ("Hij ___ een groot bord.", "krijgen", "krijgt", "He gets a big plate.", "hij → krijg + t", "he → krijg + t")]),
    order([(["het", "eten", "is", "klaar"], "Het eten is klaar.", "The food is ready."),
           (["ik", "zet", "de", "borden", "op", "tafel"], "Ik zet de borden op tafel.", "I put the plates on the table."),
           (["ze", "eten", "soep", "met", "een", "lepel"], "Ze eten soep met een lepel.", "They eat soup with a spoon.")]),
    say([("Call everyone to the table.", "Aan tafel!"), ("Wish everyone a good meal.", "Eet smakelijk!"),
         ("Ask for a spoon.", "Mag ik een lepel?")]),
  ])

# ---------------------------------------------------------------- 4.6
lessons["t4-06"] = dict(number="4.6", nl="Woorden met -ig", en="Words ending in -ig", uitspraak="medeklinkers",
  goals=["Say the ending -ig the Dutch way: -ukh", "Count in tens: twintig, dertig … negentig", "Learn useful -ig words: nodig, gezellig, jarig, handig …"],
  sections=[
    info("Je ziet -ig, je zegt -ukh", "You see -ig, you say -ukh", paragraphs=[
      "At the end of a word, -ig does NOT sound like English 'ig' (as in 'big'). The i becomes a short, lazy 'uh' (like the e in 'the') and the g is the Dutch throat sound: -ukh.",
      "twintig → TVIN-tukh · gezellig → khuh-ZEL-lukh · nodig → NOH-dukh.",
      "The stress is never on -ig: it's always on an earlier part of the word.",
      "Same lazy sound in -lijk: smakelijk → SMAAH-kuh-luk (you met it in Eet smakelijk!)."]),
    vocab([V("twintig", "twenty", "TVIN-tukh"), V("dertig", "thirty", "DER-tukh"), V("veertig", "forty", "FAYR-tukh"), V("vijftig", "fifty", "FEYF-tukh"),
           V("zestig", "sixty", "ZES-tukh"), V("zeventig", "seventy", "ZAY-vun-tukh"), V("tachtig", "eighty", "TAHKH-tukh"), V("negentig", "ninety", "NAY-khun-tukh"),
           V("nodig", "needed", "NOH-dukh"), V("gezellig", "cozy · fun", "khuh-ZEL-lukh"), V("aardig", "nice · kind", "AAHR-dukh"), V("rustig", "quiet · calm", "RUHS-tukh"),
           V("jarig", "having a birthday", "YAAH-rukh", "Ik ben jarig = It's my birthday"), V("handig", "handy · useful", "HAHN-dukh"), V("grappig", "funny", "KHRAHP-pukh"),
           V("gelukkig", "happy · luckily", "khuh-LUHK-kukh"), V("lastig", "difficult · annoying", "LAHS-tukh"), V("vorig · vorige", "last (week, year …)", "VOH-rukh · VOH-ruh-khuh")],
      title="Woorden met -ig", en="Words with -ig"),
    repeat([("twintig", "twenty"), ("veertig", "forty"), ("tachtig", "eighty"), ("nodig", "needed"), ("gezellig", "cozy"), ("jarig", "having a birthday"),
            ("grappig", "funny"), ("gelukkig", "happy")]),
    text("Ik ben jarig!", "It's my birthday!", [
      L("Vandaag is Gijs jarig. Hij wordt dertig.", "Today is Gijs's birthday. He's turning thirty."),
      L("Zijn vrienden komen allemaal. Het is heel gezellig.", "All his friends are coming. It's really fun."),
      L("Zijn buurvrouw is ook aardig: ze geeft hem een handig boek over koken.", "His neighbor is nice too: she gives him a handy book about cooking."),
      L("Zijn broer vertelt een grappig verhaal.", "His brother tells a funny story."),
      L("Om tien uur is het weer rustig in huis.", "At ten o'clock the house is quiet again."),
      L("Gijs is moe, maar heel gelukkig.", "Gijs is tired, but very happy.")],
      "Every word ending in -ig here: the ending is -ukh."),
    info("Een verjaardag in Nederland", "A Dutch birthday", paragraphs=[
      "On your birthday you often bring the treat yourself (cake at work!). At a birthday party at home, guests sit in a circle and congratulate EVERYONE — not just the birthday person: Gefeliciteerd met je zoon! (Congratulations on your son!)."]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Gijs is vandaag jarig.", True, "It's Gijs's birthday today.", "Ja, hij wordt dertig.", "Yes, he's turning thirty."),
      TF("Gijs wordt veertig.", False, "Gijs is turning forty.", "Nee, dertig.", "No, thirty."),
      TF("Het feest is gezellig.", True, "The party is fun.", "Ja, heel gezellig.", "Yes, very."),
      TF("Zijn buurvrouw geeft hem een boek.", True, "His neighbor gives him a book.", "Ja, een handig boek over koken.", "Yes, a cookbook."),
      TF("Om tien uur is het druk in huis.", False, "At ten the house is busy.", "Nee, dan is het weer rustig.", "No, then it's quiet again.")]),
    choice("Welk getal?", "Which number?", [
      CH("40", ["veertien", "veertig", "vierentwintig"], 1, None, ("40 = veertig (VAYR-tukh). Let op: vier → veer!", "40 = veertig. Note: vier → veer!")),
      CH("80", ["achttien", "tachtig", "achtentwintig"], 1, None, ("80 = tachtig — met een t ervoor!", "80 = tachtig — with an extra t in front!")),
      CH("30", ["dertig", "dertien", "drie"], 0, None, ("30 = dertig. drie → der!", "30 = dertig. drie → der!")),
      CH("90", ["negentien", "negen", "negentig"], 2, None, ("90 = negentig.", "90 = negentig.")),
      CH("70", ["zeventig", "zeventien", "zevenentwintig"], 0, None, ("70 = zeventig.", "70 = zeventig.")),
      CH("50", ["vijftien", "vijftig", "vijfentwintig"], 1, None, ("50 = vijftig.", "50 = vijftig."))]),
    listen("Welk getal hoor je?", "Which number do you hear?", [
      ("veertig", ["14", "40", "44"], 1), ("dertien", ["13", "30", "3"], 0), ("tachtig", ["18", "80", "88"], 1),
      ("zestig", ["16", "60", "66"], 1), ("negentien", ["9", "19", "90"], 1), ("vijftig", ["15", "50", "55"], 1)],
      "-tien (13–19) has stress at the end: der-TEEN. -tig (20–90) has stress at the start: DER-tukh."),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik heb een pen ___. Heb jij er een?", ["nodig", "jarig", "grappig"], 0, "I need a pen. Do you have one?", ("nodig hebben = to need.", "need = nodig hebben.")),
      CH("Vandaag ben ik ___! Ik word vijfentwintig.", ["jarig", "rustig", "lastig"], 0, "Today is my birthday! I'm turning twenty-five.", ("jarig = het is je verjaardag.", "jarig = it's your birthday.")),
      CH("Hij vertelt een ___ verhaal. Iedereen lacht.", ["grappig", "nodig", "vorig"], 0, "He tells a funny story. Everyone laughs.", ("Iedereen lacht: grappig.", "Everyone laughs: funny.")),
      CH("Op zondag is het ___ in de stad: weinig mensen.", ["rustig", "jarig", "handig"], 0, "On Sunday it's quiet downtown: few people.", ("Weinig mensen = rustig.", "Few people = quiet.")),
      CH("___ week was ik in Parijs.", ["Vorige", "Gezellige", "Aardige"], 0, "Last week I was in Paris.", ("vorige week = last week.", "last week = vorige week.")),
      CH("Een fiets is heel ___ in Nederland.", ["handig", "jarig", "lastig"], 0, "A bike is very handy in the Netherlands.", ("handig = useful.", "useful = handig.")),
      CH("De buren zijn heel ___. Ze helpen altijd.", ["aardig", "vorig", "nodig"], 0, "The neighbors are very nice. They always help.", ("aardig = nice, kind.", "nice = aardig."))]),
    spell([("twintig", "twenty"), ("nodig", "needed"), ("jarig", "birthday"), ("rustig", "quiet"), ("grappig", "funny"), ("aardig", "nice")]),
    say([("Say: Today is my birthday!", "Vandaag ben ik jarig!"), ("Say it's really cozy.", "Het is heel gezellig."),
         ("Count in tens from twenty to fifty.", "Twintig, dertig, veertig, vijftig.")]),
  ])

# ---------------------------------------------------------------- 4.7
lessons["t4-07"] = dict(number="4.7", nl="Wat vind je lekker?", en="What do you like (to eat)?",
  goals=["Say what you like: Ik vind kaas lekker. Ik vind vis niet lekker.", "Name more food: de kip, de vis, de rijst, de kaas, de worst, de boterham …", "Say how often: altijd, meestal, vaak, nooit"],
  sections=[
    vocab([V("lekker", "tasty · delicious · nice", "LEK-kur"), V("vinden · ik vind", "to find · to think (opinion) · I find", "VIN-duh · ik VINT"),
           V("Wat vind je lekker?", "What do you like (to eat)?", "VAHT VINT yuh LEK-kur"), V("de vis", "the fish", "duh VIS"), V("de rijst", "the rice", "duh REYST"),
           V("de kaas", "the cheese", "duh KAAHS"), V("de worst", "the sausage", "duh VORST"), V("de bloemkool", "the cauliflower", "duh BLOOM-kohl"),
           V("de boterham · de boterhammen", "the slice of bread (sandwich) · the slices", "duh BOH-tur-hahm · duh BOH-tur-hahm-muh"),
           V("altijd", "always", "AHL-teyt"), V("meestal", "usually · mostly", "MAYS-tahl"), V("nooit", "never", "NOHYT"), V("vies", "gross · dirty", "VEES")]),
    info("Ik vind het lekker", "Saying what you like", paragraphs=[
      "vinden = to find, but also 'to think / to feel about': Ik vind kaas lekker = I like cheese (I find cheese tasty). Ik vind Nederlands moeilijk = I think Dutch is hard.",
      "Not tasty: Ik vind vis niet lekker. Really not: Ik vind het vies!",
      "lekker is for food, but Dutch people use it for everything nice: lekker weer (nice weather), lekker slapen (sleep well).",
      "How often goes right after the verb: Ik eet altijd brood. Ik eet nooit vis. Hij drinkt meestal thee.",
      "een boterham = one slice of bread with something on it; Dutch 'sandwiches' are usually open, one slice at a time."],
      examples=[("Ik vind kip lekker.", "I like chicken."), ("Ik eet nooit vlees.", "I never eat meat."), ("Wat vind jij lekker?", "What do you like?")]),
    text("Wat vind jij lekker?", "What do you like?", [
      L("Elif vraagt aan twee mensen wat ze lekker vinden.", "Elif asks two people what they like to eat."),
      L("Stijn, wat vind jij lekker?", "Stijn, what do you like?", "Elif"),
      L("Ik vind kaas heel lekker! Ik eet altijd boterhammen met kaas bij de lunch.", "I really like cheese! I always eat cheese sandwiches for lunch.", "Stijn"),
      L("En vis?", "And fish?", "Elif"), L("Nee, vis vind ik vies. Ik eet nooit vis.", "No, I think fish is gross. I never eat fish.", "Stijn"),
      L("En jij, Ayla?", "And you, Ayla?", "Elif"),
      L("Ik eet geen vlees. Ik vind rijst met bloemkool lekker.", "I don't eat meat. I like rice with cauliflower.", "Ayla"),
      L("Ik eet meestal warm bij de lunch, met een kopje thee.", "I usually have a hot lunch, with a cup of tea.", "Ayla")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Stijn vindt kaas lekker.", True, "Stijn likes cheese.", "Ja, heel lekker!", "Yes, very much!"),
      TF("Stijn eet vaak vis.", False, "Stijn often eats fish.", "Nee, hij eet nooit vis. Hij vindt het vies.", "No, never — he thinks it's gross."),
      TF("Ayla eet kip.", False, "Ayla eats chicken.", "Nee, Ayla eet geen vlees.", "No, Ayla doesn't eat meat."),
      TF("Ayla vindt bloemkool lekker.", True, "Ayla likes cauliflower.", "Ja, rijst met bloemkool.", "Yes, rice with cauliflower."),
      TF("Ayla eet bij de lunch meestal brood.", False, "Ayla usually eats bread for lunch.", "Nee, ze eet meestal warm.", "No, she usually has a hot lunch.")]),
    choice("Altijd, meestal of nooit?", "Always, usually or never?", [
      CH("Zondag komt ___ na zaterdag.", ["altijd", "meestal", "nooit"], 0, "Sunday always comes after Saturday.", ("Elke week: altijd.", "Every week: always.")),
      CH("Ik eet ___ vlees. Ik vind het niet lekker.", ["altijd", "nooit", "meestal"], 1, "I never eat meat. I don't like it.", ("Niet lekker → nooit.", "Not tasty → never.")),
      CH("Ik drink ___ koffie. Maar op zondag drink ik thee.", ["meestal", "nooit", "altijd"], 0, "I usually drink coffee. But on Sunday I drink tea.", ("Bijna altijd, maar niet op zondag: meestal.", "Almost always, not Sundays: usually.")),
      CH("Een vis woont ___ in het water.", ["altijd", "nooit", "meestal"], 0, "A fish always lives in the water.", ("Een vis: altijd in het water.", "A fish: always in water.")),
      CH("Een kind van vijf drinkt ___ wijn.", ["nooit", "altijd", "meestal"], 0, "A five-year-old never drinks wine.", ("Wijn is niet voor kinderen.", "Wine isn't for kids."))]),
    match("Zoek bij elkaar", "Find the pairs", [["de kip", "the chicken"], ["de vis", "the fish"], ["de rijst", "the rice"], ["de kaas", "the cheese"],
      ["de worst", "the sausage"], ["de bloemkool", "the cauliflower"], ["altijd", "always"], ["nooit", "never"]]),
    conj([("Ik ___ kaas lekker.", "vinden", "vind", "I like cheese.", "ik → vind (d, je zegt t)", "ik → vind (write d, say t)"),
          ("Stijn ___ vis vies.", "vinden", "vindt", "Stijn thinks fish is gross.", "Stijn = hij → vind + t = vindt", "Stijn = he → vind + t = vindt"),
          ("Wat ___ jij lekker?", "vinden", "vind", "What do you like?", "Vraag: vind jij — zonder t.", "Question: vind jij — no t."),
          ("Wij ___ rijst lekker.", "vinden", "vinden", "We like rice.", "wij → vinden", "wij → vinden"),
          ("Ayla ___ meestal warm.", "eten", "eet", "Ayla usually eats a hot meal.", "Ayla = zij → eet", "Ayla = she → eet"),
          ("Jullie ___ de soep lekker.", "vinden", "vinden", "You like the soup.", "jullie → vinden", "jullie → vinden")]),
    order([(["ik", "vind", "kaas", "lekker"], "Ik vind kaas lekker.", "I like cheese."),
           (["ik", "eet", "nooit", "vis"], "Ik eet nooit vis.", "I never eat fish."),
           (["hij", "drinkt", "meestal", "thee"], "Hij drinkt meestal thee.", "He usually drinks tea."),
           (["wat", "vind", "jij", "lekker"], "Wat vind jij lekker?", "What do you like?")]),
    say([("Say what food you like.", "Ik vind kip lekker."), ("Say what you never eat.", "Ik eet nooit vis."),
         ("Ask a friend what they like.", "Wat vind jij lekker?")]),
  ])

# ---------------------------------------------------------------- 4.8
lessons["t4-08"] = dict(number="4.8", nl="Vragen maken (1)", en="Making questions (1): question words",
  goals=["Use the question words wie, wat, waar, wanneer, hoe, hoeveel, welke", "Build a question: question word + verb + who/what + rest", "Remember: with jij the verb loses its t"],
  sections=[
    vocab([V("de vraag · de vragen", "the question · the questions", "duh VRAAHKH · duh VRAAH-khuh"), V("het vraagwoord", "the question word", "ut VRAAHKH-vohrt"),
           V("wie", "who", "VEE"), V("wat", "what", "VAHT"), V("waar", "where", "VAAHR"), V("wanneer", "when", "vahn-NAYR"), V("hoe", "how", "HOO"),
           V("hoeveel", "how much · how many", "hoo-VAYL"), V("de afwas", "the dishes (washing up)", "duh AHF-vahs"), V("welk · welke", "which", "VELK · VEL-kuh"), V("per dag", "a day · per day", "per DAHKH")]),
    info("Vraagwoord + werkwoord", "Question word + verb", tableNl=True, table=[
      ["1 · vraagwoord", "2 · werkwoord", "3 · wie of wat", "4 · rest"], ["Wat", "eet", "jij", "'s ochtends?"], ["Waar", "koopt", "Lars", "zijn brood?"],
      ["Wanneer", "doen", "jullie", "boodschappen?"], ["Hoeveel", "kost", "de kaas?", ""], ["Wie", "kookt", "", "vanavond?"]], paragraphs=[
      "The question word comes first, the verb second — just like in 3.13, the verb stays in place 2.",
      "Then who or what (jij, Lars, jullie), then the rest.",
      "With jij/je behind the verb, the t falls off: Jij drinkt koffie → Wat drink jij? Jij koopt brood → Waar koop jij brood?",
      "Wie can be the who itself: Wie kookt vanavond? (Who's cooking tonight?)"],
      examples=[("Wat drink jij 's ochtends?", "What do you drink in the morning?"), ("Waar koop je vlees?", "Where do you buy meat?"), ("Hoeveel koffie drink je per dag?", "How much coffee do you drink a day?")]),
    text("De nieuwe huisgenoot", "The new housemate", [
      L("Welkom, Koen! Mag ik je wat vragen?", "Welcome, Koen! Can I ask you something?", "Selin"), L("Natuurlijk.", "Of course.", "Koen"),
      L("Wat eet jij 's ochtends?", "What do you eat in the morning?", "Selin"), L("Yoghurt met fruit.", "Yogurt with fruit.", "Koen"),
      L("Waar doe je boodschappen?", "Where do you do your shopping?", "Selin"), L("Op de markt en in de supermarkt.", "At the market and at the supermarket.", "Koen"),
      L("Wanneer kook je?", "When do you cook?", "Selin"), L("Op maandag en donderdag.", "On Monday and Thursday.", "Koen"),
      L("Hoeveel koffie drink je per dag?", "How much coffee do you drink a day?", "Selin"), L("Vier kopjes!", "Four cups!", "Koen"),
      L("Wie doet de afwas?", "Who does the dishes?", "Koen"), L("Wij allemaal!", "All of us!", "Selin")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Koen eet 's ochtends brood.", False, "Koen eats bread in the morning.", "Nee, yoghurt met fruit.", "No, yogurt with fruit."),
      TF("Koen doet boodschappen op de markt.", True, "Koen shops at the market.", "Ja, op de markt en in de supermarkt.", "Yes, and at the supermarket."),
      TF("Koen kookt op dinsdag.", False, "Koen cooks on Tuesday.", "Nee, op maandag en donderdag.", "No, Monday and Thursday."),
      TF("Koen drinkt vier kopjes koffie per dag.", True, "Koen drinks four cups of coffee a day.", "Ja, vier kopjes!", "Yes, four!"),
      TF("Selin doet altijd de afwas alleen.", False, "Selin always does the dishes alone.", "Nee: 'Wij allemaal!'", "No: everyone does.")]),
    choice("Welk vraagwoord?", "Which question word?", [
      CH("___ woon je? — In Utrecht.", ["Waar", "Wanneer", "Wie"], 0, "Where do you live? — In Utrecht.", ("Een plaats → waar.", "A place → waar.")),
      CH("___ kom je? — Morgen.", ["Wat", "Wanneer", "Hoe"], 1, "When are you coming? — Tomorrow.", ("Een tijd → wanneer.", "A time → wanneer.")),
      CH("___ is dat? — Mijn broer.", ["Wie", "Waar", "Hoeveel"], 0, "Who's that? — My brother.", ("Een persoon → wie.", "A person → wie.")),
      CH("___ eet je? — Soep.", ["Wat", "Wie", "Waar"], 0, "What are you eating? — Soup.", ("Een ding → wat.", "A thing → wat.")),
      CH("___ kinderen heb je? — Twee.", ["Hoeveel", "Hoe", "Wanneer"], 0, "How many children do you have? — Two.", ("Een getal → hoeveel.", "A number → hoeveel.")),
      CH("___ gaat het? — Goed!", ["Hoe", "Wat", "Waar"], 0, "How are you? — Good!", ("Hoe gaat het?", "How's it going? = Hoe gaat het?")),
      CH("___ kleur vind je mooi? — Groen.", ["Welke", "Wie", "Hoeveel"], 0, "Which color do you like? — Green.", ("Kiezen uit kleuren → welke.", "Choosing → welke."))]),
    choice("Welke vraag is goed?", "Which question is right?", [
      CH(None, ["Waar koopt jij brood?", "Waar koop jij brood?"], 1, None, ("Jij achter het werkwoord: geen t.", "jij after the verb: no t.")),
      CH(None, ["Wat drinkt hij?", "Wat hij drinkt?"], 0, None, ("Het werkwoord op plaats 2.", "The verb goes second.")),
      CH(None, ["Wanneer jullie eten?", "Wanneer eten jullie?"], 1, None, ("Wanneer + werkwoord + jullie.", "Wanneer + verb + jullie.")),
      CH(None, ["Hoeveel kost de kaas?", "Hoeveel de kaas kost?"], 0, None, ("kost op plaats 2.", "kost goes second.")),
      CH(None, ["Wat eet je 's avonds?", "Wat eet je 's avonds."], 0, None, ("Een vraag eindigt met een vraagteken.", "A question ends with ?."))]),
    conj([("Wat ___ jij bij de lunch?", "drinken", "drink", "What do you drink at lunch?", "Vraag: drink jij — zonder t.", "Question: drink jij — no t."),
          ("Waar ___ Lars zijn vlees?", "kopen", "koopt", "Where does Lars buy his meat?", "Lars = hij → koopt", "Lars = he → koopt"),
          ("Wanneer ___ je?", "koken", "kook", "When do you cook?", "Vraag: kook je — zonder t.", "Question: kook je — no t."),
          ("Hoeveel boterhammen ___ jullie?", "eten", "eten", "How many slices of bread do you eat?", "jullie → eten", "jullie → eten"),
          ("Wie ___ er vanavond?", "koken", "kookt", "Who's cooking tonight?", "wie → hij-vorm: kookt", "who → he-form: kookt")]),
    order([(["wat", "eet", "jij", "'s", "ochtends"], "Wat eet jij 's ochtends?", "What do you eat in the morning?"),
           (["waar", "doe", "je", "boodschappen"], "Waar doe je boodschappen?", "Where do you do your shopping?"),
           (["hoeveel", "koffie", "drink", "je", "per", "dag"], "Hoeveel koffie drink je per dag?", "How much coffee do you drink a day?"),
           (["wanneer", "komen", "jullie"], "Wanneer komen jullie?", "When are you coming?")]),
    say([("Ask what someone eats in the morning.", "Wat eet jij 's ochtends?"), ("Ask where someone does their shopping.", "Waar doe jij boodschappen?"),
         ("Ask how much coffee someone drinks a day.", "Hoeveel koffie drink jij per dag?")]),
  ])

# ---------------------------------------------------------------- 4.9
lessons["t4-09"] = dict(number="4.9", nl="Appeltaart maken", en="Making apple pie",
  goals=["Talk about amounts: genoeg, meer, minder, de gram", "Use aan and uit: De oven is aan", "Say something silly happened: Dom!"],
  sections=[
    vocab([V("de taart", "the cake · the pie", "duh TAAHRT"), V("de appeltaart", "the apple pie", "duh AHP-pul-taahrt"), V("de gram", "the gram", "duh KHRAHM"),
           V("het ei · de eieren", "the egg · the eggs", "ut EY · duh EY-uh-ruh"), V("de oven", "the oven", "duh OH-vuh"),
           V("aan", "on", "AAHN"), V("uit", "off · out", "OWT"), V("koud", "cold", "KOWT"), V("genoeg", "enough", "khuh-NOOKH"), V("meer", "more", "MAYR"),
           V("minder", "less · fewer", "MIN-dur"), V("oké", "okay", "oh-KAY"), V("dom", "stupid · silly", "DOM"), V("de graad · de graden", "the degree · the degrees", "duh KHRAAHT · duh KHRAAH-duh")]),
    text("Een taart voor mama", "A cake for Mom", [
      L("Mama is morgen jarig. Zullen we een appeltaart maken?", "Mom's birthday is tomorrow. Shall we make an apple pie?", "Hugo"),
      L("Leuk! Hebben we genoeg appels?", "Fun! Do we have enough apples?", "Nina"), L("We hebben zes appels. Dat is genoeg.", "We have six apples. That's enough.", "Hugo"),
      L("En boter? We hebben tweehonderd gram nodig.", "And butter? We need two hundred grams.", "Nina"),
      L("Er is maar honderd gram. Ik koop meer boter.", "There's only a hundred grams. I'll buy more butter.", "Hugo"),
      L("Suiker hebben we wel. Driehonderd gram. Dat is te veel: we nemen minder.", "We do have sugar. Three hundred grams. That's too much: we'll use less.", "Nina"),
      L("En één ei. Oké!", "And one egg. Okay!", "Hugo"), L("Is de oven aan?", "Is the oven on?", "Nina"),
      L("Nee, hij is uit … en koud. Dom!", "No, it's off … and cold. Silly me!", "Hugo"), L("Zet hem maar aan: honderdvijfenzeventig graden.", "Go ahead and turn it on: a hundred and seventy-five degrees.", "Nina")]),
    info("Meer, minder, genoeg — en graden", "More, less, enough — and degrees", paragraphs=[
      "genoeg = enough · meer = more · minder = less. Ik wil meer koffie. Neem minder suiker. Is het genoeg?",
      "aan = on, uit = off: De oven is aan. De lamp is uit. Zet de oven aan = Turn the oven on.",
      "The Netherlands uses grams and degrees Celsius. 100 grams is about 3.5 ounces. 175 °C (honderdvijfenzeventig graden) is about 350 °F — a normal oven for cakes.",
      "Dom! = Stupid! — said about yourself after a silly mistake it's friendly. About someone else it's rude.",
      "Appeltaart is a Dutch classic: deep, with lots of apple and cinnamon (kaneel), eaten with whipped cream (slagroom)."],
      examples=[("We hebben genoeg appels.", "We have enough apples."), ("Ik wil minder suiker.", "I want less sugar."), ("De oven is aan.", "The oven is on.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De moeder van Hugo is morgen jarig.", True, "Hugo's mother has her birthday tomorrow.", "Ja: 'Mama is morgen jarig.'", "Yes."),
      TF("Ze hebben niet genoeg appels.", False, "They don't have enough apples.", "Nee, zes appels is genoeg.", "No, six apples is enough."),
      TF("Ze hebben genoeg boter.", False, "They have enough butter.", "Nee, ze hebben 100 gram en ze hebben 200 gram nodig.", "No: 100 g, but they need 200 g."),
      TF("Ze nemen minder suiker.", True, "They use less sugar.", "Ja, 300 gram is te veel.", "Yes, 300 g is too much."),
      TF("De oven is aan.", False, "The oven is on.", "Nee, de oven is uit en koud.", "No, it's off and cold.")]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Ik heb 500 gram kip. Ik wil 750 gram. Ik wil …", ["meer", "minder", "genoeg"], 0, "I have 500 g of chicken. I want 750 g. I want …", ("750 is meer dan 500.", "750 is more than 500.")),
      CH("Wil je nog koffie? — Nee, dank je. Ik heb …", ["genoeg", "meer", "koud"], 0, "More coffee? — No thanks. I have …", ("Ik heb genoeg = I have enough.", "enough = genoeg.")),
      CH("Dit is 600 gram vis. Ik wil 400 gram. Ik wil …", ["minder", "meer", "aan"], 0, "This is 600 g of fish. I want 400 g. I want …", ("400 is minder dan 600.", "400 is less than 600.")),
      CH("Het is donker. Doe de lamp …", ["aan", "uit", "koud"], 0, "It's dark. Turn the lamp …", ("Donker → lamp aan.", "Dark → lamp on.")),
      CH("We gaan slapen. Doe de tv …", ["uit", "aan", "meer"], 0, "We're going to sleep. Turn the TV …", ("Slapen → tv uit.", "Sleep → TV off.")),
      CH("IJs is …", ["koud", "warm", "aan"], 0, "Ice cream is …", ("IJs is koud.", "Ice cream is cold.")),
      CH("Ik ben mijn sleutel weer vergeten. …!", ["Dom", "Genoeg", "Oké"], 0, "I forgot my key again. …!", ("Een domme fout: Dom!", "A silly mistake: Dom!"))]),
    choice("Wat is het tegenovergestelde?", "What's the opposite?", [
      CH("aan", ["uit", "koud", "op"], 0, "on", ("aan – uit", "on – off")), CH("meer", ["minder", "genoeg", "dom"], 0, "more", ("meer – minder", "more – less")),
      CH("warm", ["koud", "uit", "klein"], 0, "hot", ("warm – koud", "hot – cold")), CH("groot", ["klein", "minder", "uit"], 0, "big", ("groot – klein", "big – small"))]),
    match("Zoek bij elkaar", "Find the pairs", [["de taart", "the cake"], ["het ei", "the egg"], ["de oven", "the oven"], ["de gram", "the gram"],
      ["genoeg", "enough"], ["meer", "more"], ["minder", "less"], ["koud", "cold"]]),
    order([(["we", "hebben", "genoeg", "appels"], "We hebben genoeg appels.", "We have enough apples."),
           (["de", "oven", "is", "aan"], "De oven is aan.", "The oven is on."),
           (["ik", "wil", "minder", "suiker"], "Ik wil minder suiker.", "I want less sugar.")]),
    say([("Ask: Do we have enough eggs?", "Hebben we genoeg eieren?"), ("Say: I want more cake.", "Ik wil meer taart."),
         ("Say: The oven is off.", "De oven is uit.")]),
  ])

# ---------------------------------------------------------------- 4.10
lessons["t4-10"] = dict(number="4.10", nl="De euro", en="The euro",
  goals=["Name the notes and coins: het briefje, de munt, de cent", "Read and say prices: € 2,50 = twee euro vijftig", "Ask: Hoeveel kost …? and use kosten, betalen, bijna"],
  sections=[
    vocab([V("de euro", "the euro", "duh UR-roh"), V("de cent", "the cent", "duh SENT"), V("het briefje · de briefjes", "the (bank) note · the notes", "ut BREEF-yuh · duh BREEF-yus"),
           V("de munt · de munten", "the coin · the coins", "duh MUHNT · duh MUHN-tuh"), V("het bedrag", "the amount", "ut buh-DRAHKH"),
           V("kosten · het kost", "to cost · it costs", "KOS-tuh · ut KOST"), V("Hoeveel kost het?", "How much is it?", "hoo-VAYL KOST ut"),
           V("betalen · ik betaal", "to pay · I pay", "buh-TAAH-luh · ik buh-TAAHL"), V("gebruiken · ik gebruik", "to use · I use", "khuh-BROW-kuh · ik khuh-BROWK"),
           V("verschillend · verschillende", "different", "vur-SKHIL-lunt · vur-SKHIL-lun-duh"), V("bijna", "almost", "BEY-nah"), V("samen", "together · in total", "SAAH-muh")]),
    info("Briefjes en munten", "Notes and coins", tableNl=True, table=[
      ["", ""], ["briefjes", "€ 5 · € 10 · € 20 · € 50 · € 100 · € 200 · (€ 500)"], ["munten", "1 · 2 · 5 · 10 · 20 · 50 cent · € 1 · € 2"]], paragraphs=[
      "There are seven different notes (verschillende briefjes) — but € 200 and € 500 notes are very rare; many shops don't accept big notes.",
      "Coins: 1, 2, 5, 10, 20 and 50 cent, € 1 and € 2. Dutch shops round cash payments to 5 cents, so 1 and 2 cent coins are hardly used. Most people pay by card anyway (4.15)."]),
    info("Prijzen lezen en zeggen", "Reading and saying prices", tableNl=True, table=[
      ["je schrijft", "je zegt"], ["€ 2,50", "twee euro vijftig · twee vijftig"], ["€ 6,24", "zes euro vierentwintig · zes vierentwintig"],
      ["€ 0,80", "tachtig cent"], ["€ 15,-", "vijftien euro"], ["€ 29,95", "negenentwintig vijfennegentig · bijna dertig euro"]], paragraphs=[
      "Dutch writes € before the amount and uses a comma for cents: € 2,50 (in the US: $2.50). ,- means 'no cents'.",
      "Saying it, you can drop 'euro' and 'cent': twee vijftig. Euro has no plural: tien euro (not euros)."],
      examples=[("Hoeveel kost de kaas?", "How much is the cheese?"), ("Het brood kost twee euro vijftig.", "The bread costs two fifty."), ("Dat is samen bijna tien euro.", "That's almost ten euros in total.")]),
    text("Bij de bakker", "At the bakery", [
      L("Goedemorgen! Wat mag het zijn?", "Good morning! What can I get you?", "bakker"),
      L("Een bruin brood, alstublieft. Hoeveel kost het?", "A loaf of brown bread, please. How much is it?", "Lars"),
      L("Twee euro negentig.", "Two ninety.", "bakker"), L("En hoeveel kosten de koekjes?", "And how much are the cookies?", "Lars"),
      L("Vier koekjes kosten drie euro.", "Four cookies cost three euros.", "bakker"), L("Doe maar vier koekjes.", "I'll take four cookies.", "Lars"),
      L("Dat is samen vijf euro negentig. Bijna zes euro.", "That's five ninety in total. Almost six euros.", "bakker"),
      L("Alstublieft, een briefje van tien.", "Here you go, a ten.", "Lars"), L("Dank u. U krijgt vier euro tien terug.", "Thank you. Here's four ten change.", "bakker")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lars koopt een wit brood.", False, "Lars buys white bread.", "Nee, een bruin brood.", "No, brown bread."),
      TF("Het brood kost € 2,90.", True, "The bread costs €2.90.", "Ja, twee euro negentig.", "Yes, two ninety."),
      TF("Vier koekjes kosten vier euro.", False, "Four cookies cost four euros.", "Nee, drie euro.", "No, three euros."),
      TF("Lars betaalt met een briefje van tien.", True, "Lars pays with a ten-euro note.", "Ja, een briefje van tien.", "Yes, a ten."),
      TF("Lars krijgt € 4,10 terug.", True, "Lars gets €4.10 back.", "Ja: 10 − 5,90 = 4,10.", "Yes: 10 − 5.90 = 4.10.")]),
    listen("Wat kost het?", "What does it cost?", [
      ("twee euro vijftig", ["€ 2,15", "€ 2,50", "€ 12,50"], 1), ("zes vierentwintig", ["€ 6,24", "€ 6,42", "€ 4,26"], 0),
      ("tachtig cent", ["€ 0,18", "€ 0,80", "€ 8,-"], 1), ("negentien vijfennegentig", ["€ 19,95", "€ 95,19", "€ 90,95"], 0),
      ("drie euro dertig", ["€ 3,13", "€ 13,30", "€ 3,30"], 2), ("vijftien euro", ["€ 50,-", "€ 15,-", "€ 5,15"], 1)]),
    choice("Hoe zeg je het?", "How do you say it?", [
      CH("€ 4,50", ["vier vijftig", "vijftig vier", "vier vijftien"], 0, None, ("Eerst de euro's, dan de centen: vier vijftig.", "Euros first, then cents: vier vijftig.")),
      CH("€ 1,99", ["één negenennegentig", "negenennegentig één", "één negentig"], 0, None, ("één euro negenennegentig.", "één (euro) negenennegentig.")),
      CH("€ 0,50", ["vijftig cent", "vijftig euro", "vijf cent"], 0, None, ("Geen euro's: vijftig cent.", "No euros: vijftig cent.")),
      CH("€ 20,-", ["twintig euro", "twintig cent", "twee euro"], 0, None, (",- = geen centen.", ",- = no cents.")),
      CH("€ 9,95", ["bijna tien euro", "bijna negen euro", "meer dan tien euro"], 0, None, ("9,95 is bijna 10.", "9.95 is almost 10."))]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Hoeveel ___ de appels?", ["kosten", "betalen", "munten"], 0, "How much are the apples?", ("De appels = zij → kosten.", "the apples = they → kosten.")),
      CH("Ik ___ met een briefje van twintig.", ["betaal", "kost", "gebruik"], 0, "I pay with a twenty.", ("ik betaal = I pay.", "I pay = ik betaal.")),
      CH("€ 1 en € 2 zijn ___.", ["munten", "briefjes", "bedragen"], 0, "€1 and €2 are coins.", ("€ 1 en € 2 zijn munten.", "€1 and €2 are coins.")),
      CH("Het ___ is € 12,40.", ["bedrag", "briefje", "bijna"], 0, "The amount is €12.40.", ("het bedrag = the amount.", "the amount = het bedrag.")),
      CH("Het is ___ vijf uur. Nog twee minuten!", ["bijna", "samen", "verschillend"], 0, "It's almost five o'clock. Two more minutes!", ("bijna = almost.", "almost = bijna.")),
      CH("Ik ___ altijd mijn fiets.", ["gebruik", "kost", "betaalt"], 0, "I always use my bike.", ("gebruiken = to use.", "to use = gebruiken."))]),
    conj([("Ik ___ met munten.", "betalen", "betaal", "I pay with coins.", "ik → betaal (aa)", "ik → betaal (aa)"),
          ("Wat ___ het brood?", "kosten", "kost", "How much is the bread?", "het brood = het → kost", "the bread = it → kost"),
          ("De tomaten ___ € 2,-.", "kosten", "kosten", "The tomatoes cost €2.", "de tomaten = zij → kosten", "the tomatoes = they → kosten"),
          ("Lars ___ met een briefje.", "betalen", "betaalt", "Lars pays with a note.", "Lars = hij → betaal + t", "Lars = he → betaal + t"),
          ("Wij ___ geen munten van één cent.", "gebruiken", "gebruiken", "We don't use one-cent coins.", "wij → gebruiken", "wij → gebruiken")]),
    say([("Ask how much the bread is.", "Hoeveel kost het brood?"), ("Say the price € 3,75.", "Drie vijfenzeventig."),
         ("Say: I pay with a twenty.", "Ik betaal met een briefje van twintig.")]),
  ])

# ---------------------------------------------------------------- 4.11
lessons["t4-11"] = dict(number="4.11", nl="Vragen maken (2)", en="Making questions (2): yes/no questions",
  goals=["Make a yes/no question: start with the verb", "Answer with ja or nee: Ja, ik … / Nee, ik … niet / geen …", "Tell a question from a statement"],
  sections=[
    vocab([V("het antwoord", "the answer", "ut AHNT-vohrt"), V("ja", "yes", "YAAH"), V("nee", "no", "NAY"), V("de honger", "hunger", "duh HONG-ur", "Ik heb honger = I'm hungry"),
           V("de dorst", "thirst", "duh DORST", "Ik heb dorst = I'm thirsty"), V("heel", "very", "HAYL"), V("Natuurlijk!", "Of course!", "naah-TEWR-luk")]),
    info("Het werkwoord op de eerste plaats", "The verb in first place", tableNl=True, table=[
      ["zin · sentence", "vraag · question"], ["Jij wilt een kopje koffie.", "Wil jij een kopje koffie?"], ["Teun gaat naar de markt.", "Gaat Teun naar de markt?"],
      ["De soep is klaar.", "Is de soep klaar?"], ["Jullie vinden het eten lekker.", "Vinden jullie het eten lekker?"]], paragraphs=[
      "In 4.8 a question started with a question word. A question without one starts with the VERB: Gaat Teun naar de markt?",
      "The answer begins with ja or nee: Ja, hij gaat naar de markt. Nee, hij gaat niet naar de markt.",
      "With jij the t falls off again: Jij koopt kip → Koop jij kip? Jij wilt koffie → Wil jij koffie?",
      "Nee + a noun with een or no article → geen: Heb je rijst? — Nee, ik heb geen rijst. Otherwise niet: Kom je? — Nee, ik kom niet.",
      "Honger and dorst go with hebben: Ik heb honger (literally: I have hunger)."],
      examples=[("Heb jij honger?", "Are you hungry?"), ("Ja, ik heb honger.", "Yes, I'm hungry."), ("Nee, ik eet geen vis.", "No, I don't eat fish.")]),
    text("Wat eten we vanavond?", "What are we having tonight?", [
      L("Heb jij honger?", "Are you hungry?", "Zoë"), L("Ja, heel erg! Koken we vanavond?", "Yes, very! Are we cooking tonight?", "Teun"),
      L("Natuurlijk. Heb jij rijst?", "Of course. Do you have rice?", "Zoë"), L("Nee, ik heb geen rijst. Wel aardappels.", "No, I don't have rice. But I have potatoes.", "Teun"),
      L("Eet je vis?", "Do you eat fish?", "Zoë"), L("Nee, ik eet geen vis.", "No, I don't eat fish.", "Teun"),
      L("Vind je kip lekker?", "Do you like chicken?", "Zoë"), L("Ja, kip vind ik heel lekker.", "Yes, I really like chicken.", "Teun"),
      L("Oké: aardappels met kip en bloemkool. Help je mij?", "Okay: potatoes with chicken and cauliflower. Will you help me?", "Zoë"),
      L("Ja, ik snijd de bloemkool!", "Yes, I'll cut the cauliflower!", "Teun")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Teun heeft honger.", True, "Teun is hungry.", "Ja, heel erg!", "Yes, very!"),
      TF("Teun heeft rijst.", False, "Teun has rice.", "Nee, hij heeft geen rijst, wel aardappels.", "No — potatoes, not rice."),
      TF("Teun eet geen vis.", True, "Teun doesn't eat fish.", "Ja: 'Ik eet geen vis.'", "Right."),
      TF("Ze eten vanavond kip.", True, "They're having chicken tonight.", "Ja, aardappels met kip en bloemkool.", "Yes, with potatoes and cauliflower."),
      TF("Zoë snijdt de bloemkool.", False, "Zoë cuts the cauliflower.", "Nee, Teun snijdt de bloemkool.", "No, Teun does.")]),
    choice("Vraag of zin?", "Question or sentence?", [
      CH("Eet jij vis", VW, 0, None, ("Het werkwoord staat vooraan: een vraag.", "Verb first: a question.")),
      CH("Hugo maakt een appeltaart", VW, 1, None, ("Hugo + werkwoord: een gewone zin.", "Hugo + verb: a normal sentence.")),
      CH("Staat de oven aan", VW, 0, None, ("Staat vooraan: een vraag.", "Verb first: a question.")),
      CH("Ik heb genoeg eieren", VW, 1, None, ("Ik + werkwoord: een zin.", "Ik + verb: a sentence.")),
      CH("Betaalt Lars met munten", VW, 0, None, ("Betaalt vooraan: een vraag.", "Verb first: a question.")),
      CH("Wij doen boodschappen op de markt", VW, 1, None, ("Wij + werkwoord: een zin.", "Wij + verb: a sentence."))]),
    choice("Is de vraag goed of fout?", "Is the question right or wrong?", [
      CH("Koopt jij vlees bij de slager?", GF, 1, "Do you buy meat at the butcher's?", ("Fout: Koop jij — zonder t.", "Wrong: Koop jij — no t.")),
      CH("Woont Elif in een dorp?", GF, 0, "Does Elif live in a village?", ("Goed.", "Right.")),
      CH("De wc is in de badkamer?", GF, 1, "Is the toilet in the bathroom?", ("Fout: Is de wc in de badkamer? — werkwoord eerst.", "Wrong: verb first — Is de wc …?")),
      CH("Drink je melk bij het eten?", GF, 0, "Do you drink milk with your meal?", ("Goed.", "Right.")),
      CH("Jullie hebben honger?", GF, 1, "Are you hungry?", ("Fout: Hebben jullie honger?", "Wrong: Hebben jullie honger?")),
      CH("Vind jij Nederlands moeilijk?", GF, 0, "Do you think Dutch is hard?", ("Goed: vind jij — zonder t.", "Right: vind jij — no t."))]),
    choice("Wat is de vraag?", "What's the question?", [
      CH("Ja, ik heb dorst.", ["Heb jij dorst?", "Hebt dorst jij?", "Jij hebt dorst?"], 0, "Yes, I'm thirsty.", ("Werkwoord eerst: Heb jij dorst?", "Verb first: Heb jij dorst?")),
      CH("Ja, de soep is klaar.", ["Is de soep klaar?", "De soep klaar is?", "Klaar de soep is?"], 0, "Yes, the soup is ready.", ("Is de soep klaar?", "Is de soep klaar?")),
      CH("Nee, hij komt niet.", ["Komt hij?", "Hij komt?", "Kom hij?"], 0, "No, he isn't coming.", ("Komt hij? (bij hij blijft de t)", "Komt hij? (the t stays with hij)")),
      CH("Ja, wij vinden het lekker.", ["Vinden jullie het lekker?", "Jullie vinden het lekker?", "Vindt jullie het lekker?"], 0, "Yes, we like it.", ("Vinden jullie …?", "Vinden jullie …?"))]),
    order([(["heb", "jij", "honger"], "Heb jij honger?", "Are you hungry?"),
           (["eet", "je", "vis"], "Eet je vis?", "Do you eat fish?"),
           (["gaat", "Teun", "naar", "de", "markt"], "Gaat Teun naar de markt?", "Is Teun going to the market?"),
           (["nee", "ik", "eet", "geen", "vlees"], "Nee, ik eet geen vlees.", "No, I don't eat meat.")]),
    say([("Ask a friend if they're hungry.", "Heb jij honger?"), ("Say: Yes, I'm thirsty.", "Ja, ik heb dorst."),
         ("Ask: Do you like chicken?", "Vind jij kip lekker?"), ("Answer: No, I don't eat meat.", "Nee, ik eet geen vlees.")]),
  ])

# ---------------------------------------------------------------- 4.12
lessons["t4-12"] = dict(number="4.12", nl="Op de markt", en="At the market",
  goals=["Buy something at the market: Mag ik een pond …, alstublieft?", "Know Dutch weights: de kilo, het pond, het ons", "Understand the seller: Anders nog iets? U krijgt … terug."],
  sections=[
    vocab([V("de verkoper", "the seller · the salesperson", "duh vur-KOH-pur"), V("Kan ik u helpen?", "Can I help you?", "KAHN ik ew HEL-puh"),
           V("de kilo", "the kilo", "duh KEE-loh"), V("het pond", "the pound (500 g)", "ut PONT"), V("het ons", "100 grams", "ut ONS"), V("de helft", "the half", "duh HELFT"),
           V("per", "per · a", "PER"), V("duur", "expensive", "DEWR"), V("de aardbei · de aardbeien", "the strawberry · the strawberries", "duh AAHRT-bey · duh AAHRT-bey-uh"),
           V("jong · oud", "young · old (cheese: mild · aged)", "YONG · OWT"), V("Anders nog iets?", "Anything else?", "AHN-durs nokh EETS"),
           V("terug", "back", "tuh-RUHKH"), V("U krijgt … terug.", "Here's … change.", "ew KREYKHT … tuh-RUHKH"), V("Fijne dag!", "Have a nice day!", "FEY-nuh DAHKH"),
           V("U ook!", "You too!", "ew OHK")]),
    info("Een kilo, een pond, een ons", "Dutch weights", tableNl=True, table=[
      ["", "gram", "US"], ["een kilo", "1000 g", "2.2 lb"], ["een pond", "500 g", "1.1 lb"], ["een ons", "100 g", "3.5 oz"]], paragraphs=[
      "A pond is half a kilo (de helft van een kilo). At the market and the cheese counter people still say pond and ons: Mag ik een pond aardbeien? Twee ons kaas, alstublieft.",
      "Handy for Americans: a Dutch pond (500 g) is just a little more than a US pound (454 g).",
      "Cheese: jong (young, mild), belegen (in between) and oud (old, aged, strong).",
      "At the market you say u to the seller, and you'll often hear Anders nog iets? (anything else?) — answer Nee, dank u or name the next thing."],
      examples=[("Mag ik een pond aardbeien, alstublieft?", "Can I have a pound of strawberries, please?"), ("Twee ons jonge kaas, graag.", "Two hundred grams of young cheese, please."), ("De aardbeien kosten vier euro per kilo.", "The strawberries are four euros a kilo.")]),
    text("Roos op de markt", "Roos at the market", [
      L("Goedemorgen! Kan ik u helpen?", "Good morning! Can I help you?", "verkoper"),
      L("Ja, graag. Hoeveel kosten de aardbeien?", "Yes, please. How much are the strawberries?", "Roos"),
      L("Vier euro per kilo.", "Four euros a kilo.", "verkoper"), L("Dat is duur! Mag ik een pond, alstublieft?", "That's expensive! Can I have a pound, please?", "Roos"),
      L("Een pond aardbeien, twee euro. Anders nog iets?", "A pound of strawberries, two euros. Anything else?", "verkoper"),
      L("Ja, drie ons jonge kaas.", "Yes, three hundred grams of young cheese.", "Roos"),
      L("Alstublieft. Dat is samen zes euro vijftig.", "Here you are. That's six fifty in total.", "verkoper"),
      L("Ik heb een briefje van tien.", "I have a ten.", "Roos"), L("Dank u. U krijgt drie euro vijftig terug. Fijne dag!", "Thank you. Here's three fifty change. Have a nice day!", "verkoper"),
      L("Dank u wel. U ook!", "Thank you. You too!", "Roos")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De aardbeien kosten vier euro per kilo.", True, "The strawberries are four euros a kilo.", "Ja, vier euro per kilo.", "Yes."),
      TF("Roos vindt de aardbeien goedkoop.", False, "Roos thinks the strawberries are cheap.", "Nee, ze zegt: 'Dat is duur!'", "No, she says they're expensive."),
      TF("Roos koopt een kilo aardbeien.", False, "Roos buys a kilo of strawberries.", "Nee, een pond: de helft van een kilo.", "No, a pound: half a kilo."),
      TF("Roos koopt ook kaas.", True, "Roos also buys cheese.", "Ja, drie ons jonge kaas.", "Yes, 300 g of young cheese."),
      TF("Roos betaalt € 6,50.", True, "Roos pays €6.50.", "Ja, zes euro vijftig.", "Yes, six fifty."),
      TF("Roos krijgt € 4,50 terug.", False, "Roos gets €4.50 back.", "Nee: 10 − 6,50 = 3,50.", "No: 10 − 6.50 = 3.50.")]),
    choice("Hoeveel is het?", "How much is it?", [
      CH("Een pond is …", ["100 gram", "500 gram", "1000 gram"], 1, "A pound is …", ("Een pond = 500 gram.", "A pond = 500 g.")),
      CH("Een ons is …", ["100 gram", "500 gram", "1000 gram"], 0, "An ons is …", ("Een ons = 100 gram.", "An ons = 100 g.")),
      CH("De helft van een kilo is …", ["een ons", "een pond", "twee kilo"], 1, "Half a kilo is …", ("500 gram = een pond.", "500 g = a pond.")),
      CH("Twee pond is …", ["een kilo", "twee ons", "twee kilo"], 0, "Two pounds is …", ("2 × 500 = 1000 gram = een kilo.", "2 × 500 g = 1 kilo.")),
      CH("Vijf ons is …", ["een pond", "een kilo", "vijftig gram"], 0, "Five ons is …", ("5 × 100 = 500 gram = een pond.", "5 × 100 g = a pond.")),
      CH("Aardbeien: € 4,- per kilo. Een pond kost …", ["€ 2,-", "€ 4,-", "€ 8,-"], 0, "Strawberries: €4 a kilo. A pound costs …", ("De helft van € 4,- = € 2,-.", "Half of €4 = €2."))]),
    choice("Wat zeg je?", "What do you say?", [
      CH("The seller asks: 'Anders nog iets?' You don't want anything else.", ["Nee, dank u.", "Ja, graag.", "U ook!"], 0, None, ("Nee, dank u = no, thank you.", "No, thank you.")),
      CH("The seller says: 'Fijne dag!'", ["U ook!", "Anders nog iets?", "Dat is duur!"], 0, None, ("U ook = you too.", "You too.")),
      CH("You want 500 grams of strawberries.", ["Mag ik een pond aardbeien?", "Mag ik een ons aardbeien?", "Mag ik een kilo aardbeien?"], 0, None, ("500 gram = een pond.", "500 g = een pond.")),
      CH("Something costs a lot of money.", ["Dat is duur!", "Dat is genoeg!", "Fijne dag!"], 0, None, ("Veel geld = duur.", "Lots of money = duur.")),
      CH("The seller wants to help you. She says:", ["Kan ik u helpen?", "U krijgt twee euro terug.", "Dank u wel."], 0, None, ("Kan ik u helpen? = Can I help you?", "Can I help you?"))]),
    listen("Wat hoor je?", "What do you hear?", [
      ("een pond", ["een ons", "een pond", "een kilo"], 1), ("twee ons kaas", ["twee ons kaas", "twee kilo kaas", "twaalf ons kaas"], 0),
      ("vijf euro per kilo", ["€ 5,- per kilo", "€ 5,- per pond", "€ 15,- per kilo"], 0), ("Anders nog iets?", ["Kan ik u helpen?", "Anders nog iets?", "Fijne dag!"], 1)]),
    order([(["mag", "ik", "een", "pond", "aardbeien"], "Mag ik een pond aardbeien?", "Can I have a pound of strawberries?"),
           (["u", "krijgt", "twee", "euro", "terug"], "U krijgt twee euro terug.", "Here's two euros change."),
           (["de", "kaas", "is", "duur"], "De kaas is duur.", "The cheese is expensive.")]),
    say([("Ask for a pound of strawberries.", "Mag ik een pond aardbeien, alstublieft?"), ("Ask how much the cheese is.", "Hoeveel kost de kaas?"),
         ("Answer 'Anything else?' with no.", "Nee, dank u."), ("Wish the seller a nice day.", "Fijne dag!")]),
  ])

# ---------------------------------------------------------------- 4.13
FOLDER = [["", "van", "voor"], ["bananen · 1 kg", "€ 1,89", "€ 1,29"], ["peren · 1 kg", "€ 2,49", "€ 1,99"], ["sinaasappels · 2 kg", "€ 3,29", "€ 2,49"],
          ["citroenen · 4 stuks", "€ 1,49", "€ 0,99"], ["druiven · 500 g", "€ 2,79", "€ 2,19"], ["wortels · 1 kg", "€ 1,19", "€ 0,89"],
          ["sla · 1 stuk", "€ 1,29", "€ 0,99"], ["komkommer", "", "€ 0,79 · 1 + 1 gratis"], ["aardappels · zak 3 kg", "", "€ 2,99"]]
lessons["t4-13"] = dict(number="4.13", nl="Van € 1,50 voor € 0,99!", en="Was €1.50, now €0.99!",
  goals=["Read a supermarket ad: van … voor …, gratis, 1 + 1 gratis", "Name fruit and vegetables: de banaan, de peer, de sinaasappel, de druif …", "Compare prices: Wat is goedkoper?"],
  sections=[
    vocab([V("het fruit", "fruit", "ut FROWT"), V("de banaan · de bananen", "the banana · the bananas", "duh bah-NAAHN · duh bah-NAAH-nuh"),
           V("de peer · de peren", "the pear · the pears", "duh PAYR · duh PAY-ruh"), V("de sinaasappel · de sinaasappels", "the orange · the oranges", "duh SEE-naahs-ahp-pul · duh SEE-naahs-ahp-puls"),
           V("de citroen · de citroenen", "the lemon · the lemons", "duh see-TROON · duh see-TROO-nuh"), V("de druif · de druiven", "the grape · the grapes", "duh DROWF · duh DROW-vuh"),
           V("de komkommer", "the cucumber", "duh kom-KOM-mur"), V("de sla", "the lettuce", "duh SLAAH"), V("de boon · de bonen", "the bean · the beans", "duh BOHN · duh BOH-nuh"),
           V("de zak", "the bag (plastic, paper)", "duh ZAHK"), V("in de aanbieding", "on sale", "in duh AAHN-bee-ding"), V("gratis", "free (no money)", "KHRAAH-tis"), V("alle", "all", "AHL-luh"),
           V("de soort · de soorten", "the kind · the kinds", "duh SOHRT · duh SOHR-tuh"), V("van … voor …", "was … now …", "fahn … fohr …"), V("goedkoop", "cheap", "khoot-KOHP")]),
    info("De folder van De Fruitkraam", "The ad from De Fruitkraam (a made-up shop)", tableNl=True, table=FOLDER, paragraphs=[
      "Van € 1,89 voor € 1,29 = it was € 1,89, now it's € 1,29. That's how every Dutch ad shows a sale.",
      "1 + 1 gratis = buy one, get one free: the second one costs € 0,00. Gratis = free of charge (vrij is free as in freedom).",
      "Druiven: alle soorten = all kinds of grapes, green and red.",
      "Plurals again: banaan → bananen (aa → a, like wonen), druif → druiven (f → v, like 3.11), peer → peren."]),
    text("Wat kopen we?", "What shall we buy?", [
      L("Kijk, de folder! Bananen zijn in de aanbieding.", "Look, the ad! Bananas are on sale.", "Nina"), L("Hoeveel kosten ze?", "How much are they?", "Bas"),
      L("Van € 1,89 voor € 1,29.", "Was one eighty-nine, now one twenty-nine.", "Nina"),
      L("Goedkoop! En de komkommers: één plus één gratis.", "Cheap! And the cucumbers: buy one, get one free.", "Bas"),
      L("Dan nemen we twee komkommers en betalen we er één.", "Then we take two cucumbers and pay for one.", "Nina"),
      L("Druiven vind ik lekker. Alle soorten zijn in de aanbieding.", "I like grapes. All kinds are on sale.", "Bas"),
      L("Oké, een pond druiven. En sinaasappels?", "Okay, a pound of grapes. And oranges?", "Nina"), L("Nee, we hebben nog genoeg.", "No, we still have enough.", "Bas")]),
    choice("Lees de folder", "Read the ad", [
      CH("Hoeveel kost een kilo bananen nu?", ["€ 1,89", "€ 1,29", "€ 0,99"], 1, "How much is a kilo of bananas now?", ("Van € 1,89 voor € 1,29: nu € 1,29.", "Now €1.29.")),
      CH("Hoeveel kost de tweede komkommer?", ["€ 0,79", "€ 0,00", "€ 1,58"], 1, "How much is the second cucumber?", ("1 + 1 gratis: de tweede is gratis.", "Buy one, get one free.")),
      CH("Hoeveel citroenen krijg je voor € 0,99?", ["1", "2", "4"], 2, "How many lemons do you get for €0.99?", ("4 stuks voor € 0,99.", "Four for €0.99.")),
      CH("Hoeveel kilo is de zak aardappels?", ["1 kilo", "3 kilo", "5 kilo"], 1, "How many kilos is the bag of potatoes?", ("Een zak van 3 kilo.", "A 3-kilo bag.")),
      CH("Wat kost meer: 1 kilo peren of 1 kilo bananen?", ["de peren", "de bananen"], 0, "What costs more: a kilo of pears or a kilo of bananas?", ("Peren € 1,99, bananen € 1,29.", "Pears €1.99, bananas €1.29.")),
      CH("Wat kost minder: een sla of 500 gram druiven?", ["de sla", "de druiven"], 0, "What costs less: a head of lettuce or 500 g of grapes?", ("Sla € 0,99, druiven € 2,19.", "Lettuce €0.99, grapes €2.19.")),
      CH("Welke druiven zijn in de aanbieding?", ["alleen groene", "alleen rode", "alle soorten"], 2, "Which grapes are on sale?", ("Alle soorten druiven.", "All kinds."))]),
    match("Zoek bij elkaar", "Find the pairs", [["de banaan", "the banana"], ["de peer", "the pear"], ["de sinaasappel", "the orange"], ["de citroen", "the lemon"],
      ["de druiven", "the grapes"], ["de komkommer", "the cucumber"], ["de sla", "the lettuce"], ["de bonen", "the beans"]]),
    choice("Welk woord past niet?", "Which word doesn't fit?", [
      CH(None, ["de banaan", "de peer", "de citroen", "de stoel"], 3, None, ("Een stoel is geen fruit.", "A chair isn't fruit.")),
      CH(None, ["de sla", "de wortel", "de bonen", "de euro"], 3, None, ("De euro is geld, geen groente.", "The euro is money, not a vegetable.")),
      CH(None, ["gratis", "goedkoop", "in de aanbieding", "de zak"], 3, None, ("Een zak is een ding, geen prijs.", "A bag is a thing, not a price.")),
      CH(None, ["de druiven", "de sinaasappels", "de bananen", "de lepels"], 3, None, ("Lepels eet je niet!", "You don't eat spoons!"))]),
    choice("Wat betekent bijna hetzelfde?", "What means almost the same?", [
      CH("De tweede komkommer is gratis.", ["De tweede komkommer kost € 0,-.", "De tweede komkommer kost € 1,-."], 0, None, ("gratis = € 0,-.", "free = €0.")),
      CH("Ik koop twee soorten brood.", ["Ik koop twee verschillende broden.", "Ik koop twee bruine broden."], 0, None, ("twee soorten = twee verschillende.", "two kinds = two different ones.")),
      CH("Ik koop fruit.", ["Ik koop peren.", "Ik koop bonen."], 0, None, ("Peren zijn fruit; bonen zijn groente.", "Pears are fruit; beans are vegetables.")),
      CH("Alle druiven kosten € 1,99.", ["De groene en de rode druiven kosten € 1,99.", "Alleen de rode druiven kosten € 1,99."], 0, None, ("alle = allemaal.", "all = all of them."))]),
    spell([("peren", "pears"), ("bananen", "bananas"), ("bonen", "beans"), ("fruit", "fruit"), ("citroen", "lemon"), ("wortels", "carrots")]),
    say([("Say: The bananas are cheap.", "De bananen zijn goedkoop."), ("Say: Buy one, get one free!", "Eén plus één gratis!"),
         ("Say: I like grapes.", "Ik vind druiven lekker.")]),
  ])

# ---------------------------------------------------------------- 4.14
def LG(word, n, split):
    return CH(word, N123, n - 1, None, (split + f" — {n} " + ("lettergreep" if n == 1 else "lettergrepen") + ".", split + f" — {n} syllable" + ("" if n == 1 else "s") + "."))
lessons["t4-14"] = dict(number="4.14", nl="Su-per-markt", en="Syllables: su-per-markt",
  goals=["Split a word into syllables (lettergrepen)", "Count syllables: één, twee, drie", "See how syllables explain the spelling of long and short vowels"],
  sections=[
    vocab([V("de lettergreep · de lettergrepen", "the syllable · the syllables", "duh LET-tur-khrayp · duh LET-tur-khray-puh"), V("het stukje", "the little piece", "ut STUHK-yuh"),
           V("verdelen", "to divide · to split", "vur-DAY-luh"), V("de klinker", "the vowel", "duh KLIN-kur"), V("de medeklinker", "the consonant", "duh MAY-duh-klin-kur")]),
    info("Een woord in stukjes", "A word in pieces", tableNl=True, table=[
      ["", ""], ["één lettergreep", "kaas · sla · pond"], ["twee lettergrepen", "bo-ter · bak-ker · ap-pel"], ["drie lettergrepen", "su-per-markt · ver-ko-per · aard-ap-pel"]], paragraphs=[
      "Every syllable has one vowel sound (a, ee, oe, ui …). Count the vowel sounds and you know the number of syllables. Clap along while you say the word!",
      "One consonant between two vowels goes to the NEXT syllable: bo-ter, ma-ken, ta-fel.",
      "Two consonants between vowels: split them: bak-ker, kof-fie, mor-gen.",
      "This is why spelling works the way it does (3.6): a syllable that ends in a vowel needs only one letter for a long sound — bo-ter, not boo-ter. Bak-ker has a short a, so the k is doubled."],
      examples=[("su-per-markt", "supermarket (3 syllables)"), ("bo-ter-ham", "slice of bread (3 syllables)"), ("bloem-kool", "cauliflower (2 syllables)")]),
    repeat([("su-per-markt", "supermarket"), ("ver-ko-per", "seller"), ("bo-ter-ham", "slice of bread"), ("aard-ap-pel", "potato"), ("ap-pel-taart", "apple pie"),
            ("ge-zel-lig", "cozy")], title="Zeg na en klap", en="Repeat and clap each syllable"),
    choice("Hoeveel lettergrepen heeft het woord?", "How many syllables does the word have?", [
      LG("kaas", 1, "kaas"), LG("boter", 2, "bo-ter"), LG("ontbijt", 2, "ont-bijt"), LG("komkommer", 3, "kom-kom-mer"), LG("brood", 1, "brood"),
      LG("tomaat", 2, "to-maat"), LG("citroen", 2, "ci-troen"), LG("banaan", 2, "ba-naan"), LG("aardbeien", 3, "aard-bei-en"), LG("sla", 1, "sla"),
      LG("lepel", 2, "le-pel"), LG("goedkoop", 2, "goed-koop")]),
    choice("Waar is de streep?", "Where does the word split?", [
      CH("koffie", ["kof-fie", "ko-ffie", "koff-ie"], 0, None, ("Twee medeklinkers (ff): kof-fie.", "Two consonants: split them — kof-fie.")),
      CH("maken", ["mak-en", "ma-ken", "m-aken"], 1, None, ("Eén medeklinker gaat naar de volgende lettergreep: ma-ken.", "One consonant goes to the next syllable: ma-ken.")),
      CH("winkel", ["wi-nkel", "win-kel", "wink-el"], 1, None, ("n en k: win-kel.", "n and k split: win-kel.")),
      CH("peper", ["pep-er", "pe-per", "pe-pe-r"], 1, None, ("Eén p: pe-per.", "One p: pe-per.")),
      CH("lekker", ["lek-ker", "le-kker", "lekk-er"], 0, None, ("kk: lek-ker.", "kk: lek-ker.")),
      CH("minuten", ["mi-nu-ten", "min-ut-en", "mi-nut-en"], 0, None, ("mi-nu-ten: elke keer één medeklinker.", "One consonant each time: mi-nu-ten."))]),
    choice("Eén of twee letters?", "One or two letters?", [
      CH("bo-ter: de o is lang. Schrijf je o of oo?", ["boter", "booter"], 0, None, ("Lang + einde van de lettergreep: één o.", "Long vowel at the end of a syllable: one o.")),
      CH("ba-na-nen: schrijf je bananen of baanaanen?", ["bananen", "baanaanen"], 0, None, ("Elke a aan het eind van een lettergreep: één a.", "One a at the end of each syllable.")),
      CH("De a in 'bakker' is kort. Schrijf je bakker of baker?", ["bakker", "baker"], 0, None, ("Kort: dubbele medeklinker (kk).", "Short: double the consonant (kk).")),
      CH("ap-pel: de a is kort. Schrijf je appel of apel?", ["appel", "apel"], 0, None, ("Kort: pp.", "Short: pp."))]),
    listen("Hoeveel lettergrepen hoor je?", "How many syllables do you hear?", [
      ("bloemkool", N123, 1), ("vlees", N123, 0), ("boodschappen", N123, 2), ("verkoper", N123, 2), ("wortel", N123, 1), ("supermarkt", N123, 2)]),
    say([("Say 'supermarkt' and clap the syllables.", "su-per-markt"), ("Say 'boterham' slowly, piece by piece.", "bo-ter-ham"),
         ("Say 'appeltaart' and clap.", "ap-pel-taart")]),
  ])

# ---------------------------------------------------------------- 4.15
lessons["t4-15"] = dict(number="4.15", nl="In de supermarkt", en="At the supermarket",
  goals=["Pay at the checkout: Mag ik pinnen?", "Understand the cashier: Wilt u de bon? Heeft u een tas nodig?", "Use want (because), daarna (after that) and mee"],
  sections=[
    vocab([V("het pak · de pakken", "the carton · the pack", "ut PAHK · duh PAHK-kuh"), V("in de aanbieding", "on sale", "in duh AAHN-bee-ding"),
           V("goedkoop", "cheap", "khoot-KOHP"), V("de kassa", "the checkout · the register", "duh KAHS-sah"), V("pinnen · ik pin", "to pay by debit card · I pay by card", "PIN-nuh · ik PIN"),
           V("contant", "(in) cash", "kon-TAHNT"), V("het geld", "the money", "ut KHELT"), V("de bon", "the receipt", "duh BON"),
           V("de zegel · de zegels", "the (savings) stamp · the stamps", "duh ZAY-khul · duh ZAY-khuls"), V("het boodschappenlijstje", "the shopping list", "ut BOHT-skhahp-puh-leys-yuh"),
           V("iets", "something", "EETS"), V("mee", "along · with (me)", "MAY"), V("daarna", "after that · then", "DAAHR-nah"), V("want", "because · since", "VAHNT")]),
    text("Floor in de supermarkt", "Floor at the supermarket", [
      L("Floor heeft een boodschappenlijstje: melk, kaas, brood en koffie.", "Floor has a shopping list: milk, cheese, bread and coffee."),
      L("Ze pakt twee pakken melk.", "She takes two cartons of milk."),
      L("Koffie is in de aanbieding: twee pakken voor vijf euro. Dat is goedkoop!", "Coffee is on sale: two packs for five euros. That's cheap!"),
      L("Ze pakt ook iets lekkers: een zak drop.", "She also grabs something tasty: a bag of Dutch licorice."),
      L("Daarna gaat ze naar de kassa.", "After that she goes to the checkout."),
      L("Hallo! Spaart u zegels?", "Hello! Are you collecting stamps?", "kassamedewerker"),
      L("Nee, dank u. Mag ik pinnen? Ik heb geen contant geld mee.", "No, thank you. Can I pay by card? I don't have any cash with me.", "Floor"),
      L("Ja hoor. Dat is dan vijftien euro tachtig.", "Sure. That'll be fifteen eighty.", "kassamedewerker"),
      L("Wilt u de bon?", "Would you like the receipt?", "kassamedewerker"), L("Nee, dank u. Ik heb een tas mee.", "No, thank you. I brought a bag.", "Floor"),
      L("Fijne dag!", "Have a nice day!", "kassamedewerker"), L("Dank u, tot ziens!", "Thank you, goodbye!", "Floor")]),
    info("Betalen in Nederland", "Paying in the Netherlands", paragraphs=[
      "pinnen = paying with your debit card (de pinpas) — by far the most common way to pay. Some shops say Alleen pinnen (card only). Mag ik pinnen? = Can I pay by card? Contactless phone payment counts as pinnen too.",
      "Bring your own bag: plastic bags cost money. You also pack your own groceries at the checkout.",
      "Many supermarkets give zegels (savings stamps) or have a loyalty app for discounts. You can always say Nee, dank u.",
      "want = because. After want the word order stays normal: Ik pin, want ik heb geen geld mee.",
      "mee = along, with you: Ik heb een tas mee (I've brought a bag). Ga je mee? (Are you coming along?)",
      "daarna = after that: Eerst de melk, daarna de kaas."],
      examples=[("Mag ik pinnen?", "Can I pay by card?"), ("Ik pin, want ik heb geen geld mee.", "I'll pay by card, because I don't have cash on me."), ("Daarna gaan we naar huis.", "After that we go home.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Floor koopt melk.", True, "Floor buys milk.", "Ja, twee pakken melk.", "Yes, two cartons."),
      TF("Koffie is duur in de supermarkt.", False, "Coffee is expensive at the supermarket.", "Nee, koffie is in de aanbieding: goedkoop!", "No, it's on sale: cheap!"),
      TF("Floor wil zegels.", False, "Floor wants stamps.", "Nee: 'Nee, dank u.'", "No, thank you."),
      TF("Floor betaalt contant.", False, "Floor pays in cash.", "Nee, ze pint. Ze heeft geen contant geld mee.", "No, she pays by card — no cash with her."),
      TF("Floor wil de bon niet.", True, "Floor doesn't want the receipt.", "Ja: 'Nee, dank u.'", "Right: no thanks."),
      TF("Floor heeft een tas mee.", True, "Floor brought a bag.", "Ja: 'Ik heb een tas mee.'", "Yes.")]),
    match("Zoek bij elkaar", "Find the pairs", [["de kassa", "the checkout"], ["de bon", "the receipt"], ["het geld", "the money"], ["pinnen", "to pay by card"],
      ["het pak", "the carton"], ["de zegels", "the stamps"], ["goedkoop", "cheap"], ["contant", "cash"]]),
    choice("Welk woord is weg?", "Which word is missing?", [
      CH("Eerst ga ik naar de bakker. ___ ga ik naar de slager.", ["Daarna", "Want", "Iets"], 0, "First I go to the bakery. After that I go to the butcher's.", ("daarna = after that.", "after that = daarna.")),
      CH("Ik eet veel fruit, ___ ik vind fruit lekker.", ["want", "daarna", "mee"], 0, "I eat a lot of fruit, because I like fruit.", ("want = because.", "because = want.")),
      CH("De kaas is ___: van € 4,- voor € 3,-.", ["in de aanbieding", "de bon", "het pak"], 0, "The cheese is on sale: was €4, now €3.", ("Van … voor …: in de aanbieding.", "Was … now …: on sale.")),
      CH("Ik betaal met mijn pinpas. Ik ___.", ["pin", "kassa", "bon"], 0, "I pay with my debit card. I pay by card.", ("pinnen = met de pinpas betalen.", "pinnen = paying by card.")),
      CH("Wil je ___ drinken? — Ja, een glas water.", ["iets", "mee", "want"], 0, "Would you like something to drink? — Yes, a glass of water.", ("iets = something.", "something = iets.")),
      CH("Ik ga naar de markt. Ga je ___?", ["mee", "iets", "daarna"], 0, "I'm going to the market. Are you coming along?", ("Ga je mee? = Are you coming along?", "Coming along = mee.")),
      CH("Ik kan geen nieuwe fiets kopen, want ik heb geen ___.", ["geld", "bon", "kassa"], 0, "I can't buy a new bike, because I have no money.", ("Kopen kost geld.", "Buying costs money."))]),
    choice("Wat zeg je?", "What do you say?", [
      CH("You want to pay with your debit card.", ["Mag ik pinnen?", "Wilt u de bon?", "Spaart u zegels?"], 0, None, ("Mag ik pinnen?", "Can I pay by card?")),
      CH("The cashier asks: 'Spaart u zegels?' You don't want them.", ["Nee, dank u.", "Ja, ik pin.", "Daarna."], 0, None, ("Nee, dank u.", "No, thank you.")),
      CH("The cashier asks if you want the receipt. You do.", ["Ja, graag.", "Nee, ik heb geen geld.", "Fijne dag!"], 0, None, ("Ja, graag = yes, please.", "Yes, please.")),
      CH("You explain: you're paying by card because you have no cash.", ["Ik pin, want ik heb geen contant geld.", "Ik pin, daarna ik heb geen contant geld.", "Want ik pin, geen geld."], 0, None, ("want + gewone volgorde: want ik heb …", "want + normal order: want ik heb …"))]),
    order([(["mag", "ik", "pinnen"], "Mag ik pinnen?", "Can I pay by card?"),
           (["wilt", "u", "de", "bon"], "Wilt u de bon?", "Would you like the receipt?"),
           (["ik", "pin", "want", "ik", "heb", "geen", "geld", "mee"], "Ik pin, want ik heb geen geld mee.", "I'll pay by card, because I have no money with me."),
           (["daarna", "gaat", "ze", "naar", "de", "kassa"], "Daarna gaat ze naar de kassa.", "After that she goes to the checkout.")]),
    say([("Ask if you can pay by card.", "Mag ik pinnen?"), ("Say no to the stamps, politely.", "Nee, dank u."),
         ("Say you'd like the receipt.", "Ja, graag."), ("Say goodbye to the cashier.", "Dank u, tot ziens!")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
