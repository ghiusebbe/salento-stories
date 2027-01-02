"""
Interno del bar tabacchi di paese (oggetto unico "tabacchi_interno"), cassetto della cassa, che nel gioco si apre ("tabacchi_cassetto"),
e mazzetta di banconote ("tabacchi_mazzetta"): ci si entra a piedi dalla porta (Missions/Tabacchi.cs). Stanza 5,6 x 6,6 m sotto una volta a
crociera di pietra leccese, cementine per terra; in fondo il bancone di noce col piano di marmo: a sinistra il bar, in mezzo i pacchetti e la
cassa. Riviste a sinistra; gelati, frigo e ricordini a destra; dalla vetrina si vede la via. Marche tutte inventate.

I pezzi (riviste, frigo, cassa, cartelli...) e i fogli coi disegni sono di negozio.py e negozio_texture.py; macchina del caffè, macinino,
radio e sgabelli da Sketchfab (CC-BY, Tools/sorgenti/tabacchi_interno/LEGGIMI.md).

Convenzioni (come sala_slot.py): origine al centro del pavimento, porta e vetrina a -Y, bancone verso +Y con dietro chi serve.
In Unity (x, z, y). Le misure di negozio.py (BANCO_*, CASSA_X) e SGABELLI sono ripetute in Tabacchi.cs: si cambiano insieme.

    python3 Tools/modelli/negozio_texture.py ; python3 Tools/modelli/tabacchi_texture.py       # prima le texture (Pillow)
    git lfs pull --include="Tools/ref_models/sketchfab/{macchina_caffe,macinacaffe,radio_vecchia,sgabello_rosso}/model.glb"
    blender -b -t 4 --python Tools/modelli/tabacchi.py                                         # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/tabacchi.py -- interno --piccole -v1                # solo la prima veduta, in fretta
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
import apri_stanze  # noqa: E402
from _comune import RADICE, _collega, box, cilindro, esporta_prop, materiale, nuova_scena, srgb  # noqa: E402
from negozio import (ALTA, BANCO_ALTO, BANCO_FONDO, BANCO_Y, CARTELLA_TEX, CARTELLI, CASSA_X, INSEGNE, LARGA, LUNGA, T, VETRINA, X, Y,  # noqa: E402
                     cartello, quadro, scatola, tondo, tornito)

SKETCHFAB = os.path.join(RADICE, "Tools", "ref_models", "sketchfab")
SGABELLI = ((-2.5, 0.72), (2.42, 0.70))              # ai lati: davanti alla macchina del caffè ci si sta in piedi
ALZA = 0.95                                 # quanto sale la volta sopra l'imposta
# materiali vestiti alla fine con una texture ripetuta: metri per ripetizione
VESTITI = {"noce": 1.1, "noce_scuro": 1.1, "intonaco": 2.6, "marmo": 1.3, "piastrelle": 0.6}


# ------------------------------------------------------------------ materiali

def tavolozza():
    c = {"nero": (34, 30, 30), "grigio": (120, 122, 128), "acciaio": (190, 190, 192), "bianco": (246, 244, 238), "rosso": (176, 36, 32), "blu": (24, 50, 116), "verde": (36, 84, 60),
         "ottone": (196, 152, 72), "porta": (96, 62, 40), "legno_chiaro": (190, 150, 100), "muro": (238, 226, 200), "crosta": (212, 140, 62), "crema": (240, 196, 92), "giallo": (244, 200, 50),
         "azzurro": (70, 160, 214), "rosa": (236, 120, 160), "limone": (246, 214, 60), "gelato": (206, 232, 244), "peperoncino": (190, 20, 24), "foglie": (64, 112, 52)}
    M = {k: materiale("tab_" + k, srgb(*v)) for k, v in c.items()}
    for k in ("scatole", "tondi", "sigarette", "gratta", "riviste", "cartoline", "cartelli", "insegne", "cementine", "banconote", "piastrelle"):
        M[k] = N.tex("tab_t_" + k, "negozio_" + k)
    for k in ("noce", "intonaco", "conci", "marmo"):
        M[k] = N.tex("tab_t_" + k, "tab_" + k)
    M["noce_scuro"] = N.tex("tab_t_noce_scuro", "tab_noce")
    M["noce_scuro"]["tinta"] = True                                   # la stessa texture, più scura
    M["noce_scuro"].diffuse_color = (*srgb(150, 138, 132)[:3], 1)
    # i nomi che negozio.py si aspetta
    M.update(legno=M["noce"], fascia=M["noce_scuro"], muro_giallo=M["intonaco"], pietra=M["conci"])
    M["neon"] = materiale("neon_tabacchi", srgb(255, 244, 214), emissione=srgb(255, 244, 214))
    M["neon_frigo"] = materiale("neon_frigo", srgb(214, 236, 250), emissione=srgb(214, 236, 250))
    M["neon_verde"] = materiale("neon_verde", srgb(20, 120, 62), emissione=srgb(20, 120, 62))
    M["strada"] = N.tex("neon_strada", "tab_strada")                  # dal gioco: la notte prende tab_strada_notte
    return M


def vesti(M, altri=()):
    """Coordinate "a cubo" per legno, intonaco, marmo e piastrelle; la vena del legno segue il pezzo, e ogni pezzo parte da un punto suo.
    altri: le grane di finiture.py, per file della texture e metri."""
    chi = {M[k].name: (k, m) for k, m in VESTITI.items()}
    chi.update({m.name: (f, altri[f]) for m in M.values() for f in [str(m.get("tex", "")).split("/")[-1]] if altri and f in altri})
    caso = random.Random(5)
    for ob in bpy.context.scene.objects:
        if ob.type != "MESH" or not ob.data.materials or ob.data.materials[0].name not in chi:
            continue
        k, metri = chi[ob.data.materials[0].name]
        me = ob.data
        p = np.array([v.co for v in me.vertices])
        d = p.max(0) - p.min(0)
        legno = k.startswith(("noce", "fin_legno"))
        lungo = (2 if d[2] > 0.5 or d[2] == d.max() else int(np.argmax(d))) if legno else 2
        su, sv = (caso.random(), caso.random()) if legno or k in ("marmo", "fin_vernice") and not ob.name.startswith("parete") else (0, 0)
        uv = (me.uv_layers.active or me.uv_layers.new()).data
        for f in me.polygons:
            ax = max(range(3), key=lambda i: abs(f.normal[i]))
            a, b = [i for i in range(3) if i != ax]
            if a == lungo:
                a, b = b, a
            for li in f.loop_indices:
                co = me.vertices[me.loops[li].vertex_index].co
                uv[li].uv = (co[a] / metri + su, co[b] / metri + sv)


# ------------------------------------------------------------------ gli arredi scaricati

_modelli = {}


def rossa(px):
    """La macchina del caffè: il verde acqua della carrozzeria diventa rosso, e niente parti trasparenti."""
    r, g, b = px[:, 0].copy(), px[:, 1].copy(), px[:, 2].copy()
    acqua = (g > r + 0.2) & (b > r + 0.2)
    px[acqua, 0], px[acqua, 1], px[acqua, 2] = g[acqua] * 0.92, r[acqua] + 0.11, r[acqua] + 0.10


def arredo(pid, tris, lato, pos, alto=None, largo=None, rot=0.0, filtro=None):
    """Una copia di un modello di Sketchfab, alleggerito (tris), texture ridotta a lato px, appoggiato in pos e grande quanto detto."""
    if pid not in _modelli:
        prima = set(bpy.context.scene.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(SKETCHFAB, pid, "model.glb"))
        nuovi = [o for o in bpy.context.scene.objects if o not in prima]
        bpy.context.view_layer.update()
        bm, mat = bmesh.new(), None
        for o in nuovi:
            if o.type == "MESH":
                me = o.data.copy()
                me.transform(o.matrix_world)
                bm.from_mesh(me)
                mat = mat or o.data.materials[0]
        me = bpy.data.meshes.new(pid)
        bm.to_mesh(me)
        bm.free()
        for o in nuovi:
            bpy.data.objects.remove(o, do_unlink=True)
        nodo = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"].links[0].from_node
        while nodo.type != "TEX_IMAGE":
            nodo = next(i.links[0].from_node for i in nodo.inputs if i.links and i.type == "RGBA")
        im = nodo.image.copy()
        im.scale(lato, lato)
        px = np.array(im.pixels[:]).reshape(-1, 4)
        px[:, 3] = 1
        if filtro:
            filtro(px)
        im.pixels = px.ravel()
        im.filepath_raw = os.path.join(CARTELLA_TEX, f"tab_{pid}.png")
        im.file_format = "PNG"
        im.save()
        me.materials.clear()
        me.materials.append(N.tex("tab_m_" + pid, f"tab_{pid}"))
        ob = bpy.data.objects.new(pid, me)
        _collega(ob)
        facce = sum(len(f.vertices) - 2 for f in me.polygons)
        if facce > tris:
            m = ob.modifiers.new("dec", "DECIMATE")
            m.ratio = tris / facce
            bpy.context.view_layer.update()
            me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(ob)
        _modelli[pid] = me
    me = _modelli[pid].copy()
    p = np.array([v.co for v in me.vertices])
    mn, mx = p.min(0), p.max(0)
    k = alto / (mx[2] - mn[2]) if alto else largo / (mx[0] - mn[0])
    me.transform(T(*pos, 0, 0, rot) @ Matrix.Scale(k, 4) @ Matrix.Translation((-(mn[0] + mx[0]) / 2, -(mn[1] + mx[1]) / 2, -mn[2])))
    ob = bpy.data.objects.new(pid, me)
    _collega(ob)
    return ob


# ------------------------------------------------------------------ la stanza

def volta(M):
    """Volta a crociera di conci: quattro vele, con le file di pietra parallele all'asse di ognuna, e le costole lungo le diagonali."""
    n = 16
    t = [math.sin((i / n - 0.5) * math.pi) for i in range(n + 1)]
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()

    def z(u, v):
        return ALTA + ALZA * max(math.sqrt(max(0, 1 - u * u)), math.sqrt(max(0, 1 - v * v))) - 0.02
    arco = [0.0]                                                      # lunghezza lungo la curva, per i filari
    for a, b in zip(t, t[1:]):
        arco.append(arco[-1] + math.hypot((b - a) * X, ALZA * (math.sqrt(max(0, 1 - b * b)) - math.sqrt(max(0, 1 - a * a)))))
    punti = {(i, j): bm.verts.new((t[i] * (X + 0.02), t[j] * (Y + 0.02), z(t[i], t[j]))) for i in range(n + 1) for j in range(n + 1)}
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
                    lo[lay].uv = (t[k[1]] * Y, arco[k[0]]) if abs(cu) < abs(cv) else (t[k[0]] * X, arco[k[1]])
    me = bpy.data.meshes.new("volta")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["conci"])
    _collega(bpy.data.objects.new("volta", me))
    for s in (-1, 1):                                                 # le costole
        pt = [Vector((a * (X - 0.02), s * a * (Y - 0.02), ALTA + ALZA * math.sqrt(max(0, 1 - a * a)) - 0.05)) for a in t]
        _comune.tubo("costola", pt, [0.06] * len(pt), M["muro"], 6)
    cilindro("chiave", (0, 0, ALTA + ALZA - 0.13), 0.2, 0.1, M["muro"], lati=16)
    cilindro("chiave", (0, 0, ALTA + ALZA - 0.16), 0.11, 0.04, M["ottone"], lati=12)
    for sx in (-1, 1):                                                # i peducci negli angoli
        for sy in (-1, 1):
            for k, l in enumerate((0.1, 0.16, 0.22)):
                box("peduccio", (sx * (X - l / 2), sy * (Y - l / 2), ALTA - 0.3 + k * 0.1), (l, l, 0.1), M["muro"])
    for x, y in LAMPADE:                                              # lampade verdi smaltate
        cima = z(x / X, y / Y)
        box("filo", (x, y, 2.66), (0.014, 0.014, cima - 2.66), M["nero"])
        tornito("lampada", [(0.045, 0.2), (0.06, 0.13), (0.23, 0.01), (0.235, 0.0)], M["verde"], T(x, y, 2.47), 16)
        tornito("lampada_dentro", [(0.0, 0.1), (0.222, 0.004)][::-1], M["bianco"], T(x, y, 2.465), 16)
        N.palla("lampadina", (x, y, 2.48), 0.07, M["neon"], 1.0, 10, 6)


LAMPADE = ((-1.35, -1.5), (1.35, -1.5), (-1.35, 1.0), (1.35, 1.0))
N.volta = volta                                                       # negozio.guscio(…, True) chiama questa


def pannelli(M, x0, x1, y, z, alto, quanti, verso=-1):
    """Specchiature di legno su un fronte lungo x: montanti, traverse e il riquadro in rilievo."""
    passo = (x1 - x0) / quanti
    for k in range(quanti + 1):
        box("montante", (x0 + k * passo, y + verso * 0.012, z), (0.08, 0.024, alto), M["noce_scuro"])
    for q, h in ((z, 0.09), (z + alto - 0.09, 0.09)):
        box("traversa", ((x0 + x1) / 2, y + verso * 0.0125, q), (x1 - x0, 0.025, h), M["noce_scuro"])
    for k in range(quanti):
        box("specchio", (x0 + (k + 0.5) * passo, y + verso * 0.008, z + 0.15), (passo - 0.2, 0.016, alto - 0.3), M["noce"])


def boiserie(M, s, y0, y1):
    """Zoccolatura di noce lungo la parete s (-1 sinistra, +1 destra)."""
    x = s * (X - 0.012)
    box("boiserie", (x, (y0 + y1) / 2, 0.1), (0.024, y1 - y0, 0.92), M["noce"])
    n = max(1, round((y1 - y0) / 0.62))
    for k in range(n + 1):
        box("boiserie_montante", (x - s * 0.02, y0 + k * (y1 - y0) / n, 0.1), (0.018, 0.07, 0.92), M["noce_scuro"])
    for z, h, d in ((0.0, 0.14, 0.05), (0.92, 0.1, 0.03), (1.02, 0.035, 0.06)):
        box("boiserie_filo", (s * (X - d / 2), (y0 + y1) / 2, z), (d, y1 - y0, h), M["noce_scuro"])


# ------------------------------------------------------------------ il bar e i tabacchi

def tazzina(M, x, y, z, piattino=True):
    if piattino:
        tornito("piattino", [(0.03, 0), (0.058, 0.01), (0.058, 0.012)], M["bianco"], T(x, y, z), 10)
    tornito("tazzina", [(0.02, 0.008), (0.032, 0.03), (0.034, 0.058), (0.03, 0.05)], M["bianco"], T(x, y, z), 10)


def pasticciotto(M, x, y, z, rz):
    """Ovale di frolla dorata, lucido sopra."""
    tornito("pasticciotto", [(0.028, 0), (0.036, 0.02), (0.038, 0.024), (0.026, 0.038), (0.001, 0.043)], M["crosta"], T(x, y, z, 0, 0, rz) @ Matrix.Diagonal((1.45, 1, 1, 1)), 10)


def angolo_bar(M):
    x0, x1, fondo = -X, -0.98, Y
    c = (x0 + x1) / 2
    box("bar_mobile", (c, fondo - 0.24, 0), (x1 - x0, 0.48, 0.94), M["noce"])
    pannelli(M, x0 + 0.04, x1 - 0.04, fondo - 0.48, 0.06, 0.86, 3)
    box("bar_piano", (c, fondo - 0.26, 0.94), (x1 - x0, 0.54, 0.04), M["marmo"])
    box("bar_piastrelle", (c, fondo - 0.006, 0.98), (x1 - x0, 0.012, 0.92), M["piastrelle"])
    z = 0.98
    arredo("macchina_caffe", 5200, 256, (-1.92, fondo - 0.27, z), largo=0.86, filtro=rossa)
    arredo("macinacaffe", 1400, 128, (-1.23, fondo - 0.27, z), alto=0.56)
    for k in range(12):                                               # le tazzine capovolte a scaldare sulla macchina
        if k not in (4, 9):
            tornito("tazzina", [(0.034, 0), (0.032, 0.028), (0.02, 0.05), (0.001, 0.05)], M["bianco"], T(-2.19 + (k % 6) * 0.105, fondo - 0.33 + (k // 6) * 0.1, z + 0.49), 10)
    for k in range(5):                                                # piattini impilati
        cilindro("piattini", (-2.52, fondo - 0.3, z + k * 0.012), 0.062 - 0.004 * (k % 2), 0.01, M["bianco"], lati=12)
    tazzina(M, -2.52, fondo - 0.3, z + 0.06, False)
    # due mensole con la fila delle bottiglie, il caffè e la radio
    for q in (1.9, 2.3):
        box("mensola", (c, fondo - 0.13, q), (x1 - x0 - 0.06, 0.26, 0.035), M["noce_scuro"])
        box("mensola_filo", (c, fondo - 0.262, q + 0.06), (x1 - x0 - 0.06, 0.008, 0.008), M["ottone"])
        for x in (x0 + 0.25, x1 - 0.2):
            box("reggimensola", (x, fondo - 0.1, q - 0.1), (0.03, 0.2, 0.1), M["ottone"])
    cose = ("amaro", "amaro", "negroamaro", "rosato", "rosato", "amaro", "gazzosa", "gazzosa", "negroamaro", "amaro", "cola", "succo", "succo", "negroamaro", "rosato", "amaro")
    for k, cosa in enumerate(cose):
        tondo(M, cosa, (x0 + 0.14 + k * 0.106, fondo - 0.12 - 0.03 * (k % 2), 1.935), 0.037, 0.27 + 0.03 * (k * 7 % 3) / 2, 10, (0.014, 0.08))
    arredo("radio_vecchia", 900, 256, (x0 + 0.42, fondo - 0.13, 2.335), largo=0.4)
    for k, cosa in enumerate(("caffe", "caffe", "caffe", "mustazzoli", "caramelle", "caramelle", "taralli")):
        scatola(M, cosa, (x0 + 0.78 + k * 0.155, fondo - 0.13, 2.335), {"caffe": (.13, .09, .15), "mustazzoli": (.15, .08, .15)}.get(cosa, (.13, .08, .17)))
    box("separa", (x1, fondo - 0.25, 0), (0.06, 0.5, 2.72), M["noce_scuro"])


def parete_pacchetti(M):
    x0, x1, fondo = -0.95, 1.36, Y
    c, l = (x0 + x1) / 2, x1 - x0
    box("retrobanco", (c, fondo - 0.2, 0), (l, 0.4, 0.94), M["noce"])
    box("retrobanco_piano", (c, fondo - 0.21, 0.94), (l, 0.44, 0.04), M["marmo"])
    for k in range(4):
        for z in (0.1, 0.38, 0.66):
            x = x0 + (k + 0.5) * l / 4
            box("cassetto_dietro", (x, fondo - 0.408, z), (l / 4 - 0.05, 0.016, 0.24), M["noce_scuro"])
            box("cassetto_pomo", (x, fondo - 0.425, z + 0.1), (0.1, 0.02, 0.025), M["ottone"])
    box("espositore", (c, fondo - 0.1, 0.98), (l, 0.2, 1.42), M["noce_scuro"])
    for k, u in enumerate((0.0, 0.3)):                                # due pannelli di pacchetti, un po' diversi
        x = x0 + (k + 0.5) * l / 2
        quadro("sigarette", (x, fondo - 0.203, 1.7), l / 2 - 0.1, 1.24, M["sigarette"], "-y", (u, 0.0, u + 0.7, 1.0))
    for k in range(6):                                                # i ripiani che sporgono sotto ogni fila
        box("ripiano", (c, fondo - 0.215, 1.07 + k * 0.248), (l, 0.03, 0.014), M["ottone"])
    for x in (x0 + 0.03, c, x1 - 0.03):
        box("lesena", (x, fondo - 0.13, 0.98), (0.075, 0.26, 1.42), M["noce_scuro"])
        box("lesena_capitello", (x, fondo - 0.14, 2.34), (0.1, 0.28, 0.06), M["ottone"])
    # il fregio con l'insegna e la cornice sopra
    e = CARTELLI["tabacchi"]
    box("insegna", (c, fondo - 0.14, 2.4), (l, 0.28, 0.42), M["blu"])
    quadro("insegna_scritta", (c, fondo - 0.285, 2.61), l - 0.06, 0.39, M["cartelli"], "-y", (0.01, 1 - (e[1] + e[3] - 1) / 256, 0.99, 1 - (e[1] + 1) / 256))
    for z, d in ((2.39, 0.32), (2.82, 0.34), (2.86, 0.4)):
        box("cornice", (c, fondo - d / 2, z), (l + (d - 0.28), d, 0.04), M["noce_scuro"])


def bancone(M):
    y = BANCO_Y
    box("banco", (0, y + BANCO_FONDO / 2 + 0.03, 0.1), (LARGA, BANCO_FONDO - 0.08, BANCO_ALTO - 0.15), M["noce"])
    box("banco_zoccolo", (0, y + BANCO_FONDO / 2 + 0.05, 0), (LARGA, BANCO_FONDO - 0.1, 0.1), M["nero"])
    box("banco_cornice", (0, y + BANCO_FONDO / 2, BANCO_ALTO - 0.09), (LARGA, BANCO_FONDO + 0.01, 0.045), M["noce_scuro"])
    box("banco_piano", (0, y + BANCO_FONDO / 2, BANCO_ALTO - 0.045), (LARGA, BANCO_FONDO + 0.06, 0.045), M["marmo"])
    pannelli(M, -X + 0.03, -0.9, y + 0.07, 0.1, BANCO_ALTO - 0.19, 3)
    pannelli(M, 1.0, X - 0.03, y + 0.07, 0.1, BANCO_ALTO - 0.19, 2)
    # il poggiapiedi d'ottone, davanti al bar
    for x in (-2.6, -1.8, -1.0):
        box("poggiapiedi_braccio", (x, y - 0.03, 0.17), (0.025, 0.18, 0.025), M["ottone"])
    ob = cilindro("poggiapiedi", (0, 0, 0), 0.022, 1.8, M["ottone"], lati=8)
    ob.data.transform(T(-2.7, y - 0.11, 0.19, 0, math.pi / 2, 0))
    # caramelle e gomme, incassate nel fronte in mezzo
    box("caramelle_vano", (0.05, y + 0.06, 0.14), (1.86, 0.05, 0.74), M["noce_scuro"])
    for k in range(2):
        quadro("caramelle", (-0.4 + k * 0.9, y + 0.03, 0.52), 0.88, 0.58, M["gratta"], "-y", (0.0 + 0.5 * k, 0.205, 0.5 + 0.5 * k, 0.43))
    for z in (0.22, 0.5, 0.8):
        box("caramelle_ripiano", (0.05, y + 0.02, z), (1.84, 0.08, 0.018), M["ottone"])
    cartello(M, "lotteria", (1.88, y + 0.035, 0.53), 0.74, "-y", 0, 0.012)

    z = BANCO_ALTO
    # il vassoio dei pasticciotti sotto la sua vetrinetta (solo i montanti: il vetro non si vede)
    vx, vy, l, p = -1.02, y + 0.3, 0.62, 0.34
    box("vetrinetta_base", (vx, vy, z), (l, p, 0.04), M["noce_scuro"])
    box("vetrinetta_tetto", (vx, vy, z + 0.3), (l, p, 0.02), M["ottone"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("vetrinetta_montante", (vx + sx * (l / 2 - 0.008), vy + sy * (p / 2 - 0.008), z + 0.04), (0.014, 0.014, 0.26), M["ottone"])
    for q, my, pr in ((z + 0.045, vy, p - 0.04), (z + 0.17, vy + 0.05, p - 0.16)):
        box("vassoio", (vx, my, q - 0.004), (l - 0.04, pr, 0.01), M["bianco"])
        for i in range(5):
            for j in range(3 if q < z + 0.1 else 2):
                pasticciotto(M, vx - 0.22 + i * 0.11, my + (j - (1 if q < z + 0.1 else 0.5)) * 0.088, q + 0.006, math.pi / 2)
    # al posto del bar: due caffè serviti, lo zucchero, i tovagliolini. Fra lo zucchero e la vetrinetta il marmo resta libero: lì si serve (Tabacchi.cs)
    for x in (-2.15, -2.33):
        tazzina(M, x, y + 0.17, z)
    tornito("zuccheriera", [(0.05, 0), (0.06, 0.05), (0.05, 0.1), (0.02, 0.12), (0.001, 0.14)], M["acciaio"], T(-1.84, y + 0.26, z), 12)
    box("tovaglioli", (-2.48, y + 0.3, z), (0.13, 0.13, 0.1), M["acciaio"])
    box("tovaglioli", (-2.48, y + 0.3, z + 0.1), (0.1, 0.1, 0.03), M["bianco"])
    # gratta e spera, inclinati verso il cliente
    gx = -0.14
    box("gratta_espositore", (gx, y + 0.24, z), (0.94, 0.24, 0.03), M["noce_scuro"])
    quadro("gratta", (gx, y + 0.2, z + 0.2), 0.9, 0.34, M["gratta"], "-y", (0, 0.4375, 1, 1.0), 24)
    quadro("gratta_dietro", (gx, y + 0.206, z + 0.2), 0.94, 0.38, M["noce_scuro"], "+y", (0, 0, 1, 1), -24)
    N.cassa(M, CASSA_X, z, M["grigio"])
    # accendini, POS, piattino del resto, barattoli di caramelle sfuse
    for k in range(12):
        box("accendino", (1.3 + (k % 6) * 0.045, y + 0.14 + (k // 6) * 0.05, z + 0.05), (0.024, 0.014, 0.08), M[("rosso", "verde", "giallo", "azzurro", "rosa", "nero")[(k * 5 + k // 6) % 6]])
    box("accendini_base", (1.41, y + 0.165, z), (0.34, 0.14, 0.07), M["noce_scuro"])
    box("pos", (1.1, y + 0.16, z), (0.09, 0.17, 0.05), M["nero"])
    for k in range(3):
        x = 1.86 + k * 0.23
        cilindro("barattolo_base", (x, y + 0.27, z), 0.09, 0.02, M["ottone"], lati=12)
        caso = random.Random(k)
        for g in range(34):                                           # le caramelle una per una, ammucchiate nel barattolo
            a, r = g * 2.4, 0.066 * math.sqrt(caso.random())
            N.palla("caramella", (x + r * math.cos(a), y + 0.27 + r * math.sin(a), z + 0.035 + (g // 7) * 0.03), 0.019, M[(("rosso", "rosa", "bianco"), ("giallo", "limone", "crema"), ("verde", "azzurro", "bianco"))[k][g % 3]], 0.8, 5, 3)
        for g in range(8):
            a = g * math.tau / 8
            box("barattolo_costa", (x + 0.084 * math.cos(a), y + 0.27 + 0.084 * math.sin(a), z + 0.02), (0.006, 0.006, 0.19), M["gelato"])
        cilindro("barattolo_tappo", (x, y + 0.27, z + 0.21), 0.09, 0.025, M["ottone"], lati=12)


# ------------------------------------------------------------------ le pareti

def sinistra(M, r):
    x, y0, y1 = -X, -2.72, 0.2
    yc, l = (y0 + y1) / 2, y1 - y0
    box("riviste_fondo", (x + 0.04, yc, 0.0), (0.08, l, 2.12), M["noce"])
    box("riviste_cima", (x + 0.08, yc, 2.12), (0.18, l + 0.08, 0.05), M["noce_scuro"])
    for y in (y0, yc, y1):
        box("riviste_fianco", (x + 0.1, y, 0), (0.12, 0.05, 2.12), M["noce_scuro"])
    for k in range(4):
        z, d = 0.42 + k * 0.4, 0.42 - k * 0.09
        box("riviste_ripiano", (x + d / 2 + 0.05, yc, z), (d, l, 0.02), M["noce"])
        box("riviste_bordo", (x + d + 0.05, yc, z), (0.02, l, 0.07), M["noce_scuro"])
        for i in range(11):
            c = r.randrange(16)
            quadro("rivista", (x + d - 0.02, y0 + 0.16 + i * 0.26, z + 0.17), 0.22, 0.29, M["riviste"], "+x",
                   ((c % 4) / 4 + .004, 1 - (c // 4 + 1) / 4 + .004, (c % 4 + 1) / 4 - .004, 1 - (c // 4) / 4 - .004), 14)
    box("giornali_pedana", (x + 0.27, yc, 0), (0.46, l, 0.1), M["noce_scuro"])
    for i in range(5):
        h, y = r.uniform(0.08, 0.2), y0 + 0.32 + i * 0.57
        box("giornali", (x + 0.3, y, 0.1), (0.34, 0.44, h), M["bianco"])
        ob = quadro("giornale", (0, 0, 0), 0.42, 0.32, M["riviste"], "-y", (0.004, 0.004, 0.246, 0.246))
        ob.data.transform(T(x + 0.3, y, 0.1 + h + 0.004, 0, 0, math.pi / 2) @ Matrix.Rotation(-math.pi / 2, 4, "X"))
    boiserie(M, -1, 0.24, BANCO_Y)
    cartello(M, "foto", (x + 0.03, 0.68, 1.95), 0.62, "+x", 0, 0.025)
    cartello(M, "servizi", (x + 0.03, 0.68, 1.38), 0.56, "+x", 0, 0.02)
    cartello(M, "credito", (x + 0.03, 2.2, 1.75), 0.6, "+x", 0, 0.02)


def destra(M, r):
    gy = -2.42
    boiserie(M, 1, -Y + 0.02, BANCO_Y)
    # il pozzetto dei gelati
    box("gelati", (X - 0.36, gy, 0.06), (0.66, 1.16, 0.74), M["bianco"])
    box("gelati_zoccolo", (X - 0.36, gy, 0), (0.6, 1.1, 0.06), M["nero"])
    for z in (0.12, 0.7):
        box("gelati_filo", (X - 0.695, gy, z), (0.012, 1.16, 0.03), M["azzurro"])
    cartello(M, "gelatino", (X - 0.697, gy, 0.43), 1.1, "-x")
    box("gelati_vasca", (X - 0.36, gy, 0.80), (0.56, 1.06, 0.004), M["gelato"])
    for k in range(24):
        box("gelato", (X - 0.56 + (k % 4) * 0.135, gy - 0.44 + (k // 4) * 0.175, 0.804), (0.11, 0.07 + 0.03 * (k % 2), 0.012), M[("rosso", "giallo", "azzurro", "rosa", "verde", "crosta", "limone")[(k * 5 + k // 4) % 7]])
    for s in (-1, 1):
        box("gelati_bordo", (X - 0.36, gy + s * 0.56, 0.80), (0.66, 0.05, 0.06), M["acciaio"])
        box("gelati_bordo", (X - 0.36 + s * 0.31, gy, 0.80), (0.05, 1.16, 0.06), M["acciaio"])
        box("gelati_maniglia", (X - 0.36, gy + s * 0.07, 0.852), (0.3, 0.025, 0.02), M["acciaio"])
    box("gelati_mezzo", (X - 0.36, gy, 0.83), (0.58, 0.04, 0.03), M["acciaio"])
    cartello(M, "gelati", (X - 0.02, gy + 0.05, 1.68), 0.72, "-x", 0, 0.02)
    N.frigo(M, -1.3, 1, ("cola", "gazzosa", "birra", "acqua", "succo"), r)
    # il pannello forato dei ricordini, nella sua cornice di legno: occhiali, tamburelli, corni, pumi, ventagli
    py = 0.12
    box("pannello", (X - 0.02, py, 1.1), (0.03, 1.5, 1.24), M["noce_scuro"])
    e = INSEGNE["forata"]
    quadro("pannello_forato", (X - 0.037, py, 1.72), 1.42, 1.16, M["insegne"], "-x", ((e[0] + 1) / 256, 1 - (e[1] + e[3] - 1) / 256, (e[0] + e[2] - 1) / 256, 1 - (e[1] + 1) / 256))
    cartello(M, "souvenir", (X - 0.035, py, 2.46), 1.42, "-x", 0, 0.02)
    colori = ("nero", "rosso", "azzurro", "giallo", "verde", "rosa", "bianco")
    for a, quanti in enumerate((8, 6, 9, 6, 5)):                      # dal basso
        for b in range(quanti):
            y, z = py + (b - (quanti - 1) / 2) * 1.32 / quanti, 1.28 + a * 0.225
            m = M[colori[(a * 3 + b * 5) % 7]]
            if a < 4:
                box("gancio", (X - 0.075, y, z + 0.075), (0.09, 0.008, 0.008), M["acciaio"])
            if a == 0:
                box("ventaglio", (X - 0.09, y, z - 0.08), (0.02, 0.035, 0.15), m)
            elif a == 1:
                tornito("pumo", [(0.02, -0.05), (0.028, -0.04), (0.02, -0.02), (0.045, 0.01), (0.04, 0.045), (0.004, 0.075)], M[("azzurro", "bianco", "verde")[b % 3]], T(X - 0.09, y, z), 10)
            elif a == 2:
                tornito("corno", [(0.002, -0.06), (0.012, 0.0), (0.014, 0.04), (0.004, 0.05)], M["peperoncino"], T(X - 0.09, y, z, 0.2 if b % 2 else -0.15), 6)
            elif a == 3:
                tornito("tamburello", [(0.07, -0.012), (0.07, 0.012)], M["legno_chiaro"], T(X - 0.09, y, z, 0, math.pi / 2, 0), 14)
                tornito("pelle", [(0.064, -0.002), (0.064, 0.002)], M["bianco"], T(X - 0.103, y, z, 0, math.pi / 2, 0), 14)
            else:
                for s in (-0.05, 0.05):
                    tornito("lente", [(0.042, -0.004), (0.042, 0.004)], M["nero"], T(X - 0.12, y + s, z, 0, math.pi / 2, 0) @ Matrix.Diagonal((.8, 1, 1, 1)), 10)
                    box("stanghetta", (X - 0.08, y + s * 1.9, z + 0.012), (0.09, 0.006, 0.01), m)
                box("montatura", (X - 0.122, y, z + 0.02), (0.012, 0.18, 0.014), m)
    cx, cy = 2.3, -0.72                                               # le cartoline girevoli
    cilindro("girevole_base", (cx, cy, 0), 0.24, 0.04, M["nero"], lati=16)
    cilindro("girevole_asta", (cx, cy, 0.04), 0.02, 1.66, M["ottone"], lati=8)
    for k in range(4):
        g = T(cx, cy, 1.2, 0, 0, k * math.pi / 2 + 0.4)
        quadro("cartoline", (0, 0, 0), 0.32, 0.78, M["cartoline"], "-y", ((k % 2) * 0.5, 0.0, (k % 2) * 0.5 + 0.375, 1.0)).data.transform(g @ T(0, -0.17, 0))
        quadro("cartoline_dietro", (0, 0, 0), 0.34, 0.8, M["noce_scuro"], "+y").data.transform(g @ T(0, -0.165, 0))
    cartello(M, "fumare", (X - 0.02, 2.05, 1.85), 0.3, "-x", 0, 0.01)
    cartello(M, "calendario", (X - 0.02, 2.6, 1.6), 0.36, "-x")


def interno(M):
    r = random.Random(12)
    N.guscio(M, True)
    x0, x1, _, z1 = VETRINA
    quadro("strada", ((x0 + x1) / 2, -Y - 0.1, z1 / 2), x1 - x0, z1, M["strada"], "+y", (0, 0, 1, 1))
    angolo_bar(M)
    parete_pacchetti(M)
    N.porta_retro(M, 1.98)
    cartello(M, "orologio", (1.98, Y - 0.03, 2.55), 0.36, "-y", 0, 0.03)
    bancone(M)
    for k, (x, y) in enumerate(SGABELLI):
        arredo("sgabello_rosso", 396, 128, (x, y, 0), alto=0.76, rot=0.4 + k)
    sinistra(M, r)
    destra(M, r)
    # accanto alla porta: la cesta dei palloni, una pianta, il cestino; sui davanzali i vasetti di basilico
    tornito("cesta", [(0.24, 0), (0.3, 0.44), (0.315, 0.44), (0.315, 0.41)], M["legno_chiaro"], T(-1.42, -Y + 0.42, 0), 14)
    for a, b, c, m in ((-1.52, 0.35, 0.47, "rosso"), (-1.31, 0.49, 0.48, "azzurro"), (-1.43, 0.38, 0.66, "giallo")):
        N.palla("pallone", (a, -Y + b, c), 0.13, M[m], 1, 14, 9)
    tornito("cestino", [(0.12, 0), (0.15, 0.46), (0.16, 0.46), (0.16, 0.49), (0.14, 0.49), (0.135, 0.3)], M["ottone"], T(0.95, -Y + 0.32, 0), 14)
    cilindro("cestino_sacco", (0.95, -Y + 0.32, 0.38), 0.137, 0.01, M["nero"], lati=14)
    for x in (-2.15, -0.85, 1.35):
        cilindro("vasetto", (x, -Y - 0.0, 0.59), 0.05, 0.1, M["crosta"], 12, 0.065)
        for k in range(11):
            a, d = k * 2.4, 0.055 * (k % 4) / 3
            N.palla("basilico", (x + d * math.cos(a), -Y + d * math.sin(a), 0.73 + 0.022 * (k % 4)), 0.036, M["foglie" if k % 3 else "verde"], 0.8, 6, 4)
    N.telecamera(M, X - 0.18, Y - 0.35, 2.66, math.radians(-40))
    vesti(M)


# ------------------------------------------------------------------ esporta e fotografa

def collega_texture():
    N.collega_texture()
    for m in bpy.data.materials:                                      # quelle accese e quelle tinte, come le fa vedere il gioco
        im = next((n for n in m.node_tree.nodes if n.type == "TEX_IMAGE"), None) if m.use_nodes else None
        b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if im else None
        if b and m.name.startswith("neon_"):
            m.node_tree.links.new(im.outputs[0], b.inputs["Emission Color"])
            b.inputs["Emission Strength"].default_value = 1.0
            b.inputs["Base Color"].default_value = (0, 0, 0, 1)
            m.node_tree.links.remove(b.inputs["Base Color"].links[0])
        elif b and m.get("tinta"):
            mix = m.node_tree.nodes.new("ShaderNodeMixRGB")
            mix.blend_type, mix.inputs[0].default_value, mix.inputs[2].default_value = "MULTIPLY", 1, m.diffuse_color
            m.node_tree.links.new(im.outputs[0], mix.inputs[1])
            m.node_tree.links.new(mix.outputs[0], b.inputs["Base Color"])


CALDO = (1.0, 0.94, 0.82)
LUCI = [((x, y, 2.42), 46, CALDO) for x, y in LAMPADE] + [((0, 2.35, 2.5), 26, CALDO), ((0, -2.9, 1.7), 24, (0.86, 0.93, 1.0))]
VEDUTE = (((0.5, -2.95, 1.62), (-0.25, 2.0, 1.42), 17), ((1.75, 2.55, 1.75), (-0.75, -2.6, 1.15), 17), ((0.3, -0.35, 1.6), (-2.2, 2.9, 1.3), 21), ((-1.7, 0.3, 1.65), (2.8, -1.05, 1.15), 19))
FATTI = {"interno": interno, "cassetto": N.cassetto, "mazzetta": N.mazzetta}

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for chi in [a for a in args if a in FATTI] or list(FATTI):
        nuova_scena()
        _comune._materiali.clear()
        _modelli.clear()
        FATTI[chi](tavolozza())
        if chi == "interno":                                          # luci e ombre cotte nei vertici: in gioco si vede così
            print("PIANI STACCATI", _comune.stacca_piani())
            collega_texture()
            LC.affina()
            bpy.data.objects["uscita"].visible_diffuse = False        # il cartello verde non deve macchiare il muro
            LC.cuoci(LUCI, 32 if "--piccole" in args else 160, forza_luci=1.0)
        print("TRIANGOLI", chi, N.dividi())
        esporta_prop("tabacchi_" + chi)
        if chi == "interno":
            apri_stanze.apri("tabacchi_interno")                       # la porta vera la mette il gioco: World/StanzeVere.cs
        if "--senza-anteprima" in args or chi != "interno":
            continue
        LC.anteprima()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"tabacchi_interno_{k + 1}", da, verso, lente, [], 16, 1280, 720)
