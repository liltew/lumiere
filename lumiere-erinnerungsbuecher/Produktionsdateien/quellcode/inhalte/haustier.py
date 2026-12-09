"""Inhalte: Haustier-Ausgabe (Hund, Katze und andere Haustiere)."""
from .gemeinsam import fragen, q

AUSGABE = {
    "key": "haustier",
    "name": "Haustier",
    "ordner": "Haustier",
    "fuer": "Für dich und deinen Liebling",
    "ausgabe_label": "Die Haustier-Ausgabe",
    "seed": 97,
    "widmung": {
        "felder": ["Für", "Und für deinen Liebling", "Von", "Am"],
    },
    "einleitung": {
        "text": [
            "Manche Liebe hat vier Pfoten, Fell, Federn oder Schuppen – und ist trotzdem eine der größten, die es gibt. "
            "Dein Liebling hat dein Leben auf ganz eigene Weise verändert: mit kleinen Ritualen, großen Abenteuern und "
            "unzähligen Momenten, die nur ihr beide kennt.",
            "Dieses Buch ist der Ort, an dem eure gemeinsame Geschichte bleibt. Halte fest, wie ihr euch gefunden habt, "
            "was deinen Liebling so besonders macht und welche Augenblicke du niemals vergessen möchtest.",
            "Ob ihr erst seit Kurzem zusammen seid, schon viele Jahre miteinander teilt oder dein Liebling inzwischen "
            "nur noch in deinem Herzen wohnt – jede Seite gehört euch beiden.",
        ],
        "tipps": [
            "Beginne, wo du möchtest – jede Seite steht für sich.",
            "Klebe Fotos, kleine Andenken oder ein Büschel Fell ein.",
            "Notiere Daten und kleine Details – gerade sie werden später kostbar.",
        ],
    },
    "steckbrief": {
        "titel": "Darf ich vorstellen?",
        "fotos": ["Als wir uns fanden", "Heute"],
        "felder": [
            "Name", "Spitznamen", "Tierart & Rasse", "Geboren am (ungefähr)", "Bei uns seit",
            "Fell, Federn & besondere Merkmale", "Lieblingsfutter", "Lieblingsspielzeug",
            "Lieblingsplatz", "In drei Worten",
        ],
    },
    "album_sub": "Platz für Fotos und Schnappschüsse",
    "kapitel": [
        {
            "titel": "Wie alles begann", "motiv": "pfote",
            "sub": "Unser Kennenlernen",
            "zeile": "Manchmal sucht man sich nicht aus – man findet sich.",
            "seiten": [
                fragen(
                    q("Wie haben wir uns kennengelernt?",
                      "Wo war das, wer war dabei – und was hast du im allerersten Moment gefühlt?"),
                    q("Warum gerade dieses Tier – oder hat es eher dich ausgesucht?"),
                ),
                fragen(
                    q("Wie bist du auf den Namen gekommen?",
                      "Welche Namen standen noch zur Wahl – und wer durfte am Ende entscheiden?"),
                    q("Wie sah dein Leben aus, bevor dein Liebling bei dir einzog?"),
                    q("Was hast du dir damals für eure gemeinsame Zeit gewünscht?"),
                ),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Der Augenblick, in dem es um mich geschehen war",
                    "motiv": "herz", "felder": ["Wann", "Wo", "Wer war dabei"],
                    "h": "Der erste Blick, das erste Schnuppern – erzähl, wie es war.",
                }),
                ("abdruck", {
                    "label": "Erinnerungsseite", "titel": "Pfote, Tatze & Co.",
                    "platz": "Platz für Abdruck, Umriss oder Fellbüschel",
                    "hinweis": "Mit ungiftiger, tierfreundlicher Farbe, als Umriss oder mit einem Büschel Fell.",
                    "frage": "Wie lief das ab – und wer war danach schmutziger?",
                }),
            ],
        },
        {
            "titel": "Der erste gemeinsame Tag", "motiv": "haus",
            "sub": "Ankommen, Eingewöhnen, Zuhausesein",
            "zeile": "Ein neues Zuhause – für euch beide.",
            "seiten": [
                fragen(
                    q("Wie war der erste gemeinsame Tag?",
                      "Was hat dein Liebling als Erstes erkundet, beschnuppert oder vielleicht angeknabbert?"),
                    q("Wie verlief die erste Nacht?"),
                ),
                fragen(
                    q("Was musste sich in deinem Zuhause plötzlich ändern?"),
                    q("Wer aus Familie und Freundeskreis hat dein Tier zuerst ins Herz geschlossen?"),
                    q("Woran hast du gemerkt, dass dein Liebling wirklich angekommen ist?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Unsere ersten Male", "motiv": "pfote",
                    "jahr_label": "Datum",
                    "eintraege": ["Der erste Spaziergang oder Ausflug", "Das erste Lieblingsspielzeug",
                                  "Der erste Besuch beim Tierarzt", "Das erste Mal allein zu Hause",
                                  "Das erste kleine Kunststück"],
                }),
                ("zeitleiste", {
                    "label": "Erinnerungsseite", "titel": "Unsere Meilensteine", "jahr_label": "Datum",
                    "unterzeile": "Die großen Tage unserer gemeinsamen Geschichte",
                    "stationen": ["Der Tag, an dem wir uns fanden", "Der Einzug", "Der erste Geburtstag",
                                  "Das erste große Abenteuer", "Ein Tag, an dem du mich überrascht hast"],
                }),
            ],
        },
        {
            "titel": "Ganz schön eigen", "motiv": "hund",
            "sub": "Charakter, Eigenheiten und Lieblingsdinge",
            "zeile": "Kein anderes Tier auf der Welt ist genau so.",
            "seiten": [
                fragen(
                    q("Was macht deinen Hund oder deine Katze besonders?",
                      "Oder dein Kaninchen, deinen Vogel, dein Pferd – was macht genau dieses Tier einzigartig?"),
                    q("Welche lustigen Eigenheiten hat dein Tier?"),
                ),
                ("dies_oder_das", {
                    "label": "Dies oder das", "titel": "Kuscheltier oder Wirbelwind?",
                    "paare": [("Kuscheln", "Toben"), ("Sofa", "Draußen"), ("Frühaufsteher", "Langschläfer"),
                              ("Mutig", "Vorsichtig"), ("Verfressen", "Wählerisch"), ("Sonnenplatz", "Schattenplatz"),
                              ("Neugierig", "Gemütlich"), ("Schmusebacke", "Freigeist"), ("Zuhause", "Unterwegs"),
                              ("Leise", "Gesprächig"), ("Brav", "Kleiner Schlingel")],
                    "fuss": "Kreuze an, was eher zu deinem Liebling passt – und erzähl, wenn dir dabei eine Geschichte einfällt.",
                }),
                ("raster", {
                    "label": "Erinnerungsseite", "titel": "Lieblingsdinge", "motiv": "knochen",
                    "felder": ["Lieblingsfutter", "Lieblingsleckerli", "Lieblingsspielzeug", "Lieblingsplatz",
                               "Lieblingsmensch", "Lieblingsgeräusch", "Lieblingsspiel", "Lieblingsversteck"],
                    "hoehe": 27,
                }),
                ("satzanfaenge", {
                    "label": "Aus der Sicht deines Lieblings", "titel": "Das solltest du unbedingt über mich wissen",
                    "unterzeile": "Was würde dein Tier dir sagen, wenn es sprechen könnte?",
                    "motiv": "katze",
                    "saetze": ["Ich liebe es, wenn du …", "Ich verstehe einfach nicht, warum …",
                               "Das Beste am ganzen Tag ist …", "Bitte hör auf, …",
                               "Ich werde nie vergessen, wie du …"],
                }),
            ],
        },
        {
            "titel": "Unser Alltag", "motiv": "sonne",
            "sub": "Rituale, Spaziergänge und kleine Gewohnheiten",
            "zeile": "Das Glück wohnt in den ganz gewöhnlichen Tagen.",
            "seiten": [
                fragen(
                    q("Wie sieht ein ganz normaler Tag mit deinem Liebling aus?"),
                    q("Welche Rituale habt ihr – morgens, abends, nur ihr zwei?"),
                    q("Wo seid ihr am liebsten gemeinsam unterwegs?"),
                ),
                ("tageslauf", {
                    "label": "Erinnerungsseite", "titel": "Ein Tag in unserem Leben",
                    "zeiten": [("Am Morgen", "sonne"), ("Draußen & unterwegs", "blatt"),
                               ("Zur Futterzeit", "knochen"), ("Zur Kuschelzeit", "herz"),
                               ("In der Nacht", "mond")],
                }),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die uns glücklich machen",
                    "punkte": ["", "", ""],
                }),
                ("checkliste", {
                    "label": "Unsere Wunschliste", "titel": "Das wollen wir noch zusammen erleben",
                    "vorschlaege": ["Einen neuen Lieblingsort entdecken", "Ein Fotoshooting mit meinem Liebling",
                                    "Einen ganzen Tag nur zu zweit", "Etwas Neues zusammen lernen"],
                    "leer": 8,
                }),
            ],
        },
        {
            "titel": "Abenteuer & Erinnerungen", "motiv": "katze",
            "sub": "Erlebnisse, Lacher und große Momente",
            "zeile": "Gemeinsame Geschichten, die nur ihr beide kennt.",
            "seiten": [
                fragen(
                    q("Was sind eure schönsten gemeinsamen Erinnerungen?"),
                    q("Was war euer größtes Abenteuer?",
                      "Eine Reise, ein Ausreißversuch, ein Tag, der ganz anders kam als geplant?"),
                ),
                fragen(
                    q("Wann hat dein Liebling dich so richtig zum Lachen gebracht?"),
                    q("Gab es eine Zeit, in der ihr einander besonders gebraucht habt?",
                      "Wie habt ihr sie gemeinsam gemeistert?"),
                    q("Welchen Unfug hat dein Tier angestellt, über den du heute lachen kannst?"),
                ),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Ein Moment, den ich niemals vergessen werde",
                }),
                ("jahreszeiten", {
                    "label": "Erinnerungsseite", "titel": "Unser Jahr",
                    "unterzeile": "Was wir in jeder Jahreszeit am liebsten zusammen machen",
                }),
            ],
        },
        {
            "titel": "Was uns verbindet", "motiv": "herz",
            "sub": "Liebe, Dankbarkeit und was bleibt",
            "zeile": "Liebe hinterlässt Spuren – manchmal sogar Pfotenabdrücke.",
            "seiten": [
                fragen(
                    q("Was hast du durch dein Haustier gelernt?"),
                    q("Wie hat dein Liebling dein Leben verändert?"),
                ),
                ("sternbild_menschen", {
                    "label": "Erinnerungsseite", "titel": "Die Sterne unserer kleinen Welt",
                    "mitte": "Liebling",
                    "fuss": "Trag die Menschen und Tiere ein, die dein Liebling besonders liebt – und schreib dazu, warum.",
                }),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Unsere schönsten Erinnerungen", "motiv": "kamera",
                    "jahr_label": "Datum",
                    "eintraege": ["Ein ganz gewöhnlicher Tag, der besonders war", "Ein Ausflug, den wir nie vergessen",
                                  "Ein Moment, in dem mein Liebling mich getröstet hat",
                                  "Ein Tag voller Unsinn", "Ein Geburtstag oder Jahrestag"],
                }),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was mein Liebling mich gelehrt hat",
                    "motiv": "pfote",
                    "karten": ["Über Geduld", "Über Freude", "Über Vertrauen", "Über das Hier und Jetzt"],
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto", "feld2": "Was gerade passiert"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Klein & groß",
                   "titel_fotos": ["Als wir uns fanden", "Heute"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Unsere schönsten Schnappschüsse"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief an meinen Liebling", "titel": "Was ich dir schon immer sagen wollte",
                   "motiv": "pfote", "anrede": "Liebe/r", "gruss": "Dein Mensch"}),
        ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                   "unterzeile": "Damit ich nie vergesse, wie es mit dir war", "motiv": "mond",
                   "anrede": "Liebe/r", "gruss": "Dein Ich von heute"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Welche Momente möchtest du niemals vergessen?"),
            q("Wofür bist du deinem Liebling am dankbarsten?"),
            q("Was hat dein Tier dir über Liebe und Vertrauen gezeigt?"),
            q("Was wünschst du euch beiden für die Zukunft?"),
        ]}),
        ("zwei_spalten", {"label": "Ein Gedankenspiel", "titel": "Was wir voneinander\ngelernt haben",
                          "motiv": "doppelstern",
                          "spalten": ["Was du von mir gelernt hast", "Was ich von dir gelernt habe"],
                          "unten": "Was ich dir versprechen möchte:"}),
    ],
    "schluss": {
        "frage": "Welche Geschichte über deinen Liebling soll immer wieder erzählt werden?",
    },
    "rueckseite": {
        "text": [
            "Vom ersten Beschnuppern",
            "bis zu all den kleinen Ritualen –",
            "eure gemeinsame Geschichte",
            "verdient es, festgehalten zu werden.",
            "Für dich und deinen Liebling.",
        ],
        "zeile": "44 Seiten mit Fragen, Erinnerungsseiten, Abdruckseite, Briefen und Platz für Fotos",
    },
}
