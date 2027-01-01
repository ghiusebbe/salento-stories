"""
Interno della casa da comprare di Via Quarto (oggetto unico "casa_quarto_interno"): ci si entra a piedi dal portoncino (Missions/Casa.cs).
Due stanze in fila sotto due volte a crociera di conci, con l'arco in mezzo: davanti la cucina, dietro la camera da letto. Cementine
con la greca, maioliche, piatti col galletto, pomodori appesi. Posto inventato, nessuna marca vera.

Gli arredi sono di Poly Haven (CC0) e Sketchfab (CC-BY): Tools/sorgenti/casa_quarto/LEGGIMI.md.

Convenzioni (come tabacchi.py): origine al centro del pavimento, portoncino a -Y, letto verso +Y. In Unity (x, z, y).
Le posizioni di porta, letto, armadio e moka sono ripetute in Casa.cs, coi muri che fermano chi cammina: si cambiano insieme.

    python3 Tools/modelli/tabacchi_texture.py ; python3 Tools/modelli/casa_texture.py
    git lfs pull --include="Tools/ref_models/sketchfab/{letto_ferro,cucina_gas,frigo_fiori,radio_vecchia}/model.glb,Tools/ref_models/polyhaven/*"
    blender -b -t 4 --python Tools/modelli/casa_interno.py                    # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/casa_interno.py -- --piccole -v1   # solo la prima veduta, in fretta
    blender -b -t 4 --python Tools/modelli/casa_interno.py -- --specchio      # rifà casa_riflesso.png: la camera vista dall'armadio
"""
import math
import os
import random
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune  # noqa: E402
import luce_cotta as LC  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
import apri_stanze  # noqa: E402
from _comune import RADICE, _collega, box, cilindro, esporta_prop, materiale, nuova_scena, srgb  # noqa: E402
from casa_fogli import FOGLIO  # noqa: E402
from negozio import CARTELLA_TEX, T, palla, quadro, scatola, tondo, tornito  # noqa: E402

RIF = os.path.join(RADICE, "Tools", "ref_models")
X, Y = 2.7, 5.0                     # mezza larghezza e mezza lunghezza delle due stanze insieme
MURO = 0.4                          # spessore del muro con l'arco, a y = 0
ALTA, ALZA = 2.9, 1.0               # imposta delle volte, e quanto salgono
PORTA_X, PORTA_L = -0.6, 1.1        # il portoncino
FINESTRA = (0.75, 2.15, 0.95, 2.25)
ARCO_L, ARCO_Z = 2.5, 1.72          # larghezza dell'arco e altezza a cui comincia a curvare
LETTO = (0.55, 3.86)
ARMADIO = (-2.38, 1.9)
CUCINA_Y = -2.55                    # il centro dei fornelli
VESTITI = {"noce": 1.1, "noce_scuro": 1.1, "intonaco": 2.6, "intonaco_rosa": 2.6, "marmo": 1.3, "conci": 1.0, "crema": 1.1, "calce_cucina": 2.3, "calce_letto": 2.3, "zoccolo_cucina": 1.9, "zoccolo_letto": 1.9, "quadretti": 0.24}


def tavolozza():
    c = {"nero": (34, 30, 30), "grigio": (120, 122, 128), "acciaio": (176, 178, 182), "bianco": (246, 244, 238), "rosso": (176, 36, 32), "verde": (52, 88, 68), "ottone": (196, 152, 72),
         "cotto": (184, 104, 66), "cotto_scuro": (140, 74, 46), "crosta": (206, 138, 66), "giallo": (240, 196, 54), "arancio": (232, 128, 38), "lino": (236, 226, 204), "foglie": (64, 112, 52),
         "vino": (70, 18, 26), "paglia": (206, 170, 102), "vetro_scuro": (30, 48, 36), "aglio": (236, 228, 212), "azzurro": (96, 138, 170), "specchio": (186, 200, 206)}
    M = {k: materiale("casa_" + k, srgb(*v)) for k, v in c.items()}
    for k in ("noce", "intonaco", "conci", "marmo"):
        M[k] = N.tex("casa_t_" + k, "tab_" + k)
    for k, t, col in (("noce_scuro", "noce", (150, 138, 132)), ("intonaco_rosa", "intonaco", (255, 226, 214)), ("crema", "noce", (255, 255, 255))):  # noqa
        M[k] = N.tex("casa_t_" + k, "tab_" + t)
        M[k]["tinta"] = True                                          # la stessa texture, di un altro colore
        M[k].diffuse_color = (*srgb(*col)[:3], 1)
    for k, col in (("calce_cucina", (255, 241, 212)), ("calce_letto", (206, 224, 228)), ("zoccolo_cucina", (142, 164, 138)), ("zoccolo_letto", (98, 136, 156))):
        M[k] = N.tex("casa_t_" + k, "casa_calce")
        M[k]["tinta"] = True
        M[k].diffuse_color = (*srgb(*col)[:3], 1)
    for k in ("fregio", "cementine_cucina", "cementine_letto", "bordo", "maioliche", "quadretti", "tappeto", "foglio", "portoncino", "persiana", "riflesso"):
        M[k] = N.tex("casa_t_" + k, "casa_" + k)
    M["scatole"], M["tondi"] = N.tex("casa_t_scatole", "negozio_scatole"), N.tex("casa_t_tondi", "negozio_tondi")
    M["cartelli"] = N.tex("casa_t_cartelli", "negozio_cartelli")
    M["neon"] = materiale("neon_casa", srgb(255, 236, 196), emissione=srgb(255, 236, 196))
    M["strada"] = N.tex("neon_strada", "tab_strada")
    return M


def vesti(M):
    """Coordinate "a cubo" per legno, intonaco, pietra e stoffa; la vena del legno segue il pezzo, e ogni pezzo parte da un punto suo."""
    chi = {M[k].name: (k, m) for k, m in VESTITI.items()}
    caso = random.Random(5)
    for ob in bpy.context.scene.objects:
        if ob.type != "MESH" or not ob.data.materials or ob.data.materials[0].name not in chi or ob.get("vestito"):
            continue
        k, metri = chi[ob.data.materials[0].name]
        me = ob.data
        p = np.array([v.co for v in me.vertices])
        d = p.max(0) - p.min(0)
        legno = k.startswith("noce") or k == "crema"
        lungo = (2 if d[2] > 0.5 or d[2] == d.max() else int(np.argmax(d))) if legno else 2
        su, sv = (caso.random(), caso.random()) if legno or k == "marmo" else (0, 0)
        uv = (me.uv_layers.active or me.uv_layers.new()).data
        for f in me.polygons:
            ax = max(range(3), key=lambda i: abs(f.normal[i]))
            a, b = [i for i in range(3) if i != ax]
            if a == lungo:
                a, b = b, a
            for li in f.loop_indices:
                co = me.vertices[me.loops[li].vertex_index].co
                uv[li].uv = (co[a] / metri + su, co[b] / metri + sv)


def figura(M, nome, centro, l, verso, pende=0.0):
    """Una casella di casa_foglio.png, larga l."""
    x, y, w, h = FOGLIO[nome]
    e = 0.7
    return quadro("fig_" + nome, centro, l, l * h / w, M["foglio"], verso, ((x + e) / 512, 1 - (y + h - e) / 512, (x + w - e) / 512, 1 - (y + e) / 512), pende)


def incornicia(M, nome, centro, l, verso, cornice="noce_scuro", bordo=0.04):
    """La figura appesa al muro con la sua cornice."""
    _, _, w, h = FOGLIO[nome]
    a = l * h / w
    cx, cy, cz = centro
    dx, dy = {"-y": (0, -1), "+y": (0, 1), "+x": (1, 0), "-x": (-1, 0)}[verso]
    q = lambda larga, alta, s: ((s, larga, alta) if dx else (larga, s, alta))
    for s in (-1, 1):
        box("cornice", (cx + dx * 0.018, cy + dy * 0.018, cz + s * (a / 2 + bordo / 2) - bordo / 2), q(l + 2 * bordo, bordo, 0.036), M[cornice])
        box("cornice", (cx + dx * 0.018 + (0 if dx else s * (l / 2 + bordo / 2)), cy + dy * 0.018 + (s * (l / 2 + bordo / 2) if dx else 0), cz - a / 2), q(bordo, a, 0.036), M[cornice])
    figura(M, nome, (cx + dx * 0.02, cy + dy * 0.02, cz), l, verso)


def piatto(M, nome, centro, r, verso):
    """Un piatto di ceramica dipinto, appeso al muro: il disco con la sua figura e l'orlo che viene avanti."""
    x, y, w, h = FOGLIO[nome]
    u, v, k = (x + w / 2) / 512, 1 - (y + h / 2) / 512, (w / 2 - 1) / 512
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    n = 20
    anelli = [[bm.verts.new((q * r * math.cos(a * math.tau / n), q * r * math.sin(a * math.tau / n), z)) for a in range(n)] for q, z in ((0.62, 0.006), (0.7, 0.008), (1.0, 0.032))]
    gruppi = [(anelli[0], (0.62,) * n)]
    for a in range(len(anelli) - 1):
        for b in range(n):
            c = (b + 1) % n
            gruppi.append(((anelli[a][b], anelli[a + 1][b], anelli[a + 1][c], anelli[a][c]), None))
    for vs, _ in gruppi:
        f = bm.faces.new(vs)
        f.smooth = True
        for lo in f.loops:
            lo[lay].uv = (u + lo.vert.co.x / r * k, v + lo.vert.co.y / r * k)
    bm.normal_update()
    for f in bm.faces:
        if f.normal.z < 0:
            f.normal_flip()
    me = bpy.data.meshes.new("piatto")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["foglio"])
    ob = bpy.data.objects.new("piatto", me)
    _collega(ob)
    rz = {"-y": 0.0, "+x": math.pi / 2, "+y": math.pi, "-x": -math.pi / 2}[verso]
    me.transform(T(*centro, 0, 0, rz) @ Matrix.Rotation(math.pi / 2, 4, "X"))


ZOCCOLO, FASCIA = 1.0, 0.12                                          # le pareti a due colori: lo zoccolo dipinto e la fascia a stampino


def zoccolatura(M):
    """Taglia i muri a due altezze: sotto lo zoccolo dipinto, poi la fascia a stampino, sopra la calce chiara."""
    for ob in list(bpy.context.scene.objects):
        stanza = {M["intonaco"]: "cucina", M["intonaco_rosa"]: "letto"}.get(ob.data.materials[0] if ob.type == "MESH" else None)
        if not stanza or not ob.name.startswith(("parete", "spalla", "arco")):
            continue
        for basso, alto, mat in ((None, ZOCCOLO, "zoccolo_" + stanza), (ZOCCOLO, ZOCCOLO + FASCIA, "fregio"), (ZOCCOLO + FASCIA, None, "calce_" + stanza)):
            bm = bmesh.new()
            bm.from_mesh(ob.data)
            for q, sopra in ((basso, False), (alto, True)):
                if q is not None:
                    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, q), plane_no=(0, 0, 1), clear_outer=sopra, clear_inner=not sopra)
            if not bm.faces:
                bm.free()
                continue
            me = bpy.data.meshes.new(ob.name)
            if mat == "fregio":
                lay = bm.loops.layers.uv.verify()
                bm.normal_update()
                for f in bm.faces:
                    for lo in f.loops:
                        c = lo.vert.co
                        lo[lay].uv = ((c.y if abs(f.normal.x) > 0.5 else c.x) / 0.24, (0.5 if stanza == "cucina" else 0.0) + 0.008 + 0.484 * (c.z - ZOCCOLO) / FASCIA)
            bm.to_mesh(me)
            bm.free()
            me.materials.append(M[mat])
            _collega(bpy.data.objects.new(ob.name.split(".")[0], me))
        bpy.data.objects.remove(ob)


# ------------------------------------------------------------------ gli arredi scaricati

_modelli = {}


def arredo(pid, tris, lato, pos, alto=None, largo=None, rot=0.0, solo=None, tinte=None, gira=None, vernice=None, appeso=False):
    """
    Un modello scaricato (Poly Haven o Sketchfab), alleggerito a 'tris' triangoli, con le texture ridotte a 'lato' px, appoggiato in pos.
    solo: tiene gli oggetti col nome che contiene uno di questi pezzi; tinte: {materiale: colore} per quelli senza texture o da ricolorare.
    """
    chiave = (pid, solo)
    if chiave not in _modelli:
        gl = os.path.join(RIF, "sketchfab", pid, "model.glb")
        prima = set(bpy.context.scene.objects)
        bpy.ops.import_scene.gltf(filepath=gl if os.path.exists(gl) else os.path.join(RIF, "polyhaven", pid, "model.gltf"))
        nuovi = [o for o in bpy.context.scene.objects if o not in prima]
        bpy.context.view_layer.update()
        gruppi = {}
        for o in nuovi:
            if o.type == "MESH" and (not solo or any(s in o.name for s in solo)):
                me = o.data.copy()
                me.transform(o.matrix_world)
                bm = gruppi.setdefault(o.data.materials[0], bmesh.new())
                vetri = [i for i, m in enumerate(o.data.materials) if m.name.split(".")[0].lower().endswith("glass")]
                if vetri:                                             # i vetri no: in gioco sarebbero lastre opache
                    b = bmesh.new()
                    b.from_mesh(me)
                    bmesh.ops.delete(b, geom=[f for f in b.faces if f.material_index in vetri], context="FACES")
                    b.to_mesh(me)
                    b.free()
                bm.from_mesh(me)
        for o in nuovi:
            bpy.data.objects.remove(o, do_unlink=True)
        pezzi, totale = [], sum(sum(len(f.verts) - 2 for f in bm.faces) for bm in gruppi.values())
        for k, (mat, bm) in enumerate(gruppi.items()):
            nome = mat.name.split(".")[0] if mat.name.split(".")[0] != "Material" else mat.name
            bsdf = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"]
            nodo = bsdf.links[0].from_node if bsdf.links else None
            while nodo and nodo.type != "TEX_IMAGE":
                nodo = next((i.links[0].from_node for i in nodo.inputs if i.links and i.type == "RGBA"), None)
            if tinte and nome in tinte:
                m = materiale(f"casa_m_{pid}_{k}", srgb(*tinte[nome]))
            elif nodo:
                im = nodo.image.copy()
                im.scale(lato, lato)
                px = np.array(im.pixels[:]).reshape(-1, 4)
                px[:, 3] = 1
                if vernice:
                    px[:, :3] = np.clip(px[:, :3] * vernice, 0, 1)
                im.pixels = px.ravel()
                im.filepath_raw = os.path.join(CARTELLA_TEX, f"casa_{pid.lower()}_{k}.png")
                im.file_format = "PNG"
                im.save()
                m = N.tex(f"casa_m_{pid}_{k}", f"casa_{pid.lower()}_{k}")
            else:
                m = materiale(f"casa_m_{pid}_{k}", tuple(bsdf.default_value[:3]))
            me = bpy.data.meshes.new(pid)
            bm.to_mesh(me)
            bm.free()
            me.materials.clear()
            me.materials.append(m)
            ob = bpy.data.objects.new(pid, me)
            _collega(ob)
            if totale > tris:
                ob.modifiers.new("dec", "DECIMATE").ratio = tris / totale
                bpy.context.view_layer.update()
                me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
            bpy.data.objects.remove(ob)
            if gira:
                me.transform(gira)
            pezzi.append(me)
        _modelli[chiave] = pezzi
    p = np.array([v.co for me in _modelli[chiave] for v in me.vertices])
    mn, mx = p.min(0), p.max(0)
    k = alto / (mx[2] - mn[2]) if alto else largo / (mx[0] - mn[0]) if largo else 1.0
    posa = T(*pos, 0, 0, rot) @ Matrix.Scale(k, 4) @ Matrix.Translation((-(mn[0] + mx[0]) / 2, -(mn[1] + mx[1]) / 2, -mn[2]))
    if appeso:                                                        # pentole e padelle al chiodo, il fondo contro il muro e il manico in su; pos = il chiodo
        posa = T(*pos) @ Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))) @ Matrix.Scale(k, 4) @ Matrix.Translation((-(mn[0] + mx[0]) / 2, -mx[1], -mn[2]))
    fatti = []
    for me in _modelli[chiave]:
        me = me.copy()
        me.transform(posa)
        ob = bpy.data.objects.new(pid, me)
        _collega(ob)
        fatti.append(ob)
    print("ARREDO", pid, [round(float(v) * k, 2) for v in mx - mn])
    return fatti


# ------------------------------------------------------------------ i muri

def volta(M, cy, hx, hy):
    """Volta a crociera di conci col centro in (0, cy): le file di pietra parallele all'asse di ogni vela, le costole sulle diagonali."""
    n = 14
    t = [math.sin((i / n - 0.5) * math.pi) for i in range(n + 1)]
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()

    def z(u, v):
        return ALTA + ALZA * max(math.sqrt(max(0, 1 - u * u)), math.sqrt(max(0, 1 - v * v))) - 0.02
    arco = [0.0]
    for a, b in zip(t, t[1:]):
        arco.append(arco[-1] + math.hypot((b - a) * hx, ALZA * (math.sqrt(max(0, 1 - b * b)) - math.sqrt(max(0, 1 - a * a)))))
    punti = {(i, j): bm.verts.new((t[i] * (hx + 0.02), cy + t[j] * (hy + 0.02), z(t[i], t[j]))) for i in range(n + 1) for j in range(n + 1)}
    for i in range(n):
        for j in range(n):
            q = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
            pezzi = [q]
            if i == j:
                pezzi = [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]
            elif i + j == n - 1:
                pezzi = [[q[0], q[1], q[3]], [q[1], q[2], q[3]]]
            for pz in pezzi:
                f = bm.faces.new([punti[k] for k in pz])
                f.smooth = False
                cu, cv = (sum(t[k[a]] for k in pz) / len(pz) for a in (0, 1))
                for lo, k in zip(f.loops, pz):
                    lo[lay].uv = (t[k[1]] * hy, arco[k[0]]) if abs(cu) < abs(cv) else (t[k[0]] * hx, arco[k[1]])
    me = bpy.data.meshes.new("volta")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["conci"])
    ob = bpy.data.objects.new("volta", me)
    ob["vestito"] = True
    _collega(ob)
    for s in (-1, 1):
        pt = [Vector((a * (hx - 0.02), cy + s * a * (hy - 0.02), ALTA + ALZA * math.sqrt(max(0, 1 - a * a)) - 0.05)) for a in t]
        _comune.tubo("costola", pt, [0.055] * len(pt), M["conci"], 6)
    cilindro("chiave", (0, cy, ALTA + ALZA - 0.13), 0.2, 0.1, M["conci"], lati=16)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for k, l in enumerate((0.1, 0.16, 0.22)):
                box("peduccio", (sx * (hx - l / 2), cy + sy * (hy - l / 2), ALTA - 0.3 + k * 0.1), (l, l, 0.1), M["conci"])


def arco(M):
    """Il muro fra le due stanze: l'arco a tutto sesto di conci, con la ghiera che sporge un dito."""
    r, n, h = ARCO_L / 2, 18, MURO / 2
    giro = [(r * math.cos(math.pi * k / n), ARCO_Z + r * math.sin(math.pi * k / n)) for k in range(n + 1)]
    alto = ALTA + ALZA + 0.05
    for s in (-1, 1):                                                 # le due facce, a strisce verticali
        bm = bmesh.new()
        for a, b in zip(giro, giro[1:]):
            vs = [bm.verts.new(p) for p in ((a[0], s * h, a[1]), (a[0], s * h, alto), (b[0], s * h, alto), (b[0], s * h, b[1]))]
            bm.faces.new(vs if s < 0 else vs[::-1])
        me = bpy.data.meshes.new("arco")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(M["intonaco" if s < 0 else "intonaco_rosa"])
        _collega(bpy.data.objects.new("arco", me))
        box("spalla", (s * (X + r) / 2, -0.01, 0), (X - r, MURO - 0.02, alto), M["intonaco"])
        box("spalla_dietro", (s * (X + r) / 2, h - 0.01, 0), (X - r, 0.02, alto), M["intonaco_rosa"])
    bordo = [(r, 0.0)] + giro + [(-r, 0.0)]                           # l'intradosso e la ghiera
    for larga, fuori, dentro in ((MURO + 0.06, 0.0, 0.03), (MURO + 0.05, 0.2, 0.0)):
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new()
        corsa = 0.0

        def q(p, d):
            if p[1] <= ARCO_Z:
                return (p[0] + (d if p[0] > 0 else -d), p[1])
            a = math.atan2(p[1] - ARCO_Z, p[0])
            return ((r + d) * math.cos(a), ARCO_Z + (r + d) * math.sin(a))
        for a, b in zip(bordo, bordo[1:]):
            l = math.dist(a, b)
            if fuori == 0.0:
                a1, b1 = q(a, -dentro), q(b, -dentro)
                facce = [((a1, 1), (a1, -1), (b1, -1), (b1, 1))]
                uv = ((larga / 2, corsa), (-larga / 2, corsa), (-larga / 2, corsa + l), (larga / 2, corsa + l))
            else:
                a0, b0, a1, b1 = q(a, -0.03), q(b, -0.03), q(a, fuori), q(b, fuori)
                facce = [((a0, s), (a1, s), (b1, s), (b0, s))[::-s] for s in (1, -1)]
                uv = None
            for fc in facce:
                f = bm.faces.new([bm.verts.new((p[0], s * larga / 2, p[1])) for p, s in fc])
                for i, lo in enumerate(f.loops):
                    lo[lay].uv = uv[i] if uv else (0.25 * (i in (1, 2)) + 0.1, corsa + (l if i in (2, 3) else 0))
            corsa += l
        me = bpy.data.meshes.new("ghiera")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(M["conci"])
        ob = bpy.data.objects.new("ghiera", me)
        ob["vestito"] = True
        _collega(ob)


def pavimento(M, y0, y1, campo):
    """Il tappeto di cementine col bordo a greca attorno, come si usava: la fascia liscia resta contro i muri."""
    f = 0.2
    def piano(nome, x0, x1, a, b, mat, uv):
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new()
        g = bm.faces.new([bm.verts.new(p) for p in ((x0, a, 0), (x1, a, 0), (x1, b, 0), (x0, b, 0))])
        for lo in g.loops:
            lo[lay].uv = uv(lo.vert.co.x, lo.vert.co.y)
        me = bpy.data.meshes.new(nome)
        bm.to_mesh(me)
        bm.free()
        me.materials.append(mat)
        _collega(bpy.data.objects.new(nome, me))
    c = lambda x, y: (x / 0.4, y / 0.4)
    piano("campo", -X + 2 * f, X - 2 * f, y0 + 2 * f, y1 - 2 * f, M[campo], c)
    for a, b, alto in ((y0 + f, y0 + 2 * f, 1), (y1 - 2 * f, y1 - f, -1)):
        piano("greca", -X + f, X - f, a, b, M["bordo"], lambda x, y, a=a, b=b, s=alto: (x / 0.4, (y - a) / f if s > 0 else (b - y) / f))
    for a, b, lato in ((-X + f, -X + 2 * f, 1), (X - 2 * f, X - f, -1)):
        piano("greca", a, b, y0 + 2 * f, y1 - 2 * f, M["bordo"], lambda x, y, a=a, b=b, s=lato: (y / 0.4, (x - a) / f if s > 0 else (b - x) / f))
    for r in ((-X, X, y0, y0 + f), (-X, X, y1 - f, y1), (-X, -X + f, y0 + f, y1 - f), (X - f, X, y0 + f, y1 - f)):
        piano("fascia", *r, M[campo], c)


def guscio(M):
    h = MURO / 2
    pavimento(M, -Y, -h, "cementine_cucina")
    pavimento(M, h, Y, "cementine_letto")
    box("soglia", (0, 0, -0.1), (ARCO_L, MURO + 0.02, 0.104), M["marmo"])
    alto = ALTA + ALZA + 0.05
    for s in (-1, 1):
        box("parete_cucina", (s * (X + 0.1), -Y / 2, 0), (0.2, Y, alto), M["intonaco"])
        box("parete_camera", (s * (X + 0.1), Y / 2, 0), (0.2, Y, alto), M["intonaco_rosa"])
    box("parete_fondo", (0, Y + 0.1, 0), (2 * X, 0.2, alto), M["intonaco_rosa"])
    # davanti: il portoncino e la finestra
    a, b = PORTA_X - PORTA_L / 2, PORTA_X + PORTA_L / 2
    x0, x1, z0, z1 = FINESTRA
    for l, r, sotto, sopra in ((-X, a, 0, alto), (b, x0, 0, alto), (x1, X, 0, alto), (a, b, 2.62, alto), (x0, x1, 0, z0), (x0, x1, z1, alto)):
        box("parete_strada", ((l + r) / 2, -Y - 0.15, sotto), (r - l, 0.3, sopra - sotto), M["intonaco"])
    arco(M)
    volta(M, -(Y + h) / 2, X, (Y - h) / 2)
    volta(M, (Y + h) / 2, X, (Y - h) / 2)
    for y0, y1, m in ((-Y, -h, "noce_scuro"), (h, Y, "noce_scuro")):  # battiscopa di noce
        for s in (-1, 1):
            box("battiscopa", (s * (X - 0.01), (y0 + y1) / 2, 0), (0.02, y1 - y0, 0.11), M[m])
    box("battiscopa", (0, Y - 0.01, 0), (2 * X, 0.02, 0.11), M["noce_scuro"])
    for l, r in ((-X, a - 0.1), (b + 0.1, X)):
        box("battiscopa", ((l + r) / 2, -Y + 0.01, 0), (r - l, 0.02, 0.11), M["noce_scuro"])
    # il portoncino: due ante verdi, il sopraluce, la mostra di pietra
    for s in (-1, 1):
        quadro("anta", (PORTA_X + s * PORTA_L / 4, -Y - 0.02, 1.1), PORTA_L / 2, 2.2, M["portoncino"], "+y")
        box("mostra", (PORTA_X + s * (PORTA_L / 2 + 0.05), -Y + 0.01, 0), (0.12, 0.06, 2.72), M["conci"])
    box("battuta", (PORTA_X, -Y - 0.01, 0), (0.05, 0.03, 2.2), M["verde"])
    box("traverso", (PORTA_X, -Y - 0.03, 2.2), (PORTA_L, 0.08, 0.06), M["verde"])
    quadro("sopraluce", (PORTA_X, -Y - 0.06, 2.44), PORTA_L, 0.36, M["strada"], "+y", (0.42, 0.72, 0.6, 0.98))
    for k in range(1, 4):
        box("ferro", (PORTA_X - PORTA_L / 2 + k * PORTA_L / 4, -Y - 0.04, 2.26), (0.018, 0.018, 0.36), M["nero"])
    box("mostra", (PORTA_X, -Y + 0.01, 2.62), (PORTA_L + 0.22, 0.06, 0.12), M["conci"])
    palla("pomello", (PORTA_X + 0.09, -Y + 0.03, 1.02), 0.032, M["ottone"], 1, 10, 5)
    box("serratura", (PORTA_X + 0.09, -Y - 0.012, 0.86), (0.05, 0.016, 0.1), M["ottone"])
    box("catenaccio", (PORTA_X - 0.02, -Y, 1.35), (0.24, 0.02, 0.03), M["nero"])
    # la finestra sulla via, coi vetri, lo scuro aperto e la tenda
    xc, zc = (x0 + x1) / 2, (z0 + z1) / 2
    quadro("strada", (xc, -Y - 0.24, zc), x1 - x0, z1 - z0, M["strada"], "+y", (0.05, 0.3, 0.4, 0.92))
    for s in (-1, 1):
        box("montante", (xc + s * ((x1 - x0) / 2 - 0.03), -Y - 0.18, z0), (0.06, 0.06, z1 - z0), M["verde"])
        box("imbotte", (xc + s * ((x1 - x0) / 2 + 0.05), -Y + 0.01, z0 - 0.06), (0.1, 0.05, z1 - z0 + 0.16), M["conci"])
    for x, w in ((xc, 0.08), (xc - 0.33, 0.025), (xc + 0.33, 0.025)):
        box("montante", (x, -Y - 0.18, z0), (w, 0.05, z1 - z0), M["verde"])
    for z, w in ((z0, 0.07), (z1 - 0.07, 0.07), (zc + 0.18, 0.025)):
        box("traversa", (xc, -Y - 0.18, z), (x1 - x0, 0.05, w), M["verde"])
    box("imbotte", (xc, -Y + 0.01, z1), (x1 - x0 + 0.2, 0.05, 0.1), M["conci"])
    box("davanzale", (xc, -Y - 0.06, z0 - 0.05), (x1 - x0 + 0.24, 0.34, 0.05), M["marmo"])
    tende(M, xc, -Y + 0.1, x1 - x0 + 0.5, 2.5, 1.0, "quadretti")


def tende(M, xc, y, larga, alto, lunga, mat):
    """Due tende raccolte ai lati, a onde, appese al bastone (lungo x)."""
    cilindro("bastone", (0, 0, 0), 0.014, larga + 0.2, M["ottone"], lati=8).data.transform(T(xc - larga / 2 - 0.1, y, alto, 0, math.pi / 2, 0))
    for s in (-1, 1):
        palla("pomolo", (xc + s * (larga / 2 + 0.12), y, alto), 0.03, M["ottone"], 1, 8, 5)
        n, w = 22, 0.36
        bm = bmesh.new()
        righe = []
        for z, k in ((alto + 0.01, 1.0), (alto - lunga * 0.45, 0.86), (alto - lunga * 0.75, 0.94), (alto - lunga, 1.0)):
            righe.append([bm.verts.new((xc + s * (larga / 2 - w * k * i / n), y + 0.028 * math.sin(i * 1.7) * (0.7 + 0.5 * (alto - z)), z)) for i in range(n + 1)])
        for a, b in zip(righe, righe[1:]):
            for i in range(n):
                f = bm.faces.new((a[i], a[i + 1], b[i + 1], b[i])[::s])
                f.smooth = True
        me = bpy.data.meshes.new("tenda")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(M[mat])
        _collega(bpy.data.objects.new("tenda", me))


# ------------------------------------------------------------------ la cucina

def mobile(M, y0, y1, sportelli, tenda=False):
    """Base di cucina lungo la parete sinistra, da y0 a y1: fianchi crema, piano di marmo, sportelli di noce o la tendina a quadretti."""
    p = 0.56
    yc, l = (y0 + y1) / 2, y1 - y0
    x = -X + p / 2
    box("zoccolo", (x - 0.03, yc, 0), (p - 0.06, l, 0.1), M["noce_scuro"])
    box("corpo", (x, yc, 0.1), (p - 0.02, l, 0.76), M["noce"])
    box("piano", (x + 0.015, yc, 0.86), (p + 0.03, l, 0.045), M["marmo"])
    f = -X + p - 0.01
    if tenda:
        cilindro("filo_tenda", (0, 0, 0), 0.006, l - 0.06, M["ottone"], lati=6).data.transform(T(f + 0.03, y0 + 0.03, 0.8, -math.pi / 2))
        n = 30
        bm = bmesh.new()
        righe = [[bm.verts.new((f + 0.03 + 0.014 * math.sin(i * 1.9), y0 + 0.04 + (l - 0.08) * i / n, z)) for i in range(n + 1)] for z in (0.815, 0.12)]
        for i in range(n):
            bm.faces.new((righe[0][i], righe[1][i], righe[1][i + 1], righe[0][i + 1])).smooth = True
        me = bpy.data.meshes.new("tendina")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(M["quadretti"])
        _collega(bpy.data.objects.new("tendina", me))
        return
    w = l / sportelli
    for k in range(sportelli):
        y = y0 + (k + 0.5) * w
        box("cassetto", (f + 0.012, y, 0.69), (0.024, w - 0.03, 0.14), M["noce_scuro"])
        box("cassetto_riquadro", (f + 0.026, y, 0.715), (0.01, w - 0.11, 0.09), M["noce"])
        palla("pomello", (f + 0.045, y, 0.76), 0.016, M["ottone"], 1, 8, 4)
        box("sportello", (f + 0.012, y, 0.13), (0.024, w - 0.03, 0.53), M["noce_scuro"])
        box("sportello_riquadro", (f + 0.026, y, 0.2), (0.01, w - 0.15, 0.39), M["noce"])
        palla("pomello", (f + 0.045, y + (w / 2 - 0.06) * (1 if k % 2 == 0 else -1), 0.42), 0.016, M["ottone"], 1, 8, 4)


def mensola(M, y0, y1, z, fondo=0.22):
    box("mensola", (-X + fondo / 2, (y0 + y1) / 2, z), (fondo, y1 - y0, 0.035), M["noce"])
    for y in (y0 + 0.12, y1 - 0.12):
        box("staffa", (-X + 0.07, y, z - 0.13), (0.14, 0.03, 0.13), M["noce_scuro"])


def moka(M, x, y, z, s=1.0, rz=0.0):
    """La caffettiera: otto facce, la vita stretta, manico e pomello neri."""
    g = T(x, y, z, 0, 0, rz) @ Matrix.Scale(s, 4)
    tornito("moka", [(0.048, 0), (0.05, 0.01), (0.036, 0.082), (0.036, 0.09), (0.05, 0.168), (0.052, 0.172), (0.03, 0.186), (0.008, 0.192)], M["acciaio"], g, 8).data.polygons.foreach_set("use_smooth", [False] * 58)
    box("moka_manico", (0.084, 0, 0.1), (0.014, 0.018, 0.07), M["nero"]).data.transform(g)
    box("moka_manico", (0.068, 0, 0.158), (0.046, 0.018, 0.014), M["nero"]).data.transform(g)
    box("moka_becco", (-0.053, 0, 0.145), (0.02, 0.02, 0.022), M["acciaio"]).data.transform(g)
    palla("moka_pomello", (0, 0, 0.2), 0.01, M["nero"], 1, 8, 4).data.transform(g)


def pomodori(M, x, y, z, quanti, r, fila=0.052):
    """La 'penda' di pomodorini appesi: un grappolo lungo e fitto attorno allo spago, con qualche foglia."""
    _comune.tubo("spago", [(x, y, z), (x, y, z - quanti * fila / 3.4)], [0.005, 0.005], M["paglia"], 5)
    for k in range(quanti):
        a = k * 2.4
        palla("pomodoro", (x + 0.036 * math.cos(a), y + 0.036 * math.sin(a), z - 0.06 - k * fila / 3.4), 0.026 + 0.006 * r.random(), M["rosso" if r.random() < 0.85 else "arancio"], 0.9, 6, 4)


def cucina(M, r):
    f0, f1 = CUCINA_Y - 0.31, CUCINA_Y + 0.31
    x = -X
    quadro("maioliche", (x + 0.008, (-3.72 - 1.3) / 2, 1.27), 2.42, 0.74, M["maioliche"], "+x", (0, 0, 2.42 / 0.6, 0.74 / 0.6))
    box("maioliche_orlo", (x + 0.01, (-3.72 - 1.3) / 2, 1.64), (0.02, 2.42, 0.025), M["noce_scuro"])
    arredo("frigo_fiori", 2600, 256, (x + 0.34, -4.12, 0), alto=1.62, rot=0.0, solo=("refrigerator", "handle", "magnets", "list"))
    mobile(M, -3.72, f0, 2, tenda=True)
    mobile(M, f1, -1.3, 2)
    arredo("cucina_gas", 3600, 256, (x + 0.33, CUCINA_Y, 0), largo=None, alto=1.12, rot=math.pi / 2)
    # l'acquaio di pietra leccese, col rubinetto d'ottone e lo scolapiatti
    ya = -3.3
    for s in (-1, 1):
        box("vasca", (x + 0.29, ya + s * 0.26, 0.86), (0.48, 0.06, 0.13), M["conci"])
        box("vasca", (x + 0.29 + s * 0.21, ya, 0.86), (0.06, 0.58, 0.13), M["conci"])
    box("vasca_fondo", (x + 0.29, ya, 0.9), (0.4, 0.5, 0.012), M["grigio"])
    _comune.tubo("rubinetto", [(x + 0.02, ya, 1.16), (x + 0.1, ya, 1.18), (x + 0.2, ya, 1.17), (x + 0.24, ya, 1.1)], [0.016, 0.014, 0.013, 0.014], M["ottone"], 8)
    for s in (-1, 1):
        tornito("manopola", [(0.012, 0), (0.012, 0.05), (0.03, 0.052), (0.03, 0.066), (0.008, 0.07)], M["ottone"], T(x + 0.01, ya + s * 0.09, 1.16, 0, math.pi / 2, 0), 8)
    # sulla cucina: la moka che va, e la pentola del sugo
    moka(M, x + 0.24, CUCINA_Y - 0.13, 0.9, 1.05, 2.4)
    tornito("pentola", [(0.1, 0), (0.105, 0.012), (0.105, 0.12), (0.112, 0.124), (0.1, 0.13), (0.06, 0.15), (0.012, 0.156)], M["rosso"], T(x + 0.42, CUCINA_Y + 0.14, 0.9), 18)
    palla("pentola_pomello", (x + 0.42, CUCINA_Y + 0.14, 1.067), 0.014, M["nero"], 1, 8, 4)
    for s in (-1, 1):
        box("pentola_manico", (x + 0.42, CUCINA_Y + 0.14 + s * 0.122, 0.985), (0.05, 0.03, 0.014), M["nero"])
    # la cappa in muratura, col bordo di legno dove stanno i piatti
    bm = bmesh.new()
    q = [(0.0, -0.5, 1.72), (0.62, -0.5, 1.72), (0.62, 0.5, 1.72), (0.0, 0.5, 1.72), (0.0, -0.22, 2.9), (0.26, -0.22, 2.9), (0.26, 0.22, 2.9), (0.0, 0.22, 2.9)]
    vs = [bm.verts.new((x + a, CUCINA_Y + b, c)) for a, b, c in q]
    for g in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 2, 1, 0)):
        bm.faces.new([vs[k] for k in g])
    me = bpy.data.meshes.new("cappa")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["intonaco"])
    _collega(bpy.data.objects.new("cappa", me))
    box("cappa_trave", (x + 0.33, CUCINA_Y, 1.64), (0.68, 1.08, 0.1), M["noce_scuro"])
    piatto(M, "galletto", (x + 0.56, CUCINA_Y, 2.02), 0.17, "+x")
    # i piatti di ceramica al muro, le mensole coi barattoli
    for y, z, n, ra in ((-3.62, 2.3, "fiorato", 0.14), (-3.3, 2.46, "galletto", 0.17), (-1.95, 2.42, "galletto", 0.15), (-1.55, 2.3, "fiorato", 0.14)):
        piatto(M, n, (x + 0.006, y, z), ra, "+x")
    mensola(M, -3.78, -3.1, 1.86)
    mensola(M, -2.02, -1.3, 1.86)
    for k in range(4):                                                # sale, zucchero, caffè, farina
        x0, y0, w, h = FOGLIO["barattoli"]
        u = ((x0 + w / 4 * k + 0.5) / 512, 1 - (y0 + h - 0.5) / 512, (w / 4 - 1) / 512 * 2, (h - 1) / 512)
        y, ra = -1.9 + 0.165 * k, 0.066
        tornito("barattolo", [(ra, 0), (ra, 0.16)], M["foglio"], T(x + 0.12, y, 1.895, 0, 0, -math.pi / 2), 16, (u[0], u[1], u[2], u[3]))
        tornito("coperchio", [(ra + 0.004, 0), (ra + 0.004, 0.02), (0.02, 0.035), (0.012, 0.05)], M["noce"], T(x + 0.12, y, 2.055), 14)
    for k, (n, ra, a) in enumerate((("pelati", 0.045, 0.12), ("olio", 0.04, 0.24), ("marmellata", 0.04, 0.1), ("lampascioni", 0.042, 0.12), ("pelati", 0.045, 0.12))):
        tondo(M, n, (x + 0.11, -3.68 + 0.13 * k, 1.895), ra, a, 10)
    for k, (n, a) in enumerate((("orecchiette", 0.22), ("sagne", 0.2), ("caffe", 0.16))):
        scatola(M, n, (x + 0.13, -2.12 + 0.17 * k, 0.905), (0.07, 0.14, a), "+x")
    # sul piano: il pane, il tagliere, la ceramica coi mestoli
    box("tagliere", (x + 0.3, -1.66, 0.905), (0.28, 0.4, 0.022), M["noce"])
    palla("pane", (x + 0.3, -1.68, 0.975), 0.13, M["crosta"], 0.48, 16, 8)
    tornito("vaso_mestoli", [(0.05, 0), (0.066, 0.06), (0.05, 0.15), (0.056, 0.16)], M["cotto"], T(x + 0.14, -1.42, 0.905), 14)
    for k in range(5):
        a = k * 1.3
        _comune.tubo("mestolo", [(x + 0.14 + 0.02 * math.cos(a), -1.42 + 0.02 * math.sin(a), 0.95), (x + 0.14 + 0.06 * math.cos(a), -1.42 + 0.06 * math.sin(a), 1.25 + 0.03 * (k % 3))], [0.007, 0.01], M["paglia" if k % 2 else "noce"], 5)
    # pomodori e aglio appesi alla trave della cappa
    for k, dy in enumerate((-0.47, 0.4, 0.5)):
        pomodori(M, x + 0.64, CUCINA_Y + dy, 1.66, 20 + 4 * k, r)
    for k in range(9):
        palla("aglio", (x + 0.665 + 0.012 * (k % 2), CUCINA_Y - 0.33 + 0.02 * (k % 2), 1.6 - 0.045 * k), 0.026, M["aglio"], 0.85, 7, 5)


def tavola(M, r):
    cx, cy = 1.35, -3.45
    hx, hy = 0.42, 0.68
    box("tavolo", (cx, cy, 0.72), (2 * hx, 2 * hy, 0.035), M["noce"])
    box("tavolo_fascia", (cx, cy, 0.63), (2 * hx - 0.12, 2 * hy - 0.12, 0.09), M["noce_scuro"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            tornito("gamba", [(0.022, 0), (0.03, 0.06), (0.024, 0.12), (0.036, 0.42), (0.03, 0.5), (0.04, 0.52), (0.04, 0.68)], M["noce_scuro"], T(cx + sx * (hx - 0.08), cy + sy * (hy - 0.08), 0), 10)
    # la tovaglia: il piano e i lembi che scendono, un po' mossi
    bm = bmesh.new()
    n, giu = 14, 0.2
    for a, b, lungo in (((-1, -1), (1, -1), hx), ((1, -1), (1, 1), hy), ((1, 1), (-1, 1), hx), ((-1, 1), (-1, -1), hy)):
        m = int(n * lungo / hy)
        pa, pb = Vector((a[0] * hx, a[1] * hy, 0)), Vector((b[0] * hx, b[1] * hy, 0))
        nor = (pb - pa).normalized().cross(Vector((0, 0, 1)))
        su = [bm.verts.new(Vector((cx, cy, 0.759)) + pa.lerp(pb, i / m) + nor * 0.006) for i in range(m + 1)]
        gi = [bm.verts.new(Vector((cx, cy, 0.759 - giu)) + pa.lerp(pb, i / m) + nor * (0.022 + 0.014 * math.sin(i * 2.2))) for i in range(m + 1)]
        for i in range(m):
            bm.faces.new((su[i], gi[i], gi[i + 1], su[i + 1])).smooth = True
    bm.faces.new([bm.verts.new((cx + a * (hx + 0.006), cy + b * (hy + 0.006), 0.759)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    me = bpy.data.meshes.new("tovaglia")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["quadretti"])
    _collega(bpy.data.objects.new("tovaglia", me))
    z = 0.76
    for x, y, a in ((1.98, -3.15, -math.pi / 2), (1.98, -3.75, -math.pi / 2), (0.74, -3.45, math.pi / 2 + 0.3)):
        arredo("painted_wooden_chair_02", 700, 256, (x, y, 0), alto=0.94, rot=a)
    # quello che è rimasto in tavola: fiasco, bicchieri, frutta, giornale, tazzina
    tornito("fruttiera", [(0.05, 0), (0.055, 0.02), (0.15, 0.07), (0.158, 0.085), (0.145, 0.08)], M["cotto"], T(cx + 0.02, cy + 0.1, z), 18)
    for k, (a, m) in enumerate(((0, "arancio"), (1.3, "giallo"), (2.6, "arancio"), (3.8, "rosso"), (5.1, "giallo"))):
        palla("frutto", (cx + 0.02 + 0.075 * math.cos(a), cy + 0.1 + 0.075 * math.sin(a), z + 0.09), 0.042, M[m], 0.95, 10, 6)
    palla("frutto", (cx + 0.02, cy + 0.1, z + 0.145), 0.042, M["arancio"], 0.95, 10, 6)
    tornito("fiasco", [(0.05, 0), (0.078, 0.03), (0.082, 0.1), (0.06, 0.15)], M["paglia"], T(cx - 0.18, cy + 0.34, z), 12)
    tornito("fiasco_vetro", [(0.06, 0.15), (0.028, 0.2), (0.016, 0.25), (0.016, 0.31), (0.019, 0.312), (0.019, 0.325)], M["vetro_scuro"], T(cx - 0.18, cy + 0.34, z), 12)
    for x, y in ((cx + 0.2, cy + 0.34), (cx - 0.24, cy + 0.1)):
        tornito("bicchiere", [(0.026, 0.0), (0.032, 0.05), (0.001, 0.051)], M["vino"], T(x, y, z), 10)
        tornito("bicchiere_orlo", [(0.032, 0.05), (0.036, 0.085), (0.033, 0.085), (0.03, 0.052)], M["specchio"], T(x, y, z), 10)
    g = figura(M, "giornale", (0, 0, 0), 0.38, "-y")
    g.data.transform(T(cx - 0.02, cy - 0.34, z + 0.004, 0, 0, 1.25) @ Matrix.Rotation(-math.pi / 2, 4, "X"))
    TB.tazzina(M, cx + 0.24, cy - 0.16, z)
    lampada(M, cx, cy, 1.72, ALTA + 0.45)


def lampada(M, x, y, z, cima):
    """Lampada a saliscendi di ceramica bianca, col bordo blu."""
    box("filo", (x, y, z + 0.16), (0.012, 0.012, cima - z - 0.16), M["nero"])
    tornito("lampada", [(0.205, 0.0), (0.2, 0.015), (0.07, 0.11), (0.05, 0.16), (0.025, 0.2)], M["verde"], T(x, y, z), 20)
    tornito("lampada_dentro", [(0.002, 0.1), (0.196, 0.004)], M["bianco"], T(x, y, z - 0.004), 20)
    palla("lampadina", (x, y, z + 0.015), 0.05, M["neon"], 1.0, 10, 6)


def salotto(M, r):
    # il divano sotto il quadro del mare
    arredo("Sofa_01", 2600, 256, (X - 0.36, -1.4, 0), rot=-math.pi / 2, vernice=(0.62, 0.86, 0.72))
    arredo("throw_pillows_01", 700, 256, (X - 0.34, -0.98, 0.44), largo=0.62, rot=-math.pi / 2 - 0.2)
    arredo("CoffeeTable_01", 1500, 256, (1.4, -1.4, 0), largo=1.0, rot=-math.pi / 2)
    tornito("centrino", [(0.16, 0), (0.16, 0.003)], M["lino"], T(1.4, -1.55, 0.346), 18)
    arredo("jug_01", 1500, 128, (1.4, -1.55, 0.349), alto=0.2, rot=0.6)
    # la piattaia azzurra contro il muro, coi piatti dentro; i rami di cucina appesi sopra il televisore
    arredo("painted_wooden_cabinet_02", 1300, 256, (X - 0.2, -2.56, 0), alto=1.95, rot=-math.pi / 2)
    for z, righe in ((1.0, (("fiorato", 0.1), ("galletto", 0.1))), (1.28, (("galletto", 0.1), ("fiorato", 0.1))), (1.55, (("fiorato", 0.09), ("galletto", 0.09)))):
        for k, (n, ra) in enumerate(righe):
            piatto(M, n, (X - 0.1, -2.44 - 0.23 * k, z + ra + 0.01), ra, "-x")
    box("rastrelliera", (-X + 0.02, -0.72, 1.86), (0.04, 0.86, 0.07), M["noce"])
    for k, (pid, l) in enumerate((("brass_pan_01", 0.2), ("brass_pot_02", 0.27), ("brass_pan_01", 0.16))):
        y = -1.0 + 0.29 * k
        _comune.tubo("gancio", [(-X + 0.04, y, 1.9), (-X + 0.07, y, 1.88), (-X + 0.07, y, 1.82)], [0.006, 0.006, 0.006], M["nero"], 5)
        arredo(pid, 500, 128, (-X + 0.02, y, 1.83), largo=l, appeso=True)
    incornicia(M, "mare", (X, -1.4, 1.72), 1.0, "-x", "ottone", 0.05)
    incornicia(M, "sposi", (X, -3.2, 1.78), 0.24, "-x")
    incornicia(M, "classe", (X, -3.7, 1.74), 0.34, "-x")
    incornicia(M, "barca", (X, -0.52, 1.7), 0.28, "-x", "verde")
    # il televisore sul comodino, nell'angolo, col centrino
    arredo("painted_wooden_nightstand", 470, 256, (-2.32, -0.62, 0), alto=0.62, rot=math.pi / 2 - 0.25)
    arredo("Television_01", 1900, 256, (-2.34, -0.62, 0.632), largo=0.52, rot=math.pi / 2 - 0.25)
    tornito("centrino", [(0.3, 0), (0.3, 0.004)], M["lino"], T(-2.32, -0.62, 0.622), 20)
    incornicia(M, "pesci", (-1.9, -MURO / 2, 1.7), 0.34, "-y", "azzurro")
    # il capasone in un angolo, e le chiavi accanto alla porta
    tornito("capasone", [(0.15, 0), (0.22, 0.14), (0.27, 0.36), (0.25, 0.56), (0.14, 0.7), (0.12, 0.74), (0.155, 0.78), (0.15, 0.8), (0.11, 0.78)], M["cotto"], T(1.62, -0.52, 0), 20)
    for s in (-1, 1):
        _comune.tubo("ansa", [(1.62 + s * 0.14, -0.52, 0.72), (1.62 + s * 0.24, -0.52, 0.7), (1.62 + s * 0.255, -0.52, 0.55)], [0.018, 0.02, 0.018], M["cotto_scuro"], 7)
    for k in range(13):                                               # grano secco
        a, d = k * 2.4, 0.03 + 0.02 * (k % 4)
        cima = (1.62 + d * 4.2 * math.cos(a), -0.52 + d * 2.6 * math.sin(a), 1.25 + 0.05 * (k % 5))
        _comune.tubo("grano", [(1.62 + d * math.cos(a), -0.52 + d * math.sin(a), 0.78), cima], [0.004, 0.004], M["paglia"], 4)
        tornito("spiga", [(0.004, 0), (0.014, 0.03), (0.01, 0.09), (0.002, 0.12)], M["paglia"], T(*cima, 0.5 * math.sin(a) * -0.5, 0.5 * math.cos(a) * 0.5, 0), 6)
    N.cartello(M, "orologio", (0.02 + 0.3, -Y + 0.04, 2.4), 0.3, "+y", 0, 0.03)
    figura(M, "calendario", (0.38, -Y + 0.012, 1.62), 0.26, "+y")
    box("attaccapanni", (-1.9, -Y + 0.015, 1.72), (0.9, 0.03, 0.09), M["noce"])
    for k in range(4):
        _comune.tubo("gancio", [(-2.2 + 0.2 * k, -Y + 0.03, 1.76), (-2.2 + 0.2 * k, -Y + 0.09, 1.75), (-2.2 + 0.2 * k, -Y + 0.1, 1.79)], [0.007, 0.007, 0.009], M["ottone"], 6)
    tornito("coppola", [(0.135, 0), (0.14, 0.02), (0.12, 0.05), (0.05, 0.066), (0.002, 0.068)], M["grigio"], T(-2.2, -Y + 0.1, 1.72, -1.25, 0, 0), 14)
    tornito("cesto", [(0.13, 0), (0.17, 0.26), (0.18, 0.27), (0.165, 0.26), (0.14, 0.05)], M["paglia"], T(-1.62, -Y + 0.24, 0), 14)
    for k in range(3):
        _comune.tubo("ombrello", [(-1.62 + 0.03 * k, -Y + 0.24, 0.05), (-1.56 + 0.07 * k, -Y + 0.16 + 0.04 * k, 0.82)], [0.03, 0.012], M[("verde", "nero", "rosso")[k]], 7)
    # sul davanzale il basilico e una grassa
    for x in (1.05, 1.28):
        cilindro("vasetto", (x, -Y - 0.02, 0.95), 0.05, 0.1, M["cotto"], 12, 0.065)
        for k in range(12):
            a, d = k * 2.4, 0.05 * (k % 4) / 3
            palla("basilico", (x + d * math.cos(a), -Y - 0.02 + d * math.sin(a), 1.08 + 0.022 * (k % 4)), 0.034, M["foglie"], 0.8, 6, 4)
    arredo("potted_plant_04", 1500, 128, (1.85, -Y + 0.0, 0.95), alto=0.26)


# ------------------------------------------------------------------ la camera

def armadio(M):
    """Armadio di noce a tre ante, quella di mezzo con lo specchio; sopra le valigie."""
    x, yc = ARMADIO
    p, l, h = 0.58, 1.9, 2.1
    f = x + p / 2
    box("armadio", (x, yc, 0.08), (p, l, h - 0.08), M["noce"])
    for s in (-1, 1):
        box("piede", (f - 0.06, yc + s * (l / 2 - 0.06), 0), (0.08, 0.1, 0.08), M["noce_scuro"])
    box("zoccolo", (x + 0.012, yc, 0.08), (p + 0.03, l + 0.03, 0.12), M["noce_scuro"])
    for k, (d, a) in enumerate(((0.03, 0.05), (0.07, 0.04), (0.1, 0.035))):
        box("cornicione", (x + d / 2, yc, h + sum((0.05, 0.04)[:k])), (p + d, l + 2 * d, a), M["noce_scuro"])
    w = l / 3
    for k in range(3):
        y = yc + (k - 1) * w
        for s in (-1, 1):
            box("montante", (f + 0.012, y + s * (w / 2 - 0.04), 0.22), (0.024, 0.07, h - 0.24), M["noce_scuro"])
        for z, a in ((0.22, 0.09), (h - 0.1, 0.08)) + (((1.0, 0.07),) if k != 1 else ()):
            box("traversa", (f + 0.012, y, z), (0.024, w - 0.1, a), M["noce_scuro"])
        if k == 1:
            quadro("specchio", (f + 0.008, y, 0.3 + (h - 0.4) / 2), w - 0.1, h - 0.4, M["riflesso"], "+x")
        else:
            for z, a in ((0.34, 0.63), (1.1, 0.87)):
                box("specchiatura", (f + 0.008, y, z), (0.016, w - 0.2, a), M["noce"])
            palla("pomello", (f + 0.04, y + (w / 2 - 0.04) * (1 if k == 0 else -1), 1.05), 0.02, M["ottone"], 1, 10, 5)
    arredo("vintage_suitcase", 900, 256, (x + 0.02, yc - 0.28, h + 0.125), largo=0.72, rot=math.pi / 2, solo=("case_01",), gira=Matrix.Rotation(-math.pi / 2, 4, "X"))
    arredo("vintage_suitcase", 800, 256, (x + 0.02, yc + 0.5, h + 0.125), largo=0.6, rot=math.pi / 2 + 0.12, solo=("case_02",), gira=Matrix.Rotation(-math.pi / 2, 4, "X"))


def stuoia(M, centro, largo, lungo, gira):
    """Il tappeto a righe tessuto a mano."""
    b = bmesh.new()
    lay = b.loops.layers.uv.new()
    f = b.faces.new([b.verts.new((x * largo / 2, y * lungo / 2, 0)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for lo, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lo[lay].uv = c
    me = bpy.data.meshes.new("campo_tappeto")
    b.to_mesh(me)
    b.free()
    me.materials.append(M["tappeto"])
    me.transform(T(*centro, 0, 0, gira))
    _collega(bpy.data.objects.new("campo_tappeto", me))


def tamburello(M, centro, r):
    """Il tamburello della pizzica appeso al muro di sinistra: cerchio di legno, pelle, sonagli d'ottone e il nastro rosso."""
    g = T(*centro, 0, math.pi / 2, 0)
    tornito("tamburello", [(r, -0.03), (r, 0.035), (r - 0.008, 0.035), (r - 0.008, 0.028)], M["noce"], g, 24)
    tornito("pelle", [(r - 0.006, 0.029), (r - 0.006, 0.032)], M["lino"], g, 24)
    for k in range(7):
        a = k * math.tau / 7 + 0.3
        tornito("sonaglio", [(0.001, 0.016), (0.02, 0.014), (0.024, 0.006), (0.02, 0.002)], M["ottone"], g @ T(r * math.cos(a), r * math.sin(a), 0, 0, 0, a) @ T(0.0, 0, 0, 0, math.pi / 2, 0), 8)
    x, y, z = centro
    for k, (dy, l) in enumerate(((-0.03, 0.34), (0.02, 0.27))):
        _comune.tubo("nastro", [(x, y + dy, z - r), (x + 0.01, y + dy * 1.8, z - r - l * 0.5), (x, y + dy * 1.4, z - r - l)], [0.011, 0.012, 0.009], M["rosso"], 4)


def camera(M, r):
    lx, ly = LETTO
    arredo("letto_ferro", 7600, 256, (lx, ly, 0), largo=1.62, rot=0.0, tinte={"Pillows": (238, 226, 206), "Capsule_Pillow": (150, 58, 52), "Cloth": (196, 94, 72)})
    for s in (-1, 1):
        x = lx + s * 1.13
        arredo("painted_wooden_nightstand", 470, 256, (x, Y - 0.3, 0), alto=0.56, rot=0.0)
        # abat-jour accese
        tornito("abat_base", [(0.06, 0), (0.05, 0.02), (0.018, 0.05), (0.03, 0.12), (0.012, 0.2), (0.01, 0.24)], M["ottone"], T(x - 0.06, Y - 0.24, 0.56), 12)
        tornito("abat_paralume", [(0.12, 0.2), (0.07, 0.36)], M["neon"], T(x - 0.06, Y - 0.24, 0.56), 16)
    for k, c in enumerate(("rosso", "verde", "azzurro")):             # i libri sul comodino
        box("libro", (lx - 0.98, Y - 0.38, 0.562 + 0.03 * k), (0.15, 0.2, 0.028), M[c]).data.transform(T(lx - 0.98, Y - 0.38, 0, 0, 0, 0.25 * k - 0.2) @ T(-(lx - 0.98), -(Y - 0.38), 0))
    incornicia(M, "ulivo", (lx, Y, 1.95), 0.6, "-y", "ottone", 0.05)
    armadio(M)
    # a destra il cassettone con lo specchio, la radio, le fotografie
    cy = 1.25
    arredo("painted_wooden_cabinet", 1900, 256, (X - 0.3, cy, 0), largo=1.1, rot=-math.pi / 2)
    arredo("ornate_mirror_01", 1300, 256, (X - 0.03, cy, 1.25), alto=0.95, rot=-math.pi / 2)
    arredo("radio_vecchia", 1400, 128, (X - 0.3, cy + 0.32, 1.095), largo=0.34, rot=-math.pi / 2)
    for k, (n, l) in enumerate((("sposi", 0.11), ("barca", 0.15))):
        y = cy - 0.4 + 0.24 * k
        incornicia(M, n, (X - 0.3 - 0.02 * k, y, 1.11 + l * FOGLIO[n][3] / FOGLIO[n][2] / 2 + 0.015), l, "-x", "ottone", 0.012)
    for k, (c, h) in enumerate((("azzurro", 0.11), ("giallo", 0.08), ("vetro_scuro", 0.13))):
        tornito("boccetta", [(0.022, 0), (0.026, 0.01), (0.026, h * 0.6), (0.01, h * 0.75), (0.01, h)], M[c], T(X - 0.36 - 0.03 * (k % 2), cy + 0.02 + 0.06 * k, 1.1), 10)
    # la finestra del cortile, con le persiane accostate e la tenda di lino
    yc, l, z0, z1 = 3.3, 1.1, 0.9, 2.3
    for s in (-1, 1):
        quadro("persiana", (X - 0.012, yc + s * l / 4, (z0 + z1) / 2), l / 2, z1 - z0, M["persiana"], "-x")
        box("imbotte", (X - 0.02, yc + s * (l / 2 + 0.05), z0), (0.06, 0.1, z1 - z0), M["conci"])
    box("imbotte", (X - 0.02, yc, z1), (0.06, l + 0.2, 0.1), M["conci"])
    box("davanzale", (X - 0.06, yc, z0 - 0.05), (0.14, l + 0.24, 0.05), M["marmo"])
    gia = set(bpy.context.scene.objects)
    tende(M, 0, 0, l + 0.4, 2.5, 2.2, "lino")
    for o in set(bpy.context.scene.objects) - gia:
        o.data.transform(T(X - 0.18, yc, 0, 0, 0, -math.pi / 2))
    # la porta del bagno, chiusa; la sedia con la camicia; il tappeto
    px = -1.55
    box("bagno_mostra", (px, Y - 0.02, 0), (0.98, 0.05, 2.14), M["noce_scuro"])
    box("bagno_anta", (px, Y - 0.05, 0.01), (0.82, 0.04, 2.05), M["noce"])
    for z, a in ((0.16, 0.72), (1.02, 0.88)):
        box("bagno_specchio", (px, Y - 0.074, z), (0.56, 0.02, a), M["noce_scuro"])
        box("bagno_specchio", (px, Y - 0.082, z + 0.05), (0.46, 0.02, a - 0.1), M["noce"])
    palla("bagno_pomello", (px + 0.34, Y - 0.1, 1.0), 0.03, M["ottone"], 1, 10, 5)
    arredo("Rockingchair_01", 1700, 256, (-2.12, 3.62, 0), alto=1.05, rot=math.pi / 2 - 0.35)
    arredo("vintage_grandfather_clock_01", 2000, 256, (1.66, MURO / 2 + 0.22, 0), alto=2.05, rot=math.pi)
    arredo("potted_plant_01", 1500, 256, (2.33, 4.58, 0), alto=0.95)
    tamburello(M, (-X + 0.03, 3.62, 1.78), 0.19)
    incornicia(M, "barca", (-X, 4.35, 1.72), 0.3, "+x", "ottone", 0.03)
    # in fondo al letto la cassapanca di noce, con la coperta piegata sopra
    for z, l, p, a, m in ((0.0, 1.16, 0.4, 0.08, "noce_scuro"), (0.08, 1.1, 0.36, 0.34, "noce"), (0.42, 1.18, 0.42, 0.035, "noce_scuro")):
        box("cassapanca", (lx, 2.5, z), (l, p, a), M[m])
    for s in (-1, 0, 1):
        for dy in (-1, 1):
            box("cassapanca_riquadro", (lx + s * 0.35, 2.5 + dy * 0.184, 0.14), (0.28, 0.012, 0.22), M["noce_scuro"])
    for k, c in enumerate(("lino", "azzurro")):
        for q in range(2):                                            # piegata: il bordo tondo sta davanti
            o = box("coperta", (lx - 0.22, 2.5, 0.456 + 0.045 * (2 * k + q)), (0.5 - 0.03 * k, 0.34 - 0.01 * q, 0.044), M[c])
            bm = bmesh.new()
            bm.from_mesh(o.data)
            bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.019, segments=2, affect="EDGES")
            for f in bm.faces:
                f.smooth = True
            bm.to_mesh(o.data)
            bm.free()
    stuoia(M, (-0.72, 3.55, 0.012), 0.9, 1.6, 0.06)
    stuoia(M, (1.1, -1.4, 0.012), 1.15, 2.0, 0.0)
    # il lampadario di ferro con tre fiamme
    cx, cy, z = 0, (Y + MURO / 2) / 2, 2.45
    box("catena", (cx, cy, z + 0.1), (0.014, 0.014, ALTA + ALZA - 0.1 - z), M["nero"])
    palla("lampadario", (cx, cy, z + 0.06), 0.05, M["nero"], 1, 10, 6)
    for k in range(4):
        a = k * math.pi / 2 + 0.6
        c, s = math.cos(a), math.sin(a)
        _comune.tubo("braccio", [(cx, cy, z + 0.05), (cx + 0.14 * c, cy + 0.14 * s, z - 0.05), (cx + 0.3 * c, cy + 0.3 * s, z - 0.02), (cx + 0.32 * c, cy + 0.32 * s, z + 0.06)], [0.012] * 4, M["nero"], 6)
        tornito("campana", [(0.03, 0), (0.06, 0.05), (0.085, 0.13)], M["neon"], T(cx + 0.32 * c, cy + 0.32 * s, z + 0.06), 12)


def interno(M):
    r = random.Random(7)
    guscio(M)
    cucina(M, r)
    tavola(M, r)
    salotto(M, r)
    camera(M, r)
    zoccolatura(M)
    vesti(M)


CALDO, GIORNO = (1.0, 0.82, 0.58), (0.8, 0.9, 1.0)
LUCI = [((1.35, -3.45, 1.66), 34, CALDO), ((-1.9, CUCINA_Y, 1.58), 9, CALDO), ((-0.4, -1.9, 2.9), 26, (1.0, 0.88, 0.72)),          # tavola, cappa, soffitto
        ((-0.57, 4.72, 0.92), 9, CALDO), ((1.56, 4.72, 0.92), 9, CALDO),                                                            # le abat-jour
        ((1.45, -4.55, 1.7), 16, GIORNO), ((PORTA_X, -4.7, 2.42), 4, GIORNO)] \
    + [((0.32 * math.cos(k * math.pi / 2 + 0.6), (Y + MURO / 2) / 2 + 0.32 * math.sin(k * math.pi / 2 + 0.6), 2.72), 12, CALDO) for k in range(4)]
VEDUTE = (((-0.5, -4.75, 1.7), (0.15, 1.5, 1.15), 18), ((1.25, -0.6, 1.75), (-1.75, -3.9, 1.15), 17), ((-0.4, 0.5, 1.7), (0.5, 4.9, 1.0), 17), ((1.9, 4.3, 1.8), (-1.6, 0.4, 1.1), 17),
          ((-1.9, 3.1, 1.7), (2.6, 1.6, 1.15), 18), ((-1.5, -3.6, 1.7), (2.7, -1.5, 1.0), 18))

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    TB.collega_texture()
    if "--specchio" in args:                                          # quello che si vede nello specchio dell'armadio, girato
        N.CARTELLA_ANTEPRIME = CARTELLA_TEX
        N.scatta("casa_riflesso", (ARMADIO[0] + 0.5, ARMADIO[1], 1.25), (X, ARMADIO[1] + 0.35, 1.0), 16, [(p, f * 1.8, c) for p, f, c in LUCI], 32, 128, 384)
        im = bpy.data.images.load(os.path.join(CARTELLA_TEX, "casa_riflesso.png"))
        px = np.array(im.pixels[:]).reshape(384, 128, 4)[:, ::-1]
        px[..., :3] = px[..., :3] * 0.86 + 0.03
        im.pixels = px.ravel()
        im.scale(128, 256)
        im.save()
        sys.exit()
    LC.affina()
    LC.cuoci(LUCI, 32 if "--piccole" in args else 160, forza_luci=1.8)
    print("TRIANGOLI", N.dividi())
    if "--pesi" in args:
        peso = {}
        for o in bpy.context.scene.objects:
            n = o.name.split(".")[0]
            peso[n] = peso.get(n, 0) + len(o.data.loop_triangles)
        print("PESI", sorted(peso.items(), key=lambda q: -q[1])[:24])
    esporta_prop("casa_quarto_interno")
    apri_stanze.apri("casa_quarto_interno")                # la porta vera la mette il gioco: World/StanzeVere.cs
    if "--senza-anteprima" not in args:
        LC.anteprima()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"casa_quarto_interno_{k + 1}", da, verso, lente, [], 16, 1280, 720)
