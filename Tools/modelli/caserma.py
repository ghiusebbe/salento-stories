"""
Interno della Compagnia Carabinieri di Galatina (oggetto unico "caserma_interno"): ci si entra a piedi dal portone (World/StanzeVere.cs). Una sala sola,
7,2 x 6,6 m, alta 3: a sinistra la bacheca delle taglie e la cella (aperta: da lì si riparte dopo un arresto), in fondo a destra la scrivania del
Maresciallo Greco, davanti lo sportello delle denunce e le sedie di chi aspetta. Il palazzo è di caserme.py; il varco nel portone lo taglia il gioco.

Greco, il piantone e chi aspetta li mette il gioco (campo "interno" del luogo, da Tools/sorgenti/caserme.json); gli ingombri sono ripetuti in
World/StanzaFerma.cs, la cella in StanzeVere: si cambiano insieme. Estintore di Poly Haven (CC0), con officina.arredo.

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y. In Unity (x, z, y).

    python3 Tools/modelli/caserma_texture.py
    git lfs pull --include="Tools/ref_models/polyhaven/korean_fire_extinguisher_01/**"
    blender -b -t 4 --python Tools/modelli/caserma.py                     # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/caserma.py -- --piccole -v1    # solo la prima veduta, in fretta
"""
import json
import math
import os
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
import radio as R  # noqa: E402
import caserma_texture as CT  # noqa: E402
from _comune import box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo, uv_cubo  # noqa: E402
from ferramenta import gira  # noqa: E402
from negozio import T, quadro, tornito  # noqa: E402

NOME = "caserma_interno"
X, Y, ALTA = 3.6, 3.3, 3.0
VANO, VANO_ALTO = 1.0, 2.42                                           # il portone: mezza larghezza e altezza
CELLA_X, CELLA_Y = -1.3, 1.0                                          # le due sbarrate
NEON = [(x, y) for x in (-1.9, 1.9) for y in (-1.7, 1.55)]


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"filo": (40, 62, 92), "ferro": (62, 66, 72), "sbarre": (76, 84, 92), "blu_arma": (22, 36, 84), "plastica": (34, 34, 38),
                 "sedia": (30, 62, 122), "cartone": (190, 148, 96), "pelle": (74, 44, 34), "avorio": (222, 218, 202), "lana": (124, 104, 74), "tasti": (58, 58, 64), "acqua": (150, 196, 222), "pelle_blu": (30, 46, 92), "rosso_filo": (196, 40, 34), "verde_lampada": (28, 92, 62)}.items():
        M[k] = F.tessuto("cas_" + k, v) if k == "lana" else F.vernice("cas_" + k, v) if k in ("cartone", "sbarre", "sedia") else materiale("cas_" + k, srgb(*v))
    for k, v in {"smalto": (94, 122, 132), "muro": (236, 228, 206), "soffitto": (240, 238, 230), "schedario": (132, 142, 138)}.items():      # pennellate vere
        M[k] = F.vernice("cas_t_" + k, v)
    M["fogli"] = N.tex("cas_t_fogli", "cas_fogli")
    M["accesi"] = N.tex("neon_cas_fogli", "cas_fogli")
    M["graniglia"] = N.tex("cas_t_graniglia", "cas_graniglia")
    M["pannelli"] = N.tex("cas_t_pannelli", "uvs_soffitto")
    M["bandiere"] = N.tex("cas_t_bandiere", "cas_bandiere")
    M["presidente"] = N.tex("cas_t_presidente", "cas_presidente")
    M["nastro"] = F.tessuto("cas_nastro", (44, 108, 190))
    return M


def riq(nome, dentro=0.6):
    x, y, w, h = CT.POSTI[nome]
    return ((x + dentro) / 1024, 1 - (y + h - dentro) / 512, (x + w - dentro) / 1024, 1 - (y + dentro) / 512)


def foglio(M, nome, centro, l, verso, h=None, bordo=None, mat="fogli", sp=0.02):
    _, _, w, a = CT.POSTI[nome]
    h = h or l * a / w
    if bordo:
        dx, dy = {"-y": (0, 1), "+y": (0, -1), "+x": (-1, 0), "-x": (1, 0)}[verso]
        box("tavoletta", (centro[0] + dx * (sp / 2 + 0.002), centro[1] + dy * (sp / 2 + 0.002), centro[2] - h / 2 - 0.015), (sp if dx else l + 0.03, sp if dy else l + 0.03, h + 0.03), M[bordo])
    return quadro("fig_" + nome, centro, l, h, M[mat], verso, riq(nome))


# ------------------------------------------------------------------ la sala

def guscio(M):
    """Pavimento, pareti a due colori con la riga in mezzo, soffitto coi neon; il portone è un vano: le ante le mette il gioco."""
    uv_cubo(box("pavimento", (0, 0, -0.3), (2 * X + 0.6, 2 * Y + 0.6, 0.3), M["graniglia"]), 0.8)
    uv_cubo(box("soffitto", (0, 0, ALTA), (2 * X + 0.6, 2 * Y + 0.6, 0.2), M["pannelli"]), 1.2)
    for s in (-1, 1):                                                 # il profilo del controsoffitto lungo i muri
        box("profilo", (s * (X - 0.012), 0, ALTA - 0.02), (0.024, 2 * Y, 0.02), M["avorio"])
        box("profilo", (0, s * (Y - 0.012), ALTA - 0.02), (2 * X - 0.05, 0.024, 0.02), M["avorio"])
    bocchetta(M, 0.3, 0.3)
    tornito("rilevatore", [(0.0005, -0.045), (0.022, -0.044), (0.03, -0.036), (0.032, -0.026), (0.05, -0.02), (0.055, -0.008), (0.055, 0)], M["avorio"], T(0.3, -1.5, ALTA), 24)
    box("rilevatore_spia", (0.338, -1.5, ALTA - 0.026), (0.006, 0.006, 0.006), M["neon_verde"])
    for z0, z1, m in ((0, 1.35, "smalto"), (1.35, 1.39, "filo"), (1.39, ALTA, "muro")):
        d = 0.004 if m == "filo" else 0
        for s in (-1, 1):
            box("parete", (s * (X + 0.15 - d), 0, z0), (0.3, 2 * Y + 0.6, z1 - z0), M[m])
            a = (VANO + X) / 2
            box("parete_ingresso", (s * a, -Y - 0.15 + d, z0), (X - VANO, 0.3, z1 - z0), M[m])
        box("parete_fondo", (0, Y + 0.15 - d, z0), (2 * X, 0.3, z1 - z0), M[m])
    box("parete_sopra", (0, -Y - 0.15, VANO_ALTO), (2 * VANO, 0.3, ALTA - VANO_ALTO), M["muro"])
    for s in (-1, 1):
        box("battiscopa", (s * (X - 0.01), 0, 0), (0.02, 2 * Y, 0.1), M["filo"])
        box("battiscopa", (s * (VANO + 0.06 + X) / 2, -Y + 0.01, 0), (X - VANO - 0.06, 0.02, 0.1), M["filo"])
        box("cornice_porta", (s * (VANO + 0.035), -Y + 0.02, 0), (0.07, 0.04, VANO_ALTO + 0.07), M["blu_arma"])
    box("cornice_sopra", (0, -Y + 0.02, VANO_ALTO), (2 * VANO, 0.04, 0.07), M["blu_arma"])
    box("battiscopa", (0, Y - 0.01, 0), (2 * X, 0.02, 0.1), M["filo"])
    box("uscita", (0, -Y + 0.03, VANO_ALTO + 0.15), (0.5, 0.05, 0.19), M["neon_verde"])
    foglio(M, "uscita", (0, -Y + 0.058, VANO_ALTO + 0.245), 0.5, "+y", 0.19, mat="accesi")
    for x, y in NEON:
        box("plafoniera", (x, y, ALTA - 0.05), (1.3, 0.3, 0.05), M["avorio"])
        for s in (-0.07, 0.07):
            box("tubo", (x, y + s, ALTA - 0.075), (1.22, 0.035, 0.026), M["neon"])
            for q in (-1, 1):
                box("portatubo", (x + q * 0.625, y + s, ALTA - 0.085), (0.03, 0.045, 0.036), M["avorio"])


def bocchetta(M, x, y):
    """L'aria condizionata: un pannello da 60 con le alette."""
    box("bocchetta_fondo", (x, y, ALTA - 0.004), (0.54, 0.54, 0.004), M["ferro"])
    for k in range(4):
        a = 0.58 - k * 0.14
        for s in (-1, 1):
            for c, d in (((x, y + s * a / 2, ALTA - 0.022), (a + 0.02, 0.02, 0.018)), ((x + s * a / 2, y, ALTA - 0.022), (0.02, a - 0.02, 0.018))):
                box("bocchetta_aletta", c, d, M["avorio"])


def boccione(M, x, y):
    """Il distributore dell'acqua, di spalle al muro di sinistra: i due rubinetti, la vaschetta, la pila dei bicchieri."""
    m = T(x, y, 0, 0, 0, math.pi / 2)                                 # il davanti (-y) guarda verso +x
    gira(box("boccione_corpo", (0, 0, 0.03), (0.31, 0.31, 0.93), M["avorio"]), m)
    gira(box("boccione_base", (0, 0, 0), (0.27, 0.27, 0.03), M["plastica"]), m)
    gira(box("boccione_vano", (0, -0.157, 0.62), (0.25, 0.006, 0.24), M["plastica"]), m)
    gira(box("boccione_vaschetta", (0, -0.19, 0.6), (0.2, 0.08, 0.025), M["plastica"]), m)
    for k in range(7):
        gira(box("boccione_griglia", (-0.084 + k * 0.028, -0.19, 0.625), (0.007, 0.07, 0.003), M["acciaio"]), m)
    for s, t in ((-1, "rosso_filo"), (1, "nastro")):
        gira(tubo("boccione_rubinetto", [(s * 0.055, -0.15, 0.81), (s * 0.055, -0.2, 0.81), (s * 0.055, -0.205, 0.775)], [0.012, 0.013, 0.01], M["avorio"], 10), m)
        gira(box("boccione_leva", (s * 0.055, -0.205, 0.823), (0.02, 0.042, 0.01), M[t]), m)
    gira(box("boccione_sportello", (0, -0.1575, 0.08), (0.27, 0.005, 0.48), M["avorio"]), m)
    gira(box("boccione_maniglia", (0.1, -0.163, 0.47), (0.05, 0.01, 0.014), M["plastica"]), m)
    tornito("boccione_acqua", [(0.03, 0), (0.05, 0.02), (0.055, 0.05), (0.125, 0.1), (0.135, 0.13), (0.135, 0.2), (0.128, 0.215), (0.135, 0.23), (0.135, 0.3), (0.128, 0.315), (0.135, 0.33), (0.135, 0.38), (0.115, 0.405), (0.0005, 0.405)],
            M["acqua"], T(x, y, 0.95), 28)
    for k in range(9):                                                # i bicchieri, uno nell'altro, nel tubo di fianco
        tornito("boccione_bicchiere", [(0.024, 0), (0.035, 0.05), (0.037, 0.052)], M["bianco"], T(x + 0.03, y + 0.2, 0.62 + k * 0.014), 14)
    box("boccione_portabicchieri", (x + 0.03, y + 0.166, 0.6), (0.07, 0.02, 0.012), M["plastica"])
    gira(box("boccione_portabicchieri", (0, 0, 0), (0.085, 0.085, 0.01), M["plastica"]), T(x + 0.03, y + 0.2, 0.608))


def cella(M):
    """Nell'angolo a sinistra in fondo: due pareti di sbarre, il cancello scorrevole aperto, la branda, lo sgabello, le scritte sul muro."""
    alto, r = ALTA, 0.0125

    def sbarrata(a, b, fisso, lungo_x, z1=alto):
        n = round((b - a) / 0.118)
        for k in range(n + 1):
            q = a + (b - a) * k / n
            cilindro("sbarra", (q, fisso, 0) if lungo_x else (fisso, q, 0), r, z1, M["sbarre"], lati=8)
        for z in (0.1, 1.05, 2.1, z1 - 0.06):
            box("traversa_cella", ((a + b) / 2, fisso, z) if lungo_x else (fisso, (a + b) / 2, z), (b - a, 0.012, 0.05) if lungo_x else (0.012, b - a, 0.05), M["sbarre"])
    porta0, porta1 = -2.62, -1.78                                      # il vano del cancello
    sbarrata(-X + 0.06, porta0, CELLA_Y, True)
    sbarrata(porta1, CELLA_X, CELLA_Y, True)
    sbarrata(CELLA_Y, Y - 0.06, CELLA_X, False)
    for x in (porta0, porta1, CELLA_X):
        box("montante_cella", (x, CELLA_Y, 0), (0.05, 0.05, alto), M["sbarre"])
        box("piastra_cella", (x, CELLA_Y, 0), (0.12, 0.12, 0.008), M["sbarre"])      # imbullonato a terra
        for sx in (-1, 1):
            for sy in (-1, 1):
                cilindro("bullone", (x + sx * 0.045, CELLA_Y + sy * 0.045, 0.008), 0.008, 0.007, M["acciaio"], lati=6)
    n = 6
    for k in range(n + 1):                                            # sopra il cancello
        cilindro("sbarra", (porta0 + (porta1 - porta0) * k / n, CELLA_Y, 2.12), r, alto - 2.12, M["sbarre"], lati=8)
    box("architrave_cella", ((porta0 + porta1) / 2, CELLA_Y, 2.1), (porta1 - porta0, 0.05, 0.05), M["sbarre"])
    box("binario_cella", (-2.63, CELLA_Y - 0.05, 2.13), (1.9, 0.03, 0.05), M["ferro"])
    a, b, yc = -X + 0.1, -X + 0.1 + 0.88, CELLA_Y - 0.055             # il cancello, tutto aperto verso il muro
    for k in range(8):
        cilindro("cancello", (a + (b - a) * k / 7, yc, 0.03), r, 2.08, M["sbarre"], lati=8)
    for z in (0.03, 1.0, 2.07):
        box("cancello_traversa", ((a + b) / 2, yc, z), (b - a, 0.014, 0.05), M["sbarre"])
    box("serratura", (b - 0.05, yc, 0.9), (0.11, 0.04, 0.2), M["ferro"])
    F.serratura(M, (b - 0.05, yc - 0.021, 0.99), "-y")
    F.maniglia(M, (b - 0.05, yc - 0.021, 1.065), "-y", 0.06)
    for x in (b - 0.095, b - 0.005):
        for z in (0.915, 1.085):
            F.vite(M, (x, yc - 0.02, z), "-y")
    for x in (a + 0.12, b - 0.12):                                    # le carrucole sul binario
        cilindro("carrucola_staffa", (x, yc, 2.08), 0.012, 0.07, M["ferro"], lati=6)
        gira(tornito("carrucola", [(0.028, -0.008), (0.022, 0), (0.028, 0.008), (0.0005, 0.009)], M["acciaio"], T(0, 0, 0, math.pi / 2), 12), T(x, yc - 0.018, 2.155))
    # muro graffiato, dentro
    box("intonaco_cella", ((-X + CELLA_X) / 2, Y - 0.006, 1.39), (CELLA_X + X, 0.012, 0.01), M["filo"])
    foglio(M, "cella", ((-X + CELLA_X) / 2, Y - 0.008, 1.78), CELLA_X + X - 0.1, "-y", 0.76)
    # branda di ferro attaccata al fondo
    x0, x1, y0, y1, h = -X + 0.1, CELLA_X - 0.18, Y - 0.82, Y - 0.05, 0.42
    for x in (x0, x1):
        for y in (y0, y1):
            box("branda_gamba", (x, y, 0), (0.035, 0.035, h), M["ferro"])
        box("branda_testa", (x, (y0 + y1) / 2, h - 0.03), (0.035, y1 - y0, 0.035), M["ferro"])
    for y in (y0, y1):
        box("branda_lato", ((x0 + x1) / 2, y, h - 0.03), (x1 - x0, 0.03, 0.045), M["ferro"])
    box("materasso", ((x0 + x1) / 2, (y0 + y1) / 2, h), (x1 - x0 - 0.04, y1 - y0 - 0.02, 0.11), M["lana"])
    quadro("materasso_sopra", (0, 0, 0), x1 - x0 - 0.04, y1 - y0 - 0.02, M["fogli"], "-y", riq("materasso")).data.transform(T((x0 + x1) / 2, (y0 + y1) / 2, h + 0.1115, -math.pi / 2))
    quadro("materasso_fronte", ((x0 + x1) / 2, y0 + 0.0085, h + 0.055), x1 - x0 - 0.04, 0.11, M["fogli"], "-y", riq("materasso"))
    c = box("cuscino", (x0 + 0.24, (y0 + y1) / 2, h + 0.11), (0.38, 0.56, 0.09), M["avorio"])
    mod = c.modifiers.new("tondo", "BEVEL")
    mod.width, mod.segments = 0.04, 2
    bpy.context.view_layer.update()
    c.data = bpy.data.meshes.new_from_object(c.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    c.modifiers.clear()
    box("coperta", (x1 - 0.3, (y0 + y1) / 2, h + 0.112), (0.44, y1 - y0 - 0.06, 0.06), M["lana"])
    tornito("secchio", [(0.11, 0), (0.14, 0.27), (0.148, 0.27), (0.13, 0.03), (0.001, 0.03)], M["acciaio"], T(-X + 0.24, 1.3, 0), 16)
    tubo("secchio_manico", [(-X + 0.24 + 0.145 * math.cos(a), 1.3, 0.27 + 0.1 * math.sin(a)) for a in [math.pi * k / 6 for k in range(7)]], [0.005] * 7, M["acciaio"], 5)


def scheda(M, x, y, rz, cassetti=4):
    """Uno schedario di metallo."""
    m = T(x, y, 0, 0, 0, rz)
    alto = 0.33 * cassetti
    gira(box("schedario", (0, 0, 0), (0.46, 0.56, alto + 0.03), M["schedario"]), m)
    for k in range(cassetti):
        gira(box("schedario_cassetto", (0, -0.287, 0.02 + k * 0.33), (0.42, 0.014, 0.31), M["schedario"]), m)
        z = 0.02 + k * 0.33
        gira(box("schedario_bordo", (0, -0.2955, z + 0.022), (0.37, 0.004, 0.266), M["schedario"]), m)
        gira(F.ferma(F.maniglia, M, (0, -0.297, z + 0.155), "-y", 0.11), m)
        gira(box("schedario_telaio", (0, -0.2985, z + 0.2), (0.108, 0.004, 0.05), M["acciaio"]), m)
        gira(box("schedario_targa", (0, -0.3005, z + 0.206), (0.094, 0.004, 0.038), M["avorio"]), m)
        for q in range(2):
            gira(box("schedario_scritta", (-0.006 * q, -0.303, z + 0.228 - q * 0.012), (0.07 - 0.02 * q, 0.002, 0.004), M["plastica"]), m)
    gira(F.ferma(F.serratura, M, (0.18, -0.295, alto - 0.03), "-y", "acciaio"), m)
    return alto + 0.03


def computer(M, x, y, z, rz, schermo):
    """Schermo piatto, tastiera e mouse: chi lo usa sta dalla parte di -y prima di girarlo."""
    m = T(x, y, z, 0, 0, rz)
    gira(box("schermo_piede", (0, 0.06, 0), (0.22, 0.15, 0.012), M["plastica"]), m)
    gira(box("schermo_collo", (0, 0.09, 0), (0.05, 0.03, 0.2), M["plastica"]), m)
    gira(box("schermo", (0, 0.055, 0.1), (0.45, 0.035, 0.31), M["plastica"]), m)
    gira(box("schermo_schiena", (0, 0.08, 0.15), (0.26, 0.03, 0.2), M["plastica"]), m)
    for k in range(6):                                                # le feritoie dietro
        gira(box("schermo_feritoia", (0, 0.0955, 0.2 + k * 0.02), (0.18, 0.002, 0.006), M["ferro"]), m)
    gira(box("schermo_spia", (0.19, 0.0365, 0.108), (0.012, 0.003, 0.004), M["neon_verde"]), m)
    gira(quadro("fig_schermo", (0, 0.036, 0.258), 0.42, 0.28, M["accesi"], "-y", riq(schermo)), m)
    gira(box("tastiera", (0, -0.17, 0), (0.42, 0.14, 0.018), M["avorio"]), m)
    for r, file in enumerate(((1.5, 5.5, 1.5, 1, 1, 1, 1.5), (2, *[1] * 11), (1.5, *[1] * 11, 1.5), (1.25, *[1] * 12), (1, *[1] * 13))):   # i tasti, uno per uno
        u = 0.285 / sum(file)
        q = -0.198
        for k, l in enumerate(file):
            gira(box("tasto", (q + l * u / 2, -0.222 + r * 0.021, 0.018), (l * u - 0.0035, 0.0175, 0.0065), M["plastica" if l > 1.2 and l < 3 else "tasti"]), m)
            q += l * u
    for r in range(5):
        for k in range(3):
            gira(box("tasto", (0.138 + k * 0.022, -0.222 + r * 0.021, 0.018), (0.0185, 0.0175, 0.0065), M["tasti"]), m)
    gira(N.palla("topo", (0, 0, 0), 0.05, M["avorio"], 0.5, 12, 7), m @ T(0.29, -0.16, 0.012) @ Matrix.Diagonal((0.62, 1, 1, 1)))
    gira(box("topo_rotella", (0.29, -0.195, 0.026), (0.007, 0.02, 0.008), M["plastica"]), m)
    gira(box("tappetino", (0.29, -0.15, 0), (0.18, 0.21, 0.003), M["blu_arma"]), m)


def telefono(M, x, y, z, rz):
    m = T(x, y, z, 0, 0, rz)
    gira(box("telefono", (0, 0, 0), (0.2, 0.19, 0.055), M["plastica"]), m)
    gira(box("cornetta", (-0.06, 0, 0.055), (0.05, 0.2, 0.035), M["plastica"]), m)
    for k in range(9):
        gira(box("telefono_tasto", (0.02 + k % 3 * 0.028, -0.04 + k // 3 * 0.03, 0.055), (0.018, 0.018, 0.006), M["avorio"]), m)
    for s in (-1, 1):                                                 # i due capi della cornetta
        gira(box("cornetta_capo", (-0.06, s * 0.078, 0.05), (0.058, 0.052, 0.034), M["plastica"]), m)
    gira(box("telefono_display", (0.045, 0.068, 0.055), (0.08, 0.026, 0.008), M["verde_lampada"]), m)
    ricciolo = [(-0.085 - 0.012 * math.cos(k * 1.57), -0.1 - 0.0045 * k, 0.014 + 0.011 * math.sin(k * 1.57)) for k in range(22)]
    gira(tubo("telefono_filo", ricciolo, [0.0028] * 22, M["plastica"], 5), m)


def greco(M):
    """In fondo a destra: la scrivania di noce, la poltrona, le bandiere, la targa; schedari e carta del Salento alla parete."""
    x0, x1, y0, y1, h = 0.75, 2.65, 1.3, 2.06, 0.76
    xc, yc = (x0 + x1) / 2, (y0 + y1) / 2
    box("scrivania_piano", (xc, yc, h - 0.045), (x1 - x0, y1 - y0, 0.045), M["noce_scuro"])
    box("scrivania_pelle", (xc, yc + 0.08, h), (0.8, 0.46, 0.004), M["verde_lampada"])
    for s in (-1, 1):
        box("scrivania_corpo", (xc + s * (x1 - x0 - 0.5) / 2, yc, 0.05), (0.44, y1 - y0 - 0.08, h - 0.095), M["noce"])
    TB.pannelli(M, x0 + 0.05, x1 - 0.05, y0 + 0.05, 0.05, h - 0.1, 3)
    box("scrivania_fronte", (xc, y0 + 0.07, 0.05), (x1 - x0 - 0.1, 0.04, h - 0.095), M["noce"])
    for x in (x0 + 0.27, x1 - 0.27):                                  # i cassetti, dalla parte di Greco
        for z, a in ((0.08, 0.28), (0.38, 0.14), (0.54, 0.14)):
            box("scrivania_cassetto", (x, y1 - 0.034, z), (0.38, 0.016, a), M["noce_scuro"])
            F.maniglia(M, (x, y1 - 0.026, z + a / 2), "+y", 0.1, "ottone")
        F.serratura(M, (x + 0.14, y1 - 0.026, 0.61), "+y")
    # la poltrona: seduta a 45 cm, chi ci sta guarda verso la porta
    R.sedia({**M, "cromo": M["acciaio"]}, xc, 2.62, 0, "pelle")
    for s in (-1, 1):
        tubo("bracciolo", [(xc + s * 0.25, 2.78, 0.42), (xc + s * 0.27, 2.76, 0.64), (xc + s * 0.27, 2.48, 0.64), (xc + s * 0.25, 2.46, 0.42)], [0.018] * 4, M["plastica"], 7)
    telefono(M, x0 + 0.24, yc + 0.06, h, math.pi)
    computer(M, x1 - 0.36, yc + 0.0, h, math.pi + 0.35, "desktop")
    # lampada verde da scrivania, faldone, fogli, tazza, targhetta
    lx, ly = x0 + 0.56, y0 + 0.2
    cilindro("lampada_base", (lx, ly, h), 0.075, 0.02, M["ottone"], lati=16)
    cilindro("lampada_stelo", (lx, ly, h + 0.02), 0.009, 0.3, M["ottone"], lati=8)
    tubo("lampada_verde", [(lx - 0.15, ly, h + 0.32), (lx + 0.15, ly, h + 0.32)], [0.055, 0.055], M["verde_lampada"], 12)
    box("lampada_luce", (lx, ly, h + 0.262), (0.24, 0.03, 0.006), M["neon"])
    for k, (x, y, a) in enumerate(((xc - 0.06, yc + 0.06, 0.05), (xc + 0.12, yc + 0.1, -0.16))):
        q = quadro("foglio", (0, 0, 0), 0.2, 0.27, M["fogli"], "-y", riq("legge"))
        gira(q, T(x, y, h + 0.006 + k * 0.001, -math.pi / 2, 0, a + math.pi))
    R.tazza({**M, "tazza": M["blu_arma"]}, xc + 0.3, yc - 0.16, h)
    gira(box("targhetta", (0, 0, 0), (0.36, 0.05, 0.11), M["noce_scuro"]), T(xc, y0 + 0.07, h))
    foglio(M, "privato", (xc, y0 + 0.043, h + 0.055), 0.33, "-y", 0.095)
    F.penne(M, xc - 0.3, yc + 0.24, h)
    for k in range(3):                                                # la vaschetta delle pratiche
        box("vaschetta", (x0 + 0.2, y1 - 0.17, h + 0.012 + k * 0.05), (0.26, 0.24, 0.006), M["plastica"])
        for s in (-1, 1):
            box("vaschetta_fianco", (x0 + 0.2 + s * 0.128, y1 - 0.17, h + (0 if k == 0 else 0.012 + (k - 1) * 0.05)), (0.006, 0.24, 0.05), M["plastica"])
        if k < 2:
            box("vaschetta_carte", (x0 + 0.2, y1 - 0.175, h + 0.018 + k * 0.05), (0.21, 0.22, 0.012 + 0.008 * k), M["avorio"])
    F.cestino(M, x0 - 0.2, 2.3, "plastica", 0.12, 0.28)
    F.presa(M, (x1 + 0.1, Y, 0.3), "-y")
    F.cavo(M, [(x1 - 0.36, yc + 0.18, h - 0.06), (x1 - 0.3, y1 + 0.1, 0.12), (x1 - 0.05, Y - 0.2, 0.012), (x1 + 0.1, Y - 0.05, 0.1), (x1 + 0.1, Y - 0.012, 0.3)], 0.005, "plastica")
    for x in (xc - 0.5, xc + 0.5):                                     # le sedie davanti
        sedia_legno(M, x, 0.72, math.pi)
    # dietro: targa, attestati, calendario, bandiere
    foglio(M, "targa", (xc, Y - 0.03, 2.49), 1.5, "-y", bordo="noce_scuro")
    presidente(M, xc, 1.89)
    for k in (0, 1):
        foglio(M, f"diploma{k}", (xc - 0.46, Y - 0.026, 2.05 - 0.34 * k), 0.38, "-y", bordo="noce_scuro")
    foglio(M, "calendario", (xc + 0.42, Y - 0.026, 1.88), 0.3, "-y", bordo="noce_scuro")
    for x, b in ((0.47, "italia"), (2.84, "europa")):
        bandiera(M, x, Y - 0.24, b)
    # schedari e carta alla parete destra
    for k in range(3):
        z = scheda(M, X - 0.3, 2.98 - k * 0.48, -math.pi / 2)
    for k, y in enumerate((2.95, 2.45)):
        box("faldoni", (X - 0.22, y, z), (0.24, 0.42, 0.28), M["plastica"])
        quadro("faldoni_dorsi", (X - 0.3425, y, z + 0.14), 0.42, 0.28, M["fogli"], "-x", mezzo(f"faldoni{k}"))
    foglio(M, "carta", (X - 0.026, 1.02, 2.0), 1.15, "-x", bordo="noce_scuro")


def presidente(M, x, z, l=0.32, h=0.4):
    """La foto del Presidente della Repubblica (presidente.py), al posto d'onore: cornice di noce a gradini, filo d'oro, passepartout avorio."""
    box("presidente_fondo", (x, Y - 0.008, z - h / 2), (l, 0.016, h), M["avorio"])
    quadro("presidente_foto", (x, Y - 0.0175, z), l - 0.036, h - 0.036, M["presidente"], "-y")
    # la cornice è un profilo solo che gira attorno, con gli angoli a 45 gradi: (fuori dalla luce, sporgenza dal muro)
    for nome, profilo, mat in (("presidente_filo", ((0, 0.016), (0, 0.021), (0.003, 0.023), (0.007, 0.021)), "ottone"),
                               ("presidente_cornice", ((0.007, 0.018), (0.007, 0.022), (0.014, 0.024), (0.017, 0.024), (0.020, 0.029), (0.028, 0.032), (0.036, 0.030), (0.040, 0.025), (0.040, 0.0)), "noce_scuro")):
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new()
        giri = [[bm.verts.new((x + sx * (l / 2 + f), Y - sp, z + sz * (h / 2 + f))) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for f, sp in profilo]
        for (r0, r1), (p0, p1) in zip(zip(giri, giri[1:]), zip(profilo, profilo[1:])):
            for k in range(4):
                f = bm.faces.new((r0[k], r1[k], r1[(k + 1) % 4], r0[(k + 1) % 4]))
                for lo in f.loops:                                    # la vena corre lungo ogni asse
                    c = lo.vert.co
                    lungo, di_lato = (c.x, c.z) if k % 2 == 0 else (c.z, c.x)
                    lo[lay].uv = (di_lato / 0.5 - c.y / 0.5, lungo / 0.5) if mat == "noce_scuro" else (0.5, 0.5)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if sum(f.normal.y * f.calc_area() for f in bm.faces) > 0:     # devono guardare verso la stanza
            bmesh.ops.reverse_faces(bm, faces=bm.faces)
        _comune._mesh_da_bmesh(nome, bm, M[mat])


def mezzo(nome):
    u0, v0, u1, v1 = riq(nome)
    return (u0, v0, u0 + (u1 - u0) * 0.42, v1)


TELI = {"italia": {"seme": 3, "giri": 3.5, "verso": 1}, "europa": {"seme": 6.2, "giri": 3, "verso": -1}}


def drappo(quale):
    """Il telo cucito all'asta e lasciato cadere (stoffa.py): punti in righe (dal basso) e colonne (dall'asta). Per rifarlo si cancella il file."""
    file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sorgenti", "caserma_interno", f"drappo_{quale}.json")
    if not os.path.exists(file):
        import stoffa
        righe = stoffa.cade(n=60, m=40, piega=0.0008, aria=0.95, **TELI[quale])
        json.dump([[[round(float(a), 4) for a in q] for q in r] for r in righe], open(file, "w"), separators=(",", ":"))
    return [[Vector(p) for p in riga] for riga in json.load(open(file))]


def bandiera(M, x, y, quale):
    """L'asta nel piede d'ottone, il telo che cade a pieghe, il fiocco azzurro in cima."""
    tornito("bandiera_piede", [(0.17, 0), (0.17, 0.018), (0.15, 0.03), (0.07, 0.05), (0.045, 0.08), (0.03, 0.09), (0.03, 0.17), (0.022, 0.175)], M["ottone"], T(x, y, 0), 28)
    cilindro("bandiera_asta", (x, y, 0.1), 0.014, 2.22, M["noce_scuro"], lati=12)
    tornito("bandiera_punta", [(0.018, -0.03), (0.02, 0), (0.012, 0.012), (0.03, 0.035), (0.032, 0.05), (0.016, 0.09), (0.001, 0.15)], M["ottone"], T(x, y, 2.32), 16)
    for z in (2.27, 1.28):
        tornito("bandiera_anello", [(0.0145, -0.008), (0.019, -0.006), (0.019, 0.006), (0.0145, 0.008)], M["ottone"], T(x, y, z), 12)
    righe = drappo(quale)
    m, n = len(righe) - 1, len(righe[0]) - 1
    u0 = 0.0 if quale == "italia" else 0.5
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    for lato in (1, -1):
        g = []
        for j in range(m + 1):
            riga = []
            for i in range(n + 1):
                a = righe[j][min(n, i + 1)] - righe[j][max(0, i - 1)]
                b = righe[min(m, j + 1)][i] - righe[max(0, j - 1)][i]
                riga.append(bm.verts.new(righe[j][i] + a.cross(b).normalized() * 0.0015 * lato + Vector((x, y, 1.28))))
            g.append(riga)
        for j in range(m):
            for i in range(n):
                for q in (((j, i), (j, i + 1), (j + 1, i + 1)), ((j, i), (j + 1, i + 1), (j + 1, i))):      # la stessa diagonale davanti e dietro, se no si bucano
                    q = q if lato == 1 else q[::-1]
                    f = bm.faces.new([g[a][b] for a, b in q])
                    f.smooth = True
                    for lo, (a, b) in zip(f.loops, q):
                        lo[lay].uv = (u0 + 0.5 * (0.002 + 0.996 * b / n), 0.002 + 0.996 * a / m)
    me = bpy.data.meshes.new("drappo")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M["bandiere"])
    _comune._collega(bpy.data.objects.new("drappo", me))
    for s, lung in ((-1, 0.5), (1, 0.42)):                            # i due capi del nastro, con la frangia d'oro
        c = [(x + s * (0.012 + 0.05 * q + 0.012 * math.sin(q * 5)), y - 0.03 - 0.015 * math.sin(q * 4 + s), 2.24 - lung * q) for q in [k / 6 for k in range(7)]]
        for a, b in zip(c, c[1:]):
            nastro(M, a, b, 0.055, "nastro")
        nastro(M, c[-1], (c[-1][0], c[-1][1], c[-1][2] - 0.035), 0.057, "ottone")
        tubo("fiocco", [(x, y - 0.025, 2.25), (x + s * 0.05, y - 0.045, 2.285), (x + s * 0.085, y - 0.045, 2.25), (x + s * 0.05, y - 0.045, 2.225), (x, y - 0.025, 2.245)], [0.008, 0.017, 0.02, 0.016, 0.008], M["nastro"], 8)


def nastro(M, a, b, l, mat):
    """Un pezzo di nastro largo l lungo x, da a a b, visto da tutte e due le parti."""
    me = bpy.data.meshes.new("nastro")
    p = [(a[0] - l / 2, a[1], a[2]), (a[0] + l / 2, a[1], a[2]), (b[0] + l / 2, b[1], b[2]), (b[0] - l / 2, b[1], b[2])]
    me.from_pydata(p + [(q[0], q[1] + 0.001, q[2]) for q in p], [], [(3, 2, 1, 0), (4, 5, 6, 7)])
    me.materials.append(M[mat])
    me.uv_layers.new()
    _comune._collega(bpy.data.objects.new("nastro", me))


def curva(M, nome, l, p, sp, conca, mat="sedia", n=8):
    """Una scocca di compensato, l x p, spessa sp, piegata ad arco nel senso di l e coi bordi tondi; il disegno sta in piano su z = 0."""
    bm = bmesh.new()
    giri = []
    for k in range(n + 1):
        t = -1 + 2 * k / n
        z = conca * (1 - t * t)
        q = p * (1 if abs(t) < 0.9 else 0.9) / 2                      # gli angoli
        giri.append([bm.verts.new((t * l / 2, y, z + dz)) for y, dz in ((-q, -sp * 0.25), (-q, sp * 0.25), (-q + sp * 0.5, sp / 2), (q - sp * 0.5, sp / 2), (q, sp * 0.25), (q, -sp * 0.25), (q - sp * 0.5, -sp / 2), (-q + sp * 0.5, -sp / 2))])
    for a, b in zip(giri, giri[1:]):
        for k in range(8):
            bm.faces.new((a[k], b[k], b[(k + 1) % 8], a[(k + 1) % 8]))
    bm.faces.new(giri[0])
    bm.faces.new(giri[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nome)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M[mat])
    return _comune._collega(bpy.data.objects.new(nome, me))


def sedia_legno(M, x, y, rz):
    """Quella delle visite: telaio di ferro, seduta e schienale blu. rz = 0: chi ci siede guarda verso -y."""
    m = T(x, y, 0, 0, 0, rz)
    for s in (-1, 1):
        gira(tubo("sedia_telaio", [(s * 0.2, -0.2, 0), (s * 0.2, -0.19, 0.43), (s * 0.2, 0.17, 0.43), (s * 0.2, 0.24, 0.84)], [0.012] * 4, M["ferro"], 6), m)
        gira(tubo("sedia_telaio", [(s * 0.2, 0.24, 0), (s * 0.2, 0.12, 0.43)], [0.012] * 2, M["ferro"], 6), m)
        for y in (-0.2, 0.24):
            gira(cilindro("sedia_piedino", (s * 0.2, y, 0), 0.0165, 0.022, M["plastica"], lati=8), m)
        for y in (-0.13, 0.1):                                        # i rivetti
            gira(cilindro("sedia_rivetto", (s * 0.185, y, 0.463), 0.007, 0.003, M["acciaio"], lati=8), m)
        gira(F.ferma(F.vite, M, (s * 0.185, -0.012, 0.12), "-y", 0.007), m @ T(0, 0.205, 0.6, math.radians(-10)))
    gira(tubo("sedia_traversa", [(-0.2, 0.17, 0.4), (0.2, 0.17, 0.4)], [0.009] * 2, M["ferro"], 6), m)
    gira(curva(M, "sedia_seduta", 0.43, 0.4, 0.022, -0.014), m @ T(0, -0.01, 0.45))
    gira(curva(M, "sedia_schienale", 0.43, 0.24, 0.018, 0.03), m @ T(0, 0.205, 0.72, math.radians(80)))


def bacheca(M):
    """A sinistra della porta: il sughero con le quattro taglie, unite dal filo rosso, e gli avvisi."""
    yc, l, z0, h = -1.5, 2.2, 0.98, 1.24
    box("bacheca_cornice", (-X + 0.02, yc, z0 - 0.04), (0.04, l + 0.08, h + 0.08), M["noce_scuro"])
    for k in range(2):
        quadro("bacheca_sughero", (-X + 0.0425, yc + (k - 0.5) * l / 2, z0 + h / 2), l / 2, h, M["fogli"], "+x", riq("sughero"))
    foglio(M, "taglie", (-X + 0.034, yc, z0 + h + 0.21), 1.3, "+x", bordo="ferro")
    punti = []
    for k, (y, z) in enumerate(((-2.28, 1.72), (-1.78, 1.8), (-1.26, 1.72), (-0.74, 1.79))):
        foglio(M, f"taglia{k}", (-X + 0.047 + 0.001 * k, y, z), 0.42, "+x")
        punti.append((-X + 0.062, y, z + 0.25))
    foglio(M, "legge", (-X + 0.046, -2.2, 1.2), 0.42, "+x")
    foglio(M, "smarrita", (-X + 0.046, -1.6, 1.22), 0.34, "+x")
    foglio(M, "verbale", (-X + 0.046, -0.82, 1.23), 0.34, "+x")
    for a, b in zip(punti, punti[1:]):
        tubo("filo_rosso", [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, min(a[2], b[2]) - 0.03), b], [0.004] * 3, M["rosso_filo"], 5)
    for p in punti + [(-X + 0.055, -2.2, 1.34), (-X + 0.055, -1.6, 1.39), (-X + 0.055, -0.82, 1.37)]:
        N.palla("puntina", p, 0.014, M["ottone"], 1, 8, 5)


def sportello(M):
    """A destra della porta: il banco delle denunce, col piantone dietro; sedie per chi aspetta, il numero che non arriva mai."""
    x0, x1, y0, y1, h = 1.55, X, -0.95, -0.35, 1.0
    xc = (x0 + x1) / 2
    box("banco_corpo", (xc, (y0 + y1) / 2 - 0.02, 0.08), (x1 - x0 - 0.06, y1 - y0 - 0.1, h - 0.12), M["smalto"])
    box("banco_zoccolo", (xc, (y0 + y1) / 2 - 0.02, 0), (x1 - x0 - 0.12, y1 - y0 - 0.16, 0.08), M["ferro"])
    box("banco_piano", (xc, (y0 + y1) / 2, h - 0.04), (x1 - x0, y1 - y0, 0.04), M["noce"])
    l = (x1 - x0 - 0.06) / 3                                          # il davanti a riquadri, con la fascia d'acciaio dei calci
    for k in range(3):
        box("banco_riquadro", (x0 + 0.03 + (k + 0.5) * l, y0 + 0.024, 0.28), (l - 0.05, 0.014, h - 0.4), M["smalto"])
    box("banco_calci", (xc, y0 + 0.024, 0.1), (x1 - x0 - 0.08, 0.008, 0.15), M["acciaio"])
    for k in range(7):
        F.vite(M, (x0 + 0.1 + k * (x1 - x0 - 0.2) / 6, y0 + 0.02, 0.175), "-y")
    box("banco_filo", (xc, y0 - 0.003, h - 0.033), (x1 - x0, 0.006, 0.026), M["ottone"])
    box("banco_fianco", (x0 + 0.024, (y0 + y1) / 2 - 0.02, 0.28), (0.014, 0.4, h - 0.4), M["smalto"])
    for k in range(2):                                                # dietro: due sportelli
        x = xc - 0.35 + k * 0.7
        box("banco_sportello", (x, y1 - 0.062, 0.14), (0.66, 0.018, h - 0.24), M["smalto"])
        F.maniglia(M, (x + (0.25 if k == 0 else -0.25), y1 - 0.053, 0.72), "+y", 0.1)
    F.penne(M, x0 + 0.5, -0.5, h)
    box("timbro_cuscino", (x0 + 0.72, -0.62, h), (0.12, 0.08, 0.016), M["blu_arma"])
    for k in range(2):
        tornito("timbro", [(0.02, 0), (0.02, 0.012), (0.007, 0.022), (0.009, 0.05), (0.015, 0.064), (0.0005, 0.072)], M["noce"], T(x0 + 0.68 + k * 0.08, -0.48, h), 12)
    foglio(M, "sportello", (xc, y0 + 0.008, 0.62), 1.3, "-y", bordo="ferro")
    computer(M, xc + 0.3, (y0 + y1) / 2 + 0.03, h, math.pi, "verbale")
    telefono(M, x0 + 0.26, -0.55, h, math.pi)
    for k in range(4):                                                # pratiche
        box("pratica", (X - 0.3 + 0.01 * (k % 2), -0.62, h + k * 0.03), (0.24, 0.32, 0.028), M[("cartone", "avorio", "smalto", "cartone")[k]], 0.06 * (k - 1.5))
    sgabello = 0.66
    q = T(2.62, 0.14, 0)
    tornito("sgabello_piede", [(0.2, 0), (0.2, 0.01), (0.19, 0.018), (0.06, 0.035), (0.035, 0.05), (0.03, 0.34), (0.022, 0.345), (0.022, sgabello - 0.06)], M["acciaio"], q, 28)
    tornito("sgabello_seduta", [(0.06, sgabello - 0.065), (0.155, sgabello - 0.06), (0.172, sgabello - 0.045), (0.176, sgabello - 0.025), (0.168, sgabello - 0.008), (0.14, sgabello), (0.0005, sgabello - 0.006)], M["pelle_blu"], q, 32)
    tornito("sgabello_bordo", [(0.174, sgabello - 0.05), (0.18, sgabello - 0.047), (0.18, sgabello - 0.037), (0.175, sgabello - 0.034)], M["acciaio"], q, 32)
    giro = [(2.62 + 0.135 * math.cos(k * math.tau / 20), 0.14 + 0.135 * math.sin(k * math.tau / 20), 0.24) for k in range(21)]
    tubo("sgabello_poggiapiedi", giro, [0.009] * 21, M["acciaio"], 8)
    for k in range(3):
        a = k * math.tau / 3
        tubo("sgabello_razza", [(2.62 + 0.03 * math.cos(a), 0.14 + 0.03 * math.sin(a), 0.24), (2.62 + 0.13 * math.cos(a), 0.14 + 0.13 * math.sin(a), 0.24)], [0.007] * 2, M["acciaio"], 6)
    for y in (-2.72, -2.18, -1.64):
        sedia_legno(M, X - 0.33, y, -math.pi / 2)
    box("numero_cassa", (X - 0.045, -1.2, 2.02), (0.09, 0.56, 0.4), M["plastica"])
    foglio(M, "numero", (X - 0.092, -1.2, 2.22), 0.52, "-x", mat="accesi")
    foglio(M, "fumo", (X - 0.026, -2.1, 1.95), 0.42, "-x", bordo="ferro")
    F.canalina(M, [(X, -1.2, 2.42), (X, -1.2, ALTA - 0.02)], "-x")
    F.canalina(M, [(X, -1.05, 0.35), (X, -1.05, 1.0)], "-x")
    F.presa(M, (X, -1.05, 0.3), "-x")
    F.interruttore(M, (1.28, -Y, 1.15), "+y", 3)
    F.canalina(M, [(1.28, -Y, 1.2), (1.28, -Y, ALTA - 0.02)], "+y")
    F.cestino(M, X - 0.2, -3.08, "ferro", 0.12, 0.34)
    foglio(M, "estintore", (1.62, -Y + 0.026, 1.72), 0.24, "+y", bordo="ferro")
    O.arredo("korean_fire_extinguisher_01", 1400, 256, (1.32, -Y + 0.16, 0.0), 0, larghezza=0.2)


def reati(M):
    """Fra la cella e Greco: lo scaffale dei corpi del reato."""
    x0, x1, prof, alto = -1.12, 0.28, 0.4, 1.95
    xc, yc = (x0 + x1) / 2, Y - prof / 2 - 0.02
    for x in (x0, x1):
        for y in (Y - 0.04, Y - prof):
            box("scaffale_montante", (x, y, 0), (0.035, 0.035, alto), M["ferro"])
    piani = (0.12, 0.62, 1.12, 1.62)
    for z in piani:
        box("scaffale_piano", (xc, yc, z), (x1 - x0, prof, 0.025), M["schedario"])
        for x in (x0, x1):                                            # i bulloni ai montanti
            F.vite(M, (x, Y - prof - 0.0175, z + 0.012), "-y", 0.008)
    for x in (x0, x1):                                                # i fori dei montanti
        for k in range(18):
            box("foro", (x, Y - prof - 0.018, 0.08 + k * 0.105), (0.008, 0.002, 0.02), M["plastica"])
    def scatola(x, z, l, h, scritta=True):
        box("scatola", (x, yc, z + 0.025), (l, 0.32, h), M["cartone"])
        box("scatola_coperchio", (x, yc, z + 0.025 + h), (l + 0.016, 0.336, 0.05), M["cartone"])
        box("scatola_nastro", (x, yc, z + 0.075 + h), (0.055, 0.338, 0.002), M["avorio"])
        box("scatola_manico", (x + l / 2 + 0.001, yc, z + 0.025 + h * 0.68), (0.003, 0.09, 0.028), M["plastica"])
        if scritta:
            foglio(M, "reato", (x, yc - 0.1625, z + 0.025 + h / 2), min(l - 0.06, 0.3), "-y")
    scatola(x0 + 0.27, piani[0], 0.44, 0.28)
    scatola(x0 + 0.76, piani[0], 0.4, 0.24)
    scatola(x1 - 0.2, piani[1], 0.34, 0.24)
    scatola(x0 + 0.25, piani[2], 0.4, 0.26)
    # un copertone, una fila di autoradio, un'anguria, un cartello stradale: la refurtiva
    tornito("copertone", [(0.16, -0.07), (0.27, -0.08), (0.3, -0.05), (0.3, 0.05), (0.27, 0.08), (0.16, 0.07), (0.16, -0.07)], M["plastica"], T(x0 + 0.34, yc, piani[1] + 0.025 + 0.085, 0, 0, 0), 22)
    for k in range(26):                                                # i tasselli
        a = k * math.tau / 26
        for z in (-0.026, 0.026):
            gira(box("tassello", (0.302, 0, z - 0.022), (0.012, 0.046, 0.044), M["ferro"]), T(x0 + 0.34, yc, piani[1] + 0.025 + 0.085, 0, 0, a + (0.12 if z > 0 else 0)))
    for k in range(3):
        box("autoradio", (x1 - 0.3, yc - 0.02, piani[2] + 0.025 + k * 0.062), (0.2, 0.18, 0.055), M["plastica"])
        box("autoradio_luce", (x1 - 0.33, yc - 0.111, piani[2] + 0.045 + k * 0.062), (0.08, 0.004, 0.02), M["verde_lampada"])
        for s in (-1, 1):
            tornito("autoradio_manopola", [(0.011, 0), (0.01, 0.012), (0.0005, 0.013)], M["acciaio"], T(x1 - 0.3 + s * 0.082, yc - 0.11, piani[2] + 0.052 + k * 0.062, math.pi / 2), 10)
        for q in range(4):
            box("autoradio_tasto", (x1 - 0.275 + q * 0.014, yc - 0.1115, piani[2] + 0.038 + k * 0.062), (0.01, 0.004, 0.008), M["avorio"])
    u0, v0, u1, v1 = riq("anguria")
    n = 10
    tornito("anguria", [(max(0.0005, 0.135 * math.sin(math.pi * k / n)), -0.122 * math.cos(math.pi * k / n)) for k in range(n + 1)], M["fogli"], T(x0 + 0.78, yc, piani[2] + 0.025 + 0.12, 0.25, 0.1), 24, (u0, v0, u1 - u0, v1 - v0))
    tubo("anguria_picciolo", [(x0 + 0.79, yc - 0.03, piani[2] + 0.262), (x0 + 0.8, yc - 0.04, piani[2] + 0.285), (x0 + 0.825, yc - 0.045, piani[2] + 0.292)], [0.006, 0.005, 0.004], M["foglie"], 6)
    for k in range(2):
        quadro("dorsi", (x0 + 0.35 + k * 0.7, yc - 0.13, piani[3] + 0.025 + 0.15), 0.68, 0.3, M["fogli"], "-y", riq(f"faldoni{k}"))
        box("dorsi_dietro", (x0 + 0.35 + k * 0.7, yc + 0.02, piani[3] + 0.025), (0.68, 0.295, 0.3), M["plastica"])
    for s in (x0, x1):
        box("scaffale_traversa", (s, yc, 1.0), (0.02, prof - 0.03, 0.03), M["ferro"])


def interno(M):
    guscio(M)
    cella(M)
    greco(M)
    bacheca(M)
    sportello(M)
    reati(M)
    F.orologio(M, (-0.42, Y, 2.5), "-y", 0.18, (10, 9))
    F.termosifone(M, (-X, 0.2, 0), "+x", 9, 0.62, "avorio")
    F.canalina(M, [(-0.42, Y, 2.72), (-0.42, Y, ALTA - 0.02)], "-y")
    boccione(M, -X + 0.19, -3.02)
    N.telecamera(M, X - 0.18, Y - 0.35, 2.7, math.radians(-40))
    for ob in [o for o in bpy.data.objects if o.name.startswith(("sorgente_", "Icosphere"))]:      # gli originali degli arredi: finirebbero nel gioco
        bpy.data.objects.remove(ob, do_unlink=True)
    F.smussa()
    TB.vesti(M, F.FINITI)
    LM.lucida(M, {"graniglia": (0.05, 0.16, 0, 0.5), "fogli": (0.03, 0.45, 0, 0), "sbarre": (0.06, 0.35, 0, 0.15), "schedario": (0.06, 0.35, 0, 0.12), "bandiere": (0, 1, 0, 0), "presidente": (0.04, 0.08, 0, 0), "pelle": (0.05, 0.4, 0, 0), "verde_lampada": (0.05, 0.15, 0, 0), "acqua": (0.06, 0.06, 0, 0), "pelle_blu": (0.05, 0.35, 0, 0), "pannelli": (0, 1, 0, 0.4), "noce_scuro": (0.05, 0.2, 0, 0.15)})


BIANCO = (0.96, 0.98, 1.0)
LUCI = [((x, y, 2.9), 30, BIANCO, (1.24, 0.24)) for x, y in NEON] + [((x + q, y + s * 0.2, 2.93), 1.6, BIANCO) for x, y in NEON for q in (-0.4, 0.4) for s in (-1, 1)] \
    + [((0, -3.25, 1.6), 30, (0.86, 0.93, 1.0)), ((1.31, 1.5, 0.98), 2, (1.0, 0.86, 0.6))]
VEDUTE = (((0.15, -3.1, 1.62), (0.1, 2.0, 1.25), 16), ((1.9, -0.05, 1.65), (-3.3, -1.1, 1.3), 17), ((-0.9, -0.6, 1.65), (2.3, 2.9, 1.15), 18), ((0.0, 0.1, 1.6), (-2.6, 2.9, 1.1), 19), ((-1.6, 0.2, 1.65), (3.0, -2.2, 1.05), 17), ((1.5, 0.75, 1.5), (1.05, 3.1, 1.52), 21),
          ((1.5, 1.35, 1.8), (1.7, 3.3, 1.93), 27))

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    print("TRIANGOLI", N.dividi())
    TB.collega_texture()
    bpy.data.objects["uscita"].visible_diffuse = False
    piccole = "--piccole" in args
    LM.cuoci("caserma", LUCI, (X, ALTA, Y), 16 if piccole else 96, 512 if piccole else 2048)
    esporta_prop(NOME)
    if "--senza-anteprima" not in args:
        LM.anteprima()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(() if "--senza-viste" in args else VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"{NOME}_{k + 1}", da, verso, lente, [], 16, 1280, 720)
