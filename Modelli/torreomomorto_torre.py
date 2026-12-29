"""
Torre dell'Omomorto / dell'Uomo Morto (Santa Maria di Leuca, Castrignano del Capo, XVI sec.):
massiccia torre circolare in conci di carparo con basamento troncoconico a scarpa, cordone
torico continuo e tamburo superiore cilindrico coronato da parapetto con merlature e brecce.

    blender -b Modelli/torreomomorto_torre.blend --python Modelli/torreomomorto_torre.py [-- bozza]
    blender -b Modelli/torreomomorto_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti: foto 36A, 36B, L07_907 e Torre_delluomo_morto (Wikimedia Commons) e Wikipedia.
Fonti e stime: Tools/sorgenti/torreomomorto_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torreomomorto_torre"
m = tc.materiali("tomo_", {
    "PO": (0.66, 0.58, 0.46),       # carparo basso caldo e omogeneo (foto 36A/L07_907)
    "PE": (0.63, 0.55, 0.44),       # variante vicina (entro ~4%, niente scacchiera)
    "PI": (0.74, 0.65, 0.51),       # conci dorati di cornice / stipiti
    "PN": (0.60, 0.52, 0.41),       # variante appena più scura
    "PC": (0.64, 0.56, 0.44),
    "PR": (0.72, 0.62, 0.48),       # carparo dorato-ocra caldo
    "MO": (0.68, 0.60, 0.48),       # cordone torico
    "SC": (0.68, 0.59, 0.46),
    "CI": (0.76, 0.68, 0.53),       # tamburo superiore più caldo/dorato (come foto 36A)
    "SL": (0.68, 0.62, 0.53),
    "LA": (0.58, 0.50, 0.40),
    "SE": (0.70, 0.63, 0.52),
    "BU": (0.17, 0.13, 0.10),       # interno aperture leggibile (non nero puro)
    "LE": (0.28, 0.19, 0.13),
    "FE": (0.30, 0.30, 0.31),
    "VI": (0.18, 0.26, 0.10),       # macchia mediterranea scura
    "VF": (0.31, 0.42, 0.15),       # foglie verdi
    "RO": (0.77, 0.74, 0.67),       # rocce calcaree chiare
    "CE": (0.66, 0.63, 0.56),
    "BI": (0.81, 0.78, 0.71),
    "SD": (0.58, 0.50, 0.39),
    "CO": (0.66, 0.58, 0.47),
    "VE": (0.36, 0.44, 0.18),       # erba del promontorio di Leuca
    "GH": (0.68, 0.60, 0.46),
    "TE": (0.62, 0.47, 0.33),
    "RS": (0.52, 0.46, 0.15),
    "RF": (0.78, 0.69, 0.18),
})

R_BASE = 7.35
R_COR = 6.20
Z_COR = 4.95
Z_TOR_TOP = 5.38
R_UP = 6.15
SP_LOW = 1.55
SP_UP = 1.20
Z_TOP = 8.65
N_SEG = 72


def p_cyl(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def quota_mound(x, d):
    """Piccola collina erbosa continua sotto la torre che sfuma dolcemente sotto zero."""
    r = math.hypot(x, d)
    h = 0.85 * math.exp(-((r / 9.8) ** 2) * 1.15)
    fade = max(0.0, min(1.0, (12.0 - r) / 2.6))
    fade = fade * fade * (3.0 - 2.0 * fade)
    return h * fade - 0.18 * (1.0 - fade)


def z_parapet(deg):
    """Altezza superiore del parapetto cilindrico: integro con due merlature lato mare e breccia a V sul retro."""
    d = deg % 360.0
    # Lato mare (~270°, -Y in coordinate locali): due intagli/cannoniere (foto L07_907)
    if 246.0 <= d <= 261.0 or 281.0 <= d <= 296.0:
        return Z_TOP - 0.72
    # Breccia a V sul lato nord/terra (~132°..168°, foto 36B)
    if 132.0 <= d <= 168.0:
        t = abs(d - 150.0) / 18.0
        return 6.65 + int(t * 5.0) * 0.40
    # Piccola tacca/crollo secondario (~205°..222°)
    if 205.0 <= d <= 222.0:
        return Z_TOP - 0.58
    return Z_TOP + 0.04 * math.sin(d * 0.35)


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


def r_scarpa(z):
    t = max(0.0, min(1.0, z / Z_COR))
    return R_BASE + (R_COR - R_BASE) * t


def add_apertura(deg_c, d_ang, z0, z1, r_fn, frame_mat, recess_mat=None):
    """Foro scuro visibile davanti al filo del muro inclinato, incorniciato da stipiti e architrave aggettanti."""
    a0, a1 = deg_c - d_ang, deg_c + d_ang
    r0 = r_fn(z0)
    r1 = r_fn(z1)
    rm = recess_mat or m.BU
    # Fondo scuro appena davanti alla parete (0.04 m) per evitare che venga coperto dal muro pieno
    add_quad_ring(rm, a0, a1, r0 + 0.04, r1 + 0.04, r0 - 0.12, r1 - 0.12, z0, z1, top=True, bot=True, side0=True, side1=True)
    # Stipiti laterali e architrave più sporgenti (+0.16 m) per dare vera profondità
    st = 1.4
    for sa0, sa1 in ((a0 - st, a0 + 0.2), (a1 - 0.2, a1 + st)):
        add_quad_ring(frame_mat, sa0, sa1, r0 + 0.16, r1 + 0.16, r0 - 0.15, r1 - 0.15, z0, z1, top=True, bot=True, side0=True, side1=True)
    r_arch = r_fn(z1 + 0.30)
    add_quad_ring(frame_mat, a0 - st, a1 + st, r1 + 0.17, r_arch + 0.17, r1 - 0.15, r_arch - 0.15, z1, z1 + 0.30, top=True, bot=True, side0=True, side1=True)


def costruisci_torre():
    caso = random.Random(1576)

    # 1. Collina erbosa continua sotto la torre
    nx, nd = 26, 26
    lim = 12.0
    verts = []
    for j in range(nd + 1):
        d = -lim + 2.0 * lim * j / nd
        for i in range(nx + 1):
            x = -lim + 2.0 * lim * i / nx
            verts.append(kit.P(x, quota_mound(x, d), d))
    for j in range(nd):
        for i in range(nx):
            a = j * (nx + 1) + i
            kit.add(m.VE, [verts[a], verts[a + 1], verts[a + nx + 2], verts[a + nx + 1]], [[0, 1, 2, 3]])

    # 2. Basamento troncoconico a scarpa (z = -0.35 .. Z_COR)
    n_liv = 7
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        am = (a0 + a1) * 0.5
        for j in range(n_liv):
            za = -0.35 + (Z_COR + 0.35) * j / n_liv
            zb = -0.35 + (Z_COR + 0.35) * (j + 1) / n_liv
            ra = r_scarpa(za)
            rb = r_scarpa(zb)
            in_porta = (263.0 <= am <= 277.0) and (0.2 <= zb <= 3.15)
            # Carparo basso omogeneo (niente scacchiera!), fascia in conci dorati intorno alla porta
            if 258.0 <= am <= 282.0 and za < 3.8:
                mat = m.PI if (j % 2 == 0) else m.PR
            else:
                mat = m.PO if caso.random() < 0.72 else m.PE
            if in_porta:
                add_quad_ring(m.BU, a0, a1, ra - 0.90, rb - 0.90, ra - SP_LOW, rb - SP_LOW, za, zb,
                              top=(j == n_liv - 1), bot=(j == 0))
            else:
                add_quad_ring(mat, a0, a1, ra, rb, ra - SP_LOW, rb - SP_LOW, za, zb,
                              top=(j == n_liv - 1), bot=(j == 0))

    # Cornice in conci dorati attorno al portale d'ingresso (270°, lato mare)
    for sa0, sa1 in ((260.0, 263.2), (276.8, 280.0)):
        add_quad_ring(m.PI, sa0, sa1, r_scarpa(0.3) + 0.08, r_scarpa(3.2) + 0.08,
                      r_scarpa(0.3) - 0.90, r_scarpa(3.2) - 0.90, 0.2, 3.2, top=True, bot=True, side0=True, side1=True)
    add_quad_ring(m.PI, 260.0, 280.0, r_scarpa(3.2) + 0.09, r_scarpa(3.65) + 0.09,
                  r_scarpa(3.2) - 0.90, r_scarpa(3.65) - 0.90, 3.2, 3.65, top=True, bot=True, side0=True, side1=True)

    # Altre aperture caratteristiche del basamento (foto 36A e 36B)
    add_apertura(38.0, 3.2, 2.95, 4.65, r_scarpa, m.PI)
    add_apertura(18.0, 5.8, 0.95, 1.95, r_scarpa, m.PO)
    add_apertura(142.0, 5.2, 0.80, 1.80, r_scarpa, m.PE)

    # 3. Cordone torico continuo (z = 4.95 .. 5.38)
    n_tor = 8
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        for j in range(n_tor):
            t0 = math.pi * j / n_tor
            t1 = math.pi * (j + 1) / n_tor
            za = Z_COR + (Z_TOR_TOP - Z_COR) * (j / n_tor)
            zb = Z_COR + (Z_TOR_TOP - Z_COR) * ((j + 1) / n_tor)
            ra = R_COR + 0.28 * math.sin(t0)
            rb = R_COR + 0.28 * math.sin(t1)
            add_quad_ring(m.MO, a0, a1, ra, rb, R_COR - 0.35, R_COR - 0.35, za, zb,
                          top=(j == n_tor - 1), bot=(j == 0))

    # 4. Tamburo superiore cilindrico in carparo dorato (z = Z_TOR_TOP .. z_parapet)
    n_liv_up = 5
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        am = (a0 + a1) * 0.5
        z_t = z_parapet(am)
        for j in range(n_liv_up):
            za = Z_TOR_TOP + (z_t - Z_TOR_TOP) * j / n_liv_up
            zb = Z_TOR_TOP + (z_t - Z_TOR_TOP) * (j + 1) / n_liv_up
            if 240.0 <= am <= 275.0 and za < 7.1:
                mat = m.PR if caso.random() < 0.72 else m.PO
            elif 125.0 <= am <= 185.0:
                mat = m.PO if caso.random() < 0.72 else m.PE
            else:
                mat = m.CI if caso.random() < 0.76 else m.PI
            add_quad_ring(mat, a0, a1, R_UP, R_UP, R_UP - SP_UP, R_UP - SP_UP, za, zb,
                          top=(j == n_liv_up - 1), bot=(j == 0), side0=True, side1=True)

    # Finestra superiore stretta (foto 36A, ~5°)
    add_apertura(5.0, 2.5, Z_TOR_TOP + 0.60, Z_TOR_TOP + 2.40, lambda _z: R_UP, m.CI)

    # 5. Terrazzo interno incassato (visibile dall'alto e attraverso le brecce)
    r_int = R_UP - SP_UP + 0.05
    z_ter = Z_TOR_TOP + 0.95
    vc = kit.P(0.0, z_ter, 0.0)
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        kit.add(m.SL, [vc, kit.P(*p_cyl(a1, r_int, z_ter)), kit.P(*p_cyl(a0, r_int, z_ter))], [[0, 1, 2]])

    # 6. Muretto a secco basso e resti esterni sul pendio (foto 36A e 36B)
    for i in range(11):
        ang = 10.0 + i * 3.6
        rad = math.radians(ang)
        rr = 8.65 + 0.15 * math.sin(i * 0.7)
        x, d = rr * math.cos(rad), rr * math.sin(rad)
        zb = max(-0.05, quota_mound(x, d) - 0.10)
        tc.masso(m.PO if i % 2 else m.PE, x, d, zb, 0.58, 1900 + i, alto=0.98, m=6)

    px, pd = -4.9, 7.2
    pz = max(0.0, quota_mound(px, pd) - 0.12)
    kit.box(m.PI, px - 0.58, px + 0.58, pz, pz + 1.60, pd - 0.34, pd + 0.34)
    dx, dd = -5.7, 8.8
    dz = max(0.0, quota_mound(dx, dd) - 0.06)
    nd_c, rd_c, zd_top = 16, 0.92, dz + 0.44
    vb = [kit.P(dx + rd_c * math.cos(2 * math.pi * k / nd_c), dz, dd + rd_c * math.sin(2 * math.pi * k / nd_c)) for k in range(nd_c)]
    vt = [kit.P(dx + rd_c * math.cos(2 * math.pi * k / nd_c), zd_top, dd + rd_c * math.sin(2 * math.pi * k / nd_c)) for k in range(nd_c)]
    vc_b, vc_t = kit.P(dx, dz, dd), kit.P(dx, zd_top, dd)
    for k in range(nd_c):
        kn = (k + 1) % nd_c
        kit.add(m.RO, [vb[k], vb[kn], vt[kn], vt[k]], [[0, 1, 2, 3]])
        kit.add(m.RO, [vc_t, vt[k], vt[kn]], [[0, 1, 2]])
        kit.add(m.RO, [vc_b, vb[kn], vb[k]], [[0, 1, 2]])

    # Rocce calcaree chiare e cespugli attorno alla base
    for i in range(10):
        ang = i * 36.0 + caso.uniform(-10.0, 10.0)
        rad = math.radians(ang)
        rr = 8.2 + caso.uniform(0.1, 2.0)
        rx, rd = rr * math.cos(rad), rr * math.sin(rad)
        rz = max(-0.08, quota_mound(rx, rd) - 0.12)
        tc.masso(m.RO if i % 3 else m.CE, rx, rd, rz, caso.uniform(0.58, 0.98), 2000 + i, alto=caso.uniform(0.32, 0.58), m=7)

    for i, (ang, rr, fior) in enumerate(((45, 7.9, False), (75, 7.8, True), (195, 8.0, False), (315, 8.1, False), (155, 8.5, True))):
        rad = math.radians(ang)
        cx, cd = rr * math.cos(rad), rr * math.sin(rad)
        cz = max(0.0, quota_mound(cx, cd) - 0.08)
        tc.cespo(m, cx, cd, 0.78, 0.58, 2100 + i, foglie=46, z0=cz, scuro=m.VI, chiaro=(m.RF if fior else m.VF))


def costruisci():
    costruisci_torre()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.PR, m.CI, m.MO, m.SL, m.VE))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-18, 0, 18) for y in (-18, 0, 18) if (x or y)] + [(0, 0, 12)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 6, 4, v, fuga, ms)
    img = scultura.pietre_texture("torreomomorto_", 1576, {
        m.PO: conci(0.07, 0.76, 0.07), m.PE: conci(0.08, 0.75, 0.08), m.PI: conci(0.055, 0.80, 0.05),
        m.PN: conci(0.075, 0.76, 0.08), m.PC: rumore(0.08, 0.015), m.PR: conci(0.065, 0.78, 0.06),
        m.MO: rumore(0.07, 0.012), m.SC: rumore(0.07, 0.012), m.CI: conci(0.055, 0.80, 0.05),
        m.SL: rumore(0.07, 0.01), m.LA: rumore(0.12, 0.02), m.SE: conci(0.08, 0.74, 0.07),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.14, 0.025),
        m.CE: rumore(0.09, 0.014), m.BI: rumore(0.05, 0.006), m.SD: rumore(0.15, 0.02),
        m.CO: rumore(0.08, 0.015), m.VE: rumore(0.17, 0.025), m.GH: rumore(0.15, 0.02),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
