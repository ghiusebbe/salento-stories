"""
Foto di controllo delle auto, verniciate e come le disegna Unity: le facce viste da dietro non si vedono (Blender di suo le mostra piene e
nasconde i buchi), i vetri sono trasparenti, la targa dipinta sulla lamiera è nascosta, al volante c'è una persona nella posa del gioco.

  blender -b --python Tools/foto_auto.py -- <uscita.png> [--da <cartella>] [--viste fuori,retro,guida,dentro] [--vuota] [--largo 480] 406 410 ...
Viste: fuori (davanti), retro, lato, guida (finestrino di chi guida), dentro (dal baule verso il parabrezza, senza vetri, schiarita).
Una riga per auto. Circa 4 secondi a foto per processore: con tante auto lanciarne più insieme, su uscite diverse.

Le pieghe scure a ventaglio su una portiera liscia (436, 585, 541) sono di Cycles, che sbaglia la luce radente sui triangoli lunghi: prima di
toccare il modello si guarda la stessa auto con EEVEE (--eevee).
"""
import json
import os
import sys
import tempfile
import types

import bpy
import numpy as np
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RISORSE = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento")
VISTE = {"fuori": ((3.1, -4.0, 1.75), (0, -0.05, 0.7), 46), "retro": ((-3.0, 4.1, 1.9), (0, 0.1, 0.7), 46), "lato": ((2.3, -0.6, 1.5), (0, -0.05, 0.9), 30),
         "guida": ((2.0, -1.5, 1.5), (0.2, -0.1, 0.95), 38), "dentro": ((0, 1.0, 1.18), (0, -0.9, 0.75), 16)}
TINTE = [(0.42, 0.03, 0.03, 1), (0.05, 0.12, 0.30, 1), (0.55, 0.53, 0.47, 1), (0.04, 0.16, 0.09, 1), (0.62, 0.42, 0.08, 1), (0.35, 0.38, 0.42, 1), (0.12, 0.30, 0.36, 1)]


def pilota():
    percorso = os.path.join(ROOT, "Tools", "pilota_moto.py")
    with open(percorso, encoding="utf-8") as f:
        src = f.read().rsplit("main()", 1)[0]
    m = types.ModuleType("pilota_moto")
    m.__file__ = percorso
    exec(compile(src, "pilota_moto", "exec"), m.__dict__)
    return m


def materiale(m, tinta):
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if b is None:
        return
    base = b.inputs["Base Color"]
    if not base.is_linked:
        base.default_value = (*(x ** 2.2 for x in base.default_value[:3]), 1)
    for k in list(b.inputs["Alpha"].links):
        nt.links.remove(k)
    b.inputs["Alpha"].default_value = 1
    if m.name.startswith("vernice"):
        b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = 0.3, 0
        if base.is_linked:
            da = base.links[0].from_socket
            mix = nt.nodes.new("ShaderNodeMix")
            mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
            mix.inputs[0].default_value = 1
            nt.links.new(da, mix.inputs[6])
            mix.inputs[7].default_value = tinta
            nt.links.new(mix.outputs[2], base)
        elif min(base.default_value[:3]) > 0.3:
            base.default_value = tinta
    if m.name.startswith("vetro_auto_chiaro"):
        for k in list(base.links):
            nt.links.remove(k)
        base.default_value = (0.02, 0.03, 0.04, 1)
        b.inputs["Alpha"].default_value, b.inputs["Roughness"].default_value = 0.22, 0.05
        m.surface_render_method = "BLENDED"
    fine = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None)
    if fine and fine.inputs[0].is_linked:                   # come Unity: il retro delle facce non si disegna
        da = fine.inputs[0].links[0].from_socket
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(nt.nodes.new("ShaderNodeNewGeometry").outputs["Backfacing"], mix.inputs[0])
        nt.links.new(da, mix.inputs[1])
        nt.links.new(nt.nodes.new("ShaderNodeBsdfTransparent").outputs[0], mix.inputs[2])
        nt.links.new(mix.outputs[0], fine.inputs[0])


def luci(sc, eevee, largo):
    w = sc.world = bpy.data.worlds.new("cielo")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.66, 0.85, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.5
    s = bpy.data.objects.new("sole", bpy.data.lights.new("sole", "SUN"))
    s.data.energy, s.data.angle, s.rotation_euler = 3, 0.03, (0.8, 0.25, 0.6)
    sc.collection.objects.link(s)
    bpy.ops.mesh.primitive_plane_add(size=60)
    t = bpy.data.materials.new("terra")
    t.use_nodes = True
    t.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.22, 0.21, 0.19, 1)
    bpy.context.object.data.materials.append(t)
    if eevee:
        sc.render.engine = "BLENDER_EEVEE_NEXT"
        sc.eevee.taa_render_samples = 8
    else:
        sc.render.engine = "CYCLES"
        sc.cycles.samples, sc.cycles.use_denoising, sc.cycles.max_bounces, sc.cycles.transparent_max_bounces = 10, True, 5, 24
        sc.render.threads_mode, sc.render.threads = "FIXED", 1
    sc.render.resolution_x, sc.render.resolution_y = largo, largo * 31 // 48
    sc.view_settings.view_transform = "Standard"


def foto(pm, clip, mid, cartella, viste, voce, vuota, largo, eevee, dove, volante=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    bpy.ops.import_scene.fbx(filepath=os.path.join(cartella, mid + ".fbx"))
    auto = [m for m in bpy.data.materials if m.use_nodes]
    nascosta = bpy.data.materials.new("nascosta")           # Core/Targhe.cs nasconde la targa dipinta e ne monta una sua
    nascosta.use_nodes = True
    nt = nascosta.node_tree
    nt.links.new(nt.nodes.new("ShaderNodeBsdfTransparent").outputs[0], nt.nodes["Material Output"].inputs[0])
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name != "Targhe":
            for s in o.material_slots:
                if s.material and s.material.name.startswith("targa"):
                    s.material = nascosta
    if voce.get("manubrio") and not vuota:
        prima = set(bpy.data.objects)
        chi = pm.Persona("uccio", clip)
        for o in [o for o in bpy.data.objects if o not in prima]:
            bpy.data.objects.remove(o, do_unlink=True)
        pm.in_sella(chi, voce["seat"], voce["manubrio"], voce.get("gambe", 0), voce["pedane"], voce.get("schienale", 0))
        chi.in_scena()
    for m in auto:
        materiale(m, TINTE[int(mid) % len(TINTE)])
    scocca = bpy.data.objects["Scocca"]
    p = np.array([(scocca.matrix_world @ v.co)[:] for v in scocca.data.vertices])
    tetto = 0 if volante else float(np.percentile(p[(abs(p[:, 0]) < 0.4) & (abs(p[:, 1]) < 0.6)][:, 2], 90))
    luci(sc, eevee, largo)
    cam = sc.camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    sc.collection.objects.link(cam)
    cam.data.clip_start = 0.03
    tutto = [o.matrix_world @ Vector(c) for o in bpy.data.objects if o.type == "MESH" and o.name.startswith(("Scocca", "Paraurti")) for c in o.bound_box]
    largo_mezzo, lungo = (max(abs(p[k]) for p in tutto) for k in (0, 1))
    righe = []
    for v in viste:
        da, verso, mm = Vector(VISTE[v][0]), Vector(VISTE[v][1]), VISTE[v][2]
        if volante:                                         # furgoni, camion, bus, Ape: le viste della cabina seguono il volante, quelle da fuori la lunghezza
            passo = Vector((0, volante[1] + 0.35, volante[2] - 0.87))
            if v == "dentro":                               # dalla testa di chi sta in mezzo: più indietro c'è la paratia
                da, verso, mm = Vector((-0.12, min(volante[1] + 0.72, volante[11] - 0.12), min(volante[2] + 0.48, volante[12] + 0.06))), Vector((0.12, volante[1] - 0.5, volante[2] - 0.05)), 14
            elif v in ("guida", "lato"):
                da, verso = da + passo + Vector((largo_mezzo - 0.85, 0, 0)), verso + passo
            else:
                k = max(lungo / 2.1, max(p.z for p in tutto) / 1.6, 0.7)
                da, verso = da * k, verso * k
        else:
            da.z = tetto - 0.24 if v == "dentro" else da.z + (tetto - 1.41) * 0.9
            verso.z += (tetto - 1.41) * 0.6
        cam.location, cam.data.lens, cam.rotation_euler = da, mm, (verso - da).to_track_quat("-Z", "Y").to_euler()
        for o in bpy.data.objects:
            if o.type == "MESH":
                o.hide_render = v == "dentro" and o.name.startswith("Vetro")
        sc.render.filepath = os.path.join(dove, f"{mid}_{v}.png")
        bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(sc.render.filepath)
        a = np.empty(len(im.pixels), dtype=np.float32)
        im.pixels.foreach_get(a)
        a = a.reshape(im.size[1], im.size[0], 4)
        righe.append(np.concatenate([a[..., :3] ** 0.45, a[..., 3:]], axis=2) if v == "dentro" else a)
    return np.concatenate(righe, axis=1)


def main():
    a = sys.argv[sys.argv.index("--") + 1:]

    def opzione(nome, altrimenti):
        if nome not in a:
            return altrimenti
        k = a.index(nome)
        valore = a[k + 1]
        del a[k:k + 2]
        return valore
    cartella = opzione("--da", os.path.join(RISORSE, "Veicoli"))
    viste = opzione("--viste", "fuori,retro,guida,dentro").split(",")
    largo = int(opzione("--largo", "480"))
    vuota, eevee = "--vuota" in a, "--eevee" in a
    uscita, *ids = [x for x in a if not x.startswith("--")]
    with open(os.path.join(RISORSE, "veicoli.json"), encoding="utf-8-sig") as f:
        voci = {str(v["model"]): v for v in json.load(f)["veicoli"]}
    with open(os.path.join(ROOT, "Modelli", "veicoli_posti.json"), encoding="utf-8") as f:
        posti = json.load(f)
    for x in [x for x in os.listdir(cartella) if x.startswith("posto_")]:       # le prove fatte con VEICOLI_OUT
        with open(os.path.join(cartella, x), encoding="utf-8") as f:
            posti.update(json.load(f))
    volanti = {k: v["volante"] + (v.get("sedile") or []) for k, v in posti.items() if v}
    pm = pilota()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    clip = pm.clip_seduta()
    with tempfile.TemporaryDirectory() as dove:
        tutte = [foto(pm, clip, i, cartella, viste, voci[i], vuota, largo, eevee, dove, volanti.get(i) if voci[i].get("tipo", "auto") != "auto" else None) for i in ids]
    foglio = np.concatenate(tutte[::-1], axis=0)
    im = bpy.data.images.new("foglio", foglio.shape[1], foglio.shape[0])
    im.pixels.foreach_set(foglio.ravel())
    im.filepath_raw, im.file_format = os.path.abspath(uscita), "PNG"
    im.save()
    print(f"FOTO {len(ids)} auto -> {im.filepath_raw}")


main()
