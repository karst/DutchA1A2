"""A2 · Thema 13 "Gezondheid" — lessons t13-01 … t13-13 (reference generator; edit the JSON directly afterwards).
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
def spell(items, title="Zet de letters goed", en="Put the letters in order"):
    return ex("spell", title, en, "Tap the letters in the right order.", items=[{"a": a, "hint": h} for a, h in items])
def order(items, title="Zinsbouw", en="Word order"):
    return ex("order", title, en, "Tap the words in the right order.",
              items=[{"words": w, "a": a if isinstance(a, list) else [a], "en": e} for w, a, e in items])
def conj(items, title="Vervoegen", en="Conjugate"):
    return ex("conjugate", title, en, "Type the right form of the verb.",
              items=[{"q": q, "verb": v, "a": a if isinstance(a, list) else [a], "en": e, "why": W(wn, we)} for q, v, a, e, wn, we in items])
GF = ["goed", "fout"]

def review(items, title="Weet je het nog?", en="Do you remember? — review of earlier lessons"):
    return ex("choice", title, en, "These come from earlier lessons. Can you still do them?", items=items)

lessons = {}

# ---------------------------------------------------------------- 13.1
lessons["t13-01"] = dict(number="13.1", nl="Een eigen huisarts", en="Registering with a GP and making an appointment",
  goals=["Register with a huisarts (GP) in your neighborhood", "Understand that the assistant asks questions first (triage)", "Make an appointment and say what's wrong"],
  sections=[
    vocab([V("de huisarts", "the family doctor · GP", "duh HOWS-ahrts"), V("de doktersassistent", "the doctor's assistant", "duh DOK-turs-ahs-sis-tent"), V("de praktijk", "the practice", "duh prahk-TEIK"),
           V("zich inschrijven bij", "to register with", "zikh IN-skhrey-vuh bey"), V("het inschrijfformulier", "the registration form", "ut IN-skhreyf-for-muu-leer"), V("de klacht", "the complaint · symptom", "duh KLAHKHT"),
           V("Wat zijn uw klachten?", "What are your symptoms?", "VAHT zein uu KLAHKH-tuh"), V("Sinds wanneer?", "Since when?", "SINTS vahn-AYR"), V("het spreekuur", "the consulting hours", "ut SPRAYK-uur"),
           V("de verwijzing", "the referral", "duh vur-VEI-zing"), V("de specialist", "the specialist", "duh spay-shah-LIST"), V("het ziekenhuis", "the hospital", "ut ZEE-kun-hows")]),
    info("De huisarts in Nederland", "The GP in the Netherlands", paragraphs=[
      "In the Netherlands you register with ONE huisarts near your home (often within about 15 minutes). New neighborhood (12.11)? Register with a new practice there. Some practices are full — then ask the next one.",
      "The huisarts is your first stop for almost everything. You can't just walk into a hospital specialist: you need a verwijzing (referral) from your GP. That's different from the US, where you often pick a specialist yourself.",
      "When you call, the doktersassistent asks about your symptoms first. That's normal (triage): they decide if you need an appointment today, later, or just advice on the phone.",
      "A visit to the huisarts doesn't count toward your eigen risico (deductible) — more about that in 13.6."],
      examples=[("Ik wil me graag inschrijven bij deze praktijk.", "I'd like to register with this practice."), ("Ik heb al drie dagen keelpijn.", "I've had a sore throat for three days."), ("Kan ik vandaag nog komen?", "Can I still come today?")]),
    text("Aan de telefoon met de praktijk", "On the phone with the practice", [
      L("Huisartsenpraktijk De Linde, u spreekt met Anouk.", "De Linde GP practice, Anouk speaking.", "Anouk"),
      L("Goedemorgen, met Taylor Brooks. Ik ben nieuw in de buurt. Kan ik me bij jullie inschrijven?", "Good morning, Taylor Brooks. I'm new in the area. Can I register with you?", "Taylor"),
      L("Ja, dat kan. U kunt het inschrijfformulier op onze website invullen. Neem bij uw eerste afspraak uw ID-kaart mee.", "Yes, you can. You can fill in the registration form on our website. Bring your ID card to your first appointment.", "Anouk"),
      L("Prima. En ik wil ook graag een afspraak maken. Ik heb al een week last van mijn rug.", "Fine. And I'd also like to make an appointment. My back has been bothering me for a week.", "Taylor"),
      L("Wat zijn uw klachten precies? Heeft u veel pijn?", "What exactly are your symptoms? Are you in a lot of pain?", "Anouk"),
      L("Het doet pijn als ik lang zit. Ik kan wel gewoon lopen.", "It hurts when I sit for a long time. I can walk normally.", "Taylor"),
      L("Dan maak ik een afspraak voor donderdag om tien over half negen bij dokter Visser.", "Then I'll make an appointment for Thursday at twenty to nine with Dr. Visser.", "Anouk")],
      "The practice and the people are made up."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor woont al lang in de buurt.", False, "Taylor has lived in the area for a long time.", "Nee, Taylor is nieuw in de buurt.", "No, Taylor is new."),
      TF("Het inschrijfformulier staat op de website.", True, "The registration form is on the website.", "Ja.", "Yes."),
      TF("Taylor heeft last van de rug.", True, "Taylor has back trouble.", "Ja, al een week.", "Yes, for a week."),
      TF("Taylor kan niet lopen.", False, "Taylor can't walk.", "Nee, lopen gaat gewoon.", "No, walking is fine."),
      TF("De afspraak is om 8:40.", True, "The appointment is at 8:40.", "Ja, tien over half negen = 8:40.", "Yes: 8:40 a.m.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("Je wilt een nieuwe huisarts.", ["Kan ik me bij jullie inschrijven?", "Kan ik een recept halen?", "Waar is het ziekenhuis?"], 0, None, ("inschrijven = register.", "register.")),
      CH("De assistent vraagt: Sinds wanneer heeft u dit?", ["Sinds maandag.", "Om tien uur.", "Bij de apotheek."], 0, None, ("Sinds wanneer → sinds + moment.", "since + moment.")),
      CH("Je wilt naar een specialist in het ziekenhuis. Wat heb je nodig?", ["een verwijzing van de huisarts", "een paspoort", "een afspraak bij de tandarts"], 0, None, ("Eerst de huisarts, dan een verwijzing.", "Referral first.")),
      CH("Waarom vraagt de assistent naar je klachten?", ["Ze bepaalt hoe snel je moet komen.", "Ze is nieuwsgierig.", "Ze wil je niet helpen."], 0, None, ("Triage: hoe snel is hulp nodig?", "Triage."))]),
    order([(["ik", "wil", "me", "graag", "inschrijven"], "Ik wil me graag inschrijven.", "I'd like to register."),
           (["ik", "heb", "al", "een", "week", "last", "van", "mijn", "rug"], "Ik heb al een week last van mijn rug.", "My back has been bothering me for a week."),
           (["kan", "ik", "vandaag", "nog", "komen"], "Kan ik vandaag nog komen?", "Can I still come today?")]),
    review([
      CH("Ik heb last ___ mijn knie. (5.9)", ["van", "met", "op"], 0, None, ("last hebben van.", "last van.")),
      CH("Tien over half negen = … (6.15)", ["8:40", "9:10", "8:20"], 0, None, ("half negen + tien minuten = 8:40.", "8:30 + 10.")),
      CH("Ik heb ___ een week keelpijn. (11.1)", ["al", "sinds", "geleden"], 0, None, ("al + periode.", "al + period.")),
      CH("Je belt de praktijk. Je zegt: (11.13)", ["Goedemorgen, met Taylor.", "Hé, ik ben het."], 0, None, ("met + naam.", "met + name.")),
      CH("Ik heb een afspraak ___ donderdag. (7.10)", ["op", "om", "in"], 0, None, ("op + dag.", "op + day."))]),
    say([("Ask if you can register with the practice.", "Kan ik me bij jullie inschrijven?"), ("Say you've had a headache for two days.", "Ik heb al twee dagen hoofdpijn."), ("Ask if you can still come today.", "Kan ik vandaag nog komen?")]),
  ])

# ---------------------------------------------------------------- 13.2
lessons["t13-02"] = dict(number="13.2", nl="Ik voel me niet lekker", en="Reflexive verbs: zich voelen, zich vergissen, zich haasten",
  goals=["Use reflexive verbs with me, je, zich, ons, jullie, zich", "Say how you feel: Ik voel me …", "Know some common reflexive verbs"],
  sections=[
    info("Werkwoorden met zich", "Verbs with zich", tableNl=True, table=[
      ["", "zich voelen", "zich haasten"], ["ik", "voel me", "haast me"], ["jij / je", "voelt je", "haast je"], ["u", "voelt u (of zich)", "haast u (of zich)"],
      ["hij / zij / het", "voelt zich", "haast zich"], ["wij", "voelen ons", "haasten ons"], ["jullie", "voelen je", "haasten je"], ["zij (mv.)", "voelen zich", "haasten zich"]], paragraphs=[
      "Some Dutch verbs need a little extra word that points back to the subject: Ik voel ME niet lekker. English does this only sometimes ('I hurt myself'); Dutch does it more.",
      "You already know one from 8.6 and 12.11: zich inschrijven (Ik schrijf me in).",
      "Common ones: zich voelen (to feel), zich vergissen (to be mistaken), zich haasten (to hurry), zich verslapen (to oversleep), zich aankleden (to get dressed), zich zorgen maken (to worry), zich ziek melden (to call in sick — 13.9).",
      "Inversion (11.2): Vandaag voel ik me beter. In a question: Voel je je beter? (yes — je je!)"],
      examples=[("Ik voel me niet lekker.", "I don't feel well."), ("Sorry, ik vergis me.", "Sorry, I'm mistaken."), ("Maak je geen zorgen.", "Don't worry.")]),
    text("Een slechte ochtend", "A bad morning", [
      L("Hé, voel je je wel goed? Je ziet een beetje bleek.", "Hey, are you feeling okay? You look a bit pale.", "Jeroen"),
      L("Niet echt. Ik heb me verslapen, ik heb me gehaast en nu voel ik me duizelig.", "Not really. I overslept, I rushed, and now I feel dizzy.", "Taylor"),
      L("Heb je wel ontbeten?", "Did you have breakfast?", "Jeroen"),
      L("Nee … geen tijd.", "No … no time.", "Taylor"),
      L("Ga even zitten. Ik haal een kop thee en een broodje voor je.", "Sit down for a bit. I'll get you a cup of tea and a roll.", "Jeroen"),
      L("Dank je. Maak je geen zorgen, het gaat zo wel weer.", "Thanks. Don't worry, it'll be fine in a minute.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor ziet bleek.", True, "Taylor looks pale.", "Ja, een beetje bleek.", "Yes."),
      TF("Taylor was vroeg wakker.", False, "Taylor woke up early.", "Nee, Taylor heeft zich verslapen.", "No, Taylor overslept."),
      TF("Taylor heeft ontbeten.", False, "Taylor had breakfast.", "Nee, geen tijd.", "No time."),
      TF("Jeroen haalt koffie.", False, "Jeroen gets coffee.", "Nee, thee en een broodje.", "No, tea and a roll.")]),
    choice("Me, je, zich of ons?", "Me, je, zich or ons?", [
      CH("Ik voel ___ niet lekker.", ["me", "zich", "je"], 0, None, ("ik → me.", "ik → me.")),
      CH("Hij haast ___ naar het station.", ["zich", "hem", "me"], 0, None, ("hij → zich.", "hij → zich.")),
      CH("Wij vergissen ___ niet!", ["ons", "zich", "onze"], 0, None, ("wij → ons.", "wij → ons.")),
      CH("Voel jij ___ beter?", ["je", "zich", "jou"], 0, None, ("jij → je.", "jij → je.")),
      CH("Mijn ouders maken ___ zorgen.", ["zich", "hun", "ons"], 0, None, ("zij (mv.) → zich.", "they → zich.")),
      CH("Hoe voelt u ___?", ["zich", "me", "ons"], 0, None, ("u → zich (of u).", "u → zich."))]),
    conj([("Ik ___ me snel. (zich aankleden)", "aankleden", "kleed aan", "I get dressed quickly.", "Scheidbaar: ik kleed me … aan", "Separable too: kleed … aan."),
          ("Zij ___ zich vaak. (zich verslapen)", "verslapen", "verslaapt", "She often oversleeps.", "zij (enkelvoud) → verslaapt", "she → verslaapt"),
          ("Jullie ___ je. (zich vergissen)", "vergissen", "vergissen", "You're mistaken.", "jullie → vergissen", "jullie → vergissen")]),
    order([(["ik", "voel", "me", "niet", "lekker"], "Ik voel me niet lekker.", "I don't feel well."),
           (["vandaag", "voel", "ik", "me", "beter"], "Vandaag voel ik me beter.", "Today I feel better."),
           (["maak", "je", "geen", "zorgen"], "Maak je geen zorgen.", "Don't worry.")]),
    review([
      CH("Ga even ___. (11.6: imperative of zitten)", ["zitten", "zit", "zat"], 0, "Sit down for a bit.", ("Ga + heel werkwoord.", "Ga + infinitive.")),
      CH("Ik ___ hoofdpijn. (5.7)", ["heb", "ben", "voel"], 0, None, ("hoofdpijn hebben.", "hebben.")),
      CH("Hoe gaat het? — ___ goed. (1.8)", ["Niet zo", "Geen"], 0, None, ("niet zo goed.", "not so good.")),
      CH("Ik schrijf ___ in bij de huisarts. (13.1)", ["me", "mij zelf", "zich"], 0, None, ("ik → me.", "ik → me.")),
      CH("Heb je ontbeten? — Nee, ___ tijd. (8.9)", ["geen", "niet"], 0, None, ("geen + zelfstandig naamwoord.", "geen + noun."))]),
    say([("Say you don't feel well.", "Ik voel me niet lekker."), ("Tell a friend not to worry.", "Maak je geen zorgen."), ("Say you overslept.", "Ik heb me verslapen.")]),
  ])

# ---------------------------------------------------------------- 13.3
lessons["t13-03"] = dict(number="13.3", nl="Spoed!", en="Emergencies: 112, the huisartsenpost and the ER",
  goals=["Know when to call 112, your huisarts or the huisartsenpost", "Give the key information on the phone: what, where, who", "Know that the ER (SEH) usually needs a referral first"],
  sections=[
    vocab([V("de spoed", "the urgency · emergency", "duh SPOOT"), V("de ambulance", "the ambulance", "duh ahm-buu-LAHN-suh"), V("de huisartsenpost", "the out-of-hours GP service", "duh hows-AHRT-suh-post"),
           V("de spoedeisende hulp (SEH)", "the emergency room", "duh spoot-EY-sun-duh HUHLP"), V("levensgevaarlijk", "life-threatening", "LAY-vuns-khuh-vaahr-luk"), V("bewusteloos", "unconscious", "buh-VUHS-tuh-lohs"),
           V("ademen", "to breathe", "AAH-duh-muh"), V("bloeden", "to bleed", "BLOO-duh"), V("gevallen", "fallen", "khuh-VAHL-luh"), V("het ongeluk", "the accident", "ut ON-khuh-luhk"),
           V("de EHBO", "first aid", "duh ay-haah-bay-OH", "Eerste Hulp Bij Ongelukken"), V("Blijf aan de lijn.", "Stay on the line.", "BLEYF aahn duh LEYN")]),
    info("Wie bel je?", "Who do you call?", tableNl=True, table=[
      ["situatie", "wie bel je?"], ["levensgevaar: iemand ademt niet, is bewusteloos, bloedt heel erg", "112 (ambulance, politie, brandweer)"],
      ["dringend, maar niet levensgevaarlijk — op een werkdag overdag", "je eigen huisarts"], ["dringend, 's avonds, 's nachts, in het weekend of op een feestdag", "de huisartsenpost"],
      ["niet dringend", "een gewone afspraak bij de huisarts"]], paragraphs=[
      "112 is the emergency number for ambulance, police and fire (like 911 in the US). It works 24 hours a day.",
      "Not life-threatening but it can't wait? On weekdays during office hours, call your own GP. In the evening, at night, on weekends and holidays: the huisartsenpost. You find its number on your GP's website or answering machine.",
      "Don't go straight to the hospital's emergency room (SEH) — call the huisartsenpost first, except in a life-threatening situation. The huisartsenpost is free; the SEH counts toward your eigen risico (13.6), and without need or referral you may have to pay all of it yourself.",
      "On the phone with 112, say: what happened (Er is een ongeluk), where (the address!), and how the person is (Hij ademt wel / Ze is bewusteloos). Then stay on the line."],
      examples=[("Er is iemand gevallen en hij is bewusteloos.", "Someone fell and he's unconscious."), ("Het adres is Van Lieflandlaan 8 in Utrecht.", "The address is Van Lieflandlaan 8 in Utrecht."), ("Mijn kind heeft hoge koorts en het is zaterdag.", "My child has a high fever and it's Saturday.")]),
    text("Zaterdagavond", "Saturday evening", [
      L("Huisartsenpost, goedenavond. Wat is er aan de hand?", "Out-of-hours GP, good evening. What's the matter?", "assistent"),
      L("Goedenavond. Mijn vriend heeft zich gesneden in zijn hand. Het bloedt veel.", "Good evening. My friend has cut his hand. It's bleeding a lot.", "Taylor"),
      L("Is hij wakker en kan hij gewoon praten?", "Is he awake and can he talk normally?", "assistent"),
      L("Ja, hij is wakker. Hij houdt een handdoek op de wond.", "Yes, he's awake. He's holding a towel on the wound.", "Taylor"),
      L("Goed zo. Blijf drukken. Kunnen jullie over een half uur hier zijn? Dan kijkt de dokter ernaar.", "Good. Keep pressing. Can you be here in half an hour? Then the doctor will look at it.", "assistent"),
      L("Ja, we komen meteen. Wat is het adres?", "Yes, we're coming right away. What's the address?", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor belt 112.", False, "Taylor calls 112.", "Nee, de huisartsenpost: het is niet levensgevaarlijk.", "No, the out-of-hours GP."),
      TF("De vriend heeft zich gesneden.", True, "The friend cut himself.", "Ja, in zijn hand.", "Yes, his hand."),
      TF("De vriend is bewusteloos.", False, "The friend is unconscious.", "Nee, hij is wakker.", "No, he's awake."),
      TF("Ze moeten naar de huisartsenpost komen.", True, "They have to come to the out-of-hours GP.", "Ja, over een half uur.", "Yes, in half an hour.")]),
    choice("Wie bel je?", "Who do you call?", [
      CH("Iemand ligt op straat en ademt niet.", ["112", "de huisartsenpost", "de apotheek"], 0, None, ("Levensgevaar → 112.", "Life-threatening → 112.")),
      CH("Dinsdagochtend. Je hebt al drie dagen oorpijn.", ["je huisarts", "112", "de SEH"], 0, None, ("Werkdag, niet levensgevaarlijk → huisarts.", "Weekday → your GP.")),
      CH("Zondag. Je kind heeft hoge koorts en wordt niet beter.", ["de huisartsenpost", "je huisarts (de praktijk is dicht)", "de tandarts"], 0, None, ("Weekend + dringend → huisartsenpost.", "Weekend → huisartsenpost.")),
      CH("Er is brand in je keuken.", ["112", "de huisartsenpost", "de verhuurder"], 0, None, ("112 = ook de brandweer.", "112 is also the fire brigade.")),
      CH("Moet je eerst bellen voordat je naar de SEH gaat (geen levensgevaar)?", ["Ja, de huisarts of de huisartsenpost", "Nee, gewoon gaan"], 0, None, ("Eerst bellen, behalve bij levensgevaar.", "Call first."))]),
    order([(["er", "is", "een", "ongeluk", "gebeurd"], "Er is een ongeluk gebeurd.", "There's been an accident."),
           (["hij", "ademt", "wel"], "Hij ademt wel.", "He is breathing."),
           (["het", "adres", "is", "Lindestraat", "vijf"], "Het adres is Lindestraat vijf.", "The address is Lindestraat five.")]),
    review([
      CH("Hij heeft ___ gesneden. (13.2)", ["zich", "hem", "zijn"], 0, None, ("hij → zich.", "hij → zich.")),
      CH("Er ___ iemand gevallen. (13.5 preview)", ["is", "heeft"], 0, None, ("vallen → is gevallen.", "is gevallen.")),
      CH("Blijf ___! (11.6)", ["drukken", "drukt", "gedrukt"], 0, "Keep pressing!", ("blijven + heel werkwoord.", "Infinitive.")),
      CH("De praktijk is ___ in het weekend. (6.11)", ["dicht", "open", "vol"], 0, None, ("dicht = closed.", "closed.")),
      CH("Over een half uur = … (6.15)", ["in 30 minutes", "at half past", "30 minutes ago"], 0, None, ("over + tijd = in.", "in."))]),
    say([("Say there's been an accident.", "Er is een ongeluk gebeurd."), ("Give your address on the phone.", "Het adres is …"), ("Say the person is awake but bleeding a lot.", "Hij is wakker, maar hij bloedt veel.")]),
  ])

# ---------------------------------------------------------------- 13.4
lessons["t13-04"] = dict(number="13.4", nl="Bij de apotheek", en="At the pharmacy: prescriptions and the label",
  goals=["Pick up medicine with a recept (prescription)", "Read the label: how often, when, how much", "Know what a bijsluiter (leaflet) is"],
  sections=[
    vocab([V("de apotheek", "the pharmacy", "duh ah-poh-TAYK"), V("de apotheker", "the pharmacist", "duh ah-poh-TAY-kur"), V("het recept", "the prescription", "ut ruh-SEPT"),
           V("de bijsluiter", "the leaflet (in the box)", "duh BEY-slow-tur"), V("het etiket", "the label", "ut ay-tee-KET"), V("de tablet", "the tablet · pill", "duh tah-BLET"),
           V("innemen", "to take (medicine)", "IN-nay-muh"), V("voor het eten", "before meals", "vohr ut AY-tuh"), V("na het eten", "after meals", "naah ut AY-tuh"),
           V("de bijwerking", "the side effect", "duh BEY-ver-king"), V("de drogist", "the drugstore", "duh droh-KHIST"), V("zonder recept", "over the counter", "ZON-dur ruh-SEPT")]),
    info("Recept, etiket en bijsluiter", "Prescription, label and leaflet", paragraphs=[
      "Medicine with a prescription (recept) you only get at the apotheek. The GP usually sends the prescription digitally — you just pick it up. Simple things like painkillers in small packs you can also buy without a prescription at the drogist or supermarket.",
      "The pharmacy puts an etiket (label) on the box with YOUR instructions. Read it carefully: 3 × per dag 1 tablet = 1 tablet, 3 times a day.",
      "In every box there's a bijsluiter: what the medicine is for, how to take it, side effects (bijwerkingen). Questions? Ask the apotheker — that's free.",
      "This lesson is about reading Dutch, not medical advice. Always follow your own label and ask your doctor or pharmacist."],
      examples=[("Ik kom een recept ophalen.", "I'm here to pick up a prescription."), ("Hoe vaak moet ik dit innemen?", "How often do I have to take this?"), ("Mag ik dit met alcohol gebruiken?", "Can I use this with alcohol?")]),
    text("Het etiket", "The label", [
      L("Apotheek De Brug — Utrecht", "De Brug Pharmacy — Utrecht", "etiket"),
      L("Voor: T. Brooks", "For: T. Brooks", "etiket"),
      L("Rugzalf, 1 tube", "Back ointment, 1 tube", "etiket"),
      L("2 × per dag dun insmeren op de pijnlijke plek.", "Apply a thin layer to the painful spot twice a day.", "etiket"),
      L("Niet op een wond gebruiken. Na gebruik de handen wassen.", "Don't use on a wound. Wash your hands after use.", "etiket"),
      L("Lees voor gebruik de bijsluiter.", "Read the leaflet before use.", "etiket")],
      "A made-up label for practice. Always follow the label on your own medicine."),
    text("Aan de balie", "At the counter", [
      L("Goedemiddag, ik kom een recept ophalen voor Brooks.", "Good afternoon, I'm here to pick up a prescription for Brooks.", "Taylor"),
      L("Wat is uw geboortedatum?", "What's your date of birth?", "apotheker"),
      L("Twaalf april negentienhonderd zevenennegentig.", "April twelfth, nineteen ninety-seven.", "Taylor"),
      L("Alstublieft, een rugzalf. Twee keer per dag insmeren. Heeft u nog vragen?", "Here you are, a back ointment. Apply twice a day. Any questions?", "apotheker"),
      L("Ja, mag ik daarna gewoon douchen?", "Yes, can I shower normally afterwards?", "Taylor"),
      L("Liever niet meteen. Wacht minstens een uur.", "Preferably not right away. Wait at least an hour.", "apotheker")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor krijgt tabletten.", False, "Taylor gets tablets.", "Nee, een zalf.", "No, an ointment."),
      TF("Taylor smeert de zalf twee keer per dag.", True, "Taylor applies it twice a day.", "Ja: 2 × per dag.", "Yes."),
      TF("Je mag de zalf op een wond doen.", False, "You may put it on a wound.", "Nee: niet op een wond gebruiken.", "No."),
      TF("De apotheker vraagt naar het adres.", False, "The pharmacist asks for the address.", "Nee, naar de geboortedatum.", "No, the date of birth."),
      TF("Taylor mag meteen douchen.", False, "Taylor may shower right away.", "Nee, minstens een uur wachten.", "No, wait an hour.")]),
    choice("Wat betekent het etiket?", "What does the label mean?", [
      CH("3 × per dag 1 tablet", ["1 tablet, three times a day", "3 tablets once a day", "1 tablet every 3 days"], 0, None, ("3 × per dag = drie keer per dag.", "three times a day.")),
      CH("Innemen na het eten", ["take after meals", "take before meals", "don't eat"], 0, None, ("na = after.", "after.")),
      CH("Niet gebruiken met alcohol", ["don't drink alcohol with it", "take it with a drink", "no water"], 0, None, ("niet met alcohol.", "No alcohol.")),
      CH("Waar staat informatie over bijwerkingen?", ["in de bijsluiter", "op de kassabon", "in de agenda"], 0, None, ("bijsluiter = leaflet.", "leaflet.")),
      CH("Medicijnen met een recept koop je …", ["bij de apotheek", "bij de drogist", "in de supermarkt"], 0, None, ("Met recept → apotheek.", "Prescription → pharmacy."))]),
    order([(["ik", "kom", "een", "recept", "ophalen"], "Ik kom een recept ophalen.", "I'm here to pick up a prescription."),
           (["hoe", "vaak", "moet", "ik", "dit", "innemen"], "Hoe vaak moet ik dit innemen?", "How often do I have to take this?")]),
    review([
      CH("Ik kom een recept ___. (11.3: ophalen)", ["ophalen", "haal op", "opgehaald"], 0, None, ("kom + heel werkwoord.", "Infinitive.")),
      CH("12-4-1997 = … (2.10, US)", ["April 12, 1997", "December 4, 1997", "April 1997, the 4th"], 0, None, ("Dag-maand-jaar.", "Day-month-year.")),
      CH("Medicijnen halen bij de … (5.12)", ["apotheek", "bakker", "gemeente"], 0, None, ("apotheek.", "pharmacy.")),
      CH("___ keer per dag? (7.2)", ["Hoe vaak", "Hoe laat", "Hoelang"], 0, None, ("hoe vaak = how often.", "how often.")),
      CH("Wacht ___ een uur. (6.10)", ["minstens", "geleden", "sinds"], 0, None, ("minstens = at least.", "at least."))]),
    say([("Say you've come to pick up a prescription.", "Ik kom een recept ophalen."), ("Ask how often you have to take it.", "Hoe vaak moet ik dit innemen?"), ("Ask if you can take it with food.", "Mag ik dit met eten innemen?")]),
  ])

# ---------------------------------------------------------------- 13.5
lessons["t13-05"] = dict(number="13.5", nl="Ik ben naar de dokter geweest", en="Perfect tense with hebben and zijn",
  goals=["Use the perfect tense with zijn for movement to a place and change: Ik ben gegaan, Hij is beter geworden", "Use hebben for (almost) everything else", "Learn some irregular past participles"],
  sections=[
    info("Hebben of zijn?", "Hebben or zijn?", tableNl=True, table=[
      ["hulpwerkwoord", "wanneer?", "voorbeeld"], ["hebben", "bijna altijd", "Ik heb gewerkt. Ik heb thee gedronken."],
      ["zijn", "beweging naar een plaats", "Ik ben naar de dokter gegaan. Ze is naar huis gefietst."], ["zijn", "verandering", "Hij is ziek geworden. Ze is gevallen."],
      ["zijn", "zijn en blijven", "Ik ben thuis geweest. We zijn thuis gebleven."]], paragraphs=[
      "In 11.11 you learned the perfect tense with hebben: Ik heb gewerkt. Most verbs use hebben.",
      "Some verbs use zijn: going somewhere (gaan, komen, fietsen/lopen + naar …), changing (worden, vallen, beginnen, sterven), and zijn + blijven themselves.",
      "Many common verbs are irregular — learn the participle with the verb: gaan → gegaan, komen → gekomen, zijn → geweest, worden → geworden, blijven → gebleven, drinken → gedronken, eten → gegeten, nemen → genomen, slapen → geslapen, doen → gedaan.",
      "Word order (11.5 rule!): the participle goes to the END: Ik ben gisteren naar de dokter gegaan."],
      examples=[("Ik ben gisteren naar de huisarts gegaan.", "I went to the GP yesterday."), ("Ik heb slecht geslapen.", "I slept badly."), ("Ze is gelukkig snel beter geworden.", "Fortunately she got better quickly.")]),
    text("Een berichtje aan een vriend", "A message to a friend", [
      L("Hoi Melle! Sorry dat ik niet ben gekomen gisteren.", "Hi Melle! Sorry I didn't come yesterday.", "Taylor"),
      L("Ik ben ziek geworden: koorts en keelpijn. Ik ben de hele dag in bed gebleven.", "I got sick: fever and a sore throat. I stayed in bed all day.", "Taylor"),
      L("Vanochtend ben ik naar de huisarts gegaan. Zij heeft in mijn keel gekeken.", "This morning I went to the GP. She looked in my throat.", "Taylor"),
      L("Het is een virus, dus ik heb geen medicijnen gekregen. Ik moet veel drinken en rusten.", "It's a virus, so I didn't get any medicine. I have to drink a lot and rest.", "Taylor"),
      L("Ik heb al twee liter thee gedronken, haha. Volgende week kom ik wel!", "I've already drunk two liters of tea, haha. I'll come next week!", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor is gisteren naar Melle gekomen.", False, "Taylor came to Melle's yesterday.", "Nee, Taylor is niet gekomen.", "No."),
      TF("Taylor is in bed gebleven.", True, "Taylor stayed in bed.", "Ja, de hele dag.", "Yes."),
      TF("De huisarts heeft antibiotica gegeven.", False, "The GP gave antibiotics.", "Nee, geen medicijnen: het is een virus.", "No medicine."),
      TF("Taylor heeft veel thee gedronken.", True, "Taylor drank a lot of tea.", "Ja, twee liter.", "Yes.")]),
    choice("Heb of ben?", "Heb or ben?", [
      CH("Ik ___ naar de apotheek gefietst.", ["ben", "heb"], 0, None, ("Naar een plaats → zijn.", "To a place → zijn.")),
      CH("Ik ___ de hele dag gewerkt.", ["heb", "ben"], 0, None, ("werken → hebben.", "hebben.")),
      CH("Mijn zoon ___ ziek geworden.", ["is", "heeft"], 0, None, ("worden → zijn.", "zijn.")),
      CH("Wij ___ thuis gebleven.", ["zijn", "hebben"], 0, None, ("blijven → zijn.", "zijn.")),
      CH("Ze ___ een tablet genomen.", ["heeft", "is"], 0, None, ("nemen → hebben.", "hebben.")),
      CH("___ je goed geslapen?", ["Heb", "Ben"], 0, None, ("slapen → hebben.", "hebben."))]),
    conj([("Ik ben naar de dokter ___. (gaan)", "gaan", "gegaan", "I went to the doctor.", "gaan → gegaan", "gaan → gegaan"),
          ("Hij is ziek ___. (worden)", "worden", "geworden", "He got sick.", "worden → geworden", "worden → geworden"),
          ("We hebben soep ___. (eten)", "eten", "gegeten", "We ate soup.", "eten → gegeten", "eten → gegeten"),
          ("Ik ben thuis ___. (blijven)", "blijven", "gebleven", "I stayed home.", "blijven → gebleven", "blijven → gebleven"),
          ("Heb je veel water ___? (drinken)", "drinken", "gedronken", "Did you drink a lot of water?", "drinken → gedronken", "drinken → gedronken")], title="Het voltooid deelwoord", en="The past participle"),
    order([(["ik", "ben", "gisteren", "naar", "de", "huisarts", "gegaan"], "Ik ben gisteren naar de huisarts gegaan.", "I went to the GP yesterday."),
           (["ik", "heb", "slecht", "geslapen"], "Ik heb slecht geslapen.", "I slept badly.")]),
    review([
      CH("Ik heb de hele dag ___. (11.11: werken)", ["gewerkt", "gewerkd", "werkte"], 0, None, ("'t kofschip: k → -t.", "k → t.")),
      CH("Ik ___ hoofdpijn. (1.15)", ["heb", "ben", "is"], 0, None, ("ik heb.", "ik heb.")),
      CH("Ik moet veel ___. (11.5)", ["drinken", "drink", "gedronken"], 0, None, ("moet + heel werkwoord.", "Infinitive.")),
      CH("Ik heb ___ medicijnen gekregen. (8.9)", ["geen", "niet"], 0, None, ("geen + zelfstandig naamwoord.", "geen.")),
      CH("Sorry dat ik niet ben ___. (komen)", ["gekomen", "gekomt", "komen"], 0, None, ("komen → gekomen.", "gekomen."))]),
    say([("Say you went to the doctor yesterday.", "Ik ben gisteren naar de dokter gegaan."), ("Say you stayed home.", "Ik ben thuis gebleven."), ("Say what you ate yesterday.", "Gisteren heb ik … gegeten.")]),
  ])

# ---------------------------------------------------------------- 13.6
lessons["t13-06"] = dict(number="13.6", nl="De zorgverzekering", en="Health insurance: basisverzekering and eigen risico",
  goals=["Know that a basic health insurance is required for everyone who lives or works here", "Understand premie, eigen risico and aanvullende verzekering", "Compare it with health insurance in the US"],
  sections=[
    vocab([V("de zorgverzekering", "the health insurance", "duh ZORKH-vur-zay-kuh-ring"), V("de zorgverzekeraar", "the health insurer", "duh ZORKH-vur-zay-kuh-raahr"), V("de basisverzekering", "the basic insurance", "duh BAAH-sis-vur-zay-kuh-ring"),
           V("de aanvullende verzekering", "the supplementary insurance", "duh AAHN-vuhl-lun-duh vur-zay-kuh-ring"), V("de premie", "the premium", "duh PRAY-mee"), V("het eigen risico", "the deductible", "ut EY-khun ree-ZEE-koh"),
           V("vergoeden", "to reimburse · to cover", "vur-KHOO-duh"), V("verplicht", "required", "vur-PLIKHT"), V("de zorgtoeslag", "the health care allowance", "duh ZORKH-too-slahkh"),
           V("de polis", "the policy", "duh POH-lis"), V("overstappen", "to switch", "OH-vur-stahp-puh"), V("de rekening", "the bill", "duh RAY-kuh-ning")]),
    info("Zo werkt het", "How it works", paragraphs=[
      "Everyone who lives or works in the Netherlands must have a basisverzekering. If you start working here, you have to take one out within 4 months. You choose the insurer yourself; insurers must accept everyone for the basic package, and everyone with the same policy pays the same premium, whatever their age or health.",
      "You pay a premie every month — also when you weren't sick. Low income? You can apply for zorgtoeslag (an allowance) from the Belastingdienst.",
      "Eigen risico (deductible): adults pay the first part of their care costs themselves. The government sets the amount every year: € 385 in 2026, € 400 from 2027.",
      "No eigen risico for: the huisarts and the huisartsenpost, midwife and maternity care, and some other care. Children under 18 are insured for free and pay no eigen risico.",
      "Aanvullende verzekering (supplementary): optional, for things the basic package doesn't cover, like the dentist for adults (13.7) or extra physiotherapy.",
      "Compared with the US: no network of 'in-network' plans through your employer — you buy your own policy, and you can switch insurer once a year (cancel before January 1, choose a new one before February 1)."],
      examples=[("Ik betaal elke maand premie.", "I pay a premium every month."), ("De huisarts valt niet onder het eigen risico.", "The GP doesn't count toward the deductible."), ("Wordt dit vergoed?", "Is this covered?")]),
    text("Een vraag aan Romy", "A question for Romy", [
      L("Romy, ik heb een rekening gekregen van het ziekenhuis. € 230! Maar ik heb toch een zorgverzekering?", "Romy, I got a bill from the hospital. €230! But I have health insurance, right?", "Taylor"),
      L("Dat is je eigen risico. Het eerste deel betaal je zelf.", "That's your deductible. You pay the first part yourself.", "Romy"),
      L("Ook voor de huisarts?", "For the GP too?", "Taylor"),
      L("Nee, de huisarts is gratis. Maar je bent bij de specialist geweest, en die valt er wel onder.", "No, the GP is free. But you went to the specialist, and that does count.", "Romy"),
      L("En als ik dit jaar nog een keer moet?", "And if I have to go again this year?", "Taylor"),
      L("Dan betaal je nog maximaal het bedrag dat over is van je eigen risico. Daarna vergoedt je verzekeraar alles uit het basispakket.", "Then you pay at most what's left of your deductible. After that your insurer covers everything in the basic package.", "Romy")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Een basisverzekering is verplicht.", True, "Basic insurance is required.", "Ja, voor iedereen die hier woont of werkt.", "Yes."),
      TF("Voor de huisarts betaal je eigen risico.", False, "You pay deductible for the GP.", "Nee, de huisarts valt er niet onder.", "No."),
      TF("Kinderen onder de 18 betalen geen eigen risico.", True, "Children under 18 pay no deductible.", "Ja.", "Yes."),
      TF("Een aanvullende verzekering is verplicht.", False, "Supplementary insurance is required.", "Nee, die is niet verplicht.", "No, optional."),
      TF("Taylor betaalt de rekening omdat het eigen risico nog niet op is.", True, "Taylor pays the bill because the deductible isn't used up yet.", "Ja, het eerste deel betaal je zelf.", "Yes."),
      TF("Het verplichte eigen risico is in 2027 € 400.", True, "The mandatory deductible is €400 in 2027.", "Ja, vanaf 2027 € 400 (2026: € 385).", "Yes.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("Het bedrag dat je elke maand betaalt:", ["de premie", "het eigen risico", "de polis"], 0, None, ("premie = monthly payment.", "premium.")),
      CH("Het deel van de zorgkosten dat je eerst zelf betaalt:", ["het eigen risico", "de premie", "de toeslag"], 0, None, ("eigen risico = deductible.", "deductible.")),
      CH("Extra verzekering voor bijvoorbeeld de tandarts:", ["aanvullende verzekering", "basisverzekering", "zorgtoeslag"], 0, None, ("aanvullend = extra.", "supplementary.")),
      CH("Geld van de Belastingdienst als je een laag inkomen hebt:", ["zorgtoeslag", "premie", "eigen risico"], 0, None, ("toeslag = allowance.", "allowance.")),
      CH("Je wilt een andere verzekeraar. Je wilt …", ["overstappen", "opzeggen en niets nemen", "vergoeden"], 0, None, ("overstappen = switch (12.3).", "switch."))]),
    order([(["wordt", "dit", "vergoed"], "Wordt dit vergoed?", "Is this covered?"),
           (["ik", "betaal", "elke", "maand", "premie"], "Ik betaal elke maand premie.", "I pay a premium every month.")]),
    review([
      CH("Ik ___ bij de specialist geweest. (13.5)", ["ben", "heb"], 0, None, ("zijn → ben geweest.", "ben geweest.")),
      CH("Je ___ geen aanvullende verzekering te nemen. (12.2: hoeven)", ["hoeft", "moet", "mag"], 0, None, ("hoeven + geen + te.", "hoeven.")),
      CH("€ 230 = … (3.10)", ["tweehonderddertig euro", "tweeëndertig euro", "twaalfhonderddertig euro"], 0, None, ("230.", "230.")),
      CH("Ik stap ___ naar een andere verzekeraar. (12.3)", ["over", "op", "aan"], 0, None, ("overstappen.", "over.")),
      CH("Je hebt een verwijzing nodig voor … (13.1)", ["de specialist", "de huisarts", "de apotheek"], 0, None, ("Specialist → verwijzing.", "Specialist."))]),
    say([("Ask if something is covered.", "Wordt dit vergoed?"), ("Say you have a supplementary insurance for the dentist.", "Ik heb een aanvullende verzekering voor de tandarts."), ("Say the GP is free.", "De huisarts is gratis.")]),
  ])

# ---------------------------------------------------------------- 13.7
lessons["t13-07"] = dict(number="13.7", nl="Naar de tandarts", en="The dentist: check-ups and costs",
  goals=["Make a dentist appointment and understand the check-up", "Know that for adults most dental care isn't in the basic insurance", "Describe tooth problems"],
  sections=[
    vocab([V("de tandarts", "the dentist", "duh TAHNT-ahrts"), V("de controle", "the check-up", "duh kon-TROH-luh"), V("de mondhygiënist", "the dental hygienist", "duh MONT-hee-khee-yay-nist"),
           V("de vulling", "the filling", "duh VUHL-ling"), V("het gaatje", "the cavity", "ut KHAAHT-yuh"), V("de kies · de kiezen", "the molar · molars", "duh KEES"),
           V("het tandvlees", "the gums", "ut TAHNT-vlays"), V("gevoelig", "sensitive", "khuh-VOO-lukh"), V("poetsen", "to brush", "POOT-suh"),
           V("de verdoving", "the anesthetic", "duh vur-DOH-ving"), V("de offerte", "the cost estimate · quote", "duh of-FER-tuh"), V("halfjaarlijks", "every six months", "hahlf-YAAHR-luks")]),
    info("Tandarts en verzekering", "Dentist and insurance", paragraphs=[
      "Children under 18: most dental care is covered by the basic insurance.",
      "Adults (18+): the basic insurance covers only a few things, such as dental surgery, X-rays and removable dentures. The regular check-up, cleaning and fillings are NOT in it. Many people take an aanvullende tandartsverzekering — what it pays differs per insurer.",
      "Bigger treatment? Ask for an offerte (cost estimate) first, and check with your insurer what they pay.",
      "Like the huisarts, you register with a dentist. Most people go for a check-up once or twice a year."],
      examples=[("Ik heb een gaatje in mijn kies.", "I have a cavity in my molar."), ("Mijn tandvlees bloedt als ik poets.", "My gums bleed when I brush."), ("Hoeveel kost een vulling?", "How much does a filling cost?")]),
    text("In de stoel", "In the chair", [
      L("Zo, doe uw mond maar wijd open. Heeft u ergens last van?", "Right, open your mouth wide. Is anything bothering you?", "tandarts"),
      L("Ja, linksonder. Die kies is gevoelig als ik iets kouds drink.", "Yes, bottom left. That molar is sensitive when I drink something cold.", "Taylor"),
      L("Ik zie het: een klein gaatje. Dat maak ik vandaag dicht met een vulling.", "I see it: a small cavity. I'll fill it today.", "tandarts"),
      L("Doet het pijn?", "Does it hurt?", "Taylor"),
      L("Nee, u krijgt een verdoving. En uw tandvlees bloedt een beetje. Poetst u twee keer per dag?", "No, you'll get an anesthetic. And your gums are bleeding a bit. Do you brush twice a day?", "tandarts"),
      L("Eh … meestal één keer.", "Uh … usually once.", "Taylor"),
      L("Twee keer is beter. Ik maak ook een afspraak bij de mondhygiënist voor u.", "Twice is better. I'll also make an appointment with the hygienist for you.", "tandarts")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft last van een kies rechtsboven.", False, "Taylor has trouble with an upper-right molar.", "Nee, linksonder.", "No, bottom left."),
      TF("Taylor krijgt vandaag een vulling.", True, "Taylor gets a filling today.", "Ja.", "Yes."),
      TF("De vulling doet pijn.", False, "The filling hurts.", "Nee, Taylor krijgt een verdoving.", "No, anesthetic."),
      TF("Taylor poetst twee keer per dag.", False, "Taylor brushes twice a day.", "Nee, meestal één keer.", "No, usually once."),
      TF("Voor volwassenen zit de controle in de basisverzekering.", False, "For adults the check-up is in the basic insurance.", "Nee, alleen met een aanvullende verzekering.", "No.")]),
    choice("Wat past?", "What fits?", [
      CH("Een gat in je tand heet een …", ["gaatje", "vulling", "kies"], 0, None, ("gaatje = cavity.", "cavity.")),
      CH("Wat dekt de basisverzekering voor een volwassene?", ["chirurgische hulp en röntgenfoto's", "de halfjaarlijkse controle", "elke vulling"], 0, None, ("Alleen een paar dingen.", "Only a few things.")),
      CH("Een grote behandeling: wat vraag je eerst?", ["een offerte", "een recept", "een verwijzing naar de apotheek"], 0, None, ("offerte = estimate.", "estimate.")),
      CH("Je tandvlees bloedt. De tandarts stuurt je naar de …", ["mondhygiënist", "huisartsenpost", "drogist"], 0, None, ("mondhygiënist.", "hygienist."))]),
    order([(["ik", "heb", "een", "gaatje", "in", "mijn", "kies"], "Ik heb een gaatje in mijn kies.", "I have a cavity in my molar."),
           (["hoeveel", "kost", "een", "vulling"], "Hoeveel kost een vulling?", "How much does a filling cost?")]),
    review([
      CH("Au, mijn ___! (5.14)", ["kies", "knie", "keel"], 0, None, ("kies = molar.", "molar.")),
      CH("Doe uw mond ___ open. (11.6)", ["maar", "geen", "al"], 0, None, ("maar = softener.", "softener.")),
      CH("Ik poets ___ per dag. (7.2)", ["twee keer", "twee uur", "twee dagen"], 0, None, ("keer = times.", "times.")),
      CH("Wordt dit ___? (13.6)", ["vergoed", "vergoeden", "vergoedt"], 0, None, ("worden + vergoed.", "vergoed.")),
      CH("Ik ben ___ de tandarts geweest. (13.5)", ["bij", "op", "aan"], 0, None, ("bij de tandarts.", "bij."))]),
    say([("Say you have a cavity.", "Ik heb een gaatje."), ("Say your molar is sensitive to cold.", "Mijn kies is gevoelig voor kou."), ("Ask how much a treatment costs.", "Hoeveel kost de behandeling?")]),
  ])

# ---------------------------------------------------------------- 13.8
lessons["t13-08"] = dict(number="13.8", nl="Omdat ik ziek ben", en="Giving reasons: omdat + verb at the end (vs. want)",
  goals=["Use omdat: the verb goes to the END of the clause", "Compare with want (5.13): normal word order", "Start a sentence with Omdat …, then verb–subject"],
  sections=[
    info("Want of omdat?", "Want or omdat?", tableNl=True, table=[
      ["", "zin 1", "voegwoord", "zin 2"], ["want", "Ik blijf thuis,", "want", "ik ben ziek."], ["omdat", "Ik blijf thuis,", "omdat", "ik ziek ben."],
      ["omdat eerst", "Omdat ik ziek ben,", "blijf ik thuis.", ""]], paragraphs=[
      "Both mean 'because'. After want (5.13) the word order stays normal: ik ben ziek.",
      "After omdat the verb jumps to the END: omdat ik ziek BEN. This is your first bijzin (subordinate clause) — you'll see the same rule with als (14.8) and dat (16.5).",
      "Two verbs? Both at the end: omdat ik naar de dokter moet gaan. Separable verbs (11.3) join up again at the end: omdat ik vroeg opsta (not 'sta … op').",
      "Start with Omdat …? Then the whole clause is place 1, and the main verb comes right after the comma (11.2): Omdat ik ziek ben, BLIJF ik thuis.",
      "Waarom? (why?) is answered with omdat or want.",
      "In the dialogue you'll see was, had and moest: the simple past of zijn, hebben and moeten (ik was ziek = I was sick). You'll learn the past tense properly in Thema 15."],
      examples=[("Ik kom niet, omdat ik koorts heb.", "I'm not coming because I have a fever."), ("Omdat het regent, neem ik de bus.", "Because it's raining, I'm taking the bus."), ("Ze is moe, omdat ze slecht heeft geslapen.", "She's tired because she slept badly.")]),
    text("Waarom?", "Why?", [
      L("Waarom ben je gisteren niet naar de les gekomen?", "Why didn't you come to class yesterday?", "docent"),
      L("Omdat ik ziek was. Ik had hoge koorts.", "Because I was sick. I had a high fever.", "Priya"),
      L("Gaat het nu beter?", "Is it better now?", "docent"),
      L("Ja, maar ik ben nog moe, omdat ik slecht heb geslapen.", "Yes, but I'm still tired because I slept badly.", "Priya"),
      L("En jij, Taylor? Je was ook weg.", "And you, Taylor? You were away too.", "docent"),
      L("Ik moest naar de tandarts, want ik had een gaatje.", "I had to go to the dentist, because I had a cavity.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Priya was ziek.", True, "Priya was sick.", "Ja, ze had hoge koorts.", "Yes."),
      TF("Priya is moe omdat ze lang heeft gewerkt.", False, "Priya is tired because she worked long.", "Nee, omdat ze slecht heeft geslapen.", "No, she slept badly."),
      TF("Taylor was bij de huisarts.", False, "Taylor was at the GP.", "Nee, bij de tandarts.", "No, the dentist.")]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik blijf thuis, omdat ik ziek ben.", "Ik blijf thuis, omdat ik ben ziek."], 0, None, ("omdat → werkwoord aan het eind.", "Verb at the end.")),
      CH(None, ["Ik blijf thuis, want ik ben ziek.", "Ik blijf thuis, want ik ziek ben."], 0, None, ("want → gewone volgorde.", "want: normal order.")),
      CH(None, ["Omdat het regent, ik neem de bus.", "Omdat het regent, neem ik de bus."], 1, None, ("Na de bijzin: eerst het werkwoord.", "Verb first after the clause.")),
      CH(None, ["…, omdat ik naar de dokter moet.", "…, omdat ik moet naar de dokter."], 0, None, ("moet aan het eind.", "moet at the end.")),
      CH(None, ["…, omdat ik om zes uur opsta.", "…, omdat ik sta om zes uur op."], 0, None, ("Scheidbaar werkwoord weer samen aan het eind.", "Separable verb rejoins at the end."))]),
    order([(["ik", "kom", "niet", "omdat", "ik", "koorts", "heb"], "Ik kom niet omdat ik koorts heb.", "I'm not coming because I have a fever."),
           (["omdat", "het", "regent", "neem", "ik", "de", "bus"], "Omdat het regent neem ik de bus.", "Because it's raining, I take the bus."),
           (["ze", "is", "moe", "omdat", "ze", "slecht", "heeft", "geslapen"], ["Ze is moe omdat ze slecht heeft geslapen.", "Ze is moe omdat ze slecht geslapen heeft."], "She's tired because she slept badly.")]),
    review([
      CH("Waarom ben je moe? — ___ ik slecht heb geslapen. (5.13 / 13.8)", ["Omdat", "Want"], 0, None, ("Werkwoord aan het eind → omdat.", "omdat.")),
      CH("Ik meld ___ ziek. (13.2)", ["me", "zich", "mij zelf"], 0, None, ("ik → me.", "ik → me.")),
      CH("Ik ___ naar de tandarts gegaan. (13.5)", ["ben", "heb"], 0, None, ("gaan → ben.", "ben.")),
      CH("Morgen ___ ik naar school. (11.2)", ["ga", "ik ga"], 0, None, ("Werkwoord op plaats 2.", "Verb second.")),
      CH("Hoe voel je ___? (13.2)", ["je", "zich", "jou"], 0, None, ("jij → je.", "je."))]),
    say([("Say you're staying home because you're sick (use omdat).", "Ik blijf thuis, omdat ik ziek ben."), ("Say: Because it's raining, I'm taking the bus.", "Omdat het regent, neem ik de bus."), ("Answer: Why are you tired?", "Omdat ik slecht heb geslapen.")]),
  ])

# ---------------------------------------------------------------- 13.9
lessons["t13-09"] = dict(number="13.9", nl="Ik meld me ziek", en="Calling in sick — and your privacy",
  goals=["Call in sick: zich ziek melden", "Know your rights: your employer may NOT ask what illness you have or what caused it (privacy law)", "Know that your employer keeps paying (part of) your salary for up to two years"],
  sections=[
    vocab([V("zich ziek melden", "to call in sick", "zikh ZEEK mel-duh"), V("zich beter melden", "to report back (well again)", "zikh BAY-tur mel-duh"), V("de leidinggevende", "the manager · supervisor", "duh LEY-ding-khuh-vun-duh"),
           V("de bedrijfsarts", "the company doctor", "duh buh-DREIFS-ahrts"), V("de privacy", "privacy", "duh pree-VAH-see"), V("de privacywet", "the privacy law (AVG/GDPR)", "duh pree-VAH-see-vet"),
           V("Dat wil ik liever niet zeggen.", "I'd rather not say.", "daht vil ik LEE-vur neet ZEKH-khuh"), V("verwachten", "to expect", "vur-VAHKH-tuh"), V("waarschijnlijk", "probably", "vaahr-SKHEIN-luk"),
           V("het loon", "the wage · salary", "ut LOHN"), V("doorbetalen", "to keep paying", "DOHR-buh-taah-luh"), V("beterschap!", "get well soon!", "BAY-tur-skhahp")]),
    info("Privacy: dit mag je baas NIET vragen", "Privacy: what your boss may NOT ask", tableNl=True, table=[
      ["mag WEL vragen", "mag NIET vragen"], ["Hoe lang denk je dat je ziek bent?", "Wat heb je? Welke ziekte?"],
      ["Welk werk moet iemand overnemen? Welke afspraken lopen er?", "Waardoor komt het? Wat is de oorzaak?"], ["Op welk adres en telefoonnummer ben je bereikbaar?", "Ben je bij de dokter geweest? Welke medicijnen neem je?"],
      ["Is het een ongeluk op het werk of in het verkeer?", "Heeft het met je werk te maken?"]], paragraphs=[
      "IMPORTANT: in the Netherlands your employer is NOT allowed to ask what illness you have or what caused it. Your health is private — that's the privacy law (de AVG, the European GDPR). The Autoriteit Persoonsgegevens (the Dutch privacy authority) explains this in its rules 'De zieke werknemer' and can fine employers who ask or write it down.",
      "Your employer MAY ask: how long you expect to be away, which work or appointments someone needs to take over, where you can be reached, and whether it was an accident (at work or in traffic).",
      "Does your manager ask anyway? You don't have to answer. You can say: Dat wil ik liever niet zeggen. You may tell them yourself if you want — that's your choice.",
      "Only the bedrijfsarts (company doctor) may ask about your illness. The bedrijfsarts tells your employer only what you can and can't do for work — not what you have.",
      "This is stricter than in many US jobs, where an employer can often ask for a doctor's note."],
      examples=[("Ik wil me ziek melden.", "I'd like to call in sick."), ("Dat wil ik liever niet zeggen.", "I'd rather not say."), ("Ik verwacht dat ik over drie dagen weer kom.", "I expect to be back in three days.")]),
    text("Aan de telefoon", "On the phone", [
      L("Goedemorgen, met Taylor. Ik bel om me ziek te melden.", "Good morning, it's Taylor. I'm calling in sick.", "Taylor"),
      L("O, vervelend. Sterkte! Hoe lang denk je dat je weg bent?", "Oh, that's a pity. Hang in there! How long do you think you'll be away?", "leidinggevende"),
      L("Waarschijnlijk twee of drie dagen.", "Probably two or three days.", "Taylor"),
      L("Oké. Kan iemand je presentatie van donderdag overnemen?", "Okay. Can someone take over your Thursday presentation?", "leidinggevende"),
      L("Ja, Jeroen weet er alles van. Ik stuur hem de slides.", "Yes, Jeroen knows all about it. I'll send him the slides.", "Taylor"),
      L("Prima. Beterschap!", "Great. Get well soon!", "leidinggevende")],
      "A good example: the manager asks only how long and who takes over the work — not what's wrong."),
    text("Een andere baas", "A different boss", [
      L("Wat heb je precies? Ben je bij de dokter geweest?", "What exactly do you have? Have you been to the doctor?", "baas"),
      L("Dat wil ik liever niet zeggen. Ik verwacht dat ik vrijdag weer kom.", "I'd rather not say. I expect to be back on Friday.", "Melle"),
      L("O, sorry. Dat mag ik ook niet vragen. Beterschap!", "Oh, sorry. I'm not allowed to ask that either. Get well soon!", "baas")],
      "This boss asks two things that aren't allowed. Melle answers politely and only gives what the employer may know."),
    info("Loon bij ziekte", "Pay when you're sick", paragraphs=[
      "When you're an employee and get sick, your employer keeps paying your salary (loondoorbetaling) for up to 2 years (104 weeks) — with a permanent or a temporary contract (a temporary contract stops paying when it ends).",
      "By law you get at least 70% of your wage. In the first year it may not be lower than the minimum wage. Many cao's (collective labor agreements) give 100% in the first year — check your contract or cao.",
      "In the second year it's still at least 70%, but the employer no longer has to top it up to the minimum wage. If your household income drops too low, you can ask UWV for a supplement.",
      "Some contracts have 1 or 2 wachtdagen (waiting days): no pay for the first day or two.",
      "During those two years you and your employer work together on getting back to work (re-integratie), with help from the bedrijfsarts. Compare: the US has no federal law for paid sick leave — it depends on the state and the employer."],
      examples=[("Mijn werkgever betaalt mijn loon door.", "My employer keeps paying my salary."), ("Ik krijg minstens zeventig procent.", "I get at least seventy percent.")]),
    text("Een bericht aan school", "A message to school", [
      L("Beste meneer De Groot,", "Dear Mr. De Groot,"), L("Mijn dochter Lisa (groep 5) is vandaag ziek. Ze komt waarschijnlijk morgen weer naar school.", "My daughter Lisa (grade 3, 'groep 5') is sick today. She'll probably be back at school tomorrow."),
      L("Met vriendelijke groet,", "Kind regards,"), L("Nadia Bakker", "Nadia Bakker")],
      "Groep 5 in a Dutch primary school is about 8 years old — more about school in Thema 16."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor belt de leidinggevende.", True, "Taylor calls the manager.", "Ja, Taylor belt om zich ziek te melden.", "Yes."),
      TF("De leidinggevende van Taylor vraagt wat Taylor heeft.", False, "Taylor's manager asks what Taylor has.", "Nee, en dat mag ook niet (privacywet).", "No — and that's not allowed."),
      TF("Je werkgever mag vragen hoe lang je ziek bent.", True, "Your employer may ask how long you'll be sick.", "Ja, de verwachte duur mag hij vragen.", "Yes, the expected duration."),
      TF("Je werkgever mag vragen wat de oorzaak van je ziekte is.", False, "Your employer may ask what caused your illness.", "Nee! Ziekte en oorzaak zijn privé.", "No! Illness and cause are private."),
      TF("De baas van Melle mag vragen of Melle bij de dokter is geweest.", False, "Melle's boss may ask if Melle saw a doctor.", "Nee, dat mag niet.", "No, that's not allowed."),
      TF("Je werkgever betaalt maximaal twee jaar je loon door.", True, "Your employer keeps paying your wage for up to two years.", "Ja, minstens 70%.", "Yes, at least 70%."),
      TF("In het eerste ziektejaar krijg je minder dan het minimumloon.", False, "In the first year of sickness you get less than the minimum wage.", "Nee, in het eerste jaar minstens het minimumloon.", "No — at least minimum wage in year 1.")]),
    choice("Mag dat?", "Is that allowed?", [
      CH("Je baas vraagt: 'Wat heb je?'", ["Mag niet", "Mag wel"], 0, None, ("De ziekte is privé.", "Your illness is private.")),
      CH("Je baas vraagt: 'Hoe lang denk je dat je weg bent?'", ["Mag wel", "Mag niet"], 0, None, ("De verwachte duur mag hij vragen.", "Expected duration is allowed.")),
      CH("Je baas vraagt: 'Komt het door de stress op je werk?'", ["Mag niet", "Mag wel"], 0, None, ("Naar de oorzaak vragen mag niet.", "Asking the cause isn't allowed.")),
      CH("Je baas vraagt: 'Wie kan jouw afspraken overnemen?'", ["Mag wel", "Mag niet"], 0, None, ("Over het werk mag hij vragen.", "Work arrangements are fine.")),
      CH("Je baas vraagt: 'Welke medicijnen gebruik je?'", ["Mag niet", "Mag wel"], 0, None, ("Medische vragen mogen niet.", "Medical questions aren't allowed.")),
      CH("Wie mag wel vragen wat je hebt?", ["de bedrijfsarts", "je leidinggevende", "je collega's"], 0, None, ("Alleen de bedrijfsarts.", "Only the company doctor.")),
      CH("Je baas vraagt toch naar je ziekte. Wat kun je zeggen?", ["Dat wil ik liever niet zeggen.", "Gefeliciteerd!", "Ik meld me beter."], 0, None, ("Je hoeft niet te antwoorden.", "You don't have to answer."))]),
    choice("Loon bij ziekte", "Pay when you're sick", [
      CH("Hoe lang betaalt je werkgever maximaal je loon door?", ["2 jaar", "6 weken", "10 dagen"], 0, None, ("Maximaal 2 jaar (104 weken).", "Up to 2 years.")),
      CH("Hoeveel krijg je minstens?", ["70% van je loon", "50% van je loon", "niets"], 0, None, ("Minstens 70%.", "At least 70%.")),
      CH("Waar staat of je meer krijgt (bijvoorbeeld 100%)?", ["in je contract of cao", "in de bijsluiter", "op de afvalkalender"], 0, None, ("Contract of cao.", "Contract or cao.")),
      CH("Wat zijn wachtdagen?", ["dagen zonder loon aan het begin", "vrije dagen", "dagen bij de huisarts"], 0, None, ("De eerste 1–2 dagen geen loon (als het in je contract staat).", "Unpaid first days."))]),
    review([
      CH("Ik bel, omdat ik ziek ___. (13.8)", ["ben", "is"], 0, None, ("Werkwoord aan het eind: ben.", "ben at the end.")),
      CH("Ben je bij de dokter ___? (13.5)", ["geweest", "gewest", "zijn"], 0, None, ("zijn → geweest.", "geweest.")),
      CH("Met vriendelijke groet = … (11.10)", ["Kind regards", "See you soon", "Love"], 0, None, ("Formele afsluiting.", "Formal closing.")),
      CH("Ik meld ___ ziek. (13.2)", ["me", "zich", "mij zelf"], 0, None, ("ik → me.", "me.")),
      CH("Je ___ niet te antwoorden. (12.2: hoeven)", ["hoeft", "moet", "mag"], 0, None, ("hoeven + niet + te.", "hoeven."))]),
    say([("Call in sick.", "Goedemorgen, met … Ik wil me ziek melden."), ("Say you'll probably be back in two days.", "Ik ben waarschijnlijk over twee dagen weer terug."),
         ("Your boss asks what you have. Answer politely that you'd rather not say.", "Dat wil ik liever niet zeggen."), ("Wish a colleague a quick recovery.", "Beterschap!")]),
  ])

# ---------------------------------------------------------------- 13.10
lessons["t13-10"] = dict(number="13.10", nl="Waar doet het pijn?", en="The body and symptoms — more words",
  goals=["Name more body parts and symptoms", "Describe pain: waar, hoe lang, hoe erg", "Use pijn doen, last hebben van, -pijn words"],
  sections=[
    vocab([V("de schouder", "the shoulder", "duh SKHOW-dur"), V("de pols", "the wrist", "duh POLS"), V("de enkel", "the ankle", "duh EN-kul"), V("de borst", "the chest", "duh BORST"),
           V("de huid", "the skin", "duh HOWT"), V("hoesten", "to cough", "HOOS-tuh"), V("niezen", "to sneeze", "NEE-zuh"), V("misselijk", "nauseous", "MIS-suh-luk"),
           V("duizelig", "dizzy", "DOW-zuh-lukh"), V("de uitslag", "the rash", "duh OWT-slahkh"), V("verstuikt", "sprained", "vur-STOWKT"), V("jeuken", "to itch", "YEU-kuh")]),
    info("Pijn beschrijven", "Describing pain", paragraphs=[
      "Three ways to say it hurts: Mijn enkel doet pijn. · Ik heb pijn in mijn enkel. · Ik heb last van mijn enkel (5.9).",
      "Compounds with -pijn: hoofdpijn, keelpijn, buikpijn, rugpijn, kiespijn, oorpijn (all de-words; you say Ik heb hoofdpijn — no een!).",
      "The doctor wants to know: Waar? (where) · Sinds wanneer? (since when) · Hoe erg, van 1 tot 10? (how bad) · Wordt het erger of beter?",
      "Adjectives for how you feel (12.12 -ig/-lijk!): misselijk, duizelig, moe, benauwd (short of breath)."],
      examples=[("Ik heb sinds gisteren pijn in mijn borst.", "I've had chest pain since yesterday."), ("Mijn huid jeukt.", "My skin itches."), ("Ik ben gevallen en mijn pols is dik.", "I fell and my wrist is swollen.")]),
    text("Drie patiënten", "Three patients", [
      L("Ik ben gisteren gevallen met de fiets. Mijn pols is dik en blauw en ik kan hem niet goed bewegen.", "I fell off my bike yesterday. My wrist is swollen and blue and I can't move it well.", "patiënt 1"),
      L("Ik hoest al twee weken en 's nachts ben ik soms benauwd.", "I've been coughing for two weeks and at night I'm sometimes short of breath.", "patiënt 2"),
      L("Ik heb rode uitslag op mijn armen. Het jeukt heel erg, vooral 's avonds.", "I have a red rash on my arms. It itches a lot, especially in the evening.", "patiënt 3")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Patiënt 1 heeft een probleem met de pols.", True, "Patient 1 has a wrist problem.", "Ja, dik en blauw.", "Yes."),
      TF("Patiënt 2 hoest sinds gisteren.", False, "Patient 2 has been coughing since yesterday.", "Nee, al twee weken.", "No, two weeks."),
      TF("Patiënt 3 heeft uitslag op de benen.", False, "Patient 3 has a rash on the legs.", "Nee, op de armen.", "No, the arms."),
      TF("De uitslag jeukt vooral 's ochtends.", False, "The rash itches mostly in the morning.", "Nee, vooral 's avonds.", "No, in the evening.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("Je wilt overgeven. Je bent …", ["misselijk", "duizelig", "benauwd"], 0, "You feel like throwing up.", ("misselijk = nauseous.", "nauseous.")),
      CH("Alles draait. Je bent …", ["duizelig", "misselijk", "moe"], 0, None, ("duizelig = dizzy.", "dizzy.")),
      CH("Je voet is verkeerd neergekomen. Je enkel is …", ["verstuikt", "verkouden", "gevoelig"], 0, None, ("verstuikt = sprained.", "sprained.")),
      CH("Ik heb ___ hoofdpijn.", ["(niets)", "een", "de"], 0, None, ("Ik heb hoofdpijn — zonder een (8.7).", "No article.")),
      CH("Mijn knie ___ pijn.", ["doet", "heeft", "is"], 0, None, ("pijn doen.", "doet pijn."))]),
    match("Wat hoort bij elkaar?", "What goes together?", [["de schouder", "the shoulder"], ["de pols", "the wrist"], ["de enkel", "the ankle"], ["de borst", "the chest"], ["de huid", "the skin"], ["hoesten", "to cough"]]),
    review([
      CH("Mijn ___ doet pijn. (5.1: between hand and shoulder)", ["arm", "been", "nek"], 0, None, ("arm.", "arm.")),
      CH("Ik ben gevallen = I … (13.5)", ["fell", "will fall", "am falling"], 0, None, ("perfectum.", "past.")),
      CH("Ik heb ___ twee weken last van mijn rug. (11.1)", ["al", "sinds", "geleden"], 0, None, ("al + periode.", "al.")),
      CH("de schouder → twee … (12.10)", ["schouders", "schouderen", "schouder's"], 0, None, ("-er → -s.", "-s.")),
      CH("Ik voel ___ duizelig. (13.2)", ["me", "mij zelf", "zich"], 0, None, ("ik → me.", "me."))]),
    say([("Say your wrist hurts.", "Mijn pols doet pijn."), ("Say you've been coughing for a week.", "Ik hoest al een week."), ("Say you feel nauseous and dizzy.", "Ik ben misselijk en duizelig.")]),
  ])

# ---------------------------------------------------------------- 13.11
lessons["t13-11"] = dict(number="13.11", nl="Gezonder leven", en="Healthy living — and comparing: gezond, gezonder, het gezondst",
  goals=["Talk about sleep, food, exercise and stress", "Compare: -er (more) and -st (most)", "Know a few irregular ones: goed–beter–best, veel–meer–meest"],
  sections=[
    vocab([V("gezond", "healthy", "khuh-ZONT"), V("ongezond", "unhealthy", "ON-khuh-zont"), V("bewegen", "to move · exercise", "buh-VAY-khuh"), V("de groente", "the vegetables", "duh KHROON-tuh"),
           V("de suiker", "the sugar", "duh SOW-kur"), V("de stress", "the stress", "duh STRES"), V("ontspannen", "to relax", "ont-SPAHN-nuh"), V("stoppen met roken", "to quit smoking", "STOP-puh met ROH-kuh"),
           V("de stappen", "the steps", "duh STAHP-puh"), V("vaker", "more often", "VAAH-kur"), V("minder", "less", "MIN-dur"), V("meer", "more", "MAYR")]),
    info("Vergelijken", "Comparing", tableNl=True, table=[
      ["", "+er (meer)", "het … +st (meest)"], ["gezond", "gezonder", "het gezondst"], ["snel", "sneller", "het snelst"], ["lang", "langer", "het langst"],
      ["duur (r!)", "duurder", "het duurst"], ["goed", "beter", "het best"], ["veel", "meer", "het meest"], ["weinig", "minder", "het minst"]], paragraphs=[
      "Comparative: add -er. Fietsen is gezonder dan autorijden (than = dan).",
      "Superlative: het + -st. Water is het gezondst.",
      "Spelling (12.10 rules): snel → sneller (short vowel: double l), laat → later (open syllable: one a).",
      "Words ending in -r get -der: duur → duurder, ver → verder.",
      "Irregular: goed → beter → best; veel → meer → meest; weinig → minder → minst."],
      examples=[("Ik wil gezonder eten.", "I want to eat healthier."), ("Fietsen is beter dan de auto.", "Cycling is better than the car."), ("Slapen is het belangrijkst.", "Sleeping is the most important.")]),
    text("Goede voornemens", "Good resolutions", [
      L("Wat zijn jouw goede voornemens voor het nieuwe jaar?", "What are your New Year's resolutions?", "Romy"),
      L("Ik wil meer bewegen. Ik zit te veel achter de computer.", "I want to exercise more. I sit behind the computer too much.", "Taylor"),
      L("Ga vaker fietsen! Dat is gezonder en sneller dan de bus.", "Cycle more often! That's healthier and faster than the bus.", "Romy"),
      L("Klopt. En ik wil minder suiker eten en eerder naar bed.", "True. And I want to eat less sugar and go to bed earlier.", "Taylor"),
      L("Slapen is het belangrijkst, zegt mijn huisarts altijd.", "Sleep is the most important thing, my GP always says.", "Romy"),
      L("En jij? Wat is jouw voornemen?", "And you? What's your resolution?", "Taylor"),
      L("Ik stop met roken. Voor de derde keer, haha.", "I'm quitting smoking. For the third time, haha.", "Romy")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor wil meer bewegen.", True, "Taylor wants to exercise more.", "Ja.", "Yes."),
      TF("Romy zegt: de bus is sneller dan de fiets.", False, "Romy says the bus is faster than the bike.", "Nee, fietsen is sneller.", "No, the bike."),
      TF("Taylor wil meer suiker eten.", False, "Taylor wants to eat more sugar.", "Nee, minder suiker.", "No, less."),
      TF("Romy stopt voor de eerste keer met roken.", False, "Romy quits smoking for the first time.", "Nee, voor de derde keer.", "No, the third time.")]),
    choice("Welke vorm past?", "Which form fits?", [
      CH("Fietsen is ___ dan autorijden. (gezond)", ["gezonder", "gezondst", "gezond"], 0, None, ("Vergelijken met dan → -er.", "-er + dan.")),
      CH("Wat is ___? (goed)", ["het best", "het goedst", "beter"], 0, None, ("goed → best.", "best.")),
      CH("Ik wil ___ bewegen. (veel)", ["meer", "veeler", "meest"], 0, None, ("veel → meer.", "meer.")),
      CH("Deze tandarts is ___ dan mijn oude. (duur)", ["duurder", "duurer", "duurst"], 0, None, ("-r → -der.", "-der.")),
      CH("Hij fietst het ___. (snel)", ["snelst", "snellst", "sneller"], 0, None, ("het snelst.", "snelst.")),
      CH("Ik eet ___ suiker dan vroeger. (weinig)", ["minder", "weiniger", "minst"], 0, None, ("weinig → minder.", "minder."))]),
    order([(["ik", "wil", "gezonder", "eten"], "Ik wil gezonder eten.", "I want to eat healthier."),
           (["fietsen", "is", "beter", "dan", "de", "auto"], "Fietsen is beter dan de auto.", "Cycling is better than the car.")]),
    review([
      CH("Ik zit te veel ___ de computer. (12.8)", ["achter", "onder", "tussen"], 0, None, ("achter de computer.", "achter.")),
      CH("Ik ga ___ fietsen. (11.7)", ["vaker", "vaak er", "meest"], 0, None, ("vaker = more often.", "more often.")),
      CH("Ik wil ___ bed.", ["eerder naar", "vroeg in", "laat op"], 0, None, ("eerder naar bed.", "earlier to bed.")),
      CH("Ik stop met roken, ___ het ongezond is. (13.8)", ["omdat", "want"], 0, None, ("Werkwoord aan het eind → omdat.", "omdat.")),
      CH("Gezellig, gezond, gezondheid: -heid maakt een … (12.12)", ["zelfstandig naamwoord", "werkwoord"], 0, None, ("-heid = noun.", "noun."))]),
    say([("Say you want to exercise more.", "Ik wil meer bewegen."), ("Say cycling is healthier than the bus.", "Fietsen is gezonder dan de bus."), ("Name your New Year's resolution.", "Mijn voornemen is …")]),
  ])

# ---------------------------------------------------------------- 13.12
lessons["t13-12"] = dict(number="13.12", nl="HUISarts en ZIEkenhuis", en="Stress in compound words",
  uitspraak="klinkers",
  goals=["Find the stress in compound words: usually the FIRST part", "Know the exceptions with be-, ge-, ver-, ont- inside a word", "Read long health words without getting lost"],
  sections=[
    info("Klemtoon in samenstellingen", "Stress in compounds", tableNl=True, table=[
      ["woord", "delen", "klemtoon"], ["huisarts", "huis + arts", "HUISarts"], ["ziekenhuis", "zieken + huis", "ZIEkenhuis"], ["tandarts", "tand + arts", "TANDarts"],
      ["zorgverzekering", "zorg + verzekering", "ZORGverzekering"], ["huisartsenpost", "huisartsen + post", "HUISartsenpost"], ["bijsluiter", "bij + sluiter", "BIJsluiter"]], paragraphs=[
      "Dutch glues words together: huis + arts = huisarts. The stress goes on the FIRST part (you saw this in 11.8: SPORTschool).",
      "Inside the parts the normal rules stay: be-, ge-, ver-, ont- are never stressed (11.8) — verZEKering, but as a compound: ZORGverzekering.",
      "Long words get easier when you find the parts first: zorg|verzekeraar, spoed|eisende hulp, inschrijf|formulier.",
      "Some exceptions put the stress at the end, often in place names or fixed words: burgeMEESter, AmsterDAM. Just learn those when you meet them."]),
    repeat([("huisarts", "GP"), ("ziekenhuis", "hospital"), ("tandarts", "dentist"), ("zorgverzekering", "health insurance"), ("huisartsenpost", "out-of-hours GP"),
            ("bijsluiter", "leaflet"), ("keelpijn", "sore throat"), ("inschrijfformulier", "registration form")]),
    choice("Waar is de klemtoon?", "Where's the stress?", [
      CH("ziekenhuis", ["ZIEkenhuis", "zieKENhuis", "ziekenHUIS"], 0, None, ("Eerste deel: ZIEken.", "First part.")),
      CH("tandarts", ["TANDarts", "tandARTS"], 0, None, ("TAND + arts.", "First part.")),
      CH("verzekering", ["VERzekering", "verZEkering", "verzeKEring"], 1, None, ("ver- krijgt geen klemtoon.", "ver- is unstressed.")),
      CH("zorgverzekering", ["ZORGverzekering", "zorgverZEkering"], 0, None, ("Samenstelling: eerste deel.", "Compound: first part.")),
      CH("apotheek", ["aPOtheek", "apoTHEEK", "Apotheek"], 1, None, ("Uitzondering: apoTHEEK (geen samenstelling).", "Not a compound; stress at the end.")),
      CH("keelpijn", ["KEELpijn", "keelPIJN"], 0, None, ("KEEL + pijn.", "First part."))]),
    choice("Wat zijn de delen?", "What are the parts?", [
      CH("spoedeisende hulp", ["spoed + eisende hulp", "spoede + isende hulp"], 0, "emergency care (urgent + requiring + help)", ("spoed = urgency.", "spoed.")),
      CH("inschrijfformulier", ["inschrijf + formulier", "in + schrijfform + ulier"], 0, None, ("inschrijven + formulier.", "register + form.")),
      CH("tandvlees", ["tand + vlees", "tandv + lees"], 0, "gums (tooth + flesh)", ("tand + vlees.", "tooth + flesh.")),
      CH("leidinggevende", ["leiding + gevende", "leid + inggevende"], 0, "manager (leadership + giving)", ("leiding + gevende.", "leiding."))]),
    listen("Wat hoor je?", "What do you hear?", [
      ("huisartsenpost", ["huisartsenpost", "huisartspraktijk", "huisarts"], 0), ("zorgverzekeraar", ["zorgverzekering", "zorgverzekeraar", "zorgtoeslag"], 1),
      ("bijsluiter", ["bijsluiter", "bijwerking", "bijbaan"], 0), ("ziekenhuis", ["ziekenhuis", "ziek melden", "zieke huis"], 0)]),
    say([("Say: I'm going to the hospital.", "Ik ga naar het ziekenhuis."), ("Say: I'm calling the out-of-hours GP.", "Ik bel de huisartsenpost."), ("Say: I have a supplementary health insurance.", "Ik heb een aanvullende zorgverzekering.")]),
  ])

# ---------------------------------------------------------------- 13.13
lessons["t13-13"] = dict(number="13.13", nl="Luisteren: bij de dokter", en="Listening: a visit to the doctor",
  goals=["Follow a conversation with the doctor", "Catch the advice: what to do, how long, when to come back", "Review all of Thema 13"],
  sections=[
    vocab([V("het advies", "the advice", "ut aht-VEES"), V("terugkomen", "to come back", "tuh-RUHKH-koh-muh"), V("de pijnstiller", "the painkiller", "duh PEIN-stil-lur"),
           V("rust nemen", "to rest", "RUHST nay-muh"), V("ijs", "ice", "EIS"), V("omhoog leggen", "to put up (raise)", "om-HOHKH lekh-khuh"), V("de röntgenfoto", "the X-ray", "duh RUNT-khun-foh-toh"),
           V("gebroken", "broken", "khuh-BROH-kuh"), V("erger worden", "to get worse", "ER-khur vor-duh")]),
    text("In de spreekkamer", "In the consulting room", [
      L("Goedemorgen. Gaat u zitten. Wat kan ik voor u doen?", "Good morning. Please sit down. What can I do for you?", "dokter Visser"),
      L("Ik ben zaterdag verkeerd neergekomen bij het hardlopen. Mijn enkel is dik en het doet pijn als ik loop.", "I landed wrong while running on Saturday. My ankle is swollen and it hurts when I walk.", "Taylor"),
      L("Mag ik even kijken? … Kunt u uw voet zo bewegen?", "May I have a look? … Can you move your foot like this?", "dokter Visser"),
      L("Ja, maar het doet wel pijn.", "Yes, but it does hurt.", "Taylor"),
      L("Ik denk niet dat hij gebroken is. U heeft hem verstuikt. Een röntgenfoto is niet nodig.", "I don't think it's broken. You've sprained it. An X-ray isn't necessary.", "dokter Visser"),
      L("Wat moet ik doen?", "What should I do?", "Taylor"),
      L("Een paar dagen rustig aan doen en uw voet omhoog leggen. Twee weken niet hardlopen.", "Take it easy for a few days and put your foot up. No running for two weeks.", "dokter Visser"),
      L("En als het niet beter wordt?", "And if it doesn't get better?", "Taylor"),
      L("Wordt het erger, of loopt u over een week nog steeds slecht? Dan komt u terug.", "If it gets worse, or you're still walking badly in a week, come back.", "dokter Visser")],
      "A made-up conversation for practice — not medical advice."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor is gevallen met de fiets.", False, "Taylor fell off the bike.", "Nee, bij het hardlopen.", "No, while running."),
      TF("De enkel is gebroken.", False, "The ankle is broken.", "Nee, verstuikt.", "No, sprained."),
      TF("Taylor krijgt een röntgenfoto.", False, "Taylor gets an X-ray.", "Nee, die is niet nodig.", "No."),
      TF("Taylor mag twee weken niet hardlopen.", True, "Taylor may not run for two weeks.", "Ja.", "Yes."),
      TF("Als het na een week niet beter is, komt Taylor terug.", True, "If it's not better after a week, Taylor comes back.", "Ja.", "Yes.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("Mijn enkel is dik.", ["Mijn enkel is dik.", "Mijn enkel is dun.", "Mijn knie is dik."], 0),
      ("Ik denk niet dat hij gebroken is.", ["Ik denk niet dat hij gebroken is.", "Ik denk dat hij gebroken is.", "Ik weet dat hij gebroken is."], 0),
      ("Twee weken niet hardlopen.", ["Twee weken niet hardlopen.", "Twee weken wel hardlopen.", "Twee dagen niet lopen."], 0),
      ("Dan komt u terug.", ["Dan komt u terug.", "Dan belt u ons.", "Dan gaat u naar huis."], 0)]),
    review([
      CH("Je hebt een verwijzing nodig voor … (13.1)", ["de specialist", "de huisarts"], 0, None, ("Specialist → verwijzing.", "Specialist.")),
      CH("Zondagavond, je kind heeft hoge koorts. Je belt … (13.3)", ["de huisartsenpost", "112", "de tandarts"], 0, None, ("Avond/weekend → huisartsenpost.", "Out-of-hours GP.")),
      CH("Het verplichte eigen risico in 2027 is … (13.6)", ["€ 400", "€ 40", "€ 4.000"], 0, None, ("€ 400 (2026: € 385).", "€400.")),
      CH("Ik ben thuis ___. (13.5)", ["gebleven", "geblijft", "blijven"], 0, None, ("blijven → gebleven.", "gebleven.")),
      CH("Ik kom niet, omdat ik ziek ___. (13.8)", ["ben", "is"], 0, None, ("ik ben, aan het eind.", "ben at the end.")),
      CH("Hij voelt ___ beter. (13.2)", ["zich", "hem", "zijn"], 0, None, ("hij → zich.", "zich.")),
      CH("Fietsen is ___ dan de auto. (13.11)", ["gezonder", "gezondst", "meer gezond"], 0, None, ("-er + dan.", "-er."))], title="Herhaling Thema 13", en="Review of Theme 13"),
    say([("Tell the doctor what happened to your ankle.", "Ik ben verkeerd neergekomen en mijn enkel is dik."), ("Ask what you should do.", "Wat moet ik doen?"), ("Ask when you should come back.", "Wanneer moet ik terugkomen?")]),
  ])

# 13.9: the privacy rules come first, before the word list (Karst: make it very obvious)
sec = lessons["t13-09"]["sections"]; sec[0], sec[1] = sec[1], sec[0]

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
