"""La superficie dell'Astona Martina Vantaggiu, dalle misure di astona_vantaggiu_disegno.json (solo numpy, senza Blender).

`facce()` dà la metà sinistra della carrozzeria. Una colonna per posizione attorno all'auto, dal centro del muso al centro
della coda (vedi lamina.py):
- fascia bassa, dal fondo alla linea "alta" (bordo davanti del cofano, orlo del faro, spalla del parafango e dell'anca, infine
  il labbro dello spoiler): una lamina sola;
- sopra, una sezione a y costante fino alla mezzeria: mensola, cresta del parafango (poi cintura dei vetri), fianco dei vetri,
  bordo delle porte, montante o costola del tetto, tetto. Sul cofano i punti 5 e 6 sono le due righe della V;
- la punta del cofano e la coda oltre il lunotto sono due toppe.
"""
import json
import math
import os
import sys

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
from lamina import Giro, lamina_in_giro, misto, morbida, tab  # noqa: E402

with open(os.path.join(QUI, "astona_vantaggiu_disegno.json"), encoding="utf-8") as _f:
    D = json.load(_f)
L = {k: [tuple(p) for p in v] for k, v in D["linee"].items()}
GIRO = Giro(1.45, 1.50)
FIDO = 1.5e-3                                # quanto la superficie può scostarsi dai punti letti
S = lambda x, y: GIRO.da((x, y))[0]


def _punti():
    out = []
    metti = lambda pts, l=1.0: out.extend((np.array(q, float), l * FIDO) for q in pts)
    q = D["porte"]
    for k in ("davanti", "mezzo", "dietro"):
        metti([(x, q[k][0], z) for x, z in zip(q[k][1:], q["quote"])])
    for a, b, ys in (("davanti", "mezzo", (-0.35,)), ("mezzo", "dietro", (0.28,))):
        for y in ys:
            t = (y - q[a][0]) / (q[b][0] - q[a][0])
            metti([(x0 + (x1 - x0) * t, y, z) for x0, x1, z in zip(q[a][1:], q[b][1:], q["quote"])], 2)
    for k in ("cofano_muso", "muso_faro", "alta", "labbro", "faro_giu", "faro_su", "fanale_su", "fanale_giu", "pannello", "coda_su", "cresta_paraurti", "spoiler_giu"):
        metti(L[k])
    for k in ("muso", "angolo", "coda", "angolo_coda"):      # pianta del paraurti, rientrata quota per quota
        m = D[k]
        for z, r in zip(m["quote"], m["rientro"]):
            for x, y in m["pianta"]:
                n = math.hypot(x, abs(y) - 1.45)
                metti([(x - r * x / n, y - math.copysign(r * (abs(y) - 1.45) / n, y), z)])
    metti(D["punti"], 1.5)
    metti([(0, y, z) for y, z in D["profilo_muso"] + D["profilo_coda"]])
    return out


_LAMINA = lamina_in_giro(GIRO, _punti())


def fianco(s, z):
    """Punto (x, y, z) della fascia bassa."""
    x, y = GIRO.a_xy(s, float(_LAMINA((s, z * 1.3))[0]))
    return x, y, z


def x_fianco(y, z):
    """Mezza larghezza a (y, z) sul fianco, sotto la linea alta."""
    s = S(0.89, y)
    for _ in range(12):
        s = S(fianco(s, z)[0], y)
    return fianco(s, z)[0]


# ---- le righe della fascia bassa -----------------------------------------------------------------------------
_riga = lambda pts: morbida([(S(x, y), z) for x, y, z in pts])
_alta = _riga(L["cofano_muso"][:-1] + L["muso_faro"] + L["faro_su"][1:7] + L["alta"] + L["labbro"][1:])
RIGHE = [_riga([(0, -2.13, 0.165), (0.45, -2.06, 0.160), (0.70, -1.89, 0.152), (0.83, -1.70, 0.146), (0.90, -1.45, 0.134), (0.90, -0.92, 0.115), (0.89, -0.70, 0.120), (0.89, -0.4, 0.127),
                (0.89, 0.55, 0.127), (0.90, 0.95, 0.130), (0.90, 1.50, 0.188), (0.85, 1.69, 0.208), (0.78, 1.84, 0.222), (0.55, 2.0, 0.232), (0, 2.06, 0.245)]),
         _riga([(0, -2.145, 0.189), (0.45, -2.075, 0.186), (0.75, -1.85, 0.180), (0.90, -1.45, 0.200), (0.91, 0, 0.200), (0.91, 0.95, 0.205), (0.88, 1.60, 0.275), (0.60, 2.08, 0.290), (0, 2.10, 0.295)]),
         _riga([(0, -2.16, 0.300), (0.45, -2.06, 0.300), (0.80, -1.78, 0.290), (0.90, -1.45, 0.285), (0.885, 0, 0.285), (0.89, 0.95, 0.290), (0.89, 1.60, 0.345), (0.60, 2.12, 0.350), (0, 2.15, 0.350)]),
         _riga([(0, -2.165, 0.395), (0.45, -2.07, 0.395), (0.80, -1.78, 0.385), (0.92, -1.45, 0.390), (0.885, 0, 0.400), (0.91, 0.95, 0.400), (0.90, 1.55, 0.440), (0.60, 2.13, 0.450), (0, 2.18, 0.450)]),
         _riga([(0, -2.158, 0.470)] + L["paraurti_su"] + [(0.93, -1.40, 0.475), (0.895, 0, 0.520), (0.92, 0.95, 0.530), (0.90, 1.55, 0.560), (0.60, 2.14, 0.560), (0, 2.205, 0.560)]),
         _riga([(0, -2.15, 0.530), (0.45, -2.06, 0.540), (0.70, -1.89, 0.535), (0.85, -1.66, 0.545), (0.93, -1.30, 0.590), (0.905, 0, 0.620), (0.93, 1.10, 0.635), (0.915, 1.45, 0.640)] + L["cresta_paraurti"][::-1]),
         _riga([(0, -2.135, 0.565), (0.40, -2.06, 0.566), (0.47, -2.035, 0.572), (0.60, -1.94, 0.578), (0.74, -1.82, 0.600), (0.83, -1.68, 0.635), (0.92, -1.30, 0.685), (0.92, -1.0, 0.672), (0.915, 0, 0.699), (0.93, 0.95, 0.729), (0.93, 1.25, 0.720),
                (0.915, 1.505, 0.695)] + L["fanale_giu"][5:1:-1] + L["pannello"][::-1]),
         _riga([(0, -2.13, 0.583), (0.33, -2.08, 0.578), (0.47, -2.035, 0.592), (0.55, -1.94, 0.630), (0.64, -1.80, 0.655), (0.78, -1.70, 0.672), (0.89, -1.30, 0.720), (0.89, -1.0, 0.727), (0.89, 0, 0.772), (0.895, 1.05, 0.796),
                (0.86, 1.55, 0.795), (0.78, 1.80, 0.795), (0.742, 1.905, 0.790)] + L["fanale_su"][4::-1] + L["spoiler_giu"][1::-1])]
FRAZIONI = (0.5, 1.0)                        # le righe fra l'ultima e la linea alta


def colonna(s):
    """I punti della fascia bassa a s, dal fondo alla linea alta."""
    zp, za = RIGHE[-1](s), _alta(s)
    return [fianco(s, r(s)) for r in RIGHE] + [fianco(s, zp + (za - zp) * f) for f in FRAZIONI]


# ---- sopra la linea alta -------------------------------------------------------------------------------------
N_SOPRA = 10                                 # punti di una sezione, compresi i due estremi
_n = D["n_cofano"]
centro, _dietro = morbida(D["mezzeria"][:_n]), morbida(D["mezzeria"][_n:])
_mez = tab(D["mezzeria"])
z_centro = lambda y: centro(y) if y < -0.705 else _dietro(y) if y > -0.69 else float(np.interp(y, *_mez))
_c = lambda pts, k: morbida([(p[1], p[k]) for p in pts])
_ex, _ez = (_c(L["cresta"] + L["cintura"][1:], k) for k in (0, 2))      # cresta del parafango, poi cintura dei vetri, poi spalla della coda
_gx, _gz = (_c(L["gronda"], k) for k in (0, 2))
_wx, _wz = (_c(L["cofano"] + L["parabrezza"] + L["costola"][1:] + L["lunotto"][1:] + L["baule"][1:], k) for k in (0, 2))
_vx, _vz = (_c(L["v"], k) for k in (0, 2))
_ux, _uz = (_c(L["v2"], k) for k in (0, 2))
_fra = lambda p, q, t, su=0.0: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t + su * 4 * t * (1 - t))


def sezione(a):
    """Punti (x, z) dal punto `a` della linea alta alla mezzeria, alla sua y."""
    xa, y, za = a
    a, zc = (xa, za), z_centro(y)
    w, e = (_wx(y), _wz(y)), (_ex(y), _ez(y))
    if y < -0.62:
        v, u = (_vx(y), _vz(y)), (_ux(y), _uz(y))
        if y < -2.075:                       # punta del cofano: la linea alta è il bordo del cofano
            out = [_fra(a, u, t, 0.002) for t in (0, 0.13, 0.26, 0.39, 0.66)]
        else:
            out = [a, _fra(a, e, 0.5, 0.004 + 0.008 * misto(0, 1, y, -1.9, -1.5)), e, w, _fra(w, u, 0.5, 0.004)]
        cofano = out + [u, v, (v[0] * 0.66, zc - (zc - v[1]) * 0.40), (v[0] * 0.33, zc - (zc - v[1]) * 0.08), (0.0, zc)]
        if y < -0.80:
            return cofano
    m = _fra(a, e, 0.5, 0.005)
    if y < -0.465:
        g = _fra(e, w, 0.55)
    elif y < 0.80:
        g = (_gx(y), _gz(y))
    else:                                    # montante dietro, che sfuma nella mensola della coda
        alto = max(0.0, min(1.0, (w[1] - e[1]) / 0.22))
        q = _fra(e, w, 0.62)
        q = (q[0] + 0.016 * alto, q[1] + 0.010 * alto)
        k = misto(0, 1, y, 0.80, 1.10)
        g = (_gx(y), _gz(y))
        g = (g[0] + (q[0] - g[0]) * k, g[1] + (q[1] - g[1]) * k)
    alto = max(0.0, min(1.0, (g[1] - e[1]) / 0.30))
    p1, p2 = ((e[0] + (g[0] - e[0]) * t + b * alto, e[1] + (g[1] - e[1]) * t) for t, b in ((0.33, 0.016), (0.67, 0.017)))
    tetto = lambda x: w[1] + (zc - w[1]) * (1 - (x / w[0]) ** 2.3)
    x5, x6 = w[0] * 0.70, w[0] * 0.36
    cabina = [a, m, e, p1, p2, g, w, (x5, tetto(x5)), (x6, tetto(x6)), (0.0, zc)]
    if y >= -0.62:
        return cabina
    k = misto(0, 1, y, -0.80, -0.64)
    return [_fra(b, c, k) for b, c in zip(cofano, cabina)]


# ---- la griglia ----------------------------------------------------------------------------------------------
X_MUSO = (0.0, 0.05, 0.10, 0.145, 0.19, 0.225, 0.26, 0.285, 0.302, 0.315)   # punti del bordo davanti del cofano
FARO = ((0.365, -2.070), (0.430, -2.040), (0.436, -1.985), (0.460, -1.900), (0.500, -1.800), (0.560, -1.725), (0.650, -1.685), (0.730, -1.668))
Y_FIANCO = (-1.60, -1.52, -1.44, -1.35, -1.25, -1.16, -1.07, -0.98, -0.90, -0.82, -0.76, -0.70, -0.64, -0.56, -0.51, -0.47, -0.42, -0.35, -0.27, -0.18, -0.09, 0.0, 0.10,
            0.20, 0.32, 0.46, 0.60, 0.74, 0.88, 0.98, 1.06, 1.12, 1.18, 1.25, 1.33, 1.42, 1.51, 1.60, 1.68, 1.745, 1.80, 1.855, 1.90)
CODA_X = (0.722, 0.705, 0.680, 0.645, 0.600, 0.550, 0.500, 0.350, 0.180, 0.0)
Y_CODA = 1.94


def colonne():
    xs, ys = tab([(x, y) for x, y, _ in L["cofano_muso"]])
    fila = lambda pts, x: float(np.interp(x, *tab([(p[0], p[1]) for p in pts])))
    muso = [S(x, float(np.interp(x, xs, ys))) for x in X_MUSO] + [S(x, y) for x, y in FARO]
    lato = [S(fila([(y_, x_, 0) for x_, y_, _ in L["alta"]], y), y) for y in Y_FIANCO + (Y_CODA,)]
    return muso + lato + [S(x, fila(L["labbro"], x)) for x in CODA_X]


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
        Z.append([a] + [(x, a[1], z) for x, z in sezione(a)[1:]] if J_COFANO <= j <= J_CODA else None)
    return C, Z


def x_di(y, z):
    """Mezza larghezza a (y, z) su tutto il fianco, vetri compresi."""
    za = _alta(S(0.84, y))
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
    bordo = [C[J_COFANO - i][-1] for i in range(N_SOPRA)]                                    # punta del cofano
    labbro, sez = [C[J_CODA + 1 + i][-1] for i in range(N_SOPRA)], Z[J_CODA]                 # coda: conca e labbro dello spoiler
    via = lambda t, su: [tuple(a + (b - a) * t for a, b in zip(p, q))[:2] + (p[2] + (q[2] - p[2]) * t + su(i / 9),) for i, (p, q) in enumerate(zip(sez, labbro))]
    conca, ciglio = via(0.52, lambda u: -0.0005 - 0.003 * u), via(0.90, lambda u: 0.002 + 0.0065 * u)
    conca[0] = ciglio[0] = labbro[0]
    for nome, giro, R in (("muso", 1, [bordo, Z[J_COFANO]]), ("coda", -1, [labbro, ciglio, conca, sez])):
        for r, (p, q) in enumerate(zip(R, R[1:])):
            for i in range(N_SOPRA - 1):
                out.append(([p[i + 1], p[i], q[i], q[i + 1]][::giro], (nome, r, i)))
    return out
