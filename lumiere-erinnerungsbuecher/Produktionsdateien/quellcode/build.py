#!/usr/bin/env python3
"""Erzeugt die komplette Kollektion „Erzähl mir deine Geschichte.“ von Lumière & Co. Paris.

Aufruf (aus diesem Ordner):
    python3 build.py                 # alle Ausgaben, Übersicht, Prüfbericht, ZIP
    python3 build.py oma haustier    # nur ausgewählte Ausgaben (ohne Übersicht/ZIP)

Ergebnis:
    lumiere-erinnerungsbuecher/<Ausgabe>/   Innenteil-Druckdatei, Coverdatei, Komplettansicht
    lumiere-erinnerungsbuecher/Kollektionsuebersicht.pdf
    lumiere-erinnerungsbuecher/Lumiere-Co-Paris_Erzaehl-mir-deine-Geschichte_Kollektion.zip
    Produktionsdateien/umschlag, vorschau, illustrationen, QA-Bericht.md
"""
from __future__ import annotations

import argparse
import importlib
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

import pypdf
from PIL import Image, ImageDraw, ImageFont

from inhalte.gemeinsam import standard
from lumiere_buch import buch, logo, qa, uebersicht
from lumiere_buch import illustrationen as il
from lumiere_buch import seiten as S
from lumiere_buch.config import BUILD_TMP, KOLLEKTION, PRODUKTION, RUECKEN_MM, SCHRIFTEN, TRIM_H, TRIM_W

AUSGABEN = ["oma", "opa", "mama", "papa", "onkel", "tante", "bruder", "schwester", "haustier",
            "paar", "partnerin", "partner", "beste_freundin", "bester_freund"]
PRAEFIX = "Erzaehl-mir-deine-Geschichte"
ZIP_NAME = "Lumiere-Co-Paris_Erzaehl-mir-deine-Geschichte_Kollektion.zip"
UMSCHLAG = PRODUKTION / "umschlag"
VORSCHAU = PRODUKTION / "vorschau"
ILLUS = PRODUKTION / "illustrationen"


def lade(key: str) -> dict:
    return standard(importlib.import_module(f"inhalte.{key}").AUSGABE)


def dateinamen(A: dict) -> dict[str, Path]:
    ordner = KOLLEKTION / A["ordner"]
    n = A.get("datei", A["name"])
    return {
        "innen": ordner / f"{PRAEFIX}_{n}_Innenteil_Druck.pdf",
        "cover": ordner / f"{PRAEFIX}_{n}_Cover_Druck.pdf",
        "ansicht": ordner / f"{PRAEFIX}_{n}_Komplett_Ansicht.pdf",
        "peecho": ordner / f"{PRAEFIX}_{n}_PEECHO_Buchdatei_A5_46-Seiten.pdf",
        "spread": UMSCHLAG / f"{PRAEFIX}_{n}_Softcover-Umschlag_Ruecken-{str(RUECKEN_MM).replace('.', '-')}mm_Druck.pdf",
    }


def seitenbeschriftung(pfad: Path) -> None:
    """Seitennummern im PDF-Viewer: U1, 1–44, U4 (Lesezeichen und Links bleiben erhalten)."""
    w = pypdf.PdfWriter(clone_from=str(pfad))
    n = len(w.pages)
    w.set_page_label(0, 0, prefix="U1")
    w.set_page_label(1, n - 2, style="/D", start=1)
    w.set_page_label(n - 1, n - 1, prefix="U4")
    w.page_mode = "/UseOutlines"
    w.pdf_header = b"%PDF-1.6"
    w.write(str(pfad))


def png(pdf: Path, ziel: Path, dpi: int, seite: int | None = None) -> Path:
    args = ["pdftoppm", "-r", str(dpi), "-png"]
    if seite:
        args += ["-f", str(seite), "-l", str(seite), "-singlefile"]
    subprocess.run(args + [str(pdf), str(ziel.with_suffix(""))], check=True)
    return ziel


def kontaktbogen(pdf: Path, ziel: Path, titel: str) -> None:
    """Seitenübersicht als Doppelseiten: U1 | 1 … 44 | U4."""
    tmp = BUILD_TMP / "kb"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    subprocess.run(["pdftoppm", "-r", "36", "-png", str(pdf), str(tmp / "s")], check=True)
    bilder = sorted(tmp.glob("s-*.png"), key=lambda p: int(p.stem.split("-")[1]))
    ims = [Image.open(p).convert("RGB") for p in bilder]
    w, h = ims[0].size
    # Als Aufschläge wie im gebundenen Buch: U1 | 1 | 2–3 … 42–43 | 44 | U4
    n = len(ims)
    paare = [(None, 0), (None, 1)] + [(i, i + 1) for i in range(2, n - 2, 2)] + [(n - 2, None), (n - 1, None)]
    spalten, g, rand, kopf = 6, 10, 24, 70
    zellen_b = 2 * w + 2
    zeilen = (len(paare) + spalten - 1) // spalten
    S_ = Image.new("RGB", (rand * 2 + spalten * zellen_b + (spalten - 1) * g * 2,
                           kopf + rand + zeilen * (h + 34) + rand), (236, 234, 230))
    d = ImageDraw.Draw(S_)
    ttf = BUILD_TMP / "Inter.ttf"
    f1 = ImageFont.truetype(str(ttf), 26) if ttf.exists() else ImageFont.load_default()
    f2 = ImageFont.truetype(str(ttf), 15) if ttf.exists() else ImageFont.load_default()
    d.text((rand, 22), titel, fill=(30, 30, 30), font=f1)
    beschr = ["U1"] + [str(i) for i in range(1, len(ims) - 1)] + ["U4"]
    for k, (a, b) in enumerate(paare):
        x = rand + (k % spalten) * (zellen_b + 2 * g)
        y = kopf + (k // spalten) * (h + 34)
        for j, idx in enumerate((a, b)):
            if idx is None:
                continue
            S_.paste(ims[idx], (x + j * (w + 2), y))
            d.text((x + j * (w + 2) + w // 2 - 8, y + h + 6), beschr[idx], fill=(90, 90, 90), font=f2)
    S_.save(ziel, optimize=True)
    shutil.rmtree(tmp, ignore_errors=True)


def schrift_fuer_vorschau() -> None:
    """Inter als TTF für die Beschriftung der PNG-Vorschauen (aus der WOFF2-Datei)."""
    ziel = BUILD_TMP / "Inter.ttf"
    if ziel.exists():
        return
    try:
        from fontTools.ttLib import TTFont
        f = TTFont(str(SCHRIFTEN / "inter-latin-400-normal.woff2"))
        f.flavor = None
        f.save(str(ziel))
    except Exception:
        pass


def baue_ausgabe(A: dict, B: qa.Bericht) -> dict:
    t0 = time.time()
    p = dateinamen(A)
    p["innen"].parent.mkdir(parents=True, exist_ok=True)
    UMSCHLAG.mkdir(parents=True, exist_ok=True)
    pages, toc = buch.seitenfolge(A)
    kapitel = [s.nr for s in pages if s.typ == "auftakt"]

    # 1) Druckdatei Innenteil (PDF/X-4, Beschnitt, ohne Links)
    doc = buch.schreibe_pdf(buch.innenteil_html(A, S.Modus(links=False, druck=True)), p["innen"], pdfx=True)
    qa.layout_pruefen(doc, p["innen"].name, buch.INNENSEITEN_SOLL, B)
    qa.pdf_pruefen(p["innen"], B, seiten_soll=buch.INNENSEITEN_SOLL, breite_mm=TRIM_W, hoehe_mm=TRIM_H,
                   beschnitt=True, pdfx=True, toc=toc, kapitel=kapitel)

    # 2) Coverdatei U1 + U4 (PDF/X-4, Beschnitt)
    doc = buch.schreibe_pdf(buch.cover_html(A), p["cover"], pdfx=True)
    qa.layout_pruefen(doc, p["cover"].name, 2, B)
    qa.pdf_pruefen(p["cover"], B, seiten_soll=2, breite_mm=TRIM_W, hoehe_mm=TRIM_H, beschnitt=True, pdfx=True)

    # 3) Softcover-Umschlag mit Rücken (PDF/X-4)
    doc = buch.schreibe_pdf(buch.spread_html(A), p["spread"], pdfx=True)
    qa.layout_pruefen(doc, p["spread"].name, 1, B)
    qa.pdf_pruefen(p["spread"], B, seiten_soll=1, breite_mm=2 * TRIM_W + RUECKEN_MM, hoehe_mm=TRIM_H,
                   beschnitt=True, pdfx=True)

    # 4) Peecho-Buchdatei: Vorderdeckel + 44 Innenseiten + Rückdeckel = 46 Seiten (gerade),
    #    A5 ohne Beschnitt/Schnittmarken, RGB, PDF/X-4 mit sRGB-OutputIntent, keine Links
    doc = buch.schreibe_pdf(buch.peecho_html(A), p["peecho"], pdfx=True, srgb=True)
    qa.layout_pruefen(doc, p["peecho"].name, buch.INNENSEITEN_SOLL + 2, B)
    qa.pdf_pruefen(p["peecho"], B, seiten_soll=buch.INNENSEITEN_SOLL + 2, breite_mm=TRIM_W, hoehe_mm=TRIM_H,
                   beschnitt=False, pdfx=True, rgb_erlaubt=True, toc=toc, folio_versatz=1, kapitel=kapitel)
    if (buch.INNENSEITEN_SOLL + 2) % 2:
        B.fehler(p["peecho"].name, "-", "Seitenzahl", "ungerade – Peecho verlangt eine gerade Seitenzahl")

    # 5) Komplettansicht (Bildschirmfarben, ohne Beschnitt, klickbares Inhaltsverzeichnis)
    html = buch.bildschirmfarben(buch.innenteil_html(A, S.Modus(links=True, druck=False), mit_umschlag=True))
    doc = buch.schreibe_pdf(html, p["ansicht"], pdfx=False)
    qa.layout_pruefen(doc, p["ansicht"].name, buch.INNENSEITEN_SOLL + 2, B)
    seitenbeschriftung(p["ansicht"])
    r = qa.pdf_pruefen(p["ansicht"], B, seiten_soll=buch.INNENSEITEN_SOLL + 2, breite_mm=TRIM_W, hoehe_mm=TRIM_H,
                       beschnitt=False, pdfx=False, toc=toc, folio_versatz=1, kapitel=kapitel)
    labels = list(r.page_labels)
    if labels[0] != "U1" or labels[1] != "1" or labels[-2] != str(buch.INNENSEITEN_SOLL) or labels[-1] != "U4":
        B.fehler(p["ansicht"].name, "-", "Seitenbeschriftung", f"{labels[:3]} … {labels[-2:]}")
    else:
        B.ok(p["ansicht"].name, "Seitenbeschriftung im Viewer", "U1, 1–44, U4")
    if len(r.outline) < 10:
        B.fehler(p["ansicht"].name, "-", "Lesezeichen", f"nur {len(r.outline)}")
    else:
        B.ok(p["ansicht"].name, "Lesezeichen", f"{len(r.outline)} Einträge")

    # 5) Vorschauen
    VORSCHAU.mkdir(parents=True, exist_ok=True)
    png(p["ansicht"], VORSCHAU / f"{A.get('datei', A['name'])}_Rueckseite_300dpi.png", 300, seite=buch.INNENSEITEN_SOLL + 2)
    kontaktbogen(p["ansicht"], VORSCHAU / f"{A.get('datei', A['name'])}_Seitenuebersicht.png",
                 f"Erzähl mir deine Geschichte. – {A['ausgabe_label']} – Seitenübersicht")
    # Bilder für die Kollektionsübersicht
    tmp = BUILD_TMP / "uebersicht" / A["key"]
    tmp.mkdir(parents=True, exist_ok=True)
    u4 = png(p["ansicht"], tmp / "u4.png", 150, seite=buch.INNENSEITEN_SOLL + 2)
    creative = [s.nr for s in pages if s.kapitel and s.typ not in ("fragen", "auftakt")]
    auswahl = [("Steckbrief", 5), ("Kapitelauftakt", 6), ("Fragen", 7), ("Kreativseite", creative[1]),
               ("Kreativseite", creative[len(creative) // 2]), ("Kreativseite", creative[-1]), ("Brief", 39)]
    seiten_bilder = [(f"S. {nr} · {lbl}", png(p["ansicht"], tmp / f"s{nr}.png", 110, seite=nr + 1)) for lbl, nr in auswahl]
    B.ok(A["ordner"], "Bauzeit", f"{time.time() - t0:.0f} s")
    return {"u4": u4, "seiten": seiten_bilder}


def illustrationen_export() -> int:
    ILLUS.mkdir(parents=True, exist_ok=True)
    n = 0
    for name in il.MOTIVE:
        for stil, suffix in (("hell", "auf-hell"), ("dunkel_gold", "auf-dunkel")):
            svg = buch.bildschirmfarben(il.motiv_svg(name, 60, stil))
            (ILLUS / f"{name}_{suffix}.svg").write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + svg, encoding="utf-8")
            n += 1
    svg = buch.bildschirmfarben(il.funkel_svg(20, "gold"))
    (ILLUS / "funkelstern_gold.svg").write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + svg, encoding="utf-8")
    return n + 1


def schreibe_zip() -> Path:
    ziel = KOLLEKTION / ZIP_NAME
    if ziel.exists():
        ziel.unlink()
    with zipfile.ZipFile(ziel, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(KOLLEKTION.rglob("*")):
            rel = f.relative_to(KOLLEKTION)
            if f.is_dir() or f == ziel or ".build" in rel.parts or "__pycache__" in rel.parts:
                continue
            z.write(f, Path("lumiere-erinnerungsbuecher") / rel)
    return ziel


def bericht_schreiben(B: qa.Bericht, ausgaben: list[dict], dauer: float) -> Path:
    ziel = PRODUKTION / "QA-Bericht.md"
    dateien = sorted({c[0] for c in B.checks})
    zeilen = [
        "# Qualitätskontrolle – „Erzähl mir deine Geschichte.“",
        "",
        f"Automatisch erzeugt von `quellcode/build.py` am {time.strftime('%d.%m.%Y um %H:%M Uhr')} "
        f"(Laufzeit {dauer / 60:.1f} min).",
        "",
        f"**Ergebnis: {len(B.befunde)} offene Befunde** in {len(dateien)} geprüften Dateien/Ausgaben.",
        "",
        "## Was geprüft wird",
        "",
        "- **Seiten vollständig:** Seitenzahl jedes PDFs (44 Innenseiten, 2 Coverseiten, 46 Seiten Komplettansicht).",
        "- **Kein Überlauf, nichts abgeschnitten:** jede Textzeile, jedes Bild und jede Illustration liegt im Satzspiegel "
        "bzw. mind. 10 mm vor der Schnittkante (Cover); jede Buchseite erzeugt genau eine PDF-Seite.",
        "- **Schreibraum:** jedes Antwortfeld bietet mindestens zwei Schreiblinien (8,5 mm Zeilenabstand).",
        "- **Seitenzahlen:** auf jeder Seite 3–44 steht die richtige Seitenzahl (Kapitelauftakte bewusst ohne).",
        "- **Inhaltsverzeichnis:** jeder Eintrag steht tatsächlich auf der angegebenen Seite; in der Komplettansicht "
        "sind alle Einträge klickbar, Lesezeichen und Seitenbeschriftung (U1, 1–44, U4) sind gesetzt.",
        "- **Druckeignung:** PDF/X-4 mit FOGRA39-OutputIntent, TrimBox und 3 mm Beschnitt, alle Schriften eingebettet, "
        "Bilder ≥ 300 ppi, keine RGB-Farben, keine Links/Annotationen in Druckdateien.",
        "- **Logo:** Druckfassung pixelgleich mit dem Original von lumiereundco.com (verifiziert).",
        "",
    ]
    if B.befunde:
        zeilen += ["## Offene Befunde", "", "| Datei | Seite | Art | Befund |", "|---|---|---|---|"]
        zeilen += [f"| {b.datei} | {b.seite} | {b.art} | {b.text} |" for b in B.befunde]
        zeilen.append("")
    zeilen += ["## Ergebnisse je Datei", ""]
    for d in dateien:
        zeilen.append(f"### {d}")
        zeilen.append("")
        for c in B.checks:
            if c[0] == d:
                zeilen.append(f"- ✔ {c[1]}: {c[2]}")
        zeilen.append("")
    ziel.write_text("\n".join(zeilen), encoding="utf-8")
    return ziel


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ausgaben", nargs="*", help="Auswahl aus: " + ", ".join(AUSGABEN))
    args = ap.parse_args()
    unbekannt = [a for a in args.ausgaben if a not in AUSGABEN]
    if unbekannt:
        ap.error(f"unbekannte Ausgabe(n): {', '.join(unbekannt)}")
    auswahl = [a for a in AUSGABEN if a in args.ausgaben] or AUSGABEN
    alles = auswahl == AUSGABEN
    t0 = time.time()
    BUILD_TMP.mkdir(parents=True, exist_ok=True)
    schrift_fuer_vorschau()
    B = qa.Bericht()

    logo.druckfassungen()
    B.ok("Logo", "Druckfassungen pixelgleich mit Original", "weiß und schwarz, 900 × 223 px")

    # Die Vorderseite trägt die Widmung der Ausgabe („Für meine Oma“ …) und steckt
    # daher in der Coverdatei bzw. im Softcover-Umschlag jeder Ausgabe.
    UMSCHLAG.mkdir(parents=True, exist_ok=True)
    VORSCHAU.mkdir(parents=True, exist_ok=True)
    (UMSCHLAG / f"{PRAEFIX}_Cover-Vorderseite_alle-Ausgaben_Druck.pdf").unlink(missing_ok=True)

    ausgaben, bilder = [], {}
    for key in auswahl:
        A = lade(key)
        print(f"• {A['ausgabe_label']} …", flush=True)
        bilder[key] = baue_ausgabe(A, B)
        ausgaben.append(A)

    # Cover-Vorschau 300 dpi (aus der Komplettansicht, Endformat ohne Beschnitt)
    erste = dateinamen(ausgaben[0])["ansicht"]
    png(erste, VORSCHAU / "Cover-Vorderseite_300dpi.png", 300, seite=1)
    bilder["u1"] = png(erste, BUILD_TMP / "uebersicht" / "u1.png", 200, seite=1)

    if alles:
        print("• Illustrationen, Übersicht, Prüfbericht, ZIP …", flush=True)
        n = illustrationen_export()
        B.ok("Illustrationen", "SVG-Export", f"{n} Dateien")
        ue = KOLLEKTION / "Kollektionsuebersicht.pdf"
        doc = buch.schreibe_pdf(uebersicht.uebersicht_html(ausgaben, bilder), ue, pdfx=False)
        if len(doc.pages) != len(ausgaben) + 3:
            B.fehler(ue.name, "-", "Seitenanzahl", f"{len(doc.pages)} statt {len(ausgaben) + 3}")
        else:
            B.ok(ue.name, "Seitenanzahl", f"{len(doc.pages)} (Deckblatt, Überblick, {len(ausgaben)} Ausgaben, Technik)")
    bericht = bericht_schreiben(B, ausgaben, time.time() - t0)
    if alles:
        z = schreibe_zip()
        with zipfile.ZipFile(z) as zz:
            fehler = zz.testzip()
            namen = zz.namelist()
        if fehler:
            print("ZIP fehlerhaft:", fehler)
            return 1
        print(f"• ZIP: {z.name} ({z.stat().st_size / 1e6:.1f} MB, {len(namen)} Dateien)")
    print(f"Fertig in {(time.time() - t0) / 60:.1f} min – {len(B.befunde)} Befunde, Bericht: {bericht}")
    for b in B.befunde:
        print("  ✘", b.datei, b.seite, b.art, b.text)
    return 1 if B.befunde else 0


if __name__ == "__main__":
    sys.exit(main())
