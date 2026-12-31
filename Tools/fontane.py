#!/usr/bin/env python3
"""
Mette nei paesi le fontane vere, ognuna col suo modello al posto giusto, al posto di quella generica che OpenStreetMap dà come punto.

    python3 Tools/fontane.py [paese...]              # riscrive gli oggetti "fontana" dei paesi (si può rilanciare quante volte si vuole)
    python3 Tools/fontane.py --controlla [paese...]  # non scrive niente: dice che cosa c'è dentro o troppo vicino a ogni fontana, e la pendenza lì sotto

Quali sono, dove stanno e quali punti di OpenStreetMap non sono fontane: Tools/sorgenti/fontane/fontane.json. Le forme: Tools/modelli/fontane.py, che
scrive i modelli (Props/fontana_*.json) e la pianta e l'acqua di ognuna (Resources/Salento/fontane.json). In gioco le posa World/Fontana.Paesi.cs.
Dopo aver importato un paese si lancia per ultimo: dettagli_citta.py lo usa da solo, ma riempi_isolati.py può rimettere le case finte.
"""
import json
import math
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
RES = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento")
SORGENTE = os.path.join(QUI, "sorgenti", "fontane", "fontane.json")
VIA_DA_DENTRO = ("albero", "lampione", "panchina", "cestino", "fontanella")   # nei dati veri non stanno in una vasca: sono punti imprecisi o doppioni


def _leggi(percorso):
    with open(percorso, encoding="utf-8") as f:
        return json.load(f)


def piante():
    """id: il contorno di ogni fontana, in metri dal suo punto (est, nord)."""
    percorso = os.path.join(RES, "fontane.json")
    if not os.path.exists(percorso):
        return {}
    return {v["id"]: [(float(q.split(",")[0]), -float(q.split(",")[1])) for q in v["pianta"].split(";")] for v in _leggi(percorso)["fontane"]}


def dentro(p, giro):
    si = False
    for (ax, ay), (bx, by) in zip(giro, giro[1:] + giro[:1]):
        if (ay > p[1]) != (by > p[1]) and p[0] < (bx - ax) * (p[1] - ay) / (by - ay) + ax:
            si = not si
    return si


def dal_lato(p, a, b):
    vx, vy = b[0] - a[0], b[1] - a[1]
    t = max(0.0, min(1.0, ((p[0] - a[0]) * vx + (p[1] - a[1]) * vy) / (vx * vx + vy * vy or 1e-9)))
    return math.hypot(a[0] + vx * t - p[0], a[1] + vy * t - p[1])


def scarto(p, giro):
    """metri fra un punto e un contorno: negativi se il punto è dentro."""
    d = min(dal_lato(p, a, b) for a, b in zip(giro, giro[1:] + giro[:1]))
    return -d if dentro(p, giro) else d


def _punti(voce):
    q = list(zip(voce["points"][::2], voce["points"][1::2]))
    return q[:-1] if len(q) > 2 and q[0] == q[-1] else q


def _area(q):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))) / 2


def applica(paese, dati, sorgente=None):
    """cambia i dati del paese; rende le righe da stampare."""
    s, forme, note = sorgente or _leggi(SORGENTE), piante(), []
    mie = [v for v in s["fontane"] if v["paese"] == paese]
    sole = [v["fontanella"] for v in mie if v.get("fontanella")]                 # la fontanina generica, ora rifatta col suo anello
    vecchi = [tuple(v["era"]) for v in mie if v.get("era")] + [(v["x"], v["y"]) for v in s["togli"] if v["paese"] == paese]
    ogg = [o for o in dati.get("oggetti", []) if not (o["kind"] == "albero" and o.get("forma")) and not (o["kind"] == "fontanella" and [o["x"], o["y"]] in sole)
           and not (o["kind"] == "fontana" and (o.get("forma") or any(math.dist((o["x"], o["y"]), q) < 1.5 for q in vecchi)))]
    note += [f"fontana senza modello a {o['x']}, {o['y']}" for o in ogg if o["kind"] == "fontana"]
    for v in mie:
        giro = [(v["x"] + a, v["y"] + b) for a, b in forme[v["id"]]]
        via = [o for o in ogg if o["kind"] in VIA_DA_DENTRO and scarto((o["x"], o["y"]), giro) < 0.8]
        note += [f"{v['id']}: tolto {o['kind']} a {o['x'] - v['x']:.1f}, {o['y'] - v['y']:.1f}" for o in via]
        ogg = [o for o in ogg if o not in via] + [{"kind": "fontana", "x": v["x"], "y": v["y"], "forma": v["id"]}]
        ogg += [{"kind": "albero", "x": round(v["x"] + a, 1), "y": round(v["y"] + b, 1), "forma": f, "largo": l, "alto": h} for f, a, b, l, h in v.get("alberi", [])]
    if mie or vecchi:
        dati["oggetti"] = ogg
    for c in [c for c in s["case"] if c["paese"] == paese]:
        for b in list(dati["buildings"]):
            q = _punti(b)
            m = (sum(p[0] for p in q) / len(q), sum(p[1] for p in q) / len(q))
            if math.dist(m, (c["x"], c["y"])) < 0.6 and abs(_area(q) - c["area"]) < 1:
                dati["buildings"].remove(b)
                note.append(f"tolta la casa finta a {c['x']}, {c['y']}")
    for c in [c for c in s["muri"] if c["paese"] == paese]:
        for m in dati["muri"]:
            if m["height"] != c["height"] and any(math.dist(p, (c["x"], c["y"])) < 0.3 for p in _punti(m)):
                m["height"] = c["height"]
                note.append(f"muro a {c['x']}, {c['y']}: ora alto {c['height']} m")
    return note


def problemi(paese, dati, terreno=None):
    """(gravi, da guardare) per le fontane già messe nei dati del paese; terreno(x, y) = quota del gioco nel paese."""
    forme, gravi, lievi = piante(), [], []
    for o in dati.get("oggetti", []):
        if o["kind"] != "fontana" or not o.get("forma"):
            continue
        if o["forma"] not in forme:
            gravi.append(f"la fontana '{o['forma']}' non è in fontane.json (rilancia Tools/modelli/fontane.py)")
            continue
        giro = [(o["x"] + a, o["y"] + b) for a, b in forme[o["forma"]]]
        largo = max(math.dist(p, (o["x"], o["y"])) for p in giro) + 12
        for b in dati["buildings"]:
            q = _punti(b)
            if min(math.dist(p, (o["x"], o["y"])) for p in q) > largo + 60:
                continue
            k = min([scarto(p, q) for p in giro] + [scarto(p, giro) for p in q])
            if dentro((o["x"], o["y"]), q) or k < -0.3:
                gravi.append(f"{o['forma']}: ci entra una casa ({b.get('kind')}, di {max(0, -k):.1f} m)")
        for w in dati.get("ways", []):
            q = _punti(w)
            for a, b in zip(q, q[1:]):
                if dal_lato((o["x"], o["y"]), a, b) > largo + w["width"]:
                    continue
                k = min(dal_lato(p, a, b) for p in giro) - w["width"] / 2
                if k < 0 or dentro(a, giro) or dentro(b, giro):
                    (lievi if w["kind"] in ("footway", "path", "steps", "pedestrian", "cycleway", "track") or k > -4 else gravi).append(f"{o['forma']}: sulla via '{w.get('name') or w['kind']}' ({w['kind']}, di {-k:.1f} m)")
                    break
        st = dati.get("stalli", [])
        for k in range(0, len(st) - 2, 3):
            if scarto((st[k], st[k + 1]), giro) < 1.2:
                lievi.append(f"{o['forma']}: auto parcheggiata a {st[k] - o['x']:.1f}, {st[k + 1] - o['y']:.1f}")
        for m in dati.get("muri", []):
            q = _punti(m)
            if any(scarto((a[0] + (b[0] - a[0]) * t / 8, a[1] + (b[1] - a[1]) * t / 8), giro) < -0.2 for a, b in zip(q, q[1:]) for t in range(9)):
                lievi.append(f"{o['forma']}: ci passa un muro o una siepe ({m['kind']})")
        for c in dati.get("sentieri", []):
            if any(scarto(p, giro) < c["width"] / 2 for p in _punti(c)):
                lievi.append(f"{o['forma']}: ci passa un sentiero ({c['kind']})")
        if terreno:
            z = [terreno(*p) - terreno(o["x"], o["y"]) for p in giro]
            if max(z) - min(z) > 0.25:
                lievi.append(f"{o['forma']}: terreno da {min(z):+.2f} a {max(z):+.2f} m")
    return gravi, lievi


def main():
    arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    prova = "--controlla" in arg
    paesi = [a for a in arg if a != "--controlla"]
    s, mondo = _leggi(SORGENTE), _leggi(os.path.join(RES, "world.json"))
    da_fare = paesi or sorted({v["paese"] for k in ("fontane", "togli", "case", "muri") for v in s[k]})
    rilievo = None
    if prova:
        from bordi_strade import Rilievo
        from proiezione import Proiezione
        rilievo, pro = Rilievo(), Proiezione(mondo)
    for paese in da_fare:
        percorso = os.path.join(RES, "towns", paese + ".json")
        dati = _leggi(percorso)
        prima = json.dumps(dati, ensure_ascii=False, separators=(",", ":"))
        note = applica(paese, dati, s)
        if prova:
            t = next(t for t in mondo["towns"] if t["id"] == paese)
            x0, z0 = pro.gioco(t["lat"], t["lon"])
            gravi, lievi = problemi(paese, dati, lambda x, y: rilievo(x0 + x, z0 + y))
            note += ["GRAVE " + g for g in gravi] + lievi
        else:
            dopo = json.dumps(dati, ensure_ascii=False, separators=(",", ":"))
            if dopo != prima:
                with open(percorso, "w", encoding="utf-8", newline="\n") as f:
                    f.write(dopo)
        messe = sum(o["kind"] == "fontana" and bool(o.get("forma")) for o in dati["oggetti"])
        print(f"{paese}: {messe} fontane" + "".join("\n    " + n for n in note))


if __name__ == "__main__":
    main()
