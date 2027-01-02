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
# Sagome in millimetri, meta' destra, zero fra le pupille: x verso la tempia, y in alto. Misure da montature vere (lente 46-54, ponte 16-20, frontale 140-146).
OCCHI_Y, ORECCHIO = 1.6885, (.0810, 1.6890, .034)              # altezza delle pupille; dove finisce la stanghetta, sopra l'orecchio e sotto i capelli (utente: possono starci sotto)
SAGOME = {
    "squadrati": dict(
        fuori=[(0, 13), (9, 14.5), (20, 19), (40, 21.5), (60, 23), (70.5, 22), (73, 17.5), (72, 8), (69.5, -6), (63, -17.5), (50, -23), (33, -23.5), (19, -19.5), (12, -9), (9, 0), (5, 5), (0, 6)],
        lente=[(14, 8.5), (18, 13.5), (36, 16.5), (57, 17), (65, 13), (64.8, 2), (61.5, -9.8), (51, -17.2), (34, -18.3), (22.5, -15), (16.5, -6)]),
    "tondi": dict(
        fuori=[(0, 9.5), (7, 11), (14.5, 16), (24, 23), (37, 25.5), (50, 23), (59, 17), (68, 16), (71, 13), (69, 8.5), (62.5, 6), (61.5, -3), (57, -14), (48, -22), (36, -25), (23.5, -22), (14.5, -14), (11, -4), (8.5, 2), (4.5, 4.5), (0, 5)],
        lente=[(14.5, 6), (18.5, 14), (26, 19.2), (37, 21), (48, 18.8), (55.5, 12), (57.5, 2), (54.5, -9), (47, -17.5), (36, -20.8), (25.5, -18.2), (17.5, -10.5), (14.2, -2)]),
    "goccia": dict(
        lente=[(10.5, 8), (13.5, 14), (24, 17), (41, 19), (57, 18.5), (65, 12.5), (66.5, 1), (63.5, -12), (55, -23), (42, -28), (28.5, -25.5), (18.5, -17), (12.5, -5)]),
    "sport": dict(
        fuori=[(0, 15), (12, 17), (34, 19), (58, 19), (77, 17.5), (85, 13.5), (85.5, 5), (80, -6), (66, -15.5), (47, -20), (29, -20.5), (16.5, -15.5), (10.5, -6), (6.5, 2.5), (0, 6)],
        lente=[(9.5, 11.5), (20, 14), (38, 15.3), (58, 15), (74, 13), (79, 8), (76.5, -3), (63, -12.5), (46, -17), (30, -17.3), (19, -12.8), (12.5, -3)]),
    "mascherina": dict(                                        # da corsa, una lente sola: sopra[] e sotto[] sono i suoi bordi
        fuori=[(0, 21.5), (30, 23.5), (60, 22), (79, 17.5), (86.5, 14), (87, 6.5), (82, 5.5), (76, 11.5), (58, 16.5), (30, 18), (0, 16)],
        sopra=[(0, 18), (30, 20), (60, 18.5), (80, 12)], sotto=[(0, 3), (6, .5), (11, -6), (17, -14), (27, -20.5), (40, -22), (55, -18.5), (70, -8.5), (80, 5)]),
    "duemila": dict(
        fuori=[(0, 13), (12, 15), (32, 16.5), (56, 16.5), (76, 15.5), (87, 12.5), (88, 5.5), (82, -5), (68, -13.5), (48, -17.5), (29, -17.5), (16.5, -12.5), (10, -3.5), (6, 3.5), (0, 5.5)],
        lente=[(10.5, 9), (20, 11.5), (36, 12.8), (56, 12.8), (73, 11), (80.5, 6), (77, -3), (64, -10.5), (47, -14.2), (30.5, -14), (19.5, -9.8), (13, -1.5)]),
    "misti": dict(                                             # sopra di plastica, sotto di filo
        ciglia=[(10.5, 8), (13, 15.5), (24, 20.5), (44, 22), (64, 21), (72.5, 18.5), (74, 12), (67, 10), (62, 13.5), (44, 15.5), (26, 14.5), (17, 9.5)],
        lente=[(12.5, 5), (17, 12.5), (28, 16), (44, 17), (58, 15.5), (63.5, 9), (62.5, -2), (57, -13), (46, -19), (33, -19.5), (21, -15), (14, -5)]),
    "stretti": dict(
        fuori=[(0, 7.5), (9, 9), (18, 13), (38, 15), (60, 15.5), (72, 14.5), (73.5, 10), (71.5, 2), (67, -8), (56, -13.5), (38, -15), (22, -13), (13, -7), (8.5, 0), (5, 2.5), (0, 3)],
        lente=[(13.5, 4.5), (19, 8.8), (38, 10.8), (58, 11.2), (67, 9), (66, 1), (61.5, -6), (53, -9.5), (37, -10.8), (23.5, -9), (16.5, -4)]),
}


def curva(punti, n, chiusa=True):
    """n punti a distanza uguale lungo una curva morbida che passa dai punti dati (millimetri -> metri)."""
    P = np.asarray(punti, float) / 1000; k = len(P); q = []
    for i in range(k if chiusa else k - 1):
        a, b, c_, d = (P[(i + j) % k] if chiusa else P[min(max(i + j, 0), k - 1)] for j in (-1, 0, 1, 2)); t = np.linspace(0, 1, 12, endpoint=False)[:, None]
        q.append(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - d) * t ** 2 + (3 * b - a - 3 * c_ + d) * t ** 3))
    Q = np.concatenate(q + [P[:1] if chiusa else P[-1:]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    w = np.linspace(0, s[-1], n, endpoint=not chiusa); return np.stack([np.interp(w, s, Q[:, 0]), np.interp(w, s, Q[:, 1])], 1)


UV_MONT = lambda u, y: uv(256 + np.asarray(u) / .09 * 250, 100 - np.asarray(y) / .034 * 95)         # nell'immagine: frontale in alto, lente in basso, stanghetta in mezzo
UV_LENTE = lambda u, y: uv(8 + np.abs(u) / .09 * 340, 390 - np.asarray(y) / .034 * 115)
TINTE = {"metallo": uv(400, 300), "gomma": uv(400, 380), "retro": uv(400, 460)}


def verga(fo, L, a, b, uvf, su=(0, 1, 0), lati=8, chiusa=False):
    """Asta a sezione di rettangolo arrotondato: a = meta' spessore, b = meta' altezza."""
    L = np.asarray(L, float); n = len(L); T = np.roll(L, -1, 0) - np.roll(L, 1, 0) if chiusa else np.gradient(L, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    N = np.cross(T, np.broadcast_to(np.asarray(su, float), L.shape)); N /= np.linalg.norm(N, axis=1)[:, None]; B = np.cross(N, T)
    a, b = np.broadcast_to(a, n), np.broadcast_to(b, n); w = (np.arange(lati) + .5) / lati * 2 * np.pi; e = .6; cw, sw = np.sign(np.cos(w)) * np.abs(np.cos(w)) ** e, np.sign(np.sin(w)) * np.abs(np.sin(w)) ** e
    P = L[:, None] + N[:, None] * (a[:, None] * cw)[..., None] + B[:, None] * (b[:, None] * sw)[..., None]
    if chiusa: P = np.concatenate([P, P[:1]])
    f = np.linspace(0, 1, len(P)); U = np.stack([uvf(f, np.full(len(P), sw[j % lati])) for j in range(lati + 1)], 1); fo.griglia(P, U, True)
    if not chiusa:
        for i, s in ((0, 1), (-1, -1)): k = len(fo.v); fo.v += list(P[i]); fo.f.append(tuple(range(k, k + lati))[::s]); fo.uv.append([U[i, 0]] * lati)


def occhiali(nome, pittura, lente, raggio_=.19, spesso=.0042, filo=None, asta=(.0016, .0050, .0026), pende=.085, metallo_=None):
    """pittura(u, y) -> colore della montatura; lente = (colore in alto, colore in basso). filo: montatura di metallo invece che di acetato."""
    fo = Forma(); d = SAGOME[nome]; unica = "sopra" in d; lenti = np.concatenate([curva(d["sopra"], 14, False), curva(d["sotto"], 24, False)]) if unica else curva(d["lente"], 28)[::-1]
    def sul_viso(z0):
        def f(u, y, h=0.):
            u, y = np.asarray(u, float), np.asarray(y, float); t = u / raggio_; return np.stack([(raggio_ + h) * np.sin(t), OCCHI_Y + y, z0 - raggio_ + (raggio_ + h) * np.cos(t) + pende * y], -1)
        return f
    # quanto sta avanti: il retro a 1,5 mm dalla pelle nel punto piu' vicino (il naso passa in mezzo)
    bordo = np.concatenate([curva(d["fuori"], 60, False) if "fuori" in d else lenti, lenti]); dietro = sul_viso(0)(bordo[:, 0], bordo[:, 1], -(spesso if not filo else 2 * filo))
    naselli = [] if nome in ("sport", "duemila", "stretti") else [(.0108, -.004, -.0052 if filo else -.0074), (.0135, -.011, -.0056 if filo else -.0074)]          # e i naselli si appoggiano al naso, non ci entrano
    naselli = [sul_viso(0)(*q) + [0, 0, -.0015] for q in naselli]
    S = sul_viso(max(raggio(np.array([p[0], p[1], 0]), np.array([0, 0, 1.])) - p[2] for p in [*dietro, *naselli] if p[0] > .0107 and p[1] < OCCHI_Y and any(p is q for q in naselli) or p[0] > .0125 or p[1] > OCCHI_Y + .004) + .0015)
    def lastra(giro, fori, h=0.):
        cu = bpy.data.curves.new("frontale", "CURVE"); cu.dimensions, cu.fill_mode = "2D", "BOTH"; sm = .0009
        for q in (giro, *fori):
            s = cu.splines.new("POLY"); s.points.add(len(q) - 1); s.use_cyclic_u = True
            for p, (x, y) in zip(s.points, q): p.co = (x * 100, y * 100, 0, 1)
        cu.extrude, cu.bevel_depth, cu.bevel_resolution, cu.offset = (spesso / 2 - sm) * 100, sm * 100, 0, -sm * 100
        ob = bpy.data.objects.new("frontale", cu); bpy.context.collection.objects.link(ob); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        k = len(fo.v); V = np.array([v.co for v in me.vertices]) / 100; fo.v += list(S(V[:, 0], V[:, 1], V[:, 2] - spesso / 2 + h))
        for q in me.polygons: i = list(q.vertices); fo.f.append(tuple(k + j for j in i)); fo.uv.append(UV_MONT(V[i, 0], V[i, 1]))
        bpy.data.objects.remove(ob)
    if filo is None:                                           # il frontale di acetato: un pezzo solo coi due fori, bordi smussati
        m = curva(d["fuori"], 36, False); lastra(np.concatenate([m, (m * [-1, 1])[-1 if unica else -2:0:-1]])[:-1 if unica else None], [] if unica else [curva(d["lente"], 28), curva(d["lente"], 28) * [-1, 1]]); fondo = -spesso * .45
    else:
        fondo = -filo
        if "ciglia" in d: m = curva(d["ciglia"], 30); lastra(m, [], .0012); lastra((m * [-1, 1])[::-1], [], .0012)
    if unica:                                                  # la lente unica, da una tempia all'altra
        x = np.linspace(-.080, .080, 41); A, B = curva(d["sopra"], 80, False), curva(d["sotto"], 200, False); su_, giu_ = np.interp(abs(x), A[:, 0], A[:, 1]), np.interp(abs(x), B[:, 0], B[:, 1])
        for h, v in ((fondo + .0004, 1), (fondo - .0012, -1)):
            k = np.linspace(0, 1, 5)[:, None]; y = su_ * (1 - k) + giu_ * k; X = np.broadcast_to(x, y.shape); G = S(X, y, h); U = UV_LENTE(X, y) if v > 0 else np.broadcast_to(TINTE["retro"], (*y.shape, 2)); fo.griglia(G[::-v], U[::-v])
    for s in (1, -1):
        c0 = lenti.mean(0); k = len(fo.v); G = [c0[None] + (lenti - c0) * r for r in (1.012, .68, .25)]       # la lente: curva, ad anelli
        for h, verso_, tinta in () if unica else ((fondo + .0006, 1, None), (fondo - .0008, -1, "retro")):
            P = np.stack([S(s * g[:, 0], g[:, 1], h) for g in G]); U = np.stack([(lambda g: UV_LENTE(g[:, 0], g[:, 1]) if tinta is None else np.broadcast_to(TINTE[tinta], (len(g), 2)))(np.concatenate([g, g[:1]])) for g in G])
            if s * verso_ < 0: P, U = P[:, ::-1], U[:, ::-1]; P = np.roll(P, 1, 1)
            fo.griglia(P, U, True); k = len(fo.v); fo.v += list(P[-1]); fo.f.append(tuple(range(k, k + P.shape[1]))); fo.uv.append(list(U[-1][:-1]))
        metallo = lambda f, w: np.broadcast_to(TINTE["metallo"], (len(f), 2)); gomma = lambda f, w: np.broadcast_to(TINTE["gomma"], (len(f), 2))
        if filo:
            n_ = np.array([0, 0, 1.]); verga(fo, S(s * lenti[:, 0], lenti[:, 1], -filo), filo, filo * 1.25, metallo, n_, 6, True)
            if "ciglia" not in d: verga(fo, S(s * np.array([.0645, .0680, .0712, .0722]), np.array([.0132, .0145, .0145, .0145]), np.array([0, 0, -.001, -.004])), filo * 1.1, .0017, metallo, (0, 1, 0), 6)
            H = S(s * .0722, .0145, -.003); naso = [(.0120, .002, -.001), (.0105, -.001, -.006), (.0108, -.005, -.0075)]
            verga(fo, S(s * np.array([q[0] for q in naso]), np.array([q[1] for q in naso]), np.array([-.0010, -.0034, -.0038])), .0005, .0005, metallo, (0, 0, 1), 4)
            verga(fo, S(s * np.array([.0098, .0112, .0128]), np.array([-.001, -.006, -.011]), np.array([-.0036, -.0042, -.0040])), .0011, np.array([.0018, .0032, .0018]), gomma, (0, 0, 1), 6)
        else:
            pass
        if "fuori" in d or "ciglia" in d:
            e = curva(d.get("fuori", d.get("ciglia")), 200, "ciglia" in d); i = np.argmax(e[:, 0]); H = S(s * (e[i, 0] - .0020), e[i, 1] - .0015, -spesso * .8)
            if not filo and nome not in ("sport", "duemila", "stretti"): x = np.array([.0098, .0125, .0165]); verga(fo, S(s * x, np.array([-.001, -.008, -.0145]), np.array([-.0045, -.0060, -.0055])), .0016, np.array([.0016, .0026, .0014]), lambda f, w: UV_MONT(f * 0 + .011, f * 0), (0, 0, 1), 6)
        ox, oy, oz = ORECCHIO; f = np.array([0, .10, .40, .70, 1]); zz = H[2] + (oz + .010 - H[2]) * f; yy = H[1] + (oy - H[1]) * f ** 1.1        # dritta fin sopra l'orecchio, poi s'infila decisa nei capelli
        xx = [max(abs(H[0]) + (ox - abs(H[0])) * q, raggio(np.array([0, y, z]), np.array([s, 0, 0.])) + asta[0] + .0008 if z > .060 else 0) for q, y, z in zip(f, yy, zz)]
        L = [(s * x, y, z) for x, y, z in zip(xx, yy, zz)] + [(s * (ox - .013), oy - .001, oz - .004)]
        g = np.linspace(0, 1, len(L)); alta = np.interp(g, [0, .25, 1], [asta[1], asta[1] * .9, asta[2]])
        if filo and "ciglia" not in d: verga(fo, L, asta[0], alta, metallo, lati=6)
        else: verga(fo, L, asta[0], alta, lambda q, w: uv(10 + q * 490, 235 - np.asarray(w) * 18))
    if filo:                                                   # il ponte, doppio sulle lenti a goccia
        if nome == "goccia": x = np.linspace(-.0145, .0145, 9); verga(fo, S(x, .0143 + .0012 * (1 - (x / .0145) ** 2), -filo), filo * .9, filo * 1.1, metallo, lati=6)
        x = np.linspace(-.0128, .0128, 9) if "ciglia" in d else np.linspace(-.0108, .0108, 9); verga(fo, S(x, .0055 + .0030 * (1 - (x / x[-1]) ** 2), -filo + .0006), filo * .9, filo * 1.1, metallo, lati=6)
    im = np.zeros((LATO, LATO, 3)); im[:] = pittura(XX, YY); su, giu = np.asarray(lente[0]), np.asarray(lente[-1]); y = (390 - YY) / 115 * .034; u = (XX - 8) / 340 * .09
    g = np.clip((.018 - y) / .040, 0, 1)[..., None]; q = su * (1 - g ** 1.3) + giu * g ** 1.3; m = np.exp(-((g - .5) / .24) ** 2) if len(lente) == 3 else 0; q = q * (1 - m) + np.asarray(lente[1]) * m; cielo = np.exp(-((y - .0105 + 6 * (u - .037) ** 2) / .0045) ** 2) * np.exp(-((u - .030) / .020) ** 2)
    q = q + np.array((.30, .36, .42))[None, None] * (cielo * .55)[..., None]; z = (YY > 265) & (XX < 360); im[z] = np.clip(q, 0, 1)[z]
    for n_, col in (("metallo", metallo_ if metallo_ else pittura(np.array([[256.]]), np.array([[100.]]))[0, 0]), ("gomma", (.62, .52, .42)), ("retro", (.03, .03, .03))):
        cx, cy = TINTE[n_][0] * LATO, (1 - TINTE[n_][1]) * LATO; im[(np.abs(XX - cx) < 36) & (np.abs(YY - cy) < 36)] = col
    return fo, im


def pieno(col): return lambda x, y: np.asarray(col)[None, None] * (1 + .05 * np.sin(x * .05 + y * .09))[..., None]


def tartaruga(x, y):
    """Acetato tartarugato: macchie scure sfumate su miele."""
    r = np.random.default_rng(5); m = np.zeros(np.shape(x))
    for _ in range(260):
        cx, cy, a, b, w = r.uniform(0, LATO), r.uniform(0, 262), r.uniform(10, 26), r.uniform(7, 15), r.uniform(-.6, .6); dx, dy = x - cx, y - cy
        m = np.maximum(m, np.exp(-(((dx * math.cos(w) + dy * math.sin(w)) / a) ** 2 + ((dy * math.cos(w) - dx * math.sin(w)) / b) ** 2) ** 1.5) * r.uniform(.6, 1))
    m = np.clip(m, 0, 1)[..., None]; return np.array((.34, .17, .065)) * (1 - m) + np.array((.060, .032, .022)) * m


ACCESSORI = {
    "uccio_cappello_visiera": lambda: visiera((.09, .13, .22), toppa=toppa_sole), "uccio_cappello_visiera_indietro": lambda: visiera((.55, .12, .10), indietro=True),
    "uccio_cappello_pescatore": lambda: pescatore((.62, .55, .40)), "uccio_cappello_berretta": lambda: berretta((.13, .135, .14)),
    "uccio_cappello_coppola": lambda: coppola((.44, .40, .34), (.16, .14, .12)), "uccio_cappello_paglia": lambda: paglia((.10, .09, .09)),
    "uccio_occhiali_goccia": lambda: occhiali("goccia", pieno((.66, .52, .25)), ((.045, .055, .040), (.20, .22, .15)), filo=.0008, asta=(.0006, .0014, .0010)),
    "uccio_occhiali_squadrati": lambda: occhiali("squadrati", pieno((.022, .022, .025)), ((.030, .033, .036), (.15, .155, .155)), asta=(.0019, .0058, .0030)),
    "uccio_occhiali_tondi": lambda: occhiali("tondi", tartaruga, ((.075, .050, .035), (.30, .20, .125)), spesso=.0038, asta=(.0017, .0042, .0026)),
    "uccio_occhiali_sport": lambda: occhiali("sport", pieno((.035, .037, .042)), ((.05, .10, .24), (.16, .34, .50)), raggio_=.092, spesso=.0030, asta=(.0018, .0062, .0036), pende=.06),
    "uccio_occhiali_mascherina": lambda: occhiali("mascherina", pieno((.72, .72, .70)), ((.34, .07, .30), (.72, .20, .10), (.80, .52, .12)), raggio_=.094, spesso=.0030, asta=(.0018, .0064, .0038), pende=.06),
    "uccio_occhiali_duemila": lambda: occhiali("duemila", pieno((.20, .21, .23)), ((.10, .16, .20), (.08, .34, .30), (.30, .50, .22)), raggio_=.090, spesso=.0034, asta=(.0020, .0056, .0034), pende=.06),
    "uccio_occhiali_misti": lambda: occhiali("misti", tartaruga, ((.040, .050, .040), (.17, .20, .15)), spesso=.0036, filo=.0008, asta=(.0017, .0046, .0026), metallo_=(.66, .52, .25)),
    "uccio_occhiali_stretti": lambda: occhiali("stretti", pieno((.20, .030, .036)), ((.085, .050, .040), (.30, .19, .13)), asta=(.0018, .0048, .0028)),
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
