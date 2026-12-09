"""Inhalte: Ausgabe für Opa."""
from .gemeinsam import fragen, q, von_vorne

AUSGABE = {
    "key": "opa",
    "name": "Opa",
    "ordner": "Opa",
    "fuer": "Für meinen Opa",
    "ausgabe_label": "Die Ausgabe für Opa",
    "seed": 23,
    "einleitung": {
        "text": [
            "Lieber Opa, du hast so viel erlebt, aufgebaut, repariert und weitergegeben. Viele deiner Geschichten "
            "kennen wir schon vom Familientisch – und doch gibt es so vieles, das wir noch nie von dir gehört haben.",
            "Dieses Buch ist dein Platz dafür: für die Abenteuer deiner Jugend, für die Liebe deines Lebens, für Arbeit, "
            "Stolz und Sorgen und für all das, was du unterwegs gelernt hast. Schreib in deinem Tempo und in deinen "
            "Worten – und lass auch die kleinen Dinge nicht aus.",
            "Was du hier festhältst, wird unsere Familie noch lange begleiten. Danke, dass du es mit uns teilst.",
        ],
    },
    "steckbrief": {
        "titel": "Das bin ich",
        "fotos": ["Ich als Junge", "Ich heute"],
        "felder": [
            "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Spitzname",
            "Aufgewachsen in", "Meine Eltern hießen", "Meine Geschwister", "Gelernt habe ich",
            "Gearbeitet habe ich als", "Drei Worte, die mich beschreiben",
        ],
    },
    "kapitel": [
        {
            "titel": "Meine Kinderjahre", "motiv": "haus",
            "sub": "Elternhaus, Freunde und die Welt von damals",
            "zeile": "Barfuß, mit aufgeschürften Knien und dem Kopf voller Pläne.",
            "seiten": [
                fragen(
                    q("Wie war deine Kindheit?",
                      "Wo bist du aufgewachsen – und welche drei Bilder kommen dir dazu sofort in den Sinn?"),
                    q("Wer waren deine Eltern, und womit haben sie ihr Geld verdient?"),
                ),
                fragen(
                    q("Was hast du von deinem Vater gelernt – und was von deiner Mutter?"),
                    q("Wer waren deine Freunde, und wo habt ihr euch herumgetrieben?"),
                    q("Welchen Unfug hast du als Junge angestellt, von dem bis heute kaum jemand weiß?"),
                ),
                fragen(
                    q("Wie war deine Schulzeit? Welches Fach mochtest du – und welches gar nicht?"),
                    q("Welche Aufgaben musstest du als Kind zu Hause übernehmen?"),
                    q("Was kam bei euch sonntags auf den Tisch?"),
                ),
                ("damals_heute", {
                    "label": "Erinnerungsseite", "titel": "Damals & heute",
                    "unterzeile": "So hat sich die Welt seit meiner Kindheit verändert",
                    "zeilen": ["Ein Liter Milch kostete", "Mein Schulweg", "Das erste Auto in der Straße",
                               "Nachrichten kamen aus", "Am Samstagabend", "Ein Spielzeug, das alle wollten",
                               "Mein Taschengeld", "Ein großer Wunsch"],
                }),
            ],
        },
        {
            "titel": "Jung und voller Pläne", "motiv": "fahrrad",
            "sub": "Jugend, Freundschaft, Ausbildung und erste Freiheit",
            "zeile": "Die Welt war groß – und du wolltest möglichst viel davon sehen.",
            "seiten": [
                fragen(
                    q("Was wolltest du als junger Mann einmal werden?",
                      "Und was ist aus diesem Traum geworden?"),
                    q("Wer war dein bester Freund, und was habt ihr zusammen erlebt?"),
                ),
                fragen(
                    q("Wie hast du deine Lehre, dein Studium oder deine ersten Arbeitsjahre erlebt?"),
                    q("Was war dein erstes eigenes Fahrzeug – und wohin hat es dich gebracht?"),
                    q("Womit hast du als junger Mann deine freie Zeit verbracht?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Der Soundtrack meines Lebens", "motiv": "note",
                    "eintraege": ["Das erste Lied, an das ich mich erinnere", "Der Hit meiner Jugend",
                                  "Das Lied, das mich an die Liebe erinnert", "Ein Lied, bei dem ich laut mitsinge",
                                  "Das Lied, das auf meinem Fest laufen soll"],
                }),
                fragen(
                    q("Was war das Verrückteste, das du in deiner Jugend gemacht hast?"),
                    q("Gab es einen Menschen, der dir in jungen Jahren den Weg gezeigt hat?"),
                    q("Was hast du dir von deinem ersten Lohn gekauft?"),
                ),
            ],
        },
        {
            "titel": "Die Liebe meines Lebens", "motiv": "ringe",
            "sub": "Wie du Oma begegnet bist",
            "zeile": "Manchmal genügt ein einziger Blick.",
            "seiten": [
                fragen(
                    q("Wie hast du Oma kennengelernt?",
                      "Wo war das – und was ist dir an ihr als Erstes aufgefallen?"),
                    q("Wie hast du sie zum ersten Mal ausgeführt?"),
                ),
                fragen(
                    q("Wann wusstest du, dass sie die Richtige ist?"),
                    q("Wie hast du um ihre Hand angehalten – und wie nervös warst du dabei?"),
                    q("Was hat ihre Familie damals von dir gehalten?"),
                ),
                fragen(
                    q("Wie war euer Hochzeitstag?",
                      "Wer war dabei, was gab es zu essen, und welcher Moment ist dir besonders geblieben?"),
                    q("Was hast du an Oma immer am meisten geliebt?"),
                    q("Was ist dein Rat für eine Liebe, die ein Leben lang hält?"),
                ),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Ein Moment, den ich niemals vergessen werde",
                    "motiv": "herz",
                }),
            ],
        },
        {
            "titel": "Vater werden", "motiv": "kinderwagen",
            "sub": "Kinder, Familie und ein Zuhause voller Leben",
            "zeile": "Und auf einmal warst du für jemanden die ganze Welt.",
            "seiten": [
                fragen(
                    q("Wie hast du dich gefühlt, als du zum ersten Mal Vater wurdest?",
                      "Wo warst du, als es so weit war – und was ging dir durch den Kopf?"),
                    q("Was hat sich in deinem Leben dadurch am meisten verändert?"),
                ),
                fragen(
                    q("Was hast du mit deinen Kindern am liebsten unternommen?"),
                    q("Wie habt ihr als Familie Urlaub gemacht?"),
                    q("Welche Eigenschaft deiner Kinder hat dich am meisten überrascht?"),
                ),
                fragen(
                    q("Was war für dich als Vater das Schwierigste?"),
                    q("Was hättest du gern öfter gesagt oder getan?"),
                    q("Worauf bist du bei deinen Kindern besonders stolz?"),
                ),
                ("stammbaum", {
                    "label": "Erinnerungsseite", "titel": "Unser Familien-Sternbild",
                    "unterzeile": "Jeder Stern ist ein Mensch unserer Familie – trag die Namen ein.",
                    "ebenen": [("Meine Eltern", 2), ("Wir beide", 2), ("Unsere Kinder", 4), ("Unsere Enkelkinder", 6)],
                }),
            ],
        },
        {
            "titel": "Arbeit & Leidenschaft", "motiv": "kompass",
            "sub": "Beruf, Hobbys und alles, wofür dein Herz schlägt",
            "zeile": "Was man mit Liebe tut, hinterlässt Spuren.",
            "seiten": [
                fragen(
                    q("Wie bist du zu deinem Beruf gekommen?",
                      "War es Zufall, Familientradition oder ein lang gehegter Wunsch?"),
                    q("Wie sah ein ganz normaler Arbeitstag für dich aus?"),
                ),
                fragen(
                    q("Auf welche Leistung in deinem Berufsleben bist du besonders stolz?"),
                    q("Was kannst du besonders gut – und wer hat es dir beigebracht?"),
                    q("Welches Hobby hat dich durch dein Leben begleitet?"),
                ),
                ("zeitleiste", {
                    "label": "Erinnerungsseite", "titel": "Meine Lebenslinie",
                    "unterzeile": "Die wichtigsten Stationen meines Lebens",
                    "stationen": ["Hier bin ich geboren", "Mein erster Arbeitstag", "Der Tag, an dem ich Oma traf",
                                  "Ein Wendepunkt", "Ein Tag, auf den ich stolz bin"],
                }),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
            ],
        },
        {
            "titel": "Opa sein", "motiv": "uhr",
            "sub": "Enkelkinder, Lebenserfahrung und das, was bleibt",
            "zeile": "Ein Opa hat für alles Zeit – und meistens eine Geschichte dazu.",
            "seiten": [
                fragen(
                    q("Wie hast du erfahren, dass du Opa wirst?"),
                    q("Was bedeutet es für dich, Opa zu sein?"),
                    q("Was machst du mit deinen Enkeln am allerliebsten?"),
                ),
                fragen(
                    q("Was möchtest du deinen Enkeln mit auf den Weg geben?"),
                    q("Welche Fähigkeit sollen sie unbedingt noch von dir lernen?"),
                    q("Welche Geschichte erzählst du am liebsten – und wie geht sie?"),
                ),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über Arbeit", "Über die Liebe", "Über Mut", "Über Familie"],
                }),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Ich kann richtig gut …",
                               "Mich bringt zum Lachen, wenn …", "Ich werde ungeduldig, wenn …",
                               "Heimlich bin ich stolz auf …"],
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Ich als junger Mann", "Ich heute – mit meinen Liebsten"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Meine Lieblingsmenschen"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief", "titel": "An meine Enkelkinder",
                   "unterzeile": "Was ich euch von Herzen wünsche",
                   "anrede": "Meine lieben", "gruss": "Euer Opa"}),
        ("brief", {"label": "Ein Brief", "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "In Liebe"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Welche Entscheidung hat dein Leben am meisten geprägt?"),
            q("Was hat dir Halt gegeben, wenn es schwierig wurde?"),
            q("Was siehst du heute gelassener als früher?"),
            q("Woran sollen sich deine Enkel erinnern, wenn sie an dich denken?"),
        ]}),
        von_vorne("Was ich dem jungen Mann von damals heute sagen würde:"),
    ],
    "schluss": {
        "frage": "Welche deiner Geschichten soll in unserer Familie immer weitererzählt werden?",
    },
    "rueckseite": {
        "text": [
            "Von den Abenteuern deiner Jugend",
            "bis zu den Geschichten für deine Enkel –",
            "ein ganzes Leben voller Erfahrungen,",
            "das niemals in Vergessenheit geraten soll.",
            "Dieses Buch bewahrt es in deiner Handschrift.",
        ],
    },
}
