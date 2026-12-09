"""Inhalte: Ausgabe für Papa."""
from .gemeinsam import fragen, q, von_vorne

AUSGABE = {
    "key": "papa",
    "name": "Papa",
    "ordner": "Papa",
    "fuer": "Für meinen Papa",
    "ausgabe_label": "Die Ausgabe für Papa",
    "seed": 41,
    "einleitung": {
        "text": [
            "Lieber Papa, du warst immer da – zum Trösten, zum Reparieren, zum Mutmachen und manchmal einfach zum "
            "Zuhören. Aber hast du mir eigentlich je erzählt, wer du warst, bevor ich kam? Wovon du geträumt hast, "
            "was dich geprägt hat, worauf du stolz bist?",
            "Dieses Buch ist ganz für dich und deine Geschichte. Es gibt keine falschen Antworten. Lass dir Zeit und "
            "schreib, wie es dir in den Sinn kommt – ein paar Stichworte sind genauso wertvoll wie eine ganze Seite.",
            "Eines Tages werde ich diese Seiten lesen und deine Stimme darin hören. Danke, Papa.",
        ],
    },
    "steckbrief": {
        "titel": "Das bin ich",
        "fotos": ["Ich als Junge", "Ich heute"],
        "felder": [
            "Mein vollständiger Name", "Geboren am", "Geboren in", "Mein Sternzeichen",
            "Mein Spitzname", "Aufgewachsen in", "Meine Eltern hießen", "Meine Geschwister",
            "Mein Beruf", "Drei Worte, die mich beschreiben",
        ],
    },
    "kapitel": [
        {
            "titel": "Der Junge von damals", "motiv": "boot",
            "sub": "Kindheit, Familie und große Träume",
            "zeile": "Jeder Vater war einmal ein kleiner Junge mit großen Plänen.",
            "seiten": [
                fragen(
                    q("Was waren deine größten Träume als Kind?",
                      "Was wolltest du werden, erleben, erfinden – und was ist aus diesen Träumen geworden?"),
                    q("Wie war das Zuhause, in dem du aufgewachsen bist?"),
                ),
                fragen(
                    q("Was hast du von deinem Vater gelernt – und was von deiner Mutter?"),
                    q("Wer war dein großes Vorbild, als du klein warst?"),
                    q("Was war dein liebstes Spielzeug – und wo ist es heute?"),
                ),
                fragen(
                    q("Welcher Streich aus deiner Kindheit bringt dich heute noch zum Lachen?"),
                    q("Wie war deine Schulzeit?"),
                    q("Wo hast du die Sommerferien deiner Kindheit verbracht?"),
                ),
                ("dies_oder_das", {
                    "label": "Dies oder das", "titel": "Als Kind war ich eher …",
                    "paare": [("Abenteurer", "Tüftler"), ("Fußballplatz", "Bastelkeller"), ("Laut", "Leise"),
                              ("Brav", "Frech"), ("Klassenclown", "Musterschüler"), ("Comics", "Abenteuerbücher"),
                              ("Fahrrad", "Rollschuhe"), ("Baumhaus", "Kissenburg"),
                              ("Sommer am See", "Winter im Schnee"), ("Ein bester Freund", "Eine ganze Bande")],
                }),
            ],
        },
        {
            "titel": "Jung und frei", "motiv": "berg",
            "sub": "Jugend, Freundschaft und die ersten eigenen Wege",
            "zeile": "Die Zeit, in der jeder Weg ein Abenteuer war.",
            "seiten": [
                fragen(
                    q("Wie hast du deine Jugend erlebt?",
                      "Wer waren deine Freunde, wo habt ihr euch getroffen, was hat euch bewegt?"),
                    q("Welche Musik lief damals bei dir rauf und runter?"),
                ),
                fragen(
                    q("Was war dein erstes Auto oder Motorrad – und welche Geschichte gehört dazu?"),
                    q("Wie hast du dein erstes eigenes Geld verdient?"),
                    q("Was war das Verrückteste, das du als junger Mann gemacht hast?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine ersten Male", "motiv": "papierflieger",
                    "eintraege": ["Mein erstes Konzert", "Meine erste große Reise", "Mein erster richtiger Job",
                                  "Meine erste eigene Wohnung", "Der Tag, an dem ich den Führerschein bekam"],
                }),
                fragen(
                    q("Welche Entscheidung in dieser Zeit hat dein Leben in eine neue Richtung gelenkt?"),
                    q("Gab es einen Menschen, der an dich geglaubt hat, als du es selbst noch nicht getan hast?"),
                ),
            ],
        },
        {
            "titel": "Wie alles mit Mama begann", "motiv": "ringe",
            "sub": "Kennenlernen, Liebe und ein gemeinsames Leben",
            "zeile": "Und plötzlich war da jemand, mit dem alles anders war.",
            "seiten": [
                fragen(
                    q("Wie hast du Mama kennengelernt?",
                      "Wo war das, wer hat wen zuerst angesprochen – und was hast du gedacht?"),
                    q("Wie sah euer erstes Date aus?"),
                ),
                fragen(
                    q("Wann wusstest du, dass Mama die Richtige ist?"),
                    q("Was hat dich an ihr damals am meisten beeindruckt?"),
                    q("Was war euer erstes großes gemeinsames Abenteuer?"),
                ),
                ("wer_von_uns", {
                    "label": "Ehrlich gesagt", "titel": "Mama & ich",
                    "unterzeile": "Kreuze an – und lass Mama ruhig widersprechen.",
                    "spalten": ["ich", "Mama"],
                    "fragen": ["hat sich zuerst verliebt", "hat das erste Date vorgeschlagen", "ist romantischer",
                               "kocht besser", "findet ohne Navi den Weg", "verzeiht schneller",
                               "plant den Urlaub", "lacht lauter", "bleibt abends länger wach",
                               "hat meistens das letzte Wort"],
                }),
                ("moment", {
                    "label": "Erinnerungsseite", "titel": "Ein Moment, den ich niemals vergessen werde",
                    "motiv": "herz",
                }),
            ],
        },
        {
            "titel": "Vater werden", "motiv": "kinderwagen",
            "sub": "Das größte Abenteuer deines Lebens",
            "zeile": "Ein kleiner Mensch – und auf einmal war alles anders.",
            "seiten": [
                fragen(
                    q("Wie hast du dich gefühlt, als du Vater wurdest?",
                      "Wo warst du, als du es erfahren hast – und was ging dir durch den Kopf, als du mich zum ersten Mal gesehen hast?"),
                    q("Wie habt ihr meinen Namen ausgesucht?"),
                ),
                fragen(
                    q("Wie war ich als Baby – und wie warst du als frischgebackener Vater?"),
                    q("Was hast du in den ersten Wochen mit mir gelernt, das in keinem Ratgeber stand?"),
                    q("Was haben wir beide am liebsten zusammen gemacht, als ich klein war?"),
                ),
                ("eintraege", {
                    "label": "Erinnerungsseite", "titel": "Meine schönsten Erinnerungen mit dir", "motiv": "kamera",
                    "eintraege": ["Ein Ausflug, an den ich gern zurückdenke", "Ein Geburtstag, den ich nie vergesse",
                                  "Ein Moment, in dem ich so stolz auf dich war",
                                  "Etwas, das wir gemeinsam geschafft haben",
                                  "Ein Tag, an dem wir Tränen gelacht haben"],
                }),
                fragen(
                    q("Was war für dich das Schwerste am Vatersein?"),
                    q("Wann hast du dir Sorgen um mich gemacht – und wie bist du damit umgegangen?"),
                    q("Was hast du von deinen Kindern gelernt?"),
                ),
            ],
        },
        {
            "titel": "Worauf ich stolz bin", "motiv": "leuchtturm",
            "sub": "Arbeit, Leidenschaft und Lebenswege",
            "zeile": "Was man mit Herz tut, bleibt.",
            "seiten": [
                fragen(
                    q("Worauf bist du besonders stolz?",
                      "Im Beruf, in der Familie, im Leben – Großes und Kleines zählt gleichermaßen."),
                    q("Wie bist du zu deinem Beruf gekommen?"),
                ),
                fragen(
                    q("Welche Herausforderung hat dich am meisten wachsen lassen?"),
                    q("Welche Leidenschaft oder welches Hobby begleitet dich seit Jahren?"),
                    q("Was kannst du richtig gut, ohne dass es viele wissen?"),
                ),
                ("zeitleiste", {
                    "label": "Erinnerungsseite", "titel": "Meine Lebenslinie",
                    "unterzeile": "Die Stationen, die mich zu dem gemacht haben, der ich bin",
                    "stationen": ["Der Ort, an dem alles begann", "Mein erster richtiger Job",
                                  "Der Tag, an dem ich Mama traf", "Der Tag, an dem ich Vater wurde",
                                  "Ein Ziel, das ich erreicht habe"],
                }),
                ("nummern", {
                    "label": "Erinnerungsseite", "titel": "Drei Dinge, die mich glücklich machen",
                    "punkte": ["", "", ""],
                }),
            ],
        },
        {
            "titel": "Was ich dir mitgeben möchte", "motiv": "kompass",
            "sub": "Werte, Ratschläge und Lebensweisheiten",
            "zeile": "Ein Kompass für deinen Weg – von mir für dich.",
            "seiten": [
                fragen(
                    q("Was möchtest du deinen Kindern für ihr Leben mitgeben?"),
                    q("Welcher Rat hat dir selbst am meisten geholfen?"),
                    q("Was sollte ich über Arbeit, Geld und Glück wissen?"),
                ),
                ("satzanfaenge", {
                    "label": "Ganz persönlich", "titel": "Das solltest du unbedingt über mich wissen",
                    "saetze": ["Kaum jemand weiß, dass ich …", "Mich bringt sofort zum Lachen, wenn …",
                               "Ich träume noch immer davon, …", "Ich bin heimlich stolz darauf, dass …",
                               "Wenn ich an dich denke, …"],
                }),
                ("checkliste", {
                    "label": "Unsere Wunschliste", "titel": "Was wir noch zusammen erleben sollten",
                    "motiv": "zelt",
                    "vorschlaege": ["Eine Reise, nur wir zwei", "Ein Konzert unserer Lieblingsband",
                                    "Ein Sonnenaufgang auf einem Berg", "Etwas mit den eigenen Händen bauen",
                                    "Ein Abend mit alten Fotos und Geschichten"],
                    "leer": 8,
                }),
                ("karten", {
                    "label": "Lebensweisheiten", "titel": "Was ich im Leben gelernt habe",
                    "karten": ["Über Arbeit", "Über die Liebe", "Über Fehler", "Über Freundschaft"],
                }),
            ],
        },
    ],
    "album": [
        ("foto1", {"label": "Erinnerungsalbum", "titel": "Mein Lieblingsfoto von uns"}),
        ("foto2", {"label": "Erinnerungsalbum", "titel": "Damals & heute",
                   "titel_fotos": ["Ich als junger Mann", "Wir heute"]}),
        ("foto4", {"label": "Erinnerungsalbum", "titel": "Meine Lieblingsmenschen"}),
    ],
    "briefe": [
        ("brief", {"label": "Ein Brief an mein Kind", "titel": "Was ich dir schon immer sagen wollte",
                   "anrede": "Liebe/r", "gruss": "Dein Papa"}),
        ("brief", {"label": "Ein Brief", "titel": "Ein Brief an mein zukünftiges Ich",
                   "unterzeile": "Zu öffnen in zehn Jahren", "motiv": "mond",
                   "anrede": "Lieber", "gruss": "Dein Ich von heute"}),
    ],
    "nachdenken": [
        ("nachdenken", {"label": "Besondere Fragen", "titel": "Fragen für stille Momente", "fragen": [
            q("Was bedeutet für dich ein gutes Leben?"),
            q("Wann warst du so richtig glücklich?"),
            q("Was gibt dir Mut, wenn das Leben schwer wird?"),
            q("Was hoffst du, dass ich eines Tages über dich erzähle?"),
        ]}),
        von_vorne("Was ich dem jungen Mann von damals heute raten würde:"),
    ],
    "schluss": {
        "frage": "Welche Geschichte aus deinem Leben soll ich eines Tages meinen eigenen Kindern erzählen?",
    },
    "rueckseite": {
        "text": [
            "Was waren deine größten Träume?",
            "Wie hast du dich gefühlt, als du Vater wurdest?",
            "Worauf bist du stolz?",
            "In diesem Buch erzählst du deine Geschichte –",
            "für alle, die nach dir kommen.",
        ],
    },
}
