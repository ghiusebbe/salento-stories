"""
Interno della Ferramenta Mesciu Cosimo, a Galatina (oggetto unico "ferramenta_interno"): ci si entra a piedi dalla porta (World/StanzeVere.cs,
World/StanzaFerma.cs). Stessa stanza del tabacchi, 5,6 x 6,6 m sotto una volta a crociera di pietra leccese. In fondo il bancone col piano di legno e,
dietro, il muro dei cassettini della minuteria, ognuno col suo pezzo attaccato davanti; sopra, la rastrelliera coi fucili da caccia. A sinistra gli
attrezzi appesi, a destra vernici e corde, vicino alla porta secchi, scala e attrezzi per la campagna.

Guscio, volta e cassa sono di negozio.py e tabacchi.py; attrezzi da Poly Haven (CC0) e pannello forato da Sketchfab, gli stessi di officina.py
(Tools/sorgenti/officina). Scritte: Tools/caratteri (licenza OFL).

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y, bancone verso +Y. In Unity (x, z, y). Gli ingombri sono ripetuti in
StanzaFerma.cs: si cambiano insieme.

    git lfs pull --include="Tools/ref_models/polyhaven/**,Tools/ref_models/sketchfab/pannello_forato/model.glb"
    blender -b -t 4 --python Tools/modelli/ferramenta.py                      # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/ferramenta.py -- --piccole -v1     # solo la prima veduta, in fretta
"""
import math
import os
import random
import sys

import bpy
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune  # noqa: E402
import luce_cotta as LC  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
import officina as O  # noqa: E402
import apri_stanze  # noqa: E402
from _comune import RADICE, box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo  # noqa: E402
from negozio import ALTA, BANCO_ALTO, BANCO_FONDO, BANCO_Y, LARGA, T, X, Y, cartello, tornito  # noqa: E402

NOME = "ferramenta_interno"
VERNICI = ((176, 36, 32), (232, 186, 44), (38, 84, 150), (52, 116, 70), (240, 236, 224), (196, 96, 40), (112, 70, 46), (96, 160, 190))


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"zinco": (168, 174, 178), "corda": (186, 156, 104), "ferro": (74, 76, 80), "canna": (44, 44, 50), "calcio": (116, 66, 34), "catena": (128, 130, 134),
                 "cassetto": (134, 92, 56), "filo_rame": (184, 104, 58), "plastica": (30, 70, 130)}.items():
        M[k] = materiale("fer_" + k, srgb(*v))
    M["scritta"] = materiale("neon_scritta", srgb(226, 184, 92), emissione=srgb(226, 184, 92))     # accesa: la luce cotta sporca le lettere sottili
    for i, v in enumerate(VERNICI):
        M[f"vernice{i}"] = materiale(f"fer_vernice{i}", srgb(*v))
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


# ------------------------------------------------------------------ dietro il banco

def minuteria(M, r):
    """Il muro dei cassettini: undici file per quattordici, ognuno col pomo e col campione di quello che c'è dentro."""
    x0, x1, z0, nx, nz = -X + 0.02, 1.36, 0.1, 16, 9
    lx, lz = (x1 - x0) / nx, 0.155
    box("mobile", ((x0 + x1) / 2, Y - 0.15, 0), (x1 - x0, 0.3, z0 + nz * lz + 0.04), M["noce_scuro"])
    for i in range(nx):
        for j in range(nz):
            x, z = x0 + (i + 0.5) * lx, z0 + j * lz
            aperto = 0.1 if (i, j) in ((5, 5), (11, 6)) else 0.0        # due lasciati mezzi aperti
            box("cassettino", (x, Y - 0.308 - aperto / 2, z + 0.008), (lx - 0.018, 0.018 + aperto, lz - 0.016), M["cassetto"])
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
    c = lungo * 0.36
    tubo("calcio", [(x - lungo / 2, y, z - 0.055), (x - lungo / 2 + 0.16, y, z - 0.035), (x - lungo / 2 + c * 0.75, y, z - 0.005)], [0.042, 0.032, 0.02], M["calcio"], 7)
    box("bascula", (x - lungo / 2 + c * 0.9, y, z - 0.022), (c * 0.35, 0.034, 0.05), M["ferro"])
    tubo("astina", [(x - lungo / 2 + c * 1.05, y, z - 0.014), (x - lungo / 2 + c * 1.75, y, z - 0.008)], [0.024, 0.017], M["calcio"], 7)
    for dy in ((-0.012, 0.012) if doppio else (0.0,)):
        tubo("canna", [(x - lungo / 2 + c, y + dy, z + 0.012), (x + lungo / 2, y + dy, z + 0.012)], [0.0125, 0.0105], M["canna"], 7)
    box("grilletto", (x - lungo / 2 + c * 0.82, y, z - 0.06), (0.07, 0.008, 0.008), M["ferro"])
    if cannocchiale:
        tubo("cannocchiale", [(x - 0.16, y, z + 0.06), (x + 0.12, y, z + 0.06)], [0.02, 0.02], M["nero"], 8)
        for q in (-0.08, 0.05):
            box("attacco", (x + q, y, z + 0.015), (0.02, 0.02, 0.03), M["nero"])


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
        for dx in (-0.3, 0.32):
            box("piolo", (x + dx, Y - 0.085, z - 0.035), (0.022, 0.11, 0.018), M["ottone"])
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
        gira(cilindro("chiodo", (0, 0, 0), 0.01, 0.1, M["ferro"], lati=6), T(xx, Y, 2.5, math.pi / 2))
        matassa(M, T(xx, Y - 0.06, 2.33, math.pi / 2), 0.125, 0.018, ("catena", "filo_rame", "corda")[k], 3)


def matassa(M, m, raggio, spesso, mat, giri, lati=14):
    """Giri di corda o di filo, non proprio uno sull'altro."""
    for g in range(giri):
        pt = [(raggio * (1 + 0.06 * math.sin(g * 2.1)) * math.cos(a * math.tau / lati), raggio * (1 + 0.06 * math.cos(g * 1.7)) * math.sin(a * math.tau / lati), (g - giri / 2) * spesso * 1.5) for a in range(lati + 1)]
        gira(tubo("matassa", pt, [spesso] * len(pt), M[mat], 5), m)


def bancone(M, r):
    y, z = BANCO_Y, BANCO_ALTO
    box("banco", (0, y + BANCO_FONDO / 2 + 0.03, 0.1), (LARGA, BANCO_FONDO - 0.08, z - 0.16), M["noce"])
    box("banco_zoccolo", (0, y + BANCO_FONDO / 2 + 0.05, 0), (LARGA, BANCO_FONDO - 0.1, 0.1), M["nero"])
    box("banco_piano", (0, y + BANCO_FONDO / 2, z - 0.06), (LARGA, BANCO_FONDO + 0.06, 0.06), M["noce_scuro"])
    TB.pannelli(M, -X + 0.03, X - 0.03, y + 0.07, 0.1, z - 0.2, 7)
    box("metro", (-0.45, y + 0.02, z), (1.0, 0.025, 0.006), M["ottone"])      # il metro d'ottone inchiodato sull'orlo
    for k in range(11):
        box("tacca", (-0.95 + k * 0.1, y + 0.02, z + 0.006), (0.004, 0.025 if k % 5 else 0.034, 0.002), M["nero"])
    N.cassa(M, N.CASSA_X, z, M["grigio"])
    O.arredo("bench_vice_01", 900, 128, (-2.32, y + 0.28, z - 0.035), rot=-0.25)     # il dado sotto la base sta dentro il piano
    # la macchina delle chiavi: basamento, motore, due morsetti, la fresa e la lampadina
    mx, my = -1.62, y + 0.33
    box("duplica", (mx, my, z), (0.42, 0.3, 0.07), M["rosso"])
    box("duplica_motore", (mx - 0.08, my + 0.07, z + 0.07), (0.24, 0.15, 0.17), M["rosso"])
    gira(cilindro("fresa", (0, 0, 0), 0.05, 0.014, M["zinco"], lati=16), T(mx + 0.06, my + 0.05, z + 0.15, 0, math.pi / 2))
    gira(cilindro("albero", (0, 0, 0), 0.014, 0.16, M["ferro"], lati=8), T(mx + 0.04, my + 0.05, z + 0.15, 0, math.pi / 2))
    for q in (-0.02, 0.13):
        box("morsetto", (mx + q, my - 0.07, z + 0.07), (0.06, 0.07, 0.05), M["ferro"])
        gira(cilindro("galletto", (0, 0, 0), 0.018, 0.03, M["ottone"], lati=6), T(mx + q, my - 0.07, z + 0.12))
    # la bilancia per i chiodi a peso
    bx, by = -0.9, y + 0.34
    box("bilancia_base", (bx, by, z), (0.3, 0.24, 0.05), M["verde"])
    box("bilancia_corpo", (bx, by + 0.04, z + 0.05), (0.2, 0.1, 0.2), M["verde"])
    gira(cilindro("bilancia_quadrante", (0, 0, 0), 0.08, 0.012, M["bianco"], lati=16), T(bx, by - 0.01, z + 0.16, math.pi / 2))
    box("bilancia_ago", (bx + 0.014, by - 0.026, z + 0.16), (0.006, 0.004, 0.06), M["rosso"])
    tornito("bilancia_piatto", [(0.03, 0.0), (0.15, 0.03), (0.165, 0.055), (0.15, 0.04), (0.001, 0.012)], M["zinco"], T(bx, by, z + 0.25), 14)
    for k in range(26):
        a, d = k * 2.4, 0.1 * math.sqrt(r.random())
        gira(box("chiodo_sciolto", (0, 0, 0), (0.05, 0.005, 0.005), M["ferro"]), T(bx + d * math.cos(a), by + d * math.sin(a), z + 0.29 + 0.004 * (k % 4), 0, 0.2, a * 1.7))
    # scatole aperte di viti, il blocco dei conti, il passamontagna sul suo ceppo
    for k in range(3):
        xx = 1.26 + k * 0.2
        box("scatola_viti", (xx, y + 0.22, z), (0.17, 0.13, 0.05), M["legno_chiaro"])
        box("scatola_dentro", (xx, y + 0.22, z + 0.05), (0.15, 0.11, 0.004), M[("zinco", "ottone", "ferro")[k]])
        for q in range(9):
            gira(box("vitina", (0, 0, 0), (0.035, 0.007, 0.007), M[("zinco", "ottone", "ferro")[k]]), T(xx + r.uniform(-0.055, 0.055), y + 0.22 + r.uniform(-0.035, 0.035), z + 0.056, 0, 0, r.uniform(0, 3)))
    box("conti", (0.28, y + 0.24, z), (0.15, 0.21, 0.012), M["bianco"])
    gira(cilindro("matita", (0, 0, 0), 0.004, 0.16, M["giallo"], lati=6), T(0.24, y + 0.18, z + 0.017, math.pi / 2, 0, 0.5))
    cilindro("ceppo", (2.25, y + 0.3, z), 0.075, 0.03, M["noce"], lati=12)
    tornito("collo", [(0.05, 0.0), (0.05, 0.08)], M["nero"], T(2.25, y + 0.3, z + 0.03), 10)
    tornito("passamontagna", [(0.055, 0.06), (0.085, 0.12), (0.098, 0.2), (0.094, 0.27), (0.06, 0.325), (0.001, 0.345)], M["nero"], T(2.25, y + 0.3, z), 14)
    box("passamontagna_occhi", (2.25, y + 0.212, z + 0.215), (0.11, 0.02, 0.035), M["legno_chiaro"])


# ------------------------------------------------------------------ le pareti

APPESI = (("bolt_cutters_01", -2.2, 2.34, 220, {}), ("pipe_wrench", -1.98, 2.3, 200, {}), ("cross_pein_hammer", -1.78, 2.32, 140, {}), ("cross_pein_hammer", -1.6, 2.32, 140, {"scala": 0.8}),
          ("combination_wrench", -1.42, 2.32, 120, {"ritto": True}), ("combination_wrench", -1.32, 2.32, 120, {"ritto": True, "scala": 0.85}), ("combination_wrench", -1.23, 2.32, 120, {"ritto": True, "scala": 0.72}),
          ("adjustable_wrench", -1.08, 2.3, 160, {}), ("tongue_groove_pliers", -0.92, 2.3, 160, {"ritto": True}), ("pliers", -0.78, 2.3, 160, {}), ("screwdrivers_02", -0.6, 2.32, 220, {"ritto": True}),
          ("ratchet_wrench", -0.42, 2.3, 180, {}), ("rusted_hacksaw", -1.3, 1.76, 220, {}), ("adjustable_wrench", -1.85, 1.82, 160, {"scala": 1.3}), ("pliers", -1.65, 1.8, 160, {}),
          ("cross_pein_hammer", -0.72, 1.84, 140, {}), ("ratchet_wrench", -0.5, 1.8, 180, {"scala": 1.1}), ("tongue_groove_pliers", -2.12, 1.8, 160, {"ritto": True}))


def sinistra(M, r):
    x = -X
    O.arredo("pannello_forato", 24, 256, (x + 0.03, -1.32, 1.35), rot=math.pi, misure=(0.04, 2.1, 1.15))
    for pid, y, cima, tris, come in APPESI:
        ob = O.arredo(pid, tris, 128, (x + 0.055, y, 0), rot=math.pi / 2, **come)
        alto, largo = max(v.co.z for v in ob.data.vertices), min(v.co.x for v in ob.data.vertices)
        ob.data.transform(Matrix.Translation((x + 0.055 - largo, 0, cima + 0.06 - alto)))
        gira(cilindro("chiodo", (0, 0, 0), 0.006, 0.05, M["zinco"], lati=6), T(x + 0.045, y, cima + 0.05, 0, math.pi / 2))
    # sotto, il mobile basso coi cassoni dei chiodi a peso, aperti davanti
    box("cassoni", (x + 0.24, -1.32, 0.0), (0.46, 2.1, 0.5), M["noce"])
    for k in range(5):
        y = -2.16 + k * 0.42
        m = gira(box("cassone", (0, 0, 0), (0.34, 0.38, 0.02), M[("ferro", "zinco", "ferro", "ottone", "zinco")[k]]), T(x + 0.27, y, 0.66, 0, 0.42, 0))
        for q in range(30):
            a, b = r.uniform(-0.13, 0.13), r.uniform(-0.15, 0.15)
            gira(box("chiodo_sciolto", (0, 0, 0), (0.07, 0.007, 0.007), m.data.materials[0]), T(x + 0.27, y, 0.66, 0, 0.42, 0) @ T(a, b, 0.024, 0, 0.1, r.uniform(0, 3)))
        box("cassone_divisorio", (x + 0.24, y - 0.21, 0.5), (0.46, 0.02, 0.3), M["noce_scuro"])
    box("cassone_divisorio", (x + 0.24, -0.27, 0.5), (0.46, 0.02, 0.3), M["noce_scuro"])
    box("cassoni_bordo", (x + 0.47, -1.32, 0.48), (0.025, 2.1, 0.12), M["noce_scuro"])
    O.arredo("metal_toolbox", 520, 128, (x + 0.34, 0.05, 0.0), rot=math.pi / 2 + 0.1)
    box("cassa_legno", (x + 0.33, 0.66, 0.0), (0.5, 0.5, 0.32), M["legno_chiaro"])
    for k in range(4):                                                  # matasse di corda nella cassa e sopra
        matassa(M, T(x + 0.33, 0.66, 0.36 + k * 0.075, 0, 0.05 * (-1) ** k, k), 0.15, 0.019, "corda" if k % 2 == 0 else "plastica", 3)


def setacci(M):
    """La parete accanto al bancone: setacci per la farina, mensola con gli oli, catena e campanacci."""
    x = -X
    for k, (y, z, raggio) in enumerate(((0.16, 2.12, 0.24), (0.66, 2.2, 0.2), (0.42, 1.72, 0.17))):
        m = T(x, y, z, 0, math.pi / 2)
        gira(tornito("setaccio", [(raggio - 0.012, 0.0), (raggio - 0.012, 0.1), (raggio, 0.1), (raggio, 0.0)], M["legno_chiaro"], T(0, 0, 0), 18), m)
        gira(cilindro("rete", (0, 0, 0.03), raggio - 0.012, 0.004, M["zinco"], lati=18), m)
    box("mensola", (x + 0.11, 0.36, 1.18), (0.22, 1.1, 0.03), M["noce_scuro"])
    for y in (-0.06, 0.78):
        box("mensola_staffa", (x + 0.08, y, 1.06), (0.16, 0.025, 0.12), M["ferro"])
    for k in range(6):
        y = -0.1 + k * 0.175
        if k % 3 == 2:
            tornito("oliatore", [(0.05, 0.0), (0.055, 0.05), (0.02, 0.1), (0.01, 0.13)], M["filo_rame"], T(x + 0.11, y, 1.21), 12)
            tubo("oliatore_becco", [(x + 0.11, y, 1.33), (x + 0.13, y, 1.4), (x + 0.19, y, 1.47)], [0.008, 0.006, 0.003], M["filo_rame"], 6)
        else:
            barattolo(M, x + 0.11, y, 1.21, 0.055, 0.15, (1, 0, 0, 3, 6)[k % 5])
    for k in range(4):                                                  # campanacci
        y = 0.94 + k * 0.1
        tubo("campanaccio_gancio", [(x, y, 2.24 - k * 0.05), (x + 0.05, y, 2.24 - k * 0.05), (x + 0.05, y, 2.2 - k * 0.05)], [0.004] * 3, M["ferro"], 4)
        tornito("campanaccio", [(0.045 - k * 0.006, 0.0), (0.04 - k * 0.005, 0.07), (0.022, 0.1), (0.001, 0.104)], M["filo_rame"], T(x + 0.05, y, 2.1 - k * 0.05), 10)


def barattolo(M, x, y, z, raggio, alto, colore):
    cilindro("latta", (x, y, z), raggio, alto, M["zinco"], lati=12)
    cilindro("latta_fascia", (x, y, z + alto * 0.16), raggio + 0.002, alto * 0.62, M[f"vernice{colore}"], lati=12)
    cilindro("latta_coperchio", (x, y, z + alto), raggio * 0.9, 0.008, M[f"vernice{colore}"], lati=12)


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
                            cilindro("bomboletta", (X - d + 0.09, y, z), raggio, alto * 0.8, M[f"vernice{tinta}"], lati=8)
                            cilindro("bomboletta_tappo", (X - d + 0.09, y, z + alto * 0.8), raggio * 0.8, alto * 0.2, M["bianco"], lati=8)
                        else:
                            barattolo(M, X - d + raggio + 0.03, y, z + p * (alto + 0.008), raggio, alto, tinta)
                y += raggio * 2 + 0.012
                if r.random() < 0.45:
                    tinta = r.randrange(8)
    for k, (y, m) in enumerate(((-1.4, "verde"), (-0.4, "zinco"), (0.55, "plastica"))):      # annaffiatoi
        tornito("annaffiatoio", [(0.1, 0), (0.11, 0.2), (0.07, 0.25)], M[m], T(x, y, 2.158), 12)
        tubo("becco", [(x, y + 0.09, 2.2), (x, y + 0.2, 2.34), (x, y + 0.27, 2.42)], [0.018, 0.014, 0.028], M[m], 6)
        tubo("manico", [(x, y - 0.1, 2.22), (x, y - 0.17, 2.34), (x, y - 0.05, 2.44), (x, y + 0.04, 2.4)], [0.009] * 4, M[m], 5)


def campagna(M, r):
    """Vicino alla porta: secchi uno dentro l'altro, la scala, zappe e rastrelli nel bidone, la carriola no perché non ci si passa."""
    for k in range(5):
        tornito("secchio", [(0.11, 0), (0.15, 0.25), (0.157, 0.25), (0.157, 0.262), (0.145, 0.262), (0.12, 0.06)], M["zinco" if k % 2 == 0 else "ferro"], T(1.0, -Y + 0.3, k * 0.055), 14)
    O.arredo("wooden_ladder", 500, 128, (X - 0.42, -2.72, 0), rot=math.pi / 2, scala=1.1)
    bx, by = -2.25, -Y + 0.42
    tornito("bidone", [(0.2, 0), (0.24, 0.55), (0.255, 0.55), (0.255, 0.575), (0.235, 0.575), (0.21, 0.1)], M["zinco"], T(bx, by, 0), 16)
    for k, (attrezzo, a, p) in enumerate((("zappa", 0.4, 0.1), ("rastrello", 1.9, 0.12), ("pala", 3.3, 0.1), ("scopa", 5.1, 0.11))):
        m = T(bx, by, 0.05) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(p, 4, "Y")
        gira(cilindro("manico", (0.03, 0, 0), 0.014, 1.35, M["legno_chiaro"], lati=7), m)
        if attrezzo == "zappa":
            gira(box("zappa", (0.1, 0, 1.36), (0.2, 0.14, 0.012), M["ferro"]), m)
        elif attrezzo == "rastrello":
            gira(box("rastrello", (0.03, 0, 1.35), (0.03, 0.36, 0.025), M["ferro"]), m)
            for q in range(8):
                gira(box("dente", (0.07, -0.16 + q * 0.046, 1.35), (0.07, 0.008, 0.012), M["ferro"]), m)
        elif attrezzo == "pala":
            gira(box("pala", (0.03, 0, 1.33), (0.02, 0.22, 0.28), M["ferro"]), m)
        else:
            gira(box("scopa", (0.03, 0, 1.34), (0.06, 0.28, 0.05), M["rosso"]), m)
            gira(box("setole", (0.03, 0, 1.39), (0.08, 0.3, 0.1), M["giallo"]), m)
    for k, x in enumerate((-1.75, -1.3, -0.9)):                         # in vetrina, sul davanzale
        barattolo(M, x, -Y + 0.0, 0.595, 0.08, 0.17, (2, 0, 1)[k])
    for x in (1.5, 2.1):
        matassa(M, T(x, -Y + 0.0, 0.64), 0.09, 0.016, "corda" if x < 2 else "filo_rame", 3)


def interno(M):
    r = random.Random(24)
    N.guscio(M, True)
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
