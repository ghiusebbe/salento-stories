"""Quello che c'e' nel vano del naspo dell'autopompa: il rullo col suo telaio, la forcella della lancia, due ripiani con motosega, troncatrice e
manichette, la colonna con l'estintore. Un materiale solo, col foglio 256 x 256 di autopompa_vano_foglio.py: i colori pieni sono punti del foglio,
i disegni (etichette, spire, disco, catena) sono rettangoli appoggiati sopra. Lo chiama naspo() in autopompa.py.

Davanti alla forcella e fra rullo e lancia non ci va niente: li' passano mano, lancia e tubo (Core/PrendeLancia.cs)."""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

import autopompa_misure as m
import autopompa_vano_foglio as foglio
import corriera as co
import kit

V = Vector


def materiale():
    mt = co.materiale("Vano_VF", (1, 1, 1))
    t = mt.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(foglio.PNG)
    mt.node_tree.links.new(t.outputs["Color"], mt.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    return mt


class Pezzi:
    """Una maglia sola; `mette` sposta quello che si disegna dopo (per gli attrezzi girati)."""

    def __init__(self):
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.verify()
        self.qui = Matrix()

    def _fatto(self, prima, c):
        nuove = [f for f in self.bm.faces if f not in prima]
        for v in {v for f in nuove for v in f.verts}:
            v.co = self.qui @ v.co
        for f in nuove:
            f.normal_update()
            for l in f.loops:
                l[self.uv].uv = foglio.colore(c)
        return nuove

    def scatola(self, c, a, b, smusso=0.0):
        prima = set(self.bm.faces)
        kit.scatola(self.bm, *(q for i in range(3) for q in sorted((a[i], b[i]))), smusso=smusso)
        return self._fatto(prima, c)

    def tubo(self, c, a, b, r, seg=8, r2=None, tappi=True):
        prima = set(self.bm.faces)
        f = kit.tubo(self.bm, a, b, r, seg=seg, r2=r2)
        if not tappi:
            bmesh.ops.delete(self.bm, geom=[q for q in f if len(q.verts) == seg and seg > 4], context="FACES_ONLY")
        return self._fatto(prima, c)

    def prisma(self, c, poli, asse, da, a):
        prima = set(self.bm.faces)
        kit.prisma(self.bm, poli, asse, da, a)
        return self._fatto(prima, c)

    def tornito(self, c, centro, asse, profilo, seg=16, chiuso=False):
        """Giro attorno ad `asse`: profilo = [(lungo l'asse, raggio)]; colore uno, o uno per tratto."""
        prima = set(self.bm.faces)
        asse = V(asse).normalized()
        u = asse.orthogonal().normalized()
        w = asse.cross(u)
        an = [[self.bm.verts.new(V(centro) + asse * d + (u * math.cos(g) + w * math.sin(g)) * r) for g in (2 * math.pi * k / seg for k in range(seg))] for d, r in profilo]
        tratti = list(zip(an, an[1:])) + ([(an[-1], an[0])] if chiuso else [])
        nuove = []
        for j, (p, q) in enumerate(tratti):
            for i in range(seg):
                k = (i + 1) % seg
                nuove.append((self.bm.faces.new((p[i], p[k], q[k], q[i])), j))
        if not chiuso:
            nuove += [(self.bm.faces.new(list(reversed(an[0]))), 0), (self.bm.faces.new(an[-1]), len(tratti) - 1)]
        bmesh.ops.recalc_face_normals(self.bm, faces=[f for f, _ in nuove])
        self._fatto(prima, c if isinstance(c, str) else c[0])
        if not isinstance(c, str):
            for f, j in nuove:
                for l in f.loops:
                    l[self.uv].uv = foglio.colore(c[j])

    def filo(self, c, punti, r, seg=6, passi=4, chiuso=False):
        """Tubo che passa morbido per i punti."""
        P = [V(p) for p in punti]
        n = len(P)
        pre = lambda i: P[i % n] if chiuso else P[max(0, min(n - 1, i))]
        linea = []
        for i in range(n if chiuso else n - 1):
            a, b, d, e = pre(i - 1), pre(i), pre(i + 1), pre(i + 2)
            for k in range(passi):
                u = k / passi
                linea.append(0.5 * (2 * b + (d - a) * u + (2 * a - 5 * b + 4 * d - e) * u * u + (3 * b - a - 3 * d + e) * u ** 3))
        if not chiuso:
            linea.append(P[-1])
        prima = set(self.bm.faces)
        N = len(linea)
        t0 = (linea[1] - linea[0]).normalized()
        su = t0.orthogonal().normalized()
        an = []
        for i, p in enumerate(linea):
            q0, q1 = (linea[i - 1], linea[(i + 1) % N]) if chiuso else (linea[max(0, i - 1)], linea[min(N - 1, i + 1)])
            t = (q1 - q0).normalized()
            su = (su - t * su.dot(t)).normalized()
            w = t.cross(su)
            an.append([self.bm.verts.new(p + (su * math.cos(g) + w * math.sin(g)) * r) for g in (2 * math.pi * k / seg for k in range(seg))])
        nuove = []
        for p, q in list(zip(an, an[1:])) + ([(an[-1], an[0])] if chiuso else []):
            gira = min(range(seg), key=lambda s: sum((p[i].co - q[(i + s) % seg].co).length for i in range(seg))) if chiuso else 0
            for i in range(seg):
                nuove.append(self.bm.faces.new((p[i], p[(i + 1) % seg], q[(i + 1 + gira) % seg], q[(i + gira) % seg])))
        if not chiuso:
            nuove += [self.bm.faces.new(list(reversed(an[0]))), self.bm.faces.new(an[-1])]
        bmesh.ops.recalc_face_normals(self.bm, faces=nuove)
        return self._fatto(prima, c)

    def disegno(self, nome, centro, destra, su, tondo=0, rett=None):
        """Un disegno del foglio, grande 2|destra| x 2|su|, che guarda verso destra x su. `tondo`: ritagliato a cerchio con tanti lati."""
        prima = set(self.bm.faces)
        d, s, c = V(destra), V(su), V(centro)
        q = [(math.cos(2 * math.pi * k / tondo), math.sin(2 * math.pi * k / tondo)) for k in range(tondo)] if tondo else [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        f = self.bm.faces.new([self.bm.verts.new(c + d * a + s * b) for a, b in q])
        self._fatto(prima, "nero")
        u0, v0, u1, v1 = rett or foglio.riquadro(nome)
        for l, (a, b) in zip(f.loops, q):
            l[self.uv].uv = (u0 + (u1 - u0) * (a + 1) / 2, v0 + (v1 - v0) * (b + 1) / 2)

    def dado(self, c, centro, asse, r, spesso):
        a = V(asse).normalized() * spesso / 2
        self.tubo(c, V(centro) - a, V(centro) + a, r, seg=6)


def rullo():
    """Gira attorno al suo centro: due flange d'alluminio forate, il tubo avvolto giro accanto a giro, il mozzo. Simmetrico, se no il centro si sposta."""
    p = Pezzi()
    cx, cz, ya, yb, r = m.NASPO
    c, largo, grosso = (cx, 0, cz), yb - ya - 0.016, 0.017
    giri = int(largo / (2 * grosso))
    passo = largo / giri
    righe = []
    for i in range(giri):
        for k, h in ((0.02, -0.008), (0.28, 0.014), (0.74, 0.014)):
            righe.append((ya + 0.008 + passo * (i + k), m.NASPO_AVVOLTO + h))
    righe.append((yb - 0.008, m.NASPO_AVVOLTO - 0.010))
    p.tornito("tubo", c, (0, 1, 0), righe, seg=26)
    for y, s in ((ya, -1), (yb, 1)):
        p.tornito(["allu", "acciaio", "acciaio", "acciaio", "allu", "allu"], (cx, y, cz), (0, s, 0), [(-0.006, 0.06), (-0.006, r - 0.012), (-0.010, r - 0.004), (0.003, r), (0.010, r - 0.006), (0.003, r - 0.014), (0.003, 0.06)], seg=26)
        for k in range(6):                                                    # i fori che la alleggeriscono: si vede che gira
            g = 2 * math.pi * k / 6
            o = V((cx + math.cos(g) * 0.130, y + s * 0.0045, cz + math.sin(g) * 0.130))
            u, w = V((math.cos(g), 0, math.sin(g))), V((-math.sin(g), 0, math.cos(g)))
            f = p.bm.faces.new([p.bm.verts.new(o + u * (0.042 * math.cos(h)) + w * (0.030 * math.sin(h)) * s) for h in (2 * math.pi * i / 8 for i in range(8))])
            f.normal_update()
            if f.normal.y * s < 0:
                f.normal_flip()
            for l in f.loops:
                l[p.uv].uv = foglio.colore("nero")
        p.tornito(["acciaio", "grigio", "acciaio"], (cx, y, cz), (0, s, 0), [(0.0, 0.062), (0.014, 0.060), (0.014, 0.034), (0.022, 0.030)], seg=14)
        for k in range(6):
            g = 2 * math.pi * (k + 0.5) / 6
            p.dado("acciaio", (cx + math.cos(g) * 0.048, y + s * 0.017, cz + math.sin(g) * 0.048), (0, 1, 0), 0.0075, 0.008)
    return p.bm


def telaio(p):
    """Il castello del rullo: due fianchi d'acciaio, traversi, motore, giunto dell'acqua, manovella, rullino cromato sulla soglia."""
    cx, cz, ya, yb, r = m.NASPO
    z0, x0 = m.SERRANDE[-1][1], m.NASPO_VANO[2]
    for y, s in ((ya - 0.030, -1), (yb + 0.030, 1)):
        p.prisma("grigio", [(cx - 0.190, z0), (cx + 0.190, z0), (cx + 0.190, z0 + 0.045), (cx + 0.050, cz + 0.030), (cx + 0.028, cz + 0.052), (cx - 0.028, cz + 0.052), (cx - 0.050, cz + 0.030), (cx - 0.190, z0 + 0.045)], 1, y - 0.004, y + 0.004)
        p.scatola("grigio", (cx - 0.190, y, z0), (cx + 0.190, y + s * 0.030, z0 + 0.006))
        for k in (-0.155, 0.155):
            p.dado("acciaio", (cx + k, y + s * 0.018, z0 + 0.010), (0, 0, 1), 0.010, 0.010)
        p.tornito(["acciaio", "nero"], (cx, y, cz), (0, s, 0), [(0.002, 0.040), (0.016, 0.036), (0.020, 0.018)], seg=12)
    for k in (-0.165, 0.165):
        p.tubo("grigio", (cx + k, ya - 0.030, z0 + 0.026), (cx + k, yb + 0.030, z0 + 0.026), 0.011, seg=6, tappi=False)
    # a destra: acqua che entra dal centro, col giunto d'ottone e il tubo che scende; dietro il motore con la catena coperta
    y = yb + 0.052
    p.tubo("ottone", (cx, y, cz), (cx, y + 0.034, cz), 0.022, seg=10)
    p.dado("ottone", (cx, y + 0.042, cz), (0, 1, 0), 0.030, 0.018)
    p.filo("acciaio", [(cx, y + 0.050, cz), (cx, y + 0.082, cz), (cx - 0.010, y + 0.100, cz - 0.030), (cx - 0.030, y + 0.100, z0 + 0.120), (cx - 0.080, y + 0.100, z0 + 0.050), (x0, y + 0.100, z0 + 0.045)], 0.015, seg=7, passi=3)
    p.dado("ottone", (cx - 0.026, y + 0.100, z0 + 0.150), (0.1, 0, 1), 0.024, 0.026)
    p.tubo("nero", (x0 + 0.085, yb + 0.045, z0 + 0.085), (x0 + 0.085, yb + 0.150, z0 + 0.085), 0.055, seg=12)
    p.tubo("acciaio", (x0 + 0.085, yb + 0.150, z0 + 0.085), (x0 + 0.085, yb + 0.166, z0 + 0.085), 0.042, seg=12)
    p.filo("nero", [(x0 + 0.085, yb + 0.120, z0 + 0.138), (x0 + 0.060, yb + 0.130, z0 + 0.200), (x0 + 0.004, yb + 0.130, z0 + 0.230)], 0.007, seg=5, passi=3)
    # a sinistra: la manovella per quando il motore non va, ripiegata
    g = V((0.62, 0, -0.78))
    o = V((cx, ya - 0.046, cz))
    p.tubo("acciaio", o, o + g * 0.145, 0.009, seg=6)
    p.tubo("nero", o + g * 0.140, o + g * 0.140 + V((0, -0.018, 0)), 0.014, seg=8)
    # il rullino sulla soglia, dove passa il tubo
    rx, rz, rr = m.RULLINO
    p.tubo("allu", (rx, ya - 0.015, rz), (rx, yb + 0.055, rz), rr, seg=10)
    for y in (ya - 0.022, yb + 0.062):
        p.scatola("grigio", (rx - 0.020, y - 0.005, z0), (rx + 0.020, y + 0.005, rz + 0.020))
        p.tubo("allu", (rx, y, rz + 0.018), (rx, y, rz + 0.042), 0.011, seg=8)
    for i in range(12):
        p.disegno("strisce", (1.199, ya - 0.010 + 0.040 * (i + 0.5), z0 + 0.0015), (0, 0.020, 0), (-0.018, 0, 0))


def forcella(p):
    """Tiene la lancia di traverso, a portata di mano: due bracci dalla parete con le ganasce di gomma aperte verso fuori."""
    o, v = V(m.NASPO_LANCIA[0]), V(m.NASPO_LANCIA[1]).normalized()
    x0 = m.NASPO_VANO[2]
    fuori = V((1, 0, 0)) - v * v.x
    fuori.normalize()
    lato = v.cross(fuori)
    for t, r in ((0.108, 0.0150), (0.312, 0.0300)):
        c = o + v * t
        q = c - fuori * (r + 0.012)
        p.tubo("grigio", (x0, q.y, q.z), q, 0.011, seg=7)
        p.scatola("grigio", (x0, q.y - 0.030, q.z - 0.040), (x0 + 0.006, q.y + 0.030, q.z + 0.040))
        giro = [(-1.00, 1.05), (-1.10, 0.35), (-0.80, -0.65), (0.0, -1.10), (0.80, -0.65), (1.10, 0.35), (1.00, 1.05)]
        p.filo("gomma", [c + lato * (a * (r + 0.007)) + fuori * (b * (r + 0.007)) for a, b in giro], 0.0065, seg=6, passi=2)


def ripiano(p, x1, ya, yb, z):
    x0 = m.NASPO_VANO[2]
    p.scatola("allu", (x0, ya, z - 0.016), (x1, yb, z))
    p.scatola("allu", (x1 - 0.004, ya, z), (x1, yb, z + 0.022))                                   # il bordo che non lascia cadere le cose
    p.scatola("grigio", (x0 + 0.02, ya, z - 0.040), (x0 + 0.05, yb, z - 0.016))


def manichetta(p, x, y, z, r, largo, su=1.0, riga=None):
    """Manichetta di tela arrotolata, in piedi, di faccia: `x` e' la faccia che si vede. Il raccordo d'ottone esce dal giro di fuori."""
    o = (x - largo, y, z + r)
    p.tornito(["tela2", "tela", "tela2"], o, (1, 0, 0), [(0, r - 0.005), (0.010, r), (largo - 0.010, r), (largo, r - 0.004)], seg=22)
    p.disegno("rotolo", (x + 0.0012, y, z + r), (0, r - 0.004, 0), (0, 0, r - 0.004), tondo=22)
    if riga:
        p.tornito(riga, o, (1, 0, 0), [(largo * 0.42, r + 0.0015), (largo * 0.58, r + 0.0015)], seg=22)
    g = math.radians(52 * su)
    d = V((0, -math.sin(g), math.cos(g)))
    t = V((0, -math.cos(g), -math.sin(g)))
    c = V((x - largo / 2, y, z + r)) + d * (r - 0.006)
    raccordo(p, c, t, r * 0.19)
    raccordo(p, V((x + 0.004, y - r * 0.05, z + r)), (1, 0, 0), r * 0.13)


def raccordo(p, c, verso, r):
    """Raccordo filettato UNI: girello con le tacche, filetto, codolo."""
    c, a = V(c), V(verso).normalized()
    p.tornito(["ottone", "ottone", "ottone", "nero"], c, a, [(-0.9 * r, 0.72 * r), (-0.1 * r, 0.76 * r), (-0.1 * r, r), (0.75 * r, r), (0.75 * r, 0.62 * r)], seg=10)
    u = a.orthogonal().normalized()
    w = a.cross(u)
    for k in range(3):
        g = 2 * math.pi * k / 3 + 0.4
        d = u * math.cos(g) + w * math.sin(g)
        p.tubo("ottone", c + d * r * 0.9 + a * r * 0.3, c + d * r * 1.28 + a * r * 0.3, r * 0.20, seg=5)


def motosega(p, x, y, z):
    """Corpo a destra, barra verso il muso. Poggia in z; `x` e' la faccia di fuori."""
    p.qui = Matrix.Translation((x, y, z))
    S, T = p.scatola, p.tubo
    S("arancio", (-0.190, 0.00, 0.030), (-0.020, 0.235, 0.150), smusso=0.022)
    S("arancio", (-0.175, 0.03, 0.140), (-0.035, 0.200, 0.190), smusso=0.020)
    S("nero", (-0.185, 0.01, 0.006), (-0.025, 0.225, 0.040), smusso=0.008)
    p.disegno("avvia", (-0.0185, 0.158, 0.092), (0, 0.056, 0), (0, 0, 0.056), tondo=16)
    S("grigio", (-0.020, 0.010, 0.045), (-0.004, 0.090, 0.135), smusso=0.006)                     # carter della catena
    for k in (0.030, 0.064):
        p.dado("acciaio", (-0.002, k, 0.090), (1, 0, 0), 0.010, 0.010)
    a, b = foglio.riquadro("catena"), 0.036
    S("nero", (-0.017, -0.370, 0.090 - b + 0.003), (-0.011, 0.020, 0.090 + b - 0.003))
    p.disegno("catena", (-0.0098, -0.180, 0.090), (0, 0.200, 0), (0, 0, b), rett=a)
    p.disegno("catena", (-0.0182, -0.180, 0.090), (0, -0.200, 0), (0, 0, b), rett=(a[2], a[1], a[0], a[3]))
    for s in (-0.035, 0.035):                                                                     # griffe
        T("acciaio", (-0.014, -0.004, 0.090 + s), (-0.014, -0.024, 0.090 + s), 0.007, seg=4, r2=0.001)
    p.filo("nero", [(-0.200, 0.060, 0.040), (-0.215, 0.060, 0.130), (-0.190, 0.055, 0.222), (-0.100, 0.050, 0.238), (-0.022, 0.055, 0.215), (-0.006, 0.062, 0.140)], 0.0115, seg=7, passi=3)
    p.filo("nero", [(-0.100, 0.190, 0.178), (-0.100, 0.245, 0.182), (-0.100, 0.310, 0.150), (-0.100, 0.335, 0.090), (-0.100, 0.305, 0.040), (-0.100, 0.220, 0.024)], 0.015, seg=7, passi=3)
    S("nero", (-0.175, 0.000, 0.190), (-0.030, 0.008, 0.262), smusso=0.003)                       # paramano
    T("nero", (-0.060, 0.120, 0.186), (-0.060, 0.120, 0.204), 0.020, seg=10)                      # tappi
    T("grigio", (-0.190, 0.120, 0.090), (-0.205, 0.120, 0.090), 0.040, seg=10)
    p.qui = Matrix()


def troncatrice(p, x, y, z, r=0.150):
    """Mototroncatrice: il disco verso il muso, col suo riparo; dietro braccio, motore, impugnature."""
    p.qui = Matrix.Translation((x, y, z))
    S, T = p.scatola, p.tubo
    c = V((0, 0, r + 0.004))
    T("grigio", c + V((-0.030, 0, 0)), c + V((-0.026, 0, 0)), r, seg=26)
    p.disegno("disco", c + V((-0.0250, 0, 0)), (0, r, 0), (0, 0, r), tondo=26)
    # riparo: mezzo guscio sopra, da dietro al disco in avanti
    g = [math.radians(k) for k in range(-10, 171, 18)]
    fuori = [(math.cos(k) * (r + 0.012), math.sin(k) * (r + 0.012)) for k in g]
    dentro = [(math.cos(k) * (r * 0.60), math.sin(k) * (r * 0.60)) for k in reversed(g)]
    for a, b in ((-0.052, -0.047), (-0.009, -0.004)):
        prima = set(p.bm.faces)
        for i in range(len(g) - 1):
            j = len(g) - 1 - i
            kit.prisma(p.bm, [(q[0] + c.y, q[1] + c.z) for q in (fuori[i], fuori[i + 1], dentro[j - 1], dentro[j])], 0, a, b)
        p._fatto(prima, "allu")
    for i in range(len(g) - 1):
        p.prisma("allu", [(c.y + q[0] * k, c.z + q[1] * k) for q, k in ((fuori[i], 1), (fuori[i + 1], 1), (fuori[i + 1], 0.965), (fuori[i], 0.965))], 0, -0.052, -0.004)
    p.dado("acciaio", c + V((-0.002, 0, 0)), (1, 0, 0), 0.016, 0.014)
    T("grigio", c + V((-0.0245, 0, 0)), c + V((-0.014, 0, 0)), 0.036, seg=12)
    S("grigio", (-0.088, -0.030, 0.120), (-0.054, 0.290, 0.185), smusso=0.010)                    # braccio della cinghia
    S("arancio", (-0.270, 0.190, 0.040), (-0.088, 0.430, 0.190), smusso=0.024)
    S("nero", (-0.262, 0.215, 0.180), (-0.100, 0.400, 0.222), smusso=0.016)
    p.disegno("fianco", (-0.0865, 0.335, 0.098), (0, 0.062, 0), (0, 0, 0.040))
    S("nero", (-0.262, 0.200, 0.004), (-0.095, 0.420, 0.044), smusso=0.006)
    p.filo("nero", [(-0.285, 0.200, 0.060), (-0.290, 0.190, 0.170), (-0.250, 0.180, 0.262), (-0.170, 0.178, 0.276), (-0.095, 0.180, 0.250), (-0.072, 0.190, 0.180)], 0.0125, seg=7, passi=3)
    p.qui = Matrix()


def estintore(p, x, y, z):
    """Polvere da 6 kg nella sua staffa: etichetta, valvola con la maniglia e la spina, manometro, tubo col cono."""
    r, h = 0.078, 0.375
    p.tornito(["nero", "rosso", "rosso", "rosso", "rosso", "rosso", "rosso"], (x, y, z), (0, 0, 1),
              [(0, r * 0.94), (0.018, r * 0.94), (0.022, r), (h - 0.06, r), (h - 0.030, r * 0.90), (h - 0.010, r * 0.62), (h, r * 0.34), (h + 0.010, r * 0.32)], seg=18)
    for i, k in enumerate(range(-4, 4)):                                                          # l'etichetta segue il tondo
        g0, g1 = (math.radians(q * 13.5) for q in (k, k + 1))
        u0, v0, u1, v1 = foglio.riquadro("etichetta")
        f = p.bm.faces.new([p.bm.verts.new((x + math.cos(g) * (r + 0.0015), y + math.sin(g) * (r + 0.0015), z + q)) for g, q in ((g0, 0.085), (g1, 0.085), (g1, 0.275), (g0, 0.275))])
        for l, (a, b) in zip(f.loops, ((i, 0), (i + 1, 0), (i + 1, 1), (i, 1))):
            l[p.uv].uv = (u0 + (u1 - u0) * a / 8, v0 + (v1 - v0) * b)
    v = V((x, y, z + h))
    p.tubo("ottone", v, v + V((0, 0, 0.040)), 0.018, seg=10)
    p.scatola("ottone", v + V((-0.016, -0.034, 0.014)), v + V((0.016, 0.030, 0.038)))
    for a, b, q in ((0.030, 0.040, 0.022), (0.040, 0.058, 0.030)):                                # le due leve
        p.prisma("nero", [(y + 0.022, z + h + a), (y - 0.105, z + h + b + (0.006 if a > 0.035 else -0.014)), (y - 0.105, z + h + b + (0.014 if a > 0.035 else -0.006)), (y + 0.022, z + h + a + 0.008)], 0, x - q / 2, x + q / 2)
    p.filo("giallo", [v + V((0.018, -0.018 + math.cos(k) * 0.013, 0.052 + math.sin(k) * 0.013)) for k in (0, 1.57, 3.14, 4.71)], 0.0022, seg=4, passi=2, chiuso=True)
    p.tubo("nero", v + V((0.012, 0, 0.024)), v + V((0.030, 0, 0.024)), 0.017, seg=12)
    p.disegno("manometro", v + V((0.0305, 0, 0.024)), (0, 0.0165, 0), (0, 0, 0.0165), tondo=12)
    p.filo("nero", [v + V((0, 0.028, 0.026)), v + V((0.010, 0.066, 0.030)), v + V((0.030, 0.098, -0.030)), v + V((0.040, 0.100, -0.140)), v + V((0.036, 0.094, -0.235))], 0.0095, seg=6, passi=3)
    p.tubo("nero", v + V((0.036, 0.094, -0.230)), v + V((0.034, 0.092, -0.315)), 0.011, seg=8, r2=0.019)
    for k in (0.060, 0.300):                                                                       # la staffa con la cinghia
        p.tornito("nero", (x, y, z + k), (0, 0, 1), [(0, r + 0.002), (0, r + 0.005), (0.018, r + 0.005), (0.018, r + 0.002)], seg=18, chiuso=True)
        p.scatola("acciaio", (x + r - 0.004, y - 0.052, z + k - 0.002), (x + r + 0.004 - 0.016, y - 0.022, z + k + 0.020))


def divisore(p, x, y, z):
    """Il divisore rosso: un ingresso da 70, due uscite da 45 con le valvole a volantino, girate verso chi guarda."""
    p.qui = Matrix.Translation((x, y, z + 0.050)) @ Matrix.Rotation(math.pi / 2, 4, "Z")
    c = V((0, 0, 0))
    p.tornito("rosso", c, (0, 1, 0), [(-0.075, 0.030), (-0.050, 0.034), (-0.010, 0.044), (0.035, 0.040), (0.050, 0.028)], seg=12)
    raccordo(p, c + V((0, 0.072, 0)), (0, 1, 0), 0.044)
    for s in (-1, 1):
        d = V((s * 0.52, -0.85, 0)).normalized()
        a = c + V((0, -0.035, 0))
        p.tubo("rosso", a, a + d * 0.100, 0.027, seg=9)
        raccordo(p, a + d * 0.118, d, 0.033)
        v = a + d * 0.052
        p.tubo("ottone", v, v + V((0, 0, 0.060)), 0.010, seg=6)
        p.tornito("nero", v + V((0, 0, 0.060)), (0, 0, 1), [(-0.005, 0.026), (-0.005, 0.034), (0.006, 0.034), (0.006, 0.026)], seg=10, chiuso=True)
        p.scatola("nero", v + V((-0.028, -0.004, 0.056)), v + V((0.028, 0.004, 0.063)))
    p.qui = Matrix()


def chiave(p, y, z, lunga=0.30):
    """Chiave per raccordi appesa alla parete: gancio tondo in cima e manico."""
    x = m.NASPO_VANO[2] + 0.018
    p.tubo("grigio", (x - 0.018, y, z), (x + 0.020, y, z), 0.006, seg=6)
    p.filo("acciaio", [(x, y + 0.006, z - lunga), (x, y, z - lunga * 0.55), (x, y - 0.006, z - 0.055), (x, y - 0.040, z - 0.020), (x, y - 0.034, z + 0.026), (x, y + 0.008, z + 0.036), (x, y + 0.040, z + 0.012)], 0.0085, seg=6, passi=3)
    p.tubo("rosso", (x, y + 0.007, z - lunga - 0.006), (x, y + 0.002, z - lunga * 0.62), 0.0125, seg=7)


def corda(p, y, z):
    """Fune gialla a matassa, appesa."""
    x = m.NASPO_VANO[2]
    p.tubo("grigio", (x, y, z), (x + 0.085, y, z), 0.008, seg=6)
    for i in range(5):
        k = x + 0.014 + i * 0.013
        a, b = 0.062 + 0.005 * (i % 3), 0.250 + 0.014 * ((i * 2) % 3)
        p.filo("giallo" if i % 2 else "arancio", [(k, y + math.sin(g) * a, z + 0.006 - b / 2 + math.cos(g) * b / 2) for g in (2 * math.pi * q / 8 for q in range(8))], 0.0065, seg=5, passi=2, chiuso=True)
    p.tornito("giallo", (x + 0.040, y, z - 0.118), (0, 0, 1), [(-0.022, 0.074), (-0.022, 0.081), (0.022, 0.081), (0.022, 0.074)], seg=12, chiuso=True)


def lancia45(p, y, z):
    """Lancia di scorta appesa diritta alla parete."""
    c = (m.NASPO_VANO[2] + 0.042, y, z)
    p.tornito(["ottone", "ottone", "nero", "rosso", "rosso", "nero", "ottone"], c, (0, 0, 1),
              [(0, 0.030), (0.035, 0.030), (0.045, 0.018), (0.130, 0.018), (0.145, 0.025), (0.215, 0.027), (0.250, 0.030), (0.262, 0.018)], seg=12)
    for k in (0.060, 0.190):
        p.scatola("grigio", (c[0] - 0.042, y - 0.020, z + k), (c[0] - 0.010, y + 0.020, z + k + 0.014))


def targhetta(p, nome, x, y, z, largo=0.15):
    l, h = foglio.DISEGNI[nome][2:]
    p.disegno(nome, (x, y, z), (0, largo / 2, 0), (0, 0, largo / 2 * h / l))


def fissi():
    """Tutto quello che non si muove."""
    p = Pezzi()
    a, b, x0 = m.NASPO_VANO
    z0, z1 = m.SERRANDE[-1][1], m.FASCIA_ALTA
    _, _, ya, yb, _ = m.NASPO
    telaio(p)
    forcella(p)
    bassa, alta, col, mezza = 1.772, 2.116, 3.600, 1.246
    # la parete di fondo ha il pannello forato dove si appendono gli attrezzi
    passo = 0.302
    for i in range(4):
        y = a + 0.006 + passo * (i + 0.5)
        p.disegno("parete", (x0 + 0.003, y, 1.560), (0, passo / 2, 0), (0, 0, 0.170))
    for y in (2.862, 2.945):
        chiave(p, y, 1.665)
    corda(p, 3.060, 1.690)
    lancia45(p, 3.185, 1.410)
    # ripiano di sotto: motosega e troncatrice
    ripiano(p, 1.120, a + 0.004, b - 0.004, bassa)
    troncatrice(p, 1.075, 2.985, bassa)
    motosega(p, 1.100, 3.640, bassa)
    p.tornito(["rosso", "rosso", "nero"], (0.760, 3.560, bassa), (0, 0, 1), [(0, 0.062), (0.165, 0.062), (0.190, 0.022), (0.215, 0.020)], seg=12)     # la tanica della miscela
    targhetta(p, "targa_disco", 1.1215, 3.060, bassa + 0.003, 0.13)
    targhetta(p, "targa_motosega", 1.1215, 3.720, bassa + 0.003, 0.13)
    # ripiano di sopra: quattro manichette fra i divisori
    ripiano(p, 1.120, a + 0.004, b - 0.004, alta)
    largo = (b - a - 0.008) / 4
    for i in range(4):
        y = a + 0.004 + largo * (i + 0.5)
        manichetta(p, 1.085, y, alta, 0.134, 0.064, riga="blu" if i % 2 else "rosso")
        manichetta(p, 0.900, y, alta, 0.134, 0.064)
        if i:
            k = a + 0.004 + largo * i
            p.prisma("allu", [(x0, alta), (1.116, alta), (1.116, alta + 0.090), (1.020, alta + 0.230), (x0, alta + 0.230)], 1, k - 0.002, k + 0.002)
    # colonna di destra: sotto una manichetta da 70 e il divisore, sopra l'estintore
    p.scatola("allu", (x0, col - 0.006, z0), (1.060, col, mezza + 0.040))
    ripiano(p, 1.120, col, b - 0.004, mezza)
    manichetta(p, 1.110, (col + b) / 2, z0, 0.178, 0.085, su=-0.8, riga="verde")
    manichetta(p, 0.985, (col + b) / 2, z0, 0.178, 0.085)
    estintore(p, 0.985, 3.865, mezza)
    divisore(p, 0.930, 3.690, mezza)
    # strisce a led sui montanti
    for y, s in ((a + 0.031, 1), (b - 0.031, -1)):
        p.scatola("grigio", (1.150, y, z0 + 0.06), (1.172, y + s * 0.008, z1 - 0.03))
        p.scatola("luce", (1.154, y + s * 0.008, z0 + 0.07), (1.168, y + s * 0.011, z1 - 0.04))
    p.scatola("grigio", (1.120, a + 0.05, z1 - 0.022), (1.150, b - 0.05, z1))
    p.scatola("luce", (1.125, a + 0.06, z1 - 0.026), (1.145, b - 0.06, z1 - 0.022))
    targhetta(p, "targa_naspo", x0 + 0.004, 3.110, 1.352, 0.15)
    return p.bm
