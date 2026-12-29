"""
Torre del Ricco (Corsano, località Guardiola, 1563-1569): oggi resta un moncone del basamento
in pietrame calcareo irregolare e terra rossa, tagliato quasi a picco sul lato mare e in gran parte
ricoperto da erba, sterpaglia secca e macchia mediterranea sul lato terra.

    blender -b Modelli/torredelricco_torre.blend --python Modelli/torredelricco_torre.py [-- bozza]
    blender -b Modelli/torredelricco_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti: foto 31B Wikimedia Commons (File:31B_-_Torre_del_Ricco.jpg) e voce Wikipedia.
Fonti e stime: Tools/sorgenti/torredelricco_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torredelricco_torre"
m = tc.materiali("tric_", {
    "PO": (0.76, 0.72, 0.63),       # conci irregolari chiari
    "PE": (0.72, 0.68, 0.59),       # pietra appena più calda
    "PI": (0.79, 0.75, 0.67),       # calcare chiaro
    "PN": (0.68, 0.64, 0.56),       # pietra grigiastra
    "PC": (0.62, 0.58, 0.50),       # patina / ombra
    "PR": (0.74, 0.69, 0.59),       # blocchi spigolo
    "MO": (0.72, 0.68, 0.59),       # blocchi grandi del taglio
    "SC": (0.74, 0.70, 0.62),
    "CI": (0.78, 0.74, 0.66),
    "SL": (0.72, 0.69, 0.62),
    "LA": (0.66, 0.61, 0.52),       # terra rossa-bruna
    "SE": (0.74, 0.70, 0.62),       # pietrame crollato
    "BU": (0.14, 0.12, 0.10),
    "LE": (0.28, 0.19, 0.13),
    "FE": (0.28, 0.28, 0.30),
    "VI": (0.18, 0.26, 0.10),       # macchia scura
    "VF": (0.30, 0.40, 0.15),       # foglie verdi vive
    "RO": (0.73, 0.70, 0.63),       # roccia calcarea chiara
    "CE": (0.68, 0.65, 0.58),
    "BI": (0.80, 0.77, 0.70),
    "SD": (0.58, 0.48, 0.36),       # terra rossa salentina
    "CO": (0.70, 0.66, 0.58),
    "VE": (0.34, 0.41, 0.18),       # erba verde sul monticello
    "GH": (0.66, 0.56, 0.42),       # erba secca/paglierino
    "TE": (0.58, 0.36, 0.24),
    "RS": (0.48, 0.44, 0.16),       # arbusti fioriti
    "RF": (0.70, 0.62, 0.20),
})


def quota_mound(x, d):
    """Unica funzione quota(x, d): cumulo erboso tondeggiante ben appoggiato dentro l'arco curvo."""
    dx = (x - (-0.4)) / (5.0 if x > -0.4 else 3.2)
    dd = d / 4.2
    r2 = dx * dx + dd * dd
    h = 3.45 * math.exp(-r2 * 1.15)
    ex = max(0.0, min(1.0, min((x - (-4.2)) / 1.3, (5.2 - x) / 1.6)))
    ed = max(0.0, min(1.0, min((d - (-4.8)) / 1.3, (4.8 - d) / 1.3)))
    fade = ex * ed
    fade = fade * fade * (3.0 - 2.0 * fade)
    h = h * fade + 0.06 * math.sin(x * 1.3 + d * 0.9) * min(1.0, h * 0.4)
    return h - 0.18 * (1.0 - fade)


def p_arc(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def monticello_e_muro():
    """Arco curvo troncoconico in pietrame calcareo (lato mare) rincalzato da un pendio erboso tondeggiante."""
    caso = random.Random(580)

    # 1. Cumulo erboso continuo e tondeggiante (come si vede nell'ortofoto)
    nx, nd = 22, 22
    x0, x1 = -4.2, 5.8
    d0, d1 = -5.0, 5.0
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

    # 2. Arco curvo troncoconico solido (raggio base 4.4 m, spessore 1.25 m, aperto verso terra)
    # Angoli attorno a 180° (lato -X, esposto verso il mare come foto 31B)
    R0 = 4.40
    SP = 1.25
    ang0, ang1 = 108.0, 252.0
    n_seg = 24
    for i in range(n_seg):
        a0 = ang0 + (ang1 - ang0) * i / n_seg
        a1 = ang0 + (ang1 - ang0) * (i + 1) / n_seg
        am = (a0 + a1) * 0.5
        # Profilo più alto al centro dell'arco (~4.05 m), scende a rudere verso i lati (~1.8 m)
        u = abs((am - 180.0) / 72.0)
        z_top = 4.10 - 2.20 * (u ** 1.6) + 0.16 * math.sin(am * 0.5)
        n_liv = max(2, int((z_top + 0.20) / 0.52))
        for j in range(n_liv):
            za = -0.20 + (z_top + 0.20) * j / n_liv
            zb = -0.20 + (z_top + 0.20) * (j + 1) / n_liv
            ra_e = R0 - 0.22 * max(0.0, za)
            rb_e = R0 - 0.22 * max(0.0, zb)
            ra_i, rb_i = max(1.6, ra_e - SP), max(1.6, rb_e - SP)
            v = [
                kit.P(*p_arc(a0, ra_e, za)), kit.P(*p_arc(a1, ra_e, za)),
                kit.P(*p_arc(a1, rb_e, zb)), kit.P(*p_arc(a0, rb_e, zb)),
                kit.P(*p_arc(a0, ra_i, za)), kit.P(*p_arc(a1, ra_i, za)),
                kit.P(*p_arc(a1, rb_i, zb)), kit.P(*p_arc(a0, rb_i, zb)),
            ]
            faces = [[0, 1, 2, 3], [5, 4, 7, 6], [4, 0, 3, 7], [1, 5, 6, 2]]
            if j == n_liv - 1:
                faces.append([3, 2, 6, 7])
            if j == 0:
                faces.append([4, 5, 1, 0])
            mat = m.PO if caso.random() < 0.5 else (m.PE if caso.random() < 0.8 else m.PI)
            kit.add(mat, v, faces)

    # 3. Qualche concio piatto in rilievo tangente lungo la faccia esterna dell'arco
    for i in range(n_seg):
        am = ang0 + (ang1 - ang0) * (i + 0.5) / n_seg
        u = abs((am - 180.0) / 72.0)
        z_top = 4.10 - 2.20 * (u ** 1.6)
        n_c = max(1, int(z_top / 0.72))
        for j in range(n_c):
            if caso.random() < 0.35:
                continue
            za = 0.20 + j * 0.65
            zb = za + caso.uniform(0.28, 0.42)
            if zb > z_top - 0.10:
                continue
            sp = caso.uniform(0.04, 0.12)
            da = caso.uniform(2.2, 4.2)
            ra = R0 - 0.22 * max(0.0, za)
            rb = R0 - 0.22 * max(0.0, zb)
            v = [
                kit.P(*p_arc(am - da, ra - 0.04, za)), kit.P(*p_arc(am + da, ra - 0.04, za)),
                kit.P(*p_arc(am + da, rb - 0.04, zb)), kit.P(*p_arc(am - da, rb - 0.04, zb)),
                kit.P(*p_arc(am - da, ra + sp, za)), kit.P(*p_arc(am + da, ra + sp, za)),
                kit.P(*p_arc(am + da, rb + sp, zb)), kit.P(*p_arc(am - da, rb + sp, zb)),
            ]
            faces = [[4, 5, 6, 7], [1, 0, 3, 2], [0, 4, 7, 3], [5, 1, 2, 6], [3, 7, 6, 2], [0, 1, 5, 4]]
            mat = m.PI if caso.random() < 0.5 else m.PN
            kit.add(mat, v, faces)

    # 4. Pietre crollate piccole ben incassate nel pendio erboso (niente mensole sporgenti!)
    for i in range(22):
        px = caso.uniform(-2.6, 3.6)
        pd = caso.uniform(-3.4, 3.4)
        pz = quota_mound(px, pd) - 0.14
        if pz < -0.08:
            continue
        sx, sz, sd = caso.uniform(0.16, 0.28), caso.uniform(0.14, 0.26), caso.uniform(0.16, 0.28)
        mat = m.RO if caso.random() < 0.6 else m.SE
        kit.box(mat, px - sx, px + sx, pz, pz + sz, pd - sd, pd + sd)

    # 5. Cespugli di macchia mediterranea e ciuffi fioriti gialli aderenti alla base e al pendio
    ciuffi = [
        (-4.55, -1.6, 0.78, 0.58, False),
        (-4.65, -0.3, 0.68, 0.50, True),
        (-1.25, 3.45, 0.74, 0.52, False),
        (1.05, 2.35, 0.68, 0.48, False),
        (1.95, -1.95, 0.66, 0.46, False),
        (3.15, 0.85, 0.72, 0.50, False),
        (3.55, -1.05, 0.60, 0.44, True),
        (0.55, 0.15, 0.62, 0.44, False),
    ]
    for i, (cx, cd, rr, hh, fiorito) in enumerate(ciuffi):
        cz = max(0.0, quota_mound(cx, cd) - 0.10)
        tc.cespo(m, cx, cd, rr, hh, 1600 + i, foglie=55, z0=cz,
                 scuro=m.VI, chiaro=(m.RF if fiorito else m.VF))


def costruisci():
    monticello_e_muro()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.50
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.RO, m.SE, m.VE, m.GH, m.SD))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-12, 0, 12) for y in (-12, 0, 12) if (x or y)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 6, 4, v, fuga, ms)
    img = scultura.pietre_texture("torredelricco_", 1569, {
        m.PO: conci(0.06, 0.82, 0.06), m.PE: conci(0.07, 0.80, 0.07), m.PI: conci(0.05, 0.84, 0.05),
        m.PN: conci(0.07, 0.82, 0.07), m.PC: conci(0.08, 0.80, 0.08), m.PR: rumore(0.08, 0.015),
        m.MO: rumore(0.08, 0.015), m.SC: rumore(0.07, 0.012), m.CI: rumore(0.06, 0.01),
        m.SL: rumore(0.07, 0.01), m.LA: rumore(0.14, 0.02), m.SE: conci(0.09, 0.74, 0.08),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.14, 0.025),
        m.CE: rumore(0.07, 0.008), m.BI: rumore(0.05, 0.006), m.SD: rumore(0.16, 0.02),
        m.CO: rumore(0.07, 0.01), m.VE: rumore(0.18, 0.03), m.GH: rumore(0.16, 0.025),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
