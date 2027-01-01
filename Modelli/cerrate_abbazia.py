"""
Abbazia di Santa Maria di Cerrate, fra Squinzano e Casalabate: chiesa romanica col portico figurato, pozzo, casa monastica, scuderie, museo e giardino
degli agrumi attorno al cortile. Nel cortile si entra dall'androne e si cammina dappertutto, portico compreso; la chiesa resta chiusa dalla tenda.

  blender -b Modelli/cerrate_abbazia.blend --python Modelli/cerrate_abbazia.py [-- bozza]

x a destra della facciata, d verso chi la guarda (d = 0 il muro della facciata), z = 0 il terreno davanti al portale.
Misure: Tools/sorgenti/cerrate_abbazia (pianta e prospetti del rilievo pubblicato, 17 foto risolte insieme). M(px, py) = punto della pianta del rilievo.
Stimati: lati esterni della masseria, retro del museo e delle scuderie.
"""
import math
import os
import random
import sys
from contextlib import contextmanager

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
from kit import ball, box, disc, lathe, prism, tube  # noqa: E402
from scultura import allarga, anello, arco, chiocciola, corsa, lastra, posa, punte, sagoma, solido, su_faccia, tornito, volto  # noqa: E402

ID = "cerrate_abbazia"
FILO = -1.5
LE, CA, PA, ZO, BI = "cer_pietra", "cer_carparo", "cer_patina", "cer_zoccolo", "cer_bianca"
IN, SC, MU, TE = "cer_intonaco", "cer_scarpa", "cer_museo", "cer_terrazza"
CO, LG, CN, BU, VE, FE, TN = "cer_coppi", "cer_legno", "cer_canne", "cer_buio", "cer_vetro", "cer_ferro", "cer_tenda"
PT, P1, P2, P3, P4, TR, CH, VD, AF, CT = "cer_prato", "cer_prato1", "cer_prato2", "cer_prato3", "cer_prato4", "cer_terra", "cer_chianche", "cer_foglie", "cer_affresco", "cer_cotto"
kit.COLORS.update({
    LE: (0.85, 0.77, 0.65), CA: (0.80, 0.69, 0.52), PA: (0.66, 0.60, 0.49), ZO: (0.79, 0.69, 0.56), BI: (0.865, 0.785, 0.665),
    IN: (0.82, 0.735, 0.63), SC: (0.80, 0.71, 0.595), MU: (0.775, 0.69, 0.56), TE: (0.76, 0.715, 0.63),
    CO: (0.78, 0.69, 0.57), LG: (0.235, 0.165, 0.115), CN: (0.56, 0.42, 0.27), BU: (0.085, 0.07, 0.06), VE: (0.22, 0.26, 0.31), FE: (0.20, 0.17, 0.155), TN: (0.50, 0.37, 0.28),
    PT: (0.40, 0.44, 0.19), TR: (0.70, 0.595, 0.48), P1: (0.46, 0.47, 0.24), P2: (0.52, 0.50, 0.30), P3: (0.58, 0.53, 0.36), P4: (0.64, 0.56, 0.42), CH: (0.775, 0.70, 0.585), VD: (0.17, 0.27, 0.10), AF: (0.74, 0.585, 0.475), CT: (0.55, 0.40, 0.28),
})
kit.TILE.update({LE: 3.2, CA: 3.2, PA: 3.0, ZO: 3.2, BI: 3.0, IN: 5.0, SC: 3.0, MU: 3.6, TE: 5.0, CO: 2.0, LG: 1.5, CN: 1.5, BU: 1.0, VE: 1.0, FE: 1.0,
                 TN: 1.2, PT: 14.0, P1: 14.0, P2: 14.0, P3: 14.0, P4: 14.0, TR: 14.0, CH: 4.0, VD: 1.5, AF: 2.0, CT: 1.0})
kit.FLAT_SHEETS += (VD, PT, P1, P2, P3, P4, TR)

LC = 18.96                                                 # lunghezza della chiesa
XP, XS, XD = -10.65, -6.02, 5.99                           # filo del portico, muro nord, muro sud
NS, ND = -2.74, 2.69                                       # navata alta
ZP, ZD, ZN, ZC = 4.40, 6.12, 9.97, 11.36                  # gronde di portico e fianco sud, gronda e colmo della navata
ZA = 7.76                                                  # dove le falde basse toccano la navata
ZZ = 1.68                                                  # cornice dello zoccolo
XC, ZI = -0.06, 4.28                                       # asse del portale, imposta del suo arco
PAV = 0.27                                                 # pavimento del portico


def M(px, py):
    """punto della pianta del rilievo (10,42 pixel al metro) -> (x, d)."""
    a, b = (px - 239.6) / 10.42, (py - 351.0) / 10.42
    return a * 0.85507 + b * 0.51857 - 10.6, -(a * 0.52132 - b * 0.85336)


QUOTE = [(-14.5, 15.1, 0.10), (-16.0, 12.6, 0.10), (-17.6, 10.2, 0.07), (-20.6, 4.7, 0.05), (-21.2, 3.7, 0.05), (-9.5, 23.4, 0.15), (-12.4, 18.5, 0.15), (-30.5, -8.5, 0.48),
         (-30.5, -17.0, 0.42), (-27.8, -17.8, 0.38), (-17.8, -20.0, 0.52), (-18.6, -2.7, 0.14), (-13.9, -3.6, 0.15), (-19.5, -7.0, 0.30), (-14.7, -8.0, 0.25),
         (6.0, 0.0, 0.10), (0.0, 1.0, 0.06), (-10.7, 0.0, 0.03), (6.0, -19.0, 0.52), (-10.6, -19.0, 0.26), (6.0, -9.5, 0.30), (0.0, -21.5, 0.50), (15.0, -6.5, 0.38),
         (18.0, -1.5, 0.64), (21.0, 3.0, 0.64), (23.5, 9.0, 0.64), (0.0, 12.0, 0.12), (12.0, 12.0, 0.42), (28.0, -20.0, 0.60), (40.0, -18.0, 0.60), (10.0, -28.0, 0.55)]


def G(x, d):
    """quota del cortile, misurata alle soglie e ai piedi dei muri: dietro la chiesa e' mezzo metro piu' alto."""
    s = t = 0.0
    for a, b, z in QUOTE:
        w = 1.0 / (((x - a) ** 2 + (d - b) ** 2) + 4.0) ** 1.6
        s, t = s + w, t + w * z
    return t / s


def quadro(a, b, z0, z1):
    return [(a, z0), (b, z0), (b, z1), (a, z1)]


def tondo(c, zs, r, z0, n=10, alto=1.0):
    return [(c - r, z0), (c + r, z0)] + [(c + r * math.cos(math.pi * k / n), zs + alto * r * math.sin(math.pi * k / n)) for k in range(n + 1)]


@contextmanager
def faccia(p, q):
    """piano di lavoro sul muro p -> q della pianta (da sinistra a destra di chi guarda); x = 0 in p. Rende la lunghezza."""
    prima = kit.frame[:]
    h, _ = su_faccia(p, q)
    kit.frame[0] -= h * kit.frame[2]
    kit.frame[1] -= h * kit.frame[3]
    yield 2 * h
    kit.frame[:] = prima


@contextmanager
def girato(x, d, az):
    prima = volto(x, d, az)
    yield
    kit.frame[:] = prima


# ---- chiesa --------------------------------------------------------------------------------------------------------------
def archetti(a, b, n, zi, mat=LE, d=0.0, largo=0.10, fuori=0.075):
    """fila di archetti ciechi a doppio bastone, con le mensoline dove si toccano."""
    p = (b - a) / n
    r = p / 2
    for k in range(n):
        c = a + (k + 0.5) * p
        arco(mat, c, zi, r, r, largo, d - 0.05, d + fuori, 9)
        arco(mat, c, zi, r + 0.02, r + 0.02, 0.045, d - 0.05, d + fuori + 0.035, 9)
    for k in range(1, n):
        c = a + k * p
        box(mat, c - 0.11, c + 0.11, zi - 0.07, zi + 0.01, d - 0.05, d + fuori + 0.03)
        box(mat, c - 0.07, c + 0.07, zi - 0.14, zi - 0.07, d - 0.05, d + fuori - 0.02)


def listello(x, z0, z1, mat=LE, d=0.0, l=0.07, f=0.075):
    box(mat, x - l / 2, x + l / 2, z0, z1, d - 0.05, d + f)


def zoccolo(a, b, z=ZZ, mat=LE, d=0.0):
    corsa(mat, [(a, d), (b, d)], [(0.0, z - 0.16), (0.05, z - 0.14), (0.05, z - 0.08), (0.09, z - 0.05), (0.07, z), (0.0, z + 0.05)], d - 0.2)


def monofora(c, z0, z1, l, strombo, fondo=-0.32, mat=LE, mostra=True):
    """finestrella ad arco strombata: rende il contorno del foro da passare a solido()."""
    f = tondo(c, z1 - l / 2 - strombo, l / 2 + strombo, z0 - strombo * 0.4)
    g = tondo(c, z1 - l / 2 - strombo, l / 2, z0)
    anello(mat, g, allarga(f, 0.005), [(0.0, fondo - 0.1), (0.0, fondo), (1.0, 0.0), (1.0, -0.06), (0.1, fondo - 0.1)])
    prism(BU, allarga(g, 0.01), fondo - 0.1, fondo - 0.04)
    if mostra:
        anello(mat, allarga(f, 0.02), allarga(f, 0.12), [(0.0, -0.05), (0.0, 0.02), (0.8, 0.025), (1.0, 0.0), (1.0, -0.05)])
    return f


def rosone():
    c, z = 0.04, 9.04
    lobi = [(c + (0.43 + 0.035 * abs(math.cos(9 * t))) * math.cos(t), z + (0.43 + 0.035 * abs(math.cos(9 * t))) * math.sin(t)) for t in (2 * math.pi * k / 72 for k in range(72))]
    giro = [(c + 0.50 * math.cos(2 * math.pi * k / 72), z + 0.50 * math.sin(2 * math.pi * k / 72)) for k in range(72)]
    anello(LE, lobi, giro, [(0.0, -0.30), (0.0, 0.02), (1.0, 0.03), (1.0, -0.30)])
    tornito(LE, c, z, [(0.49, -0.1), (0.49, 0.03), (0.53, 0.07), (0.66, 0.06), (0.70, 0.11), (0.76, 0.11), (0.78, 0.0), (0.78, -0.1)], 36)
    disc(VE, c, z, 0.50, -0.34, -0.28, 24)
    for k in range(30):                                    # giro di foglie
        t = 2 * math.pi * (k + 0.5) / 30
        foglia(LE, c + 0.53 * math.cos(t), z + 0.53 * math.sin(t), t, 0.13, 0.050, 0.065, 0.035)
    return allarga(giro, 0.005)


def foglia(mat, x, z, t, lung, mezza, d, alta):
    """foglia carnosa appoggiata al muro, con la punta verso l'angolo t."""
    c, s = math.cos(t), math.sin(t)
    q = [(0.0, -0.8), (0.72, -1.0), (1.0, -0.45), (1.0, 0.45), (0.72, 1.0), (0.0, 0.8)]
    v = [kit.P(x + c * lung * a - s * mezza * b, z + s * lung * a + c * mezza * b, d) for a, b in q]
    v += [kit.P(x + c * lung * a, z + s * lung * a, d + alta) for a in (0.05, 0.75)]
    f = [[0, 1, 7, 6], [1, 2, 7], [2, 3, 7], [3, 4, 7], [4, 5, 6, 7], [5, 0, 6]]
    kit.add(mat, v, f)


def falda(x):
    """quota del tetto basso a sinistra (navatella e portico) e a destra."""
    return ZA - (NS - x) * (ZA - ZP) / (NS - XP) if x < 0 else ZA - (x - ND) * (ZA - ZD) / (XD - ND)


def prospetto(dietro=False):
    """contorno della facciata senza portico: a sinistra si ferma al muro nord."""
    q = [(XS, -0.5), (XD, -0.5), (XD, ZD), (ND, ZA), (ND, ZN), (0.0, ZC), (NS, ZN), (NS, ZA), (XS, falda(XS))]
    return [(-x, z) for x, z in q[::-1]] if dietro else q


def coronamento(dietro=False):
    """cornicetta che orla timpano e spioventi."""
    s = -1 if dietro else 1
    gira = (lambda l: [(-x, z) for x, z in l[::-1]]) if dietro else (lambda l: l)
    pr = [(-0.03, -0.1), (-0.03, 0.04), (0.06, 0.10), (0.13, 0.15), (0.13, 0.17), (0.0, 0.17)]
    sagoma(LE, gira([(NS - 0.14, ZN - 0.07), (0.0, ZC), (ND + 0.14, ZN - 0.07)]), pr, 0.0, -0.45)
    sagoma(PA, gira([(XP - 0.10, ZP - 0.05), (NS, ZA)]), pr, 0.0, -0.45)
    sagoma(LE, gira([(ND, ZA), (XD + 0.12, ZD - 0.05)]), pr, 0.0, -0.45)
    return s


def facciata():
    ros = rosone()
    fin = [monofora(c, 3.32, 4.44, 0.22, 0.13) for c in (-4.10, 4.13)]
    passa = tondo(XC, ZI, 0.90, 0.17, 14)
    solido(LE, prospetto(), [(ros, None), (passa, None)] + [(f, None) for f in fin], -0.45, 0.0)
    coronamento()
    for a, b in ((XS + 0.12, -2.35), (2.20, XD)):          # zoccolo: la fascia bassa e' consumata
        box(ZO, a, b, -0.5, ZZ - 0.14, -0.1, 0.035)
        zoccolo(a, b)
    for a, b in ((-5.93, -2.90), (2.34, 5.60)):
        archetti(a, b, 3, 4.76)
        listello(a + 0.05, ZZ + 0.03, 4.76)
        listello(b - 0.05, ZZ + 0.03, 4.76)
    archetti(-2.36, 1.98, 4, 6.84)
    for x in (-2.31, 1.93):
        listello(x, 5.75, 6.84)
    box(LE, XD - 0.34, XD + 0.03, ZZ, 5.3, -0.3, 0.03)


def portale():
    """avancorpo con l'arco a figure, la ghiera di foglie e quella a tralcio, le colonnine col capitello e le bestie."""
    c, L = XC, 0.60
    for s in (-1, 1):
        X = lambda a, b: tuple(sorted((c + s * a, c + s * b)))
        box(ZO, *X(1.33, 2.25), -0.5, 1.64, -0.3, 0.82)
        y0, y1 = X(1.33, 2.22)
        corsa(LE, [(y0, 0.0), (y0, 0.80), (y1, 0.80), (y1, 0.0)], [(0.0, 1.60), (0.05, 1.63), (0.05, 1.70), (0.01, 1.76), (0.0, 1.84)], -0.35)
        box(LE, y0, y1, 1.60, 1.84, 0.0, 0.78)
        box(LE, *X(1.30, 2.16), 1.6, 4.34, -0.3, 0.44)
        box(LE, *X(1.86, 2.16), 1.8, 5.6, -0.3, L)
        # fascia a zig-zag che fa da imposta
        z0, z1 = 4.10, 4.34
        y0, y1 = X(1.20, 2.20)
        corsa(LE, [(y0, 0.10), (y0, L + 0.10), (y1, L + 0.10), (y1, 0.0)], [(0.0, z0), (0.02, z0 + 0.04), (0.02, z1), (0.05, z1 + 0.05), (0.0, z1 + 0.06)], -0.4)
        punte(LE, y0 + 0.02, y1 - 0.02, (z0 + z1) / 2 + 0.02, L + 0.12, 7, 0.065, 0.055)
        with girato(c + s * 1.20, L / 2 + 0.05, -s * math.pi / 2):
            punte(LE, -0.28, 0.30, (z0 + z1) / 2 + 0.02, 0.02, 4, 0.065, 0.05)
        # colonnina, capitello di foglie, bestia
        x, d = c + s * 1.60, 0.62
        box(LE, x - 0.19, x + 0.19, 1.84, 1.90, d - 0.19, d + 0.17)
        lathe(LE, x, d, 1.90, [(0.0, 0.17), (0.05, 0.18), (0.09, 0.14), (0.13, 0.16), (0.17, 0.125), (1.32, 0.120), (1.34, 0.15), (1.38, 0.15), (1.40, 0.12), (1.43, 0.145), (1.47, 0.14), (1.49, 0.12)], seg=12)
        posa(LE, scultura.leggera("capitello_foglie", 900), x, 3.36, d, 0.37, kz=0.42)
        box(LE, x - 0.25, x + 0.25, 3.83, 3.90, d - 0.3, d + 0.24)
        posa(LE, bestia(), x, 3.89, d + 0.02, 1.0, s)
    # il muro sopra l'imposta, che sale ad arco, e la sua cornice
    R = 1.62
    est = [(c - 2.16, 5.62)] + [(c + 1.76 * math.cos(t), ZI + 1.76 * math.sin(t)) for t in (math.radians(q) for q in range(130, 49, -8))] + [(c + 2.16, 5.62)]
    dentro = [(c + R * math.cos(math.pi * k / 20), ZI + R * math.sin(math.pi * k / 20)) for k in range(21)]
    solido(LE, [(c - 2.16, ZI)] + dentro[::-1] + [(c + 2.16, ZI)] + est[::-1], [], -0.3, L)
    linea = [(c - 2.32, 5.74)] + [(c + 1.88 * math.cos(t), ZI + 1.88 * math.sin(t)) for t in (math.radians(q) for q in range(129, 50, -6))] + [(c + 2.32, 5.74)]
    sagoma(LE, linea, [(-0.14, L - 0.02), (-0.13, L + 0.03), (-0.06, L + 0.06), (-0.04, L + 0.11), (0.0, L + 0.11)], 0.0, -0.2)
    for k in range(43):                                    # dentelli dell'archivolto
        t = math.radians(4 + 172 * (k + 0.5) / 43)
        x, z = c + 1.68 * math.cos(t), ZI + 1.68 * math.sin(t)
        box(LE, x - 0.028, x + 0.028, z - 0.028, z + 0.028, L - 0.02, L + 0.035)
    # strombo: gola delle figure, ghiera di foglie, ghiera a tralcio
    zb = 0.66
    con = lambda r: [(c - r, zb), (c - r, ZI)] + [(c + r * math.cos(math.pi - math.pi * k / 20), ZI + r * math.sin(math.pi * k / 20)) for k in range(1, 20)] + [(c + r, ZI), (c + r, zb)]
    gola = [(c + 1.28 * math.cos(math.pi * k / 20), ZI + 1.28 * math.sin(math.pi * k / 20)) for k in range(21)]
    gola2 = [(c + 1.66 * math.cos(math.pi * k / 20), ZI + 1.66 * math.sin(math.pi * k / 20)) for k in range(21)]
    nastro3(gola, gola2, [(0.0, 0.24), (0.10, 0.30), (0.25, 0.24), (0.6, 0.27), (0.9, 0.42), (1.0, L)])
    nastro3(con(1.03)[::-1], con(1.34)[::-1], [(0.0, -0.1), (0.0, 0.13), (0.85, 0.15), (0.88, 0.24), (1.0, 0.24)])
    nastro3(con(0.84)[::-1], con(1.04)[::-1], [(0.0, -0.45), (0.0, 0.05), (0.06, 0.08), (0.10, 0.03), (0.92, 0.03), (0.95, 0.10), (1.0, 0.10)])
    for s in (-1, 1):                                      # piedi consumati degli stipiti
        box(ZO, *sorted((c + s * 0.885, c + s * 1.34)), -0.3, zb + 0.02, -0.4, 0.16)
        for k in range(29):
            foglia(LE, c + s * 1.055, zb + 0.07 + k * 0.1235, 0.0 if s > 0 else math.pi, 0.215, 0.056, 0.135, 0.055)
        for k in range(20):
            tralcio(c + s * 0.935, zb + 0.10 + k * 0.178)
    for k in range(34):
        t = math.pi * (k + 0.5) / 34
        foglia(LE, c + 1.055 * math.cos(t), ZI + 1.055 * math.sin(t), t, 0.215, 0.054, 0.135, 0.055)
    for k in range(16):
        t = math.pi * (k + 0.5) / 16
        tralcio(c + 0.935 * math.cos(t), ZI + 0.935 * math.sin(t))
    # sei figure sdraiate lungo l'arco, la testa verso la cima
    chi = ("santa", "ritto_orante", "ritto_mano_alzata", "ritto_palma", "santo", "ritto_giuseppe")
    for k, (g, nome) in enumerate(zip((164, 134, 105, 75, 46, 16), chi)):
        t = math.radians(g)
        giro = t - math.pi if g > 90 else t
        x, z, h = c + 1.45 * math.cos(t), ZI + 1.45 * math.sin(t), 0.36
        posa(LE, scultura.leggera(nome, 900), x + h * math.sin(giro), z - h * math.cos(giro), 0.36, 0.42, 1 if g > 90 else -1, giro=giro)
    # lunetta con quel che resta dell'affresco, architrave, tenda
    box(LE, c - 0.90, c + 0.90, 3.48, ZI - 0.02, -0.42, -0.02)
    box(BI, c - 0.87, c + 0.87, 3.52, ZI - 0.04, -0.1, -0.012)
    prism(BI, tondo(c, ZI, 0.90, ZI - 0.04, 16), -0.42, -0.22)
    prism(AF, [(c - 0.80, ZI + 0.18), (c - 0.45, ZI + 0.06), (c - 0.2, ZI + 0.20), (c + 0.25, ZI + 0.16), (c + 0.55, ZI + 0.05), (c + 0.80, ZI + 0.18)] + [(c + 0.86 * math.cos(t), ZI + 0.86 * math.sin(t)) for t in (math.radians(q) for q in range(14, 170, 12))], -0.3, -0.212)
    for x, z, r, m, e in ((c, 0.62, 0.20, TN, 0), (c, 0.62, 0.175, ZO, 1), (c, 0.60, 0.085, AF, 2), (c - 0.50, 0.42, 0.12, ZO, 0), (c - 0.50, 0.41, 0.06, AF, 1), (c + 0.50, 0.42, 0.12, ZO, 0), (c + 0.50, 0.41, 0.06, AF, 1)):
        disc(m, x, ZI + z, r, -0.3, -0.209 + 0.003 * e, 16)
    for x, l, h in ((c, 0.20, 0.50), (c - 0.50, 0.11, 0.33), (c + 0.50, 0.11, 0.33)):
        prism(CT, [(x - l, ZI + 0.14), (x + l, ZI + 0.14), (x + 0.8 * l, ZI + h * 0.75), (x + 0.3 * l, ZI + h), (x - 0.3 * l, ZI + h), (x - 0.8 * l, ZI + h * 0.75)], -0.3, -0.2085)
    for s in (-1, 1):
        box(LG, *sorted((c + s * 0.80, c + s * 0.89)), 0.16, 3.48, -0.45, -0.28)
    n = 26                                                 # la tenda in due teli, con le pieghe
    for s in (-1, 1):
        v = []
        for k in range(n + 1):
            x = c + s * (0.012 + 0.79 * k / n)
            y = -0.40 + 0.035 * math.sin(k * 1.9) + 0.015 * math.sin(k * 0.7 + s)
            v += [kit.P(x, 0.20, y + 0.01 * math.sin(k)), kit.P(x, 3.48, y)]
        kit.add(TN, v, [[2 * k, 2 * k + 2, 2 * k + 3, 2 * k + 1][::s] for k in range(n)])
    box(BU, c - 0.9, c + 0.9, 0.1, 3.5, -0.60, -0.52)
    prism(LG, [(c - 0.42, 0.17), (c + 0.42, 0.17), (c + 0.42, 0.14), (c - 0.42, 0.14)], -0.3, 0.1)
    v = [kit.P(x, z, d) for x in (c - 0.42, c + 0.42) for z, d in ((0.05, 1.45), (0.20, 0.0), (0.12, 0.0), (0.0, 1.45))]
    kit.add(CH, v, [[0, 1, 5, 4], [0, 3, 2, 1], [4, 5, 6, 7], [0, 4, 7, 3]])


def nastro3(dentro, fuori, prof):
    """come anello() ma aperto: una gola che corre fra due linee con gli stessi punti."""
    v, n, m = [], len(dentro), len(prof)
    for (a, b), (e, g) in zip(dentro, fuori):
        v += [kit.P(a + (e - a) * t, b + (g - b) * t, d) for t, d in prof]
    kit.add(LE, v, [[i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j] for i in range(n - 1) for j in range(m - 1)])


def tralcio(x, z):
    """girello del tralcio abitato: un anello col suo frutto."""
    tornito(LE, x, z, [(0.080, 0.02), (0.080, 0.055), (0.058, 0.060), (0.058, 0.02)], 10)
    posa(LE, scultura.leggera("fiore", 30), x, z, 0.02, 0.26)


def bestia():
    """la bestia accovacciata che regge l'imposta: corpo, testa bassa, zampe (foto da vicino)."""
    p = [("u", (0.02, 0.13, -0.05), (0.17, 0.125, 0.26)), ("u", (0.0, 0.11, 0.24), (0.115, 0.105, 0.15)), ("c", (0.0, 0.09, 0.33), (0.0, 0.0, 0.43), 0.070, 0.045),
         ("u", (-0.10, 0.17, 0.20), (0.045, 0.05, 0.03)), ("u", (0.10, 0.17, 0.20), (0.045, 0.05, 0.03))]
    p += [("c", (s * 0.11, 0.07, a), (s * 0.13, 0.02, b), 0.05, 0.04) for s in (-1, 1) for a, b in ((0.08, 0.20), (-0.18, -0.06))]
    return scultura.scolpisci("cer_bestia", p, 0.016, 500, 2)


def fianchi():
    """i due muri lunghi: archetti e listelli a tre campate; a sud la porta murata con la lunetta, a nord (sotto il portico) la porta vera."""
    for s in (1, -1):                                      # 1 = sud
        with girato(XD if s > 0 else XS, 0.0, s * math.pi / 2):
            Y = lambda d: -s * d                           # da quanto si e' dentro (d negativo) a x del muro
            a, b = sorted((0.0, Y(-LC)))
            zt = (ZD - 0.10) if s > 0 else 6.38
            campi = ((-0.34, -6.55, 7), (-6.95, -12.50, 6), (-12.86, -18.62, 6))
            zi = 5.08 if s > 0 else 4.90
            fori = []
            if s > 0:
                p0, p1 = Y(-9.12), Y(-9.93)
                lun = tondo(Y(-9.52), 3.22, 0.56, 2.80)
                fori = [(quadro(p0, p1, 0.28, 2.27), -0.22), (lun, -0.13), (quadro(Y(-5.25), Y(-5.72), 3.62, 4.46), -0.24),
                        ([(Y(-15.1) + 0.16 * math.cos(t), 3.9 + 0.19 * math.sin(t)) for t in (2 * math.pi * k / 10 for k in range(10))], -0.3)]
            else:
                p0, p1 = Y(-12.59), Y(-11.61)
                lun = tondo(Y(-12.05), 3.10, 0.70, 2.75)
                fori = [(quadro(p0, p1, PAV, 2.20), -0.30), (lun, -0.10), (quadro(Y(-4.80), Y(-3.86), PAV, 2.25), -0.10)]
                fori += [(monofora(Y(q), 2.95, 4.20, 0.20, 0.12), None) for q in (-9.0, -15.6)]
            solido(CA, quadro(a + 0.03, b - 0.03, -0.5, zt), fori, -0.45, 0.0)
            if s > 0:
                box(BI, p0, p1, 0.2, 2.3, -0.40, -0.20)
                box(BI, lun[0][0] - 0.02, lun[1][0] + 0.02, 2.78, 3.85, -0.40, -0.11)
                box(LE, p0 - 0.20, p1 + 0.22, 2.27, 2.78, -0.3, 0.012)
                arco(CA, Y(-9.52), 3.22, 0.80, 0.80, 0.23, -0.2, 0.012, 12)
            else:
                box(LG, p0, p1, PAV, 2.2, -0.34, -0.27)
                box(LG, (p0 + p1) / 2 - 0.02, (p0 + p1) / 2 + 0.02, PAV, 2.2, -0.3, -0.25)
                arco(LE, Y(-12.05), 3.10, 0.84, 0.84, 0.13, -0.2, 0.06, 12)
            d0 = p0 - 0.22
            d1 = p1 + 0.24
            for u, w, n in campi:
                x0, x1 = sorted((Y(u), Y(w)))
                archetti(x0, x1, n, zi)
                for x in (x0 + 0.035, x1 - 0.035):
                    listello(x, ZZ, zi)
                    listello(x + (0.09 if x < (x0 + x1) / 2 else -0.09), ZZ, zi, l=0.05, f=0.045)
            for u, w in ((0.0, -0.34), (-6.55, -6.95), (-12.50, -12.86), (-18.62, -LC)):
                box(LE, *sorted((Y(u), Y(w))), ZZ - 0.05, zt, -0.1, 0.022)
            for u, w in ((a, d0), (d1, b)):
                box(ZO, u, w, -0.5, ZZ - 0.14, -0.1, 0.03)
                zoccolo(u, w)
            for x in (d0 - 0.05, d1 + 0.05):               # la cornice scende ai lati della porta
                box(LE, x - 0.05, x + 0.05, 0.2, ZZ - 0.05, -0.1, 0.075)
            box(LE, a, b, zi + 0.55, zt, -0.1, 0.006) if s < 0 else None
    # navata alta: tre monofore per lato
    for s, x in ((1, ND), (-1, NS)):
        with girato(x, 0.0, s * math.pi / 2):
            Y = lambda d: -s * d
            a, b = sorted((0.0, Y(-LC)))
            f = [(monofora(Y(q), 8.25, 9.58, 0.24, 0.15, mostra=True), None) for q in (-5.19, -9.56, -13.85)]
            solido(LE, quadro(a + 0.03, b - 0.03, 6.8, ZN - 0.06), f, -0.45, 0.0)


def tetti():
    """falde di coppi: fila dopo fila, con l'orlo ondulato che sporge dalla gronda."""
    dd = (-0.10, -LC + 0.10)

    def una(x0, z0, x1, z1, d0, d1, passo=0.21):           # da gronda a colmo
        n = round((d0 - d1) / passo)
        p = (d0 - d1) / n
        prof = ((0.0, 0.0), (0.16, 0.055), (0.34, 0.055), (0.5, 0.0), (0.66, -0.035), (0.84, -0.035))
        v = []
        for k in range(n):
            for t, h in prof:
                d = d0 - (k + t) * p
                v += [kit.P(x0, z0 + h, d), kit.P(x1, z1 + h, d), kit.P(x0, z0 + h - 0.035, d)]
        m = len(v) // 3
        kit.add(CO, v, [[3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3][::(1 if x0 < x1 else -1)] for i in range(m - 1)] + [[3 * i + 2, 3 * i, 3 * i + 3, 3 * i + 5][::(1 if x0 < x1 else -1)] for i in range(m - 1)])

    def falde(*a):
        una(*a)                                            # da lontano basta una falda piana
        x0, z0, x1, z1, d0, d1 = a
        o = [(x0, z0, d0), (x1, z1, d0), (x1, z1, d1), (x0, z0, d1)]
        v = [kit.P(x, z + 0.02, d) for x, z, d in o]
        scultura._LONTANO.append((CO, v, [[0, 1, 2, 3][::1 if x0 < x1 else -1]]))

    falde(NS - 0.20, ZN - 0.02, 0.0, ZC + 0.02, *dd)
    falde(ND + 0.20, ZN - 0.02, 0.0, ZC + 0.02, *dd)
    falde(XP + 0.10, falda(XP + 0.10) + 0.02, NS, ZA + 0.02, *dd)
    falde(XD + 0.20, ZD + 0.02, ND, ZA + 0.02, *dd)
    tube(CO, (0.0, ZC + 0.02, dd[0]), (0.0, ZC + 0.02, dd[1]), 0.09, seg=6)
    for s, x, z in ((1, ND, ZN), (-1, NS, ZN), (1, XD, ZD), (-1, XP, ZP)):      # cornici sotto le gronde
        with girato(x, 0.0, s * math.pi / 2):
            a, b = sorted((0.0, s * LC))
            corsa(LE if z > 5 else PA, [(a, 0.0), (b, 0.0)], [(0.0, z - 0.24), (0.04, z - 0.20), (0.14, z - 0.08), (0.15, z + (0.05 if x == XP else -0.02)), (-0.12, z + (0.09 if x == XP else 0.0))], -0.4)


def arco_curvo(c, R, s0, zi, r, largo, sporge, n=8):
    """archetto su un'abside di centro c e raggio R: s0 = metri lungo il giro dall'asse."""
    v, m = [], n + 1
    for k in range(m):
        t = math.pi * k / n
        for q, o in ((r, 0.0), (r, sporge), (r - largo, sporge), (r - largo, 0.0)):
            a = (s0 + q * math.cos(t)) / R
            v.append(kit.P(c + (R + o) * math.sin(a), zi + q * math.sin(t), (R + o) * math.cos(a)))
    kit.add(LE, v, [[4 * i + j, 4 * i + j + 1, 4 * i + 5 + j, 4 * i + 4 + j] for i in range(n) for j in range(3)])


def retro():
    with girato(0.0, -LC, math.pi):
        oc = [(0.04 + 0.37 * math.cos(2 * math.pi * k / 20), 9.22 + 0.37 * math.sin(2 * math.pi * k / 20)) for k in range(20)]
        solido(CA, prospetto(True), [(oc, None)], -0.45, 0.0)
        tornito(LE, 0.04, 9.22, [(0.36, -0.3), (0.36, 0.02), (0.40, 0.06), (0.52, 0.06), (0.56, 0.0), (0.56, -0.1)], 24)
        disc(VE, 0.04, 9.22, 0.38, -0.34, -0.28, 16)
        coronamento(True)
        ZB = 1.42
        box(LE, -XD - 0.03, -XD + 0.36, ZB, ZD - 0.1, -0.2, 0.03)
        box(LE, -XS - 0.36, -XS, ZB, 6.2, -0.2, 0.03)
        box(ZO, -XD, -XS, -0.5, ZB - 0.14, -0.1, 0.03)
        for c, r, zt, zk, zi, n, f0, f1 in ((-3.90, 1.07, 5.72, 5.95, 5.12, 3, 3.12, 4.23), (3.89, 1.05, 5.72, 5.95, 5.12, 3, 3.12, 4.23), (0.0, 1.94, 6.56, 6.92, 6.00, 6, 3.12, 4.45)):
            m = 0.40 if r > 1.5 else 0.33                  # mezza faccia piana con la finestra
            a0 = math.asin(m / r)
            d0 = r * math.cos(a0)
            giro = [(c + r * math.sin(t), r * math.cos(t)) for t in [-math.pi / 2 + (math.pi / 2 - a0) * k / 7 for k in range(8)]]
            giro += [(2 * c - x, d) for x, d in giro[::-1]]
            lastra(CA, giro[:8] + [(c - m, d0 - 0.45), (c + m, d0 - 0.45)] + giro[8:], -0.5, zt)
            with girato(c, d0, 0.0):
                f = monofora(0.0, f0, f1, 0.24, 0.10, -0.30)
                solido(CA, quadro(-m, m, -0.5, zt), [(f, None)], -0.5, 0.0)
            corsa(LE, giro, [(0.0, ZB - 0.16), (0.05, ZB - 0.14), (0.09, ZB - 0.05), (0.07, ZB), (0.0, ZB + 0.05)], -0.2)
            corsa(ZO, giro, [(0.0, -0.5), (0.04, -0.5), (0.04, ZB - 0.2), (0.0, ZB - 0.14)], -0.2)
            corsa(LE, giro, [(0.0, zt - 0.14), (0.05, zt - 0.12), (0.14, zt), (0.16, zt + 0.05), (0.0, zt + 0.07)], -0.3)
            k0 = kit.P(c, zk, 0.0)                         # calotta conica di lastre
            v = [kit.P(c + (x - c) * 1.13, zt + 0.06, d * 1.13) for x, d in giro]
            kit.add(PA, [k0] + v, [[0, i, i + 1] for i in range(1, len(v))])
            p = math.pi * r / n
            for k in range(n):
                s0 = -math.pi * r / 2 + (k + 0.5) * p
                arco_curvo(c, r, s0, zi, p / 2, 0.10, 0.075)
                arco_curvo(c, r, s0, zi, p / 2 + 0.02, 0.045, 0.11)
                if k:
                    t = (s0 - p / 2) / r
                    with girato(c + r * math.sin(t), r * math.cos(t), t):
                        box(LE, -0.10, 0.10, zi - 0.07, zi + 0.01, -0.06, 0.10)
                        box(LE, -0.065, 0.065, zi - 0.14, zi - 0.07, -0.06, 0.055)
        for a, b in ((-2.83, -1.94), (1.94, 2.84), (-5.63, -4.97), (4.94, 5.66)):
            archetti(a, b, 1, 5.05)
            zoccolo(a, b, ZB)
            listello(a + 0.03, ZB, 5.05, l=0.05)
            listello(b - 0.03, ZB, 5.05, l=0.05)


# ---- portico -------------------------------------------------------------------------------------------------------------
COLONNE = [-2.24, -3.39, -4.51, -5.65, -6.76, -7.86, -8.99, -10.09, -11.17, -12.33, -13.45, -14.53, -15.65, -16.76]
SB, SA = 0.92, 1.13                                        # lastra del parapetto: sotto, sopra
IMP = 3.53                                                 # imposta degli archi


def colonna(x, k, d=-0.36):
    """colonna del portico: plinto, base attica, fusto (qualcuno a otto facce), capitello figurato e pulvino."""
    otto = k % 5 == 2
    r = 0.098 + 0.007 * (k % 3)
    box(LE, x - 0.17, x + 0.17, SA - 0.01, SA + 0.08, d - 0.17, d + 0.17)
    lathe(LE, x, d, SA + 0.08, [(0.0, 0.155), (0.03, 0.165), (0.07, 0.13), (0.10, 0.145), (0.13, r + 0.01), (0.15, r)], seg=10)
    lathe(BI if k % 3 else ZO, x, d, SA + 0.20, [(0.0, r), (1.62, r * 0.94)], seg=8 if otto else 10)
    lathe(LE, x, d, 2.90, [(0.0, r + 0.005), (0.02, r + 0.03), (0.04, r + 0.005)], seg=10)
    nome = ("capitello_figure", "capitello_foglie", "capitello_aquila", "capitello_foglie")[k % 4]
    with girato(x, d, (k * 1.3) % 0.5 if k % 4 == 1 else 0.0):
        posa(LE, scultura.leggera(nome, 560), 0.0, 2.93, 0.0, 0.335, kz=0.43 / (1.05 if "figure" in nome else 1.15))
    for z0, z1, e in ((3.34, 3.40, 0.02), (3.40, 3.47, 0.05), (3.47, IMP, 0.07)):
        box(LE, x - 0.17 - e, x + 0.17 + e, z0, z1, d - 0.27 - e, d + 0.27 + e)


def arcata(centri, a, b, zt, spalla):
    """muro del portico sopra le colonne: centri = assi delle colonne, a..b = dove finiscono le spalle; rende niente."""
    lim = [a] + centri + [b]
    archi = []
    for u, w in zip(lim, lim[1:]):
        c, r = (u + w) / 2, (w - u) / 2 - (0.075 if (u, w) != (a, b) else 0.0)
        archi.append((c, r))
    x0, x1 = a - spalla[0], b + spalla[1]
    pts = [(x0, IMP)]
    for c, r in archi:
        pts += [(c - r * math.cos(math.pi * k / 10), IMP + r * math.sin(math.pi * k / 10)) for k in range(11)]
    alto = zt if callable(zt) else (lambda x: zt)
    solido(LE, pts + [(x1, IMP), (x1, alto(x1)), (x0, alto(x0))], [], -0.62, -0.06)
    for c, r in archi:
        arco(BI, c, IMP, r + 0.20, r + 0.20, 0.20, -0.5, 0.0, 10)
        arco(LE, c, IMP, r + 0.24, r + 0.24, 0.05, -0.2, 0.025, 10)
        arco(LE, c, IMP, r + 0.03, r + 0.03, 0.07, -0.45, -0.12, 10)


def sopra(mat, x0, x1, zt, da, d1):
    """pezzo di muro dalla quota `da` fino alla falda."""
    alto = zt if callable(zt) else (lambda x: zt)
    solido(mat, [(x0, da), (x1, da), (x1, alto(x1)), (x0, alto(x0))], [], -0.66, d1)


def portico():
    # lati corti: davanti e dietro, tre archi su due colonne
    for s, d in ((1, 0.0), (-1, -LC)):
        with girato(0.0, d, 0.0 if s > 0 else math.pi):
            X = lambda a, b: tuple(sorted((s * a, s * b)))
            zt = lambda x: falda(s * x if s * x < 0 else -s * x) - 0.02
            cen = sorted((s * -8.60, s * -7.47))
            a, b = X(-9.70, -6.40)
            arcata(cen, a, b, zt, (0.0, 0.0))
            sopra(LE, *X(-6.42, XS + 0.05), zt, IMP, 0.0)
            sopra(LE, *X(XP + 0.02, -9.68), zt, IMP, 0.0)
            box(LE, *X(-6.40, XS + 0.05), SA - 0.2, IMP + 0.02, -0.66, -0.03)
            box(LE, *X(XP, -9.70), SA - 0.2, IMP + 0.02, -0.62, 0.0)
            for x0, x1 in (X(-6.50, XS + 0.02), X(XP - 0.06, -9.60)):
                box(LE, x0, x1, IMP - 0.10, IMP, -0.68, 0.06)
                box(LE, x0 + 0.03, x1 - 0.03, IMP - 0.17, IMP - 0.10, -0.66, 0.03)
            for k, c in enumerate(cen):
                colonna(c, 3 * k + (1 if s > 0 else 2))
            for c in X(-6.47, -9.63):                      # mezze colonne contro le spalle
                lathe(BI, c, -0.36, SA, [(0.0, 0.14), (0.10, 0.14), (0.14, 0.085), (1.80, 0.085), (1.82, 0.11), (2.22, 0.17)], seg=8)
            x0, x1 = X(XP, XS + 0.05)
            box(ZO, x0, x1, -0.5, SB, -0.66, 0.0)
            box(LE, x0 - (0.07 if s > 0 else 0), x1 + (0.07 if s < 0 else 0), SB, SA, -0.72, 0.07)
    # lato lungo: quattordici colonne, parapetto col varco
    with girato(XP, 0.0, -math.pi / 2):                    # x del muro = d
        cen = sorted(COLONNE)
        a, b = -17.86, -1.20
        arcata(cen, a, b, ZP - 0.10, (0.0, 0.0))
        for x0, x1 in ((-LC, a), (b, 0.0)):
            box(LE, x0, x1, SA - 0.2, IMP + 0.02, -0.62, 0.0)
            box(LE, x0, x1, IMP, ZP - 0.1, -0.62, 0.0)
            box(LE, x0 - 0.06, x1 + 0.06, IMP - 0.10, IMP, -0.68, 0.06)
            box(LE, x0 - 0.03, x1 + 0.03, IMP - 0.17, IMP - 0.10, -0.66, 0.03)
        for k, c in enumerate(cen):
            colonna(c, k)
        for c in (a + 0.02, b - 0.02):
            lathe(BI, c, -0.36, SA, [(0.0, 0.14), (0.10, 0.14), (0.14, 0.085), (1.80, 0.085), (1.82, 0.11), (2.22, 0.17)], seg=8)
        for x0, x1 in ((-LC, -9.93), (-9.15, 0.0)):        # il varco fra la settima e l'ottava colonna
            box(ZO, x0, x1, -0.5, SB, -0.66, 0.0)
            box(LE, x0, x1, SB, SA, -0.72, 0.07)
        box(CH, -9.93, -9.15, -0.3, PAV - 0.02, -0.66, 0.05)
    box(CH, XP + 0.6, XS, -0.3, PAV, -LC + 0.6, -0.6)
    # tetto visto da sotto: tavolato e travicelli scuri
    z = lambda x: falda(x) - 0.06
    x0, x1 = XP + 0.3, XS - 0.0
    v = [kit.P(x, z(x) - h, d) for h in (0.0, 0.04) for x, d in ((x0, -0.3), (x1, -0.3), (x1, -LC + 0.3), (x0, -LC + 0.3))]
    kit.add(CN, v, [[0, 1, 2, 3], [7, 6, 5, 4]])
    for k in range(32):
        d = -0.55 - 17.86 * k / 31
        w = [kit.P(x, z(x) - h, d + e) for e in (-0.055, 0.055) for x, h in ((x0, 0.04), (x1, 0.04), (x1, 0.20), (x0, 0.20))]
        kit.add(LG, w, [[0, 1, 2, 3], [7, 6, 5, 4], [3, 2, 6, 7], [0, 3, 7, 4], [1, 5, 6, 2]])
    for d in (-3.0, -8.2, -15.2):                          # panche di legno contro il muro
        box(LG, XS - 0.48, XS - 0.10, PAV + 0.42, PAV + 0.47, d - 0.9, d + 0.9)
        for e in (-0.7, 0.7):
            box(LG, XS - 0.45, XS - 0.13, PAV, PAV + 0.42, d + e - 0.03, d + e + 0.03)


# ---- pozzo ---------------------------------------------------------------------------------------------------------------
def sirena(chi):
    """le figure in cima al pozzo: 0 = tritone a due code coi riccioli, 1 = il cartoccio a volute con la testa."""
    if chi:
        p = [("u", (0.0, 0.16, 0.0), (0.20, 0.16, 0.13))] + scultura.viso(0.0, 0.64, 0.02, 0.105, 0.0, 1)
        p += [("c", (0.0, 0.30, 0.0), (0.0, 0.52, 0.0), 0.09, 0.07)]
        for s in (-1, 1):
            g = [(s * (0.17 + 0.13 * (1 - k / 22) * math.cos(0.5 + k * 0.40)), 0.37 + 0.13 * (1 - k / 22) * math.sin(0.5 + k * 0.40), 0.02) for k in range(17)]
            p += [("c", a, b, 0.05, 0.05) for a, b in zip(g, g[1:])]
            h = [(s * (0.47 + 0.11 * (1 - k / 22) * math.cos(3.6 - k * 0.40)), 0.14 + 0.11 * (1 - k / 22) * math.sin(3.6 - k * 0.40), 0.02) for k in range(17)]
            p += [("c", a, b, 0.045, 0.045) for a, b in zip(h, h[1:])] + [("c", (s * 0.10, 0.20, 0.0), (s * 0.36, 0.08, 0.02), 0.09, 0.06)]
        return scultura.scolpisci("cer_cartoccio", p, 0.016, 1500, 2)
    p = scultura.viso(0.02, 0.80, 0.04, 0.105, 0.0, 1)
    p += [("c", (0.02, 0.60, 0.0), (0.02, 0.74, 0.02), 0.055, 0.05), ("u", (0.01, 0.50, 0.01), (0.145, 0.17, 0.095)), ("u", (0.0, 0.28, 0.02), (0.115, 0.14, 0.09)), ("c", (-0.12, 0.60, 0.0), (0.14, 0.60, 0.0), 0.05, 0.05),
          ("c", (-0.13, 0.60, 0.0), (-0.16, 0.48, 0.03), 0.045, 0.045), ("c", (0.15, 0.60, 0.0), (0.24, 0.40, 0.05), 0.045, 0.038), ("c", (0.24, 0.40, 0.05), (0.32, 0.33, 0.08), 0.038, 0.035)]
    sx = [(0.0, 0.16, 0.04), (-0.18, 0.10, 0.08), (-0.34, 0.08, 0.06), (-0.46, 0.14, 0.03), (-0.48, 0.28, 0.0), (-0.42, 0.40, -0.02), (-0.34, 0.50, -0.02)]
    dx = [(0.0, 0.16, 0.04), (0.18, 0.09, 0.06), (0.36, 0.08, 0.05), (0.49, 0.16, 0.03), (0.50, 0.30, 0.02), (0.40, 0.40, 0.02), (0.29, 0.35, 0.03), (0.30, 0.24, 0.04), (0.38, 0.23, 0.05)]
    for q in (sx, dx):
        q = [(x, z, d) for (x, z), (_, d) in zip(scultura.curva([(a[0], a[1]) for a in q], 3), scultura.curva([(a[0], a[2]) for a in q], 3))]
        m = len(q) - 1
        p += [("c", a, b, 0.115 - 0.07 * k / m, 0.115 - 0.07 * (k + 1) / m) for k, (a, b) in enumerate(zip(q, q[1:]))]
    p += [("u", (-0.33, 0.52, -0.02), (0.035, 0.10, 0.05), 0.4), ("b", (0.0, 0.03, 0.0), (0.42, 0.035, 0.17))]
    return scultura.scolpisci("cer_tritone", p, 0.016, 1700, 2)


def pozzo():
    ang = [M(183, 284), M(230.4, 301), M(246.6, 257.6), M(199, 240)]
    cx, cd = sum(p[0] for p in ang) / 4, sum(p[1] for p in ang) / 4
    az = math.atan2(-(ang[1][1] - ang[0][1]), ang[1][0] - ang[0][0])
    with girato(cx, cd, az):
        for k, (z0, z1) in enumerate(((-0.5, 0.37), (0.3, 0.63), (0.55, 0.88))):
            a, b = 2.42 - 0.46 * k, 2.24 - 0.46 * k
            box(SC, -a, a, z0, z1 - 0.03, -b, b)
            box(CH, -a - 0.02, a + 0.02, z1 - 0.07, z1, -b - 0.02, b + 0.02)
        W, D = 0.90, 0.56                                  # mezzo corpo
        giro = lambda w, d: [(0.0, -d), (-w, -d), (-w, d), (w, d), (w, -d), (0.0, -d)]
        corsa(LE, giro(W, D), [(0.04, 0.86), (0.04, 1.00), (0.0, 1.03), (-0.05, 1.08), (-0.05, 1.12), (0.0, 1.22), (0.02, 1.32), (-0.01, 1.42), (-0.05, 1.46), (-0.03, 1.49), (0.05, 1.53), (0.06, 1.61), (0.0, 1.62)], -0.30)
        box(BU, -W + 0.28, W - 0.28, 0.9, 1.12, -D + 0.28, D - 0.28)
        for w in (-W + 0.10, W - 0.10):                    # la bocca
            box(LE, w - 0.12, w + 0.12, 0.9, 1.60, -D + 0.05, D - 0.05)
        for s in (-1, 1):
            for e in (-1, 1):
                x, d = s * 0.72, e * 0.335
                box(LE, x - 0.17, x + 0.17, 1.60, 1.69, d - 0.17, d + 0.17)
                lathe(LE, x, d, 1.69, [(0.0, 0.16), (0.04, 0.17), (0.08, 0.14), (0.12, 0.145), (0.16, 0.125), (1.13, 0.115), (1.16, 0.14), (1.19, 0.14), (1.21, 0.115), (1.28, 0.13), (1.33, 0.155)], seg=14)
                box(LE, x - 0.17, x + 0.17, 3.01, 3.07, d - 0.17, d + 0.17)
                box(LE, x - 0.185, x + 0.185, 3.07, 3.13, d - 0.185, d + 0.185)
        box(LE, -0.89, 0.89, 3.12, 3.42, -0.52, 0.52)
        corsa(LE, giro(0.90, 0.53), [(0.0, 3.40), (0.06, 3.41), (0.08, 3.47), (0.0, 3.50), (0.0, 3.66), (0.03, 3.67), (0.04, 3.70), (0.10, 3.73), (0.15, 3.80), (0.16, 3.84), (0.0, 3.86)], -0.35)
        box(LE, -0.9, 0.9, 3.5, 3.86, -0.53, 0.53)
        for e, w, n in ((0, 0.90, 21), (1, 0.53, 12), (2, 0.90, 21), (3, 0.53, 12)):
            with girato(*((0.0, 0.53), (0.90, 0.0), (0.0, -0.53), (-0.90, 0.0))[e], e * math.pi / 2):
                for k in range(n):                         # dentelli
                    x = -w + (k + 0.5) * 2 * w / n
                    box(LE, x - 0.025, x + 0.025, 3.68, 3.735, 0.0, 0.09)
                for s in (-1, 1):                          # onde correnti
                    if w > 0.6:
                        chiocciola(LE, s * 0.24, 3.23, 0.155, -0.02, 0.055, s=s, giri=1.7, spesso=0.42)
                        chiocciola(LE, s * 0.66, 3.29, 0.155, -0.02, 0.055, s=-s, giri=1.7, spesso=0.42)
                        scultura.nastro(LE, [(s * 0.36, 3.35), (s * 0.44, 3.30), (s * 0.52, 3.20), (s * 0.60, 3.15)], 0.05, -0.02, 0.05)
                    else:
                        chiocciola(LE, s * 0.24, 3.26, 0.155, -0.02, 0.05, s=s, giri=1.7, spesso=0.42)
                if w > 0.6:                                # conchiglia, scudo in alto e sul corpo
                    for q in range(-2, 3):
                        foglia(LE, 0.0, 3.16, math.pi / 2 - q * 0.42, 0.20, 0.04, 0.0, 0.07)
                    for z, k, d in ((3.58, 0.40, 0.01), (1.27, 0.62, 0.0)):
                        posa(LE, scultura.leggera("stemma", 420), 0.0, z, d, k)
                else:
                    posa(LE, scultura.leggera("testina", 500), 0.0, 1.38, 0.0, 0.42)
        posa(LE, sirena(0), 0.0, 3.85, 0.22, 0.98)
        with girato(0.0, 0.0, math.pi):
            posa(LE, sirena(1), 0.0, 3.85, 0.24, 0.98)
        tube(FE, (0.0, 3.12, 0.0), (0.0, 2.65, 0.0), 0.018, seg=5)
        tornito(FE, 0.0, 2.55, [(0.09, -0.02), (0.09, 0.02), (0.05, 0.02), (0.05, -0.02)], 10)


# ---- masseria ------------------------------------------------------------------------------------------------------------
def porta(x0, x1, z0, z1, mat=LG, arcuata=0.0, fondo=-0.24, mostra=None):
    """vano con l'anta di legno: rende il foro per parete(). arcuata = freccia dell'arco."""
    c, r = (x0 + x1) / 2, (x1 - x0) / 2
    f = tondo(c, z1, r, z0, 8, arcuata / r) if arcuata else quadro(x0, x1, z0, z1)
    prism(mat, allarga(f, 0.01), fondo - 0.08, fondo)
    if mat == LG and x1 - x0 > 0.7:
        box(FE, c - 0.012, c + 0.012, z0, z1 + arcuata * 0.9, fondo - 0.02, fondo + 0.006)
        for s in (-1, 1):
            for q0, q1 in ((0.10, 0.46), (0.54, 0.92)):
                box(mat, *sorted((c + s * 0.14 * r, c + s * 0.86 * r)), z0 + q0 * (z1 - z0), z0 + q1 * (z1 - z0), fondo - 0.02, fondo + 0.02)
    if mostra:
        anello(mostra, allarga(f, -0.005), allarga(f, 0.20), [(0.0, -0.1), (0.0, 0.02), (1.0, 0.02), (1.0, -0.05)])
    return (f, None)


def finestra(x0, x1, z0, z1, fondo=-0.22, davanzale=None):
    f = quadro(x0, x1, z0, z1)
    c, m = (x0 + x1) / 2, (z0 + z1) / 2
    box(VE, x0 - 0.01, x1 + 0.01, z0 - 0.01, z1 + 0.01, fondo - 0.08, fondo)
    for a, b, e, g in ((x0, x1, z0, z0 + 0.06), (x0, x1, z1 - 0.06, z1), (x0, x0 + 0.06, z0, z1), (x1 - 0.06, x1, z0, z1), (c - 0.03, c + 0.03, z0, z1), (x0, x1, m - 0.02, m + 0.02)):
        box(LG, a, b, e, g, fondo - 0.02, fondo + 0.03)
    if davanzale:
        box(davanzale, x0 - 0.10, x1 + 0.10, z0 - 0.08, z0, -0.2, 0.06)
    return (f, None)


def parete(mat, L, zt, fori=(), z0=-0.6, zl=None, sp=0.34):
    """muro di facciata lungo L con i vani; zl = quota all'altro capo se la cima scende."""
    solido(mat, [(0.0, z0), (L, z0), (L, zl or zt), (0.0, zt)], list(fori), -sp, 0.0)


def stretto(poli, r):
    """lo stesso contorno (convesso) rientrato di r."""
    c = (sum(p[0] for p in poli) / len(poli), sum(p[1] for p in poli) / len(poli))
    out, n = [], len(poli)
    for i in range(n):
        linee = []
        for a, b in ((poli[i - 1], poli[i]), (poli[i], poli[(i + 1) % n])):
            u = (b[0] - a[0], b[1] - a[1])
            m = (-u[1] / math.hypot(*u), u[0] / math.hypot(*u))
            k = m[0] * (c[0] - a[0]) + m[1] * (c[1] - a[1])
            m = m if k > 0 else (-m[0], -m[1])
            linee.append((m, m[0] * a[0] + m[1] * a[1] + r))
        (m, e), (q, f) = linee
        t = m[0] * q[1] - m[1] * q[0]
        out.append(((e * q[1] - f * m[1]) / t, (m[0] * f - q[0] * e) / t))
    return out


def corpo(mat, poli, zt, giu=0.38):
    """massa dietro le facciate, col lastrico solare sotto il filo del parapetto."""
    lastra(mat, stretto(poli, 0.45), -0.6, zt - giu - 0.05)    # lontano dai vani: se no spunta davanti ai vetri
    lastra(TE, poli, zt - giu - 0.06, zt - giu)


def orlo(L, z, zl=None, mat=PA, sp=0.34):
    """copertina del parapetto."""
    zl = zl or z
    v = [kit.P(x, q + h, d) for x, q in ((-0.04, z), (L + 0.04, zl)) for h, d in ((0.0, 0.05), (0.07, 0.05), (0.07, -sp - 0.03), (0.0, -sp - 0.03))]
    kit.add(mat, v, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 2, 1, 0], [4, 5, 6, 7], [0, 4, 7, 3]])


def dentro(px0, px1, py0, py1, r=3.0):
    """rettangolo della pianta rientrato di r pixel dal filo dei muri."""
    return [M(px0 + r, py0 + r), M(px1 - r, py0 + r), M(px1 - r, py1 - r), M(px0 + r, py1 - r)]


def casa():
    """la casa monastica: da sud (sinistra, dal cortile) il blocco alto, la loggia sopra l'androne, la scala, la torre, il corpo basso e il recinto."""
    u = lambda y: (655.0 - y) / 10.42                      # dal pixel della pianta ai metri lungo il muro del cortile
    zA, zB, zT, zN = 8.95, 7.90, 9.85, 5.22
    # A: blocco alto
    corpo(IN, dentro(41, 123.3, 467, 655), zA)
    with faccia(M(123.4, 655), M(123.2, 467)) as L:
        fori = [porta(u(568), u(555), 0.12, 2.25), porta(u(516.5), u(505.5), 0.15, 2.15), finestra(u(566), u(556), 5.35, 7.02), finestra(u(511), u(506), 5.0, 6.24, davanzale=IN), finestra(u(623), u(615), 5.5, 6.5)]
        parete(IN, L, zA, fori)
        orlo(L, zA)
        a, b = u(566), u(556)                              # mostra e cornice di pietra della finestra grande
        anello(LE, quadro(a - 0.02, b + 0.02, 5.33, 7.04), quadro(a - 0.17, b + 0.17, 5.18, 7.19), [(0.0, -0.1), (0.0, 0.05), (1.0, 0.05), (1.0, -0.05)])
        for z0, z1, e in ((7.19, 7.55, 0.16), (7.55, 7.62, 0.24), (7.62, 7.72, 0.32), (7.72, 7.80, 0.40), (5.08, 5.20, 0.30)):
            box(LE, a - e, b + e, z0, z1, -0.1, 0.05 + 0.4 * max(0, e - 0.1))
    with faccia(M(43, 655), M(123.4, 655)) as L:           # testata sud, fra gli speroni
        parete(IN, L, zA, [finestra(3.45, 4.40, 1.5, 3.55, davanzale=LE), finestra(2.15, 3.10, 5.3, 7.2, davanzale=LE)])
        orlo(L, zA)
        box(LE, 1.85, 3.40, 7.3, 7.75, -0.1, 0.06)
        box(LE, 1.75, 3.50, 7.75, 7.85, -0.1, 0.16)
    with faccia(M(41, 467), M(43, 655)) as L:
        parete(IN, L, zA, [finestra(c, c + 0.85, 5.3, 6.9, davanzale=LE) for c in (3.5, 9.0, 14.0)])
        orlo(L, zA)
    with faccia(M(123.2, 467), M(41, 467)) as L:
        box(IN, 0.0, L, zB - 0.6, zA, -0.34, 0.0)
        orlo(L, zA)
    # B: androne e loggia
    za = 3.02
    with faccia(M(123.2, 467), M(123.0, 425)) as L:
        x0, x1 = (467 - 464) / 10.42, (467 - 434) / 10.42
        c, r = (x0 + x1) / 2, (x1 - x0) / 2
        prof = 7.88
        solido(IN, quadro(0.0, L, -0.6, 4.42), [(tondo(c, za, r, 0.10, 14, 1.06 / r), None)], -1.10, 0.0)
        ri = r - 0.20                                      # dentro la volta e' piu' bassa e piu' stretta
        solido(SC, quadro(0.0, L, -0.6, 4.42), [(tondo(c - 0.02, za - 0.25, ri, 0.09, 14, 1.0), None)], -prof + 0.3, -1.06)
        solido(IN, quadro(0.0, L, -0.6, 4.42), [(tondo(c - 0.02, za - 0.25, ri - 0.10, 0.08, 14, 1.0), None)], -prof, -prof + 0.34)
        arco(SC, c, za, r + 0.02, 1.08, 0.05, -1.0, 0.012, 14)
        box(CH, x0 - 0.02, x1 + 0.02, 0.0, 0.115, -prof, 0.05)
        for s in (-1, 1):                                  # i battenti aperti, appoggiati ai lati
            w = c - 0.02 + s * (ri - 0.05)
            box(LG, w - 0.04, w + 0.04, 0.14, 2.75, -prof + 0.45, -prof + 1.55)
            for z in (0.5, 1.5, 2.4):
                box(FE, w - 0.05, w + 0.05, z, z + 0.05, -prof + 0.48, -prof + 1.5)
    lastra(IN, dentro(44, 92, 357, 467, 2.0), 4.30, zB - 0.43)
    lastra(TE, dentro(41, 123, 357, 467, 2.0), zB - 0.45, zB - 0.38)
    lastra(IN, dentro(41, 123, 357, 426, 6.5), -0.6, 4.30)
    lastra(CT, [M(60, 358), M(122, 358), M(122, 466), M(60, 466)], 4.28, 4.36)
    with faccia(M(123.2, 467), M(122.7, 357)) as L:
        m = (467 - 418) / 10.42                            # la prima meta' ha il parapetto piu' alto
        parete(IN, L, 4.33, z0=4.2)
        box(IN, 0.0, m, 4.3, 5.36, -0.34, 0.0)
        box(IN, L - 0.35, L, 4.3, zB, -3.1, 0.0)
        box(IN, 0.0, L, 7.38, zB, -0.34, 0.0)
        orlo(L, zB)
        box(CN, 0.0, L, 7.30, 7.38, -2.9, 0.0)
        for k in range(14):
            x = 0.2 + (L - 0.4) * k / 13
            box(LG, x - 0.05, x + 0.05, 7.18, 7.32, -2.85, -0.36)
        for x in (m, m + 0.12, L - 0.45):
            box(FE, x - 0.07, x + 0.07, 4.3, 7.32, -0.30, -0.16)
        box(VE, 0.0, m, 5.3, 7.1, -1.02, -0.98)            # vetrata della prima meta'
        for k in range(7):
            x = m * k / 6
            box(FE, x - 0.04, x + 0.04, 4.3, 7.3, -1.06, -0.94)
        box(FE, 0.0, m, 7.05, 7.15, -1.06, -0.94)
        box(BU, m - 0.1, L - 0.3, 4.36, 7.30, -2.95, -2.80)
        for k in range(3):                                 # le finestre in fondo alla loggia
            x = m + 1.0 + k * 1.55
            box(VE, x, x + 0.9, 4.9, 6.9, -2.82, -2.77)
    with faccia(M(123.0, 425), M(122.5, 311)) as L:        # muro sotto la loggia, fino alla scala
        w = lambda y: (425 - y) / 10.42
        solido(IN, quadro(0.0, L, -0.6, 4.34), [porta(w(404.5), w(393.5), 0.10, 2.20), porta(w(334), w(320), 0.08, 1.70, LG, arcuata=0.36, fondo=-0.42)], -0.60, 0.0)
        x0 = w(357)
        box(IN, x0, w(337), 4.3, 8.15, -0.34, 0.0)
        box(PA, x0 - 0.04, w(337) + 0.04, 8.15, 8.22, -0.38, 0.05)
        rampicante(w(418))
    # C: dietro la scala, muro arretrato con la finestra rinascimentale
    corpo(IN, dentro(41, 109, 252, 360), 7.80)
    with faccia(M(109.0, 340), M(109.4, 252)) as L:
        w = lambda y: (340 - y) / 10.42
        c = w(272)
        f = tondo(c, 5.72, 0.37, 4.56)
        parete(IN, L, 7.80, [(f, None)])
        orlo(L, 7.80)
        prism(VE, allarga(f, 0.01), -0.30, -0.24)
        box(LG, c - 0.025, c + 0.025, 4.56, 6.05, -0.25, -0.2)
        box(LG, c - 0.37, c + 0.37, 5.20, 5.25, -0.25, -0.2)
        anello(LE, allarga(f, -0.005), allarga(f, 0.10), [(0.0, -0.1), (0.0, 0.05), (1.0, 0.05), (1.0, -0.05)])
        for s in (-1, 1):
            box(LE, c + s * 0.53 - 0.06, c + s * 0.53 + 0.06, 4.52, 6.30, -0.1, 0.07)
            posa(LE, scultura.leggera("fiore", 84), c + s * 0.38, 6.16, 0.02, 0.5)
        box(LE, c - 0.60, c + 0.60, 6.28, 6.42, -0.1, 0.09)
        box(LE, c - 0.62, c + 0.62, 6.42, 6.78, -0.1, 0.04)
        box(LE, c - 0.70, c + 0.70, 6.78, 6.90, -0.1, 0.14)
        box(LE, c - 0.72, c + 0.72, 4.36, 4.52, -0.1, 0.16)
    with faccia(M(41, 252), M(41, 467)) as L:              # fuori, sul piazzale: finestre stimate, l'androne misurato
        a0, a1 = (434 - 252) / 10.42, (459.5 - 252) / 10.42
        ca, ra = (a0 + a1) / 2, (a1 - a0) / 2 - 0.02
        fin = [finestra(x, x + 0.8, z, z + 1.35, davanzale=LE) for x, z in ((1.6, 4.9), (7.4, 4.9), (9.9, 4.9), (13.5, 4.9), (1.6, 1.7), (7.4, 1.7), (9.9, 1.7))]
        parete(IN, L, 7.85, [(tondo(ca, 2.70, ra, 0.07, 14), None)] + fin)
        orlo(L, 7.85)
        anello(LE, tondo(ca, 2.70, ra, 0.07, 14), allarga(tondo(ca, 2.70, ra, 0.07, 14), 0.28), [(0.0, -0.2), (0.0, 0.05), (1.0, 0.05), (1.0, -0.05)])
    scala()
    # torre e corpo basso a nord
    corpo(IN, dentro(41, 110.4, 181, 252), zT)
    with faccia(M(109.4, 252), M(110.6, 181)) as L:
        w = lambda y: (252 - y) / 10.42
        parete(IN, L, zT, [porta(w(213), w(203.5), 0.40, 2.55), finestra(w(212), w(204.5), 2.85, 3.75), finestra(w(219), w(213), 6.95, 7.95)])
        orlo(L, zT)
    for p, q in ((M(110.6, 181), M(42, 181)), (M(41, 181), M(41, 252)), (M(41, 252), M(109.4, 252))):
        with faccia(p, q) as L:
            parete(IN, L, zT, [finestra(L * 0.45, L * 0.45 + 0.8, 6.7, 7.9, davanzale=LE)] if p[1] < -10 and q[1] < 0 else [])
            orlo(L, zT)
    corpo(IN, dentro(41, 111, 112, 184), zN)
    with faccia(M(110.6, 181), M(112.0, 112)) as L:
        w = lambda y: (181 - y) / 10.42
        parete(IN, L, zN, [porta(w(169), w(158.5), 0.45, 2.55), finestra(w(163), w(158.5), 3.3, 3.95, davanzale=IN)], zl=5.05)
        orlo(L, zN, 5.05)
    for p, q in ((M(112, 112), M(41, 110)), (M(41, 110), M(41, 181))):
        with faccia(p, q) as L:
            parete(IN, L, 5.10, [finestra(3.0, 3.8, 2.6, 3.8, davanzale=LE)] if p[0] < -35 else [])
            orlo(L, 5.10)
    for (a, b) in (((112.5, 112), (112.5, 47)), ((112.5, 47), (41, 42)), ((41, 42), (41, 112))):       # la stanza senza tetto
        with faccia(M(*a), M(*b)) as L:
            f = [porta(0.7, 1.75, 0.40, 1.05, arcuata=0.28)] if a[0] > 100 and b[0] > 100 else []
            parete(IN, L, 2.45, f, sp=0.55)
            box(PA, -0.02, L + 0.02, 2.45, 2.52, -0.58, 0.04)
    lastra(TR, dentro(41, 112, 46, 112), -0.3, 0.30)
    speroni()


def rampicante(x):
    """la pianta che si arrampica accanto all'androne."""
    rng = random.Random(7)
    for k in range(3):
        tube(LG, (x + 0.05 * k, 0.0, 0.05), (x + 0.1 * math.sin(k), 3.0, 0.07), 0.02, seg=4)
    for k in range(300):
        z = 1.1 + 5.8 * rng.random()
        a, r = rng.uniform(0, 6.28), rng.uniform(0.05, 0.34) * (0.6 + 0.4 * math.sin(z * 2.3) ** 2)
        q, e, d = x + r * math.cos(a), rng.uniform(0.07, 0.12), 0.08 + 0.16 * rng.random()
        v = [kit.P(q, z, d), kit.P(q + e, z - 0.05, d + 0.05), kit.P(q + 0.4 * e, z - 1.7 * e, d + 0.04)]
        kit.add(VD, v, [[0, 2, 1]])


def scala():
    """la scala esterna: dal basso, verso la torre, alla loggia; il parapetto obliquo e' muro pieno."""
    y0, y1 = 276.0, 337.0
    with faccia(M(122.5, y1), M(121.0, y0)) as L:
        a = (y1 - 311) / 10.42
        prism(IN, [(a - 0.05, -0.6), (L, -0.6), (L, 0.95), (L - 0.15, 1.25), (a, 4.34), (a - 0.05, 4.34)], -0.26, 0.0)
        prism(PA, [(a - 0.05, 4.34), (a, 4.34), (L - 0.15, 1.25), (L + 0.04, 0.95), (L + 0.04, 1.02), (L - 0.12, 1.33), (a + 0.02, 4.42), (a - 0.05, 4.42)], -0.30, 0.04)
        n = 20
        for k in range(n):                                 # gradini
            x1 = L + 0.10 - (L + 0.10 - a) * k / n
            box(CH, a - 0.1, x1, 0.0 if k else -0.3, 0.10 + 4.20 * (k + 1) / n, -1.30, -0.24)
        box(LE, L + 0.10, L + 0.5, -0.3, 0.26, -1.25, 0.30)
        box(LE, L - 0.35, L + 0.12, -0.3, 0.14, 0.0, 0.55)


def rampa_muro(mat, piede, testa, z0, z1):
    """sperone a scarpa: quattro punti della pianta al piede e quattro in cima."""
    v = [kit.P(x, z0, d) for x, d in piede] + [kit.P(x, z1, d) for x, d in testa]
    kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7]] + [[k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k] for k in range(4)])


def speroni():
    def uno(x0, x1, y0, y1, rx0, rx1, ry0, ry1, zt, mat=SC):
        rampa_muro(mat, [M(x0, y0), M(x1, y0), M(x1, y1), M(x0, y1)], [M(x0 + rx0, y0 + ry0), M(x1 + rx1, y0 + ry0), M(x1 + rx1, y1 + ry1), M(x0 + rx0, y1 + ry1)], -0.6, zt)

    uno(43, 65, 650, 678, 2, -2, 0, -16, 5.5)
    uno(97, 141, 650, 678, 3, -20, 0, -16, 5.5)
    uno(16, 46, 632, 653, 18, 0, 2, -2, 5.5)
    uno(24, 46, 363, 407, 10, 0, 3, -3, 4.2)
    uno(104, 121, 245, 278, 0, -7, 3, -2, 4.05)            # quello del cortile, di conci


def cappella():
    """la stanza affrescata che chiude il cortile a sud, piu' bassa."""
    z = 4.72
    corpo(IN, [M(118, 575), M(180, 572), M(180, 644), M(118, 649)], z)
    for p, q, f in (((183, 568.5), (122, 573), 1), ((183, 649), (183, 568.5), 0), ((122, 655), (183, 649), 0)):
        with faccia(M(*p), M(*q)) as L:
            parete(IN, L, z, [porta((183 - 165) / 10.42, (183 - 153) / 10.42, 0.15, 2.25)] if f else [])
            orlo(L, z)
    with faccia(M(183, 568.5), M(122, 573)) as L:
        box(LE, 1.0, 3.4, -0.3, 0.22, 0.0, 0.45)


def scuderie():
    z = 5.34
    a, b, c, e = M(155, 91.5), M(422, 179.5), M(447, 105), M(178, 18)
    i = lambda p, q: (p[0] + (q[0] - p[0]) * 0.07, p[1] + (q[1] - p[1]) * 0.07)
    corpo(MU, [i(a, c), i(b, e), i(c, a), i(e, b)], z, 0.55)
    with faccia(a, b) as L:
        u = lambda px: (px - 155) / (422 - 155) * L
        fori = []
        for p, q in ((182.6, 192.8), (283.5, 294), (383, 394)):
            fori += [porta(u(p), u(q), 0.44, 2.76), finestra(u(p) + 0.04, u(q) - 0.04, 3.04, 4.04)]
            box(LE, u(p) - 0.15, u(q) + 0.15, 2.78, 3.02, -0.1, 0.015)
        parete(SC, L, z, fori)
        orlo(L, z)
        x0 = u(214.7)                                      # il gocciolatoio sulle mensole
        box(PA, x0, L - 0.05, 4.57, 4.68, -0.1, 0.30)
        n = 20
        for k in range(n):
            x = x0 + 0.15 + (L - x0 - 0.4) * k / (n - 1)
            box(PA, x - 0.09, x + 0.09, 4.38, 4.57, -0.1, 0.20)
        box(LE, 0.0, L, -0.4, 0.50, 0.0, 0.20)             # il gradino che corre al piede
    for p, q in ((b, c), (c, e), (e, a)):
        with faccia(p, q) as L:
            parete(SC, L, z, [finestra(x, x + 0.7, 2.6, 3.6) for x in ((4.0, 9.0, 14.0) if L > 15 else ())])
            orlo(L, z)


def museo():
    zt, za, zr = 9.28, 9.00, 5.55
    a, b = M(502.5, 432), M(495, 620)
    gr = lambda y: (y - 432) / 10.42
    corpo(MU, [M(506, 437), M(598, 440), M(596, 617), M(499, 615)], zt, 0.55)
    corpo(MU, [M(594, 440), M(750, 441), M(741, 624), M(592, 618)], zr, 0.45)
    with faccia(a, b) as L:
        g = gr(459)
        arch = [(gr(475), gr(501.5)), (gr(527), gr(554)), (gr(580), gr(606))]
        fori = [finestra(gr(438.5), gr(450.5), 5.76, 7.15, davanzale=MU)]
        for k, (x0, x1) in enumerate(arch):
            fori.append(porta(x0, x1, 0.66, 3.05, arcuata=0.88, mostra=LE))
            c = (x0 + x1) / 2
            fori.append(finestra(c - 0.60, c + 0.60, 4.70 if k == 1 else 4.88, 7.18, davanzale=None if k == 1 else MU))
            box(CH, x0 - 0.25, x1 + 0.25, -0.3, 0.67, 0.0, 0.42)
            f = tondo(c, 3.05, (x1 - x0) / 2 - 0.08, 3.05, 8, 0.80 / ((x1 - x0) / 2 - 0.08))
            prism(VE, f, -0.26, -0.225)                    # sopraluce
            for q in (-0.5, 0.0, 0.5):
                box(LG, c + q * 1.2 - 0.02, c + q * 1.2 + 0.02, 3.05, 3.85 - 0.25 * abs(q), -0.24, -0.20)
            if k != 1:
                ringhiera(c - 0.60, c + 0.60, 4.90, 0.95, 0.03)
        solido(MU, [(0.0, -0.6), (L, -0.6), (L, zt), (g, zt), (g, za), (0.0, za)], [f for f in fori], -0.34, 0.0)
        box(PA, g - 0.03, L + 0.04, zt, zt + 0.06, -0.38, 0.05)
        box(PA, -0.04, g, za, za + 0.06, -0.38, 0.05)
        c = sum(arch[1]) / 2                               # balcone
        box(LE, c - 1.72, c + 1.72, 4.56, 4.68, 0.0, 0.85)
        box(LE, c - 1.66, c + 1.66, 4.48, 4.56, 0.0, 0.78)
        for x in (c - 1.5, c - 0.55, c + 0.55, c + 1.5):
            for z0, d in ((4.34, 0.62), (4.20, 0.38), (4.08, 0.18)):
                box(LE, x - 0.11, x + 0.11, z0, 4.49, 0.0, d)
        ringhiera(c - 1.66, c + 1.66, 4.68, 0.98, 0.80)
        for s in (-1, 1):
            tube(FE, (c + s * 1.66, 5.66, 0.0), (c + s * 1.66, 5.66, 0.80), 0.02, seg=5)
            for k in range(5):
                tube(FE, (c + s * 1.66, 4.68, 0.12 + 0.15 * k), (c + s * 1.66, 5.66, 0.12 + 0.15 * k), 0.010, seg=4)
        for x in (gr(464), gr(511), gr(516), gr(565), gr(570), gr(613)):        # chiavi dei tiranti
            tube(FE, (x - 0.08, 4.12, 0.03), (x + 0.10, 4.66, 0.03), 0.03, seg=5)
    with faccia(M(597, 435.5), a) as L:                    # lato del giardino: la parte alta
        u = lambda px: (597 - px) / (597 - 502.5) * L
        fori = [porta(u(514.5), u(507.5), 0.78, 2.72), porta(u(570), u(562.5), 0.45, 1.90), finestra(u(557), u(549), 4.45, 6.10, davanzale=None)]
        parete(MU, L, za, fori)
        orlo(L, za)
        box(CH, u(517), u(505), -0.3, 0.60, 0.0, 0.75)
        box(CH, u(516), u(506), 0.5, 0.78, 0.0, 0.35)
        x0, x1 = u(556), u(545)                            # contrafforte
        rampa = [(0.0, -0.5), (0.62, -0.5), (0.55, 4.0), (0.0, 4.5)]
        kit.wedge(MU, x0, x1, rampa)
        box(FE, u(521) - 0.13, u(521) + 0.13, 2.95, 3.35, 0.0, 0.26)
    with faccia(M(755, 438), M(597, 435.5)) as L:
        parete(MU, L, zr, [finestra(x, x + 0.8, 2.6, 4.0) for x in (2.5, 6.5, 10.5)])
        orlo(L, zr)
        for x in (1.0, 7.9, 14.3):
            kit.wedge(MU, x - 0.9, x + 0.9, [(0.0, -0.5), (0.95, -0.5), (0.45, 3.6), (0.0, 3.9)])
    with faccia(b, M(597, 623.5)) as L:                    # verso la strada
        parete(MU, L, zt, [finestra(x, x + 1.1, 4.9, 7.2, davanzale=MU) for x in (2.6, 7.2)])
        orlo(L, zt)
    with faccia(M(597, 623.5), M(745, 630)) as L:
        parete(MU, L, zr, [finestra(x, x + 1.0, 2.2, 3.8, davanzale=MU) for x in (3.0, 8.5)])
        orlo(L, zr)
    with faccia(M(745, 630), M(755, 438)) as L:
        parete(MU, L, zr, [porta(8.0, 10.4, 0.10, 2.9)])
        orlo(L, zr)
    with faccia(M(597, 623.5), M(597, 435.5)) as L:        # sopra il tetto basso
        box(MU, 0.0, L, zr - 1.0, za, -0.34, 0.0)
        orlo(L, za)


def ringhiera(x0, x1, z, h, d, passo=0.13):
    for q in (z + 0.05, z + h):
        tube(FE, (x0, q, d), (x1, q, d), 0.016, seg=4)
    n = max(2, round((x1 - x0) / passo))
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        box(FE, x - 0.008, x + 0.008, z, z + h, d - 0.008, d + 0.008)


# ---- recinti, cortile, giardino ------------------------------------------------------------------------------------------
def muro_campo(mat, p, q, zt, sp=0.45, z0=-0.6):
    with faccia(M(*p), M(*q)) as L:
        box(mat, -0.02, L + 0.02, z0, zt, -sp, 0.0)
        box(PA, -0.03, L + 0.03, zt, zt + 0.07, -sp - 0.03, 0.03)


def cancello(p, q, z1, n):
    with faccia(M(*p), M(*q)) as L:
        for k in range(n + 1):
            x = L * k / n
            box(FE, x - 0.012, x + 0.012, 0.2, z1, -0.02, 0.005)
        for z in (0.35, 1.2, z1 - 0.1):
            box(FE, 0.0, L, z, z + 0.05, -0.025, 0.01)


def recinti():
    muro_campo(SC, (113, 80), (145, 88), 2.25)
    cancello((145, 88), (155, 91), 2.15, 9)
    giardino = ((440, 118), (515, 150), (595, 180), (650, 203), (777, 260), (761, 380))
    for p, q in zip(giardino, giardino[1:]):
        muro_campo(SC, p, q, 2.75)
    cancello((761, 380), (755, 438), 2.5, 34)
    # verso la strada: muro pieno e, vicino alla casa, la griglia di mattoni
    muro_campo(SC, (256, 641), (497, 621), 2.95, 0.50)
    with faccia(M(183, 648), M(256, 641)) as L:
        box(SC, 0.0, L, -0.6, 0.55, -0.5, 0.0)
        n, m = 30, 11
        for k in range(n + 1):
            x = L * k / n
            box(CT, x - 0.03, x + 0.03, 0.5, 2.95, -0.32, -0.16)
        for k in range(m + 1):
            z = 0.55 + 2.4 * k / m
            box(CT, 0.0, L, z - 0.03, z + 0.03, -0.30, -0.18)
    # muretto fra cortile e terrazza
    p, q = M(183, 571), M(440, 560)
    with faccia(q, p) as L:
        g0, g1 = G(*q), G(*p)
        v = [kit.P(x, z, d) for x, g in ((0.0, g0), (L, g1)) for z, d in ((-0.4, 0.0), (g + 0.52, 0.0), (g + 0.52, -0.42), (-0.4, -0.42))]
        kit.add(SC, v, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 2, 1, 0], [4, 5, 6, 7]])
        v = [kit.P(x, z, d) for x, g in ((-0.03, g0), (L + 0.03, g1)) for z, d in ((g + 0.50, 0.04), (g + 0.60, 0.04), (g + 0.60, -0.46), (g + 0.50, -0.46))]
        kit.add(BI, v, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 2, 1, 0], [4, 5, 6, 7]])
    # staccionata di ferro davanti all'androne, con il passaggio aperto
    for p, q in (((125, 413), (151, 413)), ((151, 413), (151, 428)), ((151, 470), (151, 566))):
        a, b = M(*p), M(*q)
        L = math.dist(a, b)
        n = max(1, round(L / 1.6))
        for k in range(n + 1):
            x, d = a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n
            box(FE, x - 0.02, x + 0.02, G(x, d) - 0.2, G(x, d) + 1.08, d - 0.02, d + 0.02)
        for h in (0.35, 0.70, 1.05):
            tube(FE, (a[0], G(*a) + h, a[1]), (b[0], G(*b) + h, b[1]), 0.016, seg=4)


def terra_mesh(mat_di, passo, dz=0.0, giro=None):
    """superficie del cortile a quadretti ritagliati sul contorno."""
    giro = giro or [M(*p) for p in ((118, 648), (118, 340), (106, 325), (106, 100), (112, 84), (153, 92), (160, 96), (424, 182), (442, 116), (515, 152), (595, 182), (650, 205), (775, 262), (759, 380),
                                    (753, 438), (600, 440), (506, 437), (499, 622), (420, 627), (305, 636), (183, 647))]

    def taglia(poli, asse, val, su):
        out = []
        for a, b in zip(poli, poli[1:] + poli[:1]):
            da, db = (a[asse] - val) * su, (b[asse] - val) * su
            if da >= 0:
                out.append(a)
            if (da >= 0) != (db >= 0):
                t = da / (da - db)
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
        return out

    i0, i1 = math.floor(min(p[0] for p in giro) / passo), math.ceil(max(p[0] for p in giro) / passo)
    j0, j1 = math.floor(min(p[1] for p in giro) / passo), math.ceil(max(p[1] for p in giro) / passo)
    for i in range(i0, i1):
        fetta = taglia(taglia(giro, 0, i * passo, 1), 0, (i + 1) * passo, -1)
        if len(fetta) < 3:
            continue
        for j in range(j0, j1):
            q = taglia(taglia(fetta, 1, j * passo, 1), 1, (j + 1) * passo, -1)
            p = []
            for a in q:
                if all(math.dist(a, b) > 1e-4 for b in p):
                    p.append(a)
            if len(p) < 3:
                continue
            c = (sum(a[0] for a in p) / len(p), sum(a[1] for a in p) / len(p))
            if passo <= 1 and (XP + 1.0 < c[0] < XD - 0.6 and -LC + 0.9 < c[1] < -0.9 or XP + 0.3 < c[0] < XS and -LC + 0.4 < c[1] < -0.4):
                continue                                   # sotto la chiesa
            v = [kit.P(x, G(x, d) + dz, d) for x, d in p]
            area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(v, v[1:] + v[:1]))
            kit.add(mat_di(*c), v, [list(range(len(v)))[::1 if area > 0 else -1]])


def battuto(x, d):
    """quanto il cortile e' consumato, da prato (0) a terra battuta (3): i passaggi dall'androne al museo, attorno alla chiesa e al pozzo, il giardino."""
    def lungo(pts, r):
        m = 99.0
        for (a, b), (c, e) in zip(pts, pts[1:]):
            t = max(0, min(1, ((x - a) * (c - a) + (d - b) * (e - b)) / max(1e-6, (c - a) ** 2 + (e - b) ** 2)))
            m = min(m, math.hypot(x - a - t * (c - a), d - b - t * (e - b)) / r)
        return m
    m = min(lungo([(-15, 14), (-6, 9), (4, 5), (12, 3), (19, 3)], 2.6), lungo([(-15, 12), (-21, 2), (-27, -6), (-30, -12)], 1.9), lungo([(-21, -1), (-20, -9), (-12, -10), (-12, -2), (-21, -1)], 1.4),
            lungo([(9, 2), (8, -20), (0, -25), (-9, -22)], 1.9), 0.9 if x > 9 and d < -9 or d < -24 and x > -3 else 99.0) + 0.30 * math.sin(1.1 * x + 0.9 * d) * math.sin(0.8 * d - 0.5 * x + 1)
    return (TR, P4, P3, P2, P1, PT)[max(0, min(5, math.ceil((m - 0.6) / 0.42)))]


def cortile():
    terra_mesh(battuto, 1.0)
    vero, kit.add = kit.add, lambda mat, v, f: scultura._LONTANO.append((mat, v, f))
    terra_mesh(battuto, 4.0, -0.08)                               # il prato visto da lontano: quadretti piu' grandi
    kit.add = vero
    terra_mesh(lambda x, d: CH, 3.0, 0.03, [M(*p) for p in ((183, 567), (497, 554), (497, 622), (183, 647))])
    # marciapiede di lastre lungo la casa
    for y0, y1, x0, x1 in ((566, 520, 121, 132), (430, 340, 121, 131), (276, 178, 109, 121), (175, 115, 110, 121)):
        q = [M(x0, y0), M(x1, y0), M(x1, y1), M(x0, y1)]
        v = [kit.P(x, z, d) for z in (0, 1) for x, d in q]
        v = [(a, b, (G(*q[k % 4]) + (0.05 if k > 3 else -0.3))) for k, (a, b, _) in enumerate(v)]
        kit.add(CH, v, [[3, 2, 1, 0], [4, 5, 6, 7]] + [[k, (k + 1) % 4, 4 + (k + 1) % 4, 4 + k] for k in range(4)])


def pianta_tonda(x, d, z, rx, rz, n, rng, lung=0.13):
    """chioma: un nocciolo scuro e tante foglioline a due facce."""
    ball(VD, x, z, d, min(rx, rz) * 0.80, seg=8)
    for k in range(n):
        u, t = rng.uniform(-0.95, 1.0), rng.uniform(0, 2 * math.pi)
        q = math.sqrt(1 - u * u)
        r = rng.uniform(0.76, 1.02)
        px, pd, pz = x + rx * r * q * math.cos(t), d + rx * r * q * math.sin(t), z + rz * r * u
        a, h, w = t + rng.uniform(-0.7, 0.7), rng.uniform(0.8, 1.3) * lung, 0.36 * lung
        c, s = math.cos(a), math.sin(a)
        v = [kit.P(px - s * w, pz, pd + c * w), kit.P(px + s * w, pz, pd - c * w), kit.P(px + c * h, pz + 0.35 * h, pd + s * h)]
        kit.add(VD, v + v, [[0, 1, 2], [5, 4, 3]])


def giardino():
    """aranci, cipresso e pini sono nel campo "arredi" del luogo in world.json (Tools/modelli/agrumi_cipresso.py): qui pietre, vasca e vasi."""
    rng = random.Random(1197)
    # bordura di pietre a secco, vasca della cisterna, aia
    linea = [M(*p) for p in ((458, 178), (482, 205), (512, 245), (540, 298), (524, 350), (505, 412))]
    for a, b in zip(linea, linea[1:]):
        n = round(math.dist(a, b) / 0.33)
        for k in range(n):
            x, d = a[0] + (b[0] - a[0]) * k / n + rng.uniform(-0.08, 0.08), a[1] + (b[1] - a[1]) * k / n + rng.uniform(-0.08, 0.08)
            w, e, h, t = rng.uniform(0.14, 0.27), rng.uniform(0.12, 0.20), rng.uniform(0.14, 0.34), rng.uniform(0, 3.1)
            g = G(x, d)
            c, s = math.cos(t), math.sin(t)
            p = [(x + c * w * u - s * e * q, d + s * w * u + c * e * q) for u, q in ((-1, -0.8), (0.9, -1), (1, 0.7), (-0.7, 1))]
            rampa_muro(SC, p, [(x + (i - x) * 0.72, d + (j - d) * 0.72) for i, j in p], g - 0.15, g + h)
    v = [(546, 314), (595, 328), (566, 418), (520, 407)]
    for a, b in zip(v, v[1:] + v[:1]):
        p, q = M(*a), M(*b)
        with faccia(p, q) as L:
            box(SC, -0.1, L + 0.1, -0.2, 1.02, -0.15, 0.15)
            box(BI, -0.13, L + 0.13, 1.02, 1.10, -0.19, 0.19)
    lastra(CH, [M(*a) for a in v], -0.2, 0.86)
    x, d = M(561, 343)
    box(LE, x - 0.28, x + 0.28, 0.8, 1.35, d - 0.28, d + 0.28)
    x, d = M(587, 271)
    lathe(CH, x, d, 0.0, [(-0.2, 1.2), (G(x, d) + 0.14, 1.2), (G(x, d) + 0.16, 1.12)], seg=20)
    for px, py, r in ((130, 372, 0.34), (131, 345, 0.34), (508, 468, 0.30), (497, 508, 0.34), (498, 562, 0.34), (540, 424, 0.26), (549, 423, 0.24)):      # vasi di pietra e di coccio
        x, d = M(px - (9 if 490 < px < 500 else 0), py)
        g = G(x, d)
        lathe(LE if r > 0.3 else CT, x, d, g, [(0.0, r * 0.95), (0.10, r), (0.42, r * 1.12), (0.48, r * 1.18), (0.50, r * 1.0)], seg=12)
        pianta_tonda(x, d, g + 0.66, r * 1.15, 0.28, 70, rng)


# ---- collisioni ----------------------------------------------------------------------------------------------------------
def urti():
    """collisioni: solo le masse, semplici, che non si vedono."""
    visibile, C = kit.add, scultura._COLL

    def solo_urti(mat, v, f):
        o = len(C["v"])
        C["v"].extend(tuple(p) for p in v)
        C["f"].extend([i + o for i in q] for q in f)

    kit.add = solo_urti
    b = -0.5
    terra_mesh(lambda x, d: PT, 4.0)
    terra_mesh(lambda x, d: CH, 6.0, 0.03, [M(*p) for p in ((183, 567), (497, 554), (497, 622), (183, 647))])
    # chiesa
    prism(CA, [(XS, b), (XD, b), (XD, ZD), (ND, ZA), (ND, ZN), (0.0, ZC), (NS, ZN), (NS, ZA), (XS, falda(XS))], -LC, 0.0)
    for s in (-1, 1):
        box(CA, *sorted((XC + s * 1.33, XC + s * 2.25)), b, 4.3, -0.1, 0.82)
    box(CA, XC - 2.2, XC + 2.2, 4.3, 6.1, -0.1, 0.6)
    for c, r, zt in ((3.90, 1.07, 5.8), (-3.89, 1.05, 5.8), (0.0, 1.94, 6.7)):
        lastra(CA, [(c + r * math.cos(t), -LC - r * math.sin(t)) for t in (math.pi * k / 6 for k in range(7))], b, zt)
    # portico
    box(CA, XP + 0.6, XS, b, PAV, -LC + 0.6, -0.6)
    box(CA, XP - 0.05, XP + 0.66, b, PAV - 0.02, -9.93, -9.15)
    for d0, d1 in ((-LC, -9.93), (-9.15, 0.0)):
        box(CA, XP - 0.05, XP + 0.70, b, SA, d0, d1)
    for d0, d1 in ((-0.70, 0.05), (-LC - 0.05, -LC + 0.70)):
        box(CA, XP, XS, b, SA, d0, d1)
        box(CA, XP, XS, IMP, 5.5, d0 + 0.05, d1 - 0.05)
        for x in (-8.60, -7.47):
            box(CA, x - 0.10, x + 0.10, SA, IMP, (d0 + d1) / 2 - 0.1, (d0 + d1) / 2 + 0.1)
        box(CA, XP, -9.70, SA, IMP, d0 + 0.05, d1 - 0.05)
    box(CA, XP, XP + 0.62, IMP, ZP, -LC, 0.0)
    for d in COLONNE:
        box(CA, XP + 0.26, XP + 0.46, SA, IMP, d - 0.1, d + 0.1)
    for d0, d1 in ((-LC, -17.86), (-1.20, 0.0)):
        box(CA, XP, XP + 0.62, SA, IMP, d0, d1)
    kit.add(CA, [kit.P(x, falda(x) - h, d) for h in (0.0, 0.25) for x, d in ((XP, 0.0), (XS, 0.0), (XS, -LC), (XP, -LC))], [[0, 1, 2, 3], [7, 6, 5, 4]])
    # pozzo
    ang = [M(183, 284), M(230.4, 301), M(246.6, 257.6), M(199, 240)]
    az = math.atan2(-(ang[1][1] - ang[0][1]), ang[1][0] - ang[0][0])
    with girato(sum(p[0] for p in ang) / 4, sum(p[1] for p in ang) / 4, az):
        for k, z in enumerate((0.37, 0.63, 0.88)):
            box(CA, -2.42 + 0.46 * k, 2.42 - 0.46 * k, b, z, -2.24 + 0.46 * k, 2.24 - 0.46 * k)
        box(CA, -0.95, 0.95, b, 1.62, -0.6, 0.6)
        for s in (-1, 1):
            box(CA, s * 0.72 - 0.15, s * 0.72 + 0.15, 1.6, 3.1, -0.48, 0.48)
        box(CA, -1.1, 1.1, 3.1, 3.9, -0.7, 0.7)
    # casa: a sud dell'androne, l'androne, a nord
    P4 = lambda x0, x1, y0, y1: [M(x0, y0), M(x1, y0), M(x1, y1), M(x0, y1)]
    lastra(CA, P4(41, 123.3, 464, 655), b, 8.95)
    lastra(CA, P4(41, 123, 340, 434), b, 4.36)
    lastra(CA, P4(41, 92, 357, 464), 4.0, 7.9)
    lastra(CA, P4(41, 123, 434, 464), 4.10, 4.36)
    lastra(CA, P4(41, 123, 434, 464), b, 0.115)
    for y0, y1 in ((434, 436.3), (461.5, 464)):            # i fianchi della volta
        lastra(CA, P4(41, 112, y0, y1), 0.0, 4.2)
    lastra(CA, P4(119.5, 123.3, 357, 464), 4.3, 5.3)
    lastra(CA, P4(41, 109.5, 252, 358), b, 7.85)
    lastra(CA, P4(108, 122.5, 311, 342), b, 4.36)
    with faccia(M(122.5, 337), M(121.0, 276)) as L:        # la scala come rampa
        a = (337 - 311) / 10.42
        prism(CA, [(a, b), (L + 0.3, b), (L + 0.3, 0.12), (a, 4.34)], -1.45, -0.1)
        prism(CA, [(a, b), (L, b), (L, 1.0), (a, 4.4)], -0.26, 0.0)
    lastra(CA, P4(41, 110.5, 181, 252), b, 9.85)
    lastra(CA, P4(41, 111.5, 112, 181), b, 5.2)
    for x0, x1, y0, y1 in ((107, 112.5, 45, 112), (41, 112, 42, 48), (41, 47, 45, 112)):
        lastra(CA, P4(x0, x1, y0, y1), b, 2.5)
    for x0, x1, y0, y1, z in ((43, 65, 650, 672, 5.5), (97, 132, 650, 672, 5.5), (22, 46, 632, 653, 5.5), (28, 46, 363, 407, 4.2), (104, 118, 246, 277, 4.0)):
        lastra(CA, P4(x0, x1, y0, y1), b, z)
    lastra(CA, [M(122, 573), M(183, 568.5), M(183, 649), M(122, 655)], b, 4.72)
    lastra(CA, [M(155, 91.5), M(422, 179.5), M(447, 105), M(178, 18)], b, 5.34)
    lastra(CA, [M(502.5, 432), M(597, 435.5), M(597, 623.5), M(495, 620)], b, 9.28)
    lastra(CA, [M(597, 435.5), M(755, 438), M(745, 630), M(597, 623.5)], b, 5.55)
    g = ((440, 118), (515, 150), (595, 180), (650, 203), (777, 260), (761, 380), (755, 438))
    for p, q, z in [((113, 80), (145, 88), 2.3), ((145, 88), (155, 91), 2.2)] + [(p, q, 2.8) for p, q in zip(g, g[1:])] + [((183, 648), (497, 621), 3.0)]:
        with faccia(M(*p), M(*q)) as L:
            box(CA, 0.0, L, b, z, -0.45, 0.0)
    p, q = M(183, 571), M(440, 560)
    with faccia(q, p) as L:
        kit.add(CA, [kit.P(x, z, d) for x, g_ in ((0.0, G(*q)), (L, G(*p))) for z, d in ((b, 0.04), (g_ + 0.60, 0.04), (g_ + 0.60, -0.46), (b, -0.46))], [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 2, 1, 0], [4, 5, 6, 7]])
    for p, q in (((125, 413), (151, 413)), ((151, 413), (151, 428)), ((151, 470), (151, 566))):
        with faccia(M(*p), M(*q)) as L:
            box(CA, 0.0, L, b, 1.1, -0.04, 0.04)
    lastra(CA, [M(*a) for a in ((546, 314), (595, 328), (566, 418), (520, 407))], b, 1.10)
    for (x0, x1), z in ((((475 - 432) / 10.42 - 0.25, (501.5 - 432) / 10.42 + 0.25), 0.67), (((527 - 432) / 10.42 - 0.25, (554 - 432) / 10.42 + 0.25), 0.67), (((580 - 432) / 10.42 - 0.25, (606 - 432) / 10.42 + 0.25), 0.67)):
        with faccia(M(502.5, 432), M(495, 620)):
            box(CA, x0, x1, b, z, 0.0, 0.42)
    kit.add = visibile


def texture_cortile(images):
    """erba a chiazze sulla terra: stessa terra nei due materiali, cambia quanta erba c'e'. Si ripete senza giunte."""
    import bpy
    n = 256
    rng = np.random.default_rng(1197)

    def nuvola(celle):
        f = np.fft.fftfreq(n)[:, None] ** 2 + np.fft.fftfreq(n)[None, :] ** 2
        a = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * np.exp(-f * (n / celle) ** 2 * 6)).real
        return a / a.std()

    terra = np.array(kit.COLORS[TR]) * (1 + 0.05 * nuvola(8) + 0.05 * nuvola(40) + rng.uniform(-0.07, 0.07, (n, n)))[..., None]
    terra = np.where((rng.random((n, n)) < 0.05)[..., None], terra * 1.18, terra)
    erba = np.array(kit.COLORS[PT]) * (1 + 0.10 * nuvola(12) + rng.uniform(-0.22, 0.22, (n, n)))[..., None]
    m = nuvola(7) + 0.75 * nuvola(30) + 0.35 * nuvola(90)
    for nome, s in ((PT, -0.90), (P1, -0.40), (P2, 0.05), (P3, 0.50), (P4, 0.95), (TR, 1.45)):
        q = np.clip((m - s) * 1.1 + 0.5, 0, 1)[..., None]
        t = np.clip(terra * (1 - q) + erba * q, 0, 1)
        if nome in bpy.data.images:
            bpy.data.images.remove(bpy.data.images[nome])
        img = bpy.data.images.new(nome, n, n)
        img.pixels[:] = np.concatenate([t, np.ones((n, n, 1))], axis=2).astype(np.float32).ravel()
        img.filepath_raw = os.path.join(kit.HERE, "textures", "cerrate_" + nome.split("_", 1)[1] + ".png")
        img.file_format = "PNG"
        img.save()
        images[nome] = img
    return images


def main():
    kit.start()
    kit.set_frame((-1.0, FILO), (1.0, FILO))
    sol = scultura.collisioni_inizio()
    sol(False)
    urti()
    scultura.figure(), scultura.santi(), scultura.bestiario()
    for pezzo in (facciata, portale, fianchi, retro, tetti, portico, pozzo, casa, cappella, scuderie, museo, recinti, cortile, giardino):
        pezzo()

    ob = kit.build(ID)
    if "bozza" not in sys.argv:
        occhi = [(-20, 6), (-9, 10), (2, 8), (12, 6), (9, -4), (9, -16), (0, -24), (-9, -21), (-13, -11), (-20, -9), (-27, -6), (-8.3, -2), (-8.3, -9.5), (-8.3, -17), (20, -18), (32, -20), (30, -12), (8, 15), (-16, 13), (-20, 16.5), (-14, -2)]
        occhi = [kit.P(x, G(x, d) + 1.7, d) for x, d in occhi]
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(a, b, c) for a, b, c in occhi]))
    me = ob.data                                           # lastre della terrazza: fogli staccati, il ricalcolo del verso ne lascia qualcuno a faccia in giu'
    quanti = {}
    for f in me.polygons:
        for e in f.edge_keys:
            quanti[e] = quanti.get(e, 0) + 1
    for f in me.polygons:
        if f.normal.z < -0.9 and me.materials[f.material_index].name in (CH, PT, P1, P2, P3, P4, TR) and all(quanti[e] == 1 for e in f.edge_keys):
            f.flip()
    me.update()
    scultura.collisioni_fine(ID + "_collisioni")
    ob["lod1_min"] = 0.30
    ob["lod1_fermi"] = ",".join((IN, MU, TE, CA, ZO, SC, CH, BU, VE, CN))
    ob["lod1_via"] = ",".join((CO, PT, P1, P2, P3, P4, TR))
    scultura.lontano_fine(ob, ID + "_lontano")
    img = scultura.pietre_texture("cerrate_", 1531, {
        LE: ("conci", 256, 11, 6, 0.085, 0.94, 0.15), CA: ("conci", 256, 9, 5, 0.06, 1.10, 0.06), PA: ("rumore", 128, 0.09, 0.01), ZO: ("conci", 256, 9, 4, 0.10, 0.93, 0.12), BI: ("rumore", 128, 0.05, 0.0),
        IN: ("rumore", 256, 0.055, 0.003), SC: ("conci", 256, 11, 6, 0.08, 0.86, 0.13), MU: ("conci", 256, 11, 5, 0.06, 0.90, 0.06), TE: ("rumore", 128, 0.06, 0.005), CO: ("rumore", 128, 0.13, 0.02),
        LG: ("rumore", 64, 0.10, 0.0), CN: ("conci", 64, 16, 1, 0.14, 0.75, 0.05), BU: ("rumore", 64, 0.05, 0.0), VE: ("rumore", 64, 0.08, 0.0), FE: ("rumore", 64, 0.08, 0.0), TN: ("rumore", 64, 0.06, 0.0),
        CH: ("conci", 128, 5, 3, 0.07, 0.86, 0.09), VD: ("rumore", 64, 0.24, 0.0), AF: ("rumore", 64, 0.20, 0.0), CT: ("rumore", 64, 0.10, 0.0)})
    scultura.vesti(ob, texture_cortile(img))
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
