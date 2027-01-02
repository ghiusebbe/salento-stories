"""
Guarda un oggetto di Props (le stanze in cui si entra) come lo disegna il gioco: legge il JSON esportato, non la scena di Blender, e le facce viste
da dietro sono trasparenti. Le anteprime degli script dei modelli non lo fanno: un pannello girato al contrario o un pezzo dimenticato lì non si vede.

    blender -b --python Tools/guarda_interno.py -- <nome> <immagine.png> <x,y,z da dove> <x,y,z verso dove> [lente]

Coordinate di Unity: x di lato, y in alto, z verso il fondo. Esempio: ferramenta_interno /tmp/a.png -1,1.7,-1.3 -2.8,1.75,-1.3 24
"""
import json
import os
import sys

import bpy
from mathutils import Vector

DATI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento")


def materiale(m, mappa=None):
    k = bpy.data.materials.new(m["name"])
    k.use_nodes = True
    t, N = k.node_tree, k.node_tree.nodes
    N.clear()

    def per(a, b):
        x = N.new("ShaderNodeMix")
        x.data_type, x.blend_type, x.inputs[0].default_value = "RGBA", "MULTIPLY", 1
        t.links.new(a, x.inputs[6])
        t.links.new(b, x.inputs[7])
        return x.outputs[2]

    tinta = N.new("ShaderNodeRGB")
    tinta.outputs[0].default_value = (*(c ** 2.2 for c in m["color"][:3]), 1)
    colore = tinta.outputs[0]
    file = os.path.join(DATI, "Textures", (m.get("tex") or "") + ".png")
    if m.get("tex") and os.path.exists(file):
        im = N.new("ShaderNodeTexImage")
        im.image = bpy.data.images.load(file, check_existing=True)
        colore = per(im.outputs[0], colore)
    if mappa:                                      # la luce nell'immagine della stanza (luce_mappa.py), con gli stessi conti dello shader
        dove, im = N.new("ShaderNodeUVMap"), N.new("ShaderNodeTexImage")
        dove.uv_map = "uv2"
        im.image = bpy.data.images.load(os.path.join(DATI, "Textures", mappa + ".jpg"), check_existing=True)
        im.image.colorspace_settings.name = "Non-Color"
        t.links.new(dove.outputs[0], im.inputs[0])
        luce = N.new("ShaderNodeGamma")
        luce.inputs[1].default_value = 2.2
        doppia = N.new("ShaderNodeVectorMath")
        doppia.operation, doppia.inputs[1].default_value = "SCALE", (0, 0, 0)
        doppia.inputs["Scale"].default_value = 2
        t.links.new(im.outputs[0], doppia.inputs[0])
        t.links.new(doppia.outputs[0], luce.inputs[0])
    else:
        luce = N.new("ShaderNodeVertexColor")
        luce.layer_name = "luce"
    e, vuoto, mix, lato, esce = (N.new("ShaderNode" + n) for n in ("Emission", "BsdfTransparent", "MixShader", "NewGeometry", "OutputMaterial"))
    t.links.new(per(colore, luce.outputs[0]), e.inputs[0])
    t.links.new(lato.outputs["Backfacing"], mix.inputs[0])
    t.links.new(e.outputs[0], mix.inputs[1])
    t.links.new(vuoto.outputs[0], mix.inputs[2])
    t.links.new(mix.outputs[0], esce.inputs[0])
    return k


def carica(nome):
    d = json.load(open(os.path.join(DATI, "Props", nome + ".json"), encoding="utf-8"))
    mat = [materiale(m) for m in d["materials"]]
    con_mappa = [materiale(m, d["mappa"]) for m in d["materials"]] if d.get("mappa") else mat
    for p in d["parts"]:
        v, f = p["v"], p["t"]
        me = bpy.data.meshes.new(nome)
        me.from_pydata([(v[i], v[i + 2], v[i + 1]) for i in range(0, len(v), 3)], [], [(f[i], f[i + 2], f[i + 1]) for i in range(0, len(f), 3)])
        me.materials.append((con_mappa if p.get("uv2") else mat)[p["m"]])
        me.uv_layers.new(name="uv")
        if p.get("uv2"):
            me.uv_layers.new(name="uv2")
            for l, q in zip(me.loops, me.uv_layers["uv2"].data):
                q.uv = p["uv2"][2 * l.vertex_index:2 * l.vertex_index + 2]
        me.color_attributes.new("luce", "FLOAT_COLOR", "CORNER")
        uv, luce = me.uv_layers["uv"], me.color_attributes["luce"]      # si prendono dopo: aggiungere uno strato sposta gli altri
        for l in me.loops:
            i = l.vertex_index
            if p.get("uv"):
                uv.data[l.index].uv = p["uv"][2 * i:2 * i + 2]
            luce.data[l.index].color = (*((x / 127.5) ** 2.2 for x in p["c"][3 * i:3 * i + 3]), 1) if p.get("c") else (0.6, 0.6, 0.6, 1)
        bpy.context.scene.collection.objects.link(bpy.data.objects.new(nome, me))


nome, file, da, verso, *lente = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine, s.cycles.samples, s.cycles.max_bounces, s.cycles.transparent_max_bounces = "CYCLES", 12, 0, 12
s.view_settings.view_transform = "Standard"
s.world = bpy.data.worlds.new("w")
s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs[0].default_value = (0.45, 0.65, 0.9, 1)
carica(nome)
(x, y, z), (a, b, c) = ([float(n) for n in q.split(",")] for q in (da, verso))
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
s.collection.objects.link(cam)
cam.data.lens = float(lente[0]) if lente else 20
cam.location = (x, z, y)
cam.rotation_euler = Vector((a - x, c - z, b - y)).to_track_quat("-Z", "Y").to_euler()
s.camera, s.render.resolution_x, s.render.resolution_y, s.render.filepath = cam, 1200, 750, os.path.abspath(file)
bpy.ops.render.render(write_still=True)
