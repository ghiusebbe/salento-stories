"""
Fontana di Piazza Mazzini a Lecce (la "Fontana della Vita", marmo, 1975): vasca incassata a quadrato con un lobo tondo per lato, quattro
coppe a fungo nei lobi, al centro due coppe una sull'altra fra quattro alette a volute coi pesci di marmo rosa, prato con lo stesso disegno.

    blender -b Modelli/lecce_fontana_mazzini.blend --python Modelli/lecce_fontana_mazzini.py [-- bozza]
    blender -b Modelli/lecce_fontana_mazzini.blend --python Tools/blender_landmark.py -- esporta
    blender -b --python Modelli/lecce_fontana_mazzini.py -- luogo          stampa i campi da copiare in world.json

Misure: tre foto risolte insieme e la foto aerea (Tools/sorgenti/lecce_fontana_mazzini/). Fonti e stime: LEGGIMI.md lì accanto.
Coordinate: origine al centro, x verso destra, d verso chi guarda (lato sud), z dal lastricato della piazza, in metri veri. Quattro lati uguali.
Le alette stanno in diagonale, verso gli spigoli del quadrato: quarto(45 + 90 k) gira il piano, e lì d è la distanza dal centro.
L'acqua non è nel modello: la mette il gioco dal campo "fontana" (acqua() qui sotto lo calcola dalle stesse misure).
"""
import json
import math
import os
import random
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
from statue import dipingi  # noqa: E402

ID, VERSO = "lecce_fontana_mazzini", 354.8                               # gradi: il quadrato vero è girato di 5,2 in senso antiorario
MA, CL, CO, BO, RO, BA, SO, BR, FO, ST, CD, PR, SI, FI = ("maz_marmo", "maz_colature", "maz_coppa", "maz_boccia", "maz_rosa", "maz_bagnata", "maz_solco", "maz_bronzo", "maz_fondo", "maz_lastre", "maz_cordolo",
                                                      "maz_prato", "maz_siepe", "maz_filo")
kit.COLORS.update({MA: (0.690, 0.665, 0.605), CL: (0.610, 0.585, 0.525), CO: (0.735, 0.680, 0.575), BO: (0.765, 0.700, 0.605), RO: (0.545, 0.445, 0.405), BA: (0.400, 0.390, 0.350), SO: (0.215, 0.200, 0.170),
                   BR: (0.170, 0.140, 0.100), FO: (0.430, 0.450, 0.350), ST: (0.700, 0.610, 0.520), CD: (0.760, 0.720, 0.640), PR: (0.400, 0.480, 0.240), SI: (0.195, 0.262, 0.085), FI: (0.260, 0.290, 0.270)})
kit.TILE.update({MA: 2.4, CL: 1.9, CO: 1.0, BO: 1.7, RO: 0.9, BA: 1.6, FO: 5.0, ST: 2.0, CD: 2.0, PR: 9.0, SI: 1.5})
SX = (-1, 1)

# ---- misure ----------------------------------------------------------------------------------------------------------------
C = 10.16                                                               # dal centro all'asse delle coppe esterne (e dei lobi)
MURO_H, MURO_R = 10.30, 4.45                                            # filo esterno del muretto: mezzo quadrato e raggio del lobo
PRATO_H, PRATO_C, PRATO_R = 15.70, 9.20, 10.50                          # filo esterno del prato: stessa forma, più larga
PRATO_Z, CIMA, ACQUA, FONDO = 0.10, 0.62, -0.42, -0.74                  # quote: prato, muretto, acqua, fondo
#          raggio del labbro, quota del labbro, quota dell'orlo
FUNGO, GRANDE, ALTA = (1.60, 1.86, 2.50), (3.58, 1.85, 2.48), (1.87, 3.96, 4.475)
S = 0.28                                                                # mezzo spessore delle alette


# ---- attrezzi --------------------------------------------------------------------------------------------------------------
def quarto(gradi, cx=0.0, cy=0.0):
    """piano verticale che dal punto (cx, cy) va verso "gradi" (antiorari da est): d = distanza dal punto, x = di lato."""
    a = math.radians(gradi)
    kit.frame[:] = [cx, cy, -math.sin(a), math.cos(a), math.cos(a), math.sin(a)]


def lobi(h, c, r, n=18):
    """quadrato di mezzo lato h con un lobo tondo per lato (centro a c dall'asse, raggio r); o allarga tutto. Rende i punti (x, d) in giro."""
    def f(o):
        a, R = h + o, r + o
        x = math.sqrt(max(1e-6, R * R - (a - c) ** 2))
        t0 = math.atan2(a - c, x)
        q = [(a, a)] + [(R * math.cos(t0 + (math.pi - 2 * t0) * i / n), c + R * math.sin(t0 + (math.pi - 2 * t0) * i / n)) for i in range(n + 1)]
        return [(x * u - d * v, x * v + d * u) for u, v in ((1, 0), (0, 1), (-1, 0), (0, -1)) for x, d in q]
    return f


MURO, PRATO = lobi(MURO_H, C, MURO_R), lobi(PRATO_H, PRATO_C, PRATO_R, 26)


def giro(mat, pianta, livelli):
    """modanatura su tutto il giro, aperta sopra e sotto: livelli = [(z, o)]."""
    a = [[kit.P(x, z, d) for x, d in pianta(o)] for z, o in livelli]
    n = len(a[0])
    kit.add(mat, [p for r in a for p in r], [[n * j + i, n * j + (i + 1) % n, n * j + n + (i + 1) % n, n * j + n + i] for j in range(len(a) - 1) for i in range(n)])


def riga(punti, x, largo=0.016, mat=SO):
    """solco: nastrino scuro lungo i punti (d, z), sulle due facce a ±x del pezzo."""
    p = [np.array(q, float) for q in punti]
    n = len(p)
    for s in SX:
        v = []
        for i in range(n):
            t = p[min(i + 1, n - 1)] - p[max(i - 1, 0)]
            t = t / max(1e-9, np.linalg.norm(t)) * largo / 2
            v += [kit.P(s * (x + 0.003), p[i][1] + t[0], p[i][0] - t[1]), kit.P(s * (x + 0.003), p[i][1] - t[0], p[i][0] + t[1])]
        kit.add(mat, v, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(n - 1)])


def giunto(profilo, largo=0.014, mat=SO):
    """fuga fra due lastre: segue il profilo [(z, d)] sul piano di quarto()."""
    n = len(profilo)
    v = []
    for i, (z, d) in enumerate(profilo):
        a, b = profilo[max(i - 1, 0)], profilo[min(i + 1, n - 1)]
        t = np.array([b[0] - a[0], b[1] - a[1]], float)
        t = t / max(1e-9, np.linalg.norm(t)) * 0.004
        v += [kit.P(-largo / 2, z - t[1], d + t[0]), kit.P(largo / 2, z - t[1], d + t[0])]
    kit.add(mat, v, [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(n - 1)])


def rullo(d, z, r, t, mat=MA, seg=16, occhio=True):
    """capo arrotolato di una voluta: rotolo largo 2t, con la spirale incisa sui fianchi."""
    kit.tube(mat, (-t, z, d), (t, z, d), r, seg=seg)
    if occhio:
        riga([(d + r * (0.80 - 0.055 * i) * math.cos(0.62 * i), z + r * (0.80 - 0.055 * i) * math.sin(0.62 * i)) for i in range(12)], t, 0.013)


def mensola(contorno, w, canne, cavo, dentro, mat=MA):
    """fusto a volute largo 2w: il contorno (d, z) dal basso in alto è scavato davanti da "canne" scanalature; dentro = d della schiena."""
    p = [np.array(q, float) for q in contorno]
    n = len(p)
    sez, listello = [(-w, 0.0)], 0.07 * w
    passo = (2 * w - listello) / canne
    for c in range(canne):
        a = -w + listello + c * passo
        b = a + passo - listello
        sez += [(a, 0.0)] + [(a + (b - a) * t, cavo * math.sin(math.pi * t) ** 0.6) for t in (0.12, 0.35, 0.65, 0.88)] + [(b, 0.0)]
    sez.append((w, 0.0))
    v, m = [], len(sez)
    for i in range(n):
        t = p[min(i + 1, n - 1)] - p[max(i - 1, 0)]
        t = t / np.linalg.norm(t)
        giu = min(1.0, i / 2, (n - 1 - i) / 2)                           # le canne si chiudono ai due capi
        v += [kit.P(x, p[i][1] + t[0] * c * giu, p[i][0] - t[1] * c * giu) for x, c in sez]
    f = [[m * i + k, m * i + k + 1, m * i + m + k + 1, m * i + m + k] for i in range(n - 1) for k in range(m - 1)]
    kit.add(mat, v, f)
    for x in (-w, w):                                                   # fianchi
        kit.add(mat, [kit.P(x, z, d) for d, z in contorno] + [kit.P(x, contorno[-1][1], dentro), kit.P(x, contorno[0][1], dentro)], [list(range(n + 2))])


def tondo(mat, x, d, profilo, seg):
    """tornito attorno a un asse verticale, col verso dei livelli [(z, raggio)] dal basso in alto."""
    kit.lathe(mat, x, d, 0.0, profilo, seg=seg)


# ---- collisioni: pochi punti, scritti a parte -----------------------------------------------------------------------------------
def urto(anelli, coperchio=True, fondo=False):
    """contorni impilati [(x, z, d)...] solo per le collisioni."""
    K, n = scultura._COLL, len(anelli[0])
    k = len(K["v"])
    K["v"].extend(kit.P(*p) for a in anelli for p in a)
    K["f"].extend([[k + n * j + i, k + n * j + (i + 1) % n, k + n * j + n + (i + 1) % n, k + n * j + n + i] for j in range(len(anelli) - 1) for i in range(n)])
    for si, j in ((fondo, 0), (coperchio, len(anelli) - 1)):
        if si:
            K["f"].append([k + n * j + i for i in range(n)])


def urto_tondo(x, d, profilo, seg=12):
    urto([[(x + r * math.cos(2 * math.pi * i / seg), z, d + r * math.sin(2 * math.pi * i / seg)) for i in range(seg)] for z, r in profilo], True, True)


def urto_giro(pianta, livelli, coperchio=False):
    """urto() lungo una pianta a lobi: livelli = [(z, o)]."""
    urto([[(x, z, d) for x, d in pianta(o)] for z, o in livelli], coperchio)


# ---- vasca e muretto -------------------------------------------------------------------------------------------------------------
# profilo del muretto, da fuori a dentro: lastra, toro sporgente, gradino, piano, filetto verso l'acqua
CORDONE = [(0.440, 0.0), (0.443, 0.030), (0.455, 0.048), (0.480, 0.060), (0.515, 0.063), (0.550, 0.055), (0.577, 0.036), (0.590, 0.008), (0.592, -0.020)]
PIANO = [(0.592, -0.020), (0.604, -0.026), (0.606, -0.360), (0.618, -0.372), (0.620, -0.800), (0.612, -0.838), (0.590, -0.850), (0.470, -0.850), (0.464, -0.800)]


def vasca():
    giro(MA, MURO, [(-0.10, 0.0), (0.436, 0.0)])
    giro(SO, MURO, [(0.430, 0.004), (0.443, 0.006)])
    giro(MA, MURO, CORDONE + PIANO[1:])
    giro(SO, MURO, [(0.594, -0.0165), (0.605, -0.0215)])
    giro(MA, MURO, [(0.466, -0.800), (ACQUA + 0.10, -0.800)])
    giro(BA, MURO, [(ACQUA + 0.10, -0.800), (FONDO - 0.02, -0.800)])
    b = [kit.P(x, FONDO, d) for x, d in MURO(-0.79)]
    m = [(p[0] * 0.5, p[1] * 0.5, FONDO) for p in b]
    n = len(b)
    kit.add(FO, b + m + [(0.0, 0.0, FONDO)], [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)] + [[n + i, n + (i + 1) % n, 2 * n] for i in range(n)])
    # fughe: sui lati dritti quattro lastre e due copertine, nei lobi diciotto e nove
    lastra, copertina = [(0.0, 0.0), (0.436, 0.0)], CORDONE + PIANO[1:7]
    x0 = math.sqrt(MURO_R ** 2 - (MURO_H - C) ** 2)
    for k in range(4):
        a = math.radians(-90 + 90 * k)
        n_, u = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
        for s in SX:
            for i in range(5):
                p = n_ * MURO_H + u * s * (x0 + (MURO_H - x0) * i / 4)
                quarto(-90 + 90 * k, *p)
                if i < 4:
                    giunto(lastra)
                if i == 2:
                    giunto(copertina)
        for i in range(1, 18):
            g = -90 + 10 * i
            quarto(-90 + 90 * k + g, *(n_ * C))
            giunto([(z, MURO_R + o) for z, o in lastra])
            if i % 2 == 0:
                giunto([(z, MURO_R + o) for z, o in copertina])
    kit.set_origin()
    # collisioni: muro da tutte e due le parti e fondo in un pezzo solo (un fondo staccato usciva rovescio: ci si cadeva attraverso)
    q = lobi(MURO_H, C, MURO_R, 8)
    urto_giro(q, [(-0.10, 0.0), (0.42, 0.0), (0.50, 0.05), (0.60, 0.0), (CIMA, -0.80), (CIMA, -0.85), (FONDO, -0.85)], True)


# ---- coppe -----------------------------------------------------------------------------------------------------------------------
def labbro(coppa):
    """profilo della coppa [(z, raggio)]: sotto, labbro, fianco che si gonfia, orlo, poi dentro fino al fondo."""
    R, z0, z1 = coppa
    H, k = z1 - z0, (z1 - z0) / 0.64
    fuori = [(0.0, 0.010), (0.02, 0.0), (0.12, -0.004), (0.28, 0.016), (0.45, 0.045), (0.60, 0.082), (0.72, 0.120), (0.82, 0.162), (0.90, 0.210), (0.96, 0.262), (0.99, 0.310), (1.0, 0.350)]
    return [(z0 + H * s, R - o * k) for s, o in fuori]


def coppa(x, d, c, seg, lastre, piede):
    f = labbro(c)
    R, z0, z1 = c
    tondo(CO, x, d, [(z0 + 0.050, piede)] + [(z0 + 0.050, R - 0.16), (z0 + 0.010, R - 0.12), (z0 - 0.004, R - 0.06)] + f + [(z1 - 0.012, R - 0.44)], seg)
    tondo(BO, x, d, [(z1 - 0.012, R - 0.44), (z1 - 0.055, R - 0.50), (z1 - 0.075, R - 0.60), (z1 - 0.080, 0.05)], seg)
    for i in range(lastre):
        quarto(360 * (i + 0.5) / lastre, x, -d)
        giunto(f[1:], 0.013)
    kit.set_origin()
    urto_tondo(x, d, [(z0, R - 0.02), (z0 + 0.6 * (z1 - z0), R - 0.08), (z1, R - 0.35)], 16)


def boccia(x, d, r, zc, cima, base, seg):
    """palla schiacciata tagliata in piano, col foro del getto."""
    a, b = math.asin((base - zc) / r), math.asin((cima - zc) / r)
    q = [(zc + r * math.sin(a + (b - a) * i / 11), r * math.cos(a + (b - a) * i / 11)) for i in range(12)]
    tondo(BO, x, d, q[:-1] + [(cima - 0.012, q[-1][1] + 0.010), (cima, q[-1][1] - 0.012), (cima, 0.05)], seg)
    tondo(BR, x, d, [(cima - 0.05, 0.035), (cima + 0.035, 0.030), (cima + 0.040, 0.016)], 8)


# contorno (d, z) delle volute del piedistallo delle coppe esterne, dal basso
GAMBA = scultura.curva([(0.560, 0.500), (0.515, 0.610), (0.462, 0.740), (0.408, 0.880), (0.372, 1.020), (0.356, 1.170), (0.362, 1.340), (0.388, 1.500), (0.430, 1.640), (0.490, 1.755), (0.560, 1.840)], 3)


def fungo(k):
    """una delle quattro coppe esterne: dado a croce, quattro volute scanalate in diagonale, coppa, boccia."""
    a = math.radians(-90 + 90 * k)
    cx, cy = C * math.cos(a), C * math.sin(a)
    for q in range(4):
        quarto(45 + 90 * q, cx, cy)
        kit.box(CL, -0.290, 0.290, FONDO - 0.02, 0.440, 0.0, 0.620)
        kit.box(CL, -0.300, 0.300, 0.440, 0.480, 0.0, 0.635)
        mensola(GAMBA, 0.250, 3, 0.030, 0.0, CL)
        rullo(0.575, 0.605, 0.128, 0.268, CL)
        rullo(0.575, 1.800, 0.070, 0.262, CL, occhio=False)
        riga([(d - 0.055, z) for d, z in GAMBA[3:-3]], 0.250)
    kit.set_origin()
    coppa(cx, -cy, FUNGO, 48, 12, 0.30)
    boccia(cx, -cy, 0.42, 2.93, 3.19, 2.53, 24)
    for i in range(8):                                                  # ugelli della corona di zampilli
        t = math.radians(22.5 + 45 * i)
        tondo(BR, cx + CORONA * math.cos(t), -cy + CORONA * math.sin(t), [(2.42, 0.030), (2.535, 0.026), (2.540, 0.012)], 6)
    urto_tondo(cx, -cy, [(FONDO, 0.62), (0.48, 0.62), (0.70, 0.55), (1.10, 0.42), (1.86, 0.55)], 8)
    urto_tondo(cx, -cy, [(2.50, 0.25), (2.93, 0.42), (3.19, 0.33)], 8)


CORONA = 0.80                                                           # raggio della corona di zampilli attorno alla boccia

# ---- gruppo di mezzo --------------------------------------------------------------------------------------------------------------
_c = scultura.curva
# profilo di un'aletta nel suo piano: (distanza dal centro, z). Letto sulle foto raddrizzate, uguale entro 3 cm in tutte
SPALLA = _c([(4.440, 0.520), (4.365, 0.640), (4.285, 0.780), (4.205, 0.950), (4.145, 1.130), (4.110, 1.330), (4.100, 1.530), (4.112, 1.720), (4.150, 1.900), (4.215, 2.060), (4.290, 2.170)], 3)
GOLA = _c([(4.160, 2.800), (4.060, 2.930), (3.985, 3.080), (3.940, 3.260), (3.920, 3.460), (3.925, 3.650), (3.965, 3.810), (4.050, 3.910), (4.150, 3.930)], 3)
NASTRO = _c([(4.200, 4.205), (4.060, 4.195), (3.930, 4.140), (3.820, 4.040), (3.740, 3.900), (3.685, 3.730), (3.660, 3.600)], 3)
SCHIENA = _c([(3.625, 3.560), (3.605, 3.850), (3.565, 4.180), (3.500, 4.500), (3.400, 4.800), (3.255, 5.090), (3.085, 5.330), (2.900, 5.510), (2.715, 5.615), (2.530, 5.658), (2.370, 5.635), (2.260, 5.585)], 3)
PANCIA = _c([(2.330, 5.190), (2.430, 5.140), (2.555, 4.980), (2.645, 4.760), (2.705, 4.500), (2.738, 4.200), (2.745, 3.900), (2.730, 3.620), (2.685, 3.360), (2.595, 3.110), (2.450, 2.890), (2.260, 2.720), (2.060, 2.620)], 3)
ARCO = _c([(2.850, 0.690), (2.845, 0.820), (2.800, 1.010), (2.705, 1.200), (2.550, 1.375), (2.345, 1.500), (2.100, 1.550), (1.850, 1.525), (1.640, 1.425), (1.480, 1.260), (1.385, 1.060), (1.360, 0.870), (1.400, 0.720)], 3)
COLLO = _c([(1.600, 2.600), (1.500, 2.680), (1.400, 2.800), (1.325, 2.960), (1.275, 3.160), (1.258, 3.380), (1.275, 3.590), (1.330, 3.770), (1.430, 3.900), (1.540, 3.985)], 3)


def aletta(k):
    quarto(45 + 90 * k)
    w = lambda mat, t, p: kit.wedge(mat, -t, t, p)
    # sotto: dado sull'acqua, spalla, arco verso il piedistallo di mezzo
    w(MA, S + 0.012, [(2.780, FONDO - 0.02), (4.470, FONDO - 0.02), (4.470, 0.440), (2.780, 0.440)])
    w(MA, S, [(2.800, 0.430), (4.440, 0.430)] + SPALLA + [(4.200, 2.420), (3.640, 2.440), (3.640, 1.880), (0.700, 1.880), (0.700, 0.430), (1.400, 0.430)] + ARCO[::-1] + [(2.850, 0.620), (2.800, 0.520)])
    # sopra: dalla vasca grande fino al ricciolo in cima
    w(MA, S, [(3.200, 1.900), (3.640, 1.900), (3.640, 2.440), (4.300, 2.470), (4.270, 2.640)] + GOLA + [(4.200, 3.950)] + NASTRO + SCHIENA + [(2.250, 5.350)] + PANCIA + [(2.060, 2.300)])
    # rotoli: piede, doppio ricciolo all'altezza della vasca, ricciolo di mezzo, naso
    rullo(4.500, 0.525, 0.088, S + 0.045)
    rullo(4.275, 2.275, 0.140, S + 0.045)
    rullo(4.290, 2.660, 0.150, S + 0.045)
    rullo(4.175, 2.865, 0.075, S + 0.030, occhio=False)
    rullo(4.195, 4.045, 0.162, S + 0.040)
    rullo(2.285, 5.475, 0.150, S + 0.006)
    rullo(2.285, 5.235, 0.098, S + 0.006)
    rullo(2.880, 0.580, 0.100, S + 0.012, occhio=False)
    rullo(1.480, 0.610, 0.165, S + 0.012, CL)
    # solchi che corrono lungo gli orli, riquadri incisi
    x = S
    riga([(d + 0.105, z - 0.02) for d, z in PANCIA[4:-2]], x)
    riga(_c([(2.420, 5.420), (2.520, 5.400), (2.700, 5.330), (2.900, 5.160), (3.090, 4.900), (3.240, 4.580), (3.340, 4.220), (3.410, 3.800), (3.460, 3.400), (3.520, 3.020), (3.640, 2.740), (3.830, 2.545), (4.020, 2.470), (4.170, 2.450)], 3), x)
    riga([(d - 0.10, z) for d, z in SPALLA[3:-6]], x)
    riga([(2.780, 2.740), (3.380, 2.740)], x)
    riga(_c([(2.780, 2.740), (2.870, 3.050), (2.905, 3.450), (2.915, 3.900), (2.900, 4.330)], 3), x)
    riga(_c([(3.380, 2.740), (3.330, 3.150), (3.265, 3.600), (3.210, 4.000), (3.140, 4.340)], 3), x)
    riga([(2.780, 4.340), (3.400, 4.340)], x, 0.010)
    riga([(3.120, 0.600), (4.020, 0.600)], x)
    riga(_c([(4.020, 0.600), (3.860, 0.900), (3.740, 1.300), (3.700, 1.700), (3.735, 2.050), (3.830, 2.300)], 3), x)
    riga([(3.120, 0.600), (3.120, 0.980)], x)
    riga([(2.800, 0.436), (4.440, 0.436)], x + 0.012, 0.012)
    # pietra bagnata sotto la vasca grande: l'acqua corre lungo la coppa e segna l'aletta con un bordo netto
    m = [(3.600, 1.860), (3.590, 1.640), (3.510, 1.420), (3.370, 1.220), (3.170, 1.040), (2.960, 0.930)] + ARCO[4:23] + [(2.050, 1.860)]
    for s in SX:
        kit.add(BA, [kit.P(s * (S + 0.0015), z, d) for d, z in m], [list(range(len(m)))])
    # palla fra l'aletta e il piedistallo alto, dado e mensola del piedistallo
    rullo(1.810, 2.690, 0.170, 0.250)
    w(CL, 0.290, [(0.0, FONDO - 0.02), (1.480, FONDO - 0.02), (1.480, 0.420), (0.0, 0.420)])
    mensola(COLLO, 0.250, 3, 0.030, 0.50)
    riga([(d - 0.075, z) for d, z in COLLO[4:-4]], 0.250)
    rullo(1.560, 2.640, 0.110, 0.262, occhio=False)
    # bocca del getto che va nella coppa alta
    kit.tube(BR, (0.0, 5.345, 2.360), (0.0, 5.365, 2.130), 0.030, 0.026, 8)
    pesce()
    # collisioni
    K = scultura._COLL
    q = [(2.780, FONDO), (4.500, FONDO), (4.500, 0.500), (4.110, 1.300), (4.200, 2.050), (4.420, 2.300), (4.420, 2.750), (3.940, 3.200), (3.940, 3.700), (4.330, 4.000), (4.200, 4.200), (3.560, 4.200), (3.250, 5.090),
         (2.700, 5.620), (2.150, 5.500), (2.180, 5.200), (2.640, 4.760), (2.740, 3.900), (2.590, 3.110), (2.060, 2.500), (1.350, 2.500), (1.350, 0.420), (1.480, 0.420), (1.480, 1.250), (2.100, 1.550), (2.780, 1.050)]
    o, n = len(K["v"]), len(q)
    K["v"].extend(kit.P(s * S, z, d) for s in SX for d, z in q)
    K["f"].extend([list(range(o, o + n)), list(range(o + n, o + 2 * n))] + [[o + i, o + (i + 1) % n, o + n + (i + 1) % n, o + n + i] for i in range(n)])
    kit.set_origin()


def nastro_grosso(mat, punti, lati=12):
    """corpo a sezione ovale lungo una linea nel piano dell'aletta: punti = [(d, z, mezzo spessore, mezza larghezza)]; capi tondi."""
    p = [np.array(q, float) for q in punti]
    n, v = len(p), []
    for i in range(n):
        t = p[min(i + 1, n - 1)][:2] - p[max(i - 1, 0)][:2]
        t = t / np.linalg.norm(t)
        for j in range(lati):
            a = 2 * math.pi * j / lati
            c, s = math.cos(a), math.sin(a)
            c, s = math.copysign(abs(c) ** 0.8, c), math.copysign(abs(s) ** 0.8, s)
            v.append(kit.P(p[i][3] * c, p[i][1] + t[0] * p[i][2] * s, p[i][0] - t[1] * p[i][2] * s))
    kit.add(mat, v, [[i * lati + k, i * lati + (k + 1) % lati, (i + 1) * lati + (k + 1) % lati, (i + 1) * lati + k] for i in range(n - 1) for k in range(lati)]
            + [list(range(lati))[::-1], list(range((n - 1) * lati, n * lati))])


def pesce():
    """il pesce di marmo rosa: corpo a C liscio con la punta tonda in fuori, la pinna a foglia dentro, il cuneo che lo tiene; dietro, due cannelle di bronzo."""
    l = [(4.425, 4.800, 0.020, 0.030), (4.402, 4.822, 0.062, 0.090), (4.330, 4.868, 0.088, 0.128), (4.200, 4.922, 0.096, 0.155), (4.020, 4.930, 0.092, 0.170), (3.860, 4.880, 0.088, 0.176), (3.735, 4.775, 0.084, 0.176),
         (3.655, 4.630, 0.082, 0.176), (3.640, 4.460, 0.080, 0.176), (3.685, 4.315, 0.080, 0.170), (3.790, 4.232, 0.078, 0.155), (3.920, 4.205, 0.060, 0.125), (4.040, 4.215, 0.026, 0.070)]
    fitto = lambda q: [tuple(np.interp(t, range(len(q)), [e[j] for e in q]) for j in range(4)) for t in np.arange(0, len(q) - 0.99, 0.5)]
    nastro_grosso(RO, fitto([(d, z, a * 1.10, b) for d, z, a, b in l]))
    nastro_grosso(RO, fitto([(3.790, 4.215, 0.040, 0.120), (3.900, 4.275, 0.078, 0.145), (4.010, 4.350, 0.116, 0.150), (4.125, 4.435, 0.122, 0.140), (4.225, 4.508, 0.096, 0.112), (4.300, 4.560, 0.052, 0.068), (4.332, 4.580, 0.014, 0.024)]))
    kit.wedge(RO, -0.170, 0.170, [(3.620, 3.700), (3.700, 3.840), (3.790, 4.000), (3.920, 4.130), (3.900, 4.200), (3.700, 4.330), (3.600, 4.420), (3.560, 4.200)])
    kit.box(BR, -0.115, 0.115, 4.880, 4.945, 3.330, 3.500)
    for s in SX:
        kit.tube(BR, (s * 0.075, 4.915, 3.480), (s * 0.075, 5.005, 3.650), 0.026, seg=8)
        kit.tube(BR, (s * 0.075, 5.000, 3.640), (s * 0.075, 5.035, 3.715), 0.034, 0.028, 8)


def centro():
    # nocciolo fra le mensole: sotto è sempre bagnato
    tondo(BA, 0, 0, [(FONDO - 0.02, 1.02), (0.400, 1.02), (0.420, 0.98), (0.480, 0.94), (0.800, 0.86), (1.200, 0.84), (1.550, 0.92), (1.800, 1.12), (1.900, 1.30)], 16)
    coppa(0, 0, GRANDE, 80, 24, 0.90)
    tondo(MA, 0, 0, [(2.380, 1.16), (2.700, 1.16), (2.720, 1.08), (2.900, 0.98), (3.200, 0.92), (3.500, 0.93), (3.750, 1.02), (3.920, 1.20), (4.010, 1.30)], 16)
    coppa(0, 0, ALTA, 56, 16, 0.60)
    boccia(0, 0, 0.56, 5.060, 5.450, 4.520, 32)
    for d, *_ in VENTAGLI:                                              # bocche dei ventagli d'acqua nella vasca grande
        for k in range(4):
            a = math.radians(90 * k)
            tondo(BR, d * math.cos(a), d * math.sin(a), [(2.38, 0.04), (2.50, 0.034), (2.505, 0.015)], 6)
    urto_tondo(0, 0, [(FONDO, 1.05), (0.42, 1.05), (1.85, 1.0)], 8)
    urto_tondo(0, 0, [(2.45, 1.2), (3.20, 0.95), (3.96, 1.3)], 8)
    urto_tondo(0, 0, [(4.44, 0.35), (5.06, 0.56), (5.45, 0.40)], 8)


VENTAGLI = [(2.55, 1.05)]                                               # distanza dal centro e altezza degli zampilli a ventaglio, uno per lato


# ---- prato --------------------------------------------------------------------------------------------------------------------------
SIEPI = [(-14.35, -14.35, 1.48, 1.80), (-14.35, 14.35, 1.52, 1.82), (14.45, -14.45, 1.25, 1.72), (14.45, 14.45, 1.12, 1.66)]     # x, d, raggio, cima: foto aerea del 2023 e foto da terra


def prato():
    giro(ST, MURO, [(0.108, 0.0), (0.112, 0.40), (0.060, 0.43)])           # lastre al piede del muretto
    a, b = lobi(MURO_H, C, MURO_R, 26)(0.42), PRATO(-0.17)
    n, giri = len(a), 5
    v = [kit.P(p[0] + (q[0] - p[0]) * j / giri, PRATO_Z, p[1] + (q[1] - p[1]) * j / giri) for j in range(giri + 1) for p, q in zip(a, b)]
    kit.add(PR, v, [[n * j + i, n * j + (i + 1) % n, n * j + n + (i + 1) % n, n * j + n + i] for j in range(giri) for i in range(n)])
    giro(CD, PRATO, [(PRATO_Z - 0.05, -0.180), (0.150, -0.180), (0.165, -0.165), (0.165, -0.020), (0.150, 0.0), (-0.200, 0.0)])
    q0, q1 = lobi(MURO_H, C, MURO_R, 8), lobi(PRATO_H, PRATO_C, PRATO_R, 8)
    urto([[(x, PRATO_Z, d) for x, d in q0(0.0)], [(x, PRATO_Z, d) for x, d in q1(-0.18)], [(x, 0.16, d) for x, d in q1(-0.15)], [(x, 0.16, d) for x, d in q1(0.0)], [(x, -0.2, d) for x, d in q1(0.0)]], False)
    for x, d, r, z in SIEPI:
        rng = random.Random(int(r * 100))
        seg, liv = 22, [(0.50, 0.40), (0.44, 0.74), (0.52, 0.92), (0.72, 1.0), (0.98, 1.0), (z - 0.46, 0.97), (z - 0.22, 0.89), (z - 0.08, 0.74), (z - 0.02, 0.48), (z, 0.16)]
        g = [[(x + r * k * rng.uniform(0.965, 1.035) * math.cos(2 * math.pi * i / seg), q + rng.uniform(-0.02, 0.02), d + r * k * rng.uniform(0.965, 1.035) * math.sin(2 * math.pi * i / seg)) for i in range(seg)] for q, k in liv]
        kit.add(SI, [kit.P(*p) for a_ in g for p in a_], [[seg * j + i, seg * j + (i + 1) % seg, seg * j + seg + (i + 1) % seg, seg * j + seg + i] for j in range(len(g) - 1) for i in range(seg)] + [list(range(seg))[::-1], list(range(seg * (len(g) - 1), seg * len(g)))])
        tondo(BR, x, d, [(0.0, 0.10), (0.60, 0.08)], 7)
        urto_tondo(x, d, [(PRATO_Z, r * 0.95), (z, r * 0.9)], 10)
    recinto()


def recinto():
    """archetti di filo di ferro accavallati lungo il cordolo, alti una quarantina di centimetri."""
    p = PRATO(-0.42)
    p = [np.array(q) for q in p + p[:1]]
    s = np.r_[0, np.cumsum([np.linalg.norm(b - a) for a, b in zip(p, p[1:])])]
    n = round(s[-1] / 0.56)
    punto = lambda t: np.array([np.interp(t % s[-1], s, [q[j] for q in p]) for j in (0, 1)])
    lati, passi = 3, 7
    for i in range(n):
        t = s[-1] * i / n
        a, b = punto(t), punto(t + 0.98)
        if min(math.hypot(a[0] - x, a[1] - d) - r for x, d, r, _ in SIEPI) < 0.1:
            continue
        v = []
        for j in range(passi + 1):
            q = math.pi * j / passi
            c = (a + b) / 2 + (a - b) / 2 * math.cos(q)
            h, r = PRATO_Z - 0.03 + 0.43 * math.sin(q) ** 0.75, 0.007
            tang = np.array([math.sin(q), math.cos(q)])
            u = (b - a) / max(1e-6, np.linalg.norm(b - a))
            for k in range(lati):
                e = 2 * math.pi * k / lati
                v.append(kit.P(c[0] - u[0] * tang[1] * r * math.cos(e) - u[1] * r * math.sin(e), h + tang[0] * r * math.cos(e), c[1] - u[1] * tang[1] * r * math.cos(e) + u[0] * r * math.sin(e)))
        kit.add(FI, v, [[lati * j + k, lati * j + (k + 1) % lati, lati * j + lati + (k + 1) % lati, lati * j + lati + k] for j in range(passi) for k in range(lati)])


# ---- colori ---------------------------------------------------------------------------------------------------------------------------
def giro_coppe(ob):
    """le coppe hanno la texture avvolta attorno: u = metri lungo il giro, v = dal labbro all'orlo, così le colature ocra stanno sul labbro."""
    me, k = ob.data, ob.data.materials.find(CO)
    uv = me.uv_layers[0].data
    for p in me.polygons:
        if p.material_index != k:
            continue
        c = p.center
        fuori = max(abs(c.x), abs(c.y)) > 6
        cx, cy = (0.0, 0.0) if not fuori else (math.copysign(C, c.x), 0.0) if abs(c.x) > abs(c.y) else (0.0, math.copysign(C, c.y))
        R, z0, z1 = FUNGO if fuori else GRANDE if c.z < 3 else ALTA
        a0 = math.atan2(c.y - cy, c.x - cx)
        giri = max(1, round(2 * math.pi * R / 2.5))
        for li in p.loop_indices:
            q = me.vertices[me.loops[li].vertex_index].co
            a = math.atan2(q.y - cy, q.x - cx)
            a += 2 * math.pi * round((a0 - a) / (2 * math.pi))
            uv[li].uv = (a / (2 * math.pi) * giri, 0.04 + 0.90 * min(1.0, max(0.0, (q.z - z0) / (z1 - z0))))


def diagonali(ob):
    """le facce in piedi prendono la texture nel verso in cui guardano, a scatti di 45 gradi: con la proiezione sugli assi i pezzi in diagonale
    cambiavano verso da una faccia all'altra."""
    me = ob.data
    chi = {me.materials.find(m): kit.TILE[m] for m in (MA, CL, BA)}
    uv = me.uv_layers[0].data
    for p in me.polygons:
        t = chi.get(p.material_index)
        if t is None or abs(p.normal.z) > 0.75:
            continue
        a = round(math.atan2(p.normal.y, p.normal.x) / (math.pi / 4)) * math.pi / 4
        c, s = math.cos(a), math.sin(a)
        for li in p.loop_indices:
            q = me.vertices[me.loops[li].vertex_index].co
            uv[li].uv = ((q.y * c - q.x * s) / t + 0.13 * round(a * 4 / math.pi), q.z / t)


def texture():
    rng = np.random.default_rng(1975)
    n = 256

    def morbido(cx, cy):
        """rumore a macchie larghe, che si ripete senza giunte."""
        a = rng.uniform(-1, 1, (cy, cx))
        y, x = (np.mgrid[0:n, 0:n] + 0.5) / n
        gx, gy = x * cx - 0.5, y * cy - 0.5
        ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int)
        s = lambda t: t * t * (3 - 2 * t)
        fx, fy = s(gx - ix), s(gy - iy)
        B = lambda i, j: a[(iy + j) % cy, (ix + i) % cx]
        return (B(0, 0) * (1 - fx) + B(1, 0) * fx) * (1 - fy) + (B(0, 1) * (1 - fx) + B(1, 1) * fx) * fy

    base = lambda nome, a: np.array(kit.COLORS[nome]) * (1 + morbido(5, 4) * a + morbido(18, 16) * a * 0.7 + morbido(50, 50) * a * 0.5 + rng.uniform(-0.018, 0.018, (n, n)))[..., None]
    mischia = lambda t, m, c: t * (1 - m[..., None]) + np.array(c) * m[..., None]

    def venato(nome, a, vena, forza, colature):
        """marmo chiaro: vene sottili di sbieco, e colature grigie che scendono dove l'acqua scola."""
        def f(u, v):
            t = base(nome, a)
            q = np.abs(morbido(4, 7) + 0.45 * morbido(11, 13) + 0.2 * morbido(30, 30))
            t = mischia(t, np.clip(1 - q / 0.055, 0, 1) * forza, vena)
            c = np.clip(morbido(34, 3) + 0.6 * morbido(12, 4) - 0.35, 0, 0.7) * colature
            return mischia(t, c, (0.400, 0.385, 0.345))
        return f

    def coppa_(u, v):
        t = venato(CO, 0.045, (0.660, 0.560, 0.450), 0.14, 0.10)(u, v)
        m = 0.10 * morbido(24, 5) + 0.07 * morbido(9, 4)
        t = mischia(t, np.clip((0.34 + m - v) / 0.30, 0, 1) * 0.55, (0.630, 0.480, 0.310))      # ocra sul labbro
        t = mischia(t, np.clip((0.055 + 0.3 * m - v) / 0.04, 0, 1) * 0.55, (0.330, 0.290, 0.220))
        return mischia(t, np.clip((v + m - 0.80) / 0.20, 0, 1) * 0.35, (0.860, 0.845, 0.800))      # calcare sull'orlo

    def bagnata(u, v):
        t = base(BA, 0.09)
        return mischia(t, np.clip(morbido(40, 3) + 0.4 * morbido(14, 5) - 0.1, 0, 0.8) * 0.55, (0.250, 0.250, 0.215))

    def erba(u, v):
        t = base(PR, 0.09) * (1 + rng.uniform(-0.13, 0.13, (n, n)))[..., None]
        return mischia(t, np.clip(morbido(7, 7) + 0.7 * morbido(19, 19) + 0.35 * morbido(50, 50) - 0.62, 0, 0.5) * 0.9, (0.540, 0.440, 0.300))      # chiazze secche

    def foglie(u, v):
        t = base(SI, 0.10)
        q = morbido(64, 64) + 0.5 * morbido(100, 100)
        return t * (1 + 0.55 * np.clip(q, -0.8, 1.0))[..., None]

    fai = lambda nome, f: dipingi(nome, n, f, "lecce_fontana_" + nome.split("_", 1)[1])
    unita = lambda nome, a: (lambda u, v: base(nome, a))
    return {MA: fai(MA, venato(MA, 0.050, (0.640, 0.615, 0.560), 0.16, 0.50)), CL: fai(CL, venato(CL, 0.070, (0.560, 0.540, 0.490), 0.12, 0.90)), CO: fai(CO, coppa_), BO: fai(BO, venato(BO, 0.045, (0.660, 0.560, 0.460), 0.16, 0.18)), RO: fai(RO, venato(RO, 0.070, (0.690, 0.590, 0.540), 0.40, 0.10)),
            BA: fai(BA, bagnata), FO: fai(FO, unita(FO, 0.14)), ST: fai(ST, unita(ST, 0.08)), CD: fai(CD, unita(CD, 0.07)), PR: fai(PR, erba), SI: fai(SI, foglie)}


# ---- acqua e luogo ----------------------------------------------------------------------------------------------------------------------
def acqua():
    """campo "fontana" di world.json: punti in (x, d) come nel modello."""
    z = lambda v: f"{v:.3f}".rstrip("0").rstrip(".") if abs(v) > 5e-4 else "0"
    voci = lambda l: ";".join(",".join(z(v) for v in q) for q in l)
    dir4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    diag = [(math.sqrt(0.5) * a, math.sqrt(0.5) * b) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    fuori = [(C * a, C * b) for a, b in dir4]
    orlo = lambda c: c[0] - 0.35 * (c[2] - c[1]) / 0.64 + 0.012
    zampilli = [(0, 0, 5.47, 4.55, 0.42)] + [(x, d, 3.21, h, 0.26) for (x, d), h in zip(fuori, (1.95, 2.10, 2.25, 2.15))]
    zampilli += [(x + CORONA * math.cos(t), d + CORONA * math.sin(t), 2.54, 0.50, 0.34) for x, d in fuori for t in (math.radians(22.5 + 45 * i) for i in range(8))]
    zampilli += [(r * a, r * b, 2.505, h, 0.62) for r, h in VENTAGLI for a, b in dir4]
    archi = []
    for a, b in diag:                                                   # partenza x, d, z; caduta x, d, z; quanto sale sopra la partenza
        archi.append((2.12 * a, 2.12 * b, 5.365, 1.62 * a, 1.62 * b, ALTA[2], 0.03))
        for s in SX:
            u, w = -b * 0.075 * s, a * 0.075 * s
            archi.append((3.72 * a + u, 3.72 * b + w, 5.04, 5.02 * a + 1.6 * u, 5.02 * b + 1.6 * w, ACQUA, 0.09))
    veli = [(x, d, FUNGO[1], FUNGO[0], ACQUA) for x, d in fuori] + [(0, 0, GRANDE[1], GRANDE[0], ACQUA), (0, 0, ALTA[1], ALTA[0], GRANDE[2])]
    specchi = [(x, d, FUNGO[2] + 0.004, orlo(FUNGO)) for x, d in fuori] + [(0, 0, GRANDE[2] + 0.004, orlo(GRANDE)), (0, 0, ALTA[2] + 0.004, orlo(ALTA))]
    fari = [(0, 2.0, 3.0), (2.0, 0, 3.0), (0, -2.0, 3.0), (-2.0, 0, 3.0)] + [(5.15 * a, 5.15 * b, 1.5) for a, b in diag]
    return {"raggio": 9.4, "specchio": voci(lobi(MURO_H, C, MURO_R, 10)(-0.80)), "acqua": ACQUA, "specchi": voci(specchi), "zampilli": voci(zampilli), "archi": voci(archi), "veli": voci(veli),
            "fari": voci(fari), "coloreFari": "0.16,0.62,1", "luce": voci([(3.0 * a, 3.0 * b, 0.10, 6.5) for a, b in dir4])}


def luogo():
    a = math.radians(-VERSO)                                            # heading in senso orario
    palme = [(-12.03, 27.68), (6.57, 29.18), (-25.35, 12.68), (21.45, 15.98), (26.55, 3.98), (24.57, -11.32), (-22.65, -16.12), (-7.47, -27.82), (12.15, -26.32)]     # est, nord: foto aerea 2023, alte 3-4 m
    c, s = math.cos(a), math.sin(a)

    def terra(p):                                                       # (x, d) del modello -> est, nord dal luogo
        return ";".join(f"{x * c + d * s:.2f},{x * s - d * c:.2f}" for x, d in p)
    largo = terra(lobi(PRATO_H, PRATO_C, PRATO_R, 6)(0.0))
    return {"scavo": terra(lobi(MURO_H, C, MURO_R, 6)(-0.45)), "clearArea": largo, "ingombro": largo,
            "arredi": ";".join(f"palma_4:{e * c + n * s:.2f},{n * c - e * s:.2f},{0.72 + 0.05 * (i % 4):.2f}" for i, (e, n) in enumerate(palme)), "fontana": acqua()}


def main():
    if "luogo" in sys.argv:
        print("LUOGO " + json.dumps(luogo(), ensure_ascii=False))
        return
    kit.start()
    sol = scultura.collisioni_inizio()
    sol(False)
    vasca()
    for k in range(4):
        fungo(k)
        aletta(k)
    centro()
    prato()
    ob = kit.build(ID)
    if "bozza" not in sys.argv:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=FONDO - 0.05))
    scultura.collisioni_fine(ID + "_collisioni")
    giro_coppe(ob)
    diagonali(ob)
    scultura.vesti(ob, texture())
    ob["lod1_min"] = 0.45
    ob["lod1_fermi"] = ",".join((FO, PR, ST, CD, BA))
    ob["lod1_via"] = ",".join((FI, BR))
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
