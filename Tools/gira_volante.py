"""
Chi guida mentre gira il volante: la posa vera del gioco (pilota_moto.py) sul volante mosso dal codice vero (prova_volante.py).

  blender -b --python Tools/gira_volante.py -- --controlla [406 ...]             braccia che si toccano o non arrivano, su tutti i mezzi col volante (un minuto)
  blender -b --python Tools/gira_volante.py -- <uscita.png|.gif> [--vista davanti|occhi|finestrino] [--da s] [--a s] [--quante 8] [--largo 420] 406
La sterzata: dritto, tutto a destra, tutto a sinistra, dritto. Con .png un foglio di fotogrammi, con .gif si muove (serve python3 con pillow).
Le misure della corona sono gli stessi conti di Core/Volante.cs: se si cambia uno si cambia l'altro.
"""
import json
import math
import os
import subprocess
import sys
import tempfile
import types

import bpy
import numpy as np
from mathutils import Matrix, Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "Tools"))
import prova_volante as pv  # noqa: E402

RISORSE = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento")
ALZA, IN_FUORI, MANUBRIO = 0.045, 0.02, 28
# dal centro del volante: posto, punto guardato (destra, su, avanti) e lente
VISTE = {"davanti": ((0.12, 0.60, 0.42), (0, 0.06, -0.12), 30), "occhi": ((0, 0.42, -0.34), (0, -0.06, 0.02), 20), "finestrino": ((-1.15, 0.30, 0.75), (0, 0.10, -0.12), 38)}


def carica(nome):
    with open(os.path.join(ROOT, "Tools", nome + ".py"), encoding="utf-8") as f:
        src = f.read().rsplit("main()", 1)[0]
    m = types.ModuleType(nome)
    m.__file__ = os.path.join(ROOT, "Tools", nome + ".py")
    exec(compile(src, nome, "exec"), m.__dict__)
    return m


class Volante:
    """Core/Volante.cs: dove stringono le mani, in coordinate Unity."""

    def __init__(self, voce, centro):
        g = math.radians(voce["piantone"])
        self.asse, self.alto = np.array([0, math.sin(g), -math.cos(g)]), np.array([0, math.cos(g), math.sin(g)])
        self.c, self.m = np.array(centro, float), np.array(voce["manubrio"], float).reshape(2, 3)
        self.r = np.linalg.norm(self.m[0] - self.c)
        self.ape = abs(voce["seat"][0]) < 0.05

    def corona(self, gradi, lato, r):
        a = math.radians(gradi)
        return self.c + np.array([lato * r * math.cos(a), 0, 0]) + self.alto * r * math.sin(a)

    def mani(self, gira_asse, gradi, destra, sinistra, ad=0, as_=0):
        if self.ape:
            q = gira_asse(self.asse, gradi)
            return [[self.c + q @ ((p - self.c) * [lato, 1, 1]) for p in self.m] for lato in (1, -1)]
        return [[self.corona(a + k * pv.MANO, lato, self.r + IN_FUORI * via) + self.asse * ALZA * via for k in (1, -1)]
                for lato, a, via in ((1, destra, ad), (-1, sinistra, as_))]


def distanza(a, b, c, d):
    """Fra due segmenti, a occhio fitto."""
    t = np.linspace(0, 1, 12)[:, None]
    return np.linalg.norm((a + (b - a) * t)[:, None] - (c + (d - c) * t)[None], axis=2).min()


def centro(posti, i):
    x, y, z = posti[i]["volante"][:3]
    return -x, z, -y


def controlla(pm, clip, voci, posti):
    chi = pm.Persona("uccio", clip)
    male = 0
    giri = np.concatenate(pv.gira(list(pv.prove().values())))
    capita = sorted({tuple(q) for q in (15 * np.round(giri[:, 1:3] / 15)).astype(int).tolist()})     # le coppie di posizioni che capitano davvero
    for i, v in voci.items():
        vo = Volante(v, centro(posti, i))
        casi = [(g, 0, 0) for g in (-MANUBRIO, 0, MANUBRIO)] if vo.ape else [(0, *q) for q in capita]
        vicine, teso, polsi, quando = 9, 0, 9, None
        for g, d, s in casi:
            chi.riparti()
            _, br, _ = pm.in_sella(chi, v["seat"], v["manubrio"], v.get("gambe", 0), v.get("pedane"), v.get("schienale", 0), vo.mani(pm.gira_asse, g, d, s))
            P = {n: (chi.pos("DEF-forearm" + n), chi.pos("DEF-hand" + n), chi.pos("DEF-f_middle.01" + n)) for n in (".R", ".L")}
            ora = min(distanza(*P[".R"][a:a + 2], *P[".L"][b:b + 2]) for a in (0, 1) for b in (0, 1))
            if ora < vicine:
                vicine, quando = ora, (d, s)
            polsi = min(polsi, P[".R"][1][0] - P[".L"][1][0])
            teso = max(teso, *br)
        ko = vicine < 0.08 or polsi < 0.05 or teso > 0.99      # un avambraccio è largo 8 cm
        male += ko
        print(f"[giro] {i} {v['modello']}: braccia mai più vicine di {100 * vicine:.0f} cm, polsi {100 * polsi:.0f} cm, braccio disteso al massimo {teso}, più vicine con le mani a {quando}{' MALE' if ko else ''}")
    print(f"[giro] {len(voci)} mezzi, {male} da guardare")


def main():
    a = sys.argv[sys.argv.index("--") + 1:]

    def opzione(nome, altrimenti):
        if nome not in a:
            return altrimenti
        k = a.index(nome)
        valore = a[k + 1]
        del a[k:k + 2]
        return valore
    vista, da, fino = opzione("--vista", "davanti"), float(opzione("--da", 0.9)), float(opzione("--a", 5.2))
    quante, largo = int(opzione("--quante", 8)), int(opzione("--largo", 420))
    with open(os.path.join(RISORSE, "veicoli.json"), encoding="utf-8-sig") as f:
        voci = {str(v["model"]): v for v in json.load(f)["veicoli"] if v.get("piantone")}
    with open(os.path.join(ROOT, "Modelli", "veicoli_posti.json"), encoding="utf-8") as f:
        posti = json.load(f)
    pm = carica("pilota_moto")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    clip = pm.clip_seduta()
    if "--controlla" in a:
        ids = [x for x in a if x != "--controlla"]
        return controlla(pm, clip, {k: v for k, v in voci.items() if not ids or k in ids}, posti)
    uscita, i = a
    v, vo = voci[i], Volante(voci[i], centro(posti, i))
    n = lambda s: int(s * 60)
    if vo.ape:
        giro = np.zeros((n(6), 5))
        giro[:, 0] = MANUBRIO * np.sin(np.arange(n(6)) / 60 * 1.5)
    else:
        giro = pv.gira([pv.tastiera([0] * n(1) + [1] * n(1.5) + [-1] * n(1.5) + [0] * n(2), 2)])[0]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    chi = pm.Persona("uccio", clip)
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    suoi = set(bpy.data.materials)
    bpy.ops.import_scene.fbx(filepath=os.path.join(RISORSE, "Veicoli", i + ".fbx"))
    fa, sc = carica("foto_auto"), bpy.context.scene
    for m in bpy.data.materials:
        if m.use_nodes and m not in suoi:
            fa.materiale(m, (0.42, 0.03, 0.03, 1))
    fa.luci(sc, False, largo)                            # Cycles: qui senza scheda grafica EEVEE ci mette quattro volte tanto
    sc.cycles.samples = 6
    bpy.data.worlds["cielo"].node_tree.nodes["Background"].inputs[1].default_value = 3
    for o in bpy.data.objects:
        o.hide_render = o.name.startswith("Vetro") or vista == "finestrino" and o.name.startswith("Porta0")
    pezzo = bpy.data.objects["Volante"]
    fermo, perno = pezzo.matrix_world.copy(), pezzo.matrix_world.translation.copy()
    B = lambda q: Vector((-q[0], -q[2], q[1]))
    asse = B(vo.asse)
    cam = sc.camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    sc.collection.objects.link(cam)
    dove, verso, cam.data.lens = VISTE[vista]
    cam.data.clip_start = 0.02
    cam.location = B(vo.c + dove)
    cam.rotation_euler = (B(vo.c + verso) - cam.location).to_track_quat("-Z", "Y").to_euler()
    fogli = tempfile.mkdtemp()
    for k, t in enumerate(np.linspace(da, fino, quante)):
        g, d, s, ad, as_ = giro[min(int(t * 60), len(giro) - 1)]
        chi.riparti()
        pm.in_sella(chi, v["seat"], v["manubrio"], v.get("gambe", 0), v.get("pedane"), v.get("schienale", 0), vo.mani(pm.gira_asse, g, d, s, ad, as_))
        for o in [o for o in bpy.data.objects if o.name.startswith("Pilota")]:
            bpy.data.objects.remove(o, do_unlink=True)
        chi.in_scena()
        if vista == "occhi":                                 # appena davanti alla faccia, guardando il volante
            cam.location = B(chi.pos("DEF-head") + [0, 0.13, 0.17])
            cam.rotation_euler = (B(vo.c + verso) - cam.location).to_track_quat("-Z", "Y").to_euler()
        # a destra = in senso orario visto da chi guida; in Blender l'asse è a specchio
        pezzo.matrix_world = Matrix.Translation(perno) @ Matrix.Rotation(math.radians(-g), 4, asse) @ Matrix.Translation(-perno) @ fermo
        sc.render.filepath = os.path.join(fogli, f"{k:03}.png")
        bpy.ops.render.render(write_still=True)
    print(f"[giro] {i}: fotogrammi in {fogli}")
    unisci = ("import sys,glob;from PIL import Image;d,u,ms=sys.argv[1:];F=[Image.open(f).convert('RGB') for f in sorted(glob.glob(d+'/*.png'))];w,h=F[0].size\n"
              "if u.endswith('.gif'): F[0].save(u,save_all=True,append_images=F[1:],duration=int(ms),loop=0)\n"
              "else:\n c=4;t=Image.new('RGB',(w*c,h*-(-len(F)//c)))\n for k,f in enumerate(F): t.paste(f,(k%c*w,k//c*h))\n t.save(u)")
    subprocess.run(["python3", "-c", unisci, fogli, os.path.abspath(uscita), str(round(1000 * (fino - da) / quante))], check=True)


main()
