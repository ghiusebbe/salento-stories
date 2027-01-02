"""La superficie della Lancetta Musetta, dalle misure di lancetta_musetta_disegno.json (solo numpy, senza Blender).

`facce()` dà la metà sinistra della carrozzeria. Una colonna per posizione attorno all'auto, dal centro del muso al centro
della coda (vedi lamina.py):
- fascia bassa, dal fondo alla linea "alta" (bordo davanti del cofano, orlo del faro, spalla della fiancata, bordo sotto il
  lunotto): due superfici a lamina, una per la lamiera e una per il paraurti dietro; fra le due c'è il gradino del paraurti,
  che verso il passaruota sparisce;
- sopra, una sezione a y costante fino alla mezzeria: spalla, riga sotto i vetri, fianco dei vetri, bordo alto delle porte,
  gronda (bordo del cofano, del parabrezza, del tetto e piega del portellone), tetto. Sul cofano il punto 7 è la piega della V;
- la coda, dall'ultima sezione al bordo sotto il lunotto, è una toppa.
"""
import json
import math
import os
import sys

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
from lamina import Giro, lamina_in_giro, misto, morbida, tab  # noqa: E402

with open(os.path.join(QUI, "lancetta_musetta_disegno.json"), encoding="utf-8") as _f:
    D = json.load(_f)
L = {k: [tuple(p) for p in v] for k, v in D["linee"].items()}
GIRO = Giro(1.40, 1.40)
FIDO = 1.5e-3                                # quanto la superficie può scostarsi dai punti letti
S = lambda x, y: GIRO.da((x, y))[0]


def _punti():
    """Punti della lamiera e del paraurti dietro (che davanti e sulle porte è la stessa lamiera)."""
    su, giu = [], []
    metti = lambda pts, l=1.0, dove=(su, giu): [d.append((np.array(q, float), l * FIDO)) for d in dove for q in pts]
    for y, sez in D["fianchi"]:
        metti([(x, y, z) for x, z in sez], 1.5)
    for k, l in (("cofano_muso", 1), ("faro_su", 4), ("faro_giu", 4), ("alta_ant", 2), ("cofano_davanti", 3), ("cucitura_ant", 4), ("fascia_ant", 1.5), ("fascia_ant_su", 2)):
        metti(L[k], l)
    metti(L["spalla"], 1.5)
    metti(D["basso_ant"], 4)
    metti([(0, y, z) for y, z in D["profilo_muso"]])
    solo = (su,)
    for k, l in (("alta_post", 2), ("labbro", 1), ("fanale_fuori", 5), ("fanale_dentro", 4), ("portellone_giu", 3), ("cucitura_post", 5), ("fascia_post_su", 2)):
        metti(L[k], l, solo)
    metti([(x, y, z - 0.06) for x, y, z in L["fascia_post_su"][:-1]], 3, solo)               # la lamiera riparte in piedi dal gradino
    metti(D["alta_coda"], 4, solo)
    metti([(0, y, z) for y, z in D["profilo_coda"]], 1.0, solo)
    metti([q for q in D["basso_post"] if q[1] <= 1.62], 4)
    metti([q for q in D["basso_post"] if q[1] > 1.62], 4, (giu,))
    metti(L["fascia_post"], 1.5, (giu,))
    metti([(x, y, 0.64) for x, y, _ in L["fascia_post"]], 3, (giu,))
    metti([(0, y, z) for y, z in D["profilo_coda_giu"] if z < 0.6], 1.0, (giu,))
    return su, giu


_SU, _GIU = (lamina_in_giro(GIRO, p) for p in _punti())


def lamiera(s, z):
    x, y = GIRO.a_xy(s, float(_SU((s, z * 1.3))[0]))
    return x, y, z


def paraurti(s, z):
    """Sotto la riga del paraurti dietro; davanti al passaruota di dietro è la lamiera."""
    a, b = float(_SU((s, z * 1.3))[0]), float(_GIU((s, z * 1.3))[0])
    x, y = GIRO.a_xy(s, a + (b - a) * misto(0, 1, s, S(0.80, 1.40), S(0.80, 1.60)))
    return x, y, z


def fianco(s, z):
    return lamiera(s, z) if z > _gradino(s) - 1e-6 else paraurti(s, z)


def x_fianco(y, z):
    """Mezza larghezza a (y, z) sul fianco, sotto la linea alta."""
    s = S(0.84, y)
    for _ in range(12):
        s = S(fianco(s, z)[0], y)
    return fianco(s, z)[0]


# ---- le righe della fascia bassa -----------------------------------------------------------------------------
_riga = lambda pts: morbida([(S(x, y), z) for x, y, z in pts])
_alta = _riga(L["cofano_muso"][:-1] + [L["cofano_muso"][-1]] + L["alta_ant"] + L["spalla"] + L["alta_post"][:-1] + L["labbro"])
_gradino = _riga(L["fascia_ant_su"] + [(0.79, -1.60, 0.588), (0.84, -1.25, 0.620), (0.83, -0.7, 0.625), (0.845, 0.2, 0.632), (0.848, 1.0, 0.640), (0.84, 1.40, 0.640), (0.80, 1.62, 0.630)] + L["fascia_post_su"][::-1])
RIGHE = [_riga([(0, -2.005, 0.250), (0.45, -1.92, 0.238), (0.70, -1.70, 0.236), (0.76, -1.62, 0.240), (0.80, -0.88, 0.240), (0.80, 0, 0.245), (0.80, 0.88, 0.252), (0.76, 1.60, 0.302),
                (0.66, 1.72, 0.288), (0.45, 1.80, 0.292), (0.38, 1.815, 0.314), (0, 1.835, 0.318)]),
         _riga([(0, -2.03, 0.300), (0.45, -1.97, 0.295), (0.70, -1.70, 0.295), (0.80, -0.85, 0.308), (0.81, 0.80, 0.308), (0.80, 1.50, 0.350), (0.70, 1.70, 0.350), (0, 1.865, 0.350)]),
         _riga([(0, -2.05, 0.380), (0.45, -1.95, 0.385), (0.72, -1.70, 0.385), (0.82, -0.85, 0.400), (0.83, 0.80, 0.400), (0.80, 1.50, 0.425), (0.70, 1.70, 0.425), (0, 1.90, 0.425)]),
         _riga([(0, -2.06, 0.455), (0.45, -1.97, 0.460), (0.72, -1.70, 0.475), (0.83, -0.85, 0.500), (0.84, 0.80, 0.500), (0.80, 1.50, 0.510), (0.70, 1.70, 0.505), (0, 1.913, 0.505)]),
         _riga(L["fascia_ant"] + [(0.80, -1.5, 0.555), (0.83, -0.85, 0.565), (0.84, 0.80, 0.575), (0.82, 1.50, 0.590)] + L["fascia_post"][::-1]),
         _gradino]
FRAZIONI = (0.25, 0.50, 0.76, 1.0)           # le righe fra il gradino e la linea alta
K_SU = 5                                     # da questa riga in su comanda la lamiera


def colonna(s):
    """I punti della fascia bassa a s, dal fondo alla linea alta."""
    zp, za = RIGHE[-1](s), _alta(s)
    return [(paraurti if k < K_SU else lamiera)(s, r(s)) for k, r in enumerate(RIGHE)] + [lamiera(s, zp + (za - zp) * f) for f in FRAZIONI]


# ---- sopra la linea alta -------------------------------------------------------------------------------------
N_SOPRA = 11                                 # punti di una sezione, compresi i due estremi
TETTO = (0.84, 0.60, 0.30, 0.0)              # dove stanno i punti fra la gronda e la mezzeria
_n = D["n_cofano"]
_cof, _cab, _mez = morbida(D["mezzeria"][:_n + 1]), morbida(D["mezzeria"][_n + 2:]), tab(D["mezzeria"])
z_centro = lambda y: _cof(y) if y < -1.38 else _cab(y) if y > -1.28 else float(np.interp(y, *_mez))
_c = lambda pts, k: morbida([(p[1], p[k]) for p in pts])
_coppia = lambda pts: (_c(pts, 0), _c(pts, 2))
_bx, _bz = _coppia(L["cintura_giu"])
_cx, _cz = _coppia(L["cintura_su"])
_gx, _gz = _coppia(L["porte_su"] + L["guancia"])
_wx, _wz = _coppia(L["cofano"] + L["parabrezza"] + L["gronda"] + L["portellone_piega"])
_vx, _vz = _coppia(L["piega_cofano"])
_fra = lambda p, q, t, su=0.0: (p[0] + (q[0] - p[0]) * t + su * 2 * t * (1 - t), p[1] + (q[1] - p[1]) * t + su * 4 * t * (1 - t))


def sezione(a):
    """Punti (x, z) dal punto `a` della linea alta alla mezzeria, alla sua y."""
    xa, y, za = a
    a, zc = (xa, za), z_centro(y)
    w = (_wx(y), _wz(y))
    if y < -1.06:
        v = (_vx(y), _vz(y))
        if y < -1.64:                        # punta del cofano: la linea alta è l'orlo del faro
            q = misto(0.86, 0.12, y, -1.83, -1.66)
            out = [_fra(a, v, q * i / 6, 0.003) for i in range(7)]
        else:
            out = [_fra(a, w, i / 6, 0.012) for i in range(6)] + [w]
        cofano = out + [v] + [(v[0] * t, zc - (zc - v[1]) * t ** 2) for t in (0.66, 0.33, 0.0)]
        if y < -1.30:
            return cofano
    b, e, g = (_bx(y), _bz(y)), (_cx(y), _cz(y)), (_gx(y), _gz(y))
    k = misto(0, 1, y, 1.47, 1.56)           # dietro il vetro la riga finisce: i due punti sfumano nella mensola
    b, e = (_fra(p, _fra(a, g, t), k) for p, t in ((b, 0.40), (e, 0.62)))
    alto = max(0.0, min(1.0, (g[1] - e[1]) / 0.50))
    p1, p2 = ((e[0] + (g[0] - e[0]) * t + q * alto, e[1] + (g[1] - e[1]) * t) for t, q in ((0.33, 0.020), (0.67, 0.024)))
    esp = misto(2.7, 4.3, y, 1.15, 1.48) - misto(0, 1.2, y, 1.56, 1.66)
    cabina = [a, b, e, p1, p2, g, w] + [(w[0] * t, w[1] + (zc - w[1]) * (1 - t ** esp)) for t in TETTO]
    if y >= -1.06:
        return cabina
    k = misto(0, 1, y, -1.28, -1.08)
    return [_fra(p, q, k) for p, q in zip(cofano, cabina)]


# ---- la griglia ----------------------------------------------------------------------------------------------
X_MUSO = (0.0, 0.095, 0.19, 0.287)           # bordo davanti del cofano: è anche la prima sezione, coi punti di lato raccolti nell'angolo
FARO = ((0.395, -1.824), (0.455, -1.802), (0.497, -1.753), (0.545, -1.700), (0.603, -1.656), (0.665, -1.625), (0.705, -1.610))
Y_FIANCO = (-1.57, -1.50, -1.42, -1.36, -1.30, -1.25, -1.20, -1.15, -1.10, -1.05, -0.97, -0.90, -0.82, -0.74, -0.66, -0.60, -0.53, -0.46, -0.40, -0.32, -0.22, -0.10,
            0.03, 0.17, 0.30, 0.45, 0.62, 0.80, 0.95, 1.07, 1.17, 1.26, 1.32, 1.37, 1.42, 1.46, 1.50, 1.545, 1.585, 1.625, 1.66)
Y_CODA = 1.685
CODA_X = (0.566, 0.561, 0.556, 0.551, 0.546, 0.540, 0.505, 0.44, 0.31, 0.155, 0.0)


def colonne():
    fila = lambda pts, x, i=0: float(np.interp(x, *tab([(p[i], p[1 - i]) for p in pts])))
    muso = [S(x, fila(L["cofano_muso"], x)) for x in X_MUSO] + [S(x, y) for x, y in FARO]
    alto = L["alta_ant"][-2:] + L["spalla"] + L["alta_post"]
    return muso + [S(fila(alto, y, 1), y) for y in Y_FIANCO + (Y_CODA,)] + [S(x, fila(L["labbro"], x)) for x in CODA_X]


J_COFANO = len(X_MUSO) - 1
J_CODA = len(X_MUSO) + len(FARO) + len(Y_FIANCO)


def griglia():
    """(colonne, sezioni): colonne[j] = fascia bassa dal fondo alla linea alta; sezioni[j] = dalla linea alta alla mezzeria."""
    C, Z = [], []
    ss = colonne()
    for j, s in enumerate(ss):
        col = colonna(s)
        if j in (0, len(ss) - 1):
            col = [(0.0, y, z) for _, y, z in col]
        C.append(col)
        a = col[-1]
        Z.append([a] + [(x, a[1], z) for x, z in sezione(a)[1:]] if J_COFANO < j <= J_CODA else None)
    Z[J_COFANO] = [C[J_COFANO][-1]] * (N_SOPRA - J_COFANO - 1) + [C[j][-1] for j in range(J_COFANO, -1, -1)]
    return C, Z


def x_di(y, z):
    """Mezza larghezza a (y, z) su tutto il fianco, vetri compresi."""
    za = _alta(S(0.80, y))
    if z <= za:
        return x_fianco(y, z)
    q = sezione((x_fianco(y, za), y, za))[:7]
    return float(np.interp(z, [p[1] for p in q], [p[0] for p in q]))


def facce():
    """Lista di (punti, etichetta) della metà sinistra: l'etichetta dice alla ricetta che pezzo di carrozzeria è."""
    C, Z = griglia()
    out = []
    n = len(C)
    for j in range(n - 1):
        for k in range(len(C[0]) - 1):
            out.append(([C[j][k], C[j + 1][k], C[j + 1][k + 1], C[j][k + 1]], ("sotto", j, k)))
    for j in range(J_COFANO, J_CODA):
        for i in range(N_SOPRA - 1):
            out.append(([Z[j][i], Z[j + 1][i], Z[j + 1][i + 1], Z[j][i + 1]], ("sopra", j, i)))
    labbro, sez = [C[J_CODA + 1 + i][-1] for i in range(N_SOPRA)], Z[J_CODA]                 # coda: la fine del lunotto fino al bordo di sotto
    R = [labbro, [tuple((a + b) / 2 for a, b in zip(p, q))[:2] + ((p[2] + q[2]) / 2 + 0.004 * (1 - (i - 10) ** 2 / 100),) for i, (p, q) in enumerate(zip(sez, labbro))], sez]
    R[1][0] = labbro[0]
    for r, (p, q) in enumerate(zip(R, R[1:])):
        for i in range(N_SOPRA - 1):
            out.append(([q[i + 1], q[i], p[i], p[i + 1]], ("coda", r, i)))
    return out
