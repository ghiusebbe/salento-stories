"""
Interno della Ferramenta Mesciu Cosimo, a Galatina (oggetto unico "ferramenta_interno"): ci si entra a piedi dalla porta (World/StanzeVere.cs,
World/StanzaFerma.cs). Stessa stanza del tabacchi, 5,6 x 6,6 m sotto una volta a crociera di pietra leccese. In fondo il bancone col piano di legno e,
dietro, il muro dei cassettini della minuteria, ognuno col suo pezzo attaccato davanti; sopra, la rastrelliera coi fucili da caccia. A sinistra gli
attrezzi appesi, a destra vernici e corde, vicino alla porta secchi, scala e attrezzi per la campagna.

Guscio, volta e cassa sono di negozio.py e tabacchi.py; attrezzi da Poly Haven (CC0) e pannello forato da Sketchfab, gli stessi di officina.py
(Tools/sorgenti/officina). Scritte: Tools/caratteri (licenza OFL).

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y, bancone verso +Y. In Unity (x, z, y). Gli ingombri sono ripetuti in
StanzaFerma.cs: si cambiano insieme.

    python3 Tools/modelli/ferramenta_texture.py                               # etichette, cartelli, chiodi, rete, corda
    git lfs pull --include="Tools/ref_models/polyhaven/**,Tools/ref_models/sketchfab/pannello_forato/model.glb"
    blender -b -t 4 --python Tools/modelli/ferramenta.py                      # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/ferramenta.py -- --piccole -v1     # solo la prima veduta, in fretta
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune  # noqa: E402
import luce_cotta as LC  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
import officina as O  # noqa: E402
import apri_stanze  # noqa: E402
from _comune import RADICE, box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo  # noqa: E402
from ferramenta_texture import POSTI  # noqa: E402
from negozio import ALTA, BANCO_ALTO, BANCO_FONDO, BANCO_Y, LARGA, T, X, Y, _collega, cartello, quadro, tornito  # noqa: E402

NOME = "ferramenta_interno"


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"zinco": (168, 174, 178), "corda": (186, 156, 104), "ferro": (74, 76, 80), "canna": (44, 44, 50), "calcio": (116, 66, 34), "catena": (128, 130, 134),
                 "cassetto": (134, 92, 56), "filo_rame": (176, 102, 60), "plastica": (30, 70, 130), "bronzo": (150, 112, 60), "salvia": (68, 94, 80), "setole": (206, 170, 92)}.items():
        M[k] = materiale("fer_" + k, srgb(*v))
    M["scritta"] = materiale("neon_scritta", srgb(226, 184, 92), emissione=srgb(226, 184, 92))     # accesa: la luce cotta sporca le lettere sottili
    M["etichette"] = N.tex("fer_t_etichette", "fer_etichette")
    M["luce_uscita"] = N.tex("neon_fer_uscita", "fer_etichette")
    M["rete"] = N.tex("fer_t_rete", "fer_rete")
    for chi, file, tinte in (("chiodi", "fer_chiodi", {"zinco": (214, 218, 222), "ferro": (128, 128, 134), "ottone": (232, 190, 104)}),
                             ("giri", "fer_corda", {"corda": (206, 172, 112), "catena": (172, 174, 178), "filo_rame": (204, 122, 74)})):
        for k, v in tinte.items():                                      # la stessa texture, tinta
            m = M[f"{chi}_{k}"] = N.tex(f"fer_t_{chi}_{k}", file)
            m["tinta"] = True
            m.diffuse_color = (*srgb(*v)[:3], 1)
    return M


def gira(ob, m):
    ob.data.transform(m @ ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    return ob


def scritta(M, testo, centro, alta, mat, rz=0.0, carattere="GravitasOne.ttf"):
    """Lettere di legno tagliate, leggibili da -y."""
    c = bpy.data.curves.new("scritta", "FONT")
    c.body, c.size, c.align_x, c.align_y, c.extrude, c.resolution_u = testo, alta, "CENTER", "CENTER", 0.008, 2
    c.font = bpy.data.fonts.load(os.path.join(RADICE, "Tools", "caratteri", carattere), check_existing=True)
    ob = bpy.data.objects.new("scritta", c)
    bpy.context.scene.collection.objects.link(ob)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob)
    me.materials.clear()
    me.materials.append(M[mat])
    for f in me.polygons:
        f.material_index = 0
    me.transform(T(*centro, 0, 0, rz) @ Matrix.Rotation(math.pi / 2, 4, "X"))
    N._collega(bpy.data.objects.new("scritta", me))


def riq(nome, dentro=0.6):
    """Il pezzo del foglio, come lo vuole quadro()."""
    x, y, w, h = POSTI[nome]
    return ((x + dentro) / 1024, 1 - (y + h - dentro) / 512, (x + w - dentro) / 1024, 1 - (y + dentro) / 512)


def foglio(M, nome, centro, l, verso, h=None, pende=0.0, bordo=None):
    _, _, w, a = POSTI[nome]
    h = h or l * a / w
    if bordo:                                                           # una tavoletta dietro
        dx, dy = {"-y": (0, 1), "+y": (0, -1), "+x": (-1, 0), "-x": (1, 0)}[verso]
        box("tavoletta", (centro[0] + dx * 0.012, centro[1] + dy * 0.012, centro[2] - h / 2 - 0.012), (0.02 if dx else l + 0.024, 0.02 if dy else l + 0.024, h + 0.024), M[bordo])
    return quadro("fig_" + nome, centro, l, h, M["etichette"], verso, riq(nome), pende)


def fascia(M, nome, raggio, z0, z1, posa, lati):
    """Un'etichetta che gira tutta attorno (senza fondo e senza coperchio)."""
    u0, v0, u1, v1 = riq(nome)
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    giu, su = ([bm.verts.new((raggio * math.cos(a * math.tau / lati), raggio * math.sin(a * math.tau / lati), z)) for a in range(lati)] for z in (z0, z1))
    for a in range(lati):
        b = (a + 1) % lati
        f = bm.faces.new((giu[a], giu[b], su[b], su[a]))
        f.smooth = True
        for lo, (q, v) in zip(f.loops, ((a, v0), (a + 1, v0), (a + 1, v1), (a, v1))):
            lo[lay].uv = (u0 + (u1 - u0) * q / lati, v)
    return _oggetto("fascia", bm, M["etichette"], posa)


def anello(nome, profilo, mat, posa, lati):
    """Come tornito, ma aperto: senza i due tondi che lo chiudono."""
    ob = tornito(nome, profilo, mat, Matrix.Identity(4), lati)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if len(f.verts) > 4], context="FACES_ONLY")
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.transform(posa)
    return ob


def sagoma(nome, punti, spesso, mat, posa):
    """Una lastra col contorno dato: punti (x, z) in senso antiorario visti da -y, spessore lungo y."""
    bm = bmesh.new()
    a = [bm.verts.new((x, -spesso / 2, z)) for x, z in punti]
    b = [bm.verts.new((x, spesso / 2, z)) for x, z in punti]
    bm.faces.new(a)
    bm.faces.new(list(reversed(b)))
    for i in range(len(a)):
        j = (i + 1) % len(a)
        bm.faces.new((a[j], a[i], b[i], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _oggetto(nome, bm, mat, posa)


def _oggetto(nome, bm, mat, posa):
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    me.transform(posa)
    ob = bpy.data.objects.new(nome, me)
    _collega(ob)
    return ob


# ------------------------------------------------------------------ dietro il banco

def chiodame(M, tipo, m, a, b, r, gobba=0.012, passi=4, metri=0.34):
    """Un mucchio di chiodi a x b: una superficie mossa con la texture, e qualcuno sciolto sopra."""
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    g = [[bm.verts.new((-a / 2 + a * i / passi, -b / 2 + b * j / passi, 0 if i in (0, passi) or j in (0, passi) else r.uniform(0.3, 1) * gobba)) for j in range(passi + 1)] for i in range(passi + 1)]
    u = r.random()
    for i in range(passi):
        for j in range(passi):
            f = bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
            f.smooth = True
            for lo in f.loops:
                lo[lay].uv = (lo.vert.co.x / metri + u, lo.vert.co.y / metri + u)
    _oggetto("mucchio", bm, M["chiodi_" + tipo], m)
    for _ in range(int(a * b * 70) + 2):
        gira(box("chiodo_sciolto", (0, 0, 0), (min(0.06, a * 0.5), 0.005, 0.005), M[tipo]), m @ T(r.uniform(-0.3, 0.3) * a, r.uniform(-0.3, 0.3) * b, gobba, 0, r.uniform(-0.1, 0.1), r.uniform(0, 3)))


def minuteria(M, r):
    """Il muro dei cassettini: sedici file per nove, ognuno col pomo e col campione di quello che c'è dentro."""
    x0, x1, z0, nx, nz = -X + 0.02, 1.36, 0.1, 16, 9
    lx, lz = (x1 - x0) / nx, 0.155
    box("mobile", ((x0 + x1) / 2, Y - 0.15, 0), (x1 - x0, 0.3, z0 + nz * lz + 0.04), M["noce_scuro"])
    for i in range(nx):
        for j in range(nz):
            x, z = x0 + (i + 0.5) * lx, z0 + j * lz
            aperto = {(5, 5): 0.13, (11, 6): 0.16, (2, 7): 0.07}.get((i, j), 0.0)         # qualcuno lasciato mezzo aperto: dentro si vede la roba
            l, h = lx - 0.018, lz - 0.016
            box("cassettino", (x, Y - 0.308 - aperto, z + 0.008), (l, 0.018, h), M["noce"])
            if aperto:
                for s in (-1, 1):
                    box("cassettino_fianco", (x + s * (l / 2 - 0.006), Y - 0.3 - aperto / 2, z + 0.008), (0.01, aperto, h - 0.02), M["legno_chiaro"])
                box("cassettino_fondo", (x, Y - 0.3 - aperto / 2, z + 0.01), (l - 0.02, aperto, 0.01), M["legno_chiaro"])
                chiodame(M, ("zinco", "ottone", "ferro")[i % 3], T(x, Y - 0.3 - aperto / 2, z + 0.075), l - 0.024, aperto, r, 0.01, 2)
            N.palla("pomo", (x, Y - 0.332 - aperto, z + 0.045), 0.013, M["ottone"], 1, 6, 3)
            k, y, zz = r.randrange(4), Y - 0.322 - aperto, z + 0.1
            m = M[("zinco", "ottone", "ferro", "zinco")[r.randrange(4)]]
            if k == 0:                                                  # una vite
                box("vite", (x, y, zz - 0.006), (0.055, 0.008, 0.01), m)
                box("vite_testa", (x - 0.03, y, zz - 0.014), (0.008, 0.012, 0.026), m)
            elif k == 1:                                                # un dado, una rondella
                gira(cilindro("dado", (0, 0, 0), 0.017, 0.01, m, lati=6), T(x, y + 0.004, zz, math.pi / 2))
            elif k == 2:                                                # una cerniera
                box("cerniera", (x, y, zz - 0.018), (0.05, 0.005, 0.036), m)
                box("cerniera_perno", (x, y - 0.004, zz - 0.02), (0.008, 0.008, 0.04), M["ferro"])
            else:                                                       # un gancio
                box("gancio", (x, y, zz - 0.018), (0.008, 0.008, 0.04), m)
                box("gancio", (x + 0.012, y, zz - 0.022), (0.026, 0.008, 0.008), m)
    cima = z0 + nz * lz + 0.04
    box("mobile_cornice", ((x0 + x1) / 2, Y - 0.17, cima), (x1 - x0 + 0.02, 0.36, 0.035), M["noce"])
    return cima + 0.035


def fucile(M, x, y, z, lungo, doppio, cannocchiale=False):
    """Un fucile da caccia coricato sui pioli, la canna verso destra."""
    c, x0 = lungo * 0.36, x - lungo / 2
    m = T(x0, y, z)
    sagoma("calcio", [(0, -0.115), (0.02, -0.118), (c * 0.52, -0.062), (c * 0.66, -0.072), (c * 0.74, -0.045), (c * 0.74, 0.008), (c * 0.5, -0.004), (c * 0.4, -0.012), (0, -0.008)], 0.036, M["calcio"], m)
    sagoma("calciolo", [(-0.012, -0.113), (0.002, -0.117), (0.002, -0.006), (-0.012, -0.01)], 0.038, M["nero"], m)
    sagoma("bascula", [(c * 0.72, -0.048), (c * 1.08, -0.042), (c * 1.08, 0.018), (c * 0.86, 0.026), (c * 0.72, 0.012)], 0.04, M["ferro"], m)
    sagoma("astina", [(c * 1.07, -0.034), (c * 1.72, -0.026), (c * 1.80, -0.008), (c * 1.80, 0.004), (c * 1.07, 0.004)], 0.042, M["calcio"], m)
    for dy in ((-0.011, 0.011) if doppio else (0.0,)):
        tubo("canna", [(x0 + c, y + dy, z + 0.012), (x0 + lungo, y + dy, z + 0.012)], [0.0125, 0.0105], M["canna"], 8)
    N.palla("mirino", (x0 + lungo - 0.015, y, z + 0.026), 0.005, M["ottone"], 1, 5, 3)
    tubo("guardia", [(x0 + c * f, y, z + h) for f, h in ((0.74, -0.046), (0.76, -0.078), (0.84, -0.09), (0.93, -0.078), (0.96, -0.044))], [0.004] * 5, M["ferro"], 5)
    tubo("grilletto", [(x0 + c * 0.86, y, z - 0.044), (x0 + c * 0.84, y, z - 0.07)], [0.004, 0.003], M["ottone"], 5)
    if cannocchiale:
        a = x0 + c * 0.95
        tubo("cannocchiale", [(a - 0.1, y, z + 0.066), (a - 0.06, y, z + 0.066), (a - 0.05, y, z + 0.066), (a + 0.1, y, z + 0.066), (a + 0.12, y, z + 0.066), (a + 0.18, y, z + 0.066)], [0.02, 0.02, 0.013, 0.013, 0.023, 0.023], M["nero"], 9)
        for q in (-0.02, 0.06):
            box("attacco", (a + q, y, z + 0.018), (0.02, 0.022, 0.04), M["nero"])


def rastrelliera(M, z0):
    x, l, alto = -0.55, 1.75, ALTA - 0.2 - z0 - 0.38
    box("rastrelliera", (x, Y - 0.02, z0 + 0.05), (l, 0.04, alto), M["verde"])
    for dx, dz, a, b in ((0, 0.0, l + 0.1, 0.06), (0, alto, l + 0.1, 0.06)):
        box("rastrelliera_cornice", (x + dx, Y - 0.035, z0 + 0.03 + dz), (a, 0.07, b), M["noce_scuro"])
    for s in (-1, 1):
        box("rastrelliera_fianco", (x + s * (l / 2 + 0.02), Y - 0.035, z0 + 0.05), (0.06, 0.07, alto), M["noce_scuro"])
    for k, (lungo, doppio, ottica) in enumerate(((1.16, True, False), (1.22, False, True), (1.10, True, False))):
        z = z0 + 0.19 + k * (alto - 0.1) / 3
        fucile(M, x, Y - 0.1, z, lungo, doppio, ottica)
        c = lungo * 0.36
        for dx, giu in ((c * 1.25 - lungo / 2, 0.034), (c * 2.2 - lungo / 2, 0.0)):       # due ganci: sotto l'astina e sotto la canna
            box("piolo", (x + dx, Y - 0.085, z - giu - 0.016), (0.02, 0.1, 0.014), M["ottone"])
            box("piolo_punta", (x + dx, Y - 0.136, z - giu - 0.016), (0.02, 0.012, 0.04), M["ottone"])
    box("fregio", (-0.68, Y - 0.05, ALTA - 0.4), (3.9, 0.1, 0.34), M["verde"])
    for z in (ALTA - 0.42, ALTA - 0.07):
        box("fregio_filo", (-0.68, Y - 0.06, z), (3.96, 0.13, 0.03), M["noce_scuro"])
    scritta(M, "MESCIU COSIMO", (-0.68, Y - 0.104, ALTA - 0.235), 0.21, "scritta")


def chiavi(M, r):
    """Il quadro delle chiavi da copiare, a sinistra della rastrelliera, e a destra le catene a metro."""
    x, z0 = -2.15, 1.62
    box("quadro_chiavi", (x, Y - 0.015, z0), (1.0, 0.03, 0.86), M["legno_chiaro"])
    for i in range(10):
        for j in range(5):
            if r.random() < 0.12:
                continue
            m, a, b = M["ottone" if r.random() < 0.6 else "zinco"], x - 0.43 + i * 0.096, z0 + 0.76 - j * 0.165
            gira(cilindro("chiave_testa", (0, 0, 0), 0.02, 0.005, m, lati=8), T(a, Y - 0.032, b, math.pi / 2))
            box("chiave_gambo", (a, Y - 0.034, b - 0.07), (0.009, 0.005, 0.06), m)
            box("chiave_denti", (a + 0.007, Y - 0.034, b - 0.068), (0.012, 0.005, 0.02), m)
    for k in range(3):                                                  # rotoli di catena e di fil di ferro appesi
        xx = 0.62 + k * 0.3
        tubo("gancio_muro", [(xx, Y, 2.432), (xx, Y - 0.12, 2.432), (xx, Y - 0.13, 2.46)], [0.008] * 3, M["ferro"], 6)
        matassa(M, T(xx, Y - 0.06, 2.33, math.pi / 2), 0.125, (0.011, 0.009, 0.015)[k], ("catena", "filo_rame", "corda")[k], (4, 5, 3)[k])


def matassa(M, m, raggio, spesso, mat, giri, r=None, lati=20, sezione=6):
    """Corda, filo o tubo di gomma arrotolato: una spirale sola, coi trefoli nella texture e due legature."""
    r = r or random.Random(int(raggio * 1000) + giri)
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    anelli, passi = [], lati * giri
    onda = [r.uniform(-1, 1) for _ in range(giri + 2)]
    for k in range(passi + 1):
        a, g = k * math.tau / lati, k / lati
        o = onda[int(g)] * (1 - g % 1) + onda[int(g) + 1] * (g % 1)
        rr, zz = raggio + o * spesso * 0.5, (g - giri / 2) * spesso * 1.75
        fuori = Vector((math.cos(a), math.sin(a), 0))
        anelli.append([bm.verts.new(fuori * (rr + spesso * math.cos(q * math.tau / sezione)) + Vector((0, 0, zz + spesso * math.sin(q * math.tau / sezione)))) for q in range(sezione)])
    metri = raggio * math.tau / lati / (spesso * 3)
    for k in range(passi):
        for q in range(sezione):
            w = (q + 1) % sezione
            f = bm.faces.new((anelli[k][q], anelli[k + 1][q], anelli[k + 1][w], anelli[k][w]))
            f.smooth = True
            for lo, (i, j) in zip(f.loops, ((k, q), (k + 1, q), (k + 1, q + 1), (k, q + 1))):
                lo[lay].uv = (i * metri, j / sezione * 2)
    bm.faces.new(list(reversed(anelli[0])))
    bm.faces.new(anelli[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    _oggetto("matassa", bm, M[mat if mat == "plastica" else "giri_" + mat], m)
    alto = giri * spesso * 1.75 + spesso * 0.9
    for a in (0.5, 0.5 + math.pi):                                      # le legature
        gira(box("legatura", (raggio, 0, -alto / 2 - spesso * 0.3), (spesso * 3.0, spesso * 0.9, alto + spesso * 0.6), M["nero" if mat == "plastica" else "calcio"]), m @ Matrix.Rotation(a, 4, "Z"))


def bancone(M, r):
    y, z = BANCO_Y, BANCO_ALTO
    box("banco", (0, y + BANCO_FONDO / 2 + 0.03, 0.1), (LARGA, BANCO_FONDO - 0.08, z - 0.16), M["noce"])
    box("banco_zoccolo", (0, y + BANCO_FONDO / 2 + 0.05, 0), (LARGA, BANCO_FONDO - 0.1, 0.1), M["nero"])
    box("banco_piano", (0, y + BANCO_FONDO / 2, z - 0.06), (LARGA, BANCO_FONDO + 0.06, 0.06), M["noce_scuro"])
    TB.pannelli(M, -X + 0.03, X - 0.03, y + 0.07, 0.1, z - 0.2, 7)
    box("metro", (-0.1, y + 0.035, z), (1.0, 0.045, 0.005), M["ottone"])       # il metro d'ottone inchiodato sull'orlo
    gira(foglio(M, "metro", (0, 0, 0), 0.998, "-y", 0.043), T(-0.1, y + 0.035, z + 0.0062, -math.pi / 2))
    N.cassa(M, N.CASSA_X, z, M["grigio"])
    O.arredo("bench_vice_01", 900, 128, (-2.32, y + 0.28, z - 0.035), rot=-0.25)     # il dado sotto la base sta dentro il piano
    foglio(M, "chiavi", (-1.6, y + 0.045, 0.56), 0.5, "-y", bordo="noce_scuro")      # sul davanti del banco, sotto la macchina
    # la macchina delle chiavi: basamento, motore, due morsetti con la chiave, la fresa, la leva e la lampadina
    mx, my = -1.62, y + 0.33
    box("duplica", (mx, my, z + 0.012), (0.42, 0.3, 0.05), M["rosso"])
    box("duplica_piano", (mx, my, z + 0.062), (0.39, 0.27, 0.01), M["ferro"])
    for q in (-0.17, 0.17):
        for w in (-0.11, 0.11):
            cilindro("piedino", (mx + q, my + w, z), 0.018, 0.014, M["nero"], lati=8)
    gira(tornito("duplica_motore", [(0.05, 0), (0.078, 0.012), (0.082, 0.03), (0.082, 0.17), (0.074, 0.19), (0.04, 0.196)], M["rosso"], T(0, 0, 0), 14), T(mx - 0.19, my + 0.06, z + 0.155, 0, math.pi / 2))
    box("duplica_sella", (mx - 0.09, my + 0.06, z + 0.07), (0.14, 0.11, 0.03), M["nero"])
    gira(cilindro("albero", (0, 0, 0), 0.013, 0.2, M["zinco"], lati=8), T(mx, my + 0.06, z + 0.155, 0, math.pi / 2))
    for q in (0.045, 0.17):
        gira(cilindro("fresa", (0, 0, 0), 0.042, 0.01, M["zinco"], lati=18), T(mx + q, my + 0.06, z + 0.155, 0, math.pi / 2))
    for q in (0.05, 0.175):
        box("morsetto", (mx + q, my - 0.065, z + 0.072), (0.05, 0.06, 0.045), M["nero"])
        box("chiave_gambo", (mx + q, my - 0.02, z + 0.118), (0.008, 0.075, 0.004), M["ottone"])
        gira(cilindro("chiave_testa", (0, 0, 0), 0.014, 0.004, M["ottone"], lati=8), T(mx + q, my - 0.07, z + 0.118))
        gira(cilindro("galletto", (0, 0, 0), 0.006, 0.03, M["zinco"], lati=6), T(mx + q, my - 0.055, z + 0.117))
        box("galletto_ali", (mx + q, my - 0.055, z + 0.14), (0.034, 0.007, 0.012), M["zinco"])
    tubo("leva", [(mx - 0.1, my - 0.1, z + 0.075), (mx - 0.1, my - 0.13, z + 0.16)], [0.007, 0.006], M["zinco"], 6)
    N.palla("leva_pomo", (mx - 0.1, my - 0.134, z + 0.172), 0.017, M["nero"], 1, 8, 5)
    gira(cilindro("interruttore", (0, 0, 0), 0.014, 0.01, M["verde"], lati=8), T(mx - 0.16, my - 0.15, z + 0.037, math.pi / 2))
    tubo("lampada_collo", [(mx - 0.15, my + 0.14, z + 0.07), (mx - 0.13, my + 0.14, z + 0.3), (mx - 0.03, my + 0.08, z + 0.38), (mx + 0.05, my + 0.02, z + 0.35)], [0.006] * 4, M["nero"], 6)
    gira(tornito("lampada_testa", [(0.045, 0.0), (0.03, 0.05), (0.012, 0.065)], M["nero"], T(0, 0, 0), 10), T(mx + 0.06, my + 0.01, z + 0.3, -0.35, -0.35))
    # la bilancia per i chiodi a peso
    bx, by = -0.9, y + 0.34
    box("bilancia_base", (bx, by, z), (0.3, 0.24, 0.05), M["verde"])
    box("bilancia_corpo", (bx, by + 0.04, z + 0.05), (0.2, 0.1, 0.2), M["verde"])
    gira(anello("bilancia_ghiera", [(0.1, 0.0), (0.1, 0.016), (0.091, 0.02), (0.088, 0.012)], M["zinco"], T(0, 0, 0), 20), T(bx, by - 0.01, z + 0.16, math.pi / 2))
    gira(_disco(M["etichette"], 0.09, Matrix.Identity(4), 1, 0, 20, riq("quadrante")), T(bx, by - 0.022, z + 0.16, math.pi / 2))
    gira(box("bilancia_ago", (0, 0, -0.012), (0.006, 0.004, 0.075), M["rosso"]), T(bx, by - 0.026, z + 0.16, 0, 0.5))
    tornito("bilancia_piatto", [(0.03, 0.0), (0.15, 0.03), (0.165, 0.055), (0.15, 0.04), (0.001, 0.012)], M["zinco"], T(bx, by, z + 0.25), 14)
    _disco(M["chiodi_ferro"], 0.118, T(bx, by, z + 0.283), 0.3, 0.016)
    for k in range(9):
        a, d = k * 2.4, 0.08 * math.sqrt(r.random())
        gira(box("chiodo_sciolto", (0, 0, 0), (0.05, 0.005, 0.005), M["ferro"]), T(bx + d * math.cos(a), by + d * math.sin(a), z + 0.297, 0, 0.2, a * 1.7))
    # scatole aperte di viti, il blocco dei conti, il passamontagna sul suo ceppo
    for k in range(3):
        xx = 1.26 + k * 0.2
        for q, w, a, b in ((0, -0.065, 0.18, 0.008), (0, 0.065, 0.18, 0.008), (-0.086, 0, 0.008, 0.13), (0.086, 0, 0.008, 0.13)):
            box("scatola_viti", (xx + q, y + 0.22 + w, z), (a, b, 0.06), M["legno_chiaro"])
        chiodame(M, ("zinco", "ottone", "ferro")[k], T(xx, y + 0.22, z + 0.036), 0.166, 0.124, r, 0.012, 3, 0.24)
        foglio(M, "scatola", (xx, y + 0.1495, z + 0.03), 0.13, "-y", 0.052)
    box("conti", (0.28, y + 0.24, z), (0.15, 0.21, 0.012), M["bianco"])
    box("conti_dorso", (0.28, y + 0.335, z), (0.152, 0.022, 0.015), M["rosso"])
    for k in range(6):
        box("conti_riga", (0.27, y + 0.16 + k * 0.026, z + 0.012), (0.1, 0.002, 0.0015), M["grigio"])
    gira(cilindro("matita", (0, 0, 0), 0.004, 0.16, M["giallo"], lati=6), T(0.3, y + 0.22, z + 0.017, math.pi / 2, 0, 0.5))
    cilindro("ceppo", (2.25, y + 0.3, z), 0.075, 0.03, M["noce"], lati=12)
    tornito("collo", [(0.05, 0.0), (0.05, 0.08)], M["nero"], T(2.25, y + 0.3, z + 0.03), 10)
    tornito("passamontagna", [(0.055, 0.06), (0.085, 0.12), (0.098, 0.2), (0.094, 0.27), (0.06, 0.325), (0.001, 0.345)], M["nero"], T(2.25, y + 0.3, z), 14)
    tornito("passamontagna_collo", [(0.088, 0.055), (0.09, 0.075), (0.08, 0.095)], M["nero"], T(2.25, y + 0.3, z), 14)
    for s in (-1, 1):                                                   # i due buchi, sulla testa di legno
        gira(tornito("passamontagna_occhio", [(0.001, 0.0), (0.02, 0.0), (0.021, 0.006), (0.001, 0.007)], M["legno_chiaro"], Matrix.Diagonal((1.15, 0.72, 1, 1)), 10), T(2.25 + s * 0.034, y + 0.212, z + 0.215, math.pi / 2 - 0.05, 0, s * 0.36))
    foglio(M, "prezzo3", (2.1, y + 0.14, z + 0.035), 0.12, "-y", pende=20)


# ------------------------------------------------------------------ le pareti

APPESI = (("bolt_cutters_01", -2.2, 2.34, 220, {}), ("pipe_wrench", -1.98, 2.3, 200, {}), ("cross_pein_hammer", -1.78, 2.32, 140, {}), ("cross_pein_hammer", -1.6, 2.32, 140, {"scala": 0.8}),
          ("combination_wrench", -1.42, 2.32, 120, {"ritto": True}), ("combination_wrench", -1.32, 2.32, 120, {"ritto": True, "scala": 0.85}), ("combination_wrench", -1.23, 2.32, 120, {"ritto": True, "scala": 0.72}),
          ("adjustable_wrench", -1.08, 2.3, 160, {}), ("tongue_groove_pliers", -0.92, 2.3, 160, {"ritto": True}), ("pliers", -0.78, 2.3, 160, {}), ("screwdrivers_02", -0.6, 2.32, 220, {"ritto": True}),
          ("ratchet_wrench", -0.42, 2.3, 180, {}), ("rusted_hacksaw", -1.3, 1.76, 220, {}), ("adjustable_wrench", -1.85, 1.82, 160, {"scala": 1.3}), ("pliers", -1.65, 1.8, 160, {}),
          ("cross_pein_hammer", -0.72, 1.84, 140, {}), ("ratchet_wrench", -0.5, 1.8, 180, {"scala": 1.1}), ("tongue_groove_pliers", -2.12, 1.8, 160, {"ritto": True}))


def sinistra(M, r):
    x = -X
    ob_pannello = O.arredo("pannello_forato", 24, 256, (x + 0.03, -1.32, 1.35), rot=0.0, misure=(0.04, 2.1, 1.15))
    ferro = ob_pannello.data.materials[0]
    ferro["tinta"] = True                                               # lo stesso pannello dell'officina, più spento
    ferro.diffuse_color = (*srgb(150, 158, 160)[:3], 1)
    for pid, y, cima, tris, come in APPESI:
        ob = O.arredo(pid, tris, 128, (x + 0.055, y, 0), rot=math.pi / 2, **come)
        alto, largo = max(v.co.z for v in ob.data.vertices), min(v.co.x for v in ob.data.vertices)
        ob.data.transform(Matrix.Translation((x + 0.055 - largo, 0, cima + 0.06 - alto)))
        gira(cilindro("chiodo", (0, 0, 0), 0.006, 0.05, M["zinco"], lati=6), T(x + 0.045, y, cima + 0.05, 0, math.pi / 2))
    # sotto, il mobile basso coi cassoni dei chiodi a peso, aperti davanti
    box("cassoni", (x + 0.24, -1.32, 0.0), (0.46, 2.1, 0.5), M["noce"])
    for k in range(5):
        y = -2.16 + k * 0.42
        chiodame(M, ("ferro", "zinco", "ferro", "ottone", "zinco")[k], T(x + 0.245, y, 0.64, 0, 0.36, 0), 0.47, 0.4, r, 0.05, 5, 0.42)
        foglio(M, f"prezzo{(0, 1, 0, 2, 1)[k]}", (x + 0.486, y, 0.545), 0.13, "+x")
        box("cassone_divisorio", (x + 0.24, y - 0.21, 0.5), (0.46, 0.02, 0.3), M["noce_scuro"])
    box("cassone_divisorio", (x + 0.24, -0.27, 0.5), (0.46, 0.02, 0.3), M["noce_scuro"])
    box("cassoni_bordo", (x + 0.47, -1.32, 0.48), (0.025, 2.1, 0.12), M["noce_scuro"])
    O.arredo("metal_toolbox", 520, 128, (x + 0.34, 0.05, 0.0), rot=math.pi / 2 + 0.1)
    cx, cy = x + 0.33, 0.66                                             # la cassa di assi, con la corda e il tubo per annaffiare
    box("cassa_fondo", (cx, cy, 0.0), (0.5, 0.5, 0.03), M["legno_chiaro"])
    for s in (-1, 1):
        for k in range(3):
            z = 0.03 + k * 0.105
            box("cassa_asse", (cx, cy + s * 0.24, z), (0.5, 0.018, 0.088), M["legno_chiaro"])
            box("cassa_asse", (cx + s * 0.24, cy, z), (0.018, 0.462, 0.088), M["legno_chiaro"])
        for w in (-1, 1):
            box("cassa_spigolo", (cx + s * 0.215, cy + w * 0.215, 0.03), (0.032, 0.032, 0.3), M["legno_chiaro"])
    foglio(M, "scatola", (cx + 0.2505, cy + 0.03, 0.2), 0.3, "+x")
    matassa(M, T(cx, cy, 0.125), 0.165, 0.021, "corda", 5)
    matassa(M, T(cx + 0.01, cy, 0.305, 0.06, 0.04), 0.15, 0.019, "plastica", 4)


def setacci(M):
    """La parete accanto al bancone: setacci per la farina, mensola con gli oli, catena e campanacci."""
    x = -X
    for k, (y, z, raggio) in enumerate(((0.16, 2.12, 0.24), (0.66, 2.2, 0.2), (0.42, 1.72, 0.17))):
        m = T(x, y, z, 0, math.pi / 2)
        gira(anello("setaccio", [(raggio, 0.0), (raggio, 0.1), (raggio - 0.012, 0.1), (raggio - 0.013, 0.03)], M["legno_chiaro"], T(0, 0, 0), 24), m)
        gira(anello("setaccio_cerchio", [(raggio + 0.001, 0.055), (raggio + 0.005, 0.06), (raggio + 0.005, 0.08), (raggio + 0.001, 0.085)], M["noce_scuro"], T(0, 0, 0), 24), m)
        _disco(M["rete"], raggio - 0.011, m @ T(0, 0, 0.035), 0.1)
        tubo("setaccio_chiodo", [(x, y, z + raggio - 0.02), (x + 0.12, y, z + raggio - 0.02)], [0.005, 0.005], M["ferro"], 5)
    box("mensola", (x + 0.11, 0.36, 1.18), (0.22, 1.1, 0.03), M["noce_scuro"])
    for y in (-0.06, 0.78):
        box("mensola_staffa", (x + 0.08, y, 1.06), (0.16, 0.025, 0.12), M["ferro"])
    for k in range(6):
        y = -0.1 + k * 0.175
        if k % 3 == 2:
            tornito("oliatore", [(0.048, 0.0), (0.05, 0.008), (0.05, 0.05), (0.046, 0.058), (0.018, 0.1), (0.014, 0.103), (0.014, 0.118), (0.008, 0.13)], M["zinco"], T(x + 0.11, y, 1.21), 12)
            tubo("oliatore_becco", [(x + 0.11, y, 1.33), (x + 0.13, y, 1.4), (x + 0.19, y, 1.47)], [0.007, 0.005, 0.003], M["zinco"], 6)
        else:
            barattolo(M, x + 0.11, y, 1.21, 0.055, 0.15, (1, 0, 0, 3, 6)[k % 5])
    for k in range(4):                                                  # campanacci
        y = 0.94 + k * 0.1
        tubo("campanaccio_gancio", [(x, y, 2.24 - k * 0.05), (x + 0.05, y, 2.24 - k * 0.05), (x + 0.05, y, 2.2 - k * 0.05)], [0.004] * 3, M["ferro"], 4)
        tornito("campanaccio", [(0.045 - k * 0.006, 0.0), (0.04 - k * 0.005, 0.07), (0.022, 0.1), (0.001, 0.104)], M["bronzo"], T(x + 0.05, y, 2.1 - k * 0.05), 12)
        N.palla("batacchio", (x + 0.05, y, 2.094 - k * 0.05), 0.01, M["ferro"], 1, 6, 4)


def _disco(mat, raggio, m, metri, gobba=0.0, lati=18, pezzo=None):
    """Un tondo piatto (o a cupola) con la texture stesa sopra, o col pezzo del foglio (riq) che lo riempie."""
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    c = bm.verts.new((0, 0, gobba))
    giro = [bm.verts.new((raggio * math.cos(a * math.tau / lati), raggio * math.sin(a * math.tau / lati), 0)) for a in range(lati)]
    for a in range(lati):
        f = bm.faces.new((c, giro[a], giro[(a + 1) % lati]))
        f.smooth = True
        for lo in f.loops:
            lo[lay].uv = (lo.vert.co.x / metri, lo.vert.co.y / metri)
            if pezzo:
                lo[lay].uv = tuple(pezzo[i] + (pezzo[i + 2] - pezzo[i]) * (lo.vert.co[i] / raggio / 2 + 0.5) for i in (0, 1))
    return _oggetto("disco", bm, mat, m)


def barattolo(M, x, y, z, raggio, alto, colore, giro=0.0, lati=14):
    """La latta: corpo di metallo col bordo che sporge e il coperchio incassato, l'etichetta tutta attorno, il manico se è grande.
    giro = 0: una delle due facce dell'etichetta guarda verso -x."""
    m = T(x, y, z, 0, 0, giro + math.pi / 2)
    tornito("latta", [(raggio * 0.985, 0.0), (raggio, 0.006), (raggio, alto * 0.93), (raggio * 1.035, alto * 0.95), (raggio * 1.035, alto), (raggio * 0.93, alto), (raggio * 0.9, alto - 0.007), (0.001, alto - 0.007)], M["zinco"], m, lati)
    fascia(M, f"latta{colore}", raggio + 0.0015, alto * 0.06, alto * 0.88, m, lati)
    if raggio > 0.1:                                                    # il manico abbassato davanti
        q = raggio * 1.05
        tubo("latta_manico", [(q * math.sin(t), -q * math.cos(t) * 1.03, alto * 0.84 - 0.1 * math.cos(t)) for t in [-math.pi / 2 + math.pi * k / 8 for k in range(9)]], [0.004] * 9, M["ferro"], 4).data.transform(T(x, y, z, 0, 0, giro - math.pi / 2))


def bomboletta(M, x, y, z, raggio, alto, colore, giro=0.0):
    m = T(x, y, z, 0, 0, giro)
    fascia(M, f"spray{colore}", raggio, 0.0, alto * 0.76, m, 10)
    tornito("bomboletta_collo", [(raggio, alto * 0.76), (raggio * 0.62, alto * 0.83)], M["zinco"], m, 10)
    tornito("bomboletta_tappo", [(raggio * 0.72, alto * 0.8), (raggio * 0.7, alto * 0.97), (raggio * 0.6, alto), (0.001, alto)], M["bianco"], m, 10)


def destra(M, r):
    """Lo scaffale delle vernici, a tutta parete; in cima le taniche e gli annaffiatoi."""
    y0, y1, d = -1.75, 0.95, 0.38
    x = X - d / 2
    box("scaffale_fondo", (X - 0.012, (y0 + y1) / 2, 0), (0.02, y1 - y0, 2.15), M["noce"])
    for y in (y0, (y0 * 2 + y1) / 3, (y0 + y1 * 2) / 3, y1):
        box("scaffale_fianco", (x, y, 0), (d, 0.035, 2.15), M["noce_scuro"])
    for k, z in enumerate((0.08, 0.52, 0.92, 1.3, 1.68, 2.13)):
        box("scaffale_ripiano", (x, (y0 + y1) / 2, z), (d, y1 - y0, 0.028), M["noce_scuro"])
    l = (y1 - y0) / 3
    for c in range(3):
        a, b = y0 + c * l + 0.04, y0 + (c + 1) * l - 0.04
        for k, z in enumerate((0.108, 0.548, 0.948, 1.328, 1.708)):
            raggio, alto = ((0.13, 0.3), (0.09, 0.2), (0.09, 0.2), (0.06, 0.13), (0.034, 0.19))[k]
            y = a + raggio
            tinta = r.randrange(8)
            while y + raggio < b:
                if r.random() > 0.08:
                    for p in range(2 if k == 3 else 1):
                        if k == 4:                                      # bombolette
                            bomboletta(M, X - d + 0.09 + r.uniform(0, 0.02), y, z, raggio, alto, tinta, r.uniform(0, 6))
                        else:
                            barattolo(M, X - d + raggio + 0.03 + r.uniform(0, 0.02), y, z + p * (alto + 0.002), raggio, alto, tinta, r.uniform(-0.28, 0.28))
                y += raggio * 2 + 0.012
                if r.random() < 0.45:
                    tinta = r.randrange(8)
    for k, (y, m) in enumerate(((-1.4, "verde"), (-0.4, "zinco"), (0.55, "plastica"))):      # annaffiatoi
        tornito("annaffiatoio", [(0.1, 0), (0.106, 0.01), (0.11, 0.16), (0.104, 0.18), (0.07, 0.21), (0.07, 0.225), (0.062, 0.225), (0.06, 0.2)], M[m], T(x, y, 2.158), 16)
        tubo("becco", [(x, y + 0.09, 2.19), (x, y + 0.17, 2.27), (x, y + 0.27, 2.42)], [0.021, 0.015, 0.012], M[m], 8)
        gira(tornito("cipolla", [(0.012, 0.0), (0.04, 0.045), (0.04, 0.052), (0.001, 0.056)], M["ottone"], T(0, 0, 0), 12), T(x, y + 0.262, 2.41, -math.radians(50)))
        arco = [(x, y + 0.055 * math.cos(t) * 2 - 0.06, 2.34 + 0.125 * math.sin(t)) for t in [math.pi * q / 8 * 1.12 for q in range(9)]]
        tubo("manico", arco + [(x, y - 0.112, 2.22)], [0.008] * 10, M[m], 6)


def campagna(M, r):
    """Vicino alla porta: secchi uno dentro l'altro, la scala, zappe e rastrelli nel bidone, la carriola no perché non ci si passa."""
    tubo("secchio_manico", [(1.0 + 0.157 * math.cos(t), -Y + 0.3 - 0.05 * math.sin(t), 0.475 + 0.12 * math.sin(t)) for t in [math.pi * q / 8 for q in range(9)]], [0.004] * 9, M["ferro"], 5)
    for k in range(5):
        tornito("secchio", [(0.11, 0), (0.15, 0.25), (0.157, 0.25), (0.157, 0.262), (0.145, 0.262), (0.12, 0.06)], M["zinco" if k % 2 == 0 else "ferro"], T(1.0, -Y + 0.3, k * 0.055), 18)
    O.arredo("wooden_ladder", 500, 128, (X - 0.42, -2.72, 0), rot=math.pi / 2, scala=1.1)
    bx, by = -2.25, -Y + 0.42
    tornito("bidone", [(0.2, 0), (0.24, 0.55), (0.255, 0.55), (0.255, 0.575), (0.235, 0.575), (0.21, 0.1)], M["zinco"], T(bx, by, 0), 16)
    for k, (attrezzo, a, p) in enumerate((("zappa", 0.4, 0.1), ("rastrello", 1.9, 0.12), ("pala", 3.3, 0.1), ("scopa", 5.1, 0.11))):
        m = T(bx, by, 0.05) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(p, 4, "Y")
        gira(cilindro("manico", (0.03, 0, 0), 0.014, 1.35, M["legno_chiaro"], lati=7), m)
        if attrezzo == "zappa":
            gira(tubo("zappa_collo", [(0.03, 0, 1.33), (0.03, 0, 1.4)], [0.022, 0.022], M["ferro"], 8), m)
            sagoma("zappa", [(0.0, -0.05), (0.2, -0.085), (0.215, 0.0), (0.2, 0.085), (0.0, 0.05)], 0.008, M["ferro"], m @ T(0.045, 0, 1.385, math.pi / 2, 0.25))
        elif attrezzo == "rastrello":
            gira(box("rastrello", (0.03, 0, 1.35), (0.03, 0.36, 0.025), M["ferro"]), m)
            for q in range(8):
                gira(box("dente", (0.07, -0.16 + q * 0.046, 1.35), (0.07, 0.008, 0.012), M["ferro"]), m)
        elif attrezzo == "pala":
            gira(tubo("pala_collo", [(0.03, 0, 1.24), (0.03, 0, 1.42)], [0.021, 0.014], M["ferro"], 8), m)
            sagoma("pala", [(-0.1, 0.0), (0.1, 0.0), (0.108, 0.14), (0.075, 0.24), (0.0, 0.3), (-0.075, 0.24), (-0.108, 0.14)], 0.008, M["zinco"], m @ T(0.04, 0, 1.34, 0, 0, math.pi / 2))
        else:
            sagoma("scopa", [(-0.1, 0.0), (-0.04, -0.03), (0.04, -0.03), (0.1, 0.0), (0.14, 0.045), (-0.14, 0.045)], 0.05, M["rosso"], m @ T(0.03, 0, 1.35, 0, 0, math.pi / 2))
            for q in range(7):                                          # i ciuffi di saggina, aperti a ventaglio
                sagoma("setole", [(-0.019, 0.0), (0.019, 0.0), (0.027, 0.13), (-0.027, 0.13)], 0.05, M["setole"], m @ T(0.03, 0, 1.394, 0, 0, math.pi / 2) @ T(-0.117 + q * 0.039, 0, 0, 0, (q - 3) * 0.055))
    for k, x in enumerate((-1.75, -1.3, -0.9)):                         # in vetrina, sul davanzale
        barattolo(M, x, -Y + 0.0, 0.592, 0.08, 0.17, (2, 0, 1)[k], -math.pi / 2)
    for x in (1.5, 2.1):
        matassa(M, T(x, -Y + 0.02, 0.635), 0.075, 0.011, "corda" if x < 2 else "filo_rame", 4)


def interno(M):
    r = random.Random(24)
    N.guscio({**M, "legno": M["salvia"]}, True)                         # infissi verdi come la porta
    quadro("uscita_scritta", (0, -Y + 0.0565, N.VETRINA[3] + 0.18), 0.42, 0.1575, M["luce_uscita"], "+y", riq("uscita"))
    foglio(M, "credito", (X - 0.026, 2.2, 1.85), 0.62, "-x", bordo="noce_scuro")
    foglio(M, "arrotino", (-X + 0.026, 2.25, 1.95), 0.62, "+x", bordo="noce_scuro")
    x0, x1, _, z1 = N.VETRINA
    N.quadro("strada", ((x0 + x1) / 2, -Y - 0.1, z1 / 2), x1 - x0, z1, M["strada"], "+y", (0, 0, 1, 1))
    cima = minuteria(M, r)
    rastrelliera(M, cima)
    chiavi(M, r)
    N.porta_retro(M, 1.98)
    cartello(M, "orologio", (1.98, Y - 0.03, 2.55), 0.36, "-y", 0, 0.03)
    bancone(M, r)
    sinistra(M, r)
    setacci(M)
    destra(M, r)
    campagna(M, r)
    for ob in [o for o in bpy.data.objects if o.name.startswith(("sorgente_", "Icosphere"))]:      # gli originali degli arredi, e la palla che l'importatore glTF lascia nascosta: finirebbero nel gioco
        bpy.data.objects.remove(ob, do_unlink=True)
    TB.vesti(M)


VEDUTE = (((0.45, -2.95, 1.62), (-0.35, 2.0, 1.45), 17), ((1.3, 0.75, 1.65), (-2.6, -1.9, 1.15), 17), ((-1.0, 0.7, 1.65), (2.7, -1.1, 1.15), 17), ((0.1, -0.2, 1.6), (-0.9, 3.2, 1.55), 20))

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    TB.collega_texture()
    LC.affina()
    bpy.data.objects["uscita"].visible_diffuse = False
    LC.cuoci(TB.LUCI, 32 if "--piccole" in args else 160, forza_luci=1.0)
    print("TRIANGOLI", N.dividi())
    esporta_prop(NOME)
    apri_stanze.apri(NOME)                                              # la porta vera la mette il gioco: World/StanzeVere.cs
    finta = os.path.join(apri_stanze.PROPS, NOME + "_porta.json")       # la porta ferma serve solo alle stanze della Gym
    if os.path.exists(finta):
        os.remove(finta)
    if "--senza-anteprima" not in args:
        LC.anteprima()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"{NOME}_{k + 1}", da, verso, lente, [], 16, 1280, 720)
