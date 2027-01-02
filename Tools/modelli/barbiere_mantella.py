"""
La mantella del barbiere (Props/barbiere_mantella.json), quella che Mesciu Rafeli mette a chi si siede (Missions/Barbiere.cs). È una stoffa vera: un telo
tagliato tondo, col buco per il collo, lasciato cadere (simulazione di Blender) sulla poltrona e su Uccio seduto con TUTTI i suoi vestiti addosso insieme,
così non si buca con nessun abito. (Chiesto dall'utente: "il telo addosso è brutto": quello calcolato a tavolino sembrava un lenzuolo rigido.) La posa è
quella del gioco (posa_carte.json, Core/PosaCarte.cs). Le righine, il ricamo e le ombre delle pieghe stanno in Textures/props/barbiere_mantella.png, disegnate
sul telo steso.

Origine: a terra, al centro del sedile; chi è seduto guarda +z di Unity (+Y di Blender). Alzata = quanto la poltrona è più alta di una sedia da 45 cm.

    blender -b --python Tools/modelli/barbiere_mantella.py -- --cade <telo.npz>        la caduta, un minuto; servono gli uccio*.fbx veri (git lfs pull)
    blender -b --python Tools/modelli/barbiere_mantella.py -- --cuci <telo.npz> <cartella>     collare, ombre, esportazione
    python3 Tools/modelli/barbiere_mantella.py --tinge <cartella>                      la texture (pillow)
"""
import glob
import json
import math
import os
import sys

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [QUI, os.path.join(QUI, "..")]

ALZATA, ANCHE = 0.10, 0.3315                       # come in Missions/Barbiere.cs e in PosaCarte
COLLO = 0.112                                      # quanto il collo sta davanti al centro del sedile
SPICCHI, PASSO, FOTOGRAMMI = 96, 0.021, 125
MEZZO = 1.13                                       # la texture copre il telo steso da -MEZZO a +MEZZO
LATO = 2048
PANNA, BORDO = (236, 229, 212), (118, 30, 42)


def piano(z):
    """L'altezza del collare: alto dietro, basso sotto il mento (z = quanto davanti al collo)."""
    return 1.305 - 0.6 * z


def orlo(a):
    """Quanto è lungo il telo dal centro del collo: più lungo davanti, corto dietro, dove si appoggia allo schienale."""
    d = math.cos(a)
    return 0.90 + 0.20 * max(0, d) ** 2 - 0.30 * max(0, -d) ** 1.2


def corpi():
    import fbx_corpo as FC
    d = json.load(open(os.path.join(FC.PERSONAGGI, "..", "posa_carte.json"), encoding="utf-8"))
    rot = {o: d["rot"][i * 4:i * 4 + 4] for i, o in enumerate(d["ossa"])}
    pos = {o: d["pos"][i * 3:i * 3 + 3] for i, o in enumerate(d["ferme"])}
    for f in sorted(glob.glob(os.path.join(FC.PERSONAGGI, "uccio*.fbx"))):
        c = FC.Corpo(f)
        yield c, c.posa(rot, pos) + [0, ALZATA, ANCHE]


def abito(c):
    return c.m == next(i for i, m in enumerate(c.mat) if "body" in m)


def densi(v, t):
    """Tanti punti su ogni triangolo."""
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    return np.concatenate([a * u + b * w + c * (1 - u - w) for u in np.linspace(0, 1, 7) for w in np.linspace(0, 1 - u, 7)])


def sedia():
    """La poltrona del salone, già girata verso +Y."""
    import bpy
    from mathutils import Matrix
    from barbiere import poltrona, tavolozza
    prima = set(bpy.data.objects)
    poltrona(tavolozza(), 0, 0, False)
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - prima:
        if o.type == "MESH":
            o.data.transform(Matrix.Rotation(-math.pi / 2, 4, "Z") @ o.matrix_world)
            o.matrix_world = Matrix.Identity(4)
            yield o


def collare(pelle, vesti):
    """Il raggio del collo, spicchio per spicchio: a filo della pelle e dei colletti (i cappucci restano sotto il telo)."""
    def raggio(p, a, massimo):
        r = p - [0, 0, COLLO]
        h = np.hypot(r[:, 0], r[:, 2])
        q = (abs(p[:, 1] - piano(r[:, 2])) < 0.014) & (h < massimo) & (r[:, 0] * math.sin(a) + r[:, 2] * math.cos(a) > 0.97 * h)
        return h[q].max() if q.any() else 0
    r = np.array([max(raggio(pelle, a, 0.086), raggio(vesti, a, 0.077), 0.06) + 0.005 for a in np.arange(SPICCHI) * math.tau / SPICCHI])
    for _ in range(8):
        media = (np.roll(r, 1) + r + np.roll(r, -1)) / 3
        r = 0.3 * np.maximum(r, media) + 0.7 * media
    return r


def cade(file):
    import bpy
    from mathutils import Vector
    from mathutils.geometry import delaunay_2d_cdt
    from _comune import nuova_scena
    nuova_scena()
    scena = bpy.context.scene
    v, t, pelle, vesti = [], [], [], []
    for o in list(sedia()):
        if o.name.split(".")[0] in ("schienale", "sedile", "dorso", "bracciolo", "fianco", "bracciolo_cuscino", "telaio", "base", "colonna"):
            o.data.calc_loop_triangles()
            t += [tuple(i + len(v) for i in q.vertices) for q in o.data.loop_triangles]
            v += [tuple(q.co) for q in o.data.vertices]
        bpy.data.objects.remove(o)
    for c, p in corpi():
        q = abito(c)
        t += [tuple(int(i) + len(v) for i in k) for k in c.t[q]]
        v += [(x, z, y) for x, y, z in p]
        vesti.append(densi(p, c.t[q]))
        pelle.append(densi(p, c.t[~q]))
    me = bpy.data.meshes.new("sotto")
    me.from_pydata(v, [], t)
    sotto = bpy.data.objects.new("sotto", me)
    scena.collection.objects.link(sotto)
    r0 = collare(np.concatenate(pelle), np.concatenate(vesti))
    print("COLLO cm", (r0 * 100).round(1)[::8])

    # il telo steso, a triangoli sparsi: con una griglia le pieghe seguirebbero le righe
    giri = np.arange(SPICCHI) * math.tau / SPICCHI
    no = int(math.tau / PASSO)
    punti = [(r * math.sin(a), r * math.cos(a)) for a, r in zip(giri, r0)] + [(orlo(a) * math.sin(a), orlo(a) * math.cos(a)) for a in np.arange(no) * math.tau / no]
    caso = np.random.default_rng(3)
    for k, y in enumerate(np.arange(-1.3, 1.3, PASSO * 0.866)):
        for x in np.arange(-1.3, 1.3, PASSO):
            p, q = x + (k + 1) % 2 * PASSO / 2 + caso.normal(0, PASSO * 0.06), y + caso.normal(0, PASSO * 0.06)
            a, h = math.atan2(p, q), math.hypot(p, q)
            if np.interp(a % math.tau, np.r_[giri, math.tau], np.r_[r0, r0[0]]) + PASSO * 0.5 < h < orlo(a) - PASSO * 0.6:
                punti.append((p, q))
    lati = [(i, (i + 1) % SPICCHI) for i in range(SPICCHI)] + [(SPICCHI + i, SPICCHI + (i + 1) % no) for i in range(no)]
    steso, _, facce, *_ = delaunay_2d_cdt([Vector(p) for p in punti], lati, [], 0, 1e-6)
    facce = [f for f in facce if not all(i < SPICCHI for i in f)]
    steso = np.array([tuple(p) for p in steso])
    me = bpy.data.meshes.new("telo")
    me.from_pydata([(x, y + COLLO, 1.42) for x, y in steso], [], [tuple(f) for f in facce])
    telo = bpy.data.objects.new("telo", me)
    scena.collection.objects.link(telo)
    telo.shape_key_add(name="Basis")                # parte steso sopra le spalle; il collo scende al suo posto e tutto il resto cade
    s = telo.shape_key_add(name="giu")
    for i in range(SPICCHI):
        s.data[i].co = (steso[i][0], steso[i][1] + COLLO, piano(steso[i][1]))
    for k, f in ((0, 1), (1, 18)):
        s.value = k
        s.keyframe_insert("value", frame=f)
    telo.vertex_groups.new(name="fermi").add(list(range(SPICCHI)), 1, "REPLACE")
    sotto.modifiers.new("urto", "COLLISION")
    u = sotto.collision
    u.thickness_outer, u.thickness_inner, u.cloth_friction, u.use_culling = 0.008, 0.1, 5, False
    m = telo.modifiers.new("stoffa", "CLOTH")
    c, k = m.settings, m.collision_settings
    c.quality, c.mass, c.air_damping = 10, 0.3, 1.5
    c.tension_stiffness = c.compression_stiffness = 60
    c.shear_stiffness, c.bending_stiffness = 6, 0.04
    c.tension_damping = c.compression_damping = 5
    c.bending_damping = 0.2
    c.vertex_group_mass, c.pin_stiffness = "fermi", 5
    k.collision_quality, k.distance_min, k.use_self_collision, k.self_distance_min, k.self_friction = 4, 0.006, True, 0.005, 5
    m.point_cache.frame_start, m.point_cache.frame_end = 1, FOTOGRAMMI
    scena.frame_end = FOTOGRAMMI
    prima = co = None
    for f in range(1, FOTOGRAMMI + 1):
        scena.frame_set(f)
        if f % 25 == 0:
            e = telo.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
            co = np.empty(len(e.vertices) * 3, "f")
            e.vertices.foreach_get("co", co)
            co = co.reshape(-1, 3)
            print("CADE", f, "più basso", co[:, 2].min().round(3), "si muove di", "-" if prima is None else np.abs(co - prima).mean().round(4), flush=True)
            prima = co
    np.savez(file, co=co, steso=steso, facce=np.array([list(f) for f in facce]), r0=r0)


def cuci(file, cartella):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    import _comune
    from _comune import esporta_prop, materiale, nuova_scena, srgb
    d = np.load(file)
    co, steso, facce, r0 = d["co"].astype(float), d["steso"], d["facce"], d["r0"]
    lati = np.unique(np.sort(np.concatenate([facce[:, [0, 1]], facce[:, [1, 2]], facce[:, [2, 0]]]), 1), axis=0)
    bordo = np.zeros(len(co), bool)                # l'orlo si liscia solo lungo sé stesso, se no resta a dentini
    bordo[SPICCHI:SPICCHI + int(math.tau / PASSO)] = True
    for peso in (0.5, -0.2, 0.5, -0.2):                       # via il tremolio, senza stringere le pieghe
        somma, n = np.zeros_like(co), np.zeros(len(co))
        for a, b in (lati.T, lati.T[::-1]):
            q = ~bordo[a] | bordo[b]
            np.add.at(somma, a[q], co[b[q]])
            np.add.at(n, a[q], 1)
        co[SPICCHI:] += peso * (somma / n[:, None] - co)[SPICCHI:]
    nuova_scena()
    M = {"telo": materiale("mantella_telo", srgb(*PANNA)), "bordo": materiale("mantella_bordo", srgb(*BORDO)), "carta": materiale("mantella_carta", srgb(246, 246, 242))}
    M["telo"]["tex"] = "props/barbiere_mantella"

    def oggetto(nome, v, f, mat, uv=None):
        me = bpy.data.meshes.new(nome)
        me.from_pydata([tuple(map(float, p)) for p in v], [], [tuple(map(int, q)) for q in f])
        me.polygons.foreach_set("use_smooth", [True] * len(f))
        me.materials.append(mat)
        if uv is not None:
            u = me.uv_layers.new(name="uv")
            for l, q in zip(me.loops, u.data):
                q.uv = uv[l.vertex_index]
        o = bpy.data.objects.new(nome, me)
        _comune._collega(o)
        return o
    uv = steso / (2 * MEZZO) + 0.5
    telo = oggetto("telo", co, facce, M["telo"], uv)
    if sum(p.normal.z * p.area for p in telo.data.polygons) < 0:
        facce = facce[:, ::-1]
        bpy.data.objects.remove(telo)
        telo = oggetto("telo", co, facce, M["telo"], uv)

    # quanti triangoli di ogni vestito bucano il telo
    albero = BVHTree.FromPolygons([tuple(p) for p in co], [tuple(map(int, f)) for f in facce])
    for c, v in corpi():
        t = c.t[abito(c)]
        print("BUCHI", c.nome, len(albero.overlap(BVHTree.FromPolygons([tuple(p) for p in v[:, [0, 2, 1]]], [tuple(map(int, f)) for f in t]))))

    # le ombre fra le pieghe, col corpo sotto
    c, v = next(x for x in corpi() if x[0].nome == "uccio")
    sotto = [oggetto("sotto", v[:, [0, 2, 1]], c.t, M["carta"])] + list(sedia())
    s = bpy.context.scene
    s.render.engine, s.cycles.samples, s.render.bake.margin = "CYCLES", 48, 8
    s.world = s.world or bpy.data.worlds.new("w")
    s.world.light_settings.distance = 0.25
    im = bpy.data.images.new("ombre", 1024, 1024)
    prova = bpy.data.materials.new("ombre")
    prova.use_nodes = True
    n = prova.node_tree.nodes.new("ShaderNodeTexImage")
    n.image = im
    prova.node_tree.nodes.active = n
    telo.data.materials[0] = prova
    bpy.ops.object.select_all(action="DESELECT")
    telo.select_set(True)
    bpy.context.view_layer.objects.active = telo
    bpy.ops.object.bake(type="AO")
    im.filepath_raw, im.file_format = os.path.join(cartella, "ombre.png"), "PNG"
    im.save()
    telo.data.materials[0] = M["telo"]
    for o in sotto:
        bpy.data.objects.remove(o)

    # il rovescio, solo vicino all'orlo: due millimetri sotto, se no le due facce sfarfallano
    norm = np.array([tuple(q.normal) for q in telo.data.vertices])
    fuori = np.array([orlo(math.atan2(x, y)) - math.hypot(x, y) for x, y in steso])
    giu = facce[(fuori[facce] < 0.34).all(1)][:, ::-1]
    usati, giro = np.unique(giu, return_inverse=True)
    oggetto("rovescio", (co - norm * 0.002)[usati], giro.reshape(-1, 3), M["telo"], uv[usati])

    # il collarino cucito, e la striscia di carta che ci spunta da dentro
    a = np.arange(SPICCHI) * math.tau / SPICCHI

    def anello(nome, profilo, mat):
        p = []
        for fuori, alto in profilo:
            r = r0 + fuori
            z = r * np.cos(a)
            p.append(np.c_[r * np.sin(a), z + COLLO, piano(r0 * np.cos(a)) + alto])
        f = [(k * SPICCHI + i, k * SPICCHI + (i + 1) % SPICCHI, (k + 1) * SPICCHI + (i + 1) % SPICCHI, (k + 1) * SPICCHI + i) for k in range(len(profilo) - 1) for i in range(SPICCHI)]
        o = oggetto(nome, np.concatenate(p), [q[::-1] for q in f], mat)
        q = o.data.polygons[0]
        if (q.center - Vector((0, COLLO, q.center.z))).dot(q.normal) < 0:
            o.data.flip_normals()
    anello("collarino", [(0.006, -0.012), (0.0095, -0.006), (0.0075, 0.006), (0.005, 0.015), (0.002, 0.0175), (-0.001, 0.015), (-0.001, -0.012)], M["bordo"])
    anello("carta", [(0.0005, 0.010), (-0.001, 0.0225), (-0.002, 0.0225), (-0.003, 0.0)], M["carta"])
    esporta_prop("barbiere_mantella")


def tinge(cartella):
    """Cotone panna a righine bordò, l'orlo cucito, il ricamo sul petto; sopra, le ombre fra le pieghe."""
    from PIL import Image, ImageDraw, ImageFilter
    from radio_texture import S, USCITA, scrivi
    im = Image.new("RGB", (LATO, LATO), PANNA)
    d = ImageDraw.Draw(im)
    metro = LATO / (2 * MEZZO)
    chiaro = tuple(round(0.45 * a + 0.55 * b) for a, b in zip(BORDO, PANNA))
    for k in range(-20, 21):
        x = LATO / 2 + k * 0.058 * metro
        d.rectangle([x - 3.5, 0, x + 3.5, LATO], fill=chiaro)
        d.rectangle([x + 9, 0, x + 10.5, LATO], fill=chiaro)
    y, x = np.mgrid[0:LATO, 0:LATO]
    x, y = (x - LATO / 2) / metro, (LATO / 2 - y) / metro
    giri = np.linspace(-math.pi, math.pi, 1441)
    fascia = np.hypot(x, y) > np.interp(np.arctan2(x, y), giri, [orlo(a) for a in giri]) - 0.024
    im.paste(BORDO, mask=Image.fromarray((fascia * 255).astype(np.uint8)))
    dentro = [(LATO / 2 + metro * r * math.sin(a), LATO / 2 - metro * r * math.cos(a)) for a in np.linspace(0, math.tau, 721) for r in (orlo(a) - 0.032,)]
    for k in range(0, 720, 2):                     # la cucitura
        d.line(dentro[k:k + 2], fill=(190, 176, 152), width=2)
    # il ricamo: a sinistra di chi lo porta (x negative), visto da chi lo guarda
    w, h = 170, 92
    t = Image.new("RGB", (w * S, h * S), PANNA)
    q = ImageDraw.Draw(t)
    q.rectangle([2 * S, 2 * S, (w - 2) * S, (h - 2) * S], outline=BORDO, width=2 * S)
    scrivi(q, w / 2, 24, "SALONE", "Limelight.ttf", 19, BORDO, w - 40)
    scrivi(q, w / 2, 56, "Mesciu Rafeli", "Lobster-Regular.ttf", 31, BORDO, w - 20)
    t = t.resize((w, h), Image.LANCZOS).rotate(180)
    im.paste(t, (int(LATO / 2 - 0.115 * metro - w / 2), int(LATO / 2 - 0.30 * metro - h / 2)))
    trama = np.random.default_rng(5).normal(0, 1, (LATO, LATO))
    trama = (np.roll(trama, 1, 0) + trama + np.roll(trama, -1, 0)) * 1.1 + (np.roll(trama, 1, 1) + trama + np.roll(trama, -1, 1)) * 1.1
    ombre = Image.open(os.path.join(cartella, "ombre.png")).convert("L").filter(ImageFilter.GaussianBlur(1.5)).resize((LATO, LATO), Image.BICUBIC)
    o = np.asarray(ombre, float)[..., None] / 255
    o = 0.42 + 0.58 * np.clip(o / 0.92, 0, 1) ** np.array([0.9, 1.0, 1.1])      # le ombre della stoffa sono calde, mai nere
    c = (np.asarray(im, float) + trama[..., None]) * o
    Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(os.path.join(USCITA, "barbiere_mantella.png"), optimize=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    {"--cade": cade, "--cuci": cuci, "--tinge": tinge}[args[0]](*args[1:])
