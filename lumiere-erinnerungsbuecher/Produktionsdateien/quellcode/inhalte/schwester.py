"""Inhalte: Ausgabe für die Schwester."""
from .gemeinsam import LIEBLINGSDINGE, fragen, q, von_vorne

AUSGABE = {
    "key": "schwester",
    "name": "Schwester",
    "ordner": "Schwester",
    "fuer": "Für meine Schwester",
    "ausgabe_label": "Die Ausgabe für die Schwester",
    "seed": 83,
    "einleitung": {
        "text": [
            "Liebe Schwester, du kennst mich wie kaum ein anderer Mensch – und ich kenne dich. Oder doch nicht ganz? "
            "Wie hast du unsere Kindheit erlebt? Wovon hast du geträumt, als niemand zugehört hat? Und was bewegt "
            "dich heute?",
            "Dieses Buch ist für deine Geschichte: für gemeinsame Erinnerungen und für all das, was nur dir gehört. "
            "Schreib, wie du sprichst, mit Herz und mit Humor – jede Antwort ist richtig.",
            "Ich freue mich darauf, auf diesen Seiten noch einmal ganz neu zu entdecken, was dich zu dem wunderbaren "
            "Menschen gemacht hat, der du bist.",
        ],
    },
    "steckbrief": {
        "titel": "Das bin ich",
        "fotos": ["Ich als Kind", "Ich heute"],
        "felder": [
            "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Sternzeichen",
            "Mein Spitzname in der Familie", "Aufgewachsen in", "Mein Kinderzimmer war", "Mein Beruf",
            "Meine große Leidenschaft", "Drei Worte, die mich beschreiben",
        ],
    },
    "kapitel": [
        {
            "titel": "Wo wir herkommen", "motiv": "haus",
            "sub": "Kindheit, Familie und unser gemeinsames Zuhause",
            "zeile": "Manche Erinnerungen gehören nur uns beiden.",
            "seiten": [
                fragen(
                    q("Was ist deine schönste Erinnerung an unsere Kindheit?",
                      "Ein Ort, ein Geruch, ein Lied – was bringt dich sofort dorthin zurück?"),
                    q("Wie hast du dich gefühlt, als ich in dein Leben kam – oder du in meins?"),
                ),
                fragen(
                    q("Wie hast du unsere Eltern damals erlebt?"),
                    q("Was haben wir in unserem Kinderzimmer am liebsten gespielt?"),
                    q("Wofür hast du mich als Kind insgeheim bewundert?"),
                ),
                ("dies_oder_das", {
                    "label": "Dies oder das", "titel": "Als Kind war ich eher …",
                    "paare": [("Baumhaus", "Leseecke"), ("Prinzessin", "Räuberin"), ("Draußen", "Drinnen"),
                              ("Brav", "Frech"), ("Schüchtern", "Vorlaut"), ("Malen", "Turnen"),
                              ("Ferien am Meer", "Ferien in den Bergen"), ("Ordentlich", "Chaotisch"),
                              ("Frühaufsteherin", "Langschläferin"), ("Tagebuch", "Telefon")],
                }),
                ("wer_von_uns", {
                    "label": "Ganz ehrlich", "titel": "Wer von uns …?",
                    "unterzeile": "Kreuze an – Diskussionen ausdrücklich erwünscht.",
                    "fragen": ["hat sich öfter Kleidung geborgt", "war das Lieblingskind",
                               "konnte besser Geheimnisse bewahren", "hat öfter Ärger bekommen",
                               "hatte die besseren Ausreden", "hat beim Spielen gemogelt",
                               "hat länger im Bad gebraucht", "war mutiger", "hat mehr gelacht",
                               "ist nachtragender", "ruft öfter an"],
                }),
            ],
        },
        {
            "titel": "Flügge werden", "motiv": "vogel",
            "sub": "Jugend, Freundschaften und erste eigene Wege",
            "zeile": "Irgendwann wurde das Kinderzimmer zu klein für deine Träume.",
            "seiten": [
                fragen(
                    q("Wie hast du deine Jugend erlebt?",
                      "Wer waren deine Freundinnen und Freunde, wo habt ihr euch getroffen, was war euch heilig?"),
                    q("Was wolltest du damals unbedingt werden?"),
                ),
                fragen(
                    q("Wer war dein erster Schwarm – und hat er oder sie je davon erfahren?"),
                    q("Welche Musik, welche Mode und welche Idole haben dich geprägt?"),
                    q("Was war die mutigste Entscheidung deiner jungen Jahre?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "papierflieger",
                    "eintraege": ["Meine erste große Reise", "Mein erstes Konzert", "Mein erster Liebeskummer",
                                  "Mein erstes eigenes Zuhause", "Mein erster Tag im Beruf"],
                }),
                ("raster", {
                    "label": "Erinnerungsseite", "titel": "Meine Lieblingsdinge", "motiv": "geschenk",
                    "felder": LIEBLINGSDINGE, "hoehe": 27,
                }),
            ],
        },
        {
            "titel": "Meine Welt", "motiv": "kompass",
            "sub": "Beruf, Leidenschaften und Wendepunkte",
            "zeile": "Jeder Weg erzählt etwas über den Menschen, der ihn geht.",
            "seiten": [
                fragen(
                    q("Wie bist du zu dem gekommen, was du heute machst?"),
                    q("Welcher Wendepunkt hat dein Leben verändert?",
                      "Was hast du damals gefühlt – und was weißt du heute darüber?"),
                ),
                fragen(
                    q("Worauf bist du besonders stolz?"),
                    q("Welche Leidenschaft lässt dich die Zeit vergessen?"),
                    q("Wovon träumst du heute?"),
                ),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
                ("jahreszeiten", {
                    "label": "Erinnerungsseite", "titel": "Mein Jahr in vier Jahreszeiten",
                    "unterzeile": "Was ich an jeder Jahreszeit am meisten liebe",
                }),
            ],
        },
        {
            "titel": "Herzensmenschen", "motiv": "herz",
            "sub": "Liebe, Freundschaft und Menschen, die bleiben",
            "zeile": "Wer liebt, erzählt seine Geschichte nie allein.",
            "seiten": [
                fragen(
                    q("Wer ist die Liebe deines Lebens – und wie habt ihr euch gefunden?",
                      "Oder: Was hat dich die Liebe bis heute gelehrt?"),
                    q("Was bedeutet Liebe für dich?"),
                ),
                fragen(
                    q("Welche Freundschaft begleitet dich schon am längsten?"),
                    q("Wann hat dir jemand Mut gemacht, als du ihn am dringendsten gebraucht hast?"),
                    q("Wie feierst du das Leben am liebsten?"),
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
            "titel": "Wir zwei", "motiv": "zwillinge",
            "sub": "Geschwister sein – damals und heute",
            "zeile": "Eine Schwester ist ein Stück Zuhause, das mitwächst.",
            "seiten": [
                fragen(
                    q("Was bedeutet es für dich, Schwester zu sein?"),
                    q("Wie hat sich unsere Beziehung verändert, seit wir erwachsen sind?",
                      "Was ist geblieben – und was ist neu dazugekommen?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine schönsten Erinnerungen an uns", "motiv": "kamera",
                    "eintraege": ["Ein Abenteuer, das nur wir beide kennen", "Ein Urlaub, den ich nie vergesse",
                                  "Eine Nacht, in der wir nicht schlafen konnten",
                                  "Ein Moment, in dem du für mich da warst", "Ein Satz von dir, den ich nie vergesse"],
                }),
                ("glas", {
                    "label": "Erinnerungsseite", "titel": "Mein Glas voller Glücksmomente",
                    "unterzeile": "Kleine Augenblicke mit dir, die mich glücklich machen",
                }),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Insgeheim habe ich dich immer beneidet um …",
                               "Ich werde nie vergessen, wie du …", "Ich fühle mich am wohlsten, wenn …",
                               "Heimlich bin ich stolz auf …"],
                }),
            ],
        },
        {
            "titel": "Was noch kommt", "motiv": "ballon",
            "sub": "Wünsche, Träume und Lebensweisheiten",
            "zeile": "Die schönsten Kapitel sind vielleicht noch gar nicht geschrieben.",
            "seiten": [
                fragen(
                    q("Was möchtest du unbedingt noch erleben?"),
                    q("Was wünschst du dir für die nächsten zehn Jahre?"),
                    q("Was möchtest du an unsere Familie weitergeben?"),
                ),
                ("checkliste", {
                    "label": "Unsere Wunschliste", "titel": "Das machen wir noch zusammen", "motiv": "koffer",
                    "vorschlaege": ["Ein Wochenende, nur wir zwei", "Ein Abend mit alten Fotos und Tagebüchern",
                                    "Gemeinsam etwas Neues lernen", "Die Orte unserer Kindheit besuchen",
                                    "Einmal zusammen ans Meer"],
                    "leer": 7,
                }),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über die Liebe", "Über Freundschaft", "Über Mut", "Über das Glück"],
                }),
                ("rezept", {"label": "Rezeptseite", "titel": "Ein Rezept, das bleiben soll"}),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto von uns"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Wir als Kinder", "Wir heute"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Unsere Familie"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief an dich", "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "Deine Schwester"}),
        ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                   "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                   "anrede": "Liebe", "gruss": "Dein Ich von heute"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Wofür bist du dankbar?"),
            q("Was hat dich stärker gemacht, als du je gedacht hättest?"),
            q("Welche Eigenschaft unserer Eltern entdeckst du in dir?"),
            q("Was bedeutet für dich ein glückliches Leben?"),
        ]}),
        von_vorne("Was ich meinem jüngeren Ich heute sagen würde:"),
    ],
    "schluss": {
        "frage": "Welche Geschichte von uns beiden soll immer weitererzählt werden?",
    },
    "rueckseite": {
        "text": [
            "Ein Kinderzimmer, unzählige Geheimnisse,",
            "tausend gemeinsame Erinnerungen –",
            "und doch hast du deine ganz eigene Geschichte.",
            "Dieses Buch bewahrt sie",
            "in deiner Handschrift.",
        ],
        "zeile": "44 Seiten mit Fragen, Erinnerungsseiten, Rezeptseite, Briefen und Platz für Fotos",
    },
}
