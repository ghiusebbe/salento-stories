"""
Il "sarto": pezzi da tuning che si adattano da soli a ogni auto (progetto: Docs/Salento/OFFICINA_PEZZI.md).

Per ogni auto legge il modello del gioco (Resources/Salento/Veicoli/<id>.fbx), ne ricava una scheda di misure e ci costruisce
sopra i pezzi del catalogo. Il modello dell'auto non si tocca.

    blender -b --python Modelli/tuning.py -- scheda 428 549 413                 # solo le misure
    blender -b --python Modelli/tuning.py -- scegli                           # sceglie i pezzi per ogni auto: Modelli/tuning_scelte.json
    blender -b --python Modelli/tuning.py -- esporta                          # dopo scegli: i pezzi per il gioco, Resources/Salento/VeicoliPezzi/<id>.bytes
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
sys.path.insert(0, os.path.join(ROOT, "Tools"))
import pezzi_officina  # noqa: E402
import veicoli_lontani  # noqa: E402

VEICOLI = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento", "Veicoli")
VERNICE, NERO, METALLO = "vernice", "plastica_tuning", "cromo_tuning"
LENTE = "lente_tuning"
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


SENZA_SPECCHIETTI = {"401"}           # tutte le altre d'epoca ne hanno già almeno uno sulla porta: sarebbero doppi


EPOCA_DA_CORSA = {"402", "546"}        # d'epoca, ma squadrate: i tubi alti ci stanno; sulle altre stonano
SENZA_FENDINEBBIA = {"403", "408", "445", "466", "516", "529"}      # cadrebbero su prese d'aria o accanto ai loro
GIA_DA_RALLY = {"410"}                # fari, allargamenti, prese d'aria, scarichi e paraspruzzi di serie
ELEGANTI = {"405", "421", "426", "445", "506", "580"}
ANCHE_FUORISTRADA = {"407"}           # portellone, ma con le quattro ruote motrici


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
        self.muso_intero = self._albero(lambda n: not n.startswith(("Ruota", "Interni", "Volante", "Vetro")))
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
        if di_servizio(self.id):
            return None
        if self.forma() in ("cassone", "fuoristrada") or self.id in ANCHE_FUORISTRADA:
            return "fuoristrada"
        if self.forma() in ("famigliare", "monovolume"):
            return "famiglia"
        if self.id in ELEGANTI:
            return "elegante"
        return "epoca" if DATI[self.id].get("targa") == "nera" else None

    def accessori(self):
        """I pezzi del tema dell'auto, poi quelli che vanno bene quasi a tutte."""
        if di_servizio(self.id):
            return []
        if self.id in GIA_DA_RALLY:
            return []
        nomi, tema = self._del_tema(), self.tema()
        comuni = [("tubi_alti", posto_tubi_alti)] if tema is None or self.id in EPOCA_DA_CORSA else []
        if tema in (None, "famiglia", "elegante"):
            comuni.append(("fendinebbia", posto_fendinebbia))
        if tema in (None, "epoca", "famiglia") and self.id != "401" and DATI[self.id]["classe"] != "supercar":
            comuni.append(("paraspruzzi", posto_paraspruzzi))
        if tema is None:
            comuni += [("doppio_scarico", posto_scarico), ("lamelle", posto_lamelle)]
        return nomi + [n for n, posto in comuni if n not in nomi and posto(self)]

    def _del_tema(self):
        if self.tema() == "fuoristrada":
            posti = (("paracolpi", posto_paracolpi), ("snorkel", posto_snorkel), ("cesto", posto_cesto), ("rollbar", posto_rollbar), ("fari_tetto", posto_fari_tetto))
            return [nome for nome, posto in posti if posto(self)]
        if self.tema() == "famiglia":
            posti = (("doppio_scarico", posto_scarico), ("mancorrenti", posto_mancorrenti), ("portapacchi", sede_portapacchi),
                     ("paraspruzzi", posto_paraspruzzi), ("tendalino", posto_tendalino), ("trombe", posto_trombe))
            return [nome for nome, posto in posti if posto(self)]
        if self.tema() == "elegante":
            posti = (("doppio_scarico", posto_scarico), ("archi_cromati", posto_parafanghi), ("minigonne", posto_minigonne),
                     ("mascotte", posto_mascotte), ("boomerang", posto_boomerang))
            return [nome for nome, posto in posti if posto(self)]
        if self.tema() != "epoca":
            return []
        # ognuno si propone solo se trova il suo posto
        posti = (("fari_tondi", posto_fari), ("quattro_fari", posto_quattro_fari), ("aletta", posto_aletta), ("lamelle", posto_lamelle),
                 ("specchietti", posto_specchietti), ("parafanghi", posto_parafanghi), ("doppio_scarico", posto_scarico),
                 ("portapacchi", lambda a: DATI[a.id]["classe"] != "supercar" and sede_portapacchi(a)))
        return [nome for nome, posto in posti if posto(self)]

    def isole(self, nome):
        """I pezzi staccati di un oggetto, ognuno come tabella di punti."""
        o = self.pezzi[nome]
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bm.transform(o.matrix_world)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
        visti, fuori = set(), []
        for v in bm.verts:
            if v in visti:
                continue
            visti.add(v)
            pila, isola = [v], []
            while pila:
                w = pila.pop()
                isola.append(w.co[:])
                for e in w.link_edges:
                    u = e.other_vert(w)
                    if u not in visti:
                        visti.add(u)
                        pila.append(u)
            fuori.append(np.array(isola))
        bm.free()
        return fuori

    def scheda(self):
        b = "%.2f..%.2f" % self.baule if self.baule else "no (portellone)"
        return (f"{self.id}: lunga {self.coda - self.muso:.2f} larga {self.larga:.2f} tetto {self.tetto:.2f} | "
                f"lunotto {self.vetro_inizio:.2f}..{self.vetro_fine:.2f} | fine tetto {self.fine_tetto:.2f} | baule {b} | coda {self.coda:.2f}")


class Pezzo:
    """Accumula le facce di un pezzo, materiale per materiale."""

    def __init__(self, nome):
        self.lenti = []                          # (centro, raggio) dei vetri dei fari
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
        anelli, a = [], None
        for i, q in enumerate(pp):
            prima = pp[i - 1] if i or chiuso else q
            dopo = pp[(i + 1) % len(pp)] if i < len(pp) - 1 or chiuso else q
            t = (dopo - prima).normalized()
            if a is None or chiuso:
                su = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0))
                a = t.cross(su).normalized()
            else:                                # nelle curve il giro di punti segue quello prima, se no il tubo si strozza
                a = (a - t * a.dot(t)).normalized()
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
        if self.lenti:                           # il disegno del vetro, steso dritto su ogni faro
            uv = me.uv_layers.new(name="UVMap").data
            for l in me.loops:
                co = me.vertices[l.vertex_index].co
                c0, r = min(self.lenti, key=lambda q: (q[0] - co).length)
                uv[l.index].uv = (0.5 + (co.x - c0.x) / (2 * r), 0.5 + (co.z - c0.z) / (2 * r))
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


RAGGIO_FARO = 0.064


def copre_targa(auto, xs, z, r):
    """Vero se uno dei fari a (x, z) finirebbe davanti alla targa anteriore."""
    t = [v for v in auto._punti("Targhe") if v.y < 0] if "Targhe" in auto.pezzi else []
    if not t:
        return False
    x0, x1, z0, z1 = min(v.x for v in t), max(v.x for v in t), min(v.z for v in t), max(v.z for v in t)
    return any(x0 - r < x < x1 + r and z0 - r * 0.7 < z < z1 + r * 0.7 for x in xs)



def _posto_a(auto, x, r):
    """Dove starebbero i fari supplementari messi a x: (x, y della faccia, z del centro, z dell'appoggio), sopra il paraurti e fra i fari di serie."""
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
    faccia = min(sporge + 0.03, dietro - r - 0.012)
    return x, faccia, z_p + r + 0.022, z_p


def posto_fari(auto, r=RAGGIO_FARO, libera=True):
    """Il posto più largo fra i fari di serie dove non si copre la targa (libera=False: la targa non conta)."""
    if auto.id in HA_GIA_I_FARI:
        return None
    fari = [abs(v.x) for v in auto._punti("FariAnt")] if "FariAnt" in auto.pezzi else [auto.larga / 2]
    x = min(0.34, min(fari) - r - 0.03) if min(fari) > 0.2 else 0.27
    if not libera:
        return _posto_a(auto, x, r)
    for d in (0, -0.03, 0.03, -0.06, 0.06, -0.09, 0.09, -0.12):
        if r + 0.07 <= x + d <= (min(fari) + 0.02 if min(fari) > 0.2 else 0.45):
            q = _posto_a(auto, x + d, r)
            if q and not copre_targa(auto, (x + d, -x - d), q[2], r):
                return q
    return None


def faro(p, c0, r, guscio):
    """Un faro tondo: calotta bombata, cornice cromata sottile, vetro incassato e appena curvo."""
    c0 = Vector(c0)
    p.tornito(guscio, c0, (0, 1, 0), [(r * 0.96, 0.010), (r * 0.98, r * 0.22), (r * 0.90, r * 0.48), (r * 0.70, r * 0.76), (r * 0.40, r * 0.94), (r * 0.08, r)], 20)
    p.tornito(METALLO, c0, (0, 1, 0), [(r * 0.89, 0.008), (r * 0.91, 0.0), (r * 0.96, -0.003), (r, 0.002), (r * 1.01, 0.012), (r * 0.97, 0.017)], 20)
    p.tornito(LENTE, c0, (0, 1, 0), [(r * 0.90, 0.007), (r * 0.72, 0.001), (r * 0.42, -0.005), (r * 0.10, -0.007)], 20)
    p.lenti.append((c0, r * 0.90))


def immagine_lente(lato=128):
    """Il vetro rigato di un faro d'epoca con la parabola dietro: grigio, scuro ai bordi, coi riflessi."""
    im = bpy.data.images.get("lente_tuning") or bpy.data.images.new("lente_tuning", lato, lato)
    v, u = np.mgrid[0:lato, 0:lato] / (lato - 1) * 2 - 1
    r = np.hypot(u, v)
    luce = 0.30 + 0.16 * np.sin(np.clip(r, 0, 1) * 9.5 + 0.6)                    # anelli della parabola
    luce += 0.30 * np.exp(-((v - 0.42 + 0.25 * u * u) / 0.16) ** 2)              # cielo riflesso in alto
    luce -= 0.16 * np.exp(-((v + 0.05) / 0.20) ** 2)                            # orizzonte scuro
    luce += 0.14 * np.exp(-((v + 0.50) / 0.18) ** 2)                            # terra riflessa in basso
    luce *= 0.90 + 0.13 * np.sign(np.sin(u * 34)) * (abs(v) < 0.80)              # righe verticali del vetro
    luce = np.where(r < 0.20, 0.62 - 1.3 * r, luce)                             # schermo della lampadina
    luce = np.where((r > 0.19) & (r < 0.24), 0.08, luce)
    luce *= np.clip((1.04 - r) / 0.16, 0.18, 1)                                 # ombra contro la cornice
    luce = np.clip(luce, 0.02, 0.95)
    px = np.ones((lato, lato, 4), np.float32)
    px[..., 0], px[..., 1], px[..., 2] = luce, luce * 0.99, luce * 0.93
    im.pixels.foreach_set(px.ravel())
    im.update()
    return im


def fari_tondi(auto):
    """Due fari tondi cromati in più, in piedi sul paraurti davanti."""
    p = Pezzo("Mod_Opt_FariTondi")
    x, y, zc, z_p = posto_fari(auto)
    r = RAGGIO_FARO
    for s in (-1, 1):
        c0 = Vector((s * x, y, zc))
        faro(p, c0, r, METALLO)
        # gambo e staffa fino al paraurti
        yb = y + 0.035
        p.tubo(METALLO, [(s * x, yb, zc - r * 0.92), (s * x, yb, z_p - 0.02)], 0.010)
        p.tubo(METALLO, [(s * x, yb, z_p + 0.004), (s * x, yb + 0.05, z_p - 0.004)], 0.012)
    return p


def posto_quattro_fari(auto):
    base = posto_fari(auto, libera=False)
    if not base:
        return None
    interno = min(abs(v.x) for v in auto._punti("FariAnt")) if "FariAnt" in auto.pezzi else 0.45
    r = min(0.074, (interno - 0.02) / 4.35)
    if r < 0.055 or auto.forma() == "aperta" or copre_targa(auto, [k * r * 1.14 for k in (-3, -1, 1, 3)], base[3] + r + 0.03, r):
        return None
    return r, base


def quattro_fari(auto):
    """Esagerato: la batteria di quattro fari da rally su una barra, davanti alla mascherina."""
    p = Pezzo("Mod_Opt_QuattroFari")
    r, (_, _, _, z_p) = posto_quattro_fari(auto)
    zc = z_p + r + 0.03
    xs = [k * r * 1.14 for k in (-3, -1, 1, 3)]
    dietro = [auto.davanti(x + d, zc + e) for x in xs for d in (-r * 0.8, 0, r * 0.8) for e in (-r * 0.8, 0, r * 0.8)]
    y = min(q for q in dietro if q is not None) - r - 0.012
    yb = max(y + 0.045, min(q for z in (0.0, 0.02) if (q := auto.davanti(0.15, z_p - z)) is not None) + 0.015)
    for x in xs:
        c0 = Vector((x, y, zc))
        faro(p, c0, r, NERO)
        p.tubo(NERO, [(x, y + 0.04, zc - r * 0.9), (x, y + 0.04, z_p + 0.012)], 0.010)
    largo = xs[-1] + r * 0.5
    p.tubo(NERO, [(-largo, y + 0.04, z_p + 0.014), (largo, y + 0.04, z_p + 0.014)], 0.013)
    for x in (-xs[-1] * 0.7, xs[-1] * 0.7):
        p.tubo(NERO, [(x, y + 0.04, z_p + 0.014), (x, yb + 0.03, z_p - 0.012)], 0.012)
    return p


class Rovescio:
    """L'auto guardata al contrario (muso al posto della coda): le ricette della coda valgono anche davanti."""

    def __init__(self, auto):
        self.auto, self.larga, self.muso, self.coda = auto, auto.larga, -auto.coda, -auto.muso

    def quota(self, x, y):
        return self.auto.quota(x, -y)


def posto_aletta(auto):
    if auto.forma() == "aperta" or "Vetro_Parabrezza" not in auto.pezzi:
        return None
    vetro = auto._punti("Vetro_Parabrezza")
    alto = max(p.z for p in vetro)
    y = max(p.y for p in vetro if p.z > alto - 0.05)
    r = Rovescio(auto)
    try:
        b = Bordo(r, -y - 0.16, auto.larga / 2, 0.09)
    except (IndexError, ValueError, TypeError):
        return None
    # il bordo trovato deve stare vicino alla cima del parabrezza
    return (r, b) if b.xw > 0.35 and abs(-b(0)[0] - y) < 0.14 else None


def aletta(auto):
    """Aletta parasole sopra il parabrezza, come negli anni Cinquanta, con il filetto cromato."""
    p = Pezzo("Mod_Opt_Aletta")
    r, b = posto_aletta(auto)
    anelli, filo = [], []
    for k in range(-10, 11):
        x, t = b.xw * k / 10, abs(k) / 10
        ye, ze = b(x)
        lungo = 0.17 * (1 - 0.45 * t ** 3)
        su = r.quota(abs(x), ye - 0.05)
        su = su - ze if su is not None and abs(su - ze) < 0.03 else 0.006
        linea = [(-0.05, su + 0.003), (0, 0.016), (0.35 * lungo, 0.016), (0.75 * lungo, 0.002), (lungo, -0.018)]
        pti = [(x, -(ye + d), ze + z) for d, z in linea] + [(x, -(ye + d), ze + z - 0.011) for d, z in linea[::-1]]
        anelli.append(pti)
        filo.append((x, -(ye + lungo), ze - 0.023))
    p.loft(VERNICE, anelli)
    p.tubo(METALLO, filo, 0.008)
    return p


def posto_lamelle(auto):
    """Il lunotto, se è abbastanza sdraiato: righe (y, z, mezza larghezza) dall'alto in basso."""
    if "Vetro_Lunotto" not in auto.pezzi or auto.id in ("541", "466"):        # la 541 le ha di serie, sulla 466 toccano lo spoiler
        return None
    vetro = auto._albero(lambda n: n == "Vetro_Lunotto")
    pti = auto._punti("Vetro_Lunotto")
    y0, y1 = min(p.y for p in pti), max(p.y for p in pti)
    z0, z1 = max(p.z for p in pti), min(p.z for p in pti)
    if y1 - y0 < 0.36 or (z0 - z1) / (y1 - y0) > 1.1:     # su un lunotto piccolo o dritto sembrano graffi
        return None
    righe = []
    n = 7
    for k in range(n):
        y = y0 + (y1 - y0) * (0.10 + 0.80 * k / (n - 1))
        larga = zc = None
        for h in range(70):
            q = vetro.ray_cast(Vector((h * 0.01, y, 5)), GIU)[0]
            if q is None:
                if h > 5:
                    break
                continue
            zc = q.z if zc is None else zc
            larga = h * 0.01
        if larga and larga > 0.25:
            z_lato = vetro.ray_cast(Vector((larga - 0.01, y, 5)), GIU)[0]
            righe.append((y, zc, larga, z_lato.z if z_lato else zc))
    if len(righe) < 5 or max((zc - zl) / larga for _, zc, larga, zl in righe) > 0.20:     # vetro troppo curvo: le lamelle si inarcano
        return None
    return righe


def lamelle(auto):
    """Lamelle nere sul lunotto, da coupé sportiva degli anni Settanta."""
    p = Pezzo("Mod_Opt_Lamelle")
    righe = posto_lamelle(auto)
    passo = (righe[-1][0] - righe[0][0]) / (len(righe) - 1)
    for y, zc, larga, zl in righe:
        anelli = []
        for k in range(-6, 7):
            x = larga * k / 6
            z = zc + (zl - zc) * (k / 6) ** 2 + 0.020
            anelli.append([(x, y - passo * 0.40, z + 0.010), (x, y + passo * 0.70, z + 0.002), (x, y + passo * 0.70, z - 0.012), (x, y - passo * 0.40, z - 0.004)])
        p.loft(NERO, anelli)
    for t in (-0.93, -0.33, 0.33, 0.93):         # le aste che le tengono
        p.tubo(NERO, [(larga * t, y, zc + (zl - zc) * t * t + 0.010) for y, zc, larga, zl in righe], 0.009)
    return p


def posto_specchietti(auto):
    if auto.id not in SENZA_SPECCHIETTI:
        return None
    y = sum(v.y for v in auto._punti("Ruota0")) / len(auto._punti("Ruota0")) + 0.10
    for k in range(12):                          # dal bordo del parafango verso il centro, dove la lamiera è in piano
        x = auto.larga / 2 - 0.10 - 0.012 * k
        s = auto.sopra(x, y)
        if s and s[1].z > 0.80 and s[0].z > 0.55:
            return x, y, s[0].z
    return None


def specchietti(auto):
    """Specchietti tondi cromati sui parafanghi davanti."""
    p = Pezzo("Mod_Opt_Specchietti")
    x, y, z = posto_specchietti(auto)
    for s in (-1, 1):
        p.tornito(METALLO, (s * x, y, z - 0.004), (0, 0, 1), [(0.024, 0), (0.024, 0.006), (0.012, 0.014)], 10)
        p.tubo(METALLO, [(s * x, y, z), (s * x, y - 0.01, z + 0.030), (s * (x + 0.012), y + 0.004, z + 0.055)], 0.007)
        c0 = Vector((s * (x + 0.012), y + 0.018, z + 0.090))
        p.tornito(METALLO, c0, (0, -1, 0), [(0.046, 0), (0.051, 0.003), (0.050, 0.009), (0.040, 0.019), (0.022, 0.026), (0.005, 0.028)], 14)
        p.tornito(NERO, c0 + Vector((0, 0.001, 0)), (0, 1, 0), [(0.046, 0), (0.045, 0.002)], 14)
    return p


def posto_parafanghi(auto):
    """Per ogni ruota il contorno del passaruota visto di fianco: [(angolo, raggio, x lamiera al bordo, x lamiera più in alto)]."""
    lato = auto._albero(lambda n: n in ("Scocca", "ParaurtiAnt", "ParaurtiPost"))
    porte = auto._albero(lambda n: n.startswith("Porta"))
    archi = []
    for nome in ("Ruota0", "Ruota2"):
        pti = auto._punti(nome)
        cy, cz = (sum(f(v[c] for v in pti) for f in (min, max)) / 2 for c in (1, 2))
        rr = (max(v.z for v in pti) - min(v.z for v in pti)) / 2
        fuori = max(v.x for v in pti)

        def x_lato(a, r):
            o = Vector((3, cy + r * math.cos(a), cz + r * math.sin(a)))
            q = lato.ray_cast(o, Vector((-1, 0, 0)))[0]
            d = porte.ray_cast(o, Vector((-1, 0, 0)))[0]
            if d is not None and (q is None or d.x > q.x):
                return None, True
            return (q.x if q is not None and q.x > fuori - 0.09 else None), False

        arco = []
        for g in range(6, 175, 6):
            a = math.radians(g)
            for k in range(60):
                r = rr * 0.92 + 0.005 * k
                x, porta = x_lato(a, r + 0.008)
                if x is not None:
                    alto, porta = x_lato(a, r + 0.062)
                    if alto is not None and not porta and abs(alto - x) < 0.07:
                        arco.append((g, r, x, alto))
                    break
        # il tratto continuo più lungo, che comprenda la cima
        tratti = [[]]
        for v in arco:
            if tratti[-1] and v[0] - tratti[-1][-1][0] > 12:
                tratti.append([])
            tratti[-1].append(v)
        arco = max(tratti, key=len)
        if len(arco) < 14:
            return None
        col = np.array(arco, float)
        for c in (1, 2, 3):                      # liscia
            f = np.polyfit((col[:, 0] - 90) / 90, col[:, c], 4)
            col[:, c] = np.polyval(f, (col[:, 0] - 90) / 90)
        archi.append((cy, cz, col))
    return archi


def parafanghi(auto):
    """Esagerato: parafanghi larghi imbullonati, da corsa."""
    p = Pezzo("Mod_Opt_Parafanghi")
    for cy, cz, col in posto_parafanghi(auto):
        g0, g1 = col[0][0], col[-1][0]
        for s in (-1, 1):
            anelli = []
            for g, r, x, alto in col:
                a = math.radians(g)
                capo = min(1, (g - g0) / 26 + 0.25, (g1 - g) / 26 + 0.25)       # si assottiglia ai capi
                sp = 0.062 * capo
                sez = [(r + 0.066, alto - 0.004), (r + 0.066, alto + 0.006), (r + 0.040, (x + alto) / 2 + 0.008), (r + 0.026, x + sp * 0.62),
                       (r + 0.010, x + sp * 0.95), (r - 0.012, x + sp), (r - 0.014, x + sp - 0.010), (r + 0.004, x + sp * 0.5), (r + 0.010, x - 0.010)]
                anelli.append([(s * xx, cy + rr * math.cos(a), cz + rr * math.sin(a)) for rr, xx in sez])
            p.loft(VERNICE, anelli)
            for g, r, x, alto in col[1:-1:3]:
                a = math.radians(g)
                rb = r + 0.053
                p.bullone(Vector((s * (alto * 0.75 + x * 0.25 + 0.007), cy + rb * math.cos(a), cz + rb * math.sin(a))), Vector((s, 0, 0)), 0.008, 0.006)
    return p


def posto_scarico(auto):
    """Le bocche dello scarico di serie, se l'auto non ha già i suoi scarichi sportivi."""
    if DATI[auto.id]["classe"] == "supercar" or (DATI[auto.id]["classe"] == "sportiva" and auto.tema() != "elegante"):
        return None
    return bocche_scarico(auto)


def bocche_scarico(auto):
    """La bocca dello scarico di serie: [(x, y, z, raggio)], una o due."""
    trovati = []
    for nome in ("Scocca", "DettagliScocca"):
        if nome not in auto.pezzi:
            continue
        for isola in auto.isole(nome):
            lo, hi = isola.min(axis=0), isola.max(axis=0)
            capo = isola[isola[:, 1] > hi[1] - 0.025]
            c0, larghi = (capo.min(axis=0) + capo.max(axis=0)) / 2, capo.max(axis=0) - capo.min(axis=0)
            if hi[1] < auto.coda - 0.25 or c0[2] > 0.36 or max(larghi[0], larghi[2]) > 0.10 or min(larghi[0], larghi[2]) < 0.018:
                continue                         # lontano dalla coda, troppo alto, troppo grosso o non tondo
            if hi[1] - lo[1] < 0.05 or (abs(c0[0]) < 0.10 and nome == "Scocca"):
                continue                         # anelli e ganci di traino
            trovati.append((float(c0[0]), float(hi[1]), float(c0[2]), float(max(larghi[0], larghi[2]) / 2)))
    bocche = []
    for t in sorted(trovati, key=lambda t: -t[1]):         # di pezzi sovrapposti resta quello più indietro
        if all(abs(t[0] - q[0]) > 0.10 for q in bocche):
            bocche.append(t)
    return bocche[:2] or None


def doppio_scarico(auto):
    """Terminale sportivo: due tubi cromati sottili, tagliati in obliquo, infilati con una fascetta sullo scarico di serie."""
    p = Pezzo("Mod_Opt_DoppioScarico")
    bocche = posto_scarico(auto)
    fondo = max(v.y for n in ("Scocca", "ParaurtiPost") if n in auto.pezzi for v in auto._punti(n))
    R, n = 0.021, 14
    for x, y, z, r0 in bocche:
        fine = max(y + 0.07, fondo + 0.015)
        r1 = max(r0, 0.017) + 0.005
        p.tornito(METALLO, (x, y - 0.055, z), (0, 1, 0), [(r1 * 0.9, 0), (r1, 0.004), (r1, 0.052), (R * 1.35, 0.075), (R * 0.9, 0.082)], n)
        p.tornito(NERO, (x, y - 0.035, z), (0, 1, 0), [(r1, 0), (r1 + 0.004, 0.002), (r1 + 0.004, 0.016), (r1, 0.018)], n)      # fascetta
        for s in (-1, 1):
            def anello(t, r, taglio=0.0, dentro=0.0):
                cx = x + s * (R + 0.004) * min(1, 0.35 + t * 2.2)
                cy, cz = y + (fine - y) * t - dentro, z - 0.010 * t * t
                return [(cx + r * math.cos(k * math.tau / n), cy + taglio * math.sin(k * math.tau / n), cz + r * math.sin(k * math.tau / n)) for k in range(n)]
            p.loft(METALLO, [anello(0, R * 0.9), anello(0.3, R), anello(0.6, R), anello(0.86, R), anello(0.97, R, 0.010), anello(1, R * 1.07, 0.012),
                             anello(1, R * 0.90, 0.012, 0.001)])
            p.loft(NERO, [anello(1, R * 0.90, 0.012, 0.0005), anello(1, R * 0.80, 0.010, 0.004), anello(1, R * 0.74, 0.0, 0.030)])
    return p


# ---- fuoristrada e pickup ---------------------------------------------------------------------------
def raccorda(punti, r, n=5):
    """Una linea spezzata con gli angoli piegati a raggio r, come un tubo curvato."""
    pp = [Vector(q) for q in punti]
    fuori = [pp[0]]
    for a, b, c in zip(pp, pp[1:], pp[2:]):
        u, v = (a - b), (c - b)
        d = min(r, u.length * 0.48, v.length * 0.48)
        p0, p1 = b + u.normalized() * d, b + v.normalized() * d
        fuori += [p0 * (1 - t) ** 2 + b * (2 * t * (1 - t)) + p1 * t * t for t in (k / n for k in range(n + 1))]
    return fuori + [pp[-1]]


def dall_alto(auto, x, y):
    """Come Auto.quota, ma conta anche i dettagli: il tetto di tela o bianco di un fuoristrada sta lì."""
    q = [h.z for s in (-1, 1) if (h := auto.muso_intero.ray_cast(Vector((s * x, y, 5)), GIU)[0]) is not None]
    return max(q) if q else None


def di_lato(auto, y, z):
    """Dove comincia la lamiera sul lato destro (x negativo), guardando da fuori."""
    h = auto.muso_intero.ray_cast(Vector((-3, y, z)), Vector((1, 0, 0)))[0]
    return h.x if h is not None and h.x < -auto.larga * 0.28 else None


def campo_tetto(auto):
    """(y davanti, y dietro) della parte piana del tetto."""
    ys = [auto.muso + k * 0.02 for k in range(int((auto.coda - auto.muso) / 0.02))]
    cime = [(y, z) for y in ys if (z := dall_alto(auto, 0.05, y)) is not None]
    alto = max(z for _, z in cime)
    piani = [y for y, z in cime if z > alto - 0.07]
    return piani[0], piani[-1]


def posto_paracolpi(auto):
    """(mezza larghezza, z sotto, z sopra, y sotto, y sopra): davanti alla mascherina, fuori dalla targa, senza toccare niente."""
    fari = auto._punti("FariAnt")
    davanti = [v for v in fari if v.y < auto.muso + 0.45]
    alto = max(v.z for v in davanti)
    xw = min(0.36, auto.larga * 0.235)
    # i tubi dritti non passano davanti ai fari: o stanno più in dentro, o più in fuori
    xs = sorted(abs(v.x) for v in davanti if v.z > alto - 0.12)
    if xs[0] - 0.035 < xw:
        xw = xs[0] - 0.035 if xs[0] > 0.26 else min(next((a for a, b in zip(xs, xs[1:]) if b - a > 0.06), xs[-1]) + 0.045, auto.larga / 2 - 0.12)
    prof = {}
    for k in range(60):
        z = 0.25 + k * 0.015
        q = [y for x in (0.0, xw * 0.5, xw - 0.03, xw + 0.03) if (y := auto.davanti(x, z)) is not None]
        if q:
            prof[z] = min(q)
    punta = min(prof.values())
    paraurti = [z for z, y in prof.items() if y < punta + 0.05 and z < alto - 0.12]
    if not paraurti:
        return None
    z0, z1 = max(paraurti[0] + 0.03, 0.34), alto + 0.03
    targa = [v for v in auto._punti("Targhe") if v.y < 0] if "Targhe" in auto.pezzi else []
    if targa and any(min(v.x for v in targa) - 0.03 < s * xw < max(v.x for v in targa) + 0.03 for s in (-1, 1)):
        z0 = max(z0, max(v.z for v in targa) + 0.045)             # i piedi stanno sopra la targa
    y0 = punta - 0.055
    # in alto segue la mascherina, ma fra i due capi il tubo è dritto: arretra solo finché non tocca niente
    y1 = min(min(y for z, y in prof.items() if abs(z - z1) < 0.06) - 0.06, y0 + 0.10)
    for z, y in prof.items():
        if z0 < z < z1:
            t = (z - z0) / (z1 - z0)
            if t > 0.1 and y0 + (y1 - y0) * t > y - 0.035:
                y1 = min(y1, y0 + (y - 0.035 - y0) / t)
    return xw, z0, z1, y0, y1


def paracolpi(auto):
    """Paracolpi a tubi davanti alla mascherina."""
    p = Pezzo("Mod_Opt_Paracolpi")
    xw, z0, z1, y0, y1 = posto_paracolpi(auto)
    y = lambda z: y0 + (y1 - y0) * (z - z0) / (z1 - z0)
    arco = [(-xw, y0 + 0.10, z0), (-xw, y0, z0), (-xw * 0.94, y(z1), z1), (xw * 0.94, y(z1), z1), (xw, y0, z0), (xw, y0 + 0.10, z0)]
    p.tubo(NERO, raccorda(arco, 0.09), 0.023, n=10)
    # la traversa sta sopra la targa
    t = [v.z for v in auto._punti("Targhe") if v.y < 0] if "Targhe" in auto.pezzi else []
    zt = min(max(z0 + (z1 - z0) * 0.55, (max(t) + 0.05) if t else 0), z1 - 0.10)
    xt = xw * (1 - 0.06 * (zt - z0) / (z1 - z0))
    p.tubo(NERO, [(-xt, y(zt), zt), (xt, y(zt), zt)], 0.017, n=8)
    for s in (-1, 1):
        x = s * xw * 0.42
        p.tubo(NERO, [(x, y(zt), zt), (x, y(z1), z1)], 0.014, n=8)
        p.loft(NERO, [[(s * xw + a, y0 + d, z0 + b) for a, b in ((-0.03, -0.035), (0.03, -0.035), (0.03, 0.035), (-0.03, 0.035))] for d in (0.035, 0.12)])
        if t and z0 > max(t):                    # piede alzato sopra la targa: una staffa scende fino al paraurti
            p.loft(NERO, [[(s * xw + a, y0 + d, z0 + b) for a, b in ((-0.022, -0.12), (0.022, -0.12), (0.022, 0.03), (-0.022, 0.03))] for d in (0.085, 0.118)])
        p.bullone(Vector((s * xw, y0 + 0.037, z0 - 0.028)), Vector((0, -1, 0)), 0.007, 0.006)
    return p


def posto_snorkel(auto):
    """Il giro della presa d'aria: esce dal parafango destro e sale lungo il montante del parabrezza fin sopra il tetto."""
    vetro = auto._punti("Vetro_Parabrezza") if "Vetro_Parabrezza" in auto.pezzi else []
    if not vetro:
        return None
    bassi = [v for v in vetro if v.z < min(q.z for q in vetro) + 0.06]
    alti = [v for v in vetro if v.z > max(q.z for q in vetro) - 0.06]
    b, a = max(bassi, key=lambda v: abs(v.x)), max(alti, key=lambda v: abs(v.x))         # gli angoli del vetro: lì accanto c'è il montante
    yb, zb, yt, zt = b.y, b.z, a.y, a.z
    y_fine = campo_tetto(auto)[0]
    return yb, zb, yt, zt, y_fine


def snorkel(auto):
    """Presa d'aria alta, da guado, sul lato destro."""
    p = Pezzo("Mod_Opt_Snorkel")
    yb, zb, yt, zt, _ = posto_snorkel(auto)
    tetto = max(dall_alto(auto, 0.05, yt + 0.1) or 0, zt)
    r = 0.030

    def fuori(y, z):
        q = [x for d in (-0.03, 0, 0.03) for e in (-0.03, 0, 0.03) if (x := di_lato(auto, y + d, z + e)) is not None]
        return (min(q) if q else None)
    y_par = yb - 0.22
    z_par = min(zb, dall_alto(auto, 0.05, y_par)) - 0.10          # sotto l'orlo del cofano
    linea = []
    x = fuori(y_par, z_par)
    linea.append((x - r * 0.6, y_par, z_par))
    linea.append((x - r * 0.6, yb - 0.03, z_par + 0.03))
    # lungo il montante: una retta sola, scostata quanto basta per non entrare nella lamiera (specchietti esclusi)
    n = 6
    prese = []
    for k in range(n + 1):
        t = k / n
        for d in (0.0, 0.03, 0.06, 0.09):
            h = auto.pelle.ray_cast(Vector((-3, yb + (yt - yb) * t + d, zb + (zt - zb) * t)), Vector((1, 0, 0)))[0]
            if h is not None and h.x < -auto.larga * 0.25:
                prese.append((t, h.x))
                break
    m, q0 = np.polyfit(*np.array(prese).T, 1)
    q0 += min(x - (m * t + q0) for t, x in prese) - r * 0.9
    linea += [(float(m * k / n + q0), yb + (yt - yb) * k / n - 0.01, zb + (zt - zb) * k / n) for k in range(1, n + 1)]
    x1, y1, _ = linea[-1]
    linea.append((x1, y1 + 0.01, tetto + 0.09))
    p.tubo(NERO, raccorda(linea, 0.07), r, n=10)
    # borchia sul parafango, fascette sul montante, testa girata avanti
    xa, ya, za = linea[0]
    p.loft(NERO, [[(xa + d, ya + e * a, za + e * b) for a, b in ((-0.075, -0.045), (0.09, -0.045), (0.105, 0.0), (0.09, 0.05), (-0.055, 0.05), (-0.085, 0.0))]
                  for d, e in ((0.045, 1.0), (-0.004, 1.0), (-0.020, 0.82))])
    for t in (3, 6):
        q = Vector(linea[t])
        p.tornito(METALLO, q - Vector((0, 0, 0.012)), Vector(linea[t + 1]) - Vector(linea[t - 1]), [(r + 0.004, 0.0), (r + 0.004, 0.022)], 10)
    z = tetto + 0.09
    b, h = 0.042, 0.055
    p.loft(NERO, [[(x1 + e * i, y1 + d, z + h * 0.55 + e * j) for i, j in ((-b, -h), (b, -h), (b * 1.0, h * 0.6), (b * 0.6, h), (-b * 0.6, h), (-b, h * 0.6))]
                  for d, e in ((0.055, 0.75), (0.035, 1.0), (-0.055, 1.0), (-0.065, 0.93))])
    for k in range(4):                           # griglia
        zz = z + h * 0.55 - h * 0.7 + k * h * 0.42
        p.tubo(METALLO, [(x1 - b * 0.75, y1 - 0.067, zz), (x1 + b * 0.75, y1 - 0.067, zz)], 0.0035)
    return p


def posto_cesto(auto):
    if auto.forma() == "cassone":
        return None
    a, b = campo_tetto(auto)
    a, b = a + 0.30, b - 0.12                    # davanti resta il posto per la barra dei fari
    if b - a < 0.8:
        return None
    b = min(b, a + 1.35)
    xw = auto.larga * 0.5 - 0.20
    cima = dall_alto(auto, 0.05, (a + b) / 2)
    while xw > 0.40 and cima - (dall_alto(auto, xw, (a + b) / 2) or 0) > 0.035:      # su un tetto bombato si stringe
        xw -= 0.01
    while b - a > 0.9 and cima - (dall_alto(auto, xw, b) or 0) > 0.06:
        b -= 0.02
    q = np.array([(y, z) for k in range(9) for x in (0.05, xw * 0.5, xw) if (z := dall_alto(auto, x, (y := a + (b - a) * k / 8))) is not None])
    m, z0 = np.polyfit(q[:, 0], q[:, 1], 1)
    return xw, a, b, float(m), float(z0 + (q[:, 1] - m * q[:, 0] - z0).max())


def cesto(auto):
    """Portapacchi a cesto nero, largo quasi quanto il tetto."""
    p = Pezzo("Mod_Opt_Cesto")
    xw, y0, y1, m, z0 = posto_cesto(auto)
    z = lambda y, su=0.0: z0 + m * y + 0.05 + su
    giro = lambda su: raccorda([(0, y0, z(y0, su)), (xw, y0, z(y0, su)), (xw, y1, z(y1, su)), (-xw, y1, z(y1, su)), (-xw, y0, z(y0, su)), (0, y0, z(y0, su))], 0.09)[:-1]
    p.tubo(NERO, giro(0), 0.014, True, 8)
    p.tubo(NERO, giro(0.11), 0.014, True, 8)
    n = 8
    for k in range(1, n):                        # doghe
        y = y0 + (y1 - y0) * k / n
        p.loft(NERO, [[(x, y + a, z(y) + b) for a, b in ((-0.022, -0.006), (0.022, -0.006), (0.022, 0.006), (-0.022, 0.006))] for x in (-xw, xw)])
    for s in (-1, 1):
        for t in (0.1, 0.37, 0.63, 0.9):
            y = y0 + (y1 - y0) * t
            p.tubo(NERO, [(s * xw, y, z(y)), (s * xw, y, z(y, 0.11))], 0.010)
        for t in (0.1, 0.5, 0.9):                # piedi: scendono fino alla lamiera
            y = y0 + (y1 - y0) * t
            q = dall_alto(auto, xw * 0.97, y)
            p.tubo(NERO, [(s * xw * 0.97, y, z(y)), (s * xw * 0.97, y, q + 0.005)], 0.013)
            p.loft(NERO, [[(s * xw * 0.97 + a * e, y + b * e, q + d) for a, b in ((-0.03, -0.035), (0.03, -0.035), (0.03, 0.035), (-0.03, 0.035))]
                          for e, d in ((1, -0.012), (1, 0.008), (0.7, 0.016))])
        for x in (0.45,):
            for y in (y0, y1):
                p.tubo(NERO, [(s * xw * x, y, z(y)), (s * xw * x, y, z(y, 0.11))], 0.010)
    return p


def posto_rollbar(auto):
    """(y, mezza larghezza, z della sponda, z in alto, y dei piedi dei puntoni) subito dietro la cabina."""
    if auto.forma() != "cassone":
        return None
    _, dietro = campo_tetto(auto)
    xw = auto.larga / 2 - 0.11
    y = dietro + 0.05
    tetto = dall_alto(auto, 0.05, dietro - 0.1)
    while y < auto.coda - 0.9 and ((q := dall_alto(auto, xw * 0.9, y)) is None or q > tetto - 0.30):
        y += 0.02
    y += 0.10
    return y, xw, dall_alto(auto, xw, y), tetto + 0.05, min(y + 0.75, auto.coda - 0.35)


def rollbar(auto):
    """Roll-bar sul cassone: due archi vicini e i puntoni all'indietro."""
    p = Pezzo("Mod_Opt_RollBar")
    y, xw, z0, z1, yp = posto_rollbar(auto)
    xs = xw * 0.80
    for d in (0.0, 0.13):
        zb = [dall_alto(auto, xw, y + d) or z0 for _ in (0,)][0]
        p.tubo(NERO, raccorda([(-xw, y + d, zb), (-xs, y + d, z1 - d * 0.25), (xs, y + d, z1 - d * 0.25), (xw, y + d, zb)], 0.14, 7), 0.028, n=10)
    for s in (-1, 1):
        zp = dall_alto(auto, xw, yp) or z0
        t = 0.80
        alto = Vector((s * (xw + (xs - xw) * t), y + 0.13, z0 + (z1 - z0) * t))
        p.tubo(NERO, [alto, (s * xw, yp, zp)], 0.022, n=8)
        for t in (0.45, 0.80):
            a = (s * (xw + (xs - xw) * t), y, z0 + (z1 - z0) * t)
            p.tubo(NERO, [a, (a[0], y + 0.13, a[2])], 0.016)
        for yy, zz, l in ((y + 0.065, z0, 0.13), (yp, zp, 0.06)):          # piastre sulla sponda
            p.loft(NERO, [[(s * xw + a * e, yy + b * e, zz + d) for a, b in ((-0.045, -l), (0.045, -l), (0.045, l), (-0.045, l))]
                          for e, d in ((1, -0.012), (1, 0.008), (0.92, 0.014))])
            for b in (-l * 0.8, l * 0.8):
                p.bullone(Vector((s * (xw - 0.033), yy + b, zz + 0.012)), Vector((0, 0, 1)), 0.008, 0.006)
    return p


def posto_fari_tetto(auto):
    a, b = campo_tetto(auto)
    return (a + 0.12, auto.larga * 0.5 - 0.24) if b - a > 0.45 else None


def fari_tetto(auto):
    """Esagerato: cinque fari tondi su una barra sopra il parabrezza."""
    p = Pezzo("Mod_Opt_FariTetto")
    y, xw = posto_fari_tetto(auto)
    r = min(0.078, xw / 4.9)
    n = 5
    xs = [(k - (n - 1) / 2) * (xw - r) * 2 / (n - 1) for k in range(n)]
    zt = max(dall_alto(auto, abs(x), y + d) for x in xs for d in (-0.06, 0, 0.06))
    zb = zt + 0.035
    for x in xs:
        faro(p, (x, y - r * 0.55, zb + r + 0.014), r, NERO)
        p.tubo(NERO, [(x, y, zb), (x, y, zb + r * 0.6)], 0.011)
    p.tubo(NERO, [(-xw, y, zb), (xw, y, zb)], 0.015, n=8)
    for s in (-1, 1):
        x = s * xw * 0.93
        q = dall_alto(auto, abs(x), y)
        p.tubo(NERO, [(x, y, zb), (x, y, q)], 0.014)
        p.loft(NERO, [[(x + a * e, y + b * e, q + d) for a, b in ((-0.03, -0.035), (0.03, -0.035), (0.03, 0.035), (-0.03, 0.035))]
                      for e, d in ((1, -0.012), (1, 0.008), (0.7, 0.016))])
    return p


# ---- familiari e monovolume -------------------------------------------------------------------------
HA_GIA_LE_BARRE = {"404"}


def posto_mancorrenti(auto):
    """(x, y0, y1): dove il tetto comincia a curvare verso il fianco."""
    if auto.id in HA_GIA_LE_BARRE:
        return None
    a, b = campo_tetto(auto)
    a, b = a + 0.12, b - 0.08
    x = auto.larga / 2
    ys = [a + (b - a) * k / 6 for k in range(7)]
    while x > 0.35 and any((z := dall_alto(auto, x, y)) is None or z < dall_alto(auto, 0.05, y) - 0.055 for y in ys):
        x -= 0.01
    return (x, a, b) if x > 0.35 and b - a > 1.0 else None


def mancorrenti(auto):
    """Barre lunghe sul tetto, una per lato."""
    p = Pezzo("Mod_Opt_Mancorrenti")
    x, y0, y1 = posto_mancorrenti(auto)
    n = 10
    for s in (-1, 1):
        ys = [y0 + 0.10 + (y1 - y0 - 0.20) * k / n for k in range(n + 1)]
        linea = [(s * x, y0, dall_alto(auto, x, y0) + 0.004)] + [(s * x, y, dall_alto(auto, x, y) + 0.048) for y in ys] + [(s * x, y1, dall_alto(auto, x, y1) + 0.004)]
        p.tubo(METALLO, raccorda(linea, 0.05, 3), 0.013, n=8)
        for t in (0.0, 0.36, 0.68, 1.0):
            y = y0 + (y1 - y0) * t
            z = dall_alto(auto, x, y)
            lungo = 0.05
            p.loft(NERO, [[(s * x + a * e, y + b * e, z + d) for a, b in ((-0.018, -lungo), (0.018, -lungo), (0.018, lungo), (-0.018, lungo))]
                          for e, d in ((1, -0.012), (1, 0.006), (0.7, 0.016 if t in (0, 1) else 0.048))])
    return p


def posto_paraspruzzi(auto):
    """Per ogni ruota (x interno, x esterno, y, z dove tocca la carrozzeria)."""
    posti = []
    for k in range(4):
        r = np.array(auto._punti(f"Ruota{k}"))
        lo, hi = r.min(axis=0), r.max(axis=0)
        x0, x1 = float(lo[0]), float(hi[0])
        for d in (0.045, 0.06, 0.08, 0.10, 0.13):
            y = float(hi[1]) + d
            su = [auto.muso_intero.ray_cast(Vector((x0 + (x1 - x0) * t, y, 0.05)), Vector((0, 0, 1)))[0] for t in (0.35, 0.6, 0.85)]
            if all(q is not None and 0.16 < q.z < 0.42 for q in su):
                posti.append((x0, x1, y, max(q.z for q in su)))
                break
    dietro = [q for q in posti if q[2] > 0]
    return posti if len(dietro) == 2 else None


def paraspruzzi(auto):
    """Paraspruzzi di gomma dietro le ruote, col filetto cromato in fondo."""
    p = Pezzo("Mod_Opt_Paraspruzzi")
    for x0, x1, y, z in posto_paraspruzzi(auto):
        zb = 0.10
        p.loft(NERO, [[(a, y + d + (z - zz) * 0.12, zz) for a, d in ((x0, 0), (x1, 0), (x1, 0.008), (x0, 0.008))] for zz in (z + 0.015, (z + zb) / 2, zb)])
        yb = y + (z - zb - 0.02) * 0.12
        p.loft(METALLO, [[(x, yb + d, zb + e) for d, e in ((-0.003, 0.012), (0.012, 0.012), (0.012, 0.030), (-0.003, 0.030))] for x in (x0 + 0.008, x1 - 0.008)])
    return p


def posto_tendalino(auto):
    """Solo sul furgone da vacanza: il fianco destro è alto e dritto."""
    if auto.id != "425":
        return None
    a, b = campo_tetto(auto)
    return a + 0.35, b - 0.25


def tendalino(auto):
    """Tendalino arrotolato nel suo cassonetto, lungo il bordo destro del tetto."""
    p = Pezzo("Mod_Opt_Tendalino")
    y0, y1 = posto_tendalino(auto)
    z = 1.70
    x = min(q for k in range(9) for dz in (-0.05, 0, 0.05) if (q := di_lato(auto, y0 + (y1 - y0) * k / 8, z + dz)) is not None) - 0.012
    sez = [(0.0, -0.05), (0.0, 0.05), (-0.03, 0.062), (-0.075, 0.050), (-0.098, 0.015), (-0.098, -0.020), (-0.080, -0.050), (-0.03, -0.058)]
    p.loft(METALLO, [[(x + a, y, z + b) for a, b in sez] for y in (y0, y1)])
    for y, d in ((y0, -1), (y1, 1)):
        p.loft(NERO, [[(x - 0.045 + (a + 0.045) * e, y + d * g, z + b * e) for a, b in sez] for g, e in ((-0.012, 1.07), (0.014, 1.07), (0.022, 0.94))])
    p.tubo(NERO, [(x - 0.092, y0 + 0.02, z - 0.034), (x - 0.092, y1 - 0.02, z - 0.034)], 0.007)
    for t in (0.12, 0.5, 0.88):                  # staffe sulla lamiera
        y = y0 + (y1 - y0) * t
        p.loft(NERO, [[(x + a, y + e, z + b) for a, b in ((-0.05, 0.060), (-0.05, 0.068), (0.004, 0.075), (0.06, 0.075), (0.06, 0.03), (0.004, 0.03), (0.0, 0.052))] for e in (-0.025, 0.025)])
    return p


def posto_trombe(auto):
    a, b = campo_tetto(auto)
    return a + 0.30 if b - a > 1.0 else None


def trombe(auto):
    """Esagerato: due altoparlanti a tromba sul tetto, da arrotino o da campagna elettorale."""
    p = Pezzo("Mod_Opt_Trombe")
    y = posto_trombe(auto)
    zt = max(dall_alto(auto, x, y) for x in (0.02, 0.15, 0.30))
    zb = zt + 0.045
    xw = 0.42
    while xw > 0.3 and dall_alto(auto, xw, y) < zt - 0.06:
        xw -= 0.01
    p.tubo(NERO, [(-xw, y, zb), (xw, y, zb)], 0.014, n=8)
    for s in (-1, 1):
        q = dall_alto(auto, xw * 0.92, y)
        p.tubo(NERO, [(s * xw * 0.92, y, zb), (s * xw * 0.92, y, q)], 0.013)
        p.loft(NERO, [[(s * xw * 0.92 + a * e, y + b * e, q + d) for a, b in ((-0.03, -0.035), (0.03, -0.035), (0.03, 0.035), (-0.03, 0.035))]
                      for e, d in ((1, -0.012), (1, 0.008), (0.7, 0.016))])
        r = 0.115
        c0 = Vector((s * 0.21, y - 0.13, zb + r + 0.035))
        asse = Vector((s * 0.20, -1, 0)).normalized()                      # guardano avanti, un po' aperte
        # un profilo solo, da dentro a fuori: la bocca resta aperta
        p.tornito(METALLO, c0, -asse, [(r * 0.10, 0.125), (r * 0.36, 0.12), (r * 0.48, 0.092), (r * 0.70, 0.045), (r * 0.94, 0.006), (r, 0.0), (r * 1.02, 0.007),
                                       (r * 0.80, 0.050), (r * 0.57, 0.10), (r * 0.44, 0.155), (r * 0.36, 0.20)], 20)
        p.tornito(NERO, c0, -asse, [(r * 0.34, 0.124), (r * 0.34, 0.090), (r * 0.26, 0.066), (r * 0.08, 0.058)], 14)
        p.tornito(NERO, c0, -asse, [(r * 0.40, 0.185), (r * 0.52, 0.195), (r * 0.52, 0.255), (r * 0.42, 0.27)], 16)
        m = c0 - asse * 0.13
        p.tubo(NERO, [(m.x, m.y, m.z - r * 0.42), (m.x, y, zb)], 0.014)
    return p


# ---- eleganti ---------------------------------------------------------------------------------------
def archi_cromati(auto):
    """Filetto cromato sul bordo dei passaruota."""
    p = Pezzo("Mod_Opt_ArchiCromati")
    lato = auto._albero(lambda n: n in ("Scocca", "ParaurtiAnt", "ParaurtiPost"))
    for cy, cz, col in posto_parafanghi(auto):
        g0, g1 = col[0][0], col[-1][0]
        for s in (-1, 1):
            anelli = []
            # quanto la lamiera vera sta più in fuori della curva lisciata (spigoli del parafango, giunta del paraurti)
            piu = []
            for g, r, x, alto in col:
                a = math.radians(g)
                h = [(q.x - (x + (alto - x) * d / 0.062)) for d in (0.008, 0.016, 0.022)
                     if (q := lato.ray_cast(Vector((3, cy + (r + d) * math.cos(a), cz + (r + d) * math.sin(a))), Vector((-1, 0, 0)))[0]) is not None]
                piu.append(min(0.03, max([0.0] + h)))
            piu = [max(piu[max(0, k - 1):k + 2]) for k in range(len(piu))]
            piu = [sum(piu[max(0, k - 1):k + 2]) / len(piu[max(0, k - 1):k + 2]) for k in range(len(piu))]
            for (g, r, x, alto), su in zip(col, piu):
                x, alto = x + su, alto + su
                a = math.radians(g)
                capo = min(1, (g - g0) / 12 + 0.3, (g1 - g) / 12 + 0.3)
                xa = lambda d: x + (alto - x) * d / 0.062
                sez = [(r - 0.003, x - 0.010), (r - 0.003, x + 0.005 * capo), (r + 0.006, xa(0.006) + 0.010 * capo), (r + 0.016, xa(0.016) + 0.010 * capo),
                       (r + 0.024, xa(0.024) + 0.004 * capo), (r + 0.024, xa(0.024) - 0.012 - su)]
                anelli.append([(s * xx, cy + rr * math.cos(a), cz + rr * math.sin(a)) for rr, xx in sez])
            p.loft(METALLO, anelli)
    return p


def posto_minigonne(auto):
    """Il sottoporta fra le due ruote: [(y, z in alto, x in alto, z in basso, x in basso)]; resta sotto le porte, che si devono aprire."""
    lato = auto._albero(lambda n: n == "Scocca")
    porta = min(v.z for v in auto._punti("Porta0")) if "Porta0" in auto.pezzi else 0.34
    r0, r2 = np.array(auto._punti("Ruota0")), np.array(auto._punti("Ruota2"))
    y0, y1 = float(r0[:, 1].max()) + 0.085, float(r2[:, 1].min()) - 0.085
    zt = porta - 0.012
    posti = []
    for k in range(13):
        y = y0 + (y1 - y0) * k / 12
        q = [h for j in range(12) if (h := lato.ray_cast(Vector((3, y, zt - 0.006 - 0.012 * j)), Vector((-1, 0, 0)))[0]) is not None and h.x > auto.larga * 0.36]
        if len(q) < 3:
            return None
        posti.append((y, zt, q[0].x, q[-1].z, q[-1].x))
    m = np.array(posti)
    for c in (2, 3, 4):                          # liscia lungo l'auto
        m[:, c] = np.polyval(np.polyfit(m[:, 0], m[:, c], 2), m[:, 0])
    return [tuple(float(v) for v in r) for r in m]


def minigonne(auto):
    """Minigonne sottili in tinta, col filo cromato."""
    p = Pezzo("Mod_Opt_MinigonneCromo")
    posti = posto_minigonne(auto)
    n = len(posti) - 1
    for s in (-1, 1):
        gonna, filo = [], []
        for k, (y, zt, xt, zl, xl) in enumerate(posti):
            capo = min(1, 0.35 + k * 0.5, 0.35 + (n - k) * 0.5)
            xt = max(xt, xl)
            zb = max(zl - 0.045, 0.125)
            zm = zt - (zt - zb) * 0.45
            sez = [(xt - 0.03, zt - 0.004), (xt + 0.006 * capo, zt - 0.004), (xt + 0.018 * capo, zt - 0.020), (xt + 0.032 * capo, zm), (xt + 0.040 * capo, zb + 0.012),
                   (xt + 0.032 * capo, zb), (xt - 0.06, zb + 0.006)]
            gonna.append([(s * x, y, z) for x, z in sez])
            f = xt + 0.036 * capo
            filo.append([(s * (f + a), y, zb + 0.030 + b) for a, b in ((-0.006, -0.008), (0.006, -0.007), (0.007, 0.0), (0.004, 0.008), (-0.006, 0.009))])
        p.loft(VERNICE, gonna)
        p.loft(METALLO, filo)
    return p


def posto_mascotte(auto):
    if DATI[auto.id]["classe"] == "supercar":
        return None
    for k in range(40):                          # il primo punto del cofano quasi in piano, dietro la mascherina
        y = auto.muso + 0.05 + k * 0.01
        a, b = auto.quota(0.01, y), auto.quota(0.01, y + 0.06)
        if a is not None and b is not None and 0 <= b - a < 0.02:
            return y + 0.03, auto.quota(0.01, y + 0.03)
    return None


def mascotte(auto):
    """Una piccola ala cromata in piedi sul cofano."""
    p = Pezzo("Mod_Opt_Mascotte")
    y, z = posto_mascotte(auto)
    p.loft(METALLO, [[(0.017 * e * math.cos(k * math.tau / 14), y + 0.034 * e * math.sin(k * math.tau / 14), z + d) for k in range(14)]
                     for e, d in ((1.0, -0.006), (1.0, 0.004), (0.72, 0.010), (0.35, 0.016), (0.28, 0.026))])
    c0 = Vector((0, y - 0.030, z + 0.030))       # corpo a goccia, muso in avanti
    p.tornito(METALLO, c0, (0, 1, 0.16), [(0.002, 0), (0.007, 0.006), (0.010, 0.018), (0.009, 0.036), (0.005, 0.058), (0.001, 0.074)], 12)
    ala = [(-0.014, 0.034), (0.006, 0.050), (0.040, 0.070), (0.084, 0.084), (0.066, 0.068), (0.070, 0.062), (0.052, 0.054), (0.055, 0.048), (0.036, 0.042), (0.020, 0.034)]
    for s in (-1, 1):                            # due ali all'indietro, col bordo a penne, appena aperte
        x = lambda h: 0.004 + (h - 0.034) * 0.42
        p.loft(METALLO, [[(s * (x(h) + d), y + a, z + h) for a, h in ala] for d in (0.0, 0.0045)])
    return p


def posto_boomerang(auto):
    if not auto.baule or auto.baule[1] - auto.baule[0] < 0.30:        # corto: toccherebbe il tergilunotto
        return None
    y = auto.baule[0] + 0.13
    return y, max(auto.quota(x, y + d) for x in (0.02, 0.06) for d in (0, 0.06))


def boomerang(auto):
    """Esagerato: l'antenna della tv a boomerang sul baule, da berlina presidenziale."""
    p = Pezzo("Mod_Opt_Boomerang")
    y, z = posto_boomerang(auto)
    p.loft(NERO, [[(0.045 * e * math.cos(k * math.tau / 14), y + 0.03 + 0.065 * e * math.sin(k * math.tau / 14), z + d) for k in range(14)]
                  for e, d in ((1.0, -0.010), (1.0, 0.005), (0.75, 0.014), (0.36, 0.022), (0.32, 0.075))])
    zc, n = z + 0.082, 10
    anelli = []
    for k in range(-n, n + 1):
        t = abs(k) / n
        x = 0.34 * k / n
        yc = y + 0.005 + 0.17 * (math.sqrt(t * t + 0.02) - math.sqrt(0.02))          # la punta guarda avanti
        zz = zc + 0.022 * t * t
        cor, sp = 0.075 * (1 - 0.45 * t), 0.017 * (1 - 0.45 * t)
        anelli.append([(x, yc + a * cor, zz + b * sp) for a, b in ((0, 0), (0.12, 0.42), (0.35, 0.60), (0.70, 0.35), (1.0, 0.0), (0.70, -0.28), (0.35, -0.42), (0.12, -0.34))])
    p.loft(NERO, anelli)
    p.tubo(METALLO, [Vector(a[0]) + Vector((0, -0.001, 0)) for a in anelli], 0.0045)
    for a in (anelli[0], anelli[-1]):
        c = sum((Vector(q) for q in a), Vector()) / len(a)
        s = 1 if c.x > 0 else -1
        p.loft(METALLO, [[c + (Vector(q) - c) * e + Vector((s * d, 0, 0)) for q in a] for e, d in ((1.10, -0.012), (1.10, 0.004), (0.6, 0.014))])
    return p


# ---- per quasi tutte --------------------------------------------------------------------------------
def posto_fendinebbia(auto):
    """(x, y, z, raggio) sulla faccia bassa del paraurti, dove è liscia e libera; None se l'auto li ha già."""
    fari = [v for v in auto._punti("FariAnt") if v.y < auto.muso + 0.6] if "FariAnt" in auto.pezzi else []
    if auto.id in SENZA_FENDINEBBIA or DATI[auto.id]["classe"] == "supercar" or any(v.z < 0.47 for v in fari):
        return None
    r, meglio = 0.047, None
    for z in np.arange(0.27, 0.44, 0.02):
        for x in np.arange(auto.larga * 0.27, auto.larga * 0.41, 0.02):
            q = [auto.davanti(float(x) + r * 1.25 * a, float(z) + r * 1.25 * b) for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))]
            if any(v is None for v in q) or max(q) - min(q) > 0.045 or min(q) > auto.muso + 0.28 or copre_targa(auto, (float(x), -float(x)), float(z), r):
                continue
            voto = (max(q) - min(q)) * 10 + abs(z - 0.35) + abs(x - auto.larga * 0.33)
            if meglio is None or voto < meglio[0]:
                meglio = (voto, (float(x), min(q), float(z), r))
    return meglio and meglio[1]


def fendinebbia(auto):
    """Due fendinebbia tondi incassati nel paraurti."""
    p = Pezzo("Mod_Opt_Fendinebbia")
    x, y, z, r = posto_fendinebbia(auto)
    for s in (-1, 1):
        c0 = Vector((s * x, y - 0.010, z))
        faro(p, c0, r, NERO)
        p.tornito(NERO, c0, (0, 1, 0), [(r * 1.00, 0.004), (r * 1.10, 0.000), (r * 1.22, 0.004), (r * 1.25, 0.012), (r * 1.25, 0.066), (r * 1.0, 0.067)], 20)
    return p


def posto_tubi_alti(auto):
    """[(x, y bocca, z bocca)], y dietro il paraurti, z in alto."""
    if DATI[auto.id]["classe"] == "supercar" or auto.forma() == "aperta":
        return None
    b = bocche_scarico(auto)
    if not b:
        return None
    x, y, z, _ = b[0]
    fondo = max(v.y for n in ("Scocca", "DettagliScocca", "ParaurtiPost") if n in auto.pezzi for v in auto._punti(n))
    return x, y, z, fondo + 0.05, auto.tetto + 0.28


def tubi_alti(auto):
    """Esagerato: due canne d'organo che dallo scarico salgono dietro l'auto fin sopra il tetto, come nelle corse di strada giapponesi."""
    p = Pezzo("Mod_Opt_TubiAlti")
    x, y, z, yf, zt = posto_tubi_alti(auto)
    r = 0.024
    lato = 1 if x >= 0 else -1
    x0 = lato * max(abs(x), 0.32)                # di lato, non davanti alla targa
    for k in (0, 1):
        xb = x0 + lato * k * 0.062
        alto = zt - k * 0.16
        pend = 0.30                              # quanto si piegano all'indietro salendo
        linea = raccorda([(x + lato * k * 0.03, y - 0.05, z), (xb, yf - 0.03, z), (xb, yf + 0.03, z + 0.03), (xb, yf + 0.03 + (alto - z) * pend, alto)], 0.09)
        p.tubo(METALLO, linea, r, n=12)
        d = Vector((0, pend, 1)).normalized()
        cima = Vector(linea[-1])
        # bocca tagliata in obliquo, nera dentro
        n = 12
        an = lambda c, rr, t: [c + Vector((rr * math.cos(q * math.tau / n), rr * math.sin(q * math.tau / n), t * math.sin(q * math.tau / n))) for q in range(n)]
        p.loft(METALLO, [an(cima - d * 0.01, r, 0.0), an(cima + d * 0.05, r * 1.06, -0.035), an(cima + d * 0.05, r * 0.86, -0.030), an(cima + d * 0.02, r * 0.80, -0.02)])
        p.loft(NERO, [an(cima + d * 0.046, r * 0.86, -0.030), an(cima + d * 0.043, r * 0.5, -0.02)])
    # staffa sul paraurti e fascette che tengono insieme le canne
    zs = z + 0.20
    ys = yf + 0.03 + (zs - z) * 0.30
    q = max((h.y for d in (0, 0.03) if (h := auto.muso_intero.ray_cast(Vector((x0 + lato * 0.03, auto.coda + 2, zs + d)), Vector((0, -1, 0)))[0]) is not None), default=yf - 0.05)
    p.loft(NERO, [[(x0 + lato * 0.031 + a, yy, zs + b) for a, b in ((-0.05, -0.012), (0.05, -0.012), (0.05, 0.012), (-0.05, 0.012))] for yy in (q - 0.01, ys)])
    for zz in (zs, z + (zt - z) * 0.55):
        yy = yf + 0.03 + (zz - z) * 0.30
        p.loft(NERO, [[(x0 + lato * 0.031 + a, yy + b, zz + d) for a, b in ((-0.062, -0.030), (0.062, -0.030), (0.062, 0.030), (-0.062, 0.030))] for d in (-0.010, 0.010)])
    return p


CATALOGO = {"fendinebbia": fendinebbia, "tubi_alti": tubi_alti, "archi_cromati": archi_cromati, "minigonne": minigonne, "mascotte": mascotte, "boomerang": boomerang,
            "mancorrenti": mancorrenti, "paraspruzzi": paraspruzzi, "tendalino": tendalino, "trombe": trombe,
            "paracolpi": paracolpi, "snorkel": snorkel, "cesto": cesto, "rollbar": rollbar, "fari_tetto": fari_tetto,
            "ala_enorme": ala_enorme, "spoiler_rally": spoiler_rally, "visiera": visiera, "labbro_baule": labbro_baule,
            "portapacchi": portapacchi, "fari_tondi": fari_tondi, "quattro_fari": quattro_fari,
            "aletta": aletta, "lamelle": lamelle, "specchietti": specchietti, "parafanghi": parafanghi, "doppio_scarico": doppio_scarico}


# ---- render di controllo ----------------------------------------------------------------------------
def zona(auto, nome):
    """I pezzi della stessa zona si montano uno al posto dell'altro."""
    if nome in ("ala_enorme", "spoiler_rally", "visiera", "labbro_baule"):
        return "coda"
    if nome in ("fari_tondi", "quattro_fari"):
        return "muso"
    if nome in ("doppio_scarico", "tubi_alti"):
        return "scarico"
    if nome in ("cesto", "mancorrenti"):
        return "tetto"
    if nome == "portapacchi":
        return "coda" if auto.baule and sede_portapacchi(auto)[1] >= auto.baule[0] else "tetto"
    return nome


def per_il_gioco(auto, nome):
    """Un pezzo nel formato di Tools/pezzi_officina.py: coordinate del gioco dal centro delle ruote, vertici divisi dove c'è uno spigolo."""
    me = CATALOGO[nome](auto).oggetto(materiale).data
    me.calc_loop_triangles()
    ruote = [auto.pezzi[f"Ruota{k}"].matrix_world.translation for k in range(4)]
    c = sum(ruote, Vector()) / 4
    gira = lambda v: (-v[0], v[2], -v[1])        # Blender: x a sinistra, muso a -y; gioco: x a destra, z avanti
    uvs = me.uv_layers[0].data if me.uv_layers else None
    pos, nor, uv, tri, visti = [], [], [], {}, {}
    for t in me.loop_triangles:
        if t.area < 1e-9:
            continue
        ii = []
        for l in t.loops:
            v = me.vertices[me.loops[l].vertex_index].co - c
            n = me.corner_normals[l].vector
            u = tuple(uvs[l].uv) if uvs else (0, 0)
            chiave = tuple(round(x, 4) for x in (*v, *u)) + tuple(round(x, 2) for x in n)
            if chiave not in visti:
                visti[chiave] = len(pos)
                pos.append(gira(v))
                nor.append(gira(n))
                uv.append(u)
            ii.append(visti[chiave])
        tri.setdefault(me.materials[t.material_index].name, []).extend((ii[0], ii[2], ii[1]))      # il gioco è mancino: giro al contrario
    padre = "ParaurtiAnt" if zona(auto, nome) in ("muso", "paracolpi", "fendinebbia") and "ParaurtiAnt" in auto.pezzi else ""
    return {"nome": me.name, "zona": zona(auto, nome), "padre": padre, "pos": pos, "nor": nor, "uv": uv if uvs else None, "tri": list(tri.items())}


def esporta(ids):
    for r in json.load(open(SCELTE, encoding="utf-8")):
        nomi = r["pezzi"] + r["accessori"]
        if r["id"] not in ids or not nomi:
            continue
        auto = Auto(r["id"])
        pezzi = [per_il_gioco(auto, n) for n in nomi]
        path = os.path.join(pezzi_officina.USCITA, r["id"] + ".bytes")
        pezzi_officina.scrivi(path, veicoli_lontani.impronta(os.path.join(VEICOLI, r["id"] + ".fbx")), pezzi)
        veicoli_lontani.scrivi_meta(path)
        print("ESPORTA", r["id"], len(pezzi), "pezzi,", sum(len(ii) for p in pezzi for _, ii in p["tri"]) // 3, "triangoli,", os.path.getsize(path) // 1024, "KB")


def materiale(nome, col=None):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*(col or {NERO: (0.018, 0.018, 0.02), METALLO: (0.7, 0.7, 0.72),
                                                                     LENTE: (0.95, 0.85, 0.55)}.get(nome, (0.8, 0.8, 0.8))), 1)
    b.inputs["Roughness"].default_value = 0.35
    b.inputs["Metallic"].default_value = 1.0 if nome == METALLO else 0.0
    if nome in (METALLO, LENTE):
        b.inputs["Roughness"].default_value = 0.16
    if nome == LENTE:
        t = m.node_tree.nodes.new("ShaderNodeTexImage")
        t.image = immagine_lente()
        m.node_tree.links.new(t.outputs["Color"], b.inputs["Base Color"])
    return m


def render(auto, uscita, col, vicino=None, viste=("dietro", "fianco")):
    sc = bpy.context.scene
    if "Mod_Spoiler" in auto.pezzi:         # quello di serie si smonta, come fa l'officina
        auto.pezzi["Mod_Spoiler"].hide_render = True
    for m in bpy.data.materials:
        if col and m.name.startswith(VERNICE) and m.use_nodes:       # senza colore: l'auto è già verniciata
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
    nt = w.node_tree
    tc, sep, ra = (nt.nodes.new(f"ShaderNode{n}") for n in ("TexCoord", "SeparateXYZ", "ValToRGB"))
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], ra.inputs[0])
    nt.links.new(ra.outputs[0], nt.nodes["Background"].inputs[0])
    ra.color_ramp.elements[0].color, ra.color_ramp.elements[1].color = (0.80, 0.84, 0.88, 1), (0.16, 0.30, 0.58, 1)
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
    elif arg[0] == "esporta" and len(arg) == 1:
        os.makedirs(pezzi_officina.USCITA, exist_ok=True)
        veicoli_lontani.scrivi_meta(pezzi_officina.USCITA)
        im = immagine_lente()
        im.filepath_raw, im.file_format = os.path.join(pezzi_officina.USCITA, "lente.png"), "PNG"
        im.save()
        fatte = {r["id"] for r in json.load(open(SCELTE, encoding="utf-8")) if r["pezzi"] or r["accessori"]}
        for f in os.listdir(pezzi_officina.USCITA):          # auto a cui il sarto non dà più niente
            if f.endswith(".bytes") and f[:-6] not in fatte:
                os.remove(os.path.join(pezzi_officina.USCITA, f))
                os.remove(os.path.join(pezzi_officina.USCITA, f + ".meta"))
        n = max(1, min(4, os.cpu_count() or 1))
        figli = [subprocess.Popen([bpy.app.binary_path, "-b", "--python-exit-code", "1", "--python", os.path.abspath(__file__), "--", "esporta", *sorted(fatte)[k::n]],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) for k in range(n)]
        uscite = [f.communicate()[0] for f in figli]
        righe = [r for u in uscite for r in u.splitlines() if r.startswith("ESPORTA")]
        print("\n".join(sorted(righe)))
        if any(f.returncode for f in figli) or len(righe) != len(fatte):
            sys.exit("ESPORTA: qualcosa è andato storto\n" + "\n".join(u[-1500:] for u in uscite))
    elif arg[0] == "esporta":
        esporta(arg[1:])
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
        nomi = {"scelto": auto.scelta()[:1], "accessori": [n for n in auto.accessori() if n not in ("fari_tondi", "portapacchi") or (n == "fari_tondi" and not posto_quattro_fari(auto))]}.get(pezzo) or pezzo.split("+")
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
