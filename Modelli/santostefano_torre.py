"""
Torre Santo Stefano (Otranto, 1567) com'è oggi: crollata a fine Novecento, resta lo spuntone del lato nord-ovest col cordone di pietra,
sopra un cumulo di macerie coperto di macchia.

Fronte = la faccia rimasta, rivolta a nord-ovest: x corre a destra di chi la guarda (verso terra, sud-ovest), d verso chi guarda.
L'origine è il centro della torre com'era; quota 0 = il piede del muro che si vede oggi (Z0 nel gioco).

    blender -b Modelli/santostefano_torre.blend --python Modelli/santostefano_torre.py [-- bozza]
    blender -b Modelli/santostefano_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/santostefano_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from fiumicelli_torre import lin, liscio, onda, pietra  # noqa: E402

ID, SEME = "santostefano_torre", 1567
PIETRA = (0.67, 0.62, 0.51)
m = tc.materiali("tsst_", {
    **{n: PIETRA for n in ("PO", "PN", "PC", "CI", "PE", "PI")},
    "MO": (0.74, 0.65, 0.48),           # il nucleo del muro e le facce rotte da poco: la stessa pietra senza la patina
    "BI": (0.27, 0.24, 0.18),           # il fondo delle fughe
    "LA": (0.34, 0.36, 0.19),           # terra ed erba del cumulo
    "SE": (0.40, 0.30, 0.20), "TE": (0.60, 0.52, 0.34), "RO": (0.55, 0.36, 0.24),      # macchia bruciata, erba secca, foglie rossicce
    "VI": (0.16, 0.24, 0.10), "VF": (0.30, 0.40, 0.16), "VE": (0.20, 0.27, 0.12), "GH": (0.37, 0.43, 0.20),
})
Z0 = -0.4                                   # la quota del gioco al piede del muro
P = lambda x, z, d: kit.P(x, z + Z0, d)
D0, SCARPA = 5.8, 0.102                     # filo del muro al piede e quanto rientra per metro
CORDONE = 4.375
FILARI = [-0.9, -0.6, -0.3, 0.0]            # le quote dei filari, lette sulla foto: più alti in basso
for _i in range(1, 17):
    FILARI.append(FILARI[-1] + 0.30 - 0.05 * _i / 16)
SOPRA = [CORDONE + 0.2 + 0.275 * i for i in range(8)]
SINISTRA = ((-0.9, -4.45), (2.82, -4.44), (2.94, -4.62), (3.3, -4.62), (3.55, -4.48), (3.62, -4.2), (4.26, -4.15), (4.74, -4.15), (5.08, -4.05), (5.16, -3.86), (5.5, -3.8), (5.6, -3.6), (5.75, -3.42), (6.0, -3.38), (6.02, -2.9), (6.45, -2.88))
DESTRA = ((-0.9, 1.35), (1.2, 1.2), (1.84, 1.1), (2.06, 0.9), (2.4, 0.66), (2.8, 0.3), (3.05, 0.1), (3.25, -0.28), (3.75, -0.46), (4.2, -0.7), (4.35, -1.05), (4.6, -1.14), (5.0, -1.28), (5.2, -1.46), (5.45, -1.7), (5.7, -1.85), (5.95, -2.1), (6.18, -2.25), (6.45, -2.3))
CIMA = 6.42


def filo(z):
    return D0 - SCARPA * min(z, CORDONE)


def dietro(z):
    """la faccia di dietro del muro, rotta: sempre più sottile salendo."""
    return filo(z) - lin(z, ((0.0, 3.2), (3.4, 2.5), (4.6, 1.75), (CIMA, 1.1)))


def concio(mat, f, a, b, c, e, fondo, faccia, caso, giu=0.02, fuga=True, storta=0.4, rotti=()):
    """una pietra: dietro squadrata, davanti con gli spigoli mangiati. f(u, z, o) = punto; o cresce verso chi guarda."""
    g = lambda q: caso.uniform(-q, q)
    mezzo, v = faccia - giu * caso.uniform(1.6, 2.6), []
    for o, r, t, w in ((fondo, 0.006, 0.0, 0.0), (mezzo, 0.008, 0.004, 0.005), (faccia, giu, giu * 0.45, giu * storta)):
        for su, sz in ((0, 0), (1, 0), (1, 1), (0, 1)):
            k = r * (caso.uniform(0.5, 1.5) if o == faccia else 1)
            ku = kz = k
            if (su, sz) in rotti and o != fondo:             # l'angolo mangiato: si vede il fondo scuro della fuga
                q = 0.7 if o == mezzo else 1.0
                ku, kz = q * caso.uniform(0.05, 0.11), q * caso.uniform(0.05, 0.1)
            v.append(f((b - ku if su else a + ku) + g(t), (e - kz * 0.85 if sz else c + kz * 0.85) + g(t), o + g(w)))
    if fuga:
        pietra(m.BI, v[:8])
        pietra(mat, v[4:])
    else:
        kit.add(mat, v, [[0, 3, 2, 1], [8, 9, 10, 11]] + [[q + i, q + (i + 1) % 4, q + 4 + (i + 1) % 4, q + 4 + i] for q in (0, 4) for i in range(4)])


def fronte():
    """i conci della faccia rimasta: ben squadrati, fughe strette, qualche buco del mare e della guerra."""
    caso = random.Random(SEME)
    f = lambda u, z, o: P(u, z, filo(z) + o)
    livelli = list(zip(FILARI, FILARI[1:])) + list(zip(SOPRA, SOPRA[1:]))
    for c, e in livelli:
        z = (c + e) / 2
        x0, x1 = lin(z, SINISTRA) + caso.uniform(-0.06, 0.06), lin(z, DESTRA) + caso.uniform(-0.17, 0.1)
        if z > CIMA:
            x0, x1 = -2.94, -2.32                            # la pietra in bilico in cima
        u = x0
        while u < x1 - 0.12:
            b = u + (caso.uniform(0.2, 0.3) if caso.random() < 0.28 else caso.uniform(0.4, 0.68))
            if x1 - b < 0.18:
                b = x1
            capo = u == x0 or b == x1
            o = caso.uniform(-0.014, 0.012) - (caso.uniform(0.03, 0.08) if caso.random() < 0.05 else 0)
            concio(m.CI, f, u, b, c, e, o - 0.5, o, caso, 0.034 if capo or z > 5.4 else 0.022, not capo, 0.4, [q for q in ((0, 0), (1, 0), (1, 1), (0, 1)) if caso.random() < 0.055])
            u = b
    # il cordone, a pezzi lunghi mezzo metro, mezzo tondo
    u = -4.2
    while u < -1.08:
        b = min(-1.05, u + caso.uniform(0.35, 0.62))
        k, n = caso.uniform(0.9, 1.05), 7
        v = [P(x, CORDONE + 0.1 + 0.098 * k * math.sin(t) + caso.uniform(-0.006, 0.006), filo(CORDONE) + 0.115 * k * math.cos(t) + caso.uniform(-0.006, 0.006))
             for x in (u + 0.008, b - 0.008) for t in (math.pi * (i / (n - 1) - 0.5) for i in range(n))]
        v += [P(x, CORDONE + 0.1 + s * 0.098, filo(CORDONE) - 0.45) for x in (u + 0.008, b - 0.008) for s in (-1, 1)]
        a = 2 * n
        kit.add(m.CI, v, [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)] + [[a, 0, n, a + 2], [n - 1, a + 1, a + 3, a + n - 1], [a + 1, a, a + 2, a + 3], [a] + [a + 1] + list(range(n))[::-1], [a + 2, a + 3] + list(range(n, a))[::-1]])
        u = b


def sasso(mat, x, d, z, l, p, h, seme, storto=0.35):
    """un concio caduto: squadrato, con gli angoli rotti, girato a caso."""
    caso = random.Random(seme)
    g, t1, t2 = caso.uniform(0, 6.28), caso.uniform(-storto, storto), caso.uniform(-storto, storto)
    v = []
    for sz in (-0.5, 0.5):
        for a, b in ((-0.5, -0.35), (-0.35, -0.5), (0.4, -0.5), (0.5, -0.38), (0.5, 0.4), (0.36, 0.5), (-0.42, 0.5), (-0.5, 0.42)):
            k = caso.uniform(0.85, 1.05) * (0.93 if sz > 0 else 1)
            u, w, q = a * l * k, b * p * k, sz * h * caso.uniform(0.9, 1.08)
            q += u * t1 + w * t2
            v.append(P(x + u * math.cos(g) - w * math.sin(g), z + q, d + u * math.sin(g) + w * math.cos(g)))
    kit.add(mat, v, [list(range(8))[::-1], list(range(8, 16))] + [[i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i] for i in range(8)])


RA, RB = (-4.42, 5.55), (-5.75, 0.9)        # la rottura verso lo spigolo nord, in pianta (x, d)


def rottura():
    """la sezione del muro, dove lo spigolo nord è venuto giù: pietrame grosso e tondo, e in fondo un pezzo della faccia nord-est."""
    caso = random.Random(SEME + 5)
    lx, ld = RB[0] - RA[0], RB[1] - RA[1]
    ll = math.hypot(lx, ld)
    ux, ud, nx, nd = lx / ll, ld / ll, ld / ll, -lx / ll       # verso l'esterno: a sinistra e un po' avanti
    f = lambda u, z, o: P(RA[0] + ux * u + nx * o, z, RA[1] + ud * u - SCARPA * z * (1 - u / ll) + nd * o)
    z = -0.6
    while z < 3.9:
        h, u = caso.uniform(0.2, 0.33), 0.15
        while u < ll:
            b = u + caso.uniform(0.24, 0.55)
            if z + h / 2 < lin((u + b) / 2, ((0, 3.75), (1.2, 3.35), (2.6, 2.95), (ll, 2.4))):
                o = caso.uniform(-0.2, 0.05)
                concio(m.MO, f, u, b, z + caso.uniform(-0.03, 0.03), z + h + caso.uniform(-0.03, 0.03), o - 0.5, o, caso, 0.05, True, 0.9)
            u = b
        z += h
    for i, (x, d, zz, l, p, h) in enumerate(((-5.9, 0.75, 1.75, 0.5, 0.62, 0.42), (-5.88, 0.7, 2.18, 0.46, 0.6, 0.44), (-5.8, 0.75, 2.56, 0.5, 0.55, 0.3), (-5.95, 0.2, 1.8, 0.5, 0.5, 0.5))):
        concio(m.CI, lambda u, q, o, x=x, d=d: P(x + u, q, d + o), -l / 2, l / 2, zz - h / 2, zz + h / 2, -p, 0.0, caso, 0.035, False)


def spessore():
    """dietro la faccia: il riempimento, le testate rotte ai due lati e il retro a pietrame."""
    caso, z = random.Random(SEME + 9), 0.6
    fd = lambda u, zz, o: P(u, zz, dietro(zz) - o)
    while z < CIMA - 0.05:
        h = min(caso.uniform(0.24, 0.34), CIMA - z)
        zm = z + h / 2
        x0, x1, da, db = lin(zm, SINISTRA) + 0.1, lin(zm, DESTRA) - 0.05, dietro(zm) + 0.35, filo(zm) - 0.35
        if zm > 6.2:
            x0, x1 = -2.9, -2.35
        tronco(m.PN, (x0 + 0.22, x1 - 0.22, da, db), (x0 + 0.22, x1 - 0.22, da, db), z - 0.02, z + h + 0.02)
        if zm > 1.8:                                         # il retro, sotto è interrato
            u = x0
            while u < x1 - 0.1:
                b = min(x1, u + caso.uniform(0.26, 0.55))
                o = caso.uniform(-0.18, 0.08)
                concio(m.MO, fd, u, b, z, z + h, o - 0.5, o, caso, 0.05, False, 0.8)
                u = b
        for s, xx, da0 in ((-1, x0, 3.4), (1, x1, 1.6)):     # le testate
            if zm < da0:
                continue
            d = da - 0.3
            while d < db + 0.1:
                b = min(db + 0.12, d + caso.uniform(0.26, 0.5))
                o = caso.uniform(-0.16, 0.05)
                concio(m.MO, lambda w, zz, q, xx=xx, s=s: P(xx + s * q, zz, w), d, b, z, z + h, o - 0.45, o, caso, 0.045, False, 0.8)
                d = b
        z += h


# ---- il cumulo ---------------------------------------------------------------------------------------------------------------
def cumulo(x, d):
    """altezza del cumulo di macerie sopra il terreno."""
    r = math.hypot((x + 0.5) * 0.98, d - 0.3)
    h = 3.7 * (1 - liscio(3.0, 11.4, r))
    xb = lin(d, ((0.9, -5.6), (5.5, -4.3)))
    if x > 1.0:
        h *= 1 - liscio(3.8, 9.5, d)
    elif d > 4.2 and x > xb:                                  # il piede davanti alla faccia
        h = (0.12 + 0.95 * (1 - liscio(-4.7, -3.2, x)) + 1.5 * liscio(-0.1, 1.5, x)) * (1 - liscio(6.0, 10.5, d))
    if x < xb + 0.3 and d > -3.5:                             # a sinistra della rottura
        h = min(h, lin(d, ((-3.5, 3.3), (-1.0, 2.1), (0.9, 1.75), (3.0, 1.35), (5.5, 1.0), (10.0, 0.0))))
    q = min(1.0, max(0.0, h) / 1.2)
    return h + (0.22 * onda(x / 2.1, d / 2.1, 31) + 0.09 * onda(x / 0.8, d / 0.8, 32)) * q


def terra():
    ter = tc.terreno(ID)
    quota = lambda x, d: ter(x, d) - Z0
    p = 0.5
    xs, ds = [-12.0 + p * i for i in range(49)], [-11.5 + p * j for j in range(46)]
    vero = lambda x, d: quota(x, d) + cumulo(x, d)
    dentro = {(i, j): cumulo(x, d) > 0.05 for i, x in enumerate(xs) for j, d in enumerate(ds)}
    nodi, v, facce = {}, [], []

    def nodo(i, j, su):
        k = (i, j, su)
        if k not in nodi:
            nodi[k] = len(v)
            x, d = xs[i], ds[j]
            v.append(P(x, (vero(x, d) if dentro[i, j] else quota(x, d) - 0.12) if su else quota(x, d) - 0.5, d))
        return nodi[k]
    piene = {(i, j) for i in range(len(xs) - 1) for j in range(len(ds) - 1) if any(dentro[a, b] for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)))}
    for i, j in piene:
        q = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
        facce += [[nodo(a, b, 1) for a, b in q], [nodo(a, b, 0) for a, b in q][::-1]]
        for k, (di, dj) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            if (i + di, j + dj) not in piene:
                a, b = q[k], q[(k + 1) % 4]
                facce.append([nodo(*a, 1), nodo(*a, 0), nodo(*b, 0), nodo(*b, 1)])
    kit.add(m.LA, v, facce)
    return vero


def ciuffo(x, d, z, r, h, seme, n=40):
    """erba secca: fili sottili che si aprono."""
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.02
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def verde(vero):
    caso, k = random.Random(SEME + 40), [0]

    def c(x, d, z, r, h, f=70, tinta=0):
        k[0] += 1
        s, l = ((m.VI, m.VF), (m.VE, m.GH), (m.SE, m.RO))[tinta]
        tc.cespo(m, x, d, r, h, SEME + 500 + k[0], foglie=f, z0=z + Z0, scuro=s, chiaro=l)
    # il rampicante sul bordo destro e dietro lo spuntone
    for z in (1.9, 2.3, 2.7, 3.1, 3.5, 3.9, 4.3, 4.7, 5.05, 5.4):
        c(lin(z, DESTRA) + 0.05, (filo(z) + dietro(z)) / 2 - 0.1, z - 0.25, 0.42 - 0.035 * z, 0.62, 90)
    for z, x in ((3.6, -2.6), (3.8, -1.6), (4.2, -3.2), (4.4, -2.0), (3.5, -3.8)):
        c(x, dietro(z) - 0.15, z - 0.3, 0.42, 0.7, 70)
    # l'erba sull'orlo della rottura
    for i in range(9):
        u = i / 8
        x, d = RA[0] + (RB[0] - RA[0]) * u + 0.35, RA[1] - 1.1 + (RB[1] - RA[1]) * u
        z = lin(u, ((0, 3.45), (0.5, 2.9), (1, 2.6)))
        if i % 2:
            ciuffo(x, d, z, 0.4, 0.45, SEME + 600 + i, 45)
        else:
            c(x + 0.15, d, z - 0.22, 0.42, 0.42, 60, 1)
    # la siepe rossiccia davanti a destra, che nasconde il piede del muro
    for x, d, r, h, t in ((0.6, 7.2, 0.75, 1.0, 1), (1.3, 6.7, 0.8, 1.15, 2), (2.0, 7.3, 0.9, 1.2, 1), (1.4, 8.0, 0.85, 1.05, 2), (2.9, 6.8, 0.9, 1.1, 0), (3.1, 7.9, 0.9, 1.1, 2), (0.2, 8.0, 0.6, 0.7, 1), (4.0, 7.2, 0.9, 1.1, 1),
                          (-6.6, 9.0, 0.7, 0.9, 1), (-7.4, 8.3, 0.8, 1.0, 0), (-7.3, 9.3, 0.6, 0.8, 1), (-8.3, 7.4, 0.8, 0.9, 2)):
        c(x, d, vero(x, d) - 0.15, r, h, 110, t)
    # la macchia sul cumulo: ogni pianta è fatta di tre chiome
    n = 0
    while n < 105:
        x, d = caso.uniform(-10.0, 10.5), caso.uniform(-10.0, 7.0)
        xb = lin(d, ((0.9, -5.6), (5.5, -4.3)))
        if cumulo(x, d) < 0.25 or (xb - 2.0 < x < 1.9 and d > 2.3) or (x < -4.5 and d > -0.5 and caso.random() < 0.75) or math.hypot(x - 6.8, d + 3.2) < 2.3:
            continue
        r, t = caso.uniform(0.6, 1.05), caso.choice((0, 0, 0, 1, 1, 1, 1, 2))
        for i in range(3):
            a = caso.uniform(0, 2.1) + 2.1 * i
            xx, dd, q = x + r * 0.55 * math.cos(a), d + r * 0.55 * math.sin(a), r * caso.uniform(0.5, 0.75)
            c(xx, dd, min(vero(x, d), vero(xx, dd)) - 0.2, q, q * caso.uniform(0.9, 1.4), 30, t)
        n += 1
    for i in range(46):
        x, d = caso.uniform(-8.5, 1.2), caso.uniform(5.9, 9.0)
        if x < -4.6:
            d = caso.uniform(0.5, 8.5)
        ciuffo(x, d, vero(x, d), 0.32, 0.4, SEME + 700 + i, 26)


def macerie(vero):
    caso = random.Random(SEME + 80)
    for i in range(78):                                      # davanti allo spigolo crollato
        x, d = caso.gauss(-6.2, 1.2), caso.gauss(6.6, 1.5)
        if x > -4.7 and d < 6.3 or x > -3.4:
            x = caso.uniform(-8.0, -5.2)
        l = caso.uniform(0.2, 0.68)
        sasso(m.CI if caso.random() < 0.6 else m.MO, x, d, vero(x, d) + caso.uniform(-0.02, 0.1), l, l * caso.uniform(0.5, 0.8), l * caso.uniform(0.4, 0.62), SEME + 900 + i)
    for i in range(70):                                      # lo spigolo sud, ridotto a un mucchio bianco
        t = caso.uniform(-1, 1)
        x, d = 6.8 + t * 1.6 + caso.gauss(0, 0.4), -3.2 + t * 0.9 + caso.gauss(0, 0.6)
        l = caso.uniform(0.25, 0.85)
        sasso(m.MO if caso.random() < 0.6 else m.CI, x, d, vero(x, d) + caso.uniform(0.0, 0.28) * (1 - abs(t)), l, l * caso.uniform(0.5, 0.8), l * caso.uniform(0.4, 0.65), SEME + 1100 + i)
    for i in range(26):                                      # sparse sul cumulo, a destra del muro
        x, d = caso.uniform(1.4, 5.5), caso.uniform(2.0, 6.0)
        l = caso.uniform(0.2, 0.5)
        sasso(m.MO, x, d, vero(x, d) + 0.02, l, l * 0.7, l * 0.5, SEME + 1300 + i)


def tronco(mat, a, b, z0, z1):
    """solido fra due rettangoli (x0, x1, d0, d1) a due quote."""
    pietra(mat, [P(x, z, d) for z, (x0, x1, d0, d1) in ((z0, a), (z1, b)) for x, d in ((x0, d0), (x1, d0), (x1, d1), (x0, d1))])


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    fronte()
    rottura()
    spessore()
    vero = terra()
    verde(vero)
    macerie(vero)

    def prato(c):                                            # il prato resta intero: da lontano pietre e cespugli si restringono
        x, d = c[0], -c[1]
        return cumulo(x, d) > 0.05 and abs(c[2] - Z0 - vero(x, d)) < 0.1

    def urto():
        tronco(m.PO, (-4.45, 1.3, 2.6, D0), (-4.2, -0.5, 3.0, filo(3.6)), -1.0, 3.6)
        tronco(m.PO, (-4.2, -0.5, 3.0, filo(3.6)), (-3.0, -2.2, 4.0, filo(6)), 3.6, CIMA)
        tronco(m.PO, (-5.8, -4.0, 0.6, 5.4), (-5.6, -4.0, 0.6, 5.0), -1.0, 2.8)
        g = lambda x, d: tc.terreno(ID)(x, d) - Z0
        tronco(m.LA, (-9.5, 9.0, -9.5, 3.0), (-6.0, 5.0, -5.5, 3.0), g(0, -9.5) - 1.5, g(0, -3) + 1.7)
        tronco(m.LA, (-6.0, 5.0, -5.5, 3.0), (-3.5, 2.5, -2.5, 3.0), g(0, -3) + 1.7, 3.5)
        tronco(m.LA, (1.0, 9.0, 2.5, 8.5), (1.0, 4.5, 2.5, 4.5), g(5, 8) - 1.0, 2.3)
        tronco(m.LA, (-9.0, -4.3, 0.0, 9.0), (-6.5, -4.4, 0.0, 5.5), g(-8, 8) - 1.0, 1.0)
    tc.solo_urto(urto)
    return prato


def da_lontano():
    """al posto dei conci: tratti larghi 60 cm e alti 45, con lo stesso profilo a gradini."""
    from mathutils import Vector
    z = -0.6
    while z < CIMA:
        h = min(0.45, CIMA - z)
        x0, x1 = lin(z + h / 2, SINISTRA), lin(z + h / 2, DESTRA)
        if z + h / 2 > 6.1:
            x0, x1 = -2.92, -2.3
        v = [Vector(P(x, q, d)) for q in (z, z + h) for x, d in ((x0, dietro(q)), (x1, dietro(q)), (x1, filo(q)), (x0, filo(q)))]
        c = sum(v, Vector()) / 8
        facce = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
        fuori = [(v[q[1]] - v[q[0]]).cross(v[q[2]] - v[q[0]]).dot(v[q[0]] - c) > 0 for q in facce]
        scultura._LONTANO.append((m.PN, [tuple(w) for w in v], [q if g else q[::-1] for q, g in zip(facce, fuori)]))
        z += h


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    pietre = ("rumore", 256, 0.24, 0.035)
    return scultura.pietre_texture("tsst_", SEME, {
        m.CI: pietre, m.PN: pietre, m.MO: ("rumore", 256, 0.18, 0.02), m.BI: rumore(0.2, 0.02), m.LA: rumore(0.18, 0.06), m.SE: rumore(0.25, 0.03), m.RO: rumore(0.2, 0.0), m.TE: rumore(0.15, 0.0),
        m.VI: rumore(0.22, 0.05), m.VF: rumore(0.18, 0.0), m.VE: rumore(0.22, 0.05), m.GH: rumore(0.18, 0.0)})


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    prato = torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.6, True
    ob["lod1_fermi"] = ",".join((m.LA, m.PN))
    ob["lod1_via"] = ",".join((m.VF, m.GH, m.RO, m.TE, m.CI, m.BI))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-3.0, tieni=prato))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
