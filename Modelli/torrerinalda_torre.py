"""
Torre Rinalda (Lecce, XVI sec.): il rudere di una torre quadrata sulla spiaggia. Pianta, sezioni e prospetti vengono da un
rilievo in scala: muri rotti da 4,1 m (spigolo sud) a 9,4 m (spigolo nord), sala del primo piano scoperchiata, corridoio con
la scala dentro i muri di sud-est e sud-ovest, ringhiera a elle.

Facciata 0 = sud-ovest (la breccia col corridoio); 1 = sud-est (porticina); 2 = nord-est (il muro alto); 3 = nord-ovest (feritoie).

    blender -b Modelli/torrerinalda_torre.blend --python Modelli/torrerinalda_torre.py [-- bozza]
    blender -b Modelli/torrerinalda_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/torrerinalda_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from casarano_casaranello import pietrame  # noqa: E402
from galatone_crocifisso import quattro  # noqa: E402
from kit import box  # noqa: E402

ID = "torrerinalda_torre"
m = tc.materiali("trin_", {
    "PO": (0.81, 0.71, 0.53), "PE": (0.66, 0.45, 0.22), "PI": (0.84, 0.75, 0.57), "PN": (0.57, 0.50, 0.37),
    "PC": (0.66, 0.57, 0.42), "PR": (0.70, 0.59, 0.42), "MO": (0.67, 0.58, 0.43), "SC": (0.62, 0.53, 0.38),
    "CI": (0.80, 0.70, 0.52), "SL": (0.60, 0.54, 0.42), "LA": (0.62, 0.55, 0.41), "SE": (0.77, 0.68, 0.52),
    "BU": (0.08, 0.07, 0.06), "LE": (0.35, 0.28, 0.20), "FE": (0.16, 0.15, 0.15), "VI": (0.36, 0.36, 0.18),
    "VF": (0.55, 0.51, 0.26), "RO": (0.62, 0.56, 0.45), "CE": (0.66, 0.62, 0.55), "BI": (0.74, 0.67, 0.52),
})

H = 5.17            # mezzo lato al piede
S = 0.07            # quanto rientra ogni metro di muro
RI = 4.0            # il filo interno del paramento di fuori (mezzo lato)
ZF = 5.2            # pavimento della sala del primo piano
FONDO = -0.9
SEME = 1568
# la pianta, dal centro: x verso sud-est, y verso sud-ovest
SALA = (-2.62, 2.66, -2.86, 2.74)       # x0, x1, y0, y1
CSE = (3.3, 4.0)                        # il corridoio nel muro di sud-est (x)
CSO = (3.29, 4.0)                       # il corridoio nel muro di sud-ovest (y)
BOCCA = -0.85                           # dove il corridoio di sud-ovest entra nel muro (x)
PAV, IMPOSTA = 3.1, 5.05                # soglia e imposta dell'arco: a tutto sesto, largo quanto il corridoio
VANO = (-0.77, 0.15)                    # la strombatura della feritoia di nord-ovest (y)

# cima del paramento di ogni facciata: (u, z), u da sinistra a destra guardandola; dai prospetti del rilievo
PROFILI = (
    [(-4.9, 7.2), (-3.57, 7.1), (-3.0, 6.74), (-2.1, 6.35), (-1.66, 6.07), (-1.27, 5.6), (-0.9, 5.15), (-0.86, 4.2), (0.4, 4.16), (0.53, 4.44), (1.2, 4.44), (1.25, 4.25), (2.0, 4.2), (2.1, 4.04), (4.9, 4.08)],
    [(-4.9, 4.36), (-2.99, 4.36), (-2.6, 4.66), (-2.26, 4.89), (-1.98, 5.28), (1.5, 5.28), (1.56, 5.5), (2.18, 5.54), (2.24, 5.76), (4.9, 5.8)],
    [(-4.9, 6.27), (-3.99, 6.27), (-3.6, 6.74), (-3.18, 7.25), (-2.92, 7.87), (-2.64, 8.31), (-2.3, 8.71), (-1.99, 9.01), (-1.78, 9.45), (4.9, 9.36)],
    [(-4.9, 9.2), (-2.6, 9.2), (-2.43, 8.76), (-0.87, 8.6), (-0.45, 8.36), (1.16, 8.4), (2.5, 8.26), (2.84, 7.75), (3.29, 7.75), (3.4, 7.52), (4.9, 7.5)],
)
# vani nel paramento: (u0, u1, z0, z1)
VANI = (
    [(-3.62, -3.3, 3.25, 3.5)],
    [(-0.45, 0.47, 0.0, 2.28), (-0.3, 0.48, 4.44, 5.1)],
    [(0.06, 0.28, 5.4, 6.25)],
    [(-0.3, 0.0, 6.0, 7.35), (-3.65, -3.35, 5.2, 6.07), (0.0, 0.22, 4.8, 5.08), (3.14, 3.34, 3.0, 3.22)],
)
# i conci bruni al piede e agli spigoli, per facciata: (u0, u1, z0, z1) a gradoni verso l'alto
ZONE = (
    [(-4.9, -3.2, 0.0, 3.8), (-1.1, 0.5, 0.9, 2.5), (3.7, 4.9, 0.0, 1.6)],
    [(-4.9, -3.6, 0.0, 2.2), (3.2, 4.9, 0.0, 3.0)],
    [(-4.9, -2.2, 0.0, 4.5), (3.5, 4.9, 0.0, 3.0)],
    [(-4.9, -3.0, 0.0, 3.6), (3.3, 4.9, 0.0, 2.1), (0.4, 1.7, 0.6, 1.4)],
)

# il pietrame a facce aperte ha un materiale suo, se no kit.build ne gira il verso a caso
PELLE = m.SE + "_pelle"
kit.COLORS[PELLE], kit.TILE[PELLE] = kit.COLORS[m.SE], 2.0
# l'ombra dentro il corridoio
OMBRA = m.BU + "_ombra"
kit.COLORS[OMBRA], kit.TILE[OMBRA] = (0.20, 0.16, 0.11), 2.0
# l'erba della sala
ERBA = m.VI


def spezzata(p, u):
    for (a, za), (b, zb) in zip(p, p[1:]):
        if u <= b:
            return za + (zb - za) * max(0.0, u - a) / max(b - a, 1e-6)
    return p[-1][1]


def profilo(k, u):
    return spezzata(PROFILI[k], u)


def colonna(mat, a, b, z0, za, zb=None, lontano=None):
    """un tratto di paramento fra u = a..b: fuori a scarpa, dentro a piombo sul filo RI, agli spigoli tagliato a 45 gradi."""
    zb = za if zb is None else zb
    a = -9.0 if a <= -H + 0.002 else a        # le colonne di spigolo arrivano sempre fino al taglio a 45 gradi
    b = 9.0 if b >= H - 0.002 else b
    v = []
    for zz in ((z0, z0), (za, zb)):
        for u, z, dentro in ((a, zz[0], True), (b, zz[1], True), (b, zz[1], False), (a, zz[0], False)):
            fuori = -S * z                      # anche sotto terra: un piano solo, se no agli spigoli resta una fessura
            d = (min(-(H - RI), fuori - 0.2) if lontano is None else lontano) if dentro else fuori
            lim = H + d
            v.append(kit.P(max(-lim, min(lim, u)), z, d))
    kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def P(x, z, y):
    """coordinate di pianta (dal centro) nel riferimento della facciata di sud-ovest."""
    return kit.P(x, z, y - H)


def blocco(mat, x0, x1, y0, y1, z0, cima, passo=0.45, caso=None, denti=0.0):
    """muro interno: un parallelepipedo in pianta, con la cima che segue cima(t) lungo il lato lungo (t = x o y)."""
    lungo_x = (x1 - x0) >= (y1 - y0)
    a, b = (x0, x1) if lungo_x else (y0, y1)
    n = max(1, int(round((b - a) / passo))) if callable(cima) else 1
    for i in range(n):
        p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
        if callable(cima):
            sc = caso.uniform(-denti, denti) if caso and denti else 0.0
            zp, zq = cima(p + 0.001) + sc, cima(q - 0.001) + sc
        else:
            zp = zq = cima
        if max(zp, zq) <= z0 + 0.02:
            continue
        xa, xb, ya, yb = (p, q, y0, y1) if lungo_x else (x0, x1, p, q)
        alti = (zp, zq, zq, zp) if lungo_x else (zp, zp, zq, zq)
        v = [P(x, z0, y) for x, y in ((xa, ya), (xb, ya), (xb, yb), (xa, yb))]
        v += [P(x, z, y) for (x, y), z in zip(((xa, ya), (xb, ya), (xb, yb), (xa, yb)), alti)]
        kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def sasso(mat, x, z, d, r, caso, schiaccia=0.7):
    """pietra rotta irregolare."""
    n = 5
    giro = caso.uniform(0, 1.3)
    anelli = []
    for f, h in ((1.0, -0.4), (0.9, 0.25), (0.45, 0.62)):
        anelli += [kit.P(x + r * f * caso.uniform(0.75, 1.2) * math.cos(giro + 6.283 * i / n), z + r * h * schiaccia * caso.uniform(0.7, 1.3),
                         d + r * f * caso.uniform(0.75, 1.2) * math.sin(giro + 6.283 * i / n)) for i in range(n)]
    kit.add(mat, anelli, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(2) for i in range(n)]
            + [list(range(2 * n, 3 * n)), list(range(n))[::-1]])


def macerie(caso, x0, x1, y0, y1, cima, quante, grandi=0.2):
    """il nucleo del muro rimasto in cima: pietre di ogni misura, non una tagliata netta."""
    lungo_x = (x1 - x0) >= (y1 - y0)
    for _ in range(quante):
        x, y = caso.uniform(x0 + 0.1, x1 - 0.1), caso.uniform(y0 + 0.1, y1 - 0.1)
        z = cima(x if lungo_x else y) if callable(cima) else cima
        r = caso.uniform(0.06, grandi)
        sasso(caso.choice((m.SE, m.SE, m.PC, m.PI)), x, z - r * 0.15, y - H, r, caso, caso.uniform(0.5, 0.95))


def muro(k):
    """il paramento di fuori di una facciata."""
    caso = random.Random(SEME + 13 * k)
    liscio = k in (0, 1)                        # a sud-ovest e sud-est conci a corsi, a nord pietrame
    mat = m.PO if liscio else m.SE
    tagli, u = [], -H
    while u < H:
        tagli.append(round(u, 3))
        u += caso.uniform(0.22, 0.5)
    tagli = sorted(set(tagli) | {H} | {q for v in VANI[k] for q in v[:2]} | {p[0] for p in PROFILI[k] if abs(p[0]) < H})
    tagli = [x for i, x in enumerate(tagli) if i == 0 or x - tagli[i - 1] > 0.02]
    tagli[-1] = H
    for a, b in zip(tagli, tagli[1:]):
        u = (a + b) / 2
        za, zb = profilo(k, a + 0.004), profilo(k, b - 0.004)
        if -H + 0.6 < u < H - 0.6:
            if liscio and abs(zb - za) > 0.08:  # la rottura segue i corsi: gradini
                za = zb = round((za + zb) / 2 / 0.27) * 0.27 + caso.uniform(-0.03, 0.03)
            else:
                sc = caso.uniform(-0.09, 0.07)
                za, zb = za + sc, zb + sc + caso.uniform(-0.05, 0.05)
        z = FONDO
        for z0, z1 in sorted((v[2], v[3]) for v in VANI[k] if v[0] - 0.01 < u < v[1] + 0.01):
            if z0 > z:
                colonna(mat, a, b, z, min(z0, za), min(z0, zb))
            z = z1
        if min(za, zb) > z + 0.03:
            taglio = {0: 2.7, 1: 1.3}.get(k)
            if taglio and -3.4 < u < 3.6 and z < 0 and min(za, zb) > taglio + 0.8:     # in basso i conci sono mangiati dal mare
                t = taglio + 0.55 * math.sin(u * 1.7 + k) + caso.uniform(-0.35, 0.35)
                colonna(m.SE, a, b, z, t)
                z = t
            colonna(mat, a, b, z, za, zb)
        if abs(u) < RI - 0.1:                   # pietre rotte sulla cima
            for _ in range(5 if abs(zb - za) > 0.02 or (k == 0 and u < -0.9) else 2):
                r = caso.uniform(0.05, 0.17)
                zz = min(za, zb)
                sasso(caso.choice((m.SE, m.PC, m.PI)), u + caso.uniform(-0.1, 0.1), zz - r * 0.2, caso.uniform(-(H - RI) + 0.12, -S * zz - 0.14), r, caso)
    for u0, u1, z0, z1 in VANI[k]:
        porta = k == 1 and z0 < 0.1
        fondo = -(H - RI) + 0.02 if k == 3 and z0 == 6.0 else -S * z0 - (0.34 if porta else 0.22)
        box(m.LE if porta else m.BU, u0 - 0.02, u1 + 0.02, z0 - 0.02, z1 + 0.02, fondo - 0.05, fondo)
        if z1 - z0 > 0.5:
            box(m.CI, u0 - 0.12, u1 + 0.12, z1, z1 + 0.2, -S * z1 - 0.3, -S * z1 + 0.015)
            box(m.CI, u0 - 0.08, u1 + 0.08, z0 - 0.13, z0, -S * max(z0, 0) - 0.4, -S * max(z0, 0) + 0.04)


def corridoio(caso):
    """il corridoio dentro i muri: la galleria con l'arco a sud-ovest, la scala che sale a sud-est."""
    x0, x1 = SALA[0], SALA[1]
    y0c, y1c = CSO
    r, c = (y1c - y0c) / 2, (y0c + y1c) / 2
    # la cima del nucleo di sud-ovest: scende dallo spigolo ovest fino alla bocca
    cima_so = lambda x: spezzata([(-4.0, 6.9), (-3.0, 6.6), (-2.0, 6.35), (-1.2, 6.05), (BOCCA, 5.86)], x)
    blocco(m.PO, -RI, BOCCA, SALA[3], y0c, FONDO, cima_so, caso=caso, denti=0.07)       # il muro verso la sala
    blocco(m.PO, -RI, BOCCA, y0c, RI, FONDO, PAV)                                       # sotto la soglia
    fondo = BOCCA - 1.8
    blocco(m.PO, -RI, fondo, y0c, RI, PAV, cima_so, caso=caso)                          # oltre il buio
    # la volta: una sezione (y, z) tirata lungo x, piena dall'arco fino alla cima
    curva = [(c - r * math.cos(math.pi * i / 14), IMPOSTA + r * math.sin(math.pi * i / 14)) for i in range(15)]

    def prisma(mat, xa, xb, sez):
        n = len(sez)
        kit.add(mat, [P(x, z, y) for x in (xa, xb) for y, z in sez],
                [list(range(n)), list(range(n, 2 * n))[::-1]] + [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)])
    prisma(m.PO, fondo, BOCCA - 0.01, curva + [(y1c, cima_so(BOCCA) - 0.05), (y0c, cima_so(BOCCA) - 0.05)])
    # dentro è in ombra: sempre più scuro andando in là
    sotto = [(y, z - 0.015) for y, z in curva]
    prisma(OMBRA, fondo + 0.05, BOCCA - 0.14, sotto + [(y, z + 0.012) for y, z in curva[::-1]])
    for ya in (y0c, y1c - 0.015):
        blocco(OMBRA, fondo + 0.05, BOCCA - 0.14, ya, ya + 0.015, PAV, IMPOSTA)
    prisma(m.BU, fondo, fondo + 0.05, [(y0c, PAV), (y1c, PAV)] + curva[::-1])
    # l'arco: conci a cuneo sbrecciati, ognuno diverso, e attorno il pietrame rotto
    ri, t0 = r, 0.0
    while t0 < math.pi - 0.05:
        t1 = min(math.pi, t0 + caso.uniform(0.3, 0.45))
        if math.pi - t1 < 0.2:
            t1 = math.pi
        a0, a1 = t0 + 0.012, t1 - 0.012
        sez = [(c - q * math.cos(t), IMPOSTA + q * math.sin(t))
               for q, t in ((ri, a0), (ri + caso.uniform(0.19, 0.31), a0), (ri + caso.uniform(0.19, 0.31), a1), (ri, a1))]
        prisma(caso.choice((m.PO, m.PO, m.PI, m.PC)), BOCCA - 0.08, BOCCA + caso.uniform(0.0, 0.07), sez)
        t0 = t1
    for _ in range(45):
        t, q = caso.uniform(0.05, math.pi - 0.05), r + caso.uniform(0.28, 0.5)
        z = IMPOSTA + q * math.sin(t)
        if z < cima_so(BOCCA) + 0.1:
            sasso(caso.choice((m.SE, m.PC, m.PI)), BOCCA - 0.06, z, c - q * math.cos(t) - H, caso.uniform(0.06, 0.12), caso)
    z = PAV
    while z < IMPOSTA - 0.05:
        alto = min(0.3, IMPOSTA - z)
        for ya, yb in ((y0c - 0.27, y0c), (y1c, y1c + 0.001)):
            if yb - ya > 0.01:
                blocco(m.PI if int(z * 10) % 2 else m.CI, BOCCA - 0.06, BOCCA + 0.035, ya + caso.uniform(0, 0.08), yb, z + 0.012, z + alto - 0.012)
        z += alto
    macerie(caso, -RI, BOCCA - 0.15, SALA[3], RI, cima_so, 70, 0.17)
    # il muro fra il corridoio e la sala, a destra della bocca: basso, ci sta sopra la ringhiera
    cima_in = lambda x: spezzata([(BOCCA, 5.3), (0.4, 5.12), (CSE[0], 5.2)], x)
    blocco(m.PO, BOCCA, CSE[0], SALA[3], y0c, FONDO, cima_in, caso=caso, denti=0.09)
    macerie(caso, BOCCA, CSE[0], SALA[3], y0c, cima_in, 45, 0.16)
    for xa, za in ((0.8, 3.5), (1.7, 3.4)):                                             # i due finestrini sotto la ringhiera
        blocco(m.BU, xa, xa + 0.5, y0c - 0.02, y0c + 0.012, za, za + 0.55)
        blocco(m.CI, xa - 0.18, xa + 0.68, y0c - 0.02, y0c + 0.09, za + 0.55, za + 0.74)
        for dx in (-0.14, 0.5):
            blocco(m.PI, xa + dx, xa + dx + 0.14, y0c - 0.02, y0c + 0.05, za, za + 0.55)
    blocco(m.PI, 1.42, 1.52, y0c - 0.02, y0c + 0.08, 3.6, 5.1)
    # il pavimento del corridoio e la scala che sale verso nord-est
    blocco(m.LA, BOCCA, CSE[0], y0c, RI, FONDO, PAV - 0.02)
    blocco(m.LA, CSE[0], CSE[1], y0c, RI, FONDO, PAV - 0.02)
    gradini = 13
    for i in range(gradini):
        ya = y0c - (i + 1) * (y0c + RI) / gradini
        yb = y0c - i * (y0c + RI) / gradini
        blocco(m.CI if i % 2 else m.PI, CSE[0], CSE[1], ya, yb, FONDO, PAV + (i + 1) * 0.115)


def sala(caso):
    x0, x1, y0, y1 = SALA
    blocco(m.LA, x0 - 0.05, x1 + 0.05, y0 - 0.05, y1 + 0.05, FONDO, ZF)
    # muro di nord-est: alto, con l'impronta della volta crollata
    cima_ne = lambda x: profilo(2, -x) - 0.12
    blocco(m.PO, -RI, CSE[0], -RI, y0, FONDO, cima_ne, caso=caso, denti=0.07)
    macerie(caso, -RI, CSE[0], -RI, y0, cima_ne, 110, 0.22)
    xc, rx, imp, chiave = (x0 + x1) / 2, (x1 - x0) / 2 - 0.05, 7.1, 9.0
    arco = [(xc - rx * math.cos(math.pi * i / 18), imp + (chiave - imp) * math.sin(math.pi * i / 18)) for i in range(19)]
    punti = [(xc - rx, ZF + 0.02), (xc + rx, ZF + 0.02)] + arco[::-1]
    kit.add(PELLE, [P(x, z, y0 + 0.02) for x, z in punti], [list(range(len(punti)))])
    for x, z in arco:                                                                   # le reni della volta, rimaste in fuori
        for _ in range(3):
            sasso(caso.choice((m.SE, m.PC, m.PI)), x + caso.uniform(-0.12, 0.12), z + caso.uniform(-0.02, 0.2), y0 + 0.05 - H,
                  caso.uniform(0.11, 0.2), caso, 0.9)
    for i in range(70):                                                                 # il pietrame a vista nella lunetta
        x, z = caso.uniform(x0 + 0.3, x1 - 0.3), caso.uniform(ZF + 0.3, 8.4)
        sasso(caso.choice((m.SE, m.PC)), x, z, y0 - 0.02 - H, caso.uniform(0.07, 0.13), caso)
    # muro di nord-ovest: due spalle e in mezzo la strombatura della feritoia
    cima_no = lambda y: profilo(3, y) - 0.14
    blocco(m.PO, -RI, -2.26, y0, VANO[0], FONDO, cima_no, caso=caso, denti=0.06)
    blocco(m.PO, -RI, x0, VANO[1], y1, FONDO, cima_no, caso=caso, denti=0.08)
    blocco(m.PO, -RI, x0, VANO[0], VANO[1], FONDO, ZF)
    blocco(m.PO, -RI, -2.26, VANO[0], VANO[1], 7.55, profilo(3, -0.3) - 0.14)                 # l'architrave e il muro sopra
    macerie(caso, -RI, -2.3, y0, VANO[0], cima_no, 50, 0.2)
    macerie(caso, -RI, x0 - 0.05, VANO[1], y1, cima_no, 55, 0.2)
    blocco(m.CI, -2.6, -2.22, VANO[0] - 0.1, VANO[1] + 0.1, 7.45, 7.62)
    # muro di sud-est verso la sala: sale a gradini verso nord, con la porta ad arco sul corridoio
    cima_se = lambda y: spezzata([(y0, 7.8), (-2.0, 7.75), (-1.3, 7.1), (-0.5, 6.4), (0.4, 5.8), (1.0, 5.45), (y1, 5.3)], y)
    porta = (-2.78, -2.06)
    rp, cp, ip = (porta[1] - porta[0]) / 2, sum(porta) / 2, 6.85
    xa, xb = x1, CSE[0]
    blocco(m.PO, xa, xb, y0, porta[0], FONDO, cima_se(y0))
    blocco(m.PO, xa, xb, porta[0], porta[1], FONDO, ZF)
    curva = [(cp - rp * math.cos(math.pi * i / 10), ip + rp * math.sin(math.pi * i / 10)) for i in range(11)]
    sez = curva + [(porta[1], 7.72), (porta[0], 7.72)]
    n = len(sez)
    kit.add(m.PO, [P(x, z, y) for x in (xa, xb) for y, z in sez],
            [list(range(n)), list(range(n, 2 * n))[::-1]] + [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)])
    for i in range(7):
        t0, t1 = math.pi * i / 7 + 0.02, math.pi * (i + 1) / 7 - 0.02
        s4 = [(cp - q * math.cos(t), ip + q * math.sin(t)) for q, t in ((rp, t0), (rp + 0.2, t0), (rp + 0.2, t1), (rp, t1))]
        kit.add(m.CI if i % 2 else m.PI, [P(x, z, y) for x in (xa - 0.04, xa + 0.02) for y, z in s4],
                [[0, 1, 2, 3], [7, 6, 5, 4]] + [[i, 4 + i, 4 + (i + 1) % 4, (i + 1) % 4] for i in range(4)])
    blocco(m.PO, xa, xb, porta[1], y1, FONDO, cima_se, passo=0.3, caso=caso, denti=0.06)
    macerie(caso, xa, xb, porta[1], y1, cima_se, 70, 0.15)
    for faccia in ((x0, x0 + 0.02, VANO[1], y1, cima_no), (x1 - 0.02, x1, porta[1], y1, cima_se), (x1 - 0.02, x1, y0, porta[0], None)):
        fx0, fx1, fy0, fy1, cima = faccia
        for _ in range(30 if cima else 0):                                              # l'orlo rotto in cima, anche sulla faccia
            y = caso.uniform(fy0 + 0.1, fy1 - 0.1)
            sasso(caso.choice((m.SE, m.PC, m.PI)), (fx0 + fx1) / 2, cima(y) - caso.uniform(0.05, 0.4), y - H, caso.uniform(0.07, 0.16), caso)
    for _ in range(120):
        x = caso.uniform(x0, x1)
        sasso(caso.choice((m.SE, m.PC, m.PI)), x, cima_ne(x) - caso.uniform(0.0, 0.5), y0 - H, caso.uniform(0.07, 0.2), caso)
    # la botola in mezzo, l'erba e le pietre
    blocco(m.FE, -0.68, 0.7, -0.85, 0.6, ZF, ZF + 0.08)
    blocco(m.BU, -0.58, 0.6, -0.75, 0.5, ZF + 0.08, ZF + 0.085)
    for _ in range(90):
        x, y = caso.uniform(x0 + 0.15, x1 - 0.15), caso.uniform(y0 + 0.15, y1 - 0.15)
        if -0.85 < x < 0.85 and -1.0 < y < 0.75:
            continue
        if x < 0.8 or caso.random() < 0.3:
            tc.cespo(m, x, y - H, caso.uniform(0.12, 0.34), caso.uniform(0.06, 0.2), SEME + 900 + _, foglie=14, z0=ZF)
        else:
            sasso(caso.choice((m.SE, m.PC)), x, ZF, y - H, caso.uniform(0.07, 0.18), caso)


def rappezzi(k):
    """i conci bruni rifatti al piede e agli spigoli: chiazze a gradoni, non rettangoli."""
    caso = random.Random(SEME + 200 + k)
    for x0, x1, z0, z1 in ZONE[k]:
        z = z0
        while z < z1 - 0.1:
            f = (z - z0) / (z1 - z0)
            a0, b0 = x0, x1
            if x0 < -4.5:
                b0 = x1 - (x1 - x0) * 0.6 * f + caso.uniform(-0.25, 0.25)
            elif x1 > 4.5:
                a0 = x0 + (x1 - x0) * 0.6 * f + caso.uniform(-0.25, 0.25)
            else:
                a0, b0 = x0 + caso.uniform(0, 0.4), x1 - caso.uniform(0, 0.4)
            u = a0
            while u < b0 - 0.15:
                w = min(caso.uniform(0.3, 0.6), b0 - u)
                lim = H - S * (z + 0.26)
                a, b = max(-lim, u + 0.012), min(lim, u + w - 0.012)
                alto = min(profilo(k, a), profilo(k, b)) - 0.1
                if b - a > 0.14 and z + 0.25 < alto and not any(v[0] - b + a < a < v[1] and v[2] - 0.3 < z < v[3] for v in VANI[k]):
                    v = []
                    for zz in (z + 0.012, z + 0.252):
                        d = -S * zz
                        v += [kit.P(a, zz, d - 0.05), kit.P(b, zz, d - 0.05), kit.P(b, zz, d + 0.02), kit.P(a, zz, d + 0.02)]
                    kit.add(m.PE if caso.random() < 0.8 else m.PR, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
                u += w
            z += 0.265


def superficie(k):
    """l'intonaco caduto, i conci chiari rimasti agli spigoli del pietrame, le pietre in fuori."""
    caso = random.Random(SEME + 300 + k)
    libero = lambda u, z, ru, rz: z + rz < profilo(k, u) - 0.25 and abs(u) + ru < H - S * z - 0.1 \
        and not any(v[0] - ru < u < v[1] + ru and v[2] - rz < z < v[3] + rz for v in VANI[k])
    for i in range({0: 5, 1: 3, 2: 8, 3: 10}[k]):                  # chiazze irregolari
        u, z = caso.uniform(-H + 1.0, H - 1.0), caso.uniform(0.3, 7.5 if k > 1 else 4.6)
        ru, rz = caso.uniform(0.25, 0.85), caso.uniform(0.18, 0.55)
        if not libero(u, z, ru, rz):
            continue
        punti = [(u + ru * caso.uniform(0.5, 1.15) * math.cos(6.283 * j / 11), z + rz * caso.uniform(0.5, 1.15) * math.sin(6.283 * j / 11)) for j in range(11)]
        q = 0.004 + 0.0004 * i
        kit.add((PELLE if i % 3 else m.PC) if k < 2 else (m.PI if i % 2 else m.PN), [kit.P(a, b, -S * b + q) for a, b in punti], [list(range(11))])
    if k >= 2:                                                        # conci squadrati agli spigoli e in alto
        for _ in range(170):
            if caso.random() < 0.65:
                u = caso.choice((-1, 1)) * caso.uniform(3.2, 4.6)
            else:
                u = caso.uniform(-4.0, 4.0)
            z = round(caso.uniform(3.0, 9.2) / 0.27) * 0.27
            w = caso.uniform(0.2, 0.45)
            if libero(u, z + 0.12, w / 2, 0.14):
                pts = [(u - w / 2, z), (u + w / 2, z), (u + w / 2, z + 0.24), (u - w / 2, z + 0.24)]
                kit.add(m.PI if caso.random() < 0.6 else m.PO, [kit.P(a, b, -S * b + q) for q in (-0.02, 0.022) for a, b in pts],
                        [[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
    fatte = 0
    while fatte < {0: 90, 1: 45, 2: 130, 3: 180}[k]:                 # pietre sporgenti
        u, z = caso.uniform(-H + 0.4, H - 0.4), caso.uniform(0.1, 9.4)
        r = caso.uniform(0.04, 0.11)
        if not libero(u, z, r, r):
            continue
        fatte += 1
        n, giro = 5, caso.uniform(0, 1.2)
        punti = [(r * caso.uniform(0.8, 1.25) * math.cos(giro + 6.283 * j / n), r * 0.65 * caso.uniform(0.8, 1.25) * math.sin(giro + 6.283 * j / n)) for j in range(n)]
        sp = caso.uniform(0.01, 0.035)
        v = [kit.P(u + a * f, z + b * f, -S * (z + b * f) + q) for f, q in ((1.0, -0.02), (0.65, sp)) for a, b in punti]
        mat = caso.choices((PELLE, m.PO, m.PI), (5, 2, 2) if k >= 2 else (1, 3, 1))[0]
        kit.add(mat, v, [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)] + [list(range(n, 2 * n))])


def ringhiera():
    """a elle sui muri bassi: tutto il lato di sud-ovest e mezzo lato di sud-est, come nelle foto dal drone."""
    giro = [(-1.35, 2.8, 5.22), (2.72, 2.8, 5.24), (2.72, -0.6, 6.42)]
    z0 = ZF + 0.08
    tratti = [((giro[0][0], giro[0][1]), (giro[1][0], giro[1][1])), ((giro[1][0], giro[1][1]), (2.55, -0.55))]
    tratti[0] = ((-1.35, 2.68), (2.5, 2.68))
    tratti[1] = ((2.5, 2.68), (2.5, -0.55))
    for (xa, ya), (xb, yb) in tratti:
        lungo = math.hypot(xb - xa, yb - ya)
        nx, ny = -(yb - ya) / lungo * 0.018, (xb - xa) / lungo * 0.018

        def sbarra(f, g, za, zb):
            a, b = (xa + (xb - xa) * f, ya + (yb - ya) * f), (xa + (xb - xa) * g, ya + (yb - ya) * g)
            base = [(a[0] - nx, a[1] - ny), (b[0] - nx, b[1] - ny), (b[0] + nx, b[1] + ny), (a[0] + nx, a[1] + ny)]
            kit.add(m.FE, [P(x, z, y) for z in (za, zb) for x, y in base],
                    [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [3, 2, 1, 0], [4, 5, 6, 7]])
        n = int(lungo / 0.16)
        for i in range(n + 1):
            f = i / n
            sbarra(max(0.0, f - 0.014 / lungo), min(1.0, f + 0.014 / lungo), z0, z0 + 1.05)
        sbarra(0.0, 1.0, z0 + 1.0, z0 + 1.06)
        sbarra(0.0, 1.0, z0 + 0.12, z0 + 0.17)


quadri = []


def intorno():
    caso = random.Random(SEME + 5)
    ter = tc.terreno(ID)

    def quota(x, d):
        p = kit.P(x, 0.0, d)
        return ter(p[0], -p[1])
    for i in range(70):                                         # pietre cadute e ciuffi secchi ai piedi
        k = caso.randrange(4)
        kit.frame[:] = quadri[k]
        x, d = caso.uniform(-H - 1.0, H + 1.0), caso.uniform(0.2, 2.2)
        if k == 1 and -1.0 < x < 1.2 and d < 1.4:
            continue
        z = quota(x, d)
        if i % 3 == 0:
            tc.masso(m.RO, x, d, z, caso.uniform(0.12, 0.36), SEME + i)
        elif k in (0, 3):
            tc.cespo(m, x, d, caso.uniform(0.2, 0.55), caso.uniform(0.18, 0.4), SEME + i, foglie=40, z0=z)
    kit.frame[:] = quadri[1]
    box(m.CE, 2.2, 8.4, -0.9, 0.05, 0.1, 1.2)                   # lo scivolo di cemento verso il mare


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    base = kit.frame[:]
    quadri[:] = [t for t, _ in quattro(0.0, 0.0, H, H)]
    for k in range(4):
        kit.frame[:] = quadri[k]
        muro(k)
        rappezzi(k)
        superficie(k)
    kit.frame[:] = quadri[0]
    caso = random.Random(SEME + 7)
    sala(caso)
    corridoio(caso)
    ringhiera()
    kit.frame[:] = base
    intorno()

    def urto():
        kit.frame[:] = base
        tc.tronco(m.PO, RI, -0.9, RI, PAV)
        for k in range(4):
            kit.frame[:] = quadri[k]
            tratto = 2 * H / 6
            for i in range(6):
                a, b = -H + tratto * i, -H + tratto * (i + 1)
                colonna(m.PO, a, b, -0.9, max(0.2, min(profilo(k, a), profilo(k, (a + b) / 2), profilo(k, b))))
        kit.frame[:] = quadri[0]
        blocco(m.PO, SALA[0], SALA[1], SALA[2], SALA[3], PAV, ZF)
        blocco(m.PO, -RI, RI, -RI, SALA[2], PAV, 8.6)
        blocco(m.PO, -RI, SALA[0], SALA[2], SALA[3], PAV, 7.4)
        blocco(m.PO, -RI, BOCCA, SALA[3], RI, PAV, 5.9)
        blocco(m.PO, SALA[1], CSE[0], -2.0, SALA[3], PAV, 5.4)
        blocco(m.PO, BOCCA, CSE[0], SALA[3], CSO[0], PAV, 5.1)
    tc.solo_urto(urto)
    kit.frame[:] = base


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    kit.FLAT_SHEETS = tuple(kit.FLAT_SHEETS) + (PELLE,)
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.55, True
    ob["lod1_fermi"] = ",".join((m.PO, m.SE, m.PI, m.PC, m.LA, m.BU, m.CI, m.PE))
    ob["lod1_via"] = ",".join((m.VF, m.VI, m.RO, m.PN, PELLE))
    if not bozza:
        base = kit.frame[:]
        kit.frame[:] = quadri[0]                                # anche da sopra la sala, davanti alla bocca e nel corridoio
        occhi = [P(x, z, y) for x, z, y in ((0.4, 5.0, 3.65), (1.5, 5.6, 3.65), (-1.2, 4.6, 3.65), (3.65, 5.8, 2.0), (3.65, 7.0, -1.5),
                                            (0.0, 7.5, 0.0), (-2.0, 7.0, -0.3), (1.5, 7.0, -1.5), (-1.0, 6.5, 1.8), (2.0, 9.0, 2.0),
                                            (0.5, 8.0, 3.7), (6.0, 9.0, 6.0))]
        kit.frame[:] = base
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-0.7, occhi=[tuple(v) for v in occhi]))
    scultura.collisioni_fine(ID + "_collisioni")
    scultura.vesti(ob, texture())
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    conci = lambda v, fuga, macchia: ("conci", 256, 8, 4, v, fuga, macchia)
    img = scultura.pietre_texture("trin_", SEME, {
        m.PO: conci(0.06, 0.88, 0.09), m.PE: conci(0.08, 0.84, 0.12), m.PI: conci(0.045, 0.90, 0.11), m.PN: rumore(0.16, 0.05),
        m.PC: rumore(0.18, 0.05), m.PR: conci(0.09, 0.82, 0.12), m.CI: rumore(0.10, 0.012), m.LA: rumore(0.14, 0.05),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.14, 0.02), m.FE: rumore(0.06, 0.0), m.VI: rumore(0.20, 0.05), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.12, 0.03), m.CE: rumore(0.08, 0.01)})
    img[m.SE] = pietrame(m.SE, 10, SEME, prefisso="trin_")
    img[PELLE] = img[m.SE]
    img[OMBRA] = scultura.pietre_texture("trin_", SEME, {OMBRA: rumore(0.12, 0.03)})[OMBRA]
    return img


if __name__ == "__main__":
    main()
