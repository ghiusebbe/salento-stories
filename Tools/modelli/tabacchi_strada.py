"""
La via che si vede dalla vetrina del tabacchi, di giorno e di notte: due foto di una strada di paese fatta qui (case di pietra leccese,
basolato, una Cinquino parcheggiata), messe dietro il vetro da Missions/Tabacchi.cs secondo l'ora. Prima serve il modello dell'auto:

    git lfs pull --include="Assets/Salento/Resources/Salento/Veicoli/401.fbx"
    blender -b -t 4 --python Tools/modelli/tabacchi_strada.py      scrive Textures/props/tab_strada.png e tab_strada_notte.png
"""
import math
import os
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comune import RADICE, _collega, box, cilindro, materiale, nuova_scena, srgb, uv_cubo  # noqa: E402

RIS = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento")
LARGO, ALTO = 4.9, 2.35             # il vetro: VETRINA di negozio.py


def foto(nome, file, tinta=(1, 1, 1)):
    m = materiale(nome, srgb(200, 200, 200))
    n = m.node_tree
    i, mix = n.nodes.new("ShaderNodeTexImage"), n.nodes.new("ShaderNodeMixRGB")
    i.image = bpy.data.images.load(os.path.join(RIS, "Textures", file + ".png"), check_existing=True)
    mix.blend_type, mix.inputs[0].default_value, mix.inputs[2].default_value = "MULTIPLY", 1, (*tinta, 1)
    n.links.new(i.outputs[0], mix.inputs[1])
    n.links.new(mix.outputs[0], next(x for x in n.nodes if x.type == "BSDF_PRINCIPLED").inputs["Base Color"])
    return m


def casa(x, l, alta, muro, infissi, aperture, M, balcone=None):
    """aperture: [(x, larga, z, alta, accesa)]; quelle a terra sono porte."""
    F = 7.5                                                       # il filo della facciata
    uv_cubo(box("casa", (x + l / 2, F + 1, -0.15), (l, 2, alta), muro), 1.0)
    uv_cubo(box("zoccolo", (x + l / 2, F - 0.03, -0.15), (l, 0.06, 0.6), M["conci"]), 1.0)
    uv_cubo(box("cornicione", (x + l / 2, F - 0.12, alta - 0.35), (l, 0.3, 0.2), M["conci"]), 1.0)
    for a, w, z, h, accesa in aperture:
        a += x
        uv_cubo(box("cornice", (a, F - 0.04, z - (0.1 if z > 0 else 0)), (w + 0.36, 0.1, h + 0.3), M["conci"]), 1.0)
        box("vano", (a, F - 0.085, z), (w, 0.03, h), M["luce"] if accesa else M["scuro"])
        if z > 0:                                                 # persiane aperte ai lati
            for s in (-1, 1):
                box("persiana", (a + s * (w * 0.75 + 0.02), F - 0.11, z), (w / 2, 0.04, h), infissi)
                for k in range(int(h / 0.12)):
                    box("stecca", (a + s * (w * 0.75 + 0.02), F - 0.14, z + 0.05 + k * 0.12), (w / 2 - 0.1, 0.02, 0.05), M["ombra"])
        else:
            for s in (-1, 1):
                box("porta", (a + s * w / 4, F - 0.11, 0), (w / 2 - 0.02, 0.05, h * 0.8), infissi)
                for k in (0.12, 1.0):
                    box("specchio", (a + s * w / 4, F - 0.145, k), (w / 2 - 0.2, 0.02, 0.7), M["ombra"])
    if balcone:
        a, w, z = balcone
        a += x
        uv_cubo(box("balcone", (a, F - 0.45, z - 0.16), (w, 0.9, 0.14), M["conci"]), 1.0)
        for s in (-1, 1):
            uv_cubo(box("mensola", (a + s * (w / 2 - 0.3), F - 0.3, z - 0.5), (0.2, 0.6, 0.34), M["conci"]), 1.0)
        box("corrimano", (a, F - 0.87, z + 0.95), (w, 0.04, 0.04), M["ferro"])
        for k in range(int(w / 0.12) + 1):
            box("ferro", (a - w / 2 + k * 0.12, F - 0.87, z), (0.02, 0.02, 0.95), M["ferro"])


def vaso(x, y, M, r=0.24):
    cilindro("vaso", (x, y, -0.15), r * 0.75, r * 1.7, M["cotto"], 14, r)
    for k in range(14):
        a = k * 2.4
        cilindro("foglie", (x + r * 0.8 * math.cos(a) * (k % 3) / 2, y + r * 0.8 * math.sin(a) * (k % 3) / 2, r * 0.6 + 0.05 * (k % 5)), r * 0.45, r * 0.8, M["fiore" if k % 5 == 0 else "foglie"], 6, 0.05)


def scena(notte):
    nuova_scena()
    import _comune
    _comune._materiali.clear()
    M = {k: materiale("v_" + k, srgb(*v)) for k, v in {"verde": (46, 84, 62), "ferro": (30, 32, 34), "scuro": (38, 40, 44), "ombra": (34, 62, 48), "cotto": (176, 96, 58),
                                                     "foglie": (62, 104, 46), "fiore": (196, 40, 60), "marrone": (104, 66, 40), "azzurro": (86, 128, 146)}.items()}
    M["luce"] = materiale("v_luce", srgb(255, 206, 128), emissione=srgb(255, 200, 120)) if notte else M["scuro"]
    M["conci"] = foto("v_conci", "props/tab_conci")
    giallo, rosa = foto("v_giallo", "props/tab_intonaco"), foto("v_rosa", "props/tab_intonaco", (1.0, 0.80, 0.72))
    uv_cubo(box("via", (0, 4, -0.3), (60, 8, 0.15), foto("v_basole", "basolato")), 3.0)
    uv_cubo(box("marciapiede", (0, 7.1, -0.16), (60, 0.9, 0.08), M["conci"]), 1.0)
    casa(-13.5, 8.7, 6.2, giallo, M["marrone"], [(2.4, 1.2, 0, 2.5, False), (5.6, 1.1, 0.95, 1.4, True), (7.5, 1.1, 0, 2.5, False), (4.5, 1.1, 3.7, 1.7, True)], M)
    casa(-4.8, 7.3, 7.2, M["conci"], M["verde"], [(1.5, 1.0, 0.95, 1.5, notte), (3.9, 1.5, 0, 2.7, False), (6.1, 1.0, 0.95, 1.5, False), (1.5, 1.0, 3.9, 2.1, False), (3.9, 1.1, 3.9, 2.1, True), (6.1, 1.0, 3.9, 2.1, False)], M, (3.9, 2.6, 3.85))
    casa(2.5, 9.5, 5.6, rosa, M["azzurro"], [(1.7, 1.3, 0, 2.5, False), (4.2, 1.1, 0.95, 1.4, True), (7.2, 1.3, 0, 2.5, False), (3, 1.1, 3.5, 1.5, False)], M)
    for x in (-2.0, 0.2, 2.9):
        vaso(x, 7.05, M)
    gia = set(bpy.context.scene.objects)
    bpy.ops.import_scene.fbx(filepath=os.path.join(RIS, "Veicoli", "401.fbx"), use_anim=False)
    auto = [o for o in bpy.context.scene.objects if o not in gia]
    bpy.context.view_layer.update()
    p = [o.matrix_world @ Vector(c) for o in auto if o.type == "MESH" for c in o.bound_box]
    base = bpy.data.objects.new("auto", None)
    _collega(base)
    for o in auto:
        o.hide_render = "collider" in o.name.lower() or "LOD1" in o.name
        if o.parent is None:
            o.parent = base
        for s in o.material_slots if o.type == "MESH" else ():       # la carrozzeria nel file è bianca: il colore lo mette il gioco
            b = next((n for n in s.material.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if s.material and s.material.use_nodes else None
            if b and not b.inputs["Base Color"].is_linked and min(b.inputs["Base Color"].default_value[:3]) > 0.75:
                b.inputs["Base Color"].default_value = (*srgb(172, 196, 176)[:3], 1)
    base.rotation_euler, base.location = (0, 0, math.pi / 2), (2.1, 5.7, -0.15 - min(v.z for v in p))

    sc = bpy.context.scene
    luce = bpy.data.objects.new("Sole", bpy.data.lights.new("Sole", "SUN"))
    _collega(luce)
    luce.rotation_euler = (math.radians(50), 0, math.radians(-38))
    luce.data.energy, luce.data.color = (0.12, (0.6, 0.7, 1)) if notte else (2.3, (1, 0.93, 0.8))
    w = sc.world or bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    sfondo = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    sfondo.inputs[0].default_value, sfondo.inputs[1].default_value = ((0.05, 0.08, 0.2, 1), 0.5) if notte else ((0.5, 0.68, 0.95, 1), 0.75)
    if notte:                                                     # un lampione a muro
        for x in (-3.9, 1.6):
            l = bpy.data.objects.new("Lampione", bpy.data.lights.new("Lampione", "POINT"))
            _collega(l)
            l.location, l.data.energy, l.data.color = (x, 6.6, 3.3), 130, (1, 0.72, 0.4)
    c = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
    _collega(c)
    c.location, c.rotation_euler = (0, -2.6, 1.6), (math.pi / 2, 0, 0)
    c.data.sensor_width, c.data.lens, c.data.shift_y = 36, 36 * 2.6 / LARGO, (ALTO / 2 - 1.6) / LARGO
    sc.camera = c
    sc.render.engine, sc.cycles.samples, sc.cycles.use_denoising = "CYCLES", 32, True
    sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x, sc.render.resolution_y = 512, 246
    sc.render.filepath = os.path.join(RIS, "Textures", "props", "tab_strada" + ("_notte" if notte else "") + ".png")
    bpy.ops.render.render(write_still=True)


for n in (False, True):
    scena(n)
