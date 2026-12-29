"""
Torre di Porto Novaglie (Gagliano del Capo / Marina di Novaglie, ante 1565 - ricostruita ~1610):
oggi resta un rudere basso a doppia gobba di un antico muro curvo troncoconico in malta e terra
rossastra-ocra con pietre calcaree chiare, a picco sopra la caletta del porticciolo.

    blender -b Modelli/torrenovaglie_torre.blend --python Modelli/torrenovaglie_torre.py [-- bozza]
    blender -b Modelli/torrenovaglie_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti: foto 33B Wikimedia Commons (File:33B_-_Torre_di_Novaglie.jpg) e voce Wikipedia.
Fonti e stime: Tools/sorgenti/torrenovaglie_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torrenovaglie_torre"
m = tc.materiali("tnov_", {
    "PO": (0.76, 0.56, 0.39),       # malta e terra rossa-ocra calda (come foto 33B)
    "PE": (0.70, 0.49, 0.34),       # ocra appena più scura
    "PI": (0.80, 0.72, 0.60),       # pietre calcaree chiare calde, amalgamate nella malta
    "PN": (0.65, 0.47, 0.33),       # malta in ombra
    "PC": (0.63, 0.46, 0.33),
    "PR": (0.78, 0.63, 0.49),       # pietra calcarea rosata-ocra intermedia
    "MO": (0.74, 0.58, 0.43),
    "SC": (0.75, 0.57, 0.42),
    "CI": (0.80, 0.76, 0.68),
    "SL": (0.73, 0.70, 0.63),
    "LA": (0.64, 0.48, 0.35),
    "SE": (0.76, 0.72, 0.65),
    "BU": (0.14, 0.11, 0.09),
    "LE": (0.28, 0.19, 0.13),
    "FE": (0.28, 0.28, 0.30),
    "VI": (0.18, 0.26, 0.10),       # macchia mediterranea scura
    "VF": (0.30, 0.41, 0.15),       # foglie verdi
    "RO": (0.76, 0.73, 0.67),       # scogliera calcarea chiara
    "CE": (0.68, 0.65, 0.58),
    "BI": (0.83, 0.80, 0.74),
    "SD": (0.62, 0.46, 0.33),
    "CO": (0.75, 0.66, 0.55),
    "VE": (0.34, 0.42, 0.18),       # erba verde del promontorio
    "GH": (0.68, 0.58, 0.44),
    "TE": (0.66, 0.44, 0.28),
    "RS": (0.55, 0.49, 0.14),
    "RF": (0.76, 0.67, 0.18),
})


def quota_mound(x, d):
    """Unica funzione quota(x, d): pendio erboso dolce dietro lo sperone curvo (lato terra +X)."""
    dx = (x - (-0.4)) / (5.4 if x > -0.4 else 2.8)
    dd = d / 4.2
    r2 = dx * dx + dd * dd
    h = 1.65 * math.exp(-r2 * 1.15)
    ex = max(0.0, min(1.0, min((x - (-3.8)) / 1.2, (5.4 - x) / 2.2)))
    ed = max(0.0, min(1.0, min((d - (-4.5)) / 1.3, (4.5 - d) / 1.3)))
    fade = ex * ed
    fade = fade * fade * (3.0 - 2.0 * fade)
    h = h * fade + 0.05 * math.sin(x * 1.3 + d * 1.0) * min(1.0, h * 0.5)
    return h - 0.16 * (1.0 - fade)


def z_cresta(deg):
    """Profilo continuo a doppia gobba (come foto 33B: due speroni con sella centrale a V)."""
    g_sx = math.exp(-((deg - 150.0) / 18.0) ** 2) * 1.18
    g_dx = math.exp(-((deg - 208.0) / 21.0) ** 2) * 1.38
    base = 1.62 + g_sx + g_dx
    # Leggera erosione continua sulla cresta senza gradini a pixel
    ond = 0.08 * math.sin(deg * 0.55) + 0.05 * math.cos(deg * 1.15 + 0.7)
    # Rientranza morbida alle estremità dell'arco
    est = min(1.0, max(0.0, min((deg - 118.0) / 10.0, (242.0 - deg) / 10.0)))
    return max(0.55, (base + ond) * (0.45 + 0.55 * est))


def p_arc(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def add_pietra_irregolare(mat, am, da, za, zb, r_in, r_out, caso):
    """Pietra leggermente rastremata e storta verso l'interno della malta (evita effetto cerotto)."""
    t_a = caso.uniform(-0.04, 0.04)
    t_b = caso.uniform(-0.04, 0.04)
    j = lambda s=0.03: caso.uniform(-s, s)
    da_top = da * caso.uniform(0.72, 0.96)
    da_bot = da * caso.uniform(0.85, 1.05)
    r_a = r_out + caso.uniform(-0.02, 0.03)
    r_b = r_out + caso.uniform(-0.02, 0.03)
    v = [
        kit.P(*p_arc(am - da_bot, r_in, za + j(0.02))),
        kit.P(*p_arc(am + da_bot, r_in, za + j(0.02))),
        kit.P(*p_arc(am + da_top, r_in, zb + j(0.02))),
        kit.P(*p_arc(am - da_top, r_in, zb + j(0.02))),
        kit.P(*p_arc(am - da_bot * 0.88 + t_a, r_a, za + 0.02 + j(0.02))),
        kit.P(*p_arc(am + da_bot * 0.88 + t_a, r_a + j(0.025), za + 0.02 + j(0.02))),
        kit.P(*p_arc(am + da_top * 0.86 + t_b, r_b + j(0.025), zb - 0.02 + j(0.02))),
        kit.P(*p_arc(am - da_top * 0.86 + t_b, r_b, zb - 0.02 + j(0.02))),
    ]
    faces = [[4, 5, 6, 7], [1, 0, 3, 2], [0, 4, 7, 3], [5, 1, 2, 6], [3, 7, 6, 2], [0, 1, 5, 4]]
    kit.add(mat, v, faces)


def costruisci_rudere():
    """Rudere curvo troncoconico a doppia gobba con malta rossastra-ocra e conci calcarei chiari."""
    caso = random.Random(610)

    # 1. Pendio erboso continuo che si appoggia all'interno dell'arco
    nx, nd = 22, 22
    x0, x1 = -3.8, 5.4
    d0, d1 = -4.5, 4.5
    verts = []
    for j in range(nd + 1):
        d = d0 + (d1 - d0) * j / nd
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx
            verts.append(kit.P(x, quota_mound(x, d), d))
    for j in range(nd):
        for i in range(nx):
            a = j * (nx + 1) + i
            kit.add(m.VE, [verts[a], verts[a + 1], verts[a + nx + 2], verts[a + nx + 1]], [[0, 1, 2, 3]])

    # 2. Arco curvo solido continuo a doppia gobba (cresta inclinata senza gradini Minecraft)
    R0 = 3.85
    SP = 1.22
    ang0, ang1 = 120.0, 240.0
    n_seg = 42
    n_liv = 6
    jit_r = [caso.uniform(-0.07, 0.07) for _ in range(n_seg + 1)]
    jit_i = [caso.uniform(-0.06, 0.06) for _ in range(n_seg + 1)]
    for i in range(n_seg):
        a0 = ang0 + (ang1 - ang0) * i / n_seg
        a1 = ang0 + (ang1 - ang0) * (i + 1) / n_seg
        zt0 = z_cresta(a0)
        zt1 = z_cresta(a1)
        for j in range(n_liv):
            t0 = j / n_liv
            t1 = (j + 1) / n_liv
            za0 = -0.25 + (zt0 + 0.25) * t0
            zb0 = -0.25 + (zt0 + 0.25) * t1
            za1 = -0.25 + (zt1 + 0.25) * t0
            zb1 = -0.25 + (zt1 + 0.25) * t1
            w0 = 0.05 * math.sin(a0 * 0.4 + j * 1.9)
            w1 = 0.05 * math.sin(a1 * 0.4 + j * 1.9)
            ra0 = R0 - 0.17 * max(0.0, za0) + jit_r[i] * (0.4 + 0.6 * t0) + w0
            rb0 = R0 - 0.17 * max(0.0, zb0) + jit_r[i] * (0.4 + 0.6 * t1) + w0
            ra1 = R0 - 0.17 * max(0.0, za1) + jit_r[i + 1] * (0.4 + 0.6 * t0) + w1
            rb1 = R0 - 0.17 * max(0.0, zb1) + jit_r[i + 1] * (0.4 + 0.6 * t1) + w1
            rai0 = max(1.4, ra0 - SP + jit_i[i])
            rbi0 = max(1.4, rb0 - SP + jit_i[i])
            rai1 = max(1.4, ra1 - SP + jit_i[i + 1])
            rbi1 = max(1.4, rb1 - SP + jit_i[i + 1])
            v = [
                kit.P(*p_arc(a0, ra0, za0)), kit.P(*p_arc(a1, ra1, za1)),
                kit.P(*p_arc(a1, rb1, zb1)), kit.P(*p_arc(a0, rb0, zb0)),
                kit.P(*p_arc(a0, rai0, za0)), kit.P(*p_arc(a1, rai1, za1)),
                kit.P(*p_arc(a1, rbi1, zb1)), kit.P(*p_arc(a0, rbi0, zb0)),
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
            r = caso.random()
            mat = m.PO if r < 0.50 else (m.PE if r < 0.78 else m.PN)
            kit.add(mat, v, faces)

    # 3. Pietre calcaree irregolari incastonate nella malta rossastra (lato mare, cresta e spalle)
    for i in range(n_seg):
        am = ang0 + (ang1 - ang0) * (i + 0.5) / n_seg
        zt = z_cresta(am)
        # Sulla parete esterna: mix di pietre calcaree chiare (PI) e ocra/rosate (PR, CO)
        n_c = max(1, int(zt / 0.44))
        for j in range(n_c):
            if caso.random() < 0.34:
                continue
            za = 0.08 + j * 0.42 + caso.uniform(-0.06, 0.08)
            zb = za + caso.uniform(0.18, 0.34)
            if zb > zt - 0.06:
                continue
            ra = R0 - 0.17 * max(0.0, (za + zb) * 0.5)
            sp = caso.uniform(0.04, 0.14)
            da = caso.uniform(1.3, 2.9)
            rc = caso.random()
            mat = m.PI if rc < 0.45 else (m.PR if rc < 0.75 else m.CO)
            add_pietra_irregolare(mat, am, da, za, zb, ra - 0.10, ra + sp, caso)

        # Sulla cresta superiore: sassi spezzati che rompono la linea netta della sommità
        if caso.random() < 0.72:
            r_top = R0 - 0.17 * zt
            rr = r_top - caso.uniform(0.10, SP - 0.15)
            rad = math.radians(am)
            sx, sd = rr * math.cos(rad), rr * math.sin(rad)
            mat_t = m.PI if caso.random() < 0.42 else (m.PO if caso.random() < 0.65 else m.PR)
            tc.masso(mat_t, sx, sd, zt - 0.14, caso.uniform(0.24, 0.42), 1650 + i, alto=caso.uniform(0.14, 0.28), m=6)

    # 4. Scogliera calcarea chiara bassa sul lato mare (-X)
    for i in range(8):
        ang = 128.0 + 104.0 * i / 7.0
        rad = math.radians(ang)
        rr = 4.40 + caso.uniform(-0.22, 0.38)
        rx, rd = rr * math.cos(rad), rr * math.sin(rad)
        tc.masso(m.RO if i % 3 else m.CE, rx, rd, -0.12, caso.uniform(0.68, 1.10), 1800 + i, alto=caso.uniform(0.26, 0.50), m=8)

    # 5. Qualche cespuglio basso attorno alla base del rudere
    for i, (cx, cd, rr, hh, fiorito) in enumerate(((-2.8, 2.5, 0.58, 0.42, False), (-2.6, -2.4, 0.54, 0.40, False), (0.9, 1.7, 0.46, 0.34, True))):
        cz = max(0.0, quota_mound(cx, cd) - 0.08)
        tc.cespo(m, cx, cd, rr, hh, 1900 + i, foglie=48, z0=cz, scuro=m.VI, chiaro=(m.RF if fiorito else m.VF))


def costruisci():
    costruisci_rudere()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.50
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.PR, m.CO, m.RO, m.VE))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-12, 0, 12) for y in (-12, 0, 12) if (x or y)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 6, 4, v, fuga, ms)
    img = scultura.pietre_texture("torrenovaglie_", 1610, {
        # Malta e terra rossa erosa: rumore ruvido (niente righe di mattoni regolari!)
        m.PO: rumore(0.11, 0.022), m.PE: rumore(0.12, 0.024), m.PI: rumore(0.08, 0.014),
        m.PN: rumore(0.11, 0.022), m.PC: rumore(0.10, 0.018), m.PR: rumore(0.09, 0.016),
        m.MO: rumore(0.08, 0.015), m.SC: rumore(0.07, 0.012), m.CI: rumore(0.06, 0.01),
        m.SL: rumore(0.07, 0.01), m.LA: rumore(0.14, 0.02), m.SE: conci(0.09, 0.74, 0.08),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.14, 0.025),
        m.CE: rumore(0.09, 0.014), m.BI: rumore(0.05, 0.006), m.SD: rumore(0.15, 0.02),
        m.CO: rumore(0.09, 0.015), m.VE: rumore(0.17, 0.025), m.GH: rumore(0.15, 0.02),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
