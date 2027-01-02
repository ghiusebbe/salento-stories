"""
Interno del Salone di Mesciu Rafeli, il barbiere di Galatina (oggetto unico "barbiere_interno"): ci si entra a piedi dalla porta (World/StanzeVere.cs)
e ci si siede sulla poltrona di sinistra, quella verso la vetrina, per cambiare taglio e barba (Missions/Barbiere.cs). A sinistra i due specchi con le
poltrone, a destra chi aspetta, in fondo la cassa, il listino, il lavatesta e la tenda del retro.

Stessa stanza delle botteghe, 5,6 x 6,6 m sotto la volta (guscio di negozio.py), infissi bordò. Chi ci sta lo mette il gioco (campo "interno" del luogo in
world.json); gli ingombri sono ripetuti in World/StanzaFerma.cs e il posto della poltrona in Missions/Barbiere.cs: si cambiano insieme. Tutto modellato
qui. La mantella che copre chi si siede è a parte: barbiere_mantella.py.

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y. In Unity (x, z, y).

    python3 Tools/modelli/barbiere_texture.py && python3 Tools/modelli/finiture_texture.py
    blender -b -t 4 --python Tools/modelli/barbiere.py                    # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/barbiere.py -- --piccole -v1   # solo la prima veduta, in fretta
    blender -b --python Tools/modelli/barbiere.py -- --in-mano            # forbici e macchinetta che tiene in mano
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Matrix

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune  # noqa: E402
import luce_mappa as LM  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
import finiture as F  # noqa: E402
import apri_stanze  # noqa: E402
import barbiere_texture as BT  # noqa: E402
from _comune import box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo, uv_cubo  # noqa: E402
from ferramenta import gira  # noqa: E402
from negozio import T, X, Y, palla, quadro, tornito  # noqa: E402

NOME = "barbiere_interno"
POLTRONE = ((-1.25, -0.85), (-1.25, 0.95))                            # centro del sedile; guardano il muro di sinistra
SEDILE = 0.55                                                         # 10 cm più alto di una sedia: i piedi stanno sulla pedana
PIANO, FONDO = 0.86, 0.34                                             # la mensola di marmo sotto gli specchi
SPECCHIO = (1.04, 1.16, 1.03)                                         # largo, alto, da terra
ATTESA = ((2.44, -2.02), (2.44, -1.42), (2.44, -0.18), (2.44, 0.42))
CASSA = (0.75, 2.25, 1.75, 2.2)                                       # x0, x1, y0, y1
ZOCCOLO = 1.36                                                        # fin dove arrivano le piastrelle


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"bordo": (112, 26, 36), "smalto": (238, 230, 208), "verde_bot": (38, 74, 62)}.items():
        M[k] = F.vernice("bar_" + k, v)
    for k, v in {"cromo": (200, 204, 208), "pelle": (118, 22, 30), "filo_pelle": (232, 218, 190), "porcellana": (240, 240, 236), "gomma": (36, 34, 36), "barbicida": (40, 110, 190), "vetro_boccia": (196, 214, 214), "capelli": (44, 30, 24),
                 "setole": (222, 200, 160), "oro": (200, 156, 84), "schiuma": (250, 250, 246), "blu_filo": (34, 62, 122), "buio": (22, 18, 18), "osso": (226, 212, 180)}.items():
        M[k] = materiale("bar_" + k, srgb(*v))
    for k, v in {"spugna": (236, 232, 222), "spugna_blu": (70, 112, 156), "spugna_rossa": (168, 52, 52)}.items():
        M[k] = F.tessuto("bar_" + k, v)
    M["specchio"] = materiale("bar_specchio", srgb(214, 224, 228))
    M["fogli"], M["accesi"] = N.tex("bar_t_fogli", "bar_fogli"), N.tex("neon_bar_fogli", "bar_fogli")
    M["cementine"], M["mattonelle"] = N.tex("bar_t_cementine", "bar_cementine"), N.tex("bar_t_piastrelle", "bar_piastrelle")
    M["opale"] = materiale("neon_bar_opale", srgb(255, 240, 206), emissione=srgb(255, 240, 206))
    return M


def riq(nome, dentro=0.6):
    x, y, w, h = BT.POSTI[nome]
    return ((x + dentro) / 1024, 1 - (y + h - dentro) / 512, (x + w - dentro) / 1024, 1 - (y + dentro) / 512)


def fascia(nome):
    """Lo stesso riquadro, per tornito: (u, v, larghezza, altezza)."""
    a, b, c, d = riq(nome)
    return (a, b, c - a, d - b)


def foglio(M, nome, centro, l, verso, h=None, bordo=None, mat="fogli", sp=0.02, cornice=0.015):
    _, _, w, a = BT.POSTI[nome]
    h = h or l * a / w
    if bordo:
        dx, dy = {"-y": (0, 1), "+y": (0, -1), "+x": (-1, 0), "-x": (1, 0)}[verso]
        box("tavoletta", (centro[0] + dx * (sp / 2 + 0.002), centro[1] + dy * (sp / 2 + 0.002), centro[2] - h / 2 - cornice), (sp if dx else l + 2 * cornice, sp if dy else l + 2 * cornice, h + 2 * cornice), M[bordo])
    return quadro("fig_" + nome, centro, l, h, M[mat], verso, riq(nome))


def steso(M, nome, x, y, z, l, h, rz=0.0):
    """Un disegno appoggiato di piatto; con rz = 0 si legge da chi guarda verso +y."""
    gira(quadro("fig_" + nome, (0, 0, 0), l, h, M["fogli"], "-y", riq(nome)), T(x, y, z, -math.pi / 2, 0, rz))


def cuscino(nome, l, p, h, mat, posa, bomba=0.03, tondo=0.32, n=8):
    """Imbottito: pianta ad angoli tondi, bombato sopra, appena sotto. Centro in basso nell'origine, z in su."""
    bm = bmesh.new()

    def punto(u, v, su):
        x, y = u * math.sqrt(1 - tondo * v * v / 2), v * math.sqrt(1 - tondo * u * u / 2)
        m = max(abs(u), abs(v))
        z = h - 0.35 * bomba * max(0, (m - 0.75) / 0.25) ** 2 + bomba * (1 - u ** 4) * (1 - v ** 4) if su else -0.25 * bomba * (1 - u ** 4) * (1 - v ** 4)
        return (x * l / 2, y * p / 2, z)
    g = [-1 + 2 * k / n for k in range(n + 1)]
    sopra, sotto = [[[bm.verts.new(punto(u, v, su)) for u in g] for v in g] for su in (True, False)]
    for j in range(n):
        for i in range(n):
            bm.faces.new((sopra[j][i], sopra[j][i + 1], sopra[j + 1][i + 1], sopra[j + 1][i]))
            bm.faces.new((sotto[j][i], sotto[j + 1][i], sotto[j + 1][i + 1], sotto[j][i + 1]))
    giro = [(0, i) for i in range(n)] + [(j, n) for j in range(n)] + [(n, i) for i in range(n, 0, -1)] + [(j, 0) for j in range(n, 0, -1)]
    pancia = []
    for j, i in giro:                                                 # il fianco, che esce a metà
        a, b = sopra[j][i].co, sotto[j][i].co
        pancia.append(bm.verts.new(((a.x + b.x) / 2 * (1 + 0.5 * bomba / l), (a.y + b.y) / 2 * (1 + 0.5 * bomba / p), (a.z + b.z) / 2)))
    for k, (j, i) in enumerate(giro):
        q = (k + 1) % len(giro)
        j2, i2 = giro[q]
        bm.faces.new((sotto[j][i], sotto[j2][i2], pancia[q], pancia[k]))
        bm.faces.new((pancia[k], pancia[q], sopra[j2][i2], sopra[j][i]))
    bordo = [tuple(sopra[j][i].co) for j, i in giro]
    me = bpy.data.meshes.new(nome)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    for f in me.polygons:
        f.use_smooth = True
    me.materials.append(mat)
    gira(_comune._collega(bpy.data.objects.new(nome, me)), posa)
    return bordo


def profilo(M, bordo, posa, r=0.006, mat="filo_pelle"):
    """Il cordoncino cucito sul bordo di un cuscino."""
    gira(tubo("cordoncino", bordo + bordo[:1], [r] * (len(bordo) + 1), M[mat], 5), posa)


def bottoni(M, posti, posa):
    for x, y, z in posti:
        gira(palla("bottone", (x, y, z), 0.011, M["pelle"], 0.5, 8, 4), posa)


# ------------------------------------------------------------------ le poltrone

def poltrona(M, x, y, poggiatesta):
    """Di ferro smaltato e pelle bordò, anni Sessanta: la base tonda, la colonna a olio, i braccioli, la pedana. Guarda il muro di sinistra."""
    m = T(x, y, 0, 0, 0, -math.pi / 2)

    def metti(o, q=Matrix.Identity(4)):
        gira(o, m @ q)
        return o
    metti(tornito("base", [(0.315, 0), (0.32, 0.012), (0.31, 0.03), (0.24, 0.045), (0.15, 0.06), (0.095, 0.085), (0.085, 0.11), (0.085, 0.13)], M["cromo"], T(0, 0, 0), 32))
    metti(tornito("colonna", [(0.072, 0.11), (0.072, 0.25), (0.088, 0.262), (0.088, 0.285), (0.055, 0.29), (0.055, 0.37), (0.11, 0.385), (0.13, 0.405)], M["smalto"], T(0, 0, 0), 24))
    for z in (0.14, 0.235):
        metti(tornito("anello", [(0.073, z), (0.078, z + 0.006), (0.073, z + 0.012)], M["cromo"], T(0, 0, 0), 24))
    metti(tubo("leva", [(0.07, 0.03, 0.19), (0.2, 0.06, 0.2), (0.34, 0.09, 0.27), (0.4, 0.1, 0.3)], [0.011, 0.011, 0.009, 0.009], M["cromo"], 8))      # la pompa
    metti(palla("leva_pomo", (0.41, 0.103, 0.307), 0.021, M["gomma"], 1, 10, 6))
    # sedile
    metti(box("telaio", (0, 0, 0.4), (0.5, 0.5, 0.035), M["smalto"]))
    metti(box("telaio_filo", (0, -0.252, 0.408), (0.46, 0.006, 0.018), M["cromo"]))
    q = T(0, -0.01, 0.435)
    b = cuscino("sedile", 0.5, 0.5, SEDILE - 0.435 - 0.025, M["pelle"], m @ q, 0.025)
    profilo(M, b, m @ q)
    # schienale, appena reclinato
    q = T(0, 0.225, 0.56, math.pi / 2 - math.radians(9))
    b = cuscino("schienale", 0.47, 0.56, 0.075, M["pelle"], m @ q @ T(0, 0.28, -0.0375), 0.03)
    profilo(M, b, m @ q @ T(0, 0.28, -0.0375))
    bottoni(M, [(sx * 0.1, sy * 0.13, 0.102 - 0.002 * abs(sy)) for sx in (-1, 1) for sy in (-1, 0, 1)], m @ q @ T(0, 0.28, -0.0375))
    metti(box("dorso", (0, 0.28, -0.075), (0.44, 0.52, 0.03), M["smalto"]), q)
    for s in (-1, 1):
        metti(tubo("dorso_barra", [(s * 0.19, -0.12, -0.085), (s * 0.19, 0.2, -0.094), (s * 0.19, 0.53, -0.094)], [0.012] * 3, M["cromo"], 8), q)
    if poggiatesta:
        for s in (-1, 1):
            metti(tubo("testa_asta", [(s * 0.05, 0.5, -0.045), (s * 0.05, 0.7, -0.04)], [0.008, 0.008], M["cromo"], 8), q)
        b = cuscino("poggiatesta", 0.27, 0.13, 0.06, M["pelle"], m @ q @ T(0, 0.735, -0.035), 0.02)
        profilo(M, b, m @ q @ T(0, 0.735, -0.035), 0.005)
    # braccioli: un fianco smaltato con la greca cromata, e il cuscinetto sopra
    for s in (-1, 1):
        sx = s * 0.285
        metti(tubo("bracciolo", [(sx, 0.2, 0.42), (sx, 0.215, 0.6), (sx, 0.19, 0.73), (sx, 0.1, 0.755), (sx, -0.17, 0.755), (sx, -0.225, 0.72), (sx, -0.235, 0.6), (sx, -0.2, 0.42)], [0.019] * 8, M["cromo"], 10))
        metti(box("fianco", (sx, -0.005, 0.44), (0.022, 0.38, 0.27), M["smalto"]))
        for k in range(3):
            metti(box("fianco_filo", (sx + s * 0.0125, -0.005, 0.5 + k * 0.06), (0.005, 0.3, 0.012), M["cromo"]))
        cuscino("bracciolo_cuscino", 0.075, 0.33, 0.028, M["pelle"], m @ T(sx, -0.035, 0.765), 0.012, 0.3, 6)
    # pedana: due bracci curvi, la piastra con le costole di gomma
    for s in (-1, 1):
        metti(tubo("pedana_braccio", [(s * 0.17, -0.22, 0.41), (s * 0.17, -0.3, 0.38), (s * 0.17, -0.36, 0.26), (s * 0.17, -0.38, 0.11)], [0.014] * 4, M["cromo"], 8))
    metti(box("pedana", (0, -0.47, 0.072), (0.42, 0.33, 0.02), M["cromo"]))
    for k in range(7):
        metti(box("pedana_costola", (0, -0.335 - k * 0.045, 0.092), (0.38, 0.022, 0.008), M["gomma"]))
    metti(tubo("pedana_bordo", [(-0.21, -0.31, 0.085), (-0.21, -0.635, 0.085), (0.21, -0.635, 0.085), (0.21, -0.31, 0.085)], [0.011] * 4, M["cromo"], 8))


# ------------------------------------------------------------------ gli specchi e la mensola

def boccia(M, quale, x, y, z, r=0.034, alto=0.15, tappo="oro", rz=0.0, forma=0):
    """Una bottiglia da barbiere con la sua etichetta attorno."""
    m = T(x, y, z, 0, 0, rz)
    spalle = ((r, alto * 0.14), (r, alto * 0.74))
    gira(tornito("boccia", [(r * 0.94, 0), (r, 0.004), spalle[0], spalle[1], (r * (0.8 if forma else 0.55), alto * 0.86), (r * 0.36, alto * 0.92), (r * 0.34, alto)], M[("vetro_boccia", "porcellana")[forma % 2]], m, 18), Matrix.Identity(4))
    gira(tornito("boccia_etichetta", [(r + 0.0012, alto * 0.18), (r + 0.0012, alto * 0.7)], M["fogli"], m, 18, fascia(f"boccia{quale}")), Matrix.Identity(4))
    gira(tornito("boccia_tappo", [(r * 0.42, alto), (r * 0.42, alto + 0.022), (r * 0.3, alto + 0.03), (0.0005, alto + 0.031)], M[tappo], m, 12), Matrix.Identity(4))


def pettine(M, m, l=0.18, mat="gomma"):
    gira(box("pettine", (0, 0, 0), (l, 0.011, 0.004), M[mat]), m)
    n = 15
    for k in range(n):
        gira(box("pettine_dente", ((k + 0.5) * l / n - l / 2, -0.016, 0), (l / n * 0.42, 0.022, 0.003), M[mat]), m)


def forbici(M, m, k=0.17, apre=14):
    """Un paio di forbici vere, di piatto."""
    for s in (-1, 1):
        q = m @ T(0, 0, 0.002 * s + 0.003, 0, 0, math.radians(s * apre / 2))
        gira(tubo("forbici_lama", [(0, 0, 0), (0, k * 0.3, 0), (0, k * 0.6, 0)], [0.0055, 0.0045, 0.0008], M["cromo"], 4), q)
        gira(tubo("forbici_gambo", [(0, 0, 0), (s * 0.006, -k * 0.2, 0)], [0.0045, 0.0035], M["cromo"], 5), q)
        gira(tubo("forbici_anello", [(s * 0.006 + 0.0155 * math.cos(a), -k * 0.2 - 0.016 + 0.0165 * math.sin(a), 0) for a in [q2 * math.tau / 12 for q2 in range(13)]], [0.0028] * 13, M["cromo"], 5), q)
    gira(tornito("forbici_vite", [(0.004, 0.004), (0.0035, 0.008), (0.0005, 0.008)], M["oro"], m, 8), Matrix.Identity(4))


def rasoio(M, m):
    gira(box("rasoio_manico", (0, -0.055, 0), (0.014, 0.13, 0.009), M["osso"]), m)
    gira(box("rasoio_lama", (0.03, 0.045, 0.002), (0.02, 0.085, 0.003), M["cromo"]), m @ T(0, 0, 0, 0, 0, math.radians(-24)))
    for y in (0.005, -0.11):
        gira(tornito("rasoio_perno", [(0.004, 0), (0.0005, 0.002)], M["oro"], T(0, y, 0.009), 8), m)


def pennello(M, x, y, z):
    tornito("pennello", [(0.014, 0), (0.017, 0.012), (0.011, 0.03), (0.015, 0.05), (0.014, 0.056)], M["bordo"], T(x, y, z), 14)
    tornito("pennello_setole", [(0.0125, 0.055), (0.021, 0.095), (0.019, 0.108), (0.009, 0.115), (0.0005, 0.116)], M["setole"], T(x, y, z), 14)


def macchinetta(M, m):
    """La tosatrice col filo."""
    gira(box("tosatrice", (0, 0, 0), (0.046, 0.13, 0.038), M["gomma"]), m)
    gira(box("tosatrice_testa", (0, 0.073, 0.008), (0.044, 0.022, 0.02), M["cromo"]), m)
    for k in range(9):
        gira(box("tosatrice_dente", (-0.019 + k * 0.00475, 0.088, 0.01), (0.0026, 0.012, 0.005), M["cromo"]), m)
    gira(box("tosatrice_filo", (0, 0.0, 0.038), (0.03, 0.06, 0.002), M["oro"]), m)


def asciugamano(M, x, y, z, quanti, colori, rz=0.0, l=0.3, p=0.17):
    for k in range(quanti):
        q = T(x, y, z + k * 0.032, 0, 0, rz + 0.03 * ((k * 7) % 5 - 2))
        cuscino("asciugamano", l, p, 0.027, M[colori[k % len(colori)]], q, 0.004, 0.12, 4)


def specchiera(M, y, r, mia):
    """Una postazione: specchio con la cornice di noce e le luci ai lati, mobiletto sotto, gli arnesi sulla mensola."""
    l, h, z0 = SPECCHIO
    x = -X + 0.008
    box("specchio_fondo", (x + 0.018, y, z0 - 0.06), (0.036, l + 0.12, h + 0.12), M["noce_scuro"])
    quadro("specchio", (x + 0.0385, y, z0 + h / 2), l, h, M["specchio"], "+x")
    for s in (-1, 1):
        box("cornice", (x + 0.03, y + s * (l / 2 + 0.03), z0 - 0.06), (0.06, 0.06, h + 0.12), M["noce"])
        box("cornice", (x + 0.03, y, z0 + h / 2 + s * (h / 2 + 0.03) - 0.03), (0.06, l, 0.06), M["noce"])
        box("cornice_filo", (x + 0.044, y + s * (l / 2 - 0.004), z0), (0.012, 0.008, h), M["oro"])
        box("cornice_filo", (x + 0.044, y, z0 + h / 2 + s * (h / 2 - 0.004) - 0.004), (0.012, l - 0.016, 0.008), M["oro"])
        # una lampada lunga per parte, di vetro opale
        yl = y + s * (l / 2 + 0.03)
        tornito("lampada_opale", [(0.026, 1.42), (0.03, 1.43), (0.03, 1.85), (0.026, 1.86)], M["opale"], T(x + 0.1, yl, 0), 14)
        for z in (1.395, 1.855):
            tornito("lampada_coppa", [(0.033, z), (0.036, z + 0.008), (0.036, z + 0.024), (0.028, z + 0.032)], M["cromo"], T(x + 0.1, yl, 0), 14)
            box("lampada_attacco", (x + 0.075, yl, z + 0.008), (0.05, 0.022, 0.016), M["cromo"])
    box("cimasa", (x + 0.04, y, z0 + h + 0.06), (0.1, l + 0.18, 0.035), M["noce"])
    F.tondo("fig_forbici", (x + 0.064, y, z0 + h + 0.03), 0.045, M["fogli"], "+x", riq("forbici"), 28)
    # il mobiletto coi cassetti, appeso sotto il marmo
    xm = -X + 0.15
    box("mobiletto", (xm, y, 0.3), (0.28, 0.98, PIANO - 0.33), M["noce"])
    for k in range(2):
        for s in (-1, 1):
            z = 0.33 + k * 0.25
            box("cassetto", (xm + 0.147, y + s * 0.24, z), (0.016, 0.455, 0.225), M["noce_scuro" if k else "noce"])
            F.maniglia(M, (xm + 0.156, y + s * 0.24, z + 0.16), "+x", 0.1, "oro")
    F.serratura(M, (xm + 0.156, y + 0.24, 0.74), "+x")
    for s in (-1, 1):
        for q in (0.06, 0.24):
            tornito("piedino", [(0.014, 0), (0.02, 0.25), (0.026, 0.3)], M["noce_scuro"], T(-X + q, y + s * 0.44, 0), 10)
    # gli arnesi
    z, xa = PIANO, -X + 0.16
    boccia(M, 0 if mia else 2, -X + 0.085, y - 0.42, z, 0.034, 0.17, "oro", 0.4)
    boccia(M, 3 if mia else 1, -X + 0.085, y - 0.33, z, 0.04, 0.11, "gomma", 1.1, 1)
    boccia(M, 1 if mia else 4, -X + 0.085, y - 0.235, z, 0.032, 0.16, "oro", 0.2)
    boccia(M, 5, -X + 0.085, y + 0.43, z, 0.036, 0.15, "blu_filo", 2.1, 1)
    # il vaso azzurro coi pettini dentro
    tornito("vaso_pettini", [(0.04, 0), (0.042, 0.006), (0.042, 0.125), (0.046, 0.13)], M["barbicida"], T(-X + 0.09, y + 0.33, z), 18)
    tornito("vaso_orlo", [(0.046, 0.13), (0.048, 0.136), (0.044, 0.14), (0.0405, 0.13)], M["cromo"], T(-X + 0.09, y + 0.33, z), 18)
    for k in range(3):
        pettine(M, T(-X + 0.08 + k * 0.012, y + 0.315 + k * 0.014, z + 0.14, math.pi / 2, math.radians(80 + k * 7), 0.5 * k), 0.17, ("gomma", "osso", "pelle")[k])
    tornito("ciotola", [(0.03, 0), (0.033, 0.008), (0.052, 0.035), (0.056, 0.05), (0.052, 0.05), (0.046, 0.036), (0.0005, 0.032)], M["porcellana"], T(xa, y + 0.2, z), 22)
    tornito("sapone", [(0.045, 0.036), (0.03, 0.047), (0.0005, 0.051)], M["schiuma"], T(xa, y + 0.2, z), 16)
    pennello(M, xa + 0.055, y + 0.285, z)
    cuscino("panno_arnesi", 0.34, 0.16, 0.006, M["spugna" if mia else "spugna_blu"], T(xa + 0.03, y - 0.08, z, 0, 0, math.pi / 2), 0.002, 0.05, 4)
    zz = z + 0.0095
    forbici(M, T(xa + 0.035, y - 0.19, zz, 0, 0, math.radians(-100)), 0.17, 16)
    forbici(M, T(xa + 0.07, y - 0.1, zz, 0, 0, math.radians(-78)), 0.15, 3)
    rasoio(M, T(xa + 0.03, y + 0.02, zz, 0, 0, math.radians(80)))
    pettine(M, T(xa - 0.02, y - 0.08, zz, 0, 0, math.radians(86)), 0.19)
    macchinetta(M, T(xa + 0.02, y - 0.33, z, 0, 0, math.radians(-64)))
    F.cavo(M, [(xa - 0.035, y - 0.3, z + 0.02), (xa - 0.08, y - 0.24, z + 0.006), (-X + 0.05, y - 0.15, z + 0.006), (-X + 0.03, y + 0.0, z + 0.02), (-X + 0.03, y + 0.02, z + 0.1)], 0.0035, "gomma")
    # il talco, in piedi in un angolo
    tornito("talco", [(0.03, 0), (0.032, 0.004), (0.032, 0.13), (0.026, 0.14)], M["fogli"], T(-X + 0.085, y + 0.245, z, 0, 0, 1.2), 18, fascia("talco"))
    tornito("talco_tappo", [(0.026, 0.14), (0.026, 0.155), (0.0005, 0.158)], M["cromo"], T(-X + 0.085, y + 0.245, z), 14)


def parete_specchi(M, r):
    y0, y1 = POLTRONE[0][1] - 0.66, POLTRONE[1][1] + 0.66
    box("mensola_marmo", (-X + FONDO / 2, (y0 + y1) / 2, PIANO - 0.035), (FONDO, y1 - y0, 0.035), M["marmo"])
    box("mensola_bordo", (-X + FONDO - 0.004, (y0 + y1) / 2, PIANO - 0.047), (0.02, y1 - y0, 0.012), M["marmo"])
    for k, (_, y) in enumerate(POLTRONE):
        specchiera(M, y, r, k == 0)
    ym = (POLTRONE[0][1] + POLTRONE[1][1]) / 2                        # in mezzo: il cartello, il ripiano, la radio
    foglio(M, "vetrina", (-X + 0.03, ym, 1.92), 0.5, "+x", bordo="oro")
    box("ripiano", (-X + 0.11, ym, 1.5), (0.2, 0.52, 0.02), M["noce"])
    for s in (-1, 1):
        box("ripiano_mensola", (-X + 0.07, ym + s * 0.2, 1.42), (0.12, 0.02, 0.08), M["oro"])
    for k, q in enumerate((0, 3, 1, 4, 2)):
        boccia(M, q, -X + 0.11, ym - 0.2 + k * 0.1, 1.52, 0.03, 0.14 + 0.02 * (k % 2), ("oro", "gomma")[k % 2], 0.3 * k, k % 2)
    # la radio di legno
    z = PIANO
    box("radio", (-X + 0.15, ym, z + 0.012), (0.16, 0.36, 0.22), M["noce"])
    box("radio_stoffa", (-X + 0.2315, ym - 0.06, z + 0.035), (0.005, 0.2, 0.175), M["setole"])
    for k in range(6):
        box("radio_listello", (-X + 0.2355, ym - 0.145 + k * 0.034, z + 0.035), (0.005, 0.006, 0.175), M["noce_scuro"])
    box("radio_scala", (-X + 0.2315, ym + 0.105, z + 0.13), (0.005, 0.1, 0.075), M["opale"])
    box("radio_ago", (-X + 0.235, ym + 0.118, z + 0.133), (0.003, 0.003, 0.068), M["rosso"])
    for s in (-1, 1):
        tornito("radio_manopola", [(0.02, 0), (0.02, 0.014), (0.016, 0.02), (0.0005, 0.021)], M["osso"], T(-X + 0.234, ym + 0.105 + s * 0.026, z + 0.07, 0, math.pi / 2), 16)
        for d in (-0.05, 0.05):
            cilindro("radio_piede", (-X + 0.15 + d, ym + s * 0.14, z), 0.012, 0.014, M["gomma"], lati=8)
    F.presa(M, (-X + 0.008, ym + 0.0, 1.2), "+x", 2, "porcellana")
    # fra i mobiletti: gli asciugamani puliti nel vano, e la coramella appesa
    box("vano_fondo", (-X + 0.14, ym, 0.3), (0.26, 0.62, 0.025), M["noce"])
    box("vano_mezzo", (-X + 0.14, ym, 0.56), (0.26, 0.62, 0.02), M["noce"])
    asciugamano(M, -X + 0.15, ym - 0.14, 0.325, 5, ("spugna", "spugna_blu"), math.pi / 2, 0.22, 0.24)
    asciugamano(M, -X + 0.15, ym + 0.14, 0.325, 4, ("spugna_rossa", "spugna"), math.pi / 2, 0.22, 0.24)
    asciugamano(M, -X + 0.15, ym - 0.1, 0.58, 4, ("spugna",), math.pi / 2, 0.24, 0.24)
    asciugamano(M, -X + 0.15, ym + 0.17, 0.58, 3, ("spugna_blu", "spugna"), math.pi / 2, 0.2, 0.24)
    for k, (_, y) in enumerate(POLTRONE):                             # la coramella: la striscia di cuoio dove si affila il rasoio
        yy = y + 0.56
        tornito("gancio", [(0.014, 0), (0.006, 0.01), (0.006, 0.03), (0.012, 0.036), (0.0005, 0.04)], M["cromo"], T(-X + FONDO + 0.002, yy, PIANO - 0.03, 0, math.pi / 2), 10)
        box("coramella", (-X + FONDO + 0.026, yy, PIANO - 0.5), (0.006, 0.055, 0.44), M["noce_scuro"])
        box("coramella_testa", (-X + FONDO + 0.026, yy, PIANO - 0.07), (0.01, 0.058, 0.04), M["cromo"])
        box("coramella_manico", (-X + FONDO + 0.026, yy, PIANO - 0.56), (0.018, 0.05, 0.07), M["pelle"])


# ------------------------------------------------------------------ chi aspetta

def sedia(M, x, y):
    """Tubo cromato e finta pelle; il sedile a 45 cm. Guarda verso gli specchi."""
    m = T(x, y, 0, 0, 0, -math.pi / 2)
    for s in (-1, 1):
        gira(tubo("sedia_tubo", [(s * 0.2, 0.2, 0.012), (s * 0.2, -0.17, 0.012), (s * 0.2, -0.215, 0.03), (s * 0.2, -0.225, 0.08), (s * 0.2, -0.2, 0.38), (s * 0.2, -0.17, 0.405), (s * 0.2, 0.16, 0.405), (s * 0.2, 0.205, 0.44), (s * 0.2, 0.27, 0.82)],
                  [0.0125] * 9, M["cromo"], 9), m)
        gira(tornito("sedia_tappo", [(0.016, 0), (0.016, 0.02), (0.0005, 0.021)], M["gomma"], T(s * 0.2, 0.2, 0.0), 10), m)
    gira(tubo("sedia_traversa", [(-0.2, 0.2, 0.012), (0.2, 0.2, 0.012)], [0.0125] * 2, M["cromo"], 8), m)
    b = cuscino("sedia_sedile", 0.42, 0.41, 0.035, M["pelle"], m @ T(0, -0.015, 0.412), 0.014, 0.3, 6)
    profilo(M, b, m @ T(0, -0.015, 0.412), 0.005)
    q = T(0, 0.235, 0.63, math.pi / 2 - math.radians(10))
    b = cuscino("sedia_schiena", 0.42, 0.25, 0.03, M["pelle"], m @ q @ T(0, 0.1, -0.0), 0.014, 0.3, 6)
    profilo(M, b, m @ q @ T(0, 0.1, 0), 0.005)


def attesa(M, r):
    for x, y in ATTESA:
        sedia(M, x, y)
    ym = (ATTESA[1][1] + ATTESA[2][1]) / 2                            # il tavolino delle riviste
    x = 2.48
    box("tavolino_piano", (x, ym, 0.44), (0.46, 0.5, 0.025), M["noce"])
    box("tavolino_sotto", (x, ym, 0.17), (0.4, 0.44, 0.018), M["noce"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            tornito("tavolino_gamba", [(0.012, 0), (0.015, 0.25), (0.02, 0.44)], M["noce_scuro"], T(x + sx * 0.18, ym + sy * 0.2, 0), 10)
    for k, (dx, dy, a) in enumerate(((-0.06, 0.12, 1.3), (0.0, 0.08, 1.75), (-0.08, -0.13, 1.62), (0.09, -0.1, 1.2))):
        z = 0.466 + 0.006 * (k % 2)
        q = -a
        box("rivista", (0, 0, 0), (0.15, 0.204, 0.005), M["porcellana"]).data.transform(T(x + dx, ym + dy, z, 0, 0, q))
        steso(M, f"rivista{k}", x + dx, ym + dy, z + 0.0058, 0.149, 0.202, q)
    for k in range(9):
        q = T(x - 0.04 + 0.01 * (k % 3), ym + 0.02 * (k % 2), 0.189 + k * 0.006, 0, 0, -1.57 + 0.12 * ((k * 5) % 3 - 1))
        gira(box("rivista", (0, 0, 0), (0.16, 0.21, 0.0055), M[("bordo", "porcellana", "blu_filo", "oro", "verde_bot")[k % 5]]), q)
    # il giornale lasciato su una sedia
    sx, sy = ATTESA[1]
    steso(M, "giornale", sx - 0.02, sy, 0.4665, 0.27, 0.34, -math.pi / 2 - 0.15)
    # al muro: le foto dei tagli in una cornice sola, i manifesti
    y0, z0, l, h = ym, 1.86, 0.3, 0.325
    x = X - 0.008
    box("bacheca", (x - 0.012, y0, z0 - 0.4), (0.024, 1.42, 0.78), M["noce_scuro"])
    for s in (-1, 1):
        box("bacheca_bordo", (x - 0.02, y0 + s * 0.715, z0 - 0.425), (0.04, 0.03, 0.83), M["noce"])
        box("bacheca_bordo", (x - 0.02, y0, z0 - 0.01 + s * 0.4 - 0.015), (0.04, 1.4, 0.03), M["noce"])
    for k in range(8):
        foglio(M, f"foto{k}", (x - 0.0262, y0 + 0.51 - (k % 4) * 0.34, z0 - 0.01 + (0.18 if k < 4 else -0.18)), l, "-x", h)
    foglio(M, "manifesto1", (x - 0.022, ATTESA[3][1] + 0.3, 1.86), 0.5, "-x", bordo="oro")
    foglio(M, "manifesto0", (x - 0.022, ATTESA[0][1] - 0.28, 1.86), 0.5, "-x", bordo="oro")
    F.presa(M, (x, ATTESA[3][1] + 0.5, 0.3), "-x", 2, "porcellana")


def appendiabiti(M, x, y):
    tornito("appendiabiti_base", [(0.2, 0), (0.21, 0.012), (0.2, 0.03), (0.06, 0.05), (0.026, 0.07), (0.022, 0.5), (0.03, 0.52), (0.02, 0.55), (0.018, 1.6), (0.03, 1.64), (0.02, 1.7), (0.032, 1.76), (0.0005, 1.79)], M["noce_scuro"], T(x, y, 0), 18)
    for k in range(6):
        a = k * math.tau / 6 + 0.2
        c, s = math.cos(a), math.sin(a)
        z = 1.66 - 0.1 * (k % 2)
        tubo("appendiabiti_gancio", [(x + 0.01 * c, y + 0.01 * s, z - 0.06), (x + 0.1 * c, y + 0.1 * s, z - 0.07), (x + 0.15 * c, y + 0.15 * s, z - 0.02), (x + 0.16 * c, y + 0.16 * s, z + 0.05)], [0.01, 0.009, 0.008, 0.008], M["noce"], 7)
        palla("appendiabiti_pomo", (x + 0.16 * c, y + 0.16 * s, z + 0.058), 0.015, M["noce"], 1, 8, 5)
    # una coppola dimenticata
    tornito("coppola", [(0.1, 0), (0.118, 0.012), (0.125, 0.035), (0.1, 0.062), (0.05, 0.075), (0.0005, 0.078)], M["spugna_blu"], T(x - 0.1, y + 0.1, 1.68, 0.35, -0.3), 20)


# ------------------------------------------------------------------ il fondo: cassa, lavatesta, retro

def cassa(M, r):
    x0, x1, y0, y1 = CASSA
    xc, yc, h = (x0 + x1) / 2, (y0 + y1) / 2, 0.98
    box("banco_corpo", (xc, yc, 0.08), (x1 - x0 - 0.06, y1 - y0 - 0.08, h - 0.12), M["bordo"])
    box("banco_zoccolo", (xc, yc, 0), (x1 - x0 - 0.12, y1 - y0 - 0.14, 0.08), M["gomma"])
    for k in range(3):                                                 # specchiature col filo d'oro
        w = (x1 - x0 - 0.14) / 3
        x = x0 + 0.07 + (k + 0.5) * w
        for a, b, c, d in ((x, 0.17, w - 0.08, 0.012), (x, 0.84, w - 0.08, 0.012), (x - (w - 0.08) / 2, 0.17, 0.012, 0.68), (x + (w - 0.08) / 2, 0.17, 0.012, 0.68)):
            box("banco_filo", (a, y0 + 0.037, b), (c, 0.008, d), M["oro"])
    F.tondo("fig_stemma", (xc, y0 + 0.036, 0.51), 0.13, M["fogli"], "-y", riq("forbici"), 32)
    box("banco_piano", (xc, yc, h - 0.04), (x1 - x0, y1 - y0, 0.04), M["marmo"])
    c = x1 - 0.35                                                      # il registratore, di chi serve (+y)
    box("cassa_base", (c, yc + 0.02, h), (0.36, 0.34, 0.1), M["smalto"])
    steso(M, "tasti", c, yc + 0.09, h + 0.103, 0.24, 0.15, math.pi)
    box("cassa_display", (c, yc - 0.08, h + 0.1), (0.2, 0.06, 0.13), M["smalto"])
    for v, d in (("-y", -0.0315), ("+y", 0.0315)):
        quadro("fig_cassa", (c, yc - 0.08 + d, h + 0.175), 0.17, 0.1, M["accesi"], v, riq("cassa"))
    steso(M, "quaderno", xc - 0.05, yc + 0.03, h + 0.004, 0.24, 0.18, math.pi + 0.12)
    F.penne(M, xc + 0.17, yc + 0.11, h, ("rosso", "blu_filo", "gomma"), "verde_bot")
    for k, q in enumerate((0, 2, 3)):                                  # in vendita, accanto
        boccia(M, q, x0 + 0.14 + k * 0.095, yc - 0.06 + 0.05 * (k % 2), h, 0.036, 0.16, ("oro", "gomma")[k % 2], 0.5 + k, k % 2)
    tornito("piattino", [(0.07, 0), (0.085, 0.012), (0.08, 0.014), (0.0005, 0.006)], M["cromo"], T(xc - 0.24, yc - 0.1, h), 20)      # le mance
    for k in range(5):
        cilindro("moneta", (xc - 0.24 + 0.03 * math.cos(k * 1.9), yc - 0.1 + 0.03 * math.sin(k * 1.9), h + 0.009 + 0.002 * k), 0.012, 0.002, M["oro" if k % 2 else "cromo"], lati=12)
    # sul muro di fondo: il nome, il listino, il credito
    foglio(M, "nome", ((CASSA[0] + CASSA[1]) / 2, Y - 0.036, 2.5), 1.9, "-y", bordo="oro")
    foglio(M, "listino", (1.98, Y - 0.032, 1.76), 0.64, "-y", bordo="noce", cornice=0.03)
    x = 1.1                                                            # la mensola dei prodotti
    for z in (1.5, 1.86):
        box("scaffaletto", (x, Y - 0.1, z), (0.82, 0.18, 0.022), M["noce"])
        for k in range(8):
            boccia(M, (k * 5 + int(z * 2)) % 6, x - 0.35 + k * 0.1, Y - 0.1 - 0.012 * (k % 2), z + 0.022, 0.031 + 0.003 * (k % 3), 0.13 + 0.025 * ((k * 3) % 3), ("oro", "gomma", "blu_filo")[k % 3], k * 0.7, (k // 2) % 2)
    for s in (-1, 1):
        box("scaffaletto_fianco", (x + s * 0.42, Y - 0.1, 1.44), (0.022, 0.18, 0.72), M["noce"])
    box("scaffaletto_cielo", (x, Y - 0.1, 2.14), (0.86, 0.19, 0.022), M["noce"])
    box("credenza", (1.5, Y - 0.17, 0.0), (1.8, 0.32, 0.9), M["bordo"])
    box("credenza_piano", (1.5, Y - 0.175, 0.9), (1.84, 0.35, 0.03), M["noce"])
    for k in range(4):
        x = 1.5 - 0.675 + k * 0.45
        box("credenza_anta", (x, Y - 0.335, 0.08), (0.42, 0.014, 0.78), M["smalto"])
        tornito("pomello", [(0.006, 0), (0.006, 0.01), (0.013, 0.016), (0.011, 0.025), (0.0005, 0.027)], M["oro"], T(x + (0.16 if k % 2 == 0 else -0.16), Y - 0.342, 0.55, math.pi / 2), 12)
    asciugamano(M, 0.85, Y - 0.17, 0.93, 6, ("spugna", "spugna_blu", "spugna"), 0, 0.3, 0.2)
    asciugamano(M, 1.2, Y - 0.17, 0.93, 3, ("spugna_rossa", "spugna"), 0, 0.28, 0.2)
    foglio(M, "credito", (0.95, CASSA[2] - 0.0, h + 0.09), 0.3, "-y", bordo="noce", sp=0.012, cornice=0.008)


def lavatesta(M):
    """In fondo a sinistra: il lavandino di porcellana col rubinetto, lo scaldabagno, gli asciugamani al muro, lo specchietto."""
    x, y = -2.05, Y - 0.27
    tornito("colonnina", [(0.13, 0), (0.12, 0.03), (0.075, 0.12), (0.07, 0.55), (0.1, 0.68)], M["porcellana"], T(x, y + 0.04, 0), 20)
    bm = bmesh.new()                                                   # la vasca: tonda schiacciata, col bordo rovesciato
    prof = [(0.1, 0.66), (0.2, 0.72), (0.275, 0.82), (0.29, 0.86), (0.285, 0.875), (0.25, 0.872), (0.235, 0.85), (0.19, 0.78), (0.1, 0.735), (0.02, 0.73)]
    n = 28
    anelli = [[bm.verts.new((x + rr * 1.08 * math.cos(a * math.tau / n), y - 0.03 + rr * 0.84 * math.sin(a * math.tau / n), z)) for a in range(n)] for rr, z in prof]
    for a, b in zip(anelli, anelli[1:]):
        for k in range(n):
            bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k])).smooth = True
    bm.faces.new(anelli[-1])
    me = bpy.data.meshes.new("vasca")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["porcellana"])
    _comune._collega(bpy.data.objects.new("vasca", me))
    tornito("scarico", [(0.022, 0.7315), (0.02, 0.734), (0.0005, 0.7335)], M["cromo"], T(x, y - 0.03, 0), 14)
    yr = Y - 0.045
    box("lavandino_dietro", (x, Y - 0.05, 0.8), (0.5, 0.09, 0.085), M["porcellana"])
    tornito("rubinetto_base", [(0.026, 0), (0.024, 0.02), (0.016, 0.03), (0.015, 0.1)], M["cromo"], T(x, yr - 0.01, 0.885), 14)
    tubo("rubinetto", [(x, yr - 0.01, 0.97), (x, yr - 0.03, 1.08), (x, yr - 0.1, 1.12), (x, yr - 0.17, 1.08), (x, yr - 0.18, 1.03)], [0.012, 0.012, 0.011, 0.011, 0.012], M["cromo"], 10)
    for s, c in ((-1, "rosso"), (1, "blu_filo")):
        tornito("manopola", [(0.015, 0), (0.012, 0.03), (0.024, 0.035), (0.026, 0.05), (0.018, 0.058)], M["cromo"], T(x + s * 0.13, yr - 0.01, 0.885), 12)
        tornito("manopola_bollo", [(0.01, 0.058), (0.0005, 0.06)], M[c], T(x + s * 0.13, yr - 0.01, 0.885), 10)
    boccia(M, 4, x - 0.2, yr - 0.005, 0.885, 0.027, 0.16, "gomma", 0.6, 1)
    # lo scaldabagno
    tornito("scaldabagno", [(0.04, 1.84), (0.16, 1.85), (0.19, 1.88), (0.19, 2.42), (0.16, 2.45), (0.04, 2.46)], M["porcellana"], T(x, Y - 0.2, 0), 26)
    for s in (-1, 1):
        tubo("scaldabagno_tubo", [(x + s * 0.06, Y - 0.2, 1.85), (x + s * 0.06, Y - 0.1, 1.7), (x + s * 0.06, Y - 0.03, 1.5), (x + s * 0.06, Y - 0.03, 1.0)], [0.009] * 4, M["cromo"], 7)
    N.palla("spia", (x + 0.09, Y - 0.365, 1.95), 0.009, M["neon_verde"], 1, 8, 4)
    # il portasciugamani: due teli appesi
    for k, (yy, c) in enumerate(((2.5, "spugna"), (2.86, "spugna_blu"))):
        tubo("portasciugamani", [(-X + 0.01, yy - 0.15, 1.28), (-X + 0.07, yy - 0.15, 1.28), (-X + 0.07, yy + 0.15, 1.28), (-X + 0.01, yy + 0.15, 1.28)], [0.008] * 4, M["cromo"], 7)
        for s, q in ((0.014, 0.56), (-0.014, 0.42)):
            box("telo", (-X + 0.07 + s, yy, 1.29 - q), (0.01, 0.25, q), M[c])
        box("telo_piega", (-X + 0.07, yy, 1.287), (0.038, 0.25, 0.012), M[c])
        box("telo_riga", (-X + 0.0905, yy, 0.79), (0.0025, 0.25, 0.02), M["spugna_rossa" if k == 0 else "spugna"])
    foglio(M, "regole", (-X + 0.03, 2.68, 1.86), 0.62, "+x", bordo="noce", cornice=0.02)
    F.cestino(M, -1.42, Y - 0.2, "bordo", 0.13, 0.3)


def retro(M):
    """Il vano del retro: buio, con la tenda a fili di perline."""
    x0, x1, alto = -0.98, -0.1, 2.1
    quadro("retro_buio", ((x0 + x1) / 2, Y - 0.012, alto / 2), x1 - x0, alto, M["buio"], "-y")
    for a in (x0 - 0.045, x1 + 0.045):
        box("retro_stipite", (a, Y - 0.03, 0), (0.09, 0.06, alto + 0.09), M["bordo"])
    box("retro_stipite", ((x0 + x1) / 2, Y - 0.03, alto), (x1 - x0, 0.06, 0.09), M["bordo"])
    tubo("retro_asta", [(x0, Y - 0.05, alto - 0.03), (x1, Y - 0.05, alto - 0.03)], [0.009, 0.009], M["oro"], 8)
    n = 21
    for k in range(n):
        x = x0 + 0.02 + (x1 - x0 - 0.04) * k / (n - 1)
        z, c = alto - 0.035, 0
        while z > 0.07:
            h = 0.16
            m = ("bordo", "osso", "verde_bot", "osso", "oro", "osso")[(c + (k if k < n / 2 else n - 1 - k)) % 6]      # a punta di freccia
            giu = max(z - h, 0.05)
            tubo("perline", [(x, Y - 0.05, z), (x, Y - 0.05, (z + giu) / 2), (x, Y - 0.05, giu + 0.008)], [0.004, 0.0085, 0.004], M[m], 4)
            z -= h
            c += 1
    foglio(M, "diploma", (-0.54, Y - 0.03, 2.42), 0.46, "-y", bordo="oro", cornice=0.02)
    foglio(M, "calendario", (0.27, Y - 0.016, 1.72), 0.34, "-y")
    tornito("chiodo", [(0.006, 0), (0.0005, 0.01)], M["cromo"], T(0.27, Y, 1.965, math.pi / 2), 8)
    foglio(M, "gagliardetto", (0.27, Y - 0.018, 1.2), 0.2, "-y")


def ingresso_e_resto(M, r):
    for s, x in ((-1, -1.5), (1, 1.5)):                               # sul davanzale delle vetrine, visto da fuori e da dentro
        for k in range(4):
            boccia(M, (k + (s > 0) * 2) % 6, x + s * (k - 1.5) * 0.17, -Y - 0.06, N.VETRINA[2] + 0.04, 0.042, 0.19 + 0.03 * (k % 2), ("oro", "gomma")[k % 2], 0.2, k % 2)
    # il palo del barbiere, appeso al muro accanto alla vetrina: dentro è finto, quello che si vede da lontano è fuori (ingressi.py)
    px, py = -X + 0.13, -2.45
    for z, rr in ((1.52, 0.065), (2.06, 0.065)):
        tornito("palo_coppa", [(rr * 0.5, z - 0.03), (rr, z - 0.01), (rr, z + 0.02), (rr * 0.9, z + 0.03)], M["cromo"], T(px, py, 0), 20)
        box("palo_braccio", (-X + 0.05, py, z - 0.008), (0.1, 0.03, 0.02), M["cromo"])
    tornito("palo", [(0.05, 1.54), (0.05, 2.06)], M["accesi"], T(px, py, 0), 22, fascia("palo"))
    palla("palo_palla", (px, py, 2.13), 0.052, M["opale"], 1, 14, 9)
    foglio(M, "orari", (-X + 0.016, -2.86, 1.72), 0.34, "+x")
    appendiabiti(M, 2.42, -2.9)
    steso(M, "stuoia", 0, -Y + 0.5, 0.008, 0.9, 0.54)
    # la scopa nell'angolo, la paletta e il mucchietto di capelli
    q = T(-2.45, -2.95, 0, math.radians(-7), math.radians(-8), 0.5)
    gira(tubo("scopa_manico", [(0, 0, 0.1), (0, 0, 1.3)], [0.011, 0.011], M["setole"], 8), q)
    gira(box("scopa_testa", (0, 0, 0.07), (0.3, 0.05, 0.05), M["bordo"]), q)
    gira(box("scopa_setole", (0, 0, 0), (0.29, 0.045, 0.075), M["setole"]), q)
    for (x, y), quanti, largo in ((POLTRONE[0], 46, 0.5), (POLTRONE[1], 30, 0.5), ((-2.2, -2.62), 50, 0.1)):
        for _ in range(quanti):                                       # le ciocche per terra
            a, d = r.uniform(0, math.tau), largo * math.sqrt(r.uniform(0.35 if largo > 0.2 else 0, 1))
            cx, cy, v, l = x + d * math.cos(a), y + d * math.sin(a), r.uniform(0, math.tau), r.uniform(0.015, 0.035)
            z = 0.004 if largo > 0.2 else r.uniform(0.004, 0.028 * (1.1 - d / largo))
            tubo("ciocca", [(cx - l * math.cos(v), cy - l * math.sin(v), z), (cx + 0.3 * l * math.sin(v), cy - 0.3 * l * math.cos(v), z + 0.003), (cx + l * math.cos(v), cy + l * math.sin(v), z)], [0.0012, 0.0032, 0.0008], M["capelli"], 3)
    F.orologio(M, (-0.54, Y - 0.0, 2.9), "-y", 0.15, (10, 9), "bordo")
    F.interruttore(M, (2.62, -Y, 1.15), "+y", 3, "porcellana")


def zoccolo(M):
    """Le piastrelle bianche fino a un metro e 36, col listello bordò sopra."""
    sp = 0.008
    for nome, c, d in (("dx", (X - sp / 2, 0, 0.1), (sp, 2 * Y, ZOCCOLO - 0.1)), ("sx", (-X + sp / 2, 0, 0.1), (sp, 2 * Y, ZOCCOLO - 0.1)), ("fondo", (0, Y - sp / 2, 0.1), (2 * X, sp, ZOCCOLO - 0.1))):
        uv_cubo(box("parete_piastrelle_" + nome, c, d, M["mattonelle"]), 0.8)
    for c, d in (((X - 0.009, 0, ZOCCOLO), (0.018, 2 * Y, 0.05)), ((-X + 0.009, 0, ZOCCOLO), (0.018, 2 * Y, 0.05)), ((0, Y - 0.009, ZOCCOLO), (2 * X, 0.018, 0.05))):
        box("listello", c, d, M["bordo"])


def interno(M):
    r = random.Random(61)
    N.guscio({**M, "legno": M["bordo"], "fascia": M["bordo"], "verde": M["bordo"]}, True)
    for ob in bpy.data.objects:
        if ob.name.startswith("pavimento"):
            uv_cubo(ob, 1.2)
    quadro("uscita_scritta", (0, -Y + 0.0565, N.VETRINA[3] + 0.18), 0.42, 0.1575, M["accesi"], "+y", riq("uscita"))
    x0, x1, _, z1 = N.VETRINA
    quadro("strada", ((x0 + x1) / 2, -Y - 0.1, z1 / 2), x1 - x0, z1, M["strada"], "+y", (0, 0, 1, 1))
    zoccolo(M)
    parete_specchi(M, r)
    for k, (x, y) in enumerate(POLTRONE):
        poltrona(M, x, y, k == 1)
    attesa(M, r)
    cassa(M, r)
    lavatesta(M)
    retro(M)
    ingresso_e_resto(M, r)
    F.smussa(salta=("rivista", "pettine", "tosatrice_dente", "listello"))
    TB.vesti(M, F.FINITI)
    LM.lucida(M, {"cementine": (0.05, 0.14, 0, 0.3), "mattonelle": (0.055, 0.1, 0, 0.6), "specchio": (0.9, 0.02, 1, 0), "fogli": (0.03, 0.4, 0, 0), "accesi": (0.04, 0.1, 0, 0), "pelle": (0.05, 0.3, 0, 0), "smalto": (0.05, 0.16, 0, 0.05),
                  "porcellana": (0.06, 0.08, 0, 0), "marmo": (0.05, 0.08, 0, 0), "barbicida": (0.06, 0.06, 0, 0), "vetro_boccia": (0.07, 0.06, 0, 0), "bordo": (0.045, 0.28, 0, 0.1), "oro": (0.6, 0.22, 1, 0), "buio": (0, 1, 0, 0)})


CALDO = TB.CALDO
LUCI = [((x, y, 2.36), 44, CALDO) for x, y in ((0, -1.7), (0, 1.0))] + [((-X + 0.2, y + s * 0.55, 1.64), 7, (1.0, 0.92, 0.76)) for _, y in POLTRONE for s in (-1, 1)] \
    + [((1.5, 2.55, 2.2), 12, CALDO), ((-1.9, 2.6, 2.3), 10, CALDO), ((0, -2.95, 1.7), 26, (0.86, 0.93, 1.0))]
VEDUTE = (((0.55, -3.0, 1.62), (-0.7, 2.0, 1.15), 16), ((0.9, 1.3, 1.6), (-2.5, -0.9, 1.15), 18), ((-0.7, -0.2, 1.6), (2.6, -0.7, 1.15), 17), ((0.0, -0.4, 1.6), (0.6, 3.2, 1.45), 17), ((-0.9, 0.2, 1.55), (-2.2, 3.0, 1.25), 17),
          ((-1.5, -0.8, 1.42), (-2.75, -0.95, 1.05), 20))

def in_mano():
    """Quello che Mesciu Rafeli tiene nella destra (Missions/Barbiere.cs): origine fra le dita, le lame verso +y, di piatto."""
    for nome, fa in (("barbiere_forbici", lambda M: forbici(M, T(0, 0.055, 0), 0.19, 20)), ("barbiere_macchinetta", lambda M: macchinetta(M, T(0, 0.03, -0.019)))):
        nuova_scena()
        _comune._materiali.clear()
        fa(tavolozza())
        TB.collega_texture()
        esporta_prop(nome)


def paralumi():
    """Sopra i paralumi la luce non arriva e a schermo sembrano neri: un filo di luce a mano, più sui fianchi che in cima. Cambia solo il JSON."""
    import json
    f = os.path.join(apri_stanze.PROPS, NOME + ".json")
    d = json.load(open(f, encoding="utf-8"))
    for p in d["parts"]:
        y = p["v"][1::3]
        if d["materials"][p["m"]]["name"] == "bar_bordo" and min(y) > 2.4 and max(y) < 2.7:
            p.pop("uv2", None)
            p["c"] = [round(k * (84 - 22 * max(0, n))) for n in p["n"][1::3] for k in (1, 0.95, 0.86)]
    json.dump(d, open(f, "w", encoding="utf-8"), separators=(",", ":"))


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if "--paralumi" in args:
        paralumi()
        sys.exit()
    if "--in-mano" in args:
        in_mano()
        sys.exit()
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    print("TRIANGOLI", N.dividi())
    TB.collega_texture()
    bpy.data.objects["uscita"].visible_diffuse = False
    LM.cuoci("barbiere", LUCI, (X, N.ALTA + 0.97, Y), *((16, 512) if "--piccole" in args else (32, 1024) if "--medie" in args else (96, 2048)))
    esporta_prop(NOME)
    apri_stanze.apri(NOME)                                              # la porta vera la mette il gioco: World/StanzeVere.cs
    paralumi()
    finta = os.path.join(apri_stanze.PROPS, NOME + "_porta.json")       # la porta ferma serve solo alle stanze della Gym
    if os.path.exists(finta):
        os.remove(finta)
    if "--senza-anteprima" not in args:
        LM.anteprima()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(() if "--senza-viste" in args else VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"{NOME}_{k + 1}", da, verso, lente, [], 16, 1280, 720)
