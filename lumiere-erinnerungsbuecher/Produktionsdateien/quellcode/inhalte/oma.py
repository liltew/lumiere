"""Inhalte: Ausgabe für Oma."""
from .gemeinsam import von_vorne

AUSGABE = {
    "key": "oma",
    "name": "Oma",
    "ordner": "Oma",
    "fuer": "Für meine Oma",
    "ausgabe_label": "Die Ausgabe für Oma",
    "seed": 11,
    "einleitung": {
        "text": [
            "Liebe Oma, in deinem Leben stecken so viele Geschichten – manche hast du uns schon oft erzählt, "
            "andere vielleicht noch nie. Dieses Buch ist ein Ort für all das: für die kleinen Erinnerungen und die "
            "großen Kapitel, für Lachen, Mut und all die Momente, die dich zu dem Menschen gemacht haben, den wir so lieben.",
            "Nimm dir Zeit. Es gibt keine falschen Antworten und keine Eile. Schreib so, wie du sprichst. "
            "Und wenn eine Frage nicht zu dir passt, erzähl einfach, was dir dazu einfällt.",
            "Eines Tages wird dieses Buch zu den kostbarsten Dingen gehören, die unsere Familie besitzt. "
            "Danke, dass du deine Geschichte mit uns teilst.",
        ],
        "tipps": [
            "Beginne, wo du möchtest – jede Seite steht für sich.",
            "Klebe Fotos, Briefe oder kleine Erinnerungsstücke ein.",
            "Notiere Namen, Orte und Jahreszahlen – sie werden später unbezahlbar.",
        ],
    },
    "steckbrief": {
        "titel": "Das bin ich",
        "toc": "Steckbrief mit Fotos von damals und heute",
        "fotos": ["Ich als Kind", "Ich heute"],
        "felder": [
            "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Sternzeichen",
            "So wurde ich als Kind genannt", "Aufgewachsen in", "Meine Eltern hießen",
            "Meine Geschwister", "Mein erlernter Beruf", "Drei Worte, die mich beschreiben",
        ],
    },
    "kapitel": [
        {
            "titel": "Wo alles begann", "motiv": "haus",
            "sub": "Kindheit, Elternhaus und erste Erinnerungen",
            "zeile": "Jede große Geschichte beginnt ganz klein.",
            "seiten": [
                ("fragen", {"fragen": [
                    {"f": "Wie war deine Kindheit?",
                     "h": "Wo bist du aufgewachsen – und welche Bilder kommen dir dazu sofort in den Sinn?"},
                    {"f": "Was ist deine allererste Erinnerung?",
                     "h": "Wo warst du, wie alt ungefähr – und was ist davon bis heute geblieben?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Welche Erinnerungen hast du an deine Eltern?",
                     "h": "Wie waren sie, was hast du von ihnen gelernt – und gibt es einen Satz, den du nie vergessen hast?"},
                    {"f": "Hattest du Geschwister? Wie habt ihr euch verstanden?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Wie sah das Zuhause aus, in dem du aufgewachsen bist? Wo war dein Lieblingsplatz?"},
                    {"f": "Wie war deine Schulzeit? Welche Lehrerin oder welcher Lehrer ist dir im Gedächtnis geblieben?"},
                    {"f": "Wie wurden in deiner Familie Geburtstage und Weihnachten gefeiert?"},
                ]}),
                ("damals_heute", {
                    "label": "Erinnerungsseite", "titel": "Damals & heute",
                    "unterzeile": "Wie sich die Welt seit deiner Kindheit verändert hat",
                    "zeilen": ["Ein Brot kostete", "Zur Schule ging es", "Telefoniert wurde", "Musik hörte man",
                               "Luxus war", "Am Wochenende", "Mode bedeutete", "Spielzeug war"],
                }),
            ],
        },
        {
            "titel": "Jung und voller Träume", "motiv": "drachen",
            "sub": "Jugend, Freundschaft und erste Schritte in die Welt",
            "zeile": "Die Jahre, in denen alles möglich schien.",
            "seiten": [
                ("fragen", {"fragen": [
                    {"f": "Was wolltest du werden, als du jung warst – und was ist daraus geworden?"},
                    {"f": "Wer war deine beste Freundin, und was habt ihr zusammen erlebt?",
                     "h": "Gibt es ein Erlebnis, über das ihr heute noch lacht?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Was hast du in deiner freien Zeit am liebsten gemacht?"},
                    {"f": "Welche Musik, welche Mode und welche Stars haben deine Jugend geprägt?"},
                    {"f": "Worüber hast du mit deinen Eltern am meisten diskutiert?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Wie hast du dein erstes eigenes Geld verdient – und wofür hast du es ausgegeben?"},
                    {"f": "Was war das Mutigste, das du als junge Frau getan hast?"},
                ]}),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "papierflieger",
                    "eintraege": ["Mein erster Tanz", "Mein erster Schwarm", "Meine erste Reise ohne Eltern",
                                  "Mein erster Arbeitstag", "Meine erste eigene Wohnung"],
                }),
            ],
        },
        {
            "titel": "Die große Liebe", "motiv": "herz",
            "sub": "Wie du Opa begegnet bist",
            "zeile": "Manche Begegnungen verändern ein ganzes Leben.",
            "seiten": [
                ("fragen", {"fragen": [
                    {"f": "Wie hast du Opa kennengelernt?",
                     "h": "Wo war das, was hatte er an – und was hast du als Erstes über ihn gedacht?"},
                    {"f": "Wann wusstest du, dass er der Richtige ist?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Wie sah euer erstes Rendezvous aus?"},
                    {"f": "Wie kam es zum Heiratsantrag?"},
                    {"f": "Was hat deine Familie damals über ihn gesagt?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Erzähl von eurem Hochzeitstag: Was ist dir davon am deutlichsten in Erinnerung?"},
                    {"f": "Wie sah euer erstes gemeinsames Zuhause aus?"},
                ]}),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Ein Moment, den ich niemals vergessen werde",
                    "motiv": "ringe",
                }),
            ],
        },
        {
            "titel": "Mutter werden", "motiv": "mobile",
            "sub": "Kinder, Familie und der ganz normale Alltag",
            "zeile": "Plötzlich war da ein kleiner Mensch, der dich brauchte.",
            "seiten": [
                ("fragen", {"fragen": [
                    {"f": "Wie war es, Mutter zu werden?",
                     "h": "Was hast du gefühlt, als du dein erstes Kind zum ersten Mal im Arm gehalten hast?"},
                    {"f": "Wie seid ihr auf die Namen eurer Kinder gekommen?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Wie sah ein ganz normaler Tag in eurer Familie aus?"},
                    {"f": "Was war das Schwerste daran, Mutter zu sein – und was das Schönste?"},
                    {"f": "Welche Streiche deiner Kinder bringen dich heute noch zum Lachen?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Welche Werte waren dir in der Erziehung besonders wichtig?"},
                    {"f": "Gab es eine Zeit, in der eure Familie fest zusammenhalten musste? Was hat euch getragen?"},
                    {"f": "Welche Familientradition hast du selbst ins Leben gerufen?"},
                ]}),
                ("stammbaum", {
                    "label": "Erinnerungsseite", "titel": "Unser Familien-Sternbild",
                    "unterzeile": "Jeder Stern ist ein Mensch unserer Familie – trag die Namen ein.",
                    "ebenen": [("Meine Eltern", 2), ("Wir beide", 2), ("Unsere Kinder", 4), ("Unsere Enkelkinder", 6)],
                }),
            ],
        },
        {
            "titel": "Oma sein", "motiv": "blume",
            "sub": "Enkelkinder, Glück und gemeinsame Zeit",
            "zeile": "Ein Herz, das noch einmal größer wird.",
            "seiten": [
                ("fragen", {"fragen": [
                    {"f": "Wie hast du erfahren, dass du Oma wirst – und was hast du in diesem Moment gefühlt?"},
                    {"f": "Was bedeutet es für dich, Oma zu sein?"},
                ]}),
                ("fragen", {"fragen": [
                    {"f": "Was unternimmst du mit deinen Enkeln am allerliebsten?"},
                    {"f": "Was ist heute anders als damals, als deine eigenen Kinder klein waren?"},
                    {"f": "Welche deiner Eigenschaften entdeckst du in deinen Enkeln wieder?"},
                ]}),
                ("glas", {
                    "label": "Erinnerungsseite", "titel": "Mein Glas voller Glücksmomente",
                    "unterzeile": "Kleine Augenblicke mit meinen Enkeln, die mich glücklich machen",
                }),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
            ],
        },
        {
            "titel": "Was bleibt", "motiv": "teekanne",
            "sub": "Rezepte, Traditionen und Lebensweisheiten",
            "zeile": "Manches soll niemals verloren gehen.",
            "seiten": [
                ("fragen", {"fragen": [
                    {"f": "Welche Familienrezepte sollen niemals verloren gehen?"},
                    {"f": "Welcher Duft erinnert dich sofort an früher?"},
                    {"f": "Was möchtest du deinen Enkeln mit auf den Weg geben?"},
                ]}),
                ("rezept", {"label": "Rezeptseite", "titel": "Unser Familienrezept"}),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Ich lache am meisten, wenn …",
                               "Ich kann richtig gut …", "Heimlich bin ich stolz auf …",
                               "Mein größter Wunsch ist …"],
                }),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über die Liebe", "Über das Glück", "Über schwere Zeiten", "Über Familie"],
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Ich als junge Frau", "Ich heute – mit meinen Liebsten"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Menschen, die ich liebe"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief", "titel": "An meine Enkelkinder",
                   "unterzeile": "Was ich euch mit auf den Weg geben möchte",
                   "anrede": "Meine lieben", "gruss": "Eure Oma"}),
        ("brief", {"label": "Ein Brief", "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "In Liebe"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            {"f": "Worauf bist du in deinem Leben besonders stolz?"},
            {"f": "Was hat dir in schweren Zeiten Kraft gegeben?"},
            {"f": "Wem möchtest du heute noch einmal Danke sagen – und wofür?"},
            {"f": "Wie möchtest du, dass man sich an dich erinnert?"},
        ]}),
        von_vorne("Was ich meinem zwanzigjährigen Ich heute sagen würde:"),
    ],
    "schluss": {
        "frage": "Welche Geschichte aus deinem Leben sollen wir unseren Kindern und Enkeln immer wieder erzählen?",
    },
    "notizen": {
        "label": "Notizen", "titel": "Was noch erzählt werden will",
        "unterzeile": "Für Gedanken, Zeichnungen, Daten und alles, was in keine Frage gepasst hat.",
    },
    "rueckseite": {
        "text": [
            "Von der Küche deiner Kindheit",
            "bis zum Lachen deiner Enkel –",
            "in deinem Leben stecken Geschichten,",
            "die niemals verloren gehen sollen.",
            "Dieses Buch bewahrt sie in deiner Handschrift.",
        ],
        "zeile": "44 Seiten mit Fragen, Erinnerungsseiten, Rezeptseite, Briefen und Platz für Fotos",
    },
}
