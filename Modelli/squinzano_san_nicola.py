"""
Chiesa madre di San Nicola a Squinzano, con il campanile (1590-1612; campanile finito nel 1668; facciata allargata ai primi dell'Ottocento).

  blender -b Modelli/squinzano_san_nicola.blend --python Modelli/squinzano_san_nicola.py [-- bozza]

x a destra della facciata, d verso la piazza (d = 0 il filo del muro), z = 0 il piano del sagrato, che sta TERRA metri sopra la via.
Misure: Tools/sorgenti/squinzano_san_nicola (tre foto incrociate, pianta OSM, altezze della Carta Tecnica). I due capi della facciata sono smussati.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
from kit import ball, box, disc, half_disc, lathe, prism, slab, tube, wedge  # noqa: E402
from scultura import anello, chiocciola, corsa, curva, lastra, muro_forato, muro_tondo, nastro, posa, su_faccia, tornito, volto  # noqa: E402

ID = "squinzano_san_nicola"
TERRA = 0.78
FILO = -1.5                                                # y del filo di facciata: il punto del luogo cade 1,5 m dentro la chiesa
M, ME, LE, FL, INT = "sqn_muro", "sqn_membri", "sqn_leccese", "sqn_figure", "sqn_intonaco"
PO, BU, VE, FE, MA, BR = "sqn_porta", "sqn_buio", "sqn_vetro", "sqn_ferro", "sqn_marmo", "sqn_bronzo"
TE, CU, GI, NI, TU, SC, ER = "sqn_tetto", "sqn_cupola", "sqn_gradino", "sqn_nicchia", "sqn_tubo", "sqn_scritte", "sqn_erba"
kit.COLORS.update({
    M: (0.79, 0.67, 0.47), ME: (0.78, 0.66, 0.47), LE: (0.85, 0.76, 0.59), FL: (0.83, 0.74, 0.575), INT: (0.86, 0.74, 0.50), PO: (0.33, 0.16, 0.12),
    BU: (0.09, 0.08, 0.08), VE: (0.21, 0.24, 0.27), FE: (0.44, 0.45, 0.47), MA: (0.90, 0.91, 0.91), BR: (0.17, 0.14, 0.12), TE: (0.77, 0.72, 0.60),
    CU: (0.78, 0.65, 0.42), GI: (0.70, 0.67, 0.60), NI: (0.42, 0.23, 0.13), TU: (0.80, 0.80, 0.78), SC: (0.86, 0.80, 0.68), ER: (0.38, 0.42, 0.20),
})
kit.TILE.update({M: 3.6, ME: 2.4, LE: 2.0, FL: 1.5, INT: 3.0, PO: 1.5, BU: 1.0, VE: 1.0, FE: 1.0, MA: 1.5, BR: 1.0, TE: 3.0, CU: 3.0, GI: 2.0, NI: 1.5, TU: 1.0, ER: 1.0})
kit.FLAT_SHEETS += (SC,)

LX = 10.53                                                 # filo dei fianchi
PIA, PIB = (8.46, 0.0), (10.40, -1.20)                     # lo smusso: da qui a qui (specchiato a sinistra)
_n = (0.526, 0.8505)
CAPO = (9.56, -0.68)                                       # dove comincia la lesena dello smusso
SP = 0.25                                                  # sporgenza delle lesene giganti
LESF = (-5.2, -9.8, -14.4)                                 # lesene dei fianchi (d dell'asse)
T0, T1 = -18.8, -28.5                                      # transetto, da e a


def X(s, a, b):
    return (s * a, s * b) if s > 0 else (-b, -a)


def perimetro(risalti=True):
    """la pianta da un capo all'altro (x, d), da sinistra a destra, coi risalti delle lesene."""
    p = []
    if risalti:
        p += [(3.53, 0.0), (3.53, SP), (4.47, SP), (4.47, 0.0), (7.52, 0.0), (7.52, SP), (8.46, SP), PIA, CAPO,
              (CAPO[0] + SP * _n[0], CAPO[1] + SP * _n[1]), (LX, -0.99)]
        for c in LESF:
            p += [(LX, c + 0.32), (LX + 0.12, c + 0.32), (LX + 0.12, c - 0.32), (LX, c - 0.32)]
    else:
        p += [PIA, (LX, -1.28)]
    p.append((LX, T0))
    return [(-x, d) for x, d in reversed(p)] + p


def ovali(mat, x0, x1, z0, z1, d, quanti, a=0.385, b=0.505):
    """pilastro quadrato con dentro una colonna tonda: ogni ovale è una finestra da cui spunta il fusto, a filo al centro e profondo ai lati."""
    passo, c, r = (z1 - z0) / quanti, (x0 + x1) / 2, (x1 - x0) / 2
    a, b = min(a, r - 0.07), min(b, passo / 2 - 0.035)
    fondo = lambda x: d - 0.012 - (r - math.sqrt(r * r - x * x))
    e = a + 0.02
    for i in range(quanti):
        zc = z0 + (i + 0.5) * passo
        foro = [(c + a * math.cos(2 * math.pi * k / 24), zc + b * math.sin(2 * math.pi * k / 24)) for k in range(24)]
        muro_forato(mat, x0, x1, z0 + i * passo, z0 + (i + 1) * passo, foro, fondo(e) - 0.02, d)
    xs = [r * math.sin(math.asin(e / r) * (k / 6 - 1)) for k in range(13)]
    lastra(mat, [(c + x, fondo(x)) for x in xs] + [(c + e, d - 0.45), (c - e, d - 0.45)], z0, z1)


def blocco_fregio(c, z, d, k=1.0):
    """il riquadro scolpito del fregio sopra ogni lesena: quattro riccioli, un nodo e due foglie (k piccolo: riccioli semplici, è in cima al campanile)."""
    for s in (-1, 1):
        for g, r in ((1, 0.15), (-1, 0.13)):
            chiocciola(ME, c + s * 0.22 * k, z + g * 0.105 * k, r * k, d, d + 0.075, s=s * g, giri=1.3 if k > 0.8 else 0.7, spesso=0.42)
        nastro(ME, curva([(c + s * 0.36 * k, z - 0.20 * k), (c + s * 0.40 * k, z), (c + s * 0.34 * k, z + 0.21 * k)]), 0.06 * k, d, d + 0.06)
        nastro(ME, [(c, z - 0.20 * k), (c + s * 0.10 * k, z), (c, z + 0.20 * k)], 0.05 * k, d, d + 0.06)
    ball(ME, c, z, d + 0.03, 0.065 * k, seg=8)


def fiore(mat, x, z, d, r, giro=0.0):
    ball(mat, x, z, d + 0.35 * r, 0.32 * r, seg=6)
    for k in range(5):
        t = giro + 2 * math.pi * k / 5
        ball(mat, x + 0.60 * r * math.cos(t), z + 0.60 * r * math.sin(t), d + 0.10 * r, 0.42 * r, seg=6)


def lesena_gigante(S, c, w, d, s):
    """dado, sei ovali, collarino e capitello composito, nel piano di lavoro corrente."""
    a, b = c - w / 2, c + w / 2
    box(M, a, b, 0.0, 0.50, d - 0.6, d)
    box(M, a - 0.07, b + 0.07, 0.0, 0.32, d - 0.4, d + 0.08)
    wedge(M, a - 0.07, b + 0.07, [(d - 0.4, 0.32), (d + 0.08, 0.32), (d, 0.44), (d - 0.4, 0.44)])
    ovali(M, a, b, 0.50, 7.16, d, 6)
    box(M, a, b, 7.16, 8.32, d - 0.4, d)
    box(ME, a - 0.05, b + 0.05, 7.17, 7.26, d - 0.3, d + 0.06)
    posa(ME, S["capitello_lesena"], c, 7.55, d - 0.02, 0.60, s, 0.51)
    # mazzetto di foglie sotto il capitello
    for q in (-1, 1):
        chiocciola(ME, c + q * 0.13, 7.50, 0.11, d, d + 0.07, s=-q, giri=1.2, spesso=0.45)
        tube(ME, (c, 7.32, d + 0.02), (c + q * 0.24, 7.62, d + 0.03), 0.03, 0.06, seg=5)
    ball(ME, c, 7.42, d + 0.03, 0.075, seg=6)
    blocco_fregio(c, 8.92, d + 0.02)


ARCHITRAVE = [(0.0, 8.30), (0.035, 8.30), (0.035, 8.42), (0.07, 8.42), (0.07, 8.52), (0.15, 8.60), (0.15, 8.65), (0.0, 8.67)]
CORNICE = [(0.0, 9.14), (0.05, 9.14), (0.07, 9.20), (0.15, 9.25), (0.17, 9.31), (0.25, 9.33), (0.27, 9.39), (0.47, 9.42), (0.47, 9.49), (0.55, 9.56), (0.55, 9.61), (0.0, 9.64)]


# ---- facciata: ordine basso ----------------------------------------------------------------------------------------------
def ordine_basso(D, S):
    for s in (-1, 1):
        # campata laterale: porta e rosone
        c = s * 6.05
        a, b = X(s, 4.40, 7.60)
        box(M, a, c - 0.605, 0.0, 3.0, -0.9, 0.0)
        box(M, c + 0.605, b, 0.0, 3.0, -0.9, 0.0)
        box(M, a, b, 3.0, 4.70, -0.9, 0.0)
        muro_tondo(M, s * 6.0, 6.20, 1.00, a, b, 4.70, 8.32, -0.9, 0.0, 20)
        porta_laterale(c)
        rosone(s * 6.0, 6.20)
        lesena_gigante(S, s * 4.0, 0.94, SP, s)
        lesena_gigante(S, s * 7.99, 0.94, SP, s)
        # smusso con la lesena d'angolo: lì il muro scende fino alla via
        h, prima = su_faccia(PIA, PIB, s)
        box(M, -h, h, -TERRA, 8.32, -0.8, 0.0)
        box(M, *X(s, 0.10, h + 0.02), -TERRA, 0.02, -0.3, SP + 0.07)
        lesena_gigante(S, s * (h - 0.47), 0.94, SP, s)
        box(M, *X(s, -h, 0.10), -TERRA, 0.10, -0.3, 0.06)
        kit.frame[:] = prima
        # riempie dietro lo spigolo
        box(M, *X(s, 8.3, LX), -TERRA, 8.32, -3.0, -1.35)
        # campata centrale
        box(M, *X(s, 1.13, 3.60), 0.0, 4.66, -0.9, 0.0)
        box(M, *X(s, 1.90, 3.60), 4.66, 7.90, -0.9, 0.0)
        box(M, *X(s, 3.50, 4.45), 0.0, 8.32, -0.9, 0.0)
        box(M, *X(s, 7.5, 8.5), 0.0, 8.32, -0.9, 0.0)
        box(INT, *X(s, 0.36, 1.90), 5.72, 7.90, -0.9, -0.18)
    box(M, -1.90, 1.90, 4.66, 5.72, -0.9, 0.0)
    box(M, -3.60, 3.60, 7.90, 8.32, -0.9, 0.0)
    box(INT, -0.36, 0.36, 5.72, 6.30, -0.9, -0.18)
    pl = perimetro()
    corsa(ME, pl, ARCHITRAVE, -0.5)
    corsa(M, pl, [(0.0, 8.60), (0.0, 9.20)], -0.5)
    corsa(ME, pl, CORNICE, -0.6)
    portale(D, S)
    lapidi()


def porta_laterale(c):
    battenti(c, 0.605, 0.20, 3.0, -0.35, 2, 4)
    box(LE, c - 0.75, c + 0.75, 0.0, 0.20, -0.5, 0.10)
    for q in (-1, 1):
        box(LE, *sorted((c + q * 0.605, c + q * 0.80)), 0.0, 3.20, -0.45, 0.06)
        box(LE, *sorted((c + q * 0.80, c + q * 1.0)), 0.0, 3.40, -0.1, 0.10)
        # mensola a voluta
        m = c + q * 1.18
        wedge(LE, m - 0.10, m + 0.10, [(0.0, 3.02), (0.09, 3.00), (0.13, 3.10), (0.12, 3.22), (0.20, 3.40), (0.30, 3.52), (0.31, 3.66), (0.0, 3.66)])
        for k in (-1, 1):
            box(LE, m + k * 0.055 - 0.02, m + k * 0.055 + 0.02, 3.12, 3.60, 0.1, 0.17)
        ball(LE, m, 3.03, 0.08, 0.06, seg=6)
        box(LE, m - 0.13, m + 0.13, 3.60, 3.68, 0.0, 0.34)
    box(LE, c - 0.80, c + 0.80, 3.0, 3.20, -0.45, 0.06)
    box(LE, c - 1.0, c + 1.0, 3.20, 3.40, -0.1, 0.10)
    box(LE, c - 1.08, c + 1.08, 3.40, 3.66, -0.1, 0.07)
    for z0, z1, w, sp in ((3.66, 3.72, 1.36, 0.36), (3.72, 3.80, 1.42, 0.42), (3.80, 3.88, 1.50, 0.50)):
        box(LE, c - w, c + w, z0, z1, -0.1, sp)
    wedge(LE, c - 1.46, c + 1.46, [(0.0, 3.88), (0.46, 3.88), (0.0, 4.02)])


def battenti(c, w, z0, z1, d, colonne, righe):
    """portone a due ante con le specchiature."""
    box(PO, c - w - 0.05, c + w + 0.05, z0 - 0.05, z1 + 0.05, d - 0.1, d)
    zoc = z0 + 0.10 * (z1 - z0)
    n = 4 if colonne > 2 else 2
    for i in range(n):
        x0, x1 = c - w + 2 * w * i / n, c - w + 2 * w * (i + 1) / n
        for j in range(righe):
            a, b = zoc + (z1 - zoc) * j / righe, zoc + (z1 - zoc) * (j + 1) / righe
            box(PO, x0 + 0.06, x1 - 0.06, a + 0.06, b - 0.06, d, d + 0.03)
            box(PO, x0 + 0.11, x1 - 0.11, a + 0.11, b - 0.11, d + 0.03, d + 0.055)
        box(PO, x0 + 0.02, x1 - 0.02, z0 + 0.02, zoc - 0.02, d, d + 0.04)
    box(BU, c - 0.012, c + 0.012, z0, z1, d, d + 0.035)


def rosone(x, z):
    """rosone rotondo: cornice a gole, giro di foglie, corona di fiori nella gola, vetrata a otto spicchi."""
    tornito(LE, x, z, [(1.36, 0.0), (1.36, 0.08), (1.30, 0.13), (1.22, 0.14), (1.16, 0.10), (1.09, 0.13), (1.05, 0.09), (0.98, -0.02), (0.88, -0.06), (0.82, 0.0), (0.76, -0.02), (0.72, -0.14), (0.72, -0.45), (1.02, -0.45), (1.02, 0.0)], 40)
    for k in range(40):                                    # foglioline del giro esterno
        t = 2 * math.pi * (k + 0.5) / 40
        c, s = math.cos(t), math.sin(t)
        tube(FL, (x + 1.14 * c, z + 1.14 * s, 0.105), (x + 1.27 * c, z + 1.27 * s, 0.12), 0.045, 0.035, seg=6)
    for k in range(14):
        t = 2 * math.pi * k / 14
        fiore(FL, x + 0.93 * math.cos(t), z + 0.93 * math.sin(t), -0.02, 0.135, t)
        t += math.pi / 14
        ball(FL, x + 0.93 * math.cos(t), z + 0.93 * math.sin(t), 0.0, 0.055, seg=5)
    disc(VE, x, z, 0.76, -0.42, -0.36, seg=28)
    disc(FE, x, z, 0.13, -0.36, -0.33, seg=12)
    for k in range(8):
        t = math.pi * k / 4 + math.pi / 8
        tube(FE, (x + 0.12 * math.cos(t), z + 0.12 * math.sin(t), -0.35), (x + 0.74 * math.cos(t), z + 0.74 * math.sin(t), -0.35), 0.016, seg=4)


def lapidi():
    """le due lapidi di marmo coi medaglioni di bronzo ai lati del portale."""
    c = -2.70
    prism(MA, [(c - 0.24, 2.22), (c - 0.12, 2.22), (c - 0.10, 2.28), (c + 0.10, 2.28), (c + 0.12, 2.22), (c + 0.24, 2.22), (c + 0.26, 2.85), (c + 0.33, 2.88), (c + 0.32, 3.16), (c + 0.20, 3.24),
               (c + 0.10, 3.32), (c - 0.10, 3.32), (c - 0.20, 3.24), (c - 0.32, 3.16), (c - 0.33, 2.88), (c - 0.26, 2.85)], 0.0, 0.04)
    disc(BR, c, 3.05, 0.17, 0.04, 0.065, seg=20)
    box(MA, c - 0.72, c - 0.05, 2.08, 2.18, 0.0, 0.025)
    box(MA, c + 0.05, c + 0.70, 2.08, 2.18, 0.0, 0.025)
    box(MA, c - 0.32, c + 0.32, 1.93, 2.02, 0.0, 0.025)
    c = 2.72
    prism(MA, [(c - 0.33, 2.11), (c - 0.24, 2.11), (c - 0.22, 2.16), (c + 0.22, 2.16), (c + 0.24, 2.11), (c + 0.33, 2.11), (c + 0.28, 2.28), (c + 0.27, 2.50), (c + 0.33, 2.80), (c + 0.33, 3.05), (c + 0.29, 3.20),
               (c + 0.32, 3.28), (c + 0.15, 3.29), (c, 3.34), (c - 0.15, 3.29), (c - 0.32, 3.28), (c - 0.29, 3.20), (c - 0.33, 3.05), (c - 0.33, 2.80), (c - 0.27, 2.50), (c - 0.28, 2.28)], 0.0, 0.04)
    tornito(BR, c, 2.93, [(0.185, 0.035), (0.185, 0.048), (0.165, 0.048), (0.165, 0.035)], 20)
    disc(BR, c, 2.93, 0.105, 0.04, 0.06, seg=16)


# ---- portale -------------------------------------------------------------------------------------------------------------
def san_nicola():
    """San Nicola vescovo, alto 1,13: mitra, piviale, la mano che benedice e il pastorale."""
    q = [("t", (0, 0.0, 0), (0, 0.45, 0.0), 0.20, 0.155), ("t", (0, 0.42, 0), (0, 0.78, 0.0), 0.155, 0.15), ("u", (0, 0.77, 0.0), (0.185, 0.09, 0.11)),
         ("c", (-0.16, 0.76, 0.02), (-0.21, 0.58, 0.07), 0.055, 0.050), ("c", (-0.21, 0.58, 0.07), (-0.21, 0.72, 0.19), 0.045, 0.032), ("u", (-0.21, 0.76, 0.20), (0.030, 0.045, 0.025)),
         ("c", (0.16, 0.76, 0.02), (0.20, 0.58, 0.08), 0.055, 0.050), ("c", (0.20, 0.58, 0.08), (0.09, 0.64, 0.17), 0.045, 0.032), ("u", (0.07, 0.65, 0.18), (0.04, 0.035, 0.03)),
         ("c", (0.09, 0.66, 0.19), (-0.02, 0.0, 0.19), 0.011, 0.011),
         ("t", (0, 0.99, 0.02), (0, 1.03, 0.02), 0.080, 0.090), ("t", (0, 1.03, 0.02), (0, 1.14, 0.02), 0.085, 0.012)]
    for x0, x1, r in ((-0.13, -0.16, 0.022), (-0.06, -0.08, 0.018), (0.02, 0.03, 0.020), (0.10, 0.13, 0.022)):      # pieghe
        q.append(("c", (x0, 0.55, 0.13), (x1, 0.03, 0.15), r, r * 1.4))
    for l in (-1, 1):                                      # bordi del piviale
        q.append(("c", (l * 0.10, 0.80, 0.11), (l * 0.17, 0.12, 0.12), 0.028, 0.035))
    q += scultura.viso(0, 0.93, 0.03, 0.078, 0.07)
    return scultura.scolpisci("san_nicola_sqn", q, 0.0085, 3600, 2)


def tralcio(x0, x1, z, h, d, onde):
    """tralcio di vite ondulato coi riccioli, le foglie e i grappoli."""
    n = onde * 8
    nastro(FL, [(x0 + (x1 - x0) * i / n, z + 0.30 * h * math.sin(math.pi * onde * i / n)) for i in range(n + 1)], 0.035, d, d + 0.05)
    for i in range(onde):
        c, s = x0 + (x1 - x0) * (i + 0.5) / onde, 1 if i % 2 else -1
        chiocciola(FL, c, z + s * 0.10 * h, 0.36 * h, d, d + 0.065, s=s, giri=1.4, spesso=0.34)
        fiore(FL, c, z + s * 0.10 * h, d + 0.03, 0.13 * h)
        e = x0 + (x1 - x0) * i / onde
        for k in range(3):
            t = -s * math.pi / 2 + (k - 1) * 0.8
            tube(FL, (e, z, d + 0.02), (e + 0.33 * h * math.cos(t), z + 0.40 * h * math.sin(t), d + 0.03), 0.015, 0.045, seg=5)


def portale(D, S):
    battenti(0.0, 1.13, 0.20, 4.66, -0.42, 4, 6)
    box(LE, -1.30, 1.30, 0.0, 0.20, -0.6, 0.12)
    for s in (-1, 1):
        box(LE, *X(s, 1.13, 1.27), 0.0, 4.80, -0.5, 0.12)
        box(LE, *X(s, 1.17, 1.22), 0.25, 4.72, 0.12, 0.15)
        # piedistallo col girale
        box(LE, *X(s, 1.10, 2.02), 0.0, 0.22, 0.0, 0.62)
        wedge(LE, *X(s, 1.14, 1.98), [(0.0, 0.22), (0.58, 0.22), (0.50, 0.38), (0.0, 0.38)])
        box(LE, *X(s, 1.20, 1.60), 0.38, 1.26, 0.0, 0.48)
        box(LE, *X(s, 1.60, 1.94), 0.38, 1.26, 0.0, 0.26)
        for k, z in ((1, 0.68), (-1, 0.94)):
            chiocciola(FL, s * 1.33, z, 0.09, 0.48, 0.52, s=k, giri=1.3, spesso=0.4)
            chiocciola(FL, s * 1.47, z, 0.09, 0.48, 0.52, s=-k, giri=1.3, spesso=0.4)
        for z0, z1, e in ((1.26, 1.33, 0.05), (1.33, 1.41, 0.10)):
            box(LE, *X(s, 1.20 - e, 1.60 + e), z0, z1, 0.0, 0.48 + e)
            box(LE, *X(s, 1.60, 1.94 + e), z0, z1, 0.0, 0.26 + e)
        # colonna: terzo basso scolpito, anello, fusto liscio, capitello
        x, d, r = s * 1.40, 0.27, 0.125
        lathe(LE, x, d, 1.41, [(0.0, 0.18), (0.05, 0.185), (0.09, 0.15), (0.13, 0.165), (0.18, r)], seg=14)
        lathe(FL, x, d, 1.59, [(0.0, r), (1.10, r), (1.12, r * 1.25), (1.20, r * 1.25), (1.22, r)], seg=14)
        for j in range(9):
            for k in range(5):
                t = math.pi * (k + 0.5 * (j % 2)) / 5
                ball(FL, x + r * math.cos(t), 1.68 + 0.115 * j, d + r * math.sin(t), 0.042, seg=5)
        lathe(LE, x, d, 2.81, [(0.0, r), (1.66, 0.9 * r)], seg=16)
        posa(FL, D["capitello"], x, 4.44, d, 0.60)
        box(LE, x - 0.18, x + 0.18, 4.70, 4.74, d - 0.18, d + 0.18)
        # parasta esterna tutta scolpita
        box(LE, *X(s, 1.56, 1.92), 1.41, 4.72, 0.0, 0.12)
        for k in range(22):
            z = 1.55 + 0.135 * k
            for q in (-1, 1):
                tube(FL, (s * 1.74, z, 0.12), (s * 1.74 + q * 0.13, z + 0.10, 0.13), 0.018, 0.05, seg=5)
            ball(FL, s * 1.74, z + 0.05, 0.13, 0.035, seg=5)
        posa(FL, D["capitello"], s * 1.74, 4.46, 0.06, 0.50, kz=0.55)
        # trabeazione: risalto sopra la colonna
        for z0, z1, e in ((4.72, 4.86, 0.0), (4.86, 4.96, 0.03), (4.96, 5.04, 0.07)):
            box(LE, *X(s, 1.20 - e, 1.60 + e), z0, z1, 0.0, 0.44 + e)
            box(LE, *X(s, 1.60, 1.95 + e), z0, z1, 0.0, 0.20 + e)
        box(LE, *X(s, 1.22, 1.58), 5.04, 5.40, 0.0, 0.43)
        box(LE, *X(s, 1.58, 1.93), 5.04, 5.40, 0.0, 0.19)
        posa(FL, D["nudo"], s * 1.40, 5.06, 0.45, 0.29, s)
        posa(FL, D["nudo"], s * 1.76, 5.06, 0.21, 0.29, -s)
        # obelisco e vaso
        box(LE, *X(s, 1.28, 1.58), 5.74, 6.06, 0.10, 0.40)
        box(LE, *X(s, 1.25, 1.61), 6.06, 6.12, 0.07, 0.43)
        v = [kit.P(s * 1.43 + a * r1, zz, 0.25 + b * r1) for zz, r1 in ((6.12, 0.115), (7.02, 0.035)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        kit.add(LE, v + [kit.P(s * 1.43, 7.09, 0.25)], [[3, 2, 1, 0]] + [[i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i] for i in range(4)] + [[4 + i, 4 + (i + 1) % 4, 8] for i in range(4)])
        lathe(LE, s * 1.86, 0.20, 5.74, [(0.0, 0.15), (0.08, 0.15), (0.10, 0.08), (0.20, 0.07), (0.24, 0.11), (0.33, 0.175), (0.43, 0.19), (0.53, 0.165), (0.61, 0.08), (0.64, 0.09), (0.72, 0.07), (0.78, 0.01)], seg=14)
        for k in range(8):
            t = 2 * math.pi * k / 8
            ball(FL, s * 1.86 + 0.17 * math.cos(t), 6.16, 0.20 + 0.17 * math.sin(t), 0.045, seg=5)
        # voluta a doppio ricciolo, con la foglia e il fiore
        dorso = curva([(s * 1.22, 6.12), (s * 1.24, 6.38), (s * 1.10, 6.62), (s * 0.84, 6.76), (s * 0.58, 6.76), (s * 0.44, 6.64)], 4)
        nastro(LE, dorso, 0.085, -0.18, 0.20)
        prism(LE, ([(s * 1.22, 6.06)] + dorso[::3] + [(s * 0.50, 6.50), (s * 0.60, 6.06)])[::-s], -0.18, 0.06)
        chiocciola(LE, s * 1.17, 6.17, 0.11, 0.0, 0.21, s=s, giri=1.3, spesso=0.4)
        chiocciola(LE, s * 0.52, 6.17, 0.13, 0.0, 0.21, s=-s, giri=1.3, spesso=0.4)
        nastro(LE, curva([(s * 0.62, 6.60), (s * 0.70, 6.40), (s * 0.60, 6.24)]), 0.07, 0.0, 0.17)
        fiore(FL, s * 0.92, 6.42, 0.07, 0.10)
        for k in range(7):
            t = 0.2 + 0.85 * k
            tube(FL, (s * 0.92 + 0.08 * math.cos(t), 6.42 + 0.08 * math.sin(t), 0.07), (s * 0.92 + 0.21 * math.cos(t), 6.42 + 0.20 * math.sin(t), 0.09), 0.025, 0.05, seg=5)
        for k in range(7):                                 # dentelli del dorso
            p = dorso[3 + 2 * k]
            ball(LE, *p, 0.20, 0.022, seg=5)
        # pilastrino della nicchia, coi capitelli e la trabeazione che arriva all'architrave
        box(LE, *X(s, 0.40, 0.66), 6.30, 7.52, -0.18, -0.06)
        box(LE, *X(s, 0.45, 0.61), 6.42, 7.44, -0.06, -0.04)
        for z0, z1, e in ((7.52, 7.58, 0.03), (7.58, 7.66, 0.06), (7.66, 7.80, 0.03), (7.80, 7.86, 0.07), (7.86, 7.93, 0.12)):
            box(LE, *X(s, 0.40 - e * 0.3, 0.66 + e), z0, z1, -0.18, -0.06 + e)
        for k in range(3):
            box(LE, *X(s, 0.42 + 0.08 * k, 0.47 + 0.08 * k), 7.60, 7.66, -0.06, 0.02)
    # fascia, fregio col tralcio, dentelli, cornice
    box(LE, -1.27, 1.27, 4.66, 4.86, -0.5, 0.14)
    box(LE, -1.22, 1.22, 4.86, 4.96, 0.0, 0.18)
    box(LE, -1.22, 1.22, 4.96, 5.04, 0.0, 0.22)
    for k in range(17):
        chiocciola(FL, -1.12 + 0.14 * k, 4.76, 0.055, 0.14, 0.165, s=1 if k % 2 else -1, giri=1.1, spesso=0.45)
    box(LE, -1.24, 1.24, 5.04, 5.40, 0.0, 0.16)
    tralcio(-1.15, 1.15, 5.22, 0.32, 0.16, 9)
    for s in (-1, 1):
        posa(FL, D["nudo"], s * 0.42, 5.07, 0.18, 0.26, s)
    posa(FL, scultura.santi()["testina"], 0.0, 4.98, 0.22, 0.48)
    pl = [(-1.98, 0.0), (-1.98, 0.20), (-1.62, 0.20), (-1.62, 0.44), (-1.18, 0.44), (-1.18, 0.17), (1.18, 0.17), (1.18, 0.44), (1.62, 0.44), (1.62, 0.20), (1.98, 0.20), (1.98, 0.0)]
    corsa(LE, pl, [(0.0, 5.38), (0.03, 5.38), (0.03, 5.44), (0.05, 5.44), (0.05, 5.52), (0.14, 5.54), (0.14, 5.61), (0.20, 5.67), (0.20, 5.72), (0.0, 5.74)], -0.16)
    for x0, x1, d in ((-1.16, 1.16, 0.22), (1.20, 1.60, 0.49), (-1.60, -1.20, 0.49), (1.66, 1.98, 0.25), (-1.98, -1.66, 0.25)):
        n = max(3, round((x1 - x0) / 0.105))
        for i in range(n):
            x = x0 + (x1 - x0) * (i + 0.5) / n
            box(LE, x - 0.03, x + 0.03, 5.45, 5.52, d - 0.05, d + 0.05)
    # zoccolo con la data e nicchia con la statua
    box(LE, -1.25, 1.25, 5.74, 6.06, -0.2, 0.05)
    box(LE, -0.42, 0.42, 5.98, 6.30, -0.2, 0.14)
    box(LE, -0.36, 0.36, 6.04, 6.24, 0.14, 0.155)
    kit.inscription("1612", -0.24, 0.24, 6.14, 0.13, 0.165, mat=NI, res=3)
    r, zi, n = 0.32, 7.10, 10
    arco = [(r * math.cos(math.pi * i / n), -0.18 - 0.42 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    lastra(NI, [(0.37, -0.18)] + arco + [(-0.37, -0.18), (-0.37, -0.75), (0.37, -0.75)], 6.30, zi)
    half_disc(NI, 0.0, zi, r + 0.03, -0.75, -0.55, seg=12)
    scultura.arco_muro(LE, 0.0, zi, r, -0.41, 0.41, 7.52, -0.60, -0.09, 12)
    kit.arch_band(LE, 0.0, zi, r + 0.07, r + 0.07, 0.07, -0.12, -0.03, 12)
    for s in (-1, 1):
        box(LE, *X(s, r, 0.41), 6.30, zi, -0.60, -0.09)
        box(LE, *X(s, r - 0.02, 0.42), zi - 0.05, zi + 0.02, -0.2, -0.03)
        fiore(FL, s * 0.32, 7.43, -0.09, 0.055)
    box(LE, -0.45, 0.45, 7.52, 7.80, -0.18, -0.07)
    box(LE, -0.45, 0.45, 7.80, 7.93, -0.18, -0.01)
    posa(FL, san_nicola(), 0.0, 6.31, -0.24, 0.93)


# ---- facciata: parte alta ------------------------------------------------------------------------------------------------
SCIVOLO = [(4.45, 12.62), (4.72, 12.42), (5.03, 12.03), (5.49, 11.50), (6.00, 11.13), (6.55, 10.80), (7.05, 10.45), (7.55, 10.08)]
COLMO = [(0.0, 14.95), (0.70, 14.93), (1.40, 14.80), (2.45, 14.58), (3.10, 14.39), (3.75, 14.24)]


def alto():
    # finestrone: vano ad arco ribassato, vetrata a riquadri, mostra scolpita
    vano = [(-0.80, 10.72), (0.80, 10.72)] + [(0.80 * math.cos(t), 13.32 + 0.58 * math.sin(t)) for t in (math.pi * k / 12 for k in range(13))]
    muro_forato(M, -1.40, 1.40, 9.60, 14.20, vano, -0.9, 0.0)
    linea = [(-x, z) for x, z in reversed(COLMO)] + COLMO[1:]
    for (xa, za), (xb, zb) in zip(linea, linea[1:]):       # il muro fino alla cimasa curva
        b = 14.18 if abs(xa) < 1.5 and abs(xb) < 1.5 else 9.60
        prism(M, [(xa, b), (xb, b), (xb, zb), (xa, za)], -0.9, 0.0)
    nastro(TE, linea, 0.09, -0.95, 0.05)
    box(VE, -0.80, 0.80, 10.72, 12.98, -0.46, -0.40)
    box(M, -0.85, 0.85, 12.98, 14.0, -0.8, -0.36)
    for i in range(4):
        x = -0.77 + 1.54 * i / 3
        box(FE, x - 0.022, x + 0.022, 10.74, 12.98, -0.40, -0.36)
    for j in range(5):
        z = 10.76 + 2.20 * j / 4
        box(FE, -0.79, 0.79, z - 0.022, z + 0.022, -0.40, -0.355)
    esterno = [(-1.18, 10.44), (1.18, 10.44)] + [(1.18 * math.cos(t), 13.32 + 0.84 * math.sin(t)) for t in (math.pi * k / 12 for k in range(13))]
    anello(LE, vano, esterno, [(0.0, -0.42), (0.0, 0.05), (0.22, 0.09), (0.30, 0.04), (0.72, 0.04), (0.80, 0.11), (1.0, 0.11), (1.0, 0.0)])
    for s in (-1, 1):
        for k in range(14):                                # foglie lungo gli stipiti
            z = 10.78 + 0.185 * k
            for q in (-1, 1):
                tube(FL, (s * 0.99, z, 0.05), (s * 0.99 + q * 0.08, z + 0.13, 0.07), 0.016, 0.04, seg=5)
        for z in (12.75, 14.12):
            fiore(FL, s * 1.18, z, 0.08, 0.13)
        box(LE, *X(s, 1.08, 1.30), 13.90, 14.02, 0.0, 0.12)
        for k, (x, z, r) in enumerate(((1.05, 10.32, 0.12), (0.76, 10.32, 0.11), (0.50, 10.31, 0.10))):
            chiocciola(FL, s * x, z, r, 0.0, 0.09, s=s if k % 2 else -s, giri=1.3, spesso=0.42)
        nastro(FL, curva([(s * 0.95, 13.92), (s * 0.60, 14.16), (s * 0.18, 14.24)]), 0.08, 0.0, 0.12)
        chiocciola(FL, s * 0.13, 14.52, 0.11, 0.0, 0.10, s=s, giri=1.2, spesso=0.45)
    prism(LE, [(-0.17, 14.02), (0.17, 14.02), (0.21, 14.36), (-0.21, 14.36)], 0.0, 0.16)
    fiore(FL, 0.0, 14.55, 0.02, 0.13)
    lathe(LE, 0.0, 0.0, 9.88, [(0.0, 0.04), (0.10, 0.10), (0.26, 0.26), (0.34, 0.30), (0.40, 0.28)], seg=14)
    posa(FL, scultura.santi()["testina"], 0.0, 10.47, 0.08, 0.50)
    for s in (-1, 1):
        # pilastro coi tre ovali, più in alto del colmo
        a, b = X(s, 3.62, 4.55)
        ovali(M, a, b, 9.60, 12.75, 0.12, 3)
        box(M, a, b, 12.75, 14.30, -1.3, 0.12)
        box(M, a, b, 9.60, 12.75, -1.3, -0.05)
        box(TE, a - 0.07, b + 0.07, 14.30, 14.42, -1.37, 0.19)
        # raccordo concavo intonacato e parapetto basso
        giro = [(s * x, z) for x, z in SCIVOLO]
        prism(INT, ([(s * 4.45, 9.60)] + giro + [(s * 7.55, 9.60)])[::-s], -1.9, -0.12)
        nastro(TE, giro, 0.10, -1.95, -0.06)
        box(TE, *X(s, 4.55, 8.16), 9.58, 10.12, -0.6, -0.02)
    # croce di ferro
    tube(FE, (0.0, 14.9, -0.45), (0.0, 15.85, -0.45), 0.045, seg=6)
    tube(FE, (-0.34, 15.55, -0.45), (0.34, 15.55, -0.45), 0.045, seg=6)


# ---- fianchi, transetto, cupola, coro ------------------------------------------------------------------------------------
def finestrina(x, z):
    """finestra stretta dei fianchi con la cornice e il cappelletto."""
    box(BU, x - 0.20, x + 0.20, z, z + 1.05, 0.0, 0.02)
    half_disc(BU, x, z + 1.05, 0.20, 0.0, 0.02, seg=8)
    kit.arch_band(ME, x, z + 1.05, 0.32, 0.32, 0.12, 0.0, 0.10, 8)
    for q in (-1, 1):
        box(ME, *sorted((x + q * 0.20, x + q * 0.32)), z - 0.02, z + 1.05, 0.0, 0.10)
    box(ME, x - 0.38, x + 0.38, z - 0.12, z, 0.0, 0.14)
    box(ME, x - 0.42, x + 0.42, z + 1.42, z + 1.50, 0.0, 0.18)
    ball(ME, x, z + 1.56, 0.05, 0.10, seg=6)


def fianco(s):
    prima = volto(s * LX, 0.0, s * math.pi / 2)            # t = metri dietro la facciata; x locale = s * t
    box(M, *X(s, 1.3, -T0), -TERRA, 8.32, -0.8, 0.0)
    box(M, *X(s, 1.0, -T0), -TERRA, 0.05, -0.3, 0.06)
    for c in LESF:
        a, b = X(s, -c - 0.32, -c + 0.32)
        box(M, a, b, -TERRA, 8.32, -0.1, 0.12)
        box(ME, a - 0.04, b + 0.04, 7.42, 7.52, -0.1, 0.17)
        box(ME, a - 0.04, b + 0.04, 8.18, 8.32, -0.1, 0.20)
        for q in (-1, 1):
            chiocciola(ME, (a + b) / 2 + q * 0.21, 7.98, 0.14, 0.12, 0.22, s=q, giri=1.2, spesso=0.45)
        for q in (-1, 0, 1):
            tube(ME, ((a + b) / 2 + q * 0.14, 7.56, 0.13), ((a + b) / 2 + q * 0.18, 7.90, 0.20), 0.05, 0.09, seg=5)
        tube(TU, (b + 0.10, -TERRA + 0.3, 0.08), (b + 0.10, 8.2, 0.08), 0.055, seg=8)
    for t in (3.1, 7.5, 12.1, 16.3):
        finestrina(s * t, 5.65)
    if s > 0:                                              # porta laterale verso il vicolo
        c = 17.35
        box(PO, c - 0.55, c + 0.55, -0.45, 2.10, 0.0, 0.08)
        for q in (-1, 1):
            box(LE, *sorted((c + q * 0.55, c + q * 0.76)), -TERRA, 2.32, 0.0, 0.15)
            box(PO, *sorted((c + q * 0.06, c + q * 0.50)), -0.30, 2.0, 0.08, 0.11)
        box(LE, c - 0.76, c + 0.76, 2.10, 2.32, 0.0, 0.15)
        for z0, z1, e in ((2.32, 2.52, 0.0), (2.52, 2.60, 0.10), (2.60, 2.70, 0.20)):
            box(LE, c - 0.80 - e, c + 0.80 + e, z0, z1, 0.0, 0.17 + e)
        box(GI, c - 0.95, c + 0.95, -TERRA, -0.45, -0.1, 0.55)
    kit.frame[:] = prima


def corpo():
    for s in (-1, 1):
        fianco(s)
        lastra(TE, [(s * x, d) for x, d in ((4.4, T0), (LX - 0.4, T0), (LX - 0.4, -1.9), (8.2, -0.7), (4.4, -0.7))][::s], 8.3, 8.75)      # terrazza delle navate laterali
        # contrafforti larghi, con lo stesso scivolo della facciata
        for t in (4.8, 9.5, 14.2):
            giro = [(s * (x + 0.0), z + 0.05) for x, z in SCIVOLO] + [(s * 9.4, 9.55)]
            prism(INT, ([(s * 4.35, 8.7)] + giro + [(s * 9.4, 8.7)])[::-s], -t - 1.0, -t + 1.0)
            nastro(TE, giro, 0.10, -t - 1.05, -t + 1.05)
        # muro della navata con le finestre basse e la cornice
        prima = volto(s * 4.42, 0.0, s * math.pi / 2)
        for t in (2.9, 7.15, 11.85, 16.5):
            c = s * t
            box(BU, c - 0.80, c + 0.80, 10.3, 11.75, 0.0, 0.02)
            prism(BU, [(c - 0.80, 11.75), (c + 0.80, 11.75), (c + 0.45, 12.0), (c - 0.45, 12.0)], 0.0, 0.02)
            for q in (-1, 1):
                box(ME, *sorted((c + q * 0.80, c + q * 0.98)), 10.2, 11.78, 0.0, 0.10)
                prism(ME, [(c + q * 0.98, 11.75), (c + q * 0.80, 11.75), (c + q * 0.45, 12.0), (c + q * 0.52, 12.18)][::q], 0.0, 0.10)
            box(ME, c - 0.52, c + 0.52, 12.0, 12.18, 0.0, 0.10)
            box(ME, c - 1.05, c + 1.05, 10.1, 10.22, 0.0, 0.14)
        box(ME, *X(s, 0.9, -T0), 12.98, 13.12, -0.2, 0.10)
        box(ME, *X(s, 0.9, -T0), 13.40, 13.52, -0.2, 0.16)
        box(TE, *X(s, 0.9, -T0), 13.52, 13.64, -0.3, 0.34)
        kit.frame[:] = prima
    box(M, -4.42, 4.42, 8.6, 13.55, T0 - 0.2, -0.9)
    prism(TE, [(-4.60, 13.58), (4.60, 13.58), (0.0, 14.25)], T0 - 0.2, -0.9)
    transetto()
    cupola()
    coro()


def transetto():
    for s in (-1, 1):
        box(M, *X(s, 4.0, 12.40), -TERRA, 10.10, T1, T0)
        box(TE, *X(s, 4.0, 12.15), 10.5, 11.75, T1 + 0.25, T0 - 0.25)
        # la cornice gira su tre lati: pianta percorsa col fuori a sinistra
        giro = [(11.0 if s > 0 else -11.0, T0), (s * 12.40, T0), (s * 12.40, T1), (s * 10.0, T1)]
        giro = giro if s > 0 else giro[::-1]
        for prof in ([(0.0, 8.95), (0.04, 8.95), (0.04, 9.12), (0.12, 9.20), (0.12, 9.25), (0.0, 9.27)],
                     [(0.0, 9.80), (0.06, 9.80), (0.10, 9.92), (0.20, 9.98), (0.22, 10.06), (0.44, 10.10), (0.44, 10.18), (0.52, 10.26), (0.52, 10.31), (0.0, 10.34)]):
            corsa(ME, giro, prof, -0.4)
        box(M, *X(s, 10.6, 12.39), 10.0, 10.55, T1 + 0.01, T0 - 0.01)
        prima = volto(s * 12.40, (T0 + T1) / 2, s * math.pi / 2)
        h = (T0 - T1) / 2
        for q in (-1, 1):                                  # coppie di lesene agli angoli, coi capitelli
            for x0, x1, d in ((h - 1.0, h, 0.10), (h - 2.35, h - 1.45, 0.10)):
                a, b = X(q, x0, x1)
                box(M, a, b, -TERRA, 8.97, -0.1, d)
                box(M, a - 0.05, b + 0.05, -TERRA, 0.1, -0.1, d + 0.06)
                box(ME, a - 0.04, b + 0.04, 7.95, 8.05, -0.1, d + 0.05)
                box(ME, a - 0.06, b + 0.06, 8.82, 8.97, -0.1, d + 0.09)
                for k in (-1, 1):
                    chiocciola(ME, (a + b) / 2 + k * 0.30, 8.62, 0.18, d, d + 0.10, s=k, giri=1.2, spesso=0.45)
                for k in (-1, 0, 1):
                    tube(ME, ((a + b) / 2 + k * 0.22, 8.10, d), ((a + b) / 2 + k * 0.28, 8.50, d + 0.07), 0.07, 0.12, seg=5)
        # finestrone centrale
        box(BU, -0.55, 0.55, 5.0, 7.0, 0.0, 0.02)
        half_disc(BU, 0.0, 7.0, 0.55, 0.0, 0.02, seg=12)
        kit.arch_band(ME, 0.0, 7.0, 0.78, 0.78, 0.23, 0.0, 0.12, 12)
        for q in (-1, 1):
            box(ME, *X(q, 0.55, 0.78), 4.95, 7.0, 0.0, 0.12)
        box(ME, -0.95, 0.95, 4.75, 4.95, 0.0, 0.18)
        if s > 0:                                          # fastigio mosso col pinnacolo, solo verso il vicolo
            mezzo = [(h, 10.31), (h, 10.75), (h - 0.35, 11.25), (h - 1.2, 11.75), (h - 2.0, 12.05), (h - 2.8, 12.75), (h - 3.5, 13.05), (0.62, 13.15), (0.50, 13.60), (0.30, 13.85)]
            giro = [(-x, z) for x, z in mezzo] + [(x, z) for x, z in reversed(mezzo)]
            for (xa, za), (xb, zb) in zip(giro, giro[1:]):
                if abs(xb - xa) > 1e-6:
                    prism(M, [(xa, 10.25), (xb, 10.25), (xb, zb), (xa, za)], -0.55, 0.0)
            nastro(TE, giro[1:-1], 0.13, -0.62, 0.08)
            lathe(ME, 0.0, -0.28, 13.80, [(0.0, 0.26), (0.10, 0.26), (0.14, 0.12), (0.26, 0.17), (0.38, 0.12), (0.62, 0.02)], seg=10)
            tube(FE, (0.0, 14.35, -0.28), (0.0, 14.95, -0.28), 0.03, seg=5)
            tube(FE, (-0.18, 14.75, -0.28), (0.18, 14.75, -0.28), 0.03, seg=5)
            for q in (-1, 1):
                lathe(ME, q * (h - 0.35), -0.28, 11.2, [(0.0, 0.20), (0.12, 0.20), (0.16, 0.10), (0.34, 0.17), (0.50, 0.10), (0.62, 0.02)], seg=8)
        else:
            box(TE, -h - 0.02, h + 0.02, 10.3, 11.85, -0.5, 0.0)
        kit.frame[:] = prima


AX, AD, CD = 5.65, 5.15, -23.65                            # tamburo ottagonale un po' schiacciato: mezze misure e centro


def ottagono(k=1.0, e=0.0):
    t = math.tan(math.pi / 8)
    a, b = AX * k + e, AD * k + e
    return [(a, -b * t), (a, b * t), (a * t, b), (-a * t, b), (-a, b * t), (-a, -b * t), (-a * t, -b), (a * t, -b)]


def cupola():
    def giro(e, z0, z1, mat):
        lastra(mat, [(x, CD + d) for x, d in ottagono(1.0, e)], z0, z1)
    giro(0.0, 10.4, 15.15, M)
    giro(0.06, 11.7, 12.05, ME)
    for e, z0, z1 in ((0.06, 14.55, 14.67), (0.12, 15.02, 15.12), (0.26, 15.12, 15.24), (0.44, 15.24, 15.38)):
        giro(e, z0, z1, ME)
    o = ottagono()
    for i in range(8):                                     # specchiature sulle otto facce e lesene agli spigoli
        p, q = o[i], o[(i + 1) % 8]
        h, prima = su_faccia((q[0], CD + q[1]), (p[0], CD + p[1]))
        w = h - 0.95
        for k in (-1, 1):
            box(M, *X(k, h - 0.55, h + 0.02), 12.0, 14.6, -0.1, 0.09)
            box(ME, *X(k, h - 0.60, h + 0.04), 14.30, 14.56, -0.1, 0.13)
            box(ME, *X(k, w, w + 0.14), 12.45, 14.05, -0.05, 0.05)
        box(ME, -w, w, 13.91, 14.05, -0.05, 0.05)
        box(ME, -w, w, 12.45, 12.59, -0.05, 0.05)
        kit.frame[:] = prima
    # calotta ribassata a otto spicchi arrotondati
    v, f, n = [], [], 7
    for j in range(n):
        t = math.pi / 2 * j / n
        v += [kit.P(x * math.cos(t), 15.36 + 2.15 * math.sin(t), CD + d * math.cos(t)) for x, d in ottagono(1.0, 0.25)]
    v.append(kit.P(0.0, 17.51, CD))
    f = [list(range(8))[::-1]] + [[8 * j + i, 8 * j + (i + 1) % 8, 8 * j + 8 + (i + 1) % 8, 8 * j + 8 + i] for j in range(n - 1) for i in range(8)] + [[8 * (n - 1) + i, 8 * (n - 1) + (i + 1) % 8, 8 * n] for i in range(8)]
    kit.add(CU, v, f)
    lathe(ME, 0.0, CD, 17.42, [(0.0, 0.28), (0.12, 0.28), (0.18, 0.12), (0.34, 0.16), (0.46, 0.03)], seg=8)
    tube(FE, (0.0, 17.8, CD), (0.0, 18.7, CD), 0.03, seg=5)
    tube(FE, (-0.25, 18.4, CD), (0.25, 18.4, CD), 0.03, seg=5)


def coro():
    FC = -39.6                                             # fondo del coro; dietro c'è l'abside, più bassa
    box(M, -4.42, 4.42, -TERRA, 13.2, FC, T1 + 0.3)
    prism(TE, [(-4.62, 13.2), (4.62, 13.2), (0.0, 14.10)], FC - 0.1, T1 + 0.3)
    for s in (-1, 1):
        prima = volto(s * 4.42, 0.0, s * math.pi / 2)
        box(ME, *X(s, -T1, -FC), 12.62, 12.76, -0.2, 0.10)
        box(TE, *X(s, -T1, -FC), 13.10, 13.26, -0.3, 0.34)
        for t in (31.5, 36.5):
            box(BU, s * t - 0.6, s * t + 0.6, 9.6, 11.4, 0.0, 0.02)
            for q in (-1, 1):
                box(ME, *sorted((s * t + q * 0.6, s * t + q * 0.76)), 9.5, 11.55, 0.0, 0.10)
            box(ME, s * t - 0.76, s * t + 0.76, 11.4, 11.55, 0.0, 0.10)
            box(ME, s * t - 0.85, s * t + 0.85, 9.38, 9.5, 0.0, 0.14)
        kit.frame[:] = prima
    # timpano liscio del coro sopra l'abside
    prism(M, [(-4.5, 13.0), (4.5, 13.0), (4.5, 13.6), (0.0, 14.55), (-4.5, 13.6)], FC - 0.02, FC + 0.5)
    # abside semicircolare
    n, r = 20, 4.55
    arco = lambda e: [(-(r + e) * math.cos(math.pi * i / n), FC - (r + e) * math.sin(math.pi * i / n)) for i in range(n + 1)]
    lastra(M, arco(0.0)[::-1], -TERRA, 8.9)
    for e, z0, z1, mat in ((0.08, -TERRA, 0.3, M), (0.07, 7.65, 7.80, ME), (0.10, 8.35, 8.47, ME), (0.22, 8.47, 8.62, ME), (0.38, 8.62, 8.78, ME)):
        lastra(mat, arco(e)[::-1], z0, z1)
    lastra(TE, arco(0.30)[::-1], 8.78, 8.98)
    for k in range(1, 6):
        t = math.pi * k / 6
        prima = volto(-r * math.cos(t), FC - r * math.sin(t), 0.0)
        cx, cy, *_ = kit.frame
        nx, nd = -math.cos(t), -math.sin(t)                # normale in pianta
        ux, uy, mx, my = prima[2:]
        kit.frame[:] = [cx, cy, nd * ux - nx * mx, nd * uy - nx * my, nx * ux + nd * mx, nx * uy + nd * my]
        if k % 2:
            box(M, -0.35, 0.35, 0.3, 7.7, -0.3, 0.12)
            box(ME, -0.40, 0.40, 7.35, 7.66, -0.3, 0.17)
        else:
            finestrina(0.0, 4.6)
        kit.frame[:] = prima
    # sagrestie basse a destra del coro
    for x0, x1, d0, d1, z in ((4.3, 11.45, -39.0, T1 + 0.1, 6.7), (6.7, 11.45, -47.25, -38.9, 5.9)):
        box(M, x0, x1, -TERRA, z, d0, d1)
        box(TE, x0 + 0.3, x1 - 0.3, z - 0.1, z + 0.05, d0 + 0.3, d1 - 0.3)
        box(ME, x0 - 0.02, x1 + 0.12, z - 0.02, z + 0.12, d0 - 0.10, d1 + 0.02 if d1 > -30 else d1)
    prima = volto(11.45, 0.0, math.pi / 2)
    for t in (31.2, 35.8, 41.0, 45.0):
        box(BU, t - 0.45, t + 0.45, 2.6, 4.2, 0.0, 0.02)
        for q in (-1, 1):
            box(ME, *sorted((t + q * 0.45, t + q * 0.60)), 2.5, 4.35, 0.0, 0.07)
        box(ME, t - 0.60, t + 0.60, 4.2, 4.35, 0.0, 0.07)
        box(ME, t - 0.66, t + 0.66, 2.4, 2.5, 0.0, 0.11)
    kit.frame[:] = prima
    # corpo basso fra transetto e campanile, con due speroni contro il coro
    box(M, -10.44, -4.2, -TERRA, 6.6, -33.0, T1 + 0.1)
    box(TE, -10.2, -4.4, 6.5, 6.75, -32.8, T1)
    box(ME, -10.56, -4.2, 6.58, 6.72, -32.8, T1)
    for d in (-29.6, -31.4):
        prism(INT, [(-9.4, 6.7), (-4.4, 6.7), (-4.4, 11.6), (-6.2, 9.6), (-9.4, 7.6)], d - 0.28, d + 0.28)


# ---- campanile -----------------------------------------------------------------------------------------------------------
TX, TD = -7.55, -36.2                                      # centro del campanile
LATI = ((0.0, "davanti"), (math.pi / 2, "destra"), (math.pi, "dietro"), (-math.pi / 2, "sinistra"))


PIU = 1.50        # la terrazza sta a 31,2 m dalla via (Carta Tecnica, confermata da due foto): la base liscia è più alta di quanto pareva


def campanile(D):
    sotto = kit.add
    kit.add = lambda mat, v, f: sotto(mat, [(x, y, z + (PIU if z > 11.0 else 0.0)) for x, y, z in v], f)
    campanile_misure(D)
    kit.add = sotto


def campanile_misure(D):
    def lato(az, h):
        return volto(TX + h * math.sin(az), TD + h * math.cos(az), az)

    def quadro(mat, h, z0, z1):
        box(mat, TX - h, TX + h, z0, z1, TD - h, TD + h)

    # base liscia, con la fila di archetti ciechi dentro un riquadro
    B = 3.50
    quadro(M, B, -TERRA, 13.95)
    quadro(M, B + 0.08, -TERRA, 0.4)
    for e, z0, z1 in ((0.05, 13.55, 13.67), (0.05, 13.95, 14.05), (0.12, 14.18, 14.28), (0.22, 14.28, 14.40), (0.36, 14.40, 14.55), (0.46, 14.55, 14.72)):
        quadro(ME, B + e, z0, z1)
    quadro(M, B, 13.9, 14.3)
    quadro(M, 3.10, 14.7, 15.25)
    for az, nome in LATI:
        prima = lato(az, B)
        if nome == "sinistra":                             # a nord la base è intonacata
            box(INT, -B + 0.5, B - 0.5, 0.4, 12.0, -0.05, 0.02)
            disc(BU, 0.0, 6.0, 0.35, 0.0, 0.04, seg=14)
        for q in (-1, 1):
            box(M, *X(q, B - 0.55, B), 0.4, 12.6, -0.05, 0.07)
        box(M, -B, B, 12.25, 12.62, -0.05, 0.07)
        for k in range(12):
            c = -2.70 + 5.40 * (k + 0.5) / 12
            kit.arch_band(ME, c, 11.98, 0.225, 0.225, 0.075, 0.0, 0.09, 6)
            box(ME, c - 0.26, c - 0.19, 11.80, 11.98, 0.0, 0.10)
        box(ME, -2.72, 2.72, 12.19, 12.27, 0.0, 0.10)
        for k in range(40):
            c = -B + 2 * B * (k + 0.5) / 40
            box(ME, c - 0.045, c + 0.045, 14.08, 14.18, 0.0, 0.10)
        kit.frame[:] = prima

    def ordine(h, z0, zv, zc, za, zarch, zf, zk, ztop, colonne, w, sporto, scritte, r):
        """un piano della cella: z0 piede, zv davanzale, zc base dei capitelli, za fine capitelli, zarch cima dell'arco, zf fine architrave, zk fine fregio."""
        for az, nome in LATI:
            prima = lato(az, h)
            vano = [(-w, zv), (w, zv)] + [(w * math.cos(t), zarch - w + w * math.sin(t)) for t in (math.pi * k / 10 for k in range(11))]
            muro_forato(M, -h, h, z0, za + 0.02, vano, -0.60, 0.0)
            box(M, -h, h, za, ztop - 0.05, -0.60, 0.0)
            kit.arch_band(ME, 0.0, zarch - w, w + 0.17, w + 0.17, 0.17, -0.05, 0.10, 12)
            for q in (-1, 1):
                box(ME, *X(q, w, w + 0.17), zv, zarch - w, -0.05, 0.06)
                box(ME, *X(q, w - 0.03, w + 0.21), zarch - w - 0.10, zarch - w, -0.3, 0.12)
                for x in colonne:                          # semicolonne sul loro piedistallo, coi capitelli e l'anello a un terzo
                    x *= q
                    box(ME, x - r - 0.10, x + r + 0.10, z0, z0 + 0.62, -0.1, 2 * r + 0.06)
                    lathe(ME, x, r * 0.55, z0 + 0.62, [(0.0, 1.32 * r), (0.06, 1.36 * r), (0.11, 1.10 * r), (0.15, 1.18 * r), (0.20, r)], seg=12)
                    t = (zc - z0 - 0.82) / 3
                    lathe(M, x, r * 0.55, z0 + 0.82, [(0.0, r), (t, r), (t + 0.02, 1.16 * r), (t + 0.18, 1.16 * r), (t + 0.20, 0.98 * r), (3 * t, 0.86 * r)], seg=12)
                    posa(ME, D["capitello"], x, zc, r * 0.55, 1.05 * r / 0.20, kz=(za - zc) / 0.44)
                    box(ME, x - 1.35 * r, x + 1.35 * r, za - 0.07, za, -0.1, 1.95 * r)
                xm = q * (colonne[0] + colonne[1]) / 2     # striscia scolpita fra le due semicolonne
                box(ME, xm - 0.13, xm + 0.13, z0 + 0.9, zc - 0.1, 0.0, 0.05)
                n = int((zc - z0 - 1.2) / 0.22)
                for k in range(n):
                    tube(ME, (xm, z0 + 0.97 + 0.22 * k, 0.05), (xm, z0 + 1.14 + 0.22 * k, 0.06), 0.03, 0.09, seg=5)
            kit.frame[:] = prima
        # trabeazione coi risalti sopra le semicolonne: la pianta gira su tutti e quattro i lati
        giro, e = [], 1.35 * r
        for az, _ in ((math.pi, 0), (-math.pi / 2, 0), (0.0, 0), (math.pi / 2, 0)):
            ux, ud, nx, nd = math.cos(az), -math.sin(az), math.sin(az), math.cos(az)
            for x in [-colonne[0], -colonne[1], colonne[1], colonne[0]]:
                for a, o in ((x - e, 0.0), (x - e, 1.7 * r), (x + e, 1.7 * r), (x + e, 0.0)):
                    giro.append((TX + ux * a + nx * (h + o), TD + ud * a + nd * (h + o)))
        giro.append(giro[0])
        zc2 = ztop - zk
        corsa(ME, giro, [(0.0, za - 0.01), (0.03, za - 0.01), (0.03, za + (zf - za) * 0.6), (0.09, zf - 0.08), (0.09, zf), (0.0, zf + 0.01)], -0.3)
        corsa(M, giro, [(0.0, zf - 0.02), (0.0, zk + 0.02)], -0.3)
        corsa(ME, giro, [(0.0, zk), (0.05, zk), (0.05, zk + 0.18 * zc2), (0.12, zk + 0.20 * zc2), (0.14, zk + 0.45 * zc2), (sporto * 0.8, zk + 0.52 * zc2), (sporto * 0.8, zk + 0.72 * zc2), (sporto, zk + 0.90 * zc2), (sporto, ztop), (0.0, ztop + 0.02)], -0.7)
        for az, nome in LATI:
            prima = lato(az, h)
            for q in (-1, 1):
                for x in colonne:
                    blocco_fregio(q * x, (zf + zk) / 2, 1.7 * r + 0.01, 0.62)
            n = int(2 * h / 0.16)
            for k in range(n):                             # dentelli
                c = -h + 2 * h * (k + 0.5) / n
                su = any(abs(abs(c) - x) < e for x in colonne)
                box(ME, c - 0.04, c + 0.04, zk + 0.04 * zc2, zk + 0.18 * zc2, 0.0, 0.10 + (1.7 * r if su else 0.0))
            for x0, x1, testo in scritte.get(nome, ()):
                kit.inscription(testo, x0, x1, (zf + zk) / 2, 0.30, 0.02, mat=SC, res=2)
            kit.frame[:] = prima
        quadro(TE, h - 0.1, ztop - 0.1, ztop)
        quadro(TE, h - 0.3, z0 + 0.2, zv - 0.02)           # solaio dentro la cella

    a1, b1 = 2.42, 1.22
    ordine(2.78, 14.95, 15.80, 20.35, 21.20, 20.85, 21.62, 22.18, 22.80, (a1, b1), 0.58, 0.50, {
        "davanti": ((-2.03, -1.60, "TETA"), (-0.78, 0.78, "GRAMMA"), (1.62, 2.0, "TON")),
        "destra": ((-2.03, -1.60, "DEVS"), (-0.80, 0.80, "HOMO FACTVS"), (1.63, 2.0, "EST"))}, 0.21)
    quadro(M, 2.62, 22.75, 23.10)
    ordine(2.42, 22.95, 23.60, 26.95, 27.62, 27.35, 27.95, 28.40, 28.92, (2.08, 1.06), 0.50, 0.42, {}, 0.18)
    # erba sul primo cornicione
    rng = __import__("random").Random(7)
    for k in range(70):
        az = LATI[k % 4][0]
        t, o = rng.uniform(-3.1, 3.1), rng.uniform(2.85, 3.2)
        x, d = TX + t * math.cos(az) + o * math.sin(az), TD - t * math.sin(az) + o * math.cos(az)
        q = rng.uniform(0.18, 0.42)
        for j in range(4):
            an = rng.uniform(0, 6.28)
            tube(ER, (x, 22.78, d), (x + 0.5 * q * math.cos(an), 22.80 + q, d + 0.5 * q * math.sin(an)), 0.05, 0.012, seg=4)
    # balaustrata
    H = 2.88
    quadro(ME, H, 28.88, 29.02)
    for az, _ in LATI:
        prima = lato(az, H)
        box(ME, -H, H, 29.0, 29.16, -0.30, 0.02)
        box(ME, -H - 0.04, H + 0.04, 30.18, 30.38, -0.34, 0.06)
        for q in (-1, 1):
            box(ME, *X(q, H - 0.36, H), 29.1, 30.2, -0.30, 0.0)
        n = 11
        for k in range(n):
            c = -H + 0.36 + (2 * H - 0.72) * (k + 0.5) / n
            lathe(ME, c, -0.14, 29.16, [(0.0, 0.10), (0.08, 0.10), (0.12, 0.055), (0.30, 0.125), (0.42, 0.13), (0.70, 0.05), (0.80, 0.055), (0.86, 0.10), (1.03, 0.10)], seg=8)
        kit.frame[:] = prima
    # tamburo ottagonale con le colonnine agli spigoli, nicchie cieche, calotta e banderuola
    A = 2.05
    ott = lambda e: [(TX + (A + e) / math.cos(math.pi / 8) * math.cos(math.pi / 8 + math.pi * k / 4), TD + (A + e) / math.cos(math.pi / 8) * math.sin(math.pi / 8 + math.pi * k / 4)) for k in range(8)]
    lastra(M, ott(-0.22), 28.95, 33.4)
    for e, z0, z1 in ((0.06, 28.95, 29.45), (0.02, 32.55, 32.95), (0.08, 32.95, 33.08), (0.03, 33.08, 33.38), (0.18, 33.38, 33.52), (0.36, 33.52, 33.72), (0.44, 33.72, 33.86)):
        lastra(ME, ott(e), z0, z1)
    p = ott(0.0)
    for i in range(8):
        h, prima = su_faccia(p[(i + 1) % 8], p[i])
        for q in (-1, 1):
            box(M, *X(q, h - 0.42, h), 29.4, 32.6, -0.25, 0.0)
        box(M, -h, h, 32.0, 32.6, -0.25, 0.0)
        if i % 2:
            box(INT, -h + 0.42, h - 0.42, 29.45, 32.0, -0.25, -0.17)
        else:
            box(BU, -0.28, 0.28, 29.6, 31.6, -0.25, -0.18)
        kit.frame[:] = prima
        x, d = p[i]
        lathe(M, x, d, 29.45, [(0.0, 0.20), (0.08, 0.20), (0.12, 0.15), (2.62, 0.135)], seg=10)
        posa(ME, D["capitello"], x, 32.05, d, 0.68, kz=1.14)
    lathe(CU, TX, TD, 33.80, [(0.0, 1.95), (0.10, 1.93), (0.32, 1.62), (0.50, 1.15), (0.62, 0.55), (0.66, 0.10)], seg=20)
    lathe(FE, TX, TD, 34.42, [(0.0, 0.16), (0.10, 0.20), (0.22, 0.12), (0.30, 0.03)], seg=8)
    tube(FE, (TX, 34.6, TD), (TX, 36.0, TD), 0.025, seg=5)
    prism(FE, [(TX - 0.05, 34.85), (TX - 0.30, 34.95), (TX - 0.34, 35.25), (TX - 0.26, 35.55), (TX - 0.05, 35.45)][::-1], TD - 0.015, TD + 0.015)


# ---- sagrato -------------------------------------------------------------------------------------------------------------
def sagrato(sol):
    """piano rialzato e cinque gradini con gli angoli tagliati; corrimano ai lati e le due ringhierine davanti agli smussi."""
    n, alz, ped = 5, TERRA / 5, 0.40
    base = [(8.60, -0.30), (8.35, 1.05), (6.60, 2.05)]
    sol(True)
    for i in range(n):
        o = ped * i
        q = [(base[0][0] + 0.55 * o, base[0][1] - 0.55 * o), (base[1][0] + 0.75 * o, base[1][1] + 0.35 * o), (base[2][0] - 0.95 * o, base[2][1] + o)]
        z = -alz * i
        lastra(GI, [(-x, d) for x, d in q[::-1]][::-1] + q[::-1], -TERRA - 0.3, z)
    sol(False)
    for s in (-1, 1):
        a, b, c = (s * 7.55, 0.75), (s * 8.20, 0.95), (s * 9.35, 0.55)
        for (x, d), z in ((a, 0.0), (b, 0.0), (c, -0.62)):
            tube(FE, (x, z - 0.05, d), (x, z + 0.95, d), 0.028, seg=6)
        tube(FE, (a[0], 0.95, a[1]), (b[0], 0.95, b[1]), 0.028, seg=6)
        tube(FE, (b[0], 0.95, b[1]), (c[0], 0.33, c[1]), 0.028, seg=6)
        a, b = (s * 9.90, 0.10), (s * 10.98, -0.60)
        for x, d in (a, b):
            tube(FE, (x, -TERRA, d), (x, 0.18, d), 0.028, seg=6)
        tube(FE, (a[0], 0.18, a[1]), (b[0], 0.18, b[1]), 0.028, seg=6)


def urti():
    """collisioni: solo le masse, semplici, che non si vedono."""
    visibile, C = kit.add, scultura._COLL

    def solo_urti(mat, v, f):
        o = len(C["v"])
        C["v"].extend((x, y, z + TERRA) for x, y, z in v)
        C["f"].extend([i + o for i in q] for q in f)

    kit.add = solo_urti
    for q in ((-8.4, 8.4, -TERRA, 9.6, -3.0, 0.0), (-LX, LX, -TERRA, 9.6, T0, -1.3), (-4.45, 4.45, 9.6, 14.6, -1.0, 0.0), (-4.42, 4.42, 8.6, 13.7, T0, -0.9),
              (-12.4, 12.4, -TERRA, 11.8, T1, T0), (-4.42, 4.42, -TERRA, 13.7, -39.6, T1), (4.3, 11.45, -TERRA, 6.8, -39.0, T1), (6.7, 11.45, -TERRA, 6.0, -47.25, -38.9),
              (-10.44, -4.2, -TERRA, 6.7, -33.0, T1), (TX - 3.5, TX + 3.5, -TERRA, 14.7 + PIU, TD - 3.5, TD + 3.5), (TX - 2.8, TX + 2.8, 14.7 + PIU, 30.3 + PIU, TD - 2.8, TD + 2.8)):
        box(M, *q)
    for s in (-1, 1):
        h, prima = su_faccia(PIA, PIB, s)
        box(M, -h, h, -TERRA, 9.6, -0.8, 0.0)
        kit.frame[:] = prima
    lastra(M, [(x, CD + d) for x, d in ottagono()], 11.0, 16.5)
    lastra(M, [(-4.5 * math.cos(math.pi * i / 8), -39.6 - 4.5 * math.sin(math.pi * i / 8)) for i in range(9)][::-1], -TERRA, 8.9)
    kit.add = visibile


def main():
    kit.start()
    kit.set_frame((-1.0, FILO), (1.0, FILO))
    sol = scultura.collisioni_inizio()
    diretto = kit.add
    kit.add = lambda mat, v, f: diretto(mat, [(x, y, z + TERRA) for x, y, z in v], f)
    sol(False)
    D, S = scultura.figure(), scultura.santi()
    urti()
    sagrato(sol)
    ordine_basso(D, S)
    alto()
    corpo()
    campanile(D)
    kit.add = diretto

    ob = kit.build(ID)
    if "bozza" not in sys.argv:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob))
    scultura.collisioni_fine(ID + "_collisioni")
    ob["lod1_min"] = 0.85
    ob["lod1_fermi"] = ",".join((M, LE, TE, INT, CU, GI))
    img = scultura.pietre_texture("squinzano_sn_", 1612, {
        M: ("conci", 256, 12, 5, 0.045, 1.10, 0.045), INT: ("rumore", 128, 0.05, 0.004), GI: ("conci", 128, 4, 2, 0.05, 0.88, 0.08),
        ME: ("rumore", 128, 0.05, 0.004), LE: ("rumore", 128, 0.07, 0.003), FL: ("rumore", 128, 0.08, 0.003), PO: ("rumore", 128, 0.08, 0.004),
        BU: ("rumore", 64, 0.05, 0.0), VE: ("rumore", 64, 0.10, 0.0), FE: ("rumore", 64, 0.06, 0.0), MA: ("rumore", 64, 0.04, 0.0), BR: ("rumore", 64, 0.12, 0.0),
        TE: ("rumore", 128, 0.05, 0.006), CU: ("rumore", 128, 0.05, 0.006), NI: ("rumore", 64, 0.12, 0.0), TU: ("rumore", 64, 0.05, 0.0), ER: ("rumore", 64, 0.20, 0.0)})
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


main()
