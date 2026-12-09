"""Inhalte: Ausgabe für die Tante."""
from .gemeinsam import LIEBLINGSDINGE, fragen, q, von_vorne

AUSGABE = {
    "key": "tante",
    "name": "Tante",
    "ordner": "Tante",
    "fuer": "Für meine Tante",
    "ausgabe_label": "Die Ausgabe für die Tante",
    "seed": 67,
    "einleitung": {
        "text": [
            "Liebe Tante, du bist ein ganz besonderer Mensch in meinem Leben – nah genug, um alles zu verstehen, und "
            "doch mit diesem Blick von außen, der so oft genau das Richtige sagt. Du kennst Geschichten über unsere "
            "Familie, die sonst niemand erzählt, und hast selbst so viele erlebt.",
            "Dieses Buch ist ein Ort für all das: für deine Kindheit und deine Träume, für die Liebe, für Freundinnen, "
            "Reisen und Wendepunkte – und für das, was uns beide verbindet.",
            "Es gibt kein Richtig und kein Falsch. Erzähl einfach so, wie nur du erzählen kannst.",
        ],
    },
    "steckbrief": {
        "titel": "Das bin ich",
        "fotos": ["Ich als Mädchen", "Ich heute"],
        "felder": [
            "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Sternzeichen",
            "Mein Spitzname", "Aufgewachsen in", "Meine Geschwister", "Mein Beruf",
            "Meine große Leidenschaft", "Drei Worte, die mich beschreiben",
        ],
    },
    "kapitel": [
        {
            "titel": "Wo ich herkomme", "motiv": "baum",
            "sub": "Kindheit, Familie und Geschwister",
            "zeile": "Jede Familie hat ihre eigenen Geschichten – und du kennst die besten.",
            "seiten": [
                fragen(
                    q("Wie war deine Kindheit?",
                      "Erzähl von dem Zuhause, in dem du groß geworden bist – von Räumen, Ritualen und Lieblingsplätzen."),
                    q("Woran erinnerst du dich, wenn du an deine Eltern denkst?"),
                ),
                fragen(
                    q("Wie war mein Vater oder meine Mutter, als ihr Kinder wart?",
                      "Welche Geschichte sollte ich unbedingt kennen? Und falls du durch die Liebe zu uns gekommen bist: "
                      "Wie hast du unsere Familie kennengelernt?"),
                    q("Wer hat in eurer Familie für das meiste Chaos gesorgt?"),
                ),
                fragen(
                    q("Was hast du als Kind geliebt – und wovor hattest du Angst?"),
                    q("Was wolltest du einmal werden?"),
                    q("Welches Fest deiner Kindheit ist dir unvergessen?"),
                ),
                ("dies_oder_das", {
                    "label": "Dies oder das", "titel": "Als Kind war ich eher …",
                    "paare": [("Prinzessin", "Piratin"), ("Draußen", "Drinnen"), ("Schüchtern", "Vorlaut"),
                              ("Tagebuch", "Abenteuer"), ("Brav", "Frech"), ("Sommer", "Winter"),
                              ("Malen", "Klettern"), ("Eine beste Freundin", "Eine ganze Clique"),
                              ("Ordentlich", "Chaotisch"), ("Zuhören", "Selbst erzählen")],
                }),
            ],
        },
        {
            "titel": "Mein eigener Weg", "motiv": "papierflieger",
            "sub": "Jugend, Aufbruch und große Entscheidungen",
            "zeile": "Irgendwann beginnt man, die eigene Geschichte selbst zu schreiben.",
            "seiten": [
                fragen(
                    q("Wie hast du deine Jugend erlebt?"),
                    q("Wann hast du zum ersten Mal gespürt, dass du deinen eigenen Weg gehen willst?",
                      "Was oder wer hat dir den Mut dazu gegeben?"),
                ),
                fragen(
                    q("Welche Ausbildung, welches Studium oder welcher Beruf hat dich geprägt?"),
                    q("Was war die mutigste Entscheidung deines Lebens?"),
                    q("Wovon träumst du heute noch?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "koffer",
                    "eintraege": ["Meine erste große Reise", "Mein erstes eigenes Zuhause", "Meine erste große Liebe",
                                  "Mein erster Liebeskummer", "Mein erster Tag im Beruf"],
                }),
                ("zeitleiste", {
                    "label": "Erinnerungsseite", "titel": "Meine Lebenslinie",
                    "unterzeile": "Die Stationen, die mich zu der gemacht haben, die ich bin",
                    "stationen": ["Wo alles begann", "Ein Aufbruch", "Ein Mensch, der alles veränderte",
                                  "Ein Wendepunkt", "Ein Ziel, das ich erreicht habe"],
                }),
            ],
        },
        {
            "titel": "Liebe & Freundinnen", "motiv": "herz",
            "sub": "Herzensmenschen und große Gefühle",
            "zeile": "Die Menschen, die bleiben, sind das größte Geschenk.",
            "seiten": [
                fragen(
                    q("Wer ist die große Liebe deines Lebens – und wie hat alles angefangen?",
                      "Oder: Was hat dich die Liebe bisher gelehrt?"),
                    q("Was ist für dich das Schönste an der Liebe?"),
                ),
                fragen(
                    q("Wer ist deine älteste Freundin, und was habt ihr gemeinsam erlebt?"),
                    q("Welche Freundschaft hat dein Leben verändert?"),
                    q("Wie feierst du am liebsten mit deinen Herzensmenschen?"),
                ),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Ein Moment, den ich niemals vergessen werde",
                }),
                ("sternbild_menschen", {
                    "label": "Erinnerungsseite", "titel": "Die Sterne meines Lebens",
                }),
            ],
        },
        {
            "titel": "Was mich ausmacht", "motiv": "sonne",
            "sub": "Leidenschaften, Eigenheiten und kleine Glücksmomente",
            "zeile": "Die kleinen Dinge sind oft die größten.",
            "seiten": [
                fragen(
                    q("Welche Leidenschaft begleitet dich schon dein ganzes Leben?"),
                    q("Was bringt dich zuverlässig zum Lachen?"),
                    q("Wobei vergisst du die Zeit?"),
                ),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
                ("raster", {
                    "label": "Erinnerungsseite", "titel": "Meine Lieblingsdinge", "motiv": "geschenk",
                    "felder": LIEBLINGSDINGE, "hoehe": 27,
                }),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Ich könnte niemals …",
                               "Mein heimliches Talent ist …", "Ich fühle mich am wohlsten, wenn …",
                               "Heute würde ich mich trauen, …"],
                }),
            ],
        },
        {
            "titel": "Tante sein", "motiv": "geschenk",
            "sub": "Wir beide und unsere gemeinsame Zeit",
            "zeile": "Ein Platz im Herzen, der nur dir gehört.",
            "seiten": [
                fragen(
                    q("Wie war es, als du zum ersten Mal Tante wurdest?",
                      "Wie hast du von mir erfahren – und was hast du gefühlt, als du mich zum ersten Mal im Arm hattest?"),
                    q("Welche Eigenschaft hast du schon früh an mir entdeckt?"),
                ),
                fragen(
                    q("Was haben wir zusammen erlebt, woran du dich besonders gern erinnerst?"),
                    q("Was ist das Besondere daran, Tante zu sein?"),
                    q("Was durfte ich bei dir, das zu Hause verboten war?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine schönsten Erinnerungen an uns", "motiv": "kamera",
                    "eintraege": ["Unser erster gemeinsamer Ausflug", "Ein Geburtstag, an den ich gern zurückdenke",
                                  "Ein Moment, in dem ich stolz auf dich war", "Ein Tag, an dem wir Tränen gelacht haben",
                                  "Etwas, das nur wir beide verstehen"],
                }),
                ("glas", {
                    "label": "Erinnerungsseite", "titel": "Mein Glas voller Glücksmomente",
                    "unterzeile": "Kleine Augenblicke mit dir, die mich glücklich machen",
                }),
            ],
        },
        {
            "titel": "Was ich dir mitgeben möchte", "motiv": "schluessel",
            "sub": "Erfahrungen, Ratschläge und Wünsche",
            "zeile": "Manche Türen öffnet man leichter mit einem guten Rat.",
            "seiten": [
                fragen(
                    q("Welcher Rat hat dich durchs Leben getragen?"),
                    q("Was wünschst du dir für meine Zukunft?"),
                    q("Was soll ich über unsere Familie niemals vergessen?"),
                ),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über die Liebe", "Über Freundschaft", "Über Mut", "Über das Glück"],
                }),
                ("rezept", {"label": "Rezeptseite", "titel": "Mein Lieblingsrezept für dich"}),
                ("checkliste", {
                    "label": "Unsere Wunschliste", "titel": "Was wir noch zusammen erleben wollen",
                    "vorschlaege": ["Eine Reise, nur wir zwei", "Ein Tag ganz ohne Plan",
                                    "Gemeinsam etwas Neues ausprobieren", "Ein langes Frühstück mit alten Geschichten"],
                    "leer": 8,
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Ich als junge Frau", "Wir beide heute"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Meine Herzensmenschen"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief an meine Nichte oder meinen Neffen",
                   "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "Deine Tante"}),
        ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                   "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                   "anrede": "Liebe", "gruss": "Dein Ich von heute"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Was hat dich stark gemacht?"),
            q("Wofür bist du von Herzen dankbar?"),
            q("Was möchtest du unbedingt noch erleben?"),
            q("Was soll man über dich sagen, wenn man von dir erzählt?"),
        ]}),
        von_vorne("Was ich der jungen Frau von damals heute sagen würde:"),
    ],
    "schluss": {
        "frage": "Welche Geschichte über dich oder unsere Familie soll niemals in Vergessenheit geraten?",
    },
    "rueckseite": {
        "text": [
            "Du kennst die Geschichten unserer Familie",
            "wie kaum jemand sonst –",
            "und hast selbst so viele erlebt.",
            "Dieses Buch bewahrt sie",
            "in deinen Worten und deiner Handschrift.",
        ],
        "zeile": "44 Seiten mit Fragen, Erinnerungsseiten, Rezeptseite, Briefen und Platz für Fotos",
    },
}
