"""
Tempietto di San Miserino (campagna di San Donaci, IV secolo), com'era prima degli scavi del 2025: un ottagono chiuso in un quadrato di
7,6 x 7,4 m, con la cupola ribassata, quattro nicchie tonde negli angoli e una quadrata a levante; la sala sta 1,4 m sotto il campo. A mezzogiorno
resta la stanza con la volta a botte accanto all'ingresso crollato; a ponente il muro è sfondato. Dentro gli archi, i puntelli di tubi arrugginiti.

Fronte = mezzogiorno (l'ingresso antico): x corre a destra di chi lo guarda (levante), d verso chi guarda. L'origine è il centro della cupola,
la quota 0 la soglia della porta di tramontana, a filo del campo.
La forma è un volume "scavato" (corpo(): positivo dentro la pietra), come a Torre Capo Lupo: se ne ricava la pelle; fuori la pelle si riveste
di pietre, dentro resta intonaco.

    blender -b Modelli/san_miserino.blend --python Modelli/san_miserino.py [-- bozza]
    blender -b Modelli/san_miserino.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/san_miserino/LEGGIMI.md.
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

ID, SEME = "san_miserino", 1233
P = kit.P
m = tc.materiali("miserino_", {
    "CI": (0.76, 0.70, 0.57), "PR": (0.63, 0.61, 0.55), "SD": (0.72, 0.55, 0.30),       # pietre al sole, coi licheni grigi, coi licheni gialli
    "PE": (0.72, 0.65, 0.53), "SC": (0.58, 0.56, 0.50), "CE": (0.50, 0.48, 0.43),         # muro minuto fra le pietre, lo stesso annerito a tramontana, la fascia di malta
    "PI": (0.63, 0.49, 0.39), "PC": (0.55, 0.45, 0.36), "CO": (0.47, 0.41, 0.33),        # intonaco: rosato, sporco, coperto d'alghe
    "PN": (0.66, 0.51, 0.37), "PO": (0.74, 0.68, 0.55),                                  # muro nudo dentro; il muro da lontano
    "MO": (0.66, 0.53, 0.40), "BI": (0.80, 0.69, 0.50),                                  # conci di tufo vecchi, pilastro rifatto
    "TE": (0.60, 0.36, 0.26), "BU": (0.35, 0.33, 0.31), "RO": (0.70, 0.65, 0.54),                                  # mattoni, mosaico, massi
    "LA": (0.43, 0.43, 0.25), "GH": (0.56, 0.50, 0.38), "SL": (0.64, 0.58, 0.48),        # prato, terra, pavimento della sala
    "FE": (0.27, 0.16, 0.12), "LE": (0.50, 0.44, 0.35), "SE": (0.55, 0.48, 0.30),        # tubi, tavole, erba secca
    "VI": (0.13, 0.20, 0.08), "VF": (0.30, 0.40, 0.14),
})
PELLE = (m.PE, m.SC, m.PI, m.PC, m.CO, m.PN, m.TE)
kit.TILE.update({m.PI: 3.0, m.PC: 3.0, m.CO: 3.0})
kit.FLAT_SHEETS = tuple(kit.FLAT_SHEETS) + PELLE + (m.PO, m.LA, m.GH, m.SL)
# ---- la pianta (dal rilievo pubblicato) ------------------------------------------------------------------------------------
X0, X1, D0, D1 = -3.55, 4.01, -3.70, 3.67                       # il quadrato
VX, VD = 0.94, 1.02                                             # mezzi lati dritti dell'ottagono
AX, AD = 2.76, 2.81                                             # quanto distano dal centro
OTTO = [(-VX, -AD), (VX, -AD), (AX, -VD), (AX, VD), (VX, AD), (-VX, AD), (-AX, VD), (-AX, -VD)]
NICCHIE = ((1.97, -2.02, 1.0), (1.98, 2.05, 1.0), (-1.91, 2.02, 1.0), (-1.91, -2.03, 1.0))        # centri e raggio: NE, SE, SO, NO
FONDO, IMPOSTA, CORDOLO = -1.42, 1.15, (2.38, 2.64)
GROSSA = [0]                                                    # 1 = volte più grosse, per la maglia larga da lontano (se no si buca)
VOLTA = (2.56, 1.60)                                            # asse della stanza a mezzogiorno e imposta della botte
CUPOLA = ((2.3, 3.60), (2.50, 3.57), (2.88, 3.44), (3.30, 3.08), (3.62, 2.68), (4.00, 2.14), (4.28, 1.66), (4.46, 1.05), (4.56, 0.6), (4.66, 0.0))      # quota, raggio di fuori
FINE = 8.07                                                     # il capo della stanza


def onda(u, z, seme):
    u, z = np.asarray(u, float), np.asarray(z, float)
    i, j = np.floor(u), np.floor(z)
    a, b = u - i, z - j
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    h = lambda x, y: np.mod(np.sin(x * 127.1 + y * 311.7 + seme * 74.7) * 43758.5453, 1.0) * 2 - 1
    return (h(i, j) * (1 - a) + h(i + 1, j) * a) * (1 - b) + (h(i, j + 1) * (1 - a) + h(i + 1, j + 1) * a) * b


def liscio(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def lin(x, punti):
    return np.interp(x, [p[0] for p in punti], [p[1] for p in punti])


def minimo(*a):
    r = a[0]
    for q in a[1:]:
        r = np.minimum(r, q)
    return r


def massimo(*a):
    r = a[0]
    for q in a[1:]:
        r = np.maximum(r, q)
    return r


def arco(u, z, r, zi):
    """quanto si è dentro un'apertura ad arco tondo: mezza larghezza r, imposta zi."""
    return np.where(z < zi, r - np.abs(u), r - np.hypot(u, z - zi))


def cima(x, d):
    """quanto resta alto il muro attorno alla cupola."""
    z = np.full(np.shape(x), 2.46)
    no = (x < 0.3) & (d < -0.5)
    so = (x < 0.3) & (d >= -0.5)
    z = np.where(no, np.minimum(lin(x, ((-3.55, 2.30), (-3.25, 2.62), (-2.9, 2.85), (-2.3, 2.5), (-2.0, 2.46))) + 0.15 * liscio(-2.9, -2.2, d) * liscio(-2.7, -3.2, x),
                                lin(d, ((-3.7, 2.72), (-3.45, 2.80), (-2.5, 2.98), (-1.3, 2.98), (-0.5, 2.6)))), z)
    z = np.where(so, lin(x, ((-3.55, 1.95), (-3.30, 2.25), (-3.16, 2.95), (-2.9, 3.10), (-2.2, 3.10), (-1.5, 2.95), (-0.5, 2.75), (0.3, 2.6))) - 0.45 * liscio(1.4, 0.6, d) * liscio(-2.8, -3.3, x), z)
    ne = (x >= 0.3) & (d < 1)
    z = np.where(ne, np.minimum(lin(x, ((0.3, 2.46), (3.3, 2.44), (3.75, 2.28), (4.01, 1.95))), lin(d, ((-3.7, 2.47), (-3.4, 2.47), (-2, 2.5), (1, 2.5)))) - 0.45 * np.clip(1 - (X1 - x + d - D0) / 0.7, 0, 1), z)
    return z + 0.05 * onda(x * 2.7, d * 2.7, 5)


def solido(x, z, d):
    """la pietra com'era, senza i vuoti."""
    quadro = minimo(x - X0, X1 - x, d - D0, D1 - d, (cima(x, d) - z) * 0.85)
    r = np.hypot(x - 0.03, d)
    cupola = np.minimum((lin(z, CUPOLA) - r) * lin(z, ((2.4, 1.0), (3.2, 0.80), (4.1, 0.58), (4.5, 0.3))), (4.62 - z) * 0.95)
    cupola = np.where(z > 1.9, cupola, -1.0)
    cupola = np.minimum(cupola, minimo(x - X0, X1 - x, d - D0, D1 - d))
    # gli speroni a ponente, resti della stanza perduta
    sno = minimo(x + 4.12 + 0.1 * onda(z * 3, d * 3, 8), -3.4 - x, d + 2.70, -2.05 - d, (1.95 + 0.5 * liscio(-4.0, -3.6, x) - z) * 0.85)
    sso = minimo(x + 3.90, -3.4 - x, d - 3.05, D1 - d, (2.02 + 0.3 * liscio(-3.9, -3.6, x) - z) * 0.85)
    # la stanza a mezzogiorno
    wx = 1.02 + 0.045 * (d - 3.67)
    tetto = lin(d, ((3.6, 2.55), (5.6, 2.56), (6.2, 2.62), (7.3, 2.68), (8.1, 2.70))) - 0.62 * np.maximum(0, x - VOLTA[0] - 0.45) ** 1.4
    tetto = np.where((x > 3.0) & (d > 7.2), np.minimum(tetto, 2.72 - liscio(3.0, 3.5, x) * 0.82 * liscio(7.2, 7.6, d)), tetto)
    stanza = minimo(x - wx, X1 - 0.03 - x, d - 3.4, FINE - 0.06 * (x - 1.3) - d, (tetto - z) * 0.85)
    # il pilastro dell'ingresso e quel che resta della sua volta, attaccato al muro della stanza
    pila = minimo(x + 1.57, -0.97 - x, d - 3.4, 4.60 - d, (1.72 + 0.55 * liscio(4.3, 3.8, d) + 0.25 * liscio(-1.5, -1.1, x) * liscio(4.6, 4.2, d) - z) * 0.85)
    a = np.degrees(np.arctan2(z - 1.50, x - 0.02))
    rr = np.hypot(x - 0.02, z - 1.50)
    guscio = minimo(rr - 1.0, 1.32 - rr, d - 3.4, np.radians(lin(d, ((3.67, 66), (4.1, 50), (4.8, 30), (5.6, 12), (6.2, -5))) - a) * 1.1, np.radians(a + 20))
    guscio = np.where(z > 1.2, guscio, -1.0)
    return massimo(quadro, cupola, sno, sso, stanza, pila, guscio)


def sala(x, z, d):
    """il vuoto della sala: ottagono, nicchie, cupola."""
    u, w = np.abs(x), np.abs(d)
    dr = np.array([AX - VX, AD - VD])                              # il lato obliquo
    n = np.array([AD - VD, AX - VX]) / np.hypot(*dr)
    obliquo = n[0] * VX + n[1] * AD - (n[0] * u + n[1] * w)
    otto = minimo(AX - u, AD - w, obliquo)
    tondo = 2.95 - np.hypot(x, d)
    k = liscio(1.95, 2.42, z)
    pianta = otto * (1 - k) + tondo * k
    vaso = np.where(z < 2.5, pianta, (1 - np.sqrt((np.hypot(x, d) / (2.93 - 0.2 * GROSSA[0])) ** 2 + ((z - 2.5) / (1.79 - 0.35 * GROSSA[0])) ** 2)) * 2.2)
    for xc, dc, r in NICCHIE:
        sx, sd = np.sign(xc), np.sign(dc)
        cil = np.where(z < IMPOSTA, r - np.hypot(x - xc, d - dc), r - np.sqrt((x - xc) ** 2 + (d - dc) ** 2 + ((z - IMPOSTA) * 1.04) ** 2))
        oltre = (n[0] * x * sx + n[1] * d * sd) - (n[0] * VX + n[1] * AD)
        lungo = (x * sx - (VX + AX) / 2) * n[1] - (d * sd - (VD + AD) / 2) * n[0]
        vaso = np.maximum(vaso, np.where(oltre > 0.30, cil, np.where(oltre > -0.3, np.minimum(cil, arco(lungo, z, 0.87, IMPOSTA - 0.02)), -1.0)))
    est = np.minimum(arco(d + 0.03, z, 0.97, 0.98), np.minimum(x - 2.4, 3.17 - x))
    return np.maximum(vaso, est)


def volta(x, z, d):
    """il vuoto della stanza con la botte."""
    r = lin(d, ((3.67, 0.95), (7.4, 0.83), (8.1, 0.83)))
    z = np.where(z > VOLTA[1], VOLTA[1] + (z - VOLTA[1]) * (lin(d, ((3.67, 1.24), (5.8, 1.16), (7.2, 1.0))) + GROSSA[0] * 0.35), z)      # verso la sala la volta è più bassa
    dentro = np.minimum(arco((x - VOLTA[0] - 0.01) * 0.93, z, r * 0.95, VOLTA[1]), d - D1 - 0.01)
    bocca = lin(z, ((0.2, 2.13), (0.75, 2.17), (1.45, 2.32), (1.53, 2.16), (2.6, 2.18)))                       # il pilastro di testa coi suoi blocchi sporgenti
    spalla = lin(z, ((0.3, 3.18), (1.1, 3.22), (1.5, 3.2), (2.6, 3.12)))
    return np.where(d > 7.48, minimo(dentro, x - bocca, spalla - x), dentro)


def varchi(x, z, d):
    """porte e sfondamenti: quanto si è dentro il vuoto, e quale."""
    mosso = 0.07 * onda(z * 2.6, x * 2.1 + d * 2.3, 31) + 0.05 * onda(z * 5.5, x * 4.3 - d * 4.1, 33)
    nord = minimo(np.where(d < -3.12, arco(x, z, 0.905, 0.81), arco(x, z, 0.95, 1.0)), -2.5 - d, d + 4.3)
    sud = minimo(np.where(d > 3.1, arco(x + 0.0, z, 0.98, 1.42), arco(x, z, 0.94, 1.18)), d - 2.5, 4.9 - d)
    c, mezza = lin(z, ((0.2, 0.0), (0.9, -0.12), (1.7, -0.22), (2.43, -0.55))), lin(z, ((0.4, 1.66), (0.9, 1.55), (1.4, 1.42), (1.8, 1.16), (2.2, 0.66), (2.44, 0.0), (2.6, -0.4)))
    ovest = minimo(mezza + mosso - np.abs(d - c), -2.4 - x, x + 4.6)
    est = minimo(lin(z, ((0.2, 0.92), (0.8, 0.86), (1.3, 0.70), (1.65, 0.4), (1.82, 0.0), (2.0, -0.4))) + mosso * 0.8 - np.abs(d + 0.05), x - 2.9, 4.6 - x)
    incasso = minimo(1.14 - np.abs(d + 0.06), x - 3.80, 1.95 + 0.12 * onda(d * 2.5, 3.3, 12) - z)
    fianco = minimo(lin(z, ((-0.2, 0.42), (0.6, 0.38), (1.1, 0.15), (1.25, -0.2))) + mosso * 0.8 - np.abs(x - 2.30), d - 2.6, 4.2 - d, z + 0.62)
    lato = minimo(lin(z, ((0.2, 1.06), (0.9, 0.98), (1.35, 0.80), (1.62, 0.0), (1.8, -0.4))) + mosso - np.abs(d - 5.08 - 0.12 * (1 - z)), x - 0.4, 2.3 - x)
    return np.stack([np.broadcast_to(q, np.broadcast(x, z, d).shape) for q in (nord, sud, ovest, np.maximum(est, incasso), fianco, lato)])


def corpo(x, z, d):
    """quanto si è dentro la pietra (metri, circa): positivo dentro."""
    x, z, d = (np.asarray(q, float) for q in (x, z, d))
    vuoto = massimo(sala(x, z, d), volta(x, z, d))
    f = np.minimum(solido(x, z, d), -np.maximum(vuoto, varchi(x, z, d).max(axis=0)))
    fuori = np.where(vuoto > -0.25, 0.006, 0.035)                       # dentro l'intonaco è quasi liscio
    return f - 0.02 + fuori * onda(x * 2.9 + z * 0.9, z * 3.1 + d * 2.7, 17)


def pende(x, z, d, e=0.07):
    """la direzione in fuori, per uno o più punti."""
    n = -np.stack([corpo(x + e, z, d) - corpo(x - e, z, d), corpo(x, z + e, d) - corpo(x, z - e, d), corpo(x, z, d + e) - corpo(x, z, d - e)], axis=-1)
    return n / np.maximum(1e-6, np.linalg.norm(n, axis=-1, keepdims=True))


def dove(x, z, d):
    """0 = faccia di fuori, 1 = sala, 2 = stanza con la volta, 3 = taglio rotto (pietra viva), 4 = sguancio di una porta."""
    s, a, b, v = solido(x, z, d), sala(x, z, d), volta(x, z, d), varchi(x, z, d)
    t = np.stack([-s, a, b, v[2:].max(axis=0), v[:2].max(axis=0)])
    return t.argmax(axis=0)


# ---- il terreno ------------------------------------------------------------------------------------------------------------
def quota(x, d):
    """il campo attorno, la sala sotto, i cumuli di terra che entrano dalle aperture, i gradini a mezzogiorno."""
    x, d = np.asarray(x, float), np.asarray(d, float)
    fuori = 0.06 + 0.20 * liscio(-1, 5, d) + 0.10 * liscio(1, 4, x) + 0.05 * onda(x * 0.8, d * 0.8, 3)
    bordo = np.maximum(np.maximum(np.abs(x) - 5.4, np.maximum(-d - 5.4, d - 8.9)), 0)
    fuori = fuori * (1 - liscio(0.0, 1.5, bordo)) - 0.05 * liscio(0.8, 1.6, bordo)
    giu = FONDO + 0.05 * onda(x * 1.3, d * 1.3, 7)
    # i cumuli: dalla porta di tramontana, dallo sfondamento di ponente, dalla nicchia di levante
    giu = np.maximum(giu, lin(-d + 0.10 * onda(x * 2, d * 2, 9), ((1.2, FONDO - 0.1), (1.5, FONDO), (3.45, 0.0), (4, 0.02))) - 0.35 * liscio(0.9, 1.9, np.abs(x)))
    giu = np.maximum(giu, lin(-x + 0.12 * onda(x * 2, d * 2, 10), ((1.3, FONDO - 0.1), (1.7, FONDO), (2.5, -0.55), (3.4, 0.22), (4, 0.15))) - 0.5 * liscio(1.0, 2.0, np.abs(d)))
    giu = np.maximum(giu, np.where(np.abs(d + 0.03) < 1.2, lin(x, ((2.55, FONDO - 0.1), (2.75, -1.05), (3.2, -0.25), (3.75, 0.24), (4, 0.3))), -9))
    giu = np.maximum(giu, np.where(np.abs(x) < 1.25, lin(d, ((2.3, FONDO - 0.1), (2.6, FONDO), (2.72, -1.36), (4.50, -0.24), (4.72, 0.10), (5, 0.2))), -9))
    dentro = minimo(x + 3.35, 3.5 - x, d + 3.35, np.where(np.abs(x + 0.02) < 1.15, 4.6, 3.45) - d)
    return np.where(dentro > 0, giu, fuori)


def terra():
    """prato e terra battuta: un tappeto fine dentro e attorno ai muri, più largo verso il campo."""
    passi = lambda a, b, n: list(np.linspace(a, b, n + 1))
    xs = passi(-7.2, -4.2, 6)[:-1] + passi(-4.2, 4.2, 42)[:-1] + passi(4.2, 7.3, 6)
    ds = passi(-7.2, -4.2, 6)[:-1] + passi(-4.2, 8.2, 62)[:-1] + passi(8.2, 10.6, 5)
    X, D = np.meshgrid(xs, ds, indexing="ij")
    Z = quota(X, D)
    gruppi = {}
    for i in range(len(xs) - 1):
        for j in range(len(ds) - 1):
            x, d = (xs[i] + xs[i + 1]) / 2, (ds[j] + ds[j + 1]) / 2
            z = float(Z[i:i + 2, j:j + 2].max())
            if all(corpo(a, z + 0.06, b) > 0.16 for a in xs[i:i + 2] for b in ds[j:j + 2]):
                continue                                                  # sotto i muri
            dentro = abs(x) < 3.5 and -3.4 < d < 3.6
            erba = onda(x * 0.9, d * 0.9, 21) + 0.5 * onda(x * 2.3, d * 2.3, 22)
            if dentro:
                mat = m.GH if z > FONDO + 0.22 else m.SL
            else:                                                         # il sentiero verso tramontana e il giro calpestato
                sent = 1.3 - abs(x + 0.25 * (d + 4)) if d < -3.6 else 0.35 - abs(d + 3.9) if x > -3.5 else -1
                mat = m.GH if sent + 0.7 * erba > 0.25 or (2.0 + 0.3 * erba < x < 3.5 and 3.6 < d < 8.2 + erba) or (abs(x) < 0.9 + 0.3 * erba and 3.5 < d < 5.6 + 0.5 * erba) else m.LA
            gruppi.setdefault(mat, []).append((i, j))
    for mat, celle in gruppi.items():
        idx, v, f = {}, [], []
        for i, j in celle:
            q = []
            for a, b in ((i, j + 1), (i + 1, j + 1), (i + 1, j), (i, j)):
                if (a, b) not in idx:
                    idx[a, b] = len(v)
                    v.append(P(float(X[a, b]), float(Z[a, b]), float(D[a, b])))
                q.append(idx[a, b])
            f.append(q)
        kit.add(mat, v, f)


# ---- la pelle --------------------------------------------------------------------------------------------------------------
def maglia(p):
    """superficie della forma, una maglia di quadri (surface nets) di lato p, coi vertici riportati sulla forma."""
    xs, zs, ds = np.arange(-4.45, 4.5, p), np.arange(-2.0, 5.0, p), np.arange(-4.15, 8.55, p)
    F = np.stack([corpo(x, *np.meshgrid(zs, ds, indexing="ij")) for x in xs])
    s = F > 0
    u = np.stack([s[a:s.shape[0] - 1 + a, b:s.shape[1] - 1 + b, c:s.shape[2] - 1 + c] for a in (0, 1) for b in (0, 1) for c in (0, 1)])
    celle = np.argwhere(u.any(axis=0) & ~u.all(axis=0))
    spigoli = [((a >> 2 & 1, a >> 1 & 1, a & 1), (b >> 2 & 1, b >> 1 & 1, b & 1)) for a in range(8) for b in (a | 1, a | 2, a | 4) if b != a]
    q, c = np.zeros((len(celle), 3)), np.zeros(len(celle))
    for A, B in spigoli:
        fa, fb = F[tuple((celle + A).T)], F[tuple((celle + B).T)]
        t = (fa > 0) != (fb > 0)
        k = np.where(t, fa / np.where(t, fa - fb, 1), 0)[:, None]
        q += np.where(t[:, None], np.array(A) + (np.array(B) - np.array(A)) * k, 0)
        c += t
    v = celle + q / c[:, None]
    v = v * p + (xs[0], zs[0], ds[0])
    for _ in range(3):                                                    # ogni vertice torna sulla forma, senza allontanarsi dalla sua cella
        n = pende(*v.T, e=0.03)
        v = v + n * np.clip(corpo(*v.T), -0.3 * p, 0.3 * p)[:, None] * 0.7
    indice = {tuple(k): i for i, k in enumerate(celle)}
    facce = []
    for asse in range(3):
        o1, o2 = [(1, 2), (2, 0), (0, 1)][asse]
        a = [slice(None)] * 3
        b = [slice(None)] * 3
        a[asse], b[asse] = slice(0, -1), slice(1, None)
        for k in np.argwhere(s[tuple(a)] != s[tuple(b)]):
            giro = []
            for e1, e2 in ((0, 0), (1, 0), (1, 1), (0, 1)):
                w = k.copy()
                w[o1] -= e1
                w[o2] -= e2
                giro.append(indice.get(tuple(w)))
            if None not in giro:
                facce.append(giro if s[tuple(k)] else giro[::-1])
    n = pende(*v.T, e=0.04)
    prova = np.array([P(*q) for q in v])
    f = facce[len(facce) // 2]
    fuori = np.array([n[f[0]][0], -n[f[0]][2], n[f[0]][1]])
    if np.cross(prova[f[1]] - prova[f[0]], prova[f[2]] - prova[f[0]]) @ fuori < 0:
        facce = [q[::-1] for q in facce]
    return v, facce


def stende(mat, v, giri):
    usati = sorted({w for q in giri for w in q})
    dv = {w: t for t, w in enumerate(usati)}
    kit.add(mat, [P(*v[w]) for w in usati], [[dv[w] for w in q] for q in giri])


def pelle():
    v, facce = maglia(0.125)
    c = np.array([v[q].mean(axis=0) for q in facce])
    k, n = dove(*c.T), pende(*c.T)
    alga = onda(c[:, 0] * 1.5 + c[:, 2], c[:, 1] * 1.5 + c[:, 2] * 0.7, 51) + 0.6 * onda(c[:, 0] * 3.6 - c[:, 2] * 2, c[:, 1] * 3.6, 52) + 0.55 * liscio(0.9, 1.9, c[:, 1]) - 0.25
    nudo = onda(c[:, 0] * 1.1 - c[:, 2], c[:, 1] * 1.3, 54)
    r = np.hypot(c[:, 0], c[:, 2])
    az = np.degrees(np.arctan2(c[:, 0], c[:, 2]))                         # 0 = mezzogiorno, 90 = levante
    gruppi, vive = {}, []
    for i, q in enumerate(facce):
        x, z, d = c[i]
        if k[i] in (0, 3):
            mat = m.SC if -n[i, 2] + 0.25 * n[i, 1] > 0.35 and k[i] == 0 else m.PE
            vive.append(q)
        elif k[i] == 2:
            mat = m.PN if nudo[i] > 0.0 or z > 1.9 else m.PI if alga[i] < 0.3 else m.PC
        elif z > CORDOLO[0]:
            if r[i] < 0.62 or (18 < az[i] < 62 and 2.5 < z < 3.55 and r[i] > 1.9):
                mat = m.PN                                                # la chiazza in cima e quella verso l'ingresso, rifatte a scaglie
            else:
                mat = m.CO if alga[i] > 0.42 else m.PC if alga[i] > 0.0 else m.PI
        elif x < -0.9 and d > 0.9 and z < 1.5 or nudo[i] > 0.68:
            mat = m.PN                                                    # la nicchia di sud-ovest è murata a vista
        else:
            mat = m.CO if alga[i] > 0.6 else m.PC if alga[i] > 0.22 else m.PI
        gruppi.setdefault(mat, []).append(q)
    for mat, g in gruppi.items():
        stende(mat, v, g)
    return v, vive


# ---- le pietre -------------------------------------------------------------------------------------------------------------
CONCI = []                                                                # (asse, filo, a0, a1, z0, z1): dove stanno i blocchi grandi


def coperto(c):
    x, z, d = c
    if z > 2.13 and z < 2.55 and d < -3.45 and -2.3 < x < 3.05:            # la fascia di malta liscia sopra la porta
        return True
    if d < -3.5 and 0.86 < math.hypot(x, max(0, z - 0.81)) < 1.1 and z > 0.75:
        return True
    for asse, filo, a0, a1, z0, z1 in CONCI:
        u, w = (x, d) if asse == "d" else (d, x)
        if a0 - 0.02 < u < a1 + 0.02 and z0 - 0.02 < z < z1 + 0.02 and abs(w - filo) < 0.3:
            return True
    return False


def pietre(v, facce):
    """un punto ogni pietra, sparso sulla pelle; ogni pietra è la zona più vicina al suo punto, tagliata a metà strada dalle vicine."""
    caso = random.Random(SEME + 1)
    punti0 = []
    for q in facce:
        a, b, c, e = (v[w] for w in q)
        for _ in range(4):
            s, t = caso.random(), caso.random()
            punti0.append((a * (1 - s) + b * s) * (1 - t) + (e * (1 - s) + c * s) * t)
    caso.shuffle(punti0)
    punti0 = np.array(punti0)
    versi0, suolo0, dov0 = pende(*punti0.T), quota(punti0[:, 0], punti0[:, 2]), dove(*punti0.T)
    quote_, misure = (0.004, 0.03, 0.16, 0.5, 1.01), (1.7, 1.3, 1.0, 0.8, 0.66)
    ordine = sorted(range(len(punti0)), key=lambda i: -next(g for p, g in zip(quote_, misure) if i < p * len(punti0)))
    lato, celle, punti = 0.42, {}, []
    chiave = lambda p: (int(p[0] // lato), int(p[1] // lato), int(p[2] // lato))

    def vicini(p):
        a, b, c = chiave(p)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for k in (-1, 0, 1):
                    yield from celle.get((a + i, b + j, c + k), ())
    for i in ordine:
        c, n = punti0[i], versi0[i]
        if c[1] < suolo0[i] - 0.12 or coperto(c) or (n[1] < -0.5 and dov0[i] == 0):
            continue
        quanto = next(g for p, g in zip(quote_, misure) if i < p * len(punti0))
        su = abs(n[1]) > 0.7
        r = (0.102 if c[1] < 0.75 else 0.088) * quanto * caso.uniform(0.9, 1.1)
        k = 1.5 if su or c[1] > 2.5 else 2.3                              # nei muri le pietre stanno sdraiate, sulla cupola meno
        if any(math.sqrt((c[0] - q[0][0]) ** 2 + (k * (c[1] - q[0][1])) ** 2 + (c[2] - q[0][2]) ** 2) < r + q[1] for q in vicini(c)):
            continue
        q = (c, r, n, k)
        celle.setdefault(chiave(c), []).append(q)
        punti.append(q)
    for c, r, n, k in punti:
        if caso.random() < 0.30:                                         # qui resta il muro minuto disegnato sulla pelle
            continue
        u = np.cross(n, (0, 1, 0)) if abs(n[1]) < 0.9 else np.array([math.cos(r * 99), 0, math.sin(r * 99)])
        u = u - n * (u @ n)
        u /= np.linalg.norm(u)
        w = np.cross(u, n)
        if w[1] < 0:
            w = -w
        t = max(0.7, min(1.3, r / 0.11))
        poli = [(x * t, y * t) for x, y in ((-0.30, -0.10), (-0.18, -0.17), (0.18, -0.17), (0.30, -0.10), (0.30, 0.10), (0.18, 0.17), (-0.18, 0.17), (-0.30, 0.10))]
        for p, rp, np_, _ in vicini(c):
            g = p - c
            if not 1e-9 < g @ g < 0.5 or np_ @ n < 0.1:
                continue
            a, b = g @ u, g @ w
            b2 = b * k
            s = (a * a + b * b2) * r / (r + rp)
            f, nuovo = [a * x + b2 * y - s for x, y in poli], []
            for i in range(len(poli)):
                (xa, ya), (xb, yb), fa, fb = poli[i], poli[(i + 1) % len(poli)], f[i], f[(i + 1) % len(poli)]
                if fa <= 0:
                    nuovo.append((xa, ya))
                if fa * fb < 0:
                    t = fa / (fa - fb)
                    nuovo.append((xa + (xb - xa) * t, ya + (yb - ya) * t))
            poli = nuovo
            if len(poli) < 3:
                break
        netti = []
        for p in poli:
            if not netti or math.dist(p, netti[-1]) > 0.055:
                netti.append(p)
        if len(netti) > 3 and math.dist(netti[0], netti[-1]) < 0.055:
            netti.pop()
        if len(netti) < 3:
            continue
        cx, cy = sum(p[0] for p in netti) / len(netti), sum(p[1] for p in netti) / len(netti)
        alto = caso.uniform(0.012, 0.05) * (0.6 + 0.4 * r / 0.1)
        ia, ib, tondo, z = caso.uniform(-0.2, 0.2), caso.uniform(-0.2, 0.2), caso.uniform(0.01, 0.03) * min(1, r / 0.08), []
        for rientra, o in ((0.002, -0.05), (0.006 + tondo, alto)):
            for x, y in netti:
                l = math.hypot(x - cx, y - cy) or 1
                f = max(0.4, 1 - rientra / l) * caso.uniform(0.88, 1.02)
                xx, yy = cx + (x - cx) * f, cy + (y - cy) * f
                z.append(c + u * xx + w * yy + n * (o + ((xx - cx) * ia + (yy - cy) * ib if o > 0 else 0)))
        t, z = len(netti), np.array(z)
        for _ in range(6):                                                # sugli spigoli del muro la pietra non deve sporgere nel vuoto
            f = corpo(*z.T) < -0.065
            if not f.any():
                break
            h = c + ((z - c) @ n)[:, None] * n
            z = np.where(f[:, None], h + (z - h) * 0.72, z)
        for _ in range(5):                                                # né bucare la cupola, che è sottile
            f = sala(*z.T) > -0.05
            if not f.any():
                break
            z = z + n * 0.03 * f[:, None]
        if (sala(*z.T) > -0.03).any() and c[1] > 2.6:
            continue
        z = list(z)
        gira = np.dot(np.cross(np.array(P(*(c + u))) - np.array(P(*c)), np.array(P(*(c + w))) - np.array(P(*c))), np.array(P(*(c + n))) - np.array(P(*c))) > 0
        f = [list(range(t, 2 * t))] + [[i, (i + 1) % t, t + (i + 1) % t, t + i] for i in range(t)]
        # i licheni: grigi a tramontana e sulla cupola, gialli in cima alla stanza di mezzogiorno
        ombra = -n[2] * 0.8 + 0.35 * n[1] + 0.35 * float(onda(c[0] * 1.3, c[1] * 1.3 + c[2], 71)) + caso.uniform(-0.25, 0.25)
        giallo = c[2] > 6.6 and c[1] > 2.45 and 1.6 < c[0] < 3.4 or c[2] > 4.5 and c[1] > 2.4 and caso.random() < 0.2
        mat = m.SD if giallo and caso.random() < 0.65 else m.MO if c[1] < 2.6 and float(max(sala(*c), volta(*c))) > -0.45 and float(solido(*c)) > 0.07 and caso.random() < 0.75 else m.PR if ombra > 0.42 else m.CI
        kit.add(mat, [P(*q) for q in z], f if gira else [q[::-1] for q in f])


# ---- pezzi squadrati -------------------------------------------------------------------------------------------------------
def blocco(mat, v):
    """otto spigoli (quattro sotto, quattro sopra), con le facce girate in fuori."""
    c, f = np.mean(v, axis=0), []
    for q in ([0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]):
        w = np.array([v[i] for i in q])
        f.append(q if np.cross(w[2] - w[0], w[3] - w[1]) @ (w.mean(axis=0) - c) > 0 else q[::-1])
    kit.add(mat, [tuple(q) for q in v], f)


def concio(caso, mat, asse, filo, verso, a0, a1, z0, z1, sporge=0.035, dietro=0.35):
    """un blocco grande in un muro: asse = "d" se il muro è un filo di d; verso = da che parte guarda."""
    CONCI.append((asse, filo, a0, a1, z0, z1))
    g, v = lambda q: caso.uniform(-q, q), []
    for z in (z0 + 0.008, z1 - 0.008):
        for a, s in ((a0 + 0.008, -dietro), (a1 - 0.008, -dietro), (a1 - 0.008, sporge), (a0 + 0.008, sporge)):
            a, w, zz = a + g(0.018), filo + verso * (s + (g(0.014) if s > 0 else 0)), z + g(0.014)
            v.append(P(a, zz, w) if asse == "d" else P(w, zz, a))
    blocco(mat, v)


def conci():
    caso = random.Random(SEME + 2)
    q = lambda *a, **k: concio(caso, k.pop("mat", m.RO), *a, **k)
    # a tramontana, a destra della porta guardandola: tre corsi di blocchi
    for a0, a1, z0, z1 in ((-3.55, -2.45, 0.05, 0.64), (-2.45, -1.72, 0.03, 0.62), (-3.55, -2.95, 0.66, 1.10), (-2.95, -2.05, 0.66, 1.11), (-2.05, -1.45, 0.68, 1.09), (-3.42, -2.7, 1.13, 1.70), (-2.7, -2.1, 1.13, 1.66)):
        q("d", D0, -1, a0, a1, z0, z1)
    for a0, a1, z0, z1 in ((-3.70, -2.95, 0.05, 0.64), (-3.70, -3.1, 0.66, 1.10), (-3.66, -2.75, 1.13, 1.70)):
        q("x", X0, -1, a0, a1, z0, z1)
    # lo spigolo di nord-est e i blocchi ai lati della nicchia di levante
    for a0, a1, z0, z1 in ((-2.95, -2.05, 0.28, 0.72), (-3.62, -3.05, 0.25, 0.58), (-1.75, -1.25, 0.25, 0.60), (2.1, 2.9, 0.3, 0.62), (4.2, 5.1, 0.28, 0.55)):
        q("x", X1, 1, a0, a1, z0, z1)
    # il pilastro in testa alla stanza di mezzogiorno
    for a0, a1, z0, z1 in ((1.72, 2.16, 0.20, 0.66), (1.48, 2.20, 0.68, 1.13), (1.83, 2.40, 1.15, 1.51)):
        q("d", 8.04, 1, a0, a1, z0, z1, sporge=0.05, dietro=0.5)
    q("d", 8.03, 1, 1.74, 2.16, 1.522, 1.562, mat=m.TE, sporge=0.02)
    for a0, a1, z0, z1 in ((3.2, 3.86, 0.25, 0.72), (3.26, 3.82, 0.74, 1.12)):
        q("d", 7.98, 1, a0, a1, z0, z1, sporge=0.02)
    # lo spigolo di sud-ovest, lo sperone e il pilastro dell'ingresso
    for a0, a1, z0, z1 in ((-3.86, -3.25, 0.2, 0.62), (-3.86, -3.35, 0.64, 1.18), (-1.57, -1.0, 0.18, 0.5)):
        q("d", D1 if a0 < -2 else 4.60, 1, a0, a1, z0, z1, sporge=0.03)
    q("d", -2.05, 1, -4.08, -3.56, 0.45, 1.72, sporge=0.03, dietro=0.3)     # il blocco dell'arcosolio, liscio
    # l'arco della porta di tramontana: scaglie messe a raggiera
    n = 38
    for i in range(n):
        t, l = math.pi * (i + 0.5) / n, caso.uniform(0.14, 0.25)
        h = math.pi / n * 0.43
        v = []
        for r, e in ((0.885, h), (0.90 + l, h * 1.15)):
            for s, o in ((-1, -0.3), (1, -0.3), (1, 0.03 + caso.uniform(0, 0.025)), (-1, 0.03 + caso.uniform(0, 0.02))):
                v.append(P(r * math.cos(t + s * e), 0.81 + r * math.sin(t + s * e), D0 - o))
        blocco(m.PR if caso.random() < 0.6 else m.CI, v)
    # la fascia di malta liscia fra il muro e la cupola
    pez = np.linspace(-2.2, 2.9, 12)
    for a, b in zip(pez, pez[1:]):
        v = [P(x, z + caso.uniform(-0.012, 0.012), d) for z in (2.245, 2.44) for x, d in ((a, -3.3), (b, -3.3), (b, D0 - 0.004), (a, D0 - 0.004))]
        blocco(m.CE, v)


def pilastri():
    """gli otto pilastri della sala: i due a ponente sono crollati, quello a ponente della porta è rifatto nuovo."""
    caso = random.Random(SEME + 3)
    for i, (x, d) in enumerate(OTTO):
        if i in (6, 7):
            continue
        prima, dopo = OTTO[i - 1], OTTO[(i + 1) % 8]
        obl, dri = (dopo, prima) if i % 2 else (prima, dopo)
        t = np.array([obl[0] - x, obl[1] - d])
        t /= np.hypot(*t)
        s = np.array([x - dri[0], d - dri[1]])                             # lungo il lato dritto, verso il pilastro
        s /= np.hypot(*s)
        est = np.array([0, np.sign(d)]) if abs(d) > 2 else np.array([np.sign(x), 0])
        nd = np.array([np.sign(x), np.sign(d)]) * (AD - VD, AX - VX) / math.hypot(AX - VX, AD - VD)
        o = np.array([x, d]) - s * 0.05 - nd * 0.02
        nuovo = i == 0
        base = [o, o + t * 0.46, o + t * 0.46 + nd * 0.36, o + est * 0.50 + s * 0.10, o + est * 0.50]

        def gira(k):                                                       # il giro allargato verso la sala e il passaggio
            return [o - nd * k * 0.8 - s * k, o + t * (0.46 + k) - nd * k, o + t * (0.46 + k) + nd * 0.36, o + est * (0.50 + k * 0.3) + s * 0.10, o + est * (0.50 + k * 0.3) - s * k]

        def tronco(mat, sotto, sopra, z0, z1):
            g = [P(float(q[0]), z0, float(q[1])) for q in sotto] + [P(float(q[0]), z1, float(q[1])) for q in sopra]
            n = len(sotto)
            f = [list(range(n)), list(range(n, 2 * n))] + [[a, (a + 1) % n, n + (a + 1) % n, n + a] for a in range(n)]
            c = np.mean(g, axis=0)
            for q in f:
                w = np.array([g[a] for a in q])
                if np.cross(w[1] - w[0], w[2] - w[1]) @ (w.mean(axis=0) - c) < 0:
                    q.reverse()
            kit.add(mat, g, f)
        mat = m.BI if nuovo else m.MO
        corsi = [FONDO - 0.2, -1.02, -0.62, -0.22, 0.18, 0.60] if nuovo else [FONDO - 0.2, -0.72, 0.02, 0.56]
        for z0, z1 in zip(corsi, corsi[1:]):
            k = 0.0 if nuovo else caso.uniform(-0.012, 0.006)
            tronco(mat, gira(k), gira(k + caso.uniform(-0.004, 0.004)), z0 + 0.006, z1 - 0.004)
        if nuovo:
            tronco(mat, gira(0.0), gira(0.10), 0.60, 0.92)
            tronco(mat, gira(0.12), gira(0.12), 0.92, 1.10)
            continue
        tronco(m.PI, gira(0.0), gira(0.085), 0.56, 1.06)
        tronco(m.PC, gira(0.10), gira(0.095), 1.06, 1.14)
        # le foglie d'acanto di stucco, ridotte a costole: sulla faccia verso la sala e su quella del passaggio
        for a, b, c, e in ((gira(0.0)[0], gira(0.0)[1], gira(0.085)[0], gira(0.085)[1]), (gira(0.0)[4], gira(0.0)[0], gira(0.085)[4], gira(0.085)[0])):
            n, fu = 7, -nd if a is not gira(0.0)[4] and np.allclose(b, gira(0.0)[1]) else -s
            for j in range(n):
                if caso.random() < 0.14:
                    continue
                u0, u1, um = (j + 0.14) / n, (j + 0.86) / n, (j + 0.5) / n + caso.uniform(-0.03, 0.03)
                z0, z1 = 0.60, caso.uniform(0.90, 1.03)
                k = (z1 - 0.56) / 0.5
                su = lambda u: (a * (1 - u) + b * u) * (1 - k) + (c * (1 - u) + e * u) * k
                giu = lambda u: a * (1 - u) + b * u
                pp = [giu(u0), giu(u1), su(u1), su(u0), giu(um) + fu * 0.03, su(um) + fu * 0.045]
                zz = [z0, z0, z1, z1, z0 + 0.02, z1 - 0.02]
                g = [P(float(q[0] - fu[0] * 0.01), z, float(q[1] - fu[1] * 0.01)) for q, z in zip(pp, zz)]
                ff = [[0, 4, 5, 3], [4, 1, 2, 5], [3, 5, 2], [0, 1, 4]]
                fv = np.array(P(float(fu[0]), 0, float(fu[1]))) - np.array(P(0, 0, 0))
                ff = [q if np.cross(np.array(g[q[1]]) - g[q[0]], np.array(g[q[2]]) - g[q[0]]) @ fv > 0 or len(q) == 3 else q[::-1] for q in ff]
                kit.add(m.PI, g, ff)


def cordolo():
    """la ghiera di conci di tufo su cui posa la cupola: coperta d'intonaco, nuda verso l'ingresso."""
    n, prof = 44, ((2.99, CORDOLO[0]), (2.90, CORDOLO[0] + 0.02), (2.84, CORDOLO[0] + 0.10), (2.80, CORDOLO[0] + 0.19), (2.80, CORDOLO[1]), (2.99, CORDOLO[1] + 0.03))
    caso = random.Random(SEME + 4)
    for i in range(n):
        g = 360 * (i + 0.5) / n
        nudo = 12 < g < 74 or 150 < g < 185
        k = 0.02 if nudo else 0.0
        a0, a1 = math.radians(360 * i / n + (0.25 if nudo else 0)), math.radians(360 * (i + 1) / n - (0.25 if nudo else 0))
        e = caso.uniform(-0.012, 0.012) if nudo else 0
        v = [P((r + k + e) * math.sin(a), z, (r + k + e) * math.cos(a)) for a in (a0, a1) for r, z in prof]
        h = len(prof)
        f = [[j, j + 1, h + j + 1, h + j] for j in range(h)[:-1]] + [list(range(h)), list(range(h, 2 * h))]
        c = np.mean(v, axis=0)
        for q in f:
            w = np.array([v[b] for b in q])
            if np.cross(w[1] - w[0], w[2] - w[1]) @ (w.mean(axis=0) - c) < 0:
                q.reverse()
        kit.add(m.MO if nudo else m.PC if i % 3 else m.PI, v, f)


# ---- i puntelli ------------------------------------------------------------------------------------------------------------
def tubo(a, b, r=0.026):
    kit.tube(m.FE, a, b, r, seg=6)


def tavola(a, b, largo=0.10, alto=0.05):
    a, b = np.array(a, float), np.array(b, float)
    t = (b - a) / np.linalg.norm(b - a)
    l = np.array([-t[2], 0, t[0]]) * largo / 2
    h = np.array([0, alto, 0])
    blocco(m.LE, [P(*(q + e)) for e in (0 * h, h) for q in (a - l, b - l, b + l, a + l)])


def puntelli():
    z = lambda x, d: float(quota(x, d)) - 0.05
    # mezzogiorno: due ritti ai lati, la traversa in alto, due ritti sopra e le saette; in mezzo si passa
    for x in (-0.62, 0.62):
        tubo((x, z(x, 3.15), 3.15), (x, 1.62, 3.15))
    tubo((-0.96, 1.30, 3.15), (0.98, 1.30, 3.15))
    for x in (-0.20, 0.20):
        tubo((x, 1.20, 3.15), (x, 2.18, 3.15))
        tavola((x - 0.16, 2.17, 3.15), (x + 0.16, 2.17, 3.15))
    tubo((-0.62, 1.30, 3.15), (-0.92, 1.72, 3.15))
    tubo((0.62, 1.30, 3.15), (0.90, 1.75, 3.15))
    # levante: la griglia nella nicchia
    for d, h in ((-0.62, 1.52), (-0.33, 1.78), (0.05, 1.86), (0.44, 1.78)):
        tubo((3.02, z(3.02, d) - 0.1, d), (3.02, h, d))
        tavola((3.02, h, d - 0.09), (3.02, h, d + 0.09), 0.1, 0.03)
    for h in (-0.55, 0.38):
        tubo((3.05, h, -0.98), (3.05, h, 0.90))
    # ponente: i ritti sotto lo sfondamento, due traverse e le tavole contro la volta rotta
    for d, h in ((-1.05, 1.35), (-0.78, 1.92), (-0.25, 2.08), (0.22, 1.98), (0.72, 1.72), (1.02, 1.36)):
        tubo((-2.98, z(-2.98, d), d), (-2.98, h, d))
    tubo((-2.94, 0.96, -1.55), (-2.94, 0.96, 1.22))
    tubo((-2.94, 0.30, -1.45), (-2.94, 0.30, 1.35))
    for a, b, h in ((-1.20, -0.62, 1.93), (-0.45, 0.02, 2.09), (0.02, 0.92, 1.99)):
        tavola((-2.98, h, a), (-2.98, h - 0.04, b), 0.16)
    # il varco nel muro della stanza
    for d, h in ((4.28, 1.22), (4.62, 1.40), (5.02, 1.52), (5.42, 1.40), (5.80, 1.05)):
        tubo((1.36, z(1.36, d), d), (1.36, h, d))
    tubo((1.40, 0.55, 4.1), (1.40, 0.55, 6.0))
    for a, b, h in ((4.15, 4.75, 1.40), (4.85, 5.55, 1.50)):
        tavola((1.36, h, a), (1.36, h - 0.02, b), 0.18)


# ---- sassi, erba, rovi -----------------------------------------------------------------------------------------------------
def sasso(caso, x, d, z, r, mat=None, alto=0.75):
    n, giro, v = caso.choice((5, 6, 7)), caso.uniform(0, 6.28), []
    sx, sd = caso.uniform(0.8, 1.25), caso.uniform(0.7, 1.0)
    for f, h in ((0.85, -0.35), (1.05, 0.1), (0.7, 0.62)):
        for i in range(n):
            a = giro + 2 * math.pi * i / n
            g = r * f * caso.uniform(0.82, 1.12)
            v.append(P(x + g * math.cos(a) * sx, z + r * alto * (h + caso.uniform(-0.08, 0.08)), d + g * math.sin(a) * sd))
    v.append(P(x, z + r * alto * 0.78, d))
    kit.add(mat or m.CI, v, [[j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n] for j in range(2) for i in range(n)] + [[2 * n + i, 3 * n, 2 * n + (i + 1) % n] for i in range(n)])


def masso(caso, x, d, l, p, h, giro=0.0, z=None, mat=None):
    """un blocco squadrato caduto, mezzo interrato."""
    z, a, v = (float(quota(x, d)) if z is None else z), math.radians(giro), []
    g = lambda q: caso.uniform(-q, q)
    for zz, k in ((z - 0.12, 1.0), (z + h, 0.93)):
        for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            u, w = s * l / 2 * k + g(0.03), t * p / 2 * k + g(0.03)
            v.append(P(x + u * math.cos(a) - w * math.sin(a), zz + (g(0.03) if zz > z else 0), d + u * math.sin(a) + w * math.cos(a)))
    blocco(mat or m.RO, v)


MASSI = ((-1.15, -5.2, 0.55, 0.42, 0.30, 12), (1.25, -5.55, 0.62, 0.45, 0.32, -6), (2.3, -4.6, 1.15, 0.6, 0.24, 4), (0.95, -4.55, 0.75, 0.5, 0.22, -14), (5.4, -5.2, 0.5, 0.35, 0.2, 30), (5.6, 1.2, 0.45, 0.32, 0.15, 50))


def ciuffo(x, d, z, r, h, seme, n=20, mat=None):
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.014
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(mat or m.SE, [P(x0 - n1, z - 0.06, d0 - n2), P(x0 + n1, z - 0.06, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.06, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def libero(x, d, r=0.0):
    """il punto è sul terreno, fuori dai muri e dai passaggi?"""
    z = float(quota(x, d))
    if float(corpo(x, z + 0.3, d)) > -0.12 - r or abs(x) < 0.85 and (-4.6 < d < 5.6):
        return False
    return not (1.3 < x < 3.8 and 3.5 < d < 7.9)


def cima_di(x, d):
    z = 4.9
    while z > 1.0 and corpo(x, z, d) < 0:
        z -= 0.05
    return z


ROVI = ((-3.4, 4.6, 0.55, 0.5), (-2.3, 4.4, 0.5, 0.45), (-4.6, 3.4, 0.5, 0.5), (-4.5, 0.9, 0.6, 0.6), (-4.7, -0.6, 0.5, 0.45), (-4.9, -3.3, 0.7, 0.9), (-4.4, -4.5, 0.6, 0.7), (4.7, 2.6, 0.45, 0.4), (4.6, 5.9, 0.5, 0.4), (-5.6, 2.1, 0.8, 0.7), (-3.6, 6.2, 0.6, 0.45),
        (4.9, -2.4, 0.4, 0.35), (-2.9, 0.75, 0.36, 0.42), (-2.85, -1.0, 0.34, 0.36), (3.3, 0.55, 0.28, 0.35), (3.35, -0.6, 0.28, 0.35))         # x, d, raggio, altezza


def verde():
    caso = random.Random(SEME + 40)
    for i, (x, d, r, h) in enumerate(ROVI):
        for j in range(2 if r > 0.4 else 1):
            a, s = caso.uniform(0, 6.28), r * (0.8 if r > 0.4 else 1)
            xx, dd = x + r * 0.45 * j * math.cos(a), d + r * 0.45 * j * math.sin(a)
            tc.cespo(m, xx, dd, s, h * caso.uniform(0.8, 1.1), SEME + 500 + i * 3 + j, foglie=60, z0=float(quota(xx, dd)) - 0.06)
    n = 0
    while n < 170:
        x, d = caso.uniform(-6.4, 6.4), caso.uniform(-6.4, 9.6)
        if libero(x, d) and (abs(x) > 1.4 or d > -3.6):
            ciuffo(x, d, float(quota(x, d)), 0.24, caso.uniform(0.14, 0.42), SEME + 3000 + n, 16, m.VF if caso.random() < 0.55 else None)
        n += 1
    for i in range(46):                                                   # l'erba sulle cime e sulla cupola
        x, d = caso.choice(((-3.0, -2.6), (-2.9, 2.9), (3.0, -2.9), (3.2, 2.4), (2.6, 5.0), (2.4, 6.4), (3.3, -1.5), (-1.9, -2.9)))
        x, d = x + caso.uniform(-0.5, 0.5), d + caso.uniform(-0.5, 0.5)
        z = cima_di(x, d)
        if z > 2.0:
            ciuffo(x, d, z, 0.13, caso.uniform(0.10, 0.24), SEME + 7000 + i, 11)
    for x, z, d in ((-3.60, 1.5, 2.2), (-3.62, 2.2, 2.0), (-2.6, 1.95, 3.72), (-2.1, 2.05, 3.72), (-1.75, 2.0, 3.72), (-3.0, 1.9, 3.72), (-3.6, 2.35, 1.5)):       # ciuffi nelle fessure
        for _ in range(26):
            p = np.array(P(x + caso.gauss(0, 0.09), z + caso.gauss(-0.03, 0.09), d + caso.gauss(0, 0.07)))
            e = np.array([caso.gauss(0, 1), caso.gauss(0, 1), caso.uniform(0.2, 1.4)])
            e /= np.linalg.norm(e)
            u = np.cross(e, (0.3, 0.8, 0.1))
            u /= np.linalg.norm(u)
            w, r = np.cross(e, u), caso.uniform(0.03, 0.055)
            kit.add(m.VI if caso.random() < 0.5 else m.VF, [tuple(p + (u * a + w * b) * r) for a, b in ((-1, 0), (-0.2, -0.75), (1, 0), (-0.2, 0.75))], [[0, 1, 2, 3], [3, 2, 1, 0]])


def sassi():
    caso = random.Random(SEME + 5)
    for q in MASSI:
        masso(caso, *q)
    masso(caso, 2.28, 3.05, 0.62, 0.4, 0.95, 6, z=FONDO - 0.05, mat=m.MO)                 # il blocco che chiude lo sfondamento della nicchia
    masso(caso, 0.55, -2.3, 0.7, 0.42, 0.3, 35)
    giro = [(1.25, -0.75), (1.55, -1.05), (1.95, -0.95), (2.2, -0.55), (2.05, -0.15), (1.7, 0.05), (1.45, -0.2), (1.2, -0.35)]      # il mosaico del pavimento: un lembo, poco più alto della terra
    z = FONDO + 0.07
    kit.add(m.BU, [P(x, z, d) for x, d in giro] + [P(x * 1.01, z - 0.15, d * 1.01) for x, d in giro], [list(range(8))[::-1]] + [[i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i] for i in range(8)])
    for i, h in enumerate((-1.20, -0.94, -0.68, -0.42, -0.15)):                          # i gradini a mezzogiorno
        blocco(m.MO, [P(x + caso.uniform(-0.02, 0.02), z, d) for z in (h - 0.45, h) for x, d in ((-0.95, 2.72 + i * 0.36), (0.93, 2.72 + i * 0.36), (0.93, 3.12 + i * 0.36), (-0.95, 3.12 + i * 0.36))])
    n = 0
    while n < 60:
        x, d = caso.uniform(-6, 6), caso.uniform(-6, 9)
        if n < 26:
            x, d = caso.uniform(-2.6, 2.6), caso.uniform(-2.6, 2.4)
        n += 1
        z = float(quota(x, d))
        if float(corpo(x, z + 0.25, d)) < -0.1 and not (abs(x) < 0.5 and n < 26 and d < 0):
            sasso(caso, x, d, z + 0.01, caso.uniform(0.05, 0.13) * (1.3 if n % 9 == 0 else 1), m.RO if n % 3 else None)


# ---- collisioni ------------------------------------------------------------------------------------------------------------
def urti():
    def colonna_(pianta, z0, z1):
        g = [P(float(x), z, float(d)) for z in (z0, z1) for x, d in pianta]
        n = len(pianta)
        f = [list(range(n)), list(range(n, 2 * n))] + [[a, (a + 1) % n, n + (a + 1) % n, n + a] for a in range(n)]
        c = np.mean(g, axis=0)
        for q in f:
            w = np.array([g[a] for a in q])
            if np.cross(w[1] - w[0], w[2] - w[1]) @ (w.mean(axis=0) - c) < 0:
                q.reverse()
        kit.add(m.PO, g, f)
    rett = lambda x0, x1, d0, d1: [(x0, d0), (x1, d0), (x1, d1), (x0, d1)]
    giu, su = FONDO - 0.4, 2.45
    spigoli = {0: (X1, D0), 1: (X1, D1), 2: (X0, D1), 3: (X0, D0)}
    for i, (xc, dc, r) in enumerate(NICCHIE):
        sx, sd = np.sign(xc), np.sign(dc)
        # il giro della nicchia, dal pilastro sul lato di tramontana o mezzogiorno a quello sul lato di levante o ponente
        centro = math.atan2(sd * (AX - VX), sx * (AD - VD))
        giro = [(xc + r * math.cos(centro + t), dc + r * math.sin(centro + t)) for t in np.radians((-118, -75, -32, 11, 54, 97, 118) if sx * sd > 0 else (118, 75, 32, -11, -54, -97, -118))]
        xe, de = spigoli[i]
        fuori = lambda p: (xe, p[1]) if abs((p[0] - xc) * sx) > abs((p[1] - dc) * sd) else (p[0], de)
        for a, b in zip(giro, giro[1:]):
            m_ = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            fa, fb = fuori(a), fuori(b)
            if i == 1 and 1.92 < m_[0] < 2.75 and m_[1] > 2.7:
                colonna_([a, b, fb, fa], giu, -0.35)
                continue
            pianta = [a, b, fb, fa] if fa[0] == fb[0] or fa[1] == fb[1] else [a, b, fb, (xe, de), fa]
            colonna_(pianta, giu, su)
    for x, d in OTTO[:6]:                                                  # i pilastri e le spalle delle porte
        sx, sd = np.sign(x), np.sign(d)
        if abs(d) > 2:
            colonna_(rett(x, x + sx * 0.35, d, (D0 if d < 0 else D1)), giu, su)
        else:
            colonna_(rett(x, (X1 if x > 0 else X0), d, d + sd * 0.3), giu, su)
    colonna_(rett(-VX - 0.2, VX + 0.2, D0, -2.9), 2.05, su)
    colonna_(rett(-VX - 0.2, VX + 0.2, 2.9, D1), 2.35, su)
    colonna_(rett(2.95, 3.1, -VD, VD), giu, su)                            # la griglia di levante
    colonna_(rett(-3.05, -2.9, -1.9, 1.5), giu, su)                        # quella di ponente
    colonna_(rett(-4.1, X0, -2.7, -2.05), -0.3, 2.0)
    colonna_(rett(-3.9, X0, 3.05, D1), -0.3, 2.0)
    colonna_(rett(-1.57, -0.97, D1, 4.60), giu, 1.8)
    colonna_(rett(X1 - 0.6, X1, D1, 7.9), -0.3, su)
    colonna_([(1.05, D1), (1.6, D1), (1.62, 4.1), (1.07, 4.1)], giu, su)
    colonna_(rett(1.30, 1.46, 4.1, 6.05), -0.3, su)
    colonna_([(1.15, 6.05), (1.72, 6.05), (1.76, 7.5), (2.2, 7.5), (2.2, 8.07), (1.25, 8.07)], -0.3, su)
    colonna_(rett(3.18, 3.9, 7.5, 7.98), -0.3, su)
    colonna_(rett(1.3, X1, D1, 8.0), 2.5, 2.7)
    for x, d, l, p, h, _ in MASSI[:4]:
        colonna_(rett(x - l / 2, x + l / 2, d - p / 2, d + p / 2), -0.2, h)
    # la cupola: un guscio a dieci lati
    n, v = 10, []
    for r, z in ((3.55, 2.45), (2.9, 3.6), (1.7, 4.35)):
        v += [P(r * math.cos(2 * math.pi * i / n), z, r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    v.append(P(0, 4.68, 0))
    kit.add(m.PO, v, [[j * n + (i + 1) % n, j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n] for j in range(2) for i in range(n)] + [[2 * n + (i + 1) % n, 2 * n + i, 3 * n] for i in range(n)])
    # il terreno
    xs = [-7.3, -5.4, -4.2, -3.6, -3.1, -2.5, -1.7, -0.9, 0.0, 0.9, 1.7, 2.5, 3.1, 3.6, 4.2, 5.4, 7.4]
    ds = [-7.3, -5.4, -4.2, -3.5, -3.0, -2.5, -2.0, -1.5, -0.9, 0.0, 0.9, 1.7, 2.3, 2.56, 3.4, 4.1, 4.71, 5.4, 6.6, 8.2, 9.2, 10.7]
    sale = lambda x, d: max(float(quota(x, d)), float(lin(d, ((2.45, -9), (2.55, FONDO), (4.45, -0.05), (4.72, 0.10)))) if abs(x) < 1 and 2.5 < d < 4.72 else -9)        # sui gradini, una rampa
    v = [P(x, sale(x, d) if abs(x) < 7 and -7 < d < 10.4 else -0.06, d) for x in xs for d in ds]
    h = len(ds)
    kit.add(m.LA, v, [[i * h + j + 1, (i + 1) * h + j + 1, (i + 1) * h + j, i * h + j] for i in range(len(xs) - 1) for j in range(h - 1)])


# ---- da lontano ------------------------------------------------------------------------------------------------------------
def da_lontano():
    """al posto delle pietre: la stessa forma a maglie da 30 cm, con la pietra disegnata nella texture."""
    GROSSA[0] = 1
    v, facce = maglia(0.30)
    c = np.array([v[q].mean(axis=0) for q in facce])
    k, su, n = dove(*c.T), c[:, 1] > quota(c[:, 0], c[:, 2]) - 0.3, pende(*c.T)
    fuori, grigio = (k == 0) | (k == 3), -n[:, 2] + 0.25 * n[:, 1] > 0.35
    for mat, tiene in ((m.PO, fuori & ~grigio), (m.SC, fuori & grigio), (m.PC, (k == 1) | (k == 2) | (k == 4))):
        g = [q for i, q in enumerate(facce) if tiene[i] and su[i]]
        usati = sorted({w for q in g for w in q})
        dv = {w: t for t, w in enumerate(usati)}
        scultura._LONTANO.append((mat, [P(*(v[w] + pende(*v[w]) * 0.03)) for w in usati], [[dv[w] for w in q] for q in g]))
    for x, d, r, h in ROVI[:12]:
        giro = [P(x + r * math.cos(i * math.pi / 3), float(quota(x, d)) + h * 0.35, d + r * math.sin(i * math.pi / 3)) for i in range(6)]
        scultura._LONTANO.append((m.VI, giro + [P(x, float(quota(x, d)) + h, d), P(x, float(quota(x, d)) - 0.1, d)], [[(i + 1) % 6, i, 6] for i in range(6)] + [[i, (i + 1) % 6, 7] for i in range(6)]))


def texture():
    r = lambda v, p=0.01, n=256: ("rumore", n, v, p)
    im = scultura.pietre_texture("miserino_", SEME, {
        m.CI: r(0.16, 0.03), m.PR: r(0.26, 0.08), m.SD: r(0.25, 0.05), m.PE: r(0.14, 0.03), m.SC: r(0.2, 0.05), m.CE: r(0.24, 0.05), m.PI: r(0.16, 0.02), m.PC: r(0.24, 0.05), m.CO: r(0.3, 0.06), m.PN: r(0.12, 0.02), m.PO: r(0.12, 0.02),
        m.MO: r(0.14, 0.05), m.BI: r(0.07, 0.01), m.TE: r(0.2, 0.04), m.BU: r(0.1), m.RO: r(0.16, 0.05), m.LA: r(0.26, 0.06), m.GH: r(0.2, 0.06), m.SL: r(0.12, 0.05), m.FE: r(0.3, 0.06, 128), m.LE: r(0.16, 0.05, 128), m.SE: r(0.15, 0.0, 128),
        m.VI: r(0.22, 0.05, 128), m.VF: r(0.18, 0.0, 128)})
    # l'intonaco: la stessa macchia in tutte e tre le tinte, con più o meno alghe, così da una all'altra si passa senza gradino
    n, rng = 256, np.random.default_rng(SEME + 9)
    fx, fy = np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n)

    def nuvola(larga):
        a = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * np.exp(-(fx ** 2 + fy ** 2) / (2 * larga ** 2))).real
        return a / a.std()
    alghe, ocra, rosa, grana = nuvola(3.0) + 0.55 * nuvola(11) + 0.3 * nuvola(28), nuvola(2.5) + 0.5 * nuvola(9), nuvola(3.5) + 0.5 * nuvola(14), nuvola(40)
    for mat, soglia in ((m.PI, 1.7), (m.PC, 0.6), (m.CO, -0.35)):
        t = np.ones((n, n, 3)) * np.array((0.60, 0.47, 0.38))
        for campo, da, lungo, colore, forza in ((ocra, 0.2, 1.4, (0.66, 0.49, 0.33), 0.8), (rosa, 1.1, 0.9, (0.56, 0.33, 0.26), 0.55), (-ocra, 0.9, 1.0, (0.67, 0.60, 0.51), 0.6), (alghe, soglia, 0.9, (0.31, 0.31, 0.24), 0.68)):
            k = np.clip((campo - da) / lungo, 0, 1)[..., None] * forza
            t = t * (1 - k) + np.array(colore) * k
        t *= 1 + 0.035 * grana[..., None]
        im[mat].pixels[:] = np.concatenate([np.clip(t, 0, 1), np.ones((n, n, 1))], axis=2).astype(np.float32).ravel()
        im[mat].save()
    # il pietrame disegnato, che si ripete senza giunte: dentro dove manca l'intonaco, e fuori da lontano
    yy, xx = np.mgrid[0:n, 0:n] / n
    for mat, righe, largo, buio, var in ((m.PN, 24, 2.2, 0.80, 0.09), (m.PO, 18, 2.0, 0.66, 0.12), (m.PE, 28, 2.1, 0.76, 0.09), (m.SC, 28, 2.1, 0.72, 0.10)):
        alti = np.cumsum(rng.uniform(0.6, 1.4, righe))
        alti = np.concatenate([[0], alti / alti[-1]])
        mossa = (yy + 0.10 / righe * nuvola(9)) % 1.0                       # i corsi ondeggiano un poco
        riga = np.clip(np.searchsorted(alti, mossa, side="right") - 1, 0, righe - 1)
        bordo = np.minimum(mossa - alti[riga], alti[riga + 1] - mossa)
        tono = np.ones((n, n))
        for k in range(righe):
            qui, per = riga == k, max(3, int(righe / largo / ((alti[k + 1] - alti[k]) * righe)))
            tagli = np.sort((np.arange(per) + rng.uniform(-0.3, 0.3, per)) / per + rng.uniform())
            u = (xx[qui] + 0.03 * (mossa[qui] - alti[k]) * righe * rng.uniform(-1, 1)) % 1.0
            d = np.abs((u[:, None] - tagli + 0.5) % 1.0 - 0.5)
            chi = ((u[:, None] - tagli) % 1.0).argmin(axis=1)
            tono[qui] = (1 + rng.uniform(-var, var, per))[chi]
            bordo[qui] = np.minimum(bordo[qui], d.min(axis=1))
        k = np.clip((bordo + 0.0012 * nuvola(50) - 0.0015) / 0.006, 0, 1)[..., None]
        px = np.array(im[mat].pixels[:], np.float32).reshape(n, n, 4)
        px[..., :3] = np.clip(px[..., :3] * (buio + (1 - buio) * k) * tono[..., None], 0, 1)
        im[mat].pixels[:] = px.ravel()
        im[mat].save()
    # un avanzo del mosaico a due colori
    a, b = (xx * 32).astype(int), (yy * 32).astype(int)
    bianco = ((a + b) % 8 == 0) | ((a - b) % 8 == 0)
    fuga = ((xx * 256).astype(int) % 8 < 1) | ((yy * 256).astype(int) % 8 < 1)
    t = np.where(bianco[..., None], (0.62, 0.58, 0.50), (0.33, 0.31, 0.29)) * (1 + rng.uniform(-0.15, 0.15, (32, 32))[b, a])[..., None]
    t = np.where(fuga[..., None], (0.45, 0.41, 0.35), t)
    im[m.BU].pixels[:] = np.concatenate([t, np.ones((n, n, 1))], axis=2).astype(np.float32).ravel()
    im[m.BU].save()
    return im


def resta(c):
    """le facce da tenere comunque: il terreno (da lontano i cespugli e i gradini che lo coprono non ci sono) e quello che si vede da dentro."""
    x, z, d = c[0], c[2], -c[1]
    if abs(z - float(quota(x, d))) < 0.15:
        return True
    return abs(x) < 3.7 and -3.7 < d < (4.8 if abs(x) < 1.1 else 3.75) and FONDO - 0.1 < z < 4.6 and float(corpo(x, z, d)) < 0.05


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    sol = scultura.collisioni_inizio()
    sol(False)
    conci()
    v, vive = pelle()
    pietre(v, vive)
    terra()
    pilastri()
    cordolo()
    puntelli()
    sassi()
    verde()
    tc.solo_urto(urti)
    kit.add(m.PO, [P(0.1 * i + 3.4, 0.9, 0.1 * j - 3.3) for i, j in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])      # la texture da lontano vuole il materiale nel modello: sta dentro un muro
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.PO, m.LA, m.GH, m.SL))
    ob["lod1_via"] = ",".join(PELLE + (m.CE, m.CI, m.PR, m.SD, m.MO, m.VI, m.VF, m.SE, m.FE, m.LE, m.BI))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-6.0, gira=False, tieni=resta))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    conto = {}
    for q in ob.data.polygons:
        s = ob.data.materials[q.material_index].name
        conto[s] = conto.get(s, 0) + len(q.vertices) - 2
    print("triangoli per materiale:", sorted(conto.items(), key=lambda q: -q[1])[:9])
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
