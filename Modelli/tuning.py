"""
Il "sarto": pezzi da tuning che si adattano da soli a ogni auto (progetto: Docs/Salento/OFFICINA_PEZZI.md).

Per ogni auto legge il modello del gioco (Resources/Salento/Veicoli/<id>.fbx), ne ricava una scheda di misure e ci costruisce
sopra i pezzi del catalogo. Il modello dell'auto non si tocca.

    blender -b --python Modelli/tuning.py -- scheda 428 549 413                 # solo le misure
    blender -b --python Modelli/tuning.py -- scegli                           # sceglie i pezzi per ogni auto: Modelli/tuning_scelte.json
    blender -b --python Modelli/tuning.py -- prova <pezzo> 428 549 ...        # costruisce il pezzo senza render
    blender -b --python Modelli/tuning.py -- render <cartella> <pezzo> 428 [r,g,b] [vicino|dietro|fianco|davanti] [bozza]   # pezzo "scelto" = il consigliato; <cartella>/<pezzo>_<id>.png

Coordinate di Blender: x a sinistra dell'auto, muso verso -y, terra a z = 0, in metri.
"""
import json
import math
import os
import subprocess
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
VEICOLI = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento", "Veicoli")
VERNICE, NERO, METALLO = "vernice", "plastica_tuning", "cromo_tuning"
PELLE, CINGHIA, LENTE = "pelle_tuning", "cinghia_tuning", "lente_tuning"
GIU = Vector((0, 0, -1))


# auto col tetto dentro DettagliScocca invece che nella Scocca
TETTO_NEI_DETTAGLI = {"547"}
# la forma che le misure non sanno riconoscere
FORMA_A_MANO = {"400": "fuoristrada", "423": "fuoristrada", "422": "cassone", "543": "cassone"}
DATI = {str(v["model"]): v for v in json.load(open(os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento", "veicoli.json"),
                                                   encoding="utf-8"))["veicoli"]}
CLASSI = ("utilitaria", "berlina", "sportiva", "supercar")
SCELTE = os.path.join(ROOT, "Modelli", "tuning_scelte.json")


HA_GIA_I_FARI = {"547"}               # quattro fari supplementari di serie


def di_servizio(ident):
    v = DATI[ident]
    return v.get("targa") in ("carabinieri", "polizia", "vigili") or v["marca"].startswith("Taxi")


class Auto:
    """Un'auto aperta in Blender e la sua scheda."""

    def __init__(self, ident):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.fbx(filepath=os.path.join(VEICOLI, f"{ident}.fbx"))
        bpy.context.view_layer.update()
        self.id = ident
        self.pezzi = {o.name: o for o in bpy.data.objects if o.type == "MESH"}
        nomi = ("Scocca", "Porta0", "Porta1") + (("DettagliScocca",) if ident in TETTO_NEI_DETTAGLI else ())
        self.pelle = self._albero(lambda n: n in nomi)
        self.muso_intero = self._albero(lambda n: not n.startswith(("Ruota", "Interni", "Vetro")))
        self._misura()

    def _punti(self, nome):
        o = self.pezzi[nome]
        return [o.matrix_world @ v.co for v in o.data.vertices]

    def _albero(self, quali):
        vs, fs = [], []
        for n, o in self.pezzi.items():
            if quali(n):
                k = len(vs)
                vs += [o.matrix_world @ v.co for v in o.data.vertices]
                fs += [[k + i for i in p.vertices] for p in o.data.polygons]
        return BVHTree.FromPolygons(vs, fs)

    def sopra(self, x, y):
        """Il punto della lamiera visto dall'alto, con la sua normale; None dove c'è un vetro o il vuoto."""
        p, n, _, _ = self.pelle.ray_cast(Vector((x, y, 5)), GIU)
        return (p, n if n.z > 0 else -n) if p else None

    def davanti(self, x, z):
        """La y della prima cosa che si incontra guardando il muso da davanti (paraurti compreso)."""
        p = self.muso_intero.ray_cast(Vector((x, -6, z)), Vector((0, 1, 0)))[0]
        return p.y if p and p.y < 0 else None

    def quota(self, x, y):
        s = self.sopra(x, y)
        return s[0].z if s else None

    def _misura(self):
        sc = self._punti("Scocca")
        self.muso, self.coda = min(p.y for p in sc), max(p.y for p in sc)
        self.larga = 2 * max(abs(p.x) for p in sc)
        # il tetto senza antenne: la quota più alta della lamiera a 25 cm dalla mezzeria
        self.tetto = max(z for z in (self.quota(0.25, self.muso + k * 0.05) for k in range(int((self.coda - self.muso) / 0.05))) if z)
        # dietro: il ripiano (baule o cofano motore) è la lamiera quasi in piano dopo il lunotto
        vetro = self._punti("Vetro_Lunotto") if "Vetro_Lunotto" in self.pezzi else None
        self.vetro_fine = max(p.y for p in vetro) if vetro else 0.0
        self.vetro_inizio = min(p.y for p in vetro) if vetro else 0.0
        piani = []
        y = self.vetro_fine + 0.02
        while y < self.coda:
            s = self.sopra(0.35, y)
            if s and s[1].z > 0.80 and 0.5 * self.tetto < s[0].z < self.tetto - 0.20:
                piani.append(y)
            y += 0.02
        # coda filante (lunotto lungo e sdraiato): basta anche un ripiano corto, l'ala sul tetto starebbe a metà macchina
        minimo = 0.09 if self.vetro_fine - self.vetro_inizio > 0.60 else 0.22
        self.baule = (piani[0], piani[-1]) if piani and piani[-1] - piani[0] > minimo else None
        # la fine del tetto, dove comincia il portellone
        y = self.vetro_inizio
        for k in range(200):
            yy = self.coda - k * 0.01
            s = self.sopra(0.35, yy)
            if s and s[0].z > self.tetto - 0.16 and s[1].z > 0.8:
                y = yy
                break
        self.fine_tetto = y

    def forma(self):
        """Com'è fatta dietro: decide quali pezzi hanno senso."""
        if self.id in FORMA_A_MANO:
            return FORMA_A_MANO[self.id]
        cima = max(p.z for p in self._punti("Vetro_Parabrezza")) if "Vetro_Parabrezza" in self.pezzi else self.tetto
        if self.tetto < cima - 0.10:
            return "aperta"
        if self.tetto > 1.60:
            return "monovolume"
        if self.baule:
            return "filante" if self.vetro_fine - self.vetro_inizio > 0.60 and self.baule[1] - self.baule[0] < 0.22 else "baule"
        return "famigliare" if self.fine_tetto > 1.62 and self.coda - self.muso > 4.1 else "portellone"

    def grinta(self):
        """Quanto l'auto regge un pezzo esagerato: un punteggio, con i motivi."""
        v, lunga = DATI[self.id], self.coda - self.muso
        voci = [(v["classe"], {"utilitaria": 2, "berlina": 0, "sportiva": 3, "supercar": 5}[v["classe"]])]
        forma = self.forma()
        voci.append((forma, {"filante": 3, "portellone": 1, "famigliare": -3, "monovolume": -4}.get(forma, 0)))
        if v.get("targa") == "nera":
            voci.append(("d'epoca", -1))
        if self.tetto < 1.30:
            voci.append(("bassa", 1))
        if lunga > 4.5:
            voci.append(("lunga ed elegante", -3))
        km = v.get("maxSpeed")
        if km:
            voci += [("lentissima", -3)] if km < 33 else [("lenta", -2)] if km < 36 else [("veloce", 1)] if km > 50 else []
        return sum(n for _, n in voci), ", ".join(f"{t} {n:+d}" for t, n in voci if n)

    def scelta(self):
        """I pezzi per la coda di quest'auto, dal più adatto: il primo è quello consigliato."""
        if di_servizio(self.id):
            return []
        g, forma = self.grinta()[0], self.forma()
        suo = "Mod_Spoiler" in self.pezzi        # ha già il suo spoiler: uno discreto non serve
        if g < 0 or forma in ("aperta", "cassone", "fuoristrada"):
            return []
        if forma == "portellone":
            return (["spoiler_rally"] if g >= 3 else []) + (["visiera"] if not suo else [])
        if forma in ("baule", "filante"):
            return (["ala_enorme"] if g >= (3 if forma == "filante" else 4) else []) + (["labbro_baule"] if not suo else [])
        return []

    def tema(self):
        """Il gusto degli accessori, oltre ai pezzi della coda."""
        if di_servizio(self.id) or self.forma() in ("cassone", "fuoristrada"):
            return None
        return "epoca" if DATI[self.id].get("targa") == "nera" else None

    def accessori(self):
        if self.tema() != "epoca":
            return []
        lista = ["fari_tondi"] if posto_fari(self) else []
        if DATI[self.id]["classe"] != "supercar" and sede_portapacchi(self):
            lista += ["portapacchi", "valigia"]
        return lista

    def scheda(self):
        b = "%.2f..%.2f" % self.baule if self.baule else "no (portellone)"
        return (f"{self.id}: lunga {self.coda - self.muso:.2f} larga {self.larga:.2f} tetto {self.tetto:.2f} | "
                f"lunotto {self.vetro_inizio:.2f}..{self.vetro_fine:.2f} | fine tetto {self.fine_tetto:.2f} | baule {b} | coda {self.coda:.2f}")


class Pezzo:
    """Accumula le facce di un pezzo, materiale per materiale."""

    def __init__(self, nome):
        self.nome, self.parti = nome, {}

    def _bm(self, mat):
        return self.parti.setdefault(mat, bmesh.new())

    def loft(self, mat, anelli):
        """Anelli chiusi con lo stesso numero di punti, uniti in fila e tappati ai capi."""
        bm = self._bm(mat)
        vs = [[bm.verts.new(p) for p in a] for a in anelli]
        nuove = []
        for a, b in zip(vs, vs[1:]):
            for i in range(len(a)):
                j = (i + 1) % len(a)
                nuove.append(bm.faces.new((a[i], a[j], b[j], b[i])))
        nuove += [bm.faces.new(vs[0][::-1]), bm.faces.new(vs[-1])]
        bmesh.ops.recalc_face_normals(bm, faces=nuove)

    def lastra(self, mat, contorno, x, spessore):
        """Contorno (y, z) estruso lungo x, centrato su x."""
        self.loft(mat, [[(x + s * spessore / 2, y, z) for y, z in contorno] for s in (-1, 1)])

    def tubo(self, mat, punti, r, chiuso=False, n=6):
        """Tubo tondo lungo una linea di punti."""
        pp = [Vector(q) for q in punti]
        anelli = []
        for i, q in enumerate(pp):
            prima = pp[i - 1] if i or chiuso else q
            dopo = pp[(i + 1) % len(pp)] if i < len(pp) - 1 or chiuso else q
            t = (dopo - prima).normalized()
            su = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))
            a = t.cross(su).normalized()
            b = a.cross(t)
            anelli.append([q + a * (r * math.cos(k * math.tau / n)) + b * (r * math.sin(k * math.tau / n)) for k in range(n)])
        if chiuso:
            anelli.append(anelli[0])
        self.loft(mat, anelli)

    def tornito(self, mat, centro, asse, profilo, n=16):
        """Solido di rotazione: profilo = [(raggio, distanza lungo l'asse)]."""
        asse = Vector(asse).normalized()
        t = asse.orthogonal().normalized()
        b = asse.cross(t)
        self.loft(mat, [[Vector(centro) + asse * d + t * (r * math.cos(k * math.tau / n)) + b * (r * math.sin(k * math.tau / n)) for k in range(n)]
                        for r, d in profilo])

    def pinna(self, mat, contorno, x, spessore, smusso=0.005):
        """Come lastra, ma con gli spigoli smussati tutto attorno."""
        n = len(contorno)
        cy, cz = sum(p[0] for p in contorno) / n, sum(p[1] for p in contorno) / n
        dentro = []
        for i, (y, z) in enumerate(contorno):
            ay, az = contorno[i - 1]
            by, bz = contorno[(i + 1) % n]
            ny, nz = bz - az, ay - by
            l = math.hypot(ny, nz) or 1
            if ny * (cy - y) + nz * (cz - z) < 0:
                ny, nz = -ny, -nz
            dentro.append((y + ny / l * smusso, z + nz / l * smusso))
        h = spessore / 2
        self.loft(mat, [[(x + d, y, z) for y, z in c] for d, c in ((-h, dentro), (-h + smusso, contorno), (h - smusso, contorno), (h, dentro))])

    def bullone(self, p, n, r=0.009, h=0.007):
        t = n.orthogonal().normalized()
        b = n.cross(t)
        giro = [t * (r * math.cos(k * math.pi / 3)) + b * (r * math.sin(k * math.pi / 3)) for k in range(6)]
        self.loft(METALLO, [[p + n * d + g for g in giro] for d in (-0.004, h)])

    def oggetto(self, materiali):
        me = bpy.data.meshes.new(self.nome)
        tutto = bmesh.new()
        for i, (mat, bm) in enumerate(self.parti.items()):
            for f in bm.faces:
                f.material_index = i
            tmp = bpy.data.meshes.new("tmp")
            bm.to_mesh(tmp)
            tutto.from_mesh(tmp)
            bpy.data.meshes.remove(tmp)
            me.materials.append(materiali(mat))
        tutto.to_mesh(me)
        for p in me.polygons:
            p.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(35))
        o = bpy.data.objects.new(self.nome, me)
        bpy.context.scene.collection.objects.link(o)
        return o


# ---- catalogo ---------------------------------------------------------------------------------------
def profilo_ala(corda, spesso, n=9):
    """Profilo alare rovesciato (schiaccia a terra): punti (y, z), bordo d'attacco a y = 0."""
    su, giu = [], []
    for k in range(n + 1):
        t = (1 - math.cos(math.pi * k / n)) / 2
        s = 5 * spesso * (0.2969 * math.sqrt(t) - 0.126 * t - 0.3516 * t * t + 0.2843 * t ** 3 - 0.1015 * t ** 4)
        c = -0.055 * 4 * t * (1 - t)
        su.append((corda * t, corda * (c + s)))
        giu.append((corda * t, corda * (c - s)))
    return su + [(corda, -0.003)] + giu[-2:0:-1]


def gira(punti, gradi, dy, dz):
    a = math.radians(gradi)
    return [(dy + y * math.cos(a) - z * math.sin(a), dz + y * math.sin(a) + z * math.cos(a)) for y, z in punti]


def ala_enorme(auto):
    """Ala da pista a due piani su due piedi imbullonati: sul baule, o sul tetto se l'auto ha il portellone."""
    p = Pezzo("Mod_Opt_AlaEnorme")
    mezza = auto.larga / 2 * 0.97
    xp = min(0.46, auto.larga * 0.25)
    if auto.baule:
        a, b = auto.baule
        lungo = min(0.30, max((b - a) * 0.75, min(b - a, 0.16) - 0.03))
        y1 = b - 0.03
        y0 = y1 - lungo
        z_ala = max(auto.quota(xp, y1) + 0.34, auto.tetto + 0.04)
        y_ala = y1 - 0.10
    else:
        y1 = auto.fine_tetto - 0.05
        y0 = y1 - 0.26
        z_ala = auto.tetto + 0.24
        y_ala = y1 - 0.06
    corda, angolo = 0.30, 9
    piano = gira(profilo_ala(corda, 0.12), angolo, y_ala, z_ala)
    flap = gira(profilo_ala(0.13, 0.12), 27, y_ala + corda * 0.93, z_ala + corda * math.sin(math.radians(angolo)) + 0.035)
    # il piano scende un poco verso le punte
    xs = [mezza * t for t in (-1, -0.8, -0.55, -0.28, 0, 0.28, 0.55, 0.8, 1)]
    giu = lambda x: -0.035 * (abs(x) / mezza) ** 2
    p.loft(VERNICE, [[(x, y, z + giu(x)) for y, z in piano] for x in xs])
    p.loft(NERO, [[(x, y, z + giu(x)) for y, z in flap] for x in xs])
    # paratie ai capi, con l'angolo dietro tagliato
    ym, zm = y_ala, z_ala - 0.035
    paratia = [(ym - 0.05, zm - 0.07), (ym - 0.06, zm + 0.05), (ym + 0.06, zm + 0.13), (ym + 0.36, zm + 0.20), (ym + 0.44, zm + 0.18),
               (ym + 0.44, zm + 0.04), (ym + 0.34, zm - 0.10), (ym + 0.04, zm - 0.12)]
    for s in (-1, 1):
        p.lastra(NERO, paratia, s * (mezza + 0.006), 0.014)
        for y, z in ((ym + 0.06, zm + 0.02), (ym + 0.24, zm + 0.05)):
            p.bullone(Vector((s * (mezza + 0.013), y, z)), Vector((s, 0, 0)))
    # piedi: una lama che parte larga dalla lamiera e si stringe sotto l'ala, con la sua piastra
    for s in (-1, 1):
        x = s * xp
        base = []
        for k in range(7):
            y = y0 + (y1 - y0) * k / 6
            z = auto.quota(x, y)
            if z is not None:
                base.append((y, z))
        cima0, cima1 = y_ala + 0.05, y_ala + 0.19
        sotto = lambda y: z_ala + (y - y_ala) * math.sin(math.radians(angolo)) - 0.022 + giu(x)
        lato = lambda a, b, n, c: [(a[0] + (b[0] - a[0]) * t + c * math.sin(math.pi * t), a[1] + (b[1] - a[1]) * t) for t in (k / n for k in range(1, n))]
        A, B = (base[0][0], base[0][1] - 0.004), (base[-1][0], base[-1][1] - 0.004)
        C, E = (cima1, sotto(cima1)), (cima0, sotto(cima0))
        contorno = [(y, z - 0.004) for y, z in base] + lato(B, C, 6, -0.035) + [C, E] + lato(E, A, 6, 0.045)
        p.lastra(NERO, contorno, x, 0.012)
        # piastra: segue la lamiera, campionata fitta (sul bordo del tetto la curva affiorava)
        anelli = []
        ya, yb = base[0][0], base[-1][0]
        for k in range(13):
            y = ya + (yb - ya) * k / 12
            riga = []
            for dx in (-0.035, -0.0175, 0, 0.0175, 0.035):
                q = auto.quota(x + dx, y)
                if q is None:                # un buco nella lamiera (fessure, prese d'aria): vale il punto misurato più vicino
                    q = min(base, key=lambda b: abs(b[0] - y))[1]
                riga.append(Vector((x + dx, y, q)))
            anelli.append([v - Vector((0, 0, 0.006)) for v in riga] + [v + Vector((0, 0, 0.010)) for v in riga[::-1]])
        p.loft(NERO, anelli)
        for y in (base[1][0], base[-2][0]):
            for dx in (-0.021, 0.021):
                q = auto.sopra(x + dx, y)
                if q:
                    p.bullone(q[0] + q[1] * 0.010, q[1])
    return p


def arrotonda(punti, giri=2):
    """Smussa gli angoli di una linea aperta, lasciando fermi i capi."""
    for _ in range(giri):
        nuovi = [punti[0]]
        for a, b in zip(punti, punti[1:]):
            nuovi += [(a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25), (a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75)]
        punti = nuovi + [punti[-1]]
    return punti


def orlo(auto, x, y):
    """Partendo da y, dove finisce la lamiera in piano a quella x (tetto o baule): (y, z), o None."""
    z = auto.quota(x, y)
    if z is None:
        return None
    while y < auto.coda:
        dopo = auto.quota(x, y + 0.024)
        if dopo is None or z - dopo > 0.011:
            # il punto esatto, a passi piccoli
            for k in range(1, 9):
                q = auto.quota(x, y + 0.003)
                if q is None or z - q > 0.0022:
                    break
                y, z = y + 0.003, q
            return y, z
        y += 0.008
        z = auto.quota(x, y)
        if z is None:
            return None
    return y, z


class Bordo:
    """Il bordo posteriore di tetto o baule come curva liscia e simmetrica, ricavata da tante misure (le tacche si scartano)."""

    def __init__(self, auto, y, larghezza, calo=0.075):
        meta = [o for o in (orlo(auto, 0.02 + 0.02 * k, y) for k in range(6)) if o]
        my, mz = (float(np.median([o[c] for o in meta])) for c in (0, 1))
        pti, x = [], 0.02
        while x < larghezza:
            o = orlo(auto, x, y)
            if o and (o[1] < mz - calo or abs(o[0] - my) > 0.16):
                if x > 0.25:
                    break
            elif o:
                pti.append((x, *o))
            x += 0.01
        self.xw = pti[-1][0]
        a = np.array(pti)
        self.coef = []
        for col in (1, 2):
            buoni = np.ones(len(a), bool)
            for _ in range(3):
                m = np.stack([a[:, 0] ** e for e in (0, 2, 4)], 1)
                k = np.linalg.lstsq(m[buoni], a[buoni, col], rcond=None)[0]
                scarto = np.abs(m @ k - a[:, col])
                buoni = scarto < max(0.006, 2 * float(np.median(scarto)))
            self.coef.append(k)

    def __call__(self, x):
        return tuple(float(k[0] + k[1] * x * x + k[2] * x ** 4) for k in self.coef)


def mensola(auto, bordo, y_fine, alza, ai_lati):
    """Il labbro che prolunga la lamiera oltre il bordo; ai_lati = quanto resta della sporgenza ai capi (1 = tutta)."""
    def attacco(k, q):
        """La lamiera q metri prima del bordo; antenne, barre e fessure non contano: lì vale la pendenza normale."""
        x = bordo.xw * min(abs(k), 10) / 10
        ye, ze = bordo(x)
        z = auto.quota(x, ye + q)
        return z - ze if z is not None and -0.03 < z - ze < 0.04 else -0.17 * q

    anelli = []
    for k in range(-10, 11):
        x = bordo.xw * k / 10
        t = abs(k) / 10
        ye, ze = bordo(x)
        su = lambda q: float(np.median([attacco(k + d, q) for d in (-2, -1, 0, 1, 2)]))      # la mediana toglie le gobbe
        resta = 1 - (1 - ai_lati) * t ** 4
        lungo = max(0.03, (y_fine - 0.05 * t * t - ye) * resta)
        a = alza * resta
        sopra = [(-0.10, su(-0.10) + 0.002), (-0.06, su(-0.06) + 0.004 + 0.12 * a), (0, 0.004 + 0.25 * a), (0.35 * lungo, 0.004 + 0.33 * a),
                 (0.70 * lungo, 0.004 + 0.50 * a), (0.92 * lungo, 0.004 + 0.80 * a), (lungo, 0.004 + a)]
        sotto = [(lungo, a - 0.012), (0.85 * lungo, 0.45 * a - 0.004), (0.5 * lungo, 0.07 * a), (0.12 * lungo, -0.006), (-0.02, -0.014), (-0.10, su(-0.10) - 0.012)]
        anelli.append([(x, ye + dy, ze + dz) for dy, dz in sopra + sotto])
    return anelli


def visiera(auto):
    """Discreto: una visiera nel colore dell'auto che prolunga il tetto sopra il lunotto."""
    p = Pezzo("Mod_Opt_Visiera")
    b = Bordo(auto, auto.fine_tetto - 0.12, auto.larga / 2)
    p.loft(VERNICE, mensola(auto, b, b(0)[0] + 0.15, 0.035, 0.35))
    return p


def labbro_baule(auto):
    """Discreto: un labbro basso sul bordo del baule."""
    p = Pezzo("Mod_Opt_LabbroBaule")
    b = Bordo(auto, max(auto.baule[0], auto.baule[1] - 0.12), auto.larga / 2 * 0.9, 0.05)
    p.loft(VERNICE, mensola(auto, b, b(0)[0] + 0.05, 0.060, 0.45))
    return p


def spoiler_rally(auto):
    """Spoiler da rally: prolunga il tetto sopra il lunotto, con due pinne che scendono sui montanti e una lama nera sopra."""
    p = Pezzo("Mod_Opt_SpoilerRally")
    b = Bordo(auto, auto.fine_tetto - 0.12, auto.larga / 2)
    xw, meta = b.xw, b(0)
    xs = [xw * k / 8 for k in range(-8, 9)]
    y_fine = meta[0] + 0.23
    p.loft(VERNICE, mensola(auto, b, y_fine, 0.066, 1))
    # lama nera sopra, tenuta dalle pinne e da due piedini
    yb, zb = y_fine - 0.13, meta[1] + 0.135
    lama = gira(profilo_ala(0.18, 0.15), 12, yb, zb)
    arco = lambda x: -0.018 * (x / xw) ** 2
    p.loft(NERO, [[(x, y, z + arco(x)) for y, z in lama] for x in xs])
    for s in (-1, 1):
        x = s * xw * 0.36
        ye, ze = b(x)
        lungo = y_fine - ye
        p.lastra(NERO, [(ye + 0.55 * lungo, ze + 0.025), (ye + 0.93 * lungo, ze + 0.05), (yb + 0.10, zb + 0.012), (yb + 0.045, zb + 0.0)], x, 0.010)
    # pinne: seguono il montante accanto al lunotto e salgono fino alla lama
    for s in (-1, 1):
        x = s * (xw + 0.006)
        ye, ze = b(xw)
        basso = []
        for k in range(69):                  # fitto: dove la coda è quasi verticale la quota scende di colpo
            y = ye - 0.07 + 0.31 * k / 68
            z = auto.quota(abs(x), y)
            if z is None:
                continue
            if z < ze - 0.21:                # la pinna si ferma a metà lunotto, non arriva ai fanali
                break
            if not basso or y - basso[-1][0] > 0.035 or basso[-1][1] - z > 0.04:
                basso.append((y, min([z - 0.012] + [b[1] for b in basso])))
        fy, fz = basso[-1]
        zl = zb + arco(xw)
        giro = [(fy, fz), (fy + 0.035, fz + 0.02), (y_fine - 0.01, ze - 0.05), (y_fine + 0.055, zl - 0.02), (y_fine + 0.085, zl + 0.062),
                (y_fine + 0.02, zl + 0.062), (yb + 0.01, zl + 0.045), (yb - 0.05, zl - 0.02), (ye + 0.01, ze + 0.035), basso[0]]
        p.pinna(VERNICE, basso[:-1] + arrotonda(giro)[:-1], x, 0.022)
        for y, z in ((yb + 0.05, zl + 0.012), (yb + 0.12, zl + 0.027)):
            p.bullone(Vector((x + s * 0.011, y, z)), Vector((s, 0, 0)), 0.007, 0.005)
    return p


def sede_portapacchi(auto):
    """Dove poggia il portapacchi: (mezza larghezza, y0, y1, piano) sul baule se è abbastanza in piano, se no sul tetto."""
    def piano(xw, y0, y1):
        ys = [y0 + (y1 - y0) * k / 8 for k in range(9)]
        q = [(y, z) for y in ys for x in (0.05, xw * 0.5, xw) if (z := auto.quota(x, y)) is not None]
        if len(q) < 20:
            return None
        m, z0 = np.polyfit(*np.array(q).T, 1)
        alto = max(z - (z0 + m * y) for y, z in q)
        return None if alto > 0.06 else (float(m), float(z0) + alto)

    if auto.baule and auto.baule[1] - auto.baule[0] > 0.36:
        a, b = auto.baule
        xw, y1 = min(0.42, auto.larga * 0.26), b - 0.05
        y0 = max(a + 0.05, y1 - 0.60)
        pl = piano(xw, y0, y1)
        if pl and abs(pl[0]) < 0.22:
            return xw, y0, y1, pl
    if auto.forma() == "aperta":
        return None
    # tetto: a metà fra il parabrezza e l'orlo
    xw = auto.larga * 0.27
    alti = [y for y in (auto.muso + k * 0.03 for k in range(int((auto.coda - auto.muso) / 0.03)))
            if (z := auto.quota(xw, y)) is not None and z > auto.tetto - 0.09]
    if not alti or alti[-1] - alti[0] < 0.6:
        return None
    meta, lungo = (alti[0] + alti[-1]) / 2, min(0.95, alti[-1] - alti[0] - 0.12)
    pl = piano(xw, meta - lungo / 2, meta + lungo / 2)
    return (xw, meta - lungo / 2, meta + lungo / 2, pl) if pl else None


def portapacchi(auto):
    """Portapacchi cromato d'epoca, a tubi, con la ringhierina."""
    p = Pezzo("Mod_Opt_Portapacchi")
    xw, y0, y1, (m, z0) = sede_portapacchi(auto)
    h = 0.055
    z = lambda y, su=0.0: z0 + m * y + h + su
    r = 0.07

    def giro(su, rientro=0.0):
        pti = []
        for sx, sy, da in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
            cx, cy = sx * (xw - rientro - r), (y1 - rientro - r) if sy > 0 else (y0 + rientro + r)
            for k in range(4):
                a = math.radians(da + 30 * k)
                pti.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        return [(x, y, z(y, su)) for x, y in pti]

    p.tubo(METALLO, giro(0), 0.010, True)
    p.tubo(METALLO, giro(0.075), 0.008, True)
    for k in range(-3, 4):                       # stecche
        x = k * xw / 4
        p.tubo(METALLO, [(x, y0, z(y0)), (x, y1, z(y1))], 0.006)
    for sx in (-1, 1):                           # montantini della ringhiera e piedi
        for t in (0.18, 0.5, 0.82):
            y = y0 + (y1 - y0) * t
            p.tubo(METALLO, [(sx * xw, y, z(y)), (sx * xw, y, z(y, 0.075))], 0.006)
        for t in (0.14, 0.86):
            y = y0 + (y1 - y0) * t
            x = sx * xw * 0.93
            q = auto.quota(abs(x), y)
            q = q if q is not None else z(y) - h
            p.tubo(METALLO, [(x, y, z(y)), (x, y, q + 0.008)], 0.009)
            p.loft(NERO, [[(x + a * e, y + b * e, q + d) for a, b in ((-0.028, -0.02), (0.028, -0.02), (0.028, 0.02), (-0.028, 0.02))]
                          for e, d in ((1, -0.012), (1, 0.008), (0.7, 0.014))])
    for x in (-xw * 0.5, 0, xw * 0.5):
        for y in (y0, y1):
            p.tubo(METALLO, [(x, y, z(y)), (x, y, z(y, 0.075))], 0.006)
    return p


def valigia(auto):
    """La valigia di pelle da legare al portapacchi, con cinghie, angoli e manico."""
    p = Pezzo("Mod_Opt_Valigia")
    xw, y0, y1, (m, z0) = sede_portapacchi(auto)
    larga, prof, alta = min(0.62, xw * 1.55), min(0.40, (y1 - y0) * 0.72), 0.19
    yc = (y0 + y1) / 2
    inc = math.atan(m)
    base = Vector((0, yc, z0 + m * yc + 0.055 + 0.008))
    asse_y, asse_z = Vector((0, math.cos(inc), math.sin(inc))), Vector((0, -math.sin(inc), math.cos(inc)))
    P = lambda x, y, z: base + Vector((x, 0, 0)) + asse_y * y + asse_z * z

    def scatola(mat, x0, x1, ly, z_da, z_a, e):
        """Scatola con gli spigoli smussati, a fette lungo x."""
        def sez(x, g):
            yy, a, b = ly / 2 - g, z_da + g, z_a - g
            return [P(x, y, z) for y, z in ((-yy + e, a), (yy - e, a), (yy, a + e), (yy, b - e), (yy - e, b), (-yy + e, b), (-yy, b - e), (-yy, a + e))]
        p.loft(mat, [sez(x0, e), sez(x0 + e, 0), sez(x1 - e, 0), sez(x1, e)])

    scatola(PELLE, -larga / 2, larga / 2, prof, 0, alta, 0.016)
    scatola(CINGHIA, -larga / 2 - 0.003, larga / 2 + 0.003, prof + 0.006, alta * 0.60, alta * 0.60 + 0.012, 0.003)      # il bordo del coperchio
    for s in (-1, 1):
        x = s * larga * 0.27
        scatola(CINGHIA, x - 0.018, x + 0.018, prof + 0.014, -0.004, alta + 0.007, 0.004)
        scatola(METALLO, x - 0.024, x + 0.024, prof + 0.022, alta * 0.38, alta * 0.38 + 0.034, 0.003)
    # manico verso chi guarda da dietro
    yy = prof / 2
    p.tubo(CINGHIA, [P(-0.065, yy, alta * 0.42), P(-0.055, yy + 0.03, alta * 0.40), P(0.055, yy + 0.03, alta * 0.40), P(0.065, yy, alta * 0.42)], 0.008)
    return p


def posto_fari(auto, r=0.078):
    """Dove stanno i fari supplementari: (x, y della faccia, z del centro, z dell'appoggio), sopra il paraurti e fra i fari di serie."""
    if auto.id in HA_GIA_I_FARI:
        return None
    fari = [abs(v.x) for v in auto._punti("FariAnt")] if "FariAnt" in auto.pezzi else [auto.larga / 2]
    x = min(0.34, min(fari) - r - 0.03) if min(fari) > 0.2 else 0.27
    if x < r + 0.07:
        return None
    prof = [(z, y) for z in (0.20 + 0.01 * k for k in range(60)) if (y := auto.davanti(x, z)) is not None]
    if not prof:
        return None
    sporge = min(y for _, y in prof)
    # dal punto più sporgente si sale finché il muso rientra: lì finisce il paraurti
    z_p = max(z for z, y in prof if y < sporge + 0.025)
    gradino = auto.davanti(x, z_p + 0.02)
    if gradino is not None and gradino - sporge < 0.05:
        return None                          # muso liscio, senza un paraurti su cui avvitarli: resterebbero per aria
    sopra = [y for z, y in prof if z_p < z < z_p + 2 * r + 0.03]
    dietro = min(sopra) if sopra else sporge + 0.05
    faccia = min(sporge + 0.03, dietro - 0.075)
    return x, faccia, z_p + r + 0.022, z_p


def fari_tondi(auto):
    """Due fari tondi cromati in più, in piedi sul paraurti davanti."""
    p = Pezzo("Mod_Opt_FariTondi")
    x, y, zc, z_p = posto_fari(auto)
    r = 0.078
    for s in (-1, 1):
        c0 = Vector((s * x, y, zc))
        p.tornito(METALLO, c0, (0, 1, 0), [(r * 0.90, 0.006), (r, 0.0), (r, 0.018), (r * 0.94, 0.030), (r * 0.80, 0.052), (r * 0.50, 0.070), (r * 0.15, 0.076)])
        p.tornito(LENTE, c0, (0, 1, 0), [(r * 0.89, 0.007), (r * 0.70, -0.004), (r * 0.40, -0.011), (r * 0.08, -0.013)])
        # gambo e staffa fino al paraurti
        yb = y + 0.035
        p.tubo(METALLO, [(s * x, yb, zc - r * 0.92), (s * x, yb, z_p - 0.02)], 0.010)
        p.tubo(METALLO, [(s * x, yb, z_p + 0.004), (s * x, yb + 0.05, z_p - 0.004)], 0.012)
    return p


CATALOGO = {"ala_enorme": ala_enorme, "spoiler_rally": spoiler_rally, "visiera": visiera, "labbro_baule": labbro_baule,
            "portapacchi": portapacchi, "valigia": valigia, "fari_tondi": fari_tondi}


# ---- render di controllo ----------------------------------------------------------------------------
def materiale(nome, col=None):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*(col or {NERO: (0.018, 0.018, 0.02), METALLO: (0.7, 0.7, 0.72), PELLE: (0.22, 0.075, 0.025), CINGHIA: (0.05, 0.02, 0.01),
                                                                     LENTE: (0.95, 0.85, 0.55)}.get(nome, (0.8, 0.8, 0.8))), 1)
    b.inputs["Roughness"].default_value = 0.35
    b.inputs["Metallic"].default_value = 1.0 if nome == METALLO else 0.0
    return m


def render(auto, uscita, col, vicino=None, viste=("dietro", "fianco")):
    sc = bpy.context.scene
    if "Mod_Spoiler" in auto.pezzi:         # quello di serie si smonta, come fa l'officina
        auto.pezzi["Mod_Spoiler"].hide_render = True
    for m in bpy.data.materials:
        if m.name.startswith(VERNICE) and m.use_nodes:
            b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if b:
                for l in list(b.inputs["Base Color"].links):
                    m.node_tree.links.remove(l)
                b.inputs["Base Color"].default_value = (*col, 1)
                b.inputs["Roughness"].default_value = 0.35
    bpy.ops.mesh.primitive_plane_add(size=60)
    bpy.context.object.data.materials.append(materiale("terra", (0.30, 0.29, 0.27)))
    sole = bpy.data.objects.new("sole", bpy.data.lights.new("sole", "SUN"))
    sc.collection.objects.link(sole)
    sole.data.energy, sole.data.angle, sole.rotation_euler = 3.2, 0.05, (math.radians(48), 0, math.radians(35))
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.72, 0.85, 1)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    sc.render.engine = "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 12
    sc.render.resolution_x, sc.render.resolution_y = 800, 520
    if "bozza" in sys.argv:                  # piccola e veloce, per i fogli con tante auto
        sc.eevee.taa_render_samples = 5
        sc.render.resolution_percentage = 60
    k = (auto.coda - auto.muso) / 4.0
    if vicino:
        cam.location, cam.data.lens = vicino[0], 50
        cam.rotation_euler = (vicino[1] - vicino[0]).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{uscita}_vicino.png"
        bpy.ops.render.render(write_still=True)
        return
    for nome, da, a, f in (("dietro", (3.3 * k, auto.coda + 3.9 * k, 2.1), (0, 0.35, 0.72), 44), ("fianco", (8.5, 0, 1.1), (0, 0, 0.85), 58),
                             ("davanti", (2.4 * k, auto.muso - 3.6 * k, 1.5), (0, -0.5, 0.60), 44)):
        if nome not in viste:
            continue
        cam.location, cam.data.lens = da, f / (1 if nome == "dietro" else k)
        cam.rotation_euler = (Vector(a) - Vector(da)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{uscita}_{nome}.png"
        bpy.ops.render.render(write_still=True)


def main():
    arg = sys.argv[sys.argv.index("--") + 1:]
    if arg[0] == "scheda":
        for i in arg[1:]:
            print("SCHEDA", Auto(i).scheda())
    elif arg[0] == "scegli" and len(arg) == 1:      # tutte le auto, divise fra i processori
        tutte = [i for i, v in DATI.items() if v.get("classe") in CLASSI]
        n = max(1, min(4, os.cpu_count() or 1))
        figli = [subprocess.Popen([bpy.app.binary_path, "-b", "--python", os.path.abspath(__file__), "--", "scegli", *tutte[k::n]],
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True) for k in range(n)]
        righe = [json.loads(r[7:]) for f in figli for r in f.communicate()[0].splitlines() if r.startswith("SCELTA ")]
        righe.sort(key=lambda r: int(r["id"]))
        mancano = set(tutte) - {r["id"] for r in righe}
        with open(SCELTE, "w", encoding="utf-8", newline="\n") as f:
            f.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in righe) + "\n]\n")
        for r in righe:
            print(f"{r['id']} {r['nome']:24s} {r['forma']:12s} {r['grinta']:+d}  {' / '.join(r['pezzi']) or '-':32s} {' '.join(r['accessori']):30s} ({r['perche']})", *r.get("errori", []))
        print(f"SCELTE {len(righe)} auto, mancano {sorted(mancano)}, errori {sum(len(r.get('errori', [])) for r in righe)}")
    elif arg[0] == "scegli":
        for i in arg[1:]:
            auto = Auto(i)
            g, perche = auto.grinta()
            r = {"id": i, "nome": f"{DATI[i]['marca']} {DATI[i].get('modello', '')}", "forma": "servizio" if di_servizio(i) else auto.forma(),
                 "grinta": g, "perche": perche, "pezzi": auto.scelta(), "tema": auto.tema(), "accessori": auto.accessori(), "di_serie": "Mod_Spoiler" in auto.pezzi}
            for nome in r["pezzi"] + r["accessori"]:          # un pezzo si propone solo se si riesce davvero a costruirlo
                try:
                    CATALOGO[nome](auto)
                except Exception as e:
                    r.setdefault("errori", []).append(f"{nome}: {type(e).__name__} {e}")
            print("SCELTA " + json.dumps(r, ensure_ascii=False))
    elif arg[0] == "prova":                  # costruisce il pezzo su tante auto senza render: scheda, triangoli, ingombro
        for i in arg[2:]:
            try:
                auto = Auto(i)
                o = CATALOGO[arg[1]](auto).oggetto(materiale)
                o.data.calc_loop_triangles()
                ys, zs = [v.co.y for v in o.data.vertices], [v.co.z for v in o.data.vertices]
                print("PROVA", auto.scheda(), f"| cima auto {max(p.z for n in auto.pezzi if n.startswith(('Scocca', 'Dettagli', 'Vetro')) for p in auto._punti(n)):.2f} | pezzo {len(o.data.loop_triangles)} tri, y {min(ys):.2f}..{max(ys):.2f}, z {min(zs):.2f}..{max(zs):.2f}")
            except Exception as e:           # una sola auto strana non ferma le altre
                print("PROVA", i, "FALLITA:", type(e).__name__, e)
    elif arg[0] == "render":
        cartella, pezzo, ident = arg[1:4]
        col = tuple(float(c) for c in arg[4].split(",")) if len(arg) > 4 else (0.55, 0.03, 0.02)
        auto = Auto(ident)
        print("SCHEDA", auto.scheda())
        nomi = {"scelto": auto.scelta()[:1], "accessori": auto.accessori()}.get(pezzo) or pezzo.split("+")
        for nome in nomi:
            o = CATALOGO[nome](auto).oggetto(materiale)
            o.data.calc_loop_triangles()
            print("PEZZO", o.name, len(o.data.loop_triangles), "triangoli")
        vicino = None
        if "vicino" in arg:                  # primo piano del pezzo
            vs = [v.co for v in o.data.vertices]
            m = Vector((0.35, sum(v.y for v in vs) / len(vs), sum(v.z for v in vs) / len(vs) - 0.08))
            vicino = (m + Vector((1.0, 1.35, 0.45)), m)
        viste = [v for v in ("dietro", "fianco", "davanti") if v in arg] or ("dietro", "fianco")
        render(auto, os.path.join(cartella, f"{arg[2]}_{ident}"), col, vicino, viste)


if __name__ == "__main__":
    main()
