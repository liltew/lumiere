"""Inhalte: Ausgabe für Paare – zum gemeinsamen Ausfüllen."""
from .gemeinsam import TYPISCH, fragen, q

AUSGABE = {
    "key": "paar",
    "name": "Paar",
    "ordner": "Paar",
    "buchtitel": "Unsere<br>Geschichte.",
    "fuer": "Für uns zwei",
    "ausgabe_label": "Die Ausgabe für Paare",
    "inhalt_titel": "Was euch erwartet",
    "seed": 103,
    "widmung": {
        "felder": ["Für", "Von", "Am", "Zu diesem Anlass"],
        "titel": "Für euch",
        "frage": "Ein paar Worte zum Anfang",
    },
    "einleitung": {
        "titel": "Bevor ihr beginnt",
        "tipps_titel": "So entsteht euer Buch",
        "text": [
            "Jede Liebe hat ihre eigene Geschichte: einen ersten Blick, ein erstes Lachen, unzählige kleine Momente "
            "und ein paar große. Vieles davon erzählt man sich immer wieder – und vieles gerät leise in Vergessenheit.",
            "Dieses Buch ist für eure gemeinsame Geschichte. Füllt es zusammen aus, an langen Abenden, auf Reisen oder "
            "Seite für Seite über die Jahre. Schreibt abwechselnd, jeder in seiner eigenen Handschrift – gerade dort, "
            "wo ihr euch unterschiedlich erinnert, wird es am schönsten.",
            "Am Ende haltet ihr ein Buch in den Händen, das es nur einmal gibt: eures.",
        ],
        "tipps": [
            "Beginnt, wo ihr möchtet – jede Seite steht für sich.",
            "Schreibt abwechselnd und nehmt gern zwei verschiedene Stiftfarben.",
            "Klebt Fotos, Eintrittskarten und kleine Andenken ein.",
        ],
    },
    "steckbrief": {
        "titel": "Das sind wir",
        "toc": "Steckbrief mit Fotos von damals und heute",
        "fotos": ["Unser erstes Foto", "Wir heute"],
        "felder": [
            "Unsere Namen", "Zusammen seit", "Kennengelernt in", "Unser erstes Date", "Unser Lied",
            "Unser Lieblingsort", "Unsere Spitznamen füreinander", "Wir wohnen in",
            "Unser größtes gemeinsames Abenteuer", "Drei Worte, die uns beschreiben",
        ],
    },
    "album_sub": "Platz für eure Fotos und kleine Schätze",
    "kapitel": [
        {
            "titel": "Zwei Wege", "motiv": "doppelstern",
            "sub": "Wer wir waren, bevor es uns gab",
            "zeile": "Zwei Sterne, lange bevor sie sich fanden.",
            "seiten": [
                fragen(
                    q("Wo seid ihr beide aufgewachsen – und wie würdet ihr eure Kindheit beschreiben?",
                      "Jeder erzählt seine eigene Geschichte, in seiner eigenen Handschrift."),
                    q("Was hat jeden von euch zu dem Menschen gemacht, der er heute ist?"),
                ),
                fragen(
                    q("Wie sah euer Leben aus, kurz bevor ihr euch begegnet seid?"),
                    q("Wovon habt ihr damals geträumt?"),
                    q("Was hättet ihr nie geglaubt, wenn man es euch damals über eure Zukunft erzählt hätte?"),
                ),
                ("zwei_spalten", {
                    "label": "Erinnerungsseite", "titel": "Bevor es uns gab", "motiv": "zwillinge",
                    "unterzeile": "Jede Spalte in einer eigenen Handschrift",
                    "spalten": ["Mein Leben damals", "Dein Leben damals"],
                    "unten": "Was wir beide schon damals gemeinsam hatten:",
                }),
                ("dies_oder_das", {
                    "label": "Dies oder das", "titel": "Typisch wir?",
                    "paare": TYPISCH,
                    "fuss": "Kreuzt an, was zu euch passt – und wo ihr euch nicht einig seid, schreibt beide dazu.",
                }),
            ],
        },
        {
            "titel": "Wie alles begann", "motiv": "herz",
            "sub": "Kennenlernen, erste Blicke, erstes Date",
            "zeile": "Manche Begegnungen verändern alles.",
            "seiten": [
                fragen(
                    q("Wie habt ihr euch kennengelernt?",
                      "Wo war das, wer war dabei – und was habt ihr im allerersten Moment gedacht?"),
                    q("Was ist euch als Erstes aneinander aufgefallen?"),
                ),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Unser erstes Date", "motiv": "herz",
                    "felder": ["Wann", "Wo", "Was wir unternommen haben"],
                    "h": "Erzählt, so genau ihr könnt – wer war nervöser, was wurde gesagt, wie ging der Abend zu Ende?",
                }),
                fragen(
                    q("Wann wusstet ihr, dass es etwas Ernstes ist?"),
                    q("Wer hat zuerst „Ich liebe dich“ gesagt – und wie war das?"),
                    q("Was haben eure Freunde und Familien damals über euch gesagt?"),
                ),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Als ich dich zum ersten Mal sah …",
                    "unterzeile": "Jeder ergänzt die Sätze für sich – dann tauscht ihr.",
                    "saetze": ["Ich dachte sofort …", "Mir fiel auf, dass du …", "Ich war nervös, weil …",
                               "Ich wusste, dass ich dich wiedersehen will, als …", "Heute weiß ich …"],
                }),
            ],
        },
        {
            "titel": "Unsere ersten Male", "motiv": "ballon",
            "sub": "Gemeinsame Anfänge und erste Abenteuer",
            "zeile": "Alles war neu – und alles war aufregend.",
            "seiten": [
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Unsere ersten Male", "motiv": "papierflieger",
                    "eintraege": ["Unser erster Kuss", "Unsere erste gemeinsame Reise",
                                  "Unser erster Streit – und wie wir uns versöhnt haben",
                                  "Das erste Treffen mit unseren Familien", "Unser erstes gemeinsames Zuhause"],
                }),
                fragen(
                    q("Welche Reise hat euch als Paar am meisten geprägt?"),
                    q("Welches gemeinsame Erlebnis erzählt ihr anderen am liebsten?"),
                    q("Was ist das Verrückteste, das ihr zusammen gemacht habt?"),
                ),
                ("zeitleiste", {
                    "label": "Erinnerungsseite", "titel": "Unsere Meilensteine", "jahr_label": "Datum",
                    "unterzeile": "Die großen Tage unserer gemeinsamen Geschichte",
                    "stationen": ["Der Tag, an dem wir uns kennenlernten", "Der Tag, an dem wir ein Paar wurden",
                                  "Unsere erste gemeinsame Reise", "Unser erstes gemeinsames Zuhause",
                                  "Ein Tag, der alles verändert hat"],
                }),
                ("orte", {
                    "label": "Erinnerungsseite", "titel": "Unsere Orte",
                    "orte": ["Wo wir uns kennengelernt haben", "Wo wir am glücklichsten waren",
                             "Ein Ort, der nur uns gehört", "Wohin wir unbedingt noch wollen"],
                }),
            ],
        },
        {
            "titel": "Unser Alltag", "motiv": "teekanne",
            "sub": "Rituale, Eigenheiten und kleine Dinge",
            "zeile": "Das Glück wohnt in den kleinen Dingen.",
            "seiten": [
                fragen(
                    q("Wie sieht ein ganz normaler Sonntag bei euch aus?"),
                    q("Welche kleinen Rituale gehören nur euch?"),
                    q("Wofür seid ihr im Alltag am dankbarsten?"),
                ),
                ("wer_von_uns", {
                    "label": "Ganz ehrlich", "titel": "Wer von uns …?",
                    "unterzeile": "Tragt oben eure Initialen ein und kreuzt an – Diskussionen ausdrücklich erwünscht.",
                    "spalten": ["", ""],
                    "fragen": ["kocht besser", "braucht morgens länger", "entschuldigt sich zuerst",
                               "ist romantischer", "ist ordentlicher", "verliert öfter den Schlüssel",
                               "hat die besseren Ideen", "schläft beim Film zuerst ein", "ist mutiger",
                               "hat den besseren Musikgeschmack", "hat zuerst „Ich liebe dich“ gesagt"],
                }),
                ("tageslauf", {
                    "label": "Erinnerungsseite", "titel": "Ein Tag in unserem Leben",
                    "zeiten": [("Am Morgen", "sonne"), ("Unterwegs", "fahrrad"), ("Am Esstisch", "teekanne"),
                               ("Am Abend", "herz"), ("In der Nacht", "mond")],
                }),
                ("glas", {
                    "label": "Erinnerungsseite", "titel": "Unser Glas voller Glücksmomente",
                    "unterzeile": "Kleine Augenblicke, die uns glücklich machen",
                }),
            ],
        },
        {
            "titel": "Stürme & Sterne", "motiv": "leuchtturm",
            "sub": "Was uns stark gemacht hat",
            "zeile": "Gemeinsam findet man auch im Sturm den Weg.",
            "seiten": [
                fragen(
                    q("Welche schwere Zeit habt ihr gemeinsam gemeistert?",
                      "Und was hat euch dabei getragen?"),
                    q("Was habt ihr voneinander gelernt?"),
                ),
                fragen(
                    q("Worüber seid ihr euch (fast) nie einig – und wie geht ihr damit um?"),
                    q("Was ist euer Geheimnis für die Versöhnung?"),
                    q("Wann wart ihr so richtig stolz aufeinander?"),
                ),
                ("sternbild_menschen", {
                    "label": "Erinnerungsseite", "titel": "Die Sterne unseres Lebens", "mitte": "Wir",
                    "fuss": "Schreibt zu jedem Stern einen Namen – und darunter, warum dieser Mensch euer Leben heller macht.",
                }),
                ("karten", {
                    "label": "Was wir gelernt haben", "titel": "Unsere Weisheiten für die Liebe",
                    "karten": ["Über Vertrauen", "Über Streit", "Über Geduld", "Über das Glück"],
                }),
            ],
        },
        {
            "titel": "Unsere Zukunft", "motiv": "berg",
            "sub": "Träume, Pläne und Versprechen",
            "zeile": "Das Schönste liegt vielleicht noch vor uns.",
            "seiten": [
                fragen(
                    q("Wie stellt ihr euch euer Leben in zwanzig Jahren vor?"),
                    q("Welche Träume wollt ihr euch noch gemeinsam erfüllen?"),
                    q("Was soll sich zwischen euch niemals ändern?"),
                ),
                ("checkliste", {
                    "label": "Unsere Wunschliste", "titel": "Das machen wir noch zusammen",
                    "vorschlaege": ["Eine Reise ans andere Ende der Welt", "Ein Sonnenaufgang an unserem Lieblingsort",
                                    "Gemeinsam etwas ganz Neues lernen", "Unseren Kennenlerntag jedes Jahr feiern",
                                    "Eine Nacht unter freiem Himmel"],
                    "leer": 7,
                }),
                ("skala", {
                    "label": "Ganz ehrlich", "titel": "Wie wir die Welt sehen", "motiv": "kompass",
                    "paare": [("Kopf", "Bauch"), ("Planen", "Einfach machen"), ("Sicherheit", "Abenteuer"),
                              ("Zu Hause", "Unterwegs"), ("Reden", "Schweigen"), ("Ernst", "Albern"),
                              ("Geduldig", "Ungeduldig"), ("Großstadt", "Weite Natur"), ("Gestern", "Morgen")],
                    "fuss": "Markiert auf jeder Linie, wo ihr euch seht – am besten jeder in einer eigenen Farbe.",
                }),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Was ich dir verspreche",
                    "unterzeile": "Jeder ergänzt die Sätze für sich.",
                    "saetze": ["Ich verspreche dir, dass ich …", "Ich werde nie aufhören, …",
                               "Wenn es einmal schwer wird, …", "Jeden Tag möchte ich …", "Für immer …"],
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Unser Lieblingsfoto"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Wir am Anfang", "Wir heute"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Unsere schönsten Momente"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief an dich", "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "In Liebe"}),
        ("brief", {"label": "Die Antwort", "titel": "Und was ich dir antworte", "motiv": "mond",
                   "anrede": "Liebe/r", "gruss": "In Liebe"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Was bedeutet Liebe für euch heute – und was bedeutete sie am Anfang?"),
            q("Wofür seid ihr einander am dankbarsten?"),
            q("Was soll man sich über euch einmal erzählen?"),
            q("Was bedeutet für euch Zuhause?"),
        ]}),
        ("zwei_spalten", {"label": "Ein Gedankenspiel", "titel": "Wenn wir noch einmal\nvon vorne anfangen könnten",
                          "motiv": "uhr",
                          "spalten": ["Das würden wir genauso wieder tun", "Das würden wir anders machen"],
                          "unten": "Was wir uns am Anfang gern gesagt hätten:"}),
    ],
    "schluss": {
        "frage": "Welche Geschichte über uns soll immer weitererzählt werden – vielleicht eines Tages unseren Kindern oder Enkeln?",
        "von": "Aufgeschrieben von",
    },
    "rueckseite": {
        "text": [
            "Zwei Geschichten, die sich gefunden haben,",
            "ein erster Blick, ein erstes Lachen –",
            "und plötzlich wurde aus Ich ein Wir.",
            "Dieses Buch erzählt eure Geschichte,",
            "in euren Handschriften.",
        ],
    },
}
