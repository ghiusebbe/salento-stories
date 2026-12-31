"""
Torre Fiumicelli (Otranto, laghi Alimini, 1582): il piano terra di una torre quadrata a scarpa, sulla spiaggia, con la breccia nel lato
sud-est, l'angolo verso il mare consumato e la duna che copre gli altri due lati. Com'era nel 2016, prima dei crolli del 2020 e del 2026.

Fronte = lato sud-est, quello della breccia: x corre a destra di chi lo guarda (verso il mare, nord-est), d verso chi guarda.
Ogni pietra è un blocco vero: dove il muro ha perso la pelle, i blocchi stanno più indietro (rientro).

    blender -b Modelli/fiumicelli_torre.blend --python Modelli/fiumicelli_torre.py [-- bozza]
    blender -b Modelli/fiumicelli_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/fiumicelli_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID, SEME = "fiumicelli_torre", 1582
PIETRA = (0.86, 0.78, 0.63)
m = tc.materiali("tfiu_", {
    **{n: PIETRA for n in ("PO", "PN", "PC", "CI", "PE", "PI")},
    "BI": (0.47, 0.41, 0.31),           # il fondo delle fughe: malta sporca e terra
    "LA": (0.80, 0.74, 0.62),           # sabbia e terra della duna
    "SL": (0.62, 0.58, 0.49),           # la malta grigia rimasta sul lato verso il mare
    "BU": (0.10, 0.09, 0.08), "SE": (0.45, 0.38, 0.24), "TE": (0.62, 0.53, 0.35),      # erba secca: massa e fili
    "MO": (0.50, 0.43, 0.32), "SC": (0.27, 0.24, 0.19),       # la cisterna: volta scurita, muri di fondo anneriti dall'umido
    "VE": (0.25, 0.27, 0.18), "GH": (0.42, 0.44, 0.32),        # il cespuglio grigio sulla mensola
    "VI": (0.17, 0.25, 0.11), "VF": (0.30, 0.40, 0.17), "RO": PIETRA, "FE": (0.9, 0.9, 0.88),
})
P = kit.P
B, BP, GR = 5.25, 0.36, 0.9                 # mezzo lato a terra, risega sopra il basamento, quota della risega
S_SE, S_NE = 0.22, 0.09                     # quanto rientrano i due lati per metro di altezza
CORSO, SOTTO = 0.243, -0.8


def lin(x, punti):
    """spezzata [(x, y)]."""
    if x <= punti[0][0]:
        return punti[0][1]
    for (a, p), (b, q) in zip(punti, punti[1:]):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return punti[-1][1]


def filo(z, s):
    """distanza del filo del muro dal centro alla quota z: basamento, un corso smussato, scarpa."""
    r = min(1.0, max(0.0, (z - GR + 0.24) / 0.24))
    return B - BP * r - s * max(z, 0.0)


def onda(u, z, seme):
    i, j = math.floor(u), math.floor(z)
    a, b = u - i, z - j
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    h = lambda x, y: math.sin(x * 127.1 + y * 311.7 + seme * 74.7) * 43758.5453 % 1.0 * 2 - 1
    return (h(i, j) * (1 - a) + h(i + 1, j) * a) * (1 - b) + (h(i, j + 1) * (1 - a) + h(i + 1, j + 1) * a) * b


# ---- lato sud-est: u = x -----------------------------------------------------------------------------------------------------
CIMA_SE = ((-3.0, 4.2), (-2.6, 4.75), (-2.1, 5.2), (-1.5, 5.6), (-0.5, 5.75), (0.1, 6.05), (0.9, 6.0), (1.8, 5.55), (2.9, 5.45), (3.8, 5.0), (3.95, 4.6), (4.5, 3.5))
DESTRA_SE = ((0.0, 4.32), (0.88, 4.36), (0.95, 4.85), (1.9, 4.85), (2.0, 4.7), (3.0, 4.62), (3.15, 4.3), (3.8, 4.25), (4.2, 4.0), (5.2, 3.75))
BRECCIA = ((1.15, 0.5, 0.95), (1.5, 0.05, 1.34), (2.4, 0.0, 1.42), (3.0, 0.03, 1.5), (3.4, 0.1, 1.46), (3.9, 0.22, 1.25), (4.4, 0.3, 1.05), (4.75, 0.45, 0.9))     # quota, sinistra, destra


def buca(u, z):
    if not BRECCIA[0][0] < z < BRECCIA[-1][0]:
        return False
    return lin(z, [(q[0], q[1]) for q in BRECCIA]) < u < lin(z, [(q[0], q[2]) for q in BRECCIA])


def se_c_e(u, z):
    if u > lin(z, DESTRA_SE) or buca(u, z):
        return False
    if z < 1.38:
        return True
    if u < -0.7 and z < lin(u, ((-5.0, 1.0), (-4.2, 1.5), (-3.0, 1.75), (-2.3, 2.1), (-1.9, 2.75), (-0.7, 2.7))):
        return True                                         # il pezzo di pelle rimasto in piedi a sinistra
    return -3.0 < u and z < lin(u, CIMA_SE)


def se_rientro(u, z):
    if z < 1.05:
        return 0.0 if not (0.1 < u < 1.3 and z > 0.75) else 0.15
    if u < -0.7:
        return 0.0 if z < lin(u, ((-3.0, 1.75), (-2.3, 2.1), (-1.9, 2.75), (-0.7, 2.7))) else 0.36
    if u < -0.35:
        return 0.42 if z < 4.6 else 0.3
    if u < 0.7:
        return 0.62 if z < 4.4 else 0.25
    if z > 4.4 and u < 1.5:
        return 0.12
    return 0.0 if z < 4.9 else 0.12 + 0.25 * (z - 4.9)


# ---- lato nord-est, verso il mare: u = -d -------------------------------------------------------------------------------------
CIMA_NE = ((-3.1, 4.95), (-2.4, 5.0), (-1.2, 5.3), (0.0, 5.15), (1.0, 5.35), (2.0, 5.3), (3.0, 4.95), (3.6, 4.7), (3.75, 4.0), (3.9, 2.9), (4.3, 2.3), (4.7, 1.8), (5.2, 0.8))
SINISTRA_NE = ((0.0, -4.55), (0.3, -4.5), (0.6, -4.25), (1.0, -4.2), (1.9, -4.2), (2.1, -3.9), (2.9, -3.85), (3.05, -3.3), (4.0, -3.2), (5.2, -2.95))


def ne_c_e(u, z):
    return u > lin(z, SINISTRA_NE) and z < lin(u, CIMA_NE)


def ne_rientro(u, z):
    a, b = -3.3 + 0.12 * onda(z * 2, 0.5, 3), -0.85 + 0.35 * (2.4 - z) * (z > 1.4) * 0.4      # il vano dove il mare ha portato via la pelle
    if z < 0.95 and u < -3.3:
        return 0.42                                         # il piede dell'angolo, scavato dalle onde
    if a < u < b and 0.25 < z < 2.68:
        return 0.6 if z < 2.2 or u < -1.2 else 0.35
    return 0.0 if z < 4.6 else 0.1


class Lato:
    def __init__(self, seme, punto, c_e, rientro, u0, u1, zmax, malta=None):
        self.seme, self.punto, self.c_e, self.rientro, self.u0, self.u1, self.zmax, self.malta = seme, punto, c_e, rientro, u0, u1, zmax, malta


SE = Lato(1, lambda u, z, o: P(u, z, filo(z, S_SE) + o), se_c_e, se_rientro, -B, B, 6.1)
NE = Lato(2, lambda u, z, o: P(filo(z, S_NE) + o, z, -u), ne_c_e, ne_rientro, -B, B, 5.4, lambda u, z: -0.6 < u < 2.7 and 1.0 < z < 1.75)
PROF = 0.62                                 # quanto sono profonde le pietre


def pietra(mat, v8):
    kit.add(mat, v8, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def consumata(mat, f, a, b, c, e, dietro, davanti, caso, giu=0.03, fuga=True):
    """una pietra: dietro squadrata, davanti con gli spigoli mangiati e la faccia storta. f(u, z, o) = punto."""
    g = lambda q: caso.uniform(-q, q)
    mezzo = davanti - giu * caso.uniform(1.6, 2.6)
    v = []
    for o, r, t, w in ((dietro, 0.008, 0.0, 0.0), (mezzo, 0.013, 0.007, 0.01), (davanti, giu, giu * 0.5, giu * 0.45)):
        for su, sz in ((0, 0), (1, 0), (1, 1), (0, 1)):
            k = r * (caso.uniform(0.5, 1.6) if o == davanti else 1)
            v.append(f((b - k if su else a + k) + g(t), (e - k * 0.85 if sz else c + k * 0.85) + g(t), o + g(w)))
    if fuga:                                                # il gambo nel colore della malta, la testa in pietra
        pietra(m.BI, v[:8])
        pietra(mat, v[4:])
    else:
        kit.add(mat, v, [[0, 3, 2, 1], [8, 9, 10, 11]] + [[q + i, q + (i + 1) % 4, q + 4 + (i + 1) % 4, q + 4 + i] for q in (0, 4) for i in range(4)])


def corsi(l):
    caso, z, k = random.Random(SEME + l.seme), SOTTO + 0.07, 0
    while z < l.zmax:
        h = CORSO * caso.uniform(0.92, 1.08) if z > 0 else CORSO
        teste = z < GR or caso.random() < 0.45                # filari di testa (stretti) e di lista (lunghi)
        u = l.u0 + caso.uniform(-0.2, 0.0)
        while u < l.u1:
            b = u + (caso.uniform(0.2, 0.32) if teste and caso.random() < 0.8 else caso.uniform(0.34, 0.62))
            zm = z + h / 2
            if l is SE and u < lin(zm, DESTRA_SE) < b - 0.12:
                b = lin(zm, DESTRA_SE) + caso.uniform(-0.05, 0.12)
            um = (u + b) / 2
            if l.c_e(um, zm) and (l.c_e(u + 0.05, zm) or l.c_e(b - 0.05, zm)):
                r = l.rientro(um, zm)
                o = -r + caso.uniform(-0.05, 0.035)
                if caso.random() < 0.16:
                    o -= caso.uniform(0.04, 0.14)
                bordo = not all(l.c_e(x, y) for x, y in ((u - 0.35, zm), (b + 0.35, zm), (um, zm + h)))
                scalino = any(l.rientro(x, y) - r > 0.12 for x, y in ((u - 0.2, zm), (b + 0.2, zm), (um, zm + h), (um, zm - h)))
                if bordo:                                    # le pietre sull'orlo delle rotture stanno storte
                    o += caso.uniform(-0.08, 0.05)
                liscia = l.malta and l.malta(um + 0.2 * onda(zm * 3, 1, 5), zm)
                consumata(m.SL if liscia else m.POn, l.punto, u, b, z, z + h, o - PROF, o + (0.02 if liscia else 0), caso, 0.014 if liscia else (0.05 if bordo else 0.036), not bordo and not scalino and not (l is SE and um < -4.4))
            u = max(b, u + 0.05)
        z += h
        k += 1


# ---- dentro: il nucleo dei muri e la cisterna a botte ---------------------------------------------------------------------------
VX0, VX1, VD0, VD1, VPIANO, VREN, VCH = -2.25, 2.75, -2.7, 2.45, 1.3, 2.2, 4.8


def blocco(mat, x0, x1, d0, d1, z0, z1, cima=None):
    """solido fra due quote; cima = (x0, x1, d0, d1) in alto, se si stringe."""
    q = cima or (x0, x1, d0, d1)
    v = [P(x, z, d) for z, (a, b, c, e) in ((z0, (x0, x1, d0, d1)), (z1, q)) for x, d in ((a, c), (b, c), (b, e), (a, e))]
    pietra(mat, v)


def nucleo():
    k = 0.52
    fd, fx = lambda z: filo(z, S_SE) - k, lambda z: filo(z, S_NE) - k
    blocco(m.POn, -B + 0.4, fx(0) - 0.35, -B + 0.3, fd(0) - 0.35, SOTTO, VPIANO, (-B + 0.7, fx(1.3) - 0.3, -B + 0.6, fd(1.3) - 0.3))
    quota = lambda x0, x1, d0, z0, z1, lato_x=False: blocco(m.POn, x0, fx(z0) - 0.35 if lato_x else x1, d0, fd(z0) - 0.35, z0, z1, (x0, fx(z1) - 0.35 if lato_x else x1, d0, fd(z1) - 0.35))
    for za, zb in ((1.0, 3.1), (3.1, 4.7)):                    # muro sud-est, ai lati della breccia
        quota(-4.2 if za < 3 else -2.8, -0.55, VD1, za, zb)
        quota(1.75, 0, VD1, za, zb, True)
    quota(-2.6, 0, VD1 - 0.6, 5.1, 5.3, True)
    for za, zb in ((1.0, 3.0), (3.0, 4.75)):                   # muro verso il mare
        blocco(m.POn, VX1 + 0.28, fx(za) - 0.35, -4.6 if za < 3 else -3.4, 3.0 if za < 3 else 2.4, za, zb, (VX1 + 0.28, fx(zb) - 0.35, -4.4 if za < 3 else -3.4, 2.8 if za < 3 else 2.4))
    blocco(m.SC, -4.6, VX0 - 0.28, -4.6, VD1, 1.0, 4.4)        # i due lati sotto la duna
    blocco(m.SC, -4.6, 3.6, -4.6, VD0 - 0.28, 1.0, 4.2, (-4.0, 2.7, -3.9, VD0 - 0.28))
    # la cisterna: botte di conci, muri di fondo, piano di terra e macerie
    caso, cx, rx = random.Random(SEME + 7), (VX0 + VX1) / 2, (VX1 - VX0) / 2
    n, passo = 13, (VD1 - VD0 + 0.5) / 11
    for i in range(n):
        a0, a1 = math.pi * i / n, math.pi * (i + 1) / n
        sf = caso.uniform(0, 0.4)
        for j in range(-1, 11):
            d0, d1 = max(VD0 - 0.3, VD0 - 0.3 + (j + sf) * passo), min(VD1 + 0.2, VD0 - 0.3 + (j + 1 + sf) * passo)
            if d1 - d0 < 0.05:
                continue
            g = caso.uniform(-0.02, 0.02)
            v = [P(cx - (rx + s) * math.cos(a), VREN + (VCH - VREN + s) * math.sin(a), d) for d in (d0 + 0.006, d1 - 0.006) for s, a in ((g, a0 + 0.006), (g, a1 - 0.006), (0.3, a1), (0.3, a0))]
            pietra(m.MO, v)
    for lato, x in ((1, VX0), (-1, VX1)):
        z = VPIANO - 0.2
        while z < VREN:
            d = VD0 - 0.2
            while d < VD1:
                b = min(VD1 + 0.1, d + caso.uniform(0.35, 0.6))
                consumata(m.SC, lambda u, zz, o, x=x, s=lato: P(x + s * o, zz, u), d, b, z, z + 0.25, -0.3, caso.uniform(-0.02, 0.02), caso, 0.015, False)
                d = b
            z += 0.25
    z = VPIANO - 0.2
    while z < VCH:
        x = VX0 - 0.1
        while x < VX1:
            b = min(VX1 + 0.1, x + caso.uniform(0.3, 0.6))
            consumata(m.SC, lambda u, zz, o: P(u, zz, VD0 + o), x, b, z, z + 0.25, -0.3, caso.uniform(-0.025, 0.02), caso, 0.02, False)
            x = b
        z += 0.25
    blocco(m.LA, VX0 - 0.1, VX1 + 0.1, VD0 - 0.1, VD1 + 0.4, 1.0, VPIANO + 0.05)
    for i in range(16):
        tc.masso(m.CI, caso.uniform(VX0 + 0.3, VX1 - 0.3), caso.uniform(VD0 + 0.3, VD1), VPIANO + 0.05, caso.uniform(0.1, 0.32), SEME + 300 + i, m=6)
    # le guance della breccia, a pietre, e il suo cielo
    z = 1.15
    while z < 4.8:
        for s, q in ((1, 1), (-1, 2)):
            u = lin(z + 0.12, [(b[0], b[q]) for b in BRECCIA])
            d = VD1 - 0.05
            fine = filo(z, S_SE) - (0.8 if s > 0 else 0.35)
            while d < fine:
                b = min(fine, d + caso.uniform(0.28, 0.5))
                consumata(m.CI, lambda w, zz, o, u=u, s=s: P(u + s * o, zz, w), d, b, z, z + CORSO, -0.75, caso.uniform(-0.07, 0.05), caso, 0.03)
                d = b
        z += CORSO
    d = VD1 - 0.05
    while d < filo(5.1, S_SE) - 0.75:
        b = d + caso.uniform(0.22, 0.32)
        pietra(m.CI, [P(x, zz + g, w) for g in (caso.uniform(-0.05, 0.05),) for w in (d, b - 0.01) for x, zz in ((-0.5, 4.82), (1.8, 4.82), (1.8, 5.1), (-0.5, 5.1))])
        d = b
    d = VD1
    while d < filo(1.2, S_SE) - 0.5:                            # il fondo della breccia, rotto
        tc.masso(m.CI, 0.8 + caso.uniform(-0.3, 0.3), d, 1.12, caso.uniform(0.25, 0.4), SEME + int(d * 100), 0.4, 7)
        d += 0.3
    blocco(m.POn, 0.1, 1.6, VD1 - 0.1, filo(1.1, S_SE) - 0.7, 0.8, 1.2)


# ---- la duna ------------------------------------------------------------------------------------------------------------------
def liscio(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def collina(x, d):
    """la duna da sola, senza la torre: ripida verso la spiaggia, dolce verso l'interno."""
    dietro = 5.0 * liscio(-14.5, -6.0, d) * liscio(-13.0, -3.5, x) * (1 - liscio(3.7, 6.5 + 0.4 * onda(d, 1, 23), x))
    davanti = 1 - liscio(-1.0, 6.4 + 0.6 * onda(x, 2, 24), d)
    return dietro * davanti


def sopra(x, d):
    return x > -3.0 and d > -4.0


def duna(x, d):
    """quota della sabbia; sopra i muri è la terra rimasta sulla volta."""
    if sopra(x, d):
        return min(lin(x, CIMA_SE), lin(-d, CIMA_NE)) - 0.12 + 0.05 * onda(x, d, 21)
    h = collina(x, d)
    if d > 0:                                                # accanto al muro: scende sulla pelle rimasta in piedi
        sotto = 0.6 * liscio(-5.0, -5.6, x) if x < -5.0 else 0.0
        muro = 1.35 - sotto + max(0.0, 4.35 - d) * 1.5 - 1.5 * liscio(4.5, 6.9 + 0.4 * onda(x, 3, 26), d)
        h += (min(muro, 4.3) - h) * liscio(-8.0, -5.0, x) * liscio(0.0, 2.0, d)
    return h + (0.3 * onda(x / 2.3, d / 2.3, 21) + 0.13 * onda(x / 0.8, d / 0.8, 22)) * min(1.0, max(0.0, h) / 1.5)


def sabbia():
    ter = tc.terreno(ID)
    quota = lambda x, d: ter(x, d)
    p = 0.55
    xs, ds = [-13.2 + p * i for i in range(37)], [-14.85 + p * j for j in range(39)]

    def dentro(x, d):
        h = duna(x, d)
        if h < quota(x, d) + 0.04:
            return False
        if sopra(x, d):                                      # sopra la torre non deve uscire dalle pietre
            return d < filo(h, S_SE) - 0.45 - (0.35 if x < 0.7 else 0.0) and x < min(filo(h, S_NE) - 0.35, 3.9)
        return not (x > -B - 0.1 and d > filo(1.3, S_SE) - 0.5)
    nodi, facce = {}, []
    alto = lambda i, j: P(xs[i], max(duna(xs[i], ds[j]), quota(xs[i], ds[j]) - 0.15), ds[j])
    basso = lambda i, j: P(xs[i], (min(duna(xs[i], ds[j]) - 0.1, max(5.0, duna(xs[i], ds[j]) - 0.3)) if sopra(xs[i], ds[j]) else quota(xs[i], ds[j]) - 0.5), ds[j])
    v = []

    def nodo(i, j, su):
        k = (i, j, su)
        if k not in nodi:
            nodi[k] = len(v)
            v.append((alto if su else basso)(i, j))
        return nodi[k]
    piene = {(i, j) for i in range(len(xs) - 1) for j in range(len(ds) - 1) if sum(dentro(xs[a], ds[b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))) >= (4 if sopra(xs[i] + p, ds[j] + p) else 2)}
    for i, j in piene:
        q = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
        facce.append([nodo(a, b, 1) for a, b in q])
        facce.append([nodo(a, b, 0) for a, b in q][::-1])
        for k, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            if (i + di, j + dj) not in piene:
                a, b = q[k], q[(k + 1) % 4]
                facce.append([nodo(*a, 1), nodo(*a, 0), nodo(*b, 0), nodo(*b, 1)])
    kit.add(m.LA, v, facce)
    return quota


def ciuffo(x, d, z, r, h, seme, n=34):
    """erba secca: fili sottili che si aprono."""
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.6, 1.1), 0.028
        x0, d0 = x + r * 0.35 * t * math.cos(a), d + r * 0.35 * t * math.sin(a)
        x1, d1 = x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def verde(quota):
    caso = random.Random(SEME + 40)
    k = [0]

    def c(x, d, z, r, h, f=70, secco=False):
        k[0] += 1
        tc.cespo(m, x, d, r, h, SEME + 500 + k[0], foglie=f, z0=z, **({"scuro": m.SE, "chiaro": m.TE} if secco else {}))
    # sulla cima, da sinistra: ginepro grande, erbe secche, ginepro sull'angolo
    for x, d, r, h in ((-2.2, 2.7, 0.6, 0.8), (-1.7, 2.9, 0.7, 1.15), (-1.1, 2.9, 0.75, 1.45), (-0.5, 2.8, 0.7, 1.35), (0.05, 2.6, 0.6, 1.2), (-2.7, 2.6, 0.5, 0.7), (-1.6, 1.4, 1.1, 1.3),
                       (1.75, 3.0, 0.5, 0.95), (2.25, 2.9, 0.5, 0.85), (2.8, 2.8, 0.6, 0.85), (3.3, 2.6, 0.6, 0.9), (3.65, 2.2, 0.5, 0.75),
                       (3.75, 1.4, 0.55, 0.6), (3.8, 0.7, 0.6, 0.55), (3.7, -0.3, 0.65, 0.95), (3.7, -1.1, 0.7, 0.95), (3.7, -1.9, 0.6, 0.65), (3.6, -2.7, 0.7, 0.75), (3.4, -3.5, 0.9, 1.1), (3.2, -4.3, 1.0, 1.0),
                       (1.0, 0.0, 1.3, 1.0), (0.5, -3.0, 1.4, 1.0), (-1.0, -2.0, 1.4, 1.2), (2.4, -2.0, 1.2, 1.0)):
        c(x, d, min(lin(x, CIMA_SE), lin(-d, CIMA_NE)) - 0.25, r, h)
    for x, d, r, h in ((-0.75, 3.3, 0.45, 0.85), (-0.45, 3.25, 0.5, 1.0), (0.9, 3.1, 0.55, 1.2), (1.3, 3.15, 0.6, 1.25), (1.7, 3.2, 0.5, 1.0), (2.1, 3.2, 0.5, 0.95), (3.7, 2.7, 0.35, 0.7), (-2.75, 3.1, 0.5, 0.9), (3.7, 0.2, 0.5, 0.7), (3.7, -2.3, 0.5, 0.7)):
        ciuffo(x, d, min(lin(x, CIMA_SE), lin(-d, CIMA_NE)) - 0.15, r, h, SEME + 700 + int(x * 100), 110)
    # il cespuglio grande sulla mensola a sinistra della breccia, e quello che scende sotto
    for x, d, z, r, h in ((-3.9, 4.4, 1.5, 0.75, 1.2), (-3.3, 4.35, 1.7, 0.85, 1.6), (-2.7, 4.25, 1.9, 0.85, 1.75), (-2.1, 4.1, 2.4, 0.7, 1.3), (-1.6, 4.0, 2.7, 0.5, 0.9), (-3.0, 4.6, 1.4, 0.7, 1.1)):
        k[0] += 1
        tc.cespo(m, x, d, r, h, SEME + 500 + k[0], foglie=190, z0=z, scuro=m.VE, chiaro=m.GH)
    for x, d, z, r, h in ((0.05, 4.55, 0.95, 0.42, 0.85), (0.3, 4.65, 0.65, 0.42, 0.9), (0.45, 4.85, 0.25, 0.36, 0.8), (0.0, 4.35, 1.45, 0.3, 0.5), (1.35, 4.5, 1.0, 0.3, 0.35), (1.65, 4.55, 1.05, 0.25, 0.25),
                          (4.1, 4.85, 0.7, 0.28, 0.45), (4.3, 4.95, 0.45, 0.25, 0.4)):
        c(x, d, z, r, h, 60)
    for x, z in ((3.5, 3.4), (3.9, 2.55), (3.1, 2.6)):         # ciuffi fra le pietre verso il mare
        c(filo(z, S_NE) - 0.05, -x, z, 0.22, 0.3, 24)
    # la macchia sulla duna
    n = 0
    while n < 50:
        x, d = caso.uniform(-12.0, 5.0), caso.uniform(-14.0, 4.0)
        h = duna(x, d)
        if h < 1.4 or (x > -3.2 and d > -4.8) or caso.random() > 0.35 + h / 6:
            continue
        r = caso.uniform(0.7, 1.35)
        secco = caso.random() < 0.13
        for i in range(3):                                   # ogni cespuglio è fatto di tre chiome, non di una palla
            a = caso.uniform(0, 2.1) + 2.1 * i
            xx, dd, q = x + r * 0.5 * math.cos(a), d + r * 0.5 * math.sin(a), r * caso.uniform(0.5, 0.72)
            c(xx, dd, min(h, duna(xx, dd)) - 0.2, q, q * caso.uniform(1.0, 1.7), 34, secco)
        n += 1
    # pietre cadute al piede, soprattutto a sinistra
    for i in range(34):
        if i < 24:
            x, d = caso.uniform(-9.5, -5.3), caso.uniform(3.5, 7.0)
        else:
            x, d = caso.uniform(4.6, 6.6), caso.uniform(-2.0, 6.0)
        r = caso.uniform(0.1, 0.27)
        tc.masso(m.CI, x, d, (max(duna(x, d), quota(x, d)) if x < 0 else quota(x, d)) + 0.02, r, SEME + 800 + i, 0.6, 6)


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    corsi(SE)
    corsi(NE)
    nucleo()
    verde(sabbia())

    def urto():
        blocco(m.PO, -B, B, -B, B, SOTTO, 1.25)
        for x0, x1, d0, d1 in ((-4.9, 0.4, 2.5, 4.3), (1.35, 4.6, 2.5, 4.1), (2.8, 4.7, -4.9, 3.8), (-4.9, -2.3, -4.9, 3.0), (-4.9, 3.6, -4.9, -2.7)):
            blocco(m.PO, x0, x1, d0, d1, 1.2, 4.5, (max(x0, -3.6), min(x1, 4.0), max(d0, -4.0), min(d1, 3.4)))
        blocco(m.PO, -3.0, 3.8, -4.4, 3.0, 4.4, 5.2)
        for x0, x1, d0, d1, z, k in ((-9.5, -3.5, -11.0, 3.8, 3.6, 2.6), (-3.5, 3.6, -11.0, -4.6, 4.3, 2.2)):
            blocco(m.LA, x0 - k, x1 + (1.6 if x1 > 0 else 0), d0 - k, d1 + (1.6 if x0 < -5 else 0), SOTTO, z, (x0, x1, d0, d1))
    tc.solo_urto(urto)


def da_lontano():
    from mathutils import Vector
    """al posto delle mille pietre: tratti di muro larghi 75 cm, con gli stessi rientri."""
    for l in (SE, NE):
        z = -0.3
        while z < l.zmax:
            u = -B
            while u < B:
                if l.c_e(u + 0.37, z + 0.25):
                    r = l.rientro(u + 0.37, z + 0.25)
                    v = [Vector(l.punto(a, b, o)) for o in (-r - 0.6, -r) for a, b in ((u, z), (u + 0.75, z), (u + 0.75, z + 0.5), (u, z + 0.5))]
                    c = sum(v, Vector()) / 8
                    facce = [[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
                    fuori = [(v[q[1]] - v[q[0]]).cross(v[q[2]] - v[q[0]]).dot(v[q[0]] - c) > 0 for q in facce]
                    scultura._LONTANO.append((m.CI, [tuple(w) for w in v], [q if g else q[::-1] for q, g in zip(facce, fuori)]))
                u += 0.75
            z += 0.5


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    img = scultura.pietre_texture("tfiu_", SEME, {
        m.LA: rumore(0.12, 0.03), m.SL: rumore(0.18, 0.05), m.SE: rumore(0.25, 0.02), m.TE: rumore(0.15, 0.0), m.MO: rumore(0.35, 0.03), m.SC: rumore(0.4, 0.02), m.VE: rumore(0.22, 0.05), m.GH: rumore(0.18, 0.0), m.BI: rumore(0.2, 0.02), m.CI: ("rumore", 256, 0.17, 0.02), m.VI: rumore(0.22, 0.05), m.VF: rumore(0.18, 0.0)})
    img[m.POn] = img[m.CI]
    return img


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.6, True
    ob["lod1_fermi"] = m.LA
    ob["lod1_via"] = ",".join((m.VF, m.GH, m.TE, m.POn, m.SL, m.BI))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-0.3, occhi=[P(0.4, 2.9, 1.0), P(0.8, 2.6, 5.5), P(-1.0, 2.5, -1.0), P(1.6, 2.5, -1.0)]))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
