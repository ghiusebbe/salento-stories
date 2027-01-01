#!/usr/bin/env python3
"""
Sposta i punti delle vie che OpenStreetMap disegna storti (Tools/sorgenti/vie.json): sotto un arco stretto bastano due metri per
mandare le auto contro il pilone. Dove serve toglie anche le righe dipinte a terra e sposta i cartelli finiti sotto l'arco. Un punto comune a più vie si sposta in tutte, così la strada resta unita.
Dove OSM fa un gomito al posto di una curva larga ci mette i punti giusti ('giro').
Le vie tagliate al bordo del paese pochi passi prima della strada fra i paesi le allunga fin lì ('allunga').
Corregge anche le vie disegnate troppo larghe ('larghezza'), i marciapiedi stimati troppo larghi ('marciapiede') e apre nei muri di cinta il passaggio di un cancello fatto dal modello ('varco').
Aggiunge le vie vere che mancano ('nuova': gli anelli delle rotatorie al bordo del paese, coi loro imbocchi) e fa finire una strada fra i paesi
a un suo vertice, più indietro ('strada'), per lasciare il posto alla rotatoria.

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


def accorcia(paese, dati, id, capo):
    """La strada fra i paesi 'id' ora comincia (o finisce) al suo vertice 'capo', in metri dal centro del paese: i pezzi dopo si tolgono."""
    from rete_paesi import Paesi
    P = Paesi()
    t = next(t for t in P.w["towns"] if t["id"] == paese)
    gx, gz = map(float, P.pro.gioco(t["lat"], t["lon"]))
    x = gx + (dati["centerLon"] - t["lon"]) * 111320 * math.cos(math.radians(P.w["origin"]["lat"])) + capo[0]
    z = gz + (dati["centerLat"] - t["lat"]) * 110574 + capo[1]
    file = os.path.join(PAESI, "..", "strade.json")
    strade = json.load(open(file, encoding="utf-8"))
    for r in strade["roads"]:
        p = [tuple(r["points"][i:i + 2]) for i in range(0, len(r["points"]), 2)]
        j = min(range(len(p)), key=lambda j: math.dist(p[j], (x, z)))
        if r["id"] != id or math.dist(p[j], (x, z)) > 0.3:
            continue
        if j in (0, len(p) - 1):
            return "già a posto"
        s = [0.0]
        for a, b in zip(p, p[1:]):
            s.append(s[-1] + math.dist(a, b))
        da, a = (s[j], s[-1]) if j < len(p) / 2 else (0.0, s[j])
        assert not any(r.get(k) for k in ("rialzi", "incroci")), "da spostare anche rialzi e incroci"
        if r.get("ponti"):                                 # [metri dall'inizio, mezza luce, ...]
            assert all(da < m < a for m in r["ponti"][::2]), "il ponte resterebbe fuori"
            r["ponti"] = [round(v - da, 1) if i % 2 == 0 else v for i, v in enumerate(r["ponti"])]
        r["points"] = [n for q in (p[j:] if da else p[:j + 1]) for n in q]
        bordi = []
        for lato, tipo, m, n in zip(*[iter(r.get("bordi", []))] * 4):      # in metri dall'inizio della strada
            m, n = max(m, da) - da, min(n, a) - da
            if n - m >= 6:
                bordi += [lato, tipo, round(m, 1), round(n, 1)]
        r.pop("bordi", None)
        if bordi:
            r["bordi"] = bordi
        json.dump(strade, open(file, "w", encoding="utf-8"), separators=(",", ":"))
        return f"accorciata di {da or s[-1] - a:.0f} m"
    return "ATTENZIONE: vertice non trovato"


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
            if "strada" in v:
                print(f"{paese} strada {v['strada']}: {accorcia(paese, dati, v['strada'], v['capo'])}")
                continue
            if "nuova" in v:                               # nel verso dei punti si va a senso unico ("senso": 0 = doppio senso)
                p = [n for q in v["nuova"] for n in q]
                c = any(w["points"] == p for w in dati["ways"])
                if not c:
                    dati["ways"].append({"kind": v["kind"], "width": v["largo"], "name": v.get("nome", ""), "points": p, "senso": v.get("senso", 1), "fondo": 1})
                print(f"{paese} via nuova da {v['nuova'][0]}: {'già a posto' if c else 'aggiunta'}")
                continue
            if "allunga" in v:                             # dal capo di una via (dove non arriva nient'altro) fino alla strada fra i paesi
                capo, pezzo, esito = v["allunga"], v["fino"], "ATTENZIONE: capo non trovato"
                vie = [(via, [via["points"][i:i + 2] for i in range(0, len(via["points"]), 2)]) for via in dati["ways"]]
                if any(pezzo[-1] in (p[0], p[-1]) and capo in p for _, p in vie):
                    vie, esito = [], "già a posto"
                for via, p in vie:
                    if capo not in (p[0], p[-1]) or via["kind"] in ("footway", "path", "steps"):
                        continue
                    inizio = p[0] == capo
                    if "largo" in v:                       # larga in modo diverso dalla via: è una via sua
                        q = pezzo[::-1] + [capo] if inizio else [capo] + pezzo
                        dati["ways"].append({**{k: via[k] for k in ("name", "kind", "senso", "limite", "fondo") if k in via}, "width": v["largo"], "points": [n for a in q for n in a]})
                    else:
                        via["points"] = [n for a in (pezzo[::-1] + p if inizio else p + pezzo) for n in a]
                    esito = f"allungata di {sum(math.dist(a, b) for a, b in zip([capo] + pezzo, pezzo)):.0f} m"
                    break
                print(f"{paese} {capo}: {esito}")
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
