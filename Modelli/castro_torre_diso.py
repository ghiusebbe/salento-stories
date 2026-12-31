"""
Torre Diso (Castro, circa 1580) com'era fra il 1976 e i primi anni '90: una torre quadrata a scarpa già in rovina. In piedi il muro verso il
mare con l'intonaco e il cantonale di conci, il fianco nord-est, un pezzo di quello sud-ovest; verso la strada un muro a secco chiude la rottura.

Fronte = il lato del mare, a sud-est: x corre a destra di chi lo guarda (nord-est, lungo la strada), d verso chi guarda.
Quota 0 delle misure = 0,6 m sopra il terreno del gioco (Z0).

Il rudere è un volume "scavato" (corpo(): positivo dentro la pietra): se ne ricava la pelle, e la pelle si riveste di pietre incastrate fra loro.

    blender -b Modelli/castro_torre_diso.blend --python Modelli/castro_torre_diso.py [-- bozza]
    blender -b Modelli/castro_torre_diso.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/castro_torre_diso/LEGGIMI.md.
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

ID, SEME = "castro_torre_diso", 1580
PIETRA = (0.65, 0.62, 0.54)
m = tc.materiali("tdis_", {
    **{n: PIETRA for n in ("PO", "PN", "CI")},
    "PC": (0.74, 0.69, 0.58),           # i conci del cantonale
    "PE": (0.50, 0.42, 0.32),           # malta di terra rossa fra le pietre
    "SC": (0.30, 0.26, 0.21), "CO": (0.20, 0.16, 0.12),       # pietre e terra in fondo ai buchi
    "PI": (0.72, 0.67, 0.57),           # l'intonaco rimasto verso il mare
    "RO": (0.76, 0.72, 0.63),           # i massi bianchi
    "LA": (0.42, 0.38, 0.25), "TE": (0.62, 0.54, 0.34), "SE": (0.38, 0.33, 0.20),      # terra ed erba secca
    "VI": (0.13, 0.20, 0.09), "VF": (0.27, 0.37, 0.15), "VE": (0.30, 0.42, 0.20), "GH": (0.36, 0.44, 0.30),    # macchia, fico d'India, agave
})
Z0 = 0.6
P = lambda x, z, d: kit.P(x, z + Z0, d)
B, S = 4.14, 0.10                           # mezzo lato a quota 0 e rientro per metro
QMARE = -0.75                               # il piede verso il mare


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


# ---- i profili letti sulle foto (metri, quota) -----------------------------------------------------------------------------------
MARE_FUORI = ((-4.2, 0.6), (-4.05, 1.2), (-3.9, 1.8), (-3.58, 2.5), (-3.2, 2.95), (-2.4, 3.25), (-2.28, 4.3), (-2.15, 5.0), (-1.32, 5.36), (-0.73, 5.5), (-0.2, 5.72), (0.7, 5.45), (1.5, 5.55), (1.78, 5.2),
              (2.0, 4.33), (2.27, 3.5), (2.43, 2.84), (2.95, 2.55), (3.45, 2.25), (3.95, 1.6), (4.2, 1.3))
MARE_DENTRO = ((-4.1, 1.8), (-3.5, 3.1), (-2.3, 4.0), (-1.95, 4.6), (-1.0, 5.1), (0.5, 5.5), (1.6, 5.3), (2.2, 4.9), (3.0, 4.25), (3.6, 4.1), (4.0, 3.4))
CIMA_NE = ((-3.75, 3.1), (-3.3, 4.1), (-2.8, 3.95), (-2.6, 3.2), (-2.1, 3.1), (-1.8, 4.1), (-1.2, 4.45), (1.5, 4.45), (3.0, 4.2), (3.35, 3.6), (3.8, 2.4))             # lungo d
CIMA_SO = ((-3.9, 1.5), (-2.9, 1.7), (-2.5, 0.9), (-1.1, 0.8), (-0.75, 2.1), (-0.3, 3.5), (0.6, 4.0), (2.6, 4.0), (3.3, 3.2), (3.9, 1.6))
CIMA_N = ((0.86, 3.2), (1.05, 3.8), (1.75, 4.05), (3.45, 4.12), (3.95, 3.6))                                                     # la massa sopra il muro a secco, lungo x
SECCO = ((-4.0, 1.0), (-3.7, 1.75), (-2.86, 2.1), (-1.82, 1.96), (-1.26, 2.32), (-0.26, 2.25), (0.05, 1.7), (0.25, 1.62), (0.6, 1.95), (1.2, 2.38), (2.0, 2.55), (3.08, 2.9), (3.95, 2.99), (4.1, 2.8))
BUCHI = ((1.2, 0.42, 3.8, 0.84, 0.60, 2.2), (-1.92, 1.65, 3.8, 0.62, 0.84, 1.15))      # x, z, d, e i tre raggi: i due buchi del lato mare
CAVO = (-3.75, 1.85, 2.3, 1.45, 1.35, 0.92)          # il vuoto nello spigolo sud


def macerie(x, d):
    """il riempimento dentro: terra e pietre, più basso verso la breccia di sud-ovest."""
    return 1.05 + 0.5 * liscio(-2.5, 2.0, x) + 0.35 * liscio(0.5, 2.4, d) + 0.16 * onda(x * 0.9, d * 0.9, 61)


def corpo(x, z, d):
    """quanto si è dentro la pietra (metri, circa): positivo dentro."""
    lato = B - S * z
    mare, ne, so, monte = lato - d, lato - x, lato + x, lato + d
    scatola = min(mare, ne, so, monte)
    if scatola < -0.8:
        return scatola
    pezzi = []
    # verso il mare: la pelle col suo profilo e, dietro, il grosso del muro; sotto i 2,4 m la risega della volta
    g = 0.03 if z > 1.9 else 0.14 + 0.05 * onda(x * 1.3, z * 1.5, 3)      # sotto l'intonaco il pietrame sta più indentro
    gola = 0.12 * max(0.0, 1 - abs(z - 1.86) / 0.16) if -1.5 < x < 1.3 else 0
    pelle = min(scatola, 0.55 - mare, (lin(x, MARE_FUORI) - z) * 0.8)
    grosso = min(scatola, mare - 0.42, d - (2.3 if z > 2.4 else 1.85), (lin(x, MARE_DENTRO) - z) * 0.8)
    if pelle > -0.45 or grosso > -0.45:
        pezzi.append(min(max(pelle, grosso, min(pelle, grosso) + 0.25), scatola, mare - g - gola))
    pezzi.append(min(scatola, x - (2.45 if z > 2.4 else 2.1), (lin(d, CIMA_NE) - z) * 0.8))
    pezzi.append(min(scatola, -x - (2.5 if z > 2.4 else 2.2), (lin(d, CIMA_SO) - z) * 0.8))
    # verso la strada: l'originale è caduto, resta la massa a nord dietro il muro a secco
    pezzi.append(min(ne, monte - 0.45, -d - 1.95 - 0.25 * onda(x, z, 9), x - 0.85, (lin(x, CIMA_N) - z) * 0.8))
    pezzi.append(min(ne + 0.06, so + 0.06, monte + 0.08, 0.95 - monte, (lin(x, SECCO) - z) * 0.9))
    pezzi.append(min(scatola - 0.15, macerie(x, d) - z))
    f = max(pezzi)
    for bx, bz, bd, rx, rz, rd in BUCHI + (CAVO,):
        q = math.sqrt(((x - bx) / rx) ** 2 + ((z - bz) / rz) ** 2 + ((d - bd) / rd) ** 2)
        f = min(f, (q - 1) * min(rx, rz, rd))
    # le rotture non sono mai lisce; le facce sì
    rotta = liscio(0.1, 0.5, min(scatola, monte))
    return f - 0.06 + (0.03 + 0.09 * rotta) * onda(x * 1.9 + z * 0.7, z * 2.1 + d * 1.7, 17)


def buio(x, z, d):
    """dentro i buchi: la pietra che non ha mai visto la pioggia né il sole, scura d'umido e di terra."""
    if B - S * z - d < 0.4 or B - S * z + x < 0.45:
        return False
    return any(((x - a) / (p + 0.3)) ** 2 + ((z - b) / (q + 0.3)) ** 2 + ((d - c) / (w + 0.3)) ** 2 < 1 for a, b, c, p, q, w in BUCHI + (CAVO,)) and z > 0


def pavimento(x, z, d):
    """il suolo dentro: terra ed erba, non muro."""
    return max(abs(x), abs(d)) < 3.4 and abs(z - macerie(x, d)) < 0.28 and pende(x, z, d)[1] > 0.75


def pende(x, z, d, e=0.12):
    """la direzione in fuori."""
    n = -np.array([corpo(x + e, z, d) - corpo(x - e, z, d), corpo(x, z + e, d) - corpo(x, z - e, d), corpo(x, z, d + e) - corpo(x, z, d - e)])
    l = np.linalg.norm(n)
    return n / l if l > 1e-6 else np.array([0.0, 1.0, 0.0])


def intonaco(x, z, d):
    """0-1: l'intonaco del lato mare, che finisce a brandelli."""
    if B - S * z - d > 0.3:
        return 0.0
    basso = lin(x, ((-2.3, 3.0), (-1.9, 2.15), (-0.4, 1.9), (1.2, 2.05), (2.0, 2.5), (2.4, 2.9)))
    q = min((z - basso) * 1.6, (lin(z, ((2, 2.45), (3.5, 2.2), (4.6, 1.8), (5.6, 1.4))) - x) * 2, (x + 2.35) * 3, (5.35 - z) * 2)
    return max(0.0, min(1.0, 0.5 + min(q, 0.45) + 0.55 * onda(x * 1.6, z * 1.4, 23) - 0.6 * max(0, onda(x * 0.9 + 4, z * 1.1, 29)) - 0.75 * max(0, onda(x * 2.3, z * 1.5, 37) - 0.25)))


CANTONALE = ((-1.1, 3.55, 3.0), (-0.4, 4.2, 2.7), (0.2, 4.2, 2.5), (1.2, 4.2, 2.5), (1.75, 4.0, 2.45), (2.0, 3.75, 2.5), (2.4, 3.2, 2.45))      # quota, fin dove a destra, da dove a sinistra


def conci_li(x, z, d):
    """la zona coperta dai conci dello spigolo est."""
    lato = B - S * z
    if not -1.0 < z < lin(x, MARE_FUORI) or z > 2.35:
        return False
    return (lato - d < 0.5 and x > lin(z, [(q[0], q[2]) for q in CANTONALE]) + 0.12) or (lato - x < 0.5 and d > lato - 0.36 and z < 2.1)


# ---- la pelle: dalla forma scavata a una maglia -----------------------------------------------------------------------------------
def pelle():
    """superficie della forma, una maglia di quadri (surface nets) da 18 cm; rende i campioni per le pietre."""
    p = 0.18
    lx, lz = 4.68, (-1.1, 6.2)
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
    muro, malta, fondo, suolo = [], [], [], []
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
                    (malta if intonaco(*c) > 0.5 else fondo if buio(*c) else suolo if pavimento(*c) else muro).append(giro)
    # si controlla il verso su una faccia: deve guardare in fuori
    q = muro[len(muro) // 2]
    a, b, c = (np.array(P(*v[w])) for w in q[:3])
    nn, cc = np.cross(b - a, c - a), pende(*np.mean([v[w] for w in q], axis=0))
    if nn @ (np.array(P(*(np.array([0, 0, 0]) + cc))) - np.array(P(0, 0, 0))) < 0:
        muro, malta, fondo, suolo = ([q[::-1] for q in g] for g in (muro, malta, fondo, suolo))
    kit.add(m.PE, [P(*q) for q in v], muro)
    for mat, giri in ((m.CO, fondo), (m.LA, suolo)):
        usati = sorted({w for q in giri for w in q})
        dove = {w: t for t, w in enumerate(usati)}
        kit.add(mat, [P(*v[w]) for w in usati], [[dove[w] for w in q] for q in giri])
    # l'intonaco: la stessa pelle, tre centimetri più in fuori, col bordo che torna al muro
    usati = sorted({w for q in malta for w in q})
    bordo = {w for q in muro for w in q}
    dove = {w: t for t, w in enumerate(usati)}
    kit.add(m.PI, [P(*(v[w] + pende(*v[w]) * (0.0 if w in bordo else 0.045))) for w in usati], [[dove[w] for w in q] for q in malta])
    return [np.array(q) for q in v], muro + malta + fondo


# ---- le pietre ------------------------------------------------------------------------------------------------------------------
def grana(x, z, d):
    """mezza misura delle pietre: grosse nel muro a secco e in basso, piccole in alto."""
    if d < -3.2 and z < lin(x, SECCO) + 0.1:
        return 0.12
    return 0.1 if z > 2.0 else 0.11


def pietre(v, facce):
    """un punto ogni pietra, sparso sulla pelle; ogni pietra è la zona più vicina al suo punto, tagliata a metà strada dalle vicine."""
    caso = random.Random(SEME + 1)
    candidati = []
    for q in facce:
        a, b, c, e = (v[w] for w in q)
        for _ in range(5):
            s, t = caso.random(), caso.random()
            candidati.append((a * (1 - s) + b * s) * (1 - t) + (e * (1 - s) + c * s) * t)
    caso.shuffle(candidati)
    lato, celle, punti = 0.5, {}, []
    chiave = lambda p: tuple(int(math.floor(w / lato)) for w in p)
    vicini = lambda p: (q for i in range(-1, 2) for j in range(-1, 2) for k in range(-1, 2) for q in celle.get((chiave(p)[0] + i, chiave(p)[1] + j, chiave(p)[2] + k), ()))
    for c in candidati:
        if c[1] < -1.0 or conci_li(*c):
            continue
        r = grana(*c) * caso.choice((0.55, 0.75, 1.0, 1.0, 1.25, 1.5))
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
        if q > 0.62 and caso.random() < 0.97:
            continue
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
            if not netti or math.dist(p, netti[-1]) > 0.045:
                netti.append(p)
        if len(netti) > 3 and math.dist(netti[0], netti[-1]) < 0.045:
            netti.pop()
        if len(netti) < 3:
            continue
        cx, cy = sum(p[0] for p in netti) / len(netti), sum(p[1] for p in netti) / len(netti)
        secco = c[2] < -3.3 and c[1] < lin(c[0], SECCO) + 0.05
        alto = (caso.uniform(0.07, 0.17) if secco else caso.uniform(0.03, 0.13)) * (0.75 + 0.25 * r / 0.12)
        if q > 0.3:
            alto = 0.055
        ia, ib, tondo, z = caso.uniform(-0.25, 0.25), caso.uniform(-0.25, 0.25), caso.uniform(0.035, 0.06), []
        for rientra, o in ((0.006, -0.07), (0.010, alto * 0.45), (0.012 + tondo, alto)):
            for x, y in netti:
                l = math.hypot(x - cx, y - cy) or 1
                f = max(0.35, 1 - rientra / l) * caso.uniform(0.86, 1.02)
                xx, yy = cx + (x - cx) * f, cy + (y - cy) * f
                z.append(c + u * xx + w * yy + n * (o + ((xx - cx) * ia + (yy - cy) * ib if o > 0 else 0)))
        for i in range(len(netti)):                          # sugli spigoli del muro la pietra non deve sporgere nel vuoto
            for _ in range(5):
                if corpo(*z[i]) > -0.13:
                    break
                for j in range(3):
                    h = c + n * ((z[j * len(netti) + i] - c) @ n)
                    z[j * len(netti) + i] = h + (z[j * len(netti) + i] - h) * 0.72
        z.append(c + u * cx + w * cy + n * (alto + caso.uniform(0.008, 0.035)))
        t = len(netti)
        gira = np.dot(np.cross(np.array(P(*(c + u))) - np.array(P(*c)), np.array(P(*(c + w))) - np.array(P(*c))), np.array(P(*(c + n))) - np.array(P(*c))) > 0
        f = [[2 * t + i, 2 * t + (i + 1) % t, 3 * t] for i in range(t)] + [[j * t + i, j * t + (i + 1) % t, (j + 1) * t + (i + 1) % t, (j + 1) * t + i] for j in range(2) for i in range(t)]
        # il poligono gira in senso antiorario nel piano (u, w)
        kit.add(m.SC if buio(*c) else m.CI, [P(*q) for q in z], f if gira else [q[::-1] for q in f])


def cantonale():
    """i conci squadrati dello spigolo est, alternati sui due lati, coi bordi mangiati."""
    caso = random.Random(SEME + 2)
    z, k = -1.05, 0
    faccia_v8 = [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]]

    def blocco(x0, x1, d0, d1, za, zb, verso):
        g = lambda q: caso.uniform(-q, q)
        v = []
        for zz in (za + 0.008, zb - 0.008):
            r = S * zz
            for x, d in ((x0, d0), (x1, d0), (x1, d1), (x0, d1)):
                v.append(np.array([x - (r if x == x1 and verso != "m" else 0) + g(0.012), zz + g(0.01), d - (r if d == d1 else 0) + g(0.012)]))
        c = np.mean(v, axis=0)
        facce = []
        for q in faccia_v8:
            a, b, e = (np.array(P(*v[w])) for w in q[:3])
            facce.append(q if np.cross(b - a, e - a) @ (a - np.array(P(*c))) > 0 else q[::-1])
        kit.add(m.PC, [P(*q) for q in v], facce)

    while z < 2.3:
        h = caso.uniform(0.27, 0.34)
        zm = z + h / 2
        x1, x0 = lin(zm, [(q[0], q[1]) for q in CANTONALE]) + caso.uniform(-0.12, 0.05), lin(zm, [(q[0], q[2]) for q in CANTONALE]) + caso.uniform(-0.15, 0.2)
        intero = x1 > 4.0
        if intero:
            x1 = B + 0.03
        u = x1
        primo = True
        while u > x0 + 0.1:
            l = (0.62 if k % 2 else 0.42) if primo and intero else caso.uniform(0.3, 0.6)
            a = max(x0, u - l)
            if a - x0 < 0.15:
                a = x0
            o = caso.uniform(0.0, 0.05)
            if primo and intero:
                blocco(a, u, B - (0.72 if k % 2 else 0.95), B + 0.03 + o, z, z + h, "e")
            else:
                blocco(a, u - 0.012, B - 0.35, B + 0.0 + o, z, z + h, "m")
            u = a
            primo = False
        z += h
        k += 1


# ---- attorno --------------------------------------------------------------------------------------------------------------------
def cumulo(x, d):
    """terra e pietre ammucchiate ai piedi: la scarpata verso la strada, il crollo davanti alla breccia di sud-ovest."""
    fx, fd = max(abs(x) - 3.9, 0), max(-d - 3.9, 0)
    monte = 1.85 * (1 - liscio(0.2, 5.2, math.hypot(fx * 1.15, fd))) * liscio(3.6, -3.4, d) if d < 3.6 else 0
    breccia = 1.55 * (1 - liscio(0.6, 4.2, math.hypot(max(0, -x - 3.7), (d + 0.6) * 0.75))) if x < 0 else 0
    mare = 0.35 * (1 - liscio(4.0, 7.5, d)) * (1 - liscio(3.5, 6.5, abs(x)))
    h = max(monte, breccia, mare if d > 0 else 0)
    return h + (0.13 * onda(x / 1.7, d / 1.7, 31) + 0.06 * onda(x / 0.6, d / 0.6, 32)) * min(1, h / 0.5)


def terra():
    """il cumulo, come un tappeto cucito al terreno del gioco. Rende la quota (nelle misure del modello)."""
    ter = tc.terreno(ID)
    vero = lambda x, d: ter(x, d) - Z0 + cumulo(x, d)
    p, n = 0.45, 44
    xs = [-9.9 + p * i for i in range(n + 1)]
    dentro = lambda x, d: cumulo(x, d) > 0.04
    nodi, v, facce = {}, [], []

    def nodo(i, j):
        if (i, j) not in nodi:
            nodi[i, j] = len(v)
            x, d = xs[i], xs[j]
            v.append(P(x, vero(x, d) if dentro(x, d) else ter(x, d) - Z0 - 0.15, d))
        return nodi[i, j]
    for i in range(n):
        for j in range(n):
            q = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
            if any(dentro(xs[a], xs[b]) for a, b in q):
                g = [nodo(a, b) for a, b in q]
                facce.append(g)
    a, b, c = (np.array(v[w]) for w in facce[0][:3])
    if np.cross(b - a, c - a)[2] < 0:
        facce = [q[::-1] for q in facce]
    kit.add(m.LA, v, facce)
    return vero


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


def sassi(vero):
    caso = random.Random(SEME + 5)
    n = 0
    while n < 330:                                           # il pietrame sparso sul cumulo, più fitto dove è alto
        x, d = caso.uniform(-9, 9), caso.uniform(-9.5, 7)
        h = cumulo(x, d)
        if h < 0.12 or max(abs(x), abs(d)) < 4.25 or caso.random() > 0.25 + h * 0.5:
            continue
        sasso(caso, x, d, vero(x, d) + 0.02, caso.uniform(0.08, 0.24))
        n += 1
    for _ in range(150):                                      # e quello caduto dentro
        x, d = caso.uniform(-2.6, 2.2), caso.uniform(-2.8, 2.0)
        sasso(caso, x, d, macerie(x, d) + 0.02, caso.uniform(0.09, 0.26))
    # i massi bianchi al piede del muro a secco (foto del 1976 e del 2021) e quello tondo a ponente
    for x, d, r in ((-0.75, -5.0, 0.42), (-2.0, -5.3, 0.3), (-3.0, -4.9, 0.48), (-4.6, -4.9, 0.62), (-5.6, -4.0, 0.75), (-5.2, -5.9, 0.45), (-1.4, -5.9, 0.26), (-6.9, -1.8, 0.7), (-5.4, -1.0, 0.5), (1.2, -5.6, 0.22), (3.4, -5.9, 0.22)):
        macigno(caso, x, d, vero(x, d) + 0.02, r)



def ciuffo(x, d, z, r, h, seme, n=40):
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.014
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def pala(base, az, su, l, w):
    """una pala di fico d'India: ovale grosso tre centimetri. Rende la punta."""
    asse = np.array([math.cos(su) * math.cos(az), math.sin(su), math.cos(su) * math.sin(az)])
    lato = np.array([-math.sin(az), 0.0, math.cos(az)])
    n = np.cross(asse, lato)
    v = []
    for s in (-0.016, 0.016):
        for i in range(10):
            t = 2 * math.pi * i / 10
            k = 0.78 + 0.22 * (1 - math.cos(t)) / 2
            v.append(base + asse * l * (0.5 - 0.5 * math.cos(t)) + lato * w * math.sin(t) * k + n * s)
    f = [list(range(10)), list(range(10, 20))[::-1]] + [[i, 10 + i, 10 + (i + 1) % 10, (i + 1) % 10] for i in range(10)]
    a, b, c = (np.array(P(*v[w])) for w in f[0][:3])
    if np.cross(b - a, c - a) @ (np.array(P(*v[0])) - np.array(P(*v[10]))) < 0:
        f = [q[::-1] for q in f]
    kit.add(m.VE, [P(*q) for q in v], f)
    return base + asse * l * 0.96


def fico(caso, x, d, z, giri):
    for _ in range(giri):
        base, az, su = np.array([x + caso.uniform(-0.3, 0.3), z - 0.08, d + caso.uniform(-0.3, 0.3)]), caso.uniform(0, 6.28), caso.uniform(0.9, 1.5)
        for k in range(caso.choice((2, 3, 3))):
            l = caso.uniform(0.3, 0.42)
            punta = pala(base, az, su, l, l * 0.3)
            if caso.random() < 0.6:
                pala(punta, az + caso.uniform(0.8, 2.2), caso.uniform(0.4, 1.2), l * 0.85, l * 0.26)
            base, az, su = punta, az + caso.uniform(-1.4, 1.4), caso.uniform(0.6, 1.5)


def cima_di(x, d):
    """la quota più alta del rudere in quel punto."""
    z = 6.0
    while z > 0.5 and corpo(x, z, d) < 0:
        z -= 0.08
    return z


def verde(vero):
    caso, k = random.Random(SEME + 40), [0]

    def c(x, d, z, r, h, f=80, secco=False):
        k[0] += 1
        tc.cespo(m, x, d, r, h, SEME + 500 + k[0], foglie=f, z0=z + Z0, **({"scuro": m.SE, "chiaro": m.TE} if secco else {}))
    # il fico e l'edera nella rottura verso la strada (1976)
    for x, d, r, h in ((0.3, -3.0, 0.6, 1.3), (0.9, -2.9, 0.65, 1.6), (1.6, -3.2, 0.5, 0.8), (-0.5, -2.7, 0.5, 0.7), (-1.6, -2.6, 0.5, 0.8), (-2.5, -2.6, 0.45, 0.7), (1.9, -1.8, 0.5, 1.3), (0.4, 1.6, 0.6, 1.0), (-0.9, 1.7, 0.5, 1.4), (1.5, 1.4, 0.5, 0.8)):
        c(x, d, max(macerie(x, d), 1.2) - 0.1, r, h, 130)
    for x, d, z, r, h in ((-3.2, 2.5, 0.75, 0.55, 0.8), (-3.6, 1.9, 0.7, 0.5, 0.75), (-2.7, 2.4, 0.8, 0.5, 1.0), (-3.6, 2.9, 0.7, 0.4, 0.6)):
        c(x, d, z, r, h, 110)                                # dentro il vuoto dello spigolo sud
    for i in range(40):
        x, d = caso.uniform(-2.4, 2.1), caso.uniform(-2.6, 1.8)
        ciuffo(x, d, macerie(x, d), 0.22, caso.uniform(0.2, 0.45), SEME + 5000 + i, 20)
    # erba secca sulle cime
    for _ in range(46):
        x, d = caso.choice(((caso.uniform(-2.0, 1.7), caso.uniform(2.4, 3.4)), (caso.uniform(-1.9, 1.6), caso.uniform(2.4, 3.4)), (caso.uniform(1.2, 3.6), caso.uniform(-3.3, -2.2)), (caso.uniform(2.6, 3.5), caso.uniform(-1.4, 2.6)), (caso.uniform(-3.5, -2.6), caso.uniform(0.3, 2.4))))
        ciuffo(x, d, cima_di(x, d), 0.22, caso.uniform(0.25, 0.5), SEME + int(caso.random() * 9999), 22)
    # l'agave in cima, a ponente
    x, d = -1.75, 2.85
    z = cima_di(x, d)
    for i in range(9):
        a = 2 * math.pi * i / 9
        su, l = caso.uniform(0.6, 1.3), caso.uniform(0.3, 0.45)
        p, q = np.array([math.cos(a), 0, math.sin(a)]), np.array([-math.sin(a), 0, math.cos(a)])
        b = np.array([x, z, d])
        v = [b - q * 0.04, b + q * 0.04, b + p * l * 0.5 * math.cos(su) + np.array([0, l * 0.5 * math.sin(su), 0]) + q * 0.045, b + p * l * math.cos(su) + np.array([0, l * math.sin(su), 0]), b + p * l * 0.5 * math.cos(su) + np.array([0, l * 0.5 * math.sin(su), 0]) - q * 0.045]
        kit.add(m.GH, [P(*w) for w in v], [[0, 1, 2, 3, 4], [4, 3, 2, 1, 0]])
    # fichi d'India sul crollo, a mezzogiorno (1989)
    for x, d, g in ((-4.9, 1.9, 5), (-5.6, 0.4, 4), (-4.4, 4.4, 4), (-5.9, 2.7, 4), (-2.9, 4.8, 3)):
        fico(caso, x, d, vero(x, d), g)
    # la macchia verso il mare e sui fianchi
    for x, d, r, h in ((-4.7, 5.4, 0.7, 0.9), (-3.6, 5.6, 0.8, 0.85), (-2.6, 5.3, 0.7, 0.75), (-1.5, 5.8, 0.75, 0.7), (-0.4, 6.0, 0.6, 0.55), (0.6, 6.3, 0.7, 0.6), (2.5, 6.0, 0.7, 0.65), (3.6, 5.6, 0.8, 0.9), (4.6, 5.2, 0.8, 1.05), (5.3, 4.2, 0.7, 1.0),
                       (5.5, 2.9, 0.6, 0.7), (-6.4, 4.4, 0.7, 0.9), (-5.6, -2.3, 0.6, 0.7), (5.4, -3.6, 0.7, 0.8), (6.2, -2.2, 0.6, 0.6), (4.9, -5.4, 0.5, 0.5)):
        for i in range(3):
            a, q = caso.uniform(0, 2.1) + 2.1 * i, r * caso.uniform(0.55, 0.75)
            xx, dd = x + r * 0.5 * math.cos(a), d + r * 0.5 * math.sin(a)
            c(xx, dd, vero(xx, dd) - 0.12, q, h * caso.uniform(0.7, 1.05), 55)
    n = 0
    while n < 150:                                            # erba secca e cespuglietti sulla scarpata
        x, d = caso.uniform(-8.5, 8.5), caso.uniform(-9, 7)
        if max(abs(x), abs(d)) < 4.5 or cumulo(x, d) < 0.1 or (-7.5 < x < 0 and -6.5 < d < 0):
            continue
        ciuffo(x, d, vero(x, d), 0.25, caso.uniform(0.2, 0.5), SEME + 3000 + n, 22)
        if n % 3 == 0:
            c(x, d, vero(x, d) - 0.05, 0.28, 0.32, 24, n % 8 == 0)
        n += 1


def scatola(mat, x0, x1, d0, d1, z0, z1, cima=None):
    q = cima or (x0, x1, d0, d1)
    v = [P(x, z, d) for z, (a, b, c, e) in ((z0, (x0, x1, d0, d1)), (z1, q)) for x, d in ((a, e), (b, e), (b, c), (a, c))]
    kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def tappeto(quota, a, b, n, dove):
    """superficie su cui si cammina, solo per gli urti."""
    q = [a + (b - a) * i / n for i in range(n + 1)]
    for x0, x1 in zip(q, q[1:]):
        for d0, d1 in zip(q, q[1:]):
            giro = ((x0, d1), (x1, d1), (x1, d0), (x0, d0))
            if any(dove(*p) for p in giro):
                kit.add(m.LA, [P(x, quota(x, d), d) for x, d in giro], [[0, 1, 2, 3]])


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    v, facce = pelle()
    pietre(v, facce)
    cantonale()
    vero = terra()
    sassi(vero)
    verde(vero)

    def urto():
        scatola(m.PO, -4.0, 4.0, -3.9, 4.0, -1.5, 1.1)
        scatola(m.PO, -3.6, 4.0, 2.2, 4.0, 1.1, 3.0, (-3.0, 3.6, 2.2, 3.8))
        scatola(m.PO, -2.2, 2.3, 2.3, 3.75, 3.0, 5.4, (-1.7, 1.6, 2.4, 3.6))
        scatola(m.PO, 2.3, 4.0, -3.9, 2.3, 1.1, 4.3, (2.5, 3.65, -3.4, 2.5))
        scatola(m.PO, -4.0, -2.4, -0.7, 2.3, 1.1, 3.9, (-3.65, -2.5, -0.3, 2.3))
        scatola(m.PO, 0.9, 2.4, -3.9, -2.1, 1.1, 3.9)
        scatola(m.PO, -3.9, 1.0, -4.0, -3.2, 1.1, 1.95)
        # dove si cammina: la scarpata, il crollo e le macerie dentro, a maglie larghe ma alla quota che si vede
        tappeto(vero, -9.9, 9.9, 22, lambda x, d: cumulo(x, d) > 0.04)
        tappeto(macerie, -2.7, 2.5, 7, lambda x, d: True)
    tc.solo_urto(urto)


def da_lontano():
    """al posto delle pietre: la stessa forma scavata, a maglie da 45 cm, con la pietra disegnata nella texture."""
    p = 0.45
    xs, zs = np.arange(-4.5, 4.51, p), np.arange(-0.9, 6.0, p)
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


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    immagini = scultura.pietre_texture("tdis_", SEME, {
        m.CI: ("rumore", 256, 0.16, 0.03), m.PN: ("rumore", 256, 0.14, 0.02), m.PO: ("rumore", 256, 0.12, 0.01), m.PE: ("rumore", 256, 0.2, 0.06), m.PI: ("rumore", 256, 0.09, 0.02), m.SC: rumore(0.2, 0.05), m.CO: rumore(0.2, 0.05), m.PC: ("rumore", 256, 0.14, 0.03),
        m.RO: ("rumore", 256, 0.16, 0.05), m.LA: ("rumore", 256, 0.22, 0.06), m.TE: rumore(0.15, 0.0), m.SE: rumore(0.25, 0.02), m.VI: rumore(0.22, 0.05), m.VF: rumore(0.18, 0.0), m.VE: rumore(0.12, 0.03), m.GH: rumore(0.1, 0.0)})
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
    kit.add(m.PN, [P(0.1 * i, 0.2, 0.1 * j) for i, j in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])      # la texture da lontano vuole il materiale nel modello: sta sotto le macerie
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.PN, m.LA))
    ob["lod1_via"] = ",".join((m.VF, m.TE, m.CI, m.PE, m.PI, m.PC, m.SC, m.CO, m.VE, m.GH))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-6.0, gira=False))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
