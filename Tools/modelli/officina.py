"""
Interno dell'officina (oggetto unico "officina_interno", JSON leggero + texture, luce già cotta nei vertici): ci si entra con l'auto dalla
serranda, come nei garage di GTA (OfficinaGarage.cs). Stanzone 11 x 13 m alto 4,4, da officina di paese vissuta da quarant'anni:
- pavimento di cemento tutto d'un pezzo, con gommate, macchie d'olio, strisce gialle e segatura al posto giusto; pareti a smalto verde e
  intonaco ingiallito coi tufi che spuntano; tetto di lamiera su travi di ferro, neon appesi e lampade basse sul banco;
- a sinistra il banco col pannello, gli attrezzi appesi uno per uno, la cassettiera, e vicino alla serranda la scrivania di chi comanda;
- in fondo il banco vecchio con la morsa, lo scaffale pieno (scatole, olio, batterie, vernici), la gru, il compressore col tubo dell'aria;
- a destra il portagomme, le gomme, la saldatrice, il quadro elettrico coi tubi; in mezzo il ponte, e il posto dell'auto libero.
Modelli: Poly Haven (CC0) e Sketchfab (CC-BY), elenco e autori in Tools/sorgenti/officina_interno/LEGGIMI.md. Figure: officina_texture.py.

L'auto sta nell'origine col muso verso +Y; la serranda è sulla parete a -Y. Il centro (fra le colonne del ponte e fino alla serranda) resta
libero: ci passa l'auto. In alto sulla parete di fondo, a x -2,2, il gioco appende l'insegna dell'officina: lì non si mette niente.

Prima i modelli: git lfs pull --include="Tools/ref_models/**" (Poly Haven glTF 1k in polyhaven/<id>/, Sketchfab glb in sketchfab/<nome>/).
    python3 Tools/modelli/officina_texture.py                         # le figure (serve Pillow)
    blender -b --python Tools/modelli/officina.py                     # esporta e fa le anteprime
    blender -b --python Tools/modelli/officina.py -- --piccole -v1    # prova veloce: luce grezza, solo la veduta 1
    blender -b --python Tools/modelli/officina.py -- --insegna <png>  # con l'insegna nelle anteprime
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
import sala_slot as SL  # noqa: E402
import tabacchi as TB  # noqa: E402
import apri_stanze  # noqa: E402
from _comune import RADICE, _collega, box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo, uv_cubo  # noqa: E402
from negozio import T, quadro, tornito  # noqa: E402
from officina_texture import CARTELLI, STANZA  # noqa: E402

SORGENTI = os.path.join(RADICE, "Tools", "ref_models", "polyhaven")
SORGENTI_SKETCHFAB = os.path.join(RADICE, "Tools", "ref_models", "sketchfab")
CARTELLA_TEX = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Textures", "props")
LARGA, LUNGA, ALTA = 11.0, 13.0, 4.4
X, Y = LARGA / 2, LUNGA / 2
PONTE_X = 1.72   # le colonne del ponte, ai lati dell'auto
NEON = [(x, y) for x in (-2.7, 2.7) for y in (-4.0, 0.0, 4.0)]
LAMPADE = [(-4.75, 0.8), (-4.75, 2.6), (-4.75, -2.2)]


# ------------------------------------------------------------------ arredi scaricati (come sala_slot.py)

_modelli = {}


def immagine_base(mat):
    """La texture del colore base (Principled BSDF -> Base Color)."""
    if not mat or not mat.use_nodes:
        return None
    for nodo in mat.node_tree.nodes:
        if nodo.type == "BSDF_PRINCIPLED":
            for link in nodo.inputs["Base Color"].links:
                if link.from_node.type == "TEX_IMAGE":
                    return link.from_node.image
    return None


def _sorgente(pid):
    for f in (os.path.join(SORGENTI, pid, "model.gltf"), os.path.join(SORGENTI_SKETCHFAB, pid, "model.glb")):
        if os.path.exists(f):
            return f
    raise FileNotFoundError(pid)


def arredo(pid, tris, lato, pos, rot=0.0, misure=None, larghezza=None, filtro=None, sdraiato=False, a_muro=False, ritto=False, scala=1.0, inclina=0.0, luce=None, schiarisce=1.0):
    """Una copia di un modello scaricato: alleggerito (tris facce), texture ridotta a lato px, appoggiato in pos
    (centro della base) e girato di rot attorno a Z. misure: (x, y, z) in metri dopo averlo girato;
    larghezza: riscalato in proporzione perché sia largo tot metri lungo X (prima di girarlo);
    a_muro: pos è il punto del retro (y minimo prima di girarlo); sdraiato: coricato sul fianco; ritto: un attrezzo
    disteso lungo y messo in piedi; inclina: radianti verso il muro; luce: il materiale acceso della lampadina (se no il vetro sparisce)."""
    if pid not in _modelli:
        prima = set(bpy.context.scene.objects)
        bpy.ops.import_scene.gltf(filepath=_sorgente(pid))
        nuovi = [o for o in bpy.context.scene.objects if o not in prima]
        for o in nuovi:   # i glb di Sketchfab hanno vuoti genitori scalati: tieni la posizione vera prima di toglierli
            if o.type == "MESH":
                mw = o.matrix_world.copy()
                o.parent = None
                o.matrix_world = mw
                if mw.determinant() < 0:                                  # i pezzi specchiati (mezzo ponte) avrebbero le facce al rovescio
                    if o.data.users > 1:
                        o.data = o.data.copy()
                    o.data.flip_normals()
        for o in list(nuovi):
            if o.type != "MESH" or (filtro and not filtro(o)):
                nuovi.remove(o)
                bpy.data.objects.remove(o, do_unlink=True)
        bpy.ops.object.select_all(action="DESELECT")
        for o in nuovi:
            o.select_set(True)
        bpy.context.view_layer.objects.active = nuovi[0]
        if len(nuovi) > 1:
            bpy.ops.object.join()
        ob = bpy.context.view_layer.objects.active
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        if ob.data.shape_keys:
            ob.shape_key_clear()   # con le chiavi di forma il Decimate non si applica
        if len(ob.data.polygons) > tris:
            mod = ob.modifiers.new("dec", "DECIMATE")
            mod.ratio = max(0.01, tris / len(ob.data.polygons))
            bpy.ops.object.modifier_apply(modifier="dec")
        os.makedirs(CARTELLA_TEX, exist_ok=True)
        for i, mat in enumerate(ob.data.materials):
            low = mat.name.lower()
            if "glass" in low or "bulb" in low or "emis" in low:
                mat.name = "via_vetro"                                    # acceso se è una lampada, se no si toglie: i vetri in gioco vengono opachi
                continue
            img = immagine_base(mat)
            nome_tex = f"off_{pid.lower()}_{i}"
            if mat.use_nodes:
                for nodo in mat.node_tree.nodes:
                    if nodo.type == "BSDF_PRINCIPLED":   # il colore pieno, per i materiali senza texture
                        mat.diffuse_color = nodo.inputs["Base Color"].default_value
            mat.name = nome_tex
            if img:
                img = img.copy()
                img.scale(lato, lato)
                if schiarisce != 1.0:
                    px = np.array(img.pixels[:]).reshape(-1, 4)
                    px[:, :3] = np.clip(px[:, :3] * schiarisce + 0.02, 0, 1)
                    img.pixels = px.ravel()
                img.filepath_raw = os.path.join(CARTELLA_TEX, nome_tex + ".png")
                img.file_format = "PNG"
                img.save()
                mat["tex"] = "props/" + nome_tex
        ob.name = "sorgente_" + pid
        _modelli[pid] = ob
    src = _modelli[pid]
    ob = bpy.data.objects.new(pid, src.data.copy())
    _collega(ob)
    me = ob.data

    def scatola():
        pts = [v.co for v in me.vertices]
        return (Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts))),
                Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts))))
    vetri = [i for i, m in enumerate(me.materials) if m.name.startswith("via_")]
    if luce:
        for i in vetri:
            me.materials[i] = luce
    elif vetri:
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index in vetri], context="FACES")
        bm.to_mesh(me)
        bm.free()
    if sdraiato or ritto:
        me.transform(Matrix.Rotation(math.pi / 2, 4, "X"))
    mn, mx = scatola()
    k = scala * (larghezza / (mx.x - mn.x) if larghezza else 1.0)
    me.transform(Matrix.Translation((-(mn.x + mx.x) / 2, -mn.y if a_muro else -(mn.y + mx.y) / 2, -mn.z)))
    # prima i quarti di giro e le misure (così non si deforma), poi il poco che resta della rotazione
    quarti = round(rot / (math.pi / 2)) * (math.pi / 2)
    me.transform(Matrix.Rotation(quarti, 4, "Z") @ Matrix.Rotation(inclina, 4, "X") @ Matrix.Scale(k, 4))
    if misure:
        mn, mx = scatola()
        d = mx - mn
        me.transform(Matrix.Diagonal((misure[0] / d.x, misure[1] / d.y, misure[2] / d.z, 1.0)))
        mn, mx = scatola()
        me.transform(Matrix.Translation((-(mn.x + mx.x) / 2, -mn.y if a_muro else -(mn.y + mx.y) / 2, -mn.z)))
    me.transform(Matrix.Translation(pos) @ Matrix.Rotation(rot - quarti, 4, "Z"))
    return ob


# ------------------------------------------------------------------ pezzi fatti qui

def tavolozza():
    c = {"ferro": (92, 96, 100), "trave": (120, 62, 48), "nero": (30, 30, 32), "acciaio": (132, 136, 142), "grigio": (150, 152, 150), "giallo": (206, 158, 42), "rosso": (176, 36, 32), "blu": (38, 72, 126),
         "verde": (62, 96, 78), "bianco": (226, 220, 204), "cartone": (176, 134, 86), "cartone2": (156, 116, 72), "legno": (124, 86, 52), "carta": (232, 226, 208), "caffe": (66, 36, 22), "scrivania": (104, 112, 104)}
    M = {k: materiale("off_" + k, srgb(*v)) for k, v in c.items()}
    for k in ("terra", "parete", "lamiera", "cartelli", "calendario"):
        M[k] = N.tex("off_t_" + k, "off_" + k)
    M["noce"] = N.tex("off_t_noce", "tab_noce")
    for k, v in (("tubo", (255, 250, 236)), ("lampada", (255, 214, 140)), ("spia", (90, 255, 120))):
        M["neon_" + k] = materiale("neon_" + k, srgb(*v), emissione=srgb(*v))
    return M


def riquadro(nome, da=0.0, a=1.0):
    x, y, w, h = CARTELLI[nome]
    e = 0.7
    return ((x + w * da + e) / 1024, 1 - (y + h - e) / 512, (x + w * a - e) / 1024, 1 - (y + e) / 512)


def figura(M, nome, centro, l, verso, h=None, pende=0.0):
    _, _, w, a = CARTELLI[nome]
    return quadro("fig_" + nome, centro, l, h or l * a / w, M["cartelli"], verso, riquadro(nome), pende)


def disteso(M, mat, x, y, z, l, p, rz):
    """Un foglio su un piano."""
    o = quadro("foglio", (0, 0, 0), l, p, M[mat], "-y")
    o.data.transform(T(x, y, z, 0, 0, rz) @ Matrix.Rotation(-math.pi / 2, 4, "X"))


def targa(M, nome, centro, l, verso, mat="nero", spesso=0.015, bordo=0.02):
    """Un cartello col suo fondo, appeso al muro: centro = il punto del muro."""
    _, _, w, a = CARTELLI[nome]
    h = l * a / w
    cx, cy, cz = centro
    dx, dy = {"-y": (0, -1), "+y": (0, 1), "+x": (1, 0), "-x": (-1, 0)}[verso]
    box("targa", (cx + dx * spesso / 2, cy + dy * spesso / 2, cz - h / 2 - bordo), (spesso if dx else l + 2 * bordo, l + 2 * bordo if dx else spesso, h + 2 * bordo), M[mat])
    figura(M, nome, (cx + dx * (spesso + 0.002), cy + dy * (spesso + 0.002), cz), l, verso)


def gira(ob, m):
    ob.data.transform(m @ ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    return ob


def sotto(x, y, da):
    """La quota della prima cosa che si incontra scendendo da z = da: ci si appoggia sopra il resto."""
    bpy.context.view_layer.update()
    ok, p, *_ = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), (x, y, da), (0, 0, -1), distance=da + 1)
    return p.z if ok else 0.0


def scatola(M, x, y, z, d, etichetta=None, mat="cartone", rz=0.0):
    """Una scatola di cartone; l'etichetta riempie il davanti (-y)."""
    gira(box("scatola", (0, 0, 0), d, M[mat]), T(x, y, z, 0, 0, rz))
    if etichetta:
        o = figura(M, etichetta, (0, -d[1] / 2 - 0.003, d[2] / 2), d[0] * 0.98, "-y", h=d[2] * 0.96)
        o.data.transform(T(x, y, z, 0, 0, rz))


def latta(M, x, y, z, rz=0.0, k=1.0):
    """La latta d'olio da quattro chili, col tappo."""
    scatola(M, x, y, z, (0.17 * k, 0.1 * k, 0.24 * k), "latta", "rosso", rz)
    gira(cilindro("tappo", (0.05 * k, 0, 0.24 * k), 0.018 * k, 0.025 * k, M["nero"], lati=8), T(x, y, z, 0, 0, rz))


def barattolo(M, x, y, z, quale, r=0.06, h=0.13):
    u0, v0, u1, v1 = riquadro("barattolo", quale / 4 + 0.01, quale / 4 + 0.24)
    tornito("barattolo_corpo", [(r, 0), (r, h)], M["cartelli"], T(x, y, z, 0, 0, 2.2 + quale), 12, (u0, v0, (u1 - u0), v1 - v0))
    tornito("barattolo_orlo", [(r * 1.03, h - 0.004), (r * 1.03, h + 0.006), (r * 0.9, h + 0.006), (r * 0.88, h - 0.001), (0.0, h - 0.001)], M["acciaio"], T(x, y, z), 12)


def batteria(M, x, y, z, rz=0.0):
    scatola(M, x, y, z, (0.25, 0.17, 0.17), "batteria", "nero", rz)
    for s, m in ((-0.08, "rosso"), (0.08, "acciaio")):
        gira(cilindro("polo", (s, 0.03, 0.17), 0.012, 0.02, M[m], lati=8), T(x, y, z, 0, 0, rz))


def trave_ferro(M, y):
    """Una trave a doppia T da parete a parete."""
    z = ALTA - 0.36
    for dz, l, h in ((0.0, 0.2, 0.022), (0.022, 0.02, 0.256), (0.278, 0.2, 0.022)):
        box("trave", (0, y, z + dz), (LARGA, l, h), M["trave"])
    for x in (-X + 0.06, X - 0.06):
        box("trave_piastra", (x, y, z - 0.16), (0.12, 0.26, 0.16), M["trave"])


def guscio(M):
    N._uv(box("pavimento", (0, 0, -0.3), (STANZA[0], STANZA[1], 0.3), M["terra"]), lambda n, co: (co.x / STANZA[0] + 0.5, co.y / STANZA[1] + 0.5))
    for nome, c, d, k in (("parete_sx", (-X - 0.15, 0, 0), (0.3, LUNGA + 0.6, ALTA), 0.3), ("parete_dx", (X + 0.15, 0, 0), (0.3, LUNGA + 0.6, ALTA), 0.0),
                          ("parete_fondo", (0, Y + 0.15, 0), (LARGA, 0.3, ALTA), 0.15), ("parete_ingresso", (0, -Y - 0.15, 0), (LARGA, 0.3, ALTA), 0.55)):
        N._uv(box(nome, c, d, M["parete"]), lambda n, co, k=k: ((co.y if abs(n.x) > 0.5 else co.x) / 8.8 + k, co.z / ALTA))
    N._uv(box("soffitto", (0, 0, ALTA), (STANZA[0], STANZA[1], 0.3), M["lamiera"]), lambda n, co: (co.x, co.y / 2.2))
    for y in (-4.9, -1.9, 2.0, 5.0):
        trave_ferro(M, y)
    for x in (-3.9, -1.3, 1.3, 3.9):                                      # gli arcarecci che reggono la lamiera
        box("arcareccio", (x, 0, ALTA - 0.06), (0.06, LUNGA, 0.06), M["trave"])
    for x, y in NEON:                                                     # i neon appesi alle catene, due tubi l'uno
        z = ALTA - 0.78
        box("plafoniera", (x, y, z), (0.2, 1.55, 0.05), M["bianco"])
        for s in (-0.055, 0.055):
            box("neon", (x + s, y, z - 0.035), (0.035, 1.42, 0.033), M["neon_tubo"])
        for s in (-0.6, 0.6):
            box("catena", (x, y + s, z + 0.05), (0.012, 0.012, 0.73), M["nero"])
    for a in (-1, 1):                                                     # il cavo che le collega
        box("cavo_neon", (a * 2.7, 0, ALTA - 0.085), (0.025, 8.2, 0.025), M["nero"])
    # la griglia di scolo in mezzo alla zebratura
    box("griglia_fondo", (0, 4.6, 0.001), (2.5, 0.34, 0.006), M["nero"])
    for k in range(25):
        box("griglia", (-1.2 + k * 0.1, 4.6, 0.007), (0.035, 0.3, 0.012), M["ferro"])


def parete_ingresso(M):
    arredo("rollershutter_door", 400, 256, (0, -Y + 0.02, 0), larghezza=3.8, a_muro=True, filtro=lambda o: not o.name.endswith("graffiti"))
    for x in (-1.98, 1.98):
        box("guida", (x, -Y + 0.08, 0), (0.12, 0.16, 3.25), M["ferro"])
        for k in range(4):                                                # il giallo e nero agli stipiti
            quadro("stipite", (x, -Y + 0.163, 0.22 + k * 0.32), 0.12, 0.32, M["cartelli"], "+y", riquadro("piano", 0.0, 0.065))
    box("cassonetto", (0, -Y + 0.2, 3.25), (4.2, 0.4, 0.42), M["ferro"])
    figura(M, "piano", (0, -Y + 0.404, 3.46), 2.2, "+y")
    box("motore", (2.3, -Y + 0.2, 3.3), (0.36, 0.26, 0.26), M["nero"])
    box("pulsantiera", (2.45, -Y + 0.04, 1.3), (0.12, 0.08, 0.22), M["giallo"])
    for z, m in ((1.45, "verde"), (1.38, "rosso")):
        gira(cilindro("pulsante", (0, 0, 0), 0.022, 0.03, M[m], lati=8), T(2.45, -Y + 0.08, z, -math.pi / 2))
    box("canalina", (2.45, -Y + 0.02, 1.52), (0.035, 0.035, 1.8), M["grigio"])
    targa(M, "olio", (-2.95, -Y, 2.25), 0.72, "+y")
    targa(M, "rally", (-4.0, -Y, 2.25), 0.72, "+y")
    targa(M, "fumo", (3.1, -Y, 2.0), 0.34, "+y", "bianco")
    targa(M, "testa", (3.1, -Y, 1.55), 0.34, "+y")
    arredo("korean_fire_extinguisher_01", 320, 128, (-2.35, -Y + 0.16, 0.0), rot=0.3)
    m = T(-3.45, -Y + 0.34, 0, 0.16, 0, 0.1)                               # la scopa appoggiata al muro
    gira(box("scopa", (0, 0, 0.1), (0.3, 0.06, 0.05), M["rosso"]), m)
    gira(box("setole", (0, 0, 0), (0.32, 0.08, 0.1), M["giallo"]), m)
    gira(cilindro("manico", (0, 0, 0.14), 0.013, 1.3, M["legno"], lati=8), m)
    arredo("wooden_ladder", 500, 128, (4.55, -Y + 0.6, 0), rot=0.25, scala=1.25)


ATTREZZI = (("bolt_cutters_01", -3.02, 2.3, 220, {}), ("pipe_wrench", -2.8, 2.26, 200, {}), ("cross_pein_hammer", -2.6, 2.28, 140, {}), ("combination_wrench", -2.44, 2.28, 120, {"ritto": True}),
            ("combination_wrench", -2.34, 2.28, 120, {"ritto": True, "scala": 0.85}), ("combination_wrench", -2.25, 2.28, 120, {"ritto": True, "scala": 0.72}), ("adjustable_wrench", -2.12, 2.26, 160, {}),
            ("tongue_groove_pliers", -1.97, 2.26, 160, {"ritto": True}), ("pliers", -1.84, 2.26, 160, {}), ("screwdrivers_02", -1.69, 2.28, 220, {"ritto": True}), ("ratchet_wrench", -1.52, 2.26, 180, {}),
            ("rusted_hacksaw", -2.0, 1.78, 220, {}), ("adjustable_wrench", -2.55, 1.84, 160, {"scala": 1.3}), ("cross_pein_hammer", -1.45, 1.86, 140, {"scala": 0.8}), ("pliers", -2.38, 1.8, 160, {}))


def parete_sinistra(M, r):
    x = -X
    arredo("banco_officina", 1300, 256, (x + 0.42, 1.7, 0), rot=math.pi / 2, misure=(0.8, 3.7, 1.75))
    arredo("sgabello_meccanico", 300, 128, (x + 1.3, 0.9, 0), rot=0.6, misure=(0.42, 0.42, 0.5))
    arredo("carrello_rosso", 600, 128, (-3.05, -0.6, 0), rot=-0.35, misure=(0.5, 0.95, 0.85))
    arredo("pannello_forato", 24, 256, (x + 0.03, -2.2, 1.35), rot=math.pi, misure=(0.04, 2.0, 1.15))
    for pid, y, cima, tris, come in ATTREZZI:                             # appesi per la testa, ognuno al suo chiodo
        ob = arredo(pid, tris, 128, (x + 0.055, y, 0), rot=math.pi / 2, a_muro=False, **come)
        alto = max(v.co.z for v in ob.data.vertices)
        largo = min(v.co.x for v in ob.data.vertices)
        ob.data.transform(Matrix.Translation((x + 0.052 - largo, 0, cima + 0.08 - alto)))
        gira(cilindro("chiodo", (0, 0, 0), 0.006, 0.05, M["acciaio"], lati=6), T(x + 0.045, y, cima + 0.06, 0, math.pi / 2))
    for k in range(3):                                                    # la cassettiera lunga sotto il pannello
        yy = -2.2 + (k - 1) * 0.62
        box("cassettiera", (x + 0.3, yy, 0.1), (0.52, 0.61, 0.76), M["rosso"])
        for j, (z, h) in enumerate(((0.12, 0.26), (0.39, 0.2), (0.6, 0.11), (0.72, 0.11))):
            box("cassetto", (x + 0.567, yy, z), (0.016, 0.57, h), M["rosso"])
            box("maniglia", (x + 0.582, yy, z + h - 0.035), (0.016, 0.5, 0.018), M["acciaio"])
    box("cassettiera_piede", (x + 0.29, -2.2, 0), (0.44, 1.76, 0.1), M["nero"])
    box("cassettiera_piano", (x + 0.3, -2.2, 0.86), (0.58, 1.92, 0.035), M["nero"])
    z = 0.895
    arredo("metal_tool_chest", 700, 256, (x + 0.3, -1.66, z), rot=math.pi / 2, larghezza=0.62)
    arredo("metal_toolbox", 520, 128, (x + 0.3, -2.75, z), rot=math.pi / 2 + 0.1)
    arredo("small_oil_can_01", 260, 128, (x + 0.36, -2.28, z), rot=0.7)
    arredo("metal_jerrycan", 260, 128, (x + 0.35, -3.35, 0), rot=0.4)
    # sul banco: il trapano, latte, spray, stracci
    for pid, y, tris, rz, k in (("drill_press_01", 3.15, 1500, math.pi / 2, 0.78), ("oil_tin", 2.15, 220, 0.4, 1.0), ("spray_paint_bottles", 1.9, 300, math.pi / 2, 1.0), ("can_rusted", 0.55, 120, 0, 1.0)):
        arredo(pid, tris, 256 if pid.startswith("drill") else 128, (x + 0.42, y, sotto(x + 0.55, y, 1.25)), rot=rz, scala=k)
    zb = sotto(x + 0.6, 1.3, 1.25)
    for k in range(3):
        disteso(M, ("carta", "blu", "carta")[k], x + 0.56, 1.05 + k * 0.19, zb + 0.004 + k * 0.002, 0.21, 0.3, r.uniform(-0.5, 0.5))
    for xx, yy in LAMPADE:                                                # le lampade basse col loro cavo
        arredo("hanging_industrial_lamp", 420, 128, (xx, yy, 2.6), luce=M["neon_lampada"])
        cilindro("lampada_cavo", (xx, yy, 3.9), 0.008, ALTA - 3.9, M["nero"], lati=6)
    quadro("calendario", (x + 0.008, -0.75, 1.9), 0.42, 0.63, M["calendario"], "+x")
    targa(M, "orologio", (x, 1.7, 2.95), 0.46, "+x", "blu", 0.05, 0.0)
    for k, n in enumerate(("targa1", "targa2", "targa3")):                # le targhe vecchie sopra il pannello
        targa(M, n, (x, -2.85 + k * 0.62, 2.82 + (k % 2) * 0.06), 0.5, "+x", "ferro", 0.01, 0.008)
    targa(M, "credito", (x, 3.95, 2.2), 0.8, "+x", "legno", 0.02)
    # la scrivania di chi comanda, vicino alla serranda
    yy = -5.05
    for s in (-0.48, 0.48):
        box("scrivania_cassetti", (x + 0.38, yy + s, 0.08), (0.6, 0.36, 0.64), M["scrivania"])
        box("scrivania_piede", (x + 0.38, yy + s, 0), (0.54, 0.3, 0.08), M["nero"])
        for k in range(3):
            box("cassetto", (x + 0.686, yy + s, 0.11 + k * 0.2), (0.014, 0.33, 0.185), M["scrivania"])
            box("maniglia", (x + 0.698, yy + s, 0.19 + k * 0.2), (0.014, 0.12, 0.02), M["acciaio"])
    uv_cubo(box("scrivania_piano", (x + 0.39, yy, 0.72), (0.72, 1.42, 0.035), M["noce"]), 1.1)
    z = 0.755
    arredo("boombox", 420, 128, (x + 0.2, yy + 0.38, z), rot=math.pi / 2, scala=0.75)
    for k in range(5):
        disteso(M, "carta", x + 0.42 + r.uniform(-0.06, 0.06), yy - 0.1 + r.uniform(-0.08, 0.08), z + 0.003 + k * 0.0025, 0.21, 0.3, math.pi / 2 + r.uniform(-0.5, 0.5))
    for k in range(6):
        gira(box("fatture", (0, 0, 0), (0.22, 0.31, 0.014), M[("carta", "giallo", "carta", "rosso", "carta", "blu")[k]]), T(x + 0.28, yy - 0.5, z + k * 0.014, 0, 0, math.pi / 2 + r.uniform(-0.15, 0.15)))
    SL.tazzina({"bianco": M["bianco"], "caffe": M["caffe"]}, x + 0.56, yy + 0.18, z)
    box("telefono", (x + 0.52, yy - 0.5, z), (0.2, 0.17, 0.06), M["rosso"])
    gira(box("cornetta", (0, 0, 0), (0.06, 0.24, 0.045), M["rosso"]), T(x + 0.47, yy - 0.5, z + 0.065))
    SL.sgabello({"cromo": M["acciaio"], "pelle": M["verde"], "ottone": M["nero"]}, x + 1.15, yy + 0.05, 0.5, -math.pi / 2 - 0.3)
    targa(M, "tariffe", (x, yy + 0.45, 1.95), 0.72, "+x", "legno", 0.02, 0.025)
    targa(M, "diploma", (x, yy - 0.33, 2.1), 0.46, "+x", "legno", 0.02)
    targa(M, "foto", (x, yy - 0.42, 1.66), 0.34, "+x", "legno", 0.02)


def scaffale(M, r):
    """Lo scaffale di fondo, pieno: sotto le batterie e le taniche, poi olio, ricambi, vernici, e in cima gli scatoloni."""
    ob = arredo("steel_frame_shelves_01", 700, 256, (0.75, Y - 0.05, 0), rot=math.pi, larghezza=2.4, a_muro=True)
    fa = Matrix.Diagonal((1, 0.6, 0.62, 1))                               # il modello sarebbe alto 4,7 m e fondo più di un metro
    ob.data.transform(Matrix.Translation((0, Y - 0.05, 0)) @ fa @ Matrix.Translation((0, 0.05 - Y, 0)))
    y0, y1 = min(v.co.y for v in ob.data.vertices), max(v.co.y for v in ob.data.vertices)
    ym, cima = (y0 + y1) / 2, max(v.co.z for v in ob.data.vertices)
    piani, z = [], cima + 0.1
    while z > 0.05 and len(piani) < 8:
        z = sotto(0.5, ym, z - 0.06)
        if z > 0.02:
            piani.append(z)
    piani.sort()
    piani = [z for z, su in zip(piani, piani[1:] + [9]) if su - z > 0.4][:4]
    print("RIPIANI", [round(p, 2) for p in piani], "profondo", round(y1 - y0, 2), "alto", round(cima, 2))
    sx, dx = 0.75 - 1.05, 0.75 + 1.05
    fy = y0 + 0.17
    def fila(z, che):
        if che == "batterie":
            for k in range(4):
                batteria(M, sx + 0.16 + k * 0.29, fy, z, r.uniform(-0.06, 0.06))
            for k in range(3):
                batteria(M, sx + 0.3 + k * 0.29, fy + 0.01, z + 0.192, r.uniform(-0.06, 0.06))
            arredo("plastic_jerrycan", 300, 128, (dx - 0.52, ym, z), rot=0.2)
            arredo("plastic_jerrycan", 300, 128, (dx - 0.17, ym, z), rot=-0.15)
        elif che == "olio":
            for k in range(7):
                latta(M, sx + 0.1 + k * 0.19, fy - 0.03, z, r.uniform(-0.08, 0.08))
            for k in range(5):
                latta(M, sx + 0.19 + k * 0.19, fy - 0.02, z + 0.242, r.uniform(-0.05, 0.05))
            for k in range(7):
                barattolo(M, dx - 0.68 + (k % 4) * 0.14 + (k // 4) * 0.07, fy - 0.02, z + (k // 4) * 0.138, (k * 3) % 4)
        elif che == "ricambi":
            for k in range(6):
                scatola(M, sx + 0.16 + k * 0.345, fy + 0.02, z, (0.32, 0.28, 0.205), ("filtri", "freni", "cinghie", "lampadine", "filtri", "freni")[k], rz=r.uniform(-0.05, 0.05))
                if k not in (2, 5):
                    scatola(M, sx + 0.17 + k * 0.345, fy + 0.03, z + 0.207, (0.3, 0.26, 0.19), ("cinghie", "filtri", "", "freni", "lampadine", "")[k], rz=r.uniform(-0.08, 0.08))
        else:
            for k, (d, m) in enumerate((((0.62, 0.38, 0.36), "cartone"), ((0.5, 0.4, 0.44), "cartone2"), ((0.56, 0.36, 0.3), "cartone"))):
                scatola(M, sx + 0.32 + k * 0.66, ym, z, d, None, m, r.uniform(-0.1, 0.1))
                gira(box("nastro_scatola", (0, 0, d[2]), (d[0] + 0.004, 0.05, 0.002), M["giallo"]), T(sx + 0.32 + k * 0.66, ym, z))
    for z, che in zip(piani, ("batterie", "olio", "ricambi", "scatoloni")):
        fila(z, che)


def parete_fondo(M, r):
    arredo("banco_vecchio", 1100, 256, (-2.4, Y - 0.5, 0), rot=0, misure=(1.9, 0.9, 1.62))
    zb = sotto(-2.0, Y - 0.72, 1.2)
    arredo("bench_vice_01", 700, 128, (-1.75, Y - 0.72, sotto(-1.75, Y - 0.72, 1.2)), rot=0, scala=1.1, filtro=lambda o: o.name != "Icosphere")
    arredo("can_rusted", 120, 128, (-3.1, Y - 0.6, zb), rot=1)
    for k in range(3):
        barattolo(M, -2.9 + k * 0.15, Y - 0.62 - (k % 2) * 0.05, zb, k)
    scaffale(M, r)
    arredo("gru_motori", 1100, 256, (-X + 1.2, Y - 1.6, 0), rot=math.pi * 0.75, misure=(1.1, 1.7, 1.95))
    arredo("old_military_compressor", 900, 256, (2.75, Y - 0.6, 0), rot=math.pi)
    y = Y - 0.06                                                          # il tubo dell'aria arrotolato al gancio
    for k in range(5):
        a = SL.anello("tubo_aria", (0, 0, 0), 0.2 + 0.006 * k, 0.014, M["giallo"], 20)
        a.data.transform(T(2.3, y - 0.01 - 0.022 * k, 1.9, math.pi / 2, 0, 0))
    box("gancio", (2.3, Y - 0.08, 2.06), (0.06, 0.16, 0.05), M["ferro"])
    tubo("tubo_aria_scende", [(2.12, y, 1.82), (2.05, y, 1.4), (2.08, y - 0.06, 0.9), (2.3, y - 0.2, 0.6), (2.55, y - 0.35, 0.62)], [0.014] * 5, M["giallo"], 6)
    figura(M, "gomme", (3.45, Y - 0.006, 2.35), 0.78, "-y")
    targa(M, "fumo", (4.35, Y, 2.3), 0.42, "-y", "bianco")
    for pid, x, yy, rz in (("fusto_blu", X - 0.5, Y - 0.5, 0.0), ("fusto_rosso", X - 1.15, Y - 0.45, 1.2), ("fusto_blu", X - 0.5, Y - 1.15, 2.1), ("barrel_03", X - 1.8, Y - 0.5, 0.5)):
        arredo(pid, 360, 128, (x, yy, 0), rot=rz, misure=(0.6, 0.6, 0.88))


def parete_destra(M):
    arredo("portagomme", 900, 256, (X - 0.45, 1.6, 0), rot=0, misure=(0.85, 2.5, 2.4), schiarisce=1.7)
    figura(M, "dipinta", (X - 0.006, 0.9, 3.25), 5.4, "-x")
    for (x, y, n) in ((X - 0.55, -0.6, 4), (X - 1.25, -0.9, 2)):
        for i in range(n):
            arredo("old_tyre", 420, 128, (x + 0.02 * (i % 2), y, i * 0.165), rot=i * 0.7, sdraiato=True, schiarisce=1.9)
    for y in (-1.8, -2.35):
        arredo("old_tyre", 420, 128, (X - 0.5, y, 0), rot=math.pi / 2 + 0.25, schiarisce=1.9)           # in piedi, appoggiate al muro
    arredo("rusted_wheel_rim_01", 300, 128, (X - 0.6, 3.6, 0), sdraiato=True)
    for y, z in ((-1.55, 2.0), (-2.15, 2.0), (-1.85, 2.5)):                # i cerchi appesi
        arredo("rusted_wheel_rim_01", 300, 128, (X - 0.1, y, z - 0.2), rot=math.pi / 2)
    arredo("portable_welding_cart", 1300, 256, (X - 0.6, -3.35, 0), rot=-math.pi / 2)
    # il quadro elettrico, coi tubi che salgono al tetto
    y = -4.6
    box("quadro_elettrico", (X - 0.09, y, 1.35), (0.18, 0.62, 0.86), M["grigio"])
    box("quadro_sportello", (X - 0.187, y, 1.39), (0.014, 0.56, 0.78), M["grigio"])
    box("quadro_maniglia", (X - 0.2, y + 0.22, 1.74), (0.02, 0.03, 0.1), M["nero"])
    for k, m in enumerate(("neon_spia", "rosso", "giallo")):
        gira(cilindro("spia", (0, 0, 0), 0.018, 0.02, M[m], lati=8), T(X - 0.192, y - 0.16 + k * 0.08, 2.05, 0, -math.pi / 2))
    figura(M, "testa", (X - 0.196, y, 1.7), 0.24, "-x")
    for k in range(3):
        box("canalina", (X - 0.025, y - 0.16 + k * 0.1, 2.21), (0.035, 0.035, ALTA - 2.25), M["grigio"])
    box("canalina", (X - 0.025, (y + 2.9) / 2 + 0.1, 2.72), (0.035, 2.9 - y, 0.035), M["grigio"])
    for yy in (-3.9, -0.4, 2.85):
        box("presa", (X - 0.03, yy, 2.62), (0.07, 0.14, 0.1), M["blu"])


def cric(M, x, y, rz):
    """Il cric a carrello: due fianchi rossi, ruote, il piattello e la leva lunga tirata su."""
    m = T(x, y, 0, 0, 0, rz)
    for s in (-0.11, 0.11):
        gira(box("cric_fianco", (0, s, 0.05), (0.62, 0.014, 0.1), M["rosso"]), m)
        gira(box("cric_dietro", (-0.2, s, 0.15), (0.2, 0.014, 0.05), M["rosso"]), m)
        for xx, r in ((0.27, 0.045), (-0.27, 0.035)):
            gira(cilindro("cric_ruota", (0, 0, 0), r, 0.035, M["nero"], lati=12), m @ T(xx, s * 1.25 + 0.0175, r, math.pi / 2))
    gira(box("cric_braccio", (0, 0, 0), (0.4, 0.09, 0.05), M["ferro"]), m @ T(0.07, 0, 0.09, 0, -0.12))
    gira(box("cric_pompa", (-0.2, 0, 0.06), (0.2, 0.15, 0.1), M["ferro"]), m)
    tornito("cric_piattello", [(0.03, 0), (0.03, 0.03), (0.055, 0.045), (0.055, 0.06), (0.0, 0.055)], M["acciaio"], m @ T(0.25, 0, 0.14), 12)
    gira(cilindro("cric_leva", (0, 0, 0), 0.016, 0.95, M["acciaio"], lati=8), m @ T(-0.24, 0, 0.16, 0, -0.75))
    gira(cilindro("cric_manico", (0, 0, 0.8), 0.021, 0.16, M["nero"], lati=8), m @ T(-0.24, 0, 0.16, 0, -0.75))


def interno(M):
    r = random.Random(5)
    guscio(M)
    parete_ingresso(M)
    parete_sinistra(M, r)
    parete_fondo(M, r)
    parete_destra(M)
    # il ponte a due colonne, ai lati dell'auto (bracci a terra, verso il centro), e quello che sta a terra attorno
    arredo("ponte_due_colonne", 2200, 256, (0, 0.2, 0), larghezza=2 * PONTE_X + 0.5)     # in proporzione: alto ~3,2 m
    arredo("carrellino_meccanico", 500, 128, (2.9, 0.4, 0), rot=math.pi / 2 + 0.2, misure=(0.46, 1.0, 0.12))
    cric(M, -2.95, 2.5, 0.8)
    arredo("tool_cart", 800, 256, (3.0, -4.6, 0), rot=0.5)
    z = sotto(3.0, -4.6, 1.6)
    latta(M, 3.0, -4.6, z, 0.9)
    for k in range(3):
        disteso(M, "carta" if k else "blu", 3.05 - k * 0.04, -4.35, z + 0.004 + k * 0.002, 0.2, 0.26, k * 0.7)
    cilindro("secchio", (3.55, -2.75, 0), 0.13, 0.27, M["nero"], lati=14, raggio_alto=0.16)


BIANCA, GIALLA = (1.0, 0.95, 0.84), (1.0, 0.72, 0.4)
LUCI = ([((x, y + d, ALTA - 0.98), 34, BIANCA) for x, y in NEON for d in (-0.4, 0.4)] + [((x, y, 2.56), 11, GIALLA) for x, y in LAMPADE] + [((x, y, ALTA - 0.5), 5, BIANCA) for x, y in NEON])
VEDUTE = (((X - 0.5, -Y + 1.5, 2.6), (-1.7, 1.9, 1.0), 17), ((-X + 2.2, Y - 2.4, 2.4), (2.5, -1.5, 0.6), 16), ((-2.2, -3.6, 1.75), (-X, 0.9, 1.45), 18),
          ((0.9, 2.6, 1.7), (0.1, Y, 1.5), 16), ((-2.5, -2.6, 1.7), (-X, -5.6, 1.2), 18), ((0.2, -1.4, 1.75), (X, -2.6, 1.4), 17))


def insegna_finta(png):
    """Solo per le anteprime: in gioco l'insegna la monta OfficinaGarage.cs (cambia da officina a officina)."""
    m = materiale("finta_insegna", (1, 1, 1))
    nodi, lega = m.node_tree.nodes, m.node_tree.links.new
    e, t = nodi.new("ShaderNodeEmission"), nodi.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(png)
    lega(t.outputs[0], e.inputs[0])
    lega(e.outputs[0], next(n for n in nodi if n.type == "OUTPUT_MATERIAL").inputs[0])
    e.inputs[1].default_value = 0.75
    quadro("finta_insegna", (-2.2, Y - 0.09, 3.2), 3.34, 1.14, m, "-y")


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    SL.sgombera()
    print("PIANI STACCATI", _comune.stacca_piani())
    TB.collega_texture()
    LC.affina(0.25)
    LC.cuoci(LUCI, 32 if "--piccole" in args else 160, forza_luci=1.9)
    print("TRIANGOLI", N.dividi())
    esporta_prop("officina_interno")
    apri_stanze.apri("officina_interno")                # la porta vera la mette il gioco: World/StanzeVere.cs
    if "--senza-anteprima" not in args:
        LC.anteprima()
        if "--insegna" in args:
            insegna_finta(args[args.index("--insegna") + 1])
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"officina_interno_{k + 1}", da, verso, lente, [], 16, 1280, 720)
