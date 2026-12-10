"""Montage einer Ausgabe: Seitenfolge, Seitenzahlen, Inhaltsverzeichnis, PDF."""
from __future__ import annotations

import html as _html
from dataclasses import dataclass

import weasyprint
from weasyprint.css import ColorProfile

from . import seiten as S
from . import stil, umschlag
from .config import RUECKEN_MM, TRIM_H, TRIM_W

INNENSEITEN_SOLL = 44  # durch 4 teilbar (Bogenmontage / Bindung)

# Ausgabebedingung für PDF/X: eindeutiger Bezeichner statt Profilbeschreibung
# (FOGRA39 für die CMYK-Druckdateien, sRGB für die Peecho-Datei)
ColorProfile.name = property(lambda self: "FOGRA39" if len(self.components) == 4 else "sRGB IEC61966-2.1")


@dataclass
class Abschnitt:
    nr: str
    titel: str
    sub: str
    anker: str
    seite: int = 0


def seitenfolge(A: dict) -> tuple[list[S.Seite], list[Abschnitt]]:
    """Erzeugt die vollständige, nummerierte Seitenfolge einer Ausgabe."""
    pages: list[S.Seite] = []
    toc: list[Abschnitt] = []

    def add(typ, daten=None, **kw):
        pages.append(S.Seite(typ=typ, daten=daten or {}, **kw))
        return pages[-1]

    # 1–5 Vorspann
    add("titel", lesezeichen="Titel")
    add("widmung", A.get("widmung", {}), lesezeichen="Widmung")
    add("einleitung", A["einleitung"], lesezeichen=A["einleitung"].get("titel", "Bevor du beginnst"))
    add("inhalt", {}, lesezeichen="Inhalt")
    st = A["steckbrief"]
    add("steckbrief", st, anker="s-steckbrief", lesezeichen=st["titel"])
    toc.append(Abschnitt("*", st["titel"], st.get("toc", "Steckbrief"), "s-steckbrief"))

    # Kapitel
    for i, k in enumerate(A["kapitel"], 1):
        k = dict(k, nr=i)
        kopf = f"{S.ROEMISCH[i]} · {k.get('kopf', k['titel'])}"
        add("auftakt", {}, kapitel=k, anker=f"k{i}", lesezeichen=f"{S.ROEMISCH[i]} · {k['titel']}")
        toc.append(Abschnitt(S.ROEMISCH[i], k["titel"], k["sub"], f"k{i}"))
        for typ, daten in k["seiten"]:
            add(typ, daten, kapitel=k, kopf=kopf)

    # Album, Briefe, Nachdenken, Schluss
    teile = [
        ("album", "Bilder, die bleiben", A.get("album_sub", "Platz für Fotos und kleine Schätze")),
        ("briefe", "Briefe von Herzen", A.get("briefe_sub", "Worte, die bleiben sollen")),
        ("nachdenken", "Zum Nachdenken", A.get("nachdenken_sub", "Besondere Fragen für stille Momente")),
    ]
    for key, titel, sub in teile:
        first = True
        for typ, daten in A[key]:
            add(typ, daten, kopf=titel, anker=f"s-{key}" if first else None, lesezeichen=titel if first else None)
            if first:
                toc.append(Abschnitt("*", titel, sub, f"s-{key}"))
            first = False
    add("schluss", A["schluss"], kopf="Zum Schluss", anker="s-schluss", lesezeichen="Zum Schluss")
    toc.append(Abschnitt("*", "Zum Schluss", A.get("schluss_sub", "Diese Geschichte soll weitererzählt werden"), "s-schluss"))
    add("notizen", A["notizen"], kopf="Raum für mehr", lesezeichen="Raum für mehr")

    for n, p in enumerate(pages, 1):
        p.nr = n
        if p.anker:
            for a in toc:
                if a.anker == p.anker:
                    a.seite = n
    if len(pages) != INNENSEITEN_SOLL:
        raise ValueError(f"{A['name']}: {len(pages)} Innenseiten statt {INNENSEITEN_SOLL}")
    # Inhaltsverzeichnis befüllen
    for p in pages:
        if p.typ == "inhalt":
            p.daten = {"eintraege": [dict(nr=a.nr, titel=a.titel, sub=a.sub, seite=a.seite, anker=a.anker) for a in toc]}
    return pages, toc


def _doc(body: str, titel: str, A: dict | None, beschnitt: bool, extra_css: str = "",
         breite: float = TRIM_W, hoehe: float = TRIM_H) -> str:
    beschreibung = "Erinnerungsbuch zum Ausfüllen aus der Kollektion „Erzähl mir deine Geschichte.“ von Lumière & Co. Paris"
    if A:
        beschreibung += f" – {A['ausgabe_label']}"
    return f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<title>{_html.escape(titel)}</title>
<meta name="author" content="Lumière &amp; Co. Paris">
<meta name="description" content="{_html.escape(beschreibung)}">
<meta name="keywords" content="Erinnerungsbuch, Erzähl mir deine Geschichte, Lumière &amp; Co. Paris">
<style>{stil.css(beschnitt, breite, hoehe)}{extra_css}</style>
</head><body>{body}</body></html>"""


def peecho_html(A: dict) -> str:
    """Peecho-Buchdatei: eine PDF mit Einzelseiten Vorderdeckel, 44 Innenseiten, Rückdeckel
    (46 Seiten, gerade), A5 ohne Beschnitt und ohne Schnittmarken, RGB-Farben."""
    return bildschirmfarben(innenteil_html(A, S.Modus(links=False, druck=False), mit_umschlag=True))


def innenteil_html(A: dict, modus: S.Modus, mit_umschlag: bool = False) -> str:
    pages, _ = seitenfolge(A)
    body = "".join(S.render(p, A, modus) for p in pages)
    if mit_umschlag:
        body = umschlag.u1_seite(A) + body + umschlag.u4_seite(A)
    titel = f"Erzähl mir deine Geschichte. – {A['ausgabe_label']}"
    return _doc(body, titel, A, beschnitt=modus.druck)


def cover_html(A: dict) -> str:
    body = umschlag.u1_seite(A) + umschlag.u4_seite(A)
    return _doc(body, f"Erzähl mir deine Geschichte. – Umschlag – {A['ausgabe_label']}", A, beschnitt=True)


def spread_html(A: dict, ruecken: float = RUECKEN_MM) -> str:
    b = 2 * TRIM_W + ruecken
    return _doc(umschlag.spread_seite(A, ruecken), f"Softcover-Umschlag – {A['ausgabe_label']}", A,
                beschnitt=True, breite=b, hoehe=TRIM_H)


def schreibe_pdf(html_text: str, ziel, pdfx: bool = True, srgb: bool = False) -> weasyprint.Document:
    """pdfx: PDF/X-4. srgb: OutputIntent sRGB statt FOGRA39 (RGB-Druckdatei, z. B. für Peecho)."""
    doc = weasyprint.HTML(string=html_text, base_url=str(ziel)).render()
    opts = {"pdf_variant": "pdf/x-4"} if pdfx else {"pdf_version": "1.6"}
    if pdfx and srgb:
        opts["output_intent"] = "srgb"
    doc.write_pdf(ziel, **opts)
    return doc


# --------------------------------------------------------------------------
# Bildschirmfassung: CMYK-Werte über FOGRA39 nach sRGB (Softproof)
# --------------------------------------------------------------------------
_SRGB: dict[str, str] | None = None


def _srgb_tabelle() -> dict[str, str]:
    """device-cmyk(...)-String → sRGB-Hex, berechnet mit dem Druckprofil (mit Tiefenkompensierung)."""
    global _SRGB
    if _SRGB is None:
        from PIL import Image, ImageCms
        from .config import FARBEN, FARBPROFIL, cmyk
        tr = ImageCms.buildTransform(ImageCms.getOpenProfile(str(FARBPROFIL)), ImageCms.createProfile("sRGB"),
                                     "CMYK", "RGB", renderingIntent=ImageCms.Intent.RELATIVE_COLORIMETRIC,
                                     flags=ImageCms.Flags.BLACKPOINTCOMPENSATION)
        _SRGB = {}
        for name, wert in FARBEN.items():
            px = Image.new("CMYK", (1, 1), tuple(round(v * 255) for v in wert))
            _SRGB[cmyk(name)] = "#%02x%02x%02x" % ImageCms.applyTransform(px, tr).getpixel((0, 0))
    return _SRGB


def bildschirmfarben(html_text: str) -> str:
    """Ersetzt alle Druckfarben durch ihre sRGB-Entsprechung (für das Ansichts-PDF)."""
    import re
    tab = _srgb_tabelle()

    def ersetze(m):
        s = m.group(0)
        if s not in tab:
            raise ValueError(f"Unbekannte Druckfarbe {s}")
        return tab[s]
    html_text = re.sub(r"@color-profile device-cmyk \{[^}]*\}", "", html_text)
    return re.sub(r"device-cmyk\([^)]*\)", ersetze, html_text)
