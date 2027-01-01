"""
Interno della Sala Slot SalentoBet (oggetto unico "sala_slot_interno", JSON leggero + texture, luce già cotta nei vertici): ci si entra a piedi
dalla porta della sala, come negli interni di GTA (SalaSlotInterno.cs). Centro scommesse di oggi coi colori del marchio (inventato, niente marchi
veri): rosso, bianco, antracite e doghe di legno. Stanza 9 x 12 m alta 3,4:
- pavimento di gres, zoccolo a doghe col filo di led rosso, pareti intonacate, controsoffitto a quadrotti coi pannelli accesi;
- in fondo la parete di schermi (4 x 2): su tre della riga bassa il gioco mette i suoi (partita, palinsesto, cavalli); sotto il nastro a led;
- al centro due banconi curvi per compilare le schedine, con gli sgabelli;
- a destra la cassa con l'insegna, le poltroncine coi tavolini davanti a due schermi, il distributore e la macchina del caffè;
- a sinistra tre totem, poi l'angolo slot dietro una griglia di listelli: moquette con le tarante, parete imbottita, soffitto basso e luce rossa.
Arredi scaricati (Poly Haven, CC0): modern_arm_chair_01, security_camera_01, WetFloorSign_01, potted_plant_02; cassa_pos da Sketchfab (CC-BY, autore in
Tools/sorgenti/sala_slot_interno/LEGGIMI.md). Tutto il resto è fatto qui; le figure vengono da sala_slot_texture.py.
Le slot non sono qui: sono oggetti a sé coi rulli che girano (Tools/modelli/slot_taranta.py), qui ci sono solo gli sgabelli.

Convenzioni (come Tools/modelli/officina.py): origine al centro del pavimento, la porta d'ingresso sulla parete a -Y,
la parete degli schermi a +Y. In Unity (x, z, y): la porta è a -Z. Le posizioni dei punti dove si gioca sono
ripetute in SalaSlotInterno.cs: se sposti slot, cassa, totem, banconi o schermi, aggiornale anche lì.

    python3 Tools/modelli/sala_slot_texture.py                         # prima le figure (serve Pillow)
    blender -b --python Tools/modelli/sala_slot.py                     # esporta e fa le anteprime (2-3 minuti)
    blender -b --python Tools/modelli/sala_slot.py -- --piccole -v1    # prova veloce: luce grezza, solo la veduta 1
    blender -b --python Tools/modelli/sala_slot.py -- --senza-anteprima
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
from _comune import RADICE, _collega, box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo, uv_cubo  # noqa: E402
from negozio import T, quadro, tornito  # noqa: E402
from sala_slot_texture import CARTELLI, SCHERMI  # noqa: E402

SORGENTI = os.path.join(RADICE, "Tools", "ref_models", "polyhaven")
SORGENTI_SKETCHFAB = os.path.join(RADICE, "Tools", "ref_models", "sketchfab")
CARTELLA_TEX = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Textures", "props")
LARGA, LUNGA, ALTA = 9.0, 12.0, 3.4
X, Y = LARGA / 2, LUNGA / 2

# ---- posizioni usate anche dal gioco (SalaSlotInterno.cs)
TOTEM_Y = [-4.7, -3.9, -3.1]                           # totem sulla parete sinistra (guardano +X)
SLOT_Y = [-1.6 + i * 0.82 for i in range(6)]           # slot sulla parete sinistra, dietro il divisorio
BANCONI = [(0.0, -0.9), (0.0, 1.5)]                    # banconi alti delle schedine (centro), lunghi 2,8 lungo X
ALTO_BANCONE = 1.1
CASSA_Y = (-4.9, -2.1)                                 # bancone della cassa lungo la parete destra
PARETE_X = [-2.43, -0.81, 0.81, 2.43]                  # colonne della parete di schermi
SCHERMO_L, SCHERMO_H = 1.56, 0.88
RIGA_Z = [1.78, 2.74]                                  # centro della riga bassa e di quella alta
# schermi disegnati dal gioco sopra a questi: riga bassa, colonne 0, 1, 2 (partita, palinsesto, cavalli)
# ---- il resto
ANGOLO = (-2.35, 3.1, -2.85)                           # l'angolo slot: da y a y, fin dove arriva in x
PANNELLI = [(x, y) for x in (-2.4, 0.0, 2.4) for y in (-4.5, -1.5, 1.5, 4.5)]
DISTRIBUTORE_Y, CAFFE_Y, CAMBIO_Y = 3.2, 4.06, 3.75


# ------------------------------------------------------------------ arredi scaricati (come officina.py)

_modelli = {}


def immagine_base(mat):
    if not mat or not mat.use_nodes:
        return None
    for nodo in mat.node_tree.nodes:
        if nodo.type == "BSDF_PRINCIPLED":
            for link in nodo.inputs["Base Color"].links:
                if link.from_node.type == "TEX_IMAGE":
                    return link.from_node.image
    return None


def _sorgente(pid):
    """Percorso del modello: Poly Haven (glTF) o Sketchfab (glb, CC-BY: autori in Tools/sorgenti/sala_slot_interno)."""
    for f in (os.path.join(SORGENTI, pid, "model.gltf"), os.path.join(SORGENTI_SKETCHFAB, pid, "model.glb")):
        if os.path.exists(f):
            return f
    raise FileNotFoundError(pid)


def arredo(pid, tris, lato, pos, rot=0.0, scala=1.0, larghezza=None, misure=None, vernice=None):
    """Una copia di un modello scaricato, alleggerito, con la texture ridotta, appoggiato in pos (centro della base),
    girato di rot radianti attorno a Z. larghezza: riscalato perché sia largo tot metri (lungo X, prima di girarlo);
    misure: (x, y, z) in metri dopo averlo girato, per adattarlo al suo posto; vernice: funzione che ricolora i pixel."""
    if pid not in _modelli:
        prima = set(bpy.context.scene.objects)
        bpy.ops.import_scene.gltf(filepath=_sorgente(pid))
        nuovi = [o for o in bpy.context.scene.objects if o not in prima]
        for o in nuovi:   # i glb di Sketchfab hanno vuoti genitori scalati: tieni la posizione vera prima di toglierli
            if o.type == "MESH":
                mw = o.matrix_world.copy()
                o.parent = None
                o.matrix_world = mw
        for o in list(nuovi):
            if o.type != "MESH":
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
        if len(ob.data.polygons) > tris:
            mod = ob.modifiers.new("dec", "DECIMATE")
            mod.ratio = max(0.01, tris / len(ob.data.polygons))
            bpy.ops.object.modifier_apply(modifier="dec")
        for i, mat in enumerate(ob.data.materials):
            img = immagine_base(mat)
            nome_tex = f"sala_{pid.lower()}_{i}"
            if mat.use_nodes:
                for nodo in mat.node_tree.nodes:
                    if nodo.type == "BSDF_PRINCIPLED":   # il colore pieno, per i materiali senza texture
                        mat.diffuse_color = nodo.inputs["Base Color"].default_value
            mat.name = nome_tex
            if img:
                img = img.copy()
                img.scale(lato, lato)
                px = np.array(img.pixels[:]).reshape(-1, 4)
                px[:, 3] = 1
                if vernice:
                    px[:, :3] = np.clip(vernice(px[:, :3].copy(), i), 0, 1)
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
    mn, mx = scatola()
    k = scala * (larghezza / (mx.x - mn.x) if larghezza else 1.0)
    me.transform(Matrix.Translation((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z)))
    me.transform(Matrix.Rotation(rot, 4, "Z") @ Matrix.Scale(k, 4))
    if misure:
        mn, mx = scatola()
        d = mx - mn
        me.transform(Matrix.Diagonal((misure[0] / d.x, misure[1] / d.y, misure[2] / d.z, 1.0)))
        mn, mx = scatola()
        me.transform(Matrix.Translation((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z)))
    me.transform(Matrix.Translation(pos))
    return ob


def sgombera():
    """Via gli originali; e un materiale solo per pezzo, come vuole esporta_prop."""
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("sorgente_"):
            bpy.data.objects.remove(o, do_unlink=True)
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and len(o.data.materials) > 1]:
        bpy.ops.object.select_all(action="DESELECT")
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.separate(type="MATERIAL")
        bpy.ops.object.mode_set(mode="OBJECT")


# ------------------------------------------------------------------ pezzi

def tavolozza():
    c = {"antracite": (52, 53, 60), "nero": (26, 26, 30), "rosso": (196, 30, 40), "pelle": (168, 30, 38), "bianco": (240, 238, 232), "acciaio": (146, 148, 154), "cromo": (164, 168, 176),
         "grigio": (116, 118, 126), "ottone": (198, 152, 78), "legno": (126, 84, 56), "porta": (196, 212, 220), "porta_retro": (74, 76, 84), "caffe": (66, 36, 22), "verde": (52, 128, 72)}
    M = {k: materiale("sala_" + k, srgb(*v)) for k, v in c.items()}
    for k in ("gres", "moquette", "imbottito", "doghe", "soffitto", "cartelli"):
        M[k] = N.tex("sala_t_" + k, "sala_" + k)
    M["noce"] = N.tex("sala_t_noce", "tab_noce")
    M["intonaco"] = N.tex("sala_t_intonaco", "casa_calce")
    M["intonaco"]["tinta"] = True
    M["intonaco"].diffuse_color = (*srgb(226, 218, 206)[:3], 1)
    # "neon_" e "schermo_" in gioco sono accesi (SalaSlotInterno li disegna senza luce né ombra)
    M["schermi"] = N.tex("neon_sala", "sala_schermi")
    for k, v in (("rosso", (255, 54, 62)), ("bianco", (255, 250, 240)), ("rosa", (255, 84, 130)), ("frigo", (226, 240, 250))):
        M["neon_" + k] = materiale("neon_" + k, srgb(*v), emissione=srgb(*v))
    return M


def figura(M, nome, centro, l, verso, pende=0.0, h=None):
    """Una casella dei due fogli, larga l (alta h, se no in proporzione)."""
    acceso = nome in SCHERMI
    x, y, w, a = (SCHERMI if acceso else CARTELLI)[nome]
    tot = (1024, 1024) if acceso else (1024, 512)
    e = 0.7
    return quadro("fig_" + nome, centro, l, h or l * a / w, M["schermi" if acceso else "cartelli"], verso,
                  ((x + e) / tot[0], 1 - (y + a - e) / tot[1], (x + w - e) / tot[0], 1 - (y + e) / tot[1]), pende)


def disteso(M, nome, x, y, z, l, rz):
    """Un foglio di carta poggiato su un piano."""
    o = figura(M, nome, (0, 0, 0), l, "-y")
    o.data.transform(T(x, y, z, 0, 0, rz) @ Matrix.Rotation(-math.pi / 2, 4, "X"))
    return o


def manifesto(M, nome, centro, l, verso, bordo=0.03):
    """Un manifesto nella sua cornice a scatto."""
    _, _, w, h = CARTELLI[nome]
    a = l * h / w
    cx, cy, cz = centro
    dx, dy = {"-y": (0, -1), "+y": (0, 1), "+x": (1, 0), "-x": (-1, 0)}[verso]
    box("cornice", (cx + dx * 0.01, cy + dy * 0.01, cz - a / 2 - bordo), (0.02 if dx else l + 2 * bordo, l + 2 * bordo if dx else 0.02, a + 2 * bordo), M["nero"])
    figura(M, nome, (cx + dx * 0.022, cy + dy * 0.022, cz), l, verso)


def schermo(M, nome, centro, verso, l=SCHERMO_L, h=SCHERMO_H):
    """Uno schermo piatto appeso: centro = il centro del vetro."""
    cx, cy, cz = centro
    dx, dy = {"-y": (0, 1), "-x": (1, 0), "+x": (-1, 0)}[verso]
    for s, q, b in ((0.03, 0.05, 0.03), (0.07, 0.04, -0.12)):             # la cornice sottile, e dietro il mobile più piccolo
        box("televisore", (cx + dx * s, cy + dy * s, cz - h / 2 - b), (q if dx else l + 2 * b, l + 2 * b if dx else q, h + 2 * b), M["nero"])
    return figura(M, nome, centro, l, verso, h=h)


def settore(nome, cx, cy, r0, r1, a, z0, z1, mat, n=18, metri=0.0):
    """Una fascia curva in piano (il bancone): fra i raggi r0 e r1, da -a ad a attorno a +y. metri: texture "a doghe" srotolata lungo la curva."""
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    lati = (((r1, z0), (r0, z0), (0, -1)), ((r1, z0), (r1, z1), (1, 0)), ((r0, z1), (r1, z1), (0, 1)), ((r0, z0), (r0, z1), (-1, 0)))
    def posto(t, r):
        return cx + r * math.sin(t), cy + r * math.cos(t)
    def faccia(p, fuori, liscia):                                         # ogni striscia ha i suoi vertici: curva liscia, spigoli netti
        q = [Vector(x) for x in p]
        if (q[1] - q[0]).cross(q[2] - q[0]).dot(fuori) < 0:
            p = p[::-1]
        f = bm.faces.new([vertici.setdefault(x, None) or vertici.__setitem__(x, bm.verts.new(x)) or vertici[x] for x in p])
        f.smooth = liscia
        for lo in f.loops:
            x, y, z = lo.vert.co
            lo[lay].uv = (math.atan2(x - cx, y - cy) * r1 / metri if metri else x, z / (metri or 1))
    for (ra, za), (rb, zb), (nr, nz) in lati:
        vertici = {}
        for k in range(n):
            t, u = -a + 2 * a * k / n, -a + 2 * a * (k + 1) / n
            m = (t + u) / 2
            faccia([(*posto(t, ra), za), (*posto(t, rb), zb), (*posto(u, rb), zb), (*posto(u, ra), za)], Vector((nr * math.sin(m), nr * math.cos(m), nz)), True)
    for t, s in ((-a, -1), (a, 1)):
        vertici = {}
        faccia([(*posto(t, r0), z0), (*posto(t, r1), z0), (*posto(t, r1), z1), (*posto(t, r0), z1)], Vector((s * math.cos(t), -s * math.sin(t), 0)), False)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new(nome, me)
    _collega(ob)
    return ob


def anello(nome, centro, r, grosso, mat, lati=16):
    """Un cerchio di tubo, in piano."""
    bm = bmesh.new()
    giri = []
    for k in range(lati):
        t = k * math.tau / lati
        giri.append([bm.verts.new((math.cos(t) * (r + grosso * math.cos(u)), math.sin(t) * (r + grosso * math.cos(u)), grosso * math.sin(u))) for u in (0, math.pi / 2, math.pi, -math.pi / 2)])
    for k in range(lati):
        for i in range(4):
            bm.faces.new((giri[k][i], giri[(k + 1) % lati][i], giri[(k + 1) % lati][(i + 1) % 4], giri[k][(i + 1) % 4])).smooth = True
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    me.transform(Matrix.Translation(centro))
    ob = bpy.data.objects.new(nome, me)
    _collega(ob)
    return ob


def sgabello(M, x, y, alto, rz):
    """Base e colonna cromate, cerchio per i piedi, sedile imbottito con lo schienale basso (dalla parte di +y prima di girarlo)."""
    m = T(x, y, 0, 0, 0, rz)
    tornito("sgabello_base", [(0.21, 0.0), (0.21, 0.012), (0.17, 0.028), (0.045, 0.045), (0.03, 0.09), (0.03, alto - 0.08), (0.11, alto - 0.07)], M["cromo"], m, 14)
    anello("sgabello_piedi", (x, y, 0.27), 0.165, 0.011, M["cromo"])
    for k in range(3):
        b = box("sgabello_raggio", (0.09, 0, 0.262), (0.15, 0.014, 0.014), M["cromo"])
        b.data.transform(T(x, y, 0, 0, 0, k * math.tau / 3) @ b.matrix_world)
        b.matrix_world = Matrix.Identity(4)
    tornito("sgabello_sedile", [(0.185, alto - 0.07), (0.2, alto - 0.05), (0.2, alto - 0.02), (0.17, alto), (0.0, alto + 0.008)], M["pelle"], m, 14)
    anello("sgabello_filo", (x, y, alto - 0.055), 0.2, 0.007, M["ottone"])
    s = settore("sgabello_schienale", 0, 0, 0.18, 0.215, 1.0, alto + 0.06, alto + 0.22, M["pelle"], 8)
    s.data.transform(m)
    for k in (-0.6, 0.6):
        b = box("sgabello_asta", (0.2 * math.sin(k), 0.2 * math.cos(k), alto - 0.05), (0.018, 0.018, 0.14), M["cromo"])
        b.data.transform(m @ b.matrix_world)
        b.matrix_world = Matrix.Identity(4)


def tazzina(M, x, y, z):
    tornito("piattino", [(0.03, 0), (0.06, 0.012), (0.0, 0.006)], M["bianco"], T(x, y, z), 10)
    tornito("tazzina", [(0.02, 0.006), (0.034, 0.03), (0.036, 0.058), (0.031, 0.058), (0.028, 0.05), (0.0, 0.05)], M["bianco"], T(x, y, z), 10)
    tornito("caffe", [(0.029, 0.051), (0.0, 0.0515)], M["caffe"], T(x, y, z), 8)


def totem(M, y):
    """Il totem self-service: zoccolo, corpo, schermo inclinato a tocco, bocca degli scontrini, testata accesa. Guarda +x."""
    x = -X + 0.02
    box("totem_zoccolo", (x + 0.22, y, 0), (0.4, 0.5, 0.1), M["nero"])
    box("totem_corpo", (x + 0.17, y, 0.1), (0.3, 0.56, 1.65), M["antracite"])
    box("totem_pancia", (x + 0.37, y, 0.1), (0.12, 0.56, 0.68), M["rosso"])
    bm = bmesh.new()                                                      # il cuneo sotto lo schermo
    v = [bm.verts.new((x + a, y + s * 0.28, z)) for s in (-1, 1) for a, z in ((0.3, 0.78), (0.43, 0.78), (0.32, 1.44), (0.3, 1.44))]
    for f in ((0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (2, 6, 7, 3), (0, 4, 5, 1)):
        bm.faces.new([v[k] for k in f])
    me = bpy.data.meshes.new("totem_cuneo")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["nero"])
    _collega(bpy.data.objects.new("totem_cuneo", me))
    figura(M, "totem", (x + 0.382, y, 1.11), 0.37, "+x", 9.5, 0.6)
    box("totem_ripiano", (x + 0.44, y, 0.74), (0.12, 0.5, 0.025), M["acciaio"])
    box("totem_bocca", (x + 0.431, y + 0.1, 0.5), (0.01, 0.2, 0.07), M["nero"])
    box("totem_carta", (x + 0.437, y + 0.1, 0.46), (0.004, 0.08, 0.06), M["bianco"])
    box("totem_monete", (x + 0.431, y - 0.15, 0.5), (0.01, 0.08, 0.1), M["acciaio"])
    box("totem_testata", (x + 0.24, y, 1.5), (0.34, 0.6, 0.25), M["nero"])
    figura(M, "insegna", (x + 0.413, y, 1.625), 0.56, "+x", h=0.2)
    for s in (-1, 1):
        box("totem_led", (x + 0.33, y + s * 0.284, 0.12), (0.012, 0.01, 1.36), M["neon_rosso"])


def bancone_schedine(M, cx, cy, r):
    """Bancone alto e curvo: la parte concava guarda l'ingresso, così chi scrive ha davanti la parete di schermi."""
    R, a = 3.1, 0.449
    c = cy + 0.42 - R
    settore("bancone_zoccolo", cx, c, R - 0.28, R - 0.16, a - 0.05, 0, 0.1, M["nero"])
    settore("bancone_corpo", cx, c, R - 0.32, R - 0.12, a - 0.03, 0.1, 1.03, M["doghe"], metri=0.32)
    settore("bancone_led", cx, c, R - 0.326, R - 0.114, a - 0.028, 0.985, 1.005, M["neon_rosso"])
    settore("bancone_sotto", cx, c, R - 0.49, R - 0.01, a - 0.003, 1.03, 1.055, M["nero"])
    top = settore("bancone_piano", cx, c, R - 0.5, R, a, 1.055, ALTO_BANCONE, M["noce"])
    uv_cubo(top, 1.1)
    def posto(t, raggio, z):
        return cx + raggio * math.sin(t), c + raggio * math.cos(t), z
    tubo("bancone_poggiapiedi", [posto(-a + 0.06 + (2 * a - 0.12) * k / 12, R - 0.46, 0.2) for k in range(13)], [0.019] * 13, M["cromo"], 6)
    for t in (-0.36, -0.12, 0.12, 0.36):
        x0, y0, _ = posto(t, R - 0.4, 0)
        b = box("bancone_staffa", (0, 0, 0.19), (0.02, 0.13, 0.02), M["cromo"])
        b.data.transform(T(x0, y0, 0, 0, 0, -t) @ b.matrix_world)
        b.matrix_world = Matrix.Identity(4)
    for t in (-0.24, 0.24):                                               # il portaschedine: tre tasche, coi fogli che spuntano
        m = T(*posto(t, R - 0.13, ALTO_BANCONE), 0, 0, -t)
        for d, q, mat in (((0, 0, 0), (0.44, 0.13, 0.02), "nero"), ((0, 0.055, 0), (0.44, 0.015, 0.25), "nero"), ((0, -0.055, 0), (0.44, 0.015, 0.08), "antracite")):
            b = box("portaschedine", d, q, M[mat])
            b.data.transform(m @ b.matrix_world)
            b.matrix_world = Matrix.Identity(4)
        for k, n in enumerate(("schedina", "schedina2", "schedina")):
            o = figura(M, n, (-0.145 + k * 0.145, -0.02 + k * 0.008, 0.125), 0.13, "-y", 8)
            o.data.transform(m)
    for k in range(7):                                                    # schedine lasciate in giro, penne, caffè
        t = -0.36 + k * 0.12 + r.uniform(-0.02, 0.02)
        x0, y0, z0 = posto(t, R - 0.36 + r.uniform(-0.03, 0.03), ALTO_BANCONE + 0.003 + k * 0.0004)
        disteso(M, r.choice(("schedina", "schedina2")), x0, y0, z0, 0.1, r.uniform(-0.5, 0.5))
        if k % 2 == 0:
            p = cilindro("penna", (0, 0, -0.07), 0.005, 0.14, M["rosso"], lati=6)
            p.data.transform(T(x0 + 0.08, y0 + 0.02, ALTO_BANCONE + 0.006, 0, math.pi / 2, r.uniform(0, 3)) @ p.matrix_world)
            p.matrix_world = Matrix.Identity(4)
    tazzina(M, *posto(0.03, R - 0.3, ALTO_BANCONE))
    tazzina(M, *posto(-0.33, R - 0.22, ALTO_BANCONE))
    for x in (-0.9, 0.0, 0.9):
        sgabello(M, cx + x, cy - 0.75 + (0.06 if x else 0.12), 0.74, math.pi + r.uniform(-0.3, 0.3))


def cestino(M, x, y):
    tornito("cestino", [(0.15, 0), (0.17, 0.02), (0.18, 0.6), (0.185, 0.61), (0.175, 0.62), (0.165, 0.6), (0.15, 0.3), (0.0, 0.3)], M["acciaio"], T(x, y, 0), 16)
    anello("cestino_filo", (x, y, 0.52), 0.182, 0.008, M["rosso"])


def cassa(M, r):
    """Il bancone della cassa (lato lungo verso la sala, lato corto verso il fondo), due postazioni, il mobile dietro e l'insegna."""
    y0, y1 = CASSA_Y
    ym = (y0 + y1) / 2
    for c, d, m in (((2.98, ym, 0), (0.44, y1 - y0 - 0.08, 0.1), "nero"), ((2.97, ym, 0.1), (0.5, y1 - y0, 0.9), "antracite"),
                    ((3.86, -2.3, 0), (1.28, 0.34, 0.1), "nero"), ((3.86, -2.3, 0.1), (1.28, 0.4, 0.9), "antracite")):
        box("cassa_corpo", c, d, M[m])
    for a, b in ((y0 + 0.02, ym - 0.66), (ym + 0.66, y1 - 0.02)):          # davanti: doghe ai lati e il pannello rosso col marchio in mezzo
        uv_cubo(box("cassa_doghe", (2.71, (a + b) / 2, 0.14), (0.03, b - a, 0.82), M["doghe"]), 0.32)
    uv_cubo(box("cassa_doghe", (3.9, -2.09, 0.14), (1.2, 0.03, 0.82), M["doghe"]), 0.32)
    box("cassa_pannello", (2.705, ym, 0.14), (0.04, 1.28, 0.82), M["rosso"])
    figura(M, "targa", (2.682, ym, 0.56), 1.2, "-x")
    box("cassa_led", (2.69, ym, 0.975), (0.02, y1 - y0, 0.02), M["neon_rosso"])
    box("cassa_led", (3.9, -2.075, 0.975), (1.2, 0.02, 0.02), M["neon_rosso"])
    for c, d in (((2.95, ym, 1.0), (0.66, y1 - y0 + 0.04, 0.05)), ((3.89, -2.3, 1.0), (1.22, 0.5, 0.05))):
        uv_cubo(box("cassa_piano", c, d, M["noce"]), 1.1)
    uv_cubo(box("cassa_mensola", (2.77, ym, 1.22), (0.26, y1 - y0 - 0.2, 0.035), M["noce"]), 1.1)      # il ripiano alto per chi paga
    for k in range(5):
        box("cassa_reggi", (2.77, y0 + 0.16 + k * (y1 - y0 - 0.32) / 4, 1.05), (0.03, 0.03, 0.17), M["cromo"])
    for k, yy in enumerate((ym - 0.72, ym + 0.66)):                        # le due postazioni: monitor verso la cassiera, tastiera, stampante
        box("monitor_piede", (3.05, yy, 1.05), (0.16, 0.2, 0.015), M["nero"])
        box("monitor_collo", (3.03, yy, 1.06), (0.03, 0.05, 0.2), M["nero"])
        box("monitor", (3.03, yy, 1.18), (0.035, 0.5, 0.34), M["nero"])
        figura(M, "terminale", (3.0485, yy, 1.35), 0.47, "+x", h=0.31)
        figura(M, "insegna", (3.011, yy, 1.35), 0.34, "-x")
        box("tastiera", (3.2, yy, 1.05), (0.13, 0.36, 0.02), M["nero"])
        box("stampante", (3.0, yy + 0.42, 1.05), (0.2, 0.15, 0.13), M["antracite"])
        box("scontrino", (3.0, yy + 0.42, 1.18), (0.004, 0.08, 0.09), M["bianco"])
        figura(M, f"cassa{k + 1}", (2.985, yy, 2.55), 0.6, "-x")
        box("cartello_cassa", (3.01, yy, 2.43), (0.045, 0.64, 0.24), M["nero"])
        for s in (-0.25, 0.25):
            box("cartello_cavo", (3.01, yy + s, 2.67), (0.008, 0.008, 0.73), M["acciaio"])
    arredo("cassa_pos", 376, 128, (3.02, ym - 0.05, 1.05), rot=math.pi / 2, misure=(0.36, 0.44, 0.34))
    for k in range(3):
        disteso(M, ("schedina", "schedina2", "giornale")[k], 2.77, ym - 0.5 + k * 0.42, 1.258, 0.1 if k < 2 else 0.24, math.pi / 2 + r.uniform(-0.3, 0.3))
    tazzina(M, 2.78, ym + 1.1, 1.255)
    for k in range(4):                                                    # le schedine nelle tasche sul lato corto
        box("tasca", (3.5 + k * 0.2, -2.16, 1.05), (0.16, 0.05, 0.1), M["nero"])
        figura(M, "schedina" if k % 2 else "schedina2", (3.5 + k * 0.2, -2.131, 1.16), 0.11, "+y", 6)
    # dietro: parete di doghe, insegna accesa, mobile basso con la cassaforte e la stampante
    uv_cubo(box("cassa_parete", (X - 0.02, ym, 1.15), (0.04, 3.0, ALTA - 1.15), M["doghe"]), 0.32)
    box("insegna_scatola", (X - 0.09, ym, 2.18), (0.1, 2.72, 0.6), M["nero"])
    figura(M, "insegna", (X - 0.145, ym, 2.48), 2.64, "-x")
    box("insegna_led", (X - 0.05, ym, 2.14), (0.02, 2.72, 0.02), M["neon_rosso"])
    box("mobile", (X - 0.2, ym, 0.08), (0.36, 2.5, 0.78), M["antracite"])
    uv_cubo(box("mobile_piano", (X - 0.2, ym, 0.86), (0.4, 2.56, 0.035), M["noce"]), 1.1)
    for k in range(4):
        yy = ym - 0.93 + k * 0.62
        box("mobile_anta", (X - 0.385, yy, 0.12), (0.012, 0.59, 0.7), M["grigio" if k == 2 else "rosso" if k % 2 else "antracite"])
        box("mobile_maniglia", (X - 0.4, yy + 0.2, 0.44), (0.02, 0.02, 0.18), M["cromo"])
    tornito("cassaforte_giro", [(0.07, 0), (0.07, 0.02), (0.0, 0.03)], M["cromo"], T(X - 0.392, ym + 0.31, 0.5, 0, -math.pi / 2), 10)
    box("mensola", (X - 0.15, ym, 1.5), (0.22, 2.3, 0.03), M["nero"])
    for k, (q, m) in enumerate((((0.16, 0.05, 0.24), "rosso"), ((0.16, 0.05, 0.26), "antracite"), ((0.16, 0.05, 0.25), "rosso"), ((0.16, 0.05, 0.24), "bianco"), ((0.16, 0.05, 0.26), "antracite"))):
        box("faldone", (X - 0.15, ym - 1.05 + k * 0.056, 1.53), q, M[m])
    for k in range(3):                                                    # le coppe del torneo di calcetto
        tornito("coppa", [(0.045, 0), (0.045, 0.03), (0.012, 0.045), (0.012, 0.09), (0.05, 0.13), (0.065, 0.22), (0.055, 0.22), (0.0, 0.14)], M["ottone"],
                T(X - 0.15, ym + 0.1 + k * 0.24, 1.53) @ Matrix.Scale(1.0 if k == 1 else 0.8, 4), 10)
    box("stampante_grande", (X - 0.2, ym - 0.6, 0.895), (0.34, 0.44, 0.26), M["bianco"])
    box("stampante_fogli", (X - 0.3, ym - 0.6, 1.0), (0.2, 0.3, 0.02), M["nero"])
    figura(M, "orologio", (X - 0.06, ym + 1.25, 2.95), 0.44, "-x")
    box("orologio_scatola", (X - 0.035, ym + 1.25, 2.84), (0.045, 0.48, 0.22), M["nero"])


def salotto(M):
    """Le poltroncine davanti ai due schermi di destra, coi tavolini tondi."""
    for yy in (-0.2, 1.75):
        schermo(M, "classifica" if yy < 0 else "calcio", (X - 0.11, yy, 2.15), "-x")

    def rossa(px, i):                                                     # la fodera diventa pelle rossa scura, le gambe restano di legno
        if i == 0:
            return px
        g = px.mean(1, keepdims=True)
        return (0.3 + g * 1.9) * np.array((0.62, 0.09, 0.11))
    for yy in (-0.6, 0.6, 1.8):
        arredo("modern_arm_chair_01", 1100, 128, (2.75, yy, 0), rot=math.pi / 2, larghezza=0.75, vernice=rossa)
    for k, yy in enumerate((0.0, 1.2)):
        tornito("tavolino_base", [(0.17, 0), (0.17, 0.015), (0.025, 0.03), (0.025, 0.4), (0.1, 0.415)], M["nero"], T(3.5, yy, 0), 14)
        o = tornito("tavolino", [(0.235, 0.415), (0.25, 0.425), (0.25, 0.445), (0.24, 0.45)], M["noce"], T(3.5, yy, 0), 20)
        uv_cubo(o, 1.1)
        tazzina(M, 3.42, yy - 0.1, 0.45)
        disteso(M, "giornale" if k == 0 else "schedina", 3.55, yy + 0.07, 0.454, 0.26 if k == 0 else 0.1, 1.9)
    box("pavimento_tappeto", (3.3, 0.6, 0.0), (1.7, 3.3, 0.012), M["antracite"])


def distributori(M):
    """Il distributore di merendine, la macchina del caffè e il cambiamonete: accesi, col loro sportello."""
    x = X - 0.02
    y = DISTRIBUTORE_Y
    box("distributore", (x - 0.37, y, 0.06), (0.74, 0.92, 1.8), M["rosso"])
    box("distributore_piede", (x - 0.35, y, 0), (0.66, 0.84, 0.06), M["nero"])
    box("distributore_fronte", (x - 0.75, y, 0.08), (0.03, 0.9, 1.76), M["nero"])
    figura(M, "distributore", (x - 0.768, y + 0.12, 1.12), 0.6, "-x", h=1.2)
    figura(M, "insegna", (x - 0.768, y, 1.77), 0.5, "-x")
    box("distributore_bocca", (x - 0.767, y + 0.12, 0.2), (0.006, 0.56, 0.2), M["grigio"])
    box("distributore_tasti", (x - 0.768, y - 0.32, 1.1), (0.012, 0.14, 0.26), M["grigio"])
    box("distributore_monete", (x - 0.768, y - 0.32, 0.9), (0.012, 0.1, 0.12), M["cromo"])
    box("distributore_led", (x - 0.768, y - 0.32, 1.4), (0.008, 0.12, 0.05), M["neon_frigo"])
    y = CAFFE_Y
    box("macchina_caffe", (x - 0.32, y, 0), (0.64, 0.66, 1.78), M["antracite"])
    figura(M, "caffe", (x - 0.645, y + 0.05, 1.3), 0.5, "-x", h=0.72)
    box("caffe_vano", (x - 0.645, y + 0.05, 0.56), (0.012, 0.26, 0.28), M["nero"])
    box("caffe_luce", (x - 0.652, y + 0.05, 0.82), (0.008, 0.22, 0.012), M["neon_bianco"])
    box("caffe_mensolina", (x - 0.67, y + 0.05, 0.55), (0.06, 0.26, 0.012), M["cromo"])
    tornito("caffe_bicchiere", [(0.025, 0), (0.035, 0.09), (0.0, 0.08)], M["bianco"], T(x - 0.675, y + 0.05, 0.562), 8)
    y = CAMBIO_Y
    x = -X + 0.02
    box("cambio", (x + 0.25, y, 0.0), (0.5, 0.72, 1.7), M["antracite"])
    figura(M, "cambio", (x + 0.506, y, 1.1), 0.62, "+x", h=0.94)
    box("cambio_bocca", (x + 0.505, y, 0.34), (0.012, 0.36, 0.14), M["nero"])
    box("cambio_vaschetta", (x + 0.53, y, 0.32), (0.06, 0.38, 0.03), M["cromo"])


def angolo_slot(M):
    """Dietro la griglia di listelli: moquette, parete imbottita, soffitto basso con la luce rossa, insegna al neon, jackpot."""
    y0, y1, xf = ANGOLO
    ym, l = (y0 + y1) / 2, y1 - y0
    uv_cubo(box("pavimento_moquette", ((-X + xf) / 2, ym, 0), (xf + X, l, 0.012), M["moquette"]), 1.1)
    box("moquette_filo", (xf, ym, 0), (0.03, l, 0.016), M["ottone"])
    box("moquette_filo", ((-X + xf) / 2, y1, 0), (xf + X, 0.03, 0.016), M["ottone"])
    uv_cubo(box("parete_imbottita", (-X + 0.03, ym, 0), (0.06, l, 2.98), M["imbottito"]), 0.4)
    box("soffitto_slot", ((-X + xf) / 2, ym, 2.98), (xf + X, l, ALTA - 2.98), M["nero"])
    for c, d in (((xf + 0.012, ym, 2.99), (0.02, l, 0.03)), (((-X + xf) / 2, y1 + 0.012, 2.99), (xf + X, 0.02, 0.03)), (((-X + xf) / 2, y0 - 0.012, 2.99), (xf + X, 0.02, 0.03))):
        box("slot_led", c, d, M["neon_rosa"])
    for k in range(4):                                                    # i faretti incassati
        cilindro("faretto", (-3.6, y0 + 0.7 + k * 1.35, 2.972), 0.07, 0.01, M["neon_rosa"], lati=12)
    figura(M, "slot", (-X + 0.1, 0.45, 2.42), 2.5, "+x")
    box("slot_scatola", (-X + 0.075, 0.45, 2.04), (0.045, 2.56, 0.76), M["nero"])
    for yy in (ym - 1.5, ym + 1.5):
        figura(M, "jackpot", (xf + 0.01, yy, 3.19), 0.68, "+x")
    for k in range(13):                                                   # la griglia di listelli all'ingresso dell'angolo
        box("listello", (-X + 0.06 + k * 0.115, y0, 0.04), (0.035, 0.07, 2.0), M["legno"])
    for z in (0.0, 2.04):
        box("griglia", (-X + 0.75, y0, z), (1.5, 0.09, 0.045), M["nero"])
    for y in SLOT_Y:
        sgabello(M, -X + 0.02 + 1.18, y, 0.64, -math.pi / 2)


def guscio(M):
    uv_cubo(box("pavimento", (0, 0, -0.3), (LARGA + 0.6, LUNGA + 0.6, 0.3), M["gres"]), 1.2)
    for nome, c, d in (("parete_sx", (-X - 0.15, 0, 0), (0.3, LUNGA + 0.6, ALTA)), ("parete_dx", (X + 0.15, 0, 0), (0.3, LUNGA + 0.6, ALTA)),
                       ("parete_fondo", (0, Y + 0.15, 0), (LARGA, 0.3, ALTA)), ("parete_ingresso", (0, -Y - 0.15, 0), (LARGA, 0.3, ALTA))):
        uv_cubo(box(nome, c, d, M["intonaco"]), 2.4)
    N._uv(box("soffitto", (0, 0, ALTA), (LARGA + 0.6, LUNGA + 0.6, 0.3), M["soffitto"]), lambda n, co: ((co.x + X) / 0.6, (co.y + Y) / 0.6))
    # zoccolo a doghe col cappello nero e il filo di led (non dietro le slot, che hanno la parete imbottita)
    y0, y1, _ = ANGOLO
    for a, c0, c1 in (("sx", -Y, y0), ("sx", y1, Y), ("dx", -Y, Y), ("giu", -X, -1.0), ("giu", 1.0, X), ("su", -X, X)):
        m, l = (c0 + c1) / 2, c1 - c0
        lungo_y = a in ("sx", "dx")
        fx, fy = {"sx": (-X, m), "dx": (X, m), "giu": (m, -Y), "su": (m, Y)}[a]
        sx, sy = {"sx": (1, 0), "dx": (-1, 0), "giu": (0, 1), "su": (0, -1)}[a]
        for nome, s, z, h, mat in (("zoccolo", 0.03, 0.1, 0.98, "doghe"), ("zoccolo_basso", 0.036, 0, 0.1, "nero"), ("zoccolo_cappello", 0.045, 1.08, 0.03, "nero"), ("zoccolo_led", 0.02, 1.11, 0.014, "neon_rosso")):
            o = box(nome, (fx + sx * s / 2, fy + sy * s / 2, z), (s, l, h) if lungo_y else (l, s, h), M[mat])
            if mat == "doghe":
                uv_cubo(o, 0.32)
    for x, y in PANNELLI:
        box("pannello_cornice", (x, y, ALTA - 0.014), (0.6, 0.6, 0.014), M["bianco"])
        box("pannello", (x, y, ALTA - 0.02), (0.54, 0.54, 0.008), M["neon_bianco"])
    for x, y in ((1.2, 0.3), (-1.2, 3.3)):                                # i condizionatori a cassetta
        box("clima", (x, y, ALTA - 0.03), (0.82, 0.82, 0.03), M["bianco"])
        for s in (-1, 1):
            box("clima_bocca", (x + s * 0.34, y, ALTA - 0.034), (0.05, 0.56, 0.006), M["nero"])
            box("clima_bocca", (x, y + s * 0.34, ALTA - 0.034), (0.56, 0.05, 0.006), M["nero"])
        box("clima_griglia", (x, y, ALTA - 0.036), (0.46, 0.46, 0.008), M["grigio"])


def ingresso(M):
    f = -Y
    box("porta_telaio", (0, f + 0.03, 0), (2.0, 0.06, 2.45), M["antracite"])
    for sx in (-0.47, 0.47):
        box("porta_anta", (sx, f + 0.07, 0.04), (0.88, 0.03, 2.3), M["porta"])
        box("porta_maniglione", (sx - math.copysign(0.32, sx), f + 0.13, 0.8), (0.035, 0.035, 0.75), M["cromo"])
        for z in (0.9, 1.44):
            box("porta_attacco", (sx - math.copysign(0.32, sx), f + 0.105, z), (0.03, 0.05, 0.03), M["cromo"])
        for z, h in ((0.04, 0.12), (2.26, 0.08)):
            box("porta_bordo", (sx, f + 0.075, z), (0.88, 0.035, h), M["acciaio"])
        figura(M, "targa", (sx, f + 0.0865, 1.72), 0.84, "+y")
        figura(M, "virtuali", (sx, f + 0.0865, 0.36), 0.84, "+y")
    box("uscita_scatola", (0, f + 0.04, 2.56), (0.54, 0.07, 0.2), M["bianco"])
    figura(M, "uscita", (0, f + 0.077, 2.66), 0.48, "+y")
    uv_cubo(box("pavimento_stuoia", (0, f + 0.7, 0), (1.9, 1.1, 0.014), M["nero"]), 1.0)
    for x in (-1.45, 1.45):                                               # le piante
        arredo("potted_plant_02", 1500, 128, (x, f + 0.45, 0), scala=1.15, rot=x)
    arredo("WetFloorSign_01", 300, 128, (0.95, f + 1.6, 0), rot=0.5)
    for n, x, l in (("diciotto", -2.3, 0.62), ("gioca", -3.1, 0.62), ("orari", -3.9, 0.6)):
        manifesto(M, n, (x, f + 0.002, 1.85), l, "+y")
    manifesto(M, "regolamento", (2.15, f + 0.002, 1.75), 0.46, "+y")
    figura(M, "fumo", (2.66, f + 0.004, 1.85), 0.26, "+y")
    box("retro_telaio", (3.65, f + 0.035, 0), (1.0, 0.07, 2.15), M["nero"])
    box("retro_porta", (3.65, f + 0.06, 0.02), (0.86, 0.04, 2.06), M["porta_retro"])
    figura(M, "privato", (3.65, f + 0.083, 1.6), 0.36, "+y")
    N.palla("retro_pomo", (3.3, f + 0.11, 1.0), 0.032, M["cromo"])
    tornito("estintore", [(0.07, 0), (0.075, 0.02), (0.075, 0.38), (0.05, 0.44), (0.02, 0.46), (0.02, 0.5), (0.0, 0.5)], M["rosso"], T(2.66, f + 0.12, 0.55), 12)
    box("estintore_leva", (2.66, f + 0.15, 1.04), (0.03, 0.12, 0.025), M["nero"])


def fondo(M):
    """La parete di schermi 4 x 2 sul pannello nero bordato di led, il nastro coi risultati, la mensola."""
    box("parete_schermi", (0, Y - 0.03, 1.11), (6.9, 0.06, ALTA - 1.13), M["nero"])
    for s in (-1, 1):
        box("schermi_led", (s * 3.46, Y - 0.03, 1.13), (0.02, 0.05, ALTA - 1.15), M["neon_rosso"])
    che = {(0, 0): "calcio", (1, 0): "quote", (2, 0): "marchio", (3, 0): "quote", (0, 1): "classifica", (1, 1): "marchio", (2, 1): "calcio", (3, 1): "classifica"}
    for c, x in enumerate(PARETE_X):
        for r, z in enumerate(RIGA_Z):
            schermo(M, che[(c, r)], (x, Y - 0.12, z), "-y")
    box("nastro_scatola", (0, Y - 0.1, 1.115), (6.4, 0.09, 0.2), M["nero"])
    figura(M, "nastro", (0, Y - 0.1465, 1.215), 6.3, "-y", h=0.17)
    uv_cubo(box("mensola_schermi", (0, Y - 0.18, 1.02), (6.9, 0.32, 0.045), M["noce"]), 1.1)
    for k in range(5):
        box("mensola_staffa", (-3.2 + k * 1.6, Y - 0.14, 0.86), (0.03, 0.22, 0.16), M["nero"])
    manifesto(M, "torneo", (-3.98, Y - 0.002, 1.95), 0.72, "-y")
    manifesto(M, "vincite", (3.98, Y - 0.002, 1.95), 0.72, "-y")
    manifesto(M, "bonus", (-X + 0.002, 5.0, 1.95), 1.3, "+x")
    figura(M, "gira", (-X + 0.07, CAMBIO_Y, 2.35), 0.62, "+x")
    box("gira_scatola", (-X + 0.035, CAMBIO_Y, 2.01), (0.06, 0.68, 0.68), M["nero"])
    arredo("potted_plant_02", 1500, 128, (-3.95, Y - 0.5, 0), scala=1.35, rot=1)


def interno(M):
    r = random.Random(7)
    guscio(M)
    ingresso(M)
    for y in TOTEM_Y:
        totem(M, y)
    figura(M, "virtuali", (-X + 0.004, TOTEM_Y[1], 2.3), 1.9, "+x")
    angolo_slot(M)
    cassa(M, r)
    salotto(M)
    distributori(M)
    for cx, cy in BANCONI:
        bancone_schedine(M, cx, cy, r)
    fondo(M)
    for x, y in ((-1.9, -2.6), (4.2, 4.75)):
        cestino(M, x, y)
    for (x, y, a) in ((-X + 0.25, -Y + 0.25, -math.pi / 4), (X - 0.25, -Y + 0.25, math.pi / 4),
                      (-X + 0.25, Y - 0.25, -3 * math.pi / 4), (X - 0.25, Y - 0.25, 3 * math.pi / 4)):
        arredo("security_camera_01", 300, 128, (x, y, ALTA - 0.35), rot=a, larghezza=0.25)


def slot_finte():
    """Solo per le anteprime: le sei macchine che nel gioco mette SlotTaranta.cs, coi rulli fermi e una luce alla buona."""
    import json
    pezzi = []
    for nome, sposta in (("slot_taranta", (0, 0, 0)), ("slot_taranta_leva", (0.352, 1.02, 0.20))):
        j = json.load(open(os.path.join(_comune.CARTELLA_PROPS, nome + ".json")))
        for p in j["parts"]:
            m = j["materials"][p["m"]]
            v = np.array(p["v"]).reshape(-1, 3) + sposta
            pezzi.append((m["name"], m["color"], m.get("tex"), v, np.array(p["t"]).reshape(-1, 3), np.array(p["uv"]).reshape(-1, 2) if "uv" in p else None))
    for r in range(3):                                                    # i rulli
        v, uv, t = [], [], []
        for i in range(41):
            a = -math.tau * (i - 5.5) / 40 - math.radians(7.45)
            for k in (0, 1):
                v.append(((k - 0.5) * 0.132 + (r - 1) * 0.1413, 1.1552 + 0.165 * math.sin(a), 0.371 - 0.165 * math.cos(a)))
                uv.append(((r * 256 + (1, 255)[k]) / 2048, 1 - i / 40))
            if i < 40:
                t += [(2 * i, 2 * i + 1, 2 * i + 3), (2 * i, 2 * i + 3, 2 * i + 2)]
        pezzi.append(("schermo_rulli", (0.9, 0.9, 0.9), "props/slot_taranta", np.array(v), np.array(t), np.array(uv)))
    for nome, colore, t, v, tri, uv in pezzi:
        m = materiale("finta_" + nome, srgb(*(255 * c for c in colore)))
        nodi, lega = m.node_tree.nodes, m.node_tree.links.new
        e = nodi.new("ShaderNodeEmission")
        lega(e.outputs[0], next(n for n in nodi if n.type == "OUTPUT_MATERIAL").inputs[0])
        e.inputs[0].default_value = m.diffuse_color
        if t:
            i = nodi.new("ShaderNodeTexImage")
            i.image = bpy.data.images.load(os.path.join(CARTELLA_TEX, t.split("/")[-1] + ".png"), check_existing=True)
            lega(i.outputs[0], e.inputs[0])
        elif not nome.startswith("neon"):
            g, c, w = nodi.new("ShaderNodeNewGeometry"), nodi.new("ShaderNodeVectorMath"), nodi.new("ShaderNodeMath")
            c.operation, c.inputs[1].default_value = "DOT_PRODUCT", (0.3, -0.12, 0.25)
            lega(g.outputs["Normal"], c.inputs[0])
            w.operation, w.inputs[1].default_value = "ADD", 0.34
            lega(c.outputs["Value"], w.inputs[0])
            lega(w.outputs[0], e.inputs[1])
        for y in SLOT_Y:
            me = bpy.data.meshes.new(nome)
            me.from_pydata([(-3.86 - q[2], y + q[0], q[1]) for q in v], [], [tuple(int(x) for x in f) for f in tri])
            if uv is not None:
                lay = me.uv_layers.new().data
                for lo in me.loops:
                    lay[lo.index].uv = uv[lo.vertex_index]
            me.materials.append(m)
            _collega(bpy.data.objects.new(nome, me))


BIANCA, ROSSA, FREDDA = (1.0, 0.95, 0.87), (1.0, 0.22, 0.3), (0.72, 0.84, 1.0)
LUCI = ([((x, y, ALTA - 0.16), 30, BIANCA) for x, y in PANNELLI]
        + [((-3.55, ANGOLO[0] + 0.7 + k * 1.35, 2.75), 13, ROSSA) for k in range(4)]
        + [((x, Y - 0.7, 2.1), 9, FREDDA) for x in (-2.4, 0, 2.4)]
        + [((3.85, -3.5, 2.75), 16, BIANCA), ((3.3, DISTRIBUTORE_Y + 0.3, 1.3), 5, FREDDA)]
        + [((0, cy + 0.02, 0.6), 1.5, ROSSA) for _, cy in BANCONI])
VEDUTE = (((0.0, -Y + 0.35, 1.72), (0.0, 2.5, 1.5), 16), ((2.9, Y - 0.5, 2.2), (-1.5, -3.0, 0.9), 16), ((0.9, -3.2, 1.65), (-X, 0.0, 1.35), 18),
          ((0.1, -5.0, 1.7), (X - 1.0, -3.0, 1.15), 17), ((-0.9, 3.9, 1.65), (X, 1.9, 1.05), 17), ((-1.2, 3.0, 1.6), (-X, 0.3, 1.2), 17))


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    sgombera()
    print("PIANI STACCATI", _comune.stacca_piani())
    TB.collega_texture()
    LC.affina()
    ombre = [box("slot_ombra", (-4.17, y, 0), (0.6, 0.62, 1.6), materiale("neon_ombra", srgb(90, 20, 26))) for y in SLOT_Y]
    LC.cuoci(LUCI, 32 if "--piccole" in args else 160, forza_luci=1.45)
    for o in ombre:                                                       # servivano solo a fare ombra al posto delle slot
        bpy.data.objects.remove(o)
    print("TRIANGOLI", N.dividi())
    esporta_prop("sala_slot_interno")
    apri_stanze.apri("sala_slot_interno")                # la porta vera la mette il gioco: World/StanzeVere.cs
    if "--senza-anteprima" not in args:
        LC.anteprima()
        slot_finte()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"sala_slot_interno_{k + 1}", da, verso, lente, [], 16, 1280, 720)
