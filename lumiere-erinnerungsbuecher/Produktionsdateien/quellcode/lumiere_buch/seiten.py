"""Seitenvorlagen der Innenseiten.

Jede Vorlage erzeugt genau EINE Buchseite (148 × 210 mm). Die Seitenzahlen
werden vorab berechnet (buch.py) und in der Qualitätskontrolle gegen das
fertige PDF geprüft.
"""
from __future__ import annotations

import html
import math
from dataclasses import dataclass, field

from . import illustrationen as il
from .config import LOGO_SCHWARZ, M_AUSSEN, M_INNEN, TRIM_H, TRIM_W, cmyk
from .stil import ZEILE

ROEMISCH = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def t(s: str) -> str:
    """Text sicher in HTML einsetzen; Zeilenumbruch mit \\n."""
    return html.escape(s, quote=False).replace("\n", "<br>")


def attr(s: str) -> str:
    return html.escape(s, quote=True)


@dataclass
class Seite:
    typ: str
    daten: dict = field(default_factory=dict)
    nr: int = 0
    kapitel: dict | None = None
    kopf: str | None = None
    anker: str | None = None
    lesezeichen: str | None = None
    lesezeichen_ebene: int = 1


@dataclass
class Modus:
    links: bool = True        # klickbare Verweise (nur Ansichts-PDF, nicht im Druck-PDF/X)
    druck: bool = True


# --------------------------------------------------------------------------
# Bausteine
# --------------------------------------------------------------------------

def linien(n: int | None = None, fuell: bool = False, extra: str = "") -> str:
    if fuell:
        return f'<div class="linien fuell" style="{extra}">' + "<i></i>" * 40 + "</div>"
    return f'<div class="linien" style="height:{n * ZEILE:.2f}mm;{extra}">' + "<i></i>" * n + "</div>"


def feld(label: str, breite: str | None = None) -> str:
    st = f' style="width:{breite}"' if breite else ""
    return f'<div class="feld"{st}><span class="lbl">{t(label)}</span><span class="ln"></span></div>'


def stern(g=2.6, farbe="gold"):
    return il.funkel_svg(g, farbe)


def titelblock(label: str | None, titel: str, unterzeile: str | None = None, motiv: str | None = None,
               motiv_breite: float = 20, ebene: str = "h2", trenner: bool = False) -> str:
    out = ['<div class="titelblock">']
    if motiv:
        out.append(f'<div style="display:flex;justify-content:center;margin-bottom:2.5mm">'
                   f'{il.motiv_svg(motiv, motiv_breite, "hell")}</div>')
    if label:
        out.append(f'<div class="label">{t(label)}</div>')
    out.append(f"<{ebene}>{t(titel)}</{ebene}>")
    if trenner:
        out.append(il.trenner_svg(40))
    if unterzeile:
        out.append(f'<p class="unterzeile">{t(unterzeile)}</p>')
    out.append("</div>")
    return "".join(out)


def foto(w: float, h: float, text: str = "Platz für ein Foto") -> str:
    return (f'<div class="foto" style="width:{w}mm;height:{h}mm"><span>{t(text)}</span>'
            '<b class="ecke e1"></b><b class="ecke e2"></b><b class="ecke e3"></b><b class="ecke e4"></b></div>')


def rahmen(s: Seite, inhalt: str, *, klasse: str = "", folio: bool = True, kopf: bool = True,
           dunkel: bool = False, stil: str = "") -> str:
    seite_cls = "recto" if s.nr % 2 == 1 else "verso"
    cls = f"seite {seite_cls} {klasse}".strip() + (" dunkel" if dunkel else "")
    styles = [stil] if stil else []
    if s.lesezeichen:
        lab = s.lesezeichen.replace("'", "’")
        styles.append(f"bookmark-level:{s.lesezeichen_ebene};bookmark-label:'{lab}'")
    st = f' style="{";".join(styles)}"' if styles else ""
    idattr = f' id="{s.anker}"' if s.anker else ""
    kopfhtml = ""
    if kopf and s.kopf:
        kopfhtml = f'<div class="kopf">{stern(1.9)}{t(s.kopf)}{stern(1.9)}</div>'
    foliohtml = f'<div class="folio"><i></i>{s.nr}<i></i></div>' if folio else ""
    return f'<div class="{cls}"{idattr}{st} data-seite="{s.nr}">{kopfhtml}{inhalt}{foliohtml}</div>'


# --------------------------------------------------------------------------
# Vorspann
# --------------------------------------------------------------------------

def p_titel(s, A, M):
    logo_b = 40
    inhalt = f"""
<div class="doppelrahmen"></div>
<div class="ebene">
  <div style="position:absolute;left:0;right:0;top:34mm;display:flex;justify-content:center">{il.motiv_svg('kassiopeia', 30, 'hell')}</div>
  <div style="position:absolute;left:18mm;right:18mm;top:66mm;text-align:center">
    <h1 style="font-size:30pt;line-height:1.06">{A.get("buchtitel", "Erzähl mir<br>deine Geschichte.")}</h1>
    {il.trenner_svg(44, css='margin:6mm auto 0')}
    <p class="unterzeile" style="font-size:15pt;margin-top:5mm;color:{cmyk('tinte')}">{t(A['fuer'])}</p>
  </div>
  <div style="position:absolute;left:0;right:0;top:162mm;display:flex;justify-content:center">
    <img src="{LOGO_SCHWARZ.as_uri()}" style="width:{logo_b}mm" alt="Lumière &amp; Co. Paris">
  </div>
</div>"""
    return rahmen(s, inhalt, folio=False, kopf=False)


def p_widmung(s, A, M):
    d = s.daten
    felder = "".join(feld(x) for x in d.get("felder", ["Für", "Von", "Am", "Zu diesem Anlass"]))
    inhalt = f"""
{titelblock(d.get('label', 'Widmung'), d.get('titel', 'Für dich'), d.get('unterzeile'), motiv=d.get('motiv', 'herz'), motiv_breite=22)}
<div style="margin-top:2mm">{felder}</div>
<div class="frage" style="margin-top:9mm">
  <h3>{stern()}{t(d.get('frage', 'Warum ich dir dieses Buch schenke'))}</h3>
  {linien(fuell=True)}
</div>"""
    return rahmen(s, inhalt, folio=False, kopf=False)


def p_einleitung(s, A, M):
    d = s.daten
    absaetze = "".join(f"<p>{t(x)}</p>" for x in d["text"])
    tipps = "".join(
        f'<div style="display:flex;gap:2.6mm;margin-top:2.2mm"><div style="padding-top:0.9mm">{stern(2.2)}</div>'
        f'<p class="klein" style="font-size:7.9pt;color:{cmyk("tinte")}">{t(x)}</p></div>' for x in d["tipps"])
    inhalt = f"""
{titelblock('Einleitung', d.get('titel', 'Bevor du beginnst'), motiv='buch', motiv_breite=22)}
<div class="text">{absaetze}</div>
<div style="margin-top:6mm;padding-top:4mm;border-top:0.3pt solid {cmyk('haarlinie')}">
  <div class="label" style="margin-bottom:1mm">{t(d.get("tipps_titel", "So entsteht dein Buch"))}</div>{tipps}
</div>"""
    return rahmen(s, inhalt)


def p_inhalt(s, A, M):
    rows = []
    for e in s.daten["eintraege"]:
        nr = stern(2.4) if e["nr"] == "*" else t(e["nr"])
        inner = (f'<span class="nr">{nr}</span><span class="t">{t(e["titel"])}'
                 f'{"<small>" + t(e["sub"]) + "</small>" if e.get("sub") else ""}</span>'
                 f'<span class="s">{e["seite"]}</span>')
        if M.links:
            rows.append(f'<a href="#{e["anker"]}">{inner}</a>')
        else:
            rows.append(f'<div class="eintrag">{inner}</div>')
    inhalt = f"""
{titelblock('Inhalt', A.get('inhalt_titel', 'Was dich erwartet'), motiv='kompass', motiv_breite=14)}
<div class="toc">{''.join(rows)}</div>"""
    return rahmen(s, inhalt, stil="display:block")


def p_steckbrief(s, A, M):
    d = s.daten
    f1, f2 = d.get("fotos", ["Damals", "Heute"])
    felder = "".join(feld(x) for x in d["felder"])
    inhalt = f"""
{titelblock(d.get('label', 'Steckbrief'), d['titel'], d.get('unterzeile'))}
<div style="position:relative;height:51mm;margin-bottom:2mm">
  <div style="position:absolute;left:0;top:0;width:53mm">{foto(53, 42, 'Foto')}<p class="unterschrift" style="text-align:center;margin-top:1.4mm">{t(f1)}</p></div>
  <div style="position:absolute;right:0;top:0;width:53mm">{foto(53, 42, 'Foto')}<p class="unterschrift" style="text-align:center;margin-top:1.4mm">{t(f2)}</p></div>
</div>
<div>{felder}</div>"""
    return rahmen(s, inhalt)


# --------------------------------------------------------------------------
# Kapitel
# --------------------------------------------------------------------------

def p_auftakt(s, A, M):
    k = s.kapitel
    seed = A["seed"] * 100 + k["nr"]
    himmel = il.sternenhimmel_svg(
        TRIM_W, TRIM_H, seed=seed, dichte=0.62, funkeln=4,
        ausschluss=[(TRIM_W / 2, 66, 41, 37, "e"), (16, 112, TRIM_W - 16, 172)],
    )
    inhalt = f"""
<div class="ebene">{himmel}</div>
<div class="motivbox">{il.motiv_svg(k['motiv'], 64, 'dunkel_gold')}</div>
<div class="unten">
  <div class="label">Kapitel {ROEMISCH[k['nr']]}</div>
  <h1>{t(k['titel'])}</h1>
  {il.trenner_svg(40, farbe_linie='weiss', farbe_stern='gold_hell', css='opacity:0.8')}
  <p class="unterzeile">{t(k['zeile'])}</p>
</div>"""
    return rahmen(s, inhalt, klasse="auftakt", folio=False, kopf=False, dunkel=True)


def _frage_html(q: dict, extra_style: str = "") -> str:
    g = q.get("g", 1)
    hint = f'<p class="hinweis">{t(q["h"])}</p>' if q.get("h") else ""
    return (f'<div class="frage" style="flex-grow:{g};{extra_style}"><h3>{stern()}{t(q["f"])}</h3>{hint}'
            f'{linien(fuell=True)}</div>')


def p_fragen(s, A, M):
    blocks = "".join(_frage_html(q) for q in s.daten["fragen"])
    return rahmen(s, f'<div class="fragen">{blocks}</div>')


def p_frage_gross(s, A, M):
    """Eine große Frage mit viel Schreibraum und Motiv."""
    d = s.daten
    hint = f'<p class="unterzeile" style="margin-top:2mm">{t(d["h"])}</p>' if d.get("h") else ""
    zusatz = ""
    if d.get("felder"):
        zusatz = '<div class="felder2" style="margin:3mm 0 1mm">' + "".join(
            f"<div>{feld(x)}</div>" for x in d["felder"]) + "</div>"
    inhalt = f"""
<div class="titelblock" style="margin-bottom:3mm">
  <div style="display:flex;justify-content:center;margin-bottom:2.5mm">{il.motiv_svg(d.get('motiv', 'mond'), 22, 'hell')}</div>
  {'<div class="label">' + t(d['label']) + '</div>' if d.get('label') else ''}
  <h2 style="font-size:19pt">{t(d['titel'])}</h2>{hint}
</div>
{zusatz}
<div class="frage">{linien(fuell=True)}</div>"""
    return rahmen(s, inhalt)


# --------------------------------------------------------------------------
# Kreative Seiten
# --------------------------------------------------------------------------

def _kreativ_kopf(d, motiv_default=None, breite=18, mb="5mm"):
    m = d.get("motiv", motiv_default)
    return (f'<div class="titelblock" style="margin-bottom:{mb}">'
            + (f'<div style="display:flex;justify-content:center;margin-bottom:2.2mm">{il.motiv_svg(m, breite, "hell")}</div>' if m else "")
            + (f'<div class="label">{t(d["label"])}</div>' if d.get("label") else "")
            + f'<h2 style="font-size:{d.get("groesse", 19)}pt">{t(d["titel"])}</h2>'
            + (f'<p class="unterzeile">{t(d["unterzeile"])}</p>' if d.get("unterzeile") else "")
            + "</div>")


def p_nummern(s, A, M):
    """Nummerierte Liste, z. B. „Drei Dinge, die mich glücklich machen“."""
    d = s.daten
    punkte = []
    for i, item in enumerate(d["punkte"], 1):
        label = f'<p class="satz" style="margin:0 0 0.5mm">{t(item)}</p>' if item else ""
        punkte.append(f'<div class="punkt"><div class="zahl">{i}</div><div class="koerper">{label}{linien(fuell=True)}</div></div>')
    inhalt = _kreativ_kopf(d, "sonne") + f'<div class="nummern">{"".join(punkte)}</div>'
    return rahmen(s, inhalt)


def p_satzanfaenge(s, A, M):
    d = s.daten
    n = len(d["saetze"])
    zeilen = d.get("zeilen", 2)
    items = "".join(
        f'<div style="margin-bottom:2.4mm"><p class="satz">{stern(2.2, "gold")} {t(x)}</p>{linien(zeilen)}</div>'
        for x in d["saetze"])
    inhalt = _kreativ_kopf(d, "schluessel") + f"<div>{items}</div>"
    return rahmen(s, inhalt)


def p_damals_heute(s, A, M):
    d = s.daten
    sp = d.get("spalten", ["Damals", "Heute"])
    rows = "".join(
        f'<div class="z" style="height:{d.get("zeilenhoehe", 13.2)}mm"><div class="l" style="width:38mm">{t(x)}</div>'
        f'<div class="w" style="flex:1"></div><div class="w" style="flex:1"></div></div>' for x in d["zeilen"])
    inhalt = _kreativ_kopf(d, "uhr") + f"""
<div class="tabelle">
  <div class="kopfz"><div style="width:38mm"></div><div style="flex:1;padding-left:2.4mm">{t(sp[0])}</div><div style="flex:1;padding-left:2.4mm">{t(sp[1])}</div></div>
  {rows}
</div>"""
    return rahmen(s, inhalt)


def p_eintraege(s, A, M):
    """Liste kurzer Einträge mit eigener Überschrift (z. B. „Meine ersten Male“)."""
    d = s.daten
    zeilen = d.get("zeilen", 2)
    mit_jahr = d.get("jahr", True)
    items = []
    for x in d["eintraege"]:
        jahr = (f'<span style="font-family:InterL;font-size:6.2pt;letter-spacing:0.22em;text-transform:uppercase;'
                f'color:{cmyk("grau")};white-space:nowrap">{t(d.get("jahr_label", "Jahr"))} ______</span>') if mit_jahr else ""
        items.append(f'<div style="margin-bottom:2.2mm"><div style="display:flex;justify-content:space-between;align-items:baseline">'
                     f'<p class="satz">{stern(2.2)} {t(x)}</p>{jahr}</div>{linien(zeilen)}</div>')
    inhalt = _kreativ_kopf(d, d.get("motiv")) + "".join(items)
    return rahmen(s, inhalt)


def p_moment(s, A, M):
    d = s.daten
    felder = d.get("felder", ["Wann", "Wo", "Wer war dabei"])
    f = "".join(feld(x) for x in felder)
    inhalt = _kreativ_kopf(d, "mond", breite=22) + f'<div style="margin-bottom:3mm">{f}</div>' + \
        f'<div class="frage"><p class="hinweis" style="padding-left:0">{t(d.get("h", "Erzähl, so genau du kannst – was du gesehen, gehört und gefühlt hast."))}</p>{linien(fuell=True)}</div>'
    return rahmen(s, inhalt)


def p_glas(s, A, M):
    d = s.daten
    W = 96.0
    m = il.motiv_svg("glas", W, "hell")
    # Schreiblinien im Glas (Rasterkoordinaten 21–79 / 38–90 → mm)
    sc = W / 100
    lines = []
    y = 40.5
    while y < 89:
        lines.append(f'<div style="position:absolute;left:{25 * sc:.2f}mm;width:{50 * sc:.2f}mm;top:{y * sc:.2f}mm;'
                     f'border-bottom:0.45pt solid {cmyk("linie")}"></div>')
        y += ZEILE / sc
    funken = "".join(
        f'<div style="position:absolute;left:{x * sc:.2f}mm;top:{yy * sc:.2f}mm">{il.funkel_svg(g, "gold")}</div>'
        for x, yy, g in [(70, 31, 2.4), (28, 31, 1.6), (74, 92, 1.8), (22, 92, 1.4)])
    inhalt = _kreativ_kopf(d, None, mb="3mm") + f"""
<div style="position:relative;width:{W}mm;height:{W}mm;margin:0 auto">{m}{''.join(lines)}{funken}</div>"""
    return rahmen(s, inhalt)


def p_sternbild_menschen(s, A, M):
    """„Die Sterne meines Lebens“: Menschen als Sterne eines eigenen Sternbilds."""
    d = s.daten
    W, Hh = 114.0, 128.0
    knoten = [(57, 56, True), (22, 20, False), (88, 16, False), (104, 62, False), (84, 108, False),
              (30, 112, False), (10, 66, False)]
    kanten = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 6), (2, 3), (4, 5)]
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{Hh}mm" viewBox="0 0 {W} {Hh}">',
           f'<g stroke="{cmyk("grau")}" stroke-width="0.2" stroke-dasharray="0.6 1.2" stroke-linecap="round">']
    for a, b in kanten:
        svg.append(f'<path d="M{knoten[a][0]},{knoten[a][1]} L{knoten[b][0]},{knoten[b][1]}"/>')
    svg.append("</g>")
    for x, y, g in knoten:
        svg.append(f'<path d="{il.sparkle_path(x, y, 4.4 if g else 2.8)}" fill="{cmyk("gold")}"/>')
    svg.append("</svg>")
    labels = []
    for i, (x, y, g) in enumerate(knoten):
        if g:
            labels.append(f'<div style="position:absolute;left:{x - 14}mm;top:{y + 5.5}mm;width:28mm;text-align:center" '
                          f'class="unterschrift">{t(d.get("mitte", "Ich"))}</div>')
            continue
        lx = min(max(x - 17, 0), W - 34)
        labels.append(f'<div style="position:absolute;left:{lx}mm;top:{y + 4.2}mm;width:34mm">'
                      f'<div style="border-bottom:0.45pt solid {cmyk("linie")};height:6.2mm"></div>'
                      f'<div style="border-bottom:0.45pt solid {cmyk("haarlinie")};height:5.6mm"></div></div>')
    inhalt = _kreativ_kopf(d, None, mb="2mm") + \
        f'<div style="position:relative;width:{W}mm;height:{Hh}mm">{"".join(svg)}{"".join(labels)}</div>' + \
        f'<p class="klein" style="text-align:center;margin-top:auto">{t(d.get("fuss", "Schreib zu jedem Stern einen Namen – und darunter, warum dieser Mensch dein Leben heller macht."))}</p>'
    return rahmen(s, inhalt)


def p_stammbaum(s, A, M):
    """Familien-Sternbild (Stammbaum) mit bis zu vier Generationen.

    Aufbau je Generation: Sterne – Namenslinien – Bezeichnung. Die
    Verbindungen verlaufen als Klammer (senkrecht – waagerecht – senkrecht),
    damit sie keine Beschriftung kreuzen."""
    d = s.daten
    W, Hh = 114.0, 140.0
    ebenen = d["ebenen"]           # [(Bezeichnung, Anzahl), ...] von oben nach unten
    n_e = len(ebenen)
    schritt = (Hh - 22) / (n_e - 1)
    ys = [5 + i * schritt for i in range(n_e)]
    pos = [[(W * (j + 0.5) / n, y) for j in range(n)] for (_, n), y in zip(ebenen, ys)]
    grau = cmyk("grau")
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{Hh}mm" viewBox="0 0 {W} {Hh}">',
           f'<g stroke="{grau}" stroke-width="0.2" stroke-linecap="round" fill="none">']
    for i in range(n_e):
        lvl = pos[i]
        if len(lvl) == 2 and i < n_e - 1:
            svg.append(f'<path d="M{lvl[0][0] + 3.6},{lvl[0][1]} L{lvl[1][0] - 3.6},{lvl[1][1]}" stroke-dasharray="0.6 1.2"/>')
        if i == n_e - 1:
            continue
        unten = pos[i + 1]
        mx = sum(p[0] for p in lvl) / len(lvl)
        y_start = lvl[0][1] + 15.5           # unter Namenslinie und Bezeichnung
        y_bar = unten[0][1] - 7.0
        y_end = unten[0][1] - 3.6
        svg.append(f'<path d="M{mx},{y_start} L{mx},{y_bar}"/>')
        x0, x1 = min(p[0] for p in unten), max(p[0] for p in unten)
        svg.append(f'<path d="M{x0},{y_bar} L{x1},{y_bar}"/>')
        for x, _ in unten:
            svg.append(f'<path d="M{x},{y_bar} L{x},{y_end}"/>')
    svg.append("</g>")
    for lvl in pos:
        for x, y in lvl:
            svg.append(f'<path d="{il.sparkle_path(x, y, 2.9)}" fill="{cmyk("gold")}"/>')
    svg.append("</svg>")
    labels = []
    for (name, n), lvl in zip(ebenen, pos):
        bw = min(30, W / n - 2.6)
        for x, y in lvl:
            labels.append(f'<div style="position:absolute;left:{x - bw / 2:.2f}mm;top:{y + 3.2:.2f}mm;width:{bw:.2f}mm;'
                          f'height:5.6mm;border-bottom:0.45pt solid {cmyk("linie")}"></div>')
        labels.append(f'<div class="label" style="position:absolute;left:0;right:0;top:{lvl[0][1] + 10.2:.2f}mm;'
                      f'text-align:center;font-size:5.6pt;line-height:1;color:{grau}">{t(name)}</div>')
    inhalt = _kreativ_kopf(d, None, mb="3mm") + \
        f'<div style="position:relative;width:{W}mm;height:{Hh}mm;margin-top:2mm">{"".join(svg)}{"".join(labels)}</div>'
    return rahmen(s, inhalt)


def p_rezept(s, A, M):
    d = s.daten
    inhalt = _kreativ_kopf(d, "teekanne", breite=18, mb="3mm") + f"""
{feld('Name des Gerichts')}
<div class="felder2">{''.join('<div>' + feld(x) + '</div>' for x in d.get('felder', ['Stammt von', 'Für … Personen']))}</div>
<div class="reihe" style="margin-top:5mm;flex:1 1 auto;min-height:0">
  <div class="spalte" style="flex:0 0 40mm"><div class="label">Zutaten</div>{linien(fuell=True)}</div>
  <div class="spalte"><div class="label">So wird’s gemacht</div>{linien(fuell=True)}</div>
</div>
<div style="margin-top:3mm"><p class="satz">{stern(2.2)} {t(d.get('geheimnis', 'Das kleine Geheimnis dabei:'))}</p>{linien(2)}</div>"""
    return rahmen(s, inhalt)


def p_karten(s, A, M):
    """Themenkarten, z. B. Lebensweisheiten: ÜBER DIE LIEBE / … mit Schreibraum."""
    d = s.daten
    karten = "".join(
        f'<div class="box" style="flex:1 1 0;display:flex;flex-direction:column;min-height:0;margin-top:3mm">'
        f'<span class="label">{t(x)}</span>{linien(fuell=True, extra="margin-top:0")}</div>' for x in d["karten"])
    inhalt = _kreativ_kopf(d, "buch", mb="1mm") + f'<div style="flex:1 1 auto;display:flex;flex-direction:column;min-height:0">{karten}</div>'
    return rahmen(s, inhalt)


def p_raster(s, A, M):
    """Lieblingsdinge u. ä.: Raster aus Kästchen mit Überschrift."""
    d = s.daten
    felder = d["felder"]
    zeilen = math.ceil(len(felder) / 2)
    boxes = []
    for x in felder:
        boxes.append(f'<div class="box" style="width:55mm;height:{d.get("hoehe", 31)}mm;margin-bottom:4mm">'
                     f'<span class="label">{t(x)}</span>{linien(2)}</div>')
    rows = []
    for i in range(zeilen):
        rows.append(f'<div style="display:flex;justify-content:space-between">{"".join(boxes[2 * i:2 * i + 2])}</div>')
    inhalt = _kreativ_kopf(d, d.get("motiv", "sonne")) + "".join(rows)
    return rahmen(s, inhalt)


def p_dies_oder_das(s, A, M):
    d = s.daten
    rows = "".join(
        f'<div class="z"><div class="a">{t(a)}</div><div class="k"><span class="kreis"></span><span class="kreis"></span></div>'
        f'<div class="b">{t(b)}</div></div>' for a, b in d["paare"])
    inhalt = _kreativ_kopf(d, "doppelstern") + f'<div class="oder">{rows}</div>' + \
        f'<p class="klein" style="text-align:center;margin-top:4mm">{t(d.get("fuss", "Kreuze an, was eher zu dir passt – und erzähl, wenn dir dabei eine Geschichte einfällt."))}</p>'
    return rahmen(s, inhalt)


def p_skala(s, A, M):
    d = s.daten
    kreise = "".join('<span class="kreis" style="width:3.4mm;height:3.4mm"></span>' for _ in range(5))
    rows = "".join(
        f'<div class="z"><div class="a">{t(a)}</div><div class="k">{kreise}</div><div class="b">{t(b)}</div></div>'
        for a, b in d["paare"])
    inhalt = _kreativ_kopf(d, d.get("motiv", "kompass")) + f'<div class="skala">{rows}</div>' + \
        f'<p class="klein" style="text-align:center;margin-top:4mm">{t(d.get("fuss", "Markiere auf jeder Linie, wo du dich siehst."))}</p>'
    return rahmen(s, inhalt)


def p_zeitleiste(s, A, M):
    d = s.daten
    st = "".join(
        f'<div class="station">{il.funkel_svg(3.2, "gold", klasse="funkel")}'
        f'<div style="display:flex;justify-content:space-between;align-items:baseline">'
        f'<p class="satz" style="margin-top:0">{t(x)}</p>'
        f'<span style="font-size:6.2pt;letter-spacing:0.22em;text-transform:uppercase;color:{cmyk("grau")}">{t(d.get("jahr_label", "Jahr"))} ______</span></div>'
        f'{linien(fuell=True, extra="margin-top:0")}</div>' for x in d["stationen"])
    inhalt = _kreativ_kopf(d, "kompass", mb="4mm") + f'<div class="zeitleiste">{st}</div>'
    return rahmen(s, inhalt)


def p_orte(s, A, M):
    d = s.daten
    items = "".join(
        f'<div style="display:flex;gap:3mm;flex:1 1 0;min-height:0;margin-top:2mm">'
        f'<div style="padding-top:1mm">{il.motiv_svg("pin", 8, "hell")}</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;min-height:0">{feld(x)}{linien(fuell=True, extra="margin-top:0")}</div></div>'
        for x in d["orte"])
    inhalt = _kreativ_kopf(d, "koffer") + f'<div style="flex:1 1 auto;display:flex;flex-direction:column;min-height:0">{items}</div>'
    return rahmen(s, inhalt)


def p_jahreszeiten(s, A, M):
    d = s.daten
    zeiten = d.get("zeiten", [("Frühling", "blume"), ("Sommer", "sonne"), ("Herbst", "blatt"), ("Winter", "schneeflocke")])
    boxen = []
    for name, motiv in zeiten:
        boxen.append(f'<div class="box" style="width:55mm;height:70mm;display:flex;flex-direction:column">'
                     f'<div style="display:flex;align-items:center;gap:2mm">{il.motiv_svg(motiv, 9, "hell")}'
                     f'<span class="label" style="margin:0">{t(name)}</span></div>{linien(fuell=True)}</div>')
    inhalt = _kreativ_kopf(d, None) + \
        f'<div style="display:flex;justify-content:space-between;margin-bottom:4mm">{boxen[0]}{boxen[1]}</div>' + \
        f'<div style="display:flex;justify-content:space-between">{boxen[2]}{boxen[3]}</div>'
    return rahmen(s, inhalt)


def p_checkliste(s, A, M):
    d = s.daten
    vor = d.get("vorschlaege", [])
    leer = d.get("leer", 6)
    rows = []
    for x in vor:
        rows.append(f'<div style="display:flex;align-items:flex-end;gap:3mm;height:{ZEILE}mm;border-bottom:0.45pt solid {cmyk("linie")}">'
                    f'<span class="kasten" style="margin-bottom:1.3mm"></span><span class="satz" style="margin:0 0 1.1mm;font-size:11.8pt">{t(x)}</span></div>')
    for _ in range(leer):
        rows.append(f'<div style="display:flex;align-items:flex-end;gap:3mm;height:{ZEILE}mm;border-bottom:0.45pt solid {cmyk("linie")}">'
                    f'<span class="kasten" style="margin-bottom:1.3mm"></span></div>')
    inhalt = _kreativ_kopf(d, d.get("motiv", "ballon")) + "".join(rows)
    return rahmen(s, inhalt)


def p_wer_von_uns(s, A, M):
    d = s.daten
    a, b = d.get("spalten", ["ich", "du"])
    # Leere Spaltenüberschrift = Schreiblinie, z. B. für Initialen
    leer_kopf = f'<span style="display:inline-block;width:9mm;border-bottom:0.45pt solid {cmyk("linie")};height:3.4mm"></span>'
    rows = "".join(
        f'<div style="display:flex;align-items:center;height:9.4mm;border-bottom:0.3pt solid {cmyk("haarlinie")}">'
        f'<span class="satz" style="flex:1;margin:0">… {t(x)}</span>'
        f'<span style="width:13mm;text-align:center"><span class="kreis"></span></span>'
        f'<span style="width:13mm;text-align:center"><span class="kreis"></span></span></div>' for x in d["fragen"])
    # Freie Zeilen für eigene Fragen
    rows += "".join(
        f'<div style="display:flex;align-items:flex-end;height:9.4mm;border-bottom:0.3pt solid {cmyk("haarlinie")}">'
        f'<span class="satz" style="margin:0 0 1.6mm;width:5mm">…</span>'
        f'<span style="flex:1;margin:0 4mm 2mm 0;border-bottom:0.45pt solid {cmyk("linie")}"></span>'
        f'<span style="width:13mm;text-align:center;padding-bottom:1.6mm"><span class="kreis"></span></span>'
        f'<span style="width:13mm;text-align:center;padding-bottom:1.6mm"><span class="kreis"></span></span></div>'
        for _ in range(d.get("leer", 2)))
    inhalt = _kreativ_kopf(d, "zwillinge") + f"""
<div style="display:flex;padding-bottom:1mm;border-bottom:0.45pt solid {cmyk('gold')}">
  <span class="label" style="flex:1">Wer von uns …</span><span class="label" style="width:13mm;text-align:center;letter-spacing:0.15em">{t(a) if a else leer_kopf}</span><span class="label" style="width:13mm;text-align:center;letter-spacing:0.15em">{t(b) if b else leer_kopf}</span>
</div>{rows}"""
    return rahmen(s, inhalt)


def p_felder(s, A, M):
    """Seite aus beschrifteten Feldern (z. B. „Wir in Zahlen“, Haustier-Steckbrief ohne Fotos)."""
    d = s.daten
    f = "".join(feld(x) for x in d["felder"])
    zusatz = ""
    if d.get("frage"):
        zusatz = f'<div class="frage" style="margin-top:5mm"><h3>{stern()}{t(d["frage"])}</h3>{linien(fuell=True)}</div>'
    inhalt = _kreativ_kopf(d, d.get("motiv")) + f"<div>{f}</div>{zusatz}"
    return rahmen(s, inhalt)


def p_abdruck(s, A, M):
    d = s.daten
    inhalt = _kreativ_kopf(d, "pfote", breite=16, mb="4mm") + f"""
<div style="display:flex;justify-content:center">{foto(96, 82, d.get('platz', 'Platz für den Abdruck'))}</div>
<div class="felder2" style="margin-top:5mm"><div>{feld('Datum')}</div><div>{feld('Alter')}</div></div>
{feld('Gewicht & Größe')}
<p class="klein" style="margin-top:4mm;text-align:center">{t(d.get('hinweis', ''))}</p>
<div class="frage" style="margin-top:3mm"><h3>{stern()}{t(d.get('frage', 'Was ich dabei gedacht habe'))}</h3>{linien(fuell=True)}</div>"""
    return rahmen(s, inhalt)


def p_tageslauf(s, A, M):
    d = s.daten
    zeiten = d["zeiten"]
    items = "".join(
        f'<div style="display:flex;gap:3mm;flex:1 1 0;min-height:0;margin-top:1.6mm">'
        f'<div style="width:9mm;padding-top:1mm">{il.motiv_svg(mo, 8, "hell")}</div>'
        f'<div style="flex:1;display:flex;flex-direction:column;min-height:0"><p class="satz" style="margin:0">{t(x)}</p>'
        f'{linien(fuell=True, extra="margin-top:0")}</div></div>' for x, mo in zeiten)
    inhalt = _kreativ_kopf(d, None) + f'<div style="flex:1 1 auto;display:flex;flex-direction:column;min-height:0">{items}</div>'
    return rahmen(s, inhalt)


def p_zwei_spalten(s, A, M):
    d = s.daten
    a, b = d["spalten"]
    inhalt = _kreativ_kopf(d, d.get("motiv")) + f"""
<table class="spaltenkopf"><tr><td>{t(a)}</td><td style="width:6mm;border:none"></td><td>{t(b)}</td></tr></table>
<div class="reihe" style="flex:1 1 auto;min-height:0">
  <div class="spalte">{linien(fuell=True, extra='margin-top:0')}</div>
  <div class="spalte">{linien(fuell=True, extra='margin-top:0')}</div>
</div>
{('<div style="margin-top:4mm"><p class="satz">' + stern(2.2) + ' ' + t(d['unten']) + '</p>' + linien(3) + '</div>') if d.get('unten') else ''}"""
    return rahmen(s, inhalt)


# --------------------------------------------------------------------------
# Album, Briefe, Nachdenken, Schluss
# --------------------------------------------------------------------------

def p_foto1(s, A, M):
    d = s.daten
    inhalt = _kreativ_kopf(d, None, mb="4mm") + f"""
<div style="display:flex;justify-content:center">{foto(110, 104)}</div>
<div style="margin-top:4mm">{feld('Wann & wo')}{feld(d.get('feld2', 'Wer ist zu sehen'))}</div>
<div class="frage" style="margin-top:2.5mm"><p class="satz" style="margin:0">{stern(2.2)} {t(d.get('frage', 'Warum gerade dieses Bild?'))}</p>{linien(fuell=True, extra='margin-top:0')}</div>"""
    return rahmen(s, inhalt)


def p_foto2(s, A, M):
    d = s.daten
    caps = d.get("titel_fotos", ["", ""])
    blocks = []
    for c in caps:
        blocks.append(f'<div style="display:flex;gap:4mm;align-items:stretch;flex:1 1 0;min-height:0">'
                      f'{foto(66, 62)}<div style="flex:1;display:flex;flex-direction:column">'
                      f'<p class="satz" style="margin:0 0 1mm">{t(c)}</p>{linien(fuell=True, extra="margin-top:0")}</div></div>')
    inhalt = _kreativ_kopf(d, None, mb="4mm") + \
        f'<div style="flex:1 1 auto;display:flex;flex-direction:column;gap:6mm;min-height:0">{blocks[0]}<div style="height:6mm"></div>{blocks[1]}</div>'
    return rahmen(s, inhalt)


def p_foto4(s, A, M):
    d = s.daten
    def pol():
        return (f'<div class="polaroid" style="width:53mm"><div style="display:flex;justify-content:center">{foto(47.8, 47, "Foto")}</div>'
                f'<div style="height:11mm;border-bottom:0.45pt solid {cmyk("linie")};margin:0 1mm"></div><div style="height:3mm"></div></div>')
    inhalt = _kreativ_kopf(d, None, mb="4mm") + f"""
<div style="display:flex;justify-content:space-between">{pol()}{pol()}</div>
<div style="display:flex;justify-content:space-between;margin-top:6mm">{pol()}{pol()}</div>
<p class="klein" style="text-align:center;margin-top:5mm">{t(d.get('fuss', 'Schreib unter jedes Bild einen Namen, ein Datum oder ein Wort, das bleibt.'))}</p>"""
    return rahmen(s, inhalt)


def p_brief(s, A, M):
    d = s.daten
    inhalt = f"""
<div class="titelblock" style="margin-bottom:4mm">
  <div style="display:flex;justify-content:center;margin-bottom:2.4mm">{il.motiv_svg(d.get('motiv', 'umschlag'), 20, 'hell')}</div>
  <div class="label">{t(d.get('label', 'Ein Brief'))}</div>
  <h2 style="font-size:19pt">{t(d['titel'])}</h2>
  {'<p class="unterzeile">' + t(d['unterzeile']) + '</p>' if d.get('unterzeile') else ''}
</div>
<div class="feld" style="width:72mm"><span class="lbl" style="font-size:13pt;color:{cmyk('tinte')}">{t(d.get('anrede', 'Liebe/r'))}</span><span class="ln"></span><span class="lbl" style="padding:0 0 1.1mm 0.6mm;font-size:13pt">,</span></div>
<div class="frage">{linien(fuell=True)}</div>
<div style="display:flex;justify-content:flex-end;margin-top:3mm"><div style="width:62mm">{feld(d.get('gruss', 'In Liebe'))}{feld('Datum')}</div></div>"""
    return rahmen(s, inhalt)


def p_nachdenken(s, A, M):
    d = s.daten
    blocks = "".join(_frage_html(q) for q in d["fragen"])
    inhalt = _kreativ_kopf(d, "mond", breite=16, mb="3mm") + f'<div class="fragen">{blocks}</div>'
    return rahmen(s, inhalt)


def p_schluss(s, A, M):
    d = s.daten
    inhalt = f"""
<div class="titelblock" style="margin-bottom:3mm">
  <div style="display:flex;justify-content:center;margin-bottom:2.6mm">{il.motiv_svg('grosser_wagen', 30, 'hell')}</div>
  <div class="label">{t(d.get('label', 'Zum Weitergeben'))}</div>
  <h2 style="font-size:20pt">{t(d.get('titel', 'Diese Geschichte soll\nweitererzählt werden'))}</h2>
  <p class="unterzeile">{t(d['frage'])}</p>
</div>
<div class="frage">{linien(fuell=True)}</div>
<div style="margin-top:4mm;padding-top:3mm;border-top:0.3pt solid {cmyk('haarlinie')}">
  <div class="felder2"><div>{feld(d.get('von', 'Aufgeschrieben von'))}</div><div style="flex:0 0 44mm">{feld('Fertig am')}</div></div>
  {feld('Unterschrift')}
</div>"""
    return rahmen(s, inhalt)


def p_notizen(s, A, M):
    d = s.daten
    W, Hh = 114.0, 112.0
    dots = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{Hh}mm" viewBox="0 0 {W} {Hh}">'
            f'<g fill="{cmyk("linie")}">']
    y = 2.0
    while y <= Hh - 1:
        x = 2.0
        while x <= W - 1:
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="0.26"/>')
            x += 5.0
        y += 5.0
    dots.append("</g></svg>")
    inhalt = _kreativ_kopf(d, None, mb="4mm") + f"""
<div style="display:flex;justify-content:center">{''.join(dots)}</div>
<div class="kolophon" style="margin-top:auto">
  <img src="{LOGO_SCHWARZ.as_uri()}" style="width:26mm" alt="Lumière &amp; Co. Paris">
  Erzähl mir deine Geschichte. · {t(A['ausgabe_label'])}<br>
  Gestaltet von Lumière &amp; Co. Paris · www.lumiereundco.com<br>
  © Lumière &amp; Co. Paris. Alle Rechte vorbehalten.
</div>"""
    return rahmen(s, inhalt)


TYPEN = {
    "titel": p_titel, "widmung": p_widmung, "einleitung": p_einleitung, "inhalt": p_inhalt,
    "steckbrief": p_steckbrief, "auftakt": p_auftakt, "fragen": p_fragen, "frage_gross": p_frage_gross,
    "nummern": p_nummern, "satzanfaenge": p_satzanfaenge, "damals_heute": p_damals_heute,
    "eintraege": p_eintraege, "moment": p_moment, "glas": p_glas, "sternbild_menschen": p_sternbild_menschen,
    "stammbaum": p_stammbaum, "rezept": p_rezept, "karten": p_karten, "raster": p_raster,
    "dies_oder_das": p_dies_oder_das, "skala": p_skala, "zeitleiste": p_zeitleiste, "orte": p_orte,
    "jahreszeiten": p_jahreszeiten, "checkliste": p_checkliste, "wer_von_uns": p_wer_von_uns,
    "felder": p_felder, "abdruck": p_abdruck, "tageslauf": p_tageslauf, "zwei_spalten": p_zwei_spalten,
    "foto1": p_foto1, "foto2": p_foto2, "foto4": p_foto4, "brief": p_brief, "nachdenken": p_nachdenken,
    "schluss": p_schluss, "notizen": p_notizen,
}


def render(s: Seite, A: dict, M: Modus) -> str:
    return TYPEN[s.typ](s, A, M)
