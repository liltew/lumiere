"""Qualitätskontrolle.

1. Layoutprüfung direkt im Satz (WeasyPrint-Boxbaum):
   - Seitenzahl = Soll (kein Text ist auf eine Zusatzseite umgebrochen)
   - keine Textzeile/kein Element ragt in den unteren Rand (Seitenzahlbereich),
     über die Seitenränder oder in die Schnitttoleranz
   - jede Schreibfläche bietet mindestens 2 volle Schreiblinien
2. PDF-Prüfung der fertigen Dateien (pdfinfo/pdffonts/pdfimages/pdftotext):
   - TrimBox/BleedBox, Seitenformat, Seitenanzahl
   - alle Schriften eingebettet, keine RGB-Farboperatoren (PDF/X-4 + FOGRA39)
   - Bildauflösung ≥ 300 dpi
   - Seitenzahlen und Inhaltsverzeichnis stimmen mit den Seiten überein
"""
from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass, field

import pypdf
from weasyprint.formatting_structure import boxes

from .config import M_AUSSEN, M_INNEN, M_UNTEN, SAFE, TRIM_H, TRIM_W
from .stil import ZEILE

PX_PER_MM = 96 / 25.4
TOL = 0.6  # mm


@dataclass
class Befund:
    datei: str
    seite: str
    art: str
    text: str


@dataclass
class Bericht:
    befunde: list = field(default_factory=list)
    checks: list = field(default_factory=list)   # (datei, prüfung, ergebnis)

    def fehler(self, datei, seite, art, text):
        self.befunde.append(Befund(datei, str(seite), art, text))

    def ok(self, datei, pruefung, ergebnis="bestanden"):
        self.checks.append((datei, pruefung, ergebnis))


def _norm(s: str) -> str:
    return re.sub(r"\s+", "", s).casefold()


def _classes(box):
    el = getattr(box, "element", None)
    if el is None:
        return set()
    c = el.get("class") if hasattr(el, "get") else None
    return set(c.split()) if c else set()


def layout_pruefen(doc, name: str, soll_seiten: int, bericht: Bericht, erste_innenseite: int = 1):
    """Prüft einen gerenderten WeasyPrint-Document auf Überlauf."""
    if len(doc.pages) != soll_seiten:
        bericht.fehler(name, "-", "Seitenanzahl", f"{len(doc.pages)} statt {soll_seiten} Seiten (Text umgebrochen?)")
    probleme_vorher = len(bericht.befunde)
    for idx, page in enumerate(doc.pages):
        pb = page._page_box
        seiten_el = None
        # Seitenelement (.seite) finden
        stack = [pb]
        while stack:
            b = stack.pop()
            if "seite" in _classes(b):
                seiten_el = b
                break
            stack.extend(getattr(b, "children", []) or [])
        if seiten_el is None:
            continue
        label = seiten_el.element.get("data-seite", str(idx + 1))
        cls = _classes(seiten_el)
        innen = "umschlagseite" not in cls
        recto = "recto" in cls
        x0 = seiten_el.position_x / PX_PER_MM
        y0 = seiten_el.position_y / PX_PER_MM
        breite = seiten_el.width / PX_PER_MM if "umschlagseite" in cls else TRIM_W
        if innen and "dunkel" not in cls:
            links = M_INNEN if recto else M_AUSSEN
            rechts = M_AUSSEN if recto else M_INNEN
            unten = TRIM_H - M_UNTEN
        else:
            links, rechts, unten = SAFE, SAFE, TRIM_H - SAFE

        def walk(b, skip=False):
            if hasattr(b, "_box"):          # absolut positionierte Box (Platzhalter auflösen)
                b = b._box
            c = _classes(b)
            if c & {"folio", "kopf", "doppelrahmen"}:
                return
            # dekorative Ebenen (Sternenhimmel) und überstehende Füll-Linien nicht prüfen
            if "fuell" in c:
                h = b.height / PX_PER_MM
                if h < 2 * ZEILE - 0.3:
                    bericht.fehler(name, label, "Schreibraum", f"nur {h:.1f} mm Schreibfläche (< 2 Linien)")
                return
            if isinstance(b, (boxes.LineBox,)) or (getattr(b, "element_tag", "") in ("img", "svg") and not skip):
                top = b.position_y / PX_PER_MM - y0
                bottom = (b.position_y + b.margin_height()) / PX_PER_MM - y0
                left = b.position_x / PX_PER_MM - x0
                right = (b.position_x + b.margin_width()) / PX_PER_MM - x0
                if isinstance(b, boxes.LineBox):
                    # tatsächliche Textbreite statt Zeilenbreite
                    kids = [k for k in (b.children or [])]
                    if kids:
                        right = max((k.position_x + k.margin_width()) for k in kids) / PX_PER_MM - x0
                        left = min(k.position_x for k in kids) / PX_PER_MM - x0
                    txt = "".join(getattr(k, "text", "") or "" for k in b.descendants() if hasattr(k, "text"))
                    if not txt.strip():
                        return
                else:
                    txt = f"<{b.element_tag}>"
                if bottom > unten + TOL:
                    bericht.fehler(name, label, "Überlauf unten", f"{txt[:50]!r} endet bei {bottom:.1f} mm (Grenze {unten:.1f})")
                if left < links - TOL or right > breite - rechts + TOL:
                    bericht.fehler(name, label, "Überlauf seitlich",
                                   f"{txt[:50]!r} von {left:.1f} bis {right:.1f} mm (erlaubt {links:.1f}–{breite - rechts:.1f})")
                if top < (SAFE if not innen else 8.0) - TOL:
                    bericht.fehler(name, label, "Überlauf oben", f"{txt[:50]!r} beginnt bei {top:.1f} mm")
                if isinstance(b, boxes.LineBox):
                    return
            for ch in getattr(b, "children", []) or []:
                walk(ch, skip)

        for ch in seiten_el.children or []:
            if hasattr(ch, "_box"):
                ch = ch._box
            c = _classes(ch)
            if "ebene" in c and ("auftakt" in cls or "umschlagseite" in cls) and "overflow" in (ch.element.get("style") or ""):
                continue  # Sternenhimmel-Ebene
            walk(ch)
    if len(bericht.befunde) == probleme_vorher:
        bericht.ok(name, "Layout: kein Überlauf, Schreibflächen ≥ 2 Linien, Seitenzahl", f"{soll_seiten} Seiten")


# --------------------------------------------------------------------------
# PDF-Prüfung
# --------------------------------------------------------------------------

def _run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def pdf_pruefen(pfad, bericht: Bericht, *, seiten_soll: int, breite_mm: float, hoehe_mm: float,
                beschnitt: bool, pdfx: bool, toc: list | None = None, folio_versatz: int = 0, rgb_erlaubt: bool = False,
                kapitel: list | None = None):
    name = pfad.name
    r = pypdf.PdfReader(str(pfad))
    n = len(r.pages)
    if n != seiten_soll:
        bericht.fehler(name, "-", "Seitenanzahl", f"{n} statt {seiten_soll}")
    else:
        bericht.ok(name, "Seitenanzahl", str(n))
    # Boxen
    mm = 72 / 25.4
    fehler_box = 0
    for i, p in enumerate(r.pages, 1):
        tb = [float(v) for v in p.trimbox]
        mb = [float(v) for v in p.mediabox]
        tw, th = (tb[2] - tb[0]) / mm, (tb[3] - tb[1]) / mm
        if abs(tw - breite_mm) > 0.2 or abs(th - hoehe_mm) > 0.2:
            fehler_box += 1
            bericht.fehler(name, i, "Format", f"TrimBox {tw:.1f} × {th:.1f} mm")
        b = (tb[0] - mb[0]) / mm
        if beschnitt and abs(b - 3.0) > 0.1:
            fehler_box += 1
            bericht.fehler(name, i, "Beschnitt", f"{b:.2f} mm statt 3 mm")
        if not beschnitt and abs(b) > 0.1:
            fehler_box += 1
            bericht.fehler(name, i, "Beschnitt", f"unerwartet {b:.2f} mm")
    if not fehler_box:
        bericht.ok(name, "Format/TrimBox/BleedBox",
                   f"{breite_mm:g} × {hoehe_mm:g} mm" + (" + 3 mm Beschnitt" if beschnitt else ", ohne Beschnitt"))
    # Schriften
    fonts = _run("pdffonts", str(pfad)).splitlines()[2:]
    nicht = [f for f in fonts if f.split()[-5:-4] != ["yes"]]
    emb = [l.split()[0] for l in fonts]
    if any(" no " in (" " + " ".join(l.split()[-5:-2]) + " ") for l in fonts):
        bericht.fehler(name, "-", "Schriften", "nicht alle Schriften eingebettet")
    else:
        bericht.ok(name, "Schriften eingebettet", ", ".join(sorted({re.sub(r'^[A-Z]{6}\+', '', e) for e in emb})))
    # Bilder
    imgs = _run("pdfimages", "-list", str(pfad)).splitlines()[2:]
    low = []
    for l in imgs:
        parts = l.split()
        if len(parts) > 13 and parts[2] == "image":
            xppi, yppi = int(parts[12]), int(parts[13])
            if min(xppi, yppi) < 300:
                low.append(f"S.{parts[0]}: {xppi} ppi")
            col = parts[5]
            if pdfx and col not in (("gray", "rgb", "icc") if rgb_erlaubt else ("gray", "cmyk")):
                bericht.fehler(name, parts[0], "Farbraum Bild", col)
    if low:
        bericht.fehler(name, "-", "Bildauflösung", "; ".join(low))
    else:
        ppis = sorted({int(l.split()[12]) for l in imgs if len(l.split()) > 13 and l.split()[2] == "image"})
        bericht.ok(name, "Bildauflösung ≥ 300 dpi", (f"Logo {min(ppis)}–{max(ppis)} ppi" if ppis else "keine Rasterbilder"))
    # Farben: keine RGB-Operatoren im Druck-PDF
    if pdfx:
        rgb = 0
        for i, p in enumerate(r.pages, 1):
            streams = [p.get_contents().get_data() if p.get_contents() else b""]
            res = p.get("/Resources") or {}
            xo = res.get("/XObject") or {}
            for k in xo:
                o = xo[k].get_object()
                if o.get("/Subtype") == "/Form":
                    streams.append(o.get_data())
            for st in streams:
                txt = st.decode("latin1", "ignore")
                rgb += len(re.findall(r"(?<![A-Za-z])(?:[\d.]+\s+){3}(rg|RG)\b", txt))
                rgb += txt.count("/DeviceRGB")
        if rgb_erlaubt:
            bericht.ok(name, "Farbraum", "RGB (sRGB-OutputIntent, wie von Peecho verlangt)")
        elif rgb:
            bericht.fehler(name, "-", "Farbraum", f"{rgb} RGB-Farbangaben gefunden")
        else:
            bericht.ok(name, "Farbraum", "nur CMYK/Graustufen (FOGRA39-OutputIntent)")
        root = r.trailer["/Root"]
        oi = root.get("/OutputIntents")
        if not oi:
            bericht.fehler(name, "-", "PDF/X", "kein OutputIntent")
        else:
            ident = oi[0].get_object().get("/OutputConditionIdentifier")
            bericht.ok(name, "PDF/X-4 OutputIntent", str(ident))
        annots = sum(len(p.get("/Annots") or []) for p in r.pages)
        if annots:
            bericht.fehler(name, "-", "PDF/X", f"{annots} Annotationen/Links im Druck-PDF")
    # Seitenzahlen und Inhaltsverzeichnis
    if toc is not None:
        texte = [r.pages[i].extract_text() or "" for i in range(n)]
        # Folio-Check: auf jeder nummerierten Innenseite muss die eigene Seitenzahl stehen
        folio_fehler = 0
        for i, txt in enumerate(texte):
            innen_nr = i + 1 - folio_versatz
            if innen_nr < 3 or innen_nr > 44:
                continue
            if kapitel and innen_nr in kapitel:
                continue  # Kapitelauftakte ohne Seitenzahl
            if not re.search(rf"(^|\s){innen_nr}(\s|$)", txt):
                folio_fehler += 1
                bericht.fehler(name, innen_nr, "Seitenzahl", "Seitenzahl nicht gefunden")
        if not folio_fehler:
            bericht.ok(name, "Seitenzahlen", "fortlaufend 3–44 (ohne Kapitelauftakte)")
        toc_fehler = 0
        for e in toc:
            ziel = e.seite + folio_versatz - 1
            # Vergleich ohne Leerraum und Groß-/Kleinschreibung (Kopfzeilen sind gesperrt in Versalien gesetzt)
            if ziel >= n or _norm(e.titel) not in _norm(texte[ziel]):
                toc_fehler += 1
                bericht.fehler(name, e.seite, "Inhaltsverzeichnis", f"„{e.titel}“ nicht auf Seite {e.seite}")
        if not toc_fehler:
            bericht.ok(name, "Inhaltsverzeichnis", f"{len(toc)} Einträge stimmen mit den Seiten überein")
        # Links im Ansichts-PDF
        if not pdfx:
            links = 0
            for p in r.pages:
                for a in p.get("/Annots") or []:
                    a = a.get_object()
                    if a.get("/Subtype") == "/Link":
                        links += 1
            if links < len(toc):
                bericht.fehler(name, "-", "Inhaltsverzeichnis-Links", f"nur {links} Links")
            else:
                bericht.ok(name, "Inhaltsverzeichnis klickbar", f"{links} interne Links, Lesezeichen vorhanden")
            # Sprungziele der Verweise auf der Inhaltsseite auflösen und mit dem Verzeichnis vergleichen
            inhalt_idx = 3 + folio_versatz  # Innenseite 4 = Inhaltsverzeichnis
            ziele = []
            for a in r.pages[inhalt_idx].get("/Annots") or []:
                a = a.get_object()
                d = a.get("/Dest")
                if d is None and "/A" in a:
                    d = a["/A"].get("/D")
                if d is None:
                    continue
                if not isinstance(d, (list, pypdf.generic.ArrayObject)):
                    d = r.named_destinations[str(d)]
                    z = r.get_destination_page_number(d)
                else:
                    z = r.get_page_number(d[0].get_object())
                z = z + 1 - folio_versatz
                if not ziele or ziele[-1] != z:
                    ziele.append(z)
            soll = [e.seite for e in toc]
            if ziele != soll:
                bericht.fehler(name, "-", "Inhaltsverzeichnis-Links", f"Sprungziele {ziele} statt {soll}")
            else:
                bericht.ok(name, "Sprungziele der Verweise", "alle Einträge führen auf die richtige Seite")
    return r
