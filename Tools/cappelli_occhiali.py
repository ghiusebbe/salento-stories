# Cappelli e occhiali di Uccio, costruiti sulla misura della sua testa e legati all'osso della testa: si mettono con qualsiasi vestito.
# Uso: blender -b --python Tools/cappelli_occhiali.py -- <cartella coi capi> [--fuori <cartella>] [--solo id,id]
#   Legge uccio_su_maglietta.fbx (testa e scheletro) e scrive uccio_cappello_*.fbx, uccio_occhiali_*.fbx e uccio_accessori_tex/<id>_color.png.
# Coordinate di lavoro in metri, posa a T: x lato, y alto, z davanti (gli occhi sono a y 1,70 e z 0,11).
# Un cappello nuovo: una funzione che restituisce facce con le loro coordinate nell'immagine, piu' la pittura, e una riga in ACCESSORI.
import math, os, sys
import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F

arg = sys.argv[sys.argv.index("--") + 1:]; DA = os.path.abspath(arg[0])
FUORI = os.path.abspath(arg[arg.index("--fuori") + 1]) if "--fuori" in arg else DA
LATO = 512; rng = np.random.default_rng(11)
c = F.Corpo(os.path.join(DA, "uccio_su_maglietta.fbx")); _v = c.posa(); _t = c.t[[("head" in c.mat[k]) for k in c.m]]; TRI = _v[_t]


def raggio(o, d):
    """Dove esce dalla testa una semiretta che parte da dentro (0 se non la tocca)."""
    a, e1, e2 = TRI[:, 0], TRI[:, 1] - TRI[:, 0], TRI[:, 2] - TRI[:, 0]; h = np.cross(d, e2); det = (e1 * h).sum(1); ok = abs(det) > 1e-12; f = 1 / np.where(ok, det, 1)
    s = o - a; u = f * (s * h).sum(1); q = np.cross(s, e1); w = f * (d * q).sum(1); t = f * (e2 * q).sum(1); t = t[ok & (u >= -1e-6) & (w >= -1e-6) & (u + w <= 1 + 1e-6) & (t > 0)]
    return t.max() if len(t) else 0.


class Forma:
    def __init__(self): self.v, self.f, self.uv = [], [], []
    def griglia(self, P, U, chiusa=False):
        """P[righe, colonne, 3] e le sue coordinate U[righe, colonne, 2]; chiusa: l'ultima colonna tocca la prima (U ha una colonna in piu')."""
        r, k = P.shape[:2]; b = len(self.v); self.v += list(P.reshape(-1, 3)); n = k if chiusa else k - 1
        for i in range(r - 1):
            for j in range(n):
                j2 = (j + 1) % k; self.f.append((b + i * k + j, b + i * k + j2, b + (i + 1) * k + j2, b + (i + 1) * k + j))
                self.uv.append((U[i, j], U[i, j + 1], U[i + 1, j + 1], U[i + 1, j]))
    def tubo(self, linea, su, a, b, uv, giro=False):
        """Un'asticella a sezione rettangolare: a di lato, b in altezza (possono cambiare lungo la linea)."""
        L = np.asarray(linea, float); n = len(L); T = np.gradient(L, axis=0) if not giro else np.roll(L, -1, 0) - np.roll(L, 1, 0); T /= np.linalg.norm(T, axis=1)[:, None]
        su = np.broadcast_to(np.asarray(su, float), L.shape); N = np.cross(T, su); N /= np.linalg.norm(N, axis=1)[:, None]; B = np.cross(N, T)
        a, b = np.broadcast_to(a, n)[:, None], np.broadcast_to(b, n)[:, None]
        P = np.stack([L + N * a + B * b, L - N * a + B * b, L - N * a - B * b, L + N * a - B * b], 1)
        if giro: P = np.concatenate([P, P[:1]])
        self.griglia(P, np.broadcast_to(np.asarray(uv, float), (len(P), 5, 2)), True)
        if not giro:
            for q, s in ((P[0], 1), (P[-1], -1)):
                k = len(self.v); self.v += list(q); self.f.append(tuple(range(k, k + 4))[::s]); self.uv.append([np.asarray(uv, float)] * 4)


# ---- pittura: stoffa vera (trama e grana), cuciture con i punti
def tela(colore, trama=.035, grana=.05, lato=LATO):
    yy, xx = np.mgrid[0:lato, 0:lato]; g = rng.normal(0, 1, (lato, lato)); k = g.copy()
    for a in (0, 1):
        for _ in range(3): k = (np.roll(k, 1, a) + k + np.roll(k, -1, a)) / 3
    m = 1 + trama * (np.sin(xx * 2.1) + np.sin(yy * 2.1)) / 2 + grana * k / k.std() * .5 + .02 * g
    return np.asarray(colore)[None, None] * m[..., None]


def linea(im, dist, largo, colore, forza=1., tratto=None, lungo=None):
    k = np.clip(1 - (np.abs(dist) - largo / 2), 0, 1) * forza
    if tratto: k = k * ((lungo % tratto) < tratto * .6)
    im[:] = im * (1 - k[..., None]) + np.asarray(colore) * k[..., None]


YY, XX = np.mgrid[0:LATO, 0:LATO] + .5
CUP = (256., 190., 176.)                                       # la calotta nell'immagine: centro e raggio (dal bottone all'orlo)
RC, AC = np.hypot(XX - CUP[0], YY - CUP[1]), np.arctan2(XX - CUP[0], YY - CUP[1])     # angolo 0 = davanti (in basso)
def uv(x, y): return np.stack([np.asarray(x) / LATO, 1 - np.asarray(y) / LATO], -1)
def uv_cupola(an, k): return uv(CUP[0] + CUP[2] * k * np.sin(an), CUP[1] + CUP[2] * k * np.cos(an))


def orlo(an, davanti, lati, dietro):
    k = (1 + np.cos(an)) / 2; return dietro + (davanti - dietro) * k + (lati - (davanti + dietro) / 2) * np.sin(an) ** 2


Z0 = .018
def calotta(fo, y_orlo, cima, aria, tondo=.62, righe=9, nt=36, piatto=0., avanti=0., sbuffo=0., orlo_dentro=.012):
    """La cupola: sempre fuori dalla testa di almeno `aria`. tondo piccolo = fianchi dritti. Rende l'anello dell'orlo."""
    an = np.arange(nt) / nt * 2 * np.pi; yb = y_orlo(an); O = np.array([0, 1.70, Z0]); R0 = np.zeros(nt)
    for j, a in enumerate(an):
        R0[j] = max(raggio(np.array([0, y, Z0]), np.array([math.sin(a), 0, math.cos(a)])) for y in (yb[j] - .016, yb[j] - .008, yb[j], yb[j] + .012, yb[j] + .024)) + aria      # anche poco sotto: la fronte e' piu' larga dove passa la tesa
    for _ in range(3): R0 = np.maximum(R0, (np.roll(R0, 1) + np.roll(R0, -1)) / 2)
    P = np.zeros((righe + 1, nt, 3)); K = np.zeros(righe + 1)
    for i in range(righe):
        f = i / righe * math.pi / 2; r = R0 * max(math.cos(f), .02) ** tondo * (1 + sbuffo * math.sin(2 * f)); y = yb + (cima - yb) * math.sin(f) ** (1 - piatto)
        P[i] = np.stack([r * np.sin(an), y, Z0 + avanti * math.sin(f) + r * np.cos(an)], 1); K[i] = 1 - i / righe
    P[righe] = (0, cima, Z0 + avanti)
    for i in range(1, righe + 1):                              # mai dentro i capelli
        for j in range(nt):
            d = P[i, j] - O; l = np.linalg.norm(d); d = d / l; m = raggio(O, d) + aria * .7
            if l < m: P[i, j] = O + d * m
    P[righe] = P[righe, np.argmax(P[righe, :, 1])]
    U = np.stack([uv_cupola(np.append(an, 2 * np.pi), k) for k in K]); fo.griglia(P, U, True)
    dentro = P[0].copy(); dentro[:, 0] *= .93; dentro[:, 2] = Z0 + (dentro[:, 2] - Z0) * .93; dentro[:, 1] += orlo_dentro     # il risvolto dentro
    fo.griglia(np.stack([dentro, P[0]]), np.stack([uv_cupola(np.append(an, 2 * np.pi), .97)] * 2), True)
    fo.griglia((P[2::-1] - [0, 0, Z0]) * [.985, 1, .985] + [0, 0, Z0], U[2::-1], True)      # il rovescio, per chi guarda da sotto
    return an, P[0], R0


def falda(fo, an, P, avanza, cade, uvf, spessore=.0022, alza=0., righe=4):
    """Visiera o tesa: parte dall'anello P e va in fuori di avanza(an), scendendo di cade(an, x, k)."""
    chiusa = len(an) > 30; d = np.stack([np.sin(an), np.zeros_like(an), np.cos(an)], 1); S = []
    for i in range(righe + 1):
        k = i / righe; q = P + d * (avanza(an) * k)[:, None]; q[:, 1] += -cade(an, q[:, 0], k) + alza; S.append(q)
    S = np.stack(S); G = S.copy(); G[..., 1] -= spessore; U = np.stack([uvf(np.append(an, an[0] + 2 * np.pi) if chiusa else an, i / righe) for i in range(righe + 1)])
    fo.griglia(S[::-1], U[::-1], chiusa); fo.griglia(G, U, chiusa); fo.griglia(np.stack([G[-1], S[-1]]), np.stack([U[-1], U[-1]]), chiusa)
    if not chiusa:
        for j, s in ((0, 1), (-1, -1)): B = np.stack([S[:, j], G[:, j]], 1); Ub = np.stack([U[:, j], U[:, j]], 1); fo.griglia(B if s > 0 else B[:, ::-1], Ub)


def cuci_spicchi(im, colore, n=6, scuro=.72):
    for k in range(n):
        a = AC - (k + .5) * 2 * np.pi / n if n == 6 else AC - k * 2 * np.pi / n; a = np.angle(np.exp(1j * a)); d = RC * np.sin(a); dentro = (np.cos(a) > 0) & (RC < CUP[2] * .985)
        for s, l, c_, t in ((0, 2.2, np.asarray(colore) * scuro * .8, None), (5, 1.5, np.asarray(colore) * 1.18 + .02, 7), (-5, 1.5, np.asarray(colore) * 1.18 + .02, 7)):
            linea(im, np.where(dentro, d - s, 99), l, c_, .8, t, RC)


# ---- i cappelli
def visiera(colore, falda_col=None, toppa=None, indietro=False):
    global TRI
    if indietro: TRI = TRI * [-1, 1, -1] + [0, 0, 2 * Z0]      # si costruisce sulla testa girata, poi si rigira tutto
    fo = Forma(); col = np.asarray(colore); fc = np.asarray(falda_col if falda_col is not None else colore)
    an, P, R = calotta(fo, lambda a: orlo(a, 1.702, 1.722, 1.741) if indietro else orlo(a, 1.744, 1.721, 1.694), 1.830, .0065, tondo=.60, avanti=.004)
    av = np.linspace(-1.12, 1.12, 17); Pv = np.stack([np.interp(av % (2 * np.pi), np.append(an, 2 * np.pi), np.append(P[:, k], P[0, k])) for k in range(3)], 1)
    uvf = lambda a, k: uv(256 + 190 * np.asarray(a) / 1.12 * (1 - .12 * (1 - k)), np.full(len(np.atleast_1d(a)), 392 + 104 * k))
    falda(fo, av, Pv * [.965, 1, .965] + [0, .0035, 0], lambda a: .004 + .076 * np.clip(np.cos(a / 1.12 * np.pi / 2), 0, 1) ** .55, lambda a, x, k: .012 * k + 1.9 * x ** 2 * (.20 + .80 * k), uvf)
    bot = np.stack([[(.0065 * math.cos(t) * s, 1.8325 + h, Z0 + .004 + .0065 * math.sin(t) * s) for t in np.arange(8) / 8 * 2 * np.pi] for s, h in ((1, 0), (.8, .0035), (.02, .0045))])
    fo.griglia(bot[:, ::-1], np.broadcast_to(uv(CUP[0], CUP[1]), (3, 9, 2)), True)
    im = tela(col); cuci_spicchi(im, col)
    for k in range(6):                                         # gli occhielli
        a = k * np.pi / 3; d = np.hypot(XX - CUP[0] - CUP[2] * .50 * np.sin(a), YY - CUP[1] - CUP[2] * .50 * np.cos(a)); linea(im, d - 4.5, 3, col * 1.2 + .02); linea(im, d, 5, col * .25)
    linea(im, RC - CUP[2] * .93, 1.4, col * 1.18 + .02, .8, 7, AC * CUP[2])
    sotto = YY > 380; im[sotto] = (tela(fc))[sotto]
    for k in range(1, 7): linea(im, np.where(sotto, YY - 394 - k * 16, 99), 1.4, fc * 1.2 + .02, .75, 7, XX)
    if toppa: toppa(im, col)
    if indietro: fo.v = [np.array([-p[0], p[1], 2 * Z0 - p[2]]) for p in fo.v]; TRI = TRI * [-1, 1, -1] + [0, 0, 2 * Z0]
    return fo, im


def toppa_sole(im, col):
    """Toppa ricamata: un sole basso sul mare, niente scritte."""
    x0, y0 = CUP[0], CUP[1] + CUP[2] * .67; X, Y = XX - x0, YY - y0; d = np.maximum(np.abs(X) / 40, np.abs(Y) / 27); k = np.clip((1 - np.hypot(np.maximum(np.abs(X) - 32, 0), np.maximum(np.abs(Y) - 19, 0)) / 8) * 8, 0, 1)
    filo = 1 + .10 * np.sin((X + Y) * 2.4); c_ = np.where((Y < 4)[..., None], (.86, .80, .66), (.10, .25, .40)); c_ = np.where(((np.hypot(X, Y - 4) < 15) & (Y < 4))[..., None], (.85, .36, .16), c_)
    c_ = np.where((np.abs((Y - 11 - 1.5 * np.sin(X * .35))) < 1.3)[..., None], (.80, .78, .70), c_); c_ = np.where((d > .9)[..., None], (.86, .80, .66), c_)
    im[:] = im * (1 - k[..., None]) + c_ * filo[..., None] * k[..., None]


def pescatore(colore, cucito=None):
    fo = Forma(); col = np.asarray(colore)
    an, P, R = calotta(fo, lambda a: orlo(a, 1.749, 1.729, 1.710), 1.828, .009, tondo=.26, piatto=.1)
    falda(fo, an, P, lambda a: np.full(len(a), .040), lambda a, x, k: .036 * k ** .9, lambda a, k: uv(256 + 252 * (np.asarray(a) / np.pi - 1), np.full(len(a), 384 + 116 * k)), righe=3)
    im = tela(col, .05); f = np.asarray(cucito if cucito is not None else col * 1.2 + .02); linea(im, RC - CUP[2] * .60, 2.4, col * .6, .8); linea(im, RC - CUP[2] * .64, 1.6, f, .8, 7, AC * 120)
    sotto = YY > 378; im[sotto] = tela(col, .05)[sotto]
    for k in range(5): linea(im, np.where(sotto, YY - 398 - k * 22, 99), 1.6, f, .8, 7, XX)
    return fo, im


def berretta(colore, risvolto=None):
    fo = Forma(); col = np.asarray(colore); rc = np.asarray(risvolto if risvolto is not None else col * .94)
    an, P, R = calotta(fo, lambda a: orlo(a, 1.748, 1.716, 1.690), 1.841, .008, tondo=.66, avanti=-.014, sbuffo=.035)
    d = np.stack([np.sin(an), 0 * an, np.cos(an)], 1); G = [P - d * .002 + [0, .004, 0], P + d * .0035 - [0, .004, 0], P + d * .0075 + [0, .006, 0], P + d * .0075 + [0, .030, 0], P + d * .003 + [0, .037, 0], P - d * .006 + [0, .034, 0]]
    U = [uv(256 + 252 * (np.append(an, 2 * np.pi) / np.pi - 1), np.full(len(an) + 1, y)) for y in (500, 494, 470, 410, 388, 384)]; fo.griglia(np.stack(G), np.stack(U), True)
    coste = .5 + .5 * np.cos(AC * 64); im = col[None, None] * (.66 + .40 * coste ** .7 + .05 * np.sin(RC * 1.15))[..., None]; im *= (1 + .03 * rng.normal(0, 1, (LATO, LATO)))[..., None]
    c2 = .5 + .5 * np.cos(XX / 252 * np.pi * 64); s = YY > 380; im[s] = (rc[None, None] * (.66 + .40 * c2 ** .7 + .05 * np.sin(YY * 1.15))[..., None])[s]
    return fo, im


def coppola(chiaro, scuro):
    fo = Forma(); chiaro, scuro = np.asarray(chiaro), np.asarray(scuro)
    an, P, R = calotta(fo, lambda a: orlo(a, 1.748, 1.724, 1.700), 1.822, .010, tondo=.40, piatto=-.25, avanti=.016, sbuffo=.05)
    av = np.linspace(-1.05, 1.05, 15); Pv = np.stack([np.interp(av % (2 * np.pi), np.append(an, 2 * np.pi), np.append(P[:, k], P[0, k])) for k in range(3)], 1)
    falda(fo, av, Pv * [.965, 1, .965] + [0, .004, 0], lambda a: .004 + .044 * np.clip(np.cos(a / 1.05 * np.pi / 2), 0, 1) ** .6, lambda a, x, k: .015 * k + 1.5 * x ** 2 * (.4 + .6 * k), lambda a, k: uv(256 + 190 * np.asarray(a) / 1.05, np.full(len(a), 396 + 96 * k)), spessore=.004)
    sp = ((XX + YY) // 5 + (np.abs((XX - 256) // 5 - 200) % 2)).astype(int) % 2; spina = np.abs(((YY + np.where((XX // 9) % 2 == 0, XX, -XX)) % 7) - 3.5) / 3.5      # spina di pesce
    im = (scuro + (chiaro - scuro) * np.clip(spina * 1.3 - .15, 0, 1)[..., None]) * (1 + .05 * rng.normal(0, 1, (LATO, LATO)))[..., None]
    return fo, im


def paglia(nastro):
    fo = Forma(); an, P, R = calotta(fo, lambda a: orlo(a, 1.749, 1.731, 1.713), 1.840, .008, tondo=.22, piatto=.05)
    falda(fo, an, P, lambda a: .058 + .006 * np.cos(a) ** 2, lambda a, x, k: .010 * k - .9 * np.maximum(np.abs(x) - .085, 0) ** 1.5 * k + .008 * k * np.cos(a), lambda a, k: uv(256 + 252 * (np.asarray(a) / np.pi - 1), np.full(len(a), 384 + 116 * k)), righe=4)
    d = np.stack([np.sin(an), 0 * an, np.cos(an)], 1); N = [P + d * .0015 + [0, .001, 0], P + d * .0028 + [0, .003, 0], P + d * .0022 + [0, .026, 0], P - d * .004 + [0, .029, 0]]
    fo.griglia(np.stack(N), np.broadcast_to(uv(20, 20), (4, len(an) + 1, 2)), True)
    intreccio = lambda u, w: .80 + .22 * np.abs(np.sin(u)) * np.where((np.floor(u / np.pi) + np.floor(w / np.pi)) % 2 == 0, 1, .72); c_ = np.array((.80, .69, .46))
    im = c_ * np.where(YY > 378, intreccio(XX * .62, YY * .62), intreccio(AC * 60, RC * .62))[..., None] * (1 + .05 * rng.normal(0, 1, (LATO, LATO)))[..., None]
    im[:44, :44] = np.asarray(nastro) * (1 + .06 * np.sin(XX[:44, :44] * 2.2))[..., None]; return fo, im


# ---- gli occhiali
def occhiali(stile, montatura, lente, doppia=False, grosso=.0026, z0=.130, y0=1.6985, dx=.0335, giro=3.2):
    """stile(a) -> (mezza larghezza, mezza altezza) del punto ad angolo a. La lente e' scura e piena, con il riflesso del cielo dipinto."""
    fo = Forma(); MON, LEN = uv(40, 40), None; n = 28; a = np.arange(n) / n * 2 * np.pi; piega = lambda x: z0 - giro * x ** 2
    for s in (1, -1):
        e = np.array([stile(t) for t in a]); x, y = s * (dx + e[:, 0]), y0 + e[:, 1]; B = np.stack([x, y, piega(x)], 1)
        fo.tubo(B, (0, 0, 1), grosso / 2 * 1.15, grosso / 2, MON, True)
        C = np.array([s * dx, y0, piega(dx) + .0012]); u = np.stack([128 + 230 * (e[:, 0]) / .06, 330 - 230 * e[:, 1] / .06], 1); uu = uv(u[:, 0], u[:, 1]); cu = uv(128, 330)
        for j in range(n):
            k = len(fo.v); q = (j + 1) % n; fo.v += [C, B[j] + [0, 0, .0004], B[q] + [0, 0, .0004]]; giu = s > 0; fo.f.append((k, k + 1, k + 2) if giu else (k, k + 2, k + 1)); fo.uv.append([cu, uu[j], uu[q]] if giu else [cu, uu[q], uu[j]])
            k = len(fo.v); fo.v += [C - [0, 0, .002], B[j] - [0, 0, .0006], B[q] - [0, 0, .0006]]; fo.f.append((k, k + 2, k + 1) if giu else (k, k + 1, k + 2)); fo.uv.append([uv(300, 40)] * 3)
        i = np.argmax(s * x - 3 * abs(e[:, 1] - .012)); H = B[i]                                     # la cerniera e l'asta fino all'orecchio
        lato = lambda y, z: max(raggio(np.array([0, y, z + q]), np.array([s, 0, 0.])) for q in (-.004, 0, .004)) + .0022
        L = [H, H + [s * .004, .0005, -.004]] + [[s * max(lato(y, z), abs(H[0]) * (z - .03) / (H[2] - .03) + .004 if z > .03 else 0), y, z] for y, z in ((1.7035, .085), (1.7015, .060), (1.6985, .038), (1.6955, .022))] + [[s * .078, 1.688, .006], [s * .074, 1.676, -.004]]
        fo.tubo(L, (0, 1, 0), .0013, np.array([1, 1, .95, .9, .8, .8, .8, .6]) * grosso, MON)
    w = dx - min(stile(t)[0] for t in np.linspace(0, 2 * np.pi, 200)) * -1                          # il ponte sul naso
    for h in ((.0065, .0155) if doppia else (.007,)): X = np.linspace(-(w + .0012), w + .0012, 7); fo.tubo(np.stack([X, y0 + h + .003 * (1 - (X / w) ** 2) * (0 if doppia and h > .01 else 1), piega(X) + .0005], 1), (0, 1, 0), grosso / 2, grosso / 2, MON)
    mo, le = np.asarray(montatura), np.asarray(lente); im = np.ones((LATO, LATO, 3)) * mo; im *= (1 + .08 * np.sin(XX * .2 + 3 * np.sin(YY * .05)))[..., None]; im[20:60, 280:320] = .02
    z = YY > 200; g = np.clip((YY - 262) / 140, 0, 1); q = le * (.55 + .9 * g)[..., None]; r1 = np.clip(1 - np.abs((XX - 128) + .55 * (YY - 330) + 34) / 15, 0, 1) * .5 + np.clip(1 - np.abs((XX - 128) + .55 * (YY - 330) + 8) / 4, 0, 1) * .35
    cielo = np.clip(1 - (YY - 262) / 46, 0, 1) * .35; q = q + (np.array((.55, .65, .75)) * (r1 * .55 + cielo * .5)[..., None]); im[z] = q[z]; return fo, im


def sagoma(l, su, giu, n=2.6, storta=0., cade=0., goccia=0.):
    def f(a):
        cx, sy = math.cos(a), math.sin(a); x = l * math.copysign(abs(cx) ** (2 / n), cx); y = math.copysign(abs(sy) ** (2 / n), sy); h = su if y > 0 else giu
        if y < 0: x = x * (1 + goccia * y) - .25 * goccia * l * y * (1 - abs(x) / l)
        return x, y * h * (1 + storta * x / l) + cade * x
    return f


ACCESSORI = {
    "uccio_cappello_visiera": lambda: visiera((.09, .13, .22), toppa=toppa_sole), "uccio_cappello_visiera_indietro": lambda: visiera((.55, .12, .10), indietro=True),
    "uccio_cappello_pescatore": lambda: pescatore((.62, .55, .40)), "uccio_cappello_berretta": lambda: berretta((.13, .135, .14)),
    "uccio_cappello_coppola": lambda: coppola((.44, .40, .34), (.16, .14, .12)), "uccio_cappello_paglia": lambda: paglia((.10, .09, .09)),
    "uccio_occhiali_goccia": lambda: occhiali(sagoma(.0285, .0185, .0265, 2.3, 0, 0, .14), (.62, .50, .26), (.055, .065, .05), doppia=True, grosso=.0016),
    "uccio_occhiali_squadrati": lambda: occhiali(sagoma(.0265, .0195, .0200, 3.4, .12, .05), (.025, .025, .028), (.035, .035, .04), grosso=.0050),
    "uccio_occhiali_tondi": lambda: occhiali(sagoma(.0228, .0228, .0228, 2.0), (.16, .15, .14), (.05, .045, .04), grosso=.0018),
    "uccio_occhiali_sport": lambda: occhiali(sagoma(.0320, .0145, .0190, 2.5, .10, .10), (.03, .03, .035), (.06, .10, .20), grosso=.0030, dx=.0345, giro=5.0),
}


def main():
    solo = arg[arg.index("--solo") + 1].split(",") if "--solo" in arg else list(ACCESSORI); tex = os.path.join(FUORI, "uccio_accessori_tex"); os.makedirs(tex, exist_ok=True)
    for id in solo:
        bpy.ops.wm.read_factory_settings(use_empty=True); fo, im = ACCESSORI[id]()
        bpy.ops.import_scene.fbx(filepath=os.path.join(DA, "uccio_su_maglietta.fbx"), use_anim=False)
        a = next(o for o in bpy.data.objects if o.type == "ARMATURE"); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o is not a]
        a.name = a.data.name = "Armature"; file = os.path.join(tex, id + "_color.png"); img = bpy.data.images.new(id, LATO, LATO)
        px = np.ones((LATO, LATO, 4), np.float32); px[..., :3] = np.clip(im, 0, 1)[::-1]; img.pixels.foreach_set(px.ravel()); img.filepath_raw = file; img.file_format = "PNG"; img.save()
        me = bpy.data.meshes.new(id); me.from_pydata([(-p[0], p[2], p[1]) for p in fo.v], [], fo.f); o = bpy.data.objects.new(id, me); bpy.context.collection.objects.link(o)
        u = me.uv_layers.new(name="UVMap"); u.data.foreach_set("uv", np.concatenate([np.asarray(q, float).reshape(-1, 2) for q in fo.uv]).ravel()); me.shade_smooth()
        m = bpy.data.materials.new(id + "_body"); m.use_nodes = True; t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(file); m.node_tree.links.new(t.outputs[0], m.node_tree.nodes["Principled BSDF"].inputs[0]); me.materials.append(m)
        import bmesh
        b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=2e-5); bmesh.ops.dissolve_degenerate(b, edges=b.edges, dist=1e-6)
        for e in b.edges: e.smooth = len(e.link_faces) == 2 and e.calc_face_angle(3) < math.radians(50)
        bmesh.ops.triangulate(b, faces=b.faces); b.to_mesh(me); b.free()
        g = o.vertex_groups.new(name="DEF-head"); g.add(list(range(len(me.vertices))), 1, "REPLACE"); o.parent = a; o.modifiers.new("Armature", "ARMATURE").object = a
        bpy.ops.object.select_all(action="DESELECT"); a.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active = a
        bpy.ops.export_scene.fbx(filepath=os.path.join(FUORI, id + ".fbx"), use_selection=True, add_leaf_bones=False, bake_anim=False, path_mode="RELATIVE", embed_textures=False, armature_nodetype="NULL", apply_scale_options="FBX_SCALE_UNITS")
        print("SCRITTO", id, len(me.polygons), "triangoli")


main()
