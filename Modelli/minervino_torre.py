"""
Torre Minervino (Santa Cesarea Terme, Cinquecento) com'è oggi: il cono di pietrame restaurato nel 2009-10, sull'orlo della scogliera,
con la porta rotta, l'orlo in pendenza con lo strappo e i capperi nati fra le pietre.

Fronte = la porta, rivolta a nord: x corre a destra di chi la guarda (verso terra, ponente), d verso chi guarda. L'origine è l'asse della torre.
Gli angoli g sono in gradi attorno all'asse, 0 = porta, positivi verso il mare (levante).

    blender -b Modelli/minervino_torre.blend --python Modelli/minervino_torre.py [-- bozza]
    blender -b Modelli/minervino_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/minervino_torre/LEGGIMI.md.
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

ID, SEME = "minervino_torre", 1569
PIETRA = (0.74, 0.67, 0.55)
m = tc.materiali("tmin_", {
    **{n: PIETRA for n in ("PO", "PN", "PC", "CI", "PE", "PI")},
    "BI": (0.47, 0.38, 0.27),           # il fondo delle fughe vecchie, scavate
    "SL": (0.64, 0.54, 0.39),           # la malta nuova della parete rifatta
    "MO": (0.60, 0.55, 0.45),           # l'intonaco vecchio rimasto
    "SC": (0.58, 0.44, 0.31),           # dentro la porta: terra rossa e malta
    "CE": (0.62, 0.59, 0.52),           # il massetto in cima
    "LA": (0.66, 0.55, 0.42),           # la terra battuta attorno
    "SE": (0.36, 0.40, 0.19), "TE": (0.60, 0.54, 0.33), "RO": (0.69, 0.67, 0.62), "LE": (0.36, 0.30, 0.24), "FE": (0.35, 0.33, 0.30),
    "VI": (0.12, 0.23, 0.09), "VF": (0.24, 0.38, 0.14),
})
P = kit.P
RAGGI = ((-1.5, 4.62), (0.0, 4.47), (2.0, 4.24), (5.0, 3.82), (8.0, 3.38), (8.7, 3.25), (9.1, 3.26), (11.0, 3.33))
# l'orlo, letto su sette foto: g -> quota. Lo strappo è fra -15 e -9; il lato mare (60-160) non si vede in nessuna foto
ORLO = ((-180, 10.45), (-165, 10.75), (-150, 10.55), (-128, 10.25), (-110, 9.95), (-92, 9.72), (-76, 9.5), (-58, 9.18), (-43, 9.02), (-22, 8.98), (-14.5, 9.02), (-13.8, 9.3), (-9.5, 9.45),
        (-8.5, 9.72), (-4, 9.88), (8, 9.84), (20, 9.74), (40, 9.62), (62, 9.75), (90, 10.05), (120, 10.2), (150, 10.3), (180, 10.45))
PORTA = ((0.0, -0.80, 0.70), (0.35, -0.86, 0.80), (1.0, -0.92, 0.92), (1.35, -0.88, 0.90), (1.65, -0.70, 0.74), (1.85, -0.45, 0.48), (1.97, -0.12, 0.15))      # quota, sinistra, destra
FONDO_PORTA = 2.75                          # dove finisce la nicchia, dall'asse


def raggio(z):
    return lin(z, RAGGI)


def orlo(g):
    g = (g + 180) % 360 - 180
    return lin(g, ORLO) + 0.05 * onda(g / 5.0, 0.5, 77)


def punto(g, z, o=0.0):
    r, a = raggio(z) + o, math.radians(g)
    return P(-r * math.sin(a), z, r * math.cos(a))


def in_porta(g, z, largo=0.0):
    g = (g + 180) % 360 - 180
    if abs(g) > 40 or z > PORTA[-1][0] + largo:
        return False
    x, zz = -raggio(z) * math.sin(math.radians(g)), min(z, PORTA[-1][0])
    return lin(zz, [(q[0], q[1]) for q in PORTA]) - largo < x < lin(zz, [(q[0], q[2]) for q in PORTA]) + largo


def rifatta(g, z):
    """la parete di ponente ricostruita nel restauro: pietre a filo della malta. Sopra si allarga fino allo strappo."""
    g = (g + 180) % 360 - 180
    a = lin(z, ((0.0, -121), (3.0, -120), (5.0, -125), (7.5, -127), (8.7, -122), (8.8, -132), (11, -132)))
    b = lin(z, ((0.0, -74), (1.3, -71), (2.6, -64), (4.1, -65), (6.0, -66), (7.8, -58), (8.8, -44), (9.0, -16), (11, -16)))
    return a + 1.5 * onda(z * 1.5, 0, 5) < g < b + 2.5 * onda(z * 1.5, 0, 6)


def intonaco(g, z):
    """0-1: quanto intonaco vecchio è rimasto. Fra la porta e la parete rifatta una fascia alta; altrove chiazze."""
    g = (g + 180) % 360 - 180
    f = max(0.0, 1 - abs(g + 53 + 2 * onda(z, 0, 9)) / 15) * lin(z, ((0.3, 0.0), (1.0, 1.0), (5.0, 1.0), (6.5, 0.0)))
    s = 0.75 * max(0.0, 1 - abs(abs(g) - 172) / 45) * lin(z, ((1.0, 0.0), (2.0, 1.0), (8.0, 1.0), (8.7, 0.3)))      # a mezzogiorno, dalle foto del 2008
    return max(f, s) * (0.8 + 0.6 * onda(g / 7, z / 0.6, 12))


# ---- le pietre: celle attorno a punti sparsi, ognuna un poligono in rilievo -----------------------------------------------------
def celle(caso):
    """[(g0, z0, [(u, z)...])]: u = metri lungo il muro da g0. Punti in corsi irregolari, poi ogni cella tagliata a metà strada dalle vicine."""
    punti, z, corsi = [], -0.75, []
    while z < 10.95:
        h = caso.uniform(0.13, 0.25)
        giro, u, riga = 2 * math.pi * raggio(z), 0.0, []
        sfasa = caso.uniform(0, 360)
        while u < giro - 0.12:
            largo = caso.uniform(0.16, 0.28) if caso.random() < 0.3 else caso.uniform(0.32, 0.62)
            g, zz = sfasa + 360 * (u + largo / 2) / giro, z + h / 2 + caso.gauss(0, 0.03)
            if largo > 0.3 and h > 0.21 and caso.random() < 0.28:         # due pietre basse una sull'altra
                riga += [((g + 180) % 360 - 180, zz + 0.06), ((g + 2 + 180) % 360 - 180, zz - 0.06)]
            else:
                riga.append(((g + 180) % 360 - 180, zz))
            u += largo
        corsi.append(riga)
        punti += riga
        z += h
    vaschette = {}
    for g, z in punti:
        vaschette.setdefault((int((g + 180) // 12), int(z // 0.6)), []).append((g, z))
    for g0, z0 in punti:
        k = math.radians(1) * raggio(z0)
        poli = [(-0.5, -0.4), (0.5, -0.4), (0.5, 0.4), (-0.5, 0.4)]
        a, b = int((g0 + 180) // 12), int(z0 // 0.6)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for g, z in vaschette.get(((a + i) % 30, b + j), ()):
                    u, w = ((g - g0 + 180) % 360 - 180) * k, z - z0
                    if (u or w) and abs(u) < 1 and abs(w) < 0.8:
                        w2 = w * 2.1                       # le vicine di sopra e di sotto contano di più: pietre coricate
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


def semplice(poli, minimo):
    """toglie i lati troppo corti."""
    fuori = []
    for p in poli:
        if not fuori or math.dist(p, fuori[-1]) > minimo:
            fuori.append(p)
    if len(fuori) > 3 and math.dist(fuori[0], fuori[-1]) < minimo:
        fuori.pop()
    return fuori


def pietre():
    caso = random.Random(SEME)
    for g0, z0, k, poli in celle(caso):
        if z0 > orlo(g0) - 0.03 or z0 < -0.45 or in_porta(g0, z0, 0.03):
            continue
        poli = semplice(poli, 0.055)
        if len(poli) < 3:
            continue
        cx, cz = sum(p[0] for p in poli) / len(poli), sum(p[1] for p in poli) / len(poli)
        nuova, vecchio = rifatta(g0, z0), intonaco(g0, z0)
        if vecchio > 0.55 and caso.random() < 0.72:
            continue                                         # coperta dall'intonaco
        su, giu = z0 > orlo(g0) - 0.25, z0 < 1.0
        if nuova:
            fuga, alto, tondo = 0.008, caso.uniform(0.006, 0.022), 0.02
        else:
            fuga, alto, tondo = 0.0, caso.uniform(0.005, 0.07), 0.026
            if vecchio > 0.3:
                alto = caso.uniform(0.03, 0.055)
        if su:
            alto += caso.uniform(-0.03, 0.02)
        if giu and not nuova:
            alto += 0.02
        n, v = len(poli), []
        inclina, storta = caso.uniform(-0.17, 0.17), caso.uniform(-0.2, 0.2)
        for bordo, o in ((fuga, -0.05), (fuga + tondo, alto)):
            for x, y in poli:
                l = math.hypot(x - cx, y - cz) or 1
                f = max(0.3, 1 - bordo * 1.25 / l)
                xx, yy = cx + (x - cx) * f, cz + (y - cz) * f
                q = o + ((xx - cx) * inclina + (yy - cz) * storta if o > 0 else 0)
                zz = min(z0 + yy, orlo(g0 + xx / k) + 0.03)
                v.append(punto(g0 + xx / k, zz, q))
        # u cresce con g, cioè verso sinistra di chi guarda: il giro va rovesciato
        a, b = caso.uniform(-0.03, 0.03), caso.uniform(-0.02, 0.02)
        v.append(punto(g0 + (cx + a) / k, min(z0 + cz + b, orlo(g0) + 0.02), alto + caso.uniform(0.01, 0.022 if nuova else 0.045)))      # la gobba
        kit.add(m.CI, v, [[n + (i + 1) % n, n + i, 2 * n] for i in range(n)] + [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)])


def fondo():
    """la malta dietro le pietre: un guscio chiuso di spicchi, bucato alla porta, spesso 60 cm."""
    nu, passo = 96, 0.36
    zs = [-1.4, -0.3] + [passo * i for i in range(31)]
    gg = [360 * i / nu for i in range(nu)]

    def quota(i, j):
        return min(zs[j], orlo(gg[i % nu]) - 0.02)

    def fuori(i, j):
        g, z = gg[i % nu], quota(i, j)
        q = intonaco(g, z)
        return punto(g, z, 0.0 if rifatta(g, z) else (0.045 + 0.02 * onda(g / 3, z * 3, 21) if q > 0.5 else 0.02 if q > 0.3 else -0.012))
    for i in range(nu):
        for j in range(len(zs) - 1):
            z, z1 = zs[j], zs[j + 1]
            g = gg[i] + 180 / nu
            if min(quota(i, j + 1) - quota(i, j), quota(i + 1, j + 1) - quota(i + 1, j)) < 0.01 and max(quota(i, j + 1) - quota(i, j), quota(i + 1, j + 1) - quota(i + 1, j)) < 0.01:
                continue
            zm = (z + z1) / 2
            if z > -0.5 and any(in_porta(g + a * 180 / nu, max(b, 0.05), 0.12) for a in (-1, 0, 1) for b in (z, zm, z1)):
                continue
            mat = m.SL if rifatta(g, zm) else m.MO if intonaco(g, zm) > 0.3 else m.BI
            a, b, c, d = fuori(i, j), fuori(i + 1, j), fuori(i + 1, j + 1), fuori(i, j + 1)
            dentro = [punto(gg[(i + s) % nu], quota(i + s, j + t), -0.6) for s, t in ((0, 0), (1, 0), (1, 1), (0, 1))]
            kit.add(mat, [a, b, c, d] + dentro, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def nicchia():
    """il vano dietro la porta: entra per un metro e mezzo e si chiude, con la volta sbozzata."""
    giro = [(x0, z) for z, x0, _ in PORTA] + [(x1, z) for z, _, x1 in PORTA[::-1]]
    n, v = len(giro), []
    prof = ((None, 1.6), (None, 1.04), (3.75, 1.04), (3.25, 1.0), (FONDO_PORTA, 0.80))
    caso = random.Random(SEME + 3)
    for d, k in prof:
        for x, z in giro:
            xx, zz = x * k, z * min(k, 1.3) if z > 0.1 else 0.075
            if d is None:
                dd = math.sqrt(raggio(zz) ** 2 - xx * xx) - (0.03 if k > 1.2 else 0.06)
            else:
                dd = d + caso.uniform(-0.06, 0.06)
                xx, zz = xx + caso.uniform(-0.05, 0.05), zz + caso.uniform(-0.04, 0.04) * (z > 0.1)
            v.append(P(xx, zz, dd))
    f = []
    for a in range(len(prof) - 1):
        f += [[a * n + i, a * n + (i + 1) % n, (a + 1) * n + (i + 1) % n, (a + 1) * n + i] for i in range(n)]
    f.append([(len(prof) - 1) * n + i for i in range(n)])
    # guscio chiuso: lo stesso giro, 20 cm più fuori
    o = len(v)
    for a, (d, k) in enumerate(prof):
        for x, z in giro:
            dd = (math.sqrt(raggio(z) ** 2 - (x * (k + 0.2)) ** 2) - (0.1 if k > 1.2 else 0.3)) if d is None else d - (0.25 if a == len(prof) - 1 else 0)
            v.append(P(x * (k + 0.2), -0.25 if z < 0.1 else z * min(k, 1.3) + 0.2, dd))
    f = [q[::-1] for q in f] + [[o + i for i in q] for q in f] + [[i, (i + 1) % n, o + (i + 1) % n, o + i] for i in range(n)]
    kit.add(m.BI, v, f[:n])                                 # la mazzetta attorno al buco, dietro le pietre
    kit.add(m.SC, v, f[n:])
    for x, z, d, l in ((-0.35, 0.1, 4.1, 0.34), (0.25, 0.08, 4.25, 0.3), (0.55, 0.12, 3.9, 0.26), (-0.05, 0.1, 3.6, 0.3), (-0.6, 0.09, 3.5, 0.28)):
        tc.masso(m.CI, x, d, z, l / 2, int(x * 100) + 700, 0.6, 7)


def cima():
    """il massetto in pendenza dentro l'orlo."""
    nu, giri = 60, (0.4, 0.72, 0.9, 1.0)
    v, f = [P(0, 9.72, 0)], []
    dolce = lambda g, w: sum(orlo(g + w * k / 4) for k in range(-4, 5)) / 9
    for r in giri:
        for i in range(nu):
            g = 360 * i / nu
            a, rr = math.radians(g), 3.21 * r
            z = {0.4: 9.72 + (dolce(g, 60) - 9.72) * 0.4, 0.72: 9.72 + (dolce(g, 45) - 9.72) * 0.72, 0.9: dolce(g, 12) - 0.03, 1.0: orlo(g) + 0.01}[r]
            v.append(P(-rr * math.sin(a), z + (0.04 * onda(rr * math.cos(a), rr * math.sin(a), 8) if r < 0.9 else 0), rr * math.cos(a)))
    su = len(v)
    v += [P(q[0], q[2] - 0.5, -q[1]) for q in v]
    for a, b in ((0, 1), (su, -1)):
        q = [[a, a + 1 + (i + 1) % nu, a + 1 + i] for i in range(nu)]
        q += [[a + 1 + k * nu + i, a + 1 + k * nu + (i + 1) % nu, a + 1 + (k + 1) * nu + (i + 1) % nu, a + 1 + (k + 1) * nu + i] for k in range(3) for i in range(nu)]
        f += q if b > 0 else [w[::-1] for w in q]
    o = 1 + 3 * nu
    f += [[o + i, su + o + i, su + o + (i + 1) % nu, o + (i + 1) % nu] for i in range(nu)]
    kit.add(m.CE, v, f)


def cordolo():
    """quel che resta del cordone, da libeccio verso il mare."""
    caso, g = random.Random(SEME + 7), -122.0
    while g > -222:
        b = g - caso.uniform(5, 9)
        z, h, s = 8.98 + 0.05 * onda(g / 9, 0, 3), caso.uniform(0.09, 0.12), caso.uniform(0.09, 0.12)
        if not (-186 < g < -178 or -209 < g < -203):         # due pezzi caduti
            v = [punto(q, zz, o) for q in (g - 0.12, b + 0.12) for zz, o in ((z, -0.2), (z, s * 0.75), (z + h * 0.35, s), (z + h, s * 0.9), (z + h, -0.2))]
            kit.add(m.PN, v, [[0, 1, 2, 3, 4], [9, 8, 7, 6, 5]] + [[i, 5 + i, 5 + (i + 1) % 5, (i + 1) % 5] for i in range(5)])
        g = b


# ---- piante, terra, staccionata -----------------------------------------------------------------------------------------------
# (g, quota, raggio) letti sulle foto 7, 12, 23 e 4
CAPPERI = ((10, 8.6, 0.30), (-23, 8.4, 0.40), (-33, 7.8, 0.36), (-38, 7.4, 0.28), (-49, 8.45, 0.34), (-40, 8.35, 0.28), (-63, 7.4, 0.44), (-56, 8.5, 0.24), (-24, 7.3, 0.27), (-41, 8.3, 0.24), (-53, 6.6, 0.30),
           (47, 7.5, 0.36), (43, 7.1, 0.22), (-16, 5.7, 0.30), (38, 6.7, 0.2), (-27, 4.0, 0.2), (-27, 4.6, 0.24), (-33, 5.2, 0.17), (-67, 1.4, 0.36), (-50, 1.1, 0.24), (-62, 0.5, 0.24), (-126, 6.4, 0.2),
           (-41, 5.4, 0.21), (-40, 4.7, 0.2), (33, 5.9, 0.15), (28, 5.0, 0.14), (55, 6.2, 0.18), (22, 8.9, 0.14), (-74, 8.35, 0.2), (60, 1.2, 0.22), (85, 7.8, 0.3), (110, 6.4, 0.22), (140, 7.0, 0.26))


def verde():
    caso = random.Random(SEME + 40)
    for i, (g, z, r) in enumerate(CAPPERI):
        for k in range(3 if r > 0.29 else 2 if r > 0.2 else 1):
            q = r * caso.uniform(0.55, 0.8)
            x, y, zz = punto(g + caso.uniform(-1, 1) * r * 9, z - q * 0.8 - 0.3 * k * r + caso.uniform(0, 0.4) * r, q * 0.25)
            tc.cespo(m, x, -y, q, q * 1.5, SEME + 500 + i * 5 + k, foglie=int(30 * r / 0.3), z0=zz)
    for i in range(7):                                       # ciuffi in cima
        g = caso.uniform(-100, 40)
        ciuffo(-2.6 * math.sin(math.radians(g)), 2.6 * math.cos(math.radians(g)), orlo(g) - 0.12, 0.22, 0.4, SEME + 600 + i, 22)
    for i in range(46):                                      # erba al piede e sul ripiano
        g = caso.uniform(0, 360)
        if abs((g + 180) % 360 - 180) < 16:
            continue
        r = 4.62 + abs(caso.gauss(0, 0.25)) if i < 34 else caso.uniform(5.6, 7.6)
        x, d, q = -r * math.sin(math.radians(g)), r * math.cos(math.radians(g)), caso.uniform(0.16, 0.36)
        if i % 3:
            tc.cespo(m, x, d, q, q * 0.7, SEME + 800 + i, foglie=26, z0=suolo(x, d) - 0.04, scuro=m.SE)
        else:
            ciuffo(x, d, suolo(x, d), 0.25, 0.4, SEME + 900 + i, 22)


def ciuffo(x, d, z, r, h, seme, n=30):
    """erba secca: fili sottili che si aprono."""
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.02
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


TER = None


def suolo(x, d):
    """la terra battuta: tre dita sopra il terreno del gioco, e verso l'orlo si perde sotto."""
    r = math.hypot(x, d)
    return TER(x, d) + 0.05 + 0.03 * onda(x, d, 61) - 0.22 * max(0.0, (r - 6.4 - 0.9 * onda(math.atan2(d, x) * 2.2 + 9, 0, 62)) / 0.8)


def terra():
    nu, giri = 40, (3.6, 4.6, 5.4, 6.2, 7.0, 7.9)
    v = [P(r * math.cos(2 * math.pi * i / nu), suolo(r * math.cos(2 * math.pi * i / nu), r * math.sin(2 * math.pi * i / nu)), r * math.sin(2 * math.pi * i / nu)) for r in giri for i in range(nu)]
    n = len(v)
    v += [(x, y, z - 0.35) for x, y, z in v]
    q = [[k * nu + i, k * nu + (i + 1) % nu, (k + 1) * nu + (i + 1) % nu, (k + 1) * nu + i] for k in range(len(giri) - 1) for i in range(nu)]
    o = (len(giri) - 1) * nu
    lati = [[a + i, n + a + i, n + a + (i + 1) % nu, a + (i + 1) % nu][::s] for a, s in ((o, 1), (0, -1)) for i in range(nu)]
    kit.add(m.LA, v, q + [[n + i for i in w][::-1] for w in q] + lati)
    caso = random.Random(SEME + 90)
    for i in range(34):                                      # roccia che affiora, più fitta verso il mare
        g = caso.gauss(95, 45) if i < 26 else caso.uniform(0, 360)
        r, s = caso.uniform(5.7, 9.0), caso.uniform(0.18, 0.62)
        if abs((g + 180) % 360 - 180) < 22:
            r = max(r, 7.6)
        x, d = -r * math.sin(math.radians(g)), r * math.cos(math.radians(g))
        tc.masso(m.RO, x, d, TER(x, d) - 0.02, s, SEME + 950 + i, caso.uniform(0.3, 0.6), 8)


PALI = [(g, r) for g, r in ((28, 9.4), (42, 8.7), (57, 8.3), (73, 8.1), (90, 8.0), (107, 8.0), (124, 8.2), (140, 8.6), (155, 9.2))]


def staccionata():
    """i pali di legno con la catena, sull'orlo verso il mare."""
    caso, cime = random.Random(SEME + 95), []
    for g, r in PALI:
        x, d = -r * math.sin(math.radians(g)), r * math.cos(math.radians(g))
        z, a, b = TER(x, d), caso.uniform(-0.04, 0.04), caso.uniform(-0.04, 0.04)
        n = 6
        v = [P(x + a * t + 0.055 * math.cos(6.283 * i / n), z + h, d + b * t + 0.055 * math.sin(6.283 * i / n)) for h, t in ((-0.4, 0), (1.05, 1)) for i in range(n)]
        kit.add(m.LE, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
        cime.append((x + a, z + 0.94, d + b))
    for (xa, za, da), (xb, zb, db) in zip(cime, cime[1:]):
        k, p = 6, []
        for i in range(k + 1):
            t = i / k
            p.append((xa + (xb - xa) * t, za + (zb - za) * t - 0.9 * t * (1 - t), da + (db - da) * t))
        v = [P(x + ox, z + oz, d + od) for x, z, d in p for ox, oz, od in ((-0.012, -0.01, -0.012), (0.012, -0.01, 0.012), (0, 0.014, 0))]
        kit.add(m.FE, v, [[3 * i + j, 3 * i + (j + 1) % 3, 3 * i + 3 + (j + 1) % 3, 3 * i + 3 + j] for i in range(k) for j in range(3)])


def spicchio(g0, g1, r, z0, z1, dentro=0.0):
    f = lambda g, z, q: P(-q * math.sin(math.radians(g)), z, q * math.cos(math.radians(g)))
    v = [f(g, z, q) for z, k in ((z0, 0.0), (z1, 1.0)) for g, q in ((g0, dentro), (g0, r[int(k)]), (g1, r[int(k)]), (g1, dentro))]
    kit.add(m.PO, v, [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])


def urto():
    for i in range(12):
        a, b = 15 + 27.5 * i, 15 + 27.5 * (i + 1)
        spicchio(a, b, (raggio(-1), raggio(2.0)), -1.0, 2.0, 0.6)
    spicchio(-15, 15, (FONDO_PORTA, FONDO_PORTA), -1.0, 2.0, 0.6)
    n = 12
    for z0, z1 in ((2.0, 8.7), (8.7, 10.2)):
        v = [P(r * math.cos(6.2832 * i / n), z, r * math.sin(6.2832 * i / n)) for z, r in ((z0, raggio(z0)), (z1, raggio(z1))) for i in range(n)]
        kit.add(m.PO, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])


def torre():
    global TER
    TER = tc.terreno(ID)
    sol = scultura.collisioni_inizio()
    sol(False)
    fondo()
    pietre()
    nicchia()
    cima()
    cordolo()
    terra()
    verde()
    staccionata()
    tc.solo_urto(urto)


def da_lontano():
    """al posto delle pietre: lo stesso profilo, a 40 lati, con la pietra disegnata nella texture."""
    n = 40
    zs = (-1.0, 0.4, 1.2, 2.0, 5.0, 8.0, 8.9)
    for i in range(n):
        g0, g1 = 360 * i / n, 360 * (i + 1) / n
        for z0, z1 in list(zip(zs, zs[1:])) + [(8.9, None)]:
            if z1 is not None and in_porta((g0 + g1) / 2, max((z0 + z1) / 2, 0.1), 0.05):
                continue
            a, b = (z1, z1) if z1 is not None else (orlo(g0), orlo(g1))
            v = [punto(g0, z0, 0.03), punto(g1, z0, 0.03), punto(g1, b, 0.03), punto(g0, a, 0.03)]
            scultura._LONTANO.append((m.PN, v, [[3, 2, 1, 0]]))


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    pietre_ = ("rumore", 256, 0.11, 0.02)
    immagini = scultura.pietre_texture("tmin_", SEME, {
        m.CI: pietre_, m.PN: ("rumore", 256, 0.11, 0.01), m.BI: rumore(0.2, 0.02), m.SL: rumore(0.14, 0.02), m.MO: ("rumore", 256, 0.2, 0.04), m.SC: rumore(0.2, 0.03),
        m.CE: rumore(0.2, 0.03), m.LA: rumore(0.15, 0.04), m.RO: rumore(0.22, 0.05), m.SE: rumore(0.2, 0.03), m.TE: rumore(0.15, 0.0), m.LE: rumore(0.15, 0.0), m.VI: rumore(0.2, 0.05), m.VF: rumore(0.15, 0.0)})
    # la torre vista da lontano: lo stesso pietrame, disegnato (2 metri per lato, si ripete senza giunte)
    n, rng, img = 256, np.random.default_rng(SEME), immagini[m.PN]
    y, x = np.mgrid[0:n, 0:n] / n
    p = np.array([((k + (r % 2) * 0.5 + rng.uniform(-0.28, 0.28)) / 5, (r + 0.5 + rng.uniform(-0.2, 0.2)) / 10) for r in range(10) for k in range(5)])
    giro = lambda a: np.abs(a - np.round(a))
    d = np.sort(np.hypot(giro(x[..., None] - p[:, 0]), 1.45 * giro(y[..., None] - p[:, 1])), axis=2)
    fuga = np.clip((d[..., 1] - d[..., 0]) / 0.03, 0, 1)
    px = np.array(img.pixels[:], np.float32).reshape(n, n, 4)
    px[..., :3] *= (0.62 + 0.38 * fuga)[..., None]
    img.pixels[:] = px.ravel()
    img.save()
    return immagini


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.LA, m.PN, m.CE, m.SC))
    ob["lod1_via"] = ",".join((m.VF, m.TE, m.CI, m.BI, m.SL, m.MO, m.FE))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-1.5, tieni=lambda c: math.hypot(c[0], c[1]) > 4.4 and abs(c[2] - suolo(c[0], -c[1])) < 0.06))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
