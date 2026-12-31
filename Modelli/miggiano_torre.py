"""
Torre Miggiano (Porto Miggiano, Santa Cesarea Terme, Cinquecento), com'è oggi dopo il restauro degli anni Novanta: tonda e grossa, a scarpa fino al
cordone, tre bocche da cannone, due nicchie murate, il parapetto coi buchi solo dalla parte del mare; verso terra è sventrata e si vede la stanza.

Fronte = libeccio: x corre a destra di chi lo guarda (scirocco), d verso chi guarda. L'origine è l'asse della torre.
Gli azimut sono veri (0 = nord, 90 = est, 180 = il mare). La breccia è a 330-350, le bocche a 93, 180 e 266, le nicchie a 144 e 203.

    blender -b Modelli/miggiano_torre.blend --python Modelli/miggiano_torre.py [-- bozza]
    blender -b Modelli/miggiano_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/miggiano_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from fiumicelli_torre import lin, onda  # noqa: E402

ID, SEME = "miggiano_torre", 1583
PIETRA = (0.78, 0.64, 0.49)
m = tc.materiali("tmig_", {
    **{n: PIETRA for n in ("PO", "PN", "CI")},
    "PC": (0.79, 0.66, 0.50),           # i conci squadrati: catene, bocche, nicchie, rifacimenti
    "PE": (0.63, 0.50, 0.37),           # la malta
    "PI": (0.66, 0.60, 0.50),           # il vecchio intonaco grigio al piede, verso greco
    "CE": (0.68, 0.60, 0.47), "CO": (0.70, 0.59, 0.45),      # chianche dei pavimenti, muri di dentro
    "RO": (0.72, 0.66, 0.55), "SC": (0.80, 0.78, 0.72),      # la roccia, il sentiero di ghiaia bianca
    "TE": (0.58, 0.52, 0.32), "FE": (0.80, 0.80, 0.77), "BU": (0.07, 0.06, 0.05),
    "VI": (0.13, 0.20, 0.08), "VF": (0.27, 0.36, 0.14),
})
P = kit.P
RAGGI = ((-1.5, 6.0), (0.0, 5.75), (2.0, 5.46), (4.0, 5.15), (6.1, 4.80), (7.0, 4.78), (9.1, 4.78), (10.4, 4.92))
CORDONE, PIANO, PAVIMENTO, LEDGE = 6.12, 9.2, 4.0, 6.15
# l'orlo della faccia di fuori: azimut -> quota. Da 106 a 255.5 c'è il parapetto col toro, poi il muro scende: a gradoni a levante, liscio a ponente
ORLO = ((-13, 4.05), (-10.1, 4.1), (-9.9, 5.1), (-4, 5.5), (0, 5.95), (4, 6.2), (39.9, 6.2), (40.1, 6.45), (46.9, 6.45), (47.1, 6.8), (54.9, 6.8), (55.1, 7.15), (62.9, 7.15), (63.1, 7.6), (71.9, 7.6), (72.1, 8.0), (79.9, 8.0),
        (80.1, 8.5), (87.9, 8.5), (88.1, 9.0), (97.9, 9.0), (98.1, 9.35), (101.9, 9.5), (102.1, 9.75), (106.9, 9.85), (107.1, 10.2), (255.4, 10.2), (255.6, 10.15), (265, 10.05), (272, 9.5), (280, 8.85), (289, 8.15),
        (302, 7.15), (314, 6.3), (325, 6.2), (326, 6.0), (329, 5.6), (329.9, 4.6), (330.1, 4.15), (341, 4.05), (347, 4.05))
# dietro, il muro tagliato di sbieco e coperto di lastre: più alto dei gradoni
SBIECO = ((20, 6.2), (35, 6.55), (50, 7.25), (72, 8.3), (88, 9.0), (98, PIANO), (104, PIANO))
BOCCHE = ((86.5, 99.5), (173.5, 187.5), (260.0, 273.0))
NICCHIE = ((144.0, 7.2, 9.4, 8.45), (203.0, 6.6, 7.6, 8.68))        # azimut, mezza larghezza in alto e in basso, quota dell'imposta
FERITOIE = ((129.0, 133.2), (156.0, 160.2), (189.2, 194.0), (214.3, 219.0), (241.3, 247.0))
CATENE = ((276.8, 1), (242.0, 1), (306.0, 1), (212.0, 0.6), (180.0, 0.6), (114.0, 0.6))
CONCI = ((246.5, 255.5, 0.5, 5.9), (245.0, 255.5, 6.3, 9.0), (197, 209, 1.2, 6.45), (111, 134, 6.35, 7.1), (136, 152, 3.4, 6.45), (98, 111, 6.35, 9.0))
STANZA = ((-2.1, 2.4), (-2.1, -0.9), (-1.0, -2.3), (1.0, -2.3), (2.1, -0.9), (2.1, 1.5), (0.2, 2.6))       # est, nord: la sala, col fondo a tre facce verso il mare
TER = None


def qui(e, n):
    """da est e nord a x e d del modello (fronte a libeccio)."""
    return (e - n) * 0.70711, -(e + n) * 0.70711


def orlo(a):
    a = (a + 13) % 360 - 13
    return lin(a, ORLO) + (0.05 * onda(a / 4.0, 0.5, 77) if not 98 < a < 260 else 0)


def raggio(z):
    return lin(z, RAGGI)


def mezza(n, z):
    """mezza larghezza (in gradi) della nicchia n alla quota z."""
    _, su, giu, imposta = NICCHIE[n]
    if z <= imposta:
        return giu + (su - giu) * (z - 6.45) / (imposta - 6.45)
    if n == 1:
        return 5.2 if z < 9.19 else 0
    return su * math.sqrt(max(0, 1 - ((z - imposta) / 0.28) ** 2))


def vuoto(a, z, bordo=0.0):
    """bocche, nicchie, feritoie; con bordo anche le pietre squadrate attorno."""
    a = a % 360
    for b, c in BOCCHE:
        if b - 6 * bordo < a < c + 6 * bordo and 5.17 - 0.2 * bordo < z < 5.97 + 0.12 * bordo:
            return True
    for n in (0, 1):
        if 6.45 < z < (8.75, 9.19)[n] + 0.25 * bordo and abs(a - NICCHIE[n][0]) < mezza(n, min(z, NICCHIE[n][3])) + 3.5 * bordo:
            return True
    return any(b - 4 * bordo < a < c + 4 * bordo and 9.46 - 0.12 * bordo < z < 9.8 + 0.12 * bordo for b, c in FERITOIE)


def catena(a, z):
    return any(abs((a - c + 180) % 360 - 180) < 3.2 and 0.7 < z < 5.95 for c, _ in CATENE)


def in_conci(a, z, largo=0.0):
    return any(a0 - largo < a % 360 < a1 + largo and z0 - largo * 0.05 < z < z1 for a0, a1, z0, z1 in CONCI)


def intonaco(a, z):
    """0-1: l'intonaco grigio rimasto al piede fra tramontana e levante."""
    a = (a + 180) % 360 - 180
    alto = lin(a, ((-14, 0.6), (-6, 2.0), (5, 2.6), (20, 2.75), (40, 2.5), (55, 2.1), (66, 1.2), (74, 0.3))) + 0.35 * onda(a / 5, 0.4, 14)
    return max(0.0, min(1.0, 0.5 + (alto - z) * 2.5)) * (1 if -14 < a < 74 else 0)


class Muro:
    """un muro tondo di pietrame: la torre, il nocciolo in cima, la stanza accanto."""
    def __init__(self, raggio, orlo, malta, centro=(0.0, 0.0), z0=-0.75, z1=11.6, salta=lambda a, z: False, stretta=1.0, posa=None):
        self.raggio, self.orlo, self.malta, self.centro, self.z0, self.z1, self.salta, self.stretta, self.posa = raggio, orlo, malta, centro, z0, z1, salta, stretta, posa or qui

    def punto(self, az, z, o=0.0):
        r, a = self.raggio(z) + o, math.radians(az)
        x, d = self.posa(self.centro[0] + r * math.sin(a), self.centro[1] + r * math.cos(a))
        return P(x, z, d)

    def celle(self, caso):
        """(az, z, metri per grado, poligono): punti in corsi irregolari, ogni cella tagliata a metà strada dalle vicine."""
        raggio = self.raggio
        punti, z = [], self.z0
        while z < self.z1:
            h = caso.uniform(0.14, 0.24)
            giro, u, sfasa = 2 * math.pi * raggio(z), 0.0, caso.uniform(0, 360)
            while u < giro - 0.12:
                largo = caso.uniform(0.15, 0.25) if caso.random() < 0.4 else caso.uniform(0.27, 0.46)
                punti.append(((sfasa + 360 * (u + largo / 2) / giro) % 360 - 180, z + h / 2 + caso.gauss(0, 0.018)))
                u += largo
            z += h
        vaschette = {}
        for g, z in punti:
            vaschette.setdefault((int((g + 180) // 12), int((z + 3) // 0.6)), []).append((g, z))
        for g0, z0 in punti:
            k = math.radians(1) * raggio(z0)
            passi = max(1, math.ceil(1.0 / (12 * k)))
            poli = [(-0.5, -0.4), (0.5, -0.4), (0.5, 0.4), (-0.5, 0.4)]
            a, b = int((g0 + 180) // 12), int((z0 + 3) // 0.6)
            for i in range(-passi, passi + 1):
                for j in (-1, 0, 1):
                    for g, z in vaschette.get(((a + i) % 30, b + j), ()):
                        u, w = ((g - g0 + 180) % 360 - 180) * k, z - z0
                        if (u or w) and abs(u) < 1 and abs(w) < 0.8:
                            w2 = w * 2.3
                            c = (u * u + w * w2) / 2
                            q, nuovo = [u * x + w2 * y - c for x, y in poli], []
                            for n in range(len(poli)):
                                (xa, ya), (xb, yb), qa, qb = poli[n], poli[(n + 1) % len(poli)], q[n], q[(n + 1) % len(poli)]
                                if qa <= 0:
                                    nuovo.append((xa, ya))
                                if qa * qb < 0:
                                    t = qa / (qa - qb)
                                    nuovo.append((xa + (xb - xa) * t, ya + (yb - ya) * t))
                            poli = nuovo
                            if len(poli) < 3:
                                break
            if len(poli) >= 3:
                yield g0, z0, k, poli

    def pietre(self, seme):
        caso = random.Random(seme)
        for g0, z0, k, poli in self.celle(caso):
            if z0 > self.orlo(g0) - 0.05 or z0 < -0.35 or self.salta(g0 % 360, z0):
                continue
            poli = semplice(poli, 0.06)
            if len(poli) < 3:
                continue
            cx, cz, q = sum(p[0] for p in poli) / len(poli), sum(p[1] for p in poli) / len(poli), self.malta(g0, z0)
            if caso.random() < q:
                continue                                     # affogata nella malta
            stretta, alto, tondo = caso.uniform(0.9, 1.04) * self.stretta, caso.uniform(0.012, 0.045), 0.016
            n, v = len(poli), []
            inclina, storta = caso.uniform(-0.18, 0.18), caso.uniform(-0.2, 0.2)
            cima_ = self.orlo(g0) + 0.04
            for bordo, o in ((0.001, -0.05), (0.002 + tondo, alto)):
                for x, y in poli:
                    l = math.hypot(x - cx, y - cz) or 1
                    f = max(0.3, 1 - bordo * 1.25 / l) * stretta
                    xx, yy = cx + (x - cx) * f, cz + (y - cz) * f
                    v.append(self.punto(g0 + xx / k, min(z0 + yy, cima_), o + ((xx - cx) * inclina + (yy - cz) * storta if o > 0 else 0)))
            v.append(self.punto(g0 + cx / k, min(z0 + cz, cima_ - 0.01), alto + caso.uniform(0.005, 0.03)))      # la gobba
            kit.add(m.CI, v, [[n + (i + 1) % n, n + i, 2 * n] for i in range(n)] + [[(i + 1) % n, i, n + i, n + (i + 1) % n] for i in range(n)])


def semplice(poli, minimo):
    """toglie i lati troppo corti."""
    fuori = []
    for p in poli:
        if not fuori or math.dist(p, fuori[-1]) > minimo:
            fuori.append(p)
    if len(fuori) > 3 and math.dist(fuori[0], fuori[-1]) < minimo:
        fuori.pop()
    return fuori


def salta(a, z):
    a %= 360
    return vuoto(a, z, 1.0) or catena(a, z) or in_conci(a, z, 0.6) or 6.0 < z < 6.25 or (9.02 < z < 9.28 and 106 < a < 256) or (z > 10.03 and 106 < a < 256) or (62 > a > 40 and z > 6.2) or (62 <= a < 98 and z > 6.2)


def pari(a, z):
    """le pietre che spariscono nella malta."""
    return max(0.95 * intonaco(a, z), 0.03)


TORRE = Muro(raggio, orlo, pari, z0=-0.6, z1=10.3, salta=salta, stretta=1.03)


def solido(mat, giro, z0, z1, posa=None):
    """prisma dritto su un giro di (est, nord) in senso antiorario visto dall'alto."""
    n, posa = len(giro), posa or qui
    v = [P(posa(*p)[0], z, posa(*p)[1]) for z in (z0, z1) for p in giro]
    kit.add(mat, v, [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])


def spicchio(mat, muro, a0, a1, z0, z1, o0, o1, passo=4.0):
    """pezzo di muro curvo fra due azimut, due quote (la seconda può essere una funzione) e due sporgenze dal filo."""
    n, alto = max(1, round((a1 - a0) / passo)), z1 if callable(z1) else (lambda a: z1)
    for i in range(n):
        b, c = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
        v = [muro.punto(a, z, o) for o in (o1, o0) for a, z in ((b, z0), (c, z0), (c, alto(c)), (b, alto(b)))]
        kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6]] + ([[3, 0, 4, 7]] if i == 0 else []) + ([[1, 2, 6, 5]] if i == n - 1 else []))


def sasso(caso, x, d, z, r, alto=0.8, giro=None, mat=None):
    """una pietra sciolta: otto spigoli storti, con la cima più stretta."""
    a = caso.uniform(0, 3.14) if giro is None else giro + caso.gauss(0, 0.3)
    lungo, v = r * caso.uniform(0.95, 1.3), []
    for h, k in ((-0.5, 0.9), (0.15, 1.05), (0.62, 0.62)):
        for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            u, w = i * lungo * k * caso.uniform(0.78, 1.08), j * r * k * caso.uniform(0.78, 1.08)
            v.append(P(x + u * math.cos(a) - w * math.sin(a), z + r * alto * (h + caso.uniform(-0.1, 0.1)), d + u * math.sin(a) + w * math.cos(a)))
    # x, d e quota: visto dall'alto il giro x->d è orario in Blender, quindi rovesciato
    kit.add(mat or m.CI, v, [[0, 1, 2, 3], [11, 10, 9, 8]] + [[4 * s + (i + 1) % 4, 4 * s + i, 4 * s + 4 + i, 4 * s + 4 + (i + 1) % 4] for s in (0, 1) for i in range(4)])


def piatto(mat, giro, z, sotto):
    """una superficie piana su un giro anche rientrante, coi bordi che scendono."""
    from mathutils import Vector
    from mathutils.geometry import tessellate_polygon
    n = len(giro)
    pq = [qui(*p) for p in giro]
    tri = tessellate_polygon([[Vector((x, -d, 0)) for x, d in pq]])
    f = []
    for a, b, c in tri:
        (xa, da), (xb, db), (xc, dc) = pq[a], pq[b], pq[c]
        su = (xb - xa) * (da - dc) - (da - db) * (xc - xa) > 0
        f.append([a, b, c] if su else [a, c, b])
    area = sum(pq[i][0] * -pq[(i + 1) % n][1] + pq[(i + 1) % n][0] * pq[i][1] for i in range(n))
    v = [P(x, z, d) for x, d in pq] + [P(x, z - sotto, d) for x, d in pq]
    f += [[i, n + i, n + (i + 1) % n, (i + 1) % n] if area > 0 else [(i + 1) % n, n + (i + 1) % n, n + i, i] for i in range(n)]
    kit.add(mat, v, f)


def asta(p, q, s, mat=None, n=4):
    """un'asta dritta fra due punti (x, z, d)."""
    from mathutils import Vector
    a, b = Vector(P(*p)), Vector(P(*q))
    t = (b - a).normalized()
    u = t.cross(Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))).normalized()
    w = t.cross(u)
    s = s if isinstance(s, tuple) else (s, s)
    v = [c + (u * math.cos(2 * math.pi * i / n + 0.785) + w * math.sin(2 * math.pi * i / n + 0.785)) * r for c, r in ((a, s[0]), (b, s[1])) for i in range(n)]
    kit.add(mat or m.FE, [tuple(c) for c in v], [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)])


def ciuffo(x, d, z, r, h, seme, n=30, mat=None):
    """erba secca: fili sottili che si aprono."""
    caso = random.Random(seme)
    for _ in range(n):
        a, t = caso.uniform(0, 6.28), caso.uniform(0.1, 1.0)
        l, w = h * caso.uniform(0.5, 1.1), 0.02
        x0, d0, x1, d1 = x + r * 0.45 * t * math.cos(a), d + r * 0.45 * t * math.sin(a), x + r * t * math.cos(a), d + r * t * math.sin(a)
        n1, n2 = -math.sin(a) * w, math.cos(a) * w
        kit.add(mat or m.TE, [P(x0 - n1, z - 0.1, d0 - n2), P(x0 + n1, z - 0.1, d0 + n2), P(x1, z + l, d1), P(x0 + math.cos(a) * w, z - 0.1, d0 + math.sin(a) * w)], [[0, 1, 2], [1, 3, 2], [3, 0, 2], [0, 3, 1]])


def polare(a, r):
    return r * math.sin(math.radians(a)), r * math.cos(math.radians(a))


def dentro(a, giro):
    """distanza dall'asse al muro della sala lungo l'azimut a."""
    s, c, r = math.sin(math.radians(a)), math.cos(math.radians(a)), 9.0
    for (xa, ya), (xb, yb) in zip(giro, giro[1:] + giro[:1]):
        den = s * (yb - ya) - c * (xb - xa)
        if abs(den) > 1e-9:
            t, u = (xa * (yb - ya) - ya * (xb - xa)) / den, (xa * c - ya * s) / den
            if t > 0 and -1e-6 <= u <= 1 + 1e-6:
                r = min(r, t)
    return r


def pezzo(mat, v):
    """un blocco di otto spigoli (quattro sotto, quattro sopra), con le facce girate in fuori."""
    c, f = np.mean(v, axis=0), []
    for q in ([0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]):
        w = np.array([v[i] for i in q])
        n = np.cross(w[2] - w[0], w[3] - w[1])
        f.append(q if n @ (w.mean(axis=0) - c) > 0 else q[::-1])
    kit.add(mat, v, f)


def cuneo(mat, a, b, ra, rb, fuori, z0, za, zb=None):
    """spicchio pieno fra due azimut, dal raggio ra/rb di dentro a quello di fuori (funzione della quota)."""
    zb = za if zb is None else zb
    v = [P(qui(*polare(g, r))[0], z, qui(*polare(g, r))[1]) for g, r, z in
         ((a, ra, z0), (b, rb, z0), (b, fuori(z0), z0), (a, fuori(z0), z0), (a, ra, za), (b, rb, zb), (b, fuori(zb), zb), (a, fuori(za), za))]
    pezzo(mat, v)


def sbieco(a):
    """la quota del muro tagliato, dietro la faccia di fuori."""
    a %= 360
    if 104 <= a <= 255.5:
        return PIANO
    if 20 < a < 104:
        return lin(a, SBIECO)
    return LEDGE if a <= 20 or a > 316 else orlo(a) - 0.04


def corpo():
    """la massa: la faccia di malta coi vuoti e, dietro, il pieno del muro attorno alla sala."""
    tagli = {float(x) for c in BOCCHE for x in c} | {float(x) for c in FERITOIE for x in c} | {330.0, 350.0, 106.0, 255.5}
    for n, (c, su, giu, _) in enumerate(NICCHIE):
        tagli |= {c + s * w for s in (-1, 1) for w in (giu + 0.3, giu / 2, 0.01)}
    tagli |= {4.0 * i for i in range(90) if min(abs(4 * i - t) for t in tagli) > 1.2}
    tagli |= {math.degrees(math.atan2(e, n)) % 360 for e, n in STANZA}
    gg = sorted(tagli)
    gg.append(gg[0] + 360)
    zs = [-1.2, -0.3, 0.6, 1.5, 2.4, 3.2, PAVIMENTO, 4.6, 5.17, 5.75, 5.97, 6.45, 7.2, 7.9, 8.45, 8.75, 9.19, 9.46, 9.8, 10.2]
    for a, b in zip(gg, gg[1:]):
        if b - a < 0.02:
            continue
        c = (a + b) / 2
        za, zb = orlo(a + 0.12) - 0.03, orlo(b - 0.12) - 0.03
        for z0, z1 in zip(zs, zs[1:]):
            zm = (z0 + z1) / 2
            if z0 >= max(za, zb) - 0.01 or vuoto(c, zm) or any(6.45 < zm < (8.6, 9.19)[k] and abs(c - q[0]) < q[2] + 0.2 for k, q in enumerate(NICCHIE)):
                continue
            alt = lambda g, z: max(z0, min(z, za if g == a else zb))
            v = [TORRE.punto(g, alt(g, z), o) for o in (0, -0.42) for g, z in ((a, z0), (b, z0), (b, z1), (a, z1))]
            mat = m.PI if intonaco(c, zm) > 0.5 else m.PE
            kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        # il pieno, dalla faccia di dentro del guscio fino alla sala
        dietro = lambda z: raggio(z) - 0.40
        ra, rb = dentro(a, STANZA), dentro(b, STANZA)
        cuneo(m.CE, a, b, 0.02, 0.02, dietro, -1.2, PAVIMENTO)
        if 330 <= c <= 350:
            continue                                             # la breccia
        bocca = any(p < c < q for p, q in BOCCHE)
        if bocca:
            cuneo(m.CO, a, b, ra, rb, dietro, PAVIMENTO, 5.17)
            cuneo(m.CO, a, b, ra, rb, lambda z: raggio(5.5) - 1.75, 5.17, 5.97)
            cuneo(m.CO, a, b, ra, rb, dietro, 5.97, LEDGE)
        else:
            cuneo(m.CO, a, b, ra, rb, dietro, PAVIMENTO, LEDGE)
        s = sbieco(c)
        if s > LEDGE + 0.05:
            sa, sb = min(sbieco(a + 0.1), PIANO), min(sbieco(b - 0.1), PIANO)
            cuneo(m.CO, a, b, 3.15, 3.15, dietro, LEDGE, sa, sb)
    # il fondo delle nicchie, murato coi conci, e il buio in cima a quella di ponente
    for n, (c, su, giu, _) in enumerate(NICCHIE):
        spicchio(m.PE, TORRE, c - giu - 0.5, c + giu + 0.5, 6.35, 8.72 if n == 0 else 8.9, -0.65, -0.40, 4)
    spicchio(m.BU, TORRE, 197, 209, 8.9, 9.17, -0.8, -0.42, 4)
    for p, q in BOCCHE:
        spicchio(m.BU, TORRE, p, q, 5.17, 5.97, -1.74, -0.95, 4)


def blocco(mat, a, b, z0, z1, o0, o1, muro=None):
    spicchio(mat, muro or TORRE, a, b, z0, z1, o0, o1, 6)


def conci():
    """tutte le pietre squadrate sulla faccia di fuori."""
    caso = random.Random(SEME + 3)
    fuori = lambda: 0.028 + caso.uniform(-0.012, 0.016)
    for c, forza in CATENE:                                  # le catene verticali, larghe e strette alternate
        z, k = 0.75, 0
        while z < 5.8:
            h, w = caso.uniform(0.24, 0.31), (3.1, 2.3)[k % 2] + caso.uniform(-0.15, 0.15)
            if not vuoto(c, z + h / 2, 0.9) and not (c == 276.8 and k in (6, 9)) and caso.random() < 0.55 + 0.45 * forza:
                if k % 2 or caso.random() < 0.4:
                    blocco(m.PC, c - w, c + w, z + 0.008, min(z + h, 5.98) - 0.008, -0.1, fuori())
                else:
                    t = caso.uniform(-1, 1)
                    blocco(m.PC, c - w, c + t - 0.08, z + 0.008, min(z + h, 5.98) - 0.008, -0.1, fuori())
                    blocco(m.PC, c + t + 0.08, c + w, z + 0.008, min(z + h, 5.98) - 0.008, -0.1, fuori())
            z += h
            k += 1
    for a0, a1, z0, z1 in CONCI:                             # i tratti rifatti a corsi
        z = z0
        while z < z1 - 0.08:
            h = min(caso.uniform(0.2, 0.29), z1 - z)
            a = a0
            while a < a1 - 0.8:
                w = caso.uniform(3.2, 6.4)
                if a + w > a1 - 1.8:
                    w = a1 - a
                p, q = a, a + w                              # accorciato dove tocca bocche e nicchie
                while p < q and vuoto(p, z + h / 2, 0.6):
                    p += 0.3
                while q > p and vuoto(q, z + h / 2, 0.6):
                    q -= 0.3
                if q - p > 0.8 and not vuoto((p + q) / 2, z + h / 2, 0.6) and not 6.02 < z + h / 2 < 6.22:
                    alto = min(z + h, orlo(p + 0.2), orlo(q - 0.2)) - 0.008
                    if alto > z + 0.08:
                        blocco(m.PC if caso.random() < 0.9 else m.CI, p + 0.1, q - 0.1, z + 0.008, alto, -0.1, fuori())
                a += w
            z += h
    z = 6.25                                                 # i gradoni di levante: conci a corsi, che seguono lo scalino
    while z < 8.95:
        h, a = caso.uniform(0.2, 0.27), 40.1
        while orlo(min(a + 0.2, 97.9)) < z + 0.12 and a < 97.9:
            a += 0.5
        while a < 97.2:
            w = caso.uniform(4.2, 7.4)
            w = 97.9 - a if a + w > 95.5 else w
            alto = min(z + h, orlo(a + 0.2)) - 0.008
            if alto > z + 0.08:
                blocco(m.PC if caso.random() < 0.9 else m.CI, a + 0.1, a + w - 0.1, z + 0.008, alto, -0.1, fuori() + 0.05 * (caso.random() < 0.12))
            a += w
        z += h
    for p, q in BOCCHE:                                      # le bocche: spalle, soglia, arco ribassato
        for z0, z1 in ((5.17, 5.45), (5.45, 5.75)):
            for a0, a1 in ((p - 5.5 + 2 * (z0 > 5.3), p + 0.3), (q - 0.3, q + 5.5 - 2 * (z0 > 5.3))):
                blocco(m.PC, a0, a1, z0 + 0.008, z1 - 0.008, -0.6, fuori())
        for i in range(3):
            a0, w = p - 4 + i * (q - p + 8) / 3, (q - p + 8) / 3
            blocco(m.PC, a0 + 0.1, a0 + w - 0.1, 4.95, 5.16, -0.4, fuori())
        n = 7
        for i in range(n):                                   # i cunei dell'arco
            t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n
            mez, c = (q - p) / 2, (p + q) / 2
            sotto = lambda t: 5.73 + 0.24 * (1 - t * t)
            v = [TORRE.punto(c + t * mez * k, z, o) for o in (0.03 + 0.01 * (i % 2), -1.5) for t, z, k in ((t0, sotto(t0), 1), (t1, sotto(t1), 1), (t1, 6.03, 1.02), (t0, 6.03, 1.02))]
            kit.add(m.PC, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        # le guance e la volta scura della bocca restano quelle della massa
    for n, (c, su, giu, imposta) in enumerate(NICCHIE):       # le nicchie: spalle inclinate, il muro rifatto dentro, l'arco o l'architrave
        z, k = 6.45, 0
        while z < imposta - 0.05:
            h = min(0.29, imposta - z)
            w0, w1 = mezza(n, z), mezza(n, z + h)
            for s in (-1, 1):
                l = (3.4, 2.2)[k % 2]
                v = [TORRE.punto(c + s * w, zz, o) for o in (0.03, -0.45) for w, zz in ((w0, z + 0.006), (w0 + l, z + 0.006), (w1 + l, z + h - 0.006), (w1, z + h - 0.006))]
                f = [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
                kit.add(m.PC, v, f if s > 0 else [q[::-1] for q in f])
            a = c - w0 + 0.1
            while a < c + w1 - 0.6 and z > 6.44:
                w = min(caso.uniform(2.6, 4.4), c + w1 - a)
                blocco(m.PC, a, a + w - 0.12, z + 0.006, z + h - 0.006, -0.42, -0.36 + caso.uniform(-0.01, 0.015))
                a += w
            z += h
            k += 1
        if n == 0:
            for i in range(9):                               # l'arco: conci a ventaglio
                g0, g1 = math.pi * i / 9, math.pi * (i + 1) / 9
                q = lambda g, r: (c - math.cos(g) * su * r, imposta + math.sin(g) * 0.28 * (1 if r == 1 else 1.95))
                v = [TORRE.punto(*q(g, r), o) for o in (0.03 + 0.008 * (i % 2), -0.4) for g, r in ((g0, 1), (g1, 1), (g1, 1.34), (g0, 1.34))]
                kit.add(m.PC, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        else:                                                # mensole che stringono e la fessura buia in cima
            for s in (-1, 1):
                p, q = sorted((c + s * 5.0, c + s * 9.6))
                blocco(m.PC, p, q, 8.68, 8.94, -0.45, 0.035)
                p, q = sorted((c + s * 5.3, c + s * 8.6))
                blocco(m.PC, p, q, 8.95, 9.19, -0.45, 0.03)
            blocco(m.PC, c - 9, c + 9, 9.2, 9.455, -0.45, 0.05)
    for p, q in FERITOIE:
        blocco(m.PC, p - 2.5, q + 2.5, 9.34, 9.455, -0.42, 0.03)
        blocco(m.PC, p - 2.5, q + 2.5, 9.805, 9.93, -0.42, 0.03)
        blocco(m.PC, p - 2.6, p + 0.2, 9.46, 9.8, -0.42, 0.028)
        blocco(m.PC, q - 0.2, q + 2.6, 9.46, 9.8, -0.42, 0.028)


def toro(a0, a1, z, r, sporge, logoro=lambda a: 0.0):
    """cordone tondo a pezzi di mezzo metro."""
    caso = random.Random(SEME + int(a0 * 7) + int(z * 100))
    a = a0
    while a < a1 - 0.5:
        w = min(caso.uniform(4.6, 6.6), a1 - a)
        if a1 - a - w < 2:
            w = a1 - a
        if caso.random() >= logoro(a + w / 2):
            q, k = r * caso.uniform(0.94, 1.04), max(1, round(w / 3))
            prof = [(-0.25, -q)] + [(sporge - q + q * math.sin(math.pi * i / 5), -q * math.cos(math.pi * i / 5)) for i in range(6)] + [(-0.25, q)]
            n, v = len(prof), []
            for j in range(k + 1):
                g = a + 0.05 + (w - 0.1) * j / k
                v += [TORRE.punto(g, z + y, o) for o, y in prof]
            f = [[j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n][::-1] for j in range(k) for i in range(n)]
            kit.add(m.PC, v, f + [list(range(n))[::-1], list(range(k * n, k * n + n))])
        a += w


def cordoni():
    logoro = lambda a: 0.35 if 222 < a < 246 else 0.12 if 97 < a < 134 else 0.03
    for a0, a1 in ((4, 82), (98, 134.3), (153.8, 194.8), (211.2, 325)):
        toro(a0, a1, CORDONE, 0.125, 0.15, logoro)
    toro(106.8, 255.5, 10.28, 0.13, 0.17)
    for a0, a1 in ((106.8, 192.8), (213.2, 255.5)):          # la cornice sottile sotto il parapetto
        a = a0
        while a < a1 - 0.5:
            w = 6 if a1 - a > 8 else a1 - a
            blocco(m.PC, a + 0.06, a + w - 0.06, 9.08, 9.21, -0.1, 0.075)
            a += w


def fila(mat, p, q, z0, z1, caso, sporge=0.06, alto=(0.24, 0.34), lungo=(0.3, 0.62)):
    """corsi di conci appoggiati a un muro interno, da p a q (est, nord) con la stanza a sinistra; z1 può essere una funzione di t."""
    L = math.dist(p, q)
    ue, un = (q[0] - p[0]) / L, (q[1] - p[1]) / L
    cima = z1 if callable(z1) else (lambda t: z1)
    z = z0
    while z < max(cima(0), cima(1)) - 0.05:
        h, s = caso.uniform(*alto), 0.0
        while s < L - 0.03:
            w = caso.uniform(*lungo)
            if s + w > L - 0.2:
                w = L - s
            t = min(z + h, cima(s / L), cima((s + w) / L))
            if t > z + 0.06:
                o = sporge * caso.uniform(0.6, 1.3)
                pt = lambda u, k: (p[0] + ue * u - un * k, p[1] + un * u + ue * k)
                solido(mat, [pt(s + 0.008, -0.05), pt(s + w - 0.008, -0.05), pt(s + w - 0.012, o), pt(s + 0.012, o)], z + 0.007, t - 0.007)
            s += w
        z += h


def interno():
    """la sala sventrata: le tre facce di fondo con l'attacco della volta, la scala, il muro tondo di sopra, la terrazza."""
    caso = random.Random(SEME + 11)
    giro = STANZA
    # visto dall'alto la stanza sta a sinistra di chi percorre il giro al contrario (antiorario)
    muri = [(giro[i], giro[i - 1]) for i in range(5, 0, -1)][::-1]
    for p, q in muri:
        apse = max(p[1], q[1]) < -0.8
        if apse:                                             # il fondo sale più del piano d'attorno: è l'attacco della volta
            solido(m.CO, [q, p, (p[0] * 1.42, p[1] * 1.42), (q[0] * 1.42, q[1] * 1.42)][::-1], LEDGE - 0.02, 8.45)
        fila(m.PC, q, p, PAVIMENTO, 7.45 if apse else LEDGE + 0.04, caso)
        if apse:
            for k in range(4):
                s = 0.12 + 0.13 * k
                f = lambda c: (c[0] * (1 - s / 2.4), c[1] * (1 - s / 2.4))
                fila(m.PC, f(q), f(p), 7.45 + 0.26 * k, 7.45 + 0.26 * (k + 1), caso, 0.03, (0.26, 0.26))
                solido(m.CO, [q, p, f(p), f(q)], 7.46 + 0.26 * k, 7.44 + 0.26 * (k + 1))
    # la nicchietta col buio e la finestrella che guarda il mare
    fondo = lambda e0, e1, z0, z1, mat, n0=-2.36, n1=-2.2: solido(mat, [(e0, n0), (e1, n0), (e1, n1), (e0, n1)], z0, z1)
    fondo(-0.2, 0.2, 4.95, 5.2, m.BU)
    fondo(-0.36, -0.2, 4.9, 5.25, m.PC, n1=-2.17)
    fondo(0.2, 0.36, 4.9, 5.25, m.PC, n1=-2.17)
    fondo(-0.36, 0.36, 5.2, 5.42, m.PC, n1=-2.17)
    p, q = (1.32, -1.86), (1.72, -1.34)
    for z0, z1, k, mat in ((4.75, 5.85, 0.10, m.BU), (5.85, 6.05, 0.13, m.PC)):
        solido(mat, [p, q, (q[0] - k * 0.79, q[1] + k * 0.61), (p[0] - k * 0.79, p[1] + k * 0.61)], z0, z1)
    # il muro tondo di sopra, a corsi, sotto la terrazza e dietro lo sbieco
    passo = 12
    for a in range(24, 312, passo):
        z = lambda t, a=a: sbieco(a + passo * (1 - t) - (0.1 if t < 0.5 else -0.1)) - 0.02
        fila(m.CO if (a // passo) % 3 else m.PC, polare(a + passo, 3.17), polare(a, 3.17), LEDGE, z, caso, 0.05)
    # le lastre lisce in testa al muro tagliato, a levante e a ponente
    for a0, a1, n in ((22, 104, 14), (257, 314, 10)):
        for i in range(n):
            a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n
            r1 = lambda z: raggio(z) - (0.42 if a0 < 100 else -0.02)
            za, zb = sbieco(a + 0.1), sbieco(b - 0.1)
            v = []
            for g, z in ((a + 0.15, za), (b - 0.15, zb)):
                for r, y in ((3.05, -0.1), (r1(z), -0.1), (r1(z), 0.07), (3.05, 0.07)):
                    x, d = qui(*polare(g, r))
                    v.append(P(x, z + y, d))
            pezzo(m.CO, v)
    # la terrazza: chianche, il muretto basso verso il vuoto, l'erba
    for a in range(108, 252, 8):
        spicchio(m.CE, Muro(lambda z: 4.42, None, None), a + 0.1, a + 7.9, PIANO - 0.12, PIANO + 0.02, -1.35, 0.0, 4)
        if caso.random() < 0.85:
            spicchio(m.PC, Muro(lambda z: 3.4, None, None), a + 0.1, a + 7.9, PIANO, PIANO + caso.uniform(0.16, 0.3), -0.3, 0.0, 4)
    # la scala a levante: dal piano del cordone al fondo della sala
    for i in range(9):
        t0, t1 = i / 9, (i + 1) / 9
        a, b = 78 + 56 * t0, 78 + 56 * t1
        spicchio(m.PC, Muro(lambda z: 3.12, None, None), a, b, LEDGE - 0.1, LEDGE + 0.27 * (i + 1), -0.72, 0.0, 7)
    # il pilastro a ponente, i massi caduti sul piano e nella sala
    solido(m.PC, [polare(g, r) for g, r in ((262, 3.15), (238, 3.15), (238, 2.75), (262, 2.5))], LEDGE - 0.1, 7.9)
    for i in range(60):
        a, r = caso.uniform(262, 328) if i % 3 else caso.uniform(4, 60), caso.uniform(2.5, 4.3)
        if r > dentro(a, STANZA) + 0.15 and (r < 3.0 or a > 314 or a < 20):
            x, d = qui(*polare(a, r))
            sasso(caso, x, d, LEDGE + 0.03, caso.uniform(0.1, 0.24), 0.6)
    for e, n, giro_, l in ((0.0, -1.7, 0.1, 0.75), (0.8, -1.1, 0.5, 0.42), (0.1, 0.0, -0.3, 0.5)):          # le lastre cadute sul pavimento
        c, s = math.cos(giro_), math.sin(giro_)
        solido(m.CE, [(e + u * c - w * s, n + u * s + w * c) for u, w in ((-l, -0.2), (l, -0.2), (l, 0.2), (-l, 0.2))], PAVIMENTO, PAVIMENTO + 0.16)
    # i fianchi della breccia: spalle di conci rotte a scalini
    for a, segno in ((330, -1), (350, 1)):
        z = PAVIMENTO
        k = 0
        while z < min(orlo(a + segno), 6.0) - 0.15:
            h = caso.uniform(0.25, 0.36)
            for r0, r1 in ((3.0, 3.6), (3.6, 4.15), (4.15, raggio(z) - 0.08)):
                w = 1.2 + 1.6 * caso.random()
                p, q = sorted((a - segno * w * 0.5, a + segno * 3))
                solido(m.PC, [polare(p, r0 + 0.02), polare(q, r0 + 0.02), polare(q, r1), polare(p, r1)], z + 0.008, z + h - 0.008)
            z += h
            k += 1
    for i in range(16):
        a, r = caso.uniform(331, 349), caso.uniform(2.9, 4.7)
        x, d = qui(*polare(a, r))
        sasso(caso, x, d, PAVIMENTO + 0.03, caso.uniform(0.12, 0.26), 0.7)
    for i in range(46):                                      # la testa rotta dei muri lungo la breccia e verso tramontana
        a = caso.uniform(-10, 38) if i % 2 else caso.uniform(-46, -31)
        x, d = qui(*polare(a, raggio(6) - caso.uniform(0.1, 0.9)))
        sasso(caso, x, d, min(orlo(a), LEDGE) - 0.02, caso.uniform(0.1, 0.2), 0.7)


def crepa():
    """la fessura che scende dalla breccia."""
    for z0, z1, a in ((0.9, 1.8, 349.2), (1.8, 2.8, 349.5), (2.8, 4.02, 349.8)):
        spicchio(m.BU, TORRE, a - 0.55, a + 0.55, z0, z1, -0.05, 0.05, 2)


# ---- attorno (metri: est, nord dall'asse), dalle ortofoto e dalle foto da drone -----------------------------------------------------
SENTIERI = (((-9.6, 11.0), (-8.9, 7.5), (-9.0, 4.0), (-8.5, 0.5), (-8.8, -3.0), (-9.4, -5.6), (-7.9, -8.0)), ((-2.4, 8.2), (1.5, 8.0), (5.0, 7.0), (8.4, 5.0), (11.0, 2.2), (13.4, -1.0)))
MURETTI = (((-4.3, 9.6), (-1.6, 11.9)), ((-1.6, 11.9), (2.6, 11.2)))


def attorno():
    caso = random.Random(SEME + 60)
    for giro in SENTIERI:                                    # il sentiero di ghiaia bianca
        bordi = []
        for i, (e, n) in enumerate(giro):
            (ea, na), (eb, nb) = giro[max(0, i - 1)], giro[min(len(giro) - 1, i + 1)]
            L = math.dist((ea, na), (eb, nb))
            w = 0.27 + caso.uniform(-0.05, 0.08)
            bordi.append(((e - (nb - na) / L * w, n + (eb - ea) / L * w), (e + (nb - na) / L * w, n - (eb - ea) / L * w)))
        for (a, b), (c, d_) in zip(bordi, bordi[1:]):
            solido(m.SC, [a, b, d_, c], -0.3, 0.035)
    for (ea, na), (eb, nb) in MURETTI:                       # i resti del muretto a tramontana
        L, s = math.dist((ea, na), (eb, nb)), 0.0
        while s < L:
            w = caso.uniform(0.3, 0.5)
            for o in (-0.14, 0.14):
                if caso.random() < 0.85:
                    t = (s + w / 2) / L
                    x, d = qui(ea + (eb - ea) * t - (nb - na) / L * o, na + (nb - na) * t + (eb - ea) / L * o)
                    sasso(caso, x, d, 0.06, w * 0.45, 0.8, math.atan2(nb - na, eb - ea) * -1 - 0.785)
            s += w
    # la lastra di cemento coi blocchi, a maestro
    solido(m.CE, [(-7.6, 6.6), (-6.4, 4.9), (-4.4, 6.3), (-5.6, 8.0)], -0.3, 0.16)
    for i in range(3):
        solido(m.CE, [(-6.5 + 0.18 * i, 6.2 + 0.13 * i), (-5.9 + 0.18 * i, 5.35 + 0.13 * i), (-5.7 + 0.18 * i, 5.48 + 0.13 * i), (-6.3 + 0.18 * i, 6.33 + 0.13 * i)], 0.1, 0.3)
    for e, n, r in ((-7.9, 5.6, 0.75), (-7.0, 7.9, 0.6), (-5.9, 8.5, 0.55), (-8.1, 7.0, 0.5), (-6.2, 9.2, 0.4), (-4.9, 8.7, 0.35)):
        x, d = qui(e, n)
        tc.masso(m.RO, x, d, 0.02, r, SEME + int(e * 10), 0.62, 9)
    for i in range(95):                                      # il banco di roccia bucherellato: lastroni bassi e sassi al piede
        a, r = caso.uniform(0, 360), 6.0 + abs(caso.gauss(0, 3.6))
        if r > 13:
            continue
        x, d = qui(*polare(a, r))
        if i % 3:
            tc.masso(m.RO, x, d, -0.06, caso.uniform(0.5, 1.5) if r > 7 else caso.uniform(0.3, 0.6), SEME + 900 + i, caso.uniform(0.1, 0.24), 9)
        else:
            sasso(caso, x, d, 0.05, caso.uniform(0.09, 0.22), 0.8, mat=m.RO)
    x, d = qui(-8.2, -8.6)                                   # il leggio del sentiero
    asta((x, 0, d), (x, 0.95, d), 0.035, m.BU)
    kit.add(m.FE, [P(x + u, z + w, d + s + w * 0.3) for w in (0, 0.03) for u, z, s in ((-0.3, 0.9, 0.12), (0.3, 0.9, 0.12), (0.3, 1.1, -0.18), (-0.3, 1.1, -0.18))], [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


# (azimut, quota, raggio) letti sulle foto
PIANTE = ((286, 6.45, 0.42), (281, 6.5, 0.36), (24, 6.35, 0.4), (60, 4.8, 0.22), (58, 3.2, 0.2), (352, 4.0, 0.2), (351, 2.2, 0.35), (346, 1.7, 0.4), (354, 1.9, 0.3), (200, 10.5, 0.28), (173, 10.5, 0.25), (52, 5.6, 0.16))


def verde():
    caso = random.Random(SEME + 40)
    for i, (a, z, r) in enumerate(PIANTE):
        x, y, zz = TORRE.punto(a, z - r * 0.8, r * 0.1)
        tc.cespo(m, x, -y, r, r * 1.35, SEME + 500 + i, foglie=int(80 * r / 0.3), z0=zz)
    for i, (a, r, q, h) in enumerate(((8, 3.3, 0.75, 0.7), (24, 3.6, 0.9, 0.85), (40, 3.4, 0.8, 0.7), (56, 3.0, 0.5, 0.5), (0, 3.9, 0.55, 0.5), (32, 2.7, 0.6, 0.55), (318, 3.4, 0.35, 0.3))):   # il rovo sul piano a greco
        x, d = qui(*polare(a, r))
        tc.cespo(m, x, d, q, h, SEME + 600 + i, foglie=190, z0=LEDGE - 0.05)
    for i, (e, n, q) in enumerate(((-1.6, 1.7, 0.4), (1.6, 0.6, 0.4), (-1.7, -0.6, 0.3), (0.9, -1.9, 0.3), (-0.9, -1.9, 0.25))):
        x, d = qui(e, n)
        tc.cespo(m, x, d, q, q * 0.7, SEME + 640 + i, foglie=70, z0=PAVIMENTO - 0.03)
    for i, (e, n, q) in enumerate(((-6.6, 3.2, 0.5), (-9.3, 8.6, 0.6), (-3.6, 7.4, 0.45), (3.5, 9.6, 0.55), (0.5, 9.4, 0.4), (-10.0, 1.5, 0.4), (6.4, 8.2, 0.4))):
        x, d = qui(e, n)
        tc.cespo(m, x, d, q, q * 0.8, SEME + 660 + i, foglie=90, z0=-0.03)
    for i in range(80):                                      # erba al piede e fra i lastroni
        a, r = caso.uniform(-60, 80) if i % 2 else caso.uniform(0, 360), 5.85 + abs(caso.gauss(0, 0.5 if i % 2 else 2.5))
        x, d = qui(*polare(a, r))
        ciuffo(x, d, 0.03, 0.2, 0.22, SEME + 700 + i, 11, m.VF if i % 3 else m.TE)


def urto():
    n = 16
    giro = lambda r: [(-r * math.sin(2 * math.pi * i / n), r * math.cos(2 * math.pi * i / n)) for i in range(n)]
    for z0, z1 in ((-0.8, 2.0), (2.0, PAVIMENTO)):
        solido(m.PO, giro(raggio(z0 + 0.8)), z0, z1)
    for a in range(-10, 330, 20):
        alto = min(sbieco(a + 10), PIANO)
        cuneo(m.PO, a, a + 20, 2.4, 2.4, lambda z: raggio(z), PAVIMENTO, LEDGE)
        if alto > LEDGE + 0.1:
            cuneo(m.PO, a, a + 20, 3.15, 3.15, lambda z: raggio(z), LEDGE, sbieco(a + 1), sbieco(a + 19))
        if 100 < a < 250:
            cuneo(m.PO, a, a + 20, 4.45, 4.45, lambda z: raggio(z), PIANO, 10.4)


def torre():
    global TER
    TER = tc.terreno(ID)
    sol = scultura.collisioni_inizio()
    sol(False)
    corpo()
    TORRE.pietre(SEME)
    conci()
    cordoni()
    crepa()
    interno()
    attorno()
    verde()
    kit.add(m.PN, [P(0.1 * i, 2.0, 0.1 * j) for i, j in ((0, 0), (1, 0), (0, 1))], [[0, 1, 2]])      # la texture da lontano vuole il materiale nel modello: sta dentro la torre
    tc.solo_urto(urto)


def da_lontano():
    """al posto delle pietre: lo stesso profilo, coi muri tagliati e la breccia, e la pietra disegnata nella texture."""
    def quad(a, b, za, zb, o=0.03, rovescio=False):
        v = [TORRE.punto(a, za(a), o), TORRE.punto(b, za(b), o), TORRE.punto(b, zb(b), o), TORRE.punto(a, zb(a), o)]
        scultura._LONTANO.append((m.PN, v, [[0, 1, 2, 3] if rovescio else [3, 2, 1, 0]]))
    fissa = lambda z: (lambda a: z)
    gg = [330, 340, 349.9, 350.1] + [360 + x for x in (4, 20, 40, 55, 72, 88, 98, 106.9, 107.1)] + [360 + 107 + 148.4 * i / 14 for i in range(1, 14)] + [360 + x for x in (255.4, 255.6, 265, 280, 302, 314, 325, 329.8)]
    for a, b in zip(gg, gg[1:]):
        for z0, z1 in ((-0.8, 2), (2, PAVIMENTO)):
            quad(a, b, fissa(z0), fissa(z1))
        quad(a, b, fissa(PAVIMENTO), orlo)


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    immagini = scultura.pietre_texture("tmig_", SEME, {
        m.CI: ("rumore", 256, 0.12, 0.03), m.PN: ("rumore", 256, 0.11, 0.01), m.PO: ("rumore", 256, 0.11, 0.01), m.PE: ("rumore", 256, 0.16, 0.05), m.PI: ("rumore", 256, 0.12, 0.05),
        m.PC: ("rumore", 256, 0.12, 0.03), m.CE: ("conci", 256, 5, 4, 0.10, 0.72, 0.16), m.CO: ("rumore", 256, 0.14, 0.04),
        m.RO: rumore(0.2, 0.05), m.SC: rumore(0.12, 0.02), m.BU: rumore(0.02, 0.0), m.TE: rumore(0.15, 0.0), m.FE: rumore(0.03, 0.0), m.VI: rumore(0.2, 0.05), m.VF: rumore(0.15, 0.0)})
    # il muro visto da lontano: lo stesso pietrame, disegnato (2 metri per lato, si ripete senza giunte)
    n, rng = 256, np.random.default_rng(SEME)
    y, x = np.mgrid[0:n, 0:n] / n
    p = np.array([((k + (r % 2) * 0.5 + rng.uniform(-0.28, 0.28)) / 5, (r + 0.5 + rng.uniform(-0.2, 0.2)) / 10) for r in range(10) for k in range(5)])
    giro = lambda a: np.abs(a - np.round(a))
    d = np.sort(np.hypot(giro(x[..., None] - p[:, 0]), 1.45 * giro(y[..., None] - p[:, 1])), axis=2)
    fuga = np.clip((d[..., 1] - d[..., 0] - 0.008) / 0.025, 0, 1)[..., None]
    img = immagini[m.PN]
    px = np.array(img.pixels[:], np.float32).reshape(n, n, 4)
    px[..., :3] *= fuga + (1 - fuga) * np.array((0.84, 0.78, 0.7))
    img.pixels[:] = px.ravel()
    img.save()
    return immagini


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.5, True
    ob["lod1_fermi"] = ",".join((m.PN, m.CE, m.PO))
    ob["lod1_via"] = ",".join((m.VF, m.TE, m.CI, m.PE, m.FE))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-6.0))
    scultura.collisioni_fine(ID + "_collisioni")
    da_lontano()
    scultura.vesti(ob, texture())
    scultura.lontano_fine(ob, ID + "_lontano")
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
