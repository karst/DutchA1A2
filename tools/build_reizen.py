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
RAIL = [   # departure refs from 9292 (planner and boards, 16 Dec 2026, around 10:00-12:00); minutes = 9292 travel times
    line("IC5", "intercity", ["Groningen", "Assen", "Zwolle", "Amersfoort Centraal", UC], ["Groningen", "Den Haag Centraal"], [17, 41, 36, 17], 60, ["Groningen", 18], ["Zwolle", 46]),
    line("IC6", "intercity", ["Zwolle", "Amersfoort Centraal", UC], ["Leeuwarden", "Den Haag Centraal"], [36, 17], 60, ["Zwolle", 45], ["Zwolle", 18]),
    line("ICD7", "intercity", ["Groningen", "Assen", "Zwolle", "Lelystad Centrum", "Almere Centrum", AZ, SA], ["Groningen", "Rotterdam Centraal"], [17, 44, 23, 13, 17, 10], 60, ["Groningen", 48], ["Zwolle", 16]),
    line("S61", "sprinter", ["Groningen", "Groningen Europapark", "Haren", "Assen", "Beilen", "Hoogeveen", "Meppel", "Zwolle"], ["Groningen", "Zwolle"], [4, 4, 10, 10, 10, 12, 15], 30, ["Groningen", 2], ["Zwolle", 21]),
    line("S56", "sprinter", [UC, "Utrecht Overvecht", "Bilthoven", "Den Dolder", "Amersfoort Centraal", "Amersfoort Schothorst", "Amersfoort Vathorst",
                             "Nijkerk", "Putten", "Ermelo", "Harderwijk", "Nunspeet", "'t Harde", "Wezep", "Zwolle"], [UC, "Zwolle"],
         [5, 4, 4, 9, 3, 3, 4, 5, 5, 5, 7, 6, 6, 8], 30, [UC, 51], ["Zwolle", 23]),
    line("IC30", "intercity", [UC, BA, AZ, SA], ["Nijmegen", "Den Haag Centraal"], [16, 6, 10], 30, [UC, 51], [AZ, 16]),
    line("IC31", "intercity", ["Eindhoven Centraal", DB, UC, BA, AZ, SA], ["Venlo", "Dordrecht"], [19, 28, 16, 6, 10], 30, [UC, 41], [BA, 2]),
    line("IC32", "intercity", [UC, BA, AZ, SA], ["Arnhem Centraal", "Rotterdam Centraal"], [16, 6, 10], 30, [UC, 1], [AZ, 6]),
    line("IC27", "intercity", [AC, AA, UC, DB, "Eindhoven Centraal"], ["Den Helder", "Maastricht"], [8, 19, 28, 19], 30, [AC, 4], [DB, 0]),
    line("IC28", "intercity", [AC, AA, UC], ["Den Helder", "Nijmegen"], [8, 19], 30, [AA, 2], [UC, 39]),
    line("IC29", "intercity", [AC, AA, UC, DB, "Eindhoven Centraal"], ["Enkhuizen", "Heerlen"], [8, 19, 28, 19], 30, [UC, 44], [UC, 49]),
    line("S81", "sprinter", [AC, "Amsterdam Sloterdijk", "Amsterdam Lelylaan", SA], [AC, "Hoofddorp"], [5, 3, 7], 30, [AC, 5], [SA, 9]),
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
    "source": "NS lijnnummers 2027 (stop order); travel times, departure minutes and platforms from 9292 (15-16 Dec 2026).",
}

bus_pieces = L["busrit"]["pieces"]
bus_levels = L["busrit"]["levels"]
bus_extras = L["busrit"]["extras"]
def stops(*names, train=(), lm=None):
    lm = lm or {}
    return {n: {"en": n, "landmark": lm.get(n), "train": n in train} for n in names}

HB = "Busstation"
L["bushdw"] = {
    "folder": "bus", "kind": "bus", "name": "Harderwijk", "vehicle": {"nl": "bus", "en": "bus"}, "namedAt": [HB],
    "stops": stops(HB, "Harderhaven", "Camping Flevostrand", "Bremerbergweg", "Walibi Holland", train=(HB,),
                   lm={"Walibi Holland": {"nl": "Walibi Holland", "en": "Walibi Holland (amusement park)"}}),
    "lines": [   # stop letters (perrons) from 9292, 16 Dec 2026; 247 only runs when the park is open (letter and times estimated)
        {"nr": "247", "track": "A", "stops": [HB, "Harderhaven", "Camping Flevostrand", "Bremerbergweg", "Walibi Holland"], "ends": [HB, "Walibi Holland"], "minutes": [5, 6, 4, 5]},
        {"nr": "206", "track": "B", "stops": [HB], "ends": [HB, "Apeldoorn"]},
        {"nr": "207", "track": "B", "stops": [HB], "ends": [HB, "Lelystad"]},
        {"nr": "216", "track": "C", "stops": [HB], "ends": [HB, "Almere Stad"]},
        {"nr": "147", "track": "D", "stops": [HB], "ends": [HB, "Dronten via Biddinghuizen"]},
        {"nr": "513", "track": "D", "stops": [HB], "ends": [HB, "Ermelo"]},
        {"nr": "101", "track": "E", "stops": [HB], "ends": [HB, "Amersfoort via Putten"]},
        {"nr": "142", "track": "E", "stops": [HB], "ends": [HB, "Amersfoort via Zeewolde"]},
        {"nr": "104", "track": "F", "stops": [HB], "ends": [HB, "Barneveld via Wittenberg"]},
        {"nr": "114", "track": "F", "stops": [HB], "ends": [HB, "Barneveld via Putten"]},
        {"nr": "111", "track": "G", "stops": [HB], "ends": [HB, "Nunspeet"]},
    ],
    "termini": [], "pieces": bus_pieces, "extras": bus_extras, "levels": bus_levels,
    "source": "Harderwijk bus station departures (9292, 16 Dec 2026); line 247 Walibi Express (walibi.nl, Wikipedia) only runs on park days: its stop letter and times are estimates.",
}
CS = "Centraal Station"
L["busdbs"] = {
    "folder": "bus", "kind": "bus", "name": "'s-Hertogenbosch", "vehicle": {"nl": "bus", "en": "bus"}, "namedAt": [CS],
    "stops": stops(CS, "Willemspoort", "Vlijmenseweg", "Noorder Allee", "Sprang Kruispunt", "Vaartstraat", "Horst", "Efteling",
                   train=(CS,), lm={"Efteling": {"nl": "de Efteling", "en": "the Efteling (amusement park)"}}),
    "lines": [   # 9292, 16 Dec 2026: 531, 136 and 330 stop at the Efteling; 140 and 532 also go to Tilburg CS but not past the park
        {"nr": "531", "track": "B", "stops": [CS, "Willemspoort", "Vlijmenseweg", "Noorder Allee", "Sprang Kruispunt", "Vaartstraat", "Horst", "Efteling"],
         "ends": [CS, "Tilburg CS"], "minutes": [5, 2, 16, 2, 2, 2, 3]},
        {"nr": "136", "track": "B", "stops": [CS, "Efteling"], "ends": [CS, "Tilburg CS"], "minutes": [45]},
        {"nr": "330", "track": "C", "stops": [CS, "Efteling"], "ends": [CS, "Tilburg CS"], "minutes": [35]},
        {"nr": "340", "track": "C", "stops": [CS], "ends": [CS, "Eindhoven CS"]},
        {"nr": "140", "track": "D", "stops": [CS], "ends": [CS, "Tilburg CS"]},
        {"nr": "532", "track": "D", "stops": [CS], "ends": [CS, "Tilburg CS"]},
        {"nr": "181", "track": "D", "stops": [CS], "ends": [CS, "Gorinchem"]},
        {"nr": "335", "track": "D", "stops": [CS], "ends": [CS, "Wijk en Aalburg"]},
        {"nr": "330", "track": "E", "stops": [CS], "ends": [CS, "Uden"]},
    ],
    "termini": [], "pieces": bus_pieces, "extras": bus_extras, "levels": bus_levels,
    "source": "'s-Hertogenbosch bus station and Efteling stop departures, bus 531 stops and times (9292, 16 Dec 2026). 136 and 330 are shown without their stops in between.",
}
L["bushdw"]["stops"][HB]["en"] = "Harderwijk bus station"
L["busdbs"]["stops"]["Centraal Station"]["en"] = "'s-Hertogenbosch Centraal Station"

d["reizen"] = {
    "note": "Random journeys: a scenario, a home stop, a place and a direction are picked at random; the route is planned over the real lines.",
    "stations": {   # platforms from 9292 where a journey asked (16 Dec 2026); islands simplified. "LINE>END": platform
        "Zwolle": {"islands": [["1", "3"], ["5", "6"], ["7", "8"], ["14", "15"]],
                   "tracks": {"IC5>Den Haag Centraal": "5", "IC6>Den Haag Centraal": "5", "IC5>Groningen": "6", "ICD7>Groningen": "6", "ICD7>Rotterdam Centraal": "3",
                              "IC6>Leeuwarden": "7", "S56>Utrecht Centraal": "1", "S61>Groningen": "14"}},
        "Amersfoort Centraal": {"islands": [["1", "2"], ["4", "5"], ["6", "7"]], "tracks": {"IC5>Groningen": "5", "IC6>Leeuwarden": "5"}},
        "Harderwijk": {"islands": [["1", "2"]], "tracks": {"S56>Zwolle": "1", "S56>Utrecht Centraal": "2"}},
        "Amsterdam Centraal": {"islands": [["1", "2"], ["4", "5"], ["7", "8"], ["10", "11"], ["13", "14"], ["15"]],
                               "tracks": {"IC27>Maastricht": "4", "IC29>Heerlen": "4", "IC28>Nijmegen": "5", "S81>Hoofddorp": "11"}},
        "Amsterdam Zuid": {"islands": [["1", "2"], ["3", "4"]],
                           "tracks": {"IC30>Nijmegen": "2", "IC31>Venlo": "2", "IC32>Arnhem Centraal": "2", "IC30>Den Haag Centraal": "4", "IC31>Dordrecht": "4",
                                      "IC32>Rotterdam Centraal": "4", "ICD7>Rotterdam Centraal": "3", "ICD7>Groningen": "1"}},
        "Amsterdam Amstel": {"islands": [["1", "2"], ["3", "4"]], "tracks": {"IC27>Maastricht": "4", "IC28>Nijmegen": "4", "IC29>Heerlen": "4"}},
        "Amsterdam Bijlmer ArenA": {"islands": [["5", "6"], ["7", "8"]], "tracks": {"IC30>Nijmegen": "7", "IC31>Venlo": "7", "IC32>Arnhem Centraal": "7"}},
        "Schiphol Airport": {"islands": [["1", "2"], ["3", "4"], ["5", "6"]],
                             "tracks": {"S81>Amsterdam Centraal": "3", "IC30>Nijmegen": "1", "IC31>Venlo": "1", "IC32>Arnhem Centraal": "1", "ICD7>Groningen": "2"}},
        "'s-Hertogenbosch": {"islands": [["1"], ["3", "4"], ["6", "7"]],
                             "tracks": {"IC27>Den Helder": "3", "IC29>Enkhuizen": "3", "IC31>Dordrecht": "3", "IC27>Maastricht": "6", "IC29>Heerlen": "6", "IC31>Venlo": "6"}},
    },
    "hubs": [
        {"net": "tram", "stop": "Centraal Station Centrumzijde", "station": UC, "walk": 5},
        {"net": "metro", "stop": "Centraal Station", "station": AC, "walk": 5},
        {"net": "metro", "stop": "Zuid", "station": AZ, "walk": 3},
        {"net": "metro", "stop": "Amstel", "station": AA, "walk": 3},
        {"net": "metro", "stop": "Bijlmer ArenA", "station": BA, "walk": 3},
        {"net": "busrit", "stop": "Hoofdstation", "station": "Groningen", "walk": 4},
        {"net": "bushdw", "stop": HB, "station": "Harderwijk", "walk": 2},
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
         "tip": {"nl": "Neem de trein naar Harderwijk. Vanaf het busstation rijdt bus 247 (de Walibi Express) naar het park.", "en": "Take the train to Harderwijk. From the bus station, bus 247 (the Walibi Express) goes to the park."}},
        {"id": "efteling", "tag": "pretpark", "nl": "de Efteling", "en": "the Efteling", "net": "busdbs", "stop": "Efteling", "walk": 8, "close": "18:00",
         "tip": {"nl": "Neem de trein naar 's-Hertogenbosch. Daar rijden de bussen 531, 136 en 330 naar de halte Efteling.", "en": "Take the train to 's-Hertogenbosch (Den Bosch). From there, buses 531, 136 and 330 go to the Efteling stop."}},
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
