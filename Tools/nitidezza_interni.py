#!/usr/bin/env python3
"""
Quanto è definita una stanza in cui si entra: per ogni materiale i pixel della texture su ogni metro di superficie, e quanta superficie resta a tinta
piatta. Serve a trovare quello che da vicino si vede sfocato (chiesto dall'utente il 2/1/2027: "i dettagli devono essere più definiti").

    python3 Tools/nitidezza_interni.py radio_interno caserma_interno      # senza nomi: tutte le stanze

Le soglie sono quelle della skill salento-modelli-3d (luoghi.md, "Interni in cui si entra"): fogli di cartelli e schermi 330 px/m, materiali che si
ripetono 190, niente tinte piatte sopra i 2 metri quadri. Segna e basta: decide chi guarda le immagini.
"""
import glob
import json
import os
import sys

import numpy as np
from PIL import Image

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento")
FOGLI, RIPETE, PIATTA = 330, 190, 2.0


def materiali(nome):
    """[(materiale, file, lato, pixel al metro, metri quadri)]: la mediana pesata sull'area."""
    d = json.load(open(os.path.join(RES, "Props", nome + ".json"), encoding="utf-8"))
    tutti = {}
    for p in d["parts"]:
        m = d["materials"][p["m"]]
        v, t = np.array(p["v"]).reshape(-1, 3), np.array(p["t"]).reshape(-1, 3)
        a = np.linalg.norm(np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]), axis=1) / 2
        lato, px = None, np.zeros(len(a))
        if m.get("tex") and p.get("uv"):
            lato = Image.open(os.path.join(RES, "Textures", m["tex"] + ".png")).size
            uv = np.array(p["uv"]).reshape(-1, 2)
            e, f = uv[t[:, 1]] - uv[t[:, 0]], uv[t[:, 2]] - uv[t[:, 0]]
            px = np.sqrt(abs(e[:, 0] * f[:, 1] - e[:, 1] * f[:, 0]) / 2 * lato[0] * lato[1] / np.maximum(a, 1e-9))
        tutti.setdefault((m["name"], os.path.basename(m.get("tex") or "-"), lato), []).append((px[a > 1e-7], a[a > 1e-7]))
    fuori = []
    for k, pezzi in tutti.items():
        px, a = np.concatenate([q[0] for q in pezzi]), np.concatenate([q[1] for q in pezzi])
        if len(a):
            o = np.argsort(px)
            somma = np.cumsum(a[o])
            fuori.append((*k, int(px[o][np.searchsorted(somma, somma[-1] / 2)]), float(a.sum())))
    return sorted(fuori, key=lambda r: -r[4]), sum(len(p["t"]) // 3 for p in d["parts"])


def main():
    nomi = sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(RES, "Props", "*_interno.json")))
    for nome in nomi:
        if os.path.getsize(os.path.join(RES, "Props", nome + ".json")) < 20000:       # una variante (varianti.py): stesse forme, solo altri colori
            continue
        righe, tri = materiali(nome)
        piatti = [r for r in righe if r[2] is None and not r[0].startswith("neon_")]
        print(f"== {nome}: {tri} triangoli; a tinta piatta {sum(r[4] for r in piatti) / sum(r[4] for r in righe):.0%} della superficie")
        for mat, file, lato, px, area in righe:
            soglia = FOGLI if file.endswith("_fogli") else RIPETE
            guaio = "TINTA PIATTA" if lato is None and area > PIATTA and not mat.startswith("neon_") else "POCO DEFINITO" if lato and px < soglia and area > 0.3 and "strada" not in mat else ""
            if guaio or len(sys.argv) > 1:
                print(f"   {mat:28s} {file:28s} {'x'.join(map(str, lato)) if lato else '':>10s} {px:5d} px/m {area:7.2f} m2  {guaio}".rstrip())


if __name__ == "__main__":
    main()
