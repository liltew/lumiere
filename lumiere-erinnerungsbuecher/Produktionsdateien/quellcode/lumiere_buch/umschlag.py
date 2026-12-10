"""Umschlag: Vorderseite (U1), Rückseite (U4) und Softcover-Umschlag mit Rücken.

Vorgaben: tiefschwarzer Hintergrund, ausschließlich weiße Schrift, das
originale Logo, dezente Sterne/Sternbilder/Lichtpunkte. Auf der Vorderseite
stehen nur Titel, die Widmung der Ausgabe (z. B. „Für meine Oma“) und das Logo.
"""
from __future__ import annotations

from . import illustrationen as il
from .config import BLEED, LOGO_WEISS, RUECKEN_MM, TRIM_H, TRIM_W, cmyk
from .seiten import t

LOGO_U1_MM = 44.8     # 20 % kleiner als zuvor (56 mm); 900 px / 44,8 mm ≈ 510 dpi
LOGO_U4_MM = 36.0
SEED_UMSCHLAG = 2026

# Gestaltungszonen der Vorderseite (in mm, Koordinaten der Vorderseite)
U1_TITEL_TOP = 88.0
U1_PERSON_TOP = 121.0
U1_LOGO_TOP = 166.0


def _spread_breite(ruecken: float = RUECKEN_MM) -> float:
    return 2 * TRIM_W + ruecken


def umschlag_himmel(ruecken: float = RUECKEN_MM, links: float = 0.0) -> str:
    """Ein durchgehender Sternenhimmel über Rückseite, Rücken und Vorderseite.

    links: x-Position (mm) des Himmels relativ zum Seitenursprung."""
    W = _spread_breite(ruecken) + 2 * BLEED
    H = TRIM_H + 2 * BLEED
    fx = BLEED + TRIM_W + ruecken      # Ursprung Vorderseite im Himmel
    bx = BLEED                         # Ursprung Rückseite im Himmel
    y = BLEED
    aus = [
        # Vorderseite: Titel und Logo frei halten
        (fx + 16, y + U1_TITEL_TOP - 14, fx + TRIM_W - 16, y + U1_PERSON_TOP + 14),
        (fx + 42, y + U1_LOGO_TOP - 6, fx + TRIM_W - 42, y + U1_LOGO_TOP + 18),
        # Rückseite: Textblock und Logo frei halten
        (bx + 14, y + 50, bx + TRIM_W - 14, y + 128),
        (bx + 44, y + 160, bx + TRIM_W - 44, y + 192),
    ]
    sternbilder = [
        ("kassiopeia", fx + 90, y + 20, 36, 0.8),
        ("grosser_wagen", fx + 14, y + 128, 44, 0.7),
        ("kleiner_wagen", bx + 100, y + 14, 30, 0.5),
        ("schwan", bx + 16, y + 132, 30, 0.45),
    ]
    return il.sternenhimmel_svg(W, H, seed=SEED_UMSCHLAG, dichte=0.62, ausschluss=aus, funkeln=9,
                                sternbilder=sternbilder, ox=links - BLEED, oy=-BLEED)


def _himmel_ebene(himmel_links, ruecken):
    if himmel_links is None:
        return ""
    return f'<div class="ebene" style="overflow:visible">{umschlag_himmel(ruecken, links=himmel_links)}</div>'


def u1_inhalt(A: dict, himmel_links: float | None, ruecken: float = RUECKEN_MM) -> str:
    """Inhalt der Vorderseite (Ursprung = Schnittkante oben links)."""
    return f"""
{_himmel_ebene(himmel_links, ruecken)}
<div class="ebene">
  <div style="position:absolute;left:0;right:0;top:{U1_TITEL_TOP - 11}mm;display:flex;justify-content:center">{il.funkel_svg(4.2, 'weiss')}</div>
  <h1 style="position:absolute;left:14mm;right:14mm;top:{U1_TITEL_TOP}mm;text-align:center;font-size:31pt;
             line-height:1.08;font-weight:500;color:{cmyk('weiss')};letter-spacing:0.01em">{A.get("buchtitel", "Erzähl mir<br>deine Geschichte.")}</h1>
  <div style="position:absolute;left:14mm;right:14mm;top:{U1_PERSON_TOP}mm;text-align:center;font-family:Cormorant;
              font-style:italic;font-weight:500;font-size:17pt;line-height:1.2;color:{cmyk('weiss')}">{t(A['fuer'])}</div>
  <div style="position:absolute;left:0;right:0;top:{U1_LOGO_TOP}mm;display:flex;justify-content:center">
    <img src="{LOGO_WEISS.as_uri()}" style="width:{LOGO_U1_MM}mm" alt="Lumière &amp; Co. Paris">
  </div>
</div>"""


def u4_inhalt(A: dict, himmel_links: float | None, ruecken: float = RUECKEN_MM) -> str:
    r = A["rueckseite"]
    zeilen = "".join(f"<p>{t(z)}</p>" for z in r["text"])
    return f"""
{_himmel_ebene(himmel_links, ruecken)}
<div class="ebene">
  <div style="position:absolute;left:0;right:0;top:56mm;display:flex;justify-content:center">{il.funkel_svg(3.4, 'weiss')}</div>
  <div style="position:absolute;left:16mm;right:16mm;top:64mm;text-align:center;font-family:Cormorant;font-style:italic;
              font-weight:400;font-size:13pt;line-height:1.4;color:{cmyk('weiss')}">{zeilen}</div>
  <div style="position:absolute;left:0;right:0;top:106mm;display:flex;justify-content:center">
    {il.trenner_svg(40, farbe_linie='weiss', farbe_stern='weiss', css='opacity:0.7')}</div>
  <div style="position:absolute;left:16mm;right:16mm;top:113mm;text-align:center;font-size:6.4pt;font-weight:400;
              letter-spacing:0.32em;text-transform:uppercase;color:{cmyk('weiss')}">{t(A['ausgabe_label'])}</div>
  <div style="position:absolute;left:16mm;right:16mm;top:119mm;text-align:center;font-size:6.6pt;font-weight:300;
              letter-spacing:0.06em;color:{cmyk('weiss')}">{t(r['zeile'])}</div>
  <div style="position:absolute;left:0;right:0;top:168mm;display:flex;justify-content:center">
    <img src="{LOGO_WEISS.as_uri()}" style="width:{LOGO_U4_MM}mm" alt="Lumière &amp; Co. Paris"></div>
  <div style="position:absolute;left:0;right:0;top:182.5mm;text-align:center;font-size:6pt;font-weight:400;
              letter-spacing:0.3em;color:{cmyk('weiss')}">WWW.LUMIEREUNDCO.COM</div>
</div>"""


def u1_seite(A: dict, ruecken: float = RUECKEN_MM) -> str:
    return f'<div class="seite umschlagseite" data-seite="U1" style="bookmark-level:1;bookmark-label:\'Umschlag vorne\'">{u1_inhalt(A, -(TRIM_W + ruecken), ruecken)}</div>'


def u4_seite(A: dict, ruecken: float = RUECKEN_MM) -> str:
    return f'<div class="seite umschlagseite" data-seite="U4" style="bookmark-level:1;bookmark-label:\'Umschlag hinten\'">{u4_inhalt(A, 0.0, ruecken)}</div>'


def spread_seite(A: dict, ruecken: float = RUECKEN_MM) -> str:
    """Softcover-Umschlag: U4 | Rücken | U1 auf einer Seite."""
    W = _spread_breite(ruecken)
    return f"""
<div class="seite umschlagseite" style="width:{W}mm;height:{TRIM_H}mm" data-seite="Umschlag">
  <div style="position:absolute;left:0;top:0;width:{W}mm;height:{TRIM_H}mm;overflow:visible">{umschlag_himmel(ruecken, 0.0)}</div>
  <div style="position:absolute;left:0;top:0;width:{TRIM_W}mm;height:{TRIM_H}mm">{u4_inhalt(A, None, ruecken)}</div>
  <div style="position:absolute;left:{TRIM_W + ruecken}mm;top:0;width:{TRIM_W}mm;height:{TRIM_H}mm">{u1_inhalt(A, None, ruecken)}</div>
</div>"""
