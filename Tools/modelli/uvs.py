"""
Interno dei negozi Uvs (oggetto unico "uvs_interno"), la catena di vestiti per la famiglia: uno solo per tutti i paesi dove c'è, ci si entra a piedi
dalla porta (World/StanzeVere.cs). Classico e chiaro: gres, controsoffitto, pareti bianche coi reparti uomo e donna, l'isola e gli scaffali della casa,
le valigie, l'angolo dei bambini, la cassa, due camerini. Gli Uvs Kids sono la stessa stanza con altri colori e cartelli (varianti.json).
Gli stand dei vestiti sono vuoti apposta: l'utente i vestiti li vuole fare in una sessione sua. Vanno appesi ad ASTE e alla GIOSTRA.

Stanza di 7,2 x 6,6 m, soffitto a 3,2. Porta e vetrine sono quelle delle altre botteghe (guscio di negozio.py), infissi blu. Chi ci sta lo mette il gioco
(campo "interno" del luogo); gli ingombri sono ripetuti in World/StanzaFerma.cs: si cambiano insieme. Tutto modellato qui, tranne la pianta (Poly Haven, CC0).

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y. In Unity (x, z, y).

    python3 Tools/modelli/uvs_texture.py
    git lfs pull --include="Tools/ref_models/polyhaven/potted_plant_02/**"
    blender -b -t 4 --python Tools/modelli/uvs.py                    # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/uvs.py -- --piccole -v1   # solo la prima veduta, in fretta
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
import finiture as F  # noqa: E402
import boutique as BQ  # noqa: E402
import apri_stanze  # noqa: E402
import uvs_texture as UT  # noqa: E402
from _comune import box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo, uv_cubo  # noqa: E402
from ferramenta import gira  # noqa: E402
from negozio import T, quadro, tornito  # noqa: E402

NOME = "uvs_interno"
X, Y, ALTO = 3.6, 3.3, 3.2
ASTE = ((-2.55, -1.2), (-1.0, 0.35))                                  # uomo e donna, sul muro di destra: da y a y
GIOSTRA = (1.35, -1.25)                                               # l'asta tonda in mezzo
ISOLA = (-1.15, -0.95)                                                # il tavolo della casa
BANCO = (-3.3, -0.95, 1.65, 2.2)                                      # x0, x1, y0, y1
CAMERINI = (0.66, X, 2.0)                                             # da x, a x, filo delle tende
PANCA = (2.05, 0.95)


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"bianco_muro": (240, 237, 229), "blu": (38, 57, 77), "laccato": (244, 243, 238)}.items():
        M[k] = F.vernice("uvs_" + k, v)
    for k, v in {"stoffa_blu": (38, 57, 77), "stoffa_accento": (196, 62, 52), "stoffa_chiara": (150, 178, 190), "stoffa_crema": (242, 230, 201), "stoffa_bianca": (246, 244, 238), "stoffa_sabbia": (222, 196, 158), "orso": (168, 118, 74)}.items():
        M[k] = F.tessuto("uvs_" + k, v)
    for k, v in {"cromo": (196, 200, 204), "accento": (196, 62, 52), "chiaro": (150, 178, 190), "scuro": (44, 46, 52), "manichino": (236, 234, 230), "terra": (184, 104, 70), "verde_vaso": (92, 122, 104), "giallo": (246, 200, 80), "crema": (242, 230, 201)}.items():
        M[k] = materiale("uvs_" + k, srgb(*v))
    M["rovere"] = F.legno("uvs_rovere", (206, 172, 126))
    M["fogli"] = N.tex("uvs_t_fogli", "uvs_fogli")
    M["accesi"] = N.tex("neon_uvs_fogli", "uvs_fogli")
    M["soffitto_uvs"] = N.tex("uvs_t_soffitto", "uvs_soffitto")
    M["cementine"] = N.tex("uvs_t_gres", "uvs_gres")
    M["luce"] = materiale("neon_uvs_bianco", srgb(255, 250, 238), emissione=srgb(255, 250, 238))
    return M


def riq(nome, dentro=0.6):
    x, y, w, h = UT.POSTI[nome]
    return ((x + dentro) / 1024, 1 - (y + h - dentro) / 512, (x + w - dentro) / 1024, 1 - (y + dentro) / 512)


def foglio(M, nome, centro, l, verso, h=None, bordo=None, mat="fogli", sp=0.02):
    """Un disegno del foglio; con bordo, sulla sua tavoletta."""
    _, _, w, a = UT.POSTI[nome]
    h = h or l * a / w
    if bordo:
        dx, dy = {"-y": (0, 1), "+y": (0, -1), "+x": (-1, 0), "-x": (1, 0)}[verso]
        box("tavoletta", (centro[0] + dx * (sp / 2 + 0.002), centro[1] + dy * (sp / 2 + 0.002), centro[2] - h / 2 - 0.012), (sp if dx else l + 0.024, sp if dy else l + 0.024, h + 0.024), M[bordo])
    return quadro("fig_" + nome, centro, l, h, M[mat], verso, riq(nome))


def steso(M, nome, x, y, z, l, h, rz=0.0):
    """Un disegno appoggiato di piatto; con rz = 0 si legge da chi guarda verso +y."""
    gira(quadro("fig_" + nome, (0, 0, 0), l, h, M["fogli"], "-y", riq(nome)), T(x, y, z, -math.pi / 2, 0, rz))


# ------------------------------------------------------------------ la merce

def piegato(M, m, l, p, h, mat, pieghe=2):
    """Un asciugamano piegato: il davanti (-y) tondo, la piega che si vede di lato."""
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    a = h / pieghe
    for k in range(pieghe):
        prof = [(p / 2, k * a + 0.001), (-p / 2 + a / 2, k * a + 0.001)] + [(-p / 2 + a / 2 - a / 2 * math.sin(q * math.pi / 4), k * a + a / 2 - a / 2 * math.cos(q * math.pi / 4)) for q in range(1, 4)] + [(-p / 2 + a / 2, (k + 1) * a - 0.001), (p / 2, (k + 1) * a - 0.001)]
        sx, dx = ([bm.verts.new((s * l / 2, y, z)) for y, z in prof] for s in (-1, 1))
        for i in range(len(prof)):
            j = (i + 1) % len(prof)
            f = bm.faces.new((sx[j], dx[j], dx[i], sx[i]))
            f.smooth = 1 <= i <= 4
        bm.faces.new(sx)
        bm.faces.new(dx[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        for lo in f.loops:
            lo[lay].uv = (lo.vert.co.x * 2, (lo.vert.co.y + lo.vert.co.z) * 2)
    me = bpy.data.meshes.new("piegato")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M[mat])
    me.transform(m)
    return _comune._collega(bpy.data.objects.new("piegato", me))


STOFFE = ("stoffa_blu", "stoffa_bianca", "stoffa_accento", "stoffa_chiara", "stoffa_crema", "stoffa_sabbia")


def pila(M, x, y, z, rz, colori, r, l=0.34, p=0.3, h=0.062):
    for k, c in enumerate(colori):
        piegato(M, T(x + r.uniform(-0.006, 0.006), y + r.uniform(-0.006, 0.006), z + k * h, 0, 0, rz + r.uniform(-0.03, 0.03)), l, p, h, c)


def rotolo(M, x, y, z, rz, mat, l=0.3, r=0.055):
    """Un asciugamano arrotolato, steso lungo y prima di girarlo."""
    gira(tornito("rotolo", [(r * 0.35, 0.004), (r * 0.42, 0), (r * 0.7, 0.006), (r * 0.76, 0), (r, 0.008), (r, l - 0.008), (r * 0.7, l)], M[mat], T(0, l / 2, r, math.pi / 2), 11), T(x, y, z, 0, 0, rz))


def cuscino(M, m, quale, lato=0.42, spesso=0.15, mat="stoffa_crema"):
    """Un cuscino pieno: davanti (-y) il disegno, dietro la stoffa."""
    n = 6
    u0, v0, u1, v1 = riq(f"cuscino{quale}", 1.5)
    for s in (-1, 1):
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new()
        g = {}
        for i in range(n + 1):
            for j in range(n + 1):
                a, b = 2 * i / n - 1, 2 * j / n - 1
                tira = 1 - 0.06 * ((1 - a * a) * (abs(b) > 0.99) + (1 - b * b) * (abs(a) > 0.99))      # i lati rientrano, gli angoli no
                g[i, j] = bm.verts.new((a * lato / 2 * tira, s * spesso / 2 * ((1 - a ** 4) * (1 - b ** 4)) ** 0.55, lato / 2 * (1 + b * tira)))
        for i in range(n):
            for j in range(n):
                q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                f = bm.faces.new([g[k] for k in (q if s < 0 else q[::-1])])
                f.smooth = True
                for lo, (a, b) in zip(f.loops, q if s < 0 else q[::-1]):
                    lo[lay].uv = (u0 + (u1 - u0) * a / n, v0 + (v1 - v0) * b / n)
        me = bpy.data.meshes.new("cuscino")
        bm.to_mesh(me)
        bm.free()
        me.materials.append(M["fogli"] if s < 0 else M[mat])
        me.transform(m)
        _comune._collega(bpy.data.objects.new("cuscino", me))


def vaso(M, x, y, z, tipo, mat):
    prof = (((0.04, 0), (0.075, 0.05), (0.08, 0.11), (0.05, 0.19), (0.026, 0.23), (0.034, 0.26), (0.026, 0.26), (0.018, 0.23), (0.0005, 0.22)),
            ((0.05, 0), (0.052, 0.01), (0.062, 0.14), (0.066, 0.15), (0.058, 0.15), (0.05, 0.02), (0.0005, 0.02)),
            ((0.03, 0), (0.036, 0.004), (0.058, 0.08), (0.06, 0.12), (0.03, 0.17), (0.022, 0.3), (0.027, 0.31), (0.018, 0.31), (0.0005, 0.29)))[tipo]
    tornito("vaso", prof, M[mat], T(x, y, z), 14)


def candela(M, x, y, z, quale):
    """La candela nel barattolo con l'etichetta, e il coperchio di legno."""
    u0, v0, u1, v1 = riq("flaconi", 0)
    a = (u1 - u0) / 6
    tornito("candela", [(0.036, 0), (0.038, 0.004), (0.038, 0.076)], M["laccato"], T(x, y, z), 12)
    quadro("fig_candela", (x, y - 0.0395, z + 0.04), 0.05, 0.066, M["fogli"], "-y", (u0 + a * quale + 0.0008, v0 + 0.002, u0 + a * (quale + 1) - 0.0008, v1 - 0.002))
    cilindro("candela_tappo", (x, y, z + 0.076), 0.0395, 0.012, M["rovere"], lati=16)


def flacone(M, x, y, z, quale, verso="-y"):
    """Il bagnoschiuma: corpo squadrato, pompetta, etichetta sul davanti."""
    u0, v0, u1, v1 = riq("flaconi", 0)
    a = (u1 - u0) / 6
    m = T(x, y, z, 0, 0, F.GIRO[verso])
    gira(box("flacone", (0, 0, 0), (0.07, 0.045, 0.15), M["laccato"]), m)
    gira(quadro("fig_flacone", (0, -0.0235, 0.074), 0.066, 0.14, M["fogli"], "-y", (u0 + a * quale + 0.0008, v0 + 0.002, u0 + a * (quale + 1) - 0.0008, v1 - 0.002)), m)
    gira(tornito("flacone_collo", [(0.016, 0.15), (0.016, 0.168), (0.006, 0.17), (0.006, 0.19), (0.0005, 0.191)], M["scuro"], T(0, 0, 0), 10), m)
    gira(box("flacone_becco", (0, -0.014, 0.186), (0.014, 0.046, 0.008), M["scuro"]), m)


def valigia(M, m, l, p, h, mat):
    """Un trolley rigido in piedi: davanti -y."""
    o = box("valigia", (0, 0, 0.05), (l, p, h), M[mat])
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges], offset=min(0.04, p * 0.28), segments=3, profile=0.6, affect="EDGES")
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(o.data)
    bm.free()
    gira(o, m)
    for k in range(5):                                                # le nervature del guscio
        for s in (-1, 1):
            gira(box("valigia_riga", ((k - 2) * l * 0.155, s * (p / 2 + 0.002), 0.05 + h * 0.13), (0.018, 0.008, h * 0.74), M[mat]), m)
    gira(box("valigia_cerniera", (0, 0, 0.05 - 0.003), (l + 0.006, 0.012, h + 0.006), M["scuro"]), m)
    for s in (-1, 1):
        for t in (-1, 1):
            gira(tornito("valigia_ruota", [(0.022, -0.009), (0.024, 0), (0.022, 0.009)], M["scuro"], T(s * (l / 2 - 0.05), t * (p / 2 - 0.045), 0.024, 0, math.pi / 2), 12), m)
            gira(box("valigia_forcella", (s * (l / 2 - 0.05), t * (p / 2 - 0.045), 0.03), (0.03, 0.026, 0.028), M["scuro"]), m)
    for s in (-1, 1):
        gira(cilindro("valigia_asta", (s * l * 0.17, p * 0.2, 0.05 + h), 0.006, 0.2, M["cromo"], lati=6), m)
    gira(box("valigia_manico", (0, p * 0.2, 0.25 + h), (l * 0.34 + 0.04, 0.026, 0.026), M["scuro"]), m)
    gira(ferma_maniglia(M, (0, -0.02, 0.05 + h), l * 0.3), m)
    gira(box("valigia_cartellino", (l * 0.2, -p / 2 - 0.006, h * 0.72), (0.05, 0.004, 0.08), M["crema"]), m)


def ferma_maniglia(M, c, l):
    x, y, z = c
    return tubo("valigia_presa", [(x - l / 2, y, z - 0.004), (x - l / 2 + 0.02, y, z + 0.024), (x + l / 2 - 0.02, y, z + 0.024), (x + l / 2, y, z - 0.004)], [0.009] * 4, M["scuro"], 7)


def manichino(M, x, y, rz, passo=0.0, alto=1.8):
    """Da vetrina, tutto bianco e senza faccia: testa a uovo, pose appena diverse. È una forma liscia, da vestire."""
    m = T(x, y, 0.02, 0, 0, rz) @ Matrix.Scale(alto / 1.8, 4)
    b = M["manichino"]
    gira(tornito("manichino_base", [(0.2, -0.02), (0.2, -0.008), (0.19, 0.0)], M["cromo"], T(0, 0, 0), 24), m)
    busto = [(0.125, 0.9), (0.165, 0.93), (0.172, 1.0), (0.148, 1.1), (0.14, 1.17), (0.158, 1.28), (0.178, 1.38), (0.176, 1.44), (0.13, 1.49), (0.06, 1.52), (0.05, 1.6)]
    gira(tornito("manichino_busto", busto, b, Matrix.Diagonal((1, 0.66, 1, 1)), 20), m)
    gira(tornito("manichino_testa", [(0.03, 1.575), (0.062, 1.61), (0.084, 1.67), (0.088, 1.72), (0.076, 1.77), (0.044, 1.806), (0.0005, 1.815)], b, Matrix.Diagonal((0.88, 1.06, 1, 1)), 18), m)
    for s in (-1, 1):
        gy = s * passo
        gira(tubo("manichino_gamba", [(s * 0.082, 0, 0.96), (s * 0.09, gy * 0.3 - 0.012, 0.72), (s * 0.088, gy * 0.6 - 0.018, 0.5), (s * 0.09, gy * 0.85 + 0.012, 0.3), (s * 0.09, gy, 0.085)], [0.088, 0.078, 0.053, 0.053, 0.034], b, 14), m)
        gira(tubo("manichino_piede", [(s * 0.09, gy + 0.03, 0.055), (s * 0.095, gy - 0.05, 0.038), (s * 0.103, gy - 0.16, 0.018)], [0.036, 0.034, 0.016], b, 10), m)
        gira(tubo("manichino_braccio", [(s * 0.168, 0, 1.43), (s * 0.208, 0.006, 1.37), (s * 0.235, 0.012, 1.14), (s * 0.25, -0.03, 0.93), (s * 0.245, -0.055, 0.84)], [0.046, 0.044, 0.035, 0.024, 0.022], b, 12), m)
        gira(N.palla("manichino_mano", (s * 0.243, -0.068, 0.79), 0.034, b, 1.7, 10, 6), m)
    gira(cilindro("manichino_perno", (0.09, passo + 0.02, 0), 0.008, 0.2, M["cromo"], lati=6), m)


def orsetto(M, x, y, z, rz, k=1.0):
    m = T(x, y, z, 0, 0, rz) @ Matrix.Scale(k, 4)
    o, c = M["orso"], M["stoffa_crema"]
    for nome, p, r, q, mat in (("pancia", (0, 0, 0.1), 0.095, 1.1, o), ("petto", (0, -0.035, 0.1), 0.068, 1.1, c), ("testa", (0, -0.005, 0.25), 0.075, 0.95, o), ("muso", (0, -0.07, 0.235), 0.032, 0.8, c), ("naso", (0, -0.099, 0.243), 0.01, 0.8, M["scuro"]),
                               ("orecchio", (-0.058, 0, 0.312), 0.027, 1, o), ("orecchio", (0.058, 0, 0.312), 0.027, 1, o), ("occhio", (-0.028, -0.068, 0.268), 0.008, 1, M["scuro"]), ("occhio", (0.028, -0.068, 0.268), 0.008, 1, M["scuro"]),
                               ("zampa", (-0.07, -0.085, 0.035), 0.042, 0.9, o), ("zampa", (0.07, -0.085, 0.035), 0.042, 0.9, o), ("braccio", (-0.098, -0.03, 0.14), 0.034, 1.4, o), ("braccio", (0.098, -0.03, 0.14), 0.034, 1.4, o)):
        gira(N.palla("orso_" + nome, p, r, mat, q, *((12, 8) if r > 0.05 else (8, 5))), m)


def scatola_gioco(M, x, y, z, rz, k):
    m = T(x, y, z, 0, 0, rz)
    gira(box("scatola_gioco", (0, 0, 0), (0.34, 0.1, 0.27), M[("accento", "chiaro", "blu")[k]]), m)
    for v, yy in (("-y", -0.0515), ("+y", 0.0515)):
        gira(quadro("fig_gioco", (0, yy, 0.135), 0.334, 0.264, M["fogli"], v, riq(f"gioco{k}")), m)


def prezzo(M, c, verso, k, l=0.085):
    """Il cartellino infilato nel bordo del ripiano."""
    foglio(M, f"prezzo{k}", c, l, verso)


# ------------------------------------------------------------------ la stanza

def soffitto(M):
    """Il controsoffitto a pannelli, coi quadri di luce e le canne dell'aria."""
    uv_cubo(box("soffitto", (0, 0, ALTO), (2 * X + 0.6, 2 * Y + 0.6, 0.2), M["soffitto_uvs"]), 1.2)
    for x, y in LAMPADE:
        for s in (-1, 1):
            box("plafoniera_cornice", (x + s * 0.3, y, ALTO - 0.016), (0.03, 0.63, 0.016), M["laccato"])
            box("plafoniera_cornice", (x, y + s * 0.3, ALTO - 0.016), (0.57, 0.03, 0.016), M["laccato"])
        quadro_giu("plafoniera_luce", x, y, ALTO - 0.006, 0.57, M["luce"])
    for x, y in ((0, -1.8), (0, 1.5)):                                # bocchette dell'aria
        box("bocchetta", (x, y, ALTO - 0.018), (0.56, 0.56, 0.018), M["laccato"])
        for k in range(1, 5):
            a = 0.28 - k * 0.055
            for s in (-1, 1):
                box("bocchetta_fessura", (x + s * a, y, ALTO - 0.0205), (0.02, 2 * a, 0.003), M["scuro"])
                box("bocchetta_fessura", (x, y + s * a, ALTO - 0.0205), (2 * a, 0.02, 0.003), M["scuro"])
    for xx, y0, y1, verso in ((2.55, -2.7, 0.6, 1), (-2.45, -2.7, 0.9, -1)):        # i binari coi faretti sulle pareti
        box("binario", (xx, (y0 + y1) / 2, ALTO - 0.03), (0.035, y1 - y0, 0.03), M["scuro"])
        for k in range(5):
            y = y0 + 0.3 + k * (y1 - y0 - 0.6) / 4
            cilindro("faretto_collo", (xx, y, ALTO - 0.08), 0.009, 0.05, M["scuro"], lati=6)
            m = T(xx, y, ALTO - 0.12, 0, -verso * 0.75)
            gira(tornito("faretto", [(0.03, 0.07), (0.042, 0.06), (0.045, -0.06), (0.039, -0.062), (0.036, -0.045)], M["laccato"], T(0, 0, 0), 10), m)
            gira(tornito("faretto_luce", [(0.037, -0.046), (0.0005, -0.0465)], M["luce"], T(0, 0, 0), 10), m)
    N.telecamera(M, -X + 0.2, -Y + 0.3, ALTO - 0.25, math.radians(140))
    tornito("sensore", [(0.0005, -0.05), (0.03, -0.048), (0.05, -0.02), (0.052, 0)], M["laccato"], T(1.2, 0.3, ALTO), 16)


def quadro_giu(nome, x, y, z, lato, mat):
    gira(quadro(nome, (0, 0, 0), lato, lato, mat, "-y"), T(x, y, z, math.pi / 2))


def pareti(M):
    """La fascia blu in alto coi nomi dei reparti, e i montanti di rovere degli scaffali a muro."""
    for s, y0, y1 in ((-1, -Y, Y), (1, -Y, CAMERINI[2])):
        box("fascia_alta", (s * (X - 0.012), (y0 + y1) / 2, 2.52), (0.024, y1 - y0, 0.42), M["blu"])
        box("fascia_filo", (s * (X - 0.017), (y0 + y1) / 2, 2.5), (0.034, y1 - y0, 0.02), M["rovere"])
    for k, (s, yc) in enumerate(((1, sum(ASTE[0]) / 2), (1, sum(ASTE[1]) / 2), (-1, -1.95), (-1, 0.55))):
        foglio(M, f"reparto{k}", (s * (X - 0.05), yc, 2.73), 1.02, "-x" if s > 0 else "+x", bordo="laccato")


def parete_aste(M, y0, y1, r, seme):
    """Un modulo della parete dei vestiti: pannello a doghe, montanti, ripiano di rovere, asta cromata con le grucce vuote, pedana."""
    yc, l, mx = (y0 + y1) / 2, y1 - y0, X
    box("pannello_aste", (mx - 0.012, yc, 0.1), (0.024, l, 2.4), M["laccato"])
    for k in range(1, 12):
        box("doga_cava", (mx - 0.0252, yc, 0.1 + k * 0.2), (0.003, l - 0.06, 0.012), M["cromo"])
    for y in (y0, y1):
        box("montante_aste", (mx - 0.045, y, 0), (0.09, 0.045, 2.5), M["rovere"])
    box("pedana_aste", (mx - 0.24, yc, 0), (0.48, l - 0.05, 0.11), M["rovere"])
    box("ripiano_aste", (mx - 0.19, yc, 1.98), (0.36, l - 0.05, 0.028), M["rovere"])
    box("ripiano_led", (mx - 0.33, yc, 1.968), (0.018, l - 0.16, 0.011), M["luce"])
    for z in (1.78, 0.95) if seme else (1.72,):
        for y in (y0 + 0.16, y1 - 0.16):                              # le mensoline che reggono l'asta
            box("staffa_piastra", (mx - 0.029, y, z - 0.06), (0.008, 0.035, 0.12), M["cromo"])
            tubo("staffa", [(mx - 0.03, y, z - 0.03), (mx - 0.3, y, z - 0.03), (mx - 0.3, y, z)], [0.009] * 3, M["cromo"], 8)
        tubo("asta", [(mx - 0.3, y0 + 0.06, z), (mx - 0.3, y1 - 0.06, z)], [0.0135] * 2, M["cromo"], 12)
        for y in (y0 + 0.06, y1 - 0.06):
            tornito("asta_tappo", [(0.017, -0.012), (0.017, 0.012)], M["cromo"], T(mx - 0.3, y, z, math.pi / 2), 12)
        y = y0 + 0.2
        for k, t in enumerate(("XS", "S", "M", "L", "XL")[:3 if seme else 5]):      # le grucce, divise dai dischetti delle taglie
            dischetto(M, mx - 0.3, y, z, k)
            for _ in range(r.choice((2, 3, 3, 4))):
                y += r.uniform(0.032, 0.052)
                if y < y1 - 0.12:
                    gruccia(M, mx - 0.3, y, z, r.uniform(-0.1, 0.1))
            y += 0.07
    for k, yy in enumerate((yc - l * 0.28, yc, yc + l * 0.28)):       # sul ripiano: scatole e ceste
        if (k + seme) % 3 == 0:
            cesta(M, mx - 0.2, yy, 2.008, 0.3, 0.24, 0.2)
        else:
            for q in range(2):
                scatola(M, mx - 0.2, yy, 2.008 + q * 0.125, -math.pi / 2, (k + q) % 2)
    prezzo(M, (mx - 0.3745, yc - 0.3, 1.992), "-x", seme)
    prezzo(M, (mx - 0.3745, yc + 0.35, 1.992), "-x", 2 + seme)


def gruccia(M, x, y, z, rz):
    BQ.gruccia({**M, "oro": M["cromo"], "gruccia": M["rovere"], "petrolio_scuro": M["blu"]}, x, y, z, rz)


def dischetto(M, x, y, z, k, rz=0.0):
    """Il segna-taglie infilato sull'asta, che passa lungo y."""
    u0, v0, u1, v1 = riq("taglie", 0)
    a = (u1 - u0) / 6
    m = T(x, y, z, 0, 0, rz)
    gira(tornito("dischetto", [(0.017, -0.003), (0.046, -0.003), (0.046, 0.003), (0.017, 0.003)], M["laccato"], T(0, 0, 0, math.pi / 2), 14), m)
    for v, d in (("-y", -0.0042), ("+y", 0.0042)):
        gira(quadro("fig_taglia", (0, d, 0.031), 0.034, 0.02, M["fogli"], v, (u0 + a * k + 0.002, v0, u0 + a * (k + 1) - 0.002, v1)), m)


def cesta(M, x, y, z, l, p, h):
    """Una cesta di vimini, a fasce."""
    n = 5
    for k in range(n):
        q = 0.9 + 0.1 * k / n
        box("cesta", (x, y, z + k * h / n), (p * q, l * q, h / n - 0.005), M["rovere"])
        box("cesta_ombra", (x, y, z + (k + 1) * h / n - 0.005), (p * q - 0.012, l * q - 0.012, 0.005), M["orso"])
    for s in (-1, 1):
        tubo("cesta_manico", [(x, y + s * (l / 2 - 0.004), z + h * 0.72), (x - 0.045, y + s * (l / 2 + 0.014), z + h * 0.92), (x + 0.045, y + s * (l / 2 + 0.014), z + h * 0.92), (x, y + s * (l / 2 - 0.004), z + h * 0.72)], [0.006] * 4, M["orso"], 6)


def scatola(M, x, y, z, rz, chiara=0):
    m = T(x, y, z, 0, 0, rz)
    gira(box("scatola", (0, 0, 0), (0.32, 0.27, 0.085), M["crema" if chiara else "blu"]), m)
    gira(box("coperchio", (0, 0, 0.085), (0.33, 0.28, 0.036), M["blu" if chiara else "laccato"]), m)
    gira(quadro("fig_borsa", (0, -0.1365, 0.043), 0.09, 0.07, M["fogli"], "-y", riq("tessera", 6)), m)


def giostra(M, r):
    """L'asta tonda dei grandi magazzini, con le grucce a raggiera e il cartello in cima."""
    x, y = GIOSTRA
    R_, z, n = 0.44, 1.3, 32
    tubo("giostra_asta", [(x + R_ * math.cos(k * math.tau / n), y + R_ * math.sin(k * math.tau / n), z) for k in range(n + 1)], [0.013] * (n + 1), M["cromo"], 10)
    cilindro("giostra_palo", (x, y, 0.06), 0.02, 1.42, M["cromo"], lati=14)
    for k in range(4):
        a = k * math.pi / 2 + 0.4
        c, s = math.cos(a), math.sin(a)
        tubo("giostra_raggio", [(x, y, z - 0.1), (x + R_ * c * 0.6, y + R_ * s * 0.6, z - 0.06), (x + R_ * c, y + R_ * s, z - 0.004)], [0.009] * 3, M["cromo"], 8)
        tubo("giostra_piede", [(x, y, 0.1), (x + 0.2 * c, y + 0.2 * s, 0.075), (x + 0.4 * c, y + 0.4 * s, 0.05)], [0.016] * 3, M["cromo"], 8)
        tornito("giostra_rotella", [(0.02, -0.01), (0.024, 0), (0.02, 0.01)], M["scuro"], T(x + 0.4 * c, y + 0.4 * s, 0.024, 0, math.pi / 2, a), 12)
    tornito("giostra_mozzo", [(0.03, 0.05), (0.034, 0.08), (0.034, 0.13), (0.022, 0.15)], M["cromo"], T(x, y, 0), 14)
    for k in range(20):
        a = k * math.tau / 20 + r.uniform(-0.05, 0.05)
        if k % 5 == 0:
            dischetto(M, x + R_ * math.cos(a), y + R_ * math.sin(a), z, k // 5, a)
        else:
            gruccia(M, x + R_ * math.cos(a), y + R_ * math.sin(a), z, a)
    box("giostra_cartello", (x, y, 1.48), (0.44, 0.014, 0.285), M["laccato"])
    for v, d in (("-y", -0.0085), ("+y", 0.0085)):
        quadro("fig_offerta", (x, y + d, 1.6225), 0.425, 0.266, M["fogli"], v, riq("offerta"))


def isola(M, r):
    """Il tavolo della casa, a due piani: asciugamani, cuscini, candele, un vassoio coi vasi."""
    x, y = ISOLA
    steso(M, "tappeto", x, y, 0.007, 2.15, 1.55)
    for l, p, z, h in ((1.5, 0.95, 0.5, 0.04), (0.85, 0.5, 0.84, 0.035)):
        box("isola_piano", (x, y, z), (l, p, h), M["rovere"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("isola_gamba", (x + sx * 0.69, y + sy * 0.415, 0.02), (0.05, 0.05, 0.48), M["laccato"])
            tornito("piedino", [(0.02, 0), (0.022, 0.012), (0.012, 0.02)], M["scuro"], T(x + sx * 0.69, y + sy * 0.415, 0), 10)
            box("isola_gamba", (x + sx * 0.38, y + sy * 0.2, 0.54), (0.03, 0.03, 0.3), M["laccato"])
    for s in (-1, 1):
        box("isola_fascia", (x, y + s * 0.425, 0.43), (1.34, 0.02, 0.07), M["laccato"])
        box("isola_fascia", (x + s * 0.7, y, 0.43), (0.02, 0.78, 0.07), M["laccato"])
    for k, (dx, dy, rz) in enumerate(((-0.56, -0.31, 0), (-0.19, -0.33, 0), (0.18, -0.32, 0), (0.56, -0.31, 0), (-0.56, 0.31, math.pi), (-0.19, 0.33, math.pi), (0.18, 0.32, math.pi), (0.56, 0.31, math.pi))):
        c = STOFFE[k % 6], STOFFE[(k + 2) % 6]
        pila(M, x + dx, y + dy, 0.54, rz, [c[q % 2] for q in range((4, 3, 4, 2, 3, 4, 3, 4)[k])], r, 0.32, 0.26, 0.06)
    for k in range(5):                                                # sul piano alto: rotoli nella cesta, candele, vaso
        rotolo(M, x - 0.3 + k * 0.001, y - 0.14 + (k % 3) * 0.118 + (0.059 if k > 2 else 0), 0.875 + (0.098 if k > 2 else 0), math.pi / 2, STOFFE[(k * 2 + 1) % 6], 0.24)
    for k in range(4):
        candela(M, x + 0.02 + k * 0.095, y - 0.16, 0.875, (k * 2 + 1) % 6)
    vaso(M, x + 0.08, y + 0.1, 0.875, 0, "verde_vaso")
    vaso(M, x + 0.27, y + 0.08, 0.875, 2, "terra")
    for k, dx in enumerate((-0.5, 0.0, 0.5)):
        prezzo(M, (x + dx, y - 0.4775, 0.52), "-y", (0, 2, 1)[k])
        prezzo(M, (x + dx, y + 0.4775, 0.52), "+y", (1, 0, 3)[k])


def scaffale_casa(M, y0, y1, r):
    """A sinistra: lo scaffale della casa, pieno."""
    mx, l, yc, p = -X, y1 - y0, (y0 + y1) / 2, 0.42
    box("schiena_casa", (mx + 0.012, yc, 0.1), (0.024, l, 2.38), M["laccato"])
    campate = 2
    for k in range(campate + 1):
        box("spalla_casa", (mx + p / 2, y0 + k * l / campate, 0), (p, 0.036, 2.48), M["rovere"])
    box("zoccolo_casa", (mx + p / 2 - 0.02, yc, 0), (p - 0.06, l, 0.1), M["blu"])
    piani = (0.1, 0.52, 0.94, 1.36, 1.8)
    for k in range(campate):
        a, b = y0 + k * l / campate + 0.018, y0 + (k + 1) * l / campate - 0.018
        for z in piani:
            box("ripiano_casa", (mx + p / 2, (a + b) / 2, z), (p - 0.02, b - a, 0.028), M["rovere"])
            box("portaprezzi", (mx + p - 0.006, (a + b) / 2, z + 0.001), (0.008, b - a, 0.03), M["laccato"])
            prezzo(M, (mx + p - 0.0005, a + r.uniform(0.15, 0.3), z + 0.016), "+x", r.randrange(4), 0.07)
            prezzo(M, (mx + p - 0.0005, b - r.uniform(0.15, 0.3), z + 0.016), "+x", r.randrange(2), 0.07)
        for z in piani[1:]:
            box("led_casa", (mx + p - 0.05, (a + b) / 2, z - 0.011), (0.014, b - a - 0.08, 0.011), M["luce"])
        w = b - a
        for q in range(3):                                            # in basso: pile di asciugamani
            pila(M, mx + 0.21, a + w * (q + 0.5) / 3, 0.128, math.pi / 2, [STOFFE[(k * 3 + q + u % 2 * 3) % 6] for u in range(5 if (q + k) % 2 else 4)], r, 0.31, 0.32, 0.066)
            pila(M, mx + 0.21, a + w * (q + 0.5) / 3, 0.548, math.pi / 2, [STOFFE[(k * 2 + q + u % 2 * 2 + 1) % 6] for u in range(4 if (q + k) % 2 else 5)], r, 0.31, 0.32, 0.062)
        for q in range(2):                                            # i cuscini, appoggiati alla schiena
            cuscino(M, T(mx + 0.16 + 0.05 * q, a + w * (q + 0.5) / 2 - 0.02, 0.97, math.radians(-12), 0, math.pi / 2 + r.uniform(-0.1, 0.1)), (k * 2 + q) % 4, 0.37)
        if k == 0:                                                    # vasi e candele; saponi
            for q, (t, c) in enumerate(((0, "crema"), (2, "blu"), (1, "terra"), (0, "verde_vaso"), (2, "accento"), (1, "chiaro"))):
                vaso(M, mx + (0.17 if q % 2 else 0.27), a + w * (q + 0.5) / 6, 1.388, t, c)
            for q in range(10):
                flacone(M, mx + (0.3 if q % 2 else 0.2), a + w * (q + 0.5) / 10, 1.828, (q // 2) % 6, "+x")
        else:
            for q in range(3):                                        # cornici con le stampe, ceste
                yy = a + w * (q + 0.5) / 3
                m = T(mx + 0.13, yy, 1.392, math.radians(-10), 0, math.pi / 2)
                gira(box("cornice", (0, 0, 0), (0.28, 0.022, 0.35), M[("rovere", "scuro", "rovere")[q]]), m)
                gira(quadro("fig_stampa", (0, -0.0125, 0.175), 0.235, 0.302, M["fogli"], "-y", riq(f"stampa{q}")), m)
            cesta(M, mx + 0.21, a + w * 0.24, 1.828, 0.3, 0.26, 0.19)
            cesta(M, mx + 0.21, a + w * 0.72, 1.828, 0.36, 0.28, 0.24)
    for k in range(3):                                                # in cima, cartoni chiusi
        m = T(mx + 0.21, y0 + 0.36 + k * 0.62, 2.486, 0, 0, math.pi / 2 + r.uniform(-0.07, 0.07))
        # sopra c'è la fascia coi nomi: scatole basse
        gira(box("scatolina", (0, 0, 0), (0.42, 0.3, 0.02), M["rovere"]), m)


def valigie(M, y0, y1):
    """Dopo la casa: la pedana delle valigie, in scala come la famiglia Dalton."""
    yc = (y0 + y1) / 2
    box("pannello_valigie", (-X + 0.012, yc, 0.1), (0.024, y1 - y0, 2.38), M["laccato"])
    box("pedana_valigie", (-X + 0.26, yc, 0), (0.52, y1 - y0, 0.14), M["rovere"])
    for k, (dy, l, p, h, c) in enumerate(((-0.4, 0.36, 0.2, 0.46, "accento"), (0.02, 0.42, 0.24, 0.58, "blu"), (0.46, 0.34, 0.18, 0.4, "giallo"))):
        valigia(M, T(-X + 0.2 + 0.02 * k, yc + dy, 0.14, 0, 0, math.pi / 2 + (0.08, -0.05, 0.12)[k]), l, p, h, c)
    box("mensola_valigie", (-X + 0.18, yc, 1.4), (0.36, y1 - y0 - 0.06, 0.03), M["rovere"])
    for s in (-1, 1):
        box("reggimensola", (-X + 0.1, yc + s * 0.5, 1.3), (0.16, 0.022, 0.1), M["cromo"])
    for k, (dy, l, c) in enumerate(((-0.36, 0.5, "chiaro"), (0.3, 0.44, "crema"))):      # due beauty coricati
        m = T(-X + 0.18, yc + dy, 1.43, 0, 0, math.pi / 2)
        o = box("beauty", (0, 0, 0), (l, 0.26, 0.24), M[c])
        gira(o, m)
        gira(box("beauty_cerniera", (0, 0, 0.155), (l + 0.005, 0.265, 0.01), M["scuro"]), m)
        gira(ferma_maniglia(M, (0, 0, 0.24), 0.16), m)
        for s in (-1, 1):
            gira(box("beauty_cinghia", (s * l * 0.28, 0, 0), (0.03, 0.266, 0.244), M["orso"]), m)
    foglio(M, "manifesto2", (-X + 0.05, yc, 2.03), 0.52, "+x", bordo="rovere")
    prezzo(M, (-X + 0.5215, yc + 0.2, 0.09), "+x", 1, 0.09)


def bimbi(M, r):
    """Nell'angolo della vetrina di destra: il tavolino dei giochi, l'orso grande, la giraffa che misura."""
    x, y = 2.75, -2.88
    box("pedana_bimbi", (x, y + 0.02, 0), (1.5, 0.72, 0.16), M["chiaro"])
    box("pedana_filo", (x, y + 0.02, 0.16), (1.52, 0.74, 0.02), M["rovere"])
    for k, (dx, dy, z, rz, q) in enumerate(((-0.45, 0.12, 0.18, 0.06, 0), (-0.43, 0.13, 0.45, -0.05, 2), (-0.06, 0.16, 0.18, -0.03, 1), (-0.05, 0.16, 0.45, 0.09, 0))):
        scatola_gioco(M, x + dx, y + dy, z, rz + math.pi, q)
    orsetto(M, x + 0.42, y + 0.06, 0.18, math.pi - 0.25, 1.5)
    orsetto(M, x - 0.05, y + 0.14, 0.72, math.pi + 0.2, 0.75)
    for k, c in enumerate(("accento", "giallo", "chiaro", "blu", "crema")):      # gli anelli sul piolo, davanti
        tornito("anello_gioco", [(0.022, 0), (0.06 - k * 0.007, 0.004), (0.066 - k * 0.007, 0.016), (0.06 - k * 0.007, 0.028), (0.022, 0.032)], M[c], T(x + 0.16, y + 0.27, 0.18 + k * 0.032), 14)
    N.palla("anello_cima", (x + 0.16, y + 0.27, 0.36), 0.024, M["accento"], 1, 12, 8)
    N.palla("pallone", (x - 0.28, y + 0.26, 0.27), 0.09, M["giallo"], 1, 18, 12)
    for a in (0.3, 1.9):
        tubo("pallone_riga", [(x - 0.28 + 0.0915 * math.cos(q * math.tau / 24) * math.cos(a), y + 0.26 + 0.0915 * math.cos(q * math.tau / 24) * math.sin(a), 0.27 + 0.0915 * math.sin(q * math.tau / 24)) for q in range(25)], [0.0035] * 25, M["accento"], 5)
    foglio(M, "reparto4", (x + 0.1, -Y + 0.03, 2.73), 0.95, "+y", bordo="laccato")
    foglio(M, "giraffa", (X - 0.03, -2.85, 1.02), 0.46, "-x", 1.1, "rovere")


def banco(M):
    """In fondo a sinistra: la cassa, e dietro la parete blu col nome."""
    x0, x1, y0, y1 = BANCO
    xc, yc, h = (x0 + x1) / 2, (y0 + y1) / 2, 0.98
    box("banco_corpo", (xc, yc, 0.09), (x1 - x0 - 0.04, y1 - y0 - 0.06, h - 0.13), M["laccato"])
    box("banco_zoccolo", (xc, yc, 0), (x1 - x0 - 0.12, y1 - y0 - 0.14, 0.09), M["scuro"])
    n = 24
    for k in range(n):                                                # il davanti a listelli di rovere
        box("listello", (x0 + 0.05 + (x1 - x0 - 0.1) * (k + 0.5) / n, y0 + 0.02, 0.12), (0.055, 0.022, h - 0.25), M["rovere"])
    for k in range(6):
        box("listello_lato", (x1 - 0.013, y0 + 0.07 + k * 0.082, 0.12), (0.022, 0.055, h - 0.25), M["rovere"])
    box("banco_fascia", (xc, yc, h - 0.11), (x1 - x0 - 0.01, y1 - y0 - 0.03, 0.07), M["blu"])
    box("banco_piano", (xc, yc, h - 0.04), (x1 - x0 + 0.03, y1 - y0 + 0.03, 0.04), M["marmo"])
    foglio(M, "cambi", (x0 + 0.5, y0 - 0.006, 0.5), 0.66, "-y", bordo="laccato")
    for k in range(3):                                                # dietro: cassetti
        bx = x0 + 0.42 + k * 0.74
        for z, a in ((0.66, 0.18), (0.14, 0.49)):
            box("banco_cassetto", (bx, y1 - 0.024, z), (0.7, 0.016, a), M["laccato"])
            F.maniglia(M, (bx, y1 - 0.016, z + a * (0.5 if a < 0.3 else 0.85)), "+y", 0.14, "cromo")
    F.serratura(M, (bx + 0.28, y1 - 0.016, 0.75), "+y")
    c = xc + 0.35                                                     # la cassa, di chi serve (+y)
    box("cassa_base", (c, yc + 0.05, h), (0.4, 0.36, 0.1), M["scuro"])
    box("cassa_cassetto", (c, yc + 0.232, h + 0.012), (0.36, 0.006, 0.075), M["cromo"])
    m = T(c, yc, h + 0.1) @ T(0, 0, 0.03, math.radians(14))
    gira(box("cassa_schermo", (0, 0, 0), (0.33, 0.026, 0.22), M["scuro"]), m)
    gira(quadro("fig_cassa", (0, 0.0145, 0.11), 0.3, 0.1875, M["accesi"], "+y", riq("cassa")), m)
    steso(M, "tasti", c, yc + 0.14, h + 0.103, 0.24, 0.13, math.pi)
    cilindro("cassa_palo", (c + 0.14, yc - 0.1, h + 0.09), 0.012, 0.16, M["scuro"], lati=10)
    box("cassa_display", (c + 0.14, yc - 0.1, h + 0.24), (0.18, 0.045, 0.1), M["scuro"])
    quadro("fig_cassa_clienti", (c + 0.14, yc - 0.124, h + 0.29), 0.165, 0.086, M["accesi"], "-y", riq("cassa"))
    F.cavo(M, [(c - 0.1, yc - 0.1, h + 0.03), (c - 0.3, yc - 0.12, h + 0.006), (c - 0.42, yc + 0.02, h + 0.02)], 0.0035)
    box("pos", (c - 0.45, yc - 0.06, h), (0.08, 0.16, 0.035), M["scuro"])
    box("pos_schermo", (c - 0.45, yc - 0.015, h + 0.035), (0.06, 0.04, 0.003), M["chiaro"])
    for k in range(12):
        box("pos_tasto", (c - 0.47 + k % 3 * 0.02, yc - 0.12 + k // 3 * 0.02, h + 0.035), (0.014, 0.012, 0.004), M["laccato"])
    steso(M, "turni", c - 0.72, yc + 0.1, h + 0.005, 0.22, 0.1375, math.pi - 0.15)
    F.penne(M, c - 0.95, yc + 0.12, h, ("blu", "accento", "nero"), "blu")
    for k in range(3):                                                # le tessere punti, a ventaglio nel loro espositore
        gira(quadro("fig_tessera", (0, 0, 0.045), 0.1, 0.065, M["fogli"], "-y", riq("tessera")), T(c + 0.42, yc - 0.14 + k * 0.022, h + 0.012 + k * 0.016, math.radians(-16)))
    box("espositore", (c + 0.42, yc - 0.1, h), (0.13, 0.1, 0.022), M["rovere"])
    for k in range(3):                                                # buste
        bx, by = x0 + 0.27, yc + 0.14 - k * 0.085
        box("busta", (bx, by, h), (0.28, 0.07, 0.32), M["blu"])
        for s in (-1, 1):
            tubo("manico_busta", [(bx - 0.06, by + s * 0.02, h + 0.318), (bx - 0.05, by + s * 0.02, h + 0.4), (bx + 0.05, by + s * 0.02, h + 0.4), (bx + 0.06, by + s * 0.02, h + 0.318)], [0.0035] * 4, M["crema"], 5)
    quadro("fig_borsa", (bx, by - 0.0365, h + 0.16), 0.27, 0.3, M["fogli"], "-y", riq("borsa"))
    # la parete del nome: fondale blu, scritta, mensole coi cuscini e le pile
    a, b = -X, CAMERINI[0]
    box("fondale", ((a + b) / 2, Y - 0.02, 0.1), (b - a, 0.04, ALTO - 0.1), M["blu"])
    foglio(M, "logo", (-2.2, Y - 0.066, 2.55), 2.1, "-y", 0.588, "rovere")
    r = random.Random(4)
    for z, da, fino in ((1.18, a + 0.15, -1.2), (1.66, a + 0.15, -1.2)):
        box("mensola", ((da + fino) / 2, Y - 0.19, z), (fino - da, 0.3, 0.03), M["rovere"])
        for s in range(3):
            box("reggimensola", (da + 0.25 + s * (fino - da - 0.5) / 2, Y - 0.13, z - 0.08), (0.02, 0.17, 0.08), M["cromo"])
    for k in range(5):
        xx = -3.2 + k * 0.42
        if k % 2:
            cuscino(M, T(xx, Y - 0.15, 1.21, math.radians(-10)), (k + 1) % 4, 0.36)
            pila(M, xx, Y - 0.19, 1.69, 0, [STOFFE[(k + q) % 6] for q in range(4)], r, 0.33, 0.25)
        else:
            pila(M, xx, Y - 0.19, 1.21, 0, [STOFFE[(k + q % 2 * 3) % 6] for q in range(5)], r, 0.33, 0.25)
            scatola(M, xx, Y - 0.19, 1.69, 0, k // 2 % 2)
            scatola(M, xx, Y - 0.19, 1.815, 0, (k // 2 + 1) % 2)
    # il televisore e lo specchio grande, fra la cassa e i camerini
    box("tv", (-0.28, Y - 0.085, 2.3), (1.1, 0.05, 0.65), M["scuro"])
    quadro("fig_video", (-0.28, Y - 0.1115, 2.625), 1.05, 0.6, M["accesi"], "-y", riq("video"))
    box("specchio_telaio", (-0.28, Y - 0.06, 0.16), (0.78, 0.04, 1.96), M["rovere"])
    quadro("fig_specchio", (-0.28, Y - 0.0815, 1.14), 0.72, 1.9, M["fogli"], "-y", riq("specchio"))


def camerini(M):
    """In fondo a destra: due, con le tende blu, i numeri, gli specchi e gli sgabelli; davanti la panca di chi aspetta."""
    x0, x1, y = CAMERINI
    h, mezzo = 2.2, (x0 + x1) / 2
    for x in (x0 + 0.025, mezzo, x1 - 0.025):
        box("camerino_parete", (x, (y + Y) / 2, 0), (0.05, Y - y, h), M["laccato"])
        box("camerino_testa", (x, y - 0.012, 0), (0.07, 0.03, h), M["rovere"])
    box("camerino_cimasa", ((x0 + x1) / 2, y, h), (x1 - x0, 0.07, 0.42), M["blu"])
    box("camerino_filo", ((x0 + x1) / 2, y - 0.006, h - 0.02), (x1 - x0, 0.085, 0.022), M["rovere"])
    foglio(M, "camerini", (mezzo, y - 0.0385, h + 0.215), 1.25, "-y")
    for k, (a, b) in enumerate(((x0 + 0.05, mezzo - 0.025), (mezzo + 0.025, x1 - 0.05))):
        tubo("bastone", [(a, y + 0.07, h - 0.07), (b, y + 0.07, h - 0.07)], [0.014] * 2, M["cromo"], 10)
        aperta = 0.5 if k == 0 else 0.94                             # il due è occupato, o così pare
        F.tenda("tenda", a + 0.04, a + 0.04 + (b - a - 0.1) * aperta, y + 0.07, 0.07, h - 0.09, M["stoffa_blu"], 7 if k == 0 else 10, 0.03)
        for q in range(7):
            tornito("anello_tenda", [(0.02, -0.004), (0.024, 0), (0.02, 0.004), (0.016, 0), (0.02, -0.004)], M["cromo"], T(a + 0.05 + (b - a - 0.12) * aperta * q / 6, y + 0.07, h - 0.07, 0, math.pi / 2), 8)
        c = (a + b) / 2
        tornito("numero_tondo", [(0.1, 0), (0.1, 0.012), (0.0005, 0.0125)], M["laccato"], T(a + 0.14 if k == 0 else b - 0.14, y - 0.036, h + 0.21, math.pi / 2), 28)
        F.tondo("fig_numero", (a + 0.14 if k == 0 else b - 0.14, y - 0.0495, h + 0.21), 0.092, M["fogli"], "-y", riq(("uno", "due")[k]))
        box("specchio_telaio", (c + 0.1, Y - 0.015, 0.3), (0.66, 0.03, 1.66), M["rovere"])
        quadro("fig_specchio", (c + 0.1, Y - 0.0315, 1.13), 0.6, 1.6, M["fogli"], "-y", riq("specchio"))
        sx = a if k == 0 else b                                       # ganci e sgabello
        for yy in (2.55, 2.75, 2.95):
            tornito("gancio_muro", [(0.016, 0), (0.008, 0.02), (0.008, 0.05), (0.018, 0.06), (0.001, 0.068)], M["cromo"], T(sx, yy, 1.68, 0, math.pi / 2 if k == 0 else -math.pi / 2), 10)
        px = b - 0.27 if k == 0 else a + 0.27
        tornito("sgabello", [(0.17, 0.41), (0.18, 0.43), (0.18, 0.47), (0.165, 0.485), (0.0005, 0.487)], M["stoffa_accento"], T(px, 2.95, 0), 22)
        for q in range(4):
            e = q * math.pi / 2 + 0.6
            tubo("sgabello_gamba", [(px + 0.11 * math.cos(e), 2.95 + 0.11 * math.sin(e), 0.41), (px + 0.16 * math.cos(e), 2.95 + 0.16 * math.sin(e), 0)], [0.013, 0.01], M["rovere"], 8)
    # la panca: imbottita, chi ci sta guarda le tende
    x, y = PANCA
    for s in (-1, 1):
        box("panca_gamba", (x + s * 0.5, y, 0), (0.05, 0.34, 0.38), M["rovere"])
    box("panca_traversa", (x, y, 0.3), (1.0, 0.05, 0.06), M["rovere"])
    box("panca_telaio", (x, y, 0.36), (1.24, 0.42, 0.03), M["rovere"])
    for s in (-1, 1):
        o = box("panca_cuscino", (x + s * 0.3, y, 0.39), (0.59, 0.41, 0.07), M["stoffa_accento"])
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.022, segments=3, profile=0.5, affect="EDGES")
        for f in bm.faces:
            f.smooth = True
        bm.to_mesh(o.data)
        bm.free()
    cilindro("attesa_base", (x + 0.78, y, 0), 0.12, 0.014, M["cromo"], lati=22)
    cilindro("attesa_palo", (x + 0.78, y, 0.01), 0.01, 1.16, M["cromo"], lati=10)
    box("attesa_cartello", (x + 0.78, y, 1.14), (0.46, 0.014, 0.17), M["laccato"])
    for v, d in (("-y", -0.0085), ("+y", 0.0085)):
        quadro("fig_attesa", (x + 0.78, y + d, 1.225), 0.445, 0.156, M["fogli"], v, riq("attesa"))


def ombrelli(M, x, y):
    """Il portaombrelli accanto alla porta: qui servono due volte l'anno, tutte e due insieme."""
    tornito("portaombrelli", [(0.15, 0), (0.15, 0.48), (0.157, 0.49), (0.143, 0.49), (0.138, 0.02), (0.0005, 0.02)], M["blu"], T(x, y, 0), 24)
    for z in (0.1, 0.4):
        tornito("portaombrelli_filo", [(0.1515, z), (0.1545, z + 0.006), (0.1515, z + 0.012)], M["cromo"], T(x, y, 0), 24)
    for k, c in enumerate(("accento", "scuro", "giallo", "verde_vaso", "chiaro")):
        a = k * math.tau / 5 + 0.3
        dx, dy = math.cos(a), math.sin(a)
        p = lambda t, f: (x + dx * (0.03 + f), y + dy * (0.03 + f), t)
        tubo("ombrello", [p(0.05, 0.0), p(0.12, 0.012), p(0.42, 0.045), p(0.66, 0.072), p(0.7, 0.076)], [0.006, 0.02, 0.031, 0.026, 0.012], M[c], 9)
        tubo("ombrello_manico", [p(0.7, 0.076), p(0.83, 0.09)] + [(x + dx * (0.12 + 0.035 * (1 - math.cos(q * math.pi / 5)) ), y + dy * (0.12 + 0.035 * (1 - math.cos(q * math.pi / 5))), 0.84 + 0.035 * math.sin(q * math.pi / 5)) for q in range(6)], [0.007, 0.008] + [0.01] * 6, M["rovere"], 8)


def ingresso_e_muri(M):
    steso(M, "zerbino", 0, -Y + 0.62, 0.008, 1.2, 0.632)
    box("zerbino_gomma", (0, -Y + 0.62, 0), (1.24, 0.67, 0.006), M["scuro"])
    ombrelli(M, -0.92, -2.95)
    manichino(M, -2.55, -2.78, 0.35, 0.05)
    manichino(M, -1.75, -2.9, -0.2, -0.07, 1.72)
    box("vetrina_pedana", (-2.15, -2.86, -0.001), (1.5, 0.66, 0.012), M["rovere"])
    O.arredo("potted_plant_02", 1400, 512, (0.34, 3.0, 0), 0.4, larghezza=0.5)
    foglio(M, "manifesto0", (-X + 0.03, 1.72, 1.72), 0.62, "+x", bordo="rovere")
    foglio(M, "manifesto1", (-X + 0.03, 2.5, 1.72), 0.62, "+x", bordo="rovere")
    foglio(M, "orari", (X - 0.03, 1.02, 1.62), 0.42, "-x", bordo="laccato")
    F.orologio(M, (X, 1.5, 2.1), "-x", 0.17, (10, 9), "blu")
    F.termosifone(M, (X, 1.45, 0), "-x", 8, 0.62, "laccato")
    F.interruttore(M, (-2.7, -Y, 1.15), "+y", 3)
    F.canalina(M, [(-2.7, -Y, 1.2), (-2.7, -Y, ALTO - 0.01)], "+y")
    F.presa(M, (-X, 1.35, 0.3), "+x", 2)
    F.presa(M, (X, 0.55, 0.3), "-x", 2)
    F.presa(M, (-0.95, Y - 0.04, 0.3), "-y", 2)
    F.cestino(M, -0.72, 2.0, "blu", 0.13, 0.32)
    steso(M, "freccia", 0.02, 0.35, 0.006, 0.84, 0.42)


LAMPADE = ((-2.1, -1.5), (0, -0.6), (2.1, -1.5), (-2.1, 0.9), (2.1, 0.9), (0, 2.1))


def interno(M):
    r = random.Random(33)
    N.X, N.LARGA, N.ALTA = X, 2 * X, ALTO + 0.05 - 0.95
    N.volta = soffitto
    N.guscio({**M, "legno": M["blu"], "fascia": M["blu"], "muro_giallo": M["bianco_muro"]}, True)
    for ob in bpy.data.objects:
        if ob.name.startswith("pavimento"):
            uv_cubo(ob, 2.4)
    quadro("uscita_scritta", (0, -Y + 0.0565, N.VETRINA[3] + 0.18), 0.42, 0.1575, M["accesi"], "+y", riq("uscita"))
    x0, x1, _, z1 = N.VETRINA
    quadro("strada", ((x0 + x1) / 2, -Y - 0.1, z1 / 2), x1 - x0, z1, M["strada"], "+y", (0, 0, 1, 1))
    pareti(M)
    for k, (a, b) in enumerate(ASTE):
        parete_aste(M, a, b, r, k)
    giostra(M, r)
    isola(M, r)
    scaffale_casa(M, -2.45, -0.15, r)
    valigie(M, -0.1, 1.2)
    bimbi(M, r)
    banco(M)
    camerini(M)
    ingresso_e_muri(M)
    for ob in [o for o in bpy.data.objects if o.name.startswith(("sorgente_", "Icosphere"))]:      # gli originali degli arredi: finirebbero nel gioco
        bpy.data.objects.remove(ob, do_unlink=True)
    F.smussa(salta=("pos_tasto", "listello", "doga_cava", "cesta_ombra", "bocchetta"))
    TB.vesti(M, F.FINITI)


BIANCO = (1.0, 0.97, 0.9)
LUCI = [((x, y, ALTO - 0.25), 34, BIANCO) for x, y in LAMPADE] + [((1.3, 2.7, 2.1), 6, BIANCO), ((2.9, 2.7, 2.1), 6, BIANCO), ((0, -2.9, 1.7), 24, (0.86, 0.93, 1.0))]
VEDUTE = (((0.55, -3.05, 1.65), (-0.3, 2.0, 1.2), 15), ((1.0, 0.9, 1.65), (-3.3, -1.0, 1.1), 17), ((-0.9, 0.45, 1.65), (3.1, -1.3, 1.1), 17), ((-0.5, -0.3, 1.65), (2.3, 2.9, 1.1), 18), ((-0.3, 0.6, 1.65), (-2.7, 3.1, 1.3), 18))

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    TB.collega_texture()
    LC.affina(0.25, 0.8)
    bpy.data.objects["uscita"].visible_diffuse = False
    LC.cuoci(LUCI, 32 if "--piccole" in args else 160, forza_luci=1.0)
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
