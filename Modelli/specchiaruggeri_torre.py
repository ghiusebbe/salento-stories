"""
Torre Specchia Ruggeri (Vernole, prima del 1566): torre quadrata a scarpa sul mare, senza caditoie, con addossata verso terra la casa
a due piani di fine Ottocento, il corpo basso con la finestra e la torretta della latrina. Pietra di un solo tipo, con sopra quel che
resta dell'intonaco ocra e della calce. Davanti all'ingresso la pedana di legno.

Fronte = lato verso terra (sud-ovest), quello della porta: x corre a destra di chi lo guarda, d verso chi guarda. Il mare è dietro.
Le quote qui sotto sono quelle lette dalle foto; il terreno davanti alla porta sta a -ZG.

    blender -b Modelli/specchiaruggeri_torre.blend --python Modelli/specchiaruggeri_torre.py [-- bozza]
    blender -b Modelli/specchiaruggeri_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/specchiaruggeri_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from casarano_casaranello import salva  # noqa: E402
from torreveneri_torre import bucherellata  # noqa: E402

ID = "specchiaruggeri_torre"
SEME = 1566
PIETRA = (0.84, 0.74, 0.59)
m = tc.materiali("tspr_", {
    **{n: PIETRA for n in ("PO", "PN", "PC", "PR", "MO", "SC", "CI", "BI")},
    "PE": (0.80, 0.63, 0.45),           # intonaco ocra
    "PI": (0.90, 0.84, 0.74),           # calce
    "SE": (0.88, 0.84, 0.76),           # la targa e la lastra appoggiata al muro
    "SL": (0.60, 0.54, 0.42), "LA": (0.66, 0.61, 0.52), "BU": (0.07, 0.06, 0.055), "LE": (0.62, 0.48, 0.34), "FE": (0.27, 0.19, 0.14),
    "VI": (0.20, 0.31, 0.12), "VF": (0.34, 0.47, 0.18), "RO": (0.74, 0.68, 0.56), "CE": (0.62, 0.59, 0.53),
})
kit.COLORS[m.PO] = tuple(c * 0.88 for c in PIETRA)       # il fondo delle fughe: la stessa pietra, più in ombra

ZG = 0.82                                   # il terreno del gioco sta 82 cm sotto lo zero delle foto: la soglia viene a filo della pedana
FONDO = -1.3
S, HT = 0.07, 9.68                          # torre: scarpa e cima
TX0, TX1, TD0, TD1 = -3.70, 4.43, -7.07, 1.55
HX0, HX1, HF, HU, HS, HH = -1.47, 5.05, 7.50, 7.41, 4.25, 9.25      # casa: fianchi, filo di sotto e di sopra, marcapiano, cima
AX0, AH = -4.32, 4.82                       # corpo basso a sinistra
LX0, LX1, LD0, LD1, LH = -6.0, -3.95, 2.0, 4.25, 6.2                # torretta della latrina


def P(x, z, d):
    return kit.P(x, z + ZG, d)


def t(z):
    return S * max(0.0, HT - z)


def casa_x(d, z):
    """filo del fianco sud-est della casa: rientra un poco verso la torre."""
    return HX1 - 0.3 * (HU - d) / 5.9 + (0.06 if z < HS else 0.0)


class Lato:
    """una parete: punto(u, z, o) = u a destra di chi la guarda, quota, metri in fuori; u0(z), u1(z) i bordi; vani = [(u0, u1, z0, z1)]."""

    def __init__(self, seme, punto, u0, u1, z0, z1, vani=(), incastro=(True, True)):
        f = lambda v: v if callable(v) else (lambda z: v)
        self.largo = 0.1                                    # quanto l'intonaco si ferma prima dei vani
        self.seme, self.punto, self.u0, self.u1, self.z0, self.z1, self.vani, self.spigolo = seme, punto, f(u0), f(u1), z0, f(z1), vani, incastro

    def p(self, u, z, o=0.0):
        return P(*self.punto(u, z, o))

    def foglia(self, mat, punti):
        """faccia piana col verso giusto; punti = [(u, z, o)]."""
        v = [self.p(*q) for q in punti]
        n = [0.0, 0.0, 0.0]
        for a, b in zip(v, v[1:] + v[:1]):
            for i in range(3):
                j, k = (i + 1) % 3, (i + 2) % 3
                n[i] += (a[j] - b[j]) * (a[k] + b[k])
        u, z, _ = punti[0]
        fuori = [b - a for a, b in zip(self.p(u, z, 0), self.p(u, z, 1))]
        giro = list(range(len(v)))
        kit.add(mat, v, [giro if sum(a * b for a, b in zip(n, fuori)) > 0 else giro[::-1]])

    def pezzo(self, mat, u0, u1, z0, z1, o0, o1):
        v = [self.p(u, z, o) for o in (o0, o1) for u, z in ((u0, z0), (u1, z0), (u1, z1), (u0, z1))]
        kit.add(mat, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


INDIETRO = -0.045        # il fondo delle fughe


def fondo(l):
    """la parete liscia dietro i conci, coi vani aperti."""
    zz = sorted({l.z0, *(z for v in l.vani for z in v[2:])})
    tagli = sorted({0.0, 1.0})
    for i, za in enumerate(zz):
        zb = zz[i + 1] if i + 1 < len(zz) else None
        fori = sorted((v[0], v[1]) for v in l.vani if v[2] <= za + 1e-6 and zb is not None and v[3] >= zb - 1e-6)
        pezzi, inizio = [], None
        for a, b in fori:
            pezzi.append((inizio, a))
            inizio = b
        pezzi.append((inizio, None))
        for a, b in pezzi:
            fa = lambda z, a=a: l.u0(z) + 0.03 if a is None else a
            fb = lambda z, b=b: l.u1(z) - 0.03 if b is None else b
            alto = (lambda u: zb) if zb is not None else l.z1
            n = 1 if zb is not None else 4
            for j in range(n):
                q = lambda z, s: fa(z) + (fb(z) - fa(z)) * s
                s0, s1 = j / n, (j + 1) / n
                zc, ze = alto(q(za, s0)), alto(q(za, s1))
                l.foglia(m.PO, [(q(za, s0), za, INDIETRO), (q(za, s1), za, INDIETRO), (q(ze, s1), ze, INDIETRO), (q(zc, s0), zc, INDIETRO)])


def meno(r, fori):
    """rettangolo (u0, u1, z0, z1) meno i vani."""
    pezzi = [r]
    for a, b, c, e in fori:
        nuovi = []
        for u0, u1, z0, z1 in pezzi:
            if a >= u1 or b <= u0 or c >= z1 or e <= z0:
                nuovi.append((u0, u1, z0, z1))
                continue
            if u0 < a:
                nuovi.append((u0, a, z0, z1))
            if b < u1:
                nuovi.append((b, u1, z0, z1))
            i, j = max(u0, a), min(u1, b)
            if z0 < c:
                nuovi.append((i, j, z0, c))
            if e < z1:
                nuovi.append((i, j, e, z1))
        pezzi = nuovi
    return [p for p in pezzi if p[1] - p[0] > 0.04 and p[3] - p[2] > 0.04]


def conci(l, corso=0.27, lungo=(0.42, 0.72), storto=0.012, rosi=0.1, pietrame=None, pelle=None):
    """i conci, uno per uno, appena smussati. pietrame(u, z) = vero dove il muro è di pietre piccole; pelle(u, z) > 0 dove li copre l'intonaco."""
    caso = random.Random(l.seme)
    z = l.z0
    while True:
        umax = (l.u0(z) + l.u1(z)) / 2
        cima = max(l.z1(l.u0(z)), l.z1(umax), l.z1(l.u1(z)))
        if z > cima - 0.05:
            break
        alt = corso * caso.uniform(0.86, 1.16)
        z1 = z + alt if cima - z - alt > 0.12 else cima
        zm = (z + z1) / 2
        u, h = l.u0(zm), l.u1(zm)
        primo = True
        while u < h - 0.01:
            fine = u + caso.uniform(*lungo)
            if h - fine < lungo[0] * 0.6:
                fine = h
            rett = [(u, fine, z, z1)]
            piccole = pietrame and pietrame((u + fine) / 2, zm) and not primo and fine < h
            if piccole:                                     # il concio diventa due o tre pietre mal messe
                um, zz = u + (fine - u) * caso.uniform(0.35, 0.65), z + (z1 - z) * caso.uniform(0.4, 0.6)
                rett = [(u, um, z, z1), (um, fine, z, zz), (um, fine, zz, z1)] if caso.random() < 0.5 else [(u, um, z, zz), (u, um, zz, z1), (um, fine, z, z1)]
            for r in rett:
                for a, b, c, e in meno(r, l.vani):
                    alto = l.z1((a + b) / 2)
                    if c > alto - 0.05:
                        continue
                    e = min(e, alto)
                    if pelle and min(pelle(x, y) for x in (a, (a + b) / 2, b) for y in (c, e)) > 0.1:
                        continue
                    sp = 3.0 if piccole else 1.0
                    o = caso.uniform(-storto, storto) * sp
                    if caso.random() < rosi:
                        o -= caso.uniform(0.02, 0.06)
                    sx, dx = a <= l.u0(zm) + 1e-6 and l.spigolo[0], b >= l.u1(zm) - 1e-6 and l.spigolo[1]
                    fuga = 0.014 * (1.5 if piccole else 1.0)
                    if caso.random() < 0.35:                # il concio mangiato: spigoli tondi e faccia storta
                        fuga, sp = fuga * caso.uniform(1.6, 2.8), sp * 1.8
                    v = []
                    for oo, f, g in ((INDIETRO - 0.03, 0.0, 0.0), (o, fuga, storto * sp * 0.6)):
                        for su, sz in ((0, 0), (1, 0), (1, 1), (0, 1)):
                            y = (e - f if sz else c + f) + caso.uniform(-g, g)
                            if sx and not su:
                                x = l.u0(y) - oo
                            elif dx and su:
                                x = l.u1(y) + oo
                            else:
                                x = (b - f * 1.5 if su else a + f * 1.5) + caso.uniform(-g, g)
                            fermo = c <= l.z0 or e >= alto - 0.02
                            y += 0.0 if fermo else 0.022 * onda(x / 0.8, y * 2.3, l.seme)      # i corsi non sono tirati col filo
                            v.append(l.p(x, y, oo + (caso.uniform(-g, g) if oo > INDIETRO else 0.0)))
                    kit.add(m.POn, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
            u, primo = fine, False
        z = z1


def intonaco(l, mat, campo, passo=0.145, o=0.02):
    """l'intonaco rimasto: dove campo(u, z) > 0, con l'orlo rotto che segue la macchia e un paio di centimetri di spessore."""
    zc = lambda s: l.z1(l.u0(l.z0) + (l.u1(l.z0) - l.u0(l.z0)) * s)
    nz, nu = max(2, round((l.z1(0) - l.z0) / passo)), max(2, round((l.u1(l.z0) - l.u0(l.z0)) / passo))

    def nodo(i, j):
        s = i / nu
        z = l.z0 + (zc(s) - l.z0) * j / nz
        a, b = l.u0(z) - o, l.u1(z) + o
        return a + (b - a) * s, z

    def valore(u, z):
        c = campo(u, z)
        for a, b, e, f in l.vani:                           # attorno ai vani l'intonaco è caduto
            dentro = max(a - u, u - b, e - z, z - f)
            c = min(c, (dentro - l.largo) * 2.0)
        return c
    N = [[nodo(i, j) for i in range(nu + 1)] for j in range(nz + 1)]
    V = [[valore(*q) for q in r] for r in N]
    for j in range(nz):
        i = 0
        while i < nu:
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            v = [V[b][a] for a, b in q]
            if max(v) <= 0:
                i += 1
                continue
            if min(v) > 0:                                  # tratto pieno: una faccia sola
                k = i + 1
                while k < nu and k - i < 8 and min(V[j][k + 1], V[j + 1][k + 1]) > 0:
                    k += 1
                l.foglia(mat, [(*N[j][i], o), (*N[j][k], o), (*N[j + 1][k], o), (*N[j + 1][i], o)])
                i = k
                continue
            giro, orlo = [], []
            for n in range(4):
                (a, b), (c, d) = q[n], q[(n + 1) % 4]
                va, vb = v[n], v[(n + 1) % 4]
                if va > 0:
                    giro.append(N[b][a])
                if (va > 0) != (vb > 0):
                    f = va / (va - vb)
                    x = tuple(p + (r - p) * f for p, r in zip(N[b][a], N[d][c]))
                    giro.append(x)
                    orlo.append(x)
            l.foglia(mat, [(*p, o) for p in giro])
            if len(orlo) == 2:                              # lo spessore, girato verso il vuoto
                (ua, za), (ub, zb) = orlo
                pts = [l.p(ua, za, o), l.p(ub, zb, o), l.p(ub, zb, -0.03), l.p(ua, za, -0.03)]
                pieno = [sum(p[k] for p in giro) / len(giro) for k in (0, 1)]
                cu, cz = (ua + ub) / 2, (za + zb) / 2
                su = l.p(cu + (cu - pieno[0]), cz + (cz - pieno[1]), 0.0)
                qui = l.p(cu, cz, 0.0)
                e1, e2 = [b - a for a, b in zip(pts[0], pts[1])], [b - a for a, b in zip(pts[0], pts[3])]
                nn = (e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0])
                verso = sum(a * (b - c) for a, b, c in zip(nn, su, qui)) > 0
                kit.add(mat, pts, [[0, 1, 2, 3] if verso else [3, 2, 1, 0]])
            i += 1


def vano(l, v, prof, mat=None, fondo_mat=None):
    """spalle, soglia e architrave del vano, e in fondo il buio."""
    a, b, c, e = v
    mat = mat or m.PO
    for q in ([(a, c), (a, e)], [(b, c), (b, e)], [(a, c), (b, c)], [(a, e), (b, e)]):
        (ua, za), (ub, zb) = q
        pts = [l.p(ua, za, 0.0), l.p(ub, zb, 0.0), l.p(ub, zb, -prof), l.p(ua, za, -prof)]
        c0, c1 = l.p((a + b) / 2, (c + e) / 2, -prof / 2), l.p((ua + ub) / 2, (za + zb) / 2, -prof / 2)
        e1, e2 = [y - x for x, y in zip(pts[0], pts[1])], [y - x for x, y in zip(pts[0], pts[3])]
        nn = (e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0])
        kit.add(mat, pts, [[0, 1, 2, 3] if sum(n * (x - y) for n, x, y in zip(nn, c0, c1)) > 0 else [3, 2, 1, 0]])
    l.pezzo(fondo_mat or m.BU, a - 0.02, b + 0.02, c - 0.02, e + 0.02, -prof - 0.05, -prof)


def rosicchia(l, v, orlo, seme, dentro=(-0.24, -0.02)):
    """attorno al vano v = (u0, u1, z0, z1), largo più della luce vera di `orlo`, le pietre mangiate: una per corso, ognuna alla sua profondità."""
    caso, (a, b, c, e) = random.Random(seme), v
    z = c
    while z < e - 0.03:
        z1 = e if e - z < 0.3 else z + caso.uniform(0.17, 0.27)
        for s in (0, 1):
            w = orlo * caso.uniform(0.55, 1.25)
            l.pezzo(m.CI, *((a - 0.02, a + w) if s == 0 else (b - w, b + 0.02)), z + 0.006, z1 - 0.006, -0.4, caso.uniform(*dentro))
        z = z1
    u = a
    while u < b - 0.03:
        u1 = b if b - u < 0.4 else u + caso.uniform(0.25, 0.4)
        l.pezzo(m.CI, u + 0.005, u1 - 0.005, e - orlo * caso.uniform(0.5, 1.1), e + 0.02, -0.4, caso.uniform(*dentro))
        l.pezzo(m.CI, u + 0.005, u1 - 0.005, c - 0.02, c + orlo * caso.uniform(0.3, 0.9), -0.4, caso.uniform(*dentro))
        u = u1


def grata(l, v, o, nu, nz, r=0.012):
    a, b, c, e = v
    for i in range(nu):
        u = a + (b - a) * (i + 0.5) / nu
        l.pezzo(m.FE, u - r, u + r, c, e, o - r, o + r)
    for i in range(nz):
        z = c + (e - c) * (i + 0.5) / nz
        l.pezzo(m.FE, a, b, z - r, z + r, o - r * 0.6, o + r * 1.4)


def onda(u, z, seme):
    """rumore liscio fra -1 e 1, uguale a sé stesso a ogni giro."""
    i, j = math.floor(u), math.floor(z)
    a, b = u - i, z - j
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    h = lambda x, y: math.sin(x * 127.1 + y * 311.7 + seme * 74.7) * 43758.5453 % 1.0 * 2 - 1
    return (h(i, j) * (1 - a) + h(i + 1, j) * a) * (1 - b) + (h(i, j + 1) * (1 - a) + h(i + 1, j + 1) * a) * b


def campo(seme, base):
    """dove resta l'intonaco: macchie larghe, poi strappi sempre più piccoli, allungati lungo i corsi. base alza o abbassa quanto ne resta."""
    b = base if callable(base) else (lambda u, z: base)
    return lambda u, z: b(u, z) + 0.45 * onda(u / 1.9, z / 1.3, seme) + 0.45 * onda(u / 0.8, z / 0.5, seme + 9) + 0.5 * onda(u / 0.42, z / 0.27, seme + 17) + 0.4 * onda(u / 0.21, z / 0.13, seme + 31)


# ---- le pareti ----------------------------------------------------------------------------------------------------------------
FIN_ALTA, FIN_BASSA, PORTA = (2.0, 2.78, 5.2, 6.72), (-3.1, -2.2, 1.25, 2.5), (1.95, 3.0, -0.47, 1.75)
FIN_FIANCO, FIN_FIANCO2 = (-5.05, -4.6, 5.7, 6.2), (-3.1, -2.5, 2.95, 3.7)
ARCO = (2.42, 3.25, 4.77, 6.68)
FERITOIA, BUCO = (-5.25, -4.75, 5.2, 5.43), (-5.6, -4.83, 1.18, 2.2)
CAVO = (-3.36, -1.96, 1.06, 2.74)           # quanto è mangiato il muro attorno alla finestra bassa


def pareti():
    fascia = lambda z, a, b: min(1.0, (z - a) / 0.4, (b - z) / 0.4)
    # torre: mare (nord-est), sud-est, nord-ovest e quel che spunta verso terra
    sp = lambda a, b: (lambda z: a - t(z), lambda z: b + t(z))
    se = Lato(1, lambda u, z, o: (TX1 + t(z) + o, z, -u), *sp(-TD1, -TD0), FONDO, HT, (ARCO,))
    ne = Lato(2, lambda u, z, o: (-u, z, TD0 - t(z) - o), *sp(-TX1, -TX0), FONDO, HT)
    no = Lato(3, lambda u, z, o: (TX0 - t(z) - o, z, u), *sp(TD0, TD1), FONDO, HT)
    so = Lato(4, lambda u, z, o: (u, z, TD1 + t(z) + o), *sp(TX0, TX1), 3.6, HT)
    dentro = lambda l: (lambda u, z: l.u0(z) + 0.8 < u < l.u1(z) - 0.8 and z < HT - 0.6)
    pelle_se = campo(1.7, lambda u, z: (0.42 - 0.62 * min(1.0, max(0.0, (z + 0.5 * onda(u / 1.1, 3.0, 4) - 3.6) / 2.2))) - (1.1 if u > 6.5 or u < -0.45 + 0.35 * onda(0.5, z / 0.9, 6) else 0.0) - (0.8 if z > 9.0 else 0.0))
    pelle_no = campo(2.9, lambda u, z: -0.45)
    pelle_ne = campo(4.3, lambda u, z: -0.62)
    pelle_so = campo(5.1, 0.5)
    for l, pelle in ((se, pelle_se), (ne, pelle_ne), (no, pelle_no), (so, pelle_so)):
        fondo(l)
        conci(l, 0.25, (0.38, 0.66), 0.014, 0.16, dentro(l), pelle)
        intonaco(l, m.PE, pelle)

    # casa: fronte in basso e in alto, fianchi
    ba = Lato(5, lambda u, z, o: (u, z, HF + o), AX0, lambda z: casa_x(HF, 0), FONDO, HS, (CAVO, PORTA))
    al = Lato(6, lambda u, z, o: (u, z, HU + o), HX0, lambda z: casa_x(HU, 9), HS, HH, (FIN_ALTA,))
    ff = Lato(7, lambda u, z, o: (casa_x(-u, z) + o, z, -u), lambda z: -HF if z < HS else -HU, -1.2, FONDO, HH, (FIN_FIANCO, FIN_FIANCO2), (True, False))
    al.largo = 0.02
    fi = Lato(8, lambda u, z, o: (HX0 - o, z, u), 1.5, HU, 4.0, HH, (), (False, True))
    p_ba = campo(6.3, lambda u, z: -1.5 if u < -1.35 else 1.15 * fascia(z + 0.55 * onda(u / 1.3, 2.0, 12) + 0.3 * onda(u / 0.45, 5.0, 13), 1.1, 5.2) - 0.32)
    p_al = campo(7.7, 0.85)
    p_ocra = campo(8.9, lambda u, z: -0.75 + 0.95 * min(1.0, max(0.0, (z - 6.6 - 0.5 * (u - HX0)) / 1.6)))
    p_ff = campo(9.1, 0.62)
    p_fi = campo(3.3, 0.68)
    for l, pelle, mat in ((ba, p_ba, m.PE), (al, p_al, m.PI), (ff, p_ff, m.PE), (fi, p_fi, m.PE)):
        fondo(l)
        conci(l, 0.27, (0.45, 0.75), 0.009, 0.08, None, pelle)
        intonaco(l, mat, pelle)
    intonaco(al, m.PE, p_ocra, o=0.03)
    intonaco(ff, m.PI, campo(5.7, lambda u, z: 0.75 - 1.5 * math.hypot((u + 3.55) / 1.7, (z - 7.65) / 0.95)), o=0.03)

    # corpo basso: sopra il marcapiano e il fianco; torretta; muro della scala
    cima = lambda d: 4.43 + 0.39 * (d - 4.25) / 3.25
    a1 = Lato(9, lambda u, z, o: (u, z, HF + o), AX0, HX0, HS, AH, (), (True, False))
    a2 = Lato(10, lambda u, z, o: (AX0 - o, z, u), 1.6, HF, FONDO, cima, (), (False, True))
    l1 = Lato(11, lambda u, z, o: (u, z, LD1 + o), LX0, LX1, FONDO, LH, (FERITOIA, BUCO))
    l2 = Lato(12, lambda u, z, o: (LX0 - o, z, u), LD0, LD1, FONDO, LH)
    l3 = Lato(13, lambda u, z, o: (-u, z, LD0 - o), -LX1, -LX0, FONDO, LH)
    l4 = Lato(14, lambda u, z, o: (LX1 + o, z, -u), -LD1, -LD0, 3.9, LH)
    for l in (a1, a2, l1, l2, l3, l4):
        fondo(l)
        conci(l, 0.28, (0.42, 0.75), 0.013, 0.14)
    s1 = Lato(15, lambda u, z, o: (u, z, 2.5 + o), -2.8, HX0, 4.0, 9.3, (), (True, False))
    s2 = Lato(16, lambda u, z, o: (-2.8 - o, z, u), 1.5, 2.5, 4.0, 9.3, (), (False, True))
    for l in (s1, s2):
        fondo(l)
        p = campo(6.9, 0.5)
        conci(l, 0.27, (0.42, 0.7), 0.012, 0.1, None, p)
        intonaco(l, m.PE, p)

    # ---- aperture
    vano(ba, CAVO, 0.45)
    grata(ba, FIN_BASSA, -0.3, 6, 8)
    rosicchia(ba, CAVO, 0.22, SEME + 61)
    ba.pezzo(m.CI, -3.3, -2.02, 1.07, 1.3, -0.43, -0.22)
    ba.pezzo(m.SE, -3.05, -2.3, 1.27, 1.42, -0.43, -0.2)                                     # la soglia rifatta, chiara
    vano(ba, PORTA, 0.5)
    a, b, c, e = PORTA
    for q in ((a, a + 0.05, c, e), (b - 0.05, b, c, e), (a, b, e - 0.05, e), (a, b, c, c + 0.05)):
        ba.pezzo(m.FE, *q, -0.27, -0.21)
    grata(ba, (a + 0.05, b - 0.05, c + 0.05, e - 0.05), -0.24, 8, 15, 0.008)
    ba.pezzo(m.CI, a - 0.12, b + 0.12, e, e + 0.14, -0.3, 0.025)
    ba.pezzo(m.CI, a - 0.1, b + 0.1, c - 0.12, c, -0.4, 0.12)
    arco = [((a + b) / 2 + 0.45 * math.cos(math.pi * i / 10), e + 0.14 + 0.52 * math.sin(math.pi * i / 10)) for i in range(11)]
    v = [ba.p(u, z, o) for o in (-0.02, 0.028) for u, z in arco]
    kit.add(m.BI, v, [list(range(11))[::-1], list(range(11, 22))] + [[i, (i + 1) % 11, 11 + (i + 1) % 11, 11 + i] for i in range(11)])
    ba.pezzo(m.SE, 0.44, 0.78, 1.3, 1.87, 0.0, 0.05)                                         # la targa
    v = [ba.p(u, z, o) for u in (4.3, 4.82) for z, o in ((-0.7, 0.3), (-0.7, 0.36), (0.5, 0.09), (0.5, 0.03))]
    kit.add(m.SE, v, [[0, 1, 2, 3], [7, 6, 5, 4]] + [[i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i] for i in range(4)])   # la lastra appoggiata all'angolo
    vano(al, FIN_ALTA, 0.4)
    al.pezzo(m.CI, 1.88, 2.95, 5.05, 5.2, -0.3, 0.1)
    al.pezzo(m.FE, 2.02, 2.76, 5.22, 6.7, -0.36, -0.3)
    vano(ff, FIN_FIANCO, 0.35)
    a, b, c, e = FIN_FIANCO
    for q in ((a - 0.2, a, c - 0.03, e + 0.03), (b, b + 0.2, c - 0.03, e + 0.03), (a - 0.1, b + 0.1, e, e + 0.2), (a - 0.1, b + 0.1, c - 0.22, c)):
        ff.pezzo(m.CI, *q, -0.1, 0.045)
    vano(ff, FIN_FIANCO2, 0.35)
    grata(ff, FIN_FIANCO2, -0.1, 5, 6)
    vano(l1, FERITOIA, 0.4)
    vano(l1, BUCO, 0.45)
    rosicchia(l1, BUCO, 0.11, SEME + 62, (-0.12, 0.015))
    # finestra ad arco: il vano è quadrato, l'arco lo chiudono le due orecchie di pietra
    vano(se, ARCO, 0.75)
    a, b, c, e = ARCO
    r = (b - a) / 2
    for s in (0, 1):
        giro = [(a + r - r * math.cos(math.pi / 2 * i / 7), e - r + r * math.sin(math.pi / 2 * i / 7)) for i in range(8)]
        giro = [(a, e)] + giro if s == 0 else [(b, e)] + [(a + b - u, z) for u, z in giro]
        n = len(giro)
        v = [se.p(u, z, o) for o in (-0.7, 0.0) for u, z in giro]
        kit.add(m.POn, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    for q in ((b - 0.08, b, c, e - 0.32), (a, b, e - 0.44, e - 0.34)):   # il telaio di pietra in fondo
        se.pezzo(m.CI, *q, -0.72, -0.6)

    # marcapiano, copertine, doccione
    for i in range(12):                                                                    # il gradino fra i due piani della casa
        u0, u1 = HX0 + 0.545 * i, HX0 + 0.545 * (i + 1) - 0.01
        al.pezzo(m.CI, u0, min(u1, HX1 + 0.03), HS - 0.08, HS + 0.03, -0.05, 0.10)
    se.pezzo(m.CI, 6.18, 6.32, 8.97, 9.09, -0.1, 0.38)


def tetti():
    def giro(mat, x0, x1, d0, d1, z0, z1, w, o=0.0):
        """parapetto: anello di larghezza w."""
        for a, b, c, e in ((x0 - o, x1 + o, d1 - w, d1 + o), (x0 - o, x1 + o, d0 - o, d0 + w), (x0 - o, x0 + w, d0 + w, d1 - w), (x1 - w, x1 + o, d0 + w, d1 - w)):
            v = [P(x, z, d) for z in (z0, z1) for x, d in ((a, c), (b, c), (b, e), (a, e))]
            kit.add(mat, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])

    def piano(mat, x0, x1, d0, d1, z):
        v = [P(x, zz, d) for zz in (z - 0.1, z) for x, d in ((x0, d0), (x1, d0), (x1, d1), (x0, d1))]
        kit.add(mat, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
    giro(m.CI, TX0, TX1, TD0, TD1, 8.8, HT + 0.02, 0.5, -0.035)
    piano(m.LA, TX0 + 0.4, TX1 - 0.4, TD0 + 0.4, TD1 - 0.4, 9.0)
    giro(m.CI, HX0, HX1 - 0.34, 1.4, HU, 8.5, HH, 0.35, -0.035)
    giro(m.CE, HX0, HX1, 4.9, HU, HH, HH + 0.06, 0.38, 0.03)                                # la copertina di cemento
    piano(m.LA, HX0 + 0.3, HX1 - 0.3, 1.5, HU - 0.3, 8.65)
    giro(m.CI, AX0, HX0, 1.6, HF, 3.9, 4.42, 0.4, -0.035)
    piano(m.LA, AX0 + 0.3, HX0, 1.6, HF - 0.3, 4.1)
    v = [P(x, z, d) for z in (0, 1) for x, d in ((AX0 + 0.03, 1.6), (HX0, 1.6), (HX0, HF - 0.03), (AX0 + 0.03, HF - 0.03))]
    # la cima del corpo basso sale verso il fronte
    cima = lambda d: 4.43 + 0.39 * (d - 4.25) / 3.25 + 0.01
    for x0, x1, d0, d1 in ((AX0 + 0.035, AX0 + 0.4, 4.2, HF - 0.035), (AX0 + 0.4, HX0, HF - 0.4, HF - 0.035)):
        v = [P(x, z, d) for x, d in ((x0, d0), (x1, d0), (x1, d1), (x0, d1)) for z in (4.0, cima(d))]
        kit.add(m.CI, v, [[0, 2, 4, 6], [7, 5, 3, 1], [0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 7, 6], [6, 7, 1, 0]])
    piano(m.CI, LX0 + 0.035, LX1 - 0.035, LD0 + 0.035, LD1 - 0.035, LH + 0.01)
    piano(m.CI, -2.77, HX0 + 0.3, 1.4, 2.47, 9.31)
    v = lambda x0, x1, d0, d1, z0, z1, mat: kit.box(mat, x0, x1, z0 + ZG, z1 + ZG, d0, d1)
    v(-2.7, -2.2, 1.7, 2.3, 9.2, 9.68, m.CI)                                                # il moncone sulla scala
    # il camino fra casa e torre: conci a corsi
    caso, z = random.Random(SEME + 4), 9.1
    while z < 10.66:
        g = caso.uniform(-0.015, 0.015)
        v(3.85 + g, 4.78 + g, 1.5 - g, 2.98 + g, z, min(10.7, z + 0.27) - 0.012, m.CI)
        z += 0.27
    v(3.9, 4.74, 1.55, 2.93, 9.0, 10.66, m.CI)
    # la vasca addossata al fianco, col dorso smussato
    x = casa_x(6.1, 0) - 0.1
    prof = ((x, FONDO), (x + 0.72, FONDO), (x + 0.72, 1.25), (x + 0.45, 1.72), (x, 1.78))
    q = [P(a, z, d) for d in (5.5, 6.7) for a, z in prof]
    kit.add(m.CI, q, [[4, 3, 2, 1, 0], [5, 6, 7, 8, 9]] + [[i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i] for i in range(5)])
    prof = ((x, 1.7), (x + 0.42, 1.64), (x + 0.79, 1.16), (x + 0.84, 1.22), (x + 0.47, 1.76), (x, 1.84))      # il dorso, che sporge
    q = [P(a, z, d) for d in (5.43, 6.77) for a, z in prof]
    kit.add(m.CI, q, [[5, 4, 3, 2, 1, 0], [6, 7, 8, 9, 10, 11]] + [[i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i] for i in range(6)])


# la pedana davanti all'ingresso (foto aerea 2023): fronte e risvolto a nord-ovest
PEDANA = ((-7.6, 8.35, 5.8, 13.2), (-10.4, 3.4, -7.0, 9.6))      # (x0, d0, x1, d1)
ZP = 0.34                                   # piano della pedana sul terreno del gioco, che lì sotto sale fino a 30 cm


def intorno():
    ter = tc.terreno(ID)

    def quota(x, d):
        p = kit.P(x, 0.0, d)
        return ter(p[0], -p[1])
    caso = random.Random(SEME + 5)
    for n, (x0, d0, x1, d1) in enumerate(PEDANA):
        z = ZP - 0.012 * n
        kit.box(m.FE, x0, x1, -0.6, z - 0.035, d0, d1)                                        # il bordo di lamiera arrugginita
        d = d0
        while d < d1 - 0.02:                                                                  # tavole lungo la facciata, a gruppi di tre, giuntate
            e, x = min(d1, d + 0.42), x0 - caso.uniform(0.0, 3.0)
            while x < x1 - 0.02:
                f = x + 4.0
                kit.box(m.LE, max(x0, x) - (0.02 if x <= x0 else -0.004), min(x1, f) + (0.02 if f >= x1 else -0.004), z - 0.05, z + caso.uniform(-0.006, 0.006), d + 0.005, e - 0.005)
                x = f
            d = e
    kit.box(m.CI, 1.6, 3.4, -0.3, ZP + 0.0, HF, 8.36)                                          # il passaggio alla porta
    fuori = lambda x, d, r: not any(a - r < x < c + r and b - r < d < e + r for a, b, c, e in PEDANA)
    # il fico e i capperi contro il fianco sud-est
    for i in range(30):                                     # tante chiome piccole, alte in mezzo
        d = caso.uniform(-1.8, 7.2)
        h = 0.45 + 1.5 * math.exp(-((d - 2.6) / 2.1) ** 2)
        x, r = 5.15 + caso.uniform(0.2, 1.5), caso.uniform(0.55, 0.9)
        alto = h * caso.uniform(0.75, 1.05) * (1.0 if x < 5.9 else 0.7)
        tc.cespo(m, x, d, r, alto, SEME + 90 + i, foglie=70, z0=quota(x, d) - 0.05)
    for i in range(9):                                      # le chiome basse davanti alla vasca
        x, d = 5.15 + caso.uniform(0.95, 1.5), caso.uniform(3.6, 7.1)
        tc.cespo(m, x, d, caso.uniform(0.45, 0.65), caso.uniform(0.7, 1.15), SEME + 140 + i, foglie=70, z0=quota(x, d) - 0.05)
    for i in range(34):                                     # i capperi nello spigolo fra casa e torre: ciuffi piccoli, a gruppi, che pendono
        z = caso.choice((8.0, 7.6, 6.9, 5.5, 5.0, 3.6, 3.0)) + caso.uniform(-0.3, 0.3)
        r = caso.uniform(0.07, 0.2)
        x, d = TX1 + t(z) - 0.02 + caso.uniform(-0.05, 0.12), TD1 + t(z) + caso.uniform(-0.28, 0.16)
        tc.cespo(m, x, d, r, r * caso.uniform(1.4, 3.0), SEME + 200 + i, foglie=14, z0=z + ZG)
    for i in range(130):
        k = caso.randrange(4)
        s, f = caso.uniform(-0.5, 1.5), caso.uniform(0.1, 2.0)
        x, d = ((5.4 + f, -7.9 + 16 * s / 1.5), (-4.6 - f, -7.9 + 9.5 * s / 1.5), (-5 + 10.4 * s, -7.9 - f), (-4.3 + 9.4 * s, 7.6 + f * 0.35))[k]
        if not fuori(x, d, 0.05) or (-6.3 < x < 5.2 and -7.7 < d < 7.55) or (1.4 < x < 3.6 and d > 7):
            continue
        if i % 5 == 0:
            tc.masso(m.RO, x, d, quota(x, d), caso.uniform(0.1, 0.32), SEME + i)
        else:
            tc.cespo(m, x, d, caso.uniform(0.15, 0.4), caso.uniform(0.12, 0.32), SEME + i, foglie=20, z0=quota(x, d) - 0.05)


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    pareti()
    tetti()
    intorno()

    def urto():
        def corpo(x0, x1, d0, d1, z1, s=0.0):
            v = [P(x, z, d) for z, o in ((FONDO, s), (z1, 0.0)) for x, d in ((x0 - o, d0 - o), (x1 + o, d0 - o), (x1 + o, d1 + o), (x0 - o, d1 + o))]
            kit.add(m.PO, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        corpo(TX0, TX1, TD0, TD1, HT, t(FONDO))
        corpo(HX0, HX1, 1.5, HF, HH)
        corpo(AX0, HX0, 1.5, HF, AH)
        corpo(LX0, LX1, LD0, LD1, LH)
        for x0, d0, x1, d1 in PEDANA:
            kit.box(m.LE, x0, x1, -0.5, ZP, d0, d1)
        kit.box(m.LE, 1.6, 3.4, -0.5, ZP, HF, 8.4)
    tc.solo_urto(urto)


def scrostata(nome, seme, quanto, n=256):
    """intonaco vecchio: grana fine e scagliette cadute, più larghe che alte, da cui torna fuori la pietra."""
    rng = np.random.default_rng(seme)

    def liscio(cx, cy):
        a = np.kron(rng.uniform(-1, 1, (cy, cx)), np.ones((n // cy, n // cx)))
        for asse, k in ((1, n // cx // 3), (0, n // cy // 3)):
            for _ in range(3):
                a = (a + np.roll(a, max(1, k), asse) + np.roll(a, -max(1, k), asse)) / 3
        return a / a.std()
    t = np.array(kit.COLORS[nome]) * (1 + 0.035 * liscio(8, 8) + 0.03 * liscio(32, 64) + rng.uniform(-0.05, 0.05, (n, n)))[..., None]
    giu = 0.55 * liscio(16, 32) + 0.6 * liscio(64, 128) + 0.45 * liscio(4, 8) > quanto
    orlo = np.roll(giu, 1, 0) & ~giu
    t[giu] = np.array(PIETRA) * rng.uniform(0.92, 1.05, (giu.sum(), 1))
    t[orlo] *= 0.85
    return salva(nome, np.clip(t, 0, 1), "tspr_")


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    img = scultura.pietre_texture("tspr_", SEME, {
        m.LA: rumore(0.18, 0.03), m.SE: rumore(0.07, 0.01), m.BU: rumore(0.05, 0.0), m.FE: rumore(0.2, 0.0),
        m.LE: ("conci", 128, 8, 1, 0.10, 0.6, 0.05), m.CE: rumore(0.12, 0.01), m.VI: rumore(0.20, 0.05), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.12, 0.03)})
    img.update({mat: bucherellata(mat, SEME + n, prefisso="tspr_") for n, mat in enumerate((m.CI, m.PO))})
    img.update({m.PE: scrostata(m.PE, 7, 1.0), m.PI: scrostata(m.PI, 8, 1.35)})
    img[m.BI] = img[m.POn] = img[m.CI]
    return img


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.45, True
    ob["lod1_fermi"] = ",".join((m.PO, m.LA, m.CI, m.BU, m.CE))
    ob["lod1_via"] = ",".join((m.VF, m.RO, m.FE, m.POn))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-0.4))
    scultura.collisioni_fine(ID + "_collisioni")
    scultura.vesti(ob, texture())
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
