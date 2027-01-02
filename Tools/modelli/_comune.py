"""
Funzioni comuni per i modelli dei monumenti (script per Blender 4.x).

CONVENZIONI (quelle che si aspetta il gioco):
  - 1 unità = 1 metro
  - origine al centro della BASE dell'edificio, a quota 0
  - la FACCIATA guarda verso +Y in Blender  (in Unity, dopo l'esportazione, guarda verso -Z)
  - un materiale per colore; i nomi dei materiali diventano i materiali in Unity

Uso dentro uno script di modello:
    import sys, os; sys.path.insert(0, os.path.dirname(__file__))
    from _comune import *
    nuova_scena()
    ... costruisci ...
    esporta("soleto_guglia")
"""
import math
import os

import bmesh
import bpy
from mathutils import Matrix, Vector

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.abspath(os.path.join(QUI, "..", ".."))
CARTELLA_FBX = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Landmarks")
CARTELLA_ANTEPRIME = os.path.join(RADICE, "Docs", "Salento", "modelli")

# ------------------------------------------------------------------ materiali

_materiali = {}


def materiale(nome, colore, ruvidezza=0.85, metallo=0.0, emissione=None):
    if nome in _materiali:
        return _materiali[nome]
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*colore, 1.0)
    bsdf.inputs["Roughness"].default_value = ruvidezza
    bsdf.inputs["Metallic"].default_value = metallo
    if emissione:
        bsdf.inputs["Emission Color"].default_value = (*emissione, 1.0)
        bsdf.inputs["Emission Strength"].default_value = 2.0
    m.diffuse_color = (*colore, 1.0)  # colore usato da Unity all'importazione
    _materiali[nome] = m
    return m


def srgb(r, g, b):
    """Colore da 0-255 (sRGB) a lineare."""
    def lin(c):
        c /= 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (lin(r), lin(g), lin(b))


PIETRA_LECCESE = lambda: materiale("pietra_leccese", srgb(222, 188, 130))
PIETRA_SCURA = lambda: materiale("pietra_leccese_ombra", srgb(190, 156, 104))
TUFO = lambda: materiale("tufo", srgb(205, 178, 128))
INTONACO = lambda: materiale("intonaco_bianco", srgb(242, 238, 228))
LEGNO = lambda: materiale("legno_portone", srgb(92, 62, 38))
FERRO = lambda: materiale("ferro", srgb(60, 60, 64), 0.5, 0.8)
VETRO = lambda: materiale("vetro", srgb(170, 210, 230), 0.1)
OMBRA = lambda: materiale("ombra_aperture", srgb(35, 30, 26))

# ------------------------------------------------------------------ scena


def nuova_scena():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _materiali.clear()


def _collega(obj):
    bpy.context.scene.collection.objects.link(obj)
    return obj


def _mesh_da_bmesh(nome, bm, mat):
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(nome, me)
    if mat:
        ob.data.materials.append(mat)
    return _collega(ob)


def box(nome, centro_base, dimensioni, mat, rot_z=0.0):
    """Parallelepipedo: centro della base, dimensioni (x, y, z)."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    sx, sy, sz = dimensioni
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, sz / 2), verts=bm.verts)
    if rot_z:
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot_z, 3, "Z"), verts=bm.verts)
    bmesh.ops.translate(bm, vec=centro_base, verts=bm.verts)
    return _mesh_da_bmesh(nome, bm, mat)


def cilindro(nome, centro_base, raggio, altezza, mat, lati=16, raggio_alto=None):
    """Cilindro o tronco di cono (raggio_alto=0 per un cono)."""
    bm = bmesh.new()
    r2 = raggio if raggio_alto is None else raggio_alto
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=lati, radius1=raggio, radius2=max(r2, 0.0001), depth=altezza)
    bmesh.ops.translate(bm, vec=(centro_base[0], centro_base[1], centro_base[2] + altezza / 2), verts=bm.verts)
    return _mesh_da_bmesh(nome, bm, mat)


def sfera(nome, centro, raggio, mat, anelli=8, segmenti=12, schiaccia=1.0):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segmenti, v_segments=anelli, radius=raggio)
    bmesh.ops.scale(bm, vec=(1, 1, schiaccia), verts=bm.verts)
    bmesh.ops.translate(bm, vec=centro, verts=bm.verts)
    return _mesh_da_bmesh(nome, bm, mat)


def prisma(nome, punti_xy, z0, altezza, mat):
    """Estrusione verticale di un poligono (lista di (x, y))."""
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, z0)) for x, y in punti_xy]
    faccia = bm.faces.new(vs)
    bmesh.ops.recalc_face_normals(bm, faces=[faccia])
    if faccia.normal.z > 0:
        faccia.normal_flip()
    est = bmesh.ops.extrude_face_region(bm, geom=[faccia])
    nuovi = [v for v in est["geom"] if isinstance(v, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=(0, 0, altezza), verts=nuovi)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _mesh_da_bmesh(nome, bm, mat)


def piramide(nome, centro_base, lato_o_raggio, altezza, mat, lati=4):
    return cilindro(nome, centro_base, lato_o_raggio, altezza, mat, lati=lati, raggio_alto=0)


def arco_a_tutto_sesto(nome, centro_base, larghezza, altezza_imposta, spessore, mat, lati=12):
    """Volume (pieno) di un'apertura ad arco, da usare come 'buco' scuro o come sottrazione."""
    r = larghezza / 2
    pts = [(-r, 0), (r, 0), (r, altezza_imposta)]
    for i in range(1, lati):
        a = math.pi * i / lati
        pts.append((math.cos(a) * r, altezza_imposta + math.sin(a) * r))
    pts.append((-r, altezza_imposta))
    bm = bmesh.new()
    front = [bm.verts.new((x + centro_base[0], centro_base[1] - spessore / 2, z + centro_base[2])) for x, z in pts]
    f = bm.faces.new(front)
    est = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, spessore, 0), verts=[v for v in est["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _mesh_da_bmesh(nome, bm, mat)


def arco_acuto(nome, centro_base, larghezza, altezza_imposta, spessore, mat, lati=8):
    """Apertura ad arco a sesto acuto (gotico)."""
    r = larghezza
    pts = [(-larghezza / 2, 0), (larghezza / 2, 0), (larghezza / 2, altezza_imposta)]
    # due archi con centro sugli estremi opposti
    for i in range(1, lati):
        a = math.radians(60) * i / lati
        pts.append((-larghezza / 2 + math.cos(a) * r, altezza_imposta + math.sin(a) * r))
    apice = (0, altezza_imposta + math.sqrt(r * r - (larghezza / 2) ** 2))
    pts.append(apice)
    for i in range(lati - 1, 0, -1):
        a = math.radians(60) * i / lati
        pts.append((larghezza / 2 - math.cos(a) * r, altezza_imposta + math.sin(a) * r))
    pts.append((-larghezza / 2, altezza_imposta))
    bm = bmesh.new()
    front = [bm.verts.new((x + centro_base[0], centro_base[1] - spessore / 2, z + centro_base[2])) for x, z in pts]
    f = bm.faces.new(front)
    est = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, spessore, 0), verts=[v for v in est["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _mesh_da_bmesh(nome, bm, mat)


def sottrai(obj, taglio, elimina_taglio=True):
    """Scava 'taglio' dentro 'obj' (booleana): per aperture vere, come il fornice di un arco."""
    mod = obj.modifiers.new("buco", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.object = taglio
    mod.solver = "EXACT"
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    if elimina_taglio:
        bpy.data.objects.remove(taglio, do_unlink=True)
    return obj


def ruota_z(obj, gradi, centro=(0, 0, 0)):
    """Ruota un oggetto attorno all'asse verticale passante per 'centro'."""
    m = Matrix.Translation(centro) @ Matrix.Rotation(math.radians(gradi), 4, "Z") @ Matrix.Translation(-Vector(centro))
    obj.data.transform(m)
    return obj


def su_quattro_lati(funzione):
    """Chiama funzione(angolo_gradi) per i 4 lati: 0 = facciata (+Y), 90, 180, 270."""
    return [funzione(a) for a in (0, 90, 180, 270)]


def colonna(nome, centro_base, raggio, altezza, mat, capitello=True):
    """Colonna con base, fusto e capitello (stilizzati)."""
    x, y, z = centro_base
    parti = [box(nome + "_plinto", (x, y, z), (raggio * 2.6, raggio * 2.6, raggio * 0.6), mat)]
    parti.append(cilindro(nome + "_base", (x, y, z + raggio * 0.6), raggio * 1.25, raggio * 0.4, mat, 16))
    fusto_h = altezza - raggio * (2.6 if capitello else 1.0)
    parti.append(cilindro(nome + "_fusto", (x, y, z + raggio), raggio, fusto_h, mat, 16, raggio * 0.88))
    if capitello:
        parti.append(cilindro(nome + "_echino", (x, y, z + raggio + fusto_h), raggio * 0.95, raggio * 0.9, mat, 16, raggio * 1.35))
        parti.append(box(nome + "_abaco", (x, y, z + raggio * 1.9 + fusto_h), (raggio * 3, raggio * 3, raggio * 0.7), mat))
    return parti


def cornice(nome, centro_base, larghezza, profondita, mat, altezza=0.5, sporgenza=0.35):
    """Cornicione a due fasce (sporge sui 4 lati)."""
    x, y, z = centro_base
    a = box(nome + "_a", (x, y, z), (larghezza + sporgenza, profondita + sporgenza, altezza * 0.5), mat)
    b = box(nome + "_b", (x, y, z + altezza * 0.5), (larghezza + sporgenza * 2, profondita + sporgenza * 2, altezza * 0.5), mat)
    return [a, b]


# ------------------------------------------------------------------ esportazione e anteprima


def unisci_per_materiale(nome):
    """Unisce gli oggetti con lo stesso materiale (meno draw call in gioco)."""
    per_mat = {}
    for ob in list(bpy.context.scene.objects):
        if ob.type != "MESH":
            continue
        key = ob.data.materials[0].name if ob.data.materials else "_"
        per_mat.setdefault(key, []).append(ob)
    risultato = []
    for key, obs in per_mat.items():
        bpy.ops.object.select_all(action="DESELECT")
        for ob in obs:
            ob.select_set(True)
        bpy.context.view_layer.objects.active = obs[0]
        if len(obs) > 1:
            bpy.ops.object.join()
        obs[0].name = f"{nome}_{key}"
        risultato.append(obs[0])
    # tutti figli di un unico oggetto radice
    radice = bpy.data.objects.new(nome, None)
    _collega(radice)
    for ob in risultato:
        ob.parent = radice
    return radice


CARTELLA_TEXTURE = os.path.join(QUI, "texture")


def materiale_texture(nome, file_texture, ruvidezza=0.85, emissione=0.0):
    """Materiale con un'immagine (in Tools/modelli/texture): finisce dentro l'FBX."""
    if nome in _materiali:
        return _materiali[nome]
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nodi = m.node_tree.nodes
    bsdf = nodi.get("Principled BSDF")
    img = nodi.new("ShaderNodeTexImage")
    img.image = bpy.data.images.load(os.path.join(CARTELLA_TEXTURE, file_texture))
    m.node_tree.links.new(img.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = ruvidezza
    if emissione:
        m.node_tree.links.new(img.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emissione
    _materiali[nome] = m
    return m


def uv_cubo(obj, metri_per_texture):
    """Coordinate texture "a cubo" in metri: pareti con v = altezza (gli affreschi restano in fila col pavimento)."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    uv = bm.loops.layers.uv.verify()
    k = 1.0 / metri_per_texture
    for f in bm.faces:
        n = f.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        for loop in f.loops:
            co = obj.matrix_world @ loop.vert.co
            if ax == 0:
                loop[uv].uv = (co.y * k, co.z * k)
            elif ax == 1:
                loop[uv].uv = (co.x * k, co.z * k)
            else:
                loop[uv].uv = (co.x * k, co.y * k)
    bm.to_mesh(obj.data)
    bm.free()
    return obj


def capovolgi(obj):
    """Inverte le facce: per vedere un volume "da dentro" (soffitti, volte)."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(obj.data)
    bm.free()
    return obj


def luce(nome, posizione):
    """Punto luce: nel gioco diventa una luce calda (oggetto vuoto il cui nome comincia per 'luce')."""
    e = bpy.data.objects.new("luce_" + nome, None)
    e.location = posizione
    return _collega(e)


def esporta(nome, anteprima=True, distanza=None, altezza_camera=None):
    unisci_per_materiale(nome)
    os.makedirs(CARTELLA_FBX, exist_ok=True)
    percorso = os.path.join(CARTELLA_FBX, nome + ".fbx")
    bpy.ops.export_scene.fbx(
        filepath=percorso, use_selection=False, object_types={"EMPTY", "MESH"},
        apply_scale_options="FBX_SCALE_UNITS", axis_forward="-Z", axis_up="Y",
        bake_space_transform=True, mesh_smooth_type="FACE", add_leaf_bones=False,
        path_mode="COPY", embed_textures=True)
    tris = sum(len(o.data.polygons) for o in bpy.context.scene.objects if o.type == "MESH")
    print(f"ESPORTATO {percorso} ({tris} facce)")
    if anteprima:
        render_anteprima(nome, distanza, altezza_camera)


def render_anteprima(nome, distanza=None, altezza_camera=None, larga=False):
    scena = bpy.context.scene
    # dimensioni del modello
    pts = [o.matrix_world @ Vector(c) for o in scena.objects if o.type == "MESH" for c in o.bound_box]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    centro = (mn + mx) / 2
    raggio = (mx - mn).length / 2
    d = distanza or raggio * 2.4
    # terreno
    bpy.ops.mesh.primitive_plane_add(size=raggio * 12, location=(centro.x, centro.y, 0))
    bpy.context.object.data.materials.append(materiale("terreno", srgb(170, 110, 75)))
    # camera da tre quarti, davanti alla facciata (+Y)
    cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
    _collega(cam)
    if larga:   # inquadratura frontale e panoramica (per file di oggetti)
        cam.location = (centro.x, centro.y + d, altezza_camera or (centro.z + d * 0.25))
    else:
        cam.location = (centro.x + d * 0.55, centro.y + d * 0.85, altezza_camera or (centro.z * 0.6 + d * 0.18))
    direzione = Vector((centro.x, centro.y, centro.z * 0.85)) - cam.location
    cam.rotation_euler = direzione.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = 40
    scena.camera = cam
    # sole e cielo
    sole = bpy.data.objects.new("Sole", bpy.data.lights.new("Sole", "SUN"))
    _collega(sole)
    sole.rotation_euler = (math.radians(50), 0, math.radians(35))
    sole.data.energy = 4.0
    mondo = bpy.data.worlds.new("Cielo")
    mondo.use_nodes = True
    mondo.node_tree.nodes["Background"].inputs["Color"].default_value = (0.45, 0.62, 0.85, 1)
    mondo.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.9
    scena.world = mondo
    scena.render.engine = "CYCLES"
    scena.cycles.samples = 48
    scena.cycles.use_denoising = False
    scena.cycles.device = "CPU"
    scena.render.resolution_x, scena.render.resolution_y = (1600, 600) if larga else (720, 900)
    os.makedirs(CARTELLA_ANTEPRIME, exist_ok=True)
    scena.render.filepath = os.path.join(CARTELLA_ANTEPRIME, nome + ".png")
    bpy.ops.render.render(write_still=True)
    print("ANTEPRIMA", scena.render.filepath)


# ------------------------------------------------------------------ scritte 3D

def scritta(testo, centro, altezza, mat, verso, spessore=0.02):
    """Testo 3D in piedi centrato in centro, alto circa altezza metri. verso: dove guarda ('+x', '-x', '+y', '-y')."""
    cu = bpy.data.curves.new("scritta", "FONT")
    cu.body = testo
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.size = altezza * 1.38
    cu.extrude = spessore / 2 if spessore >= 0.01 else 0.0   # le scritte piccole sono piatte: metà triangoli
    cu.resolution_u = 1
    ob = bpy.data.objects.new("scritta", cu)
    _collega(ob)
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.convert(target="MESH")
    ob = bpy.context.view_layer.objects.active
    ob.data.materials.clear()
    ob.data.materials.append(mat)
    rz = {"-y": 0.0, "+x": math.pi / 2, "+y": math.pi, "-x": -math.pi / 2}[verso]
    ob.data.transform(Matrix.Translation(centro) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(math.pi / 2, 4, "X"))
    return ob


# ------------------------------------------------------------------ oggetti ripetuti (ulivi, pajare...)

CARTELLA_PROPS = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Props")


def _parte_con_uv(bm, mi, ob=None):
    """Come in esporta_prop, ma un vertice per ogni coppia (vertice, uv): le cuciture UV restano nette.
    Chiome a carte (_alberi.chioma): normali sferiche dal centro della chioma e triangoli anche sul retro."""
    uv_layer = bm.loops.layers.uv.active
    centro = Vector(ob["centro_chioma"]) if ob is not None and "centro_chioma" in ob else None
    raggi = Vector(ob["raggi_chioma"]) if centro is not None else None
    doppia = ob is not None and ob.get("doppia")
    luce = bm.loops.layers.float_color.get("luce")                   # la luce cotta nei vertici (luce_cotta.py)
    mappa = bm.loops.layers.uv.get("luce_uv") if ob is not None and ob.get("mappa") else None      # o in un'immagine (luce_mappa.py)
    v, n, uv, t, c, uv2, indice = [], [], [], [], [], [], {}
    bm.verts.index_update()
    bm.faces.index_update()
    for f in bm.faces:
        ids = []
        for loop in f.loops:
            co, no = loop.vert.co, (loop.vert.normal if f.smooth else f.normal)
            if centro is not None:
                d = co - centro
                no = (Vector((d.x / max(raggi.x, 0.1), d.y / max(raggi.y, 0.1), d.z / max(raggi.z, 0.1))).normalized()
                      + Vector((0, 0, 0.35))).normalized()
            u = loop[uv_layer].uv if uv_layer else (0.0, 0.0)
            k = (loop.vert.index, round(u[0], 4), round(u[1], 4), "s" if f.smooth else tuple(round(q, 2) for q in no) if luce else f.index)
            if mappa:
                u2 = loop[mappa].uv
                k += (round(u2[0], 5), round(u2[1], 5))
            if k not in indice:
                if mappa:
                    uv2 += k[-2:]
                elif luce:
                    c += [min(255, round(127.5 * max(q, 0) ** (1 / 2.2))) for q in loop[luce][:3]]
                indice[k] = len(v) // 3
                v += [round(co.x, 3), round(co.z, 3), round(co.y, 3)]
                n += [round(no.x, 3), round(no.z, 3), round(no.y, 3)]
                uv += [round(u[0], 4), round(u[1], 4)]
            ids.append(indice[k])
        t += [ids[0], ids[2], ids[1]]
        if doppia:
            t += [ids[0], ids[1], ids[2]]
    return {"m": mi, "v": v, "n": n, "uv": uv, "t": t, **({"uv2": uv2} if mappa else {"c": c} if luce else {})}


def stacca_piani(di=0.003, minima=2e-4, giri=5):
    """Due pezzi con una faccia sullo stesso piano, rivolta dalla stessa parte, che si coprono: in gioco sfarfallano, nelle anteprime fanno
    macchie nere. Sposta di 3 mm in fuori quella del pezzo più piccolo. Da chiamare prima di esporta_prop; salta gli arredi importati."""
    def taglia(p, q):                                                 # il pezzo di p dentro q, tutti e due convessi e antiorari
        for (ax, ay), (bx, by) in zip(q, q[1:] + q[:1]):
            lato = [(bx - ax) * (y - ay) - (by - ay) * (x - ax) for x, y in p]
            nuovo = []
            for k in range(len(p)):
                n = (k + 1) % len(p)
                if lato[k] >= 0:
                    nuovo.append(p[k])
                if lato[k] * lato[n] < 0:
                    t = lato[k] / (lato[k] - lato[n])
                    nuovo.append((p[k][0] + (p[n][0] - p[k][0]) * t, p[k][1] + (p[n][1] - p[k][1]) * t))
            p = nuovo
            if len(p) < 3:
                return 0.0
        return area(p)

    def area(p):
        return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1])) / 2

    spostati = 0
    for _ in range(giri):
        piani = {}
        for o in bpy.context.scene.objects:
            if o.type != "MESH" or len(o.data.polygons) > 400:
                continue
            o.data.calc_loop_triangles()
            for t in o.data.loop_triangles:
                if t.area < minima:
                    continue
                p = [o.matrix_world @ o.data.vertices[i].co for i in t.vertices]
                n = (p[1] - p[0]).cross(p[2] - p[0]).normalized()
                u = n.cross(Vector((0, 0, 1)) if abs(n.z) < 0.9 else Vector((1, 0, 0))).normalized()
                w = n.cross(u)
                piani.setdefault(tuple(round(c, 2) + 0.0 for c in n), []).append((n.dot(p[0]), o, n, [(q.dot(u), q.dot(w)) for q in p]))
        mossi = set()
        for facce in piani.values():
            facce.sort(key=lambda f: f[0])
            for i, (d, o, n, p) in enumerate(facce):
                for e, o2, n2, q in facce[i + 1:]:
                    if e - d > 0.0015:
                        break
                    if o2 is o or max(a[0] for a in p) <= min(a[0] for a in q) or max(a[0] for a in q) <= min(a[0] for a in p) \
                            or max(a[1] for a in p) <= min(a[1] for a in q) or max(a[1] for a in q) <= min(a[1] for a in p):
                        continue
                    if {o.name, o2.name} & mossi or taglia(p, q) < minima:
                        continue
                    chi = min((o, o2), key=lambda x: (sum(f.area for f in x.data.polygons), x.name))
                    giu = chi.matrix_world.inverted().to_3x3() @ n
                    for v in chi.data.vertices:
                        if abs(n.dot(chi.matrix_world @ v.co) - d) < 0.002:
                            v.co += giu * di
                    chi.data.update()
                    mossi.add(chi.name)
        spostati += len(mossi)
        if not mossi:
            break
    return spostati


def esporta_prop(nome, luci=()):
    """
    Esporta la scena come "oggetto ripetuto" in JSON leggero (Resources/Salento/Props/<nome>.json):
    il gioco lo copia migliaia di volte nelle mesh della campagna, senza import FBX.
    Coordinate già convertite per Unity (y in alto), normali lisce, triangoli per materiale.
    """
    import json
    parti, materiali = [], []
    for ob in bpy.context.scene.objects:
        if ob.type != "MESH":
            continue
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bm.transform(ob.matrix_world)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        bm.normal_update()
        mat = ob.data.materials[0] if ob.data.materials else None
        nome_mat = mat.name if mat else "default"
        if nome_mat not in [m["name"] for m in materiali]:
            c = mat.diffuse_color if mat else (0.5, 0.5, 0.5, 1)
            # da lineare a sRGB (Unity riceve il colore come sRGB)
            def to_srgb(v):
                return 12.92 * v if v <= 0.0031308 else 1.055 * (v ** (1 / 2.4)) - 0.055
            materiali.append({"name": nome_mat, "color": [round(to_srgb(c[0]), 4), round(to_srgb(c[1]), 4), round(to_srgb(c[2]), 4)]})
        mi = [m["name"] for m in materiali].index(nome_mat)
        tex = mat.get("tex") if mat else None
        if tex:
            # materiale con texture: colore bianco (la texture dà il colore), o la sua "tinta" se la vuole, e coordinate UV vere
            if not mat.get("tinta"):
                materiali[mi]["color"] = [1, 1, 1]
            materiali[mi]["tex"] = tex
            if mat.get("cutout"):
                materiali[mi]["cutout"] = True
        if mat and mat.get("lucido") and "mappa" in bpy.context.scene:        # riflessi e rilievo (luce_mappa.py)
            materiali[mi]["lucido"] = [round(x, 3) for x in mat["lucido"]]
            if mat.get("rilievo"):
                materiali[mi]["rilievo"] = mat["rilievo"]
        if tex or ob.get("spigoli") or ob.get("luce"):
            # spigoli: normali per faccia (scatole del kit delle facciate), non smussate tra le facce
            parti.append(_parte_con_uv(bm, mi, ob))
            bm.free()
            continue
        v, n, t = [], [], []
        for vert in bm.verts:
            # Blender (x, y, z) -> Unity (x, z, y)
            v += [round(vert.co.x, 3), round(vert.co.z, 3), round(vert.co.y, 3)]
            n += [round(vert.normal.x, 3), round(vert.normal.z, 3), round(vert.normal.y, 3)]
        bm.verts.index_update()
        for f in bm.faces:
            a, b, c = (x.index for x in f.verts)
            t += [a, c, b]   # lo scambio di assi inverte il verso: si inverte anche il triangolo
        parti.append({"m": mi, "v": v, "n": n, "t": t})
        bm.free()
    os.makedirs(CARTELLA_PROPS, exist_ok=True)
    percorso = os.path.join(CARTELLA_PROPS, nome + ".json")
    s = bpy.context.scene
    stanza = {"mappa": s["mappa"], "riflessi": s["riflessi"], "stanza": [round(x, 3) for x in s["stanza"]]} if "mappa" in s else {}
    json.dump({"materials": materiali, "parts": parti, **({"luci": list(luci)} if luci else {}), **stanza}, open(percorso, "w"), separators=(",", ":"))
    nv = sum(len(p["v"]) // 3 for p in parti)
    print(f"PROP {percorso} ({nv} vertici)")
    return nv


# ---- alberi (tronchi a tubo e chiome a ciuffi), usati da props_campagna.py e alberi_citta.py ----
def tubo(nome, punti, raggi, mat, lati=6):
    """Tubo lungo una polilinea, con raggio variabile (tronchi e rami)."""
    bm = bmesh.new()
    anelli = []
    for i, p in enumerate(punti):
        p = Vector(p)
        d = (Vector(punti[min(i + 1, len(punti) - 1)]) - Vector(punti[max(i - 1, 0)])).normalized()
        a = d.orthogonal().normalized()
        b = d.cross(a).normalized()
        anello = []
        for k in range(lati):
            ang = 2 * math.pi * k / lati
            anello.append(bm.verts.new(p + (a * math.cos(ang) + b * math.sin(ang)) * raggi[i]))
        anelli.append(anello)
    for i in range(len(anelli) - 1):
        for k in range(lati):
            bm.faces.new([anelli[i][k], anelli[i][(k + 1) % lati], anelli[i + 1][(k + 1) % lati], anelli[i + 1][k]])
    bm.faces.new(list(reversed(anelli[0])))
    bm.faces.new(anelli[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _mesh_da_bmesh(nome, bm, mat)


def ciuffo(nome, centro, raggio, mat, rng, schiaccia=0.65, scabro=0.22):
    """Ciuffo di foglie: icosfera deformata."""
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=raggio)
    for v in bm.verts:
        v.co *= 1 + rng.uniform(-scabro, scabro)
        v.co.z *= schiaccia
    bmesh.ops.translate(bm, vec=centro, verts=bm.verts)
    return _mesh_da_bmesh(nome, bm, mat)
