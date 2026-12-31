#!/usr/bin/env python3
"""
Le fontane vere dei paesi, più la fontanina di ghisa dell'Acquedotto Pugliese (una sola, uguale dappertutto).

Ogni funzione costruisce una fontana nelle sue misure vere: x = est, y = nord, z = altezza, origine al centro della vasca. Le piante vengono
dalle foto aeree (margine 10-20 cm) e, per le vasche di forma strana, dal contorno di OpenStreetMap; altezze e pezzi di mezzo sono in gran parte
stimati dalle ombre: che cosa è misurato e che cosa no è scritto in Tools/sorgenti/fontane/LEGGIMI.md. Dove stanno e quali non si
mettono lo dice Tools/sorgenti/fontane/fontane.json; nei paesi le porta Tools/fontane.py.

    blender -b --python Tools/modelli/fontane.py                                   # tutte
    blender -b --python Tools/modelli/fontane.py -- fontana_nardo_diaz fontanina   # solo queste
    ... -- fontana_nardo_diaz --anteprima <cartella>                               # le disegna e basta, dall'alto e da terra, con l'acqua
    ... -- fontana_nardo_diaz --vista <file.png> 7,268,2,-2,20,900,1200            # dal punto di una foto: distanza dal centro, da che parte (gradi
                                                                                   # da est), altezza degli occhi, quota guardata, lente, pixel, campioni (24); con `notte` in fondo, coi fari accesi

Scrive Resources/Salento/Props/<id>.json (il modello) e la voce in Resources/Salento/fontane.json (l'acqua, letta da World/Fontana.Paesi.cs).
"""
import json
import math
import os
import random
import sys

import bmesh
import bpy

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
sys.path.insert(0, os.path.join(QUI, ".."))
sys.path.insert(0, os.path.join(QUI, "..", "..", "Modelli"))
from _comune import esporta_prop, materiale, nuova_scena, srgb  # noqa: E402

RES = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento")
SORGENTI = os.path.join(QUI, "..", "sorgenti", "fontane", "fontane.json")
TAU = 2 * math.pi

# nome: (texture, tinta, metri per giro di texture in largo e in alto)
MAT = {
    "pietra": ("props/fontane_conci", (226, 212, 184), (1.15, 1.15)),
    "pietra_bianca": ("props/fontane_conci", (250, 246, 236), (1.0, 1.0)),
    "pietra_gialla": ("props/fontane_conci", (232, 208, 150), (1.1, 1.1)),
    "pietra_piana": ("props/fontane_pietra", (228, 214, 188), (1.5, 1.5)),
    "bianca_piana": ("props/fontane_pietra", (250, 247, 240), (1.5, 1.5)),
    "cemento": ("props/fontane_pietra", (196, 191, 180), (1.8, 1.8)),
    "pietra_rossa": ("props/fontane_conci", (204, 164, 140), (1.3, 1.1)),
    "crema": ("props/fontane_pietra", (240, 226, 196), (1.5, 1.5)),
    "intonaco": ("props/fontane_pietra", (226, 219, 198), (1.8, 1.8)),
    "celeste": ("props/fontane_pietra", (132, 182, 216), (1.6, 1.6)),
    "cemento_scuro": ("props/fontane_pietra", (128, 128, 130), (1.8, 1.8)),
    "mosaico": ("props/fontane_mosaico", (240, 234, 224), (1.40, 1.40)),
    "pietra_bruna": ("props/fontane_conci", (178, 160, 134), (1.3, 1.1)),
    "argento": ("siepe", (225, 236, 228), (0.7, 0.7)),
    "terracotta": ("props/fontane_pietra", (222, 160, 116), (0.9, 0.5)),
    "marmo_rosa": ("props/fontane_conci", (238, 208, 186), (1.35, 1.1)),
    "marmo_bruno": ("props/fontane_marmo_bruno", (255, 255, 255), (1.6, 1.3)),
    "canne": ("props/fontane_pietra", (206, 192, 172), (0.8, 1.6)),
    "lastre": ("props/fontane_conci", (214, 206, 190), (0.9, 0.9)),
    "lastre_rosa": ("props/fontane_conci", (228, 204, 184), (0.9, 0.9)),
    "fondo_verde": ("props/fontane_alga", (122, 168, 66), (3.0, 3.0)),
    "fondo_scuro": ("props/fontane_alga", (74, 92, 66), (3.0, 3.0)),
    "fondo_chiaro": ("props/fontane_tessere", (214, 222, 208), (0.9, 0.9)),
    "fondo_azzurro": ("props/fontane_tessere", (146, 206, 204), (0.9, 0.9)),
    "fondo_menta": ("props/fontane_pietra", (206, 222, 178), (1.8, 1.8)),
    "fondo_nardo": ("props/fontane_tessere", (150, 178, 142), (0.9, 0.9)),
    "fondo_villa": ("props/fontane_tessere", (70, 178, 150), (0.9, 0.9)),
    "siepe": ("siepe", (235, 235, 225), (1.4, 1.4)),
    "siepe_scura": ("siepe_alloro", (235, 235, 225), (1.4, 1.4)),
    "siepe_chiara": ("siepe", (225, 238, 200), (1.4, 1.4)),
    "viola": (None, (118, 62, 160), (1, 1)),
    "rossi": (None, (190, 38, 58), (1, 1)),
    "pietra_dorata": ("props/fontane_conci", (222, 192, 146), (1.3, 1.1)),
    "corteccia": ("props/fontane_alga", (132, 84, 62), (0.9, 0.9)),
    "fiori": ("siepe_gerani", (255, 255, 255), (1.4, 1.4)),
    "prato": ("prato_verde", (225, 235, 205), (4.0, 4.0)),
    "terra": ("terra_rossa", (214, 190, 165), (2.5, 2.5)),
    "roccia": ("props/casc_roccia", (240, 232, 215), (1.6, 1.6)),
    "roccia_bianca": ("props/fontane_pietra", (238, 234, 222), (1.4, 1.4)),
    "bronzo": ("props/fontane_bronzo", (255, 255, 255), (0.9, 0.9)),
    "ghisa": ("props/fontane_ghisa", (255, 255, 255), (1.0, 1.3)),
    "ringhiera": ("props/fontane_ringhiera", (255, 255, 255), (1.55, 0.95)),
    "ottone": (None, (150, 122, 66), (1, 1)),
    "metallo": (None, (92, 92, 90), (1, 1)),
    "ferro_verde": (None, (32, 74, 62), (1, 1)),
    "ferro_nero": (None, (38, 38, 40), (1, 1)),
    "ringhiera_nera": ("props/fontane_ringhiera_nera", (255, 255, 255), (0.48, 0.82)),
    "sbarre": ("props/fontane_sbarre", (255, 255, 255), (0.52, 0.78)),
    "lastre_marmo": ("props/fontane_conci", (238, 231, 215), (1.372, 1.4)),
    "bianca_calda": ("props/fontane_pietra", (245, 236, 220), (1.5, 1.5)),
    "chianche": ("props/casc_lastre", (255, 250, 240), (2.3, 2.3)),
    "cocci": ("props/fontane_cocci_gallipoli", (255, 255, 255), (10.0, 10.0)),
    "acanto": ("props/fontane_acanto", (214, 202, 176), (1.061, 0.78)),
    "basole": ("basolato", (255, 250, 238), (2.4, 2.4)),
    "tegole": ("props/fontane_conci", (176, 160, 132), (0.42, 0.30)),
    "giallo": ("props/fontane_pietra", (222, 182, 40), (1.5, 1.5)),
    "nero": ("props/fontane_pietra", (52, 50, 48), (1.5, 1.5)),
    "foglia": (None, (64, 98, 46), (1, 1)),
    "cono": (None, (176, 118, 58), (1, 1)),
    "acciaio": (None, (152, 149, 144), (1, 1)),
    "vetro_led": (None, (206, 176, 255), (1, 1)),
}
SENZA_URTI = ("bronzo", "ottone", "metallo", "cono", "ferro_nero", "acciaio", "vetro_led", "foglia")                          # col nome "deco_" il gioco non ci fa collisioni: sono in mezzo all'acqua
P = {}          # materiale: vertici, facce, uv per angolo, lisce
W = {}          # l'acqua della fontana in lavorazione


# ------------------------------------------------------------------ attrezzi

def _dolce(punti, quanti):
    """curva morbida per pochi punti letti sulla foto: `quanti` punti a passo uguale."""
    import numpy as np
    p = np.array(punti)
    t = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    u = np.linspace(0, t[-1], quanti)
    return list(zip(*[np.polyval(np.polyfit(t, p[:, c], 3), u).tolist() for c in (0, 1)]))


class Tondo:
    """giro tondo: f(raggio) rende i punti, antiorari."""
    def __init__(self, lati=32, x=0.0, y=0.0):
        self.n, self.x, self.y = lati, x, y

    def __call__(self, r):
        return [(self.x + r * math.cos(TAU * i / self.n), self.y + r * math.sin(TAU * i / self.n)) for i in range(self.n)]


class Giro:
    """giro di qualunque forma: f(scarto) rende il contorno spostato in fuori (o in dentro, se negativo) di tanti metri."""
    def __init__(self, punti):
        a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(punti, punti[1:] + punti[:1]))
        self.p = [tuple(p) for p in (punti if a > 0 else punti[::-1])]
        self.n = len(self.p)

    def __call__(self, s):
        out = []
        for i, (x, y) in enumerate(self.p):
            (ax, ay), (bx, by) = self.p[i - 1], self.p[(i + 1) % self.n]
            u, v = _unita(x - ax, y - ay), _unita(bx - x, by - y)
            nx, ny = u[1] + v[1], -(u[0] + v[0])                      # somma delle normali in fuori dei due lati
            k = 2.0 / max(0.7, nx * nx + ny * ny)
            out.append((x + nx * k * s, y + ny * k * s))
        return out


def _unita(x, y):
    l = math.hypot(x, y) or 1.0
    return x / l, y / l


def infittisci(punti, passo, giri=0):
    """un punto ogni `passo` metri; con `giri` gli angoli si arrotondano."""
    for _ in range(giri):
        punti = [q for a, b in zip(punti, punti[1:] + punti[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    out = []
    for a, b in zip(punti, punti[1:] + punti[:1]):
        k = max(1, round(math.dist(a, b) / passo))
        out += [(a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k) for j in range(k)]
    return out


def gira(punti, gradi):
    c, s = math.cos(math.radians(gradi)), math.sin(math.radians(gradi))
    return [(x * c - y * s, x * s + y * c) for x, y in punti]


def _pezzo(mat):
    return P.setdefault(mat, {"v": [], "f": [], "uv": [], "l": []})


def rete(mat, file, chiuso=True, liscia=True, morbido=False):
    """pelle fra file di punti (x, y, z), antiorarie viste dall'alto. Le file vanno da fuori in basso, su, sopra il bordo e giù dentro: così
    ogni faccia guarda dalla parte giusta. `morbido` arrotonda anche fra una fila e l'altra."""
    D, (tu, tv) = _pezzo(mat), MAT[mat][2]
    n = len(file[0])
    lati = [[math.dist(r[i], r[(i + 1) % n]) for i in range(n if chiuso else n - 1)] for r in file]
    lungo = max(lati, key=sum)
    giri = max(1, round(sum(lungo) / tu)) / max(1e-6, sum(lungo)) if chiuso else 1 / tu
    u = [0.0]
    for q in lungo:
        u.append(u[-1] + q * giri)
    v, base = 0.0, []
    for k, r in enumerate(file):
        if morbido or k == 0:
            base.append(len(D["v"]))
            D["v"] += r
    for k in range(len(file) - 1):
        a, b = file[k], file[k + 1]
        dv = sum(math.dist(p, q) for p, q in zip(a, b)) / n / tv
        if morbido:
            ia, ib = base[k], base[k + 1]
        else:
            ia = len(D["v"])
            D["v"] += a + b
            ib = ia + n
        for i in range(n if chiuso else n - 1):
            j = (i + 1) % n
            D["f"].append((ia + i, ia + j, ib + j, ib + i))
            D["uv"].append(((u[i], v), (u[i + 1], v), (u[i + 1], v + dv), (u[i], v + dv)))
            D["l"].append(liscia)
        v += dv


def profilo(mat, f, righe, morbido=False, liscia=True):
    rete(mat, [[(x, y, z) for x, y in f(s)] for s, z in righe], True, liscia, morbido)


def piano(mat, punti, z, giu=False):
    """tappo orizzontale: un poligono solo."""
    D, (tu, tv) = _pezzo(mat), MAT[mat][2]
    i = len(D["v"])
    D["v"] += [(x, y, z) for x, y in punti]
    giro = list(range(len(punti)))
    if giu:
        giro.reverse()
    D["f"].append(tuple(i + k for k in giro))
    D["uv"].append(tuple((punti[k][0] / tu, punti[k][1] / tv) for k in giro))
    D["l"].append(False)


def facce(mat, v, f, liscia=False, uv=None):
    """pezzo qualsiasi: uv a cubo in metri se non le dà chi chiama."""
    D, (tu, tv) = _pezzo(mat), MAT[mat][2]
    o = len(D["v"])
    D["v"] += [tuple(p) for p in v]
    for g in f:
        p = [v[k] for k in g]
        D["f"].append(tuple(o + k for k in g))
        D["l"].append(liscia)
        if uv:
            D["uv"].append(tuple(uv[k] for k in g))
            continue
        a, b, c = p[0], p[1], p[2]
        n = [(b[(k + 1) % 3] - a[(k + 1) % 3]) * (c[(k + 2) % 3] - a[(k + 2) % 3]) - (b[(k + 2) % 3] - a[(k + 2) % 3]) * (c[(k + 1) % 3] - a[(k + 1) % 3]) for k in range(3)]
        ax = max(range(3), key=lambda k: abs(n[k]))
        D["uv"].append(tuple(((q[1] if ax == 0 else q[0]) / tu, (q[1] if ax == 2 else q[2]) / tv) for q in p))


def blocco(mat, x, y, z, lx, ly, lz, gradi=0.0, stringe=0.0):
    """scatola con la base in z; `stringe` = di quanto rientra in cima da ogni lato."""
    v = [(sx * (lx / 2 - s), sy * (ly / 2 - s)) for s in (0, stringe) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    v = [(px + x, py + y, z + (lz if k > 3 else 0)) for k, (px, py) in enumerate(gira(v, gradi))]
    facce(mat, v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)])


def palla(mat, x, y, z, rx, ry, rz, caso=None, scabro=0.0, fine=1, liscia=True):
    """uovo o, con `scabro`, sasso."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=fine, radius=1.0)
    r = random.Random(caso)
    v = [(x + q.co.x * rx * k, y + q.co.y * ry * k, z + q.co.z * rz * k) for q in bm.verts for k in (1 + r.uniform(-scabro, scabro),)]
    f = [tuple(p.index for p in q.verts) for q in bm.faces]
    bm.free()
    facce(mat, v, f, liscia)


def tubo(mat, punti, raggi, lati=6, tappi=True):
    """tubo lungo una linea di punti."""
    from mathutils import Vector
    q = [Vector(p) for p in punti]
    raggi = raggi if isinstance(raggi, (list, tuple)) else [raggi] * len(q)
    file, su = [], None
    for i, p in enumerate(q):
        d = (q[min(i + 1, len(q) - 1)] - q[max(0, i - 1)]).normalized()
        a = d.orthogonal().normalized() if su is None else (su - d * su.dot(d)).normalized()
        su, b = a, d.cross(a)
        file.append([tuple(p + (a * math.cos(TAU * k / lati) + b * math.sin(TAU * k / lati)) * raggi[i]) for k in range(lati)])
    rete(mat, file, True, True, True)
    if tappi:
        facce(mat, file[-1], [tuple(range(lati))])
        facce(mat, file[0], [tuple(range(lati))[::-1]])


def tornito(mat, x, y, righe, lati=16, morbido=True, tappo=True):
    """pezzo al tornio: righe (raggio, z) dal basso in alto."""
    f = Tondo(lati, x, y)
    profilo(mat, f, righe, morbido)
    if tappo and righe[-1][0] > 0.012:
        piano(mat, f(righe[-1][0]), righe[-1][1])


# ------------------------------------------------------------------ pezzi di fontana

def vasca(f, R, r, alto, stile="liscia", mat="pietra", fondo="fondo_verde", zf=0.08, z0=-0.9, dentro=None):
    """muro e fondo in un pezzo solo: R filo esterno, r filo interno dell'acqua, `alto` la cima. Sotto terra scende fino a z0."""
    if stile == "liscia":
        fuori = [[(R, z0), (R, alto - 0.03), (R - 0.03, alto), (r + 0.03, alto), (r, alto - 0.03)]]
    elif stile == "toro":                                                # zoccolo, gola e labbro tondo che sporge
        fuori = [[(R - 0.01, z0), (R - 0.01, 0.10), (R - 0.07, 0.15), (R - 0.09, alto - 0.19)],
                 [(R - 0.09, alto - 0.19), (R - 0.02, alto - 0.15), (R, alto - 0.09), (R - 0.02, alto - 0.03), (R - 0.07, alto)],
                 [(R - 0.07, alto), (r, alto)], [(r, alto), (r, alto - 0.10)]]
    else:                                                                # "lastra": muro liscio con una lastra sopra che sporge
        fuori = [[(R - 0.06, z0), (R - 0.06, alto - 0.08), (R, alto - 0.08), (R, alto), (r, alto), (r, alto - 0.08), (r + 0.03, alto - 0.08)]]
    for righe in fuori:
        profilo(mat, f, righe, stile == "toro" and len(righe) == 5)
    fine = fuori[-1][-1]
    giu = r + 0.03 if stile == "lastra" else r
    profilo(dentro or fondo, f, [fine, (giu, zf)])
    piano(fondo, f(giu), zf)
    W["fondo"] = min(W.get("fondo", 9), zf)


def gradino(f, R, r, alto, mat="pietra", z0=-0.5, sopra=None):
    """anello piatto rialzato: gradino o marciapiede attorno alla vasca."""
    profilo(mat, f, [(R, z0), (R, alto - 0.02), (R - 0.02, alto)])
    profilo(sopra or mat, f, [(R - 0.02, alto), (r, alto)])


def _tratto(f, s, a0, a1):
    """i punti del giro da un angolo all'altro (gradi antiorari da est; per i giri strani è la parte di giro)."""
    p = f(s)
    n = len(p)
    i0, i1 = round(a0 / 360 * n), round(a1 / 360 * n)
    return [p[i % n] for i in range(i0, i1 + 1)]


def anello(mat, f, righe, da=None, a=None, mossa=0.0, morbido=True, caso=1):
    """corpo a sezione qualsiasi lungo il giro, intero o da un angolo all'altro (chiuso ai capi)."""
    r = random.Random(caso)
    file = []
    for k, (s, z) in enumerate(righe):
        p = f(s) if da is None else _tratto(f, s, da, a)
        file.append([(x + r.uniform(-mossa, mossa), y + r.uniform(-mossa, mossa), z + (r.uniform(-mossa, mossa) if z > 0.05 else 0)) for x, y in p])
    rete(mat, file, da is None, True, morbido)
    if da is not None:
        facce(mat, [q[0] for q in file], [tuple(range(len(file)))])
        facce(mat, [q[-1] for q in file], [tuple(range(len(file)))[::-1]])


def siepe(f, r0, r1, alto=0.55, da=None, a=None, mat="siepe", caso=1):
    anello(mat, f, [(r1, -0.35), (r1 + 0.03, alto * 0.4), (r1 - 0.03, alto * 0.86), (r1 - 0.14, alto), (r0 + 0.14, alto), (r0 + 0.03, alto * 0.86), (r0 - 0.02, alto * 0.4), (r0, -0.35)],
           da, a, 0.035, True, caso)


def muretto(mat, f, r0, r1, alto, da, a):
    """pezzo di gradino, seduta o cordolo con gli spigoli vivi."""
    anello(mat, f, [(r1, -0.45), (r1, alto - 0.02), (r1 - 0.02, alto), (r0 + 0.02, alto), (r0, alto - 0.02), (r0, -0.45)], da, a, 0, False)


def coppa(r, z, zf, mat="pietra", gambo=0.16, lati=20, x=0.0, y=0.0, zoccolo=True):
    """vasca alta su un piede tornito: r e z sono dell'orlo, zf dove poggia. Dentro ci sta l'acqua."""
    h = max(0.12, 0.30 * r)
    g = gambo
    righe = [(g * 1.9, zf - 0.02), (g * 1.9, zf + 0.10), (g * 1.35, zf + 0.15), (g * 1.05, zf + 0.22)] if zoccolo else [(g * 1.2, zf - 0.02)]
    mezzo = (zf + 0.22 + z - h) / 2
    righe += [(g * 1.12, mezzo - 0.05), (g * 0.80, z - h - 0.10), (g * 1.30, z - h - 0.02)]
    tornito(mat, x, y, righe, 12, True, False)
    f = Tondo(lati, x, y)
    profilo(mat, f, [(g * 1.30, z - h - 0.02), (r * 0.55, z - h * 0.80), (r * 0.85, z - h * 0.42), (r * 0.97, z - 0.07)], True)
    profilo(mat, f, [(r * 0.97, z - 0.07), (r, z - 0.05), (r, z), (r - 0.06, z)])
    profilo(mat, f, [(r - 0.06, z), (r - 0.09, z - 0.05), (r * 0.6, z - h * 0.45)], True)
    piano(mat, f(r * 0.6), z - h * 0.45)
    W["specchi"].append((x, -y, z - 0.015, r - 0.065))


def ugello(x, y, z, r=0.028, da=None):
    tornito("metallo", x, y, [(r * 1.5, (da if da is not None else z - 0.12)), (r * 1.5, z - 0.05), (r, z - 0.05), (r, z)], 6, False)


def faretto(x, y, z, verso, su, r=0.055, lungo=0.20, appoggio=None):
    """faretto a led puntato: corpo d'acciaio con la ghiera, il vetro chiaro in cima, la staffa. (x, y, z) = il fondo del corpo; `verso` e `su` = da che
    parte guarda (gradi da est, e sopra l'orizzonte); `appoggio` = dove la staffa si fissa. Di notte si vede acceso."""
    a, b = math.radians(verso), math.radians(su)
    d = (math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))
    q = [(x + d[0] * t, y + d[1] * t, z + d[2] * t) for t in (0, lungo * 0.10, lungo * 0.74, lungo * 0.75, lungo)]
    tubo("acciaio", q, [r * 0.72, r, r, r * 1.16, r * 1.16], 10)
    e = (-math.sin(a), math.cos(a), 0.0)
    g = (d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0])
    c = tuple(q[4][k] + d[k] * 0.003 for k in range(3))
    facce("vetro_led", [tuple(c[k] + r * 0.98 * (e[k] * math.cos(TAU * j / 12) + g[k] * math.sin(TAU * j / 12)) for k in range(3)) for j in range(12)], [tuple(range(12))])
    W["lampade"].append((c[0], -c[1], c[2], r * 4))
    if appoggio:                                                          # staffa a forcella: due bracci dal perno in mezzo al corpo
        m = tuple(x0 + d[k] * lungo * 0.45 for k, x0 in enumerate((x, y, z)))
        for s in (-1, 1):
            tubo("acciaio", [tuple(m[k] + e[k] * s * r * 1.15 for k in range(3)), tuple(appoggio[k] + e[k] * s * r * 1.15 for k in range(3))], 0.009, 4)
        tubo("acciaio", [tuple(appoggio[k] + e[k] * s * r * 1.5 for k in range(3)) for s in (-1, 1)], 0.012, 4)


def maschera(mat, r, lato, z, gradi, g):
    """mascherone o testa di leone sulla faccia di un piedistallo: criniera a ciocche, guance, muso. r = distanza della faccia dal centro, g = raggio."""
    n, v, f = 14, [], []
    for i, (k, fuori, giu) in enumerate(((1.00, -0.25, 0), (1.00, 0.16, 0), (0.70, 0.42, 0), (0.52, 0.34, 0), (0.36, 0.55, -0.10), (0.20, 0.78, -0.20))):
        for j in range(n):
            a = TAU * j / n
            q = g * k * (0.86 if i < 2 and j % 2 else 1.0)
            v.append((r + g * fuori, lato + q * math.cos(a) * (0.94 if i > 3 else 1), z + q * math.sin(a) + g * giu))
        if i:
            f += [(o + j, o + (j + 1) % n, o + n + (j + 1) % n, o + n + j) for o in ((i - 1) * n,) for j in range(n)]
    f.append(tuple(range(5 * n, 6 * n)))
    for s in (-1, 1):                                                     # sopracciglia e occhi incavati
        o = len(v)
        v += [(r + g * d, lato + g * (s * .22 + x), z + g * (.20 + h)) for d, x, h in ((.30, -.13, -.06), (.30, .13, -.06), (.62, .15, .10), (.62, -.15, .10), (.36, -.14, .20), (.36, .14, .20))]
        f += [(o, o + 1, o + 2, o + 3), (o + 3, o + 2, o + 5, o + 4)]
    c, s = math.cos(math.radians(gradi)), math.sin(math.radians(gradi))
    facce(mat, [(x * c - y * s, x * s + y * c, h) for x, y, h in v], f, True)
    buio, tri = [], []                                                    # occhi e bocca: buchi scuri, se no da lontano è una borchia
    for y0, z0, d, a, b in ((-.23, .15, .50, .085, .05), (.23, .15, .50, .085, .05), (0, -.33, .80, .13, .085)):
        o = len(buio)
        buio += [(r + g * d, lato + g * (y0 + a * math.cos(TAU * j / 6)), z + g * (z0 + b * math.sin(TAU * j / 6))) for j in range(6)]
        tri.append(tuple(range(o, o + 6)))
    facce("ferro_nero", [(x * c - y * s, x * s + y * c, h) for x, y, h in buio], tri, False)


def sassi(zona, quanti, grande, caso, mat="roccia", z=0.0, schiaccia=0.6, fine=1):
    """pietre buttate a caso in una zona: funzione che dal caso rende x, y."""
    r = random.Random(caso)
    for k in range(quanti):
        x, y = zona(r)
        g = grande * r.uniform(0.6, 1.25)
        palla(mat, x, y, z + g * schiaccia * 0.35, g, g * r.uniform(0.7, 1.1), g * schiaccia, (caso, k).__hash__(), 0.20, fine, False)


# ------------------------------------------------------------------ acqua (x, d, z: d verso sud)

def acqua(raggio, z, contorno=None, limpida=False):
    W["raggio"], W["acqua"], W["limpida"] = raggio, z, limpida
    if contorno:
        W["specchio"] = [(x, -y) for x, y in contorno]


def zampillo(x, y, z, alto, largo):
    W["zampilli"].append((x, -y, z, alto, largo))


def velo(z, r, cade, x=0.0, y=0.0):
    W["veli"].append((x, -y, z, r, cade))


def arco(x, y, z, x1, y1, z1, alto=0.05):
    W["archi"].append((x, -y, z, x1, -y1, z1, alto))


def faro(x, y, r):
    W["fari"].append((x, -y, r))


# ------------------------------------------------------------------ le fontane: la prima riga di ognuna dice che cosa si vede dall'alto

FONTANE = {}


def fontana(f):
    FONTANE[f.__name__] = f
    return f


def fontanina_ghisa(x=0.0, y=0.0, z=0.0, verso=0.0):
    """La fontanina dell'Acquedotto Pugliese: 128 cm, base da 38 cm, cappello, pulsante d'ottone e coppa di raccolta. Davanti = sud (verso 0)."""
    v0 = {m: len(P[m]["v"]) for m in P}
    f = Tondo(16)
    corpo = [(0.190, 0.0), (0.190, 0.045), (0.172, 0.060), (0.166, 0.085), (0.146, 0.115), (0.136, 0.155), (0.128, 0.22), (0.112, 1.115)]
    collo = [(0.112, 1.115), (0.124, 1.125), (0.124, 1.155), (0.113, 1.168), (0.113, 1.188), (0.136, 1.205), (0.138, 1.240), (0.130, 1.250)]
    tappo = [(0.130, 1.250), (0.100, 1.262), (0.060, 1.274), (0.0, 1.280)]
    D = _pezzo("ghisa")
    for righe, morbido in ((corpo, False), (collo, False), (tappo, True)):
        i = len(D["f"])
        profilo("ghisa", f, righe, morbido)
        for k in range(i, len(D["f"])):                                 # la texture è fatta apposta: u = giro (0,5 a sud), v = altezza
            giro = [math.atan2(D["v"][q][1], D["v"][q][0]) for q in D["f"][k][:2]]
            a = (giro[0] + math.pi / 2) / TAU + 0.5
            a, b = a % 1, a % 1 + 1 / 16
            D["uv"][k] = tuple((u, D["v"][q][2] / 1.3) for u, q in zip((a, b, b, a), D["f"][k]))
    # coppa di raccolta davanti, sul suo piede svasato
    c = Tondo(12, 0.0, -0.225)
    profilo("ghisa", c, [(0.105, 0.0), (0.095, 0.05), (0.062, 0.12), (0.066, 0.18), (0.118, 0.255), (0.150, 0.330)], True)
    profilo("ghisa", c, [(0.150, 0.330), (0.158, 0.335), (0.158, 0.362), (0.140, 0.362)])
    profilo("ghisa", c, [(0.140, 0.362), (0.110, 0.290), (0.030, 0.262)], True)
    piano("ghisa", c(0.030), 0.262)
    tubo("ghisa", [(0, -0.09, 0.935), (0, -0.150, 0.935), (0, -0.172, 0.915), (0, -0.172, 0.88)], [0.020, 0.018, 0.017, 0.016], 6)
    tubo("ottone", [(0, -0.105, 1.035), (0, -0.140, 1.035), (0, -0.147, 1.035)], [0.020, 0.018, 0.010], 8)
    c, s = math.cos(math.radians(verso)), math.sin(math.radians(verso))
    for m in ("ghisa", "ottone"):
        q = P[m]["v"]
        for k in range(v0.get(m, 0), len(q)):
            a, b, h = q[k]
            q[k] = (x + a * c - b * s, y + a * s + b * c, z + h)


@fontana
def fontanina():
    """la sola fontanina, per tutti gli angoli dei paesi"""
    fontanina_ghisa()


@fontana
def fontana_noha_pigno():
    """vasca ovale di pietra chiara in mezzo a una siepe a ferro di cavallo, uno zampillo basso"""
    f = Giro(gira([(2.0 * math.cos(TAU * i / 32), 2.85 * math.sin(TAU * i / 32)) for i in range(32)], 12))
    vasca(f, 0.15, -0.17, 0.48, "liscia", "pietra_bianca", "fondo_chiaro")
    siepe(f, 0.20, 0.85, 0.42, -118, 218)
    sassi(lambda r: (r.uniform(-.3, .3), r.uniform(-.3, .3)), 5, 0.32, 3, z=0.08)
    ugello(0, 0, 0.55, da=0.1)
    acqua(2.4, 0.36, f(-0.18))
    zampillo(0, 0, 0.55, 0.55, 0.28)


@fontana
def fontana_soleto_villa():
    """vasca tonda chiusa da una siepe bassa, con una coppa alta su un piede"""
    f = Tondo(36)
    vasca(f, 3.10, 2.72, 0.50, "toro", "pietra_bianca", "fondo_verde")
    siepe(f, 3.14, 4.0, 0.42)
    coppa(1.05, 2.25, 0.08, "pietra_bianca", 0.19)
    tornito("pietra_bianca", 0, 0, [(0.10, 2.05), (0.07, 2.35), (0.13, 2.42), (0.05, 2.50)], 10)
    acqua(2.72, 0.38)
    velo(2.25, 1.05, 0.38)
    zampillo(0, 0, 2.50, 0.45, 0.35)


@fontana
def fontana_sogliano_bixio():
    """vasca curva lunga ventitré metri piena di massi bianchi, contro un muro che dall'altra parte scende a gradoni"""
    # il filo del muro e quello della sponda bassa, da ovest a est, letti sulla foto aerea
    muro = _dolce([(-9.9, -1.3), (-4.7, -0.05), (0.8, 2.0), (4.5, 4.2), (8.2, 7.35), (10.3, 9.35)], 15)
    sponda = _dolce([(-9.95, -5.3), (-6.0, -4.6), (-2.9, -3.45), (0.8, -1.65), (4.5, 0.3), (7.9, 2.85), (12.2, 6.35)], 15)
    f = Giro(muro + sponda[::-1])
    vasca(f, 0.05, -0.28, 0.45, "liscia", "pietra_gialla", "fondo_chiaro", zf=0.12)

    def scosta(s):
        out = []
        for i, q in enumerate(muro):
            a, b = muro[max(0, i - 1)], muro[min(len(muro) - 1, i + 1)]
            u = _unita(b[0] - a[0], b[1] - a[1])
            out.append((q[0] - u[1] * s, q[1] + u[0] * s))
        return out
    righe = [(-0.30, 0.10), (-0.30, 1.30), (0.12, 1.30), (0.12, 0.60), (1.25, 0.60), (1.25, 0.45), (1.95, 0.45), (1.95, 0.30), (2.65, 0.30), (2.65, 0.15), (3.35, 0.15),
             (3.35, -0.5)]
    file = [[(x, y, z) for x, y in scosta(s)] for s, z in righe]
    rete("pietra_bianca", file, False)
    facce("pietra_bianca", [q[-1] for q in file], [tuple(range(len(file)))[::-1]])
    facce("pietra_bianca", [q[0] for q in file], [tuple(range(len(file)))])

    def dentro(k, t):
        """punto della vasca: k lungo il giro, t da 0 (muro) a 1 (sponda)."""
        i = min(len(muro) - 2, int(k))
        q = [[a[c] + (b[c] - a[c]) * (k - i) for c in (0, 1)] for a, b in ((muro[i], muro[i + 1]), (sponda[i], sponda[i + 1]))]
        return q[0][0] + (q[1][0] - q[0][0]) * t, q[0][1] + (q[1][1] - q[0][1]) * t
    sassi(lambda r: dentro(r.uniform(.4, len(muro) - 1.4), r.uniform(.24, .74)), 60, 0.42, 8, "roccia_bianca", 0.14, 0.8)
    acqua(9.0, 0.32, f(-0.29))
    for k in range(1, len(muro) - 1):                                     # fili d'acqua dalla cima del muro
        a, b = dentro(k, 0.08), dentro(k, 0.23)
        arco(a[0], a[1], 1.24, b[0], b[1], 0.32, 0.02)


@fontana
def fontana_cutrofiano_parco():
    """vasca mistilinea di pietra gialla, quattro lobi e quattro punte, con una coppa larga in mezzo"""
    a, b, h = 3.34, 2.18, 1.18
    R = (b * b + h * h) / (2 * h)
    t = math.asin(b / R)
    lato = [(a, a)] + [(R * math.sin(q), a + h - R + R * math.cos(q)) for q in (t * (1 - k / 4) for k in range(9))]
    f = Giro(gira([q for k in range(4) for q in gira(lato, 90 * k)], -16))
    vasca(f, 0.0, -0.34, 0.55, "lastra", "pietra_gialla", "fondo_verde")
    gambo = Tondo(20)
    profilo("pietra_gialla", gambo, [(0.75, 0.06), (0.75, 0.20), (0.62, 0.28), (0.50, 0.62), (0.56, 0.86)], True)
    profilo("pietra_gialla", gambo, [(0.56, 0.86), (1.10, 1.00), (1.52, 1.22), (1.62, 1.34)], True)
    profilo("pietra_gialla", gambo, [(1.62, 1.34), (1.66, 1.36), (1.66, 1.45), (1.54, 1.45)])
    profilo("fondo_verde", gambo, [(1.54, 1.45), (1.48, 1.30), (0.95, 1.18)], True)
    piano("fondo_verde", gambo(0.95), 1.18)
    W["specchi"].append((0, 0, 1.41, 1.53))
    ugello(0, 0, 1.52, da=1.1)
    acqua(4.0, 0.42, f(-0.35))
    velo(1.45, 1.66, 0.42)
    zampillo(0, 0, 1.52, 0.9, 0.4)


@fontana
def fontana_cutrofiano_milite():
    """fontana piccola a tre giri: gradino, vasca e coppa"""
    f = Tondo(28)
    gradino(f, 1.85, 1.28, 0.15, "pietra")
    vasca(f, 1.32, 1.06, 0.58, "toro", "pietra", "fondo_verde", zf=0.17, z0=0.1)
    coppa(0.68, 1.12, 0.17, "pietra", 0.12, 18)
    ugello(0, 0, 1.20, 0.02, 0.98)
    acqua(1.06, 0.46)
    velo(1.12, 0.68, 0.46)
    zampillo(0, 0, 1.20, 0.32, 0.2)


@fontana
def fontana_corigliano_vittoria():
    """laghetto tondo in un giro di siepe aperto a est, con una corona di scogli e gli spruzzi"""
    f = Tondo(36)
    vasca(f, 3.25, 2.95, 0.40, "liscia", "roccia", "fondo_scuro")
    siepe(f, 3.35, 4.9, 0.55, 78, 322, "siepe_scura")
    muretto("pietra_piana", f, 4.95, 5.05, 0.14, 78, 322)
    for k in range(9):
        a = TAU * k / 9 + 0.2
        r = random.Random(k + 40)
        palla("roccia", 1.1 * math.cos(a), 1.1 * math.sin(a), 0.22, 0.38 * r.uniform(.8, 1.2), 0.34 * r.uniform(.8, 1.2), 0.42 * r.uniform(.8, 1.3), k, 0.20, 1, False)
    for k in range(8):
        a = TAU * k / 8
        ugello(1.9 * math.cos(a), 1.9 * math.sin(a), 0.38, 0.02, 0.08)
        zampillo(1.9 * math.cos(a), 1.9 * math.sin(a), 0.38, 0.5, 0.22)
    ugello(0, 0, 0.42, 0.03, 0.08)
    acqua(2.95, 0.28)
    zampillo(0, 0, 0.42, 1.5, 0.5)


@fontana
def fontana_corigliano_sannicola():
    """la fontana di piazza San Nicola: vasca tonda di pietra rossiccia modanata, il piedistallo coi mascheroni, la coppa larga e in cima la donna
    col panneggio che alza il braccio"""
    import statue_fontana
    f, m = Tondo(40), "pietra_rossa"
    profilo(m, f, [(2.24, -0.9), (2.24, 0.12), (2.20, 0.16), (2.12, 0.18)])
    profilo(m, f, [(2.12, 0.18), (2.06, 0.26), (2.04, 0.38), (2.07, 0.48)], True)
    profilo(m, f, [(2.07, 0.48), (2.15, 0.52), (2.19, 0.59), (2.15, 0.66), (2.10, 0.68)], True)
    profilo("pietra", f, [(2.10, 0.68), (2.17, 0.69), (2.17, 0.745), (2.14, 0.76), (1.74, 0.76), (1.70, 0.73), (1.70, 0.60)])
    profilo("fondo_chiaro", f, [(1.70, 0.60), (1.70, 0.12)])
    piano("fondo_chiaro", f(1.70), 0.12)
    W["fondo"] = 0.12
    g, p = 20, "pietra_dorata"
    blocco(p, 0, 0, 0.12, 0.84, 0.84, 0.62, g)
    blocco(p, 0, 0, 0.74, 0.70, 0.70, 0.16, g, 0.02)
    blocco(p, 0, 0, 0.90, 0.60, 0.60, 0.06, g, 0.02)
    blocco(p, 0, 0, 0.96, 0.54, 0.54, 0.70, g, 0.035)
    blocco(p, 0, 0, 1.66, 0.54, 0.54, 0.07, g)
    for k in range(4):
        x, y = gira([(0.25, 0)], g + 90 * k)[0]
        maschera(p, 0.25, 0, 1.38, g + 90 * k, 0.12)
        q = gira([(0.36, 0), (0.95, 0)], g + 90 * k)
        arco(*q[0], 1.33, *q[1], 0.62, 0.02)
    c = Tondo(28)
    profilo(p, c, [(0.24, 1.73), (0.15, 1.80), (0.13, 1.86), (0.17, 1.92)], True)
    profilo(p, c, [(0.17, 1.92), (0.36, 1.94), (0.47, 1.98), (0.50, 2.03)], True)
    profilo(p, c, [(0.50, 2.03), (0.48, 2.05), (0.48, 2.07), (0.51, 2.08), (0.51, 2.13), (0.44, 2.13), (0.40, 2.09), (0.20, 2.07)])
    piano(p, c(0.20), 2.07)
    tornito("pietra", 0, 0, [(0.25, 2.06), (0.25, 2.15), (0.22, 2.17)], 14, False)
    for materia, v, q in statue_fontana.donna(2.16, 180 + g):
        facce(materia, v, q, True)
    W["specchi"].append((0, 0, 2.115, 0.42))
    acqua(1.70, 0.62)


@fontana
def fontana_maglie_aldomoro():
    """vasca grande, dieci metri, muro alto e bianco, acqua verde e in mezzo una pila di roccia da cui scende l'acqua"""
    f = Tondo(48)
    vasca(f, 5.0, 4.55, 0.85, "toro", "pietra_bianca", "fondo_verde", zf=0.12)
    tornito("pietra", 0, 0, [(0.95, 0.1), (0.95, 0.60), (0.86, 0.66)], 20, False)
    r = random.Random(9)
    for z, g, h in ((0.95, 0.72, 0.48), (1.50, 0.62, 0.45), (2.05, 0.52, 0.42), (2.55, 0.44, 0.40), (3.02, 0.33, 0.36)):
        palla("roccia", r.uniform(-.06, .06), r.uniform(-.06, .06), z, g, g * 0.92, h, int(z * 100), 0.11, 2, False)
    for k in range(6):
        a = TAU * k / 6 + 0.3
        arco(0.30 * math.cos(a), 0.30 * math.sin(a), 3.0, 1.25 * math.cos(a), 1.25 * math.sin(a), 0.70, 0.10)
    acqua(4.55, 0.70)
    zampillo(0, 0, 3.36, 0.5, 0.35)
    for k in range(4):
        faro(1.7 * math.cos(TAU * k / 4 + .8), 1.7 * math.sin(TAU * k / 4 + .8), 1.6)


@fontana
def fontana_maglie_villa():
    """vasca tonda di pietra chiara nella villa, con un gradino e una coppa piccola"""
    f = Tondo(28)
    gradino(f, 2.55, 2.05, 0.12, "pietra_bianca")
    vasca(f, 2.10, 1.62, 0.52, "toro", "pietra_bianca", "fondo_verde", zf=0.14, z0=0.05)
    coppa(0.46, 1.10, 0.14, "pietra_bianca", 0.10, 16)
    ugello(0, 0, 1.18, 0.02, 1.0)
    acqua(1.62, 0.40)
    velo(1.10, 0.46, 0.40)
    zampillo(0, 0, 1.18, 0.35, 0.2)


@fontana
def fontana_maglie_fitto():
    """vasca tonda con quattro bracci di pietra bianca in diagonale e la siepe negli spicchi"""
    f = Tondo(36)
    vasca(f, 2.6, 2.05, 0.50, "liscia", "pietra_bianca", "fondo_chiaro")
    for k, a in enumerate((28, -48, -112, 158)):
        a = {0: 62, 1: -22, 2: -112, 3: 152}[k]
        x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
        blocco("bianca_piana", 3.45 * x, 3.45 * y, -0.4, 2.0, 0.62, 0.98, a, 0.03)
        blocco("bianca_piana", 4.35 * x, 4.35 * y, -0.4, 0.62, 0.90, 1.12, a, 0.04)
    for k, (a, b) in enumerate(((-12, 50), (72, 140), (164, 236), (260, 326))):
        siepe(f, 2.95, 4.55, 0.55, a, b, "siepe_scura", k)
    coppa(0.62, 0.95, 0.08, "pietra_bianca", 0.13, 18)
    ugello(0, 0, 1.03, 0.02, 0.85)
    acqua(2.05, 0.38)
    velo(0.95, 0.62, 0.38)
    zampillo(0, 0, 1.03, 0.6, 0.3)


@fontana
def fontana_maglie_montegrappa():
    """vasca tonda bianca dentro una corona di pietre a spicchi, un'asta in mezzo"""
    f = Tondo(36)
    vasca(f, 2.18, 1.62, 0.52, "liscia", "pietra_bianca", "fondo_chiaro")
    for k, (a, b) in enumerate(((-80, -20), (-10, 40), (50, 70), (100, 170), (180, 260))):
        muretto("bianca_piana", f, 2.24, 3.15, 0.20 + 0.03 * (k % 2), a, b)
    tornito("cemento", 0, 0, [(0.26, 0.06), (0.26, 0.40), (0.09, 0.46), (0.07, 0.82)], 10)
    ugello(0, 0, 0.90, 0.025, 0.8)
    acqua(1.62, 0.40)
    zampillo(0, 0, 0.90, 0.7, 0.35)


@fontana
def fontana_maglie_fitto_verde():
    """vaschetta tonda bianca sull'aiuola, con due dadi di pietra sul bordo a nord"""
    f = Tondo(24)
    vasca(f, 1.42, 1.18, 0.45, "liscia", "pietra_bianca", "fondo_verde")
    for a in (58, 122):
        blocco("bianca_piana", 1.42 * math.cos(math.radians(a)), 1.42 * math.sin(math.radians(a)), -0.4, 0.42, 0.42, 1.0, a, 0.02)
        arco(1.20 * math.cos(math.radians(a)), 1.20 * math.sin(math.radians(a)), 0.52, 0.72 * math.cos(math.radians(a)), 0.72 * math.sin(math.radians(a)), 0.33, 0.04)
    acqua(1.18, 0.33)


@fontana
def fontana_maglie_einaudi():
    """vaschetta tonda in un disco di siepe, spostata verso sud"""
    f, s = Tondo(24), Tondo(36, 0.1, 1.0)
    muretto("pietra_piana", s, 3.95, 4.08, 0.14, 0, 360)
    # la siepe riempie il disco lasciando fuori la vasca: anello fra i due giri (stesso numero di punti)
    fuori, dentro, r = Tondo(36, 0.1, 1.0), Tondo(36), random.Random(14)
    file = [[(x, y, z + (r.uniform(-.04, .04) if z > 0.1 else 0)) for x, y in g(q)] for g, q, z in
            ((fuori, 3.95, -0.3), (fuori, 3.97, 0.25), (fuori, 3.85, 0.42), (dentro, 2.02, 0.44), (dentro, 1.90, 0.25), (dentro, 1.90, -0.3))]
    rete("siepe", file, True, True, True)
    vasca(f, 1.72, 1.42, 0.52, "toro", "pietra_bianca", "fondo_chiaro")
    ugello(0, 0, 0.55, 0.03, 0.08)
    acqua(1.42, 0.40)
    zampillo(0, 0, 0.55, 0.8, 0.35)


@fontana
def fontana_lecce_realino():
    """vasca tonda sotto le palme"""
    f = Tondo(32)
    vasca(f, 2.52, 2.12, 0.55, "toro", "pietra", "fondo_verde")
    sassi(lambda r: (r.gauss(0, .32), r.gauss(0, .32)), 8, 0.34, 16, z=0.08)
    ugello(0, 0, 0.75, 0.025, 0.1)
    acqua(2.12, 0.42)
    zampillo(0, 0, 0.75, 0.8, 0.4)


@fontana
def fontana_lecce_calasso():
    """disco d'erba con in mezzo una vasca tonda dal bordo largo e una mezzaluna di fiori"""
    f = Tondo(40)
    profilo("pietra_bianca", f, [(4.32, -0.45), (4.32, 0.14), (4.18, 0.14), (4.18, 0.10)])
    profilo("prato", f, [(4.18, 0.10), (2.4, 0.14)])
    vasca(f, 2.50, 1.80, 0.45, "liscia", "pietra_bianca", "fondo_scuro", z0=0.05)
    siepe(f, 3.3, 3.95, 0.34, 198, 282, "fiori")
    tornito("cemento", 0, 0, [(0.30, 0.06), (0.30, 0.38), (0.12, 0.42)], 12)
    ugello(0, 0, 0.55, 0.03, 0.4)
    acqua(1.80, 0.33)
    zampillo(0, 0, 0.55, 1.3, 0.45)


@fontana
def fontana_copertino_castello():
    """vasca di nove metri dal fondo celeste in mezzo a uno spiazzo tondo"""
    f = Tondo(48)
    profilo("pietra_bianca", f, [(7.5, -0.45), (7.5, 0.11), (7.28, 0.11)])
    profilo("cemento", f, [(7.28, 0.11), (4.55, 0.11)])
    vasca(f, 4.6, 3.95, 0.55, "liscia", "pietra_bianca", "fondo_azzurro", zf=0.13, z0=0.05)
    for k in range(8):
        a = TAU * k / 8
        ugello(1.5 * math.cos(a), 1.5 * math.sin(a), 0.46, 0.025, 0.12)
        zampillo(1.5 * math.cos(a), 1.5 * math.sin(a), 0.46, 0.9, 0.35)
    ugello(0, 0, 0.5, 0.05, 0.12)
    acqua(3.95, 0.40)
    zampillo(0, 0, 0.5, 2.2, 0.6)


@fontana
def fontana_copertino_piazza():
    """i getti a terra di piazza Castello: sedici tombini tondi d'acciaio a filo del lastricato, quattro per quattro, ognuno con tre feritoie ad arco
    e la bocca del getto; l'acqua resta un velo sulla pietra"""
    for i in range(4):
        for j in range(4):
            x, y = gira([((i - 1.5) * 1.249, (j - 1.5) * -1.56)], 207.4)[0]
            tornito("acciaio", x, y, [(0.128, -0.02), (0.128, 0.018), (0.124, 0.024)], 20, False)
            for r in (.045, .068, .091):                                  # le feritoie: archi scuri da una parte sola
                v = [gira([((r + d) * math.cos(math.radians(a)), (r + d) * math.sin(math.radians(a)))], 27.4)[0] for d in (.007, -.007) for a in range(110, 251, 28)]
                facce("ferro_nero", [(x + a, y + b, .0255) for a, b in v], [(k, k + 1, 7 + k, 6 + k) for k in range(5)])
            a, b = gira([(.045, 0)], 27.4)[0]
            tornito("metallo", x + a, y + b, [(.034, .020), (.034, .030), (.026, .033)], 10, False)
            zampillo(x + a, y + b, 0.033, 1.15 if 0 < i < 3 and 0 < j < 3 else 0.85, 0.22)
            W["lampade"].append((x + a, -(y + b), 0.040, 0.16))
    W["fondo"] = 0.04
    velo_ = infittisci([(-2.6, -3.1), (2.6, -3.1), (2.6, 3.1), (-2.6, 3.1)], 9, 3)
    r = random.Random(4)
    acqua(2.6, 0.012, gira([(x * k, y * k) for x, y in velo_ for k in (r.uniform(.93, 1.05),)], 27.4), True)
    for i in (-1, 1):
        for j in (-1, 1):
            faro(*gira([(i * 1.25, j * 1.55)], 27.4)[0], 1.5)


@fontana
def fontana_nardo_settembre():
    """la fontana della villa con la capasa: vaschetta tonda chiara, il dado di pietra di Apricena con sopra la giara di terracotta, un giro di
    corteccia e fiori e la ringhierina nera ad archetti"""
    f = Tondo(36)
    muro = [(2.48, -0.45), (2.48, 0.13), (2.45, 0.15), (2.12, 0.15), (2.10, 0.13), (2.10, 0.06)]
    profilo("pietra", f, muro)
    profilo("corteccia", f, [(2.12, 0.10), (1.30, 0.16)])
    vasca(f, 1.36, 1.16, 0.42, "liscia", "crema", "crema", zf=0.12, z0=0.05)
    r = random.Random(2022)
    for k in range(34):                                                   # cespuglietti, e fra uno e l'altro mazzetti di fiori rossi e viola
        fiore = k % 5 in (1, 3)
        a, d, g = TAU * (k + r.uniform(-.3, .3)) / 34, r.uniform(1.55, 1.95), r.uniform(.13, .16) if fiore else r.uniform(.14, .21)
        x, y, h = d * math.cos(a), d * math.sin(a), g * (.6 if fiore else r.uniform(1.1, 1.7))
        palla("argento", x, y, .13 + g * .5, g, g, h, k, .25, 2, False)
        for j in range(9 if fiore else 0):
            t, q = TAU * j / 8, 0.0 if j == 8 else r.uniform(.45, .85)
            palla("rossi" if k % 5 == 1 else "viola", x + g * q * math.cos(t), y + g * q * math.sin(t), .14 + g * .5 + h * math.sqrt(1 - q * q), .042, .042, .028, k + j, .15, 1, False)
    blocco("crema", 0, 0, 0.10, 0.54, 0.54, 0.92, 12)
    blocco("crema", 0, 0, 1.02, 0.56, 0.56, 0.03, 12)
    tornito("terracotta", 0, 0, [(0.115, 1.05), (0.125, 1.09), (0.17, 1.22), (0.215, 1.40), (0.225, 1.52), (0.20, 1.63), (0.14, 1.70), (0.115, 1.73)], 18, True, False)
    tornito("terracotta", 0, 0, [(0.115, 1.73), (0.115, 1.76), (0.145, 1.775), (0.145, 1.80)], 18, False)
    tornito("metallo", 0, 0, [(0.150, 1.80), (0.150, 1.825)], 14, False)
    for s in (-1, 1):                                                     # le due anse
        p = gira([(s * .195, 0), (s * .235, 0), (s * .215, 0), (s * .135, 0)], 12)
        tubo("terracotta", [(*q, z) for q, z in zip(p, (1.58, 1.64, 1.71, 1.75))], 0.016, 6)
    n, R, z = 40, 2.95, 0.02                                              # ringhiera: un archetto ogni 24 centimetri
    g = [(R * math.cos(TAU * k / n), R * math.sin(TAU * k / n)) for k in range(n)]
    for k in range(n):
        p, q = g[k], g[(k + 1) % n]
        for v0, v1, ua, ub in ((p, q, k, k + 1), (q, p, k + 1, k)):
            facce("ringhiera_nera", [(*v0, z), (*v1, z), (*v1, z + .82), (*v0, z + .82)], [(0, 1, 2, 3)], False, [(ua, 0), (ub, 0), (ub, 1), (ua, 1)])
        if k % 5 == 0:
            blocco("ferro_nero", p[0], p[1], -0.2, .04, .04, 1.05, 360 * k / n)
    tubo("ferro_nero", [(*q, z + .81) for q in g + g[:1]], 0.018, 5, False)
    acqua(1.16, 0.31)
    faro(0.8, 0.3, 0.8)


@fontana
def fontana_nardo_villa():
    """laghetto a fagiolo sotto gli alberi, orlato di sassi"""
    p = infittisci(CONTORNI["fontana_nardo_villa"], 0.7, 1)
    f = Giro(p)
    vasca(f, 0.12, -0.16, 0.30, "liscia", "roccia", "fondo_scuro")
    q = f(0.02)
    for k in range(0, len(q), 2):
        r = random.Random(k)
        palla("roccia", q[k][0], q[k][1], 0.20, 0.34 * r.uniform(.8, 1.2), 0.30 * r.uniform(.8, 1.2), 0.24 * r.uniform(.8, 1.3), k, 0.18, 1, False)
    sassi(lambda r: (0.1 + r.gauss(0, .25), 1.6 + r.gauss(0, .25)), 6, 0.36, 33, z=0.08)
    ugello(0.1, 1.6, 0.62, 0.025, 0.1)
    acqua(2.2, 0.22, f(-0.17))
    zampillo(0.1, 1.6, 0.62, 0.7, 0.35)


@fontana
def fontana_nardo_diaz():
    """un guscio di cemento a stella rivestito di mosaico: la cupola in mezzo e sei zampe che scavalcano la vasca e scendono fuori, ognuna nella
    sua vaschetta a ventaglio; un getto in ogni spicchio"""
    f, zampe = Tondo(90), [28 + 60 * k for k in range(6)]
    # vasca tonda col bordo largo e bombato
    profilo("intonaco", f, [(5.04, -0.9), (5.04, 0.57)])
    profilo("pietra", f, [(5.04, 0.57), (5.15, 0.575), (5.205, 0.62), (5.19, 0.69), (5.12, 0.74), (5.00, 0.755)], True)
    profilo("pietra", f, [(5.00, 0.755), (4.70, 0.755), (4.65, 0.73), (4.65, 0.60)])
    profilo("intonaco", f, [(4.65, 0.60), (4.65, 0.10)])
    piano("fondo_nardo", f(4.65), 0.10)
    W["fondo"] = 0.10
    gradino(f, 6.24, 6.04, 0.10, "pietra_piana")
    for k, a in enumerate(zampe):
        siepe(f, 5.12, 6.02, 0.74, a + 8, a + 52, "siepe_chiara", k)
        muretto("intonaco", f, 5.96, 6.05, 0.27, a - 8, a + 8)
        piano("cemento", _tratto(f, 5.96, a - 8, a + 8) + _tratto(f, 5.04, a - 8, a + 8)[::-1], 0.07)
        for s in (-1, 1):                                                 # le due sponde della vaschetta, che si aprono verso fuori
            p, q = gira([(5.04, s * 0.48), (5.99, s * 0.82)], a)
            blocco("intonaco", (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, -0.3, math.dist(p, q), 0.08, 0.57, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])))

    # il guscio: quota della pelle e mezza larghezza della zampa (gradi) secondo la distanza dal centro
    def quota(r):
        return 2.20 * (1 - (r / 6.02) ** 3)
    larga = [(2.30, 30.0), (2.33, 25.6), (2.40, 22.0), (2.50, 19.7), (2.65, 17.2), (2.90, 13.2), (3.30, 9.7), (3.80, 7.3), (4.25, 6.0), (4.65, 5.05), (5.00, 4.15), (5.25, 3.6),
             (5.50, 3.0), (5.75, 2.5), (5.98, 2.05)]
    raggi = [(r, 30.0) for r in (0.86, 1.15, 1.50, 1.85, 2.12)] + larga
    lungo, prima = {0.0: 0.0}, 0.0                                        # metri veri lungo l'arco: le tessere non si stirano
    for k in range(1, 121):
        r = k * 0.05
        lungo[round(r, 2)] = lungo[round(prima, 2)] + math.hypot(0.05, quota(r) - quota(prima))
        prima = r

    def metri(r):
        k = min(119, int(r / 0.05))
        a, b = lungo[round(k * 0.05, 2)], lungo[round((k + 1) * 0.05, 2)]
        return a + (b - a) * (r / 0.05 - k)

    def tessera(a, r, q):
        """coordinate del mosaico: dritte lungo ogni zampa, e un pezzo diverso del disegno per ognuna."""
        k = zampe.index(a)
        return r * math.sin(math.radians(q)) / 1.40 + k * 23 / 64, metri(r * math.cos(math.radians(q))) / 1.40 + k * 37 / 64
    for a in zampe:
        n, v, sotto, uv = 7, [], [], []
        for r, g in raggi:
            for j in range(n):
                q = g * (2 * j / (n - 1) - 1)
                x, y = r * math.cos(math.radians(a + q)), r * math.sin(math.radians(a + q))
                v.append((x, y, quota(r)))
                sotto.append((x, y, quota(r) - 0.30))
                uv.append(tessera(a, r, q))
        giro = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(len(raggi) - 1) for j in range(n - 1)]
        facce("mosaico", v, giro, True, uv)
        facce("intonaco", sotto, [g[::-1] for g in giro], True)
    # i faretti a led: uno ai piedi di ogni zampa, puntato in su lungo il mosaico; uno piccolo sul bordo interno della vasca, verso la cupola
    for a in zampe:
        def sopra(r, alto):                                               # punto della zampa, sollevato dalle tessere
            i = math.atan(3 * 2.20 * r * r / 6.02 ** 3)
            return (*gira([(r + alto * math.sin(i), 0)], a)[0], quota(r) + alto * math.cos(i))
        p = sopra(5.78, 0.10)
        faretto(*p, a + 180, 46, 0.055, 0.20, sopra(5.71, 0.012))
        tubo("ferro_nero", [p, sopra(5.90, 0.05), (*gira([(5.93, 0.12)], a)[0], quota(5.93) + 0.03), (*gira([(5.93, 0.30)], a)[0], 0.085), (*gira([(5.70, 0.42)], a)[0], 0.085)], 0.011, 5, False)
        # di notte il mosaico si schiarisce, tanto ai piedi e sempre meno verso la cupola: stesse coordinate delle tessere, un dito più su
        for r, g, l in ((5.62, 2.2, .55), (5.40, 2.5, 1.0), (5.05, 3.3, 1.0), (4.65, 4.2, .88), (4.25, 5.1, .72), (3.80, 6.3, .56), (3.30, 8.5, .40), (2.90, 11.8, .27), (2.50, 17.5, .15), (2.05, 25.0, .06), (1.60, 29.0, 0)):
            for j, k in ((-1, .45), (-.5, .85), (0, 1), (.5, .85), (1, .45)):
                q = math.radians(g * j)
                x, y = r * math.cos(math.radians(a) + q), r * math.sin(math.radians(a) + q)
                W["acceso"].append((x, -y, quota(r) + 0.025, *tessera(a, r, g * j), l * k))
        x, y = gira([(4.62, 0.62)], a)[0]
        faretto(x, y, 0.60, a + 180, 28, 0.035, 0.09, (*gira([(4.65, 0.62)], a)[0], 0.58))
    # la costola liscia lungo ogni bordo: dal piede di una zampa su fino alla cupola e giù al piede di quella accanto
    for a in zampe:
        bordo = [(r, a + g) for r, g in larga[::-1]] + [(r, a + 60 - g) for r, g in larga[1:]]
        p = [(r * math.cos(math.radians(t)), r * math.sin(math.radians(t))) for r, t in bordo]
        dentro = []
        for i, q in enumerate(p):
            c, d = p[max(0, i - 1)], p[min(len(p) - 1, i + 1)]
            u = _unita(d[0] - c[0], d[1] - c[1])
            dentro.append((q[0] - u[1] * 0.06, q[1] + u[0] * 0.06))
        z = [quota(r) for r, _ in bordo]
        rete("intonaco", [[(*q, h + d) for q, h in zip(l, z)] for l, d in ((p, -0.30), (p, 0.035), (dentro, 0.035), (dentro, -0.02))], False)
    # in cima il catino tondo col suo ugello
    c = Tondo(28)
    z = quota(0.86)
    profilo("intonaco", c, [(0.90, z - 0.03), (0.90, z + 0.035), (0.80, z + 0.035), (0.76, z - 0.10), (0.62, z - 0.20)])
    piano("mosaico", c(0.62), z - 0.20)
    piano("intonaco", c(0.88), quota(0.86) - 0.30, True)
    ugello(0, 0, z - 0.04, 0.035, z - 0.20)
    for a in zampe:
        x, y = 3.55 * math.cos(math.radians(a + 30)), 3.55 * math.sin(math.radians(a + 30))
        tornito("cono", x, y, [(0.13, 0.10), (0.12, 0.42), (0.045, 0.66)], 10, False)
        ugello(x, y, 0.72, 0.022, 0.62)
        zampillo(x, y, 0.72, 1.15, 0.13)
        faro(x, y, 1.3)
        u, v = gira([(0.13, 0)], a + 30 + 90)[0]                          # il faretto agganciato all'ugello, puntato sullo zampillo
        faretto(x + u, y + v, 0.52, a + 30 - 90, 74, 0.032, 0.11, (x + u * .4, y + v * .4, 0.54))
    W["coloreFari"] = (0.80, 0.68, 1.0)                                   # i vetri dei led si vedono violetti nella foto
    W["accesoTex"], W["accesoFile"] = "props/fontane_mosaico", 11
    W["luce"] = [(0.0, 0.0, 1.0, 9.0)]                                    # il chiarore sotto il guscio
    acqua(4.65, 0.46)


@fontana
def fontana_galatone_itria():
    """vasca bianca modanata su tre gradoni tondi, coi quattro pilastrini; in mezzo un tronco di piramide con le teste di leone regge la coppa larga, e
    una corona di getti ci spruzza dentro"""
    f = Tondo(48)
    for k, r in enumerate((5.60, 5.12, 4.64)):
        z = 0.15 * (k + 1)
        profilo("cemento_scuro", f, [(r, -0.5 if k == 0 else z - 0.15), (r, z - 0.02), (r - 0.02, z), (4.62 - 0.48 * k if k < 2 else 4.0, z)])
    m = "intonaco"
    profilo(m, f, [(4.10, 0.45), (4.10, 0.60), (4.02, 0.64), (3.98, 0.70)])
    profilo(m, f, [(3.98, 0.70), (3.94, 0.80), (3.95, 0.92), (4.02, 1.00)], True)
    profilo(m, f, [(4.02, 1.00), (4.12, 1.03), (4.14, 1.10), (4.12, 1.18), (4.06, 1.20)], True)
    profilo(m, f, [(4.06, 1.20), (3.45, 1.20), (3.42, 1.17), (3.42, 1.04)])
    profilo("celeste", f, [(3.42, 1.04), (3.42, 0.50)])
    piano("celeste", f(3.42), 0.50)
    W["fondo"] = 0.50
    for k in range(4):
        x, y = gira([(3.86, 0)], 45 + 90 * k)[0]
        blocco(m, x, y, 0.45, 0.66, 0.58, 0.78, 45 + 90 * k)
        blocco(m, x, y, 1.23, 0.74, 0.66, 0.06, 45 + 90 * k)
    blocco("celeste", 0, 0, 0.50, 1.18, 1.18, 0.70)
    blocco("crema", 0, 0, 1.20, 1.06, 1.06, 0.78, 0, 0.13)
    for k in range(4):
        maschera("pietra_piana", 0.465, 0, 1.62, 90 * k, 0.21)
        a = math.radians(90 * k)
        arco(0.63 * math.cos(a), 0.63 * math.sin(a), 1.52, 1.25 * math.cos(a), 1.25 * math.sin(a), 0.98, 0.02)
    c = Tondo(36)
    profilo("crema", c, [(0.36, 1.97), (0.54, 1.98), (0.62, 2.02), (0.98, 2.22), (1.10, 2.32), (1.13, 2.39)], True)
    profilo("celeste", c, [(1.13, 2.39), (1.20, 2.41), (1.20, 2.45), (1.08, 2.45), (0.98, 2.34), (0.45, 2.22)])
    piano("celeste", c(0.45), 2.22)
    W["specchi"].append((0, 0, 2.425, 1.05))
    for k in range(12):                                                   # dal labbro l'acqua cade a fili, non a velo: si vedono i leoni
        a = TAU * (k + 0.5) / 12
        arco(1.21 * math.cos(a), 1.21 * math.sin(a), 2.43, 1.27 * math.cos(a), 1.27 * math.sin(a), 0.98, 0.01)
    for k in range(10):
        a = TAU * k / 10 + 0.31
        x, y = math.cos(a), math.sin(a)
        tornito("celeste", 2.15 * x, 2.15 * y, [(0.03, 0.50), (0.03, 1.06)], 6, False)
        ugello(2.15 * x, 2.15 * y, 1.16, 0.018, 1.04)
        arco(2.15 * x, 2.15 * y, 1.16, 0.65 * x, 0.65 * y, 2.45, 2.0)
    acqua(3.42, 0.98)
    faro(0, 1.8, 1.5)
    faro(0, -1.8, 1.5)


@fontana
def fontana_gallipoli_roma():
    """vasca tonda all'ombra del grattacielo"""
    f = Tondo(28)
    gradino(f, 2.35, 1.85, 0.12, "cemento")
    vasca(f, 1.92, 1.60, 0.58, "lastra", "pietra_bianca", "fondo_azzurro", zf=0.14, z0=0.05)
    coppa(0.55, 1.15, 0.14, "pietra_bianca", 0.11, 18)
    ugello(0, 0, 1.23, 0.02, 1.05)
    acqua(1.60, 0.44)
    velo(1.15, 0.55, 0.44)
    zampillo(0, 0, 1.23, 0.45, 0.25)


@fontana
def fontana_gallipoli_rotonda():
    """la fontana di pietra della rotatoria, dalla foto di notte: vasca bassa di lastre lisce, due gradoni tondi, il tamburo scolpito a foglie
    d'acanto e in cima un blocco a scalini. Acqua ferma, niente getti; attorno i fari a terra e il cordolo a blocchi gialli e neri"""
    from genera_texture_fontane import onda_acanto
    f = Tondo(54)
    for k in range(27):                                                   # le altezze sono dalla cima dell'isola, 12 cm sopra la strada
        a = 360 / 27 * k
        anello("nero" if k % 2 else "giallo", f, [(4.68, -0.3), (4.68, 0.03), (4.65, 0.055), (4.40, 0.055), (4.38, 0.0)], a, a + 360 / 27, 0, False, k)
    profilo("cemento", f, [(4.39, 0.035), (3.90, 0.035)])
    profilo("bianca_piana", f, [(3.95, -0.4), (3.95, 0.07), (3.93, 0.08)])
    for k in range(18):                                                   # lastre alte una spanna e mezza
        a = 20 * k
        anello("lastre_marmo", f, [(3.93, 0.06), (3.93, 0.425), (3.91, 0.44), (3.29, 0.44), (3.27, 0.425), (3.27, 0.10)], a, a + 20, 0, False, k)
    piano("fondo_scuro", f(3.28), 0.10)
    W["fondo"] = 0.10
    for R, z0, z1 in ((2.76, 0.09, 0.75), (2.25, 0.74, 1.05)):            # i due gradoni, col toro sottile sull'orlo
        profilo("pietra_piana", f, [(R - .05, z0), (R - .05, z1 - .10)])
        profilo("pietra_piana", f, [(R - .05, z1 - .10), (R, z1 - .075), (R, z1 - .02), (R - .02, z1)], True)
        profilo("pietra_piana", f, [(R - .02, z1), (R - .75, z1)])
    profilo("pietra_piana", f, [(1.62, 1.04), (1.62, 1.16), (1.40, 1.16)])
    n, zb, h = 9 * 14, 1.155, 0.785                                       # nove foglie: ogni punto sporge quanto la sua piega
    file = []
    for i in range(10):
        t, giro = i / 9, []
        for k in range(n):
            piega, cavo = onda_acanto(k % 14 / 14 - 0.5, t)
            q = 1.42 + 0.10 * float(piega) - 0.06 * float(cavo) + 0.05 * t ** 3
            giro.append((q * math.cos(TAU * k / n), q * math.sin(TAU * k / n), zb + h * t))
        file.append(giro)
    primo = len(_pezzo("acanto")["uv"])
    rete("acanto", file, True, True, True)
    D = P["acanto"]                                                       # il disegno sta una volta sola in altezza, quanto è lunga la pelle mossa non conta
    cima = max(v for q in D["uv"][primo:] for _, v in q)
    D["uv"][primo:] = [tuple((u, 0.004 + 0.992 * v / cima) for u, v in q) for q in D["uv"][primo:]]
    _fascia("pietra_piana", Tondo(n)(0.3), [(x, y) for x, y, _ in file[-1]], zb + h, zb + h)
    for lato, z0, z1, entra in ((1.32, 1.94, 2.14, .05), (1.20, 2.14, 2.35, .06), (0.66, 2.35, 2.61, .10)):
        blocco("pietra_piana", 0, 0, z0, lato, lato, z1 - z0, 0, entra)
    for k in range(5):                                                    # cinque fari a terra: ognuno accende la sua chiazza sul muro
        a = 72 * k + 18
        x, y = 4.22 * math.cos(math.radians(a)), 4.22 * math.sin(math.radians(a))
        faretto(x, y, 0.07, a + 180, 38, 0.05, 0.12, (x, y, 0.035))
        W["fari"].append((x * 0.965, -y * 0.965, 0.50))
        for j in range(9):
            t = a + (j - 4) * 5
            for i in range(5):
                z = 0.075 + 0.35 * i / 4
                W["acceso"].append((3.942 * math.cos(math.radians(t)), -3.942 * math.sin(math.radians(t)), z, t / 20, z / 1.4, math.exp(-((t - a) / 9) ** 2) * (0.95 - 0.12 * i)))
        if k < 4:
            W["luce"].append((x * 1.06, -y * 1.06, 0.30, 3.0))
    W["accesoTex"], W["accesoFile"] = "props/fontane_conci", 9
    W["coloreFari"] = (1.0, 0.93, 0.76)
    acqua(3.27, 0.20)


def _fascia(mat, dentro, fuori, zd, zf):
    """striscia fra due contorni di uguale numero di punti, con la texture stesa in piano."""
    n = len(dentro)
    facce(mat, [(*p, zf) for p in fuori] + [(*p, zd) for p in dentro], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])


def _ringhiera(punti, z, alto=0.78, chiusa=False):
    """ringhiera di sbarre dritte lungo una linea: ritaglio dai due lati, corrimano di ferro vero e un pomello a ogni montante."""
    u = 0.0
    if chiusa:
        punti = punti + punti[:1]
    for p, q in zip(punti, punti[1:]):
        v = u + max(1, round(math.dist(p, q) / 0.13)) / 4
        for a, b, ua, ub in ((p, q, u, v), (q, p, v, u)):
            facce("sbarre", [(*a, z), (*b, z), (*b, z + alto), (*a, z + alto)], [(0, 1, 2, 3)], False, [(ua, 0), (ub, 0), (ub, 1), (ua, 1)])
        u = v
    tubo("ferro_nero", [(*q, z + alto - .015) for q in punti], 0.020, 5, not chiusa)
    for x, y in punti[1:-1:2] if len(punti) > 6 else punti:
        blocco("ferro_nero", x, y, z - 0.05, .032, .032, alto + 0.04)
        palla("ferro_nero", x, y, z + alto + 0.025, .034, .034, .034)


def _cicas(x, y, z, r, caso):
    """palmetta bassa: un ciuffo di fronde ad arco."""
    c = random.Random(caso)
    palla("corteccia", x, y, z + 0.06, 0.14, 0.14, 0.16, caso, 0.1)
    for k in range(16):
        a, l = TAU * k / 16 + c.uniform(-.15, .15), r * c.uniform(.8, 1.1)
        su = c.uniform(.55, .95)
        riga = [(l * t, z + 0.18 + l * (su * 1.5 * t - (su + .55) * t * t), w) for t, w in ((0, .03), (.35, .10), (.7, .085), (1.0, .01))]
        v = [(x + d * math.cos(a) - s * w * math.sin(a), y + d * math.sin(a) + s * w * math.cos(a), h) for d, h, w in riga for s in (-1, 1)]
        g = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(3)]
        facce("foglia", v, g + [q[::-1] for q in g])


@fontana
def fontana_gallipoli_carducci():
    """la vasca di piazza Carducci, da due foto da terra: specchio tondo di dieci metri col fondo a cocci di ceramica (un mare di creature), orlo di
    pietra consumata, quattro balconcini che entrano nell'acqua, ringhiera di ferro nero, sul balcone a nord un portichetto con due colonne
    scanalate; un getto solo, alto quattro metri. Attorno le aiuole di terra rossa fra quattro vialetti (le palme le mette Tools/fontane.py)"""
    zp, zo, zw, zf = 0.24, 0.27, 0.205, 0.09                              # lastricato, orlo, acqua, fondo
    quarto = [(0.0, 4.33), (-0.28, 4.34), (-0.50, 4.40), (-0.70, 4.50), (-0.92, 4.62), (-0.95, 4.757)]     # mezzo balcone a nord, da destra a sinistra
    mezzo = [(-x, y) for x, y in quarto[:0:-1]] + quarto
    a0 = math.degrees(math.atan2(4.757, -0.95))
    arco_ = [(4.85 * math.cos(math.radians(a0 + t)), 4.85 * math.sin(math.radians(a0 + t))) for t in [(270 - 2 * a0) * j / 13 for j in range(1, 13)]]
    spicchio = mezzo + arco_
    giro = [q for k in range(4) for q in gira(spicchio, 90 * k)]
    f = Giro(giro)
    acqua_, orlo = f(0), f(0.25)
    facce("cocci", [(*p, zf) for p in acqua_], [tuple(range(len(acqua_)))], False, [(p[0] / 10 + .5, p[1] / 10 + .5) for p in acqua_])
    W["fondo"] = zf
    profilo("fondo_villa", f, [(0.0, zo - 0.05), (0.0, zf + .015), (-0.17, zf + .012)], False, False)            # la fascia turchese sotto l'orlo
    profilo("pietra_piana", f, [(0.26, zp - .02), (0.25, zo - 0.012), (0.235, zo), (0.012, zo), (0.0, zo - 0.012), (0.0, zo - 0.06)], False, False)
    largo = [(6.5 * x / math.hypot(x, y), 6.5 * y / math.hypot(x, y)) for x, y in giro]
    _fascia("basole", orlo, largo, zp, zp)

    for k in range(4):                                                    # nord, ovest, sud, est
        def g(x, y):
            return gira([(x, y)], 90 * k)[0]
        for s in (-1, 1):                                                 # i due pilastrini all'ingresso del balcone
            x, y = g(s * .77, 5.42)
            blocco("pietra_piana", x, y, zp - 0.02, .37, .37, .66, 90 * k, 0.012)
            blocco("pietra_piana", x, y, zp + .64, .35, .35, .035, 90 * k, 0.02)
        _ringhiera([g(*q) for q in ((.70, 5.24), (.65, 4.88), (.22, 4.70), (-.22, 4.70), (-.65, 4.88), (-.70, 5.24))], zp + .02)
        a1 = math.degrees(math.atan2(5.16, -0.96)) + 90 * k
        _ringhiera([(5.22 * math.cos(math.radians(a1 + t)), 5.22 * math.sin(math.radians(a1 + t))) for t in [(180 - 2 * (a1 - 90 * k - 90) - 90) * j / 12 for j in range(13)]], zp + .02)
        # vialetto: in piano fino a sei metri e mezzo, poi scende alla piazza
        corsia = [(6.36, zp - .004), (9.85, 0.085), (11.0, -0.26)]
        for (r0, z0), (r1, z1) in zip(corsia, corsia[1:]):
            facce("basole", [(*g(-1.3, r1), z1), (*g(-1.3, r0), z0), (*g(1.3, r0), z0), (*g(1.3, r1), z1)], [(0, 1, 2, 3)])
        for s in (-1, 1):
            x, y = g(s * 1.36, 8.03)
            blocco("pietra_piana", x, y, -0.4, .14, 3.30, 0.70, 90 * k)
        # aiuola fra questo vialetto e il prossimo: erba ai bordi, in mezzo terra rossa; fuori il cordolo di pietra
        n, righe = 9, ((6.48, .20, "prato"), (7.0, .24, "terra"), (9.1, .25, "prato"), (9.62, .22, None))

        def punto(r, t):
            m = math.degrees(math.asin(1.36 / r))
            a = math.radians(90 + 90 * k + m + (90 - 2 * m) * t)
            return r * math.cos(a), r * math.sin(a)
        for (r0, z0, m), (r1, z1, _) in zip(righe, righe[1:]):
            v = [(*punto(r1, j / n), z1) for j in range(n + 1)] + [(*punto(r0, j / n), z0) for j in range(n + 1)]
            facce(m, v, [(j, j + 1, n + 2 + j, n + 1 + j) for j in range(n)])
        file = [[(*punto(r, j / n), z) for j in range(n + 1)] for r, z in ((9.87, -.45), (9.87, .28), (9.85, .30), (9.62, .30), (9.60, .18))]
        rete("pietra", file, False, True, False)
        # piante basse
        c = random.Random(70 + k)
        for r, t in ((7.1, .16), (7.15, .84)):
            _cicas(*punto(r, t), .22, c.uniform(.55, .7), 10 * k + int(t * 10))
        x, y = punto(8.3, .38 if k % 2 else .62)
        for j in range(4):
            palla("siepe", x + c.uniform(-.28, .28), y + c.uniform(-.28, .28), .55 + .26 * j, .42 - .04 * j, .40 - .04 * j, .36, 100 * k + j, .16, 2)
        for j in range(9):
            a, h = c.uniform(0, TAU), c.uniform(.6, 1.6)
            palla("rossi", x + .44 * math.cos(a), y + .44 * math.sin(a), h, .035, .035, .06, j, .1)

    # il portichetto del balcone a nord
    for s in (-1, 1):
        x = s * .77
        tornito("pietra_piana", x, 5.42, [(.170, .90), (.170, .945), (.152, .965), (.160, .985), (.140, 1.005)], 16, False, False)
        fusto = Tondo(32, x, 5.42)
        profilo("pietra_piana", lambda r, fusto=fusto, x=x: [(x + (a - x) * (1 if i % 2 else .90), 5.42 + (b - 5.42) * (1 if i % 2 else .90)) for i, (a, b) in enumerate(fusto(r))],
                [(.140, 1.0), (.140, 1.6), (.122, 2.68)], False, False)
        tornito("pietra_piana", x, 5.42, [(.122, 2.67), (.142, 2.69), (.142, 2.71), (.128, 2.72), (.165, 2.77), (.165, 2.785)], 16, False, False)
        blocco("pietra_piana", x, 5.42, 2.78, .36, .36, .05)
    t = Giro([(-.95, 5.26), (.95, 5.26), (.95, 5.58), (-.95, 5.58)])
    piano("pietra_piana", t(0), 2.83, True)
    profilo("pietra_piana", t, [(0, 2.83), (0, 2.94), (.018, 2.945), (.018, 3.04), (.04, 3.05), (.04, 3.07), (.015, 3.08), (.015, 3.18), (.05, 3.20), (.07, 3.24), (.13, 3.27), (.16, 3.31),
                                (.19, 3.32), (.19, 3.37)], False, False)
    profilo("tegole", t, [(.19, 3.37), (.235, 3.36), (.235, 3.395), (.10, 3.455), (-.14, 3.56)], False, False)
    piano("tegole", t(-.14), 3.56)
    for x, y in ((2.65, 5.95), (3.85, -4.75)):                            # le due panchine di pietra a cavallo dell'aiuola
        a = math.degrees(math.atan2(y, x)) + 90
        blocco("pietra_piana", x, y, .24 + .36, 1.95, .44, .10, a, .008)
        for s in (-1, 1):
            blocco("pietra_piana", x + s * .74 * math.cos(math.radians(a)), y + s * .74 * math.sin(math.radians(a)), .12, .24, .40, .49, a)
    tornito("ottone", 0, 0, [(.045, zf), (.045, zf + .05), (.022, zf + .06), (.022, zf + .17), (.045, zf + .18), (.045, zf + .22), (.014, zf + .24), (.012, zf + .30)], 8, False)
    acqua(4.85, zw, f(-0.004), True)
    zampillo(0, 0, zf + .31, 3.9, 0.55)
    W["pianta"] = [(9.87 * math.cos(TAU * k / 32), 9.87 * math.sin(TAU * k / 32)) for k in range(32)]


@fontana
def fontana_gallipoli_ravenna():
    """vaschetta tonda in un giardino piccolo"""
    f = Tondo(24)
    vasca(f, 1.62, 1.34, 0.50, "toro", "pietra", "fondo_scuro")
    sassi(lambda r: (r.gauss(0, .2), r.gauss(0, .2)), 5, 0.28, 40, z=0.08)
    ugello(0, 0, 0.62, 0.02, 0.1)
    acqua(1.34, 0.38)
    zampillo(0, 0, 0.62, 0.5, 0.28)


@fontana
def fontana_ugento_colonna():
    """vasca tonda alta quasi un metro: zoccolo e labbro di pietra chiara, fascia di pietra bruna, il labbro largo che sporge; dentro una coppa bassa"""
    f = Tondo(30)
    gradino(f, 2.15, 1.6, 0.10, "pietra")
    profilo("pietra", f, [(1.62, 0.05), (1.62, 0.34), (1.57, 0.36)])
    profilo("pietra_bruna", f, [(1.57, 0.36), (1.57, 0.70)])
    profilo("pietra", f, [(1.57, 0.70), (1.66, 0.74), (1.72, 0.80), (1.72, 0.90), (1.70, 0.92), (1.34, 0.92), (1.32, 0.90), (1.32, 0.78)])
    profilo("fondo_verde", f, [(1.32, 0.78), (1.32, 0.25)])
    piano("fondo_verde", f(1.32), 0.25)
    W["fondo"] = 0.25
    coppa(0.60, 1.22, 0.25, "pietra", 0.13, 18)
    ugello(0, 0, 1.30, 0.02, 1.05)
    acqua(1.32, 0.80)
    velo(1.22, 0.60, 0.80)
    zampillo(0, 0, 1.30, 0.35, 0.2)


@fontana
def fontana_casarano_friuli():
    """vasca bianca a gradini in uno spiazzo tondo, con due siepi curve"""
    f = Tondo(36)
    profilo("cemento", f, [(4.4, -0.45), (4.4, 0.10), (2.55, 0.10)])
    vasca(f, 2.60, 2.18, 0.48, "liscia", "pietra_bianca", "fondo_chiaro", zf=0.12, z0=0.05)
    profilo("bianca_piana", f, [(1.45, 0.10), (1.45, 0.52), (1.40, 0.55), (1.12, 0.55), (1.08, 0.52), (1.08, 0.10)])
    siepe(f, 4.42, 5.9, 0.75, 208, 322, "siepe")
    siepe(f, 4.42, 5.9, 0.75, 2, 56, "siepe", 2)
    coppa(0.58, 0.95, 0.12, "pietra_bianca", 0.13, 18)
    ugello(0, 0, 1.03, 0.025, 0.85)
    acqua(2.18, 0.36)
    velo(0.95, 0.58, 0.36)
    zampillo(0, 0, 1.03, 0.9, 0.35)


@fontana
def fontana_casarano_sandomenico():
    """la fontana ornamentale: vasca lunga dodici metri con gli angoli scavati, bordo bianco, siepe attorno e un anello in mezzo"""
    p = CONTORNI["fontana_casarano_sandomenico"]
    f = Giro(p)
    vasca(f, 0.0, -0.40, 0.58, "lastra", "pietra_bianca", "fondo_azzurro")
    g = 27.0
    q = gira(p, -g)                                                       # raddrizzata: la siepe è un rettangolo, tagliato sulla sagoma della vasca
    x0, x1, y0, y1 = min(a for a, _ in q), max(a for a, _ in q), min(b for _, b in q), max(b for _, b in q)
    for cx, cy, lx, ly in (((x0 + x1) / 2, y1 + .55, x1 - x0 + 2.0, .75), ((x0 + x1) / 2, y0 - .55, x1 - x0 + 2.0, .75),
                           (x0 - .55, (y0 + y1) / 2, .75, y1 - y0 + .30), (x1 + .55, (y0 + y1) / 2, .75, y1 - y0 + .30)):
        r = infittisci([(cx + a * lx / 2, cy + b * ly / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 1.1)
        s = Giro(gira(r, g))
        rr = random.Random(int(cx * 10))
        rete("siepe", [[(x, y, z + (rr.uniform(-.04, .04) if .1 < z < .45 else 0)) for x, y in s(o)] for o, z in ((0, -.35), (.02, .2), (-.02, .40), (-.10, .48))], True, True, True)
        piano("siepe", s(-.10), .48)
    n = Tondo(28)
    profilo("pietra_bianca", n, [(1.78, 0.06), (1.78, 0.56), (1.74, 0.60), (1.52, 0.60), (1.48, 0.56), (1.48, 0.06)])
    for k in range(10):
        a = TAU * k / 10
        ugello(1.0 * math.cos(a), 1.0 * math.sin(a), 0.52, 0.022, 0.08)
        zampillo(1.0 * math.cos(a), 1.0 * math.sin(a), 0.52, 0.6, 0.22)
    ugello(0, 0, 0.55, 0.05, 0.08)
    acqua(5.0, 0.44, f(-0.38))
    zampillo(0, 0, 0.55, 2.4, 0.6)
    for x, y in gira([(-3.6, 0), (3.6, 0)], g):
        ugello(x, y, 0.52, 0.03, 0.08)
        zampillo(x, y, 0.52, 1.0, 0.4)
        faro(x, y, 1.6)
    faro(0, 0, 1.4)


@fontana
def fontana_corsano_liberta():
    """disco d'acqua bassa di dieci metri con una corona di dieci getti, chiuso da una mezzaluna di verde"""
    f = Tondo(48)
    vasca(f, 5.1, 4.65, 0.42, "liscia", "pietra_bianca", "fondo_chiaro", zf=0.10)
    siepe(f, 5.2, 7.42, 0.50, 40, 282, "siepe_scura")
    muretto("pietra_bianca", f, 7.45, 7.60, 0.16, 40, 282)
    tornito("bianca_piana", 0, 0, [(1.35, 0.08), (1.35, 0.34), (1.30, 0.38)], 28, False)
    for k in range(10):
        a = TAU * k / 10 + 0.15
        x, y = math.cos(a), math.sin(a)
        blocco("cemento", 2.5 * x, 2.5 * y, 0.08, 0.34, 0.34, 0.34, math.degrees(a), 0.04)
        ugello(2.5 * x, 2.5 * y, 0.52, 0.025, 0.4)
        arco(2.5 * x, 2.5 * y, 0.52, 1.0 * x, 1.0 * y, 0.38, 0.9)
    ugello(0, 0, 0.48, 0.05, 0.36)
    acqua(4.65, 0.30)
    zampillo(0, 0, 0.48, 1.6, 0.5)


@fontana
def fontana_corsano_galilei():
    """vaschetta tonda dal bordo largo"""
    f = Tondo(26)
    vasca(f, 1.75, 1.12, 0.52, "liscia", "pietra_bianca", "fondo_verde")
    tornito("pietra", 0, 0, [(0.22, 0.06), (0.20, 0.35), (0.11, 0.45), (0.13, 0.78), (0.17, 0.82)], 12)
    ugello(0, 0, 0.90, 0.02, 0.8)
    acqua(1.12, 0.40)
    zampillo(0, 0, 0.90, 0.45, 0.28)


@fontana
def fontana_tricase_cappuccini():
    """vasca tonda in un giro di verde largo due metri, in mezzo una scultura di pietra da cui scende l'acqua"""
    f = Tondo(44)
    profilo("pietra_bianca", f, [(6.45, -0.45), (6.45, 0.12), (6.33, 0.12), (6.33, 0.06)])
    siepe(f, 4.12, 6.32, 0.30, mat="siepe")
    vasca(f, 4.1, 3.45, 0.55, "toro", "pietra_bianca", "fondo_verde", zf=0.10)
    # tre lastre di pietra che si appoggiano: la forma vera non si legge dall'alto
    blocco("pietra_piana", 0, 0, 0.08, 1.5, 1.1, 0.42, 20, 0.05)
    for a, x, h in ((20, -.30, 1.75), (140, .22, 1.40), (260, .10, 1.15)):
        px, py = gira([(x, 0.12)], a)[0]
        blocco("pietra_piana", px, py, 0.48, 0.82, 0.24, h, a, 0.07)
    for k in range(8):
        a = TAU * k / 8 + .2
        ugello(1.9 * math.cos(a), 1.9 * math.sin(a), 0.50, 0.025, 0.1)
        zampillo(1.9 * math.cos(a), 1.9 * math.sin(a), 0.50, 0.55, 0.25)
    for a in (20, 140, 260):
        x, y = gira([(0.35, 0)], a)[0]
        arco(x, y, 1.55, x * 3.0, y * 3.0, 0.43, 0.06)
    acqua(3.45, 0.43)


@fontana
def fontana_leuca_basilica():
    """quadrato d'acqua a filo del sagrato: cornice scura, lastre bagnate e i getti che escono da terra"""
    q = Giro(gira([(-2.8, -2.8), (2.8, -2.8), (2.8, 2.8), (-2.8, 2.8)], -6.5))
    profilo("cemento", q, [(0.0, -1.2), (0.0, 0.16), (-0.16, 0.16), (-0.16, 0.12)], False, False)
    piano("bianca_piana", q(-0.16), 0.12)
    W["fondo"] = 0.12
    for k in range(9):
        x, y = gira([((k % 3 - 1) * 1.35, (k // 3 - 1) * 1.35)], -6.5)[0]
        tornito("metallo", x, y, [(0.09, 0.115), (0.09, 0.135)], 10, False)
        zampillo(x, y, 0.135, 0.9 if k != 4 else 1.6, 0.25)
    acqua(2.6, 0.128, q(-0.17))


@fontana
def fontana_leuca_scalinata():
    """la fontanina dell'Acquedotto su un dado di pietra, in un anello di conci bianchi alti un palmo"""
    f = Tondo(40)
    r = random.Random(50)
    for k in range(14):
        a = 360 / 14 * k
        h = 0.24 + r.uniform(-.02, .02)
        anello("bianca_piana", f, [(1.45, -0.4), (1.46, h * .55), (1.40, h * .92), (1.28, h), (1.16, h * .92), (1.12, h * .55), (1.12, -0.4)],
               round(a / 9) * 9 + 0.0, round((a + 360 / 14) / 9) * 9 - 0.0, 0.012, True, k)
    profilo("cemento", f, [(1.13, 0.05), (0.2, 0.05)])
    blocco("bianca_piana", 0, 0.04, -0.3, 0.62, 0.78, 0.48, 0, 0.03)
    fontanina_ghisa(0, 0.12, 0.18)


@fontana
def fontana_leuca_giardino():
    """la fontanina dell'Acquedotto a terra, dentro un anello di blocchi di pietra bianca col dorso tondo, alti venti centimetri"""
    r = random.Random(51)
    n = 18
    for k in range(n):
        a, h = 360 / n * k, 0.20 + r.uniform(-.018, .018)
        f = Tondo(360)
        d = r.uniform(-.012, .012)
        p = [[(x + r.uniform(-.006, .006), y + r.uniform(-.006, .006), z) for x, y in (f(R + d)[round(a + 1 + t * (360 / n - 2)) % 360] for t in (0, .5, 1))]
             for R, z in ((1.37, -.35), (1.385, h * .45), (1.36, h * .80), (1.30, h * .97), (1.24, h), (1.185, h * .92), (1.155, h * .6), (1.155, -.35))]
        m = "bianca_calda" if k % 5 in (1, 3) else "bianca_piana"
        rete(m, p, False, True, True)
        facce(m, [q[0] for q in p], [tuple(range(len(p)))])
        facce(m, [q[-1] for q in p], [tuple(range(len(p)))[::-1]])
    c = Tondo(36)
    piano("chianche", c(1.18), 0.045)
    _fascia("chianche", c(1.34), [(x * k, y * k) for x, y in c(2.35) for k in (r.uniform(.96, 1.05),)], 0.045, 0.03)
    W["fondo"] = 0.045
    fontanina_ghisa(0, 0, 0.045, 240)


@fontana
def fontana_sancataldo():
    """vasca quadrata di pietra bianca, storta di 18 gradi, in un'aiuola tonda di terra"""
    f = Tondo(36)
    profilo("pietra_piana", f, [(4.1, -0.45), (4.1, 0.12), (3.98, 0.12), (3.98, 0.08)])
    profilo("terra", f, [(3.98, 0.08), (1.4, 0.10)])
    q = Giro(gira([(-1.62, -1.62), (1.62, -1.62), (1.62, 1.62), (-1.62, 1.62)], -18))
    vasca(q, 0.0, -0.45, 0.55, "liscia", "pietra_bianca", "fondo_chiaro", zf=0.12, z0=0.0)
    blocco("cemento", 0, 0, 0.1, 0.50, 0.50, 0.75, -18, 0.05)
    ugello(0, 0, 0.93, 0.03, 0.8)
    acqua(1.15, 0.42, q(-0.46))
    zampillo(0, 0, 0.93, 0.6, 0.35)


@fontana
def fontana_aradeo_cascata():
    """la cascatella del parco: vasca alta a nord, l'acqua scende da un orlo curvo nella vasca a mezzaluna e per due salti nel canale a sud"""
    p = CONTORNI["fontana_aradeo_cascata"]

    def livello(punti, alto, zf, zacqua, r, mat="roccia"):
        f = Giro(infittisci(punti, 1.4))
        vasca(f, 0.14, -0.16, alto, "liscia", mat, "fondo_scuro", zf=zf)
        W["altre"].append({"raggio": r, "acqua": zacqua, "specchio": [(x, -y) for x, y in f(-0.17)]})
        return f
    alta = [p[i] for i in range(9, 24)]
    mezza = [(p[i][0], p[i][1]) for i in (4, 5, 6, 7, 8)] + [(-3.55, 2.30), (0.95, 1.95)] + [p[i] for i in (24, 25, 26, 27, 28)]
    bassa = [p[i] for i in (29, 30, 31, 32, 33, 0, 1, 2, 3)] + [(1.95, -6.65), (5.05, -4.35)]
    luna = [(-11.05, 5.75), (-11.5, 1.35), (-4.05, -0.75), (-4.05, 2.55), (-4.95, 4.35), (-6.35, 5.60), (-8.15, 5.98)]
    livello(alta, 0.98, 0.45, 0.88, 4.0)
    livello(mezza, 0.66, 0.30, 0.56, 3.2)
    livello(bassa, 0.44, 0.14, 0.33, 3.6)
    livello(luna, 0.48, 0.14, 0.36, 3.6, "bianca_piana")
    for k in range(13):                                                   # l'orlo curvo fra la vasca alta e la mezzaluna
        t = k / 12 * 3.999
        a, b = [(-10.4, 6.05), (-8.1, 6.35), (-6.2, 5.95), (-4.65, 4.60), (-3.75, 2.75)][int(t):int(t) + 2]
        x, y = a[0] + (b[0] - a[0]) * (t % 1), a[1] + (b[1] - a[1]) * (t % 1)
        u = _unita(-7.6 - x, 2.4 - y)
        arco(x, y, 0.96, x + u[0] * .75, y + u[1] * .75, 0.36, 0.02)
    for a, b, z, z1 in (((-3.2, 2.35), (0.6, 2.0), 0.96, 0.56), ((2.1, -6.2), (4.9, -4.2), 0.64, 0.33)):
        for k in range(6):
            t = (k + .5) / 6
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            u = _unita(b[1] - a[1], -(b[0] - a[0]))
            arco(x, y, z, x + u[0] * .7, y + u[1] * .7, z1, 0.02)
    r = random.Random(52)
    for x, y in [(-3.6, 2.4), (0.9, 1.9), (1.9, -6.5), (5.1, -4.2), (-10.9, 6.0), (-3.7, 0.2), (0.4, 8.0), (-6, 10.7), (7.6, -9.0), (3.2, -9.3)]:
        for k in range(3):
            palla("roccia", x + r.uniform(-.4, .4), y + r.uniform(-.4, .4), 0.45, r.uniform(.3, .55), r.uniform(.3, .5), r.uniform(.35, .65), int(x * 100) + k, 0.2, 1, False)
    W["pianta"] = Giro(p)(0.3)
    alta = W["altre"].pop(0)                                              # gli archi vanno con l'acqua della vasca più alta
    W["raggio"], W["acqua"], W["specchio"] = alta["raggio"], alta["acqua"], alta["specchio"]


@fontana
def fontana_aradeo_laghetto():
    """laghetto a rene di sedici metri, muretto basso chiaro, acqua scura e due scogli che spruzzano"""
    f = Giro(infittisci(CONTORNI["fontana_aradeo_laghetto"], 1.3))
    vasca(f, 0.15, -0.18, 0.40, "liscia", "pietra_bianca", "fondo_scuro", zf=0.12)
    for n, (x, y) in enumerate(((-5.6, -0.9), (2.4, 1.2))):
        r = random.Random(n + 7)
        for k in range(6):
            a = TAU * k / 6
            palla("roccia", x + .42 * math.cos(a), y + .42 * math.sin(a), .22, .36 * r.uniform(.8, 1.2), .32 * r.uniform(.8, 1.2), .40 * r.uniform(.8, 1.2), k + 60 * n, .2, 1, False)
        ugello(x, y, .50, .035, .12)
        zampillo(x, y, .50, 1.25, .5)
    W["pianta"] = f(0.2)
    acqua(5.5, 0.28, f(-0.19))


@fontana
def fontana_aradeo_liberta():
    """tre gradoni tondi bianchi filettati di scuro, vasca celeste chiaro, otto zampilli attorno a quello di mezzo"""
    f = Tondo(48)
    gradino(f, 4.65, 3.85, 0.15, "marmo_rosa", sopra="lastre_rosa")
    gradino(f, 3.90, 3.0, 0.32, "pietra_bianca", z0=0.1, sopra="bianca_piana")
    vasca(f, 3.05, 2.65, 0.62, "lastra", "pietra_bianca", "fondo_azzurro", zf=0.18, z0=0.2)
    for k in range(8):
        a = TAU * k / 8
        ugello(1.6 * math.cos(a), 1.6 * math.sin(a), 0.58, 0.022, 0.16)
        zampillo(1.6 * math.cos(a), 1.6 * math.sin(a), 0.58, 0.55, 0.24)
    tornito("bianca_piana", 0, 0, [(0.34, 0.16), (0.34, 0.60), (0.16, 0.66), (0.12, 0.95), (0.20, 1.02)], 14)
    ugello(0, 0, 1.10, 0.03, 1.0)
    acqua(2.65, 0.48)
    zampillo(0, 0, 1.10, 1.3, 0.5)


@fontana
def fontana_frigole_settembre():
    """la fontana all'ingresso di Frigole: vasca a ciambella, bassa e gonfia, col piede che rientra; acqua chiara e un pilastrino tondo in mezzo"""
    f, m = Tondo(44), "crema"
    profilo(m, f, [(2.72, -0.9), (2.72, 0.10)])
    profilo(m, f, [(2.72, 0.10), (2.83, 0.11), (2.92, 0.19), (2.95, 0.30), (2.92, 0.42), (2.83, 0.51), (2.70, 0.545), (2.58, 0.52), (2.52, 0.45), (2.50, 0.36)], True)
    profilo("fondo_menta", f, [(2.50, 0.36), (2.50, 0.10)])
    piano("fondo_menta", f(2.50), 0.10)
    W["fondo"] = 0.10
    tornito(m, 0, 0, [(0.11, 0.08), (0.11, 0.78), (0.135, 0.785), (0.135, 0.85)], 14, False)
    blocco("cemento", -0.55, -0.5, 0.10, 0.12, 0.12, 0.40, 15)
    ugello(0, 0, 0.90, 0.03, 0.85)
    acqua(2.50, 0.41)
    zampillo(0, 0, 0.90, 0.9, 0.4)


@fontana
def fontana_frigole_rododendri():
    """vasca di nove metri dal bordo bianco spesso, acqua verde, un dado di pietra in mezzo"""
    f = Tondo(44)
    vasca(f, 4.85, 4.38, 0.62, "liscia", "pietra_bianca", "fondo_verde", zf=0.10)
    blocco("cemento", 0, 0, 0.08, 1.0, 1.0, 0.92, 0, 0.06)
    tornito("cemento", 0, 0, [(0.30, 1.0), (0.24, 1.08), (0.16, 1.26), (0.24, 1.32)], 12)
    ugello(0, 0, 1.40, 0.03, 1.3)
    acqua(4.38, 0.48)
    zampillo(0, 0, 1.40, 0.9, 0.5)


# ---- Lecce, Villa Comunale

@fontana
def fontana_lecce_villa():
    """la vasca grande della Villa Comunale: tonda a sud, bordo bianco, tessere verdi, la ringhiera a rombi e il getto alto"""
    p = CONTORNI["fontana_lecce_villa"]
    f = Giro(p)
    vasca(f, 0.45, 0.0, 0.48, "liscia", "pietra_bianca", "fondo_villa", zf=0.10, z0=0.2)
    profilo("bianca_piana", f, [(0.95, -0.45), (0.95, 0.30), (0.93, 0.32), (0.44, 0.32)])
    # ringhiera: pannelli traforati fra paletti veri; a nord c'è il padiglione e resta aperto
    q = f(0.86)
    k0 = max(range(len(q)), key=lambda k: q[k][1])
    q = q[k0:] + q[:k0]
    if q[1][1] > 10:                                                      # si parte da un angolo a nord e si gira fino all'altro
        q = q[1:] + q[:1]
    linea = [q[0]]
    for a, b in zip(q, q[1:]):
        k = max(1, round(math.dist(a, b) / 1.55)) if math.dist(a, b) > 2 else 1
        linea += [(a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k) for j in range(1, k + 1)]
    z = 0.32
    u = 0.0
    for a, b in zip(linea, linea[1:]):
        l = math.dist(a, b)
        u1 = u + max(0.5, round(l / 1.55 * 2) / 2)
        for v0, v1, ua, ub in ((a, b, u, u1), (b, a, u1, u)):
            facce("ringhiera", [(*v0, z), (*v1, z), (*v1, z + .95), (*v0, z + .95)], [(0, 1, 2, 3)], False, [(ua, 0), (ub, 0), (ub, 1), (ua, 1)])
        u = u1
    for x, y in linea:
        blocco("ferro_verde", x, y, z - .02, .055, .055, 1.02)
        palla("ferro_verde", x, y, z + 1.04, .045, .045, .045, fine=1)
    tubo("bianca_piana", [(-2.6 + 1.15 * math.cos(TAU * k / 24), 0.6 + 1.15 * math.sin(TAU * k / 24), 0.345) for k in range(25)], 0.035, 6, False)
    for k in range(12):                                                   # l'anello bianco coi getti bassi che piegano in fuori
        x, y = math.cos(TAU * k / 12), math.sin(TAU * k / 12)
        arco(-2.6 + 0.30 * x, 0.6 + 0.30 * y, 0.42, -2.6 + 1.5 * x, 0.6 + 1.5 * y, 0.34, 0.45)
    ugello(-2.6, 0.6, 0.42, 0.06, 0.1)
    acqua(5.0, 0.34, f(-0.01))
    zampillo(-2.6, 0.6, 0.42, 2.6, 0.45)
    faro(-2.6, 0.6, 2.4)


@fontana
def fontana_lecce_villa_getti():
    """la vasca lunga della Villa Comunale coi cinque getti in fila"""
    p = CONTORNI["fontana_lecce_villa_getti"]
    f = Giro(p)
    vasca(f, 0.0, -0.45, 0.48, "liscia", "pietra_bianca", "fondo_villa", zf=0.10)
    a, b = ((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2), ((p[2][0] + p[3][0]) / 2, (p[2][1] + p[3][1]) / 2)
    u = _unita(b[0] - a[0], b[1] - a[1])
    for k in range(5):
        x, y = u[0] * 2.9 * (k - 2), u[1] * 2.9 * (k - 2)
        ugello(x, y, 0.42, 0.045, 0.1)
        zampillo(x, y, 0.42, 1.7, 0.5)
        if k % 2 == 0:
            faro(x, y, 1.8)
    acqua(5.5, 0.34, f(-0.46))


# ---- Lecce, Fontana dell'Armonia

@fontana
def fontana_lecce_armonia():
    """la Fontana dell'Armonia: vasca di marmo rosato, piedistallo bruno coi quattro scudi, il fascio di canne di pietra e in cima la coppia di bronzo"""
    import statue_fontana
    f = Tondo(56)
    profilo("bianca_piana", f, [(7.75, -0.45), (7.75, 0.08), (7.70, 0.10), (4.6, 0.10)])
    # due gradini, la gola, il toro grande e la lastra di cima
    profilo("marmo_rosa", f, [(4.72, 0.05), (4.72, 0.20), (4.69, 0.22), (4.52, 0.22)])
    profilo("marmo_rosa", f, [(4.52, 0.22), (4.52, 0.29), (4.44, 0.31), (4.37, 0.34)])
    profilo("marmo_rosa", f, [(4.37, 0.34), (4.33, 0.38), (4.34, 0.41)], True)
    profilo("marmo_rosa", f, [(4.34, 0.41), (4.42, 0.44), (4.46, 0.52), (4.44, 0.60), (4.36, 0.65)], True)
    profilo("marmo_rosa", f, [(4.36, 0.65), (4.32, 0.655), (4.32, 0.68)])
    profilo("marmo_rosa", f, [(4.32, 0.68), (4.39, 0.685), (4.42, 0.725), (4.39, 0.765), (4.33, 0.78)], True)
    profilo("marmo_rosa", f, [(4.33, 0.78), (3.84, 0.78), (3.80, 0.75), (3.80, 0.60)])
    profilo("fondo_scuro", f, [(3.80, 0.60), (3.80, 0.14)])
    piano("fondo_scuro", f(3.80), 0.14)
    W["fondo"] = 0.14
    b, da = Tondo(40), {m: len(P[m]["v"]) if m in P else 0 for m in ("marmo_bruno", "bronzo")}
    # la corona di lastre a raggi appena sopra l'acqua
    profilo("marmo_bruno", b, [(1.55, 0.12), (1.55, 0.62), (1.51, 0.66)])
    for k in range(30):
        a0, a1 = TAU * k / 30, TAU * (k + 0.90) / 30
        v = [(r * math.cos(a), r * math.sin(a), z) for r, z in ((1.55, 0.665), (1.22, 0.80)) for a in (a0, a1)]
        v += [(x, y, z - 0.10) for x, y, z in v]
        facce("marmo_bruno", v, [(0, 1, 3, 2), (4, 5, 1, 0), (5, 7, 3, 1), (6, 4, 0, 2)])
    profilo("marmo_bruno", b, [(1.53, 0.62), (1.20, 0.77)])
    # piedistallo: toro in basso, corpo che si stringe come una gola, cornice a toro in cima
    profilo("marmo_bruno", b, [(1.24, 0.76), (1.29, 0.80), (1.31, 0.86), (1.28, 0.92), (1.22, 0.94)], True)
    profilo("marmo_bruno", b, [(1.22, 0.94), (1.20, 0.97), (1.10, 1.02), (1.03, 1.14), (0.99, 1.32), (0.98, 1.52), (1.00, 1.62)], True)
    profilo("marmo_bruno", b, [(1.00, 1.62), (1.06, 1.64), (1.10, 1.70), (1.08, 1.76), (1.00, 1.79)], True)
    profilo("marmo_bruno", b, [(1.00, 1.79), (0.94, 1.80), (0.94, 1.86), (0.88, 1.88), (0.88, 1.93)])
    piano("marmo_bruno", b(0.88), 1.93)
    for k in range(4):
        statue_fontana.scudo(facce, math.radians(45 + 90 * k + 8), k % 2 == 0, 1.35)
        statue_fontana.voluta(tubo, math.radians(90 * k + 8))
    for m, k in da.items():                                               # misure lette sulle foto di fronte: tutto il piedistallo è largo 2,2 m in basso
        P[m]["v"][k:] = [(x * 0.84, y * 0.84, z) for x, y, z in P[m]["v"][k:]]
    # le canne: tre giri, più alte verso il mezzo; fino agli zampilli sono brune di calcare
    r = random.Random(1927)
    for quanti, dove, zmin, zmax in ((22, 0.560, 3.95, 4.25), (15, 0.405, 4.32, 4.56), (9, 0.250, 4.54, 4.72)):
        for k in range(quanti):
            a = TAU * (k + (0.5 if quanti == 15 else 0)) / quanti
            z, x, y = r.uniform(zmin, zmax), dove * math.cos(a), dove * math.sin(a)
            if quanti == 22:
                tornito("marmo_bruno", x, y, [(0.066, 1.92), (0.066, 2.46), (0.078, 2.47)], 7, False, False)
                tornito("canne", x, y, [(0.078, 2.47), (0.076, z - 0.03), (0.062, z)], 8, False)
            else:
                tornito("canne", x, y, [(0.078, zmin - 0.9), (0.076, z - 0.03), (0.062, z)], 7, False)
    profilo("canne", Tondo(16), [(0.53, 1.92), (0.50, 3.90)])
    piano("canne", Tondo(16)(0.50), 3.90)
    tornito("canne", 0, 0, [(0.30, 3.88), (0.30, 4.50), (0.28, 4.53)], 14, False)
    # le quattro fasce di bronzo attorno alle canne, e sotto gli spruzzi
    for k in range(4):
        muro = [(0.635, 2.62), (0.675, 2.62), (0.685, 2.67), (0.675, 2.73), (0.635, 2.73)]
        c = [[(q * math.cos(a), q * math.sin(a), z) for a in (math.radians(90 * k + 22 + 7 * j) for j in range(9))] for q, z in muro]
        rete("bronzo", c, False)
        for j in range(1, 9, 2):
            palla("bronzo", *c[2][j], .030, .030, .030)
    for k in range(22):
        a = TAU * k / 22
        x, y = math.cos(a), math.sin(a)
        if k % 2 == 0:
            arco(0.64 * x, 0.64 * y, 2.45, 1.45 * x, 1.45 * y, 0.60, 0.05)
    for materia, v, g in statue_fontana.coppia(4.52):
        facce(materia, v, g, True)
    acqua(3.80, 0.60)
    for k in range(4):
        faro(2.5 * math.cos(TAU * k / 4 + .8), 2.5 * math.sin(TAU * k / 4 + .8), 1.5)
    W["coloreFari"] = (1.0, 0.86, 0.62)


# ------------------------------------------------------------------ uscita

def testo(voci):
    return ";".join(",".join(f"{q:.3f}".rstrip("0").rstrip(".") if abs(q) > 5e-4 else "0" for q in v) for v in voci)


def _involucro(punti):
    """il poligono convesso attorno ai punti, senza i lati più corti di mezzo metro."""
    q = sorted({(round(p[0], 2), round(p[1], 2)) for p in punti})

    def mezzo(q):
        out = []
        for p in q:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    giro, out = mezzo(q) + mezzo(q[::-1]), []
    for p in giro:
        if not out or math.dist(p, out[-1]) > 0.5:
            out.append(p)
    return out if len(out) > 3 else giro


def costruisci(nome, scrivi=True):
    P.clear()
    W.clear()
    W.update(raggio=0.0, acqua=0.0, specchio=[], specchi=[], zampilli=[], archi=[], veli=[], fari=[], lampade=[], acceso=[], luce=[], altre=[])
    nuova_scena()
    FONTANE[nome]()
    tri = 0
    for m, D in P.items():
        tex, tinta, _ = MAT[m]
        mt = materiale(("deco_fnt_" if m in SENZA_URTI else "fnt_") + m, srgb(*tinta))
        if tex:
            mt["tex"], mt["tinta"] = tex, 1
        me = bpy.data.meshes.new(m)
        me.from_pydata(D["v"], [], D["f"])
        uv = me.uv_layers.new(name="UVMap").data
        for p, q, l in zip(me.polygons, D["uv"], D["l"]):
            p.use_smooth = l
            for li, t in zip(p.loop_indices, q):
                uv[li].uv = t
            tri += len(q) - 2
        if m.startswith("ringhiera") or m == "sbarre":
            mt["cutout"] = 1
        me.materials.append(mt)
        ob = bpy.data.objects.new(m, me)
        ob["spigoli"] = 1
        bpy.context.scene.collection.objects.link(ob)
    if scrivi:
        esporta_prop(nome)
        peso = os.path.getsize(os.path.join(RES, "Props", nome + ".json")) // 1024
        print(f"FATTA {nome}: {tri} triangoli, {peso} KB, {len(P)} materiali")
    if nome == "fontanina":
        return None
    punti = [p for D in P.values() for p in D["v"]]
    alti = [p for p in punti if p[2] > 0.17]                              # la pianta: quello che sporge da terra, senza i lastricati a filo
    pianta = W.get("pianta") or _involucro(alti if len(alti) > 2 else punti)
    voce = {"id": nome, "ingombro": round(max(math.hypot(p[0], p[1]) for p in punti), 2), "alto": round(max(p[2] for p in punti), 2), "fondo": round(W.get("fondo", 0.05), 3),
            "pianta": testo([(x, -y) for x, y in pianta]), "acqua": []}
    principale = {"raggio": W["raggio"], "acqua": W["acqua"]}
    for c in ("specchio", "specchi", "zampilli", "archi", "veli", "fari", "lampade", "acceso"):
        if W[c]:
            principale[c] = testo(W[c])
    if W.get("limpida"):
        principale["limpida"] = True
    if W.get("coloreFari"):
        principale["coloreFari"] = testo([W["coloreFari"]])
    if W["acceso"]:
        principale["accesoTex"], principale["accesoFile"] = W["accesoTex"], W["accesoFile"]
    if W.get("luce"):
        principale["luce"] = testo(W["luce"])
    if W["raggio"] > 0:
        voce["acqua"].append(principale)
    voce["acqua"] += [{**a, "specchio": testo(a["specchio"])} for a in W["altre"]]
    return voce


def anteprima(nome, voce, cartella, mezzo, vista=None, notte=False):
    """dall'alto (nord in su, `mezzo` metri per parte) e da terra, con l'acqua ferma a un istante; o solo da un punto scelto (`vista`)."""
    import anteprima_fontana
    from mathutils import Vector
    from monumenti import _prop_libreria
    for m in bpy.data.materials:                                          # le texture, che all'esportazione non servono
        if not m.get("tex"):
            continue
        n, l = m.node_tree.nodes, m.node_tree.links
        im, per = n.new("ShaderNodeTexImage"), n.new("ShaderNodeMix")
        im.image = bpy.data.images.load(os.path.join(RES, "Textures", m["tex"] + ".png"))
        per.data_type, per.blend_type = "RGBA", "MULTIPLY"
        per.inputs[0].default_value = 1
        per.inputs[7].default_value = m.diffuse_color
        l.new(im.outputs["Color"], per.inputs[6])
        l.new(per.outputs[2], n["Principled BSDF"].inputs["Base Color"])
        if m.get("cutout"):
            l.new(im.outputs["Alpha"], n["Principled BSDF"].inputs["Alpha"])
            m.surface_render_method = "DITHERED"
    for a in (voce or {}).get("acqua", []):
        anteprima_fontana.acqua({"ugello": a["acqua"] + .05, "alto": .3, "largo": .3, **a}, notte)
    for forma, x, y, largo, su in ALBERI.get(nome, []):
        ob = bpy.data.objects.new("fontana_albero", bpy.data.meshes.get("anteprima_" + forma) or _prop_libreria(forma))
        ob.location, ob.scale, ob.rotation_euler = (x, y, 0), (largo, largo, su), (0, 0, x * 7 + y)
        bpy.context.scene.collection.objects.link(ob)
    sc = bpy.context.scene
    alto = max((o.matrix_world @ Vector(c)).z for o in sc.objects if o.type == "MESH" and not o.name.startswith("fontana_") for c in o.bound_box)
    raggio = voce["ingombro"] if voce else 0.5
    me = bpy.data.meshes.new("suolo")
    g = raggio * 8 + 10
    me.from_pydata([(-g, -g, .02), (g, -g, .02), (g, g, .02), (-g, g, .02)], [], [(0, 1, 2, 3)])
    me.materials.append(materiale("suolo", srgb(176, 168, 150)))
    sc.collection.objects.link(bpy.data.objects.new("suolo", me))
    sole = bpy.data.objects.new("Sole", bpy.data.lights.new("Sole", "SUN"))
    sole.rotation_euler, sole.data.energy = (math.radians(48), 0, math.radians(25)), 3.6
    sc.collection.objects.link(sole)
    sc.world = bpy.data.worlds.new("Cielo")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (.50, .64, .85, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = .75
    if notte:
        sole.data.energy, sole.data.color = 0.10, (.6, .7, 1)
        sc.world.node_tree.nodes["Background"].inputs[0].default_value = (.03, .045, .09, 1)
        sc.world.node_tree.nodes["Background"].inputs[1].default_value = .8
    sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 8
    sc.view_settings.view_transform = "Standard"
    cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    if vista:
        lontano, lato, occhi, guarda, lente, w, h, *campioni = vista
        cam.location = (lontano * math.cos(math.radians(lato)), lontano * math.sin(math.radians(lato)), occhi)
        cam.rotation_euler = (Vector((0, 0, guarda)) - cam.location).to_track_quat("-Z", "Y").to_euler()
        cam.data.lens = lente
        sc.eevee.taa_render_samples = int(campioni[0]) if campioni else 24
        sc.render.resolution_x, sc.render.resolution_y, sc.render.filepath = int(w), int(h), cartella
        bpy.ops.render.render(write_still=True)
        return
    os.makedirs(cartella, exist_ok=True)

    def scatto(coda, dove, verso, orto=None, lente=32, px=(560, 420)):
        cam.location = dove
        cam.rotation_euler = (0, 0, 0) if orto else (Vector(verso) - Vector(dove)).to_track_quat("-Z", "Y").to_euler()
        cam.data.type = "ORTHO" if orto else "PERSP"
        if orto:
            cam.data.ortho_scale = orto
        cam.data.lens = lente
        sc.render.resolution_x, sc.render.resolution_y = px
        sc.render.filepath = os.path.join(cartella, nome + coda + ".png")
        bpy.ops.render.render(write_still=True)
    if mezzo:
        scatto("_su", (0, 0, 60), None, 2 * mezzo, px=(420, 420))
    d = max(1.9, raggio * 1.15 + alto * 0.9 + 1.0)
    scatto("_terra", (d * .62, -d * .95, max(1.65, raggio * .42 + 0.8) if nome != "fontanina" else 1.45), (0, 0, min(alto * .55, 2.6)))


if __name__ == "__main__":
    arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    cartella = arg[arg.index("--anteprima") + 1] if "--anteprima" in arg else None
    vista = None
    if "--vista" in arg:
        k = arg.index("--vista")
        cartella, vista = os.path.abspath(arg[k + 1]), [float(q) for q in arg[k + 2].split(",")]
        del arg[k:k + 3]
    notte = "notte" in arg
    arg = [a for a in arg if a != "notte"]
    nomi = [a for a in arg if a in FONTANE] or list(FONTANE)
    sbagliati = [a for a in arg if a not in FONTANE and a not in ("--anteprima", cartella)]
    if sbagliati:
        sys.exit("fontane che non ci sono: " + ", ".join(sbagliati))
    dati = json.load(open(SORGENTI, encoding="utf-8"))
    CONTORNI = {v["id"]: [tuple(q) for q in v["contorno"]] for v in dati["fontane"] if v.get("contorno")}
    ALBERI = {v["id"]: v["alberi"] for v in dati["fontane"] if v.get("alberi")}
    MEZZO = {v["id"]: v.get("mezzo", 6) for v in dati["fontane"]}
    uscita = os.path.join(RES, "fontane.json")
    voci = {v["id"]: v for v in json.load(open(uscita, encoding="utf-8"))["fontane"]} if os.path.exists(uscita) else {}
    for nome in nomi:
        voce = costruisci(nome, not cartella)
        if voce:
            voci[nome] = voce
        if cartella:                                                      # così le anteprime si possono lanciare in tante insieme
            anteprima(nome, voce, cartella, MEZZO.get(nome), vista, notte)
    if cartella:
        sys.exit(0)
    ordine = [n for n in FONTANE if n in voci]
    with open(uscita, "w", encoding="utf-8", newline="\n") as f:
        f.write('{"fontane":[\n' + ",\n".join(json.dumps(voci[n], ensure_ascii=False, separators=(",", ":")) for n in ordine) + "\n]}\n")
    print("SCRITTO fontane.json:", len(ordine), "fontane")
