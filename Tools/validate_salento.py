#!/usr/bin/env python3
"""
Controlla i dati del Salento senza aprire Unity:
  - world.json: città, strade e luoghi (POI) coerenti, città dentro la costa
  - missioni: luoghi esistenti, prerequisiti esistenti, tipi di passo validi, tag usati prima di essere creati
              o dopo il loro 'despawn', modelli di veicoli e personaggi che esistono, timer lasciati accesi
  - ferrovia: nessun binario di servizio contro le salite della linea di corsa verso i ponti
  - il campo "modello" di un luogo: il modello deve esistere (Landmarks/ oppure Props/<modello>.json)
  - Docs/Salento/MODELLI_ELENCO.md: ogni modello di un luogo presente su disco deve esserci
  - VeicoliLontani: ogni veicolo ha la versione da lontano, fatta dal modello che c'è adesso
  - impostazioni e shader: niente che si veda nell'editor e sparisca nel gioco costruito (foschia, oggetti ripetuti, rilievi)

Uso:  python3 Tools/validate_salento.py
"""
import glob
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fontane  # noqa: E402
import genera_gym  # noqa: E402
import pezzi_officina  # noqa: E402
import veicoli_lontani  # noqa: E402
import vernici_officina  # noqa: E402
import zona  # noqa: E402
from proiezione import Proiezione  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento")
RES_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources")
HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$")
STEP_TYPES = {"dialogue", "goto", "deliver", "spawnVehicle", "enterVehicle", "spawnPeds", "killAll", "protect",
              "escape", "wait", "timer", "clearTimer", "setHour", "giveWeapon", "despawn", "attack", "message", "bet", "heal", "chase", "playAs", "incendio", "fuochiArtificio", "scoppio"}
LANDMARKS = {"", None, "insegna", "negozio", "piazza", "chiesa", "basilica", "cappella", "guglia", "castello", "faro", "stazione", "aeroporto", "pista",
             "pasticceria", "bar", "palazzo", "casa", "mercato", "frantoio", "fornace", "masseria", "porto",
             "cava", "pineta", "quercia", "giardino", "porta", "caserma"}

errors, warnings = [], []
vuoto_in = []        # (luogo, missione) del campo interno.vuoto
with open(os.path.join(ROOT, "personaggi.json"), encoding="utf-8") as _f:
    MODELLI_PERSONE = {c.get("model") for c in json.load(_f)["personaggi"]}


# quelle che sanno disegnare World/Natura.cs e OsmTownBuilder.cs
FORME_MONUMENTI = {"statua", "busto", "stele", "croce", "colonna", "obelisco", "scultura", "targa", "caduti"}


def point_in_poly(poly, x, y):
    inside = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def binari_contro_salite(world):
    """Binari di servizio (a terra) che finiscono dentro o contro le salite della linea di corsa verso i ponti."""
    percorso = os.path.join(RES_ROOT, "Salento", "strade.json")
    if not os.path.exists(percorso):
        return
    celle = {}      # punti del binario rialzato di almeno mezzo metro, uno al metro, a celle di 10 m
    for r in json.load(open(percorso, encoding="utf-8"))["roads"]:
        v, s = r.get("rialzi") or [], 0.0
        if r["id"] != "ferrovia" or not v:
            continue
        luci = [(v[i] - v[i + 1], v[i] + v[i + 1]) for i in range(0, len(v), 2)]
        p = list(zip(r["points"][::2], r["points"][1::2]))
        for a, b in zip(p, p[1:]):
            n = math.dist(a, b)
            for k in range(max(1, math.ceil(n))):
                q = k / max(1, math.ceil(n))
                su = max(0.0, 1 - min(max(0.0, da - s - n * q, s + n * q - al) for da, al in luci) / 120)     # Ferrovia.Rampa
                if 5.1 * su * su * (3 - 2 * su) > 0.5:                                                      # Ferrovia.Alto
                    x, z = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
                    celle.setdefault((int(x // 10), int(z // 10)), []).append((x, z))
            s += n
    gioco = Proiezione(world).gioco
    for t in world["towns"]:
        f = os.path.join(RES_ROOT, "Salento", "towns", t["id"] + ".json")
        if not os.path.exists(f):
            continue
        cx, cz = gioco(t["lat"], t["lon"])
        for w in json.load(open(f, encoding="utf-8"))["ways"]:
            if w["kind"] != "rail":
                continue
            p = list(zip(w["points"][::2], w["points"][1::2]))
            for a, b in zip(p, p[1:]):
                n = max(1, math.ceil(math.dist(a, b)))
                punti = [(cx + a[0] + (b[0] - a[0]) * k / n, cz + a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
                male = next(((x, z) for x, z in punti for i in (-1, 0, 1) for j in (-1, 0, 1)
                             for c in celle.get((int(x // 10) + i, int(z // 10) + j), ()) if math.dist(c, (x, z)) < 3.9), None)
                if male:
                    errors.append(f"towns/{t['id']}.json: un binario di servizio finisce contro la salita della ferrovia a "
                                  f"[{male[0]:.0f}, {male[1]:.0f}] (metti lo scalo in Tools/sorgenti/ferrovia.json e rilancia ferrovia.py)")
                    break


def solo_nell_editor():
    """I materiali nascono dal codice e la scena salvata è vuota: costruendo l'eseguibile Unity crede inutili nebbia, oggetti ripetuti e rilievi,
    e li scarta. Nell'editor non si nota niente."""
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    grafica = open(os.path.join(base, "ProjectSettings", "GraphicsSettings.asset"), encoding="utf-8").read()
    for voce, cosa in (("m_FogStripping: 1", "la foschia"), ("m_FogKeepLinear: 1", "la foschia"), ("m_InstancingStripping: 2", "gli oggetti ripetuti (alberi, lampioni, muretti)")):
        if not re.search(rf"^  {voce}$", grafica, re.M):
            errors.append(f"GraphicsSettings.asset: serve '{voce}', se no il gioco costruito perde {cosa}")
    dichiarate = set()
    for nome in sorted(os.listdir(ROOT)):
        if nome.endswith(".shader"):
            for riga in open(os.path.join(ROOT, nome), encoding="utf-8"):
                m = re.match(r"\s*#pragma (shader_feature|multi_compile)(?:_local)?\s+(.*)", riga)
                if m and m[1] == "shader_feature":
                    errors.append(f"{nome}: 'shader_feature {m[2].strip()}' sparisce nel gioco costruito, serve 'multi_compile_local _ {m[2].strip()}'")
                elif m:
                    dichiarate.update(m[2].split())
    scripts = os.path.join(base, "Assets", "Salento", "Scripts")
    m = re.search(r"s_dalCodice = \{([^}]*)\}", open(os.path.join(scripts, "Editor", "VariantiShader.cs"), encoding="utf-8").read())
    dichiarate.update(re.findall(r'"(\w+)"', m[1]))
    for cartella, _, file in os.walk(scripts):
        for nome in file:
            if nome.endswith(".cs"):
                for k in re.findall(r'EnableKeyword\("(\w+)"\)', open(os.path.join(cartella, nome), encoding="utf-8-sig").read()):
                    if k not in dichiarate:
                        errors.append(f"{nome}: accende {k}, che nel gioco costruito verrebbe scartata: va aggiunta a s_dalCodice in Editor/VariantiShader.cs")


def confine(world):
    """La linea dove finisce la mappa (World/Confine.cs): i capi in mare, paesi e luoghi dentro, e una strada la attraversa al massimo una volta."""
    linea = [(p["lat"], p["lon"]) for p in world.get("confine", [])]
    if not linea:
        return
    pro = Proiezione(world)
    costa = [pro.gioco(c["lat"], c["lon"]) for c in world["coastline"]]
    fitta = [pro.gioco(a[0] + (b[0] - a[0]) * k / 400, a[1] + (b[1] - a[1]) * k / 400) for a, b in zip(linea, linea[1:]) for k in range(400)]
    fitta.append(pro.gioco(*linea[-1]))
    for x, z in (fitta[0], fitta[-1]):
        if point_in_poly(costa, x, z):
            errors.append("world.json: 'confine' deve cominciare e finire in mare")
    (x0, z0), (x1, z1) = fitta[0], fitta[-1]
    dentro = [(x0 + 50000, z0)] + fitta + [(x1, z1 - 50000), (x0 + 50000, z1 - 50000)]      # la mappa resta a sinistra della linea

    def margine(x, z):
        """Metri dalla linea, negativi se si è già fuori."""
        d = min(math.hypot(x - a, z - b) for a, b in fitta)
        return d if point_in_poly(dentro, x, z) else -d

    for t in world["towns"]:
        m = margine(*pro.gioco(t["lat"], t["lon"])) - max([t["radius"]] + [math.hypot(x, y) + r for x, y, r in zip(*[iter(t.get("lobi", []))] * 3)])
        if m < 100:
            errors.append(f"world.json: {t['id']} è a {m:.0f} m dal confine della mappa, ne servono 100")
    for p in world["pois"]:
        if not p.get("town") and "lat" in p and margine(*pro.gioco(p["lat"], p["lon"])) < 60:
            errors.append(f"world.json: il luogo {p['id']} è addosso al confine della mappa, o fuori")
    for r in json.load(open(os.path.join(ROOT, "strade.json"), encoding="utf-8"))["roads"]:
        lato = [point_in_poly(dentro, x, z) for x, z in zip(r["points"][::2], r["points"][1::2])]
        passi = sum(a != b for a, b in zip(lato, lato[1:]))
        massimo = 2 if r["id"] == "ferrovia" and not lato[0] and not lato[-1] else 1      # una linea può uscire dai due capi (Brindisi e Manduria)
        if passi > massimo or not any(lato):
            errors.append(f"strade.json: {r['id']} attraversa il confine della mappa {passi} volte (al massimo {massimo}: lì ci va il cantiere)")


def problemi_acqua(f, di_paese=False):
    """che cosa non va nell'acqua di una fontana (campo "fontana" di un luogo, o "acqua" in fontane.json). Quelle dei paesi possono anche stare ferme e
    avere una vasca di qualsiasi forma: la superficie la prepara Tools/modelli/fontane.py e il gioco la taglia a triangoli."""
    try:
        voci = lambda c: [[float(n) for n in v.split(",")] for v in f[c].split(";")] if f.get(c) else []
        getti, fari = voci("getti"), voci("fari")
        if f["raggio"] <= 0 or any(len(g) != 2 for g in getti) or any(len(x) != 3 for x in fari):
            return ["fontana con raggio nullo, o getti non 'x,d' o fari non 'x,d,raggio'"]
        if any(math.hypot(*q[:2]) >= f["raggio"] for q in getti + ([] if di_paese else fari)):
            return ["un getto o un faro della fontana cade fuori dalla vasca"]
        giro = voci("specchio")
        if giro and (len(giro) < 3 or any(len(q) != 2 for q in giro)):
            return ["lo specchio d'acqua della fontana vuole almeno tre punti 'x,d'"]
        if giro and not di_paese and len({a[0] * b[1] - a[1] * b[0] > 0 for a, b in zip(giro, giro[1:] + giro[:1])}) != 1:
            return ["il contorno dell'acqua della fontana torna indietro visto dal centro"]     # il gioco lo disegna a ventaglio
        if getti and f["ugello"] <= f["acqua"]:
            return ["gli ugelli della fontana sono sott'acqua"]
        # fontane a più vasche (World/Fontana.Coppe.cs): quanti numeri per voce, e niente acqua che cade in su
        quanti = {"specchi": 4, "zampilli": 5, "archi": 7, "veli": 5, "luce": 4, "coloreFari": 3, "lampade": 4, "acceso": 6}
        storte = [c for c, n in quanti.items() if any(len(v) != n for v in voci(c))]
        if storte:
            return [f"fontana, voci con troppi o pochi numeri in {', '.join(storte)}"]
        if not di_paese and not getti and not voci("zampilli") and not voci("veli") and not voci("archi"):
            return ["fontana senza acqua che scorre (getti, zampilli, veli o archi)"]
        if any(v[2] <= v[4] for v in voci("veli")) or any(a[2] + a[6] <= a[5] or a[6] < 0 for a in voci("archi")):
            return ["un velo o un arco della fontana cade più in alto di dove parte"]
        if f.get("acceso") and (f.get("accesoFile", 0) < 2 or len(voci("acceso")) % (5 * f["accesoFile"])
                                or not os.path.exists(os.path.join(RES_ROOT, "Salento", "Textures", str(f.get("accesoTex")) + ".png"))):
            return ["quello che i faretti illuminano (\"acceso\") non fa strisce intere da cinque punti, o manca la sua texture"]
        if len(voci("luce")) > 4:
            return ["la fontana ha più di quattro luci"]
        if any(z[2] <= f["acqua"] or z[3] <= 0 or z[4] <= 0 for z in voci("zampilli")):
            return ["uno zampillo della fontana è sott'acqua o non ha misura"]
    except (KeyError, ValueError, AttributeError) as e:
        return [f"campo fontana scritto male ({e!r})"]
    return []


def rotatorie():
    """Le rotatorie fra i paesi stanno su un incrocio di strade.json, e le corsie si attaccano a strade e anello."""
    f = os.path.join(ROOT, "rotatorie.json")
    if not os.path.exists(f):
        errors.append("manca rotatorie.json (lancia Tools/rotatorie.py)")
        return
    linee = [(r, list(zip(r["points"][::2], r["points"][1::2]))) for r in json.load(open(os.path.join(ROOT, "strade.json"), encoding="utf-8"))["roads"]]
    for r in json.load(open(f, encoding="utf-8"))["rotatorie"]:
        dove, c = f"rotatorie.json: {r['x']:.0f}, {r['z']:.0f}", (r["x"], r["z"])
        qui = {}
        for s, p in linee:
            for j, q in enumerate(p):
                if math.dist(q, c) < 0.05:
                    qui[s["id"]] = qui.get(s["id"], 0) + (0 < j) + (j < len(p) - 1)
        if sum(qui.values()) < 3 or sum(qui.values()) != len(r["bracci"]):
            errors.append(f"{dove}: {len(r['bracci'])} bracci, ma le strade che ci arrivano sono {sum(qui.values())} (rilancia Tools/rotatorie.py)")
        anello = list(zip(r["anello"][::2], r["anello"][1::2]))
        for b in r["bracci"]:
            capi = [(b[k][:2], b[k][-2:]) if k == "entra" else (b[k][-2:], b[k][:2]) for k in ("entra", "esce") if k in b]
            if not capi or any(math.dist(a, (b["x"], b["z"])) > 0.05 or min(math.dist(e, q) for q in anello) > 0.05 for a, e in capi):
                errors.append(f"{dove}: il braccio {b['strada']} è staccato (rilancia Tools/rotatorie.py)")


def main():
    world = json.load(open(os.path.join(ROOT, "world.json"), encoding="utf-8"))
    shops_path = os.path.join(ROOT, "negozi.json")
    if os.path.exists(shops_path):
        world["pois"] += json.load(open(shops_path, encoding="utf-8"))["pois"]
    towns = {t["id"]: t for t in world["towns"]}
    pois = {p["id"]: p for p in world["pois"]}
    coast = [(c["lon"], c["lat"]) for c in world["coastline"]]

    binari_contro_salite(world)
    confine(world)
    rotatorie()
    solo_nell_editor()
    dup = set(towns) & set(pois)
    if dup:
        errors.append(f"id usati sia per città che per POI: {dup}")

    seg = json.load(open(os.path.join(RES_ROOT, "Salento", "segnali.json"), encoding="utf-8"))
    segni = {s["k"] for s in seg["segni"]} | {"paese", "fine_paese", "strisce", "delineatore", "cono"}
    terra = {s["k"] for s in seg["terra"]} | {"bianco", "giallo", "blu", "nero"}

    def scritta(stile, cap, testo):
        """Pannello o targa: stile conosciuto, altezza sensata, tutte le lettere disegnate."""
        return stile in seg["stili"] and 0.03 <= float(cap) <= 0.4 and set(testo) <= set(seg["lettere"] + "|")

    def controlla_segnali(nome, dati, rilancia):
        for s in dati.get("segnali", []):
            p = s["k"][1:].split("|") if s["k"][0] == "=" else None
            if len(s["p"]) % 5 or not (len(p) == 3 and scritta(*p) if p else s["k"] in segni):
                errors.append(f"{nome}: segnale sbagliato '{s['k']}' (rilancia genera_segnali.py e {rilancia})")
        for s in dati.get("terra", []):
            if s["k"] not in terra or len(s["p"]) % 5 or any(v <= 0 for i, v in enumerate(s["p"]) if i % 5 > 2):
                errors.append(f"{nome}: vernice a terra sbagliata '{s['k']}' (rilancia genera_segnali.py e {rilancia})")
        for s in dati.get("targhe", []):
            p = s["k"].split("|")
            if len(s["p"]) % 4 or not (scritta(*p, s["t"]) if len(p) == 2 else s["k"] in segni):
                errors.append(f"{nome}: targa sbagliata '{s['k']}' '{s['t']}' (rilancia genera_segnali.py e {rilancia})")

    f = os.path.join(RES_ROOT, "Salento", "segnali_strade.json")
    if os.path.exists(f):
        controlla_segnali("segnali_strade.json", json.load(open(f, encoding="utf-8")), "segnali_strade.py")
    else:
        errors.append("manca segnali_strade.json (lancia Tools/segnali_strade.py)")
    for t in world["towns"]:
        f = os.path.join(RES_ROOT, "Salento", "towns", t["id"] + ".json")
        dati = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
        controlla_segnali(f"towns/{t['id']}.json", dati, "viabilita.py")
        ax, ay = (t.get("arrivo") or {}).get("x", 0), (t.get("arrivo") or {}).get("y", 0)
        for b in dati["buildings"]:
            giro = list(zip(b["points"][::2], b["points"][1::2]))
            if sum((y > ay) != (v > ay) and ax < (u - x) * (ay - y) / (v - y) + x for (x, y), (u, v) in zip(giro, giro[1:] + giro[:1])) % 2:
                errors.append(f"world.json: l'arrivo di {t['id']} cade dentro una casa: spostalo su una via o una piazza")
                break
        if len(dati.get("stalli", [])) % 3:
            errors.append(f"towns/{t['id']}.json: posti auto sbagliati (rilancia Tools/viabilita.py)")
        errors.extend(f"towns/{t['id']}.json: {e} (Tools/fontane.py {t['id']})" for e in fontane.problemi(t["id"], dati)[0])
        for o in dati.get("oggetti", []):
            if o["kind"] == "monumento" and o.get("forma") not in FORME_MONUMENTI:
                errors.append(f"towns/{t['id']}.json: monumento senza una forma conosciuta a {o['x']}, {o['y']} (rilancia Tools/monumenti.py)")
        if len(dati.get("svolte", [])) % 6 or any(w.get("senso", 0) not in (-1, 0, 1) for w in dati.get("ways", [])):
            errors.append(f"towns/{t['id']}.json: svolte o sensi unici sbagliati (rilancia Tools/viabilita.py)")
        for s in dati.get("semafori", []):
            b = s["bracci"]
            if not b or len(b) % 6 or any(abs(b[i + 2] ** 2 + b[i + 3] ** 2 - 1) > 0.05 or b[i + 5] not in (0, 1) for i in range(0, len(b) - 5, 6)):
                errors.append(f"towns/{t['id']}.json: semaforo sbagliato a {s['x']}, {s['y']} (rilancia Tools/viabilita.py)")
        # verde vero dentro il paese (Natura.cs)
        n = dati.get("natura")
        if n and (sum(n["tratti"][1::2]) != n["lato"] ** 2 or any(not 0 <= c <= 9 for c in n["tratti"][::2]) or n["lato"] * n["cella"] / 2 % 14):
            errors.append(f"towns/{t['id']}.json: mappa del verde sbagliata (rilancia Tools/natura_paesi.py)")
        if len(dati.get("piante", [])) % 4 or any(s["kind"] not in ("sentiero", "gradini", "scalinata", "cascata") or len(s["points"]) < 4 or s["width"] <= 0
                                                  for s in dati.get("sentieri", [])):
            errors.append(f"towns/{t['id']}.json: piante o sentieri sbagliati (rilancia Tools/natura_paesi.py)")
        # nei paesi di mare vale la costa vera della maschera: il centro può stare sul porto (Leuca)
        if not t.get("coastal") and not point_in_poly(coast, t["lon"], t["lat"]):
            errors.append(f"città '{t['id']}' fuori dalla costa")

    # le fontane vere dei paesi (Tools/modelli/fontane.py, World/Fontana.Paesi.cs): il modello, l'acqua, e che ognuna sia al suo posto
    messe = {v["id"]: v for v in json.load(open(fontane.SORGENTE, encoding="utf-8"))["fontane"]}
    fatte = json.load(open(os.path.join(RES_ROOT, "Salento", "fontane.json"), encoding="utf-8"))["fontane"]
    for i in sorted(set(messe) ^ {v["id"] for v in fatte}):
        errors.append(f"fontane.json: '{i}' manca dal gioco o dall'elenco in Tools/sorgenti/fontane (rilancia Tools/modelli/fontane.py)")
    for v in fatte:
        if not os.path.exists(os.path.join(RES_ROOT, "Salento", "Props", v["id"] + ".json")):
            errors.append(f"fontane.json: manca il modello Props/{v['id']}.json (rilancia Tools/modelli/fontane.py)")
        errors.extend(f"fontane.json: {v['id']}: {e}" for a in v["acqua"] for e in problemi_acqua(a, True))
        m = messe.get(v["id"])
        if m and not any(o.get("forma") == v["id"] for o in json.load(open(os.path.join(RES_ROOT, "Salento", "towns", m["paese"] + ".json"), encoding="utf-8"))["oggetti"]):
            errors.append(f"towns/{m['paese']}.json: manca la fontana '{v['id']}' (lancia Tools/fontane.py {m['paese']})")

    # città troppo vicine (alla scala della mappa gli abitati si sovrapporrebbero)
    pro = Proiezione(world)
    tl = world["towns"]
    for i in range(len(tl)):
        for j in range(i + 1, len(tl)):
            (ax, az), (bx, bz) = pro.gioco(tl[i]["lat"], tl[i]["lon"]), pro.gioco(tl[j]["lat"], tl[j]["lon"])
            d = min(math.dist((ax + a, az + b), (bx + e, bz + f)) - r - s for a, b, r in zona.cerchi(tl[i]) for e, f, s in zona.cerchi(tl[j]))
            if d < 0:
                warnings.append(f"'{tl[i]['id']}' e '{tl[j]['id']}' si sovrappongono (di {-d:.0f} m)")
    nomi = [f["id"] for t in tl for f in t.get("frazioni") or [t]]
    for t in tl:
        for f in t.get("frazioni", []):                    # più località nella stessa zona: nomi e cartelli separati
            if nomi.count(f["id"]) > 1 or not f.get("name") or zona.fuori(t, f["x"], f["y"]) > 0:
                errors.append(f"città '{t['id']}': frazione '{f['id']}' doppia, senza nome o fuori dalla zona")

    for p in world["pois"]:
        if p.get("town") and p["town"] not in towns:
            errors.append(f"POI '{p['id']}': città '{p['town']}' inesistente")
        if not p.get("town") and not (p.get("lat") and p.get("lon")):
            errors.append(f"POI '{p['id']}': servono 'town' oppure lat/lon")
        if p.get("landmark") not in LANDMARKS:
            warnings.append(f"POI '{p['id']}': landmark '{p.get('landmark')}' non gestito da LandmarkBuilder")
        if p.get("lastricato"):                    # piazzale del modello, dove le auto non alzano polvere (SalentoWorld.InPiazza)
            try:
                punti = [tuple(map(float, q.split(","))) for q in p["lastricato"].split(";")]
            except ValueError:
                punti = []
            if len(punti) < 3 or any(len(q) != 2 for q in punti):
                errors.append(f"POI '{p['id']}': \"lastricato\" vuole almeno tre punti \"x,z;x,z;x,z\"")
        if p.get("fontana"):                       # acqua viva nella vasca (World/Fontana.cs)
            errors.extend(f"POI '{p['id']}': {e}" for e in problemi_acqua(p["fontana"]))

        if p.get("interno"):                       # locale in cui si entra (World/Interno.cs)
            q = p["interno"]
            try:
                stanze = [[float(n) for n in v.split(",")] for v in q["stanza"].split(";")]        # una o più, separate da ';'
                if any(len(s) != 6 or s[0] >= s[1] or s[2] >= s[3] or not s[4] + 2 < s[5] for s in stanze):
                    errors.append(f"POI '{p['id']}': la stanza dell'interno è \"x0,x1,z0,z1,pavimento,soffitto\", col soffitto almeno 2 m sopra il pavimento")
                else:
                    dentro = lambda x, z, y=None: any(s[0] < x < s[1] and s[2] < z < s[3] and (y is None or s[4] < y < s[5]) for s in stanze)
                    punti = [(k, q[k].split(",")) for k in ("banco", "cella") if q.get(k)]       # cella: dove ci si sveglia dopo l'arresto
                    for v in filter(None, q.get("persone", "").split(";")):
                        chi, dove = v.split(":")
                        dove = dove.split(",")
                        if len(dove) not in (3, 4) or dove[3:] not in ([], ["seduto"]):
                            errors.append(f"POI '{p['id']}': persona dell'interno scritta male: '{v}' (modello[/riserva]:x,z,giro[,seduto])")
                        float(dove[2])
                        for m in chi.split("/"):
                            if int(m) not in MODELLI_PERSONE:
                                errors.append(f"POI '{p['id']}': persona dell'interno con modello {m} che non è in personaggi.json")
                        punti.append((f"persona {chi}", dove))
                    for nome, xz in punti:
                        if not dentro(float(xz[0]), float(xz[1])):
                            errors.append(f"POI '{p['id']}': interno, '{nome}' cade fuori dalla stanza")
                    if q.get("servizio"):              # dove si serve con le mani (Missions/AlBanco.cs)
                        x, piano, davanti, dietro = (float(n) for n in q["servizio"].split(","))
                        pav = next((s[4] for s in stanze if s[0] < x < s[1] and s[2] < davanti - 0.4 < s[3]), None)
                        if pav is None or not dentro(x, dietro + 0.3) or not 0.8 < piano - pav < 1.2 or not 0.4 < dietro - davanti < 0.9:
                            errors.append(f"POI '{p['id']}': interno, 'servizio' è \"x,piano,davanti,dietro\" di un bancone alto 0,8-1,2 m e profondo 0,4-0,9, con posto davanti e dietro")
                        if not any(len(d) == 3 and abs(float(d[0]) - x) < 1.5 and dietro < float(d[1]) < dietro + 1.5 for n, d in punti if n != "banco"):
                            errors.append(f"POI '{p['id']}': interno, al 'servizio' non c'è nessuno in piedi dietro al bancone")
                    luci = [[float(n) for n in v.split(",")] for v in q.get("luci", "").split(";") if v]
                    if any(len(l) != 3 or not dentro(l[0], l[2], l[1]) for l in luci):
                        errors.append(f"POI '{p['id']}': una lampada dell'interno non è \"x,altezza,z\" o cade fuori dalla stanza")
                    if len(luci) > 4 * len(stanze):
                        warnings.append(f"POI '{p['id']}': {len(luci)} lampade per {len(stanze)} stanze: se ne accendono solo quattro alla volta")
                    vuoto_in.extend((p["id"], m) for m in q.get("vuoto", "").split(",") if m)
            except (KeyError, ValueError, AttributeError, IndexError) as e:
                errors.append(f"POI '{p['id']}': campo interno scritto male ({e!r})")

        if p.get("cascata"):                       # acqua che scorre a certe ore (World/Cascata.cs)
            k = p["cascata"]
            pezzo = os.path.join(ROOT, "Props", str(k.get("acqua")) + ".json")
            if not os.path.exists(pezzo):
                errors.append(f"POI '{p['id']}': la cascata usa il pezzo '{k.get('acqua')}', che non c'è in Props/")
            else:
                nomi_acqua = {m["name"] for m in json.load(open(pezzo, encoding="utf-8"))["materials"]}
                if not nomi_acqua <= {"ferma", "schiuma", "velo", "bolle"} or not nomi_acqua - {"ferma"}:
                    errors.append(f"POI '{p['id']}': materiali dell'acqua sconosciuti in '{k['acqua']}': {sorted(nomi_acqua)}")
            if not (0 <= k.get("dalle", -1) <= 24 and 0 <= k.get("alle", -1) <= 24) or k["dalle"] == k["alle"]:
                errors.append(f"POI '{p['id']}': orari della cascata sbagliati (da 0 a 24, diversi fra loro)")
            for campo, quanti in (("fari", 3), ("tonfi", 4)):
                if any(not re.fullmatch(r"-?\d+(\.\d+)?(,-?\d+(\.\d+)?){%d}" % (quanti - 1), v) for v in k.get(campo, "").split(";") if v):
                    errors.append(f"POI '{p['id']}': '{campo}' della cascata vuole {quanti} numeri per punto")

    for r in world["roads"]:
        for s in r["towns"]:
            if s not in towns and s not in pois:
                errors.append(f"strada '{r['id']}': tappa '{s}' inesistente")

    if world.get("startPoi") not in pois:
        errors.append(f"startPoi '{world.get('startPoi')}' inesistente")

    # --- affluenza.json: curve di 24 ore fra 0 e 1 (World/Affluenza.cs)
    try:
        aff = json.load(open(os.path.join(ROOT, "affluenza.json"), encoding="utf-8"))
        for k in ("casa", "negozi", "bar", "tavole", "passeggio"):
            if len(aff["curve"][k]) != 24 or not all(0 <= v <= 1 for v in aff["curve"][k]):
                errors.append(f"affluenza.json: la curva '{k}' vuole 24 numeri fra 0 e 1")
            if aff["peso"][k] < 0:
                errors.append(f"affluenza.json: il peso di '{k}' è negativo")
        if len(aff["strade"]) != 4 or min(aff["raggio"], aff["raggioCentro"], aff["pieno"], aff["esponente"], aff["contrasto"]) <= 0 or not (aff["parole"]["bar"] and aff["parole"]["tavole"]):
            errors.append("affluenza.json: servono 4 strade, le parole di bar e tavole, e raggio, pieno, esponente e contrasto sopra zero")
    except (OSError, KeyError, TypeError, json.JSONDecodeError) as e:
        errors.append(f"affluenza.json non si legge ({e!r})")

    # --- andature.json: ogni andatura ha le sue clip e una velocità possibile (Core/Andature.cs, Tools/andature_100style.py)
    andature = {"normale"}
    try:
        for a in json.load(open(os.path.join(ROOT, "andature.json"), encoding="utf-8"))["andature"]:
            if a["id"] in andature:
                errors.append(f"andature.json: '{a['id']}' è doppia")
            andature.add(a["id"])
            for k in ("fermo", "passo", "corsa", "parla"):
                if (k in a or k in ("fermo", "passo")) and not os.path.exists(os.path.join(ROOT, "Personaggi", "Clip", f"{a.get(k)}.anim")):
                    errors.append(f"andature.json: '{a['id']}' non ha la clip '{k}' in Personaggi/Clip")
            if not 0.2 <= a["velocita"] <= 3 or ("corsa" in a) != ("velocitaCorsa" in a) or a.get("velocitaCorsa", 9) <= a["velocita"]:
                errors.append(f"andature.json: '{a['id']}' ha una velocità che non torna")
    except (OSError, KeyError, json.JSONDecodeError) as e:
        errors.append(f"andature.json non si legge ({e!r})")

    # --- gesti.json: ogni gesto dei dialoghi ha la clip e lo stato nel controller (Core/Gesti.cs, Tools/gesti_rocketbox.py)
    with open(os.path.join(ROOT, "Personaggi", "Personaggio.controller"), encoding="utf-8") as fh:
        controller = fh.read()
    stati = set(re.findall(r"\nAnimatorState:\n(?:  .*\n)*?  m_Name: (.+)\n", controller))
    clip = set()
    for f in glob.glob(os.path.join(ROOT, "Personaggi", "Clip", "*.anim.meta")):
        clip |= set(re.findall(r"^guid: (\w+)", open(f, encoding="utf-8").read(), re.M))
    for pezzo in controller.split("\n--- "):
        for g in re.findall(r"m_Motion: \{fileID: 7400000, guid: (\w+)", pezzo):
            if g not in clip:
                errors.append(f"Personaggio.controller: '{re.search('m_Name: (.*)', pezzo).group(1)}' usa una clip che in Personaggi/Clip non c'è")
    try:
        gesti = json.load(open(os.path.join(ROOT, "gesti.json"), encoding="utf-8"))["gesti"]
        for g in gesti:
            if g["id"] not in stati and g["chi"] != "fermo":
                errors.append(f"gesti.json: '{g['id']}' non è uno stato di Personaggio.controller (rilancia Tools/gesti_rocketbox.py --controller)")
            if not os.path.exists(os.path.join(ROOT, "Personaggi", "Clip", g["clip"] + ".anim")):
                errors.append(f"gesti.json: '{g['id']}' non ha la clip '{g['clip']}' in Personaggi/Clip")
            if g["chi"] not in ("parla", "ascolta", "mossa", "attesa", "posa", "fermo") or (g["chi"] != "posa" and (g["chi"] in ("mossa", "attesa")) != ("durata" in g)):
                errors.append(f"gesti.json: '{g['id']}' ha 'chi' o 'durata' che non tornano")
        for chi, umore in (("parla", None), ("ascolta", None), ("mossa", "si"), ("mossa", "no"), ("mossa", "boh"), ("attesa", None), ("fermo", None)):
            for lei in (False, True):
                if not any(g["chi"] == chi and g.get("umore") == umore and g["id"].endswith("_lei") == lei for g in gesti):
                    errors.append(f"gesti.json: nessun gesto '{chi}' {umore or 'normale'} per {'le donne' if lei else 'gli uomini'}")
    except (OSError, KeyError, json.JSONDecodeError) as e:
        errors.append(f"gesti.json non si legge ({e!r})")
    azioni = stati | {"andatura", "cammina", "corri", "guarda", "colpisci", "calcia", "spara", "arma", "sale", "scende"}

    # --- missioni
    mdir = os.path.join(ROOT, "missions")
    missions = {}
    used_models = []   # (dove, "veicolo" | "personaggio", numero) usati dalle missioni
    for fn in sorted(os.listdir(mdir)):
        if not fn.endswith(".json"):
            continue
        try:
            m = json.load(open(os.path.join(mdir, fn), encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{fn}: JSON non valido ({e})")
            continue
        missions[m.get("id") or fn[:-5]] = (fn, m)
    for luogo, m in vuoto_in:
        if m not in missions:
            errors.append(f"POI '{luogo}': interno.vuoto nomina la missione '{m}', che non esiste")

    # fossati e scavi dei paesi: chi ci cade dentro il gioco lo sposta fuori, anche in un ritaglio da cui non si esce (Corigliano, dic 2026)
    cos0 = 111320 * math.cos(math.radians(world["origin"]["lat"]))

    def dentro_scavo(luogo, o):
        """Il luogo con lo scavo in cui cade il punto (luogo + offset), o None."""
        def posto(p):
            q, c = p.get("offset") or {}, towns[p["town"]]
            x, y = ((p["lon"] - c["lon"]) * cos0, (p["lat"] - c["lat"]) * 110574) if p.get("lat") else (0, 0)
            return x + q.get("x", 0), y + q.get("y", 0)
        if not luogo or not luogo.get("town"):
            return None
        x, y = posto(luogo)
        for p in world["pois"]:
            if p.get("scavo") and p.get("town") == luogo["town"]:
                a, b = posto(p)
                giro = [tuple(float(v) for v in c.split(",")) for c in p["scavo"].split(";")]
                if point_in_poly(giro, x + (o or {}).get("x", 0) - a, y + (o or {}).get("y", 0) - b):
                    return p["id"]

    for mid, (fn, m) in missions.items():
        where = f"{fn}"
        if m.get("startPoi") not in pois and m.get("startPoi") not in towns:
            errors.append(f"{where}: startPoi '{m.get('startPoi')}' inesistente")
        if m.get("startPoi") in pois and dentro_scavo(pois[m["startPoi"]], m.get("startOffset")):
            errors.append(f"{where}: l'avvio cade nel fossato o scavo di '{dentro_scavo(pois[m['startPoi']], m.get('startOffset'))}'")
        for req in m.get("requires", []):
            if req not in missions:
                errors.append(f"{where}: prerequisito '{req}' inesistente")
        tags, gone, timer_at = set(), set(), None
        # chi è il giocatore: Uccio, finché un passo "playAs" (o il campo playAs della missione) non lo cambia
        nomi_giocabili = {0: "Uccio", 7: "Gino"}
        giocatore = nomi_giocabili.get(m.get("playAs", 0), "Uccio")
        for i, s in enumerate(m.get("steps", [])):
            at = f"{where} passo {i + 1} ({s.get('type')})"
            t = s.get("type")
            if t == "playAs":
                if s.get("model", 0) not in nomi_giocabili:
                    errors.append(f"{at}: model {s.get('model')} non è un personaggio giocabile (0 = Uccio, 7 = Gino)")
                giocatore = nomi_giocabili.get(s.get("model", 0), "Uccio")
            if t not in STEP_TYPES:
                errors.append(f"{at}: tipo sconosciuto")
            if s.get("poi") and s["poi"] not in pois and s["poi"] not in towns:
                errors.append(f"{at}: poi '{s['poi']}' inesistente")
            if s.get("poi") in pois and dentro_scavo(pois[s["poi"]], s.get("offset")):
                errors.append(f"{at}: il punto cade nel fossato o scavo di '{dentro_scavo(pois[s['poi']], s.get('offset'))}', spostalo sulla strada")
            if t in ("goto", "deliver", "spawnVehicle", "spawnPeds") and not s.get("poi"):
                warnings.append(f"{at}: nessun 'poi' (verrà usata la posizione del giocatore)")
            if t in ("spawnVehicle", "spawnPeds", "chase", "incendio", "fuochiArtificio") and s.get("tag"):
                tags.add(s["tag"])
                gone.discard(s["tag"])
            if t == "incendio" and not any(c.get("missione") == m.get("id") and c.get("fuochi")
                                           for c in pois.get(s.get("poi"), {}).get("cambi", [])):
                errors.append(f"{at}: il luogo '{s.get('poi')}' non ha 'cambi' con 'fuochi' per questa missione in world.json")
            # modelli: i veicoli devono stare in veicoli.json, i personaggi in personaggi.json (controllo più sotto)
            if t in ("spawnVehicle", "chase") and "model" in s:
                used_models.append((at, "veicolo", s["model"]))
            if t == "spawnPeds" and "model" in s:
                used_models.append((at, "personaggio", s["model"]))
            if t in ("spawnPeds", "chase"):
                used_models.extend((at, "personaggio", pm) for pm in s.get("models", []))
            if t in ("enterVehicle", "killAll", "escape", "despawn", "attack") and s.get("tag") in gone:
                errors.append(f"{at}: tag '{s.get('tag')}' usato dopo il suo 'despawn' (non esiste più)")
            elif t in ("enterVehicle", "killAll", "escape", "despawn", "attack") and s.get("tag") not in tags:
                errors.append(f"{at}: tag '{s.get('tag')}' usato prima di essere creato")
            if s.get("andatura") and (t != "spawnPeds" or s["andatura"] not in andature):
                errors.append(f"{at}: andatura '{s['andatura']}' che non è in andature.json, o su un passo che non è spawnPeds")
            if s.get("locked"):
                dopo = m.get("steps", [])[i + 1:]
                apre = next((k for k, x in enumerate(dopo) if x.get("type") == "enterVehicle" and x.get("tag") == s.get("tag")), None)
                usa = next((k for k, x in enumerate(dopo) if x.get("vehicleTag") == s.get("tag")), None)
                if t != "spawnVehicle" or apre is None or (usa is not None and usa < apre):
                    errors.append(f"{at}: 'locked' vuole uno spawnVehicle e, prima di usarlo, un 'enterVehicle' con lo stesso tag (se no non si apre mai)")
            if s.get("vehicleTag") and s["vehicleTag"] in gone:
                errors.append(f"{at}: vehicleTag '{s['vehicleTag']}' usato dopo il suo 'despawn' (non esiste più)")
            elif s.get("vehicleTag") and s["vehicleTag"] not in tags:
                errors.append(f"{at}: vehicleTag '{s['vehicleTag']}' usato prima di essere creato")
            if t == "despawn" and s.get("tag") in tags:
                gone.add(s["tag"])
            if t == "timer":
                timer_at = at
            elif t == "clearTimer":
                timer_at = None
            if t == "dialogue" and not s.get("lines"):
                errors.append(f"{at}: dialogo vuoto")
            cast = {c.get("name"): c.get("tag") for c in m.get("cast", [])}
            for ln in s.get("lines", []):
                sp = ln.get("speaker")
                if sp != giocatore and sp in cast and cast[sp] not in tags:
                    warnings.append(f"{at}: '{sp}' parla prima che il tag '{cast[sp]}' esista (niente scena su di lui)")
                for a in ln.get("actions", []):
                    for k in ("who", "target"):
                        v = a.get(k)
                        if v and v in gone:
                            errors.append(f"{at}: azione '{a.get('act')}' con {k} '{v}' dopo il suo 'despawn'")
                        elif v and v not in (giocatore, "player") and v not in tags:
                            errors.append(f"{at}: azione '{a.get('act')}' con {k} '{v}' prima che il tag esista")
                    if a.get("poi") and a["poi"] not in pois and a["poi"] not in towns:
                        errors.append(f"{at}: azione con poi '{a['poi']}' inesistente")
                    if a.get("act") not in azioni:
                        errors.append(f"{at}: azione '{a.get('act')}' che non esiste: né un'azione né uno stato di Personaggio.controller")
                    if a.get("andatura") and a["andatura"] not in andature:
                        errors.append(f"{at}: azione con andatura '{a['andatura']}' che non è in andature.json")
                    if a.get("act") == "andatura" and not a.get("andatura"):
                        errors.append(f"{at}: azione 'andatura' senza dire quale")
        if timer_at:
            warnings.append(f"{timer_at}: il timer resta acceso fino alla fine della missione (manca 'clearTimer')")

    # due cerchi d'avvio nello stesso punto: il gioco propone il più vicino e, a parità, sempre lo stesso.
    # Se una delle due è ripetibile il suo cerchio non sparisce mai e l'altra missione non parte più (Ugento, dic 2026)
    inizio = {}
    for mid, (fn, m) in missions.items():
        o = m.get("startOffset") or {}
        inizio.setdefault(m.get("startPoi"), []).append((o.get("x", 0), o.get("y", 0), fn, bool(m.get("repeatable"))))
    per_file = {fn: mid for mid, (fn, m) in missions.items()}

    def viene_dopo(mid, altra, visti=None):
        """mid si apre solo quando 'altra' è finita (anche passando per altre missioni)."""
        visti = visti if visti is not None else set()
        for r in missions.get(mid, (None, {}))[1].get("requires", []):
            if r == altra or (r not in visti and not visti.add(r) and viene_dopo(r, altra, visti)):
                return True
        return False

    for stessi in inizio.values():
        for i, a in enumerate(stessi):
            for b in stessi[i + 1:]:
                # la ripetibile che si apre solo dopo l'altra (non ripetibile) non la copre: i due cerchi non ci sono mai insieme
                dopo = any(rip[3] and not una[3] and viene_dopo(per_file[rip[2]], per_file[una[2]]) for rip, una in ((a, b), (b, a)))
                if (a[3] or b[3]) and not dopo and math.hypot(a[0] - b[0], a[1] - b[1]) < 0.5:
                    errors.append(f"{a[2]} e {b[2]}: partono dallo stesso punto e una è ripetibile, quindi copre l'altra per sempre "
                                  f"(sposta lo 'startOffset' di una delle due di almeno 9 m)")

    # ogni missione deve essere raggiungibile
    done, changed = set(), True
    while changed:
        changed = False
        for mid, (fn, m) in missions.items():
            if mid not in done and all(r in done for r in m.get("requires", [])):
                done.add(mid)
                changed = True
    for mid in set(missions) - done:
        errors.append(f"missione '{mid}' irraggiungibile (prerequisiti circolari?)")

    # --- veicoli.json
    seen_v, seen_c = set(), set()
    veh_path = os.path.join(ROOT, "veicoli.json")
    veh_count, vdata = 0, {}
    if os.path.exists(veh_path):
        try:
            vdata = json.load(open(veh_path, encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"veicoli.json: JSON non valido ({e})")
            vdata = {}
        class_ids = set()
        for c in vdata.get("classi", []):
            cid = c.get("id")
            if not cid:
                errors.append("veicoli.json: classe senza 'id'")
                continue
            if cid in class_ids:
                errors.append(f"veicoli.json: classe duplicata '{cid}'")
            class_ids.add(cid)
            for field in ("mass", "torque", "maxSpeed", "steer", "wheelRadius"):
                if c.get(field, 0) <= 0:
                    errors.append(f"veicoli.json: classe '{cid}' ha '{field}' non positivo")
        for v in vdata.get("veicoli", []):
            vm = v.get("model")
            if vm in seen_v:
                errors.append(f"veicoli.json: model {vm} duplicato")
            seen_v.add(vm)
            if v.get("classe") and class_ids and v["classe"] not in class_ids:
                errors.append(f"veicoli.json: model {vm} usa classe inesistente '{v['classe']}'")
            posto = v.get("seat")
            if posto is not None and (len(posto) != 3 or not all(isinstance(x, (int, float)) and abs(x) < 6 for x in posto)):
                errors.append(f"veicoli.json: model {vm} ha 'seat' sbagliato: servono tre misure in metri [x, y, z]")
            man, ped = v.get("manubrio"), v.get("pedane")
            if posto and len(posto) == 3 and posto[0] and (man or ped):
                # auto coi vetri trasparenti: il posto è di lato, volante e pedali si guardano da lì
                buono = man and ped and len(man) == 6 and len(ped) == 6
                if not buono:
                    errors.append(f"veicoli.json: model {vm} ha il posto di guida ('seat') ma non volante e pedali: servono 'manubrio' (corona del "
                                  "volante sotto la mano destra, da sopra a sotto, sei misure) e 'pedane' (piede destro e sinistro, sei misure)")
                    continue
                if not (posto[0] < man[0] and posto[0] < man[3] and man[1] > man[4] and ped[3] < posto[0] < ped[0]):
                    errors.append(f"veicoli.json: model {vm}: volante o pedali dalla parte sbagliata rispetto al posto di guida")
                if not 0 <= v.get("schienale", 0) <= 40:
                    errors.append(f"veicoli.json: model {vm} ha 'schienale' sbagliato: gradi da 0 a 40")
                if not 0 < v.get("piantone", 0) <= 70:
                    errors.append(f"veicoli.json: model {vm}: 'piantone' mancante o sbagliato: gradi da 1 a 70, che è il volante quasi piatto dei bus (Tools/posto_guida.py)")
                man = ped = None
            if man is not None and (len(man) != 6 or not all(isinstance(x, (int, float)) and abs(x) < 3 for x in man)
                                    or not 0 < man[0] < man[3]):
                errors.append(f"veicoli.json: model {vm} ha 'manubrio' sbagliato: servono sei misure in metri, manopola destra, "
                              "capo interno e capo esterno [x, y, z, x, y, z]")
            if v.get("tipo") == "moto" and man is None:
                warnings.append(f"veicoli.json: la moto {vm} non ha 'manubrio': chi guida terrà le mani sulle ginocchia")
            if ped is not None and (len(ped) not in (3, 6) or not all(isinstance(x, (int, float)) and abs(x) < 3 for x in ped)
                                    or ped[0] <= 0 or (len(ped) == 6 and ped[3] >= 0)):
                errors.append(f"veicoli.json: model {vm} ha 'pedane' sbagliato: servono tre misure in metri, dove poggia la suola "
                              "destra [x, y, z], o sei se la sinistra (x negativa) è diversa")
            if v.get("tipo") == "moto" and ped is None:
                warnings.append(f"veicoli.json: la moto {vm} non ha 'pedane': chi guida terrà i piedi fuori posto")
            if not isinstance(v.get("valore", 0), int) or v.get("valore", 0) < 0:
                errors.append(f"veicoli.json: model {vm} ha 'valore' sbagliato: euro interi, senza segno")
            if not isinstance(v.get("gambe", 0), (int, float)) or not 0 <= v.get("gambe", 0) <= 40:
                errors.append(f"veicoli.json: model {vm} ha 'gambe' sbagliato: gradi da 0 a 40")
        veh_count = len(seen_v)

    # --- targhe: tipo scritto nei veicoli, formati e disegni che servono a ogni posto (Core/Targhe.cs)
    try:
        foglio = json.load(open(os.path.join(ROOT, "targhe.json"), encoding="utf-8"))
        posti = {p["model"]: p for p in json.load(open(os.path.join(ROOT, "targhe_veicoli.json"), encoding="utf-8"))["veicoli"]}
        numeri = {}                          # (tipo, formato) -> numeri disegnati
        for t in foglio["targhe"]:
            numeri.setdefault((t["tipo"], t["formato"]), set()).add(t["testo"])
        tipi = {t["tipo"] for t in foglio["targhe"]}
        for v in vdata.get("veicoli", []):
            vm = v.get("model")
            tipo = v.get("targa") or ("moto" if v.get("tipo") in ("moto", "ape") else "moderna")
            if tipo not in tipi:
                errors.append(f"veicoli.json: model {vm} ha una targa di tipo sconosciuto '{tipo}' (ci sono: {', '.join(sorted(tipi))})")
                continue
            tutti = set().union(*(n for (t, _), n in numeri.items() if t == tipo))
            for lato in ("ant", "post"):
                p = posti.get(vm, {}).get(lato)
                if p and numeri.get((tipo, p["formato"])) != tutti:
                    errors.append(f"targhe_veicoli.json: model {vm}, targa '{lato}' {p['formato']} non va con il tipo '{tipo}': "
                                  f"blender -b --python Tools/posa_targhe.py -- {vm}")
            if vm not in posti and v.get("tipo") != "trattore" and os.path.exists(os.path.join(ROOT, "Veicoli", f"{vm}.fbx")):
                warnings.append(f"veicolo {vm} senza posto per la targa: blender -b --python Tools/posa_targhe.py -- {vm}")
    except (OSError, KeyError, json.JSONDecodeError) as e:
        errors.append(f"targhe: targhe.json o targhe_veicoli.json non si leggono ({e!r})")

    # --- personaggi.json
    char_path = os.path.join(ROOT, "personaggi.json")
    char_count = 0
    if os.path.exists(char_path):
        try:
            cdata = json.load(open(char_path, encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"personaggi.json: JSON non valido ({e})")
            cdata = {}

        def resource_exists(res_path):
            if not res_path:
                return False
            base = os.path.join(RES_ROOT, *res_path.split("/"))
            return any(os.path.exists(base + ext) for ext in (".fbx", ".glb", ".prefab", ".asset"))

        arch_ids = set()
        for a in cdata.get("archetipi", []):
            aid = a.get("id")
            if not aid:
                errors.append("personaggi.json: archetipo senza 'id'")
                continue
            if aid in arch_ids:
                errors.append(f"personaggi.json: archetipo duplicato '{aid}'")
            arch_ids.add(aid)
            if a.get("scalaMin", 1) > a.get("scalaMax", 1):
                errors.append(f"personaggi.json: archetipo '{aid}' ha scalaMin > scalaMax")
            if a.get("velocitaMin", 1) > a.get("velocitaMax", 1):
                errors.append(f"personaggi.json: archetipo '{aid}' ha velocitaMin > velocitaMax")
            for k in ("tinteVestiti", "tintePelle"):
                for hx in a.get(k, []):
                    if not HEX_RE.match(hx):
                        errors.append(f"personaggi.json: archetipo '{aid}' ha colore non valido '{hx}'")
            if a.get("risorse") and not any(resource_exists(r) for r in a["risorse"]):
                warnings.append(f"personaggi.json: archetipo '{aid}' non ha ancora risorse presenti su disco")

        for o in cdata.get("outfitsGiocatore", []):
            res = o.get("risorsa") or f"Salento/Personaggi/{o.get('id', '')}"
            if not resource_exists(res):
                errors.append(f"personaggi.json: outfit giocatore '{o.get('id')}' punta a risorsa mancante '{res}'")

        for dove, a in ([(f"archetipo '{x.get('id')}'", y.get("id")) for x in cdata.get("archetipi", []) for y in x.get("andature", [])]
                        + [(f"personaggio '{x.get('id')}'", x["andatura"]) for x in cdata.get("personaggi", []) if x.get("andatura")]):
            if a not in andature:
                errors.append(f"personaggi.json: {dove} ha andatura '{a}' che non è in andature.json")
        for x in cdata.get("archetipi", []):
            if any(y.get("peso", 1) < 0 for y in x.get("andature", [])):
                errors.append(f"personaggi.json: archetipo '{x.get('id')}' ha un'andatura con peso negativo")

        # corporature: le forme del corpo le scrive Tools/corporature.py dentro gli FBX; chi rifà un modello le perde, e se ne accorge qui
        corpi = set()
        for k in cdata.get("corporature", []):
            if k.get("id") in corpi or not k.get("id") or not k.get("nome"):
                errors.append(f"personaggi.json: corporatura '{k.get('id')}' doppia, o senza id o nome")
            corpi.add(k.get("id"))
            for f in ("pancia", "grosso", "magro", "muscoli"):
                v = k.get(f, [0, 0])
                if len(v) != 2 or not 0 <= v[0] <= v[1] <= 100:
                    errors.append(f"personaggi.json: corporatura '{k.get('id')}', '{f}' vuole due numeri fra 0 e 100, il primo più piccolo")
            for y in k.get("andature", []):
                if y.get("id") not in andature or y.get("peso", 1) < 0:
                    errors.append(f"personaggi.json: corporatura '{k.get('id')}' ha un'andatura che non torna: '{y.get('id')}'")
        for x in cdata.get("archetipi", []):
            for y in x.get("corporature", []):
                if y.get("id") not in corpi or y.get("peso", 1) < 0:
                    errors.append(f"personaggi.json: archetipo '{x.get('id')}' ha una corporatura che non torna: '{y.get('id')}'")
        for x in cdata.get("personaggi", []):
            if x.get("corporatura") and x["corporatura"] not in corpi:
                errors.append(f"personaggi.json: personaggio '{x.get('id')}' ha una corporatura che non c'è: '{x['corporatura']}'")
        for r in sorted({r for x in cdata.get("archetipi", []) if x.get("corporature") for r in x.get("risorse", [])}):
            fbx = os.path.join(RES_ROOT, *r.split("/")) + ".fbx"
            if not r.split("/")[-1].startswith(("folla_", "pescatore_", "scagnozzo_", "carabiniere_")) or not os.path.exists(fbx) or os.path.getsize(fbx) < 1000:
                continue                                                            # un segnaposto di Git LFS non si può guardare
            with open(fbx, "rb") as fh:
                if b"Corpo_Pancia" not in fh.read():
                    errors.append(f"personaggi.json: {r.split('/')[-1]}.fbx non ha le forme del corpo: rilancia Tools/corporature.py")

        for c in cdata.get("personaggi", []):
            cm = c.get("model")
            if cm in seen_c:
                errors.append(f"personaggi.json: model {cm} duplicato")
            seen_c.add(cm)
            for k in ("tintaVestiti", "tintaPelle"):
                if c.get(k) and not HEX_RE.match(c[k]):
                    errors.append(f"personaggi.json: model {cm} ha colore non valido '{c[k]}'")
            if not resource_exists(c.get("risorsa")) and not resource_exists(c.get("fallbackRisorsa")):
                arch = next((x for x in cdata.get("archetipi", []) if x.get("id") == c.get("archetipo")), None)
                if not arch or not any(resource_exists(r) for r in arch.get("risorse", [])):
                    warnings.append(f"personaggi.json: model {cm} ({c.get('id')}) senza risorsa o fallback presente su disco")
        char_count = len(seen_c)

    # --- audio.json
    audio_path = os.path.join(ROOT, "audio.json")
    if os.path.exists(audio_path):
        try:
            adata = json.load(open(audio_path, encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"audio.json: JSON non valido ({e})")
            adata = {}
        for k, v in adata.get("volumi", {}).items():
            if not isinstance(v, (int, float)) or v < 0 or v > 1.5:
                errors.append(f"audio.json: volume '{k}' fuori range ({v})")

    # --- frasi_salento.json
    chatter_path = os.path.join(ROOT, "frasi_salento.json")
    if os.path.exists(chatter_path):
        try:
            fdata = json.load(open(chatter_path, encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"frasi_salento.json: JSON non valido ({e})")
            fdata = {}
        for cat in ("chiacchiere", "panico", "autoVicina", "urtato", "spallata", "clacson", "incidente", "aerei", "fuochi"):
            if not fdata.get(cat):
                errors.append(f"frasi_salento.json: categoria '{cat}' vuota o mancante")

    # la faccia di chi parla ai tavoli da gioco (Missions/TavoloCarte.Mani.cs): battute che esistono, umori che Faccia.cs conosce
    def controlla_umori(nome, dati, usate):
        for u in dati.get("umori", []):
            if u.get("quando") not in usate:
                errors.append(f"{nome}: umore per '{u.get('quando')}', battuta che il gioco non usa")
            if u.get("umore") not in ("felice", "triste", "arrabbiato", "sorpreso", "paura", "disperato", "disgusto"):
                errors.append(f"{nome}: '{u.get('umore')}' non è un umore (vedi Core/Faccia.cs)")

    # --- briscola.json: tavoli, avversari e battute (Missions/TavoloBriscola.cs)
    try:
        bri = json.load(open(os.path.join(ROOT, "briscola.json"), encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"briscola.json: non si legge ({e})")
        bri = {}
    rivali = {r.get("id"): r for r in bri.get("rivali", [])}
    modelli = {c.get("model") for c in json.load(open(os.path.join(ROOT, "personaggi.json"), encoding="utf-8")).get("personaggi", [])}
    for t in bri.get("tavoli", []):
        for k in ("rivale", "riserva"):
            if t.get(k) not in rivali:
                errors.append(f"briscola.json: tavolo '{t.get('bar')}', {k} '{t.get(k)}' non è fra i rivali")
        if t.get("rivale") == t.get("riserva"):
            errors.append(f"briscola.json: tavolo '{t.get('bar')}', la riserva è lo stesso rivale")
    battute = ("saluta", "torna", "prende", "perde_carico", "vince", "perde", "pari", "aspetta", "lascia")
    controlla_umori("briscola.json", bri, battute)
    for i, r in rivali.items():
        if r.get("modello") not in modelli:
            errors.append(f"briscola.json: rivale '{i}', modello {r.get('modello')} non in personaggi.json")
        if not 0 <= r.get("bravura", 0.7) <= 1:
            errors.append(f"briscola.json: rivale '{i}', bravura fuori da 0-1")
        for q in battute:
            if not any(f.get("chi") == i and f.get("quando") == q and f.get("text") and f.get("it") for f in bri.get("frasi", [])):
                errors.append(f"briscola.json: '{i}' non ha una frase con traduzione per '{q}'")

    # --- patrunu.json: tavoli, compagni e battute (Missions/TavoloPatrunu.cs)
    try:
        pat = json.load(open(os.path.join(ROOT, "patrunu.json"), encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"patrunu.json: non si legge ({e})")
        pat = {}
    compagni = {g.get("id"): g for g in pat.get("giocatori", [])}
    for t in pat.get("tavoli", []):
        dove = f"patrunu.json: tavolo '{t.get('luogo')}'"
        if t.get("luogo") not in pois:
            errors.append(f"{dove}: il luogo non esiste")
        chi = t.get("giocatori", [])
        if len(set(chi)) < 4 or len(set(chi)) != len(chi):
            errors.append(f"{dove}: servono almeno 4 compagni diversi (tre giocano, uno prende il posto di chi dorme)")
        errors.extend(f"{dove}: '{g}' non è fra i giocatori" for g in chi if g not in compagni)
        if not t.get("risvegli"):
            errors.append(f"{dove}: nessun posto dove svegliarsi")
        errors.extend(f"{dove}: risveglio in un luogo che non esiste, '{r.get('luogo')}'" for r in t.get("risvegli", []) if r.get("luogo") not in pois)
    for i, g in compagni.items():
        if g.get("modello") not in modelli:
            errors.append(f"patrunu.json: '{i}', modello {g.get('modello')} non in personaggi.json")
        if not (0 <= g.get("bravura", 0.6) <= 1 and 0 <= g.get("sete", 0.5) <= 1 and g.get("regge", 6) >= 3):
            errors.append(f"patrunu.json: '{i}', bravura e sete vanno da 0 a 1, e deve reggere almeno 3 bicchieri")
    tutti = ("saluta", "torna", "regole1", "regole2", "regole3", "patrunu", "patrunu_io", "offre", "offre_tie", "passa", "passa_mie", "contro", "contro_tie", "mie",
             "rifiuta", "beve", "brillo", "urmu", "crolla", "crolla_io", "vince", "perde", "aspetta", "lascia")
    io = ("io_patrunu", "offre", "offre_tie", "passa", "passa_mie", "contro", "contro_tie", "mie", "rifiuta")
    controlla_umori("patrunu.json", pat, tutti + io)
    for chi, quali in (("", tutti), ("io", io)):
        for q in quali:
            if not any(f.get("chi") == chi and f.get("quando") == q and f.get("text") and f.get("it") for f in pat.get("frasi", [])):
                errors.append(f"patrunu.json: manca una frase con traduzione per '{q}'" + (" detta da chi gioca" if chi else " che possano dire tutti"))
    for f in pat.get("frasi", []):
        if f.get("chi") not in ("", "io") and f.get("chi") not in compagni:
            errors.append(f"patrunu.json: frase di '{f.get('chi')}', che non è fra i giocatori")
        if f.get("quando") not in tutti + io:
            errors.append(f"patrunu.json: il gioco non usa mai le frasi '{f.get('quando')}'")

    # --- slot.json: premi e rulli della slot "La Taranta d'Oro" (Missions/SlotRegole.cs, Tools/genera_slot.py)
    try:
        slot = json.load(open(os.path.join(ROOT, "slot.json"), encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"slot.json: non si legge ({e})")
        slot = {}
    if slot:
        sim, due = slot.get("simboli", []), slot.get("dueUguali", {})
        if len(sim) != 6:
            errors.append(f"slot.json: {len(sim)} simboli, la tabella dei premi ne disegna 6")
        rulli = [r.get("giro", []) for r in slot.get("rulli", [])]
        if len(rulli) != 3:
            errors.append("slot.json: i rulli devono essere 3")
        for i, g in enumerate(rulli):
            if len(g) != 10 or set(g) != set(range(len(sim))):
                errors.append(f"slot.json: rullo {i + 1}, servono 10 caselle con tutti i simboli almeno una volta")
            elif any(g[k] == g[k - 1] for k in range(10)):
                errors.append(f"slot.json: rullo {i + 1}, due caselle vicine con lo stesso simbolo")
        p = [s.get("probabilita", 0) for s in sim] + [due.get("probabilita", 0)]
        ritorno = sum(s.get("probabilita", 0) * s.get("paga", 0) for s in sim) + due.get("probabilita", 0) * due.get("paga", 0)
        if min(p, default=0) <= 0 or sum(p) >= 1:
            errors.append("slot.json: probabilità sbagliate (tutte sopra lo zero, e insieme meno di 1)")
        if not 0.85 <= ritorno <= 0.97:
            errors.append(f"slot.json: la macchina restituisce il {ritorno:.0%} delle puntate, deve stare fra 85% e 97%")
        pu = slot.get("puntate", [])
        if len(pu) < 3 or pu != sorted(set(pu)) or pu[0] <= 0:
            errors.append("slot.json: le puntate vanno dalla più bassa alla più alta, almeno tre")

    # --- cavalli.json: chi corre, quanto paga e quanto si punta alla corsa dei cavalli (Missions/CorsaCavalli.cs, Tools/corsa_cavalli.py)
    try:
        corsa = json.load(open(os.path.join(ROOT, "cavalli.json"), encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"cavalli.json: non si legge ({e})")
    else:
        cav, pu = corsa.get("cavalli", []), corsa.get("puntate", [])
        if len(cav) != 6:
            errors.append(f"cavalli.json: {len(cav)} cavalli, la pista e le figure sono per 6")
        for c in cav:
            if not c.get("nome") or c.get("quota", 0) <= 1 or len(c.get("colore", [])) != 3 or not all(0 <= k <= 255 for k in c["colore"]):
                errors.append(f"cavalli.json: '{c.get('nome')}' vuole nome, quota sopra 1 e colore di tre numeri da 0 a 255")
            elif len(c["nome"]) > 17:
                errors.append(f"cavalli.json: '{c['nome']}' è troppo lungo per la classifica (17 lettere al massimo)")
        ritorno = 1 / max(1e-9, sum(1 / c["quota"] for c in cav if c.get("quota", 0) > 0))
        if cav and not 0.80 <= ritorno <= 0.97:
            errors.append(f"cavalli.json: con queste quote torna il {ritorno:.0%} delle puntate, deve stare fra 80% e 97%")
        if len(pu) < 3 or pu != sorted(set(pu)) or pu[0] <= 0:
            errors.append("cavalli.json: le puntate vanno dalla più bassa alla più alta, almeno tre")
        if corsa.get("dura", 0) < 6:
            errors.append("cavalli.json: la corsa deve durare almeno 6 secondi")

    # --- radio.json: le stazioni della ruota
    radio_path = os.path.join(ROOT, "radio.json")
    try:
        stazioni = json.load(open(radio_path, encoding="utf-8")).get("stazioni", [])
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"radio.json: non si legge ({e})")
        stazioni = []
    else:
        if not 3 <= len(stazioni) <= 7:     # con quella spenta fanno da 4 a 8 spicchi: le immagini Hud/ruota_4 ... ruota_8
            errors.append(f"radio.json: {len(stazioni)} stazioni, la ruota ne tiene da 3 a 7")
    ids_radio = [s.get("id") for s in stazioni]
    for s in stazioni:
        qui = f"radio.json: stazione '{s.get('id')}'"
        if not s.get("id") or ids_radio.count(s["id"]) > 1:
            errors.append(f"{qui}: id mancante o doppio")
        if not s.get("nome"):
            errors.append(f"{qui}: senza nome")
        if s.get("logo") and not os.path.exists(os.path.join(ROOT, "Hud", s["logo"] + ".png")):
            errors.append(f"{qui}: manca Hud/{s['logo']}.png (senza logo la ruota scrive il nome: togli il campo)")
        if s.get("voce") and s["voce"] not in ("norma", "grecia", "teleramo", "eden"):
            errors.append(f"{qui}: voce '{s['voce']}' che SalentoRadio.PickLine non conosce")

    # --- modelli usati dalle missioni: devono esistere in veicoli.json / personaggi.json
    known = {"veicolo": (seen_v, "veicoli.json"), "personaggio": (seen_c, "personaggi.json")}
    for at, kind, num in used_models:
        ids, fname = known[kind]
        if ids and num not in ids:
            errors.append(f"{at}: {kind} con model {num} che non c'è in {fname}")

    # --- modelli dei luoghi presenti su disco ma assenti dall'elenco
    repo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    elenco_path = os.path.join(repo, "Docs", "Salento", "MODELLI_ELENCO.md")
    if os.path.exists(elenco_path):
        elenco = set(re.findall(r"`([a-z0-9_]+)`", open(elenco_path, encoding="utf-8").read()))
        on_disk = set()
        for d, exts in ((os.path.join(ROOT, "Landmarks"), (".prefab", ".fbx")),
                        (os.path.join(repo, "Assets", "Salento", "Modelli"), (".fbx",))):
            if os.path.isdir(d):
                on_disk |= {os.path.splitext(f)[0] for f in os.listdir(d) if f.endswith(exts)}
        for p in world["pois"]:                                  # luce di un faro: sta in cima a un modello 3D
            f = p.get("faro")
            if f and (set(f.get("luce", {})) != {"x", "y", "z"} or f.get("periodo", 0) <= 0 or not 0 <= f.get("acceso", 0) < f["periodo"]):
                errors.append(f"world.json: {p['id']}: 'faro' vuole luce {{x, y, z}}, periodo > 0 e acceso minore del periodo")
            elif f and p.get("modello", p["id"]) not in on_disk:
                errors.append(f"world.json: {p['id']}: 'faro' senza un modello 3D su cui stare")
        libreria = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, "Props")) if f.endswith(".json")}
        usati = {p["modello"] for p in world["pois"] if p.get("modello")}
        for mid in sorted(usati - on_disk - libreria):
            errors.append(f"world.json: il modello '{mid}' di un luogo non c'è né in Landmarks/ né in Props/")
        for mid in sorted((on_disk & set(pois) | usati & libreria) - elenco):
            errors.append(f"modello '{mid}' presente su disco ma non in Docs/Salento/MODELLI_ELENCO.md")

    # --- arredi dei luoghi e cose che cambiano con una missione: pezzi della libreria scritti giusti
    libreria = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, "Props")) if f.endswith(".json")}
    numeri = lambda voce, quanti: len(voce) in quanti and all(re.fullmatch(r"\s*-?\d+(\.\d+)?\s*", v) for v in voce)
    for p in world["pois"]:
        elenchi = [("arredi", p.get("arredi"))]
        for c in p.get("cambi", []):
            elenchi += [("cambi/prima", c.get("prima")), ("cambi/dopo", c.get("dopo"))]
            if c.get("missione") not in missions:
                errors.append(f"world.json: 'cambi' di '{p['id']}' aspetta la missione '{c.get('missione')}', che non esiste")
            for f in (c.get("fuochi") or "").split(";"):
                if f and not numeri(f.split(","), (2, 3)):
                    errors.append(f"world.json: 'fuochi' di '{p['id']}': '{f}' non è x,z[,forza]")
        for campo, elenco in elenchi:
            for voce in filter(None, (elenco or "").split(";")):
                nome, _, resto = voce.partition(":")
                if nome.strip() not in libreria:
                    errors.append(f"world.json: '{campo}' di '{p['id']}': '{nome}' non c'è in Props/")
                if not numeri(resto.split(","), (2, 3, 4, 5)):
                    errors.append(f"world.json: '{campo}' di '{p['id']}': '{voce}' non è nome:x,z[,scala[,giro[,su]]]")

    # --- stanze dietro una porta vera (World/StanzeVere.cs) e stanze uguali con altri colori (Tools/modelli/varianti.py)
    with open(os.path.join(ROOT, "..", "..", "Scripts", "World", "StanzeVere.cs"), encoding="utf-8") as f:
        forme = {v.split('"', 1)[0]: re.findall(r'(?:ingresso|anta) = "(\w+)"', v) for v in f.read().split("s_modelli")[0].split('new Forma { nome = "')[1:]}
    for p in world["pois"]:
        st = p.get("stanza")
        if st and st not in forme:
            errors.append(f"POI '{p['id']}': la stanza '{st}' non c'è in World/StanzeVere.cs")
        for o in (f"{st}_interno", *forme.get(st, ())) if st else ():
            if o not in libreria:
                errors.append(f"POI '{p['id']}': per la stanza '{st}' manca Props/{o}.json")
    for nome in sorted(n for n in libreria if n.endswith("_interno")):
        file = os.path.join(ROOT, "Props", nome + ".json")
        if os.path.getsize(file) > 20000:                       # le varianti sono solo un elenco di colori
            continue
        with open(file, encoding="utf-8") as f:
            v = json.load(f)
        if not v.get("come"):
            continue
        if v["come"] not in libreria:
            errors.append(f"Props/{nome}.json: è come '{v['come']}', che non c'è")
            continue
        with open(os.path.join(ROOT, "Props", v["come"] + ".json"), encoding="utf-8") as f:
            suoi = {m["name"] for m in json.load(f)["materials"]}
        for m in v["cambia"]:
            if m["name"] not in suoi:
                errors.append(f"Props/{nome}.json: cambia '{m['name']}', che in '{v['come']}' non c'è (rilancia Tools/modelli/varianti.py)")
            if m.get("tex") and not os.path.exists(os.path.join(ROOT, "Textures", m["tex"] + ".png")):
                errors.append(f"Props/{nome}.json: manca la texture '{m['tex']}'")

    # --- versioni da lontano dei veicoli (Tools/veicoli_lontani.py): senza, l'auto resta intera; vecchie, si vede un'altra auto
    da_rifare = []
    for f in sorted(os.listdir(veicoli_lontani.VEICOLI)):
        n, ext = os.path.splitext(f)
        if ext != ".fbx" or not n.isdigit():
            continue
        lontano = os.path.join(veicoli_lontani.USCITA, n + ".bytes")
        try:
            if veicoli_lontani.leggi(lontano)["impronta"] != veicoli_lontani.impronta(os.path.join(veicoli_lontani.VEICOLI, f)):
                da_rifare.append(n)
        except FileNotFoundError:
            da_rifare.append(n)
        except Exception as e:
            errors.append(f"VeicoliLontani/{n}.bytes: non si legge ({e})")
    if da_rifare:
        warnings.append("veicoli rifatti senza la versione da lontano: blender -b --python Tools/veicoli_lontani.py -- " + " ".join(da_rifare))

    # --- pezzi dell'officina (Modelli/tuning.py esporta): uno per auto scelta, fatti sul modello che c'è adesso, tutti in vendita da Don Mimmo
    scelte = {r["id"]: r["pezzi"] + r["accessori"] for r in json.load(open(os.path.join(veicoli_lontani.ROOT, "Modelli", "tuning_scelte.json"), encoding="utf-8"))}
    menu = open(os.path.join(veicoli_lontani.ROOT, "Assets", "Salento", "Scripts", "Missions", "OfficinaModShop.cs"), encoding="utf-8").read()
    pezzi_vecchi = []
    for n, nomi in sorted(scelte.items()):
        path = os.path.join(pezzi_officina.USCITA, n + ".bytes")
        if not nomi:
            if os.path.exists(path):
                pezzi_vecchi.append(n)
            continue
        try:
            d = pezzi_officina.leggi(path)
        except FileNotFoundError:
            errors.append(f"VeicoliPezzi/{n}.bytes manca: blender -b --python Modelli/tuning.py -- esporta")
            continue
        except Exception as e:
            errors.append(f"VeicoliPezzi/{n}.bytes: non si legge ({e})")
            continue
        if len(d["pezzi"]) != len(nomi) or d["impronta"] != veicoli_lontani.impronta(os.path.join(veicoli_lontani.VEICOLI, n + ".fbx")):
            pezzi_vecchi.append(n)
        for p in d["pezzi"]:
            if menu.count(f'"{p["nome"]}"') < 2:       # nell'elenco dei prezzi e in quello dei moduli da ricordare
                errors.append(f"VeicoliPezzi/{n}.bytes: '{p['nome']}' non è in vendita in OfficinaModShop.cs")
    if pezzi_vecchi:
        warnings.append("pezzi dell'officina vecchi: Modelli/tuning.py -- scegli, poi -- esporta (" + " ".join(pezzi_vecchi) + ")")

    # --- verniciature dell'officina (Modelli/verniciature.py esporta): fatte sul modello che c'è adesso, tutte in vendita da Don Mimmo
    vernici_vecchie = []
    for n in sorted(scelte):
        path = os.path.join(vernici_officina.USCITA, n + ".bytes")
        if not os.path.exists(path):
            continue
        try:
            d = vernici_officina.leggi(path)
        except Exception as e:
            errors.append(f"VeicoliVernici/{n}.bytes: non si legge ({e})")
            continue
        if d["impronta"] != veicoli_lontani.impronta(os.path.join(veicoli_lontani.VEICOLI, n + ".fbx")):
            vernici_vecchie.append(n)
        for x in d["disegni"]:
            if f'("{x["nome"]}"' not in menu:
                errors.append(f"VeicoliVernici/{n}.bytes: '{x['nome']}' non è in vendita in OfficinaModShop.cs")
    if vernici_vecchie:
        warnings.append("verniciature dell'officina vecchie: blender -b --python Modelli/verniciature.py -- esporta " + " ".join(vernici_vecchie))

    # --- auto_commissione.json: la lista di Don Mimmo deve trovare sempre tre auto diverse, anche tolte le tre dell'ultima volta (Missions/ListaAuto.cs)
    try:
        lista = json.load(open(os.path.join(ROOT, "auto_commissione.json"), encoding="utf-8"))
        valori_classi = {c["id"]: c.get("valore", 0) for c in vdata.get("classi", [])}
        prezzi = [v.get("valore") or valori_classi.get(v.get("classe"), 0) for v in vdata.get("veicoli", []) if v.get("peso", 0) > 0]
        for campo in ("paesi", "premio", "premioMassimo", "rottame"):
            if not lista.get(campo, 0) > 0:
                errors.append(f"auto_commissione.json: '{campo}' manca o non è positivo")
        if lista["paesi"] < 3 or not lista["liste"]:
            errors.append("auto_commissione.json: servono almeno tre paesi e una lista")
        for n, l in enumerate(lista["liste"], 1):
            if len(l["da"]) != 3 or len(l["a"]) != 3:
                errors.append(f"auto_commissione.json: la lista {n} vuole tre prezzi in 'da' e tre in 'a'")
                continue
            for da, a in zip(l["da"], l["a"]):
                quante = sum(1 for p in prezzi if p > 0 and da <= p <= a)
                if quante < 6:
                    errors.append(f"auto_commissione.json, lista {n}: fra {da} e {a} euro ci sono solo {quante} mezzi in giro, ne servono almeno 6")
    except (OSError, KeyError, TypeError, json.JSONDecodeError) as e:
        errors.append(f"auto_commissione.json non si legge ({e!r})")

    # --- cavallo_di_ritorno.json: i padroni delle auto rubate (Missions/Padroni.cs, Missions/CavalloDiRitorno.cs)
    try:
        cavallo = json.load(open(os.path.join(ROOT, "cavallo_di_ritorno.json"), encoding="utf-8"))
        gente = {p["model"] for p in json.load(open(os.path.join(ROOT, "personaggi.json"), encoding="utf-8-sig"))["personaggi"]}
        if not 1 < cavallo["riscatto"] < cavallo["riscattoPulita"]:
            errors.append("cavallo_di_ritorno.json: il padrone deve pagare più di Don Mimmo ('riscatto' > 1), e ancora di più per l'auto pulita")
        if not 1 <= cavallo["quarantena"] <= 23:
            errors.append("cavallo_di_ritorno.json: 'quarantena' va da 1 a 23 ore")
        fino = [f["fino"] for f in cavallo["localizzatori"]]
        if not fino or fino[-1] != 0 or fino[:-1] != sorted(fino[:-1]) or any(not 0 <= f["suCento"] <= 100 for f in cavallo["localizzatori"]):
            errors.append("cavallo_di_ritorno.json: 'localizzatori' va dalla fascia più bassa alla più alta, e l'ultima ha 'fino' 0")
        visti = set()
        for p in cavallo["padroni"]:
            chi = f"cavallo_di_ritorno.json: padrone '{p.get('id')}'"
            if not p.get("id") or p["id"] in visti:
                errors.append(f"{chi}: 'id' manca o c'è due volte")
            visti.add(p.get("id"))
            if p.get("fa") not in ("paga", "carabinieri", "amici"):
                errors.append(f"{chi}: 'fa' è '{p.get('fa')}' (ci sono: paga, carabinieri, amici)")
            for m in [p.get("model")] + [a.get("model") for a in p.get("amici", [])]:
                if m not in gente:
                    errors.append(f"{chi}: il modello {m} non è in personaggi.json")
            if (p.get("fa") == "amici") != bool(p.get("amici")) or (p.get("fa") == "amici") != bool(p.get("dopo")):
                errors.append(f"{chi}: 'amici' e 'dopo' servono solo, e sempre, a chi si porta gli amici")
            nome = "La padrona" if p.get("donna") else "Il padrone"
            for scena in ("telefono", "incontro") + (("dopo",) if p.get("dopo") else ()):
                righe = p.get(scena) or [{}]
                for l in righe:
                    if not l.get("text") or l.get("speaker") not in ("{io}", nome):
                        errors.append(f"{chi}, '{scena}': ogni riga vuole 'text' e chi parla: '{{io}}' o '{nome}'")
            detto = " ".join(l.get("text", "") for l in p.get("telefono", []))
            if "{prezzo}" not in detto or "{dove}" not in detto:
                errors.append(f"{chi}: al telefono si devono dire {{prezzo}} e {{dove}}")
        if sum(p.get("fa") == "paga" for p in cavallo["padroni"]) < 2 or len(visti) < 3:
            errors.append("cavallo_di_ritorno.json: servono almeno tre padroni, e due che pagano")
        if {s.get("dialetto") for s in cavallo["satellite"]} != {True, False} or any(l.get("speaker") not in ("{io}", "{chi}") for s in cavallo["satellite"] for l in s["righe"]):
            errors.append("cavallo_di_ritorno.json: 'satellite' vuole una versione in dialetto e una in italiano, dette da '{chi}' e '{io}'")
    except (OSError, KeyError, TypeError, IndexError, json.JSONDecodeError) as e:
        errors.append(f"cavallo_di_ritorno.json non si legge ({e!r})")

    # --- tassista.json: i clienti del tassista abusivo (Missions/Clienti.cs, Missions/TassistaAbusivo.cs)
    try:
        taxi = json.load(open(os.path.join(ROOT, "tassista.json"), encoding="utf-8"))
        gente = {p["model"] for p in json.load(open(os.path.join(ROOT, "personaggi.json"), encoding="utf-8-sig"))["personaggi"]}
        mezzi = {v.get("model") for v in json.load(open(os.path.join(ROOT, "veicoli.json"), encoding="utf-8-sig"))["veicoli"]}
        luoghi_noti = {p["id"] for p in world["pois"]}
        posti = {p.get("poi"): p for p in taxi["posti"]}
        if taxi["citta"] not in {t["id"] for t in world["towns"]}:
            errors.append(f"tassista.json: la città '{taxi['citta']}' non è in world.json")
        for poi, p in posti.items():
            if poi not in luoghi_noti or not p.get("nome") or not p.get("a"):
                errors.append(f"tassista.json: il posto '{poi}' non è in world.json, o gli manca 'nome' o 'a'")
        quello = taxi["tassista"]
        if quello["model"] not in gente or quello["auto"] not in mezzi:
            errors.append("tassista.json: 'model' o 'auto' del tassista vero non esiste")
        visti, ore_coperte = set(), [0] * 24
        for c in taxi["clienti"]:
            chi = f"tassista.json: cliente '{c.get('id')}'"
            if not c.get("id") or c["id"] in visti:
                errors.append(f"{chi}: 'id' manca o c'è due volte")
            visti.add(c.get("id"))
            if c.get("tipo") not in ("turista", "sposa", "emigrante") or c.get("model") not in gente or not c.get("umore"):
                errors.append(f"{chi}: 'tipo', 'model' o 'umore' non va bene")
            if not c.get("da") and not c.get("mete"):
                errors.append(f"{chi}: senza 'da' né 'mete' va da una via qualsiasi a un'altra")
            for poi in c.get("da", []) + c.get("mete", []):
                if poi not in posti:
                    errors.append(f"{chi}: '{poi}' non è in 'posti'")
            strani = set(c["soffre"]) - {"curve", "frenate", "derapate", "botte", "lento", "contromano", "veloce"}
            if strani or not c["soffre"]:
                errors.append(f"{chi}: 'soffre' è vuoto o ha voci che il gioco non legge: {', '.join(sorted(strani))}")
            da_ore, a_ore = c["ore"]
            for h in range(24):
                ore_coperte[h] += da_ore <= h < a_ore if da_ore < a_ore else h >= da_ore or h < a_ore
            nome = c["nome"][0].upper() + c["nome"][1:]
            servono_a = {"sale", "meta", "botta", "basta", "bene", "male"} | {k for k in ("lento", "contromano") if c["soffre"].get(k)}
            for quando in sorted(servono_a | {k for k in ("lento", "contromano") if c.get(k)}):
                if quando not in servono_a:
                    errors.append(f"{chi}: le battute '{quando}' non si sentono mai, non sta in 'soffre'")
                for l in c.get(quando) or [{}]:
                    if not l.get("text") or l.get("speaker") not in ("{io}", nome):
                        errors.append(f"{chi}, '{quando}': ogni riga vuole 'text' e chi parla: '{{io}}' o '{nome}'")
            detto = " ".join(l.get("text", "") for l in c.get("sale", []))
            if c.get("mete") != ["lecce_stazione"] and not any(x in detto for x in ("{a}", "{A}", "{dove}")):
                errors.append(f"{chi}: quando sale non dice dove va ({{a}}, {{A}} o {{dove}})")
        if min(ore_coperte) < 3:
            errors.append(f"tassista.json: alle {ore_coperte.index(min(ore_coperte))} ci sono meno di tre clienti in giro, e gli ultimi due non tornano")
        for scena in ("prima", "ancora"):
            for l in quello.get(scena) or [{}]:
                if not l.get("text") or l.get("speaker") not in ("{io}", "Il tassista"):
                    errors.append(f"tassista.json, tassista '{scena}': ogni riga vuole 'text' e chi parla: '{{io}}' o 'Il tassista'")
    except (OSError, KeyError, TypeError, ValueError, IndexError, json.JSONDecodeError) as e:
        errors.append(f"tassista.json non si legge ({e!r})")

    # --- parcheggi.json: la guerra dei parcheggi (Missions/Parcheggi.cs, Missions/GuerraParcheggi.cs)
    try:
        guerra = json.load(open(os.path.join(ROOT, "parcheggi.json"), encoding="utf-8"))
        gente = {p["model"] for p in json.load(open(os.path.join(ROOT, "personaggi.json"), encoding="utf-8-sig"))["personaggi"]}
        dati = json.load(open(os.path.join(ROOT, "towns", guerra["citta"] + ".json"), encoding="utf-8"))
        aree = [list(zip(a["points"][::2], a["points"][1::2])) for a in dati["areas"] if a.get("kind") == "parcheggio"]

        def contiene(bordo, p):
            dentro = False
            for (x1, y1), (x2, y2) in zip(bordo, bordo[1:] + bordo[:1]):
                if (y1 > p[1]) != (y2 > p[1]) and p[0] < (x2 - x1) * (p[1] - y1) / (y2 - y1) + x1:
                    dentro = not dentro
            return dentro

        for campo in ("prezzo", "valido", "premio", "marsupio", "respiro"):
            if not guerra.get(campo, 0) > 0:
                errors.append(f"parcheggi.json: '{campo}' manca o è zero")
        for campo in ("primo", "cacciato", "comprato"):
            if len(guerra[campo]) != 2 or not 0 < guerra[campo][0] <= guerra[campo][1]:
                errors.append(f"parcheggi.json: '{campo}' vuole due ore, dalla più corta alla più lunga")
        if not 0 < guerra["graffio"] < 0.5 or not 0 <= guerra["vigili"] <= 100 or not 0 <= guerra["apre"] < guerra["chiude"] <= 32:
            errors.append("parcheggi.json: 'graffio', 'vigili' o gli orari non vanno bene")
        visti, nomi = set(), set()
        for p in guerra["parcheggi"]:
            chi = f"parcheggi.json: '{p.get('id')}'"
            if not p.get("id") or p["id"] in visti or not p.get("nome") or not p.get("al"):
                errors.append(f"{chi}: 'id' c'è due volte, o mancano 'nome' e 'al'")
            visti.add(p.get("id"))
            if not any(contiene(b, p["dentro"]) for b in aree):
                errors.append(f"{chi}: il punto 'dentro' non cade in nessun parcheggio di {guerra['citta']}")
            if math.dist(p["dentro"], p["posto"]) > 160:
                errors.append(f"{chi}: 'posto' è a più di 160 m dal parcheggio")
            if abs(sum(p["gente"]) - 1) > 0.01 or not p["alOra"] > 0 or not p["compra"] > 0:
                errors.append(f"{chi}: 'gente' deve fare 1 in tutto, 'alOra' e 'compra' più di zero")
            for di, frasi, scene in (("padrone", "guida basta botta nonpaga", "chiede paga vento vendi nosordi caccia perde torna"),
                                     ("mio", "guida basta botta tieni", "ecco vuoto attacco salvo perso vigili controllo")):
                q = p[di]
                if not q.get("nome") or q["nome"] in nomi or q.get("model") not in gente or q.get("borghese", q["model"]) not in gente:
                    errors.append(f"{chi}, '{di}': il nome manca o c'è due volte, o il personaggio non esiste")
                nomi.add(q.get("nome"))
                for quando in frasi.split():
                    if not q.get(quando) or any(not isinstance(s, str) or not 0 < len(s) <= 70 for s in q[quando]):
                        errors.append(f"{chi}, '{di}': '{quando}' vuole almeno una frase, e nel fumetto ci stanno 70 caratteri")
                for quando in scene.split():
                    ammessi = ("{io}", "{lui}") + (("Il vigile",) if quando == "controllo" else ())
                    for l in q.get(quando) or [{}]:
                        if not l.get("text") or l.get("speaker") not in ammessi:
                            errors.append(f"{chi}, '{di}', '{quando}': ogni riga vuole 'text' e chi parla: {', '.join(ammessi)}")
            if not p["padrone"].get("amici") or any(a.get("arma") not in (0, 336) for a in p["padrone"]["amici"]):
                errors.append(f"{chi}: servono gli 'amici', coi pugni (0) o con la mazza (336)")
            if len(p["padrone"]["perde"]) != 1 or len(p["padrone"]["torna"]) != 1:
                errors.append(f"{chi}: 'perde' e 'torna' le dice andando o arrivando, una riga sola")
            if "{prezzo}" not in " ".join(l["text"] for l in p["padrone"]["vendi"]):
                errors.append(f"{chi}: comprando si deve dire {{prezzo}}")
        if guerra["vigile"]["model"] not in gente or not any("{sacca}" in l["text"] for l in guerra["vigile"]["prende"]):
            errors.append("parcheggi.json: il vigile non esiste, o non dice quanto prende ({sacca})")
    except (OSError, KeyError, TypeError, ValueError, IndexError, json.JSONDecodeError) as e:
        errors.append(f"parcheggi.json non si legge ({e!r})")

    # --- rapine.json: le rapine ai negozi (Missions/Rapine.cs, Missions/Tabacchi.cs)
    try:
        rap = json.load(open(os.path.join(ROOT, "rapine.json"), encoding="utf-8"))
        gente = {p["model"] for p in json.load(open(os.path.join(ROOT, "personaggi.json"), encoding="utf-8-sig"))["personaggi"]}
        rubrica = {c["nome"] for c in json.load(open(os.path.join(ROOT, "telefono.json"), encoding="utf-8"))["contatti"]}
        botteghe = {p["id"] for p in json.load(open(os.path.join(ROOT, "negozi.json"), encoding="utf-8"))["pois"]} | {p["id"] for p in world["pois"]}

        def righe_rapina(dove, righe):
            for l in righe or [{}]:
                if not l.get("text") or l.get("speaker") not in ("{io}", "{lui}"):
                    errors.append(f"rapine.json, {dove}: ogni riga vuole 'text' e chi parla: '{{io}}' o '{{lui}}'")

        if not all(rap["maschera"][k] > 0 for k in ("prezzo", "spaventa", "passanti", "dopo")) or not all(rap["ore"][k] > 0 for k in ("vuota", "offesa", "ferita")):
            errors.append("rapine.json: 'maschera' e 'ore' vogliono numeri più grandi di zero")
        if not 0 < rap["cassa"][0] <= rap["cassa"][1] or not 0 < rap["mazzette"] <= 12 or not rap["primo"] > 0 or not rap["passo"] > 0:
            errors.append("rapine.json: 'cassa' vuole due cifre dalla più bassa alla più alta, 'mazzette' da 1 a 12, 'primo' e 'passo' più di zero")
        al = rap["allarme"]
        if not (al["dopo"] >= 0 and 0 <= al["parte"] < 1 and 0 < al["cresce"] < 1 and al["distratto"] >= 1 and 1 <= al["stelle"] <= 5):
            errors.append("rapine.json: i numeri di 'allarme' non vanno bene")
        if rap["nonna"]["nome"] not in rubrica or len(rap["nonna"]["dopo"]) != 2 :
            errors.append("rapine.json, 'nonna': il nome non è in rubrica, o 'dopo' non ha due numeri")
        for n in rap["negozi"]:
            c = n["cassiera"]
            for i, scena in enumerate(n.get("chiamate") or [{}], 1):
                righe_rapina(f"'{n['id']}', chiamata {i} della nonna", scena.get("righe"))
            b = n.get("banco", {})
            if not b.get("invito") or not b.get("sotto") or not b.get("diario") or not b.get("prezzo", 0) > 0 or (b.get("vita", 0) > 0 and not b.get("dopo")):
                errors.append(f"rapine.json: '{n['id']}': 'banco' vuole 'invito', 'sotto', 'diario', 'prezzo' e, se ridà vita, 'dopo'")
            if n.get("stanza", "tabacchi") not in ("tabacchi", "putea"):
                errors.append(f"rapine.json: '{n['id']}': la stanza '{n['stanza']}' non c'è in World/StanzeVere.cs")
            if n["poi"] not in botteghe or len(n["offset"]) != 2 or not n.get("nome") or not n.get("paese") or not 0 <= n["apre"] < n["chiude"] <= 24:
                errors.append(f"rapine.json: '{n['id']}': il luogo non esiste, o 'offset', 'nome', 'paese' o gli orari non vanno bene")
            if not c.get("nome") or c.get("model") not in gente:
                errors.append(f"rapine.json: '{n['id']}': chi sta alla cassa non ha nome, o il personaggio non esiste")
            for quando in "saluta salutaSenza mani tardi svuota svuotaMuto vuota chiuso".split():
                righe_rapina(f"'{n['id']}', '{quando}'", c.get(quando))
            for quando in ("riconosce", "riconosceSenza"):
                for scena in c.get(quando) or [{}]:
                    righe_rapina(f"'{n['id']}', '{quando}'", scena.get("righe"))
        for o in (*{n.get("stanza", "tabacchi") + "_interno" for n in rap["negozi"]}, "tabacchi_cassetto", "tabacchi_mazzetta", "passamontagna_uccio", "passamontagna_gino"):
            if not os.path.exists(os.path.join(ROOT, "Props", o + ".json")):
                errors.append(f"rapine.json: manca il modello Props/{o}.json")
    except (OSError, KeyError, TypeError, ValueError, IndexError, json.JSONDecodeError) as e:
        errors.append(f"rapine.json non si legge ({e!r})")

    # --- barbiere.json: il salone di Galatina (Missions/Barbiere.cs)
    try:
        bar = json.load(open(os.path.join(ROOT, "barbiere.json"), encoding="utf-8"))
        luogo = next((p for p in world["pois"] if p["id"] == bar["luogo"]), None)
        if not luogo or f"{bar['modello']}:" not in luogo["interno"]["persone"] or not bar.get("nome"):
            errors.append("barbiere.json: il luogo non esiste, o lì dentro non c'è la persona con quel 'modello'")
        for lista, pezzo in (("capelli", "capelli_"), ("barbe", "barba_")):
            fatti = {f[len(pezzo):].split(".")[0] for f in os.listdir(os.path.join(ROOT, "Tagli")) if f.startswith(pezzo)}
            ids = [v["id"] for v in bar[lista]]
            if set(ids) - {""} != fatti or len(set(ids)) != len(ids) or ids[0] != "":
                errors.append(f"barbiere.json, '{lista}': le voci e i file di Resources/Salento/Tagli non vanno insieme ({sorted((set(ids) - {''}) ^ fatti)}), o la prima non è quella vuota")
            for v in bar[lista]:
                if not v.get("nome") or not v.get("nota") or v["prezzo"] < 0 or not os.path.exists(os.path.join(ROOT, "Props", f"barbiere_{v['con']}.json")):
                    errors.append(f"barbiere.json, '{lista}', '{v['id']}': servono nome, nota, prezzo e un attrezzo che esiste ('con')")
        servono = set("prima saluta lavora fatto riporto nosordi guarda gino lana".split())
        if {b["quando"] for b in bar["battute"]} != servono:
            errors.append(f"barbiere.json, 'battute': i momenti sono {sorted(servono)}")
        for b in bar["battute"]:
            if not b["righe"] or any(not l.get("text") or not l.get("it") or l.get("speaker") not in ("{io}", "{lui}") for l in b["righe"]):
                errors.append(f"barbiere.json, battute '{b['quando']}': ogni riga vuole 'text', 'it' e chi parla: '{{io}}' o '{{lui}}'")
        for o in ("barbiere_interno", "barbiere_mantella", "ingresso_barbiere", "anta_barbiere"):
            if not os.path.exists(os.path.join(ROOT, "Props", o + ".json")):
                errors.append(f"barbiere.json: manca il modello Props/{o}.json")
    except (OSError, KeyError, TypeError, ValueError, IndexError, json.JSONDecodeError) as e:
        errors.append(f"barbiere.json non si legge ({e!r})")

    # --- case.json: le case da comprare (Missions/Case.cs, Missions/Casa.cs)
    try:
        cas = json.load(open(os.path.join(ROOT, "case.json"), encoding="utf-8"))
        luoghi = {p["id"]: p for p in world["pois"]}
        presi = {0, 1, 2}                                     # i posti del garage della stazione
        for c in cas["case"]:
            p = luoghi.get(c["poi"])
            if not p or not p.get("serrande") or len(c["porta"]) != 3 or len(c["cartello"]) != 3 or not c.get("nome") or not c.get("paese") or not c["prezzo"] > 0:
                errors.append(f"case.json: '{c['id']}': il luogo non esiste o non ha 'serrande', o 'porta', 'cartello', 'nome', 'paese' o 'prezzo' non vanno bene")
                continue
            posti = {c["posto"] + i for i in range(len(p["serrande"].split(";")))}
            if posti & presi:
                errors.append(f"case.json: '{c['id']}': i posti auto {sorted(posti & presi)} sono già di un altro garage")
            presi |= posti
        for m in range(0, 24 * 60, 10):
            o = m / 60
            quanti = sum((s["da"] <= o < s["a"]) if s["da"] < s["a"] else (o >= s["da"] or o < s["a"]) for s in cas["sonno"])
            if quanti != 1:
                errors.append(f"case.json, 'sonno': alle {m // 60}:{m % 60:02d} ci sono {quanti} voci, ne serve una")
                break
        for o in ("casa_quarto", "casa_quarto_interno", "casa_vendesi"):
            if not os.path.exists(os.path.join(ROOT, "Props", o + ".json")):
                errors.append(f"case.json: manca il modello Props/{o}.json")
    except (OSError, KeyError, TypeError, ValueError, IndexError, json.JSONDecodeError) as e:
        errors.append(f"case.json non si legge ({e!r})")

    # --- telefono.json: chi c'è in rubrica, che cosa risponde e la faccia di chi chiama (Missions/Telefono.cs)
    try:
        tel = json.load(open(os.path.join(ROOT, "telefono.json"), encoding="utf-8"))
        servono = {"consiglio": "normale casa niente missione stelle qui", "auto": "normale gratis senza_soldi stelle auto qui mia mia_qui mia_strada mia_ecco",
                   "taxi": "normale senza_soldi missione stelle auto abusivo", "ripara": "normale senza_soldi sana niente_auto missione stelle qui",
                   "copre": "normale prima gia troppe senza_soldi missione qui"}
        facce = {}
        for f in tel["facce"]:
            if f["chi"] in facce:
                errors.append(f"telefono.json: '{f['chi']}' ha due facce")
            facce[f["chi"]] = f.get("faccia")
            if f.get("faccia") and not os.path.exists(os.path.join(ROOT, "Hud", f"telefono_volto_{f['faccia']}.png")):
                errors.append(f"telefono.json: manca la faccia di '{f['chi']}': python3 Tools/genera_telefono.py volti (telefono_volto_{f['faccia']}.png)")
        for c in tel["contatti"]:
            chi = f"telefono.json: contatto '{c['id']}'"
            if not facce.get(c["nome"]):
                errors.append(f"{chi} senza faccia in 'facce'")
            for campo in ("da", "sparisce", "torna", "gratisDa", "lista"):
                if c.get(campo) and c[campo] not in missions:
                    errors.append(f"{chi}: '{campo}' è la missione '{c[campo]}', che non esiste")
            if c.get("fa") == "copre" and not (c.get("costo", 0) > 0 and c.get("minuti", 0) > 0):
                errors.append(f"{chi}: 'copre' vuole 'costo' (a stella) e 'minuti' (quanto dura la copertura)")
            if c.get("torna") and not c.get("sparisce"):
                errors.append(f"{chi}: 'torna' senza 'sparisce'")
            if c.get("fa") not in servono:
                errors.append(f"{chi}: 'fa' è '{c.get('fa')}' (ci sono: {', '.join(servono)})")
                continue
            ha, vuole = {r.get("quando") for r in c["risposte"]}, set(servono[c["fa"]].split())
            di_persona = {"consegna", "rovinata", "lista_finita", "lista_mancante"} if c.get("lista") else set()      # in officina, quando gli si porta un'auto
            vuole |= di_persona
            if c["fa"] == "auto":
                di_persona = {"mia_ecco"}       # Gino, sceso dall'auto del garage che ha portato
                if not c.get("cheLista"):
                    errors.append(f"{chi}: 'auto' senza 'cheLista' (che cosa fa quando c'è un'auto in garage)")
            if c.get("lista") and not c.get("cheLista"):
                errors.append(f"{chi}: 'lista' senza 'cheLista'")
            for q in sorted(vuole - ha):
                errors.append(f"{chi}: manca la risposta per '{q}'")
            for q in sorted(map(str, ha - vuole)):
                errors.append(f"{chi}: la risposta '{q}' non capita mai")
            for r in c["risposte"]:
                for l in r.get("righe") or [{}]:
                    voce = c["nome"] + ("" if r.get("quando") in di_persona else " (al telefono)")
                    if not l.get("text") or l.get("speaker") not in ("{io}", voce):
                        errors.append(f"{chi}, '{r.get('quando')}': ogni riga vuole 'text' e chi parla: '{{io}}' o '{voce}'")
        for fn, m in missions.values():
            for passo in m.get("steps", []):
                for l in passo.get("lines") or []:
                    nome, _, resto = (l.get("speaker") or "").partition(" (")
                    if "al telefono" in resto and not facce.get(nome):
                        errors.append(f"{fn}: '{nome}' chiama al telefono ma non ha la faccia in telefono.json")
                        facce[nome] = "detto"
    except (OSError, KeyError, json.JSONDecodeError) as e:
        errors.append(f"telefono.json non si legge ({e!r})")

    # --- messaggi.json: i messaggi sul telefono. Se la storia cambia, qui si vede quali sono rimasti attaccati a una missione che non c'è più
    try:
        visti = set()
        for g in json.load(open(os.path.join(ROOT, "messaggi.json"), encoding="utf-8"))["messaggi"]:
            chi = f"messaggi.json: '{g['id']}'"
            if g["id"] in visti:
                errors.append(f"{chi} c'è due volte")
            visti.add(g["id"])
            for d in g["dopo"] or [None]:
                if d not in missions:
                    errors.append(f"{chi} arriva dopo la missione '{d}', che non esiste: da riscrivere o da spostare")
            for l in g["righe"] or [{}]:
                if not l.get("text") or l.get("speaker") not in ("Uccio", g["da"]):
                    errors.append(f"{chi}: ogni riga vuole 'text' e chi scrive: 'Uccio' o '{g['da']}'")
    except (OSError, KeyError, TypeError, json.JSONDecodeError) as e:
        errors.append(f"messaggi.json non si legge ({e!r})")

    # --- gym.json: le stanze di prova. Avvisa anche se nel codice sono cambiati i numeri su cui sono misurate (salto, muretti, portate)
    guai, avvisi = genera_gym.verifica()
    errors.extend(f"Gym: {g}" for g in guai)
    warnings.extend(f"Gym: {a}" for a in avvisi)

    for w in warnings:
        print("ATTENZIONE:", w)
    for e in errors:
        print("ERRORE:", e)
    print(f"\n{len(towns)} città, {len(pois)} luoghi, {len(world['roads'])} strade, {len(missions)} missioni, "
          f"{veh_count} veicoli, {char_count} personaggi — {len(errors)} errori, {len(warnings)} avvisi")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
