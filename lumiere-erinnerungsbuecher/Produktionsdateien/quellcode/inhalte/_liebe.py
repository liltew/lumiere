"""Gemeinsame Vorlage: Geschenkausgabe für den Partner bzw. die Partnerin."""
from .gemeinsam import LIEBLINGSDINGE, SATZANFAENGE, TYPISCH, fragen, q, von_vorne


def ausgabe(key, name, fuer, label, seed, anrede_einleitung, anrede_brief):
    return {
        "key": key,
        "name": name,
        "ordner": name,
        "fuer": fuer,
        "ausgabe_label": label,
        "seed": seed,
        "einleitung": {
            "text": [
                f"{anrede_einleitung}, ich kenne dein Lachen, deine Lieblingslieder und die Art, wie du morgens in "
                "den Tag startest. Und trotzdem gibt es so vieles, das ich noch nie von dir gehört habe – wie du als "
                "Kind warst, wovon du geträumt hast, bevor es uns gab, und wie du unsere Geschichte erlebt hast.",
                "Dieses Buch ist für deine Geschichte: für dein Leben vor uns und für alles, was wir seitdem zusammen "
                "erlebt haben. Schreib ehrlich, schreib mit Humor, schreib so, wie nur du es kannst.",
                "Ich freue mich darauf, dich auf diesen Seiten noch einmal ganz neu kennenzulernen – und mich "
                "noch einmal neu in dich zu verlieben.",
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
                        q("Was wolltest du als Kind einmal werden?"),
                        q("Welche Familientradition möchtest du unbedingt weitergeben?"),
                    ),
                    ("eintraege", {
                        "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "papierflieger",
                        "eintraege": ["Mein erstes Konzert", "Meine erste große Reise", "Mein erster Job",
                                      "Meine erste eigene Wohnung", "Mein erster Liebeskummer"],
                    }),
                    ("raster", {
                        "label": "Erinnerungsseite", "titel": "Meine Lieblingsdinge", "motiv": "geschenk",
                        "felder": LIEBLINGSDINGE, "hoehe": 27,
                    }),
                ],
            },
            {
                "titel": "Wer du bist", "motiv": "kompass",
                "sub": "Träume, Leidenschaften und Eigenheiten",
                "zeile": "Jeder Mensch ist ein eigener Sternenhimmel.",
                "seiten": [
                    fragen(
                        q("Was macht dich so richtig glücklich?"),
                        q("Wovon träumst du, wenn niemand zuhört?"),
                    ),
                    fragen(
                        q("Worauf bist du in deinem Leben besonders stolz?"),
                        q("Was bringt dich zuverlässig zum Lachen?"),
                        q("Welche Leidenschaft lässt dich alles andere vergessen?"),
                    ),
                    ("dies_oder_das", {
                        "label": "Dies oder das", "titel": "Typisch ich",
                        "paare": TYPISCH,
                    }),
                    ("satzanfaenge", {
                        "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                        "saetze": SATZANFAENGE,
                    }),
                ],
            },
            {
                "titel": "Wie wir uns fanden", "motiv": "herz",
                "sub": "Kennenlernen, erste Blicke, erstes Date",
                "zeile": "Manche Begegnungen verändern alles.",
                "seiten": [
                    fragen(
                        q("Wie hast du unser Kennenlernen erlebt?",
                          "Wo war das, was hast du gedacht – und was hast du dich nicht zu sagen getraut?"),
                        q("Was ist dir als Erstes an mir aufgefallen?"),
                    ),
                    ("moment", {
                        "label": "Erinnerungsseite", "titel": "Unser erstes Date", "motiv": "herz",
                        "felder": ["Wann", "Wo", "Was wir unternommen haben"],
                        "h": "Erzähl, so genau du kannst – wie nervös warst du, was wurde gesagt, wie ging der Abend zu Ende?",
                    }),
                    fragen(
                        q("Wann wusstest du, dass du dich in mich verliebt hast?"),
                        q("Was hast du deinen Freunden damals über mich erzählt?"),
                        q("Welcher Moment aus unserer Anfangszeit ist dir bis heute im Kopf geblieben?"),
                    ),
                    ("zeitleiste", {
                        "label": "Erinnerungsseite", "titel": "Unsere Meilensteine", "jahr_label": "Datum",
                        "unterzeile": "Die großen Tage unserer gemeinsamen Geschichte",
                        "stationen": ["Der Tag, an dem wir uns kennenlernten", "Der Tag, an dem wir ein Paar wurden",
                                      "Unsere erste gemeinsame Reise", "Unser erstes gemeinsames Zuhause",
                                      "Ein Tag, der alles verändert hat"],
                    }),
                ],
            },
            {
                "titel": "Wir zwei", "motiv": "doppelstern",
                "sub": "Unser Alltag, unsere Rituale, unser Wir",
                "zeile": "Zwei Sterne, ein Himmel.",
                "seiten": [
                    fragen(
                        q("Was liebst du an unserem gemeinsamen Alltag?"),
                        q("Welche kleinen Rituale gehören nur uns?"),
                        q("Was schätzt du an mir, auch wenn du es selten sagst?"),
                    ),
                    ("wer_von_uns", {
                        "label": "Ganz ehrlich", "titel": "Wer von uns …?",
                        "unterzeile": "Kreuze an – Diskussionen ausdrücklich erwünscht.",
                        "fragen": ["kocht besser", "braucht morgens länger", "entschuldigt sich zuerst",
                                   "ist romantischer", "ist ordentlicher", "verliert öfter den Schlüssel",
                                   "hat die besseren Ideen", "schläft beim Film zuerst ein", "ist mutiger",
                                   "hat den besseren Musikgeschmack", "hat zuerst „Ich liebe dich“ gesagt"],
                    }),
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
                "titel": "Was uns stark macht", "motiv": "leuchtturm",
                "sub": "Vertrauen, Mut und Menschen, die uns tragen",
                "zeile": "Gemeinsam findet man auch im Sturm den Weg.",
                "seiten": [
                    fragen(
                        q("Was hast du in unserer Beziehung über dich selbst gelernt?"),
                        q("Welche schwierige Zeit haben wir gemeinsam gemeistert?",
                          "Und was hat dir dabei am meisten geholfen?"),
                    ),
                    fragen(
                        q("Wann warst du so richtig stolz auf mich?"),
                        q("Was bedeutet Vertrauen für dich?"),
                        q("Wie zeigst du am liebsten, dass du jemanden liebst?"),
                    ),
                    ("sternbild_menschen", {
                        "label": "Erinnerungsseite", "titel": "Die Sterne meines Lebens",
                    }),
                    ("karten", {
                        "label": "Lebensweisheiten", "titel": "Was ich über die Liebe gelernt habe",
                        "karten": ["Über Vertrauen", "Über Streit", "Über Nähe", "Über das Glück"],
                    }),
                ],
            },
            {
                "titel": "Unsere Zukunft", "motiv": "berg",
                "sub": "Träume, Pläne und Wünsche",
                "zeile": "Das Schönste liegt vielleicht noch vor uns.",
                "seiten": [
                    fragen(
                        q("Wie stellst du dir unser Leben in zwanzig Jahren vor?"),
                        q("Welchen Traum möchtest du dir unbedingt noch erfüllen?"),
                        q("Was wünschst du dir für uns?"),
                    ),
                    ("checkliste", {
                        "label": "Unsere Wunschliste", "titel": "Das machen wir noch zusammen",
                        "vorschlaege": ["Eine Reise ans andere Ende der Welt", "Ein Sonnenaufgang an unserem Lieblingsort",
                                        "Gemeinsam etwas ganz Neues lernen", "Unseren Kennenlerntag jedes Jahr feiern",
                                        "Eine Nacht unter freiem Himmel"],
                        "leer": 7,
                    }),
                    ("orte", {
                        "label": "Erinnerungsseite", "titel": "Orte für uns",
                        "orte": ["Wo ich mich mit dir zu Hause fühle", "Wo wir am glücklichsten waren",
                                 "Ein Ort, den ich dir noch zeigen möchte", "Wohin wir unbedingt zusammen reisen"],
                    }),
                    ("skala", {
                        "label": "Ganz ehrlich", "titel": "Wie ich die Welt sehe", "motiv": "kompass",
                        "paare": [("Kopf", "Bauch"), ("Planen", "Einfach machen"), ("Sicherheit", "Abenteuer"),
                                  ("Zu Hause", "Unterwegs"), ("Reden", "Schweigen"), ("Ernst", "Albern"),
                                  ("Geduldig", "Ungeduldig"), ("Großstadt", "Weite Natur"), ("Gestern", "Morgen")],
                    }),
                ],
            },
        ],
        "album": [
            ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto von uns"}),
            ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                       "titel_fotos": ["Ich als Kind", "Ich heute"]}),
            ("foto4", {"label": "Erinnerungsalbum", "titel": "Unsere schönsten Momente"}),
        ],
        "briefe": [
            ("brief", {"label": "Ein Brief an dich", "titel": "Was ich dir schon immer sagen wollte",
                       "anrede": anrede_brief, "gruss": "In Liebe"}),
            ("brief", {"label": "Ein Brief an uns", "titel": "Ein Brief an unser zukünftiges Wir",
                       "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                       "anrede": "Liebes", "gruss": "In Liebe"}),
        ],
        "nachdenken": [
            ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
                q("Wofür bist du in deinem Leben am dankbarsten?"),
                q("Was hat dich stärker gemacht, als du je gedacht hättest?"),
                q("Was bedeutet Liebe für dich?"),
                q("Was bedeutet für dich Zuhause?"),
            ]}),
            von_vorne("Was ich meinem jüngeren Ich heute sagen würde:"),
        ],
        "schluss": {
            "frage": "Welche Geschichte über uns soll man sich noch in vielen Jahren erzählen?",
        },
        "rueckseite": {
            "text": [
                "Ein erster Blick, ein erstes Lachen,",
                "unzählige kleine Momente –",
                "und plötzlich wurde aus Ich ein Wir.",
                "Dieses Buch erzählt deine Geschichte,",
                "in deiner Handschrift.",
            ],
        },
    }
