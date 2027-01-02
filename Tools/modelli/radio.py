"""
Interno di Radio Grecìa, a Corigliano in Piazza Castello (oggetto unico "radio_interno"): ci si entra a piedi dalla porta (World/StanzeVere.cs).
Stessa stanza delle botteghe, 5,6 x 6,6 m sotto una volta a crociera, con gli infissi blu. Davanti l'ingresso: divano, carta dei paesi grichi, dischi, e la
regia col mixer e il registratore a bobine; dietro il vetro lo studio, foderato di spugna, col tavolo dei microfoni, lo stemma e la scritta IN ONDA.
Ninetta e il tecnico li mette il gioco (campo "interno" del luogo in world.json); gli ingombri sono ripetuti in World/StanzaFerma.cs: si cambiano insieme.

Guscio e volta sono di negozio.py e tabacchi.py; divano, piante e stereo di Poly Haven (CC0), con officina.arredo.

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y. In Unity (x, z, y).

    python3 Tools/modelli/radio_texture.py
    git lfs pull --include="Tools/ref_models/polyhaven/{Sofa_01,boombox,potted_plant_02,potted_plant_04}/**"
    blender -b -t 4 --python Tools/modelli/radio.py                       # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/radio.py -- --piccole -v1      # solo la prima veduta, in fretta
"""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune  # noqa: E402
import luce_cotta as LC  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
import officina as O  # noqa: E402
import finiture as F  # noqa: E402
import apri_stanze  # noqa: E402
import radio_texture as RT  # noqa: E402
from _comune import box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo, uv_cubo  # noqa: E402
from ferramenta import gira  # noqa: E402
from negozio import T, X, Y, quadro, tornito  # noqa: E402

NOME = "radio_interno"
VETRO_Y, VETRO_SP = 0.8, 0.1                                          # la parete fra regia e studio
VANO = (1.5, 2.42)                                                    # dove si passa
TB.LAMPADE = ((-1.35, -1.5), (1.35, -1.5), (-1.1, 2.0), (1.6, 2.0))


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"blu_scuro": (22, 38, 70), "ocra": (222, 166, 66), "panna": (238, 230, 212), "antracite": (46, 48, 54), "plastica": (30, 30, 34), "cromo": (176, 180, 186), "stoffa": (70, 92, 132), "spugna": (200, 48, 40),
                 "tazza": (232, 168, 60)}.items():
        M[k] = F.tessuto("rad_" + k, v) if k in ("blu_scuro", "ocra", "stoffa") else F.vernice("rad_" + k, v) if k == "antracite" else materiale("rad_" + k, srgb(*v))
    M["betulla"] = F.legno("rad_betulla", (206, 170, 122))
    M["blu_radio"] = F.vernice("rad_blu_radio", (36, 72, 132))
    M["fogli"] = N.tex("rad_t_fogli", "rad_fogli")
    M["accesi"] = N.tex("neon_rad_fogli", "rad_fogli")
    for k in ("fono", "moquette"):
        M[k] = N.tex("rad_t_" + k, "rad_" + k)
    M["cementine"] = N.tex("rad_t_pavimento", "rad_pavimento")
    M["spia"] = materiale("neon_rad_spia", srgb(255, 60, 40), emissione=srgb(255, 60, 40))
    return M


def riq(nome, dentro=0.6):
    x, y, w, h = RT.POSTI[nome]
    return ((x + dentro) / 1024, 1 - (y + h - dentro) / 512, (x + w - dentro) / 1024, 1 - (y + dentro) / 512)


def foglio(M, nome, centro, l, verso, h=None, pende=0.0, bordo=None, mat="fogli", sp=0.02):
    """Un disegno del foglio, con dietro la sua tavoletta (bordo = di che cosa)."""
    _, _, w, a = RT.POSTI[nome]
    h = h or l * a / w
    if bordo:
        dx, dy = {"-y": (0, 1), "+y": (0, -1), "+x": (-1, 0), "-x": (1, 0)}[verso]
        box("tavoletta", (centro[0] + dx * (sp / 2 + 0.002), centro[1] + dy * (sp / 2 + 0.002), centro[2] - h / 2 - 0.015), (sp if dx else l + 0.03, sp if dy else l + 0.03, h + 0.03), M[bordo])
    return quadro("fig_" + nome, centro, l, h, M[mat], verso, riq(nome), pende)


def fono(M, nome, c, d):
    return uv_cubo(box(nome, c, d, M["fono"]), 0.6)


def sedia(M, x, y, rz, stoffa="stoffa"):
    """Da ufficio, a cinque razze, seduta a 45 cm: chi ci siede guarda dove guarda la sedia (rz = 0: verso -y)."""
    m = T(x, y, 0, 0, 0, rz)
    for k in range(5):
        a = k * math.tau / 5
        gira(tubo("razza", [(0, 0, 0.09), (0.25 * math.cos(a), 0.25 * math.sin(a), 0.065)], [0.02, 0.013], M["plastica"], 6), m)
        gira(cilindro("rotella", (0.25 * math.cos(a), 0.25 * math.sin(a), 0.0), 0.026, 0.055, M["plastica"], lati=8), m)
    gira(cilindro("stelo", (0, 0, 0.08), 0.022, 0.3, M["cromo"], lati=8), m)
    for c, d in (((0, 0, 0.38), (0.46, 0.44, 0.065)), ((0, 0.215, 0.56), (0.42, 0.05, 0.4))):
        b = box("seduta", c, d, M[stoffa])
        mod = b.modifiers.new("tondo", "BEVEL")
        mod.width, mod.segments = 0.022, 2
        bpy.context.view_layer.update()
        b.data = bpy.data.meshes.new_from_object(b.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        b.modifiers.clear()
        gira(b, m)
    gira(box("schiena", (0, 0.25, 0.36), (0.06, 0.016, 0.34), M["plastica"]), m)
    gira(box("sedia_piastra", (0, 0, 0.36), (0.2, 0.24, 0.02), M["plastica"]), m)
    gira(tubo("sedia_leva", [(0.08, 0.0, 0.365), (0.2, 0.0, 0.36), (0.235, 0.0, 0.35)], [0.006, 0.006, 0.011], M["plastica"], 7), m)
    gira(tornito("sedia_soffietto", [(0.036, 0.1), (0.03, 0.13), (0.034, 0.16), (0.028, 0.19), (0.031, 0.22), (0.024, 0.24)], M["plastica"], T(0, 0, 0), 12), m)
    gira(tornito("sedia_pomolo", [(0.02, 0), (0.022, 0.014), (0.0005, 0.02)], M["plastica"], T(0, 0.258, 0.46, -math.pi / 2), 10), m)


def cuffie(M, x, y, z, rz=0.0):
    """Appoggiate di piatto."""
    m = T(x, y, z, 0, 0, rz)
    gira(tubo("archetto", [(0.085 * math.cos(a), 0.03 + 0.12 * math.sin(a), 0.022) for a in [math.pi * k / 8 for k in range(9)]], [0.009] * 9, M["plastica"], 6), m)
    for s in (-1, 1):
        gira(cilindro("padiglione", (s * 0.085, 0.0, 0.0), 0.042, 0.04, M["plastica"], lati=12), m)
        gira(cilindro("padiglione", (s * 0.085, 0.0, 0.04), 0.026, 0.004, M["ocra"], lati=10), m)


def microfono(M, base, mezzo, punta, spugna="blu_radio"):
    """Il braccio a molla che parte dal tavolo e il microfono da radio in punta, girato verso chi parla (+y)."""
    bx, by, bz = base
    cilindro("morsetto", (bx, by, bz), 0.028, 0.07, M["plastica"], lati=10)
    for d in (-0.012, 0.012):
        tubo("braccio", [(bx + d, by, bz + 0.06), (mezzo[0] + d, mezzo[1], mezzo[2])], [0.007, 0.007], M["antracite"], 6)
        tubo("braccio", [(mezzo[0] + d, mezzo[1], mezzo[2]), (punta[0] + d, punta[1], punta[2] + 0.1)], [0.007, 0.007], M["antracite"], 6)
    N.palla("snodo", mezzo, 0.022, M["cromo"], 1, 10, 6)
    x, y, z = punta
    tubo("forcella", [(x, y, z + 0.1), (x, y, z + 0.06)], [0.01, 0.01], M["cromo"], 6)
    tornito("microfono", [(0.0, -0.1), (0.028, -0.095), (0.03, 0.03), (0.026, 0.035)], M["cromo"], T(x, y, z, -math.pi / 2), 14)
    tornito("spugna", [(0.03, 0.02), (0.046, 0.035), (0.05, 0.07), (0.042, 0.11), (0.002, 0.122)], M[spugna], T(x, y, z, -math.pi / 2), 14)


def tazza(M, x, y, z, mat="tazza"):
    tornito("tazza", [(0.03, 0), (0.036, 0.006), (0.037, 0.09), (0.032, 0.09), (0.031, 0.078), (0.0, 0.078)], M[mat], T(x, y, z), 12)
    tubo("manico", [(x + 0.036, y, z + 0.07), (x + 0.06, y, z + 0.062), (x + 0.06, y, z + 0.03), (x + 0.036, y, z + 0.022)], [0.005] * 4, M[mat], 6)


# ------------------------------------------------------------------ lo studio

def divisorio(M):
    """Parete bassa, vetro (in gioco è un vano: niente trasparenze) e architrave coi cartelli."""
    y, sp = VETRO_Y + VETRO_SP / 2, VETRO_SP
    a, b = VANO
    box("parapetto", ((-X + a) / 2, y, 0), (a + X, sp, 0.98), M["blu_radio"])
    box("davanzale_regia", ((-X + a) / 2, y, 0.98), (a + X, sp + 0.06, 0.035), M["betulla"])
    box("architrave", (0, y, 2.18), (2 * X, sp, 0.46), M["blu_radio"])
    box("cimasa", (0, y, 2.64), (2 * X, sp + 0.05, 0.04), M["betulla"])
    for x, l, z in ((-X + 0.04, 0.08, 1.015), (-0.66, 0.05, 1.015), (a - 0.04, 0.08, 1.015), (b + (X - b) / 2, X - b, 0)):
        box("montante_regia", (x, y, z), (l, sp, 2.18 - z), M["blu_radio"])
    box("filo_regia", ((-X + a) / 2, y, 2.145), (a + X, sp + 0.03, 0.035), M["betulla"])
    for s in (a, b):
        box("stipite", (s, y, 0), (0.05, sp + 0.03, 2.18), M["betulla"])
    box("stipite_sopra", ((a + b) / 2, y, 2.15), (b - a + 0.05, sp + 0.03, 0.05), M["betulla"])
    box("cassetta_onda", (-0.66, VETRO_Y - 0.03, 2.245), (1.0, 0.06, 0.3), M["plastica"])
    foglio(M, "onda", (-0.66, VETRO_Y - 0.064, 2.395), 0.94, "-y", 0.253, mat="accesi")
    foglio(M, "silenzio", ((a + b) / 2, VETRO_Y - 0.02, 2.41), 0.62, "-y", bordo="betulla")
    foglio(M, "frequenza", (-2.1, VETRO_Y - 0.02, 2.41), 1.0, "-y", bordo="betulla")
    foglio(M, "onda", (-0.66, VETRO_Y + sp + 0.006, 2.395), 0.94, "+y", 0.253, mat="accesi")
    F.orologio(M, (0.6, VETRO_Y + sp, 2.4), "+y", 0.15, (10, 9))
    for x in (-1.13, -0.19):
        for z in (2.265, 2.525):
            F.vite(M, (x, VETRO_Y - 0.06, z), "-y")
    for z in (0.3, 1.1, 1.9):                                         # il vano aveva una porta: restano le cerniere
        F.cerniera(M, (b - 0.03, y - sp / 2 - 0.015, z), "-y", 0.11)


def studio(M):
    y0 = VETRO_Y + VETRO_SP
    uv_cubo(box("moquette", (0, (y0 + Y) / 2, 0.0), (2 * X, Y - y0, 0.012), M["moquette"]), 0.9)
    # spugna sulle pareti: fasce a scacchi, in fondo lo stemma
    for s in (-1, 1):
        for k in range(3):
            for q in range(3):
                if (k + q) % 2 == 0:
                    fono(M, "spugna_parete", (s * (X - 0.025), y0 + 0.45 + k * 0.78, 0.52 + q * 0.7), (0.05, 0.74, 0.66))
                else:
                    box("tela_parete", (s * (X - 0.02), y0 + 0.45 + k * 0.78, 0.52 + q * 0.7), (0.04, 0.74, 0.66), M["blu_scuro" if s < 0 else "ocra"] if q == 1 else M["blu_scuro"])
    box("zoccolo", (0, Y - 0.02, 0), (2 * X, 0.04, 0.48), M["betulla"])
    for k in range(4):
        x = (-2.38, -1.62, 1.62, 2.38)[k]
        for q in range(3):
            if (k + q) % 2:
                fono(M, "spugna_fondo", (x, Y - 0.025, 0.52 + q * 0.7), (0.72, 0.05, 0.66))
            else:
                box("tela_fondo", (x, Y - 0.02, 0.52 + q * 0.7), (0.72, 0.04, 0.66), M["blu_scuro"])
    box("fondale", (0, Y - 0.03, 0.48), (2.42, 0.06, 2.16), M["blu_scuro"])
    for k in range(15):                                               # listelli di betulla sotto lo stemma
        box("listello", (-1.12 + k * 0.16, Y - 0.07, 0.48), (0.05, 0.03, 0.66), M["betulla"])
    box("listello_sopra", (0, Y - 0.07, 1.14), (2.42, 0.04, 0.05), M["betulla"])
    foglio(M, "logo", (0, Y - 0.066, 1.9), 1.26, "-y")
    foglio(M, "kalos", (0, Y - 0.066, 2.53), 1.0, "-y")
    # il tavolo: piano coi capi tondi, fronte blu, tre microfoni
    x0, x1, ya, yb, alto = -1.55, 1.05, 1.36, 2.06, 0.74
    yc, rag = (ya + yb) / 2, (yb - ya) / 2
    box("tavolo", ((x0 + x1) / 2, yc, alto - 0.045), (x1 - x0, yb - ya, 0.045), M["betulla"])
    for x in (x0, x1):
        cilindro("tavolo_capo", (x, yc, alto - 0.045), rag, 0.045, M["betulla"], lati=28)
        cilindro("gamba", (x, yc, 0.012), 0.05, alto - 0.05, M["antracite"], lati=12)
        cilindro("piede", (x, yc, 0.012), 0.24, 0.02, M["antracite"], lati=20)
    box("fronte", ((x0 + x1) / 2, ya + 0.12, 0.1), (x1 - x0 - 0.1, 0.03, alto - 0.16), M["blu_radio"])
    foglio(M, "kalos", ((x0 + x1) / 2, ya + 0.102, 0.42), 1.5, "-y")
    for k, (mx, my) in enumerate(((0.62, 1.52), (-1.2, 1.5), (1.28, 1.56))):      # i cavi dei microfoni scendono da un passacavo
        cilindro("passacavo", (mx - 0.09, my, alto), 0.026, 0.004, M["plastica"], lati=14)
        F.cavo(M, [(mx, my - 0.01, alto + 0.05), (mx - 0.04, my - 0.05, alto + 0.012), (mx - 0.085, my - 0.02, alto + 0.01), (mx - 0.09, my, alto - 0.03)], 0.004, "plastica")
    F.presa(M, (-2.2, Y - 0.04, 0.24), "-y")
    F.presa(M, (2.2, Y - 0.04, 0.24), "-y")
    microfono(M, (0.62, 1.52, alto), (0.72, 1.72, 1.34), (0.1, 1.98, 1.08), "spugna")      # quello di Ninetta
    microfono(M, (-1.2, 1.5, alto), (-0.86, 1.56, 1.3), (-1.3, 1.84, 1.06))
    microfono(M, (1.28, 1.56, alto), (1.52, 1.6, 1.28), (1.06, 1.9, 1.06))
    sedia(M, 0.1, 2.52, 0)
    sedia(M, -1.3, 2.5, 0.25, "ocra")
    sedia(M, 1.1, 2.56, -0.5, "ocra")
    # sul tavolo di Ninetta: portatile (di spalle al vetro), fogli, tazza, cuffie
    box("portatile", (-0.36, 1.78, alto), (0.33, 0.23, 0.016), M["antracite"], 0.25)
    gira(box("portatile_schermo", (0, 0, 0), (0.33, 0.008, 0.22), M["antracite"]), T(-0.392, 1.665, alto + 0.014, 0.3, 0, 0.25))
    gira(quadro("fig_scaletta", (0, 0.006, 0.112), 0.31, 0.2, M["accesi"], "+y", riq("scaletta")), T(-0.392, 1.665, alto + 0.014, 0.3, 0, 0.25))
    for k, (x, y, a) in enumerate(((0.14, 1.72, 0.1), (0.3, 1.66, -0.22), (-0.72, 1.7, 0.4), (0.84, 1.62, 0.3))):
        gira(quadro("foglio", (0, 0, 0), 0.21, 0.28, M["fogli"], "-y", riq("foglio0")), T(x, y, alto + 0.002 + k * 0.001, -math.pi / 2, 0, a + math.pi))
    tazza(M, 0.44, 1.8, alto)
    cuffie(M, -0.95, 1.8, alto, 0.5)
    box("lampada_onda", (0.28, 1.46, alto), (0.1, 0.06, 0.03), M["plastica"])
    for k in range(9):                                                # i tasti del portatile
        gira(box("portatile_fila", (-0.128 + k * 0.032, 0, 0.016), (0.026, 0.1, 0.002), M["plastica"]), T(-0.36, 1.76, alto, 0, 0, 0.25))
    cilindro("spia", (0.28, 1.46, alto + 0.03), 0.022, 0.035, M["spia"], lati=10)


# ------------------------------------------------------------------ la regia e l'ingresso

def regia(M):
    """Il banco del tecnico davanti al vetro: mixer, due schermi, casse, lettori; accanto il mobile degli apparati col registratore a bobine."""
    x0, x1, ya, yb, alto = -2.72, 0.52, 0.06, VETRO_Y, 0.74
    box("banco_regia", ((x0 + x1) / 2, (ya + yb) / 2, alto - 0.04), (x1 - x0, yb - ya, 0.04), M["betulla"])
    for x in (x0 + 0.02, -0.02 + x1):
        box("fianco_regia", (x, (ya + yb) / 2, 0), (0.04, yb - ya - 0.06, alto - 0.04), M["blu_radio"])
    box("cassettiera", (x0 + 0.3, (ya + yb) / 2, 0.04), (0.44, yb - ya - 0.1, alto - 0.1), M["blu_radio"])
    for k in range(3):
        box("cassetto", (x0 + 0.3, ya + 0.04, 0.07 + k * 0.21), (0.4, 0.02, 0.19), M["panna"])
        F.maniglia(M, (x0 + 0.3, ya + 0.03, 0.165 + k * 0.21), "-y", 0.13, "antracite")
    F.serratura(M, (x0 + 0.45, ya + 0.03, 0.64), "-y", "cromo")
    m = T(-0.95, 0.34, alto, math.radians(9))                         # il mixer, inclinato verso chi lo usa
    gira(box("mixer", (0, 0, 0.02), (1.16, 0.5, 0.06), M["antracite"]), m)
    gira(quadro("fig_mixer", (0, 0, 0), 1.12, 0.47, M["fogli"], "-y", riq("mixer")), m @ T(0, 0, 0.083, -math.pi / 2))
    _, _, lx, ly = RT.POSTI["mixer"]
    caso = random.Random(8)

    def sul(px, py):                                                  # un punto del disegno, sul piano del mixer
        return (px / lx - 0.5) * 1.12, (0.5 - py / ly) * 0.47
    for k in range(19):                                               # i cursori e le manopole, in rilievo, dove sono le fessure disegnate
        x, y = sul(16.5 + k * 18.5, caso.uniform(102, 140)) if k < 16 else sul(322 + (k - 16) * 20, 112 + (k - 16) * 10)
        gira(box("cursore", (x, y, 0.082), (0.032, 0.026, 0.014), M["spugna" if k in (9, 18) else "ocra" if 11 < k < 16 else "panna"]), m)
        gira(box("cursore_riga", (x, y, 0.096), (0.03, 0.004, 0.0008), M["plastica"]), m)
        for q in range(4 if k < 16 else 0):
            x, y = sul(16.5 + k * 18.5, 30 + q * 13)
            gira(tornito("manopola", [(0.013, 0), (0.0115, 0.013), (0.0005, 0.0135)], M[("spugna", "ocra", "blu_radio", "panna")[q]], T(x, y, 0.083), 9), m)
            gira(box("manopola_segno", (0, 0.006, 0.0135), (0.0025, 0.011, 0.0008), M["plastica"]), m @ T(x, y, 0.083, 0, 0, caso.uniform(-2.2, 2.2)))
    for s in (-1, 1):
        gira(box("mixer_fianco", (s * 0.59, 0, 0.0), (0.025, 0.53, 0.1), M["betulla"]), m)
    for x, f, a in ((-1.28, "onde", 0.16), (-0.62, "scaletta", -0.16)):       # bassi, per vedere lo studio
        p = T(x, 0.66, alto, 0, 0, a)
        gira(box("schermo_piede", (0, 0.02, 0), (0.2, 0.13, 0.012), M["plastica"]), p)
        gira(box("schermo_collo", (0, 0.05, 0), (0.05, 0.03, 0.16), M["plastica"]), p)
        gira(box("schermo", (0, 0.015, 0.1), (0.52, 0.035, 0.32), M["plastica"]), p)
        gira(box("schermo_spia", (0.22, -0.0045, 0.107), (0.012, 0.004, 0.004), M["neon_verde"]), p)
        gira(box("schermo_retro", (0, 0.04, 0.15), (0.3, 0.03, 0.2), M["plastica"]), p)
        gira(quadro("fig_s", (0, -0.006, 0.26), 0.49, 0.29, M["accesi"], "-y", riq(f)), p)
    for x, a in ((-1.86, 0.3), (-0.02, -0.3)):                        # le casse
        p = T(x, 0.6, alto, 0, 0, a)
        gira(box("cassa", (0, 0, 0), (0.19, 0.2, 0.3), M["antracite"]), p)
        for z, rr in ((0.1, 0.066), (0.225, 0.034)):
            gira(tornito("cono", [(rr, 0.0), (rr * 0.92, 0.008), (rr * 0.35, -0.012), (0.001, 0.0)], M["ocra"], T(0, -0.101, z, math.pi / 2), 22), p)
            gira(tornito("cono_bordo", [(rr + 0.011, 0), (rr + 0.01, 0.005), (rr, 0.006), (rr - 0.003, 0)], M["plastica"], T(0, -0.1005, z, math.pi / 2), 22), p)
            for q in range(4):
                e = math.pi / 4 + q * math.pi / 2
                gira(F.ferma(F.vite, M, ((rr + 0.0055) * math.cos(e), -0.1055, z + (rr + 0.0055) * math.sin(e)), "-y", 0.0035, "cromo"), p)
    box("lettore", (-2.3, 0.5, alto), (0.46, 0.34, 0.1), M["antracite"])
    foglio(M, "apparato2", (-2.3, 0.328, alto + 0.05), 0.45, "-y", 0.094)
    O.arredo("boombox", 1400, 256, (-2.3, 0.5, alto + 0.1), 0, larghezza=0.46)
    cuffie(M, 0.3, 0.34, alto, -0.4)
    tazza(M, -1.72, 0.26, alto, "panna")
    for k, (x, y, a) in enumerate(((0.05, 0.28, 0.2), (-1.9, 0.3, -0.3))):
        gira(quadro("foglio", (0, 0, 0), 0.21, 0.28, M["fogli"], "-y", riq("foglio0")), T(x, y, alto + 0.002, -math.pi / 2, 0, a))
    sedia(M, -0.95, -0.42, math.pi)
    # gli apparati: mobile, tre pannelli, e sopra il registratore con le due bobine
    x, l = 0.98, 0.72
    box("mobile_apparati", (x, 0.5, 0), (l, 0.56, 0.92), M["blu_radio"])
    box("mobile_piano", (x, 0.5, 0.92), (l + 0.04, 0.6, 0.03), M["betulla"])
    for k in range(3):
        foglio(M, f"apparato{k}", (x, 0.216, 0.76 - k * 0.21), 0.64, "-y", 0.19)
        for s in (-1, 1):
            for q in (-1, 1):
                F.vite(M, (x + s * 0.305, 0.215, 0.76 - k * 0.21 + q * 0.075), "-y", 0.007, "cromo")
    box("mobile_sotto", (x, 0.21, 0.05), (0.64, 0.02, 0.18), M["panna"])
    for c, d, mat in (((x, 0.58, 0.95), (0.62, 0.2, 0.5), "antracite"), ((x, 0.47, 0.95), (0.62, 0.03, 0.14), "cromo")):
        box("registratore", c, d, M[mat])
    for s in (-1, 1):
        px = x + s * 0.155
        tornito("bobina", [(0.135, 0.0), (0.135, 0.02)], M["cromo"], T(px, 0.478, 1.285, math.pi / 2), 36)
        F.tondo("fig_bobina", (px, 0.4565, 1.285), 0.128, M["fogli"], "-y", riq("bobina"))
        cilindro("testina", (px * 0.5 + x * 0.5, 0.44, 1.09 - 0.05), 0.014, 0.03, M["cromo"], lati=8)
    for k in range(6):
        box("tasto", (x - 0.2 + k * 0.08, 0.45, 1.0), (0.055, 0.03, 0.03), M["spugna" if k == 5 else "plastica"])
    tubo("nastro", [(x - 0.155 - 0.095, 0.462, 1.2), (x - 0.11, 0.458, 1.075), (x + 0.11, 0.458, 1.075), (x + 0.155 + 0.095, 0.462, 1.2)], [0.0035] * 4, M["noce_scuro"], 5)
    F.cavo(M, [(x - 0.3, 0.68, 0.97), (x - 0.42, 0.7, 0.9), (x - 0.5, 0.66, alto + 0.01), (-0.3, 0.68, alto + 0.008)], 0.005, "plastica")
    for s, qx in ((-1, -1.86), (1, -0.02)):                            # i cavi delle casse
        F.cavo(M, [(qx, 0.7, alto + 0.06), (qx - s * 0.12, 0.74, alto + 0.01), (-0.95 + s * 0.3, 0.72, alto + 0.008), (-0.95 + s * 0.22, 0.6, alto + 0.05)], 0.004, "plastica")


def disco_di_faccia(M, k, centro, l, verso):
    foglio(M, f"disco{k}", centro, l, verso, l, 0.0, "plastica", sp=0.008)


def dischi(M, r):
    """A sinistra, dalla porta alla regia: lo scaffale dei dischi, coi dorsi in fila e le copertine in vista."""
    y0, y1, fondo, alta = -2.72, -0.86, 0.36, 2.12
    yc, l = (y0 + y1) / 2, y1 - y0
    box("scaffale_schiena", (-X + 0.015, yc, 0), (0.03, l, alta), M["blu_scuro"])
    for k in range(4):
        box("scaffale_montante", (-X + fondo / 2, y0 + 0.015 + k * (l - 0.03) / 3, 0), (fondo, 0.03, alta), M["betulla"])
    for z in (0.05, 0.47, 0.88, 1.29, 1.7, alta - 0.03):
        box("scaffale_ripiano", (-X + fondo / 2, yc, z), (fondo, l, 0.03), M["betulla"])
        box("scaffale_etichetta", (-X + fondo + 0.0015, yc, z + 0.005), (0.003, 0.09, 0.02), M["panna"])
    passo = (l - 0.03) / 3
    for riga, z in enumerate((0.08, 0.5, 0.91, 1.32, 1.73)):
        for col in range(3):
            a = y0 + 0.03 + col * passo
            c, largo = a + (passo - 0.03) / 2, passo - 0.03
            if riga in (2, 3) and (riga + col) % 2:                     # una copertina in vista, appoggiata ai dischi
                disco_di_faccia(M, (riga * 3 + col) % 8, (-X + fondo - 0.05, c, z + 0.165), 0.31, "+x")
                for s in (-1, 1):
                    box("dischi", (-X + 0.17, c + s * (largo / 2 - 0.05), z), (0.27, 0.09, 0.315), M["antracite"])
                    quadro("dorsi", (-X + 0.3075, c + s * (largo / 2 - 0.05), z + 0.158), 0.09, 0.315, M["fogli"], "+x", pezzo_di(f"dorsi{(riga + col) % 4}", 0.1 + 0.4 * (s > 0), 0.2))
                continue
            pieno = largo * (1 if r.random() < 0.5 else r.uniform(0.72, 0.93))
            box("dischi", (-X + 0.17, a + pieno / 2, z), (0.27, pieno - 0.004, 0.315), M["antracite"])
            quadro("dorsi", (-X + 0.3075, a + pieno / 2, z + 0.158), pieno - 0.004, 0.315, M["fogli"], "+x", pezzo_di(f"dorsi{(riga * 3 + col) % 4}", 0, pieno / largo))
    for k, y in enumerate((-2.42, -1.78, -1.2)):                       # sopra lo scaffale: premi e una radio vecchia
        if k != 1:
            tornito("coppa", [(0.05, 0), (0.05, 0.02), (0.014, 0.04), (0.014, 0.1), (0.05, 0.15), (0.062, 0.22), (0.056, 0.22), (0.02, 0.15)], M["ottone"], T(-X + 0.18, y, alta), 14)
    box("radio_legno", (-X + 0.17, -1.8, alta), (0.2, 0.44, 0.27), M["noce"])
    box("radio_tela", (-X + 0.271, -1.88, alta + 0.05), (0.004, 0.22, 0.18), M["ocra"])
    box("radio_scala", (-X + 0.271, -1.68, alta + 0.12), (0.004, 0.13, 0.1), M["panna"])
    for s in (-1, 1):
        tornito("radio_manopola", [(0.022, 0), (0.02, 0.02), (0.001, 0.021)], M["plastica"], T(-X + 0.272, -1.68 + s * 0.035, alta + 0.07, 0, math.pi / 2), 10)


def pezzo_di(nome, da, quanto):
    u0, v0, u1, v1 = riq(nome)
    return (u0 + (u1 - u0) * da, v0, u0 + (u1 - u0) * (da + quanto), v1)


def salottino(M):
    """A destra: il divano di chi aspetta, il tavolino coi fogli, la carta dei paesi e i manifesti."""
    O.arredo("Sofa_01", 2600, 512, (X - 0.47, -1.35, 0), -math.pi / 2, larghezza=1.75)
    zt, tx, ty = 0.42, X - 1.32, -1.4                                   # il tavolino, di noce
    box("tavolino", (tx, ty, zt - 0.035), (0.5, 0.95, 0.035), M["noce"])
    box("tavolino_sotto", (tx, ty, 0.16), (0.42, 0.86, 0.02), M["noce_scuro"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            box("tavolino_gamba", (tx + sx * 0.21, ty + sy * 0.43, 0), (0.04, 0.04, zt - 0.035), M["noce_scuro"])
    for k, (dy, a) in enumerate(((-0.16, 0.2), (0.14, -0.5))):
        gira(quadro("foglio", (0, 0, 0), 0.21, 0.28, M["fogli"], "-y", riq("foglio0" if k else "manifesto2")), T(X - 1.32, -1.4 + dy, zt + 0.003, -math.pi / 2, 0, a - math.pi / 2))
    foglio(M, "mappa", (X - 0.026, -1.35, 1.72), 0.84, "-x", bordo="noce")
    foglio(M, "manifesto0", (X - 0.026, -2.35, 1.72), 0.56, "-x", bordo="antracite")
    foglio(M, "manifesto1", (X - 0.026, -0.35, 1.72), 0.56, "-x", bordo="antracite")
    foglio(M, "manifesto2", (-X + 0.026, -0.42, 1.72), 0.56, "+x", bordo="antracite")
    O.arredo("potted_plant_02", 1400, 512, (X - 0.38, -2.82, 0), 0.4, larghezza=0.62)
    O.arredo("potted_plant_04", 700, 256, (X - 0.3, 0.42, 0), 0, larghezza=0.3)


def interno(M):
    r = random.Random(11)
    N.guscio({**M, "legno": M["blu_radio"], "fascia": M["blu_radio"]}, True)
    quadro("uscita_scritta", (0, -Y + 0.0565, N.VETRINA[3] + 0.18), 0.42, 0.1575, M["accesi"], "+y", riq("uscita"))
    x0, x1, _, z1 = N.VETRINA
    F.interruttore(M, (2.6, -Y, 1.15), "+y", 3, "panna")
    F.canalina(M, [(2.6, -Y, 1.2), (2.6, -Y, 2.9)], "+y", 0.02, "panna")
    F.presa(M, (X, -0.25, 0.3), "-x")
    F.cestino(M, -0.2, -0.02, "plastica", 0.12, 0.28)
    N.quadro("strada", ((x0 + x1) / 2, -Y - 0.1, z1 / 2), x1 - x0, z1, M["strada"], "+y", (0, 0, 1, 1))
    divisorio(M)
    studio(M)
    regia(M)
    dischi(M, r)
    salottino(M)
    for ob in [o for o in bpy.data.objects if o.name.startswith(("sorgente_", "Icosphere"))]:      # gli originali degli arredi: finirebbero nel gioco
        bpy.data.objects.remove(ob, do_unlink=True)
    F.smussa()
    TB.vesti(M, F.FINITI)


CALDO, FREDDO = TB.CALDO, (0.86, 0.93, 1.0)
LUCI = [((x, y, 2.42), 44, CALDO) for x, y in TB.LAMPADE] + [((0, 2.5, 2.5), 22, CALDO), ((0, -2.9, 1.7), 24, FREDDO)]
VEDUTE = (((0.55, -2.95, 1.62), (-0.35, 2.0, 1.25), 17), ((1.95, 1.15, 1.65), (-0.7, 2.6, 1.15), 17), ((-1.2, 0.0, 1.65), (2.3, -2.3, 1.0), 17), ((1.5, -1.0, 1.6), (-2.6, -0.7, 1.05), 17))

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    TB.collega_texture()
    LC.affina()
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
