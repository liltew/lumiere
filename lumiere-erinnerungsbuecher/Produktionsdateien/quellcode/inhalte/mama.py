"""Inhalte: Ausgabe für Mama."""
from .gemeinsam import fragen, q, von_vorne

AUSGABE = {
    "key": "mama",
    "name": "Mama",
    "ordner": "Mama",
    "fuer": "Für meine Mama",
    "ausgabe_label": "Die Ausgabe für Mama",
    "seed": 37,
    "einleitung": {
        "text": [
            "Liebe Mama, du kennst meine Geschichte von Anfang an – du warst ja dabei. Aber wie gut kenne ich "
            "eigentlich deine? Wer warst du, bevor du meine Mama wurdest? Wovon hast du geträumt, was hat dich "
            "geprägt, was hat dich stark gemacht?",
            "Dieses Buch ist eine Einladung, mir davon zu erzählen. Nimm dir Zeit, beginne, wo du möchtest, und "
            "schreib so, wie du mit mir sprichst. Jede Antwort ist richtig – auch ein paar Stichworte.",
            "Wenn du fertig bist, halte ich das wertvollste Geschenk in den Händen, das du mir machen kannst: "
            "deine Geschichte, in deiner Handschrift.",
        ],
    },
    "steckbrief": {
        "titel": "Das bin ich",
        "fotos": ["Ich als Mädchen", "Ich heute"],
        "felder": [
            "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Sternzeichen",
            "Mein Spitzname als Kind", "Aufgewachsen in", "Meine Eltern hießen", "Meine Geschwister",
            "Mein Beruf", "Drei Worte, die mich beschreiben",
        ],
    },
    "kapitel": [
        {
            "titel": "Das Mädchen, das ich war", "motiv": "drachen",
            "sub": "Kindheit, Familie und erste Träume",
            "zeile": "Lange bevor du Mama wurdest, warst du einfach du.",
            "seiten": [
                fragen(
                    q("Wie war deine Kindheit?",
                      "Welches Gefühl verbindest du mit diesen Jahren – und welcher Ort gehört untrennbar dazu?"),
                    q("Was wolltest du als Kind unbedingt einmal werden?"),
                ),
                fragen(
                    q("Wie war deine Mutter zu dir – und was hast du dir von ihr bewahrt?"),
                    q("Welche Erinnerung an deinen Vater trägst du bis heute bei dir?"),
                    q("Was hast du mit deinen Geschwistern oder Freundinnen am liebsten gespielt?"),
                ),
                fragen(
                    q("Was hast du als Mädchen angestellt, wovon deine Eltern nie erfahren haben?"),
                    q("Wie war deine Schulzeit – und wer hat dich damals besonders geprägt?"),
                    q("Welches Lied, welches Buch oder welches Spiel erinnert dich sofort an deine Kindheit?"),
                ),
                ("dies_oder_das", {
                    "label": "Dies oder das", "titel": "Als Kind war ich eher …",
                    "paare": [("Wildfang", "Bücherwurm"), ("Draußen", "Drinnen"), ("Laut", "Schüchtern"),
                              ("Brav", "Frech"), ("Süß", "Salzig"), ("Sommerferien", "Weihnachten"),
                              ("Klettern", "Basteln"), ("Viele Freundinnen", "Eine beste Freundin"),
                              ("Rechnen", "Aufsätze"), ("Frühaufsteherin", "Langschläferin")],
                }),
            ],
        },
        {
            "titel": "Aufbruch", "motiv": "papierflieger",
            "sub": "Jugend, Freundschaften und eigene Wege",
            "zeile": "Die Jahre, in denen du herausgefunden hast, wer du sein willst.",
            "seiten": [
                fragen(
                    q("Wie hast du deine Jugend erlebt?",
                      "Was hat dich begeistert, was hat dich bewegt – und worüber hast du mit deinen Eltern gestritten?"),
                    q("Wer war damals deine beste Freundin – und seid ihr es heute noch?"),
                ),
                fragen(
                    q("Wann bist du von zu Hause ausgezogen, und wie hat sich diese erste Freiheit angefühlt?"),
                    q("Welchen Weg hast du nach der Schule eingeschlagen – und warum gerade diesen?"),
                    q("Was war die mutigste Entscheidung deiner jungen Jahre?"),
                ),
                ("orte", {
                    "label": "Erinnerungsseite", "titel": "Orte, die zu mir gehören",
                    "orte": ["Wo ich aufgewachsen bin", "Wo ich am glücklichsten war",
                             "Wohin ich immer wieder zurückkehre", "Wohin ich unbedingt noch reisen möchte"],
                }),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
            ],
        },
        {
            "titel": "Zwei Herzen", "motiv": "herz",
            "sub": "Liebe, Partnerschaft und große Gefühle",
            "zeile": "Manche Begegnungen verändern alles.",
            "seiten": [
                fragen(
                    q("Wie hast du Papa kennengelernt?",
                      "Wo war das, was hat dich an ihm neugierig gemacht – und wie ging es weiter?"),
                    q("Erinnerst du dich an euer erstes Date?"),
                ),
                fragen(
                    q("Wann wusstest du, dass es etwas Ernstes ist?"),
                    q("Was war eure erste gemeinsame Reise – oder euer erstes gemeinsames Abenteuer?"),
                    q("Was bedeutet Liebe für dich heute – und hat sich das über die Jahre verändert?"),
                ),
                fragen(
                    q("Wie sah euer erstes gemeinsames Zuhause aus?"),
                    q("Welches Lied war damals euer Lied?"),
                    q("Was hast du über die Liebe gelernt, das du mir weitergeben möchtest?"),
                ),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Ein Moment, den ich niemals vergessen werde",
                    "motiv": "ringe",
                }),
            ],
        },
        {
            "titel": "Mama werden", "motiv": "mobile",
            "sub": "Schwangerschaft, Geburt und die ersten gemeinsamen Jahre",
            "zeile": "Plötzlich hielt ein kleiner Mensch dein Herz in den Händen.",
            "seiten": [
                fragen(
                    q("Wie hast du erfahren, dass du ein Kind bekommst – und wem hast du es als Erstes erzählt?"),
                    q("Wie war der Tag meiner Geburt?",
                      "Was hast du gefühlt, als du mich zum ersten Mal gesehen hast?"),
                ),
                fragen(
                    q("Warum habt ihr meinen Namen ausgewählt – und welche Namen standen noch zur Wahl?"),
                    q("Wie war ich als Baby?"),
                    q("Was war mein erstes Wort, und wann habe ich laufen gelernt?"),
                ),
                fragen(
                    q("Was war in meinen ersten Jahren das Schwerste für dich – und was das Schönste?"),
                    q("Welche Gutenachtgeschichte oder welches Lied gab es jeden Abend?"),
                    q("Welchen Streich von mir erzählst du bis heute gern?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine schönsten Erinnerungen mit dir", "motiv": "kamera",
                    "eintraege": ["Ein ganz gewöhnlicher Tag, der mir viel bedeutet", "Ein Urlaub, den ich nie vergesse",
                                  "Ein Geburtstag, an den ich gern zurückdenke",
                                  "Ein Moment, in dem ich so stolz auf dich war",
                                  "Ein Abend, an dem wir zusammen Tränen gelacht haben"],
                }),
            ],
        },
        {
            "titel": "Mama sein", "motiv": "blume",
            "sub": "Alltag, Liebe und alles dazwischen",
            "zeile": "Kein Beruf der Welt ist so groß – und so leise.",
            "seiten": [
                fragen(
                    q("Was bedeutet es für dich, Mama zu sein?"),
                    q("Was hast du als Mutter anders gemacht als deine eigene Mutter – und was genauso?"),
                ),
                fragen(
                    q("Wie sah ein ganz normaler Tag mit uns Kindern aus?"),
                    q("Woher hast du in anstrengenden Zeiten deine Kraft genommen?"),
                    q("Wann warst du so richtig stolz auf mich?"),
                ),
                ("glas", {
                    "label": "Erinnerungsseite", "titel": "Mein Glas voller Glücksmomente",
                    "unterzeile": "Kleine Augenblicke mit dir, die mich glücklich machen",
                }),
                ("wer_von_uns", {
                    "label": "Ehrlich gesagt", "titel": "Wir zwei",
                    "unterzeile": "Kreuze an – Diskussionen ausdrücklich erwünscht.",
                    "fragen": ["kocht besser", "ist schneller beleidigt", "kann besser trösten",
                               "kommt öfter zu spät", "singt lauter im Auto", "hat den besseren Geschmack",
                               "verliert öfter den Schlüssel", "ist dickköpfiger", "lacht über die eigenen Witze",
                               "ruft öfter an"],
                }),
            ],
        },
        {
            "titel": "Was ich dir mitgeben möchte", "motiv": "buch",
            "sub": "Rezepte, Werte und Lebensweisheiten",
            "zeile": "Das Wertvollste, was ich habe, gebe ich an dich weiter.",
            "seiten": [
                fragen(
                    q("Welche Werte waren dir in meiner Erziehung am wichtigsten?"),
                    q("Welcher Rat hat dir selbst im Leben am meisten geholfen?"),
                    q("Was wünschst du dir für meine Zukunft?"),
                ),
                ("rezept", {"label": "Rezeptseite", "titel": "Unser Familienrezept"}),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Ich träume heimlich davon, …",
                               "Am glücklichsten bin ich, wenn …", "Ich bin unglaublich stolz darauf, dass …",
                               "Wenn ich an dich denke, …"],
                }),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über die Liebe", "Über Freundschaft", "Über Mut", "Über das Glück"],
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto von uns"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Ich als junge Frau", "Wir beide heute"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Menschen, die ich liebe"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief an mein Kind", "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "Deine Mama"}),
        ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                   "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                   "anrede": "Liebe", "gruss": "Dein Ich von heute"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Worauf bist du in deinem Leben besonders stolz?"),
            q("Wann hast du dich zuletzt so richtig frei gefühlt?"),
            q("Was würdest du gern noch lernen oder erleben?"),
            q("Was soll ich niemals vergessen?"),
        ]}),
        von_vorne("Was ich der jungen Frau von damals heute sagen würde:"),
    ],
    "schluss": {
        "frage": "Welche deiner Geschichten soll ich eines Tages weitererzählen – und warum gerade diese?",
    },
    "rueckseite": {
        "text": [
            "Wer warst du, bevor du meine Mama wurdest?",
            "Wovon hast du geträumt, was hat dich geprägt?",
            "In diesem Buch erzählst du es mir –",
            "mit deinen Worten, in deiner Handschrift,",
            "für immer.",
        ],
        "zeile": "44 Seiten mit Fragen, Erinnerungsseiten, Rezeptseite, Briefen und Platz für Fotos",
    },
}
