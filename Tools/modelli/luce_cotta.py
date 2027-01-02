"""
Luce "cotta" nei vertici per gli interni (come quelli di San Andreas): luci, ombre e rimbalzi si calcolano una volta con Cycles e si salvano
nel modello, un colore per vertice. In gioco li mostra lo shader Salento/Interno, senza luci vere: quelle della stanza servono solo a chi ci entra.

    affina(largo, fine)        prima di tutto: taglia le facce grandi a quadretti, se no un'ombra non ha vertici su cui stare
    cuoci(LUCI)                dopo le texture collegate: scrive l'attributo "luce" e toglie le facce al buio completo, che nessuno vede
    esporta_prop(...)          salva anche i colori (campo "c")
    anteprima()                mette i materiali come li fa vedere il gioco: gli scatti dopo sono veloci e uguali alla stanza vera

Nel file la luce sta in 0-255 come (luce ^ (1/2,2)) / 2: il progetto lavora in spazio gamma e una lampada vicina va oltre il bianco.
"""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from _comune import _collega

ACCESI = ("neon_", "schermo_")
GRANDI = ("parete", "spalla", "arco", "campo", "greca", "fascia", "soffitto", "pavimento", "volta")


def _pezzi():
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.data.materials and not o.data.materials[0].name.startswith(ACCESI)]


def accendi(luci, forza_luci, raggio):
    """(punto, forza, colore): una lampadina; con in più (lx, ly): un pannello che guarda in giù."""
    messe = []
    for p, forza, col, *pannello in luci:
        o = bpy.data.objects.new("Luce", bpy.data.lights.new("Luce", "AREA" if pannello else "POINT"))
        _collega(o)
        o.location = p
        o.data.energy, o.data.color = forza * forza_luci, col
        if pannello:
            o.data.shape, o.data.size, o.data.size_y = "RECTANGLE", *pannello[0]
        else:
            o.data.shadow_soft_size = raggio
        messe.append(o)
    return messe


def piega(c):
    """Le luci forti si piegano, non si bruciano."""
    m = np.maximum(c.max(1), 1e-6)
    return c * (np.where(m < 0.75, m, 0.75 + 0.65 * (1 - np.exp(-(m - 0.75) / 0.65))) / m)[:, None]


def affina(largo=0.2, fine=0.5, pezzi=None):
    """Taglia con una griglia uguale per tutti (così i muri combaciano): 'largo' per muri e pavimenti, 'fine' per il resto."""
    for o in pezzi or _pezzi():
        passo = largo if o.name.startswith(GRANDI) else fine
        p = np.array([v.co for v in o.data.vertices])
        if len(o.data.polygons) > 600 or (p.max(0) - p.min(0)).max() < passo * 1.6:
            continue
        bm = bmesh.new()
        bm.from_mesh(o.data)
        for asse in range(3):
            a, b = p[:, asse].min(), p[:, asse].max()
            n = Vector([float(k == asse) for k in range(3)])
            for k in range(math.floor(a / passo) + 1, math.ceil(b / passo)):
                if a + 0.03 < k * passo < b - 0.03:
                    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=n * k * passo, plane_no=n, dist=1e-5)
        bm.to_mesh(o.data)
        bm.free()


def cuoci(luci, campioni=192, raggio=0.2, buio=0.0012, forza_luci=1.0, pezzi=None):
    """Una tessera di un millimetro per ogni punto da misurare, invisibile alle altre: Cycles ci legge la luce che arriva."""
    punti, normali, dove = [], [], []
    for o in pezzi or _pezzi():
        me = o.data
        gruppi = {}
        for f in me.polygons:
            c = Vector(f.center)
            for li in f.loop_indices:
                vi = me.loops[li].vertex_index
                n = me.vertices[vi].normal if f.use_smooth else f.normal
                k = (vi, tuple(round(x, 1) for x in n))
                gruppi.setdefault(k, [Vector(n), Vector(), 0, []])
                g = gruppi[k]
                g[1] += c
                g[2] += 1
                g[3].append(li)
        for (vi, _), (n, somma, quanti, loops) in gruppi.items():
            co = Vector(me.vertices[vi].co)
            d = somma / quanti - co                                   # un dito verso il mezzo delle sue facce, fuori dagli spigoli
            co = co + (d.normalized() * min(0.025, d.length * 0.25) if d.length > 1e-6 else d) + n * 0.005
            punti.append(co)
            normali.append(n.normalized() if n.length else Vector((0, 0, 1)))
            dove.append((o, loops))
    # i punti coperti da un altro pezzo appoggiato sopra (il muro dietro un quadro): sono neri, e sporcherebbero tutta la faccia attorno
    tutti, tri = [], []
    for o in _pezzi():
        k = len(tutti)
        tutti += [x.co for x in o.data.vertices]
        tri += [tuple(k + i for i in f.vertices) for f in o.data.polygons]
    albero = BVHTree.FromPolygons(tutti, tri)
    coperti = np.array([albero.ray_cast(p, n, 0.07)[0] is not None for p, n in zip(punti, normali)])
    v, facce = [], []
    for p, n in zip(punti, normali):
        u = n.cross(Vector((0, 0, 1)) if abs(n.z) < 0.9 else Vector((1, 0, 0))).normalized()
        w = n.cross(u)
        k = len(v)
        for a in (0, 2.0944, 4.1888):
            v.append(p + (u * math.cos(a) + w * math.sin(a)) * 0.001)
        facce.append((k, k + 1, k + 2))
    me = bpy.data.meshes.new("tessere")
    me.from_pydata(v, [], facce)
    bianco = bpy.data.materials.new("tessere")
    bianco.use_nodes = True
    b = next(n for n in bianco.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (1, 1, 1, 1)
    me.materials.append(bianco)
    me.uv_layers.new()                                                # Cycles la pretende anche se scrive nei vertici
    me.color_attributes.new("cotto", "FLOAT_COLOR", "CORNER")
    me.color_attributes.active_color_index = 0
    t = bpy.data.objects.new("tessere", me)
    _collega(t)
    for c in ("diffuse", "glossy", "transmission", "volume_scatter", "shadow"):      # la camera resta accesa: spente tutte, Cycles non la cuoce
        setattr(t, "visible_" + c, False)
    messe = accendi(luci, forza_luci, raggio)
    s = bpy.context.scene
    mondo = s.world
    s.world = None
    s.render.engine = "CYCLES"
    s.cycles.device, s.cycles.samples, s.cycles.use_denoising, s.cycles.max_bounces, s.cycles.sample_clamp_indirect = "CPU", campioni, False, 5, 4
    bpy.ops.object.select_all(action="DESELECT")
    t.select_set(True)
    bpy.context.view_layer.objects.active = t
    bpy.ops.object.bake(type="DIFFUSE", pass_filter={"DIRECT", "INDIRECT"}, target="VERTEX_COLORS")
    c = np.zeros(len(me.loops) * 4, np.float32)
    me.color_attributes["cotto"].data.foreach_get("color", c)
    c = c.reshape(-1, 3, 4)[:, :, :3].mean(1)
    for o in messe + [t]:
        bpy.data.objects.remove(o)
    s.world = mondo
    c = piega(c)
    vere = c.max(1) >= buio                                           # prima di aggiustare: quali punti vedono la luce
    vicini, di = {}, {}
    for k, (o, loops) in enumerate(dove):
        for li in loops:
            di[o.name, li] = k
    for o in {id(o): o for o, _ in dove}.values():
        for f in o.data.polygons:
            g = [di[o.name, li] for li in f.loop_indices]
            for k in g:
                if coperti[k] or not vere[k]:
                    vicini.setdefault(k, set()).update(g)
    buoni = ~coperti & vere                                           # anche quelli finiti dentro un altro pezzo (il muro sopra la volta)
    for _ in range(4):
        nuovi = {}
        for k, altri in vicini.items():
            a = [q for q in altri if buoni[q]]
            if not buoni[k] and a:
                nuovi[k] = c[a].mean(0) * 0.75
        for k, q in nuovi.items():
            c[k] = q
            buoni[k] = True
    c[~buoni] = np.maximum(c[~buoni], c[buoni].mean(0) * 0.25)         # in mezzo a pezzi tutti coperti: penombra, mai nero
    for _ in range(2):                                                # muri e pavimenti: via il granello del calcolo
        for o in {id(o): o for o, _ in dove if o.name.startswith(GRANDI)}.values():
            somme = {}
            for f in o.data.polygons:
                g = [di[o.name, li] for li in f.loop_indices]
                m = c[g].mean(0)
                for k in g:
                    somme.setdefault(k, []).append(m)
            for k, q in somme.items():
                c[k] = c[k] * 0.5 + np.mean(q, 0) * 0.5
    nascosti = {}
    valori = {}
    for k, ((o, loops), q) in enumerate(zip(dove, c)):
        nascosti.setdefault(o.name, set()).update(loops if not vere[k] and not coperti[k] else ())      # un punto coperto resta: fra un'anta e l'altra si vede
        if o.name not in valori:
            valori[o.name] = (o, np.zeros((len(o.data.loops), 4), np.float32))
        valori[o.name][1][loops, :3] = q
    tolte, rovesci = 0, []
    for o, q in valori.values():
        q[:, 3] = 1
        a = o.data.color_attributes.new("luce", "FLOAT_COLOR", "CORNER")
        a.data.foreach_set("color", q.ravel())
        o["luce"] = True
        fitto = len(o.data.polygons) > 150 and sum(f.area for f in o.data.polygons) < 0.0012 * len(o.data.polygons)      # vasi e poltrone a due pareti: togliendo si aprono crepe
        nere = [] if fitto or o.name.startswith("drappo") else [f.index for f in o.data.polygons if all(li in nascosti[o.name] for li in f.loop_indices)]
        if nere:
            tolte += len(nere)
            if len(nere) > 0.8 * len(o.data.polygons):
                rovesci.append(o.name)
            bm = bmesh.new()
            bm.from_mesh(o.data)
            bm.faces.ensure_lookup_table()
            bmesh.ops.delete(bm, geom=[bm.faces[k] for k in nere], context="FACES")
            bm.to_mesh(o.data)
            bm.free()
            if not o.data.polygons:
                bpy.data.objects.remove(o)
    print("LUCE COTTA", len(punti), "punti; media", np.round(c.mean(0), 3), "massimo", round(float(c.max()), 2), "; facce al buio tolte", tolte)
    print("QUASI TUTTI AL BUIO (rovesciati o nascosti):", ", ".join(sorted(rovesci)))


def anteprima():
    """Ogni materiale diventa texture x tinta x luce, come in Salento/Interno."""
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith(ACCESI):
            continue
        nodi, lega = m.node_tree.nodes, m.node_tree.links.new
        b = next((n for n in nodi if n.type == "BSDF_PRINCIPLED"), None)
        fuori = next((n for n in nodi if n.type == "OUTPUT_MATERIAL"), None)
        if not b or not fuori:
            continue
        a, per, e = nodi.new("ShaderNodeVertexColor"), nodi.new("ShaderNodeMixRGB"), nodi.new("ShaderNodeEmission")
        a.layer_name = "luce"
        per.blend_type, per.inputs[0].default_value = "MULTIPLY", 1
        base = b.inputs["Base Color"]
        if base.links:
            lega(base.links[0].from_socket, per.inputs[1])
        else:
            per.inputs[1].default_value = base.default_value
        lega(a.outputs[0], per.inputs[2])
        lega(per.outputs[0], e.inputs[0])
        lega(e.outputs[0], fuori.inputs[0])
    s = bpy.context.scene
    s.cycles.max_bounces = 0
    s.view_settings.view_transform = "Standard"
    s.view_settings.exposure = 0
