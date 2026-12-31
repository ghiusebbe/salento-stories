#!/usr/bin/env python3
"""Gli archi dei ponti dove una strada passa sotto la ferrovia: scrive "archi" in strade.json.

    python3 Tools/archi_ferrovia.py

Per ogni "rialzi" della ferrovia guarda le strade che passano lì sotto (dei paesi e fra i paesi) e fa un arco per strada, inclinato come
lei: tre numeri l'uno, metri lungo il binario fino al centro, metà luce lungo il binario, metri di cui l'arco avanza lungo il binario
per ogni metro verso destra. Due carreggiate vicine (Via Rudiae a Lecce) = due archi con la pila in mezzo. Dentro un sottopasso
scavato (terrapieni.json) l'arco va da un muro all'altro dello scavo. Lo chiama da solo genera_minimappa.py; va rilanciato a mano
dopo aver cambiato "sottopassi" o la larghezza di una strada che passa sotto. Li costruisce Scripts/World/Ferrovia.cs (Arcate).
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from proiezione import Proiezione  # noqa: E402

QUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento")
MARGINE = 1.7       # dal bordo dell'asfalto alla spalla: ci sta il marciapiede
PILA = 1.2          # spessore della pila fra due archi
PICCOLE = ("rail", "footway", "steps", "path", "track", "cycleway", "pedestrian", "service")


def leggi(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return json.load(f)


def coppie(v):
    return list(zip(v[::2], v[1::2]))


def tagli(linea, altra, da, a):
    """Dove 'altra' taglia 'linea' fra da e a metri: (metri, direzione della linea, direzione dell'altra)."""
    s = 0.0
    for p, q in zip(linea, linea[1:]):
        n = math.dist(p, q)
        if n > 0 and s <= a and s + n >= da:
            ux, uz = (q[0] - p[0]) / n, (q[1] - p[1]) / n
            for b, c in zip(altra, altra[1:]):
                l = math.dist(b, c)
                if l == 0:
                    continue
                vx, vz = (c[0] - b[0]) / l, (c[1] - b[1]) / l
                k = ux * vz - uz * vx
                if abs(k) < 0.2:
                    continue
                t = ((b[0] - p[0]) * vz - (b[1] - p[1]) * vx) / k
                w = ((b[0] - p[0]) * uz - (b[1] - p[1]) * ux) / k
                if 0 <= t < n and 0 <= w <= l and da <= s + t <= a:
                    yield s + t, (ux, uz), (vx, vz)
        s += n


def calcola(strade):
    mondo = leggi(RES, "world.json")
    pro = Proiezione(mondo)
    terrapieni = leggi(QUI, "sorgenti", "terrapieni.json")
    vie, scavi = [], []
    for t in mondo["towns"]:
        f = os.path.join(RES, "towns", t["id"] + ".json")
        if not os.path.exists(f):
            continue
        cx, cz = pro.gioco(t["lat"], t["lon"])
        for w in leggi(f)["ways"]:
            if w["kind"] not in PICCOLE:
                vie.append((w.get("name") or t["id"], w["width"], [(x + cx, z + cz) for x, z in coppie(w["points"])]))
        for v in terrapieni.get(t["id"], {}).get("sottopassi", []):
            if v.get("varchi"):
                scavi.append([[(x + cx, z + cz) for x, z in v[k]] for k in ("sinistra", "destra")])
    larghe = {r["id"]: r.get("width", 9) for r in mondo["roads"]}
    vie += [(r["id"], larghe.get(r["id"], 9), coppie(r["points"])) for r in strade if r["id"] != "ferrovia"]
    for r in strade:
        if r["id"] != "ferrovia":
            continue
        linea, qui = coppie(r["points"]), []
        for centro, mezza in coppie(r.get("rialzi") or []):
            prima = len(qui)
            for nome, larga, l in vie:
                for s, u, v in tagli(linea, l, centro - 6, centro + 6):
                    sen = abs(u[0] * v[1] - u[1] * v[0])
                    # la destra di u è (uz, -ux)
                    obliquo = (u[0] * v[0] + u[1] * v[1]) / (u[1] * v[0] - u[0] * v[1])
                    if not any(abs(s - q[0]) < 2 for q in qui):
                        qui.append([s, larga / 2 / sen, MARGINE / sen, obliquo, nome])
            if len(qui) == prima:
                raise SystemExit(f"ferrovia: nessuna strada sotto il ponte a {centro} m")
        qui.sort()
        capi = [[s - m - g, s + m + g] for s, m, g, *_ in qui]
        for i in range(len(qui) - 1):
            if capi[i][1] + PILA > capi[i + 1][0]:      # la pila sta sul bordo della carreggiata più stretta
                stretta = i if qui[i][1] < qui[i + 1][1] else i + 1
                filo = qui[i][0] + qui[i][1] if stretta == i else qui[i + 1][0] - qui[i + 1][1]
                capi[i][1], capi[i + 1][0] = filo - PILA / 2, filo + PILA / 2
        r["archi"] = []
        for (a, b), q in zip(capi, qui):
            for sin, des in scavi:
                rive = [s for riva in (sin, des) for s, *_ in tagli(linea, riva, q[0] - 25, q[0] + 25)]
                if len(rive) == 2:
                    a, b = min(rive) + 0.05, max(rive) - 0.05
            r["archi"] += [round((a + b) / 2, 2), round((b - a) / 2, 2), round(q[3], 2)]
            print(f"  arco del treno su {q[4]}: luce {b - a:.1f} m, a {q[0]:.0f} m")


if __name__ == "__main__":
    percorso = os.path.join(RES, "strade.json")
    d = leggi(percorso)
    calcola(d["roads"])
    with open(percorso, "w", encoding="utf-8") as f:
        json.dump(d, f, separators=(",", ":"))
