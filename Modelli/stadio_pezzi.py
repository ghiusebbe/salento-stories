"""
Pezzi comuni degli stadi di paese, con le tribune dritte (nati con quello di Nardò): fogli con le loro UV, collisioni, gradinate coi
seggiolini, campo, porte, panchine, rete di recinzione, torri faro.

Si lavora sempre sul piano di kit (kit.frame): x lungo il lato, d in fuori dal campo, z in alto. `lato(x, y, gradi)` lo mette.
La ricetta dice colori e misure: vedi Modelli/nardo_stadio.py. Lo stadio di Lecce è una curva continua e ha i suoi.
"""
import math
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit

COL, TILE = {}, {}
POSTO = [(0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1)]     # foglio dei seggiolini: bordo davanti, seduta, schienale, retro


def lato(x, y, gradi):
    """piano di lavoro con l'origine in (x, y): d guarda verso `gradi` (0 = est, 90 = nord), x sta a sinistra di chi guarda in fuori."""
    a = math.radians(gradi)
    c, s = round(math.cos(a), 12), round(math.sin(a), 12)
    kit.frame[:] = [x, y, -s, c, c, s]


class Fogli:
    """facce con verso e UV decise dalla ricetta."""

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

    def piano(self, mat, u0, u1, v0, v1, z):
        """rettangolo in terra, in coordinate del modello."""
        self.quad(mat, [(u0, v0, z), (u1, v0, z), (u1, v1, z), (u0, v1, z)])

    def stendi(self, mat, x0, x1, prof, uv=None, lu=None):
        """profilo [(d, z)...] steso da x0 a x1: guarda in alto e verso il campo se il profilo va in fuori e in su."""
        t = TILE.get(mat, 4.0)
        base = 0.0
        for k, ((d0, z0), (d1, z1)) in enumerate(zip(prof, prof[1:])):
            alto = base + math.dist((d0, z0), (d1, z1))
            v0, v1 = uv[k] if uv else (base / t, alto / t)
            a, b = lu if lu else (x0 / t, x1 / t)
            self.quad(mat, [kit.P(x0, z0, d0), kit.P(x0, z1, d1), kit.P(x1, z1, d1), kit.P(x1, z0, d0)], [(a, v0), (a, v1), (b, v1), (b, v0)])
            base = alto

    def piatto(self, mat, x0, x1, z0, z1, d, uv=None, verso=1):
        """rettangolo in piedi che guarda verso +d (verso = 1) o verso il campo (-1), dritto per chi lo legge."""
        if uv is None:
            t = TILE.get(mat, 4.0)
            uv = ((x0 / t, z0 / t), (x1 / t, z1 / t))
        (u0, v0), (u1, v1) = uv
        p = [kit.P(x0, z0, d), kit.P(x1, z0, d), kit.P(x1, z1, d), kit.P(x0, z1, d)]
        if verso < 0:
            p = [p[1], p[0], p[3], p[2]]
        self.quad(mat, p, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])

    def scatola(self, mat, x0, x1, z0, z1, d0, d1, sopra=None):
        """scatola leggera per il modello da lontano: quattro lati e il tetto."""
        self.piatto(mat, x0, x1, z0, z1, d1)
        self.piatto(mat, x0, x1, z0, z1, d0, verso=-1)
        for x, v in ((x0, 0), (x1, 1)):
            p = [kit.P(x, z0, d0), kit.P(x, z0, d1), kit.P(x, z1, d1), kit.P(x, z1, d0)]
            t = TILE.get(mat, 4.0)
            self.quad(mat, p[::-1] if v else p, [(0, z0 / t), ((d1 - d0) / t, z0 / t), ((d1 - d0) / t, z1 / t), (0, z1 / t)][::-1 if v else 1])
        self.stendi(sopra or mat, x0, x1, [(d0, z1), (d1, z1)])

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


class Urti:
    """le collisioni, col verso giusto."""

    def __init__(self):
        self.v, self.f = [], []

    def quad(self, p, doppia=False):
        o = len(self.v)
        self.v += p
        self.f.append(list(range(o, o + len(p))))
        if doppia:
            self.quad(p[::-1])

    def piano(self, u0, u1, v0, v1, z):
        self.quad([(u0, v0, z), (u1, v0, z), (u1, v1, z), (u0, v1, z)])

    def stendi(self, x0, x1, prof, doppia=False):
        for (d0, z0), (d1, z1) in zip(prof, prof[1:]):
            self.quad([kit.P(x0, z0, d0), kit.P(x0, z1, d1), kit.P(x1, z1, d1), kit.P(x1, z0, d0)], doppia)

    def box(self, x0, x1, z0, z1, d0, d1):
        v = [kit.P(x, z, d) for d in (d0, d1) for z in (z0, z1) for x in (x0, x1)]
        for q in ([0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]):
            self.quad([v[i] for i in q[::-1]])

    def cuneo(self, x0, x1, prof):
        """profilo convesso (d, z) antiorario (d a destra, z in alto), da x0 a x1."""
        n = len(prof)
        a, b = [kit.P(x0, z, d) for d, z in prof], [kit.P(x1, z, d) for d, z in prof]
        self.quad(a)
        self.quad(b[::-1])
        for i in range(n):
            j = (i + 1) % n
            self.quad([a[j], a[i], b[i], b[j]])


F, FAR, U = Fogli(), Fogli(), Urti()
CE = FE = BI = GI = RO = NE = TF = LA = RH = GR = SO = RI = CA = None      # i materiali comuni: li decide la ricetta


def materiali(**m):
    globals().update(m)


def blocco(mat, x0, x1, z0, z1, d0, d1, lontano=False):
    kit.box(mat, x0, x1, z0, z1, d0, d1)
    U.box(x0, x1, z0, z1, d0, d1)
    if lontano:
        FAR.scatola(mat, x0, x1, z0, z1, d0, d1)


# ---- gradinate ------------------------------------------------------------------------------------------------------------------
class Spalto:
    """una gradinata dritta: d0, z0 = piede della prima alzata; pedata, alzata, file."""

    def __init__(self, x0, x1, d0, z0, pedata, alzata, file):
        self.x0, self.x1, self.d0, self.z0, self.p, self.a, self.n = x0, x1, d0, z0, pedata, alzata, file

    def d(self, i):
        return self.d0 + self.p * i

    def z(self, i):
        """quota della pedata della fila i (-1 = il piano da cui si parte)."""
        return self.z0 + self.a * (i + 1)

    def pezzi(self, i, vuoti):
        """tratti pieni della fila i: vuoti = [(x0, x1, prima fila, ultima fila)]."""
        t = [(self.x0, self.x1)]
        for a, b, i0, i1 in vuoti:
            if i0 <= i <= i1:
                t = [q for x, y in t for q in ((x, min(y, a)), (max(x, b), y)) if q[1] - q[0] > 0.05]
        return t

    def gradoni(self, mat, sotto, bocche, scale, mat_scale):
        for i in range(self.n):
            d, z = self.d(i), self.z(i)
            for a, b in self.pezzi(i, bocche):
                F.stendi(mat, a, b, [(d, z - self.a), (d, z), (d + self.p, z)])
                if sotto:
                    F.stendi(sotto, a, b, [(d + self.p + 0.12, z - 0.14), (d + 0.12, z - 0.14), (d + 0.12, z - self.a - 0.14)])
            for a, b, i0, i1, m in scale:                       # ogni gradone spezzato in due, dipinto
                if i0 <= i <= i1:
                    m = m or mat_scale
                    h, e = self.a / 2, 0.006
                    p0 = d - self.p * 0.5
                    F.stendi(m, a, b, [(p0, z - self.a + e), (p0, z - h), (d - e, z - h), (d - e, z + e), (d + self.p * 0.5, z + e)])
                    for x, s in ((a, 1), (b, -1)):              # i fianchi del mezzo gradino
                        q = [kit.P(x, z - self.a, p0), kit.P(x, z - h, p0), kit.P(x, z - h, d), kit.P(x, z - self.a, d)]
                        F.quad(m, q if s > 0 else q[::-1], [(0, 0), (0, 0.1), (0.15, 0.1), (0.15, 0)])

    def urti(self, bocche):
        """piani inclinati a mezza alzata: ci si cammina senza saltellare."""
        tagli = sorted({self.x0, self.x1} | {q for b in bocche for q in b[:2]})
        for a, b in zip(tagli, tagli[1:]):
            vuote = [(i0, i1) for p, q, i0, i1 in bocche if p <= (a + b) / 2 <= q]
            file = [[i for i in range(self.n) if not any(i0 <= i <= i1 for i0, i1 in vuote)]]
            if vuote:
                file = [[i for i in file[0] if i < vuote[0][0]], [i for i in file[0] if i > vuote[0][1]]]
            for g in file:
                if g:
                    i, j = g[0], g[-1]
                    primo = [(self.d(i) - self.p / 2, self.z(i - 1)), (self.d(i), self.z(i))] if i == 0 else [(self.d(i), self.z(i - 1) - 0.1), (self.d(i), self.z(i))]
                    U.stendi(a, b, primo + [(self.d(j), self.z(j)), (self.d(j) + self.p, self.z(j))])
                    U.stendi(a, b, [(self.d(j) + self.p, self.z(j) - 0.45), (self.d(i) + 0.2, self.z(i) - 0.45)])

    def posti(self, vuoti, colore, passo=0.5):
        """seggiolini: colore(i, x) dà il materiale di ogni posto, o None."""
        pr = self.p - 0.67
        prof = [(0.14 + pr, 0.25), (0.12 + pr, 0.38), (0.48 + pr, 0.36), (0.58 + pr, 0.70), (0.62 + pr, 0.34)]
        quanti = 0
        for i in range(self.n):
            d, z = self.d(i), self.z(i)
            for a, b in self.pezzi(i, vuoti):
                n = int((b - a - 0.04) / passo)
                x0 = (a + b - n * passo) / 2
                c = [colore(i, x0 + (k + 0.5) * passo) for k in range(n)]
                k = 0
                while k < n:
                    j = k
                    while j < n and c[j] == c[k]:
                        j += 1
                    if c[k]:
                        F.stendi(c[k], x0 + k * passo, x0 + j * passo, [(d + e, z + h) for e, h in prof], POSTO, (k / 4, j / 4))
                        quanti += j - k
                    k = j
        return quanti

    def fianco(self, mat, x, spesso=0.12):
        """la testa dei gradoni: il profilo a scalini, pieno."""
        prof = [(self.d0, self.z0 - 0.30), (self.d(self.n), self.z(self.n - 1) - 0.45), (self.d(self.n), self.z(self.n - 1) + 0.01)]
        for i in reversed(range(self.n)):
            prof += [(self.d(i), self.z(i) + 0.01), (self.d(i), self.z(i - 1) + 0.01)]
        kit.wedge(mat, x - spesso / 2, x + spesso / 2, prof)

    def ringhiera_fianco(self, x, mat, da=0, a=None, alto=1.0, spesso=0.05):
        """balaustra di lamiera lungo la pendenza."""
        a = self.n if a is None else a
        d0, z0, d1, z1 = self.d(da), self.z(da), self.d(a), self.z(a - 1)
        prof = [(d0 - 0.1, z0 - self.a), (d1, z1 - 0.05), (d1, z1 + alto), (d0 - 0.1, z0 + alto - self.a)]
        kit.wedge(mat, x - spesso / 2, x + spesso / 2, prof)
        U.cuneo(x - spesso / 2, x + spesso / 2, prof)


def scalinata(mat, x0, x1, d0, z0, d1, z1, alzata=0.175, lastra=0.2):
    """rampa dritta da (d0, z0) in basso a (d1, z1) in alto: gradini veri, collisione a piano inclinato."""
    n = max(2, round((z1 - z0) / alzata))
    p, h = (d1 - d0) / n, (z1 - z0) / n
    s = 1 if p > 0 else -1
    for i in range(n):
        a = d0 + p * i
        kit.box(mat, x0, x1, max(z0 - 0.02, z0 + h * (i + 1) - h - lastra), z0 + h * (i + 1), *sorted((a, a + p + 0.02 * s)))
    prof = [(d0 - p / 2, z0 - 0.3), (d1, z1 - 0.3), (d1, z1), (d0 - p / 2, z0)]
    U.cuneo(x0, x1, prof if s > 0 else prof[::-1])


def corrimano(mat, punti, alto=1.0, r=0.022, passo=1.5, mezzo=True, urto=True):
    """ringhiera di tubo lungo una spezzata di punti (x, z, d) ai piedi."""
    for (x0, z0, d0), (x1, z1, d1) in zip(punti, punti[1:]):
        l = math.dist((x0, z0, d0), (x1, z1, d1))
        n = max(1, round(l / passo))
        for h in (alto, alto * 0.55) if mezzo else (alto,):
            kit.tube(mat, (x0, z0 + h, d0), (x1, z1 + h, d1), r, seg=5)
        for i in range(n + 1):
            t = i / n
            p = [a + (b - a) * t for a, b in zip((x0, z0, d0), (x1, z1, d1))]
            kit.tube(mat, tuple(p), (p[0], p[1] + alto, p[2]), r, seg=4)
        if urto:
            U.quad([kit.P(x0, z0, d0), kit.P(x1, z1, d1), kit.P(x1, z1 + alto, d1), kit.P(x0, z0 + alto, d0)], True)


# ---- campo ------------------------------------------------------------------------------------------------------------------------
def campo(prati, cu, cv, mezzo_l, mezzo_w, bordo, strisce, z=0.06):
    """campo lungo u: bordo = (u0, u1, v0, v1) del prato."""
    u0, u1, v0, v1 = bordo
    for i in range(strisce):
        a, b = u0 + (u1 - u0) * i / strisce, u0 + (u1 - u0) * (i + 1) / strisce
        for m in (F, FAR):
            m.piano(prati[i % 2], a, b, v0, v1, z)
    U.piano(u0, u1, v0, v1, z - 0.02)
    w = 0.06
    p = lambda u, v, h: (cu + u, cv + v, z + h)

    def riga(a0, b0, a1, b1, arco=0.0):
        l = math.dist((a0, b0), (a1, b1))
        x, y = -(b1 - b0) / l * w, (a1 - a0) / l * w
        k = (a1 - a0) / l * w, (b1 - b0) / l * w
        if max(l, arco) > 5:
            FAR.quad(RI, [p(a0 - x * 1.6, b0 - y * 1.6, 0.03), p(a1 - x * 1.6, b1 - y * 1.6, 0.03), p(a1 + x * 1.6, b1 + y * 1.6, 0.03), p(a0 + x * 1.6, b0 + y * 1.6, 0.03)])
        F.quad(RI, [p(a0 - x - k[0], b0 - y - k[1], 0.012), p(a1 - x + k[0], b1 - y + k[1], 0.012), p(a1 + x + k[0], b1 + y + k[1], 0.012), p(a0 + x - k[0], b0 + y - k[1], 0.012)])

    def arco(a, b, r, g0, g1, n):
        t = [math.radians(g0 + (g1 - g0) * i / n) for i in range(n + 1)]
        for x, y in zip(t, t[1:]):
            riga(a + r * math.cos(x), b + r * math.sin(x), a + r * math.cos(y), b + r * math.sin(y), r)
    L, W = mezzo_l, mezzo_w
    for q in ((-L, -W, L, -W), (L, -W, L, W), (L, W, -L, W), (-L, W, -L, -W), (0, -W, 0, W)):
        riga(*q)
    arco(0, 0, 9.15, 0, 360, 40)
    for s in (-1, 1):
        for mezza, lungo in ((20.16, 16.5), (9.16, 5.5)):
            x = s * (L - lungo)
            riga(s * L, -mezza, x, -mezza)
            riga(x, -mezza, x, mezza)
            riga(x, mezza, s * L, mezza)
        t = math.degrees(math.acos(5.5 / 9.15))
        g = 180 if s > 0 else 0
        arco(s * (L - 11), 0, 9.15, g - t, g + t, 12)
        for c in (-1, 1):
            g = {(1, 1): 180, (-1, 1): 270, (-1, -1): 0, (1, -1): 90}[s, c]
            arco(s * L, c * W, 1.0, g, g + 90, 5)
            lato(cu + s * L, cv + c * W, 90)
            kit.tube(GI, (0, z, 0), (0, z + 1.5, 0), 0.02, seg=5)
            kit.prism(RO, [(0, z + 1.1), (0.45, z + 1.3), (0, z + 1.5)], -0.006, 0.006)
    for a in (-(L - 11), 0, L - 11):
        F.quad(RI, [p(a + 0.14 * math.cos(q), 0.14 * math.sin(q), 0.013) for q in (math.pi * i / 4 for i in range(8))])
    for s in (-1, 1):
        lato(cu + s * L, cv, 0 if s > 0 else 180)
        porta(z)


def porta(z):
    for x in (-3.72, 3.72):
        kit.tube(BI, (x, z, 0), (x, z + 2.5, 0), 0.06, seg=8)
        U.box(x - 0.06, x + 0.06, z, z + 2.5, -0.06, 0.06)
        FAR.piatto(BI, x - 0.07, x + 0.07, z, z + 2.5, 0.06), FAR.piatto(BI, x - 0.07, x + 0.07, z, z + 2.5, -0.06, verso=-1)
        kit.tube(FE, (x, z + 2.5, 0), (x, z + 2.3, 1.0), 0.025, seg=5)
        kit.tube(FE, (x, z + 2.3, 1.0), (x, z, 2.0), 0.025, seg=5)
    kit.tube(BI, (-3.78, z + 2.5, 0), (3.78, z + 2.5, 0), 0.06, seg=8)
    filo = lambda a, b: kit.tube(BI, a, b, 0.008, seg=3)
    prof = [(0, 2.5), (1.0, 2.3), (2.0, 0.0)]
    for i in range(1, 20):
        x = -3.72 + 7.44 * i / 20
        for a, b in zip(prof, prof[1:]):
            filo((x, z + a[1], a[0]), (x, z + b[1], b[0]))
    for d, h in ((0.5, 2.4), (1.0, 2.3), (1.2, 1.84), (1.4, 1.38), (1.6, 0.92), (1.8, 0.46), (2.0, 0.02)):
        filo((-3.72, z + h, d), (3.72, z + h, d))
    for x in (-3.72, 3.72):
        for h in (0.45, 0.9, 1.35, 1.8):
            filo((x, z + h, 0), (x, z + h, 2.0 - h * 0.435))
        for d in (0.4, 0.8, 1.2, 1.6):
            filo((x, z, d), (x, z + (2.4 if d < 1 else (2 - d) * 2.3), d))


def panchina(x, lungo, z, guscio, costole, fianchi):
    """panchina coperta col guscio curvo, aperta verso il campo (-d)."""
    h = lungo / 2
    arco = [(1.3, 0.0), (1.3, 0.9)] + [(0.2 + 1.1 * math.cos(a), 0.9 + 1.25 * math.sin(a)) for a in (math.radians(145 * i / 8) for i in range(1, 9))]
    interno = [(0.2 + (d - 0.2) * 0.95, q * 0.97) for d, q in arco]
    kit.wedge(guscio, x - h, x + h, [(d, z + q) for d, q in arco + interno[::-1]])
    n = max(2, round(lungo / 1.4))
    for i in range(n + 1):
        c = x - h + lungo * i / n
        est, den = ([(0.2 + (d - 0.2) * k, q * h1) for d, q in arco] for k, h1 in ((1.04, 1.015), (0.975, 0.985)))
        kit.wedge(costole, c - 0.035, c + 0.035, [(d, z + q) for d, q in est + den[::-1]])
    for c in (x - h, x + h):
        kit.wedge(fianchi, c - 0.02, c + 0.02, [(d, z + q) for d, q in interno] + [(0.0, z + 1.0), (0.0, z)])
    kit.box(FE, x - h + 0.1, x + h - 0.1, z + 0.38, z + 0.44, 0.5, 1.0)
    m = int(lungo / 0.55)
    for i in range(m):
        c = x - h + 0.28 + (lungo - 0.56) * i / (m - 1)
        kit.box(RO, c - 0.22, c + 0.22, z + 0.44, z + 0.50, 0.5, 0.95)
        kit.box(RO, c - 0.22, c + 0.22, z + 0.50, z + 1.0, 0.95, 1.02)
    U.box(x - h, x + h, z, z + 2.1, 0.95, 1.3)


def rete(x0, x1, z, alto=2.5, piega=0.35, passo=1.98, maglia=(0.16, 0.20), varchi=(), cancello=None):
    """rete elettrosaldata su paletti, piegata in cima verso il pubblico (+d). varchi = [(x0, x1)] aperti, con le ante `cancello` spalancate in fuori."""
    tratti = [(x0, x1)]
    for a, b in varchi:
        tratti = [q for s, t in tratti for q in ((s, min(t, a)), (max(s, b), t)) if q[1] - q[0] > 0.05]
    gin = alto - 0.4
    for a, b in tratti:
        kit.box(CE, a, b, z - 0.05, z + 0.16, -0.10, 0.10)
        n = max(1, round((b - a) / passo))
        for i in range(n + 1):
            x = a + (b - a) * i / n
            kit.box(FE, x - 0.03, x + 0.03, z + 0.1, z + gin, -0.03, 0.03)
            kit.wedge(FE, x - 0.03, x + 0.03, [(-0.03, z + gin), (0.03, z + gin - 0.03), (piega + 0.03, z + alto), (piega - 0.03, z + alto)])
        w = 0.006
        h = 0.18
        while h < gin:
            for v in (1, -1):
                F.piatto(RH, a, b, z + h - w, z + h + w, 0.0, ((0, 0), (1, 1)), verso=v)
            h += maglia[1]
        for t in (0.35, 0.7, 1.0):
            e, q = piega * t, gin + 0.4 * t
            for v in (1, -1):
                F.piatto(RH, a, b, z + q - w, z + q + w, e, ((0, 0), (1, 1)), verso=v)
        m = round((b - a) / maglia[0])
        for i in range(1, m):
            x = a + (b - a) * i / m
            for q in (((0, 0.16), (0, gin)), ((0, gin), (piega, alto))):
                (d0, h0), (d1, h1) = q
                p = [kit.P(x - w, z + h0, d0), kit.P(x + w, z + h0, d0), kit.P(x + w, z + h1, d1), kit.P(x - w, z + h1, d1)]
                F.quad(RH, p, [(0, 0), (1, 0), (1, 1), (0, 1)])
                F.quad(RH, p[::-1], [(0, 0), (1, 0), (1, 1), (0, 1)])
        U.box(a, b, z - 0.05, z + alto, -0.05, 0.05)
    for a, b in varchi:
        for x, s in ((a, -1), (b, 1)):
            kit.box(cancello, x - 0.05, x + 0.05, z, z + 2.3, -0.05, 0.05)
            anta(cancello, x, (b - a) / 2 - 0.05, z, 2.15, 0.06)


def anta(mat, x, largo, z, alto, d0, lamiera=None):
    """anta di cancello spalancata, perpendicolare al recinto verso +d."""
    for h in (0.10, alto * 0.5, alto - 0.06):
        kit.box(mat, x - 0.025, x + 0.025, z + h, z + h + 0.06, d0, d0 + largo)
    if lamiera:
        kit.box(lamiera, x - 0.012, x + 0.012, z + 0.12, z + alto - 0.02, d0 + 0.02, d0 + largo - 0.02)
    n = max(2, round(largo / (0.9 if lamiera else 0.13)))
    for i in range(n + 1):
        d = d0 + largo * i / n
        r = 0.025 if i in (0, n) else 0.01
        kit.box(mat, x - r, x + r, z + 0.05, z + alto, d - r, d + r)
    U.box(x - 0.04, x + 0.04, z, z + alto, d0, d0 + largo)


def torre_faro(u, v, verso, z, h, file=3, per_fila=5, larga=4.4):
    """palo tondo rastremato con la scala e il pannello dei fari che guarda verso `verso` gradi."""
    lato(u, v, verso)
    blocco(CE, -1.0, 1.0, z, z + 0.5, -1.0, 1.0)
    kit.lathe(TF, 0, 0, z + 0.5, [(0, 0.44), (h * 0.35, 0.36), (h * 0.7, 0.27), (h - 1, 0.20)], seg=12)
    U.box(-0.42, 0.42, z, z + h * 0.8, -0.42, 0.42)
    for x in (-0.2, 0.2):
        kit.tube(FE, (x, z + 2.5, -0.60), (x, z + h - 1, -0.36), 0.02, seg=4)
    n = round((h - 4) / 0.6)
    for i in range(n):
        q = z + 2.8 + 0.6 * i
        d = -0.60 + 0.24 * (q - z - 2.5) / (h - 3.5)
        kit.box(FE, -0.2, 0.2, q, q + 0.025, d - 0.012, d + 0.012)
    for i in range(round((h - 5) / 1.5)):                       # la gabbia della scala
        q = z + 4.5 + 1.5 * i
        g = [(0.34 * math.cos(a), -0.52 - 0.45 * math.sin(a)) for a in (math.pi * j / 5 for j in range(6))]
        for (a, b), (c, e) in zip(g, g[1:]):
            kit.tube(FE, (a, q, b), (c, q, e), 0.015, seg=3)
    q = z + h * 0.62                                            # il ballatoio a mezza altezza
    kit.cyl(FE, 0, 0, q, q + 0.08, 0.95, seg=10)
    for j in range(10):
        a, b = (0.92 * math.cos(math.pi * (j + k) / 5) for k in (0, 1))
        c, e = (0.92 * math.sin(math.pi * (j + k) / 5) for k in (0, 1))
        kit.tube(FE, (a, q, c), (a, q + 1.0, c), 0.018, seg=3)
        for t in (0.5, 1.0):
            kit.tube(FE, (a, q + t, c), (b, q + t, e), 0.018, seg=3)
    top = z + h
    l = larga / 2
    alta = 1.25 * file
    FAR.piatto(LA, -l, l, top - alta, top, 0.3, ((0, 0), (1, 1)))
    FAR.piatto(TF, -l, l, top - alta, top, 0.2, ((0, 0), (1, 1)), verso=-1)
    for r in range(file):
        q = top - alta + 1.25 * r
        kit.box(FE, -l, l, q - 0.06, q + 0.06, -0.1, 0.1)
        for i in range(per_fila):
            x = -l + 0.45 + (larga - 0.9) * i / (per_fila - 1)
            a = [kit.P(x + s * 0.33, q + 0.16 + t * 0.66, 0.34 - t * 0.30) for s, t in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
            b = [kit.P(x + s * 0.18, q + 0.28 + t * 0.44, -0.02 - t * 0.16) for s, t in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
            kit.add(TF, a + b, [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])
            e = [kit.P(x + s * 0.30, q + 0.19 + t * 0.60, 0.34 - t * 0.27 + 0.02) for s, t in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
            F.quad(LA, e, [(0, 0.75), (1 / 6, 0.75), (1 / 6, 1), (0, 1)])
    for x in (-l * 0.6, 0, l * 0.6):
        kit.box(FE, x - 0.05, x + 0.05, top - alta - 0.3, top - 0.2, -0.22, -0.10)


# ---- chiusura -------------------------------------------------------------------------------------------------------------------------
def chiudi(ident, immagini, vesti, via, fermi=(), minimo=3.0):
    """mette insieme solidi, fogli, versione da lontano e collisioni, e salva il .blend."""
    ob = kit.build(ident)
    vesti(ob, immagini)
    fogli = F.oggetto(ident + "_fogli", kit.collection(), immagini)
    for c, o in (("Lontano", FAR), ("Collider", U)):
        cc = bpy.data.collections.get(c)
        if not cc:
            cc = bpy.data.collections.new(c)
            bpy.context.scene.collection.children.link(cc)
        for x in list(cc.objects):
            bpy.data.objects.remove(x)
        cc.hide_render = True
        if o is FAR:
            FAR.oggetto(ident + "_da_lontano", cc, immagini)
        else:
            me = bpy.data.meshes.new(ident + "_collisioni")
            me.from_pydata(U.v, [], U.f)
            me.update()
            x = bpy.data.objects.new(ident + "_collisioni", me)
            x["versi_giusti"] = True
            cc.objects.link(x)
    fogli["lod1_via"] = ",".join(sorted(set(F.m) | set(via)))
    if fermi:
        ob["lod1_fermi"] = ",".join(fermi)
    ob["lod1_min"] = minimo
    print(f"{ident}: {kit.triangles()} triangoli, da lontano {len(FAR.f) * 2}, collisioni {sum(len(f) - 2 for f in U.f)}")
    kit.save()


def conta(passi):
    for f in passi:
        a = len(F.f), sum(len(q[1]) for q in kit.parts.values()), len(U.f)
        f()
        print("   %-16s fogli %6d  solidi %6d  urti %5d" % (f.__name__, len(F.f) - a[0], sum(len(q[1]) for q in kit.parts.values()) - a[1], len(U.f) - a[2]))
