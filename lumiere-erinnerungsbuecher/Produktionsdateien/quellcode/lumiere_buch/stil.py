"""Stylesheet der Kollektion (wird mit den Werten aus config.py erzeugt)."""
from .config import (BLEED, FARBPROFIL, M_AUSSEN, M_INNEN, M_OBEN, M_UNTEN, SCHRIFTEN,
                     TRIM_H, TRIM_W, cmyk)

ZEILE = 8.5  # Abstand der Schreiblinien in mm (großzügig, auch für ältere Hände)


def _fonts() -> str:
    out = []
    for w in (400, 500, 600):
        for style in ("normal", "italic"):
            f = (SCHRIFTEN / f"cormorant-garamond-latin-{w}-{style}.woff2").as_uri()
            out.append(f'@font-face{{font-family:"Cormorant";font-weight:{w};font-style:{style};src:url("{f}")}}')
    for w in (300, 400, 500, 600):
        f = (SCHRIFTEN / f"inter-latin-{w}-normal.woff2").as_uri()
        out.append(f'@font-face{{font-family:"InterL";font-weight:{w};font-style:normal;src:url("{f}")}}')
    return "\n".join(out)


def css(beschnitt: bool = True, seitenbreite: float = TRIM_W, seitenhoehe: float = TRIM_H) -> str:
    bleed = f"bleed:{BLEED}mm;" if beschnitt else ""
    return f"""
@color-profile device-cmyk {{ src: url("{FARBPROFIL.as_uri()}"); components: cyan, magenta, yellow, black }}
{_fonts()}
@page {{ size:{seitenbreite}mm {seitenhoehe}mm; margin:0; {bleed} background:{cmyk('weiss')} }}
@page dunkel {{ background:{cmyk('tiefschwarz')} }}
@page umschlag {{ background:{cmyk('tiefschwarz')} }}
html {{ color:{cmyk('tinte')}; font-family:"InterL"; font-weight:300; font-size:8.6pt; line-height:1.5; }}
body {{ margin:0; }}
* {{ box-sizing:border-box; }}
p {{ margin:0; }}
a {{ color:inherit; text-decoration:none; }}
svg {{ display:block; }}

/* ---------------- Seitenrahmen ---------------- */
.seite {{ width:{TRIM_W}mm; height:{TRIM_H}mm; position:relative; break-after:page;
          display:flex; flex-direction:column; }}
.seite:last-child {{ break-after:auto; }}
.recto {{ padding:{M_OBEN}mm {M_AUSSEN}mm {M_UNTEN}mm {M_INNEN}mm; }}
.verso {{ padding:{M_OBEN}mm {M_INNEN}mm {M_UNTEN}mm {M_AUSSEN}mm; }}
.dunkel {{ page:dunkel; color:{cmyk('weiss')}; }}
.umschlagseite {{ page:umschlag; color:{cmyk('weiss')}; padding:0; }}
.ebene {{ position:absolute; left:0; top:0; width:{TRIM_W}mm; height:{TRIM_H}mm; }}

.kopf {{ position:absolute; top:10.6mm; left:0; right:0; text-align:center; font-size:6.1pt; font-weight:400;
         letter-spacing:0.26em; text-transform:uppercase; color:{cmyk('grau')}; }}
.recto .kopf {{ left:{M_INNEN}mm; right:{M_AUSSEN}mm; }}
.verso .kopf {{ left:{M_AUSSEN}mm; right:{M_INNEN}mm; }}
.kopf svg {{ display:inline-block; vertical-align:-0.35mm; margin:0 2.2mm; }}
.folio {{ position:absolute; bottom:10.6mm; left:0; right:0; text-align:center; font-size:7pt;
          font-weight:400; letter-spacing:0.14em; color:{cmyk('tinte_weich')}; }}
.recto .folio {{ left:{M_INNEN}mm; right:{M_AUSSEN}mm; }}
.verso .folio {{ left:{M_AUSSEN}mm; right:{M_INNEN}mm; }}
.folio i {{ display:inline-block; width:0.9mm; height:0.9mm; border-radius:50%; background:{cmyk('gold')};
            margin:0 2.6mm; vertical-align:0.35mm; }}

/* ---------------- Typografie ---------------- */
.label {{ font-size:6.3pt; font-weight:500; letter-spacing:0.3em; text-transform:uppercase; color:{cmyk('gold')}; }}
.dunkel .label {{ color:{cmyk('gold_hell')}; }}
h1, h2, h3 {{ font-family:"Cormorant"; font-weight:500; margin:0; line-height:1.08; hyphens:manual; }}
h1, h2, h3, h4, h5, h6 {{ bookmark-level:none; }}  /* Lesezeichen nur gezielt je Abschnitt */
h1 {{ font-size:27pt; }}
h2 {{ font-size:21pt; }}
h3 {{ font-size:14pt; }}
.titelblock {{ text-align:center; margin-bottom:6mm; }}
.titelblock .label {{ margin-bottom:2.4mm; }}
.titelblock .trenner {{ margin:3.2mm auto 0; }}
.unterzeile {{ font-family:"Cormorant"; font-style:italic; font-weight:400; font-size:11.5pt; line-height:1.3;
               color:{cmyk('tinte_weich')}; margin-top:2.2mm; }}
.text {{ font-family:"Cormorant"; font-weight:500; font-size:11.6pt; line-height:1.42; hyphens:auto; text-align:left; }}
.text p + p {{ margin-top:2.6mm; }}
.klein {{ font-size:7.4pt; line-height:1.5; color:{cmyk('tinte_weich')}; }}

/* ---------------- Fragen & Schreiblinien ---------------- */
.fragen {{ flex:1 1 auto; display:flex; flex-direction:column; min-height:0; }}
.frage {{ flex:1 1 0; display:flex; flex-direction:column; min-height:0; position:relative; }}
.frage + .frage {{ margin-top:5mm; }}
.frage h3 {{ font-size:13.4pt; line-height:1.16; padding-left:5.2mm; position:relative; }}
.frage h3 svg {{ position:absolute; left:0; top:1.3mm; }}
.hinweis {{ font-family:"Cormorant"; font-style:italic; font-weight:400; font-size:10.6pt; line-height:1.25;
            color:{cmyk('tinte_weich')}; padding-left:5.2mm; margin-top:0.8mm; hyphens:manual; }}
.linien {{ position:relative; }}
.linien i {{ display:block; height:{ZEILE}mm; border-bottom:0.45pt solid {cmyk('linie')}; }}
.fuell {{ flex:1 1 0; min-height:0; overflow:hidden; margin-top:1mm; }}
.feld {{ display:flex; align-items:flex-end; height:{ZEILE}mm; }}
.feld .lbl {{ font-family:"Cormorant"; font-style:italic; font-size:11pt; padding-right:2mm; white-space:nowrap;
              line-height:1; padding-bottom:1.1mm; color:{cmyk('tinte_weich')}; }}
.feld .ln {{ flex:1 1 auto; border-bottom:0.45pt solid {cmyk('linie')}; height:100%; }}
.feld.kurz .ln {{ flex:0 0 auto; }}
.felder2 {{ display:flex; gap:7mm; }}
.felder2 > div {{ flex:1 1 0; }}

/* ---------------- Rahmen & Fotos ---------------- */
.doppelrahmen {{ position:absolute; left:11mm; top:11mm; right:11mm; bottom:11mm;
                 border:0.6pt solid {cmyk('gold')}; }}
.doppelrahmen::after {{ content:""; position:absolute; left:1.3mm; top:1.3mm; right:1.3mm; bottom:1.3mm;
                        border:0.3pt solid {cmyk('gold')}; }}
.foto {{ position:relative; border:0.45pt solid {cmyk('linie')}; background:{cmyk('flaeche')};
         display:flex; align-items:center; justify-content:center; }}
.foto span {{ font-size:5.8pt; letter-spacing:0.28em; text-transform:uppercase; color:{cmyk('grau')}; }}
.foto .ecke {{ position:absolute; width:5mm; height:5mm; border-color:{cmyk('gold')}; border-style:solid; border-width:0; }}
.foto .e1 {{ left:-1.2mm; top:-1.2mm; border-left-width:0.7pt; border-top-width:0.7pt; }}
.foto .e2 {{ right:-1.2mm; top:-1.2mm; border-right-width:0.7pt; border-top-width:0.7pt; }}
.foto .e3 {{ left:-1.2mm; bottom:-1.2mm; border-left-width:0.7pt; border-bottom-width:0.7pt; }}
.foto .e4 {{ right:-1.2mm; bottom:-1.2mm; border-right-width:0.7pt; border-bottom-width:0.7pt; }}
.polaroid {{ border:0.45pt solid {cmyk('linie')}; padding:2.6mm 2.6mm 0; background:{cmyk('weiss')}; }}
.polaroid .foto {{ border:none; }}
.unterschrift {{ font-family:"Cormorant"; font-style:italic; font-size:10.5pt; color:{cmyk('tinte_weich')}; }}
.box {{ border:0.45pt solid {cmyk('haarlinie')}; padding:3mm 3.4mm 2mm; position:relative; }}
.box .label {{ display:block; margin-bottom:0.6mm; }}

/* ---------------- Inhaltsverzeichnis ---------------- */
.toc {{ margin-top:2mm; }}
.toc a, .toc .eintrag {{ display:flex; align-items:flex-start; padding:1.75mm 0; border-bottom:0.3pt solid {cmyk('haarlinie')}; }}
.toc .nr {{ width:11mm; padding-top:0.2mm; min-height:4mm; font-family:"Cormorant"; font-weight:600; font-size:11pt; color:{cmyk('gold')}; }}
.toc .t {{ flex:1 1 auto; font-family:"Cormorant"; font-weight:500; font-size:13pt; line-height:1.1; }}
.toc .t small {{ display:block; font-family:"InterL"; font-weight:300; font-size:6.5pt; letter-spacing:0.02em;
                 color:{cmyk('tinte_weich')}; margin-top:0.6mm; }}
.toc .s {{ width:10mm; padding-top:1.2mm; text-align:right; font-size:8pt; font-weight:400; letter-spacing:0.06em; }}

.toc .nr svg {{ margin-top:1.3mm; }}
/* ---------------- Kapitelauftakt (dunkel) ---------------- */
.auftakt {{ align-items:center; text-align:center; }}
.auftakt .motivbox {{ position:absolute; left:0; right:0; top:34mm; display:flex; justify-content:center; }}
.auftakt .unten {{ position:absolute; left:20mm; right:20mm; top:118mm; text-align:center; }}
.auftakt h1 {{ font-size:27pt; color:{cmyk('weiss')}; margin-top:3mm; }}
.auftakt .unterzeile {{ color:{cmyk('weiss')}; opacity:0.82; font-size:12pt; margin-top:4.2mm; }}
.auftakt .trenner {{ margin:5mm auto 0; }}

/* ---------------- Listen & kreative Seiten ---------------- */
.nummern {{ display:flex; flex-direction:column; flex:1 1 auto; }}
.nummern .punkt {{ flex:1 1 0; display:flex; gap:4mm; min-height:0; }}
.nummern .punkt + .punkt {{ margin-top:4mm; }}
.nummern .zahl {{ font-family:"Cormorant"; font-weight:500; font-size:30pt; line-height:0.9; width:11mm;
                  color:{cmyk('gold')}; text-align:center; }}
.nummern .koerper {{ flex:1 1 auto; display:flex; flex-direction:column; min-height:0; }}
.reihe {{ display:flex; gap:6mm; }}
.reihe > * {{ flex:1 1 0; }}
.spalte {{ display:flex; flex-direction:column; min-height:0; }}
.tabelle .kopfz {{ display:flex; font-size:6.3pt; font-weight:500; letter-spacing:0.28em; text-transform:uppercase;
                   color:{cmyk('gold')}; padding-bottom:1mm; border-bottom:0.45pt solid {cmyk('gold')}; }}
.tabelle .z {{ display:flex; align-items:flex-end; border-bottom:0.45pt solid {cmyk('linie')}; }}
.tabelle .z > div {{ padding:0 2mm 1.1mm 0; }}
.tabelle .z .l {{ font-family:"Cormorant"; font-style:italic; font-size:10.8pt; line-height:1.12;
                  color:{cmyk('tinte_weich')}; }}
.tabelle .z .w {{ border-left:0.3pt solid {cmyk('haarlinie')}; align-self:stretch; }}
.oder .z {{ display:flex; align-items:center; height:9.6mm; border-bottom:0.3pt solid {cmyk('haarlinie')}; }}
.oder .a, .oder .b {{ flex:1 1 0; font-family:"Cormorant"; font-weight:500; font-size:12.2pt; }}
.oder .a {{ text-align:right; }}
.oder .k {{ width:24mm; display:flex; justify-content:center; gap:5mm; }}
.kreis {{ display:inline-block; width:3.8mm; height:3.8mm; border:0.6pt solid {cmyk('gold')}; border-radius:50%; }}
.kasten {{ display:inline-block; width:3.6mm; height:3.6mm; border:0.6pt solid {cmyk('gold')}; vertical-align:-0.6mm; }}
.skala .z {{ display:flex; align-items:center; height:10.6mm; border-bottom:0.3pt solid {cmyk('haarlinie')}; }}
.skala .a, .skala .b {{ flex:1 1 0; font-family:"Cormorant"; font-weight:500; font-size:11.6pt; line-height:1.05; }}
.skala .a {{ text-align:right; }}
.skala .k {{ width:40mm; display:flex; justify-content:center; gap:2.8mm; }}
.raster {{ display:flex; flex-wrap:wrap; gap:4mm; }}
.raster .box {{ width:calc(50% - 2mm); }}
.gross-motiv {{ display:flex; justify-content:center; }}
.mitte {{ text-align:center; }}
.satz {{ font-family:"Cormorant"; font-weight:500; font-size:12.4pt; line-height:1.15; margin-top:2.6mm; }}
.zeitleiste {{ position:relative; flex:1 1 auto; display:flex; flex-direction:column; padding-left:9mm; }}
.zeitleiste::before {{ content:""; position:absolute; left:2.6mm; top:2mm; bottom:2mm; border-left:0.45pt solid {cmyk('gold')}; }}
.zeitleiste .station {{ flex:1 1 0; position:relative; display:flex; flex-direction:column; min-height:0; }}
.zeitleiste .station svg.funkel {{ position:absolute; left:-8.3mm; top:0.6mm; }}
.punkte {{ flex:1 1 auto; min-height:0; }}
.satz svg, .inline svg {{ display:inline-block; vertical-align:0.25mm; margin-right:1.2mm; }}
.spaltenkopf {{ width:100%; border-collapse:collapse; margin-bottom:0.5mm; }}
.spaltenkopf td {{ vertical-align:bottom; font-family:"Cormorant"; font-style:italic; font-size:11.2pt; line-height:1.15;
                   padding:0 0 1.2mm; border-bottom:0.45pt solid {cmyk('gold')}; color:{cmyk('tinte')}; }}
.kolophon {{ font-size:6.4pt; line-height:1.55; color:{cmyk('grau')}; text-align:center; letter-spacing:0.04em; }}
.kolophon img {{ display:block; margin:0 auto 2.6mm; }}
"""
