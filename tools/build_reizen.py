#!/usr/bin/env python3
"""Builds the random-journey data for Op tijd! into public/data/station.json (reference; edit the JSON directly later).

- locations.treinrit  = the rail network: real NS line numbers and stop order (lijnnummers 2027),
                        lists cut to the part of the country the game uses; `ends` are the real end stations.
                        minutes between stops are estimates; `fwd`/`back` = [station, minute past the hour]
                        (real for Utrecht Centraal and Groningen from 9292, 15 Dec 2026; others estimated).
- locations.bushdw    = buses at Harderwijk station (247 Walibi Express), locations.busdbs = 's-Hertogenbosch (Efteling)
- reizen              = station layouts, hubs (where a local network meets a train station), homes, places, scenarios.
"""
import json, pathlib

P = pathlib.Path(__file__).resolve().parents[1] / "public/data/station.json"
d = json.loads(P.read_text())
L = d["locations"]

def line(nr, typ, stops, ends, minutes, every, fwd=None, back=None):
    assert len(minutes) == len(stops) - 1, nr
    return {"nr": nr, "type": typ, "track": nr.lower(), "stops": stops, "ends": ends, "minutes": minutes, "every": every, "fwd": fwd, "back": back}

UC, AC, AZ, BA, AA, SA, DB = "Utrecht Centraal", "Amsterdam Centraal", "Amsterdam Zuid", "Amsterdam Bijlmer ArenA", "Amsterdam Amstel", "Schiphol Airport", "'s-Hertogenbosch"
RAIL = [
    line("IC5", "intercity", ["Groningen", "Assen", "Zwolle", "Amersfoort Centraal", UC], ["Groningen", "Den Haag Centraal"], [17, 37, 35, 15], 60, ["Groningen", 18], [UC, 10]),
    line("IC6", "intercity", ["Zwolle", "Amersfoort Centraal", UC], ["Leeuwarden", "Den Haag Centraal"], [35, 15], 60, [UC, 43], [UC, 40]),
    line("ICD7", "intercity", ["Groningen", "Assen", "Zwolle", "Lelystad Centrum", "Almere Centrum", AZ, SA], ["Groningen", "Rotterdam Centraal"], [17, 35, 23, 13, 17, 9], 60, ["Groningen", 48], [SA, 17]),
    line("S61", "sprinter", ["Groningen", "Groningen Europapark", "Haren", "Assen", "Beilen", "Hoogeveen", "Meppel", "Zwolle"], ["Groningen", "Zwolle"], [4, 4, 10, 10, 10, 12, 14], 60, ["Groningen", 2], ["Zwolle", 30]),
    line("S56", "sprinter", [UC, "Utrecht Overvecht", "Bilthoven", "Den Dolder", "Amersfoort Centraal", "Amersfoort Schothorst", "Amersfoort Vathorst",
                             "Nijkerk", "Putten", "Ermelo", "Harderwijk", "Nunspeet", "'t Harde", "Wezep", "Zwolle"], [UC, "Zwolle"],
         [5, 4, 4, 9, 3, 3, 4, 6, 5, 5, 7, 5, 5, 8], 30, [UC, 51], ["Zwolle", 4]),
    line("IC30", "intercity", [UC, BA, AZ, SA], ["Nijmegen", "Den Haag Centraal"], [16, 7, 9], 30, [UC, 51], [UC, 43]),
    line("IC31", "intercity", ["Eindhoven Centraal", DB, UC, BA, AZ, SA], ["Venlo", "Dordrecht"], [19, 28, 16, 7, 9], 30, [UC, 41], [UC, 54]),
    line("IC32", "intercity", [UC, BA, AZ, SA], ["Arnhem Centraal", "Rotterdam Centraal"], [16, 7, 9], 30, [UC, 1], [UC, 34]),
    line("IC27", "intercity", [AC, AA, UC, DB, "Eindhoven Centraal"], ["Den Helder", "Maastricht"], [7, 19, 28, 19], 30, [UC, 34], [UC, 29]),
    line("IC28", "intercity", [AC, AA, UC], ["Den Helder", "Nijmegen"], [7, 19], 60, [UC, 54], [UC, 39]),
    line("IC29", "intercity", [AC, AA, UC, DB, "Eindhoven Centraal"], ["Enkhuizen", "Heerlen"], [7, 19, 28, 19], 30, [UC, 44], [UC, 49]),
    line("S81", "sprinter", [AC, "Amsterdam Sloterdijk", "Amsterdam Lelylaan", SA], [AC, "Hoofddorp"], [6, 4, 9], 30, [AC, 11], [SA, 5]),
]
EN = {x["nl"]: x["en"] for x in L["trein"]["destinations"]}
EN.update({DB: "'s-Hertogenbosch (Den Bosch)", "Den Haag Centraal": EN.get("Den Haag Centraal", "The Hague Central")})
names = []
for r in RAIL:
    for s in r["stops"]:
        if s not in names: names.append(s)
old = L["treinrit"]
L["treinrit"] = {
    "folder": "station", "kind": "trein", "name": "NS", "vehicle": {"nl": "trein", "en": "train"},
    "stops": {n: {"en": EN.get(n, n), "landmark": None, "train": True} for n in names},
    "lines": RAIL,
    "pieces": old["pieces"], "extras": [],
    "levels": [
        {"id": 1, "nl": "In de trein", "en": "On the train", "screen": True, "subtitles": True, "task": "stop", "distractors": 0, "speed": 10, "rounds": 3,
         "info": "Watch the screen and listen for 'Volgende station'. When the doors open at your station, tap Uitstappen."},
        {"id": 2, "nl": "Goed luisteren", "en": "Listen carefully", "screen": False, "subtitles": False, "task": "stop", "distractors": 0, "speed": 11, "rounds": 3,
         "info": "The screen in the train is off. Listen for 'Volgende station' and get off at your station."},
        {"id": 3, "nl": "Goed luisteren", "en": "Listen carefully", "screen": False, "subtitles": False, "task": "stop", "distractors": 0, "speed": 12, "rounds": 3,
         "info": "The screen in the train is off. Listen for 'Volgende station' and get off at your station."},
    ],
    "source": "NS lijnnummers 2027 (stop order); times between stations estimated; departure minutes at Utrecht Centraal and Groningen from 9292 (15 Dec 2026).",
}

bus_pieces = L["busrit"]["pieces"]
bus_levels = L["busrit"]["levels"]
bus_extras = L["busrit"]["extras"]
def stops(*names, train=(), lm=None):
    lm = lm or {}
    return {n: {"en": n, "landmark": lm.get(n), "train": n in train} for n in names}

L["bushdw"] = {
    "folder": "bus", "kind": "bus", "name": "Harderwijk", "vehicle": {"nl": "bus", "en": "bus"}, "namedAt": ["Station"],
    "stops": stops("Station", "Harderhaven", "Camping Flevostrand", "Bremerbergweg", "Walibi Holland", train=("Station",),
                   lm={"Walibi Holland": {"nl": "Walibi Holland", "en": "Walibi Holland (amusement park)"}}),
    "lines": [
        {"nr": "247", "track": "G", "stops": ["Station", "Harderhaven", "Camping Flevostrand", "Bremerbergweg", "Walibi Holland"], "ends": ["Station", "Walibi Holland"], "minutes": [5, 6, 4, 5]},
        {"nr": "147", "track": "E", "stops": ["Station"], "ends": ["Station", "Dronten"]},
        {"nr": "207", "track": "F", "stops": ["Station"], "ends": ["Station", "Lelystad"]},
        {"nr": "216", "track": "F", "stops": ["Station"], "ends": ["Station", "Almere Stad"]},
        {"nr": "101", "track": "A", "stops": ["Station"], "ends": ["Station", "Amersfoort"]},
        {"nr": "111", "track": "B", "stops": ["Station"], "ends": ["Station", "Nunspeet"]},
    ],
    "termini": [], "pieces": bus_pieces, "extras": bus_extras, "levels": bus_levels,
    "source": "Line 247 (Walibi Express) Harderwijk station - Harderhaven - Camping Flevostrand - Bremerbergweg - Walibi Holland (walibi.nl, Wikipedia); other lines from Wikipedia/Moovit. Stop letters and times are estimates.",
}
L["busdbs"] = {
    "folder": "bus", "kind": "bus", "name": "'s-Hertogenbosch", "vehicle": {"nl": "bus", "en": "bus"}, "namedAt": ["Centraal Station"],
    "stops": stops("Centraal Station", "Paleiskwartier", "Jeroen Bosch Ziekenhuis", "Vlijmen", "Nieuwkuijk", "Drunen", "Waalwijk", "Sprang-Capelle", "Horst", "Efteling",
                   train=("Centraal Station",), lm={"Efteling": {"nl": "de Efteling", "en": "the Efteling (amusement park)"}}),
    "lines": [
        {"nr": "300", "track": "C", "stops": ["Centraal Station", "Paleiskwartier", "Waalwijk", "Sprang-Capelle", "Horst", "Efteling"], "ends": ["Centraal Station", "Tilburg"], "minutes": [4, 16, 5, 5, 3]},
        {"nr": "301", "track": "C", "stops": ["Centraal Station", "Paleiskwartier", "Vlijmen", "Drunen", "Waalwijk", "Sprang-Capelle", "Horst", "Efteling"], "ends": ["Centraal Station", "Tilburg"], "minutes": [4, 8, 6, 7, 5, 5, 3]},
        {"nr": "136", "track": "D", "stops": ["Centraal Station", "Paleiskwartier", "Jeroen Bosch Ziekenhuis", "Vlijmen", "Nieuwkuijk", "Drunen", "Waalwijk", "Sprang-Capelle", "Efteling"], "ends": ["Centraal Station", "Tilburg"], "minutes": [4, 4, 7, 4, 5, 9, 5, 7]},
        {"nr": "800", "track": "E", "stops": ["Centraal Station", "Efteling"], "ends": ["Centraal Station", "Efteling"], "minutes": [25]},
        {"nr": "90", "track": "A", "stops": ["Centraal Station"], "ends": ["Centraal Station", "Oss"]},
        {"nr": "135", "track": "B", "stops": ["Centraal Station"], "ends": ["Centraal Station", "Wijk en Aalburg"]},
    ],
    "termini": [], "pieces": bus_pieces, "extras": bus_extras, "levels": bus_levels,
    "source": "Efteling buses 300, 301, 136 and 800 from 's-Hertogenbosch Centraal Station (efteling.com, Wikipedia); stop letters and times are estimates.",
}
L["bushdw"]["stops"]["Station"]["en"] = "Harderwijk station"
L["busdbs"]["stops"]["Centraal Station"]["en"] = "'s-Hertogenbosch Centraal Station"

d["reizen"] = {
    "note": "Random journeys: a scenario, a home stop, a place and a direction are picked at random; the route is planned over the real lines.",
    "stations": {   # simplified platform layouts for the stations a journey can leave from (platform numbers made up)
        "Zwolle": [["3", "4"], ["5", "7"], ["10", "11"], ["12", "14"]],
        "Amersfoort Centraal": [["2", "3"], ["4", "5"], ["6", "7"]],
        "Harderwijk": [["1", "2"]],
        "Amsterdam Centraal": [["1", "2"], ["4", "5"], ["7", "8"], ["10", "11"], ["13", "14"], ["15"]],
        "Amsterdam Zuid": [["1", "2"], ["3", "4"]],
        "Amsterdam Amstel": [["1", "2"], ["3", "4"]],
        "Amsterdam Bijlmer ArenA": [["1", "2"], ["3", "4"]],
        "Schiphol Airport": [["1", "2"], ["3", "4"], ["5", "6"]],
        "'s-Hertogenbosch": [["1"], ["3", "4"], ["6", "7"]],
    },
    "hubs": [
        {"net": "tram", "stop": "Centraal Station Centrumzijde", "station": UC, "walk": 5},
        {"net": "metro", "stop": "Centraal Station", "station": AC, "walk": 5},
        {"net": "metro", "stop": "Zuid", "station": AZ, "walk": 3},
        {"net": "metro", "stop": "Amstel", "station": AA, "walk": 3},
        {"net": "metro", "stop": "Bijlmer ArenA", "station": BA, "walk": 3},
        {"net": "busrit", "stop": "Hoofdstation", "station": "Groningen", "walk": 4},
        {"net": "bushdw", "stop": "Station", "station": "Harderwijk", "walk": 2},
        {"net": "busdbs", "stop": "Centraal Station", "station": DB, "walk": 4},
    ],
    "homes": [
        {"net": "tram", "city": "Utrecht", "stops": ["De Kromme Rijn", "Vaartsche Rijn", "Graadt van Roggenweg", "24 Oktoberplein-Zuid", "Vasco da Gamalaan", "Kanaleneiland-Zuid"]},
        {"net": "tram", "city": "Nieuwegein", "stops": ["Zuilenstein", "Batau-Noord", "Wijkersloot", "Merwestein", "Fokkesteeg", "Wiersdijk", "Nieuwegein-Zuid", "Doorslag"]},
        {"net": "tram", "city": "IJsselstein", "stops": ["Hooghe Waerd", "Clinckhoeff", "Eiteren", "Achterveld", "IJsselstein-Zuid"]},
        {"net": "metro", "city": "Amsterdam", "stops": ["Noord", "Noorderpark", "Nieuwmarkt", "Weesperplein", "Wibautstraat", "De Pijp", "Europaplein", "Van der Madeweg",
                                                        "Venserpolder", "Verrijn Stuartweg", "Ganzenhoef", "Kraaiennest", "Gaasperplas", "Strandvliet", "Bullewijk", "Reigersbos", "Gein"]},
        {"net": "metro", "city": "Diemen", "stops": ["Diemen Zuid"]},
        {"net": "metro", "city": "Duivendrecht", "stops": ["Duivendrecht"]},
        {"net": "busrit", "city": "Groningen", "stops": ["Mooiland", "Waterland", "De Boeg", "Loefzijde", "Langszij", "Eenrumermaar", "Parkallee", "Beneluxweg",
                                                         "Pop Dijkemaweg", "Oliemuldersbrug", "Zaagmuldersbrug", "Willem van Doeverenplein", "Sint Jansbrug"]},
    ],
    "names": ["Noor", "Daan", "Amira", "Lucas", "Iris", "Milan", "Lotte", "Tariq", "Sofie", "Eva", "Ruben", "Femke", "Joris", "Yara", "Bram", "Mila", "Omar", "Kofi"],
    # tag: pretpark | dagje | werk ; net+stop (local network) or station (walk from the station) or bus (Groningen bus station, one way)
    "places": [
        {"id": "walibi", "tag": "pretpark", "nl": "Walibi Holland", "en": "Walibi Holland", "net": "bushdw", "stop": "Walibi Holland", "walk": 3, "close": "18:00",
         "tip": {"nl": "Neem de trein naar Harderwijk. Vanaf het station rijdt bus 247 (de Walibi Express) naar het park.", "en": "Take the train to Harderwijk. From the station, bus 247 (the Walibi Express) goes to the park."}},
        {"id": "efteling", "tag": "pretpark", "nl": "de Efteling", "en": "the Efteling", "net": "busdbs", "stop": "Efteling", "walk": 8, "close": "18:00",
         "tip": {"nl": "Neem de trein naar 's-Hertogenbosch. Daar rijden de bussen 300, 301, 136 en 800 naar de halte Efteling.", "en": "Take the train to 's-Hertogenbosch (Den Bosch). From there, buses 300, 301, 136 and 800 go to the Efteling stop."}},
        {"id": "artis", "tag": "dagje", "nl": "Artis, de dierentuin", "en": "Artis zoo", "net": "metro", "stop": "Waterlooplein", "walk": 8,
         "tip": {"nl": "Artis ligt in Amsterdam. Neem de metro naar Waterlooplein en loop nog acht minuten.", "en": "Artis is in Amsterdam. Take the metro to Waterlooplein and walk eight more minutes."}},
        {"id": "rijksmuseum", "tag": "dagje", "nl": "het Rijksmuseum", "en": "the Rijksmuseum", "net": "metro", "stop": "Vijzelgracht", "walk": 6,
         "tip": {"nl": "Het Rijksmuseum is in Amsterdam: metro 52, halte Vijzelgracht.", "en": "The Rijksmuseum is in Amsterdam: metro 52, Vijzelgracht stop."}},
        {"id": "albertcuyp", "tag": "dagje", "nl": "de Albert Cuypmarkt", "en": "the Albert Cuyp market", "net": "metro", "stop": "De Pijp", "walk": 3,
         "tip": {"nl": "De Albert Cuypmarkt is in Amsterdam: metro 52, halte De Pijp.", "en": "The Albert Cuyp market is in Amsterdam: metro 52, De Pijp stop."}},
        {"id": "dam", "tag": "dagje", "nl": "de Dam", "en": "Dam Square", "net": "metro", "stop": "Rokin", "walk": 4,
         "tip": {"nl": "De Dam is in het centrum van Amsterdam: metro 52, halte Rokin.", "en": "Dam Square is in the center of Amsterdam: metro 52, Rokin stop."}},
        {"id": "dom", "tag": "dagje", "nl": "de Domtoren", "en": "the Dom Tower", "station": UC, "walk": 12,
         "tip": {"nl": "De Domtoren staat in Utrecht, twaalf minuten lopen van Utrecht Centraal.", "en": "The Dom Tower is in Utrecht, a twelve-minute walk from Utrecht Centraal."}},
        {"id": "nieuwegein", "tag": "dagje", "nl": "winkelcentrum Nieuwegein City", "en": "the Nieuwegein City shopping center", "net": "tram", "stop": "Nieuwegein City", "walk": 2,
         "tip": {"nl": "Tram 20 en 21 stoppen bij Nieuwegein City.", "en": "Trams 20 and 21 stop at Nieuwegein City."}},
        {"id": "grotemarkt", "tag": "dagje", "nl": "de Grote Markt in Groningen", "en": "the Grote Markt (main square) in Groningen", "station": "Groningen", "walk": 12,
         "tip": {"nl": "De Grote Markt is twaalf minuten lopen van station Groningen.", "en": "The Grote Markt is a twelve-minute walk from Groningen station."}},
        {"id": "jaarbeurs", "tag": "werk", "nl": "de Jaarbeurs", "en": "the Jaarbeurs", "station": UC, "walk": 6,
         "job": {"nl": "Je werkt vandaag op een beurs in de Jaarbeurs in Utrecht.", "en": "Today you're working at a trade fair in the Jaarbeurs in Utrecht."},
         "tip": {"nl": "De Jaarbeurs is naast Utrecht Centraal.", "en": "The Jaarbeurs is right next to Utrecht Centraal."}},
        {"id": "zuidas", "tag": "werk", "nl": "de Zuidas", "en": "the Zuidas", "station": AZ, "walk": 5,
         "job": {"nl": "Je hebt een klus bij een kantoor op de Zuidas in Amsterdam.", "en": "You have a job at an office on the Zuidas in Amsterdam."},
         "tip": {"nl": "De Zuidas is bij station Amsterdam Zuid.", "en": "The Zuidas is at Amsterdam Zuid station."}},
        {"id": "rai", "tag": "werk", "nl": "de RAI", "en": "the RAI", "net": "metro", "stop": "RAI", "walk": 3,
         "job": {"nl": "Je werkt vandaag op een congres in de RAI in Amsterdam.", "en": "Today you're working at a conference in the RAI in Amsterdam."},
         "tip": {"nl": "De RAI: metro 51, halte RAI.", "en": "The RAI: metro 51, RAI stop."}},
        {"id": "ziggodome", "tag": "werk", "nl": "de Ziggo Dome", "en": "the Ziggo Dome", "station": BA, "walk": 7, "evening": True,
         "job": {"nl": "Je hebt vanavond een gig: je werkt bij een concert in de Ziggo Dome.", "en": "You have a gig tonight: you're working at a concert in the Ziggo Dome."},
         "tip": {"nl": "De Ziggo Dome is zeven minuten lopen van station Amsterdam Bijlmer ArenA.", "en": "The Ziggo Dome is a seven-minute walk from Amsterdam Bijlmer ArenA station."}},
        {"id": "umcutrecht", "tag": "werk", "nl": "het UMC Utrecht", "en": "the UMC Utrecht hospital", "net": "tram", "stop": "UMC Utrecht", "walk": 2,
         "job": {"nl": "Je hebt vandaag een klus in het UMC Utrecht, het ziekenhuis.", "en": "Today you have a job at the UMC Utrecht hospital."},
         "tip": {"nl": "Tram 20, 21 en 22 stoppen bij UMC Utrecht.", "en": "Trams 20, 21 and 22 stop at UMC Utrecht."}},
        {"id": "sciencepark", "tag": "werk", "nl": "de universiteit op het Utrecht Science Park", "en": "the university at Utrecht Science Park", "net": "tram", "stop": "Padualaan", "walk": 4,
         "job": {"nl": "Je geeft vandaag een workshop op de universiteit in Utrecht.", "en": "Today you're giving a workshop at the university in Utrecht."},
         "tip": {"nl": "De tram naar P+R Science Park stopt bij de Padualaan.", "en": "The tram to P+R Science Park stops at Padualaan."}},
        {"id": "umcg", "tag": "werk", "nl": "het UMCG", "en": "the UMCG hospital", "net": "busrit", "stop": "UMCG Noord", "walk": 3,
         "job": {"nl": "Je hebt vandaag een klus in het UMCG, het ziekenhuis in Groningen.", "en": "Today you have a job at the UMCG, the hospital in Groningen."},
         "tip": {"nl": "Bus 3 stopt bij UMCG Noord.", "en": "Bus 3 stops at UMCG Noord."}},
        {"id": "amc", "tag": "werk", "nl": "het AMC", "en": "the AMC hospital", "net": "metro", "stop": "Holendrecht", "walk": 4,
         "job": {"nl": "Je hebt vandaag een klus in het AMC, het ziekenhuis in Amsterdam.", "en": "Today you have a job at the AMC hospital in Amsterdam."},
         "tip": {"nl": "Het AMC: metro 54, halte Holendrecht.", "en": "The AMC: metro 54, Holendrecht stop."}},
        {"id": "zernike", "tag": "werk", "nl": "Zernike", "en": "the Zernike campus", "bus": "Zernike Campus", "station": "Groningen", "walk": 5, "oneway": True,
         "job": {"nl": "Je geeft vandaag les op Zernike, de campus in Groningen.", "en": "Today you're teaching at Zernike, the university campus in Groningen."},
         "tip": {"nl": "Op het busstation bij Groningen Hoofdstation rijden bussen naar Zernike.", "en": "Buses to Zernike leave from the bus station at Groningen Hoofdstation."}},
    ],
    "scenarios": [
        {"id": "pretpark", "nl": "Naar een pretpark", "en": "To an amusement park", "icon": "attractions", "weight": 2},
        {"id": "dagje", "nl": "Een dagje uit", "en": "A day out", "icon": "photo_camera", "weight": 2},
        {"id": "werk", "nl": "Werk of een klus", "en": "A job or gig", "icon": "work", "weight": 2},
        {"id": "vriend", "nl": "Op bezoek", "en": "Visiting a friend", "icon": "group", "weight": 2},
        {"id": "vakantie", "nl": "Op vakantie", "en": "Going on holiday", "icon": "luggage", "weight": 2},
    ],
}
d.pop("journeys", None)
P.write_text(json.dumps(d, ensure_ascii=False, indent=1))
print("ok", len(names), "stations")
