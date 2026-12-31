#!/usr/bin/env python3
"""
Disegna le texture delle fontane vere (Tools/modelli/fontane.py): pietra, conci, tessere, mosaico, alghe, bronzo, ghisa, ringhiere. Tutte inventate qui,
niente foto. Quasi tutte sono chiare: il colore lo dà la tinta del materiale, così una pietra sola fa il marmo rosa, il calcare e il cemento.

    python3 Tools/genera_texture_fontane.py            # riscrive Textures/props/fontane_*.png e i loro .meta
    python3 Tools/genera_texture_fontane.py acanto     # solo queste (il nome della funzione)
"""
import os
import random
import re

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
DOVE = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento", "Textures", "props")
R = np.random.default_rng(1914)


def rumore(h, w, passo, ottave=3):
    """macchie morbide da 0 a 1 che si ripetono senza bordo."""
    tot, peso = np.zeros((h, w)), 0
    for o in range(ottave):
        p = max(1, passo >> o)
        a, b = max(1, h // p), max(1, w // p)
        g = R.uniform(0, 1, (a, b))
        y, x = np.arange(h) * a / h, np.arange(w) * b / w
        i, j = y.astype(int), x.astype(int)
        fy, fx = (y - i)[:, None], (x - j)[None]
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        i1, j1 = (i + 1) % a, (j + 1) % b
        q = 0.5 ** o
        tot += q * ((g[i][:, j] * (1 - fx) + g[i][:, j1] * fx) * (1 - fy) + (g[i1][:, j] * (1 - fx) + g[i1][:, j1] * fx) * fy)
        peso += q
    return tot / peso


def salva(nome, rgb, alfa=None):
    from PIL import Image                                       # qui e non in cima: fontane.py prende onda_acanto da dentro Blender, che pillow non ce l'ha
    a = np.clip(rgb, 0, 1)
    if a.ndim == 2:
        a = np.repeat(a[..., None], 3, 2)
    if alfa is not None:
        a = np.concatenate([a, alfa[..., None]], 2)
    file = os.path.join(DOVE, nome + ".png")
    Image.fromarray((a * 255 + 0.5).astype(np.uint8)).save(file, optimize=True)
    if not os.path.exists(file + ".meta"):                       # come quello di una texture uguale già importata: solo il guid è suo
        testo = open(os.path.join(DOVE, ("cmp_erba" if alfa is not None else "leuca_granito") + ".png.meta"), encoding="utf-8").read()
        guid = "%032x" % random.Random("fontane/" + nome).getrandbits(128)
        open(file + ".meta", "w", encoding="utf-8", newline="\n").write(re.sub(r"guid: [0-9a-f]+", "guid: " + guid, testo, count=1))
    print(nome, a.shape)


def grana(h, w):
    g = 0.91 + 0.10 * (rumore(h, w, 32) - 0.5) + 0.05 * (R.uniform(0, 1, (h, w)) - 0.5)
    pori = R.uniform(0, 1, (h, w)) > 0.985
    g[pori] -= 0.10
    return g


def pietra():
    g = grana(128, 128)
    c = np.stack([g, g * 0.985, g * 0.955], 2)
    m = np.clip((rumore(128, 128, 64) - 0.58) * 3, 0, 1)[..., None]
    salva("fontane_pietra", c * (1 - 0.16 * m) - 0.02 * m)


def conci():
    """un concio per giro di texture: il giunto sta sul bordo, sotto lo sporco che scola."""
    g = grana(128, 128)
    x, y = np.arange(128), np.arange(128)[:, None]
    g = g * (1 - 0.42 * np.exp(-np.minimum(x, 128 - x)[None] ** 2 / 2.0))
    g = g * (1 - 0.10 * (y / 127.0) * (0.4 + rumore(128, 128, 16)))
    salva("fontane_conci", np.stack([g, g * 0.98, g * 0.945], 2))


def tessere():
    n, lato = 16, 8
    t = np.kron(R.uniform(0.74, 1.0, (n, n)), np.ones((lato, lato)))
    f = np.arange(128) % lato
    fuga = (f == 0)
    t[fuga, :] *= 0.72
    t[:, fuga] *= 0.72
    v = np.kron(R.uniform(-0.05, 0.05, (n, n)), np.ones((lato, lato)))
    salva("fontane_tessere", np.stack([t - v, t, t + v], 2))


def mosaico():
    """le tesserine di vetro della fontana di piazza Diaz a Nardò (2,2 cm l'una, 64 per giro): panna e bianco, a chiazze oro, beige e bruno."""
    r = np.random.default_rng(2015)                                       # caso suo: le altre texture restano com'erano
    n, lato = 64, 4
    colori = np.array([[0.87, 0.85, 0.79], [0.80, 0.77, 0.70], [0.92, 0.89, 0.87], [0.80, 0.68, 0.46], [0.70, 0.55, 0.36], [0.55, 0.42, 0.32]])
    chiazze = sum(np.exp(-(((np.arange(n)[:, None] - a + n / 2) % n - n / 2) ** 2 + ((np.arange(n)[None] - b + n / 2) % n - n / 2) ** 2) / c)
                  for a, b, c in zip(r.uniform(0, n, 16), r.uniform(0, n, 16), r.uniform(3, 26, 16)))
    calde = r.uniform(0, 1, (n, n)) < 0.06 + 0.42 * np.clip(chiazze, 0, 1)
    quale = np.where(calde, r.choice([3, 3, 4, 5], (n, n)), r.choice([0, 0, 0, 1, 2], (n, n)))
    t = colori[quale] * r.uniform(0.93, 1.05, (n, n))[..., None]
    t = np.kron(t, np.ones((lato, lato, 1)))
    fuga = np.arange(n * lato) % lato == 0
    t[fuga, :] = t[fuga, :] * 0.55 + np.array([0.54, 0.50, 0.44]) * 0.45
    t[:, fuga] = t[:, fuga] * 0.55 + np.array([0.54, 0.50, 0.44]) * 0.45
    salva("fontane_mosaico", t)


def alga():
    m = rumore(128, 128, 32, 4)
    m = np.clip((m - 0.25) * 1.9, 0, 1)
    g = 0.58 + 0.40 * m + 0.05 * (R.uniform(0, 1, (128, 128)) - 0.5)
    salva("fontane_alga", np.stack([g * 0.98, g, g * 0.92], 2))


def bronzo():
    m, n = rumore(64, 64, 16), rumore(64, 64, 8)
    scuro, verde = np.array([0.20, 0.19, 0.16]), np.array([0.36, 0.43, 0.37])
    t = np.clip((m - 0.45) * 2.2, 0, 1)[..., None]
    salva("fontane_bronzo", (scuro * (1 - t) + verde * t) * (0.85 + 0.3 * n[..., None]))


def marmo_bruno():
    """il marmo del piedistallo dell'Armonia: beige rosato con l'acqua che ci cola da anni; v = altezza, 1 in alto."""
    h, w = 128, 128
    base = np.array([0.72, 0.60, 0.47]) * grana(h, w)[..., None] * 1.08
    righe = np.repeat(rumore(1, w, 8, 3), h, 0) * 0.7 + rumore(h, w, 16) * 0.3
    k = np.clip((righe - 0.42) * 3.0, 0, 1)[..., None]
    bruno = np.array([0.42, 0.29, 0.22])
    salva("fontane_marmo_bruno", base * (1 - 0.62 * k) + bruno * 0.62 * k)


def ghisa():
    """la fontanina dell'Acquedotto: vernice grigia, ruggine ai bordi e in basso, calcare sotto il rubinetto. u = giro (0,5 = davanti), v = altezza."""
    h, w = 128, 64
    v = 1 - (np.arange(h)[:, None] + 0.5) / h
    u = ((np.arange(w)[None] + 0.5) / w) * np.ones((h, 1))
    c = np.array([0.43, 0.45, 0.44]) * (0.92 + 0.16 * rumore(h, w, 16))[..., None]
    rugg = np.clip((rumore(h, w, 8, 4) - 0.66 + 0.16 * np.exp(-v / 0.10)) * 5, 0, 1)[..., None]
    c = c * (1 - 0.75 * rugg) + np.array([0.40, 0.24, 0.14]) * 0.75 * rugg
    calce = (np.exp(-((u - 0.5) / 0.07) ** 2) * (v < 0.76) * (v > 0.05) * np.clip(rumore(h, w, 8) * 1.5 - 0.25, 0, 1))[..., None]
    salva("fontane_ghisa", c * (1 - 0.55 * calce) + np.array([0.80, 0.80, 0.76]) * 0.55 * calce)


def ringhiera():
    """un campo di ringhiera (1,55 x 0,95 m): correnti, bacchette e il rombo col tondo in mezzo."""
    h, w = 128, 192
    y, x = np.mgrid[0:h, 0:w] + 0.5
    X, Y = x / w * 1.55, (1 - y / h) * 0.95
    s = 0.011
    m = (abs(Y - 0.93) < 0.018) | (abs(Y - 0.80) < s) | (abs(Y - 0.12) < 0.013)
    for k in range(11):
        b = 0.06 + k * 0.143
        if not 4 <= k <= 6:
            m |= (abs(X - b) < s) & (Y > 0.12) & (Y < 0.93)
    cx, cy = 0.775, 0.46
    for rr in (0.30, 0.17):
        m |= abs(abs(X - cx) / 0.62 * 0.62 + abs(Y - cy) - rr) < s * 1.5
    m |= np.hypot(X - cx, Y - cy) < 0.045
    m |= (abs(X - cx) < s) & (Y > cy + 0.30) & (Y < 0.80)
    m |= (abs(X - cx) < s) & (Y < cy - 0.30) & (Y > 0.12)
    c = np.array([0.13, 0.30, 0.25]) * (0.9 + 0.2 * rumore(h, w, 16))[..., None]
    salva("fontane_ringhiera", c, m.astype(float))


def ringhiera_nera():
    """ringhiera bassa di ferro nero (0,48 x 0,80 m per giro): bacchette unite a due a due da un archetto, sotto il corrimano."""
    h, w = 96, 64
    y, x = np.mgrid[0:h, 0:w] + 0.5
    X, Y = x / w * 0.48, (1 - y / h) * 0.80
    s, m = 0.0085, (abs(Y - 0.785) < 0.015) | (abs(Y - 0.06) < 0.012)
    for c in (0.12, 0.36):
        m |= (abs(abs(X - c) - 0.075) < s) & (Y > 0.06) & (Y < 0.69)
        m |= (abs(np.hypot(X - c, Y - 0.69) - 0.075) < s) & (Y >= 0.69)
    salva("fontane_ringhiera_nera", np.ones((h, w, 1)) * np.array([0.13, 0.13, 0.14]), m.astype(float))


def cocci_gallipoli():
    """il fondo della vasca di piazza Carducci a Gallipoli: un mare di creature a cocci di ceramica, dieci metri di lato, nord in alto. Disegnato qui a
    macchie, guardando la foto da terra raddrizzata sul piano: posti e colori sono quelli, i contorni sono semplificati."""
    n, lato = 512, 10.0
    def ovale(cx, cy, rx, ry, gradi=0):
        c, s = np.cos(np.radians(gradi)), np.sin(np.radians(gradi))
        return lambda x, y: (((x - cx) * c + (y - cy) * s) / rx) ** 2 + (((y - cy) * c - (x - cx) * s) / ry) ** 2 < 1
    def giro(*p):
        def f(x, y):
            si = np.zeros(x.shape, bool)
            for (ax, ay), (bx, by) in zip(p, p[1:] + p[:1]):
                if ay != by:
                    si ^= ((ay > y) != (by > y)) & (x < (bx - ax) * (y - ay) / (by - ay) + ax)
            return si
        return f
    def raggi(cx, cy, r, gradi, largo):
        def f(x, y):
            d, m = np.hypot(x - cx, y - cy), np.zeros(x.shape, bool)
            for g in gradi:
                a = np.radians(g)
                lungo, lontano = (x - cx) * np.cos(a) + (y - cy) * np.sin(a), abs((y - cy) * np.cos(a) - (x - cx) * np.sin(a))
                m |= (lungo > 0) & (lontano < largo)
            return m & (d < r)
        return f
    righe = giro((-4.6, -2.0), (-3.6, -2.5), (-2.4, -3.3), (-2.5, -4.0), (-3.4, -4.0))
    verde, celadon, turchese, rosso, scuro = (92, 188, 84), (176, 210, 190), (84, 190, 192), (140, 56, 40), (54, 58, 60)
    macchie = [(ovale(-4.3, 3.0, 1.25, 1.7), celadon), (ovale(1.0, 3.6, 2.7, 0.8), (174, 188, 92)), (ovale(-0.6, 3.9, 0.9, 0.5), (188, 196, 104)), (ovale(3.6, 3.0, 0.8, 1.0), (196, 176, 140)),
               (ovale(-3.9, 1.1, 0.95, 0.6), turchese), (ovale(-2.3, 1.3, 1.0, 0.5), turchese), (ovale(-0.9, 1.8, 0.9, 0.45), turchese), (ovale(0.4, 0.6, 1.0, 1.1), (128, 190, 172)),
               (ovale(2.6, -0.6, 1.9, 1.1), (134, 196, 186)), (ovale(4.2, 1.0, 0.8, 1.2), (146, 196, 170)),
               (giro((-4.4, 1.9), (-3.5, 3.0), (-3.2, 2.5), (-2.2, 1.7), (-2.1, 1.25), (-3.0, 1.2), (-3.9, 1.55)), rosso),
               (ovale(-2.9, 4.0, 0.40, 0.17, 125), verde), (ovale(-2.3, 4.2, 0.35, 0.15, 95), verde), (ovale(-1.6, 4.0, 0.38, 0.16, 60), verde),
               (ovale(-2.2, 3.0, 1.22, 1.15), verde), (ovale(-2.2, 3.0, 0.98, 0.92), (166, 216, 200)), (raggi(-2.2, 2.75, 1.0, (15, 62, 100, 140, 185, 230, 300), 0.10), verde),
               (ovale(-3.1, 0.4, 0.9, 0.6), (110, 142, 66)), (ovale(-1.2, 1.25, 0.95, 0.40), (190, 196, 88)),
               (ovale(-4.0, 0.75, 0.30, 0.17), scuro), (giro((-4.2, 0.75), (-4.5, 1.0), (-4.5, 0.5)), scuro), (ovale(-4.0, -1.0, 0.38, 0.18, 20), (30, 108, 172)), (giro((-4.3, -1.1), (-4.6, -0.9), (-4.6, -1.4)), (30, 108, 172)),
               (ovale(-2.4, -0.6, 0.7, 0.22, -20), (150, 80, 54)), (ovale(-1.7, -1.4, 0.95, 0.78), (222, 146, 60)), (ovale(-1.75, -1.4, 0.45, 0.36), (170, 184, 172)), (ovale(-0.9, -0.6, 0.6, 0.2, 35), (222, 146, 60)),
               (ovale(-1.6, -2.6, 1.45, 0.75), (86, 88, 84)), (ovale(-3.2, -2.0, 0.6, 0.42), celadon), (ovale(-3.4, -2.45, 0.32, 0.14, -30), verde),
               (lambda x, y: righe(x, y), rosso), (lambda x, y: righe(x, y) & (np.sin((x * 0.8 - y * 0.6) * 11) > 0.35), (120, 122, 108)),
               (ovale(-1.5, -3.75, 1.2, 0.5, -8), (176, 154, 104)), (ovale(1.0, -1.0, 1.0, 1.15), (148, 206, 124)), (ovale(1.4, -2.45, 1.3, 0.62), celadon),
               (giro((0.1, -3.4), (1.3, -2.95), (2.4, -3.05), (2.4, -3.45), (1.2, -3.3), (0.3, -3.75)), (152, 46, 42)),
               (ovale(3.2, 0.1, 1.05, 0.42), (204, 172, 88)), (ovale(2.6, -1.3, 0.9, 0.42), (200, 160, 108)), (ovale(2.6, 2.1, 1.3, 0.62), scuro), (ovale(3.7, 1.55, 0.95, 0.20, -25), scuro),
               (ovale(2.0, 2.15, 0.27, 0.21), (222, 232, 220)), (ovale(0.8, 2.35, 0.75, 0.40), (162, 106, 78)), (ovale(0.0, 1.85, 0.26, 0.22), (226, 140, 60)), (ovale(3.3, -3.2, 0.95, 0.75), (140, 182, 92)),
               (ovale(0.0, -4.2, 0.35, 0.3), scuro), (ovale(0.3, -4.1, 0.2, 0.2), (222, 232, 220))]
    # ogni coccio è la zona più vicina al suo seme; prende il colore della macchia dove sta il seme
    k = 58
    semi = (np.stack(np.meshgrid(np.arange(k), np.arange(k)), -1) + R.uniform(0.12, 0.88, (k, k, 2))) / k * lato - lato / 2
    px = (np.arange(n) + 0.5) / n * lato - lato / 2
    X, Y = np.meshgrid(px, px)
    i, j = ((Y + lato / 2) / lato * k).astype(int), ((X + lato / 2) / lato * k).astype(int)
    d1, d2, chi = np.full((n, n), 9.0), np.full((n, n), 9.0), np.zeros((n, n), int)
    for a in (-2, -1, 0, 1, 2):
        for b in (-2, -1, 0, 1, 2):
            ii, jj = np.clip(i + a, 0, k - 1), np.clip(j + b, 0, k - 1)
            if a or b:
                d = np.where((ii == i + a) & (jj == j + b), np.hypot(X - semi[ii, jj, 0], Y - semi[ii, jj, 1]), 9.0)
            else:
                d = np.hypot(X - semi[ii, jj, 0], Y - semi[ii, jj, 1])
            meglio = d < d1
            d2 = np.where(meglio, d1, np.minimum(d2, d))
            chi, d1 = np.where(meglio, ii * k + jj, chi), np.minimum(d1, d)
    base = np.array([(176, 168, 140), (160, 162, 142), (198, 190, 164), (150, 158, 130)], float)[R.choice(4, k * k, p=[.4, .25, .2, .15])]
    t, quale = base[chi], np.zeros((n, n), int)
    for v, (dentro, tinta) in enumerate(macchie):
        m = dentro(X, -Y)
        t[m], quale[m] = tinta, v + 1
    t = (t * R.uniform(0.82, 1.14, (k * k, 1))[chi] + R.uniform(-9, 9, (k * k, 3))[chi]) / 255
    fuga = np.clip(1 - (d2 - d1) / 0.026, 0, 1)
    for asse in (0, 1):
        fuga = np.maximum(fuga, (quale != np.roll(quale, 1, asse)) * 1.0)       # attorno a ogni creatura la fuga gira intera
    fuga = fuga[..., None]
    salva("fontane_cocci_gallipoli", t * (1 - 0.62 * fuga) + np.array([0.70, 0.70, 0.62]) * 0.30 * fuga)


def sbarre():
    """ringhiera di ferro nero a sbarre dritte, una ogni 13 centimetri (0,52 x 0,78 m per giro): piazza Carducci a Gallipoli."""
    h, w = 96, 64
    y, x = np.mgrid[0:h, 0:w] + 0.5
    X, Y = x / w * 0.52, (1 - y / h) * 0.78
    m = (abs(Y - 0.762) < 0.017) | (abs(Y - 0.075) < 0.012)
    for c in (0.065, 0.195, 0.325, 0.455):
        m |= (abs(X - c) < 0.0085) & (Y > 0.075)
    salva("fontane_sbarre", np.ones((h, w, 1)) * np.array([0.13, 0.13, 0.14]), m.astype(float))


def onda_acanto(X, Y):
    """le foglie d'acanto del tamburo di Gallipoli: X da -0,5 a 0,5 (il gambo è a 0, gli archi ai due capi), Y da 0 a 1. Rende (quanto sporge, quanto è cavo)."""
    lontano, apre = np.hypot(X * 1.15, Y + 0.03), np.arctan2(abs(X) * 1.15, Y + 0.03)
    piega = apre - 0.62 * lontano ** 1.4                                # le nervature partono fitte dal gambo e si aprono piegandosi in fuori
    creste = np.abs(np.sin(np.pi * (piega * 4.3 + 0.5))) ** 0.6
    cavo = np.clip((piega - 0.74) / 0.10, 0, 1) * np.clip((0.62 - Y) / 0.12, 0, 1)
    bordo = np.clip((0.5 - abs(X)) / 0.05, 0.25, 1)                     # dove si toccano le punte di due foglie
    return (0.30 + 0.70 * creste) * bordo * np.clip(lontano / 0.22, 0.55, 1) * (1 - cavo), cavo


def acanto():
    h, w = 96, 128
    y, x = np.mgrid[0:h, 0:w] + 0.5
    X, Y = x / w - 0.5, 1 - y / h
    piega, cavo = onda_acanto(X + 0.012 * np.sin(Y * 9), Y)
    g = (0.60 + 0.42 * piega) * grana(h, w) + 0.05 * (rumore(h, w, 32) - 0.5)
    sporco = np.clip((rumore(h, w, 32) - 0.45) * 1.6 + 0.9 * (0.35 - Y), 0, 1)[..., None] * 0.5 + 0.35 * cavo[..., None]
    t = g[..., None] * np.array([1.0, 0.985, 0.95])
    salva("fontane_acanto", t * (1 - sporco) + t * np.array([0.62, 0.54, 0.40]) * sporco)


if __name__ == "__main__":
    import sys
    tutte = (pietra, conci, tessere, alga, bronzo, marmo_bruno, ghisa, ringhiera, mosaico, ringhiera_nera, cocci_gallipoli, sbarre, acanto)
    for f in tutte:
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]:
            f()
