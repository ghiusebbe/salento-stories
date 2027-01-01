"""
Chiesa di Mater Domini a Squinzano: cappella del primo Cinquecento, rifatta nel 1778, allungata con braccia e abside negli anni Trenta.

  blender -b Modelli/squinzano_mater_domini.blend --python Modelli/squinzano_mater_domini.py [-- bozza]

x a destra dell'asse della porta, d verso la piazza (d = 0 il muro di facciata), z = 0 il piano del sagrato, TERRA metri sopra la via.
Misure: Tools/sorgenti/squinzano_mater_domini (due foto risolte insieme, sagoma di OpenStreetMap, ortofoto 2016, 2019 e 2023).
La facciata non è simmetrica rispetto alla porta: il suo asse è AX.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import lecce_santirene as lsi  # noqa: E402
import scultura  # noqa: E402
from kit import ball, box, disc, lathe, prism, tube, wedge  # noqa: E402
from scultura import anello, arco, chiocciola, corsa, curva, lastra, nastro, posa, scosta, solido, volto  # noqa: E402

kit.P = lsi._P                                             # Santa Irene, importata per i suoi attrezzi, alza tutto del suo pavimento: qui no
ID = "squinzano_mater_domini"
TERRA = 0.28
FILO = -1.5                                                # y del filo di facciata: il punto del luogo cade 1,5 m dentro la chiesa
IN, OC, TU, SC, GR, PL, FR = "smd_intonaco", "smd_ocra", "smd_conci", "smd_cornici", "smd_fastigio", "smd_portale", "smd_fregio"
BI, MA, CR, PO, MR, GI, TE = "smd_scrostato", "smd_macchie", "smd_stucco", "smd_porta", "smd_marmo", "smd_basole", "smd_tetto"
FE, CF, BZ, BU, CB, TS = "smd_pluviali", "smd_croce", "smd_bronzo", "smd_buio", "smd_contatore", "smd_conci_scuri"
RI, CI = "smd_rilievi", "smd_cigli"
VETRI = ["smd_vetro_blu", "smd_vetro_celeste", "smd_vetro_grigio", "smd_vetro_verde", "smd_vetro_notte"]
kit.COLORS.update({
    IN: (0.83, 0.765, 0.575), OC: (0.81, 0.545, 0.12), TU: (0.72, 0.62, 0.43), SC: (0.49, 0.445, 0.365), GR: (0.645, 0.585, 0.46), PL: (0.79, 0.725, 0.60),
    RI: (0.73, 0.635, 0.46), CI: (0.68, 0.645, 0.57),
    FR: (0.70, 0.59, 0.40), BI: (0.82, 0.785, 0.69), MA: (0.83, 0.675, 0.37), CR: (0.90, 0.87, 0.78), PO: (0.19, 0.10, 0.075), MR: (0.78, 0.76, 0.72),
    GI: (0.60, 0.565, 0.49), TE: (0.72, 0.68, 0.59), FE: (0.21, 0.145, 0.12), CF: (0.15, 0.17, 0.38), BZ: (0.17, 0.155, 0.14), BU: (0.08, 0.075, 0.08),
    CB: (0.30, 0.55, 0.80), TS: (0.46, 0.41, 0.31),
    VETRI[0]: (0.13, 0.27, 0.42), VETRI[1]: (0.33, 0.50, 0.62), VETRI[2]: (0.50, 0.57, 0.58), VETRI[3]: (0.30, 0.42, 0.24), VETRI[4]: (0.08, 0.15, 0.27),
})
kit.TILE.update({RI: 1.5, CI: 2.0, IN: 3.0, OC: 3.0, TU: 3.2, SC: 2.0, GR: 2.0, PL: 1.5, FR: 1.5, BI: 2.0, MA: 2.0, CR: 2.0, PO: 1.5, MR: 1.0, GI: 2.4, TE: 3.0, FE: 1.0, CF: 1.0,
                 BZ: 1.0, BU: 1.0, CB: 1.0, TS: 2.0, **{v: 1.0 for v in VETRI}})

XS, XD = -4.94, 4.64                                       # spigoli della chiesa
AX = -0.14                                                 # asse del coronamento
LS, LD = -3.98, 3.65                                       # bordi interni delle lesene d'angolo
ZC = 8.93                                                  # cima del cornicione
DB0, DB1 = -17.6, -22.6                                    # braccia della crociera
SX, SD, SZ = -9.42, -0.15, 6.56                            # sacrestia: spigolo, filo, cima
BASE = -TERRA - 0.3


def X(s, a, b):
    return (s * a, s * b) if s > 0 else (-b, -a)


def quadro(x0, x1, z0, z1):
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


def tondo(xc, zs, r, z0, n=12):
    return [(xc - r, z0), (xc + r, z0)] + [(xc + r * math.cos(math.pi * k / n), zs + r * math.sin(math.pi * k / n)) for k in range(n + 1)]


def fianco(destra, x):
    """piano di lavoro di un fianco: x locale = metri dietro la facciata (a destra) o il contrario (a sinistra)."""
    return volto(x, 0.0, math.pi / 2 if destra else -math.pi / 2)


def intera(mezza):
    """linea intera (x vero) da mezza linea [(h dall'asse, z)] dal centro verso fuori."""
    return [(AX - h, z) for h, z in mezza[::-1]] + [(AX + h, z) for h, z in mezza if h > 1e-6]


def fascia(mat, mezza, h0, h1, e, d0=-0.42):
    """modanatura che segue una linea mossa; ai capi e dietro sporge quanto davanti (e)."""
    ln = intera(mezza)
    ln[0], ln[-1] = (ln[0][0] - e, ln[0][1]), (ln[-1][0] + e, ln[-1][1])
    n, v = len(ln), []
    for x, z in ln:
        v += [kit.P(x, z + h0, d0 - e), kit.P(x, z + h0, e), kit.P(x, z + h1, e), kit.P(x, z + h1, d0 - e)]
    kit.add(mat, v, [[4 * i + k, 4 * i + 4 + k, 4 * i + 4 + (k + 1) % 4, 4 * i + (k + 1) % 4] for i in range(n - 1) for k in range(4)] + [[0, 1, 2, 3], [4 * n - 1, 4 * n - 2, 4 * n - 3, 4 * n - 4]])


# ---- facciata ------------------------------------------------------------------------------------------------------------
PERA = [(0.0, 8.05), (0.17, 8.03), (0.31, 7.95), (0.41, 7.82), (0.45, 7.74), (0.60, 7.70), (0.575, 7.40), (0.60, 7.10), (0.67, 6.82), (0.80, 6.57), (0.90, 6.34), (0.925, 6.12),
        (0.875, 5.92), (0.76, 5.78), (0.60, 5.72)]
WX = -0.085                                                # asse della finestra


def pera(k=1.0, giu=0.0):
    """la finestra a lobi; k la stringe attorno al suo centro."""
    c = 6.75
    m = [(h * k, c + (z - c) * (1 - (1 - k) * 0.55) + giu) for h, z in PERA]
    return [(WX + h, z) for h, z in m] + [(WX - h, z) for h, z in m[:0:-1]]


def massa():
    fori = [(quadro(CP - 0.95, CP + 0.95, 0.02, 3.72), None), (pera(), None)]
    solido(IN, quadro(XS + 0.03, XD - 0.03, BASE, 8.72), fori, -0.60, 0.0)
    for a, b in ((XS - 0.012, LS), (LD, XD + 0.012)):       # lesene d'angolo appena rilevate
        box(IN, a, b, 1.09, 8.70, -0.03, 0.05)
        box(OC, a - 0.006, b + 0.006, BASE, 1.10, -0.03, 0.062)
    for a, b in ((LS, -1.30), (1.22, LD)):
        box(OC, a, b, BASE, 1.10, -0.05, 0.014)
    for a, b in ((-1.31, -0.96), (0.92, 1.23)):             # lo zoccolo entra sotto gli stipiti
        box(OC, a, b, BASE, 0.69, -0.05, 0.013)
    # vetrata: tessere irregolari di vetro coi piombi scuri in mezzo
    from mathutils import Vector
    from mathutils.geometry import delaunay_2d_cdt
    bordo = pera(0.90)
    anello(IN, pera(0.895), pera(1.002), [(1.0, -0.01), (0.0, -0.46), (0.0, -0.58), (1.0, -0.58)])
    prism(BU, pera(0.90), -0.60, -0.54)
    rng = random.Random(1937)
    dentro = []
    while len(dentro) < 46:
        p = (rng.uniform(-1.05, 0.9), rng.uniform(5.75, 8.0))
        if scultura._dentro(p, pera(0.82)) and all(math.dist(p, q) > 0.13 for q in dentro):
            dentro.append(p)
    n = len(bordo)
    v, _, f, _, _, _ = delaunay_2d_cdt([Vector(p) for p in bordo + dentro], [(i, (i + 1) % n) for i in range(n)], [], 1, 1e-5)
    for t in f:
        c = (sum(v[i][0] for i in t) / 3, sum(v[i][1] for i in t) / 3)
        q = [(c[0] + (v[i][0] - c[0]) * 0.91, c[1] + (v[i][1] - c[1]) * 0.91) for i in t]
        u = math.sin(3.1 * c[0] + 2.3 * c[1]) + math.cos(4.7 * c[1] - 2.9 * c[0]) + rng.uniform(-1.1, 1.1)
        m = VETRI[3] if c[1] < 6.15 and c[0] < -0.35 and rng.random() < 0.7 else VETRI[4 if u < -1.1 else 0 if u < 0.5 else 1 if u < 1.4 else 2]
        prism(m, q, -0.545, -0.525)


def cornicione():
    pl = [(XS, -0.55), (XS, 0.05), (LS, 0.05), (LS, 0.0), (LD, 0.0), (LD, 0.05), (XD, 0.05), (XD, -0.55)]
    for m, a, b, e in ((GR, 8.66, 8.71, 0.05), (SC, 8.71, 8.73, 0.035), (GR, 8.73, 8.785, 0.10), (SC, 8.785, 8.805, 0.085), (GR, 8.805, 8.86, 0.16), (SC, 8.86, ZC, 0.215)):
        corsa(m, pl, [(0.0, a), (e * 0.9, a), (e, a + 0.012), (e, b), (0.0, b + (0.02 if b == ZC else 0.0))], -0.4)
    # sui fianchi il cordolo sporge appena
    for pl in ([(XD, -0.5), (XD, DB0)], [(XS, DB0), (XS, -0.5)]):
        corsa(SC, pl, [(0.0, 8.67), (0.03, 8.69), (0.03, 8.76), (0.06, 8.78), (0.06, 8.86), (0.08, 8.88), (0.08, ZC), (0.0, ZC + 0.01)], -0.45)


GOLA = [(2.30, 11.60), (2.315, 11.10), (2.36, 10.75), (2.45, 10.42), (2.60, 10.11), (2.83, 9.86), (3.10, 9.745), (3.40, 9.73), (3.72, 9.82)]
ARCO = [(0.0, 12.43), (0.33, 12.41), (0.66, 12.34), (0.98, 12.23), (1.28, 12.09), (1.55, 11.92), (1.74, 11.79), (2.20, 11.79)]
COLLO = [(0.0, 12.02), (0.33, 12.00), (0.64, 11.93), (0.93, 11.81), (1.20, 11.65), (1.43, 11.48), (1.56, 11.38), (2.27, 11.38)]
PANN = [(0.0, 11.87), (0.35, 11.85), (0.66, 11.77), (0.95, 11.65), (1.22, 11.48), (1.48, 11.25), (1.83, 11.25), (1.845, 10.90), (1.92, 10.40), (2.04, 10.02), (2.24, 9.73), (2.12, 9.28)]


def fastigio(S):
    mezzo = [(0.0, 12.55), (0.66, 12.45), (1.28, 12.20), (1.74, 11.95), (2.28, 11.95), (2.28, 11.60)] + curva(GOLA, 2)[1:] + [(4.02, 9.84), (4.02, 8.80)]
    bordo = [(AX + h, z) for h, z in mezzo] + [(AX - h, z) for h, z in mezzo[:0:-1]]
    solido(IN, bordo, [], -0.42, 0.0)
    for s in (-1, 1):                                      # copertina di pietra delle gole
        g = curva([(h - 0.085 if k < 4 else h - 0.06 if k < 6 else h, z - (0.0 if k < 4 else 0.055 if k < 6 else 0.085)) for k, (h, z) in enumerate(GOLA)], 3)
        nastro(GR, [(AX + s * h, z) for h, z in g], 0.20, -0.47, 0.05)
    # cornice alta che fa l'arco e finisce in piano ai due capi
    for m, h0, h1, e in ((GR, -0.02, 0.05, 0.05), (GR, 0.05, 0.10, 0.10), (SC, 0.10, 0.12, 0.09), (GR, 0.12, 0.18, 0.16), (SC, 0.18, 0.265, 0.225)):
        fascia(m, ARCO, h0, h1, e)
    for h0, h1, e in ((0.0, 0.035, 0.03), (0.035, 0.075, 0.055), (0.075, 0.11, 0.085)):
        fascia(GR, COLLO, h0, h1, e)
    # specchiatura: cornicetta, intonaco scrostato e macchie d'ocra
    p = intera(PANN)
    c = (AX, 10.5)
    stretto = [(c[0] + (x - c[0]) * 0.965, c[1] + (z - c[1]) * 0.955) for x, z in p]
    anello(IN, stretto, p, [(0.0, -0.01), (0.0, 0.03), (0.5, 0.045), (1.0, 0.04), (1.0, -0.01)])
    prism(BI, stretto, -0.02, 0.008)
    for k, q in enumerate(MACCHIE):
        prism(MA, sfrangia(q, k), -0.02, 0.016)
    for s in (-1, 1):
        piedistallo(s)
        # vasetti rotti sui capi della cornice
        x = AX + s * 2.12
        box(GR, x - 0.16, x + 0.16, 12.05, 12.12, -0.37, -0.05)
        lathe(GR, x, -0.21, 12.12, [(0.0, 0.08), (0.05, 0.13), (0.11, 0.20), (0.20, 0.21), (0.27, 0.15), (0.33, 0.075), (0.42, 0.065), (0.47, 0.10), (0.56, 0.085), (0.62, 0.115), (0.68, 0.09)], seg=10)
        for a, b in ((-0.06, 0.14), (0.03, 0.06), (0.07, 0.17)):
            tube(GR, (x + a, 12.78, -0.21), (x + a * 1.5, 12.80 + b, -0.21 + a * 0.4), 0.045, 0.02, seg=5)
    acroterio()
    croce()
    pendaglio(S)


MACCHIE = [[(0.11, 11.64), (0.42, 11.55), (0.56, 11.23), (0.75, 11.07), (1.13, 11.14), (1.5, 10.99), (1.54, 10.7), (1.46, 10.61), (1.11, 10.42), (1.0, 10.19), (0.79, 10.38), (0.52, 10.53), (0.1, 10.65), (0.02, 10.79), (0.25, 10.96), (0.03, 11.31)],
           [(0.15, 11.80), (0.72, 11.66), (0.69, 11.58), (0.43, 11.64), (0.15, 11.72)],
           [(1.78, 9.94), (1.84, 9.63), (1.96, 9.44), (1.88, 9.32), (1.5, 9.34), (1.63, 9.43), (1.62, 9.78)],
           [(-1.81, 9.47), (-1.54, 9.74), (-1.36, 9.58), (-1.18, 9.47), (-0.5, 9.43), (0.06, 9.47), (0.61, 9.44), (1.16, 9.48), (1.12, 9.35), (0.28, 9.34), (-0.72, 9.34), (-1.42, 9.36)]]


def sfrangia(q, seme):
    """bordo scrostato: ogni lato si spezza in denti irregolari."""
    rng, out = random.Random(seme), []
    for (xa, za), (xb, zb) in zip(q, q[1:] + q[:1]):
        ln = math.hypot(xb - xa, zb - za)
        n = max(1, round(ln / 0.06))
        for k in range(n):
            e = rng.uniform(-0.035, 0.035) if k else 0.0
            out.append((xa + (xb - xa) * k / n - (zb - za) / ln * e, za + (zb - za) * k / n + (xb - xa) / ln * e))
    return out


def piedistallo(s):
    """ai due capi dell'attico: dado col ricciolo verso fuori, cappello e pinnacolo a vaso."""
    q = lambda a, b: sorted((AX + s * a, AX + s * b))
    box(GR, *q(3.66, 4.74), 8.92, 9.15, -0.44, 0.10)
    p = [(3.70, 9.15), (4.40, 9.15), (4.40, 9.40), (4.30, 9.62), (4.36, 9.76), (4.36, 9.86), (3.70, 9.86)]
    prism(GR, [(AX + s * h, z) for h, z in p][::s], -0.40, 0.06)
    p = [(3.80, 9.20), (4.16, 9.20), (4.12, 9.50), (4.16, 9.63), (4.08, 9.66), (4.03, 9.71), (3.96, 9.66), (3.86, 9.64), (3.84, 9.45)]
    prism(FR, [(AX + s * h, z) for h, z in p][::s], 0.0, 0.066)
    nastro(GR, [(AX + s * h, z) for h, z in p[2:]], 0.035, 0.05, 0.095)
    ball(GR, AX + s * 4.03, 9.78, 0.07, 0.035, seg=6)
    x, z = AX + s * 4.46, 9.43
    disc(GR, x, z, 0.27, -0.38, 0.05, 18)
    chiocciola(GR, x, z, 0.27, -0.41, 0.13, s=s, giri=1.35, spesso=0.30)
    disc(GR, x, z, 0.075, 0.0, 0.15, 8)
    nastro(GR, curva([(AX + s * 4.68, 9.50), (AX + s * 4.50, 9.68), (AX + s * 4.36, 9.74), (AX + s * 4.30, 9.86)], 3), 0.07, -0.41, 0.10)
    for z0, z1, e in ((9.86, 9.91, 0.03), (9.91, 9.96, 0.06), (9.96, 10.06, 0.10)):
        box(SC, *q(3.72 - e, 4.34 + e), z0, z1, -0.40 - e, 0.05 + e)
    lathe(GR, AX + s * 4.03, -0.18, 10.06, [(0.0, 0.27), (0.07, 0.265), (0.16, 0.235), (0.24, 0.19), (0.30, 0.125), (0.36, 0.165), (0.41, 0.165), (0.46, 0.10), (0.55, 0.10), (0.66, 0.165), (0.74, 0.225), (0.79, 0.215),
                                            (0.85, 0.15), (0.97, 0.105), (1.04, 0.06), (1.09, 0.055), (1.13, 0.085), (1.18, 0.095), (1.23, 0.075), (1.27, 0.02)], seg=12)


def acroterio():
    """il piede a riccioli della croce, in cima all'arco."""
    c, d0, d1 = AX + 0.05, -0.42, 0.02
    box(GR, c - 0.50, c + 0.50, 12.62, 12.76, d0, d1)
    m = [(0.44, 12.74), (0.36, 12.90), (0.24, 12.99), (0.17, 13.12), (0.155, 13.30)]
    prism(GR, [(c - h, z) for h, z in m[::-1]][::-1] + [(c + h, z) for h, z in m[::-1]], d0 + 0.03, d1 - 0.02)
    for s in (-1, 1):
        chiocciola(GR, c + s * 0.45, 12.91, 0.135, d0, d1 + 0.03, s=s, giri=1.4, spesso=0.36)
        disc(GR, c + s * 0.45, 12.91, 0.11, d0 + 0.02, d1, 10)
        nastro(GR, curva([(c + s * 0.40, 13.03), (c + s * 0.26, 13.08), (c + s * 0.19, 13.22), (c + s * 0.17, 13.32)], 3), 0.05, d0, d1 + 0.02)
    for z0, z1, e in ((13.30, 13.36, 0.0), (13.36, 13.44, 0.05)):
        box(SC, c - 0.18 - e, c + 0.18 + e, z0, z1, d0 - e, d1 + e)


def croce():
    """croce di ferro battuto a giorno: due correnti, crocette in mezzo, capi a trifoglio."""
    c, d, zc = AX + 0.10, -0.20, 14.50
    for (x0, z0), (x1, z1) in (((c, 13.44), (c, 14.90)), ((c - 0.42, zc), (c + 0.42, zc))):
        dx, dz = (0.042, 0.0) if x0 == x1 else (0.0, 0.042)
        for q in (-1, 1):
            tube(CF, (x0 + q * dx, z0 + q * dz, d), (x1 + q * dx, z1 + q * dz, d), 0.011, seg=4)
        n = 7 if dx else 4
        for k in range(n):
            a, b = k / n, (k + 1) / n
            if k % 2 == 0 or not dx:
                for q in (-1, 1):
                    tube(CF, (x0 + (x1 - x0) * a + q * dx, z0 + (z1 - z0) * a + q * dz, d), (x0 + (x1 - x0) * b - q * dx, z0 + (z1 - z0) * b - q * dz, d), 0.008, seg=4)
    for x, z, a in ((c, 14.93, 0), (c - 0.45, zc, math.pi / 2), (c + 0.45, zc, -math.pi / 2)):
        for t, r in ((-1.15, 0.045), (0.0, 0.05), (1.15, 0.045)):
            u = a + t
            arco(CF, x - 0.055 * math.sin(u), z + 0.055 * math.cos(u), r, r, 0.016, d - 0.010, d + 0.010, 8, 2 * math.pi)
    disc(CF, c, zc, 0.055, d - 0.015, d + 0.015, 8)


def pendaglio(S):
    """stucco appeso alla chiave: testa, cartella a riccioli e goccia di foglie."""
    c = AX + 0.06
    for s in (-1, 1):
        chiocciola(GR, c + s * 0.17, 12.36, 0.085, 0.0, 0.10, s=s, giri=1.3, spesso=0.38)
        chiocciola(GR, c + s * 0.17, 12.20, 0.075, 0.0, 0.11, s=-s, giri=1.3, spesso=0.38)
        nastro(GR, curva([(c + s * 0.05, 12.47), (c + s * 0.20, 12.45), (c + s * 0.27, 12.30), (c + s * 0.18, 12.12)], 3), 0.045, 0.0, 0.10)
        # cartella
        chiocciola(GR, c + s * 0.20, 11.89, 0.085, 0.0, 0.13, s=s, giri=1.4, spesso=0.38)
        chiocciola(GR, c + s * 0.13, 11.60, 0.060, 0.0, 0.11, s=s, giri=1.3, spesso=0.40)
        nastro(GR, curva([(c + s * 0.10, 12.02), (c + s * 0.16, 11.96), (c + s * 0.11, 11.82), (c + s * 0.18, 11.70), (c + s * 0.06, 11.53)], 3), 0.05, 0.0, 0.12)
    disc(GR, c, 12.31, 0.09, 0.0, 0.11, 10)
    prism(GR, [(c - 0.10, 11.95), (c - 0.09, 11.75), (c, 11.58), (c + 0.09, 11.75), (c + 0.10, 11.95), (c, 12.00)], 0.0, 0.075)
    for k, (z, r) in enumerate(((11.44, 0.075), (11.32, 0.095), (11.20, 0.085), (11.08, 0.095), (10.98, 0.07), (10.90, 0.04))):
        for s in (-1, 1):
            tube(GR, (c, z + 0.07, 0.03), (c + s * r, z - 0.03, 0.07), 0.018, 0.034, seg=5)
        ball(GR, c, z - 0.01, 0.065, 0.45 * r + 0.012, seg=6)


# ---- portale -------------------------------------------------------------------------------------------------------------
CP = -0.02                                                 # asse del portale: tutto quello che lo compone è speculare qui attorno


def specchia(disegna, asse=0.0):
    """disegna() una volta e la sua copia allo specchio attorno a x = asse: lesene, testine, battenti, cornici."""
    vero, xm = kit.add, 2 * (kit.frame[0] + asse)

    def doppio(mat, v, f):
        vero(mat, v, f)
        vero(mat, [(xm - x, y, z) for x, y, z in v], [q[::-1] for q in f])

    kit.add = doppio
    disegna()
    kit.add = vero


def foglia(mat, x, z, ang, lungo, largo, d0, d1):
    """foglia a spigolo: larga a un terzo, a punta, con la costa alta in mezzo; ang in gradi, 90 = in su."""
    a = math.radians(ang)
    u, w = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    q = lambda l, h, d: kit.P(x + u[0] * l * lungo + w[0] * h * largo / 2, z + u[1] * l * lungo + w[1] * h * largo / 2, d)
    v = [q(0, -0.5, d0), q(0.38, -1, d0), q(1, 0, d0), q(0.38, 1, d0), q(0, 0.5, d0), q(0.02, 0, d0 + 0.6 * (d1 - d0)), q(0.45, 0, d1)]
    kit.add(mat, v, [[0, 1, 6, 5], [1, 2, 6], [2, 3, 6], [3, 4, 5, 6], [4, 0, 5], [4, 3, 2, 1, 0]])


def rosetta(mat, x, z, r, n, d0, d1, primo=90.0):
    for k in range(n):
        foglia(mat, x, z, primo + 360.0 * k / n, r, 3.6 * r / n, d0, d1)
    ball(mat, x, z, d1 - 0.1 * r, 0.24 * r, seg=6)


def lesena_scolpita(x):
    """il fogliame di una lesenina, come nella foto dal basso in alto: ventaglio, pennacchi frangiati, formella, foglie a V,
    nodo a quattro lobi, scudetto liscio, fogliame sotto la testina. Ogni pezzo è speculare attorno all'asse x."""
    b, h = 0.028, 0.068
    # quello che sta sull'asse
    rosetta(RI, x, 1.655, 0.082, 8, b, h)
    foglia(RI, x, 1.845, 90, 0.20, 0.045, b, h)
    for z, r in ((2.085, 0.014), (2.145, 0.011), (2.20, 0.014), (2.46, 0.016), (2.52, 0.012)):
        ball(RI, x, z, b + 0.018, r, seg=6)
    foglia(RI, x, 2.215, 90, 0.23, 0.05, b, h)
    box(RI, x - 0.085, x + 0.085, 2.555, 2.580, b, 0.062)
    box(RI, x - 0.072, x + 0.072, 2.580, 2.605, b, 0.050)
    anello(RI, quadro(x - 0.066, x + 0.066, 2.642, 2.818), quadro(x - 0.086, x + 0.086, 2.622, 2.838), [(0.0, b), (0.0, 0.060), (1.0, 0.060), (1.0, b)])
    rosetta(RI, x, 2.73, 0.070, 4, b, 0.066, 45.0)
    foglia(RI, x, 2.855, 90, 0.17, 0.040, b, h)
    for z in (3.112, 3.208):
        anello(RI, tondo_pieno(x, z, 0.020), tondo_pieno(x, z, 0.040), [(0.0, b), (0.0, 0.056), (0.5, 0.066), (1.0, 0.056), (1.0, b)])
    ball(RI, x, 3.16, 0.055, 0.016, seg=6)
    prism(PL, [(x - 0.066, 3.525), (x - 0.060, 3.44), (x - 0.072, 3.34), (x - 0.04, 3.30), (x, 3.280), (x + 0.04, 3.30), (x + 0.072, 3.34), (x + 0.060, 3.44), (x + 0.066, 3.525)], 0.0, 0.072)
    foglia(RI, x, 3.545, 90, 0.165, 0.050, b, h)

    def meta():
        # ventaglio: due ricci in basso e due in alto
        chiocciola(RI, x + 0.060, 1.535, 0.030, b, 0.058, s=-1, giri=1.2, spesso=0.5)
        chiocciola(RI, x + 0.062, 1.775, 0.028, b, 0.058, s=1, giri=1.2, spesso=0.5)
        # pennacchio: il gambo che si apre e si richiude, con la frangia in fuori
        g = curva([(x + 0.014, 1.83), (x + 0.034, 1.92), (x + 0.050, 2.02), (x + 0.046, 2.11), (x + 0.026, 2.165)], 3)
        nastro(RI, g, [0.018 + 0.016 * math.sin(math.pi * i / (len(g) - 1)) for i in range(len(g))], b, 0.062)
        for z, l in ((1.850, 0.048), (1.900, 0.056), (1.950, 0.058), (2.000, 0.056), (2.050, 0.052), (2.095, 0.040)):
            foglia(RI, x + 0.048, z, 30, l, 0.036, b, 0.070)
        chiocciola(RI, x + 0.064, 2.150, 0.026, b, 0.062, s=-1, giri=1.2, spesso=0.5)
        # foglie alte col ricciolo
        g = curva([(x + 0.012, 2.205), (x + 0.048, 2.27), (x + 0.066, 2.36), (x + 0.050, 2.45)], 3)
        nastro(RI, g, [0.020 + 0.014 * math.sin(math.pi * i / (len(g) - 1)) for i in range(len(g))], b, 0.060)
        foglia(RI, x + 0.050, 2.235, 62, 0.085, 0.034, b, 0.064)
        chiocciola(RI, x + 0.062, 2.495, 0.029, b, 0.064, s=1, giri=1.3, spesso=0.5)
        # foglie a V
        foglia(RI, x + 0.012, 2.855, 68, 0.19, 0.046, b, h)
        foglia(RI, x + 0.040, 2.850, 58, 0.10, 0.036, b, 0.060)
        # nodo a quattro lobi
        anello(RI, tondo_pieno(x + 0.046, 3.16, 0.018), tondo_pieno(x + 0.046, 3.16, 0.038), [(0.0, b), (0.0, 0.056), (0.5, 0.066), (1.0, 0.056), (1.0, b)])
        foglia(RI, x + 0.045, 3.205, 48, 0.055, 0.026, b, 0.056)
        foglia(RI, x + 0.045, 3.115, -48, 0.055, 0.026, b, 0.056)
        # ricci ai piedi dello scudetto, fogliame in cima
        chiocciola(RI, x + 0.068, 3.292, 0.023, b, 0.062, s=-1, giri=1.2, spesso=0.5)
        foglia(RI, x + 0.088, 3.33, 90, 0.17, 0.020, b, 0.052)
        chiocciola(RI, x + 0.058, 3.680, 0.033, b, 0.066, s=1, giri=1.3, spesso=0.48)
        chiocciola(RI, x + 0.062, 3.585, 0.027, b, 0.062, s=-1, giri=1.2, spesso=0.5)
        foglia(RI, x + 0.014, 3.55, 64, 0.11, 0.032, b, h)

    specchia(meta, x)


def tondo_pieno(x, z, r, n=10):
    return [(x + r * math.cos(2 * math.pi * k / n), z + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def portale(S):
    kit.frame[0] += CP
    kit.frame[1] -= 0.09                                   # il legno sta 17 cm dentro il filo della facciata
    battenti()
    kit.frame[1] += 0.09
    box(MR, -0.95, 0.95, -0.02, 0.245, -0.45, 0.16)
    box(MR, -0.98, 0.98, 0.16, 0.25, -0.45, 0.20)
    zt = lambda h: 3.68 + (h - 0.865) * 1.49
    fasce = ((0.865, 0.965, 0.030, 0.25), (0.965, 1.055, 0.055, 0.70), (1.055, 1.17, 0.080, 0.70), (1.17, 1.215, 0.105, 0.70), (1.215, 1.25, 0.075, 0.70))
    for h0, h1, e, piede in fasce:                         # architrave a fasce
        box(PL, -h1, h1, zt(h0), zt(h1), -0.45 if h0 < 0.9 else -0.05, e)

    def destra():
        x = 1.375
        for h0, h1, e, piede in fasce:                     # stipiti: [mezza larghezza dentro, fuori, sporto, piede]
            box(PL, h0, h1, piede, zt(h0) + 0.001, -0.45 if h0 < 0.9 else -0.05, e)
        for k in range(32):                                # ovoli fitti lungo la seconda fascia
            ball(PL, 1.01, 0.79 + 0.0965 * k, 0.06, 0.034, seg=5)
        for k in range(10):
            ball(PL, 0.05 + 0.1 * k, 3.895, 0.06, 0.036, seg=5)
        for k in range(13):
            box(PL, 0.0195 + 0.093 * k, 0.0735 + 0.093 * k, 4.03, 4.075, 0.07, 0.115)
        # lesenina, mensola con la testina, capo del fregio
        box(PL, x - 0.125, x + 0.125, 1.11, 1.45, -0.05, 0.075)
        box(GR, x - 0.115, x + 0.115, 1.45, 3.74, -0.05, 0.030)
        for q in (-1, 1):
            box(RI, x + q * 0.110 - 0.012, x + q * 0.110 + 0.012, 1.47, 3.72, 0.0, 0.065)
        lesena_scolpita(x)
        box(PL, x - 0.14, x + 0.14, 3.74, 3.80, -0.05, 0.13)
        prism(PL, [(x - 0.125, 3.80), (x + 0.125, 3.80), (x + 0.105, 4.06), (x + 0.125, 4.30), (x - 0.125, 4.30), (x - 0.105, 4.06)], -0.05, 0.085)
        for q in (-1, 1):
            tube(PL, (x + q * 0.09, 4.05, 0.10), (x + q * 0.06, 3.82, 0.12), 0.028, 0.045, seg=6)
        tube(PL, (x, 4.02, 0.12), (x, 3.82, 0.14), 0.035, 0.05, seg=6)
        posa(PL, S["smd_testina"], x, 4.185, 0.135, 1.22)
        posa(TS, S["smd_ricci"], x, 4.185, 0.135, 1.22)
        box(FR, 1.215, 1.515, 4.28, 4.56, -0.05, 0.075)

    specchia(destra)
    box(FR, -1.235, 1.235, 4.25, 4.56, -0.05, 0.05)
    pl = [(-1.515, 0.0), (-1.515, 0.075), (1.515, 0.075), (1.515, 0.0)]
    corsa(RI, pl, [(0.0, 4.54), (0.03, 4.55), (0.05, 4.59), (0.12, 4.62), (0.15, 4.63), (0.15, 4.66), (0.0, 4.66)], -0.1)
    corsa(SC, pl, [(0.0, 4.655), (0.17, 4.655), (0.21, 4.69), (0.225, 4.73), (0.0, 4.76)], -0.1)
    targa()
    kit.frame[0] -= CP


def targa():
    """cartella mossa coi riccioli, coi segni dell'iscrizione illeggibile."""
    c, L = 0.0, 1.10
    m = [(0.0, 5.52), (0.10, 5.47), (0.13, 5.36), (0.24, 5.27), (0.40, 5.24), (0.43, 5.10), (0.38, 4.96), (0.42, 4.82), (0.40, 4.75)]
    prism(PL, [(c - L * h, z) for h, z in m[::-1]] + [(c + L * h, z) for h, z in m[1:]], -0.03, 0.055)
    for s in (-1, 1):
        for h, z, r, v in ((0.47, 5.24, 0.075, 1), (0.47, 5.03, 0.055, -1), (0.45, 4.85, 0.065, 1), (0.28, 5.33, 0.05, 1), (0.16, 5.42, 0.06, 1), (0.08, 5.56, 0.05, -1)):
            chiocciola(PL, c + s * h * L, z, 1.1 * r, 0.0, 0.105, s=s * v, giri=1.3, spesso=0.42)
        nastro(PL, curva([(c + s * 0.48, 5.16), (c + s * 0.43, 5.02), (c + s * 0.47, 4.90)], 3), 0.04, 0.0, 0.085)
    ball(PL, c, 5.61, 0.04, 0.045, seg=6)
    nastro(PL, curva([(c - 0.36, 5.17), (c - 0.18, 5.20), (c, 5.26), (c + 0.18, 5.20), (c + 0.36, 5.17)], 3), 0.03, 0.04, 0.075)
    rng = random.Random(1778)
    for k in range(5):
        x = c - 0.30
        while x < c + 0.27:
            w = rng.uniform(0.03, 0.08)
            box(RI, x, x + w, 5.10 - 0.065 * k, 5.12 - 0.065 * k, 0.05, 0.057)
            x += w + 0.025


def battenti():
    """porta chiusa: due battenti di legno scuro, uno lo specchio dell'altro: tondo intagliato, formella col fogliame, doghe."""
    box(BU, -0.99, 0.99, 0.1, 3.72, -0.50, -0.34)

    def destro():
        box(PO, 0.012, 0.87, 0.25, 3.69, -0.36, -0.26)
        for z0, z1 in ((2.56, 3.54), (2.28, 2.44), (1.10, 2.16)):
            anello(PO, quadro(0.15, 0.69, z0 + 0.05, z1 - 0.05), quadro(0.10, 0.74, z0, z1), [(0.0, -0.27), (0.0, -0.245), (0.5, -0.225), (1.0, -0.235), (1.0, -0.27)])
        x, b, h = 0.42, -0.262, -0.226
        anello(PO, tondo_pieno(x, 3.06, 0.125, 16), tondo_pieno(x, 3.06, 0.16, 16), [(0.0, b), (0.3, -0.240), (0.7, -0.240), (1.0, b)])
        rosetta(PO, x, 3.06, 0.115, 8, b, h)
        rosetta(PO, x, 1.84, 0.13, 8, b, h)
        nastro(PO, curva([(x, 1.72), (x + 0.02, 1.62), (x - 0.01, 1.50)], 3), [0.04] * 7, b, -0.238)
        for a, l in ((-38, 0.20), (218, 0.24), (-70, 0.20), (250, 0.18)):
            foglia(PO, x, 1.56, a, l, 0.07, b, h)
        for q in (-1, 1):
            chiocciola(PO, x + 0.15 * q, 1.67, 0.055, b, -0.238, s=q, giri=1.3, spesso=0.42)
        for k in range(4):
            box(PO, 0.10 + 0.16 * k, 0.24 + 0.16 * k, 0.40, 0.98, -0.27, -0.24)

    specchia(destro)
    box(PO, -0.035, 0.035, 0.25, 3.69, -0.27, -0.225)


# ---- fianchi, sacrestia, crociera, abside --------------------------------------------------------------------------------
def navata():
    # fianco a mezzogiorno: conci a vista, lesene, tre archi ciechi, doccioni e pluviali
    prima = fianco(True, XD)
    archi = [(1.66, 6.02), (7.60, 11.96), (13.42, 17.30)]
    fori = [(tondo((a + b) / 2, 7.74 - (b - a) / 2, (b - a) / 2, 1.16, 14), -0.28) for a, b in archi]
    solido(TU, quadro(0.03, 17.75, BASE, 8.72), fori, -0.5, 0.0)
    for a, b in ((0.055, 1.66), (6.02, 7.60), (11.96, 13.42)):
        box(TU, a, b, BASE, 1.12, -0.05, 0.035)
        wedge(TS, a, b, [(-0.02, 1.12), (0.035, 1.12), (0.0, 1.20), (-0.02, 1.20)])
    for a, b in archi:
        box(TS, a, b, BASE, 1.12, -0.32, -0.01)
        wedge(TS, a, b, [(-0.30, 1.12), (-0.01, 1.12), (-0.27, 1.24), (-0.30, 1.24)])
    for k, x in enumerate((1.50, 7.44, 13.28, 17.38)):
        if k < 3:
            tube(TS, (x, 8.45, -0.1), (x, 8.42, 0.60), 0.115, 0.125, seg=10)
            tube(BU, (x, 8.42, 0.56), (x, 8.42, 0.605), 0.085, 0.085, seg=8)
        z1 = 8.34 if k < 3 else 7.9
        tube(FE, (x, 0.02, 0.08), (x, z1, 0.08), 0.043, seg=8)
        for z in (1.3, 3.4, 5.5, 7.4):
            box(FE, x - 0.055, x + 0.055, z - 0.02, z + 0.02, -0.02, 0.13)
            tube(FE, (x, z + 0.10, 0.08), (x, z + 0.18, 0.08), 0.052, seg=8)
    box(CB, 1.12, 1.36, 0.55, 0.95, 0.0, 0.14)
    kit.frame[:] = prima
    prima = fianco(False, XS)
    box(TU, -17.75, -0.03, BASE, 8.72, -0.5, 0.0)
    kit.frame[:] = prima
    # tetto piano, appena a due falde, coi giunti della guaina
    x0, x1, xm = XS + 0.42, XD - 0.42, (XS + XD) / 2
    prism(TE, [(x0, 8.5), (x1, 8.5), (x1, 8.84), (xm, 9.04), (x0, 8.84)], DB1, -0.45)
    for k in range(9):
        d = -2.6 - 2.15 * k
        prism(CR, [(x0, 8.845), (xm, 9.045), (x1, 8.845), (x1, 8.855), (xm, 9.055), (x0, 8.855)], d - 0.30, d)


def sacrestia():
    pi = [(SX, SD), (XS + 0.2, SD), (XS + 0.2, DB0), (-6.62, DB0), (-9.48, -7.33)]
    ex = pi[::-1]
    solido(IN, quadro(SX, XS + 0.1, BASE, SZ - 0.08), [(quadro(-7.46, -6.43, 0.24, 3.28), None)], SD - 0.35, SD)
    lastra(IN, [(SX, SD - 0.34), (XS + 0.2, SD - 0.34), (XS + 0.2, DB0), (-6.62, DB0), (-9.48, -7.33)][::-1], BASE, SZ - 0.30)
    giro = [(-6.62, DB0), (-9.48, -7.33), (SX, SD), (XS + 0.1, SD)]
    corsa(IN, giro, [(0.0, SZ - 0.32), (0.0, SZ - 0.06)], -0.25)
    corsa(SC, giro, [(0.0, SZ - 0.06), (0.035, SZ - 0.05), (0.035, SZ), (0.0, SZ + 0.01)], -0.28)
    corsa(OC, [(-6.62, DB0), (-9.48, -7.33), (SX, SD), (-7.66, SD)], [(0.0, BASE), (0.014, BASE), (0.014, 1.10), (0.0, 1.10)], -0.1)
    box(OC, -6.27, XS, BASE, 1.10, SD - 0.1, SD + 0.014)
    lastra(TE, [(SX + 0.25, SD - 0.3), (XS, SD - 0.3), (XS, DB0), (-6.40, DB0), (-9.2, -7.3)][::-1], SZ - 0.5, SZ - 0.24)
    box(IN, -8.1, XS, SZ - 0.3, SZ + 0.55, -10.0, -9.75)
    box(SC, -8.15, XS, SZ + 0.55, SZ + 0.62, -10.05, -9.70)
    box(CR, -7.6, -7.05, SZ - 0.3, SZ + 0.35, -1.9, -1.35)   # comignolo basso
    # listelli di facciata, porta, scalini, lume
    box(IN, SX, -9.15, 1.10, 6.05, SD - 0.05, SD + 0.03)
    box(IN, SX, XS, 6.05, SZ - 0.06, SD - 0.05, SD + 0.03)
    box(IN, -9.15, XS, 6.02, 6.06, SD, SD + 0.055)
    box(IN, -9.18, -9.14, 1.10, 6.06, SD, SD + 0.055)
    for q in ((-7.66, -7.44, 1.10, 3.44), (-6.45, -6.27, 1.10, 3.44), (-7.45, -6.44, 3.26, 3.44)):
        box(CR, *q, SD - 0.33, SD + 0.03)
    for q in ((-7.66, -7.44, BASE, 1.10), (-6.45, -6.27, BASE, 1.10)):
        box(OC, *q, SD - 0.33, SD + 0.014)
    box(BU, -7.5, -6.43, 0.2, 3.28, SD - 0.34, SD - 0.18)
    box(PO, -7.47, -6.46, 0.25, 2.72, SD - 0.31, SD - 0.11)
    for x in (-7.22, -6.71):
        for z0, z1 in ((0.38, 0.95), (1.05, 2.05), (2.13, 2.62)):
            box(PO, x - 0.19, x + 0.19, z0, z1, SD - 0.12, SD - 0.09)
    box(PO, -7.5, -6.43, 2.72, 2.80, SD - 0.31, SD - 0.08)
    box(CI, -7.60, -6.36, BASE, 0.24, SD - 0.34, SD + 0.14)
    box(CI, -7.92, -6.36, BASE, 0.09, SD - 0.05, SD + 0.44)
    ball(CR, -6.96, 3.80, SD + 0.12, 0.075, seg=8)
    box(SC, -7.00, -6.92, 3.76, 3.86, SD, SD + 0.08)
    # lato verso il giardino: due finestre semplici (da terra non si vede: sono indicative)
    for (xa, da), (xb, db), t in (((-9.48, -7.33), (SX, SD), 0.45), ((-6.62, DB0), (-9.48, -7.33), 0.55)):
        w, prima = scultura.su_faccia((xa, da), (xb, db))
        x = -w + 2 * w * t
        box(CR, x - 0.55, x + 0.55, 2.2, 3.9, -0.1, 0.05)
        box(BU, x - 0.42, x + 0.42, 2.33, 3.77, 0.0, 0.06)
        for k in range(4):
            tube(FE, (x - 0.3 + 0.2 * k, 2.33, 0.09), (x - 0.3 + 0.2 * k, 3.77, 0.09), 0.012, seg=4)
        box(CR, x - 0.62, x + 0.62, 2.10, 2.20, -0.1, 0.12)
        kit.frame[:] = prima


def cappello(pl, z0, z1):
    """fascia di conci e cornice in cima alle braccia."""
    corsa(TU, pl, [(0.0, z0), (0.05, z0 + 0.02), (0.05, z1 - 0.16), (0.0, z1 - 0.15)], -0.2)
    corsa(SC, pl, [(0.0, z1 - 0.17), (0.05, z1 - 0.16), (0.07, z1 - 0.10), (0.09, z1 - 0.07), (0.09, z1), (0.0, z1 + 0.01)], -0.3)


def crociera():
    z = 8.70
    for x0, x1, pl in ((XD - 0.1, 6.46, [(XD, DB0), (6.46, DB0), (6.46, DB1), (XD - 0.6, DB1)]), (-6.60, XS + 0.1, [(XS + 0.6, DB1), (-6.60, DB1), (-6.60, DB0), (XS, DB0)])):
        box(TU, x0, x1, BASE, z - 0.05, DB1, DB0)
        cappello(pl, 7.45, z)
        corsa(TU, pl, [(0.0, BASE), (0.06, BASE), (0.06, 1.08), (0.0, 1.08)], -0.1)
        corsa(TS, pl, [(0.0, 1.075), (0.062, 1.075), (0.0, 1.22)], -0.1)
        box(TE, x0 + 0.1, x1 - 0.12, z - 0.1, z + 0.015, DB1 + 0.12, DB0 - 0.12)
    box(TU, XS, XD, BASE, 8.72, DB1 - 0.02, DB1 + 0.5)
    corsa(SC, [(XD, DB0 + 0.1), (XD, DB1), (XS, DB1), (XS, DB0 + 0.1)][::-1], [(0.0, 8.42), (0.0, 8.84), (0.07, 8.88), (0.07, ZC), (0.0, ZC)], -0.4)
    # l'arco dell'abside che spunta dal tetto
    c, n = AX, 14
    w, h = 2.95, 1.45
    r = (w * w + h * h) / (2 * h)
    a = math.asin(w / r)
    p = [(c + r * math.sin(-a + 2 * a * k / n), 8.90 + h - r + r * math.cos(-a + 2 * a * k / n)) for k in range(n + 1)]
    prism(IN, [(c + w, 8.6), (c - w, 8.6)] + p, DB1 - 0.02, DB1 + 0.25)
    nastro(SC, p, 0.10, DB1 - 0.05, DB1 + 0.30)


def abside():
    """mezzo giro di conci con quattro finestre, e il tetto basso del catino."""
    c, r, d0 = AX, 4.25, -24.05
    giro = [(c + r, DB1)] + [(c + r * math.cos(t), d0 - r * math.sin(t)) for t in (math.pi * k / 20 for k in range(21))] + [(c - r, DB1)]
    pl = giro[::-1]                                        # da sinistra a destra visto da fuori = verso della corsa
    pl = giro
    lastra(TU, giro, BASE, 8.05)
    corsa(TS, pl, [(0.0, BASE), (0.07, BASE), (0.07, 1.0), (0.0, 1.06)], -0.1)
    corsa(SC, pl, [(0.0, 8.0), (0.05, 8.02), (0.05, 8.10), (0.14, 8.16), (0.14, 8.26), (0.0, 8.28)], -0.35)
    lastra(TE, [(c + (x - c) * 0.94, d0 + (d - d0) * 0.94 if d < d0 else d) for x, d in giro], 7.9, 8.17)
    # catino: mezzo ellissoide schiacciato dietro l'arco
    w, l, h, m, k = 2.85, 4.3, 2.0, 16, 6
    v = [kit.P(c, 8.12 + h, DB1)]
    for j in range(1, k + 1):
        f = math.pi / 2 * j / k
        v += [kit.P(c + w * math.sin(f) * math.cos(math.pi * i / m), 8.12 + h * math.cos(f), DB1 - l * math.sin(f) * math.sin(math.pi * i / m)) for i in range(m + 1)]
    q = lambda j, i: 1 + (j - 1) * (m + 1) + i
    f = [[0, q(1, i + 1), q(1, i)] for i in range(m)] + [[q(j, i), q(j, i + 1), q(j + 1, i + 1), q(j + 1, i)] for j in range(1, k) for i in range(m)]
    f += [[0] + [q(j, 0) for j in range(1, k + 1)] + [q(k, i) for i in range(1, m)] + [q(j, m) for j in range(k, 0, -1)]]
    kit.add(CR, v, f)
    for g in (22, 67, 113, 158):
        t = math.radians(g)
        prima = volto(c + r * math.cos(t), d0 - r * math.sin(t), math.pi / 2 + t)
        solido(CR, tondo(0.0, 6.35, 0.58, 4.45, 10), [(tondo(0.0, 6.35, 0.43, 4.60, 10), 0.0)], -0.12, 0.05)
        prism(BU, tondo(0.0, 6.35, 0.44, 4.59, 10), -0.1, 0.012)
        for z in (5.0, 5.5, 6.0, 6.4):
            box(FE, -0.42, 0.42, z - 0.012, z + 0.012, 0.0, 0.03)
        box(FE, -0.012, 0.012, 4.6, 6.77, 0.0, 0.03)
        kit.frame[:] = prima


CORTE = [(6.78, DB1), (6.78, -30.62), (0.85, -29.95), (0.85, -28.1)]


def corte():
    """il corpo basso col parapetto bianco fra il braccio e l'abside."""
    lastra(CR, [(6.77, DB1), (6.77, -30.6), (0.86, -29.94), (0.86, -27.0), (2.0, -24.0), (2.0, DB1)], BASE, 4.25)
    lastra(TE, [(6.6, DB1), (6.6, -30.4), (1.0, -29.8), (1.0, -28.0), (2.0, -24.0), (2.0, DB1)], 4.1, 4.28)
    corsa(CR, CORTE, [(0.0, 4.2), (0.0, 5.42)], -0.25)
    corsa(SC, CORTE, [(0.0, 5.40), (0.03, 5.41), (0.03, 5.47), (0.0, 5.49)], -0.28)
    box(CR, 4.1, 5.0, 4.2, 5.0, -27.6, -26.6)
    prima = fianco(True, 6.78)
    x = 23.9
    box(PO, x - 0.5, x + 0.5, 0.2, 2.45, -0.1, 0.035)
    box(SC, x - 0.6, x + 0.6, 2.45, 2.57, -0.1, 0.06)
    box(GI, x - 0.75, x + 0.75, BASE, 0.10, 0.0, 0.62)
    box(GI, x - 0.62, x + 0.62, BASE, 0.25, 0.0, 0.32)
    kit.frame[:] = prima


# ---- campanile a vela ----------------------------------------------------------------------------------------------------
CV = 4.73
VELA = [(1.60, 11.70), (1.585, 12.00), (1.50, 12.38), (1.34, 12.77), (1.12, 13.14), (0.84, 13.46), (0.53, 13.70), (0.24, 13.86), (0.0, 13.95)]


def ogiva(c, r, z0, zs, h, n=7):
    """monofora a sesto acuto."""
    R = (r * r + h * h) / (2 * r)                          # due archi di cerchio col centro all'imposta
    m = [(max(0.0, r - R + math.sqrt(R * R - (h * k / n) ** 2)), zs + h * k / n) for k in range(n + 1)]
    return [(c - r, z0), (c + r, z0)] + [(c + x, z) for x, z in m] + [(c - x, z) for x, z in m[-2::-1]]


def vela():
    d0, d1 = -21.85, -21.20
    dm = (d0 + d1) / 2
    bordo = [(CV - 1.60, 8.3), (CV + 1.60, 8.3)] + [(CV + h, z) for h, z in VELA] + [(CV - h, z) for h, z in VELA[-2::-1]]
    fori = [(ogiva(CV + s * 0.67, 0.40, 9.10, 11.78, 0.84), None) for s in (-1, 1)]
    fori.append(([(CV + 0.29 * math.cos(math.pi * k / 8), 13.06 + 0.27 * math.sin(math.pi * k / 8)) for k in range(16)], None))
    solido(TU, bordo, fori, d0, d1)
    fuori = [(CV + h, z) for h, z in VELA] + [(CV - h, z) for h, z in VELA[-2::-1]]
    nastro(SC, [(CV + (x - CV) * 0.985, 11.7 + (z - 11.7) * 0.985) for x, z in fuori], 0.10, d0 - 0.05, d1 + 0.05)
    dentro = [(CV + (x - CV) * 0.80, 11.70 + (z - 11.70) * 0.80) for x, z in fuori]
    for d in (d1 - 0.01, d0 - 0.05):
        nastro(TU, dentro, 0.07, d, d + 0.06)
        for s in (-1, 1):
            box(TU, *sorted((CV + s * 1.245, CV + s * 1.315)), 9.1, 11.70, d, d + 0.06)
    for a, b in ((-1.64, -1.05), (-0.31, 0.31), (1.05, 1.64)):
        for z0, z1, e in ((11.56, 11.62, 0.03), (11.62, 11.72, 0.07)):
            box(SC if abs(a) > 1 else TU, CV + a - (e if a > -1.6 else 0), CV + b + (e if b < 1.6 else 0), z0, z1, d0 - e, d1 + e)
    c = CV
    tube(FE, (c, 13.9, dm), (c, 14.76, dm), 0.024, seg=6)
    tube(FE, (c - 0.28, 14.44, dm), (c + 0.28, 14.44, dm), 0.022, seg=6)
    for s in (-1, 1):
        for z, r in ((11.42, 0.22), (10.18, 0.25)):
            x = c + s * 0.67
            box(FE, x - 0.44, x + 0.44, z + 0.30, z + 0.36, dm - 0.04, dm + 0.04)
            box(FE, x - 0.28, x + 0.28, z + 0.06, z + 0.15, dm - 0.07, dm + 0.07)
            for q in (-1, 1):
                tube(FE, (x + q * 0.27, z + 0.10, dm), (x + q * 0.30, z - 0.30, dm), 0.022, seg=5)
            box(FE, x + 0.02, x + 0.22, z + 0.36, z + 0.47, dm - 0.06, dm + 0.06)
            lathe(BZ, x, dm, z - 1.55 * r, [(0.0, 1.0 * r), (0.10 * r, 0.96 * r), (0.35 * r, 0.72 * r), (0.9 * r, 0.56 * r), (1.3 * r, 0.52 * r), (1.5 * r, 0.36 * r), (1.62 * r, 0.10 * r)], seg=12)
            tube(BZ, (x, z - 0.4 * r, dm), (x, z - 1.78 * r, dm), 0.018, 0.032, seg=5)


# ---- sagrato -------------------------------------------------------------------------------------------------------------
ALTO = [(-3.55, 0.0), (-3.70, 2.5), (-2.60, 5.55), (-0.85, 6.85), (1.20, 6.85), (3.05, 5.50), (3.90, 2.90), (3.85, 0.0)]
BASSO = [(-9.75, -7.2), (-9.95, 0.0), (-10.35, 2.35), (-9.70, 3.25), (-5.20, 3.20), (-4.75, 4.45), (-3.85, 6.45), (-1.60, 7.95), (1.25, 7.90), (3.45, 6.35), (4.80, 3.30), (5.60, 0.2), (6.85, -11.0), (8.25, -23.5), (8.30, -31.0)]


def sagrato(sol):
    sol(True)
    lastra(GI, [(ALTO[0][0], -0.4)] + ALTO + [(ALTO[-1][0], -0.4)], BASE, 0.0)
    lastra(GI, [(-4.0, -7.2)] + BASSO + [(3.0, -31.0), (3.0, -20.0)], BASE, -0.14)
    wedge(GI, -9.90, -3.60, [(-0.4, BASE), (2.35, BASE), (2.35, -0.139), (0.6, -0.03), (-0.4, -0.03)])   # il piano sale piano verso la sacrestia
    sol(False)
    lastra(GI, [(-1.95, -0.3), (-1.95, 2.45), (2.50, 2.45), (2.50, -0.3)], -0.05, 0.12)
    # cigli: conci più chiari lungo i bordi
    for pl, z, w in ((ALTO, 0.0, 0.26), (BASSO, -0.14, 0.24)):
        for (xa, da), (xb, db) in zip(pl, pl[1:]):
            ln = math.hypot(xb - xa, db - da)
            n = max(1, round(ln / 1.1))
            vx, vd = -(db - da) / ln, (xb - xa) / ln        # verso fuori
            o, nx, nd = 0.015, vx * (w + 0.015), vd * (w + 0.015)
            for k in range(n):
                a, b = (k + 0.012) / n, (k + 0.988) / n
                p = [(xa + (xb - xa) * u + vx * o, da + (db - da) * u + vd * o) for u in (a, b)]
                lastra(CI, [p[0], p[1], (p[1][0] - nx, p[1][1] - nd), (p[0][0] - nx, p[0][1] - nd)][::-1], z - 0.13, z + 0.012)


def figure_nuove(S):
    """testina ricciuta che fa da mensola ai lati del fregio."""
    q = scultura.viso(0.0, -0.01, 0.005, 0.105, 0.0, 0)
    S["smd_testina"] = scultura.scolpisci("smd_testina", q, 0.0045, 1800, 2)
    # i ricci a parte, di pietra annerita: una calotta che lascia libera la fronte e scende sulle tempie
    q = [("u", (0.0, 0.050, -0.030), (0.088, 0.075, 0.075))]
    q += [("u", (0.088 * math.cos(t) * math.cos(h), 0.062 + 0.075 * math.sin(h), -0.012 + 0.080 * math.sin(t) * math.cos(h)), (0.026, 0.026, 0.026))
          for h in (0.10, 0.62, 1.15) for t in (2 * math.pi * (k + 0.5) / 10 for k in range(10))]
    q += [("u", (l * 0.090, z, -0.012), (0.022, 0.026, 0.028)) for l in (-1, 1) for z in (0.025, -0.020)]
    S["smd_ricci"] = scultura.scolpisci("smd_ricci", q, 0.0045, 2200, 2)


def ornato(p):
    """i rilievi del portale restano interi: i raggi sparsi ogni tanto mancano una foglia piccola e i due lati non sarebbero più uguali."""
    h, d = abs(p.x - CP), FILO - p.y
    return TERRA + 0.3 < p.z < TERRA + 4.8 and ((h < 0.86 and -0.176 < d < 0.0) or (h < 1.56 and 0.031 < d < 0.4))


def urti():
    """collisioni: solo le masse, semplici, che non si vedono."""
    visibile, C = kit.add, scultura._COLL

    def solo_urti(mat, v, f):
        o = len(C["v"])
        C["v"].extend((x, y, z + TERRA) for x, y, z in v)
        C["f"].extend([i + o for i in q] for q in f)

    kit.add = solo_urti
    b = BASE
    for q in ((XS, XD, b, ZC, DB1, 0.04), (AX - 4.0, AX + 4.0, ZC, 9.8, -0.42, 0.0), (AX - 2.35, AX + 2.35, 9.8, 12.1, -0.42, 0.0), (XD, 6.46, b, 8.70, DB1, DB0), (-6.60, XS, b, 8.70, DB1, DB0),
              (CV - 1.6, CV + 1.6, 8.6, 9.10, -21.85, -21.2), (CV - 1.6, CV - 1.07, 9.10, 13.0, -21.85, -21.2), (CV + 1.07, CV + 1.6, 9.10, 13.0, -21.85, -21.2), (CV - 0.27, CV + 0.27, 9.10, 13.8, -21.85, -21.2),
              (-1.52, -0.96, b, 4.7, 0.0, 0.09), (0.92, 1.48, b, 4.7, 0.0, 0.09), (-1.95, 2.50, b, 0.12, 0.0, 2.45), (-0.98, 0.98, b, 0.25, 0.0, 0.20), (-7.92, -6.36, b, 0.09, SD, SD + 0.44), (-7.60, -6.36, b, 0.24, SD, SD + 0.14)):
        box(IN, *q)
    lastra(IN, [(SX, SD), (XS, SD), (XS, DB0), (-6.62, DB0), (-9.48, -7.33)][::-1], b, SZ)
    c, r, d0 = AX, 4.25, -24.05
    lastra(IN, [(c + r, DB1)] + [(c + r * math.cos(math.pi * k / 10), d0 - r * math.sin(math.pi * k / 10)) for k in range(11)] + [(c - r, DB1)], b, 8.3)
    lastra(IN, [(6.78, DB1), (6.78, -30.62), (0.85, -29.95), (0.85, -27.0), (2.0, -24.0), (2.0, DB1)], b, 5.45)
    prima = fianco(True, 6.78)
    box(GI, 23.15, 24.65, b, 0.10, 0.0, 0.62)
    box(GI, 23.28, 24.52, b, 0.25, 0.0, 0.32)
    kit.frame[:] = prima
    kit.add = visibile


def main():
    kit.start()
    kit.set_frame((-1.0, FILO), (1.0, FILO))
    sol = scultura.collisioni_inizio()
    diretto = kit.add
    kit.add = lambda mat, v, f: diretto(mat, [(x, y, z + TERRA) for x, y, z in v], f)
    sol(False)
    S = {}
    figure_nuove(S)
    urti()
    sagrato(sol)
    massa()
    cornicione()
    fastigio(S)
    portale(S)
    navata()
    sacrestia()
    crociera()
    abside()
    corte()
    vela()
    kit.add = diretto

    ob = kit.build(ID)
    if "bozza" not in sys.argv:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, tieni=ornato))
    scultura.collisioni_fine(ID + "_collisioni")
    ob["lod1_min"] = 0.26
    ob["lod1_fermi"] = ",".join([IN, OC, TU, TE, GI, BI, MA, BU, TS, CR, PO, CF, FE, BZ] + VETRI)
    img = scultura.pietre_texture("squinzano_md_", 1778, {
        IN: ("rumore", 128, 0.022, 0.0), OC: ("rumore", 128, 0.03, 0.0), RI: ("rumore", 128, 0.10, 0.008), CI: ("rumore", 64, 0.09, 0.0), TU: ("conci", 256, 10, 5, 0.075, 0.82, 0.09), SC: ("rumore", 128, 0.17, 0.014), GR: ("rumore", 128, 0.13, 0.012),
        PL: ("rumore", 128, 0.08, 0.006), FR: ("rumore", 128, 0.11, 0.008), BI: ("rumore", 128, 0.03, 0.0), MA: ("rumore", 128, 0.035, 0.0), CR: ("rumore", 64, 0.05, 0.0), PO: ("rumore", 128, 0.08, 0.004),
        MR: ("rumore", 64, 0.07, 0.0), GI: ("conci", 128, 5, 3, 0.09, 0.84, 0.14), TE: ("rumore", 128, 0.08, 0.008), FE: ("rumore", 64, 0.10, 0.0), CF: ("rumore", 64, 0.06, 0.0), BZ: ("rumore", 64, 0.08, 0.0),
        BU: ("rumore", 64, 0.05, 0.0), CB: ("rumore", 64, 0.04, 0.0), TS: ("rumore", 128, 0.16, 0.016), **{v: ("rumore", 64, 0.14, 0.0) for v in VETRI}})
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
