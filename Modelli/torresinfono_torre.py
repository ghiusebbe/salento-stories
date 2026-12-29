"""
Torre Sinfono / Sinfonò (Alliste, località Posto Rosso, XVI sec.):
conserva oggi il massiccio basamento troncoconico in pietrame calcareo chiaro-rosato con
malta terrosa, coronato in cima dal cordone torico grigio-chiaro continuo; su un lato scende
una fitta colata d'edera verde scuro, e davanti corre un basso muro di cinta intonacato
bianco con palmette nane e cespugli mediterranei.

    blender -b Modelli/torresinfono_torre.blend --python Modelli/torresinfono_torre.py [-- bozza]
    blender -b Modelli/torresinfono_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti (4 foto reali, tenute solo fuori dal repo):
  - Wikimedia Commons: 45A - Torre Sinfono.jpg, 45B - Torre Sinfono.jpg (CC BY-SA 4.0)
  - torricostieredelsalento.com/torre-sinfono/ (25388459.jpg)
  - salentome.com/it/blog/luoghi-e-attrazioni/torre-sinfono-sentinella-storica-a-capilungo
Fonti e stime: Tools/sorgenti/torresinfono_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torresinfono_torre"
m = tc.materiali("tsin_", {
    "PO": (0.79, 0.68, 0.56),       # pietrame calcareo caldo ocra-rosato (foto 45A/45B/salentome)
    "PE": (0.74, 0.62, 0.50),       # malta terrosa calda
    "PI": (0.85, 0.78, 0.67),       # pietre calcaree chiare soleggiate in rilievo
    "PN": (0.68, 0.57, 0.45),       # tono ocra più scuro
    "PC": (0.72, 0.61, 0.49),
    "PR": (0.76, 0.64, 0.52),
    "MO": (0.68, 0.65, 0.59),       # cordone torico grigio-beige eroso in cima
    "SC": (0.70, 0.61, 0.51),
    "CI": (0.80, 0.75, 0.67),
    "SL": (0.63, 0.59, 0.52),       # terrazzo superiore
    "LA": (0.62, 0.57, 0.50),
    "SE": (0.75, 0.70, 0.62),
    "BU": (0.16, 0.13, 0.11),
    "LE": (0.34, 0.24, 0.16),       # tronchetti palmette nane
    "FE": (0.30, 0.30, 0.31),
    "VI": (0.14, 0.25, 0.09),       # edera e siepe verde scuro
    "VF": (0.25, 0.40, 0.15),       # foglie brillanti / palmette
    "RO": (0.78, 0.75, 0.69),
    "CE": (0.68, 0.65, 0.59),
    "BI": (0.87, 0.85, 0.80),       # muretto di cinta intonacato bianco-crema
    "SD": (0.60, 0.53, 0.44),
    "CO": (0.76, 0.71, 0.63),
    "VE": (0.33, 0.42, 0.17),
    "GH": (0.72, 0.68, 0.61),
    "TE": (0.62, 0.47, 0.33),
    "RS": (0.48, 0.43, 0.16),
    "RF": (0.75, 0.66, 0.18),
})

R_BASE = 5.65
R_TOP = 4.65
Z_COR = 4.60
Z_TOR_TOP = 5.02
N_SEG = 72


def p_cyl(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def r_scarpa(z):
    t = max(0.0, min(1.0, z / Z_COR))
    return R_BASE + (R_TOP - R_BASE) * t


def add_quad_ring(mat, a0, a1, r_e0, r_e1, r_i0, r_i1, z0, z1, top=False, bot=False, side0=False, side1=False):
    v = [
        kit.P(*p_cyl(a0, r_e0, z0)), kit.P(*p_cyl(a1, r_e0, z0)),
        kit.P(*p_cyl(a1, r_e1, z1)), kit.P(*p_cyl(a0, r_e1, z1)),
        kit.P(*p_cyl(a0, r_i0, z0)), kit.P(*p_cyl(a1, r_i0, z0)),
        kit.P(*p_cyl(a1, r_i1, z1)), kit.P(*p_cyl(a0, r_i1, z1)),
    ]
    faces = [[0, 1, 2, 3], [5, 4, 7, 6]]
    if top:
        faces.append([3, 2, 6, 7])
    if bot:
        faces.append([4, 5, 1, 0])
    if side0:
        faces.append([4, 0, 3, 7])
    if side1:
        faces.append([1, 5, 6, 2])
    kit.add(mat, v, faces)


def add_palmetta(cx, cd, z0, h_tr, caso):
    """Piccola palma a ventaglio (Chamaerops humilis) tipica davanti a Torre Sinfono (foto 45A/tcs)."""
    n_t = 6
    rt = 0.14
    vb = [kit.P(cx + rt * math.cos(2 * math.pi * k / n_t), z0, cd + rt * math.sin(2 * math.pi * k / n_t)) for k in range(n_t)]
    vt = [kit.P(cx + rt * 0.85 * math.cos(2 * math.pi * k / n_t), z0 + h_tr, cd + rt * 0.85 * math.sin(2 * math.pi * k / n_t)) for k in range(n_t)]
    for k in range(n_t):
        kn = (k + 1) % n_t
        kit.add(m.LE, [vb[k], vb[kn], vt[kn], vt[k]], [[0, 1, 2, 3]])
    top = (cx, z0 + h_tr, cd)
    for f in range(11):
        ang = f * (360.0 / 11.0) + caso.uniform(-11.0, 11.0)
        rad = math.radians(ang)
        elev = math.radians(caso.uniform(8.0, 56.0))
        L = caso.uniform(0.95, 1.48)
        w = 0.25
        tx = cx + L * math.cos(elev) * math.cos(rad)
        tz = z0 + h_tr + L * math.sin(elev)
        td = cd + L * math.cos(elev) * math.sin(rad)
        px, pd = -math.sin(rad) * w, math.cos(rad) * w
        mx = cx + L * 0.52 * math.cos(elev) * math.cos(rad)
        mz = z0 + h_tr + L * 0.52 * math.sin(elev) + 0.09
        md = cd + L * 0.52 * math.cos(elev) * math.sin(rad)
        mat = m.VF if f % 2 == 0 else m.VI
        v = [kit.P(*top), kit.P(mx + px, mz, md + pd), kit.P(tx, tz, td), kit.P(mx - px, mz, md - pd)]
        kit.add(mat, v, [[0, 1, 2, 3]])


def costruisci_torre():
    caso = random.Random(1568)

    # 1. Basamento troncoconico solido in pietrame chiaro-rosato (z = -0.35 .. Z_COR)
    n_liv = 7
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        for j in range(n_liv):
            za = -0.35 + (Z_COR + 0.35) * j / n_liv
            zb = -0.35 + (Z_COR + 0.35) * (j + 1) / n_liv
            ra, rb = r_scarpa(za), r_scarpa(zb)
            mat = m.PO if caso.random() < 0.72 else m.PE
            add_quad_ring(mat, a0, a1, ra, rb, ra - 1.35, rb - 1.35, za, zb,
                          top=(j == n_liv - 1), bot=(j == 0))

    # 2. Pietre calcaree irregolari e rastremate appena in rilievo (niente quadratini netti)
    for i in range(N_SEG):
        am = 360.0 * (i + 0.5) / N_SEG
        for j in range(8):
            if caso.random() < 0.34:
                continue
            za = 0.30 + j * 0.50 + caso.uniform(-0.08, 0.08)
            zb = za + caso.uniform(0.20, 0.36)
            if zb > Z_COR - 0.14:
                continue
            ra, rb = r_scarpa(za), r_scarpa(zb)
            sp = caso.uniform(0.03, 0.08)
            da = caso.uniform(1.2, 2.3)
            sk = caso.uniform(-0.18, 0.18)
            v = [
                kit.P(*p_cyl(am - da, ra - 0.05, za)), kit.P(*p_cyl(am + da, ra - 0.05, za)),
                kit.P(*p_cyl(am + da, rb - 0.05, zb)), kit.P(*p_cyl(am - da, rb - 0.05, zb)),
                kit.P(*p_cyl(am - da * 0.85 + sk, ra + sp, za + 0.02)), kit.P(*p_cyl(am + da * 0.85 + sk, ra + sp, za + 0.02)),
                kit.P(*p_cyl(am + da * 0.82 - sk, rb + sp, zb - 0.02)), kit.P(*p_cyl(am - da * 0.82 - sk, rb + sp, zb - 0.02)),
            ]
            faces = [[4, 5, 6, 7], [1, 0, 3, 2], [0, 4, 7, 3], [5, 1, 2, 6], [3, 7, 6, 2], [0, 1, 5, 4]]
            rc = caso.random()
            mat = m.PI if rc < 0.45 else (m.PO if rc < 0.80 else m.PN)
            kit.add(mat, v, faces)

    # 3. Cordone torico continuo grigio-beige a coronamento della cima (z = Z_COR .. Z_TOR_TOP)
    n_tor = 8
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        for j in range(n_tor):
            t0 = math.pi * j / n_tor
            t1 = math.pi * (j + 1) / n_tor
            za = Z_COR + (Z_TOR_TOP - Z_COR) * (j / n_tor)
            zb = Z_COR + (Z_TOR_TOP - Z_COR) * ((j + 1) / n_tor)
            ra = R_TOP + 0.28 * math.sin(t0)
            rb = R_TOP + 0.28 * math.sin(t1)
            add_quad_ring(m.MO, a0, a1, ra, rb, R_TOP - 0.55, R_TOP - 0.55, za, zb,
                          top=(j == n_tor - 1), bot=(j == 0))

    # 4. Terrazzo superiore piatto leggermente incassato
    z_ter = Z_COR + 0.25
    r_int = R_TOP - 0.45
    vc = kit.P(0.0, z_ter, 0.0)
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        kit.add(m.SL, [vc, kit.P(*p_cyl(a1, r_int, z_ter)), kit.P(*p_cyl(a0, r_int, z_ter))], [[0, 1, 2]])

    # 5. Colata fitta e continua di edera verde scuro (foto 45A/45B: ~184°..240°)
    for i in range(44):
        t = (i + caso.uniform(0.0, 1.0)) / 44.0
        ang = 184.0 + t * 56.0 + caso.uniform(-2.5, 2.5)
        # Colata continua dall'alto fino in basso, più bassa nella fascia centrale
        z_min = 0.85 + 1.55 * ((t - 0.50) / 0.50) ** 2
        z = caso.uniform(z_min, 5.02)
        rr = (r_scarpa(z) if z <= Z_COR else R_TOP + 0.14) + 0.04
        cx, cd = rr * math.cos(math.radians(ang)), rr * math.sin(math.radians(ang))
        tc.cespo(m, cx, cd, caso.uniform(0.58, 0.96), caso.uniform(0.56, 0.92), 2700 + i,
                 foglie=38, z0=z - 0.34, scuro=m.VI, chiaro=m.VF)

    # 6. Muretto di cinta intonacato bianco-crema davanti al lato strada (-Y, foto 45B/tcs)
    kit.box(m.BI, -6.8, 6.8, -0.25, 1.08, -7.45, -7.08)
    kit.box(m.PI, -6.85, 6.85, 1.08, 1.18, -7.50, -7.03)
    kit.box(m.BI, -6.8, -6.45, -0.25, 1.08, -7.08, -3.8)
    kit.box(m.BI, 6.45, 6.8, -0.25, 1.08, -7.08, -3.8)

    # 7. Siepe continua e palme di altezze varie (palmette basse + 2 palme alte come in foto salentome)
    for px, pd, h_tr in (
        (-5.1, -6.15, 1.05),
        (-3.2, -5.95, 1.65),
        (-0.8, -6.20, 0.95),
        (1.6, -5.90, 1.85),
        (3.8, -6.10, 1.20),
        (5.4, -5.75, 3.35),
        (-5.6, -5.45, 3.85),
    ):
        add_palmetta(px, pd, 0.0, h_tr, caso)
    for i in range(10):
        cx = -5.6 + i * (11.2 / 9.0) + caso.uniform(-0.18, 0.18)
        tc.cespo(m, cx, -6.05 + caso.uniform(-0.12, 0.12), caso.uniform(0.75, 1.02), caso.uniform(0.72, 0.96), 2800 + i,
                 foglie=44, z0=0.40, scuro=m.VI, chiaro=m.VF)


def costruisci():
    costruisci_torre()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.MO, m.SL, m.BI))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-16, 0, 16) for y in (-16, 0, 16) if (x or y)] + [(0, 0, 10)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    img = scultura.pietre_texture("torresinfono_", 1568, {
        m.PO: rumore(0.11, 0.022), m.PE: rumore(0.11, 0.022), m.PI: rumore(0.08, 0.015),
        m.PN: rumore(0.12, 0.022), m.PC: rumore(0.09, 0.016), m.PR: rumore(0.09, 0.016),
        m.MO: rumore(0.08, 0.015), m.SC: rumore(0.09, 0.016), m.CI: rumore(0.06, 0.01),
        m.SL: rumore(0.08, 0.015), m.LA: rumore(0.12, 0.02), m.SE: rumore(0.08, 0.014),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.12, 0.01), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.14, 0.025),
        m.CE: rumore(0.09, 0.014), m.BI: rumore(0.05, 0.008), m.SD: rumore(0.15, 0.02),
        m.CO: rumore(0.08, 0.015), m.VE: rumore(0.17, 0.025), m.GH: rumore(0.15, 0.02),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
