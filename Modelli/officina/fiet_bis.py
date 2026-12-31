"""Ricetta: Fiet Bis, la piccola italiana squadrata col motore dietro (anni '70), fatta da zero sul disegno quotato.

Riferimenti (restano fuori dal repo; qui solo le misure lette): vedi "fonte" in fiet_bis_tavola.json. Lunghezza 3,054,
passo 1,840, larghezza 1,377 ai passaruota, altezza 1,335, carreggiate 1,142 / 1,203, gomme 135 SR 12, 110 km/h.
Muso verso -Y, sinistra = +X, terra a z = 0.

Carrozzeria con kit.scafo_a_binari. I binari, dal centro in alto: mezzeria, due di bombatura, bordo alto (cofano, montante
A, gronda, spigolo della coda), base dei vetri, cresta (piega del parafango e spalla), nervatura dal faro al fanale (doppia:
sotto rientra di 7 mm), linea bassa (doppia), soglia, fondo. Muso e coda curvi in pianta: kit.inclina_faccia con `arco`.

Uso: blender -b --python Modelli/officina/fiet_bis.py -- <cartella>   prova: .blend, triangoli e zip lì
     blender -b --python Modelli/officina/fiet_bis.py                 zip in Modelli/veicoli_esterni/
"""
import math
import os
import sys

import bmesh
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import kit                                   # noqa: E402

D = kit.Disegno(os.path.join(QUI, "fiet_bis_disegno.json"))
M, R, F = D["muso"], D["coda"], D["fianco"]
Y0, Y1 = M["faccia_y"], R["faccia_y"]
CERCHIO = "Wheel_Stamped_Old"

z_alto = lambda y, _t=kit.tab(D["profilo"]["punti"]): float(np.interp(y, *_t))
tx = kit.curva(D["abitacolo"])
pianta = kit.curva(D["pianta"])
_gronda = kit.tab(D["gronda"]["punti"])
_cresta, _cresta_x = kit.curva(D["cresta"]["punti"]), kit.curva(D["cresta"]["x"])
_nerv = kit.curva(D["nervatura"]["punti"])
z_fondo = lambda y, _t=kit.tab(D["fondo"]): float(np.interp(y, *_t))
A_PIEDE = float(_gronda[0][0])               # piede del montante A
Y_COFANO = -0.73                             # bordo dietro del cofano in mezzeria
# il buco nella scocca è 1 cm più largo del labbro, che ne copre il bordo
ARCHI = [(a["y"], a["z"], a["r"] + 0.010, 0.40) for a in (D["archi"]["ant"], D["archi"]["post"])]
LABBRO, SPORGE = D["archi"]["labbro"], D["archi"]["sporge"]
c = lambda f: f.calc_center_median()


def misto(a, b, t, t0, t1):
    """Da `a` a `b` quando t va da t0 a t1, morbido."""
    k = min(1.0, max(0.0, (t - t0) / (t1 - t0)))
    k = k * k * (3 - 2 * k)
    return a + (b - a) * k


def z_gronda(y):
    return min(float(np.interp(y, *_gronda)), z_alto(y) - 0.004)


def z_nerv(y):
    return min(_nerv(y), z_alto(y) - 0.012)


def z_cresta(y):
    z = min(_cresta(y), z_alto(y) - 0.008)
    if y > A_PIEDE:
        z = min(z, z_gronda(y) - 0.010)
    return max(z, z_nerv(y) + 0.004)


def x_cresta(y):
    return _cresta_x(y) if y < -0.55 else min(tx(z_cresta(y)), pianta(y) - 0.003)


def righe(y):
    """La sezione a y: i punti (x, z) dei binari, dal centro in alto al centro in basso."""
    za, zc, xc = z_alto(y), z_cresta(y), x_cresta(y)
    h = za - zc
    cofano = [(0.45 * xc, za - 0.02 * h), (0.78 * xc, za - 0.29 * h), (0.93 * xc, za - 0.70 * h), (0.975 * xc, za - 0.88 * h)]
    zg = z_gronda(max(y, A_PIEDE))
    xg = min(tx(zg) - 0.006, pianta(y) - 0.012)
    zb = max(min(0.856, zg - 0.005), zc + 0.003)
    k = misto(0.40, 1.0, y, -0.45, -0.20)                    # il parabrezza è meno curvo del tetto agli angoli
    cabina = [(0.78 * xg, za - 0.20 * (za - zg)), (0.955 * xg, za - (0.60 if k > 0.5 else 0.75) * (za - zg)), (xg, zg),
              (min(tx(zb), pianta(y) - 0.008), zb)]
    t = misto(0.0, 1.0, y, Y_COFANO + 0.01, A_PIEDE + 0.01)
    su = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(cofano, cabina)] if 0 < t < 1 else (cabina if t else cofano)
    p, zn, zf = pianta(y), z_nerv(y), z_fondo(y)
    zl = max(D["linea_bassa_z"], zf + 0.09)
    zs = max(D["soglia_z"], zf + 0.035)
    stringe = 0.075 * max(0.0, 1 - (y - Y0) / 0.16) + 0.05 * max(0.0, 1 - (Y1 - y) / 0.16)
    giu = [(xc, zc), (p, zn), (p - 0.007, zn - 0.010), (p - 0.006, zl), (p - 0.013, zl - 0.010),
           (p - 0.022 - stringe * 0.35, zs), (p - 0.055 - stringe, zf)]
    return [(0.0, za)] + su + giu + [(0.0, zf + 0.004)]


def stazioni():
    s = set()
    for a, b, passo in ((Y0, Y0 + 0.10, 0.02), (Y0 + 0.10, Y_COFANO, 0.075), (Y_COFANO, -0.57, 0.022), (-0.57, -0.20, 0.045),
                        (-0.20, 0.86, 0.13), (0.86, 1.02, 0.025), (1.02, Y1 - 0.20, 0.06), (Y1 - 0.20, Y1, 0.025)):
        s |= {round(float(y), 4) for y in np.arange(a, b, passo)}
    return sorted(s | {Y1})


TRA = [1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]
SPIGOLI = (3, 5, 6, 7, 8, 9, 10, 11)


def scafo():
    ys = stazioni()
    sez = [righe(y) for y in ys]
    binari = [[(s[k][0], y, s[k][1]) for y, s in zip(ys, sez)] for k in range(len(sez[0]))]
    bm, _ = kit.scafo_a_binari(binari, ys, TRA, SPIGOLI)
    for y, P, xs in ((Y0, M, (0.10, 0.30, 0.45, 0.50, 0.545)), (Y1, R, (0.30, 0.45, 0.50, 0.545, 0.58))):
        kit.tappo_a_strisce(bm, y, [s * x for x in xs for s in (1, -1)] + [0.0])
        kit.inclina_faccia(bm, y, P["profilo"], sfuma=0.12, arco=P["arco"], sfuma_arco=0.30)
    kit.tappi_in_triangoli(bm)
    bm.normal_update()
    return bm


# ---- lamiera: posizione di un punto dato in una vista --------------------------------------------------------
class Pelle:
    """Per appoggiare cose sulla lamiera: il punto della scocca che si vede da fianco, davanti, dietro o sopra."""
    def __init__(self, bm):
        self.t = BVHTree.FromBMesh(bm)

    def _colpo(self, o, d):
        h = self.t.ray_cast(Vector(o), Vector(d))[0]
        return tuple(h) if h else None

    def fianco(self, y, z, s=1):
        return self._colpo((s * 2, y, z), (-s, 0, 0))

    def fronte(self, x, z):
        return self._colpo((x, -3, z), (0, 1, 0))

    def dietro(self, x, z):
        return self._colpo((x, 3, z), (0, -1, 0))

    def sopra(self, x, y):
        return self._colpo((x, y, 3), (0, 0, -1))


def lungo(punti, passo=0.03, chiusa=False):
    """Infittisce una linea 2D."""
    P = [tuple(p) for p in punti]
    out = []
    for p, q in zip(P, P[1:] + (P[:1] if chiusa else [])):
        n = max(1, math.ceil(math.dist(p, q) / passo))
        out += [(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n) for i in range(n)]
    return out if chiusa else out + [P[-1]]


# ---- tagli -------------------------------------------------------------------------------------------------
def passaruota(bm):
    bm, vasche = kit.passaruota(bm, ARCHI, x_fuori=0.80)
    vasche.free()
    for f in kit.facce_passaruota(bm, ARCHI):
        f.material_index = 1
    for y, z, r, fondo in ARCHI:
        for f in bm.faces:
            if math.hypot(c(f).y - y, c(f).z - z) < r + 0.002 and (abs(f.normal.x) < 0.3 or abs(c(f).x) < fondo + 0.01):
                f.material_index = 1
    return bm


def labbri(bm, pelle):
    """Labbri dei passaruota: una fascia a parte che segue l'arco, sporge 2,4 cm sul bordo e sfuma nella fiancata.
    (Tagliare la scocca attorno all'arco e spostare i vertici lascia tagli incrociati: il bordo viene frastagliato.)"""
    out = bmesh.new()
    prof = ((-0.004, -0.030), (0.0, SPORGE - 0.004), (0.006, SPORGE), (0.020, SPORGE - 0.002), (0.036, SPORGE * 0.45), (LABBRO, 0.001), (LABBRO + 0.004, -0.006))
    for s in (1, -1):
        for a in (D["archi"]["ant"], D["archi"]["post"]):
            def riga(cy, cz, uy, uz):
                sez = []
                for d, su in prof:
                    y, z = cy + uy * (a["r"] + d), cz + uz * (a["r"] + d)
                    h = pelle.fianco(y, max(z, z_fondo(y) + 0.030), s)
                    sez.append(out.verts.new((s * (abs(h[0]) + su), y, z)))
                return sez
            giu = [0.0, 0.5, 1.0]
            basso = lambda y: z_fondo(y) + 0.004
            yd, yp = a["y"] + a["r"], a["y"] - a["r"]
            R_ = [riga(a["y"], basso(yd) + (a["z"] - basso(yd)) * k, 1, 0) for k in giu]
            R_ += [riga(a["y"], a["z"], math.cos(w), math.sin(w)) for w in np.linspace(0, math.pi, 21)[1:-1]]
            R_ += [riga(a["y"], a["z"] + (basso(yp) - a["z"]) * k, -1, 0) for k in giu]
            for p, q in zip(R_, R_[1:]):
                for k in range(len(prof) - 1):
                    out.faces.new((p[k], q[k], q[k + 1], p[k + 1]) if s > 0 else (p[k + 1], q[k + 1], q[k], p[k]))
            out.faces.new(R_[0])
            out.faces.new(list(reversed(R_[-1])))
    out.normal_update()
    if sum(f.normal.x * c(f).x for f in out.faces) < 0:
        for f in out.faces:
            f.normal_flip()
    bmesh.ops.triangulate(out, faces=[f for f in out.faces if len(f.verts) > 4])
    kit.uv_scatola(out, out.faces)
    return out


def finestre(off, bm):
    """Porta e deflettore (si aprono insieme), vetro dietro, parabrezza, lunotto."""
    alto = lambda f: c(f).z > 0.84 and abs(f.normal.z) < 0.85
    V = D["vetri_fianco"]
    simm = lambda P: [(x, z) for x, z in P]
    prove = [("Windshield", simm(D.vetro("parabrezza")), "fronte", 1, lambda f: -0.72 < c(f).y < -0.24 and c(f).z > 0.84 and f.normal.y < -0.2),
             ("Glass_Rear", simm(D.vetro("lunotto")), "dietro", 1, lambda f: 0.94 < c(f).y < 1.42 and c(f).z > 0.84 and f.normal.y > 0.2)]
    for s, lt in ((1, "L"), (-1, "R")):
        n = "Glass_Driver" if s > 0 else "Glass_Passanger"
        prove += [(n, V["porta"], "fianco", s, alto), (n, V["deflettore"], "fianco", s, alto),
                  (f"Glass_Quarter_{lt}", D.vetro("quarto"), "fianco", s, alto)]
    kit.apri_vetri(off, bm, prove, convesso=True)


def scocca(off):
    bm = scafo()
    fasce = labbri(bm, Pelle(bm))
    bm = passaruota(bm)
    finestre(off, bm)
    k = R["incavo_targa"]
    kit.incavo_vista(bm, kit.riquadro(-k["x"], k["z"][0], k["x"], k["z"][1], k["r"]), "dietro", fondo=0.012, materiale=None,
                     scelta=lambda f: c(f).y > Y1 - 0.10 and f.normal.y > 0.5, bordo=0.004, locale=False, convesso=True)
    bm.normal_update()
    kit.scurisci_fondo(bm, lambda v: pianta(v.co.y) - abs(v.co.x), Y0 + 0.13, Y1 - 0.09, z_max=0.29)
    kit.alleggerisci(bm)
    bm.normal_update()
    # la lamiera vista da dentro; non nel baule davanti né nel vano motore
    nascosta = lambda f: all(v.co.y < -0.95 for v in f.verts) or all(v.co.y > 1.20 and v.co.z < 0.80 for v in f.verts)
    # archi stretti: la fiancata fra porta e ruota è una faccia sola coi vertici tutti attorno all'arco, e resterebbe senza
    kit.guscio_interno(off, bm, [(y, z, r - 0.100, f) for y, z, r, f in ARCHI], z_min=0.22, serve=lambda f: not nascosta(f))
    kit.uv_scatola(bm, [f for f in bm.faces if f.material_index == 0])
    kit.uv_punto(bm, [f for f in bm.faces if f.material_index == 1])
    return bm, fasce


# ---- linee e particolari appoggiati -------------------------------------------------------------------------
def linee(bm, pelle):
    """Fessure e disegni scuri stesi sulla lamiera, senza tagliarla: porte, cofani, feritoie, prese d'aria."""
    out = bmesh.new()

    def filo(P, largo=0.006, passo=0.05, chiusa=False, su=0.0015):
        P = [p for p in P if p]
        if len(P) > 1:
            kit.unisci(out, kit.linea_3d(bm, P, largo, su, chiusa, passo))
    dentro = kit.allarga(F["porta"], -0.007)
    for s in (1, -1):
        filo([pelle.fianco(y, z, s) for y, z in lungo(dentro, 0.034, True)], passo=0.034, chiusa=True)
        # cofano: scende dalla mezzeria sul parafango fino alla nervatura, poi in avanti fino al faro
        giro = [(-0.735, 0.0), (-0.732, 0.20), (-0.722, 0.36), (-0.705, 0.48), (-0.680, 0.565)]
        P = [pelle.sopra(s * x, y) for y, x in lungo(giro)]
        P += [pelle.fianco(y, z, s) for y, z in lungo([(-0.672, 0.808), (-0.692, 0.752), (-0.726, 0.682), (-0.745, 0.676)], 0.02)]
        filo(P)
        filo([pelle.fianco(y, z_nerv(y) + 0.004, s) for y in np.linspace(-0.745, -1.31, 20)] +
             [pelle.fronte(s * x, float(np.interp(x, (0.40, 0.575), (0.697, 0.690)))) for x in (0.575, 0.56, 0.54, 0.50, 0.46, 0.42, 0.38, 0.33, 0.25, 0.17, 0.08, 0.0)], passo=0.03, su=0.003)
        m = M["riga_bassa"]
        filo([pelle.fronte(s * x, m["z"]) for x in np.linspace(0.0, m["x"] - 0.02, 14)], 0.004)
        m = M["riga_alta"]
        filo([pelle.fronte(s * x, m["z"]) for x in np.linspace(0.0, m["x"], 8)], 0.003)
        # cofano motore
        k = R["cofano"]
        filo([pelle.dietro(s * x, k["z_alto"] - 0.012 * (x / k["x"][0]) ** 2) for x in np.linspace(0, k["x"][0], 10)] +
             [pelle.dietro(s * (k["x"][0] + (k["x"][1] - k["x"][0]) * t), k["z_alto"] - 0.012 + (k["z_basso"] - k["z_alto"] + 0.012) * t)
              for t in np.linspace(0.04, 1, 40)], passo=0.02, su=0.003)
        for x0, x1, n in R["feritoie"]["x"]:
            for x in np.linspace(x0, x1, n):
                za, zb = R["feritoie"]["z"]
                filo([pelle.dietro(s * x, z) for z in np.linspace(za, zb, 3)], 0.0065, 0.2)
        # presa d'aria sul montante dietro: cornice e quattro lamelle
        P = F["presa"]
        filo([pelle.fianco(y, z, s) for y, z in lungo(P, 0.05, True)], 0.009, chiusa=True)
        for t in (0.2, 0.4, 0.6, 0.8):
            a = [P[0][i] + (P[3][i] - P[0][i]) * t for i in (0, 1)]
            b = [P[1][i] + (P[2][i] - P[1][i]) * t for i in (0, 1)]
            filo([pelle.fianco(y, z, s) for y, z in lungo([a, b], 0.05)], 0.007)
        m = F["maniglia"]
        r = kit.decalco(bm, kit.riquadro(m["y"][0], m["z"][0], m["y"][1], m["z"][1], 0.008), "fianco", s, scostamento=0.004, anelli=1)
        if r:
            kit.unisci(out, r[0])
    t = F["tappo"]
    filo([pelle.fianco(y, z) for y, z in kit.cerchio(t["y"], t["z"], t["r"], 16)], 0.006, chiusa=True)
    kit.uv_punto(out, out.faces)
    # in tinta: gronda, dal piede del montante alla coda
    tinta = bmesh.new()
    for s in (1, -1):
        P = []
        for y in list(np.linspace(-0.55, -0.27, 8)) + list(np.linspace(-0.20, 0.86, 10)) + list(np.linspace(0.90, 1.38, 12)):
            z = z_gronda(float(y)) - 0.004
            P.append((s * tx(z), float(y), z))
        kit.unisci(tinta, kit.linea_3d(bm, P, 0.013, 0.008, False, 0.10))
    kit.uv_scatola(tinta, tinta.faces)
    kit.unisci(tinta, out, 1)
    o = off_[0].oggetto("Body_Seams", tinta, off_[0].m("corpo"), off_[0].m("fessura"))
    kit.liscia(o, 40)


off_ = [None]


def luci_e_targhe(off, bm, pelle):
    luci = {k: bmesh.new() for k in ("Headlights", "Taillights", "Numberplate_Rear", "Numberplate_Front")}
    neri = bmesh.new()
    fa, fr = M["faro"], M["freccia"]
    for s in (1, -1):
        gira = lambda P: P if s > 0 else kit.specchia_u(P)
        r = kit.decalco(bm, gira(lungo(fa["cornice"], 0.025, True)), "fronte", scostamento=0.005, anelli=3)
        if r:
            kit.unisci(neri, r[0])
        if not kit.luce(luci["Headlights"], bm, gira(lungo(fa["vetro"], 0.03, True)), "fronte", kit.rett_luce("faro_rettangolare"), scostamento=0.013, anelli=3):
            print("[bis] faro fuori dalla lamiera")
        kit.luce(luci["Headlights"], bm, gira(kit.riquadro(fr["x"][0], fr["z"][0], fr["x"][1], fr["z"][1], 0.008)), "fronte",
                 kit.rett_luce("freccia_arancio"), scostamento=0.012, anelli=2)
        f = F["freccia"]
        kit.luce(luci["Headlights"], bm, kit.riquadro(f["y"] - 0.026, f["z"] - 0.012, f["y"] + 0.026, f["z"] + 0.012, 0.008), "fianco",
                 kit.rett_luce("freccia_ambra"), s, scostamento=0.009)
        fn = R["fanale"]                     # nastro: dritto sulla coda, poi attorno all'angolo fino al fianco
        P = [pelle.dietro(s * x, 0.56) for x in np.linspace(fn["x"], 0.575, 7)] + [pelle.fianco(y, 0.56, s) for y in (1.468, 1.45, fn["y_lato"])]
        P = [p for p in P if p]
        raggi = []
        for p, q, o in zip([P[0]] + P, P, P[1:] + P[-1:]):
            t = Vector((o[0] - p[0], o[1] - p[1], 0)).normalized()
            n = Vector((-t.y, t.x, 0))
            n = n if n.x * s + n.y > 0 else -n
            raggi.append(((q[0] + n.x * 0.15, q[1] + n.y * 0.15), (-n.x, -n.y)))
        if not kit.luce_avvolta(luci["Taillights"], bm, raggi, fn["z"][0], fn["z"][1], kit.rett_luce("fanale_quadro"), sporge=0.012):
            print("[bis] fanale fuori dalla lamiera")
    t = R["targa"]
    r = kit.decalco(bm, kit.riquadro(t["x"][0], t["z"][0], t["x"][1], t["z"][1]), "dietro", scostamento=0.004, anelli=1)
    kit.unisci(luci["Numberplate_Rear"], r[0])
    t = M["targa"]
    b = bmesh.new()
    kit.scatola(b, t["x"][0], t["x"][1], t["y"] - 0.008, t["y"], t["z"][0], t["z"][1])
    kit.unisci(luci["Numberplate_Front"], b)
    for k, b in luci.items():
        off.oggetto(k, b, off.m("targa" if "plate" in k else "luci"))
    return neri


def accessori(off, bm, pelle, neri):
    """Cromo: leve delle maniglie, serratura del cofano motore, specchietto. Nero: tergicristalli, cornici dei fari."""
    out = bmesh.new()
    m = F["maniglia"]
    for s in (1, -1):
        w = abs(pelle.fianco(sum(m["y"]) / 2, sum(m["z"]) / 2, s)[0])
        kit.scatola(out, *sorted((s * (w - 0.01), s * (w + 0.017))), m["y"][0] + 0.032, m["y"][1] - 0.022, m["z"][0] + 0.012, m["z"][1] - 0.012, smusso=0.004)
    k = R["serratura"]
    p, q = pelle.dietro(0, k["z"][0]), pelle.dietro(0, k["z"][1])
    kit.prisma(out, [(p[1] - 0.01, p[2]), (p[1] + 0.012, p[2]), (q[1] + 0.012, q[2]), (q[1] - 0.01, q[2])], 0, -k["x"], k["x"])
    w = abs(pelle.fianco(-0.47, 0.835)[0])
    kit.tubo(out, (w - 0.01, -0.47, 0.838), (w + 0.055, -0.475, 0.895), 0.006, seg=6)
    testa = kit.scatola(out, w + 0.025, w + 0.120, -0.495, -0.465, 0.888, 0.955, smusso=0.012)
    out.normal_update()
    nere = [f for f in testa if f.is_valid and f.normal.y > 0.9]
    for xa, za, xb, zb in ((0.34, 0.885, -0.10, 0.935), (-0.05, 0.880, -0.45, 0.922)):       # tergicristalli
        P = []
        for t in np.linspace(0, 1, 6):
            h = pelle.fronte(xa + (xb - xa) * t, za + (zb - za) * t)
            if h is None or h[1] > -0.5:
                h = (xa + (xb - xa) * t, -0.655 + 0.16 * (xa + (xb - xa) * t) ** 2 + (za + (zb - za) * t - 0.915) * 0.92, za + (zb - za) * t)
            P.append(Vector(h) + Vector((0, -0.012, 0.008)))
        for a, b in zip(P, P[1:]):
            nere += kit.tubo(out, a, b, 0.006, seg=4) or []
    for f in nere:
        if f.is_valid:
            f.material_index = 1
    kit.unisci(out, neri, 1)
    kit.uv_scatola(out, [f for f in out.faces if f.material_index == 0])
    kit.uv_punto(out, [f for f in out.faces if f.material_index == 1])
    kit.liscia(off.oggetto("Body_Mirrors", out, off.m("cromo"), off.m("fessura")), 40)


def paraurti(off):
    """Lame cromate che girano sugli angoli, con il filetto di gomma nera."""
    for nome, P, piano, davanti in (("Bumper_Front", M["paraurti"], M, True), ("Bumper_Rear", R["paraurti"], R, False)):
        (y0, y1), (za, zb), (ga, gb), X = P["y"], P["z"], P["gomma"], P["x"]
        s = 1 if davanti else -1
        punta, fine = (y0, y1) if davanti else (y1, y0)
        # pianta: quasi dritta al centro, poi angolo tondo e fianco
        pianta_ = [(0.0, punta), (0.20, punta + s * 0.006), (0.38, punta + s * 0.024), (0.50, punta + s * 0.050), (0.565, punta + s * 0.080),
                   (X - 0.012, punta + s * 0.118), (X, fine)]
        bm = bmesh.new()
        lat = pianta_ + []
        giro = [(-x, y) for x, y in reversed(lat[1:])] + lat
        prof = [(0.030, za + 0.006), (0.004, za), (0.0, za + 0.010), (0.0, ga), (-0.005, ga), (-0.005, gb), (0.0, gb), (0.0, zb - 0.010), (0.004, zb), (0.030, zb - 0.004)]
        P2 = [Vector((x, y)) for x, y in giro]
        righe_ = []
        for i, p in enumerate(P2):
            t = (P2[min(i + 1, len(P2) - 1)] - P2[max(i - 1, 0)]).normalized()
            n = Vector((t.y, -t.x)) * s                        # verso fuori
            righe_.append([bm.verts.new((p.x - n.x * d, p.y - n.y * d, z)) for d, z in prof])
        for a, b in zip(righe_, righe_[1:]):
            for k in range(len(prof)):
                f = bm.faces.new((a[k], b[k], b[(k + 1) % len(prof)], a[(k + 1) % len(prof)]))
                if k == 4:
                    f.material_index = 1
        for r in (righe_[0], righe_[-1]):
            bm.faces.new(r)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
        kit.uv_scatola(bm, [f for f in bm.faces if f.material_index == 0])
        kit.uv_punto(bm, [f for f in bm.faces if f.material_index == 1])
        kit.liscia(off.oggetto(nome, bm, off.m("cromo"), off.m("fessura")), 45)


def interni(off):
    """Due sedili, panchetta, plancia, volante a sinistra, leva, cappelliera sul motore, pavimento."""
    bm = bmesh.new()
    for s in (1, -1):
        xs = sorted((s * 0.05, s * 0.49))
        kit.prisma(bm, [(-0.27, 0.24), (0.14, 0.22), (0.17, 0.38), (-0.10, 0.45), (-0.28, 0.44)], 0, *xs)
        kit.prisma(bm, [(0.10, 0.38), (0.20, 0.36), (0.36, 0.84), (0.29, 0.86)], 0, *xs)
    kit.prisma(bm, [(0.44, 0.22), (0.86, 0.22), (0.86, 0.42), (0.44, 0.44)], 0, -0.40, 0.40)
    kit.prisma(bm, [(0.82, 0.40), (0.92, 0.40), (0.99, 0.83), (0.90, 0.85)], 0, -0.52, 0.52)
    kit.prisma(bm, [(-0.66, 0.60), (-0.50, 0.60), (-0.47, 0.78), (-0.50, 0.81), (-0.66, 0.84)], 0, -0.54, 0.54)
    kit.scatola(bm, -0.50, 0.50, 0.92, 1.20, 0.80, 0.83)
    kit.scatola(bm, -0.53, 0.53, -0.70, -0.66, 0.21, 0.800)              # paratia verso il baule
    kit.scatola(bm, -0.06, 0.06, -0.60, 0.44, 0.205, 0.28, smusso=0.02)
    kit.scatola(bm, -0.58, 0.58, -0.62, 0.60, 0.205, 0.217)
    kit.scatola(bm, -0.38, 0.38, 0.60, 0.94, 0.205, 0.217)
    kit.tubo(bm, (0, -0.16, 0.27), (0, -0.09, 0.50), 0.010, seg=6)
    o, n = Vector((0.27, -0.33, 0.80)), Vector((0, 0.88, 0.47)).normalized()
    u = Vector((1, 0, 0))
    w = n.cross(u).normalized()
    giro = [o + (u * math.cos(t) + w * math.sin(t)) * 0.185 for t in np.linspace(0, 2 * math.pi, 15)]
    for p, q in zip(giro, giro[1:]):
        kit.tubo(bm, p, q, 0.011, seg=5)
    for t in (0.0, math.pi):
        kit.tubo(bm, o, o + (u * math.cos(t) + w * math.sin(t)) * 0.185, 0.009, seg=4)
    kit.tubo(bm, o, o - n * 0.24, 0.022, seg=6)
    bm.normal_update()
    kit.uv_interni(bm, bm.faces)
    off.oggetto("Interior", bm, off.m("interni"))


def ruote(off):
    r = D["ruote"]
    ca, cp = r["carreggiata"]
    for nome, k, x in (("Wheel_FL", "ant", ca / 2), ("Wheel_FR", "ant", -ca / 2), ("Wheel_RL", "post", cp / 2), ("Wheel_RR", "post", -cp / 2)):
        off.ruota(nome, (x, r[k]["y"], r[k]["z"]), r[k]["r"], r["larga"], cerchio=CERCHIO, fuori=1 if x > 0 else -1)


def main():
    off = off_[0] = kit.Officina("fiet_bis")
    bm, fasce = scocca(off)
    pelle = Pelle(bm)
    linee(bm, pelle)
    neri = luci_e_targhe(off, bm, pelle)
    accessori(off, bm, pelle, neri)
    kit.unisci(bm, fasce)
    kit.liscia(off.oggetto("Body", bm, off.m("corpo"), off.m("fessura")), 32, pesata=True)
    paraurti(off)
    interni(off)
    ruote(off)
    r = D["ruote"]
    kit.sottoscocca(off, Y0 + 0.20, Y1 - 0.12, lambda y: pianta(y) - 0.10, lambda y: z_fondo(y) - 0.006,
                    [(r["ant"]["y"], r["ant"]["z"], r["carreggiata"][0]), (r["post"]["y"], r["post"]["z"], r["carreggiata"][1])],
                    motore="dietro", trazione="dietro", scarico=1, luce=0.145)
    off.consegna()


if __name__ == "__main__":
    main()
