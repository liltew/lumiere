"""Inhalte: Ausgabe für den Onkel."""
from .gemeinsam import fragen, q, von_vorne

AUSGABE = {
    "key": "onkel",
    "name": "Onkel",
    "ordner": "Onkel",
    "fuer": "Für meinen Onkel",
    "ausgabe_label": "Die Ausgabe für den Onkel",
    "seed": 53,
    "einleitung": {
        "text": [
            "Lieber Onkel, du gehörst zu den Menschen, die mein Leben von Anfang an begleitet haben – mal als "
            "Komplize, mal als Ratgeber, mal als der, der die besten Geschichten auf Lager hat. Höchste Zeit, dass "
            "diese Geschichten nicht nur am Familientisch erzählt werden.",
            "In diesem Buch ist Platz für dein Leben: für deine Kindheit, für Abenteuer, Umwege und Leidenschaften – "
            "und natürlich für all das, was du über unsere Familie weißt und sonst niemand.",
            "Schreib, was dir in den Sinn kommt, in deinem Tempo und auf deine Art. Ich freue mich auf jede einzelne Seite.",
        ],
    },
    "steckbrief": {
        "titel": "Das bin ich",
        "fotos": ["Ich als Kind", "Ich heute"],
        "felder": [
            "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Sternzeichen",
            "Mein Spitzname", "Aufgewachsen in", "Meine Geschwister", "Mein Beruf",
            "Meine große Leidenschaft", "Drei Worte, die mich beschreiben",
        ],
    },
    "kapitel": [
        {
            "titel": "Woher ich komme", "motiv": "haus",
            "sub": "Kindheit, Elternhaus und Geschwister",
            "zeile": "Lange bevor du Onkel wurdest, warst du selbst ein Kind voller Fragen.",
            "seiten": [
                fragen(
                    q("Wie war deine Kindheit?",
                      "Welcher Ort, welcher Geruch, welches Geräusch bringt dich sofort dorthin zurück?"),
                    q("Was war in deiner Familie ganz typisch – und wäre anderswo undenkbar gewesen?"),
                ),
                fragen(
                    q("Wie war mein Vater oder meine Mutter als Kind?",
                      "Gibt es eine Geschichte, die ich unbedingt kennen sollte – vielleicht sogar eine, die man mir bisher verschwiegen hat? "
                      "Und falls du durch die Liebe zu uns gekommen bist: Wie hast du unsere Familie kennengelernt?"),
                    q("Wie habt ihr Geschwister euch verstanden – und wer hat sich meistens durchgesetzt?"),
                ),
                fragen(
                    q("Was wolltest du als Kind einmal werden?"),
                    q("Welchen Unsinn hast du als Kind angestellt?"),
                    q("Welcher Mensch aus deiner Kindheit hat dich besonders geprägt?"),
                ),
                ("damals_heute", {
                    "label": "Erinnerungsseite", "titel": "Damals & heute",
                    "unterzeile": "So hat sich die Welt seit meiner Kindheit verändert",
                    "zeilen": ["Mein Kinderzimmer", "Mein Schulweg", "Musik kam aus", "Verabredet hat man sich",
                               "Ein Abenteuer war", "Mein Taschengeld", "Mein Lieblingsessen", "Ein großer Wunsch"],
                }),
            ],
        },
        {
            "titel": "Wilde Jahre", "motiv": "zelt",
            "sub": "Jugend, Freiheit und Abenteuer",
            "zeile": "Die Jahre, über die man heute noch lacht.",
            "seiten": [
                fragen(
                    q("Wie hast du deine Jugend erlebt?"),
                    q("Was war das größte Abenteuer deiner jungen Jahre?",
                      "Eine Reise, ein Umzug, eine Nacht, die ganz anders kam als geplant?"),
                ),
                fragen(
                    q("Mit wem hast du damals die meiste Zeit verbracht?"),
                    q("Welche Musik, welche Filme und welcher Stil haben dich geprägt?"),
                    q("Welche Regel hast du damals am liebsten gebrochen?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "papierflieger",
                    "eintraege": ["Meine erste große Reise", "Mein erstes Konzert", "Meine erste große Liebe",
                                  "Mein erster eigener Schlüssel", "Mein erster Tag im Job"],
                }),
                ("orte", {
                    "label": "Erinnerungsseite", "titel": "Orte meines Lebens",
                    "orte": ["Wo ich groß geworden bin", "Wo ich mich frei gefühlt habe",
                             "Ein Ort, der mein Leben verändert hat", "Wohin ich unbedingt noch reisen möchte"],
                }),
            ],
        },
        {
            "titel": "Mein Weg", "motiv": "kompass",
            "sub": "Beruf, Leidenschaften und Umwege",
            "zeile": "Nicht jeder Umweg ist ein Fehler – manche führen genau ans Ziel.",
            "seiten": [
                fragen(
                    q("Wie bist du zu dem gekommen, was du heute beruflich machst?"),
                    q("Was war die beste Entscheidung deines Lebens?"),
                ),
                fragen(
                    q("Welche Leidenschaft lässt dich die Zeit vergessen?"),
                    q("Gab es einen Umweg, der sich am Ende gelohnt hat?"),
                    q("Wovon träumst du heute noch?"),
                ),
                ("skala", {
                    "label": "Ganz ehrlich", "titel": "Wie ich die Welt sehe", "motiv": "doppelstern",
                    "paare": [("Kopf", "Bauch"), ("Planen", "Einfach machen"), ("Sicherheit", "Abenteuer"),
                              ("Stadt", "Land"), ("Zuhören", "Erzählen"), ("Ernst", "Albern"),
                              ("Allein", "In Gesellschaft"), ("Erinnern", "Nach vorn schauen"),
                              ("Geduldig", "Ungeduldig")],
                }),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
            ],
        },
        {
            "titel": "Liebe & Freundschaft", "motiv": "herz",
            "sub": "Menschen, die dein Herz berühren",
            "zeile": "Am Ende zählen die Menschen, die geblieben sind.",
            "seiten": [
                fragen(
                    q("Wer ist die große Liebe deines Lebens – und wie habt ihr euch gefunden?",
                      "Und wenn sie noch auf sich warten lässt: Was hast du bisher über die Liebe gelernt?"),
                    q("Was ist für dich das Geheimnis einer guten Beziehung?"),
                ),
                fragen(
                    q("Wer ist dein ältester Freund – und was verbindet euch bis heute?"),
                    q("Wann hat dich ein Mensch so richtig überrascht?"),
                    q("Für wen würdest du mitten in der Nacht losfahren?"),
                ),
                ("sternbild_menschen", {
                    "label": "Erinnerungsseite", "titel": "Die Sterne meines Lebens",
                }),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Ein Moment, den ich niemals vergessen werde",
                }),
            ],
        },
        {
            "titel": "Onkel sein", "motiv": "drachen",
            "sub": "Wir beide und unsere gemeinsamen Geschichten",
            "zeile": "Ein bisschen Freund, ein bisschen Vorbild, ein bisschen Komplize.",
            "seiten": [
                fragen(
                    q("Wie war es, als du zum ersten Mal Onkel wurdest?",
                      "Wo warst du, als du von mir erfahren hast – und was hast du gedacht, als du mich zum ersten Mal gesehen hast?"),
                    q("Wie war ich als kleines Kind?"),
                ),
                fragen(
                    q("Was haben wir zusammen erlebt, woran du dich besonders gern erinnerst?"),
                    q("Was hast du mir beigebracht, das ich vielleicht gar nicht mehr weiß?"),
                    q("Was macht für dich einen guten Onkel aus?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine schönsten Erinnerungen an uns", "motiv": "kamera",
                    "eintraege": ["Unser erstes gemeinsames Abenteuer", "Ein Geburtstag, den ich nie vergesse",
                                  "Ein Moment, in dem ich stolz auf dich war", "Ein Tag, an dem wir Tränen gelacht haben",
                                  "Etwas, das nur wir beide wissen"],
                }),
                ("wer_von_uns", {
                    "label": "Ehrlich gesagt", "titel": "Wir zwei",
                    "unterzeile": "Kreuze an – Widerspruch ist ausdrücklich erlaubt.",
                    "fragen": ["erzählt die besseren Witze", "ist der größere Dickkopf", "kann besser kochen",
                               "kommt öfter zu spät", "ist abenteuerlustiger", "hat den besseren Musikgeschmack",
                               "gewinnt öfter beim Kartenspielen", "ist schneller gerührt",
                               "kann besser ein Geheimnis bewahren", "hat mehr Geduld"],
                }),
            ],
        },
        {
            "titel": "Was ich dir mitgeben möchte", "motiv": "leuchtturm",
            "sub": "Ratschläge, Erfahrungen und Lebensweisheiten",
            "zeile": "Ein Licht für die Wege, die noch vor dir liegen.",
            "seiten": [
                fragen(
                    q("Welcher Rat hat dir selbst im Leben am meisten geholfen?"),
                    q("Was wünschst du dir für meine Zukunft?"),
                    q("Welche Familientradition soll ich unbedingt weiterführen?"),
                ),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Ich könnte stundenlang reden über …",
                               "Mich bringt zum Lachen, wenn …", "Ich wäre gern einmal …",
                               "Heimlich bin ich stolz auf …"],
                }),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über Freundschaft", "Über Mut", "Über Geld und Glück", "Über die Familie"],
                }),
                ("checkliste", {
                    "label": "Unsere Wunschliste", "titel": "Was wir unbedingt noch zusammen machen sollten",
                    "vorschlaege": ["Eine Reise, nur wir zwei", "Ein Abend mit alten Fotos und Geschichten",
                                    "Gemeinsam etwas Neues lernen", "Einmal zusammen den Sonnenaufgang ansehen"],
                    "leer": 8,
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Ich als junger Mann", "Wir beide heute"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Meine Lieblingsmenschen"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief an meine Nichte oder meinen Neffen",
                   "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "Dein Onkel"}),
        ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                   "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                   "anrede": "Lieber", "gruss": "Dein Ich von heute"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Was hat dich das Leben gelehrt, das in keinem Buch steht?"),
            q("Wofür bist du heute besonders dankbar?"),
            q("Was möchtest du unbedingt noch erleben?"),
            q("Woran sollen sich die Menschen erinnern, wenn sie an dich denken?"),
        ]}),
        von_vorne("Was ich meinem jüngeren Ich heute sagen würde:"),
    ],
    "schluss": {
        "frage": "Welche Geschichte über dich – oder über unsere Familie – soll immer weitererzählt werden?",
    },
    "rueckseite": {
        "text": [
            "Ein bisschen Freund, ein bisschen Vorbild,",
            "ein bisschen Komplize –",
            "und ein Leben voller Geschichten,",
            "die es wert sind, aufgeschrieben zu werden.",
            "Dieses Buch bewahrt sie in deiner Handschrift.",
        ],
    },
}
