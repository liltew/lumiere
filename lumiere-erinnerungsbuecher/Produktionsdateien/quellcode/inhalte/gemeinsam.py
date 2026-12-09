"""Gemeinsame Bausteine und Standardwerte für alle Ausgaben."""
import copy


def q(f, h=None, g=None):
    d = {"f": f}
    if h:
        d["h"] = h
    if g:
        d["g"] = g
    return d


def fragen(*qs):
    return ("fragen", {"fragen": list(qs)})


TIPPS = [
    "Beginne, wo du möchtest – jede Seite steht für sich.",
    "Klebe Fotos, Briefe oder kleine Erinnerungsstücke ein.",
    "Notiere Namen, Orte und Jahreszahlen – sie werden später unbezahlbar.",
]

SATZANFAENGE = [
    "Ich lache am meisten, wenn …",
    "Ich werde ungeduldig, wenn …",
    "Kaum jemand weiß, dass ich …",
    "Ich bin heimlich stolz auf …",
    "Mich macht glücklich, wenn …",
]

TYPISCH = [
    ("Frühaufsteher", "Nachteule"), ("Planen", "Spontan sein"), ("Ordnung", "Kreatives Chaos"),
    ("Sofa", "Abenteuer"), ("Stadt", "Natur"), ("Kaffee", "Tee"), ("Zuhören", "Erzählen"),
    ("Sparen", "Genießen"), ("Pünktlich", "Gelassen"), ("Ruhig", "Laut"),
]

LIEBLINGSDINGE = ["Lieblingsbuch", "Lieblingslied", "Lieblingsfilm", "Lieblingsessen",
                  "Lieblingsduft", "Lieblingsort", "Lieblingsjahreszeit", "Lieblingswort"]


def von_vorne(unten):
    return ("zwei_spalten", {"label": "Ein Gedankenspiel", "titel": "Wenn ich noch einmal\nvon vorne anfangen könnte",
                             "motiv": "uhr",
                             "spalten": ["Das würde ich genauso wieder tun", "Das würde ich anders machen"],
                             "unten": unten})


def standard(A: dict) -> dict:
    A = copy.deepcopy(A)
    A["einleitung"].setdefault("tipps", TIPPS)
    A["steckbrief"].setdefault("toc", "Steckbrief mit Fotos von damals und heute")
    A.setdefault("notizen", {
        "label": "Notizen", "titel": "Was noch erzählt werden will",
        "unterzeile": "Für Gedanken, Zeichnungen, Daten und alles, was in keine Frage gepasst hat.",
    })
    A["rueckseite"].setdefault("zeile", "44 Seiten mit Fragen, Erinnerungsseiten, Briefen und Platz für Fotos")
    return A
