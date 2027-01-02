# I vestiti di Uccio a pezzi: da ogni corpo vestito di Rocketbox escono un "sopra" (con testa, viso che si muove, braccia e mani),
# dei pantaloni e un paio di scarpe, tutti sullo stesso scheletro, così ognuno va con ognuno.
# Uso: blender -b --python Tools/vestiti_uccio.py -- <cartella dei corpi> [--fuori <cartella>] [--solo id,id] [--prova]
#   I corpi li fa Tools/genera_folla_rocketbox.py con la ricetta Modelli/personaggi/vestiti_uccio.json (--viso --fuori <cartella>).
#   --prova: conta solo dove i pantaloni bucano il sopra, per tutti gli abbinamenti, e non scrive niente.
# Perché i pezzi stanno insieme:
#  - VITA: la misura standard è il giro più stretto fra tutti i "sopra", angolo per angolo. I pantaloni ci stanno dentro di un centimetro
#    e salgono fino a 1,05 m anche dove non si vede, così piegandosi non si apre una fessura.
#  - PESI: attorno alla vita sopra e pantaloni prendono gli stessi pesi dalla felpa: si muovono insieme e uno non buca l'altro.
#  - CAVIGLIA: la gamba nuda dei pantaloni corti scende dentro la scarpa; i jeans col risvolto hanno la calza.
# Un capo nuovo: il corpo nella ricetta e una riga in CAPI; poi la voce in personaggi.json ("capi").
import bpy, bmesh, math, os, sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

QUI = os.path.dirname(os.path.abspath(__file__))
GIOCO = os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento", "Personaggi")
# capo: (corpo, parte, cartella delle immagini)
CAPI = {
    "uccio_su_felpa": ("b027", "su", "uccio_tex"), "uccio_giu_jeans_scuri": ("b027", "giu", "uccio_tex"), "uccio_scarpe_tela_nera": ("b027", "scarpe", "uccio_tex"),
    "uccio_su_camicia": ("b014", "su", "uccio_camicia_tex"), "uccio_giu_blu": ("b014", "giu", "uccio_camicia_tex"), "uccio_scarpe_nere": ("b014", "scarpe", "uccio_camicia_tex"),
    "uccio_su_giubbotto": ("b007", "su", "uccio_jeans_tex"), "uccio_giu_jeans_chiari": ("b007", "giu", "uccio_jeans_tex"), "uccio_scarpe_bianche": ("b007", "scarpe", "uccio_jeans_tex"),
    "uccio_su_quadri": ("b112", "su", "uccio_quadri_tex"), "uccio_giu_risvolto": ("b112", "giu", "uccio_quadri_tex"), "uccio_scarpe_anfibi": ("b112", "scarpe", "uccio_quadri_tex"),
    "uccio_su_polo": ("b002", "su", "uccio_estate_tex"), "uccio_giu_bermuda": ("b002", "giu", "uccio_estate_tex"), "uccio_scarpe_tela": ("b002", "scarpe", "uccio_estate_tex"),
    "uccio_su_tuta": ("b024", "su", "uccio_tuta_tex"), "uccio_giu_tuta": ("b024", "giu", "uccio_tuta_tex"), "uccio_scarpe_corsa": ("b024", "scarpe", "uccio_tuta_tex"),
    "uccio_su_giacca": ("b020", "su", "uccio_elegante_tex"), "uccio_giu_elegante": ("b020", "giu", "uccio_elegante_tex"), "uccio_scarpe_eleganti": ("b020", "scarpe", "uccio_elegante_tex"),
    "uccio_su_maglietta": ("u16", "su", "uccio_maglietta_tex"),
}
CENTRO = Vector((0, .02, 0)); NT, Z0, DZ, NZ = 72, .78, .01, 34     # griglia del giro vita: angoli e quote
MARGINE, CIMA = .011, 1.05
liscio = lambda x: max(0., min(1., x)) ** 2 * (3 - 2 * max(0., min(1., x)))


def carica(corpi, nome):
    prima = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=os.path.join(corpi, nome + ".fbx"), use_anim=False)
    nuovi = [o for o in bpy.data.objects if o not in prima]
    o = next(o for o in nuovi if o.type == 'MESH'); a = next(o for o in nuovi if o.type == 'ARMATURE')
    for b in a.pose.bones: b.matrix_basis.identity()
    return o, a


def parti(o):
    """faccia -> testa, su, giu, scarpe (o orologio). Sono isole del disegno, che in Rocketbox ha sempre la stessa disposizione."""
    me = o.data; uv = me.uv_layers.active.data; co = [o.matrix_world @ v.co for v in me.vertices]
    nodo, padre, di = {}, [], {}
    def capo(x):
        while padre[x] != x: padre[x] = padre[padre[x]]; x = padre[x]
        return x
    for q in me.polygons:
        if "head" in me.materials[q.material_index].name: continue
        ks = []
        for l in q.loop_indices:
            c = co[me.loops[l].vertex_index]; k = (*(round(x, 4) for x in c), *(round(x, 4) for x in uv[l].uv))
            if k not in nodo: nodo[k] = len(padre); padre.append(len(padre))
            ks.append(nodo[k])
        for k in ks[1:]: padre[capo(k)] = capo(ks[0])
        di[q.index] = ks[0]
    alto = {}
    for i, k in di.items():
        r = capo(k); a, b = alto.get(r, (9, -9)); zz = [co[v].z for v in me.polygons[i].vertices]; alto[r] = (min(a, *zz), max(b, *zz))
    fuori = {}
    for q in me.polygons:
        if q.index not in di: fuori[q.index] = "testa"; continue
        a, b = alto[capo(di[q.index])]
        fuori[q.index] = "scarpe" if b < .27 else "giu" if b < 1.07 and a < .75 else "su"
        if "m019" in me.materials[q.material_index].name and all(.33 < uv[l].uv.x < .66 and uv[l].uv.y < .14 for l in q.loop_indices): fuori[q.index] = "orologio"
    return fuori


def taglia(o, a, nome, quali):
    """Copia di corpo e scheletro con le sole facce volute, vertici già nelle coordinate del mondo."""
    n = o.copy(); n.data = o.data.copy(); n.name = nome; bpy.context.collection.objects.link(n)
    p = parti(n); bm = bmesh.new(); bm.from_mesh(n.data); bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if p[f.index] not in quali], context='FACES')
    if "testa" not in quali: bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(n.data); bm.free()
    usati = sorted({q.material_index for q in n.data.polygons}); mats = [n.data.materials[i] for i in usati]
    nuovi = [usati.index(q.material_index) for q in n.data.polygons]
    n.data.materials.clear(); [n.data.materials.append(m) for m in mats]
    n.data.polygons.foreach_set("material_index", nuovi)
    return n


def via_pelle(o):
    """Il pezzetto di caviglia dipinto dentro la scarpa va via: la gamba o la calza la portano i pantaloni."""
    im = next(n.image for n in o.data.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE' and "color" in n.image.filepath_raw.lower())
    w, h = im.size; px = np.array(im.pixels[:], np.float32).reshape(h, w, 4); bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.active; via = []
    for f in bm.faces:
        u = sum((l[uv].uv for l in f.loops), Vector((0, 0))) / len(f.loops); r, g, b = px[int(u.y % 1 * (h - 1)), int(u.x % 1 * (w - 1)), :3]
        if r > .35 and r > g * 1.2 and g > b * .95 and r < g * 2.2 and r > b * 1.3: via.append(f)
    bmesh.ops.delete(bm, geom=via, context='FACES'); bm.to_mesh(o.data); bm.free(); print("pelle tolta da", o.name, len(via))


def polari(p): return math.atan2(p.x - CENTRO.x, p.y - CENTRO.y), math.hypot(p.x - CENTRO.x, p.y - CENTRO.y)
def da_polari(t, r, z): return Vector((CENTRO.x + r * math.sin(t), CENTRO.y + r * math.cos(t), z))
def albero(o):
    return BVHTree.FromPolygons([o.matrix_world @ v.co for v in o.data.vertices], [tuple(q.vertices) for q in o.data.polygons])


def giro(o):
    """Raggio della superficie di fuori a ogni angolo e quota (nan dove il sopra non c'è, per esempio fra i due lembi di un giubbotto)."""
    t = albero(o); R = np.full((NT, NZ), np.nan)
    for i in range(NT):
        an = 2 * math.pi * i / NT; d = Vector((-math.sin(an), -math.cos(an), 0))
        for j in range(NZ):
            z = Z0 + j * DZ; h = t.ray_cast(da_polari(an, .6, z), d)[3]
            if h is not None and h < .54: R[i, j] = .6 - h
    return R


def leggi(R, an, z):
    x = (an / (2 * math.pi) * NT) % NT; i = int(x); f = x - i; j = (z - Z0) / DZ; j = max(0., min(NZ - 1.001, j)); k = int(j); g = j - k
    c = lambda a, b: R[a % NT, b]
    return (c(i, k) * (1 - f) + c(i + 1, k) * f) * (1 - g) + (c(i, k + 1) * (1 - f) + c(i + 1, k + 1) * f) * g


def vita(sopra):
    """La misura standard: il giro più stretto, allargato dolcemente sotto gli orli, dove non c'è più niente che copre."""
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore")
        V = np.nanmin(np.stack([giro(o) for o in sopra]), 0)
    V[np.isnan(V)] = 9
    V = np.minimum(V, np.minimum(np.roll(V, 1, 0), np.roll(V, -1, 0)))
    j0 = round((.89 - Z0) / DZ)      # l'orlo più alto: sotto comanda solo il pantalone
    for j in range(j0 - 1, -1, -1): V[:, j] = V[:, j + 1] + DZ * .9
    return V


def pesi_vita(o, rif, kd, su):
    """Pesi uguali per tutti attorno alla vita."""
    nomi = [g.name for g in o.vertex_groups]; gr = {n: o.vertex_groups.get(n) or o.vertex_groups.new(name=n) for n in {x for p in rif for x in p}}
    for v in o.data.vertices:
        p = o.matrix_world @ v.co
        k = 1 - liscio((p.z - 1.0) / .09) if su else liscio((p.z - .69) / .09)
        if k <= 0 or abs(p.x) > .35: continue
        w = {}; tot = 0
        for _, i, d in kd.find_n(p, 6):
            q = 1 / (d + .004); tot += q
            for n, x in rif[i].items(): w[n] = w.get(n, 0) + x * q
        w = {n: x / tot * k for n, x in w.items()}
        for g in v.groups: w[o.vertex_groups[g.group].name] = w.get(o.vertex_groups[g.group].name, 0) + g.weight * (1 - k)
        s = sum(w.values()); w = sorted(((x / s, n) for n, x in w.items()), reverse=True)[:4]; s = sum(x for x, _ in w)
        for g in [g.group for g in v.groups]: o.vertex_groups[g].remove([v.index])
        for x, n in w:
            if x > .004: (o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([v.index], x / s, 'REPLACE')


def allunga(o, scelti, dove, disegno=None):
    """Una striscia nuova dal bordo aperto: dove(punto) dà il posto nuovo, disegno(uv, punto, nuovo) le coordinate dell'immagine."""
    inv = o.matrix_world.inverted(); bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.active
    sp = [e for e in bm.edges if len(e.link_faces) == 1 and all(scelti(o.matrix_world @ v.co) for v in e.verts)]
    if not sp: bm.free(); return 0
    vecchie = set(bm.faces); r = bmesh.ops.extrude_edge_only(bm, edges=sp); nv = [x for x in r["geom"] if isinstance(x, bmesh.types.BMVert)]
    gemello = {}
    for v in nv:
        for e in v.link_edges:
            w = e.other_vert(v)
            if w not in nv and (w.co - v.co).length < 1e-7: gemello[v] = w
    posto = {v: dove(o.matrix_world @ v.co) for v in nv}
    for f in set(bm.faces) - vecchie:
        vicina = next((g for e in f.edges for g in e.link_faces if g in vecchie), None)
        if vicina is None: continue
        f.material_index = vicina.material_index; f.smooth = True
        base = {l.vert: l[uv].uv.copy() for l in vicina.loops}
        for l in f.loops:
            w = gemello.get(l.vert, l.vert); b = base.get(w)
            if b is None: continue
            l[uv].uv = disegno(b, o.matrix_world @ w.co, posto[l.vert]) if disegno and l.vert in posto else b
    for v, p in posto.items(): v.co = inv @ p
    bm.normal_update(); bm.to_mesh(o.data); bm.free()
    return len(sp)


def orlo_lungo(o, forma):
    """La camicia a quadri nasce infilata nei pantaloni: si tira fuori, e il disegno continua a specchio."""
    inv = o.matrix_world.inverted(); alto = giro(o); SU = 1.10; orlo = .875
    def raggio(an, z):      # cade dritta dallo sbuffo alto fino all'orlo, senza la strozzatura della cintura
        k = liscio((SU - z) / (SU - orlo)); return leggi(alto, an, SU) * (1 - k) + (leggi(forma, an, orlo) + .012) * k
    for v in o.data.vertices:
        p = o.matrix_world @ v.co
        if p.z < SU and abs(p.x) < .35: an, r = polari(p); v.co = inv @ da_polari(an, raggio(an, p.z), p.z)
    for z in (.96, .92, orlo):
        zp = {}
        def dove(p, z=z):
            an, r = polari(p); return da_polari(an, raggio(an, z), z + .005 * math.sin(3 * an))
        def dis(b, p, n): return Vector((b.x, b.y + (p.z - n.z) * (.50 if b.y < .5 else -.50)))
        k = allunga(o, lambda p: .8 < p.z < 1.10 and abs(p.x) < .35, dove, dis)
    return k


def pantaloni(o, V):
    inv = o.matrix_world.inverted()
    for v in o.data.vertices:
        p = o.matrix_world @ v.co
        if p.z < Z0: continue
        an, r = polari(p); lim = leggi(V, an, p.z) - MARGINE
        if r > lim: v.co = inv @ da_polari(an, lim, p.z)
    su = allunga(o, lambda p: p.z > .85, lambda p: da_polari(polari(p)[0], min(polari(p)[1] - .002, leggi(V, polari(p)[0], CIMA) - MARGINE - .002), max(p.z + .004, CIMA)))
    def osso(p, r, z):
        d = Vector((p.x - math.copysign(.088, p.x), p.y + .035, 0)); d = d * .86 if r is None else d.normalized() * r
        return Vector((math.copysign(.088, p.x) + d.x, -.035 + d.y, z))
    if "risvolto" in o.name:      # fra risvolto e scarpa bassa si vede la calza
        allunga(o, lambda p: .12 < p.z < .32, lambda p: osso(p, .044, p.z + .01))
        allunga(o, lambda p: .12 < p.z < .32, lambda p: osso(p, .040, .12))
    giu = allunga(o, lambda p: .07 < p.z < .16, lambda p: osso(p, None, .055))      # la gamba nuda scende nella scarpa, stringendosi verso l'osso
    print("   vita allungata: %d spigoli, caviglia: %d" % (su, giu))


def sopra_largo(o, sotto):
    """Un sopra lungo (la giacca) si apre appena dove i pantaloni sono più larghi di lui."""
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore")
        P = np.nan_to_num(np.nanmax(np.stack([giro(p) for p in sotto]), 0), nan=0)
    F = giro(o); P = np.max([np.roll(P, k, 0) for k in range(-3, 4)], 0); inv = o.matrix_world.inverted()
    for v in o.data.vertices:
        p = o.matrix_world @ v.co
        if p.z > .93 or abs(p.x) > .35: continue
        an, r = polari(p); lim = leggi(P, an, p.z) + .012 * liscio((.95 - p.z) / .05)
        f = leggi(F, an, p.z)
        if r < lim and not (r < f - .006): v.co = inv @ da_polari(an, lim, p.z)       # la fodera resta dentro


def buchi(sopra, sotto):
    """Quanti punti dei pantaloni escono dal sopra (prova sulle facce fitte), e il peggiore in millimetri."""
    t = giro(sopra); n, peggio = 0, 0
    for q in sotto.data.polygons:
        vs = [sotto.matrix_world @ sotto.data.vertices[i].co for i in q.vertices]
        for p in [sum(vs, Vector()) / len(vs)] + [(vs[i] + vs[i - 1]) / 2 for i in range(len(vs))] + vs:
            if p.z < .80: continue
            an, r = polari(p); a = leggi(t, an, p.z)
            if not math.isnan(a) and r > a + .0005 and r - a < .05: n += 1; peggio = max(peggio, r - a)
    return n, peggio * 1000


def esporta(o, a, fuori, tex):
    for i, x in enumerate(list(bpy.data.objects)):        # le clip cercano le ossa sotto "Armature": il nome deve essere proprio quello
        if x.type == 'ARMATURE' and x is not a: x.name = "altro%d" % i; x.data.name = x.name
    a.name = a.data.name = "Armature"; assert a.name == "Armature"; o.data.name = o.name; o.parent = a
    for m in o.modifiers:
        if m.type == 'ARMATURE': m.object = a
    for g in list(o.vertex_groups):
        if not any(x.group == g.index and x.weight > 0 for v in o.data.vertices for x in v.groups): o.vertex_groups.remove(g)
    for m in o.data.materials:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_IMAGE' and n.image:
                f = os.path.basename(n.image.filepath_raw.replace("\\", "/")); n.image.filepath_raw = os.path.abspath(os.path.join(fuori, "uccio_tex" if "head" in f else tex, f))
    bpy.ops.object.select_all(action='DESELECT'); a.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active = a
    bpy.ops.export_scene.fbx(filepath=os.path.join(fuori, o.name + ".fbx"), use_selection=True, add_leaf_bones=False, bake_anim=False, path_mode='RELATIVE',
                             embed_textures=False, armature_nodetype='NULL', apply_scale_options='FBX_SCALE_UNITS')


def main():
    arg = sys.argv[sys.argv.index("--") + 1:]; corpi = arg[0]; prova = "--prova" in arg
    fuori = os.path.abspath(arg[arg.index("--fuori") + 1]) if "--fuori" in arg else os.path.abspath(GIOCO)
    solo = arg[arg.index("--solo") + 1].split(",") if "--solo" in arg else list(CAPI)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    base = {}; pezzo = {}
    for c in dict.fromkeys(v[0] for v in CAPI.values()): base[c] = carica(corpi, c)
    bpy.context.view_layer.update()
    for id, (c, che, _) in CAPI.items(): pezzo[id] = taglia(*base[c], id, ("su", "testa") if che == "su" else (che,))
    rf, _ = base["b027"]; rif = [{rf.vertex_groups[g.group].name: g.weight for g in v.groups if g.weight > .001} for v in rf.data.vertices]
    kd = KDTree(len(rif)); [kd.insert(rf.matrix_world @ v.co, v.index) for v in rf.data.vertices]; kd.balance()
    bpy.context.view_layer.update()
    orlo_lungo(pezzo["uccio_su_quadri"], np.nan_to_num(giro(pezzo["uccio_su_maglietta"]), nan=.17))
    via_pelle(pezzo["uccio_scarpe_tela"])
    sopra = [pezzo[i] for i in CAPI if "_su_" in i]; V = vita(sopra)
    for id in CAPI:
        if "_giu_" in id: print(id); pantaloni(pezzo[id], V)
        if "_scarpe_" not in id: pesi_vita(pezzo[id], rif, kd, "_su_" in id)
    sopra_largo(pezzo["uccio_su_giacca"], [pezzo[i] for i in CAPI if "_giu_" in i])
    print("PROVA buchi (punti / mm):"); tutto = 0
    for g in (i for i in CAPI if "_giu_" in i):
        r = [buchi(s, pezzo[g]) for s in sopra]; tutto += sum(x for x, _ in r)
        print("  %-24s" % g, "  ".join("%3d/%4.1f" % x for x in r))
    print("PROVA totale:", tutto)
    if prova: return
    for id in solo: esporta(pezzo[id], base[CAPI[id][0]][1], fuori, CAPI[id][2]); print("SCRITTO", id, len(pezzo[id].data.polygons))


main()
