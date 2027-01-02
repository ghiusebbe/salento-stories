"""
Interno di Abbigliamento Cielo, a Galatina (oggetto unico "boutique_interno"): ci si entra a piedi dalla porta (World/StanzeVere.cs). È la stanza in
allestimento, aspettando la collezione nuova: stand e grucce vuoti, manichini da sarta nudi, scaffali con le scatole chiuse, banco, camerino, specchio.
Di vestiti non ce n'è nessuno, apposta: l'utente li vuole fare in una sessione sua. Quando ci saranno, vanno appesi a STAND e su TAVOLO.

Stessa stanza delle botteghe, 5,6 x 6,6 m sotto una volta a crociera (guscio di negozio.py, volta di tabacchi.py), infissi petrolio. Chi serve lo mette il
gioco (campo "interno" del luogo in world.json); gli ingombri sono ripetuti in World/StanzaFerma.cs: si cambiano insieme. Poltrona
e pianta di Poly Haven (CC0), con officina.arredo.

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y. In Unity (x, z, y).

    python3 Tools/modelli/boutique_texture.py && python3 Tools/modelli/finiture_texture.py   # i disegni, poi i rilievi
    git lfs pull --include="Tools/ref_models/polyhaven/{modern_arm_chair_01,potted_plant_02}/**"
    blender -b -t 4 --python Tools/modelli/boutique.py                    # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/boutique.py -- --piccole -v1   # solo la prima veduta, in fretta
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
import luce_mappa as LM  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
import officina as O  # noqa: E402
import finiture as F  # noqa: E402
import apri_stanze  # noqa: E402
import boutique_texture as BT  # noqa: E402
from _comune import box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo, uv_cubo  # noqa: E402
from ferramenta import gira  # noqa: E402
from negozio import T, X, Y, quadro, tornito  # noqa: E402

NOME = "boutique_interno"
STAND = ((-X + 0.34, -2.75, -0.2), (X - 0.34, -2.3, -0.35))           # le aste a muro: x, da y, a y
TAVOLO = (0.0, -0.75, 0.78)                                           # il tavolo in mezzo: centro e piano
CAMERINO = (1.35, X, 1.9)                                             # da x, a x, filo della tenda
BANCO = (-2.1, 0.35, 1.55, 2.1)                                       # x0, x1, y0, y1
TB.LAMPADE = ((-1.35, -1.5), (1.35, -1.5), (-1.35, 1.6), (1.35, 1.2))


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"petrolio_scuro": (12, 58, 64), "cipria": (232, 196, 182), "panna": (244, 236, 222), "terra": (178, 88, 60), "tenda": (150, 60, 48), "lino": (222, 206, 180), "oro": (200, 156, 84), "scuro": (34, 32, 34),
                 }.items():
        M[k] = F.tessuto("bou_" + k, v) if k in ("cipria", "tenda", "lino") else F.vernice("bou_" + k, v) if k in ("petrolio_scuro", "panna", "terra") else materiale("bou_" + k, srgb(*v))
    M["betulla"], M["gruccia"] = F.legno("bou_betulla", (214, 180, 134)), F.legno("bou_gruccia", (176, 128, 80))
    M["petrolio"] = F.vernice("bou_petrolio", (20, 92, 100))
    M["fogli"] = N.tex("bou_t_fogli", "bou_fogli")
    M["accesi"] = N.tex("neon_bou_fogli", "bou_fogli")
    M["cementine"] = N.tex("bou_t_parquet", "bou_parquet")
    M["muro"] = F.vernice("bou_muro", (238, 226, 200))                # costole e peducci della volta
    M["specchio"] = materiale("bou_specchio", srgb(214, 224, 228))
    return M


def riq(nome, dentro=0.6):
    x, y, w, h = BT.POSTI[nome]
    return ((x + dentro) / 1024, 1 - (y + h - dentro) / 512, (x + w - dentro) / 1024, 1 - (y + dentro) / 512)


def foglio(M, nome, centro, l, verso, h=None, bordo=None, mat="fogli", sp=0.02):
    _, _, w, a = BT.POSTI[nome]
    h = h or l * a / w
    if bordo:
        dx, dy = {"-y": (0, 1), "+y": (0, -1), "+x": (-1, 0), "-x": (1, 0)}[verso]
        box("tavoletta", (centro[0] + dx * (sp / 2 + 0.002), centro[1] + dy * (sp / 2 + 0.002), centro[2] - h / 2 - 0.015), (sp if dx else l + 0.03, sp if dy else l + 0.03, h + 0.03), M[bordo])
    return quadro("fig_" + nome, centro, l, h, M[mat], verso, riq(nome))


def steso(M, nome, x, y, z, l, h, rz=0.0):
    """Un disegno appoggiato di piatto; con rz = 0 si legge da chi guarda verso +y."""
    gira(quadro("fig_" + nome, (0, 0, 0), l, h, M["fogli"], "-y", riq(nome)), T(x, y, z, -math.pi / 2, 0, rz))


# ------------------------------------------------------------------ gli stand

def gruccia(M, x, y, z, rz, pende=0.0):
    """Una gruccia di legno vuota, appesa all'asta che passa in (x, y, z); rz = 0: larga lungo x."""
    m = T(x, y, z, 0, pende, rz)
    gira(tubo("gancio", [(0.0, 0, -0.085), (0.0, 0, -0.045), (0.022, 0, -0.03), (0.026, 0, -0.002), (0.0, 0, 0.018), (-0.022, 0, 0.004)], [0.0028] * 6, M["oro"], 5), m)
    gira(tubo("spalle", [(-0.205, 0, -0.165), (-0.1, 0, -0.112), (0, 0, -0.088), (0.1, 0, -0.112), (0.205, 0, -0.165)], [0.012, 0.012, 0.013, 0.012, 0.012], M["gruccia"], 6), m)
    gira(tubo("traversa_gruccia", [(-0.19, 0, -0.168), (0.19, 0, -0.168)], [0.006, 0.006], M["gruccia"], 5), m)
    gira(tornito("gancio_boccola", [(0.006, 0), (0.0055, 0.01), (0.003, 0.012)], M["oro"], T(0, 0, -0.082), 8), m)
    gira(box("gruccia_cartellino", (0.0, -0.0135, -0.11), (0.03, 0.002, 0.016), M["petrolio_scuro"]), m)


def stand_a_muro(M, x, y0, y1, s, r, quante):
    """Pannello petrolio, ripiano con le scatole, asta d'ottone con le grucce vuote, pedana sotto. s: da che parte sta il muro."""
    yc, l = (y0 + y1) / 2, y1 - y0
    muro = s * X
    box("pannello_stand", (muro - s * 0.02, yc, 0.1), (0.04, l + 0.1, 2.32), M["petrolio"])
    for y in (y0 - 0.05, y1 + 0.05):
        box("spalla_stand", (muro - s * 0.22, y, 0), (0.44, 0.04, 2.46), M["betulla"])
    box("cielo_stand", (muro - s * 0.22, yc, 2.42), (0.44, l + 0.14, 0.04), M["betulla"])
    box("mensola_stand", (muro - s * 0.21, yc, 1.92), (0.40, l + 0.06, 0.035), M["betulla"])
    box("pedana_stand", (muro - s * 0.22, yc, 0), (0.44, l + 0.06, 0.16), M["betulla"])
    box("luce_stand", (muro - s * 0.36, yc, 1.905), (0.03, l - 0.1, 0.014), M["neon"])
    tubo("asta", [(x, y0 - 0.03, 1.72), (x, y1 + 0.03, 1.72)], [0.014, 0.014], M["oro"], 10)
    for yy in (y0 - 0.03, y1 + 0.03):                                 # le rosette dell'asta, avvitate alle spalle
        v = 1 if yy < yc else -1
        tornito("asta_rosetta", [(0.036, 0), (0.034, 0.008), (0.02, 0.012), (0.019, 0.03)], M["oro"], T(x, yy, 1.72, -v * math.pi / 2), 16)
        for q in range(3):
            e = q * math.tau / 3 + 0.5
            F.vite(M, (x + 0.027 * math.cos(e), yy + v * 0.009, 1.72 + 0.027 * math.sin(e)), "+y" if v > 0 else "-y", 0.004)
    for k in range(3):                                                # le giunte del pannello e i piedini della mensola
        box("pannello_giunta", (muro - s * 0.0405, y0 + (k + 0.5) * l / 3, 0.16), (0.003, 0.006, 1.74), M["petrolio_scuro"])
        box("reggimensola", (muro - s * 0.13, y0 + (k + 0.5) * l / 3, 1.885), (0.18, 0.02, 0.035), M["oro"])
    box("bordo_mensola", (muro - s * 0.412, yc, 1.921), (0.006, l + 0.05, 0.03), M["oro"])
    y = y0 + 0.14
    for k in range(quante):                                            # a gruppetti, come le lascia chi ha fretta
        y += r.choice((0.055, 0.06, 0.075, 0.24))
        if y < y1 - 0.1:
            gruccia(M, x, y, 1.72, r.uniform(-0.14, 0.14), r.uniform(-0.03, 0.03))
    y = y0 + 0.24
    while y < y1 - 0.2:                                                # sulla mensola, scatole col nome
        if r.random() < 0.82:
            for k in range(r.choice((1, 2, 2))):
                scatola(M, muro - s * 0.215, y + r.uniform(-0.01, 0.01), 1.955 + k * 0.145, 0.34, 0.3, 0.14, math.pi / 2 * s + math.pi)
        y += 0.42
    for k, yy in enumerate((y0 + 0.3, y0 + 0.66)):
        scatola(M, muro - s * 0.22, yy, 0.16, 0.32, 0.3, 0.14, math.pi / 2 * s + math.pi, k % 2)


def scatola(M, x, y, z, l, p, h, rz, chiara=False):
    """La scatola del negozio col coperchio: il nome sul davanti (-y prima di girarla)."""
    m = T(x, y, z, 0, 0, rz)
    a, b = ("cipria", "panna") if chiara else ("petrolio", "petrolio_scuro")
    gira(box("scatola", (0, 0, 0), (l, p, h - 0.045), M[a]), m)
    gira(box("coperchio", (0, 0, h - 0.045), (l + 0.012, p + 0.012, 0.045), M[b]), m)
    gira(box("nastro_scatola", (l * 0.3, 0, h), (0.018, p + 0.013, 0.002), M["oro"]), m)
    if chiara:
        gira(box("etichetta_scatola", (-l * 0.16, -p / 2 - 0.002, (h - 0.045) * 0.3), (0.09, 0.003, 0.04), M["petrolio_scuro"]), m)
    if not chiara:
        gira(quadro("fig_scatola", (0, -p / 2 - 0.003, (h - 0.045) / 2), (h - 0.05) * 2.6, h - 0.05, M["fogli"], "-y", riq("scatola")), m)


def manichino(M, x, y, rz, stoffa="lino", alto=0.86):
    """Il busto da sarta, nudo, sul treppiede di legno."""
    m = T(x, y, 0, 0, 0, rz)
    prof = [(0.001, 0.0), (0.145, 0.004), (0.172, 0.07), (0.168, 0.14), (0.122, 0.27), (0.128, 0.34), (0.166, 0.45), (0.172, 0.5), (0.158, 0.57), (0.10, 0.625), (0.056, 0.645), (0.052, 0.71), (0.046, 0.725), (0.001, 0.728)]
    gira(tornito("busto", prof, M[stoffa], T(0, 0, alto) @ Matrix.Diagonal((1.0, 0.7, 1.0, 1)), 20), m)
    gira(tornito("collo", [(0.05, 0.72), (0.052, 0.735), (0.02, 0.75), (0.028, 0.775), (0.001, 0.8)], M["gruccia"], T(0, 0, alto), 12), m)
    for z, rr in ((0.27, 0.1235), (0.5, 0.1735)):                       # le cuciture: in vita, al petto e sul davanti
        gira(tubo("cucitura", [(rr * math.cos(q * math.tau / 24), 0.7 * rr * math.sin(q * math.tau / 24), alto + z) for q in range(25)], [0.0018] * 25, M["gruccia"], 4), m)
    gira(tubo("cucitura", [(0, -0.7 * a - 0.001, alto + z) for a, z in prof[2:11]], [0.0018] * 9, M["gruccia"], 4), m)
    for s in (-1, 1):                                                  # i tappi delle braccia
        gira(tornito("spalla_tappo", [(0.052, 0), (0.05, 0.014), (0.001, 0.016)], M["gruccia"], T(s * 0.148, 0, alto + 0.53, 0, s * math.pi / 2), 12), m)
    gira(cilindro("asta_busto", (0, 0, 0.3), 0.017, alto - 0.28, M["gruccia"], lati=8), m)
    gira(tornito("nodo", [(0.03, 0), (0.04, 0.03), (0.03, 0.07), (0.018, 0.09)], M["gruccia"], T(0, 0, 0.28), 10), m)
    for k in range(3):
        a = k * math.tau / 3 + 0.5
        gira(tubo("piede_busto", [(0, 0, 0.32), (0.13 * math.cos(a), 0.13 * math.sin(a), 0.2), (0.25 * math.cos(a), 0.25 * math.sin(a), 0.015)], [0.017, 0.016, 0.014], M["gruccia"], 7), m)


def metro_da_sarta(M, punti, largo=0.02):
    """Una striscia gialla coi numeri che passa per i punti."""
    u0, v0, u1, v1 = riq("metro")
    p = [Vector(q) for q in punti]
    tot, lung = 0.0, [0.0]
    for a, b in zip(p, p[1:]):
        tot += (b - a).length
        lung.append(tot)
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    for lato in (1, -1):
        for k in range(len(p) - 1):
            v = [bm.verts.new(q) for q in (p[k] - Vector((largo / 2, 0, 0)), p[k] + Vector((largo / 2, 0, 0)), p[k + 1] + Vector((largo / 2, 0, 0)), p[k + 1] - Vector((largo / 2, 0, 0)))]
            f = bm.faces.new(v if lato == 1 else v[::-1])
            uv = [(lung[k] / tot, 0), (lung[k] / tot, 1), (lung[k + 1] / tot, 1), (lung[k + 1] / tot, 0)]
            for lo, (a, b) in zip(f.loops, uv if lato == 1 else uv[::-1]):
                lo[lay].uv = (u0 + (u1 - u0) * a, v0 + (v1 - v0) * b)
    me = bpy.data.meshes.new("metro")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["fogli"])
    return _comune._collega(bpy.data.objects.new("metro", me))


# ------------------------------------------------------------------ la stanza

def tavolo(M):
    """In mezzo, sul tappeto: il tavolo dell'esposizione, per adesso con le scatole, i campioni di stoffa e il cartello."""
    x, y, h = TAVOLO
    steso(M, "tappeto", x, y + 0.1, 0.006, 2.5, 1.75)
    box("tavolo_piano", (x, y, h - 0.045), (1.3, 0.72, 0.045), M["noce"])
    box("tavolo_sotto", (x, y, 0.2), (1.14, 0.56, 0.03), M["noce"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("tavolo_gamba", (x + sx * 0.59, y + sy * 0.3, 0), (0.055, 0.055, h - 0.045), M["noce_scuro"])
    for s in (-1, 1):                                                 # fascia sotto il piano, con due cassetti
        box("tavolo_fascia", (x, y + s * 0.29, h - 0.145), (1.12, 0.025, 0.1), M["noce"])
        box("tavolo_fascia_lato", (x + s * 0.57, y, h - 0.145), (0.025, 0.55, 0.1), M["noce"])
        box("tavolo_cassetto", (x + s * 0.28, y - 0.307, h - 0.137), (0.5, 0.012, 0.084), M["noce_scuro"])
        tornito("pomello", [(0.006, 0), (0.006, 0.012), (0.014, 0.018), (0.012, 0.027), (0.0005, 0.03)], M["oro"], T(x + s * 0.28, y - 0.313, h - 0.095, math.pi / 2), 12)
    scatola(M, x - 0.42, y + 0.1, h, 0.36, 0.3, 0.14, 0.08)
    scatola(M, x - 0.41, y + 0.1, h + 0.14, 0.34, 0.28, 0.13, -0.1, True)
    scatola(M, x - 0.2, y, 0.23, 0.38, 0.32, 0.15, 0.1)
    scatola(M, x + 0.3, y, 0.23, 0.38, 0.32, 0.15, -0.06, True)
    steso(M, "colori", x + 0.1, y - 0.14, h + 0.004, 0.34, 0.255, 0.16)
    cilindro("cartello_base", (x + 0.43, y + 0.12, h), 0.07, 0.012, M["oro"], lati=14)
    cilindro("cartello_asta", (x + 0.43, y + 0.12, h), 0.007, 0.16, M["oro"], lati=6)
    box("cartello", (x + 0.43, y + 0.12, h + 0.15), (0.34, 0.012, 0.44), M["betulla"])
    for v, d in (("-y", -0.0085), ("+y", 0.0085)):
        quadro("fig_arrivo", (x + 0.43, y + 0.12 + d, h + 0.37), 0.32, 0.418, M["fogli"], v, riq("arrivo"))
    metro_da_sarta(M, [(x - 0.1, y + 0.2, h + 0.004), (x - 0.06, y + 0.02, h + 0.004), (x - 0.08, y - 0.2, h + 0.004), (x - 0.06, y - 0.355, h + 0.004), (x - 0.06, y - 0.369, h - 0.02), (x - 0.05, y - 0.372, h - 0.2), (x - 0.04, y - 0.368, h - 0.34)], 0.026)


def banco(M):
    """In fondo a sinistra: il banco di cassa, e dietro la parete petrolio col nome e le mensole delle scatole."""
    x0, x1, y0, y1 = BANCO
    xc, yc, h = (x0 + x1) / 2, (y0 + y1) / 2, 1.0
    box("banco_corpo", (xc, yc, 0.08), (x1 - x0 - 0.06, y1 - y0 - 0.1, h - 0.12), M["petrolio"])
    box("banco_zoccolo", (xc, yc, 0), (x1 - x0 - 0.12, y1 - y0 - 0.16, 0.08), M["scuro"])
    n = 17
    for k in range(n):                                                 # il davanti a doghe
        box("doga", (x0 + 0.06 + (x1 - x0 - 0.12) * (k + 0.5) / n, y0 + 0.042, 0.1), (0.1, 0.018, h - 0.16), M["petrolio_scuro" if k % 2 else "petrolio"])
    box("banco_filo", (xc, y0 + 0.03, h - 0.085), (x1 - x0 - 0.04, 0.03, 0.03), M["oro"])
    box("banco_piano", (xc, yc, h - 0.04), (x1 - x0, y1 - y0, 0.04), M["marmo"])
    for k in range(2):                                                # dietro: cassetti e sportello di chi serve
        bx = x0 + 0.5 + k * 1.15
        for z, a in ((0.72, 0.17), (0.14, 0.54)):
            box("banco_cassetto", (bx, y1 - 0.063, z), (1.02, 0.018, a), M["petrolio"])
            F.maniglia(M, (bx, y1 - 0.054, z + a * (0.5 if a < 0.3 else 0.85)), "+y", 0.16, "oro")
    F.serratura(M, (bx + 0.4, y1 - 0.054, 0.805), "+y")
    F.penne(M, x0 + 0.62, yc + 0.12, h, ("petrolio_scuro", "oro", "terra"), "panna")
    box("pos", (c_pos := xc + 0.3, yc - 0.1, h), (0.08, 0.16, 0.035), M["scuro"])      # il lettore delle carte
    box("pos_schermo", (c_pos, yc - 0.055, h + 0.035), (0.06, 0.04, 0.003), M["cipria"])
    for k in range(12):
        box("pos_tasto", (c_pos - 0.02 + k % 3 * 0.02, yc - 0.16 + k // 3 * 0.02, h + 0.035), (0.014, 0.012, 0.004), M["panna"])
    c = xc + 0.62                                                     # la cassa, di chi serve (+y)
    box("cassa_base", (c, yc + 0.04, h), (0.38, 0.34, 0.1), M["scuro"])
    m = T(c, yc + 0.05, h + 0.1)
    gira(box("cassa_schermo", (0, 0, 0), (0.3, 0.025, 0.2), M["scuro"]), m @ T(0, -0.05, 0.02, math.radians(14)))
    gira(quadro("fig_cassa", (0, 0.0145, 0.1), 0.27, 0.169, M["accesi"], "+y", riq("cassa")), m @ T(0, -0.05, 0.02, math.radians(14)))
    steso(M, "tasti", c, yc + 0.13, h + 0.103, 0.24, 0.13, math.pi)
    box("cassa_display", (c, yc - 0.06, h + 0.24), (0.2, 0.05, 0.1), M["scuro"])
    quadro("fig_cassa_clienti", (c, yc - 0.0865, h + 0.29), 0.18, 0.09, M["accesi"], "-y", riq("cassa"))
    steso(M, "quaderno", xc - 0.1, yc + 0.06, h + 0.006, 0.24, 0.17, math.pi - 0.1)
    cilindro("penna", (xc - 0.27, yc + 0.03, h), 0.02, 0.008, M["oro"], lati=8)
    for k in range(3):                                                 # buste di carta
        box("busta", (x0 + 0.24, yc + 0.06 - k * 0.055, h), (0.24, 0.045, 0.3), M[("petrolio", "panna", "cipria")[k]])
        for s in (-1, 1):
            tubo("manico_busta", [(x0 + 0.24 - 0.05, yc + 0.06 - k * 0.055 + s * 0.012, h + 0.3), (x0 + 0.24 - 0.04, yc + 0.06 - k * 0.055 + s * 0.012, h + 0.37), (x0 + 0.24 + 0.04, yc + 0.06 - k * 0.055 + s * 0.012, h + 0.37),
                                  (x0 + 0.24 + 0.05, yc + 0.06 - k * 0.055 + s * 0.012, h + 0.3)], [0.003] * 4, M["oro"], 4)
    foglio(M, "sconto", (xc + 0.15, y0 - 0.002 + 0.03, 0.55), 0.42, "-y", bordo="oro")
    # la parete dietro
    a, b = -X, CAMERINO[0]
    box("parete_nome", ((a + b) / 2, Y - 0.02, 0.1), (b - a, 0.04, 2.66), M["petrolio"])
    box("parete_nome_filo", ((a + b) / 2, Y - 0.025, 2.76), (b - a, 0.05, 0.03), M["oro"])
    foglio(M, "nome", ((a + b) / 2, Y - 0.064, 2.36), 2.1, "-y", 0.588, "oro")
    r = random.Random(7)
    for z in (1.1, 1.56):
        box("mensola", ((a + b) / 2, Y - 0.17, z), (b - a - 0.5, 0.3, 0.035), M["betulla"])
        for s in (-1, 0, 1):
            box("reggimensola", ((a + b) / 2 + s * 1.5, Y - 0.09, z - 0.1), (0.025, 0.14, 0.1), M["oro"])
        x = a + 0.5
        while x < b - 0.4:
            k = r.random()
            if k < 0.72:
                for q in range(r.choice((1, 2, 2))):
                    scatola(M, x, Y - 0.17, z + 0.035 + q * 0.13, 0.33, 0.26, 0.13, 0, r.random() < 0.35)
            elif k < 0.86:
                tornito("vaso", [(0.04, 0), (0.07, 0.06), (0.06, 0.14), (0.025, 0.2), (0.03, 0.24), (0.022, 0.24)], M["terra"], T(x, Y - 0.17, z + 0.035), 14)
            x += 0.42


def camerino(M):
    """In fondo a destra: due pareti di legno, la tenda mezza aperta sul suo bastone, lo sgabello, lo specchio; fuori, quello grande a figura intera."""
    x0, x1, y = CAMERINO
    h = 2.3
    box("camerino_fianco", (x0 + 0.025, (y + Y) / 2, 0), (0.05, Y - y, h), M["betulla"])
    box("camerino_spalla", (x1 - 0.04, y + 0.03, 0), (0.08, 0.06, h), M["betulla"])
    box("camerino_cimasa", ((x0 + x1) / 2, y + 0.03, h), (x1 - x0, 0.08, 0.34), M["terra"])
    foglio(M, "prova", ((x0 + x1) / 2, y - 0.014, h + 0.17), 0.78, "-y", 0.3)
    tubo("bastone", [(x0, y + 0.1, h - 0.06), (x1, y + 0.1, h - 0.06)], [0.016, 0.016], M["oro"], 10)
    for xx in F.tenda_vera(M["tenda"], "boutique_interno", "aperta", x0 + 0.09, 0.54, y + 0.1, h - 0.08, 8, 1.3, 2.13, 2):      # raccolta a sinistra
        tornito("anello_tenda", [(0.022, -0.004), (0.026, 0), (0.022, 0.004), (0.018, 0), (0.022, -0.004)], M["oro"], T(xx, y + 0.1, h - 0.06, 0, math.pi / 2), 12)
    xs = (x0 + x1) / 2 + 0.1                                          # dentro
    box("specchio_telaio", (xs, Y - 0.02, 0.35), (0.62, 0.04, 1.62), M["oro"])
    quadro("fig_specchio", (xs, Y - 0.0425, 1.16), 0.56, 1.56, M["specchio"], "-y", riq("specchio"))
    cilindro("sgabello_gamba", (X - 0.35, 2.55, 0), 0.02, 0.42, M["oro"], lati=8)
    cilindro("sgabello_base", (X - 0.35, 2.55, 0), 0.15, 0.015, M["oro"], lati=16)
    cilindro("sgabello_seduta", (X - 0.35, 2.55, 0.4), 0.18, 0.07, M["cipria"], lati=20)
    for z in (0.72, 1.55):                                            # riquadri sul fianco, visti da fuori
        box("camerino_riquadro", (x0 - 0.004, (y + Y) / 2, z - 0.56), (0.012, Y - y - 0.24, 0.72 if z > 1 else 0.66), M["betulla"])
    for s in (-1, 1):
        tornito("bastone_rosetta", [(0.034, 0), (0.032, 0.008), (0.019, 0.012), (0.018, 0.03)], M["oro"], T(x0 + 0.05 if s < 0 else x1, y + 0.1, h - 0.06, 0, -s * math.pi / 2), 14)
    for k, yy in enumerate((2.5, 2.72, 2.94)):                        # i ganci
        tornito("gancio_muro", [(0.016, 0), (0.008, 0.02), (0.008, 0.05), (0.018, 0.06), (0.001, 0.068)], M["oro"], T(x0 + 0.05, yy, 1.66, 0, math.pi / 2), 10)
    gruccia(M, x0 + 0.1, 2.72, 1.68, math.pi / 2)


def angoli(M, r):
    """Le vetrine coi manichini, lo specchio grande, la poltrona di chi aspetta, gli scatoloni appena arrivati."""
    manichino(M, -1.75, -2.82, 0.25)
    manichino(M, 1.55, -2.84, -0.3, "cipria", 0.92)
    # a destra, fra lo stand e il camerino: lo specchio inclinato e la poltrona
    m = T(X - 0.2, 1.15, 0, 0, math.radians(-6), 0)
    gira(box("specchione_telaio", (0, 0, 0.02), (0.045, 0.84, 1.96), M["oro"]), m)
    for a, b, c_, d in ((0, 0.4, 0.04, 1.92), (0, -0.4, 0.04, 1.92), (1.94, 0, 0.84, 0.04), (0.02, 0, 0.84, 0.04)):      # la cornice in rilievo
        gira(box("specchione_cornice", (-0.03, b, a if b == 0 else 0.04), (0.02, c_, d), M["oro"]), m)
    gira(quadro("fig_specchione", (-0.0245, 0, 1.0), 0.76, 1.88, M["specchio"], "-x", riq("specchio")), m)
    O.arredo("modern_arm_chair_01", 2200, 512, (X - 0.52, 0.27, 0), -math.pi / 2 - 0.1, larghezza=0.66)
    # a sinistra, fra lo stand e il banco: scatoloni, tabella delle taglie
    for x, y, z, l, p, h, a in ((-X + 0.36, 0.5, 0, 0.58, 0.5, 0.42, 0.06), (-X + 0.35, 0.52, 0.42, 0.5, 0.44, 0.36, -0.1), (-X + 0.95, 0.52, 0, 0.5, 0.42, 0.34, 0.3)):
        m = T(x, y, z, 0, 0, a + math.pi / 2)
        gira(box("scatolone", (0, 0, 0), (p, l, h), M["gruccia"]), m)
        for v, c, q in (("-y", (0, -l / 2 - 0.003, h / 2), p), ("+y", (0, l / 2 + 0.003, h / 2), p), ("-x", (-p / 2 - 0.003, 0, h / 2), l), ("+x", (p / 2 + 0.003, 0, h / 2), l)):
            gira(quadro("fig_cartone", c, q, h, M["fogli"], v, riq("cartone")), m)
        gira(box("nastro", (0, 0, h), (0.07, l, 0.003), M["lino"]), m)
    foglio(M, "taglie", (-X + 0.026, 0.55, 1.75), 0.62, "+x", bordo="oro")
    foglio(M, "manifesto0", (-X + 0.026, 1.45, 1.75), 0.58, "+x", bordo="oro")
    foglio(M, "manifesto1", (X - 0.026, 0.27, 1.75), 0.5, "-x", bordo="oro")
    O.arredo("potted_plant_02", 1400, 512, (-X + 0.36, 1.3, 0), 0.4, larghezza=0.52)


def interno(M):
    r = random.Random(21)
    N.guscio({**M, "legno": M["petrolio"], "fascia": M["petrolio"]}, True)
    for ob in bpy.data.objects:
        if ob.name.startswith("pavimento"):
            uv_cubo(ob, 1.5)
    quadro("uscita_scritta", (0, -Y + 0.0565, N.VETRINA[3] + 0.18), 0.42, 0.1575, M["accesi"], "+y", riq("uscita"))
    x0, x1, _, z1 = N.VETRINA
    F.interruttore(M, (2.6, -Y, 1.15), "+y", 3, "panna")
    F.canalina(M, [(2.6, -Y, 1.2), (2.6, -Y, 2.9)], "+y", 0.02, "panna")
    F.presa(M, (-X, 0.1, 0.3), "+x", 2, "panna")
    F.presa(M, (X, 0.72, 0.3), "-x", 2, "panna")
    F.orologio(M, (X, 1.15, 2.45), "-x", 0.15, (10, 9), "oro")
    F.cestino(M, 0.62, 2.9, "petrolio_scuro", 0.12, 0.28)
    quadro("strada", ((x0 + x1) / 2, -Y - 0.1, z1 / 2), x1 - x0, z1, M["strada"], "+y", (0, 0, 1, 1))
    for (x, a, b), s, q in zip(STAND, (-1, 1), (17, 13)):
        stand_a_muro(M, x, a, b, s, r, q)
    tavolo(M)
    banco(M)
    camerino(M)
    angoli(M, r)
    for ob in [o for o in bpy.data.objects if o.name.startswith(("sorgente_", "Icosphere"))]:      # gli originali degli arredi: finirebbero nel gioco
        bpy.data.objects.remove(ob, do_unlink=True)
    F.smussa()
    TB.vesti(M, F.FINITI)
    muro, pietra = (0, 1, 0, 0.2), (0.02, 0.7, 0, 0.25)
    LM.lucida(M, {"cementine": (0.05, 0.2, 0, 0.25), "specchio": (0.9, 0.02, 1, 0), "oro": (0.6, 0.24, 1, 0), "fogli": (0.03, 0.4, 0, 0), "accesi": (0.04, 0.1, 0, 0), "intonaco": muro, "muro_giallo": muro, "conci": pietra, "pietra": pietra,
                  "petrolio": (0.045, 0.4, 0, 0.06), "petrolio_scuro": (0.045, 0.4, 0, 0.06), "cipria": (0, 1, 0, 0.12), "scuro": (0.05, 0.3, 0, 0)})


CALDO, FREDDO = (1.0, 0.95, 0.86), (0.86, 0.93, 1.0)
ALTO = N.ALTA + TB.ALZA                                               # in cima alla volta
LUCI = [((x, y, 2.42), 46, CALDO) for x, y in TB.LAMPADE] + [((2.05, 2.5, 2.1), 9, CALDO), ((0, -2.9, 1.7), 24, FREDDO)] \
    + [((x * (X - 0.36) / abs(x), (a + b) / 2, 1.9), 9, CALDO, (0.03, b - a - 0.1)) for x, a, b in STAND]                       # le strisce accese degli stand
VEDUTE = (((0.5, -2.95, 1.62), (-0.1, 2.0, 1.15), 16), ((-0.9, 1.1, 1.65), (2.5, -1.9, 1.0), 17), ((0.9, 0.9, 1.65), (-2.8, -1.7, 1.15), 17), ((-0.6, 0.1, 1.6), (2.2, 2.6, 1.15), 18))

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    print("TRIANGOLI", N.dividi())
    TB.collega_texture()
    bpy.data.objects["uscita"].visible_diffuse = False
    LM.cuoci("boutique", LUCI, (X, ALTO, Y), *((16, 512) if "--piccole" in args else (32, 1024) if "--medie" in args else (96, 2048)))      # piccole e medie: bozze
    esporta_prop(NOME)
    apri_stanze.apri(NOME)                                              # la porta vera la mette il gioco: World/StanzeVere.cs
    finta = os.path.join(apri_stanze.PROPS, NOME + "_porta.json")       # la porta ferma serve solo alle stanze della Gym
    if os.path.exists(finta):
        os.remove(finta)
    if "--senza-anteprima" not in args:
        LM.anteprima()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(() if "--senza-viste" in args else VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"{NOME}_{k + 1}", da, verso, lente, [], 16, 1280, 720)
