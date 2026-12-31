#!/usr/bin/env python3
"""
Isole delle rotatorie, spartitraffico fra le corsie e isolette agli incroci, nei file towns/<paese>.json (campo "isole").

    pip install shapely                                       # serve solo a questo script
    python3 Tools/isole.py [<paese>...]                       # senza paesi: tutti; si può ripetere
    python3 Tools/isole.py --foto <cartella> <paese> [x y mezzo]   # le disegna sopra la foto aerea (non scrive i dati)

Va lanciato dopo viabilita.py (usa i sensi unici veri di OpenStreetMap). Come le trova: gli assi delle vie chiudono delle maglie; una
maglia senza case, contornata quasi tutta da vie a senso unico, è un'isola: tonda = rotatoria, lunga e stretta = spartitraffico,
il resto = isoletta che divide chi entra da chi esce. Il cordolo sta sul bordo dell'asfalto; dove la carreggiata è disegnata più larga
del vero (gli ingressi delle rotatorie avevano la larghezza di tutta la strada) l'isola si mangia l'asfalto in più, ma alle auto restano
sempre almeno CORSIA metri per parte dall'asse: il traffico nei sensi unici va a centro strada. Strisce e vialetti pedonali passano in piano.
Quello che si vede solo sulla foto aerea (isole che non ci sono, zebrature, lastricate, alberate) sta in sorgenti/isole.json.

isole: [{kind: rotonda | spartitraffico | isola | zebra | asfalto (riempie fra l'anello e una rotonda piccola; via, nome = che asfalto), points: [x, y, ...], erba: [x, y, ...] (il prato dentro il cordolo; manca = lastricata), alberi: [x, y, ...]}], metri dal centro del paese,
in senso antiorario; "zebra" è una striscia bianca sull'asfalto. In gioco: OsmTownBuilder.Isole.cs.
"""
import glob
import json
import math
import os
import sys
from multiprocessing import Pool

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import polygonize, unary_union
from shapely.strtree import STRtree

QUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento")
A_PIEDI = ("footway", "pedestrian", "steps", "path", "cycleway")
CORSIA = 2.0            # m dall'asse al cordolo, il minimo
GRANDE = 9000.0         # m²: oltre è un isolato


def coppie(v):
    return list(zip(v[::2], v[1::2]))


def pezzi(g):
    return [p for p in getattr(g, "geoms", [g]) if p.geom_type == "Polygon" and not p.is_empty]


def correzioni(paese):
    """Da sorgenti/isole.json: una funzione che dice se una maglia è in un elenco ("togli", "metti", "dipinte", "pietra", "alberi")."""
    d = json.load(open(os.path.join(QUI, "sorgenti", "isole.json"), encoding="utf-8")).get(paese, {})
    d.pop("misure", None)
    d.pop("forme", None)
    punti = {k: [(Point(q[0], q[1]), q[2] if len(q) > 2 else 0) for q in v] for k, v in d.items()}
    return lambda k, m: any(m.distance(p) <= r for p, r in punti.get(k, []))


def misure(paese):
    """Le rotonde misurate sulla foto: [(punto, metri da cordolo a cordolo, metri del prato, metri del cerchio dipinto)]."""
    d = json.load(open(os.path.join(QUI, "sorgenti", "isole.json"), encoding="utf-8")).get(paese, {}).get("misure", [])
    return [(Point(v[0], v[1]), v[2], v[3] if len(v) > 3 else 0, v[4] if len(v) > 4 else 0) for v in d]


def misurata(m, largo, prato, riga, vie, strade):
    """Una rotonda con le misure vere: cordolo, corona lastricata, prato. L'asfalto riempie quello che resta fino all'anello."""
    piatti = lambda v: [round(c, 2) for q in v for c in q]
    c = m.centroid
    raggio = min(largo / 2, m.exterior.distance(c) - CORSIA)
    cerchio = lambda r: list(c.buffer(r, max(4, min(10, round(r * 1.5)))).exterior.coords)[:0:-1]
    fuori = []
    if m.difference(unary_union(strade)).difference(c.buffer(raggio)).area > 0.3:
        # l'asfalto è quello della via che gira attorno: come OsmTownBuilder lo sceglie dal genere e dal nome
        v = max(vie, key=lambda w: LineString(coppie(w["points"])).intersection(m.exterior.buffer(0.05)).length)
        q = list(m.exterior.coords)[:-1]
        fuori.append({"kind": "asfalto", "points": piatti(q if m.exterior.is_ccw else q[::-1]),
                      "via": "basolato" if v.get("fondo") == 2 else v["kind"], "nome": v.get("name") or ""})
    if riga:                                                  # il cerchio bianco per terra, in due metà
        for g0 in (0, math.pi):
            arco = lambda r: [(c.x + math.cos(g0 + i * math.pi / 12) * r, c.y + math.sin(g0 + i * math.pi / 12) * r) for i in range(13)]
            fuori.append({"kind": "zebra", "points": piatti(arco(riga / 2) + arco(riga / 2 - 0.2)[::-1])})
    o = {"kind": "rotonda", "points": piatti(cerchio(raggio))}
    if prato:
        o["erba"] = piatti(cerchio(min(prato / 2, raggio - 0.25)))
    return fuori + [o]


def forme(paese):
    """Isolette disegnate a mano sulla foto: [Polygon]."""
    d = json.load(open(os.path.join(QUI, "sorgenti", "isole.json"), encoding="utf-8")).get(paese, {}).get("forme", [])
    return [Polygon(coppie(v)) for v in d]


def disegnata(m, p, vie, assi):
    """Un'isoletta con la forma della foto, lastricata, col bordo bianco dipinto attorno: ristretta se morde dove passano le auto."""
    piatti = lambda v: [round(c, 2) for q in v for c in q]
    antiorario = lambda q: list(q.exterior.coords)[:-1] if q.exterior.is_ccw else list(q.exterior.coords)[:0:-1]
    p = max(pezzi(p.intersection(m).difference(unary_union([a.buffer(CORSIA) for a in assi]))), key=lambda q: q.area).simplify(0.05)
    v = max(vie, key=lambda w: LineString(coppie(w["points"])).intersection(m.exterior.buffer(0.05)).length)
    fuori = [{"kind": "asfalto", "points": piatti(antiorario(m)), "via": "basolato" if v.get("fondo") == 2 else v["kind"], "nome": v.get("name") or ""}]
    riga, (x0, y0, x1, y1) = p.buffer(0.35, join_style=2).difference(p.buffer(0.2, join_style=2)), p.buffer(2).bounds
    x = p.centroid.x
    for a, b in ((x0, x), (x, x1)):                           # in due metà: un contorno col buco non si può scrivere
        fuori += [{"kind": "zebra", "points": piatti(antiorario(q))} for q in pezzi(riga.intersection(Polygon([(a, y0), (b, y0), (b, y1), (a, y1)]))) if q.area > 0.02]
    return fuori + [{"kind": "isola", "points": piatti(antiorario(p))}]


def alberi(p, passo=8.0):
    """Posti per gli alberi nel mezzo dell'isola, ad almeno 'passo' metri l'uno dall'altro."""
    r = 0.0
    while not p.buffer(-(r + 0.25)).is_empty:
        r += 0.25
    if r < 0.5:
        return []
    dentro = p.buffer(-min(max(0.8 * r, 0.5), 2.5))
    dentro = p.buffer(-r) if dentro.is_empty else dentro
    fuori = []
    x0, y0, x1, y1 = dentro.bounds
    for i in range(int((x1 - x0) / 0.4) + 1):
        for j in range(int((y1 - y0) / 0.4) + 1):
            q = (x0 + i * 0.4, y0 + j * 0.4)
            if all(math.dist(q, o) >= passo for o in fuori) and dentro.distance(Point(q)) < 0.15:
                fuori.append(q)
    return fuori


def zebra(p):
    """Le strisce oblique di una zebratura: larghe 60 cm, una ogni 1,6 m, e il contorno."""
    r = p.minimum_rotated_rectangle.exterior.coords
    a, b = max(zip(r, r[1:]), key=lambda s: math.dist(*s))
    g = math.atan2(b[1] - a[1], b[0] - a[0]) + math.radians(45)
    u, n, c, m = (math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g)), p.centroid, math.sqrt(p.area) + p.length
    k = int(m / 1.6)
    return [q for i in range(-k, k + 1) for q in pezzi(p.intersection(LineString(
        [(c.x + n[0] * i * 1.6 + u[0] * s, c.y + n[1] * i * 1.6 + u[1] * s) for s in (-m, m)]).buffer(0.3, cap_style=2))) if q.area > 0.15]


def monumenti(d, mondo):
    """I luoghi col modello: portano già la loro aiuola."""
    cos0 = 111320 * math.cos(math.radians(mondo["origin"]["lat"]))
    fuori = []
    for p in mondo["pois"]:
        if p.get("town") != d["town"] or not os.path.exists(os.path.join(RES, "Landmarks", p["id"] + ".prefab")):
            continue
        o = p.get("offset") or {}
        x, y = o.get("x", 0), o.get("y", 0)
        if p.get("lat"):
            x, y = x + (p["lon"] - d["centerLon"]) * cos0, y + (p["lat"] - d["centerLat"]) * 110574
        fuori.append(Point(x, y))
    return fuori


def isole(d, mondo):
    vie = [w for w in d["ways"] if w["kind"] not in A_PIEDI + ("rail", "track") and len(w["points"]) >= 4]
    assi = [LineString(coppie(w["points"])) for w in vie]
    case = [Polygon(coppie(b["points"])).buffer(0) for b in d["buildings"] if len(b["points"]) >= 6]
    piazze = [Polygon(coppie(a["points"])).buffer(0) for a in d["areas"] if a["kind"] in ("piazza", "parcheggio") and len(a["points"]) >= 6]
    a_piedi = [LineString(coppie(w["points"])).buffer(w["width"] / 2 + 0.2) for w in d["ways"] if w["kind"] in A_PIEDI and len(w["points"]) >= 4]
    for s in d.get("segnali", []):
        if s["k"] == "strisce":
            for x, y, g, larga, _ in zip(*[iter(s["p"])] * 5):
                a = math.radians(g)
                u, m = (math.sin(a) * 2, math.cos(a) * 2), abs(larga) / 2 + 3
                a_piedi.append(Polygon([(x + i * u[0] + j * m * u[1] / 2, y + i * u[1] - j * m * u[0] / 2) for i, j in ((-1, -1), (-1, 1), (1, 1), (1, -1))]))
    t_vie, t_case, t_piazze, t_piedi = STRtree(assi), STRtree(case), STRtree(piazze), STRtree(a_piedi)
    modelli = monumenti(d, mondo)
    detta, vere = correzioni(d["town"]), misure(d["town"])
    a_foto = forme(d["town"])
    fuori = []
    piatti = lambda v: [round(c, 2) for q in v for c in q]
    for m in polygonize(unary_union(assi)):
        a_mano = detta("metti", m)
        if m.area > GRANDE or detta("togli", m) or any(m.contains(q) for q in modelli):
            continue
        vicine = t_vie.query(m.buffer(12))
        bordo = m.exterior.buffer(0.05)
        unico = sum(assi[i].intersection(bordo).length for i in vicine if vie[i].get("senso")) / m.exterior.length
        tondo = 4 * math.pi * m.area / m.exterior.length ** 2
        largo = 2 * m.area / m.exterior.length
        kind = "rotonda" if tondo > 0.8 and unico > 0.85 else "spartitraffico" if largo < 16 and tondo < 0.3 else "isola"
        if not a_mano:
            if unico < 0.85 or sum(case[i].intersection(m).area for i in t_case.query(m)) > 2:
                continue
            if sum(piazze[i].intersection(m).area for i in t_piazze.query(m)) > 0.3 * m.area:
                continue                                      # una piazza o un parcheggio col suo giro attorno
            if kind == "isola" and m.area > 1500:             # un isolato vuoto, un giardino pubblico: non sono spartitraffico
                continue
            if kind == "rotonda" and m.area > 4500:
                continue
        mia = next((v for v in vere if m.contains(v[0])), None)
        if mia:
            o = misurata(m, *mia[1:], [vie[i] for i in vicine], [assi[i].buffer(vie[i]["width"] / 2) for i in vicine])
            if detta("alberi", m):
                o[-1]["alberi"] = piatti(alberi(Polygon(coppie(o[-1].get("erba") or o[-1]["points"]))))
            fuori += o
            continue
        mia = next((q for q in a_foto if m.contains(q.centroid)), None)
        if mia:
            fuori += disegnata(m, mia, [vie[i] for i in vicine], [assi[i] for i in vicine])
            continue
        # quanto asfalto lasciare: tutto, se l'isola ci sta; se no si stringe
        if kind == "rotonda":                                 # solo l'anello: la testa tonda di una via che arriva non morde l'isola
            vicine = [i for i in vicine if assi[i].intersection(bordo).length > 0.5]
        for tetto in (99, 4.0, 3.5, 3.0, 2.5, CORSIA):
            asfalto = unary_union([assi[i].buffer(min(vie[i]["width"] / 2, tetto) if vie[i].get("senso") else vie[i]["width"] / 2) for i in vicine])
            g = m.difference(asfalto)
            g = g.buffer(-0.3).buffer(0.3)                    # via le schegge più strette di 60 cm, e gli spigoli tondi
            if g.area > 0.28 * m.area:
                break
        sopra = [a_piedi[i] for i in t_piedi.query(m)]
        if kind == "rotonda":                                 # le strisce davanti a un'uscita non la mordono: conta chi la attraversa
            sopra = [q for q in sopra if q.intersection(g).area > 0.5 * q.area or len(pezzi(g.difference(q))) > 1]
        g = g.difference(unary_union(sopra).buffer(0.1)) if sopra else g
        g = g.buffer(-0.3).buffer(0.3)
        for p in pezzi(g):
            if p.area < 1.5:
                continue
            p = Polygon(p.exterior).simplify(0.06)
            q = [c for c in p.exterior.coords[:-1]]
            if not p.exterior.is_ccw:
                q.reverse()
            if detta("dipinte", m):
                for z in zebra(p):
                    z = list(z.exterior.coords[:-1])
                    fuori.append({"kind": "zebra", "points": piatti(z if Polygon(z).exterior.is_ccw else z[::-1])})
                continue
            verde = not p.buffer(-0.8).is_empty and p.area > (45 if kind == "isola" else 14) and not detta("pietra", m)
            o = {"kind": kind, "points": piatti(q)}
            if verde:                                         # l'erba comincia dopo il cordolo
                e = max(pezzi(p.buffer(-0.25)), key=lambda e: e.area).simplify(0.05).exterior
                o["erba"] = piatti(list(e.coords)[:-1] if e.is_ccw else list(e.coords)[:0:-1])
            if detta("alberi", m):
                o["alberi"] = piatti(alberi(p))
            fuori.append(o)
    return fuori


def lavora(paese):
    f = os.path.join(RES, "towns", paese + ".json")
    d = json.load(open(f, encoding="utf-8"))
    mondo = json.load(open(os.path.join(RES, "world.json"), encoding="utf-8"))
    nuove = isole(d, mondo)
    if "--foto" not in sys.argv:
        tutte = STRtree(ing := [Polygon(coppie(i["points"])) for i in nuove if i["kind"] not in ("zebra", "asfalto")]) if nuove else None
        tolti = 0
        if nuove:                                             # niente auto parcheggiate sopra un'isola
            s, resta = d.get("stalli", []), []
            for i in range(0, len(s) - 2, 3):
                a = math.radians(s[i + 2])
                auto = LineString([(s[i] - math.sin(a) * 1.8, s[i + 1] - math.cos(a) * 1.8), (s[i] + math.sin(a) * 1.8, s[i + 1] + math.cos(a) * 1.8)]).buffer(0.9)
                if any(ing[k].intersects(auto) for k in tutte.query(auto)):
                    tolti += 1
                else:
                    resta += s[i:i + 3]
            if tolti:
                d["stalli"] = resta
        if nuove or "isole" in d:
            d["isole"] = nuove
            json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print(f"{paese:18s}" + "  ".join(f"{k} {sum(i['kind'] == k for i in nuove):3d}" for k in ("rotonda", "spartitraffico", "isola"))
              + f"  alberi {sum(len(i.get('alberi', [])) // 2 for i in nuove):3d}"
              + (f"  ({tolti} posti auto tolti)" if tolti else ""), flush=True)
    return d, nuove


def disegna(cartella, paese, x, y, mezzo):
    from PIL import ImageDraw
    import controlla_aerea as ca
    os.makedirs(os.path.join(cartella, "cache"), exist_ok=True)
    d, nuove = lavora(paese)
    k = 111320 * math.cos(math.radians(40.17))
    im = ca.foto(cartella, 2019, d["centerLat"] + y / 110574, d["centerLon"] + x / k, mezzo, k)
    L = im.width
    px = lambda q: ((q[0] - x + mezzo) / (2 * mezzo) * L, (mezzo - q[1] + y) / (2 * mezzo) * L)
    g = ImageDraw.Draw(im)
    for w in d["ways"]:
        if w["kind"] not in A_PIEDI:
            g.line([px(q) for q in coppie(w["points"])], fill=(255, 220, 0) if w.get("senso") else (255, 120, 0), width=1)
    for i in nuove:
        p = [px(q) for q in coppie(i["points"])]
        g.line(p + p[:1], fill={"rotonda": (255, 0, 0), "spartitraffico": (0, 200, 255), "isola": (255, 0, 255), "zebra": (255, 255, 255), "asfalto": (90, 90, 90)}[i["kind"]], width=2)
    f = os.path.join(cartella, f"isole_{paese}_{x:.0f}_{y:.0f}.jpg")
    im.save(f, quality=90)
    print(f)


if __name__ == "__main__":
    arg = sys.argv[1:]
    if "--foto" in arg:
        i = arg.index("--foto")
        cartella, paese = arg[i + 1:i + 3]
        x, y, mezzo = (float(v) for v in (arg[i + 3:i + 6] or (0, 0, 200)))
        disegna(cartella, paese, x, y, mezzo)
    else:
        paesi = arg or sorted(os.path.basename(f)[:-5] for f in glob.glob(os.path.join(RES, "towns", "*.json")))
        with Pool() as squadra:
            for _ in squadra.imap(lavora, paesi):
                pass
