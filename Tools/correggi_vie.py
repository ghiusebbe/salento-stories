#!/usr/bin/env python3
"""
Sposta i punti delle vie che OpenStreetMap disegna storti (Tools/sorgenti/vie.json): sotto un arco stretto bastano due metri per
mandare le auto contro il pilone. Dove serve toglie anche le righe dipinte a terra e sposta i cartelli finiti sotto l'arco. Un punto comune a più vie si sposta in tutte, così la strada resta unita.
Dove OSM fa un gomito al posto di una curva larga ci mette i punti giusti ('giro').
Dove una via vera passa sotto a un'altra, e nel gioco no, ci mette gli incroci ('incrocia'), se no le auto si passano attraverso.
Corregge anche le vie disegnate troppo larghe ('larghezza'), i marciapiedi stimati troppo larghi ('marciapiede') e apre nei muri di cinta il passaggio di un cancello fatto dal modello ('varco').

Si può rilanciare quante volte si vuole; va rilanciato dopo aver reimportato il paese (dopo viabilita.py).

Uso:  python3 Tools/correggi_vie.py [paese ...]
"""
import json
import math
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
PAESI = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento", "towns")


def varco(muri, a, b):
    """taglia il muro fra i punti a e b, che stanno su uno stesso lato (entro mezzo metro). Rende 'aperto', 'già aperto' o None."""
    def piede(p, q, r):
        lx, ly = q[0] - p[0], q[1] - p[1]
        t = ((r[0] - p[0]) * lx + (r[1] - p[1]) * ly) / max(1e-9, lx * lx + ly * ly)
        return t, (round(p[0] + lx * t, 1), round(p[1] + ly * t, 1)), math.hypot(p[0] + lx * t - r[0], p[1] + ly * t - r[1])
    for k, muro in enumerate(muri):
        p = [tuple(muro["points"][i:i + 2]) for i in range(0, len(muro["points"]), 2)]
        for i in range(len(p) - 1):
            (ta, fa, da), (tb, fb, db) = piede(p[i], p[i + 1], a), piede(p[i], p[i + 1], b)
            if 0 < ta < 1 and 0 < tb < 1 and max(da, db) < 0.5:
                prima, dopo = (fa, fb) if ta < tb else (fb, fa)
                pezzi = [p[:i + 1] + [prima], [dopo] + p[i + 1:]]
                muri[k:k + 1] = [{**muro, "points": [n for q in pezzo for n in q]} for pezzo in pezzi]
                return "aperto"
    capi = [tuple(m["points"][j:j + 2]) for m in muri for j in (0, len(m["points"]) - 2)]
    return "già aperto" if all(any(math.dist(c, r) < 0.6 for c in capi) for r in (a, b)) else None


STRADE = {"primary", "secondary", "tertiary", "unclassified", "residential", "living_street"}


def taglia(p, q, centro, raggio):
    """se due vie si tagliano lì attorno senza un punto in comune ce lo mette, in tutte e due. Un taglio per volta."""
    for i in range(0, len(p) - 3, 2):
        for j in range(0, len(q) - 3, 2):
            (ax, ay, bx, by), (cx, cy, dx, dy) = p[i:i + 4], q[j:j + 4]
            det = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx)
            if abs(det) < 1e-9:
                continue
            t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / det
            u = ((cx - ax) * (by - ay) - (cy - ay) * (bx - ax)) / det
            punto = [round(ax + (bx - ax) * t, 1), round(ay + (by - ay) * t, 1)]
            if 0 < t < 1 and 0 < u < 1 and math.dist(punto, centro) < raggio and min(math.dist(punto, e) for e in ((ax, ay), (bx, by), (cx, cy), (dx, dy))) > 0.2:
                p[i + 2:i + 2] = punto
                q[j + 2:j + 2] = punto
                return True
    return False


def solo_dritti(dati, nome, centro, raggio):
    """dal vero sono due livelli: fra una via e l'altra non si svolta"""
    svolte = dati.setdefault("svolte", [])
    gia = {tuple(svolte[i:i + 6]) for i in range(0, len(svolte), 6)}
    vicini = {}                                            # punto -> [(via, punto prima o dopo)]
    for k, via in enumerate(dati["ways"]):
        if via["kind"] not in STRADE:
            continue
        p = [tuple(via["points"][i:i + 2]) for i in range(0, len(via["points"]), 2)]
        for a, b in zip(p, p[1:]):
            vicini.setdefault(a, []).append((k, b))
            vicini.setdefault(b, []).append((k, a))
    for q, l in vicini.items():
        if math.dist(q, centro) > raggio or not any(dati["ways"][k]["name"] == nome for k, _ in l):
            continue
        for k, da in l:
            for h, a in l:
                sua, mia = dati["ways"][h]["name"] == nome, dati["ways"][k]["name"] == nome
                if sua != mia and (*da, *q, *a) not in gia:
                    svolte += [*da, *q, *a]
                    gia.add((*da, *q, *a))


def main():
    voci = json.load(open(os.path.join(QUI, "sorgenti", "vie.json"), encoding="utf-8"))
    scelti = sys.argv[1:] or [k for k in voci if not k.startswith("_")]
    for paese in (p for p in scelti if p in voci):
        file = os.path.join(PAESI, paese + ".json")
        testo = open(file, encoding="utf-8").read()
        dati = json.loads(testo)
        for v in voci[paese]:
            if "senzaVernice" in v:
                x, y, r = v["senzaVernice"]
                tolti = 0
                for segno in dati.get("terra", []):        # cinque numeri per segno: x, y, gradi, larghezza, lunghezza
                    p = segno["p"]
                    resta = [n for i in range(0, len(p), 5) if math.hypot(p[i] - x, p[i + 1] - y) > r for n in p[i:i + 5]]
                    tolti += (len(p) - len(resta)) // 5
                    segno["p"] = resta
                dati["terra"] = [segno for segno in dati.get("terra", []) if segno["p"]]
                print(f"{paese} {v['senzaVernice']}: {tolti} segni a terra tolti")
                continue
            if "cartelli" in v:
                spostati = gia = 0
                for segno in dati.get("segnali", []):      # cinque numeri per segno: x, y, gradi, distanza dall'asse, altezza
                    p = segno["p"]
                    for i in range(0, len(p), 5):
                        if p[i:i + 2] == v["cartelli"]:
                            p[i:i + 2] = v["a"]
                            spostati += 1
                        elif p[i:i + 2] == v["a"]:
                            gia += 1
                print(f"{paese} cartelli {v['cartelli']} -> {v['a']}: {spostati} spostati" + (f", {gia} già a posto" if gia else "") + ("" if spostati or gia else "  ATTENZIONE: cartello non trovato"))
                continue
            if "marciapiede" in v:
                vie = [via for via in dati["ways"] if via.get("name") == v["marciapiede"]]
                for via in vie:
                    via["marciapiede"] = v["a"]
                print(f"{paese} {v['marciapiede']}: marciapiede di {v['a']} m in {len(vie)} vie" + ("" if vie else "  ATTENZIONE: via non trovata"))
                continue
            if "larghezza" in v:                           # la via che passa per quel punto
                vie = [via for via in dati["ways"] if any(via["points"][i:i + 2] == v["larghezza"] for i in range(0, len(via["points"]), 2))]
                for via in vie:
                    via["width"] = v["a"]
                print(f"{paese} {v['larghezza']}: larga {v['a']} m" + ("" if len(vie) == 1 else f"  ATTENZIONE: {len(vie)} vie passano di lì"))
                continue
            if "giro" in v:                                # fra due punti di fila (o già corretti) di una via ci mette questi
                capi, mezzo, esito = v["giro"], v["punti"], "ATTENZIONE: punti non trovati"
                for via in dati["ways"]:
                    p = [via["points"][i:i + 2] for i in range(0, len(via["points"]), 2)]
                    if capi[0] in p and capi[1] in p[p.index(capi[0]) + 1:]:
                        i = p.index(capi[0])
                        j = p.index(capi[1], i + 1)
                        esito = "già a posto" if p[i + 1:j] == mezzo else f"{j - i - 1} punti diventano {len(mezzo)}"
                        via["points"] = [n for q in p[:i + 1] + mezzo + p[j:] for n in q]
                        break
                print(f"{paese} giro {capi}: {esito}")
                continue
            if "incrocia" in v:                            # le vie che passano sopra o sotto a questa, qui alla stessa quota: un punto in comune
                fatti, ancora = 0, True
                while ancora:
                    ancora = False
                    for via in (w for w in dati["ways"] if w["name"] == v["incrocia"]):
                        for altra in dati["ways"]:
                            if altra is not via and altra["kind"] in STRADE and taglia(via["points"], altra["points"], v["attorno"], v["raggio"]):
                                fatti, ancora = fatti + 1, True
                solo_dritti(dati, v["incrocia"], v["attorno"], v["raggio"])
                print(f"{paese} incrocia {v['incrocia']}: {fatti} incroci" + ("" if fatti else " (già a posto)"))
                continue
            if "varco" in v:
                print(f"{paese} varco {v['varco']}: {varco(dati['muri'], v['varco'][:2], v['varco'][2:]) or 'ATTENZIONE: muro non trovato'}")
                continue
            fatti = gia = 0
            for via in dati["ways"]:
                p = via["points"]
                for i in range(0, len(p), 2):
                    if p[i:i + 2] == v["da"]:
                        p[i:i + 2] = v["a"]
                        fatti += 1
                    elif p[i:i + 2] == v["a"]:
                        gia += 1
            print(f"{paese} {v['da']} -> {v['a']}: {fatti} spostati" + (f", {gia} già a posto" if gia else "") + ("" if fatti or gia else "  ATTENZIONE: punto non trovato"))
        nuovo = json.dumps(dati, ensure_ascii=False, separators=(",", ":"))
        with open(file, "w", encoding="utf-8") as f:
            f.write(nuovo + ("\n" if testo.endswith("\n") else ""))


if __name__ == "__main__":
    main()
