"""A2 · Thema 17 "Op pad in Nederland" — lessons t17-01 … t17-13 (reference generator; edit the JSON directly afterwards).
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

# ---------------------------------------------------------------- 17.1
lessons["t17-01"] = dict(number="17.1", nl="Inchecken en uitchecken", en="Public transport: checking in and out with OVpay",
  goals=["Check in and out on train, bus, tram and metro", "Know that OVpay replaces the OV-chipkaart (which stops at the end of 2027)", "Ask for help at the station"],
  sections=[
    vocab([V("het openbaar vervoer (ov)", "public transport", "ut OH-pun-baahr vur-VOHR (oh-VAY)"), V("inchecken · uitchecken", "to check in · to check out", "IN-chek-kuh · OWT-chek-kuh"), V("de paal", "the card reader (post)", "duh PAAHL"),
           V("de poortjes", "the gates", "duh POHRT-yus"), V("de bankpas", "the bank card", "duh BAHNK-pahs"), V("de OV-pas", "the OVpay transit card", "duh oh-VAY-pahs"),
           V("de reisplanner", "the journey planner", "duh REIS-plen-nur"), V("de vertraging", "the delay", "duh vur-TRAAH-khing"), V("de conducteur", "the conductor", "duh kon-duhk-TEUR"),
           V("de eerste · tweede klas", "first · second class", "duh AYR-stuh · TVAY-duh KLAHS"), V("het spoor", "the track · platform", "ut SPOHR"), V("overstappen", "to change (trains)", "OH-vur-stahp-puh")]),
    info("Zo reis je met het ov", "How to travel by public transport", paragraphs=[
      "In the Netherlands you check in when you get on (or enter the station) and check out when you get off — on the train, bus, tram and metro. Hold your card at the paal or the gates until you hear a beep and see a green light.",
      "OVpay: you can check in and out with your contactless bank card, credit card or phone, or with the new OV-pas. Use the SAME card or phone for checking in and out. The old OV-chipkaart is being replaced: it stops at the end of 2027.",
      "Forgot to check out? Then you may pay too much. You can often fix it afterwards in the app or online.",
      "Plan with a reisplanner (like 9292 or the NS app). Prices change — check the app before you travel. Remember the Op tijd! game on this site to practice announcements."],
      examples=[("Vergeet niet uit te checken!", "Don't forget to check out!"), ("Ik check in met mijn bankpas.", "I check in with my bank card."), ("Van welk spoor vertrekt de trein naar Zwolle?", "Which platform does the train to Zwolle leave from?")]),
    text("Op het station", "At the station", [
      L("Pardon, ik heb geen OV-chipkaart. Kan ik toch met de trein?", "Excuse me, I don't have an OV-chipkaart. Can I still take the train?", "Linda (moeder van Taylor)"),
      L("Ja hoor. Heeft u een bankpas of creditcard met het contactloze teken? Daarmee kunt u gewoon inchecken bij de poortjes.", "Sure. Do you have a bank card or credit card with the contactless symbol? You can just check in at the gates with it.", "NS-medewerker"),
      L("En mijn man? Kan hij met dezelfde pas?", "And my husband? Can he use the same card?", "Linda (moeder van Taylor)"),
      L("Nee, iedereen heeft een eigen pas of telefoon nodig. En check uit met dezelfde pas als u instapt!", "No, everyone needs their own card or phone. And check out with the same card you checked in with!", "NS-medewerker"),
      L("Dank u wel. Van welk spoor gaat de trein naar Groningen?", "Thank you. Which platform does the train to Groningen leave from?", "Linda (moeder van Taylor)"),
      L("Spoor 5. U moet overstappen in Zwolle.", "Platform 5. You have to change in Zwolle.", "NS-medewerker")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Linda heeft een OV-chipkaart.", False, "Linda has an OV-chipkaart.", "Nee, ze heeft er geen.", "No."),
      TF("Ze kan inchecken met haar creditcard.", True, "She can check in with her credit card.", "Ja, als die contactloos is.", "Yes, if contactless."),
      TF("Twee mensen kunnen met één pas reizen.", False, "Two people can travel on one card.", "Nee, iedereen een eigen pas.", "No, one each."),
      TF("Je checkt uit met een andere pas.", False, "You check out with a different card.", "Nee, met dezelfde pas.", "No, the same card."),
      TF("Ze moet overstappen in Zwolle.", True, "She has to change in Zwolle.", "Ja.", "Yes.")]),
    choice("Wat doe je?", "What do you do?", [
      CH("Je stapt in de tram.", ["inchecken", "uitchecken", "overstappen"], 0, None, ("Instappen → inchecken.", "Check in.")),
      CH("Je stapt uit de bus.", ["uitchecken", "inchecken", "niets"], 0, None, ("Uitstappen → uitchecken.", "Check out.")),
      CH("Je hebt met je telefoon ingecheckt. Uitchecken doe je met …", ["dezelfde telefoon", "je bankpas", "je OV-pas"], 0, None, ("Hetzelfde apparaat.", "Same device.")),
      CH("Wanneer stopt de OV-chipkaart?", ["eind 2027", "in 2040", "volgende week"], 0, None, ("Eind 2027.", "End of 2027.")),
      CH("De trein komt tien minuten later. Er is …", ["vertraging", "een spoor", "een poortje"], 0, None, ("vertraging = delay.", "delay."))]),
    review([
      CH("Ik check ___ met mijn bankpas. (11.3: inchecken)", ["in", "op", "uit"], 0, None, ("check … in.", "in.")),
      CH("Vergeet niet uit ___ checken. (14.11: te)", ["te", "om", "—"], 0, None, ("vergeten + te.", "te.")),
      CH("Spoor 5 = …", ["platform 5", "train 5", "car 5"], 0, None, ("spoor = platform.", "platform.")),
      CH("Ik ben vorige week naar Groningen ___. (13.5)", ["gegaan", "gegaand", "gaan"], 0, None, ("gaan → gegaan.", "gegaan.")),
      CH("Een bank vraagt nooit je … (15.7)", ["pincode", "naam"], 0, None, ("pincode.", "PIN."))]),
    say([("Ask which platform the train to Utrecht leaves from.", "Van welk spoor vertrekt de trein naar Utrecht?"), ("Say you check in with your phone.", "Ik check in met mijn telefoon."), ("Remind someone to check out.", "Vergeet niet uit te checken!")]),
  ])

# ---------------------------------------------------------------- 17.2
lessons["t17-02"] = dict(number="17.2", nl="Veilig fietsen", en="Cycling: lights, phone and the bike path",
  goals=["Know the main rules: lights in the dark, no phone in your hand, use the bike path", "Use hand signals and talk about your bike", "Park your bike in the right place"],
  sections=[
    vocab([V("het fietspad", "the bike path", "ut FEETS-paht"), V("de fietsstrook", "the bike lane (on the road)", "duh FEETS-strohk"), V("het voorlicht · het achterlicht", "the front light · rear light", "ut VOHR-likht · ut AHKH-tur-likht"),
           V("de reflector", "the reflector", "duh ray-FLEK-tor"), V("de bel", "the bell", "duh BEL"), V("de rem", "the brake", "duh REM"),
           V("je hand uitsteken", "to signal (put your hand out)", "yuh HAHNT OWT-stay-kuh"), V("afslaan", "to turn (off)", "AHF-slaahn"), V("voorrang geven", "to give way · yield", "VOHR-rahng KHAY-vuh"),
           V("de fietsenstalling", "the bike parking", "duh FEET-suh-stahl-ling"), V("weggesleept", "towed away · removed", "VEKH-khuh-slaypt"), V("het slot", "the lock", "ut SLOT")]),
    info("De belangrijkste regels", "The main rules", paragraphs=[
      "Lights: in the dark, at dusk and in bad visibility you must have a white or yellow light in front and a red light at the back (fixed or loose lamps; no blinking). Your bike also needs reflectors at the back, on the pedals and on the wheels or tires.",
      "Phone: you may not hold a phone (or other mobile device) while cycling — calling with it in your hand or texting is not allowed and gives a high fine (well over € 100). Hands-free is allowed.",
      "Where there's a bike path with a round blue bike sign, you must use it. Put your hand out before you turn. The car-theory rules about priority (right goes first, unless signs say otherwise) apply to cyclists too — practice them on the theory page of this site.",
      "Park in a fietsenstalling or rack. Bikes parked in the wrong place near stations are often removed (weggesleept) — getting it back costs money.",
      "Tennessee comparison: in many US places you cycle on the road with cars; here you have your own paths almost everywhere."],
      examples=[("Doe je licht aan, het is donker!", "Turn your light on, it's dark!"), ("Ik steek mijn hand uit en sla linksaf.", "I put out my hand and turn left."), ("Mijn fiets is weggesleept.", "My bike has been towed.")]),
    text("Een rondje door Groningen", "A ride around Groningen", [
      L("Mam, hier is je huurfiets. De rem zit aan het stuur, niet in de trappers zoals bij jou thuis.", "Mom, here's your rental bike. The brake is on the handlebar, not in the pedals like at home.", "Taylor"),
      L("O, goed dat je het zegt! En waar moet ik fietsen?", "Oh, good thing you're telling me! And where do I ride?", "Linda"),
      L("Op het rode fietspad. Steek je hand uit als je afslaat.", "On the red bike path. Put your hand out when you turn.", "Taylor"),
      L("Mag ik even een foto maken tijdens het fietsen?", "Can I take a photo while cycling?", "Linda"),
      L("Nee! Je mag je telefoon niet vasthouden op de fiets. Stop eerst even aan de kant.", "No! You're not allowed to hold your phone on a bike. Stop at the side first.", "Taylor"),
      L("En vanavond in het donker?", "And tonight in the dark?", "Linda"),
      L("Dan doen we de lampjes aan. Wit voor, rood achter.", "Then we turn on the lights. White in front, red at the back.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De huurfiets heeft een rem aan het stuur.", True, "The rental bike has a handbrake.", "Ja.", "Yes."),
      TF("Linda mag op de fiets een foto maken.", False, "Linda may take a photo while cycling.", "Nee, telefoon vasthouden mag niet.", "No."),
      TF("Je steekt je hand uit als je afslaat.", True, "You put out your hand when turning.", "Ja.", "Yes."),
      TF("Het achterlicht is wit.", False, "The rear light is white.", "Nee, rood.", "No, red."),
      TF("Een knipperend achterlicht mag.", False, "A blinking rear light is allowed.", "Nee, fietslampen mogen niet knipperen.", "No.")]),
    choice("Mag het?", "Is it allowed?", [
      CH("Fietsen in het donker zonder licht.", ["Nee", "Ja"], 0, None, ("Licht is verplicht in het donker.", "Lights required.")),
      CH("Bellen met een oortje (handsfree).", ["Ja", "Nee"], 0, None, ("Handsfree mag.", "Hands-free is allowed.")),
      CH("Appen op de fiets met je telefoon in je hand.", ["Nee", "Ja"], 0, None, ("Vasthouden mag niet.", "Not allowed.")),
      CH("Op de weg fietsen als er een verplicht fietspad is.", ["Nee", "Ja"], 0, None, ("Verplicht fietspad gebruiken.", "Use the path.")),
      CH("Je fiets bij het station op de stoep zetten, niet in het rek.", ["Nee — hij kan worden weggesleept", "Ja, altijd"], 0, None, ("Gebruik de stalling.", "Use the parking."))]),
    review([
      CH("Je ___ je telefoon niet vasthouden. (11.5)", ["mag", "hoeft", "moet"], 0, None, ("mag niet = not allowed.", "mag.")),
      CH("Als het donker is, ___ je je licht aan. (14.8)", ["doe", "je doet"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Mijn fiets is ___. (14.4: stelen)", ["gestolen", "gesteeld"], 0, None, ("gestolen.", "stolen.")),
      CH("Fiets gestolen? Je doet aangifte … (15.10)", ["online op politie.nl", "bij 112"], 0, None, ("online.", "online.")),
      CH("een ___ lampje (rood) (16.8)", ["rood", "rode"], 0, None, ("een + het-woord → geen -e.", "no -e."))]),
    say([("Tell someone to turn on their light.", "Doe je licht aan!"), ("Say you're turning left.", "Ik sla linksaf."), ("Say you can't hold your phone on a bike.", "Je mag je telefoon niet vasthouden op de fiets.")]),
  ])

# ---------------------------------------------------------------- 17.3
lessons["t17-03"] = dict(number="17.3", nl="De kaart van Nederland", en="The map: provinces, cities and water",
  goals=["Name the 12 provinces and some capitals", "Use noord, oost, zuid, west and boven/onder on a map", "Talk about where a city is"],
  sections=[
    vocab([V("de provincie", "the province", "duh proh-VIN-see"), V("de hoofdstad", "the capital", "duh HOHFT-staht"), V("het noorden · oosten · zuiden · westen", "the north · east · south · west", "ut NOHR-duh · OHS-tuh · ZOW-duh · VES-tuh"),
           V("de kust", "the coast", "duh KUHST"), V("de Noordzee", "the North Sea", "duh nohrt-ZAY"), V("de rivier", "the river", "duh ree-VEER"),
           V("het meer", "the lake", "ut MAYR"), V("het eiland", "the island", "ut EI-lahnt"), V("de grens", "the border", "duh KHRENS"),
           V("de dijk", "the dike", "duh DEIK"), V("liggen", "to be located", "LIKH-khuh"), V("de regering", "the government", "duh ruh-KHAY-ring")]),
    info("Twaalf provincies", "Twelve provinces", tableNl=True, table=[
      ["noorden", "oosten", "westen", "zuiden"], ["Groningen (Groningen)", "Overijssel (Zwolle)", "Noord-Holland (Haarlem)", "Zeeland (Middelburg)"],
      ["Friesland (Leeuwarden)", "Gelderland (Arnhem)", "Zuid-Holland (Den Haag)", "Noord-Brabant ('s-Hertogenbosch)"], ["Drenthe (Assen)", "Flevoland (Lelystad)", "Utrecht (Utrecht)", "Limburg (Maastricht)"]], paragraphs=[
      "The Netherlands has 12 provinces; between brackets is the capital of each province. Friesland is officially called Fryslân (Frisian is a second official language there).",
      "Amsterdam is the capital of the country, but the government and parliament are in Den Haag (The Hague). Den Haag is also the capital of Zuid-Holland.",
      "Water everywhere: the North Sea on the west and north coast, the Wadden Islands in the north, big rivers like the Rijn and Maas, and lakes like the IJsselmeer. Large parts of the country lie below sea level, protected by dikes and dunes.",
      "Liggen for places (12.4): Groningen ligt in het noorden. Maastricht ligt in het zuiden, vlak bij de grens met België."],
      examples=[("Groningen ligt in het noorden.", "Groningen is in the north."), ("Utrecht ligt in het midden van het land.", "Utrecht is in the middle of the country."), ("De regering zit in Den Haag.", "The government is in The Hague.")]),
    text("Waar woon jij?", "Where do you live?", [
      L("Waar komen jullie vandaan in Amerika?", "Where are you from in America?", "Romy"),
      L("Uit Ohio, in het midden-westen. Het is bijna drie keer zo groot als Nederland!", "From Ohio, in the Midwest. It's almost three times the size of the Netherlands!", "Mike (vader van Taylor)"),
      L("En Taylor woont nu in Utrecht, in het midden. Morgen gaan jullie naar Groningen, toch?", "And Taylor now lives in Utrecht, in the middle. Tomorrow you're going to Groningen, right?", "Romy"),
      L("Ja, helemaal naar het noorden. En daarna naar Zeeland, aan de kust.", "Yes, all the way north. And after that to Zeeland, on the coast.", "Mike (vader van Taylor)"),
      L("Dan zien jullie veel water. Zeeland heeft eilanden en grote dijken.", "Then you'll see a lot of water. Zeeland has islands and big dikes.", "Romy")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Groningen ligt in het zuiden.", False, "Groningen is in the south.", "Nee, in het noorden.", "No, north."),
      TF("De hoofdstad van Limburg is Maastricht.", True, "Limburg's capital is Maastricht.", "Ja.", "Yes."),
      TF("De regering zit in Amsterdam.", False, "The government is in Amsterdam.", "Nee, in Den Haag.", "No, The Hague."),
      TF("Zeeland ligt aan de kust.", True, "Zeeland is on the coast.", "Ja.", "Yes."),
      TF("Nederland heeft tien provincies.", False, "The Netherlands has ten provinces.", "Nee, twaalf.", "No, twelve.")]),
    choice("Welke provincie of stad?", "Which province or city?", [
      CH("De hoofdstad van Friesland:", ["Leeuwarden", "Assen", "Zwolle"], 0, None, ("Leeuwarden.", "Leeuwarden.")),
      CH("Assen is de hoofdstad van …", ["Drenthe", "Groningen", "Overijssel"], 0, None, ("Drenthe.", "Drenthe.")),
      CH("Arnhem ligt in …", ["Gelderland", "Utrecht", "Limburg"], 0, None, ("Gelderland.", "Gelderland.")),
      CH("De hoofdstad van Nederland:", ["Amsterdam", "Den Haag", "Rotterdam"], 0, None, ("Amsterdam (regering in Den Haag).", "Amsterdam.")),
      CH("Een groot meer in Nederland:", ["het IJsselmeer", "de Noordzee", "de Maas"], 0, None, ("IJsselmeer.", "IJsselmeer.")),
      CH("De provincie met de hoofdstad Middelburg:", ["Zeeland", "Zuid-Holland", "Noord-Brabant"], 0, None, ("Zeeland.", "Zeeland."))]),
    review([
      CH("Groningen ___ in het noorden. (12.4)", ["ligt", "staat", "zit"], 0, None, ("Plaatsen liggen.", "ligt.")),
      CH("Maastricht ligt ___ de grens. (12.8: near)", ["bij", "op", "onder"], 0, None, ("bij = near.", "bij.")),
      CH("Ohio is ___ dan Nederland. (13.11: groot)", ["groter", "grootst"], 0, None, ("groter dan.", "groter.")),
      CH("Ik denk ___ Utrecht in het midden ligt. (16.5)", ["dat", "of"], 0, None, ("dat.", "dat.")),
      CH("Morgen ___ we naar Groningen. (11.2)", ["gaan", "we gaan"], 0, None, ("Werkwoord op plaats 2.", "Verb second."))]),
    say([("Say in which province you live.", "Ik woon in de provincie …"), ("Say where Groningen is.", "Groningen ligt in het noorden."), ("Name the capital of Utrecht province.", "De hoofdstad van Utrecht is Utrecht.")]),
  ])

# ---------------------------------------------------------------- 17.4
lessons["t17-04"] = dict(number="17.4", nl="Net zo groot als", en="Comparing: zo … als, meer/minder … dan, -er/-st (review)",
  goals=["Say two things are equal: (net) zo … als", "Use meer/minder + noun + dan", "Review -er/het -st (13.11) with places and travel"],
  sections=[
    info("Vergelijken", "Comparing", tableNl=True, table=[
      ["", "Nederlands", "Engels"], ["gelijk", "Utrecht is (net) zo mooi als Groningen.", "as beautiful as"], ["niet gelijk", "De bus is niet zo snel als de trein.", "not as fast as"],
      ["meer / minder", "Amsterdam heeft meer toeristen dan Assen.", "more … than"], ["-er … dan", "De trein is sneller dan de bus.", "faster than"], ["het -st", "Friesland is de grootste provincie.", "the biggest"]], paragraphs=[
      "Equal: (net) zo + adjective + als. Not equal: niet zo … als. Careful: English 'than' = dan, but 'as' = als. Many Dutch people mix these up too!",
      "With nouns: meer (more) / minder (less, fewer) + noun + dan: Groningen heeft minder inwoners dan Rotterdam.",
      "Review 13.11: -er (sneller), het -st (het snelst), goed–beter–best, veel–meer–meest. Before a noun the superlative gets -e: de mooiste stad, het grootste eiland.",
      "Also handy: twee keer zo groot als = twice as big as."],
      examples=[("Rotterdam is bijna net zo groot als Amsterdam.", "Rotterdam is almost as big as Amsterdam."), ("Met de fiets ben je er sneller dan met de auto.", "By bike you get there faster than by car."), ("Dit is de mooiste dag van de vakantie.", "This is the best day of the vacation.")]),
    text("Vergelijken op vakantie", "Comparing on vacation", [
      L("Wat vind je mooier, Groningen of Utrecht?", "Which do you think is nicer, Groningen or Utrecht?", "Taylor"),
      L("Moeilijk! Groningen is net zo gezellig als Utrecht, maar het is minder druk.", "Hard to say! Groningen is just as cozy as Utrecht, but it's less busy.", "Linda"),
      L("En Zeeland?", "And Zeeland?", "Taylor"),
      L("Daar was het strand het mooist. Maar het waaide harder dan in Ohio!", "The beach was the nicest there. But it was windier than in Ohio!", "Linda"),
      L("Ja, Nederland is niet zo warm als Amerika in de zomer.", "Yes, the Netherlands isn't as warm as America in summer.", "Taylor"),
      L("Maar de treinen zijn veel beter. En je hebt hier minder vaak een auto nodig.", "But the trains are much better. And here you need a car less often.", "Mike")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Linda vindt Groningen net zo gezellig als Utrecht.", True, "Linda finds Groningen as cozy as Utrecht.", "Ja.", "Yes."),
      TF("Groningen is drukker dan Utrecht.", False, "Groningen is busier than Utrecht.", "Nee, minder druk.", "No, less busy."),
      TF("In Zeeland was het strand het mooist.", True, "In Zeeland the beach was nicest.", "Ja.", "Yes."),
      TF("Mike vindt de treinen slechter dan in Amerika.", False, "Mike finds the trains worse than in America.", "Nee, veel beter.", "No, much better.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("De trein is sneller ___ de bus.", ["dan", "als", "of"], 0, None, ("-er + dan.", "than → dan.")),
      CH("Assen is niet zo groot ___ Groningen.", ["als", "dan", "of"], 0, None, ("zo … als.", "as → als.")),
      CH("Amsterdam heeft ___ toeristen dan Assen.", ["meer", "meest", "veeler"], 0, None, ("meer + zelfstandig naamwoord.", "meer.")),
      CH("Friesland is de ___ provincie. (groot)", ["grootste", "groter", "grootst"], 0, None, ("de + -ste voor een zelfstandig naamwoord.", "grootste.")),
      CH("Ik fiets ___ dan vroeger. (veel)", ["meer", "meest", "veel"], 0, None, ("veel → meer.", "meer.")),
      CH("Vandaag is het net zo koud ___ gisteren.", ["als", "dan"], 0, None, ("zo … als.", "als."))]),
    order([(["Utrecht", "is", "net", "zo", "mooi", "als", "Groningen"], "Utrecht is net zo mooi als Groningen.", "Utrecht is just as beautiful as Groningen."),
           (["de", "trein", "is", "sneller", "dan", "de", "bus"], "De trein is sneller dan de bus.", "The train is faster than the bus.")]),
    review([
      CH("goed → beter → … (13.11)", ["best", "goedst", "meest goed"], 0, None, ("best.", "best.")),
      CH("Het ___ harder dan in Ohio. (15.8: waaien)", ["waaide", "woei", "beide goed"], 2, None, ("Allebei goed: waaide en woei.", "Both are used.")),
      CH("het ___ eiland (groot, superlatief) (16.8)", ["grootste", "grootst"], 0, None, ("Voor een zelfstandig naamwoord: -e.", "-ste.")),
      CH("Wat vind je mooier, Groningen ___ Utrecht? (14.6: or)", ["of", "als", "dan"], 0, None, ("of = or.", "or.")),
      CH("Groningen ligt in het … (17.3)", ["noorden", "zuiden"], 0, None, ("noorden.", "north."))]),
    say([("Compare two cities with zo … als.", "… is net zo mooi als …"), ("Say the train is faster than the bus.", "De trein is sneller dan de bus."), ("Name the most beautiful place you've seen in the Netherlands.", "De mooiste plek was …")]),
  ])

# ---------------------------------------------------------------- 17.5
lessons["t17-05"] = dict(number="17.5", nl="Wat voor weer wordt het?", en="The weather: forecast, °C and the seasons",
  goals=["Understand a simple weather forecast", "Convert °C to °F roughly", "Know the KNMI weather warnings (code geel, oranje, rood)"],
  sections=[
    vocab([V("het weerbericht", "the weather forecast", "ut VAYR-buh-rikht"), V("de temperatuur", "the temperature", "duh tem-pay-rah-TUUR"), V("graden", "degrees", "KHRAAH-duh"),
           V("de regen · regenen", "the rain · to rain", "duh RAY-khuh · RAY-khuh-nuh"), V("de bui", "the shower (rain)", "duh BOW"), V("de wind · waaien", "the wind · to blow", "duh VINT · VAAH-yuh"),
           V("de zon · zonnig", "the sun · sunny", "duh ZON · ZON-nukh"), V("bewolkt", "cloudy", "buh-VOLKT"), V("vriezen · de vorst", "to freeze · frost", "VREE-zuh · duh VORST"),
           V("glad", "slippery (icy)", "KHLAHT"), V("de seizoenen", "the seasons", "duh sei-ZOO-nuh"), V("de waarschuwing", "the warning", "duh VAAHR-skhuu-ving")]),
    info("Het Nederlandse weer", "Dutch weather", paragraphs=[
      "Temperature is in Celsius. Quick trick to °F: double it and add 30 (exact: × 1.8 + 32). 10 °C ≈ 50 °F, 20 °C ≈ 68 °F, 0 °C = 32 °F (freezing).",
      "Seasons: lente (spring), zomer (summer), herfst (fall), winter. Dutch weather changes fast — a bui (shower) and sun on the same afternoon is normal. There's often wind, and that matters a lot on a bike!",
      "Weather words as verbs: het regent, het waait, het vriest, het sneeuwt, het onweert. Adjectives: zonnig, bewolkt, nat, droog, koud, warm, mistig, glad.",
      "The KNMI (the national weather service) gives warnings: code geel (be careful), code oranje (dangerous weather, be well prepared) and code rood (extremely dangerous, take action). With code oranje or rood, follow the news and travel advice."],
      examples=[("Morgen wordt het 18 graden en zonnig.", "Tomorrow it'll be 18 degrees (64 °F) and sunny."), ("Het regent en het waait hard.", "It's raining and very windy."), ("Pas op, het is glad!", "Watch out, it's slippery!")]),
    text("Het weerbericht", "The weather forecast", [
      L("Goedemorgen. Vandaag begint het bewolkt, met hier en daar een bui.", "Good morning. Today starts cloudy, with a shower here and there.", "weerman"),
      L("Vanmiddag breekt de zon door. De temperatuur loopt op tot 16 graden.", "This afternoon the sun breaks through. The temperature rises to 16 degrees.", "weerman"),
      L("Aan de kust waait het hard, windkracht 6.", "On the coast it's very windy, wind force 6.", "weerman"),
      L("Vannacht koelt het af tot 4 graden. Morgen wordt het droog en zonnig.", "Tonight it cools down to 4 degrees. Tomorrow will be dry and sunny.", "weerman"),
      L("Voor het weekend: wisselvallig, met kans op onweer op zondag.", "For the weekend: changeable, with a chance of thunderstorms on Sunday.", "weerman")],
      "A made-up forecast."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het begint vandaag zonnig.", False, "Today starts sunny.", "Nee, bewolkt met buien.", "No, cloudy."),
      TF("Het wordt vanmiddag 16 graden.", True, "It'll be 16 degrees this afternoon.", "Ja (ongeveer 61 °F).", "Yes."),
      TF("Aan de kust waait het hard.", True, "It's very windy on the coast.", "Ja, windkracht 6.", "Yes."),
      TF("Morgen regent het de hele dag.", False, "Tomorrow it rains all day.", "Nee, droog en zonnig.", "No, dry and sunny."),
      TF("Er is kans op onweer op zaterdag.", False, "There's a chance of thunder on Saturday.", "Nee, op zondag.", "No, Sunday.")]),
    choice("Wat past?", "What fits?", [
      CH("20 °C is ongeveer …", ["68 °F", "20 °F", "100 °F"], 0, None, ("20 × 2 + 30 = 70 (exact 68).", "About 68 °F.")),
      CH("Het is 0 °C en de weg is wit en glad. Het …", ["vriest", "regent warm", "is zonnig en heet"], 0, None, ("0 °C = vriezen.", "Freezing.")),
      CH("Er zijn veel wolken. Het is …", ["bewolkt", "zonnig", "droog"], 0, None, ("bewolkt = cloudy.", "cloudy.")),
      CH("Code oranje betekent:", ["gevaarlijk weer, wees goed voorbereid", "mooi weer", "geen probleem"], 0, None, ("Code oranje = gevaarlijk.", "Dangerous weather.")),
      CH("In welk seizoen vallen de bladeren?", ["de herfst", "de lente", "de zomer"], 0, None, ("herfst = fall.", "fall."))]),
    review([
      CH("Morgen ___ het 18 graden. (13.5: worden)", ["wordt", "is geworden", "werd"], 0, None, ("Toekomst: morgen wordt het …", "wordt.")),
      CH("Gisteren ___ het de hele dag. (15.5: regenen)", ["regende", "regente", "regenet"], 0, None, ("n → -de.", "regende.")),
      CH("Vandaag is het ___ dan gisteren. (13.11: koud)", ["kouder", "koudst"], 0, None, ("-er.", "kouder.")),
      CH("Als het regent, ___ ik de bus. (14.8)", ["neem", "ik neem"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Doe je licht aan, het is ___! (17.2)", ["donker", "zonnig"], 0, None, ("donker.", "dark."))]),
    say([("Describe today's weather.", "Vandaag is het … en het is … graden."), ("Say it's raining and windy.", "Het regent en het waait hard."), ("Ask what the weather will be tomorrow.", "Wat voor weer wordt het morgen?")]),
  ])

# ---------------------------------------------------------------- 17.6
lessons["t17-06"] = dict(number="17.6", nl="Een dagje uit", en="A day out: museums, beaches and tickets",
  goals=["Buy tickets and ask about opening hours and discounts", "Talk about what you did on a day out (perfect and past)", "Make plans with friends"],
  sections=[
    vocab([V("het dagje uit", "the day out", "ut DAHKH-yuh OWT"), V("het museum", "the museum", "ut muu-ZAY-uhm"), V("het kaartje", "the ticket", "ut KAAHRT-yuh"),
           V("online reserveren", "to book online", "ON-lain ray-zer-VAY-ruh"), V("het tijdslot", "the time slot", "ut TEITS-lot"), V("de korting", "the discount", "duh KOR-ting"),
           V("de rondleiding", "the guided tour", "duh RONT-ley-ding"), V("de tentoonstelling", "the exhibition", "duh ten-TOHN-stel-ling"), V("het strand", "the beach", "ut STRAHNT"),
           V("de duinen", "the dunes", "duh DOW-nuh"), V("het bos", "the forest", "ut BOS"), V("de openingstijden", "the opening hours", "duh OH-puh-nings-tei-duh")]),
    info("Uitstapjes", "Outings", paragraphs=[
      "Popular days out: a museum, the beach and dunes, a forest walk, a city with old canals, a zoo or theme park. Many big museums want you to book a ticket with a tijdslot (time slot) online in advance.",
      "Discounts: many museums are free with a museum card, and children often pay less. Prices and cards change — check the website.",
      "Opening hours: many museums are closed on Monday. Check before you go!",
      "Telling about it afterwards (13.5, 15.8): Zaterdag zijn we naar het strand gegaan. We hebben gewandeld in de duinen. Het was heerlijk!"],
      examples=[("Twee kaartjes voor twee uur, alstublieft.", "Two tickets for two o'clock, please."), ("Is er korting voor kinderen?", "Is there a discount for children?"), ("Is het museum op maandag open?", "Is the museum open on Monday?")]),
    text("Een appje na het weekend", "A message after the weekend", [
      L("Hoi Priya! We hebben zaterdag een heerlijk dagje uit gehad.", "Hi Priya! We had a lovely day out on Saturday."),
      L("'s Ochtends zijn we naar het Rijksmuseum gegaan. We hadden online kaartjes gekocht met een tijdslot van tien uur.", "In the morning we went to the Rijksmuseum. We'd bought tickets online with a ten o'clock time slot."),
      L("Mijn vader wilde alleen de Nachtwacht zien, haha. Mijn moeder deed een rondleiding.", "My dad only wanted to see the Night Watch, haha. My mom took a guided tour."),
      L("'s Middags namen we de trein naar Zandvoort. We wandelden over het strand en aten patat.", "In the afternoon we took the train to Zandvoort. We walked on the beach and ate fries."),
      L("Het was koud en het waaide, maar mijn ouders vonden het geweldig!", "It was cold and windy, but my parents loved it!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Ze gingen zondag naar het museum.", False, "They went to the museum on Sunday.", "Nee, zaterdag.", "No, Saturday."),
      TF("Ze hadden de kaartjes online gekocht.", True, "They'd bought the tickets online.", "Ja, met een tijdslot.", "Yes."),
      TF("De moeder deed een rondleiding.", True, "The mother took a guided tour.", "Ja.", "Yes."),
      TF("'s Middags gingen ze naar het bos.", False, "In the afternoon they went to the forest.", "Nee, naar het strand in Zandvoort.", "No, the beach."),
      TF("Het was warm.", False, "It was warm.", "Nee, koud en het waaide.", "No, cold and windy.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("Je wilt weten of kinderen minder betalen.", ["Is er korting voor kinderen?", "Waar is het strand?", "Hoe laat is het?"], 0, None, ("korting.", "discount.")),
      CH("Je wilt weten of het museum maandag open is.", ["Is het museum op maandag open?", "Is het museum groot?", "Wat kost een kaartje?"], 0, None, ("openingstijden.", "opening hours.")),
      CH("Een tocht met een gids:", ["een rondleiding", "een tentoonstelling", "een tijdslot"], 0, None, ("rondleiding.", "guided tour.")),
      CH("Je vertelt over zaterdag:", ["We zijn naar het strand gegaan.", "We gaan naar het strand.", "We gaan morgen."], 0, None, ("Verleden: zijn … gegaan.", "Past."))]),
    review([
      CH("We ___ over het strand. (15.5: wandelen)", ["wandelden", "wandelten", "gewandeld"], 0, None, ("l → -den.", "wandelden.")),
      CH("We ___ patat. (15.8: eten)", ["aten", "eten gehad", "eetten"], 0, None, ("eten → aten.", "aten.")),
      CH("'s Ochtends = … (4.3)", ["in the morning", "in the evening", "at night"], 0, None, ("'s ochtends.", "morning.")),
      CH("We ___ online kaartjes gekocht. (14.4)", ["hadden", "waren"], 0, None, ("kopen → hebben (hier: hadden).", "hadden.")),
      CH("Ik vind het strand ___ dan het museum. (13.11: leuk)", ["leuker", "leukst"], 0, None, ("-er.", "leuker."))]),
    say([("Ask for two tickets for two o'clock.", "Twee kaartjes voor twee uur, alstublieft."), ("Say what you did last weekend.", "Vorig weekend zijn we naar … gegaan."), ("Suggest a day out to a friend.", "Zullen we zaterdag naar het strand gaan?")]),
  ])

# ---------------------------------------------------------------- 17.7
lessons["t17-07"] = dict(number="17.7", nl="Ik ga reizen, ik zal bellen", en="The future: gaan + infinitive and zullen",
  goals=["Talk about plans with gaan + infinitive", "Use zullen for promises, suggestions (Zullen we …?) and formal future", "Know that Dutch often just uses the present + a time word"],
  sections=[
    info("De toekomst", "The future", tableNl=True, table=[
      ["vorm", "gebruik", "voorbeeld"], ["presens + tijdwoord", "heel normaal!", "Morgen werk ik thuis."], ["gaan + infinitief", "plannen", "Volgende week gaan we naar Zeeland."],
      ["zullen + infinitief", "belofte · voorstel · formeel", "Ik zal je morgen bellen. · Zullen we koffie drinken?"]], paragraphs=[
      "Most of the time Dutch talks about the future with the present tense plus a time word: Morgen ga ik naar Groningen. Ik bel je vanavond.",
      "gaan + infinitive for plans and intentions: Ik ga een nieuwe fiets kopen. (Like 'I'm going to …'.)",
      "zullen: ik zal, jij zult/zal, hij zal, wij/jullie/zij zullen. Use it for a promise (Ik zal het niet vergeten!), a suggestion (Zullen we gaan?) or an offer (Zal ik je helpen?). In the weather forecast and formal texts you also see it: Het zal regenen.",
      "Word order (11.5): the infinitive goes to the end: Ik zal je morgen de foto's sturen."],
      examples=[("Volgende zomer gaan we naar Spanje.", "Next summer we're going to Spain."), ("Zal ik de kaartjes kopen?", "Shall I buy the tickets?"), ("Ik zal je een kaartje sturen.", "I'll send you a postcard.")]),
    text("Plannen", "Plans", [
      L("Wat gaan jullie doen in de laatste week?", "What are you going to do in the last week?", "Sam"),
      L("We gaan een paar dagen naar Zeeland. Daar gaan we fietsen over de dijken.", "We're going to Zeeland for a few days. We're going to cycle over the dikes there.", "Mike"),
      L("Zal ik een hotel voor jullie zoeken?", "Shall I look for a hotel for you?", "Sam"),
      L("Graag! En zullen we de laatste avond samen uit eten gaan?", "Yes please! And shall we go out for dinner together on the last evening?", "Linda"),
      L("Leuk! Ik zal een tafel reserveren.", "Nice! I'll book a table.", "Sam"),
      L("En als we weer thuis zijn, zullen we jullie elke week bellen. Beloofd!", "And when we're home again, we'll call you every week. Promise!", "Linda")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Mike en Linda gaan naar Zeeland.", True, "Mike and Linda are going to Zeeland.", "Ja, een paar dagen.", "Yes."),
      TF("Ze gaan daar wandelen in het bos.", False, "They're going to hike in the forest there.", "Nee, fietsen over de dijken.", "No, cycle over dikes."),
      TF("Sam zoekt een hotel.", True, "Sam looks for a hotel.", "Ja: Zal ik een hotel zoeken?", "Yes."),
      TF("Linda reserveert een tafel.", False, "Linda books a table.", "Nee, Sam.", "No, Sam.")]),
    choice("Welke vorm past?", "Which form fits?", [
      CH("Een voorstel: ___ we naar de film gaan?", ["Zullen", "Gaan", "Zal"], 0, None, ("Zullen we …? = Shall we …?", "Zullen we.")),
      CH("Een aanbod: ___ ik je helpen?", ["Zal", "Zullen", "Ga"], 0, None, ("Zal ik …? = Shall I …?", "Zal ik.")),
      CH("Een plan: Volgend jaar ___ ik Nederlands studeren in Groningen.", ["ga", "zal", "zullen"], 0, None, ("Plan → gaan + infinitief.", "gaan.")),
      CH("Een belofte: Ik ___ het niet vergeten.", ["zal", "ga", "zullen"], 0, None, ("Belofte → zullen.", "zal.")),
      CH("Hoe zeg je het meestal? 'I'll call you tonight.'", ["Ik bel je vanavond.", "Ik zal je vanavond gaan bellen.", "Ik ga je vanavond zullen bellen."], 0, None, ("Presens + tijdwoord is heel normaal.", "Present + time word."))]),
    conj([("Wij ___ morgen naar Zeeland ___. (gaan + fietsen)", "fietsen", "gaan fietsen", "Tomorrow we're going to cycle to Zeeland.", "gaan … fietsen", "gaan … fietsen."),
          ("___ ik de deur dichtdoen? (zullen)", "zullen", "Zal", "Shall I close the door?", "ik → zal", "zal."),
          ("Jullie ___ het leuk vinden. (zullen)", "zullen", "zullen", "You'll like it.", "jullie → zullen", "zullen.")]),
    review([
      CH("Ik ___ een nieuwe fiets kopen. (11.5: wil)", ["wil", "wilt", "willen"], 0, None, ("ik wil.", "wil.")),
      CH("Morgen ___ ik thuis. (11.2: werken)", ["werk", "werkt", "ik werk"], 0, None, ("Inversie: werk ik.", "werk.")),
      CH("Als we thuis zijn, ___ we jullie. (14.8)", ["bellen", "we bellen"], 0, None, ("Werkwoord eerst.", "Verb first.")),
      CH("Wil je mee? — Ja, ___! (11.12)", ["leuk", "sorry", "beterschap"], 0, None, ("Ja, leuk!", "Nice.")),
      CH("Ik denk ___ het morgen gaat regenen. (16.5)", ["dat", "of"], 0, None, ("dat.", "dat."))]),
    say([("Say what you're going to do next weekend.", "Volgend weekend ga ik …"), ("Suggest going for coffee.", "Zullen we koffie drinken?"), ("Promise to call tomorrow.", "Ik zal je morgen bellen.")]),
  ])

# ---------------------------------------------------------------- 17.8
lessons["t17-08"] = dict(number="17.8", nl="Een stukje geschiedenis", en="A bit of history: the Golden Age and 4 and 5 May",
  goals=["Know a few key moments of Dutch history", "Know what happens on 4 May (Remembrance) and 5 May (Liberation Day)", "Read a short history text in the simple past"],
  sections=[
    vocab([V("de geschiedenis", "the history", "duh khuh-SKHEE-duh-nis"), V("de eeuw", "the century", "duh AYW"), V("de Gouden Eeuw", "the Golden Age (17th century)", "duh KHOW-duh AYW"),
           V("de handel", "the trade", "duh HAHN-dul"), V("de oorlog", "the war", "duh OHR-lokh"), V("de bezetting", "the occupation", "duh buh-ZET-ting"),
           V("de bevrijding", "the liberation", "duh buh-VREI-ding"), V("herdenken", "to commemorate", "hur-DENG-kuh"), V("de stilte", "the silence", "duh STIL-tuh"),
           V("vieren", "to celebrate", "VEE-ruh"), V("de vlag halfstok", "the flag at half-mast", "duh VLAHKH hahlf-STOK"), V("het slachtoffer", "the victim", "ut SLAHKHT-of-fur")]),
    text("Kort door de geschiedenis", "A short walk through history", [
      L("In de zeventiende eeuw was Nederland een rijk land. Die tijd heet de Gouden Eeuw.", "In the seventeenth century the Netherlands was a rich country. That period is called the Golden Age."),
      L("Schepen voeren over de hele wereld voor de handel. Schilders zoals Rembrandt maakten beroemde schilderijen.", "Ships sailed all over the world for trade. Painters like Rembrandt made famous paintings."),
      L("Die tijd had ook een donkere kant: de handel ging samen met kolonialisme en slavernij.", "That time also had a dark side: the trade went together with colonialism and slavery."),
      L("Van 1940 tot 1945 was Nederland bezet door Duitsland, in de Tweede Wereldoorlog.", "From 1940 to 1945 the Netherlands was occupied by Germany, in the Second World War."),
      L("Op 5 mei 1945 kwam de bevrijding. Sindsdien vieren we op 5 mei de vrijheid.", "On May 5, 1945 liberation came. Since then we celebrate freedom on May 5.")],
      "A very short overview in our own words."),
    info("4 en 5 mei", "4 and 5 May", paragraphs=[
      "4 mei — Nationale Dodenherdenking: the Netherlands remembers everyone who died in war and peace operations since the start of the Second World War. At 20:00 there are two minutes of silence (20:00–20:02): traffic stops, people stand still, many shops and restaurants pause. Flags hang at half-mast. The ceremony with the King is at the Dam in Amsterdam.",
      "5 mei — Bevrijdingsdag: the celebration of the liberation in 1945 and of freedom, with festivals all over the country. It's a national holiday, but not everyone gets the day off — it depends on your employer or cao.",
      "Tip: on 4 May around 20:00, stop and be quiet too, also on the street or in a store. Dutch people find that very important."],
      examples=[("Om acht uur zijn we twee minuten stil.", "At eight o'clock we're silent for two minutes."), ("Op 5 mei vieren we de bevrijding.", "On May 5 we celebrate the liberation."), ("De vlag hangt halfstok.", "The flag is at half-mast.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De Gouden Eeuw was in de zeventiende eeuw.", True, "The Golden Age was in the 17th century.", "Ja.", "Yes."),
      TF("Rembrandt was een schilder.", True, "Rembrandt was a painter.", "Ja.", "Yes."),
      TF("Nederland was bezet van 1940 tot 1945.", True, "The Netherlands was occupied from 1940 to 1945.", "Ja.", "Yes."),
      TF("De twee minuten stilte zijn op 5 mei.", False, "The two minutes of silence are on May 5.", "Nee, op 4 mei om 20.00 uur.", "No, May 4 at 8 p.m."),
      TF("Op 5 mei is iedereen vrij van zijn werk.", False, "On May 5 everyone is off work.", "Nee, dat hangt af van je werkgever of cao.", "No, depends on your employer.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Wat doe je op 4 mei om 20.00 uur?", ["twee minuten stil zijn", "vuurwerk afsteken", "zingen"], 0, None, ("Twee minuten stilte.", "Two minutes' silence.")),
      CH("Wat vieren we op 5 mei?", ["de bevrijding in 1945", "de verjaardag van de koning", "Sinterklaas"], 0, None, ("Bevrijdingsdag.", "Liberation Day.")),
      CH("Hoe hangt de vlag op 4 mei?", ["halfstok", "in top met oranje", "niet"], 0, None, ("halfstok.", "half-mast.")),
      CH("De eeuw van 1600 tot 1700 is de …", ["zeventiende eeuw", "zestiende eeuw", "achttiende eeuw"], 0, None, ("1600–1699 = 17e eeuw.", "17th century."))]),
    review([
      CH("Schepen ___ over de hele wereld. (varen, verleden tijd)", ["voeren", "vaarden", "varen gehad"], 0, None, ("varen → voer/voeren.", "voeren.")),
      CH("Rembrandt ___ beroemde schilderijen. (15.5: maken)", ["maakte", "maakde"], 0, None, ("k → -te.", "maakte.")),
      CH("20.00 uur = … (6.15)", ["8 p.m.", "10 p.m.", "8 a.m."], 0, None, ("20 = 8 's avonds.", "8 p.m.")),
      CH("de eerste, de tweede, … de ___ (3.9: 17)", ["zeventiende", "zeventigste", "zeventienste"], 0, None, ("17e = zeventiende.", "seventeenth.")),
      CH("Ik weet niet ___ de Gouden Eeuw begon. (16.5)", ["wanneer", "dat", "als"], 0, None, ("Vraagwoord-bijzin.", "when."))]),
    say([("Say what happens on May 4 at eight o'clock.", "Op 4 mei om acht uur zijn we twee minuten stil."), ("Say what we celebrate on May 5.", "Op 5 mei vieren we de bevrijding."), ("Say which century the Golden Age was.", "De Gouden Eeuw was in de zeventiende eeuw.")]),
  ])

# ---------------------------------------------------------------- 17.9
lessons["t17-09"] = dict(number="17.9", nl="Op vakantie", en="Going on vacation: booking, packing and travel in Europe",
  goals=["Talk about booking and packing", "Ask questions at a hotel or campsite", "Know that you need a valid passport or ID when you travel"],
  sections=[
    vocab([V("boeken", "to book", "BOO-kuh"), V("de reservering", "the reservation", "duh ray-zer-VAY-ring"), V("inpakken", "to pack", "IN-pahk-kuh"),
           V("de koffer", "the suitcase", "duh KOF-fur"), V("de camping", "the campsite", "duh KEM-ping"), V("de tent", "the tent", "duh TENT"),
           V("het hotel", "the hotel", "ut hoh-TEL"), V("het ontbijt inbegrepen", "breakfast included", "ut ont-BEIT IN-buh-khray-puh"), V("annuleren", "to cancel", "ah-nuu-LAY-ruh"),
           V("de reisverzekering", "the travel insurance", "duh REIS-vur-zay-kuh-ring"), V("het buitenland", "abroad · foreign countries", "ut BOW-tun-lahnt"), V("de zonnebrand", "the sunscreen", "duh ZON-nuh-brahnt")]),
    info("Op reis", "Traveling", paragraphs=[
      "Many Dutch families go on vacation in the summer school holidays (different weeks per region: noord, midden, zuid) — often by car or train to France, Germany or Spain, and many go camping.",
      "Take a valid passport or ID card (15.1). Check if your card is still geldig! Non-EU nationals: check the rules for your residence permit before you travel.",
      "Travel insurance (15.9) isn't required, but many people have one. Your health insurance covers some costs abroad — check what yours pays.",
      "Useful hotel phrases: Ik heb een kamer gereserveerd op naam van … · Is het ontbijt inbegrepen? · Hoe laat moet ik uitchecken?"],
      examples=[("We hebben een huisje geboekt in Frankrijk.", "We've booked a cottage in France."), ("Heb je je paspoort ingepakt?", "Did you pack your passport?"), ("Ik heb een kamer gereserveerd op naam van Brooks.", "I've reserved a room under the name Brooks.")]),
    text("Inpakken", "Packing", [
      L("Heb je alles ingepakt? Paspoort, telefoon, oplader?", "Have you packed everything? Passport, phone, charger?", "Sam"),
      L("Paspoort … ja. O nee, mijn oplader ligt nog naast het bed!", "Passport … yes. Oh no, my charger is still next to the bed!", "Taylor"),
      L("En de zonnebrand? In Spanje wordt het dertig graden.", "And the sunscreen? In Spain it'll be thirty degrees.", "Sam"),
      L("Dertig graden! Dat is zesentachtig in Fahrenheit. Heerlijk.", "Thirty degrees! That's eighty-six Fahrenheit. Lovely.", "Taylor"),
      L("De trein naar Parijs gaat om 8.04 uur. Daar stappen we over naar Barcelona.", "The train to Paris leaves at 8:04. There we change to Barcelona.", "Sam"),
      L("Zal ik de kaartjes op mijn telefoon zetten?", "Shall I put the tickets on my phone?", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft het paspoort ingepakt.", True, "Taylor packed the passport.", "Ja.", "Yes."),
      TF("De oplader zit al in de koffer.", False, "The charger is already in the suitcase.", "Nee, die ligt naast het bed.", "No, next to the bed."),
      TF("In Spanje wordt het dertig graden.", True, "In Spain it'll be thirty degrees.", "Ja (86 °F).", "Yes."),
      TF("Ze vliegen naar Barcelona.", False, "They fly to Barcelona.", "Nee, ze gaan met de trein via Parijs.", "No, by train."),
      TF("De trein vertrekt om 8:04.", True, "The train leaves at 8:04.", "Ja.", "Yes.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("In het hotel: je hebt gereserveerd.", ["Ik heb een kamer gereserveerd op naam van …", "Ik wil een kamer kopen.", "Waar is de camping?"], 0, None, ("reserveren.", "reserved.")),
      CH("Je wilt weten of je ontbijt krijgt.", ["Is het ontbijt inbegrepen?", "Is het ontbijt geannuleerd?", "Waar is mijn koffer?"], 0, None, ("inbegrepen = included.", "included.")),
      CH("Je kunt niet gaan en wilt je reservering stoppen.", ["Ik wil mijn reservering annuleren.", "Ik wil inpakken.", "Ik wil boeken."], 0, None, ("annuleren = cancel.", "cancel.")),
      CH("Wat neem je zeker mee naar het buitenland?", ["een geldig paspoort of ID-kaart", "je loonstrook", "je huurcontract"], 0, None, ("Geldig identiteitsbewijs.", "Valid ID."))]),
    review([
      CH("Heb je alles ___? (14.4: inpakken)", ["ingepakt", "geinpakt", "inpakte"], 0, None, ("in + ge + pakt.", "ingepakt.")),
      CH("Mijn oplader ___ naast het bed. (12.4)", ["ligt", "staat", "hangt"], 0, None, ("Plat → ligt.", "ligt.")),
      CH("30 °C ≈ … (17.5)", ["86 °F", "30 °F", "60 °F"], 0, None, ("30 × 1,8 + 32 = 86.", "86 °F.")),
      CH("___ ik de kaartjes kopen? (17.7: offer)", ["Zal", "Zullen", "Ga"], 0, None, ("Zal ik …?", "Zal.")),
      CH("8.04 uur = … (6.15)", ["8:04 a.m.", "8:40 a.m.", "4:08 a.m."], 0, None, ("8.04.", "8:04."))]),
    say([("Say where you're going on vacation.", "Deze zomer gaan we naar …"), ("Ask if breakfast is included.", "Is het ontbijt inbegrepen?"), ("Ask someone if they've packed their passport.", "Heb je je paspoort ingepakt?")]),
  ])

# ---------------------------------------------------------------- 17.10
lessons["t17-10"] = dict(number="17.10", nl="Om, op, in, sinds, over", en="Prepositions of time",
  goals=["Use om (clock time), op (day/date), in (month, season, year)", "Use voor, na, tot, vanaf, sinds, over, geleden", "Talk about when things happen"],
  sections=[
    info("Voorzetsels van tijd", "Prepositions of time", tableNl=True, table=[
      ["voorzetsel", "wanneer?", "voorbeeld"], ["om", "klokuur", "om acht uur"], ["op", "dag, datum", "op maandag · op 5 mei"], ["in", "maand, seizoen, jaar", "in juli · in de zomer · in 2027"],
      ["voor · na", "before · after", "voor het eten · na de vakantie"], ["van … tot", "from … until", "van negen tot vijf"], ["vanaf", "from (start)", "vanaf 1 januari"],
      ["sinds", "since (until now)", "sinds 2025"], ["over", "in (future, after a period)", "over twee weken"], ["… geleden", "ago", "twee jaar geleden"]], paragraphs=[
      "You've used many of these: om (6.12), op + day (7.10), sinds and al (11.1). Here they're all together.",
      "Careful with English 'in': in July = in juli, BUT in two weeks (from now) = over twee weken. And ago = geleden, after the time: drie dagen geleden.",
      "'s ochtends, 's middags, 's avonds, 's nachts need no preposition (4.3). Also: vandaag, morgen, gisteren, volgende week, vorige maand — no preposition.",
      "Voor + time: voor tien uur = before ten. Kwart voor tien = 9:45 (6.12)."],
      examples=[("De winkel is open van negen tot zes.", "The shop is open from nine to six."), ("Ik woon hier sinds 2025.", "I've lived here since 2025."), ("Over een maand gaan we op vakantie.", "In a month we're going on vacation.")]),
    choice("Welk voorzetsel?", "Which preposition?", [
      CH("De les begint ___ half tien.", ["om", "op", "in"], 0, None, ("Klokuur → om.", "Clock time → om.")),
      CH("Mijn verjaardag is ___ 12 april.", ["op", "om", "in"], 0, None, ("Datum → op.", "Date → op.")),
      CH("We gaan ___ augustus naar Spanje.", ["in", "op", "om"], 0, None, ("Maand → in.", "Month → in.")),
      CH("Ik woon ___ drie jaar in Nederland. (since)", ["sinds — of: al drie jaar", "over", "geleden"], 0, None, ("sinds / al (11.1).", "since.")),
      CH("Ik ben twee weken ___ verhuisd.", ["geleden", "over", "sinds"], 0, None, ("ago = … geleden.", "ago.")),
      CH("Het pakketje komt ___ drie dagen. (in three days)", ["over", "in", "na"], 0, None, ("in (toekomst) = over.", "over.")),
      CH("Was je handen ___ het eten.", ["voor", "om", "op"], 0, None, ("before = voor.", "voor.")),
      CH("Het nieuwe tarief geldt ___ 1 januari.", ["vanaf", "geleden", "om"], 0, None, ("vanaf = from (start).", "vanaf."))]),
    text("Mijn jaar", "My year", [
      L("Ik woon sinds 2025 in Nederland. Twee jaar geleden kwam ik hier aan met twee koffers.", "I've lived in the Netherlands since 2025. Two years ago I arrived here with two suitcases."),
      L("In de winter volg ik een cursus, op dinsdag van zeven tot negen.", "In the winter I take a course, on Tuesday from seven to nine."),
      L("Op 4 mei ben ik om acht uur twee minuten stil, en op 5 mei ga ik naar een festival.", "On May 4 I'm silent for two minutes at eight, and on May 5 I go to a festival."),
      L("Over een paar maanden doe ik het A2-examen. Na het examen ga ik een week op vakantie!", "In a few months I'll take the A2 exam. After the exam I'm going on vacation for a week!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De schrijver woont sinds 2025 in Nederland.", True, "The writer has lived in NL since 2025.", "Ja.", "Yes."),
      TF("De cursus is op donderdag.", False, "The course is on Thursday.", "Nee, op dinsdag.", "No, Tuesday."),
      TF("Het examen is over een paar maanden.", True, "The exam is in a few months.", "Ja.", "Yes."),
      TF("De vakantie is voor het examen.", False, "The vacation is before the exam.", "Nee, na het examen.", "No, after.")]),
    review([
      CH("Kwart voor tien = … (6.12)", ["9:45", "10:15", "10:45"], 0, None, ("9:45.", "9:45.")),
      CH("Ik ___ hier twee jaar geleden aan. (15.8: aankomen)", ["kwam", "kom", "komde"], 0, None, ("komen → kwam (aankomen → kwam … aan).", "kwam.")),
      CH("___ het examen ga ik op vakantie. (14.8: after)", ["Na", "Voor", "Over"], 0, None, ("na = after.", "Na.")),
      CH("Over een maand ___ we op vakantie. (11.2)", ["gaan", "we gaan"], 0, None, ("Werkwoord op plaats 2.", "Verb second.")),
      CH("Op 4 mei om 20.00 uur … (17.8)", ["twee minuten stilte", "vuurwerk"], 0, None, ("stilte.", "silence."))]),
    say([("Say since when you've lived in the Netherlands.", "Ik woon sinds … in Nederland."), ("Say what you did two weeks ago.", "Twee weken geleden …"), ("Say what you'll do in a month.", "Over een maand …")]),
  ])

# ---------------------------------------------------------------- 17.11
lessons["t17-11"] = dict(number="17.11", nl="Met de auto", en="By car: speed, parking and traffic jams",
  goals=["Know the basic speed limits and the daytime 100 km/h on motorways", "Talk about parking: parkeren, vergunning, parkeerautomaat", "Understand traffic news: file, omleiding, wegwerkzaamheden"],
  sections=[
    vocab([V("de snelweg", "the motorway · highway", "duh SNEL-vekh"), V("de maximumsnelheid", "the speed limit", "duh MAHK-see-muhm-snel-heit"), V("de file", "the traffic jam", "duh FEE-luh"),
           V("parkeren", "to park", "pahr-KAY-ruh"), V("de parkeerautomaat", "the parking meter", "duh pahr-KAYR-oh-toh-maaht"), V("de parkeervergunning", "the parking permit", "duh pahr-KAYR-vur-khuhn-ning"),
           V("tanken", "to fill up (gas)", "TENG-kuh"), V("het laadpunt", "the charging point", "ut LAAHT-puhnt"), V("de flitspaal", "the speed camera", "duh FLITS-paahl"),
           V("de gordel", "the seat belt", "duh KHOR-dul"), V("de pech", "the breakdown", "duh PEKH"), V("de wegenwacht", "the roadside assistance", "duh VAY-khun-vahkht")]),
    info("Rijden in Nederland", "Driving in the Netherlands", paragraphs=[
      "Speed limits without signs (car): 50 km/h in built-up areas, 80 outside, 100 on an autoweg, 130 on a motorway — but on many motorways signs say 100 km/h during the day (6:00–19:00). Often lower in residential areas (30). Speed cameras are common; fines come by mail from the CJIB (15.3).",
      "Seat belts are compulsory for everyone, and holding your phone while driving is forbidden. Driving on a US license? Only for 185 days after you register here (15.1).",
      "Parking in cities usually costs money: pay at a parkeerautomaat or with an app. Residents often need a parkeervergunning (permit) from the gemeente. Many people take the train or bike instead — or use a P+R (park and ride) at the edge of the city.",
      "Traffic news words: file (jam), ongeluk (accident), omleiding (detour), wegwerkzaamheden (road works), afgesloten (closed). km/h is km per uur: 100 km/h ≈ 62 mph."],
      examples=[("Op de snelweg mag je overdag 100.", "On the motorway you may drive 100 during the day."), ("Waar kan ik hier parkeren?", "Where can I park here?"), ("Er staat een file van tien kilometer.", "There's a ten-kilometer traffic jam.")]),
    text("Verkeersinformatie", "Traffic information", [
      L("Dit is het verkeersnieuws van vijf uur.", "This is the five o'clock traffic news.", "radio"),
      L("Op de A28 van Zwolle richting Groningen staat een file van zeven kilometer door een ongeluk.", "On the A28 from Zwolle toward Groningen there's a seven-kilometer jam due to an accident.", "radio"),
      L("Rond Utrecht is het druk, reken op een half uur extra reistijd.", "Around Utrecht it's busy; expect half an hour of extra travel time.", "radio"),
      L("De A7 bij Groningen is vannacht afgesloten door wegwerkzaamheden. Volg de omleiding.", "The A7 near Groningen is closed tonight due to road works. Follow the detour.", "radio")],
      "A made-up traffic report."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Op de A28 staat een file van zeven kilometer.", True, "There's a 7 km jam on the A28.", "Ja.", "Yes."),
      TF("De file komt door wegwerkzaamheden.", False, "The jam is due to road works.", "Nee, door een ongeluk.", "No, an accident."),
      TF("Rond Utrecht kost het een half uur extra.", True, "Around Utrecht it costs half an hour extra.", "Ja.", "Yes."),
      TF("De A7 is vandaag de hele dag dicht.", False, "The A7 is closed all day today.", "Nee, vannacht.", "No, tonight.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Maximumsnelheid binnen de bebouwde kom (zonder borden):", ["50 km/u", "80 km/u", "30 mph"], 0, None, ("50.", "50.")),
      CH("Op veel snelwegen overdag (6–19 uur):", ["100 km/u", "130 km/u", "60 km/u"], 0, None, ("100 overdag.", "100 by day.")),
      CH("Je woont in de stad en wilt je auto voor je huis parkeren. Je vraagt een …", ["parkeervergunning", "rijbewijs", "laadpunt"], 0, None, ("vergunning.", "permit.")),
      CH("Je auto doet het niet meer op de weg. Je hebt …", ["pech", "een file", "een flitspaal"], 0, None, ("pech.", "breakdown.")),
      CH("100 km/u is ongeveer …", ["62 mph", "100 mph", "40 mph"], 0, None, ("× 0,62.", "≈ 62 mph."))]),
    review([
      CH("Je ___ je telefoon niet vasthouden. (17.2 / 11.5)", ["mag", "hoeft"], 0, None, ("mag niet.", "mag.")),
      CH("Hoe lang mag je met een rijbewijs uit de VS rijden als je hier woont? (15.1)", ["185 dagen", "altijd"], 0, None, ("185 dagen.", "185 days.")),
      CH("Een boete komt van het … (15.3)", ["CJIB", "UWV"], 0, None, ("CJIB.", "CJIB.")),
      CH("Er is een file, ___ ik kom later. (14.6)", ["dus", "of"], 0, None, ("dus.", "so.")),
      CH("De weg is ___ door werkzaamheden. (12.13)", ["afgesloten", "afgesluit", "afsluiten"], 0, None, ("afgesloten = closed.", "closed."))]),
    say([("Ask where you can park.", "Waar kan ik hier parkeren?"), ("Say there's a traffic jam.", "Er staat een file."), ("Say what the speed limit is on the motorway during the day.", "Overdag mag je op de snelweg honderd.")]),
  ])

# ---------------------------------------------------------------- 17.12
lessons["t17-12"] = dict(number="17.12", nl="Een zachte g en een rollende r", en="Sounds: g/ch and r across the country",
  uitspraak="medeklinkers",
  goals=["Hear the difference between the 'hard' g of the north and west and the 'soft' g of the south", "Know that the r sounds different in different regions", "Not worry: all of them are correct Dutch"],
  sections=[
    info("Klanken door het land", "Sounds across the country", paragraphs=[
      "The g and ch (4.6, 2.12): in the north and west (Groningen, Utrecht, Amsterdam) they're 'hard' — a raspy sound in the back of the throat. In the south (Limburg, Noord-Brabant) and in Flanders they're 'soft' — further forward, gentle. Both are normal Dutch. Learn one; understand both.",
      "The r: some people roll it with the tip of the tongue, others use the back of the throat (like French). In parts of the west, an r at the end of a word sounds almost like an English r ('Gooise r'): maar, door, beter. All are fine.",
      "In Groningen and Friesland you'll also hear regional languages: Gronings (a Low Saxon dialect) and Frisian (an official language in Fryslân). Moi! is a Groningen greeting (hello, at any time of day).",
      "Your American r? People will understand you. Many learners use the throat r or a light tongue-tip r."]),
    repeat([("goed", "good"), ("gezellig", "cozy"), ("Groningen", "Groningen"), ("Scheveningen", "Scheveningen"), ("lachen", "to laugh"), ("graag", "gladly"),
            ("rood", "red"), ("brood", "bread"), ("maar", "but"), ("beter", "better")]),
    choice("Wat klopt?", "What's right?", [
      CH("Waar hoor je vaak een zachte g?", ["in Limburg en Brabant", "in Groningen", "in Amsterdam"], 0, None, ("Zuiden = zachte g.", "South.")),
      CH("Is een zachte g fout?", ["Nee, het is ook goed Nederlands", "Ja"], 0, None, ("Allebei goed.", "Both correct.")),
      CH("Moi! betekent in Groningen:", ["hallo", "dank je", "tot ziens alleen 's avonds"], 0, None, ("Moi = hallo (de hele dag).", "Hello.")),
      CH("Welke taal is officieel in Fryslân, naast Nederlands?", ["Fries", "Duits", "Gronings"], 0, None, ("Fries.", "Frisian.")),
      CH("'gezellig' begint met …", ["een g-klank", "een k-klank", "een j-klank"], 0, None, ("g, geen Engelse g.", "Dutch g."))]),
    listen("Wat hoor je?", "What do you hear?", [("goed", ["goed", "hoed", "koud"], 0), ("lachen", ["lachen", "laken", "lakken"], 0), ("rood", ["rood", "brood", "goed"], 0), ("graag", ["graag", "vraag", "kraag"], 0)]),
    spell([("gezellig", "cozy"), ("Scheveningen", "a seaside district of The Hague"), ("lachen", "to laugh")]),
    say([("Say: Good morning, how are you?", "Goedemorgen, hoe gaat het?"), ("Say: I'd love some coffee.", "Ik wil graag koffie."), ("Say: Groningen is cozy.", "Groningen is gezellig.")]),
  ])

# ---------------------------------------------------------------- 17.13
lessons["t17-13"] = dict(number="17.13", nl="Luisteren: omroepberichten en het weer", en="Listening: announcements and the weather",
  goals=["Understand station and train announcements", "Catch the key facts in a short weather forecast", "Review all of Thema 17"],
  sections=[
    vocab([V("het omroepbericht", "the announcement", "ut OM-roop-buh-rikht"), V("vertrekken", "to leave · depart", "vur-TREK-kuh"), V("het perron", "the platform", "ut pur-RON"),
           V("rijdt niet", "is not running", "REIT NEET"), V("in plaats van", "instead of", "in PLAAHTS vahn"), V("de eindbestemming", "the final destination", "duh EINT-buh-stem-ming")]),
    text("Op het station en in de trein", "At the station and on the train", [
      L("Dames en heren, de intercity naar Groningen van 14.18 uur vertrekt vandaag van spoor 7 in plaats van spoor 5.", "Ladies and gentlemen, the 14:18 intercity to Groningen leaves today from platform 7 instead of platform 5.", "omroep"),
      L("De sprinter naar Zwolle heeft ongeveer tien minuten vertraging door een defecte trein.", "The sprinter to Zwolle is about ten minutes late due to a broken-down train.", "omroep"),
      L("De trein naar Leeuwarden van 14.33 uur rijdt niet. Reizigers kunnen gebruikmaken van de trein van 15.03 uur.", "The 14:33 train to Leeuwarden is not running. Travelers can take the 15:03 train.", "omroep"),
      L("In de trein: Volgend station: Zwolle. Hier kunt u overstappen op de trein naar Leeuwarden.", "On the train: Next station: Zwolle. Here you can change to the train to Leeuwarden.", "omroep")],
      "Made-up announcements; times are examples."),
    text("Het weer voor morgen", "The weather for tomorrow", [
      L("Morgen eerst zon, maar in de loop van de middag komen er buien met kans op onweer.", "Tomorrow sun first, but during the afternoon showers come with a chance of thunder.", "weerbericht"),
      L("Het wordt 22 graden in het zuiden en 18 graden aan de kust. Het KNMI geeft code geel voor onweer in het oosten.", "It'll be 22 degrees in the south and 18 on the coast. The KNMI issues code yellow for thunderstorms in the east.", "weerbericht")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De trein naar Groningen vertrekt van spoor 5.", False, "The Groningen train leaves from platform 5.", "Nee, van spoor 7.", "No, platform 7."),
      TF("De sprinter naar Zwolle heeft tien minuten vertraging.", True, "The Zwolle sprinter is ten minutes late.", "Ja.", "Yes."),
      TF("De trein naar Leeuwarden van 14.33 uur rijdt niet.", True, "The 14:33 Leeuwarden train isn't running.", "Ja.", "Yes."),
      TF("In Zwolle kun je overstappen naar Leeuwarden.", True, "In Zwolle you can change for Leeuwarden.", "Ja.", "Yes."),
      TF("Aan de kust wordt het 22 graden.", False, "On the coast it'll be 22 degrees.", "Nee, 18; in het zuiden 22.", "No, 18."),
      TF("Er is code oranje voor onweer.", False, "There's code orange for thunder.", "Nee, code geel.", "No, code yellow.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("van spoor 7 in plaats van spoor 5", ["van spoor 7 in plaats van spoor 5", "van spoor 5 in plaats van spoor 7", "van spoor 17"], 0),
      ("ongeveer tien minuten vertraging", ["ongeveer tien minuten vertraging", "ongeveer twee minuten vertraging", "geen vertraging"], 0),
      ("Het KNMI geeft code geel voor onweer.", ["Het KNMI geeft code geel voor onweer.", "Het KNMI geeft code rood voor storm.", "Er is geen waarschuwing."], 0)]),
    review([
      CH("Je checkt in en uit met … (17.1)", ["dezelfde pas", "twee passen"], 0, None, ("dezelfde.", "same.")),
      CH("Achterlicht op de fiets: … (17.2)", ["rood", "wit"], 0, None, ("rood.", "red.")),
      CH("De hoofdstad van Groningen is … (17.3)", ["Groningen", "Assen"], 0, None, ("Groningen.", "Groningen.")),
      CH("De trein is ___ dan de bus. (17.4)", ["sneller", "zo snel"], 0, None, ("-er + dan.", "sneller.")),
      CH("20 °C ≈ … (17.5)", ["68 °F", "20 °F"], 0, None, ("68.", "68.")),
      CH("___ we morgen fietsen? (17.7)", ["Zullen", "Zal"], 0, None, ("Zullen we.", "Zullen.")),
      CH("Op 4 mei om 20.00 uur … (17.8)", ["twee minuten stilte", "Bevrijdingsfestival"], 0, None, ("stilte.", "silence.")),
      CH("Ik woon hier ___ 2025. (17.10)", ["sinds", "geleden", "over"], 0, None, ("sinds.", "since."))], title="Herhaling Thema 17", en="Review of Theme 17"),
    say([("Ask which platform the train leaves from.", "Van welk spoor vertrekt de trein?"), ("Say your train is delayed.", "Mijn trein heeft vertraging."), ("Say what the weather will be like tomorrow.", "Morgen wordt het …")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
