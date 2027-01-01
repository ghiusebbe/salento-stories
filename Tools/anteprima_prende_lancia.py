"""
Uccio che prende la lancia dall'autopompa (o la ripone): i fotogrammi salvati da "Tools/prende_lancia.py --prova <cartella>", accanto al mezzo vero.

    blender -b --python Tools/anteprima_prende_lancia.py -- <cartella> <Prende_Lancia|Ripone_Lancia> <uscita.png | cartella> [istanti, separati da virgole]
                                                            [fianco|spalle|vicino] [lato in pixel] [da,a,passo: quali fotogrammi]

  Con un .png fa un foglio di pose; con una cartella scrive i fotogrammi a 30 al secondo. 573.fbx e uccio.fbx sono in Git LFS.
"""
import math
import os
import re
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F

a = sys.argv[sys.argv.index("--") + 1:]
cartella, mossa, uscita = a[:3]
D = np.load(os.path.join(cartella, mossa + ".npz"))
png = uscita.endswith(".png")
T = D["t"]
quali = [int(round(float(x) * 30)) for x in a[3].split(",")] if len(a) > 3 and a[3] else list(range(len(T)))
vista = a[4] if len(a) > 4 else "fianco"
L = int(a[5]) if len(a) > 5 else 480
if len(a) > 6:
    da, al, passo = (int(x) for x in a[6].split(","))
    quali = quali[da:al:passo]

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.fbx(filepath=os.path.join(F.PERSONAGGI, "..", "Veicoli", "573.fbx"))
telo, fondo, rullo = (bpy.data.objects[n] for n in ("SerrandaTelo", "SerrandaFondo", "Naspo"))
bpy.context.view_layer.update()
telo0 = [telo.matrix_world @ v.co for v in telo.data.vertices]
telo_uv = [tuple(x.uv) for x in telo.data.uv_layers[0].data]
fondo0, rullo0 = fondo.location.copy(), rullo.matrix_world.copy()

prima = set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=os.path.join(F.PERSONAGGI, "uccio.fbx"), use_anim=False)
nuovi = [o for o in bpy.data.objects if o not in prima]
lui = next(o for o in nuovi if o.type == "MESH")
lui.modifiers.clear()
if lui.data.shape_keys:
    lui.shape_key_clear()
lui.parent = None
lui.matrix_world.identity()
for o in nuovi:
    if o is not lui:
        bpy.data.objects.remove(o)
for p in lui.data.polygons:
    p.use_smooth = True
if lui.data.has_custom_normals:
    lui.data.free_normals_split() if hasattr(lui.data, "free_normals_split") else lui.data.attributes.remove(lui.data.attributes["custom_normal"])


def tinta(nome, c):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*(x ** 2.2 for x in c), 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.8
    return m


for m in bpy.data.materials:                                       # i colori piatti nell'FBX sono in sRGB
    for n in m.node_tree.nodes if m.use_nodes else []:
        if n.type == "BSDF_PRINCIPLED" and not n.inputs["Base Color"].is_linked:
            c = n.inputs["Base Color"].default_value
            n.inputs["Base Color"].default_value = (*(x ** 2.2 for x in c[:3]), 1)
        if n.type == "BSDF_PRINCIPLED":
            n.inputs["Roughness"].default_value = 0.8
            n.inputs["Metallic"].default_value = 0

lancia = bpy.data.objects.new("lancia", None)
sc.collection.objects.link(lancia)
CS = open(os.path.join(F.PERSONAGGI, "..", "..", "..", "Scripts", "Core", "Lancia.Forma.cs"), encoding="utf-8").read()
righe = re.sub(r"//.*", "", re.search(r"s_pezzi\s*=\s*\{(.*?)\};", CS, re.S).group(1))
righe = np.array([float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", righe)]).reshape(-1, 7)
colori = lambda t: [tuple(float(x) for x in c) for c in re.findall(r"new Color\(([\d.]+)f, ([\d.]+)f, ([\d.]+)f\)", t)]
TINTE = [tinta("l_%d" % i, c) for i, c in enumerate(colori(re.search(r"s_tinte = .*", CS).group(0)))]
NERO = TINTE[0]
for q in righe:                                                    # qui la lancia ha la punta verso +Z e il su verso +Y
    p0, p1 = Vector((0, q[1], q[2])), Vector((0, q[4], q[5]))
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=q[3], radius2=q[6], depth=(p1 - p0).length, location=(p0 + p1) / 2, rotation=(p1 - p0).to_track_quat("Z", "Y").to_euler())
    o = bpy.context.object
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
    o.data.materials.append(TINTE[int(q[0])])
    o.parent = lancia
cu = bpy.data.curves.new("tubo", "CURVE")
cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", 0.017, 3
tubo = bpy.data.objects.new("tubo", cu)
cu.materials.append(tinta("l_gomma", colori(re.search(r"Gomma = .*", CS).group(0))[0]))
sc.collection.objects.link(tubo)
bpy.ops.mesh.primitive_cube_add(size=1)
cinghia = bpy.context.object
cinghia.data.materials.append(NERO)
bpy.ops.mesh.primitive_plane_add(size=80)
bpy.context.object.data.materials.append(tinta("terra", (0.52, 0.50, 0.47)))

sole = bpy.data.objects.new("sole", bpy.data.lights.new("sole", "SUN"))
sole.data.energy, sole.rotation_euler = 3.0, (math.radians(48), 0, math.radians(75))
sc.collection.objects.link(sole)
w = bpy.data.worlds.new("cielo")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.50, 0.60, 0.74, 1)
sc.world = w
cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
sc.collection.objects.link(cam)
sc.camera = cam
da, verso, gradi = {"fianco": ((3.9, 6.6, 1.75), (1.75, 2.95, 1.12), 38), "spalle": ((5.6, 4.1, 2.1), (1.6, 2.9, 1.2), 40), "vicino": ((2.75, 4.55, 1.75), (1.55, 2.95, 1.25), 46),
                    "davanti": ((3.0, 1.3, 1.75), (1.6, 2.95, 1.25), 44),
                    "mani": ((2.6, 2.1, 1.75), (1.45, 2.95, 1.15), 32), "mani2": ((2.3, 4.2, 1.6), (1.5, 2.95, 1.15), 32), "lancia": ((1.75, 4.2, 1.62), (1.15, 3.06, 1.28), 34)}[vista]
cam.location = da
cam.rotation_euler = (Vector(da) - Vector(verso)).to_track_quat("Z", "Y").to_euler()
cam.data.angle = math.radians(gradi)
sc.render.engine = "BLENDER_WORKBENCH"                             # senza scheda grafica EEVEE ci mette un minuto a fotogramma
sh = sc.display.shading
sh.light, sh.color_type, sh.show_shadows, sh.shadow_intensity, sh.show_specular_highlight, sh.show_cavity = "STUDIO", "TEXTURE", True, 0.35, False, True
sc.display.light_direction = (-0.35, 0.45, 0.82)
sc.display.render_aa = "8"
sc.world.color = (0.50, 0.60, 0.74)
for m in bpy.data.materials:                                       # Workbench guarda il colore del materiale, non i nodi
    for n in m.node_tree.nodes if m.use_nodes else []:
        if n.type == "BSDF_PRINCIPLED" and not n.inputs["Base Color"].is_linked:
            m.diffuse_color = n.inputs["Base Color"].default_value
sc.view_settings.view_transform, sc.view_settings.exposure = "Standard", 1.5
sc.render.resolution_x = sc.render.resolution_y = L

qui = lambda p: Vector((1.70 - float(p[2]), 2.95 + float(p[0]), float(p[1])))          # dal posto allo spazio del modello


RULLO, AVVOLTO = (0.900, 2.83, 1.095), 0.175                        # come in Core/Tubo.cs


def linea(i):
    """Il tubo, nello spazio del modello: dal giro attorno al rullo alla coda della lancia, curvo come lo disegna Lancia.Disegna."""
    P = D["tubo"][i, :D["quanti"][i]]
    P = np.c_[-P[:, 0], -P[:, 2], P[:, 1]]
    g = math.atan2(P[0][2] - RULLO[2], P[0][0] - RULLO[0])
    testa = [np.array([RULLO[0] + math.cos(g + k * 0.28) * (AVVOLTO - 0.007 * k), P[0][1], RULLO[2] + math.sin(g + k * 0.28) * (AVVOLTO - 0.007 * k)]) for k in (3, 2, 1)]
    P = testa + list(P)
    out = []
    for j in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(j - 1, 0)], P[j], P[j + 1], P[min(j + 2, len(P) - 1)]
        for k in range(3):
            u = k / 3
            out.append(0.5 * (2 * p1 + (p2 - p0) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (3 * p1 - p0 - 3 * p2 + p3) * u ** 3))
    return out + [P[-1]]


colonne = min(len(quali), 6)
righe = -(-len(quali) // colonne)
foglio = np.zeros((L * righe, L * colonne, 4), np.float32)
if not png:
    os.makedirs(uscita, exist_ok=True)
for k, i in enumerate(quali):
    dietro = np.array([0, 0, -D["dietro"][i]])
    v = D["v"][i] + dietro
    lui.data.vertices.foreach_set("co", np.stack([1.70 - v[:, 2], 2.95 + v[:, 0], v[:, 1]], 1).astype(np.float32).ravel())
    lui.data.update()
    su = float(D["alta"][i]) - 0.875
    for vv, p in zip(telo.data.vertices, telo0):
        vv.co = telo.matrix_world.inverted() @ (p + Vector((0, 0, min(su, 1.62))) if p.z < 1.5 else p)
    for lp, u in zip(telo.data.loops, telo_uv):
        telo.data.uv_layers[0].data[lp.index].uv = (u[0], u[1] if telo0[lp.vertex_index].z < 1.5 else u[1] - su * 5)
    fondo.location = fondo0 + Vector((0, 0, su))
    lunga = min(0.51, su - 0.04)
    cinghia.hide_render = lunga < 0.05
    cinghia.location, cinghia.scale = (1.260, 3.073, 0.875 + su - lunga / 2), (0.005, 0.036, max(lunga, 0.01))
    rullo.matrix_world = Matrix.Translation(rullo0.translation) @ Matrix.Rotation(float(D["metri"][i]) / AVVOLTO, 4, "Y") @ Matrix.Translation(-rullo0.translation) @ rullo0
    p, d = qui(D["lancia"][i] + dietro), D["verso"][i]
    z = Vector((-d[2], d[0], d[1])).normalized()
    x = Vector((0, 0, 1)).cross(z).normalized()
    lancia.matrix_world = Matrix.Translation(p) @ Matrix((x, z.cross(x), z)).transposed().to_4x4()
    cu.splines.clear()
    punti = linea(i)
    s = cu.splines.new("POLY")
    s.points.add(len(punti) - 1)
    for q, r in zip(s.points, punti):
        q.co = (*r, 1)
    sc.render.filepath = uscita + ".tmp.png" if png else os.path.join(uscita, "%04d.png" % i)
    bpy.ops.render.render(write_still=True)
    if png:
        im = bpy.data.images.load(sc.render.filepath)
        r, c = righe - 1 - k // colonne, k % colonne
        foglio[r * L:(r + 1) * L, c * L:(c + 1) * L] = np.array(im.pixels[:], np.float32).reshape(L, L, 4)
        bpy.data.images.remove(im)
        os.remove(sc.render.filepath)
if png:
    im = bpy.data.images.new("foglio", foglio.shape[1], foglio.shape[0])
    im.pixels.foreach_set(foglio.ravel())
    im.filepath_raw, im.file_format = uscita, "PNG"
    im.save()
print("FATTO", uscita)
