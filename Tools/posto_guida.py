"""
Dove sta seduto chi guida un'auto coi vetri trasparenti: calcola "seat", "manubrio", "pedane", "gambe", "schienale" e "piantone" di veicoli.json.

Parte da volante e sedile misurati da Modelli/abitacolo.py mentre rifà l'auto (Modelli/veicoli_posti.json), cerca coi raggi cuscino,
schienale, pavimento e tetto nell'FBX, e prova la posa vera (Tools/pilota_moto.py, gli stessi conti del gioco) con due persone: le mani
devono arrivare al volante senza chinarsi, i piedi ai pedali, la testa sotto il tetto. L'auto di riferimento, messa a posto a occhio e
approvata, è la 406: le distanze fra anche, cuscino e schienale sono le sue.

  blender -b --python Tools/posto_guida.py -- [--da <cartella>] [--scrivi] 410 436 ...    (senza --scrivi dice solo i numeri)
Prima: git lfs pull --include="Assets/Salento/Animazioni/animazioni.fbx,Assets/Salento/Resources/Salento/Personaggi/uccio.fbx,..."
"""
import json
import math
import os
import re
import sys
import types

import bpy
import numpy as np
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Modelli"))
import abitacolo  # noqa: E402

RISORSE = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento")
CHI = ("uccio", "carabiniere_01")                       # il secondo ha il cappello: può entrare nella stoffa del tetto, non uscirne
CUSCINO, SCHIENA, GRADI = 0.0, 0.0, 0.0                 # dalla 406, vedi taratura()
RIF = {"anche": (0.335, 0.1165, 0.4065), "schienale": 21}


def pilota():
    with open(os.path.join(ROOT, "Tools", "pilota_moto.py"), encoding="utf-8") as f:
        src = f.read().rsplit("main()", 1)[0]
    m = types.ModuleType("pilota_moto")
    m.__file__ = os.path.join(ROOT, "Tools", "pilota_moto.py")
    exec(compile(src, "pilota_moto", "exec"), m.__dict__)
    return m


class Auto:
    def __init__(self, percorso, dati):
        prima = set(bpy.data.objects)
        bpy.ops.import_scene.fbx(filepath=percorso)
        bpy.context.view_layer.update()
        nuovi = [o for o in bpy.data.objects if o not in prima]
        mesh = [o for o in nuovi if o.type == "MESH"]
        self.dentro, _ = abitacolo.albero([o for o in mesh if o.name.startswith(("Interni", "Volante", "DettagliScocca"))])
        self.tutto, _ = abitacolo.albero(mesh)              # anche i vetri: in certe auto sopra la testa c'è il parabrezza
        for o in nuovi:
            bpy.data.objects.remove(o, do_unlink=True)
        self.c, self.r, self.n = np.array(dati["volante"][:3]), dati["volante"][3], np.array(dati["volante"][4:])
        self.lo, self.hi = np.array(dati["sedile"][:3]), np.array(dati["sedile"][3:])
        self.dietro = dati.get("dietro", 0)                 # sedile riportato indietro dopo: chi guida non lo segue
        xm = (self.lo[0] + self.hi[0]) / 2
        self.x = float(self.c[0] if abs(xm - self.c[0]) < 0.07 else (xm + self.c[0]) / 2)

    def raggio(self, da, verso, albero=None):
        q = (albero or self.dentro).ray_cast(Vector(da), Vector(verso))
        return None if q[0] is None else q[0]

    def misura(self):
        """Altezza del cuscino, faccia dello schienale (y) e quanto è inclinato, in gradi."""
        prof = self.hi[1] - self.lo[1]
        x = (self.lo[0] + self.hi[0]) / 2
        alti = [q.z for f in (0.28, 0.36, 0.44, 0.52) if (q := self.raggio((x, self.lo[1] + self.dietro + f * prof, self.lo[2] + 0.78 * (self.hi[2] - self.lo[2])), (0, 0, -1)))]
        zc = float(np.median([z for z in alti if z > self.lo[2] + 0.06] or [self.lo[2] + 0.2]))
        yy = []
        for dz in (0.20, 0.40):
            z = min(zc + dz, self.hi[2] - 0.04)
            q = self.raggio((x, self.lo[1] + self.dietro + 0.40 * prof, z), (0, 1, 0))
            yy.append((z, q.y - self.dietro if q else self.hi[1] - 0.12))
        inclina = math.degrees(math.atan2(yy[1][1] - yy[0][1], max(yy[1][0] - yy[0][0], 0.05)))
        return zc, float(yy[0][1]), inclina if 5 < inclina < 42 else 25.0        # un raggio finito fuori dal sedile


def taratura(posti, cartella):
    global CUSCINO, SCHIENA, GRADI
    zc, yb, inc = Auto(os.path.join(cartella, "406.fbx"), posti["406"]).misura()
    CUSCINO, SCHIENA, GRADI = RIF["anche"][2] - zc, RIF["anche"][1] - yb, RIF["schienale"] - inc
    print(f"[posto] taratura sulla 406: cuscino a {zc:.3f}, schienale a y {yb:.3f} e {inc:.0f} gradi")


def calcola(pm, persone, a):
    c, r, n = a.c, a.r, a.n
    u = np.array([-1.0, 0, 0])                          # verso il centro dell'auto: la mano destra
    w = np.cross(u, n)
    w = w / np.linalg.norm(w)
    w = w if w[2] > 0 else -w
    mano = [c + (u * math.cos(t) + w * math.sin(t)) * r for t in (math.radians(21), math.radians(-5))]
    if r > 0.3:                                         # il manubrio dell'Ape: la manopola, da dentro a fuori
        mano = [c + np.array([-(r - 0.07), -0.02, 0]), c + np.array([-(r - 0.01), 0.02, 0])]
    man = [float(v) for p in mano for v in (-p[0], p[2], -p[1])]
    zc, yb, inc = a.misura()
    hz, hy = zc + CUSCINO, yb + SCHIENA
    # il corpo è sempre quello: se il sedile è troppo vicino o lontano dal volante conta il volante
    sch = min(max(inc + GRADI, 12), 30)
    migliore = None
    mosse = sorted((ab * 3 + piu * 0.02 + abs(sp) * 2, ab, piu, sp) for ab in (0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.13, 0.16) for piu in (0, 3, 6, 9, 12, 15)
                   for sp in (0, 0.03, -0.03, 0.06, -0.06, 0.09, -0.09, 0.13, 0.17, 0.21, 0.26, 0.31))
    for costo, abbassa, piu, sposta in mosse:           # dalla più piccola: appena una basta, le altre non servono
        if migliore is not None and costo >= migliore[0]:
            break
        s = min(sch + piu, 40)
        anche = (a.x, hy - sposta, hz - abbassa)
        sella = [-a.x, anche[2] - float(pm.ANCHE[1]), -anche[1] - float(pm.ANCHE[2])]
        x = a.x
        q = a.raggio((x - 0.09, anche[1] - 0.62, zc), (0, 0, -1))
        terra = min(max(q.z if q else zc - 0.22, zc - 0.34), zc - 0.08)
        lung = persone[0][2] * 0.86
        avanti = math.sqrt(max(lung ** 2 - (anche[2] - terra - 0.13) ** 2, 0.2))
        muro = a.raggio((x - 0.09, anche[1] - 0.45, terra + 0.14), (0, -1, 0))
        yp = anche[1] - avanti
        if muro is not None:
            yp = max(yp, muro.y + 0.02)
        ped = [-(x - 0.09), terra + 0.05, -yp, -(x + 0.13), terra + 0.04, -(yp + 0.04)]
        voto, righe = costo, []
        for k, (nome, pers, _, cima) in enumerate(persone):
            pers.riparti()
            gradi, braccia, piedi = pm.in_sella(pers, sella, man, 4, ped, s)
            t = pers.pos("DEF-head")            # x, su, avanti
            alto = t[1] + cima
            tetto = a.tutto.ray_cast(Vector((-t[0], -t[2], t[1])), Vector((0, 0, 1)))[0]
            aria = (tetto.z if tetto else 9) - alto
            righe.append((nome, gradi, max(braccia), [p[0] for p in piedi], round(aria, 3)))
            voto += gradi * 0.25 + max(max(braccia) - 0.95, 0) * 20 + max(0.62 - min(braccia), 0) * 4
            voto += max((0.0 if k == 0 else -0.05) - aria, 0) * 60
            if gradi or min(aria, 1) < -0.15:
                voto += 1
        if migliore is None or voto < migliore[0] - 1e-6:
            migliore = (voto, sella, ped, s, righe, (abbassa, piu, sposta))
    voto, sella, ped, s, righe, mosse = migliore
    return {"seat": [round(float(v), 3) for v in sella], "manubrio": [round(v, 3) for v in man],
            "pedane": [round(float(v), 3) for v in ped], "gambe": 4, "schienale": int(round(s)),
            "piantone": int(round(math.degrees(math.asin(a.n[2]))))}, voto, righe, mosse


def scrivi(mid, d):
    p = os.path.join(RISORSE, "veicoli.json")
    with open(p, encoding="utf-8", newline="") as f:
        t = f.read()
    i = t.index(f'"model": {mid},')
    fine = t.index("}", i)
    riga = t[i:fine]
    for k in d:
        riga = re.sub(r',\s*"%s": (\[[^\]]*\]|[-\d.]+)' % k, "", riga)
    riga = riga.rstrip() + "".join(f', "{k}": {json.dumps(v)}' for k, v in d.items()) + (" " if t[fine - 1] == " " else "")
    t = t[:i] + riga + t[fine:]
    json.loads(t.lstrip("\ufeff"))
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(t)


def main():
    a = sys.argv[sys.argv.index("--") + 1:]
    cartella = os.path.join(RISORSE, "Veicoli")
    with open(os.path.join(ROOT, "Modelli", "veicoli_posti.json"), encoding="utf-8") as f:
        posti = json.load(f)
    if a[:1] == ["--da"]:
        cartella, a = a[1], a[2:]
        for x in os.listdir(cartella):
            if x.startswith("posto_"):
                with open(os.path.join(cartella, x), encoding="utf-8") as f:
                    posti.update(json.load(f))
    salva = "--scrivi" in a
    a = [x for x in a if x != "--scrivi"]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    pm = pilota()
    clip = pm.clip_seduta()
    persone = []
    for nome in CHI:
        p = pm.Persona(nome, clip)
        gamba = sum(np.linalg.norm(p.pos(f"DEF-{u}.R") - p.pos(f"DEF-{v}.R")) for u, v in (("thigh", "shin"), ("shin", "foot")))
        cima = max(v[:, 1].max() for _, v, _ in p.mesh) - p.pr[p.nomi.index("DEF-head")][1]
        persone.append((nome, p, float(gamba), float(cima)))
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    taratura(posti, cartella)
    for mid in a:
        if not posti.get(mid) or not posti[mid].get("sedile"):
            print(f"[posto] {mid}: ATTENZIONE, non so dove sono volante e sedile")
            continue
        d, voto, righe, mosse = calcola(pm, persone, Auto(os.path.join(cartella, mid + ".fbx"), posti[mid]))
        print(f"[posto] {mid}: voto {voto:.2f}{' ATTENZIONE' if voto > 1.2 else ''} {json.dumps(d)} mosse {mosse} " +
              "; ".join(f"{x[0]}: busto {x[1]}, braccia {x[2]}, gambe {x[3]}, aria {x[4]}" for x in righe), flush=True)
        if salva:
            scrivi(mid, d)


main()
