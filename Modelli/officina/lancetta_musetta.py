"""Ricetta: Lancetta Musetta, monovolume piccola italiana a cinque porte del 2004-2007 (veicolo 458 del gioco), fatta da zero dai disegni.

Riferimenti (restano fuori dal repo; qui solo le misure lette):
- disegno: getoutlines.com '2005 Lancia Musa Hatchback' (https://getoutlines.com/blueprints/2345/2005-lancia-musa-hatchback-blueprints,
  CC BY 4.0, 1262x750 px, 203 px/m): fianco, fronte, dietro e sopra alla stessa scala. Letto con Tools/tavola_disegno.py.
- scheda tecnica (cars-data.com, quattroruote.it): 3,985 x 1,698 x 1,660 m, passo 2,508, gomme 195/60 R15, motore davanti, trazione davanti.
- foto a tre quarti davanti da Wikimedia Commons ("2005 Lancia Musa", "2005 Lancia Musa Gold", pubblico dominio): fasce nere dei paraurti,
  griglia cromata divisa in due, fari.
Muso verso -Y, sinistra = +X, terra a z = 0.

La superficie sta in lancetta_musetta_forma.py. Fili e pezzi appoggiati usano gli attrezzi di alfaremo_165.py; l'ombreggiatura quelli di chia_riu.py.
Stimati: interni, sotto, dentro dei fari, profondità di griglia e prese d'aria, carreggiate (dal disegno), colori dei fanali.

Uso: blender -b --python Modelli/officina/lancetta_musetta.py -- <cartella>          prova: .blend, triangoli e zip lì
     blender -b --python Modelli/officina/lancetta_musetta.py -- <cartella> blocco   solo la forma
     blender -b --python Modelli/officina/lancetta_musetta.py                         zip per il gioco
"""
import math
import os
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import kit                                   # noqa: E402
import lancetta_musetta_forma as F           # noqa: E402
from alfaremo_165 import CHIARO, LUCE, NERO, PLASTICA, ROSSO, Appoggio, dentro, doppio, lato, rada, tutta  # noqa: E402
from chia_riu import cerchi_argento, lucida  # noqa: E402
from lamina import inviluppo                 # noqa: E402

D, L = F.D, F.L
PORTE, LUNOTTO, CRISTALLO = 5, 6, 7          # provvisori: fianco dei vetri, vetro dietro, parabrezza (prima dei tagli)
CERCHIO = "Wheel_Sport2G_10SPC"            # dieci coppie di razze, come nel disegno
BLOCCO = "blocco" in kit.argomenti()
ARCHI = [(D["archi"][k]["y"], D["archi"][k]["z"], D["archi"][k]["r"], 0.52) for k in ("ant", "post")]
c = lambda f: f.calc_center_median()


def lamiera():
    """La carrozzeria chiusa, prima dei tagli, con i materiali delle zone che seguono la maglia."""
    bm = bmesh.new()
    vs = {}

    def v(p):
        k = tuple(round(q, 5) for q in p)
        if k not in vs:
            vs[k] = bm.verts.new(p)
        return vs[k]
    C, _ = F.griglia()
    ys = [col[-1][1] for col in C]
    for pts, (zona, j, i) in F.facce():
        y = (ys[j] + ys[min(j + 1, len(ys) - 1)]) / 2
        m = 0
        if zona == "coda":
            m = LUNOTTO
        elif zona == "sopra" and 2 <= i < 5 and -1.14 < y < 1.53:
            m = PORTE
        elif zona == "sopra" and i == 1 and -1.09 < y < 1.50:
            m = PLASTICA                     # il raschiavetro sotto i vetri
        elif zona == "sotto" and i == 4 and y > 1.74:
            m = PLASTICA                     # lo scalino del paraurti dietro, nero come la fascia
        elif zona == "sopra" and i >= 6 and -1.40 < y < -0.40:
            m = CRISTALLO
        elif zona == "sopra" and i >= 6 and y > 1.40:
            m = LUNOTTO
        for s in (1, -1):
            q = [v((s * a if abs(a) > 1e-6 else 0.0, b, h)) for a, b, h in pts]
            q = [a for n, a in enumerate(q) if a is not q[n - 1]]
            if len(q) > 2:
                bm.faces.new(q[::s]).material_index = m
    fondo = [col[0] for col in C]
    for a, b in zip(fondo, fondo[1:]):
        q = [v(a), v((-a[0] if a[0] else 0.0, a[1], a[2])), v((-b[0] if b[0] else 0.0, b[1], b[2])), v(b)]
        bm.faces.new([w for n, w in enumerate(q) if w is not q[n - 1]]).material_index = NERO
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    aperti = [e for e in bm.edges if len(e.link_faces) != 2]
    if aperti:
        print("[musetta] ATTENZIONE: spigoli aperti", len(aperti), [tuple(round(q, 3) for q in e.verts[0].co) for e in aperti[:4]])
    bm.normal_update()
    return bm


def passaruota_neri(bm):
    for f in bm.faces:
        for y, z, r, fondo in ARCHI:
            if math.hypot(c(f).y - y, c(f).z - z) < r + 0.002 and (abs(f.normal.x) < 0.3 or abs(c(f).x) < fondo + 0.01):
                f.material_index = NERO


def piega(v):
    """Su quale piega della lamiera sta un punto: la V del cofano, la spalla, i due bordi del gradino dietro."""
    x, y, z = abs(v.x), v.y, v.z
    if -1.84 < y < -1.28 and abs(x - F._vx(y)) < 0.003 and z > 0.80:
        return "v"
    s = F.S(x, y)
    if -1.52 < y < 1.56 and abs(z - F._alta(s)) < 0.0015:
        return "spalla"
    if y > 1.60:
        for k in (4, 5):
            if abs(z - F.RIGHE[k](s)) < 0.0015:
                return k
        if abs(z - F._alta(s)) < 0.0015:
            return "labbro"
    return None


def pieghe(bm):
    for e in bm.edges:
        a, b = (piega(v.co) for v in e.verts)
        if a and a == b and (e.verts[0].co - e.verts[1].co).length > 0.008:
            e.smooth = False


PORTA_ANT = [(-0.838, 0.960), (-0.845, 0.85), (-0.85, 0.70), (-0.845, 0.55), (-0.835, 0.45), (-0.815, 0.308)]
MONTANTE_B = [(0.27, 1.593), (0.18, 1.0), (0.165, 0.90), (0.155, 0.80), (0.153, 0.70), (0.155, 0.60), (0.165, 0.50), (0.18, 0.40), (0.193, 0.308)]
PORTA_POST = [(0.193, 0.308), (0.70, 0.308), (0.76, 0.325), (0.80, 0.37), (0.815, 0.42), (0.85, 0.53), (0.90, 0.61), (0.97, 0.68), (1.05, 0.735), (1.09, 0.77), (1.108, 0.83), (1.113, 0.95), (1.115, 1.05), (1.11, 1.12), (1.05, 1.547)]
DEFLETTORE = [(-0.838, 0.960), (-0.735, 0.992), (-0.69, 1.16), (-0.635, 1.335), (-0.598, 1.385)]                  # dalla spalla alla punta della porta: dietro il vetrino fisso
VETRI = {"fisso": [(-1.06, 1.012), (-0.9, 1.158), (-0.8, 1.224), (-0.7, 1.282), (-0.655, 1.308), (-0.70, 1.16), (-0.742, 0.998)],
         "porta": [(-0.648, 1.004), (-0.60, 1.335), (-0.575, 1.365), (-0.5, 1.400), (-0.35, 1.462), (-0.2, 1.508), (0, 1.545), (0.20, 1.562), (0.088, 1.068)],
         "dietro": [(0.28, 1.080), (0.325, 1.568), (0.5, 1.572), (0.7, 1.572), (0.98, 1.556), (0.995, 1.127)],
         "baule": [(1.075, 1.540), (1.2, 1.522), (1.25, 1.500), (1.3, 1.450), (1.35, 1.365), (1.4, 1.265), (1.435, 1.170), (1.440, 1.150), (1.425, 1.137), (1.125, 1.132)]}
NERO_DAVANTI = [(-1.095, 0.94), (-1.095, 0.985), (-1.05, 1.045), (-0.9, 1.176), (-0.8, 1.243), (-0.7, 1.303), (-0.632, 1.350), (-0.632, 0.94)]
NERO_DIETRO = [(-0.632, 0.94), (-0.632, 1.345), (-0.59, 1.400), (-0.5, 1.445), (-0.35, 1.495), (-0.2, 1.542), (0, 1.583), (0.27, 1.606), (0.6, 1.615), (0.95, 1.604), (1.17, 1.560), (1.26, 1.520),
               (1.32, 1.455), (1.37, 1.365), (1.42, 1.260), (1.458, 1.165), (1.460, 1.05)]
TETTO_DAVANTI = [(0.60, -0.440), (0.45, -0.465), (0.20, -0.480), (0.0, -0.485)]                                     # il bordo fra parabrezza e tetto, da sopra
CRISTALLO_FR = [(0, 1.505), (0.45, 1.493), (0.588, 1.480), (0.618, 1.43), (0.650, 1.29), (0.672, 1.18), (0.680, 1.10), (0.672, 1.072), (0, 1.072)]
LUNOTTO_NERO = [(0, 1.556), (0.45, 1.537), (0.500, 1.508), (0.520, 1.42), (0.535, 1.25), (0.533, 1.17), (0.51, 1.139), (0, 1.136)]
LUNOTTO_VETRO = [(0, 1.522), (0.44, 1.500), (0.485, 1.468), (0.502, 1.36), (0.512, 1.20), (0.495, 1.162), (0, 1.160)]
GRIGLIA = [(0, 0.581), (0.05, 0.582), (0.1, 0.592), (0.15, 0.607), (0.2, 0.640), (0.23, 0.675), (0.26, 0.735), (0.28, 0.785), (0.287, 0.806), (0.279, 0.816), (0.25, 0.823), (0.2, 0.835), (0.1, 0.847), (0, 0.851)]
RETE = [(0.014, 0.605), (0.08, 0.612), (0.14, 0.624), (0.19, 0.655), (0.222, 0.692), (0.248, 0.745), (0.262, 0.785), (0.250, 0.797), (0.2, 0.803), (0.085, 0.800), (0.058, 0.786), (0.014, 0.735)]
PRESA = [(0, 0.470), (0.472, 0.470), (0.442, 0.400), (0.422, 0.355), (0.387, 0.317), (0.35, 0.306), (0, 0.304)]
NEBBIA = [(0.545, 0.443), (0.695, 0.446), (0.703, 0.43), (0.690, 0.385), (0.650, 0.343), (0.49, 0.317)]
TARGA = [(0, 0.930), (0.322, 0.930), (0.303, 0.825), (0.283, 0.785), (0.25, 0.762), (0, 0.757)]


def finestre(off, bm):
    """Fascia nera dei finestrini, bordi scuri di parabrezza e lunotto, poi i vetri."""
    for s in (1, -1):
        for q in (NERO_DAVANTI, NERO_DIETRO):
            for f in kit.taglia_vista(bm, inviluppo(q), "fianco", s, lambda f: f.material_index == PORTE and c(f).x * s > 0.4, convesso=True):
                f.material_index = NERO
    fine = [(x, y) for x, y, _ in L["fondo_parabrezza"]] + [(x + 0.01, y) for x, y, _ in L["parabrezza"]] + TETTO_DAVANTI
    for f in kit.taglia_vista(bm, doppio(fine), "sopra", 1, lambda f: f.material_index == CRISTALLO, convesso=True, soglia=0.08):
        f.material_index = NERO
    for f in kit.taglia_vista(bm, doppio(TETTO_DAVANTI), "sopra", 1, lambda f: f.material_index == NERO and c(f).z > 1.3 and abs(c(f).x) < 0.62, convesso=True, soglia=0.08):
        f.material_index = 0                 # il bordo del tetto fa una leggera pancia: il taglio convesso la mangia
    for f in kit.taglia_vista(bm, doppio(LUNOTTO_NERO), "dietro", 1, lambda f: f.material_index == LUNOTTO, convesso=True, soglia=0.08):
        f.material_index = NERO
    for f in bm.faces:
        if f.material_index > PLASTICA:
            f.material_index = 0
    nero = lambda f: f.material_index == NERO
    prove = [("Windshield", doppio(CRISTALLO_FR), "fronte", 1, lambda f: nero(f) and -1.35 < c(f).y < -0.42 and c(f).z > 1.02 and f.normal.y < -0.1),
             ("Glass_Rear", doppio(LUNOTTO_VETRO), "dietro", 1, lambda f: nero(f) and c(f).y > 1.40 and c(f).z > 1.12 and f.normal.y > 0.1)]
    for s, lt in ((1, "L"), (-1, "R")):
        fianco = lambda f, s=s: nero(f) and c(f).x * s > 0.4 and c(f).z > 0.95 and -1.12 < c(f).y < 1.50 and f.normal.x * s > 0.25
        prove += [("Glass_Driver" if s > 0 else "Glass_Passanger", inviluppo(VETRI["porta"]), "fianco", s, fianco)]
        prove += [(f"Glass_Quarter_{lt}", inviluppo(VETRI[k]), "fianco", s, fianco) for k in ("fisso", "dietro", "baule")]
    kit.apri_vetri(off, bm, prove, convesso=True)
    bm.normal_update()                           # montanti dietro visti da dentro: il rovescio subito, il convertitore salta le strisce sottili
    for f in [f for f in bm.faces if c(f).z > 1.02 and c(f).y > 0.29 and nero(f)]:
        bm.faces.new([bm.verts.new(v.co - f.normal * 0.0008) for v in reversed(f.verts)]).material_index = NERO
    for nome in ("Windshield", "Glass_Rear"):    # vetri curvi: lisci, se no il riflesso viene a strisce
        kit.liscia(bpy.data.objects[nome], 40)


def tagli(bm):
    """Muso: le due metà della griglia, la bocca, le nicchie dei fendinebbia. Coda: vano della targa."""
    davanti = lambda f: c(f).y < -1.60 and c(f).z < 0.86 and f.normal.y < -0.15
    dietro = lambda f: c(f).y > 1.60 and c(f).z < 1.05 and f.normal.y > 0.2
    for s in (1, -1):
        kit.incavo_vista(bm, inviluppo([(s * x, z) for x, z in RETE]), "fronte", fondo=0.022, bordo=0.002, scelta=davanti, convesso=True)
        kit.incavo_vista(bm, inviluppo([(s * x, z) for x, z in NEBBIA]), "fronte", fondo=0.035, bordo=0.006, scelta=davanti, convesso=True)
    kit.incavo_vista(bm, doppio(PRESA), "fronte", fondo=0.045, bordo=0.008, scelta=davanti, convesso=True)
    kit.incavo_vista(bm, doppio(TARGA), "dietro", fondo=0.020, bordo=0.008, materiale=None, scelta=dietro, convesso=True)
    bm.normal_update()


def su_fianco(pts):
    """Una linea [(y, z)] letta di fianco con la sua x."""
    return [(F.x_di(y, z), y, z) for y, z in pts]


def in_giro(pts, su=F.lamiera):
    """Una linea [(x, y, z)] riportata sulla lamiera alla stessa posizione attorno all'auto."""
    return [su(F.S(x, y), z) for x, y, z in pts]


def fuori(s, y, z, e=0.02):
    """La normale della fiancata in un punto: i dischi piatti seguono la curva, se no ne spunta solo mezzo."""
    return Vector((s, -(F.x_fianco(y + e, z) - F.x_fianco(y - e, z)) / (2 * e), -(F.x_fianco(y, z + e) - F.x_fianco(y, z - e)) / (2 * e))).normalized()


def _raggi(ap):
    al = BVHTree.FromBMesh(ap.src)
    av = lambda x, z: tuple(al.ray_cast(Vector((float(x), -4, float(z))), Vector((0, 1, 0)))[0])
    di = lambda x, z: tuple(al.ray_cast(Vector((float(x), 4, float(z))), Vector((0, -1, 0)))[0])
    su = lambda x, y: tuple(al.ray_cast(Vector((float(x), float(y), 4)), Vector((0, 0, -1)))[0])
    return al, av, di, su


def giro_porta():
    """Bordo della porta davanti: giù davanti, sotto, su dietro lungo il montante, poi il bordo alto fino al vetrino fisso."""
    alto = [q for q in reversed(L["porte_su"]) if -0.58 < q[1] < 0.25]
    return su_fianco(PORTA_ANT + MONTANTE_B[::-1]) + alto + su_fianco(DEFLETTORE[:0:-1])


def fili(ap):
    """Fessure e guarnizioni: fili neri, non solchi."""
    _, av, di, su = _raggi(ap)
    for s in (1, -1):
        ap.filo(rada(lato(L["cofano"], s)), passo=0.08)
        ap.filo(rada(lato([(x, y, z) for x, y, z in L["cofano_davanti"]], s)), 0.006, passo=0.06)
        ap.filo(rada(lato(in_giro(L["cucitura_ant"]), s)), 0.006, passo=0.06)
        ap.filo(rada(lato(in_giro(L["cucitura_post"]), s)), 0.006, passo=0.06)
        giro = len(PORTA_ANT + MONTANTE_B) - 1                                                     # in cima il taglio corre nel nero del vetro: non si disegna
        ap.filo(dentro(lato(giro_porta(), s), 0.007)[:giro], 0.007, 0.0046, passo=0.034)           # tratti corti: il taglio dello sportello butta quelli lunghi e stretti
        ap.filo(lato(su_fianco(PORTA_POST[:-1]), s), passo=0.05)
        ap.filo(lato(su_fianco([(1.11, 1.12), (1.05, 1.547)]), s), 0.006, 0.003)
        ap.filo(rada(lato([(x - 0.004, y, z + 0.0075) for x, y, z in L["porte_su"] + L["montante_post"][:1]], s), 0.0006), 0.009, 0.003, passo=0.05)   # guarnizione sopra le porte, fuori dal taglio
        mezzo = [((a[0] + b[0]) / 2, a[1], (a[2] + b[2]) / 2) for a, b in zip([(float(np.interp(q[1], *F.tab([(p[1], p[0]) for p in L["gronda"]]))), q[1], float(np.interp(q[1], *F.tab([(p[1], p[2]) for p in L["gronda"]])))) for q in L["gronda_dentro"]], L["gronda_dentro"])]
        ap.filo(lato(mezzo, s), 0.032, 0.0025, passo=0.12)                                         # la banda scura sul tetto
        ap.filo(rada(lato([(0.505, 1.325, 1.562)] + L["montante_post"][2:9], s)), 0.007, passo=0.06)                # il portellone: giù dal tetto fino al fanale
        ap.filo(rada(lato(in_giro(L["portellone_giu"]), s)), 0.007, passo=0.05)
        for y, z, r, _ in ARCHI:                                                                   # labbro dei passaruota, in tinta
            giro = [(y + (r + 0.014) * math.cos(t), z + (r + 0.014) * math.sin(t)) for t in np.linspace(0.05, math.pi - 0.05, 31)]
            ap._posa(ap.vernice, [(s * F.x_fianco(u, w), u, w) for u, w in giro], 0.026, 0.005, False, 0.10)
        for ya, za, yb, zb in ((-0.75, 0.589, 0.142, 0.620), (0.178, 0.620, 0.87, 0.645)):         # modanature delle porte, in tinta
            q = [(s * F.x_fianco(y, za + (zb - za) * (y - ya) / (yb - ya)), y, za + (zb - za) * (y - ya) / (yb - ya)) for y in np.linspace(ya, yb, 8)]
            ap._posa(ap.vernice, q, 0.030, 0.011, False, 0.15)
        for a, b in (((0.50, 0.49), (0.41, 0.33)), ((0.53, 0.49), (0.477, 0.31))):                 # le due pieghe sul paraurti dietro
            ap._posa(ap.vernice, [di(s * (a[0] + (b[0] - a[0]) * t), a[1] + (b[1] - a[1]) * t) for t in (0, 0.33, 0.67, 1)], 0.009, 0.003, False, 0.10)
        f = [(y, z) for y, z in ((-0.985, 0.802), (-0.975, 0.787), (-0.90, 0.789), (-0.89, 0.804), (-0.90, 0.820), (-0.975, 0.818))]         # freccia laterale
        ap.filo([(s * F.x_fianco(y, z), y, z) for y, z in f], 0.005, 0.003, True, 0.06)
    ap.filo(rada([(-x, y, z) for x, y, z in [su(x, 1.322) for x in (0.505, 0.35, 0.18, 0)]] + [su(x, 1.322) for x in (0.18, 0.35, 0.505)], 0.0005), 0.007, passo=0.10)


def guscio(righe, su, giu=0.002):
    """Pezzo sottile su misura: le righe di punti [(x, y, z)] stanno sulla lamiera e si alzano di `su` lungo la loro normale; tutt'attorno il bordo torna sotto
    la lamiera. Passa anche sopra uno spigolo (il gradino del paraurti), dove `kit.nastro_3d` cade da una parte o dall'altra."""
    b = bmesh.new()
    vv = [[b.verts.new(p) for p in r] for r in righe]
    for r, q in zip(vv, vv[1:]):
        for i in range(len(r) - 1):
            b.faces.new((r[i], r[i + 1], q[i + 1], q[i]))
    b.normal_update()
    centro = sum((v.co for r in vv for v in r), Vector()) / sum(len(r) for r in vv)
    if sum(f.normal.dot(f.calc_center_median() - centro + Vector((0, centro.y, 0))) * f.calc_area() for f in b.faces) < 0:
        bmesh.ops.reverse_faces(b, faces=b.faces[:])
        b.normal_update()
    n = {v: v.normal.copy() for v in b.verts}
    giro = [e for e in b.edges if len(e.link_faces) == 1]
    fondo = {v: b.verts.new(v.co - n[v] * giu) for e in giro for v in e.verts}
    for v in n:
        v.co += n[v] * su
    for e in giro:
        f = e.link_faces[0]
        a = next(l.vert for l in f.loops if l.edge == e)
        c_ = e.other_vert(a)
        b.faces.new((c_, a, fondo[a], fondo[c_]))
    b.normal_update()
    return b


def fasce(ap):
    """Le fasce nere dei paraurti: un guscio sopra la lamiera, col bordo di sotto che davanti scende sotto la targa."""
    pianta = [(x, y) for x, y, _ in L["fascia_ant"]] + [(0.752, -1.688)]
    alto = F.tab([(0, 0.569), (0.2, 0.569), (0.26, 0.582), (0.5, 0.584), (0.66, 0.583), (0.72, 0.578), (0.752, 0.560)])
    basso = F.tab([(0, 0.462), (0.25, 0.464), (0.5, 0.475), (0.62, 0.487), (0.68, 0.502), (0.715, 0.520), (0.738, 0.540), (0.752, 0.557)])
    xs = np.r_[np.linspace(0, 0.66, 12), 0.69, 0.715, 0.735, 0.752]
    riga = lambda q, su: [su(F.S(x, float(np.interp(x, *F.tab(pianta)))), float(np.interp(x, *q))) for x in xs]
    n, _ = kit.nastro_3d(ap.src, tutta(riga(basso, F.lamiera)), tutta(riga(alto, F.lamiera)), 34, 4, 0.008)
    kit.unisci(ap.plastica, n)
    p = [(-0.222, 0.466), (-0.200, 0.424), (-0.1, 0.420), (0, 0.419), (0.1, 0.420), (0.200, 0.424), (0.222, 0.466)]                                  # la lingua sotto la targa
    _, av, _, _ = _raggi(ap)
    n, _ = kit.nastro_3d(ap.src, [av(x, z) for x, z in p], [av(x, 0.474) for x, _ in p], 10, 1, 0.0075)
    kit.unisci(ap.plastica, n)
    pianta = F.tab([(x, y) for x, y, _ in L["fascia_post"]] + [(0.768, 1.645)])
    fine = (0.768, 1.645, 0.584)
    xs = np.r_[np.linspace(0, 0.66, 10), 0.70, 0.73, 0.752, 0.768]
    quota = lambda q: [F.paraurti(F.S(x, float(np.interp(x, *pianta))), float(np.interp(x, *q))) for x in xs]
    basso = F.tab([(0, 0.508), (0.4, 0.510), (0.6, 0.518), (0.70, 0.535), (0.745, 0.560), (0.768, 0.580)])
    cresta = F.tab([(x, z) for x, _, z in L["fascia_post"]] + [(0.768, 0.584)])
    mezzo = (basso[0], (basso[1] + np.interp(basso[0], *cresta)) / 2)
    su = np.array(L["fascia_post_su"] + [fine], float)
    lung = lambda q: np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    cr = np.array(quota(cresta))
    t = lung(cr) / lung(cr)[-1]
    gradino = [tuple(float(np.interp(k, lung(su) / lung(su)[-1], su[:, i])) for i in range(3)) for k in t]
    gradino[-1] = tuple(cr[-1])                                                                   # la punta si chiude sul filo della cresta
    gradino[-2] = tuple(float(a + (b - a) * 0.6) for a, b in zip(cr[-2], gradino[-2]))
    kit.unisci(ap.plastica, guscio([tutta(q) for q in (quota(basso), quota(mezzo), quota(cresta), gradino)], 0.006))
    for s in (1, -1):                                                                             # la fessura scura nel labbro
        q = [[F.lamiera(F.S(x, y), z) for x, y, z in ((0.45, -1.97, a), (0.52, -1.92, a), (0.59, -1.86, b), (0.645, -1.79, b))] for a, b in ((0.255, 0.258), (0.280, 0.279))]
        n, _ = kit.nastro_3d(ap.src, lato(q[0], s), lato(q[1], s), 9, 2, 0.0045)
        kit.unisci(ap.nero, n)


def fari(ap, luci):
    """Fari a mandorla chiari: due parabole, sopra la palpebra la luce di direzione chiara; frecce laterali e fendinebbia."""
    al, av, _, _ = _raggi(ap)
    for s in (1, -1):
        n, _ = kit.nastro_3d(ap.src, lato(in_giro(L["faro_giu"]), s), lato(in_giro(L["faro_su"][:-1] + [L["faro_giu"][-1]]), s), 18, 6, 0.008, kit.rett_luce("faro_rettangolare"))
        kit.unisci(luci["Headlights"], n)
        ap.filo(lato(in_giro(L["faro_giu"] + L["faro_su"][-2:0:-1]), s), 0.009, 0.0035, True)
        for x, z, r in ((0.610, 0.722, 0.050), (0.487, 0.690, 0.044)):
            p, no, _, _ = al.ray_cast(Vector((s * x, -4, z)), Vector((0, 1, 0)))
            verso = (no + Vector((0, -0.35, 0))).normalized()
            kit.luce_tonda(luci["Headlights"], p + no * 0.006, verso, r, kit.rett_luce("faro_tondo"), seg=18, spessore=0.022, bombatura=0.008, anelli=2)
        b = [av(s * x, 0.772) for x in (0.445, 0.50, 0.56, 0.62, 0.68)]
        ap.riga(b, 0.007, 0.0115, passo=0.06)
        u, w = [av(s * x, 0.786) for x in (0.53, 0.61, 0.69)], [av(s * x, z) for x, z in ((0.545, 0.836), (0.62, 0.848), (0.684, 0.826))]
        n, _ = kit.nastro_3d(ap.src, u, w, 5, 2, 0.0105, CHIARO)
        kit.unisci(luci["Headlights"], n)
        q = lambda z: [(s * F.x_fianco(y, z), y, z) for y in (-0.980, -0.938, -0.895)]
        n, _ = kit.nastro_3d(ap.src, q(0.790), q(0.816), 4, 1, 0.006, CHIARO)
        kit.unisci(luci["Headlights"], n)
        p, no, _, _ = al.ray_cast(Vector((s * 0.642, -4, 0.402)), Vector((0, 1, 0)))
        kit.luce_tonda(luci["Headlights"], p + Vector((0, 0.022, 0)), (s * 0.25, -1, 0), 0.030, kit.rett_luce("faro_tondo"), seg=14, spessore=0.030, bombatura=0.008, anelli=2)
        giro = [tuple(p + Vector((0.041 * math.cos(t), 0.016 + s * 0.010 * math.cos(t), 0.041 * math.sin(t)))) for t in np.linspace(0, 2 * math.pi, 15)[:-1]]
        for a, b in zip(giro, giro[1:] + giro[:1]):
            kit.tubo(ap.plastica, a, b, 0.008, seg=4)


def fanali(ap, luci):
    """Fanali alti nel montante: rossi, con i due quadri (freccia e retromarcia); terzo stop sopra il lunotto."""
    _, _, di, _ = _raggi(ap)
    for s in (1, -1):
        n, _ = kit.nastro_3d(ap.src, lato(in_giro(L["fanale_fuori"]), s), lato(in_giro(L["fanale_dentro"]), s), 18, 4, 0.007, ROSSO)
        kit.unisci(luci["Taillights"], n)
        ap.filo(lato(in_giro(L["fanale_fuori"] + L["fanale_dentro"][-2:0:-1]), s), 0.008, 0.0035, True)
        for (za, zb), xa, xb, rett in (((0.948, 1.016), 0.612, 0.680, kit.rett_luce("freccia_ambra")), ((0.872, 0.938), 0.600, 0.684, CHIARO)):
            xs = np.linspace(xa, xb, 4)
            n, _ = kit.nastro_3d(ap.src, [di(s * x, za) for x in xs], [di(s * x, zb) for x in xs], 4, 2, 0.0105, rett)
            kit.unisci(luci["Taillights"], n)
    xs = np.linspace(-0.145, 0.145, 7)
    n, _ = kit.nastro_3d(ap.src, [di(x, 1.531) for x in xs], [di(x, 1.549) for x in xs], 6, 1, 0.007, ROSSO)
    kit.unisci(luci["Taillights"], n)


def _tratto(poli, v, asse):
    """Da dove a dove una riga (asse 1: orizzontale a quota v, 0: verticale a x = v) attraversa il poligono."""
    q, k = inviluppo(poli), 1 - asse
    t = sorted(a[k] + (b[k] - a[k]) * (v - a[asse]) / (b[asse] - a[asse]) for a, b in zip(q, q[1:] + q[:1]) if (a[asse] - v) * (b[asse] - v) < 0)
    return (t[0], t[-1]) if len(t) > 1 else None


def griglia(ap):
    """Lo scudo: cornice cromata, montante in mezzo, listelli verticali cromati e fili orizzontali scuri; stecche nella bocca e nelle nicchie."""
    _, av, _, _ = _raggi(ap)
    y = lambda x, z: av(x, z)[1]
    interno = [(0.012, 0.600)] + RETE[1:-1] + [(0.012, 0.752)]
    for s in (1, -1):
        n, _ = kit.nastro_3d(ap.src, [av(s * x, z) for x, z in GRIGLIA], [av(s * x, z) for x, z in interno], 26, 2, 0.009)
        kit.unisci(ap.chiaro, n)
        q = [(s * x, z) for x, z in RETE]
        for x in np.arange(0.024, 0.262, 0.0197):
            t = _tratto(q, s * x, 0)
            if t and t[1] - t[0] > 0.03:
                zz = np.linspace(t[0] - 0.002, t[1] + 0.002, 5)
                kit.unisci(ap.chiaro, kit.loft([[(s * x + a, y(s * x, z) + b, z) for a, b in ((-0.0028, 0.007), (0, 0.0035), (0.0028, 0.007), (0.0028, 0.018), (-0.0028, 0.018))] for z in zz]))
        for z in np.arange(0.628, 0.80, 0.0215):
            t = _tratto(q, z, 1)
            if t:
                xx = np.linspace(t[0], t[1], 6)
                kit.unisci(ap.plastica, kit.loft([[(x, y(x, z) + b, z + a) for a, b in ((-0.002, 0.012), (0.002, 0.012), (0.002, 0.020), (-0.002, 0.020))] for x in xx]))
        q = [(s * x, z) for x, z in NEBBIA]
        for z in (0.345, 0.368, 0.391, 0.414):
            t = _tratto(q, z, 1)
            a, b = (min(t, key=abs), s * 0.595)
            kit.unisci(ap.plastica, kit.loft([[(x, y(x, z) + d, z + h) for h, d in ((-0.004, 0.012), (0.004, 0.014), (0.004, 0.034), (-0.004, 0.034))] for x in np.linspace(a, b, 4)]))
    kit.unisci(ap.chiaro, kit.loft([[(x * (1 + 1.3 * max(0.0, (z - 0.74) / 0.06)), y(0, z) + d, z) for x, d in ((-0.013, 0.004), (-0.009, -0.011), (0.009, -0.011), (0.013, 0.004), (0.013, 0.02), (-0.013, 0.02))]
                                     for z in np.linspace(0.590, 0.800, 7)]))
    q = doppio(PRESA)
    for z in (0.332, 0.360, 0.388, 0.416, 0.444):
        t = _tratto(q, z, 1)
        kit.unisci(ap.plastica, kit.loft([[(x, y(x, z) + a, z + b) for a, b in ((0.012, -0.0035), (0.010, 0.0035), (0.036, 0.0035), (0.036, -0.0035))] for x in np.linspace(t[0], t[1], 11)]))
    for x0, x1 in ((0, 0), (0.095, 0.10), (0.19, 0.20), (0.285, 0.305), (0.365, 0.405)):
        for s in (1, -1) if x0 else (1,):
            zz = (0.308 if x0 < 0.36 else 0.318, 0.38, 0.468)
            kit.unisci(ap.plastica, kit.loft([[(s * (x0 + (x1 - x0) * (z - 0.308) / 0.16) + a, y(s * (x0 + (x1 - x0) * (z - 0.308) / 0.16), z) + b, z) for a, b in ((-0.003, 0.009), (0.003, 0.009), (0.003, 0.034), (-0.003, 0.034))] for z in zz]))


def maniglie(ap):
    """Maniglie delle quattro porte, in tinta: la conca scura e la barra staccata; serratura davanti. Maniglione del portellone."""
    _, _, di, _ = _raggi(ap)
    for y0, y1, zc in ((-0.055, 0.125, 0.926), (0.90, 1.08, 0.990)):
        for s in (1, -1):
            d = kit.decalco(ap.src, [(u, w) for u, w in kit.riquadro(y0 + 0.022, zc - 0.042, y1 - 0.045, zc + 0.032, 0.03, 4)], "fianco", s, scostamento=0.0025, anelli=1)
            if d:
                kit.unisci(ap.plastica, d[0])
            anelli = []
            for t, k, f in ((0.0, 0.55, 0.3), (0.05, 0.9, 0.7), (0.18, 1.0, 1.0), (0.5, 1.0, 1.1), (0.72, 1.0, 1.0), (0.93, 0.95, 0.75), (1.0, 0.6, 0.3)):
                y = y0 + (y1 - y0) * t
                x, h = F.x_fianco(y, min(zc, F._alta(F.S(0.8, y)) - 0.001)), 0.0165 * k
                x = min(x, F.x_di(y, zc))
                anelli.append([(s * (x + a * f), y, zc + 0.006 + b * h) for a, b in ((0.002, -0.9), (0.024, -1.0), (0.033, -0.3), (0.031, 0.6), (0.021, 1.0), (0.002, 0.9))])
            kit.unisci(ap.vernice, kit.loft(anelli))
            if y0 < 0:
                kit.disco(ap.chiaro, (s * (F.x_di(y1 - 0.026, zc + 0.006) + 0.0245), y1 - 0.026, zc + 0.006), fuori(s, y1, 0.85), 0.0085, seg=10, spessore=0.010)
    xs = np.linspace(-0.333, 0.333, 15)                                                            # maniglione sopra la targa, con le due luci sotto
    alto = lambda x: 0.988 - 0.030 * abs(x / 0.333) ** 3
    anelli = []
    for x in xs:
        k = min(1.0, (0.336 - abs(x)) / 0.03 + 0.12)
        y = di(x, 0.94)[1]
        anelli.append([(x, y - 0.004, 0.930), (x, y + 0.036 * k, 0.932), (x, y + 0.041 * k, 0.941), (x, y + 0.034 * k, 0.958), (x, di(x, alto(x))[1] + 0.004, alto(x)), (x, y - 0.010, 0.955)])
    kit.unisci(ap.vernice, kit.loft(anelli))


def accessori(ap):
    """Specchietti in tinta col triangolo nero, tergicristalli, antenna."""
    specchi = bmesh.new()
    al, av, di, su = _raggi(ap)
    for s in (1, -1):
        faccia = [(0.828, 1.150), (0.826, 1.118), (0.838, 1.096), (0.875, 1.088), (0.925, 1.092), (0.962, 1.106), (0.974, 1.130), (0.970, 1.158), (0.948, 1.180), (0.910, 1.190), (0.865, 1.188), (0.838, 1.174)]
        cx, cz = 0.900, 1.139
        fette = [(-0.588, 0.0, 0.95), (-0.596, 0.0, 1.0), (-0.640, 0.0, 0.98), (-0.680, -0.004, 0.88), (-0.710, -0.012, 0.72), (-0.732, -0.022, 0.50), (-0.744, -0.030, 0.24)]
        kit.unisci(ap.vernice, kit.loft([[(s * (cx + dx + (x - cx) * k), y + (x - cx) * 0.16, cz + (z - cz) * k) for x, z in faccia] for y, dx, k in fette]))
        f = specchi.faces.new([specchi.verts.new((s * (cx + (x - cx) * 0.86), -0.5865 + (x - cx) * 0.16, cz + (z - cz) * 0.82)) for x, z in faccia])
        f.normal_update()
        if f.normal.y < 0:
            f.normal_flip()
        x_ = lambda y, z: al.ray_cast(Vector((4, y, z)), Vector((-1, 0, 0)))[0].x
        base = [(-0.738, 0.985), (-0.645, 0.992), (-0.628, 1.10), (-0.700, 1.10)]                  # piastra nera fra i due vetri e braccio
        kit.unisci(ap.nero, kit.loft([[(s * (x_(y, z) - 0.008), y, z) for y, z in base], [(s * (x_(y, z) + 0.008), y, z) for y, z in base]]))
        a = [(-0.725, 1.005), (-0.650, 1.008), (-0.645, 1.060), (-0.700, 1.062)]
        kit.unisci(ap.nero, kit.loft([[(s * 0.755, y, z) for y, z in a], [(s * 0.820, y + 0.008, z + 0.028) for y, z in a], [(s * 0.872, y + 0.022, z + 0.062) for y, z in a]]))

    def sul(x, z, h, verso=-1):              # punto sul vetro visto da davanti (o da dietro)
        hit, no, _, _ = al.ray_cast(Vector((x, 4 * verso, z)), Vector((0, -verso, 0)))
        return hit + no * h
    for perno, lama, v, r in (((0.06, 1.044), [(-0.64, 1.076), (-0.52, 1.090), (-0.40, 1.098), (-0.20, 1.094)], -1, 0.007), ((0.585, 1.030), [(-0.12, 1.108), (0.07, 1.121), (0.30, 1.103), (0.50, 1.066)], -1, 0.007),
                              ((-0.03, 1.152), [(0.41, 1.168), (0.28, 1.178), (0.14, 1.186), (0.02, 1.188)], 1, 0.006)):
        q = [sul(x, z, 0.011, v) for x, z in lama]
        for a, b in zip(q, q[1:]):
            kit.tubo(ap.nero, a, b, r, seg=4)
        p = sul(*perno, 0.016, v)
        vicino = q[2] if v > 0 or perno[0] < 0.2 else q[1]
        kit.tubo(ap.nero, p, vicino + Vector((0, 0.004 * v, 0.004)), r * 1.35, seg=5, r2=r * 0.8)
        kit.tubo(ap.nero, sul(*perno, -0.01, v), sul(*perno, 0.024, v), 0.015, seg=7)
    b = Vector(su(0, 1.20))                                                                       # antenna in fondo al tetto
    kit.tubo(ap.nero, b, b + Vector((0, 0.020, 0.020)), 0.016, seg=8, r2=0.009)
    kit.tubo(ap.nero, b + Vector((0, 0.018, 0.018)), b + Vector((0, 0.15, 0.170)), 0.004, seg=5, r2=0.003)
    for x in (-0.28, 0.28):                                                                       # spruzzini sul cofano
        p = Vector(su(x, -1.40))
        kit.disco(ap.nero, p + Vector((0, 0, 0.002)), (0, -0.3, 1), 0.011, seg=8, spessore=0.010)
    return specchi


def interni(off):
    """Sedili alti coi poggiatesta, divano, plancia larga, volante a sinistra, leva sulla plancia, cappelliera, pannelli delle porte. Nel gioco sedili, plancia
    e volante arrivano da un'auto della serie ("arredo" in veicoli_esterni.json): qui servono le loro misure."""
    bm = bmesh.new()
    for s in (1, -1):
        xs = sorted((s * 0.11, s * 0.61))
        kit.prisma(bm, [(-0.30, 0.34), (0.18, 0.34), (0.22, 0.54), (-0.30, 0.58)], 0, *xs)
        kit.prisma(bm, [(0.14, 0.52), (0.29, 0.52), (0.45, 1.10), (0.32, 1.12)], 0, *xs)
        kit.prisma(bm, [(0.37, 1.14), (0.46, 1.13), (0.49, 1.29), (0.41, 1.30)], 0, *sorted((s * 0.25, s * 0.47)))
        kit.scatola(bm, *sorted((s * 0.738, s * 0.752)), -0.82, 1.08, 0.27, 0.96)
        kit.prisma(bm, [(1.24, 1.10), (1.31, 1.09), (1.33, 1.20), (1.27, 1.21)], 0, *sorted((s * 0.22, s * 0.44)))
        kit.scatola(bm, *sorted((s * 0.56, s * 0.66)), 1.36, 1.66, 0.34, 1.00)                    # fianchi del baule
    kit.prisma(bm, [(0.66, 0.34), (1.12, 0.34), (1.12, 0.55), (0.64, 0.58)], 0, -0.64, 0.64)
    kit.prisma(bm, [(1.06, 0.53), (1.20, 0.53), (1.33, 1.06), (1.21, 1.08)], 0, -0.60, 0.60)
    kit.prisma(bm, [(-1.12, 0.66), (-0.66, 0.66), (-0.60, 0.88), (-0.72, 0.985), (-1.10, 1.005)], 0, -0.68, 0.68)
    kit.prisma(bm, [(-0.74, 0.97), (-0.62, 0.95), (-0.66, 1.030), (-0.80, 1.025)], 0, 0.16, 0.55)                      # palpebra
    fuori_, dentro_ = [], []                                                                      # mensola fra plancia e parabrezza: senza, da dentro si vede sotto il cofano
    for x in (0.0, 0.2, 0.35, 0.45, 0.52, 0.60, 0.66, 0.69):
        yb, zb = (float(np.interp(x, *F.tab([(q[0], q[k]) for q in L["fondo_parabrezza"]]))) for k in (1, 2))
        fuori_.append((x, yb + 0.02, zb - 0.012))
        dentro_.append((x, -0.85, 1.000))
    for r in (fuori_, dentro_):
        r[:0] = [(-x, y, z) for x, y, z in r[:0:-1]]
    vf, vd = ([bm.verts.new(p) for p in r] for r in (fuori_, dentro_))
    for k in range(len(vf) - 1):
        bm.faces.new((vf[k], vd[k], vd[k + 1], vf[k + 1]))
    kit.scatola(bm, -0.54, 0.54, 1.34, 1.66, 1.055, 1.075)                                        # cappelliera
    kit.scatola(bm, -0.58, 0.58, 1.12, 1.70, 0.34, 0.355)                                         # piano del baule
    kit.scatola(bm, -0.09, 0.09, -0.62, 0.55, 0.26, 0.40, smusso=0.02)
    kit.prisma(bm, [(-0.72, 0.42), (-0.52, 0.45), (-0.62, 0.78), (-0.70, 0.78)], 0, -0.15, 0.15)
    kit.scatola(bm, -0.745, 0.745, -0.88, 0.92, 0.256, 0.268)
    kit.scatola(bm, -0.72, 0.72, -0.90, -0.88, 0.256, 0.74)
    kit.scatola(bm, -0.48, 0.48, 0.92, 1.70, 0.256, 0.268)
    kit.tubo(bm, (0.0, -0.56, 0.70), (0.0, -0.49, 0.80), 0.013, seg=6)
    ce = Vector((0.36, -0.40, 0.96))
    n = Vector((0.0, 0.88, 0.47)).normalized()
    u = Vector((1.0, 0.0, 0.0))
    w = n.cross(u).normalized()
    giro = [ce + (u * math.cos(t) + w * math.sin(t)) * 0.185 for t in np.linspace(0, 2 * math.pi, 13)]
    for p, q in zip(giro, giro[1:]):
        kit.tubo(bm, p, q, 0.014, seg=5)
    for t in (0.0, math.pi, -math.pi / 2):
        kit.tubo(bm, ce, ce + (u * math.cos(t) + w * math.sin(t)) * 0.185, 0.013, seg=4)
    kit.disco(bm, ce, n, 0.06, seg=8, spessore=0.04)
    kit.tubo(bm, ce, ce - n * 0.28, 0.03, seg=6)
    kit.scatola(bm, -0.12, 0.12, -0.585, -0.560, 1.355, 1.420, smusso=0.01)
    kit.tubo(bm, (0.0, -0.57, 1.41), (0.0, -0.55, 1.445), 0.007, seg=5)
    bm.normal_update()
    kit.uv_interni(bm, bm.faces)
    off.oggetto("Interior", bm, off.m("interni"))


def ruote(off):
    r = D["ruote"]
    ca, cp = r["carreggiata"]
    for nome, k, x in (("Wheel_FL", "ant", ca / 2), ("Wheel_FR", "ant", -ca / 2), ("Wheel_RL", "post", cp / 2), ("Wheel_RR", "post", -cp / 2)):
        off.ruota(nome, (x, r[k]["y"], r[k]["z"]), r[k]["r"], r["larga"], cerchio=CERCHIO, fuori=1 if x > 0 else -1)
    cerchi_argento(off)


def main():
    off = kit.Officina("lancetta_musetta")
    luci = {k: bmesh.new() for k in ("Headlights", "Taillights", "Numberplate_Rear", "Numberplate_Front")}
    bm = lamiera()
    intera = bm.copy()
    ap = Appoggio(bm.copy())                 # la lamiera senza tagli: ci si appoggiano fari, fili e fasce
    bm, vasche = kit.passaruota(bm, ARCHI, x_fuori=0.78)
    vasche.free()
    passaruota_neri(bm)
    if BLOCCO:
        for f in bm.faces:
            f.material_index = 0 if f.material_index > PLASTICA else f.material_index
    else:
        finestre(off, bm)
        tagli(bm)
    bm.normal_update()
    prima = sum(len(f.verts) - 2 for f in bm.faces)
    kit.alleggerisci(bm, 1.5)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4], quad_method="BEAUTY", ngon_method="BEAUTY")
    passaruota_neri(bm)
    print("[musetta] scocca:", prima, "triangoli, alleggerita", sum(len(f.verts) - 2 for f in bm.faces))
    bm.normal_update()
    pieghe(bm)
    kit.uv_scatola(bm, [f for f in bm.faces if f.material_index == 0])
    kit.uv_punto(bm, [f for f in bm.faces if f.material_index == PLASTICA], kit.UV_PLASTICA)
    kit.uv_punto(bm, [f for f in bm.faces if f.material_index == NERO])
    corpo = off.oggetto("Body", bm, off.m("corpo"), off.m("fessura"), off.m("sotto"))
    kit.liscia(corpo, 32, pesata=True, vivi=True)
    lucida(corpo, intera, piega)
    ruote(off)
    if not BLOCCO:
        fili(ap)
        fasce(ap)
        fari(ap, luci)
        fanali(ap, luci)
        griglia(ap)
        maniglie(ap)
        specchi = accessori(ap)
        for b in (ap.nero, ap.plastica, ap.chiaro, ap.vernice, specchi):
            b.normal_update()
        kit.uv_punto(ap.nero, ap.nero.faces)
        kit.uv_punto(ap.plastica, ap.plastica.faces, kit.UV_PLASTICA)
        for b in (ap.chiaro, ap.vernice, specchi):
            kit.uv_scatola(b, b.faces)
        kit.liscia(off.oggetto("Body_Seams", ap.nero, off.m("fessura")), 40)
        kit.liscia(off.oggetto("Body_Plastic", ap.plastica, off.m("sotto")), 40)
        kit.unisci(ap.chiaro, specchi)
        kit.liscia(off.oggetto("Body_Chrome", ap.chiaro, off.m("cromo")), 40)
        kit.liscia(off.oggetto("Body_Details", ap.vernice, off.m("corpo")), 40)
        interni(off)
        kit.prisma(luci["Numberplate_Rear"], [(1.786, 0.787), (1.794, 0.787), (1.779, 0.897), (1.771, 0.897)], 0, -0.26, 0.26)
        kit.scatola(luci["Numberplate_Front"], -0.26, 0.26, -2.082, -2.074, 0.436, 0.546)
        kit.scatola(ap_targa := bmesh.new(), -0.10, 0.10, -2.076, -2.050, 0.450, 0.532)
        kit.uv_punto(ap_targa, ap_targa.faces, kit.UV_PLASTICA)
        off.oggetto("Body_Platemount", ap_targa, off.m("sotto"))
        r = D["ruote"]
        kit.sottoscocca(off, -1.85, 1.70, lambda y: 0.64, lambda y: F.RIGHE[0](F.S(0.78, y)) + 0.006,
                        [(r[k]["y"], r[k]["z"], r["carreggiata"][k == "post"]) for k in ("ant", "post")], motore="davanti", trazione="davanti", scarico=1, luce=0.14)
        for nome, bl in luci.items():
            bl.normal_update()
            o = off.oggetto(nome, bl, off.m("targa" if nome.startswith("Number") else "luci"))
            if not nome.startswith("Number"):
                kit.liscia(o, 35)
    off.consegna(kit.argomenti()[0] if kit.argomenti() else None)


if __name__ == "__main__":
    main()
