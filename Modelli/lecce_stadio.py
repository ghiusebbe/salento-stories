"""
Stadio Via del Mare di Lecce (lecce_stadio), com'era prima dei lavori del 2025: due anelli di gradinate, tribuna centrale coperta,
tribuna est staccata con i puntelli dietro, quattro torri faro, pista azzurra, campo 2,5 m sotto il piazzale.

    python3 Tools/modelli/lecce_stadio_fogli.py                                              (i fogli disegnati)
    blender -b Modelli/lecce_stadio.blend --python Modelli/lecce_stadio.py [-- bozza]

Piano di lavoro: origine nel centro del campo, x = est, y = nord, z = 0 al piazzale. La pianta è scritta in (s, o): s = metri lungo il bordo
della pista (0 = metà della tribuna est, cresce verso la curva nord, in senso antiorario), o = metri in fuori da quel bordo.
Fonti e misure: Tools/sorgenti/lecce_stadio/.
"""
import json
import math
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
import scultura

ID = "lecce_stadio"
M = lambda n: "sta_" + n
# solidi (il verso delle facce lo trova kit)
CE, FE, BI, TF, GI, RO, NE, VE, MU, PL, LG = map(M, ("cemento", "ferro", "bianco", "torri", "giallo_t", "rosso_t", "nero", "vetri", "muro", "intonaco", "lamiera"))
# fogli (il verso lo decide la ricetta)
GR, SO, YE, P1, P2, RI, PI, AS, TE, PV, TT, SF, CA, TA, IN, LA, SG, SR, SB, RH = map(M, (
    "gradoni", "sotto", "scale", "prato_a", "prato_b", "righe", "pista", "asfalto", "terra", "piazzale", "tettoia", "soffitto", "cartelloni", "tabellone",
    "insegne", "lampade", "giallo", "rosso", "blu", "ringhiere"))
COL = {CE: (0.62, 0.59, 0.53), FE: (0.46, 0.48, 0.50), BI: (0.88, 0.87, 0.83), TF: (0.56, 0.57, 0.57), GI: (0.90, 0.68, 0.17), RO: (0.58, 0.11, 0.13),
       NE: (0.09, 0.09, 0.10), VE: (0.13, 0.18, 0.22), MU: (0.74, 0.69, 0.58), PL: (0.84, 0.79, 0.68), LG: (0.72, 0.72, 0.70),
       GR: (0.66, 0.62, 0.55), SO: (0.47, 0.44, 0.39), YE: (0.86, 0.68, 0.22), P1: (0.27, 0.42, 0.17), P2: (0.33, 0.49, 0.21), RI: (0.90, 0.91, 0.87),
       RH: (0.46, 0.48, 0.50), PI: (0.11, 0.30, 0.62), AS: (0.36, 0.35, 0.34), TE: (0.66, 0.57, 0.43), PV: (0.69, 0.65, 0.57)}
TILE = {CE: 4.0, MU: 5.0, PL: 5.0, GR: 4.0, SO: 4.0, P1: 7.0, P2: 7.0, PI: 9.0, AS: 9.0, TE: 9.0, PV: 7.0, YE: 2.0, RI: 2.0}
kit.COLORS.update({m: COL[m] for m in (RH, CE, FE, BI, TF, GI, RO, NE, VE, MU, PL, LG)})
TILE.update({m: 2.0 for m in (FE, RH, BI, TF, GI, RO, NE, VE, LG, M("fascia"))})       # tinte unite: anche loro in un foglio, così il colore è lo stesso in Unity
kit.TILE.update({m: TILE[m] for m in (CE, MU, PL, FE, RH, BI, TF, GI, RO, NE, VE, LG)})
DISEGNI = {SG: "giallo", SR: "rosso", SB: "blu", CA: "cartelloni", TA: "tabellone", IN: "insegne", LA: "lampade", TT: "tettoia", SF: "soffitto"}

# ---- misure ---------------------------------------------------------------------------------------------------------------
_D = json.load(open(os.path.join(kit.HERE, "..", "Tools", "sorgenti", "lecce_stadio", "misure.json"), encoding="utf-8"))
ZC = -2.5                                             # campo e pista
ALT = 0.09                                            # piazzale del modello: copre lo scalino del terreno attorno allo scavo
# anello: (o del primo gradone, quota della prima pedata, pedata, alzata, file)
BASSO = (1.0, -1.5, 0.85, 0.385, 13)                  # curve e tribuna centrale
ALTO = (6.0, 5.6, 0.80, 0.458, 20)
E_BASSO = (5.0, -0.4, 0.82, 0.35, 17)                 # tribuna est
E_ALTO = (19.0, 5.9, 0.78, 0.52, 18)
ZT = 3.5                                              # corridoio dietro l'anello basso
TETTO = (9.5, 25.0, 20.6, 20.3)                       # tettoia: o davanti, o dietro, quota sopra davanti e dietro


def fila(t, i):
    return t[0] + t[2] * i, t[1] + t[3] * i


def fine(t):
    return t[0] + t[2] * t[4]


# ---- pianta ---------------------------------------------------------------------------------------------------------------
_g = math.radians(_D["giro_gradi"])


def mondo(u, v):
    return u * math.cos(_g) - v * math.sin(_g), u * math.sin(_g) + v * math.cos(_g)


class Giro:
    """una linea chiusa antioraria: punto e normale verso fuori a ogni s."""

    def __init__(self, punti):
        p = np.array([mondo(*q) for q in punti])
        c = np.fft.fft(p[:, 0] + 1j * p[:, 1])                      # fra un punto e l'altro: curva liscia
        n, k = len(p), np.fft.fftfreq(len(p), 1 / len(p))
        t = np.arange(4800) / 4800
        z = sum(c[i] * np.exp(2j * np.pi * k[i] * t) for i in range(n)) / n
        z = np.r_[z, z[:1]]
        self.s = np.r_[0, np.cumsum(np.abs(np.diff(z)))]
        self.z, self.L = z, self.s[-1]
        d = np.gradient(z)
        d[0] = d[-1] = (z[1] - z[-2]) / 2
        self.n = -1j * d / np.abs(d)
        self.zero = 0.0
        self.zero = self.trova(*mondo(50, 0))

    def _i(self, a, s):
        x = (s + self.zero) % self.L
        return complex(np.interp(x, self.s, a.real), np.interp(x, self.s, a.imag))

    def base(self, s):
        n = self._i(self.n, s)
        n /= abs(n)
        return self._i(self.z, s), n

    def q(self, s, o):
        z, n = self.base(s)
        z += n * o
        return z.real, z.imag

    def trova(self, x, y):
        """s del punto più vicino, fra -L/2 e L/2."""
        i = int(np.abs(self.z - complex(x, y)).argmin())
        return (self.s[i] - self.zero + self.L / 2) % self.L - self.L / 2

    def passo(self, s, o):
        a, b = self.q(s - 0.4, o), self.q(s + 0.4, o)
        return math.dist(a, b) / 0.8

    def gira(self, a, b):
        return abs(math.degrees(np.angle(self.base(b)[1] / self.base(a)[1])))


A, C = Giro(_D["anello"]), Giro(_D["cinta"])
Q = A.q
S = lambda u, v: A.trova(*mondo(u, v))


def piano(s, o=0.0, giro=A):
    """piano di lavoro: x lungo il giro (antiorario), d in fuori."""
    (x, y), n = giro.q(s, o), giro.base(s)[1]
    kit.frame[:] = [x, y, -n.imag, n.real, n.real, n.imag]


def piano_uv(u, v, gradi):
    """piano di lavoro in un punto del campo: d guarda verso `gradi` (0 = tribuna est, 90 = curva nord)."""
    a = math.radians(gradi) + _g
    kit.frame[:] = [*mondo(u, v), -math.sin(a), math.cos(a), math.cos(a), math.sin(a)]


def tagli(a, b, gradi=5.5, lungo=9.0):
    """s da a a b, tanto fitti da non far vedere gli spigoli."""
    n = max(1, math.ceil(A.gira(a, b) / gradi), math.ceil((b - a) / lungo))
    return [a + (b - a) * i / n for i in range(n + 1)]


# ---- fogli con le loro UV ---------------------------------------------------------------------------------------------------
class Fogli:
    def __init__(self):
        self.v, self.f, self.uv, self.m = [], [], [], []

    def quad(self, mat, p, uv=None):
        o = len(self.v)
        self.v += p
        self.f.append(list(range(o, o + len(p))))
        if uv is None:
            t = TILE.get(mat, 4.0)
            uv = [(a[0] / t, a[1] / t) for a in p]
        self.uv += uv
        self.m.append(mat)

    def striscia(self, mat, ss, prof, tile=None, uv=None):
        """profilo [(o, z)...] steso lungo i punti ss: la faccia guarda in alto e verso il campo se il profilo va in fuori e in su."""
        tile = tile or TILE.get(mat, 4.0)
        for (o0, z0), (o1, z1), k in zip(prof, prof[1:], range(len(prof))):
            m = (o0 + o1) / 2
            lungo = [0.0]
            for a, b in zip(ss, ss[1:]):
                lungo.append(lungo[-1] + math.dist(Q(a, m), Q(b, m)))
            base = sum(math.dist(p, q) for p, q in zip(prof[:k + 1], prof[1:k + 1]))
            alto = base + math.dist((o0, z0), (o1, z1))
            if uv:
                v0, v1 = uv[k]
                e = max(1, round(lungo[-1] * 2)) / 4 / lungo[-1]                # posti interi
                lu = [x * e for x in lungo]
            else:
                v0, v1, lu = base / tile, alto / tile, [(ss[0] + x) / tile for x in lungo]
            for a, b, ua, ub in zip(ss, ss[1:], lu, lu[1:]):
                self.quad(mat, [(*Q(a, o0), z0), (*Q(a, o1), z1), (*Q(b, o1), z1), (*Q(b, o0), z0)], [(ua, v0), (ua, v1), (ub, v1), (ub, v0)])

    def piatto(self, mat, x0, x1, z0, z1, d, uv, verso=1):
        """rettangolo sul piano di lavoro, che guarda verso +d (verso = 1) o verso -d, dritto per chi lo legge."""
        (u0, v0), (u1, v1) = uv
        p = [kit.P(x0, z0, d), kit.P(x1, z0, d), kit.P(x1, z1, d), kit.P(x0, z1, d)]
        t = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        if verso < 0:
            p, t = [p[1], p[0], p[3], p[2]], t
        self.quad(mat, p, t)

    def oggetto(self, nome, collezione, immagini):
        me = bpy.data.meshes.new(nome)
        me.from_pydata(self.v, [], self.f)
        nomi = sorted(set(self.m))
        for n in nomi:
            m = bpy.data.materials.get(n)
            if not m:
                m = bpy.data.materials.new(n)
                m.use_nodes = True
                b = m.node_tree.nodes["Principled BSDF"]
                b.inputs["Roughness"].default_value = 0.9
                if n in COL:
                    m.diffuse_color = (*COL[n], 1)
                    b.inputs["Base Color"].default_value = (*COL[n], 1)
                if n in immagini:
                    t = m.node_tree.nodes.new("ShaderNodeTexImage")
                    t.image = immagini[n]
                    m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"])
            me.materials.append(m)
        me.polygons.foreach_set("material_index", [nomi.index(m) for m in self.m])
        me.uv_layers.new(name="UVMap").data.foreach_set("uv", [c for p in self.uv for c in p])
        me.update()
        ob = bpy.data.objects.new(nome, me)
        collezione.objects.link(ob)
        return ob


F, FAR = Fogli(), Fogli()


# ---- collisioni ---------------------------------------------------------------------------------------------------------------
class Urti:
    def __init__(self):
        self.v, self.f = [], []

    def quad(self, p):
        o = len(self.v)
        self.v += p
        self.f.append(list(range(o, o + len(p))))

    def striscia(self, ss, prof, doppia=False):
        for (o0, z0), (o1, z1) in zip(prof, prof[1:]):
            for a, b in zip(ss, ss[1:]):
                p = [(*Q(a, o0), z0), (*Q(a, o1), z1), (*Q(b, o1), z1), (*Q(b, o0), z0)]
                self.quad(p)
                if doppia:
                    self.quad(p[::-1])

    def box(self, x0, x1, z0, z1, d0, d1):
        v = [kit.P(x, z, d) for d in (d0, d1) for z in (z0, z1) for x in (x0, x1)]
        for q in ([0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]):
            self.quad([v[i] for i in q[::-1]])

    def cuneo(self, x0, x1, prof):
        """profilo convesso (d, z) antiorario visto da +x, da x0 a x1."""
        n = len(prof)
        a, b = [kit.P(x0, z, d) for d, z in prof], [kit.P(x1, z, d) for d, z in prof]
        self.quad(a)
        self.quad(b[::-1])
        for i in range(n):
            j = (i + 1) % n
            self.quad([a[j], a[i], b[i], b[j]])


U = Urti()


def blocco(mat, x0, x1, z0, z1, d0, d1):
    kit.box(mat, x0, x1, z0, z1, d0, d1)
    U.box(x0, x1, z0, z1, d0, d1)


# ---- settori ------------------------------------------------------------------------------------------------------------------
S_NE, S_SE = S(44, 56.5), S(44, -57.5) + A.L            # dove finisce la tribuna est: a nord e a sud
ON, OS = S(-57, 63), S(-55.5, -68)                      # dove comincia e finisce la tettoia
ON, OS = ON % A.L, OS % A.L
G, R_, B = SG, SR, SB
# confini letti sull'ortofoto 2019 (corretti della pendenza), dalla fine della tribuna est in senso antiorario
NORD = [(S_NE, None), (S(47, 82), G), (S(41, 88), R_), (S(26, 97), G), (S(5, 101), R_), (S(-14, 102), G), (S(-33, 98), R_), (S(-47, 91), G), (S(-54, 84), R_), (ON, G)]
OVEST = [(0.13, R_), (0.27, G), (0.40, R_), (0.60, G), (0.73, R_), (0.87, G), (1.0, R_)]
SUD = [(S(-54, -88), G), (S(-44, -95), R_), (S(-29, -100), G), (S(-11, -104), R_), (S(7, -104), G), (S(27, -98), R_), (S(38, -89), G), (S(47, -82), R_), (S_SE, G)]
CONF = [(s % A.L if s != S_SE else s, c) for s, c in NORD] + [(ON + (OS - ON) * k, c) for k, c in OVEST] + [(s % A.L if s != S_SE else s, c) for s, c in SUD]
SCALA, BOCCA = 0.55, 1.7                                # mezza larghezza di una scaletta gialla e di un boccaporto (a metà anello)
PASSO = 6.3


def telai():
    """i telai di cemento sotto l'anello alto: uno ogni 6,3 m circa, misurati a metà anello."""
    t = np.linspace(S_NE, S_SE, 2001)
    l = np.r_[0, np.cumsum([math.dist(Q(a, 14), Q(b, 14)) for a, b in zip(t, t[1:])])]
    n = round(l[-1] / PASSO)
    return [float(np.interp(l[-1] * i / n, l, t)) for i in range(n + 1)]


TELAI = telai()
RAMPA = S(39, -72.5) % A.L                              # il varco carrabile sotto la fine della curva sud


def in_mezzo(s):
    """il punto a metà fra due telai più vicino a s."""
    m = [(a + b) / 2 for a, b in zip(TELAI, TELAI[1:])]
    return min(m, key=lambda x: abs(x - s))


RAMPA = in_mezzo(RAMPA)
BOCCHE = sorted({in_mezzo(S(*p) % A.L) for p in ((52, 70), (25, 88), (-3, 97), (-35, 90), (-53, 76), (-66, 40), (-69, 13), (-69, -13), (-66, -42), (-53, -78),
                                                  (-31, -94), (1, -99), (32, -88))})
B0, B1 = 2, 7                                           # file tolte per il boccaporto
TRIB = (ON + (OS - ON) * 0.28, ON + (OS - ON) * 0.72)   # palchi chiusi in cima alla tribuna centrale


def colore(s):
    return next(c for (e, c) in CONF if c and s <= e + 1e-6)


def intervalli(o):
    """pezzi elementari fra S_NE e S_SE: (a, b, colore, tipo) con tipo '', 'scala' o 'bocca'."""
    eventi = []
    for e, _ in CONF:
        eventi.append((e, SCALA, "scala"))
    for a, b in zip(CONF, CONF[1:]):                    # settori lunghi: una scaletta anche in mezzo
        if (b[0] - a[0]) * A.passo((a[0] + b[0]) / 2, 14) > 15:
            eventi.append(((a[0] + b[0]) / 2, SCALA, "scala"))
    if o:
        eventi = [e for e in eventi if all(abs(e[0] - b) * A.passo(b, 14) > 3.2 for b in BOCCHE)]
        eventi += [(b, BOCCA, "bocca") for b in BOCCHE]
    eventi.sort()
    out, qui = [], S_NE
    confini = [e for e, _ in CONF if all(abs(e - b) * A.passo(b, 14) > 1.75 for b in BOCCHE)] + list(TRIB) + [RAMPA - 2.9 / A.passo(RAMPA, 6), RAMPA + 2.9 / A.passo(RAMPA, 6)]

    def pieno(a, b):
        t = [a] + sorted(c for c in confini if a + 0.15 < c < b - 0.15) + [b]
        for x, y in zip(t, t[1:]):
            out.append((x, y, colore((x + y) / 2), ""))
    for s, mezza, tipo in eventi:
        d = mezza / A.passo(s, 14 if o else 7)
        a, b = max(s - d, S_NE), min(s + d, S_SE)
        if b <= qui:
            continue
        a = max(a, qui)
        if a - qui > 0.02:
            pieno(qui, a)
        out.append((a, b, colore(min(s, S_SE)), tipo))
        qui = b
    if S_SE - qui > 0.02:
        pieno(qui, S_SE)
    return out


POSTO = [(0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0)]


def gradinata(ss, t, mat, file, posti=True, sotto=True, lontano=True):
    """una fetta di gradinata: pedate, alzate, seggiolini, sotto di gradoni prefabbricati."""
    for i in file:
        o, z = fila(t, i)
        F.striscia(GR, ss, [(o, z - t[3]), (o, z), (o + t[2], z)])
        if sotto:
            F.striscia(SO, ss, [(o + t[2] + 0.12, z - 0.14), (o + 0.12, z - 0.14), (o + 0.12, z - t[3] - 0.14)])
        if posti and mat:
            F.striscia(mat, ss, [(o + 0.26, z + 0.27), (o + 0.24, z + 0.40), (o + 0.62, z + 0.38), (o + 0.72, z + 0.74), (o + 0.74, z + 0.34)], uv=POSTO)
    if lontano and len(file):
        (o0, z0), (o1, z1) = fila(t, file[0]), fila(t, file[-1] + 1)
        ll = [ss[0], ss[-1]] if A.gira(ss[0], ss[-1]) < 12 else ss
        n = len(file)
        if mat and posti:
            FAR.striscia(mat, ll, [(o0, z0 + 0.3), (o1, z1 + 0.3)], uv=[(0, n)])
        else:
            FAR.striscia(GR, ll, [(o0, z0), (o1, z1)])
        if sotto:
            FAR.striscia(SO, ll, [(o1, z1 - 0.5), (o0, z0 - 0.5)])


def scaletta(ss, t, file):
    """la scala gialla fra due settori: ogni gradone è spezzato in due."""
    for i in file:
        o, z = fila(t, i)
        h = t[3] / 2
        m = o + t[2] * 0.5
        F.striscia(YE, ss, [(m, z + 0.004), (m, z + h), (o + t[2], z + h), (o + t[2], z + 2 * h)] if i < t[4] - 1 else [(o, z + 0.004), (o + t[2], z + 0.004)])
        F.striscia(YE, ss, [(o, z + 0.004), (o + 0.12, z + 0.004)])


def rampa_urto(t, file):
    """la gradinata per le collisioni: un piano inclinato a mezza alzata."""
    (o0, z0), (o1, z1) = fila(t, file[0]), fila(t, file[-1])
    return [(o0, z0 - t[3] / 2), (o0, z0), (o1, z1 - 0.02), (o1 + t[2], z1)]


# ---- campo e pista ---------------------------------------------------------------------------------------------------------------
CU, CV = -0.6, -1.0                                     # centro del rettangolo vero rispetto all'origine


def campo():
    z = ZC + 0.02
    p = lambda u, v, h=0.0: (*mondo(u + CU, v + CV), z + h)
    n = 14
    for i in range(n):                                  # le strisce del tosaerba
        a, b = -56.5 + 113 * i / n, -56.5 + 113 * (i + 1) / n
        F.quad((P1, P2)[i % 2], [p(-37, a), p(37, a), p(37, b), p(-37, b)])
        FAR.quad((P1, P2)[i % 2], [p(-37, a), p(37, a), p(37, b), p(-37, b)])
    w = 0.07

    def riga(u0, v0, u1, v1, lungo_arco=0.0):
        l = math.dist((u0, v0), (u1, v1))
        x, y = -(v1 - v0) / l * w, (u1 - u0) / l * w
        k = (u1 - u0) / l * w, (v1 - v0) / l * w
        if max(l, lungo_arco) > 5:
            FAR.quad(RI, [p(u0 - x * 1.6, v0 - y * 1.6, 0.03), p(u1 - x * 1.6, v1 - y * 1.6, 0.03), p(u1 + x * 1.6, v1 + y * 1.6, 0.03), p(u0 + x * 1.6, v0 + y * 1.6, 0.03)])
        F.quad(RI, [p(u0 - x - k[0], v0 - y - k[1], 0.012), p(u1 - x + k[0], v1 - y + k[1], 0.012), p(u1 + x + k[0], v1 + y + k[1], 0.012), p(u0 + x - k[0], v0 + y - k[1], 0.012)])

    def arco(u, v, r, a, b, n):
        t = [math.radians(a + (b - a) * i / n) for i in range(n + 1)]
        for x, y in zip(t, t[1:]):
            riga(u + r * math.cos(x), v + r * math.sin(x), u + r * math.cos(y), v + r * math.sin(y), r)
    for a, b in (((-34, -52.5), (34, -52.5)), ((34, -52.5), (34, 52.5)), ((34, 52.5), (-34, 52.5)), ((-34, 52.5), (-34, -52.5)), ((-34, 0), (34, 0))):
        riga(*a, *b)
    arco(0, 0, 9.15, 0, 360, 40)
    for s in (-1, 1):
        for mezza, lungo in ((20.16, 16.5), (9.16, 5.5)):
            y = s * (52.5 - lungo)
            riga(-mezza, s * 52.5, -mezza, y)
            riga(-mezza, y, mezza, y)
            riga(mezza, y, mezza, s * 52.5)
        t = math.degrees(math.acos(5.5 / 9.15))
        arco(0, s * 41.5, 9.15, -s * 90 - t, -s * 90 + t, 12)
        for c in (-1, 1):
            a = {(1, 1): 180, (-1, 1): 270, (-1, -1): 0, (1, -1): 90}[c, s]
            arco(c * 34, s * 52.5, 1.0, a, a + 90, 5)
            piano_uv(c * 34 + CU, s * 52.5 + CV, 0)
            kit.tube(GI, (0, ZC, 0), (0, ZC + 1.5, 0), 0.02, seg=5)
            kit.prism(RO, [(0, ZC + 1.1), (0.45, ZC + 1.3), (0, ZC + 1.5)], -0.006, 0.006)
        for v, r in ((s * 41.5, 0.14), (0, 0.14)):
            F.quad(RI, [p(r * math.cos(a), v + r * math.sin(a), 0.013) for a in (math.pi * i / 4 for i in range(8))])
        porta(s)
    # la pista azzurra, dal prato al muretto
    ang = sorted(set([i * 360 / 96 for i in range(96)] + [math.degrees(math.atan2(y + CV, x + CU)) % 360 for x in (-37, 37) for y in (-56.5, 56.5)]))
    dentro, fuori = [], []
    for a in ang + ang[:1]:
        c, e = math.cos(math.radians(a)), math.sin(math.radians(a))
        k = min(((37 if c > 0 else -37) + CU) / c if abs(c) > 1e-9 else 1e9, ((56.5 if e > 0 else -56.5) + CV) / e if abs(e) > 1e-9 else 1e9)
        dentro.append((*mondo(k * c, k * e), ZC + 0.01))
        d = complex(*mondo(c, e))
        z0, n0 = A.z[:-1], A.n[:-1]
        i = np.abs(np.angle(z0 / d)).argmin()
        fuori.append((z0[i].real, z0[i].imag, ZC + 0.01))
    for i in range(len(ang)):
        for m in (F, FAR):
            m.quad(PI, [dentro[i], fuori[i], fuori[i + 1], dentro[i + 1]])
    bordo = [(*Q(s, 0.3), ZC) for s in tagli(0, A.L, 7, 12)[:-1]]
    c = (0.0, 0.0, ZC)
    for a, b in zip(bordo, bordo[1:] + bordo[:1]):
        U.quad([c, a, b])


def porta(s):
    piano_uv(CU, s * 52.5 + CV, 90 if s > 0 else 270)
    for x in (-3.72, 3.72):
        kit.tube(BI, (x, ZC, 0), (x, ZC + 2.5, 0), 0.06, seg=8)
        U.box(x - 0.06, x + 0.06, ZC, ZC + 2.5, -0.06, 0.06)
        kit.tube(FE, (x, ZC + 2.5, 0), (x, ZC + 2.3, 1.0), 0.025, seg=5)
        kit.tube(FE, (x, ZC + 2.3, 1.0), (x, ZC, 2.0), 0.025, seg=5)
    kit.tube(BI, (-3.78, ZC + 2.5, 0), (3.78, ZC + 2.5, 0), 0.06, seg=8)
    filo = lambda a, b: kit.tube(BI, a, b, 0.008, seg=3)
    prof = [(0, 2.5), (1.0, 2.3), (2.0, 0.0)]
    for i in range(1, 20):
        x = -3.72 + 7.44 * i / 20
        for a, b in zip(prof, prof[1:]):
            filo((x, ZC + a[1], a[0]), (x, ZC + b[1], b[0]))
    for d, h in ((0.5, 2.4), (1.0, 2.3), (1.2, 1.84), (1.4, 1.38), (1.6, 0.92), (1.8, 0.46), (2.0, 0.02)):
        filo((-3.72, ZC + h, d), (3.72, ZC + h, d))
    for x in (-3.72, 3.72):
        for h in (0.45, 0.9, 1.35, 1.8):
            filo((x, ZC + h, 0), (x, ZC + h, 2.0 - h * 0.435), )
        for d in (0.4, 0.8, 1.2, 1.6):
            filo((x, ZC, d), (x, ZC + (2.4 if d < 1 else (2 - d) * 2.3), d))


def bordocampo():
    k = 0

    def fila_cartelli(u0, v0, u1, v1, gradi):
        nonlocal k
        n = round(math.dist((u0, v0), (u1, v1)) / 6.1)
        for i in range(n):
            t = (i + 0.5) / n
            piano_uv(u0 + (u1 - u0) * t, v0 + (v1 - v0) * t, gradi)
            kit.box(NE, -3.0, 3.0, ZC, ZC + 0.96, -0.10, -0.02)
            c, r = k % 2, k // 2 % 4
            F.piatto(CA, -2.97, 2.97, ZC + 0.04, ZC + 0.93, 0.0, ((c / 2, 1 - (r + 1) / 4), ((c + 1) / 2, 1 - r / 4)))
            FAR.piatto(CA, -2.97, 2.97, ZC + 0.04, ZC + 0.93, 0.0, ((c / 2, 1 - (r + 1) / 4), ((c + 1) / 2, 1 - r / 4)))
            FAR.piatto(NE, -3.0, 3.0, ZC, ZC + 0.96, -0.08, ((0, 0), (1, 1)), verso=-1)
            k += 1 + (i % 3 == 2)
            U.box(-3.05, 3.05, ZC, ZC + 0.96, -0.1, 0.0)
    fila_cartelli(38.6, -55, 38.6, 55, 180)
    fila_cartelli(-31, 58.2, 31, 58.2, 270)
    fila_cartelli(-31, -60.4, 31, -60.4, 90)
    for a, b in ((-56, -33), (34, 56)):
        fila_cartelli(-41.5, a, -41.5, b, 0)
    for v, lungo in ((26, 5.5), (12.5, 14), (-15.5, 13.5), (-28.5, 5.5)):        # panchine coperte
        piano_uv(-43.2, v, 0)
        h = lungo / 2
        arco = [(1.1 * math.sin(a) - 0.2, 0.9 + 1.25 * math.cos(a)) for a in (math.radians(-90 + 145 * i / 8) for i in range(9))]
        arco = [(-1.3, 0.0)] + arco
        est = [(d, ZC + z) for d, z in arco] + [(d * 0.94 + 0.02, ZC + z * 0.965) for d, z in arco[::-1]]
        kit.wedge(BI, -h, h, est)
        for x in (-h, h):
            kit.wedge(LG, x - 0.02, x + 0.02, [(d, ZC + z) for d, z in arco] + [(-0.1, ZC + 1.1), (-0.1, ZC)])
        kit.box(FE, -h + 0.1, h - 0.1, ZC + 0.38, ZC + 0.44, -1.0, -0.5)
        n = int(lungo / 0.55)
        for i in range(n):
            x = -h + 0.28 + (lungo - 0.56) * i / (n - 1)
            kit.box(RO, x - 0.22, x + 0.22, ZC + 0.44, ZC + 0.50, -0.95, -0.50)
            kit.box(RO, x - 0.22, x + 0.22, ZC + 0.50, ZC + 1.0, -1.02, -0.95)
        U.box(-h, h, ZC, ZC + 2.1, -1.3, -0.9)
    piano_uv(-49, 3, 0)                                 # le due cabine accanto alle panchine
    for v in (4.5, -5.5):
        piano_uv(-48.5, v, 0)
        blocco(BI, -2.0, 2.0, ZC, ZC + 2.5, -1.6, 1.6)
        kit.box(VE, -1.7, 1.7, ZC + 1.0, ZC + 2.1, 1.58, 1.63)


# ---- gradinate ------------------------------------------------------------------------------------------------------------------------
def nella_rampa(a, b):
    return abs((a + b) / 2 - RAMPA) < 2.9 / A.passo(RAMPA, 6)


def anello_basso():
    for a, b, mat, tipo in intervalli(0):
        ss = tagli(a, b)
        t, f = BASSO, range(BASSO[4])
        if nella_rampa(a, b):                           # il corridoio passa a ponte sopra la rampa
            o = fine(t)
            for m in (F, FAR):
                m.striscia(GR, ss, [(o - 0.25, ZT - 0.5), (o - 0.25, ZT + 1.0), (o, ZT + 1.0)])
                m.striscia(GR, ss, [(o, ZT + 1.0), (o, ZT)])
                m.striscia(PV, ss, [(o, ZT), (16.5, ZT)])
                m.striscia(SO, ss, [(16.5, ZT), (16.5, ZT - 0.3), (o - 0.25, ZT - 0.5)])
            U.striscia(ss, [(o - 0.25, ZT - 0.5), (o - 0.25, ZT + 1.0), (o, ZT + 1.0), (o, ZT), (16.5, ZT)], doppia=True)
            continue
        if tipo == "scala":
            gradinata(ss, t, None, f)
            scaletta(ss, t, f)
        else:
            gradinata(ss, t, None, range(4))            # i primi gradoni sono nudi
            gradinata(ss, t, mat, range(4, t[4]))
            F.striscia(YE, ss, [(t[0] + t[2] * 4 - 0.02, t[1] + t[3] * 3 + 0.02), (t[0] + t[2] * 4 - 0.02, t[1] + t[3] * 4 + 0.01), (t[0] + t[2] * 4 + 0.14, t[1] + t[3] * 4 + 0.01)])
        U.striscia(ss, rampa_urto(t, f))
        muretto(ss, 0.0, 1.0, t[1] - t[3] / 2 - 0.0)
        o = fine(t)
        for m in (F, FAR):                              # corridoio dietro l'anello basso
            m.striscia(PV, ss, [(o, fila(t, 12)[1]), (o, ZT), (16.5, ZT)])
            m.striscia(SO, ss, [(16.5, ZT), (16.5, ZT - 0.3), (o - 0.5, ZT - 0.3)])
        U.striscia(ss, [(o, fila(t, 12)[1]), (o, ZT), (16.5, ZT)], doppia=True)
    for l in (-1, 1):                                   # i muri del varco carrabile
        fianco(RAMPA + l * 2.9 / A.passo(RAMPA, 6), BASSO, l * 0.15, sotto=-3.0)


def ringhiera_corridoio():
    """la ringhiera sul bordo di fuori del corridoio, aperta dove arrivano le scale, e di traverso ai due capi."""
    tt = [S_NE]
    for b in BOCCHE:
        d = 1.75 / A.passo(b, 16.4)
        tt += [b - d, b + d]
    tt.append(S_SE)
    for a, b in zip(tt[::2], tt[1::2]):
        ss = tagli(a, b, 7, 4.5)
        for x, y in zip(ss, ss[1:]):
            m = (x + y) / 2
            piano(m, 16.38)
            l = math.dist(Q(x, 16.38), Q(y, 16.38)) / 2
            n = max(2, round(l / 0.55))
            for h in (0.15, 0.55, 1.05):
                kit.box(RH, -l, l, ZT + h, ZT + h + 0.05, -0.025, 0.025)
            for i in range(n):
                k = -l + 2 * l * i / n
                kit.box(RH, k, k + 0.05, ZT, ZT + 1.05, -0.022, 0.022)
            U.box(-l, l, ZT, ZT + 1.1, -0.04, 0.04)
    for s in (S_NE, S_SE):
        piano(s)
        blocco(CE, -0.1, 0.1, ZT - 0.3, ZT + 1.1, fine(BASSO), 16.5)


def muretto(ss, o0, o1, z, recinto=True):
    """il muro verso la pista e il passaggio in cima."""
    for m in (F, FAR):
        m.striscia(GR, ss, [(o0, ZC), (o0, z), (o1, z), (o1, z + 0.02)])
    U.striscia(ss, [(o0, ZC), (o0, z), (o1, z)])


def fianco(s, t, x=0.0, sotto=None, alto=0.95, n=None):
    """muro rampante alla fine di una gradinata."""
    piano(s)
    n = n or t[4]
    a, b = fila(t, 0), fila(t, n - 1)
    e = (b[0] + t[2], b[1])
    giu = (lambda o, z: sotto) if sotto is not None else (lambda o, z: z - 0.75)
    prof = [(a[0], giu(*a)), (e[0], giu(*e)), (e[0], e[1] + alto), (b[0], b[1] + alto), (a[0], a[1] + alto)]
    kit.wedge(CE, x - 0.14, x + 0.14, prof)
    U.cuneo(x - 0.14, x + 0.14, [prof[0], prof[1], prof[2], prof[4]])


def anello_alto():
    """l'anello alto: davanti un camminamento piano con la ringhiera (alla quota dei boccaporti), poi le file di posti."""
    t = ALTO
    n = t[4]
    zf, o0, o1 = fila(t, B0 - 1)[1], t[0], fila(t, B0)[0]
    for a, b, mat, tipo in intervalli(1):
        ss = tagli(a, b)
        palchi = TRIB[0] - 0.01 < a and b < TRIB[1] + 0.01
        cima = 16 if palchi else n
        primo = B1 if tipo == "bocca" else B0
        for m in (F, FAR):
            m.striscia(PV, ss, [(o0, zf), (o1, zf)])
            m.striscia(SO, ss, [(o1 + 0.12, zf - 0.3), (o0 - 0.22, zf - 0.3)])
        U.striscia(ss, [(o0, zf), (o1, zf)], doppia=True)
        gradinata(ss, t, None if tipo == "scala" else mat, range(primo, cima))
        if tipo == "bocca":
            U.striscia(ss, [(fila(t, B1)[0], fila(t, B1)[1] - t[3] - 0.14)] + rampa_urto(t, range(B1, n))[1:], doppia=True)
            boccaporto((a + b) / 2, t, a, b)
        else:
            U.striscia(ss, rampa_urto(t, range(B0, n)), doppia=True)
            if tipo == "scala":
                scaletta(ss, t, range(B0, cima))
        if palchi:
            gradinata(ss, t, None, range(16, n), lontano=False)
        parapetti(ss, t, mat, zf)
    for a, b in zip(TELAI, TELAI[1:]):                  # la ringhiera sul bordo
        ss = tagli(a, b, 7, 4.5)
        for x, y in zip(ss, ss[1:]):
            piano((x + y) / 2, o0 - 0.11)
            l = math.dist(Q(x, o0 - 0.11), Q(y, o0 - 0.11)) / 2 + 0.01
            k = max(3, round(l / 0.16))
            for h in (0.34, 1.08):
                kit.box(RH, -l, l, zf + h, zf + h + 0.045, -0.025, 0.025)
            for i in range(k):
                c = -l + 2 * l * i / k
                v = [(c - 0.011, -0.011), (c + 0.011, -0.011), (c, 0.013)]          # barre a tre facce: sono più di mille
                kit.add(RH, [kit.P(x0, zf + h, d) for h in (0.3, 1.08) for x0, d in v], [[0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]])
            FAR.quad(RH, [kit.P(-l, zf + 1.02, 0), kit.P(l, zf + 1.02, 0), kit.P(l, zf + 1.12, 0), kit.P(-l, zf + 1.12, 0)][::-1])
            U.box(-l, l, zf, zf + 1.12, -0.05, 0.05)
    for s in (S_NE, S_SE):
        fianco(s, t, 0.14 if s == S_NE else -0.14)
    for s in TELAI:
        telaio(s)


def parapetti(ss, t, mat, zf=None):
    """il bordo davanti (muretto di cemento, o cordolo basso sotto la ringhiera se c'è il camminamento a quota zf) e il parapetto dietro,
    dipinto fuori di giallo o rosso come il settore."""
    o, z = t[0], t[1]
    alto, piede = (zf + 0.3, zf) if zf else (z + 0.85, z)
    sotto = zf - 0.55 if zf else z - 0.95
    prof = [(o - 0.22, sotto), (o - 0.22, alto), (o, alto), (o, piede)]
    for m in (F, FAR):
        m.striscia(GR, ss, prof)
        m.striscia(SO, ss, [(o + 0.15, sotto), (o - 0.22, sotto)])
    U.striscia(ss, prof)
    o, z = fine(t), fila(t, t[4] - 1)[1]
    esterno = YE if mat == SG else M("fascia_rossa")
    for m in (F, FAR):
        m.striscia(GR, ss, [(o, z), (o, z + 1.35), (o + 0.25, z + 1.35)])
        m.striscia(esterno, ss, [(o + 0.25, z + 1.35), (o + 0.25, z - 0.35)])
        m.striscia(SO, ss, [(o + 0.25, z - 0.35), (o + 0.25, z - 0.9), (o, z - 0.9)])
    U.striscia(ss, [(o, z), (o, z + 1.35), (o + 0.25, z + 1.35), (o + 0.25, z - 0.9), (o, z - 0.9)])


def scalone(x, o0, z0, o1, z1, largo, rampe=True):
    """scala dritta di cemento dal basso (o0, z0) in fuori all'alto (o1, z1) in dentro, sul piano di lavoro già messo."""
    n = max(2, round((z1 - z0) / 0.175))
    d = (o0 - o1) / n
    h = (z1 - z0) / n
    w = largo / 2
    for i in range(n):
        a = o0 - d * i
        kit.box(GR2, x - w, x + w, max(0.0, z0 + h * (i + 1) - 0.42), z0 + h * (i + 1), a - d - 0.02, a)
    U.cuneo(x - w, x + w, [(o1, z1 - 0.3), (o0 + d * 0.5, z0 - 0.3), (o0 + d * 0.5, z0), (o1, z1)])
    for l in (-1, 1):
        c = x + l * (w + 0.06)
        kit.wedge(CE, c - 0.06, c + 0.06, [(o1, z1 - 0.5), (o0 + 0.1, z0 - 0.35), (o0 + 0.1, z0 + 0.95), (o1, z1 + 0.95)])
        U.cuneo(c - 0.06, c + 0.06, [(o1, z1 - 0.5), (o0 + 0.1, z0 - 0.35), (o0 + 0.1, z0 + 0.95), (o1, z1 + 0.95)])
        kit.tube(FE, (c, z0 + 1.08, o0 + 0.1), (c, z1 + 1.08, o1), 0.03, seg=5)


GR2 = M("gradini")
COL[GR2] = kit.COLORS[GR2] = (0.68, 0.64, 0.56)
TILE[GR2] = kit.TILE[GR2] = 4.0
COL[M("fascia_rossa")], TILE[M("fascia_rossa")] = (0.60, 0.15, 0.15), 2.0


def boccaporto(s, t, a, b):
    """varco fra i posti e la sua scala: dal piazzale al corridoio, e da lì ai posti."""
    piano(s)
    w = BOCCA
    zf = fila(t, B0 - 1)[1]
    o0, o1 = fila(t, B0)[0], fila(t, B1)[0]
    est = t is E_ALTO
    piede = 10.4 if not est else 23.2
    for l in (-1, 1):                                   # le spalle del varco
        x = l * (w - 0.10)
        prof = [(o0 - 0.1, zf - 0.3), (o1 + 0.3, zf - 0.3), (o1 + 0.3, fila(t, B1)[1] + 0.95), (o1, fila(t, B1)[1] + 0.95), (o0 - 0.1, fila(t, B0)[1] + 0.95)]
        kit.wedge(CE, x - 0.10, x + 0.10, prof)
        U.cuneo(x - 0.10, x + 0.10, [prof[0], prof[1], prof[2], prof[4]])
    z1 = fila(t, B1)[1]
    blocco(CE, -w, w, z1 - 0.65, z1 + 0.95, o1 - 0.02, o1 + 0.22)
    kit.box(GI, -w + 0.2, w - 0.2, z1 - 0.62, z1 - 0.38, o1 - 0.05, o1 - 0.02)
    blocco(GR2, -w + 0.2, w - 0.2, zf - 0.25, zf, o0 - 0.05, piede)
    if est:
        scalone(0, piede + (zf - ALT) / 0.175 * 0.3, ALT, piede, zf, 2 * w - 0.7)
    else:
        f = piede + 15 * 0.3
        scalone(0, f, ZT, piede, zf, 2 * w - 0.7)
        blocco(GR2, -w, w, ZT - 0.25, ZT, f - 0.3, 17.6)
        scalone(0, 17.6 + 20 * 0.3, ALT, 17.6, ZT, 2 * w - 0.7)


def telaio(s):
    """telaio di cemento: trave rampante e due gambe a V, come si vede dove finisce la curva."""
    if abs(s - RAMPA) < 0.5:
        return
    piano(s)
    t = ALTO
    f = lambda o: t[1] + (o - t[0]) / t[2] * t[3] - t[3] - 0.16
    dentro = TRIB[0] < s < TRIB[1]
    b = 0.22
    x = b if s == TELAI[0] else -b if s == TELAI[-1] else 0
    o9 = fine(t) + 0.2
    kit.wedge(CE, x - b, x + b, [(t[0] - 0.1, f(t[0]) - 0.45), (t[0] - 0.1, f(t[0]) + 0.05), (o9, f(o9) + 0.0), (o9, f(o9) - 0.75), (14, f(14) - 1.05)])
    for su, lato in ((10.2, -1), (18.6, 1)):
        z = f(su) - 0.5
        kit.wedge(CE, x - b, x + b, [(14.2 + lato * 0.02, 0), (14.2 + lato * 0.75, 0), (su + 0.38, z), (su - 0.38, z)])
    U.box(x - b, x + b, 0, 2.6, 13.3, 15.2)
    U.cuneo(x - b, x + b, [(14.2, 2.4), (15.2, 2.4), (18.9, f(18.6) - 0.5), (18.2, f(18.6) - 0.5)])


# ---- tribuna est ----------------------------------------------------------------------------------------------------------------------
LETTERE = {"L": "1000000 1000000 1000000 1000000 1000000 1000000 1000000 1000000 1111111",
           "E": "1111111 1000000 1000000 1000000 1111100 1000000 1000000 1000000 1111111",
           "C": "0111110 1100011 1000000 1000000 1000000 1000000 1000000 1100011 0111110",
           "U": "1000001 1000001 1000001 1000001 1000001 1000001 1000001 1100011 0111110",
           "P": "1111110 1000011 1000001 1000011 1111110 1000000 1000000 1000000 1000000",
           "I": "0011100 0001000 0001000 0001000 0001000 0001000 0001000 0001000 0011100"}
LE = S_NE - (S_SE - A.L)                                # lunghezza in s
SE0 = S_SE - A.L
N_PUNT = 28


def s_est(k):
    """k da 0 (sud) a 1 (nord)."""
    return SE0 + LE * k


def tribuna_est():
    conf_b = [0, 0.13] + [0.13 + 0.74 * i / 5 for i in range(1, 6)] + [1]
    col_b = [SR] + [SG] * 5 + [SR]
    conf_a = [0, 0.145, 0.325, 0.675, 0.855, 1]
    col_a = [SB, SR, SG, SR, SB]
    bocche = [s_est((round(k * (N_PUNT - 1) - 0.5) + 0.5) / (N_PUNT - 1)) for k in (0.145, 0.325, 0.5, 0.675, 0.855)]

    def stendi(t, conf, col, parole, r0, varchi):
        """parole = [(lettera, k del centro)]: disegnate coi seggiolini rossi, un posto doppio per punto."""
        passo = A.passo(0, t[0] + t[2] * t[4] / 2)
        largo = 1.02 / passo
        ev = sorted([(s_est(k), SCALA / passo, "scala") for k in conf] + [(s, BOCCA / passo, "bocca") for s in varchi])
        ev = [e for e in ev if e[2] == "bocca" or all(abs(e[0] - v) * passo > 2.4 for v in varchi)]
        rossi = {}                                       # fila -> [(s0, s1)]
        for c, k in parole:
            s = s_est(k)
            for r, riga in enumerate(LETTERE[c].split()):
                i = 0
                while i < 7:
                    j = i
                    while j < 7 and riga[j] == "1":
                        j += 1
                    if j > i:                            # chi legge sta sul campo: la sinistra è a nord (s più grande)
                        rossi.setdefault(r0 + 8 - r, []).append((s + (3.5 - j) * largo, s + (3.5 - i) * largo))
                    i = max(j, i + 1)
        pezzi, qui = [], SE0
        for s, m, tipo in ev:
            a, b = max(s - m, SE0), min(s + m, S_NE)
            a = max(a, qui)
            if a - qui > 0.02:
                pezzi.append((qui, a, ""))
            pezzi.append((a, b, tipo))
            qui = b
        if S_NE - qui > 0.02:
            pezzi.append((qui, S_NE, ""))
        for a, b, tipo in pezzi:
            k = ((a + b) / 2 - SE0) / LE
            i = max(j for j, c in enumerate(conf[:-1]) if c <= k + 1e-9)
            tt = sorted(set([a, b] + [s_est(c) for c in conf if a + 0.1 < s_est(c) < b - 0.1]))
            for x, y in zip(tt, tt[1:]):
                i = max(j for j, c in enumerate(conf[:-1]) if s_est(c) <= (x + y) / 2)
                mat, ss = col[i], tagli(x, y)
                if tipo == "scala":
                    gradinata(ss, t, None, range(t[4]))
                    scaletta(ss, t, range(t[4]))
                    U.striscia(ss, rampa_urto(t, range(t[4])), doppia=True)
                elif tipo == "bocca":
                    gradinata(ss, t, None, range(B0))
                    gradinata(ss, t, mat, range(B1, t[4]))
                    U.striscia(ss, rampa_urto(t, range(B0))[:3] + [fila(t, B0 - 1), (fila(t, B0)[0], fila(t, B0 - 1)[1])])
                    U.striscia(ss, [(fila(t, B1)[0], fila(t, B1)[1] - t[3] - 0.14)] + rampa_urto(t, range(B1, t[4]))[1:], doppia=True)
                    boccaporto((a + b) / 2, t, a, b)
                else:
                    gradinata(ss, t, None, range(t[4]), lontano=False)
                    liberi = []
                    for r in range(t[4]):
                        tr = sorted((max(p, x), min(q, y)) for p, q in rossi.get(r, []) if q > x + 0.05 and p < y - 0.05)
                        if not tr:
                            liberi.append(r)
                            continue
                        q0 = x
                        for p, q in tr + [(y, y)]:
                            if p - q0 > 0.05:
                                gradinata_posti(tagli(q0, p), t, mat, r)
                            if q - p > 0.05:
                                gradinata_posti(tagli(p, q), t, SR, r)
                                o, z = fila(t, r)
                                FAR.striscia(SR, [p, q], [(o, z + 0.45), (o + t[2], z + 0.45 + t[3])], uv=[(0, 1)])
                            q0 = q
                    for r in liberi:
                        gradinata_posti(ss, t, mat, r)
                    o0, z0 = fila(t, 0)
                    FAR.striscia(mat, ss, [(o0, z0 + 0.3), (fine(t), z0 + t[3] * t[4] + 0.3)], uv=[(0, t[4])])
                    U.striscia(ss, rampa_urto(t, range(t[4])), doppia=True)
                if t is E_ALTO:
                    parapetti(ss, t, mat)
    stendi(E_BASSO, conf_b, col_b, [(c, 0.87 - 0.74 * (i + 0.5) / 5) for i, c in enumerate("LECCE")], 4, [])
    stendi(E_ALTO, conf_a, col_a, [(c, k) for c, k in zip("LUPI", (0.628, 0.560, 0.440, 0.376))], 7, bocche)
    ss = tagli(SE0, S_NE)
    z = E_BASSO[1] - 0.55                               # la platea piana davanti
    muretto(ss, 0.0, 5.0, z)
    F.striscia(GR, ss, [(5.0, z), (5.0, E_BASSO[1])])
    o, zz = fine(E_BASSO), fila(E_BASSO, E_BASSO[4] - 1)[1]
    F.striscia(GR, ss, [(o - 0.3, zz), (E_ALTO[0], zz)])
    U.striscia(ss, [(o - 0.3, zz), (E_ALTO[0], zz)])
    F.striscia(SO, ss, [(E_ALTO[0], zz), (E_ALTO[0] - 0.05, zz - 0.4), (o - 0.5, zz - 0.4)])
    for s, x in ((SE0, 0.14), (S_NE, -0.14)):
        fianco(s, E_BASSO, x, sotto=-1.2)
        fianco(s, E_ALTO, x)
    t = E_ALTO
    f = lambda o: t[1] + (o - t[0]) / t[2] * t[3] - t[3] - 0.16
    for i in range(N_PUNT):                             # telai coi puntelli che scendono a terra lontano dalla tribuna
        s = s_est(i / (N_PUNT - 1))
        piano(s)
        x = 0.2 if i == 0 else -0.2 if i == N_PUNT - 1 else 0
        o9 = fine(t) + 0.2
        kit.wedge(CE, x - 0.18, x + 0.18, [(t[0], f(t[0]) - 0.5), (t[0], f(t[0]) + 0.05), (o9, f(o9)), (o9, f(o9) - 0.9)])
        kit.wedge(CE, x - 0.18, x + 0.18, [(o9, f(o9) - 0.9), (o9, f(o9)), (44.6, 0.0), (43.5, 0.0)])
        kit.wedge(CE, x - 0.18, x + 0.18, [(20.2, 0), (20.8, 0), (20.8, f(20.8) - 0.4), (20.2, f(20.2) - 0.4)])
        kit.wedge(CE, x - 0.18, x + 0.18, [(29.0, 0), (29.7, 0), (29.7, f(29.7) - 0.5), (29.0, f(29.0) - 0.5)])
        for p, q in ((20.1, 20.9), (28.9, 29.8)):
            U.box(x - 0.18, x + 0.18, 0, f(p) - 0.4, p, q)
        U.cuneo(x - 0.18, x + 0.18, [(40.5, 2.6), (43.5, 0), (44.6, 0), (41.9, 3.0)])
    for s, l in ((s_est(0.0), 1), (s_est(0.055), 1), (s_est(0.945), 1), (s_est(1.0), 1)):     # le torrette delle scale, a pianta tonda
        for x in (0,):
            torretta(s + (1.2 if s < 0 else -1.2))
    # lo schermo
    piano(s_est(0.5), fine(t) + 0.1)
    z0 = fila(t, t[4] - 1)[1] + 1.3
    for x in (-4.6, 0, 4.6):
        kit.box(FE, x - 0.14, x + 0.14, z0 - 1.5, z0 + 8.2, 0.55, 0.85)
        kit.tube(FE, (x, z0 + 7.0, 0.7), (x, z0 - 0.4, 2.6), 0.07, seg=5)
    kit.box(NE, -6.1, 6.1, z0 + 1.1, z0 + 8.3, 0.0, 0.55)
    F.piatto(TA, -6.0, 6.0, z0 + 1.2, z0 + 8.2, -0.02, ((0, 0), (1, 1)), verso=-1)
    FAR.piatto(NE, -6.1, 6.1, z0 + 1.1, z0 + 8.3, 0.5, ((0, 0), (1, 1)))
    FAR.piatto(TA, -6.0, 6.0, z0 + 1.2, z0 + 8.2, -0.02, ((0, 0), (1, 1)), verso=-1)
    for k in (0.32, 0.68):                              # insegne dietro e striscione davanti
        piano(s_est(k))
        F.piatto(IN, -7, 7, z0 - 1.55, z0 + 0.05, fine(t) + 0.27, ((0, 3 / 8), (1, 4 / 8)))
    for k in range(-2, 3):
        striscione(s_est(0.5 + k * 0.17), 3.6, t[0] - 0.25, t[1] - 0.08, t[1] + 0.82, 4 if k % 2 else 3)


def striscione(s, mezza, o, z0, z1, riga):
    """scritta dipinta su un parapetto curvo, che si legge dal campo."""
    n, k = 6, A.passo(s, o)
    p = [s + mezza / k * (1 - 2 * i / n) for i in range(n + 1)]          # da sinistra a destra per chi guarda dal campo
    for i, (a, b) in enumerate(zip(p, p[1:])):
        F.quad(IN, [(*Q(a, o), z0), (*Q(b, o), z0), (*Q(b, o), z1), (*Q(a, o), z1)],
               [(i / n, riga / 8), ((i + 1) / n, riga / 8), ((i + 1) / n, (riga + 1) / 8), (i / n, (riga + 1) / 8)])


def gradinata_posti(ss, t, mat, i):
    o, z = fila(t, i)
    F.striscia(mat, ss, [(o + 0.26, z + 0.27), (o + 0.24, z + 0.40), (o + 0.62, z + 0.38), (o + 0.72, z + 0.74), (o + 0.74, z + 0.34)], uv=POSTO)


def torretta(s):
    piano(s, 39.0)
    n = 10
    giro = [(1.5 * math.cos(a), 2.3 + 1.5 * math.sin(a)) for a in (math.pi * i / n for i in range(n + 1))] + [(1.5 * math.cos(a), -2.3 + 1.5 * math.sin(a)) for a in (math.pi + math.pi * i / n for i in range(n + 1))]
    kit._extrude(CE, [kit.P(x, 0, d) for x, d in giro], [kit.P(x, 9.2, d) for x, d in giro])
    kit._extrude(GI, [kit.P(x * 1.03, 8.5, d * 1.015) for x, d in giro], [kit.P(x * 1.03, 9.35, d * 1.015) for x, d in giro])
    for z in (2.0, 4.6, 7.0):
        kit.box(VE, -0.5, 0.5, z, z + 0.8, 3.72, 3.82)
    kit.box(RO, -0.6, 0.6, 0.1, 2.2, -3.83, -3.72)
    U.box(-1.5, 1.5, 0, 9.3, -3.6, 3.6)


# ---- tribuna centrale ---------------------------------------------------------------------------------------------------------------------
def tribuna_centrale():
    ss = tagli(ON, OS, 5, 8)
    o0, o1, z0, z1 = TETTO
    for m in (F, FAR):
        m.striscia(TT, ss, [(o0, z0), (o1, z1)], tile=4.0)
        m.striscia(SF, ss, [(o1, z1 - 1.3), (22.6, z1 - 1.35), (o0, z0 - 0.55)], tile=4.0)
        m.striscia(M("fascia"), ss, [(o0, z0 - 0.55), (o0, z0 + 0.1), (o0 + 0.15, z0 + 0.1), (o0 + 0.15, z0)])
        m.striscia(M("fascia"), ss, [(o1 - 0.15, z1), (o1 - 0.15, z1 + 0.12), (o1, z1 + 0.12), (o1, z1 - 1.3)])
    U.striscia(ss, [(o0, z0), (o1, z1)])
    for s, x in ((ON, 0.1), (OS, -0.1)):
        piano(s)
        kit.wedge(LG, x - 0.1, x + 0.1, [(o0, z0 - 0.55), (22.6, z1 - 1.35), (o1, z1 - 1.3), (o1, z1 + 0.12), (o0, z0 + 0.1)])
    for s in TELAI:                                     # i pilastri dietro, che portano la tettoia
        if ON - 0.5 < s < OS + 0.5:
            piano(s)
            kit.wedge(CE, -0.25, 0.25, [(22.35, 0), (23.4, 0), (23.2, z1 - 1.3), (22.35, z1 - 1.3)])
            kit.wedge(CE, -0.16, 0.16, [(22.4, 17.0), (22.4, 18.2), (22.4, z1 - 1.36), (16.0, 19.05), (16.0, 18.9)])
            U.box(-0.25, 0.25, 0, 19, 22.35, 23.4)
            kit.box(FE, -0.05, 0.05, z0 - 0.7, z0 - 0.55, o0 - 0.5, o0 + 0.1)
            kit.box(LG, -0.35, 0.35, z0 - 1.0, z0 - 0.62, o0 - 0.62, o0 - 0.2)            # fari sotto il bordo
    # i palchi chiusi in cima
    t = ALTO
    z = fila(t, 16)[1]
    bb = tagli(TRIB[0], TRIB[1], 3.5, 5.2)
    for a, b in zip(bb, bb[1:]):
        kit.frame[:] = [0, 0, 1, 0, 0, -1]
        m = (a + b) / 2
        piano(m)
        l = math.dist(Q(a, 19), Q(b, 19)) / 2
        oo = fila(t, 16)[0]
        kit.box(LG, -l, l, z - 0.2, z + 0.9, oo, oo + 0.15)
        kit.box(VE, -l, l, z + 0.9, z + 3.0, oo + 0.03, oo + 0.10)
        kit.box(BI, -l, l, z + 3.0, z + 3.3, oo - 0.25, fine(t) + 0.3)
        for x in (-l, 0, l):
            kit.box(BI, x - 0.05, x + 0.05, z + 0.9, z + 3.0, oo - 0.02, oo + 0.14)
        U.box(-l, l, z - 0.2, z + 3.3, oo, oo + 0.2)
    # gli uffici dietro
    k0, k1 = ON + (OS - ON) * 0.33, ON + (OS - ON) * 0.71
    bb = tagli(k0, k1, 4, 7)
    alto = 9.7
    for i, (a, b) in enumerate(zip(bb, bb[1:])):
        m = (a + b) / 2
        piano(m)
        l = math.dist(Q(a, 32), Q(b, 32)) / 2 + 0.02
        blocco(PL, -l, l, 0, alto, 23.5, 31.6)
        kit.box(CE, -l, l, alto, alto + 0.45, 23.4, 31.85)
        kit.box(CE, -l, l, 0, 0.7, 31.6, 31.68)
        for p in range(3):
            zz = 1.1 + p * 3.15
            n = 2
            for j in range(n):
                x = -l + 2 * l * (j + 0.5) / n
                porta_qui = p == 0 and i == len(bb) // 2 - 1
                w = l / n * 0.72
                kit.box(BI, x - w - 0.08, x + w + 0.08, (0.1 if porta_qui else zz - 0.08), zz + 1.68, 31.6, 31.66)
                kit.box(VE, x - w, x + w, (0.1 if porta_qui else zz), zz + 1.6, 31.62, 31.69)
                kit.box(BI, x - 0.03, x + 0.03, (0.1 if porta_qui else zz), zz + 1.6, 31.62, 31.73)
            kit.box(CE, -l, l, zz + 2.15, zz + 2.35, 31.6, 31.78)
        if i == len(bb) // 2 - 1:
            blocco(CE, -l, l, 3.0, 3.25, 31.6, 34.4)
            for x in (-l + 0.2, l - 0.2):
                blocco(CE, x - 0.15, x + 0.15, 0, 3.0, 34.0, 34.3)
            F.piatto(IN, -l + 0.2, l - 0.2, 3.27, 4.1, 34.38, ((0, 2 / 8), (1, 3 / 8)))
            kit.box(CE, -l + 0.15, l - 0.15, 3.25, 4.12, 34.25, 34.36)
    piano((ON + OS) / 2)                                # il nome sulla tettoia, verso il viale
    F.piatto(IN, -14, 14, z1 + 0.25, z1 + 3.0, o1 - 0.3, ((0, 7 / 8), (1, 1)))
    FAR.piatto(NE, -14.1, 14.1, z1 + 0.18, z1 + 3.07, o1 - 0.4, ((0, 0), (1, 1)), verso=-1)
    FAR.piatto(IN, -14, 14, z1 + 0.25, z1 + 3.0, o1 - 0.3, ((0, 7 / 8), (1, 1)))
    kit.box(NE, -14.1, 14.1, z1 + 0.18, z1 + 3.07, o1 - 0.45, o1 - 0.32)
    for x in (-12, -4, 4, 12):
        kit.tube(FE, (x, z1 + 2.6, o1 - 0.4), (x, z1 - 0.1, o1 - 2.2), 0.06, seg=5)


# ---- torri, pali, recinti --------------------------------------------------------------------------------------------------------------------
def torri_faro():
    for u, v in ((68.5, 71), (68, -72), (-79, 74), (-73, -83)):
        g = math.degrees(math.atan2(-v, -u))
        piano_uv(u, v, g)
        blocco(CE, -1.3, 1.3, 0, 0.7, -1.3, 1.3)
        kit.lathe(TF, 0, 0, 0.7, [(0, 0.62), (14, 0.5), (28, 0.38), (38.5, 0.28)], seg=12)
        U.box(-0.6, 0.6, 0, 30, -0.6, 0.6)
        for z in (14, 27):
            kit.cyl(FE, 0, 0, z, z + 0.12, 1.15, seg=12)
            for a in range(8):
                x, d = 1.1 * math.cos(a * math.pi / 4), 1.1 * math.sin(a * math.pi / 4)
                x2, d2 = 1.1 * math.cos((a + 1) * math.pi / 4), 1.1 * math.sin((a + 1) * math.pi / 4)
                kit.tube(FE, (x, z, d), (x, z + 1.1, d), 0.025, seg=4)
                kit.tube(FE, (x, z + 1.1, d), (x2, z + 1.1, d2), 0.025, seg=4)
        for x in (-0.22, 0.22):                         # scala alla marinara
            kit.tube(FE, (x, 2.5, -0.78), (x, 37, -0.50), 0.025, seg=4)
        for i in range(58):
            z = 2.8 + 0.6 * i
            d = -0.78 + 0.28 * (z - 2.5) / 34.5
            kit.box(FE, -0.22, 0.22, z, z + 0.03, d - 0.015, d + 0.015)
        FAR.piatto(LA, -2.9, 2.9, 38.3, 43.5, 0.2, ((0, 0), (1, 1)))
        FAR.piatto(TF, -2.9, 2.9, 38.3, 43.5, 0.1, ((0, 0), (1, 1)), verso=-1)
        for z in (38.2, 39.6, 41.0, 42.4):              # quattro file di fari
            kit.box(FE, -2.9, 2.9, z, z + 0.14, -0.1, 0.1)
            kit.box(FE, -2.9, 2.9, z - 0.05, z, -0.55, 0.0)
            for i in range(6):
                x = -2.4 + 4.8 * i / 5
                v0 = [kit.P(x + a * 0.34, z + 0.2 + b * 0.85 + 0.0, 0.25 - b * 0.22) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
                dietro = [kit.P(x + a * 0.2, z + 0.32 + b * 0.55, -0.12 - b * 0.1) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
                kit.add(TF, v0 + dietro, [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])
                e = 0.015
                n = [kit.P(x + a * 0.31, z + 0.24 + b * 0.78, 0.25 - b * 0.2 + e) for a, b in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
                F.quad(LA, n, [(0, 0.75), (1 / 6, 0.75), (1 / 6, 1), (0, 1)])
        for x in (-2.6, 2.6, 0):
            kit.box(FE, x - 0.07, x + 0.07, 38.2, 43.4, -0.18, -0.04)


def palo(z, h=3.2):
    """i fari piccoli in cima agli spalti, sul piano di lavoro."""
    kit.tube(FE, (0, z, 0.12), (0, z + h, 0.12), 0.05, 0.04, seg=6)
    kit.box(FE, -0.75, 0.75, z + h - 0.05, z + h + 0.03, 0.08, 0.16)
    for x in (-0.62, 0.62):
        kit.box(TF, x - 0.22, x + 0.22, z + h - 0.02, z + h + 0.34, -0.06, 0.12)
        F.piatto(LA, x - 0.2, x + 0.2, z + h, z + h + 0.32, -0.07, ((0, 0.75), (1 / 6, 1)), verso=-1)


def pali():
    z = fila(ALTO, 19)[1] + 1.35
    for i, s in enumerate(TELAI):
        if i % 3 == 1 and not ON - 1 < s < OS + 1:
            piano(s, fine(ALTO))
            palo(z)
    z = fila(E_ALTO, 17)[1] + 1.35
    for i in range(1, N_PUNT, 3):
        if abs(i - (N_PUNT - 1) / 2) > 1.5:
            piano(s_est(i / (N_PUNT - 1)), fine(E_ALTO))
            palo(z)


def recinto_pista():
    """la cancellata fra spalti e pista, coi cancelletti gialli."""
    ss = tagli(0, A.L, 3.2, 3.4)
    for i, (a, b) in enumerate(zip(ss, ss[1:])):
        m = (a + b) / 2
        if abs((m - RAMPA + A.L / 2) % A.L - A.L / 2) * A.passo(RAMPA, 0) < 3.6:
            continue
        est = m < S_NE or m > S_SE
        z = (E_BASSO[1] - 0.55) if est else BASSO[1] - BASSO[3] / 2
        piano(m, 0.18)
        l = math.dist(Q(a, 0.18), Q(b, 0.18)) / 2
        varco = i % 14 == 5
        mat = GI if varco else RH
        kit.box(mat, -l, -l + 0.06, z, z + 1.5, -0.03, 0.03)
        for h in (0.1, 0.75, 1.44):
            kit.box(mat, -l, l, z + h, z + h + 0.05, -0.02, 0.02)
        for k in range(1, 7 if varco else 4):
            x = -l + 2 * l * k / (7 if varco else 4)
            kit.box(mat, x - 0.015, x + 0.015, z + 0.1, z + 1.44, -0.012, 0.012)
        if varco:                                       # due scalini di cemento fino alla pista, col cancelletto aperto
            n = 5 if not est else 8
            h = (z - ZC) / n
            for k in range(n):
                kit.box(GR2, -0.8, 0.8, ZC, z - h * k, -0.18 - 0.3 * (k + 1), -0.18 - 0.3 * k)
            U.cuneo(-0.8, 0.8, [(-0.18 - 0.3 * n, ZC), (-0.18, ZC), (-0.18, z)])
        else:
            U.box(-l, l, z, z + 1.5, -0.03, 0.03)


PORTE = [(-52, 122, 19), (48, 122, 17), (-74, 107, 12), (68, 105, 12), (106, 40, 17), (106, -40, 17), (67, -107, 12), (40, -126, 15), (-45, -128, 18), (-85, -103, 8), (-104, 73, 9), (-119, 0, 12)]
CASOTTI = [(-30, 129), (24, 129), (77, 91), (99, 50), (99, -50), (78, -92), (17, -131), (-73, -109), (-99, -80), (-107, -64), (-112, -52), (-98, 79), (-116, 36)]


def cinta():
    """il muro di cinta, con gli ingressi ai tornelli, i casotti e il cancello grande davanti alla rampa."""
    porte = [(C.trova(*mondo(u, v)) % C.L, l) for u, v, l in PORTE]
    z, n = A.base(RAMPA)
    cancello = C.trova((z + n * 45).real, (z + n * 45).imag) % C.L
    occupati = [(s, l / 2) for s, l in porte] + [(cancello, 4.0)]
    ss = [C.L * i / 132 for i in range(132)]
    liberi = []
    ev = sorted((s - m, s + m) for s, m in occupati)
    for (a0, a1), (b0, _) in zip(ev, ev[1:] + [(ev[0][0] + C.L, 0)]):
        n = max(1, math.ceil((b0 - a1) / 6.0))
        liberi += [(a1 + (b0 - a1) * i / n, a1 + (b0 - a1) * (i + 1) / n) for i in range(n)]
    for a, b in liberi:
        piano((a + b) / 2, 0, C)
        l = math.dist(C.q(a, 0), C.q(b, 0)) / 2 + 0.03
        blocco(MU, -l, l, -0.3, 2.9, -0.15, 0.15)
        for d in (-1, 1):
            FAR.piatto(MU, -l, l, 0.0, 3.05, d * 0.15, ((a / 5, 0), (b / 5, 0.6)), verso=d)
        FAR.quad(MU, [kit.P(-l, 3.05, 0.15), kit.P(l, 3.05, 0.15), kit.P(l, 3.05, -0.15), kit.P(-l, 3.05, -0.15)])
        kit.box(CE, -l, l, 2.9, 3.05, -0.22, 0.22)
        kit.box(CE, -l, -l + 0.35, -0.2, 2.9, -0.22, 0.22)
    for s, largo in porte:
        piano(s, 0, C)
        w = largo / 2
        kit.box(CE, -w, w, 3.0, 3.35, -2.4, 2.6)
        kit.box(RO, -w, w, 3.05, 3.9, 2.6, 2.72)
        k = max(2, round(largo / 2.4))
        for i in range(k + 1):
            x = -w + 0.2 + (largo - 0.4) * i / k
            blocco(CE, x - 0.15, x + 0.15, 0, 3.0, -2.0, 2.2)
        for i in range(k):
            x0, x1 = -w + 0.35 + (largo - 0.4) * i / k, -w + 0.05 + (largo - 0.4) * (i + 1) / k
            aperto = i == k // 2
            if not aperto:
                for h in np.arange(0.25, 2.5, 0.28):
                    kit.box(RO, x0, x1, h, h + 0.05, 0.0, 0.05)
                U.box(x0, x1, 0, 2.6, -0.05, 0.1)
            kit.box(FE, x0, x0 + 0.08, 0, 2.6, -0.04, 0.09)
            kit.box(FE, x0, x1, 2.55, 2.65, -0.04, 0.09)
        q = min(w - 0.3, 4.2)
        F.piatto(IN, -q, q, 3.08, 3.87, 2.74, ((0, 1 / 8), (1, 2 / 8)))
    for l in (-1, 1):                                   # cancello grande, con le ante aperte in dentro
        piano(cancello, 0, C)
        blocco(CE, l * 4.0 - 0.35, l * 4.0 + 0.35, 0, 3.6, -0.35, 0.35)
        kit.box(GI, l * 4.0 - 0.42, l * 4.0 + 0.42, 3.6, 3.8, -0.42, 0.42)
        for h in (0.15, 1.3, 2.7):
            kit.box(FE, l * 3.62 - 0.03, l * 3.62 + 0.03, h, h + 0.08, -4.0, -0.3)
        for k in range(16):
            d = -0.35 - 3.6 * k / 15
            kit.box(FE, l * 3.62 - 0.02, l * 3.62 + 0.02, 0.15, 2.75, d - 0.02, d + 0.02)
        U.box(l * 3.62 - 0.05, l * 3.62 + 0.05, 0, 2.8, -4.0, -0.3)
    for i, (u, v) in enumerate(CASOTTI):
        s = C.trova(*mondo(u, v))
        if min(abs((s - p + C.L / 2) % C.L - C.L / 2) - m for p, m in occupati) < 2.5:
            continue
        piano(s, -2.4, C)
        blocco(BI, -1.7, 1.7, 0, 2.9, -1.7, 1.7)
        kit.box(CE, -1.95, 1.95, 2.9, 3.1, -1.95, 1.95)
        kit.box(VE, -0.9, 0.9, 1.1, 2.0, -1.74, -1.68)
        kit.box(FE, 1.68, 1.74, 0.1, 2.1, -0.45, 0.45)
        F.piatto(IN, -1.5, 1.5, 2.25, 2.7, -1.73, ((0, 0), (1, 1 / 8)), verso=-1)


STRADA = [(-258.3, -227.0), (-198.3, -215.1), (-144.5, -202.8), (-27.3, -180.0), (90.8, -161.2), (209.3, -144.0)]   # asse della strada del gioco dal centro del campo
CIGLIO = 5.2


def _strada(x):
    return float(np.interp(x, [p[0] for p in STRADA], [p[1] for p in STRADA])) + CIGLIO


def fuori_cinta(s):
    """quanto asfalto c'è fuori dal muro: 11 m di viale, e a sud fino alla strada."""
    (x, y), n = C.q(s, 0), C.base(s)[1]
    g = math.degrees(math.atan2(n.imag, n.real))
    if not -122 < g < -50:
        return 11.0
    d = next((d for d in np.arange(5, 110, 0.25) if y + n.imag * d < _strada(x + n.real * d)), 11.0)
    return float(d)


def suoli():
    rs = (RAMPA - 3.0 / A.passo(RAMPA, 10), RAMPA + 3.0 / A.passo(RAMPA, 10))
    tt = sorted(set(tagli(S_SE - A.L, S_NE, 6, 8) + tagli(S_NE, rs[0], 6, 8) + list(rs) + tagli(rs[1], S_SE, 6, 8)))

    def al_muro(s, o):
        """punto sul muro di cinta lungo la normale di s."""
        z, n = A.base(s)
        i = np.abs(np.angle((C.z[:-1] - z) / n)).argmin()
        return C.z[i].real, C.z[i].imag
    for a, b in zip(tt, tt[1:]):
        rampa = a >= rs[0] - 1e-6 and b <= rs[1] + 1e-6
        est = b <= S_NE + 1e-6
        ovest = ON < (a + b) / 2 < OS
        o0 = 6.0 if est else 4.0
        o1 = 46.0 if est else 27.0
        pa, pb = al_muro(a, 0), al_muro(b, 0)
        largo = min(math.dist(Q(a, 0), pa), math.dist(Q(b, 0), pb))
        o1 = min(o1, largo - 2)
        fuori = AS if ovest or est else TE
        if rampa:                                       # la rampa per i mezzi, dal piazzale alla pista
            o9 = 21.0
            for m in (F, FAR):
                m.quad(PV, [(*Q(a, -0.3), ZC + 0.015), (*Q(a, o9), ALT), (*Q(b, o9), ALT), (*Q(b, -0.3), ZC + 0.015)])
            U.quad([(*Q(a, -0.3), ZC), (*Q(a, o9), ALT), (*Q(b, o9), ALT), (*Q(b, -0.3), ZC)])
            p = [(*Q(a, o9), ALT), (*pa, ALT), (*pb, ALT), (*Q(b, o9), ALT)]
            F.quad(AS, p), FAR.quad(AS, p), U.quad(p)
            continue
        p = [(*Q(a, o0), ALT), (*Q(a, o1), ALT), (*Q(b, o1), ALT), (*Q(b, o0), ALT)]
        q = [p[1], (*pa, ALT), (*pb, ALT), p[2]]
        for m in (F, FAR):
            m.quad(PV, p)
            m.quad(fuori, q)
        U.quad(p), U.quad(q)
    for l, s in ((-1, rs[0]), (1, rs[1])):              # muretti della rampa
        piano(s)
        prof = [(0.0, ZC - 0.2), (21.0, -0.3), (21.0, 1.0), (13.2, 1.0), (4.0, 1.0), (0.0, -1.5)]
        kit.wedge(MU, min(0, l * 0.25), max(0, l * 0.25), prof)
        U.cuneo(min(0, l * 0.25), max(0, l * 0.25), [(0.0, ZC - 0.2), (21.0, -0.3), (21.0, 1.0), (4.0, 1.0), (0.0, -1.5)])
    # il viale attorno e il parcheggio fino alla strada
    n = 110
    est = [C.L * i / n for i in range(n + 1)]
    for a, b in zip(est, est[1:]):
        da, db = fuori_cinta(a), fuori_cinta(b)
        if abs(da - db) > 12:
            db = da = min(da, db)
        p = [(*C.q(a, 0), 0.06), (*C.q(a, da), 0.06), (*C.q(b, db), 0.06), (*C.q(b, 0), 0.06)]
        F.quad(AS, p), FAR.quad(AS, p), U.quad(p)
    # le strisce dei posti auto, parallele alla strada
    i = 2
    g = math.atan2(STRADA[4][1] - STRADA[3][1], STRADA[4][0] - STRADA[3][0])
    c, e = math.cos(g), math.sin(g)
    base = (STRADA[3][0], STRADA[3][1] + CIGLIO)
    punto = lambda x, y: (base[0] + x * c - y * e, base[1] + x * e + y * c)

    def libero(x, y):
        w = punto(x, y)
        s = C.trova(*w)
        (qx, qy), nn = C.q(s, 0), C.base(s)[1]
        d = (w[0] - qx) * nn.real + (w[1] - qy) * nn.imag
        return 7.5 < d < fuori_cinta(s) - 1.5
    for y0 in (4.0, 9.2, 21.0, 26.2):
        for k in range(-36, 60):
            x = 2.5 * k
            if all(libero(x + a, y0 + b) for a in (0, 2.5) for b in (0, 5.0)):
                F.quad(RI, [(*punto(x - 0.05, y0), 0.075), (*punto(x + 0.05, y0), 0.075), (*punto(x + 0.05, y0 + 5.0), 0.075), (*punto(x - 0.05, y0 + 5.0), 0.075)])


def traliccio():
    """l'antenna bianca e rossa accanto alla tribuna centrale."""
    piano_uv(-108, 57, 0)
    h, n = 58.0, 15
    m = lambda z: 3.2 * (1 - z / h) + 0.45
    zz = [h * (1 - (1 - i / n) ** 1.25) for i in range(n + 1)]
    for i, (a, b) in enumerate(zip(zz, zz[1:])):
        mat = (RO, BI)[i // 2 % 2]
        c0 = [(x * m(a), a, d * m(a)) for x, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        c1 = [(x * m(b), b, d * m(b)) for x, d in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for k in range(4):
            j = (k + 1) % 4
            kit.tube(mat, c0[k], c1[k], 0.10 if i < 8 else 0.07, seg=5)
            kit.tube(mat, c0[k], c1[j], 0.045, seg=4)
            kit.tube(mat, c0[j], c1[k], 0.045, seg=4)
            kit.tube(mat, c1[k], c1[j], 0.045, seg=4)
    for z in (38.0, 48.0):
        kit.box(FE, -2.0, 2.0, z, z + 0.12, -2.0, 2.0)
        for a in range(6):
            x, d = 2.0 * math.cos(a * math.pi / 3), 2.0 * math.sin(a * math.pi / 3)
            kit.box(BI, x - 0.16, x + 0.16, z + 0.3, z + 2.4, d - 0.16, d + 0.16)
    kit.tube(RO, (0, h, 0), (0, h + 7, 0), 0.10, 0.03, seg=6)
    U.box(-3.6, 3.6, 0, 20, -3.6, 3.6)


def immagini():
    out = scultura.pietre_texture("lecce_sta_", 1966, {
        CE: ("colature", 256, 0.16, (0.34, 0.32, 0.29)), MU: ("colature", 256, 0.14, (0.50, 0.45, 0.36)), PL: ("rumore", 256, 0.07, 0.003),
        GR: ("rumore", 256, 0.14, 0.012), SO: ("rumore", 256, 0.12, 0.010), P1: ("rumore", 256, 0.10, 0.05), P2: ("rumore", 256, 0.10, 0.05),
        PI: ("rumore", 256, 0.09, 0.004), AS: ("rumore", 256, 0.12, 0.03), TE: ("rumore", 256, 0.16, 0.03), PV: ("rumore", 256, 0.12, 0.012),
        **{m: ("rumore", 64, 0.04, 0.0) for m in (FE, RH, BI, TF, GI, RO, NE, VE, LG, M("fascia"))},
        YE: ("rumore", 128, 0.14, 0.02), GR2: ("rumore", 128, 0.10, 0.01), M("fascia_rossa"): ("colature", 128, 0.12, (0.42, 0.12, 0.12))})
    for m, n in DISEGNI.items():
        f = os.path.join(kit.HERE, "textures", f"lecce_sta_{n}.png")
        im = bpy.data.images.load(f, check_existing=True)
        im.reload()
        out[m] = im
    return out


def main():
    bozza = "bozza" in sys.argv
    COL[M("fascia")] = (0.78, 0.77, 0.73)
    kit.COLORS[YE], kit.COLORS[GR], kit.COLORS[SO] = COL[YE], COL[GR], COL[SO]
    kit.COLORS.update({m: c for m, c in COL.items() if m not in kit.COLORS})
    kit.start()
    for m in list(bpy.data.materials):
        bpy.data.materials.remove(m)
    passi = (campo, bordocampo, suoli, anello_basso, ringhiera_corridoio, anello_alto, tribuna_est, tribuna_centrale, torri_faro, pali, recinto_pista, cinta, traliccio)
    for f in passi:
        a = len(F.f), sum(len(q[1]) for q in kit.parts.values()), len(U.f)
        f()
        print("   %-18s fogli %6d  solidi %6d  urti %5d" % (f.__name__, len(F.f) - a[0], sum(len(q[1]) for q in kit.parts.values()) - a[1], len(U.f) - a[2]))
    img = immagini()
    ob = kit.build(ID)
    scultura.vesti(ob, img)
    fogli = F.oggetto(ID + "_fogli", kit.collection(), img)
    for c, o in (("Lontano", FAR), ("Collider", U)):
        cc = bpy.data.collections.get(c)
        if not cc:
            cc = bpy.data.collections.new(c)
            bpy.context.scene.collection.children.link(cc)
        for x in list(cc.objects):
            bpy.data.objects.remove(x)
        cc.hide_render = True
        if o is FAR:
            FAR.oggetto(ID + "_da_lontano", cc, img)
        else:
            me = bpy.data.meshes.new(ID + "_collisioni")
            me.from_pydata(U.v, [], U.f)
            me.update()
            x = bpy.data.objects.new(ID + "_collisioni", me)
            x["versi_giusti"] = True
            cc.objects.link(x)
    fogli["lod1_via"] = ",".join(sorted(set(F.m) | {MU, NE, RH, GR2}))
    ob["lod1_fermi"] = ",".join((CE, PL, RO, GI))
    ob["lod1_min"] = 3.0
    print(f"{ID}: {kit.triangles()} triangoli, da lontano {len(FAR.f) * 2}, collisioni {sum(len(f) - 2 for f in U.f)}")
    kit.save()


main()
