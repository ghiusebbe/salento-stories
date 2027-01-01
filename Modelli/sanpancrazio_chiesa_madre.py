"""
Chiesa madre dei Santi Pancrazio e Francesco d'Assisi a San Pancrazio Salentino (1860-1872): facciata neoclassica, cupola a maioliche e campanile dietro l'abside.

  blender -b Modelli/sanpancrazio_chiesa_madre.blend --python Modelli/sanpancrazio_chiesa_madre.py [-- bozza]

x a destra della facciata (est), d verso la piazza (d = 0 il muro della campata del portale), z = 0 la piazza.
Misure: Tools/sorgenti/sanpancrazio_chiesa_madre (cinque foto risolte insieme, una dall'aereo, e la pianta OSM). Stimati: fianchi bassi, lato est, base del campanile.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
from kit import ball, box, disc, lathe, prism, tube, wedge  # noqa: E402
from scultura import allarga, anello, chiocciola, corsa, lastra, posa, sagoma, solido, su_faccia, volto  # noqa: E402

ID = "sanpancrazio_chiesa_madre"
FILO = -1.5                                                # y del filo di facciata: il punto del luogo cade 1,5 m dentro la chiesa
LE, IN, GI, CA, TE, PR = "spz_pietra", "spz_intonaco", "spz_zoccolo", "spz_carparo", "spz_lastrico", "spz_patina"
BI, CU, MB, MS, PO, BU = "spz_bianco", "spz_cupola", "spz_maiolica", "spz_maiolica_scura", "spz_bronzo", "spz_buio"
VE, FE, GR, MA, TU, BR, VD, FG, CS, CM = "spz_vetro", "spz_ferro", "spz_gradino", "spz_marmo", "spz_tubo", "spz_campana", "spz_verde", "spz_foglio", "spz_carparo_scuro", "spz_carparo_medio"
kit.COLORS.update({
    LE: (0.84, 0.72, 0.54), IN: (0.76, 0.635, 0.49), GI: (0.855, 0.765, 0.56), CA: (0.80, 0.655, 0.43), CS: (0.60, 0.50, 0.36), CM: (0.70, 0.56, 0.38), TE: (0.60, 0.58, 0.50), PR: (0.56, 0.50, 0.38),
    BI: (0.86, 0.80, 0.68), CU: (0.85, 0.80, 0.64), MB: (0.90, 0.90, 0.85), MS: (0.11, 0.16, 0.15), PO: (0.22, 0.34, 0.29), BU: (0.09, 0.08, 0.08),
    VE: (0.20, 0.23, 0.26), FE: (0.22, 0.23, 0.25), GR: (0.77, 0.73, 0.65), MA: (0.72, 0.73, 0.73), TU: (0.42, 0.37, 0.30), BR: (0.30, 0.30, 0.25), VD: (0.24, 0.36, 0.16), FG: (0.85, 0.85, 0.83),
})
kit.TILE.update({LE: 3.0, IN: 4.0, GI: 4.0, CA: 3.6, CS: 3.6, CM: 3.6, TE: 4.0, PR: 3.0, BI: 4.0, CU: 3.0, MB: 1.5, MS: 1.0, PO: 1.5, BU: 1.0, VE: 1.0, FE: 1.0, GR: 2.4, MA: 1.5, TU: 1.0, BR: 1.0, VD: 1.0, FG: 1.0})
kit.FLAT_SHEETS += (VD, MS)

LX, AV = 10.20, 6.42                                       # filo dei fianchi; fin dove arriva l'avancorpo
DA, DL = 0.72, 0.43                                        # filo delle lesene: avancorpo, ali
SOGLIA = 0.68                                              # pianerottolo davanti al portale
Z0, Z1 = 3.38, 12.0                                        # lesene: dallo zoccolo all'architrave
ZC = 13.82                                                 # cornice senza la gola; con la gola 14,07
NX = 5.25                                                  # mezza navata alta
T0, T1, TW, TS = -17.27, -28.87, -12.50, 12.00             # transetto: davanti, dietro, ovest, est
CD = -23.05                                                # centro della cupola
K0 = -34.75                                                # fondo del coro
S0, SW, SS = -37.88, -10.26, 9.65                          # sagrestie: muro sulla via, ovest, est
ZS, ZO = 6.73, 6.28                                         # cima del muro delle sagrestie, a est e a ovest
TD = -36.70                                                # centro del campanile
BAIE = (-1.30, -6.40, -11.85, T0)                          # campate della navata


def X(s, a, b):
    return (s * a, s * b) if s > 0 else (-b, -a)


def tondo(xc, zs, r, z0, n=12):
    return [(xc - r, z0), (xc + r, z0)] + [(xc + r * math.cos(math.pi * k / n), zs + r * math.sin(math.pi * k / n)) for k in range(n + 1)]


def quadro(a, b, z0, z1):
    return [(a, z0), (b, z0), (b, z1), (a, z1)]


def dentelli(mat, a, b, z0, z1, d0, d1, passo=0.20, pieno=0.55):
    n = max(1, round((b - a) / passo))
    p = (b - a) / n
    for k in range(n):
        c = a + (k + 0.5) * p
        box(mat, c - p * pieno / 2, c + p * pieno / 2, z0, z1, d0, d1)


def finestra_riquadrata(c, z0, z1, w, mat=BI, f=0.20):
    """finestra col riquadro di pietra, la cimasa e il davanzale (foto del muro sulla via)."""
    dentro = quadro(c - w, c + w, z0, z1)
    anello(mat, allarga(dentro, -0.01), allarga(dentro, f), [(0.0, -0.22), (0.0, 0.05), (0.75, 0.07), (0.78, 0.10), (1.0, 0.10), (1.0, -0.05)])
    box(mat, c - w - f - 0.05, c + w + f + 0.05, z1 + f - 0.02, z1 + f + 0.07, -0.05, 0.17)
    box(mat, c - w - f - 0.05, c + w + f + 0.05, z0 - f - 0.05, z0 - f + 0.03, -0.05, 0.16)
    box(VE, c - w - 0.02, c + w + 0.02, z0 - 0.02, z1 + 0.02, -0.22, -0.17)
    box(FE, c - 0.02, c + 0.02, z0, z1, -0.17, -0.14)
    box(FE, c - w, c + w, (z0 + z1) / 2 - 0.015, (z0 + z1) / 2 + 0.015, -0.17, -0.145)


def finestra_arco(c, zs, r, z0, mat):
    """finestra ad arco con la grata a raggi."""
    f = tondo(c, zs, r, z0)
    anello(mat, allarga(f, -0.01), allarga(f, 0.18), [(0.0, -0.30), (0.0, 0.05), (1.0, 0.05), (1.0, -0.05)])
    prism(VE, allarga(f, 0.01), -0.32, -0.26)
    for x in (-r / 3, r / 3):
        box(FE, c + x - 0.02, c + x + 0.02, z0, zs + 0.9 * r, -0.26, -0.235)
    z = z0 + 0.6
    while z < zs + 0.3:
        box(FE, c - r, c + r, z - 0.02, z + 0.02, -0.26, -0.235)
        z += 0.6


def pluviale(x, z1, z0=0.0, mat=TU):
    tube(mat, (x, z0, 0.09), (x, z1, 0.09), 0.055, seg=6)
    for z in (z0 + 0.3 * (z1 - z0), z0 + 0.75 * (z1 - z0), z1 - 0.05):
        tube(mat, (x, z, 0.09), (x, z + 0.08, 0.09), 0.07, seg=6)


# ---- facciata ------------------------------------------------------------------------------------------------------------
LESENE = ((9.27, 10.20, DL, 0.0), (5.48, 6.42, DA, 0.15), (2.89, 3.84, DA, 0.0))           # da x, a x, filo davanti, filo del muro accanto


def capitello(c, d):
    """capitello ionico piatto: due volute, il cuscino a ovoli e l'abaco."""
    for s in (-1, 1):
        x = c + s * 0.50
        disc(LE, x, 11.69, 0.245, d - 0.25, d + 0.05, seg=18)
        chiocciola(LE, x, 11.69, 0.25, d + 0.05, d + 0.12, s=s, giri=1.7, spesso=0.30)
        ball(LE, x, 11.69, d + 0.09, 0.055, seg=6)
    wedge(LE, c - 0.45, c + 0.45, [(d - 0.2, 11.56), (d + 0.03, 11.56), (d + 0.12, 11.72), (d + 0.12, 11.86), (d - 0.2, 11.86)])
    for k in range(7):                                     # ovoli
        ball(LE, c - 0.30 + 0.10 * k, 11.68, d + 0.10, 0.045, seg=5)
    box(LE, c - 0.47, c + 0.47, 11.36, 11.42, d - 0.2, d + 0.04)
    box(LE, c - 0.60, c + 0.60, 11.86, 11.93, d - 0.25, d + 0.10)
    box(LE, c - 0.66, c + 0.66, 11.93, 12.01, d - 0.25, d + 0.15)


def lesene():
    for s in (-1, 1):
        for a, b, d, muro in LESENE:
            x0, x1 = X(s, a, b)
            box(LE, x0, x1, 4.0, 11.6, muro - 0.15, d)
            pl = [(x0, muro - 0.05), (x0, d), (x1, d), (x1, muro - 0.05)]
            corsa(LE, pl, [(0.0, Z0), (0.13, Z0), (0.13, 3.66), (0.09, 3.68), (0.12, 3.75), (0.10, 3.84), (0.05, 3.88), (0.06, 3.95), (0.03, 4.03), (0.0, 4.07)], -0.2)
            capitello((x0 + x1) / 2, d)


def podio_linea():
    """contorno dello zoccolo giallo, da sinistra a destra (le due meta' finiscono sul portale)."""
    return [(3.03, -0.1), (3.03, 0.90), (7.12, 0.90), (7.12, 0.63), (10.94, 0.63), (10.94, -1.35)]


def zoccolo():
    d = podio_linea()
    for pl in ([(-x, y) for x, y in d[::-1]], d):
        corsa(GI, pl, [(0.0, -0.4), (0.0, 0.88), (-0.16, 1.24), (-0.16, 3.20)], -0.75)
        corsa(LE, pl, [(-0.16, 3.14), (-0.10, 3.15), (-0.06, 3.21), (0.03, 3.24), (0.04, 3.34), (-0.02, 3.39), (-0.16, 3.40)], -0.75)
    for s in (-1, 1):
        box(PR, *X(s, 3.35, 10.5), 3.0, 3.39, -1.2, 0.45)
        box(GI, *X(s, 1.70, 3.60), 0.0, 3.30, -0.5, 0.05)
        box(PR, *X(s, 3.1, 10.1), 3.39, 3.66, -0.3, 0.19)        # la fascia annerita fra le basi


def specchio(x0, x1, z0, z1, d, fondo, r=0.13):
    """muro intonacato con lo specchio incassato di un filo, dentro una riga scura."""
    solido(IN, quadro(x0, x1, z0, z1), [(quadro(x0 + r, x1 - r, z0 + r + 0.2, z1 - r - 0.2), d - 0.05)], fondo, d)


def muri():
    """il muro fra le lesene, i riquadri, le ali che girano tonde contro l'avancorpo."""
    solido(IN, quadro(-2.95, 2.95, 6.5, 12.1), [(quadro(-2.70, 2.70, 8.62, 11.56), -0.05)], -0.6, 0.0)
    for s in (-1, 1):
        box(IN, *X(s, 1.3, 2.95), 3.2, 6.52, -0.6, 0.0)
    for a, b, z0, z1 in ((-2.72, 2.72, 11.53, 11.57), (-2.72, 2.72, 8.60, 8.64), (-2.72, -2.68, 8.6, 11.57), (2.68, 2.72, 8.6, 11.57)):
        box(PR, a, b, z0, z1, -0.06, -0.02)
    box(IN, -2.95, 2.95, 8.0, 12.1, -0.9, -0.55)
    for s in (-1, 1):
        x0, x1 = X(s, 3.80, 5.52)
        y0, y1 = X(s, 4.20, 5.12)
        solido(IN, quadro(x0, x1, 3.2, 12.1), [(quadro(y0, y1, 3.98, 11.48), 0.10)], -0.6, 0.15)
        for a, b, z0, z1 in ((y0, y1, 11.45, 11.48), (y0, y1, 3.98, 4.01), (y0, y0 + 0.03, 3.98, 11.48), (y1 - 0.03, y1, 3.98, 11.48)):
            box(PR, a, b, z0, z1, 0.05, 0.13)
        gola = [(6.45 + 0.62 * (1 - math.sin(t)), 0.58 * (1 - math.cos(t))) for t in (math.pi / 2 * k / 6 for k in range(7))]           # il raccordo tondo
        pl = [(6.30, -0.6), (9.35, -0.6), (9.35, 0.0)] + gola + [(6.30, 0.58)]
        lastra(IN, pl if s > 0 else [(-x, d) for x, d in pl[::-1]], 3.3, 12.1)
        box(LE, *X(s, 9.9, LX), 3.3, 12.1, -1.30, 0.1)
        box(LE, *X(s, 9.9, LX + 0.10), 3.38, 4.0, -1.30, 0.1)
    # lapide con la cimasa curva: righe che non si leggono
    c = -8.01
    prism(MA, [(c - 0.48, 4.48), (c + 0.48, 4.48), (c + 0.48, 5.60), (c + 0.56, 5.62), (c + 0.56, 5.72), (c + 0.36, 5.76), (c + 0.2, 5.84), (c - 0.2, 5.84), (c - 0.36, 5.76), (c - 0.56, 5.72), (c - 0.56, 5.62), (c - 0.48, 5.60)], -0.02, 0.05)
    for k in range(7):
        box(TU, c - 0.36 + 0.02 * (k % 3), c + 0.36 - 0.03 * (k % 2), 4.72 + 0.115 * k, 4.735 + 0.115 * k, 0.05, 0.054)


def trabeazione():
    pl = [(-LX, -1.30), (-LX, DL), (-AV, DL), (-AV, DA), (AV, DA), (AV, DL), (LX, DL), (LX, -1.30)]
    corsa(LE, pl, [(-0.02, 12.0), (0.0, 12.0), (0.0, 12.19), (0.03, 12.20), (0.03, 12.40), (0.06, 12.42), (0.12, 12.52), (0.12, 12.60), (0.0, 12.62), (0.0, 13.20), (0.06, 13.24), (0.08, 13.34), (-0.02, 13.34)], -0.9)
    corsa(LE, pl, [(-0.02, 13.33), (0.08, 13.33), (0.08, 13.56), (0.20, 13.58), (0.24, 13.64), (0.50, 13.66), (0.50, ZC), (0.0, ZC + 0.01)], -0.9)
    for (a, b) in zip(pl, pl[1:]):                         # dentelli su ogni faccia
        h, prima = su_faccia(a, b)
        if h > 0.3:
            dentelli(LE, -h - (0.12 if h > 1 else 0.0), h + (0.12 if h > 1 else 0.0), 13.37, 13.55, 0.0, 0.19)
        kit.frame[:] = prima
    for s in (-1, 1):                                      # la gola in cima c'e' solo sulle ali: al centro sale col timpano
        q = [(s * (AV - 0.1), DL), (s * LX, DL), (s * LX, -1.30)]
        corsa(PR, q if s > 0 else q[::-1], [(0.44, ZC), (0.52, ZC), (0.56, 13.90), (0.68, 14.00), (0.68, 14.07), (0.0, 14.10)], -0.9)
        box(PR, *X(s, 5.9, 10.12), 14.0, 15.06, -0.75, 0.05)     # muretto sopra l'ala
        box(TE, *X(s, 5.9, LX), 13.9, 14.10, -1.30, -0.5)


def timpano():
    prism(IN, [(-6.6, ZC - 0.05), (6.6, ZC - 0.05), (0.0, 16.35)], -0.3, 0.60)
    linea = [(-AV - 0.66, 14.07), (0.0, 16.86), (AV + 0.66, 14.07)]
    sagoma(LE, linea, [(-0.93, DA - 0.08), (-0.86, DA - 0.02), (-0.83, DA + 0.06), (-0.58, DA + 0.06), (-0.55, DA + 0.20), (-0.49, DA + 0.24), (-0.47, DA + 0.50), (-0.29, DA + 0.50)], 0.0, -0.1)
    sagoma(PR, linea, [(-0.30, DA + 0.50), (-0.20, DA + 0.55), (-0.06, DA + 0.67), (0.0, DA + 0.67)], 0.0, -0.1)
    m = (16.86 - 14.07) / (AV + 0.66)
    n = 34
    for s in (-1, 1):
        for k in range(n):                                 # dentelli che salgono
            x = 0.12 + 5.05 * (k + 0.5) / n
            z = 16.86 - m * x - 0.81
            a, b = X(s, x - 0.042, x + 0.042)
            g = -m * s * 0.042
            prism(LE, [(a, z - g), (b, z + g), (b, z + g + 0.20), (a, z - g + 0.20)], DA, DA + 0.17)


def attico():
    """il muro grezzo dietro il timpano, a gradoni, con la cornicetta; in cima il mucchio di pietre e la croce."""
    box(CA, -6.05, 6.05, 13.5, 16.28, -0.95, 0.0)
    pl = [(0.0, -0.95), (-6.05, -0.95), (-6.05, 0.0), (6.05, 0.0), (6.05, -0.95), (0.0, -0.95)]
    corsa(PR, pl, [(0.0, 16.10), (0.08, 16.14), (0.14, 16.26), (0.30, 16.32), (0.30, 16.41), (0.0, 16.44)], -0.3)
    box(PR, -6.05, 6.05, 16.40, 16.93, -0.95, 0.0)
    box(PR, -3.06, 3.06, 16.90, 17.43, -0.95, 0.0)
    rng = random.Random(1872)
    for k in range(34):
        r = 0.68 * math.sqrt(rng.random())
        t = rng.uniform(0, 6.28)
        q = rng.uniform(0.08, 0.15)
        ball(CA, r * math.cos(t), 17.45 + 0.40 * (1 - r / 0.70), -0.45 + 0.55 * r * math.sin(t), q, seg=5)
    for x0, z0, x1, z1 in ((0.0, 17.5, 0.0, 19.30), (-0.50, 18.95, 0.50, 18.95)):
        tube(FE, (x0, z0, -0.45), (x1, z1, -0.45), 0.032, seg=6)
    for x, z in ((0.0, 19.36), (-0.55, 18.95), (0.55, 18.95)):
        for a, b in ((0.055, 0.0), (-0.055, 0.0), (0.0, 0.055), (0.0, -0.055)):
            ball(FE, x + a, z + b, -0.45, 0.04, seg=5)


def portale():
    w, zt = 1.19, 6.40
    dentro = [(-w, SOGLIA), (-w, zt), (w, zt), (w, SOGLIA)]
    for s in (-1, 1):                                      # stipiti e architrave a fasce
        for a, b, d in ((w, 1.36, 0.10), (1.36, 1.56, 0.15), (1.56, 1.72, 0.22)):
            box(LE, *X(s, a, b), SOGLIA, zt + (b - w), -0.62, d)
            box(LE, *sorted((0.0, s * b)), zt + a - w - 0.005, zt + b - w, -0.62, d)
        # mensola a voluta sotto la cornice
        a, b = X(s, 1.78, 2.04)
        box(LE, *X(s, 1.72, 2.08), 6.2, 7.34, -0.1, 0.06)
        wedge(LE, a, b, [(0.0, 6.38), (0.12, 6.36), (0.16, 6.46), (0.12, 6.60), (0.17, 6.95), (0.34, 7.20), (0.38, 7.34), (0.0, 7.34)])
        for q in (-1, 1):
            tube(LE, ((a + b) / 2 - 0.13, 7.22 if q > 0 else 6.47, 0.27 if q > 0 else 0.09), ((a + b) / 2 + 0.13, 7.22 if q > 0 else 6.47, 0.27 if q > 0 else 0.09), 0.12 if q > 0 else 0.09, seg=10)
        ball(LE, (a + b) / 2, 6.28, 0.08, 0.09, seg=6)
    box(LE, -1.75, 1.75, 6.90, 7.34, -0.1, 0.13)           # fregio
    box(LE, -1.80, 1.80, 6.90, 6.96, -0.1, 0.19)
    for z0, z1, x, d in ((7.34, 7.40, 2.02, 0.44), (7.40, 7.46, 2.08, 0.52), (7.46, 7.60, 2.18, 0.68)):
        box(LE, -x, x, z0, z1, -0.1, d)
    prism(IN, [(-2.0, 7.58), (2.0, 7.58), (0.0, 8.38)], -0.1, 0.34)
    sagoma(LE, [(-2.26, 7.60), (0.0, 8.52), (2.26, 7.60)], [(-0.21, 0.44), (-0.15, 0.56), (-0.12, 0.66), (-0.02, 0.70), (0.0, 0.70)], 0.0, -0.1)
    # porta di bronzo: sopraluce a formelle, grande arco a cavallo delle due ante, riquadri ai lati
    D = -0.32
    box(PO, -w - 0.03, w + 0.03, SOGLIA - 0.05, zt + 0.03, D - 0.1, D)
    box(GR, -1.5, 1.5, SOGLIA - 0.1, SOGLIA + 0.02, -0.6, 0.12)
    for z in (5.72, 5.80):
        box(PO, -w, w, z, z + 0.04, D, D + 0.06)
    for s in (-1, 1):
        box(PO, *X(s, 0.08, w - 0.08), 5.92, 6.32, D, D + 0.03)
        box(PO, *X(s, 0.14, w - 0.14), 5.98, 6.26, D + 0.03, D + 0.05)
        box(PO, *X(s, w - 0.05, w), SOGLIA, zt, D, D + 0.05)
        for k in range(6):                                 # riquadri della fascia esterna
            z = SOGLIA + 0.10 + k * 0.82
            box(PO, *X(s, 0.72, w - 0.08), z, z + 0.74, D, D + 0.025)
            box(PO, *X(s, 0.77, w - 0.13), z + 0.05, z + 0.69, D + 0.025, D + 0.045)
        box(PO, *X(s, 0.05, 0.58), SOGLIA + 0.10, SOGLIA + 1.0, D, D + 0.03)
        box(PO, *X(s, 0.10, 0.53), SOGLIA + 0.15, SOGLIA + 0.95, D + 0.03, D + 0.05)
        ball(FE, s * 0.10, 1.85, D + 0.08, 0.035, seg=6)
    f = [(0.60 * math.cos(math.pi * k / 16), 4.92 + 0.60 * math.sin(math.pi * k / 16)) for k in range(17)]
    sagoma(PO, [(-0.60, SOGLIA + 1.1), (-0.60, 4.92)] + f[::-1][1:-1] + [(0.60, 4.92), (0.60, SOGLIA + 1.1)], [(-0.0, D + 0.05), (0.07, D + 0.05)], 0.0, D - 0.02)
    prism(PO, [(-0.54, SOGLIA + 1.15), (0.54, SOGLIA + 1.15)] + [(0.54 * math.cos(math.pi * k / 12), 4.92 + 0.54 * math.sin(math.pi * k / 12)) for k in range(13)], D, D + 0.02)
    for x, z, r in ((-0.27, 4.2, 0.17), (0.27, 4.2, 0.17), (-0.27, 3.1, 0.17), (0.27, 3.1, 0.17)):
        scultura.tornito(PO, x, z, [(r, D + 0.02), (r, D + 0.045), (r - 0.03, D + 0.045), (r - 0.03, D + 0.02)], 14)
        ball(PO, x, z, D + 0.02, 0.07, seg=6)
    box(BU, -0.01, 0.01, SOGLIA, 5.72, D, D + 0.055)


# ---- davanti -------------------------------------------------------------------------------------------------------------
def gradinata(sol):
    """pianerottolo e quattro gradini che si allargano, e le due rampe dietro le vasche."""
    sol(True)
    n, alz = 5, SOGLIA / 5
    for i in range(n):
        x, d = 4.73 + 0.39 * i, 2.65 + 0.34 * i
        y = 4.73 + 0.39 * i - 0.55
        pl = [(-y, 0.0), (-y, 2.0), (-x, d), (x, d), (y, 2.0), (y, 0.0)]
        lastra(GR, pl[::-1], -0.4, SOGLIA - alz * i)
    for s in (-1, 1):
        pts = [(4.1, SOGLIA), (10.4, 0.02), (10.4, -0.4), (4.1, -0.4)]
        prism(GR, [(s * x, z) for x, z in pts][::-s], 0.3, 2.06)
    sol(False)
    for s in (-1, 1):                                      # ringhiere della rampa
        q = lambda x: SOGLIA - (x - 4.1) * (SOGLIA - 0.02) / 6.3
        for x in (4.45, 7.3, 10.2):
            tube(FE, (s * x, q(x) - 0.1, 1.96), (s * x, q(x) + 0.92, 1.96), 0.026, seg=6)
        tube(FE, (s * 4.45, q(4.45) + 0.92, 1.96), (s * 10.2, q(10.2) + 0.92, 1.96), 0.026, seg=6)
        tube(FE, (s * 4.45, q(4.45) + 0.92, 1.96), (s * 4.45, SOGLIA + 0.9, 2.5), 0.026, seg=6)
        tube(FE, (s * 4.45, SOGLIA - 0.1, 2.5), (s * 4.45, SOGLIA + 0.9, 2.5), 0.026, seg=6)


def foglia(x, d, z, t, h, w):
    """fogliolina a due facce."""
    c, s = math.cos(t), math.sin(t)
    a, b, e = kit.P(x - s * w, z, d + c * w), kit.P(x + s * w, z, d - c * w), kit.P(x + c * h * 0.8, z + 0.5 * h, d + s * h * 0.8)
    kit.add(VD, [a, b, e, a, b, e], [[0, 1, 2], [5, 4, 3]])


def cespuglio(x, d, z, rx, rz, rd, n, rng):
    ball(VD, x, z, d, min(rx, rz, rd) * 0.80, seg=7)
    for k in range(n):
        u, t = rng.uniform(-0.9, 1.0), rng.uniform(0, 2 * math.pi)
        q = math.sqrt(1 - u * u) if abs(u) < 1 else 0
        r = rng.uniform(0.74, 0.90)
        foglia(x + rx * r * q * math.cos(t), d + rd * r * q * math.sin(t), z + rz * r * u, t + rng.uniform(-0.6, 0.6), rng.uniform(0.11, 0.18), 0.050)


def vasche():
    """le due vasche di pietra con gli arbusti, il totem e il cartello."""
    rng = random.Random(41)
    for s in (-1, 1):
        a, b = X(s, 5.70, 9.02)
        for x0, x1, d0, d1 in ((a, b, 2.14, 2.24), (a, b, 2.86, 2.96), (a, a + 0.1, 2.14, 2.96), (b - 0.1, b, 2.14, 2.96)):
            box(GR, x0, x1, -0.3, 0.52, d0, d1)
        box(TE, a + 0.05, b - 0.05, 0.0, 0.42, 2.2, 2.9)
        box(MA, *X(s, 5.72, 6.35), 0.5, 0.86, 2.25, 2.80)
        box(GR, a - 0.04, b + 0.04, -0.3, 0.06, 2.10, 3.0)
    for x, h, r in ((-8.55, 1.45, 0.48), (-7.75, 1.50, 0.50), (-6.75, 1.85, 0.62)):
        for q in (-1, 0, 1):
            tube(TU, (x + 0.05 * q, 0.35, 2.55), (x + 0.24 * q, h - 0.25, 2.55 + 0.1 * q), 0.03, 0.02, seg=5)
        cespuglio(x, 2.55, h, r, 0.44, 0.45, 340, rng)
    for k in range(5):
        x = 6.85 + 0.50 * k
        tube(TU, (x, 0.35, 2.55), (x + 0.05, 0.85, 2.55), 0.035, seg=5)
        cespuglio(x, 2.55, 1.38, 0.50, 0.62, 0.52, 420, rng)
    # totem informativo senza scritte leggibili, e il cartellino
    tube(FE, (2.10, SOGLIA, 1.9), (2.10, 1.60, 1.9), 0.03, seg=6)
    lathe(FE, 2.10, 1.9, SOGLIA, [(0.0, 0.14), (0.05, 0.13), (0.07, 0.04)], seg=8)
    box(FE, 1.80, 2.40, 1.55, 2.80, 1.87, 1.93)
    box(FG, 1.85, 2.35, 1.90, 2.75, 1.93, 1.935)
    box(FG, 1.85, 2.35, 1.60, 1.84, 1.93, 1.935)
    box(CA, 1.97, 2.23, 2.30, 2.50, 1.935, 1.94)
    tube(FE, (9.55, 0.0, 3.05), (9.55, 2.0, 3.05), 0.028, seg=6)
    box(FE, 9.30, 9.80, 1.95, 2.30, 3.03, 3.07)
    box(FG, 9.33, 9.77, 1.98, 2.27, 3.07, 3.075)


# ---- corpo della chiesa --------------------------------------------------------------------------------------------------
def navata():
    for s in (-1, 1):
        # cappelle laterali basse, intonacate
        prima = volto(s * 10.12, 0.0, s * math.pi / 2)     # qui x = -s*d: s=1 (est) da sinistra a destra va verso il fondo
        y = lambda d: -s * d
        a, b = sorted((y(-1.25), y(T0 - 0.1)))
        c = [y((BAIE[k] + BAIE[k + 1]) / 2) for k in range(3)]
        solido(BI, quadro(a, b, -0.4, 9.30), [(quadro(q - 1.0, q + 1.0, 6.82, 7.88), None) for q in c], -0.5, 0.0)
        for q in c:
            anello(BI, quadro(q - 0.99, q + 0.99, 6.83, 7.87), quadro(q - 1.10, q + 1.10, 6.72, 7.98), [(0.0, -0.3), (0.0, 0.04), (1.0, 0.04), (1.0, -0.05)])
            box(VE, q - 1.02, q + 1.02, 6.80, 7.90, -0.30, -0.25)
            for k in (-1, 0, 1):
                box(FE, q + k * 0.5 - 0.02, q + k * 0.5 + 0.02, 6.82, 7.88, -0.25, -0.22)
        box(BI, a, b, -0.4, 0.95, -0.1, 0.06)
        box(PR, a, b, 6.44, 6.56, -0.1, 0.08)
        for z0, z1, e in ((9.18, 9.26, 0.05), (9.26, 9.36, 0.12), (9.36, 9.47, 0.19)):
            box(BI if e < 0.15 else PR, a, b, z0, z1, -0.45, e)
        for d in BAIE[1:3]:
            pluviale(y(d), 9.2, 0.25)
        kit.frame[:] = prima
        box(TE, *X(s, NX - 0.1, 9.75), 8.9, 9.14, T0 - 0.1, -1.25)
        for d in BAIE[1:3]:
            box(TE, *X(s, NX, 9.7), 9.10, 9.20, d - 0.10, d + 0.10)
            pts = [(NX - 0.05, 9.1), (7.55, 9.1), (7.50, 9.9), (7.1, 10.9), (6.5, 11.9), (5.85, 12.7), (NX - 0.05, 13.1)]         # sperone curvo
            prism(CA, [(s * x, z) for x, z in pts][::s], d - 0.36, d + 0.36)
        # muro alto con le finestre ad arco viste da dentro
        prima = volto(s * NX, 0.0, s * math.pi / 2)
        a, b = sorted((y(-0.9), y(T0 - 0.1)))
        solido(BI, quadro(a, b, 8.9, 16.30), [(tondo(q, 13.35, 0.85, 11.9), None) for q in c], -0.45, 0.0)
        for q in c:
            finestra_arco(q, 13.35, 0.85, 11.9, BI)
        for z0, z1, e in ((15.95, 16.05, 0.05), (16.05, 16.20, 0.14), (16.20, 16.40, 0.08)):
            box(PR if z1 > 16.3 else BI, a, b, z0, z1, -0.35, e)
        kit.frame[:] = prima
    box(TE, -NX + 0.3, NX - 0.3, 15.9, 16.22, T0 - 0.2, -0.9)
    for d in BAIE[1:3]:
        box(TE, -NX + 0.3, NX - 0.3, 16.20, 16.27, d - 0.07, d + 0.07)


def transetto():
    zg = 14.92                                             # il muro gira alla stessa quota su tutti i lati; il tetto sta mezzo metro sotto
    for s, x in ((-1, TW), (1, TS)):                       # lati corti, con la finestra alta
        prima = volto(x, CD, s * math.pi / 2)
        h = (T0 - T1) / 2
        arco = tondo(0.0, 10.98, 0.95, 9.5)
        solido(CS, quadro(-h, h, -0.4, zg), [(arco, None)], -0.6, 0.0)
        finestra_arco(0.0, 10.98, 0.95, 9.5, CS)
        box(CS, -h - 0.05, h + 0.05, -0.4, 1.25, -0.2, 0.07)
        box(PR, -h - 0.07, h + 0.07, zg - 0.02, zg + 0.16, -0.45, 0.07)
        kit.frame[:] = prima
    for s in (-1, 1):                                      # lati lunghi: davanti liscio, dietro con gli arconi ciechi
        fine = TS if s > 0 else -TW
        a, b = X(s, 4.8, fine)
        box(CS, a, b, -0.4, zg, T0 - 0.6, T0)
        box(PR, a, b, zg - 0.02, zg + 0.16, T0 - 0.45, T0 + 0.07)
        box(CS, *X(s, 10.15, fine + 0.04), -0.4, 1.25, T0 - 0.2, T0 + 0.07)
        prima = volto(0.0, T1, math.pi)                    # il muro dietro: x si specchia
        r = tondo(-s * 7.40, 8.30, 2.20, 6.5, 16)
        solido(CS, quadro(-b, -a, -0.4, zg), [(r, None)], -0.6, 0.0)
        prism(CM, allarga(r, 0.01), -0.5, -0.20)
        scultura.arco(CS, -s * 7.40, 8.30, 2.42, 2.42, 0.22, -0.05, 0.03, 16)
        box(PR, -b, -a, zg - 0.02, zg + 0.16, -0.45, 0.07)
        kit.frame[:] = prima
        q = [(9.0, 14.2), (11.75, 14.2), (11.75, 15.95), (10.50, 15.95), (9.95, 15.25)]        # lo sperone obliquo che spunta sopra il muro davanti
        prism(CS, [(s * x, z) for x, z in q][::s], T0 - 1.0, T0 - 0.04)
    wedge(TE, TW + 0.3, TS - 0.3, [(T1 + 0.3, 14.2), (T0 - 0.3, 14.2), (T0 - 0.3, 14.35), (CD, 14.65), (T1 + 0.3, 14.35)])


def ottagono(a):
    r = a / math.cos(math.pi / 8)
    return [(r * math.cos(math.pi / 8 + math.pi * k / 4), CD + r * math.sin(math.pi / 8 + math.pi * k / 4)) for k in range(8)]


def pezza(mat, sup, q, n=4):
    """quadrilatero (o triangolo, con due angoli uguali) appoggiato su una superficie curva: q = quattro punti nei suoi parametri."""
    v = []
    for j in range(n + 1):
        for i in range(n + 1):
            a, b = i / n, j / n
            v.append(sup(*[(1 - b) * ((1 - a) * q[0][k] + a * q[1][k]) + b * ((1 - a) * q[3][k] + a * q[2][k]) for k in (0, 1)]))
    f = []
    for j in range(n):
        for i in range(n):
            g = [j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i]
            if len({tuple(round(c, 5) for c in v[k]) for k in g}) == 4:
                f.append(g)
            else:
                t = []
                for k in g:
                    if all(math.dist(v[k], v[m]) > 1e-5 for m in t):
                        t.append(k)
                if len(t) == 3:
                    f.append(t)
    # verso: la faccia guarda in su e in fuori
    a, b, c = (v[k] for k in f[len(f) // 2][:3])
    nz = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    kit.add(mat, v, f if nz > 0 else [g[::-1] for g in f])


def cupola():
    """tamburo ottagonale, gradoni ad anello, calotta a rete di maioliche bianche e scure, cupolino chiaro."""
    lastra(LE, ottagono(6.0), 14.0, 17.45)
    p = ottagono(6.0)
    for i in range(8):
        h, prima = su_faccia(p[(i + 1) % 8], p[i])
        for s in (-1, 1):
            box(LE, *X(s, h - 0.50, h + 0.03), 14.5, 17.3, -0.1, 0.07)
        box(LE, -h, h, 14.6, 15.1, -0.1, 0.06)
        kit.frame[:] = prima
    for a, z0, z1 in ((6.10, 17.26, 17.38), (6.22, 17.38, 17.58), (6.12, 17.58, 17.66)):
        lastra(CU, ottagono(a), z0, z1)
    lathe(CU, 0.0, CD, 17.64, [(0.0, 5.78), (0.20, 5.76), (0.23, 5.32), (0.43, 5.30), (0.46, 4.86), (0.65, 4.84), (0.68, 4.40), (0.86, 4.38), (0.89, 3.95), (1.06, 3.92), (1.10, 3.62)], seg=48)
    R, zb, kz, w = 3.64, 18.72, 2.30, 3.80
    alto = lambda r: zb + kz * (math.sqrt(1 - (r / w) ** 2) - math.sqrt(1 - (R / w) ** 2))
    lathe(MB, 0.0, CD, 0.0, [(alto(R - k * (R - 1.0) / 8), R - k * (R - 1.0) / 8) for k in range(9)], seg=48)

    def sup(t, r):
        return kit.P(r * math.cos(t), alto(r) + 0.018, CD + r * math.sin(t))

    g = math.radians(1)
    for k in range(8):                                     # otto volte lo stesso disegno, contato sulle ortofoto
        c = k * math.pi / 4
        for s in (-1, 1):
            pezza(MS, sup, [(c + s * 3.6 * g, 2.70), (c + s * 11.5 * g, 3.42), (c + s * 20.6 * g, 2.86), (c + s * 14.5 * g, 2.22)])
        pezza(MS, sup, [(c - 8.0 * g, 3.50), (c + 8.0 * g, 3.50), (c, 2.88), (c, 2.88)])
        pezza(MS, sup, [(c, 2.52), (c + 10.5 * g, 2.05), (c, 1.66), (c - 10.5 * g, 2.05)])
    z = alto(1.18)
    lathe(CU, 0.0, CD, z - 0.05, [(0.0, 1.26), (0.10, 1.26), (0.14, 1.17)] + [(0.14 + 0.98 * math.sin(t), 1.17 * math.cos(t)) for t in (math.pi / 2 * k / 7 for k in range(1, 8))], seg=28)


def coro():
    W, zt = 4.97, 14.86
    for s in (-1, 1):                                      # fianchi e fondo
        box(CS, *X(s, W - 0.6, W), -0.4, zt, K0, T1 + 0.3)
        box(PR, *X(s, W - 0.5, W + 0.06), zt - 0.02, zt + 0.14, K0 - 0.06, T1 + 0.2)
    box(CS, -W, W, -0.4, zt, K0, K0 + 0.6)
    box(PR, -W - 0.05, W + 0.05, zt - 0.02, zt + 0.14, K0 - 0.06, K0 + 0.45)
    box(TE, -W + 0.3, W - 0.3, zt - 0.5, zt - 0.25, K0 + 0.3, T1)
    # la torretta della scala, allo spigolo verso est
    box(CS, 2.80, W + 0.02, zt - 0.5, 16.95, K0 - 0.02, K0 + 2.05)
    box(PR, 2.76, W + 0.06, 16.93, 17.05, K0 - 0.06, K0 + 2.09)
    wedge(CS, W - 0.5, W + 0.02, [(K0 + 2.0, zt), (K0 + 3.1, zt), (K0 + 2.6, zt + 0.28), (K0 + 2.25, zt + 0.62), (K0 + 2.0, zt + 1.0)])
    prima = volto(0.0, K0, math.pi)
    box(BU, -3.68, -3.16, 15.85, 16.43, -0.02, 0.035)
    box(CS, -3.74, -3.10, 15.78, 15.85, -0.02, 0.06)
    kit.frame[:] = prima


def sagrestie():
    """i due corpi bassi dietro: muro di conci sulla via, finestre riquadrate, pluviali. Quello a ovest e' un po' piu' basso."""
    prima = volto(0.0, S0, math.pi)                        # sulla via: x si specchia (l'est e' a sinistra)
    for a, b, zt, dz, fin, tubi in ((-SS, -1.9, ZS, 0.0, (-7.28, -3.12), (-8.72, -4.49)), (1.9, -SW, ZO, -0.45, (3.50, 7.62), (4.95, 9.55))):
        solido(CS, quadro(a, b, -0.4, zt), [(quadro(c - 0.53, c + 0.53, 4.24 + dz, 5.08 + dz), None) for c in fin], -0.5, 0.0)
        for c in fin:
            finestra_riquadrata(c, 4.24 + dz, 5.08 + dz, 0.53)
        box(PR, a - 0.04, b + 0.04, zt - 0.02, zt + 0.12, -0.40, 0.05)
        box(CS, a - 0.05, b, -0.4, 0.93, -0.1, 0.07)
        for x in tubi:
            box(PR, x - 0.15, x + 0.15, 0.9, zt - 0.4, -0.02, 0.012)
            pluviale(x, zt - 0.45)
    kit.frame[:] = prima
    for s, x, zt, dz in ((-1, SW, ZO, -0.45), (1, SS, ZS, 0.0)):       # fianchi
        box(TE, *X(s, 0.0, abs(x) - 0.3), zt - 0.5, zt - 0.25, S0 + 0.3, T1)
        prima = volto(x, 0.0, s * math.pi / 2)
        a, b = sorted((-s * (T1 + 0.05), -s * S0))
        m = (a + b) / 2
        solido(CS, quadro(a, b, -0.4, zt), [(quadro(m + q * 2.1 - 0.53, m + q * 2.1 + 0.53, 4.24 + dz, 5.08 + dz), None) for q in (-1, 1)], -0.5, 0.0)
        for q in (-1, 1):
            finestra_riquadrata(m + q * 2.1, 4.24 + dz, 5.08 + dz, 0.53)
        box(PR, a, b, zt - 0.02, zt + 0.12, -0.40, 0.05)
        box(CS, a, b, -0.4, 0.93, -0.1, 0.07)
        kit.frame[:] = prima


# ---- campanile -----------------------------------------------------------------------------------------------------------
def giro(h):
    return [(0.0, TD - h), (-h, TD - h), (-h, TD + h), (h, TD + h), (h, TD - h), (0.0, TD - h)]


def cornice_mensole(h, z, n=12):
    """cordone, fila di mensole e lastra che sporge: la stessa a ogni piano. z = quota di sopra."""
    corsa(CA, giro(h), [(0.0, z - 0.56), (0.06, z - 0.55), (0.08, z - 0.47), (0.03, z - 0.43), (0.03, z - 0.20), (0.0, z - 0.18)], -0.3)
    corsa(LE, giro(h), [(0.02, z - 0.20), (0.20, z - 0.19), (0.22, z - 0.12), (0.28, z - 0.06), (0.28, z), (0.0, z + 0.03)], -0.5)
    for k in range(4):
        a = k * math.pi / 2
        prima = volto(h * math.sin(a), TD + h * math.cos(a), a)
        m = h + 0.10
        for i in range(n):
            c = -m + 2 * m * (i + 0.5) / n
            wedge(LE, c - 0.09, c + 0.09, [(0.0, z - 0.42), (0.09, z - 0.42), (0.15, z - 0.34), (0.19, z - 0.28), (0.19, z - 0.19), (0.0, z - 0.19)])
        kit.frame[:] = prima


def lati(h):
    for k in range(4):
        a = k * math.pi / 2
        prima = volto(h * math.sin(a), TD + h * math.cos(a), a)
        yield k                                            # 0 verso la chiesa, 1 est, 2 sulla via, 3 ovest
        kit.frame[:] = prima


def campanile():
    H = 2.0
    for k in lati(H):                                      # base, quasi tutta dentro le sagrestie
        fori = [quadro(-1.02, -0.24, 3.84, 4.60), quadro(-0.82, -0.44, 1.92, 2.28)] if k == 2 else []
        solido(CS, quadro(-H, H, -0.4, 5.10), [(f, None) for f in fori], -0.5, 0.0)
        for f in fori:
            box(VE, f[0][0] - 0.02, f[1][0] + 0.02, f[0][1] - 0.02, f[2][1] + 0.02, -0.19, -0.14)
    corsa(CS, giro(H), [(0.0, -0.4), (0.09, -0.4), (0.09, 0.72), (0.0, 0.76)], -0.3)
    corsa(CA, giro(H), [(0.0, 4.98), (0.08, 5.00), (0.20, 5.07), (0.26, 5.20), (0.25, 5.34), (0.18, 5.46), (0.06, 5.52), (0.0, 5.80)], -0.5)      # il toro
    for k in lati(H):                                      # primo piano: nicchia ad arco profonda, dentro un riquadro che sporge
        nic, fuori = tondo(0.0, 9.83, 0.54, 6.95), tondo(0.0, 9.83, 0.80, 6.33)
        solido(CA, quadro(-H, H, 5.05, 11.5), [(nic, None)], -1.1, 0.0)
        prism(CS, allarga(nic, 0.01), -1.08, -0.95)
        anello(CA, allarga(nic, -0.005), fuori, [(0.0, -0.10), (0.0, 0.05), (1.0, 0.05), (1.0, -0.05)])
    cornice_mensole(H, 11.95)
    box(CA, -H, H, 11.4, 12.0, TD - H, TD + H)
    corsa(CA, giro(H), [(0.04, 11.9), (0.04, 12.22), (0.0, 12.27)], -0.4)
    for k in lati(H):                                      # secondo piano: arco cieco
        f = tondo(0.0, 16.28, 0.72, 12.58)
        solido(CA, quadro(-H, H, 11.9, 17.8), [(f, None)], -0.5, 0.0)
        prism(CA, allarga(f, 0.01), -0.4, -0.13)
        anello(CA, allarga(f, -0.005), allarga(f, 0.20), [(0.0, -0.13), (0.0, 0.03), (1.0, 0.03), (1.0, -0.05)])
    cornice_mensole(H, 18.25)
    box(CA, -H, H, 17.7, 18.3, TD - H, TD + H)
    corsa(CA, giro(1.97), [(0.0, 18.2), (0.0, 19.08), (-0.08, 19.16)], -0.4)
    C = 1.86                                               # la cella, piu' stretta: dentro e' in ombra
    box(CS, -1.5, 1.5, 18.3, 19.7, TD - 1.5, TD + 1.5)
    box(BU, -1.4, 1.4, 24.1, 24.5, TD - 1.4, TD + 1.4)
    for k in lati(C):
        f = tondo(0.0, 22.18, 0.65, 19.85)
        solido(CA, quadro(-C, C, 18.5, 24.5), [(f, None)], -0.50, 0.0)
        solido(BU, quadro(-C + 0.5, C - 0.5, 19.6, 24.2), [(allarga(f, 0.02), None)], -0.54, -0.49)
        anello(CA, allarga(f, 0.30), allarga(f, 0.44), [(0.0, -0.05), (0.0, 0.05), (1.0, 0.08), (1.0, -0.05)])
        for s in (-1, 1):
            box(CA, *X(s, C - 0.27, C), 19.1, 24.45, -0.05, 0.06)      # lesena allo spigolo, marcapiano all'imposta
            box(LE, *X(s, 1.09, C + 0.02), 22.22, 22.34, -0.05, 0.09)
        box(LE, -0.75, 0.75, 19.77, 19.86, -0.5, 0.05)
    cornice_mensole(C + 0.02, 25.0, 12)
    box(CA, -C, C, 24.4, 25.05, TD - C, TD + C)
    for k in lati(C):                                      # campane, una per vano, e la trave
        r = 0.46 if k % 2 else 0.40
        lathe(BR, 0.0, -0.42, 20.35, [(0.0, r), (0.06, r * 0.97), (0.40, r * 0.68), (0.68, r * 0.56), (0.80, r * 0.35), (0.84, 0.0)], seg=14)
        tube(TU, (-0.75, 21.28, -0.42), (0.75, 21.28, -0.42), 0.06, seg=6)
    cupolino()


def cupolino():
    """attico e cupoletta a quattro spicchi con la stessa rete di maioliche; in cima il santo."""
    q = 1.68
    box(PR, -q, q, 25.0, 25.82, TD - q, TD + q)
    corsa(LE, giro(q - 0.02), [(0.0, 25.78), (0.06, 25.82), (0.10, 25.96), (0.0, 26.02)], -0.4)
    prof = [(1.48, 25.98), (1.43, 26.32), (1.29, 26.78), (1.05, 27.18), (0.72, 27.49), (0.38, 27.67), (0.16, 27.73)]
    v = [kit.P(a * r, z, TD + b * r) for r, z in prof for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    n = len(prof)
    kit.add(MB, v, [[3, 2, 1, 0], [4 * n - 4, 4 * n - 3, 4 * n - 2, 4 * n - 1]] + [[4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i] for j in range(n - 1) for i in range(4)])
    for k in range(4):
        cs, sn = math.cos(k * math.pi / 2), math.sin(k * math.pi / 2)

        def sup(u, t):
            j = min(int(t * (n - 1)), n - 2)
            e = t * (n - 1) - j
            r, z = (prof[j][i] * (1 - e) + prof[j + 1][i] * e for i in (0, 1))
            x, d = u * r, r + 0.02
            return kit.P(x * cs + d * sn, z + 0.012, TD - x * sn + d * cs)

        for s in (-1, 1):
            pezza(MS, sup, [(0.0, 0.50), (s * 0.90, 0.78), (s * 0.90, 0.96), (0.0, 0.96)], 6)
            pezza(MS, sup, [(s * 0.17, 0.36), (s * 0.60, 0.05), (s * 0.95, 0.05), (s * 0.95, 0.66)], 6)
        pezza(MS, sup, [(-0.40, 0.05), (0.40, 0.05), (0.0, 0.27), (0.0, 0.27)], 6)
    lathe(LE, 0.0, TD, 27.68, [(0.0, 0.26), (0.08, 0.26), (0.10, 0.19), (0.20, 0.19), (0.22, 0.24), (0.27, 0.24)], seg=8)
    prima = volto(0.0, TD, 0.0)
    scultura.santi()
    posa(LE, scultura.leggera("ritto_palma", 700), 0.0, 27.93, 0.0, 0.62)
    kit.frame[:] = prima


def urti():
    """collisioni: solo le masse, semplici, che non si vedono."""
    visibile, C = kit.add, scultura._COLL

    def solo_urti(mat, v, f):
        o = len(C["v"])
        C["v"].extend(tuple(p) for p in v)
        C["f"].extend([i + o for i in q] for q in f)

    kit.add = solo_urti
    b = -0.4
    for s in (-1, 1):
        box(CA, *X(s, 3.03, 7.12), b, 3.3, -1.3, 0.90)
        box(CA, *X(s, 7.12, 10.94), b, 3.3, -1.35, 0.63)
        box(CA, *X(s, 1.3, 3.05), b, 6.4, -1.0, 0.05)
        box(CA, *X(s, 5.66, 9.06), b, 0.52, 2.1, 3.0)
    box(CA, -1.3, 1.3, b, 6.4, -1.0, -0.3)
    box(CA, -LX, LX, 3.3, 14.1, -1.3, 0.2)
    box(CA, -AV, AV, 3.3, 14.0, -1.0, DA)
    prism(CA, [(-7.1, 14.0), (7.1, 14.0), (0.0, 16.86)], -0.95, 1.3)
    box(CA, -6.05, 6.05, 14.0, 16.93, -0.95, 0.0)
    box(CA, -10.12, 10.12, b, 9.3, T0, -1.2)
    box(CA, -NX, NX, 9.0, 16.3, T0, -0.9)
    box(CA, TW, TS, b, 15.05, T1, T0)
    lastra(CA, ottagono(6.1), 14.5, 17.5)
    lathe(CA, 0.0, CD, 17.6, [(0.0, 5.7), (1.1, 3.7), (2.6, 1.2), (3.75, 0.3)], seg=10)
    box(CA, -4.92, 4.92, b, 15.0, K0, T1)
    box(CA, 0.0, SS, b, ZS + 0.1, S0, T1)
    box(CA, SW, 0.0, b, ZO + 0.1, S0, T1)
    box(CA, 2.8, 4.97, 14.9, 17.05, K0, K0 + 2.05)
    box(CA, -2.05, 2.05, b, 18.25, TD - 2.05, TD + 2.05)
    box(CA, -1.84, 1.84, 18.25, 26.0, TD - 1.84, TD + 1.84)
    box(CA, -1.1, 1.1, 26.0, 27.6, TD - 1.1, TD + 1.1)
    kit.add = visibile


def main():
    kit.start()
    kit.set_frame((-1.0, FILO), (1.0, FILO))
    sol = scultura.collisioni_inizio()
    sol(False)
    urti()
    gradinata(sol)
    zoccolo()
    muri()
    lesene()
    trabeazione()
    timpano()
    attico()
    portale()
    vasche()
    navata()
    transetto()
    cupola()
    coro()
    sagrestie()
    campanile()

    ob = kit.build(ID)
    if "bozza" not in sys.argv:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob))
    scultura.collisioni_fine(ID + "_collisioni")
    ob["lod1_min"] = 0.25
    ob["lod1_fermi"] = ",".join((IN, GI, CA, CS, CM, TE, BI, MB, MS, VE, BU, GR))
    img = scultura.pietre_texture("sanpancrazio_cm_", 1872, {
        LE: ("conci", 256, 10, 4, 0.045, 0.94, 0.05), IN: ("rumore", 256, 0.035, 0.002), GI: ("rumore", 128, 0.022, 0.0), CA: ("conci", 256, 12, 5, 0.05, 1.10, 0.05), CS: ("conci", 256, 12, 5, 0.08, 1.25, 0.07), CM: ("conci", 128, 12, 5, 0.06, 1.15, 0.06),
        TE: ("conci", 128, 8, 8, 0.05, 0.92, 0.05), PR: ("rumore", 128, 0.09, 0.006), BI: ("rumore", 128, 0.03, 0.002), CU: ("rumore", 128, 0.035, 0.002),
        MB: ("rumore", 64, 0.025, 0.0), MS: ("rumore", 64, 0.16, 0.0), PO: ("rumore", 128, 0.10, 0.0), BU: ("rumore", 64, 0.05, 0.0), VE: ("rumore", 64, 0.08, 0.0),
        FE: ("rumore", 64, 0.06, 0.0), GR: ("conci", 128, 4, 2, 0.05, 0.90, 0.08), MA: ("rumore", 64, 0.03, 0.0), TU: ("rumore", 64, 0.05, 0.0), BR: ("rumore", 64, 0.10, 0.0),
        VD: ("rumore", 64, 0.22, 0.0), FG: ("rumore", 64, 0.02, 0.0)})
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
