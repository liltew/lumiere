"""Druckfassungen des Originallogos (verlustfrei, Graustufen + Alpha).

Das Original von www.lumiereundco.com ist eine RGBA-PNG-Datei, deren sichtbare
Pixel ausschließlich reines Weiß (bzw. Schwarz) sind; die Form steckt komplett
im Alphakanal. Für PDF/X wird es ohne jede gestalterische Änderung nach
„LA“ (Graustufe + Alpha) umgespeichert. Die Prüfung stellt sicher, dass
Farbe und Alphakanal Pixel für Pixel identisch bleiben.
"""
from __future__ import annotations

import numpy as np
from PIL import Image

from .config import LOGO_SCHWARZ, LOGO_SCHWARZ_ORIGINAL, LOGO_WEISS, LOGO_WEISS_ORIGINAL


def _konvertiere(quelle, ziel) -> None:
    im = Image.open(quelle).convert("RGBA")
    a = np.asarray(im)
    if not ((a[..., 0] == a[..., 1]) & (a[..., 1] == a[..., 2])).all():
        raise ValueError(f"{quelle.name}: Logo ist nicht rein unbunt – Umwandlung wäre nicht verlustfrei")
    r, _, _, alpha = im.split()
    ziel.parent.mkdir(parents=True, exist_ok=True)
    Image.merge("LA", (r, alpha)).save(ziel, optimize=True)
    # Gegenprobe
    b = np.asarray(Image.open(ziel).convert("RGBA"))
    if not np.array_equal(a, b):
        raise ValueError(f"{ziel.name}: Druckfassung weicht vom Original ab")


def druckfassungen() -> list[str]:
    for q, z in ((LOGO_WEISS_ORIGINAL, LOGO_WEISS), (LOGO_SCHWARZ_ORIGINAL, LOGO_SCHWARZ)):
        _konvertiere(q, z)
    return [LOGO_WEISS.name, LOGO_SCHWARZ.name]


if __name__ == "__main__":
    print(druckfassungen())
