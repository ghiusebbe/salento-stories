"""
Il "sarto": pezzi da tuning che si adattano da soli a ogni auto (progetto: Docs/Salento/OFFICINA_PEZZI.md).

Per ogni auto legge il modello del gioco (Resources/Salento/Veicoli/<id>.fbx), ne ricava una scheda di misure e ci costruisce
sopra i pezzi del catalogo. Il modello dell'auto non si tocca.

    blender -b --python Modelli/tuning.py -- scheda 428 549 413                 # solo le misure
    blender -b --python Modelli/tuning.py -- prova <pezzo> 428 549 ...        # costruisce il pezzo senza render
    blender -b --python Modelli/tuning.py -- render <cartella> <pezzo> 428 [r,g,b] [vicino]   # <cartella>/<pezzo>_<id>.png

Coordinate di Blender: x a sinistra dell'auto, muso verso -y, terra a z = 0, in metri.
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
VEICOLI = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento", "Veicoli")
VERNICE, NERO, METALLO = "vernice", "plastica_tuning", "cromo_tuning"
GIU = Vector((0, 0, -1))


# auto col tetto dentro DettagliScocca invece che nella Scocca
TETTO_NEI_DETTAGLI = {"547"}
# a quali auto si vende un pezzo: solo dove ha senso, non dovunque si riesca a montarlo (deciso dall'utente)
ADATTE = {
    # solo sportive con la coda su cui appoggiarla: sul tetto delle auto col portellone sembrava un tavolino (bocciata dall'utente)
    "ala_enorme": {"413", "451", "541", "551", "546", "516"},
    "spoiler_rally": {"428"},
}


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


def orlo_tetto(auto, x):
    """Dove finisce la lamiera del tetto a quell'altezza x, prima del lunotto: (y, z)."""
    y = auto.fine_tetto - 0.12
    z = auto.quota(x, y)
    if z is None:
        return None
    while y < auto.coda:
        dopo = auto.quota(x, y + 0.008)
        if dopo is None or z - dopo > 0.012:
            return y, z
        y, z = y + 0.008, dopo
    return None


def spoiler_rally(auto):
    """Spoiler da rally: prolunga il tetto sopra il lunotto, con due pinne che scendono sui montanti e una lama nera sopra."""
    p = Pezzo("Mod_Opt_SpoilerRally")
    # largo quanto il tetto, finché l'orlo resta alto
    meta = orlo_tetto(auto, 0.02)
    xw = 0.3
    while xw < auto.larga / 2:
        o = orlo_tetto(auto, xw + 0.01)
        if o is None or o[1] < meta[1] - 0.075 or abs(o[0] - meta[0]) > 0.12:
            break
        xw += 0.01
    xs = [xw * k / 8 for k in range(-8, 9)]
    orli = [orlo_tetto(auto, abs(x)) for x in xs]
    # l'orlo misurato si liscia, se no le tacche della lamiera si vedono sul pezzo
    liscio = [tuple(sum(o[c] for o in orli[max(0, i - 1):i + 2]) / len(orli[max(0, i - 1):i + 2]) for c in (0, 1)) for i in range(len(orli))]
    liscio[0], liscio[-1] = orli[0], orli[-1]
    y_fine = max(o[0] for o in liscio) + 0.23
    anelli = []
    for x, (ye, ze) in zip(xs, liscio):
        lungo = y_fine - 0.05 * (abs(x) / xw) ** 2 - ye
        tetto = lambda dy: auto.quota(abs(x), ye + dy) or ze
        sopra = [(-0.10, tetto(-0.10) + 0.002 - ze), (-0.06, tetto(-0.06) + 0.012 - ze), (0, 0.020), (0.35 * lungo, 0.026), (0.70 * lungo, 0.038),
                 (0.92 * lungo, 0.058), (lungo, 0.070)]
        sotto = [(lungo, 0.056), (0.85 * lungo, 0.034), (0.5 * lungo, 0.006), (0.12 * lungo, -0.005), (-0.02, -0.014), (-0.10, tetto(-0.10) - 0.012 - ze)]
        anelli.append([(x, ye + dy, ze + dz) for dy, dz in sopra + sotto])
    p.loft(VERNICE, anelli)
    # lama nera sopra, tenuta dalle pinne e da due piedini
    yb, zb = y_fine - 0.13, meta[1] + 0.135
    lama = gira(profilo_ala(0.17, 0.11), 12, yb, zb)
    arco = lambda x: -0.018 * (x / xw) ** 2
    p.loft(NERO, [[(x, y, z + arco(x)) for y, z in lama] for x in xs])
    for s in (-1, 1):
        x = s * xw * 0.36
        ye, ze = orlo_tetto(auto, abs(x))
        lungo = y_fine - ye
        p.lastra(NERO, [(ye + 0.55 * lungo, ze + 0.025), (ye + 0.93 * lungo, ze + 0.05), (yb + 0.10, zb + 0.012), (yb + 0.045, zb + 0.0)], x, 0.010)
    # pinne: seguono il montante accanto al lunotto e salgono fino alla lama
    for s in (-1, 1):
        x = s * (xw + 0.006)
        ye, ze = liscio[0]
        basso = []
        for k in range(9):
            y = ye - 0.10 + 0.34 * k / 8
            z = auto.quota(abs(x), y)
            if z is not None:
                basso.append((y, z - 0.008))
        fy, fz = basso[-1]
        zl = zb + arco(xw)
        contorno = basso + [(fy + 0.035, fz + 0.03), (y_fine + 0.015, ze - 0.02), (y_fine + 0.065, zl + 0.035), (y_fine + 0.05, zl + 0.06),
                            (yb - 0.01, zl + 0.028), (ye + 0.02, ze + 0.055)]
        p.lastra(VERNICE, contorno, x, 0.016)
        for y, z in ((yb + 0.05, zl + 0.012), (yb + 0.12, zl + 0.027)):
            p.bullone(Vector((x + s * 0.008, y, z)), Vector((s, 0, 0)), 0.007, 0.005)
    return p


CATALOGO = {"ala_enorme": ala_enorme, "spoiler_rally": spoiler_rally}


# ---- render di controllo ----------------------------------------------------------------------------
def materiale(nome, col=None):
    m = bpy.data.materials.get(nome)
    if m:
        return m
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*(col or {NERO: (0.018, 0.018, 0.02), METALLO: (0.7, 0.7, 0.72)}.get(nome, (0.8, 0.8, 0.8))), 1)
    b.inputs["Roughness"].default_value = 0.35
    b.inputs["Metallic"].default_value = 1.0 if nome == METALLO else 0.0
    return m


def render(auto, uscita, col, vicino=None):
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
    k = (auto.coda - auto.muso) / 4.0
    if vicino:
        cam.location, cam.data.lens = vicino[0], 50
        cam.rotation_euler = (vicino[1] - vicino[0]).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{uscita}_vicino.png"
        bpy.ops.render.render(write_still=True)
        return
    for nome, da, a, f in (("dietro", (3.3 * k, auto.coda + 3.9 * k, 2.1), (0, 0.35, 0.72), 44), ("fianco", (8.5, 0, 1.1), (0, 0, 0.85), 58)):
        cam.location, cam.data.lens = da, f / (1 if nome == "dietro" else k)
        cam.rotation_euler = (Vector(a) - Vector(da)).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = f"{uscita}_{nome}.png"
        bpy.ops.render.render(write_still=True)


def main():
    arg = sys.argv[sys.argv.index("--") + 1:]
    if arg[0] == "scheda":
        for i in arg[1:]:
            print("SCHEDA", Auto(i).scheda())
    elif arg[0] == "prova":                  # costruisce il pezzo su tante auto senza render: scheda, triangoli, ingombro
        for i in arg[2:]:
            if i not in ADATTE[arg[1]]:
                print("PROVA", i, "non adatta")
                continue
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
        o = CATALOGO[pezzo](auto).oggetto(materiale)
        o.data.calc_loop_triangles()
        print("PEZZO", o.name, len(o.data.loop_triangles), "triangoli")
        vicino = None
        if "vicino" in arg:                  # primo piano del pezzo
            vs = [v.co for v in o.data.vertices]
            m = Vector((0.35, sum(v.y for v in vs) / len(vs), sum(v.z for v in vs) / len(vs) - 0.08))
            vicino = (m + Vector((1.0, 1.35, 0.45)), m)
        render(auto, os.path.join(cartella, f"{pezzo}_{ident}"), col, vicino)


if __name__ == "__main__":
    main()
