"""Kollektionsübersicht (A4 quer, Bildschirm-PDF): alle Ausgaben auf einen Blick."""
from __future__ import annotations

from pathlib import Path

from . import illustrationen as il
from . import stil
from .buch import INNENSEITEN_SOLL, bildschirmfarben, seitenfolge
from .config import LOGO_SCHWARZ, LOGO_WEISS, RUECKEN_MM, cmyk
from .seiten import ROEMISCH, t

B, H = 297.0, 210.0

TYP_NAMEN = {
    "damals_heute": "Vergleichstabelle", "eintraege": "Erinnerungsliste", "moment": "Erinnerungsseite",
    "glas": "Glücksglas", "sternbild_menschen": "Menschen-Sternbild", "stammbaum": "Familien-Sternbild",
    "rezept": "Rezeptseite", "karten": "Lebensweisheiten", "raster": "Lieblingsdinge", "dies_oder_das": "Dies oder das",
    "skala": "Selbsteinschätzung", "zeitleiste": "Lebenslinie", "orte": "Orte", "jahreszeiten": "Jahreszeiten",
    "checkliste": "Wunschliste", "wer_von_uns": "Wer von uns?", "abdruck": "Abdruckseite",
    "tageslauf": "Tagesablauf", "zwei_spalten": "Gedankenspiel", "nummern": "Liste", "satzanfaenge": "Satzanfänge",
}


def _css() -> str:
    return stil.css(False, B, H) + f"""
.ue {{ width:{B}mm; height:{H}mm; position:relative; break-after:page; padding:13mm 15mm; }}
.ue:last-child {{ break-after:auto; }}
.ue.schwarz {{ page:dunkel; color:{cmyk('weiss')}; }}
.ue h1 {{ font-size:30pt; }}
.ue .spalten {{ display:flex; gap:9mm; }}
.ue .k {{ display:flex; gap:2.4mm; margin-bottom:1.5mm; font-family:Cormorant; font-size:11pt; font-weight:500; line-height:1.2; }}
.ue .k .n {{ width:7mm; color:{cmyk('gold')}; font-family:InterL; font-size:6.6pt; letter-spacing:0.1em; padding-top:0.9mm; }}
.ue .k small {{ display:block; font-family:InterL; font-weight:300; font-size:6.8pt; color:{cmyk('tinte_weich')}; margin-top:0.3mm; }}
.ue .q {{ display:flex; gap:2.2mm; margin-bottom:2.1mm; font-family:Cormorant; font-size:10.6pt; font-weight:500; line-height:1.22; }}
.ue .q svg {{ margin-top:1.2mm; flex:none; }}
.ue .tag {{ display:inline-block; border:0.4pt solid {cmyk('haarlinie')}; border-radius:3mm; padding:0.5mm 2.2mm;
            margin:0 1.2mm 1.4mm 0; font-size:6.6pt; color:{cmyk('tinte_weich')}; }}
.ue .h {{ font-size:6.2pt; font-weight:500; letter-spacing:0.28em; text-transform:uppercase; color:{cmyk('gold')};
          margin-bottom:2.6mm; padding-bottom:1.4mm; border-bottom:0.4pt solid {cmyk('haarlinie')}; }}
.ue .thumbs {{ position:absolute; left:15mm; right:15mm; bottom:13mm; display:flex; justify-content:space-between; }}
.ue .thumbs div {{ text-align:center; font-size:6pt; color:{cmyk('grau')}; letter-spacing:0.12em; }}
.ue .thumbs img {{ display:block; width:33mm; border:0.4pt solid {cmyk('haarlinie')}; margin-bottom:1.3mm; }}
.ue .fuss {{ position:absolute; left:15mm; right:15mm; bottom:6mm; display:flex; justify-content:space-between;
             font-size:6pt; letter-spacing:0.2em; text-transform:uppercase; color:{cmyk('grau')}; }}
.ue table {{ border-collapse:collapse; width:100%; font-size:7.6pt; }}
.ue td {{ padding:1.5mm 2mm 1.5mm 0; border-bottom:0.3pt solid {cmyk('haarlinie')}; vertical-align:top; }}
.ue td:first-child {{ width:46mm; color:{cmyk('tinte_weich')}; }}
.karte {{ border:0.4pt solid {cmyk('haarlinie')}; padding:1.8mm 2.6mm; min-height:12mm; }}
.karte b {{ display:block; font-family:Cormorant; font-weight:500; font-size:14pt; margin:0.6mm 0 0.8mm; }}
"""


def _besondere(A: dict) -> list[str]:
    """Titel der kreativen Erinnerungsseiten (alles außer reinen Frageseiten und Vorspann)."""
    pages, _ = seitenfolge(A)
    out = []
    for p in pages:
        if p.typ in ("fragen", "auftakt", "titel", "widmung", "einleitung", "inhalt", "notizen", "nachdenken"):
            continue
        titel = p.daten.get("titel", "").replace("\n", " ")
        if titel and titel not in out:
            out.append(titel)
    return out


def _fuss(nr: int, gesamt: int) -> str:
    return (f'<div class="fuss"><span>Lumière &amp; Co. Paris · Erzähl mir deine Geschichte.</span>'
            f'<span>Kollektionsübersicht · {nr} / {gesamt}</span></div>')


def _deckblatt(ausgaben) -> str:
    himmel = il.sternenhimmel_svg(B, H, seed=909, dichte=0.7, funkeln=8,
                                  ausschluss=[(60, 52, B - 60, 165)],
                                  sternbilder=[("kassiopeia", 222, 20, 40, 0.7), ("grosser_wagen", 20, 150, 50, 0.6)])
    return f"""
<div class="ue schwarz" style="padding:0">
  <div style="position:absolute;left:0;top:0;width:{B}mm;height:{H}mm">{himmel}</div>
  <div style="position:absolute;left:0;right:0;top:62mm;display:flex;justify-content:center">{il.funkel_svg(4.2, 'weiss')}</div>
  <div style="position:absolute;left:0;right:0;top:72mm;text-align:center">
    <div class="label" style="color:{cmyk('weiss')};margin-bottom:4mm">Die Erinnerungsbuch-Kollektion</div>
    <h1 style="font-size:40pt;color:{cmyk('weiss')}">Erzähl mir deine Geschichte.</h1>
    <p style="font-family:Cormorant;font-style:italic;font-size:14pt;margin-top:5mm;color:{cmyk('weiss')}">
      {len(ausgaben)} Ausgaben · {" · ".join(t(A["name"]) for A in ausgaben)}</p>
  </div>
  <div style="position:absolute;left:0;right:0;top:152mm;display:flex;justify-content:center">
    <img src="{LOGO_WEISS.as_uri()}" style="width:58mm" alt="Lumière &amp; Co. Paris"></div>
</div>"""


def _auf_einen_blick(ausgaben, bilder, nr, gesamt) -> str:
    karten = "".join(
        f'<div class="karte"><div class="label">Ausgabe {i:02d}</div><b>{t(A["name"])}</b>'
        f'<span class="klein">{t(A["fuer"])}<br>{len(A["kapitel"])} Kapitel · {len(_besondere(A))} kreative Erinnerungsseiten</span></div>'
        for i, A in enumerate(ausgaben, 1))
    return f"""
<div class="ue">
  <div class="label">Die Kollektion</div>
  <h1 style="margin:1.5mm 0 6mm">Auf einen Blick</h1>
  <div class="spalten">
    <div style="flex:0 0 76mm">
      <img src="{bilder['u1'].as_uri()}" style="width:76mm;display:block;box-shadow:0 0 0 0.4pt {cmyk('haarlinie')}">
      <p class="klein" style="margin-top:2mm;text-align:center">Ein Cover-Design für alle Ausgaben – mit eigener Widmung auf jeder Vorderseite</p>
    </div>
    <div style="flex:1">
      <p class="text" style="font-size:10.5pt;margin-bottom:4mm">{len(ausgaben)} Erinnerungsbücher zum Ausfüllen, ein gemeinsames Gesicht:
      tiefschwarzes Cover mit weißer Schrift, dem originalen Lumière-&amp;-Co.-Logo und einem feinen Sternenhimmel.
      Innen erzählt jede Ausgabe ihre eigene Geschichte – mit individuell entwickelten Kapiteln, Fragen und
      kreativen Erinnerungsseiten, illustriert in einer durchgehenden Bildsprache: Jedes Motiv ist ein Sternbild.</p>
      <div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:2mm">{karten}</div>
      <p class="klein" style="margin-top:4mm">Jede Ausgabe: DIN A5 Hochformat · {INNENSEITEN_SOLL} Innenseiten + Umschlag ·
      Vorspann mit Widmung, Einleitung, Inhaltsverzeichnis und Steckbrief · sechs Themenkapitel ·
      Fotoalbum · Briefe · Fragen zum Nachdenken · Abschlussseite · Notizen</p>
    </div>
  </div>
  {_fuss(nr, gesamt)}
</div>"""


def _ausgabe_seite(i, A, bilder, nr, gesamt) -> str:
    kap = "".join(
        f'<div class="k"><span class="n">{ROEMISCH[j]}</span><span>{t(k["titel"])}<small>{t(k["sub"])}</small></span></div>'
        for j, k in enumerate(A["kapitel"], 1))
    tags = "".join(f'<span class="tag">{t(x)}</span>' for x in _besondere(A))
    fragen = []
    for k in A["kapitel"]:
        for typ, d in k["seiten"]:
            if typ == "fragen":
                fragen.append(d["fragen"][0]["f"])
                break
    fragen.append(A["schluss"]["frage"])
    qs = "".join(f'<div class="q">{il.funkel_svg(2.2, "gold")}<span>{t(x)}</span></div>' for x in fragen)
    thumbs = "".join(f'<div><img src="{pfad.as_uri()}">{t(lbl)}</div>' for lbl, pfad in bilder["seiten"])
    return f"""
<div class="ue">
  <div class="label">Ausgabe {i:02d} von 09</div>
  <h1 style="margin:1.2mm 0 0.6mm">{t(A['name'])}</h1>
  <p class="unterzeile" style="margin:0 0 5mm">{t(A['fuer'])} · {t(A['ausgabe_label'])} · {INNENSEITEN_SOLL} Innenseiten</p>
  <div class="spalten">
    <div style="flex:0 0 50mm">
      <img src="{bilder['u4'].as_uri()}" style="width:50mm;display:block">
      <p class="klein" style="text-align:center;margin-top:1.4mm">Rückseite dieser Ausgabe</p>
    </div>
    <div style="flex:0 0 88mm">
      <div class="h">Kapitel</div>{kap}
    </div>
    <div style="flex:1">
      <div class="h">Beispielfragen</div>{qs}
    </div>
  </div>
  <div style="position:absolute;left:15mm;right:15mm;top:118mm">
    <div class="h" style="margin-bottom:2mm">Kreative Erinnerungsseiten</div><div style="line-height:1.2">{tags}</div>
  </div>
  <div class="thumbs">{thumbs}</div>
  {_fuss(nr, gesamt)}
</div>"""


def _technik(nr, gesamt, ausgaben) -> str:
    zeilen = [
        ("Format", "DIN A5 Hochformat, 148 × 210 mm (Endformat)"),
        ("Beschnitt", "3 mm umlaufend in allen Druckdateien (TrimBox und BleedBox gesetzt)"),
        ("Umfang", f"{INNENSEITEN_SOLL} Innenseiten (durch 4 teilbar) + Umschlag U1/U4"),
        ("Druckstandard", "PDF/X-4, Ausgabebedingung FOGRA39 (ISO Coated v2), Texte und Linien nur Schwarz (K)"),
        ("Coverschwarz", "Tiefschwarz C40 M30 Y30 K100 (200 % Farbauftrag), Schrift weiß ausgespart"),
        ("Auflösung", "Alle Illustrationen als Vektoren; Logo als Original-PNG mit mind. 400 ppi im Druck"),
        ("Schriften", "Cormorant Garamond und Inter (SIL Open Font License), vollständig eingebettet"),
        ("Bindung", "Klebebindung (Softcover) oder Hardcover; Bundsteg innen 19 mm"),
        ("Softcover-Umschlag", f"Montage U4 | Rücken {str(RUECKEN_MM).replace('.', ',')} mm | U1 – Rückenbreite vor Druck mit Druckerei abstimmen"),
        ("Papierempfehlung", "Innen 120 g/m² Naturpapier (gut beschreibbar), Umschlag 300 g/m² matt"),
    ]
    rows = "".join(f"<tr><td>{t(a)}</td><td>{t(b)}</td></tr>" for a, b in zeilen)
    dateien = [
        ("<Ausgabe>/…_Innenteil_Druck.pdf", "Druckdatei Innenteil, PDF/X-4 mit Beschnitt"),
        ("<Ausgabe>/…_Cover_Druck.pdf", "Coverdatei U1 + U4, PDF/X-4 mit Beschnitt"),
        ("<Ausgabe>/…_PEECHO_Buchdatei_A5_46-Seiten.pdf", "Für Peecho: Vorderdeckel + 44 Innenseiten + Rückdeckel, A5 ohne Beschnitt, RGB, PDF/X-4"),
        ("<Ausgabe>/…_Komplett_Ansicht.pdf", "Ganzes Buch zum Ansehen: klickbares Inhaltsverzeichnis, Lesezeichen"),
        ("Produktionsdateien/umschlag/", "Softcover-Umschläge mit Rücken je Ausgabe"),
        ("Produktionsdateien/vorschau/", "Cover in 300 dpi, Seitenübersichten aller Ausgaben"),
        ("Produktionsdateien/illustrationen/", "Alle Sternbild-Illustrationen als SVG"),
        ("Produktionsdateien/quellcode/", "Quellcode und Inhalte – alle Dateien sind reproduzierbar erzeugt"),
    ]
    drows = "".join(f"<tr><td>{t(a)}</td><td>{t(b)}</td></tr>" for a, b in dateien)
    return f"""
<div class="ue">
  <div class="label">Produktion</div>
  <h1 style="margin:1.5mm 0 6mm">Technische Daten &amp; Dateien</h1>
  <div class="spalten">
    <div style="flex:1"><div class="h">Druckspezifikation</div><table>{rows}</table></div>
    <div style="flex:1"><div class="h">Dateien je Ausgabe und Produktionsdateien</div><table>{drows}</table>
      <div style="margin-top:9mm;text-align:center"><img src="{LOGO_SCHWARZ.as_uri()}" style="width:40mm"></div>
    </div>
  </div>
  {_fuss(nr, gesamt)}
</div>"""


def uebersicht_html(ausgaben: list[dict], bilder: dict) -> str:
    gesamt = len(ausgaben) + 3
    body = [_deckblatt(ausgaben), _auf_einen_blick(ausgaben, bilder, 2, gesamt)]
    for i, A in enumerate(ausgaben, 1):
        body.append(_ausgabe_seite(i, A, bilder[A["key"]], i + 2, gesamt))
    body.append(_technik(gesamt, gesamt, ausgaben))
    html = f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">
<title>Erzähl mir deine Geschichte. – Kollektionsübersicht</title>
<meta name="author" content="Lumière &amp; Co. Paris">
<style>{_css()}</style></head><body>{''.join(body)}</body></html>"""
    return bildschirmfarben(html)
