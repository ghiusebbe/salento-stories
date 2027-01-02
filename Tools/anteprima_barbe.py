"""
I tagli e le barbe di Modelli/barbiere addosso a Uccio, presi dai file scritti (non dalla memoria di chi li ha fatti). Con Blender:

    blender -b --python Tools/anteprima_barbe.py -- <uscita.png> <capelli+barba[:forma=peso]> [...] [--gradi 0,-50] [--punto 420] [--colonne 4] [--vestito uccio_estate] [--largo .33] [--alto 1.695]

  ciuffo+piena   ricci   +baffi (solo la barba)   prima (Uccio com'è oggi)   sfumatura+lunga:AK_25=1 (bocca aperta)
  gradi: 0 di fronte, 180 di spalle. Serve git lfs pull --include="Modelli/barbiere/*,Assets/Salento/Resources/Salento/Personaggi/uccio*".
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix

QUI = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(QUI, "..", "Modelli", "barbiere")
P = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento", "Personaggi")
a, modi, op = sys.argv[sys.argv.index("--") + 1:], [], {"gradi": "0,-50", "punto": "420", "colonne": "0", "vestito": "uccio", "largo": ".33", "alto": "1.695"}
while a:
    x = a.pop(0)
    if x[:2] == "--": op[x[2:]] = a.pop(0)
    else: modi.append(x)
uscita, modi = os.path.abspath(modi[0]), modi[1:]
gradi, punto = [float(x) for x in op["gradi"].split(",")], int(op["punto"])
colonne = (int(op["colonne"]) or len(modi)) * len(gradi)
LARGO, ALTO = float(op["largo"]), float(op["alto"])      # larghezza di un riquadro e altezza del suo centro (metri)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.fbx(filepath=os.path.join(P, op["vestito"] + ".fbx"), use_anim=False)
testa = next(o for o in bpy.data.objects if o.type == "MESH")
MW = np.array(testa.matrix_world); INV = np.linalg.inv(MW)
n = len(testa.data.vertices)
chiavi = testa.data.shape_keys.key_blocks if testa.data.shape_keys else []      # le smorfie ci sono solo in uccio.fbx


def punti(k):
    v = np.empty(n * 3, np.float32); k.data.foreach_get("co", v)
    return v.reshape(-1, 3) @ MW[:3, :3].T + MW[:3, 3]


BASE = punti(chiavi[0]) if chiavi else np.array([v.co for v in testa.data.vertices]) @ MW[:3, :3].T + MW[:3, 3]; VISO = {k.name[:5]: k for k in chiavi}
VISO.update({k.name[:8]: k for k in chiavi if k.name.startswith("AA_VI")})
dati = json.load(open(os.path.join(B, "cranio.json"), encoding="utf-8")); cranio = np.array(dati["punti"])
SCARTO = np.array(dati["vestiti"][op["vestito"]])[[0, 2, 1]] * [-1, 1, 1]      # ogni vestito tiene la testa un po' spostata
posto = cranio[:, [0, 2, 1]] * [-1, 1, 1] + SCARTO; RASATA = BASE.copy(); trovati = 0
for q, d in zip(posto, cranio[:, [3, 5, 4]] * [-1, 1, 1]):      # il punto si riconosce da dove sta a riposo
    i = np.where(np.abs(BASE - q).max(1) < 2e-4)[0]; RASATA[i] += d; trovati += len(i) > 0
print("CRANIO: %d punti su %d" % (trovati, len(cranio)))


def leggi(f):
    im = bpy.data.images.load(f); x = np.empty(im.size[0] * im.size[1] * 4, np.float32); im.pixels.foreach_get(x)
    return x.reshape(im.size[1], im.size[0], 4)


def disegno(nome, px):
    im = bpy.data.images.new(nome, px.shape[1], px.shape[0]); im.pixels.foreach_set(np.ascontiguousarray(px, np.float32).ravel()); im.pack()
    return im


def opaco(m, ruvido=.6, luce=.3):
    b = m.node_tree.nodes["Principled BSDF"]
    for q in b.inputs:
        if q.name != "Base Color":
            for l in list(q.links): m.node_tree.links.remove(l)
    b.inputs["Roughness"].default_value = ruvido; b.inputs["Specular IOR Level"].default_value = luce
    b.inputs["Metallic"].default_value = 0; b.inputs["Alpha"].default_value = 1
    return b


foglio = bpy.data.images.load(os.path.join(B, "ciocche.png")); foglio.alpha_mode = "CHANNEL_PACKED"
ciocche = bpy.data.materials.new("ciocche"); ciocche.use_nodes = True
b = opaco(ciocche, .8, .1); x = ciocche.node_tree.nodes.new("ShaderNodeTexImage"); x.image = foglio
ciocche.node_tree.links.new(x.outputs[0], b.inputs["Base Color"]); ciocche.node_tree.links.new(x.outputs[1], b.inputs["Alpha"])
ciocche.surface_render_method = "DITHERED"
testa.parent = None
righe = math.ceil(len(modi) * len(gradi) / colonne)
for k, modo in enumerate(modi):
    chi, *forma = modo.split(":"); capelli, barba = (chi.split("+") + [""])[:2]; prima = chi == "prima"
    px = leggi(os.path.join(P, op["vestito"] + "_tex", "m027_head_color.png") if prima else os.path.join(B, "viso_rasato.png")).copy(); pezzi = []
    for f in [] if prima else ["capelli_" + capelli] * bool(capelli) + ["barba_" + barba] * bool(barba):
        v = leggi(os.path.join(B, f + ".png")); px[..., :3] = px[..., :3] * (1 - v[..., 3:]) + v[..., :3] * v[..., 3:]
        f = os.path.join(B, f + ".fbx")
        if os.path.exists(f):
            gia = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f, use_anim=False)
            o = next(o for o in bpy.data.objects if o not in gia and o.type == "MESH"); o.data.materials.clear(); o.data.materials.append(ciocche); pezzi.append(o)
    im = disegno(modo, px); v = (BASE if prima else RASATA).copy()
    for f in forma:
        nome, peso = f.split("="); v += (punti(VISO[nome]) - BASE) * float(peso)
        for o in pezzi:
            for q in o.data.shape_keys.key_blocks if o.data.shape_keys else []:
                if q.name.startswith(nome): q.value = float(peso)
    t = testa.copy(); t.data = testa.data.copy(); sc.collection.objects.link(t); t.modifiers.clear(); t.data.shape_keys and t.shape_key_clear()
    t.data.vertices.foreach_set("co", v.astype(np.float32).ravel()); t.data.normals_split_custom_set([(0, 0, 0)] * len(t.data.loops)); t.data.update()
    t.matrix_world = Matrix.Identity(4)
    for j, m in enumerate(t.data.materials):
        m = m.copy(); t.data.materials[j] = m; opaco(m)
        for q in m.node_tree.nodes:
            if q.type == "TEX_IMAGE" and q.image and "head_color" in q.image.filepath: q.image = im
    for g, angolo in enumerate(gradi):
        riga, col = divmod(k * len(gradi) + g, colonne)
        sposta = Matrix.Translation((((colonne - 1) / 2 - col) * LARGO, -riga * 3, ((righe - 1) / 2 - riga) * LARGO)) @ Matrix.Rotation(math.radians(angolo), 4, "Z")
        for o in [t] + pezzi:
            c = o.copy(); sc.collection.objects.link(c); c.matrix_world = sposta @ (Matrix.Identity(4) if o is t else Matrix.Translation(SCARTO) @ o.matrix_world)
    for o in [t] + pezzi: o.hide_render = True
testa.hide_render = True
# ogni riga sta davanti alla successiva: il busto di sopra non deve coprire la testa di sotto, quindi si scatta una riga per volta
sc.render.engine = "BLENDER_EEVEE_NEXT"; sc.eevee.taa_render_samples = 16; sc.view_settings.view_transform = "Standard"
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.62, .68, .75, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .6
l = bpy.data.lights.new("sole", "SUN"); l.energy = 2.6; l.angle = .05; l = bpy.data.objects.new("sole", l); sc.collection.objects.link(l); l.rotation_euler = (math.radians(50), 0, math.radians(145))
c = bpy.data.cameras.new("c"); c.type = "ORTHO"; c.ortho_scale = LARGO * max(colonne, 1); c.clip_start = .01; c.clip_end = 1.6
cam = bpy.data.objects.new("c", c); sc.collection.objects.link(cam); sc.camera = cam; cam.rotation_euler = (math.radians(90), 0, math.pi)
sc.render.resolution_x, sc.render.resolution_y = punto * colonne, punto
tutto = np.zeros((punto * righe, punto * colonne, 4), np.float32)
for r in range(righe):
    cam.location = (0, -r * 3 + .8, ALTO + ((righe - 1) / 2 - r) * LARGO)
    f = "%s.%d.png" % (uscita, r); sc.render.filepath = f; bpy.ops.render.render(write_still=True)
    im = bpy.data.images.load(f); tutto[(righe - 1 - r) * punto:(righe - r) * punto] = leggi(f); os.remove(f)
im = disegno("tutto", tutto); im.filepath_raw = uscita; im.file_format = "PNG"; im.save()
print("SCRITTO", uscita)
