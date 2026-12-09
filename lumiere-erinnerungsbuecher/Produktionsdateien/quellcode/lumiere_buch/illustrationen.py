"""Eigene Illustrationen der Kollektion – alles als Vektorgrafik (SVG).

Gestaltungsprinzip: „Jedes Motiv ist ein Sternbild.“
Motive bestehen aus feinen Verbindungslinien und Sternpunkten – passend
zu den Sternenbildern von Lumière & Co. Paris. Dadurch wirken Haus, Herz,
Hund oder Teekanne wie kleine Sternbilder am Himmel.

Alle Grafiken sind auflösungsunabhängig (Vektor) und werden in CMYK
ausgegeben. Koordinaten der Motive: Raster 0–100 (y nach unten).
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field

from .config import cmyk

# --------------------------------------------------------------------------
# Grundformen
# --------------------------------------------------------------------------


def sparkle_path(cx: float, cy: float, r: float, waist: float = 0.0) -> str:
    """Vierzackiger Funkelstern (wie das ✦ im Shop) als SVG-Pfad.

    Die Seiten sind konkav (quadratische Kurven über den Mittelpunkt)."""
    w = r * waist
    return (
        f"M{cx:.3f},{cy - r:.3f} "
        f"Q{cx + w:.3f},{cy - w:.3f} {cx + r:.3f},{cy:.3f} "
        f"Q{cx + w:.3f},{cy + w:.3f} {cx:.3f},{cy + r:.3f} "
        f"Q{cx - w:.3f},{cy + w:.3f} {cx - r:.3f},{cy:.3f} "
        f"Q{cx - w:.3f},{cy - w:.3f} {cx:.3f},{cy - r:.3f} Z"
    )


def ring(cx, cy, r, n, start=-90.0):
    return [
        (cx + r * math.cos(math.radians(start + 360 * i / n)),
         cy + r * math.sin(math.radians(start + 360 * i / n)))
        for i in range(n)
    ]


def crescent_path(cx, cy, r, phase=0.55, rotate=-25.0):
    """Mondsichel = Kreisscheibe minus versetzte Kreisscheibe (als Polygon).

    phase: Versatz des inneren Kreises relativ zum Radius, rotate: Richtung
    (Grad), in die der „Schatten“ verschoben ist."""
    a = math.radians(rotate)
    d = r * phase
    r2 = r * 0.96
    c2 = (cx + d * math.cos(a), cy + d * math.sin(a))
    th = math.acos(max(-1.0, min(1.0, (d * d + r * r - r2 * r2) / (2 * d * r))))
    n = 40
    pts = []
    for i in range(n + 1):
        t = a + th + (2 * math.pi - 2 * th) * i / n
        pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    p_end, p_start = pts[-1], pts[0]
    b_end = math.atan2(p_end[1] - c2[1], p_end[0] - c2[0])
    b_start = math.atan2(p_start[1] - c2[1], p_start[0] - c2[0])
    target = a + math.pi
    delta = (b_start - b_end) % (2 * math.pi)
    if ((target - b_end) % (2 * math.pi)) > delta:
        delta -= 2 * math.pi
    for i in range(1, n):
        t = b_end + delta * i / n
        pts.append((c2[0] + r2 * math.cos(t), c2[1] + r2 * math.sin(t)))
    return "M" + " L".join(f"{x:.3f},{y:.3f}" for x, y in pts) + " Z"


# --------------------------------------------------------------------------
# Motiv-Bausteine
# --------------------------------------------------------------------------


@dataclass
class Motiv:
    name: str
    titel: str
    linien: list = field(default_factory=list)      # (punkte, geschlossen, punkte_zeigen)
    haar: list = field(default_factory=list)        # (punkte, gestrichelt) – Linien ohne Sternpunkte
    kreise: list = field(default_factory=list)      # (cx, cy, r) – feine Kreislinien
    sterne: list = field(default_factory=list)      # (x, y, gross)
    funkeln: list = field(default_factory=list)     # (x, y, r)
    monde: list = field(default_factory=list)       # (cx, cy, r, phase, drehung)
    gross: set = field(default_factory=set)         # Punkte, die als helle Hauptsterne erscheinen


def _m(name, titel):
    return Motiv(name, titel)


def L(m, *pts, closed=False, dots=True):
    m.linien.append((list(pts), closed, dots))


def C(m, *pts, dots=True):
    L(m, *pts, closed=True, dots=dots)


def H(m, *pts, dash=False):
    m.haar.append((list(pts), dash))


def S(m, x, y, gross=False):
    m.sterne.append((x, y, gross))


def SP(m, x, y, r=3.5):
    m.funkeln.append((x, y, r))


def big(m, *pts):
    for p in pts:
        m.gross.add((round(p[0], 2), round(p[1], 2)))


MOTIVE: dict[str, Motiv] = {}


def motiv(fn):
    m = fn()
    MOTIVE[m.name] = m
    return fn


# ---- Zuhause & Familie ----------------------------------------------------
@motiv
def _haus():
    m = _m("haus", "Haus")
    C(m, (25, 82), (75, 82), (75, 50), (50, 26), (25, 50))
    L(m, (25, 50), (75, 50))
    L(m, (44, 82), (44, 64), (56, 64), (56, 82))
    L(m, (63, 38.48), (63, 30), (69, 30), (69, 44.24))
    C(m, (31, 57), (38, 57), (38, 63), (31, 63))
    big(m, (50, 26))
    SP(m, 84, 18, 3.6)
    S(m, 14, 30)
    return m


@motiv
def _herz():
    m = _m("herz", "Herz")
    pts = []
    for i in range(16):
        t = 2 * math.pi * i / 16
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((50 + x * 2.55, 46 - y * 2.55))
    C(m, *pts)
    big(m, pts[0], pts[8])
    SP(m, 82, 14, 3.4)
    S(m, 18, 16)
    return m


@motiv
def _ringe():
    m = _m("ringe", "Ringe")
    m.kreise += [(39, 60, 19), (61, 60, 19)]
    C(m, (61, 30), (66, 35), (61, 41), (56, 35))
    S(m, 39, 60, True)
    S(m, 61, 60, True)
    SP(m, 61, 20, 4.2)
    SP(m, 22, 28, 2.6)
    return m


@motiv
def _kinderwagen():
    m = _m("kinderwagen", "Kinderwagen")
    C(m, (24, 46), (26, 32), (36, 22), (50, 19), (50, 46))
    L(m, (50, 46), (76, 46), (69, 64), (31, 64), (24, 46))
    L(m, (76, 46), (82, 34), (90, 33))
    m.kreise += [(35, 76, 8), (65, 76, 8)]
    H(m, (35, 64), (35, 76))
    H(m, (65, 64), (65, 76))
    S(m, 35, 76, True)
    S(m, 65, 76, True)
    SP(m, 66, 22, 3.6)
    S(m, 80, 14)
    return m


@motiv
def _mobile():
    m = _m("mobile", "Mobile")
    L(m, (50, 6), (50, 22))
    L(m, (16, 22), (50, 22), (84, 22))
    H(m, (24, 22), (24, 46))
    H(m, (38, 22), (38, 34))
    H(m, (50, 22), (50, 56))
    H(m, (63, 22), (63, 50))
    H(m, (76, 22), (76, 40))
    SP(m, 24, 50, 5.0)
    S(m, 38, 36, True)
    m.monde.append((50, 66, 9.5, 0.55, -25))
    SP(m, 63, 54, 3.2)
    SP(m, 76, 44.5, 4.2)
    return m


@motiv
def _baum():
    m = _m("baum", "Baum")
    C(m, (50, 12), (64, 15), (76, 24), (80, 38), (74, 52), (62, 60), (38, 60), (26, 52), (20, 38), (24, 24), (36, 15))
    L(m, (50, 60), (50, 88))
    L(m, (50, 60), (50, 40))
    L(m, (50, 50), (38, 38))
    L(m, (50, 45), (62, 33))
    L(m, (40, 93), (50, 88), (60, 93))
    big(m, (50, 12), (50, 40))
    SP(m, 86, 12, 3)
    return m


@motiv
def _teekanne():
    m = _m("teekanne", "Teekanne")
    C(m, (30, 52), (35, 41), (46, 37), (58, 37), (69, 41), (74, 52), (71, 63), (62, 70), (42, 70), (33, 63))
    L(m, (44, 37), (47, 31), (57, 31), (60, 37))
    L(m, (52, 31), (52, 25))
    L(m, (32, 55), (22, 50), (15, 41))
    L(m, (71, 45), (81, 47), (83, 56), (73, 62))
    S(m, 14, 33)
    S(m, 18, 26)
    S(m, 14, 18)
    big(m, (52, 25))
    SP(m, 84, 22, 3.2)
    return m


@motiv
def _buch():
    m = _m("buch", "Buch")
    L(m, (50, 44), (33, 38), (16, 40), (16, 74), (33, 72), (50, 78))
    L(m, (50, 44), (67, 38), (84, 40), (84, 74), (67, 72), (50, 78))
    L(m, (50, 44), (50, 78))
    H(m, (22, 50), (43, 52))
    H(m, (22, 57), (43, 59))
    H(m, (22, 64), (38, 65.5))
    H(m, (57, 52), (78, 50))
    H(m, (57, 59), (78, 57))
    SP(m, 50, 24, 5)
    S(m, 34, 22)
    S(m, 68, 20)
    return m


@motiv
def _blume():
    m = _m("blume", "Blume")
    C(m, (34, 22), (42, 32), (50, 20), (58, 32), (66, 22), (66, 40), (58, 50), (42, 50), (34, 40))
    L(m, (50, 50), (50, 92))
    C(m, (50, 82), (38, 74), (31, 60), (44, 68))
    C(m, (50, 74), (61, 66), (70, 54), (58, 60))
    big(m, (50, 20))
    SP(m, 80, 14, 3)
    return m


# ---- Unterwegs & Träume -----------------------------------------------------
@motiv
def _drachen():
    m = _m("drachen", "Drachen")
    C(m, (50, 8), (72, 33), (50, 68), (28, 33))
    L(m, (50, 8), (50, 68))
    L(m, (28, 33), (72, 33))
    L(m, (50, 68), (44, 76), (53, 84), (45, 93))
    big(m, (50, 8))
    SP(m, 82, 14, 3.2)
    S(m, 18, 60)
    return m


@motiv
def _papierflieger():
    m = _m("papierflieger", "Papierflieger")
    C(m, (88, 20), (12, 46), (38, 56))
    C(m, (88, 20), (38, 56), (48, 80))
    L(m, (38, 56), (42, 66))
    S(m, 8, 84)
    S(m, 17, 79)
    S(m, 26, 76)
    big(m, (88, 20))
    SP(m, 70, 70, 3)
    return m


@motiv
def _ballon():
    m = _m("ballon", "Heißluftballon")
    C(m, (50, 8), (65, 11), (75, 23), (76, 37), (70, 50), (57, 63), (43, 63), (30, 50), (24, 37), (25, 23), (35, 11))
    H(m, (50, 8), (50, 63))
    H(m, (37, 10), (40, 38), (45, 63))
    H(m, (63, 10), (60, 38), (55, 63))
    H(m, (43, 63), (44, 76))
    H(m, (57, 63), (56, 76))
    C(m, (43, 76), (57, 76), (56, 86), (44, 86))
    big(m, (50, 8))
    SP(m, 86, 20, 3)
    S(m, 14, 58)
    return m


@motiv
def _koffer():
    m = _m("koffer", "Koffer")
    C(m, (22, 42), (78, 42), (78, 82), (22, 82))
    L(m, (40, 42), (40, 33), (60, 33), (60, 42))
    H(m, (34, 42), (34, 82))
    H(m, (66, 42), (66, 82))
    big(m, (40, 33), (60, 33))
    SP(m, 84, 22, 3.4)
    S(m, 14, 26)
    return m


@motiv
def _kompass():
    m = _m("kompass", "Leitstern")
    N, E, Sd, W = (50, 8), (92, 50), (50, 92), (8, 50)
    d = 13
    NE, SE, SW, NW = (50 + d, 50 - d), (50 + d, 50 + d), (50 - d, 50 + d), (50 - d, 50 - d)
    C(m, N, NE, E, SE, Sd, SW, W, NW)
    H(m, N, Sd)
    H(m, W, E)
    m.kreise.append((50, 50, 27))
    S(m, 50, 50, True)
    big(m, N)
    return m


@motiv
def _leuchtturm():
    m = _m("leuchtturm", "Leuchtturm")
    L(m, (40, 86), (44, 44))
    L(m, (60, 86), (56, 44))
    L(m, (32, 86), (40, 86), (60, 86), (68, 86))
    L(m, (44, 44), (56, 44))
    C(m, (45, 44), (45, 35), (55, 35), (55, 44))
    L(m, (43, 35), (50, 27), (57, 35))
    H(m, (42.6, 60), (57.4, 60))
    H(m, (41.4, 73), (58.6, 73))
    H(m, (45, 39), (12, 30), dash=True)
    H(m, (45, 40), (12, 49), dash=True)
    H(m, (55, 39), (88, 30), dash=True)
    H(m, (55, 40), (88, 49), dash=True)
    SP(m, 50, 39.5, 3.2)
    big(m, (50, 27))
    return m


@motiv
def _berg():
    m = _m("berg", "Berge")
    L(m, (8, 82), (34, 42), (48, 60), (64, 28), (92, 82))
    H(m, (28, 51.2), (34, 47), (39, 50))
    H(m, (58, 39.2), (64, 34), (70, 39.5))
    H(m, (8, 82), (92, 82))
    m.kreise.append((24, 22, 7))
    S(m, 24, 22, True)
    big(m, (64, 28))
    SP(m, 84, 14, 3)
    return m


@motiv
def _zelt():
    m = _m("zelt", "Zelt")
    C(m, (14, 82), (50, 26), (86, 82))
    L(m, (40, 82), (50, 58), (60, 82))
    L(m, (50, 26), (50, 14), (59, 17), (50, 20))
    H(m, (6, 82), (94, 82))
    SP(m, 80, 24, 3.2)
    S(m, 20, 30)
    S(m, 30, 16)
    return m


@motiv
def _fahrrad():
    m = _m("fahrrad", "Fahrrad")
    m.kreise += [(27, 66, 15), (73, 66, 15)]
    R, P, Sp, Hd, F = (27, 66), (47, 66), (41, 44), (66, 42), (73, 66)
    C(m, R, Sp, P)
    L(m, Sp, Hd, P)
    L(m, Hd, F)
    L(m, (36, 41), (46, 41))
    L(m, Hd, (64, 34), (72, 33))
    big(m, R, F)
    SP(m, 84, 16, 3)
    return m


@motiv
def _auto():
    m = _m("auto", "Oldtimer")
    L(m, (20, 66), (10, 66), (10, 54), (24, 51), (34, 38), (62, 38), (74, 51), (90, 54), (90, 66), (80, 66))
    L(m, (36, 66), (64, 66))
    C(m, (37, 50), (41, 43), (49, 43), (49, 50))
    C(m, (53, 50), (53, 43), (61, 43), (67, 50))
    m.kreise += [(28, 66, 8), (72, 66, 8)]
    S(m, 28, 66, True)
    S(m, 72, 66, True)
    SP(m, 84, 26, 3)
    return m


@motiv
def _boot():
    m = _m("boot", "Papierboot")
    C(m, (12, 60), (88, 60), (74, 78), (26, 78))
    C(m, (30, 60), (50, 24), (70, 60))
    L(m, (50, 24), (50, 60))
    H(m, (8, 86), (20, 84), (32, 86), (44, 84), (56, 86), (68, 84), (80, 86), (92, 84))
    big(m, (50, 24))
    SP(m, 80, 22, 3.2)
    S(m, 20, 30)
    return m


@motiv
def _eis():
    m = _m("eis", "Eistüte")
    C(m, (34, 50), (66, 50), (50, 92))
    H(m, (39, 57), (56, 80))
    H(m, (61, 57), (44, 80))
    L(m, (34, 50), (31, 41), (36, 33), (46, 31), (50, 26), (54, 31), (64, 33), (69, 41), (66, 50))
    L(m, (50, 26), (53, 16))
    S(m, 53, 13, True)
    SP(m, 80, 20, 3)
    return m


@motiv
def _geschenk():
    m = _m("geschenk", "Geschenk")
    C(m, (22, 44), (78, 44), (78, 86), (22, 86))
    C(m, (18, 34), (82, 34), (82, 44), (18, 44))
    H(m, (50, 34), (50, 86))
    L(m, (50, 34), (36, 22), (32, 30), (50, 34), (64, 22), (68, 30), (50, 34))
    big(m, (50, 34))
    SP(m, 86, 16, 3)
    return m


# ---- Zeit, Musik, Erinnerung -----------------------------------------------
@motiv
def _uhr():
    m = _m("uhr", "Taschenuhr")
    m.kreise += [(50, 58, 28), (50, 18, 5)]
    for x, y in ring(50, 58, 23, 12):
        S(m, x, y)
    L(m, (50, 58), (50, 41))
    L(m, (50, 58), (62, 64))
    L(m, (50, 30), (50, 23))
    S(m, 50, 58, True)
    SP(m, 86, 22, 3)
    return m


@motiv
def _note():
    m = _m("note", "Noten")
    C(m, *ring(32, 74, 6, 6))
    C(m, *ring(66, 66, 6, 6))
    L(m, (38, 74), (38, 28))
    L(m, (72, 66), (72, 20))
    L(m, (38, 28), (72, 20))
    L(m, (38, 36), (72, 28))
    SP(m, 84, 82, 3)
    S(m, 16, 22)
    return m


@motiv
def _schluessel():
    m = _m("schluessel", "Schlüssel")
    m.kreise += [(27, 50, 13)]
    L(m, (40, 50), (86, 50))
    L(m, (74, 50), (74, 60))
    L(m, (82, 50), (82, 58))
    S(m, 27, 50, True)
    SP(m, 70, 30, 3)
    return m


@motiv
def _umschlag():
    m = _m("umschlag", "Briefumschlag")
    C(m, (14, 30), (86, 30), (86, 76), (14, 76))
    L(m, (14, 30), (50, 57), (86, 30))
    H(m, (14, 76), (40, 52))
    H(m, (86, 76), (60, 52))
    m.kreise.append((50, 58, 6))
    S(m, 50, 58, True)
    SP(m, 88, 18, 3)
    return m


@motiv
def _kamera():
    m = _m("kamera", "Kamera")
    C(m, (14, 36), (86, 36), (86, 78), (14, 78))
    L(m, (30, 36), (36, 27), (56, 27), (62, 36))
    m.kreise += [(50, 57, 14), (50, 57, 7)]
    S(m, 50, 57, True)
    S(m, 76, 45)
    return m


@motiv
def _glas():
    m = _m("glas", "Glücksglas")
    C(m, (30, 12), (70, 12), (70, 20), (30, 20))
    L(m, (34, 20), (34, 27), (24, 35), (21, 48), (21, 86), (28, 94), (72, 94), (79, 86), (79, 48), (76, 35), (66, 27), (66, 20))
    H(m, (34, 27), (66, 27))
    big(m, (30, 12), (70, 12))
    return m


@motiv
def _pin():
    m = _m("pin", "Ortsmarke")
    L(m, (50, 92), (36, 66), (32, 52), (34, 42), (42, 33), (50, 31), (58, 33), (66, 42), (68, 52), (64, 66), (50, 92))
    m.kreise.append((50, 50, 7))
    S(m, 50, 50, True)
    return m


@motiv
def _sonne():
    m = _m("sonne", "Sonne")
    m.kreise.append((50, 50, 14))
    S(m, 50, 50, True)
    for i in range(8):
        a = math.radians(-90 + 45 * i)
        p1 = (50 + 21 * math.cos(a), 50 + 21 * math.sin(a))
        p2 = (50 + 33 * math.cos(a), 50 + 33 * math.sin(a))
        L(m, p1, p2)
    return m


@motiv
def _mond():
    m = _m("mond", "Mond")
    m.monde.append((46, 52, 26, 0.55, -25))
    SP(m, 76, 28, 5)
    SP(m, 82, 62, 3)
    S(m, 66, 80)
    return m


@motiv
def _blatt():
    m = _m("blatt", "Blatt")
    C(m, (50, 8), (66, 22), (73, 42), (67, 62), (50, 80), (33, 62), (27, 42), (34, 22))
    L(m, (50, 8), (50, 94))
    H(m, (50, 30), (62, 22))
    H(m, (50, 42), (66, 34))
    H(m, (50, 54), (64, 48))
    H(m, (50, 36), (38, 28))
    H(m, (50, 48), (35, 41))
    H(m, (50, 60), (37, 55))
    return m


@motiv
def _schneeflocke():
    m = _m("schneeflocke", "Schneeflocke")
    for i in range(6):
        a = math.radians(-90 + 60 * i)
        end = (50 + 38 * math.cos(a), 50 + 38 * math.sin(a))
        L(m, (50, 50), end)
        mid = (50 + 22 * math.cos(a), 50 + 22 * math.sin(a))
        for s in (-1, 1):
            b = a + s * math.radians(38)
            H(m, mid, (mid[0] + 10 * math.cos(b), mid[1] + 10 * math.sin(b)))
    S(m, 50, 50, True)
    return m


@motiv
def _zwillinge():
    m = _m("zwillinge", "Zwillinge")
    h1, n1, hip1 = (33, 13), (35, 26), (36, 52)
    h2, n2, hip2 = (64, 11), (63, 24), (63, 50)
    L(m, h1, n1, hip1, (28, 87))
    L(m, hip1, (41, 85))
    L(m, n1, (23, 41))
    L(m, h2, n2, hip2, (58, 85))
    L(m, hip2, (72, 87))
    L(m, n2, (75, 38))
    L(m, (35, 31), (49, 35), (63, 29))
    big(m, h1, h2)
    SP(m, 49, 35, 2.6)
    return m


@motiv
def _doppelstern():
    m = _m("doppelstern", "Doppelstern")
    SP(m, 36, 46, 11)
    SP(m, 66, 56, 8)
    H(m, (36, 46), (66, 56))
    S(m, 20, 76)
    S(m, 82, 24)
    S(m, 54, 18)
    return m


# ---- Tiere ----------------------------------------------------------------
@motiv
def _pfote():
    m = _m("pfote", "Pfote")
    C(m, (50, 52), (61, 55), (69, 65), (68, 76), (59, 81), (50, 78), (41, 81), (32, 76), (31, 65), (39, 55))
    for cx, cy, r in [(29, 42, 7.5), (43, 29, 8), (58, 29, 8), (71, 42, 7.5)]:
        m.kreise.append((cx, cy, r))
        S(m, cx, cy, True)
    return m


@motiv
def _hund():
    m = _m("hund", "Hund")
    nase, stop, scheitel, hinterkopf = (88, 30), (76, 22), (64, 13), (53, 17)
    nacken, ruecken, kruppe, hinterpfote = (47, 36), (37, 50), (27, 64), (27, 88)
    vorderpfote, brust, kehle, kiefer, maul = (72, 88), (70, 58), (64, 42), (77, 40), (86, 37)
    L(m, nase, stop, scheitel, hinterkopf, nacken, ruecken, kruppe, hinterpfote)
    L(m, hinterpfote, vorderpfote, brust, kehle, kiefer, maul, nase)
    L(m, (58, 15), (49, 33), (55, 38), (60, 26))   # Schlappohr
    L(m, kruppe, (17, 56), (13, 44))                # Rute
    L(m, (38, 70), (42, 88))                        # Hinterlauf
    H(m, (62, 64), (62, 88))
    S(m, 71, 26)
    big(m, nase, scheitel)
    SP(m, 88, 10, 3)
    return m


@motiv
def _katze():
    m = _m("katze", "Katze")
    C(m, (36, 30), (38, 12), (48, 22), (52, 22), (62, 12), (64, 30), (62, 40), (56, 46), (50, 47), (44, 46), (38, 40))
    L(m, (44, 46), (36, 62), (32, 80), (36, 88), (64, 88), (68, 80), (64, 62), (56, 46))
    H(m, (44, 70), (44, 88))
    H(m, (56, 70), (56, 88))
    L(m, (64, 88), (78, 84), (85, 72), (80, 61))
    S(m, 44, 32)
    S(m, 56, 32)
    S(m, 50, 38)
    H(m, (39, 38), (27, 36))
    H(m, (61, 38), (73, 36))
    big(m, (38, 12), (62, 12))
    SP(m, 84, 18, 3)
    return m


@motiv
def _hase():
    m = _m("hase", "Hase")
    L(m, (56, 33), (50, 6), (60, 30))
    L(m, (62, 31), (68, 7), (68, 32))
    C(m, (56, 33), (62, 31), (68, 32), (75, 38), (80, 46), (74, 50), (64, 50), (58, 46))
    L(m, (58, 46), (42, 52), (30, 64), (28, 80), (34, 88), (62, 88), (66, 74), (64, 50))
    S(m, 70, 40)
    S(m, 22, 72, True)
    H(m, (48, 76), (52, 88))
    big(m, (50, 6), (68, 7))
    return m


@motiv
def _vogel():
    m = _m("vogel", "Vogel")
    C(m, (58, 26), (67, 28), (76, 33), (67, 36), (66, 46), (58, 58), (44, 62), (20, 70), (33, 56), (44, 44), (51, 31))
    L(m, (52, 60), (52, 70))
    L(m, (58, 58), (58, 70))
    H(m, (28, 70), (84, 70))
    H(m, (44, 44), (52, 50), (58, 58))
    S(m, 63, 32)
    big(m, (76, 33))
    SP(m, 84, 16, 3)
    return m


@motiv
def _fisch():
    m = _m("fisch", "Fisch")
    C(m, (18, 50), (34, 37), (56, 35), (72, 46), (88, 36), (84, 50), (88, 64), (72, 54), (56, 65), (34, 63))
    H(m, (46, 38), (46, 62))
    S(m, 30, 47)
    S(m, 80, 28)
    S(m, 86, 20)
    big(m, (18, 50))
    return m


@motiv
def _knochen():
    m = _m("knochen", "Knochen")
    C(m, (26, 44), (20, 36), (12, 38), (10, 46), (14, 50), (10, 54), (12, 62), (20, 64), (26, 56),
      (74, 56), (80, 64), (88, 62), (90, 54), (86, 50), (90, 46), (88, 38), (80, 36), (74, 44))
    SP(m, 50, 26, 3.2)
    return m


# ---- Echte Sternbilder (Gestalt nach realen Sternpositionen) ---------------
def _radec(points, w=80, cx=50, cy=50, flip=True):
    """Projiziert (Rektaszension h, Deklination °) grob in das 0–100-Raster."""
    # Gnomonische Projektion um den Schwerpunkt; Osten links wie am Himmel.
    vec = []
    for ra, dec in points:
        a, d = math.radians(ra * 15), math.radians(dec)
        vec.append((math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)))
    cxv = [sum(v[i] for v in vec) for i in range(3)]
    n = math.sqrt(sum(c * c for c in cxv))
    c0 = [c / n for c in cxv]
    # lokale Basis: Ost (e) und Nord (u)
    e = (-c0[1], c0[0], 0.0)
    ne = math.sqrt(e[0] ** 2 + e[1] ** 2) or 1.0
    e = (e[0] / ne, e[1] / ne, 0.0)
    u = (c0[1] * e[2] - c0[2] * e[1], c0[2] * e[0] - c0[0] * e[2], c0[0] * e[1] - c0[1] * e[0])
    xs = []
    for v in vec:
        dot = sum(v[i] * c0[i] for i in range(3))
        px = sum(v[i] * e[i] for i in range(3)) / dot
        py = sum(v[i] * u[i] for i in range(3)) / dot
        xs.append((-px if flip else px, -py))
    minx = min(p[0] for p in xs); maxx = max(p[0] for p in xs)
    miny = min(p[1] for p in xs); maxy = max(p[1] for p in xs)
    s = w / max(maxx - minx, maxy - miny)
    ox = cx - (minx + maxx) / 2 * s
    oy = cy - (miny + maxy) / 2 * s
    return [(p[0] * s + ox, p[1] * s + oy) for p in xs]


@motiv
def _kassiopeia():
    m = _m("kassiopeia", "Kassiopeia")
    p = _radec([(0.153, 59.15), (0.675, 56.54), (0.945, 60.72), (1.430, 60.24), (1.907, 63.67)], w=84)
    L(m, *p)
    big(m, p[1], p[2])
    return m


@motiv
def _grosser_wagen():
    m = _m("grosser_wagen", "Großer Wagen")
    p = _radec([(11.062, 61.75), (11.031, 56.38), (11.897, 53.69), (12.257, 57.03),
                (12.900, 55.96), (13.399, 54.93), (13.792, 49.31)], w=86)
    dubhe, merak, phecda, megrez, alioth, mizar, alkaid = p
    L(m, dubhe, merak, phecda, megrez, dubhe)
    L(m, megrez, alioth, mizar, alkaid)
    big(m, dubhe, alioth, alkaid)
    return m


@motiv
def _kleiner_wagen():
    m = _m("kleiner_wagen", "Kleiner Wagen")
    p = _radec([(2.53, 89.26), (17.54, 86.59), (16.77, 82.04), (15.73, 77.79),
                (16.29, 75.76), (14.85, 74.16), (15.35, 71.83)], w=70)
    polaris, yildun, eps, zeta, eta, kochab, pherkad = p
    L(m, polaris, yildun, eps, zeta, kochab, pherkad, eta, zeta)
    big(m, polaris, kochab)
    return m


@motiv
def _schwan():
    m = _m("schwan", "Schwan")
    p = _radec([(20.69, 45.28), (20.37, 40.26), (19.51, 27.96), (19.75, 45.13), (20.77, 33.97)], w=82)
    deneb, sadr, albireo, delta, gienah = p
    L(m, deneb, sadr, albireo)
    L(m, delta, sadr, gienah)
    big(m, deneb, albireo)
    return m


# --------------------------------------------------------------------------
# SVG-Ausgabe
# --------------------------------------------------------------------------


@dataclass
class Stil:
    linie: str          # Farbe Verbindungslinien
    linie_op: float
    punkt: str          # Farbe Sternpunkte
    gross: str          # Farbe Hauptsterne / Funkeln
    haar_op: float = 0.75


STIL_HELL = Stil(linie=cmyk("grau"), linie_op=0.85, punkt=cmyk("gold"), gross=cmyk("gold"))
STIL_DUNKEL = Stil(linie=cmyk("weiss"), linie_op=0.55, punkt=cmyk("weiss"), gross=cmyk("weiss"), haar_op=0.45)
STIL_DUNKEL_GOLD = Stil(linie=cmyk("weiss"), linie_op=0.5, punkt=cmyk("weiss"), gross=cmyk("gold_hell"), haar_op=0.42)
STIL_TINTE = Stil(linie=cmyk("tinte_weich"), linie_op=1.0, punkt=cmyk("tinte"), gross=cmyk("gold"))

STILE = {"hell": STIL_HELL, "dunkel": STIL_DUNKEL, "dunkel_gold": STIL_DUNKEL_GOLD, "tinte": STIL_TINTE}


def motiv_svg(name: str, breite_mm: float, stil: str = "hell", hoehe_mm: float | None = None,
              css: str = "", klasse: str = "motiv") -> str:
    """Rendert ein Sternbild-Motiv als Inline-SVG (Breite in mm)."""
    m = MOTIVE[name]
    st = STILE[stil]
    hoehe_mm = hoehe_mm or breite_mm
    s = breite_mm / 100.0
    # Strich- und Punktstärken in mm, mit Mindestwerten für kleine Größen
    sw = max(0.14, 0.0040 * breite_mm)
    r_klein = max(0.30, 0.0105 * breite_mm)
    r_gross = r_klein * 1.75
    oy = (hoehe_mm - breite_mm) / 2
    out = [f'<svg class="{klasse}" xmlns="http://www.w3.org/2000/svg" width="{breite_mm:.2f}mm" '
           f'height="{hoehe_mm:.2f}mm" viewBox="0 0 {breite_mm:.3f} {hoehe_mm:.3f}" style="{css}">']

    def P(p):
        return (p[0] * s, p[1] * s + oy)

    g_lines = []
    dots = {}
    for pts, closed, show in m.linien:
        pp = [P(p) for p in pts]
        d = "M" + " L".join(f"{x:.3f},{y:.3f}" for x, y in pp) + (" Z" if closed else "")
        g_lines.append(f'<path d="{d}"/>')
        if show:
            for p in pts:
                key = (round(p[0], 2), round(p[1], 2))
                dots[key] = key in m.gross or dots.get(key, False)
    haar = []
    for pts, dash in m.haar:
        pp = [P(p) for p in pts]
        d = "M" + " L".join(f"{x:.3f},{y:.3f}" for x, y in pp)
        extra = f' stroke-dasharray="{sw * 2.2:.3f} {sw * 3.2:.3f}"' if dash else ""
        haar.append(f'<path d="{d}"{extra}/>')
    for cx, cy, r in m.kreise:
        x, y = P((cx, cy))
        haar.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r * s:.3f}"/>')

    out.append(f'<g fill="none" stroke="{st.linie}" stroke-opacity="{st.linie_op}" stroke-width="{sw:.3f}" '
               f'stroke-linecap="round" stroke-linejoin="round">{"".join(g_lines)}</g>')
    if haar:
        out.append(f'<g fill="none" stroke="{st.linie}" stroke-opacity="{st.haar_op * st.linie_op:.3f}" '
                   f'stroke-width="{sw * 0.85:.3f}" stroke-linecap="round" stroke-linejoin="round">{"".join(haar)}</g>')
    for cx, cy, r, phase, rot in m.monde:
        x, y = P((cx, cy))
        out.append(f'<path d="{crescent_path(x, y, r * s, phase, rot)}" fill="none" stroke="{st.gross}" '
                   f'stroke-width="{sw * 1.1:.3f}" stroke-linejoin="round"/>')
    for x0, y0, g in m.sterne:
        key = (round(x0, 2), round(y0, 2))
        dots[key] = g or dots.get(key, False)
    circ = []
    for (x0, y0), g in dots.items():
        x, y = P((x0, y0))
        if g:
            circ.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r_gross:.3f}" fill="{st.gross}"/>')
        else:
            circ.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r_klein:.3f}" fill="{st.punkt}"/>')
    out.append("".join(circ))
    for x0, y0, r in m.funkeln:
        x, y = P((x0, y0))
        out.append(f'<path d="{sparkle_path(x, y, r * s * 1.15, 0.0)}" fill="{st.gross}"/>')
    out.append("</svg>")
    return "".join(out)


def funkel_svg(groesse_mm: float, farbe: str = "gold", css: str = "", klasse: str = "funkel") -> str:
    """Einzelner Funkelstern ✦ als SVG."""
    r = groesse_mm / 2
    return (f'<svg class="{klasse}" xmlns="http://www.w3.org/2000/svg" width="{groesse_mm:.2f}mm" height="{groesse_mm:.2f}mm" '
            f'viewBox="0 0 {groesse_mm:.3f} {groesse_mm:.3f}" style="{css}"><path d="{sparkle_path(r, r, r)}" fill="{cmyk(farbe)}"/></svg>')


def trenner_svg(breite_mm: float = 46, farbe_linie: str = "haarlinie", farbe_stern: str = "gold",
                css: str = "") -> str:
    """Zierlinie: Linie – ✦ – Linie."""
    h = 3.2
    mid = breite_mm / 2
    gap = 3.2
    return (f'<svg class="trenner" xmlns="http://www.w3.org/2000/svg" width="{breite_mm:.2f}mm" height="{h}mm" '
            f'viewBox="0 0 {breite_mm:.3f} {h}" style="{css}">'
            f'<g stroke="{cmyk(farbe_linie)}" stroke-width="0.18" stroke-linecap="round">'
            f'<path d="M0.3,{h / 2} L{mid - gap},{h / 2}"/><path d="M{mid + gap},{h / 2} L{breite_mm - 0.3},{h / 2}"/></g>'
            f'<circle cx="{mid - gap - 1.6:.2f}" cy="{h / 2}" r="0.28" fill="{cmyk(farbe_stern)}"/>'
            f'<circle cx="{mid + gap + 1.6:.2f}" cy="{h / 2}" r="0.28" fill="{cmyk(farbe_stern)}"/>'
            f'<path d="{sparkle_path(mid, h / 2, 1.5)}" fill="{cmyk(farbe_stern)}"/></svg>')


# --------------------------------------------------------------------------
# Sternenhimmel
# --------------------------------------------------------------------------


def sternenhimmel_svg(w: float, h: float, seed: int, dichte: float = 1.0, ausschluss=(),
                      funkeln: int = 5, sternbilder=(), ox: float = 0.0, oy: float = 0.0,
                      hintergrund: str | None = None, milchstrasse: bool = False,
                      farbe_funkeln: str = "weiss") -> str:
    """Zufälliger, aber reproduzierbarer Sternenhimmel (Seed) als SVG.

    w, h: Größe in mm. ausschluss: Rechtecke (x0, y0, x1, y1) in mm, die frei
    bleiben (z. B. hinter Titel und Logo). sternbilder: (motivname, x, y, breite, deckkraft).
    """
    rnd = random.Random(seed)
    n = int(w * h / 95 * dichte)
    pts = []

    def frei(x, y, pad=0.0):
        for z in ausschluss:
            if len(z) == 5:          # Ellipse (cx, cy, rx, ry, "e")
                cx, cy, rx, ry, _ = z
                if ((x - cx) / (rx + pad)) ** 2 + ((y - cy) / (ry + pad)) ** 2 <= 1:
                    return False
                continue
            x0, y0, x1, y1 = z
            if x0 - pad <= x <= x1 + pad and y0 - pad <= y <= y1 + pad:
                return False
        return True

    tries = 0
    while len(pts) < n and tries < n * 30:
        tries += 1
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        if milchstrasse:
            # leichte Verdichtung entlang einer diagonalen Bahn
            d = abs((y - h * 0.15) - (x * 0.9)) / 1.35
            if d > h * 0.22 and rnd.random() < 0.55:
                continue
        if not frei(x, y):
            continue
        if any((x - px) ** 2 + (y - py) ** 2 < 2.2 ** 2 for px, py, _, _ in pts[-60:]):
            continue
        u = rnd.random()
        r = 0.11 + 0.32 * u ** 3.2
        op = 0.28 + 0.72 * rnd.random() ** 1.6
        pts.append((x, y, r, op))

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}mm" height="{h:.2f}mm" viewBox="0 0 {w:.3f} {h:.3f}" '
           f'style="position:absolute;left:{ox:.2f}mm;top:{oy:.2f}mm">']
    if hintergrund:
        out.append(f'<rect x="0" y="0" width="{w:.3f}" height="{h:.3f}" fill="{hintergrund}"/>')
    white = cmyk("weiss")
    out.append(f'<g fill="{white}">')
    for x, y, r, op in pts:
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.3f}" fill-opacity="{op:.2f}"/>')
    out.append("</g>")
    # Funkelsterne
    k = 0
    tries = 0
    while k < funkeln and tries < 500:
        tries += 1
        x, y = rnd.uniform(8, w - 8), rnd.uniform(8, h - 8)
        if not frei(x, y, pad=6):
            continue
        rr = rnd.uniform(0.9, 1.9)
        op = rnd.uniform(0.7, 1.0)
        out.append(f'<path d="{sparkle_path(x, y, rr)}" fill="{cmyk(farbe_funkeln)}" fill-opacity="{op:.2f}"/>')
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rr * 0.22:.3f}" fill="{white}"/>')
        k += 1
    out.append("</svg>")
    svg = "".join(out)
    extra = []
    for name, x, y, bw, op in sternbilder:
        extra.append(f'<div style="position:absolute;left:{ox + x:.2f}mm;top:{oy + y:.2f}mm;opacity:{op}">'
                     f'{motiv_svg(name, bw, "dunkel")}</div>')
    return svg + "".join(extra)
