"""
Torre di Andrano, o di Porto di Ripa (metà Cinquecento), com'è oggi dopo il restauro: resta il tronco di cono della base, di pietrame,
diviso da quattordici catene di conci; tetto piano, prato chiuso da un muretto di pietra a forma di goccia.

Fronte = levante, verso la strada e il mare: x corre a destra di chi la guarda (nord), d verso chi guarda (est). L'origine è l'asse della torre.
Gli azimut sono veri (0 = nord, 90 = est). Torre e muretto sono superfici stese in piano: u = metri lungo il giro, v = quota;
le pietre si tagliano lì e poi si posano al loro posto con una mappa (u, v, sporgenza) -> (x, z, d).

    blender -b Modelli/andrano_torre.blend --python Modelli/andrano_torre.py [-- bozza]
    blender -b Modelli/andrano_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/andrano_torre/LEGGIMI.md.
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

ID, SEME = "andrano_torre", 1569
PIETRA = (0.80, 0.76, 0.68)
m = tc.materiali("tand_", {
    **{n: PIETRA for n in ("PO", "PN", "CI")},
    "PC": (0.69, 0.64, 0.55),           # conci vecchi, grigi
    "GH": (0.75, 0.66, 0.48),           # conci nuovi o scrostati: tufo giallo
    "PR": (0.40, 0.37, 0.31),           # conci anneriti dai licheni
    "PE": (0.47, 0.42, 0.35),           # la malta
    "PI": (0.68, 0.62, 0.53),           # l'intonaco vecchio
    "RO": (0.80, 0.77, 0.70),           # il muretto, di pietra bianca
    "CO": (0.72, 0.69, 0.62),           # la copertina del muretto
    "SL": (0.68, 0.61, 0.50),           # il tetto
    "BU": (0.09, 0.08, 0.07),
    "TE": (0.64, 0.57, 0.37), "SE": (0.42, 0.33, 0.23), "SC": (0.60, 0.58, 0.34),      # erba secca, rami secchi, canne
    "VI": (0.13, 0.20, 0.09), "VF": (0.28, 0.38, 0.15),
})
P = kit.P
CIMA, TETTO, SCARPA, FONDO = 5.0, 4.92, 0.137, -1.5       # quota della cima, raggio in cima, rientro per metro, dove finisce sotto terra
RM = 5.28                                                  # raggio medio: le u sono metri a questo raggio
GIRO = 2 * math.pi * RM
CATENE = [101.5 + 360 / 14 * k for k in range(14)]
# di che colore sono i conci: catena -> fasce (da, a, materiale); dove non si dice, grigi. Dalle foto; a mezzogiorno e a ponente inventati simili
COLORI = {0: ((4.5, 4.8, "GH"),), 1: ((0.4, 3.9, "GH"),), 2: ((2.0, 3.2, "GH"), (4.2, 5, "PR")), 4: ((1.2, 2.6, "GH"),), 6: ((3.0, 4.4, "GH"), (4.4, 5, "PR")),
          7: ((4.6, 5, "PR"),), 8: ((1.75, 4.3, "GH"), (4.3, 5, "PR")), 9: ((2.0, 3.0, "GH"), (3.0, 5, "PR")), 10: ((1.95, 3.35, "GH"), (1.25, 1.55, "GH"), (3.35, 5, "PR")),
          11: (), 12: ((1.3, 1.6, "GH"),), 13: ((1.45, 2.45, "GH"), (4.4, 5, "PR"))}
# il muretto: est, nord in metri dall'asse, dalle foto aeree; aperto a ponente
MURETTO = [(-18.6, 6.4), (-14.9, 6.5), (-11.7, 6.4), (-9.6, 7.3), (-7.2, 9.5), (-4.4, 11.0), (-1.5, 11.5), (2.0, 10.8), (5.5, 8.9), (8.0, 6.3), (9.4, 3.2), (9.5, -0.3),
           (8.3, -3.6), (6.1, -6.7), (2.6, -10.8), (-0.9, -14.6), (-3.5, -16.8), (-14.4, -8.2), (-18.6, -5.4)]
SPIGOLO = 16                                               # l'unico spigolo vivo del muretto
ALTO, LARGO = 0.80, 0.46
BUCO = (-0.9, -0.9)                                        # il foro della cisterna sul tetto (est, nord)


def onda(u, z, seme):
    i, j = math.floor(u), math.floor(z)
    a, b = u - i, z - j
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    h = lambda x, y: math.sin(x * 127.1 + y * 311.7 + seme * 74.7) * 43758.5453 % 1.0 * 2 - 1
    return (h(i, j) * (1 - a) + h(i + 1, j) * a) * (1 - b) + (h(i, j + 1) * (1 - a) + h(i + 1, j + 1) * a) * b


def liscio(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def scarto(a, b):
    return (a - b + 180) % 360 - 180


def qui(a, r):
    """azimut e distanza -> x (nord), d (est)."""
    a = math.radians(a)
    return r * math.cos(a), r * math.sin(a)


def raggio(z):
    return TETTO + (CIMA - z) * SCARPA


def cono(u, v, o=0.0):
    x, d = qui(math.degrees(u / RM), raggio(v) + o)
    return np.array((x, v + o * SCARPA, d))


def azimut(u):
    return math.degrees(u / RM) % 360


def catena(u):
    """numero della catena più vicina e distanza dal suo asse, in metri."""
    k = round((azimut(u) - CATENE[0]) / (360 / 14)) % 14
    return k, math.radians(scarto(azimut(u), CATENE[k])) * RM


def intonaco(u, v):
    """0-1: la malta vecchia rimasta a filo, a chiazze."""
    a = azimut(u)
    q = 0.0
    for c, z, la, lz, forte in ((-30, 1.35, 15, 1.1, 0.95), (108, 2.3, 14, 1.1, 0.75), (92, 3.7, 8, 0.7, 0.6), (195, 1.2, 14, 1.0, 0.8), (262, 2.6, 12, 1.2, 0.7), (300, 1.0, 9, 0.8, 0.6)):
        q = max(q, forte * (1.15 - math.hypot(scarto(a, c) / la, (v - z) / lz)))
    return max(0.0, min(1.0, q + 0.30 * onda(u * 0.9, v * 1.3, 23) + 0.25 * onda(u * 2.3, v * 2.6, 29)))


def gira(v, fuori):
    """True se il giro dei punti (già di Blender) guarda verso 'fuori'."""
    w = np.array(v)
    n = sum(np.cross(w[i] - w[0], w[i + 1] - w[0]) for i in range(1, len(w) - 1))
    return n @ np.array(P(*fuori)) > 0


# ---- pietre stese in piano -----------------------------------------------------------------------------------------------------------
def posa(mat, mappa, u0, u1, basso, alto, grana, quote, misure, seme, libero=None, periodo=None, ritmo=1.5, sporge=(0.02, 0.095), togli=None, fitte=220):
    """riveste la striscia u0..u1, basso(u)..alto(u) di pietre: ognuna è la zona più vicina al suo punto, tagliata a metà strada dalle vicine.
    libero(u, v) = quanto manca al bordo (negativo: niente pietra); ritmo > 1 = pietre sdraiate."""
    caso = random.Random(seme)
    n = int((u1 - u0) * (alto((u0 + u1) / 2) - basso((u0 + u1) / 2)) * fitte)
    lato, celle, punti = 0.5, {}, []

    def vicini(u, v):
        for i in range(-1, 2):
            for j in range(-1, 2):
                k = math.floor(u / lato) + i
                for s in ((0,) if not periodo else (0, periodo, -periodo)):
                    kk = math.floor((u + s) / lato) + i if s else k
                    for q in celle.get((kk, math.floor(v / lato) + j), ()):
                        yield q[0] - s, q[1], q[2]
    for i in range(n):
        g = next(g for p, g in zip(quote, misure) if i < p * n)
        u = caso.uniform(u0, u1)
        v = caso.uniform(basso(u), alto(u))
        r = grana * g * caso.uniform(0.9, 1.1)
        if libero and libero(u, v) < min(r, 0.09):
            continue
        if any((u - a) ** 2 + (ritmo * (v - b)) ** 2 < (r + c) ** 2 for a, b, c in vicini(u, v)):
            continue
        celle.setdefault((math.floor(u / lato), math.floor(v / lato)), []).append((u, v, r))
        punti.append((u, v, r))
    for u, v, r in punti:
        if togli and togli(u, v, r, caso):
            continue
        t = max(0.8, min(1.5, r / 0.11))
        poli = [(x * t, y * t) for x, y in ((-0.34, -0.22), (-0.2, -0.28), (0.2, -0.28), (0.34, -0.22), (0.34, 0.22), (0.2, 0.28), (-0.2, 0.28), (-0.34, 0.22))]
        tagli = [(a - u, (b - v) * ritmo * ritmo, ((a - u) ** 2 + ((b - v) * ritmo) ** 2) * r / (r + c)) for a, b, c in vicini(u, v) if (a, b) != (u, v) and abs(a - u) + abs(b - v) < 1.1]
        tagli += [(0, 1, alto(u) - v), (0, -1, v - basso(u))]
        if libero:                                            # il filo delle catene
            for s in (-1, 1):
                l = 0.0
                while l < 0.4 and libero(u + s * l, v) > 0:
                    l += 0.03
                if l < 0.4:
                    tagli.append((s, 0, l))
        for a, b, s in tagli:
            f, nuovo = [a * x + b * y - s for x, y in poli], []
            for i in range(len(poli)):
                (xa, ya), (xb, yb), fa, fb = poli[i], poli[(i + 1) % len(poli)], f[i], f[(i + 1) % len(poli)]
                if fa <= 0:
                    nuovo.append((xa, ya))
                if fa * fb < 0:
                    w = fa / (fa - fb)
                    nuovo.append((xa + (xb - xa) * w, ya + (yb - ya) * w))
            poli = nuovo
            if len(poli) < 3:
                break
        netti = []
        for p in poli:
            if not netti or math.dist(p, netti[-1]) > 0.035:
                netti.append(p)
        if len(netti) > 3 and math.dist(netti[0], netti[-1]) < 0.035:
            netti.pop()
        if len(netti) < 3:
            continue
        cx, cy = sum(p[0] for p in netti) / len(netti), sum(p[1] for p in netti) / len(netti)
        esce = caso.uniform(*sporge) * (0.6 + 0.4 * r / 0.1)
        ia, ib, tondo, z = caso.uniform(-0.3, 0.3), caso.uniform(-0.35, 0.25), caso.uniform(0.008, 0.035) * min(1, r / 0.08), []
        for rientra, o in ((0.003, -0.05), (0.007 + tondo, esce)):
            for x, y in netti:
                l = math.hypot(x - cx, y - cy) or 1
                f = max(0.35, 1 - rientra / l) * caso.uniform(0.82, 1.0)
                xx, yy = cx + (x - cx) * f, cy + (y - cy) * f
                z.append(P(*mappa(u + xx, v + yy, o + ((xx - cx) * ia + (yy - cy) * ib if o > 0 else 0))))
        z.append(P(*mappa(u + cx, v + cy, esce + caso.uniform(0.005, 0.03))))
        t = len(netti)
        f = [[t + i, t + (i + 1) % t, 2 * t] for i in range(t)] + [[i, (i + 1) % t, t + (i + 1) % t, t + i] for i in range(t)]
        if not gira(z[t:2 * t], mappa(u, v, 1.0) - mappa(u, v, 0.0)):
            f = [q[::-1] for q in f]
        kit.add(mat(u, v, caso) if callable(mat) else mat, z, f)


QUOTE, MISURE = (0.003, 0.015, 0.05, 0.14, 0.38, 1.01), (1.95, 1.5, 1.12, 0.82, 0.6, 0.43)


def mezza(k, v):
    """mezza larghezza della catena a quella quota: un corso largo e uno stretto."""
    j = math.floor((v - FONDO) / 0.24)
    h = math.sin(k * 12.9 + j * 78.2) * 43758.5453 % 1.0
    return (0.42 if (j + k) % 2 else 0.31) * (0.84 + 0.32 * h)


def libero(u, v):
    k, s = catena(u)
    return abs(s) - mezza(k, v) - 0.012


def pelle():
    """la malta: il cono intero, e tre centimetri più in fuori l'intonaco dove è rimasto."""
    nu, zz = 168, np.linspace(FONDO, CIMA - 0.02, 27)
    v = [P(*cono(GIRO * i / nu, z)) for z in zz for i in range(nu)]
    malta, muro = [], []
    for j in range(len(zz) - 1):
        for i in range(nu):
            q = [j * nu + i, j * nu + (i + 1) % nu, (j + 1) * nu + (i + 1) % nu, (j + 1) * nu + i]
            u = GIRO * (i + 0.5) / nu
            (malta if intonaco(u, (zz[j] + zz[j + 1]) / 2) > 0.55 else muro).append(q)
    if not gira([v[w] for w in muro[0]], cono(GIRO * 0.5 / nu, 0, 1) - cono(GIRO * 0.5 / nu, 0)):
        malta, muro = [q[::-1] for q in malta], [q[::-1] for q in muro]
    kit.add(m.PE, v, muro)
    bordo, usati = {w for q in muro for w in q}, sorted({w for q in malta for w in q})
    dove = {w: t for t, w in enumerate(usati)}
    kit.add(m.PI, [P(*cono(GIRO * (w % nu) / nu, zz[w // nu], 0.0 if w in bordo else 0.032)) for w in usati], [[dove[w] for w in q] for q in malta])


def pietre():
    def via(u, v, r, caso):
        return (intonaco(u, v) > 0.66 and caso.random() < 0.9) or (r < 0.07 and caso.random() < 0.08)
    posa(m.CI, cono, 0, GIRO, lambda u: -0.9, lambda u: CIMA - 0.03, 0.092, QUOTE, MISURE, SEME + 1, libero, GIRO, togli=via)


def blocco(mat, v):
    """otto spigoli (quattro sotto, quattro sopra), con le facce girate in fuori."""
    c, f = np.mean(v, axis=0), []
    for q in ([0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]):
        w = np.array([v[i] for i in q])
        f.append(q if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) - c) > 0 else q[::-1])
    kit.add(mat, [tuple(q) for q in v], f)


def catene():
    caso = random.Random(SEME + 2)
    for k, a in enumerate(CATENE):
        uc = math.radians(a) * RM
        j = 3
        while True:
            z0 = FONDO + 0.24 * j
            if z0 > CIMA - 0.06:
                break
            z1, w = min(z0 + 0.24, CIMA - 0.01), mezza(k, z0 + 0.12)
            mat = m.PC
            for b, c, s in COLORI.get(k, ((1.5, 3.0, "GH"),) if k in (3, 5) else ()):
                if b <= (z0 + z1) / 2 < c and caso.random() < (0.9 if k in (8, 10) or s == "PR" else 0.45):
                    mat = getattr(m, s)
            # uno o due pezzi per corso; il tufo giallo è quello che si sgretola: sta più indietro e ha la faccia mangiata
            taglio = [] if (j + k) % 3 else [caso.uniform(-0.12, 0.12)]
            pezzi = [-w] + taglio + [w]
            for p, q in zip(pezzi, pezzi[1:]):
                o = caso.uniform(0.030, 0.045) if mat == m.GH else caso.uniform(0.022, 0.05)
                pp, qq = p + 0.005, q - 0.005
                nu, nv, v = 4, 3, []
                for r in range(nv):
                    for c in range(nu):
                        orlo = r in (0, nv - 1) or c in (0, nu - 1)
                        s = o - (0.012 if orlo else 0) + (0 if orlo else caso.uniform(-0.024, 0.006) if mat == m.GH else caso.uniform(-0.010, 0.006))
                        g = lambda e: caso.uniform(-e, e)
                        v.append(P(*cono(uc + pp + (qq - pp) * c / (nu - 1) + g(0.007), z0 + 0.005 + (z1 - z0 - 0.01) * r / (nv - 1) + g(0.005), s)))
                n = len(v)
                giro = [0, 1, 2, 3, 7, 11, 10, 9, 8, 4]
                for i in giro:
                    r, c = divmod(i, nu)
                    v.append(P(*cono(uc + pp + (qq - pp) * c / (nu - 1), z0 + 0.005 + (z1 - z0 - 0.01) * r / (nv - 1), -0.05)))
                f = [[r * nu + c, r * nu + c + 1, (r + 1) * nu + c + 1, (r + 1) * nu + c] for r in range(nv - 1) for c in range(nu - 1)]
                f += [[n + i, n + (i + 1) % 10, giro[(i + 1) % 10], giro[i]] for i in range(10)]
                if not gira([v[i] for i in f[0]], cono(uc, z0, 1) - cono(uc, z0)):
                    f = [q[::-1] for q in f]
                kit.add(mat, v, f)
            j += 1


def tetto():
    """il battuto piano col bordo consumato e il foro della cisterna."""
    caso, n = random.Random(SEME + 3), 84
    fuori = [P(*cono(GIRO * i / n, CIMA - 0.05 + caso.uniform(-0.008, 0.008), 0.045 + caso.uniform(-0.012, 0.012))) for i in range(n)]
    orlo = [P(*cono(GIRO * i / n, CIMA + 0.02 + caso.uniform(-0.012, 0.012), 0.02 + caso.uniform(-0.015, 0.01))) for i in range(n)]
    dentro = [P(*cono(GIRO * i / n, CIMA + 0.03, -0.35)) for i in range(n)]
    v = fuori + orlo + dentro + [P(0, CIMA + 0.06, 0)]
    f = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(2) for i in range(n)]
    if not gira([v[i] for i in f[n]], (0, 1, 0)):
        f = [q[::-1] for q in f]
    t = [[2 * n + i, 2 * n + (i + 1) % n, 3 * n] for i in range(n)]
    if not gira([v[i] for i in t[0]], (0, 1, 0)):
        t = [q[::-1] for q in t]
    kit.add(m.CO, v, f)
    kit.add(m.SL, v, t)
    e, nord = BUCO
    kit.cyl(m.PC, nord, e, CIMA, CIMA + 0.17, 0.42, 0.40, 12)
    kit.cyl(m.BU, nord, e, CIMA + 0.17, CIMA + 0.18, 0.27, 0.27, 12)


# ---- il muretto ----------------------------------------------------------------------------------------------------------------------
def linea():
    """l'asse del muretto, curvo e con un solo spigolo vivo: punti ogni 40 cm, (x, d), e i metri percorsi."""
    pp = [np.array((n, e)) for e, n in MURETTO]
    fine = []
    for tratto in (pp[:SPIGOLO + 1], pp[SPIGOLO:]):
        q = [2 * tratto[0] - tratto[1]] + tratto + [2 * tratto[-1] - tratto[-2]]
        for i in range(1, len(q) - 2):
            passi = max(2, round(np.linalg.norm(q[i + 1] - q[i]) / 0.4))
            for t in np.arange(passi) / passi:
                a, b, c, d = q[i - 1:i + 3]
                fine.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    fine.append(pp[-1])
    fine = np.array(fine)
    return fine, np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(fine, axis=0), axis=1))])


def muretto(ter):
    asse, s = linea()
    tot = s[-1]
    punto = lambda u: np.array([np.interp(u, s, asse[:, 0]), np.interp(u, s, asse[:, 1])])

    def lato(u):
        t = punto(min(u + 0.12, tot)) - punto(max(u - 0.12, 0))
        t /= np.linalg.norm(t)
        return np.array((t[1], -t[0]))
    terra = lambda u: ter(*punto(u))

    def faccia(segno):
        def mappa(u, v, o=0.0):
            u = min(max(u, 0.0), tot)
            p = punto(u) + lato(u) * segno * (LARGO / 2 + o - 0.05 * (v / ALTO))
            return np.array((p[0], terra(u) + v, p[1]))
        return mappa
    n = round(tot / 0.5)
    for segno in (-1, 1):
        mp = faccia(segno)
        v = [P(*mp(tot * i / n, h, -0.01)) for i in range(n + 1) for h in (-0.45, ALTO)]
        f = [[2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1] for i in range(n)]
        if not gira([v[q] for q in f[0]], mp(tot / n, 0, 1) - mp(tot / n, 0, 0)):
            f = [q[::-1] for q in f]
        kit.add(m.PI, v, f)
        posa(m.RO, mp, 0.05, tot - 0.05, lambda u: -0.12, lambda u: ALTO - 0.02, 0.155, (0.02, 0.08, 0.25, 1.01), (1.35, 1.0, 0.72, 0.45), SEME + 20 + segno, ritmo=1.25, sporge=(0.012, 0.045), fitte=130)
    # la copertina: malta e pietre a filo, bordi storti
    caso, n = random.Random(SEME + 6), round(tot / 0.4)
    v = []
    for i in range(n + 1):
        u = tot * i / n
        for o, h in ((-0.27, -0.03), (-0.21, 0.035), (0.0, 0.055), (0.21, 0.035), (0.27, -0.03)):
            p = punto(u) + lato(u) * (o + caso.uniform(-0.018, 0.018))
            v.append(P(p[0], terra(u) + ALTO + h + caso.uniform(-0.012, 0.012), p[1]))
    f = [[i * 5 + j, i * 5 + j + 1, (i + 1) * 5 + j + 1, (i + 1) * 5 + j] for i in range(n) for j in range(4)]
    if not gira([v[q] for q in f[1]], (0, 1, 0)):
        f = [q[::-1] for q in f]
    kit.add(m.CO, v, f)
    for u, verso in ((0.0, -1), (tot, 1)):                     # le due testate
        a = punto(u)
        t = punto(min(u + 0.3, tot)) - punto(max(u - 0.3, 0))
        t /= np.linalg.norm(t)
        l = lato(u)
        z, k = -0.4, 0
        while z < ALTO - 0.05:
            h = caso.uniform(0.18, 0.27)
            q = [a + t * verso * e + l * w * (LARGO / 2 + 0.02) for e, w in ((-0.22, -1), (0.03, -1), (0.03, 1), (-0.22, 1))]
            blocco(m.RO, [P(p[0] + caso.uniform(-0.012, 0.012), terra(u) + zz, p[1] + caso.uniform(-0.012, 0.012)) for zz in (z + 0.008, min(z + h, ALTO) - 0.008) for p in q])
            z += h
    # il foro di scolo verso la strada
    k = int(np.argmin(np.hypot(asse[:, 0] - 0.4, asse[:, 1] - 9.4)))
    for segno in (-1, 1):
        mp = faccia(segno)
        v = [P(*mp(s[k] + a, h, 0.055)) for a, h in ((-0.08, 0.22), (0.08, 0.22), (0.08, 0.5), (-0.08, 0.5))]
        kit.add(m.BU, v, [[0, 1, 2, 3] if gira(v, mp(s[k], 0, 1) - mp(s[k], 0, 0)) else [3, 2, 1, 0]])


# ---- il verde ------------------------------------------------------------------------------------------------------------------------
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
    u = math.radians(a) * RM
    c, fuori = np.array(P(*cono(u, z, 0.02))), np.array(P(*(cono(u, z, 1) - cono(u, z))))
    for _ in range(round(14 + 85 * r)):
        s = np.array([caso.gauss(0, 0.5) for _ in range(3)]) * r
        s = s + fuori * (abs(s @ fuori) - s @ fuori + 0.02)
        foglia(caso, c + s - np.array([0, 0, 0.35 * r]), caso.uniform(0.03, 0.05) + r * 0.08, m.VI if caso.random() < 0.6 else m.VF)


def cespuglio(caso, a, z, largo, lungo, n, secchi):
    """rami che escono da una fessura e ricadono: verdi con le foglie, nudi i secchi."""
    uc = math.radians(a) * RM
    for r in range(n + secchi):
        vivo = r < n
        u, apre = caso.gauss(0, 0.12) * largo, caso.uniform(-1, 1) * largo
        l, gonfio, su = lungo * caso.uniform(0.4, 1.1), caso.uniform(0.12, 0.5) * largo ** 0.5, caso.uniform(0.0, 0.3 if not vivo else 0.12)
        pp = [np.array(P(*cono(uc + u + apre * math.sin(t * math.pi / 2), z + su * math.sin(t * 4) * (1 - t) - l * t ** 1.5, 0.02 + gonfio * math.sin(math.pi * min(1, t * 0.85 + 0.08))))) for t in (0, 0.25, 0.5, 0.75, 1)]
        lato = np.cross(pp[1] - pp[0], (0, 0, 1.0))
        lato /= max(1e-6, np.linalg.norm(lato))
        v = []
        for k, p in enumerate(pp):
            w = 0.008 * (1 - k / 5.5)
            v += [tuple(p - lato * w), tuple(p + lato * w)]
        f = [[2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2] for k in range(4)]
        if not vivo or r % 3 == 0:
            kit.add(m.SE, v, f + [q[::-1] for q in f])
        if vivo:
            for _ in range(11):
                t = caso.random() * 3.999
                p = pp[int(t)] * (1 - t % 1) + pp[int(t) + 1] * (t % 1) + np.array([caso.uniform(-0.05, 0.05) for _ in range(3)])
                foglia(caso, p, caso.uniform(0.04, 0.07), m.VI if caso.random() < 0.55 else m.VF)


def ciuffo(caso, x, d, z, r, h, n, mat):
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.014
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(mat, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def canna(caso, x, d, z, h):
    """una canna: fusto sottile che pende un po', foglie lunghe che ricadono."""
    b, pende = caso.uniform(0, 6.28), h * caso.uniform(0.03, 0.14)
    asse = lambda t: np.array(P(x + math.cos(b) * pende * t * t, z + h * t, d + math.sin(b) * pende * t * t))
    v = []
    for t, r in ((-0.05, 0.014), (0.5, 0.011), (1.0, 0.004)):
        v += [tuple(asse(t) + np.array((r * math.cos(k * 2.094), r * math.sin(k * 2.094), 0))) for k in range(3)]
    kit.add(m.SC, v, [[j * 3 + k, j * 3 + (k + 1) % 3, j * 3 + 3 + (k + 1) % 3, j * 3 + 3 + k] for j in range(2) for k in range(3)])
    for i in range(caso.randint(5, 9)):
        t, g, l = caso.uniform(0.25, 0.98), caso.uniform(0, 6.28), caso.uniform(0.25, 0.5)
        p, v1, w = asse(t), np.array((math.cos(g), math.sin(g), 0)), np.array((-math.sin(g), math.cos(g), 0)) * 0.018
        a, c = p + v1 * l * 0.5 + (0, 0, l * 0.35), p + v1 * l + (0, 0, l * caso.uniform(-0.2, 0.25))
        q = [tuple(p), tuple(a - w), tuple(c), tuple(a + w)]
        kit.add(m.VF if caso.random() < 0.65 else m.SC, q, [[0, 1, 2, 3], [3, 2, 1, 0]])


def nel_prato(e, n, margine=0.5):
    """dentro il giro del muretto."""
    q, dentro = MURETTO, False
    for (xa, ya), (xb, yb) in zip(q, q[1:] + q[:1]):
        if (ya > n) != (yb > n) and e < xa + (xb - xa) * (n - ya) / (yb - ya):
            dentro = not dentro
        l = max(1e-6, (xb - xa) ** 2 + (yb - ya) ** 2)
        t = max(0, min(1, ((e - xa) * (xb - xa) + (n - ya) * (yb - ya)) / l))
        if math.hypot(e - xa - (xb - xa) * t, n - ya - (yb - ya) * t) < margine:
            return False
    return dentro


def verde(ter):
    caso = random.Random(SEME + 40)
    # nelle fessure: azimut, quota, raggio (dalle due foto; mezzogiorno e ponente inventati simili)
    for a, z, r in ((7, 4.8, 0.17), (18, 4.65, 0.15), (28.5, 4.75, 0.16), (36, 4.7, 0.16), (11.5, 2.8, 0.13), (4.5, 3.5, 0.13), (-12, 3.05, 0.2), (-8, 3.65, 0.15), (-30, 2.3, 0.2), (-31, 4.75, 0.15), (-25, 2.5, 0.12), (-19.5, 1.8, 0.16), (25, 1.0, 0.16),
                    (28, 3.3, 0.16), (-14, 4.2, 0.12), (-16, 2.9, 0.12), (32, 2.0, 0.15), (40, 3.6, 0.15), (106, 4.55, 0.16), (96, 4.8, 0.14), (69, 3.6, 0.12), (96, 1.6, 0.12), (79.5, 4.35, 0.13), (70, 4.9, 0.12), (112, 3.4, 0.12), (124, 2.1, 0.13),
                    (150, 4.6, 0.16), (163, 2.9, 0.14), (178, 4.2, 0.15), (190, 1.8, 0.14), (205, 3.7, 0.17), (221, 4.7, 0.15), (236, 2.4, 0.14), (249, 3.9, 0.16), (263, 4.6, 0.14), (281, 1.7, 0.13), (292, 3.4, 0.15), (55, 1.4, 0.13)):
        cuscino(caso, a, z, r)
    # i cespugli: azimut, quota, mezza larghezza, quanto pende, rami verdi, rami secchi
    for q in ((13, 4.65, 0.38, 0.5, 34, 10), (58, 4.5, 0.42, 0.55, 4, 70), (37, 4.15, 0.45, 0.75, 6, 90), (90, 4.4, 0.4, 0.45, 5, 46), (172, 4.7, 0.4, 0.6, 22, 30), (228, 4.4, 0.42, 0.7, 26, 24), (-46, 4.8, 0.3, 0.4, 16, 14)):
        cespuglio(caso, *q)
    for a, h, n in ((140, 0.45, 60), (107, 0.3, 34), (122, 0.22, 20), (209, 0.4, 44), (252, 0.25, 22)):          # secchi sull'orlo del tetto
        x, d = qui(a, TETTO - 0.35)
        ciuffo(caso, x, d, CIMA + 0.05, h * 1.2, h, n, m.SE)
    # il prato: più alto contro la torre e il muretto
    n = 0
    while n < 330:
        e, nn = caso.uniform(-19, 10), caso.uniform(-17, 12)
        r = math.hypot(e, nn)
        if r < 5.75 or not nel_prato(e, nn, 0.4):
            continue
        ciuffo(caso, nn, e, ter(nn, e), 0.26, caso.uniform(0.15, 0.45), 16, m.VF if n % 5 < 3 else m.TE)
        n += 1
    for i in range(70):
        x, d = qui(caso.uniform(0, 360), caso.uniform(5.72, 6.1))
        ciuffo(caso, x, d, ter(x, d), 0.25, caso.uniform(0.25, 0.55), 18, m.VF if i % 3 else m.TE)
    # il canneto fra la torre e la strada, verso mezzogiorno e levante
    n = 0
    while n < 150:
        a = caso.gauss(142, 22)
        r = 5.95 + abs(caso.gauss(0, 1.7))
        x, d = qui(a, r)
        if not 95 < a < 200 or not nel_prato(d, x, 0.35):
            continue
        canna(caso, x, d, ter(x, d), caso.uniform(1.6, 4.2) if a > 120 else caso.uniform(1.5, 3.6))
        n += 1
    # erba ai piedi del muretto, dalla parte della strada
    asse, _ = linea()
    for i in range(6, len(asse) - 6, 2):
        t = asse[i + 1] - asse[i - 1]
        l = np.array((t[1], -t[0])) / np.linalg.norm(t)
        for segno in (-1, 1):
            if caso.random() < 0.5:
                x, d = asse[i] + l * segno * 0.34
                ciuffo(caso, x, d, ter(x, d), 0.22, caso.uniform(0.12, 0.35), 12, m.VF if caso.random() < 0.7 else m.TE)


# ---- urti e vista da lontano ---------------------------------------------------------------------------------------------------------
def urto():
    n = 20
    v = [P(*cono(GIRO * i / n, z)) for z in (FONDO, CIMA + 0.03) for i in range(n)]
    f = [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    c = np.mean(v, axis=0)
    for q in f:
        w = np.array([v[i] for i in q])
        if np.cross(w[1] - w[0], w[2] - w[1]) @ (w.mean(axis=0) - c) < 0:
            q.reverse()
    kit.add(m.PO, v, f)
    ter = tc.terreno(ID)
    for a, b in tratti():
        blocco(m.PO, muro_dritto(a, b, ter))


def tratti():
    """il muretto in pezzi dritti, per gli urti e per la vista da lontano."""
    asse, s = linea()
    k = [int(np.argmin(np.abs(s - s[-1] * i / 38))) for i in range(39)]
    angolo = int(np.argmin(np.hypot(asse[:, 0] - MURETTO[SPIGOLO][1], asse[:, 1] - MURETTO[SPIGOLO][0])))
    k = sorted({angolo if abs(i - angolo) < 3 else i for i in k})
    return [(asse[a], asse[b]) for a, b in zip(k, k[1:])]


def muro_dritto(a, b, ter):
    t = (b - a) / np.linalg.norm(b - a)
    a, b = a - t * 0.06, b + t * 0.06                       # i pezzi si accavallano: nelle curve non resta la fessura
    l = np.array((t[1], -t[0])) * (LARGO / 2 + 0.03)
    return [P(p[0], ter(*q) + z, p[1]) for z in (-0.4, ALTO + 0.04) for p, q in ((a - l, a), (b - l, b), (b + l, b), (a + l, a))]


def da_lontano():
    """il cono col pietrame disegnato, le catene, il tetto e il muretto, con poche facce."""
    n, zz = 28, (FONDO, 1.0, 3.0, CIMA)
    giro_ = lambda v, f, fuori: f if gira([v[i] for i in f[0]], fuori) else [q[::-1] for q in f]
    v = [P(*cono(GIRO * i / n, z, 0.03)) for z in zz for i in range(n)]
    scultura._LONTANO.append((m.PN, v, giro_(v, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(3) for i in range(n)], cono(0.5, 0, 1) - cono(0.5, 0))))
    v = [P(*cono(GIRO * i / n, CIMA, 0.03)) for i in range(n)]
    scultura._LONTANO.append((m.SL, v, giro_(v, [list(range(n))], (0, 1, 0))))
    for k, a in enumerate(CATENE):
        u, fasce = math.radians(a) * RM, sorted(COLORI.get(k, ((1.5, 3.0, "GH"),)))
        z, pezzi = -0.9, []
        for b, c, s in fasce:
            pezzi += [(z, b, "PC")] if b > z else []
            pezzi.append((max(b, z), min(c, CIMA), s))
            z = c
        pezzi += [(z, CIMA, "PC")] if z < CIMA else []
        for b, c, s in pezzi:
            v = [P(*cono(u + e, h, 0.09)) for e, h in ((-0.36, b), (0.36, b), (0.36, c), (-0.36, c))]
            scultura._LONTANO.append((getattr(m, s), v, giro_(v, [[0, 1, 2, 3]], cono(u, 0, 1) - cono(u, 0))))
    ter = tc.terreno(ID)
    for a, b in tratti():
        v = muro_dritto(a, b, ter)
        c, f = np.mean(v, axis=0), []
        for q in ([4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6]):
            w = np.array([v[i] for i in q])
            f.append(q if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) - c) > 0 else q[::-1])
        scultura._LONTANO.append((m.CO, v, f[:1]))
        scultura._LONTANO.append((m.PO, v, f[1:]))
    for a, r, g, h in ((128, 6.9, 0.8, 1.5), (143, 7.1, 0.9, 1.8), (158, 7.0, 0.8, 1.5)):          # il canneto
        x, d = qui(a, r)
        z = ter(x, d)
        base = [P(x + g * math.cos(k * math.pi / 3), z + h * 0.45, d + g * math.sin(k * math.pi / 3)) for k in range(6)]
        scultura._LONTANO.append((m.SC, base + [P(x, z + h, d), P(x, z - 0.2, d)], [[(k + 1) % 6, k, 6] for k in range(6)] + [[k, (k + 1) % 6, 7] for k in range(6)]))


def texture():
    r = lambda v, g=0.03: ("rumore", 256, v, g)
    q = lambda v, g=0.0: ("rumore", 128, v, g)
    immagini = scultura.pietre_texture("tand_", SEME, {
        m.CI: r(0.17), m.PN: r(0.14, 0.02), m.PO: r(0.14, 0.02), m.PE: r(0.2, 0.05), m.PI: r(0.16, 0.04), m.PC: r(0.17, 0.04), m.GH: r(0.15, 0.03), m.PR: r(0.24, 0.05), m.RO: r(0.13), m.CO: r(0.14, 0.03), m.SL: r(0.07, 0.01),
        m.BU: q(0.1), m.TE: q(0.15), m.SE: q(0.25, 0.02), m.SC: q(0.15), m.VI: q(0.22, 0.05), m.VF: q(0.18)})
    # i muri visti da lontano: il pietrame disegnato, che si ripete senza giunte
    n, rng = 256, np.random.default_rng(SEME)
    y, x = np.mgrid[0:n, 0:n] / n
    p = np.array([((k + (r_ % 2) * 0.5 + rng.uniform(-0.28, 0.28)) / 6, (r_ + 0.5 + rng.uniform(-0.2, 0.2)) / 9) for r_ in range(9) for k in range(6)])
    giro = lambda a: np.abs(a - np.round(a))
    d = np.sort(np.hypot(giro(x[..., None] - p[:, 0]), 1.4 * giro(y[..., None] - p[:, 1])), axis=2)
    fuga = np.clip((d[..., 1] - d[..., 0] - 0.01) / 0.03, 0, 1)[..., None]
    for nome in (m.PN, m.PO):
        img = immagini[nome]
        px = np.array(img.pixels[:], np.float32).reshape(n, n, 4)
        px[..., :3] *= fuga + (1 - fuga) * np.array((0.62, 0.58, 0.54))
        img.pixels[:] = px.ravel()
        img.save()
    return immagini


def torre():
    scultura.collisioni_inizio()(False)
    ter = tc.terreno(ID)
    pelle()
    pietre()
    catene()
    tetto()
    muretto(ter)
    verde(ter)
    tc.solo_urto(urto)


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    for j, mat in enumerate((m.PN, m.PO)):                     # le texture da lontano vogliono il materiale nel modello: stanno dentro la torre
        kit.add(mat, [P(0.1 * i + j, 1.0, 0.1 * k) for i, k in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.PN, m.PO))
    ob["lod1_via"] = ",".join((m.CI, m.PE, m.PI, m.PC, m.GH, m.PR, m.RO, m.CO, m.SL, m.BU, m.TE, m.SE, m.SC, m.VI, m.VF))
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
