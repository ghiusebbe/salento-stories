"""
Torre Specchiolla (Casalabate, XVI sec.): torre quadrata in carparo dorato su una punta di scogli, con il piede a scarpa,
tre archi per lato retti da mensole (le caditoie), il cordone, il parapetto consumato e il casotto a gradini sul terrazzo.

Facciata 0 = lato mare (est) con la porta ad arco e la finestra ad arco sopra; 1 = nord (feritoia); 2 = ovest (finestra alta e
porticina); 3 = sud (finestrella quadrata).

    blender -b Modelli/torrespecchiolla_torre.blend --python Modelli/torrespecchiolla_torre.py [-- bozza]
    blender -b Modelli/torrespecchiolla_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/torrespecchiolla_torre/LEGGIMI.md.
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
from galatone_crocifisso import prisma  # noqa: E402
from kit import box  # noqa: E402

ID = "torrespecchiolla_torre"
m = tc.materiali("tspec_", {
    "PO": (0.68, 0.54, 0.35), "PE": (0.63, 0.49, 0.30), "PI": (0.74, 0.60, 0.39), "PN": (0.57, 0.48, 0.34),
    "PC": (0.68, 0.58, 0.41), "PR": (0.66, 0.52, 0.32), "MO": (0.69, 0.55, 0.35), "SC": (0.62, 0.49, 0.31),
    "CI": (0.73, 0.60, 0.39), "SL": (0.60, 0.52, 0.38), "LA": (0.64, 0.55, 0.39), "SE": (0.69, 0.57, 0.40),
    "BU": (0.08, 0.07, 0.06), "LE": (0.40, 0.34, 0.26), "FE": (0.25, 0.25, 0.26), "VI": (0.22, 0.28, 0.12),
    "VF": (0.40, 0.46, 0.20), "RO": (0.62, 0.56, 0.45), "CE": (0.66, 0.60, 0.50), "BI": (0.74, 0.67, 0.52),
    "SD": (0.55, 0.45, 0.30), "CO": (0.66, 0.54, 0.36), "VE": (0.35, 0.43, 0.18), "GH": (0.68, 0.60, 0.45),
    "TE": (0.58, 0.45, 0.30), "RS": (0.70, 0.55, 0.20), "RF": (0.78, 0.66, 0.24),
})

# Misure in metri, ricavate da tre foto insieme (vedi LEGGIMI).
H = 5.01            # mezzo lato all'altezza delle mensole
SCARPA = 0.44       # quanto il piede sporge oltre H
ZT = 6.85           # mensole
ZA = 9.14           # colmo degli archi
ZC = 9.59           # cordone
ZP = 11.28          # cima dei denti del parapetto
ZTER = 10.45        # terrazzo
OUT = 0.26          # sporgenza delle caditoie in cima
XK = 1.57           # mensole di mezzo
XA = 3.13           # assi degli archi di lato
SEME = 1570

# il pietrame della pelle dei muri è un foglio aperto: ha un materiale suo, se no kit.build gli gira le facce a caso (buchi in Unity)
PELLE = m.SE + "_pelle"
kit.COLORS[PELLE], kit.TILE[PELLE] = kit.COLORS[m.SE], 2.0
kit.FLAT_SHEETS = tuple(kit.FLAT_SHEETS) + (PELLE,)


class Torre(tc.Torre):
    def esce(self, z):
        """la scarpa continua anche sopra le mensole: il fondo delle caditoie va in dentro."""
        return self.S * (1 - z / self.ZT)


T = Torre(m, H, SCARPA, ZT, ZC, SEME, fondo=-0.9, corso=0.27)
T.quanti = {m.PO: 0.06, m.PE: 0.20, m.PI: 0.02}


def fuori(z):
    """sporgenza delle caditoie oltre H alla quota z."""
    t = max(0.0, min(1.0, (z - ZT) / (ZA - ZT)))
    return T.esce(ZT) + OUT * t ** 1.25


# mezza luce di un arco alla quota z (dalle mensole al colmo tondo)
LUCE = ((ZT - 0.02, 1.22), (7.30, 1.18), (7.75, 1.07), (8.20, 0.90), (8.60, 0.76), (8.90, 0.64), (9.02, 0.55), (9.10, 0.40), (ZA, 0.16))


def solido(mat, sotto, sopra, z0, z1):
    """solido fra due rettangoli in pianta (x0, x1, d0, d1) del piano di lavoro."""
    v = []
    for (x0, x1, d0, d1), z in ((sotto, z0), (sopra, z1)):
        v += [kit.P(x0, z, d0), kit.P(x1, z, d0), kit.P(x1, z, d1), kit.P(x0, z, d1)]
    kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def fascia(mat, z0, z1, fin, bin_, a0, b0, a1, b1):
    """pezzo di muro aggettante: da x=a0..b0 in basso ad a1..b1 in alto. None = lo spigolo della torre (taglio a 45 gradi).
    fin(z) = fronte, bin_(z) = retro, tutti e due come sporgenza oltre il piano della faccia."""
    v = []
    for a, b, z in ((a0, b0, z0), (a1, b1, z1)):
        f, r = fin(z), bin_(z)
        v += [kit.P(-H - r if a is None else a, z, r), kit.P(H + r if b is None else b, z, r),
              kit.P(H + f if b is None else b, z, f), kit.P(-H - f if a is None else a, z, f)]
    kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def caditoie(k):
    """i quattro piedritti svasati della faccia e il muro sopra gli archi."""
    retro = lambda z: T.esce(z) - 0.08
    caso = random.Random(SEME + 40 + k)
    assi = (-XA, 0.0, XA)
    for (z0, w0), (z1, w1) in zip(LUCE, LUCE[1:]):
        orli0 = [None] + [a + s * w0 for a in assi for s in (-1, 1)] + [None]
        orli1 = [None] + [a + s * w1 for a in assi for s in (-1, 1)] + [None]
        for i in range(0, len(orli0), 2):
            mat = caso.choices((m.MO, m.PR, m.SC), (6, 2, 1))[0]
            fascia(mat, z0, z1, fuori, retro, orli0[i], orli0[i + 1], orli1[i], orli1[i + 1])
    fascia(m.MO, ZA - 0.01, ZC, fuori, retro, None, None, None, None)
    # mensoline tonde sotto i piedritti
    for x in (-H + 0.02, -XK, XK, H - 0.02):
        e = T.esce(ZT)
        w = 0.40
        l = lambda a: max(-H - e - 0.09, min(H + e + 0.09, a))
        solido(m.MO, (l(x - w * 0.8), l(x + w * 0.8), e - 0.1, e + 0.05), (l(x - w), l(x + w), e - 0.1, e + 0.14), ZT - 0.17, ZT - 0.05)
        solido(m.MO, (l(x - w), l(x + w), e - 0.1, e + 0.14), (l(x - w * 0.85), l(x + w * 0.85), e - 0.1, e + 0.06), ZT - 0.05, ZT + 0.04)


def cordone(k):
    o = lambda s: (lambda z: fuori(ZC) + s)
    for z0, z1, s0, s1 in ((ZC - 0.10, ZC - 0.03, 0.04, 0.14), (ZC - 0.03, ZC + 0.07, 0.14, 0.13), (ZC + 0.07, ZC + 0.14, 0.13, 0.02)):
        f0, f1 = fuori(ZC) + s0, fuori(ZC) + s1
        r = fuori(ZC) - 0.10
        v = [kit.P(-H - r, z0, r), kit.P(H + r, z0, r), kit.P(H + f0, z0, f0), kit.P(-H - f0, z0, f0),
             kit.P(-H - r, z1, r), kit.P(H + r, z1, r), kit.P(H + f1, z1, f1), kit.P(-H - f1, z1, f1)]
        kit.add(m.CI, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def parapetto(k):
    """muro spesso, consumato in cima, con le lesene di conci che salgono un po' di più."""
    caso = random.Random(SEME + 70 + k)
    faccia = fuori(ZC) - 0.05
    dentro = faccia - 0.85
    alte = [(-H - faccia, -H + 0.55), (-2.55, -1.75), (0.35, 1.20), (2.95, 3.55), (H - 0.60, H + faccia)]
    x, pezzi = -H - faccia, []
    for a, b in alte:
        if a > x + 0.05:
            pezzi.append((x, a, False))
        pezzi.append((a, b, True))
        x = b
    for a, b, alta in pezzi:
        n = 1 if alta else max(1, int((b - a) / 0.8))
        for i in range(n):
            xa, xb = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            cima = ZP + caso.uniform(-0.05, 0.03) if alta else ZP - 0.13 + caso.uniform(-0.07, 0.04)
            mat = m.PR if alta else caso.choice((m.SE, m.SE, m.SE, m.MO))
            f = faccia + (0.05 if alta else 0.0)
            v = []
            for z, rientro in ((ZC + 0.08, 0.0), (cima, 0.03)):
                ff = f - rientro
                lx = -H - ff if i == 0 and abs(xa + H + faccia) < 0.01 else xa
                rx = H + ff if i == n - 1 and abs(xb - H - faccia) < 0.01 else xb
                li = -H - dentro if lx < -H else xa
                ri = H + dentro if rx > H else xb
                v += [kit.P(li, z, dentro), kit.P(ri, z, dentro), kit.P(rx, z, ff), kit.P(lx, z, ff)]
            kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def arco(mat, xc, zs, r0, r1, d0, d1, n=9):
    """ghiera di conci ad arco, a pezzi con la fuga."""
    for i in range(n):
        a, b = math.pi * i / n + 0.012, math.pi * (i + 1) / n - 0.012
        p = [(xc - r * math.cos(t), zs + r * math.sin(t)) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))]
        prisma(mat if i % 3 else m.PR, p, d0, d1)


def vano(x0, x1, z0, z1, f, conci=True, archivolto=None):
    """spalle, soglia e architrave di un vano tagliato nel muro (f = profondità del fondo, negativa)."""
    for a, b in ((x0 - 0.16, x0), (x1, x1 + 0.16)):
        solido(m.MO, (a, b, f - 0.05, T.esce(z0) + 0.015), (a, b, f - 0.05, T.esce(z1) + 0.015), z0, z1)
    solido(m.CI, (x0 - 0.18, x1 + 0.18, f - 0.05, T.esce(z0 - 0.16) + 0.03), (x0 - 0.18, x1 + 0.18, f - 0.05, T.esce(z0) + 0.03), z0 - 0.16, z0)
    if archivolto is None and conci:
        solido(m.CI, (x0 - 0.18, x1 + 0.18, f - 0.05, T.esce(z1) + 0.02), (x0 - 0.18, x1 + 0.18, f - 0.05, T.esce(z1 + 0.2) + 0.02), z1, z1 + 0.2)


def arcata(xc, r, zs, f):
    """riempie i due angoli sopra un vano ad arco e ci mette la ghiera."""
    n = 8
    for i in range(n):
        a, b = math.pi * i / n, math.pi * (i + 1) / n
        xa, xb = xc - r * math.cos(a), xc - r * math.cos(b)
        za, zb = zs + r * math.sin(a), zs + r * math.sin(b)
        top = zs + r + 0.02
        d = T.esce(zs + r / 2) - 0.02
        prisma(m.MO, [(xa, za), (xb, zb), (xb, top), (xa, top)], f - 0.05, d)
    arco(m.CI, xc, zs, r, r + 0.30, T.esce(zs + r) - 0.10, T.esce(zs + r / 2) + 0.035)


def aperture(k):
    if k == 0:      # lato mare: portone ad arco e finestra ad arco
        vano(-0.65, 1.25, 0.0, 2.50, -0.30, archivolto=True)
        arcata(0.30, 0.95, 2.50, -0.30)
        box(m.LE, -0.65, 1.25, 0.02, 3.47, -0.30, -0.20)
        for i in range(8):
            x = -0.65 + 0.2375 * i
            alto = 2.50 + math.sqrt(max(0.0, 0.95 ** 2 - (x + 0.119 - 0.30) ** 2)) - 0.03
            box(m.LE, x + 0.012, x + 0.225, 0.04, alto, -0.21, -0.16)
        for z in (0.55, 1.75):
            box(m.FE, -0.60, 1.20, z, z + 0.07, -0.17, -0.145)
        box(m.CI, -0.90, 1.50, -0.30, 0.06, -0.30, T.esce(0) + 0.45)
        vano(-0.62, 0.76, 5.05, 7.25, -0.38, archivolto=True)
        arcata(0.07, 0.69, 7.25, -0.38)
        box(m.BU, -0.62, 0.76, 5.05, 7.94, -0.38, -0.34)
        for x in (-0.30, -0.08, 0.14, 0.36):
            box(m.FE, x, x + 0.035, 5.05, 7.90, -0.27, -0.235)
        for z in (5.6, 6.2, 6.8, 7.3):
            box(m.FE, -0.62, 0.76, z, z + 0.035, -0.27, -0.24)
    elif k == 1:    # nord: feritoia
        vano(-0.70, -0.15, 6.46, 7.24, -0.45)
    elif k == 2:    # ovest: finestra alta e porticina
        vano(-0.30, 0.50, 5.60, 7.75, -0.50)
        box(m.LE, -0.30, 0.10, 5.60, 7.70, -0.45, -0.42)
        vano(-0.62, 0.0, 0.90, 2.88, -0.40)
        box(m.LE, -0.62, 0.0, 0.90, 2.88, -0.40, -0.34)
    else:           # sud: finestrella quadrata
        vano(-0.42, 0.22, 6.72, 7.64, -0.50)
        for x in (-0.22, -0.02):
            box(m.FE, x, x + 0.03, 6.72, 7.64, -0.30, -0.27)


VANI = (
    [(-0.65, 1.25, 0.0, 3.45, -0.30), (-0.62, 0.76, 5.05, 7.94, -0.38)],
    [(-0.70, -0.15, 6.46, 7.24, -0.45)],
    [(-0.30, 0.50, 5.60, 7.75, -0.50), (-0.62, 0.0, 0.90, 2.88, -0.40)],
    [(-0.42, 0.22, 6.72, 7.64, -0.50)],
)

# pietrame a vista: (x0, x1, z0, z1) per faccia; il resto è a conci. Letto dalle foto.
GREZZO = (
    [(-4.3, -2.0, 0.2, 6.6), (-2.0, -1.3, 2.5, 4.2)],
    [(-4.2, 4.0, 0.5, 6.7), (-4.2, 4.0, 7.0, 8.6)],
    [(-4.4, -0.9, 0.2, 8.7)],
    [(-4.1, -0.7, 0.4, 8.8), (0.4, 4.2, 0.4, 8.8), (-0.7, 0.4, 0.4, 2.0)],
)


def grezzo(k, x, z):
    for x0, x1, z0, z1 in GREZZO[k]:
        onda = 0.28 * math.sin(z * 2.9 + x0) + 0.2 * math.sin(x * 2.3 + z0)
        if x0 + onda < x < x1 + onda and z0 + onda < z < z1 + onda:
            return True
    return False


def scegli(k):
    def f(x, z):
        if grezzo(k, x, z):
            return PELLE
        v = tc.macchie(x, z, 0.9, 1.1, 0.7 + k)
        if z > ZT:
            return m.PI if v > 0.45 else m.PO
        return m.PE if v < -0.35 else m.PI if v > 0.55 else m.PO
    return f


def sassi(k):
    """le pietre irregolari che sporgono dalla malta, dove il muro non è a conci."""
    caso = random.Random(SEME + 7 * k)
    passo_x, passo_z = 0.31, 0.215
    z, riga = -0.2, 0
    while z < 8.95:
        x = -H - 0.3 + (riga % 2) * passo_x / 2
        while x < H + 0.3:
            px, pz = x + caso.uniform(-0.07, 0.07), z + caso.uniform(-0.05, 0.05)
            x += passo_x
            if not grezzo(k, px, pz) or abs(px) > H + T.esce(pz) - 0.55:
                continue
            if any(v[0] - 0.3 < px < v[1] + 0.3 and v[2] - 0.3 < pz < v[3] + 0.3 for v in VANI[k]):
                continue
            if pz > ZT - 0.25 and min(abs(px - a) for a in (-XA, 0.0, XA)) > 0.55:
                continue
            r, sp, n = caso.choice((0.08, 0.11, 0.14, 0.17, 0.22)) * caso.uniform(0.9, 1.1), caso.uniform(0.012, 0.045), 6
            giro = caso.uniform(0, 1.2)
            punti = [(r * caso.uniform(0.8, 1.2) * math.cos(giro + 2 * math.pi * j / n),
                      r * 0.68 * caso.uniform(0.8, 1.2) * math.sin(giro + 2 * math.pi * j / n)) for j in range(n)]
            v = [kit.P(px + a * s, pz + b * s, T.esce(pz + b * s) + q) for s, q in ((1.0, -0.02), (0.62, sp)) for a, b in punti]
            mat = caso.choices((m.SE, m.PO, m.PE, m.PI), (4, 3, 3, 1))[0]
            kit.add(mat, v, [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)] + [list(range(n, 2 * n))])
        z += passo_z
        riga += 1


def cantonali(k):
    """i blocchi squadrati degli spigoli, alternati lunghi e corti."""
    z, i = 0.0, 0
    while z < ZT - 0.2:
        h = 0.27
        lungo = 0.78 if i % 2 == 0 else 0.46
        for s in (-1, 1):
            e0, e1 = T.esce(z + 0.012), T.esce(z + h - 0.012)
            v = []
            for zz, e in ((z + 0.012, e0), (z + h - 0.012, e1)):
                bordo = s * (H + e + 0.016)
                v += [kit.P(s * (H + e - lungo), zz, e - 0.03), kit.P(s * (H + e - 0.03), zz, e - 0.03),
                      kit.P(bordo, zz, e + 0.016), kit.P(s * (H + e - lungo), zz, e + 0.016)]
            kit.add(m.PR if (i + k) % 5 else m.CI, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        z += h
        i += 1


def lisena_sud():
    """la striscia di conci che scende sotto la finestrella, sul lato sud."""
    z, i = 0.0, 0
    while z < 6.5:
        w = 0.36 if i % 2 == 0 else 0.26
        solido(m.PR, (-0.12 - w, -0.12 + w, T.esce(z) - 0.03, T.esce(z) + 0.018), (-0.12 - w, -0.12 + w, T.esce(z + 0.25) - 0.03, T.esce(z + 0.25) + 0.018), z + 0.01, z + 0.26)
        z += 0.27
        i += 1


def terrazzo():
    box(m.LA, -H + 0.3, H - 0.3, ZTER - 0.35, ZTER, -2 * H + 0.3, -0.3)      # d si conta dal filo della facciata, il centro sta a -H


def casotto():
    """il blocco a gradini della scala, verso il lato sud (nel piano della facciata mare: x = nord, d = est)."""
    for i, (d0, d1, top) in enumerate(((-1.55, -1.10, 11.75), (-1.10, -0.70, 12.15), (-0.70, -0.30, 12.55), (-0.30, 0.15, 12.92))):
        box(m.CI if i % 2 else m.PI, -4.35, -2.85, ZTER - 0.05, top, d0 - H, d1 - H)


def intorno():
    caso = random.Random(SEME + 5)
    ter = tc.terreno(ID)
    # banchina bassa di cemento sul lato sud e scogli e cespugli ai piedi
    kit.frame[:] = quadri[3]
    solido(m.CE, (-4.6, 6.2, 0.2, 2.1), (-4.6, 6.2, 0.2, 1.95), -0.9, 0.16)
    for i in range(34):
        k = caso.randrange(4)
        kit.frame[:] = quadri[k]
        x = caso.uniform(-H - 0.8, H + 0.8)
        if k == 0 and -1.4 < x < 2.0:
            continue
        d = SCARPA + caso.uniform(0.15, 1.3) + (1.8 if k == 3 else 0.0)
        p = kit.P(x, 0.0, d)                               # il terreno scende verso il mare: ogni ciuffo poggia sul suo
        z = ter(p[0], -p[1])
        if i % 3:
            tc.cespo(m, x, d, caso.uniform(0.18, 0.38), caso.uniform(0.14, 0.34), SEME + i, foglie=34, z0=z)
        else:
            tc.masso(m.RO, x, d, z, caso.uniform(0.16, 0.34), SEME + i)


quadri = []


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    base = kit.frame[:]
    for k, h in T.quattro():
        quadri.append(kit.frame[:])
    for k, h in T.quattro():
        telaio = kit.frame[:]
        kit.frame[:] = base                                    # parete e fondo_lontano girano la faccia da sé
        T.parete(k, scegli(k), VANI[k])
        T.fondo_lontano(k, VANI[k], m.SC, m.PO)
        kit.frame[:] = telaio
        caditoie(k)
        cordone(k)
        parapetto(k)
        cantonali(k)
        aperture(k)
        sassi(k)
        if k == 3:
            lisena_sud()
    kit.frame[:] = quadri[0]
    terrazzo()
    casotto()
    kit.frame[:] = base
    intorno()
    kit.frame[:] = base

    def urto():
        a0, a1, a2 = H + T.esce(-0.9), H, H + OUT
        tc.tronco(m.PO, a0, -0.9, a1, ZT)
        tc.tronco(m.PO, a1, ZT, a2, ZC)
        tc.tronco(m.PO, a2, ZC, a2 - 0.1, ZP - 0.2)
    tc.solo_urto(urto)


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.60, True
    ob["lod1_fermi"] = ",".join(m.MURI + (m.BU, m.MO, m.CI, m.LE, m.SE, m.PR, PELLE, m.LA))
    ob["lod1_via"] = ",".join((m.VF, m.FE, m.VI, m.RO))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-0.7))
    scultura.collisioni_fine(ID + "_collisioni")
    scultura.lontano_fine(ob, ID + "_lontano")
    scultura.vesti(ob, texture())
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    conci = lambda v, fuga, macchia: ("conci", 256, 8, 4, v, fuga, macchia)
    img = scultura.pietre_texture("tspec_", SEME, {
        m.PO: conci(0.09, 0.82, 0.12), m.PE: conci(0.11, 0.78, 0.13), m.PI: conci(0.05, 0.88, 0.07), m.PN: conci(0.07, 0.86, 0.10),
        m.PC: conci(0.10, 0.90, 0.10), m.PR: conci(0.07, 0.82, 0.09), m.MO: conci(0.06, 0.86, 0.09), m.SC: conci(0.07, 0.82, 0.10),
        m.CI: rumore(0.09, 0.012), m.SL: rumore(0.10, 0.01), m.LA: rumore(0.12, 0.03), m.BU: rumore(0.05, 0.0), m.LE: rumore(0.14, 0.0),
        m.FE: rumore(0.06, 0.0), m.VI: rumore(0.20, 0.05), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.12, 0.03), m.CE: rumore(0.08, 0.01)})
    img[m.SE] = pietrame(m.SE, 12, SEME, prefisso="tspec_")
    img[PELLE] = img[m.SE]
    return img


if __name__ == "__main__":
    main()
