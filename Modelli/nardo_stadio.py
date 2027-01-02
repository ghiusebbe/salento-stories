"""
Stadio Giovanni Paolo II di Nardò (nardo_stadio), com'è dopo i lavori del 2021-2024: tribuna coperta da 106 m su via Rubichi, gradinata
scoperta di fronte, curva di tubi e portale di pietra su via XX Settembre, campetto e spogliatoi su via Petraroli, quattro torri faro.

    python3 Tools/modelli/nardo_stadio_fogli.py                                              (i fogli disegnati)
    blender -b Modelli/nardo_stadio.blend --python Modelli/nardo_stadio.py

Coordinate: origine quasi al centro del campo, u = x lungo il campo verso la curva (sud-est vero), v = y verso la gradinata (nord-est),
z = 0 in terra. Il luogo in world.json lo gira di 31,1 gradi (heading). Fonti e misure: Tools/sorgenti/nardo_stadio/.
I pezzi che si ripetono negli stadi di paese (gradinate, rete, porte, torri) stanno in stadio_pezzi.py.
"""
import math
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
import scultura
import stadio_pezzi as sp
from stadio_pezzi import F, FAR, U, Spalto, anta, blocco, corrimano, lato, scalinata

ID = "nardo_stadio"
M = lambda n: "nar_" + n
CE, FE, BI, TF, GI, RO, NE, VE, MU, PL, AC, BR, PT, TP, SI, GR2, PG, LG, CO, GS, MA = (M(n) for n in (
    "cemento", "ferro", "bianco", "torri", "giallo", "granata_t", "nero", "vetri", "muro", "intonaco", "acciaio", "plexi", "pietra", "tetto_piano", "siepe",
    "gradini", "parapetto", "lamiera", "cornice", "verde", "persiane"))
GR, SO, YE, P1, P2, RI, PV, TE, TT, SF, PN, CA, IN, LA, SB, SG, ST, PA, RH, GP = (M(n) for n in (
    "gradoni", "sotto", "scale", "prato_a", "prato_b", "righe", "piazzale", "terra", "tettoia", "soffitto", "pannelli", "cartelloni", "insegne", "lampade",
    "seggiolini", "granata", "settori", "pannello", "ringhiere", "scale_grigie"))
COL = {CE: (0.60, 0.58, 0.53), FE: (0.40, 0.42, 0.43), BI: (0.88, 0.87, 0.83), TF: (0.60, 0.60, 0.57), GI: (0.85, 0.62, 0.14), RO: (0.50, 0.10, 0.16),
       NE: (0.10, 0.10, 0.11), VE: (0.24, 0.30, 0.32), MU: (0.80, 0.77, 0.69), PL: (0.84, 0.80, 0.68), AC: (0.33, 0.36, 0.38), BR: (0.72, 0.74, 0.74),
       PT: (0.74, 0.65, 0.48), TP: (0.50, 0.47, 0.42), SI: (0.19, 0.28, 0.11), GR2: (0.62, 0.59, 0.53), PG: (0.56, 0.56, 0.54), LG: (0.50, 0.52, 0.53),
       CO: (0.70, 0.62, 0.47), GS: (0.16, 0.36, 0.25), MA: (0.42, 0.50, 0.52),
       GR: (0.64, 0.61, 0.55), SO: (0.44, 0.42, 0.38), YE: (0.56, 0.20, 0.22), GP: (0.44, 0.43, 0.41), P1: (0.27, 0.42, 0.17), P2: (0.30, 0.455, 0.19), RI: (0.90, 0.91, 0.87),
       PV: (0.66, 0.62, 0.54), TE: (0.70, 0.60, 0.45), RH: (0.30, 0.32, 0.33)}
TILE = {CE: 4.0, MU: 5.0, PL: 5.0, PT: 3.2, CO: 3.2, TP: 6.0, SI: 2.5, GR2: 4.0, PG: 5.0, GR: 4.0, SO: 4.0, P1: 7.0, P2: 7.0, PV: 7.0, TE: 9.0, YE: 2.0, GP: 2.0, RI: 2.0,
        TT: 2.5, SF: 2.5, PN: 2.5}
TILE.update({m: 2.0 for m in (FE, BI, TF, GI, RO, NE, VE, AC, BR, LG, RH, GS, MA)})
kit.COLORS.update(COL)
kit.TILE.update({m: TILE[m] for m in COL})
sp.COL.update(COL)
sp.TILE.update(TILE)
sp.materiali(CE=CE, FE=FE, BI=BI, GI=GI, RO=RO, NE=NE, TF=TF, LA=LA, RH=RH, GR=GR, SO=SO, RI=RI, CA=CA)
DISEGNI = {SB: "posti_bianchi", SG: "posti_granata", CA: "cartelloni", IN: "insegne", LA: "lampade", TT: "tettoia", SF: "soffitto", PN: "pannelli", ST: "settori", PA: "pannello"}

# ---- misure ------------------------------------------------------------------------------------------------------------------------
ZP = 0.10                                                   # piazzali e prato, appena sopra il terreno del gioco
REC = (-58.2, 58.4, -36.0, 36.4)                            # la rete attorno al campo: u0, u1, v0, v1
MURO = (-98.0, 91.6, -54.9, 54.9)                           # il muro di cinta (a nord-ovest di -58 il filo sta a 57)
NV = 57.0
ZC = 3.5                                                    # camminamento davanti alle gradinate
FILE = (0.47, 11)
X0 = 0.2                                                    # mezzeria della tribuna
TEL = [0, 6.35, 10.9, 17.25, 23.6, 29.95, 36.3, 40.9, 46.5, 52.0]      # telai della tribuna, dal centro in fuori
TELAI = sorted({X0 + s * t for t in TEL for s in (-1, 1)})
TRIB = Spalto(X0 - 53, X0 + 53, 4.45, ZC, 0.67, *FILE)
GRAD = Spalto(-21.0, 21.0, 5.8, ZC, 0.72, *FILE)
CURVA = Spalto(-12.9, 12.9, 1.0, 1.25, 0.80, 0.34, 8)
B0, B1 = 2, 6                                               # file tolte per i boccaporti (dalla terza alla settima)
BOCCA = 1.8                                                 # mezza larghezza
tribuna = lambda: lato(0, REC[2], 270)                      # x = u
gradinata = lambda: lato(-0.2, REC[3], 90)                  # x = -u


# ---- i colori dei posti --------------------------------------------------------------------------------------------------------------
LETTERE = {"F": "1111111 1111111 1100000 1100000 1111100 1111100 1100000 1100000", "O": "0111110 1111111 1100011 1100011 1100011 1100011 1111111 0111110",
           "R": "1111110 1111111 1100011 1100011 1111110 1111100 1101110 1100111", "Z": "1111111 1111111 0000111 0001110 0011100 0111000 1111111 1111111",
           "A": "0011100 0111110 1110111 1100011 1100011 1111111 1111111 1100011", "N": "1100011 1110011 1111011 1111111 1101111 1100111 1100011 1100011",
           "D": "1111100 1111110 1100111 1100011 1100011 1100111 1111110 1111100"}
LETTERE["Ò"] = LETTERE["O"]
# chi guarda dal campo legge da +u verso -u: il centro di ogni lettera, in metri dalla mezzeria
SCRITTA = [("F", 33.4), ("O", 27.4), ("R", 22.9), ("Z", 18.4), ("A", 13.3), ("N", -13.3), ("A", -18.4), ("R", -22.9), ("D", -27.4), ("Ò", -33.4)]


def colore_tribuna(i, x):
    x -= X0
    if abs(x) < 6.3:
        return SG                                           # tribuna d'onore
    for l, c in SCRITTA:
        k = math.floor((c - x) / 0.5 + 3.5)                 # colonna della lettera, da sinistra per chi legge
        if 0 <= k < 7 and 1 <= i <= 8 and LETTERE[l].split()[8 - i][k] == "1":
            return SG
        if l == "Ò" and i in (9, 10) and k == (3 if i == 9 else 2):
            return SG
    if abs(x) > 41 and (int(x * 2) * 7 + i * 5) % 11 == 0:
        return SG                                           # qualcuno spaiato, come quelli veri
    return SB


def colore_gradinata(i, x):
    return SG if (int((x + 40) / 0.5) * 7 + i * 5) % 9 == 0 or i == 10 else SB


# ---- campo e recinto ------------------------------------------------------------------------------------------------------------------
def prato():
    sp.campo((P1, P2), 0.5, 2.0, 50.0, 32.0, REC, 14, ZP)


VARCHI = {"rubichi": [(-27.5, -24.5), (24.5, 27.5)], "gradinata": [(-28.5, -25.5), (25.0, 28.0)], "curva": [(-7.0, -4.0)], "campetto": [(-32.5, -28.5)]}


def recinto():
    u0, u1, v0, v1 = REC
    lato(0, v0, 270)
    sp.rete(u0, u1, ZP, varchi=VARCHI["rubichi"], cancello=GI)
    lato(0, v1, 90)
    sp.rete(-u1, -u0, ZP, varchi=[(-b, -a) for a, b in VARCHI["gradinata"][::-1]], cancello=GI)
    lato(u1, 0, 0)
    sp.rete(v0, v1, ZP, varchi=VARCHI["curva"], cancello=GI)
    lato(u0, 0, 180)
    sp.rete(-v1, -v0, ZP, varchi=[(-b, -a) for a, b in VARCHI["campetto"]], cancello=GI)
    k = 0
    for (x, y, g), lungo, salti in (((u1, 0, 0), (-24, 33), [(-9, -2)]), ((0, v1, 90), (-57, 57), [(-30, -23), (23, 30.5)]), ((u0, 0, 180), (-26, 24), [])):
        lato(x, y, g)
        a = lungo[0]
        while a + 6.0 <= lungo[1]:
            b = a + 6.0
            urta = [q for q in salti if a < q[1] and b > q[0]]
            if urta:
                a = urta[0][1]
                continue
            c, r = k % 2, k // 2 % 4
            uv = ((c / 2, 1 - (r + 1) / 4), ((c + 1) / 2, 1 - r / 4))
            kit.box(LG, a + 0.03, b - 0.03, ZP + 0.18, ZP + 1.12, -0.10, -0.05)
            for m in (F, FAR):
                m.piatto(CA, a + 0.05, b - 0.05, ZP + 0.2, ZP + 1.1, -0.105, uv, verso=-1)
            FAR.piatto(LG, a, b, ZP + 0.18, ZP + 1.12, -0.05)
            k += 1
            a = b + 0.1
    # le panchine e il quarto uomo
    lato(0, -33.0, 270)
    for x, l in ((-10.1, 8.3), (11.7, 8.3), (0.3, 2.2)):
        sp.panchina(x, l, ZP, BR, RO, BR)
        FAR.scatola(BR, x - l / 2, x + l / 2, ZP, ZP + 2.1, 0.0, 1.3)
    # i pali con la rete verde che ferma i palloni, all'angolo della tribuna
    lato(u1 + 1.1, 0, 0)
    pali = [-35.0 + 3.3 * i for i in range(7)]
    for x in pali:
        kit.cyl(GS, x, 0, 0, 9.0, 0.05, 0.035, seg=6)
        U.box(x - 0.06, x + 0.06, 0, 3, -0.06, 0.06)
    for i in range(int((pali[-1] - pali[0]) / 0.5) + 1):
        x = pali[0] + 0.5 * i
        for v in (1, -1):
            F.piatto(GS, x - 0.006, x + 0.006, 2.6, 8.8, 0, ((0, 0), (1, 1)), verso=v)
    for i in range(13):
        for v in (1, -1):
            F.piatto(GS, pali[0], pali[-1], 2.6 + 0.516 * i, 2.612 + 0.516 * i, 0, ((0, 0), (1, 1)), verso=v)


# ---- le due gradinate ------------------------------------------------------------------------------------------------------------------
def basso(x0, x1, s, scale):
    """sotto la gradinata, verso il campo: tre gradoni in piedi, il pianerottolo e il muro beige."""
    prof = [(1.0 + s, ZP), (1.0 + s, 0.45), (1.8 + s, 0.45), (1.8 + s, 0.9), (2.6 + s, 0.9), (2.6 + s, 1.35), (4.5 + s, 1.35)]
    for m in (F, FAR):
        m.stendi(GR, x0, x1, prof)
    U.stendi(x0, x1, [(0.6 + s, ZP), (1.0 + s, 0.45), (2.6 + s, 1.35), (4.5 + s, 1.35)])
    blocco(PL, x0, x1, 0, 2.3, 4.5 + s, 4.72 + s)
    FAR.scatola(PL, x0, x1, 0, 2.3, 4.5 + s, 4.72 + s)
    for x, e in ((x0, 0), (x1, 1)):
        kit.wedge(CE, x - 0.12, x + 0.12, [(0.98 + s, 0), (4.5 + s, 0), (4.5 + s, 1.37), (2.58 + s, 1.37), (2.58 + s, 0.92), (1.78 + s, 0.92), (1.78 + s, 0.47), (0.98 + s, 0.47)])
    for i, x in enumerate(scale):
        for j in range(3):
            d, z = 1.0 + s + 0.8 * j, 0.45 * (j + 1)
            kit.box(RO if i % 2 else BI, x - 0.6, x + 0.6, z - 0.45, z - 0.22, d - 0.4, d)
            F.stendi(YE, x - 0.6, x + 0.6, [(d, z + 0.006), (d + 0.3, z + 0.006)])


def davanti(x0, x1, d0, tratti, colore=PG):
    """parapetto con la ringhiera, camminamento e soletta."""
    d1 = d0 + 0.25
    blocco(colore, x0, x1, 3.0, 4.0, d0, d1)
    kit.box(CE, x0, x1, 3.94, 4.02, d0 - 0.03, d1 + 0.03)
    FAR.scatola(colore, x0, x1, 3.0, 4.02, d0, d1)
    corrimano(FE, [(x0 + 0.1, 4.0, d0 + 0.12), (x1 - 0.1, 4.0, d0 + 0.12)], 0.62, passo=2.1, urto=False)
    for a, b, d in tratti:                                  # pavimento, largo d
        for m in (F, FAR):
            m.stendi(GR, a, b, [(d1, ZC), (d, ZC)])
            m.stendi(SO, a, b, [(d, ZC - 0.3), (d0, ZC - 0.3)])
            m.stendi(GR, a, b, [(d, ZC), (d, ZC - 0.3)])
        U.stendi(a, b, [(d1, ZC), (d, ZC)])
        U.stendi(a, b, [(d, ZC - 0.3), (d1, ZC - 0.3)])


def boccaporto(t, x):
    """varco fra i posti: pianerottolo, spalle di lamiera che seguono la pendenza, scala dietro fino a terra."""
    zf = t.z(B0 - 1)
    d0, d1 = t.d(B0), t.d(B1 + 1)
    w = BOCCA
    for s in (-1, 1):
        c = x + s * (w - 0.04)
        prof = [(d0 - 0.05, zf - 0.2), (d1 + 0.05, zf - 0.2), (d1 + 0.05, t.z(B1) + 1.0), (d0 - 0.05, t.z(B0) + 0.95)]
        kit.wedge(LG, c - 0.03, c + 0.03, prof)
        U.cuneo(c - 0.03, c + 0.03, prof)
        kit.tube(FE, (c, t.z(B0) + 0.98, d0 - 0.05), (c, t.z(B1) + 1.03, d1 + 0.05), 0.035, seg=6)
    z1 = t.z(B1 + 1)
    corrimano(FE, [(x - w, z1, d1 + 0.1), (x + w, z1, d1 + 0.1)], 1.0, passo=0.9)
    kit.box(CE, x - w, x + w, z1 - 0.62, z1, d1 - 0.02, d1 + 0.16)
    U.box(x - w, x + w, z1 - 0.62, z1, d1 - 0.02, d1 + 0.16)
    kit.box(GS, x - 0.3, x + 0.3, z1 - 0.56, z1 - 0.34, d1 - 0.05, d1 - 0.02)
    dp = d0 + 1.5                                           # pianerottolo, poi la scala di ferro verso la strada
    blocco(GR2, x - w, x + w, zf - 0.22, zf, d0 - 0.02, dp)
    l = w - 0.3
    fine = dp + 25 * 0.28
    scalinata(LG, x - l, x + l, fine, ZP, dp, zf, lastra=0.03)
    for s in (-1, 1):
        c = x + s * l
        kit.wedge(AC, c - 0.04, c + 0.04, [(dp, zf - 0.35), (fine, ZP), (fine, ZP + 0.28), (dp, zf + 0.02)])
        corrimano(FE, [(c, zf, d0 + 0.1), (c, zf, dp), (c, ZP, fine)], 1.0, passo=1.6)
    kit.box(NE, x - l, x + l, 0, ZP + 0.005, fine - 0.3, fine + 0.05)
    FAR.piatto(NE, x - w, x + w, zf, z1 - 0.6, d1 + 0.05, verso=-1)
    return fine


def da_lontano(t, tratti, foto=None):
    """la pendenza intera, col disegno dei posti preso pari pari dal modello vicino."""
    d0, z0, d1, z1 = t.d(0), t.z(-1), t.d(t.n), t.z(t.n - 1)
    if foto:                                                # l'esportatore vuole il materiale anche nel modello vicino: un francobollo dentro il cemento
        F.stendi(foto, t.x0 + 1, t.x0 + 1.02, [(d1 - 0.3, z1 - 0.10), (d1 - 0.28, z1 - 0.10)])
    for a, b in tratti:
        lu = ((a - t.x0) / (t.x1 - t.x0), (b - t.x0) / (t.x1 - t.x0))
        if foto:
            FAR.stendi(foto, a, b, [(d0, z0 + 0.32), (d1, z1 + 0.32)], [(0, 1)], lu)
        else:
            FAR.stendi(GR, a, b, [(d0, z0), (d1, z1)])
        FAR.stendi(SO, a, b, [(d1, z1 - 0.5), (d0, z0 - 0.5)])
    for x, s in ((t.x0, 1), (t.x1, -1)):
        q = [kit.P(x, z0 - 0.5, d0), kit.P(x, z0 + 0.5, d0), kit.P(x, z1 + 0.9, d1), kit.P(x, z1 - 0.5, d1)]
        FAR.quad(LG, q[::s], [(0, 0), (0, 0.5), (1, 0.5), (1, 0)])


FOTO_T, FOTO_G = M("lontano_t"), M("lontano_g")


def foto_posti(t, bocche, scale, vuoti, colore, nome):
    """immagine della gradinata vista da lontano: un punto per posto, quattro pixel per lato."""
    n = round((t.x1 - t.x0) / 0.5)
    c = {SB: (0.80, 0.79, 0.76), SG: (0.46, 0.11, 0.17), None: COL[GR], GP: COL[GP], YE: COL[YE], "buio": (0.10, 0.10, 0.10)}
    a = np.zeros((t.n, n, 3))
    for i in range(t.n):
        for k in range(n):
            x = t.x0 + (k + 0.5) * 0.5
            che = colore(i, x) if any(p < x < q for p, q in t.pezzi(i, vuoti)) else None
            che = next((q[4] or YE for q in scale if q[0] < x < q[1] and q[2] <= i <= q[3]), che)
            a[i, k] = c["buio" if any(q[0] < x < q[1] and q[2] <= i <= q[3] for q in bocche) else che]
    a = np.kron(a, np.ones((6, 4, 1)))
    a[::6] *= 0.62                                          # l'ombra sotto ogni fila
    a[1::6] *= 0.8
    h, w = a.shape[:2]
    if nome in bpy.data.images:
        bpy.data.images.remove(bpy.data.images[nome])
    im = bpy.data.images.new(nome, w, h)
    im.pixels[:] = np.concatenate([a, np.ones((h, w, 1))], 2).astype(np.float32).ravel()
    im.filepath_raw = os.path.join(kit.HERE, "textures", "nardo_sta_" + nome.split("_", 1)[1] + ".png")
    im.file_format = "PNG"
    im.save()
    return im


FOTO = {}
BT = [X0 + s * c for s in (-1, 1) for c in (8.625, 38.6)]
ST_T = [(X0, 1), (X0 + 15.75, 0), (X0 - 15.75, 0), (X0 + 29.95, 0), (X0 - 29.95, 0), (X0 + 46.5, 1), (X0 - 46.5, 1)]


def tribuna_coperta():
    tribuna()
    t = TRIB
    bocche = [(x - BOCCA, x + BOCCA, B0, B1) for x in BT]
    scale = [(x - 0.55, x + 0.55, 0, 7 if x == X0 else t.n - 1, YE if r else GP) for x, r in ST_T] + [(x - 0.6, x + 0.6, 0, 1, YE) for x in BT]
    box = [(X0 - 6.2, X0 + 6.2, 8, 10)]
    t.gradoni(GR, SO, bocche, scale, YE)
    t.urti(bocche)
    vuoti = bocche + [q[:4] for q in scale] + box
    n = t.posti(vuoti, colore_tribuna)
    print("   posti in tribuna", n)
    FOTO[FOTO_T] = foto_posti(t, bocche, scale, vuoti, colore_tribuna, FOTO_T)
    da_lontano(t, [(t.x0, t.x1)], FOTO_T)
    e0, e1 = X0 - 58, X0 + 58
    davanti(e0, e1, 3.1, [(e0, t.x0, 5.0), (t.x0, t.x1, t.d0), (t.x1, e1, 5.0)])
    basso(REC[0] + 4.5, REC[1] - 4.5, 0.0, [X0 + s * c for c in (8.6, 23.6, 38.6) for s in (-1, 1)] + [X0])
    for x in BT:
        boccaporto(t, x)
    for s in (-1, 1):
        x = X0 + s * 52.94
        t.fianco(CE, x)
        corrimano(FE, [(x, t.z(-1) + 0.1, t.d0), (x, t.z(t.n - 1), t.d(t.n))], 1.05, passo=0.8)
        testata(s)
    # ---- il corridoio dietro l'ultima fila e la parete di pannelli verso la strada, un po' inclinata in fuori
    dw, zw = t.d(t.n), t.z(t.n - 1)
    a, b = t.x0, t.x1
    dm = MURO_T
    for m in (F, FAR):
        m.stendi(GR, a, b, [(dw, zw), (dm, zw)])
        m.stendi(SO, a, b, [(dm, zw - 0.3), (dw, zw - 0.3)])
        m.stendi(PN, a, b, [(dm, zw + 0.4), (dm + 0.20, 11.75)])
        m.stendi(PN, a, b, [(dm + 0.30, 11.75), (dm + 0.08, zw - 0.35)])
    kit.box(CE, a, b, zw - 0.32, zw + 0.4, dm, dm + 0.10)
    U.stendi(a, b, [(dw, zw), (dm, zw)])
    U.stendi(a, b, [(dm, zw - 0.3), (dw, zw - 0.3)])
    for z0, z1, mat in ((11.75, 11.81, AC), (11.81, 12.16, BR), (12.16, 12.22, AC)):
        kit.box(mat, a, b, z0, z1, dm + 0.2, dm + 0.32 if mat == AC else dm + 0.28)
    U.box(a, b, zw - 0.35, 12.2, dm, dm + 0.3)
    for x, e in ((a, 1), (b, -1)):
        kit.wedge(LG, x - 0.03, x + 0.03, [(dm, zw - 0.35), (dm + 0.1, zw - 0.35), (dm + 0.34, 12.25), (dm + 0.2, 12.25)])
        corrimano(FE, [(x + e * 0.08, zw, dw), (x + e * 0.08, zw, dm)], 1.05, passo=0.6)
        kit.box(CE, x - 0.06, x + 0.06, zw - 0.32, zw + 0.02, dw, dm)
    for k, x in enumerate((46.5, 29.95, 15.75, None, -15.75, -29.95, -46.5)):      # SETT. A..G, da sinistra per chi guarda
        if x is not None:
            c, r = k % 2, k // 2
            F.piatto(ST, X0 + x - 1.5, X0 + x + 1.5, 10.3, 11.05, dm + 0.06, ((c / 2, 1 - (r + 1) / 4), ((c + 1) / 2, 1 - r / 4)), verso=-1)
    for x in (-33, 33):
        for m in (F, FAR):
            m.piatto(IN, X0 + x - 8, X0 + x + 8, 9.2, 11.2, dm + 0.34, ((0, 7 / 8), (1, 1)))
    # ---- cabina stampa (+u) e pannello con lo scudetto (-u)
    d0, d1 = 9.7, dw - 0.3
    z0, z1 = t.z(7), 11.55
    blocco(BI, X0 + 0.35, X0 + 6.2, z0 - 0.1, z0 + 0.5, d0, d1)
    kit.box(VE, X0 + 0.45, X0 + 6.1, z0 + 0.5, z0 + 2.05, d0 + 0.06, d1)
    kit.box(BI, X0 + 0.35, X0 + 6.2, z0 + 2.05, z0 + 2.2, d0, d1)
    kit.box(BR, X0 + 0.45, X0 + 6.1, z0 + 2.2, z1 - 0.15, d0 + 0.06, d1)
    kit.box(BI, X0 + 0.35, X0 + 6.2, z1 - 0.15, z1, d0 - 0.05, d1)
    for i in range(7):
        x = X0 + 0.35 + 5.79 * i / 6
        kit.box(BI, x, x + 0.06, z0 + 0.5, z1 - 0.1, d0, d0 + 0.1)
    FAR.scatola(VE, X0 + 0.35, X0 + 6.2, z0, z1, d0, d1)
    U.box(X0 + 0.35, X0 + 6.2, z0, z1, d0, d1)
    blocco(BI, X0 - 6.2, X0 - 0.35, z0 - 0.1, z1, d0, d1)
    for m in (F, FAR):
        m.piatto(PA, X0 - 6.15, X0 - 0.4, z0 + 0.05, z1 - 0.05, d0 - 0.015, ((0, 0), (1, 1)), verso=-1)
    tetto(dw)
    struttura(dw)


def testata(s):
    """in capo alla tribuna: il camminamento esce dalla tettoia e una scala a due rampe scende nel piazzale."""
    x = lambda a: X0 + s * a
    q = lambda a, b: tuple(sorted((x(a), x(b))))
    kit.box(LG, *q(57.9, 58.0), ZC, ZC + 1.0, 3.3, 5.0)
    U.box(*q(57.9, 58.0), ZC - 0.3, ZC + 1.0, 3.1, 5.0)
    corrimano(FE, [(x(53.1), ZC, 4.95), (x(53.7), ZC, 4.95)], 1.05, passo=0.9)
    scalinata(GR2, *q(53.7, 55.6), 7.8, 1.75, 5.0, ZC)
    blocco(GR2, *q(53.7, 57.9), 0, 1.75, 7.8, 9.3, lontano=True)
    scalinata(GR2, *q(56.0, 57.9), 5.0, ZP, 7.8, 1.75)
    kit.wedge(CE, *q(55.6, 55.8), [(5.0, 0), (7.8, 0), (7.8, 1.77), (5.0, ZC)])
    U.cuneo(*q(55.6, 55.8), [(5.0, 0), (7.8, 0), (7.8, 2.75), (5.0, ZC + 1)])
    kit.wedge(CE, *q(57.82, 57.96), [(5.1, ZP), (7.8, 0.9), (7.8, 1.77), (5.0, ZP + 0.3)])
    for a, z0 in ((53.7, ZC), (55.7, ZC), (57.9, ZP)):
        corrimano(FE, [(x(a), z0, 5.0), (x(a), 1.75, 7.8)], 1.0, passo=1.1)
    corrimano(FE, [(x(53.7), 1.75, 7.8), (x(53.7), 1.75, 9.25), (x(57.9), 1.75, 9.25), (x(57.9), 1.75, 7.8)], 1.0, passo=1.0)
    corrimano(FE, [(x(55.8), ZC, 4.95), (x(57.9), ZC, 4.95)], 1.05, passo=0.9)
    for c, d in ((57.4, 3.4), (55.7, 4.8)):                 # i pilastri: mai davanti alla scala
        kit.cyl(CE, x(c), d, 0, ZC - 0.3, 0.18, seg=8)
        U.box(x(c) - 0.18, x(c) + 0.18, 0, ZC - 0.3, d - 0.18, d + 0.18)
    FAR.scatola(CE, *q(53.7, 55.8), 0, 2.6, 5.0, 7.8)


MURO_T = 14.35                                              # la parete in fondo al corridoio
TETTO = (2.2, 12.9, 15.0, 12.45)                            # d e quota sopra, davanti e dietro


def tetto(dw):
    d0, z0, d1, z1 = TETTO
    a, b = X0 - 53, X0 + 53
    zt = lambda d: z0 + (z1 - z0) * (d - d0) / (d1 - d0)
    for m in (F, FAR):
        t = 2.5                                             # le nervature della lamiera vanno dal davanti al dietro
        m.stendi(TT, a, b, [(d0, z0), (d1, z1)], [(0, 1)], (a / t, b / t))
        m.stendi(SF, a, b, [(d1, z1 - 0.12), (d0, z0 - 0.12)], [(0, 1)], (a / t, b / t))
    U.stendi(a, b, [(d0, z0), (d1, z1)], True)
    kit.box(LG, a, b, z0 - 0.32, z0 + 0.03, d0 - 0.06, d0)
    kit.box(LG, a, b, z1 - 0.28, z1 + 0.02, d1, d1 + 0.08)
    FAR.piatto(LG, a, b, z0 - 0.32, z0 + 0.03, d0 - 0.06, verso=-1)
    FAR.piatto(LG, a, b, z1 - 0.28, z1 + 0.02, d1 + 0.08)
    for x in (a, b):
        kit.wedge(LG, x - 0.03, x + 0.03, [(d0, z0 - 0.3), (d1, z1 - 0.28), (d1, z1 + 0.02), (d0, z0 + 0.03)])
    n = 9
    for i in range(1, n):                                   # arcarecci
        d = d0 + (d1 - d0) * i / n
        kit.box(AC, a, b, zt(d) - 0.28, zt(d) - 0.13, d - 0.04, d + 0.04)
    for x in TELAI:
        x = min(max(x, a + 0.12), b - 0.12)
        q = lambda d, h: (d, zt(d) - h)
        kit.wedge(AC, x - 0.09, x + 0.09, [q(d0 + 0.1, 0.42), q(dw - 1.2, 0.95), q(dw + 1.0, 0.85), q(d1 - 0.1, 0.42), q(d1 - 0.1, 0.13), q(d0 + 0.1, 0.13)])
        kit.wedge(AC, x - 0.16, x + 0.16, [q(d0 + 0.1, 0.45), q(dw - 1.2, 0.99), q(dw - 1.2, 0.94), q(d0 + 0.1, 0.40)])
        # il traliccio sopra il tetto
        cima, r = (9.5, zt(9.5) + 2.6), 0.05
        for d, h in ((4.6, 0.02), (14.7, 0.02)):
            kit.tube(TF, (x, zt(d) + h, d), (x, cima[1], cima[0]), r, seg=6)
        kit.tube(TF, (x, zt(9.5), 9.5), (x, cima[1], cima[0]), r * 0.8, seg=6)
        for d in (7.2, 12.0):
            m = (zt(d) + (2.6 * (d - 4.6) / 4.9 if d < 9.5 else 2.6 * (14.7 - d) / 5.2))
            kit.tube(TF, (x, zt(9.5) + 0.02, 9.5), (x, m, d), r * 0.7, seg=5)
        # per la versione da lontano il puntone è un triangolo sottile
        for v in (1, -1):
            p = [kit.P(x, zt(4.6), 4.6), kit.P(x, cima[1], cima[0] - 0.12), kit.P(x, cima[1], cima[0] + 0.12), kit.P(x, zt(9.5) + 2.25, 9.5), kit.P(x, zt(4.9), 4.9)]
            r_ = [kit.P(x, zt(14.7), 14.7), kit.P(x, zt(14.4), 14.4), kit.P(x, zt(9.5) + 2.25, 9.5), kit.P(x, cima[1], cima[0] + 0.12)]
            for poli in (p, r_):
                FAR.quad(TF, poli[::v], [(0, 0)] * len(poli))
    for x0, x1 in zip(TELAI, TELAI[1:]):                    # le cime legate fra loro
        kit.tube(TF, (x0, zt(9.5) + 2.6, 9.5), (x1, zt(9.5) + 2.6, 9.5), 0.035, seg=5)


def struttura(dw):
    """telai di ferro sotto e sopra i gradoni."""
    t = TRIB
    zs = lambda d: t.z0 + (d - t.d0) / t.p * t.a - 0.16     # sotto i gradoni
    for k, x in enumerate(TELAI):
        x = min(max(x, X0 - 52.8), X0 + 52.8)
        dm = MURO_T
        kit.wedge(AC, x - 0.06, x + 0.06, [(3.2, 2.45), (dw - 0.8, zs(dw) - 1.15), (dm, t.z(10) - 0.85), (dm, t.z(10) - 0.3), (dw, t.z(10) - 0.3), (dw, zs(dw)), (4.6, zs(4.6)), (3.2, 3.18)])
        for p, q, h in (((3.2, 2.45), (dw - 0.8, zs(dw) - 1.15), 0.03), ((dw - 0.8, zs(dw) - 1.15), (dm, t.z(10) - 0.85), 0.03), ((4.6, zs(4.6) - 0.03), (dw - 0.1, zs(dw) - 0.1), 0.03)):
            kit.wedge(AC, x - 0.15, x + 0.15, [p, q, (q[0], q[1] + h), (p[0], p[1] + h)])
        # il montante nel muro, le due gambe grosse a V sui loro blocchi e il palo verso la strada
        kit.box(CE, x - 0.25, x + 0.25, 0, 2.55, 4.72, 5.1)
        nodo = (x, 7.25, 10.5)
        for d, h, r in ((5.9, 0.5, 0.20), (10.0, 0.95, 0.22)):
            blocco(CE, x - 0.45, x + 0.45, 0, h, d - 0.45, d + 0.45)
            kit.tube(TF, (x, h, d), nodo, r, r * 0.8, seg=10)
            U.box(x - 0.22, x + 0.22, 0, 2.5, d - 0.22, d + (1.0 if d < 7 else 0.3))
        kit.cyl(TF, x, 10.5, 7.0, 7.6, 0.24, seg=10)
        kit.tube(TF, (x, 0, 14.1), (x, t.z(10) - 0.5, 14.1), 0.08, seg=8)
        U.box(x - 0.1, x + 0.1, 0, 3, 14.0, 14.2)
        for s in (-1, 1):                                   # sopra: il montante doppio che si apre a V
            kit.tube(AC, (x + s * 0.10, t.z(10), dw + 0.15), (x + s * 0.52, 11.62, dw + 0.10), 0.07, seg=6)
        kit.box(AC, x - 0.55, x + 0.55, 11.56, 11.70, dw - 0.02, dw + 0.22)
        FAR.piatto(TF, x - 0.08, x + 0.08, 0, 8.3, 14.18)
        FAR.stendi(TF, x - 0.18, x + 0.18, [(5.9, 0.3), (10.5, 7.4)])
        FAR.stendi(TF, x - 0.18, x + 0.18, [(10.5, 7.4), (5.9, 0.3)])
        FAR.piatto(TF, x - 0.18, x + 0.18, 0, 7.4, 10.3)
        FAR.piatto(TF, x - 0.18, x + 0.18, 0, 7.4, 10.3, verso=-1)
    d = dw + 0.12
    for a, b in zip(TELAI, TELAI[1:]):                      # controventi: nelle campate strette fino in basso, nelle altre solo in alto
        if b - a < 5:
            for p, q in ((a, b), (b, a)):
                kit.tube(AC, (p, 9.9, d), (q, 11.6, d), 0.045, seg=5)
                kit.tube(AC, (p, 7.3, 10.5), (q, 2.6, 10.2), 0.05, seg=5)
        kit.box(AC, a, b, 7.2, 7.4, 10.42, 10.58)


def gradinata_scoperta():
    gradinata()
    t = GRAD
    bx = (8.2, -7.3)
    bocche = [(x - BOCCA, x + BOCCA, B0, B1) for x in bx]
    scale = [(x - 0.5, x + 0.5, 0, t.n - 1, YE if x == 0.5 else GP) for x in (15.5, 0.5, -15.0)] + [(x - 0.5, x + 0.5, 0, 1, GP) for x in bx]
    t.gradoni(GR, SO, bocche, scale, YE)
    t.urti(bocche)
    vuoti = bocche + [q[:4] for q in scale]
    print("   posti in gradinata", t.posti(vuoti, colore_gradinata))
    FOTO[FOTO_G] = foto_posti(t, bocche, scale, vuoti, colore_gradinata, FOTO_G)
    da_lontano(t, [(t.x0, t.x1)], FOTO_G)
    davanti(t.x0, t.x1, 4.2, [(t.x0, t.x1, t.d0)])
    basso(t.x0, t.x1, 1.2, (12, 0.5, -12))
    for x in bx:
        boccaporto(t, x)
    dw, zw = t.d(t.n), t.z(t.n - 1)
    d9 = dw + 2.3
    for m in (F, FAR):                                      # corridoio in cima e parapetto
        m.stendi(GR, t.x0, t.x1, [(dw, zw), (d9, zw)])
        m.stendi(SO, t.x0, t.x1, [(d9, zw - 0.3), (dw, zw - 0.3)])
    U.stendi(t.x0, t.x1, [(dw, zw), (d9, zw)])
    U.stendi(t.x0, t.x1, [(d9, zw - 0.3), (dw, zw - 0.3)])
    blocco(PG, t.x0, t.x1, zw - 0.55, zw + 1.05, d9, d9 + 0.2)
    FAR.scatola(PG, t.x0, t.x1, zw - 0.55, zw + 1.05, d9, d9 + 0.2)
    for m in (F, FAR):
        m.piatto(IN, -7, 7, zw - 0.5, zw + 1.0, d9 + 0.22, ((0, 0), (1, 1 / 8)))
    for s, x in ((-1, t.x0), (1, t.x1)):
        t.fianco(CE, x - s * 0.06)
        t.ringhiera_fianco(x - s * 0.03, LG)
        corrimano(FE, [(x - s * 0.05, zw, dw), (x - s * 0.05, zw, d9)], 1.0, passo=1.1)
        corrimano(FE, [(x - s * 0.05, ZC, 4.45), (x - s * 0.05, ZC, t.d0)], 1.05, passo=0.7)
    # nove telai di cemento: trave a ginocchio, due pilastri, mensola
    zs = lambda d: t.z0 + (d - t.d0) / t.p * t.a - 0.16
    for i in range(9):
        x = t.x0 + 0.2 + (t.x1 - t.x0 - 0.4) * i / 8
        if min(abs(x - c) for c in bx) < BOCCA:             # mai in mezzo a un boccaporto
            x = min((c + s * (BOCCA + 0.25) for c in bx for s in (-1, 1)), key=lambda q: abs(q - x))
        kit.wedge(CE, x - 0.2, x + 0.2, [(4.3, 2.55), (dw, zs(dw) - 0.75), (d9, zs(dw) - 0.55), (d9, zw - 0.3), (dw, zw - 0.3), (5.9, zs(5.9)), (4.3, 3.18)])
        for d in (6.1, 10.6, dw + 1.9):
            z = zs(min(d, dw)) - 0.6
            blocco(CE, x - 0.2, x + 0.2, 0, z, d - 0.25, d + 0.25)
        FAR.scatola(CE, x - 0.2, x + 0.2, 0, 7.4, dw + 1.65, dw + 2.15)
    lato(0, 52.2, 90)


def curva():
    """la gradinata di tubi dietro la porta: tavole e ponteggio."""
    lato(66.2, 1.75, 0)
    t = CURVA
    h = t.x1
    scale = [(x - 0.55, x + 0.55, 0, t.n - 1, GP) for x in (-6.5, 6.5)]
    t.gradoni(GR, SO, [], scale, GP)
    t.urti([])
    for m in (F, FAR):
        m.stendi(LG, -h, h, [(0.0, t.z0), (t.d0, t.z0)])
    U.stendi(-h, h, [(0.0, t.z0), (t.d0, t.z0)])
    FAR.stendi(GR, -h, h, [(t.d0, t.z0), (t.d(t.n), t.z(t.n - 1))])
    FAR.stendi(SO, -h, h, [(t.d(t.n), t.z(t.n - 1) - 0.3), (0, t.z0 - 0.2)])
    for i in range(t.n):                                    # la tavola per sedersi, rialzata
        for a, b in t.pezzi(i, scale_vuoti(scale)):
            kit.box(CE, a + 0.05, b - 0.05, t.z(i) + 0.34, t.z(i) + 0.40, t.d(i) + 0.38, t.d(i) + 0.74)
    for i in range(14):
        x = -h + 2 * h * i / 13
        for k in range(6):
            d = 0.05 + 1.47 * k
            z = t.z0 + max(0, d - t.d0) / t.p * t.a - 0.06
            kit.tube(FE, (x, 0, d), (x, z, d), 0.03, seg=5)
            if i < 13 and i % 3 == 0 and z > 1.3:
                kit.tube(FE, (x, 0.2, d), (x + 2 * h / 13, z - 0.15, d), 0.022, seg=4)
        kit.tube(FE, (x, t.z0 - 0.10, 0.05), (x, t.z0 - 0.10, t.d0), 0.03, seg=5)
        kit.tube(FE, (x, t.z0 - 0.10, t.d0), (x, t.z(t.n - 1) - t.a - 0.10, t.d(t.n)), 0.03, seg=5)
        kit.tube(FE, (x, 0.25, 0.05), (x, 0.25, t.d(t.n)), 0.022, seg=4)
    dw, zw = t.d(t.n), t.z(t.n - 1)
    corrimano(FE, [(-h, t.z0, 0.03), (h, t.z0, 0.03)], 1.1, passo=2.0)
    corrimano(FE, [(-h, zw, dw), (h, zw, dw)], 1.1, passo=2.0)
    for s in (-1, 1):
        corrimano(FE, [(s * h, t.z(0), t.d0), (s * h, zw, dw)], 1.1, passo=1.6)
        scalinata(LG, *sorted((s * (h + 0.05), s * (h + 1.35))), 4.6, ZP, 1.0, t.z0, lastra=0.03)
        blocco(LG, *sorted((s * h, s * (h + 1.35))), t.z0 - 0.06, t.z0, 0.0, 1.0)
        corrimano(FE, [(s * (h + 1.35), t.z0, 0.0), (s * (h + 1.35), t.z0, 1.0), (s * (h + 1.35), ZP, 4.6)], 1.0, passo=1.3)
    U.quad([kit.P(-h, 0, dw), kit.P(h, 0, dw), kit.P(h, zw, dw), kit.P(-h, zw, dw)], True)
    for x, s in ((-h, 1), (h, 1)):
        U.quad([kit.P(x, 0, 0), kit.P(x, 0, dw), kit.P(x, zw, dw), kit.P(x, t.z0, 0)], True)
    U.quad([kit.P(-h, 0, 0), kit.P(h, 0, 0), kit.P(h, t.z0, 0), kit.P(-h, t.z0, 0)], True)


def scale_vuoti(s):
    return [q[:4] for q in s]


# ---- muri, portale, edifici ------------------------------------------------------------------------------------------------------------
def muro(x0, x1, alto=2.4, mat=MU, varchi=(), spesso=0.22, cappello=True):
    """muro dritto sul piano di lavoro; varchi = [(x0, x1)]."""
    tratti = [(x0, x1)]
    for a, b in varchi:
        tratti = [q for s, t in tratti for q in ((s, min(t, a)), (max(s, b), t)) if q[1] - q[0] > 0.05]
    for a, b in tratti:
        blocco(mat, a, b, -0.3, alto, -spesso / 2, spesso / 2)
        if cappello:
            kit.box(CE, a, b, alto, alto + 0.08, -spesso / 2 - 0.05, spesso / 2 + 0.05)
        FAR.scatola(mat, a, b, 0, alto + 0.08, -spesso / 2, spesso / 2)
        n = max(1, round((b - a) / 5.2))
        for i in range(n + 1):
            x = a + 0.16 + (b - a - 0.32) * i / n
            kit.box(mat, x - 0.16, x + 0.16, -0.2, alto, -spesso / 2 - 0.07, spesso / 2 + 0.07)


def cancello(x, mezza, alto, mat, lamiera=None, verso=1):
    """due ante spalancate (verso = 1 in +d, -1 in -d) fra due pilastri."""
    for s in (-1, 1):
        blocco(CE, *sorted((x + s * mezza, x + s * (mezza + 0.35))), 0, alto + 0.35, -0.2, 0.2)
        kit.box(CE, *sorted((x + s * (mezza - 0.05), x + s * (mezza + 0.40))), alto + 0.35, alto + 0.45, -0.25, 0.25)
        d = 0.22 if verso > 0 else -0.22 - mezza + 0.05
        anta(mat, x + s * (mezza - 0.06), mezza - 0.05, ZP, alto, d, lamiera)


def portale():
    """l'ingresso monumentale su via XX Settembre: arco di pietra a bugne fra due pilastri, cornicione e attico."""
    lato(MURO[1], -0.8, 0)
    w, h, r, zi = 3.9, 7.4, 1.6, 3.5                        # mezza larghezza del corpo, altezza alla cornice, raggio e imposta dell'arco
    f, b = 1.05, -1.05
    scultura.arco_muro(PT, 0, zi, r, -w, w, h, b, f, n=14)
    for s in (-1, 1):
        kit.box(PT, *sorted((s * r, s * w)), 0, zi, b, f)
        U.box(*sorted((s * r, s * w)), 0, 9.6, b, f)
        for d, e in ((f, 1), (b, -1)):
            # i pilastri a bugne ai lati, lo zoccolo e l'imposta
            for c in (2.15, 3.45):
                for i in range(10):
                    z0 = 0.75 + i * 0.66
                    kit.box(PT, s * c - 0.43, s * c + 0.43, z0 + 0.03, z0 + 0.63, *sorted((d - e * 0.02, d + e * (0.16 if i % 2 else 0.10))))
            kit.box(CO, *sorted((s * (r + 0.05), s * (w + 0.15))), 0, 0.72, *sorted((d - e * 0.02, d + e * 0.24)))
            kit.box(CO, *sorted((s * (r - 0.06), s * (r + 0.42))), zi - 0.26, zi, *sorted((d - e * 0.02, d + e * 0.20)))
    for d, e in ((f, 1), (b, -1)):
        n = 11                                              # i conci dell'arco, con la chiave più alta
        for i in range(n):
            a, c = math.pi * i / n + 0.02, math.pi * (i + 1) / n - 0.02
            k = 0.62 if i == n // 2 else 0.46
            p = [(r * math.cos(a), zi + r * math.sin(a)), ((r + k) * math.cos(a), zi + (r + k) * math.sin(a)),
                 ((r + k) * math.cos(c), zi + (r + k) * math.sin(c)), (r * math.cos(c), zi + r * math.sin(c))]
            kit.prism(CO, p, *sorted((d - e * 0.05, d + e * (0.28 if i == n // 2 else 0.14))))
        for m in (F, FAR):
            m.piatto(IN, -3.5, 3.5, 8.22, 9.10, d - e * 0.085, ((0, 6 / 8), (1, 7 / 8)), verso=e)
    for z0, z1, s in ((h, h + 0.22, 0.18), (h + 0.22, h + 0.40, 0.34), (h + 0.40, h + 0.62, 0.52)):
        kit.box(CO, -w - s, w + s, z0, z1, b - s, f + s)
    for i in range(23):                                     # dentelli
        x = -w - 0.1 + (2 * w + 0.2) * i / 22
        for d in (b - 0.3, f + 0.16):
            kit.box(CO, x - 0.09, x + 0.09, h + 0.04, h + 0.20, d, d + 0.14)
    kit.box(PT, -w, w, h + 0.62, 9.3, b + 0.1, f - 0.1)
    kit.box(CO, -w - 0.2, w + 0.2, 9.3, 9.6, b - 0.1, f + 0.1)
    U.box(-r, r, zi + r - 0.2, 9.6, b, f)
    FAR.scatola(PT, -w, -r, 0, h, b, f), FAR.scatola(PT, r, w, 0, h, b, f)
    FAR.scatola(PT, -r, r, zi + r * 0.75, h, b, f)
    FAR.stendi(SO, -r, r, [(f, zi + r * 0.75), (b, zi + r * 0.75)])
    FAR.scatola(CO, -w - 0.5, w + 0.5, h, h + 0.62, b - 0.5, f + 0.5), FAR.scatola(PT, -w, w, h + 0.6, 9.6, b, f)
    for s in (-1, 1):
        anta(MA, s * (r - 0.06), r - 0.1, ZP, 3.3, b - r + 0.05, MA)


def portale_piccolo(v, aperto):
    """i due ingressi ai lati: pietra consumata, l'arco e niente cornice intera."""
    lato(MURO[1], v, 0)
    w, r, zi, h = 2.6, 1.3, 2.0, 4.3
    f, b = 0.45, -0.45
    scultura.arco_muro(PT, 0, zi, r, -w, w, h, b, f, n=10)
    FAR.scatola(PT, -w, -r, 0, h, b, f), FAR.scatola(PT, r, w, 0, h, b, f), FAR.scatola(PT, -r, r, zi + r * 0.8, h, b, f)
    for s in (-1, 1):
        kit.box(PT, *sorted((s * r, s * w)), 0, zi, b, f)
        U.box(*sorted((s * r, s * w)), 0, h, b, f)
        for d, e in ((f, 1), (b, -1)):
            for i in range(5):
                kit.box(PT, *sorted((s * 1.65, s * (w + 0.05))), 0.12 + i * 0.8, 0.84 + i * 0.8, *sorted((d, d + e * (0.12 if i % 2 else 0.07))))
    for i, (a, c, z) in enumerate(((-2.7, -1.6, 0.55), (-1.6, -0.7, 0.3), (-0.7, 0.5, 0.42), (0.5, 1.5, 0.2), (1.5, 2.7, 0.5))):       # la cima rotta
        kit.box(CO, a, c, h, h + z, b - 0.06, f + 0.06)
    U.box(-r, r, zi + r - 0.1, h + 0.3, b, f)
    if aperto:
        for s in (-1, 1):
            anta(MA, s * (r - 0.06), r - 0.1, ZP, 2.2, b - r + 0.05, MA)
    else:
        blocco(MA, -r, r, 0, 2.0, -0.08, 0.0)
        kit.prism(MA, [(r * math.cos(a), 2.0 + r * math.sin(a)) for a in (math.pi * i / 10 for i in range(11))], -0.08, 0.0)
        kit.box(FE, -0.02, 0.02, 0.1, 3.2, -0.10, 0.02)


def edificio(pianta, h, aperture):
    """corpo basso ad angoli retti: pianta in senso antiorario, aperture = [(lato, x, largo, z0, z1, 'porta'|'finestra'|scritta)]."""
    n = len(pianta)
    kit.slab(PL, pianta, 0, h)
    kit.slab(TP, scultura.allarga(pianta, -0.3), h - 0.02, h + 0.03)
    FAR.quad(TP, [(x, y, h + 0.03) for x, y in pianta])
    U.quad([(x, y, h + 0.03) for x, y in pianta])
    for i in range(n):
        a, b = pianta[i], pianta[(i + 1) % n]
        l = kit.set_frame(a, b)                             # esterno a destra di a -> b: antiorario, quindi d = fuori
        kit.box(PL, -l, l, h, h + 0.45, -0.25, 0.0)
        kit.box(CE, -l - 0.04, l + 0.04, h + 0.45, h + 0.53, -0.29, 0.05)
        kit.box(CE, -l, l, 0, 0.5, 0.0, 0.04)
        for v in (1, -1):
            FAR.piatto(PL, -l, l, 0 if v > 0 else h, h + 0.5, 0.0 if v > 0 else -0.25, verso=v)
        U.quad([kit.P(-l, 0, 0), kit.P(l, 0, 0), kit.P(l, h + 0.5, 0), kit.P(-l, h + 0.5, 0)])
        U.quad([kit.P(l, h, -0.25), kit.P(-l, h, -0.25), kit.P(-l, h + 0.5, -0.25), kit.P(l, h + 0.5, -0.25)])
        for k, x, w, z0, z1, che in aperture:
            if k != i:
                continue
            if che in ("porta", "finestra"):
                kit.box(CE, x - w / 2 - 0.10, x + w / 2 + 0.10, z0 - (0.10 if che == "finestra" else 0), z1 + 0.10, 0.0, 0.05)
                kit.box(MA if che == "porta" else VE, x - w / 2, x + w / 2, z0, z1, 0.02, 0.07)
                if che == "porta":
                    for e in (-1, 1):
                        for q in (0.15, (z1 - z0) / 2 + 0.05):
                            kit.box(MA, *sorted((x + e * 0.05, x + e * (w / 2 - 0.08))), z0 + q, z0 + q + (z1 - z0) / 2 - 0.2, 0.07, 0.09)
                    kit.box(FE, x - 0.16, x - 0.06, z0 + 1.0, z0 + 1.04, 0.07, 0.13)
                else:
                    kit.box(BI, x - 0.03, x + 0.03, z0, z1, 0.06, 0.10)
                    for e in np.arange(x - w / 2 + 0.1, x + w / 2, 0.14):       # la grata
                        kit.box(FE, e - 0.01, e + 0.01, z0, z1, 0.10, 0.12)
                FAR.piatto(MA if che == "porta" else VE, x - w / 2, x + w / 2, z0, z1, 0.06)
            else:
                kit.box(NE, x - w / 2, x + w / 2, z0, z1, 0.0, 0.05)
                for m in (F, FAR):
                    m.piatto(IN, x - w / 2, x + w / 2, z0, z1, 0.06, ((0, 1 - (che + 1) / 8), (1, 1 - che / 8)))


def edifici():
    fin = lambda k, xs, w=1.2: [(k, x, w, 1.35, 2.45, "finestra") for x in xs]
    por = lambda k, xs, w=1.2: [(k, x, w, ZP, 2.25, "porta") for x in xs]
    # angolo ovest: custode, sede e magazzini (via Rubichi / via Petraroli)
    edificio([(-97.9, -54.8), (-68, -54.8), (-68, -44.5), (-85, -44.5), (-87.5, -42.4), (-87.5, -36.5), (-97.9, -36.5)], 4.4,
             fin(0, (-11, -6, 6, 11)) + por(0, (0,)) + por(1, (-2.5,)) + fin(1, (1.5,)) + por(2, (-6, 4)) + fin(2, (-3, 0.5, 7)) + por(4, (0,)) + fin(5, (-2.5, 2.5))
             + fin(6, (-6, 0, 6)) + [(0, 0, 3.6, 2.7, 3.15, 5)])
    # spogliatoi, in fondo al campetto
    edificio([(-97.9, 45.2), (-92, 45.2), (-92, 48.2), (-76, 48.2), (-76, 56.9), (-97.9, 56.9)], 3.9,
             por(0, (0,)) + por(2, (-5, 4)) + fin(2, (-2, 1, 6.5)) + fin(3, (-2, 2)) + [(2, 1.0, 4.2, 2.75, 3.28, 4)])
    # biglietteria e bar, ai due angoli su via XX Settembre
    edificio([(76, 48.6), (80.6, 48.6), (80.6, 35.5), (86.8, 35.5), (86.8, 54.7), (76, 54.7)], 4.2,
             por(0, (0.6,)) + por(1, (-3.5, 3)) + fin(1, (0,)) + fin(2, (0,)) + fin(3, (-6, -1, 5)) + fin(5, (0,)))
    edificio([(73, -54.7), (86.3, -54.7), (86.3, -35.6), (80.2, -35.6), (80.2, -49.1), (73, -49.1)], 4.2,
             fin(0, (-3, 3)) + fin(1, (-6, 0, 6)) + por(3, (-3.5, 3.5)) + fin(3, (0,)) + por(4, (1,)) + fin(5, (0,)) + [(4, 1, 3.6, 2.7, 3.15, 5)])


def muri():
    u0, u1, v0, v1 = MURO
    lato(0, v0, 270)                                        # via Rubichi: le nicchie del muro e il cancello carraio
    muro(-68, 73, 2.5, varchi=[(58.5, 65.5)])
    cancello(62, 3.15, 2.5, GI)
    for a, b in ((-42, -38), (-30, -20), (-12, -7.5), (5.5, 9.5), (18.5, 28), (36.5, 40)):
        blocco(PL, a, b, 0, 2.75, 0.11, 0.26)
        kit.box(CE, a - 0.05, b + 0.05, 2.75, 2.85, -0.15, 0.32)
        kit.box(MA, (a + b) / 2 - 0.5, (a + b) / 2 + 0.5, 0.1, 2.15, 0.25, 0.29)
    lato(u1, 0, 0)                                          # via XX Settembre: x = v
    porte = [(-4.7, 3.1), (-33.6, -28.4), (34.4, 39.6)]
    muro(v0, v1, 2.4, varchi=porte)
    portale()
    portale_piccolo(-31.0, True)
    portale_piccolo(37.0, False)
    lato(u1, 0, 0)
    for a in (-22, 24):
        blocco(CE, a - 1.3, a + 1.3, 0, 2.9, 0.11, 0.2)
        for m in (F, FAR):
            m.piatto(IN, a - 1.25, a + 1.25, 1.95, 2.75, 0.22, ((0, 1 / 8), (1, 2 / 8)))
    lato(0, v1, 90)                                         # verso il parcheggio: x = -u
    muro(-u1, 58.0, 2.6, varchi=[(-75.0, -69.0)])
    cancello(-72, 2.65, 2.4, GI, verso=-1)
    lato(0, NV, 90)
    muro(58.0, 76, 2.4)
    lato(u0, 0, 180)                                        # via Petraroli: x = -v
    muro(-45.2, 36.5, 2.4, varchi=[(24.5, 31.5), (-42.0, -40.4)])
    cancello(28, 3.15, 2.4, GI, verso=-1)
    anta(MA, -42.0, 1.4, ZP, 2.1, -1.55, MA)
    # muri divisori dentro
    lato(0, 32.0, 90)
    muro(-u1 + 0.1, -REC[1], 2.3, PL, varchi=[(-66.0, -62.5)])
    lato(0, -26.0, 270)
    muro(REC[1], u1 - 0.1, 2.3, PL, varchi=[(61.0, 64.5)])
    lato(0, -36.0, 270)
    muro(REC[1] + 0.2, 80.2, 2.3, PL, varchi=[(61.0, 64.5)])
    lato(-58.0, 0, 180)
    muro(-v1, -36.5, 2.3, PL, varchi=[(-43.0, -39.5)])
    lato(-58.5, 0, 180)
    muro(36.2, 41.0, 2.3, PL)


def spiazzi():
    u0, u1, v0, v1 = MURO
    pz = [(-58.2, u1, REC[3], v1), (REC[1], u1, REC[2], REC[3]), (-58.2, u1, v0, REC[2]), (-68.0, -58.2, v0, -36.0)]
    te = [(u0, -58.2, 35, NV), (u0, -58.2, -20, 35)]
    for a, b, c, d in pz + [(u0, -58.2, -36.0, -20)]:
        for m in (F, FAR):
            m.piano(PV, a, b, c, d, ZP)
        U.piano(a, b, c, d, ZP - 0.01)
    for m in (F, FAR):
        m.piano(PV, -88, -68, -44.6, -36, ZP)
        m.piano(TE, *te[0], ZP)
        m.piano(TE, *te[1], ZP)
    U.piano(-88, -68, -44.6, -36, ZP - 0.01)
    for q in te:
        U.piano(*q, ZP - 0.01)
    # il campetto: porte, righe di calce e la siepe
    lato(-78.5, 30.0, 90)
    sp.porta(ZP)
    lato(-78.5, -7.5, 270)
    sp.porta(ZP)
    for a, b, c, d in ((-93, -64, 30.0, 30.12), (-93, -64, -7.62, -7.5), (-93.12, -93, -7.5, 30), (-64, -63.88, -7.5, 30), (-93, -64, 11.2, 11.3)):
        F.piano(RI, a, b, c, d, ZP + 0.012)
    rng = np.random.default_rng(4)
    for (a, b, v, w, alto) in ((-95.5, -66.3, -14.4, 3.0, 2.1), (-62.5, -59.2, -14.4, 2.6, 1.9), (-69.8, -66.4, -38, 2.4, 1.9)):
        lato(0, v, 270)
        n = round((b - a) / 1.15)
        for i in range(n):                                  # cespugli tosati, uno accanto all'altro
            x0, x1 = a + (b - a) * i / n, a + (b - a) * (i + 1) / n
            h, e, g = alto * rng.uniform(0.92, 1.08), w / 2 * rng.uniform(0.90, 1.06), w / 2 * rng.uniform(0.90, 1.06)
            kit.wedge(SI, x0 - 0.05, x1 + 0.05, [(-e, 0), (g, 0), (g * 1.02, h * 0.75), (g * 0.72, h), (-e * 0.72, h), (-e * 1.02, h * 0.75)])
        FAR.scatola(SI, a, b, 0, alto, -w / 2, w / 2)
        U.box(a, b, 0, alto, -w / 2, w / 2)


def torri():
    for u, v in ((62.5, 42.7), (62.0, -41.5), (-62.0, 45.0), (-63.0, -41.0)):
        sp.torre_faro(u, v, math.degrees(math.atan2(-v * 0.9, -u)), 0, 30.0)


def immagini():
    out = scultura.pietre_texture("nardo_sta_", 1958, {
        CE: ("colature", 256, 0.16, (0.33, 0.32, 0.29)), MU: ("colature", 256, 0.14, (0.52, 0.48, 0.40)), PL: ("colature", 256, 0.10, (0.60, 0.55, 0.45)),
        PT: ("conci", 256, 6, 4, 0.08, 0.82, 0.08), CO: ("rumore", 256, 0.07, 0.02), PG: ("colature", 256, 0.12, (0.36, 0.36, 0.34)),
        GR: ("rumore", 256, 0.07, 0.012), SO: ("rumore", 256, 0.12, 0.010), P1: ("rumore", 256, 0.10, 0.05), P2: ("rumore", 256, 0.10, 0.05),
        PV: ("rumore", 256, 0.07, 0.014), TE: ("rumore", 256, 0.06, 0.03), TP: ("rumore", 256, 0.08, 0.02), SI: ("rumore", 256, 0.16, 0.22),
        YE: ("rumore", 128, 0.14, 0.03), GP: ("rumore", 128, 0.14, 0.02), GR2: ("rumore", 128, 0.10, 0.01),
        **{m: ("rumore", 64, 0.04, 0.0) for m in (FE, RH, BI, TF, GI, RO, NE, VE, AC, BR, LG, GS, MA, RI)}})
    for m, n in DISEGNI.items():
        im = bpy.data.images.load(os.path.join(kit.HERE, "textures", f"nardo_sta_{n}.png"), check_existing=True)
        im.reload()
        out[m] = im
    out.update(FOTO)
    return out


kit.start()
for _m in list(bpy.data.materials):
    bpy.data.materials.remove(_m)
sp.conta((prato, recinto, tribuna_coperta, gradinata_scoperta, curva, muri, edifici, spiazzi, torri))
sp.chiudi(ID, immagini(), scultura.vesti, (RH, NE, GR2, GP, YE), fermi=(CE, PL, PT, AC), minimo=3.0)
