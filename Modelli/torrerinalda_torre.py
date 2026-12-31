"""
Torre Rinalda (Lecce, XVI sec.): il rudere di una torre quadrata sulla spiaggia. Restano il piede a scarpa e i muri rotti,
alti da 4,4 m (spigolo sud) a 11 m (spigolo nord), con la sala del primo piano scoperchiata, la ringhiera e il pilastro in fondo.

Facciata 0 = sud-ovest (finestra sbrecciata); 1 = sud-est (porticina); 2 = nord-est (il muro alto); 3 = nord-ovest (feritoie).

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
    "PO": (0.73, 0.61, 0.43), "PE": (0.72, 0.52, 0.25), "PI": (0.76, 0.68, 0.52), "PN": (0.57, 0.50, 0.37),
    "PC": (0.66, 0.57, 0.42), "PR": (0.70, 0.59, 0.42), "MO": (0.67, 0.58, 0.43), "SC": (0.62, 0.53, 0.38),
    "CI": (0.74, 0.65, 0.48), "SL": (0.60, 0.54, 0.42), "LA": (0.62, 0.55, 0.41), "SE": (0.67, 0.58, 0.42),
    "BU": (0.08, 0.07, 0.06), "LE": (0.35, 0.28, 0.20), "FE": (0.16, 0.15, 0.15), "VI": (0.36, 0.36, 0.18),
    "VF": (0.55, 0.51, 0.26), "RO": (0.62, 0.56, 0.45), "CE": (0.66, 0.62, 0.55), "BI": (0.74, 0.67, 0.52),
})

H = 5.52            # mezzo lato al piede
S = 0.07            # quanto rientra ogni metro di muro
T = 1.70            # spessore dei muri
ZF = 4.40           # pavimento del primo piano
RIALZO = 6.1        # le macerie di volta rimaste, con la ringhiera sopra
FONDO = -0.9
SEME = 1568

# il passaggio a volta corre DENTRO il muro di sud-ovest, parallelo alla facciata: si vede la sezione dove il muro è crollato
PX, PL = -0.3, 1.2          # bocca (guarda verso destra, cioè verso sud-est) e lunghezza modellata verso sinistra
PD0, PD1 = -1.25, -0.4      # da dove a dove occupa lo spessore del muro
PZ, PZ1 = 4.55, 5.9         # soglia e chiave della volta
# profilo della cima di ogni faccia: (u, z), u da sinistra a destra guardando la faccia; letto dalle foto
PROFILI = (
    [(-5.6, 8.15), (-3.5, 8.25), (-2.7, 7.2), (-1.2, 6.25), (PX, 6.12), (PX + 0.02, 4.55), (0.8, 4.55), (1.6, 4.5), (5.6, 4.35)],
    [(-5.6, 4.35), (-4.0, 4.6), (-3.0, 5.4), (-1.0, 5.8), (0.8, 6.3), (2.0, 6.85), (5.6, 6.9)],
    [(-5.6, 6.9), (-4.2, 7.3), (-3.5, 8.3), (-2.2, 10.9), (0.0, 11.6), (1.9, 11.55), (3.3, 11.2), (5.6, 11.0)],
    [(-5.6, 11.0), (-4.4, 10.8), (-0.4, 9.5), (2.8, 8.6), (5.6, 8.15)],
)
# vani: (u0, u1, z0, z1)
VANI = ([], [(-0.3, 0.55, 0.0, 2.5)], [], [(0.5, 0.72, 6.5, 7.9), (-3.0, -2.8, 6.0, 6.8)])

# il pietrame a facce aperte ha un materiale suo, se no kit.build ne gira il verso a caso
PELLE = m.SE + "_pelle"
kit.COLORS[PELLE], kit.TILE[PELLE] = kit.COLORS[m.SE], 2.0


# l'ombra dentro il passaggio
OMBRA = m.BU + "_ombra"
kit.COLORS[OMBRA], kit.TILE[OMBRA] = (0.22, 0.17, 0.11), 2.0


def profilo(k, u):
    p = PROFILI[k]
    for (a, za), (b, zb) in zip(p, p[1:]):
        if u <= b:
            return za + (zb - za) * max(0.0, u - a) / (b - a)
    return p[-1][1]


def colonna(mat, a, b, z0, z1, vicino=None, lontano=None):
    """un tratto di muro fra u = a..b: fuori a scarpa, dentro a piombo, agli spigoli tagliato a 45 gradi."""
    v = []
    for z in (z0, z1):
        fuori, dentro = -S * max(z, 0.0), -T
        lf, ld = H + fuori, H - T
        cl = lambda x, lim: max(-lim, min(lim, x))
        dentro = min(dentro, fuori - 0.25)
        if lontano is not None:
            dentro = lontano
        if vicino is not None:
            fuori = vicino
        v += [kit.P(cl(a, ld), z, dentro), kit.P(cl(b, ld), z, dentro), kit.P(cl(b, lf), z, fuori), kit.P(cl(a, lf), z, fuori)]
    # le colonne di spigolo arrivano fino al taglio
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


def arco(d):
    """la volta del passaggio, a tutto sesto, vista in sezione (d = profondita' nel muro)."""
    c, r = (PD0 + PD1) / 2, (PD1 - PD0) / 2
    return PZ1 - r + math.sqrt(max(0.0, r * r - (d - c) ** 2))


def muro(k):
    caso = random.Random(SEME + 13 * k)
    passo = 0.31
    n = int(math.ceil(2 * H / passo))
    tagli = sorted({round(-H + 2 * H * i / n, 3) for i in range(n + 1)} | {q for v in VANI[k] for q in v[:2]})
    if k == 0:                                                  # il tratto col passaggio si fa a parte
        tagli = sorted({q for q in tagli if not PX - PL < q < PX} | {PX - PL, PX})
    tagli = [x for i, x in enumerate(tagli) if i == 0 or x - tagli[i - 1] > 0.02]
    for a, b in zip(tagli, tagli[1:]):
        u = (a + b) / 2
        cima = profilo(k, u)
        if k == 0 and PX - PL < u < PX:
            continue
        if -H + 0.5 < u < H - 0.5:
            cima = round((cima + caso.uniform(-0.14, 0.12)) / 0.25) * 0.25      # corsi rotti a gradini
            if k == 0 and -0.9 < u < 1.0:
                cima = profilo(k, u)                                    # accanto al passaggio niente denti
        fori = sorted((v[2], v[3]) for v in VANI[k] if v[0] - 0.01 < u < v[1] + 0.01)
        z = FONDO
        mat = m.SE if k == 3 else m.PO                             # a nord-ovest è pietrame grezzo; una tinta per muro, se no fa le righe
        for z0, z1 in fori:
            if z0 > z:
                colonna(mat, a, b, z, min(z0, cima))
            z = z1
        if cima > z + 0.05:
            if k != 3 and cima > ZF + 0.3 and not (k == 0 and -0.9 < u < 1.0):
                colonna(mat, a, b, z, max(z, cima - 0.9))
                colonna(m.PC, a, b, max(z, cima - 0.9), cima)
            else:
                colonna(mat, a, b, z, cima)
        # la cima: pietre del riempimento rimaste sopra
        if a > -H + T * 0.6 and b < H - T * 0.6:
            for _ in range(3):
                d = caso.uniform(-T + 0.2, -S * cima - 0.2)
                sasso(caso.choice((m.SE, m.PC, m.PI)), u + caso.uniform(-0.15, 0.15), cima - 0.02, d, caso.uniform(0.08, 0.22), caso)
    if k == 0:
        passaggio(caso)
    for u0, u1, z0, z1 in VANI[k]:                              # fondo scuro e architrave
        f = -S * z0 - 0.13                                      # quasi a filo: di sbieco si devono vedere
        box(m.BU, u0 - 0.02, u1 + 0.02, z0 - 0.02, z1 + 0.02, f - 0.05, f)
        box(m.CI, u0 - 0.12, u1 + 0.12, z1, z1 + 0.22, -S * z1 - 0.35, -S * z1 + 0.02)
        box(m.PE if z0 < 0.1 else m.CI, u0 - 0.06, u1 + 0.06, z0 - 0.15, z0, -S * max(z0, 0) - 0.5, -S * max(z0, 0) + 0.06)


def passaggio(caso):
    """il muro col passaggio dentro: pelle davanti e nucleo dietro interi, in mezzo la galleria con la volta."""
    a, b, alto = PX - PL, PX, profilo(0, PX - PL / 2)
    colonna(m.PO, a, b, FONDO, PZ)
    colonna(m.PO, a, b, PZ, alto, lontano=PD1)                  # il paramento di facciata
    colonna(m.PO, a, b, PZ, alto, vicino=PD0)                   # il muro verso la sala
    def prisma_x(mat, x0, x1, sezione):
        """una sezione (d, z) tirata lungo il muro."""
        n = len(sezione)
        kit.add(mat, [kit.P(x, z, d) for x in (x0, x1) for d, z in sezione],
                [list(range(n)), list(range(n, 2 * n))[::-1]] + [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)])
    curva = [(PD0 + (PD1 - PD0) * i / 14, arco(PD0 + (PD1 - PD0) * i / 14)) for i in range(15)]
    prisma_x(m.PO, a, b - 0.01, curva + [(PD1, alto - 0.02), (PD0, alto - 0.02)])                     # la volta
    dentro = [(d, z - 0.02) for d, z in curva]
    prisma_x(OMBRA, b - 0.9, b - 0.28, dentro + [(d, z) for d, z in curva[::-1]])                     # dentro è in ombra
    for d0, d1 in ((PD0, PD0 + 0.02), (PD1 - 0.02, PD1)):
        box(OMBRA, b - 0.9, b - 0.28, PZ, arco(PD0), d0, d1)
    box(OMBRA, b - 0.9, b - 0.5, PZ, PZ + 0.02, PD0, PD1)
    prisma_x(m.BU, b - 0.95, b - 0.9, [(PD0, PZ), (PD1, PZ)] + curva[::-1])                           # il buio in fondo
    c, r = (PD0 + PD1) / 2, (PD1 - PD0) / 2
    imposta = PZ1 - r
    for i in range(9):                                          # le pietre della volta, sulla bocca
        t = math.pi * (i + 0.5) / 9
        sasso(caso.choice((m.PO, m.SE, m.SE)), PX + 0.07, imposta + (r + 0.1) * math.sin(t), c - (r + 0.1) * math.cos(t), caso.uniform(0.12, 0.16), caso, 1.0)
    for za, zb in ((PZ, PZ + 0.45), (PZ + 0.47, imposta)):      # lo stipite di conci, verso la facciata
        box(m.PO, PX, PX + 0.06, za, zb, PD1, PD1 + 0.2)
    for za, zb in ((PZ, 5.35),):                                # quel che resta del muro oltre lo stipite interno
        box(m.PC, PX, PX + 0.45, za, zb, -T, PD0)
    for _ in range(14):                                         # macerie sulla rottura
        sasso(caso.choice((m.SE, m.PC, m.PO)), caso.uniform(PX + 0.5, PX + 1.2), 4.5, caso.uniform(-T + 0.15, -0.8), caso.uniform(0.06, 0.12), caso)


def rappezzi(k):
    """i conci gialli rifatti al piede e agli spigoli."""
    caso = random.Random(SEME + 200 + k)
    zone = [(-H, -H + 1.0, 0.0, 3.0), (H - 0.9, H, 0.0, 1.7)]
    if k == 0:
        zone += [(2.6, 4.6, 0.0, 0.75), (-4.6, -2.6, 0.9, 2.4)]
    for x0, x1, z0, z1 in zone:
        z = z0
        while z < z1 - 0.1:
            u = x0
            while u < x1 - 0.15:
                w = min(caso.uniform(0.35, 0.65), x1 - u)
                lim = H - S * (z + 0.24)
                a, b = max(-lim, u + 0.012), min(lim, u + w - 0.012)
                bordo = abs(a) > lim - 0.5 or abs(b) > lim - 0.5
                if b - a > 0.15 and (bordo or caso.random() < 0.8) and not any(v[0] - 0.2 < (a + b) / 2 < v[1] + 0.2 and v[2] - 0.3 < z < v[3] for v in VANI[k]):
                    v = []
                    for zz in (z + 0.012, z + 0.24):
                        d = -S * zz
                        v += [kit.P(a, zz, d - 0.05), kit.P(b, zz, d - 0.05), kit.P(b, zz, d + 0.022), kit.P(a, zz, d + 0.022)]
                    kit.add(m.PE if caso.random() < 0.85 else m.PR, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
                u += w
            z += 0.25


def erosione(k):
    """pietre sporgenti e buchi: tante sul lato nord-ovest, poche altrove."""
    caso = random.Random(SEME + 300 + k)
    quante = {0: 260, 1: 130, 2: 200, 3: 560}[k]
    fatte = 0
    while fatte < quante:
        u, z = caso.uniform(-H + 0.4, H - 0.4), caso.uniform(0.1, 11.3)
        if z > profilo(k, u) - 0.35 or abs(u) > H - S * z - 0.3 or any(v[0] - 0.3 < u < v[1] + 0.3 and v[2] - 0.3 < z < v[3] + 0.3 for v in VANI[k]):
            continue
        fatte += 1
        r = caso.uniform(0.07, 0.17) if k == 3 else caso.uniform(0.05, 0.12)
        n, giro = 5, caso.uniform(0, 1.2)
        punti = [(r * caso.uniform(0.8, 1.25) * math.cos(giro + 6.283 * j / n), r * 0.65 * caso.uniform(0.8, 1.25) * math.sin(giro + 6.283 * j / n)) for j in range(n)]
        sp = caso.uniform(0.012, 0.05)
        v = [kit.P(u + a * f, z + b * f, -S * (z + b * f) + q) for f, q in ((1.0, -0.02), (0.65, sp)) for a, b in punti]
        mat = caso.choices((PELLE, m.PO, m.PN, m.PI), (4, 3, 2 if k == 3 else 1, 2))[0]
        kit.add(mat, v, [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)] + [list(range(n, 2 * n))])
    for i in range({0: 16, 1: 8, 2: 6, 3: 4}[k]):              # scrostature grandi e irregolari
        u, z = caso.uniform(-H + 1.3, H - 1.3), caso.uniform(0.6, 7.0)
        ru, rz = caso.uniform(0.25, 0.8), caso.uniform(0.2, 0.55)
        if z + rz > profilo(k, u) - 0.4 or any(v[0] - ru < u < v[1] + ru and v[2] - rz < z < v[3] + rz for v in VANI[k]):
            continue
        punti = [(u + ru * caso.uniform(0.55, 1.15) * math.cos(6.283 * j / 9), z + rz * caso.uniform(0.55, 1.15) * math.sin(6.283 * j / 9)) for j in range(9)]
        q = 0.006 + 0.0007 * i
        kit.add(PELLE if i % 3 else m.PC, [kit.P(a, b, -S * b + q) for a, b in punti], [list(range(9))])
    for _ in range(14 if k != 2 else 6):                        # fori dei pali e scrostature
        u, z = caso.uniform(-H + 1.0, H - 1.0), caso.uniform(1.0, 8.0)
        if z < profilo(k, u) - 0.5:
            w, a = caso.uniform(0.06, 0.16), caso.uniform(0.05, 0.14)
            d = -S * (z + a / 2) + 0.012
            kit.add(m.PN, [kit.P(u - w, z, -S * z + 0.012), kit.P(u, z - a * 0.5, -S * (z - a * 0.5) + 0.012), kit.P(u + w, z + a * 0.3, d),
                           kit.P(u, z + a, -S * (z + a) + 0.012)], [[0, 1, 2, 3]])


def interno():
    """nel piano della facciata sud-ovest: d = 0 il filo del piede, il centro della torre a -H."""
    caso = random.Random(SEME + 7)
    box(m.LA, -H + T - 0.05, H - T + 0.05, FONDO, ZF, -2 * H + T - 0.05, -T + 0.05)
    for _ in range(150):                                        # macerie sul pavimento, più alte verso il fondo
        u, d = caso.uniform(-H + T, H - T), caso.uniform(-2 * H + T, -T)
        sasso(caso.choice((m.SE, m.PC, m.PN)), u, ZF, d, caso.uniform(0.12, 0.42 if d < -H else 0.28), caso)
    pianta = [(-H + T, -2 * H + T), (-H + T, -2.4), (-1.5, -2.45), (2.6, -2.85), (3.2, -5.0), (3.3, -2 * H + T)]   # il rialzo sotto la ringhiera
    n = len(pianta)
    kit.add(m.PC, [kit.P(x, z, d) for z in (ZF, RIALZO) for x, d in pianta],
            [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)] + [list(range(n))[::-1], list(range(n, 2 * n))])
    for (xa, da), (xb, db) in zip(pianta[1:5], pianta[2:]):     # il bordo è di pietre rotte, non un taglio netto
        for i in range(14):
            f = caso.random()
            sasso(caso.choice((m.SE, m.PC, m.PI)), xa + (xb - xa) * f, caso.uniform(ZF + 0.2, RIALZO - 0.15), da + (db - da) * f, caso.uniform(0.14, 0.32), caso)
    # il pilastro con la nicchia, verso il muro di nord-est
    for u0, u1, z0, z1, d0, d1 in ((-2.3, -1.6, 5.1, 8.6, -8.3, -7.1), (-0.5, 0.3, 5.1, 8.6, -8.3, -7.1), (-1.6, -0.5, 7.7, 8.6, -8.3, -7.1), (-1.6, -0.5, 5.1, 7.7, -8.3, -8.0)):
        box(m.PO, u0, u1, z0, z1, d0, d1)
    box(m.CI, -2.45, 0.45, 8.6, 8.8, -8.4, -7.0)
    for _ in range(12):
        sasso(m.SE, caso.uniform(-2.2, 0.2), 8.8, caso.uniform(-8.2, -7.2), caso.uniform(0.12, 0.25), caso)
    ringhiera()


def ringhiera():
    """sul bordo del rialzo, a tre lati: davanti e a destra come nelle foto, a sinistra per chiuderla."""
    z0 = RIALZO
    giro = [(-3.0, -6.9), (-3.0, -2.5), (-1.5, -2.6), (2.5, -3.0), (3.0, -4.9), (3.05, -7.0)]
    for (xa, da), (xb, db) in zip(giro, giro[1:]):
        lungo = math.hypot(xb - xa, db - da)
        nx, nd = -(db - da) / lungo * 0.02, (xb - xa) / lungo * 0.02

        def sbarra(f, g, za, zb):
            a, b = (xa + (xb - xa) * f, da + (db - da) * f), (xa + (xb - xa) * g, da + (db - da) * g)
            pianta = [(a[0] - nx, a[1] - nd), (b[0] - nx, b[1] - nd), (b[0] + nx, b[1] + nd), (a[0] + nx, a[1] + nd)]
            quattro_lati = [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [3, 2, 1, 0], [4, 5, 6, 7]]
            kit.add(m.FE, [kit.P(x, z, d) for z in (za, zb) for x, d in pianta], quattro_lati)
        n = int(lungo / 0.17)
        for i in range(n + 1):
            f = i / n
            sbarra(max(0.0, f - 0.015 / lungo), min(1.0, f + 0.015 / lungo), z0, z0 + 1.05)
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
        erosione(k)
    kit.frame[:] = quadri[0]
    interno()
    kit.frame[:] = base
    intorno()

    def urto():
        kit.frame[:] = base
        tc.tronco(m.PO, H + S * 0.9, -0.9, H - S * ZF, ZF)
        for k in range(4):
            kit.frame[:] = quadri[k]
            tratto = 2 * H / 5
            for i in range(5):
                a, b = -H + tratto * i, -H + tratto * (i + 1)
                colonna(m.PO, a, b, ZF, max(ZF + 0.1, min(profilo(k, a), profilo(k, (a + b) / 2), profilo(k, b))))
    tc.solo_urto(urto)
    kit.frame[:] = base


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    kit.FLAT_SHEETS = tuple(kit.FLAT_SHEETS) + (PELLE,)
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.55, True
    ob["lod1_fermi"] = ",".join((m.PO, m.PI, m.PC, m.LA, m.BU, m.CI, m.PE))
    ob["lod1_via"] = ",".join((m.VF, m.VI, m.RO, m.PN, PELLE))
    if not bozza:
        base = kit.frame[:]
        kit.frame[:] = quadri[0]                                # anche da davanti alla bocca del passaggio
        bocca = [kit.P(PX + q, z, d) for q, z, d in ((0.5, 5.0, -0.6), (0.8, 5.4, -1.0), (1.5, 5.2, 0.6), (3.0, 4.0, 3.0))]
        kit.frame[:] = base
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-0.7, occhi=[(0.0, 0.0, 7.0), (2.0, -1.0, 6.5), (-2.0, 1.0, 7.0)] + bocca))
    scultura.collisioni_fine(ID + "_collisioni")
    scultura.vesti(ob, texture())
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    conci = lambda v, fuga, macchia: ("conci", 256, 8, 4, v, fuga, macchia)
    img = scultura.pietre_texture("trin_", SEME, {
        m.PO: conci(0.055, 0.86, 0.13), m.PE: conci(0.08, 0.84, 0.12), m.PI: conci(0.045, 0.90, 0.11), m.PN: rumore(0.16, 0.05),
        m.PC: rumore(0.18, 0.05), m.PR: conci(0.09, 0.82, 0.12), m.CI: rumore(0.10, 0.012), m.LA: rumore(0.14, 0.05),
        m.BU: rumore(0.05, 0.0), m.FE: rumore(0.06, 0.0), m.VI: rumore(0.20, 0.05), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.12, 0.03), m.CE: rumore(0.08, 0.01)})
    img[m.SE] = pietrame(m.SE, 14, SEME, prefisso="trin_")
    img[PELLE] = img[m.SE]
    img[OMBRA] = scultura.pietre_texture("trin_", SEME, {OMBRA: rumore(0.12, 0.03)})[OMBRA]
    return img


if __name__ == "__main__":
    main()
