#!/usr/bin/env python3
"""
Disegna le texture delle fontane vere (Tools/modelli/fontane.py): pietra, conci, tessere, mosaico, alghe, bronzo, ghisa, ringhiere. Tutte inventate qui,
niente foto. Quasi tutte sono chiare: il colore lo dà la tinta del materiale, così una pietra sola fa il marmo rosa, il calcare e il cemento.

    python3 Tools/genera_texture_fontane.py            # riscrive Textures/props/fontane_*.png e i loro .meta
"""
import os
import random
import re

import numpy as np
from PIL import Image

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


if __name__ == "__main__":
    for f in (pietra, conci, tessere, alga, bronzo, marmo_bruno, ghisa, ringhiera, mosaico, ringhiera_nera):
        f()
