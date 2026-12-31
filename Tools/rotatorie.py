#!/usr/bin/env python3
"""
Rotatorie fra un paese e l'altro -> Resources/Salento/rotatorie.json (coordinate di gioco).

    pip install shapely                      # serve solo a questo script
    python3 Tools/rotatorie.py               # da rilanciare quando cambia strade.json; ripeterlo dà lo stesso risultato
    python3 Tools/rotatorie.py --prova       # elenca tutti gli incroci a raso: ci starebbe una rotatoria? (non scrive niente)

Dopo, nell'ordine: bordi_strade.py, segnali_strade.py, genera_minimappa.py.

Quali incroci lo sono lo dice sorgenti/rotatorie.json: [{x, z: l'incrocio in strade.json (basta entro 30 m), diametro: metri da bordo a
bordo dell'asfalto, vera: dove sta quella vera}]. Le strade in strade.json non cambiano, passano ancora per il centro: è il gioco che le
interrompe a "taglio" metri e ci mette questo. Dentro i paesi le rotatorie sono un'altra cosa (isole.py).

  x, z, raggio         centro e raggio dell'asfalto
  taglio               metri dal centro a cui le strade si fermano; da lì in qua valgono asfalto, isole e corsie scritti qui
  asfalto              contorno di anello e imbocchi svasati (antiorario)
  banchina             lo stesso contorno col metro di terra battuta attorno
  isole                come in isole.py: la rotonda in mezzo (con la corona di pietra) e uno spartitraffico per braccio
  anello               punti della mezzeria, in senso antiorario come gira il traffico
  bracci               [{strada, tipo, larga, x, z: dove la strada si ferma, entra: [x, z, ...] fino all'anello, esce: [x, z, ...] dall'anello}]
                       entra ed esce sono spostate a sinistra della corsia di quanto il traffico tiene la destra; nelle rampe c'è solo una delle due
"""
import json
import math
import os
import sys

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rete_paesi import RES, Paesi  # noqa: E402

QUI = os.path.dirname(os.path.abspath(__file__))
ANELLO = 8.0            # m di carreggiata che gira
CORSIA = 4.2            # m di ogni imbocco, accanto allo spartitraffico
MEZZA_ISOLA = 2.1       # m dall'asse al cordolo dello spartitraffico, verso l'anello
LUNGA_ISOLA = 15.0      # m di spartitraffico
SVASO = 7.0             # m oltre lo spartitraffico, dove la strada torna larga come prima
DIAMETRO = 42.0
STACCO = 48.0           # gradi: due bracci più vicini si pestano i piedi

piatti = lambda v: [round(c, 2) for q in v for c in q]
rot = lambda u, g: (u[0] * math.cos(g) - u[1] * math.sin(g), u[0] * math.sin(g) + u[1] * math.cos(g))


def larga(P, r):
    return 6.0 if r.get("tipo") == "rampa" else 9.0 if r.get("tipo") == "raccordo" else float(P.larga[r["id"]])


def incroci(P):
    """{(x, z): [(voce di strade.json, punti, vertice)]} dei vertici in comune, senza la stessa strada che continua."""
    v = {}
    for r, p in P.pezzi:
        for j, q in enumerate(p):
            v.setdefault((round(q[0], 1), round(q[1], 1)), []).append((r, p, j))
    return {l[0][1][l[0][2]]: l for l in v.values() if len(l) > 1 and not (len(l) == 2 and all(j in (0, len(p) - 1) for _, p, j in l))}


def braccio(p, j, passo, c, m):
    """La linea dal centro fin dove esce dal cerchio di m metri; None se la strada finisce prima."""
    fuori = [c]
    i = j + passo
    while 0 <= i < len(p):
        a, b = fuori[-1], p[i]
        if math.dist(b, c) >= m:
            lo, hi = 0.0, 1.0
            for _ in range(50):
                t = (lo + hi) / 2
                lo, hi = (t, hi) if math.dist((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), c) < m else (lo, t)
            return fuori + [(a[0] + (b[0] - a[0]) * hi, a[1] + (b[1] - a[1]) * hi)]
        fuori.append(b)
        i += passo
    return None


def lungo(l, s, lato=0.0):
    """Punto a s metri lungo la linea, spostato di 'lato' metri a sinistra di chi si allontana."""
    for a, b in zip(l, l[1:]):
        d = math.dist(a, b)
        if s <= d or b is l[-1]:
            u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
            return a[0] + u[0] * s - u[1] * lato, a[1] + u[1] * s + u[0] * lato
        s -= d


def isola(p, kind, bordo):
    p = max(getattr(p, "geoms", [p]), key=lambda g: g.area).simplify(0.04)
    giro = lambda g: piatti(list(g.exterior.coords)[:-1] if g.exterior.is_ccw else list(g.exterior.coords)[:0:-1])
    o = {"kind": kind, "points": giro(p)}
    e = p.buffer(-bordo)
    if not e.is_empty:
        e = max(getattr(e, "geoms", [e]), key=lambda g: g.area)
        if e.area > 6:
            o["erba"] = giro(e.simplify(0.04))
    return o


def rotatoria(P, c, voci, diametro):
    """(voce di rotatorie.json, avvisi)"""
    R, avvisi = diametro / 2, []
    Rc, Ri = R - ANELLO / 2, R - ANELLO
    taglio = R + LUNGA_ISOLA + SVASO
    bracci = []
    for r, p, j in voci:
        for passo in (1, -1):
            if not 0 <= j + passo < len(p):
                continue
            l = braccio(p, j, passo, c, taglio)
            if l is None:
                avvisi.append(f"{r['id']}: la strada finisce a meno di {taglio:.0f} m")
                continue
            b = {"r": r, "l": l, "w": larga(P, r), "rampa": r.get("tipo") == "rampa", "fuori": passo > 0}
            s = [0.0]
            for a, q in zip(p, p[1:]):
                s.append(s[-1] + math.dist(a, q))
            for k in range(0, len(r.get("ponti") or []), 2):
                meta, luce = r["ponti"][k:k + 2]
                salita = min(100.0, min(meta, s[-1] - meta) - luce - 2)
                libero = abs(s[j] - meta) - luce - salita
                if libero < taglio and (meta > s[j]) == (passo > 0):
                    avvisi.append(f"{r['id']}: la salita del ponte comincia a {libero:.0f} m dal centro")
            q = lungo(l, R)
            b["g"] = math.atan2(q[1] - c[1], q[0] - c[0])
            bracci.append(b)
    bracci.sort(key=lambda b: b["g"])
    for a, b in zip(bracci, bracci[1:] + bracci[:1]):
        d = math.degrees((b["g"] - a["g"]) % (2 * math.pi))
        if len(bracci) > 1 and d < STACCO:
            avvisi.append(f"{a['r']['id']} e {b['r']['id']} a {d:.0f} gradi")
    if len(bracci) < 3:
        avvisi.append(f"{len(bracci)} bracci")

    pezzi, sparti, fuori, nodi = [Point(c).buffer(R, 48)], [], [], set()
    cerchio = Point(c).buffer(taglio, 64)
    for b in bracci:
        l, w = b["l"], b["w"]
        L = sum(math.dist(a, q) for a, q in zip(l, l[1:]))
        lane = min(3.0, max(1.2, w * 0.25))                    # VehicleAI.LaneOffset
        if b["rampa"]:
            pezzi.append(LineString(l).buffer(w / 2, cap_style=2))
            meta = [lungo(l, L), lungo(l, L - 10), lungo(l, R + 1)]
            n = (c[0] + math.cos(b["g"]) * Rc, c[1] + math.sin(b["g"]) * Rc)
            b["entra" if not b["fuori"] else "esce"] = meta + [n] if not b["fuori"] else [n] + meta[::-1]
            nodi.add(b["g"])
        else:
            mez = lambda s: MEZZA_ISOLA + CORSIA if s <= R + 1 else w / 2 + (MEZZA_ISOLA + CORSIA - w / 2) * max(0.0, 1 - (s - R - 1) / (LUNGA_ISOLA + 2))
            ss = [R * 0.6] + [R + 1 + i * (L - R - 1) / 12 for i in range(13)]
            pezzi.append(Polygon([lungo(l, s, mez(s)) for s in ss] + [lungo(l, s, -mez(s)) for s in ss[::-1]]).buffer(0))
            si = [R + 0.6 + i * (LUNGA_ISOLA - 0.6) / 10 for i in range(11)]
            m = lambda s: 0.35 + (MEZZA_ISOLA - 0.35) * (1 - (s - R) / LUNGA_ISOLA)
            sp = Polygon([lungo(l, s, m(s)) for s in si] + [lungo(l, s, -m(s)) for s in si[::-1]]).difference(Point(c).buffer(R + 0.6, 48))
            sparti.append(isola(sp.buffer(-0.28).buffer(0.28), "spartitraffico", 0.3))
            d = math.asin(min(0.9, (MEZZA_ISOLA + CORSIA * 0.55) / Rc))
            for k, lato in (("entra", 1), ("esce", -1)):       # chi arriva ha il centro davanti e tiene la destra: la sinistra di chi si allontana
                corsia = lambda s: lato * max(0.0, m(max(s, R)) + CORSIA / 2 - lane) if s < R + LUNGA_ISOLA else 0.0
                g = b["g"] + lato * d
                n = (c[0] + math.cos(g) * Rc, c[1] + math.sin(g) * Rc)
                v = [lungo(l, L)] + [lungo(l, s, corsia(s)) for s in (R + LUNGA_ISOLA - 1, R + LUNGA_ISOLA / 2, R + 1.5)] + [n]
                b[k] = v if lato > 0 else v[::-1]
                nodi.add(g)
        q = lungo(l, L)
        fuori.append({"strada": b["r"]["id"], "tipo": b["r"].get("tipo") or "", "larga": w, "x": round(q[0], 2), "z": round(q[1], 2),
                      **{k: piatti(b[k]) for k in ("entra", "esce") if k in b}})
    # l'anello passa da ogni imbocco, e in mezzo ha un punto ogni 7 metri al massimo
    nodi, giro = sorted(g % (2 * math.pi) for g in nodi), []
    for a, b in zip(nodi, nodi[1:] + [nodi[0] + 2 * math.pi] if nodi else []):
        if (b - a) * Rc < 1.5:
            avvisi.append("due imbocchi nello stesso punto dell'anello")
        n = max(1, math.ceil((b - a) * Rc / 7))
        giro += [(c[0] + math.cos(a + (b - a) * i / n) * Rc, c[1] + math.sin(a + (b - a) * i / n) * Rc) for i in range(n)]
    asfalto = unary_union(pezzi)
    tondo = asfalto.buffer(7, 24).buffer(-7, 24).intersection(cerchio)       # gli spigoli fra anello e imbocchi, a curva
    asfalto = Polygon(max(getattr(tondo, "geoms", [tondo]), key=lambda g: g.area).exterior).simplify(0.04)
    e = list(asfalto.exterior.coords)[:-1]
    banchina = Polygon(asfalto.buffer(1.0).intersection(cerchio).exterior).simplify(0.06)
    rotonda = isola(Point(c).buffer(Ri, 16), "rotonda", 1.8)                 # la corona di pietra, dove sale il rimorchio di un camion
    if Ri > 9:
        rotonda["alberi"] = piatti([c] + [(c[0] + math.cos(g) * Ri * 0.5, c[1] + math.sin(g) * Ri * 0.5) for g in (0.4, 0.4 + math.pi * 2 / 3, 0.4 + math.pi * 4 / 3)])
    return {"x": round(c[0], 2), "z": round(c[1], 2), "raggio": R, "taglio": round(taglio, 2),
            "banchina": piatti(list(banchina.exterior.coords)[:-1] if banchina.exterior.is_ccw else list(banchina.exterior.coords)[:0:-1]),
            "asfalto": piatti(e if asfalto.exterior.is_ccw else e[::-1]), "isole": [rotonda] + sparti, "anello": piatti(giro), "bracci": fuori}, avvisi


def pendenza(q, c, R):
    """Quanto sale il terreno da una parte all'altra (per cento), e quanto si scosta da un piano (m)."""
    p = [(c[0] + R * math.cos(g * math.pi / 8), c[1] + R * math.sin(g * math.pi / 8)) for g in range(16)]
    h = [q(*a) for a in p]
    return max(abs(h[i] - h[i + 8]) for i in range(8)) / (2 * R) * 100, max(h) - min(h)


def main():
    P = Paesi()
    X = incroci(P)
    if "--prova" in sys.argv:
        from bordi_strade import Rilievo
        q = Rilievo()
        for c, voci in sorted(X.items()):
            if any(P.genere[r["id"]] in ("sterrata", "superstrada") and not r.get("tipo") for r, _, _ in voci):
                continue
            _, a = rotatoria(P, c, voci, DIAMETRO)
            print(f"{c[0]:8.0f} {c[1]:8.0f}  {pendenza(q, c, 21)[0]:4.1f}%  {' × '.join(sorted({r['id'] for r, _, _ in voci}))}   {'; '.join(a) or 'ci sta'}")
        return
    fuori = []
    for d in json.load(open(os.path.join(QUI, "sorgenti", "rotatorie.json"), encoding="utf-8"))["rotatorie"]:
        c = min(X, key=lambda q: math.dist(q, (d["x"], d["z"])))
        if math.dist(c, (d["x"], d["z"])) > 30:
            print(f"ATTENZIONE: nessun incrocio vicino a {d['x']}, {d['z']}")
            continue
        o, avvisi = rotatoria(P, c, X[c], d.get("diametro", DIAMETRO))
        for a in avvisi:
            print(f"ATTENZIONE: {c[0]:.0f}, {c[1]:.0f}: {a}")
        fuori.append(o)
    with open(os.path.join(RES, "rotatorie.json"), "w", encoding="utf-8") as f:
        json.dump({"note": "Generato da Tools/rotatorie.py: rotatorie delle strade fra i paesi, in coordinate di gioco.", "rotatorie": fuori}, f, separators=(",", ":"))
    print(f"{len(fuori)} rotatorie, {sum(len(o['bracci']) for o in fuori)} bracci")


if __name__ == "__main__":
    main()
