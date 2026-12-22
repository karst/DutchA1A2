"""A2 · Thema 18 "Samenleven" — lessons t18-01 … t18-13 (reference generator; edit the JSON directly afterwards).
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

# Facts checked 2026-12-22: Rijksoverheid officiële feestdagen 2027 (no legal right to a day off; cao/contract decides);
# Wet veilige jaarwisseling: consumer fireworks banned since 1 Aug 2026, F1 (sparklers) still allowed;
# Grondwet art. 1 (text since Stb. 2023, 62); Rijksoverheid "wie mag stemmen" (PS: Dutch only; waterschap: Dutch, EU or
# valid residence permit; 17 March 2027, 7.30–21.00, stempas + ID); parlement.com/CBS: gemeenteraad for EU citizens and
# non-EU residents after 5 years; Tweede Kamer 150 (direct, in principle every 4 years), Eerste Kamer 75 (chosen by PS).

# ---------------------------------------------------------------- 18.1
lessons["t18-01"] = dict(number="18.1", nl="Nederlandse gewoontes", en="Dutch habits: being direct, on time and planned",
  goals=["Know some everyday Dutch habits: directness, punctuality, planning ahead", "Congratulate everyone at a birthday", "React politely when someone is very direct"],
  sections=[
    vocab([V("de gewoonte", "the habit · custom", "duh khuh-WOHN-tuh"), V("direct", "direct · blunt", "dee-REKT"), V("op tijd", "on time", "op TEIT"),
           V("de agenda", "the calendar · planner", "duh ah-KHEN-dah"), V("de kring", "the circle (of chairs)", "duh KRING"), V("feliciteren", "to congratulate", "fay-lee-see-TAY-ruh"),
           V("gefeliciteerd met …", "congratulations on (someone's) birthday", "khuh-fay-lee-see-TAYRT met"), V("eerlijk", "honest", "AYR-luhk"),
           V("de mening", "the opinion", "duh MAY-ning"), V("beleefd", "polite", "buh-LAYFT")]),
    info("Hoe doen Nederlanders het?", "How do the Dutch do it?", paragraphs=[
      "Direct: many Dutch people say what they think, also to colleagues or a boss: 'Dat vind ik geen goed idee.' It usually isn't meant to be rude — they see it as honest. You may be direct back, as long as you stay friendly.",
      "On time: 'op tijd' really means on time. Five minutes late? Send a short message: 'Sorry, ik ben vijf minuten later.' For a birthday at home, people arrive around the time on the invitation.",
      "Planning: friends often plan weeks ahead and put it in their agenda. 'Even in mijn agenda kijken' (let me check my calendar) is normal, even for coffee. Just dropping by unannounced is less common than in Tennessee.",
      "Birthdays: at a party at home, everyone often sits in a circle (de kring). You shake hands or nod and congratulate everyone — the birthday person ('Gefeliciteerd!') and the family: 'Gefeliciteerd met je moeder!' Then coffee and cake.",
      "Compare: in the US, people often soften things ('Maybe we could …'). Dutch people more often say it straight. Both are polite in their own culture."],
      examples=[("Gefeliciteerd met je zus!", "Congratulations on your sister's birthday!"), ("Ik ben het niet met je eens.", "I don't agree with you."), ("Zullen we een datum prikken?", "Shall we pick a date?")]),
    text("Op de verjaardag van Mirjam", "At Mirjam's birthday", [
      L("Hoi Mirjam, gefeliciteerd! Hier, een cadeautje.", "Hi Mirjam, happy birthday! Here, a little present.", "Taylor"),
      L("Dank je wel! Kom binnen. Ga lekker zitten.", "Thank you! Come in. Have a seat.", "Mirjam"),
      L("Mam, dit is Taylor. Die woont hier in de straat.", "Mom, this is Taylor. They live on this street.", "Mirjam"),
      L("Hallo! Gefeliciteerd met je dochter!", "Hello! Congratulations on your daughter's birthday!", "Taylor"),
      L("Dank je. Zeg, jij komt uit Amerika, toch? Waarom woon je hier? Het weer is toch veel beter daar?", "Thanks. Say, you're from America, right? Why do you live here? The weather is much better there, isn't it?", "moeder van Mirjam"),
      L("Haha, dat klopt! Maar ik vind de fietsen en de mensen hier leuk. Ook als ze heel direct zijn.", "Haha, that's true! But I like the bikes and the people here. Even when they're very direct.", "Taylor"),
      L("Ha, goed gezegd! Wil je koffie en een stukje taart?", "Ha, well said! Would you like coffee and a piece of cake?", "moeder van Mirjam"),
      L("Graag. Zeg Mirjam, zullen we binnenkort samen lunchen?", "Yes please. Hey Mirjam, shall we have lunch together soon?", "Taylor"),
      L("Leuk! Ik kijk even in mijn agenda … Over drie weken, op donderdag?", "Nice! Let me check my calendar … In three weeks, on Thursday?", "Mirjam")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor feliciteert ook de moeder van Mirjam.", True, "Taylor also congratulates Mirjam's mother.", "Ja: 'Gefeliciteerd met je dochter!'", "Yes: congratulations on your daughter."),
      TF("De moeder van Mirjam stelt een directe vraag.", True, "Mirjam's mother asks a direct question.", "Ja, waarom Taylor hier woont.", "Yes, why Taylor lives here."),
      TF("Taylor is boos over de vraag.", False, "Taylor is angry about the question.", "Nee, Taylor lacht en geeft antwoord.", "No, Taylor laughs and answers."),
      TF("Mirjam wil morgen al lunchen.", False, "Mirjam wants to have lunch tomorrow.", "Nee, over drie weken.", "No, in three weeks.")]),
    choice("Wat zeg je?", "What do you say?", [
      CH("Je komt op een verjaardag. Je ziet de vader van de jarige.", ["Gefeliciteerd met je zoon/dochter!", "Fijne feestdagen!", "Beterschap!"], 0, None, ("Je feliciteert ook de familie.", "You congratulate the family too.")),
      CH("Je bent tien minuten te laat voor een afspraak.", ["Stuur een berichtje: 'Sorry, ik ben tien minuten later.'", "Niets zeggen.", "Niet meer gaan."], 0, None, ("Even laten weten is beleefd.", "Letting them know is polite.")),
      CH("Een vriendin vraagt: 'Zullen we koffie drinken?'", ["Leuk! Ik kijk even in mijn agenda.", "Nee.", "Gefeliciteerd!"], 0, None, ("Normaal: in je agenda kijken.", "Checking your calendar is normal.")),
      CH("Een collega zegt: 'Dat vind ik geen goed plan.' Dat is meestal …", ["eerlijk bedoeld", "heel boos bedoeld", "een grap"], 0, None, ("Direct = eerlijk, meestal niet onbeleefd.", "Usually meant as honest."))]),
    review([
      CH("Zullen we morgen ___? (17.7)", ["lunchen", "lunchte", "geluncht"], 0, None, ("zullen + infinitief.", "infinitive.")),
      CH("Ik kijk even ___ mijn agenda. (preposition)", ["in", "op", "aan"], 0, None, ("in de agenda.", "in.")),
      CH("Ik ben vijf minuten ___. (17.4: comparative of laat)", ["later", "laatst", "laat"], 0, None, ("laat → later.", "later.")),
      CH("Ik woon hier ___ twee jaar. (17.10)", ["al", "sinds", "geleden"], 0, None, ("al + periode, tegenwoordige tijd.", "al.")),
      CH("Ik denk ___ het weer in Tennessee beter is. (16.5)", ["dat", "of", "want"], 0, None, ("Ik denk dat … (bijzin).", "dat."))]),
    say([("Congratulate a friend on their mother's birthday.", "Gefeliciteerd met je moeder!"), ("Say you'll check your calendar.", "Ik kijk even in mijn agenda."), ("Say politely that you don't agree.", "Ik ben het niet met je eens.")]),
  ])

# ---------------------------------------------------------------- 18.2
lessons["t18-02"] = dict(number="18.2", nl="Feestdagen", en="Holidays: Koningsdag, Christmas, New Year's Eve and more",
  goals=["Name the official Dutch holidays", "Know that a holiday isn't automatically a day off", "Know the new fireworks ban and compare with Thanksgiving and the Fourth of July"],
  sections=[
    vocab([V("de feestdag", "the (public) holiday", "duh FAYST-dahkh"), V("Koningsdag", "King's Day (April 27)", "KOH-nings-dahkh"), V("de vrijmarkt", "the free market (people sell their old stuff on King's Day)", "duh VREI-mahrkt"),
           V("Eerste/Tweede Kerstdag", "Christmas Day / the day after (Dec 25/26)", "AYR-stuh / TVAY-duh KERST-dahkh"), V("Oud en Nieuw", "New Year's Eve and New Year", "OWT en NEEW"),
           V("de oliebol", "the Dutch doughnut ball (New Year's Eve)", "duh OH-lee-bol"), V("het vuurwerk", "the fireworks", "ut VUUR-werk"), V("het verbod", "the ban", "ut vur-BOT"),
           V("vieren", "to celebrate", "VEE-ruh"), V("de cao", "the collective labor agreement", "duh say-ah-OH")]),
    info("De officiële feestdagen", "The official holidays", tableNl=True, table=[
      ["feestdag", "in 2027", "wat?"], ["Nieuwjaarsdag", "vrijdag 1 januari", "New Year's Day"], ["Goede Vrijdag", "vrijdag 26 maart", "Good Friday"],
      ["Pasen", "28 en 29 maart", "Easter (Sunday + Monday)"], ["Koningsdag", "dinsdag 27 april", "the king's birthday"], ["Bevrijdingsdag", "woensdag 5 mei", "Liberation Day (17.8)"],
      ["Hemelvaartsdag", "donderdag 6 mei", "Ascension Day"], ["Pinksteren", "16 en 17 mei", "Pentecost (Sunday + Monday)"], ["Kerstmis", "25 en 26 december", "Christmas (two days!)"]], paragraphs=[
      "Source: Rijksoverheid, official holidays 2027. Important: there's no law that gives you a day off on a holiday. Your contract or cao says whether you're free (14.9). Most offices and schools close on Koningsdag and at Christmas.",
      "Koningsdag (27 April; on Saturday the 26th if the 27th is a Sunday): everyone wears orange, there are vrijmarkten in the streets where children sell old toys, and parties everywhere.",
      "Christmas: two days — Eerste Kerstdag often with family, Tweede Kerstdag with the other family, or a trip to a furniture store (yes, really). Sinterklaas (16.9) is on December 5, separate from Christmas.",
      "Oud en Nieuw: oliebollen, a countdown at midnight, champagne, 'Gelukkig nieuwjaar!'. NEW: since August 1, 2026 there's a national ban on consumer fireworks. You may no longer buy, keep or set off regular fireworks; only small F1 fireworks like sparklers (sterretjes) are allowed. Shows by professionals are still possible.",
      "Not official national holidays, but celebrated by many people: Suikerfeest (Eid al-Fitr), Keti Koti (July 1, the end of slavery in Suriname and the Caribbean), Chinese New Year, Diwali. Compare: no Thanksgiving or Fourth of July here — but nobody minds if you invite friends for a turkey dinner!"]),
    text("Wat doe je met Koningsdag?", "What are you doing on King's Day?", [
      L("Wat doe je met Koningsdag?", "What are you doing on King's Day?", "Sam"),
      L("Ik weet het nog niet. Is het een vrije dag?", "I don't know yet. Is it a day off?", "Taylor"),
      L("Voor de meeste mensen wel. Kijk even in je contract. Wij gaan naar de vrijmarkt. Ga je mee?", "For most people, yes. Check your contract. We're going to the free market. Want to come along?", "Sam"),
      L("Leuk! Moet ik iets oranjes dragen?", "Fun! Do I have to wear something orange?", "Taylor"),
      L("Het hoeft niet, maar bijna iedereen doet het. En in november? Vier je Thanksgiving?", "You don't have to, but almost everyone does. And in November? Do you celebrate Thanksgiving?", "Sam"),
      L("Ja, met vrienden. Maar ik moet gewoon werken, want het is hier geen feestdag.", "Yes, with friends. But I just have to work, because it isn't a holiday here.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Op een officiële feestdag ben je altijd vrij van je werk.", False, "On an official holiday you always have the day off.", "Nee, dat staat in je contract of cao.", "No, your contract or cao decides."),
      TF("Op Koningsdag dragen veel mensen oranje.", True, "Many people wear orange on King's Day.", "Ja.", "Yes."),
      TF("Nederland heeft twee kerstdagen.", True, "The Netherlands has two Christmas days.", "Ja, 25 en 26 december.", "Yes, Dec 25 and 26."),
      TF("Met Oud en Nieuw 2026 mag je gewoon vuurwerk afsteken.", False, "On New Year's Eve 2026 you may just set off fireworks.", "Nee, er is een vuurwerkverbod. Alleen sterretjes (F1) mogen.", "No, there's a ban. Only sparklers (F1)."),
      TF("Thanksgiving is een feestdag in Nederland.", False, "Thanksgiving is a holiday in the Netherlands.", "Nee.", "No."),
      TF("Sinterklaas en Kerst zijn op dezelfde dag.", False, "Sinterklaas and Christmas are on the same day.", "Nee: 5 en 25 december.", "No: Dec 5 and Dec 25.")]),
    match("Wat hoort bij elkaar?", "What goes together?", [["Koningsdag", "orange and the free market"], ["Oud en Nieuw", "oliebollen at midnight"], ["Bevrijdingsdag", "May 5, 1945"], ["Tweede Kerstdag", "December 26"], ["de cao", "says if you're free on holidays"], ["sterretjes", "sparklers (still allowed)"]]),
    review([
      CH("Op 4 mei om 20.00 uur zijn we … (17.8)", ["twee minuten stil", "op de vrijmarkt"], 0, None, ("Dodenherdenking.", "Remembrance.")),
      CH("Wat zeg je op 1 januari?", ["Gelukkig nieuwjaar!", "Gefeliciteerd met je moeder!", "Beterschap!"], 0, None, ("Gelukkig nieuwjaar.", "Happy New Year.")),
      CH("Het ___ niet, maar bijna iedereen doet het. (11.5: not have to)", ["hoeft", "moet", "mag"], 0, None, ("niet hoeven = not have to.", "hoeft niet.")),
      CH("Ik moet werken, ___ het is geen feestdag. (14.6)", ["want", "omdat", "dus"], 0, None, ("want + gewone woordvolgorde.", "want.")),
      CH("Koningsdag 2027 is op een … (17.10 days)", ["dinsdag", "zaterdag"], 0, None, ("dinsdag 27 april.", "Tuesday."))]),
    say([("Ask a friend what they're doing on King's Day.", "Wat doe je met Koningsdag?"), ("Wish someone a happy New Year.", "Gelukkig nieuwjaar!"), ("Say which American holiday you miss.", "Ik mis Thanksgiving.")]),
  ])

# ---------------------------------------------------------------- 18.3
lessons["t18-03"] = dict(number="18.3", nl="Iedereen is gelijk", en="Equality: Article 1 of the Constitution",
  goals=["Understand Article 1 of the Dutch Constitution in simple words", "Know some basic rights: religion, opinion, love and marriage", "Say where you can report discrimination"],
  sections=[
    vocab([V("gelijk", "equal", "khuh-LEIK"), V("de Grondwet", "the Constitution", "duh KHRONT-wet"), V("het recht", "the right", "ut REKHT"),
           V("discriminatie", "discrimination", "dis-kree-mee-NAH-tsee"), V("het geloof", "the religion · faith", "ut khuh-LOHF"), V("de man en de vrouw", "men and women", "duh MAHN en duh VROW"),
           V("trouwen", "to get married", "TROW-uh"), V("vrij", "free", "VREI"), V("melden", "to report", "MEL-duh"), V("respecteren", "to respect", "res-pek-TAY-ruh")]),
    info("Artikel 1 van de Grondwet", "Article 1 of the Constitution", paragraphs=[
      "The Grondwet is the most important law of the Netherlands. Article 1 (text since 2023): 'Allen die zich in Nederland bevinden, worden in gelijke gevallen gelijk behandeld. Discriminatie wegens godsdienst, levensovertuiging, politieke gezindheid, ras, geslacht, handicap, seksuele gerichtheid of op welke grond dan ook, is niet toegestaan.'",
      "In simple Dutch: Iedereen in Nederland is gelijk. Je mag niemand slechter behandelen om zijn geloof, mening, huidskleur, man of vrouw zijn, handicap of wie je liefhebt. In English: everyone in the Netherlands is treated equally in equal cases; discrimination on any ground is not allowed. 'Allen die zich in Nederland bevinden' = everyone who is in the Netherlands — so you too, from day one.",
      "Other basic rights in the Grondwet: freedom of religion (you may believe what you want, or nothing), freedom of expression (you may say your opinion — but not threaten or discriminate), and the right to privacy.",
      "Men and women have the same rights: at work, at school, in marriage. Two men or two women can marry; the Netherlands was the first country in the world where that was possible (2001).",
      "Discriminated against? You can report it at an anti-discrimination service (antidiscriminatievoorziening) in your region or at discriminatie.nl, or at the police if it's a crime. At work: see 14.10."],
      examples=[("Iedereen is gelijk.", "Everyone is equal."), ("Je mag zeggen wat je denkt.", "You may say what you think."), ("Discriminatie is verboden.", "Discrimination is forbidden.")]),
    info("Hij, zij of die?", "He, she or die? Non-binary pronouns", tableNl=True, table=[
      ["", "hij / zij", "non-binair"], ["onderwerp", "hij / zij", "die (of hen)"], ["voorwerp", "hem / haar", "hen"], ["bezit", "zijn / haar", "hun (of diens)"]], paragraphs=[
      "Some people are neither a man nor a woman: they're non-binary (non-binair). In Dutch, many of them use die and hen instead of hij or zij. In 2022 the Taalunie, which sets language policy for the Netherlands, Flanders and Suriname, recognized die/hen/hun and hen/hen/hun for this. Think of English singular 'they'.",
      "Taylor in our lessons uses die/hen: Dit is Taylor. Die komt uit de VS. Ik heb hen gisteren gezien. Dat is hun fiets.",
      "Careful: die also means 'that/those' (11.9) and 'who' (18.4). The sentence tells you which one it is.",
      "Not sure what someone uses? Just ask, politely: Welke voornaamwoorden gebruik je? (Which pronouns do you use?) And for yourself: Ik gebruik die/hen. Article 1 says everyone is treated equally, whoever they are."],
      examples=[("Taylor gebruikt die en hen.", "Taylor uses die and hen."), ("Welke voornaamwoorden gebruik je?", "Which pronouns do you use?"), ("Dat is hun fiets.", "That's their bike.")]),
    text("Een gesprek bij de koffie", "A conversation over coffee", [
      L("In de Grondwet staat dat iedereen gelijk is, toch?", "The Constitution says that everyone is equal, right?", "Priya"),
      L("Ja, dat is artikel 1. In Amerika staat het in de Declaration of Independence: 'all men are created equal'.", "Yes, that's Article 1. In America it's in the Declaration of Independence: 'all men are created equal'.", "Taylor"),
      L("En hier mag je trouwen met wie je wilt.", "And here you may marry whoever you want.", "Priya"),
      L("Klopt. Mijn collega is getrouwd met een man. Niemand vindt dat raar.", "Right. My colleague is married to a man. Nobody thinks that's strange.", "Taylor"),
      L("En als iemand je discrimineert?", "And if someone discriminates against you?", "Priya"),
      L("Dan kun je het melden. Bij de politie of bij discriminatie.nl.", "Then you can report it. To the police or at discriminatie.nl.", "Taylor")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Artikel 1 geldt alleen voor Nederlanders.", False, "Article 1 only applies to Dutch citizens.", "Nee: voor iedereen die in Nederland is.", "No: for everyone who is in the Netherlands."),
      TF("Je mag in Nederland geloven wat je wilt.", True, "In the Netherlands you may believe what you want.", "Ja, vrijheid van godsdienst.", "Yes, freedom of religion."),
      TF("Twee vrouwen mogen in Nederland trouwen.", True, "Two women may marry in the Netherlands.", "Ja, sinds 2001.", "Yes, since 2001."),
      TF("Met vrijheid van meningsuiting mag je iemand bedreigen.", False, "Freedom of expression lets you threaten someone.", "Nee, bedreigen en discrimineren mogen niet.", "No, threatening and discriminating aren't allowed."),
      TF("Mannen en vrouwen hebben dezelfde rechten.", True, "Men and women have the same rights.", "Ja.", "Yes."),
      TF("Je kunt iemand vragen welke voornaamwoorden die gebruikt.", True, "You can ask someone which pronouns they use.", "Ja, dat is beleefd: Welke voornaamwoorden gebruik je?", "Yes, that's polite.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Een huisbaas wil geen huurder 'met een buitenlandse naam'. Dat is …", ["discriminatie, en verboden", "normaal", "een vrije keuze"], 0, None, ("Verboden: artikel 1.", "Forbidden.")),
      CH("Waar kun je discriminatie melden?", ["bij een antidiscriminatievoorziening of de politie", "bij de bakker", "nergens"], 0, None, ("Melden kan.", "You can report it.")),
      CH("'Allen die zich in Nederland bevinden' betekent:", ["iedereen die in Nederland is", "alleen Nederlanders", "alleen mensen met een paspoort"], 0, None, ("iedereen.", "everyone.")),
      CH("Wat is het belangrijkste Nederlandse wetboek?", ["de Grondwet", "de cao", "het huurcontract"], 0, None, ("de Grondwet.", "the Constitution.")),
      CH("Taylor gebruikt die/hen. 'Ik heb ___ gisteren gezien.'", ["hen", "die", "hun"], 0, None, ("Voorwerp: hen.", "Object: hen.")),
      CH("Taylor gebruikt die/hen. 'Dat is ___ fiets.'", ["hun", "hen", "die"], 0, None, ("Bezit: hun (of diens).", "Possessive: hun."))]),
    review([
      CH("In de Grondwet staat ___ iedereen gelijk is. (16.5)", ["dat", "of", "die"], 0, None, ("staat dat + bijzin.", "dat.")),
      CH("Mijn collega ___ met een man getrouwd. (perfectum met zijn)", ["is", "heeft"], 0, None, ("trouwen → is getrouwd.", "is.")),
      CH("Als iemand je discrimineert, ___ je het melden. (14.8)", ["kun", "kunt je", "je kunt"], 0, None, ("Als …, kun je … (inversie).", "kun je.")),
      CH("Bij discriminatie op het werk: zie … (14.10)", ["Discriminatie op het werk", "Vacatures lezen"], 0, None, ("14.10.", "14.10.")),
      CH("Wat is NIET waar over Koningsdag? (18.2)", ["Het is altijd op 30 april", "Mensen dragen oranje", "Er zijn vrijmarkten"], 0, None, ("27 april (26 als 27 op zondag valt).", "April 27."))]),
    say([("Say in simple Dutch what Article 1 means.", "Iedereen in Nederland is gelijk."), ("Say discrimination is forbidden.", "Discriminatie is verboden."), ("Say where you can report it.", "Je kunt het melden bij de politie.")]),
  ])

# ---------------------------------------------------------------- 18.4
lessons["t18-04"] = dict(number="18.4", nl="De man die …, het huis dat …", en="Relative clauses with die and dat",
  goals=["Join two sentences with die (de-words, plural) and dat (het-words)", "Put the verb at the end of the relative clause", "Use waar + preposition in simple cases (waar ik woon)"],
  sections=[
    info("Die of dat?", "Die or dat?", tableNl=True, table=[
      ["woord", "betrekkelijk voornaamwoord", "voorbeeld"], ["de-woord", "die", "de man die naast mij woont"], ["het-woord", "dat", "het huis dat te koop staat"],
      ["meervoud (alle woorden)", "die", "de huizen die te koop staan"], ["plaats", "waar", "de stad waar ik woon"]], paragraphs=[
      "A relative clause tells you more about a noun: De vrouw die daar staat, is mijn buurvrouw. (The woman who is standing there is my neighbor.)",
      "de-word → die. het-word → dat. Plural → always die (also for het-words: het kind → de kinderen die …). Same idea as deze/die/dit/dat (11.9).",
      "Word order: the conjugated verb goes to the END of the relative clause, like after omdat or dat (16.5): de man die naast mij woont — not 'die woont naast mij'.",
      "English often drops 'that': the book I read. Dutch never drops it: het boek dat ik lees.",
      "For a place, use waar: het dorp waar ik ben geboren (the village where I was born)."],
      examples=[("Dat is de buurman die altijd helpt.", "That's the neighbor who always helps."), ("Het fietspad dat naar school gaat, is nieuw.", "The bike path that goes to school is new."), ("Utrecht is de stad waar ik woon.", "Utrecht is the city where I live.")]),
    text("Wie is wie op het feest?", "Who's who at the party?", [
      L("Wie is de man die bij de deur staat?", "Who's the man who's standing by the door?", "Taylor"),
      L("Dat is Henk, de buurman die altijd met de hond loopt.", "That's Henk, the neighbor who always walks the dog.", "Mirjam"),
      L("En het meisje dat met de kinderen speelt?", "And the girl who's playing with the kids?", "Taylor"),
      L("Dat is mijn nichtje. Ze woont in het dorp waar ik ben opgegroeid.", "That's my niece. She lives in the village where I grew up.", "Mirjam"),
      L("De taart die je hebt gebakken, is heerlijk!", "The cake you baked is delicious!", "Taylor"),
      L("Dank je! Het recept dat ik gebruik, is van mijn oma.", "Thanks! The recipe I use is my grandma's.", "Mirjam")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Henk is de buurman die altijd met de hond loopt.", True, "Henk is the neighbor who always walks the dog.", "Ja.", "Yes."),
      TF("Het meisje is de dochter van Mirjam.", False, "The girl is Mirjam's daughter.", "Nee, haar nichtje.", "No, her niece."),
      TF("Het recept is van de oma van Mirjam.", True, "The recipe is Mirjam's grandma's.", "Ja.", "Yes."),
      TF("Taylor vindt de taart niet lekker.", False, "Taylor doesn't like the cake.", "Nee, heerlijk!", "No, delicious!")]),
    choice("Die of dat?", "Die or dat?", [
      CH("de vrouw ___ naast mij woont", ["die", "dat"], 0, None, ("de vrouw → die.", "de-word.")),
      CH("het boek ___ ik lees", ["dat", "die"], 0, None, ("het boek → dat.", "het-word.")),
      CH("de kinderen ___ buiten spelen", ["die", "dat"], 0, None, ("meervoud → die.", "plural.")),
      CH("het huis ___ te koop staat", ["dat", "die"], 0, None, ("het huis → dat.", "het-word.")),
      CH("de stad ___ ik woon", ["waar", "die", "dat"], 0, None, ("plaats → waar.", "place → waar.")),
      CH("de huizen ___ te koop staan", ["die", "dat"], 0, None, ("meervoud → die, ook bij het-woorden.", "plural → die."))]),
    choice("Waar staat het werkwoord?", "Where's the verb?", [
      CH(None, ["De man die naast mij woont, heet Henk.", "De man die woont naast mij, heet Henk."], 0, "The man who lives next to me is called Henk.", ("Werkwoord achteraan in de bijzin.", "Verb at the end.")),
      CH(None, ["Het fietspad dat naar school gaat, is nieuw.", "Het fietspad dat gaat naar school, is nieuw."], 0, "The bike path that goes to school is new.", ("gaat achteraan.", "Verb at the end.")),
      CH(None, ["De taart die je hebt gebakken, is lekker.", "De taart die je gebakken hebt, is lekker.", "Allebei goed"], 2, "The cake you baked is tasty.", ("Bij twee werkwoorden mag allebei (16.12).", "Both orders are fine."))]),
    order([(["de", "buurman", "die", "altijd", "helpt", "heet", "Henk"], "De buurman die altijd helpt heet Henk.", "The neighbor who always helps is called Henk."),
           (["Utrecht", "is", "de", "stad", "waar", "ik", "woon"], "Utrecht is de stad waar ik woon.", "Utrecht is the city where I live.")]),
    review([
      CH("___ huis is mooi. (11.9: this, het-woord)", ["Dit", "Deze"], 0, None, ("het → dit.", "dit.")),
      CH("Ik weet niet ___ hij komt. (16.5: whether)", ["of", "dat", "die"], 0, None, ("of = whether.", "of.")),
      CH("een ___ huis (16.8: groot)", ["groot", "grote"], 0, None, ("een + het-woord: geen -e.", "no -e.")),
      CH("De man ___ daar staat, ken ik niet.", ["die", "dat"], 0, None, ("de man → die.", "die.")),
      CH("Gefeliciteerd ___ je moeder! (18.1)", ["met", "voor", "van"], 0, None, ("met.", "met."))]),
    say([("Describe your neighbor with die.", "Mijn buurman is een man die …"), ("Say: Utrecht is the city where I live.", "Utrecht is de stad waar ik woon."), ("Describe a thing you like with dat.", "Het … dat ik heb, is …")]),
  ])

# ---------------------------------------------------------------- 18.5
lessons["t18-05"] = dict(number="18.5", nl="Hoe werkt Nederland?", en="How the Netherlands is governed: king, government, parliament, municipality",
  goals=["Know the basics: king, cabinet, Tweede and Eerste Kamer", "Know what the gemeente, provincie and waterschap do", "Read a short factual text about politics"],
  sections=[
    vocab([V("de koning", "the king", "duh KOH-ning"), V("de regering", "the government (king + ministers)", "duh ruh-KHAY-ring"), V("de minister-president", "the prime minister", "duh mee-NIS-tur-pray-zee-DENT"),
           V("de Tweede Kamer", "the House of Representatives (150 seats)", "duh TVAY-duh KAH-mur"), V("de Eerste Kamer", "the Senate (75 seats)", "duh AYR-stuh KAH-mur"),
           V("de wet", "the law", "duh WET"), V("de gemeenteraad", "the municipal council", "duh khuh-MAYN-tuh-raaht"), V("de burgemeester", "the mayor", "duh bur-khuh-MAY-stur"),
           V("de provincie", "the province", "duh proh-VIN-see"), V("het waterschap", "the water board", "ut WAH-tur-skhahp")]),
    info("Wie doet wat?", "Who does what?", tableNl=True, table=[
      ["wie", "wat", "VS (ongeveer)"], ["de koning (Willem-Alexander, sinds 2013)", "staatshoofd; heeft geen politieke macht", "—"], ["de regering: koning + ministers", "bestuurt het land; maakt wetsvoorstellen", "the administration"],
      ["de minister-president", "leidt de ministers", "≈ president (but not head of state)"], ["Tweede Kamer, 150 leden", "rechtstreeks gekozen; maakt en verandert wetten, controleert de regering", "≈ House"],
      ["Eerste Kamer, 75 leden", "gekozen door de Provinciale Staten; zegt ja of nee tegen wetten", "≈ Senate"], ["gemeente: gemeenteraad + burgemeester + wethouders", "jouw stad of dorp: afval, paspoort, parken, bijstand", "city/county"],
      ["provincie: Provinciale Staten", "wegen, natuur, openbaar vervoer in de regio", "≈ state (but much less power)"], ["waterschap", "dijken, waterpeil, schoon water", "—"]], paragraphs=[
      "The Netherlands is a parliamentary democracy with a king: a constitutional monarchy. The king signs laws, but the ministers are responsible. The Tweede Kamer and the Eerste Kamer together are called the Staten-Generaal (the parliament).",
      "A law: a minister writes a proposal → the Tweede Kamer discusses and can change it → the Eerste Kamer says yes or no. Elections for the Tweede Kamer are in principle every four years.",
      "The government sits in The Hague (Den Haag); the capital is Amsterdam. Compare: in the US the president is head of state and leads the government; here those are two different people. And the 12 provinces have far less power than US states.",
      "The burgemeester (mayor) isn't elected by the people: they're appointed by the government (de Kroon). The gemeenteraad is elected."]),
    text("Een tekst in makkelijke taal", "A text in easy language", [
      L("Nederland heeft een koning. De koning heet Willem-Alexander. Hij heeft geen politieke macht.", "The Netherlands has a king. The king is called Willem-Alexander. He has no political power.", "tekst"),
      L("De ministers besturen het land. Samen met de koning zijn zij de regering.", "The ministers run the country. Together with the king they are the government.", "tekst"),
      L("Het parlement heeft twee delen: de Tweede Kamer en de Eerste Kamer. De Tweede Kamer heeft 150 leden. De Eerste Kamer heeft 75 leden.", "The parliament has two parts: the Tweede Kamer and the Eerste Kamer. The Tweede Kamer has 150 members. The Eerste Kamer has 75 members.", "tekst"),
      L("In je eigen gemeente beslist de gemeenteraad over dingen dicht bij huis, zoals het afval en de parken.", "In your own municipality the council decides about things close to home, like trash and parks.", "tekst")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De koning maakt de politieke beslissingen.", False, "The king makes the political decisions.", "Nee, de ministers. De koning heeft geen politieke macht.", "No, the ministers."),
      TF("De Tweede Kamer heeft 150 leden.", True, "The Tweede Kamer has 150 members.", "Ja.", "Yes."),
      TF("Je kiest de Eerste Kamer rechtstreeks.", False, "You elect the Eerste Kamer directly.", "Nee, de Provinciale Staten kiezen de Eerste Kamer.", "No, the provincial councils do."),
      TF("De regering zit in Den Haag.", True, "The government sits in The Hague.", "Ja. De hoofdstad is Amsterdam.", "Yes. The capital is Amsterdam."),
      TF("Het waterschap zorgt voor de dijken.", True, "The water board takes care of the dikes.", "Ja.", "Yes."),
      TF("De burgemeester wordt gekozen door de inwoners.", False, "The mayor is elected by the residents.", "Nee, benoemd door de regering (de Kroon).", "No, appointed.")]),
    match("Wie doet wat?", "Who does what?", [["de gemeente", "trash and passports"], ["het waterschap", "dikes and water levels"], ["de Tweede Kamer", "makes and changes laws"], ["de Eerste Kamer", "says yes or no to laws"], ["de koning", "head of state"], ["de minister-president", "leads the ministers"]]),
    review([
      CH("De hoofdstad van Utrecht (provincie) is … (17.3)", ["Utrecht", "Amersfoort"], 0, None, ("Utrecht.", "Utrecht.")),
      CH("De Tweede Kamer is ___ dan de Eerste Kamer. (17.4: groot)", ["groter", "grootst", "zo groot"], 0, None, ("150 > 75.", "groter.")),
      CH("de koning ___ geen politieke macht heeft (18.4/16.5)", ["die", "dat"], 0, None, ("de koning → die.", "die.")),
      CH("Wie haalt het afval op? (12.6)", ["de gemeente", "de Tweede Kamer"], 0, None, ("de gemeente.", "municipality.")),
      CH("Waar meld je discriminatie? (18.3)", ["politie of antidiscriminatievoorziening", "de koning"], 0, None, ("melden.", "report."))]),
    say([("Say who the head of state is.", "De koning is het staatshoofd."), ("Say how many members the Tweede Kamer has.", "De Tweede Kamer heeft 150 leden."), ("Say one thing your gemeente does.", "De gemeente haalt het afval op.")]),
  ])

# ---------------------------------------------------------------- 18.6
lessons["t18-06"] = dict(number="18.6", nl="Mag ik stemmen?", en="Elections: who may vote where",
  goals=["Know who may vote in which election", "Know what you need: stempas and ID", "Understand an invitation to vote"],
  sections=[
    vocab([V("de verkiezing", "the election", "duh vur-KEE-zing"), V("stemmen", "to vote", "STEM-muh"), V("het stembureau", "the polling station", "ut STEM-buu-roh"),
           V("de stempas", "the voting pass (sent to your home)", "duh STEM-pahs"), V("het stembiljet", "the ballot", "ut STEM-bil-yet"), V("de kandidaat", "the candidate", "duh kahn-dee-DAAHT"),
           V("de partij", "the (political) party", "duh pahr-TEI"), V("de verblijfsvergunning", "the residence permit", "duh vur-BLEIFS-vur-khun-ning"), V("kiezen", "to choose · elect", "KEE-zuh"),
           V("geheim", "secret", "khuh-HEIM")]),
    info("Wie mag waar stemmen?", "Who may vote where?", tableNl=True, table=[
      ["verkiezing", "EU-burger", "VS e.a."],
      ["Tweede Kamer", "nee", "nee"], ["Provinciale Staten", "nee", "nee"],
      ["waterschap", "ja", "ja *"],
      ["gemeenteraad", "ja", "ja **"], ["Europees Parlement", "ja", "nee"]], paragraphs=[
      "Dutch citizens may vote in all of these elections. 'VS e.a.' = the US and other countries outside the EU. * = with a valid residence permit (verblijfsvergunning). ** = after at least five years of uninterrupted legal residence in the Netherlands. EU citizens vote for the European Parliament in one country only.",
      "You must be 18 or older on election day and registered at an address in the Netherlands. Sources: Rijksoverheid, 'Wie mag stemmen?' and the Kieswet (via parlement.com).",
      "Next election: Wednesday, March 17, 2027 — Provinciale Staten and waterschap together. Most polling stations are open from 7:30 to 21:00 (7:30 a.m.–9 p.m.). Taylor, an American with a residence permit, may vote for the waterschap but not for the Provinciale Staten.",
      "Before the election you get a stempas at home (for 2027: by March 3). Take your stempas AND a valid ID to the polling station. You can vote at any polling station in your own municipality.",
      "In the booth you color the circle next to ONE candidate red. Your vote is secret: nobody may watch, and you don't have to tell anyone. Voting isn't compulsory.",
      "Compare: in the US you often register to vote yourself; here registration at the gemeente (BRP) is enough — the stempas comes automatically."]),
    text("Een gesprek over de verkiezingen", "A conversation about the elections", [
      L("Ga jij in maart stemmen?", "Are you going to vote in March?", "Romy"),
      L("Mag dat dan? Ik ben Amerikaan.", "Am I allowed? I'm American.", "Taylor"),
      L("Voor het waterschap wel, met een verblijfsvergunning. Voor de provincie niet.", "For the water board yes, with a residence permit. Not for the province.", "Romy"),
      L("En voor de gemeenteraad?", "And for the municipal council?", "Taylor"),
      L("Als je vijf jaar in Nederland woont. Jij woont hier pas twee jaar, dus de volgende keer misschien.", "Once you've lived in the Netherlands for five years. You've only lived here for two years, so maybe next time.", "Romy"),
      L("Wat moet ik meenemen?", "What do I have to bring?", "Taylor"),
      L("Je stempas en je paspoort of verblijfsdocument. En dan kleur je één rondje rood.", "Your voting pass and your passport or residence document. And then you color one circle red.", "Romy")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor mag in 2027 stemmen voor het waterschap.", True, "Taylor may vote for the water board in 2027.", "Ja, met een geldige verblijfsvergunning.", "Yes, with a valid residence permit."),
      TF("Taylor mag stemmen voor de Provinciale Staten.", False, "Taylor may vote for the provincial council.", "Nee, alleen Nederlanders.", "No, only Dutch citizens."),
      TF("Voor de gemeenteraad moet Taylor vijf jaar in Nederland wonen.", True, "For the municipal council Taylor must have lived in NL for five years.", "Ja.", "Yes."),
      TF("Je hebt alleen een stempas nodig.", False, "You only need a voting pass.", "Nee, ook een geldig identiteitsbewijs.", "No, also a valid ID."),
      TF("Stemmen is verplicht.", False, "Voting is compulsory.", "Nee.", "No."),
      TF("Je kleurt één rondje rood.", True, "You color one circle red.", "Ja, bij één kandidaat.", "Yes, next to one candidate.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Een Duitse vrouw woont een jaar in Utrecht. Mag ze voor de gemeenteraad stemmen?", ["ja, ze is EU-burger", "nee", "pas na vijf jaar"], 0, None, ("EU-burgers mogen meteen.", "EU citizens may.")),
      CH("Een Amerikaan woont zes jaar legaal in Nederland. Gemeenteraad?", ["ja", "nee"], 0, None, ("Na 5 jaar: ja.", "After 5 years: yes.")),
      CH("Een Amerikaan zonder Nederlands paspoort: Tweede Kamer?", ["nee", "ja"], 0, None, ("Alleen Nederlanders.", "Dutch only.")),
      CH("De stembureaus zijn op 17 maart 2027 meestal open tot …", ["21.00 uur", "17.00 uur", "12.00 uur"], 0, None, ("7.30–21.00 uur.", "Until 9 p.m.")),
      CH("Mag iemand meekijken in het stemhokje?", ["nee, de stem is geheim", "ja, je partner", "ja, de burgemeester"], 0, None, ("Geheim.", "Secret."))]),
    review([
      CH("Wie kiest de Eerste Kamer? (18.5)", ["de Provinciale Staten", "alle inwoners"], 0, None, ("Provinciale Staten.", "Provincial councils.")),
      CH("Ik woon hier ___ 2025. (17.10)", ["sinds", "al", "over"], 0, None, ("sinds + jaartal.", "since → sinds.")),
      CH("de kandidaat ___ ik kies (18.4)", ["die", "dat"], 0, None, ("de kandidaat → die.", "die.")),
      CH("het stembureau ___ bij school is (18.4)", ["dat", "die"], 0, None, ("het stembureau → dat.", "dat.")),
      CH("Ik weet niet ___ ik mag stemmen. (16.5)", ["of", "dat"], 0, None, ("of = whether.", "of."))]),
    say([("Ask if you may vote.", "Mag ik stemmen?"), ("Say what you need to bring.", "Ik moet mijn stempas en mijn ID meenemen."), ("Say for which election you may vote.", "Ik mag stemmen voor het waterschap.")]),
  ])

# ---------------------------------------------------------------- 18.7
lessons["t18-07"] = dict(number="18.7", nl="Niet of geen?", en="Negation: niet or geen, and where niet goes",
  goals=["Choose geen (instead of een / no article) or niet", "Put niet in the right place", "Answer questions with nee + a full sentence"],
  sections=[
    info("Geen of niet?", "Geen or niet?", tableNl=True, table=[
      ["", "regel", "voorbeeld"], ["geen", "= niet + een, of een zelfstandig naamwoord zonder lidwoord", "Ik heb geen auto. Ik drink geen koffie."],
      ["niet", "alle andere gevallen", "Ik kom niet. Het is niet koud. Ik heb de auto niet."]], paragraphs=[
      "geen: before a noun with een or with no article: een auto → geen auto; koffie → geen koffie; vrienden → geen vrienden. English: no / not a / not any.",
      "niet: with verbs, adjectives, names and nouns with de/het/mijn/die: Ik ken Henk niet. Dat is niet mijn fiets. De trein rijdt niet.",
      "Where does niet go? Rule of thumb: at the end of the sentence (Ik zie hem niet. Ik werk vandaag niet.), BUT before: an adjective (niet duur), a preposition phrase (niet naar huis, niet in Utrecht), the second verb at the end (Ik heb niet gewerkt. Ik kan niet komen.) and a separable prefix (Ik bel je niet op).",
      "Don't use 'niet een' when you mean 'no': not 'Ik heb niet een auto' → Ik heb geen auto.",
      "Extra: nooit (never), niemand (nobody), niets/niks (nothing), nergens (nowhere). Dutch never uses two negatives: Ik zie niemand. (not 'ik zie niet niemand')."],
      examples=[("Ik heb geen tijd.", "I don't have time."), ("Ik heb vandaag niet gewerkt.", "I didn't work today."), ("Dat is niet waar.", "That's not true.")]),
    text("Nee, nee, nee", "No, no, no", [
      L("Heb je een auto?", "Do you have a car?", "Daan"),
      L("Nee, ik heb geen auto. Ik fiets.", "No, I don't have a car. I bike.", "Taylor"),
      L("Ga je morgen naar Amsterdam?", "Are you going to Amsterdam tomorrow?", "Daan"),
      L("Nee, ik ga niet naar Amsterdam. Ik moet werken.", "No, I'm not going to Amsterdam. I have to work.", "Taylor"),
      L("Ken je mijn zus?", "Do you know my sister?", "Daan"),
      L("Nee, ik ken haar niet. Ik heb haar nog nooit gezien.", "No, I don't know her. I've never seen her.", "Taylor"),
      L("Drink je koffie?", "Do you drink coffee?", "Daan"),
      L("Nee, geen koffie, ik drink thee. Koffie vind ik niet lekker.", "No, no coffee, I drink tea. I don't like coffee.", "Taylor")]),
    choice("Geen of niet?", "Geen or niet?", [
      CH("Ik heb ___ fiets.", ["geen", "niet"], 0, None, ("een fiets → geen fiets.", "een → geen.")),
      CH("Ik kom morgen ___.", ["niet", "geen"], 0, None, ("werkwoord → niet.", "verb → niet.")),
      CH("Het is ___ duur.", ["niet", "geen"], 0, None, ("bijvoeglijk naamwoord → niet.", "adjective → niet.")),
      CH("Ik drink ___ alcohol.", ["geen", "niet"], 0, None, ("zonder lidwoord → geen.", "no article → geen.")),
      CH("Dat is ___ mijn tas.", ["niet", "geen"], 0, None, ("mijn tas → niet.", "with mijn → niet.")),
      CH("Ik heb ___ kinderen.", ["geen", "niet"], 0, None, ("meervoud zonder lidwoord → geen.", "geen.")),
      CH("Ik ken Henk ___.", ["niet", "geen"], 0, None, ("naam → niet.", "name → niet."))]),
    choice("Waar staat niet?", "Where does niet go?", [
      CH(None, ["Ik heb niet gewerkt.", "Ik heb gewerkt niet."], 0, "I didn't work.", ("niet voor het tweede werkwoord.", "Before the 2nd verb.")),
      CH(None, ["Ik ga niet naar huis.", "Ik ga naar huis niet."], 0, "I'm not going home.", ("niet voor een voorzetsel.", "Before a preposition.")),
      CH(None, ["Ik bel je niet op.", "Ik bel niet je op."], 0, "I won't call you.", ("niet voor het scheidbare deel.", "Before the prefix.")),
      CH(None, ["Ik zie hem niet.", "Ik zie niet hem."], 0, "I don't see him.", ("niet aan het eind.", "At the end."))]),
    order([(["ik", "heb", "vandaag", "geen", "tijd"], "Ik heb vandaag geen tijd.", "I don't have time today."),
           (["ik", "kan", "morgen", "niet", "komen"], "Ik kan morgen niet komen.", "I can't come tomorrow."),
           (["ik", "heb", "haar", "nog", "nooit", "gezien"], "Ik heb haar nog nooit gezien.", "I've never seen her.")]),
    review([
      CH("de vrouw ___ ik niet ken (18.4)", ["die", "dat"], 0, None, ("de vrouw → die.", "die.")),
      CH("Ik ___ niet te werken. (11.5: not have to)", ["hoef", "moet"], 0, None, ("niet hoeven … te.", "hoef.")),
      CH("Ik bel je morgen ___. (11.3)", ["op", "aan", "uit"], 0, None, ("opbellen.", "op.")),
      CH("Ik heb haar ___. (zien, perfectum)", ["gezien", "gezag", "gezeen"], 0, None, ("zien → gezien.", "gezien.")),
      CH("Mag Taylor stemmen voor de Tweede Kamer? (18.6)", ["Nee, niet", "Ja"], 0, None, ("Alleen Nederlanders.", "Dutch only."))]),
    say([("Say you don't have a car.", "Ik heb geen auto."), ("Say you can't come tomorrow.", "Ik kan morgen niet komen."), ("Say you don't like coffee.", "Ik vind koffie niet lekker.")]),
  ])

# ---------------------------------------------------------------- 18.8
lessons["t18-08"] = dict(number="18.8", nl="Meedoen in de buurt", en="Volunteering and clubs",
  goals=["Talk about clubs (verenigingen) and volunteer work", "Understand a short volunteer ad", "Say what you would like to do and when you're available"],
  sections=[
    vocab([V("de vereniging", "the club · association", "duh vur-AY-nee-khing"), V("het lid", "the member", "ut LIT"), V("de contributie", "the membership fee", "duh kon-tree-BUU-tsee"),
           V("het vrijwilligerswerk", "volunteer work", "ut vrei-WIL-luh-khurs-werk"), V("de vrijwilliger", "the volunteer", "duh vrei-WIL-luh-khur"), V("meedoen", "to take part", "MAY-doon"),
           V("het buurthuis", "the community center", "ut BUURT-hœys"), V("beschikbaar", "available", "buh-SKHIK-baar"), V("de kantine", "the (sports club) canteen", "duh kahn-TEE-nuh"),
           V("ervaring", "experience", "ur-VAH-ring")]),
    info("Verenigingen en vrijwilligers", "Clubs and volunteers", paragraphs=[
      "The Netherlands has a club for almost everything: football, korfbal, hockey, choirs, chess, garden plots (volkstuin). You become a member (lid) and pay a contributie (a membership fee per year or month).",
      "Many clubs run on volunteers: parents drive kids to matches, members work a shift in the kantine or help with training. It's a great way to meet people and practice Dutch.",
      "Volunteer work is also common outside clubs: at the food bank (voedselbank), the library's language café (16.6), the community center (het buurthuis), an animal shelter or a care home. Your gemeente or a local volunteer center (vrijwilligerscentrale) often has a vacancy site.",
      "Some volunteer jobs with children or vulnerable people ask for a VOG (Verklaring Omtrent het Gedrag, a certificate of good conduct). The organization will tell you.",
      "Compare: like volunteering through a church or school in Tennessee — here it's more often organized through clubs and the neighborhood."]),
    text("Vrijwilliger gezocht!", "Volunteer wanted!", [
      L("Buurthuis De Linde zoekt vrijwilligers voor het Taalcafé op dinsdagavond (19.00–21.00 uur).", "Community center De Linde is looking for volunteers for the Language Café on Tuesday evening (7–9 p.m.).", "advertentie"),
      L("Wat doe je? Je praat met mensen die Nederlands leren. Ervaring is niet nodig.", "What do you do? You talk with people who are learning Dutch. Experience isn't necessary.", "advertentie"),
      L("Interesse? Mail naar Ilse: vrijwilligers@buurthuis-delinde.nl", "Interested? Email Ilse: vrijwilligers@buurthuis-delinde.nl", "advertentie")],
      "Made-up ad and address."),
    text("Bij de hockeyclub", "At the hockey club", [
      L("Welkom bij de club! Je dochter wil lid worden?", "Welcome to the club! Your daughter wants to become a member?", "Ilse"),
      L("Ja, en ik wil graag helpen. Wat kan ik doen?", "Yes, and I'd like to help. What can I do?", "Taylor"),
      L("We zoeken altijd mensen voor de kantine. Eén keer per maand, op zaterdagochtend.", "We're always looking for people for the canteen. Once a month, on Saturday morning.", "Ilse"),
      L("Dat kan ik wel. Maar mijn Nederlands is nog niet perfect.", "I can do that. But my Dutch isn't perfect yet.", "Taylor"),
      L("Geen probleem! Zo leer je het juist.", "No problem! That's exactly how you learn it.", "Ilse")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Het Taalcafé is op dinsdagavond.", True, "The Language Café is on Tuesday evening.", "Ja, van 19.00 tot 21.00 uur.", "Yes, 7–9 p.m."),
      TF("Voor het Taalcafé heb je ervaring nodig.", False, "You need experience for the Language Café.", "Nee, ervaring is niet nodig.", "No, not necessary."),
      TF("Taylor gaat elke zaterdag in de kantine werken.", False, "Taylor will work in the canteen every Saturday.", "Nee, één keer per maand.", "No, once a month."),
      TF("Ilse vindt het niet erg dat Taylor nog Nederlands leert.", True, "Ilse doesn't mind that Taylor is still learning Dutch.", "Ja: 'Geen probleem!'", "Yes: no problem."),
      TF("Als lid betaal je contributie.", True, "As a member you pay a fee.", "Ja.", "Yes.")]),
    choice("Wat klopt?", "What's right?", [
      CH("Wat betaal je aan een vereniging?", ["contributie", "huur", "eigen risico"], 0, None, ("contributie.", "membership fee.")),
      CH("Een VOG is …", ["een verklaring dat je geen problemen met justitie hebt", "een sportclub", "een soort verzekering"], 0, None, ("Verklaring Omtrent het Gedrag.", "certificate of good conduct.")),
      CH("Je wilt helpen maar hebt weinig tijd. Je zegt:", ["Ik ben één keer per maand beschikbaar.", "Ik ben nooit lid.", "Ik heb geen vereniging."], 0, None, ("beschikbaar = available.", "available."))]),
    review([
      CH("Ik heb ___ ervaring. (18.7)", ["geen", "niet"], 0, None, ("geen + zelfstandig naamwoord.", "geen.")),
      CH("mensen ___ Nederlands leren (18.4)", ["die", "dat"], 0, None, ("meervoud → die.", "die.")),
      CH("Ik wil helpen ___ mensen te ontmoeten. (14.11)", ["om", "voor", "omdat"], 0, None, ("om … te.", "om.")),
      CH("Mijn Nederlands is ___ niet perfect. (yet)", ["nog", "al", "pas"], 0, None, ("nog niet = not yet.", "nog.")),
      CH("Gratis Nederlands oefenen kan in … (16.6)", ["een taalcafé", "de kantine van de bank"], 0, None, ("taalcafé.", "language café."))]),
    say([("Say you'd like to volunteer.", "Ik wil graag vrijwilligerswerk doen."), ("Say when you're available.", "Ik ben op zaterdag beschikbaar."), ("Ask how much the membership fee is.", "Hoeveel is de contributie?")]),
  ])

# ---------------------------------------------------------------- 18.9
lessons["t18-09"] = dict(number="18.9", nl="Wat vind jij?", en="Giving your opinion, agreeing and disagreeing",
  goals=["Give your opinion: Ik vind dat …, Volgens mij …", "Agree and disagree politely", "Give a reason with omdat/want"],
  sections=[
    vocab([V("vinden", "to think · find (opinion)", "VIN-duh"), V("volgens mij", "in my opinion", "VOL-khuns MEI"), V("het eens zijn met", "to agree with", "ut AYNS zein met"),
           V("het oneens zijn", "to disagree", "ut on-AYNS zein"), V("gelijk hebben", "to be right", "khuh-LEIK heb-buh"), V("het voordeel", "the advantage", "ut VOHR-dayl"),
           V("het nadeel", "the disadvantage", "ut NAH-dayl"), V("misschien", "maybe", "mis-SKHEEN"), V("eigenlijk", "actually", "EI-khuh-luhk"), V("daarom", "that's why", "DAAHR-om")]),
    info("Je mening geven", "Giving your opinion", tableNl=True, table=[
      ["", "zin", "let op"], ["mening", "Ik vind dat het te druk is.", "dat → werkwoord achteraan (16.5)"], ["mening", "Ik vind het te druk.", "zonder dat: gewone volgorde"],
      ["mening", "Volgens mij is dat niet waar.", "inversie na volgens mij (11.2)"], ["eens", "Ik ben het met je eens. / Dat vind ik ook.", ""],
      ["oneens", "Ik ben het niet met je eens. / Dat vind ik niet.", "beleefd: Ik zie het anders."], ["half", "Dat is waar, maar …", ""]], paragraphs=[
      "vinden = to have an opinion: Ik vind de film leuk. Use denken for 'think = believe': Ik denk dat hij morgen komt.",
      "Give a reason: Ik vind fietsen fijn, want het is gezond. / … omdat het gezond is. (14.6, 16.5).",
      "Polite disagreement, Dutch style: say it clearly but friendly: 'Dat zie ik anders' or 'Ik ben het niet helemaal met je eens.' Everyone may have their own opinion — that's normal in a Dutch meeting or at a birthday."],
      examples=[("Ik vind dat de stad meer fietspaden moet hebben.", "I think the city should have more bike paths."), ("Volgens mij heb je gelijk.", "I think you're right."), ("Dat zie ik anders.", "I see that differently.")]),
    text("Een discussie in het buurthuis", "A discussion at the community center", [
      L("De gemeente wil een parkeergarage bouwen bij het park. Wat vinden jullie?", "The municipality wants to build a parking garage by the park. What do you all think?", "Ilse"),
      L("Ik vind het een goed idee. Er is nu te weinig parkeerplek.", "I think it's a good idea. There's too little parking now.", "buurman Henk"),
      L("Ik ben het niet met je eens. Volgens mij moeten er juist minder auto's komen.", "I don't agree with you. I think there should actually be fewer cars.", "Romy"),
      L("Wat vind jij, Taylor?", "What do you think, Taylor?", "Ilse"),
      L("Dat is moeilijk. Een voordeel is dat de straten rustiger worden. Een nadeel is dat het park kleiner wordt. Daarom ben ik eigenlijk tegen.", "That's hard. An advantage is that the streets get quieter. A disadvantage is that the park gets smaller. That's why I'm actually against it.", "Taylor"),
      L("Duidelijk. Dan schrijf ik dat op voor de gemeenteraad.", "Clear. Then I'll write that down for the municipal council.", "Ilse")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Henk is voor de parkeergarage.", True, "Henk is in favor of the parking garage.", "Ja, hij vindt het een goed idee.", "Yes."),
      TF("Romy is het eens met Henk.", False, "Romy agrees with Henk.", "Nee, ze wil minder auto's.", "No."),
      TF("Taylor noemt een voordeel en een nadeel.", True, "Taylor names an advantage and a disadvantage.", "Ja.", "Yes."),
      TF("Taylor is voor de parkeergarage.", False, "Taylor is in favor of the garage.", "Nee, eigenlijk tegen.", "No, actually against.")]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Ik vind dat het park mooi is.", "Ik vind dat het park is mooi."], 0, "I think the park is beautiful.", ("dat → werkwoord achteraan.", "Verb at the end.")),
      CH(None, ["Volgens mij is het te duur.", "Volgens mij het is te duur."], 0, "In my opinion it's too expensive.", ("Inversie: is het.", "Inversion.")),
      CH(None, ["Ik ben het met je eens.", "Ik ben met je eens."], 0, "I agree with you.", ("het eens zijn met.", "Don't forget het.")),
      CH(None, ["Ik ben tegen, want het park wordt kleiner.", "Ik ben tegen, want het park kleiner wordt."], 0, "I'm against it, because the park gets smaller.", ("want: gewone volgorde (14.6).", "want: normal order."))]),
    review([
      CH("Er moeten ___ auto's komen. (17.4: fewer)", ["minder", "meer", "minst"], 0, None, ("minder = fewer.", "minder.")),
      CH("Ik heb ___ mening. (18.7)", ["een", "geen", "niet"], 0, None, ("Ik heb een mening.", "a.")),
      CH("De gemeenteraad wordt ___ door de inwoners. (18.5)", ["gekozen", "benoemd"], 0, None, ("gekozen.", "elected.")),
      CH("Ik ben het ___ met je eens. (18.7)", ["niet", "geen"], 0, None, ("niet.", "niet.")),
      CH("___ ben ik tegen. (that's why, inversie)", ["Daarom", "Omdat", "Want"], 0, None, ("Daarom + werkwoord.", "Daarom."))]),
    say([("Give your opinion about bikes in the city.", "Ik vind dat …"), ("Say you agree.", "Ik ben het met je eens."), ("Disagree politely.", "Dat zie ik anders.")]),
  ])

# ---------------------------------------------------------------- 18.10
lessons["t18-10"] = dict(number="18.10", nl="Ik wil een klacht indienen", en="Making a polite complaint by email or phone",
  goals=["Write a short, polite complaint email", "Say what's wrong, what you want and by when", "Use formal language with u"],
  sections=[
    vocab([V("de klacht", "the complaint", "duh KLAHKHT"), V("klagen", "to complain", "KLAH-khuh"), V("kapot", "broken", "kah-POT"), V("bestellen", "to order", "buh-STEL-luh"),
           V("terugsturen", "to send back", "tuh-RUKH-stuu-ruh"), V("het geld terug", "a refund", "ut KHELT tuh-RUKH"), V("de oplossing", "the solution", "duh OP-los-sing"),
           V("het ordernummer", "the order number", "ut OR-dur-num-mur"), V("zo snel mogelijk", "as soon as possible", "zoh SNEL MOH-khuh-luhk"), V("met vriendelijke groet", "kind regards", "met VREEN-duh-luh-kuh KHROOT")]),
    info("Een goede klacht", "A good complaint", paragraphs=[
      "Stay polite and short. A complaint email has four parts: 1) what you bought or what happened (with date and order number), 2) what's wrong, 3) what you want (repair, a new one, your money back), 4) by when. Use u and end with 'Met vriendelijke groet'.",
      "Useful phrases: Op 3 december heb ik … besteld. · Helaas is … kapot. · Ik wil graag mijn geld terug. · Kunt u dit binnen een week oplossen? · Ik hoor graag van u.",
      "Buying online or by phone from a business: you usually have 14 days to change your mind (bedenktijd), and a product must work as promised. Keep your receipt or order email.",
      "Not solved? Many shops and landlords have a complaints procedure. For problems with your rent or repairs, tenants can also go to the Huurcommissie.",
      "On the phone: 'Goedemorgen, u spreekt met Taylor Brooks. Ik bel over een bestelling.' Write down the name of the person and the date."]),
    text("Een klacht per e-mail", "A complaint by email", [
      L("Onderwerp: Klacht over bestelling 48213", "Subject: Complaint about order 48213", "e-mail"),
      L("Geachte heer, mevrouw,", "Dear Sir or Madam,", "e-mail"),
      L("Op 3 december heb ik bij u een waterkoker besteld (ordernummer 48213). Ik heb hem op 6 december ontvangen.", "On December 3 I ordered a kettle from you (order number 48213). I received it on December 6.", "e-mail"),
      L("Helaas werkt de waterkoker niet. Het lampje gaat niet aan en het water wordt niet warm.", "Unfortunately the kettle doesn't work. The light doesn't come on and the water doesn't get hot.", "e-mail"),
      L("Ik wil graag een nieuwe waterkoker, of mijn geld terug. Kunt u mij binnen een week laten weten wat de oplossing is?", "I'd like a new kettle or my money back. Could you let me know the solution within a week?", "e-mail"),
      L("Met vriendelijke groet, Taylor Brooks", "Kind regards, Taylor Brooks", "e-mail")],
      "Made-up shop and order number."),
    tf("Waar of niet waar?", "True or not true?", [
      TF("Taylor heeft de waterkoker op 6 december besteld.", False, "Taylor ordered the kettle on December 6.", "Nee, op 3 december besteld, op 6 december ontvangen.", "No, ordered Dec 3, received Dec 6."),
      TF("Het water wordt niet warm.", True, "The water doesn't get hot.", "Ja.", "Yes."),
      TF("Taylor wil een nieuwe waterkoker of het geld terug.", True, "Taylor wants a new kettle or a refund.", "Ja.", "Yes."),
      TF("Taylor schrijft informeel, met 'je'.", False, "Taylor writes informally, with je.", "Nee, formeel: Geachte heer, mevrouw / u.", "No, formal.")]),
    choice("Wat schrijf je?", "What do you write?", [
      CH("Begin van een formele klacht:", ["Geachte heer, mevrouw,", "Hoi!", "Hé jongens,"], 0, None, ("formeel.", "formal.")),
      CH("Je wilt je geld terug:", ["Ik wil graag mijn geld terug.", "Geef geld!", "Geld is kapot."], 0, None, ("beleefd.", "polite.")),
      CH("Einde van de e-mail:", ["Met vriendelijke groet,", "Doei!", "Tot zo!"], 0, None, ("formeel.", "formal.")),
      CH("Hoeveel dagen bedenktijd heb je meestal bij online kopen bij een bedrijf?", ["14", "3", "60"], 0, None, ("14 dagen.", "14 days.")),
      CH("Wat zet je in de e-mail?", ["datum en ordernummer", "je pincode", "je BSN"], 0, None, ("Nooit je pincode! (15.7)", "Never your PIN."))]),
    review([
      CH("Het lampje gaat ___ aan. (18.7)", ["niet", "geen"], 0, None, ("niet + scheidbaar deel.", "niet.")),
      CH("Op 3 december ___ ik een waterkoker besteld. (perfectum)", ["heb", "ben"], 0, None, ("hebben + besteld.", "heb.")),
      CH("de waterkoker ___ ik heb besteld (18.4)", ["die", "dat"], 0, None, ("de waterkoker → die.", "die.")),
      CH("Kunt u ___ een week antwoorden? (17.10)", ["binnen", "geleden", "sinds"], 0, None, ("binnen = within.", "binnen.")),
      CH("Formeel: ___ u mij helpen? (11.6)", ["Kunt", "Kan je"], 0, None, ("Kunt u.", "Kunt u."))]),
    say([("Start a complaint on the phone.", "Goedemorgen, ik bel over een bestelling."), ("Say what's wrong.", "Helaas werkt de waterkoker niet."), ("Say what you want.", "Ik wil graag mijn geld terug.")]),
  ])

# ---------------------------------------------------------------- 18.11
lessons["t18-11"] = dict(number="18.11", nl="Alle zinnen op een rij", en="A2 grammar review: word order in all kinds of sentences",
  goals=["Review the verb positions of A2: main clause, inversion, question, two verbs, clauses", "Choose the right linking word", "Build longer sentences yourself"],
  sections=[
    info("Waar staat het werkwoord? Het overzicht", "Where's the verb? The overview", tableNl=True, table=[
      ["soort zin", "voorbeeld", "les"], ["gewone zin", "Ik werk morgen in Utrecht.", "11.2"], ["inversie (iets anders eerst)", "Morgen werk ik in Utrecht.", "11.2"],
      ["vraag", "Werk jij morgen? / Waar werk jij morgen?", ""], ["twee werkwoorden", "Ik wil morgen werken. Ik heb gisteren gewerkt.", "11.5, 16.12"],
      ["scheidbaar", "Ik bel je morgen op. Ik wil je morgen opbellen.", "11.3"], ["en, maar, want, of, dus", "Ik werk, want ik heb geld nodig.", "14.6"],
      ["dat, of, omdat, als, wanneer", "… omdat ik geld nodig heb.", "14.8, 16.5"], ["die/dat/waar (betrekkelijk)", "de stad waar ik werk", "18.4"],
      ["om … te", "Ik werk om geld te verdienen.", "14.11"], ["bijzin eerst", "Als het regent, neem ik de bus.", "14.8"]], paragraphs=[
      "The big three: 1) main clause: the conjugated verb is in position 2. 2) A second verb (infinitive or participle) goes to the end. 3) In a subclause (dat, omdat, als, die …) ALL verbs go to the end.",
      "When the subclause comes first, the main clause starts with the verb: Als ik tijd heb, kom ik. (verb – comma – verb).",
      "Negation (18.7): niet usually at the end, but before the second verb, an adjective or a preposition."]),
    choice("Welke zin is goed?", "Which sentence is right?", [
      CH(None, ["Morgen ga ik naar Groningen.", "Morgen ik ga naar Groningen."], 0, "Tomorrow I'm going to Groningen.", ("Inversie.", "Inversion.")),
      CH(None, ["Ik blijf thuis, omdat ik ziek ben.", "Ik blijf thuis, omdat ik ben ziek."], 0, "I'm staying home because I'm sick.", ("omdat → werkwoord achteraan.", "Verb at end.")),
      CH(None, ["Als het mooi weer is, gaan we naar het strand.", "Als het mooi weer is, we gaan naar het strand."], 0, "If the weather's nice, we'll go to the beach.", ("Bijzin eerst → werkwoord, werkwoord.", "Verb, comma, verb.")),
      CH(None, ["Ik heb gisteren mijn moeder opgebeld.", "Ik heb gisteren opgebeld mijn moeder."], 0, "I called my mother yesterday.", ("Voltooid deelwoord achteraan.", "Participle at end.")),
      CH(None, ["Dat is de collega die mij heeft geholpen.", "Dat is de collega die heeft mij geholpen."], 0, "That's the colleague who helped me.", ("Bijzin: werkwoorden achteraan.", "Verbs at end.")),
      CH(None, ["Ik spaar om een fiets te kopen.", "Ik spaar om te kopen een fiets."], 0, "I'm saving to buy a bike.", ("om … te + infinitief achteraan.", "om … te + verb at end.")),
      CH(None, ["Ik denk dat ik morgen niet kan komen.", "Ik denk dat ik kan morgen niet komen."], 0, "I think I can't come tomorrow.", ("dat → werkwoorden achteraan.", "Verbs at end."))]),
    choice("Welk woord past?", "Which word fits?", [
      CH("Ik neem een paraplu mee, ___ het gaat regenen.", ["want", "omdat het", "dat"], 0, None, ("want + gewone volgorde.", "want.")),
      CH("Ik weet niet ___ de winkel open is.", ["of", "want", "die"], 0, None, ("of = whether.", "of.")),
      CH("Het meisje ___ daar fietst, is mijn nichtje.", ["dat", "die"], 0, None, ("het meisje → dat.", "het-word.")),
      CH("___ ik klaar ben met werken, bel ik je.", ["Als", "Want", "Dus"], 0, None, ("Als + bijzin.", "als.")),
      CH("Het regent, ___ ik neem de bus.", ["dus", "omdat", "als"], 0, None, ("dus + gewone volgorde.", "dus."))]),
    order([(["als", "ik", "tijd", "heb", "kom", "ik", "langs"], "Als ik tijd heb kom ik langs.", "If I have time, I'll drop by."),
           (["ik", "denk", "dat", "het", "morgen", "gaat", "regenen"], "Ik denk dat het morgen gaat regenen.", "I think it's going to rain tomorrow."),
           (["gisteren", "heb", "ik", "de", "hele", "dag", "gewerkt"], "Gisteren heb ik de hele dag gewerkt.", "Yesterday I worked all day."),
           (["de", "fiets", "die", "ik", "heb", "gekocht", "is", "blauw"], ["De fiets die ik heb gekocht is blauw.", "De fiets die ik gekocht heb is blauw."], "The bike I bought is blue.")]),
    conj([
      ("Gisteren ___ ik naar de markt. (gaan, verleden tijd)", "gaan", "ging", "Yesterday I went to the market.", "gaan → ging (15.8).", "Irregular past."),
      ("Wij ___ vorig jaar in Utrecht. (wonen, verleden tijd)", "wonen", "woonden", "Last year we lived in Utrecht.", "wonen → woonden (15.5).", "Regular past, plural."),
      ("Ik heb de film al ___. (zien)", "zien", "gezien", "I've already seen the film.", "zien → gezien.", "Participle."),
      ("Ze is gisteren naar huis ___. (fietsen)", "fietsen", "gefietst", "She biked home yesterday.", "fietsen → gefietst ('t kofschip).", "Participle with -t."),
      ("___ je me morgen helpen? (kunnen, jij)", "kunnen", "Kun", "Can you help me tomorrow?", "Kun je …? (inversie: geen -t).", "No -t with je after the verb.")]),
    review([
      CH("geen of niet: Ik heb ___ zin. (18.7)", ["geen", "niet"], 0, None, ("geen.", "geen.")),
      CH("Ik vind ___ het te duur is. (18.9)", ["dat", "of"], 0, None, ("dat.", "dat.")),
      CH("Amsterdam is ___ dan Assen. (17.4)", ["groter", "grootst", "zo groot"], 0, None, ("-er + dan.", "groter.")),
      CH("Morgen ___ het regenen. (17.7)", ["gaat", "zal gaan"], 0, None, ("gaan + infinitief.", "gaat.")),
      CH("Een klacht begin je met … (18.10)", ["Geachte heer, mevrouw,", "Hoi"], 0, None, ("formeel.", "formal."))]),
    say([("Say what you'll do if the weather is nice.", "Als het mooi weer is, …"), ("Say why you're learning Dutch with omdat.", "Ik leer Nederlands omdat …"), ("Describe someone with die.", "… is iemand die …")]),
  ])

# ---------------------------------------------------------------- 18.12
lessons["t18-12"] = dict(number="18.12", nl="De melodie van het Nederlands", en="Sounds: intonation in questions, statements and lists",
  goals=["Hear rising and falling intonation", "Stress the important word in a sentence", "Sound friendly when you're direct"],
  sections=[
    info("Omhoog of omlaag?", "Up or down?", paragraphs=[
      "Statement: the melody goes down at the end: Ik woon in Utrecht. ↘",
      "Yes/no question: the melody often goes up at the end: Woon je in Utrecht? ↗",
      "Question with a question word (wie, wat, waar, wanneer, hoe …): it usually starts high and goes down: Waar woon je? ↘",
      "Lists: up, up … down at the last one: Ik koop brood ↗, kaas ↗ en melk ↘.",
      "Stress: the most important or new word gets the stress: Ik woon in UTRECHT (not in Amsterdam). IK woon in Utrecht (not my sister).",
      "Friendly but direct: a short sentence with a friendly melody and words like even, toch, hoor and wel softens it: Kun je even helpen? · Dat is toch niet erg. · Nee hoor, geen probleem.",
      "Compare: American English often ends statements with a rise ('uptalk'). In Dutch a rise can make a statement sound like a question — so let your statements go down."],
      examples=[("Kom je ook? ↗", "Are you coming too?"), ("Wanneer kom je? ↘", "When are you coming?"), ("Nee hoor, dat is goed.", "No really, that's fine.")]),
    repeat([("Ik woon in Utrecht.", "I live in Utrecht."), ("Woon je in Utrecht?", "Do you live in Utrecht?"), ("Waar woon je?", "Where do you live?"),
            ("Ik koop brood, kaas en melk.", "I'm buying bread, cheese and milk."), ("Kun je even helpen?", "Can you help for a moment?"), ("Nee hoor, geen probleem.", "No really, no problem.")]),
    choice("Omhoog of omlaag aan het eind?", "Up or down at the end?", [
      CH("Kom je morgen?", ["omhoog ↗", "omlaag ↘"], 0, None, ("ja/nee-vraag → vaak omhoog.", "Yes/no question: up.")),
      CH("Ik kom morgen.", ["omlaag ↘", "omhoog ↗"], 0, None, ("mededeling → omlaag.", "Statement: down.")),
      CH("Hoe laat kom je?", ["omlaag ↘", "omhoog ↗"], 0, None, ("vraagwoord → meestal omlaag.", "Question word: down.")),
      CH("Ik heb appels, peren en … bananen.", ["bananen ↘ (omlaag)", "bananen ↗ (omhoog)"], 0, None, ("laatste van de lijst → omlaag.", "Last item: down."))]),
    choice("Welk woord krijgt de klemtoon?", "Which word gets the stress?", [
      CH("Woon je in Amsterdam? — Nee, ik woon in …", ["UTRECHT", "IK", "WOON"], 0, None, ("De nieuwe informatie: Utrecht.", "The new info.")),
      CH("Woont je zus in Utrecht? — Nee, … woon in Utrecht.", ["IK", "UTRECHT", "IN"], 0, None, ("Niet mijn zus, maar ik.", "Not her, me."))]),
    listen("Vraag of mededeling?", "Question or statement?", [("Kom je morgen?", ["vraag", "mededeling"], 0), ("Je komt morgen.", ["mededeling", "vraag"], 0), ("Waar woon je?", ["vraag", "mededeling"], 0)],
      "Tap the speaker. Is it a question or a statement?"),
    review([
      CH("Ik ben het ___ met je eens. (18.9)", ["niet", "geen"], 0, None, ("niet.", "niet.")),
      CH("de man ___ daar staat (18.4)", ["die", "dat"], 0, None, ("die.", "die.")),
      CH("De g in het zuiden is vaak … (17.12)", ["zacht", "hard"], 0, None, ("zacht.", "soft.")),
      CH("Klemtoon: ge-FE-li-ci-teerd of ge-fe-li-ci-TEERD?", ["ge-fe-li-ci-TEERD", "ge-FE-li-ci-teerd"], 0, None, ("-eerd krijgt de klemtoon.", "Stress on -teerd."))]),
    say([("Ask (rising): Are you coming too?", "Kom je ook?"), ("Say (falling): I live in the Netherlands.", "Ik woon in Nederland."), ("Say a list of three things you'll buy.", "Ik koop … , … en …")]),
  ])

# ---------------------------------------------------------------- 18.13
lessons["t18-13"] = dict(number="18.13", nl="Luisteren: het nieuws in makkelijke taal", en="Listening: news in easy Dutch — and the big A2 review",
  goals=["Catch the main facts of short news items: who, what, where, when", "Review Thema 18", "Get ready for the A2 exam"],
  sections=[
    vocab([V("het nieuws", "the news", "ut NEEWS"), V("het bericht", "the news item · message", "ut buh-RIKHT"), V("volgens", "according to", "VOL-khuns"),
           V("de inwoner", "the resident", "duh IN-woh-nur"), V("het onderzoek", "the study · investigation", "ut ON-dur-zook"), V("stijgen", "to rise", "STEI-khuh"),
           V("dalen", "to drop", "DAH-luh"), V("het procent", "the percent", "ut proh-SENT")]),
    info("Nieuws in makkelijke taal", "News in easy language", paragraphs=[
      "Practice tip: there's news in simple Dutch, for example the NOS Jeugdjournaal (for kids, but great for learners) and news sites in 'makkelijk Nederlands'. Listen for the 5 W's: wie, wat, waar, wanneer, waarom.",
      "News uses the perfect tense for what happened (De gemeente heeft besloten …) and numbers with procent: 10 procent (10%). Words like volgens (according to) tell you who says it.",
      "The news items below are made up for practice."]),
    text("Het nieuws van vandaag", "Today's news", [
      L("In Utrecht is gisteren een nieuwe fietsenstalling geopend. Er is plek voor 3000 fietsen. Parkeren is de eerste 24 uur gratis.", "Yesterday a new bike parking garage opened in Utrecht. There's room for 3,000 bikes. Parking is free for the first 24 hours.", "nieuwslezer"),
      L("Steeds meer mensen doen vrijwilligerswerk. Volgens een onderzoek is het aantal vrijwilligers met 5 procent gestegen.", "More and more people are volunteering. According to a study, the number of volunteers rose by 5 percent.", "nieuwslezer"),
      L("Op 17 maart zijn er verkiezingen voor de provincie en het waterschap. De gemeente stuurt de stempassen voor 3 maart.", "On March 17 there are elections for the province and the water board. The municipality sends the voting passes before March 3.", "nieuwslezer"),
      L("En dan het weer: morgen is het droog met af en toe zon. Het wordt 6 graden. In het weekend gaat het regenen.", "And now the weather: tomorrow it'll be dry with some sun. It'll be 6 degrees. At the weekend it's going to rain.", "nieuwslezer")]),
    tf("Waar of niet waar?", "True or not true?", [
      TF("De nieuwe fietsenstalling is in Utrecht.", True, "The new bike parking is in Utrecht.", "Ja.", "Yes."),
      TF("Parkeren in de stalling is altijd gratis.", False, "Parking there is always free.", "Nee, de eerste 24 uur.", "No, the first 24 hours."),
      TF("Het aantal vrijwilligers is gedaald.", False, "The number of volunteers dropped.", "Nee, met 5 procent gestegen.", "No, rose by 5 percent."),
      TF("De stempassen komen voor 3 maart.", True, "The voting passes arrive before March 3.", "Ja.", "Yes."),
      TF("Morgen gaat het regenen.", False, "Tomorrow it's going to rain.", "Nee, morgen droog; in het weekend regen.", "No, dry tomorrow; rain at the weekend.")]),
    listen("Wat hoor je?", "What do you hear?", [
      ("Er is plek voor 3000 fietsen.", ["Er is plek voor 3000 fietsen.", "Er is plek voor 300 fietsen.", "Er is geen plek voor fietsen."], 0),
      ("met 5 procent gestegen", ["met 5 procent gestegen", "met 15 procent gedaald", "met 5 procent gedaald"], 0),
      ("In het weekend gaat het regenen.", ["In het weekend gaat het regenen.", "In het weekend wordt het warm.", "Morgen gaat het regenen."], 0)]),
    review([
      CH("Je feliciteert op een verjaardag ook … (18.1)", ["de familie", "niemand"], 0, None, ("Gefeliciteerd met je …!", "The family.")),
      CH("Met Oud en Nieuw 2026 mag je … (18.2)", ["alleen F1-vuurwerk, zoals sterretjes", "al het vuurwerk"], 0, None, ("Vuurwerkverbod sinds 1 augustus 2026.", "Fireworks ban.")),
      CH("Artikel 1: iedereen in Nederland is … (18.3)", ["gelijk", "vrij van belasting"], 0, None, ("gelijk.", "equal.")),
      CH("het huis ___ ik woon (18.4)", ["waar", "die"], 0, None, ("plaats → waar.", "where.")),
      CH("De Eerste Kamer heeft … leden. (18.5)", ["75", "150"], 0, None, ("75.", "75.")),
      CH("Een Amerikaan met verblijfsvergunning mag stemmen voor … (18.6)", ["het waterschap", "de Tweede Kamer"], 0, None, ("waterschap.", "water board.")),
      CH("Ik heb ___ tijd. (18.7)", ["geen", "niet"], 0, None, ("geen.", "geen.")),
      CH("Wat betaal je aan een vereniging? (18.8)", ["contributie", "toeslag"], 0, None, ("contributie.", "fee.")),
      CH("Ik ben het met je … (18.9)", ["eens", "eerlijk"], 0, None, ("eens.", "agree.")),
      CH("Een klacht eindig je met … (18.10)", ["Met vriendelijke groet", "Doei"], 0, None, ("formeel.", "formal."))], title="Herhaling Thema 18", en="Review of Theme 18"),
    review([
      CH("Morgen ___ ik naar Groningen. (11.2)", ["ga", "gaan"], 0, None, ("ik ga.", "ga.")),
      CH("Ik ___ gisteren de dokter gebeld. (perfectum)", ["heb", "ben"], 0, None, ("hebben.", "heb.")),
      CH("Ik ___ vroeger in Tennessee. (15.5)", ["woonde", "woonte"], 0, None, ("'t kofschip: n → -de.", "woonde.")),
      CH("Ik blijf thuis, ___ ik ziek ben. (16.5)", ["omdat", "want"], 0, None, ("omdat + werkwoord achteraan.", "omdat.")),
      CH("Ik fiets ___ dan mijn zus. (17.4)", ["sneller", "snelst"], 0, None, ("-er + dan.", "sneller.")),
      CH("Je checkt in en uit met … (17.1)", ["dezelfde pas", "een kaartje van papier"], 0, None, ("dezelfde.", "same card."))], title="Herhaling A2", en="A2 review — get ready for the exam"),
    say([("Tell a short news item from your week.", "Deze week heb ik …"), ("Say what you think of the news.", "Ik vind dat …"), ("Say you're ready for the A2 exam.", "Ik ben klaar voor het examen A2!")]),
  ])

for lid, l in lessons.items():
    doc = {"id": lid, "number": l["number"], "nl": l["nl"], "en": l["en"]}
    if l.get("uitspraak"): doc["uitspraak"] = l["uitspraak"]
    doc["goals"] = l["goals"]; doc["sections"] = l["sections"]
    with open(os.path.join(OUT, f"{lid}.json"), "w") as f:
        f.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
print("written:", ", ".join(lessons))
