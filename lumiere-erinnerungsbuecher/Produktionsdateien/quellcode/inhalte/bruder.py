"""Inhalte: Ausgabe für den Bruder."""
from .gemeinsam import TYPISCH, fragen, q, von_vorne

AUSGABE = {
    "key": "bruder",
    "name": "Bruder",
    "ordner": "Bruder",
    "fuer": "Für meinen Bruder",
    "ausgabe_label": "Die Ausgabe für den Bruder",
    "seed": 71,
    "einleitung": {
        "text": [
            "Lieber Bruder, wir teilen so viel: Eltern, Erinnerungen, vielleicht ein Kinderzimmer und ganz sicher ein "
            "paar Geheimnisse. Und trotzdem gibt es so vieles, das ich nie von dir gehört habe – wie du die Dinge "
            "damals erlebt hast, wovon du träumst und was dich bewegt.",
            "Dieses Buch ist für deine Geschichte: für die Kindheit, die wir uns geteilt haben, und für all die Wege, "
            "die du allein gegangen bist. Schreib ehrlich, schreib mit Humor, schreib so, wie nur du es kannst.",
            "Ich freue mich darauf, dich auf diesen Seiten noch einmal ganz neu kennenzulernen.",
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
            "titel": "Unsere Anfänge", "motiv": "zwillinge",
            "sub": "Kindheit, Familie und gemeinsame Erinnerungen",
            "zeile": "Zwei Sterne, ein Himmel – so fing alles an.",
            "seiten": [
                fragen(
                    q("Was ist deine früheste Erinnerung an uns beide?",
                      "Wo waren wir, wie alt warst du – und wer hat angefangen?"),
                    q("Wie war es, mit mir aufzuwachsen – ganz ehrlich?"),
                ),
                fragen(
                    q("Wie hast du unsere Eltern als Kind erlebt?"),
                    q("Worüber haben wir am häufigsten gestritten – und wie haben wir uns wieder vertragen?"),
                    q("Welchen Streich haben wir gemeinsam ausgeheckt?"),
                ),
                fragen(
                    q("Was war das schönste Familienritual unserer Kindheit?"),
                    q("Welcher Familienurlaub ist dir unvergessen?"),
                    q("Was hast du dir als Kind von mir abgeschaut – oder ich mir von dir?"),
                ),
                ("wer_von_uns", {
                    "label": "Ganz ehrlich", "titel": "Wer von uns …?",
                    "unterzeile": "Kreuze an – Diskussionen ausdrücklich erwünscht.",
                    "fragen": ["war das Lieblingskind", "hat öfter Ärger bekommen", "hat mehr gepetzt",
                               "hatte die besseren Ausreden", "war mutiger", "hat sich das größere Stück genommen",
                               "hat länger geschlafen", "war ordentlicher", "hat beim Spielen gemogelt",
                               "war lauter", "hat mehr Unsinn gemacht"],
                }),
            ],
        },
        {
            "titel": "Groß werden", "motiv": "fahrrad",
            "sub": "Jugend, Freunde und erste Freiheiten",
            "zeile": "Plötzlich waren die Fahrräder größer – und die Pläne auch.",
            "seiten": [
                fragen(
                    q("Wie hast du deine Jugend erlebt?",
                      "Wer waren deine Freunde, wo habt ihr euch getroffen, was war euch wichtig?"),
                    q("Was wolltest du damals einmal werden?"),
                ),
                fragen(
                    q("Welche Musik, welche Filme und welche Idole haben dich geprägt?"),
                    q("Was hast du als Jugendlicher gemacht, wovon unsere Eltern bis heute nichts wissen?"),
                    q("Wer war deine erste große Liebe?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "papierflieger",
                    "eintraege": ["Mein erstes Konzert", "Meine erste Reise ohne Eltern", "Mein erster Job",
                                  "Mein erstes eigenes Zuhause", "Der Tag, an dem ich ausgezogen bin"],
                }),
                ("dies_oder_das", {
                    "label": "Dies oder das", "titel": "Typisch ich",
                    "paare": TYPISCH,
                }),
            ],
        },
        {
            "titel": "Mein Weg", "motiv": "berg",
            "sub": "Ausbildung, Beruf und große Entscheidungen",
            "zeile": "Jeder Gipfel beginnt mit dem ersten Schritt.",
            "seiten": [
                fragen(
                    q("Wie bist du zu dem gekommen, was du heute machst?"),
                    q("Welche Entscheidung hat dein Leben in eine neue Richtung gelenkt?",
                      "Und wie hast du dich damals dabei gefühlt?"),
                ),
                fragen(
                    q("Worauf bist du besonders stolz?"),
                    q("Was war die größte Herausforderung, die du gemeistert hast?"),
                    q("Welche Leidenschaft lässt dich alles andere vergessen?"),
                ),
                ("orte", {
                    "label": "Erinnerungsseite", "titel": "Orte meines Lebens",
                    "orte": ["Wo ich mich zu Hause fühle", "Wo ich am glücklichsten war",
                             "Ein Ort, der mich verändert hat", "Wohin ich unbedingt noch möchte"],
                }),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
            ],
        },
        {
            "titel": "Herzenssachen", "motiv": "herz",
            "sub": "Liebe, Freundschaft und Menschen, die bleiben",
            "zeile": "Am Ende zählt, wen man an seiner Seite hat.",
            "seiten": [
                fragen(
                    q("Wer ist der wichtigste Mensch an deiner Seite – und wie habt ihr euch gefunden?"),
                    q("Was hast du über die Liebe gelernt?"),
                ),
                fragen(
                    q("Welche Freundschaft begleitet dich schon am längsten?"),
                    q("Was macht für dich einen echten Freund aus?"),
                    q("Wann hat dir jemand geholfen, ohne dass du fragen musstest?"),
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
            "titel": "Wir zwei", "motiv": "doppelstern",
            "sub": "Geschwister sein – damals und heute",
            "zeile": "Wer einen Bruder hat, ist niemals ganz allein.",
            "seiten": [
                fragen(
                    q("Was bedeutet es für dich, Bruder zu sein?"),
                    q("Wie hat sich unsere Beziehung über die Jahre verändert?",
                      "Gab es eine Zeit, in der wir uns fremd waren – und was hat uns wieder zusammengebracht?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine schönsten Erinnerungen an uns", "motiv": "kamera",
                    "eintraege": ["Ein Abenteuer, das nur wir beide kennen", "Ein Familienfest, an das ich gern zurückdenke",
                                  "Ein Moment, in dem du für mich da warst", "Ein Tag, an dem wir Tränen gelacht haben",
                                  "Ein Satz von dir, den ich nie vergesse"],
                }),
                fragen(
                    q("Wann warst du so richtig stolz auf mich?"),
                    q("Was schätzt du an mir, auch wenn du es selten sagst?"),
                    q("Was sollten wir als Geschwister unbedingt noch gemeinsam erleben?"),
                ),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Insgeheim habe ich dich immer beneidet um …",
                               "Ich werde nie vergessen, wie du …", "Mich macht glücklich, wenn …",
                               "Heimlich bin ich stolz auf …"],
                }),
            ],
        },
        {
            "titel": "Blick nach vorn", "motiv": "leuchtturm",
            "sub": "Wünsche, Träume und Lebensweisheiten",
            "zeile": "Das Beste liegt vielleicht noch vor uns.",
            "seiten": [
                fragen(
                    q("Was möchtest du in deinem Leben unbedingt noch erleben?"),
                    q("Wie stellst du dir dein Leben in zwanzig Jahren vor?"),
                    q("Was wünschst du dir für unsere Familie?"),
                ),
                ("checkliste", {
                    "label": "Unsere Wunschliste", "titel": "Das machen wir noch zusammen",
                    "vorschlaege": ["Eine Reise, nur wir zwei", "Ein Abend mit unseren alten Fotos",
                                    "Ein Konzert wie früher", "Gemeinsam etwas Verrücktes wagen",
                                    "Die Orte unserer Kindheit besuchen"],
                    "leer": 7,
                }),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über Freundschaft", "Über Mut", "Über Familie", "Über das Glück"],
                }),
                ("skala", {
                    "label": "Ganz ehrlich", "titel": "Wie ich die Welt sehe", "motiv": "kompass",
                    "paare": [("Kopf", "Bauch"), ("Planen", "Einfach machen"), ("Sicherheit", "Abenteuer"),
                              ("Allein", "Mit anderen"), ("Reden", "Schweigen"), ("Ernst", "Albern"),
                              ("Geduldig", "Ungeduldig"), ("Großstadt", "Weite Natur"),
                              ("Gestern", "Morgen")],
                }),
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
                   "anrede": "Liebe/r", "gruss": "Dein Bruder"}),
        ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                   "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                   "anrede": "Lieber", "gruss": "Dein Ich von heute"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Wofür bist du in deinem Leben am dankbarsten?"),
            q("Was hat dich stärker gemacht, als du je gedacht hättest?"),
            q("Was würdest du unseren Eltern gern noch sagen?"),
            q("Was bedeutet für dich Zuhause?"),
        ]}),
        von_vorne("Was ich meinem jüngeren Ich heute sagen würde:"),
    ],
    "schluss": {
        "frage": "Welche Geschichte aus unserer Kindheit soll in unserer Familie immer weitererzählt werden?",
    },
    "rueckseite": {
        "text": [
            "Gleiche Wurzeln, gleiches Zuhause,",
            "unzählige gemeinsame Abenteuer –",
            "und doch geht jeder seinen eigenen Weg.",
            "Dieses Buch erzählt deinen,",
            "in deiner Handschrift.",
        ],
    },
}
