"""
Interno del tabacchi di paese (oggetto unico "tabacchi_interno"), cassetto della cassa, che nel gioco si apre ("tabacchi_cassetto"),
e mazzetto di banconote ("tabacchi_mazzetta"): ci si entra a piedi dalla porta (Missions/Tabacchi.cs). Bar e tabacchi insieme, come quelli veri:
stanza 5 x 6 m alta 3, in fondo il bancone con la cassa a destra e la macchina del caffè dietro a sinistra, la parete dei pacchetti
con la T, il frigo delle bibite, le riviste, il tavolino alto. Marche tutte inventate.

Convenzioni (come Tools/modelli/sala_slot.py): origine al centro del pavimento, la porta sulla parete a -Y, il bancone verso +Y.
In Unity (x, z, y). Le posizioni scritte qui sotto sono ripetute in Tabacchi.cs: se si spostano, si cambiano insieme.

    blender -b -t 4 --python Tools/modelli/tabacchi.py                 # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/tabacchi.py -- --senza-anteprima
"""
import math
import os
import random
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comune import (CARTELLA_ANTEPRIME, RADICE, _collega, box, cilindro, esporta_prop, materiale, nuova_scena,  # noqa: E402
                     scritta, srgb, uv_cubo)

CARTELLA_TEX = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Textures", "props")
X, Y, ALTA = 2.5, 3.0, 3.0
# ---- usate anche dal gioco (Tabacchi.cs)
BANCO_X, BANCO_Y, BANCO_ALTO = (-1.6, 2.5), (0.85, 1.45), 1.05
CASSA = (1.15, 1.2)                     # centro della cassa, sul bancone
TAVOLINO = (-1.75, -0.45)


def salva(nome, rgb):
    """rgb: righe dall'alto, 0-255."""
    h, w, _ = rgb.shape
    im = bpy.data.images.new(nome, w, h)
    px = np.ones((h, w, 4))
    px[:, :, :3] = np.clip(rgb[::-1], 0, 255) / 255
    im.pixels = px.ravel()
    im.filepath_raw = os.path.join(CARTELLA_TEX, nome + ".png")
    im.file_format = "PNG"
    im.save()


def tex_pacchetti():
    """La parete delle sigarette: 16 pacchetti per fila, 6 file, ognuna di una marca o due; sotto, il prezzo."""
    rng = np.random.default_rng(4)
    w, h = 256, 192
    rgb = np.full((h, w, 3), 40.0)
    fondi = [(196, 32, 38), (238, 234, 222), (30, 58, 120), (214, 170, 60), (36, 96, 62), (120, 30, 60), (70, 140, 180), (28, 28, 32)]
    for f in range(6):
        y0 = f * 32
        rgb[y0 + 27:y0 + 32] = (150, 108, 66)                  # ripiano
        marca = None
        for p in range(16):
            x0 = p * 16
            if p % 4 == 0 or rng.random() < 0.15:
                marca = (fondi[rng.integers(len(fondi))], fondi[rng.integers(len(fondi))], rng.integers(3))
            a, b, tipo = marca
            if rng.random() < 0.05:
                continue                                        # venduto
            c = rgb[y0 + 4:y0 + 27, x0 + 1:x0 + 15]
            c[:] = a
            c[14:] = (228, 226, 218)                            # la fascia delle avvertenze, in basso
            c[16:17, 2:12] = c[19:20, 3:11] = (30, 30, 30)
            if tipo == 0:
                c[3:7] = b
            elif tipo == 1:
                c[2:10, 4:10] = b
            else:
                for k in range(8):
                    c[2 + k, max(0, 6 - k):8 + k] = b
            c[0] *= 0.7
            c[:, 0] *= 0.75
        for p in range(0, 16, 4):
            rgb[y0 + 28:y0 + 31, p * 16 + 5:p * 16 + 13] = (244, 240, 210)
    salva("tab_pacchetti", rgb + rng.normal(0, 3, (h, w, 1)))


def tex_riviste():
    rng = np.random.default_rng(9)
    w, h = 128, 128
    rgb = np.full((h, w, 3), 52.0)
    for f in range(4):
        for p in range(5):
            x0, y0 = p * 25 + 2, f * 32 + 2
            c = rgb[y0:y0 + 28, x0:x0 + 22]
            fondo = rng.integers(60, 250, 3)
            c[:] = fondo
            c[2:7, 1:21] = rng.choice([(250, 246, 236), (230, 40, 50), (250, 210, 40)])   # testata
            yy, xx = np.mgrid[0:28, 0:22]
            c[(xx - 11) ** 2 + (yy - 14) ** 2 < 20] = (214, 164, 130)                    # una faccia
            c[(yy > 18) & (abs(xx - 11) < yy - 12)] = rng.integers(20, 200, 3)
            c[24:26, 3:15] = (250, 250, 250)
    salva("tab_riviste", rgb)


def tex_gratta():
    """Il blocco dei gratta e vinci sul bancone: strisce di biglietti a colori."""
    rng = np.random.default_rng(2)
    rgb = np.full((64, 64, 3), 230.0)
    for f in range(4):
        for p in range(4):
            c = rgb[f * 16 + 1:f * 16 + 15, p * 16 + 1:p * 16 + 15]
            c[:] = [(240, 190, 30), (214, 40, 60), (40, 150, 90), (60, 90, 200)][(p + f * 3) % 4]
            c[2:5, 2:12] = (255, 250, 220)
            for k in range(3):
                c[8:12, 2 + k * 4:5 + k * 4] = rng.integers(150, 210)
    salva("tab_gratta", rgb)


def tex_bibite():
    """Dentro il frigo: quattro ripiani di bottiglie e lattine."""
    rng = np.random.default_rng(6)
    w, h = 64, 128
    rgb = np.zeros((h, w, 3)) + np.linspace(226, 180, h)[:, None, None] * np.array([0.92, 0.98, 1.0])
    for f in range(4):
        y1 = (f + 1) * 32 - 3
        rgb[y1:y1 + 3] = (120, 128, 136)
        for p in range(8):
            col = [(200, 30, 36), (240, 130, 30), (60, 130, 60), (110, 70, 40), (230, 220, 90), (160, 200, 230)][rng.integers(6) if p % 2 == 0 else (p * 5 + f) % 6]
            alto = 24 if f < 2 else 15
            rgb[y1 - alto:y1, p * 8 + 1:p * 8 + 7] = col
            if f < 2:
                rgb[y1 - alto:y1 - 17, p * 8 + 1:p * 8 + 3] = rgb[y1 - alto:y1 - 17, p * 8 + 5:p * 8 + 7] = (196, 206, 210)
            rgb[y1 - 11:y1 - 6, p * 8 + 1:p * 8 + 7] = (246, 244, 236)
            rgb[y1 - alto:y1, p * 8 + 1] *= 0.8
    salva("tab_bibite", rgb)


def tex_cementine():
    """Le cementine dei pavimenti salentini: quattro mattonelle che fanno un disegno."""
    n = 128
    yy, xx = (np.mgrid[0:n, 0:n] + 0.5) / n * 2 - 1
    r = np.sqrt(xx ** 2 + yy ** 2)
    a = np.arctan2(yy, xx)
    rgb = np.full((n, n, 3), 0.0) + (206, 194, 170)
    rgb[abs(abs(xx) + abs(yy) - 1) < 0.10] = (124, 48, 40)
    rgb[r < 0.50 + 0.16 * np.cos(8 * a)] = (92, 100, 104)
    rgb[r < 0.30 + 0.08 * np.cos(8 * a)] = (206, 194, 170)
    rgb[r < 0.14] = (124, 48, 40)
    d = np.sqrt((1 - abs(xx)) ** 2 + (1 - abs(yy)) ** 2)
    rgb[d < 0.34] = (92, 100, 104)
    rgb[d < 0.2] = (206, 180, 120)
    rgb[(abs(xx) < 0.012) | (abs(yy) < 0.012) | (abs(xx) > 0.99) | (abs(yy) > 0.99)] *= 0.72
    salva("tab_cementine", rgb * (0.93 + 0.1 * np.random.default_rng(1).random((n // 8, n // 8)).repeat(8, 0).repeat(8, 1))[:, :, None])


def mt(nome, tex):
    m = materiale(nome, (1, 1, 1))
    m["tex"] = "props/" + tex
    return m


def quadro(nome, centro, larga, alta, mat, verso, ripeti=(1, 1), inclina=0.0):
    """Un pannello con la texture intera, in piedi, centrato in centro; verso: dove guarda."""
    me = bpy.data.meshes.new(nome)
    me.from_pydata([(-larga / 2, 0, -alta / 2), (larga / 2, 0, -alta / 2), (larga / 2, 0, alta / 2), (-larga / 2, 0, alta / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (ripeti[0], 0), ripeti, (0, ripeti[1]))):
        uv.data[i].uv = c
    me.materials.append(mat)
    rz = {"-y": 0.0, "+x": math.pi / 2, "+y": math.pi, "-x": -math.pi / 2}[verso]
    me.transform(Matrix.Translation(centro) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(inclina, 4, "X"))
    ob = bpy.data.objects.new(nome, me)
    _collega(ob)
    return ob


def materiali():
    return {
        "pavimento": mt("tab_cementine", "tab_cementine"), "pacchetti": mt("tab_pacchetti", "tab_pacchetti"), "riviste": mt("tab_riviste", "tab_riviste"),
        "gratta": mt("tab_gratta", "tab_gratta"), "bibite": mt("schermo_bibite", "tab_bibite"),            # il frigo è illuminato dentro
        "muro": materiale("tab_muro", srgb(226, 214, 186)), "zoccolo": materiale("tab_zoccolo", srgb(104, 66, 42)), "soffitto": materiale("tab_soffitto", srgb(232, 228, 216)),
        "legno": materiale("tab_legno", srgb(134, 84, 48)), "legno_scuro": materiale("tab_legno_scuro", srgb(84, 50, 30)), "marmo": materiale("tab_marmo", srgb(222, 218, 208)),
        "acciaio": materiale("tab_acciaio", srgb(178, 180, 184)), "nero": materiale("tab_nero", srgb(28, 28, 32)), "bianco": materiale("tab_bianco", srgb(244, 242, 234)),
        "rosso": materiale("tab_rosso", srgb(178, 34, 34)), "blu": materiale("tab_blu", srgb(24, 60, 122)), "giallo": materiale("tab_giallo", srgb(236, 190, 50)),
        "verde": materiale("tab_verde", srgb(52, 104, 62)), "vetro": materiale("tab_porta_vetro", srgb(150, 176, 186)),
        "neon_bianco": materiale("neon_tab", srgb(255, 250, 236), emissione=srgb(255, 250, 236)), "neon_verde": materiale("neon_cassa", srgb(70, 240, 120), emissione=srgb(70, 240, 120)),
    }


def cassa(M):
    """Registratore di cassa: il cassetto è un oggetto a parte, qui resta il vuoto."""
    x, y = CASSA
    z = BANCO_ALTO
    box("cassa_base_sotto", (x, y, z), (0.44, 0.44, 0.02), M["nero"])
    for s in (-1, 1):
        box("cassa_fianco", (x + s * 0.21, y, z), (0.02, 0.44, 0.13), M["nero"])
    box("cassa_dietro", (x, y - 0.21, z), (0.44, 0.02, 0.13), M["nero"])
    box("cassa_sopra", (x, y, z + 0.13), (0.44, 0.44, 0.02), M["nero"])
    box("cassa_corpo", (x, y - 0.05, z + 0.15), (0.34, 0.28, 0.12), M["acciaio"])
    box("cassa_tasti", (x + 0.03, y + 0.02, z + 0.27), (0.22, 0.12, 0.012), M["nero"])
    for i in range(4):
        for j in range(3):
            box("tasto", (x - 0.045 + i * 0.05, y - 0.015 + j * 0.036, z + 0.28), (0.034, 0.024, 0.01), M["rosso"] if (i, j) == (3, 0) else M["bianco"])
    box("cassa_palo", (x - 0.1, y - 0.12, z + 0.27), (0.04, 0.04, 0.12), M["nero"])
    box("cassa_display", (x - 0.1, y - 0.12, z + 0.37), (0.2, 0.06, 0.09), M["nero"])
    for v, d in ((-0.033, "-y"), (0.033, "+y")):
        scritta("1,20", (x - 0.1, y - 0.12 + v, z + 0.413), 0.045, M["neon_verde"], d, 0.002)


def cassetto(M):
    """Origine al centro della cassa: si apre verso +Y, cioè verso chi sta alla cassa."""
    box("cassetto_fondo", (0, 0, 0.025), (0.38, 0.40, 0.01), M["acciaio"])
    box("cassetto_fronte", (0, 0.205, 0.022), (0.40, 0.02, 0.105), M["nero"])
    for x in (-0.19, 0.19):
        box("cassetto_lato", (x, 0, 0.025), (0.01, 0.40, 0.07), M["acciaio"])
    box("cassetto_dietro", (0, -0.195, 0.025), (0.38, 0.01, 0.07), M["acciaio"])
    euro = [materiale("tab_banconota_%d" % i, srgb(*c)) for i, c in enumerate(((206, 140, 110), (96, 140, 180), (222, 160, 80)))]   # dieci, venti, cinquanta
    for i, m in enumerate(euro):
        box("divisorio", (-0.065 + i * 0.125, -0.03, 0.03), (0.006, 0.32, 0.05), M["acciaio"])
        box("banconote", (-0.127 + i * 0.125, -0.04, 0.035), (0.085, 0.2, 0.03 - i * 0.006), m)
        cilindro("monete", (-0.127 + i * 0.125, 0.13, 0.035), 0.03, 0.02, M["giallo" if i else "acciaio"], lati=8)


def mazzetta(M):
    """Un mazzetto di banconote con l'elastico: la tabaccaia ne mette uno alla volta sul bancone. Origine alla base."""
    dieci = bpy.data.materials["tab_banconota_0"]
    box("mazzetta", (0, 0, 0), (0.127, 0.067, 0.014), dieci)
    box("mazzetta_bordo", (0, 0, 0.003), (0.1285, 0.0685, 0.003), M["bianco"])
    box("elastico", (0.01, 0, -0.0005), (0.006, 0.07, 0.0155), M["verde"])


def svuota_scena():
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH"]:
        bpy.data.objects.remove(o, do_unlink=True)


def costruisci(M):
    rng = random.Random(3)
    # ---- scatola
    uv_cubo(box("pavimento", (0, 0, -0.3), (2 * X + 0.6, 2 * Y + 0.6, 0.3), M["pavimento"]), 0.5)
    for c, d in (((-X - 0.15, 0, 0), (0.3, 2 * Y + 0.6, ALTA)), ((X + 0.15, 0, 0), (0.3, 2 * Y + 0.6, ALTA)), ((0, Y + 0.15, 0), (2 * X, 0.3, ALTA)), ((0, -Y - 0.15, 0), (2 * X, 0.3, ALTA))):
        box("muro", c, d, M["muro"])
    for c, d in (((-X + 0.01, 0, 0), (0.02, 2 * Y, 0.95)), ((X - 0.01, 0, 0), (0.02, 2 * Y, 0.95)), ((-1.55, -Y + 0.01, 0), (1.9, 0.02, 0.95)), ((1.55, -Y + 0.01, 0), (1.9, 0.02, 0.95))):
        box("zoccolo", c, d, M["zoccolo"])
        box("filo", (c[0], c[1], 0.95), (d[0] + 0.02, d[1] + 0.02, 0.05), M["legno_scuro"])
    box("soffitto", (0, 0, ALTA), (2 * X + 0.6, 2 * Y + 0.6, 0.3), M["soffitto"])
    for y in (-1.5, 1.2):
        box("plafoniera", (0, y, ALTA - 0.06), (1.5, 0.22, 0.06), M["bianco"])
        for s in (-0.05, 0.05):
            box("tubo", (0, y + s, ALTA - 0.09), (1.4, 0.035, 0.035), M["neon_bianco"])

    # ---- ingresso: porta a vetri, vetrina dipinta da dietro, zerbino, orologio
    box("porta_telaio", (0, -Y + 0.03, 0), (1.14, 0.06, 2.3), M["legno_scuro"])
    box("porta_vetro", (0, -Y + 0.065, 0.1), (0.94, 0.02, 2.08), M["vetro"])
    box("porta_maniglione", (0.36, -Y + 0.11, 0.85), (0.04, 0.05, 0.5), M["acciaio"])
    scritta("ORARI  7:30 - 20:30", (0, -Y + 0.08, 1.62), 0.05, M["bianco"], "+y", 0.002)
    box("vetrina_telaio", (1.6, -Y + 0.03, 1.0), (1.4, 0.06, 1.3), M["legno_scuro"])
    box("vetrina_vetro", (1.6, -Y + 0.065, 1.07), (1.26, 0.02, 1.16), M["vetro"])
    box("zerbino", (0, -2.45, 0), (1.0, 0.6, 0.015), M["nero"])
    o = cilindro("orologio", (0, 0, 0), 0.17, 0.04, M["bianco"], lati=20)
    o.data.transform(Matrix.Translation((0, -Y + 0.05, 2.62)) @ Matrix.Rotation(-math.pi / 2, 4, "X"))
    for a, lu in ((0.5, 0.09), (2.4, 0.13)):
        box("lancetta", (math.sin(a) * lu / 2, -Y + 0.1, 2.62 + math.cos(a) * lu / 2 - 0.01), (0.02, 0.01, 0.02), M["nero"])
    for a in range(12):
        box("ora", (math.sin(a * math.pi / 6) * 0.14, -Y + 0.095, 2.615 + math.cos(a * math.pi / 6) * 0.14), (0.012, 0.008, 0.012), M["nero"])

    # ---- bancone: legno a riquadri, piano di marmo, poggiapiedi
    bx0, bx1 = BANCO_X
    by0, by1 = BANCO_Y
    bm, bl = (bx0 + bx1) / 2, bx1 - bx0
    box("banco", (bm, (by0 + by1) / 2 + 0.03, 0), (bl, by1 - by0 - 0.06, BANCO_ALTO - 0.04), M["legno"])
    box("banco_zoccolo", (bm, by0 + 0.05, 0), (bl, 0.05, 0.12), M["nero"])
    box("banco_piano", (bm, (by0 + by1) / 2, BANCO_ALTO - 0.04), (bl + 0.04, by1 - by0 + 0.04, 0.04), M["marmo"])
    for i in range(6):
        x = bx0 + bl * (i + 0.5) / 6
        box("riquadro", (x, by0 + 0.055, 0.22), (bl / 6 - 0.12, 0.02, 0.66), M["legno_scuro"])
        box("riquadro_dentro", (x, by0 + 0.045, 0.27), (bl / 6 - 0.2, 0.02, 0.56), M["legno"])
    box("sportello", (-2.05, (by0 + by1) / 2, BANCO_ALTO - 0.05), (0.9, 0.5, 0.04), M["legno_scuro"])
    cassa(M)
    # sul bancone: gratta e vinci, caramelle, accendini, piattino, campanello
    quadro("gratta", (2.05, 1.02, BANCO_ALTO + 0.22), 0.62, 0.42, M["gratta"], "-y", inclina=-0.25)
    box("gratta_base", (2.05, 1.12, BANCO_ALTO), (0.64, 0.16, 0.03), M["nero"])
    for i, c in enumerate(("rosso", "giallo", "verde")):
        x = 0.42 - i * 0.17
        cilindro("barattolo", (x, 1.03, BANCO_ALTO), 0.065, 0.15, M[c], lati=10)
        cilindro("tappo", (x, 1.03, BANCO_ALTO + 0.15), 0.068, 0.03, M["acciaio"], lati=10)
    box("espositore", (1.62, 1.0, BANCO_ALTO), (0.2, 0.12, 0.1), M["nero"])
    for i in range(6):
        for j in range(2):
            box("accendino", (1.55 + i * 0.028, 0.97 + j * 0.05, BANCO_ALTO + 0.06), (0.016, 0.014, 0.08), M[rng.choice(("rosso", "blu", "giallo", "verde", "bianco"))])
    for x in (-1.25, -0.85):
        cilindro("piattino", (x, 1.05, BANCO_ALTO), 0.06, 0.012, M["bianco"], lati=12)
        cilindro("tazzina", (x, 1.05, BANCO_ALTO + 0.012), 0.024, 0.05, M["bianco"], lati=10, raggio_alto=0.034)
    box("zucchero", (-0.5, 1.12, BANCO_ALTO), (0.14, 0.1, 0.09), M["acciaio"])

    # ---- dietro: a destra la parete dei pacchetti con la T, a sinistra il mobile del caffè
    box("scaffale", (0.95, Y - 0.1, 0.0), (3.1, 0.2, 2.35), M["legno"])
    quadro("pacchetti", (0.95, Y - 0.205, 1.62), 2.96, 1.36, M["pacchetti"], "-y", (2.6, 1))
    box("cassettiera", (0.95, Y - 0.24, 0), (3.1, 0.3, 0.88), M["legno_scuro"])
    for i in range(6):
        box("pomello", (-0.35 + i * 0.52, Y - 0.4, 0.55), (0.1, 0.02, 0.02), M["giallo"])
    box("insegna", (0.95, Y - 0.12, 2.42), (3.1, 0.1, 0.44), M["blu"])
    scritta("SALI  E  TABACCHI", (1.2, Y - 0.18, 2.64), 0.19, M["bianco"], "-y", 0.01)
    box("t_nera", (-0.35, Y - 0.19, 2.42), (0.34, 0.02, 0.44), M["nero"])
    scritta("T", (-0.35, Y - 0.205, 2.64), 0.32, M["bianco"], "-y", 0.01)
    box("retro", (-1.6, Y - 0.25, 0), (1.8, 0.5, 0.92), M["legno"])
    box("retro_piano", (-1.6, Y - 0.25, 0.92), (1.84, 0.54, 0.04), M["marmo"])
    z = 0.96                                                    # macchina del caffè a due gruppi
    box("macchina", (-1.55, Y - 0.24, z + 0.05), (0.78, 0.4, 0.14), M["acciaio"])
    box("macchina_dietro", (-1.55, Y - 0.13, z + 0.19), (0.78, 0.2, 0.2), M["acciaio"])
    box("macchina_sopra", (-1.55, Y - 0.24, z + 0.39), (0.82, 0.42, 0.1), M["rosso"])
    scritta("LA LECCESE", (-1.55, Y - 0.455, z + 0.44), 0.055, M["bianco"], "-y", 0.002)
    for s in (-0.18, 0.18):
        cilindro("gruppo", (-1.55 + s, Y - 0.33, z + 0.28), 0.045, 0.1, M["nero"], lati=10)
        box("manico", (-1.55 + s, Y - 0.45, z + 0.28), (0.03, 0.18, 0.03), M["nero"])
    for i in range(5):
        cilindro("tazze", (-1.87 + i * 0.16, Y - 0.22, z + 0.49), 0.034, 0.06 + 0.05 * (i % 2), M["bianco"], lati=8)
    box("macinino", (-0.88, Y - 0.24, z), (0.16, 0.22, 0.3), M["nero"])
    cilindro("macinino_campana", (-0.88, Y - 0.24, z + 0.3), 0.06, 0.18, M["legno_scuro"], lati=10, raggio_alto=0.1)
    for k, zz in enumerate((1.72, 2.12)):
        box("mensola", (-1.6, Y - 0.11, zz), (1.7, 0.22, 0.03), M["legno_scuro"])
        for i in range(9):
            h = rng.uniform(0.2, 0.29)
            c = M[rng.choice(("verde", "legno_scuro", "giallo", "rosso", "bianco"))]
            x = -2.33 + i * 0.18
            cilindro("bottiglia", (x, Y - 0.11, zz + 0.03), 0.036, h * 0.68, c, lati=8)
            cilindro("collo", (x, Y - 0.11, zz + 0.03 + h * 0.68), 0.032, h * 0.32, c, lati=8, raggio_alto=0.012)
    scritta("Oggi non si fa credito", (-1.6, Y - 0.02, 2.68), 0.11, M["rosso"], "-y", 0.004)
    scritta("Domani sì", (-1.6, Y - 0.02, 2.52), 0.11, M["rosso"], "-y", 0.004)

    # ---- sinistra: frigo delle bibite e tavolino alto
    fx, fy = -X + 0.33, -1.75
    box("frigo", (fx, fy, 0), (0.62, 0.72, 2.0), M["bianco"])
    box("frigo_bordo", (fx + 0.315, fy, 0.2), (0.02, 0.66, 1.52), M["nero"])
    quadro("frigo_bibite", (fx + 0.33, fy, 0.96), 0.56, 1.42, M["bibite"], "+x")
    box("frigo_maniglia", (fx + 0.35, fy + 0.3, 0.7), (0.03, 0.03, 0.5), M["acciaio"])
    box("frigo_testa", (fx + 0.315, fy, 1.74), (0.02, 0.68, 0.22), M["rosso"])
    scritta("GASSOSA ZAGARELLA", (fx + 0.335, fy, 1.85), 0.045, M["bianco"], "+x", 0.004)
    tx, ty = TAVOLINO
    cilindro("tavolino_piede", (tx, ty, 0), 0.22, 0.03, M["nero"], lati=14)
    cilindro("tavolino_gamba", (tx, ty, 0.03), 0.035, 1.02, M["nero"], lati=8)
    cilindro("tavolino_piano", (tx, ty, 1.05), 0.32, 0.035, M["marmo"], lati=18)
    box("giornale", (tx + 0.05, ty - 0.02, 1.085), (0.34, 0.26, 0.012), M["bianco"], 0.4)
    scritta("VIETATO FUMARE", (-X + 0.02, ty, 1.95), 0.085, M["rosso"], "+x", 0.004)
    scritta("(comprate e andate fuori)", (-X + 0.02, ty, 1.82), 0.045, M["nero"], "+x", 0.002)

    # ---- destra: espositore delle riviste, patatine, calendario
    box("rastrelliera", (X - 0.1, -1.25, 0.35), (0.2, 1.9, 1.5), M["legno_scuro"])
    quadro("riviste", (X - 0.215, -1.25, 1.12), 1.8, 1.4, M["riviste"], "-x")
    box("rastrelliera_piede", (X - 0.2, -1.25, 0), (0.4, 1.9, 0.35), M["legno"])
    for i in range(7):
        box("patatine", (X - 0.25, -2.05 + i * 0.26, 0.35), (0.1, 0.19, 0.25), M[("giallo", "rosso", "verde", "giallo", "blu", "rosso", "giallo")[i]], rng.uniform(-0.15, 0.15))
    box("calendario", (X - 0.02, 0.35, 1.5), (0.02, 0.42, 0.6), M["bianco"])
    box("calendario_foto", (X - 0.035, 0.35, 1.78), (0.01, 0.38, 0.28), M["blu"])
    scritta("GENNAIO", (X - 0.035, 0.35, 1.71), 0.045, M["rosso"], "-x", 0.002)


def collega_texture():
    for m in bpy.data.materials:
        if m.get("tex"):
            nodi = m.node_tree
            t = nodi.nodes.new("ShaderNodeTexImage")
            t.image = bpy.data.images.load(os.path.join(CARTELLA_TEX, m["tex"].split("/")[-1] + ".png"), check_existing=False)
            nodi.links.new(t.outputs["Color"], next(n for n in nodi.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"])


def anteprima(nome, da, verso, lente):
    sc = bpy.context.scene
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
    _collega(cam)
    cam.location, cam.data.lens, sc.camera = da, lente, cam
    cam.rotation_euler = (Vector(verso) - Vector(da)).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(CARTELLA_ANTEPRIME, nome + ".png")
    bpy.ops.render.render(write_still=True)
    print("ANTEPRIMA", sc.render.filepath)


nuova_scena()
for f in (tex_pacchetti, tex_riviste, tex_gratta, tex_bibite, tex_cementine):
    f()
M = materiali()
cassetto(M)
esporta_prop("tabacchi_cassetto")
svuota_scena()
mazzetta(M)
esporta_prop("tabacchi_mazzetta")
svuota_scena()
costruisci(M)
esporta_prop("tabacchi_interno")
print("TRIANGOLI", sum(len(p.vertices) - 2 for o in bpy.context.scene.objects if o.type == "MESH" for p in o.data.polygons))
if "--senza-anteprima" not in sys.argv:
    collega_texture()
    for y in (-1.5, 1.2):
        luce = bpy.data.objects.new("l", bpy.data.lights.new("l", "AREA"))
        _collega(luce)
        luce.location, luce.data.energy, luce.data.size, luce.data.color = (0, y, ALTA - 0.15), 75, 1.2, (1, .97, .9)
    sc = bpy.context.scene
    sc.render.engine, sc.cycles.samples, sc.cycles.device, sc.cycles.use_denoising = "CYCLES", 20, "CPU", True
    sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x, sc.render.resolution_y = 1120, 630
    os.makedirs(CARTELLA_ANTEPRIME, exist_ok=True)
    anteprima("tabacchi_interno_1", (-0.3, -2.75, 1.7), (0.15, 1.6, 1.25), 17)
    anteprima("tabacchi_interno_2", (1.9, 2.3, 2.0), (-1.2, -2.2, 0.8), 17)
