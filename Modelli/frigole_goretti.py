"""
Chiesa di Santa Maria Goretti a Frigole (1954-1955): un'ala della vecchia masseria trasformata in chiesa, con due facciate gemelle e il campanile.

  blender -b Modelli/frigole_goretti.blend --python Modelli/frigole_goretti.py [-- bozza]

x a destra della facciata sulla via (est), d verso la via (d = 0 il filo del muro), z = 0 il marciapiede, TERRA metri sopra la strada.
Misure: Tools/sorgenti/frigole_goretti (quattro foto risolte, ortofoto della Regione Puglia).
Il fianco a sud fa 87 gradi con la facciata: ha il suo piano di lavoro (nel_fianco), e il campanile sta dritto su quello.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
import kit  # noqa: E402
import numpy as np  # noqa: E402
import scultura  # noqa: E402
from kit import ball, box, disc, half_disc, lathe, prism, tube  # noqa: E402
from scultura import allarga, anello, arco, corsa, lastra, nastro, sagoma, solido, volto  # noqa: E402

ID = "frigole_goretti"
TERRA = 0.12
FILO = -1.5                                                # y del filo di facciata: il punto del luogo cade 1,5 m dentro la chiesa
M, AR, BI, VE, FE, PO = "fgo_giallo", "fgo_arancio", "fgo_bianco", "fgo_vetrata", "fgo_ferro", "fgo_porta"
TE, GI, BU, TU, TA, VD = "fgo_tetto", "fgo_marciapiede", "fgo_buio", "fgo_tubo", "fgo_tappeto", "fgo_verde"
GR, LA, BR, VV, GL = "fgo_grezzo", "fgo_quadrante", "fgo_bronzo", "fgo_vetroverde", "fgo_bacheca"
kit.COLORS.update({
    M: (0.93, 0.79, 0.49), AR: (0.90, 0.57, 0.21), BI: (0.88, 0.86, 0.79), VE: (0.20, 0.23, 0.27), FE: (0.55, 0.57, 0.58), PO: (0.45, 0.24, 0.14),
    TE: (0.62, 0.59, 0.52), GI: (0.74, 0.69, 0.60), BU: (0.10, 0.09, 0.09), TU: (0.20, 0.13, 0.11), TA: (0.56, 0.20, 0.13), VD: (0.27, 0.40, 0.17),
    GR: (0.72, 0.62, 0.48), LA: (0.86, 0.86, 0.82), BR: (0.33, 0.30, 0.22), VV: (0.16, 0.25, 0.14), GL: (0.86, 0.72, 0.10),
})
kit.TILE.update({M: 4.0, AR: 3.0, BI: 3.0, VE: 1.0, FE: 1.0, PO: 1.5, TE: 4.0, GI: 2.4, BU: 1.0, TU: 1.0, TA: 1.0, VD: 1.0, GR: 3.0, LA: 1.0, BR: 1.0, VV: 1.0, GL: 1.0})

H = 7.85                                                   # mezza facciata
K = 0.052                                                  # quanto rientra il fianco per ogni metro
GIRO = math.atan(K)
LF = 12.5                                                  # mezza lunghezza del fianco decorato
MF = 2.73                                                  # mezza larghezza del corpo che sporge, col timpano
SP, DIETRO = 0.46, -0.85                                   # quanto sporge e fin dove va indietro sopra il tetto
ZA, RA = 3.50, 2.22                                        # imposta e raggio dell'arco grande
ZZ = 0.72                                                  # zoccolo
ZT = 6.60                                                  # terrazza
ALA = 11.52                                                # fine del tratto di masseria dipinto come la chiesa

# linea del cornicione (x, z), finestre e timpano delle due facciate
EST = dict(sx=[(-H, 7.45), (-5.27, 7.94), (-MF, 7.98)], dx=[(MF, 7.98), (5.27, 7.94), (H, 7.45)], lesene=(3.58, 5.27), finestre=(-4.45, 4.45), gronda=8.99, colmo=10.39)
SUD = dict(sx=[(-LF, 7.10), (-5.4, 7.25), (-MF, 7.95)], dx=[(MF, 8.00), (5.4, 7.37), (LF, 7.45)], lesene=(3.6, 5.4), finestre=(-9.0, -4.5, 4.5, 9.0), gronda=10.02, colmo=11.25)
FW, FZ0, FZS = 0.50, 1.84, 3.62                            # mezza finestra, davanzale, imposta


kit.FLAT_SHEETS += (VD,)


def X(s, a, b):
    return (s * a, s * b) if s > 0 else (-b, -a)


def tondo(xc, zs, r, z0, n=12):
    return [(xc - r, z0), (xc + r, z0)] + [(xc + r * math.cos(math.pi * k / n), zs + r * math.sin(math.pi * k / n)) for k in range(n + 1)]


def nel_fianco():
    """piano del fianco a sud: x = 0 sulla mezzeria del portale, +LF lo spigolo con la facciata."""
    return volto(-H + K * LF, -LF, -(math.pi / 2 + GIRO))


def quota(linea, x):
    for (xa, za), (xb, zb) in zip(linea, linea[1:]):
        if xa <= x <= xb:
            return za + (zb - za) * (x - xa) / (xb - xa)
    return linea[0][1] if x < linea[0][0] else linea[-1][1]


def archetti(linea, d):
    """cornicione: fascia, listello in cima e archetti pensili sotto, che seguono la pendenza."""
    sagoma(AR, linea, [(-0.22, d + 0.05), (-0.09, d + 0.05), (-0.08, d + 0.10), (-0.01, d + 0.12)], 0.0, -0.36)
    x0, x1 = linea[0][0], linea[-1][0]
    n = max(2, round((x1 - x0) / 0.345))
    p = (x1 - x0) / n
    r = 0.36 * p
    for k in range(n):
        a, c = x0 + k * p, x0 + (k + 0.5) * p
        zb = quota(linea, c) - 0.38                        # dove finiscono le punte fra un archetto e l'altro
        pts = [(c - r * math.cos(math.pi * i / 6), zb + 0.02 + 1.05 * r * math.sin(math.pi * i / 6)) for i in range(7)]
        pts = [(a, zb + 0.03), (a + 0.5 * (p / 2 - r), zb - 0.02)] + pts + [(a + p - 0.5 * (p / 2 - r), zb - 0.02), (a + p, zb + 0.03)]
        for (xa, za), (xb, zb2) in zip(pts, pts[1:]):
            if xb - xa > 1e-4:
                prism(AR, [(xa, za), (xb, zb2), (xb, quota(linea, xb) - 0.21), (xa, quota(linea, xa) - 0.21)], d - 0.02, d + 0.035)


def finestra(c, piombi=True):
    foro = tondo(c, FZS, FW, FZ0)
    anello(AR, allarga(foro, -0.015), allarga(foro, 0.03), [(0.0, -0.24), (0.0, 0.008), (1.0, 0.008), (1.0, -0.24)])
    box(VE, c - FW - 0.02, c + FW + 0.02, FZ0 - 0.02, FZS + FW + 0.02, -0.26, -0.20)
    box(BI, c - FW - 0.06, c + FW + 0.06, FZ0 - 0.06, FZ0 + 0.01, -0.22, 0.05)
    if not piombi:                                         # le due verso gli spigoli hanno un vetro verde liscio
        box(VV, c - FW - 0.02, c + FW + 0.02, FZ0 - 0.02, FZS + FW + 0.02, -0.21, -0.19)
        return
    # piombi della vetrata
    rng = random.Random(int(c * 100) + 55)
    zc = FZS + 0.05
    for k in range(9):
        t = 2 * math.pi * k / 9 + 0.2
        tube(FE, (c, zc, -0.197), (c + 0.30 * math.cos(t), zc + 0.30 * math.sin(t), -0.197), 0.006, seg=3)
    x = [-0.30, -0.02, 0.27]
    z = 2.0
    while z < FZS - 0.45:
        h = rng.uniform(0.16, 0.30)
        y = [q + rng.uniform(-0.09, 0.09) for q in x]
        for a, b in zip(x, y):
            tube(FE, (c + a, z, -0.197), (c + b, z + h, -0.197), 0.006, seg=3)
        for a, b in zip([-FW] + y, y + [FW]):
            tube(FE, (c + a, z + h + rng.uniform(-0.05, 0.05), -0.197), (c + b, z + h + rng.uniform(-0.05, 0.05), -0.197), 0.006, seg=3)
        x, z = y, z + h


def ferro_di_cavallo(r1, r0, d, n=18):
    """fascia che sale lungo gli stipiti e gira sull'arco del portale."""
    zs = 3.47
    f = [(r1 * math.cos(math.pi * k / n), zs + r1 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    g = [(r0 * math.cos(math.pi * k / n), zs + r0 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    v = []
    for (xa, za), (xb, zb) in zip([(r1, -0.02)] + f + [(-r1, -0.02)], [(r0, -0.02)] + g + [(-r0, -0.02)]):
        v += [kit.P(xa, za, -0.1), kit.P(xa, za, d), kit.P(xb, zb, d), kit.P(xb, zb, -0.1)]
    m = len(v) // 4
    kit.add(AR, v, [[4 * i + k, 4 * i + 4 + k, 4 * i + 4 + (k + 1) % 4, 4 * i + (k + 1) % 4] for i in range(m - 1) for k in range(4)] + [[0, 1, 2, 3], [4 * m - 1, 4 * m - 2, 4 * m - 3, 4 * m - 4]])


def battenti(w, z0, z1, d, righe):
    """porta di legno a due ante, due colonne di formelle per anta."""
    box(PO, -w, w, z0, z1, d - 0.06, d)
    box(BU, -0.008, 0.008, z0, z1, d, d + 0.004)
    for s in (-1, 1):
        for q in range(2):
            a = 0.05 + q * (w - 0.05) / 2
            for k in range(righe):
                za = z0 + 0.06 + (z1 - z0 - 0.08) * k / righe
                zb = z0 + 0.06 + (z1 - z0 - 0.08) * (k + 1) / righe - 0.07
                box(PO, *X(s, a, a + (w - 0.05) / 2 - 0.06), za, zb, d, d + 0.022)
                box(PO, *X(s, a + 0.04, a + (w - 0.05) / 2 - 0.10), za + 0.04, zb - 0.04, d + 0.022, d + 0.036)
    ball(FE, 0.08, (z0 + z1) * 0.45, d + 0.05, 0.03, seg=6)


def portale():
    ferro_di_cavallo(1.57, 1.20, 0.13)
    ferro_di_cavallo(1.20, 1.01, 0.085)
    ferro_di_cavallo(1.01, 0.82, 0.04)
    box(AR, -0.84, 0.84, 2.89, 3.17, -0.20, 0.035)
    for s in (-1, 1):
        box(AR, *X(s, 0.79, 0.84), -0.02, 2.90, -0.26, 0.035)
    battenti(0.79, 0.03, 2.89, -0.19, 8)
    box(GI, -0.80, 0.80, -0.05, 0.03, -0.25, 0.06)
    box(FE, -0.15, 0.13, 4.18, 4.22, 0.02, 0.16)          # il faretto sopra la lunetta
    box(BI, -0.17, 0.15, 4.13, 4.19, 0.10, 0.24)
    # colonne tozze col capitello a tramoggia e il dado
    for s in (-1, 1):
        x = s * 2.54
        box(AR, x - 0.40, x + 0.40, -TERRA, ZZ, -0.05, 0.50)
        lathe(AR, x, 0.22, ZZ, [(0.0, 0.225), (2.88 - ZZ, 0.215)], seg=16)
        v = []
        for z, w, d1 in ((2.86, 0.285, 0.46), (3.46, 0.385, 0.54), (3.52, 0.40, 0.56)):
            v += [kit.P(x - w, z, -0.05), kit.P(x + w, z, -0.05), kit.P(x + w, z, d1), kit.P(x - w, z, d1)]
        kit.add(AR, v, [[3, 2, 1, 0], [8, 9, 10, 11]] + [[4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i] for j in range(2) for i in range(4)])


def timpano(F, fori=()):
    """il corpo alto che sporge sull'arco grande, col tettuccio a capanna."""
    n = 18
    giro = [(RA * math.cos(math.pi * k / n), ZA + RA * math.sin(math.pi * k / n)) for k in range(n + 1)]
    zg, zc = F["gronda"], F["colmo"]
    davanti = [(-MF, ZA)] + giro[::-1] + [(MF, ZA), (MF, zg), (0.0, zc), (-MF, zg)]
    zg, zc = zg - 0.03, zc - 0.03
    davanti = davanti[:-3] + [(MF, zg), (0.0, zc), (-MF, zg)]
    solido(M, davanti, [(f, None) for f in fori], -0.05, SP)
    solido(M, [(-MF, ZT - 0.4), (MF, ZT - 0.4), (MF, zg), (0.0, zc), (-MF, zg)], [(f, None) for f in fori], DIETRO, -0.05)
    for f in fori:                                         # l'interno dei due vani e' arancione
        anello(AR, allarga(f, -0.015), allarga(f, 0.03), [(0.0, DIETRO - 0.006), (0.0, SP + 0.006), (1.0, SP + 0.006), (1.0, DIETRO - 0.006)])
    for s in (-1, 1):
        box(AR, *X(s, MF - 0.02, MF + 0.015), ZA, zg - 0.02, DIETRO, SP + 0.012)
        box(AR, *X(s, MF - 0.11, MF), ZA, zg - 0.10, SP - 0.02, SP + 0.02)
    arco(AR, 0.0, ZA, RA + 0.13, RA + 0.13, 0.145, SP - 0.05, SP + 0.045, 20)
    arco(AR, 0.0, ZA, RA + 0.01, RA + 0.01, 0.025, -0.01, SP, 20)
    archetti([(-MF, zg), (0.0, zc), (MF, zg)], SP)
    for s in (-1, 1):                                      # falde del tettuccio
        a, b = (s * (MF + 0.06), zg - 0.07), (0.0, zc - 0.03)
        prism(AR, [a, b, (b[0], b[1] + 0.05), (a[0], a[1] + 0.05)][::s], DIETRO - 0.04, SP + 0.10)


def facciata(F, x0, x1):
    """muro coi vani, zoccolo, lesene sottili, cornicione e finestre."""
    linea = [F["sx"][0], F["sx"][1], F["sx"][2], F["dx"][0], F["dx"][1], F["dx"][2]]
    fori = [(tondo(c, FZS, FW, FZ0), None) for c in F["finestre"]] + [([(-0.80, 0.02), (0.80, 0.02), (0.80, 2.88), (-0.80, 2.88)], None)]
    solido(M, [(x0, -TERRA - 0.3), (x1, -TERRA - 0.3)] + linea[::-1], fori, -0.35, 0.0)
    for s in (-1, 1):
        fine = x1 if s > 0 else -x0
        box(AR, *X(s, 1.55, 2.2), -TERRA - 0.3, ZZ, -0.05, 0.05)
        box(AR, *X(s, 2.9, fine + 0.05), -TERRA - 0.3, ZZ, -0.05, 0.05)
        for x in F["lesene"]:
            box(AR, s * x - 0.055, s * x + 0.055, ZZ, quota(linea, s * x) - 0.1, -0.05, 0.035)
        box(AR, *X(s, fine - 0.10, fine + 0.035), ZZ, quota(linea, s * fine) - 0.05, -0.1, 0.035)
        archetti(F["sx"] if s < 0 else F["dx"], 0.0)
    for c in F["finestre"]:
        finestra(c, abs(c) < 6)


def discendente(x, z1, z0=0.30):
    """tubo della pioggia, scuro, che esce dal muro."""
    tube(TU, (x, z0, 0.12), (x, z1, 0.12), 0.055, seg=8)
    tube(TU, (x, z1, 0.12), (x, z1 + 0.09, 0.0), 0.055, seg=8)
    for z in (0.5 * (z0 + z1) + 0.5, z1 - 0.12):
        tube(TU, (x, z, 0.12), (x, z + 0.10, 0.12), 0.07, seg=8)
    tube(TU, (x, z0, 0.12), (x, z0 - 0.10, 0.20), 0.055, seg=8)


def bacheca(x0, x1, z0, z1):
    box(GL, x0, x1, z0, z1, 0.0, 0.06)
    box(GR, x0 + 0.06, x1 - 0.06, z0 + 0.06, z1 - 0.06, 0.06, 0.065)
    for a, b, w, h in ((0.14, 0.30, 0.20, 0.17), (0.52, 0.36, 0.12, 0.16)):
        box(LA, x0 + a, x0 + a + w, z0 + b, z0 + b + h, 0.065, 0.070)


def lampione(x, z, lato=-1, fuori=0.5):
    """braccio murato col lampione, che guarda in giu'."""
    y = x + lato * 0.06
    tube(FE, (x, z - 0.95, 0.04), (x, z - 0.35, 0.09), 0.025, seg=6)
    tube(FE, (x, z - 0.35, 0.09), (y, z, fuori), 0.025, seg=6)
    box(FE, y - 0.10, y + 0.10, z - 0.03, z + 0.06, fuori - 0.08, fuori + 0.48)
    box(LA, y - 0.07, y + 0.07, z - 0.045, z - 0.03, fuori, fuori + 0.43)


def fioriera(x, d, semi):
    """vasca gialla con le erbe."""
    v = []
    for z, w, l in ((0.0, 0.60, 0.15), (0.40, 0.68, 0.20)):
        v += [kit.P(x + a * w, z, d + b * l) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    kit.add(AR, v, [[3, 2, 1, 0], [4, 5, 6, 7]] + [[i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i] for i in range(4)])
    rng = random.Random(semi)
    for k in range(26):
        a, b = x + rng.uniform(-0.58, 0.58), d + rng.uniform(-0.13, 0.13)
        ciuffo(a, b, 0.38, rng.uniform(0.12, 0.24), rng.uniform(0, 6.28), 0.05)


def ciuffo(x, d, z, h, t, w):
    """una foglia a punta, piegata: si vede da tutte e due le parti."""
    c, s = math.cos(t), math.sin(t)
    a, b, e = kit.P(x - s * w, z, d + c * w), kit.P(x + s * w, z, d - c * w), kit.P(x + c * h * 0.7, z + h, d + s * h * 0.7)
    kit.add(VD, [a, b, e, a, b, e], [[0, 1, 2], [5, 4, 3]])


def cicas(x, d):
    """la palmetta nel vaso giallo, allo spigolo."""
    lathe(AR, x, d, 0.0, [(0.0, 0.30), (0.04, 0.34), (0.22, 0.36), (0.24, 0.33), (0.30, 0.33), (0.32, 0.36), (0.45, 0.33), (0.45, 0.28), (0.40, 0.0)], seg=12)
    lathe(TU, x, d, 0.40, [(0.0, 0.10), (0.25, 0.09), (0.30, 0.0)], seg=7)
    for k in range(18):
        t = 2.39996 * k
        l = 0.75 + 0.1 * (k % 3)
        su = 0.55 - 0.028 * k
        pts = [(l * q, 0.66 + su * q * 1.3 - 0.75 * q * q * (0.6 + 0.02 * k)) for q in (0.0, 0.35, 0.7, 1.0)]
        c, s = math.cos(t), math.sin(t)
        for (r0, z0), (r1, z1), w0, w1 in zip(pts, pts[1:], (0.05, 0.13, 0.10), (0.13, 0.10, 0.01)):
            v = [kit.P(x + c * r0 - s * w0, z0, d + s * r0 + c * w0), kit.P(x + c * r0 + s * w0, z0, d + s * r0 - c * w0),
                 kit.P(x + c * r1 + s * w1, z1, d + s * r1 - c * w1), kit.P(x + c * r1 - s * w1, z1, d + s * r1 + c * w1)]
            kit.add(VD, v + v, [[0, 1, 2, 3], [7, 6, 5, 4]])


def croce(z):
    """croce di lamiera sul colmo della facciata."""
    box(LA, -0.10, 0.10, z - 0.15, 12.38, 0.0, 0.16)
    box(LA, -0.62, 0.62, 11.72, 11.92, 0.0, 0.16)
    box(FE, -0.075, 0.075, z + 0.05, 12.35, 0.16, 0.165)


def est():
    """facciata sulla via, e il tratto di masseria dipinto uguale."""
    facciata(EST, -H, H)
    timpano(EST)
    portale()
    croce(EST["colmo"])
    discendente(-6.10, 4.60)
    discendente(3.05, 4.60)
    bacheca(3.98, 4.82, 1.06, 1.74)
    lampione(7.62, 6.55)
    box(FE, -5.02, -4.88, 4.02, 4.20, 0.03, 0.22)        # la tromba dell'altoparlante
    # la porticina della masseria, sotto la mezzaluna di lamiera
    a, b = H + 0.02, ALA
    porta = [(8.37, 0.20), (9.46, 0.20), (9.46, 2.96), (8.37, 2.96)]
    solido(M, [(a, -TERRA - 0.3), (b, -TERRA - 0.3), (b, 5.48), (a, 6.36)], [(porta, None)], -0.30, 0.0)
    for x0, x1 in ((a, 8.37), (9.46, b)):
        box(AR, x0, x1, -TERRA - 0.3, ZZ, -0.1, 0.045)
    box(AR, 8.3, 9.5, -TERRA - 0.3, 0.20, -0.25, 0.045)
    prism(AR, [(a, 6.25), (b + 0.04, 5.37), (b + 0.04, 5.51), (a, 6.39)], -0.30, 0.05)
    box(AR, b - 0.10, b + 0.035, ZZ, 5.40, -0.30, 0.035)
    prima = volto(8.915, 0.0, 0.0)
    battenti(0.545, 0.20, 2.96, -0.12, 5)
    box(TU, -0.72, 0.84, 2.96, 3.16, 0.0, 0.26)
    half_disc(TU, 0.05, 3.20, 0.93, 0.0, 0.10, seg=18)
    for k in range(1, 8):
        t = math.pi * k / 8
        nastro(BU, [(0.05, 3.22), (0.05 + 0.90 * math.cos(t), 3.20 + 0.90 * math.sin(t))], 0.012, 0.08, 0.106)
    box(AR, -0.45, 0.45, -TERRA, 0.10, 0.0, 0.30)
    kit.frame[:] = prima
    fioriera(-5.0, 1.25, 1)
    fioriera(3.45, 1.25, 2)


def sud():
    """il fianco: stessa composizione, col timpano piu' alto e la bifora."""
    prima = nel_fianco()
    facciata(SUD, -LF, LF)
    bif = [tondo(c, 9.36, 0.43, 8.0) for c in (-0.56, 0.56)]
    timpano(SUD, bif)
    portale()
    bacheca(-4.95, -4.10, 1.10, 1.78)
    tube(AR, (MF + 0.03, 7.9, -0.12), (MF + 0.03, 9.9, -0.12), 0.03, seg=6)
    lampione(LF - 0.35, 5.55, -1, 0.65)
    # oltre la parte decorata il muro continua liscio fino alla casa accanto
    box(M, -16.2, -LF - 0.02, -TERRA - 0.3, 6.75, -0.35, 0.0)
    box(AR, -16.2, -LF - 0.02, -TERRA - 0.3, ZZ, -0.05, 0.05)
    box(AR, -16.2, -LF - 0.02, 6.63, 6.80, -0.36, 0.06)
    discendente(-6.75, 4.6)
    # cestino e pianta davanti al portale
    x = 6.85
    tube(TU, (x + 0.24, 0.0, 0.45), (x + 0.24, 1.0, 0.45), 0.025, seg=6)
    lathe(TU, x, 0.45, 0.30, [(0.0, 0.0), (0.0, 0.17), (0.50, 0.20), (0.50, 0.16), (0.45, 0.0)], seg=10)
    box(TU, x - 0.22, x + 0.26, 0.97, 1.02, 0.25, 0.65)
    siepe(1.0, 1.10)
    kit.frame[:] = prima


def siepe(x, d):
    """l'alberello nella cassetta davanti al portale sud."""
    box(AR, x - 0.5, x + 0.5, 0.0, 0.40, d - 0.22, d + 0.22)
    rng = random.Random(1990)
    for q in range(5):
        a, b = x + rng.uniform(-0.45, 0.45), d + rng.uniform(-0.25, 0.25)
        h = rng.uniform(1.0, 1.45)
        tube(TU, (x + (a - x) * 0.3, 0.35, d + (b - d) * 0.3), (a, h, b), 0.018, seg=4)
        for k in range(44):
            z = h + rng.uniform(-0.35, 0.28)
            ciuffo(a + rng.uniform(-0.22, 0.22), b + rng.uniform(-0.2, 0.2), z, rng.uniform(0.14, 0.24), rng.uniform(0, 6.28), 0.055)


def nel_campanile():
    return volto(0.95, -19.75, -GIRO)


def campanile():
    prima = nel_campanile()
    w = 1.75
    centro = volto(0.0, -w, 0.0)
    box(BI, -w, w, ZT - 0.5, 11.55, -w, w)
    for k in range(4):                                     # quattro lati uguali: due vani, specchio incassato, orologio
        q = volto(0.0, 0.0, k * math.pi / 2)
        vani = [tondo(s * 0.73, 12.58, 0.33, 11.73, 8) for s in (-1, 1)]
        solido(BI, [(-w + 0.3, 11.5), (w - 0.3, 11.5), (w - 0.3, 14.3), (-w + 0.3, 14.3)], [(f, None) for f in vani], w - 0.35, w - 0.07)
        for s in (-1, 1):
            box(BI, *X(s, 1.16, w), 11.5, 14.3, w - 0.36, w)
        for f in vani:
            c = (f[0][0] + f[1][0]) / 2
            box(BI, c - 0.40, c + 0.40, 11.63, 11.73, w - 0.3, w - 0.02)
        disc(BU, 0.0, 13.60, 0.47, w - 0.08, w - 0.02, seg=24)
        disc(LA, 0.0, 13.60, 0.41, w - 0.03, w - 0.005, seg=24)
        for j in range(12):
            t = math.pi * j / 6
            tube(BU, (0.31 * math.cos(t), 13.60 + 0.31 * math.sin(t), w - 0.004), (0.37 * math.cos(t), 13.60 + 0.37 * math.sin(t), w - 0.004), 0.013, seg=4)
        for t, l in ((2.75, 0.24), (-0.55, 0.33)):
            tube(BU, (0.0, 13.60, w), (l * math.cos(t), 13.60 + l * math.sin(t), w), 0.014, seg=4)
        kit.frame[:] = q
    g = [(0.0, -w), (-w, -w), (-w, w), (w, w), (w, -w), (0.0, -w)]
    corsa(BI, g, [(0.0, 14.22), (0.05, 14.24), (0.07, 14.34), (0.20, 14.38), (0.21, 14.50), (0.0, 14.52)], -0.3)
    v, giri = [], ((1.97, 14.47), (1.96, 14.52), (1.10, 14.82), (0.55, 14.94), (0.12, 14.98))          # tettuccio bombato a quattro spicchi
    for r, z in giri:
        v += [kit.P(a * r, z, b * r) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    n = len(giri)
    kit.add(BI, v, [[3, 2, 1, 0], [4 * n - 4, 4 * n - 3, 4 * n - 2, 4 * n - 1]] + [[4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i] for j in range(n - 1) for i in range(4)])
    box(TE, -1.4, 1.4, 11.54, 11.60, -1.4, 1.4)
    for s in (-1, 1):                                      # le due campane
        x, r = s * 0.73, 0.29
        lathe(BR, x, 1.10, 12.02, [(0.0, r), (0.10 * r, 0.95 * r), (0.5 * r, 0.66 * r), (1.0 * r, 0.52 * r), (1.25 * r, 0.20 * r)], seg=12)
        tube(BR, (x - 0.45, 12.43, 1.10), (x + 0.45, 12.43, 1.10), 0.035, seg=6)
    # croce vuota, di solo contorno
    c = [(-0.09, 14.95), (-0.09, 16.13), (-0.46, 16.13), (-0.46, 16.31), (-0.09, 16.31), (-0.09, 16.68), (0.09, 16.68), (0.09, 16.31), (0.46, 16.31), (0.46, 16.13), (0.09, 16.13), (0.09, 14.95)]
    for (xa, za), (xb, zb) in zip(c, c[1:]):
        tube(TU, (xa, za, 0.0), (xb, zb, 0.0), 0.022, seg=5)
    kit.frame[:] = centro
    kit.frame[:] = prima


def pianta(o=0.0):
    """contorno del corpo (x, d) dietro le facciate."""
    return [(-H + 0.34 + K * 0.3 + o, -0.3 - o), (6.4 - o, -0.3 - o), (6.4 + K * 23.8 - o, -23.8 + o), (4.3 + K * 23.8 - o, -23.8 + o), (4.3 + K * 28.7 - o, -28.7 + o), (-H + 0.34 + K * 28.7 + o, -28.7 + o)]


def corpo():
    """la navata bassa col tetto a terrazza e i volumetti che si vedono dall'alto."""
    lastra(M, pianta(0.02), -TERRA - 0.3, ZT - 0.03)
    lastra(TE, pianta(0.05), ZT - 0.05, ZT)
    pl = pianta()
    for a, b in ((1, 2), (2, 3), (3, 4), (4, 5)):          # parapetto sugli altri lati
        corsa(M, [pl[a], pl[b]], [(0.0, ZT - 0.4), (0.0, ZT + 0.35)], -0.3)
    for x0, x1, u0, u1, z in ((4.0, 6.2, 5.0, 9.7, 7.45), (3.6, 6.6, 22.0, 25.0, 8.1)):
        box(M, x0 + K * u0, x1 + K * u0, ZT - 0.1, z, -u1, -u0)
        box(TE, x0 + K * u0 - 0.06, x1 + K * u0 + 0.06, z, z + 0.08, -u1 - 0.06, -u0 + 0.06)
    prima = nel_fianco()
    box(AR, LF - 23.5, LF - 22.1, ZT - 0.1, 7.9, -3.3, -1.0)
    box(TE, LF - 23.55, LF - 22.05, 7.9, 7.96, -3.35, -0.95)
    kit.frame[:] = prima


def marciapiede(sol):
    """la fascia di chianche attorno allo spigolo, e i due tappeti rossi davanti alle porte."""
    sol(True)
    a = [(ALA + 0.6, 0.0), (ALA + 0.6, 1.55), (-H - 1.0, 1.55), (-H - 1.45, 1.35), (-H - 1.65, 0.8)]
    fianco = [(-H - 1.65 + K * u, -u) for u in (0.0, 25.2)] + [(-H + 0.1 + K * 25.2, -25.2), (-H + 0.1, 0.0)]
    lastra(GI, (a + fianco)[::-1], -TERRA - 0.3, 0.0)
    b = [(-H - 1.0 + K * u, -u) for u in (25.2, 28.6)]
    lastra(GI, (b + [(-H + 0.1 + K * 28.6, -28.6), (-H + 0.1 + K * 25.2, -25.2)])[::-1], -TERRA - 0.3, 0.0)
    sol(False)
    box(TA, -1.0, 1.0, 0.0, 0.012, 0.14, 1.50)
    prima = nel_fianco()
    box(TA, -1.0, 1.0, 0.0, 0.012, 0.14, 0.80)
    kit.frame[:] = prima
    cicas(-H - 0.95, 0.55)


def urti():
    """collisioni: solo le masse, semplici, che non si vedono."""
    visibile, C = kit.add, scultura._COLL

    def solo_urti(mat, v, f):
        o = len(C["v"])
        C["v"].extend((x, y, z + TERRA) for x, y, z in v)
        C["f"].extend([i + o for i in q] for q in f)

    kit.add = solo_urti
    b = -TERRA - 0.3
    pl = pianta()
    lastra(M, [(-H, 0.0), (6.4, 0.0)] + pl[2:5] + [(-H + K * 28.7, -28.7)], b, ZT)
    box(M, 6.3, ALA, b, 6.3, -0.35, 0.0)

    def fronte(F, x0, x1):
        for s, li in ((-1, F["sx"]), (1, F["dx"])):
            box(M, li[0][0], li[-1][0], ZT - 0.1, min(z for _, z in li), -0.35, 0.0)
            box(M, *X(s, 2.14, 2.94), b, ZA, 0.0, 0.50)
        prism(M, [(-MF, ZA + 1.3), (MF, ZA + 1.3), (MF, F["gronda"]), (0.0, F["colmo"]), (-MF, F["gronda"])], DIETRO, SP)

    fronte(EST, -H, H)
    prima = nel_fianco()
    fronte(SUD, -LF, LF)
    box(M, 0.5, 1.5, b, 0.9, 0.88, 1.32)
    kit.frame[:] = prima
    for x in (-5.0, 3.45):
        box(M, x - 0.66, x + 0.66, b, 0.42, 1.06, 1.44)
    box(M, -H - 1.25, -H - 0.65, b, 0.8, 0.25, 0.85)
    prima = nel_campanile()
    box(M, -1.75, 1.75, ZT - 0.2, 14.9, -3.5, 0.0)
    kit.frame[:] = prima
    kit.add = visibile


def vetrata_immagine(n=128):
    """vetri piccoli a spigoli, grigi e azzurri, coi piombi scuri."""
    rng = np.random.default_rng(1990)
    p = rng.uniform(0, n, (60, 2))
    y, x = np.mgrid[0:n, 0:n]
    dist = np.stack([np.hypot((x - a + n / 2) % n - n / 2, (y - b + n / 2) % n - n / 2) for a, b in p])
    due = np.sort(dist, 0)[:2]
    toni = np.array([(0.15, 0.16, 0.19), (0.20, 0.22, 0.26), (0.13, 0.16, 0.23), (0.30, 0.31, 0.30), (0.28, 0.20, 0.16), (0.17, 0.25, 0.22)])
    t = toni[rng.integers(0, len(toni), 60)][dist.argmin(0)]
    t[(due[1] - due[0]) < 1.6] = (0.40, 0.41, 0.42)
    if VE in bpy.data.images:
        bpy.data.images.remove(bpy.data.images[VE])
    img = bpy.data.images.new(VE, n, n)
    img.pixels[:] = np.concatenate([t, np.ones((n, n, 1))], axis=2).astype(np.float32).ravel()
    img.filepath_raw = os.path.join(kit.HERE, "textures", "frigole_gor_vetrata.png")
    img.file_format = "PNG"
    img.save()
    return img


def main():
    kit.start()
    kit.set_frame((-1.0, FILO), (1.0, FILO))
    sol = scultura.collisioni_inizio()
    diretto = kit.add
    kit.add = lambda mat, v, f: diretto(mat, [(x, y, z + TERRA) for x, y, z in v], f)
    sol(False)
    urti()
    marciapiede(sol)
    corpo()
    est()
    sud()
    campanile()
    kit.add = diretto

    ob = kit.build(ID)
    if "bozza" not in sys.argv:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob))
    scultura.collisioni_fine(ID + "_collisioni")
    ob["lod1_min"] = 0.15
    ob["lod1_fermi"] = ",".join((M, AR, BI, TE, GI, VE, VV, PO, BU, LA, BR, TU))
    img = scultura.pietre_texture("frigole_gor_", 1955, {
        M: ("rumore", 256, 0.012, 0.0), AR: ("rumore", 128, 0.018, 0.0), BI: ("rumore", 128, 0.03, 0.002), TE: ("rumore", 128, 0.05, 0.004), GI: ("conci", 128, 4, 2, 0.06, 0.86, 0.10),
        PO: ("rumore", 128, 0.07, 0.0), FE: ("rumore", 64, 0.05, 0.0), BU: ("rumore", 64, 0.05, 0.0), TU: ("rumore", 64, 0.07, 0.0), TA: ("rumore", 64, 0.08, 0.0),
        VD: ("rumore", 64, 0.22, 0.0), GR: ("rumore", 64, 0.08, 0.0), LA: ("rumore", 64, 0.03, 0.0), BR: ("rumore", 64, 0.10, 0.0), VV: ("rumore", 64, 0.20, 0.0), GL: ("rumore", 64, 0.03, 0.0)})
    img[VE] = vetrata_immagine()
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
