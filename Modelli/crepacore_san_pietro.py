# -*- coding: utf-8 -*-
"""Chiesa di San Pietro a Crepacore (campagna fra Torre Santa Susanna e Mesagne), VI-VII secolo: due cupole in asse, navatelle a mezza botte.

blender -b Modelli/crepacore_san_pietro.blend --python-exit-code 1 --python Modelli/crepacore_san_pietro.py [-- bozza]

x = a destra guardando la facciata (mezzogiorno), z = in su dalla ghiaia, d = in fuori dalla facciata (ponente); dietro è negativo.
Ogni muro è una superficie (u, v, sporgenza) -> punto: parete() la copre di malta e ci posa i conci, tagliandoli attorno ai fori.
Fonti e misure: Tools/sorgenti/crepacore_san_pietro/.
"""
import math
import os
import random
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID, SEME, P = "crepacore_san_pietro", 620, kit.P
ZF, ZV = 0.34, 2.10                                   # il pavimento; dove nasce la mezza botte delle navatelle
XA, XB = 2.90, 3.60                                   # i due fili dei muri sugli archi, verso la navata e verso la navatella
XS, XN = 5.42, -5.33                                  # i fili interni di mezzogiorno e tramontana
DW, DE = -0.72, -12.35                                # i fili interni di ponente e levante
D1, D2 = -4.90, -5.95                                 # l'arco fra le due campate


class m:
    """i materiali"""
    CA, CH, GR, NR, GI, RS = ("crep_" + n for n in ("carparo", "chiaro", "grigio", "nero", "giallo", "rosato"))
    ML, MG, IC, IG, IB, IO = ("crep_" + n for n in ("malta", "malta_dentro", "dentro_chiaro", "dentro_grigio", "dentro_bruno", "dentro_ocra"))
    LO, LU, LI, TT, CE, PA = ("crep_" + n for n in ("lontano", "lontano_alto", "lontano_dentro", "lastrico", "calce", "pavimento"))
    AF, SP = "crep_affresco", "crep_santo"
    G0, G1, G2 = ("crep_ghiaia", "crep_ghiaia_erba", "crep_erba")
    LE, FE, GT, VT, TE, VI, VF, CO, SE = ("crep_" + n for n in ("legno", "ferro", "griglia", "vetro", "coccio", "verde", "foglia", "cemento", "tomba"))


kit.COLORS.update({
    m.CA: (0.62, 0.455, 0.30), m.CH: (0.66, 0.565, 0.43), m.GR: (0.49, 0.44, 0.365), m.NR: (0.31, 0.28, 0.23), m.GI: (0.62, 0.50, 0.325), m.RS: (0.645, 0.50, 0.375),
    m.ML: (0.49, 0.345, 0.24), m.MG: (0.57, 0.445, 0.32), m.IC: (0.78, 0.635, 0.45), m.IG: (0.63, 0.515, 0.375), m.IB: (0.60, 0.465, 0.33), m.IO: (0.75, 0.575, 0.36),
    m.LO: (0.55, 0.43, 0.31), m.LU: (0.37, 0.345, 0.295), m.LI: (0.70, 0.565, 0.41), m.TT: (0.47, 0.44, 0.39), m.CE: (0.60, 0.57, 0.51), m.PA: (0.67, 0.555, 0.425),
    m.AF: (0.55, 0.42, 0.34), m.SP: (0.55, 0.42, 0.34), m.G0: (0.63, 0.59, 0.52), m.G1: (0.52, 0.54, 0.40), m.G2: (0.33, 0.42, 0.18),
    m.LE: (0.33, 0.165, 0.095), m.FE: (0.36, 0.375, 0.395), m.GT: (0.30, 0.32, 0.345), m.VT: (0.11, 0.12, 0.13), m.TE: (0.53, 0.34, 0.24), m.VI: (0.21, 0.26, 0.11), m.VF: (0.36, 0.42, 0.18),
    m.CO: (0.46, 0.42, 0.36), m.SE: (0.56, 0.51, 0.42)})
kit.TILE.update({k: 1.5 for k in (m.CA, m.CH, m.GR, m.NR, m.GI, m.RS, m.IC, m.IG, m.IB, m.IO, m.SE)})
kit.TILE.update({m.ML: 2.0, m.MG: 2.0, m.LO: 3.0, m.LU: 3.0, m.LI: 3.0, m.TT: 3.0, m.CE: 2.0, m.PA: 3.0, m.AF: 2.0, m.SP: 2.0, m.G0: 4.0, m.G1: 4.0, m.G2: 4.0, m.LE: 1.0, m.FE: 1.0, m.GT: 0.5,
                 m.VT: 1.0, m.TE: 1.0, m.VI: 1.0, m.VF: 1.0, m.CO: 2.0})
PIETRE = (m.CA, m.CH, m.GR, m.NR, m.GI, m.RS, m.IC, m.IG, m.IB, m.IO)
MALTE = (m.ML, m.MG, m.LO, m.LU, m.LI)
kit.FLAT_SHEETS = tuple(kit.FLAT_SHEETS) + PIETRE + MALTE + (m.TT, m.CE, m.PA, m.AF, m.SP, m.G0, m.G1, m.G2, m.VT)    # il verso lo decide la ricetta


# ---- conti -----------------------------------------------------------------------------------------------------------------
_G = np.random.default_rng(SEME).uniform(-1, 1, (64, 64))


def onda(x, y, seme=0):
    """macchie morbide fra -1 e 1."""
    x, y = x + seme * 7.31, y + seme * 3.77
    i, j = math.floor(x), math.floor(y)
    a, b = x - i, y - j
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    g = lambda p, q: _G[p % 64, q % 64]
    return (g(i, j) * (1 - a) + g(i + 1, j) * a) * (1 - b) + (g(i, j + 1) * (1 - a) + g(i + 1, j + 1) * a) * b


def lin(x, punti):
    return float(np.interp(x, [p[0] for p in punti], [p[1] for p in punti]))


def area(q):
    return sum(q[i][0] * q[(i + 1) % len(q)][1] - q[(i + 1) % len(q)][0] * q[i][1] for i in range(len(q))) / 2


def mezzo(q):
    return sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q)


def sega(q, a, b, c):
    """tiene di un poligono convesso la parte con a*x + b*y <= c."""
    f, n = [a * x + b * y - c for x, y in q], []
    for i in range(len(q)):
        (xa, ya), (xb, yb), fa, fb = q[i], q[(i + 1) % len(q)], f[i], f[(i + 1) % len(q)]
        if fa <= 1e-9:
            n.append((xa, ya))
        if fa * fb < -1e-18:
            t = fa / (fa - fb)
            n.append((xa + (xb - xa) * t, ya + (yb - ya) * t))
    return n


def lati(foro):
    """i lati di un foro convesso come semipiani: a*x + b*y > c è fuori."""
    s, r = (1 if area(foro) > 0 else -1), []
    for i in range(len(foro)):
        (xa, ya), (xb, yb) = foro[i], foro[(i + 1) % len(foro)]
        l = math.hypot(xb - xa, yb - ya)
        if l > 1e-6:
            a, b = s * (yb - ya) / l, -s * (xb - xa) / l
            r.append((a, b, a * xa + b * ya))
    return r


def ritaglia(q, fori, minimo=0.0):
    """toglie i fori; con minimo = 0 rende tutti i pezzi (la malta), se no solo quelli che valgono una pietra."""
    pezzi = [q]
    for foro in fori:
        sem, nuovi = lati(foro), []
        for p in pezzi:
            dentro = p
            for a, b, c in sem:
                dentro = sega(dentro, a, b, c)
                if len(dentro) < 3:
                    break
            if len(dentro) < 3 or abs(area(dentro)) < 1e-5:
                nuovi.append(p)
                continue
            if minimo == 0:
                resto = p
                for a, b, c in sem:
                    fuori = sega(resto, -a, -b, -c)
                    if len(fuori) > 2 and abs(area(fuori)) > 1e-6:
                        nuovi.append(fuori)
                    resto = sega(resto, a, b, c)
                    if len(resto) < 3:
                        break
                continue
            giro = [p]
            for _ in range(2):                                            # una pietra si taglia con un colpo solo: il lato che ne salva di più
                prove = []
                for g in giro:
                    for a, b, c in sem:
                        f = sega(g, -a, -b, -c)
                        if len(f) > 2:
                            prove.append((abs(area(f)), f, sega(g, a, b, c)))
                if not prove:
                    break
                s, f, resto = max(prove, key=lambda t: t[0])
                if s < minimo:
                    break
                nuovi.append(f)
                giro = [resto] if len(resto) > 2 else []
        pezzi = nuovi
    return [p for p in pezzi if len(p) > 2]


def arco(s0, s1, zs, zc, n=10, sotto=-1.0):
    """foro ad arco: larghezza s0..s1, imposta zs, chiave zc."""
    c, a, b = (s0 + s1) / 2, (s1 - s0) / 2, zc - zs
    return [(s0, sotto), (s1, sotto)] + [(c + a * math.cos(math.pi * i / n), zs + b * math.sin(math.pi * i / n)) for i in range(n + 1)]


def rett(s0, s1, z0, z1):
    return [(s0, z0), (s1, z0), (s1, z1), (s0, z1)]


# ---- muri ------------------------------------------------------------------------------------------------------------------
def punto(q):
    return P(float(q[0]), float(q[1]), float(q[2]))


def foglio(mat, mappa, q, o):
    """un poligono (u, v) steso sulla superficie, girato in fuori."""
    v = [punto(mappa(a, b, o)) for a, b in q]
    c = mezzo(q)
    su = np.array(punto(mappa(*c, 0.1))) - np.array(punto(mappa(*c, 0.0)))
    n = np.zeros(3)
    w = np.array(v)
    for i in range(1, len(w) - 1):
        n += np.cross(w[i] - w[0], w[i + 1] - w[0])
    return v, [list(range(len(v)))[:: 1 if n @ su > 0 else -1]]


def pietra(mappa, q, caso, mat, giunto, tondo, esce, grossa):
    """un concio consumato: fondo nella malta, spalla, faccia smussata e un po' storta."""
    if area(q) < 0:
        q = q[::-1]
    n, c = len(q), mezzo(q)
    giro = []
    for i in range(n):
        a, b, e = np.array(q[i - 1]), np.array(q[i]), np.array(q[(i + 1) % n])
        la, le = np.linalg.norm(a - b), np.linalg.norm(e - b)
        if la < 0.02 or le < 0.02 or not grossa and caso.random() < 0.72:
            giro.append(tuple(b))
            continue
        s = min(0.3 * la, 0.3 * le, caso.uniform(0.02, 0.075) if grossa else caso.uniform(0.012, 0.04))
        giro += [tuple(b + (a - b) / la * s), tuple(b + (e - b) / le * s)]
    netti = []
    for p in giro:
        if not netti or math.dist(p, netti[-1]) > 0.02:
            netti.append(p)
    if len(netti) > 3 and math.dist(netti[0], netti[-1]) < 0.02:
        netti.pop()
    n = len(netti)
    if n < 3:
        return
    r = min(max(p[0] for p in netti) - min(p[0] for p in netti), max(p[1] for p in netti) - min(p[1] for p in netti)) / 2
    tondo, giunto = min(tondo, r * 0.4), min(giunto, r * 0.25)
    ia, ib = caso.uniform(-0.05, 0.05), caso.uniform(-0.08, 0.05)
    anelli = [(giunto, -0.05, 0), (giunto + tondo * 0.25, esce * 0.55, 0), (giunto + tondo, esce, 1)] if grossa else [(giunto, -0.05, 0), (giunto + tondo, esce, 1)]
    g = 0.012 if grossa else 0.006
    v = []
    for rientra, o, storta in anelli:
        for x, y in netti:
            dx, dy = x - c[0], y - c[1]
            l = math.hypot(dx, dy) or 1
            # rientro in metri misurato sui lati, non sulla diagonale
            k = max(0.35, 1 - rientra * 1.25 / l)
            xx, yy = c[0] + dx * k + caso.uniform(-g, g), c[1] + dy * k + caso.uniform(-g, g)
            v.append(punto(mappa(xx, yy, o + (dx * ia + dy * ib) * storta + (caso.uniform(-g, g) if o > 0 else 0))))
    su = np.array(punto(mappa(*c, 0.1))) - np.array(punto(mappa(*c, 0.0)))
    w = np.array(v[-n:])
    gira = np.cross(w[n // 3] - w[0], w[2 * n // 3] - w[0]) @ su > 0
    f = [list(range(len(v) - n, len(v)))] + [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(len(anelli) - 1) for i in range(n)]
    kit.add(mat, v, f if gira else [k[::-1] for k in f])


def corsi(caso, v0, v1, alti):
    """le quote dei filari: alti(v) = (minimo, massimo)."""
    r = [v0]
    while r[-1] < v1 - 0.08:
        r.append(r[-1] + caso.uniform(*alti(r[-1])))
    k = (v1 - v0) / (r[-1] - v0)
    return [v0 + (a - v0) * k for a in r]


def parete(mappa, u0, u1, v0, v1, seme, fori=(), veri=None, alti=lambda v: (0.26, 0.36), larghi=lambda v: (0.3, 0.6), tinta=None, malta=m.ML, lontano=m.LO, giunto=0.012, tondo=0.022,
           esce=(0.01, 0.04), grossa=lambda v: False, mossi=0.05, stretta=lambda v: 1.0, passo=0.55, lungi=0.95, rientro=0.022, filari=None, salta=None, spigoli=()):
    """la malta, i conci e, per quando si è lontani, la stessa superficie a maglie larghe. fori = dove non vanno pietre (coi conci dell'arco), veri = dove è vuoto davvero."""
    caso = random.Random(SEME * 100 + seme)
    veri = fori if veri is None else veri
    for mat, largo, o, dove in ((malta, passo, -rientro, None), (malta if spigoli else None, passo * 0.9, -0.12, None), (lontano, lungi, 0.008, scultura._LONTANO)):
        if mat is None:
            continue
        nv = max(1, round((v1 - v0) / largo))
        for j in range(nv):
            a, b = v0 + (v1 - v0) * j / nv, v0 + (v1 - v0) * (j + 1) / nv
            nu = max(1, math.ceil((u1 - u0) * max(0.25, stretta((a + b) / 2)) / largo - 0.3))
            vv, ff = [], []
            rotti = [u0 + (u1 - u0) * i / nu for i in range(nu + 1)]
            for w in spigoli:                                                # agli spigoli ci vuole un taglio, se no il foglio li scavalca
                k = min(range(1, nu), key=lambda i: abs(rotti[i] - w)) if nu > 1 else 0
                if k:
                    rotti[k] = w
            for e, f in zip(rotti, rotti[1:]):
                for q in ritaglia(rett(e, f, a, b), veri):
                    x, y = foglio(mat, mappa, q, o)
                    ff += [[k + len(vv) for k in y[0]]]
                    vv += x
            if ff:
                kit.add(mat, vv, ff) if dove is None else dove.append((mat(a) if callable(mat) else mat, vv, ff))
    filari = filari or corsi(caso, v0, v1, alti)
    for j, (a, b) in enumerate(zip(filari, filari[1:])):
        vm = (a + b) / 2
        k = max(0.06, stretta(vm))
        u = u0 - caso.uniform(0, 0.3)
        tagli = []
        while u < u1:
            u += caso.uniform(*larghi(vm)) / k
            tagli.append(u)
        fermi = [u0] + [w for w in spigoli if vm < 3.6] + [u1]
        tagli = sorted([t for t in tagli if min(abs(t - w) for w in fermi) > 0.13 / k and u0 < t < u1] + fermi)
        su = lambda uu, jj, vv: vv if jj in (0, len(filari) - 1) else vv + mossi * onda(uu * 0.55, jj * 3.1, seme)
        for e, f in zip(tagli, tagli[1:]):
            st = caso.uniform(-0.03, 0.03) / k if grossa(vm) else 0
            q = [(e, su(e, j, a)), (f, su(f, j, a)), (f + (st if f < u1 else 0), su(f, j + 1, b)), (e, su(e, j + 1, b))]
            dividi = [q]
            if grossa(vm) and caso.random() < 0.13 and b - a > 0.27:       # ogni tanto due pietre basse al posto di una
                t = caso.uniform(0.4, 0.6)
                l = lambda p, r: (p[0] + (r[0] - p[0]) * t, p[1] + (r[1] - p[1]) * t)
                dividi = [[q[0], q[1], l(q[1], q[2]), l(q[0], q[3])], [l(q[0], q[3]), l(q[1], q[2]), q[2], q[3]]]
            for w in dividi:
                for z in ritaglia(w, fori, 0.008):
                    c = mezzo(z)
                    if salta and salta(c, caso):
                        continue
                    p = mappa(*c, 0.0)
                    g = grossa(c[1])
                    pietra(mappa, z, caso, tinta(p, caso), giunto * (1.5 if g else 1), tondo * (1.7 if g else 1), caso.uniform(*esce) * (1.5 if g else 1), g)


def blocco(mat, v, lontano=False):
    """otto spigoli (quattro sotto, quattro sopra, nello stesso giro), con le facce girate in fuori."""
    c, f = np.mean(v, axis=0), []
    for q in ([0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]):
        w = np.array([v[i] for i in q])
        f.append(q if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) - c) > 0 else q[::-1])
    kit.add(mat, [tuple(map(float, q)) for q in v], f)
    if lontano:
        scultura._LONTANO.append((m.LO if lontano is True else lontano, [tuple(map(float, q)) for q in v], f))


def masso(caso, mat, x0, x1, z0, z1, d0, d1, g=0.02, lontano=False):
    """un blocco squadrato alla buona."""
    t = lambda a: a + caso.uniform(-g, g)
    blocco(mat, [P(t(x), t(z), t(d)) for z in (z0, z1) for x, d in ((x0, d0), (x1, d0), (x1, d1), (x0, d1))], lontano)


def conci_arco(caso, dove, s0, s1, zs, zc, largo, n, a0, a1, tinta, g=0.012, t0=0.0, t1=math.pi, lungo=None, malta=m.ML):
    """i conci di un arco, interi per tutto lo spessore. dove(s, z, a) = punto; a0, a1 = da un filo all'altro del muro."""
    c, a, b = (s0 + s1) / 2, (s1 - s0) / 2, zc - zs
    tagli = [0.0]
    for _ in range(n):
        tagli.append(tagli[-1] + caso.uniform(0.75, 1.25))
    tagli = [t0 + (t1 - t0) * t / tagli[-1] for t in tagli]
    for i, (ta, tb) in enumerate(zip(tagli, tagli[1:])):
        l = largo * caso.uniform(0.86, 1.12) * (lungo(i) if lungo else 1)
        e, tt = (tb - ta) * 0.035, caso.uniform(-g, g)
        ta, tb = ta + e, tb - e
        v = []
        for p in (a0, a1):
            for t, r in ((ta, 0), (tb, 0), (tb, l), (ta, l)):
                v.append(punto(dove(c + (a + r) * math.cos(t) + caso.uniform(-g, g) * 0.5, zs + (b + r) * math.sin(t) + caso.uniform(-g, g) * 0.5, p + (tt if p == a0 else -tt) + caso.uniform(-g, g) * 0.4)))
        blocco(tinta(dove(c + a * math.cos(ta), zs + b * math.sin(ta), (a0 + a1) / 2), caso), v)
    # la malta dietro i giunti, e da lontano l'intradosso intero
    for mat, r, qui, k in ((malta, 0.022, None, 2 * n), (m.LI, 0.0, 1, 9)):
        vv, ff = [], []
        for i in range(k + 1):
            t = t0 + (t1 - t0) * i / k
            vv += [punto(dove(c + (a + r) * math.cos(t), zs + (b + r) * math.sin(t), p)) for p in (a0, a1)]
        for i in range(k):
            f = [2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2]
            w = np.array([vv[q] for q in f])
            centro = np.array(punto(dove(c, zs, (a0 + a1) / 2)))
            ff.append(f if np.cross(w[2] - w[0], w[3] - w[1]) @ (centro - w.mean(axis=0)) > 0 else f[::-1])
        kit.add(mat, vv, ff) if not qui else scultura._LONTANO.append((mat, vv, ff))


def vano(fuori, dentro, mat=m.ML, vetro=None, lontano=True, tv=0.5, fondo=None):
    """le guance di un'apertura fra due giri di punti (x, z, d), e il vetro in mezzo."""
    n = len(fuori)
    a, b = [np.array(punto(q)) for q in fuori], [np.array(punto(q)) for q in dentro]
    v = a + b
    c = (sum(a) + sum(b)) / (2 * n)
    f = []
    for i in range(n):
        q = [i, (i + 1) % n, n + (i + 1) % n, n + i]
        w = np.array([v[k] for k in q])
        f.append(q if np.cross(w[2] - w[0], w[3] - w[1]) @ (c - w.mean(axis=0)) > 0 else q[::-1])
    v = [tuple(map(float, q)) for q in v]
    kit.add(mat, v, f)
    if lontano:
        scultura._LONTANO.append((m.LI, v, f))
    verso = sum(a) / n - sum(b) / n
    for t, mm, doppio in ((tv, vetro, True), (1.0, fondo, False)):
        if mm:
            g = [tuple(map(float, p + (q - p) * t)) for p, q in zip(a, b)]
            w = np.array(g)
            s = sum(np.cross(w[i] - w[0], w[i + 1] - w[0]) for i in range(1, n - 1)) @ verso > 0
            ff = list(range(n)) if s else list(range(n))[::-1]
            kit.add(mm, g, [ff])
            if doppio:
                g2 = [tuple(map(float, np.array(p) - verso / (np.linalg.norm(verso) or 1) * 0.02)) for p in g]
                kit.add(mm, g2, [ff[::-1]])


# ---- le tinte ----------------------------------------------------------------------------------------------------------------
def scegli(caso, pesi):
    t = caso.random() * sum(p for _, p in pesi)
    for k, p in pesi:
        t -= p
        if t <= 0:
            return k
    return pesi[-1][0]


def tinta_fuori(p, caso):
    """carparo arancio in basso, licheni grigi e neri in alto; a tramontana più rosato, in alto tutto grigio."""
    x, z, d = p
    muro = "N" if x < -5.9 and d < -0.1 else "S" if x > 5.9 and d < -0.1 else "W" if d > -0.5 else "E"
    a = d if muro in "NS" else x
    u = onda(a * 0.45, z * 0.5, "WSEN".index(muro) + 1) * 0.55 + onda(a * 1.3, z * 1.3, 9) * 0.25
    s = {"W": 3.5, "S": 2.6, "E": 3.45, "N": 2.9}[muro]
    if muro == "W" and x > 0:
        s -= 0.25
    k = (z - s) / 1.0 + u                                                   # da -3 (terra) a 1 (cima)
    if z > 4.55:
        k += 0.3
    nero = max(0.03, min(0.6, 0.18 + 0.42 * k))
    grigio = max(0.10, min(0.9, 0.38 + 0.5 * k))
    aranc = max(0.0, 0.62 - 0.75 * max(k, -0.5)) * (0.55 if muro == "E" and abs(x) < 2 else 1)
    chiaro = 0.34 if muro in "WS" else 0.55
    return scegli(caso, [(m.NR, nero), (m.GR, grigio), (m.CA if muro != "N" else m.RS, aranc), (m.CH, chiaro * max(0.15, 1 - 0.5 * max(k, 0))), (m.RS, 0.22 * aranc), (m.GI, 0.05)])


def tinta_abside(p, caso):
    """l'abside è la parte più chiara: pietra crema e rosata, i licheni solo in alto e sul fianco di mezzogiorno."""
    k = max(0.0, min(1.0, (p[1] - 2.3 + 0.5 * onda(p[0], p[1], 21)) / 1.1))
    return scegli(caso, [(m.CH, 1.0 - 0.6 * k), (m.RS, 0.45 - 0.3 * k), (m.CA, 0.22 * (1 - k)), (m.GR, 0.16 + 0.8 * k), (m.NR, 0.02 + 0.45 * k), (m.GI, 0.06)])


def tinta_dentro(p, caso):
    x, z, d = p
    u = onda(x * 0.7 + d * 0.5, z * 0.8 + d * 0.3, 21) * 0.7 + onda(x * 2 + d, z * 2 - d, 22) * 0.35
    scuro = max(0.02, 0.10 + 0.55 * u)
    return scegli(caso, [(m.IC, 1.0), (m.IG, scuro * (1.6 if u > 0.15 else 0.4)), (m.IB, 0.20 if z > 1.6 else 0.45), (m.IO, 0.02)])


def tinta_navatella(p, caso):
    return scegli(caso, [(m.IC, 0.8), (m.IB, 0.6), (m.CA, 0.25), (m.IG, 0.10)])


def tinta_arco(p, caso):
    return scegli(caso, [(m.IC, 1.0), (m.IO, 0.10), (m.IB, 0.10), (m.IG, 0.04)])


def tinta_arco_fuori(p, caso):
    return scegli(caso, [(m.CH, 1.0), (m.GI, 0.45), (m.CA, 0.35), (m.GR, 0.5 if p[1] > 3 else 0.2)])


# ---- i muri di fuori ---------------------------------------------------------------------------------------------------------
CIMA = {"SW": 4.78, "NW": 4.58, "SE": 4.60, "NE": 4.80}


def sbalzo(d):
    """quanto il muro vecchio di tramontana esce da quello rifatto sopra."""
    return lin(d, ((-13.2, 0.30), (-6, 0.30), (-2, 0.17), (0, 0.05)))


def spigolo(chi, z):
    t = max(0.0, min(1.0, z / 4.7))
    return {"SW": (6.25 - 0.20 * t, 0.08 - 0.08 * t), "SE": (6.38 - 0.20 * t, -13.16 + 0.06 * t), "NW": (-6.27 + 0.22 * t, 0.08 - 0.08 * t), "NE": (-6.50 + 0.42 * t, -13.16 + 0.06 * t)}[chi]


def muro(a, b, onde, seme):
    """superficie fra due spigoli: u in metri da a verso b, guardando il muro da fuori (a sta a sinistra)."""
    pa, pb = spigolo(a, 2.3), spigolo(b, 2.3)
    L = math.dist(pa, pb)
    n = np.array([-(pb[1] - pa[1]), pb[0] - pa[0]]) / L                        # in fuori: a sinistra di a -> b visto dall'alto con d in su
    centro = np.array([0.0, -6.5])
    if (np.array(pa) - centro) @ n < 0:
        n = -n

    def mappa(u, v, o):
        pa, pb, t = spigolo(a, v), spigolo(b, v), u / L
        o = o + onde * onda(u * 0.5, v * 0.7, seme) * min(1.0, 8 * min(max(t, 0), max(1 - t, 0)) + 0.1)
        return (pa[0] + (pb[0] - pa[0]) * t + n[0] * o, v, pa[1] + (pb[1] - pa[1]) * t + n[1] * o)
    return mappa, L


ALTI = lambda v: (0.38, 0.52) if v < 0.9 else (0.33, 0.45) if v < 2.5 else (0.27, 0.36) if v < 3.5 else (0.20, 0.27)
LARGHI = lambda v: (0.36, 0.95) if v < 0.9 else (0.28, 0.82) if v < 2.6 else (0.28, 0.64)
GROSSE = lambda v: v < 3.3


def muri_fuori():
    k = dict(alti=ALTI, larghi=LARGHI, grossa=GROSSE, tinta=tinta_fuori, lontano=lambda v: m.LO if v < 2.9 else m.LU)
    caso = random.Random(SEME + 5)
    # ponente, la facciata
    M, L = muro("NW", "SW", 0.03, 1)
    U = lambda x: (x + 6.16) / 12.31 * L
    giro = lambda q: [(U(x), z) for x, z in q]
    porta = arco(-0.87, 1.05, 2.55, 3.48, 12)
    cima = [rett(-9, -2.3, 4.72, 9), [(-9, 4.58), (-2.3, 4.72), (-2.3, 9), (-9, 9)], rett(-2.35, -1.93, 4.9, 9), rett(-1.98, -1.28, 5.19, 9), rett(-1.3, 9, 5.44, 9), rett(1.35, 9, 5.28, 9), [(1.64, 4.88), (9, 4.72), (9, 9), (1.64, 9)]]
    fin = rett(-0.16, 0.50, 4.50, 5.34)
    buco = rett(-4.77, -4.30, 1.90, 2.35)
    cassa = [rett(-1.72, -0.80, 2.18, 2.57), rett(0.95, 1.92, 2.14, 2.58), rett(-1.33, 0.0, -1, 2.3), rett(0.0, 1.72, -1, 2.3)]          # mensole e colonne ai lati della porta
    parete(M, -0.05, L + 0.05, -0.12, 5.44, 1, [giro(q) for q in cima + [arco(-1.30, 1.48, 2.55, 3.92, 12, 2.5), rett(-0.87, 1.05, -1, 2.55), fin, buco] + cassa], [giro(q) for q in cima + [porta, fin, buco]], **k)
    W = lambda s, z, a: M(U(s), z, a)
    conci_arco(caso, W, -0.87, 1.05, 2.55, 3.48, 0.44, 11, 0.045, -0.42, tinta_arco_fuori, 0.02, lungo=lambda i: (1.0, 1.75, 1.35, 1.0)[i] if i < 4 else 1)
    vano([W(s, z, -0.02) for s, z in arco(-0.87, 1.05, 2.55, 3.48, 12, ZF - 0.1)], [(s, z, DW) for s, z in arco(-1.02, 1.20, 2.55, 3.55, 12, ZF - 0.1)])
    vano([W(s, z, -0.01) for s, z in buco], [(s, z, DW) for s, z in rett(-4.72, -4.28, 1.88, 2.33)])
    vano([W(s, z, -0.01) for s, z in fin], [(s, z - 0.05, C1.filo("W", s, z - 0.05)) for s, z in fin], m.MG, vetro=m.VT, tv=0.14)
    # le colonne di spoglio e le mensole del portale
    def rocchio(x, d, r, z0, z1, mat, seme):
        c, g = random.Random(seme), []
        n, h = 11, 7
        for j in range(h):
            z = z0 + (z1 - z0) * j / (h - 1)
            g += [P(x + r * c.uniform(0.86, 1.06) * math.cos(2 * math.pi * i / n), z, d + r * c.uniform(0.86, 1.06) * math.sin(2 * math.pi * i / n)) for i in range(n)]
        f = [list(range(n))[::-1], list(range((h - 1) * n, h * n))] + [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(h - 1) for i in range(n)]
        kit.add(mat, g, [q[::-1] for q in f] if np.cross(np.subtract(g[1], g[0]), np.subtract(g[n], g[0])) @ np.subtract(g[0], P(x, z0, d)) < 0 else f)
        scultura._LONTANO.append((m.LO, [g[i] for i in range(n)] + [g[(h - 1) * n + i] for i in range(n)], [[i, (i + 1) % n, n + (i + 1) % n, n + i] if np.cross(np.subtract(g[1], g[0]), np.subtract(g[n], g[0])) @ np.subtract(g[0], P(x, z0, d)) > 0 else [n + i, n + (i + 1) % n, (i + 1) % n, i] for i in range(n)]))
    rocchio(1.37, -0.16, 0.32, 0.28, 2.17, m.CA, 31)
    rocchio(-1.10, -0.16, 0.24, 0.25, 2.20, m.CH, 32)
    masso(caso, m.GI, 0.94, 1.92, 2.17, 2.56, -0.5, 0.10)
    masso(caso, m.CH, -1.55, -0.83, 2.20, 2.55, -0.5, 0.09)
    masso(caso, m.RS, -1.75, -1.50, 2.24, 2.48, -0.4, 0.07)
    masso(caso, m.CH, 1.02, 1.75, -0.05, 0.27, -0.4, 0.13)
    masso(caso, m.RS, -1.45, -0.84, -0.05, 0.25, -0.4, 0.08)
    # mezzogiorno
    M, L = muro("SW", "SE", 0.04, 2)
    U = lambda d: -d / 13.13 * L
    giro = lambda q: [(U(d), z) for d, z in q]
    w1, w2, w3, pp = rett(-2.25, -1.93, 3.66, 4.16), rett(-4.38, -4.12, 3.88, 4.11), rett(-8.72, -8.54, 3.68, 4.02), rett(-8.68, -7.68, 0.48, 2.05)
    cima = [[(-20, 4.60), (20, 5.1), (20, 9), (-20, 9)], [(0.2, CIMA["SW"]), (-13.3, CIMA["SE"]), (-13.3, 9), (0.2, 9)]][1:]
    parete(M, -0.05, L + 0.05, -0.12, 4.79, 2, [giro(q) for q in cima + [w1, w2, w3, pp, rett(-8.95, -6.85, 2.03, 2.42)]], [giro(q) for q in cima + [w1, w2, w3, pp]], **k)
    S = lambda s, z, a: M(U(s), z, a)
    for q in (w1, w2, w3):
        vano([S(s, z, -0.01) for s, z in q], [S(s, z + 0.03, -0.55) for s, z in q], vetro=m.VT, tv=0.55)
    vano([S(s, z, -0.01) for s, z in pp], [(XS, z, s) for s, z in rett(-8.72, -7.62, 0.44, 2.05)])
    masso(caso, m.GI, 6.02, 6.36, 2.04, 2.40, -8.93, -6.88)
    for i in range(7):
        kit.tube(m.FE, (6.05, 0.5, -7.78 - i * 0.133), (6.05, 2.04, -7.78 - i * 0.133), 0.014, seg=5)
    for z in (0.62, 1.9):
        kit.box(m.FE, 6.03, 6.07, z, z + 0.04, -8.67, -7.69)
    masso(caso, m.CH, 6.0, 6.52, 0.38, 0.50, -8.75, -7.62)
    # levante
    M, L = muro("SE", "NE", 0.05, 3)
    U = lambda x: (6.28 - x) / 12.56 * L
    giro = lambda q: [(U(x), z) for x, z in q]
    porta, wp, wn = arco(4.02, 5.38, 1.72, 2.43, 12), arco(4.55, 4.80, 3.66, 3.80, 6, 3.28), arco(-4.06, -3.84, 3.66, 3.78, 6, 2.95)
    abside = rett(-2.05, 2.15, -1, 3.85)
    cima = [[(6.6, CIMA["SE"] - 0.06), (2.6, 4.66), (2.6, 9), (6.6, 9)], [(2.6, 4.70), (-6.7, CIMA["NE"]), (-6.7, 9), (2.6, 9)]]
    parete(M, -0.05, L + 0.05, -0.12, 4.81, 3, [giro(q) for q in cima + [arco(3.58, 5.82, 1.72, 2.88, 12, 1.68), rett(4.02, 5.38, -1, 1.72), wp, wn, abside]], [giro(q) for q in cima + [porta, wp, wn, abside]], **k)
    E = lambda s, z, a: M(U(s), z, a)
    conci_arco(caso, E, 4.02, 5.38, 1.72, 2.43, 0.45, 9, 0.05, -0.45, tinta_arco_fuori, 0.02)
    vano([E(s, z, -0.02) for s, z in arco(4.02, 5.38, 1.72, 2.43, 12, ZF)], [(s, z, DE) for s, z in arco(3.98, 5.40, 1.74, 2.47, 12, ZF)])
    vano([E(s, z, -0.01) for s, z in wp], [(s, z, DE) for s, z in arco(4.52, 4.83, 3.5, 3.66, 6, 3.22)], vetro=m.VT, tv=0.3)
    vano([E(s, z, -0.01) for s, z in wn], [(s, z, DE) for s, z in arco(-4.08, -3.80, 3.5, 3.66, 6, 2.92)], vetro=m.VT, tv=0.3)
    # tramontana: sopra il muro rifatto, liscio e grigio; sotto quello antico, che sporge e finisce sbrecciato
    def NS(u, v, o):
        return (-6.06 - 0.02 * (4.7 - v) - o, v, -u)
    fuori = [[(-0.2, CIMA["NW"]), (13.4, CIMA["NE"]), (13.4, 9), (-0.2, 9)]]
    parete(NS, -0.05, 13.15, 2.75, 4.81, 4, fuori, tinta=lambda p, c: scegli(c, [(m.GR, 1.0), (m.NR, 0.45 if p[1] > 4.2 else 0.22), (m.CH, 0.12)]), alti=lambda v: (0.19, 0.225), larghi=lambda v: (0.32, 0.5), giunto=0.006, tondo=0.008,
           esce=(0.004, 0.012), mossi=0.008, lontano=m.LU, malta=m.GR)
    cresta = lambda u: lin(u, ((0, 2.95), (1.2, 2.72), (2.3, 2.95), (3.4, 2.80), (5.0, 2.98), (6.4, 2.86), (7.6, 3.02), (9.0, 3.02), (10.2, 3.18), (10.9, 3.34), (11.5, 3.62), (12.2, 3.72), (13.2, 3.82)))

    def NB(u, v, o):
        return (-(6.06 + sbalzo(-u) + 0.15 * (1 - v / 3) + o + 0.05 * onda(u * 0.6, v * 0.8, 14) + (0.13 if u > 12.35 else 0)), v, -u)
    passi = [0, 1.2, 2.3, 3.4, 5.0, 6.4, 7.6, 9.0, 10.2, 10.9, 11.5, 12.2, 13.2]
    sopra = [[(a - 0.001, cresta(a)), (b + 0.001, cresta(b)), (b + 0.001, 9), (a - 0.001, 9)] for a, b in zip(passi, passi[1:])]
    parete(NB, -0.05, 13.2, -0.12, 3.85, 5, sopra, **dict(k, larghi=lambda v: (0.30, 0.62), esce=(0.01, 0.055)))
    for a, b in zip(passi, passi[1:]):                                       # la schiena del muro vecchio
        def dorso(u, v, o):
            z = cresta(u)
            q = np.array(NB(u, z, 0.0))
            r = np.array([-6.03, z + 0.17, -u])
            return tuple(q + (r - q) * v + np.array([-0.5, 0.87, 0]) * o)
        parete(dorso, a, b, 0, 1, int(6 + a * 10), tinta=lambda p, c: m.NR if c.random() < 0.6 else m.GR, filari=[0, 1], larghi=lambda v: (0.25, 0.45), lontano=m.LU, esce=(0.0, 0.05), malta=m.NR, rientro=0.0)
    # lo spigolo di nord-est, a blocconi
    for i, (z0, z1) in enumerate(zip((-0.05, 0.55, 1.1, 1.75, 2.35, 2.95, 3.45), (0.55, 1.1, 1.75, 2.35, 2.95, 3.45, 3.95))):
        s = 0.10 * (1 - i / 7)
        masso(caso, (m.GR, m.CH, m.GR, m.RS, m.GR, m.NR, m.NR)[i], -6.62 - s, -5.9, z0 + 0.015, z1 - 0.015, -13.24 - s * 0.5, -12.42 - 0.1 * (i % 2), 0.03, m.LU if i > 4 else True)


def superellisse(c, a, b, n):
    """giro arrotondato attorno a c: rende punto(fi, o) -> (x, d)."""
    def q(f, o=0.0):
        co, se = math.cos(f), math.sin(f)
        r = (abs(co / a) ** n + abs(se / b) ** n) ** (-1 / n) + o
        return c[0] + co * r, c[1] + se * r
    return q


def lungo(q, f0, f1, n=240):
    """tabella metri -> angolo lungo un giro."""
    f = np.linspace(f0, f1, n)
    p = np.array([q(t) for t in f])
    s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    return lambda u: float(np.interp(u, s, f)) if 0 <= u <= s[-1] else float(f0 + (u / s[-1]) * (f1 - f0)), lambda t: float(np.interp(t, f, s)), float(s[-1])


APS = superellisse((0.0, -13.05), 2.15, 1.76, 2.7)


def fondo_abside(x, z):
    """la d del catino di dentro in (x, z)."""
    a, t = (TRIO[1] - TRIO[0]) / 2, math.asin(max(0.0, min(1.0, (z - 2.0) / (TRIO[3] - TRIO[2]))))
    return DE - 0.08 - 1.70 * math.sqrt(max(0.0, math.cos(t) ** 2 - ((x - (TRIO[0] + TRIO[1]) / 2) / a) ** 2))


def abside_fuori():
    caso = random.Random(SEME + 7)
    fi, me, L = lungo(APS, math.pi, 2 * math.pi)

    def M(u, v, o):
        f = fi(u)
        x, d = APS(f, o - 0.035 * v + 0.03 * onda(u * 0.8, v, 41))
        return x, v, d
    U = lambda x: me(math.pi * 1.5 + math.atan2(x, 1.74))
    giro = lambda q: [(U(x), z) for x, z in q]
    bif = [arco(-0.48, -0.08, 2.52, 2.69, 6, 1.87), arco(0.14, 0.52, 2.52, 2.69, 6, 1.87)]
    veri = [giro(q) for q in bif]
    k = dict(alti=lambda v: (0.34, 0.44) if v < 0.8 else (0.2, 0.28) if v < 1.35 else (0.34, 0.42) if v < 1.9 else (0.22, 0.30), larghi=lambda v: (0.3, 0.62), grossa=lambda v: v < 2.9, tinta=tinta_abside)
    parete(M, -0.05, L + 0.05, -0.12, 3.80, 11, veri + [giro(rett(-0.1, 0.16, 1.87, 2.6))], veri + [giro(rett(-0.1, 0.16, 1.87, 2.6))], lontano=lambda v: m.LO if v < 2.6 else m.LU, **k)
    A = lambda s, z, a: M(U(s), z, a)
    for q, r in zip(bif, (arco(-0.5, -0.06, 2.5, 2.72, 6, 1.87), arco(0.12, 0.56, 2.5, 2.72, 6, 1.87))):
        vano([A(s, z, -0.01) for s, z in q], [(s, z, fondo_abside(s, z)) for s, z in r], vetro=m.VT, tv=0.35)
        for s in (0.35,):
            sm = (q[0][0] + q[1][0]) / 2
            p = A(sm, 2.0, -0.24)
            kit.box(m.FE, p[0] - 0.012, p[0] + 0.012, 1.87, 2.66, p[2] - 0.012, p[2] + 0.012)
    masso(caso, m.CH, -0.075, 0.135, 1.84, 2.36, -14.72, -14.45, 0.008)
    masso(caso, m.CH, -0.15, 0.20, 2.34, 2.57, -14.82, -14.40, 0.012)
    for s in (-1.32, 1.34):                                                 # le due lesene, di blocchi uno sull'altro
        z = -0.05
        while z < 3.0:
            h = caso.uniform(0.3, 0.46)
            h = 3.05 - z if z + h > 2.9 else h
            c = np.array(A(s, z + h / 2, 0.0))
            n = np.array(A(s, z + h / 2, 0.1)) - c
            n /= np.linalg.norm(n)
            t = np.array([-n[2], 0, n[0]])
            l, e = caso.uniform(0.27, 0.34) + (0.06 if z < 0.2 else 0), caso.uniform(0.10, 0.17) + (0.10 if z < 0.2 else 0)
            v = []
            for zz in (z + 0.012, z + h - 0.012):
                for a, b in ((-l, -0.1), (l, -0.1), (l * 0.93, e), (-l * 0.93, e)):
                    q = c + t * (a + caso.uniform(-0.02, 0.02)) + n * (b + caso.uniform(-0.02, 0.02))
                    v.append(P(float(q[0]), zz, float(q[2])))
            blocco(tinta_abside(tuple(c), caso), v, True if z < 2.4 else m.LU)
            z += h
    # il tetto: lastre scure e la calotta di calce
    giri = [[APS(math.pi + math.pi * i / 18, -0.13 - r) for i in range(19)] for r in (0.0, 0.42)]
    for g, h, mat in ((giri, (3.79, 3.83), m.NR),):
        v = [P(x, z + 0.02 * onda(x * 3, d * 3), d) for r, z in zip(g, h) for x, d in r]
        v += [P(x, 3.88, -12.9) for x, _ in giri[1]]
        f = [[j * 19 + i, j * 19 + i + 1, (j + 1) * 19 + i + 1, (j + 1) * 19 + i] for j in range(2) for i in range(18)]
        f = [q if np.cross(np.subtract(v[q[1]], v[q[0]]), np.subtract(v[q[3]], v[q[0]]))[2] > 0 else q[::-1] for q in f]
        kit.add(mat, v, f)
        scultura._LONTANO.append((m.LU, v, f))
    calotta(0.05, -13.15, 1.45, 1.30, 3.78, 4.20, limite=-12.95)


def calotta(x, d, a, b, z0, z1, giri=6, n=24, limite=99.0):
    v = []
    for j in range(giri):
        t = j / giri
        for i in range(n):
            co, se = math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)
            r = min(1 - t, (limite - d) / (b * se) * (1 - t * 0.5) if se > 0.01 else 9)      # dove c'è il muro la calotta si ferma
            v.append(P(x + a * r * co, z0 + (z1 - z0) * (1 - r * r) + 0.012 * onda(i * 0.9, j * 1.1, 51), d + b * r * se))
    v.append(P(x, z1, d))
    f = [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(giri - 1) for i in range(n)] + [[(giri - 1) * n + i, (giri - 1) * n + (i + 1) % n, giri * n] for i in range(n)]
    f = [q if np.cross(np.subtract(v[q[1]], v[q[0]]), np.subtract(v[q[-1]], v[q[0]]))[2] > 0 else q[::-1] for q in f]
    kit.add(m.CE, v, f)


TAMB = (((-0.02, -2.80), 2.98, 2.30, 3.6, 6.34), ((-0.13, -9.70), 2.76, 2.95, 3.8, 6.36))


def tamburi():
    for i, (c, a, b, n, z1) in enumerate(TAMB):
        q = superellisse(c, a, b, n)
        f0 = math.pi if i else math.pi / 2                                   # dove comincia il giro: lontano dai fori
        fi, me, L = lungo(q, f0, f0 + 2 * math.pi)

        def M(u, v, o, q=q, fi=fi, i=i, z1=z1):
            base = 0.11 * max(0.0, 1 - max(0.0, v - 4.85) / 0.25) if i else 0.05 * max(0.0, 1 - (v - 4.5) / 0.3)
            x, d = q(fi(u), o + base - 0.05 * (v - 4.6) + 0.02 * onda(u * 0.7, v, 60 + i))
            return x, v, d

        def U(x, d, c=c, me=me, f0=f0):
            f = math.atan2(d - c[1], x - c[0])
            while f < f0 - 1e-9:
                f += 2 * math.pi
            return me(f)
        dietro = [(U(s, -6.73 if i else -5.10), z) for s, z in rett(-2.15, 2.1, 4, 4.97)]           # fra i due tamburi c'è il dorso della navata
        if i:
            fori = [dietro, [(U(s, -12.6), z) for s, z in arco(-0.12, 0.14, 5.34, 5.47, 6, 4.86)], [(U(2.6, d), z) for d, z in arco(-9.58, -9.32, 5.34, 5.46, 6, 4.95)]]
        else:
            fori = [dietro, [(U(2.75, d), z) for d, z in rett(-2.98, -2.62, 4.74, 5.06)], [(U(-2.95, d), z) for d, z in rett(-2.98, -2.62, 4.74, 5.06)], [(0, 4), (1.3, 4), (1.3, 5.35), (0, 5.35)], [(L - 1.3, 4), (L, 4), (L, 5.35), (L - 1.3, 5.35)]]
        tin = lambda p, cc: scegli(cc, [(m.GR, 1.0), (m.NR, 0.75 if p[1] > 5.7 or p[1] < 5.0 else 0.45), (m.CH, 0.55 if p[1] < 6 else 0.25), (m.RS, 0.12)])
        parete(M, 0, L, 4.42, z1, 20 + i, fori, alti=lambda v: (0.19, 0.25), larghi=lambda v: (0.28, 0.5), tinta=tin, lontano=m.LU, mossi=0.02, passo=0.6, lungi=0.8, grossa=lambda v: v < 4.9, esce=(0.012, 0.035))
        # il cordolo di lastre in cima e la calotta
        k = 36
        for r0, r1, h0, h1, mat in ((-0.04, 0.34, z1 + 0.005, z1 + 0.05, m.NR), (0.34, 0.60, z1 + 0.05, z1 + 0.10, m.CE)):
            v = [P(x, z + 0.015 * onda(t * 0.8, z, 62), d) for r, z in ((r0, h0), (r1, h1)) for t in range(k) for x, d in [q(2 * math.pi * t / k, -r - 0.08)]]
            f = [[t, (t + 1) % k, k + (t + 1) % k, k + t] for t in range(k)]
            f = [w if np.cross(np.subtract(v[w[1]], v[w[0]]), np.subtract(v[w[3]], v[w[0]]))[2] > 0 else w[::-1] for w in f]
            kit.add(mat, v, f)
            scultura._LONTANO.append((m.LU if mat == m.NR else m.CE, v, f))
        calotta(c[0], c[1], a - 0.58, b - 0.58, z1 + 0.03, 7.36 if i else 6.62)
        if i:
            vano([M(U(s, -12.6), z, -0.01) for s, z in arco(-0.12, 0.14, 5.34, 5.47, 6, 4.86)], [(s, z, C2.filo("E", s, z)) for s, z in arco(-0.14, 0.16, 5.40, 5.62, 6, 4.86)], m.MG, vetro=m.VT, tv=0.3)
            vano([M(U(2.6, d), z, -0.01) for d, z in arco(-9.58, -9.32, 5.34, 5.46, 6, 4.95)], [(C2.filo("S", d, z), z, d) for d, z in arco(-9.62, -9.28, 5.40, 5.60, 6, 4.95)], m.MG, vetro=m.VT, tv=0.3)
            # il pluviale di coppi sullo spigolo di sud-est
            for j in range(4):
                x, d = q(-math.pi * 0.24, 0.05 + 0.02 * (j % 2) - 0.045 * (4.8 + j * 0.4 - 4.6))
                masso(random.Random(j), m.TE, x - 0.09, x + 0.09, 4.72 + j * 0.42, 5.13 + j * 0.42, d - 0.08, d + 0.08, 0.008)
        else:
            for s in (1, -1):
                X = 2.75 if s > 0 else -2.95
                vano([M(U(X, d), z, -0.01) for d, z in rett(-2.98, -2.62, 4.74, 5.06)], [(C1.filo("S" if s > 0 else "N", d, z), z, d) for d, z in rett(-2.98, -2.62, 4.36, 4.72)], m.MG, vetro=m.VT, tv=0.2)


def tetto():
    """il lastrico dei fianchi a filo dei muri, lastre sul bordo, il dorso della navata fra i due tamburi."""
    def q(x, d):
        s, t = (x + 6.1) / 12.2, -d / 13.1
        return (CIMA["NW"] * (1 - s) + CIMA["SW"] * s) * (1 - t) + (CIMA["NE"] * (1 - s) + CIMA["SE"] * s) * t - 0.035
    buchi = []
    for c, a, b, n, _ in TAMB:
        k = superellisse(c, a, b, n)
        buchi.append([(x, -d) for x, d in (k(2 * math.pi * i / 16, -0.1) for i in range(16))])
    parete(lambda u, v, o: (u, q(u, -v) + 0.012 * onda(u, v, 70) + o, -v), -6.04, 6.1, 0.02, 13.08, 69, [rett(-9, 9, -1, 20)], buchi, malta=m.TT, lontano=m.TT, passo=1.1, lungi=2.2, rientro=0.0)
    tin = lambda p, c: m.NR if c.random() < 0.55 else m.GR
    for a, b in (((-6.04, 0), (-2.35, 0)), ((1.64, 0), (6.1, 0)), ((6.13, 0), (6.16, -13.1)), ((6.16, -13.08), (-6.05, -13.08)), ((-6.04, -13.1), (-6.04, 0))):
        a, b = np.array(a, float), np.array(b, float)
        L = np.linalg.norm(b - a)
        t = (b - a) / L
        n = np.array([-t[1], t[0]])
        if (a + t * L / 2 + n - np.array([0, -6.5])) @ (a + t * L / 2 + n - np.array([0, -6.5])) > (a + t * L / 2 - np.array([0, -6.5])) @ (a + t * L / 2 - np.array([0, -6.5])):
            n = -n

        def M(u, v, o, a=a, t=t, n=n):
            p = a + t * u + n * v
            return p[0], q(p[0], p[1]) + 0.01 + o, p[1]
        parete(M, 0, L, 0.0, 0.34, int(70 + L * 3), tinta=tin, filari=[0, 0.34], larghi=lambda v: (0.35, 0.6), malta=None, lontano=None, esce=(0.01, 0.035))
    z = 4.98
    for x0, x1, d0, d1, zz in ((-2.25, 2.2, -6.58, -4.95, z), (-2.3, 1.62, -0.85, -0.45, 4.86), (-1.9, 1.62, -0.85, -0.45, 5.15), (-1.27, 1.33, -0.85, -0.45, 5.40)):
        for xa, xb, zb in ((x0, x1, zz),) if d0 < -4 else ((x0, -0.17, zz), (0.51, x1, zz)):      # a ponente si lascia libera la finestrina
            g = [P(x, h, d) for h in (4.55, zb) for x, d in ((xa, d0), (xb, d0), (xb, d1), (xa, d1))]
            blocco(m.TT if d0 < -4 else m.GR, g, m.LU)
    for x, d, s in ((6.0, -13.05, 1), (-6.0, -13.0, -1)):                     # i doccioni di coccio rotti
        kit.tube(m.TE, (x - 0.1 * s, 4.50, d + 0.05), (x + 0.16 * s, 4.44, d - 0.24), 0.075, 0.07, seg=7)


# ---- dentro ------------------------------------------------------------------------------------------------------------------
class Campata:
    """una campata: quadrata in basso, tonda in alto. u = metri lungo il giro di base (dallo spigolo di nord-ovest), v = metri salendo."""

    def __init__(self, d0, d1, sposta, sesto, quadro):
        self.c0, self.a, self.b, self.sposta, self.sesto, self.quadro = (d0 + d1) / 2, XA, abs(d1 - d0) / 2, sposta, sesto, quadro
        zz = np.linspace(-0.2, sesto[-1][0], 400)
        r = np.array([lin(z, sesto) for z in zz]) * self.a
        v = np.concatenate([[0], np.cumsum(np.hypot(np.diff(zz), np.diff(r)))]) - 0.2
        self.zz, self.vv = zz, v
        # il giro parte dallo spigolo di nord-ovest (x meno, d più) e va verso tramontana, levante, mezzogiorno, ponente
        self.f0 = math.atan2(self.b, -self.a)
        self.fi, self.me, self.L = lungo(lambda f: self._sez(f, 0.3), self.f0, self.f0 + 2 * math.pi, 720)
        self.cima = float(v[-1])

    def z(self, v):
        return float(np.interp(v, self.vv, self.zz))

    def v(self, z):
        return float(np.interp(z, self.zz, self.vv))

    def _sez(self, f, z):
        n = lin(z, self.quadro)
        s = lin(z, self.sesto)
        co, se = math.cos(f), math.sin(f)
        r = (abs(co / self.a) ** n + abs(se / self.b) ** n) ** (-1 / n) * s
        return co * r, self.c0 + self.sposta * max(0.0, min(1.0, (z - 3.2) / 2)) + se * r

    def _p(self, u, v):
        z = self.z(v)
        x, d = self._sez(self.fi(u), z)
        return np.array([x, z, d])

    def mappa(self, u, v, o):
        u, v = max(0.0, min(self.L, u)), max(-0.19, min(self.cima - 0.001, v))
        p = self._p(u, v)
        a, b = self._p(max(0, u - 0.06), v), self._p(min(self.L, u + 0.06), v)
        c, e = self._p(u, max(-0.19, v - 0.08)), self._p(u, min(self.cima, v + 0.08))
        n = np.cross(b - a, e - c)
        l = np.linalg.norm(n)
        if l < 1e-9:
            return tuple(p)
        n = n / l
        if n @ (np.array([0, min(3.0, p[1]), self.c0]) - p) < 0:
            n = -n
        return tuple(p + n * (o + 0.015 * onda(u * 0.7, v * 0.9, 80 + int(-self.c0))))

    def u(self, lato, s, z):
        """u del punto che sta su un lato (N, E, S, W) alla coordinata s (d per N e S, x per E e W) e quota z."""
        f = {"N": math.pi, "E": 1.5 * math.pi, "S": 2 * math.pi, "W": 2.5 * math.pi}[lato]
        k = 2 if lato in "NS" else 0
        gg = np.linspace(f - 0.75 * math.pi / 2, f + 0.75 * math.pi / 2, 90)
        q = np.array([self._sez(g, z)[1 if k else 0] for g in gg])
        # solo il tratto attorno al centro del lato dove la coordinata cresce (o cala) sempre
        if q[0] > q[-1]:
            gg, q = gg[::-1], q[::-1]
        i0, i1 = int(np.argmin(q)), int(np.argmax(q))
        g = float(np.interp(s, q[i0:i1 + 1], gg[i0:i1 + 1]))
        return self.me(g)

    def filo(self, lato, s, z):
        """la coordinata che manca (x per N e S, d per E e W) del punto della parete in (s, z)."""
        c, l = (self.c0, self.b) if lato in "NS" else (0.0, self.a)          # oltre lo spigolo la parete gira: vale l'ultimo punto buono
        s = max(c - l * 0.93, min(c + l * 0.93, s))
        p = self._p(self.u(lato, s, z), self.v(z))
        return float(p[0] if lato in "NS" else p[2])

    def foro(self, lato, q):
        return [(self.u(lato, s, max(0.0, z)), self.v(z)) for s, z in q]


C1 = Campata(DW, D1, 0.0, ((-0.2, 1.0), (3.0, 1.0), (3.6, 0.965), (4.2, 0.89), (4.8, 0.775), (5.3, 0.64), (5.75, 0.47), (6.1, 0.27), (6.28, 0.09)), ((2.3, 14), (3.0, 6), (3.8, 3.2), (4.6, 2.3), (5.4, 2.0)))
C2 = Campata(D2, DE, -0.35, ((-0.2, 1.0), (3.2, 1.0), (3.9, 0.965), (4.6, 0.875), (5.2, 0.765), (5.8, 0.62), (6.3, 0.455), (6.7, 0.27), (6.92, 0.08)), ((2.6, 14), (3.4, 6), (4.2, 3.2), (5.0, 2.3), (5.8, 2.0)))
# gli archi fra navata e navatelle: lato, da d a d, imposta, chiave
ARCHI = ((C1, "S", -3.06, -1.62, 2.10, 2.84), (C1, "S", -4.66, -3.52, 1.98, 2.55), (C1, "N", -3.14, -1.62, 1.84, 2.60), (C1, "N", -4.62, -3.60, 1.84, 2.38),
         (C2, "S", -7.66, -6.35, 1.86, 2.52), (C2, "S", -10.20, -8.75, 1.80, 2.52), (C2, "N", -8.20, -6.35, 2.16, 3.08), (C2, "N", -11.20, -9.20, 2.18, 3.18))
TRAV = (-1.92, 1.95, 1.96, 3.92)                                             # l'arco fra le campate: x, x, imposta, chiave
TRIO = (-1.90, 2.15, 2.0, 3.97)                                              # quello dell'abside


def navata():
    caso = random.Random(SEME + 9)
    k = dict(alti=lambda v: (0.34, 0.44) if v < 1.6 else (0.25, 0.33) if v < 3.4 else (0.20, 0.27), larghi=lambda v: (0.42, 0.8) if v < 1.6 else (0.3, 0.6) if v < 3.4 else (0.24, 0.46), tinta=tinta_dentro, malta=m.MG, lontano=m.LI,
             giunto=0.012, tondo=0.015, esce=(0.006, 0.024), mossi=0.03, passo=0.5, lungi=0.8)
    for C in (C1, C2):
        fori, veri = [], []
        for cc, lato, a, b, zs, zc in ARCHI:
            if cc is C:
                veri.append(C.foro(lato, arco(a, b, zs, zc, 10, 0.0)))
                fori.append(C.foro(lato, arco(a - 0.30, b + 0.30, zs, zc + 0.32, 10, zs - 0.02)))
                fori.append(C.foro(lato, rett(a - 0.02, b + 0.02, 0.0, zs)))
        if C is C1:
            for s in (-3.32, -3.38):                                         # sopra la colonna non c'è muro fino all'imposta
                lato = "S" if s == -3.32 else "N"
                q = C.foro(lato, rett(-3.62, -3.04, 0.0, 2.03 if lato == "S" else 1.84))
                fori.append(q)
                veri.append(q)
            legno = arco(-1.02, 1.20, 2.55, 3.55, 12, 0.0)
            w = rett(-0.16, 0.50, 4.45, 5.29)
            for q in (legno, w):
                veri.append(C.foro("W", q))
            fori += [C.foro("W", arco(-1.42, 1.62, 2.55, 3.72, 12, 2.5)), C.foro("W", rett(-1.02, 1.20, 0.0, 2.55)), C.foro("W", w)]
            for lato in "NS":
                q = C.foro(lato, rett(-2.98, -2.62, 4.36, 4.72))
                fori.append(q)
                veri.append(q)
            lt = "E"
        else:
            lt = "W"
            veri += [C.foro("E", arco(*TRIO, 12, 0.0)), C.foro("E", arco(-0.14, 0.16, 5.40, 5.62, 6, 4.86)), C.foro("S", arco(-9.62, -9.28, 5.40, 5.60, 6, 4.95))]
            fori += [C.foro("E", arco(TRIO[0] - 0.42, TRIO[1] + 0.42, 2.0, 4.42, 12, 1.96)), C.foro("E", rett(TRIO[0], TRIO[1], 0.0, 2.0))] + veri[-2:]
            for lato, a, b in (("S", -12.05, -10.95), ("N", -12.15, -11.55)):  # le rientranze basse vicino all'abside
                q = rett(a, b, 0.0, 1.12)
                veri.append(C.foro(lato, q))
                fori.append(veri[-1])
                s = 1 if lato == "S" else -1
                vano([(C2.filo(lato, d, z) + 0.03 * s, z, d) for d, z in rett(a, b, 0.2, 1.12)], [(s * (XA + 0.34), z, d) for d, z in rett(a, b, 0.2, 1.06)], mat=m.IB, fondo=m.IB)
        veri.append(C.foro(lt, arco(*TRAV, 12, 0.0)))
        fori += [C.foro(lt, arco(TRAV[0] - 0.5, TRAV[1] + 0.5, TRAV[2], 4.46, 12, TRAV[2] - 0.02)), C.foro(lt, rett(TRAV[0], TRAV[1], 0.0, TRAV[2]))]
        sf = lambda v, C=C: lin(C.z(v), C.sesto)
        parete(C.mappa, 0, C.L, 0.22, C.cima - 0.01, 31 if C is C1 else 32, fori, veri, stretta=sf, spigoli=sorted(C.me(a) for a in (math.atan2(-C.b, -C.a) + 2 * math.pi, math.atan2(-C.b, C.a) + 2 * math.pi, math.atan2(C.b, C.a) + 2 * math.pi)), **k)
        x, d = C._sez(0.0, C.zz[-1])[0], C.c0 + C.sposta                      # la pietra in chiave
        z = C.zz[-1]
        masso(caso, m.IO, -0.30, 0.30, z - 0.05, z + 0.2, d - 0.22, d + 0.22, 0.03, m.LI)
    # gli archi, interi per tutto lo spessore
    for C, lato, a, b, zs, zc in ARCHI:                                      # un capo sulla parete della campata, l'altro sul filo della navatella
        s = 1 if lato == "S" else -1
        n = max(6, round((b - a) * 5.2))
        col = (0, 1) if C is C1 and a > -3.2 else (n - 2, n - 1) if C is C1 else ()      # verso la colonna i due archi si toccano
        conci_arco(caso, lambda q, z, p, s=s, C=C, lato=lato: (C.filo(lato, q, z) * (1 - p) + s * XB * p, z, q), a, b, zs, zc, 0.32, n, -0.03, 1.03, tinta_arco, malta=m.MG, lungo=lambda i, n=n, lato=lato, col=col: 0.62 if n - 1 - i in col else 1)
    meta = (D1 + D2) / 2
    for C, lato, l, z, n in ((C1, "E", 0.52, 0.0, 17), (C2, "W", 0.50, 0.045, 16)):      # l'arco doppio fra le campate
        conci_arco(caso, lambda q, zz, p, C=C, lato=lato: (q, zz, meta * (1 - p) + C.filo(lato, q, zz) * p), TRAV[0] - z, TRAV[1] + z, TRAV[2], TRAV[3] + z, l, n, 0.005, 1.05, tinta_arco, malta=m.MG)
    conci_arco(caso, lambda q, zz, p: (q, zz, (DE - 0.16) * (1 - p) + C2.filo("E", q, zz) * p), *TRIO, 0.45, 17, 0.0, 1.10, lambda p, c: scegli(c, [(m.IC, 1), (m.IB, 0.6), (m.IG, 0.3)]), malta=m.MG)
    # le spalle dei passaggi: fianchi dei pilastri fra un arco e l'altro
    kp = dict(alti=lambda v: (0.36, 0.5), larghi=lambda v: (0.45, 0.85), tinta=lambda p, c: scegli(c, [(m.IC, 1.0), (m.IB, 0.5), (m.IG, 0.15)]), malta=m.MG, lontano=m.LI, grossa=lambda v: True, esce=(0.015, 0.05), rientro=0.01)

    def spalla(p0, p1, n, z1, seme):
        p0, p1, n = np.array(p0, float), np.array(p1, float), np.array(n, float)
        L = np.linalg.norm(p1 - p0)
        parete(lambda u, v, o: ((p0 + (p1 - p0) * u / L + n * o)[0], v, (p0 + (p1 - p0) * u / L + n * o)[1]), -0.02, L + 0.02, 0.24, z1, seme, **kp)
    j = 100
    for C, lato, a, b, zs, zc in ARCHI:
        s = 1 if lato == "S" else -1
        for d, n in ((a, 1), (b, -1)):
            if C is C1 and -3.7 < d < -3.0:
                continue                                                     # lì c'è la colonna
            j += 1
            spalla((s * XA, d), (s * XB, d), (0, n), zs, j)
    for s, x in ((1, TRAV[1]), (-1, TRAV[0])):
        j += 1
        spalla((x, D1), (x, D2), (-s, 0), TRAV[2], j)
    for a, b, n, z1, j in (((-0.87, -0.04), (-1.02, DW), (1, 0), 2.55, 190), ((1.05, -0.04), (1.20, DW), (-1, 0), 2.55, 191), ((4.02, -13.12), (3.98, DE), (1, 0), 1.72, 192), ((5.38, -13.12), (5.40, DE), (-1, 0), 1.72, 193)):
        spalla(a, b, n, z1, j)
    for d, n in ((-8.70, 1), (-7.65, -1)):
        spalla((6.18, d), (XS, d), (0, n), 2.05, 196 + n)
    # i muri agli spigoli dell'abside e le mensole d'imposta
    for s, x0, x1 in ((-1, TRIO[0] - 0.03, TRIO[0]), (1, TRIO[1], TRIO[1] + 0.03)):
        for d0, d1 in ((D1 + 0.06, D1 - 0.45), (D2 + 0.45, D2 - 0.06)):
            x = TRAV[1] if s > 0 else TRAV[0]
            masso(caso, m.IO if d0 > D1 else m.IC, min(x - 0.05 * s, x + 0.42 * s), max(x - 0.05 * s, x + 0.42 * s), TRAV[2] - 0.27, TRAV[2], d1, d0, 0.012)
    # le colonne antiche coi capitelli di riuso
    for x, d, r, zt, zc, mat in ((3.22, -3.30, 0.245, 1.50, 2.05, m.IO), (-3.24, -3.38, 0.25, 1.46, 1.86, m.IC)):
        n, g = 32, []
        quote = (ZF, ZF + 0.05, 0.9, zt - 0.02, zt)
        for z in quote:
            rr = r * (1.0 - 0.06 * (z - ZF))
            g += [P(x + rr * (1 if i % 2 else 0.84) * math.cos(2 * math.pi * i / n), z, d + rr * (1 if i % 2 else 0.84) * math.sin(2 * math.pi * i / n)) for i in range(n)]
        f = [[k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i] for k in range(len(quote) - 1) for i in range(n)]
        o = np.subtract(g[0], P(x, ZF, d))
        kit.add(mat, g, f if np.cross(np.subtract(g[1], g[0]), np.subtract(g[n], g[0])) @ o > 0 else [q[::-1] for q in f])
        scultura._LONTANO.append((m.LI, [g[i] for i in range(0, n, 4)] + [g[(len(quote) - 1) * n + i] for i in range(0, n, 4)], [[i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i] if np.cross(np.subtract(g[1], g[0]), np.subtract(g[n], g[0])) @ o > 0 else [8 + i, 8 + (i + 1) % 8, (i + 1) % 8, i] for i in range(8)]))
        for z0, z1, l0, l1 in ((zt, zt + 0.07, 0.27, 0.28), (zt + 0.07, zc - 0.16, 0.27, 0.345), (zc - 0.16, zc, 0.36, 0.37)):
            blocco(mat, [P(x + a * l, z, d + b * l) for z, l in ((z0, l0), (z1, l1)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], m.LI)
        sg = 1 if x > 0 else -1                                              # il cuscino fra il capitello e i due archi
        a, b = (-3.52, -3.06) if x > 0 else (-3.60, -3.14)
        blocco(m.IC, [P(sg * xx, z, dd) for z, e in ((zc - 0.01, 0.0), (zc + 0.12, 0.03)) for xx, dd in ((XA - 0.01, a - e), (XB + 0.01, a - e), (XB + 0.01, b + e), (XA - 0.01, b + e))], m.LI)


def navatelle():
    """le navatelle coperte a mezza botte: bassa sul muro di fuori, alta su quello della navata."""
    caso = random.Random(SEME + 11)
    k = dict(alti=lambda v: (0.28, 0.42), larghi=lambda v: (0.35, 0.7), tinta=tinta_navatella, malta=m.MG, lontano=m.LI, esce=(0.006, 0.03), tondo=0.016, mossi=0.04, passo=0.6, lungi=1.1)
    for s, xf in ((1, XS), (-1, -XN)):
        sg = 50 if s > 0 else 60
        W, H = xf - XB, 1.95
        n = 40
        tt = np.linspace(0, math.pi / 2, n)
        cur = np.array([(xf - W * (1 - math.cos(t)), ZV + H * math.sin(t)) for t in tt])
        sv = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(cur, axis=0).T))])
        LV = float(sv[-1])

        def botte(u, v, o, s=s, cur=cur, sv=sv, LV=LV):
            w = max(0.0, v - LV)
            v = max(0.0, min(LV, v))
            x, z = float(np.interp(v, sv, cur[:, 0])), float(np.interp(v, sv, cur[:, 1]))
            a, b = max(0, v - 0.05), min(LV, v + 0.05)
            t = np.array([np.interp(b, sv, cur[:, 0]) - np.interp(a, sv, cur[:, 0]), np.interp(b, sv, cur[:, 1]) - np.interp(a, sv, cur[:, 1])])
            t /= np.linalg.norm(t)
            return s * (x - w - t[1] * o), z + t[0] * o, -u                       # in dentro: a sinistra salendo
        fuori = lambda u, v, o, s=s, xf=xf: (s * (xf - o), v, -u)
        dentro = lambda u, v, o, s=s: (s * (XB + o), v, -u)
        pdoor = [[(-d, z) for d, z in rett(-8.72, -7.62, 0.0, 2.05)]] if s > 0 else []
        for i, (d0, d1) in enumerate(((DW, D1 - 0.16), (D2 + 0.16, DE))):
            parete(fuori, -d0 - 0.05, -d1 + 0.05, 0.22, ZV, sg + i, pdoor, **k)
            parete(botte, -d0 - 0.06, -d1 + 0.06, 0.0, LV + 0.07, sg + 2 + i, **dict(k, alti=lambda v: (0.24, 0.34), larghi=lambda v: (0.3, 0.55), tinta=lambda p, c: scegli(c, [(m.IC, 1), (m.IB, 0.25), (m.IG, 0.12)])))
            veri, fori = [], []
            for C, lato, a, b, zs, zc in ARCHI:
                if (lato == "S") == (s > 0) and (C is C1) == (i == 0):
                    giro = lambda q: [(-d, z) for d, z in q]
                    veri.append(giro(arco(a, b, zs, zc, 10, 0.0)))
                    fori += [giro(arco(a - 0.30, b + 0.30, zs, zc + 0.32, 10, zs - 0.02)), giro(rett(a - 0.02, b + 0.02, 0.0, zs))]
            if i == 0:
                q = [(-d, z) for d, z in rett(-3.62, -3.04, 0.0, 2.03 if s > 0 else 1.84)]
                veri.append(q)
                fori.append(q)
            parete(dentro, -d0 - 0.04, -d1 + 0.04, 0.22, ZV + H, sg + 4 + i, fori, veri, **k)
        # testate, coi fori sotto la curva
        sopra = []
        for a, b in zip(cur[::6], list(cur[6::6]) + [cur[-1]]):
            t = np.array(b) - a
            if np.linalg.norm(t) < 1e-3:
                continue
            t /= np.linalg.norm(t)
            g = np.array([-t[1], t[0]])                                      # dentro la volta
            p, q = a - t * 6 - g * 0.09, b + t * 6 - g * 0.09
            sopra.append([tuple(p), tuple(q), tuple(q - g * 8), tuple(p - g * 8)])
        gira = lambda q: [(x, z) for x, z in q]
        if s > 0:
            ove, est, er = [], [arco(3.98, 5.40, 1.74, 2.47, 12, 0.0), arco(4.52, 4.83, 3.5, 3.66, 6, 3.22)], [arco(3.70, 5.68, 1.74, 2.80, 12, 1.7), rett(3.98, 5.40, 0.0, 1.74)]
        else:
            ove, est, er = [rett(4.28, 4.72, 1.88, 2.33)], [arco(3.80, 4.08, 3.5, 3.66, 6, 2.92), arco(3.78, 5.12, 1.68, 2.36, 10, 0.0)], [arco(3.60, 5.36, 1.68, 2.64, 10, 1.64), rett(3.78, 5.12, 0.0, 1.68)]
        parete(lambda u, v, o: (s * u, v, DW - o), XB - 0.04, xf + 0.04, 0.22, ZV + H, sg + 7, ove + sopra, **k)
        parete(lambda u, v, o: (s * u, v, DE + o), XB - 0.04, xf + 0.04, 0.22, ZV + H, sg + 8, est + er + sopra, est + sopra, **k)
        if s > 0:
            conci_arco(caso, lambda q, z, p: (q, z, p), 3.98, 5.40, 1.74, 2.47, 0.27, 9, DE + 0.04, DE - 0.2, tinta_arco, malta=m.MG)
        else:
            conci_arco(caso, lambda q, z, p: (-q, z, p), 3.78, 5.12, 1.68, 2.36, 0.25, 9, DE + 0.04, DE - 0.3, tinta_arco, malta=m.MG)
            vano([(-x, z, DE) for x, z in arco(3.78, 5.12, 1.68, 2.36, 10, 0.24)], [(-x, z, DE - 0.3) for x, z in arco(3.78, 5.12, 1.68, 2.36, 10, 0.24)], mat=m.IB)
            parete(lambda u, v, o: (-u, v, DE - 0.28 + o), 3.78, 5.12, 0.22, 2.36, sg + 9, [[(a, b) for a, b in q] for q in ()], **k)
        # i setti con l'arco all'altezza dei pilastri (e a mezzogiorno un altro prima della porta)
        for j, (d0, d1, a, b, zs, zc) in enumerate(((D1 - 0.16, D2 + 0.16, 3.72, 5.26, 1.72, 2.50),) + (((-10.18, -10.55, 3.68, 5.32, 2.02, 2.95),) if s > 0 else ())):
            for e, (dd, v) in enumerate(((d0, 1), (d1, -1))):
                parete(lambda u, z, o, dd=dd, v=v: (s * u, z, dd + v * o), XB - 0.04, xf + 0.06, 0.22, ZV + H, sg + 70 + j * 2 + e, [arco(a - 0.28, b + 0.28, zs, zc + 0.27, 10, zs), rett(a, b, 0.0, zs)] + sopra, [arco(a, b, zs, zc, 10, 0.0)] + sopra, **k)
            conci_arco(caso, lambda q, z, p: (s * q, z, p), a, b, zs, zc, 0.28, 9, d0 + 0.02, d1 - 0.02, tinta_arco, malta=m.MG)
            for x, v in ((a, 1), (b, -1)):
                parete(lambda u, z, o, x=x, v=v: (s * (x + v * o), z, d0 + (d1 - d0) * u), 0, 1, 0.22, zs, sg + 80 + j * 2 + (v > 0), **dict(k, filari=None, larghi=lambda q: (0.5, 0.9)))


def abside_dentro():
    """il catino dipinto: l'intonaco è una superficie sola, la tinta la mette una texture stesa sulla curva (vedi pittura())."""
    c, a, b, h = ((TRIO[0] + TRIO[1]) / 2, DE - 0.08), (TRIO[1] - TRIO[0]) / 2 + 0.012, 1.70, TRIO[3] - TRIO[2]
    bif = [arco(-0.5, -0.06, 2.5, 2.72, 6, 1.87), arco(0.12, 0.56, 2.5, 2.72, 6, 1.87)]
    n = 28
    def M(u, v, o):
        f = math.pi + math.pi * u
        if v <= 2.0:
            return c[0] + (a - o) * math.cos(f), v, c[1] + (b - o) * math.sin(f)
        t = (v - 2.0) / (h * math.pi / 2) * math.pi / 2
        return c[0] + (a - o) * math.cos(f) * math.cos(t), 2.0 + (h - o) * math.sin(t), c[1] + (b - o) * math.sin(f) * math.cos(t)
    def U(x, z):
        t = math.asin(max(0.0, min(1.0, (z - 2.0) / h)))
        return math.acos(max(-1.0, min(1.0, -(x - c[0]) / a / math.cos(t)))) / math.pi, z if z <= 2.0 else 2.0 + h * t
    fori = [[U(x, z) for x, z in q] for q in bif]
    cima = 2.0 + h * math.pi / 2 - 0.001
    zz = [0.22, 0.7, 1.2, 1.6, 2.0] + [2.0 + (cima - 2.0) * i / 7 for i in range(1, 8)]
    for lont in (0, 1):
        for z0, z1 in zip(zz, zz[1:]):
            vv, ff = [], []
            for i in range(n // (2 if lont else 1)):
                w = 2 if lont else 1
                for q in ritaglia(rett(i * w / n, (i + 1) * w / n, z0, z1), fori):
                    x, y = foglio(m.AF, M, q, 0.0)
                    ff.append([k + len(vv) for k in y[0]])
                    vv += x
            if lont:
                scultura._LONTANO.append((m.LI, vv, ff))
            else:
                kit.add(m.AF, vv, ff)
    parete(lambda u, v, o: (c[0] + (a - o - 0.02) * math.cos(math.pi + math.pi * u / 5.8), v, c[1] + (b - o - 0.02) * math.sin(math.pi + math.pi * u / 5.8)), 0, 5.8, 0.22, 1.35, 90, malta=None, lontano=None, tinta=lambda p, cc: scegli(cc, [(m.IB, 1), (m.IC, 0.5), (m.RS, 0.5), (m.IG, 0.15)]),
           alti=lambda v: (0.3, 0.38), esce=(-0.02, 0.012), salta=lambda q, cc: onda(q[0] * 1.1, q[1] * 1.3, 91) > (0.1 if q[1] > 0.9 else 0.45))
    k, vv = 18, []                                                            # il battente dietro l'arco: chiude la fessura col catino
    for j in range(k + 1):
        t = math.pi * j / k
        vv += [P(c[0] + e * math.cos(t), 2.0 + f * math.sin(t), DE - 0.10) for e, f in ((a - 0.03, h - 0.03), (a + 0.35, h + 0.35))]
    w = np.array(vv[:4])
    kit.add(m.MG, vv, [[2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1][:: 1 if np.cross(w[2] - w[0], w[1] - w[0])[1] < 0 else -1] for j in range(k)])
    # il riquadro con il santo sul muro di mezzogiorno della seconda campata
    x0, x1, z0, z1 = -8.12, -6.78, 2.86, 4.66
    C, nx, nz = C2, 14, 20
    vv, ff = [], []
    for i in range(nx):
        for j in range(nz):
            q = rett(x0 + (x1 - x0) * i / nx, x0 + (x1 - x0) * (i + 1) / nx, z0 + (z1 - z0) * j / nz, z0 + (z1 - z0) * (j + 1) / nz)
            cx, cz = mezzo(q)
            bordo = min((cx - x0) / 0.2, (x1 - cx) / 0.2, (cz - z0) / 0.2, (z1 - cz) / 0.2)
            if bordo + 1.3 * onda(cx * 2.6, cz * 2.6, 95) < 0.15 or onda(cx * 3, cz * 3, 96) > 0.62:
                continue
            g = C.foro("S", q)
            x, y = foglio(m.SP, C.mappa, g, 0.034)
            ff.append([k + len(vv) for k in y[0]])
            vv += x
    kit.add(m.SP, vv, ff)


def pavimento():
    caso = random.Random(SEME + 13)
    zone = ((XN, XS, DE, DW), (TRIO[0], TRIO[1], DE - 1.85, DE), (-1.02, 1.20, DW, 0.02), (3.98, 5.42, -13.12, DE), (XS, 6.1, -8.72, -7.62))
    for i, (x0, x1, d0, d1) in enumerate(zone):
        z = ZF if i != 3 else ZF + 0.08
        nx, nd = max(1, round((x1 - x0) / 1.8)), max(1, round((d1 - d0) / 1.8))
        v = [P(x0 + (x1 - x0) * a / nx, z + (0.0 if i in (0, 3) else -0.004), d0 + (d1 - d0) * b / nd) for a in range(nx + 1) for b in range(nd + 1)]
        f = [[a * (nd + 1) + b, (a + 1) * (nd + 1) + b, (a + 1) * (nd + 1) + b + 1, a * (nd + 1) + b + 1] for a in range(nx) for b in range(nd)]
        f = [q if np.cross(np.subtract(v[q[1]], v[q[0]]), np.subtract(v[q[3]], v[q[0]]))[2] > 0 else q[::-1] for q in f]
        kit.add(m.PA, v, f)
    masso(caso, m.CH, 3.98, 5.44, 0.0, ZF + 0.10, -13.30, -12.95, 0.01)


def infissi():
    """legno dentro, cancelli di ferro fuori, le due passerelle."""
    # la lunetta a doghe e i due battenti aperti
    c, a, zs, b = 0.10, 1.50, 2.64, 1.02
    for r0, r1, d0, d1 in ((a - 0.10, a, DW - 0.03, DW - 0.13),):
        scultura.arco(m.LE, c, zs, r0, b - 0.10, 0.10, d1, d0, 14)
    kit.box(m.LE, c - a, c + a, zs - 0.10, zs + 0.02, DW - 0.13, DW - 0.03)
    for i in range(24):
        x = c - a + 0.12 + i * (2 * a - 0.24) / 23
        z = zs + (b - 0.09) * math.sqrt(max(0.0, 1 - ((x - c) / (a - 0.08)) ** 2))
        if z - zs > 0.12:
            if i % 2 == 0:
                kit.box(m.LE, x - 0.045, x + 0.045, zs, z, DW - 0.10, DW - 0.06)
            else:
                kit.box(m.LE, x - 0.07, x + 0.07, zs, zs + 0.16, DW - 0.10, DW - 0.06)
                kit.box(m.LE, x - 0.07, x + 0.07, max(zs + 0.16, z - 0.2), z, DW - 0.10, DW - 0.06)
    def battente(mat, x, d, ang, largo, z0, z1, sbarre):
        co, se = math.cos(ang), math.sin(ang)
        q = lambda s, t, z: P(x + co * s - se * t, z, d + se * s + co * t)
        def asse(s0, s1, a0, a1, t):
            blocco(mat, [q(s, tt, z) for z in (a0, a1) for s, tt in ((s0, -t), (s1, -t), (s1, t), (s0, t))])
        if not sbarre:
            n = 7
            for i in range(n):
                asse(largo * i / n + 0.004, largo * (i + 1) / n - 0.004, z0, z1, 0.028)
            asse(0.01, largo - 0.01, z0 + 0.01, z1 - 0.01, 0.018)                  # l'anima: fra le tavole non passa la luce
            for z in (z0 + 0.18, (z0 + z1) / 2, z1 - 0.28):
                asse(0.02, largo - 0.02, z, z + 0.13, 0.042)
        else:
            for s0, s1 in ((0, 0.05), (largo - 0.05, largo)):
                asse(s0, s1, z0, z1, 0.025)
            for z in (z0, (z0 + z1) / 2, z1 - 0.05):
                asse(0.05, largo - 0.05, z, z + 0.05, 0.02)
            for i in range(1, sbarre):
                s = largo * i / sbarre
                asse(s - 0.011, s + 0.011, z0 + 0.05, z1 - 0.05, 0.011)
    battente(m.LE, c - a + 0.03, DW - 0.15, math.radians(-98), 1.42, ZF + 0.02, zs - 0.12, 0)
    battente(m.LE, c + a - 0.03, DW - 0.15, math.radians(-82), 1.42, ZF + 0.02, zs - 0.12, 0)
    battente(m.FE, -0.84, -0.02, math.radians(77), 0.90, ZF + 0.06, 2.46, 8)
    battente(m.FE, 1.00, -0.02, math.radians(103), 0.90, ZF + 0.06, 2.46, 8)
    # la porta di sud-est: cancelli in fuori, legno in dentro
    battente(m.FE, 4.07, -13.16, math.radians(-104), 0.64, ZF + 0.14, 2.02, 6)
    battente(m.FE, 5.33, -13.16, math.radians(-76), 0.64, ZF + 0.14, 2.02, 6)
    battente(m.LE, 4.04, DE + 0.06, math.radians(96), 0.68, ZF + 0.06, 1.98, 0)
    battente(m.LE, 5.34, DE + 0.06, math.radians(84), 0.68, ZF + 0.06, 1.98, 0)
    # le passerelle di grigliato coi corrimano
    for x0, x1, d0, d1, z0, z1 in ((-0.80, 1.02, 0.02, 3.15, ZF - 0.02, 0.09), (4.00, 5.42, -13.28, -15.45, ZF + 0.08, 0.05)):
        lg = d1 - d0
        sg = 1 if lg > 0 else -1
        for x in (x0, x1 - 0.06):
            blocco(m.FE, [P(xx, z0 + (z1 - z0) * t - h, d0 + lg * t) for h in (0.13, -0.012) for xx, t in ((x, 0), (x + 0.06, 0), (x + 0.06, 1), (x, 1))])
        blocco(m.GT, [P(xx, z0 + (z1 - z0) * t - h, d0 + lg * t) for h in (0.06, 0.0) for xx, t in ((x0 + 0.06, 0), (x1 - 0.06, 0), (x1 - 0.06, 1), (x0 + 0.06, 1))])
        for x in (x0 + 0.03, x1 - 0.03):
            zq = lambda t: z0 + (z1 - z0) * t
            ts = (0.30, 0.64, 0.985) if sg > 0 else (0.16, 0.57, 0.985)
            for t in ts:
                kit.box(m.FE, x - 0.022, x + 0.022, 0.0, zq(t) + 0.88, d0 + lg * t - 0.022, d0 + lg * t + 0.022)
            for h in (0.88, 0.45):
                kit.tube(m.FE, (x, zq(0.02) + h, d0 + lg * 0.02), (x, zq(1) + h, d1 - 0.02 * sg), 0.022, seg=6)
    # il vetro sulla tomba sotto la passerella della facciata
    v = [P(x, ZF - 0.02 + (0.09 - ZF + 0.02) * t + 0.006, 0.02 + 3.13 * t) for x, t in ((-0.25, 0.25), (0.48, 0.25), (0.48, 0.8), (-0.25, 0.8))]
    kit.add(m.VT, v, [[3, 2, 1, 0]] if np.cross(np.subtract(v[3], v[0]), np.subtract(v[2], v[0]))[2] < 0 else [[0, 1, 2, 3]][::-1])


# ---- attorno -----------------------------------------------------------------------------------------------------------------
TOMBE = ((3.5, 1.45, 0.62, 1.85, 0.13, 2, 1), (2.3, 1.4, 0.55, 1.8, 0.11, -1, 1), (5.05, 1.4, 0.6, 1.7, 0.08, 1, 0), (-8.0, -3.6, 0.55, 1.9, 0.16, 82, 0), (-8.3, -7.9, 0.58, 1.95, 0.20, 96, 0), (-3.6, -16.3, 0.6, 1.95, 0.15, 8, 0), (0.9, -17.2, 0.55, 1.9, 0.18, 80, 1))


def suolo(x, d):
    """quota della ghiaia: appena mossa, in piano sul bordo."""
    k = max(0.0, min(1.0, min(x + 10.6, 9.4 - x, d + 18.6, 6.9 - d) / 1.5))
    return 0.015 + k * (0.012 + 0.018 * onda(x * 0.6, d * 0.6, 100))


def attorno():
    caso = random.Random(SEME + 15)
    xs, ds = np.linspace(-10.6, 9.4, 21), np.linspace(-18.6, 6.9, 27)
    per = {}
    for i in range(20):
        for j in range(26):
            x, d = (xs[i] + xs[i + 1]) / 2, (ds[j] + ds[j + 1]) / 2
            if XN < x < XS and DE < d < DW - 0.5:
                continue
            g = onda(x * 0.33, d * 0.33, 101) + 0.5 * onda(x * 0.9, d * 0.9, 102) + (0.7 if x > 8.2 else 0) + (0.35 if d < -14.5 else 0) + (0.25 if x < -6.5 and d < 0 else 0) - (0.4 if d > 2 else 0)
            per.setdefault(m.G2 if g > 0.75 else m.G1 if g > 0.12 else m.G0, []).append((i, j))
    for mat, celle in per.items():
        v, f = [], []
        for i, j in celle:
            q = [(xs[i], ds[j]), (xs[i + 1], ds[j]), (xs[i + 1], ds[j + 1]), (xs[i], ds[j + 1])]
            w = [P(float(x), suolo(x, d), float(d)) for x, d in q]
            s = np.cross(np.subtract(w[1], w[0]), np.subtract(w[3], w[0]))[2] > 0
            f.append([len(v) + k for k in ((0, 1, 2, 3) if s else (3, 2, 1, 0))])
            v += w
        kit.add(mat, v, f)
    # la banchina di cemento e ciottoli lungo mezzogiorno, e il sentiero
    for x0, x1, d0, d1 in ((6.45, 7.75, -13.6, 0.3), (6.1, 7.75, -15.0, -13.6)):
        masso(caso, m.CO, x0, x1, -0.1, 0.10, d0, d1, 0.01)
    # il cordolo davanti alla metà di tramontana della facciata
    for a, b, c_, e in ((-6.15, -1.15, 2.95, 3.25), (-1.45, -1.15, 0.35, 2.95), (-6.15, -5.85, 0.35, 2.95)):
        if b - a > 1:
            t = a
            while t < b - 0.1:
                l = min(caso.uniform(0.6, 1.1), b - t)
                masso(caso, m.SE, t + 0.01, t + l - 0.01, -0.1, 0.19, c_, e, 0.012)
                t += l
        else:
            t = c_
            while t < e - 0.1:
                l = min(caso.uniform(0.6, 1.0), e - t)
                masso(caso, m.SE, a, b, -0.1, 0.19, t + 0.01, t + l - 0.01, 0.012)
                t += l
    for x, d, l, h, z, g, lastra in TOMBE:                                    # le tombe: la cassa di lastre, qualcuna ancora coperta
        co, se = math.cos(math.radians(g)), math.sin(math.radians(g))
        q = lambda a, b: (x + a * co - b * se, d + a * se + b * co)
        def pezzo(mat, a0, a1, b0, b1, z0, z1):
            blocco(mat, [P(*(lambda p: (p[0] + caso.uniform(-0.015, 0.015), zz + (caso.uniform(-0.02, 0.02) if zz > 0.06 else 0), p[1] + caso.uniform(-0.015, 0.015)))(q(a, b))) for zz in (z0, z1) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))])
        w, k, s = l / 2, h / 2, 0.13
        for a0, a1, b0, b1 in ((-w - s, -w, -k, k), (w, w + s, -k, k), (-w - s, w + s, -k - s, -k), (-w - s, w + s, k, k + s * 1.6)):
            pezzo(m.SE, a0, a1, b0, b1, -0.1, z + caso.uniform(-0.03, 0.04))
        if lastra:
            pezzo(m.SE, -w - 0.05, w + 0.07, -k, 0.15, z - 0.02, z + 0.13)
            pezzo(m.SE, -w, w - 0.05, 0.2, k, z - 0.04, z + 0.07)
        else:
            pezzo(m.VI, -w, w, -k, k, -0.1, 0.06)
    for x, d, a, b, h, g in ((4.35, 3.55, 1.5, 0.45, 0.28, 3), (1.75, -17.9, 1.5, 0.4, 0.34, -12), (-9.0, 1.6, 1.3, 0.5, 0.3, 75), (-8.2, -11.8, 0.7, 0.5, 0.24, 20), (6.95, 2.2, 0.6, 0.45, 0.22, 30)):      # blocchi sparsi
        co, se = math.cos(math.radians(g)), math.sin(math.radians(g))
        blocco(m.SE, [P(x + (s * co * a - t * se * b) / 2 * k + caso.uniform(-0.03, 0.03), z, d + (s * se * a + t * co * b) / 2 * k + caso.uniform(-0.03, 0.03)) for z, k in ((-0.08, 1.04), (h, 0.94)) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    # i paletti di legno con la corda
    for giro in (((-6.7, 3.75), (-3.9, 3.75), (-1.0, 3.75)), ((1.3, 3.75), (5.9, 3.75), (8.25, 2.0)), ((3.6, -15.75), (1.2, -16.0), (-1.6, -16.0), (-4.4, -15.1), (-7.3, -14.6), (-7.3, -11.3))):
        for x, d in giro:
            kit.box(m.CO, x - 0.05, x + 0.05, -0.1, 0.92, d - 0.05, d + 0.05)
        for (xa, da), (xb, db) in zip(giro, giro[1:]):
            pt = [(xa + (xb - xa) * t / 5, 0.80 - 0.26 * (1 - (2 * t / 5 - 1) ** 2), da + (db - da) * t / 5) for t in range(6)]
            for p, q in zip(pt, pt[1:]):
                kit.tube(m.CO, p, q, 0.011, seg=4)
    # erba fra la ghiaia e al piede dei muri
    n = 0
    while n < 330:
        n += 1
        x, d = caso.uniform(-10.3, 9.1), caso.uniform(-18.2, 6.6)
        if n < 130:
            lato = caso.choice("NNEEWW")
            x, d = (-6.85 - caso.expovariate(6), caso.uniform(-13, 0)) if lato == "N" else (caso.uniform(-6.5, 3.5), -13.35 - caso.expovariate(6)) if lato == "E" else (caso.uniform(-5.7, -1.6) if caso.random() < 0.6 else caso.uniform(2, 6), 0.3 + caso.expovariate(2))
        if -6.6 < x < 6.5 and -13.3 < d < 0.15 or abs(x) < 2.4 and -15.1 < d < -13 or 6.1 < x < 7.9 and d < 0.4 or -0.9 < x < 1.15 and 0 < d < 3.3 or 3.9 < x < 5.5 and -15.6 < d < -13:
            continue
        z = suolo(x, d) - 0.02
        for _ in range(caso.randint(4, 7)):
            g, h, r = caso.uniform(0, 6.28), caso.uniform(0.06, 0.20), caso.uniform(0.02, 0.10)
            bx, bd = x + r * math.cos(g), d + r * math.sin(g)
            px, pd = bx + h * 0.6 * math.cos(g), bd + h * 0.6 * math.sin(g)
            b = [P(bx + 0.016 * math.cos(g + t), z, bd + 0.016 * math.sin(g + t)) for t in (0, 2.1, 4.2)]
            kit.add(m.VF if caso.random() < 0.7 else m.VI, b + [P(px, z + h, pd)], [[0, 1, 3], [1, 2, 3], [2, 0, 3], [2, 1, 0]])


# ---- collisioni --------------------------------------------------------------------------------------------------------------
def urti():
    def prisma(pianta, z0, z1):
        g = [P(float(x), z, float(d)) for z in (z0, z1) for x, d in pianta]
        n = len(pianta)
        f = [list(range(n)), list(range(n, 2 * n))] + [[a, (a + 1) % n, n + (a + 1) % n, n + a] for a in range(n)]
        c = np.mean(g, axis=0)
        for q in f:
            w = np.array([g[a] for a in q])
            if np.cross(w[1] - w[0], w[2] - w[1]) @ (w.mean(axis=0) - c) < 0:
                q.reverse()
        kit.add(m.LO, g, f)
    r = lambda x0, x1, d0, d1: [(x0, d0), (x1, d0), (x1, d1), (x0, d1)]
    g, t = -0.3, 4.62
    prisma(r(-6.25, -0.95, DW, 0.06), g, t)                                  # i muri
    prisma(r(1.13, 6.22, DW, 0.06), g, t)
    prisma(r(-0.95, 1.13, DW, 0.06), 3.3, 5.3)
    prisma(r(XS, 6.32, -13.15, 0.06), g, t)
    prisma(r(-6.50, XN, -13.15, 0.06), g, t)
    prisma(r(-6.3, 3.99, -13.15, DE), g, t) if False else None
    prisma(r(-6.5, TRIO[0], -13.15, DE), g, t)
    prisma(r(TRIO[1], 3.99, -13.15, DE), g, t)
    prisma(r(5.41, 6.38, -13.15, DE), g, t)
    prisma(r(3.99, 5.41, -13.15, DE), 2.45, t)
    prisma(r(TRIO[0], TRIO[1], -12.6, DE), 3.9, t)
    est = [APS(math.pi + math.pi * i / 8, 0.0) for i in range(9)]
    inn = [(0.125 + 2.02 * math.cos(math.pi + math.pi * i / 8), DE - 0.15 + 1.6 * math.sin(math.pi + math.pi * i / 8)) for i in range(9)]
    for i in range(8):
        prisma([est[i], est[i + 1], inn[i + 1], inn[i]], g, 3.85)
    for s in (1, -1):                                                        # i pilastri, le colonne e i muri sugli archi
        q = lambda x0, x1, d0, d1: r(min(s * x0, s * x1), max(s * x0, s * x1), d0, d1)
        lato = "S" if s > 0 else "N"
        giri = sorted([(a, b, zs, zc) for _, l, a, b, zs, zc in ARCHI if l == lato], reverse=True)
        pieni, fine = [], DW
        for a, b, zs, zc in giri:
            if abs(b - fine) > 0.02:
                pieni.append((b, fine))
            fine = a
            prisma(q(XA, XB, a, b), zs + (zc - zs) * 0.7, 4.0)
        pieni.append((DE, fine))
        for d0, d1 in pieni:
            if -3.75 < d0 < -3.0 and d1 > -3.2:
                cx, cd = (3.22, -3.30) if s > 0 else (-3.24, -3.38)
                prisma([(cx + 0.27 * math.cos(math.pi * i / 4), cd + 0.27 * math.sin(math.pi * i / 4)) for i in range(8)], g, 2.1)
                prisma(q(XA, XB, d0, d1), 2.0, 4.0)
            else:
                prisma(q(XA, XB, d0, d1), g, 4.0)
        x = TRAV[1] if s > 0 else -TRAV[0]
        prisma(q(x, XA, D2, D1), g, 4.4)
        prisma(q(XB, 3.72, D2 + 0.16, D1 - 0.16), g, 4.0)
        prisma(q(5.26, XS, D2 + 0.16, D1 - 0.16), g, 4.0)
        prisma(q(3.72, 5.26, D2 + 0.16, D1 - 0.16), 2.4, 4.0)
    for a, b, z in ((-10.55, -10.18, 2.9),):
        prisma(r(3.6, 5.42, a, b), z, 4.0)
        prisma(r(5.32, 5.42, a, b), g, 4.0)
    prisma(r(-TRAV[1], TRAV[1], D2, D1), 3.8, 4.4)
    # il tetto, i tamburi, le calotte
    prisma(r(-6.1, 6.15, -13.1, -0.02), 4.45, t)
    for c, a, b, n, z1 in TAMB:
        k = superellisse(c, a, b, n)
        prisma([k(math.pi * i / 6) for i in range(12)], 4.5 if z1 < 6.4 else 4.5, z1)
    prisma([APS(math.pi + math.pi * i / 6, -0.3) for i in range(7)], 3.75, 4.0)
    # le quote: dentro, le due rampe, la ghiaia
    def piano(q):
        v = [P(*p) for p in q]
        s = np.cross(np.subtract(v[1], v[0]), np.subtract(v[3], v[0]))[2] > 0
        kit.add(m.LO, v, [[0, 1, 2, 3] if s else [3, 2, 1, 0]])
    piano([(XN - 0.1, ZF, DE - 0.1), (XS + 0.1, ZF, DE - 0.1), (XS + 0.1, ZF, 0.03), (XN - 0.1, ZF, 0.03)])
    piano([(-2.1, ZF, -14.4), (2.3, ZF, -14.4), (2.3, ZF, DE), (-2.1, ZF, DE)])
    piano([(-0.9, ZF, 0.02), (1.1, ZF, 0.02), (1.1, 0.03, 3.2), (-0.9, 0.03, 3.2)])
    piano([(3.95, ZF, DE), (5.45, ZF, DE), (5.45, ZF + 0.08, -12.9), (3.95, ZF + 0.08, -12.9)])
    piano([(3.95, ZF + 0.08, -12.9), (5.45, ZF + 0.08, -12.9), (5.45, ZF + 0.08, -13.3), (3.95, ZF + 0.08, -13.3)])
    piano([(3.95, ZF + 0.08, -13.3), (5.45, ZF + 0.08, -13.3), (5.45, 0.02, -15.5), (3.95, 0.02, -15.5)])
    piano([(-10.6, 0.02, -18.6), (9.4, 0.02, -18.6), (9.4, 0.02, 6.9), (-10.6, 0.02, 6.9)])
    prisma(r(6.45, 7.75, -15.0, 0.3), -0.1, 0.10)
    for x0, x1, d0, d1, z0, z1 in ((-0.80, -0.72, 0.9, 3.15, 0.2, 1.05), (0.94, 1.02, 0.9, 3.15, 0.2, 1.05), (4.0, 4.08, -15.45, -13.6, 0.1, 1.1), (5.34, 5.42, -15.45, -13.6, 0.1, 1.1)):
        prisma(r(x0, x1, d0, d1), z0, z1)
    for x, d, l, h, z, a, _ in TOMBE:
        co, se = math.cos(math.radians(a)), math.sin(math.radians(a))
        prisma([(x + u * co - w * se, d + u * se + w * co) for u, w in ((-l / 2 - 0.13, -h / 2 - 0.13), (l / 2 + 0.13, -h / 2 - 0.13), (l / 2 + 0.13, h / 2 + 0.2), (-l / 2 - 0.13, h / 2 + 0.2))], -0.1, z)


# ---- le texture --------------------------------------------------------------------------------------------------------------
def nuvola(rng, n, larga, alta=None):
    fx, fy = np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n)
    a = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * np.exp(-(fx ** 2 / (2 * larga ** 2) + fy ** 2 / (2 * (alta or larga) ** 2)))).real
    return a / a.std()


def texture():
    r = lambda v, p=0.01, n=256: ("rumore", n, v, p)
    im = scultura.pietre_texture("crepacore_", SEME, {k: r(0.1, 0) for k in PIETRE + MALTE + (m.TT, m.CE, m.PA, m.AF, m.SP, m.G0, m.G1, m.G2, m.SE, m.CO)} | {m.LE: r(0.1, 0, 128), m.GT: r(0.05, 0, 128), m.FE: r(0.08, 0, 128), m.TE: r(0.2, 0.04, 128), m.VI: r(0.3, 0.05, 128), m.VF: r(0.25, 0, 128)})
    n, rng = 256, np.random.default_rng(SEME + 9)
    yy, xx = np.mgrid[0:n, 0:n] / n

    def scrivi(mat, t):
        h, w = t.shape[:2]
        im[mat].pixels[:] = np.concatenate([np.clip(t, 0, 1), np.ones((h, w, 1))], axis=2).astype(np.float32).ravel()
        im[mat].save()
    liscia = lambda a, b, v: np.clip((v - a) / (b - a), 0, 1)
    # il carparo: buchi tondi fitti, croste chiare e licheni
    for mat, buchi, licheni, chiazze in ((m.CA, 1.15, 0.12, 0.13), (m.CH, 1.35, 0.25, 0.09), (m.GR, 1.3, 0.55, 0.12), (m.NR, 1.35, 0.5, 0.18), (m.GI, 1.7, 0.12, 0.10), (m.RS, 1.15, 0.25, 0.10), (m.IC, 1.95, 0.0, 0.06), (m.IG, 2.0, 0.0, 0.10),
                                         (m.IB, 1.6, 0.0, 0.10), (m.IO, 2.1, 0.0, 0.07), (m.SE, 1.3, 0.5, 0.10)):
        t = np.ones((n, n, 3)) * np.array(kit.COLORS[mat]) * (1 + chiazze * nuvola(rng, n, 4) + 0.05 * nuvola(rng, n, 16) + 0.035 * nuvola(rng, n, 60))[..., None]
        b = np.maximum(liscia(buchi, buchi + 0.55, nuvola(rng, n, 19, 24)), liscia(buchi + 0.1, buchi + 0.5, nuvola(rng, n, 38)) * 0.8)[..., None] * (0.44 if mat in (m.IC, m.IO, m.IB, m.IG) else 0.56)
        t = t * (1 - b) + np.array(kit.COLORS[mat]) * 0.22 * b
        orlo = liscia(buchi - 0.5, buchi - 0.1, nuvola(rng, n, 15))[..., None] * 0.14
        t = t * (1 + orlo)
        if licheni:
            g = nuvola(rng, n, 9) + 0.5 * nuvola(rng, n, 26)
            a = liscia(1.0, 1.35, g)[..., None] * licheni
            t = t * (1 - a) + np.array((0.66, 0.64, 0.57)) * a
            a = liscia(1.25, 1.6, -g)[..., None] * licheni
            t = t * (1 - a) + np.array((0.13, 0.125, 0.11)) * a
        scrivi(mat, t)
    for mat, f in ((m.ML, 0.10), (m.MG, 0.08), (m.TT, 0.14), (m.CE, 0.10), (m.CO, 0.12)):
        t = np.ones((n, n, 3)) * np.array(kit.COLORS[mat]) * (1 + f * nuvola(rng, n, 4) + 0.06 * nuvola(rng, n, 20) + 0.05 * nuvola(rng, n, 70))[..., None]
        scrivi(mat, t)
    # il muro visto da lontano: conci disegnati
    for mat, righe, var in ((m.LO, 9, 0.16), (m.LU, 13, 0.22), (m.LI, 11, 0.13)):
        t = np.zeros((n, n, 3))
        alti = np.cumsum(rng.uniform(0.75, 1.25, righe))
        alti = np.concatenate([[0], alti / alti[-1]])
        riga = np.clip(np.searchsorted(alti, yy[:, 0], side="right") - 1, 0, righe - 1)
        scuro = np.array(kit.COLORS[{m.LO: m.ML, m.LU: m.ML, m.LI: m.MG}[mat]]) * 0.85
        for k in range(righe):
            per = max(4, righe * 2 // 3)
            tagli = np.sort((np.arange(per) + rng.uniform(-0.25, 0.25, per)) / per + rng.uniform())
            chi = ((xx[0][:, None] - tagli) % 1.0).argmin(axis=1)
            d = np.abs((xx[0][:, None] - tagli + 0.5) % 1.0 - 0.5).min(axis=1)
            base = np.array([np.array(kit.COLORS[c]) for c in {m.LO: (m.CA, m.CH, m.GR, m.RS, m.CA), m.LU: (m.GR, m.NR, m.GR, m.CH, m.NR), m.LI: (m.IC, m.IC, m.IB, m.IC, m.IG)}[mat]])[rng.integers(0, 5, per)] * (1 + rng.uniform(-var, var, per))[:, None]
            sel = np.where(riga == k)[0]
            bv = np.minimum(yy[sel, 0] - alti[k], alti[k + 1] - yy[sel, 0])
            bordo = liscia(0.003, 0.010, np.minimum(d[None, :], bv[:, None]))[..., None]
            t[sel] = base[chi][None] * bordo + scuro * (1 - bordo)
        scrivi(mat, t * (1 + 0.10 * nuvola(rng, n, 30) + 0.07 * nuvola(rng, n, 6))[..., None])
    # il pavimento di lastre
    t = np.zeros((n, n, 3))
    riga, righe = (yy * 9).astype(int), 9
    for k in range(righe):
        per = 6
        tagli = np.sort((np.arange(per) + rng.uniform(-0.3, 0.3, per)) / per + rng.uniform())
        chi = ((xx[0][:, None] - tagli) % 1.0).argmin(axis=1)
        d = np.abs((xx[0][:, None] - tagli + 0.5) % 1.0 - 0.5).min(axis=1)
        tono = np.array(kit.COLORS[m.PA]) * rng.uniform(0.86, 1.12, per)[:, None] * rng.uniform(0.985, 1.015, (per, 3))
        sel = np.where(riga[:, 0] == k)[0]
        bv = np.minimum(yy[sel, 0] * 9 - k, k + 1 - yy[sel, 0] * 9) / 9
        bordo = liscia(0.0, 0.006, np.minimum(d[None, :], bv[:, None]))[..., None]
        t[sel] = tono[chi][None] * (0.66 + 0.34 * bordo)
    scrivi(m.PA, t * (1 + 0.06 * nuvola(rng, n, 5) + 0.04 * nuvola(rng, n, 40))[..., None])
    # la ghiaia: gli stessi sassolini, con sempre più erba
    sassi, erba = nuvola(rng, n, 52), nuvola(rng, n, 7) + 0.5 * nuvola(rng, n, 20)
    chiari = np.ones((n, n, 3)) * np.array(kit.COLORS[m.G0]) * (1 + 0.13 * sassi + 0.05 * nuvola(rng, n, 5))[..., None]
    verde = np.array((0.37, 0.41, 0.22)) * (1 + 0.16 * nuvola(rng, n, 45) + 0.1 * erba)[..., None]
    for mat, soglia in ((m.G0, 1.9), (m.G1, 0.75), (m.G2, -0.5)):
        k = liscia(soglia, soglia + 0.5, erba)[..., None]
        scrivi(mat, chiari * (1 - k) + verde * k)
    # legno a doghe e grigliato
    n = 128
    yy, xx = np.mgrid[0:n, 0:n] / n
    vena = np.repeat(nuvola(rng, n, 22)[:1], n, 0)
    scrivi(m.LE, np.array(kit.COLORS[m.LE]) * (1 + 0.14 * vena + 0.07 * nuvola(rng, n, 30, 3) + 0.05 * nuvola(rng, n, 4))[..., None] * np.where((xx * 8) % 1 < 0.06, 0.6, 1.0)[..., None])
    g = ((xx * 16) % 1 < 0.35) | ((yy * 8) % 1 < 0.2)
    scrivi(m.GT, np.where(g[..., None], np.array((0.44, 0.47, 0.51)), np.array((0.12, 0.13, 0.14))) * (1 + 0.05 * nuvola(rng, n, 20))[..., None])
    pittura(scrivi, rng, liscia)
    return im


def pittura(scrivi, rng, liscia):
    """le pitture: solo macchie di colore sbiadite, con l'intonaco caduto. Niente scritte."""
    n = 256
    yy, xx = np.mgrid[0:n, 0:n] / n                                          # xx = giro dell'abside, yy = dal pavimento alla chiave
    intonaco = np.array((0.60, 0.46, 0.37)) * (1 + 0.06 * nuvola(rng, n, 5) + 0.04 * nuvola(rng, n, 30))[..., None]
    t = intonaco.copy()

    def macchia(dove, colore, forza=0.8):
        nonlocal t
        k = np.clip(dove, 0, 1)[..., None] * forza * 0.72
        t = t * (1 - k) + np.array(colore) * (1 + 0.10 * pieghe)[..., None] * k
    pieghe = nuvola(rng, n, 34, 3)
    alto = liscia(0.50, 0.53, yy)
    macchia(alto * (1 - 0.5 * liscia(0.55, 0.95, yy)), (0.38, 0.44, 0.48), 0.75)
    for i, x in enumerate((0.10, 0.215, 0.34, 0.66, 0.785, 0.90)):            # le vesti: strisce verticali che si perdono
        ov = np.exp(-((xx - x) / 0.042) ** 4) * liscia(0.505, 0.52, yy) * (1 - liscia(0.66, 0.70, yy))
        macchia(ov, ((0.62, 0.54, 0.44), (0.47, 0.20, 0.14), (0.60, 0.42, 0.22))[i % 3], 0.85)
        macchia(liscia(1.0, 0.75, np.hypot((xx - x) / 0.032, (yy - 0.715) / 0.032)), (0.66, 0.48, 0.24), 0.8)
        macchia(liscia(1.0, 0.7, np.hypot((xx - x) / 0.017, (yy - 0.712) / 0.022)), (0.50, 0.34, 0.25), 0.85)
    macchia(np.exp(-((xx - 0.5) / 0.055) ** 4) * liscia(0.66, 0.68, yy) * (1 - liscia(0.86, 0.9, yy)), (0.45, 0.19, 0.15), 0.75)
    macchia(((yy > 0.495) & (yy < 0.508)) * 1.0, (0.42, 0.17, 0.12), 0.8)
    macchia(((yy > 0.935) & (yy < 0.95)) * 1.0, (0.55, 0.38, 0.20), 0.6)
    via = nuvola(rng, n, 4) + 0.45 * nuvola(rng, n, 14)                      # dove la pittura è caduta
    k = liscia(0.1, 0.5, via + 1.6 * liscia(0.55, 0.30, yy))[..., None]
    t = t * (1 - k) + intonaco * k
    k = liscia(1.05, 1.3, nuvola(rng, n, 13) + 0.4 * liscia(0.5, 0.2, yy))[..., None] * 0.8
    t = t * (1 - k) + np.array((0.50, 0.385, 0.305)) * k
    scrivi(m.AF, t)
    t = np.array((0.60, 0.44, 0.31)) * (1 + 0.07 * nuvola(rng, n, 5) + 0.04 * nuvola(rng, n, 30))[..., None]
    macchia(np.ones((n, n)), (0.30, 0.34, 0.38), 0.55)
    macchia(((xx < 0.05) | (xx > 0.95) | (yy < 0.03) | (yy > 0.97)) * 1.0, (0.47, 0.18, 0.11), 0.85)
    macchia(liscia(1, 0.9, np.abs((xx - 0.5) / (0.25 + 0.10 * (0.62 - yy)))) * liscia(0.06, 0.1, yy) * (1 - liscia(0.64, 0.70, yy)), (0.60, 0.52, 0.42), 0.9)
    macchia(liscia(0.0, 0.05, 0.16 - np.abs(xx - 0.36 - 0.25 * (0.5 - yy))) * liscia(0.10, 0.14, yy) * (1 - liscia(0.58, 0.66, yy)), (0.50, 0.24, 0.13), 0.85)
    macchia(liscia(1, 0.93, np.hypot((xx - 0.5) / 0.235, (yy - 0.77) / 0.155)), (0.66, 0.47, 0.20), 0.9)
    macchia(liscia(1, 0.9, np.hypot((xx - 0.5) / 0.115, (yy - 0.76) / 0.095)), (0.52, 0.36, 0.25), 0.95)
    k = liscia(0.35, 0.7, nuvola(rng, n, 4) + 0.5 * nuvola(rng, n, 12))[..., None] * 0.85
    t = t * (1 - k) + np.array((0.62, 0.45, 0.30)) * k
    scrivi(m.SP, t)


def stendi(ob):
    """le due pitture hanno la loro texture intera stesa sulla curva, non a mattonelle."""
    me = ob.data
    uv = me.uv_layers.active.data
    nomi = [s.name for s in me.materials]
    cx, cima = (TRIO[0] + TRIO[1]) / 2, 2.0 + (TRIO[3] - TRIO[2]) * math.pi / 2
    for p in me.polygons:
        nome = nomi[p.material_index]
        if nome not in (m.AF, m.SP):
            continue
        mx, md = p.center.x, -p.center.y
        for li in p.loop_indices:
            q = me.vertices[me.loops[li].vertex_index].co
            x, d, z = q.x, -q.y, q.z
            if nome == m.SP:
                uv[li].uv = ((d + 6.78) / -1.34, (z - 2.86) / 1.8)
                uv[li].uv = (1 - uv[li].uv[0], uv[li].uv[1])
                continue
            a, b = x - cx, (d - DE + 0.15) * (TRIO[1] - TRIO[0]) / 2 / 1.66
            if math.hypot(a, b) < 0.02:
                a, b = mx - cx, (md - DE + 0.15) * 1.22
            v = z if z <= 2.0 else 2.0 + math.asin(min(1.0, (z - 2.0) / (TRIO[3] - TRIO[2]))) * (TRIO[3] - TRIO[2])
            uv[li].uv = (math.atan2(a, -b) / math.pi + 0.5, v / cima)


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    sol = scultura.collisioni_inizio()
    sol(False)
    muri_fuori()
    abside_fuori()
    tamburi()
    tetto()
    navata()
    navatelle()
    abside_dentro()
    pavimento()
    infissi()
    attorno()
    tc.solo_urto(urti)
    for k in (m.LO, m.LU, m.LI):                                              # le texture da lontano vogliono il materiale nel modello: tre triangolini dentro un muro
        kit.add(k, [P(5.9 + 0.1 * i, 1.0, -3 + 0.1 * j) for i, j in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])
    ob = kit.build(ID)
    stendi(ob)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.LO, m.LU, m.LI, m.TT, m.PA, m.G0, m.G1, m.G2, m.CE, m.CO, m.SE))
    ob["lod1_via"] = ",".join(PIETRE + (m.ML, m.MG, m.AF, m.SP, m.VF, m.VT))
    scultura.collisioni_fine(ID + "_collisioni")
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    conto = {}
    for q in ob.data.polygons:
        s = ob.data.materials[q.material_index].name
        conto[s] = conto.get(s, 0) + len(q.vertices) - 2
    print("triangoli per materiale:", sorted(conto.items(), key=lambda q: -q[1])[:12])
    print(f"{ID}: {kit.triangles()} triangoli", "(bozza)" if bozza else "")
    kit.save()


if __name__ == "__main__":
    main()
