"""
Santuario della Santissima Annunziata (e della Madonna del Garofano) a Squinzano, 1618-1627, ritoccato nel 1778; dietro il portico col pozzo.

  blender -b Modelli/squinzano_annunziata.blend --python Modelli/squinzano_annunziata.py [-- bozza]

x a destra della facciata, d verso la piazza (d = 0 il filo del muro), z = 0 il piano del sagrato, che sta TERRA metri sopra la via.
Misure: Tools/sorgenti/squinzano_annunziata (tre foto della chiesa e due del portico risolte, ortofoto della Regione Puglia).
Il portico non è parallelo alla chiesa: ha il suo piano di lavoro, girato di GIRO.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import lecce_santirene as lsi  # noqa: E402
import scultura  # noqa: E402
from kit import ball, box, disc, lathe, prism, tube, wedge  # noqa: E402
from scultura import anello, arco, chiocciola, corsa, curva, lastra, nastro, posa, sagoma, scosta, solido, volto  # noqa: E402

kit.P = lsi._P                                             # Santa Irene, importata per i suoi attrezzi, alza tutto del suo pavimento: qui no
ID = "squinzano_annunziata"
TERRA = 0.84
FILO = -1.5                                                # y del filo di facciata: il punto del luogo cade 1,5 m dentro la chiesa
M, PI, LE, FL, FR, SC = "sqa_muro", "sqa_lesene", "sqa_leccese", "sqa_figure", "sqa_fregio", "sqa_cornici"
GR, NI, CR, VE, FE, PO = "sqa_timpano", "sqa_nicchia", "sqa_crema", "sqa_vetro", "sqa_ferro", "sqa_porta"
TE, GI, INT, AZ, CH, TO = "sqa_tetto", "sqa_gradino", "sqa_intonaco", "sqa_muroblu", "sqa_chiostro", "sqa_muschiato"
BU, MU, CA, VD = "sqa_buio", "sqa_muschio", "sqa_casa", "sqa_verde"
kit.COLORS.update({
    M: (0.755, 0.655, 0.49), PI: (0.80, 0.665, 0.45), LE: (0.85, 0.74, 0.55), FL: (0.80, 0.69, 0.50), FR: (0.84, 0.66, 0.40), SC: (0.60, 0.50, 0.35),
    GR: (0.66, 0.59, 0.45), NI: (0.47, 0.34, 0.24), CR: (0.93, 0.86, 0.68), VE: (0.16, 0.36, 0.56), FE: (0.27, 0.24, 0.22), PO: (0.66, 0.41, 0.23),
    TE: (0.68, 0.63, 0.53), GI: (0.68, 0.645, 0.565), INT: (0.78, 0.75, 0.68), AZ: (0.58, 0.60, 0.61), CH: (0.80, 0.64, 0.39), TO: (0.46, 0.44, 0.33),
    BU: (0.09, 0.08, 0.08), MU: (0.27, 0.34, 0.15), CA: (0.85, 0.72, 0.48), VD: (0.10, 0.28, 0.22),
})
kit.TILE.update({M: 3.0, PI: 3.0, LE: 2.0, FL: 1.5, FR: 2.0, SC: 2.4, GR: 3.0, NI: 1.5, CR: 1.5, VE: 1.0, FE: 1.0, PO: 1.5, TE: 3.0, GI: 2.0,
                 INT: 3.0, AZ: 3.0, CH: 2.4, TO: 2.0, BU: 1.0, MU: 1.0, CA: 3.0, VD: 1.5})

XL, XM = 5.80, 5.70                                        # filo delle lesene e del muro sui fianchi
LI = 4.84                                                  # spigolo interno delle lesene di facciata
FN = -23.24                                                # fine della navata
LESF = (4.1, 8.0, 11.9, 15.8)                              # lesene dei fianchi: da qui, larghe 1,2 (metri dietro la facciata)
LW = 1.2
ZC = 12.80                                                 # cima del cornicione


def X(s, a, b):
    return (s * a, s * b) if s > 0 else (-b, -a)


def tondo(xc, zs, r, z0, n=12):
    """contorno di un vano ad arco, dal davanzale z0 all'imposta zs."""
    return [(xc - r, z0), (xc + r, z0)] + [(xc + r * math.cos(math.pi * k / n), zs + r * math.sin(math.pi * k / n)) for k in range(n + 1)]


def quadro(x0, x1, z0, z1):
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


def perimetro(s=0):
    """la pianta coi risalti delle lesene, da sinistra a destra; s = -1/1: solo mezza, fino al timpanetto della finestra."""
    p = [(LI, 0.0), (LI, 0.10), (XL, 0.10), (XL, -LW)]
    for t in LESF:
        p += [(XM, -t + 0.0), (XL, -t), (XL, -t - LW), (XM, -t - LW)]
    p.insert(4, (XM, -LW))
    p.append((XM, FN))
    sin = [(-x, d) for x, d in reversed(p)]
    return sin + p if not s else ([(1.45, 0.0)] + p if s > 0 else sin + [(-1.45, 0.0)])


def foglia(D, mat, x, z, d, k, giro=0.0, s=1):
    posa(mat, D["foglia"], x, z, d, k, s, giro=giro)


def girale(mat, x, z, r, d, s=1, fiore=True):
    chiocciola(mat, x, z, r, d, d + 0.055, s=s, giri=1.4, spesso=0.34)
    if fiore:
        ball(mat, x, z, d + 0.03, 0.24 * r, seg=6)


def candelabra(mat, xc, w, z0, z1, d, passo=0.24):
    """striscia scolpita in verticale: girali alternati e foglie attorno a un gambo."""
    n = max(2, round((z1 - z0) / passo))
    p = (z1 - z0) / n
    nastro(mat, [(xc + 0.16 * w * math.sin(math.pi * k / 4), z0 + (z1 - z0) * k / (4 * n)) for k in range(4 * n + 1)], 0.10 * w, d, d + 0.035)
    for k in range(n):
        z, s = z0 + (k + 0.5) * p, 1 if k % 2 else -1
        chiocciola(mat, xc + s * 0.12 * w, z, 0.30 * w, d, d + 0.05, s=s, giri=1.3, spesso=0.40)
        for q in (-1, 1):
            tube(mat, (xc - s * 0.05 * w, z + 0.30 * p * q, d + 0.02), (xc - s * 0.36 * w, z + 0.42 * p * q, d + 0.03), 0.05 * w, 0.14 * w, seg=5)


# ---- figure --------------------------------------------------------------------------------------------------------------
def figure_nuove(S):
    r = scultura._ritto
    V = scultura.viso(0.02, 1.535, 0.045, 0.118, 0.0, 0)
    velo = [("u", (0.02, 1.575, -0.03), (0.135, 0.150, 0.115))] + [("c", (0.02 + l * 0.115, 1.54, -0.02), (0.02 + l * 0.165, 1.20, 0.02), 0.045, 0.055) for l in (-1, 1)]
    # la Madonna: una mano al petto, l'altra sul libro aperto posato su un pilastrino
    libro = [("b", (0.30, 0.40, 0.10), (0.105, 0.40, 0.115)), ("b", (0.30, 0.83, 0.10), (0.130, 0.035, 0.140)), ("b", (0.30, 0.895, 0.13), (0.115, 0.022, 0.095)), ("b", (0.30, 0.06, 0.10), (0.125, 0.06, 0.135))]
    S["madonna"] = scultura.scolpisci("sqa_madonna", r(((-0.31, 1.00, 0.06), (0.31, 1.06, 0.03)), ((-0.02, 1.17, 0.205), (0.27, 0.95, 0.17)), V, velo + libro), 0.0105, 3600, 2)
    # l'arcangelo Gabriele: capelli ricci, il giglio nella destra, l'altro braccio lungo il fianco col lembo del manto
    ric = [("u", (0.02 + 0.115 * math.cos(t) * math.cos(h), 1.575 + 0.11 * math.sin(h), 0.01 + 0.105 * math.sin(t) * math.cos(h)), (0.040, 0.040, 0.040))
           for h in (0.0, 0.55, 1.1) for t in (2 * math.pi * k / 9 for k in range(9)) if not (h < 0.3 and math.sin(t) > 0.35)]
    giglio = [("c", (-0.27, 1.18, 0.20), (-0.26, 1.62, 0.15), 0.014, 0.012)] + [("u", (-0.26 + a, 1.52 + b, 0.16), (0.055, 0.045, 0.045)) for a, b in ((-0.07, 0.02), (0.06, 0.06), (-0.02, 0.15), (-0.06, 0.12))]
    lembo = [("c", (0.38, 0.84, 0.09), (0.36, 0.45, 0.06), 0.060, 0.030), ("c", (0.32, 0.86, 0.05), (0.30, 0.38, 0.02), 0.055, 0.030)]
    S["gabriele"] = scultura.scolpisci("sqa_gabriele", r(((-0.33, 1.04, 0.05), (0.335, 1.02, 0.02)), ((-0.26, 1.27, 0.18), (0.39, 0.86, 0.09)), V, ric + giglio + lembo, manto=-1), 0.0105, 3600, 2)
    # il Redentore sul portale: benedice e tiene il globo con la croce
    B = scultura.viso(0.02, 1.535, 0.045, 0.122, 0.05)
    globo = [("u", (0.25, 1.16, 0.20), (0.088, 0.088, 0.088)), ("c", (0.25, 1.24, 0.20), (0.25, 1.37, 0.20), 0.013, 0.013), ("c", (0.20, 1.32, 0.20), (0.30, 1.32, 0.20), 0.013, 0.013)]
    vento = [("c", (-0.20, 1.24, -0.02), (-0.33, 0.95, 0.05), 0.045, 0.040), ("c", (-0.33, 0.95, 0.05), (-0.24, 0.55, 0.12), 0.040, 0.050), ("c", (-0.24, 1.15, 0.05), (-0.26, 0.80, 0.14), 0.030, 0.035)]
    S["redentore"] = scultura.scolpisci("sqa_redentore", r(((-0.34, 1.20, 0.06), (0.30, 1.00, 0.05)), ((-0.30, 1.50, 0.15), (0.24, 1.06, 0.19)), B, globo + vento, manto=-1), 0.0105, 3600, 2)
    # testa col ciuffo di foglie fra due festoni
    q = scultura.viso(0, 0.0, 0.11, 0.125)
    for a in range(7):
        t = math.pi * (a + 0.0) / 6
        q += [("c", (0.08 * math.cos(t), 0.05 + 0.08 * math.sin(t), 0.04), (0.26 * math.cos(t), 0.05 + 0.27 * math.sin(t), 0.11), 0.050, 0.062)]
    q += [("c", (l * 0.10, -0.08, 0.04), (l * 0.20, -0.20, 0.09), 0.045, 0.040) for l in (-1, 1)]
    S["ciuffo"] = scultura.scolpisci("sqa_ciuffo", q, 0.013, 1100, 1)
    # mazzo di frutta posato sulla cornice del portale
    rng = random.Random(1778)
    q = []
    for k in range(20):
        t, rr = 2.399963 * k, math.sqrt((k + 0.5) / 20)
        q.append(("u", (0.30 * rr * math.cos(t), 0.14 + 0.12 * rr * math.sin(t) + 0.05 * (1 - rr), 0.10 * (1 - rr * rr)), (0.066 + 0.014 * rng.random(),) * 3))
    q += [("u", (l * 0.33, 0.07, 0.02), (0.10, 0.045, 0.045), l * 0.5) for l in (-1, 1)]
    S["frutta"] = scultura.scolpisci("sqa_frutta", q, 0.013, 900, 1)


# ---- facciata ------------------------------------------------------------------------------------------------------------
def massa():
    """muro di facciata coi vani (porta, finestra, due nicchie), zoccolo, lesene d'angolo."""
    b = -TERRA - 0.3
    solido(M, quadro(-XM, XM, -0.06, 12.20), [(quadro(-1.0, 1.0, 0.02, 4.20), None), (quadro(-0.52, 0.52, 8.88, 11.02), -0.45)]
           + [(tondo(s * 2.96, 3.65, 0.50, 2.01), None) for s in (-1, 1)], -0.60, 0.0)
    box(M, -XM, XM, b, -0.05, -0.60, 0.0)
    for s in (-1, 1):
        box(PI, *X(s, LI, XL), b, 10.50, -LW, 0.10)
        box(PI, *X(s, LI, XL), 10.50, 11.42, -LW, 0.085)
        # zoccolo che gira l'angolo, con la modanatura in cima
        for z0, z1, e in ((b, 0.66, 0.15), (0.66, 0.74, 0.19), (0.74, 0.81, 0.12)):
            box(LE, *X(s, LI - 0.04, XL + e - 0.02), z0, z1, -LW - 0.05, 0.10 + e)
        box(M, *X(s, 2.0, LI), b, 0.62, -0.3, 0.05)
        box(LE, *X(s, 2.0, LI), 0.62, 0.74, -0.3, 0.09)
        # panca di pietra
        box(LE, *X(s, 2.50, 4.62), 0.0, 0.27, 0.0, 0.42)
        box(GI, *X(s, 2.40, 4.74), 0.27, 0.36, 0.0, 0.52)
        tube(FE, (s * 4.80, 0.70, 0.40), (s * 5.90, 0.24, 0.40), 0.022, seg=6)      # corrimano di ferro murato nello zoccolo
        for x, z in ((4.95, 0.64), (5.75, 0.30)):
            tube(FE, (s * x, z, 0.2), (s * x, z, 0.40), 0.016, seg=5)
    pl = perimetro()
    collarino = [(0.0, 10.44), (0.05, 10.46), (0.06, 10.52), (0.0, 10.55)]
    for s in (-1, 1):
        q = [(LI, -0.05), (LI, 0.085), (XL, 0.085), (XL, -LW), (XM - 0.1, -LW)]
        corsa(PI, q if s > 0 else [(-x, d) for x, d in reversed(q)], collarino, -0.1)
    corsa(FR, pl, [(0.0, 11.40), (0.03, 11.40), (0.03, 11.51), (0.055, 11.51), (0.055, 11.64), (0.10, 11.70), (0.10, 11.76), (0.0, 11.78)], -0.35)
    corsa(FR, pl, [(0.02, 11.74), (0.02, 12.22)], -0.35)


CORNICE = [(0.0, 12.16), (0.06, 12.16), (0.06, 12.32), (0.16, 12.34), (0.20, 12.40), (0.34, 12.46), (0.48, 12.50), (0.48, 12.60), (0.53, 12.63), (0.58, 12.72), (0.62, 12.76), (0.62, ZC), (0.0, ZC + 0.05)]


def cornicione(D, S):
    for s in (-1, 1):
        pl = perimetro(s)
        corsa(SC, pl, CORNICE, -0.55)
        f = scultura.Filo(pl)
        f.ogni(0.145, lambda i, t: box(SC, -0.045, 0.045, 12.19, 12.31, 0.03, 0.125), 0.05, f.lungo - 0.05)
        # foglioline sotto la dentellatura, riquadro coi girali sopra le lesene
        for c, w, az in ((s * (LI + XL) / 2, 0.86, 0),):
            riquadro(c, 0.10)
        posa(FL, S["capitello_lesena"], s * (LI + XL) / 2, 10.80, 0.07, 0.43, s, 0.405)
        for az in (-0.1, 0.8, 1.6):                        # i riccioli grossi che sporgono allo spigolo
            prima = volto(s * (XL - 0.05), 0.05, s * az)
            chiocciola(FL, 0.0, 11.24, 0.15, 0.0, 0.24, s=s, giri=1.4, spesso=0.42)
            foglia(D, FL, 0.0, 10.86, 0.08, 0.30)
            kit.frame[:] = prima
        chiocciola(FL, s * (LI + 0.06), 11.24, 0.14, 0.05, 0.28, s=-s, giri=1.4, spesso=0.42)


def riquadro(c, d, k=1.0):
    box(FR, c - 0.42 * k, c + 0.42 * k, 11.80, 12.15, d - 0.05, d + 0.015)
    for q in (-1, 1):
        girale(FL, c + q * 0.24 * k, 11.98, 0.135, d + 0.01, q)
        tube(FL, (c + q * 0.05, 11.86, d + 0.02), (c + q * 0.09 * k, 12.10, d + 0.03), 0.02, 0.045, seg=5)
    ball(FL, c, 11.99, d + 0.03, 0.05, seg=6)


def festoni(D, S):
    for s in (-1, 1):
        for xa, xb in ((1.30, 2.94), (3.06, 4.78)):
            lsi.festone(D, FL, *X(s, xa, xb), 11.22, 0.90, 0.03, 0.115, 5, 15)
        posa(FL, S["ciuffo"], s * 3.0, 11.56, 0.03, 0.92)


def finestra(D, S):
    """finestrone: vetrata blu, mostra color crema, due lesene scolpite, timpanetto con l'acanto e sotto il mensolone col cartiglio vuoto."""
    box(VE, -0.53, 0.53, 8.86, 11.04, -0.30, -0.16)
    for x in (-0.25, 0.0, 0.25):                           # i piombi della vetrata
        box(AZ, x - 0.008, x + 0.008, 8.90, 11.0, -0.16, -0.148)
    for k in range(8):
        z = 8.90 + 0.2625 * k
        box(AZ, -0.5, 0.5, z - 0.008, z + 0.008, -0.16, -0.147)
        nastro(AZ, [(-0.25, z), (0.0, z + 0.26), (0.25, z)], 0.014, -0.16, -0.146)
    anello(CR, quadro(-0.50, 0.50, 8.90, 11.0), quadro(-0.68, 0.68, 8.78, 11.15), [(0.0, -0.20), (0.0, 0.05), (0.18, 0.09), (1.0, 0.09), (1.0, -0.02)])
    for s in (-1, 1):
        a, b = X(s, 0.70, 1.28)
        box(FR, a, b, 8.60, 11.10, 0.0, 0.07)
        box(FR, *X(s, 0.70, 0.79), 8.90, 11.10, 0.06, 0.11)
        box(FR, *X(s, 0.86, 1.14), 8.95, 11.06, 0.06, 0.10)
        box(FR, *X(s, 1.19, 1.28), 8.90, 11.10, 0.05, 0.09)
        candelabra(FL, s * 1.0, 0.25, 9.0, 11.02, 0.10, 0.20)
        for k in range(15):                                # fogliette del listello verso il vetro
            z = 8.98 + 0.145 * k
            tube(FL, (s * 0.745, z, 0.11), (s * 0.745, z + 0.10, 0.125), 0.022, 0.036, seg=5)
        box(FR, a - 0.03, b + 0.03, 8.78, 8.90, 0.0, 0.13)
        posa(FL, S["capitello_lesena"], s * 1.0, 11.10, 0.06, 0.265, s, 0.30)
        box(FR, *X(s, 0.72, 1.27), 11.56, 12.08, 0.0, 0.13)
        candelabra(FL, s * 1.0, 0.30, 11.62, 12.02, 0.13, 0.20)
    # architrave a due fasce di rosette e fregio coi girali
    box(FR, -0.72, 0.72, 11.15, 11.34, 0.0, 0.08)
    box(FR, -0.72, 0.72, 11.34, 11.44, 0.0, 0.12)
    box(FR, -0.72, 0.72, 11.44, 11.84, 0.0, 0.07)
    box(FR, -0.72, 0.72, 11.84, 11.90, 0.0, 0.11)
    for k in range(9):
        ball(FL, -0.62 + 0.155 * k, 11.245, 0.085, 0.048, seg=6)
    for k in range(6):
        girale(FL, -0.60 + 0.24 * k, 11.64, 0.11, 0.07, 1 if k % 2 else -1)
    pl = [(-1.28, 0.0), (-1.28, 0.13), (-0.70, 0.13), (-0.70, 0.07), (0.70, 0.07), (0.70, 0.13), (1.28, 0.13), (1.28, 0.0)]
    corsa(SC, pl, [(0.0, 12.02), (0.04, 12.02), (0.04, 12.12), (0.10, 12.16), (0.20, 12.20), (0.20, 12.28), (0.27, 12.34), (0.27, 12.38), (0.0, 12.40)], -0.2)
    for k in range(20):
        x = -1.24 + 2.48 * (k + 0.5) / 20
        box(SC, x - 0.035, x + 0.035, 12.04, 12.12, 0.05, 0.23 if abs(x) > 0.7 else 0.17)
    box(M, -1.46, 1.46, 12.1, 13.0, -0.6, 0.0)
    prism(FR, [(-1.42, 12.38), (1.42, 12.38), (0.0, 13.20)], -0.4, 0.16)
    sagoma(SC, [(-1.52, 12.36), (0.0, 13.22), (1.52, 12.36)], [(0.0, 0.20), (0.04, 0.24), (0.06, 0.31), (0.12, 0.34), (0.16, 0.40), (0.0 + 0.19, 0.40)], 0.0, -0.3)
    for s in (-1, 1):                                      # il ramo d'acanto nel timpanetto
        for x, z, r in ((0.20, 12.66, 0.17), (0.52, 12.55, 0.115), (0.78, 12.48, 0.07)):
            girale(FL, s * x, z, r, 0.16, s)
        foglia(D, FL, s * 0.06, 12.72, 0.16, 0.26, s * 0.5)
    foglia(D, FL, 0.0, 12.66, 0.17, 0.32)
    # davanzale a due risalti
    pl = [(-1.20, 0.0), (-1.20, 0.16), (-0.66, 0.16), (-0.66, 0.06), (0.66, 0.06), (0.66, 0.16), (1.20, 0.16), (1.20, 0.0)]
    corsa(SC, pl, [(0.0, 8.28), (0.03, 8.30), (0.05, 8.38), (0.12, 8.42), (0.12, 8.50), (0.20, 8.56), (0.24, 8.60), (0.24, 8.66), (0.0, 8.70)], -0.2)
    for k in range(9):
        ball(FL, -0.56 + 0.14 * k, 8.72, 0.10, 0.05, seg=6)
    # mensolone: cartiglio liscio in mezzo ai girali, e due cornucopie di foglie che scendono e si incontrano
    box(FR, -0.66, 0.66, 7.78, 8.30, 0.0, 0.05)
    box(FR, -0.36, 0.36, 7.88, 8.22, 0.05, 0.11)
    box(CR, -0.30, 0.30, 7.93, 8.17, 0.11, 0.125)
    for s in (-1, 1):
        girale(FL, s * 0.53, 8.13, 0.13, 0.05, s)
        girale(FL, s * 0.53, 7.89, 0.12, 0.05, -s)
        g = curva([(s * 1.14, 8.26), (s * 1.10, 7.98), (s * 0.86, 7.68), (s * 0.52, 7.52), (s * 0.12, 7.50)], 5)
        nastro(FL, g, [0.17 - 0.10 * abs(k / (len(g) - 1) - 0.35) for k in range(len(g))], 0.0, 0.10)
        for k in range(1, len(g) - 1, 2):
            (x0, z0), (x1, z1) = g[k - 1], g[k + 1]
            an = math.atan2(z1 - z0, x1 - x0)
            for q in (-1, 1):
                foglia(D, FL, g[k][0], g[k][1], 0.06, 0.16, an - math.pi / 2 + q * 0.55)
        for x, z in ((0.80, 7.50), (0.42, 7.38)):          # le goccie coi riccioli
            tube(FL, (s * (x - 0.02), z + 0.14, 0.05), (s * x, z, 0.06), 0.035, 0.05, seg=6)
            ball(FL, s * x, z - 0.03, 0.06, 0.06, seg=6)
        foglia(D, FL, s * 1.10, 8.02, 0.08, 0.30, s * 0.15)
        foglia(D, FL, s * 0.98, 7.98, 0.10, 0.24, s * 0.5)


MEZZO = [(5.06, 12.84), (4.98, 13.10), (4.76, 13.26), (4.56, 13.54), (4.43, 13.86), (4.38, 14.18), (4.10, 14.24), (3.80, 14.40), (3.58, 14.66), (3.44, 15.02),
         (2.62, 15.02), (2.38, 15.08), (2.16, 15.28), (2.00, 15.58), (1.91, 16.03), (1.60, 16.07), (1.30, 16.22), (1.05, 16.46), (0.86, 16.80), (0.70, 17.06), (0.0, 17.12)]


def fastigio(D):
    """il timpano mosso: gole, gradini, riccioli accoppiati, la nicchia vuota con la conchiglia e il ciuffo in cima."""
    bordo = MEZZO + [(-x, z) for x, z in MEZZO[-2::-1]]
    solido(GR, bordo, [(tondo(0.0, 15.79, 0.56, 13.90, 14), None)], -0.72, 0.0)
    for s in (-1, 1):
        for a, b in ((0, 5), (5, 9), (10, 14), (14, 19)):
            p = [(s * x, z) for x, z in MEZZO[a:b + 1]]
            nastro(SC, curva(p, 3), 0.10, -0.80, 0.09)
        chiocciola(GR, s * 5.50, 13.38, 0.30, -0.50, 0.06, s=s, giri=1.6, spesso=0.36)
        nastro(GR, curva([(s * 5.75, 13.16), (s * 5.45, 12.96), (s * 5.15, 13.02), (s * 4.92, 13.18)]), [0.14] * 15 + [0.10], -0.45, 0.04)
        foglia(D, GR, s * 5.06, 13.0, 0.02, 0.30, -s * 0.5)
        box(GR, *X(s, 5.0, 5.85), 12.80, 12.96, -0.55, 0.05)
        for x, r, v in ((3.36, 0.20, 1), (2.78, 0.19, -1)):
            chiocciola(GR, s * x, 15.24, r, -0.66, 0.08, s=s * v, giri=1.5, spesso=0.38)
        foglia(D, GR, s * 3.07, 15.06, -0.02, 0.42)
        foglia(D, GR, s * 3.07, 15.02, 0.04, 0.34, 0.45)
        foglia(D, GR, s * 3.07, 15.02, 0.04, 0.34, -0.45)
        # ciuffo di coronamento: volute coricate e foglie
        chiocciola(GR, s * 0.76, 17.10, 0.20, -0.66, 0.10, s=s, giri=1.4, spesso=0.42)
        chiocciola(GR, s * 0.33, 17.36, 0.17, -0.45, 0.08, s=-s, giri=1.3, spesso=0.42)
        nastro(GR, curva([(s * 0.86, 17.24), (s * 0.62, 17.34), (s * 0.44, 17.20)]), 0.10, -0.5, 0.06)
        foglia(D, GR, s * 0.20, 16.92, 0.03, 0.42, -s * 0.45)
        foglia(D, GR, s * 0.50, 17.02, 0.04, 0.34, -s * 0.9)
        box(GR, *X(s, 0.0, 0.52), 17.02, 17.26, -0.60, 0.0)
    foglia(D, GR, 0.0, 16.90, 0.04, 0.56)
    # cornice scolpita e guscio della nicchia
    est = tondo(0.0, 15.79, 0.75, 13.72, 14)
    anello(SC, tondo(0.0, 15.79, 0.56, 13.90, 14), est, [(0.0, -0.30), (0.0, 0.04), (0.25, 0.08), (0.5, 0.05), (0.8, 0.10), (1.0, 0.10), (1.0, -0.02)])
    for s in (-1, 1):
        for k in range(12):
            tube(GR, (s * 0.655, 13.98 + 0.15 * k, 0.07), (s * 0.655, 14.08 + 0.15 * k, 0.10), 0.028, 0.045, seg=5)
    for k in range(13):
        t = math.pi * (k + 0.5) / 13
        ball(GR, 0.655 * math.cos(t), 15.79 + 0.655 * math.sin(t), 0.07, 0.05, seg=5)
    lsi.conca(NI, LE, 0.0, 0.57, 13.88, 15.79, 0.46, -0.06, 14, 5)
    box(SC, -0.80, 0.80, 13.66, 13.80, -0.3, 0.16)


def nicchie(S):
    for s, nome in ((-1, "madonna"), (1, "gabriele")):
        c = s * 2.96
        lsi.conca(NI, None, c, 0.505, 2.0, 3.65, 0.52, -0.02, 14, 5)
        box(NI, c - 0.50, c + 0.50, 1.95, 2.02, -0.56, -0.005)
        box(LE, c - 0.30, c + 0.30, 2.01, 2.10, -0.45, -0.02)
        posa(FL, S[nome], c - 0.01, 2.09, -0.245, 0.965)
        scultura.arco(M, c, 3.65, 0.72, 0.72, 0.215, -0.05, 0.012, 18)


# ---- portale -------------------------------------------------------------------------------------------------------------
def portale(D, S):
    battenti()
    box(GI, -1.16, 1.16, -0.02, 0.07, -0.5, 0.30)
    for s in (-1, 1):
        box(LE, *X(s, 1.0, 1.22), 0.05, 4.60, -0.5, 0.05)  # stipite
        box(LE, *X(s, 1.04, 1.10), 0.20, 4.20, 0.05, 0.075)
        # dado unico per colonna e mezza lesena
        for z0, z1, e in ((0.0, 0.14, 0.07), (0.14, 0.24, 0.03), (0.24, 0.98, 0.0), (0.98, 1.05, 0.04), (1.05, 1.14, 0.09)):
            box(LE, *X(s, 1.17 - e, 1.70 + e), z0, z1, 0.0, 0.58 + e)
            box(LE, *X(s, 1.70, 1.98 + e), z0, z1, 0.0, 0.22 + e)
        box(LE, *X(s, 1.26, 1.61), 0.34, 0.88, 0.58, 0.595)
        # colonna: terzo basso a girali, fusto liscio coi fori delle appliques, capitello con le testine
        x, d, r = s * 1.435, 0.32, 0.188
        lathe(LE, x, d, 1.14, [(0.0, 0.25), (0.06, 0.26), (0.10, 0.215), (0.14, 0.225), (0.19, r)], seg=18)
        lathe(LE, x, d, 1.33, [(0.0, r), (0.92, r), (0.94, r * 1.12), (1.0, r * 1.12), (1.02, 0.985 * r), (2.76, 0.87 * r), (2.78, 0.95 * r), (2.82, 0.95 * r), (2.84, 0.87 * r)], seg=18)
        for j in range(4):
            for k in range(5):
                t = math.pi * (k + 0.5 * (j % 2)) / 5
                prima = volto(x, d, math.pi / 2 - t)
                girale(FL, 0.0, 1.45 + 0.225 * j, 0.088, r - 0.015, 1 if (j + k) % 2 else -1, False)
                tube(FL, (-0.07, 1.36 + 0.225 * j, r), (0.05, 1.55 + 0.225 * j, r + 0.01), 0.014, 0.024, seg=5)
                kit.frame[:] = prima
        for k in range(5):                                 # le tracce scure degli intarsi perduti
            prima = volto(x, d, -s * 0.75)
            box(SC, -0.025, 0.025, 2.52 + 0.32 * k, 2.66 + 0.32 * k, r * 0.9 - 0.02, r - 0.01 * k * 0.5 + 0.004)
            kit.frame[:] = prima
        posa(FL, D["capitello"], x, 4.15, d, 0.90)
        for a in (-0.8, 0.0, 0.8):
            prima = volto(x, d, a)
            posa(FL, S["testina"], 0.0, 4.43, 0.13, 0.42)
            kit.frame[:] = prima
        box(LE, x - 0.25, x + 0.25, 4.55, 4.62, d - 0.25, d + 0.25)
        # mezza lesena esterna scolpita
        box(LE, *X(s, 1.70, 1.96), 1.14, 4.62, 0.0, 0.12)
        candelabra(FL, s * 1.83, 0.22, 1.25, 4.12, 0.12, 0.22)
        posa(FL, D["capitello"], s * 1.83, 4.15, 0.08, 0.62, kz=0.98)
        # vaso di pietra a palla coi manici a foglia e la fiamma
        box(LE, *X(s, 1.20, 1.78), 5.40, 5.60, 0.0, 0.62)
        box(SC, *X(s, 1.16, 1.82), 5.60, 5.68, 0.0, 0.67)
        d = 0.40
        lathe(GR, x, d, 5.68, [(0.0, 0.13), (0.04, 0.12), (0.06, 0.07), (0.10, 0.15), (0.17, 0.19), (0.24, 0.20), (0.31, 0.18), (0.38, 0.11), (0.40, 0.09), (0.43, 0.13), (0.45, 0.11)], seg=16)
        for k in range(7):
            t = 2 * math.pi * k / 7
            prima = volto(x, d, t)
            foglia(D, GR, 0.0, 6.08, 0.03, 0.22 if k % 2 else 0.28)
            kit.frame[:] = prima
        foglia(D, GR, x, 6.10, d - 0.04, 0.36)
        for q in (-1, 1):
            chiocciola(GR, x + q * 0.24, 5.88, 0.075, d - 0.04, d + 0.05, s=q, giri=1.3, spesso=0.5)
            foglia(D, GR, x + q * 0.18, 5.80, d, 0.20, -q * 0.9)
    # architrave col cartoccio, fregio scritto, cornice
    box(LE, -1.24, 1.24, 4.20, 4.62, -0.5, 0.06)
    box(LE, -1.00, 1.00, 4.20, 4.26, 0.06, 0.09)
    for z0, z1, e in ((4.62, 4.70, 0.0), (4.70, 4.78, 0.03), (4.78, 4.84, 0.07)):
        box(LE, -1.24, 1.24, z0, z1, 0.0, 0.14 + e)
        for s in (-1, 1):
            box(LE, *X(s, 1.20 - e, 1.67 + e), z0, z1, 0.0, 0.54 + e)
            box(LE, *X(s, 1.67, 1.96 + e), z0, z1, 0.0, 0.18 + e)
    box(FR, -1.24, 1.24, 4.84, 5.14, 0.0, 0.14)
    for s in (-1, 1):
        box(FR, *X(s, 1.22, 1.65), 4.84, 5.14, 0.0, 0.53)
        box(FR, *X(s, 1.65, 1.95), 4.84, 5.14, 0.0, 0.17)
        girale(FL, s * 1.34, 4.99, 0.10, 0.53, s)
        girale(FL, s * 1.54, 4.99, 0.10, 0.53, -s)
    righe_scritte(-1.10, 1.10, 4.92, 5.08, 0.14)
    posa(FL, D["cherubino"], 0.0, 4.40, 0.07, 0.62)
    for s in (-1, 1):
        girale(FL, s * 0.52, 4.41, 0.12, 0.06, s)
        nastro(FL, curva([(s * 0.50, 4.30), (s * 0.68, 4.30), (s * 0.84, 4.44), (s * 0.98, 4.38)], 4), [0.07] * 12 + [0.03], 0.05, 0.11)
    pl = [(-1.96, 0.0), (-1.96, 0.17), (-1.66, 0.17), (-1.66, 0.53), (-1.21, 0.53), (-1.21, 0.14), (1.21, 0.14), (1.21, 0.53), (1.66, 0.53), (1.66, 0.17), (1.96, 0.17), (1.96, 0.0)]
    corsa(SC, pl, [(0.0, 5.12), (0.03, 5.12), (0.03, 5.18), (0.08, 5.22), (0.12, 5.24), (0.12, 5.31), (0.18, 5.36), (0.20, 5.38), (0.20, 5.42), (0.0, 5.44)], -0.12)
    # sopra la cornice: fregio a girali fra due dadi, frutta, timpanello a squame, volute
    box(LE, -0.86, 0.86, 5.42, 5.70, 0.0, 0.26)
    box(SC, -0.90, 0.90, 5.70, 5.76, 0.0, 0.31)
    for s in (-1, 1):
        box(LE, *X(s, 0.60, 0.86), 5.42, 5.70, 0.26, 0.30)
        for x, r, v in ((0.14, 0.125, 1), (0.40, 0.125, -1)):
            girale(FL, s * x, 5.56, r, 0.26, s * v)
        posa(FL, S["frutta"], s * 1.03, 5.43, 0.26, 0.66, s)
        posa(FL, S["frutta"], s * 0.76, 5.75, 0.14, 0.40, -s)
        chiocciola(GR, s * 0.50, 5.88, 0.12, 0.16, 0.38, s=s, giri=1.5, spesso=0.40)
        nastro(SC, [(s * 0.47, 5.92), (0.0, 6.34)], 0.05, 0.16, 0.42)
    foglia(D, FL, 0.0, 5.44, 0.27, 0.26)
    prism(GR, [(-0.46, 5.76), (0.46, 5.76), (0.0, 6.32)], 0.16, 0.34)
    for j in range(8):
        z = 5.79 + 0.064 * j
        w = 0.43 * (1 - (z - 5.76) / 0.56)
        n = max(1, round(2 * w / 0.095))
        for k in range(n):
            x = -w + 2 * w * (k + 0.5) / n
            ball(GR, x, z, 0.35, 0.048, seg=6)
    box(GR, -0.24, 0.24, 5.76, 6.00, 0.0, 0.17)
    posa(FL, S["redentore"], 0.0, 6.00, 0.18, 0.88)


def righe_scritte(x0, x1, z0, z1, d):
    """l'epigrafe del 1778: da questa distanza si vedono i segni, non le parole."""
    rng, x = random.Random(1778), x0
    while x < x1 - 0.05:
        w = rng.choice((0.018, 0.018, 0.05, 0.065))
        if w > 0.03:
            box(SC, x, x + w, z0, z0 + 0.012, d - 0.01, d + 0.004)
            box(SC, x, x + w, z1 - 0.012, z1, d - 0.01, d + 0.004)
        box(SC, x, x + 0.013, z0, z1, d - 0.01, d + 0.004)
        x += w + rng.choice((0.03, 0.03, 0.03, 0.07))


def battenti():
    box(PO, -1.03, 1.03, 0.04, 4.24, -0.50, -0.40)
    alt = (0.07, 0.66, 1.36, 2.06, 2.76, 3.46, 4.16)
    for i, (z0, z1) in enumerate(zip(alt, alt[1:])):
        for x0, x1 in ((-0.98, -0.52), (-0.49, -0.02), (0.02, 0.49), (0.52, 0.98)):
            if i == 0:
                box(PO, x0 + 0.01, x1 - 0.01, z0 + 0.01, z1 - 0.03, -0.40, -0.37)
                continue
            box(PO, x0 + 0.035, x1 - 0.035, z0 + 0.04, z1 - 0.04, -0.40, -0.372)
            box(PO, x0 + 0.085, x1 - 0.085, z0 + 0.09, z1 - 0.09, -0.372, -0.352)
    box(BU, -0.012, 0.012, 0.05, 4.2, -0.40, -0.36)


# ---- fianchi e navata ----------------------------------------------------------------------------------------------------
def navata(D, S):
    cap = scultura.leggera("capitello_lesena", 900)
    for s in (-1, 1):
        prima = volto(s * XM, 0.0, s * math.pi / 2)        # x locale = s * metri dietro la facciata
        fori = [(tondo(s * t, 9.45, 0.60, 7.30, 10), -0.14) for t in (2.65, 6.60, 14.45, 19.6)] + [(quadro(s * 10.6 - 0.65, s * 10.6 + 0.65, 7.38, 10.25), -0.22)]
        solido(M, quadro(*X(s, 0.5, -FN + 0.3), -TERRA - 0.3, 12.20), fori, -0.8, 0.0)
        box(M, *X(s, 0.9, -FN), -TERRA - 0.3, 0.72, -0.2, 0.10)
        box(LE, *X(s, 0.9, -FN), 0.72, 0.80, -0.2, 0.07)
        for t in LESF:
            a, b = X(s, t, t + LW)
            box(PI, a, b, -TERRA - 0.3, 11.42, -0.1, 0.10)
            box(M, a - 0.04, b + 0.04, -TERRA - 0.3, 0.72, -0.1, 0.18)
            box(PI, a - 0.05, b + 0.05, 10.45, 10.54, -0.1, 0.15)
            posa(FL, cap, (a + b) / 2, 10.82, 0.07, 0.55, s, 0.395)
            riquadro((a + b) / 2, 0.10)
        posa(FL, cap, s * 0.55, 10.82, 0.07, 0.52, s, 0.395)
        riquadro(s * 0.55, 0.10, 0.95)
        for t in (2.65, 6.60, 14.45, 19.6):
            box(SC, s * t - 0.72, s * t + 0.72, 7.16, 7.30, -0.1, 0.10)
        # finestra di mezzo, col davanzale a mensoline
        c = s * 10.6
        anello(LE, quadro(c - 0.65, c + 0.65, 7.38, 10.25), quadro(c - 0.82, c + 0.82, 7.28, 10.42), [(0.0, -0.2), (0.0, 0.05), (0.4, 0.07), (1.0, 0.07), (1.0, -0.02)])
        box(SC, c - 0.92, c + 0.92, 10.42, 10.54, -0.1, 0.16)
        box(SC, c - 1.0, c + 1.0, 7.16, 7.30, -0.1, 0.20)
        for q in (-1, 1):
            wedge(LE, c + q * 0.72 - 0.09, c + q * 0.72 + 0.09, [(0.0, 6.72), (0.05, 6.72), (0.16, 7.16), (0.0, 7.16)])
        if s < 0:
            porta_fianco(D, c)
        kit.frame[:] = prima
    # tetto: terrazza a due falde quasi piane, dietro il cornicione
    prism(TE, [(-6.25, 12.84), (6.25, 12.84), (0.0, 13.20)], FN - 0.3, -0.68)
    box(M, -5.4, 5.4, 11.9, 12.86, FN - 0.2, -0.5)


def porta_fianco(D, c):
    """porta laterale verso la strada: gradini, mostra liscia, cornice e un busto in mezzo a due riccioli."""
    box(PO, c - 0.80, c + 0.80, 0.26, 3.30, 0.0, 0.03)
    for q in (-1, 1):
        for z0, z1 in ((0.36, 1.25), (1.35, 2.25), (2.35, 3.20)):
            box(PO, *sorted((c + q * 0.08, c + q * 0.72)), z0, z1, 0.03, 0.055)
        box(LE, *sorted((c + q * 0.78, c + q * 1.05)), 0.0, 3.60, 0.0, 0.17)
        box(LE, *sorted((c + q * 1.05, c + q * 1.24)), 0.0, 3.60, 0.0, 0.11)
        box(LE, *sorted((c + q * 0.76, c + q * 1.28)), 0.0, 0.70, 0.0, 0.20)
        chiocciola(SC, c + q * 0.62, 4.62, 0.24, 0.0, 0.22, s=q, giri=1.5, spesso=0.38)
        nastro(SC, curva([(c + q * 1.05, 4.46), (c + q * 0.95, 4.72), (c + q * 0.66, 4.90), (c + q * 0.34, 5.14)]), 0.11, 0.0, 0.20)
    box(LE, c - 1.05, c + 1.05, 3.30, 3.62, 0.0, 0.17)
    box(FR, c - 1.20, c + 1.20, 3.62, 4.02, 0.0, 0.12)
    for z0, z1, e in ((4.02, 4.12, 0.06), (4.12, 4.22, 0.14), (4.22, 4.32, 0.26)):
        box(SC, c - 1.22 - e, c + 1.22 + e, z0, z1, 0.0, 0.14 + e)
    box(SC, c - 0.34, c + 0.34, 4.32, 4.98, 0.0, 0.20)
    posa(FL, D["cherubino"], c, 5.14, 0.08, 1.05)
    box(SC, c - 0.30, c + 0.30, 5.42, 5.50, 0.0, 0.18)
    for k in range(6):                                     # gradini coi corrimano
        o = 0.30 * k
        box(GI, c - 1.35 - 0.5 * o, c + 1.35 + 0.5 * o, -TERRA - 0.2, 0.26 - 0.17 * (k + 1) + 0.17, 0.0, 0.75 + o)
    for q in (-1, 1):
        tube(FE, (c + q * 1.45, 0.10, 0.25), (c + q * 1.45, 1.05, 0.25), 0.022, seg=6)
        tube(FE, (c + q * 1.45, -0.84, 1.95), (c + q * 1.45, 0.20, 1.95), 0.022, seg=6)
        tube(FE, (c + q * 1.45, 1.05, 0.25), (c + q * 1.45, 0.20, 1.95), 0.022, seg=6)


# ---- corpo dietro: le due torrette, il braccio a nord, il campanile a vela ------------------------------------------------
NB = -31.8                                                 # filo del muro verso il chiostro
MASSE = ((-8.0, 8.1, -27.0, FN), (-9.8, 12.4, NB, -26.44))


def buca(x, z0, z1, w=0.34):
    box(BU, x - w, x + w, z0, z1, -0.05, 0.03)
    box(LE, x - w - 0.10, x + w + 0.10, z1, z1 + 0.14, -0.05, 0.05)
    box(LE, x - w - 0.10, x + w + 0.10, z0 - 0.10, z0, -0.05, 0.08)


def corpo(D):
    for x0, x1, d0, d1 in MASSE:
        box(M, x0, x1, -TERRA - 0.3, 13.05, d0, d1)
        box(TE, x0 + 0.3, x1 - 0.3, 13.0, 13.16, d0 + 0.3, d1 - 0.3)
    # parapetto: segue il contorno a T
    giro = [(-5.6, FN), (-8.0, FN), (-8.0, -26.44), (-9.8, -26.44), (-9.8, NB), (12.4, NB), (12.4, -26.44), (8.1, -26.44), (8.1, FN), (5.6, FN)]
    corsa(M, giro[::-1], [(0.0, 12.9), (0.0, 13.58)], -0.35)
    corsa(SC, giro[::-1], [(0.0, 13.54), (0.05, 13.54), (0.07, 13.62), (0.0, 13.64)], -0.40)
    prima = volto(0.0, FN, 0.0)
    buca(-6.97, 9.80, 10.84, 0.29)
    for x in (6.9,):
        buca(x, 9.80, 10.84, 0.29)
    kit.frame[:] = prima
    prima = volto(0.0, -26.44, 0.0)
    for x in (-8.9, 10.2):
        for z0, z1 in ((1.83, 2.83), (5.05, 5.90), (8.16, 9.30)):
            buca(x, z0, z1)
    kit.frame[:] = prima
    for pl in ([(-9.8, NB), (-9.8, -26.44), (-8.0, -26.44)], [(8.1, -26.44), (12.4, -26.44), (12.4, NB)]):      # marcapiano a scarpa
        corsa(M, pl, [(0.0, 6.75), (0.16, 7.05), (0.16, 7.30), (0.0, 7.62)], -0.1)
        corsa(SC, pl, [(0.10, 7.28), (0.22, 7.30), (0.22, 7.38), (0.0, 7.46)], -0.1)
    for s in (-1, 1):                                      # finestre dei lati corti
        prima = volto(-9.8 if s < 0 else 12.4, -29.1, s * math.pi / 2)
        for z0, z1 in ((1.9, 3.2), (8.3, 9.9)):
            buca(0.0, z0, z1, 0.42)
        kit.frame[:] = prima
    vela(D)
    # ala bassa a levante e casotto intonacato
    box(M, 12.3, 16.9, -TERRA - 0.3, 6.0, NB + 0.05, -28.4)
    box(TO, 12.3, 17.0, 6.0, 6.14, NB - 0.05, -28.3)
    box(INT, 12.9, 16.0, -TERRA - 0.3, 2.35, NB - 2.6, NB + 0.1)
    box(TO, 12.8, 16.1, 2.35, 2.45, NB - 2.7, NB + 0.1)
    prima = volto(14.4, NB - 2.6, math.pi)
    box(VD, -0.45, 0.45, -TERRA, 1.35, 0.0, 0.06)
    kit.frame[:] = prima


def vela(D):
    """campanile a vela: due archi sotto e uno sopra, con le spallette a ricciolo."""
    c, d0, d1 = -1.20, -24.35, -23.55
    solido(PI, quadro(c - 2.15, c + 2.15, 12.9, 18.20), [(tondo(c + q * 0.76, 17.28, 0.36, 15.0), None) for q in (-1, 1)], d0, d1)
    solido(PI, quadro(c - 0.97, c + 0.97, 18.5, 20.62), [(tondo(c, 19.72, 0.30, 18.95), None)], d0 + 0.1, d1 - 0.1)
    for h, z, e in ((2.15, 18.12, 0.0), (0.97, 20.55, 0.1)):
        g = [(c - h, d0 + e), (c - h, d1 - e), (c + h, d1 - e), (c + h, d0 + e)]
        corsa(SC, g, [(0.0, z), (0.05, z), (0.08, z + 0.10), (0.20, z + 0.16), (0.28, z + 0.26), (0.28, z + 0.34), (0.0, z + 0.38)], -0.6)
        g = [(x, -47.9 - d) for x, d in g]
    for q in (-1, 1):
        box(SC, *sorted((c + q * 1.45, c + q * 2.22)), 16.10, 16.24, d0 - 0.06, d1 + 0.06)
        box(SC, c + q * 0.76 - 0.42, c + q * 0.76 + 0.42, 14.86, 15.0, d0 - 0.05, d1 + 0.05)
        for d in (d1, d0 - 0.05):
            arco(SC, c + q * 0.76, 17.28, 0.50, 0.50, 0.14, d, d + 0.05, 14)
        nastro(PI, curva([(c + q * 2.02, 18.56), (c + q * 1.62, 18.66), (c + q * 1.28, 18.95), (c + q * 1.02, 19.55)]), 0.20, d0 + 0.15, d1 - 0.15)
        chiocciola(PI, c + q * 1.92, 18.72, 0.20, d0 + 0.12, d1 - 0.12, s=q, giri=1.3, spesso=0.45)
        prism(PI, [(c + q * 0.9, 18.48), (c + q * 1.85, 18.48), (c + q * 1.25, 18.92), (c + q * 0.9, 19.35)][::q], d0 + 0.2, d1 - 0.2)
        chiocciola(PI, c + q * 0.52, 21.10, 0.18, d0 + 0.15, d1 - 0.15, s=q, giri=1.3, spesso=0.45)
    for d in (d1 - 0.1, d0 + 0.05):
        arco(SC, c, 19.72, 0.42, 0.42, 0.12, d, d + 0.05, 14)
    box(PI, c - 0.36, c + 0.36, 20.9, 21.50, d0 + 0.2, d1 - 0.2)
    wedge(SC, c - 0.46, c + 0.46, [(d0 + 0.10, 21.50), (d1 - 0.10, 21.50), ((d0 + d1) / 2, 21.74)])
    tube(FE, (c, 21.7, (d0 + d1) / 2), (c, 22.35, (d0 + d1) / 2), 0.025, seg=5)
    tube(FE, (c - 0.18, 22.12, (d0 + d1) / 2), (c + 0.18, 22.12, (d0 + d1) / 2), 0.025, seg=5)
    for x, z, r in ((c - 0.76, 17.35, 0.27), (c + 0.76, 17.35, 0.27), (c, 19.78, 0.22)):      # campane
        dm = (d0 + d1) / 2
        lathe(FE, x, dm, z - 1.25 * r, [(0.0, r), (0.10 * r, 0.95 * r), (0.5 * r, 0.66 * r), (1.0 * r, 0.52 * r), (1.25 * r, 0.20 * r)], seg=12)
        tube(FE, (x - 1.5 * r, z + 0.02, dm), (x + 1.5 * r, z + 0.02, dm), 0.035, seg=6)


def dietro():
    """il muro verso il chiostro: intonaco stinto, balconata coi balaustri sugli archetti ciechi, finestre."""
    prima = volto(0.0, NB, math.pi)                        # x locale = -x
    a, b = -12.38, 9.78
    box(INT, a, b, 5.5, 13.05, -0.05, 0.03)
    box(AZ, a, b, 0.35, 5.2, -0.05, 0.03)
    for x in (-10.6, -6.5, -1.0, 4.5):
        box(CR, x - 0.50, x + 0.50, 5.7, 8.75, 0.0, 0.07)
        box(AZ, x - 0.36, x + 0.36, 5.7, 8.60, 0.07, 0.085)
        box(CR, x - 0.03, x + 0.03, 5.7, 8.60, 0.085, 0.10)
    x = -10.1
    box(CR, x - 0.48, x + 0.48, 2.30, 4.20, 0.0, 0.08)
    box(BU, x - 0.34, x + 0.34, 2.44, 4.04, 0.08, 0.11)
    for k in range(5):
        tube(FE, (x - 0.28 + 0.14 * k, 2.44, 0.14), (x - 0.28 + 0.14 * k, 4.04, 0.14), 0.012, seg=4)
    box(VD, 1.2, 2.3, -TERRA, 1.45, 0.0, 0.06)
    box(CH, 1.05, 2.45, 1.45, 1.62, 0.0, 0.10)
    tube(FE, (-4.2, 0.0, 0.08), (-4.2, 5.5, 0.08), 0.045, seg=6)
    # archetti ciechi, mensole, soletta e balaustrata
    a, b, sp = -11.2, 9.6, 1.05
    n = 10
    p = (b - a) / n
    for k in range(n):
        c = a + p * (k + 0.5)
        scultura.arco_muro(CH, c, 4.72, 0.86, c - p / 2, c + p / 2, 5.72, 0.0, sp, 10)
    for k in range(n + 1):
        c = a + p * k
        c0, c1 = max(a, c - p / 2 + 0.86), min(b, c + p / 2 - 0.86)
        wedge(CH, c0, c1, [(0.0, 3.95), (0.12, 3.95), (0.22, 4.25), (0.55, 4.45), (sp, 4.72), (0.0, 4.72)])
    for z0, z1, e in ((5.72, 5.80, 0.05), (5.80, 5.90, 0.12), (5.90, 5.98, 0.18)):
        box(TO if e > 0.1 else CH, a - e, b + e, z0, z1, 0.0, sp + e)
    box(CH, a, b, 5.98, 6.08, sp - 0.20, sp + 0.02)
    box(TO, a - 0.04, b + 0.04, 6.82, 6.96, sp - 0.24, sp + 0.07)
    m = 68
    for k in range(m):
        x = a + (b - a) * (k + 0.5) / m
        if k % 14 == 0:
            box(CH, x - 0.14, x + 0.14, 6.08, 6.82, sp - 0.20, sp + 0.02)
        else:
            lathe(CH, x, sp - 0.09, 6.08, [(0.0, 0.085), (0.06, 0.085), (0.10, 0.045), (0.24, 0.095), (0.34, 0.085), (0.56, 0.042), (0.64, 0.085), (0.74, 0.085)], seg=7)
    for x in (a + 0.08, b - 0.08):
        box(CH, x - 0.08, x + 0.08, 6.0, 6.9, 0.0, sp)
    kit.frame[:] = prima


# ---- portico col pozzo ---------------------------------------------------------------------------------------------------
GIRO = math.pi - 0.0955                                    # il portico guarda a nord, girato di 5 gradi e mezzo rispetto alla chiesa
POR = (5.37, -46.74)                                       # mezzeria del lato nord, filo di fuori
PW, PL, SPM = 3.35, 10.70, 0.46                            # mezza larghezza, lunghezza, spessore
ZP, ZI, ZM = 1.16, 3.62, 5.22                              # cima del parapetto, imposta degli archi, cima del muro


def nel_portico(x, d, az=0.0):
    prima = volto(*POR, GIRO)
    volto(x, d, az)
    return prima


def lato_portico(h, colonne, varco, duri):
    """un lato del portico nel suo piano: parapetto col varco in mezzo, colonne, archi un po' schiacciati, muro e copertina di muschio."""
    g = -TERRA
    pilastro = h - colonne[-1]                             # larghezza del pilastro d'angolo
    for s in (-1, 1):
        a, b = X(s, varco, h + 0.06)
        duri(True)
        box(CH, a, b, g - 0.2, g + 1.0, -SPM - 0.06, 0.08)
        box(TO, a - 0.05, b + 0.05, g + 1.0, g + ZP, -SPM - 0.10, 0.14)
        box(CH, *X(s, colonne[-1], h), g + ZP, g + ZI, -SPM, 0.0)
        duri(False)
        box(CH, *X(s, colonne[-1] - 0.20, colonne[-1]), g + ZP, g + ZI, -SPM + 0.09, -0.09)      # mezza colonna piatta contro il pilastro
        for z0, z1, e in ((g + ZP, g + ZP + 0.20, 0.05), (g + ZI - 0.25, g + ZI - 0.12, 0.05), (g + ZI - 0.12, g + ZI, 0.11)):
            box(CH, *X(s, colonne[-1] - 0.20 - e, colonne[-1]), z0, z1, -SPM + 0.09 - e, -0.09 + e)
    for x in sorted({q * c for c in colonne[:-1] for q in (-1, 1)}):
        m = -SPM / 2
        box(CH, x - 0.21, x + 0.21, g + ZP, g + ZP + 0.07, m - 0.21, m + 0.21)
        lathe(CH, x, m, g + ZP + 0.07, [(0.0, 0.20), (0.05, 0.215), (0.09, 0.165), (0.13, 0.19), (0.17, 0.19), (0.21, 0.148), (1.92, 0.132), (1.94, 0.155), (1.98, 0.155), (2.0, 0.135), (2.07, 0.14), (2.14, 0.20)], seg=14)
        box(CH, x - 0.23, x + 0.23, g + ZI - 0.25, g + ZI - 0.12, m - 0.23, m + 0.23)
        box(CH, x - 0.28, x + 0.28, g + ZI - 0.12, g + ZI, m - 0.28, m + 0.28)
    # archi: il muro sopra, fuori di pietra e dentro intonacato, più la ghiera
    nodi = [-colonne[-1] + 0.20] + sorted({q * c for c in colonne[:-1] for q in (-1, 1)}) + [colonne[-1] - 0.20]
    for i, (xa, xb) in enumerate(zip(nodi, nodi[1:])):
        xa, xb = xa + (0.15 if i else 0.0), xb - (0.15 if i < len(nodi) - 2 else 0.0)
        c, r, al = (xa + xb) / 2, (xb - xa) / 2, 0.62
        pts = [(c + r * math.cos(math.pi * k / 12), g + ZI + al * math.sin(math.pi * k / 12)) for k in range(13)]
        for mat, d0, d1 in ((CH, -SPM + 0.03, 0.0), (INT, -SPM, -SPM + 0.03)):
            for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
                prism(mat, [(x0, z0), (x1, z1), (x1, g + ZM), (x0, g + ZM)], d0, d1)
        for d0, d1 in ((-0.02, 0.035), (-SPM - 0.03, -SPM + 0.035)):
            arco(CH, c, g + ZI, r + 0.17, al + 0.17, 0.185, d0, d1, 14)
    for i, x in enumerate(nodi):                           # fra un arco e l'altro, e sopra i pilastri
        a, b = (x - 0.15, x + 0.15) if 0 < i < len(nodi) - 1 else ((-h, x) if i == 0 else (x, h))
        box(CH, a, b, g + ZI, g + ZM, -SPM + 0.03, 0.0)
        box(INT, a + (SPM if i == 0 else 0), b - (SPM if i == len(nodi) - 1 else 0), g + ZI, g + ZM, -SPM, -SPM + 0.03)
    wedge(TO, -h - 0.12, h + 0.12, [(-SPM - 0.08, g + ZM), (0.14, g + ZM), (0.14, g + ZM + 0.07), (-0.10, g + ZM + 0.20), (-SPM + 0.1, g + ZM + 0.20), (-SPM - 0.08, g + ZM + 0.07)])


def portico(sol):
    mx, my = PW, PL / 2
    for x, d, az, h, colonne, varco in ((0.0, 0.0, 0.0, mx, (0.90, 2.50), 0.60), (0.0, -PL, math.pi, mx, (0.90, 2.50), 0.60),
                                       (mx, -my, math.pi / 2, my, (0.82, 2.46, 4.10), 0.50), (-mx, -my, -math.pi / 2, my, (0.82, 2.46, 4.10), 0.50)):
        prima = nel_portico(x, d, az)
        lato_portico(h, colonne, varco, sol)
        kit.frame[:] = prima
    prima = nel_portico(0.0, 0.0)
    g = -TERRA
    sol(True)
    lastra(GI, [(-PW + 0.1, -PL + 0.1), (PW - 0.1, -PL + 0.1), (PW - 0.1, -0.1), (-PW + 0.1, -0.1)], g - 0.3, g + 0.05)
    sol(False)
    rng = random.Random(1618)
    for k in range(34):                                    # muschio fra le chianche
        x, d = round(rng.uniform(-2.6, 2.6) / 0.5) * 0.5, round(rng.uniform(-9.9, -0.9) / 0.6) * 0.6
        a, b = rng.uniform(0.17, 0.25), rng.uniform(0.2, 0.3)
        lastra(MU, [(x - a, d - b * 0.9), (x + a * 0.8, d - b), (x + a, d + b * 0.7), (x - a * 0.7, d + b)], g + 0.03, g + 0.056 + 0.002 * (k % 3))
    pozzo(0.05, -2.95, g + 0.05)
    kit.frame[:] = prima


def pozzo(x, d, g):
    """il pozzo miracoloso: vera a forma di sarcofago, grata, due pilastri e la traversa di ferro della carrucola."""
    prof = [(0.0, 0.0), (0.10, 0.0), (0.13, -0.03), (0.17, -0.02), (0.22, -0.07), (0.30, -0.12), (0.42, -0.06), (0.56, -0.04), (0.66, -0.07), (0.72, -0.12), (0.76, -0.08), (0.80, -0.03), (0.88, -0.02), (0.90, -0.04)]
    w, l, v = 0.60, 1.10, []
    for z, e in prof:
        v += [kit.P(x + a * (w + e), g + z, d + b * (l + e)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    n = len(prof)
    kit.add(GI, v, [[3, 2, 1, 0], [4 * n - 4, 4 * n - 3, 4 * n - 2, 4 * n - 1]] + [[4 * j + i, 4 * j + (i + 1) % 4, 4 * j + 4 + (i + 1) % 4, 4 * j + 4 + i] for j in range(n - 1) for i in range(4)])
    box(BU, x - 0.36, x + 0.36, g + 0.89, g + 0.905, d - 0.56, d + 0.56)
    for k in range(13):
        q = d - 0.52 + 1.04 * k / 12
        box(FE, x - 0.38, x + 0.38, g + 0.90, g + 0.925, q - 0.014, q + 0.014)
    for q in (-1, 1):
        box(GI, x + q * 0.38 - 0.02, x + q * 0.38 + 0.02, g + 0.90, g + 0.93, d - 0.58, d + 0.58)
        box(GI, x - 0.16, x + 0.16, g + 0.88, g + 2.72, d + q * 0.80 - 0.16, d + q * 0.80 + 0.16)
    tube(FE, (x, g + 2.42, d - 0.7), (x, g + 2.42, d + 0.7), 0.022, seg=6)
    for q in (-0.05, 0.05):
        tube(FE, (x, g + 2.42, d + q), (x, g + 2.64, d + q), 0.014, seg=5)
    tube(FE, (x, g + 2.64, d - 0.05), (x, g + 2.64, d + 0.05), 0.014, seg=5)


def cortile():
    """i locali bassi a ponente del chiostro (l'albero tondo accanto al portico è fra gli `arredi` del luogo in world.json)."""
    g = -TERRA
    for x0, x1, d0, d1, z in ((-10.4, -4.8, -43.3, -36.0, 3.75), (-10.7, -5.1, -50.4, -43.6, 3.45)):
        box(CA, x0, x1, g - 0.2, z, d0, d1)
        box(TE, x0 + 0.25, x1 - 0.25, z, z + 0.04, d0 + 0.25, d1 - 0.25)
        corsa(CA, [(x1, d1), (x1, d0), (x0, d0), (x0, d1), (x1, d1)][::-1], [(0.0, z - 0.22), (0.06, z - 0.16), (0.08, z), (0.14, z + 0.06), (0.14, z + 0.16), (0.0, z + 0.18)], -0.25)
    prima = volto(-4.8, -39.6, math.pi / 2)
    box(VD, -2.4, -1.4, g, g + 2.2, 0.0, 0.05)
    box(CR, -2.55, -1.25, g + 2.2, g + 2.35, 0.0, 0.07)
    box(BU, 0.9, 1.6, g + 2.3, g + 2.95, 0.0, 0.06)
    box(VD, 2.1, 3.0, g, g + 2.15, 0.0, 0.05)
    tube(CR, (0.1, g, 0.07), (0.1, 3.6, 0.07), 0.05, seg=6)
    kit.frame[:] = prima


# ---- sagrato -------------------------------------------------------------------------------------------------------------
ALTO = [(-6.15, 0.30), (-6.15, 2.00), (-4.30, 4.70), (-1.70, 5.80), (1.80, 5.90), (4.60, 4.80), (6.30, 2.60), (6.55, 0.30)]
BASSO = [(-8.55, -6.0), (-8.35, 0.0), (-7.90, 6.60), (-5.10, 9.10), (-1.80, 10.40), (2.50, 10.50), (5.80, 9.00), (8.60, 6.10), (9.80, 1.00), (10.30, -3.0)]


def sagrato(sol):
    """il ripiano a otto lati, quattro gradini, e il marciapiede largo con altri due."""
    sol(True)
    b = -TERRA - 0.3
    for i in range(5):
        q = scosta(ALTO, 0.34 * i)
        lastra(GI, [(q[0][0], -0.5)] + q + [(q[-1][0], -0.5)], b, -0.14 * i)
    for i, e in ((4, 0.40), (5, 0.0)):
        q = scosta(BASSO, -e)
        lastra(GI, [(-5.0, q[0][1])] + q + [(5.0, q[-1][1])], b, -0.14 * i - (0.012 if i == 4 else 0.0))
    sol(False)


def urti():
    """collisioni: solo le masse, semplici, che non si vedono."""
    visibile, C = kit.add, scultura._COLL

    def solo_urti(mat, v, f):
        o = len(C["v"])
        C["v"].extend((x, y, z + TERRA) for x, y, z in v)
        C["f"].extend([i + o for i in q] for q in f)

    kit.add = solo_urti
    b = -TERRA - 0.3
    for q in ((-XL, XL, b, 13.0, FN, 0.06), (-4.4, 4.4, 13.0, 14.2, -0.7, 0.0), (-1.9, 1.9, 14.2, 17.2, -0.7, 0.0), (-3.35, 0.95, 13.0, 18.5, -24.35, -23.55),
              (12.3, 16.9, b, 6.1, NB, -28.4), (12.9, 16.0, b, 2.4, NB - 2.6, NB), (-10.4, -4.8, b, 3.8, -43.3, -36.0), (-10.7, -5.1, b, 3.5, -50.4, -43.6),
              (-9.6, 11.2, 4.72, 6.9, NB - 1.1, NB)):
        box(M, *q)
    for x0, x1, d0, d1 in MASSE:
        box(M, x0, x1, b, 13.6, d0, d1)
    for s in (-1, 1):
        box(M, *X(s, 1.12, 1.95), b, 5.4, 0.0, 0.60)
        box(M, *X(s, 2.40, 4.74), b, 0.36, 0.0, 0.52)
    prima = volto(-XM, 0.0, -math.pi / 2)                  # gradini della porta laterale
    for k in range(6):
        o = 0.30 * k
        box(M, -10.6 - 1.35 - 0.5 * o, -10.6 + 1.35 + 0.5 * o, b, 0.26 - 0.17 * k, 0.0, 0.75 + o)
    kit.frame[:] = prima
    for x, d, az, h, colonne in ((0.0, 0.0, 0.0, PW, (0.90,)), (0.0, -PL, math.pi, PW, (0.90,)), (PW, -PL / 2, math.pi / 2, PL / 2, (0.82, 2.46)), (-PW, -PL / 2, -math.pi / 2, PL / 2, (0.82, 2.46))):
        prima = nel_portico(x, d, az)
        for c in colonne:
            for s in (-1, 1):
                box(M, s * c - 0.16, s * c + 0.16, -TERRA + ZP, -TERRA + ZI, -0.39, -0.07)
        box(M, -h, h, -TERRA + ZI + 0.35, -TERRA + ZM + 0.1, -SPM, 0.0)
        kit.frame[:] = prima
    prima = nel_portico(0.0, 0.0)
    box(M, -0.55, 0.65, b, -TERRA + 0.95, -4.05, -1.85)
    for q in (-1, 1):
        box(M, -0.11, 0.21, -TERRA + 0.9, -TERRA + 2.77, -2.95 + q * 0.80 - 0.16, -2.95 + q * 0.80 + 0.16)
    kit.frame[:] = prima
    kit.add = visibile


def main():
    kit.start()
    kit.set_frame((-1.0, FILO), (1.0, FILO))
    sol = scultura.collisioni_inizio()
    diretto = kit.add
    kit.add = lambda mat, v, f: diretto(mat, [(x, y, z + TERRA) for x, y, z in v], f)
    sol(False)
    D, S = scultura.figure(), scultura.santi()
    D["foglia"] = lsi.foglia_acanto()
    figure_nuove(S)
    urti()
    sagrato(sol)
    massa()
    cornicione(D, S)
    festoni(D, S)
    finestra(D, S)
    fastigio(D)
    nicchie(S)
    portale(D, S)
    navata(D, S)
    corpo(D)
    dietro()
    portico(sol)
    cortile()
    kit.add = diretto

    ob = kit.build(ID)
    if "bozza" not in sys.argv:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob))
    scultura.collisioni_fine(ID + "_collisioni")
    ob["lod1_min"] = 0.85
    ob["lod1_fermi"] = ",".join((M, PI, GR, TE, INT, AZ, GI, CA, VE, PO, BU, VD))
    img = scultura.pietre_texture("squinzano_an_", 1627, {
        M: ("conci", 256, 12, 7, 0.085, 1.13, 0.05), PI: ("conci", 256, 12, 7, 0.05, 1.10, 0.04), GR: ("conci", 256, 12, 7, 0.13, 0.84, 0.16),
        INT: ("rumore", 128, 0.06, 0.006), AZ: ("rumore", 128, 0.09, 0.008), GI: ("conci", 128, 4, 2, 0.07, 0.86, 0.12), CH: ("conci", 256, 8, 4, 0.08, 1.06, 0.12),
        LE: ("rumore", 128, 0.07, 0.004), FL: ("rumore", 128, 0.08, 0.004), FR: ("rumore", 128, 0.07, 0.004), SC: ("rumore", 128, 0.14, 0.012),
        PO: ("rumore", 128, 0.07, 0.004), BU: ("rumore", 64, 0.05, 0.0), VE: ("rumore", 64, 0.22, 0.0), FE: ("rumore", 64, 0.08, 0.0), CR: ("rumore", 64, 0.05, 0.0),
        TE: ("rumore", 128, 0.06, 0.006), NI: ("rumore", 64, 0.10, 0.0), TO: ("rumore", 128, 0.22, 0.02), MU: ("rumore", 64, 0.20, 0.0), CA: ("rumore", 128, 0.04, 0.003),
        VD: ("rumore", 64, 0.08, 0.0)})
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
