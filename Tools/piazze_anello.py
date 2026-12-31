#!/usr/bin/env python3
"""
Piazze che OpenStreetMap disegna come contorno e che nel paese sono finite fra le vie: il traffico ci girava attorno lungo i muri.
Si riconoscono così: anello chiuso a doppio senso con un'altra strada che ci passa in mezzo (le altre stanno in A_MANO). Restano disegnate com'erano, ma prendono
"piazza": 1 e la rete del traffico (RoadNetwork.cs) le salta. Se una via finiva proprio sul contorno, "attraversa" (x1, y1, x2, y2...) la
collega dritta alla strada più vicina che tocca la piazza.

Si può rilanciare quante volte si vuole; va rilanciato dopo aver reimportato un paese (dopo viabilita.py).

Uso:  python3 Tools/piazze_anello.py [paese ...]
"""
import glob
import json
import math
import os
import sys

from shapely.geometry import LineString, Polygon

PAESI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento", "towns")
AUTO = {"trunk", "primary", "secondary", "tertiary", "unclassified", "residential", "living_street",
        "trunk_link", "primary_link", "secondary_link", "tertiary_link"}

# contorni che la regola non riconosce, visti sulla foto aerea: (paese, un punto del contorno)
A_MANO = [("copertino", (-141.3, 228.2))]     # il parcheggio della piazzetta su Via Mariano Cosimo


def main():
    scelti = sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(PAESI, "*.json")))
    for paese in scelti:
        file = os.path.join(PAESI, paese + ".json")
        testo = open(file, encoding="utf-8").read()
        dati = json.loads(testo)
        vie = [(w, [tuple(w["points"][k:k + 2]) for k in range(0, len(w["points"]), 2)])
               for w in dati.get("ways", []) if w["kind"] in AUTO and len(w["points"]) > 3]
        anelli = []
        for w, p in vie:
            w.pop("piazza", None)
            w.pop("attraversa", None)
            if len(p) < 4 or p[0] != p[-1] or w.get("senso", 0):
                continue
            if any(t == paese and min(math.dist(a, b) for b in p) < 0.5 for t, a in A_MANO):
                anelli.append((w, p))
                continue
            dentro = Polygon(p).buffer(0).buffer(-0.8)
            if any(dentro.intersection(LineString(q)).length >= 7 for u, q in vie if u is not w):
                anelli.append((w, p))
        for w, _ in anelli:
            w["piazza"] = 1
        resto = [q for w, q in vie if "piazza" not in w]
        for w, p in anelli:
            bracci = {}                                     # punto del contorno -> quanti tratti di altre vie ci arrivano
            for q in resto:
                for k, a in enumerate(q):
                    if a in p:
                        bracci[a] = bracci.get(a, 0) + (k > 0) + (k < len(q) - 1)
            taglio = []
            for a in (a for a, n in bracci.items() if n == 1):
                altri = [b for b, n in bracci.items() if b != a and n > 1] or [b for b in bracci if b != a]
                if altri:
                    taglio += [*a, *min(altri, key=lambda b: math.dist(a, b))]
            if taglio:
                w["attraversa"] = taglio
            print(f"{paese}: {w.get('name') or 'senza nome'}" + (f", {len(taglio) // 4} passaggi" if taglio else ""))
        nuovo = json.dumps(dati, ensure_ascii=False, separators=(",", ":")) + ("\n" if testo.endswith("\n") else "")
        if nuovo != testo:
            with open(file, "w", encoding="utf-8") as f:
                f.write(nuovo)


if __name__ == "__main__":
    main()
