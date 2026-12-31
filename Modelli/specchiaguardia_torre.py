"""
Torre Specchia di Guardia (Santa Cesarea Terme, Cinquecento) com'è oggi: il basamento a scarpa di pietrame, senza più il piano di sopra,
col pino cresciuto in cima e i muretti a secco del vecchio recinto che le girano attorno, sul ciglio dell'altopiano.

Fronte = libeccio, il lato verso terra dove le arriva addosso il muretto: x corre a destra di chi lo guarda (scirocco), d verso chi guarda. L'origine è l'asse.
Gli angoli g sono in gradi attorno all'asse, 0 = fronte, positivi verso ponente (a sinistra di chi guarda); il mare è a -135.

    blender -b Modelli/specchiaguardia_torre.blend --python Modelli/specchiaguardia_torre.py [-- bozza]
    blender -b Modelli/specchiaguardia_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/specchiaguardia_torre/LEGGIMI.md.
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
from fiumicelli_torre import lin, onda  # noqa: E402

ID, SEME = "specchiaguardia_torre", 1655
PIETRA = (0.77, 0.72, 0.62)
m = tc.materiali("tspg_", {
    **{n: PIETRA for n in ("PO", "PN", "PC", "CI", "PE", "PI")},
    "BI": (0.43, 0.34, 0.26),           # il fondo delle fughe, scavate
    "MO": (0.67, 0.53, 0.43),           # la malta rosata di terra rossa
    "CE": (0.60, 0.52, 0.42),           # terra e pietrisco in cima
    "RO": (0.74, 0.72, 0.68), "LE": (0.36, 0.30, 0.25),
    "SE": (0.40, 0.31, 0.22), "TE": (0.60, 0.54, 0.33), "RF": (0.42, 0.32, 0.19),
    "VI": (0.12, 0.22, 0.09), "VF": (0.25, 0.37, 0.14),
})
P = kit.P
RAGGI = ((-1.5, 4.40), (0.0, 4.22), (0.6, 4.16), (1.9, 4.04), (3.1, 3.90), (4.3, 3.70), (5.2, 3.53), (6.2, 3.36), (7.0, 3.25))
# l'orlo: g -> quota. Da -90 a 70 letto sulla foto da terra, attorno a -150 su quella dal mare, il resto stimato
ORLO = ((-180, 5.2), (-165, 5.3), (-157, 5.45), (-154, 6.05), (-140, 6.15), (-115, 6.2), (-84, 6.2), (-65, 6.15), (-48, 6.15), (-41, 6.25), (-12, 6.27), (-3, 6.1), (5, 5.9), (13, 5.72), (14, 5.6), (27, 5.48),
        (29, 5.3), (50, 5.36), (58, 5.3), (60, 5.08), (68, 4.92), (100, 4.95), (130, 5.2), (155, 5.25), (180, 5.2))


def raggio(z):
    return lin(z, RAGGI)


def orlo(g):
    g = (g + 180) % 360 - 180
    return lin(g, ORLO) + 0.06 * onda(g / 4.0, 0.5, 77)


def scavo(g, z):
    """la piccola rottura in basso, verso il mare: quanto il muro rientra."""
    u = ((g + 135 + 180) % 360 - 180) * math.radians(1) * 4.1
    return 0.5 * max(0.0, 1 - (u / 0.85) ** 2 - (max(z, 0.0) / 0.95) ** 2) ** 0.5 if abs(u) < 0.85 and z < 0.95 else 0.0


def punto(g, z, o=0.0):
    r, a = raggio(z) + o - scavo(g, z), math.radians(g)
    return P(-r * math.sin(a), z, r * math.cos(a))


def malta(g, z):
    """0-1: quanto la malta rosata arriva a filo delle pietre. Piena sul lato di mezzogiorno, sotto le pietre grosse dell'orlo; poca verso il mare."""
    g = (g + 180) % 360 - 180
    a = lin(z, ((0.0, -2), (0.7, 3), (1.4, -3), (3.0, 0), (4.0, -9), (4.6, -13), (5.0, -24))) + 5 * onda(z * 1.7, 0, 5) + 3 * onda(z * 4.3, 0, 6)
    f = max(0.0, min(1.0, (a - g) / 5)) * lin(g, ((-200, 0.34), (-100, 0.4), (-72, 0.62), (-50, 0.85), (-38, 1.0))) if g < a else 0.0
    return f * lin(z, ((4.3, 1.0), (5.1, 0.25))) * (0.88 + 0.3 * onda(g / 6, z / 0.5, 12))


# ---- le pietre: celle attorno a punti sparsi, ognuna un poligono in rilievo -----------------------------------------------------
def celle(caso):
    """[(g0, z0, [(u, z)...])]: u = metri lungo il muro da g0. Punti in corsi irregolari, poi ogni cella tagliata a metà strada dalle vicine."""
    punti, z, corsi = [], -0.75, []
    while z < 6.6:
        h = caso.uniform(0.11, 0.24)
        giro, u, riga = 2 * math.pi * raggio(z), 0.0, []
        sfasa = caso.uniform(0, 360)
        while u < giro - 0.12:
            largo = caso.uniform(0.13, 0.24) if caso.random() < 0.45 else caso.uniform(0.26, 0.5)
            g, zz = sfasa + 360 * (u + largo / 2) / giro, z + h / 2 + caso.gauss(0, 0.03)
            if largo > 0.3 and h > 0.21 and caso.random() < 0.28:         # due pietre basse una sull'altra
                riga += [((g + 180) % 360 - 180, zz + 0.06), ((g + 2 + 180) % 360 - 180, zz - 0.06)]
            else:
                riga.append(((g + 180) % 360 - 180, zz))
            u += largo
        corsi.append(riga)
        punti += riga
        z += h
    vaschette = {}
    for g, z in punti:
        vaschette.setdefault((int((g + 180) // 12), int(z // 0.6)), []).append((g, z))
    for g0, z0 in punti:
        k = math.radians(1) * raggio(z0)
        poli = [(-0.5, -0.4), (0.5, -0.4), (0.5, 0.4), (-0.5, 0.4)]
        a, b = int((g0 + 180) // 12), int(z0 // 0.6)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for g, z in vaschette.get(((a + i) % 30, b + j), ()):
                    u, w = ((g - g0 + 180) % 360 - 180) * k, z - z0
                    if (u or w) and abs(u) < 1 and abs(w) < 0.8:
                        w2 = w * 1.7                       # le vicine di sopra e di sotto contano di più: pietre coricate
                        c = (u * u + w * w2) / 2
                        q, nuovo = [u * x + w2 * y - c for x, y in poli], []
                        for n in range(len(poli)):
                            (xa, ya), (xb, yb), qa, qb = poli[n], poli[(n + 1) % len(poli)], q[n], q[(n + 1) % len(poli)]
                            if qa <= 0:
                                nuovo.append((xa, ya))
                            if qa * qb < 0:
                                t = qa / (qa - qb)
                                nuovo.append((xa + (xb - xa) * t, ya + (yb - ya) * t))
                        poli = nuovo
                        if len(poli) < 3:
                            break
        if len(poli) >= 3:
            yield g0, z0, k, poli


def semplice(poli, minimo):
    """toglie i lati troppo corti."""
    fuori = []
    for p in poli:
        if not fuori or math.dist(p, fuori[-1]) > minimo:
            fuori.append(p)
    if len(fuori) > 3 and math.dist(fuori[0], fuori[-1]) < minimo:
        fuori.pop()
    return fuori


def pietre():
    caso = random.Random(SEME)
    for g0, z0, k, poli in celle(caso):
        if z0 > orlo(g0) - 0.02 or z0 < -0.35:
            continue
        poli = semplice(poli, 0.05)
        if len(poli) < 3:
            continue
        cx, cz, q = sum(p[0] for p in poli) / len(poli), sum(p[1] for p in poli) / len(poli), malta(g0, z0)
        if q > 0.6 and caso.random() < 0.34 * min(q, 1):
            continue                                         # affogata nella malta
        if q > 0.6:
            stretta, alto, tondo = caso.uniform(0.42, 1.0), caso.uniform(0.012, 0.055), 0.025
        else:
            stretta, alto, tondo = 1.0, caso.uniform(0.0, 0.09) + 0.02 * (q < 0.2), 0.03
        if z0 > orlo(g0) - 0.3:
            alto += caso.uniform(-0.05, 0.03)
        n, v = len(poli), []
        inclina, storta = caso.uniform(-0.2, 0.2), caso.uniform(-0.22, 0.22)
        for bordo, o in ((0.004, -0.06), (0.004 + tondo, alto)):
            for x, y in poli:
                l = math.hypot(x - cx, y - cz) or 1
                f = max(0.3, 1 - bordo * 1.25 / l) * stretta
                xx, yy = cx + (x - cx) * f, cz + (y - cz) * f
                v.append(punto(g0 + xx / k, min(z0 + yy, orlo(g0 + xx / k) + 0.05), o + ((xx - cx) * inclina + (yy - cz) * storta if o > -0.05 else 0)))
        # u cresce con g, cioè verso sinistra di chi guarda: il giro va rovesciato
        a, b = caso.uniform(-0.03, 0.03), caso.uniform(-0.02, 0.02)
        v.append(punto(g0 + (cx + a) / k, min(z0 + cz + b, orlo(g0) + 0.04), alto + caso.uniform(0.01, 0.05)))      # la gobba
        kit.add(m.CI, v, [[n + (i + 1) % n, n + i, 2 * n] for i in range(n)] + [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)])


def scaglie():
    """i sassolini affogati nella malta: piramidi basse, fitte."""
    caso = random.Random(SEME + 5)
    for _ in range(1500):
        g, z = caso.uniform(-125, 8), caso.uniform(-0.1, 5.1)
        if malta(g, z) < 0.6:
            continue
        k, r, a = math.radians(1) * raggio(z), caso.uniform(0.025, 0.075), caso.uniform(0, 6.28)
        q = [(r * caso.uniform(0.7, 1.3) * math.cos(a + 1.5708 * i), r * caso.uniform(0.5, 0.9) * math.sin(a + 1.5708 * i)) for i in range(4)]
        v = [punto(g + x / k, z + y, 0.0) for x, y in q] + [punto(g, z, caso.uniform(0.045, 0.075))]
        kit.add(m.CI, v, [[(i + 1) % 4, i, 4] for i in range(4)] + [[0, 1, 2, 3]])


def fondo():
    """la malta dietro le pietre: un guscio chiuso di spicchi, spesso 60 cm."""
    nu, passo = 84, 0.36
    zs = [-1.4, -0.3] + [passo * i for i in range(19)]
    gg = [360 * i / nu for i in range(nu)]
    quota = lambda i, j: min(zs[j], orlo(gg[i % nu]) - 0.04)

    def fuori(i, j):
        g, z = gg[i % nu], quota(i, j)
        q = malta(g, z)
        return punto(g, z, lin(q, ((0.0, -0.035), (0.35, -0.012), (0.6, 0.012), (1.0, 0.028))) + 0.02 * q * onda(g / 3, z * 3, 21))
    for i in range(nu):
        for j in range(len(zs) - 1):
            if max(quota(i, j + 1) - quota(i, j), quota(i + 1, j + 1) - quota(i + 1, j)) < 0.01:
                continue
            mat = m.MO if malta(gg[i] + 180 / nu, (zs[j] + zs[j + 1]) / 2) > 0.12 else m.BI
            a, b, c, d = fuori(i, j), fuori(i + 1, j), fuori(i + 1, j + 1), fuori(i, j + 1)
            dentro = [punto(gg[(i + s) % nu], min(quota(i + s, j + t), orlo(gg[(i + s) % nu]) - 0.45), -0.75) for s, t in ((0, 0), (1, 0), (1, 1), (0, 1))]
            kit.add(mat, [a, b, c, d] + dentro, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def quota_cima(g, t):
    """il riempimento in cima: terra e pietrisco, più alto verso il mare. t = 0 al centro, 1 all'orlo."""
    largo = 60 * (1 - t) + 8
    media = sum(orlo(g + largo * k / 4) for k in range(-4, 5)) / 9
    return 5.55 + (media - 0.06 - 5.55) * t


def cima():
    nu, giri = 48, (0.35, 0.65, 0.88, 1.0)
    v, f = [P(0, 5.55, 0)], []
    for t in giri:
        for i in range(nu):
            g = 360 * i / nu
            z = orlo(g) - 0.02 if t == 1 else quota_cima(g, t)
            a, r = math.radians(g), (raggio(orlo(g)) - 0.06) * t
            v.append(P(-r * math.sin(a), z + (0.05 * onda(r * math.cos(a), r * math.sin(a), 8) if t < 1 else 0), r * math.cos(a)))
    su = len(v)
    v += [P(q[0], q[2] - 0.45, -q[1]) for q in v]
    for a, b in ((0, 1), (su, -1)):
        q = [[a, a + 1 + (i + 1) % nu, a + 1 + i] for i in range(nu)]
        q += [[a + 1 + k * nu + i, a + 1 + k * nu + (i + 1) % nu, a + 1 + (k + 1) * nu + (i + 1) % nu, a + 1 + (k + 1) * nu + i] for k in range(3) for i in range(nu)]
        f += q if b > 0 else [w[::-1] for w in q]
    o = 1 + 3 * nu
    f += [[o + i, su + o + i, su + o + (i + 1) % nu, o + (i + 1) % nu] for i in range(nu)]
    kit.add(m.CE, v, f)
    caso = random.Random(SEME + 20)
    for i in range(46):                                      # le pietre smosse sull'orlo e in mezzo alla terra
        g = caso.uniform(-180, 180)
        t = caso.uniform(0.9, 0.97) if i < 32 else caso.uniform(0.2, 0.85)
        r = (raggio(6) - 0.05) * t
        sasso(caso, -r * math.sin(math.radians(g)), r * math.cos(math.radians(g)), (orlo(g) if t > 0.89 else quota_cima(g, t)) - 0.03, caso.uniform(0.09, 0.2))


def sasso(caso, x, d, z, r, alto=0.8, giro=None):
    """una pietra sciolta: otto spigoli storti, con la cima più stretta."""
    a = caso.uniform(0, 3.14) if giro is None else giro + caso.gauss(0, 0.3)
    lungo, v = r * caso.uniform(0.95, 1.3), []
    for h, k in ((-0.5, 0.9), (0.15, 1.05), (0.62, 0.62)):
        for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            u, w = i * lungo * k * caso.uniform(0.78, 1.08), j * r * k * caso.uniform(0.78, 1.08)
            v.append(P(x + u * math.cos(a) - w * math.sin(a), z + r * alto * (h + caso.uniform(-0.1, 0.1)), d + u * math.sin(a) + w * math.cos(a)))
    # x, d e quota: visto dall'alto il giro x->d è orario in Blender, quindi rovesciato
    kit.add(m.CI, v, [[0, 1, 2, 3], [11, 10, 9, 8]] + [[4 * s + (i + 1) % 4, 4 * s + i, 4 * s + 4 + i, 4 * s + 4 + (i + 1) % 4] for s in (0, 1) for i in range(4)])


# ---- i muretti a secco del recinto, presi dalle ortofoto (metri: est, nord dall'asse; alto) ---------------------------------------
MURI = {
    "libeccio": (((-3.05, -2.95, 1.2), (-3.9, -3.65, 1.05), (-4.7, -4.4, 0.55), (-5.0, -4.7, 0.3)), ((-7.2, -6.6, 0.5), (-9.4, -8.7, 0.65), (-12.0, -11.3, 0.7), (-14.6, -12.4, 0.8), (-17.2, -13.7, 0.8), (-20.2, -11.1, 0.8))),
    "ponente": (((-20.2, -11.1, 0.8), (-21.6, -8.1, 0.85), (-20.6, -6.2, 0.85), (-19.1, -2.5, 0.85), (-18.8, 1.3, 0.85), (-14.3, 8.0, 0.8), (-11.6, 11.4, 0.8), (-8.7, 15.5, 0.8), (-6.8, 21.5, 0.7)),),
    "levante": (((17.2, 15.2, 0.7), (14.2, 12.2, 0.75), (11.3, 7.3, 0.75), (10.1, 2.0, 0.75), (8.3, -1.0, 0.7), (6.8, -5.5, 0.7), (6.4, -8.5, 0.75), (4.5, -10.8, 0.75), (4.5, -13.4, 0.7), (6.0, -15.3, 0.6), (4.5, -19.0, 0.6)),),
    "riparo": (((-5.3, 9.6, 0.55), (-7.1, 8.1, 0.7), (-7.9, 5.8, 0.7), (-6.8, 3.6, 0.7), (-5.2, 4.0, 0.45)),),
}


def qui(e, n):
    """da est e nord a x e d del modello (fronte a libeccio)."""
    return (e - n) * 0.70711, -(e + n) * 0.70711


def tratti():
    for nome, pezzi in MURI.items():
        for pezzo in pezzi:
            for (ea, na, ha), (eb, nb, hb) in zip(pezzo, pezzo[1:]):
                yield nome, qui(ea, na), ha, qui(eb, nb), hb


def muretti():
    caso = random.Random(SEME + 60)
    for nome, (xa, da), ha, (xb, db), hb in tratti():
        L = math.hypot(xb - xa, db - da)
        ux, ud, giro = (xb - xa) / L, (db - da) / L, math.atan2(db - da, xb - xa)
        passo = 0.36 if nome != "libeccio" else 0.32
        # l'anima scura fra le pietre
        n = max(1, round(L / 1.5))
        for i in range(n):
            q = []
            for t in (i / n, (i + 1) / n):
                x, d, h = xa + (xb - xa) * t, da + (db - da) * t, ha + (hb - ha) * t
                for s, zz in ((-0.2, -0.3), (0.2, -0.3), (0.13, h * 0.55), (-0.13, h * 0.55)):
                    q.append(P(x - ud * s, TER(x, d) + zz, d + ux * s))
            kit.add(m.BI, q, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        fila, z = 0, 0.0
        while fila < max(1, round(1.05 * max(ha, hb) / 0.24)):
            s = passo * caso.uniform(-0.5, 0.1)
            while s < L:
                w = passo * caso.uniform(0.65, 1.35)
                t = min(max((s + w / 2) / L, 0), 1)
                x, d, h = xa + (xb - xa) * t, da + (db - da) * t, (ha + (hb - ha) * t) * (0.92 + 0.12 * onda(s * 2, L, 4))
                file = max(1, round(h / 0.24))
                if fila < file:
                    cima_ = fila == file - 1
                    for lato in ((0,) if cima_ else (-1, 1)):
                        o = lato * (0.24 - 0.09 * z / max(h, 0.3)) + caso.uniform(-0.03, 0.03) + (caso.uniform(-0.08, 0.08) if cima_ else 0)
                        px, pd = x - ud * o, d + ux * o
                        sasso(caso, px, pd, TER(px, pd) + z + 0.08 + caso.uniform(-0.03, 0.03), w * (0.68 if cima_ else 0.5), 1.0 if cima_ else 1.2, giro)
                s += w
            z += 0.24
            fila += 1
        for _ in range(int(L * 0.7)):                        # le cadute al piede
            t, o = caso.random(), caso.choice((-1, 1)) * caso.uniform(0.45, 1.0)
            x, d = xa + (xb - xa) * t - ud * o, da + (db - da) * t + ux * o
            sasso(caso, x, d, TER(x, d) + 0.02, caso.uniform(0.09, 0.19))


# ---- piante, rocce ------------------------------------------------------------------------------------------------------------
# (g, quota, raggio) letti sulle due foto
CAPPERI = ((-16, 3.72, 0.25), (-3, 2.78, 0.2), (-11, 2.88, 0.17), (-11, 2.14, 0.14), (-20, 1.89, 0.1), (-10, 4.61, 0.18), (-3, 5.58, 0.3), (-47, 4.86, 0.15), (-43, 4.42, 0.16), (-44, 3.81, 0.13), (-48, 2.75, 0.13), (-59, 3.92, 0.2), (-56, 2.38, 0.17), (-63, 3.03, 0.15), (-39, 1.17, 0.15), (-36, 0.98, 0.16), (-48, 0.88, 0.2), (-17, 0.4, 0.18), (-53, 5.99, 0.28), (-61, 5.82, 0.2), (-138, 4.44, 0.26), (-132, 5.0, 0.2), (-143, 5.0, 0.2), (-171, 4.34, 0.24), (-171, 5.0, 0.28), (-166, 4.72, 0.17), (-174, 3.68, 0.25), (-115, 2.91, 0.28), (-105, 3.82, 0.17), (-167, 2.53, 0.24), (177, 3.15, 0.18), (176, 4.49, 0.17), (170, 3.44, 0.13), (-143, 4.77, 0.17), (-155, 4.77, 0.15), (-129, 4.49, 0.13), (-92, 3.77, 0.18))
SECCHI = ((-18, 5.08, 0.32), (-35, 4.66, 0.4), (-30, 3.54, 0.28), (-5, 3.64, 0.36), (-27, 3.87, 0.22), (-8, 2.63, 0.25), (-32, 2.18, 0.26), (44, 3.9, 0.36), (62, 3.15, 0.3), (19, 4.95, 0.2), (-82, 5.48, 0.2))
# il pino basso piegato dal vento: (azimut, raggio, quota, mezza larghezza, altezza, secco)
PINO = ((95, 1.5, 5.6, 1.15, 1.35, 0), (62, 2.2, 5.4, 1.05, 1.35, 0), (35, 2.7, 5.15, 0.95, 1.05, 0), (12, 3.0, 5.0, 0.75, 0.8, 0), (50, 3.35, 4.95, 0.75, 0.85, 0), (80, 2.9, 5.35, 0.8, 1.1, 1), (120, 2.2, 5.8, 0.85, 1.05, 1), (142, 2.5, 5.95, 0.6, 0.75, 1), (28, 1.5, 5.45, 0.9, 1.1, 0))


def verde():
    caso = random.Random(SEME + 40)
    for i, (g, z, r) in enumerate(CAPPERI):
        for k in range(2 if r > 0.2 else 1):
            q = r * caso.uniform(0.6, 0.85)
            x, y, zz = punto(g + caso.uniform(-1, 1) * r * 9, z - q * 0.8 - 0.3 * k * r, q * 0.25)
            tc.cespo(m, x, -y, q, q * 1.5, SEME + 500 + i * 5 + k, foglie=int(26 * r / 0.25), z0=zz)
    for i, (g, z, r) in enumerate(SECCHI):
        x, y, zz = punto(g, z - r, 0.0)
        rovo(x, -y, zz + r * 0.7, r, SEME + 300 + i, math.radians(g))
    for i, (az, r, z, q, h, secco) in enumerate(PINO):
        x, d = qui(r * math.sin(math.radians(az)), r * math.cos(math.radians(az)))
        tc.cespo(m, x, d, q, h, SEME + 700 + i, foglie=210, z0=z, scuro=m.SE if secco else m.VI, chiaro=m.RF if secco else m.VF)
        for k in range(26 if not secco else 60):             # i ciuffi d'aghi secchi mischiati al verde
            a, u = caso.uniform(0, 6.28), caso.uniform(0.2, 1)
            w = math.sqrt(max(0.0, 1 - u * u)) * q * 1.05
            aghi(caso, x + w * math.cos(a), d + w * math.sin(a), z + h * u, m.RF)
    for g in (-96, -90, -101, -84):                          # i rami morti che sporgono verso il mare
        ramo(caso, g, 5.95, 1.1)
    for i in range(12):
        g, r = caso.uniform(-60, 120), caso.uniform(1.2, 3.0)
        ciuffo(-r * math.sin(math.radians(g)), r * math.cos(math.radians(g)), quota_cima(g, r / 3.3), 0.2, 0.32, SEME + 600 + i, 16)
    for i in range(34):                                      # erba e lentisco al piede
        g = caso.uniform(0, 360)
        r = 4.45 + abs(caso.gauss(0, 0.3))
        x, d, q = -r * math.sin(math.radians(g)), r * math.cos(math.radians(g)), caso.uniform(0.18, 0.42)
        if abs(((g + 180) % 360) - 180) < 9:
            continue
        if i % 3:
            tc.cespo(m, x, d, q, q * 0.8, SEME + 800 + i, foglie=28, z0=TER(x, d) - 0.04)
        else:
            ciuffo(x, d, TER(x, d), 0.25, 0.4, SEME + 900 + i, 20)
    for i in range(20):                                      # macchia bassa sul lato del mare e lungo i muretti
        e, n = caso.uniform(4.5, 13), caso.uniform(-11, 11)
        if math.hypot(e, n) > 5.2:
            x, d = qui(e, n)
            q = caso.uniform(0.25, 0.6)
            tc.cespo(m, x, d, q, q * 0.75, SEME + 1000 + i, foglie=40, z0=TER(x, d) - 0.05)


def aghi(caso, x, d, z, mat):
    a, l = caso.uniform(0, 6.28), caso.uniform(0.12, 0.24)
    c, s = math.cos(a), math.sin(a)
    kit.add(mat, [P(x - s * 0.05, z, d + c * 0.05), P(x + s * 0.05, z, d - c * 0.05), P(x + c * l, z + l * caso.uniform(0.2, 1), d + s * l), P(x, z - 0.05, d)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def rovo(x, d, z, r, seme, a):
    """un cespuglio secco che pende dal muro: rametti sottili."""
    caso = random.Random(seme)
    for _ in range(int(95 * r / 0.3)):
        u, w, f = caso.gauss(0, 0.45) * r, caso.uniform(-1.0, 0.55) * r, caso.uniform(0.1, 0.55) * r
        x1, d1 = x - math.sin(a) * f - math.cos(a) * u, d + math.cos(a) * f - math.sin(a) * u
        k = 0.006
        kit.add(m.SE, [P(x - math.cos(a) * (u * 0.5 - k), z + w * 0.3, d - math.sin(a) * (u * 0.5 - k)), P(x - math.cos(a) * (u * 0.5 + k), z + w * 0.3, d - math.sin(a) * (u * 0.5 + k)), P(x1, z + w, d1), P(x - math.cos(a) * u * 0.5, z + w * 0.3 + 0.012, d - math.sin(a) * u * 0.5)],
                [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def ramo(caso, g, z, lungo):
    """un ramo morto che si divide."""
    def pezzo(p, q, s):
        n = 4
        v = [P(c[0] + w * math.cos(1.5708 * i), c[1] + w * math.sin(1.5708 * i), c[2]) for c, w in ((p, s), (q, s * 0.45)) for i in range(n)]
        kit.add(m.LE, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    a = math.radians(g)
    p = (-2.6 * math.sin(a), z, 2.6 * math.cos(a))
    for k in range(3):
        l = lungo * (0.55 - 0.1 * k)
        q = (p[0] - l * math.sin(a), p[1] + caso.uniform(-0.12, 0.3) * l, p[2] + l * math.cos(a) + caso.uniform(-0.25, 0.25) * l)
        pezzo(p, q, 0.028 * (1 - 0.25 * k))
        for _ in range(3):
            t, l2 = caso.uniform(0.3, 1), l * caso.uniform(0.5, 0.9)
            b = tuple(p[i] + (q[i] - p[i]) * t for i in range(3))
            pezzo(b, (b[0] - l2 * math.sin(a) + caso.uniform(-0.3, 0.3), b[1] + caso.uniform(-0.3, 0.5) * l2, b[2] + l2 * math.cos(a) + caso.uniform(-0.3, 0.3)), 0.012)
        p = q


def ciuffo(x, d, z, r, h, seme, n=30):
    """erba secca: fili sottili che si aprono."""
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.02
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


TER = None


def rocce():
    caso = random.Random(SEME + 90)
    for i in range(62):                                      # il calcare che affiora, più fitto verso il mare
        e, n = (caso.uniform(4, 15), caso.uniform(-14, 14)) if i < 34 else (caso.uniform(-17, 3), caso.uniform(-14, 13))
        if math.hypot(e, n) < 5.4 or math.hypot(e + 5, n + 6) < 1.5:
            continue
        x, d = qui(e, n)
        tc.masso(m.RO, x, d, TER(x, d) - 0.04, caso.uniform(0.2, 0.75), SEME + 950 + i, caso.uniform(0.25, 0.6), 8)
    for i in range(70):                                      # il crollo sparso a ventaglio dalla parte del mare
        a, r = math.radians(caso.gauss(100, 26)), 4.3 + abs(caso.gauss(0, 1.7))
        x, d = qui(r * math.sin(a), r * math.cos(a))
        sasso(caso, x, d, TER(x, d) + caso.uniform(0.0, 0.12) + 0.25 * max(0, 5 - r), caso.uniform(0.1, 0.24))


def urto():
    n = 12
    for z0, z1 in ((-1.0, 2.0), (2.0, 4.9)):
        v = [P(r * math.cos(6.2832 * i / n), z, r * math.sin(6.2832 * i / n)) for z, r in ((z0, raggio(z0)), (z1, raggio(z1))) for i in range(n)]
        kit.add(m.PO, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    for g0, g1, z in ((-155, -15, 6.1), (-15, 60, 5.4)):     # la parte alta dell'orlo
        a0, a1 = math.radians(g0), math.radians(g1)
        k = 5
        giro = [a0 + (a1 - a0) * i / k for i in range(k + 1)]
        v = [P(-3.4 * math.sin(a), h, 3.4 * math.cos(a)) for h in (4.9, z) for a in giro]
        n = k + 1
        kit.add(m.PO, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])
    for _, (xa, da), ha, (xb, db), hb in tratti():
        if min(ha, hb) > 0.4:
            scatola(m.PO, xa, da, xb, db, 0.24, -0.3, ha, hb)


def scatola(mat, xa, da, xb, db, largo, sotto, ha, hb):
    L = math.hypot(xb - xa, db - da)
    ux, ud, v = (xb - xa) / L, (db - da) / L, []
    for x, d, h in ((xa, da, ha), (xb, db, hb)):
        z = TER(x, d)
        v += [P(x - ud * s, z + q, d + ux * s) for s, q in ((-largo, sotto), (largo, sotto), (largo * 0.7, h), (-largo * 0.7, h))]
    f = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    if mat == m.PN:
        scultura._LONTANO.append((mat, v, f))
    else:
        kit.add(mat, v, f)


def torre():
    global TER
    TER = tc.terreno(ID)
    sol = scultura.collisioni_inizio()
    sol(False)
    fondo()
    pietre()
    scaglie()
    cima()
    muretti()
    rocce()
    verde()
    kit.add(m.PN, [P(0.1 * i, 4.0, 0.1 * j) for i, j in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])      # la texture da lontano vuole il materiale nel modello: sta dentro la torre
    tc.solo_urto(urto)


def da_lontano():
    """al posto delle pietre: lo stesso profilo, a 36 lati, con la pietra disegnata nella texture; i muretti sono scatole."""
    n = 36
    zs = (-1.0, 2.0, 4.5)
    for i in range(n):
        g0, g1 = 360 * i / n, 360 * (i + 1) / n
        for z0, z1 in list(zip(zs, zs[1:])) + [(4.5, None)]:
            a, b = (z1, z1) if z1 is not None else (orlo(g0), orlo(g1))
            v = [punto(g0, z0, 0.03), punto(g1, z0, 0.03), punto(g1, b, 0.03), punto(g0, a, 0.03)]
            scultura._LONTANO.append((m.PN, v, [[3, 2, 1, 0]]))
    for _, (xa, da), ha, (xb, db), hb in tratti():
        scatola(m.PN, xa, da, xb, db, 0.27, -0.2, ha, hb)


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    immagini = scultura.pietre_texture("tspg_", SEME, {
        m.CI: ("rumore", 256, 0.13, 0.03), m.PN: ("rumore", 256, 0.11, 0.01), m.BI: rumore(0.2, 0.02), m.MO: ("rumore", 256, 0.17, 0.05), m.CE: rumore(0.2, 0.05), m.RO: rumore(0.2, 0.05),
        m.SE: rumore(0.2, 0.0), m.TE: rumore(0.15, 0.0), m.RF: rumore(0.18, 0.0), m.LE: rumore(0.15, 0.0), m.VI: rumore(0.2, 0.05), m.VF: rumore(0.15, 0.0)})
    # la torre vista da lontano: lo stesso pietrame, disegnato (2 metri per lato, si ripete senza giunte)
    n, rng, img = 256, np.random.default_rng(SEME), immagini[m.PN]
    y, x = np.mgrid[0:n, 0:n] / n
    p = np.array([((k + (r % 2) * 0.5 + rng.uniform(-0.28, 0.28)) / 5, (r + 0.5 + rng.uniform(-0.2, 0.2)) / 10) for r in range(10) for k in range(5)])
    giro = lambda a: np.abs(a - np.round(a))
    d = np.sort(np.hypot(giro(x[..., None] - p[:, 0]), 1.45 * giro(y[..., None] - p[:, 1])), axis=2)
    fuga = np.clip((d[..., 1] - d[..., 0]) / 0.03, 0, 1)
    px = np.array(img.pixels[:], np.float32).reshape(n, n, 4)
    px[..., :3] *= (0.62 + 0.38 * fuga)[..., None]
    img.pixels[:] = px.ravel()
    img.save()
    return immagini


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.PN, m.CE))
    ob["lod1_via"] = ",".join((m.VF, m.TE, m.CI, m.BI, m.MO, m.LE, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-1.5))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
