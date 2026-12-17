"""A2 · Thema 12 "Wonen en de buurt" — lessons t12-01 … t12-13 (reference generator; edit the JSON directly afterwards).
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

# ---------------------------------------------------------------- 12.1
lessons["t12-01"] = dict(number="12.1", nl="Een huis zoeken", en="Looking for a place to live",
  goals=["Read a short rental ad: rooms, m², price per month", "Know the difference between sociale huur and the vrije sector", "Ask questions about a house: Hoeveel kost …? Is er …?"],
  sections=[
    vocab([V("de huurwoning", "the rental home", "duh HUUR-woh-ning"), V("de koopwoning", "the owner-occupied home", "duh KOHP-woh-ning"),
           V("de advertentie", "the ad", "duh aht-vur-TEN-see"), V("de huur", "the rent", "duh HUUR"), V("kale huur", "basic rent (without extra costs)", "KAAH-luh HUUR"),
           V("de servicekosten", "the service charges", "duh SUR-vis-kos-tuh", "for things like cleaning the stairwell"), V("de vierkante meter (m²)", "the square meter", "duh VEER-kahn-tuh MAY-tur", "1 m² ≈ 10.8 sq ft"),
           V("de wachtlijst", "the waiting list", "duh VAHKHT-leyst"), V("de makelaar", "the real-estate agent", "duh MAAH-kuh-laahr"),
           V("de bezichtiging", "the viewing", "duh buh-ZIKH-tuh-khing"), V("gemeubileerd", "furnished", "khuh-muh-bee-LAYRT"), V("beschikbaar", "available", "buh-SKHIK-baahr")]),
    text("Taylor zoekt een groter huis", "Taylor is looking for a bigger place", [
      L("Taylor woont al een jaar in Utrecht, in een klein appartement.", "Taylor has lived in Utrecht for a year, in a small apartment."),
      L("Het is te klein: er is geen werkkamer en geen balkon.", "It's too small: there's no study and no balcony."),
      L("Op een website staat een advertentie:", "There's an ad on a website:"),
      L("Te huur: appartement in Utrecht-Oost, 3 kamers, 72 m², met balkon.", "For rent: apartment in Utrecht-Oost, 3 rooms, 72 m², with balcony."),
      L("Kale huur € 1.150 per maand, servicekosten € 45. Beschikbaar per 1 maart.", "Basic rent €1,150 a month, service charges €45. Available from March 1."),
      L("Niet gemeubileerd. Bezichtiging op afspraak via de makelaar.", "Unfurnished. Viewing by appointment via the agent."),
      L("Taylor belt meteen. De bezichtiging is zaterdag om elf uur.", "Taylor calls right away. The viewing is on Saturday at eleven.")]),
    info("Huren in Nederland", "Renting in the Netherlands", paragraphs=[
      "There are two kinds of rental homes. Sociale huur: cheaper homes from a woningcorporatie (housing association), for people with a lower income. In most cities there's a long waiting list — often many years.",
      "Vrije sector (private sector): higher rents, no waiting list, but you pay more. Many newcomers start here.",
      "Kale huur = rent without extras. Servicekosten (cleaning the shared hall, a caretaker …) come on top. Gas, water and electricity are usually NOT included.",
      "Size is given in m²: 72 m² is about 775 sq ft. Gemeubileerd = furnished; most Dutch rentals are unfurnished — sometimes even without floors or curtains!"],
      examples=[("Hoeveel is de huur per maand?", "How much is the rent per month?"), ("Is het appartement nog beschikbaar?", "Is the apartment still available?"), ("Wanneer kan ik komen kijken?", "When can I come and have a look?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het appartement van Taylor is te groot.", False, "Taylor's apartment is too big.", "Nee, het is te klein.", "No, too small."),
      TF("Het nieuwe appartement heeft drie kamers.", True, "The new apartment has three rooms.", "Ja, 3 kamers en 72 m².", "Yes."),
      TF("De servicekosten zitten in de kale huur.", False, "The service charges are included in the basic rent.", "Nee, die komen erbij: € 45.", "No, they come on top."),
      TF("Er staan al meubels in het appartement.", False, "There's already furniture in the apartment.", "Nee, het is niet gemeubileerd.", "No, it's unfurnished."),
      TF("De bezichtiging is op zaterdag.", True, "The viewing is on Saturday.", "Ja, om elf uur.", "Yes, at eleven.")]),
    choice("Wat past?", "What fits?", [
      CH("Je hebt een laag inkomen. Je zoekt een goedkope woning van een woningcorporatie: …", ["sociale huur", "een koopwoning", "de vrije sector"], 0, None, ("Sociale huur is voor een lager inkomen.", "For a lower income.")),
      CH("Je wilt een woning eerst zien. Je maakt een afspraak voor een …", ["bezichtiging", "wachtlijst", "advertentie"], 0, None, ("bezichtiging = viewing.", "viewing.")),
      CH("Er staan een bed en een bank in. Het is …", ["gemeubileerd", "beschikbaar", "kaal"], 0, None, ("met meubels = gemeubileerd.", "furnished.")),
      CH("De huur zonder extra kosten heet …", ["kale huur", "servicekosten", "de borg"], 0, None, ("kale huur = basic rent.", "basic rent.")),
      CH("Je wacht al zes jaar op een sociale huurwoning. Je staat op de …", ["wachtlijst", "makelaar", "bezichtiging"], 0, None, ("wachtlijst = waiting list.", "waiting list."))]),
    order([(["hoeveel", "is", "de", "huur", "per", "maand"], "Hoeveel is de huur per maand?", "How much is the rent per month?"),
           (["is", "het", "appartement", "nog", "beschikbaar"], "Is het appartement nog beschikbaar?", "Is the apartment still available?"),
           (["zaterdag", "is", "de", "bezichtiging"], "Zaterdag is de bezichtiging.", "The viewing is on Saturday.")]),
    review([
      CH("Taylor woont ___ een jaar in Utrecht. (11.1)", ["al", "sinds", "geleden"], 0, "Taylor has lived in Utrecht for a year.", ("al + een periode.", "al + a period.")),
      CH("Zaterdag ___ Taylor naar de bezichtiging. (11.2)", ["gaat", "Taylor gaat"], 0, "On Saturday Taylor goes to the viewing.", ("Werkwoord op plaats 2: Zaterdag gaat Taylor.", "Verb second.")),
      CH("Het appartement ___ een balkon. (1.15)", ["heeft", "is", "hebben"], 0, "The apartment has a balcony.", ("het appartement → heeft.", "heeft.")),
      CH("De eerste verdieping is in Amerika de … (3.9)", ["second floor", "first floor", "ground floor"], 0, None, ("eerste verdieping = US second floor.", "US second floor.")),
      CH("€ 1.150 zeg je als … (3.10)", ["elfhonderdvijftig euro", "honderdvijftig euro", "elf euro vijftig"], 0, None, ("1.150 = elfhonderdvijftig.", "1,150."))]),
    say([("Ask how much the rent is.", "Hoeveel is de huur per maand?"), ("Ask if the apartment is still available.", "Is het appartement nog beschikbaar?"),
         ("Ask when you can come and look.", "Wanneer kan ik komen kijken?")]),
  ])

# ---------------------------------------------------------------- 12.2
lessons["t12-02"] = dict(number="12.2", nl="Het huurcontract", en="The rental contract",
  goals=["Understand the main words in a rental contract: huurder, verhuurder, borg, opzegtermijn", "Know two rules: the deposit is at most two months' basic rent; your notice period is usually one month", "Review moeten, mogen and hoeven"],
  sections=[
    vocab([V("het huurcontract", "the lease · rental contract", "ut HUUR-kon-trahkt"), V("de huurder", "the tenant", "duh HUUR-dur"), V("de verhuurder", "the landlord", "duh vur-HUUR-dur"),
           V("de borg", "the deposit", "duh BORKH", "officially: de waarborgsom"), V("de opzegtermijn", "the notice period", "duh OP-zekh-ter-mein"), V("opzeggen", "to give notice · to cancel", "OP-zekh-khuh"),
           V("ondertekenen", "to sign", "on-dur-TAY-kuh-nuh"), V("de huisdieren", "the pets", "duh HOWS-dee-ruh"), V("onderhuren", "to sublet", "ON-dur-huu-ruh"),
           V("de schade", "the damage", "duh SKHAAH-duh"), V("terugkrijgen", "to get back", "tuh-RUHKH-krey-khuh"), V("schriftelijk", "in writing", "SKHRIF-tuh-luk")]),
    text("Taylor leest het contract", "Taylor reads the contract", [
      L("De huur begint op 1 maart. De huur is € 1.150 per maand.", "The rental starts March 1. The rent is €1,150 a month.", "contract"),
      L("De huurder betaalt een borg van € 2.300.", "The tenant pays a deposit of €2,300.", "contract"),
      L("Huisdieren zijn toegestaan. Onderhuren mag niet.", "Pets are allowed. Subletting is not.", "contract"),
      L("De opzegtermijn voor de huurder is één maand.", "The tenant's notice period is one month.", "contract"),
      L("Dus mijn kat mag mee! Maar ik mag geen kamer verhuren.", "So my cat can come! But I'm not allowed to rent out a room.", "Taylor"),
      L("En de borg krijg ik terug als ik vertrek, toch?", "And I get the deposit back when I leave, right?", "Taylor"),
      L("Ja, als er geen schade is. Je hoeft nu alleen nog te ondertekenen.", "Yes, if there's no damage. All you need to do now is sign.", "makelaar")]),
    info("Twee regels om te onthouden", "Two rules to remember", paragraphs=[
      "De borg (deposit): for contracts since July 1, 2023 the landlord may ask at most two months of basic rent (kale huur). Here: 2 × €1,150 = €2,300 — that's the maximum. The landlord has to pay it back within 14 days after the rental ends (if part is kept for damage or unpaid rent: the rest within 30 days).",
      "De opzegtermijn (notice period) for a tenant is as long as the payment period — paying per month means one month's notice. It's never longer than three months for a tenant. Give notice in writing (letter or e-mail).",
      "Grammar review (11.5): Je moet de huur betalen. Je mag een kat hebben. Je hoeft niet … = you don't have to: Je hoeft geen makelaar te betalen. (hoeven + niet/geen + te)",
      "Rules change sometimes — check rijksoverheid.nl or the Juridisch Loket when you rent."],
      examples=[("De borg is twee maanden kale huur.", "The deposit is two months of basic rent."), ("Ik zeg de huur op.", "I'm giving notice on the rental."), ("Je hoeft niet te betalen.", "You don't have to pay.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De borg is € 2.300.", True, "The deposit is €2,300.", "Ja, twee keer de kale huur.", "Yes, twice the basic rent."),
      TF("Taylor mag de kat meenemen.", True, "Taylor may bring the cat.", "Ja, huisdieren zijn toegestaan.", "Yes, pets are allowed."),
      TF("Taylor mag een kamer onderhuren.", False, "Taylor may sublet a room.", "Nee, onderhuren mag niet.", "No, subletting isn't allowed."),
      TF("De opzegtermijn is drie maanden.", False, "The notice period is three months.", "Nee, één maand.", "No, one month."),
      TF("Bij schade krijgt Taylor de hele borg terug.", False, "With damage Taylor gets the whole deposit back.", "Nee, alleen als er geen schade is.", "No, only without damage.")]),
    choice("Moeten, mogen of hoeven?", "Must, may or need not?", [
      CH("Je ___ de huur elke maand betalen.", ["moet", "mag", "hoeft"], 0, "You have to pay the rent every month.", ("Verplicht: moeten.", "Required: moeten.")),
      CH("In dit huis ___ je een hond hebben.", ["mag", "hoeft", "moet"], 0, "In this house you may have a dog.", ("Toestemming: mogen.", "Permission: mogen.")),
      CH("Je ___ geen nieuwe vloer te kopen; die ligt er al.", ["hoeft", "mag", "moet"], 0, "You don't need to buy a new floor; there's one already.", ("Niet nodig: hoeven + geen + te.", "Not needed: hoeven.")),
      CH("Je ___ de huur schriftelijk opzeggen.", ["moet", "hoeft", "mag niet"], 0, "You have to give notice in writing.", ("Zo is de regel: moeten.", "That's the rule.")),
      CH("De verhuurder ___ niet meer dan twee maanden borg vragen.", ["mag", "moet", "hoeft"], 0, "The landlord may not ask more than two months' deposit.", ("mag niet = not allowed.", "not allowed."))]),
    conj([("Ik ___ de huur vandaag. (betalen)", "betalen", "betaal", "I'm paying the rent today.", "ik → betaal", "ik → betaal"),
          ("Wij ___ het contract morgen. (ondertekenen)", "ondertekenen", "ondertekenen", "We're signing the contract tomorrow.", "wij → ondertekenen", "wij → ondertekenen"),
          ("De verhuurder ___ de borg terug. (geven)", "geven", "geeft", "The landlord gives the deposit back.", "hij → geeft (v wordt f, 3.11)", "he → geeft")]),
    review([
      CH("Taylor ___ de huur op. (11.3: opzeggen)", ["zegt", "opzegt", "zeg"], 0, "Taylor gives notice.", ("Scheidbaar: Taylor zegt de huur op.", "Separable: zegt … op.")),
      CH("Ik ___ mijn kat meenemen. (11.5)", ["wil", "wilt", "willen"], 0, "I want to bring my cat.", ("ik wil (zonder t).", "ik wil.")),
      CH("€ 2.300 = … (3.10)", ["drieëntwintighonderd euro", "tweeduizend drie euro", "tweehonderddertig euro"], 0, None, ("2.300 = drieëntwintighonderd (of tweeduizend driehonderd).", "2,300.")),
      CH("Wanneer begint de huur? — Op 1 maart. Hoe zeg je 1-3? (2.10)", ["een maart", "januari drie", "drie januari"], 0, None, ("Eerst de dag, dan de maand: 1 maart.", "Day, then month.")),
      CH("___ kat mag mee. (11.9: mijn kat, hier)", ["Deze", "Dit"], 0, "This cat can come.", ("de kat → deze.", "de-word → deze."))]),
    say([("Ask how much the deposit is.", "Hoe hoog is de borg?"), ("Ask if pets are allowed.", "Mogen er huisdieren in het huis?"), ("Say you're giving notice on your rental.", "Ik zeg de huur op.")]),
  ])

# ---------------------------------------------------------------- 12.3
lessons["t12-03"] = dict(number="12.3", nl="Gas, water, licht en internet", en="Setting up energy, water and internet",
  goals=["Arrange energy, water and internet for a new home", "Give a meter reading: de meterstand doorgeven", "Use separable verbs: aansluiten, doorgeven, overstappen, aanvragen"],
  sections=[
    vocab([V("de energie", "energy · power", "duh ay-nur-KHEE"), V("de stroom", "electricity", "duh STROHM", "also: elektriciteit"), V("het gas", "gas (for heating/cooking)", "ut KHAHS"),
           V("de energieleverancier", "the energy company", "duh ay-nur-KHEE-lay-vuh-rahn-seer"), V("de meterstand", "the meter reading", "duh MAY-tur-stahnt"), V("doorgeven", "to pass on · to report", "DOHR-khay-vuh"),
           V("aansluiten", "to connect", "AAHN-slow-tuh"), V("overstappen", "to switch (supplier)", "OH-vur-stahp-puh"), V("aanvragen", "to apply for", "AAHN-vraah-khuh"),
           V("de rekening", "the bill", "duh RAY-kuh-ning"), V("het voorschot", "the advance payment", "ut VOHR-skhot"), V("de jaarafrekening", "the annual bill", "duh YAAHR-ahf-ray-kuh-ning")]),
    text("Bellen met de energieleverancier", "Calling the energy company", [
      L("Goedemorgen, u spreekt met Mila van Stroom & Co.", "Good morning, Mila from Stroom & Co speaking.", "Mila"),
      L("Hallo, ik ga verhuizen en ik wil stroom en gas aanvragen voor mijn nieuwe adres.", "Hello, I'm moving and I'd like to apply for electricity and gas at my new address.", "Taylor"),
      L("Prima. Wat is uw nieuwe adres en wanneer gaat u verhuizen?", "Fine. What's your new address and when are you moving?", "Mila"),
      L("Van Lieflandlaan 8 in Utrecht. Ik krijg de sleutel op 1 maart.", "Van Lieflandlaan 8 in Utrecht. I get the key on March 1.", "Taylor"),
      L("Geeft u op die dag de meterstanden door? Dan rekenen we alles goed af.", "Will you report the meter readings on that day? Then we'll settle everything correctly.", "Mila"),
      L("Ja, dat doe ik. Hoeveel is het voorschot per maand?", "Yes, I will. How much is the advance payment per month?", "Taylor"),
      L("Ongeveer 120 euro. Aan het eind van het jaar krijgt u een jaarafrekening.", "About 120 euros. At the end of the year you get an annual bill.", "Mila")],
      "The company name and amount are made up — prices change a lot. Water usually comes from the regional water company; you don't choose it."),
    info("Wat moet je regelen?", "What do you need to arrange?", paragraphs=[
      "Energie (stroom en gas): you choose a supplier yourself and can switch (overstappen). Some new homes have no gas, only electricity.",
      "Water: comes from the waterbedrijf of your region — you can't choose. Internet and TV: you choose a provider and book an installation (aansluiten).",
      "You usually pay a monthly voorschot (advance). Once a year you get a jaarafrekening: you get money back, or you pay extra.",
      "On moving day, write down or photograph the meter readings and doorgeven (report) them — then you only pay for what you used.",
      "Separable verbs (11.3): Ik geef de meterstand door. Ik sluit het internet aan. Ik stap over naar een andere leverancier."],
      examples=[("Ik geef de meterstand door.", "I'm reporting the meter reading."), ("Wanneer sluiten jullie het internet aan?", "When will you connect the internet?"), ("Wij stappen over naar een andere leverancier.", "We're switching to another supplier.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor belt de energieleverancier.", True, "Taylor calls the energy company.", "Ja, Taylor wil stroom en gas aanvragen.", "Yes."),
      TF("Taylor krijgt de sleutel op 1 april.", False, "Taylor gets the key on April 1.", "Nee, op 1 maart.", "No, March 1."),
      TF("Taylor moet de meterstanden doorgeven.", True, "Taylor has to report the meter readings.", "Ja, op de dag van de verhuizing.", "Yes, on moving day."),
      TF("Het voorschot is ongeveer 120 euro per maand.", True, "The advance is about 120 euros a month.", "Ja.", "Yes."),
      TF("Je kunt zelf je waterbedrijf kiezen.", False, "You can choose your water company yourself.", "Nee, water komt van het waterbedrijf in je regio.", "No, it's regional.")]),
    choice("Waar staat het stukje?", "Where does the little part go?", [
      CH(None, ["Ik geef morgen de meterstand door.", "Ik doorgeef morgen de meterstand.", "Ik geef door morgen de meterstand."], 0, None, ("door gaat naar het eind.", "door goes to the end.")),
      CH(None, ["De monteur sluit het internet aan.", "De monteur aansluit het internet.", "De monteur sluit aan het internet."], 0, None, ("aan gaat naar het eind.", "aan goes to the end.")),
      CH(None, ["Wij stappen in juni over.", "Wij overstappen in juni.", "Wij stappen over in juni."], 0, None, ("over aan het eind.", "over at the end.")),
      CH(None, ["Vraag jij de stroom aan?", "Aanvraag jij de stroom?", "Vraag aan jij de stroom?"], 0, None, ("Vraag … aan, ook in een vraag.", "Also in a question."))]),
    conj([("Ik ___ de meterstand ___. (doorgeven)", "doorgeven", "geef door", "I report the meter reading.", "ik geef … door", "geef … door"),
          ("Wanneer ___ jullie ons ___? (aansluiten)", "aansluiten", "sluiten aan", "When are you connecting us?", "jullie sluiten … aan", "sluiten … aan"),
          ("Mijn buren ___ volgende maand ___. (overstappen)", "overstappen", "stappen over", "My neighbors are switching next month.", "zij stappen … over", "stappen … over")]),
    review([
      CH("Ik krijg de sleutel ___ 1 maart. (7.10)", ["op", "om", "in"], 0, "I get the key on March 1.", ("Een datum: op.", "A date: op.")),
      CH("Hoeveel kost het ___ maand? (3.10)", ["per", "op", "voor"], 0, "How much is it per month?", ("per maand.", "per month.")),
      CH("Goedemorgen, u ___ met Mila. (11.13)", ["spreekt", "spreek", "spreken"], 0, "Good morning, Mila speaking.", ("u spreekt.", "u spreekt.")),
      CH("Je belt een bedrijf. Je zegt: (5.8)", ["Kunt u mij helpen?", "Kun jij mij helpen, joh?"], 0, None, ("Netjes: u.", "Polite: u.")),
      CH("De rekening is € 120,50. Je zegt: (4.10)", ["honderdtwintig euro vijftig", "twaalf euro vijftig", "honderdtwintig komma vijftig cent"], 0, None, ("€ 120,50 = honderdtwintig euro vijftig.", "€120.50."))]),
    say([("Say you'd like to apply for electricity and gas.", "Ik wil stroom en gas aanvragen."), ("Say you'll report the meter reading.", "Ik geef de meterstand door."),
         ("Ask how much the advance payment is.", "Hoeveel is het voorschot per maand?")]),
  ])

# ---------------------------------------------------------------- 12.4
lessons["t12-04"] = dict(number="12.4", nl="Staan, liggen, zitten, hangen", en="Position verbs: where things are and where you put them",
  goals=["Say where something is: staan (upright), liggen (flat), zitten (inside), hangen", "Say where you put something: zetten, leggen, hangen, stoppen", "Describe a room"],
  sections=[
    vocab([V("staan", "to stand (upright things)", "STAAHN"), V("liggen", "to lie (flat things)", "LIKH-khuh"), V("zitten", "to sit · to be inside", "ZIT-tuh"), V("hangen", "to hang", "HAHNG-uh"),
           V("zetten", "to put (upright)", "ZET-tuh"), V("leggen", "to put (flat)", "LEKH-khuh"), V("stoppen in", "to put into", "STOP-puh in"),
           V("de verhuisdoos", "the moving box", "duh vur-HOWS-dohs"), V("het schilderij", "the painting", "ut skhil-duh-REY"), V("de plank", "the shelf", "duh PLAHNK"),
           V("het kussen", "the cushion · pillow", "ut KUHS-suh"), V("de la", "the drawer", "duh LAAH")]),
    info("Staat het, ligt het of hangt het?", "Does it stand, lie or hang?", tableNl=True, table=[
      ["waar is het? (positie)", "waar zet je het neer? (beweging)", "voorbeeld"], ["staan", "zetten", "De lamp staat op de tafel. Ik zet de lamp op de tafel."],
      ["liggen", "leggen", "Het boek ligt op de bank. Ik leg het boek op de bank."], ["hangen", "hangen", "Het schilderij hangt aan de muur. Ik hang het aan de muur."],
      ["zitten", "stoppen", "De sleutels zitten in mijn tas. Ik stop ze in mijn tas."]], paragraphs=[
      "English says 'is' almost everywhere: 'The book is on the couch.' Dutch chooses a verb by shape: tall/upright things staan (a bottle, a lamp, a chair, a house!), flat things liggen (a phone, a book flat on the table, a rug), things inside something zitten (keys in a bag, milk in the fridge), and things on a wall or hook hangen.",
      "You already know staan and liggen from 3.12. New: the PUT verbs. zetten goes with staan, leggen with liggen. Don't mix them: Ik leg de fles neer? — no: Ik zet de fles neer.",
      "Waar is …? is always fine to ASK. But in the answer, Dutch people almost always use staan/liggen/zitten/hangen."],
      examples=[("De verhuisdozen staan in de gang.", "The moving boxes are in the hall."), ("Leg de kussens maar op de bank.", "Just put the cushions on the couch."), ("Het geld zit in de la.", "The money is in the drawer.")]),
    text("Uitpakken", "Unpacking", [
      L("Waar moet deze lamp?", "Where does this lamp go?", "Mirte"), L("Zet hem maar naast de bank.", "Just put it next to the couch.", "Taylor"),
      L("En het schilderij van je oma?", "And your grandma's painting?", "Mirte"), L("Dat hang ik morgen aan de muur. Leg het nu maar op het bed.", "I'll hang it on the wall tomorrow. Just put it on the bed for now.", "Taylor"),
      L("Er ligt een sleutel op de vloer!", "There's a key on the floor!", "Mirte"), L("O, die is van de berging. Stop hem maar in de la.", "Oh, that's for the storage room. Just put it in the drawer.", "Taylor"),
      L("Waar staat de koffie eigenlijk?", "Where's the coffee, actually?", "Mirte"), L("Die zit nog in een doos … ergens.", "It's still in a box … somewhere.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De lamp komt naast de bank.", True, "The lamp goes next to the couch.", "Ja: Zet hem naast de bank.", "Yes."),
      TF("Het schilderij hangt al aan de muur.", False, "The painting is already on the wall.", "Nee, het ligt op het bed. Morgen hangt Taylor het op.", "No, it's on the bed for now."),
      TF("De sleutel is van de berging.", True, "The key is for the storage room.", "Ja.", "Yes."),
      TF("De koffie staat in de keuken.", False, "The coffee is in the kitchen.", "Nee, de koffie zit nog in een doos.", "No, it's still in a box.")]),
    choice("Welk werkwoord past?", "Which verb fits?", [
      CH("De fles melk ___ in de koelkast.", ["staat", "ligt", "hangt"], 0, "The bottle of milk is in the fridge.", ("Een fles staat (rechtop).", "A bottle stands.")),
      CH("Mijn telefoon ___ op de tafel.", ["ligt", "staat", "zit"], 0, "My phone is on the table.", ("Plat: liggen.", "Flat: liggen.")),
      CH("Mijn jas ___ aan de kapstok.", ["hangt", "ligt", "staat"], 0, "My coat is on the coat rack.", ("Aan een haak: hangen.", "On a hook: hangen.")),
      CH("De sleutels ___ in mijn broekzak.", ["zitten", "liggen", "staan"], 0, "The keys are in my pocket.", ("Erin: zitten.", "Inside: zitten.")),
      CH("Wil jij de borden op tafel ___?", ["zetten", "leggen", "hangen"], 0, "Will you put the plates on the table?", ("Borden zet je op tafel (zoals 4.5).", "You 'zetten' plates.")),
      CH("Ik ___ de krant op de bank.", ["leg", "zet", "hang"], 0, "I put the newspaper on the couch.", ("Plat neerleggen: leggen.", "Flat: leggen."))]),
    order([(["zet", "de", "lamp", "naast", "de", "bank"], "Zet de lamp naast de bank.", "Put the lamp next to the couch."),
           (["het", "boek", "ligt", "op", "de", "plank"], "Het boek ligt op de plank.", "The book is on the shelf."),
           (["de", "foto", "hangt", "aan", "de", "muur"], "De foto hangt aan de muur.", "The photo is on the wall.")]),
    review([
      CH("Zet de lamp ___ de bank. (7.6: next to)", ["naast", "onder", "tussen"], 0, None, ("naast = next to.", "next to.")),
      CH("De bank, de tafel en de kast zijn … (3.5)", ["meubels", "kamers", "dozen"], 0, None, ("meubels = furniture.", "furniture.")),
      CH("___ lamp is mooi. (11.9: de lamp, hier)", ["Deze", "Dit", "Die"], 0, None, ("de lamp hier → deze.", "deze.")),
      CH("Leg het boek ___ op het bed. (11.6: softens a command)", ["maar", "niet", "geen"], 0, "Just put the book on the bed.", ("maar maakt een opdracht vriendelijker.", "maar softens it.")),
      CH("Het schilderij is van mijn oma. Het is … schilderij. (7.12)", ["haar", "zijn", "hun"], 0, None, ("van oma → haar.", "her."))]),
    say([("Say the lamp is on the table.", "De lamp staat op de tafel."), ("Tell someone to put the book on the shelf.", "Leg het boek maar op de plank."), ("Say your keys are in your bag.", "Mijn sleutels zitten in mijn tas.")]),
  ])

# ---------------------------------------------------------------- 12.5
lessons["t12-05"] = dict(number="12.5", nl="Er is een bakker om de hoek", en="Er is / er zijn: what's in the neighborhood",
  goals=["Use er is / er zijn to say what there is", "Use er staat / er ligt / er zit like a native", "Describe your neighborhood"],
  sections=[
    vocab([V("de buurt", "the neighborhood", "duh BUURT"), V("de wijk", "the district", "duh WEIK"), V("om de hoek", "around the corner", "om duh HOOK"),
           V("de bushalte", "the bus stop", "duh BUHS-hahl-tuh"), V("de speeltuin", "the playground", "duh SPAYL-town"), V("het winkelcentrum", "the shopping center", "ut VIN-kul-sen-truhm"),
           V("de huisartsenpraktijk", "the GP practice", "duh hows-AHRT-suh-prahk-teik"), V("de bibliotheek", "the library", "duh bee-blee-oh-TAYK"), V("vlakbij", "nearby", "vlahk-BEY"),
           V("ver weg", "far away", "VER WEKH"), V("de fietsenstalling", "the bike parking", "duh FEET-suh-stahl-ling"), V("rustig", "quiet", "RUHS-tukh")]),
    info("Er is, er zijn", "There is, there are", paragraphs=[
      "er is + one thing, er zijn + more things: Er is een bakker om de hoek. Er zijn drie scholen in de wijk.",
      "Dutch often uses the position verbs from 12.4 instead of is: Er staat een kerk op het plein. Er ligt een park achter de school. Er zit een kat in de boom.",
      "In a question er moves behind the verb: Is er een supermarkt in de buurt? Zijn er veel winkels?",
      "Starting with a place (11.2)? Verb second, er right after it: In onze straat is er een bakker — or shorter and more common: In onze straat zit een bakker."],
      examples=[("Is er een apotheek in de buurt?", "Is there a pharmacy nearby?"), ("Er zijn veel fietsenstallingen bij het station.", "There's lots of bike parking at the station."), ("Er ligt een mooi park vlakbij.", "There's a nice park nearby.")]),
    text("Een nieuwe buurt", "A new neighborhood", [
      L("Hoe is je nieuwe buurt?", "How's your new neighborhood?", "Ravi"),
      L("Heel fijn! Er is een bakker om de hoek en er zit een supermarkt in het winkelcentrum.", "Really nice! There's a bakery around the corner and a supermarket in the shopping center.", "Taylor"),
      L("Is er ook een huisarts?", "Is there a GP too?", "Ravi"),
      L("Ja, er is een huisartsenpraktijk vlakbij. Ik moet me daar nog inschrijven.", "Yes, there's a GP practice nearby. I still have to register there.", "Taylor"),
      L("En voor de kinderen van de buren?", "And for the neighbors' kids?", "Ravi"),
      L("Er zijn twee speeltuinen en er ligt een groot park achter ons huis.", "There are two playgrounds and there's a big park behind our house.", "Taylor"),
      L("Is het druk?", "Is it busy?", "Ravi"),
      L("Nee, het is rustig. Alleen bij de bushalte staan 's ochtends veel mensen.", "No, it's quiet. Only at the bus stop there are a lot of people in the morning.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Er is een bakker om de hoek.", True, "There's a bakery around the corner.", "Ja.", "Yes."),
      TF("Taylor staat al ingeschreven bij de huisarts.", False, "Taylor is already registered with the GP.", "Nee, dat moet nog.", "No, not yet."),
      TF("Er is één speeltuin.", False, "There's one playground.", "Nee, er zijn er twee.", "No, two."),
      TF("Achter het huis ligt een park.", True, "There's a park behind the house.", "Ja, een groot park.", "Yes, a big park."),
      TF("De buurt is heel druk.", False, "The neighborhood is very busy.", "Nee, het is rustig.", "No, it's quiet.")]),
    choice("Is of zijn? Staat, ligt of zit?", "Is or are? Stands, lies or sits?", [
      CH("Er ___ een apotheek naast de bakker.", ["is", "zijn"], 0, None, ("Eén apotheek: er is.", "One: er is.")),
      CH("Er ___ veel fietsen bij het station.", ["is", "zijn"], 1, None, ("Veel fietsen: er zijn.", "Many: er zijn.")),
      CH("Er ___ een grote kerk op het plein.", ["staat", "ligt", "zit"], 0, "There's a big church on the square.", ("Een gebouw staat.", "Buildings stand.")),
      CH("Er ___ een kat in de boom!", ["zit", "staat", "ligt"], 0, "There's a cat in the tree!", ("Een dier zit erin.", "zitten.")),
      CH("___ er een bushalte in de buurt?", ["Is", "Er is", "Zijn"], 0, "Is there a bus stop nearby?", ("Vraag: Is er …?", "Question: Is er …?")),
      CH("Er ___ een park achter de school.", ["ligt", "zit", "hangt"], 0, "There's a park behind the school.", ("Een park ligt.", "Parks lie."))]),
    order([(["is", "er", "een", "supermarkt", "in", "de", "buurt"], "Is er een supermarkt in de buurt?", "Is there a supermarket nearby?"),
           (["er", "zijn", "twee", "speeltuinen"], "Er zijn twee speeltuinen.", "There are two playgrounds."),
           (["om", "de", "hoek", "is", "een", "bakker"], ["Om de hoek is een bakker.", "Om de hoek is er een bakker."], "There's a bakery around the corner.")]),
    review([
      CH("Er is een bakker, ___ geen slager. (3.8)", ["maar", "want", "dus"], 0, "There's a bakery, but no butcher.", ("maar = but.", "but.")),
      CH("Is er een supermarkt? — Nee, er is ___ supermarkt. (8.9)", ["geen", "niet"], 0, None, ("een → geen.", "een → geen.")),
      CH("Ik woon ___ de tweede verdieping. (3.9)", ["op", "in", "aan"], 0, None, ("op de verdieping.", "op.")),
      CH("Ik moet me nog ___. (8.6: zich inschrijven)", ["inschrijven", "inschrijf", "schrijf in"], 0, "I still have to register.", ("moet + heel werkwoord aan het eind.", "Infinitive at the end.")),
      CH("De buurt is niet druk. Hij is … (3.10)", ["rustig", "groot", "duur"], 0, None, ("druk ↔ rustig.", "busy ↔ quiet."))]),
    say([("Ask if there's a GP nearby.", "Is er een huisarts in de buurt?"), ("Say there's a bakery around the corner.", "Er is een bakker om de hoek."), ("Describe one thing in your street.", "In mijn straat staat een grote boom.")]),
  ])

# ---------------------------------------------------------------- 12.6
lessons["t12-06"] = dict(number="12.6", nl="Afval scheiden", en="Sorting your trash",
  goals=["Know the main kinds of waste: gft (bio), papier, glas, kca, textiel, restafval — and where pmd goes", "Read a simple waste calendar", "Use mogen/moeten for rules: Dat mag in de papierbak"],
  sections=[
    vocab([V("het afval", "the trash · waste", "ut AH-fahl"), V("scheiden", "to separate", "SKHEY-duh"), V("het gft", "vegetable, fruit and garden waste", "ut khay-ef-TAY", "groente-, fruit- en tuinafval"),
           V("het pmd", "plastic, metal packaging and drink cartons", "ut pay-em-DAY"), V("het restafval", "the rest (general waste)", "ut REST-ah-fahl"), V("de glasbak", "the bottle bank", "duh KHLAHS-bahk"),
           V("het oud papier", "waste paper", "ut OWT pah-PEER"), V("het kca", "small chemical waste (batteries, paint …)", "ut kah-say-AH", "klein chemisch afval"), V("het textiel", "textiles · old clothes", "ut tek-STEEL"), V("de container", "the (wheelie) bin · container", "duh kon-TAY-nur"),
           V("de afvalkalender", "the waste calendar", "duh AH-fahl-kah-len-dur"), V("ophalen", "to collect · to pick up", "OP-haah-luh"), V("het grofvuil", "bulky waste", "ut KHROF-vowl", "old furniture, a mattress …")]),
    info("Wat gaat waar?", "What goes where?", tableNl=True, table=[
      ["afval", "voorbeelden", "waar?"], ["gft", "schillen, koffiedik, theezakjes, gras", "groene container"],
      ["papier en karton", "kranten, dozen (plat!)", "papiercontainer"], ["glas", "potten en flessen (geen statiegeld)", "glasbak in de straat"],
      ["kca (klein chemisch afval)", "batterijen, verf, spuitbussen, oude medicijnen", "kca-box of milieustraat — nooit bij het restafval"],
      ["textiel", "oude kleren, schoenen", "textielcontainer"],
      ["restafval", "wat overblijft: luiers, kauwgom; in Groningen ook plastic, blik en pakken", "grijze container of ondergrondse container"]], paragraphs=[
      "Every gemeente (municipality) has its own rules — even the colors of the bins differ. This table follows the gemeente Groningen: you separate gft (people often say bio), paper, glass, kca and the rest.",
      "pmd = plastic, metal packaging and drink cartons (pak melk, blikje). Some cities collect it separately. In Groningen it goes in with the restafval: a sorting factory takes it out later (nascheiding). Check the website or app of your gemeente — the afvalkalender also shows which bin is collected on which day.",
      "kca = klein chemisch afval (small chemical waste): batteries, paint, spray cans, old medicine. It's dangerous for the environment, so it never goes in the restafval. Batteries can also go in the battery box at the supermarket.",
      "Bulky waste (grofvuil) like an old couch: bring it to the milieustraat (recycling center) or make an appointment to have it collected.",
      "Rules with mogen/moeten (11.5): Glas mag niet bij het restafval. Dozen moet je plat maken."],
      examples=[("Waar moet dit pak melk heen?", "Where does this milk carton go?"), ("Dat mag bij het pmd.", "That can go with the pmd."), ("Dinsdag halen ze het papier op.", "On Tuesday they collect the paper.")]),
    text("Eerste week in het nieuwe huis", "First week in the new house", [
      L("Sorry, mag ik iets vragen? Wanneer halen ze de groene container op?", "Sorry, may I ask something? When do they collect the green bin?", "Taylor"),
      L("Elke maandag. De grijze is om de week, op donderdag.", "Every Monday. The gray one every other week, on Thursday.", "buurman Henk"),
      L("En waar laat ik deze flessen?", "And where do I put these bottles?", "Taylor"),
      L("In de glasbak, bij de supermarkt. Maar statiegeldflessen breng je terug naar de winkel.", "In the bottle bank at the supermarket. But deposit bottles you take back to the store.", "buurman Henk"),
      L("Dank je! En de dozen van de verhuizing?", "Thanks! And the boxes from the move?", "Taylor"),
      L("Plat maken en bij het papier. Of zet ze op Marktplaats, verhuisdozen zijn populair!", "Flatten them and put them with the paper. Or put them on Marktplaats — moving boxes are popular!", "buurman Henk")],
      "Collection days are made up — every street has its own calendar."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De groene container gaat elke maandag.", True, "The green bin goes every Monday.", "Ja, elke maandag.", "Yes."),
      TF("De grijze container gaat elke week.", False, "The gray bin goes every week.", "Nee, om de week.", "No, every other week."),
      TF("Glazen flessen gaan in de glasbak.", True, "Glass bottles go in the bottle bank.", "Ja, bij de supermarkt.", "Yes."),
      TF("Statiegeldflessen gaan ook in de glasbak.", False, "Deposit bottles also go in the bottle bank.", "Nee, die breng je terug naar de winkel.", "No, back to the store."),
      TF("Henk zegt: gooi de dozen bij het restafval.", False, "Henk says: throw the boxes in the general waste.", "Nee: plat maken en bij het papier.", "No: flatten them, paper.")]),
    choice("Waar gaat het heen?", "Where does it go?", [
      CH("een bananenschil", ["gft", "papier", "glas"], 0, "a banana peel", ("Fruit → gft.", "Fruit → gft.")),
      CH("een lege pot pindakaas (glas)", ["glasbak", "gft", "textiel"], 0, "an empty jar of peanut butter (glass)", ("Glas → glasbak.", "Glass.")),
      CH("een oude krant", ["papier", "pmd", "restafval"], 0, "an old newspaper", ("Krant → papier.", "Paper.")),
      CH("een oude trui", ["textiel", "gft", "glasbak"], 0, "an old sweater", ("Kleren → textiel.", "Clothes → textiel.")),
      CH("een oude bank (meubel)", ["grofvuil", "restafval", "papier"], 0, "an old couch", ("Groot → grofvuil / milieustraat.", "Bulky waste.")),
      CH("een luier", ["restafval", "gft", "papier"], 0, "a diaper", ("Luiers → restafval.", "General waste.")),
      CH("een lege batterij", ["kca", "restafval", "glasbak"], 0, "a dead battery", ("Batterijen = klein chemisch afval.", "Small chemical waste.")),
      CH("een leeg pak melk, in Groningen", ["restafval", "papier", "gft"], 0, "an empty milk carton, in Groningen", ("In Groningen: pmd bij het restafval (nascheiding).", "In Groningen pmd goes with the rest."))]),
    order([(["glas", "mag", "niet", "bij", "het", "restafval"], "Glas mag niet bij het restafval.", "Glass can't go with general waste."),
           (["dozen", "moet", "je", "plat", "maken"], "Dozen moet je plat maken.", "You have to flatten boxes."),
           (["wanneer", "halen", "ze", "het", "papier", "op"], "Wanneer halen ze het papier op?", "When do they collect the paper?")]),
    review([
      CH("Om de week = … (11.7)", ["every other week", "every week", "once a month"], 0, None, ("om de week = elke twee weken.", "every other week.")),
      CH("Ze ___ de container op. (11.3: ophalen)", ["halen", "ophalen", "haalt"], 0, None, ("zij halen … op.", "halen … op.")),
      CH("Henk is de man naast Taylor. Hij is de … (3.4)", ["buurman", "buurvrouw", "huisbaas"], 0, None, ("man → buurman.", "neighbor (male).")),
      CH("Mag ik iets ___? (2.7)", ["vragen", "vraag", "vraagt"], 0, None, ("mag + heel werkwoord.", "Infinitive.")),
      CH("Elke maandag ___ de groene container. (11.2)", ["gaat", "de groene container gaat"], 0, None, ("Werkwoord op plaats 2.", "Verb second."))]),
    say([("Ask when the paper is collected.", "Wanneer halen ze het papier op?"), ("Ask where this bottle goes.", "Waar moet deze fles heen?"), ("Say glass can't go in the general waste.", "Glas mag niet bij het restafval.")]),
  ])

# ---------------------------------------------------------------- 12.7
lessons["t12-07"] = dict(number="12.7", nl="Er is iets kapot", en="Something is broken — calling the landlord",
  goals=["Describe a problem in the house: lekken, doet het niet, kapot, verstopt", "Call or e-mail the landlord politely", "Who pays? Small repairs are often for the tenant, big ones for the landlord"],
  sections=[
    vocab([V("kapot", "broken", "kah-POT"), V("Het doet het niet.", "It doesn't work.", "ut DOOT ut NEET"), V("lekken", "to leak", "LEK-kuh"), V("verstopt", "blocked · clogged", "vur-STOPT"),
           V("de verwarming", "the heating", "duh vur-VAHR-ming"), V("de cv-ketel", "the boiler (central heating)", "duh say-VAY-kay-tul"), V("de kraan", "the faucet", "duh KRAAHN"),
           V("de monteur", "the repair person · technician", "duh mon-TUR"), V("repareren", "to repair", "ray-pah-RAY-ruh"), V("de storing", "the malfunction · outage", "duh STOH-ring"),
           V("het lampje", "the little light", "ut LAHMP-yuh"), V("zo snel mogelijk", "as soon as possible", "zoh SNEL MOH-khuh-luk")]),
    text("Geen warm water", "No hot water", [
      L("Goedemiddag, met Taylor Brooks van de Van Lieflandlaan 8.", "Good afternoon, Taylor Brooks from Van Lieflandlaan 8.", "Taylor"),
      L("Ik bel omdat de cv-ketel het niet doet. Ik heb geen warm water en de verwarming is koud.", "I'm calling because the boiler isn't working. I have no hot water and the heating is cold.", "Taylor"),
      L("Vervelend! Ziet u een lampje op de ketel?", "How annoying! Do you see a light on the boiler?", "verhuurder"),
      L("Ja, er knippert een rood lampje.", "Yes, a red light is blinking.", "Taylor"),
      L("Dan is er een storing. Ik stuur morgenochtend een monteur.", "Then there's a malfunction. I'll send a technician tomorrow morning.", "verhuurder"),
      L("Hoe laat komt de monteur ongeveer?", "About what time is the technician coming?", "Taylor"),
      L("Tussen acht en twaalf uur. U hoeft zelf niets te betalen, dat doen wij.", "Between eight and twelve. You don't pay anything yourself; we take care of that.", "verhuurder"),
      L("Fijn, dank u wel. En de kraan in de badkamer lekt ook een beetje.", "Great, thank you. And the faucet in the bathroom leaks a little too.", "Taylor"),
      L("Dat is klein onderhoud. Een nieuw rubbertje kunt u zelf kopen.", "That's minor maintenance. You can buy a new washer yourself.", "verhuurder")]),
    info("Wie betaalt?", "Who pays?", paragraphs=[
      "The landlord (verhuurder) pays for big repairs: the boiler, the roof, leaking pipes in the wall.",
      "The tenant (huurder) pays for small, everyday repairs (klein onderhoud): a new washer in a faucet, a light bulb, a blocked sink you caused. Your contract or the landlord's list tells you exactly. The government's website rijksoverheid.nl has the full list.",
      "Describing a problem: X doet het niet · X is kapot · X lekt · X is verstopt. Start with who you are and your address, then the problem, then ask: Wanneer kan iemand komen?",
      "Review (11.4, 12-hour help): tussen acht en twaalf uur = between 8 a.m. and noon."],
      examples=[("De wc is verstopt.", "The toilet is blocked."), ("De douche lekt.", "The shower is leaking."), ("Wanneer kan de monteur komen?", "When can the technician come?")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft geen warm water.", True, "Taylor has no hot water.", "Ja, de cv-ketel doet het niet.", "Yes."),
      TF("Er knippert een groen lampje.", False, "A green light is blinking.", "Nee, een rood lampje.", "No, a red one."),
      TF("De monteur komt vanavond.", False, "The technician is coming tonight.", "Nee, morgenochtend tussen acht en twaalf.", "No, tomorrow morning."),
      TF("Taylor moet de monteur betalen.", False, "Taylor has to pay the technician.", "Nee, de verhuurder betaalt.", "No, the landlord pays."),
      TF("Een rubbertje voor de kraan koopt Taylor zelf.", True, "Taylor buys a washer for the faucet themselves.", "Ja, dat is klein onderhoud.", "Yes, minor maintenance.")]),
    choice("Wat is het probleem?", "What's the problem?", [
      CH("Er komt water onder de wasmachine vandaan. De wasmachine …", ["lekt", "is verstopt", "is koud"], 0, None, ("Water eruit = lekken.", "Leaking.")),
      CH("Het water in de gootsteen gaat niet weg. De gootsteen is …", ["verstopt", "kapot", "lek"], 0, None, ("Water blijft staan = verstopt.", "Clogged.")),
      CH("Je drukt op de knop, maar er gebeurt niets. De lamp …", ["doet het niet", "lekt", "is verstopt"], 0, None, ("Het doet het niet = it doesn't work.", "It doesn't work.")),
      CH("Wie betaalt een nieuw dak?", ["de verhuurder", "de huurder", "de buren"], 0, None, ("Groot onderhoud: de verhuurder.", "Big repairs: landlord.")),
      CH("Wie betaalt een nieuwe lamp in de gang van je huis?", ["de huurder", "de verhuurder", "de gemeente"], 0, None, ("Klein onderhoud: de huurder.", "Small repairs: tenant."))]),
    order([(["de", "verwarming", "doet", "het", "niet"], "De verwarming doet het niet.", "The heating doesn't work."),
           (["wanneer", "kan", "de", "monteur", "komen"], "Wanneer kan de monteur komen?", "When can the technician come?"),
           (["ik", "bel", "over", "de", "cv-ketel"], "Ik bel over de cv-ketel.", "I'm calling about the boiler.")]),
    review([
      CH("Goedemiddag, ___ Taylor. (1.1 / 11.13)", ["met", "van", "ben"], 0, "Good afternoon, Taylor speaking.", ("Aan de telefoon: met + naam.", "On the phone: met + name.")),
      CH("Tussen acht en twaalf uur = … (11.4)", ["8 a.m. – noon", "8 p.m. – midnight", "8 – 12 minutes"], 0, None, ("'s ochtends tot twaalf uur.", "Morning until noon.")),
      CH("De monteur ___ morgen. (11.2: Morgen …)", ["Morgen komt de monteur.", "Morgen de monteur komt."], 0, None, ("Werkwoord op plaats 2.", "Verb second.")),
      CH("Kunt u ___ zo snel mogelijk helpen? (5.8)", ["mij", "ik", "mijn"], 0, None, ("helpen + mij.", "help me.")),
      CH("De kraan lekt ___ beetje.", ["een", "de", "het"], 0, None, ("een beetje = a little.", "a little."))]),
    say([("Introduce yourself on the phone with your name and address.", "Goedemiddag, met … van de …straat …"), ("Say the heating doesn't work.", "De verwarming doet het niet."),
         ("Ask when someone can come.", "Wanneer kan er iemand komen?")]),
  ])

# ---------------------------------------------------------------- 12.8
lessons["t12-08"] = dict(number="12.8", nl="Waar is mijn fietssleutel?", en="Prepositions of place",
  goals=["Use op, in, onder, naast, tussen, achter, voor, boven, bij, tegenover", "Combine them with the position verbs from 12.4", "Find things in a house and on the street"],
  sections=[
    vocab([V("op", "on", "OP"), V("in", "in", "IN"), V("onder", "under", "ON-dur"), V("boven", "above", "BOH-vuh"), V("naast", "next to", "NAAHST"),
           V("tussen", "between", "TUHS-suh"), V("achter", "behind", "AHKH-tur"), V("voor", "in front of", "VOHR"), V("tegenover", "opposite · across from", "TAY-khun-oh-vur"),
           V("bij", "at · near", "BEY"), V("in de hoek", "in the corner", "in duh HOOK"), V("de fietssleutel", "the bike key", "duh FEETS-sleu-tul")]),
    info("Op, in, onder …", "On, in, under …", paragraphs=[
      "You met many of these in 7.6. Here they are all together, with the verbs from 12.4: De sleutel ligt ONDER de mat. De fiets staat ACHTER het huis. De klok hangt BOVEN de deur.",
      "Watch out: voor = in front of (De auto staat voor het huis). Before a time it means 'before' or 'for' — context helps.",
      "bij = at someone's place or near something: Ik ben bij de bakker. Ik woon bij het station.",
      "tegenover = across from: De apotheek is tegenover de school.",
      "A Dutch thing: the bike key! Most Dutch bikes have a ring lock (ringslot) with a little key — easy to lose."],
      examples=[("De fietssleutel ligt onder de krant.", "The bike key is under the newspaper."), ("De apotheek zit tegenover de school.", "The pharmacy is across from the school."), ("De bank staat tussen de kast en het raam.", "The couch is between the cabinet and the window.")]),
    text("Kwijt!", "Lost!", [
      L("Ik ben mijn fietssleutel kwijt. Heb jij hem gezien?", "I've lost my bike key. Have you seen it?", "Taylor"),
      L("Ligt hij niet op de tafel in de gang?", "Isn't it on the table in the hall?", "Sam"),
      L("Nee. Ook niet in mijn jas en niet in mijn tas.", "No. Not in my coat and not in my bag either.", "Taylor"),
      L("Kijk eens onder de bank. Daar ligt altijd alles.", "Have a look under the couch. Everything always ends up there.", "Sam"),
      L("Niets … wacht! Hij ligt achter het kussen!", "Nothing … wait! It's behind the cushion!", "Taylor"),
      L("Hang hem voortaan aan het haakje naast de deur.", "From now on, hang it on the little hook next to the door.", "Sam")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor is de autosleutel kwijt.", False, "Taylor has lost the car key.", "Nee, de fietssleutel.", "No, the bike key."),
      TF("De sleutel ligt op de tafel in de gang.", False, "The key is on the table in the hall.", "Nee, daar ligt hij niet.", "No."),
      TF("De sleutel ligt achter het kussen.", True, "The key is behind the cushion.", "Ja!", "Yes!"),
      TF("Sam zegt: hang de sleutel naast de deur.", True, "Sam says: hang the key next to the door.", "Ja, aan het haakje.", "Yes, on the hook.")]),
    choice("Welk woord past?", "Which word fits?", [
      CH("De kat slaapt ___ het bed. (under)", ["onder", "boven", "tussen"], 0, None, ("under = onder.", "onder.")),
      CH("De lamp hangt ___ de tafel. (above)", ["boven", "onder", "achter"], 0, None, ("above = boven.", "boven.")),
      CH("De supermarkt is ___ het station. (across from)", ["tegenover", "tussen", "in"], 0, None, ("across from = tegenover.", "tegenover.")),
      CH("De fiets staat ___ het huis, in de tuin. (behind)", ["achter", "voor", "op"], 0, None, ("behind = achter.", "achter.")),
      CH("Ik ben vanavond ___ mijn vriendin. (at her place)", ["bij", "op", "in"], 0, None, ("bij iemand = at someone's place.", "bij.")),
      CH("De stoel staat ___ de tafel en de kast. (between)", ["tussen", "naast", "boven"], 0, None, ("between = tussen.", "tussen."))]),
    order([(["de", "sleutel", "ligt", "onder", "de", "mat"], "De sleutel ligt onder de mat.", "The key is under the mat."),
           (["de", "apotheek", "is", "tegenover", "de", "school"], "De apotheek is tegenover de school.", "The pharmacy is across from the school."),
           (["hang", "je", "jas", "aan", "de", "kapstok"], "Hang je jas aan de kapstok.", "Hang your coat on the coat rack.")]),
    review([
      CH("De sleutel ___ achter het kussen. (12.4)", ["ligt", "staat", "hangt"], 0, None, ("Een sleutel ligt.", "A key lies.")),
      CH("Ik ben mijn sleutel ___. (3.12)", ["kwijt", "vergeten thuis", "weg gaan"], 0, "I've lost my key.", ("kwijt zijn = to have lost.", "kwijt.")),
      CH("Ligt hij niet in de gang? — Nee, ook ___ in mijn tas. (8.9)", ["niet", "geen"], 0, None, ("niet + plaats.", "niet.")),
      CH("Kijk ___ onder de bank. (softener)", ["eens", "geen", "al"], 0, "Have a look under the couch.", ("eens maakt het vriendelijk.", "softener.")),
      CH("___ is de sleutel?", ["Waar", "Wie", "Wat"], 0, None, ("Plaats → waar.", "Where."))]),
    say([("Say your bike key is under the newspaper.", "Mijn fietssleutel ligt onder de krant."), ("Say what's across from your house.", "Tegenover mijn huis is een …"), ("Ask where the keys are.", "Waar liggen de sleutels?")]),
  ])

# ---------------------------------------------------------------- 12.9
lessons["t12-09"] = dict(number="12.9", nl="De buren", en="The neighbors",
  goals=["Have small talk with neighbors and accept a parcel for them", "Ask something friendly vs. make a complaint", "Use zou je … kunnen? / Zou u … willen? for polite requests"],
  sections=[
    vocab([V("de buurman · de buurvrouw", "the neighbor (m · f)", "duh BUUR-mahn · duh BUUR-vrow"), V("het pakketje", "the parcel", "ut pah-KET-yuh"), V("aannemen", "to accept · to take in", "AAHN-nay-muh"),
           V("de overlast", "the nuisance", "duh OH-vur-lahst"), V("het lawaai", "the noise", "ut lah-VAAHY"), V("klagen", "to complain", "KLAAH-khuh"),
           V("Zou je … kunnen?", "Could you …?", "ZOW yuh … KUHN-nuh"), V("Zou u … willen?", "Would you …? (polite)", "ZOW uu … VIL-luh"), V("zachter", "more quietly · softer", "ZAHKH-tur"),
           V("het feestje", "the party", "ut FAYST-yuh"), V("de verjaardag", "the birthday", "duh vur-YAAHR-dahkh"), V("Gefeliciteerd!", "Congratulations! · Happy birthday!", "khuh-fay-lee-see-TAYRT")]),
    text("Drie keer de buren", "The neighbors, three times", [
      L("Hoi, ik ben Taylor, uw nieuwe buur. Ik heb een pakketje voor u aangenomen.", "Hi, I'm Taylor, your new neighbor. I took in a parcel for you.", "Taylor"),
      L("O, wat aardig! Zeg maar je, hoor. Ik ben Joke.", "Oh, how kind! Call me 'je'. I'm Joke.", "Joke"),
      L("Joke, zaterdag geef ik een feestje voor mijn verjaardag. Het kan iets later worden. Je bent ook welkom!", "Joke, on Saturday I'm having a party for my birthday. It may go a bit late. You're welcome too!", "Taylor"),
      L("Leuk! Gefeliciteerd alvast.", "Nice! Happy birthday in advance.", "Joke"),
      L("—", "—"),
      L("Goedenavond. Sorry dat ik stoor. Het is half één … zou je de muziek iets zachter kunnen zetten?", "Good evening. Sorry to bother you. It's half past twelve … could you turn the music down a bit?", "buurman Henk"),
      L("O, sorry! Natuurlijk, meteen.", "Oh, sorry! Of course, right away.", "Taylor")]),
    info("Vriendelijk vragen", "Asking nicely", paragraphs=[
      "Polite requests with zou: Zou je … kunnen? (Could you …?) · Zou u … willen? (Would you …?). The second verb goes to the end: Zou je de muziek zachter kunnen zetten?",
      "Dutch neighbors are direct, but friendly first: Sorry dat ik stoor (sorry to bother you), then the problem, then a request. Most people solve noise problems by talking first.",
      "Common custom: having a party? Tell the neighbors (or put a note in their mailbox) and invite them. Taking in parcels for each other is very normal.",
      "Review (3.4): Zeg maar je = you can call me je. Gefeliciteerd! is said to the birthday person — and in the Netherlands also to their family: Gefeliciteerd met je moeder!",
      "Half één = 12:30 (half past twelve; one o'clock minus half an hour)."],
      examples=[("Zou je het pakketje willen aannemen?", "Would you take in the parcel?"), ("Zou u iets zachter kunnen praten?", "Could you talk a bit more quietly?"), ("Sorry dat ik stoor.", "Sorry to bother you.")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft een pakketje voor Joke.", True, "Taylor has a parcel for Joke.", "Ja, Taylor heeft het aangenomen.", "Yes."),
      TF("Joke wil 'u' blijven zeggen.", False, "Joke wants to keep saying 'u'.", "Nee: Zeg maar je.", "No: 'Call me je.'"),
      TF("Taylor nodigt Joke uit voor het feestje.", True, "Taylor invites Joke to the party.", "Ja: Je bent ook welkom!", "Yes."),
      TF("Henk komt om tien uur 's avonds.", False, "Henk comes at 10 p.m.", "Nee, om half één 's nachts.", "No, at 12:30 a.m."),
      TF("Henk is heel boos en schreeuwt.", False, "Henk is very angry and shouts.", "Nee, hij vraagt het vriendelijk.", "No, he asks nicely.")]),
    choice("Wat is het meest vriendelijk?", "What's the friendliest?", [
      CH(None, ["Zou je de muziek zachter kunnen zetten?", "Muziek zachter!", "Jij bent te luid."], 0, None, ("Zou je … kunnen? = beleefd.", "Polite.")),
      CH(None, ["Zou u mijn pakketje willen aannemen?", "Neem mijn pakketje aan.", "Pakketje. Aannemen."], 0, None, ("Zou u … willen? = heel beleefd.", "Very polite.")),
      CH("Je wilt iets vragen en de buurman is bezig. Je begint met:", ["Sorry dat ik stoor.", "Hé, luister!", "Doe dat niet."], 0, None, ("Sorry dat ik stoor = netjes beginnen.", "Polite opener.")),
      CH("De buurvrouw is jarig. Je zegt:", ["Gefeliciteerd!", "Beterschap!", "Sterkte!"], 0, None, ("Verjaardag → Gefeliciteerd!", "Birthday."))]),
    order([(["zou", "je", "de", "muziek", "zachter", "kunnen", "zetten"], "Zou je de muziek zachter kunnen zetten?", "Could you turn the music down?"),
           (["sorry", "dat", "ik", "stoor"], "Sorry dat ik stoor.", "Sorry to bother you."),
           (["ik", "heb", "een", "pakketje", "voor", "u"], "Ik heb een pakketje voor u.", "I have a parcel for you.")]),
    review([
      CH("Ik heb een pakketje ___. (11.11: aannemen)", ["aangenomen", "geaannemen", "aannemt"], 0, None, ("aannemen → aangenomen (ge in het midden).", "ge in the middle.")),
      CH("Half één = … (11.4)", ["12:30", "1:30", "0:15"], 0, None, ("half één = een half uur voor één.", "half past twelve.")),
      CH("Zaterdag ___ ik een feestje. (11.2)", ["geef", "ik geef"], 0, None, ("Werkwoord op plaats 2.", "Verb second.")),
      CH("Wil je ook komen? Beleefd ja zeggen: (11.12)", ["Ja, leuk! Graag.", "Misschien niet.", "Nee."], 0, None, ("Ja, leuk!", "Yes, nice!")),
      CH("Joke is een vrouw. Ze is mijn … (3.4)", ["buurvrouw", "buurman"], 0, None, ("vrouw → buurvrouw.", "buurvrouw."))]),
    say([("Introduce yourself to a new neighbor.", "Hallo, ik ben …, uw nieuwe buur."), ("Ask a neighbor politely to take in a parcel for you.", "Zou je een pakketje voor mij willen aannemen?"),
         ("Ask a neighbor politely to turn the music down.", "Sorry dat ik stoor. Zou je de muziek iets zachter kunnen zetten?")]),
  ])

# ---------------------------------------------------------------- 12.10
lessons["t12-10"] = dict(number="12.10", nl="Huizen, kamers en foto's", en="de/het/een and plurals: -en, -s, -'s",
  goals=["Choose de or het; know that all plurals take de", "Make plurals with -en, -s or -'s", "Spot spelling changes: huis → huizen, kamer → kamers, foto → foto's"],
  sections=[
    info("De en het", "De and het", paragraphs=[
      "About two-thirds of Dutch nouns are de-words; the rest are het-words. Learn the article with the word (de kamer, het huis).",
      "Some rules help: little words with -je are always het (het huisje, het pakketje). Words for people are mostly de (de buurman, de huurder). And ALL plurals are de: het huis → de huizen.",
      "een works for both: een kamer, een huis. In the plural there's no een: twee kamers, huizen."]),
    info("Meervoud", "Plural", tableNl=True, table=[
      ["regel", "enkelvoud", "meervoud"], ["meestal -en", "de kast · het raam", "de kasten · de ramen"], ["-el, -em, -en, -er, -je → -s", "de kamer · de tafel · het pakketje", "de kamers · de tafels · de pakketjes"],
      ["a, i, o, u, y aan het eind → -'s", "de foto · de auto · de hobby", "de foto's · de auto's · de hobby's"], ["f → v, s → z", "de brief · het huis", "de brieven · de huizen"],
      ["lange klank blijft lang", "de deur · het raam · de buur", "de deuren · de ramen · de buren"], ["korte klank: dubbele letter", "de bak · de pot", "de bakken · de potten"]], paragraphs=[
      "You learned plurals in 5.4, 5.6 and 5.10. Here they're all together, plus -'s for words ending in a, i, o, u or y.",
      "Spelling (A1 sounds lesson): open syllables don't need double vowels: raam → ra-men, buur → bu-ren. Short vowels need a double consonant to stay short: bak → bak-ken.",
      "Some odd ones: het kind → de kinderen, het ei → de eieren, de stad → de steden."]),
    choice("De of het?", "De or het?", [
      CH("___ pakketje ligt bij de buren.", ["Het", "De"], 0, None, ("-je → het.", "-je → het.")),
      CH("___ huurder betaalt de huur.", ["De", "Het"], 0, None, ("Een persoon → meestal de.", "People → usually de.")),
      CH("___ huizen in deze straat zijn oud.", ["De", "Het"], 0, None, ("Meervoud → altijd de.", "Plural → de.")),
      CH("___ contract is klaar. (12.2)", ["Het", "De"], 0, None, ("het contract (leer het lidwoord).", "het-word.")),
      CH("___ buurt is rustig. (12.5)", ["De", "Het"], 0, None, ("de buurt.", "de-word."))]),
    choice("Wat is het meervoud?", "What's the plural?", [
      CH("de kamer", ["de kamers", "de kameren", "de kamer's"], 0, None, ("-er → -s.", "-er → -s.")),
      CH("de foto", ["de foto's", "de fotos", "de fotoen"], 0, None, ("-o → -'s.", "-o → -'s.")),
      CH("het huis", ["de huizen", "de huisen", "de huizes"], 0, None, ("s → z: huizen.", "s → z.")),
      CH("de straat", ["de straten", "de straaten", "de straats"], 0, None, ("Lange klank, open: stra-ten.", "Open syllable: one a.")),
      CH("de bus", ["de bussen", "de busen", "de bus's"], 0, None, ("Korte klank: dubbele s.", "Short vowel: double s.")),
      CH("de brief", ["de brieven", "de briefen", "de briefs"], 0, None, ("f → v.", "f → v.")),
      CH("het kind", ["de kinderen", "de kinden", "de kinds"], 0, None, ("Uitzondering: kinderen.", "Exception.")),
      CH("de hobby", ["de hobby's", "de hobbies", "de hobbyen"], 0, None, ("-y → -'s.", "-y → -'s."))]),
    conj([("twee ___ (de kast)", "kast", "kasten", "two cabinets", "meestal -en: kasten", "Usually -en."),
          ("drie ___ (de stoel)", "stoel", "stoelen", "three chairs", "-en: stoelen", "-en."),
          ("veel ___ (het pakketje)", "pakketje", "pakketjes", "many parcels", "-je → -s", "-je → -s."),
          ("de ___ (de buur)", "buur", "buren", "the neighbors", "bu-ren: één u", "Open syllable: one u."),
          ("twee ___ (de baby)", "baby", "baby's", "two babies", "-y → -'s", "-y → -'s.")], title="Maak het meervoud", en="Make the plural"),
    review([
      CH("Er ___ drie kamers. (12.5)", ["zijn", "is"], 0, None, ("Meervoud → er zijn.", "Plural.")),
      CH("___ ramen zijn schoon. (11.9: hier)", ["Deze", "Dit"], 0, None, ("Meervoud → deze.", "Plural → deze.")),
      CH("Ik heb ___ auto. (8.9)", ["geen", "niet"], 0, None, ("een auto → geen auto.", "geen.")),
      CH("De stoelen ___ om de tafel. (12.4)", ["staan", "liggen", "hangen"], 0, None, ("Stoelen staan.", "Chairs stand.")),
      CH("het boek → twee … (5.4)", ["boeken", "boekken", "boeks"], 0, None, ("boe-ken.", "boeken."))]),
    say([("Say how many rooms your home has.", "Mijn huis heeft … kamers."), ("Say how many windows the living room has.", "De woonkamer heeft … ramen."), ("Say: The neighbors are nice.", "De buren zijn aardig.")]),
  ])

# ---------------------------------------------------------------- 12.11
lessons["t12-11"] = dict(number="12.11", nl="Verhuizen", en="Moving: registering at the municipality",
  goals=["Know you must report a move to the gemeente: from 4 weeks before to 5 days after", "Know what the BRP is and who gets your new address automatically", "Make a moving checklist with the perfect tense"],
  sections=[
    vocab([V("verhuizen", "to move (house)", "vur-HOW-zuh"), V("de verhuizing", "the move", "duh vur-HOW-zing"), V("doorgeven", "to pass on · to report", "DOHR-khay-vuh"),
           V("de gemeente", "the municipality", "duh khuh-MAYN-tuh"), V("zich inschrijven", "to register", "zikh IN-skhrey-vuh"), V("de adreswijziging", "the change of address", "duh ah-DRES-vey-zi-khing"),
           V("de BRP", "the Personal Records Database", "duh bay-er-PAY", "Basisregistratie Personen"), V("DigiD", "Dutch government login", "DEE-khee-DAY"), V("uiterlijk", "at the latest", "OW-tur-luk"),
           V("de boete", "the fine", "duh BOO-tuh"), V("de doorstuurservice", "mail forwarding", "duh DOHR-stuur-sur-vis"), V("regelen", "to arrange", "RAY-khuh-luh")]),
    info("Je verhuizing doorgeven", "Reporting your move", paragraphs=[
      "When you move, you report it to the gemeente where you're GOING to live — also if you move inside the same city. You can do that from 4 weeks before the move until 5 days after it.",
      "How: online with DigiD, by mail, or at the desk (balie). The gemeente then changes your address in the BRP (Basisregistratie Personen).",
      "Many organizations get the new address from the BRP automatically — like the Belastingdienst, your health insurer, and the IND if you have a residence permit. Others you tell yourself: your bank, your employer, your energy company, subscriptions.",
      "Too late? The gemeente can give a fine (up to €325 according to rijksoverheid.nl).",
      "Coming from abroad to live here? Then you register in person within 5 days of arrival."],
      examples=[("Ik heb mijn verhuizing doorgegeven.", "I've reported my move."), ("Ik moet me inschrijven bij de gemeente.", "I have to register with the municipality."), ("Dat kan uiterlijk vijf dagen na de verhuizing.", "You can do that up to five days after the move at the latest.")]),
    text("De lijst van Taylor", "Taylor's list", [
      L("Verhuizing doorgegeven aan de gemeente (met DigiD) ✓", "Move reported to the municipality (with DigiD) ✓"),
      L("Meterstanden doorgegeven ✓", "Meter readings reported ✓"),
      L("Internet aangevraagd — de monteur komt op 3 maart ✓", "Internet requested — the technician comes on March 3 ✓"),
      L("Nieuw adres aan de bank en het werk gemaild ✓", "New address e-mailed to the bank and work ✓"),
      L("Doorstuurservice bij de post geregeld ✓", "Mail forwarding arranged ✓"),
      L("Ingeschreven bij de huisarts in de nieuwe buurt — nog doen!", "Registered with the GP in the new neighborhood — still to do!"),
      L("Verhuisdozen weggebracht — nog doen!", "Moving boxes taken away — still to do!")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Je geeft je verhuizing door aan de gemeente waar je gaat wonen.", True, "You report your move to the municipality where you're going to live.", "Ja, de nieuwe gemeente.", "Yes, the new one."),
      TF("Je mag het tot twee maanden na de verhuizing doen.", False, "You may do it up to two months after the move.", "Nee, uiterlijk 5 dagen erna.", "No, 5 days at the latest."),
      TF("De Belastingdienst krijgt je nieuwe adres via de BRP.", True, "The tax office gets your new address via the BRP.", "Ja, automatisch.", "Yes, automatically."),
      TF("Taylor heeft de verhuizing al doorgegeven.", True, "Taylor has already reported the move.", "Ja, met DigiD ✓.", "Yes."),
      TF("Taylor staat al ingeschreven bij een nieuwe huisarts.", False, "Taylor is already registered with a new GP.", "Nee, dat moet nog.", "No, still to do.")]),
    conj([("Ik heb de meterstanden ___. (doorgeven)", "doorgeven", "doorgegeven", "I've reported the meter readings.", "door + ge + geven", "ge goes after door."),
          ("Taylor heeft het internet ___. (aanvragen)", "aanvragen", "aangevraagd", "Taylor has requested internet.", "aan + ge + vraagd", "ge goes after aan."),
          ("We hebben de post ___. (regelen)", "regelen", "geregeld", "We've arranged the mail.", "ge + regel + d (11.11: 't kofschip)", "ge-…-d."),
          ("Heb je je adres al ___? (mailen)", "mailen", "gemaild", "Have you e-mailed your address yet?", "ge + mail + d", "ge-…-d.")], title="Wat heeft Taylor gedaan?", en="What has Taylor done?"),
    review([
      CH("De meterstand ___ je door. (12.3)", ["geef", "doorgeef", "geeft"], 0, None, ("je geef … door (inversie zonder t).", "geef … door.")),
      CH("Ik woon ___ 1 maart in Utrecht-Oost. (11.1)", ["sinds", "al", "geleden"], 0, None, ("sinds + moment.", "sinds.")),
      CH("Wie betaalt de borg terug? (12.2)", ["de verhuurder", "de gemeente", "de huurder"], 0, None, ("De verhuurder.", "The landlord.")),
      CH("Ik ___ me nog inschrijven bij de huisarts. (11.5)", ["moet", "mag", "hoef"], 0, None, ("Nog doen → moeten.", "moeten.")),
      CH("3 maart = … (2.10, US)", ["March 3", "3 March 2", "March 30"], 0, None, ("Dag, maand → March 3.", "March 3."))]),
    say([("Say you've reported your move.", "Ik heb mijn verhuizing doorgegeven."), ("Say you still have to register with the GP.", "Ik moet me nog inschrijven bij de huisarts."), ("Ask when you have to report the move.", "Wanneer moet ik de verhuizing doorgeven?")]),
  ])

# ---------------------------------------------------------------- 12.12
lessons["t12-12"] = dict(number="12.12", nl="Gezellig, eerlijk, veiligheid", en="Sounds and spelling: -ig, -lijk, -heid",
  uitspraak="klinkers",
  goals=["Say the endings -ig, -lijk and -heid the Dutch way (with the short 'uh' sound)", "Spell them right: -ig, never -ich; -lijk, never -luk", "Make nouns with -heid from adjectives"],
  sections=[
    info("Drie uitgangen", "Three endings", tableNl=True, table=[
      ["schrijf je", "zeg je", "voorbeelden"], ["-ig", "-ukh (zachte g)", "gezellig, rustig, nodig, prettig"],
      ["-lijk", "-luk", "eerlijk, makkelijk, moeilijk, vriendelijk"], ["-heid", "-heit", "veiligheid, gezondheid, vrijheid"]], paragraphs=[
      "The endings -ig and -lijk are unstressed, so the vowel becomes the short, lazy 'uh' sound (like the 'a' in English 'about'). gezellig = khuh-ZEL-lukh, makkelijk = MAHK-kuh-luk.",
      "The spelling stays: write -ig (you practiced the sound in 4.6), and -lijk with ij — even though you hear 'luk'. Common mistake: makkeluk ✗ → makkelijk ✓.",
      "-heid makes a noun from an adjective, and it is always a de-word: veilig → de veiligheid (safety), gezond → de gezondheid (health), vrij → de vrijheid (freedom). Plural: -heden (de mogelijkheden).",
      "You know some already: rustig (12.5), eigenlijk (11.1), uiterlijk (12.11), mogelijk (12.7: zo snel mogelijk)."]),
    repeat([("gezellig", "cozy · fun"), ("rustig", "quiet"), ("nodig", "necessary"), ("eerlijk", "honest · fair"), ("makkelijk", "easy"), ("moeilijk", "difficult"),
            ("vriendelijk", "friendly"), ("veiligheid", "safety"), ("gezondheid", "health"), ("vrijheid", "freedom")]),
    listen("Welke uitgang hoor je?", "Which ending do you hear?", [
      ("eerlijk", ["-ig", "-lijk", "-heid"], 1), ("prettig", ["-ig", "-lijk", "-heid"], 0), ("gezondheid", ["-ig", "-lijk", "-heid"], 2),
      ("vriendelijk", ["-ig", "-lijk", "-heid"], 1), ("nodig", ["-ig", "-lijk", "-heid"], 0), ("veiligheid", ["-ig", "-lijk", "-heid"], 2)]),
    choice("Hoe schrijf je het?", "How do you spell it?", [
      CH("makk_ (easy)", ["makkelijk", "makkeluk", "makkelik"], 0, None, ("Je hoort 'luk', je schrijft -lijk.", "-lijk.")),
      CH("gezel_ (cozy)", ["gezellig", "gezellich", "gezelleg"], 0, None, ("-ig, nooit -ich.", "-ig.")),
      CH("de vei_ (safety)", ["veiligheid", "veiligheit", "veilichheid"], 0, None, ("-heid met d.", "-heid ends in d.")),
      CH("moei_ (difficult)", ["moeilijk", "moeiluk", "moeilijck"], 0, None, ("-lijk.", "-lijk."))]),
    choice("Maak een woord met -heid", "Make a word with -heid", [
      CH("gezond → de …", ["gezondheid", "gezondigheid", "gezondlijk"], 0, "health", ("gezond + heid.", "+heid.")),
      CH("vrij → de …", ["vrijheid", "vrijigheid", "vrijlijk"], 0, "freedom", ("vrij + heid.", "+heid.")),
      CH("De ___ in de buurt is goed. (veilig)", ["veiligheid", "veilig", "veilige"], 0, "Safety in the neighborhood is good.", ("Een zelfstandig naamwoord: de veiligheid.", "Noun needed.")),
      CH("Is -heid een de-woord of een het-woord?", ["de", "het"], 0, None, ("-heid is altijd de.", "Always de."))]),
    spell([("rustig", "quiet"), ("eerlijk", "honest"), ("vrijheid", "freedom")]),
    say([("Say your neighborhood is quiet and cozy.", "Mijn buurt is rustig en gezellig."), ("Say Dutch is difficult but fun.", "Nederlands is moeilijk, maar leuk."), ("Say the neighbors are friendly.", "De buren zijn vriendelijk.")]),
  ])

# ---------------------------------------------------------------- 12.13
lessons["t12-13"] = dict(number="12.13", nl="Luisteren: in de buurt", en="Listening: around the neighborhood",
  goals=["Understand short messages and announcements in the neighborhood", "Pick out the key facts: what, when, where", "Review the whole theme"],
  sections=[
    vocab([V("de bewonersvereniging", "the residents' association", "duh buh-VOH-nurs-vur-ay-nuh-khing"), V("de bewoner", "the resident", "duh buh-VOH-nur"), V("de werkzaamheden", "the (road) works", "duh VERK-zaahm-hay-duh"),
           V("afgesloten", "closed off", "AHF-khuh-sloh-tuh"), V("de opruimdag", "the clean-up day", "duh OP-rowm-dahkh"), V("meedoen", "to join in · take part", "MAY-doon"),
           V("de buurtapp", "the neighborhood app group", "duh BUURT-ep"), V("de omleiding", "the detour", "duh OM-ley-ding"), V("de stoep", "the sidewalk", "duh STOOP")]),
    info("Luistertips", "Listening tips", paragraphs=[
      "First read the questions — then you know what to listen for: a day, a time, a place?",
      "You don't need every word. Listen for the key words: data (dates), tijden (times), plaatsen (places), and words like niet, geen, wel.",
      "Times on announcements are often 24-hour: 19.30 uur = 7:30 p.m."]),
    text("Drie berichten uit de buurt", "Three messages from the neighborhood", [
      L("Bericht 1 — Beste bewoners, van maandag 10 tot en met vrijdag 14 maart is de Van Lieflandlaan afgesloten voor auto's. Er zijn werkzaamheden aan de riolering. Fietsers en voetgangers kunnen er wel langs. Volg de omleiding.", "Message 1 — Dear residents, from Monday the 10th through Friday the 14th of March the Van Lieflandlaan is closed to cars. There's work on the sewer system. Cyclists and pedestrians can still get through. Follow the detour.", "gemeente"),
      L("Bericht 2 — Hoi buren! Zaterdag is de opruimdag van de bewonersvereniging. We beginnen om tien uur bij de speeltuin. Handschoenen en vuilniszakken zijn er. Na afloop is er koffie en appeltaart. Doe je mee?", "Message 2 — Hi neighbors! Saturday is the residents' association's clean-up day. We start at ten at the playground. Gloves and trash bags are provided. Afterwards there's coffee and apple pie. Will you join?", "buurtapp"),
      L("Bericht 3 — Hallo, ik ben mijn kat kwijt. Hij is grijs met een witte poot en heet Mister. Hebt u hem gezien? Bel 06 41 22 87 30. Bedankt!", "Message 3 — Hello, I've lost my cat. He's gray with a white paw and is called Mister. Have you seen him? Call 06 41 22 87 30. Thanks!", "buurvrouw")],
      "All names, streets and numbers in these messages are made up."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De straat is een week afgesloten voor auto's.", True, "The street is closed to cars for a week.", "Ja, van maandag tot en met vrijdag.", "Yes, Monday through Friday."),
      TF("Fietsers mogen er ook niet langs.", False, "Cyclists can't get through either.", "Nee: fietsers kunnen er wel langs.", "No, cyclists can."),
      TF("De opruimdag begint om tien uur bij de speeltuin.", True, "The clean-up starts at ten at the playground.", "Ja.", "Yes."),
      TF("Je moet zelf vuilniszakken meenemen.", False, "You must bring your own trash bags.", "Nee, die zijn er al.", "No, they're provided."),
      TF("De kat is zwart.", False, "The cat is black.", "Nee, grijs met een witte poot.", "No, gray with a white paw.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("De straat is afgesloten voor auto's.", ["De straat is afgesloten voor auto's.", "De straat is open voor auto's.", "De straat is afgesloten voor fietsers."], 0),
      ("We beginnen om tien uur bij de speeltuin.", ["We beginnen om tien uur bij de speeltuin.", "We beginnen om twee uur bij de school.", "We beginnen om tien uur bij het station."], 0),
      ("nul zes, eenenveertig, tweeëntwintig, zevenentachtig, dertig", ["06 41 22 87 30", "06 14 22 78 30", "06 41 32 87 20"], 0),
      ("Hebt u hem gezien?", ["Hebt u hem gezien?", "Hebt u hem gehoord?", "Bent u hem kwijt?"], 0)]),
    review([
      CH("Waar gaat een lege batterij heen? (12.6)", ["kca", "restafval", "glasbak"], 0, None, ("Batterij = klein chemisch afval.", "Small chemical waste.")),
      CH("De kraan lekt. Je belt … (12.7)", ["de verhuurder", "de gemeente", "de buren"], 0, None, ("Problemen in huis → de verhuurder.", "The landlord.")),
      CH("Je verhuist. Je geeft het door aan … (12.11)", ["de nieuwe gemeente", "de oude buren", "de supermarkt"], 0, None, ("De gemeente waar je gaat wonen.", "The new municipality.")),
      CH("De borg mag maximaal … zijn. (12.2)", ["twee maanden kale huur", "een jaar huur", "drie weken huur"], 0, None, ("Sinds 1 juli 2023: max twee maanden.", "Max two months.")),
      CH("Het boek ___ op de plank. (12.4)", ["ligt", "zit", "hangt"], 0, None, ("Plat → ligt.", "Flat → ligt.")),
      CH("de foto → twee … (12.10)", ["foto's", "fotos", "fotoën"], 0, None, ("-o → -'s.", "-'s."))], title="Herhaling Thema 12", en="Review of Theme 12"),
    say([("Ask a neighbor if they're joining the clean-up day.", "Doe je mee met de opruimdag?"), ("Say the street is closed to cars.", "De straat is afgesloten voor auto's."), ("Ask someone if they've seen your cat.", "Hebt u mijn kat gezien?")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
