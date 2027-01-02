"""
La luce degli interni in un'immagine (chiesto dall'utente il 2/1/2027: "il livello di dettaglio è ancora troppo basso"). luce_cotta.py tiene un colore
per vertice: le ombre vengono larghe e i mobili sembrano appoggiati sul niente. Qui la luce sta in <stanza>_luce.jpg, circa un centimetro per punto: ombre
vere sotto i mobili, negli angoli e fra gli oggetti. I pezzi piccoli e sottili restano coi vertici, nello stesso materiale. In più ogni materiale può avere
un rilievo (<texture>_r.png, da finiture_texture.py) e riflettere la stanza (<stanza>_riflessi.jpg): lo shader Salento/Interno, parte _LUCIDO.

    LM.lucida(M, {...})                       quanto riflette ogni materiale: (riflesso di fronte, ruvido, metallo, rilievo)
    LM.cuoci("caserma", LUCI, (X, ALTA, Y))   al posto di affina + LC.cuoci; prima di esporta_prop
    LM.anteprima(stanza)                      materiali come nel gioco (gli stessi conti dello shader, in interno.osl) e la foto dei riflessi

Luci: (punto, forza, colore) è una lampadina, (punto, forza, colore, (lx, ly)) un pannello che guarda in giù.
"""
import math
import os

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

import luce_cotta as LC
from _comune import _collega

QUI = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento", "Textures")
CENTRO = 1.5                                                          # da che altezza è presa la foto dei riflessi

# per nome della texture, e per pezzo di nome del materiale dove la texture non c'è
GRANE = {"fin_legno": (0.045, 0.42, 0, 0.22), "fin_vernice": (0.03, 0.6, 0, 0.25), "fin_tessuto": (0.0, 1, 0, 0.5), "tab_noce": (0.05, 0.3, 0, 0.2), "tab_marmo": (0.06, 0.08, 0, 0)}
LISCI = (("acciaio", (0.55, 0.3, 1, 0)), ("cromo", (0.65, 0.14, 1, 0)), ("ottone", (0.6, 0.22, 1, 0)), ("ferro", (0.22, 0.45, 1, 0)))
PLASTICA, CARTA = (0.045, 0.4, 0, 0), (0.025, 0.5, 0, 0)


def lucida(M, altri=None):
    for k, m in M.items():
        t = str(m.get("tex", "")).split("/")[-1]
        v = (altri or {}).get(k) or GRANE.get(t) or next((v for n, v in LISCI if n in m.name), None) or (CARTA if t else PLASTICA)
        m["lucido"] = list(v)
        if v[3] > 0 and os.path.exists(os.path.join(TEX, "props", t + "_r.png")):
            m["rilievo"] = f"props/{t}_r"


def _grande(o):
    if o.name.startswith(("presidente_cornice", "presidente_filo", "presidente_fondo", "metro", "costola")):     # grandi ma a fasce di 1-2 cm: nell'immagine un punto le copre intere e vengono nere; le costole della volta entrano nel muro
        return False
    if len(o.data.polygons) > 150 and sum(f.area for f in o.data.polygons) < 0.0012 * len(o.data.polygons):      # piante e arredi fitti: lo stesso
        return False
    if len(o.data.polygons) > 600:                                    # le stoffe: fitte abbastanza per i vertici, e nell'immagine andrebbero in mille pezzetti
        return False
    p = np.array([v.co for v in o.data.vertices])
    d = np.sort(p.max(0) - p.min(0))
    return d[2] > 0.16 and d[1] > 0.07


def _pulisci(pezzi, stanza):
    """Via le facce che nessuno vede: fuori dalla stanza, o coperte da un pezzo appoggiato sopra."""
    X, alta, Y = stanza
    tutti, tri = [], []
    for o in LC._pezzi():
        k = len(tutti)
        tutti += [x.co for x in o.data.vertices]
        tri += [tuple(k + i for i in f.vertices) for f in o.data.polygons]
    albero = BVHTree.FromPolygons(tutti, tri)
    tolte = 0
    for o in pezzi:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        via = []
        for f in bm.faces:
            c = f.calc_center_median()
            punti = [c] + [c.lerp(v.co, 0.985) for v in f.verts] + [c.lerp(v.co, 0.5) for v in f.verts]
            dentro = [q + f.normal * 0.0004 for q in punti]
            n, vv = f.normal, [v.co for v in f.verts]                 # tutta di là da un muro, o rivolta verso l'esterno
            fuori = any(all(sgn * q[k] > lim for q in vv) for k, sgn, lim in ((0, 1, X + 0.02), (0, -1, X + 0.02), (1, 1, Y + 0.02), (1, -1, Y + 0.26), (2, 1, alta + 0.02), (2, -1, 0.01))) or \
                any(n[k] * sgn > 0.9 and sgn * c[k] > lim for k, sgn, lim in ((0, 1, X + 0.01), (0, -1, X + 0.01), (1, 1, Y + 0.01), (1, -1, Y + 0.2), (2, 1, alta + 0.01), (2, -1, 0.0)))
            if fuori or all(albero.ray_cast(q, f.normal, 0.0035)[0] is not None for q in dentro):
                via.append(f)
        tolte += len(via)
        bmesh.ops.delete(bm, geom=via, context="FACES")
        bm.to_mesh(o.data)
        bm.free()
    for o in [o for o in pezzi if not o.data.polygons]:
        pezzi.remove(o)
        bpy.data.objects.remove(o)
    return tolte


def _stoffa(o, giri=6):
    """La luce di un telo fitto: via i punti neri (dove due pieghe si toccano il calcolo parte da dentro la stoffa) e la grana, seguendo il tessuto; e un po' di
    chiaro passa da una faccia all'altra."""
    me = o.data
    dove = np.empty(len(me.loops), int)
    me.loops.foreach_get("vertex_index", dove)
    a = me.color_attributes["luce"]
    c = np.empty(len(dove) * 4, np.float32)
    a.data.foreach_get("color", c)
    c = c.reshape(-1, 4)
    n = len(me.vertices)
    quanti = np.maximum(np.bincount(dove, minlength=n), 1)
    v = np.stack([np.bincount(dove, c[:, k], n) / quanti for k in range(3)], 1)
    lati = np.empty(len(me.edges) * 2, int)
    me.edges.foreach_get("vertices", lati)
    i, j = np.concatenate([lati.reshape(-1, 2), lati.reshape(-1, 2)[:, ::-1]]).T

    def media(x, peso):
        w = np.maximum(np.bincount(i, peso[j], n), 1e-6)
        return np.stack([np.bincount(i, x[j, k] * peso[j], n) / w for k in range(3)], 1)

    for _ in range(4):                                                # i neri prendono dai vicini
        buoni = (v.max(1) > 0.45 * media(v, np.ones(n)).max(1)).astype(float)
        m = media(v, buoni + 1e-4)
        v[buoni == 0] = m[buoni == 0]
    for _ in range(giri):
        v = 0.5 * v + 0.5 * media(v, np.ones(n))
    meta = n // 2                                                     # le due facce sono una copia dell'altra, nello stesso ordine
    if n % 2 == 0 and (np.abs(np.array([me.vertices[q].co - me.vertices[q + meta].co for q in range(0, meta, 97)])) < 0.01).all():
        v = 0.72 * v + 0.28 * np.concatenate([v[meta:], v[:meta]])
    c[:, :3] = v[dove]
    a.data.foreach_set("color", c.ravel())


def _stendi(pezzi, lato):
    """Le coordinate "luce": tutte le facce stese in un foglio solo, alla stessa scala."""
    for o in pezzi:
        me = o.data
        if not me.uv_layers:
            me.uv_layers.new(name="UVMap")
        prima = me.uv_layers[0].name
        me.uv_layers.new(name="luce_uv")
        me.uv_layers.active = me.uv_layers["luce_uv"]
        me.uv_layers[prima].active_render = True
    bpy.ops.object.select_all(action="DESELECT")
    for o in pezzi:
        o.select_set(True)
    bpy.context.view_layer.objects.active = pezzi[0]
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.0, correct_aspect=False, scale_to_bounds=False)
    bpy.ops.uv.select_all(action="SELECT")
    bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True, rotate_method="AXIS_ALIGNED", scale=True, margin_method="FRACTION", margin=2.0 / lato, shape_method="AABB")
    bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.select_all(action="DESELECT")
    a = u = 0.0
    for o in pezzi:
        me = o.data
        me.calc_loop_triangles()
        uv = np.zeros(len(me.loops) * 2)
        me.uv_layers["luce_uv"].data.foreach_get("uv", uv)
        uv = uv.reshape(-1, 2)
        t = np.array([t.loops for t in me.loop_triangles])
        e, f = uv[t[:, 1]] - uv[t[:, 0]], uv[t[:, 2]] - uv[t[:, 0]]
        u += np.abs(e[:, 0] * f[:, 1] - e[:, 1] * f[:, 0]).sum() / 2
        a += sum(t.area for t in me.loop_triangles)
    print(f"MAPPA DI LUCE {len(pezzi)} pezzi, {a:.0f} m2, pieno {u:.0%}, {lato * math.sqrt(u / a):.0f} punti al metro")


def _ripulisci_grana(img):
    """Via il granello del calcolo, con OpenImageDenoise (il nodo del compositore)."""
    s = bpy.context.scene
    s.use_nodes = True
    nt = s.node_tree
    nt.nodes.clear()
    i, d, c = nt.nodes.new("CompositorNodeImage"), nt.nodes.new("CompositorNodeDenoise"), nt.nodes.new("CompositorNodeViewer")
    i.image = img
    d.use_hdr = True
    nt.links.new(i.outputs[0], d.inputs[0])
    nt.links.new(d.outputs[0], c.inputs[0])
    lato = img.size[0]
    k = nt.nodes.new("CompositorNodeOutputFile")
    k.base_path = bpy.app.tempdir
    k.format.file_format, k.format.color_depth, k.format.color_mode = "OPEN_EXR", "32", "RGBA"
    k.file_slots[0].path = "luce_"
    nt.links.new(d.outputs[0], k.inputs[0])
    prima = s.render.resolution_x, s.render.resolution_y, s.render.engine, s.camera
    s.render.resolution_x = s.render.resolution_y = lato
    s.render.engine = "BLENDER_WORKBENCH"                             # non serve disegnare niente: conta solo il compositore
    rl = bpy.context.view_layer.use
    cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
    _collega(cam)
    s.camera = cam
    s.frame_set(1)
    bpy.ops.render.render()
    bpy.data.objects.remove(cam)
    s.use_nodes = False
    s.render.resolution_x, s.render.resolution_y, s.render.engine, s.camera = prima
    f = bpy.data.images.load(os.path.join(bpy.app.tempdir, "luce_0001.exr"))
    f.colorspace_settings.name = "Non-Color"
    px = np.array(f.pixels[:], np.float32).reshape(lato, lato, 4)[:, :, :3]
    bpy.data.images.remove(f)
    return px


def salva_jpg(rgb, percorso, qualita=94):
    """rgb da 0 a 1, righe dal basso."""
    h, w, _ = rgb.shape
    img = bpy.data.images.new("jpg", w, h, alpha=False)
    px = np.ones((h, w, 4), np.float32)
    px[..., :3] = rgb
    img.pixels.foreach_set(px.ravel())
    img.file_format = "JPEG"
    img.filepath_raw = percorso
    img.save(quality=qualita)
    bpy.data.images.remove(img)


def cuoci(nome, luci, stanza, campioni=160, lato=2048, forza_luci=1.0, raggio=0.12):
    """stanza = (mezza larghezza, altezza, mezza profondità). Scrive <nome>_luce.jpg e prepara tutto per esporta_prop."""
    tolte = _pulisci([o for o in LC._pezzi() if _grande(o)], stanza)
    pezzi = [o for o in LC._pezzi() if _grande(o)]
    nomi = {o.name for o in pezzi}
    print("FACCE NASCOSTE TOLTE", tolte)
    # i piccoli, coi vertici
    LC.affina(0.25, 0.5, [o for o in LC._pezzi() if o.name not in nomi])
    LC.cuoci(luci, max(96, campioni * 2), raggio, forza_luci=forza_luci, pezzi=[o for o in LC._pezzi() if o.name not in nomi])
    for o in LC._pezzi():
        if len(o.data.polygons) > 600:
            _stoffa(o)
    _stendi(pezzi, lato)
    img = bpy.data.images.new("cotta", lato, lato, alpha=True, float_buffer=True)
    img.colorspace_settings.name = "Non-Color"
    img.generated_color = (0, 0, 0, 0)
    for m in {m for o in pezzi for m in o.data.materials if m}:
        n = m.node_tree.nodes.new("ShaderNodeTexImage")
        n.image = img
        for q in m.node_tree.nodes:
            q.select = False
        n.select = True
        m.node_tree.nodes.active = n
    s = bpy.context.scene
    mondo, s.world = s.world, None
    messe = LC.accendi(luci, forza_luci, raggio)
    s.render.engine = "CYCLES"
    s.cycles.device, s.cycles.samples, s.cycles.use_denoising, s.cycles.max_bounces, s.cycles.sample_clamp_indirect = "CPU", campioni, False, 6, 4
    copie = []                                                        # tutti in un pezzo solo: uno per uno ci mette dieci volte tanto
    for o in pezzi:
        k = o.copy()
        k.data = o.data.copy()
        for q, u in enumerate([u for u in k.data.uv_layers if u.name != "luce_uv"]):
            u.name = f"uv{q}"
        k.data.uv_layers.active = k.data.uv_layers["luce_uv"]
        _collega(k)
        o.hide_render = True
        k.select_set(True)
        copie.append(k)
    bpy.context.view_layer.objects.active = copie[0]
    bpy.ops.object.join()
    tutta = copie[0]
    tutta.data.uv_layers["uv0"].active_render = True
    bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, target="IMAGE_TEXTURES", uv_layer="luce_uv", use_clear=True, margin=4, margin_type="EXTEND")
    for o in messe + [tutta]:
        bpy.data.objects.remove(o)
    for o in pezzi:
        o.hide_render = False
    s.world = mondo
    bpy.ops.object.select_all(action="DESELECT")
    for m in {m for o in pezzi for m in o.data.materials if m}:
        for n in [n for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image == img]:
            m.node_tree.nodes.remove(n)
    c = np.maximum(_ripulisci_grana(img), 0)
    c = LC.piega(c.reshape(-1, 3)).reshape(lato, lato, 3)
    g = (c ** (1 / 2.2)) / 2
    g += np.random.default_rng(1).uniform(-0.5, 0.5, (lato, lato, 1)) / 255      # un filo di grana: le sfumature lunghe non fanno gradini
    salva_jpg(np.clip(g, 0, 1), os.path.join(TEX, "props", nome + "_luce.jpg"))
    print("LUCE media", np.round(c[c.max(2) > 0.01].mean(0), 3), "massima", round(float(c.max()), 2))
    for o in pezzi:
        me = o.data
        me.uv_layers.active = me.uv_layers[0]
        a = me.color_attributes.new("luce", "FLOAT_COLOR", "CORNER")      # tutto a zero, anche l'alfa: vuol dire "guarda l'immagine"
        a.data.foreach_set("color", np.zeros(len(me.loops) * 4, np.float32))
        o["luce"], o["mappa"] = True, True
    s["mappa"], s["riflessi"], s["stanza"] = f"props/{nome}_luce", f"props/{nome}_riflessi", list(stanza)


def anteprima():
    """Ogni materiale con i conti dello shader Salento/Interno (interno.osl); poi la foto tonda della stanza, che in gioco fa da riflesso."""
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.shading_system = True
    testo = bpy.data.texts.load(os.path.join(QUI, "interno.osl"))
    riflessi = os.path.join(TEX, s["riflessi"] + ".jpg")
    nodi_osl = []
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith(LC.ACCESI):
            continue
        nodi, lega = m.node_tree.nodes, m.node_tree.links.new
        b = next((n for n in nodi if n.type == "BSDF_PRINCIPLED"), None)
        fuori = next((n for n in nodi if n.type == "OUTPUT_MATERIAL"), None)
        if not b or not fuori:
            continue
        o, a, u, u2, t, e = (nodi.new("ShaderNode" + k) for k in ("Script", "VertexColor", "UVMap", "UVMap", "Tangent", "Emission"))
        o.script = testo
        a.layer_name, u2.uv_map, t.direction_type = "luce", "luce_uv", "UV_MAP"
        base = b.inputs["Base Color"]
        if base.links:
            lega(base.links[0].from_socket, o.inputs["Base"])
        else:
            o.inputs["Base"].default_value = base.default_value
        for chi, dove in ((a.outputs[0], "Vertice"), (a.outputs[1], "DalVertice"), (u.outputs[0], "UV"), (u2.outputs[0], "UV2"), (t.outputs[0], "Tang")):
            lega(chi, o.inputs[dove])
        l = list(m.get("lucido", (0, 1, 0, 0)))
        o.inputs["Luce"].default_value = os.path.join(TEX, s["mappa"] + ".jpg")
        o.inputs["Riflessi"].default_value = riflessi
        o.inputs["Rilievo"].default_value = os.path.join(TEX, m["rilievo"] + ".png") if m.get("rilievo") else ""
        for k, v in zip(("F0", "Ruvido", "Metallo", "Forza"), l):
            o.inputs[k].default_value = v
        o.inputs["Stanza"].default_value = (s["stanza"][0], s["stanza"][2], s["stanza"][1])
        o.inputs["Centro"].default_value = CENTRO
        o.inputs["Acceso"].default_value = 0
        nodi_osl.append(o)
        lega(o.outputs[0], e.inputs[0])
        lega(e.outputs[0], fuori.inputs[0])
    s.cycles.max_bounces = 0
    s.view_settings.view_transform, s.view_settings.look, s.view_settings.exposure = "Standard", "None", 0
    cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
    _collega(cam)
    cam.location, cam.rotation_euler = (0, 0, CENTRO), (math.pi / 2, 0, 0)
    cam.data.type, cam.data.panorama_type, cam.data.clip_start = "PANO", "EQUIRECTANGULAR", 0.02
    s.camera = cam
    s.cycles.samples, s.cycles.use_denoising = 16, False
    s.render.resolution_x, s.render.resolution_y = 1024, 512
    r = s.render.image_settings
    r.file_format, r.color_depth, r.color_mode = "OPEN_EXR", "32", "RGB"
    s.render.filepath = os.path.join(bpy.app.tempdir, "tonda.exr")
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam)
    f = bpy.data.images.load(s.render.filepath)
    f.colorspace_settings.name = "Non-Color"
    px = np.array(f.pixels[:], np.float32).reshape(512, 1024, 4)[:, :, :3]
    bpy.data.images.remove(f)
    salva_jpg(np.clip(np.clip(px, 0, 4) ** (1 / 2.2) / 2, 0, 1), riflessi, 92)
    r.file_format, r.color_depth, r.color_mode = "PNG", "8", "RGB"
    for o in nodi_osl:
        o.inputs["Acceso"].default_value = 1
