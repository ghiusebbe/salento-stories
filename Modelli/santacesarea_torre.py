"""
Torre Santa Cesarea, o Torre Monte Saracino (Santa Cesarea Terme, Cinquecento), com'è oggi dopo il restauro del 2013: tonda, a scarpa fino a metà,
con la porta sopraelevata verso monte, la scaletta scoperta che gira fino alla terrazza e il parapetto rifatto solo dalla parte del mare.
Attorno: la stanza tonda, la casetta coi conci, il prato sul terrapieno di pietrame con la ringhiera.

Fronte = libeccio: x corre a destra di chi lo guarda (scirocco), d verso chi guarda. L'origine è l'asse della torre.
Gli angoli della torre sono letti sulle foto: quello vero (0 = nord, 90 = est, il mare) è GIRO gradi in più, preso dalle ortofoto. La porta è a 323 veri.

    blender -b Modelli/santacesarea_torre.blend --python Modelli/santacesarea_torre.py [-- bozza]
    blender -b Modelli/santacesarea_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/santacesarea_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from fiumicelli_torre import lin, onda  # noqa: E402

ID, SEME = "santacesarea_torre", 1568
PIETRA = (0.73, 0.66, 0.54)
m = tc.materiali("tsce_", {
    **{n: PIETRA for n in ("PO", "PN", "CI")},
    "PC": (0.72, 0.62, 0.47),           # i conci squadrati: capi del parapetto, stipiti, casetta
    "MO": (0.67, 0.53, 0.41),           # malta rossa di terra e coccio
    "PE": (0.68, 0.57, 0.42),           # malta ocra del restauro
    "PI": (0.74, 0.68, 0.57),           # il vecchio intonaco grigio
    "BI": (0.50, 0.40, 0.30),           # le fughe in ombra
    "CE": (0.60, 0.53, 0.43), "CO": (0.62, 0.57, 0.48),      # chianche delle terrazze, lastricato
    "SC": (0.52, 0.45, 0.35),           # le stuoie delle pergole
    "LA": (0.33, 0.41, 0.18),           # il prato
    "RO": (0.70, 0.67, 0.61), "LE": (0.34, 0.24, 0.16), "SE": (0.33, 0.28, 0.21), "TE": (0.58, 0.52, 0.32),
    "FE": (0.86, 0.85, 0.81), "BU": (0.05, 0.045, 0.04),
    "VI": (0.11, 0.19, 0.08), "VF": (0.24, 0.35, 0.13), "RS": (0.36, 0.41, 0.33), "RF": (0.58, 0.63, 0.54),
})
P = kit.P
RAGGI = ((-1.5, 4.05), (0.0, 3.88), (2.0, 3.60), (4.0, 3.29), (6.0, 3.00), (8.0, 2.92), (12.0, 2.95))
# l'orlo: azimut -> quota, media di sei foto (scarto 10 cm). Il parapetto va da 36 a 195.5, passando dal mare
ORLO = ((-43, 8.92), (-28, 9.0), (-15, 9.15), (-6, 9.2), (2, 9.55), (10, 9.85), (15, 10.12), (26, 10.42), (35.9, 10.48), (36.1, 10.92), (42, 11.05), (54, 11.2), (75, 11.38), (120, 11.25), (150, 11.2), (168, 11.25),
        (182, 11.2), (195.4, 11.03), (195.6, 10.62), (206, 10.5), (220, 10.24), (234, 9.93), (248, 9.68), (263, 9.5), (276, 9.36), (288, 9.25), (302, 9.0), (317, 8.92))
PORTA, SOGLIA, PIANO, SPESSO = (303.0, 317.0), 6.86, 10.40, 0.42
FINESTRA = (149.5, 158.0, 7.33, 7.90)
TER = None


def qui(e, n):
    """da est e nord a x e d del modello (fronte a libeccio)."""
    return (e - n) * 0.70711, -(e + n) * 0.70711


GIRO = 13.0


def torna(e, n):
    """dalle misure prese sulle foto della torre a x e d del modello."""
    c, s = math.cos(math.radians(GIRO)), math.sin(math.radians(GIRO))
    return qui(e * c + n * s, n * c - e * s)


def orlo(a):
    a = (a + 43) % 360 - 43
    return lin(a, ORLO) + 0.05 * onda(a / 4.0, 0.5, 77)


def raggio(z):
    return lin(z, RAGGI)


def distanza(a, b):
    return (a - b + 180) % 360 - 180


def intonaco(a, z):
    """0-1: il vecchio intonaco grigio rimasto in alto fra tramontana e levante."""
    a = distanza(a, 0) + 5 * onda(z * 1.6, 0.3, 31)
    basso = lin(a, ((-2, 7.0), (7, 6.5), (20, 6.35), (37, 6.7), (60, 6.9), (95, 7.4)))
    alto = lin(a, ((5, 6.9), (10, 7.7), (18, 8.3), (30, 8.8), (34, 9.7), (60, 10.2), (95, 9.6)))
    return max(0.0, min(1.0, 0.5 + min(a - 5, 88 - a) / 6)) * max(0.0, min(1.0, 0.5 + min(z - basso, alto - z) * 2.2 + 0.4 * onda(a / 3, z * 2, 14)))


def restauro(a, z):
    """vero dove il muro è stato rifatto: pietre staccate nella malta ocra."""
    a = a % 360
    return z > lin(a, ((0, 7.4), (36, 9.4), (100, 9.7), (165, 9.7), (180, 7.9), (202, 7.3), (222, 7.1), (257, 6.8), (290, 6.0), (330, 5.9), (360, 7.4))) + 0.35 * onda(a / 7, 0, 3)


def vuoto(a, z, bordo=0.0):
    a = a % 360
    if PORTA[0] - 6 * bordo < a < PORTA[1] + 6 * bordo and z > SOGLIA - bordo * 0.6:
        return True
    return FINESTRA[0] - 5 * bordo < a < FINESTRA[1] + 4 * bordo and FINESTRA[2] - 0.3 * bordo < z < FINESTRA[3] + 0.35 * bordo


class Muro:
    """un muro tondo di pietrame: la torre, il nocciolo in cima, la stanza accanto."""
    def __init__(self, raggio, orlo, malta, centro=(0.0, 0.0), z0=-0.75, z1=11.6, salta=lambda a, z: False, stretta=1.0, posa=torna):
        self.raggio, self.orlo, self.malta, self.centro, self.z0, self.z1, self.salta, self.stretta, self.posa = raggio, orlo, malta, centro, z0, z1, salta, stretta, posa

    def punto(self, az, z, o=0.0):
        r, a = self.raggio(z) + o, math.radians(az)
        x, d = self.posa(self.centro[0] + r * math.sin(a), self.centro[1] + r * math.cos(a))
        return P(x, z, d)

    def celle(self, caso):
        """(az, z, metri per grado, poligono): punti in corsi irregolari, ogni cella tagliata a metà strada dalle vicine."""
        raggio = self.raggio
        punti, z = [], self.z0
        while z < self.z1:
            h = caso.uniform(0.13, 0.24)
            giro, u, sfasa = 2 * math.pi * raggio(z), 0.0, caso.uniform(0, 360)
            while u < giro - 0.12:
                largo = caso.uniform(0.15, 0.25) if caso.random() < 0.4 else caso.uniform(0.27, 0.46)
                punti.append(((sfasa + 360 * (u + largo / 2) / giro) % 360 - 180, z + h / 2 + caso.gauss(0, 0.03)))
                u += largo
            z += h
        vaschette = {}
        for g, z in punti:
            vaschette.setdefault((int((g + 180) // 12), int((z + 3) // 0.6)), []).append((g, z))
        for g0, z0 in punti:
            k = math.radians(1) * raggio(z0)
            passi = max(1, math.ceil(1.0 / (12 * k)))
            poli = [(-0.5, -0.4), (0.5, -0.4), (0.5, 0.4), (-0.5, 0.4)]
            a, b = int((g0 + 180) // 12), int((z0 + 3) // 0.6)
            for i in range(-passi, passi + 1):
                for j in (-1, 0, 1):
                    for g, z in vaschette.get(((a + i) % 30, b + j), ()):
                        u, w = ((g - g0 + 180) % 360 - 180) * k, z - z0
                        if (u or w) and abs(u) < 1 and abs(w) < 0.8:
                            w2 = w * 1.6
                            c = (u * u + w * w2) / 2
                            q, nuovo = [u * x + w2 * y - c for x, y in poli], []
                            for n in range(len(poli)):
                                (xa, ya), (xb, yb), qa, qb = poli[n], poli[(n + 1) % len(poli)], q[n], q[(n + 1) % len(poli)]
                                if qa <= 0:
                                    nuovo.append((xa, ya))
                                if qa * qb < 0:
                                    t = qa / (qa - qb)
                                    nuovo.append((xa + (xb - xa) * t, ya + (yb - ya) * t))
                            poli = nuovo
                            if len(poli) < 3:
                                break
            if len(poli) >= 3:
                yield g0, z0, k, poli

    def pietre(self, seme):
        caso = random.Random(seme)
        for g0, z0, k, poli in self.celle(caso):
            if z0 > self.orlo(g0) - 0.05 or z0 < -0.35 or self.salta(g0 % 360, z0):
                continue
            poli = semplice(poli, 0.06)
            if len(poli) < 3:
                continue
            cx, cz, q = sum(p[0] for p in poli) / len(poli), sum(p[1] for p in poli) / len(poli), self.malta(g0, z0)
            if caso.random() < q:
                continue                                     # affogata nella malta
            stretta, alto, tondo = caso.uniform(0.8, 1.06) * self.stretta, caso.uniform(0.02, 0.07), 0.028
            n, v = len(poli), []
            inclina, storta = caso.uniform(-0.18, 0.18), caso.uniform(-0.2, 0.2)
            cima_ = self.orlo(g0) + 0.04
            for bordo, o in ((0.004, -0.05), (0.004 + tondo, alto)):
                for x, y in poli:
                    l = math.hypot(x - cx, y - cz) or 1
                    f = max(0.3, 1 - bordo * 1.25 / l) * stretta
                    xx, yy = cx + (x - cx) * f, cz + (y - cz) * f
                    v.append(self.punto(g0 + xx / k, min(z0 + yy, cima_), o + ((xx - cx) * inclina + (yy - cz) * storta if o > 0 else 0)))
            v.append(self.punto(g0 + cx / k, min(z0 + cz, cima_ - 0.01), alto + caso.uniform(0.01, 0.045)))      # la gobba
            kit.add(m.CI, v, [[n + (i + 1) % n, n + i, 2 * n] for i in range(n)] + [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)])


def scaglie():
    """i sassolini affogati nella malta fra una pietra e l'altra: piramidi basse."""
    caso = random.Random(SEME + 5)
    for _ in range(2600):
        a, z = caso.uniform(0, 360), caso.uniform(-0.1, 10.8)
        if z > orlo(a) - 0.1 or TORRE.salta(a, z) or caso.random() < intonaco(a, z) * 0.8:
            continue
        k, r, g = math.radians(1) * raggio(z), caso.uniform(0.03, 0.07), caso.uniform(0, 6.28)
        q = [(r * caso.uniform(0.7, 1.3) * math.cos(g + 1.5708 * i), r * caso.uniform(0.5, 0.9) * math.sin(g + 1.5708 * i)) for i in range(4)]
        v = [TORRE.punto(a + x / k, z + y, 0.0) for x, y in q] + [TORRE.punto(a, z, caso.uniform(0.045, 0.07))]
        kit.add(m.CI, v, [[(i + 1) % 4, i, 4] for i in range(4)] + [[0, 1, 2, 3]])


def malta_torre(a, z):
    """quante pietre spariscono sotto la malta."""
    return max(0.93 * intonaco(a, z), 0.06 if restauro(a, z) else 0.12 + 0.22 * max(0, onda(a / 9, z / 1.3, 9)))


TORRE = Muro(raggio, orlo, malta_torre, salta=lambda a, z: vuoto(a, z, 1.0) or (174 < a < 198 and z > 9.95) or (34 < a < 50 and z > 10.0))
NOCCIOLO = Muro(lambda z: 2.12, lambda a: PIANO - 0.02, lambda a, z: 0.1, (0.24, -0.24), 6.8, 10.4, lambda a, z: 42 < a < 188 or (300 < a < 324 and z < 8.45))
TONDA = Muro(lambda z: lin(z, ((-1, 2.84), (0, 2.76), (4.2, 2.52), (5, 2.5))), lambda a: 4.2, lambda a, z: 0.1, (-2.6, 11.3), -0.5, 4.2, lambda a, z: 215 < a < 249 and z < 2.55, posa=qui)


def semplice(poli, minimo):
    """toglie i lati troppo corti."""
    fuori = []
    for p in poli:
        if not fuori or math.dist(p, fuori[-1]) > minimo:
            fuori.append(p)
    if len(fuori) > 3 and math.dist(fuori[0], fuori[-1]) < minimo:
        fuori.pop()
    return fuori


def solido(mat, giro, z0, z1, posa=qui):
    """prisma dritto su un giro di (est, nord) in senso antiorario visto dall'alto."""
    n = len(giro)
    v = [P(posa(*p)[0], z, posa(*p)[1]) for z in (z0, z1) for p in giro]
    kit.add(mat, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])


def spicchio(mat, muro, a0, a1, z0, z1, o0, o1, passo=4.0):
    """pezzo di muro curvo fra due azimut, due quote (la seconda può essere una funzione) e due sporgenze dal filo."""
    n, alto = max(1, round((a1 - a0) / passo)), z1 if callable(z1) else (lambda a: z1)
    for i in range(n):
        b, c = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        v = [muro.punto(a, z, o) for o in (o1, o0) for a, z in ((b, z0), (c, z0), (c, alto(c)), (b, alto(b)))]
        kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6]] + ([[3, 0, 4, 7]] if i == 0 else []) + ([[1, 2, 6, 5]] if i == n - 1 else []))


def fondo():
    """la malta dietro le pietre: spicchi chiusi, coi vuoti della porta e della finestra."""
    def dividi(a, b, n):
        return [a + (b - a) * i / n for i in range(n)]
    gg = dividi(-57, -43, 2) + dividi(-43, 36, 20) + dividi(36, 149.5, 28) + dividi(149.5, 158, 2) + dividi(158, 195.5, 9) + dividi(195.5, 303, 27) + [303.0]
    zs = [-1.4, -0.3] + dividi(0, SOGLIA, 19) + [SOGLIA, FINESTRA[2], FINESTRA[3]] + dividi(8.25, 11.7, 10) + [11.7]
    for a, b in zip(gg, gg[1:]):
        c = (a + b) / 2
        for z0, z1 in zip(zs, zs[1:]):
            za, zb = orlo(a + 0.2) - 0.03, orlo(b - 0.2) - 0.03
            if z0 >= max(za, zb) or vuoto(c, (z0 + z1) / 2):
                continue
            zm = min((z0 + z1) / 2, za)
            if intonaco(c, zm) > 0.5:
                mat = m.PI
            elif restauro(c, zm):
                mat = m.PE
            elif onda(c / 13, zm / 1.1, 41) + 0.55 * onda(c / 5, zm / 0.6, 43) > lin(c % 360, ((0, -0.5), (120, -0.2), (165, 0.0), (215, 0.35), (250, 0.7), (310, 0.1), (360, -0.5))):
                mat = m.MO
            else:
                mat = m.PE
            def su(g, z, o):
                q = intonaco(g, z)
                return TORRE.punto(g, z, o + (0.045 * q + 0.014 * onda(g / 2.6, z * 3, 21) if o == 0 else 0))
            alt = lambda g, z: min(z, za if g == a else zb)
            v = [su(g, alt(g, z), o) for o in (0, -SPESSO) for g, z in ((a, z0), (b, z0), (b, z1), (a, z1))]
            kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
    a, b, z0, z1 = FINESTRA
    spicchio(m.BU, TORRE, a - 1, b + 1, z0 - 0.1, z1 + 0.1, -0.5, -0.38)


def conci():
    """le pietre squadrate: capi del parapetto, porta, cornice della finestra, trave del ponte."""
    caso = random.Random(SEME + 3)

    def corsi(a, segno, fine, zs):
        for k, (z0, z1) in enumerate(zip(zs, zs[1:])):
            w = (11.0, 7.5)[k % 2] + caso.uniform(-1, 1)
            for i in range(2 if fine > 13 else 1):
                p, q = a + segno * (i * w + 0.15), a + segno * min((i + 1) * w - 0.15, fine)
                if abs(q - a) > i * w:
                    spicchio(m.PC, TORRE, min(p, q), max(p, q), z0 + 0.012, z1 - 0.012, -SPESSO - 0.03, 0.045 + caso.uniform(-0.015, 0.02), 4)
    corsi(195.6, -1, 18, (9.95, 10.24, 10.52, 10.8, 11.07))
    corsi(35.9, 1, 13, (10.0, 10.3, 10.62, 10.95))
    alto = (SOGLIA, 7.2, 7.52, 7.86, 8.2, 8.52, 8.86)
    corsi(PORTA[0], -1, 7, alto)
    corsi(PORTA[1], 1, 7, alto)
    spicchio(m.PC, TORRE, PORTA[0] - 3, PORTA[1] + 3, SOGLIA - 0.2, SOGLIA + 0.01, -SPESSO, 0.06, 5)
    a, b, z0, z1 = FINESTRA
    for p, q, r, s in ((a - 4.5, a, z0 - 0.16, z1 + 0.3), (b, b + 3, z0 - 0.16, z1 + 0.3), (a, b, z0 - 0.16, z0), (a, b, z1, z1 + 0.3)):
        spicchio(m.PI, TORRE, p, q, r, s, -0.3, 0.05, 5)
    spicchio(m.PC, TORRE, 308.3, 311.6, 6.2, 6.42, -0.2, 0.27, 5)          # la mensola del ponte
    spicchio(m.PC, TORRE, 300.6, 303.0, 5.3, 5.46, -0.2, 0.16, 5)


def cima():
    """in alto: il nocciolo col piano di chianche, la scaletta scoperta che ci sale girando, il riempimento verso tramontana."""
    dentro = TORRE.raggio(9) - SPESSO + 0.04
    # il nocciolo, con la porticina ad arco verso l'ingresso
    for a0, a1, z0, z1 in ((324, 660, 6.6, PIANO - 0.12), (300, 324, 8.4, PIANO - 0.12), (300, 302, 6.6, 8.4), (322, 324, 6.6, 8.4)):
        spicchio(m.CO, NOCCIOLO, a0, a1, z0, z1, -0.45, -0.02, 6)
    spicchio(m.CO, NOCCIOLO, 302, 305.5, 7.98, 8.4, -0.45, -0.02, 6)
    spicchio(m.CO, NOCCIOLO, 318.5, 322, 7.98, 8.4, -0.45, -0.02, 6)
    spicchio(m.BU, NOCCIOLO, 304, 320, 6.6, 8.45, -0.5, -0.4, 6)
    # il piano: sopra il nocciolo, e fino al parapetto dalla parte del mare
    giro = []
    for i in range(48):
        a = 7.5 * i
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
        if 36 < a < 194:
            giro.append((dentro * s, dentro * c))
        else:
            giro.append((0.24 + 2.14 * s, -0.24 + 2.14 * c))
    solido(m.CE, giro[::-1], PIANO - 0.35, PIANO, torna)
    # la scaletta: dalla porta, girando per ponente, fino al piano
    n = 18
    for i in range(n):
        a1 = 303 - 108 * i / n
        spicchio(m.CO, TORRE, a1 - 108 / n, a1, SOGLIA - 0.4 + (PIANO - SOGLIA) * i / n, SOGLIA + (PIANO - SOGLIA) * (i + 1) / (n + 1), -1.45, -SPESSO + 0.03, 6)
    spicchio(m.CO, TORRE, 303, 334, SOGLIA - 0.4, SOGLIA - 0.005, -1.45, -SPESSO + 0.03, 6)
    spicchio(m.PE, TORRE, 334, 396, 6.5, lambda a: orlo(a) - 0.12, -1.3, -SPESSO + 0.03, 6)
    caso = random.Random(SEME + 20)
    a = 0
    while a < 360:                                           # le pietre dell'orlo, murate una accanto all'altra
        if not vuoto(a, 8) and not 176 < a < 196 and not 36 < a < 50:
            for o in (-0.1, -0.31):
                r = raggio(9) + o
                x, d = torna(r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
                sasso(caso, x, d, orlo(a) - 0.06, caso.uniform(0.09, 0.13), 0.75, math.radians(a - 45))
        a += caso.uniform(4.2, 6.0)
    for i in range(30):                                      # e quelle sul ciglio del nocciolo
        a = caso.uniform(196, 396)
        x, d = torna(0.24 + 2.05 * math.sin(math.radians(a)), -0.24 + 2.05 * math.cos(math.radians(a)))
        sasso(caso, x, d, PIANO - 0.03, caso.uniform(0.07, 0.12), 0.6)


def sasso(caso, x, d, z, r, alto=0.8, giro=None, mat=None):
    """una pietra sciolta: otto spigoli storti, con la cima più stretta."""
    a = caso.uniform(0, 3.14) if giro is None else giro + caso.gauss(0, 0.3)
    lungo, v = r * caso.uniform(0.95, 1.3), []
    for h, k in ((-0.5, 0.9), (0.15, 1.05), (0.62, 0.62)):
        for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            u, w = i * lungo * k * caso.uniform(0.78, 1.08), j * r * k * caso.uniform(0.78, 1.08)
            v.append(P(x + u * math.cos(a) - w * math.sin(a), z + r * alto * (h + caso.uniform(-0.1, 0.1)), d + u * math.sin(a) + w * math.cos(a)))
    # x, d e quota: visto dall'alto il giro x->d è orario in Blender, quindi rovesciato
    kit.add(mat or m.CI, v, [[0, 1, 2, 3], [11, 10, 9, 8]] + [[4 * s + (i + 1) % 4, 4 * s + i, 4 * s + 4 + i, 4 * s + 4 + (i + 1) % 4] for s in (0, 1) for i in range(4)])


# ---- attorno alla torre, dalle ortofoto (metri: est, nord dall'asse) --------------------------------------------------------------
# il muro del terrapieno, da ponente a levante girando per mezzogiorno. Il lato di levante è nascosto dai pini: stimato
TERRAPIENO = ((-20.4, -1.7), (-18.7, -5.0), (-15.4, -10.4), (-11.6, -15.4), (-10.9, -18.3), (-7.6, -18.9), (-4.4, -17.6), (0.2, -15.3), (3.0, -13.5), (6.4, -10.6), (8.2, -6.0), (8.4, 0.0), (7.8, 6.0), (6.6, 11.6))
MONTE = ((2.0, 13.4), (-2.2, 14.6), (-6.5, 14.2), (-11.5, 10.6), (-16.5, 3.6))
LASTRICO = ((-10.4, 5.0), (-8.0, 2.4), (-5.6, 5.0), (-4.4, 8.6), (-4.6, 12.4), (-7.6, 13.6), (-11.4, 9.8))
CASA = ((-10.3, 5.1), (-15.8, 1.6), (-13.2, -2.0), (-7.7, 1.9))
ALTO_MURO = 0.30


def piatto(mat, giro, z, sotto):
    """una superficie piana su un giro anche rientrante, coi bordi che scendono."""
    from mathutils import Vector
    from mathutils.geometry import tessellate_polygon
    n = len(giro)
    pq = [qui(*p) for p in giro]
    tri = tessellate_polygon([[Vector((x, -d, 0)) for x, d in pq]])
    f = []
    for a, b, c in tri:
        (xa, da), (xb, db), (xc, dc) = pq[a], pq[b], pq[c]
        su = (xb - xa) * (da - dc) - (da - db) * (xc - xa) > 0
        f.append([a, b, c] if su else [a, c, b])
    area = sum(pq[i][0] * -pq[(i + 1) % n][1] + pq[(i + 1) % n][0] * pq[i][1] for i in range(n))
    v = [P(x, z, d) for x, d in pq] + [P(x, z - sotto, d) for x, d in pq]
    f += [[i, n + i, n + (i + 1) % n, (i + 1) % n] if area > 0 else [(i + 1) % n, n + (i + 1) % n, n + i, i] for i in range(n)]
    kit.add(mat, v, f)


def lati():
    for a, b in zip(TERRAPIENO, TERRAPIENO[1:]):
        (xa, da), (xb, db) = qui(*a), qui(*b)
        L = math.hypot(xb - xa, db - da)
        yield xa, da, xb, db, L, (xb - xa) / L, (db - da) / L


def muro_box(mat, xa, da, xb, db, ux, ud, dentro, fuori, alto, scarpa=0.0):
    v = []
    for x, d in ((xa, da), (xb, db)):
        b = min(TER(x - ud * fuori, d + ux * fuori), 0) - 0.6
        for o, z in ((-dentro, b), (fuori + scarpa * (alto - b), b), (fuori, alto), (-dentro, alto)):
            v.append(P(x - ud * o, z, d + ux * o))
    kit.add(mat, v, [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])


def terrazza():
    caso = random.Random(SEME + 60)
    piatto(m.LA, TERRAPIENO + MONTE, 0.05, 0.4)
    piatto(m.CO, LASTRICO, 0.09, 0.2)
    piatto(m.CO, ((-9.6, -11.7), (-8.1, -13.6), (-10.0, -15.1), (-11.5, -13.2)), 0.1, 0.2)          # il quadrato di pietra nel prato
    for xa, da, xb, db, L, ux, ud in lati():
        giro, n = math.atan2(ud, ux), max(1, round(L / 1.6))
        for i in range(n):
            p, q = i / n, (i + 1) / n
            muro_box(m.PO, xa + (xb - xa) * p, da + (db - da) * p, xa + (xb - xa) * q, da + (db - da) * q, ux, ud, 0.2, 0.2, ALTO_MURO - 0.06, 0.05)
        s = 0.0
        while s < L:                                         # le pietre in testa e sulla faccia di fuori, fino al terreno
            w = caso.uniform(0.24, 0.46)
            t = min(1, (s + w / 2) / L)
            x, d = xa + (xb - xa) * t, da + (db - da) * t
            for o in (-0.1, 0.1):
                sasso(caso, x - ud * o, d + ux * o, ALTO_MURO - 0.09 + caso.uniform(-0.02, 0.02), w * 0.46, 0.6, giro)
            s += w
        z, giu = ALTO_MURO - 0.2, min(TER(xa - ud * 0.4, da + ux * 0.4), TER(xb - ud * 0.4, db + ux * 0.4)) - 0.1
        while z > giu:
            s, h = caso.uniform(-0.2, 0), 0.24
            while s < L:
                w = caso.uniform(0.24, 0.5)
                t = max(0, min(1, (s + w / 2) / L))
                o = 0.12 + 0.05 * (ALTO_MURO - z)
                x, d = xa + (xb - xa) * t - ud * o, da + (db - da) * t + ux * o
                if z > TER(x, d) - 0.1:
                    sasso(caso, x, d, z + caso.uniform(-0.03, 0.03), w * 0.47, h / w * 1.9, giro)
                s += w
            z -= h
    ringhiera()


def asta(p, q, s, mat=None, n=4):
    """un'asta dritta fra due punti (x, z, d)."""
    from mathutils import Vector
    a, b = Vector(P(*p)), Vector(P(*q))
    t = (b - a).normalized()
    u = t.cross(Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))).normalized()
    w = t.cross(u)
    s = s if isinstance(s, tuple) else (s, s)
    v = [c + (u * math.cos(2 * math.pi * i / n + 0.785) + w * math.sin(2 * math.pi * i / n + 0.785)) * r for c, r in ((a, s[0]), (b, s[1])) for i in range(n)]
    kit.add(mat or m.FE, [tuple(c) for c in v], [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])


def ringhiera():
    """paletti bianchi e cavetti su tutto il ciglio, da un capo all'altro del muro."""
    for xa, da, xb, db, L, ux, ud in lati():
        n = max(1, round(L / 1.9))
        for i in range(n + 1):
            x, d = xa + (xb - xa) * i / n, da + (db - da) * i / n
            asta((x, 0.2, d), (x, 1.27, d), 0.032)
        for z, s in ((1.27, 0.03), (0.5, 0.009), (0.75, 0.009), (1.0, 0.009)):
            asta((xa, z, da), (xb, z, db), s)
    for e, n, giro in ((-13.0, -12.7, 0.9), (-9.6, -17.9, 0.3), (-1.8, -15.7, -0.5), (4.4, -11.6, -0.8), (7.7, -4.0, 1.5)):       # le lampade a V
        x, d = qui(e, n)
        asta((x, 0, d), (x, 2.0, d), 0.03)
        for s in (-1, 1):
            asta((x, 1.98, d), (x + s * 0.42 * math.cos(giro), 2.42, d + s * 0.42 * math.sin(giro)), (0.03, 0.075))


def quadro(giro, lato, a, b, z0, z1, o0, o1, mat):
    """un pezzo appoggiato a un lato della casetta: da a a b metri lungo il lato, sporgente da o0 a o1."""
    (ea, na), (eb, nb) = giro[lato], giro[(lato + 1) % 4]
    L = math.hypot(eb - ea, nb - na)
    ue, un = (eb - ea) / L, (nb - na) / L
    solido(mat, [(ea + ue * t + un * o, na + un * t - ue * o) for t, o in ((a, o0), (a, o1), (b, o1), (b, o0))], z0, z1)


def stanze():
    # la casetta: muri coi conci, terrazza col parapetto, il torrino, la tettoia bassa a ponente
    lunghi = [math.dist(CASA[i], CASA[(i + 1) % 4]) for i in range(4)]
    solido(m.PC, CASA, -0.6, 2.92)
    for i in range(4):
        quadro(CASA, i, 0, lunghi[i], 2.92, 3.24, -0.28, 0.0, m.PC)
        quadro(CASA, i, -0.05, lunghi[i] + 0.05, 3.24, 3.31, -0.32, 0.05, m.PC)
    quadro(CASA, 0, 0.29, lunghi[0] - 0.29, 2.9, 2.96, -lunghi[1] + 0.29, -0.29, m.CE)
    quadro(CASA, 1, lunghi[1] - 1.05, lunghi[1] - 0.35, 2.9, 3.75, -1.15, -0.45, m.PC)
    quadro(CASA, 1, 0.15, lunghi[1] - 0.15, -0.6, 2.25, 0.0, 1.75, m.PC)
    quadro(CASA, 1, 0.05, lunghi[1] - 0.05, 2.25, 2.33, 0.0, 1.85, m.CE)
    # sul prato la porta e una finestra, sul lastricato una finestra (posizioni stimate)
    for lato, a, b, z0, z1 in ((2, 2.3, 3.25, 0.1, 2.25), (2, 4.6, 5.35, 1.0, 2.1), (3, 1.6, 2.4, 1.0, 2.1)):
        for p, q, r, s in ((a - 0.18, a, z0, z1), (b, b + 0.18, z0, z1), (a - 0.18, b + 0.18, z1, z1 + 0.2)) + (((a - 0.18, b + 0.18, z0 - 0.1, z0),) if z0 > 0.5 else ()):
            quadro(CASA, lato, p, q, r, s, -0.05, 0.07, m.PC)
        quadro(CASA, lato, a, b, z0, z1, -0.05, 0.015, m.LE)
        quadro(CASA, lato, (a + b) / 2 - 0.02, (a + b) / 2 + 0.02, z0, z1, 0.0, 0.03, m.LE)
    # la stanza tonda: pietrame a scarpa, tetto piano di chianche, la porta di legno verso il lastricato
    spicchio(m.PE, TONDA, 0, 360, -0.5, 4.2, -0.5, 0.0, 10)
    for k in range(20):
        spicchio(m.PC, TONDA, 18 * k + 0.4, 18 * k + 17.6, 4.14, 4.3, -0.4, 0.05, 9)
    c = TONDA.centro
    solido(m.CE, [(c[0] - 2.3 * math.sin(math.radians(15 * i)), c[1] + 2.3 * math.cos(math.radians(15 * i))) for i in range(24)], 4.0, 4.2)
    for a, b, z0, z1, o0, o1, mat in ((218, 222, 0.0, 2.2, -0.1, 0.1, m.PC), (241, 245, 0.0, 2.2, -0.1, 0.1, m.PC), (217, 246, 2.2, 2.48, -0.1, 0.12, m.PC), (222, 241, 0.05, 2.2, -0.1, 0.03, m.LE)):
        spicchio(mat, TONDA, a, b, z0, z1, o0, o1, 8)
    for k in range(1, 5):
        spicchio(m.SE, TONDA, 222 + 3.8 * k - 0.15, 222 + 3.8 * k + 0.15, 0.05, 2.2, 0.0, 0.04, 8)
    # le due pergole con le stuoie
    for e, n, giro, a, b in ((2.3, 8.7, 0.25, 2.1, 1.6), (6.0, -2.6, 1.4, 1.7, 1.5)):
        s, c_ = math.sin(giro), math.cos(giro)
        q = lambda u, w: (e + u * c_ - w * s, n + u * s + w * c_)
        for u, w in ((-a, -b), (a, -b), (a, b), (-a, b)):
            x, d = qui(*q(u, w))
            asta((x, 0, d), (x, 2.3, d), 0.03)
        solido(m.SC, [q(-a - 0.15, -b - 0.15), q(a + 0.15, -b - 0.15), q(a + 0.15, b + 0.15), q(-a - 0.15, b + 0.15)], 2.3, 2.36)


# ---- piante, rocce ------------------------------------------------------------------------------------------------------------
# (azimut, quota, raggio) lette sulle foto
CAPPERI = ((220, 5.82, 0.17), (224, 3.8, 0.12), (217, 3.84, 0.1), (177, 4.4, 0.14), (243, 4.38, 0.09), (237, 4.18, 0.11), (263, 2.13, 0.17), (196.5, 3.0, 0.3), (190, 2.12, 0.18), (181, 2.25, 0.33), (189, 1.45, 0.36),
           (147, 9.75, 0.2), (147, 9.4, 0.16), (153, 9.05, 0.1), (134, 3.6, 0.2), (118, 7.0, 0.12), (113, 9.6, 0.3), (112, 9.1, 0.22), (116, 5.5, 0.36), (118, 4.9, 0.32), (128, 2.7, 0.4), (113, 4.2, 0.28), (355, 5.24, 0.16), (319, 5.06, 0.12),
           (74, 9.9, 0.22), (72, 9.2, 0.26), (73, 8.5, 0.2), (69, 6.9, 0.14), (281, 0.6, 0.12), (330, 4.1, 0.1))
SIEPI = ((3.2, -11.7, 0.75), (-0.6, -13.7, 0.8), (-4.0, -16.2, 0.8), (-8.0, -17.4, 0.8), (-9.7, -16.8, 0.75), (-13.6, -10.6, 0.8), (6.9, -7.6, 0.7))


def verde():
    caso = random.Random(SEME + 40)
    for i, (a, z, r) in enumerate(CAPPERI):
        for k in range(2 if r > 0.2 else 1):
            q = r * caso.uniform(0.6, 0.85)
            x, y, zz = TORRE.punto(a + caso.uniform(-1, 1) * r * 9, z - q * 0.8 - 0.3 * k * r, q * 0.25)
            tc.cespo(m, x, -y, q, q * 1.5, SEME + 500 + i * 5 + k, foglie=int(26 * r / 0.25), z0=zz)
    for i, (a, r, q, h) in enumerate(((212, 4.55, 0.55, 0.5), (220, 4.65, 0.6, 0.55), (204, 4.5, 0.5, 0.45))):          # la santolina grigia
        x, d = torna(r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
        tc.cespo(m, x, d, q, h, SEME + 700 + i, foglie=190, z0=0.03, scuro=m.RS, chiaro=m.RF)
    for i, (a, r, q, h) in enumerate(((146, 4.5, 0.55, 0.9), (132, 4.6, 0.75, 1.5), (118, 4.5, 0.6, 1.1), (60, 4.5, 0.5, 0.9), (345, 4.4, 0.35, 0.4))):
        x, d = torna(r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
        tc.cespo(m, x, d, q, h, SEME + 720 + i, foglie=130, z0=0.0)
    for i, (e, n, r) in enumerate(SIEPI):                    # i cespugli potati a palla lungo la ringhiera
        x, d = qui(e, n)
        tc.cespo(m, x, d, r, r * 1.35, SEME + 740 + i, foglie=170, z0=0.0)
    for i, (e, n) in enumerate(((-8.3, -13.2), (-9.4, -11.4))):          # i due alberelli dritti accanto al quadrato di pietra
        x, d = qui(e, n)
        for k in range(3):
            tc.cespo(m, x, d, 0.42 - 0.07 * k, 1.0, SEME + 760 + 3 * i + k, foglie=90, z0=0.15 + 0.75 * k)
    albero(-3.7, 5.0, 1.15, SEME + 800, 0.85)
    albero(-7.0, 9.6, 1.9, SEME + 801, 1.15)
    albero(-15.2, -6.8, 1.6, SEME + 802, 1.0)
    for i in range(46):                                      # erba più alta al piede della torre
        a, r = caso.uniform(0, 360), 3.98 + abs(caso.gauss(0, 0.1))
        x, d = torna(r * math.sin(math.radians(a)), r * math.cos(math.radians(a)))
        ciuffo(x, d, 0.05, 0.16, 0.2, SEME + 900 + i, 12, m.VF)
    for i in range(6):
        a = caso.uniform(195, 300)
        x, y, z = TORRE.punto(a, orlo(a), -0.75)
        ciuffo(x, -y, PIANO if a < 200 else SOGLIA + (PIANO - SOGLIA) * (303 - a) / 108, 0.14, 0.3, SEME + 950 + i, 12)
    x, d = torna(-4.3, 0.9)                                    # il cartello bianco
    asta((x - 0.15, 0, d), (x - 0.15, 1.0, d), 0.015)
    asta((x + 0.15, 0, d), (x + 0.15, 1.0, d), 0.015)
    kit.add(m.FE, [P(x + u, z + w, d + s + w * 0.3) for w in (0, 0.03) for u, z, s in ((-0.24, 1.0, 0.1), (0.24, 1.0, 0.1), (0.24, 1.32, -0.1), (-0.24, 1.32, -0.1))], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def albero(e, n, alto, seme, largo):
    """un carrubo basso: tronco storto, tre o quattro rami, chioma a cuscini."""
    caso = random.Random(seme)
    x, d = qui(e, n)
    p, q = (x, 0.0, d), (x + caso.uniform(-0.15, 0.15), alto * 0.55, d + caso.uniform(-0.15, 0.15))
    asta(p, q, (0.13 * largo, 0.1 * largo), m.LE, 6)
    r = (q[0] + caso.uniform(-0.2, 0.2), alto, q[2] + caso.uniform(-0.2, 0.2))
    asta(q, r, (0.1 * largo, 0.08 * largo), m.LE, 6)
    for i in range(6):
        a = 1.05 * i + caso.uniform(-0.3, 0.3)
        l = (1.0 if i < 5 else 0.1) * largo * caso.uniform(0.85, 1.1)
        c = (r[0] + l * math.cos(a), alto + 0.75 * largo * caso.uniform(0.45, 1.25) + (0.55 if i == 5 else 0), r[2] + l * math.sin(a))
        asta(r, c, (0.06 * largo, 0.03), m.LE, 5)
        tc.cespo(m, c[0], c[2], 0.8 * largo, 0.95 * largo, seme * 7 + i, foglie=170, z0=c[1] - 0.35 * largo)


def ciuffo(x, d, z, r, h, seme, n=30, mat=None):
    """erba secca: fili sottili che si aprono."""
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.02
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(mat or m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def rocce():
    caso = random.Random(SEME + 90)
    for i in range(60):                                      # calcare e macchia sulla scarpata sotto il terrapieno
        k = caso.randrange(1, len(TERRAPIENO) - 4)
        t, o = caso.random(), 1.0 + abs(caso.gauss(0, 2.4))
        (xa, da), (xb, db) = qui(*TERRAPIENO[k]), qui(*TERRAPIENO[k + 1])
        L = math.hypot(xb - xa, db - da)
        x, d = xa + (xb - xa) * t - (db - da) / L * o, da + (db - da) * t + (xb - xa) / L * o
        if i % 5 < 3:
            tc.masso(m.RO, x, d, TER(x, d) - 0.04, caso.uniform(0.25, 0.8), SEME + 950 + i, caso.uniform(0.3, 0.7), 8)
        else:
            q = caso.uniform(0.35, 0.75)
            tc.cespo(m, x, d, q, q * 0.9, SEME + 1000 + i, foglie=60, z0=TER(x, d) - 0.1)


def urto():
    n = 14
    giro = lambda r, c=(0, 0): [(c[0] - r * math.sin(2 * math.pi * i / n), c[1] + r * math.cos(2 * math.pi * i / n)) for i in range(n)]
    for z0, z1 in ((-0.8, 2.0), (2.0, 4.0), (4.0, 6.0), (6.0, PIANO)):
        v = [P(qui(*p)[0], z, qui(*p)[1]) for z in (z0, z1) for p in giro(raggio(z))]
        kit.add(m.PO, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    solido(m.PO, giro(2.66, TONDA.centro), -0.5, 4.2)
    solido(m.PO, CASA, -0.5, 3.2)
    quadro(CASA, 1, 0.15, math.dist(CASA[1], CASA[2]) - 0.15, -0.5, 2.3, 0.0, 1.75, m.PO)
    piatto(m.PO, TERRAPIENO + MONTE, 0.05, 0.5)
    for xa, da, xb, db, L, ux, ud in lati():
        muro_box(m.PO, xa, da, xb, db, ux, ud, 0.2, 0.2, 1.25)


def torre():
    global TER
    TER = tc.terreno(ID)
    sol = scultura.collisioni_inizio()
    sol(False)
    fondo()
    TORRE.pietre(SEME)
    scaglie()
    NOCCIOLO.pietre(SEME + 1)
    TONDA.pietre(SEME + 2)
    conci()
    cima()
    terrazza()
    stanze()
    rocce()
    verde()
    kit.add(m.PN, [P(0.1 * i, 4.0, 0.1 * j) for i, j in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])      # la texture da lontano vuole il materiale nel modello: sta dentro la torre
    tc.solo_urto(urto)


def da_lontano():
    """al posto delle pietre: lo stesso profilo a 36 lati, col taglio della porta, e la pietra disegnata nella texture."""
    def quad(muro, a, b, za, zb, o=0.03, dentro=False):
        v = [muro.punto(a, za(a), o), muro.punto(b, za(b), o), muro.punto(b, zb(b), o), muro.punto(a, zb(a), o)]
        scultura._LONTANO.append((m.PN, v, [[0, 1, 2, 3] if dentro else [3, 2, 1, 0]]))
    fissa = lambda z: (lambda a: z)
    gg = [317 + (395.9 - 317) * i / 8 for i in range(9)] + [396.1 + (555.4 - 396.1) * i / 16 for i in range(17)] + [555.6 + (663 - 555.6) * i / 11 for i in range(12)] + [677]
    for a, b in zip(gg, gg[1:]):
        for z0, z1 in ((-0.8, 2), (2, 4), (4, 6), (6, SOGLIA)):
            quad(TORRE, a, b, fissa(z0), fissa(z1))
        if a > 662 or b - a < 1:
            continue
        quad(TORRE, a, b, fissa(SOGLIA), orlo)
        quad(TORRE, a, b, fissa(SOGLIA), orlo, -SPESSO, True)
        v = [TORRE.punto(a, orlo(a), 0.03), TORRE.punto(b, orlo(b), 0.03), TORRE.punto(b, orlo(b), -SPESSO), TORRE.punto(a, orlo(a), -SPESSO)]
        scultura._LONTANO.append((m.PN, v, [[3, 2, 1, 0]]))
    for i in range(18):
        quad(TONDA, 20 * i, 20 * i + 20, fissa(-0.3), fissa(4.2))


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    immagini = scultura.pietre_texture("tsce_", SEME, {
        m.CI: ("rumore", 256, 0.13, 0.03), m.PN: ("rumore", 256, 0.11, 0.01), m.PO: ("rumore", 256, 0.11, 0.01), m.BI: rumore(0.2, 0.02), m.MO: ("rumore", 256, 0.17, 0.05), m.PE: ("rumore", 256, 0.15, 0.05), m.PI: ("rumore", 256, 0.09, 0.03),
        m.PC: ("conci", 256, 8, 5, 0.07, 0.82, 0.10), m.CE: ("conci", 256, 5, 4, 0.10, 0.72, 0.16), m.CO: ("conci", 256, 7, 5, 0.14, 0.70, 0.16),
        m.SC: ("colature", 128, 0.22, (0.36, 0.30, 0.22)), m.LA: ("rumore", 256, 0.16, 0.12), m.RO: rumore(0.2, 0.05),
        m.BU: rumore(0.02, 0.0), m.SE: rumore(0.2, 0.0), m.TE: rumore(0.15, 0.0), m.LE: ("colature", 128, 0.2, (0.24, 0.17, 0.11)), m.FE: rumore(0.03, 0.0), m.VI: rumore(0.2, 0.05), m.VF: rumore(0.15, 0.0), m.RS: rumore(0.15, 0.05), m.RF: rumore(0.12, 0.0)})
    # muri visti da lontano, e dietro le pietre del terrapieno: lo stesso pietrame, disegnato (2 metri per lato, si ripete senza giunte)
    n, rng = 256, np.random.default_rng(SEME)
    y, x = np.mgrid[0:n, 0:n] / n
    p = np.array([((k + (r % 2) * 0.5 + rng.uniform(-0.28, 0.28)) / 5, (r + 0.5 + rng.uniform(-0.2, 0.2)) / 10) for r in range(10) for k in range(5)])
    giro = lambda a: np.abs(a - np.round(a))
    d = np.sort(np.hypot(giro(x[..., None] - p[:, 0]), 1.45 * giro(y[..., None] - p[:, 1])), axis=2)
    fuga = np.clip((d[..., 1] - d[..., 0] - 0.012) / 0.03, 0, 1)[..., None]
    for img in (immagini[m.PN], immagini[m.PO]):
        px = np.array(img.pixels[:], np.float32).reshape(n, n, 4)
        px[..., :3] *= fuga + (1 - fuga) * np.array((0.88, 0.76, 0.62))
        img.pixels[:] = px.ravel()
        img.save()
    return immagini


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.PN, m.CE, m.LA, m.PO, m.PC, m.CO, m.SC))
    ob["lod1_via"] = ",".join((m.VF, m.TE, m.CI, m.BI, m.MO, m.PE, m.PI, m.LE, m.SE, m.RF, m.FE))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-6.0))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
