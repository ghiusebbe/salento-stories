"""
Torre Capo Lupo (Marittima di Diso, primo Cinquecento), com'è oggi: tonda e piccola, a scarpa fino al cordone; il piano di sopra è rotto verso terra,
dove resta lo stipite di conci della porta, basso a tramontana, e verso il mare la finestra è diventata uno squarcio. Capperi appesi sul lato del mare.

Fronte = ponente: x corre a destra di chi lo guarda (sud), d verso chi guarda (ovest). L'origine è l'asse della torre.
Gli azimut sono veri (0 = nord, 90 = est). giro(a) = gradi dallo stipite, andando a ponente, mezzogiorno, levante, tramontana.
Il rudere è un volume "scavato" (corpo(): positivo dentro la pietra), come a Torre Diso: se ne ricava la pelle e la pelle si riveste di pietre.

    blender -b Modelli/diso_torre_capo_lupo.blend --python Modelli/diso_torre_capo_lupo.py [-- bozza]
    blender -b Modelli/diso_torre_capo_lupo.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/diso_torre_capo_lupo/LEGGIMI.md.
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

ID, SEME = "diso_torre_capo_lupo", 1540
PIETRA = (0.73, 0.67, 0.55)
m = tc.materiali("tlup_", {
    **{n: PIETRA for n in ("PO", "PN", "CI")},
    "PC": (0.73, 0.68, 0.57),           # conci: cordone, fasce, catene, stipite
    "PE": (0.60, 0.51, 0.39),           # la malta
    "SC": (0.62, 0.48, 0.35),           # la malta di terra rossa, verso ponente
    "CE": (0.72, 0.61, 0.47),           # le pietre sporche di quella terra
    "PI": (0.75, 0.68, 0.57),           # l'intonaco rimasto
    "CO": (0.30, 0.24, 0.18),
    "RO": (0.76, 0.73, 0.66),           # la roccia bianca attorno
    "LA": (0.42, 0.37, 0.24), "TE": (0.64, 0.57, 0.37), "SE": (0.36, 0.28, 0.20),      # terra, erba secca, rami secchi
    "VI": (0.13, 0.20, 0.09), "VF": (0.28, 0.38, 0.15),
})
Z0 = -0.25                                  # la quota 0 delle misure sul terreno del gioco
P = lambda x, z, d: kit.P(x, z + Z0, d)
STIPITE, BRECCIA, SALA = -62.0, 152.0, 22.0          # azimut: stipite della porta, squarcio verso il mare, giacitura della sala
RAGGI = ((-1.5, 3.80), (0.0, 3.67), (1.6, 3.53), (3.25, 3.34), (4.7, 3.11), (4.9, 3.08), (5.5, 3.07), (6.6, 3.04), (8.6, 2.98))
# la cima del muro: gradi dallo stipite -> quota
CIMA = ((0, 7.93), (12, 7.97), (15, 8.1), (18, 8.42), (24, 8.3), (30, 8.27), (46, 8.3), (56, 8.17), (68, 8.25), (76, 8.03), (81, 8.22), (92, 8.5), (98, 8.33), (108, 8.3), (128, 8.35), (145, 8.2), (158, 8.3), (172, 8.05), (183, 7.55),
        (192, 7.4), (201, 7.2), (208, 6.75), (214, 6.25), (240, 6.1), (265, 6.2), (278, 6.32), (291, 6.15), (301, 5.9), (306, 5.6), (312, 5.3), (318, 4.9), (323, 4.6), (328, 4.42), (360, 4.42))
SQUARCIO = ((5.88, 0.0), (5.98, 0.42), (6.3, 0.6), (6.8, 0.66), (7.2, 0.5), (7.5, 0.28), (7.78, 0.0))         # quota -> mezza larghezza
CATENE = ((-127.0, 5.34, 8.3), (-174.0, 5.34, 8.4), (102.0, 5.34, 8.2))
# azimut, quota, mezza larghezza, quanto pendono, rami vivi, foglie, rami secchi
CAPPERI = ((-151, 5.2, 0.45, 0.95, 10, 7, 50), (-163, 4.5, 0.62, 1.25, 46, 14, 36), (174, 4.75, 0.6, 1.1, 46, 14, 40), (162, 4.7, 0.65, 1.5, 34, 13, 80), (150, 4.5, 0.5, 1.4, 16, 10, 60), (-171, 3.1, 0.46, 1.45, 40, 13, 36), (164, 2.5, 0.35, 0.7, 6, 8, 34),
           (118, 4.5, 0.5, 1.0, 26, 12, 34), (84, 4.3, 0.42, 0.8, 24, 12, 16), (-57, 4.45, 0.32, 0.65, 3, 6, 46))
MACCHIA = ((62, 5.6, 0.7, 0.9), (75, 6.6, 0.8, 0.8), (92, 6.0, 0.75, 0.75), (108, 6.9, 0.8, 0.7), (45, 6.8, 0.75, 1.0), (20, 6.2, 0.55, 0.6), (128, 6.6, 0.7, 0.8), (-160, 8.0, 0.7, 0.9), (-20, 7.4, 0.5, 0.5), (150, 7.6, 0.6, 0.6))         # azimut, distanza, raggio, altezza
CORDONE, FASCIA = (4.80, 5.07), (4.54, 5.34)


def lin(x, punti):
    if x <= punti[0][0]:
        return punti[0][1]
    for (a, p), (b, q) in zip(punti, punti[1:]):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return punti[-1][1]


def onda(u, z, seme):
    i, j = math.floor(u), math.floor(z)
    a, b = u - i, z - j
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    h = lambda x, y: math.sin(x * 127.1 + y * 311.7 + seme * 74.7) * 43758.5453 % 1.0 * 2 - 1
    return (h(i, j) * (1 - a) + h(i + 1, j) * a) * (1 - b) + (h(i, j + 1) * (1 - a) + h(i + 1, j + 1) * a) * b


def liscio(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def polare(x, d):
    """azimut e distanza dall'asse."""
    return math.degrees(math.atan2(-d, -x)), math.hypot(x, d)


def qui(a, r):
    a = math.radians(a)
    return -r * math.cos(a), -r * math.sin(a)


def giro(a):
    return (STIPITE - a) % 360


def scarto(a, b):
    return (a - b + 180) % 360 - 180


def raggio(z):
    return lin(z, RAGGI)


def dentro(x, d, z=0.0):
    """quanto si è dentro la sala quadrata; in alto i muri si chiudono: è l'attacco della volta."""
    a, r = polare(x, d)
    a = math.radians(a - SALA)
    l = 1.75 - 0.32 * liscio(7.0, 8.3, z)
    return min(l - abs(r * math.sin(a)), l - abs(r * math.cos(a)))


def riempimento(x, d):
    """la terra dentro: dalla soglia della porta sale verso il muro di fondo."""
    a, r = polare(x, d)
    t = r * math.cos(math.radians(a + 50))
    return 4.40 + 1.32 * liscio(2.7, -1.5, t) + 0.10 * onda(x * 1.1, d * 1.1, 61)


def corpo(x, z, d):
    """quanto si è dentro la pietra (metri, circa): positivo dentro."""
    a, r = polare(x, d)
    fuori = raggio(z) - r
    if fuori < -0.8:
        return fuori
    g = giro(a)
    h = g if g < 180 else g - 360
    alto = lin(g, CIMA)
    muro = min(fuori, (alto - z) * 0.85)
    if abs(h) < 60:                                     # la rottura della porta è un taglio netto, a piombo
        lato = r * math.sin(math.radians(h))
        muro = max(min(fuori, (4.42 - z) * 0.85), min(fuori, lato, (lin(max(h, 0), CIMA) - z) * 0.85)) if h > -32 else muro
    if z > 3.9:
        muro = min(muro, max(-dentro(x, d, z), riempimento(x, d) - z))
    if 5.7 < z < 8.0 and abs(scarto(a, BRECCIA)) < 40:
        u = abs(math.radians(scarto(a, BRECCIA)) * 3.0 + 0.12 * onda(z * 2.3, 1.5, 41))
        muro = min(muro, u - lin(z, SQUARCIO) - 0.07 * onda(z * 3.1, r * 2 + (3 if scarto(a, BRECCIA) > 0 else 0), 43) if 5.88 < z < 7.78 else 0.3)
    rotta = liscio(0.08, 0.4, fuori)                    # le rotture non sono mai lisce; la faccia di fuori sì
    return muro - 0.05 + (0.025 + 0.085 * rotta) * onda(x * 2.1 + z * 0.7, z * 2.3 + d * 1.9, 17)


def pavimento(x, z, d):
    """il suolo dentro e la soglia: terra ed erba, non muro."""
    a, r = polare(x, d)
    g = giro(a)
    if g > 326 and 3.9 < z < 4.75 and r < raggio(z) - 0.32:
        return True
    return dentro(x, d) > -0.12 and abs(z - riempimento(x, d)) < 0.28 and pende(x, z, d)[1] > 0.6


def intonaco(x, z, d):
    """0-1: l'intonaco del piano di sopra e la malta rimasta a filo sulla scarpa, dalla parte di mezzogiorno."""
    a, r = polare(x, d)
    if raggio(z) - r > 0.2:
        return 0.0
    if z > 5.3:
        q = 0.42 + 0.28 * liscio(46, 75, giro(a)) - 0.25 * liscio(150, 190, giro(a)) - 0.4 * liscio(10, 0, giro(a)) - 1.0 * liscio(0.35, 0.1, lin(giro(a), CIMA) - z)
        q -= 0.55 * max(0.0, 1 - math.hypot(scarto(a, -112) / 16, (z - 6.75) / 0.75)) + 0.5 * max(0.0, 1 - math.hypot(scarto(a, -134) / 9, (z - 6.0) / 0.9)) + 0.6 * max(0.0, 1 - math.hypot(scarto(a, -95) / 26, (z - 5.5) / 0.35))
        q -= 0.8 * liscio(28, 14, abs(scarto(a, BRECCIA)))
    elif z < 4.6:
        q = 0.05 + 0.5 * max(0.0, 1 - math.hypot(scarto(a, -138) / 26, (z - 1.6) / 2.2))
    else:
        return 0.0
    return max(0.0, min(1.0, q + 0.5 * onda(a / 13, z * 1.5, 23) + 0.35 * onda(a / 5, z * 3.4, 29)))


def rossa(x, z, d):
    """dove la malta è di terra rossa: chiazze sul fianco di ponente."""
    a, r = polare(x, d)
    if raggio(z) - r > 0.25:
        return z > 5.0 and onda(x * 1.3, z * 1.1 + d, 53) > 0.1
    q = max(1 - math.hypot(scarto(a, -98) / 30, (z - 2.5) / 1.7), 0.9 - math.hypot(scarto(a, -112) / 34, (z - 6.3) / 1.1))
    return q + 0.45 * onda(a / 9, z * 1.7, 57) > 0.32


def coperto(x, z, d):
    """dove davanti alla pelle ci sono i conci."""
    a, r = polare(x, d)
    g = giro(a)
    if raggio(z) - r > 0.3:
        return z > 5.05 and z < 7.95 and (g < 12 or g > 354) and raggio(z) - r < 0.62
    if (FASCIA[0] - 0.03 < z < 5.09 and g < 317) or (5.0 < z < FASCIA[1] + 0.03 and g < 304):
        return True
    if any(abs(math.radians(scarto(a, c)) * 3.05) < 0.27 and z0 < z < min(z1, lin(g, CIMA)) for c, z0, z1 in CATENE):
        return True
    return 5.05 < z < 7.95 and (g < 12.5 or g > 354)


def pende(x, z, d, e=0.12):
    """la direzione in fuori."""
    n = -np.array([corpo(x + e, z, d) - corpo(x - e, z, d), corpo(x, z + e, d) - corpo(x, z - e, d), corpo(x, z, d + e) - corpo(x, z, d - e)])
    l = np.linalg.norm(n)
    return n / l if l > 1e-6 else np.array([0.0, 1.0, 0.0])


def pelle():
    """superficie della forma, una maglia di quadri (surface nets) da 18 cm; rende i campioni per le pietre."""
    p = 0.16
    lx, lz = 4.16, (-1.1, 8.9)
    xs, zs = np.arange(-lx, lx + p, p), np.arange(lz[0], lz[1] + p, p)
    F = np.array([[[corpo(x, z, d) for d in xs] for z in zs] for x in xs])
    n, h = len(xs), len(zs)
    indice, v = {}, []
    spigoli = [(a, a | (1 << k)) for a in range(8) for k in range(3) if not a >> k & 1]
    segno = F > 0
    for i in range(n - 1):
        for j in range(h - 1):
            for k in range(n - 1):
                s = segno[i:i + 2, j:j + 2, k:k + 2]
                if s.all() or not s.any():
                    continue
                q, c = np.zeros(3), 0
                for a, b in spigoli:
                    A, C = (a & 1, a >> 1 & 1, a >> 2), (b & 1, b >> 1 & 1, b >> 2)
                    fa, fb = F[i + A[0], j + A[1], k + A[2]], F[i + C[0], j + C[1], k + C[2]]
                    if (fa > 0) != (fb > 0):
                        t = fa / (fa - fb)
                        q += np.array(A) + (np.array(C) - np.array(A)) * t
                        c += 1
                indice[i, j, k] = len(v)
                q = q / c * p + (xs[i], zs[j], xs[k])
                v.append(q)
    muro, malta, fondo, suolo = [], [], [], []        # fondo = la malta rossa
    for asse in range(3):
        o1, o2 = [(1, 2), (2, 0), (0, 1)][asse]
        for i in range(1, n - 1):
            for j in range(1, h - 1):
                for k in range(1, n - 1):
                    a = [i, j, k]
                    b = a[:]
                    b[asse] += 1
                    if b[0] >= n or b[1] >= h or b[2] >= n or segno[tuple(a)] == segno[tuple(b)]:
                        continue
                    giro = []
                    for e1, e2 in ((0, 0), (1, 0), (1, 1), (0, 1)):
                        c = a[:]
                        c[o1] -= e1
                        c[o2] -= e2
                        giro.append(indice.get(tuple(c)))
                    if None in giro:
                        continue
                    if not segno[tuple(a)]:
                        giro.reverse()
                    # (x, z, d) è una terna rovesciata rispetto a Blender: il giro si inverte
                    c = np.mean([v[q] for q in giro], axis=0)
                    (malta if intonaco(*c) > 0.5 else suolo if pavimento(*c) else fondo if rossa(*c) else muro).append(giro)
    # i ritagli d'intonaco di pochi quadretti si vedono come toppe: tornano muro
    vicine, visti = {}, set()
    for n_, q in enumerate(malta):
        for w in q:
            vicine.setdefault(w, []).append(n_)
    tieni = []
    for n_ in range(len(malta)):
        if n_ in visti:
            continue
        gruppo, coda = [], [n_]
        visti.add(n_)
        while coda:
            e = coda.pop()
            gruppo.append(e)
            for w in malta[e]:
                for y in vicine[w]:
                    if y not in visti:
                        visti.add(y)
                        coda.append(y)
        (tieni if len(gruppo) > 11 else muro).extend(malta[e] for e in gruppo)
    malta = tieni
    # si controlla il verso su una faccia: deve guardare in fuori
    q = muro[len(muro) // 2]
    a, b, c = (np.array(P(*v[w])) for w in q[:3])
    nn, cc = np.cross(b - a, c - a), pende(*np.mean([v[w] for w in q], axis=0))
    if nn @ (np.array(P(*(np.array([0, 0, 0]) + cc))) - np.array(P(0, 0, 0))) < 0:
        muro, malta, fondo, suolo = ([q[::-1] for q in g] for g in (muro, malta, fondo, suolo))
    kit.add(m.PE, [P(*q) for q in v], muro)
    for mat, giri in ((m.SC, fondo), (m.LA, suolo)):
        usati = sorted({w for q in giri for w in q})
        dove = {w: t for t, w in enumerate(usati)}
        kit.add(mat, [P(*v[w]) for w in usati], [[dove[w] for w in q] for q in giri])
    # l'intonaco: la stessa pelle, tre centimetri più in fuori, col bordo che torna al muro
    usati = sorted({w for q in malta for w in q})
    bordo = {w for g in (muro, fondo, suolo) for q in g for w in q}
    dove = {w: t for t, w in enumerate(usati)}
    kit.add(m.PI, [P(*(v[w] + pende(*v[w]) * (0.0 if w in bordo else 0.035))) for w in usati], [[dove[w] for w in q] for q in malta])
    return [np.array(q) for q in v], muro + malta + fondo


def grana(x, z, d):
    """mezza misura delle pietre: più grosse nella scarpa."""
    return 0.082 if z > 5 else 0.098


def pietre(v, facce):
    """un punto ogni pietra, sparso sulla pelle; ogni pietra è la zona più vicina al suo punto, tagliata a metà strada dalle vicine."""
    caso = random.Random(SEME + 1)
    candidati = []
    for q in facce:
        a, b, c, e = (v[w] for w in q)
        for _ in range(9):
            s, t = caso.random(), caso.random()
            candidati.append((a * (1 - s) + b * s) * (1 - t) + (e * (1 - s) + c * s) * t)
    caso.shuffle(candidati)
    # prima le grosse, poi le scaglie che riempiono i vuoti
    quote, misure = (0.004, 0.018, 0.05, 0.13, 0.35, 1.01), (2.0, 1.4, 1.05, 0.78, 0.58, 0.42)
    candidati = sorted(((next(g for p, g in zip(quote, misure) if i < p * len(candidati)), c) for i, c in enumerate(candidati)), key=lambda q: -q[0])
    lato, celle, punti = 0.5, {}, []
    chiave = lambda p: tuple(int(math.floor(w / lato)) for w in p)
    vicini = lambda p: (q for i in range(-1, 2) for j in range(-1, 2) for k in range(-1, 2) for q in celle.get((chiave(p)[0] + i, chiave(p)[1] + j, chiave(p)[2] + k), ()))
    for quanto, c in candidati:
        if c[1] < -0.9 or coperto(*c):
            continue
        r = grana(*c) * quanto * caso.uniform(0.9, 1.1)
        if r > 0.06:                                         # le grosse non devono salire sui conci
            t = np.array([-c[2], 0, c[0]]) / (math.hypot(c[0], c[2]) + 1e-6) * r * 1.1
            if any(coperto(*(c + e)) for e in (t, -t, (0, r * 0.8, 0), (0, -r * 0.8, 0))):
                continue
        # le distanze in verticale contano di più: le pietre stanno sdraiate
        if any(math.sqrt((c[0] - q[0][0]) ** 2 + (1.7 * (c[1] - q[0][1])) ** 2 + (c[2] - q[0][2]) ** 2) < r + q[1] for q in vicini(c)):
            continue
        q = (c, r, len(punti))
        celle.setdefault(chiave(c), []).append(q)
        punti.append(q)
    versi = [pende(*q[0]) for q in punti]
    for c, r, io in punti:
        n = versi[io]
        q = intonaco(*c)
        if q > 0.62 and caso.random() < 0.97 or (r < 0.07 and caso.random() < 0.10):
            continue                                         # affogata nell'intonaco, o caduta
        u = np.cross(n, (0, 1, 0)) if abs(n[1]) < 0.9 else np.array([math.cos(r * 99), 0, math.sin(r * 99)])
        u /= np.linalg.norm(u)
        u = u - n * (u @ n)
        w = np.cross(u, n)
        if w[1] < 0:
            w = -w
        k = 1.7 if abs(n[1]) < 0.75 else 1.0
        t = max(0.8, min(1.4, r / 0.12))
        poli = [(x * t, y * t) for x, y in ((-0.34, -0.24), (-0.2, -0.3), (0.2, -0.3), (0.34, -0.24), (0.34, 0.24), (0.2, 0.3), (-0.2, 0.3), (-0.34, 0.24))]
        for p, rp, altro in vicini(c):
            g = p - c
            if (g @ g) < 1e-9 or (g @ g) > 0.6 or versi[altro] @ n < 0.1:
                continue
            a, b = g @ u, g @ w
            b2 = b * k
            s = (a * a + b * b2) * r / (r + rp)
            f, nuovo = [a * x + b2 * y - s for x, y in poli], []
            for i in range(len(poli)):
                (xa, ya), (xb, yb), fa, fb = poli[i], poli[(i + 1) % len(poli)], f[i], f[(i + 1) % len(poli)]
                if fa <= 0:
                    nuovo.append((xa, ya))
                if fa * fb < 0:
                    t = fa / (fa - fb)
                    nuovo.append((xa + (xb - xa) * t, ya + (yb - ya) * t))
            poli = nuovo
            if len(poli) < 3:
                break
        netti = []
        for p in poli:
            if not netti or math.dist(p, netti[-1]) > 0.03:
                netti.append(p)
        if len(netti) > 3 and math.dist(netti[0], netti[-1]) < 0.03:
            netti.pop()
        if len(netti) < 3:
            continue
        cx, cy = sum(p[0] for p in netti) / len(netti), sum(p[1] for p in netti) / len(netti)
        alto = caso.uniform(0.015, 0.075) * (0.6 + 0.4 * r / 0.1)
        if q > 0.3:
            alto = 0.045
        ia, ib, tondo, z = caso.uniform(-0.25, 0.25), caso.uniform(-0.25, 0.25), caso.uniform(0.012, 0.04) * min(1, r / 0.08), []
        for rientra, o in ((0.002, -0.05), (0.006 + tondo, alto)):
            for x, y in netti:
                l = math.hypot(x - cx, y - cy) or 1
                f = max(0.35, 1 - rientra / l) * caso.uniform(0.86, 1.02)
                xx, yy = cx + (x - cx) * f, cy + (y - cy) * f
                z.append(c + u * xx + w * yy + n * (o + ((xx - cx) * ia + (yy - cy) * ib if o > 0 else 0)))
        for i in range(len(netti)):                          # sugli spigoli del muro la pietra non deve sporgere nel vuoto
            for _ in range(5):
                if corpo(*z[i]) > -0.13:
                    break
                for j in range(2):
                    h = c + n * ((z[j * len(netti) + i] - c) @ n)
                    z[j * len(netti) + i] = h + (z[j * len(netti) + i] - h) * 0.72
        z.append(c + u * cx + w * cy + n * (alto + caso.uniform(0.008, 0.035)))
        t = len(netti)
        gira = np.dot(np.cross(np.array(P(*(c + u))) - np.array(P(*c)), np.array(P(*(c + w))) - np.array(P(*c))), np.array(P(*(c + n))) - np.array(P(*c))) > 0
        f = [[t + i, t + (i + 1) % t, 2 * t] for i in range(t)] + [[i, (i + 1) % t, t + (i + 1) % t, t + i] for i in range(t)]
        # il poligono gira in senso antiorario nel piano (u, w)
        kit.add(m.CE if rossa(*c) and caso.random() < 0.75 else m.CI, [P(*q) for q in z], f if gira else [q[::-1] for q in f])


def blocco(mat, v):
    """otto spigoli (quattro sotto, quattro sopra), con le facce girate in fuori."""
    c, f = np.mean(v, axis=0), []
    for q in ([0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]):
        w = np.array([v[i] for i in q])
        f.append(q if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) - c) > 0 else q[::-1])
    kit.add(mat, [tuple(q) for q in v], f)


def concio(caso, a0, a1, z0, z1, o, dietro=0.32):
    """un concio curvo fra due azimut, coi bordi mangiati."""
    g, v = lambda q: caso.uniform(-q, q), []
    for z in (z0 + 0.006, z1 - 0.006):
        for a, s in ((a0, -dietro), (a1, -dietro), (a1, o), (a0, o)):
            zz = z + g(0.007)
            x, d = qui(a + g(0.12), raggio(zz) + s + (g(0.008) if s > 0 else 0))
            v.append(P(x, zz, d))
    blocco(m.PC, v)


def conci():
    caso = random.Random(SEME + 2)
    per_metro = math.degrees(1 / 3.08)
    # le due fasce, sotto e sopra il cordone
    for z0, z1, fine in ((FASCIA[0], CORDONE[0] + 0.03, 317), (CORDONE[1] - 0.03, FASCIA[1], 304)):
        g = 0.0
        while g < fine:
            l = min(caso.uniform(0.34, 0.74) * per_metro, fine - g)
            concio(caso, STIPITE - g, STIPITE - g - l + 0.2, z0, z1 + caso.uniform(-0.02, 0.02), caso.uniform(0.012, 0.035))
            g += l
    # il cordone: pezzi lunghi mezzo metro, tondi, consumati; alla catena di mezzogiorno ne manca uno
    g, zc = 0.0, sum(CORDONE) / 2
    while g < 314:
        l = min(caso.uniform(0.42, 0.7) * per_metro, 314 - g)
        a = STIPITE - g - l / 2
        if not -133.5 < scarto(a, 0) < -128:
            n, v, spessa = 9, [], caso.uniform(0.94, 1.04)
            for i in range(4):
                b = STIPITE - g - (l - 0.25) * i / 3 - 0.12
                k = spessa * caso.uniform(0.95, 1.03) * (0.93 if i in (0, 3) else 1)
                for j in range(n):
                    t = -math.pi / 2 + math.pi * j / (n - 1)
                    x, d = qui(b, raggio(zc) - 0.02 + 0.185 * math.cos(t) * k * caso.uniform(0.96, 1.02))
                    v.append(P(x, zc + 0.137 * math.sin(t) * k, d))
            f = [[i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j] for i in range(3) for j in range(n - 1)]
            w = np.array([v[q] for q in f[n // 2]])
            if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) * (1, 1, 0)) < 0:
                f = [q[::-1] for q in f]
            tappi = [list(range(n)), [3 * n + j for j in range(n)]]
            for t, q in enumerate(tappi):
                w, dentro_ = np.array([v[i] for i in q]), np.mean(v, axis=0)
                f.append(q if np.cross(w[4] - w[0], w[8] - w[0]) @ (w.mean(axis=0) - dentro_) > 0 else q[::-1])
            kit.add(m.PC, v, f)
        g += l
    # le catene: conci uno largo e uno stretto, dal cordone alla cima
    for c, z0, z1 in CATENE:
        z, k = z0, 0
        fine = min(z1, lin(giro(c), CIMA) - 0.12)
        while z < fine - 0.1:
            h = caso.uniform(0.25, 0.33)
            w = (0.27 if k % 2 else 0.19) * per_metro * caso.uniform(0.9, 1.1)
            s = caso.uniform(-0.05, 0.05) * per_metro
            concio(caso, c + s - w, c + s + w, z, min(z + h, fine), caso.uniform(0.02, 0.045))
            z += h
            k += 1
    # lo stipite della porta: undici corsi, i lunghi sporgono nel vuoto
    z, k = CORDONE[1], 0
    while z < 7.9:
        h = min(0.262, 7.93 - z)
        lungo = k % 2 == 0
        a0 = STIPITE + (caso.uniform(2.2, 3.4) if lungo else caso.uniform(-0.6, 0.4))
        a1 = STIPITE - (0.62 if lungo else 0.40) * per_metro * caso.uniform(0.9, 1.1)
        concio(caso, a0, a1, z, z + h, caso.uniform(0.015, 0.035), 0.42 if lungo else 0.6)
        z += h
        k += 1


def crepa():
    """la fessura a mezzogiorno, dalla tacca della cima in giù: si apre in alto, va a scatti fra le pietre e si perde."""
    caso, n, v = random.Random(SEME + 9), 26, []
    guida = ((6.3, -138.6), (6.6, -138.2), (6.95, -140), (7.15, -141), (7.45, -139.6), (7.7, -140.4), (8.0, -140))
    for i in range(n + 1):
        z = 7.98 - 1.65 * i / n
        a, w = lin(z, guida) + caso.uniform(-0.45, 0.45), (0.05 + 0.32 * (1 - i / n)) * caso.uniform(0.35, 1.2)
        for g in (a - w, a + w):
            x, d = qui(g, raggio(z) + 0.05)
            v.append(P(x, z, d))
    f = [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(n)]
    kit.add(m.CO, v, f + [q[::-1] for q in f])


def macigno(caso, x, d, z, r):
    """masso di calcare spaccato: facce piane e spigoli vivi (il guscio di punti sparsi)."""
    import bmesh
    bm = bmesh.new()
    for _ in range(20):
        a, u = caso.uniform(0, 6.28), caso.uniform(-0.5, 1)
        c, g = math.sqrt(1 - u * u), r * caso.uniform(0.85, 1.12)
        bm.verts.new((g * c * math.cos(a) * 1.2, -g * c * math.sin(a), g * u * 0.95))
    bmesh.ops.convex_hull(bm, input=bm.verts[:])
    bm.verts.index_update()
    kit.add(m.RO, [P(x + q.co.x, z + q.co.z, d - q.co.y) for q in bm.verts], [[w.index for w in q.verts] for q in bm.faces])
    bm.free()


def ciuffo(x, d, z, r, h, seme, n=40, mat=None):
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.014
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(mat or m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def sasso(caso, x, d, z, r, mat=None, alto=0.75):
    """pietra caduta: spigolosa, storta."""
    n, giro, v = caso.choice((5, 6, 7)), caso.uniform(0, 6.28), []
    sx, sd = caso.uniform(0.8, 1.25), caso.uniform(0.7, 1.0)
    for f, h in ((0.85, -0.35), (1.05, 0.1), (0.7, 0.62)):
        for i in range(n):
            a = giro + 2 * math.pi * i / n
            g = r * f * caso.uniform(0.82, 1.12)
            v.append(P(x + g * math.cos(a) * sx, z + r * alto * (h + caso.uniform(-0.08, 0.08)), d + g * math.sin(a) * sd))
    v.append(P(x + r * caso.uniform(-0.2, 0.2), z + r * alto * 0.78, d + r * caso.uniform(-0.2, 0.2)))
    kit.add(mat or m.CI, v, [[j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n] for j in range(2) for i in range(n)] + [[2 * n + i, 3 * n, 2 * n + (i + 1) % n] for i in range(n)])


def cima_di(x, d):
    z = 8.7
    while z > 4.3 and corpo(x, z, d) < 0:
        z -= 0.06
    return z


def cappero(caso, a, z, largo, lungo, n, foglie, secchi):
    """un cappero appeso: rami che escono da una fessura, si staccano dal muro e ricadono; foglie tonde sui vivi, nudi i secchi."""
    gradi = math.degrees(1 / raggio(z))

    def punto(u, h, o):
        x, d = qui(a + u * gradi, raggio(h) + o)
        return np.array(P(x, h, d))
    for r in range(n + secchi):
        vivo = r < n
        u, apre = caso.gauss(0, 0.16) * largo, caso.uniform(-1, 1) * largo
        l, gonfio, su = lungo * caso.uniform(0.45, 1.0 if vivo else 1.25), caso.uniform(0.10, 0.42) * largo ** 0.5, caso.uniform(0.0, 0.12)
        pp = [punto(u + apre * math.sin(t * math.pi / 2) * 0.85, z + su * math.sin(t * 5) * (1 - t) - l * t ** 1.4, 0.02 + gonfio * math.sin(math.pi * min(1, t * 0.85 + 0.08))) for t in (0, 0.2, 0.45, 0.7, 1)]
        taglia = pp[1] - pp[0]
        lato = np.cross(taglia, (0, 0, 1.0))
        lato /= max(1e-6, np.linalg.norm(lato))
        v = []
        for k, p in enumerate(pp):
            w = 0.009 * (1 - k / 5.5)
            v += [tuple(p - lato * w), tuple(p + lato * w)]
        f = [[2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2] for k in range(4)]
        if not vivo or r % 3 == 0:
            kit.add(m.SE, v, f + [q[::-1] for q in f])
        if vivo:
            for _ in range(foglie):
                t = caso.random() * 3.999
                p = pp[int(t)] * (1 - t % 1) + pp[int(t) + 1] * (t % 1) + np.array([caso.uniform(-0.06, 0.06) for _ in range(3)])
                foglia(caso, p, caso.uniform(0.045, 0.075), m.VI if caso.random() < 0.55 else m.VF)


def foglia(caso, p, r, mat):
    n = np.array([caso.gauss(0, 1), caso.gauss(0, 1), caso.uniform(0.2, 1.4)])
    n /= np.linalg.norm(n)
    u = np.cross(n, (0.3, 0.8, 0.1))
    u /= np.linalg.norm(u)
    w = np.cross(n, u)
    v = [tuple(p + (u * a + w * b) * r) for a, b in ((-1, 0), (-0.2, -0.75), (1, 0), (-0.2, 0.75))]
    kit.add(mat, v, [[0, 1, 2, 3], [3, 2, 1, 0]])


def cuscino(caso, a, z, r):
    """ciuffetto verde in una fessura."""
    x, d = qui(a, raggio(z) + 0.02)
    c, fuori = np.array(P(x, z, d)), np.array(P(*(lambda q: (q[0], z, q[1]))(qui(a, raggio(z) + 1.02)))) - np.array(P(x, z, d))
    for _ in range(round(16 + 90 * r)):
        s = np.array([caso.gauss(0, 0.5) for _ in range(3)]) * r
        s = s + fuori * (abs(s @ fuori) - s @ fuori + 0.02)
        foglia(caso, c + s - np.array([0, 0, 0.35 * r]), caso.uniform(0.035, 0.06) + r * 0.08, m.VI if caso.random() < 0.6 else m.VF)


def verde(ter):
    caso, k = random.Random(SEME + 40), [0]

    def c(x, d, z, r, h, f=80, secco=False):
        k[0] += 1
        tc.cespo(m, x, d, r, h, SEME + 500 + k[0], foglie=f, z0=z + Z0, **({"scuro": m.SE, "chiaro": m.TE} if secco else {}))

    # i capperi sotto il cordone, dalla parte del mare: azimut, quota, mezza larghezza, quanto pendono, rami vivi, foglie, rami secchi
    for q in CAPPERI:
        cappero(caso, *q)
    # i ciuffi verdi nelle fessure della scarpa
    for a, z, r in ((-149, 2.64, 0.2), (-155, 2.6, 0.16), (-165, 1.42, 0.11), (-158, 1.5, 0.1), (178, 1.2, 0.1), (173, 0.8, 0.1), (170, 1.9, 0.1), (-15, 2.63, 0.17), (-67, 1.36, 0.18), (-60, 1.72, 0.16), (-53, 2.0, 0.16), (-48, 0.62, 0.17),
                    (-27, 0.5, 0.34), (-31, 1.1, 0.28), (-48, 1.5, 0.2), (-16, 3.6, 0.15), (-60, 3.4, 0.14), (-65, 3.2, 0.14), (2, 3.1, 0.16), (8, 2.2, 0.15), (-69, 3.86, 0.13), (-35, 2.9, 0.12), (-22, 1.8, 0.13), (25, 2.7, 0.2), (40, 1.7, 0.2),
                    (55, 3.0, 0.22), (70, 2.0, 0.2), (95, 2.6, 0.2), (110, 1.6, 0.16), (130, 2.2, 0.14), (140, 1.2, 0.12), (150, 1.8, 0.11), (-162, 5.25, 0.14)):
        cuscino(caso, a, z, r)
    # l'erba dentro e sulla soglia
    n = 0
    while n < 60:
        x, d = caso.uniform(-2.3, 2.3), caso.uniform(-2.3, 2.9)
        a, r = polare(x, d)
        if r > 2.75 or (dentro(x, d) < 0.15 and giro(a) < 326):
            continue
        ciuffo(x, d, cima_di(x, d), 0.2, caso.uniform(0.25, 0.65), SEME + 5000 + n, 18)
        n += 1
    for a, r, q in ((-30, 1.7, 0.3), (-20, 1.2, 0.26), (-52, 2.3, 0.22)):
        x, d = qui(a, r)
        c(x, d, cima_di(x, d) - 0.05, q, q * 1.4, 45)
    for _ in range(34):                                     # erba secca sulle cime
        a = caso.uniform(-200, -64) if caso.random() < 0.7 else caso.uniform(-15, 110)
        x, d = qui(a, caso.uniform(2.35, 2.8))
        ciuffo(x, d, cima_di(x, d), 0.14, caso.uniform(0.12, 0.3), SEME + 7000 + int(a * 7), 14)
    # il prato attorno: ciuffi più alti contro il muro, secchi e verdi
    n = 0
    while n < 190:
        a, r = caso.uniform(-180, 180), 3.75 + 5.2 * caso.random() ** 1.7
        x, d = qui(a, r)
        ciuffo(x, d, ter(x, d) - Z0, 0.26, caso.uniform(0.18, 0.5), SEME + 3000 + n, 22, m.VF if n % 3 == 0 else None)
        if n % 6 == 0:
            c(x, d, ter(x, d) - Z0 - 0.05, 0.28, 0.3, 24)
        n += 1
    # la macchia verso il mare
    for a, r, q, h in MACCHIA:
        x, d = qui(a, r)
        for i in range(3):
            b, s = caso.uniform(0, 2.1) + 2.1 * i, q * caso.uniform(0.6, 0.8)
            xx, dd = x + q * 0.5 * math.cos(b), d + q * 0.5 * math.sin(b)
            c(xx, dd, ter(xx, dd) - Z0 - 0.12, s, h * caso.uniform(0.75, 1.05), 55)


def rocce(ter):
    """i sassi bianchi che affiorano nel prato, più fitti verso levante, e il pietrame caduto."""
    caso = random.Random(SEME + 5)
    for a, r, q in ((120, 4.6, 0.42), (128, 5.1, 0.5), (112, 5.4, 0.36), (140, 5.6, 0.3), (100, 4.7, 0.3), (85, 5.0, 0.45), (72, 4.5, 0.32), (60, 7.6, 0.5), (135, 7.4, 0.55), (118, 8.2, 0.5), (165, 5.8, 0.22), (178, 6.6, 0.28), (190, 5.4, 0.2),
                    (205, 7.2, 0.3), (-60, 6.9, 0.26), (-85, 7.7, 0.22), (15, 7.9, 0.32), (35, 5.3, 0.25)):
        x, d = qui(a, r)
        macigno(caso, x, d, ter(x, d) - Z0 - q * 0.35, q)
    for _ in range(70):
        a, r = caso.uniform(-40, 130), 3.7 + 4.5 * caso.random() ** 1.5
        x, d = qui(a, r)
        sasso(caso, x, d, ter(x, d) - Z0 + 0.01, caso.uniform(0.07, 0.17))
    for _ in range(11):
        x, d = qui(caso.uniform(-180, 180), caso.uniform(0.2, 1.5))
        sasso(caso, x, d, riempimento(x, d) + 0.02, caso.uniform(0.07, 0.17))


def urto():
    """la torre in blocchi: la base piena, sopra il muro a spicchi con la sua cima vera, e la terra dentro."""
    n = 20
    for za, zb in ((-1.4, 1.6), (1.6, 4.40)):
        v = [P(*(lambda q: (q[0], z, q[1]))(qui(360 * i / n, raggio(z)))) for z in (za, zb) for i in range(n)]
        f = [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
        for q in f:
            w = np.array([v[i] for i in q])
            nn = np.cross(w[1] - w[0], w[2] - w[1])
            fuori = w.mean(axis=0) - np.mean(v, axis=0)
            if nn @ fuori < 0:
                q.reverse()
        kit.add(m.PO, v, f)

    def interno(a):
        r = 0.6
        while r < 2.9 and dentro(*qui(a, r)) > 0:
            r += 0.05
        return r
    g = 0.0
    while g < 323:
        l = min(323 - g, 12.0)
        a, b = STIPITE - g, STIPITE - g - l
        z1 = lin(g + l / 2, CIMA)
        rompe = abs(scarto((a + b) / 2, BRECCIA)) < 13
        for zz0, zz1 in (((4.40, 5.95), (7.7, z1)) if rompe else ((4.40, z1),)):
            v = [P(*(lambda q: (q[0], z, q[1]))(qui(h, r))) for z in (zz0, zz1) for h, r in ((a, interno(a)), (b, interno(b)), (b, raggio(z)), (a, raggio(z)))]
            blocco(m.PO, v)
        g += l
    q = [-2.6 + 5.4 * i / 7 for i in range(8)]
    for x0, x1 in zip(q, q[1:]):
        for d0, d1 in zip(q, q[1:]):
            if math.hypot((x0 + x1) / 2, (d0 + d1) / 2) < 2.75:
                kit.add(m.LA, [P(x, riempimento(x, d), d) for x, d in ((x0, d1), (x1, d1), (x1, d0), (x0, d0))], [[0, 1, 2, 3]])


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    ter = tc.terreno(ID)
    v, facce = pelle()
    pietre(v, facce)
    conci()
    crepa()
    rocce(ter)
    verde(ter)
    tc.solo_urto(urto)


def da_lontano():
    """al posto delle pietre: la stessa forma scavata, a maglie da 45 cm, con la pietra disegnata nella texture."""
    p = 0.45
    xs, zs = np.arange(-4.05, 4.06, p), np.arange(-0.9, 8.9, p)
    pieno = {(i, j, k) for i, x in enumerate(xs) for j, z in enumerate(zs) for k, d in enumerate(xs) if corpo(x, z, d) > 0}
    h = p / 2
    for i, j, k in pieno:
        x, z, d = xs[i], zs[j], xs[k]
        for di, dj, dk in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, -1)):
            if (i + di, j + dj, k + dk) in pieno:
                continue
            c, n = np.array([x, z, d]), np.array([di, dj, dk], float)
            u = np.array([0, 0, 1.0]) if di else np.array([1.0, 0, 0])
            w = np.array([0, 1.0, 0]) if not dj else np.array([0, 0, 1.0])
            v = [c + (n + u * a + w * b) * h for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            v = [P(*(q - pende(*q) * max(-0.2, min(0.25, -corpo(*q) - 0.03)))) for q in v]
            a, b, e = (np.array(q) for q in v[:3])
            f = [0, 1, 2, 3] if np.cross(b - a, e - a) @ (np.array(P(*(c + n))) - np.array(P(*c))) > 0 else [3, 2, 1, 0]
            scultura._LONTANO.append((m.PN, v, [f]))


def lontano_pezzi():
    """da lontano: le fasce col cordone, lo stipite, i capperi e la macchia, con poche facce."""
    prof, n = ((FASCIA[0], 0.03), (CORDONE[0], 0.03), (sum(CORDONE) / 2, 0.17), (CORDONE[1], 0.03), (FASCIA[1], 0.03)), 28
    v = [P(*(lambda q: (q[0], z, q[1]))(qui(STIPITE - 314 * i / n, raggio(z) + o + 0.02))) for i in range(n + 1) for z, o in prof]
    f = [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j] for i in range(n) for j in range(4)]
    w = np.array([v[q] for q in f[0]])
    if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) * (1, 1, 0)) < 0:
        f = [q[::-1] for q in f]
    scultura._LONTANO.append((m.PC, v, f))
    v = [P(*(lambda q: (q[0], z, q[1]))(qui(a, r))) for z in (5.3, 7.93) for a, r in ((STIPITE + 1.5, 2.55), (STIPITE - 9, 2.55), (STIPITE - 9, 3.1), (STIPITE + 1.5, 3.1))]
    c, f = np.mean(v, axis=0), []
    for q in ([4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]):
        w = np.array([v[i] for i in q])
        f.append(q if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) - c) > 0 else q[::-1])
    scultura._LONTANO.append((m.PC, v, f))
    ter = tc.terreno(ID)
    palle = [(qui(a, raggio(z) + 0.1), z - l * 0.4, g * 0.8, l * 0.5) for a, z, g, l, vivi, _, _ in CAPPERI if vivi > 12]
    palle += [(qui(a, r), ter(*qui(a, r)) - Z0 + h * 0.35, q * 1.15, h * 0.6) for a, r, q, h in MACCHIA]
    for (x, d), z, g, h in palle:
        giro_ = [P(x + g * math.cos(k * math.pi / 3), z, d + g * math.sin(k * math.pi / 3)) for k in range(6)]
        # in Blender d è rovesciata: il giro è orario visto dall'alto
        scultura._LONTANO.append((m.VI, giro_ + [P(x, z + h, d), P(x, z - h, d)], [[(k + 1) % 6, k, 6] for k in range(6)] + [[k, (k + 1) % 6, 7] for k in range(6)]))


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    immagini = scultura.pietre_texture("tlup_", SEME, {
        m.CI: ("rumore", 256, 0.16, 0.03), m.CE: ("rumore", 256, 0.16, 0.05), m.PN: ("rumore", 256, 0.14, 0.02), m.PO: ("rumore", 256, 0.12, 0.01), m.PE: ("rumore", 256, 0.2, 0.06), m.PI: ("rumore", 256, 0.09, 0.02), m.SC: ("rumore", 256, 0.2, 0.06), m.CO: rumore(0.2, 0.05), m.PC: ("rumore", 256, 0.14, 0.03),
        m.RO: ("rumore", 256, 0.16, 0.05), m.LA: ("rumore", 256, 0.22, 0.06), m.TE: rumore(0.15, 0.0), m.SE: rumore(0.25, 0.02), m.VI: rumore(0.22, 0.05), m.VF: rumore(0.18, 0.0)})
    # il muro visto da lontano: lo stesso pietrame disegnato, che si ripete senza giunte
    n, rng = 256, np.random.default_rng(SEME)
    y, x = np.mgrid[0:n, 0:n] / n
    p = np.array([((k + (r % 2) * 0.5 + rng.uniform(-0.28, 0.28)) / 5, (r + 0.5 + rng.uniform(-0.2, 0.2)) / 9) for r in range(9) for k in range(5)])
    giro = lambda a: np.abs(a - np.round(a))
    d = np.sort(np.hypot(giro(x[..., None] - p[:, 0]), 1.45 * giro(y[..., None] - p[:, 1])), axis=2)
    fuga = np.clip((d[..., 1] - d[..., 0] - 0.01) / 0.03, 0, 1)[..., None]
    img = immagini[m.PN]
    px = np.array(img.pixels[:], np.float32).reshape(n, n, 4)
    px[..., :3] *= fuga + (1 - fuga) * np.array((0.66, 0.58, 0.5))
    img.pixels[:] = px.ravel()
    img.save()
    return immagini


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    kit.add(m.PN, [P(0.1 * i, 1.0, 0.1 * j) for i, j in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])      # la texture da lontano vuole il materiale nel modello: sta dentro la base
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.PN, m.LA))
    ob["lod1_via"] = ",".join((m.VF, m.TE, m.CI, m.CE, m.PE, m.PI, m.PC, m.SC, m.CO, m.VI, m.SE, m.RO))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-6.0, gira=False))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    lontano_pezzi()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()




if __name__ == "__main__":
    main()
