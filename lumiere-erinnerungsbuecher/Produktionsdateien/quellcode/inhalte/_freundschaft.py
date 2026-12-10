"""Gemeinsame Vorlage: Geschenkausgabe für die beste Freundin bzw. den besten Freund."""
from .gemeinsam import TYPISCH, fragen, q, von_vorne


def ausgabe(key, name, datei, fuer, label, seed, anrede_einleitung, anrede_brief):
    return {
        "key": key,
        "name": name,
        "datei": datei,
        "ordner": datei,
        "fuer": fuer,
        "ausgabe_label": label,
        "seed": seed,
        "einleitung": {
            "text": [
                f"{anrede_einleitung}, wir haben schon so viel miteinander geteilt: lange Gespräche, laute Lacher, "
                "ein paar Tränen und ganz sicher einige Geheimnisse. Und trotzdem gibt es so vieles, das ich noch nie "
                "von dir gehört habe – wie du als Kind warst, was dich geprägt hat und wovon du heute träumst.",
                "Dieses Buch ist für deine Geschichte: für dein Leben, bevor wir uns kannten, und für alles, was wir "
                "seitdem zusammen erlebt haben. Schreib ehrlich, schreib mit Humor, schreib so, wie nur du es kannst.",
                "Ich freue mich darauf, dich auf diesen Seiten noch einmal ganz neu kennenzulernen.",
            ],
        },
        "steckbrief": {
            "titel": "Das bin ich",
            "fotos": ["Ich als Kind", "Ich heute"],
            "felder": [
                "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Sternzeichen", "Aufgewachsen in",
                "Mein Spitzname", "Mein Beruf", "Meine große Leidenschaft", "Mein Lieblingsort",
                "Drei Worte, die mich beschreiben",
            ],
        },
        "kapitel": [
            {
                "titel": "Wo du herkommst", "motiv": "haus",
                "sub": "Kindheit, Familie und erste Erinnerungen",
                "zeile": "Jede große Geschichte beginnt ganz klein.",
                "seiten": [
                    fragen(
                        q("Wo bist du aufgewachsen – und welche Bilder kommen dir dazu sofort in den Sinn?"),
                        q("Wie würdest du dich als Kind beschreiben?",
                          "Was hast du am liebsten gemacht, wovor hattest du Angst, worüber konntest du lachen?"),
                    ),
                    fragen(
                        q("Wer war in deiner Kindheit besonders wichtig für dich?"),
                        q("Wer war deine erste beste Freundin oder dein erster bester Freund?"),
                        q("Was wolltest du als Kind einmal werden?"),
                    ),
                    ("eintraege", {
                        "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "papierflieger",
                        "eintraege": ["Mein erstes Konzert", "Meine erste große Reise", "Mein erster Job",
                                      "Meine erste eigene Wohnung", "Mein erster Liebeskummer"],
                    }),
                    ("dies_oder_das", {
                        "label": "Dies oder das", "titel": "Typisch ich",
                        "paare": TYPISCH,
                    }),
                ],
            },
            {
                "titel": "Jung und frei", "motiv": "fahrrad",
                "sub": "Jugend, Träume und erste Freiheiten",
                "zeile": "Plötzlich waren die Fahrräder größer – und die Pläne auch.",
                "seiten": [
                    fragen(
                        q("Wie hast du deine Jugend erlebt?",
                          "Mit wem warst du unterwegs, wo habt ihr euch getroffen, was war euch wichtig?"),
                        q("Wovon hast du damals geträumt?"),
                    ),
                    fragen(
                        q("Welche Musik, welche Filme und welche Idole haben dich geprägt?"),
                        q("Was hast du gemacht, wovon deine Eltern bis heute nichts wissen?"),
                        q("Wer war deine erste große Liebe?"),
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
                "titel": "Wie wir uns fanden", "motiv": "zwillinge",
                "sub": "Der Anfang unserer Freundschaft",
                "zeile": "Freunde sind die Familie, die man sich aussucht.",
                "seiten": [
                    fragen(
                        q("Wie hast du unser Kennenlernen erlebt?",
                          "Wo war das, wer war dabei – und was hast du im ersten Moment über mich gedacht?"),
                        q("Wann wurde für dich aus einer Begegnung eine echte Freundschaft?"),
                    ),
                    ("moment", {
                        "label": "Erinnerungsseite", "titel": "Der Moment, in dem unsere Freundschaft begann",
                        "motiv": "doppelstern",
                    }),
                    fragen(
                        q("Welches gemeinsame Erlebnis hat uns zusammengeschweißt?"),
                        q("Worüber haben wir am Anfang stundenlang geredet?"),
                        q("Was haben andere damals über uns zwei gesagt?"),
                    ),
                    ("eintraege", {
                        "label": "Erinnerungsseite", "titel": "Unsere ersten Male", "motiv": "ballon",
                        "eintraege": ["Unser erstes langes Gespräch", "Unsere erste gemeinsame Reise",
                                      "Unsere erste durchgemachte Nacht",
                                      "Unser erster Streit – und wie wir uns versöhnt haben",
                                      "Das erste Mal, dass du mich gerettet hast"],
                    }),
                ],
            },
            {
                "titel": "Wir zwei", "motiv": "doppelstern",
                "sub": "Was unsere Freundschaft ausmacht",
                "zeile": "Echte Freundschaft braucht keine Worte – aber sie verdient welche.",
                "seiten": [
                    ("wer_von_uns", {
                        "label": "Ganz ehrlich", "titel": "Wer von uns …?",
                        "unterzeile": "Kreuze an – Diskussionen ausdrücklich erwünscht.",
                        "fragen": ["kommt öfter zu spät", "hat die verrückteren Ideen", "hört besser zu",
                                   "hat öfter recht", "lacht lauter", "weint bei Filmen",
                                   "meldet sich nach einem Streit zuerst", "ist mutiger",
                                   "hat den besseren Musikgeschmack", "kann besser trösten", "plant die Ausflüge"],
                    }),
                    fragen(
                        q("Was schätzt du an unserer Freundschaft am meisten?"),
                        q("Wann war ich für dich da, als du mich am meisten gebraucht hast?"),
                        q("Was weißt nur du über mich?"),
                    ),
                    ("eintraege", {
                        "label": "Erinnerungsseite", "titel": "Meine schönsten Erinnerungen an uns", "motiv": "kamera",
                        "eintraege": ["Ein Abenteuer, das nur wir beide kennen", "Ein Abend, an den ich gern zurückdenke",
                                      "Ein Moment, in dem du für mich da warst", "Ein Tag, an dem wir Tränen gelacht haben",
                                      "Ein Satz von dir, den ich nie vergesse"],
                    }),
                    ("glas", {
                        "label": "Erinnerungsseite", "titel": "Mein Glas voller Glücksmomente",
                        "unterzeile": "Kleine Augenblicke mit dir, die mich glücklich machen",
                    }),
                ],
            },
            {
                "titel": "Herzenssachen", "motiv": "herz",
                "sub": "Liebe, Familie und Menschen, die bleiben",
                "zeile": "Am Ende zählt, wen man an seiner Seite hat.",
                "seiten": [
                    fragen(
                        q("Wer sind die wichtigsten Menschen in deinem Leben – und warum?"),
                        q("Was hast du über die Liebe gelernt?"),
                    ),
                    fragen(
                        q("Was macht für dich echte Freundschaft aus?"),
                        q("Wann hat dir jemand geholfen, ohne dass du fragen musstest?"),
                        q("Wie zeigst du Menschen, dass sie dir wichtig sind?"),
                    ),
                    ("sternbild_menschen", {
                        "label": "Erinnerungsseite", "titel": "Die Sterne meines Lebens",
                    }),
                    ("satzanfaenge", {
                        "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                        "saetze": ["Kaum jemand weiß, dass ich …", "Insgeheim beneide ich dich um …",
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
                        q("Was wünschst du dir für unsere Freundschaft?"),
                    ),
                    ("checkliste", {
                        "label": "Unsere Wunschliste", "titel": "Das machen wir noch zusammen",
                        "vorschlaege": ["Eine Reise, nur wir zwei", "Ein Abend mit unseren alten Fotos",
                                        "Ein Konzert wie früher", "Gemeinsam etwas Verrücktes wagen",
                                        "Die Orte unserer ersten Jahre besuchen"],
                        "leer": 7,
                    }),
                    ("karten", {
                        "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                        "karten": ["Über Freundschaft", "Über Mut", "Über die Liebe", "Über das Glück"],
                    }),
                    ("skala", {
                        "label": "Ganz ehrlich", "titel": "Wie ich die Welt sehe", "motiv": "kompass",
                        "paare": [("Kopf", "Bauch"), ("Planen", "Einfach machen"), ("Sicherheit", "Abenteuer"),
                                  ("Allein", "Mit anderen"), ("Reden", "Schweigen"), ("Ernst", "Albern"),
                                  ("Geduldig", "Ungeduldig"), ("Großstadt", "Weite Natur"), ("Gestern", "Morgen")],
                    }),
                ],
            },
        ],
        "album": [
            ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto von uns"}),
            ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                       "titel_fotos": ["Wir am Anfang", "Wir heute"]}),
            ("foto4", {"label": "Erinnerungsalbum", "titel": "Unsere Abenteuer"}),
        ],
        "briefe": [
            ("brief", {"label": "Ein Brief an dich", "titel": "Was ich dir schon immer sagen wollte",
                       "anrede": anrede_brief, "gruss": "Von Herzen"}),
            ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                       "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                       "anrede": "Liebes", "gruss": "Dein Ich von heute"}),
        ],
        "nachdenken": [
            ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
                q("Wofür bist du in deinem Leben am dankbarsten?"),
                q("Was hat dich stärker gemacht, als du je gedacht hättest?"),
                q("Was bedeutet Freundschaft für dich?"),
                q("Was bedeutet für dich Zuhause?"),
            ]}),
            von_vorne("Was ich meinem jüngeren Ich heute sagen würde:"),
        ],
        "schluss": {
            "frage": "Welche Geschichte über uns soll man sich noch in vielen Jahren erzählen?",
        },
        "rueckseite": {
            "text": [
                "Ein Lachen, das ansteckt,",
                "Gespräche bis tief in die Nacht,",
                "jemand, der bleibt, wenn es schwer wird.",
                "Dieses Buch erzählt deine Geschichte,",
                "in deiner Handschrift.",
            ],
        },
    }
