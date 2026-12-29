"""
Torre Pali (Salve, 1563):
iconico rudere di torre circolare che sorge direttamente nel mare davanti alla spiaggia.
Il lato mare conserva il paramento a scarpa, il cordone torico continuo e la parte alta
col vano ad arco ribassato; il lato spiaggia è tranciato in diagonale e coperto di macchia
mediterranea. La base scende a z = -1.8 m così non galleggia mai sul fondale in Unity.

    blender -b Modelli/torrepali_torre.blend --python Modelli/torrepali_torre.py [-- bozza]
    blender -b Modelli/torrepali_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti (4 foto di diverse angolazioni, fuori dal repo):
  - Wikimedia Commons: Torre Pali 1054.jpg (Public domain)
  - torricostieredelsalento.com/torre-pali/: vista aerea lato mare (tcs_2), vista spiaggia (tcs_3), foto d'epoca (tcs_1).
Fonti e stime: Tools/sorgenti/torrepali_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torrepali_torre"
m = tc.materiali("tpal_", {
    "PO": (0.74, 0.67, 0.56),       # pietra calcarea calda chiara (foto tcs_2 / 1054)
    "PE": (0.69, 0.62, 0.51),       # tono appena più scuro
    "PI": (0.80, 0.75, 0.66),       # conci chiari di bordo / sommità
    "PN": (0.31, 0.29, 0.23),       # fascia basale scura bagnata dal mare (foto tcs_2/tcs_3)
    "PC": (0.66, 0.59, 0.49),
    "PR": (0.76, 0.68, 0.56),
    "MO": (0.72, 0.66, 0.56),       # cordone torico continuo lato mare
    "SC": (0.64, 0.58, 0.48),       # nucleo interno spezzato
    "CI": (0.78, 0.73, 0.64),
    "SL": (0.60, 0.54, 0.44),
    "LA": (0.58, 0.52, 0.43),
    "SE": (0.74, 0.69, 0.60),
    "BU": (0.16, 0.13, 0.11),       # vano scuro sopra il cordone (foto tcs_2)
    "LE": (0.28, 0.19, 0.13),
    "FE": (0.30, 0.30, 0.31),
    "VI": (0.15, 0.24, 0.09),       # macchia mediterranea scura sul crollo (foto tcs_3)
    "VF": (0.28, 0.40, 0.14),       # foglie verdi brillanti
    "RO": (0.72, 0.69, 0.61),       # scogli bassi affioranti
    "CE": (0.64, 0.61, 0.54),
    "BI": (0.82, 0.79, 0.73),
    "SD": (0.56, 0.50, 0.41),
    "CO": (0.70, 0.64, 0.54),
    "VE": (0.34, 0.43, 0.17),
    "GH": (0.68, 0.62, 0.52),
    "TE": (0.58, 0.45, 0.32),
    "RS": (0.48, 0.43, 0.16),
    "RF": (0.75, 0.66, 0.18),
})

R_BASE = 5.75
R_COR = 4.75
Z_BOT = -1.80
Z_WET = 0.58
Z_COR = 4.25
Z_TOR_TOP = 4.65
R_UP = 4.70
N_SEG = 72


def p_cyl(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def r_scarpa(z):
    t = max(0.0, min(1.0, (z - 0.0) / Z_COR))
    return R_BASE + (R_COR - R_BASE) * t


def z_top_profile(deg):
    """Profilo a taglio diagonale fedele alle foto 1054, tcs_1, tcs_2 e tcs_3.
    Lato mare (270°, -Y): porzione integra alta fino a ~8.3 m.
    Lato est/spiaggia (90°..140°): tagliato giù fino a ~3.3 m."""
    d = ((deg - 240.0 + 180.0) % 360.0) - 180.0
    t = abs(d) / 180.0
    if t < 0.24:
        h = 8.30 - 0.45 * (t / 0.24) ** 2
    else:
        u = (t - 0.24) / 0.76
        h = 7.85 - 4.45 * (u ** 1.08)
    h += 0.12 * math.sin(deg * 0.45) + 0.07 * math.cos(deg * 0.95)
    return max(3.25, h)


def add_quad_ring(mat, a0, a1, r_e0, r_e1, r_i0, r_i1, z0a, z0b, z1a, z1b, top=False, bot=False, side0=False, side1=False):
    v = [
        kit.P(*p_cyl(a0, r_e0, z0a)), kit.P(*p_cyl(a1, r_e0, z0b)),
        kit.P(*p_cyl(a1, r_e1, z1b)), kit.P(*p_cyl(a0, r_e1, z1a)),
        kit.P(*p_cyl(a0, r_i0, z0a)), kit.P(*p_cyl(a1, r_i0, z0b)),
        kit.P(*p_cyl(a1, r_i1, z1b)), kit.P(*p_cyl(a0, r_i1, z1a)),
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


def add_curved_band(mat, a0, a1, r_e, r_i, z0, z1, step=4.0, top=True, bot=True, side0=True, side1=True):
    """Suddivide la fascia lungo la curva (step <= 4°) così non viene bucata dalla parete cilindrica."""
    n = max(1, int(math.ceil((a1 - a0) / step)))
    for k in range(n):
        sa0 = a0 + (a1 - a0) * k / n
        sa1 = a0 + (a1 - a0) * (k + 1) / n
        add_quad_ring(mat, sa0, sa1, r_e, r_e, r_i, r_i, z0, z0, z1, z1,
                      top=top, bot=bot, side0=(side0 and k == 0), side1=(side1 and k == n - 1))


def costruisci_torre():
    caso = random.Random(1563)

    # 1. Fascia sommersa + linea di marea scura (z = Z_BOT .. Z_WET)
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        add_quad_ring(m.PN, a0, a1, R_BASE + 0.14, r_scarpa(Z_WET), 0.2, 0.2, Z_BOT, Z_BOT, Z_WET, Z_WET, bot=True)

    # 2. Corpo solido continuo a scarpa fino al profilo diagonale z_top_profile
    n_liv = 9
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        am = (a0 + a1) * 0.5
        zt0 = z_top_profile(a0)
        zt1 = z_top_profile(a1)
        for j in range(n_liv):
            t0 = j / n_liv
            t1 = (j + 1) / n_liv
            z0a = Z_WET + (zt0 - Z_WET) * t0
            z0b = Z_WET + (zt1 - Z_WET) * t0
            z1a = Z_WET + (zt0 - Z_WET) * t1
            z1b = Z_WET + (zt1 - Z_WET) * t1

            def _r(z):
                return r_scarpa(z) if z <= Z_COR else R_UP
            re0 = (_r(z0a) + _r(z0b)) * 0.5
            re1 = (_r(z1a) + _r(z1b)) * 0.5
            ri0 = 0.35 if t0 < 0.92 else 0.20
            ri1 = 0.35 if t1 < 0.92 else 0.20
            if j >= n_liv - 1 and ((am - 240.0 + 180.0) % 360.0) - 180.0 > 40.0:
                mat = m.SC
            else:
                mat = m.PO if caso.random() < 0.72 else m.PE
            add_quad_ring(mat, a0, a1, re0, re1, ri0, ri1, z0a, z0b, z1a, z1b, top=(j == n_liv - 1))

    # 3. Cordone torico continuo sulla metà integra lato mare (foto tcs_2)
    n_tor = 8
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        am = (a0 + a1) * 0.5
        if z_top_profile(am) < Z_TOR_TOP + 0.15:
            continue
        for j in range(n_tor):
            t0 = math.pi * j / n_tor
            t1 = math.pi * (j + 1) / n_tor
            za = Z_COR + (Z_TOR_TOP - Z_COR) * (j / n_tor)
            zb = Z_COR + (Z_TOR_TOP - Z_COR) * ((j + 1) / n_tor)
            ra = R_COR + 0.26 * math.sin(t0)
            rb = R_COR + 0.26 * math.sin(t1)
            add_quad_ring(m.MO, a0, a1, ra, rb, R_COR - 0.35, R_COR - 0.35, za, za, zb, zb,
                          top=(j == n_tor - 1), bot=(j == 0))

    # 4. Vano scuro ad arco ribassato sopra il cordone lato mare (suddiviso lungo la curva: niente pilastro fantasma!)
    a0, a1 = 262.0, 282.0
    zw0, zw1 = Z_TOR_TOP + 0.20, Z_TOR_TOP + 1.25
    add_curved_band(m.BU, a0, a1, R_UP + 0.05, R_UP - 0.18, zw0, zw1, step=3.5)
    add_curved_band(m.PI, a0 - 1.8, a0 + 0.2, R_UP + 0.17, R_UP - 0.18, zw0, zw1, step=3.5)
    add_curved_band(m.PI, a1 - 0.2, a1 + 1.8, R_UP + 0.17, R_UP - 0.18, zw0, zw1, step=3.5)
    add_curved_band(m.PI, a0 - 1.8, a1 + 1.8, R_UP + 0.18, R_UP - 0.18, zw1, zw1 + 0.28, step=3.5)

    # 5. Vegetazione mediterranea folta e sovrapposta sul pendio diagonale crollato (foto tcs_3 e 1054)
    cespi = (
        (32, 0.72, 1.15, 0.80), (46, 0.82, 1.30, 0.90), (62, 0.75, 1.25, 0.85),
        (78, 0.84, 1.35, 0.92), (96, 0.78, 1.25, 0.82), (112, 0.84, 1.30, 0.88),
        (128, 0.76, 1.15, 0.78), (144, 0.80, 1.10, 0.75), (218, 0.70, 0.95, 0.65),
        (234, 0.68, 0.90, 0.62), (70, 0.55, 1.20, 0.82), (105, 0.58, 1.18, 0.80),
        (135, 0.56, 1.05, 0.72),
    )
    for i, (ang, rf, rr, hh) in enumerate(cespi):
        rad = math.radians(ang)
        zt = z_top_profile(ang)
        r_m = (r_scarpa(zt) if zt <= Z_COR else R_UP) * rf
        cx, cd = r_m * math.cos(rad), r_m * math.sin(rad)
        tc.cespo(m, cx, cd, rr, hh, 2500 + i, foglie=50, z0=zt - 0.25, scuro=m.VI, chiaro=m.VF)

    # 6. Bassi scogli calcarei semisommersi attorno alla base (foto tcs_1 e tcs_3)
    for i in range(10):
        ang = i * 36.0 + caso.uniform(-12.0, 12.0)
        rad = math.radians(ang)
        rr = R_BASE + caso.uniform(0.25, 1.45)
        rx, rd = rr * math.cos(rad), rr * math.sin(rad)
        tc.masso(m.RO if i % 2 else m.CE, rx, rd, -0.35, caso.uniform(0.62, 1.05), 2600 + i,
                 alto=caso.uniform(0.35, 0.62), m=7)


def costruisci():
    costruisci_torre()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.PN, m.MO, m.SC, m.BU))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-2.0, occhi=[(x, y, 1.7) for x in (-16, 0, 16) for y in (-16, 0, 16) if (x or y)] + [(0, 0, 12)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 6, 4, v, fuga, ms)
    img = scultura.pietre_texture("torrepali_", 1563, {
        m.PO: conci(0.065, 0.78, 0.06), m.PE: conci(0.07, 0.76, 0.07), m.PI: conci(0.055, 0.80, 0.05),
        m.PN: rumore(0.14, 0.025), m.PC: rumore(0.08, 0.015), m.PR: conci(0.065, 0.78, 0.06),
        m.MO: rumore(0.07, 0.012), m.SC: rumore(0.13, 0.025), m.CI: conci(0.055, 0.80, 0.05),
        m.SL: rumore(0.08, 0.015), m.LA: rumore(0.12, 0.02), m.SE: conci(0.08, 0.74, 0.07),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.14, 0.025),
        m.CE: rumore(0.09, 0.014), m.BI: rumore(0.05, 0.006), m.SD: rumore(0.15, 0.02),
        m.CO: rumore(0.08, 0.015), m.VE: rumore(0.17, 0.025), m.GH: rumore(0.15, 0.02),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
