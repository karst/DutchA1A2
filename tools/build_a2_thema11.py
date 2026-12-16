"""A2 · Thema 11 'Mijn nieuwe leven' — lessons t11-01 … t11-13 (reference generator; edit the JSON directly afterwards).
A2 is built from public sources (KNM eindtermen 2024, nt2taalmenu.nl A2 grammar list), not from a textbook — see the
project doc plan-a2.md. All texts, names, sentences and exercises are written for this site."""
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

# ---------------------------------------------------------------- 11.1
lessons["t11-01"] = dict(number="11.1", nl="Even voorstellen", en="Introducing yourself — the longer version",
  goals=["Tell more about yourself: where you're from, how long you've lived here, your work and family", "Use sinds (since) and al (already): Ik woon hier al twee jaar", "Ask follow-up questions to keep a conversation going"],
  sections=[
    vocab([V("even", "just · for a moment", "AY-vuh", "Mag ik me even voorstellen? = May I just introduce myself?"),
           V("sinds", "since", "SINTS"), V("al", "already", "AHL"), V("geleden", "ago", "khuh-LAY-duh"),
           V("verhuizen naar", "to move to", "vur-HOW-zuh naahr"), V("de partner", "the partner", "duh PAHRT-nur"),
           V("het beroep", "the profession · the job", "ut buh-ROOP"), V("werken als", "to work as", "VER-kuh AHLS"),
           V("de hobby · de hobby's", "the hobby · the hobbies", "duh HOB-bee · duh HOB-bees"), V("eigenlijk", "actually", "EY-khun-luk"),
           V("het Amerikaans", "American English (the language)", "ut ah-may-ree-KAAHNS"), V("Hoe lang …?", "How long …?", "hoo LAHNG")]),
    text("Op de taalcursus", "At the language course", [
      L("Welkom! Wie wil zich even voorstellen?", "Welcome! Who would like to introduce themselves?", "docent"),
      L("Ik! Ik ben Taylor. Ik kom uit Ohio, in Amerika.", "Me! I'm Taylor. I'm from Ohio, in America.", "Taylor"),
      L("Ik woon sinds maart in Utrecht. Mijn partner is Nederlands.", "I've lived in Utrecht since March. My partner is Dutch.", "Taylor"),
      L("Ik werk als grafisch ontwerper. Ik werk vanuit huis.", "I work as a graphic designer. I work from home.", "Taylor"),
      L("Hoe lang leer je al Nederlands?", "How long have you been learning Dutch?", "docent"),
      L("Een jaar. Ik begon een jaar geleden met een app.", "A year. I started a year ago with an app.", "Taylor"),
      L("En wat zijn je hobby's?", "And what are your hobbies?", "docent"),
      L("Ik fiets graag en ik kook graag. Eigenlijk eet ik nog liever!", "I like cycling and cooking. Actually, I like eating even more!", "Taylor")]),
    info("Sinds, al en geleden", "Since, already and ago", paragraphs=[
      "Dutch uses the PRESENT tense for something that started in the past and is still going on: Ik woon hier al twee jaar = I have lived here for two years (and still do). English uses 'have lived'; Dutch just says 'woon'.",
      "sinds + a moment: sinds maart, sinds 2024. al + a period: al twee jaar, al een week.",
      "geleden = ago, after the period: twee jaar geleden, een week geleden.",
      "Ik werk als … = I work as a … (no 'een'!): Ik werk als docent. Ik ben docent."],
      examples=[("Ik woon al drie jaar in Nederland.", "I've been living in the Netherlands for three years."), ("Ik leer sinds januari Nederlands.", "I've been learning Dutch since January."), ("Ik ben twee jaar geleden verhuisd.", "I moved two years ago.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor komt uit Canada.", False, "Taylor is from Canada.", "Nee, Taylor komt uit Ohio, in Amerika.", "No, from Ohio, in America."),
      TF("Taylor woont sinds maart in Utrecht.", True, "Taylor has lived in Utrecht since March.", "Ja, sinds maart.", "Yes, since March."),
      TF("De partner van Taylor is Amerikaans.", False, "Taylor's partner is American.", "Nee, de partner is Nederlands.", "No, the partner is Dutch."),
      TF("Taylor werkt op een kantoor.", False, "Taylor works in an office.", "Nee, Taylor werkt vanuit huis.", "No, from home."),
      TF("Taylor leert al een jaar Nederlands.", True, "Taylor has been learning Dutch for a year.", "Ja, een jaar, eerst met een app.", "Yes, a year, first with an app."),
      TF("Taylor kookt graag.", True, "Taylor likes cooking.", "Ja: 'Ik fiets graag en ik kook graag.'", "Yes.")]),
    choice("Sinds, al of geleden?", "Since, already or ago?", [
      CH("Ik woon hier ___ vijf jaar.", ["al", "sinds", "geleden"], 0, "I've lived here for five years.", ("al + een periode: al vijf jaar.", "al + a period.")),
      CH("Ik werk hier ___ 2023.", ["al", "sinds", "geleden"], 1, "I've worked here since 2023.", ("sinds + een moment: sinds 2023.", "sinds + a moment.")),
      CH("Ik kwam drie maanden ___ naar Nederland.", ["al", "sinds", "geleden"], 2, "I came to the Netherlands three months ago.", ("geleden staat achter de periode.", "geleden comes after the period.")),
      CH("Wij zijn ___ zondag in Utrecht.", ["sinds", "geleden", "al"], 0, "We've been in Utrecht since Sunday.", ("sinds + een dag.", "sinds + a day.")),
      CH("Hoe lang leer je ___ Nederlands?", ["al", "geleden", "sinds"], 0, "How long have you been learning Dutch?", ("Hoe lang … al …?", "Hoe lang … al …?"))]),
    choice("Welke vraag past?", "Which question fits?", [
      CH("— Uit Ohio.", ["Waar kom je vandaan?", "Hoe lang woon je hier?", "Wat is je beroep?"], 0, None, ("Een plaats → Waar kom je vandaan?", "A place → where from.")),
      CH("— Al twee jaar.", ["Hoe lang woon je hier al?", "Waar woon je?", "Wat doe je graag?"], 0, None, ("Een periode → Hoe lang …?", "A period → how long.")),
      CH("— Ik werk als verpleegkundige.", ["Wat voor werk doe je?", "Wanneer werk je?", "Waar woon je?"], 0, None, ("Werk → Wat voor werk doe je?", "Work → what kind of work.")),
      CH("— Ik wandel graag.", ["Wat zijn je hobby's?", "Hoe oud ben je?", "Ben je getrouwd?"], 0, None, ("Hobby's → Wat zijn je hobby's?", "Hobbies."))]),
    order([(["ik", "woon", "al", "twee", "jaar", "in", "Nederland"], "Ik woon al twee jaar in Nederland.", "I've lived in the Netherlands for two years."),
           (["ik", "werk", "als", "docent"], "Ik werk als docent.", "I work as a teacher."),
           (["hoe", "lang", "leer", "je", "al", "Nederlands"], "Hoe lang leer je al Nederlands?", "How long have you been learning Dutch?")]),
    say([("Say how long you've lived in the Netherlands.", "Ik woon al … jaar in Nederland."), ("Say what work you do.", "Ik werk als …"),
         ("Ask someone how long they've been learning Dutch.", "Hoe lang leer je al Nederlands?")]),
  ])

# ---------------------------------------------------------------- 11.2
lessons["t11-02"] = dict(number="11.2", nl="Morgen ga ik …", en="Word order: time first, then the verb",
  goals=["Start a sentence with a time or place word", "Keep the verb in second place and put the subject after it: Morgen ga ik", "Avoid the English order 'Tomorrow I go'"],
  sections=[
    vocab([V("morgen", "tomorrow", "MOR-khuh"), V("overmorgen", "the day after tomorrow", "OH-vur-mor-khuh"), V("straks", "in a bit · later", "STRAHKS"),
           V("vanmiddag", "this afternoon", "fahn-MID-dahkh"), V("volgende week", "next week", "VOL-khun-duh VAYK"), V("eerst", "first", "AYRST"),
           V("daarna", "after that", "DAAHR-nah"), V("dan", "then", "DAHN"), V("soms", "sometimes", "SOMS"), V("in het weekend", "on the weekend", "in ut VEEK-ent")]),
    info("Het werkwoord blijft op plaats 2", "The verb stays in place 2", tableNl=True, table=[
      ["1", "2 · werkwoord", "3 · wie", "rest"], ["Ik", "ga", "", "morgen naar Amsterdam."], ["Morgen", "ga", "ik", "naar Amsterdam."],
      ["Vanmiddag", "werkt", "Lina", "thuis."], ["In het weekend", "fietsen", "wij", "vaak."], ["Daarna", "drink", "je", "koffie."]], paragraphs=[
      "In 3.13 you learned: the verb is always in place 2. That stays true when you start with something else, like a time or a place.",
      "Then the subject (ik, Lina, wij) moves BEHIND the verb: Morgen ga ik. English says 'Tomorrow I go' — in Dutch that's wrong: Morgen ik ga ✗.",
      "Place 1 can be several words: In het weekend, Volgende week, Na de les.",
      "With jij/je behind the verb, the t falls off, just like in questions: Jij werkt morgen → Morgen werk je."],
      examples=[("Morgen ga ik naar de markt.", "Tomorrow I'm going to the market."), ("Volgende week werkt Ravi thuis.", "Next week Ravi works from home."), ("Daarna eten we samen.", "After that we eat together.")]),
    text("De planning van Lina", "Lina's plans", [
      L("Vanmiddag werk ik nog thuis.", "This afternoon I'm still working from home."), L("Straks haal ik de kinderen van school.", "In a bit I'll pick up the kids from school."),
      L("Morgen heb ik een afspraak bij de tandarts.", "Tomorrow I have a dentist appointment."), L("Overmorgen komt mijn zus.", "The day after tomorrow my sister is coming."),
      L("In het weekend gaan we naar het strand.", "On the weekend we're going to the beach."), L("Eerst nemen we de trein, daarna lopen we.", "First we take the train, then we walk.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lina werkt vanmiddag op kantoor.", False, "Lina works at the office this afternoon.", "Nee, ze werkt thuis.", "No, at home."),
      TF("Morgen gaat Lina naar de tandarts.", True, "Tomorrow Lina goes to the dentist.", "Ja, ze heeft een afspraak.", "Yes."),
      TF("Haar broer komt overmorgen.", False, "Her brother is coming the day after tomorrow.", "Nee, haar zus komt.", "No, her sister."),
      TF("In het weekend gaan ze naar het strand.", True, "On the weekend they go to the beach.", "Ja.", "Yes."),
      TF("Ze gaan met de auto.", False, "They go by car.", "Nee, eerst met de trein, daarna lopen ze.", "No, train and then on foot.")]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Morgen ik ga naar school.", "Morgen ga ik naar school."], 1, None, ("Het werkwoord op plaats 2: Morgen ga ik.", "Verb second: Morgen ga ik.")),
      CH(None, ["Vanavond kookt mijn vader.", "Vanavond mijn vader kookt."], 0, None, ("kookt op plaats 2, dan mijn vader.", "kookt second, then the subject.")),
      CH(None, ["In het weekend wij slapen lang.", "In het weekend slapen wij lang."], 1, None, ("In het weekend = plaats 1, slapen = plaats 2.", "In het weekend is place 1.")),
      CH(None, ["Straks bel je mij.", "Straks belt je mij."], 0, None, ("Je achter het werkwoord: geen t.", "je after the verb: no t.")),
      CH(None, ["Daarna drinken we koffie.", "Daarna we drinken koffie."], 0, None, ("drinken op plaats 2.", "drinken second."))]),
    order([(["morgen", "ga", "ik", "naar", "de", "markt"], "Morgen ga ik naar de markt.", "Tomorrow I'm going to the market."),
           (["vanavond", "kookt", "Ravi"], "Vanavond kookt Ravi.", "Tonight Ravi is cooking."),
           (["in", "het", "weekend", "fietsen", "we", "vaak"], "In het weekend fietsen we vaak.", "On the weekend we often cycle."),
           (["daarna", "eten", "we", "samen"], "Daarna eten we samen.", "After that we eat together.")]),
    conj([("Morgen ___ ik naar Rotterdam.", "gaan", "ga", "Tomorrow I'm going to Rotterdam.", "Morgen ga ik — ik → ga", "ik → ga"),
          ("Vanmiddag ___ je thuis.", "werken", "werk", "This afternoon you work at home.", "Je achter het werkwoord: werk je (geen t).", "je after the verb: no t."),
          ("Straks ___ Lina de kinderen.", "halen", "haalt", "In a bit Lina picks up the kids.", "Lina = zij → haalt", "Lina = she → haalt"),
          ("Volgende week ___ wij op vakantie.", "gaan", "gaan", "Next week we go on vacation.", "wij → gaan", "wij → gaan")]),
    say([("Say what you're doing tomorrow, starting with 'Morgen'.", "Morgen ga ik werken."), ("Say what you do on the weekend, starting with 'In het weekend'.", "In het weekend fiets ik."),
         ("Say: First I drink coffee, then I go to work.", "Eerst drink ik koffie, daarna ga ik naar mijn werk.")]),
  ])

# ---------------------------------------------------------------- 11.3
OPBEL = [["", "opbellen", "opstaan", "meenemen"], ["ik", "bel … op", "sta … op", "neem … mee"], ["jij · je", "belt … op", "staat … op", "neemt … mee"],
         ["hij · zij", "belt … op", "staat … op", "neemt … mee"], ["wij · jullie · zij", "bellen … op", "staan … op", "nemen … mee"]]
lessons["t11-03"] = dict(number="11.3", nl="Ik bel je op", en="Separable verbs: opbellen, opstaan, meenemen",
  goals=["Recognize separable verbs: op + bellen = opbellen", "Put the little part at the END of the sentence: Ik bel je morgen op", "Use opstaan, meenemen, afspreken, aankomen, opruimen"],
  sections=[
    vocab([V("opbellen · ik bel op", "to call (on the phone)", "OP-bel-luh · ik BEL … OP"), V("opstaan · ik sta op", "to get up", "OP-staahn · ik STAAH … OP"),
           V("meenemen · ik neem mee", "to bring · to take along", "MAY-nay-muh · ik NAYM … MAY"), V("afspreken · ik spreek af", "to arrange · to agree to meet", "AHF-spray-kuh · ik SPRAYK … AHF"),
           V("aankomen · ik kom aan", "to arrive", "AAHN-koh-muh · ik KOM … AAHN"), V("opruimen · ik ruim op", "to tidy up", "OP-row-muh · ik ROWM … OP"),
           V("uitgaan · ik ga uit", "to go out (at night)", "OWT-khaahn · ik KHAAH … OWT"), V("terugkomen · ik kom terug", "to come back", "tuh-RUHKH-koh-muh · ik KOM … tuh-RUHKH")]),
    info("Het werkwoord in twee stukken", "The verb in two pieces", tableNl=True, table=OPBEL, paragraphs=[
      "Some verbs have a little front part: op-bellen, mee-nemen, af-spreken. In the dictionary they're one word.",
      "In a normal sentence the verb splits: the main part stays in place 2, the little part goes to the very END. Ik bel je morgen op. Ik neem een taart mee.",
      "The stress is on the little part: OPbellen, MEEnemen, AFspreken.",
      "Not every op- or af- word splits — the dictionary marks separable verbs. You'll meet more of them all through A2."],
      examples=[("Ik sta om zeven uur op.", "I get up at seven."), ("Neem je een jas mee?", "Are you bringing a coat?"), ("We spreken morgen af.", "We're meeting up tomorrow.")]),
    text("Een afspraak met Bart", "Plans with Bart", [
      L("Hoi Bart, met Saar. Zullen we zaterdag afspreken?", "Hi Bart, it's Saar. Shall we meet up on Saturday?", "Saar"),
      L("Leuk! Maar ik sta zaterdag laat op, ik ga vrijdag uit.", "Fun! But I'm getting up late on Saturday, I'm going out on Friday.", "Bart"),
      L("Geen probleem. Kom je om twee uur? Ik ruim 's ochtends eerst op.", "No problem. Will you come at two? I'm tidying up first in the morning.", "Saar"),
      L("Goed. Ik neem taart mee.", "Good. I'll bring cake.", "Bart"),
      L("Lekker! Bel me op als je aankomt bij het station.", "Yum! Call me when you arrive at the station.", "Saar"), L("Doe ik. Tot zaterdag!", "Will do. See you Saturday!", "Bart")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Saar en Bart spreken zaterdag af.", True, "Saar and Bart are meeting on Saturday.", "Ja, zaterdag om twee uur.", "Yes, Saturday at two."),
      TF("Bart staat zaterdag vroeg op.", False, "Bart gets up early on Saturday.", "Nee, hij staat laat op: hij gaat vrijdag uit.", "No, late — he goes out on Friday."),
      TF("Saar ruimt 's ochtends op.", True, "Saar tidies up in the morning.", "Ja: 'Ik ruim 's ochtends eerst op.'", "Yes."),
      TF("Saar neemt taart mee.", False, "Saar brings cake.", "Nee, Bart neemt taart mee.", "No, Bart does."),
      TF("Bart belt op als hij bij het station aankomt.", True, "Bart calls when he arrives at the station.", "Ja, dat vraagt Saar.", "Yes, Saar asks him to.")]),
    choice("Waar staat het stukje?", "Where does the little part go?", [
      CH(None, ["Ik op bel mijn moeder.", "Ik bel mijn moeder op."], 1, None, ("op gaat naar het eind: Ik bel mijn moeder op.", "op goes to the end.")),
      CH(None, ["Wij nemen een cadeau mee.", "Wij meenemen een cadeau."], 0, None, ("nemen op plaats 2, mee aan het eind.", "nemen second, mee at the end.")),
      CH(None, ["Hij staat om zes uur op.", "Hij opstaat om zes uur."], 0, None, ("staat … op.", "staat … op.")),
      CH(None, ["Morgen ruim ik mijn kamer op.", "Morgen ik ruim op mijn kamer."], 0, None, ("Morgen ruim ik … op: werkwoord 2, op aan het eind.", "Verb second, op at the end.")),
      CH(None, ["De trein komt om drie uur aan.", "De trein aankomt om drie uur."], 0, None, ("komt … aan.", "komt … aan."))]),
    conj([("Ik ___ je morgen ___.", "opbellen", ["bel", "op"], "I'll call you tomorrow.", "ik bel … op", "ik bel … op"),
          ("Hoe laat ___ jij ___?", "opstaan", ["sta", "op"], "What time do you get up?", "Vraag: sta jij … op (geen t).", "Question: sta jij … op."),
          ("Wij ___ een fles wijn ___.", "meenemen", ["nemen", "mee"], "We're bringing a bottle of wine.", "wij nemen … mee", "wij nemen … mee"),
          ("Saar ___ haar kamer ___.", "opruimen", ["ruimt", "op"], "Saar tidies her room.", "Saar ruimt … op", "Saar ruimt … op")]),
    order([(["ik", "bel", "je", "morgen", "op"], "Ik bel je morgen op.", "I'll call you tomorrow."),
           (["neem", "je", "een", "jas", "mee"], "Neem je een jas mee?", "Are you bringing a coat?"),
           (["we", "spreken", "zaterdag", "af"], "We spreken zaterdag af.", "We're meeting up on Saturday.")]),
    say([("Say what time you get up.", "Ik sta om zeven uur op."), ("Say you'll call your friend tomorrow.", "Ik bel je morgen op."),
         ("Say you'll bring a cake.", "Ik neem een taart mee.")]),
  ])

# ---------------------------------------------------------------- 11.4
lessons["t11-04"] = dict(number="11.4", nl="Een afspraak maken", en="Making, moving and canceling an appointment",
  goals=["Make an appointment on the phone: Kan ik een afspraak maken?", "Say when you can and can't: Dinsdag kan ik niet. Woensdag past goed.", "Move or cancel it: verzetten, afzeggen"],
  sections=[
    vocab([V("de afspraak · de afspraken", "the appointment", "duh AHF-spraahk · duh AHF-spraah-kuh"), V("een afspraak maken", "to make an appointment", "un AHF-spraahk MAAH-kuh"),
           V("Schikt het …?", "Does … suit you?", "SKHIKT ut"), V("Dat past goed.", "That works well.", "DAHT PAHST KHOOT"), V("Dat komt niet goed uit.", "That's not a good time.", "daht KOMT neet KHOOT OWT"),
           V("verzetten · ik verzet", "to reschedule", "vur-ZET-tuh · ik vur-ZET"), V("afzeggen · ik zeg af", "to cancel", "AHF-zekh-khuh · ik ZEKH … AHF"),
           V("de agenda", "the calendar · the planner", "duh ah-KHEN-dah"), V("vrij", "free · off", "VREY"), V("de ochtend · de middag", "the morning · the afternoon", "duh OKH-tunt · duh MID-dahkh"),
           V("kwart over · half · kwart voor", "quarter past · half (to) · quarter to", "KVAHRT OH-vur · HAHLF · KVAHRT VOHR"), V("op tijd", "on time", "op TEYT")]),
    info("Tijden zeggen", "Saying times", paragraphs=[
      "Dutch half points to the NEXT hour: half drie = 14:30 — half past TWO (halfway to three), not half past three! This trips up almost every English speaker.",
      "kwart over twee = 14:15 · kwart voor drie = 14:45 · tien over twee = 14:10 · vijf voor half drie = 14:25.",
      "Appointments and timetables use the 24-hour clock (14:30); in speech people usually just say half drie — morning or afternoon is clear from the situation.",
      "Being on time (op tijd) matters a lot in the Netherlands — call if you're late or can't come."],
      examples=[("De afspraak is om half drie.", "The appointment is at two thirty."), ("Kan ik de afspraak verzetten?", "Can I reschedule the appointment?"), ("Ik moet helaas afzeggen.", "Unfortunately I have to cancel.")]),
    text("Bellen met de kapper", "Calling the hair salon", [
      L("Kapsalon Knip, goedemorgen.", "Hair salon Knip, good morning.", "kapper"),
      L("Goedemorgen, u spreekt met Yusuf. Kan ik een afspraak maken?", "Good morning, this is Yusuf. Can I make an appointment?", "Yusuf"),
      L("Natuurlijk. Schikt dinsdagmiddag?", "Of course. Does Tuesday afternoon suit you?", "kapper"),
      L("Dinsdag komt niet goed uit, dan werk ik. Kan het woensdag?", "Tuesday isn't a good time, I work then. Is Wednesday possible?", "Yusuf"),
      L("Woensdag om kwart over vier?", "Wednesday at a quarter past four?", "kapper"), L("Dat past goed.", "That works well.", "Yusuf"),
      L("Prima. Kunt u niet komen? Zeg dan een dag van tevoren af.", "Fine. If you can't come, please cancel a day in advance.", "kapper"),
      L("Doe ik. Dank u wel, tot woensdag!", "Will do. Thank you, see you Wednesday!", "Yusuf")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Yusuf belt de kapper.", True, "Yusuf calls the hair salon.", "Ja, Kapsalon Knip.", "Yes."),
      TF("Dinsdag past goed voor Yusuf.", False, "Tuesday works for Yusuf.", "Nee, dinsdag werkt hij.", "No, he works on Tuesday."),
      TF("De afspraak is woensdag om 16:15.", True, "The appointment is Wednesday at 4:15 PM.", "Ja, kwart over vier = 16:15.", "Yes, a quarter past four."),
      TF("Afzeggen kan tot een uur van tevoren.", False, "You can cancel up to an hour in advance.", "Nee, een dag van tevoren.", "No, a day in advance.")]),
    choice("Hoe laat is het?", "What time is it?", [
      CH("half vier", ["15:30", "16:30", "14:30"], 0, None, ("Half vier = halverwege naar vier = 15:30 (3:30 PM).", "Half vier = half way to four = 3:30.")),
      CH("kwart over negen", ["09:15", "08:45", "09:45"], 0, None, ("kwart over negen = 09:15.", "9:15 AM.")),
      CH("kwart voor twaalf", ["11:45", "12:15", "12:45"], 0, None, ("kwart voor twaalf = 11:45.", "11:45.")),
      CH("tien over half acht", ["07:40", "08:40", "07:20"], 0, None, ("half acht = 7:30, tien over = 7:40.", "7:30 + 10 min = 7:40.")),
      CH("vijf voor half elf", ["10:25", "11:25", "10:35"], 0, None, ("half elf = 10:30, vijf voor = 10:25.", "10:30 − 5 min = 10:25."))]),
    choice("Wat zeg je?", "What do you say?", [
      CH("You want to see the doctor.", ["Kan ik een afspraak maken?", "Kan ik de afspraak afzeggen?", "Dat past goed."], 0, None, ("Een afspraak maken.", "Making an appointment.")),
      CH("The time they offer is fine.", ["Dat past goed.", "Dat komt niet goed uit.", "Ik zeg af."], 0, None, ("Dat past goed = that works.", "That works.")),
      CH("You need a different day.", ["Kan ik de afspraak verzetten?", "Kan ik een afspraak maken?", "Schikt het?"], 0, None, ("verzetten = to reschedule.", "reschedule = verzetten.")),
      CH("You can't come at all.", ["Ik moet helaas afzeggen.", "Ik kom op tijd.", "Dat past goed."], 0, None, ("afzeggen = to cancel.", "cancel = afzeggen."))]),
    order([(["kan", "ik", "een", "afspraak", "maken"], "Kan ik een afspraak maken?", "Can I make an appointment?"),
           (["dinsdag", "komt", "niet", "goed", "uit"], "Dinsdag komt niet goed uit.", "Tuesday isn't a good time."),
           (["ik", "zeg", "de", "afspraak", "af"], "Ik zeg de afspraak af.", "I'm canceling the appointment.")]),
    say([("Call and ask for an appointment.", "Goedemorgen, kan ik een afspraak maken?"), ("Say Thursday morning works well.", "Donderdagochtend past goed."),
         ("Say you have to cancel, unfortunately.", "Ik moet helaas afzeggen.")]),
  ])

# ---------------------------------------------------------------- 11.5
MOD = [["", "willen", "kunnen", "mogen", "moeten"], ["ik", "wil", "kan", "mag", "moet"], ["jij · je", "wilt", "kunt · kan", "mag", "moet"],
       ["vraag", "wil jij?", "kun jij?", "mag jij?", "moet jij?"], ["u · hij · zij", "wil", "kan", "mag", "moet"], ["wij · jullie · zij", "willen", "kunnen", "mogen", "moeten"]]
lessons["t11-05"] = dict(number="11.5", nl="Ik wil, ik kan, ik mag, ik moet", en="Modal verbs: want, can, may, must",
  goals=["Use willen, kunnen, mogen and moeten", "Put the second verb at the END: Ik wil morgen fietsen", "Know the difference between mogen (allowed) and moeten (have to)"],
  sections=[
    vocab([V("willen · ik wil", "to want", "VIL-luh · ik VIL"), V("kunnen · ik kan", "can · to be able to", "KUN-nuh · ik KAHN"),
           V("mogen · ik mag", "may · to be allowed to", "MOH-khuh · ik MAHKH"), V("moeten · ik moet", "must · to have to", "MOO-tuh · ik MOOT"),
           V("hoeven · ik hoef niet", "don't have to", "HOO-vuh · ik HOOF neet", "Je hoeft niet te komen = You don't have to come"),
           V("parkeren", "to park", "pahr-KAY-ruh"), V("roken", "to smoke", "ROH-kuh"), V("het rijbewijs", "the driver's license", "ut REY-buh-veys"), V("verboden", "forbidden", "vur-BOH-duh")]),
    info("Twee werkwoorden in een zin", "Two verbs in one sentence", tableNl=True, table=MOD, paragraphs=[
      "These four verbs usually come with a second verb. The modal verb is in place 2, the second verb goes to the END in its full form: Ik wil morgen fietsen. Wij moeten om negen uur beginnen.",
      "ik wil, ik kan, ik mag, ik moet — no t with ik, and with hij also no t for wil, kan, mag (hij wil, hij kan, hij mag) but hij moet.",
      "mogen = be allowed: Hier mag je parkeren. moeten = have to: Je moet een kaartje kopen. 'Must not' is niet mogen: Hier mag je niet roken.",
      "Not having to: niet hoeven … te: Je hoeft niet te betalen (you don't have to pay)."],
      examples=[("Ik wil een kopje koffie.", "I'd like a cup of coffee."), ("Kun je me helpen?", "Can you help me?"), ("Hier mag je niet parkeren.", "You can't park here.")]),
    text("Regels in het park", "Rules in the park", [
      L("In het park mag je fietsen, maar je mag niet hard rijden.", "In the park you may cycle, but you may not ride fast."),
      L("Je hond moet aan de lijn.", "Your dog has to be on a leash."),
      L("Je mag niet barbecueën, behalve op de grote wei.", "You may not barbecue, except on the big lawn."),
      L("Wil je zwemmen? Dat kan in de zomer, bij het strandje.", "Want to swim? You can in the summer, at the little beach."),
      L("Je hoeft niet te betalen: het park is gratis.", "You don't have to pay: the park is free."),
      L("Je moet je afval meenemen of in de prullenbak gooien.", "You have to take your trash with you or throw it in the bin.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Je mag fietsen in het park.", True, "You may cycle in the park.", "Ja, maar niet hard.", "Yes, but not fast."),
      TF("Je hond mag los lopen.", False, "Your dog can run loose.", "Nee, hij moet aan de lijn.", "No, it must be on a leash."),
      TF("Barbecueën mag overal.", False, "Barbecuing is allowed everywhere.", "Nee, alleen op de grote wei.", "No, only on the big lawn."),
      TF("Je moet betalen voor het park.", False, "You have to pay for the park.", "Nee, het park is gratis.", "No, it's free."),
      TF("Je afval moet je meenemen of in de prullenbak gooien.", True, "You must take your trash or bin it.", "Ja.", "Yes.")]),
    choice("Willen, kunnen, mogen of moeten?", "Want, can, may or must?", [
      CH("Je ___ hier niet roken. Het is verboden.", ["mag", "wil", "kan"], 0, "You may not smoke here. It's forbidden.", ("Verboden → niet mogen.", "Forbidden → niet mogen.")),
      CH("Ik ___ een nieuw rijbewijs halen. Mijn oude is verlopen.", ["moet", "mag", "wil"], 0, "I have to get a new driver's license. My old one has expired.", ("Verlopen → je moet.", "Expired → you must.")),
      CH("___ jij goed zwemmen?", ["Kun", "Moet", "Mag"], 0, "Can you swim well?", ("Een vaardigheid → kunnen.", "An ability → kunnen.")),
      CH("Ik ___ graag naar Parijs. Dat lijkt me leuk!", ["wil", "moet", "mag"], 0, "I'd love to go to Paris. That seems fun!", ("Een wens → willen.", "A wish → willen.")),
      CH("Je ___ niet te komen. Het is niet nodig.", ["hoeft", "moet", "mag"], 0, "You don't have to come. It's not necessary.", ("Niet nodig → niet hoeven … te.", "Not necessary → niet hoeven te."))]),
    conj([("Ik ___ morgen vroeg beginnen.", "moeten", "moet", "I have to start early tomorrow.", "ik → moet", "ik → moet"),
          ("___ jij mij helpen?", "kunnen", "Kun", "Can you help me?", "Vraag: kun jij (of: kan jij).", "Question: kun jij."),
          ("Kinderen ___ hier gratis naar binnen.", "mogen", "mogen", "Children may go in here for free.", "kinderen = zij → mogen", "children = they → mogen"),
          ("Mijn buurman ___ een hond.", "willen", "wil", "My neighbor wants a dog.", "hij → wil (geen t!)", "he → wil (no t!)")]),
    order([(["ik", "wil", "morgen", "fietsen"], "Ik wil morgen fietsen.", "I want to cycle tomorrow."),
           (["hier", "mag", "je", "niet", "parkeren"], "Hier mag je niet parkeren.", "You can't park here."),
           (["je", "moet", "een", "kaartje", "kopen"], "Je moet een kaartje kopen.", "You have to buy a ticket.")]),
    say([("Say what you want to do this weekend.", "Ik wil dit weekend wandelen."), ("Ask: Can you help me?", "Kun je me helpen?"),
         ("Say you have to work tomorrow.", "Ik moet morgen werken.")]),
  ])

# ---------------------------------------------------------------- 11.6
lessons["t11-06"] = dict(number="11.6", nl="Doe de deur dicht!", en="Telling and asking: the imperative and polite requests",
  goals=["Give an instruction: Doe de deur dicht! Kom binnen!", "Ask politely: Wil je …? Kunt u …? Zou u … willen?", "Understand signs and instructions"],
  sections=[
    vocab([V("dichtdoen · doe dicht", "to close", "DIKHT-doon · DOO … DIKHT"), V("opendoen · doe open", "to open", "OH-pun-doon · DOO … OH-pun"),
           V("aandoen · doe aan", "to turn on", "AAHN-doon"), V("uitdoen · doe uit", "to turn off", "OWT-doon"), V("wachten", "to wait", "VAHKH-tuh"),
           V("Let op!", "Watch out! · Pay attention!", "let OP"), V("Zou u … willen?", "Would you …? (very polite)", "ZOW ew … VIL-luh"),
           V("Even wachten, alstublieft.", "Please wait a moment.", "AY-vuh VAHKH-tuh ahl-stew-BLEEFT"), V("Niet storen", "Do not disturb", "neet STOH-ruh")]),
    info("Gebiedende wijs", "The imperative", paragraphs=[
      "An instruction is just the ik-form at the start: Kom binnen! Wacht even. Doe de deur dicht. Separable verbs split as usual: Doe het licht uit!",
      "On its own this can sound bossy. Add even, maar or alsjeblieft to soften it: Wacht even. Kom maar binnen. Doe de deur dicht, alsjeblieft.",
      "Politer, as a question: Wil je de deur dichtdoen? Kunt u even wachten? Very polite: Zou u de deur dicht willen doen?",
      "Signs often use the infinitive: Niet roken. Niet storen. Afstand houden."],
      examples=[("Kom maar binnen!", "Come on in!"), ("Wil je het raam opendoen?", "Would you open the window?"), ("Zou u even willen wachten?", "Would you mind waiting a moment?")]),
    text("Eerste dag op het werk", "First day at work", [
      L("Welkom, Fenna! Kom binnen.", "Welcome, Fenna! Come in.", "Ilias"), L("Hang je jas maar aan de kapstok.", "Just hang your coat on the coat rack.", "Ilias"),
      L("Dit is je bureau. Doe de computer maar aan.", "This is your desk. Go ahead and turn the computer on.", "Ilias"),
      L("Let op: de deur van het archief moet altijd dicht.", "Pay attention: the archive door must always be closed.", "Ilias"),
      L("Wil je om tien uur naar het overleg komen?", "Would you come to the meeting at ten?", "Ilias"),
      L("Natuurlijk. Waar is de koffie?", "Of course. Where's the coffee?", "Fenna"), L("Loop maar mee, ik laat het zien.", "Come along, I'll show you.", "Ilias")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Fenna hangt haar jas aan de kapstok.", True, "Fenna hangs her coat on the coat rack.", "Ja, dat zegt Ilias.", "Yes."),
      TF("De deur van het archief mag open.", False, "The archive door can stay open.", "Nee, hij moet altijd dicht.", "No, it must always be closed."),
      TF("Het overleg is om tien uur.", True, "The meeting is at ten.", "Ja.", "Yes."),
      TF("Fenna weet waar de koffie is.", False, "Fenna knows where the coffee is.", "Nee, ze vraagt het. Ilias laat het zien.", "No, she asks; Ilias shows her.")]),
    choice("Wat is het meest beleefd?", "What's the most polite?", [
      CH(None, ["Wacht!", "Wacht even.", "Zou u even willen wachten?"], 2, None, ("Zou u … willen? is heel beleefd.", "Zou u … willen? is very polite.")),
      CH(None, ["Kunt u het raam dichtdoen?", "Raam dicht!", "Doe het raam dicht."], 0, None, ("Een vraag met kunt u is beleefd.", "A question with kunt u is polite.")),
      CH(None, ["Help me!", "Wil je me even helpen?", "Help."], 1, None, ("Wil je … even …? is vriendelijk.", "Wil je … even …? is friendly."))]),
    choice("Wat betekent het bord?", "What does the sign mean?", [
      CH("Niet storen", ["Do not disturb", "Do not smoke", "Do not park"], 0, None, ("storen = to disturb.", "storen = disturb.")),
      CH("Let op! Glad", ["Watch out! Slippery", "Wait here", "Closed"], 0, None, ("Let op = watch out, glad = slippery.", "Watch out, slippery.")),
      CH("Deur dichthouden", ["Keep the door closed", "Open the door", "Exit only"], 0, None, ("dichthouden = keep closed.", "Keep closed.")),
      CH("Hier wachten", ["Wait here", "No waiting", "Pay here"], 0, None, ("wachten = to wait.", "wait = wachten."))]),
    conj([("___ maar binnen!", "komen", "Kom", "Come on in!", "Gebiedende wijs = ik-vorm: kom.", "Imperative = ik-form."),
          ("___ het licht ___, alsjeblieft.", "uitdoen", ["Doe", "uit"], "Turn off the light, please.", "doe … uit", "doe … uit"),
          ("___ even, ik kom zo.", "wachten", "Wacht", "Wait a moment, I'm coming.", "ik-vorm: wacht.", "ik-form: wacht.")]),
    order([(["doe", "de", "deur", "dicht"], "Doe de deur dicht.", "Close the door."),
           (["wil", "je", "het", "raam", "opendoen"], "Wil je het raam opendoen?", "Would you open the window?"),
           (["kunt", "u", "even", "wachten"], "Kunt u even wachten?", "Could you wait a moment?")]),
    say([("Invite someone in, friendly.", "Kom maar binnen!"), ("Ask politely if someone can close the window.", "Kunt u het raam dichtdoen?"),
         ("Ask a colleague to wait a moment.", "Wil je even wachten?")]),
  ])

# ---------------------------------------------------------------- 11.7
lessons["t11-07"] = dict(number="11.7", nl="Mijn week", en="My week: routines and how often",
  goals=["Describe your routine: 's ochtends, na het werk, op maandag", "Say how often: altijd, meestal, vaak, soms, bijna nooit, nooit, elke dag, twee keer per week", "Place these words right after the verb"],
  sections=[
    vocab([V("elke dag", "every day", "EL-kuh DAHKH"), V("twee keer per week", "twice a week", "TVAY KAYR pur VAYK"), V("bijna nooit", "almost never", "BEY-nah NOHYT"),
           V("de boodschappen doen", "to do the groceries", "duh BOHT-skhahp-puh DOON"), V("sporten", "to work out · to play sports", "SPOR-tuh"),
           V("de sportschool", "the gym", "duh SPORT-skhohl"), V("na het werk", "after work", "nah ut VERK"), V("op maandag · op maandagen", "on Monday · on Mondays", "op MAAHN-dahkh"),
           V("de wasmachine", "the washing machine", "duh VAHS-mah-shee-nuh"), V("douchen", "to shower", "DOO-shuh")]),
    text("De week van Pim", "Pim's week", [
      L("Pim staat elke dag om half zeven op.", "Pim gets up at six thirty every day."), L("Hij doucht en drinkt altijd eerst een kop koffie.", "He showers and always has a cup of coffee first."),
      L("Op maandag en woensdag werkt hij thuis.", "On Mondays and Wednesdays he works from home."), L("Twee keer per week gaat hij na het werk naar de sportschool.", "Twice a week he goes to the gym after work."),
      L("Boodschappen doet hij meestal op zaterdag.", "He usually does the groceries on Saturday."), L("Hij kookt vaak, maar soms haalt hij pizza.", "He cooks often, but sometimes he gets pizza."),
      L("Op zondag doet hij bijna nooit iets: dan rust hij.", "On Sundays he almost never does anything: then he rests.")]),
    info("Hoe vaak?", "How often?", paragraphs=[
      "From most to least: altijd · meestal · vaak · soms · bijna nooit · nooit.",
      "These words go right after the verb: Hij kookt vaak. When the sentence starts with time, still after the verb + subject: Op zaterdag doet hij meestal boodschappen.",
      "keer = time(s): één keer, twee keer per week, drie keer per dag.",
      "op maandag = on Monday (one day) or every Monday; 's maandags also means every Monday."],
      examples=[("Ik sport twee keer per week.", "I work out twice a week."), ("Op vrijdag eten we meestal vis.", "On Fridays we usually eat fish."), ("Hij komt bijna nooit te laat.", "He's almost never late.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Pim staat elke dag om 06:30 op.", True, "Pim gets up at 6:30 AM every day.", "Ja, half zeven.", "Yes, six thirty."),
      TF("Pim werkt op dinsdag thuis.", False, "Pim works from home on Tuesday.", "Nee, op maandag en woensdag.", "No, Monday and Wednesday."),
      TF("Pim sport drie keer per week.", False, "Pim works out three times a week.", "Nee, twee keer per week.", "No, twice."),
      TF("Pim doet meestal op zaterdag boodschappen.", True, "Pim usually shops on Saturday.", "Ja.", "Yes."),
      TF("Pim kookt nooit.", False, "Pim never cooks.", "Nee, hij kookt vaak.", "No, he cooks often.")]),
    choice("Waar staat het woord?", "Where does the word go?", [
      CH(None, ["Ik drink altijd thee.", "Ik altijd drink thee."], 0, None, ("altijd na het werkwoord.", "altijd after the verb.")),
      CH(None, ["Op zondag slaap ik vaak lang.", "Op zondag ik slaap vaak lang."], 0, None, ("werkwoord 2, dan ik, dan vaak.", "verb, subject, then vaak.")),
      CH(None, ["Wij gaan soms naar de film.", "Wij soms gaan naar de film."], 0, None, ("soms na het werkwoord.", "soms after the verb.")),
      CH(None, ["Hij komt bijna nooit te laat.", "Hij bijna nooit komt te laat."], 0, None, ("bijna nooit na het werkwoord.", "after the verb."))]),
    order([(["ik", "sport", "twee", "keer", "per", "week"], "Ik sport twee keer per week.", "I work out twice a week."),
           (["op", "zaterdag", "doe", "ik", "meestal", "boodschappen"], "Op zaterdag doe ik meestal boodschappen.", "On Saturday I usually do the groceries."),
           (["hij", "kookt", "vaak"], "Hij kookt vaak.", "He cooks often.")]),
    say([("Say what you do every day.", "Elke dag drink ik koffie."), ("Say how often you work out.", "Ik sport twee keer per week."),
         ("Say what you usually do on Sunday.", "Op zondag rust ik meestal.")]),
  ])

# ---------------------------------------------------------------- 11.8
lessons["t11-08"] = dict(number="11.8", nl="Ui, eu, ij en de klemtoon", en="Sounds review and stress in long words", uitspraak="combinaties",
  goals=["Hear and say ui, eu and ij/ei clearly", "Find the stressed syllable in longer words", "Know that compounds stress the first part: SPORTschool"],
  sections=[
    info("Drie lastige klanken", "Three tricky sounds", paragraphs=[
      "ui (huis, uit, buiten): start like the 'u' in 'up' with rounded lips, glide to 'ee'. Not 'ow' and not 'oi'.",
      "eu (neus, deur, leuk): like the vowel in French 'deux' — say 'ay' with round lips. No r-sound in it.",
      "ij and ei sound the same (wijn, trein): close to English 'ay' in 'day', a bit more open.",
      "Stress (klemtoon): most Dutch words stress the first syllable (WINkel, KOken). Words starting with be-, ge-, ver- stress the next part: beTAlen, geZELlig, verHUIzen.",
      "Compounds stress the first word: SPORTschool, BOODschappen, KAPsalon."]),
    repeat([("huis", "house"), ("buiten", "outside"), ("neus", "nose"), ("deur", "door"), ("leuk", "fun"), ("trein", "train"), ("wijn", "wine"),
            ("betalen", "to pay"), ("verhuizen", "to move house"), ("sportschool", "gym")]),
    listen("Welke klank hoor je?", "Which sound do you hear?", [
      ("huis", ["ui", "eu", "ij"], 0), ("deur", ["ui", "eu", "ij"], 1), ("wijn", ["ui", "eu", "ij"], 2), ("buiten", ["ui", "eu", "ij"], 0),
      ("leuk", ["ui", "eu", "ij"], 1), ("trein", ["ui", "eu", "ei/ij"], 2)]),
    choice("Waar is de klemtoon?", "Where's the stress?", [
      CH("betalen", ["BEtalen", "beTAlen", "betaLEN"], 1, None, ("be- krijgt geen klemtoon: beTAlen.", "be- is unstressed.")),
      CH("winkel", ["WINkel", "winKEL"], 0, None, ("Meestal de eerste lettergreep.", "Usually the first syllable.")),
      CH("sportschool", ["SPORTschool", "sportSCHOOL"], 0, None, ("Samenstelling: het eerste deel.", "Compound: first part.")),
      CH("vergeten", ["VERgeten", "verGEten"], 1, None, ("ver- krijgt geen klemtoon.", "ver- is unstressed.")),
      CH("afspraak", ["AFspraak", "afSPRAAK"], 0, None, ("af- krijgt de klemtoon (net als bij afspreken).", "af- is stressed."))]),
    spell([("huis", "house"), ("deur", "door"), ("wijn", "wine"), ("buiten", "outside"), ("leuk", "fun")]),
    say([("Say: the door of the house.", "de deur van het huis"), ("Say: a glass of wine on the train.", "een glas wijn in de trein"),
         ("Say: I'm moving next week.", "Ik verhuis volgende week.")]),
  ])

# ---------------------------------------------------------------- 11.9
lessons["t11-09"] = dict(number="11.9", nl="Deze, die, dit, dat", en="This and that: demonstratives",
  goals=["Point at things: deze/die for de-words, dit/dat for het-words", "Use near (deze, dit) and far (die, dat)", "Use dit is / dat zijn for introducing"],
  sections=[
    vocab([V("deze", "this (de-word) · these", "DAY-zuh"), V("die", "that (de-word) · those", "DEE"), V("dit", "this (het-word)", "DIT"), V("dat", "that (het-word)", "DAHT"),
           V("hier", "here", "HEER"), V("daar", "there", "DAAHR"), V("de trui", "the sweater", "duh TROW"), V("het overhemd", "the dress shirt", "ut OH-vur-hemt"),
           V("passen", "to fit · to try on", "PAHS-suh"), V("Welke wil je?", "Which one do you want?", "VEL-kuh VIL yuh")]),
    info("Dichtbij of ver weg", "Near or far", tableNl=True, table=[
      ["", "dichtbij · near", "ver weg · far"], ["de-woord (de trui)", "deze trui", "die trui"], ["het-woord (het overhemd)", "dit overhemd", "dat overhemd"],
      ["meer · plural (de truien)", "deze truien", "die truien"]], paragraphs=[
      "de-words get deze/die, het-words get dit/dat. More than one is always deze/die (because plurals are de-words).",
      "To introduce or point without a noun: Dit is mijn zus. Dat is mijn huis. Also for plurals: Dit zijn mijn kinderen.",
      "die/dat also mean 'that one': Welke trui? — Die. / Dat vind ik mooi."],
      examples=[("Deze trui is te klein.", "This sweater is too small."), ("Dat huis is mooi.", "That house is beautiful."), ("Dit zijn mijn ouders.", "These are my parents.")]),
    text("In de winkel", "In the store", [
      L("Welke trui vind je mooi?", "Which sweater do you like?", "Quinn"), L("Deze groene. En jij?", "This green one. And you?", "Saar"),
      L("Ik vind die blauwe daar mooi.", "I like that blue one over there.", "Quinn"), L("Wil je hem passen?", "Do you want to try it on?", "Saar"),
      L("Ja. En dit overhemd ook.", "Yes. And this shirt too.", "Quinn"), L("Dat is heel duur!", "That's very expensive!", "Saar"),
      L("Klopt. Dan koop ik alleen deze trui.", "True. Then I'll only buy this sweater.", "Quinn")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Saar vindt de groene trui mooi.", True, "Saar likes the green sweater.", "Ja: 'Deze groene.'", "Yes."),
      TF("Quinn vindt de rode trui mooi.", False, "Quinn likes the red sweater.", "Nee, de blauwe.", "No, the blue one."),
      TF("Het overhemd is goedkoop.", False, "The shirt is cheap.", "Nee: 'Dat is heel duur!'", "No, it's expensive."),
      TF("Quinn koopt alleen een trui.", True, "Quinn only buys a sweater.", "Ja.", "Yes.")]),
    choice("Deze, die, dit of dat?", "This or that?", [
      CH("___ boek hier is van mij. (near)", ["Dit", "Deze", "Die"], 0, "This book here is mine.", ("het boek, dichtbij → dit.", "het-word, near → dit.")),
      CH("___ fiets daar is van Pim. (far)", ["Die", "Dat", "Deze"], 0, "That bike over there is Pim's.", ("de fiets, ver → die.", "de-word, far → die.")),
      CH("___ schoenen hier zijn nieuw. (near)", ["Deze", "Dit", "Dat"], 0, "These shoes here are new.", ("meer schoenen, dichtbij → deze.", "plural, near → deze.")),
      CH("___ huis daar is te koop. (far)", ["Dat", "Die", "Dit"], 0, "That house over there is for sale.", ("het huis, ver → dat.", "het-word, far → dat.")),
      CH("___ is mijn broer.", ["Dit", "Deze", "Die"], 0, "This is my brother.", ("Voorstellen: Dit is …", "Introducing: Dit is …"))]),
    order([(["deze", "trui", "is", "te", "klein"], "Deze trui is te klein.", "This sweater is too small."),
           (["dat", "huis", "is", "mooi"], "Dat huis is mooi.", "That house is beautiful."),
           (["dit", "zijn", "mijn", "kinderen"], "Dit zijn mijn kinderen.", "These are my children.")]),
    say([("Introduce your partner: This is my partner.", "Dit is mijn partner."), ("Say you like that bike over there.", "Ik vind die fiets mooi."),
         ("Say this coffee is delicious.", "Deze koffie is lekker.")]),
  ])

# ---------------------------------------------------------------- 11.10
lessons["t11-10"] = dict(number="11.10", nl="Een berichtje schrijven", en="Writing a short message: informal and formal",
  goals=["Write a short app message to a friend", "Write a short formal e-mail with Beste … / Met vriendelijke groet", "Choose je or u"],
  sections=[
    vocab([V("het bericht · het berichtje", "the message · the text", "ut buh-RIKHT"), V("Beste …", "Dear … (e-mail)", "BES-tuh"), V("Geachte …", "Dear … (very formal)", "khuh-AHKH-tuh"),
           V("Met vriendelijke groet", "Kind regards", "met VREEN-duh-luh-kuh KHROOT"), V("Groetjes", "Cheers · Love (informal)", "KHROOT-yus"), V("Liefs", "Love (close friends, family)", "LEEFS"),
           V("helaas", "unfortunately", "hay-LAAHS"), V("graag", "gladly · please", "KHRAAHKH"), V("de bijlage", "the attachment", "duh BEY-laah-khuh"), V("Laat maar weten!", "Let me know!", "laaht maahr VAY-tuh")]),
    info("Je of u in een bericht", "Je or u in a message", paragraphs=[
      "Friends, family, colleagues you know: je and a casual opening — Hoi Saar! … Groetjes, Pim. Close friends and family often end with Liefs.",
      "Companies, the gemeente, a landlord or someone you don't know: u — Beste mevrouw De Vries, … Met vriendelijke groet, Pim Jansen.",
      "Geachte is very formal (official letters). Beste is normal in e-mails and fine for most situations.",
      "Many Dutch workplaces use je with everyone. If someone writes je to you, you can write je back."]),
    text("Twee berichten", "Two messages", [
      L("Hoi Fenna! Heb je zin om zaterdag te lunchen? Laat maar weten! Groetjes, Pim", "Hi Fenna! Do you feel like having lunch on Saturday? Let me know! Cheers, Pim"),
      L("Beste meneer Bakker,", "Dear Mr. Bakker,"),
      L("Helaas kan ik dinsdag niet naar de afspraak komen. Ik ben ziek.", "Unfortunately I can't come to the appointment on Tuesday. I'm sick."),
      L("Kunnen we de afspraak verzetten naar volgende week?", "Could we reschedule the appointment to next week?"),
      L("Met vriendelijke groet, Pim de Wit", "Kind regards, Pim de Wit")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Pim wil zaterdag met Fenna lunchen.", True, "Pim wants to have lunch with Fenna on Saturday.", "Ja.", "Yes."),
      TF("Het bericht aan meneer Bakker is informeel.", False, "The message to Mr. Bakker is informal.", "Nee, het is formeel: Beste meneer … Met vriendelijke groet.", "No, formal."),
      TF("Pim kan dinsdag niet komen.", True, "Pim can't come on Tuesday.", "Ja, hij is ziek.", "Yes, he's sick."),
      TF("Pim zegt de afspraak helemaal af.", False, "Pim cancels the appointment completely.", "Nee, hij wil hem verzetten naar volgende week.", "No, he wants to reschedule.")]),
    choice("Formeel of informeel?", "Formal or informal?", [
      CH("To your friend:", ["Hoi Saar!", "Geachte mevrouw,"], 0, None, ("Een vriendin: Hoi …!", "A friend: Hoi …!")),
      CH("To the gemeente:", ["Groetjes!", "Met vriendelijke groet,"], 1, None, ("De gemeente: formeel.", "The gemeente: formal.")),
      CH("To your mother:", ["Liefs,", "Met vriendelijke groet,"], 0, None, ("Familie: Liefs.", "Family: Liefs.")),
      CH("To your landlord you've never met:", ["Beste meneer De Graaf,", "Hoi De Graaf!"], 0, None, ("Iemand die je niet kent: Beste meneer …", "Someone you don't know: Beste …")),
      CH("At the end of a formal e-mail:", ["Met vriendelijke groet,", "Doei!"], 0, None, ("Formeel einde.", "Formal ending."))]),
    order([(["helaas", "kan", "ik", "niet", "komen"], "Helaas kan ik niet komen.", "Unfortunately I can't come."),
           (["kunnen", "we", "de", "afspraak", "verzetten"], "Kunnen we de afspraak verzetten?", "Can we reschedule the appointment?"),
           (["heb", "je", "zin", "om", "te", "lunchen"], "Heb je zin om te lunchen?", "Do you feel like having lunch?")]),
    say([("Start an e-mail to Mrs. Visser.", "Beste mevrouw Visser,"), ("End a formal e-mail.", "Met vriendelijke groet,"),
         ("Text a friend: do you feel like coffee?", "Heb je zin in koffie?")]),
  ])

# ---------------------------------------------------------------- 11.11
lessons["t11-11"] = dict(number="11.11", nl="Wat heb je gisteren gedaan?", en="The past (1): ik heb gewerkt",
  goals=["Talk about yesterday with hebben + ge-…-t/-d", "Make the past participle of regular verbs: werken → gewerkt, wonen → gewoond", "Put the participle at the END"],
  sections=[
    vocab([V("gisteren", "yesterday", "KHIS-tuh-ruh"), V("vorige week", "last week", "VOH-ruh-khuh VAYK"), V("vanochtend", "this morning", "fahn-OKH-tunt"),
           V("gewerkt", "worked", "khuh-VERKT"), V("gekookt", "cooked", "khuh-KOHKT"), V("gefietst", "cycled", "khuh-FEETST"), V("gewoond", "lived", "khuh-VOHNT"),
           V("gespeeld", "played", "khuh-SPAYLT"), V("gehoord", "heard", "khuh-HOHRT"), V("gemaakt", "made", "khuh-MAAHKT"), V("geleerd", "learned", "khuh-LAYRT")]),
    info("Ik heb gewerkt", "The perfect tense with hebben", paragraphs=[
      "For things that are done (yesterday, last week) Dutch mostly uses hebben + a past participle: Ik heb gisteren gewerkt. Wij hebben pizza gegeten.",
      "hebben is in place 2, the participle goes to the END — just like the second verb with willen/moeten.",
      "Regular participle: ge + stem + t or d. The stem is the ik-form (werk, kook, woon).",
      "t or d? If the stem ends in one of the letters of 'soft ketchup' (s, f, t, k, ch, p), you add t: gewerkt, gekookt, gefietst. Otherwise d: gewoond, gespeeld, gehoord.",
      "A stem that already ends in t or d gets nothing extra: wachten → gewacht, branden → gebrand.",
      "Some very common verbs are irregular — learn them as words for now: doen → gedaan (Wat heb je gedaan?). More irregular ones (gegeten, gedronken) come in A2 Thema 4."],
      examples=[("Ik heb gisteren gewerkt.", "I worked yesterday."), ("Wij hebben samen gekookt.", "We cooked together."), ("Heb je al gekookt?", "Have you cooked yet?")]),
    text("Een berichtje op maandag", "A Monday message", [
      L("Hoi Lina! Wat heb je in het weekend gedaan?", "Hi Lina! What did you do on the weekend?", "Ravi"),
      L("Zaterdag heb ik gewerkt. Zondag hebben we gefietst naar Zeist.", "On Saturday I worked. On Sunday we cycled to Zeist.", "Lina"),
      L("Leuk! Ik heb niet veel gedaan. Ik heb een taart gemaakt en ik heb Nederlands geleerd.", "Nice! I didn't do much. I made a cake and I studied Dutch.", "Ravi"),
      L("Goed bezig! Heb je de nieuwe podcast gehoord?", "Good for you! Have you heard the new podcast?", "Lina"), L("Nee, nog niet.", "No, not yet.", "Ravi")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Lina heeft zaterdag gewerkt.", True, "Lina worked on Saturday.", "Ja.", "Yes."),
      TF("Lina heeft zondag gewandeld.", False, "Lina walked on Sunday.", "Nee, ze hebben gefietst naar Zeist.", "No, they cycled."),
      TF("Ravi heeft een taart gemaakt.", True, "Ravi made a cake.", "Ja.", "Yes."),
      TF("Ravi heeft de podcast al gehoord.", False, "Ravi has already heard the podcast.", "Nee: 'Nee, nog niet.'", "No, not yet.")]),
    choice("t of d?", "t or d?", [
      CH("werken → ge…", ["gewerkt", "gewerkd"], 0, None, ("stam werk eindigt op k (soft ketchup) → t.", "werk ends in k → t.")),
      CH("wonen → ge…", ["gewoont", "gewoond"], 1, None, ("stam woon eindigt op n → d.", "woon ends in n → d.")),
      CH("fietsen → ge…", ["gefietst", "gefietsd"], 0, None, ("stam fiets eindigt op s → t.", "fiets ends in s → t.")),
      CH("spelen → ge…", ["gespeelt", "gespeeld"], 1, None, ("stam speel eindigt op l → d.", "speel ends in l → d.")),
      CH("koken → ge…", ["gekookt", "gekookd"], 0, None, ("stam kook eindigt op k → t.", "kook ends in k → t.")),
      CH("horen → ge…", ["gehoort", "gehoord"], 1, None, ("stam hoor eindigt op r → d.", "hoor ends in r → d."))]),
    conj([("Ik heb gisteren ___.", "werken", "gewerkt", "I worked yesterday.", "ge + werk + t (k is soft ketchup)", "ge + werk + t"),
          ("Wij hebben in Leiden ___.", "wonen", "gewoond", "We lived in Leiden.", "ge + woon + d", "ge + woon + d"),
          ("Heb jij vanochtend ___?", "koken", "gekookt", "Did you cook this morning?", "ge + kook + t", "ge + kook + t"),
          ("Mijn zus heeft piano ___.", "spelen", "gespeeld", "My sister played piano.", "ge + speel + d", "ge + speel + d")]),
    order([(["ik", "heb", "gisteren", "gewerkt"], "Ik heb gisteren gewerkt.", "I worked yesterday."),
           (["wij", "hebben", "samen", "gekookt"], "Wij hebben samen gekookt.", "We cooked together."),
           (["wat", "heb", "je", "gedaan"], "Wat heb je gedaan?", "What did you do?")]),
    say([("Say what you did yesterday.", "Gisteren heb ik gewerkt."), ("Ask a friend what they did on the weekend.", "Wat heb je in het weekend gedaan?"),
         ("Say you cooked last night.", "Gisteravond heb ik gekookt.")]),
  ])

# ---------------------------------------------------------------- 11.12
lessons["t11-12"] = dict(number="11.12", nl="Zin in een terrasje?", en="Making plans: inviting, accepting, saying no",
  goals=["Invite someone: Heb je zin om …? Zullen we …?", "Say yes or no politely: Leuk! / Helaas, ik kan niet.", "Suggest something else: Kan het ook …?"],
  sections=[
    vocab([V("Heb je zin om … te …?", "Do you feel like …?", "hep yuh ZIN om … tuh"), V("Zullen we …?", "Shall we …?", "ZUL-luh vuh"), V("het terras · het terrasje", "the (café) terrace", "ut tuh-RAHS · ut tuh-RAHS-yuh"),
           V("Leuk!", "Fun! · Sounds good!", "LURK"), V("Gezellig!", "How nice!", "khuh-ZEL-lukh"), V("Ik kan helaas niet.", "Unfortunately I can't.", "ik KAHN hay-LAAHS NEET"),
           V("Kan het ook …?", "Could we also …? · How about …?", "KAHN ut OHK"), V("een andere keer", "another time", "un AHN-duh-ruh KAYR"), V("de film", "the movie", "duh FILM"), V("afspreken", "to arrange to meet", "AHF-spray-kuh")]),
    text("Een terrasje", "A drink on the terrace", [
      L("Het is mooi weer! Heb je zin om vanmiddag op een terrasje te zitten?", "The weather is nice! Do you feel like sitting on a terrace this afternoon?", "Tess"),
      L("Leuk, maar vanmiddag kan ik helaas niet. Ik moet werken.", "Sounds good, but unfortunately I can't this afternoon. I have to work.", "Sem"),
      L("Jammer. Kan het ook vanavond?", "Too bad. How about tonight?", "Tess"), L("Ja, vanavond kan ik wel. Zullen we om zeven uur afspreken?", "Yes, tonight works. Shall we meet at seven?", "Sem"),
      L("Prima. Bij het café op de Oudegracht?", "Great. At the café on the Oudegracht?", "Tess"), L("Gezellig! Tot vanavond.", "How nice! See you tonight.", "Sem")]),
    info("Uitnodigen en antwoorden", "Inviting and answering", paragraphs=[
      "Heb je zin om … te + verb? (te + infinitive at the end): Heb je zin om te fietsen? Or with a noun: Heb je zin in koffie?",
      "Zullen we …? = Shall we …? with the verb at the end: Zullen we naar de film gaan?",
      "Saying no politely: start positive (Leuk!), then helaas + reason, then offer something else: Kan het ook zaterdag? / Een andere keer graag!",
      "Dutch people plan ahead and use their agenda a lot — even with friends. 'Spontaneous tonight?' happens, but next week is more common."],
      examples=[("Heb je zin om te fietsen?", "Do you feel like going for a bike ride?"), ("Zullen we naar de film gaan?", "Shall we go to the movies?"), ("Leuk, maar ik kan helaas niet.", "Sounds fun, but unfortunately I can't.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Tess wil op een terrasje zitten.", True, "Tess wants to sit on a terrace.", "Ja, het is mooi weer.", "Yes."),
      TF("Sem kan vanmiddag.", False, "Sem can make it this afternoon.", "Nee, hij moet werken.", "No, he has to work."),
      TF("Ze spreken om zeven uur af.", True, "They meet at seven.", "Ja.", "Yes."),
      TF("Ze gaan naar de film.", False, "They go to the movies.", "Nee, naar een café op de Oudegracht.", "No, to a café.")]),
    choice("Welk antwoord is beleefd?", "Which answer is polite?", [
      CH("Heb je zin om zaterdag te komen eten? (you can't)", ["Leuk! Helaas kan ik zaterdag niet. Kan het ook zondag?", "Nee.", "Ik wil niet."], 0, None, ("Positief + helaas + iets anders voorstellen.", "Positive + helaas + an alternative.")),
      CH("Zullen we koffie drinken? (you'd like to)", ["Gezellig! Wanneer?", "Misschien niet.", "Waarom?"], 0, None, ("Ja zeggen: Gezellig!", "Saying yes: Gezellig!"))]),
    order([(["heb", "je", "zin", "om", "te", "fietsen"], "Heb je zin om te fietsen?", "Do you feel like a bike ride?"),
           (["zullen", "we", "naar", "de", "film", "gaan"], "Zullen we naar de film gaan?", "Shall we go to the movies?"),
           (["kan", "het", "ook", "zaterdag"], "Kan het ook zaterdag?", "How about Saturday?")]),
    say([("Invite a friend for coffee.", "Heb je zin in koffie?"), ("Say no politely and suggest Sunday.", "Leuk, maar ik kan helaas niet. Kan het ook zondag?"),
         ("Suggest going for a walk.", "Zullen we wandelen?")]),
  ])

# ---------------------------------------------------------------- 11.13
lessons["t11-13"] = dict(number="11.13", nl="Luisteren: een voicemail", en="Listening: understanding a voicemail",
  goals=["Understand who calls, why, and what you have to do", "Catch names, times and numbers in a message", "Leave a short voicemail yourself"],
  sections=[
    vocab([V("de voicemail", "the voicemail", "duh VOYS-mayl"), V("inspreken", "to leave a (voice) message", "IN-spray-kuh"), V("terugbellen", "to call back", "tuh-RUHKH-bel-luh"),
           V("het nummer", "the number", "ut NUM-mur"), V("bereikbaar", "reachable · available", "buh-REYK-baahr"), V("Met …", "This is … (on the phone)", "MET"),
           V("Ik bel over …", "I'm calling about …", "ik BEL OH-vur"), V("Wilt u mij terugbellen?", "Would you call me back?", "VILT ew mey tuh-RUHKH-bel-luh")]),
    info("Wat hoor je in een voicemail?", "What's in a voicemail?", paragraphs=[
      "Most voicemails go: greeting + Met [name] (+ company) + Ik bel over … + what they want + phone number + bye.",
      "Listen for: WHO (Met …), WHY (Ik bel over …), WHAT TO DO (Wilt u terugbellen? / U hoeft niets te doen), WHEN and the NUMBER.",
      "Dutch phone numbers are said in pairs or one by one: 06 12 34 56 78 = nul zes, twaalf, vierendertig, zesenvijftig, achtenzeventig (or digit by digit).",
      "The site's listening clips use the Dutch voice; replay them as often as you like."]),
    text("Drie voicemails", "Three voicemails", [
      L("Goedemiddag, met Maaike van de tandartspraktijk. Ik bel over uw afspraak van donderdag. De tandarts is ziek. Wilt u ons terugbellen voor een nieuwe afspraak? Dank u wel.",
        "Good afternoon, this is Maaike from the dentist's office. I'm calling about your appointment on Thursday. The dentist is sick. Would you call us back for a new appointment? Thank you."),
      L("Hoi, met Bart. Ik kom vanavond iets later, om acht uur. Ik neem de taart mee! Tot straks.",
        "Hi, it's Bart. I'm coming a bit later tonight, at eight. I'll bring the cake! See you later."),
      L("Goedemorgen, met de garage. Uw auto is klaar. U kunt hem vanaf vier uur ophalen. U hoeft niet terug te bellen.",
        "Good morning, this is the garage. Your car is ready. You can pick it up from four o'clock. You don't have to call back.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De tandarts is ziek.", True, "The dentist is sick.", "Ja, daarom moet de afspraak verzet worden.", "Yes."),
      TF("Je moet de tandartspraktijk terugbellen.", True, "You have to call the dentist's office back.", "Ja: 'Wilt u ons terugbellen?'", "Yes."),
      TF("Bart komt vanavond om zeven uur.", False, "Bart comes at seven tonight.", "Nee, om acht uur — iets later.", "No, at eight."),
      TF("Bart neemt de taart mee.", True, "Bart brings the cake.", "Ja.", "Yes."),
      TF("Je moet de garage terugbellen.", False, "You have to call the garage back.", "Nee: 'U hoeft niet terug te bellen.'", "No, you don't have to."),
      TF("De auto kun je vanaf vier uur ophalen.", True, "You can pick up the car from four.", "Ja.", "Yes.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("Ik bel over uw afspraak.", ["Ik bel over uw afspraak.", "Ik bel over uw auto.", "Ik bel u terug."], 0),
      ("Wilt u mij terugbellen?", ["Wilt u mij terugbellen?", "Wilt u mij helpen?", "Wilt u een afspraak?"], 0),
      ("nul zes, twaalf, vierendertig, zesenvijftig, achtenzeventig", ["06 12 34 56 78", "06 21 43 65 87", "06 12 43 56 87"], 0),
      ("U hoeft niet terug te bellen.", ["U moet terugbellen.", "U hoeft niet terug te bellen.", "U kunt niet bellen."], 1)]),
    choice("Wat moet je doen?", "What do you have to do?", [
      CH("'Wilt u ons terugbellen?'", ["Call them back", "Nothing", "Go there now"], 0, None, ("terugbellen = call back.", "Call back.")),
      CH("'U hoeft niets te doen.'", ["Nothing", "Call back", "Send an e-mail"], 0, None, ("niets hoeven te doen = nothing to do.", "Nothing.")),
      CH("'U kunt uw fiets vanaf drie uur ophalen.'", ["Pick up the bike from 3 o'clock", "Bring the bike at 3", "Call at 3"], 0, None, ("ophalen = pick up.", "pick up = ophalen."))]),
    say([("Leave a voicemail: say who you are and that you're calling about the appointment.", "Hallo, met Sam. Ik bel over de afspraak van morgen."),
         ("Ask them to call you back.", "Wilt u mij terugbellen?"), ("End the voicemail politely.", "Dank u wel, tot ziens.")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
