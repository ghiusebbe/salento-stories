"""
Uccio coi vestiti a pezzi, nelle pose vere del gioco. Da lanciare con Blender:

    blender -b --python Tools/anteprima_vestiti.py -- <uscita.png> <sopra+sotto+scarpe[:clip[:secondi[:gradi]]]> [...]
        [--da <cartella dei capi>] [--busto] [--punto 420] [--texture capo=cartella]

  I capi si scrivono senza "uccio_su_", "uccio_giu_", "uccio_scarpe_": maglietta+bermuda+tela:Jog_Fwd_Loop:0.3:30
  --texture maglietta=uccio_maglietta_verde_tex: altre immagini sullo stesso capo. gradi: 0 di fronte, 180 di spalle.
  Serve git lfs pull --include="Assets/Salento/Resources/Salento/Personaggi/uccio*".
"""
import math
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F

a, pos, da, busto, punto, tex = sys.argv[sys.argv.index("--") + 1:], [], F.PERSONAGGI, False, 420, {}
while a:
    x = a.pop(0)
    if x == "--da": da = os.path.abspath(a.pop(0))
    elif x == "--busto": busto = True
    elif x == "--punto": punto = int(a.pop(0))
    elif x == "--texture": k, v = a.pop(0).split("="); tex[k] = v
    else: pos.append(x)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
LARGO = .72 if busto else 1.0


def capo(nome, file, clip, t, gradi, x):
    prima = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=file, use_anim=False)
    nuovi = [o for o in bpy.data.objects if o not in prima]
    o = next(o for o in nuovi if o.type == "MESH")
    o.modifiers.clear()
    if o.data.shape_keys: o.shape_key_clear()
    o.parent = None; o.matrix_world.identity()
    v = F.Corpo(file).posa(*F.Clip(clip).a(t))
    c, s = math.cos(math.radians(gradi)), math.sin(math.radians(gradi)); w = np.empty_like(v); px, py = -v[:, 0], -v[:, 2]
    w[:, 0], w[:, 1], w[:, 2] = px * c - py * s + x, px * s + py * c, v[:, 1]
    o.data.vertices.foreach_set("co", w.ravel()); o.data.normals_split_custom_set([(0, 0, 0)] * len(o.data.loops)); o.data.update()
    for m in o.data.materials:
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        for k in ("Metallic", "Specular IOR Level", "Roughness"):
            for l in list(b.inputs[k].links): m.node_tree.links.remove(l)
        b.inputs["Roughness"].default_value, b.inputs["Specular IOR Level"].default_value, b.inputs["Metallic"].default_value = .85, .15, 0
        for n in m.node_tree.nodes:
            if n.type != "TEX_IMAGE" or not n.image: continue
            f = bpy.path.abspath(n.image.filepath).replace("\\", "/"); cart, base = os.path.basename(os.path.dirname(f)), os.path.basename(f)
            if nome in tex and "head" not in base: cart = tex[nome]
            f = next((q for q in (os.path.join(da, cart, base), os.path.join(F.PERSONAGGI, cart, base)) if os.path.exists(q)), None)
            if f: n.image = bpy.data.images.load(f, check_existing=True); n.image.colorspace_settings.name = "sRGB" if "color" in base else "Non-Color"
            else: print("MANCA", cart, base)
    for q in nuovi:
        if q is not o: bpy.data.objects.remove(q)


for i, p in enumerate(pos[1:]):
    chi, clip, t, gradi = (p.split(":") + ["Gesto_Fermo_Loop", "0", "0"][len(p.split(":")) - 1:])[:4]
    for parte, nome in zip(("su", "giu", "scarpe"), chi.split("+")):
        capo(nome, os.path.join(da, f"uccio_{parte}_{nome}.fbx"), clip, float(t), float(gradi), (i - (len(pos) - 2) / 2) * LARGO)
luce = bpy.data.objects.new("sole", bpy.data.lights.new("sole", "SUN")); sc.collection.objects.link(luce)
luce.data.energy, luce.data.angle, luce.rotation_euler = 3.1, .06, (math.radians(50), 0, math.radians(-35))
w = sc.world = bpy.data.worlds.new("cielo"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value, w.node_tree.nodes["Background"].inputs[1].default_value = (.55, .62, .70, 1), .75
bpy.ops.mesh.primitive_plane_add(size=40)
cam = sc.camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera")); sc.collection.objects.link(cam)
n = len(pos) - 1; largo, alto, z = (LARGO * n, .95, 1.33) if busto else (LARGO * n, 1.98, .93)
cam.data.type, cam.data.ortho_scale, cam.location, cam.rotation_euler = "ORTHO", max(largo, alto), (0, -7, z + .6), (math.radians(85.1), 0, 0)
sc.render.engine = "BLENDER_EEVEE_NEXT"; sc.eevee.taa_render_samples = 24; sc.view_settings.view_transform = "Standard"
sc.render.resolution_x, sc.render.resolution_y, sc.render.filepath = int(largo * punto), int(alto * punto), os.path.abspath(pos[0])
bpy.ops.render.render(write_still=True)
