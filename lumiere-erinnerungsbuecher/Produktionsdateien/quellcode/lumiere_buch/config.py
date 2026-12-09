"""Zentrale Gestaltungs- und Druckparameter der Kollektion
„Erzähl mir deine Geschichte.“ von Lumière & Co. Paris.

Alle Maße in Millimetern, alle Farben als CMYK-Werte (0–1) für das
Druckprofil FOGRA39 (ISO Coated v2). Änderungen hier wirken auf alle
neun Ausgaben gleichzeitig.
"""
from pathlib import Path

# --------------------------------------------------------------------------
# Pfade
# --------------------------------------------------------------------------
QUELLCODE = Path(__file__).resolve().parent.parent          # .../Produktionsdateien/quellcode
PRODUKTION = QUELLCODE.parent                                # .../Produktionsdateien
KOLLEKTION = PRODUKTION.parent                               # .../lumiere-erinnerungsbuecher
ASSETS = PRODUKTION / "assets"
# Originallogos von www.lumiereundco.com – unverändert archiviert.
LOGO_WEISS_ORIGINAL = ASSETS / "logo" / "Lumiere-Co-Paris_Logo_weiss_original.png"
LOGO_SCHWARZ_ORIGINAL = ASSETS / "logo" / "Lumiere-Co-Paris_Logo_schwarz_original.png"
# Druckfassungen: dieselben Pixel, nur als Graustufen + Alpha gespeichert (das
# Original ist RGBA mit reinem Weiß bzw. Schwarz). So landet das Logo im
# PDF/X als DeviceGray statt RGB. Erzeugt und verifiziert von logo.py.
LOGO_WEISS = ASSETS / "logo" / "druck" / "Lumiere-Co-Paris_Logo_weiss_druck-graustufen.png"
LOGO_SCHWARZ = ASSETS / "logo" / "druck" / "Lumiere-Co-Paris_Logo_schwarz_druck-graustufen.png"
SCHRIFTEN = ASSETS / "schriften"
FARBPROFIL = ASSETS / "farbprofil" / "FOGRA39L_coated.icc"
BUILD_TMP = PRODUKTION / ".build"                            # Zwischendateien (nicht im ZIP)

# --------------------------------------------------------------------------
# Format: DIN A5 Hochformat, 3 mm Beschnitt
# --------------------------------------------------------------------------
TRIM_W = 148.0
TRIM_H = 210.0
BLEED = 3.0

# Satzspiegel (Bundsteg innen größer, damit nichts in der Bindung verschwindet)
M_INNEN = 19.0
M_AUSSEN = 15.0
M_OBEN = 17.0
M_UNTEN = 19.0

# Sicherheitsabstand: keine Texte/Linien näher als SAFE mm an der Schnittkante
SAFE = 10.0

# Softcover-Umschlag (Klebebindung): Rückenbreite – beim Drucker erfragen!
# Richtwert: 44 Innenseiten auf 120 g/m² Offset ≈ 3 mm (+ Umschlagkarton).
RUECKEN_MM = 3.5

# Logo: Originaldatei 900 × 223 px. Für mind. 300 dpi darf es höchstens
# 900 / 300 × 25,4 = 76,2 mm breit gedruckt werden.
LOGO_PX_W = 900
LOGO_MAX_MM = LOGO_PX_W / 300 * 25.4

# --------------------------------------------------------------------------
# Farben (CMYK, FOGRA39)
# --------------------------------------------------------------------------
FARBEN = {
    # Tiefschwarz für Cover und Kapitelauftakte: 40/30/30/100 = 200 % Farbauftrag.
    # Bewusst nicht „fetter“, damit feine weiße Schrift und Sterne sauber bleiben.
    "tiefschwarz": (0.40, 0.30, 0.30, 1.00),
    "weiss": (0.0, 0.0, 0.0, 0.0),
    # Text und Linien rein im Schwarzkanal (K) – gestochen scharf, kein Passerproblem
    "tinte": (0.0, 0.0, 0.0, 1.00),
    "tinte_weich": (0.0, 0.0, 0.0, 0.66),
    "grau": (0.0, 0.0, 0.0, 0.48),
    "linie": (0.0, 0.0, 0.0, 0.30),
    "haarlinie": (0.0, 0.0, 0.0, 0.18),
    "flaeche": (0.0, 0.0, 0.0, 0.04),
    # Markengold des Shops (#b8975a ≈ ✦-Akzent) und helles Gold (#d9be86)
    "gold": (0.28, 0.36, 0.72, 0.08),
    "gold_hell": (0.18, 0.25, 0.55, 0.00),
}


def cmyk(name: str) -> str:
    """CSS/SVG-Farbwert im Format device-cmyk()."""
    c, m, y, k = FARBEN[name]
    return f"device-cmyk({c:g} {m:g} {y:g} {k:g})"
