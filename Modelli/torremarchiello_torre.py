"""
Torre Marchiello / Torre Imbriachelli (Castrignano del Capo, XVI sec.):
rudere troncoconico ricoperto d'erba su un promontorio a picco sullo Ionio, con due grandi
paramenti curvi in pietra calcarea chiara a secco che affiorano ai lati, una scaletta di
7 gradini in lastre di pietra al centro e un muretto a secco crollato sul davanti.

    blender -b Modelli/torremarchiello_torre.blend --python Modelli/torremarchiello_torre.py [-- bozza]
    blender -b Modelli/torremarchiello_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti: foto 37B Wikimedia Commons (File:37B_-_Torre_Marchiello.jpg) e
torricostieredelsalento.com/torre-marchiello/ (2 foto a confronto, tenute fuori dal repo).
Fonti e stime: Tools/sorgenti/torremarchiello_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torremarchiello_torre"
m = tc.materiali("tmar_", {
    "PO": (0.74, 0.72, 0.67),       # pietra calcarea grigio-chiara dei paramenti (foto 37B)
    "PE": (0.69, 0.67, 0.62),       # tono appena più scuro
    "PI": (0.79, 0.77, 0.72),       # lastre chiare dei gradini e pietre in luce
    "PN": (0.64, 0.62, 0.57),       # pietra in ombra
    "PC": (0.70, 0.68, 0.63),
    "PR": (0.76, 0.73, 0.67),
    "MO": (0.72, 0.70, 0.65),
    "SC": (0.72, 0.70, 0.64),
    "CI": (0.78, 0.76, 0.71),
    "SL": (0.71, 0.69, 0.64),
    "LA": (0.66, 0.64, 0.58),
    "SE": (0.75, 0.73, 0.68),
    "BU": (0.16, 0.14, 0.12),
    "LE": (0.28, 0.19, 0.13),
    "FE": (0.30, 0.30, 0.31),
    "VI": (0.15, 0.22, 0.09),       # macchia mediterranea scura (foto 2)
    "VF": (0.26, 0.37, 0.14),       # foglie verdi
    "RO": (0.78, 0.76, 0.70),       # rocce calcaree chiare sparse
    "CE": (0.67, 0.65, 0.59),
    "BI": (0.83, 0.81, 0.76),
    "SD": (0.60, 0.54, 0.45),
    "CO": (0.73, 0.71, 0.65),
    "VE": (0.34, 0.43, 0.17),       # erba verde del promontorio (unico materiale continuo)
    "GH": (0.70, 0.67, 0.60),
    "TE": (0.58, 0.45, 0.32),
    "RS": (0.48, 0.43, 0.16),
    "RF": (0.75, 0.66, 0.18),
})

R_BASE = 6.20
R_TOP = 3.55
H_TOP = 3.65


def _wall_mask(deg, a0, a1, marg=12.0):
    """Restituisce 0..1 quanto il punto cade davanti a un paramento in pietra esposto."""
    if deg < a0 - marg or deg > a1 + marg:
        return 0.0
    if a0 <= deg <= a1:
        return 1.0
    t = (a0 - deg) / marg if deg < a0 else (deg - a1) / marg
    return 1.0 - t * t * (3.0 - 2.0 * t)


def quota_mound(x, d):
    """Unica funzione quota(x, d): tumulo troncoconico erboso continuo che si ritira davanti ai paramenti."""
    r = math.hypot(x, d)
    deg = math.degrees(math.atan2(d, x)) % 360.0
    # Sui due archi in pietra il terreno arretra dolcemente per lasciare esposta la muratura
    m_sx = _wall_mask(deg, 192.0, 244.0, 14.0)
    m_dx = _wall_mask(deg, 304.0, 348.0, 14.0)
    shrink = 1.65 * max(m_sx, m_dx) * max(0.0, min(1.0, (r - 2.4) / 2.2)) * max(0.0, min(1.0, (7.6 - r) / 1.8))
    r_eff = r + shrink
    if r_eff <= 3.10:
        h = H_TOP + 0.08 * math.sin(x * 0.9 + d * 0.8)
    else:
        t = max(0.0, min(1.0, (r_eff - 3.10) / 5.40))
        h = H_TOP * (1.0 - t) ** 1.35 + 0.07 * math.sin(x * 1.1 - d * 0.9) * (1.0 - t)
    fade = max(0.0, min(1.0, (9.4 - r) / 1.8))
    fade = fade * fade * (3.0 - 2.0 * fade)
    return h * fade - 0.18 * (1.0 - fade)


def p_cyl(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def add_paramento_curvo(ang0, ang1, z_max_fn, r_bot, r_top_fn, sp, caso):
    """Paramento murario curvo solido in pietra calcarea (nessun effetto grotta o vuoto)."""
    n_seg = max(18, int((ang1 - ang0) / 2.6))
    n_liv = 7
    for i in range(n_seg):
        a0 = ang0 + (ang1 - ang0) * i / n_seg
        a1 = ang0 + (ang1 - ang0) * (i + 1) / n_seg
        zt0 = z_max_fn(a0)
        zt1 = z_max_fn(a1)
        for j in range(n_liv):
            t0 = j / n_liv
            t1 = (j + 1) / n_liv
            za0 = -0.20 + (zt0 + 0.20) * t0
            zb0 = -0.20 + (zt0 + 0.20) * t1
            za1 = -0.20 + (zt1 + 0.20) * t0
            zb1 = -0.20 + (zt1 + 0.20) * t1
            ra0 = r_bot + (r_top_fn(a0) - r_bot) * t0
            rb0 = r_bot + (r_top_fn(a0) - r_bot) * t1
            ra1 = r_bot + (r_top_fn(a1) - r_bot) * t0
            rb1 = r_bot + (r_top_fn(a1) - r_bot) * t1
            v = [
                kit.P(*p_cyl(a0, ra0, za0)), kit.P(*p_cyl(a1, ra1, za1)),
                kit.P(*p_cyl(a1, rb1, zb1)), kit.P(*p_cyl(a0, rb0, zb0)),
                kit.P(*p_cyl(a0, max(1.0, ra0 - sp), za0)), kit.P(*p_cyl(a1, max(1.0, ra1 - sp), za1)),
                kit.P(*p_cyl(a1, max(1.0, rb1 - sp), zb1)), kit.P(*p_cyl(a0, max(1.0, rb0 - sp), zb0)),
            ]
            faces = [[0, 1, 2, 3], [5, 4, 7, 6]]
            if i == 0:
                faces.append([4, 0, 3, 7])
            if i == n_seg - 1:
                faces.append([1, 5, 6, 2])
            if j == n_liv - 1:
                faces.append([3, 2, 6, 7])
            if j == 0:
                faces.append([4, 5, 1, 0])
            rr = caso.random()
            mat = m.PO if rr < 0.62 else (m.PE if rr < 0.88 else m.PI)
            kit.add(mat, v, faces)

        # Conci piatti irregolari leggermente sporgenti sulla faccia esterna (5-13 cm)
        am = (a0 + a1) * 0.5
        zt = (zt0 + zt1) * 0.5
        for j in range(max(1, int(zt / 0.38))):
            if caso.random() < 0.28:
                continue
            za = 0.20 + j * 0.37 + caso.uniform(-0.04, 0.04)
            zb = za + caso.uniform(0.18, 0.28)
            if zb > zt - 0.10:
                continue
            tm = max(0.0, min(1.0, (za + zb) * 0.5 / max(0.5, zt)))
            ra = r_bot + (r_top_fn(am) - r_bot) * tm
            sp_c = caso.uniform(0.05, 0.13)
            da = caso.uniform(1.1, 2.3)
            v = [
                kit.P(*p_cyl(am - da, ra - 0.08, za)), kit.P(*p_cyl(am + da, ra - 0.08, za)),
                kit.P(*p_cyl(am + da, ra - 0.08, zb)), kit.P(*p_cyl(am - da, ra - 0.08, zb)),
                kit.P(*p_cyl(am - da * 0.90, ra + sp_c, za + 0.01)), kit.P(*p_cyl(am + da * 0.90, ra + sp_c, za + 0.01)),
                kit.P(*p_cyl(am + da * 0.90, ra + sp_c, zb - 0.01)), kit.P(*p_cyl(am - da * 0.90, ra + sp_c, zb - 0.01)),
            ]
            faces = [[4, 5, 6, 7], [1, 0, 3, 2], [0, 4, 7, 3], [5, 1, 2, 6], [3, 7, 6, 2], [0, 1, 5, 4]]
            mat = m.PI if caso.random() < 0.42 else (m.PO if caso.random() < 0.78 else m.PN)
            kit.add(mat, v, faces)


def costruisci_rudere():
    caso = random.Random(1569)

    # 1. Tumulo troncoconico erboso continuo (unico materiale VE)
    n = 36
    lim = 9.4
    verts = []
    for j in range(n + 1):
        d = -lim + 2.0 * lim * j / n
        for i in range(n + 1):
            x = -lim + 2.0 * lim * i / n
            verts.append(kit.P(x, quota_mound(x, d), d))
    for j in range(n):
        for i in range(n):
            a = j * (n + 1) + i
            kit.add(m.VE, [verts[a], verts[a + 1], verts[a + n + 2], verts[a + n + 1]], [[0, 1, 2, 3]])

    # 2. Paramento curvo sinistro ben visibile (foto 37B e torricostiere_2: spalla sx, ~188°..248°)
    def z_sx(deg):
        t = abs(deg - 218.0) / 32.0
        return max(1.6, 3.55 - 0.90 * (t ** 1.6) + 0.07 * math.sin(deg * 0.7))

    add_paramento_curvo(188.0, 248.0, z_sx, 6.25, lambda a: 3.85, 1.40, caso)

    # 3. Paramento curvo destro (spalla dx, ~300°..354°)
    def z_dx(deg):
        t = abs(deg - 327.0) / 28.0
        return max(1.4, 3.05 - 0.85 * (t ** 1.5) + 0.06 * math.cos(deg * 0.6))

    add_paramento_curvo(300.0, 354.0, z_dx, 6.10, lambda a: 3.90, 1.35, caso)

    # 4. Scaletta centrale di 7 lastre sottili di pietra chiara (lato terra -Y)
    cx_s = 0.65
    for k in range(7):
        d = -6.20 + k * 0.56
        z_g = quota_mound(cx_s, d)
        z_top = z_g + 0.14
        z_bot = z_g - 0.16
        w = 0.62 - k * 0.015 + caso.uniform(-0.04, 0.04)
        kit.box(m.PI if k % 2 == 0 else m.PO, cx_s - w, cx_s + w, z_bot, z_top, d - 0.27, d + 0.25)

    # 5. Muretto a secco crollato sul davanti a destra (foto 37B e torricostiere_2)
    for i in range(12):
        t = i / 11.0
        mx = 1.6 + t * 4.4 + caso.uniform(-0.10, 0.10)
        md = -7.6 + t * 2.1 + 0.35 * math.sin(t * 3.1)
        mz = quota_mound(mx, md) - 0.14
        tc.masso(m.RO if i % 3 else m.PO, mx, md, mz, caso.uniform(0.42, 0.68), 2200 + i, alto=caso.uniform(0.45, 0.72), m=7)

    # 6. Pietre calcaree sparse sulla scarpata erbosa (ben incassate in quota_mound)
    for i in range(14):
        ang = caso.uniform(0.0, 360.0)
        rr = caso.uniform(4.2, 8.2)
        rx, rd = rr * math.cos(math.radians(ang)), rr * math.sin(math.radians(ang))
        # Lascia libera la fascia della scaletta
        if abs(rx - cx_s) < 1.1 and -7.0 < rd < -2.2:
            continue
        rz = quota_mound(rx, rd) - 0.12
        tc.masso(m.RO if i % 2 else m.CE, rx, rd, rz, caso.uniform(0.32, 0.58), 2300 + i, alto=caso.uniform(0.18, 0.34), m=6)

    # 7. Macchia mediterranea fitta sul fianco destro e cespugli bassi sulla cima (foto torricostiere_2)
    for i, (cx, cd, rr, hh) in enumerate((
        (3.4, -4.1, 1.35, 1.05),
        (4.6, -2.5, 1.15, 0.90),
        (2.4, -5.3, 0.92, 0.70),
        (-3.2, -3.5, 0.78, 0.55),
        (1.6, -1.9, 0.62, 0.48),
        (-0.8, 0.6, 0.68, 0.45),
    )):
        cz = quota_mound(cx, cd) - 0.12
        tc.cespo(m, cx, cd, rr, hh, 2400 + i, foglie=52, z0=cz, scuro=m.VI, chiaro=m.VF)


def costruisci():
    costruisci_rudere()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.50
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.RO, m.VE))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-16, 0, 16) for y in (-16, 0, 16) if (x or y)] + [(0, 0, 10)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 6, 4, v, fuga, ms)
    img = scultura.pietre_texture("torremarchiello_", 1569, {
        m.PO: conci(0.08, 0.74, 0.08), m.PE: conci(0.085, 0.72, 0.09), m.PI: rumore(0.07, 0.014),
        m.PN: conci(0.085, 0.72, 0.08), m.PC: rumore(0.08, 0.015), m.PR: rumore(0.08, 0.015),
        m.MO: rumore(0.08, 0.015), m.SC: rumore(0.07, 0.012), m.CI: rumore(0.06, 0.01),
        m.SL: rumore(0.07, 0.01), m.LA: rumore(0.14, 0.02), m.SE: conci(0.09, 0.74, 0.08),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.14, 0.025),
        m.CE: rumore(0.09, 0.014), m.BI: rumore(0.05, 0.006), m.SD: rumore(0.15, 0.02),
        m.CO: rumore(0.08, 0.015), m.VE: rumore(0.17, 0.025), m.GH: rumore(0.15, 0.02),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
