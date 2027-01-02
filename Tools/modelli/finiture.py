"""
Le finiture degli interni, quelle che da vicino fanno la differenza (chiesto dall'utente il 2/1/2027: "i dettagli devono essere più definiti"):
spigoli smussati, venature e pennellate al posto delle tinte piatte, e i pezzi piccoli che in una stanza vera ci sono sempre.

    M["betulla"] = legno("rad_betulla", (206, 170, 122))      M["muro"] = vernice("cas_muro", (236, 228, 206))
    smussa()                       dopo gli arredi e prima di TB.vesti: smussa le scatole che si guardano da vicino
    TB.vesti(M, {**FINITI})        mette le coordinate anche a questi materiali (metri per ripetizione)

I pezzi (presa, interruttore, canalina, vite, cerniera, maniglia, orologio, termosifone...) si danno con il punto e il verso in cui guardano
("-y", "+y", "-x", "+x"). Le due grane le scrive finiture_texture.py (fin_legno.png, fin_vernice.png: quasi bianche, il colore lo dà la tinta).
"""
import json
import math
import os

import bmesh
import bpy
from mathutils import Matrix, Vector

import luce_cotta as LC
import negozio as N
from _comune import _collega, box, cilindro, srgb, tubo
from ferramenta import gira
from negozio import T, tornito

GIRO = {"-y": 0.0, "+x": math.pi / 2, "+y": math.pi, "-x": -math.pi / 2}
CHIARO = 0.925                                                        # quanto è chiara in media la grana: la tinta lo ripaga


def _tinto(nome, rgb, file):
    m = N.tex(nome, file)
    m["tinta"] = True
    m.diffuse_color = (*srgb(*(min(255, c / CHIARO) for c in rgb))[:3], 1)
    return m


def legno(nome, rgb):
    return _tinto(nome, rgb, "fin_legno")


def vernice(nome, rgb):
    return _tinto(nome, rgb, "fin_vernice")


def tessuto(nome, rgb):
    return _tinto(nome, rgb, "fin_tessuto")


def smussa(largo=0.007, salta=()):
    """Una faccetta sugli spigoli delle scatole: prende una luce sua e il bordo si legge. Salta muri, pezzi sottili e quelli col disegno."""
    fatte = 0
    for o in bpy.context.scene.objects:
        if o.type != "MESH" or len(o.data.vertices) != 8 or len(o.data.polygons) != 6 or o.name.startswith((*LC.GRANDI, "uscita", *salta)) or not o.data.materials:
            continue
        m = o.data.materials[0]
        if m.name.startswith(LC.ACCESI) or (m.get("tex") and not m.get("tinta") and "noce" not in m.name and "marmo" not in m.name):
            continue
        v = o.data.vertices
        lati = [(v[a].co - v[b].co).length for a, b in (e.vertices for e in o.data.edges)]
        if min(lati) < 0.014 or max(lati) < 0.07:
            continue
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(largo, 0.2 * min(lati)), segments=1, profile=0.5, affect="EDGES", clamp_overlap=True)
        bm.to_mesh(o.data)
        bm.free()
        fatte += 1
    print("SMUSSATE", fatte)


# ------------------------------------------------------------------ i pezzi piccoli

def tondo(nome, centro, r, mat, verso, riq, lati=36):
    """Un disegno tondo (riq del foglio) su un disco, senza gli angoli del riquadro."""
    u0, v0, u1, v1 = riq
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    giro = [(math.cos(k * math.tau / lati), math.sin(k * math.tau / lati)) for k in range(lati)]
    f = bm.faces.new([bm.verts.new((r * c, 0, r * s)) for c, s in giro])
    for lo, (c, s) in zip(f.loops, giro):
        lo[lay].uv = ((u0 + u1) / 2 + c * (u1 - u0) * 0.47, (v0 + v1) / 2 + s * (v1 - v0) * 0.47)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    me.transform(Matrix.Translation(centro) @ Matrix.Rotation({"-y": 0.0, "+x": math.pi / 2, "+y": math.pi, "-x": -math.pi / 2}[verso], 4, "Z"))
    return _collega(bpy.data.objects.new(nome, me))


def ferma(pezzo, M, *a, **k):
    """Un pezzo fatto di più oggetti, da girare tutti insieme col mobile: gira(ferma(maniglia, M, ...), m)."""
    prima = set(bpy.context.scene.objects)
    pezzo(M, *a, **k)
    return Gruppo([o for o in bpy.context.scene.objects if o not in prima])


class Gruppo:
    """Si fa girare come un oggetto solo."""
    def __init__(self, pezzi):
        self.pezzi, self.data, self.matrix_world = pezzi, self, Matrix.Identity(4)

    def transform(self, m):
        for o in self.pezzi:
            o.data.transform(m)

def _posa(c, verso):
    return T(*c, 0, 0, GIRO[verso])


def vite(M, c, verso, r=0.006, mat="acciaio"):
    gira(tornito("vite", [(r, 0), (r * 0.8, r * 0.45), (0.0005, r * 0.5)], M[mat], T(0, 0, 0, math.pi / 2), 8), _posa(c, verso))


def interruttore(M, c, verso, tasti=3, placca="bianco", mat="grigio"):
    """La placca da muro con i tasti, 12 x 8 cm."""
    m = _posa(c, verso)
    gira(box("placca", (0, -0.005, -0.04), (0.12, 0.01, 0.08), M[placca]), m)
    for k in range(tasti):
        gira(box("placca_tasto", ((k - (tasti - 1) / 2) * 0.026, -0.0125, -0.023), (0.0235, 0.005, 0.046), M[mat if k % 2 else placca]), m)


def presa(M, c, verso, quante=2, placca="bianco"):
    """Prese italiane: tre buchi in fila."""
    m = _posa(c, verso)
    gira(box("placca", (0, -0.005, -0.04), (0.12, 0.01, 0.08), M[placca]), m)
    for k in range(quante):
        x = (k - (quante - 1) / 2) * 0.046
        gira(box("presa_corpo", (x, -0.0115, -0.025), (0.04, 0.003, 0.05), M["grigio"]), m)
        for q in (-1, 0, 1):
            gira(box("presa_buco", (x, -0.0135, q * 0.0125 - 0.0035), (0.007, 0.002, 0.007), M["nero"]), m)


def canalina(M, punti, verso, l=0.022, mat="bianco"):
    """La canalina dei fili sul muro: tratti dritti fra un punto e l'altro (solo orizzontali o verticali)."""
    dx, dy = {"-y": (0, -1), "+y": (0, 1), "-x": (-1, 0), "+x": (1, 0)}[verso]
    for a, b in zip(punti, punti[1:]):
        c = [(p + q) / 2 for p, q in zip(a, b)]
        d = [abs(p - q) + l for p, q in zip(a, b)]
        d[0 if dx else 1] = 0.014
        box("canalina", (c[0] + dx * 0.007, c[1] + dy * 0.007, c[2] - d[2] / 2), d, M[mat])


def cavo(M, punti, r=0.004, mat="nero", giu=0.0):
    """Un filo che passa per i punti, curvo."""
    p = [Vector(q) for q in punti]
    f = []
    for k in range(len(p) - 1):
        a, b, c, d = p[max(0, k - 1)], p[k], p[k + 1], p[min(len(p) - 1, k + 2)]
        for q in range(4):
            t = q / 4
            s = 0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
            f.append((s.x, s.y, s.z - giu * math.sin(math.pi * t)))
    tubo("cavo", f + [tuple(p[-1])], [r] * (len(f) + 1), M[mat], 5)


def maniglia(M, c, verso, l=0.12, mat="acciaio", sporge=0.026):
    """Ad archetto, coi due attacchi."""
    m = _posa(c, verso)
    gira(tubo("maniglia_arco", [(-l / 2, 0, 0), (-l / 2, -sporge, 0), (l / 2, -sporge, 0), (l / 2, 0, 0)], [0.0055] * 4, M[mat], 7), m)
    for s in (-1, 1):
        gira(tornito("maniglia_rosetta", [(0.011, 0), (0.01, 0.004), (0.0005, 0.005)], M[mat], T(s * l / 2, 0, 0, math.pi / 2), 9), m)


def cerniera(M, c, verso, alta=0.1, mat="ottone"):
    m = _posa(c, verso)
    gira(cilindro("cerniera", (0, -0.006, -alta / 2), 0.0075, alta, M[mat], lati=8), m)
    for s in (-1, 1):
        gira(tornito("cerniera_pomo", [(0.0095, 0), (0.008, 0.008), (0.0005, 0.013)], M[mat], T(0, -0.006, s * alta / 2, math.pi if s < 0 else 0), 8), m)


def serratura(M, c, verso, mat="ottone"):
    m = _posa(c, verso)
    gira(tornito("serratura_tonda", [(0.012, 0), (0.011, 0.005), (0.0005, 0.006)], M[mat], T(0, 0, 0, math.pi / 2), 12), m)
    gira(box("serratura_taglio", (0, -0.0066, -0.006), (0.0025, 0.002, 0.012), M["nero"]), m)


def orologio(M, c, verso, r=0.16, ora=(10, 9), cassa="nero"):
    """Da muro: cassa tonda, quadrante, dodici tacche e le tre lancette."""
    m = _posa(c, verso)
    su = T(0, 0, 0, math.pi / 2)
    gira(tornito("orologio_cassa", [(r + 0.012, 0), (r + 0.014, 0.026), (r + 0.006, 0.038), (r - 0.004, 0.034), (r - 0.004, 0.015)], M[cassa], su, 36), m)
    gira(tornito("orologio_quadrante", [(r, 0.0), (r, 0.0225)], M["bianco"], su, 36), m)
    for k in range(12):
        l = 0.034 if k % 3 == 0 else 0.018
        gira(box("orologio_tacca", (0, -0.0245, r - 0.022 - l), (0.009 if k % 3 == 0 else 0.005, 0.003, l), M["nero"]), m @ T(0, 0, 0, 0, k * math.tau / 12))
    h, mi = ora
    for a, l, w, d, col in (((h % 12 + mi / 60) * math.tau / 12, r * 0.52, 0.012, 0.029, "nero"), (mi * math.tau / 60, r * 0.78, 0.008, 0.032, "nero"), (4.3, r * 0.8, 0.003, 0.0345, "rosso")):
        gira(box("orologio_lancetta", (0, -d, -0.022), (w, 0.002, l + 0.022), M[col]), m @ T(0, 0, 0, 0, a))
    gira(tornito("orologio_perno", [(0.009, 0.028), (0.008, 0.038), (0.0005, 0.039)], M["nero"], su, 10), m)


def termosifone(M, c, verso, elementi=9, alto=0.62, mat="bianco"):
    """Di ghisa, a colonne: c è il punto a terra sul filo del muro."""
    m = _posa(c, verso)
    passo = 0.06
    l = elementi * passo
    for k in range(elementi):
        x = (k + 0.5) * passo - l / 2
        for y in (-0.055, -0.115):
            gira(tubo("radiatore_colonna", [(x, y, 0.13), (x, y, 0.15), (x, y, alto + 0.08), (x, y, alto + 0.1)], [0.014, 0.02, 0.02, 0.013], M[mat], 7), m)
        for z in (0.12, alto + 0.065):
            gira(box("radiatore_testa", (x, -0.085, z), (0.05, 0.1, 0.045), M[mat]), m)
    for k in (0, elementi - 1):
        x = (k + 0.5) * passo - l / 2
        gira(box("radiatore_piede", (x, -0.085, 0), (0.03, 0.1, 0.13), M[mat]), m)
    x = l / 2
    gira(tubo("radiatore_tubo", [(x - 0.02, -0.085, 0.145), (x + 0.05, -0.085, 0.145), (x + 0.05, -0.04, 0.145), (x + 0.05, -0.04, 0.0)], [0.011] * 4, M[mat], 7), m)
    gira(tornito("radiatore_valvola", [(0.02, 0), (0.023, 0.03), (0.018, 0.045), (0.0005, 0.046)], M["nero"], T(x + 0.05, -0.085, 0.155), 10), m)


def cestino(M, x, y, mat="nero", r=0.13, alto=0.3):
    tornito("cestino", [(r * 0.8, 0), (r, alto - 0.01), (r + 0.007, alto), (r - 0.004, alto), (r * 0.77, 0.015), (0.0005, 0.015)], M[mat], T(x, y, 0), 18)
    for k, (dx, dy, z) in enumerate(((-0.03, 0.02, 0.06), (0.04, -0.01, 0.07), (0.0, -0.045, 0.1), (0.02, 0.04, 0.12))):      # carte appallottolate
        N.palla("carta", (x + dx, y + dy, z), 0.04, M["bianco"], 0.85, 6, 4)


def penne(M, x, y, z, colori=("blu", "rosso", "nero", "ottone"), mat="nero"):
    """Il bicchiere delle penne."""
    tornito("portapenne", [(0.034, 0), (0.036, 0.095), (0.032, 0.095), (0.031, 0.01), (0.0005, 0.01)], M[mat], T(x, y, z), 14)
    for k, c in enumerate(colori):
        a = k * 1.7
        dx, dy = 0.02 * math.cos(a), 0.02 * math.sin(a)
        tubo("penna", [(x - dx * 0.4, y - dy * 0.4, z + 0.012), (x + dx * 1.5, y + dy * 1.5, z + 0.15 + 0.008 * (k % 3))], [0.0042, 0.0038], M[c], 6)


# metri per ripetizione delle due grane, per TB.vesti
FINITI = {"fin_legno": 1.1, "fin_vernice": 1.5, "fin_tessuto": 0.5}


def tenda(nome, a, b, y, z0, z1, mat, onde=8, apre=0.05):
    """Una tenda a pieghe lungo x, da a a b, vista da tutte e due le parti."""
    n = onde * 5
    bm = bmesh.new()
    for lato in (1, -1):
        righe = [[bm.verts.new((a + (b - a) * k / n + apre * (1 - q) * (k / n), y + lato * 0.002 + 0.045 * math.sin(k * math.tau / 5) * (0.7 + 0.3 * (1 - q)), z0 + (z1 - z0) * q)) for k in range(n + 1)] for q in (0, 0.5, 1)]
        for u in range(2):
            for k in range(n):
                v = [righe[u][k], righe[u][k + 1], righe[u + 1][k + 1], righe[u + 1][k]]
                bm.faces.new(v if lato < 0 else v[::-1]).smooth = True
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    return _collega(bpy.data.objects.new(nome, me))


def tenda_vera(mat, cartella, quale, a, largo, y, z, anelli, telo, alta, seme):
    """La tenda arricciata sugli anelli e lasciata cadere (stoffa.py): da x = a, larga "largo", gli anelli all'altezza z; telo = quanta stoffa c'è.
    Il calcolo resta in sorgenti/<cartella>/tenda_<quale>.json: per rifarla si cancella il file. Dice dove sono gli anelli."""
    file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sorgenti", cartella, f"tenda_{quale}.json")
    if not os.path.exists(file):
        import stoffa
        righe = stoffa.tenda(anelli=anelli, l=telo, h=alta, largo=largo, seme=seme)
        json.dump([[[round(float(v), 4) for v in q] for q in r] for r in righe], open(file, "w"), separators=(",", ":"))
    righe = [[Vector(p) for p in riga] for riga in json.load(open(file))]
    m, n = len(righe) - 1, len(righe[0]) - 1
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    for lato in (1, -1):
        g = []
        for j in range(m + 1):
            riga = []
            for i in range(n + 1):
                u = righe[j][min(n, i + 1)] - righe[j][max(0, i - 1)]
                v = righe[min(m, j + 1)][i] - righe[max(0, j - 1)][i]
                riga.append(bm.verts.new(righe[j][i] + u.cross(v).normalized() * 0.002 * lato + Vector((a, y, z))))
            g.append(riga)
        for j in range(m):
            for i in range(n):
                for q in (((j, i), (j, i + 1), (j + 1, i + 1)), ((j, i), (j + 1, i + 1), (j + 1, i))):
                    q = q if lato == 1 else q[::-1]
                    f = bm.faces.new([g[c][d] for c, d in q])
                    f.smooth = True
                    for lo, (c, d) in zip(f.loops, q):
                        lo[lay].uv = (d / n * 1.5 * 3, c / m * 2.0 * 3)
    me = bpy.data.meshes.new("tenda")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    _collega(bpy.data.objects.new("tenda", me))
    return [a + largo * q / (anelli - 1) for q in range(anelli)]
