"""
Il passamontagna delle rapine (Missions/Passamontagna.cs), cucito addosso a chi lo porta: "passamontagna_uccio" e "passamontagna_gino"
(oggetti leggeri in Resources/Salento/Props). Si misura la testa vera del personaggio, capelli compresi e con la bocca in tutte le
posizioni in cui parla e con ogni vestito, e la lana le sta qualche millimetro sopra: niente spunta fuori. Un'apertura sola, per gli occhi.

L'origine è l'osso DEF-head (y in alto, z davanti, come gli occhiali di CharacterRandomizer): nel gioco si attacca lì e basta.
I .fbx devono esserci davvero:  git lfs pull --include="Assets/Salento/Resources/Salento/Personaggi/uccio*.fbx,Assets/Salento/Resources/Salento/Personaggi/gino.fbx"

    blender -b -t 4 --python Tools/modelli/passamontagna.py                       # esporta
    blender -b -t 4 --python Tools/modelli/passamontagna.py -- /percorso/foto     # e fotografa chi lo indossa (poi, volendo, solo uccio o solo gino)
"""
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune
from _comune import RADICE, esporta_prop, materiale  # noqa: E402

PERSONAGGI = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Personaggi")
TEXTURE = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Textures", "props")
GIRI, FILE = 48, 40                     # spicchi attorno alla testa e file dal collo alla cima
LANA = 0.006                            # metri fra la testa e la lana
OCCHI_Z, OCCHI_ALTI, OCCHI_LARGHI = 0.0, 0.027, 0.95       # apertura: centro rispetto agli occhi, mezza altezza (m), mezza larghezza (rad)


def tex_lana():
    """Maglia a coste nera, 64 px, ripetibile."""
    n = 64
    rng = np.random.default_rng(5)
    yy, xx = np.mgrid[0:n, 0:n] / n
    coste = 0.5 + 0.5 * np.cos(xx * 2 * math.pi * 8)
    punti = 0.5 + 0.5 * np.cos(yy * 2 * math.pi * 16 + np.abs(((xx * 8) % 1) - 0.5) * 6)
    g = 12 + 15 * coste + 6 * punti * coste + rng.normal(0, 1.5, (n, n))
    rgb = np.stack([g, g * 1.0, g * 1.06, np.full((n, n), 255.0)], -1).clip(0, 255) / 255
    img = bpy.data.images.new("passa_lana", n, n)
    img.pixels = rgb.ravel()
    img.filepath_raw = os.path.join(TEXTURE, "passa_lana.png")
    img.file_format = "PNG"
    img.save()
    return img


def apri(chi):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=os.path.join(PERSONAGGI, chi + ".fbx"), use_anim=False)
    sc = bpy.context.scene
    arm = next(o for o in sc.objects if o.type == "ARMATURE")
    return arm, [o for o in sc.objects if o.type == "MESH"]


def testa(ob):
    """Le superfici della testa, del collo e dei capelli: una per ogni posa della bocca."""
    nomi = {g.index: g.name for g in ob.vertex_groups}
    sua = {v.index for v in ob.data.vertices if sum(g.weight for g in v.groups if nomi[g.group] in ("DEF-head", "DEF-neck")) > 0.5}
    facce = [tuple(p.vertices) for p in ob.data.polygons if all(i in sua for i in p.vertices)]
    chiavi = ob.data.shape_keys.key_blocks if ob.data.shape_keys else [None]
    for k in chiavi:
        if k is not None and k.name.startswith("Corpo_"):
            continue
        punti = [ob.matrix_world @ (k.data[i].co if k is not None else ob.data.vertices[i].co) for i in range(len(ob.data.vertices))]
        yield BVHTree.FromPolygons(punti, facce), max(punti[i].z for i in sua)


def tutte_le_teste(chi):
    """La testa di chi lo porta in ogni vestito che ha: (superfici, punto più alto)."""
    alberi, cima = [], 0.0
    for f in sorted(os.listdir(PERSONAGGI)):
        if f.endswith(".fbx") and (f == chi + ".fbx" or f.startswith(chi + "_")):
            _, mesh = apri(f[:-4])
            for ob in mesh:
                for a, z in testa(ob):
                    alberi.append(a)
                    cima = max(cima, z)
    return alberi, cima


def raggio(alberi, asse, z, ang):
    """Quanto è lontana dall'asse la cosa più esterna in quella direzione (guardando da fuori)."""
    d = Vector((math.sin(ang), math.cos(ang), 0))
    da = Vector((asse[0], asse[1], z)) + d * 0.4
    r = 0.0
    for a in alberi:
        _, _, _, quanto = a.ray_cast(da, -d, 0.4)
        if quanto is not None:
            r = max(r, 0.4 - quanto)
    return r


def liscia(r):
    """Il massimo fra vicini e poi una media: la lana passa sopra a naso, orecchie e ciuffi senza entrarci."""
    def vicini(m, f):
        su = np.vstack([m[:1], m[:-1]])
        giu = np.vstack([m[1:], m[-1:]])
        return f([m, np.roll(m, 1, 1), np.roll(m, -1, 1), su, giu])
    vero = r.copy()
    r = vicini(r, lambda x: np.max(x, 0))
    for _ in range(3):
        r = np.maximum(vicini(r, lambda x: np.mean(x, 0)), vero)
    return vicini(r, lambda x: np.mean(x, 0))


def cuci(arm, alberi, cima):
    testa0 = arm.matrix_world @ arm.data.bones["DEF-head"].head_local
    asse = (testa0.x, testa0.y + 0.012)
    occhi = testa0.z + 0.108
    z0, z1 = testa0.z - 0.078, cima + LANA
    # file più fitte verso la cima, dove la testa si chiude in fretta
    t = np.linspace(0, 1, FILE)
    zz = z0 + (z1 - z0) * np.sin(t * math.pi / 2) ** 0.92
    passo = np.gradient(zz)
    giro = 2 * math.pi / GIRI
    # ogni nodo guarda anche a metà strada dai vicini: la punta del naso è più stretta di uno spicchio
    r = np.array([[max(raggio(alberi, asse, min(z + dz * h, cima - 0.0015), giro * (g + dg)) for dg in (-0.4, 0, 0.4) for dz in (-0.3, 0.3))
                   for g in range(GIRI)] for z, h in zip(zz, passo)])
    r = np.maximum(r, np.roll(r[:, ::-1], 1, 1))                # uguale a destra e a sinistra: i capelli hanno la riga da una parte
    vero = r + LANA * 0.8
    r = liscia(r) + LANA
    for f in range(FILE - 2, -1, -1):                           # sotto il mento si stringe sul collo, dove la pelle finisce e comincia il vestito
        if zz[f] < testa0.z - 0.012:
            r[f] = np.maximum(r[f], np.maximum(r[f + 1] * 0.9, 0.07))
    ferma = int(np.searchsorted(zz, z1 - 0.03))                 # e in cima si chiude tonda
    for f in range(ferma, FILE):
        h = (zz[f] - zz[ferma]) / (z1 - zz[ferma])
        r[f] = np.maximum(r[ferma] * math.sqrt(max(0.0, 1 - h ** 2)), 0.004)
    for _ in range(5):
        su, giu = np.vstack([r[:1], r[:-1]]), np.vstack([r[1:], r[-1:]])
        r[:-1] = np.maximum((su + giu + 2 * r) / 4, vero)[:-1]

    def dentro(ang, z):
        a = (ang + math.pi) % (2 * math.pi) - math.pi
        return (abs(a) / OCCHI_LARGHI) ** 2.6 + (abs(z - occhi - OCCHI_Z) / OCCHI_ALTI) ** 2.6

    def punto(ang, z, fuori=0.0):
        """Sulla lana, fra un filo e l'altro."""
        g = (ang / (2 * math.pi)) % 1 * GIRI
        f = float(np.interp(z, zz, np.arange(FILE)))
        g0, f0 = int(g) % GIRI, min(int(f), FILE - 2)
        a, b = g - int(g), f - f0
        q = (r[f0, g0] * (1 - a) + r[f0, (g0 + 1) % GIRI] * a) * (1 - b) + (r[f0 + 1, g0] * (1 - a) + r[f0 + 1, (g0 + 1) % GIRI] * a) * b + fuori
        return (asse[0] + math.sin(ang) * q, asse[1] + math.cos(ang) * q, z)

    # i nodi accanto al bordo dell'apertura ci si appoggiano sopra, così il taglio è pulito
    par = [[2 * math.pi * g / GIRI, float(z)] for z in zz for g in range(GIRI)]
    orlo = set()
    for i, (a, z) in enumerate(par):
        v = dentro(a, z)
        if v <= 0.001:
            continue
        s = v ** (-1 / 2.6)                                     # di quanto va avvicinato al centro per stare sul bordo
        c = (a + math.pi) % (2 * math.pi) - math.pi
        na, nz = c * s, occhi + OCCHI_Z + (z - occhi - OCCHI_Z) * s
        if math.hypot((na - c) / giro, (nz - z) / passo[i // GIRI]) < 0.72:
            par[i] = [na, nz]
            orlo.add(i)
    facce = []
    for f in range(FILE - 1):
        for g in range(GIRI):
            q = (f * GIRI + g, f * GIRI + (g + 1) % GIRI, (f + 1) * GIRI + (g + 1) % GIRI, (f + 1) * GIRI + g)
            for tri in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                resto = [dentro(*par[i]) for i in tri if i not in orlo]
                if min(resto) > 1 if resto else dentro(sum(par[i][0] for i in tri) / 3, sum(par[i][1] for i in tri) / 3) > 1:
                    facce.append(tri)
    v = [punto(a, z) for a, z in par]
    v.append((asse[0], asse[1], z1 + 0.001))
    ultimo = (FILE - 1) * GIRI
    facce += [(ultimo + g, ultimo + (g + 1) % GIRI, len(v) - 1) for g in range(GIRI)]
    uv = [(a / (2 * math.pi) * 6, (z - z0) / 0.10) for a, z in par] + [(0, (z1 - z0) / 0.10)]

    # l'orlo degli occhi e quello del collo: un cordoncino di lana, che dà lo spessore
    def cordone(filo, grosso, lati=6):
        n, base = len(filo), len(v)
        for i, p in enumerate(filo):
            p, prima, dopo = Vector(p), Vector(filo[i - 1]), Vector(filo[(i + 1) % n])
            lungo = (dopo - prima).normalized()
            via = Vector((p.x - asse[0], p.y - asse[1], 0)).normalized()
            lato = lungo.cross(via).normalized()
            via = lato.cross(lungo)
            for k in range(lati):
                a = 2 * math.pi * k / lati
                v.append(tuple(p + (via * math.cos(a) + lato * math.sin(a)) * grosso))
                uv.append((i * 0.12, k / lati * 0.1))
        for i in range(n):
            for k in range(lati):
                a, b = base + i * lati + k, base + i * lati + (k + 1) % lati
                c, d = base + (i + 1) % n * lati + (k + 1) % lati, base + (i + 1) % n * lati + k
                facce.extend([(a, c, b), (a, d, c)])

    def potenza(x):
        return math.copysign(abs(x) ** (2 / 2.6), x)
    cordone([punto(OCCHI_LARGHI * potenza(math.cos(a)), occhi + OCCHI_Z + OCCHI_ALTI * potenza(math.sin(a)))
             for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], 0.0046)
    cordone([punto(giro * g, z0) for g in range(0, GIRI, 2)], 0.0042)

    me = bpy.data.meshes.new("passamontagna")
    me.from_pydata(v, [], facce)
    strato = me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth = True
        us = [uv[me.loops[i].vertex_index] for i in p.loop_indices]
        salta = max(u[0] for u in us) - min(u[0] for u in us) > 3
        for i, u in zip(p.loop_indices, us):
            strato.data[i].uv = (u[0] + 6 if salta and u[0] < 3 else u[0], u[1])
    me.validate()
    bpy.ops.object.select_all(action="DESELECT")
    ob = bpy.data.objects.new("passamontagna", me)
    bpy.context.scene.collection.objects.link(ob)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.normals_make_consistent(inside=False)
    bpy.ops.mesh.delete_loose()
    bpy.ops.object.mode_set(mode="OBJECT")
    return ob, testa0


def veste(ob, img):
    m = materiale("passamontagna_lana", (0.03, 0.03, 0.034), ruvidezza=0.95)
    m["tex"] = "props/passa_lana"
    nodi = m.node_tree
    t = nodi.nodes.new("ShaderNodeTexImage")
    t.image = img
    nodi.links.new(t.outputs["Color"], next(n for n in nodi.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"])
    ob.data.materials.append(m)


def fotografa(centro, file):
    sc = bpy.context.scene

    def luce(pos, e, g):
        luc = bpy.data.lights.new("l", "AREA")
        luc.energy, luc.size = e, g
        o = bpy.data.objects.new("l", luc)
        sc.collection.objects.link(o)
        o.location = centro + Vector(pos)
        o.rotation_euler = (-Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    luce((.9, 1.6, .7), 42, 1)
    luce((-1.3, 1.2, .1), 22, 1.5)
    luce((-.8, -1.2, .9), 40, .6)
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.55, .58, .62, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .6
    sc.render.engine, sc.cycles.samples, sc.cycles.device = "CYCLES", 24, "CPU"
    sc.cycles.use_denoising = True
    sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x = sc.render.resolution_y = 560
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.angle = 0.27
    for i, g in enumerate((0, 50, 140)):
        a = math.radians(g)
        cam.location = centro + Vector((math.sin(a) * 1.6, math.cos(a) * 1.6, .03))
        cam.rotation_euler = (centro - cam.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{file}_{i}.png"
        bpy.ops.render.render(write_still=True)


arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
foto = arg[0] if arg else None
for chi in arg[1:] or ("uccio", "gino"):
    _comune._materiali.clear()
    alberi, cima = tutte_le_teste(chi)
    arm, _ = apri(chi)
    ob, t0 = cuci(arm, alberi, cima)
    veste(ob, tex_lana())
    if foto:
        fotografa(t0 + Vector((0, .03, .08)), os.path.join(foto, chi))
    # le misure dell'osso: origine alla sua base, dritto
    osso = (arm.matrix_world @ arm.data.bones["DEF-head"].matrix_local).to_3x3()
    alto = osso.col[1].normalized()
    ob.data.transform(Matrix.Rotation(math.atan2(alto.y, alto.z), 4, "X") @ Matrix.Translation(-t0))
    for o in [o for o in bpy.context.scene.objects if o != ob]:
        bpy.data.objects.remove(o, do_unlink=True)
    esporta_prop("passamontagna_" + chi)
