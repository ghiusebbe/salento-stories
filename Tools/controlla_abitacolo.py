"""
Le auto coi vetri trasparenti, guardate attraverso ogni vetro: quello che si vede dietro dev'essere una faccia girata verso chi guarda.
Unity non disegna le facce viste da dietro: lamiera senza fodera, pavimenti mancanti e fianchi aperti in gioco sono buchi, che Blender
invece fa vedere pieni.

Da una corona di punti attorno all'auto (altezza degli occhi e della telecamera) tira raggi attraverso i vetri e conta:
  buchi: il primo pezzo dopo il vetro è visto da dietro (con che materiale e dove, il mucchio più grosso);
  macchie: cm2 di carrozzeria coperti da un foglio di dentro che la buca, visti da sopra, dai lati, davanti e dietro;
  plastica nera sulla vernice: fascioni veri, oppure il rovescio del cofano che spunta. Non deve crescere rispetto al modello di prima;
  fuori: punti degli interni che escono dal parabrezza o dalla carrozzeria.

  blender -b --python Tools/controlla_abitacolo.py -- [--da <cartella>] 406 410 ...      (senza id: tutte quelle con "abitacolo")
"""
import json
import math
import os
import sys
from collections import Counter

import bpy
import numpy as np
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Modelli"))
import abitacolo  # noqa: E402
VEICOLI = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento", "Veicoli")
MACCHIE = 60                                            # cm2 di fogli interni che bucano la lamiera: le guarnizioni ne fanno qualcuno
LIMITE = 4.0                                            # per cento di raggi che possono finire in un buco (fessure, guarnizioni)


def guarda(percorso, volante=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=percorso)
    bpy.context.view_layer.update()
    mesh = [o for o in bpy.data.objects if o.type == "MESH"]
    fondo = max((c.y for o in mesh if o.name.startswith("Vetro") for c in (o.matrix_world @ Vector(b) for b in o.bound_box)), default=0)
    abitacolo.misure(volante, fondo) if volante else abitacolo.misure()
    tutti, dietro = abitacolo.viste_da_dietro(mesh, seme=7)
    buchi, dove = Counter(), {}
    for (o, f), q in dietro.items():
        m = o.data.materials[o.data.polygons[f].material_index]
        k = (o.name, m.name if m else "")
        buchi[k] += len(q)
        dove.setdefault(k, []).extend(q)
    n, sotto = abitacolo.viste_da_dentro(mesh, 6000, 7)
    dentro = 100 * sum(len(q) for q in sotto.values()) / max(n, 1)
    macchie, neri, quali = macchie_fuori(mesh, bool(volante))
    fuori = []
    interni = next((o for o in mesh if o.name == "Interni"), None)
    if interni is not None:
        lamiera, _ = abitacolo.albero([o for o in mesh if o.name.startswith(("Scocca", "DettagliScocca", "Porta", "Vetro"))])
        for v in interni.data.vertices:
            p = interni.matrix_world @ v.co
            if p.z > 0.55 and all(lamiera.ray_cast(p, Vector(d))[0] is None for d in ((0, 0, 1), (0.25, 0.1, 0.97), (-0.25, 0.1, 0.97))) \
                    and lamiera.find_nearest(p)[3] > 0.03:
                fuori.append(p)
    return tutti, buchi, dove, fuori, macchie, neri, quali, dentro


def macchie_fuori(mesh, grande=False):
    """Quanta carrozzeria, in cm2, è coperta da pezzi di dentro che la bucano: davanti c'è un foglio scuro e la vernice gli sta sotto di poco."""
    visto, chi = abitacolo.albero(mesh)
    def materiale(k):
        o, f = chi[k]
        return o.data.materials[o.data.polygons[f].material_index].name
    def primo(p, d, resta):
        """La prima faccia girata verso chi guarda: le altre il gioco non le disegna."""
        while resta > 0:
            q, n, f, l = visto.ray_cast(p, d, resta)
            if q is None:
                return None
            if n.dot(d) < -0.02:
                return q, f
            p, resta = q + d * 0.0004, resta - l - 0.0004
        return None
    tot, neri, quali = 0.0, 0.0, Counter()
    passo = 0.02
    viste = [(Vector((0, 0, -1)), Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 3)), 0.95, 2.7)]
    viste += [(Vector((-s, 0, -0.35)).normalized(), Vector((0, 1, 0)), Vector((0, 0, 1)), Vector((s * 3, 0, 1.9)), 2.7, 0.75) for s in (1, -1)]
    viste += [(Vector((0, -s, -0.45)).normalized(), Vector((1, 0, 0)), Vector((0, 0, 1)), Vector((0, s * 4, 2.3)), 0.95, 1.1) for s in (1, -1)]
    if grande:                                          # furgoni, camion, bus, Ape: le finestre si allargano fin dove arriva il mezzo
        x, y, z = (max(abs((o.matrix_world @ Vector(b))[k]) for o in mesh for b in o.bound_box) + 0.1 for k in (0, 1, 2))
        viste = [(viste[0][0], *viste[0][1:3], Vector((0, 0, z + 1)), x, y)] + [(d, a, b, Vector((math.copysign(x + 1, c.x), 0, z / 2 + 0.35 * (x + 1))), y, z / 2) for d, a, b, c, _, _ in viste[1:3]] \
            + [(d, a, b, Vector((0, math.copysign(y + 1, c.y), z / 2 + 0.45 * (y + 1))), x, z / 2) for d, a, b, c, _, _ in viste[3:]]
    for d, a, b, c, la, lb in viste:
        for i in range(int(-la / passo), int(la / passo)):
            for j in range(int(-lb / passo), int(lb / passo)):
                p = c + a * (i * passo) + b * (j * passo)
                x = primo(p, d, 9 if not grande else 16)
                if x is None or x[0].z < 0.5 or not (chi[x[1]][0].name.startswith(("Interni", "Volante")) or materiale(x[1]).startswith(("fodera", "plastica_sotto", "cielo"))):
                    continue
                y = primo(x[0] + d * 0.0004, d, 0.05)
                if y is not None and materiale(y[1]).startswith("vernice"):
                    if materiale(x[1]).startswith("plastica_sotto") and not chi[x[1]][0].name.startswith(("Interni", "Volante")):
                        neri += passo * passo * 1e4     # può essere un fascione vero: si confronta con la versione di prima
                        continue
                    tot += passo * passo * 1e4
                    quali[(chi[x[1]][0].name, materiale(x[1]), tuple(round(float(v), 1) for v in x[0]))] += 1
    return tot, neri, quali


def main():
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    da = VEICOLI
    if a[:1] == ["--da"]:
        da, a = a[1], a[2:]
    with open(os.path.join(ROOT, "Modelli", "veicoli_esterni.json"), encoding="utf-8") as f:
        modelli = {m["id"]: m.get("abitacolo") for m in json.load(f)["modelli"]}
    a = a or [k for k, v in modelli.items() if v]
    with open(os.path.join(ROOT, "Modelli", "veicoli_posti.json"), encoding="utf-8") as f:
        posti = json.load(f)
    for x in [x for x in os.listdir(da) if x.startswith("posto_")]:             # le prove fatte con VEICOLI_OUT
        with open(os.path.join(da, x), encoding="utf-8") as f:
            posti.update(json.load(f))
    brutte = 0
    for i in a:
        tutti, buchi, dove, fuori, macchie, neri, quali, dentro = guarda(os.path.join(da, i + ".fbx"), posti[i]["volante"] if modelli.get(i) == "cabina" else None)
        n = 100 * sum(buchi.values()) / max(tutti, 1)
        brutte += n > LIMITE or len(fuori) > 0 or macchie > MACCHIE
        righe = [f"{k[0]}/{k[1]} {100 * v / tutti:.1f}% verso {tuple(round(float(x), 2) for x in np.median([p[:] for p in dove[k]], axis=0))}" for k, v in buchi.most_common(3)]
        print(f"[abitacolo] {i}: buchi {n:.1f}%" + (" ATTENZIONE" if n > LIMITE else "") + (": " + "; ".join(righe) if righe else "")
              + (f"; ATTENZIONE {len(fuori)} punti degli interni fuori, verso {tuple(round(float(x), 2) for x in np.median([p[:] for p in fuori], axis=0))}" if fuori else "")
              + f"; da seduti {dentro:.1f}%; macchie {macchie:.0f} cm2, plastica nera sulla vernice {neri:.0f}" + (f" ATTENZIONE {[(*k, v * 4) for k, v in quali.most_common(3)]}" if macchie > MACCHIE else ""))
    print(f"[abitacolo] {len(a)} mezzi, {brutte} da guardare")


main()
