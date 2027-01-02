"""Ricetta: Astona Martina Vantaggiu, coupé inglese a due posti del 2005-2017 (veicolo 506 del gioco), fatta da zero dai disegni.

Riferimenti (restano fuori dal repo; qui solo le misure lette):
- disegno: getoutlines.com '2006 Aston Martin V8 Vantage Coupe' (https://getoutlines.com/blueprints/6817/2006-aston-martin-v8-vantage-coupe-blueprints,
  CC BY 4.0, 2981x1743 px, 416,1 px/m): fianco, fronte, dietro e sopra alla stessa scala.
- scheda tecnica (astonmartins.com e carsguide.com.au): 4,380 x 1,866 x 1,255 m, passo 2,600, carreggiate 1,570 / 1,564, gomme 235/40 e
  275/35 R19, motore davanti, trazione dietro.
- foto a tre quarti davanti e dietro da Wikimedia Commons (2007 Aston Martin V8 Vantage 4.3, 2009 silver Aston Martin Vantage): colori, griglia, fanali.
Muso verso -Y, sinistra = +X, terra a z = 0.

La superficie sta in astona_vantaggiu_forma.py. Fili e pezzi appoggiati usano gli attrezzi di alfaremo_165.py; l'ombreggiatura quelli di chia_riu.py.
Le ali sul cofano non ci sono: ci va lo stemma del gioco (Tools/posa_stemmi.py).
Stimati: interni, sotto, dentro dei fari, profondità di griglia e prese d'aria. Gomme col raggio del disegno (0,349; vere 0,335-0,341).

Uso: blender -b --python Modelli/officina/astona_vantaggiu.py -- <cartella>          prova: .blend, triangoli e zip lì
     blender -b --python Modelli/officina/astona_vantaggiu.py -- <cartella> blocco   solo la forma
     blender -b --python Modelli/officina/astona_vantaggiu.py                         zip per il gioco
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
import astona_vantaggiu_forma as F           # noqa: E402
import kit                                   # noqa: E402
from alfaremo_165 import CHIARO, LUCE, NERO, PLASTICA, ROSSO, Appoggio, dentro, doppio, lato, rada, tutta  # noqa: E402
from chia_riu import cerchi_argento, lucida  # noqa: E402
from lamina import inviluppo                 # noqa: E402

D, L, P = F.D, F.L, F.D["fianco"]
PORTE, LUNOTTO, CRISTALLO = 5, 6, 7          # provvisori: fianco dei vetri, vetro dietro, parabrezza (prima dei tagli)
CERCHIO = "Wheel_Motion_m7"                  # sette razze, come nel disegno
BLOCCO = "blocco" in kit.argomenti()
ARCHI = [(D["archi"][k]["y"], D["archi"][k]["z"], D["archi"][k]["r"], 0.55) for k in ("ant", "post")]
FUMO = LUCE(1212, 250, 1292, 330)            # grigio fumo quasi liscio: il fondo del faro, scuro come il vero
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
        if zona == "sopra" and 2 <= i < 5 and -0.47 < y < 1.13:
            m = PORTE
        elif zona == "sopra" and i >= 6 and -0.72 < y < 0.02:
            m = CRISTALLO
        elif zona == "sopra" and i >= 6 and 0.95 < y < 1.89:
            m = LUNOTTO
        elif zona == "sotto" and i == 0 and y < -1.60:
            m = PLASTICA                     # il labbro nero sotto il paraurti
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
        print("[vantaggiu] ATTENZIONE: spigoli aperti", len(aperti), [tuple(round(q, 3) for q in e.verts[0].co) for e in aperti[:4]])
    bm.normal_update()
    return bm


def passaruota_neri(bm):
    for f in bm.faces:
        for y, z, r, fondo in ARCHI:
            if math.hypot(c(f).y - y, c(f).z - z) < r + 0.002 and (abs(f.normal.x) < 0.3 or abs(c(f).x) < fondo + 0.01):
                f.material_index = NERO


def piega(v):
    """Su quale piega della lamiera sta un punto: le due righe della V sul cofano, il labbro dello spoiler, le righe della coda."""
    x, y, z = abs(v.x), v.y, v.z
    if -2.05 < y < -0.70 and z > 0.60:
        return "v" if abs(x - F._vx(y)) < 0.003 else "u" if abs(x - F._ux(y)) < 0.003 else None
    if y > 1.97 and z > 0.85 and abs(z - F._alta(F.S(x, y))) < 0.0015:
        return "labbro"
    for k in (5, 6, 7):
        if y > 1.90 and abs(z - F.RIGHE[k](F.S(x, y))) < 0.0015:
            return k
    return None


def pieghe(bm):
    for e in bm.edges:
        a, b = (piega(v.co) for v in e.verts)
        if a and a == b and (e.verts[0].co.xy - e.verts[1].co.xy).length > 0.008:
            e.smooth = False


def finestre(off, bm):
    """Fascia nera dei finestrini, bordi scuri di parabrezza e lunotto, poi i vetri."""
    fr, so = D["fronte"], D["sopra"]
    for s in (1, -1):
        for f in kit.taglia_vista(bm, inviluppo(P["cornice"]), "fianco", s, lambda f: f.material_index == PORTE and c(f).x * s > 0.4, convesso=True):
            f.material_index = NERO
    fine = [(x, y) for x, y, _ in L["fondo_parabrezza"]] + [(x, y) for x, y, _ in L["parabrezza"]] + [(0.30, -0.045), (0.0, -0.060)]
    for f in kit.taglia_vista(bm, doppio(fine), "sopra", 1, lambda f: f.material_index == CRISTALLO, convesso=True, soglia=0.08):
        f.material_index = NERO
    for f in kit.taglia_vista(bm, doppio(so["lunotto_nero"]), "sopra", 1, lambda f: f.material_index == LUNOTTO, convesso=True, soglia=0.08):
        f.material_index = NERO
    for q in ([(0.56, 0.0), (0.30, -0.045), (0.0, -0.060)], [(x, y) for x, y in so["lunotto_nero"][:3]]):      # il bordo del tetto fa una leggera pancia: il taglio convesso la mangia
        for f in kit.taglia_vista(bm, doppio(q), "sopra", 1, lambda f: f.material_index == NERO and c(f).z > 1.1, convesso=True, soglia=0.08):
            f.material_index = 0
    for f in bm.faces:
        if f.material_index > PLASTICA:
            f.material_index = 0
    nero = lambda f: f.material_index == NERO
    prove = [("Windshield", doppio(fr["parabrezza_vetro"]), "fronte", 1, lambda f: nero(f) and -0.72 < c(f).y < 0.0 and c(f).z > 0.87 and f.normal.y < -0.1),
             ("Glass_Rear", doppio(so["lunotto_vetro"]), "sopra", 1, lambda f: nero(f) and 0.95 < c(f).y < 1.89 and c(f).z > 0.90 and f.normal.z > 0.1)]
    for s, lt in ((1, "L"), (-1, "R")):
        fianco = lambda f, s=s: nero(f) and c(f).x * s > 0.4 and c(f).z > 0.84 and -0.48 < c(f).y < 1.13 and f.normal.x * s > 0.25
        prove += [("Glass_Driver" if s > 0 else "Glass_Passanger", inviluppo(P["vetro_porta"]), "fianco", s, fianco)]
        prove += [(f"Glass_Quarter_{lt}", inviluppo(P["vetro_dietro"]), "fianco", s, fianco)]
    kit.apri_vetri(off, bm, prove, convesso=True)
    for nome in ("Windshield", "Glass_Rear"):    # vetri curvi: lisci, se no il riflesso viene a strisce
        kit.liscia(bpy.data.objects[nome], 40)


_met = D["fronte"]["griglia"]
_alto, _basso = F.tab(_met[:_met.index([0.54, 0.452]) + 1]), F.tab(_met[_met.index([0.54, 0.452]):])


def strisce_griglia():
    """La bocca della griglia ha una rientranza agli angoli (il segno di famiglia): non è convessa, si taglia a strisce convesse."""
    su, giu = (lambda x: float(np.interp(x, *_alto))), (lambda x: float(np.interp(x, *_basso)))
    a = _met[2][0]
    out = [[(-a, su(a)), (0.0, su(0)), (a, su(a)), (a, giu(a)), (-a, giu(a))]]
    xs = [x for x, _ in _met[2:6]] + [0.465]
    lati = [[(p, su(p)), (q, su(q)), (q, giu(q)), (p, giu(p))] for p, q in zip(xs, xs[1:])] + [[(0.465, su(0.465))] + [tuple(p) for p in _met if p[0] > 0.465] + [(0.465, giu(0.465))]]
    return out + [[(s * x, z) for x, z in q] for q in lati for s in (1, -1)]


def tagli(bm):
    """Muso: griglia e bocca. Parafanghi: la presa d'aria. Cofano: due sfoghi. Coda: vano della targa, estrattore, scarichi."""
    fr, di = D["fronte"], D["dietro"]
    davanti = lambda f: c(f).y < -1.90 and c(f).z < 0.66 and f.normal.y < -0.15
    dietro = lambda f: c(f).y > 1.95 and c(f).z < 0.66 and f.normal.y > 0.2
    bocca = set()
    for q in strisce_griglia():
        bocca |= set(kit.taglia_vista(bm, inviluppo(q), "fronte", 1, davanti, convesso=True))
    bocca = [f for f in bocca if f.is_valid]
    r = bmesh.ops.inset_region(bm, faces=bocca, thickness=0.003, depth=-0.055, use_even_offset=True)
    for f in set(bocca) | set(r["faces"]):
        f.material_index = NERO
    kit.incavo_vista(bm, doppio(fr["bocca"]), "fronte", fondo=0.045, bordo=0.010, scelta=davanti, convesso=True)
    for s in (1, -1):
        kit.incavo_vista(bm, inviluppo(P["sfogo"]), "fianco", s, fondo=0.022, bordo=0.004, scelta=lambda f: -1.1 < c(f).y < -0.5 and 0.55 < c(f).z < 0.80, convesso=True)
        kit.incavo_vista(bm, inviluppo([(s * x, y) for x, y in D["sopra"]["sfogo_cofano"]]), "sopra", fondo=0.008, bordo=0.003, materiale=PLASTICA,
                         scelta=lambda f: -1.1 < c(f).y < -0.70 and c(f).z > 0.80 and f.normal.z > 0.5, convesso=True)
        x, z, rr = di["scarico"]
        kit.incavo_vista(bm, inviluppo([(s * x + (rr + 0.004) * math.cos(t), z + (rr + 0.004) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 21)[:-1]]), "dietro",
                         fondo=0.045, bordo=0.005, scelta=lambda f: dietro(f) and c(f).x * s > 0.3, convesso=True)
    kit.incavo_vista(bm, doppio(di["targa"]), "dietro", fondo=0.020, bordo=0.008, materiale=None, scelta=dietro, convesso=True)
    kit.incavo_vista(bm, doppio(di["estrattore"]), "dietro", fondo=0.012, bordo=0.006, materiale=PLASTICA, scelta=dietro, convesso=True)
    bm.normal_update()


def su_fianco(pts):
    """Una linea [(y, z)] letta di fianco con la sua x."""
    return [(F.x_di(y, z), y, z) for y, z in pts]


def fuori(s, y, z, e=0.02):
    """La normale della fiancata in un punto: i dischi piatti seguono la curva, se no ne spunta solo mezzo."""
    return Vector((s, -(F.x_fianco(y + e, z) - F.x_fianco(y - e, z)) / (2 * e), -(F.x_fianco(y, z + e) - F.x_fianco(y, z - e)) / (2 * e))).normalized()


def giro_porta():
    """Fessura della porta: giù davanti, sotto, su dietro fino al tetto. In alto il taglio corre sotto la cornice lucida, nel nero del vetro: non si disegna."""
    p = D["porta"]
    return su_fianco([(-0.468, 0.853)] + p["ant"][::-1] + p["giu"] + p["post"] + p["montante"][1:])


def fili(ap):
    """Fessure e guarnizioni: fili neri, non solchi. Cromature attorno ai finestrini e sulla presa dei parafanghi."""
    for s in (1, -1):
        ap.filo(rada(lato(L["cofano"] + [(0.734, -0.585, 0.873)], s)), passo=0.10)
        ap.filo(rada(lato(L["paraurti_su"], s)), 0.006, passo=0.08)
        porta = giro_porta()
        tetto = [q for q in reversed(L["gronda"]) if -0.45 < q[1] < 0.72]
        ap.filo(dentro(lato(porta + tetto, s), 0.0095)[:len(porta)], 0.007, 0.0050, passo=0.034)                                 # dal lato della porta: il taglio non lo spezza
        ap.filo(rada(lato(su_fianco([(0.585, 0.413), (0.70, 0.417), (0.82, 0.423), (0.925, 0.428)]), s)), 0.006, passo=0.10)       # cucitura sopra la minigonna
        ap.filo(rada(lato(su_fianco([(-0.915, 0.279), (-0.75, 0.281), (-0.57, 0.284)]), s)), 0.006, passo=0.10)
        ap.filo(rada(lato(L["costola"][1:], s)), 0.005, 0.0015, passo=0.12)
        ap.filo(rada(lato(L["baule"] + [(0.517, 2.094, 0.897), (0.515, 2.1075, 0.8915), (0.514, 2.104, 0.885)] + L["baule_giu"][1:], s), 0.0005), 0.007, 0.0045, passo=0.03)
        ap.filo(rada(lato(L["coda_su"], s)), 0.007, passo=0.06)
        g = lambda y: (F._gx(y), y, F._gz(y))
        e = lambda y: (F._ex(y), y, F._ez(y))
        su, giu = [g(y) for y in (-0.38, -0.30, -0.20, -0.10, 0, 0.10, 0.20, 0.30, 0.42, 0.55, 0.66)], [q for q in P["cornice"][:6]]
        coda = su_fianco([(0.80, 1.137), (0.90, 1.112), (1.0, 1.082), (1.115, 1.044)])
        sotto = lambda y: float(np.interp(y, *F.tab(giu)))
        basso = [(F.x_di(y, sotto(y) + 0.002), y, sotto(y) + 0.002) for y in (-0.44, -0.2, 0.0, 0.2, 0.4, 0.63)]
        for tratto in (su_fianco([(-0.455, 0.866)]) + su, [g(0.775)] + coda, basso,                                                 # cornice lucida, interrotta al taglio della porta
                       su_fianco([(0.715, 0.917), (0.85, 0.926), (0.97, 0.936), (1.03, 0.956), (1.07, 0.988), (1.112, 1.040)])):
            ap.riga(lato(tratto, s), 0.012, 0.006, passo=0.08)
        for y, z, r, _ in ARCHI:                                                              # labbro dei passaruota, in tinta
            giro = [(y + (r + 0.014) * math.cos(t), z + (r + 0.014) * math.sin(t)) for t in np.linspace(-0.25, math.pi + 0.25, 35)]
            ap._posa(ap.vernice, [(s * F.x_fianco(u, w), u, w) for u, w in giro], 0.026, 0.005, False, 0.10)
        (ya, za), (yb, zb) = P["fregio"]
        z_ = lambda y: za + (zb - za) * (y - ya) / (yb - ya)
        ap.riga([(s * F.x_fianco(y, z_(y)), y, z_(y)) for y in np.linspace(-0.985, -0.575, 7)], 0.013, 0.014, passo=0.08)           # il listello cromato dentro la presa
        y, z, r = P["freccia"]
        kit.disco(ap.chiaro, (s * (F.x_fianco(y, z) + 0.003), y, z), fuori(s, y, z), r, seg=12, spessore=0.006)
        y0, y1, zm = P["maniglia"]                                                            # maniglia a filo: placca in tinta col giro scuro
        q = [(y0 + 0.018 + 0.018 * math.cos(t), zm + 0.018 * math.sin(t)) for t in np.linspace(math.pi / 2, 1.5 * math.pi, 6)]
        q += [(y1 - 0.018 + 0.018 * math.cos(t), zm + 0.018 * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 6)]
        giro = [(s * F.x_fianco(u, w), u, w) for u, w in q]
        ap.filo(giro, 0.006, 0.003, True, 0.05)
        y, z = P["serratura"]
        kit.disco(ap.chiaro, (s * (F.x_fianco(y, z) + 0.002), y, z), fuori(s, y, z), 0.011, seg=10, spessore=0.005)
    ap.filo(rada(tutta(L["cofano_muso"])), 0.006, passo=0.08)
    ap.filo(rada(tutta(L["pannello"])), 0.007, passo=0.08)
    y, z, ry, rz = P["tappo"]                                                                 # sportellino del serbatoio, solo a sinistra
    ap.filo([(F.x_di(y + ry * math.cos(a), z + rz * math.sin(a)), y + ry * math.cos(a), z + rz * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)[:-1]],
            0.005, 0.002, True)


def fari(ap, luci):
    """Fari a goccia, scuri dentro: due proiettori tondi, la luce di posizione e la fila di led verso la griglia."""
    al = BVHTree.FromBMesh(ap.src)
    for s in (1, -1):
        n, _ = kit.nastro_3d(ap.src, lato(L["faro_giu"], s), lato(L["faro_su"], s), 18, 6, 0.008, FUMO)
        kit.unisci(luci["Headlights"], n)
        ap.filo(lato(L["faro_giu"] + L["faro_su"][-2:0:-1], s), 0.009, 0.0035, True)
        for x, z, r in D["fronte"]["fari"][:3]:
            p, no, _, _ = al.ray_cast(Vector((s * x, -4, z)), Vector((0, 1, 0)))
            verso = (no + Vector((0, -0.45, 0))).normalized()                                 # i proiettori guardano un po' più avanti del vetro
            kit.luce_tonda(luci["Headlights"], p + no * (0.005 + 0.16 * r), verso, r, kit.rett_luce("faro_tondo"), seg=18 if r > 0.02 else 10,
                           spessore=0.35 * r + 0.008, bombatura=0.16 * r + 0.003, anelli=2)
            if r > 0.02:
                giro = [p + no * 0.008 + (Vector((math.cos(t), 0, math.sin(t))) - no * no.dot(Vector((math.cos(t), 0, math.sin(t))))) * (r + 0.006) for t in np.linspace(0, 2 * math.pi, 19)[:-1]]
                ap.riga([tuple(q) for q in giro], 0.007, 0.011, True, 0.05)                   # anello cromato
        su, giu = (np.array(lato(L[k][:n], s), float) for k, n in (("faro_su", 5), ("faro_giu", 4)))
        su, giu = (np.stack([np.interp(np.linspace(0, 1, 9), np.linspace(0, 1, len(q)), q[:, i]) for i in range(3)], 1) for q in (su, giu))
        a, b = su * 0.90 + giu * 0.10, su * 0.72 + giu * 0.28                                 # la fila di led lungo il bordo verso il cofano
        n, _ = kit.nastro_3d(ap.src, a[1:], b[1:], 9, 1, 0.011, CHIARO)
        kit.unisci(luci["Headlights"], n)


def fanali(ap, luci):
    """Fanali rossi a C attorno al pezzo in tinta, retromarcia chiara in basso, terzo stop sotto lo spoiler, catarifrangenti nel paraurti."""
    al = BVHTree.FromBMesh(ap.src)
    su = lambda x, z: tuple(al.ray_cast(Vector((x, 4, z)), Vector((0, -1, 0)))[0])
    for s in (1, -1):
        n, _ = kit.nastro_3d(ap.src, lato(L["fanale_giu"], s), lato(L["fanale_su"], s), 16, 6, 0.007, ROSSO)
        kit.unisci(luci["Taillights"], n)
        ap.filo(lato(L["fanale_giu"] + L["fanale_su"][-2::-1], s), 0.008, 0.0035, True)
        xs = (0.396, 0.47, 0.55, 0.62, 0.66, 0.684)
        basso, alto = (0.7245, 0.7245, 0.7245, 0.7250, 0.7265, 0.7380), (0.7820, 0.7795, 0.7770, 0.7745, 0.7725, 0.7600)
        n, _ = kit.nastro_3d(ap.src, [su(s * x, z) for x, z in zip(xs, basso)], [su(s * x, z) for x, z in zip(xs, alto)], 8, 2, 0.0105)
        kit.unisci(ap.vernice, n)
        n, _ = kit.nastro_3d(ap.src, [su(s * x, 0.7025) for x in (0.440, 0.480, 0.520)], [su(s * x, 0.7200) for x in (0.440, 0.480, 0.520)], 3, 1, 0.0095, CHIARO)
        kit.unisci(luci["Taillights"], n)
        xs = (0.570, 0.625, 0.680)
        n, _ = kit.nastro_3d(ap.src, [su(s * x, 0.408) for x in xs], [su(s * x, 0.432) for x in xs], 4, 1, 0.005, ROSSO)
        kit.unisci(luci["Taillights"], n)
    a, z0, z1 = D["dietro"]["stop"]
    xs = np.linspace(-a, a, 7)
    n, _ = kit.nastro_3d(ap.src, [su(x, z0 - 0.012) for x in xs], [su(x, z1 - 0.012) for x in xs], 6, 1, 0.005, ROSSO)
    kit.unisci(luci["Taillights"], n)


def griglia(ap):
    """La griglia: cornice chiara, sette stecche orizzontali cromate, i sostegni scuri; rete nella bocca di sotto."""
    al = BVHTree.FromBMesh(ap.src)
    y = lambda x, z: al.ray_cast(Vector((float(x), -4, float(z))), Vector((0, 1, 0)))[0].y
    giro = [(x, z) for x, z in _met] + [(-x, z) for x, z in _met[-2:0:-1]]
    ap.riga([(x, y(x, z), z) for x, z in giro], 0.009, 0.005, True, 0.04)
    for z in (0.5535, 0.5275, 0.5015, 0.4770, 0.4510, 0.4250, 0.3985):
        t = [float(np.interp(-z, *F.tab([(-q, x) for x, q in _met[2:9]]))) if z > 0.452 else float(np.interp(z, *F.tab([(q, x) for x, q in _met[8:12]])))]
        m = t[0] - 0.002
        kit.unisci(ap.chiaro, kit.loft([[(x, y(x, z) + a, z + b) for a, b in ((0.010, -0.0035), (0.007, 0.0), (0.010, 0.0035), (0.030, 0.0025), (0.030, -0.0025))] for x in np.linspace(-m, m, 13)]))
    for x in (-0.325, -0.163, 0.0, 0.163, 0.325):
        z0, z1 = float(np.interp(abs(x), *_basso)), float(np.interp(abs(x), *_alto))
        kit.unisci(ap.plastica, kit.loft([[(x - 0.003, y(x, z) + 0.018, z), (x + 0.003, y(x, z) + 0.018, z), (x + 0.003, y(x, z) + 0.040, z), (x - 0.003, y(x, z) + 0.040, z)] for z in np.linspace(z0, z1, 4)]))
    q = doppio(D["fronte"]["bocca"])
    for z in np.linspace(0.229, 0.301, 5):
        t = sorted(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(q, q[1:] + q[:1]) if (a[1] - z) * (b[1] - z) < 0)
        kit.unisci(ap.plastica, kit.loft([[(x, y(x, z) + a, z + b) for a, b in ((0.020, -0.002), (0.020, 0.002), (0.030, 0.002), (0.030, -0.002))] for x in np.linspace(t[0], t[-1], 9)]))
    for x in np.linspace(-0.42, 0.42, 15):
        t = sorted(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(q, q[1:] + q[:1]) if (a[0] - x) * (b[0] - x) < 0)
        ym = y(x, (t[0] + t[-1]) / 2)
        kit.scatola(ap.plastica, x - 0.002, x + 0.002, ym + 0.022, ym + 0.032, t[0], t[-1])


def reti(ap):
    """Le stecche scure delle due prese dei parafanghi e degli sfoghi sul cofano."""
    q = inviluppo(P["sfogo"])
    for s in (1, -1):
        for z in (0.638, 0.655, 0.690, 0.707, 0.722):
            t = sorted(a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1]) for a, b in zip(q, q[1:] + q[:1]) if (a[1] - z) * (b[1] - z) < 0)
            kit.unisci(ap.plastica, kit.loft([[(s * (F.x_fianco(y, z) + a), y, z + b) for a, b in ((-0.010, -0.0022), (-0.008, 0.0022), (-0.018, 0.0022), (-0.018, -0.0022))]
                                              for y in np.linspace(t[0] + 0.004, t[-1] - 0.004, 5)]))


def coda(ap):
    """Scarichi tondi e alette dell'estrattore."""
    al = BVHTree.FromBMesh(ap.src)
    y = lambda x, z: al.ray_cast(Vector((float(x), 4, float(z))), Vector((0, -1, 0)))[0].y
    x, z, r = D["dietro"]["scarico"]
    for s in (1, -1):
        y0 = y(s * x, z)
        anelli = []
        for d, k in ((-0.06, 1.0), (0.012, 1.0), (0.016, 0.96), (0.014, 0.88), (-0.045, 0.84)):
            anelli.append([(s * x + r * k * math.cos(t), y0 + d + 0.10 * (r * math.sin(t)), z + r * k * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 19)[:-1]])
        n = kit.loft(anelli, tappo_ultimo=False)
        kit.unisci(ap.chiaro, n)
        kit.disco(ap.nero, (s * x, y0 - 0.035, z), (0, 1, 0), r * 0.86, seg=16, spessore=0.004)
    for x in (-0.36, -0.18, 0.0, 0.18, 0.36):
        kit.scatola(ap.plastica, x - 0.006, x + 0.006, 2.02, y(x, 0.30) - 0.004, 0.250, 0.332)
    for z in (0.268, 0.292, 0.316):                                                            # la rete nera nell'estrattore
        m = 0.49 - 0.0
        kit.unisci(ap.nero, kit.loft([[(x, y(x, z) + a, z + b) for a, b in ((-0.004, -0.002), (-0.004, 0.002), (-0.014, 0.002), (-0.014, -0.002))] for x in np.linspace(-m, m, 7)]))


def accessori(ap):
    """Specchietti in tinta col braccio, tergicristalli, antenna a pinna."""
    specchi = bmesh.new()
    al = BVHTree.FromBMesh(ap.src)
    for s in (1, -1):
        faccia = [(0.806, 0.935), (0.812, 0.905), (0.820, 0.874), (0.848, 0.862), (0.930, 0.862), (0.985, 0.868), (1.004, 0.890), (1.008, 0.918), (0.992, 0.942), (0.950, 0.962), (0.892, 0.971), (0.840, 0.965), (0.814, 0.952)]
        cx, cz = 0.905, 0.917
        fette = [(-0.068, 0.004, 0.96), (-0.076, 0.002, 1.0), (-0.130, 0.0, 0.99), (-0.185, -0.004, 0.90), (-0.230, -0.012, 0.74), (-0.260, -0.022, 0.50), (-0.274, -0.030, 0.22)]
        kit.unisci(ap.vernice, kit.loft([[(s * (cx + dx + (x - cx) * k), y + (x - cx) * 0.14, cz + (z - cz) * k) for x, z in faccia] for y, dx, k in fette]))
        f = specchi.faces.new([specchi.verts.new((s * (cx + 0.004 + (x - cx) * 0.86), -0.0665 + (x - cx) * 0.14, cz + (z - cz) * 0.84)) for x, z in faccia])
        f.normal_update()
        if f.normal.y < 0:
            f.normal_flip()
        x_ = lambda y, z: al.ray_cast(Vector((4, y, z)), Vector((-1, 0, 0)))[0].x
        base = [(-0.455, 0.862), (-0.345, 0.868), (-0.345, 0.945), (-0.395, 0.905)]                                    # triangolo nero nell'angolo del vetro
        kit.unisci(ap.nero, kit.loft([[(s * (x_(y, z) - 0.010), y, z) for y, z in base], [(s * (x_(y, z) + 0.005), y, z) for y, z in base]]))
        a = [(-0.435, 0.852), (-0.325, 0.856), (-0.330, 0.874), (-0.420, 0.874)]                                        # braccio
        kit.unisci(ap.vernice, kit.loft([[(s * 0.760, y, z) for y, z in a], [(s * 0.820, y + 0.070, z + 0.006) for y, z in a], [(s * 0.880, -0.215 + 0.9 * (y + 0.38), z + 0.018) for y, z in a]]))

    def su(x, z, h, verso=-1):               # punto sul vetro visto da davanti
        hit, no, _, _ = al.ray_cast(Vector((x, 4 * verso, z)), Vector((0, -verso, 0)))
        return hit + no * h
    for perno, lama in (((0.50, 0.915), [(0.40, 0.935), (0.20, 0.950), (0.02, 0.950), (-0.14, 0.940)]), ((-0.08, 0.925), [(-0.18, 0.938), (-0.34, 0.940), (-0.48, 0.930), (-0.60, 0.915)])):
        q = [su(x, z, 0.010) for x, z in lama]
        for a, b in zip(q, q[1:]):
            kit.tubo(ap.nero, a, b, 0.006, seg=4)
        kit.tubo(ap.nero, su(*perno, 0.010), q[1] + Vector((0, 0, 0.004)), 0.008, seg=5, r2=0.005)
    b = al.ray_cast(Vector((0, 0.88, 4)), Vector((0, 0, -1)))[0]                                                        # antenna in fondo al tetto
    kit.tubo(ap.nero, b, b + Vector((0, 0.012, 0.014)), 0.016, seg=8, r2=0.008)
    kit.tubo(ap.nero, b + Vector((0, 0.010, 0.012)), b + Vector((0, 0.065, 0.085)), 0.004, seg=5, r2=0.003)
    return specchi


def interni(off):
    """Due poltrone basse, plancia, tunnel largo, volante a sinistra, ripiano sotto il lunotto, pannelli delle porte. Nel gioco sedili, plancia e volante
    arrivano da un'auto della serie ("arredo" in veicoli_esterni.json): qui servono le loro misure."""
    bm = bmesh.new()
    for s in (1, -1):
        xs = sorted((s * 0.13, s * 0.62))
        kit.prisma(bm, [(-0.14, 0.20), (0.36, 0.20), (0.40, 0.36), (-0.14, 0.41)], 0, *xs)
        kit.prisma(bm, [(0.30, 0.35), (0.46, 0.35), (0.66, 0.90), (0.53, 0.92)], 0, *xs)
        kit.prisma(bm, [(0.57, 0.93), (0.67, 0.92), (0.71, 1.06), (0.63, 1.07)], 0, *sorted((s * 0.27, s * 0.48)))
        kit.scatola(bm, *sorted((s * 0.755, s * 0.770)), -0.50, 0.68, 0.22, 0.83)
    kit.prisma(bm, [(-0.70, 0.50), (-0.36, 0.50), (-0.32, 0.70), (-0.42, 0.815), (-0.66, 0.845)], 0, -0.69, 0.69)
    kit.prisma(bm, [(-0.45, 0.80), (-0.33, 0.78), (-0.37, 0.872), (-0.50, 0.862)], 0, 0.18, 0.56)                      # palpebra
    fuori, dentro_ = [], []                                                                   # mensola fra plancia e parabrezza: senza, da dentro si vede sotto il cofano
    for x in (0.0, 0.15, 0.30, 0.42, 0.54, 0.64, 0.70):
        yb, zb = (float(np.interp(x, *F.tab([(q[0], q[k]) for q in L["fondo_parabrezza"]]))) for k in (1, 2))
        fuori.append((x, yb + 0.018, zb - 0.010))
        dentro_.append((x, -0.47, 0.856))
    for r in (fuori, dentro_):
        r[:0] = [(-x, y, z) for x, y, z in r[:0:-1]]
    vf, vd = ([bm.verts.new(p) for p in r] for r in (fuori, dentro_))
    for k in range(len(vf) - 1):
        bm.faces.new((vf[k], vd[k], vd[k + 1], vf[k + 1]))
    kit.scatola(bm, -0.56, 0.56, 0.80, 1.72, 0.74, 0.76)                                      # ripiano del bagagliaio
    kit.scatola(bm, -0.70, 0.70, 0.78, 0.80, 0.20, 0.76)
    kit.scatola(bm, -0.11, 0.11, -0.40, 0.78, 0.20, 0.40, smusso=0.02)
    kit.prisma(bm, [(-0.40, 0.33), (-0.20, 0.38), (-0.33, 0.68), (-0.40, 0.68)], 0, -0.14, 0.14)
    kit.scatola(bm, -0.755, 0.755, -0.55, 0.80, 0.180, 0.192)
    kit.scatola(bm, -0.74, 0.74, -0.57, -0.55, 0.180, 0.60)
    kit.tubo(bm, (0.0, -0.12, 0.38), (0.0, -0.09, 0.49), 0.013, seg=6)
    ce = Vector((0.37, -0.17, 0.77))
    n = Vector((0.0, 0.92, 0.39)).normalized()
    u = Vector((1.0, 0.0, 0.0))
    w = n.cross(u).normalized()
    giro = [ce + (u * math.cos(t) + w * math.sin(t)) * 0.180 for t in np.linspace(0, 2 * math.pi, 13)]
    for p, q in zip(giro, giro[1:]):
        kit.tubo(bm, p, q, 0.014, seg=5)
    for t in (0.0, math.pi, -math.pi / 2):
        kit.tubo(bm, ce, ce + (u * math.cos(t) + w * math.sin(t)) * 0.180, 0.013, seg=4)
    kit.disco(bm, ce, n, 0.06, seg=8, spessore=0.04)
    kit.tubo(bm, ce, ce - n * 0.24, 0.03, seg=6)
    kit.scatola(bm, -0.11, 0.11, -0.145, -0.120, 1.085, 1.145, smusso=0.01)
    kit.tubo(bm, (0.0, -0.130, 1.135), (0.0, -0.105, 1.150), 0.006, seg=5)
    bm.normal_update()
    kit.uv_interni(bm, bm.faces)
    off.oggetto("Interior", bm, off.m("interni"))


def ruote(off):
    r = D["ruote"]
    ca, cp = r["carreggiata"]
    for nome, k, x in (("Wheel_FL", "ant", ca / 2), ("Wheel_FR", "ant", -ca / 2), ("Wheel_RL", "post", cp / 2), ("Wheel_RR", "post", -cp / 2)):
        off.ruota(nome, (x, r[k]["y"], r[k]["z"]), r[k]["r"], r["larga"][k == "post"], cerchio=CERCHIO, fuori=1 if x > 0 else -1)
    cerchi_argento(off)


def main():
    off = kit.Officina("astona_vantaggiu")
    luci = {k: bmesh.new() for k in ("Headlights", "Taillights", "Numberplate_Rear", "Numberplate_Front")}
    bm = lamiera()
    intera = bm.copy()
    ap = Appoggio(bm.copy())                 # la lamiera senza tagli: ci si appoggiano fari, fili e fasce
    bm, vasche = kit.passaruota(bm, ARCHI, x_fuori=0.80)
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
    print("[vantaggiu] scocca:", prima, "triangoli, alleggerita", sum(len(f.verts) - 2 for f in bm.faces))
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
        fari(ap, luci)
        fanali(ap, luci)
        griglia(ap)
        reti(ap)
        coda(ap)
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
        kit.prisma(luci["Numberplate_Rear"], [(2.172, 0.418), (2.180, 0.418), (2.198, 0.528), (2.190, 0.528)], 0, -0.26, 0.26)
        kit.scatola(luci["Numberplate_Front"], -0.26, 0.26, -2.190, -2.182, 0.300, 0.410)
        kit.scatola(ap_targa := bmesh.new(), -0.10, 0.10, -2.184, -2.150, 0.315, 0.395)
        kit.uv_punto(ap_targa, ap_targa.faces, kit.UV_PLASTICA)
        off.oggetto("Body_Platemount", ap_targa, off.m("sotto"))
        r = D["ruote"]
        kit.sottoscocca(off, -1.95, 1.72, lambda y: 0.64, lambda y: F.RIGHE[0](F.S(0.80, y)) + 0.006,
                        [(r[k]["y"], r[k]["z"], r["carreggiata"][k == "post"]) for k in ("ant", "post")], motore="davanti", trazione="dietro", scarico=1, luce=0.12)
        for nome, bl in luci.items():
            bl.normal_update()
            o = off.oggetto(nome, bl, off.m("targa" if nome.startswith("Number") else "luci"))
            if not nome.startswith("Number"):
                kit.liscia(o, 35)
    off.consegna(kit.argomenti()[0] if kit.argomenti() else None)


if __name__ == "__main__":
    main()
