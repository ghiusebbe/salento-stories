"""
Cappella di San Paolo (la chiesetta delle tarantate), Galatina: una stanza al piano terra di Palazzo Tondi-Vignola, corso Garibaldi 5-9.
Rifatta a dicembre 2026 dalle foto (.claude/skills/salento-modelli-3d/monumenti-da-foto.md): la chiesetta isolata di prima non esiste.

    blender -b Modelli/galatina_cappella.blend --python Modelli/galatina_cappella.py          ("-- bozza" salta la pulizia finale)
    blender -b Modelli/galatina_cappella.blend --python Tools/blender_landmark.py -- esporta

Misure: cinque foto della facciata incrociate con Tools/fotocamera_foto.py (scarto medio 1-3,5 pixel), scala dalla larghezza sull'ortofoto
(14,8 m). Fonti e parti stimate: Tools/sorgenti/galatina_cappella/LEGGIMI.md. Unità: metri; x dall'asse del portone, z dalla soglia,
d sporgenza dal muro. La cappella è la porta di destra (civico 5): si entra; dall'androne si passa nella corte, col pozzo di San Paolo.
"""
import math
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
from kit import ball, box, disc, half_disc, lathe, prism, tube, wedge  # noqa: E402
from scultura import arco, arco_muro, chiocciola, curva, nastro, posa  # noqa: E402

ID = "galatina_cappella"
TERRA = 0.10                                               # la soglia è un gradino sopra la strada
ASSE_X, FILO = -4.42, 1.0                                  # asse del portone e filo del muro nel .blend: il luogo è 1 m davanti alla porta della cappella
CAMP = 4.42                                                # asse delle campate laterali (porta, ovale, finestra)
MEZZA, TESTA = 7.40, 6.32                                  # mezza facciata; da dove cominciano le testate bugnate
FONDO = -22.5                                              # il lotto finisce qui; la corte sta prima
M, ME, CO, OM, FI, RU, ZO = "gsp_muro", "gsp_membri", "gsp_cornice", "gsp_ombra", "gsp_figure", "gsp_ruvido", "gsp_zoccolo"
SC, SO, BU, GI, FE, LE, VE, LU, CA, TE = "gsp_scritte", "gsp_sporco", "gsp_buio", "gsp_giunti", "gsp_ferro", "gsp_legno", "gsp_vetro", "gsp_lume", "gsp_calce", "gsp_tetto"
IN, UM, CT, CH, TU, TO, OR, SP, PZ, CC, FO = ("gsp_intonaco", "gsp_umido", "gsp_cotto", "gsp_chianche", "gsp_turchese", "gsp_tovaglia", "gsp_tenda",
                                              "gsp_tela", "gsp_affresco", "gsp_coccio", "gsp_foglie")
BI, VI, GL, MU, AL, SA, MV, MA, MB = ("gsp_bianco", "gsp_viola", "gsp_giallino", "gsp_muffa", "gsp_altare", "gsp_sabbia", "gsp_verde", "gsp_marmo", "gsp_lapide")
CT2, CT3, LS, LN, LN2, CR, RO, RO2, AZ, OT = ("gsp_cotto_scuro", "gsp_cotto_chiaro", "gsp_legno_nero", "gsp_noce", "gsp_noce_scuro", "gsp_carta", "gsp_rosso", "gsp_mogano",
                                              "gsp_celeste", "gsp_ottone")
UC, MR, FO2, LG = "gsp_umido_chiaro", "gsp_marmo_rosa", "gsp_foglie_chiare", "gsp_leggenda"
kit.COLORS.update({
    LG: (0.93, 0.89, 0.78), FO2: (0.27, 0.40, 0.27), UC: (0.83, 0.78, 0.68), MR: (0.62, 0.50, 0.42), BI: (0.93, 0.92, 0.88), VI: (0.64, 0.59, 0.60), GL: (0.90, 0.84, 0.67), MU: (0.45, 0.42, 0.39), AL: (0.86, 0.81, 0.70), SA: (0.80, 0.73, 0.60), MV: (0.22, 0.42, 0.33),
    MA: (0.58, 0.58, 0.55), MB: (0.68, 0.71, 0.69), CT2: (0.65, 0.395, 0.285), CT3: (0.72, 0.445, 0.32), LS: (0.15, 0.115, 0.10), LN: (0.29, 0.16, 0.11), LN2: (0.21, 0.115, 0.09),
    CR: (0.93, 0.89, 0.78), RO: (0.70, 0.13, 0.18), RO2: (0.36, 0.12, 0.10), AZ: (0.16, 0.56, 0.70), OT: (0.62, 0.50, 0.28),
    M: (0.88, 0.79, 0.66), ME: (0.85, 0.76, 0.63), SO: (0.63, 0.55, 0.44), SC: (0.22, 0.18, 0.14), CO: (0.56, 0.51, 0.43), OM: (0.40, 0.33, 0.26), FI: (0.82, 0.75, 0.62), RU: (0.78, 0.69, 0.55),
    ZO: (0.73, 0.65, 0.53), BU: (0.07, 0.065, 0.07), GI: (0.38, 0.32, 0.25), FE: (0.10, 0.10, 0.11), LE: (0.34, 0.24, 0.16), VE: (0.17, 0.20, 0.23),
    LU: (0.95, 0.90, 0.74), CA: (0.88, 0.83, 0.73), TE: (0.74, 0.69, 0.60), IN: (0.90, 0.86, 0.74), UM: (0.74, 0.69, 0.62), CT: (0.69, 0.42, 0.30),
    CH: (0.72, 0.68, 0.59), TU: (0.15, 0.31, 0.41), TO: (0.95, 0.95, 0.93), OR: (0.80, 0.61, 0.32), SP: (0.5, 0.3, 0.2), PZ: (0.4, 0.4, 0.6),
    CC: (0.58, 0.36, 0.25), FO: (0.17, 0.29, 0.18),
})
kit.TILE.update({M: 3.4, ME: 2.4, CO: 3.0, SC: 1.0, SO: 2.4, OM: 2.0, FI: 1.5, RU: 1.5, ZO: 2.2, BU: 1.0, GI: 1.0, FE: 1.0, LE: 1.2, VE: 1.0, LU: 1.0, CA: 4.0, TE: 4.0, IN: 4.0, UM: 2.0,
                 CT: 1.6, CT2: 1.6, CT3: 1.6, UC: 3.0, FO2: 0.6, MR: 1.0, BI: 4.0, VI: 4.0, GL: 2.0, MU: 1.0, AL: 2.0, SA: 2.0, MV: 0.8, MA: 1.4, MB: 1.2, LS: 1.2, LN: 1.2, LN2: 1.2,
                 CR: 1.0, RO: 1.0, RO2: 1.0, AZ: 1.0, OT: 1.0, CH: 2.4, TU: 1.6, TO: 1.0, OR: 0.5, SP: 1.0, PZ: 1.0, CC: 1.0, FO: 0.6})
kit.FLAT_SHEETS += (SC,)                                     # lettere piatte: il verso delle facce non va ricalcolato


def X(s, a, b):
    return (s * a, s * b) if s > 0 else (-b, -a)


# ---- muri con le aperture -----------------------------------------------------------------------------------------------
def muro_ovale(mat, x0, x1, z0, z1, cx, cz, a, b, d0, d1, n=32):
    """pezzo di muro con un foro ovale passante."""
    ang = sorted({round(2 * math.pi * i / n, 6) for i in range(n)} | {round(math.atan2(z - cz, x - cx) % (2 * math.pi), 6) for x in (x0, x1) for z in (z0, z1)})
    v = []
    for t in ang:
        c, s = math.cos(t), math.sin(t)
        k = min(((x1 if c > 0 else x0) - cx) / c if abs(c) > 1e-6 else 1e9, ((z1 if s > 0 else z0) - cz) / s if abs(s) > 1e-6 else 1e9)
        r = 1 / math.hypot(c / a, s / b)                   # stesso raggio per i due bordi: niente facce storte
        v += [kit.P(cx + r * c, cz + r * s, d0), kit.P(cx + r * c, cz + r * s, d1), kit.P(cx + k * c, cz + k * s, d1), kit.P(cx + k * c, cz + k * s, d0)]
    m = len(ang)
    kit.add(mat, v, [[4 * i + k, 4 * ((i + 1) % m) + k, 4 * ((i + 1) % m) + (k + 1) % 4, 4 * i + (k + 1) % 4] for i in range(m) for k in range(4)])


def ribassato(cx, w, zs, f, n=8):
    """punti di un arco ribassato di mezza luce w, imposta zs e freccia f, da destra a sinistra."""
    r = (w * w + f * f) / (2 * f)
    t = math.asin(w / r)
    return [(cx + r * math.sin(t - 2 * t * i / n), zs + f - r + r * math.cos(t - 2 * t * i / n)) for i in range(n + 1)]


def sopra_arco(mat, punti, zt, d0, d1):
    """muro sopra una linea ad arco, fino a zt."""
    for (xa, za), (xb, zb) in zip(punti, punti[1:]):
        prism(mat, [(xa, za), (xa, zt), (xb, zt), (xb, zb)], d0, d1)


def anello(mat, cx, cz, a, b, largo, d0, d1, n=32):
    nastro(mat, [(cx + a * math.cos(2 * math.pi * i / n), cz + b * math.sin(2 * math.pi * i / n)) for i in range(n + 1)], largo, d0, d1)


def bugne(x0, x1, z0, z1, d, passo=0.236, alterne=True, fondo=0.045, lato=0.0):
    """bugnato a fasce: corsi interi alternati a corsi divisi in due, coi solchi scuri."""
    box(GI, x0 + 0.02, x1 - 0.02, z0, z1, -0.05, d - fondo)
    n = max(1, round((z1 - z0) / passo))
    h = (z1 - z0) / n
    for i in range(n):
        a, b = z0 + i * h + 0.02, z0 + (i + 1) * h - 0.02
        m = (x0 + x1) / 2
        for p, q in (((x0, m - 0.016), (m + 0.016, x1)) if alterne and i % 2 else ((x0, x1),)):
            box(ME if z0 + i * h > 1.6 else RU, p, q, a, b, -0.05, d)


def modanatura(x0, x1, strati, giro=1.0, dietro=0.3, d=0.0):
    """cornice a gradini: strati = [(materiale, z0, z1, sporto)]; gira sui due fianchi."""
    for mat, z0, z1, s in strati:
        box(mat, x0 - s * giro, x1 + s * giro, z0, z1, d - dietro, d + s)


# ---- facciata: piano terra ------------------------------------------------------------------------------------------------
LUCE, IMP, FRE = 0.68, 2.62, 0.23                          # porta laterale: mezza luce, imposta, freccia
OA, OB, OZ = 0.65, 0.55, 4.43                              # ovale: semiassi e centro
RP, ZP = 1.31, 3.37                                        # portone: raggio e imposta


def piano_terra(D, S, sol):
    sol(True)
    for s in (-1, 1):
        a, b = X(s, 2.60, TESTA)
        c = s * CAMP
        for q0, q1 in ((a, c - LUCE), (c + LUCE, b)):
            box(M, q0, q1, 0.0, 3.45, -0.9 if s < 0 else TEL - 0.02, 0.0)
        box(M, *X(s, TESTA, MEZZA), 0.0, 6.0, -0.9, 0.05)
        box(M, *X(s, RP, 2.60), 0.0, ZP, -0.9, 0.0)
    sol(False)
    arco_muro(M, 0.0, ZP, RP, -2.60, 2.60, 6.0, -0.9, 0.0, 14)
    for s in (-1, 1):
        a, b = X(s, 2.60, TESTA)
        c = s * CAMP
        sopra_arco(M, ribassato(c, LUCE, IMP, FRE), 3.45, -0.9 if s < 0 else TEL - 0.02, 0.0)
        if s > 0:                                          # verso la cappella il vano si allarga ed è intonacato
            sol(True)
            box(IN, a, c - LUCE - 0.06, 0.0, 3.45, -0.9, TEL - 0.02)
            box(IN, c + LUCE + 0.06, b, 0.0, 3.45, -0.9, TEL - 0.02)
            sol(False)
            sopra_arco(IN, [(c - LUCE - 0.06 if k == 14 else c + LUCE + 0.06 if k == 0 else x, z) for k, (x, z) in enumerate(ribassato(c, LUCE + 0.06, IMP + 0.12, 0.30, 14))], 3.45, -0.9, TEL - 0.02)
        muro_ovale(M, a, b, 3.45, 6.0, c, OZ, OA, OB, -0.9, 0.0)
        campata(D, S, s, c)
        testata(s)
    portale(D, S, sol)


def campata(D, S, s, c):
    """porta ad arco ribassato, ovale con la cartella, riquadro del muro, peducci del balcone."""
    # riquadro: il campo di muro è un filo più basso della cornice che gli gira attorno
    a, b = X(s, 2.72, 6.20)
    for q0, q1, z0, z1 in ((a, a + 0.10, 1.02, 5.62), (b - 0.10, b, 1.02, 5.62), (a, b, 5.52, 5.62)):
        box(ME, q0, q1, z0, z1, 0.0, 0.03)
    box(SO, *X(s, 2.72, 6.20), 5.62, 5.96, 0.0, 0.012)                                 # muro annerito sotto il balcone
    box(ZO, *X(s, 2.62, 3.44), 0.0, 1.0, 0.0, 0.035)
    box(ZO, *X(s, 5.40, TESTA), 0.0, 1.0, 0.0, 0.035)
    rng = np.random.default_rng(40 + s)                    # la fascia corrosa dal salnitro: conci sfrangiati, accanto al portone e in basso
    for i in range(10):
        z0 = 1.02 + 0.262 * i
        fine = min(3.44, 2.95 + 0.5 * rng.random()) if z0 < 3.1 else 2.95 + 1.3 * rng.random()
        x = 2.72
        while x < fine:
            y = min(fine, x + rng.uniform(0.28, 0.55))
            box(RU, *X(s, x, y - 0.006), z0, z0 + 0.256, 0.0, rng.uniform(0.006, 0.016))
            x = y
        if i < 3:
            box(RU, *X(s, 5.45, 5.60 + 0.5 * rng.random()), z0, z0 + 0.256, 0.0, 0.011)
    # cornice della porta, con gli orecchi
    w = LUCE
    arc = ribassato(c, w, IMP, FRE, 12)
    for q in (-1, 1):
        box(ME, *sorted((c + q * (w - 0.012), c + q * (w + 0.20))), 0.0, IMP, -0.12, 0.06)
    nastro(ME, [(x + (x - c) / w * 0.10, z + 0.085) for x, z in arc], 0.215, -0.12, 0.06)
    for q in (-1, 1):
        giro = [(c + q * (w + 0.22), 1.02), (c + q * (w + 0.22), 2.12), (c + q * (w + 0.29), 2.20), (c + q * (w + 0.29), 2.73)]
        giro += [(c + q * (w + 0.29) * (1 - t) + q * 0.36 * t, 2.73 + 0.27 * math.sin(t * math.pi / 2)) for t in (0.33, 0.66, 1.0)] + [(c + q * 0.30, 3.06), (c, 3.09)]
        nastro(ME, giro, 0.05, 0.0, 0.10)
        box(M, *sorted((c + q * (w + 0.18), c + q * (w + 0.27))), 2.15, 2.72, 0.0, 0.055)
    box(ZO, c - w - 0.05, c + w + 0.05, -TERRA, 0.015, -0.9, 0.06)                     # soglia consumata
    # ovale: svaso, cornice liscia bordata, cartella in cima
    anello(ME, c, OZ, OA + 0.085, OB + 0.085, 0.17, -0.05, 0.07)
    anello(ME, c, OZ, OA + 0.175, OB + 0.175, 0.035, -0.05, 0.10)
    posa(FI, D["stemma"], c, OZ + OB + 0.20, 0.06, 0.40)
    # peducci sotto il balcone
    for x in (3.58, 5.08):
        x *= s
        wedge(FI, x - 0.09, x + 0.09, [(0.0, 5.50), (0.07, 5.52), (0.12, 5.62), (0.10, 5.74), (0.22, 5.84), (0.34, 5.96), (0.0, 5.96)])
        tube(FI, (x - 0.10, 5.60, 0.08), (x + 0.10, 5.60, 0.08), 0.065, seg=8)
        box(ME, x - 0.12, x + 0.12, 5.90, 5.97, 0.0, 0.38)
    if s > 0:
        # la cappella: ante turchesi aperte verso l'interno, scuri dell'ovale, cartello della chiesa
        for q in (-1, 1):
            xa = c + q * (w - 0.03)
            box(TU, *sorted((xa, xa + q * 0.05)), 0.02, IMP + 0.03, TEL - 0.66, TEL)
            for z0, z1 in ((0.10, 0.42), (0.52, 1.32), (1.40, 1.70), (1.80, 2.55)):
                nastro_anta(xa, -q, z0, z1)
            box(TU, *sorted((c + q * (w - 0.045), c + q * (w + 0.01))), 0.0, IMP + 0.02, TEL - 0.03, TEL + 0.04)
        nastro(TU, [(x, z - 0.02) for x, z in ribassato(c, w, IMP, FRE, 12)], 0.05, TEL - 0.03, TEL + 0.04)
        box(TO, *sorted((c - w + 0.029, c - w + 0.034)), 1.10, 1.42, TEL - 0.30, TEL - 0.12)                       # avviso attaccato all'anta
        for q in (-1, 1):
            box(LE, *sorted((c + q * 0.015, c + q * OA)), OZ - OB, OZ + OB, -0.32, -0.28)
        box(BU, c - 0.015, c + 0.015, OZ - OB, OZ + OB, -0.32, -0.275)
    else:
        # l'altra porta: vetrata con la griglia a rombi; ovale con la rete
        cancello(c, w)
        disc_ovale(BU, c, OZ, OA + 0.02, OB + 0.02, -0.34, -0.30)
        for k in range(-3, 4):
            for v in (-1, 1):
                p, q0 = taglio_ovale(c + 0.22 * k, OZ, v, c, OZ, OA, OB)
                if p:
                    tube(FE, (*p, -0.27), (*q0, -0.27), 0.008, seg=4)


def nastro_anta(x, s, z0, z1):
    """specchiatura rilevata sull'anta aperta (la faccia guarda verso s)."""
    d0, d1 = TEL - 0.60, TEL - 0.07
    for a, b, e, f in ((z0, z0 + 0.04, d0, d1), (z1 - 0.04, z1, d0, d1), (z0, z1, d0, d0 + 0.04), (z0, z1, d1 - 0.04, d1)):
        box(TU, *sorted((x, x + s * 0.022)), a, b, e, f)
    box(TU, *sorted((x, x + s * 0.010)), z0 + 0.08, z1 - 0.08, d0 + 0.08, d1 - 0.08)


def disc_ovale(mat, cx, cz, a, b, d0, d1, n=28):
    prism(mat, kit.arc_pts(cx, cz, a, b, 0, 2 * math.pi, n)[:-1], d0, d1)


def taglio_ovale(x, z, v, cx, cz, a, b):
    """estremi della diagonale (inclinata di 45°, verso v) che passa per (x, z) dentro l'ovale."""
    A, B, C = 1 / a ** 2 + 1 / b ** 2, 2 * ((x - cx) / a ** 2 + v * (z - cz) / b ** 2), ((x - cx) / a) ** 2 + ((z - cz) / b) ** 2 - 1
    q = B * B - 4 * A * C
    if q <= 0.05:
        return None, None
    t0, t1 = (-B - math.sqrt(q)) / (2 * A), (-B + math.sqrt(q)) / (2 * A)
    return (x + t0, z + v * t0), (x + t1, z + v * t1)


def cancello(c, w):
    box(BU, c - w, c + w, 0.0, IMP + FRE, -0.40, -0.36)
    for q in (-1, 1):
        box(VE, *sorted((c + q * 0.36, c + q * (w - 0.05))), 0.10, 2.20, -0.35, -0.33)
        for x in (0.33, w - 0.03):
            box(FE, *sorted((c + q * (x - 0.025), c + q * (x + 0.025))), 0.0, 2.24, -0.33, -0.28)
        for z in (0.45, 0.90, 1.35, 1.80):
            box(FE, *sorted((c + q * 0.33, c + q * (w - 0.02))), z - 0.015, z + 0.015, -0.33, -0.29)
    box(FE, c - w, c + w, 2.20, 2.27, -0.34, -0.27)
    for x in (-0.33, 0.0, 0.33):
        box(FE, c + x - 0.012, c + x + 0.012, 2.27, IMP + FRE * (1 - (x / w) ** 2), -0.32, -0.29)
    box(FE, c - w, c + w, 2.50, 2.53, -0.32, -0.29)
    for z in np.arange(-0.6, 2.2, 0.22):                   # rombi
        for v in (-1, 1):
            z0, z1 = z, z + 0.60 * 1.45
            a, b = max(0.04, z0), min(2.20, z1)
            if b > a:
                f = lambda zz: c + v * (-0.30 + 0.60 * (zz - z0) / (z1 - z0))
                tube(FE, (f(a), a, -0.30), (f(b), b, -0.30), 0.010, seg=4)
    box(ME, c - 0.36, c + 0.36, 2.86, 3.045, -0.05, 0.075)
    kit.inscription("A.D. MDCCXCV", c - 0.31, c + 0.31, 2.955, 0.10, 0.077, SC, res=2)


def testata(s):
    """testata bugnata, più in fuori del muro: zoccolo, corsi, cornice alla quota del balcone, finestrella, cantonale."""
    a, b = X(s, TESTA, MEZZA)
    d = 0.17
    box(ZO, a - 0.03, b + 0.03, -TERRA, 0.78, -0.3, d + 0.03)
    box(ME, a - 0.05, b + 0.05, 0.78, 0.86, -0.3, d + 0.06)
    box(ME, a - 0.02, b + 0.02, 0.86, 1.00, -0.3, d + 0.03)
    bugne(a, b, 1.00, 5.72, d)
    modanatura(a, b, [(ME, 5.72, 5.84, 0.05), (ME, 5.84, 5.95, 0.14), (OM, 5.95, 5.99, 0.17), (CO, 5.99, 6.12, 0.24), (CO, 6.12, 6.28, 0.32)], d=d)
    bugne(a + 0.03, b - 0.03, 6.28, 6.98, d - 0.02, 0.233)
    modanatura(a, b, [(ME, 6.98, 7.06, 0.03), (CO, 7.06, 7.16, 0.10)], d=d)
    # finestrella col suo timpano curvo
    c, w = (a + b) / 2, 0.36
    box(M, a + 0.03, c - w, 7.16, 8.62, -0.5, d - 0.03)
    box(M, c + w, b - 0.03, 7.16, 8.62, -0.5, d - 0.03)
    box(M, a + 0.03, b - 0.03, 8.62, 9.02, -0.5, d - 0.03)
    infisso(c, w, 7.16, 8.62, -0.10, 2)
    for q in (-1, 1):
        box(ME, *sorted((c + q * w, c + q * (w + 0.10))), 7.16, 8.72, -0.05, d + 0.03)
        wedge(FI, *sorted((c + q * 0.36, c + q * 0.53)), [(0.05, 8.72), (d + 0.05, 8.72), (d + 0.12, 8.88), (d + 0.12, 9.02), (0.05, 9.02)])
    box(ME, c - w - 0.10, c + w + 0.10, 8.62, 8.72, -0.05, d + 0.03)
    timpano(c, 0.80, 9.02, 0.46, d - 0.05, 0.75, 0)
    # cantonale: corsi alternati fino al cornicione
    box(M, a, b, 9.02, 13.3, -0.9, 0.05)
    bugne(a + 0.16, b - 0.04, 9.30, 13.10, d - 0.03, 0.27)
    box(ME, a + 0.10, b, 13.10, 13.20, -0.3, d + 0.02)
    box(ME, a + 0.06, b + 0.02, 13.20, 13.32, -0.3, d + 0.07)


def foglie_anello():
    """fascia di foglie d'acqua che cinge la colonna (alta 0,36, per un fusto di raggio 0,235)."""
    q = [("t", (0, 0.0, 0), (0, 0.33, 0), 0.245, 0.27), ("t", (0, 0.32, 0), (0, 0.38, 0), 0.30, 0.30)]
    for e in range(12):
        t = 2 * math.pi * e / 12
        x, y = math.cos(t), math.sin(t)
        q += [("c", (x * 0.255, 0.03, y * 0.255), (x * 0.285, 0.24, y * 0.285), 0.034, 0.050), ("u", (x * 0.315, 0.28, y * 0.315), (0.045, 0.035, 0.045))]
    return scultura.scolpisci("foglie_anello", q, 0.014, 1500, 1)


def portale(D, S, sol):
    """portone ad arco fra due colonne su alti piedistalli, bugnato, stemma coronato in chiave."""
    fascia = foglie_anello()
    ra, xb = RP + 0.24, 2.62
    for s in (-1, 1):
        # spalla del portone con la sua imposta
        box(ME, *X(s, RP - 0.012, RP + 0.24), 0.0, ZP - 0.22, -0.36, 0.17)
        for z0, z1, e in ((ZP - 0.22, ZP - 0.15, 0.02), (ZP - 0.15, ZP - 0.04, 0.05), (ZP - 0.04, ZP, 0.09)):
            box(ME, *X(s, RP - e, RP + 0.30 + e), z0, z1, -0.36, 0.17 + e)
            box(ME, *X(s, 2.30, xb + e), z0, z1, -0.05, 0.13 + e)
        # bugnato dietro la colonna: corsi piani sotto l'imposta, tagliati a cerchio sopra
        bugne(*X(s, RP + 0.24, xb), 1.02, ZP - 0.22, 0.13, 0.236, False)
        h = 0.236
        box(GI, *X(s, ra + 0.35, xb - 0.02), ZP, 5.0, -0.05, 0.09)
        for i in range(4):
            z0, z1 = ZP + i * h + 0.02, ZP + (i + 1) * h - 0.02
            f = lambda z: math.sqrt(ra ** 2 - (z - ZP) ** 2)
            pt = [(f(z0), z0), (xb, z0), (xb, z1), (f(z1), z1), (f((z0 + z1) / 2), (z0 + z1) / 2)]
            prism(ME, [(s * x, z) for x, z in pt], -0.05, 0.13)
        t0 = math.asin(4 * h / ra)
        for i in range(4, 7):
            z0, z1 = ZP + i * h + 0.02, min(5.0, ZP + (i + 1) * h - 0.02)
            prism(ME, [(s * x, z) for x, z in ((0.04 + (z0 - ZP) / math.tan(t0), z0), (xb, z0), (xb, z1), (0.04 + (z1 - ZP) / math.tan(t0), z1))], -0.05, 0.13)
        n = 4
        for i in range(n):                                 # conci a raggiera fino allo stemma
            a, b = t0 + (1.42 - t0) * i / n + 0.012, t0 + (1.42 - t0) * (i + 1) / n - 0.012
            alto = 5.0
            r = lambda t: (alto - ZP) / math.sin(t)
            pt = [(ra * math.cos(a), ZP + ra * math.sin(a)), (r(a) * math.cos(a), ZP + r(a) * math.sin(a))]
            pt += [(r(b) * math.cos(b), ZP + r(b) * math.sin(b)), (ra * math.cos(b), ZP + ra * math.sin(b)), (ra * math.cos((a + b) / 2), ZP + ra * math.sin((a + b) / 2))]
            prism(ME, [(s * x, z) for x, z in pt], -0.05, 0.13)
        box(GI, *X(s, 0.0, 1.70), ZP + ra - 0.02, 5.0, -0.05, 0.08)
        # piedistallo panciuto e colonna
        c, d = s * 2.05, 0.38
        sol(True)
        box(ZO, *X(s, 1.62, 2.50), -TERRA, 0.86, -0.1, 0.80)
        sol(False)
        box(ZO, *X(s, 1.42, 2.74), -TERRA, 0.84, -0.1, 0.26)
        prism(ZO, [(c - 0.48, -TERRA), (c + 0.48, -TERRA), (c + 0.47, 0.45), (c + 0.42, 0.84), (c - 0.42, 0.84), (c - 0.47, 0.45)], 0.0, 0.84)
        box(ME, c - 0.47, c + 0.47, 0.86, 0.93, 0.0, 0.86)
        box(ME, *X(s, 1.40, 2.76), 0.84, 1.02, -0.05, 0.30)
        box(ME, c - 0.40, c + 0.40, 0.93, 1.02, 0.0, 0.78)
        lathe(ME, c, d, 1.02, [(0.0, 0.31), (0.05, 0.325), (0.10, 0.27)], seg=20)
        lathe(RU, c, d, 1.12, [(0.0, 0.262), (0.70, 0.25)], seg=20)
        lathe(ME, c, d, 1.82, [(0.0, 0.252), (0.13, 0.248)], seg=20)
        posa(FI, fascia, c, 1.95, d, 1.0)
        lathe(RU, c, d, 2.33, [(0.0, 0.246), (1.30, 0.238)], seg=20)
        lathe(ME, c, d, 3.63, [(0.0, 0.238), (0.70, 0.228), (1.34, 0.212)], seg=20)
        lathe(ME, c, d, 4.97, [(0.0, 0.212), (0.03, 0.245), (0.06, 0.212), (0.22, 0.216), (0.25, 0.25), (0.32, 0.30)], seg=20)
        for t in range(8):                                 # rosette sul collarino
            q = 2 * math.pi * (t + 0.5) / 8
            ball(FI, c + 0.222 * math.cos(q), 5.11, d + 0.222 * math.sin(q), 0.036, seg=6)
        box(ME, c - 0.32, c + 0.32, 5.29, 5.36, 0.0, d + 0.32)
        # dado con le gocce e i triglifi, fino alla lastra del balcone
        box(ME, c - 0.36, c + 0.36, 5.36, 5.42, 0.0, d + 0.36)
        box(ME, c - 0.26, c + 0.26, 5.42, 5.96, 0.0, d + 0.24)
        triglifo(c, 0.23, 5.55, 5.94, d + 0.24)
        # capitello del bugnato, dietro
        box(ME, *X(s, 1.50, xb + 0.06), 5.00, 5.10, -0.05, 0.20)
        box(ME, *X(s, 1.50, xb + 0.12), 5.10, 5.28, -0.05, 0.27)
        box(ME, *X(s, 1.50, xb + 0.02), 5.28, 5.96, -0.05, 0.16)
        triglifo(s * 2.50, 0.10, 5.55, 5.94, 0.16)
        triglifo(s * 1.12, 0.24, 5.50, 5.88, 0.10)
    box(SO, -1.6, 1.6, 5.0, 5.96, -0.05, 0.10)
    # ghiera, ghirlanda, stemma
    arco(ME, 0.0, ZP, RP + 0.24, RP + 0.24, 0.255, -0.36, 0.17, n=28)
    arco(ME, 0.0, ZP, RP + 0.28, RP + 0.28, 0.06, 0.0, 0.21, n=28)
    for s in (-1, 1):
        posa(FI, ramo(), 0.0, ZP + RP + 0.29, 0.17, 1.0, s)
    posa(FI, stemma_palazzo(), 0.0, 5.28, 0.13, 1.0)
    # portone: lunetta fissa col traverso e il fregio di legno, battenti aperti verso l'androne
    half_disc(LE, 0.0, ZP, RP, -0.46, -0.38, seg=20)
    box(LE, -RP, RP, ZP - 0.12, ZP + 0.02, -0.50, -0.30)
    box(LE, -RP, RP, ZP + 0.02, ZP + 0.07, -0.50, -0.34)
    posa(LE, D["stemma"], 0.0, ZP + 0.28, -0.38, 0.50)
    for s in (-1, 1):
        chiocciola(LE, s * 0.32, ZP + 0.18, 0.13, -0.39, -0.33, s=s, giri=1.4, spesso=0.4)
        a = s * (RP - 0.02)
        box(LE, *sorted((a, a + s * 0.07)), 0.03, ZP - 0.12, -2.16, -0.88)
        for z0, z1 in ((0.15, 0.95), (1.10, 2.05), (2.20, 3.10)):
            for d0 in (-2.06, -1.48):
                box(LE, *sorted((a, a - s * 0.03)), z0, z1, d0, d0 + 0.50)


def filo(punti, r0, r1, d=0.05, n=4):
    """cordone morbido lungo una curva (x, z), da r0 a r1: pezzi per scolpisci()."""
    c = curva(punti, n)
    m = len(c) - 1
    return [("c", (*c[i], d), (*c[i + 1], d), r0 + (r1 - r0) * i / m, r0 + (r1 - r0) * (i + 1) / m) for i in range(m)]


def stemma_palazzo():
    """stemma in chiave del portone: scudo ovale fra cartocci a C, corona alta coi fioroni, mascherone di volute sotto; alto 1,34, origine al centro."""
    q = [("u", (0, -0.06, 0.02), (0.23, 0.30, 0.11))]
    q += filo([(0.245 * math.cos(t), -0.06 + 0.32 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)], 0.026, 0.026, 0.07, 2)
    q += [("u", (x, z, 0.12), (rx, rz, 0.03), i) for x, z, rx, rz, i in ((-0.08, 0.02, 0.035, 0.13, 0.2), (0.08, 0.02, 0.035, 0.13, -0.2), (0, -0.20, 0.08, 0.05, 0))]
    for s in (-1, 1):
        q += filo([(s * 0.20, -0.40), (s * 0.36, -0.30), (s * 0.33, -0.12), (s * 0.29, 0.02), (s * 0.38, 0.16), (s * 0.50, 0.12), (s * 0.47, 0.03), (s * 0.41, 0.07)], 0.055, 0.030, 0.05)
        q += filo([(s * 0.28, 0.20), (s * 0.40, 0.30), (s * 0.47, 0.42), (s * 0.40, 0.46)], 0.050, 0.024, 0.04)
        q += filo([(s * 0.30, -0.18), (s * 0.44, -0.14), (s * 0.47, -0.05)], 0.036, 0.016, 0.03)
        q += filo([(s * 0.40, -0.32), (s * 0.31, -0.46), (s * 0.16, -0.50), (s * 0.13, -0.42)], 0.045, 0.028, 0.05)
        q += filo([(s * 0.04, -0.62), (s * 0.15, -0.64), (s * 0.20, -0.56), (s * 0.12, -0.54)], 0.040, 0.026, 0.07)
    q += [("u", (0, -0.52, 0.06), (0.10, 0.10, 0.07)), ("u", (0, 0.31, 0.03), (0.20, 0.10, 0.08))]
    q += [("t", (0, 0.38, 0.02), (0, 0.43, 0.02), 0.24, 0.25), ("t", (0, 0.43, 0.02), (0, 0.54, 0.02), 0.22, 0.27)]
    for k in range(9):                                     # fioroni sul giro della corona
        a = math.pi * (k + 0.5) / 9
        x, d = 0.28 * math.cos(a), 0.02 + 0.28 * math.sin(a)
        q += [("c", (x, 0.52, d), (x * 1.07, 0.63, d * 1.05), 0.024, 0.020), ("u", (x * 1.07, 0.65, d * 1.05), (0.040, 0.026, 0.030))]
    return scultura.scolpisci("stemma_palazzo", q, 0.0125, 5200, 1)


def ramo():
    """tralcio di foglie e bacche che scende lungo la ghiera, dal mezzo verso destra (origine all'attacco, lungo 0,95)."""
    q, R = [], RP + 0.29
    for i in range(10):
        a = 0.16 + 0.056 * i
        x, z = R * math.sin(a), R * (math.cos(a) - 1)
        k = 1 - 0.05 * i
        q.append(("c", (x - 0.05, z, 0.03), (x + 0.05, z - 0.02, 0.03), 0.028 * k, 0.024 * k))
        q.append(("u", (x + 0.02, z + 0.075 * k, 0.045), (0.036 * k, 0.085 * k, 0.03), 0.7 + a if i % 2 else a - 0.2))
        q.append(("u", (x + 0.03, z - 0.05 * k, 0.055), (0.032 * k, 0.062 * k, 0.03), 2.2 + a))
        if i % 3 == 1:
            q.append(("u", (x, z + 0.02, 0.09), (0.036, 0.036, 0.036)))
    return scultura.scolpisci("ramo_ghiera", q, 0.012, 1500, 1)


def triglifo(c, w, z0, z1, d):
    """tre barrette con le gocce sotto."""
    for k in (-1, 0, 1):
        box(ME, c + k * w * 0.68 - w * 0.24, c + k * w * 0.68 + w * 0.24, z0, z1, d - 0.02, d + 0.035)
    box(ME, c - w, c + w, z0 - 0.05, z0 - 0.02, d - 0.02, d + 0.045)
    for k in range(5):
        x = c + (k - 2) * w * 0.42
        box(ME, x - w * 0.12, x + w * 0.12, z0 - 0.09, z0 - 0.05, d - 0.02, d + 0.035)


# ---- balcone -------------------------------------------------------------------------------------------------------------
def ringhiera(p, q, z, alto):
    """tratto di ringhiera di ghisa da p a q (x, d): asole verticali con i riccioli, come nella foto da vicino."""
    ln = math.dist(p, q)
    n = max(1, round(ln / 0.37))
    vecchio = kit.frame[:]
    a, b = kit.P(p[0], 0, p[1]), kit.P(q[0], 0, q[1])
    kit.set_frame(a[:2], b[:2])
    h, m = ln / 2, ln / n
    box(FE, -h, h, z + alto - 0.045, z + alto, -0.028, 0.028)
    box(FE, -h, h, z + 0.05, z + 0.08, -0.018, 0.018)
    for x in (-h, h):
        box(FE, x - 0.030, x + 0.030, z, z + alto, -0.030, 0.030)
    z0, z1 = z + 0.08, z + alto - 0.045
    for i in range(n):
        c = -h + (i + 0.5) * m
        for s in (-1, 1):
            box(FE, c + s * 0.062 - 0.012, c + s * 0.062 + 0.012, z0 + 0.20, z1 - 0.18, -0.009, 0.009)
            for zc, v in ((z0 + 0.10, 1), (z1 - 0.09, -1)):
                nastro(FE, curva([(c + s * 0.062, zc + v * 0.10), (c + s * 0.075, zc + v * 0.02), (c + s * 0.12, zc - v * 0.05), (c + s * 0.165, zc - v * 0.01),
                                  (c + s * 0.15, zc + v * 0.05), (c + s * 0.115, zc + v * 0.025)], 2), 0.027, -0.007, 0.007)
            nastro(FE, [(c + s * 0.062, z0 + 0.30), (c + s * 0.12, z0 + 0.27), (c + s * 0.17, z0 + 0.33), (c + s * m / 2, (z0 + z1) / 2 - 0.05)], 0.026, -0.007, 0.007)
            nastro(FE, [(c + s * 0.062, z1 - 0.28), (c + s * 0.12, z1 - 0.25), (c + s * 0.17, z1 - 0.31), (c + s * m / 2, (z0 + z1) / 2 + 0.05)], 0.026, -0.007, 0.007)
        nastro(FE, [(c - 0.062, z1 - 0.18), (c, z1 - 0.125), (c + 0.062, z1 - 0.18)], 0.018, -0.009, 0.009)
        nastro(FE, [(c - 0.062, z0 + 0.20), (c, z0 + 0.145), (c + 0.062, z0 + 0.20)], 0.018, -0.009, 0.009)
        if i:
            anello(FE, c - m / 2, (z0 + z1) / 2, 0.050, 0.060, 0.022, -0.009, 0.009, n=8)
    kit.frame[:] = vecchio


def balcone():
    zb, fuori, centro, xc, xl = 6.28, 0.82, 1.08, 2.74, 6.00
    for mat, z0, z1, e in ((SO, 5.94, 6.02, 0.46), (OM, 6.02, 6.05, 0.24), (SO, 6.05, 6.13, 0.16), (CO, 6.13, zb, 0.0)):
        box(mat, -xl + e, xl - e, z0, z1, -0.1, fuori - e)
        box(mat, -xc + e * 0.6, xc - e * 0.6, z0, z1, -0.1, centro - e)
    r, rc = fuori - 0.09, centro - 0.09
    alto = 1.02
    for s in (-1, 1):
        lati = [((s * (xl - 0.09), 0.0), (s * (xl - 0.09), r)), ((s * (xl - 0.09), r), (s * (xc - 0.09), r)), ((s * (xc - 0.09), r), (s * (xc - 0.09), rc))]
        for p, q in lati:
            ringhiera(*((p, q) if s < 0 else (q, p)), zb, alto)
    ringhiera((-xc + 0.09, rc), (xc - 0.09, rc), zb, alto + 0.05)
    for x, d, v in ((-5.3, r, 1), (-4.1, r, 0), (-3.2, r, 1), (-1.9, rc, 0), (0.35, rc, 1), (1.8, rc, 1), (3.6, r, 0), (5.0, r, 1)):
        box(CC, x - 0.24, x + 0.24, zb + 0.84, zb + 1.03, d + 0.03, d + 0.21)
        pianta(x, zb + 1.02, d + 0.12, 0.30 if v else 0.18, 14 if v else 8, seme=int(x * 10) + 90)


def cespuglio(x, z, d, rx, rd, alto, n, seme=1):
    """verde fitto di rametti sottili (abete, mirto): ogni rametto è un fuso di tre facce."""
    rng = np.random.default_rng(seme)
    for i in range(n):
        t, k = rng.uniform(0, 2 * math.pi), rng.random() ** 0.75
        a, b = math.cos(t), math.sin(t)
        px, pd, pz = x + rx * 0.72 * k * a, d + rd * 0.72 * k * b, z + alto * 0.45 * (1 - k * k) * rng.random()
        ln = rng.uniform(0.6, 1.1)
        tube((FO, FO, FO2)[i % 3], (px, pz, pd), (px + rx * 0.42 * ln * a, pz + alto * rng.uniform(-0.05, 0.75) * (1.15 - k), pd + rd * 0.42 * ln * b), 0.016, 0.004, seg=3)


def pianta(x, z, d, r, n, seme=1):
    """ciuffo di foglie arcuate."""
    rng = np.random.default_rng(seme)
    for i in range(n):
        t, k = 2 * math.pi * i / n + rng.uniform(-0.3, 0.3), rng.uniform(0.7, 1.15)
        c, s = math.cos(t), math.sin(t)
        w = 0.10 * r * k + 0.012
        pts = [(0.0, 0.0, 0.4), (0.45, 0.45, 1.0), (0.85, 0.42, 0.9), (1.05, 0.05, 0.1)]
        v = []
        for a, b, m in pts:
            for q in (-1, 1):
                v.append(kit.P(x + r * k * a * c - q * w * m * s, z + r * k * b, d + r * k * a * s + q * w * m * c))
        o = len(v)
        v += [(a, b, c2 - 0.012) for a, b, c2 in v]
        f = [[2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2] for j in range(3)]
        kit.add(FO, v, f + [[o + q for q in g[::-1]] for g in f] + [[0, o, o + 1, 1], [6, 7, o + 7, o + 6]]
                + [[2 * j, 2 * j + 2, o + 2 * j + 2, o + 2 * j] for j in range(3)] + [[2 * j + 1, o + 2 * j + 1, o + 2 * j + 3, 2 * j + 3] for j in range(3)])


# ---- piano nobile --------------------------------------------------------------------------------------------------------
def infisso(c, w, z0, z1, d, righe):
    """finestra a due ante coi vetri scuri."""
    box(VE, c - w, c + w, z0, z1, d - 0.06, d - 0.02)
    m = (c - w, c - w + 0.075, c - 0.05, c + 0.05, c + w - 0.075, c + w)
    for a, b in zip(m[::2], m[1::2]):
        box(LE, a, b, z0, z1, d - 0.02, d + 0.03)
    for i in range(righe + 1):
        z = z0 + (z1 - z0) * i / righe
        h = 0.05 if i in (0, righe) else 0.018
        box(LE, c - w, c + w, max(z0, z - h), min(z1, z + h), d - 0.02, d + (0.03 if h > 0.03 else 0.01))


def timpano(c, w, z, alto, d, k=1.0, dent=11):
    """timpano curvo: lastra, dentelli, arco a tre modanature; w = mezza larghezza della lastra, z = sua base."""
    s = 0.31 * k
    box(ME, c - w + 0.16 * k, c + w - 0.16 * k, z, z + 0.05 * k, d - 0.2, d + s - 0.10 * k)
    box(ME, c - w + 0.05 * k, c + w - 0.05 * k, z + 0.05 * k, z + 0.10 * k, d - 0.2, d + s - 0.05 * k)
    box(CO, c - w, c + w, z + 0.10 * k, z + 0.16 * k, d - 0.2, d + s)
    zb = z + 0.16 * k
    arc = ribassato(c, w - 0.03, zb, alto - 0.16 * k - 0.05 * k, 18)
    giu = lambda q: [(c + (x - c) * (1 - q * 0.55), zz - q * (alto * 0.62) * (0.35 + 0.65 * (1 - ((x - c) / w) ** 2))) for x, zz in arc]
    nastro(CO, arc, 0.10 * k, d - 0.2, d + s)
    nastro(ME, giu(0.17), 0.09 * k, d - 0.2, d + s - 0.05 * k)
    nastro(OM, giu(0.30), 0.08 * k, d - 0.2, d + s - 0.15 * k)
    nastro(ME, giu(0.44), 0.07 * k, d - 0.2, d + s - 0.18 * k)
    pt = ribassato(c, w - 0.05, zb - 0.02, alto - 0.2 * k, 12)
    prism(ME, pt + [(c - w + 0.05, zb - 0.03), (c + w - 0.05, zb - 0.03)], d - 0.2, d + 0.05 * k)
    if dent:
        for i in range(2 * dent):                          # dentelli che seguono l'arco
            t = (i + 0.5) / (2 * dent)
            q = giu(0.30)
            f = t * (len(q) - 1)
            j = int(f)
            x, zz = (q[j][m] + (q[j + 1][m] - q[j][m]) * (f - j) for m in (0, 1))
            box(ME, x - 0.022, x + 0.022, zz - 0.035, zz + 0.03, d, d + s - 0.10 * k)


def finestrone(c, w, wt):
    """porta-finestra del balcone: infisso, piedritti con la mensola scanalata, fregio a specchi, dentelli, timpano curvo."""
    z0, z1 = 6.28, 9.70
    infisso(c, w, z0, z1, -0.26, 4)
    box(ME, c - w - 0.10, c + w + 0.10, z1, z1 + 0.12, -0.26, 0.05)
    box(ME, c - w - 0.12, c + w + 0.12, 9.86, 9.93, -0.05, 0.09)
    box(ME, c - w - 0.12, c + w + 0.12, 9.93, 9.98, -0.05, 0.12)
    box(M, c - w - 0.15, c + w + 0.15, 9.98, 10.28, -0.05, 0.04)
    for a, b in ((-0.95, -0.22), (-0.16, 0.16), (0.22, 0.95)):                         # specchi del fregio
        a, b = c + a * w, c + b * w
        nastro(ME, [(a, 10.13), (a + 0.05, 10.20), (b - 0.05, 10.20), (b, 10.13), (b - 0.05, 10.06), (a + 0.05, 10.06), (a, 10.13)], 0.014, 0.03, 0.055)
    for q in (-1, 1):
        box(LE, *sorted((c + q * (w - 0.015), c + q * (w + 0.07))), z0, z1 + 0.05, -0.27, 0.02)
        box(ME, *sorted((c + q * (w + 0.07), c + q * (w + 0.16))), z0, z1 + 0.12, -0.05, 0.06)
        a, b = sorted((c + q * (w + 0.18), c + q * (w + 0.45)))
        m = (a + b) / 2
        box(ME, a, b, z0, 9.20, 0.0, 0.09)
        box(M, a + 0.05, b - 0.05, z0 + 0.25, 9.10, 0.09, 0.105)
        half_disc(FI, m, 9.20, 0.085, 0.09, 0.13, seg=8)
        box(ME, a - 0.02, b + 0.02, 9.30, 9.35, 0.0, 0.16)
        for k in range(5):
            x = a + (k + 0.5) * (b - a) / 5
            box(FI, x - 0.018, x + 0.018, 9.35, 9.40, 0.0, 0.15)
        wedge(FI, a, b, [(0.0, 9.40), (0.11, 9.40), (0.19, 9.80), (0.0, 9.80)])
        for k in (-1, 0, 1):
            wedge(ME, m + k * 0.075 - 0.022, m + k * 0.075 + 0.022, [(0.05, 9.42), (0.135, 9.42), (0.215, 9.78), (0.05, 9.78)])
        box(ME, a, b, 9.80, 9.90, 0.0, 0.17)
        box(ME, a - 0.04, b + 0.04, 9.90, 9.98, 0.0, 0.24)
        box(ME, a, b, 9.98, 10.30, 0.0, 0.16)
        anello(FI, m, 10.14, 0.075, 0.10, 0.018, 0.15, 0.18, n=8)
    n = round(2 * (w + 0.45) / 0.085)
    box(ME, c - w - 0.48, c + w + 0.48, 10.28, 10.34, -0.05, 0.18)
    for i in range(n):
        x = c - w - 0.45 + (i + 0.5) * 2 * (w + 0.45) / n
        box(ME, x - 0.024, x + 0.024, 10.34, 10.41, 0.0, 0.22)
    box(OM, c - w - 0.45, c + w + 0.45, 10.34, 10.41, -0.05, 0.16)
    timpano(c, wt, 10.41, 0.98, 0.05)


def piano_nobile(D):
    z0, zt = 6.0, 13.30
    for c, w in ((-CAMP, 0.71), (0.0, 0.78), (CAMP, 0.71)):
        a, b = {-CAMP: (-TESTA, -2.6), 0.0: (-2.6, 2.6), CAMP: (2.6, TESTA)}[c]
        box(M, a, c - w, z0, 9.70, -0.9, 0.0)
        box(M, c + w, b, z0, 9.70, -0.9, 0.0)
        box(M, a, b, 9.70, 11.9, -0.9, 0.0)
        muro_ovale(M, a, b, 11.9, zt, c, 12.62, 0.60, 0.47, -0.9, 0.0)
        disc_ovale(M, c, 12.62, 0.62, 0.49, -0.20, -0.11)
        anello(ME, c, 12.62, 0.66, 0.53, 0.14, -0.05, 0.055)
        anello(ME, c, 12.62, 0.745, 0.615, 0.035, -0.05, 0.085)
        posa(FI, D["stemma"], c, 13.18, 0.05, 0.27)
        finestrone(c, w, 1.52 if c else 1.62)
    for s in (-1, 1):
        box(ME, *X(s, 6.14, TESTA), z0 + 0.3, 13.3, -0.1, 0.045)
    box(ME, -6.14, 6.14, 13.18, 13.30, -0.1, 0.045)
    # cornicione: architrave, fregio liscio, gola e gocciolatoio; sulle testate avanza
    strati = [(ME, 13.30, 13.42, 0.07), (M, 13.42, 13.86, 0.02), (ME, 13.86, 13.94, 0.10), (ME, 13.94, 14.04, 0.20), (OM, 14.04, 14.09, 0.33),
              (ME, 14.09, 14.22, 0.44), (CO, 14.22, 14.32, 0.50), (CO, 14.32, 14.46, 0.58)]
    for mat, a, b, e in strati:
        box(mat, -MEZZA, MEZZA, a, b, -0.9, e)
        for s in (-1, 1):
            box(mat, *X(s, TESTA - e * 0.4, MEZZA + e), a, b + 0.002, -0.9 if e < 0.5 else -0.6, e + 0.14)
    box(M, -MEZZA + 0.15, MEZZA - 0.15, 14.46, 14.86, -0.55, -0.05)
    box(CO, -MEZZA + 0.10, MEZZA - 0.10, 14.86, 14.95, -0.62, 0.02)
    for s in (-1, 1):
        tube(CC, (s * (MEZZA - 0.35), 14.0, 0.2), (s * (MEZZA - 0.35), 13.92, 1.05), 0.055, seg=8)


# ---- palazzo dietro, androne, corte -----------------------------------------------------------------------------------------
AND = 1.75                                                 # mezza larghezza dell'androne
CX0, CX1, CD0, CD1 = 3.28, 7.02, -6.41, -0.90              # stanza della cappella: misurata sulle foto; l'altare è 73 cm a destra della porta
NIC, PRE, TEL = 0.42, 0.13, -0.34                          # fondo della nicchia di sinistra, alzata della predella, filo del telaio della porta
BX0, BX1, BD0, BD1 = 2.30, 6.60, -13.50, -8.15             # campata del pozzo
KX0, KX1, KD0, KD1 = -2.60, 6.95, -21.90, -13.50           # corte


def crociera(mat, x0, x1, d0, d1, zs, zt, alto, n=12):
    """volta a crociera in un pezzo solo: sotto le due botti incrociate, sopra piano a quota zt."""
    v, f, m = [], [], n + 1
    for j in range(m):
        for i in range(m):
            a, b = 2 * i / n - 1, 2 * j / n - 1
            z = zs + alto * max(math.sqrt(max(0, 1 - a * a)), math.sqrt(max(0, 1 - b * b)))
            v.append(kit.P(x0 + (x1 - x0) * i / n, z, d0 + (d1 - d0) * j / n))
    f = [[j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i] for j in range(n) for i in range(n)]
    bordo = [i for i in range(n)] + [j * m + n for j in range(n)] + [n * m + i for i in range(n, 0, -1)] + [j * m for j in range(n, 0, -1)]
    o = len(v)
    v += [(v[i][0], v[i][1], zt) for i in bordo]
    k = len(bordo)
    f += [[bordo[i], bordo[(i + 1) % k], o + (i + 1) % k, o + i] for i in range(k)] + [list(range(o, o + k))]
    kit.add(mat, v, f)


def palazzo(sol):
    """masse: muri portanti, solai, tetti a terrazza; l'altezza del retro è stimata."""
    zt = 14.40
    sol(True)
    box(CA, -MEZZA, -AND, 0.0, zt, KD1, -0.9)                                          # corpo a sinistra dell'androne
    box(CA, AND, CX0 - NIC, 0.0, 5.6, BD1 - 0.05, -0.9)                                # muro fra androne e cappella
    box(CA, CX1, MEZZA, 0.0, 5.9, BD1 - 0.05, -0.9)
    box(CA, BX1, MEZZA, 0.0, 5.9, BD0, BD1 - 0.05)
    box(CA, CX0 - NIC, CX1, 0.0, 5.9, -8.15, CD0)                                            # dietro l'altare: dall'altra parte c'è il pozzo
    for d0, d1 in ((BD0, BD0 + 0.65), (BD1 - 0.70, BD1)):                              # pilastri fra androne e pozzo
        box(CA, AND, BX0, 0.0, 5.6, d0, d1)
    sol(False)
    box(CA, -AND, MEZZA, 5.88, zt, KD1, -0.9)
    vecchio = kit.frame[:]                                 # arco fra androne e campata del pozzo
    a, b = kit.P(AND, 0, BD1 - 0.70), kit.P(AND, 0, BD0 + 0.65)
    h = kit.set_frame(a[:2], b[:2])
    arco_muro(CA, 0.0, 2.75, h, -h, h, 5.6, -(BX0 - AND), 0.0, 12)
    kit.frame[:] = vecchio
    # volta a botte dell'androne
    zs, r = 3.55, AND
    v = [(r * math.cos(math.pi * i / 14), zs + 1.55 * math.sin(math.pi * i / 14)) for i in range(15)]
    for (xa, za), (xb, zb) in zip(v, v[1:]):
        prism(IN, [(xa, za), (xa, 5.9), (xb, 5.9), (xb, zb)], KD1, -0.9)
    for s in (-1, 1):
        box(IN, *X(s, AND - 0.015, AND + 0.005), 0.9, zs, BD1 - 0.70 if s > 0 else KD1, -0.9)
        box(UM, *X(s, AND - 0.02, AND + 0.005), 0.0, 0.9, BD1 - 0.70 if s > 0 else KD1, -0.9)
        box(ME, *X(s, AND - 0.07, AND + 0.005), zs - 0.12, zs, KD1, -0.9)
    # pavimenti
    sol(True)
    box(CH, -AND, AND, -TERRA, 0.0, KD1, 0.0)
    box(CH, AND, BX1, -TERRA, 0.0, BD0, BD1)
    box(CH, KX0, KX1, -TERRA, 0.0, KD0, KD1)
    box(SO, CX0, CX1, -TERRA, -0.006, CD0, CD1)
    box(CT, CAMP - LUCE, CAMP + LUCE, -TERRA, 0.0, CD1, TEL)
    box(ZO, CAMP - LUCE, CAMP + LUCE, -TERRA, 0.0, TEL, 0.0)
    box(CT, CX0 - NIC, CX0, -TERRA, 0.0, CD0 + 2.20, CD0 + 3.64)                       # pavimento della nicchia
    # corte: corpi bassi attorno
    box(CA, -MEZZA, KX0, 0.0, 10.6, FONDO, KD1)
    box(CA, KX1, MEZZA, 0.0, 9.2, FONDO, KD1)
    box(CA, KX0, KX1, 0.0, 9.2, FONDO, KD0)
    sol(False)
    box(TE, -MEZZA + 0.35, MEZZA - 0.35, zt, zt + 0.05, KD1 + 0.35, -0.9)
    for x0, x1, d0, d1 in ((-MEZZA, MEZZA, KD1, KD1 + 0.3), (-MEZZA, -MEZZA + 0.3, KD1, -0.9), (MEZZA - 0.3, MEZZA, KD1, -0.9)):
        box(CA, x0, x1, zt, zt + 0.75, d0, d1)
        box(CO, x0 - 0.03, x1 + 0.03, zt + 0.75, zt + 0.83, d0 - 0.03, d1 + 0.03)
    for x0, x1, z, d0, d1 in ((-MEZZA, KX0, 10.6, FONDO, KD1), (KX1, MEZZA, 9.2, FONDO, KD1), (KX0, KX1, 9.2, FONDO, KD0)):
        box(TE, x0, x1, z, z + 0.05, d0, d1)
        box(CO, x0 - 0.06, x1 + 0.06, z + 0.05, z + 0.20, d0, d1 + (0.06 if x0 == KX0 else 0))
        box(TE, x0 + 0.25, x1 - 0.25, z + 0.19, z + 0.21, d0 + 0.12, d1 - 0.12)
    box(IN, 2.5, 5.2, zt, zt + 2.4, -11.0, -8.0)                                       # torretta della scala sul terrazzo
    box(CO, 2.42, 5.28, zt + 2.4, zt + 2.55, -11.08, -7.92)


def corte():
    """prospetti sulla corte (stimati): archi del pozzo e dell'androne, finestre, porte."""
    vecchio = kit.frame[:]
    a, b = kit.P(MEZZA, 0, KD1), kit.P(-MEZZA, 0, KD1)      # facciata che guarda la corte: x cambia verso
    kit.set_frame(a[:2], b[:2])
    for c, r, zs in ((-(BX0 + BX1) / 2, 1.95, 3.45),):
        for q in (-1, 1):
            box(M, *sorted((c + q * r, c + q * 2.20)), 0.0, zs, -0.60, 0.04)
            box(ME, *sorted((c + q * (r - 0.05), c + q * 2.24)), zs - 0.14, zs, -0.62, 0.09)
        arco_muro(M, c, zs, r, c - 2.2, c + 2.2, 5.9, -0.60, 0.02, 14)
        arco(ME, c, zs, r + 0.22, r + 0.22, 0.22, 0.0, 0.07, n=20)
    arco(ME, 0.0, 3.55, AND + 0.20, 1.75, 0.20, 0.0, 0.07, n=20)
    for x in (-5.6, -2.7, 0.2, 3.1, 5.8):
        finestra_corte(x, 7.6, 0.55, 2.1)
    for x in (-5.6, -2.7, 0.2, 3.1, 5.8):
        finestra_corte(x, 11.2, 0.45, 1.3)
    box(ME, -MEZZA, MEZZA, 6.05, 6.22, 0.0, 0.10)
    box(CO, -MEZZA, MEZZA, 14.1, 14.4, 0.0, 0.22)
    kit.frame[:] = vecchio
    for p, q, zf in (((KX0, KD0), (KX1, KD0), 5.9), ((KX0, KD1), (KX0, KD0), 6.2), ((KX1, KD0), (KX1, KD1), 5.9)):
        a, b = kit.P(p[0], 0, p[1]), kit.P(q[0], 0, q[1])
        h = kit.set_frame(a[:2], b[:2])
        box(UM, -h, h, 0.0, 0.85, -0.02, 0.02)
        box(ME, -h, h, 4.5, 4.62, 0.0, 0.08)
        for k in (-1, 0, 1):
            x = k * h * 0.62
            finestra_corte(x, zf, 0.50, 1.7)
            box(ME, x - 0.68, x + 0.68, 0.0, 2.75, 0.0, 0.06)
            box(LE, x - 0.52, x + 0.52, 0.0, 2.55, 0.05, 0.09)
            for m in (-1, 1):
                for z0, z1 in ((0.2, 1.1), (1.25, 2.35)):
                    box(LE, *sorted((x + m * 0.07, x + m * 0.45)), z0, z1, 0.08, 0.115)
        kit.frame[:] = vecchio
    for x, d in ((KX0 + 0.8, KD0 + 0.8), (KX1 - 0.8, KD0 + 0.9), (KX1 - 0.75, KD1 - 1.2)):
        lathe(CC, x, d, 0.0, [(0.0, 0.22), (0.05, 0.24), (0.40, 0.34), (0.50, 0.36), (0.50, 0.30), (0.44, 0.28)], seg=14)
        pianta(x, 0.46, d, 0.95, 16, seme=int(10 * abs(x)))


def finestra_corte(c, z, w, h):
    box(ME, c - w - 0.13, c + w + 0.13, z - 0.02, z + h + 0.13, 0.0, 0.05)
    box(VE, c - w, c + w, z, z + h, 0.05, 0.06)
    for x in (-w + 0.04, 0.0, w - 0.04):
        box(LE, c + x - 0.04, c + x + 0.04, z, z + h, 0.05, 0.09)
    for t in (0.0, 0.5, 1.0):
        box(LE, c - w, c + w, z + h * t - 0.03, z + h * t + 0.03, 0.05, 0.08)
    box(CO, c - w - 0.20, c + w + 0.20, z - 0.14, z - 0.02, 0.0, 0.16)


# ---- cappella: misurata sulle foto dell'utente (LEGGIMI, "Interno") ------------------------------------------------------------
ARC, TRI = 1.15, 4.40                                      # distanze dal muro dell'altare: filo dell'arco, filo della tribuna
PIL, IMV = 1.46, 3.37                                      # mezza luce dell'arco e imposta delle volte


def E(e):
    """distanza dal muro dietro l'altare -> sporgenza d della facciata."""
    return CD0 + e


def parete(s):
    """piano di lavoro su un fianco della stanza (s = -1 a sinistra): rende la funzione che dalla distanza dall'altare dà la x locale."""
    x, a, b = (CX0, CD1, CD0) if s < 0 else (CX1, CD0, CD1)
    p, q = kit.P(x, 0, a), kit.P(x, 0, b)
    h = kit.set_frame(p[:2], q[:2])
    return (lambda e: CD1 - E(e) - h) if s < 0 else (lambda e: e - h)


def chiazza(mat, x, z, rx, rz, d, rng, n=11, d0=None):
    """macchia irregolare di intonaco scrostato o di muffa: una lastrina sul muro (d0 = filo del muro)."""
    prism(mat, [(x + rx * rng.uniform(0.60, 1.05) * math.cos(t), z + rz * rng.uniform(0.60, 1.05) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)[:-1]], d - 0.017 if d0 is None else d0, d)


def umido(x0, x1, alto, rng, d=0.012):
    """fascia bassa mangiata dall'umidità: due toni con l'orlo irregolare, muffa scura in basso, zoccolino grigio."""
    for mat, z, v, e in ((UC, alto, 0.05, 0.0), (UM, alto * 0.50, 0.07, 0.002)):
        n = max(4, round((x1 - x0) / 0.09))
        xs = np.linspace(x0, x1, n + 1)
        onda = 0.12 * np.sin(xs * 2.3 + z * 9) + 0.07 * np.sin(xs * 5.1 + 1)
        prism(mat, [(x0, 0.0), (x1, 0.0)] + [(a, b) for a, b in zip(xs[::-1], (z + onda + rng.uniform(-v, v, n + 1))[::-1])], -0.005, d + e)
    for _ in range(round((x1 - x0) * 26)):
        w = 0.009 + 0.034 * rng.random() ** 2
        chiazza(MU if rng.random() < 0.65 else GL, rng.uniform(x0 + w * 1.1, x1 - w * 1.1), 0.13 + 0.55 * alto * rng.random() ** 1.3, w, w * rng.uniform(0.5, 1.0), d + 0.004, rng, 7)
    box(SO, x0, x1, 0.0, 0.10, -0.005, d + 0.012)


def mattonelle(c):
    """cotto da 20 cm: dritto a sinistra, lungo il muro di destra e sulla porta, in diagonale in mezzo, come nelle foto."""
    rng, p, f = np.random.default_rng(29), 0.20, 0.004
    x0, x1, e1 = CX0 - c, CX1 - c, CD1 - CD0
    dx0, dx1, de0, de1 = -0.90, 1.50, 1.79, 4.79           # rettangolo in diagonale

    def taglia_a(poly, q):
        """ritaglia il poligono nel rettangolo q = (x0, x1, e0, e1)."""
        for k, v, s in ((0, q[0], 1), (0, q[1], -1), (1, q[2], 1), (1, q[3], -1)):
            out = []
            for a, b in zip(poly, poly[1:] + poly[:1]):
                da, db = s * (a[k] - v), s * (b[k] - v)
                if da >= 0:
                    out.append(a)
                if da * db < 0:
                    t = da / (da - db)
                    out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            poly = out
            if len(poly) < 3:
                return None
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1])) / 2
        return poly if abs(area) > 0.0012 else None

    def posa_una(poly):
        kit.slab((CT, CT, CT2, CT3)[rng.integers(4)], [kit.P(c + x, 0, E(e))[:2] for x, e in poly], -0.012, 0.0)

    for q in ((x0, dx0, 0.0, e1), (dx0, x1, de1, e1), (dx0, x1, 0.0, de0), (dx1, x1, de0, de1)):
        for i in range(math.floor((q[0] + 1.10) / p), math.ceil((q[1] + 1.10) / p)):
            for j in range(math.floor((q[2] - de1) / p), math.ceil((q[3] - de1) / p)):
                a, b = -1.10 + i * p, de1 + j * p
                if (t := taglia_a([(a + f, b + f), (a + p - f, b + f), (a + p - f, b + p - f), (a + f, b + p - f)], (q[0] + f, q[1] - f, q[2] + f, q[3] - f))):
                    posa_una(t)
    m = p / math.sqrt(2)
    for i in range(-20, 21):
        for j in range(-20, 21):
            if (i + j) % 2 == 0:
                a, b = (dx0 + dx1) / 2 + i * m, (de0 + de1) / 2 + j * m
                r = m - f * 1.4
                if (t := taglia_a([(a - r, b), (a, b - r), (a + r, b), (a, b + r)], (dx0 + f, dx1 - f, de0 + f, de1 - f))):
                    posa_una(t)


def cimasa(x, s, e0, e1, largo, z=IMV):
    """capitello bianco a gradini su cui poggia l'arco; x = filo del muro, s = verso la stanza."""
    for z0, z1, g in ((z - 0.27, z - 0.20, 0.02), (z - 0.20, z - 0.10, 0.05), (z - 0.10, z - 0.04, 0.09), (z - 0.04, z, 0.12)):
        box(BI, *sorted((x, x + s * (largo + g))), z0, z1, E(e0 - g), E(e1 + g))


def cappella(D, S, sol):
    """la stanza: volta a stella, arco e nicchione dell'altare, tribuna dei Tondi sopra la porta, banchi, armadietto col racconto."""
    c = (CX0 + CX1) / 2
    larga = (CX1 - CX0) / 2
    rng = np.random.default_rng(1795)
    mattonelle(c)
    scultura.volta_stella(BI, CX0, CX1, E(ARC), E(TRI), IMV, 5.89, H=2.14, h=1.70, n=14)
    # arco dell'altare: due pilastri, ghiera bianca, sottarco; dietro il nicchione viola
    sol(True)
    for s in (-1, 1):
        box(IN, *sorted((c + s * PIL, c + s * larga)), 0.0, IMV, E(0.75), E(ARC))
    sol(False)
    arco_muro(BI, c, IMV, PIL, CX0, CX1, 5.89, E(0.75), E(ARC), 20)
    arco(BI, c, IMV, PIL + 0.23, PIL + 0.23, 0.23, E(ARC) - 0.02, E(ARC) + 0.05, n=24)
    for s in (-1, 1):
        cimasa(c + s * larga, -s, 0.75, ARC, larga - PIL)
        box(IN, *sorted((c + s * (PIL + 0.02), c + s * (larga - 0.09))), 0.12, IMV - 0.27, E(ARC) - 0.01, E(ARC) + 0.035)                  # lesena sul pilastro
        chiazza(UC, c + s * 1.66, 0.55, 0.15, 0.52, E(ARC) + 0.042, rng, 14)
        for _ in range(9):
            w = rng.uniform(0.01, 0.035)
            chiazza(MU, c + s * rng.uniform(1.56, 1.74), rng.uniform(0.14, 0.75), w, w * 0.8, E(ARC) + 0.044, rng, 7)
        box(SO, *sorted((c + s * (PIL - 0.01), c + s * larga)), 0.0, 0.10, E(0.74), E(ARC) + 0.045)
        box(VI, *sorted((c + s * (larga - 0.02), c + s * larga)), 1.9, 3.4, E(0.0), E(0.75))
        box(IN, *sorted((c + s * (larga - 0.02), c + s * larga)), 0.0, 1.9, E(0.0), E(0.75))
    box(VI, CX0, CX1, 0.0, 5.6, E(-0.005), E(0.012))
    arco_muro(VI, c, 3.30, larga - 0.02, CX0 - 0.05, CX1 + 0.05, 5.89, E(-0.005), E(0.76), 20)
    # fianchi
    vecchio = kit.frame[:]
    for s in (-1, 1):
        f = parete(s)
        tratti = [(f(5.51), f(3.64)), (f(2.20), f(ARC))] if s < 0 else [(f(ARC), f(5.51))]
        for a, b in tratti:
            box(IN, a, b, 0.0, IMV, -0.005, 0.008)
            umido(a, b, 1.05, rng)
        a, b = sorted((f(ARC), f(TRI)))
        nastro(BI, [(a, IMV - 0.03), (b, IMV - 0.03)], 0.05, 0.0, 0.035)
        for _ in range(9):
            e = rng.uniform(1.6, 5.2)
            if s < 0 and 1.9 < e < 3.95:
                continue
            chiazza(GL if rng.random() < 0.6 else UC, f(e), rng.uniform(1.5, 3.0), rng.uniform(0.10, 0.34), rng.uniform(0.08, 0.28), 0.012, rng, 19)
        kit.frame[:] = vecchio
    fianco_sinistro(sol, rng)
    kit.frame[:] = vecchio
    tribuna(c, larga, sol, rng)
    altare(c, D, S, sol)
    # banchi, panchetta, sedia
    for x0, x1, e in ((-0.50, 1.40, 3.70), (-0.46, 1.42, 2.60)):
        banco(c + x0, c + x1, E(e), sol)
    banco(c + 0.10, c + 1.72, E(5.13), sol, False)
    x = c + larga - 0.17
    box(LS, x - 0.13, x + 0.13, 0.42, 0.455, E(1.75), E(3.85))
    for e in (1.95, 3.65):
        box(LS, x - 0.11, x + 0.11, 0.0, 0.42, E(e) - 0.02, E(e) + 0.02)
    for e, v in ((1.97, 1), (3.63, -1)):
        tube(LS, (x, 0.12, E(e)), (x, 0.42, E(e + 0.45 * v)), 0.018, seg=5)
    vecchio = kit.frame[:]
    a, b = kit.P(c - 1.52, 0, E(3.9)), kit.P(c - 1.52, 0, E(4.3))
    kit.set_frame(a[:2], b[:2])
    sedia(0.0, 0.0)
    kit.frame[:] = vecchio


def fianco_sinistro(sol, rng):
    """nicchia ad arco ribassato con lo scaffale nero e la leggenda, foto d'epoca, sportello bianco dell'armadietto a muro."""
    f = parete(-1)
    a, b, zs, fr = f(3.64), f(2.20), 2.16, 0.20
    m, w = (a + b) / 2, (b - a) / 2
    fondo = -NIC
    alto = ribassato(m, w, zs, fr, 10)
    sol(True)
    box(CA, f(5.51), a, 0.0, 5.6, fondo, 0.0)
    box(CA, b, f(-0.10), 0.0, 5.6, fondo, 0.0)
    sol(False)
    sopra_arco(CA, alto, 5.6, fondo, 0.0)
    sopra_arco(IN, alto, IMV, -0.005, 0.008)
    box(IN, a - 0.01, b + 0.01, 0.0, zs + fr + 0.05, fondo - 0.02, fondo + 0.008)
    for x in (a, b):
        box(IN, x - 0.012, x + 0.012, 0.0, zs, fondo, 0.004)
    for i, (p, q) in enumerate(zip(alto, alto[1:])):       # orlo chiaro rifatto attorno all'arco
        prism(GL, [p, (p[0], p[1] + 0.11 + 0.03 * (i % 3)), (q[0], q[1] + 0.11 + 0.03 * ((i + 1) % 3)), q], 0.0, 0.014)
    # scaffale
    l, r, g = m - 0.58, m + 0.58, fondo + 0.03
    for x0, x1, z0, z1 in ((l, l + 0.03, 0.05, 0.96), (r - 0.03, r, 0.05, 0.96), (l, r, 0.05, 0.08), (l, r, 0.50, 0.53), (l - 0.02, r + 0.02, 0.95, 0.98)):
        box(LS, x0, x1, z0, z1, g, g + 0.36)
    box(BU, l, r, 0.05, 0.95, g, g + 0.01)
    box(TO, l - 0.01, r + 0.01, 0.98, 0.985, g + 0.02, g + 0.375)
    for i in range(16):                                    # orlo di pizzo
        x = l + (r - l) * (i + 0.5) / 16
        prism(TO, [(x - 0.036, 0.985), (x, 0.92), (x + 0.036, 0.985)], g + 0.372, g + 0.378)
    box(CA, m - 0.24, m + 0.10, 0.985, 0.992, g + 0.10, g + 0.33)                        # registro aperto
    box(MU, m - 0.072, m - 0.068, 0.992, 0.994, g + 0.10, g + 0.33)
    wedge(RO, r - 0.32, r - 0.05, [(g + 0.20, 0.985), (g + 0.26, 0.985), (g + 0.12, 1.25), (g + 0.06, 1.25)])                             # raccoglitore rosso
    box(RO, r - 0.38, r - 0.10, 0.53, 0.56, g + 0.10, g + 0.32)
    box(TO, l + 0.08, l + 0.34, 0.53, 0.55, g + 0.08, g + 0.32)
    # la leggenda: il testo sta nella texture (foglio_leggenda), in rilievo peserebbe 40.000 triangoli
    z0, z1, d = 1.20, 1.98, fondo + 0.03
    box(LS, m - 0.56, m + 0.56, z0, z1, fondo, d)
    box(OT, m - 0.523, m + 0.523, z0 + 0.037, z1 - 0.037, d - 0.01, d + 0.003)
    box(LG, m - FOGLIO[0] / 2, m + FOGLIO[0] / 2, z0 + 0.045, z0 + 0.045 + FOGLIO[1], d - 0.01, d + 0.007)
    # nastri della taranta appesi al chiodo, sullo spigolo destro
    x = b + 0.045
    for k, col in enumerate((AZ, RO, OR, FO, AZ, RO)):
        y = x + 0.014 * (k - 2.5)
        nastro(col, curva([(x, 1.72), (y - 0.01, 1.56), (y + 0.02, 1.40), (y + 0.012 * (k - 2), 1.20 - 0.03 * (k % 3))], 3), 0.013, 0.012 + 0.003 * k, 0.015 + 0.003 * k)
    # foto in bianco e nero, armadietto
    x = f(1.98)
    box(VE, x - 0.12, x + 0.12, 1.45, 1.63, 0.0, 0.022)
    box(TO, x - 0.115, x + 0.115, 1.455, 1.625, 0.02, 0.025)
    box(UM, x - 0.095, x + 0.095, 1.475, 1.605, 0.02, 0.027)
    for k, (u, h) in enumerate(((-0.07, 0.06), (-0.04, 0.05), (-0.015, 0.07), (0.03, 0.055), (0.065, 0.06))):
        box(MU, x + u - 0.012, x + u + 0.012, 1.475, 1.475 + h, 0.02, 0.029)
        disc(MU if k % 2 else TO, x + u, 1.475 + h + 0.011, 0.011, 0.02, 0.030, seg=8)
    x = f(1.56)
    box(CR, x - 0.25, x + 0.25, 0.85, 1.78, 0.0, 0.035)
    for z0, z1 in ((0.92, 1.28), (1.35, 1.71)):
        nastro(BI, [(x - 0.17, z0), (x + 0.17, z0), (x + 0.17, z1), (x - 0.17, z1), (x - 0.17, z0)], 0.025, 0.03, 0.045)
    ball(FE, x - 0.21, 1.31, 0.05, 0.014, seg=6)


def righe_scritte(x0, x1, z0, z1, n, d, mat=None):
    """testo che da lontano sembra testo: righe divise in parole."""
    rng = np.random.default_rng(int(abs(x0) * 1000) + n)
    p = (z0 - z1) / max(1, n - 1)
    for i in range(n):
        x = x0
        fine = x1 if i % 5 != 4 else x0 + (x1 - x0) * 0.55
        while x < fine - 0.004:
            y = min(fine, x + (x1 - x0) * rng.uniform(0.05, 0.16))
            box(mat or UM, x, y, z0 - p * i - p * 0.20, z0 - p * i + p * 0.20, d - 0.003, d)
            x = y + (x1 - x0) * 0.018


def tribuna(c, larga, sol, rng):
    """palchetto dei padroni di casa sopra la porta: volta ribassata, cornice di pietra, mensole a voluta; sotto, acquasantiera e cartelli."""
    pi, q = 0.13, larga - 0.13
    d0, d1 = E(TRI), CD1
    sopra_arco(IN, ribassato(c, q, 2.88, 0.38, 14), 3.56, d0, d1)
    sol(True)
    for s in (-1, 1):
        box(IN, *sorted((c + s * q, c + s * larga)), 0.0, 3.56, d0 + 0.32, d1)
    sol(False)
    for s in (-1, 1):
        x0, x1 = sorted((c + s * (q - 0.05), c + s * larga))
        box(ME, x0, x1, 2.80, 2.88, d0 - 0.05, d1)
        x0, x1 = sorted((c + s * (q - 0.02), c + s * larga))
        box(ME, x0, x1, 2.74, 2.80, d0 - 0.02, d1)
        wedge(FI, x0, x1, [(d0 + 0.33, 2.74), (d0, 2.74), (d0 + 0.02, 2.62), (d0 + 0.10, 2.50), (d0 + 0.20, 2.52), (d0 + 0.26, 2.45), (d0 + 0.33, 2.42)])
        for dd, z, r in ((d0 + 0.09, 2.60, 0.10), (d0 + 0.28, 2.46, 0.055)):
            tube(FI, (x0 - 0.012, z, dd), (x1 + 0.012, z, dd), r, seg=12)
            tube(ME, (x0 - 0.022, z, dd), (x1 + 0.022, z, dd), r * 0.45, seg=8)
        cimasa(c + s * larga, -s, TRI - 0.34, TRI, 0.02)
        # muro ammalorato sotto la tribuna
        vecchio = kit.frame[:]
        p, r = ((c - q, d1), (c - q, d0 + 0.32)) if s < 0 else ((c + q, d0 + 0.32), (c + q, d1))
        a, b = kit.P(p[0], 0, p[1]), kit.P(r[0], 0, r[1])
        h = kit.set_frame(a[:2], b[:2])
        umido(-h, h, 1.15, rng)
        chiazza(GL, 0.0, 2.35, 0.20, 0.14, 0.012, rng, 17)
        if s < 0:
            cartelli(h)
        kit.frame[:] = vecchio
    # parapetto, soffitto e luce dell'ovale (sopra non c'è foto: stimati)
    box(IN, CX0, CX1, 3.50, 3.56, d0, d1)
    box(IN, CX0, CX1, 3.56, 4.30, d0 + 0.02, d0 + 0.14)
    box(BI, CX0, CX1, 4.30, 4.37, d0 - 0.02, d0 + 0.18)
    box(BI, CX0, CX1, 5.60, 5.89, d0, d1)
    for x in (CX0, CX1):
        box(IN, x - 0.02, x + 0.02, 3.5, 5.7, d0, d1)
    disc_ovale(LU, CAMP, OZ, OA + 0.03, OB + 0.03, -0.42, -0.36)
    # controfacciata
    a, b = CAMP - LUCE - 0.06, CAMP + LUCE + 0.06
    vecchio = kit.frame[:]
    p, r = kit.P(CX1, 0, d1), kit.P(CX0, 0, d1)
    h = kit.set_frame(p[:2], r[:2])
    g = lambda x: CX1 - x - h
    for x0, x1 in ((g(CX1), g(b)), (g(a), g(CX0))):
        box(IN, x0, x1, 0.0, 3.6, -0.005, 0.008)
        umido(x0, x1, 1.20, rng)
    x = g(b) - 0.34                                        # contatore della luce col suo cavo
    box(FE, x - 0.10, x + 0.08, 1.98, 2.32, 0.0, 0.03)
    box(TO, x - 0.13, x + 0.05, 1.78, 2.10, 0.02, 0.14)
    box(BU, x - 0.09, x + 0.01, 2.00, 2.06, 0.14, 0.144)
    c1 = curva([(x + 0.07, 2.08), (x + 0.08, 1.75), (x + 0.10, 1.45), (x + 0.17, 1.25), (x + 0.33, 1.20)], 4)
    for p, r in zip(c1, c1[1:]):
        tube(BU, (*p, 0.02), (*r, 0.02), 0.011, seg=5)
    kit.frame[:] = vecchio
    # acquasantiera di pietra, dove il pilastro fa angolo col muro
    x, d = c - q + 0.02, d0 + 0.20
    lathe(ZO, x, d, 1.00, [(0.0, 0.03), (0.03, 0.10), (0.10, 0.165), (0.20, 0.19), (0.22, 0.20), (0.25, 0.185), (0.27, 0.20), (0.31, 0.205), (0.31, 0.165), (0.25, 0.13)], seg=18)
    disc_acqua(x, d, 1.262)


def disc_acqua(x, d, z):
    lathe(VE, x, d, z, [(0.0, 0.135), (0.004, 0.135)], seg=16)


def cartelli(h):
    """sul pilastro accanto alla porta: il divieto di ballare e la targa."""
    x, d = -h + 0.36, 0.02
    box(RO2, x - 0.24, x + 0.24, 1.72, 2.08, 0.0, d)
    box(CR, x - 0.205, x + 0.205, 1.755, 2.045, 0.0, d + 0.003)
    for z0, z1 in ((1.99, 2.03), (1.825, 1.855)):
        box(GL, x - 0.205, x + 0.205, z0, z1, 0.0, d + 0.0045)
    for k, t in enumerate(("È ASSOLUTAMENTE VIETATO", "DANZARE IN CHIESA E", "ARRAMPICARSI SULL'ALTARE")):
        kit.inscription(t, x - 0.18, x + 0.18, 1.965 - 0.045 * k, 0.026, d + 0.006, SC, res=2)
    righe_scritte(x - 0.17, x + 0.17, 1.812, 1.775, 3, d + 0.0055)
    box(OT, x - 0.15, x + 0.15, 1.42, 1.60, 0.0, 0.012)
    kit.inscription("PROPRIETÀ", x - 0.12, x + 0.12, 1.55, 0.045, 0.014, SC, res=2)
    kit.inscription("PRIVATA", x - 0.09, x + 0.09, 1.475, 0.045, 0.014, SC, res=2)


def contorno_tela(g=0.0):
    """orlo mistilineo del quadro, da sinistra in basso a destra in basso, allargato di g: (x dall'asse, z)."""
    m = [(0.62, 2.00), (0.62, 3.80), (0.54, 3.84), (0.46, 3.90), (0.40, 3.97), (0.35, 3.96)]
    m += [(0.35 * math.cos(t), 3.96 + 0.18 * math.sin(t)) for t in np.linspace(0.25, math.pi / 2, 6)]
    if g:
        n = []
        for i, p in enumerate(m):
            a, b = m[max(0, i - 1)], m[min(len(m) - 1, i + 1)]
            ln = math.dist(a, b) or 1
            h = g * (1 - 0.45 * i / (len(m) - 1))            # in cima la cornice è più stretta
            n.append((p[0] + h * (b[1] - a[1]) / ln, p[1] - h * (b[0] - a[0]) / ln))
        n[0], n[-1] = (n[0][0], 2.00 - g), (0.0, 4.14 + g * 0.55)
        m = n
    return [(-x, z) for x, z in m] + [(x, z) for x, z in m[-2::-1]]


def altare(c, D, S, sol):
    """altare a portelle in pietra leccese: tela mistilinea, specchi di marmo verde, volute, testine alate, tabernacolo e tende gialle."""
    T = lambda pts: [(c + x, z) for x, z in pts]
    # mostra: fondo, lesene, specchi verdi
    corpo = [(-1.03, 1.95), (1.03, 1.95), (1.03, 4.25), (0.90, 4.40), (0.60, 4.52), (0.30, 4.64), (0.0, 4.68), (-0.30, 4.64), (-0.60, 4.52), (-0.90, 4.40), (-1.03, 4.25)]
    prism(AL, T(corpo), E(0.0), E(0.12))
    prism(MR, T([(-0.90, 3.90), (0.90, 3.90), (0.90, 4.33), (0.58, 4.44), (0.28, 4.56), (0.0, 4.60), (-0.28, 4.56), (-0.58, 4.44), (-0.90, 4.33)]), E(0.10), E(0.128))
    prism(SP, T(contorno_tela(0.012)), E(0.10), E(0.150))
    for g, l, e, mat in ((0.018, 0.036, 0.200, OT), (0.060, 0.050, 0.215, AL), (0.092, 0.018, 0.200, CO), (0.122, 0.044, 0.250, AL), (0.152, 0.018, 0.195, CO), (0.178, 0.036, 0.215, AL)):
        p = T(contorno_tela(g))
        nastro(mat, p + [p[0]], l, E(0.10), E(e))
    for s in (-1, 1):
        x = lambda a, b: sorted((c + s * a, c + s * b))
        box(AL, *x(0.955, 1.03), 1.95, 4.02, E(0.10), E(0.19))
        for z0, z1, w in ((2.52, 3.10, 0.83), (3.20, 3.86, 0.83)):
            box(MV, *x(w, 0.955), z0, z1, E(0.10), E(0.145))
        prism(MV, T([(s * 0.80, 2.06), (s * 1.10, 2.06), (s * 1.03, 2.50), (s * 0.83, 2.50)]), E(0.05), E(0.145))
        disc(AL, c + s * 0.892, 3.15, 0.055, E(0.10), E(0.18), seg=14)
        disc(FI, c + s * 0.892, 3.15, 0.022, E(0.10), E(0.20), seg=10)
        # volute alte e basse, capitello della lesena
        box(AL, *x(0.90, 1.10), 4.02, 4.10, E(0.05), E(0.23))
        box(AL, *x(0.93, 1.06), 4.10, 4.30, E(0.05), E(0.24))
        voluta(c, s, [(1.00, 3.72), (1.05, 3.88), (1.12, 3.96), (1.20, 4.03)], 1.17, 4.07, 0.085, 0.07, 0.22)
        voluta(c, s, [(0.86, 3.88), (0.80, 4.00), (0.84, 4.08), (0.92, 4.09)], 0.88, 4.05, 0.055, 0.045, 0.27)
        voluta(c, s, [(0.78, 2.10), (0.75, 2.24), (0.80, 2.36), (0.86, 2.50)], 0.80, 2.10, 0.055, 0.045, 0.24)
        voluta(c, s, [(0.62, 4.03), (0.70, 4.02), (0.74, 4.12), (0.68, 4.20)], 0.66, 4.17, 0.050, 0.04, 0.27)
        voluta(c, s, [(1.16, 1.99), (1.08, 2.12), (1.055, 2.30), (1.08, 2.46), (1.14, 2.57), (1.22, 2.59)], 1.215, 2.525, 0.065, 0.10, 0.22)
        voluta(c, s, [(1.22, 1.86), (1.38, 1.90), (1.52, 1.98), (1.59, 2.12), (1.58, 2.30)], 1.50, 2.05, 0.055, 0.08, 0.18)
        for k in range(6):                                 # ciuffo di foglie di pietra
            t = -0.3 + 0.62 * k
            tube(FI, (c + s * 1.58, 2.36, E(0.11)), (c + s * 1.58 + 0.10 * math.cos(t), 2.38 + 0.12 * math.sin(t), E(0.15)), 0.030, 0.012, seg=6)
        # frange a goccia sopra la tela
        for k in range(8):
            q = c + s * (0.42 + 0.052 * k)
            z, l = 4.53 - 0.022 * k, 0.085 + 0.030 * (k % 2)
            prism(AL, [(q - 0.021, z), (q + 0.021, z), (q + 0.017, z - l * 0.6), (q, z - l), (q - 0.017, z - l * 0.6)], E(0.10), E(0.160))
        # cornice spezzata che sale verso il centro
        g = [(1.16, 4.30), (0.96, 4.36), (0.955, 4.43), (0.74, 4.47), (0.50, 4.56), (0.28, 4.64), (0.0, 4.67)]
        g = T([(s * px, z) for px, z in g])
        for dz, l, e, mat in ((0.055, 0.05, 0.46, AL), (0.012, 0.045, 0.41, AL), (-0.020, 0.025, 0.31, CO), (-0.042, 0.03, 0.30, AL)):
            nastro(mat, [(px, z + dz) for px, z in g], l, E(0.0), E(e))
        chiocciola(FI, c + s * 0.105, 4.70, 0.095, E(0.30), E(0.51), s=s, giri=1.5, spesso=0.30)
        disc(AL, c + s * 0.105, 4.70, 0.085, E(0.2), E(0.48), seg=14)
        # tende gialle delle due porticine, architrave di pietra
        a, b = x(1.17, 1.80)
        box(VI, a, b, 0.0, 1.64, E(0.0), E(0.02))
        n = 8
        for k in range(n):
            q = a + (k + 0.5) * (b - a) / n
            lathe(OR, q, E(0.09 + 0.045 * (k % 2)), 0.03, [(0.0, 0.052), (0.8, 0.043), (1.48, 0.038)], seg=8)
            lathe(OR, q, E(0.10), 1.51, [(0.0, 0.040), (0.02, 0.046), (0.10, 0.036)], seg=8)
        tube(FE, (a, 1.62, E(0.10)), (b, 1.62, E(0.10)), 0.010, seg=6)
        box(AL, *x(1.08, 1.86), 1.64, 1.77, E(0.0), E(0.20))
        box(AL, *x(1.10, 1.85), 1.77, 1.80, E(0.0), E(0.24))
        box(ME, *x(1.80, 1.86), 0.0, 1.64, E(0.0), E(0.16))
        # mensola a voluta col vaso di verde
        voluta(c, s, [(1.00, 1.48), (1.07, 1.60), (1.16, 1.70), (1.30, 1.80), (1.32, 1.90)], 1.25, 1.84, 0.085, 0.11, 0.42)
        lathe(AL, c + s * 1.20, E(0.30), 1.93, [(0.0, 0.10), (0.03, 0.15), (0.10, 0.17), (0.13, 0.19), (0.13, 0.15), (0.10, 0.13)], seg=14)
        cespuglio(c + s * 1.20, 2.04, E(0.32), 0.24, 0.20, 0.24, 95, seme=61 + s)
    # conchiglia in cima, testine alate, chiave
    for k in range(7):
        t = math.pi * (0.14 + 0.72 * k / 6)
        tube(FI, (c, 4.72, E(0.40)), (c + 0.125 * math.cos(t), 4.72 + 0.17 * math.sin(t), E(0.46)), 0.020, 0.030, seg=6)
    ball(FI, c, 4.71, E(0.46), 0.045, seg=8)
    posa(AL, S["testina"], c, 4.45, E(0.25), 0.58)
    for s in (-1, 1):
        posa(AL, S["testina"], c + s * 0.27, 4.36, E(0.22), 0.50)
    # gradone dell'altare con gli specchi, tabernacolo
    box(SA, c - 1.05, c + 1.05, 0.0, 1.88, E(0.0), E(0.26))
    box(AL, c - 1.00, c + 1.00, 1.88, 1.95, E(0.0), E(0.32))
    for s in (-1, 1):
        a, b = sorted((c + s * 0.34, c + s * 0.80))
        nastro(AL, [(a, 1.24), (b, 1.24), (b, 1.60), (a, 1.60), (a, 1.24)], 0.035, E(0.25), E(0.29))
        box(AL, a, b, 1.60, 1.66, E(0.25), E(0.30))
        nastro(FI, curva(T([(s * 0.28, 1.82), (s * 0.44, 1.88), (s * 0.62, 1.86), (s * 0.78, 1.78)]), 3), 0.04, E(0.25), E(0.33))
        chiocciola(FI, c + s * 0.80, 1.81, 0.055, E(0.25), E(0.33), s=-s, giri=1.4, spesso=0.32)
        box(AL, *sorted((c + s * 0.13, c + s * 0.21)), 1.10, 1.70, E(0.2), E(0.40))
        candeliere(c + s * 0.70, 1.10, E(0.42))
    box(AL, c - 0.21, c + 0.21, 1.62, 1.70, E(0.2), E(0.40))
    box(AL, c - 0.26, c + 0.26, 1.70, 1.75, E(0.2), E(0.44))
    prism(AL, T(ribassato(0, 0.22, 1.75, 0.10, 8)), E(0.2), E(0.41))
    disc(FI, c, 1.87, 0.055, E(0.3), E(0.40), seg=12)
    box(TO, c - 0.13, c + 0.13, 1.10, 1.62, E(0.2), E(0.37))                            # sportello col velo di pizzo
    for k in range(7):                                     # rombi del pizzo e l'ombra del vano dietro
        for q in range(4):
            x, z = c + (q - 1.5) * 0.062, 1.17 + 0.064 * k
            prism(UC if k > 3 else UM, [(x - 0.020, z), (x, z - 0.020), (x + 0.020, z), (x, z + 0.020)], E(0.365), E(0.373))
    # mensa: corpo scolpito, tovaglia col pizzo
    sol(True)
    box(SA, c - 0.72, c + 0.72, PRE, 1.04, E(0.0), E(0.62))
    sol(False)
    box(SA, c - 0.60, c + 0.60, PRE, 0.24, E(0.6), E(0.74))
    wedge(SA, c - 0.50, c + 0.50, [(E(0.6), 0.24), (E(0.70), 0.24), (E(0.73), 0.40), (E(0.80), 0.70), (E(0.84), 1.04), (E(0.6), 1.04)])
    for s in (-1, 1):
        voluta(c, s, [(0.40, 0.34), (0.47, 0.50), (0.46, 0.66), (0.52, 0.80)], 0.50, 0.80, 0.075, 0.08, 0.90)
        chiocciola(FI, c + s * 0.12, 0.66, 0.11, E(0.74), E(0.86), s=s, giri=1.3, spesso=0.36)
        posa(FI, S["testina"], c + s * 0.25, 0.62, E(0.78), 0.26)
    posa(FI, D["cherubino"], c, 0.44, E(0.76), 0.26)
    w = 0.83
    box(AL, c - w + 0.02, c + w - 0.02, 1.02, 1.09, E(0.3), E(1.05))
    box(TO, c - w, c + w, 1.09, 1.10, E(0.30), E(1.09))
    box(TO, c - w, c + w, 0.92, 1.10, E(1.075), E(1.09))
    n = 22
    for i in range(n):
        q, p = c - w + 2 * w * (i + 0.5) / n, w / n
        prism(TO, [(q - p, 0.925), (q, 0.87), (q + p, 0.925)], E(1.077), E(1.088))
        prism(UM, [(q - 0.012, 0.945), (q, 0.93), (q + 0.012, 0.945), (q, 0.96)], E(1.080), E(1.0905))
    for s in (-1, 1):                                      # i lembi che pendono ai lati
        vecchio = kit.frame[:]
        a, b = (kit.P(c + s * w, 0, E(0.50)), kit.P(c + s * w, 0, E(1.09)))
        h = kit.set_frame(*((a[:2], b[:2]) if s > 0 else (b[:2], a[:2])))
        prism(TO, [(-h, 1.10), (h, 1.10), (h, 0.34 if s > 0 else 0.42), (h * 0.5, 0.30), (0, 0.38), (-h * 0.5, 0.30), (-h, 0.42 if s > 0 else 0.34)], -0.008, 0.008)
        for i in range(7):
            q = -h + 2 * h * (i + 0.5) / 7
            chiazza(TO, q, 0.33, 0.045, 0.05, 0.010, np.random.default_rng(i), 6)
        kit.frame[:] = vecchio
    for i in range(12):                                    # fila di verde sul bordo della mensa
        cespuglio(c - 0.76 + 0.138 * i, 1.105, E(0.90 + 0.03 * (i % 2)), 0.13, 0.13, 0.15, 42, seme=300 + i)
    # predella ottagonale di marmo con la lapide
    ott = [(-0.63, 1.67), (-0.86, 1.45), (-0.86, 0.45), (0.86, 0.45), (0.86, 1.45), (0.63, 1.67)]
    sol(True)
    kit.slab(MA, [kit.P(c + x, 0, E(e))[:2] for x, e in ott], 0.0, PRE)
    sol(False)
    kit.slab(MB, [kit.P(c + x, 0, E(e))[:2] for x, e in ((-0.52, 1.62), (-0.52, 1.22), (0.52, 1.22), (0.52, 1.62))], PRE, PRE + 0.012)
    rng = np.random.default_rng(7)
    for i in range(3):                                     # la dedica consumata
        q = -0.26
        while q < 0.24:
            w2 = rng.uniform(0.03, 0.09)
            kit.slab(MU, [kit.P(c + a, 0, E(b))[:2] for a, b in ((q, 1.36 + 0.07 * i), (q + w2, 1.36 + 0.07 * i), (q + w2, 1.385 + 0.07 * i), (q, 1.385 + 0.07 * i))], PRE + 0.010, PRE + 0.0135)
            q += w2 + 0.02
    cespuglio(c, PRE + 0.01, E(1.08), 0.50, 0.24, 0.26, 210, seme=402)
    for k in range(9):                                     # fiori chiari
        t = 2.4 * k
        q = 0.035 * math.sqrt(k)
        lathe(CR, c + q * math.cos(t) - 0.03, E(1.10) + q * math.sin(t), PRE + 0.21 + 0.02 * (k % 3), [(0.0, 0.010), (0.022, 0.052), (0.020, 0.012)], seg=7)
    # campanella di ferro battuto sul pilastro di destra, con la corda gialla
    x, z, d = c + PIL - 0.02, 2.62, E(0.80)
    for z0, z1 in ((z - 0.12, z + 0.26),):
        tube(FE, (x, z0, d), (x, z1, d), 0.011, seg=5)
    tube(FE, (x, z + 0.02, d), (x - 0.18, z + 0.02, d), 0.010, seg=5)
    chiocciola(FE, x - 0.08, z + 0.09, 0.06, d - 0.008, d + 0.008, s=-1, giri=1.4, spesso=0.24)
    chiocciola(FE, x - 0.08, z - 0.05, 0.05, d - 0.008, d + 0.008, s=1, giri=1.4, spesso=0.24)
    lathe(OT, x - 0.15, d, z - 0.10, [(0.0, 0.050), (0.02, 0.040), (0.07, 0.030), (0.09, 0.010)], seg=10)
    tube(OR, (x - 0.02, z - 0.10, d), (x - 0.01, 0.95, d + 0.02), 0.006, seg=4)


def voluta(c, s, punti, x, z, r, largo, e):
    """nastro di pietra che finisce in un ricciolo; punti e centro del ricciolo misurati dall'asse."""
    nastro(FI, curva([(c + s * a, b) for a, b in punti], 4), largo, E(0.0), E(e))
    disc(AL, c + s * x, z, r * 0.92, E(0.0), E(e), seg=12)
    chiocciola(FI, c + s * x, z, r, E(0.02), E(e) + 0.025, s=s, giri=1.4, spesso=0.32)


def candeliere(x, z, d):
    """candeliere di ferro a tre bracci."""
    lathe(FE, x, d, z, [(0.0, 0.07), (0.012, 0.07), (0.03, 0.02), (0.36, 0.011), (0.37, 0.034), (0.385, 0.034), (0.39, 0.012)], seg=8)
    lathe(CR, x, d, z + 0.385, [(0.0, 0.011), (0.13, 0.010)], seg=6)
    for s in (-1, 1):
        p = curva([(x, z + 0.20), (x + s * 0.06, z + 0.17), (x + s * 0.115, z + 0.20), (x + s * 0.12, z + 0.25)], 3)
        for a, b in zip(p, p[1:]):
            tube(FE, (*a, d), (*b, d), 0.008, seg=5)
        lathe(FE, x + s * 0.12, d, z + 0.245, [(0.0, 0.012), (0.01, 0.032), (0.025, 0.032)], seg=8)
        lathe(CR, x + s * 0.12, d, z + 0.27, [(0.0, 0.011), (0.12, 0.010)], seg=6)


def banco(x0, x1, d, sol, ginocchio=True):
    """banco di noce visto nelle foto: spalliera a tre specchi con la mensola, fianchi sagomati, sedile verso l'altare, inginocchiatoio dietro."""
    fianco = [(-0.46, 0.0), (0.14, 0.0), (0.16, 0.06), (0.08, 0.10), (0.07, 0.22), (0.06, 0.50), (0.05, 0.88), (-0.05, 0.88), (-0.08, 0.50), (-0.46, 0.45), (-0.44, 0.34), (-0.36, 0.26), (-0.38, 0.12), (-0.48, 0.06)]
    for x in (x0, x1 - 0.04):
        wedge(LN, x, x + 0.04, [(d + a, z) for a, z in fianco])
    box(LN, x0, x1, 0.43, 0.46, d - 0.47, d - 0.05)                                     # sedile
    box(LN, x0 - 0.02, x1 + 0.02, 0.88, 0.915, d - 0.10, d + 0.12)                       # mensola
    n, a, b = 3, x0 + 0.04, x1 - 0.04
    for z0, z1 in ((0.80, 0.88), (0.44, 0.50), (0.18, 0.23)):
        box(LN, a, b, z0, z1, d - 0.02, d + 0.03)
    for i in range(n + 1):
        x = a + (b - a) * i / n
        box(LN, max(a, x - 0.035), min(b, x + 0.035), 0.18, 0.88, d - 0.022, d + 0.034)
    for i in range(n):
        p, q = a + (b - a) * i / n + 0.035, a + (b - a) * (i + 1) / n - 0.035
        box(LN2, p, q, 0.50, 0.80, d - 0.012, d + 0.008)
        nastro(LN, [(p + 0.03, 0.53), (q - 0.03, 0.53), (q - 0.03, 0.77), (p + 0.03, 0.77), (p + 0.03, 0.53)], 0.014, d, d + 0.016)
    if ginocchio:
        box(LN, x0 + 0.01, x1 - 0.01, 0.17, 0.20, d + 0.05, d + 0.29)
        for x in (x0, x1 - 0.045):
            wedge(LN, x, x + 0.045, [(d + 0.05, 0.0), (d + 0.36, 0.0), (d + 0.38, 0.05), (d + 0.30, 0.09), (d + 0.26, 0.17), (d + 0.05, 0.17)])
    # solo per le collisioni, un blocco semplice (sta dentro il banco)
    sol(True)
    box(LN2, x0 + 0.005, x1 - 0.005, 0.44, 0.455, d - 0.45, d - 0.02)
    box(LN2, x0 + 0.005, x1 - 0.005, 0.19, 0.225, d - 0.015, d + 0.025)
    box(LN2, x0 + 0.005, x1 - 0.005, 0.80, 0.90, d - 0.015, d + 0.025)
    sol(False)


def sedia(x, d):
    """sedia di faggio curvato, schienale al muro."""
    box(LN, x - 0.20, x + 0.20, 0.44, 0.465, d - 0.21, d + 0.19)
    for s in (-1, 1):
        tube(LN, (x + s * 0.19, 0.0, d - 0.21), (x + s * 0.165, 0.45, d - 0.17), 0.015, 0.020, seg=6)
        p = [(x + s * 0.18, 0.0, d + 0.25), (x + s * 0.17, 0.44, d + 0.17), (x + s * 0.17, 0.62, d + 0.19), (x + s * 0.16, 0.86, d + 0.26)]
        for a, b in zip(p, p[1:]):
            tube(LN, a, b, 0.019, seg=6)
        for z in (0.17, 0.27):
            tube(LN, (x + s * 0.182, z, d - 0.19), (x + s * 0.178, z, d + 0.21), 0.011, seg=5)
    for z in (0.20, 0.28):
        tube(LN, (x - 0.18, z, d - 0.19), (x + 0.18, z, d - 0.19), 0.011, seg=5)
    sp = [(-0.19, 0.64), (0.19, 0.64), (0.20, 0.72), (0.18, 0.86), (0.10, 0.885), (-0.10, 0.885), (-0.18, 0.86), (-0.20, 0.72)]
    prism(LN, [(x + a, z) for a, z in sp], d + 0.205, d + 0.225)


def pozzo(D, sol):
    """campata aperta sulla corte: San Paolo affrescato nella nicchia, il pozzo murato col coperchio di ferro."""
    crociera(IN, BX0, BX1, BD0 + 0.6, BD1, 3.45, 5.89, 1.95, 14)
    vecchio = kit.frame[:]
    a, b = kit.P(BX1, 0, BD1), kit.P(BX0, 0, BD1)           # parete vista dalla corte: x cresce verso l'androne
    h = kit.set_frame(a[:2], b[:2])
    c, w, zi = -0.35, 0.36, 2.50
    fuori = 0.16
    for q0, q1 in ((-h, c - w), (c + w, h)):
        box(IN, q0, q1, 0.55, 3.30, 0.0, fuori)
        box(UM, q0, q1, 0.0, 0.58, 0.0, fuori + 0.004)
    box(UM, c - w, c + w, 0.0, 0.80, 0.0, fuori)
    arco_muro(IN, c, zi, w, c - w - 0.02, c + w + 0.02, 3.30, 0.0, fuori, 12)
    box(ME, -h, h, 3.30, 3.40, 0.0, fuori + 0.07)
    box(IN, -h, h, 3.40, 5.7, 0.0, 0.02)
    box(BU, c - 0.02, c + 1.25, 3.75, 5.05, 0.02, 0.05)                                # finestra scura sopra il cornicione
    for q0, q1, z0, z1 in ((c - 0.12, c + 1.35, 5.05, 5.15), (c - 0.12, c - 0.02, 3.75, 5.05), (c + 1.25, c + 1.35, 3.75, 5.05)):
        box(ME, q0, q1, z0, z1, 0.02, 0.09)
    prism(PZ, [(c - w, 0.80), (c + w, 0.80)] + kit.arc_pts(c, zi, w, w, 0, math.pi, 14), 0.02, 0.045)
    for q in (-1, 1):                                      # cornice dipinta rossa e gialla
        box(CC, *sorted((c + q * w, c + q * (w + 0.11))), 1.30, zi, fuori - 0.02, fuori + 0.012)
        box(OR, *sorted((c + q * (w + 0.11), c + q * (w + 0.135))), 1.45, zi, fuori - 0.02, fuori + 0.014)
    arco(CC, c, zi, w + 0.11, w + 0.11, 0.11, fuori - 0.02, fuori + 0.012, n=14)
    arco(OR, c, zi, w + 0.135, w + 0.135, 0.025, fuori - 0.02, fuori + 0.014, n=14)
    sol(True)
    ott = [(-0.42, fuori), (-0.42, 0.52), (-0.24, 0.72), (0.24, 0.72), (0.42, 0.52), (0.42, fuori)]
    scultura_poligono(RU, [(c + x, d) for x, d in ott], 0.0, 0.70)
    sol(False)
    scultura_poligono(ZO, [(c + x * 1.12, d if d == fuori else d + 0.05) for x, d in ott], 0.70, 0.76)
    scultura_poligono(FE, [(c + x * 1.16, d if d == fuori else d + 0.07) for x, d in ott], 0.76, 0.80)
    box(FE, c - 0.015, c + 0.015, 0.80, 0.815, fuori, 0.76)
    box(FE, c - 0.46, c + 0.46, 0.80, 0.815, 0.44, 0.47)
    lathe(BU, c - 0.56, fuori, 0.86, [(0.0, 0.02), (0.05, 0.05), (0.09, 0.02)], seg=8)
    kit.frame[:] = vecchio
    # porta murata con la cornice di pietra e la fotografia-racconto, sulla parete di destra
    a, b = kit.P(BX1, 0, BD0), kit.P(BX1, 0, BD1)
    h = kit.set_frame(a[:2], b[:2])
    box(IN, -h, h, 0.0, 5.7, -0.01, 0.015)
    c = 1.35
    for q in (-1, 1):
        box(RU, *sorted((c + q * 0.62, c + q * 0.90)), 0.0, 2.75, 0.0, 0.10)
    box(RU, c - 0.90, c + 0.90, 2.45, 2.75, 0.0, 0.10)
    box(TO, c - 0.60, c + 0.60, 0.55, 2.43, 0.01, 0.04)
    box(BU, c - 0.40, c + 0.40, 1.15, 2.20, 0.04, 0.046)
    kit.frame[:] = vecchio
    lathe(CC, BX1 - 0.65, BD1 - 1.35, 0.0, [(0.0, 0.20), (0.05, 0.22), (0.36, 0.30), (0.46, 0.33), (0.46, 0.27), (0.40, 0.25)], seg=14)
    pianta(BX1 - 0.65, 0.42, BD1 - 1.35, 0.72, 20, seme=5)


def scultura_poligono(mat, pt, z0, z1):
    """poligono in pianta dato in coordinate di parete (x, d)."""
    kit.slab(mat, [kit.P(x, 0, d)[:2] for x, d in pt], z0, z1)


# ---- arredo della strada -----------------------------------------------------------------------------------------------------
def arredo():
    # lanterna sul braccio di ferro battuto, a sinistra
    x, z = -5.52, 5.02
    disc(FE, x, z - 0.32, 0.07, 0.0, 0.03, seg=8)
    tube(FE, (x, z - 0.02, 0.0), (x, z - 0.02, 0.92), 0.018, seg=6)
    vecchio = kit.frame[:]
    a, b = kit.P(x, 0, 0.0), kit.P(x, 0, 1.0)
    kit.set_frame(a[:2], b[:2])
    chiocciola(FE, -0.30, z - 0.17, 0.13, -0.012, 0.012, s=1, giri=1.6, spesso=0.22)
    chiocciola(FE, -0.02, z - 0.12, 0.09, -0.012, 0.012, s=-1, giri=1.6, spesso=0.24)
    nastro(FE, curva([(-0.50, z - 0.36), (-0.36, z - 0.33), (-0.10, z - 0.22), (0.16, z - 0.13), (0.40, z - 0.03)], 4), 0.028, -0.012, 0.012)
    kit.frame[:] = vecchio
    d = 0.92
    lathe(FE, x, d, z - 0.03, [(0.0, 0.03), (0.06, 0.05), (0.10, 0.12), (0.12, 0.12)], seg=8)
    lathe(LU, x, d, z + 0.10, [(0.0, 0.105), (0.40, 0.185)], seg=4)
    for t in range(4):
        q = math.pi / 2 * t
        tube(FE, (x + 0.11 * math.cos(q), z + 0.10, d + 0.11 * math.sin(q)), (x + 0.195 * math.cos(q), z + 0.51, d + 0.195 * math.sin(q)), 0.012, seg=4)
    lathe(FE, x, d, z + 0.50, [(0.0, 0.235), (0.03, 0.235), (0.17, 0.09), (0.19, 0.10), (0.25, 0.08), (0.27, 0.03), (0.34, 0.035), (0.37, 0.01)], seg=8)
    # numeri civici, cartello della cappella, vasi
    for x, n in ((CAMP - 1.36, "5"), (-CAMP - 1.22, "9")):
        box(TO, x - 0.095, x + 0.095, 2.58, 2.71, 0.0, 0.035)
        kit.inscription(n, x - 0.05, x + 0.05, 2.645, 0.085, 0.037, SC, res=2)
    pannello(CAMP + 1.42, 0.30)
    for x, l in ((CAMP - 1.12, 0.36), (CAMP + 1.02, 0.34)):
        box(CC, x - l, x + l, -TERRA + 0.03, 0.24, 0.10, 0.42)
        for k in range(3):
            pianta(x + (k - 1) * l * 0.6, 0.22, 0.26, 0.30, 12, seme=int(20 * abs(x)) + k)
    lathe(ZO, 2.55, 1.02, -TERRA, [(0.0, 0.27), (0.12, 0.27), (0.25, 0.20), (0.32, 0.09), (0.34, 0.02)], seg=12)                       # paracarro di pietra
    lathe(ZO, -2.55, 1.02, -TERRA, [(0.0, 0.27), (0.12, 0.27), (0.25, 0.20), (0.32, 0.09), (0.34, 0.02)], seg=12)


def pannello(x, d):
    """il pannello di ferro accanto alla porta: sopra i disegni e la storia, sotto una fascia con gli archi (niente marchi veri)."""
    w = 0.37
    box(FE, x - w, x + w, 0.72, 2.12, d - 0.05, d + 0.03)
    box(FE, x - w - 0.02, x + w + 0.02, 0.05, 0.70, d - 0.05, d + 0.04)
    for s in (-1, 1):
        box(FE, *sorted((x + s * (w - 0.02), x + s * w)), -TERRA, 0.75, d - 0.05, d + 0.02)
    f, g = d + 0.034, d + 0.044
    box(CR, x - w + 0.04, x + w - 0.04, 0.77, 2.07, d, f)
    box(CR, x - w + 0.02, x + w - 0.02, 0.10, 0.65, d, g)
    disc(UM, x, 2.03, 0.014, f - 0.01, f + 0.002, seg=8)
    kit.inscription("CAPPELLA DI SAN PAOLO", x - 0.20, x + 0.20, 1.925, 0.040, f + 0.003, SC, res=2)
    kit.inscription("SEC. XVIII", x - 0.05, x + 0.05, 1.89, 0.016, f + 0.003, SC, res=2)
    for x0, x1, z0, z1, k in ((x - w + 0.04, x + w - 0.04, 0.77, 2.07, f), (x - w + 0.02, x + w - 0.02, 0.10, 0.65, g)):
        scultura.lontano(CR, [kit.P(p, q + TERRA, k + 0.012) for p, q in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], [[0, 1, 2, 3]])   # semplificati, i fogli perdono un angolo
    riga = lambda pt, l=0.004: nastro(MU, [(x + a, z) for a, z in pt], l, f - 0.004, f + 0.002)
    riga([(-0.31, 1.86), (0.31, 1.86), (0.31, 1.28), (-0.31, 1.28), (-0.31, 1.86)], 0.005)
    # prospetto: terra, pilastri, porta, ovale, balcone
    riga([(-0.28, 1.38), (0.06, 1.38)])
    for a in (-0.27, -0.21, 0.00, 0.05):
        riga([(a, 1.38), (a, 1.66)])
    riga([(-0.29, 1.67), (0.07, 1.67)])
    riga([(-0.29, 1.685), (0.07, 1.685)])
    riga([(-0.28, 1.73), (0.0, 1.73)])
    for k in range(14):
        riga([(-0.275 + 0.02 * k, 1.685), (-0.275 + 0.02 * k, 1.73)], 0.003)
    riga([(-0.13, 1.38), (-0.13, 1.48), (-0.105, 1.495), (-0.08, 1.48), (-0.08, 1.38)])
    riga([(-0.105 + 0.045 * math.cos(t), 1.59 + 0.032 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 15)])
    # interno e pozzo
    riga([(0.13, 1.62), (0.14, 1.75), (0.20, 1.81), (0.26, 1.75), (0.27, 1.62)])
    riga([(0.17, 1.63), (0.17, 1.74), (0.20, 1.765), (0.23, 1.74), (0.23, 1.63), (0.17, 1.63)])
    riga([(0.18, 1.33), (0.18, 1.52), (0.20, 1.545), (0.22, 1.52), (0.22, 1.33), (0.18, 1.33)])
    righe_scritte(x - 0.31, x - 0.015, 1.245, 0.82, 22, f + 0.002)
    righe_scritte(x + 0.015, x + 0.31, 1.245, 0.82, 22, f + 0.002)
    kit.inscription("GALATINA", x - 0.29, x + 0.02, 0.42, 0.06, g + 0.003, AZ, res=2)
    righe_scritte(x - 0.29, x + 0.02, 0.30, 0.22, 3, g + 0.002)
    for k in range(5):                                     # archi antichi disegnati in seppia
        for z in (0.14, 0.36):
            a = x + 0.075 + 0.055 * k
            prism(CC, [(a, z), (a + 0.036, z), (a + 0.036, z + 0.12), (a + 0.018, z + 0.145), (a, z + 0.12)], g - 0.004, g + 0.002)


# ---- pitture (disegnate da noi: niente foto) -----------------------------------------------------------------------------------
def pittura(nome, file, fondo, disegno, larga, alta):
    """dipinge su una tela numpy: forma (poligono morbido), ovale, linea; coordinate 0-1, y verso il basso."""
    k = 3
    W, H = larga * k, alta * k
    yy, xx = np.mgrid[0:H, 0:W]
    xx, yy = (xx + 0.5) / W, (yy + 0.5) / H
    q = np.array([f[0] for f in fondo])
    im = np.stack([np.interp(yy, q, [f[1][c] for f in fondo]) for c in range(3)], axis=2)

    def forma(col, pts, liscio=True):
        if liscio:
            pts = curva(list(pts) + [pts[0]], 6)
        m = np.zeros((H, W), bool)
        for (xa, ya), (xb, yb) in zip(pts, list(pts[1:]) + [pts[0]]):
            if ya != yb:
                m ^= ((ya > yy) != (yb > yy)) & (xx < (xb - xa) * (yy - ya) / (yb - ya) + xa)
        im[m] = col

    def ovale(col, x, y, a, b):
        im[((xx - x) / a) ** 2 + ((yy - y) / b) ** 2 < 1] = col

    def linea(col, pts, w):
        r, m = H / W, np.zeros((H, W), bool)
        c = curva(pts, 6)
        for (xa, ya), (xb, yb) in zip(c, c[1:]):
            dx, dy = xb - xa, (yb - ya) * r
            s = np.clip(((xx - xa) * dx + (yy - ya) * r * dy) / max(1e-9, dx * dx + dy * dy), 0, 1)
            m |= np.hypot(xx - xa - s * dx, (yy - ya) * r - s * dy) < w / 2
        im[m] = col

    disegno(forma, ovale, linea)
    if nome == SP:                                         # vernice ingiallita: ombre ai bordi, luce sul petto del santo, pennellata mossa
        luce = 0.62 + 0.55 * np.exp(-(((xx - 0.52) / 0.38) ** 2 + ((yy - 0.42) / 0.40) ** 2))
        piega = 1 + 0.16 * np.sin(38 * xx + 7 * np.sin(6 * yy)) * np.exp(-((xx - 0.52) / 0.2) ** 2) * (yy > 0.45)
        im = (im * 0.88 + np.array((0.36, 0.25, 0.15)) * 0.12) * (luce * piega)[..., None]
    for _ in range(9 if nome == SP else 3):                # pennellate morbide
        im = (im + np.roll(im, 1, 0) + np.roll(im, -1, 0) + np.roll(im, 1, 1) + np.roll(im, -1, 1)) / 5
    t = im.reshape(alta, k, larga, k, 3).mean((1, 3))
    rng = np.random.default_rng(len(file))
    grana = np.kron(rng.uniform(-0.06, 0.06, (alta // 4, larga // 4)), np.ones((4, 4))) + rng.uniform(-0.03, 0.03, (alta, larga))
    t = np.clip(t * (1 + grana[..., None]), 0, 1)[::-1]
    if nome in bpy.data.images:
        bpy.data.images.remove(bpy.data.images[nome])
    img = bpy.data.images.new(nome, larga, alta)
    img.pixels[:] = np.concatenate([t, np.ones((alta, larga, 1))], axis=2).astype(np.float32).ravel()
    img.filepath_raw = os.path.join(kit.HERE, "textures", file)
    img.file_format = "PNG"
    img.save()
    return img


FOGLIO = (1.03, 0.69)                                      # la carta della leggenda, in metri
LEGGENDA = (                                               # la storia del cartello vero, raccontata con parole nostre
    "Una notte, navigando lungo le nostre coste, l'apostolo Paolo sbarcò vicino a Leuca e venne di nascosto a Galatina, per salutare i primi cristiani.",
    "Lo ospitò un uomo pio, nella casa che da allora tutti chiamano Casa di San Paolo.",
    "Per ringraziarlo, il santo ottenne da Dio un dono per lui e per i suoi discendenti: guarire chi era stato morso da tarante, scorpioni e vipere, "
    "con un segno di croce sulla ferita e un sorso d'acqua del pozzo.",
    "Finita quella famiglia, i malati continuarono a venire: bevevano al pozzo, pregavano San Paolo e tornavano a casa guariti.")


def foglio_leggenda(file, lato=512, k=4):
    """stampa titolo, racconto e fonte su una texture: righe giustificate, lettere dal carattere vero. Niente librerie oltre a Blender."""
    larga, alta = FOGLIO
    via = next((f for f in ("C:/Windows/Fonts/timesbd.ttf", "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf") if os.path.exists(f)), None)
    font = bpy.data.fonts.load(via) if via else None
    n = lato * k
    nero = np.zeros((n, n), bool)

    def riga(testo, corpo, spazio=1.0):
        cu = bpy.data.curves.new("txt", "FONT")
        cu.body, cu.size, cu.space_word, cu.resolution_u = testo, corpo, spazio, 3
        if font:
            cu.font = font
        ob = bpy.data.objects.new("txt", cu)
        bpy.context.scene.collection.objects.link(ob)
        bpy.context.view_layer.update()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        me.calc_loop_triangles()
        v = np.array([c.co[:2] for c in me.vertices])
        t = np.array([q.vertices[:] for q in me.loop_triangles])
        bpy.data.objects.remove(ob)
        bpy.data.curves.remove(cu)
        bpy.data.meshes.remove(me)
        return v - (v[:, 0].min(), 0), t, np.ptp(v[:, 0])

    def stampa(v, t, x, y):
        """x da sinistra, y dall'alto fino al piede delle lettere, in metri."""
        w = np.stack([(v[:, 0] + x) / larga * n, (y - v[:, 1]) / alta * n], axis=1)
        for a, b, c in w[t]:
            x0, y0 = np.floor(np.minimum(np.minimum(a, b), c)).astype(int)
            x1, y1 = np.ceil(np.maximum(np.maximum(a, b), c)).astype(int) + 1
            yy, xx = np.mgrid[y0:y1, x0:x1] + 0.5
            e = [(q[0] - p[0]) * (yy - p[1]) - (q[1] - p[1]) * (xx - p[0]) for p, q in ((a, b), (b, c), (c, a))]
            nero[y0:y1, x0:x1] |= (np.minimum(np.minimum(*e[:2]), e[2]) >= 0) | (np.maximum(np.maximum(*e[:2]), e[2]) <= 0)

    v, t, w = riga("LEGGENDA SULLA VENUTA DI SAN PAOLO", 0.040)
    stampa(v, t, (larga - w) / 2, 0.075)
    corpo, passo, bordo, y = 0.0455, 0.0455, 0.035, 0.135
    giusta = larga - 2 * bordo
    for capoverso in LEGGENDA:
        parole, r = capoverso.split(), []
        while parole:
            r.append(parole.pop(0))
            testo = " ".join(r)
            if parole and riga(testo + " " + parole[0], corpo)[2] <= giusta:
                continue
            v, t, w = riga(testo, corpo)
            if parole and len(r) > 1:                      # riga piena: si allargano gli spazi fino al margine
                v, t, _ = riga(testo, corpo, 1 + (giusta - w) / (riga(testo, corpo, 2.0)[2] - w))
            stampa(v, t, bordo, y)
            y, r = y + passo, []
    print("leggenda: ultima riga a", round(y - passo, 3), "di", alta)
    v, t, w = riga("Nicola Caputo, De tarantulae anatome et morsu", 0.032)
    stampa(v, t, larga - bordo - w, 0.650)
    m = nero.reshape(lato, k, lato, k).mean((1, 3))[..., None]
    rng = np.random.default_rng(1741)
    carta = np.array(kit.COLORS[LG]) * (1 + rng.uniform(-0.012, 0.012, (lato, lato, 1)))
    im = (carta * (1 - m) + np.array((0.12, 0.10, 0.09)) * m)[::-1]
    if LG in bpy.data.images:
        bpy.data.images.remove(bpy.data.images[LG])
    img = bpy.data.images.new(LG, lato, lato)
    img.pixels[:] = np.concatenate([np.clip(im, 0, 1), np.ones((lato, lato, 1))], axis=2).astype(np.float32).ravel()
    img.filepath_raw = os.path.join(kit.HERE, "textures", file)
    img.file_format = "PNG"
    img.save()
    return img


def tela(forma, ovale, linea):
    """dalla foto: San Paolo in piedi, capelli e barba lunghi, tunica verde e manto rosso; colomba e cherubini in alto, a destra l'angelo
    col libro aperto, a sinistra l'uomo in blu e la donna, il mare scuro dietro."""
    ovale((0.58, 0.40, 0.24), 0.52, 0.16, 0.24, 0.15)
    ovale((0.68, 0.48, 0.28), 0.52, 0.20, 0.13, 0.13)
    forma((0.13, 0.17, 0.17), [(-0.1, 0.53), (0.25, 0.51), (0.5, 0.52), (0.5, 0.66), (-0.1, 0.66)])
    linea((0.24, 0.28, 0.27), [(0.0, 0.49), (0.2, 0.47), (0.4, 0.485)], 0.03)
    forma((0.17, 0.12, 0.08), [(0.62, 0.42), (0.85, 0.36), (1.1, 0.38), (1.1, 1.1), (0.62, 1.1)])
    forma((0.12, 0.10, 0.08), [(-0.1, 0.86), (0.4, 0.84), (1.1, 0.86), (1.1, 1.1), (-0.1, 1.1)])
    for x, y, s in ((0.27, 0.19, 1), (0.80, 0.18, -1)):                                 # nuvole coi cherubini
        ovale((0.20, 0.13, 0.10), x, y + 0.03, 0.20, 0.075)
        for a, b in ((0.0, 0.0), (0.09, -0.025), (0.02, 0.045)):
            ovale((0.25, 0.15, 0.10), x + s * a, y + b - 0.010, 0.036, 0.018)
            ovale((0.52, 0.34, 0.23), x + s * a, y + b, 0.026, 0.016)
        linea((0.34, 0.24, 0.17), [(x - 0.09, y + 0.055), (x, y + 0.075), (x + 0.10, y + 0.045)], 0.030)
    linea((0.24, 0.17, 0.13), [(0.44, 0.115), (0.50, 0.128), (0.53, 0.120), (0.60, 0.108)], 0.020)
    for a in (-0.12, -0.05, 0.02, 0.09):
        linea((0.66, 0.49, 0.32), [(0.52 + a * 0.3, 0.145), (0.52 + a * 0.6, 0.18), (0.52 + a, 0.215)], 0.008)
    # il santo
    forma((0.17, 0.26, 0.19), [(0.38, 0.50), (0.38, 0.36), (0.45, 0.31), (0.58, 0.31), (0.68, 0.37), (0.72, 0.50), (0.60, 0.58), (0.44, 0.58)])
    forma((0.50, 0.15, 0.14), [(0.30, 0.52), (0.34, 0.38), (0.43, 0.32), (0.42, 0.44), (0.52, 0.53), (0.72, 0.52), (0.74, 0.60), (0.66, 0.74), (0.62, 0.86), (0.36, 0.90), (0.35, 0.66)])
    forma((0.34, 0.09, 0.10), [(0.60, 0.33), (0.70, 0.37), (0.73, 0.50), (0.66, 0.47)])
    forma((0.56, 0.54, 0.47), [(0.46, 0.46), (0.54, 0.41), (0.68, 0.43), (0.72, 0.46), (0.60, 0.485), (0.50, 0.50)])
    for p in (((0.42, 0.56), (0.39, 0.70), (0.38, 0.87)), ((0.52, 0.56), (0.50, 0.70), (0.47, 0.87)), ((0.64, 0.56), (0.60, 0.70), (0.57, 0.86))):
        linea((0.32, 0.08, 0.09), list(p), 0.020)
    linea((0.66, 0.34, 0.31), [(0.46, 0.58), (0.45, 0.70), (0.42, 0.86)], 0.018)
    linea((0.70, 0.52, 0.38), [(0.60, 0.435), (0.68, 0.44), (0.75, 0.46)], 0.035)
    linea((0.62, 0.45, 0.33), [(0.70, 0.52), (0.74, 0.56)], 0.035)
    forma((0.15, 0.11, 0.08), [(0.45, 0.24), (0.48, 0.21), (0.56, 0.21), (0.60, 0.25), (0.62, 0.32), (0.55, 0.345), (0.45, 0.33), (0.43, 0.29)])
    ovale((0.62, 0.45, 0.33), 0.515, 0.260, 0.047, 0.035)
    forma((0.17, 0.12, 0.09), [(0.475, 0.286), (0.515, 0.276), (0.555, 0.282), (0.57, 0.34), (0.53, 0.40), (0.49, 0.37), (0.465, 0.32)])
    linea((0.34, 0.22, 0.16), [(0.488, 0.253), (0.505, 0.252)], 0.007)
    linea((0.34, 0.22, 0.16), [(0.527, 0.252), (0.544, 0.253)], 0.007)
    linea((0.52, 0.36, 0.26), [(0.517, 0.258), (0.517, 0.274)], 0.008)
    for x, y in ((0.36, 0.905), (0.585, 0.895)):
        ovale((0.68, 0.50, 0.37), x, y, 0.045, 0.018)
    # angelo col libro
    forma((0.60, 0.40, 0.28), [(0.77, 0.66), (0.79, 0.60), (0.88, 0.60), (0.91, 0.66), (0.89, 0.76), (0.79, 0.76)])
    linea((0.60, 0.40, 0.28), [(0.80, 0.74), (0.81, 0.82), (0.79, 0.90)], 0.055)
    linea((0.58, 0.39, 0.27), [(0.88, 0.74), (0.90, 0.82), (0.93, 0.89)], 0.055)
    linea((0.62, 0.42, 0.29), [(0.90, 0.62), (0.96, 0.60), (0.94, 0.54)], 0.038)
    ovale((0.20, 0.12, 0.08), 0.835, 0.565, 0.050, 0.032)
    ovale((0.58, 0.39, 0.27), 0.825, 0.573, 0.032, 0.022)
    linea((0.34, 0.36, 0.36), [(0.72, 0.74), (0.82, 0.73), (0.92, 0.755)], 0.045)
    forma((0.70, 0.62, 0.44), [(0.77, 0.485), (0.86, 0.500), (0.84, 0.565), (0.75, 0.55)], False)
    forma((0.74, 0.66, 0.47), [(0.865, 0.500), (0.955, 0.505), (0.935, 0.575), (0.845, 0.565)], False)
    for k in range(4):
        linea((0.36, 0.28, 0.20), [(0.785 - 0.004 * k, 0.503 + 0.013 * k), (0.84 - 0.004 * k, 0.512 + 0.013 * k)], 0.007)
        linea((0.36, 0.28, 0.20), [(0.880 - 0.004 * k, 0.518 + 0.013 * k), (0.935 - 0.004 * k, 0.522 + 0.013 * k)], 0.007)
    # la donna, l'uomo in blu, la spada a terra
    forma((0.36, 0.26, 0.17), [(0.0, 0.70), (0.03, 0.60), (0.12, 0.57), (0.18, 0.62), (0.16, 0.74), (0.02, 0.78)])
    ovale((0.55, 0.38, 0.26), 0.13, 0.575, 0.040, 0.025)
    linea((0.24, 0.15, 0.10), [(0.09, 0.59), (0.10, 0.555), (0.15, 0.55)], 0.03)
    forma((0.10, 0.20, 0.29), [(0.02, 0.92), (0.03, 0.76), (0.10, 0.70), (0.20, 0.72), (0.28, 0.78), (0.24, 0.84), (0.42, 0.92), (0.44, 0.98), (0.10, 0.99)])
    ovale((0.10, 0.07, 0.06), 0.125, 0.668, 0.050, 0.030)
    ovale((0.62, 0.43, 0.30), 0.142, 0.675, 0.033, 0.024)
    linea((0.64, 0.45, 0.32), [(0.18, 0.775), (0.25, 0.765)], 0.030)
    ovale((0.60, 0.42, 0.30), 0.19, 0.90, 0.030, 0.020)
    linea((0.56, 0.50, 0.40), [(0.46, 0.955), (0.60, 0.965), (0.74, 0.985)], 0.016)


def affresco(forma, ovale, linea):
    """San Paolo benedicente, tunica verde e manto rosso, libro; in basso il colore è caduto."""
    forma((0.80, 0.62, 0.46), [(-0.1, 0.50), (0.3, 0.44), (0.7, 0.47), (1.1, 0.43), (1.1, 0.62), (-0.1, 0.62)])
    forma((0.24, 0.36, 0.20), [(0.32, 0.86), (0.30, 0.48), (0.38, 0.33), (0.55, 0.30), (0.72, 0.36), (0.74, 0.60), (0.70, 0.86)])
    linea((0.22, 0.34, 0.19), [(0.40, 0.36), (0.22, 0.37), (0.20, 0.23)], 0.15)
    ovale((0.80, 0.62, 0.48), 0.20, 0.185, 0.06, 0.032)
    linea((0.80, 0.62, 0.48), [(0.18, 0.18), (0.17, 0.135)], 0.030)
    linea((0.80, 0.62, 0.48), [(0.225, 0.18), (0.235, 0.135)], 0.030)
    forma((0.66, 0.20, 0.14), [(0.60, 0.31), (0.82, 0.36), (0.92, 0.60), (0.88, 0.88), (0.62, 0.86), (0.50, 0.66), (0.34, 0.60), (0.44, 0.50), (0.62, 0.46)])
    for a in ((0.70, 0.40, 0.80, 0.82), (0.58, 0.52, 0.70, 0.84)):
        linea((0.46, 0.12, 0.09), [a[:2], ((a[0] + a[2]) / 2 + 0.03, (a[1] + a[3]) / 2), a[2:]], 0.022)
    ovale((0.93, 0.78, 0.30), 0.55, 0.185, 0.20, 0.085)
    ovale((0.98, 0.87, 0.50), 0.55, 0.185, 0.165, 0.068)
    ovale((0.34, 0.20, 0.11), 0.55, 0.190, 0.125, 0.066)
    ovale((0.82, 0.62, 0.47), 0.55, 0.192, 0.085, 0.050)
    forma((0.38, 0.23, 0.13), [(0.47, 0.215), (0.63, 0.215), (0.61, 0.27), (0.55, 0.305), (0.49, 0.27)])
    linea((0.24, 0.14, 0.09), [(0.51, 0.182), (0.53, 0.180)], 0.016)
    linea((0.24, 0.14, 0.09), [(0.57, 0.180), (0.59, 0.182)], 0.016)
    forma((0.90, 0.80, 0.58), [(0.42, 0.42), (0.68, 0.40), (0.70, 0.50), (0.44, 0.52)], False)
    linea((0.55, 0.42, 0.30), [(0.55, 0.41), (0.57, 0.51)], 0.014)
    rng = np.random.default_rng(29)
    for _ in range(26):                                    # intonaco caduto
        x, y = rng.uniform(0, 1), 1.0 - 0.34 * rng.random() ** 1.6
        r = rng.uniform(0.04, 0.15)
        forma((0.90, 0.80, 0.66) if rng.random() < 0.6 else (0.76, 0.52, 0.40), [(x + r * rng.uniform(0.6, 1.2) * math.cos(t), y + r * 0.35 * rng.uniform(0.6, 1.2) * math.sin(t)) for t in np.linspace(0, 5.5, 7)])


def stendi(ob, nome):
    """la pittura prende tutta l'altezza e la larghezza del suo pezzo, invece di ripetersi."""
    me = ob.data
    k = me.materials.find(nome)
    facce = [p for p in me.polygons if p.material_index == k]
    v = [me.vertices[i].co for p in facce for i in p.vertices]
    a = 1 if nome == LG else 0                             # la leggenda sta sulla parete sinistra: la larghezza corre lungo y
    x0, x1, z0, z1 = min(c[a] for c in v), max(c[a] for c in v), min(c.z for c in v), max(c.z for c in v)
    verso = -1 if nome == PZ else 1                        # l'affresco si guarda dalla corte, dall'altra parte
    uv = me.uv_layers["UVMap"].data
    for p in facce:
        for li in p.loop_indices:
            c = me.vertices[me.loops[li].vertex_index].co
            u = (c[a] - x0) / (x1 - x0)
            uv[li].uv = (0.01 + 0.98 * (u if verso > 0 else 1 - u), 0.01 + 0.98 * (c.z - z0) / (z1 - z0))


def main():
    kit.start()
    kit.set_origin(ASSE_X, FILO)
    sol = scultura.collisioni_inizio()
    diretto = kit.add
    kit.add = lambda mat, v, f: diretto(mat, [(x, y, z + TERRA) for x, y, z in v], f)
    sol(False)
    D, S = scultura.figure(), scultura.santi()
    piano_terra(D, S, sol)
    balcone()
    piano_nobile(D)
    palazzo(sol)
    corte()
    cappella(D, S, sol)
    pozzo(D, sol)
    arredo()
    kit.add = diretto

    ob = kit.build(ID)
    ob["lod1_min"] = 0.45                                  # anche da lontano restano i conci del bugnato e le aste della ringhiera
    ob["lod1_dentro"] = f"{CX0 + ASSE_X - 0.5},{CX1 + ASSE_X + 0.01},{CD0 - FILO - 0.05},{CD1 - FILO + 0.02},1.3"      # da lontano via gli arredi piccoli della cappella
    ob["lod1_via"] = CR                                    # carte e cartelli: da lontano restano solo i due fogli del pannello
    if "bozza" not in sys.argv:
        def dentro(c):
            """cappella, androne, pozzo e corte: ci si entra, quindi non si tocca niente."""
            x, d, z = c.x - ASSE_X, FILO - c.y, c.z - TERRA
            return z < 5.75 and ((CX0 - NIC - 0.05 < x < CX1 + 0.05 and CD0 - 0.05 < d < -0.3) or (-AND - 0.05 < x < AND + 0.05 and KD0 < d < -0.3)
                                 or (AND - 0.05 < x < BX1 + 0.05 and KD0 < d < BD1 + 0.35))
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, tieni=dentro))
    scultura.collisioni_fine(ID + "_collisioni")
    r = lambda n, f, p: ("rumore", n, f, p)
    img = scultura.pietre_texture("galatina_sp_", 1795, {
        M: ("conci", 256, 13, 5, 0.030, 0.93, 0.08), ME: r(128, 0.10, 0.004), CO: r(128, 0.22, 0.010), SO: r(128, 0.16, 0.02), SC: r(64, 0.04, 0.0), OM: r(64, 0.10, 0.0), FI: r(128, 0.10, 0.004), RU: r(128, 0.16, 0.16),
        ZO: r(128, 0.18, 0.05), BU: r(64, 0.05, 0.0), GI: r(64, 0.08, 0.0), FE: r(64, 0.05, 0.0), LE: r(128, 0.12, 0.010), VE: r(64, 0.20, 0.0), LU: r(64, 0.04, 0.0),
        CA: r(256, 0.04, 0.002), TE: r(128, 0.14, 0.006), IN: r(256, 0.030, 0.0), UM: r(128, 0.12, 0.02), CT: r(128, 0.12, 0.004), CT2: r(128, 0.13, 0.004), CT3: r(128, 0.11, 0.004),
        FO2: r(64, 0.22, 0.0), UC: r(256, 0.07, 0.0), MR: r(128, 0.30, 0.03), BI: r(256, 0.018, 0.0), VI: r(256, 0.035, 0.0), GL: r(128, 0.10, 0.006), MU: r(64, 0.18, 0.02), AL: r(128, 0.08, 0.004), SA: r(128, 0.14, 0.03), MV: r(128, 0.40, 0.05),
        MA: r(128, 0.26, 0.04), MB: r(128, 0.18, 0.02), LS: r(64, 0.08, 0.004), LN: r(128, 0.12, 0.008), LN2: r(128, 0.12, 0.008), CR: r(64, 0.04, 0.0), RO: r(64, 0.05, 0.0),
        RO2: r(64, 0.08, 0.0), AZ: r(64, 0.05, 0.0), OT: r(64, 0.12, 0.0),
        CH: ("conci", 256, 6, 4, 0.08, 0.76, 0.12), TU: r(128, 0.09, 0.004), TO: r(64, 0.03, 0.0), OR: r(64, 0.12, 0.0), CC: r(64, 0.12, 0.01), FO: r(64, 0.22, 0.0)})
    img[SP] = pittura(SP, "galatina_sp_tela.png", [(0.0, (0.36, 0.22, 0.13)), (0.22, (0.46, 0.33, 0.22)), (0.45, (0.30, 0.31, 0.29)), (0.65, (0.30, 0.25, 0.17)), (1.0, (0.12, 0.09, 0.07))], tela, 256, 256)
    img[PZ] = pittura(PZ, "galatina_sp_affresco.png", [(0.0, (0.24, 0.42, 0.78)), (0.30, (0.42, 0.56, 0.84)), (0.48, (0.86, 0.66, 0.52)), (0.8, (0.78, 0.50, 0.38)), (1.0, (0.88, 0.76, 0.62))], affresco, 128, 256)
    img[LG] = foglio_leggenda("galatina_sp_leggenda.png")
    for n in (SP, PZ, LG):
        stendi(ob, n)
    scultura.vesti(ob, img)
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


main()
