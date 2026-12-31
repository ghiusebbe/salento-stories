"""
Uccio che sale e scende da un'auto vera, con le clip salvate da Tools/sale_scende.py agganciate allo sportello come fa Core/SaleScende.cs.

    blender -b --python Tools/anteprima_sale_scende.py -- <uscita.png | cartella> <auto> <Sale|Scende> <L|R> [istanti, separati da virgole] [davanti|dietro] [lato in pixel]

  Con un .png fa una riga di pose; con una cartella scrive i fotogrammi a 30 al secondo (0000.png...). L'auto e uccio.fbx sono in Git LFS.
  Dal lato destro (R) la scena si guarda allo specchio: si muove sempre lo sportello di sinistra.
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F

a = sys.argv[sys.argv.index("--") + 1:]
uscita, auto, mossa, lato = a[:4]
png = uscita.endswith(".png")
APRE, CHIUDE, FINE = (0.30, 1.42, 1.9) if mossa == "Sale" else (0.10, 1.26, 1.75)
tempi = [float(x) for x in a[4].split(",")] if len(a) > 4 and a[4] else list(np.linspace(0, FINE, 8 if png else round(FINE * 30) + 1))
vista = a[5] if len(a) > 5 else "dietro" if mossa == "Sale" else "davanti"
L = int(a[6]) if len(a) > 6 else 300

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.fbx(filepath=os.path.join(F.PERSONAGGI, "..", "Veicoli", auto + ".fbx"))
bpy.context.view_layer.update()
pezzi = list(sc.objects)
porta = next(o for o in pezzi if o.name == "Porta0")
su = any(o.name.startswith("Verso_Su0") for o in pezzi)
riposo, perno = porta.matrix_world.copy(), porta.matrix_world.translation.copy()
b = [riposo @ Vector(c) for c in porta.bound_box]
bordo, cima = -max(v.y for v in b), max(v.z for v in b)
largo = max(abs((o.matrix_world @ Vector(c)).x) for o in pezzi if o.name == "Scocca" for c in o.bound_box)

f = os.path.join(F.PERSONAGGI, "uccio.fbx")
corpo, prima = F.Corpo(f), set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=f, use_anim=False)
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
me = bpy.data.meshes.new("piano")
me.from_pydata([(-6, -6, 0), (6, -6, 0), (6, 6, 0), (-6, 6, 0)], [], [(0, 1, 2, 3)])
m = bpy.data.materials.new("piano")
m.diffuse_color = (0.42, 0.4, 0.36, 1)
me.materials.append(m)
sc.collection.objects.link(bpy.data.objects.new("piano", me))
sc.world = bpy.data.worlds.new("cielo")
sc.world.color = (0.45, 0.55, 0.68)
sc.render.engine = "BLENDER_WORKBENCH"
s = sc.display.shading
s.light, s.color_type, s.show_shadows, s.shadow_intensity, s.show_specular_highlight = "STUDIO", "TEXTURE", True, 0.3, False
sc.view_settings.view_transform, sc.view_settings.exposure, sc.display.render_aa = "Standard", 0.9, "FXAA"
cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
sc.collection.objects.link(cam)
sc.camera = cam
g, alza = math.radians(-50 if vista == "davanti" else 35), math.radians(15)
d = Vector((math.cos(g) * math.cos(alza), math.sin(g) * math.cos(alza), math.sin(alza)))
cam.location = Vector((0.9, 0.1, 0.85)) + d * 6
cam.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
cam.data.angle = 2 * math.atan(2.7 / 2 / 6)
sc.render.resolution_x = sc.render.resolution_y = L
sc.render.image_settings.file_format = "PNG"

morbido = lambda da, a, t: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, (t - da) / (a - da))))
segno = -1 if lato == "L" else 1
clip = F.Clip(("Entra" if mossa == "Sale" else "Esci") + "_Auto" + ("" if lato == "L" else "_Destra"))
# le stesse misure di SaleScende.Locale
posto = np.array([segno * (abs(perno.x) + 0.55), 0, bordo - 0.13])
scarto = np.array([segno * (max(0.25, 0.4 * largo) - (abs(perno.x) - 0.4)), min(0.7, max(-0.2, cima - 1.33)), min(0.1, max(-0.4, -perno.y - 0.78 - (bordo + 0.49)))])
foglio = np.zeros((L, L * len(tempi), 4), np.float32)
if not png:
    os.makedirs(uscita, exist_ok=True)
for k, t in enumerate(tempi):
    v = corpo.posa(*clip.a(t)) + posto + scarto * ([morbido(0.80, 1.28, t)] * 2 + [morbido(0.35, 0.62, t)] if mossa == "Sale" else [1 - morbido(0.35, 0.90, t)] * 2 + [1 - morbido(1.02, 1.30, t)])
    if lato == "R":
        v = v * [-1, 1, 1]
    lui.data.vertices.foreach_set("co", np.stack([-v[:, 0], -v[:, 2], v[:, 1]], 1).astype(np.float32).ravel())
    lui.data.update()
    gradi = min(max(0, min(64, (t - APRE) * 240)), max(0, 64 - max(0, t - CHIUDE) * 300))
    asse = Vector((1, 0.176, 0)).normalized() if su else Vector((0, 0, -1))      # in fuori: da Unity a Blender il giro si inverte
    porta.matrix_world = Matrix.Translation(perno) @ Matrix.Rotation(math.radians(gradi), 4, asse) @ Matrix.Translation(-perno) @ riposo
    sc.render.filepath = uscita + ".tmp.png" if png else os.path.join(uscita, "%04d.png" % k)
    bpy.ops.render.render(write_still=True)
    if png:
        im = bpy.data.images.load(sc.render.filepath)
        foglio[:, k * L:(k + 1) * L] = np.array(im.pixels[:], np.float32).reshape(L, L, 4)
        bpy.data.images.remove(im)
        os.remove(sc.render.filepath)
if png:
    im = bpy.data.images.new("foglio", foglio.shape[1], L)
    im.pixels.foreach_set(foglio.ravel())
    im.filepath_raw, im.file_format = uscita, "PNG"
    im.save()
print("FATTO", uscita)
