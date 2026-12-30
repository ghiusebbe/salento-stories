"""
Torre Sabea (Gallipoli, località Crocefisso / Rivabella, XVI sec., restaurata nel 1975):
torre costiera integra a pianta quadrata (~9,8 m di lato alla base), con corpo inferiore
tronco-piramidale in pietra grigio-beige rugosa, coronamento controscarpato con tre
caditoie ad arco per lato (fondo chiaro in tufo dorato), cordone torico continuo sopra
gli archi, parapetto rustico basso, alta garitta/torretta angolare con comignolo/camino
addossato, infissi blu scuro, muretto a secco e macchia mediterranea ai piedi.

    blender -b Modelli/torresabea_torre.blend --python Modelli/torresabea_torre.py [-- bozza]
    blender -b Modelli/torresabea_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti (5 foto reali fuori dal repo + Wikipedia):
  - Wikimedia Commons: 49A - Torre Sabea, Gallipoli.jpg, 49B - Torre Sabea.jpg,
    Gallipoli-torre-sabea.jpg (CC BY-SA 4.0), Torre Sabea di Rivabella, 2025.jpg (CC0)
  - gallipolinelsalento.it/torre-sabea/
Fonti e stime: Tools/sorgenti/torresabea_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torresabea_torre"
m = tc.materiali("tsab_", {
    "PO": (0.71, 0.67, 0.60),       # pietra grigio-beige rugosa (foto 49A/49B/10)
    "PE": (0.67, 0.63, 0.56),       # tono appena più scuro
    "PI": (0.75, 0.70, 0.62),       # coronamento e conci angolari più chiari
    "PN": (0.74, 0.68, 0.56),       # fondo interno chiaro/dorato delle caditoie (foto 49B/10)
    "PC": (0.72, 0.67, 0.59),
    "PR": (0.73, 0.68, 0.60),
    "MO": (0.66, 0.62, 0.55),       # cordone torico superiore e parapetto rustico
    "SC": (0.68, 0.64, 0.57),       # cornici e soglie
    "CI": (0.68, 0.63, 0.55),       # garitta superiore in pietra rustica
    "SL": (0.64, 0.59, 0.51),       # terrazzo
    "LA": (0.65, 0.60, 0.52),       # cresta rustica del parapetto
    "SE": (0.74, 0.70, 0.62),       # muretto a secco chiaro calcareo (foto 49A)
    "BU": (0.12, 0.14, 0.18),       # interno scuro
    "LE": (0.12, 0.22, 0.44),       # infissi/porta blu scuro caratteristici (foto 49A/49B/05)
    "FE": (0.28, 0.30, 0.33),
    "VI": (0.19, 0.29, 0.12),       # macchia mediterranea scura
    "VF": (0.31, 0.43, 0.19),       # foglie/agavi soleggiate
    "RO": (0.76, 0.73, 0.67),
    "CE": (0.66, 0.63, 0.57),
    "BI": (0.84, 0.81, 0.76),
    "SD": (0.60, 0.54, 0.45),
    "CO": (0.74, 0.69, 0.61),
    "VE": (0.34, 0.43, 0.18),
    "GH": (0.72, 0.68, 0.60),
    "TE": (0.58, 0.46, 0.33),
    "RS": (0.48, 0.43, 0.16),
    "RF": (0.75, 0.66, 0.18),
})

H_BASE = 4.90       # ~9,8 m per lato
H_NECK = 4.05       # ~8,1 m sotto le caditoie
H_TOP = 4.30        # ~8,60 m al cordone torico (aggetto reale ~0,25 m misurato su misure_10_archi.png)
Z_NECK = 6.95       # base dei mensoloni
Z_ARCH_TOP = 8.95   # chiave degli archi
Z_TOR_BOT = 9.18    # base del cordone torico superiore
Z_TOR_TOP = 9.48    # cima del cordone torico
Z_PAR_TOP = 10.12   # parapetto rustico basso


def h_scarpa(z):
    t = max(0.0, min(1.0, z / Z_NECK))
    return H_BASE + (H_NECK - H_BASE) * t


def h_contro(z):
    t = max(0.0, min(1.0, (z - Z_NECK) / (Z_TOR_BOT - Z_NECK)))
    return H_NECK + (H_TOP - H_NECK) * t


def quad_face(mat, p0, p1, p2, p3, thick=0.0, nrm=(0, 0, -1)):
    if thick <= 0.0:
        kit.add(mat, [kit.P(*p0), kit.P(*p1), kit.P(*p2), kit.P(*p3)], [[0, 1, 2, 3]])
        return
    nx, ny, nz = nrm
    q0 = (p0[0] + nx * thick, p0[1] + ny * thick, p0[2] + nz * thick)
    q1 = (p1[0] + nx * thick, p1[1] + ny * thick, p1[2] + nz * thick)
    q2 = (p2[0] + nx * thick, p2[1] + ny * thick, p2[2] + nz * thick)
    q3 = (p3[0] + nx * thick, p3[1] + ny * thick, p3[2] + nz * thick)
    v = [kit.P(*p0), kit.P(*p1), kit.P(*p2), kit.P(*p3),
         kit.P(*q0), kit.P(*q1), kit.P(*q2), kit.P(*q3)]
    faces = [
        [0, 1, 2, 3], [5, 4, 7, 6],
        [0, 4, 5, 1], [1, 5, 6, 2],
        [2, 6, 7, 3], [3, 7, 4, 0],
    ]
    kit.add(mat, v, faces)


def rot_pt(x, z, d, k):
    if k == 0:
        return (x, z, d)
    if k == 1:
        return (-d, z, x)
    if k == 2:
        return (-x, z, -d)
    return (d, z, -x)


def add_lato_caditoie(k):
    """Coronamento controscarpato con 3 caditoie ad arco e 4 mensoloni puliti per lato."""
    xs = [-H_NECK, -1.33, 1.33, H_NECK]
    for idx in range(4):
        xc = xs[idx]
        if idx == 0:
            xa, xb = -H_NECK, -H_NECK + 0.61
            xat, xbt = -H_TOP, -H_TOP + 1.37
        elif idx == 3:
            xa, xb = H_NECK - 0.61, H_NECK
            xat, xbt = H_TOP - 1.37, H_TOP
        else:
            # Misure reali da misure_10_archi.png (65,5 px/m):
            # base pilastro ~0,62 m (±0,31), cima pilastro ~1,38 m (±0,69)
            xa, xb = xc - 0.31, xc + 0.31
            xat, xbt = xc * 1.03 - 0.69, xc * 1.03 + 0.69
        n_liv = 6
        for j in range(n_liv):
            za = Z_NECK + (Z_TOR_BOT - Z_NECK) * j / n_liv
            zb = Z_NECK + (Z_TOR_BOT - Z_NECK) * (j + 1) / n_liv
            ta, tb = j / n_liv, (j + 1) / n_liv
            da, db = -h_contro(za), -h_contro(zb)
            x0a, x1a = xa + (xat - xa) * ta, xb + (xbt - xb) * ta
            x0b, x1b = xa + (xat - xa) * tb, xb + (xbt - xb) * tb
            d_in = -(H_NECK - 0.05)
            v = [
                kit.P(*rot_pt(x0a, za, da, k)), kit.P(*rot_pt(x1a, za, da, k)),
                kit.P(*rot_pt(x1b, zb, db, k)), kit.P(*rot_pt(x0b, zb, db, k)),
                kit.P(*rot_pt(x0a, za, d_in, k)), kit.P(*rot_pt(x1a, za, d_in, k)),
                kit.P(*rot_pt(x1b, zb, d_in, k)), kit.P(*rot_pt(x0b, zb, d_in, k)),
            ]
            faces = [
                [0, 1, 2, 3], [5, 4, 7, 6],
                [0, 4, 7, 3], [1, 2, 6, 5],
                [3, 7, 6, 2], [0, 1, 5, 4],
            ]
            kit.add(m.PI, v, faces)

    for xc in (-2.38, 0.0, 2.38):
        # Misure reali arco: cima ~1,12 m (r_ax = 0,56 m), si allarga fino a ~1,98 m alla base
        r_ax = 0.56
        z_spring = 8.32
        z_rise = Z_ARCH_TOP - z_spring
        n_a = 14
        for i in range(n_a):
            t0 = math.pi * i / n_a
            t1 = math.pi * (i + 1) / n_a
            x0, x1 = xc - r_ax * math.cos(t0), xc - r_ax * math.cos(t1)
            z0, z1 = z_spring + z_rise * math.sin(t0), z_spring + z_rise * math.sin(t1)
            d0, d1 = -h_contro(z0), -h_contro(z1)
            d_top = -H_TOP
            d_in = -(H_NECK - 0.05)
            v = [
                kit.P(*rot_pt(x0, z0, d0, k)), kit.P(*rot_pt(x1, z1, d1, k)),
                kit.P(*rot_pt(x1, Z_TOR_BOT, d_top, k)), kit.P(*rot_pt(x0, Z_TOR_BOT, d_top, k)),
                kit.P(*rot_pt(x0, z0, d_in, k)), kit.P(*rot_pt(x1, z1, d_in, k)),
                kit.P(*rot_pt(x1, Z_TOR_BOT, d_in, k)), kit.P(*rot_pt(x0, Z_TOR_BOT, d_in, k)),
            ]
            faces = [
                [0, 1, 2, 3], [5, 4, 7, 6],
                [0, 4, 7, 3], [1, 2, 6, 5],
                [3, 7, 6, 2], [0, 1, 5, 4],
            ]
            kit.add(m.PI, v, faces)


def add_finestra(k, x0, x1, z0, z1, mat_fondo=None, infisso_blu=True):
    """Finestra/porta incorniciata con infisso blu scuro tipico di Torre Sabea."""
    bu = mat_fondo or m.BU
    da, db = -h_scarpa(z0), -h_scarpa(z1)
    quad_face(bu, rot_pt(x0, z0, da - 0.04, k), rot_pt(x1, z0, da - 0.04, k),
              rot_pt(x1, z1, db - 0.04, k), rot_pt(x0, z1, db - 0.04, k),
              thick=0.06, nrm=rot_pt(0, 0, 1, k))
    if infisso_blu:
        cw = 0.08
        for fx0, fx1, fz0, fz1 in (
            (x0, x0 + cw, z0, z1),
            (x1 - cw, x1, z0, z1),
            (x0, x1, z0, z0 + cw),
            (x0, x1, z1 - cw, z1),
        ):
            fa, fb = -h_scarpa(fz0), -h_scarpa(fz1)
            quad_face(m.LE, rot_pt(fx0, fz0, fa - 0.07, k), rot_pt(fx1, fz0, fa - 0.07, k),
                      rot_pt(fx1, fz1, fb - 0.07, k), rot_pt(fx0, fz1, fb - 0.07, k),
                      thick=0.05, nrm=rot_pt(0, 0, 1, k))


def costruisci_torre():
    caso = random.Random(1575)

    # 1. Corpo tronco-piramidale continuo (unico materiale PO, niente righe orizzontali)
    n_liv = 6
    for j in range(n_liv):
        za = -0.35 + (Z_NECK + 0.35) * j / n_liv
        zb = -0.35 + (Z_NECK + 0.35) * (j + 1) / n_liv
        ha, hb = h_scarpa(za), h_scarpa(zb)
        v = [
            kit.P(-ha, za, -ha), kit.P(ha, za, -ha), kit.P(ha, za, ha), kit.P(-ha, za, ha),
            kit.P(-hb, zb, -hb), kit.P(hb, zb, -hb), kit.P(hb, zb, hb), kit.P(-hb, zb, hb),
        ]
        faces = [
            [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7],
            [4, 5, 6, 7], [3, 2, 1, 0],
        ]
        kit.add(m.PO, v, faces)

    # Nucleo interno superiore in tufo chiaro dorato quasi a filo muro (archi meno scavati, foto 49B)
    kit.box(m.PN, -H_NECK + 0.02, H_NECK - 0.02, Z_NECK - 0.05, Z_TOR_BOT - 0.02, -H_NECK + 0.02, H_NECK - 0.02)

    # 2. Coronamento controscarpato con 3 caditoie ad arco per lato
    for k in range(4):
        add_lato_caditoie(k)

    # 3. Cordone torico continuo superiore (caratteristico di Torre Sabea, sopra le caditoie)
    kit.box(m.MO, -H_TOP - 0.14, H_TOP + 0.14, Z_TOR_BOT, Z_TOR_TOP, -H_TOP - 0.14, H_TOP + 0.14)
    kit.box(m.SC, -H_TOP - 0.09, H_TOP + 0.09, Z_TOR_TOP, Z_TOR_TOP + 0.08, -H_TOP - 0.09, H_TOP + 0.09)

    # 4. Parapetto rustico basso sopra il cordone (z = Z_TOR_TOP .. Z_PAR_TOP)
    kit.box(m.LA, -H_TOP, H_TOP, Z_TOR_TOP, Z_PAR_TOP, -H_TOP, H_TOP)
    kit.box(m.SL, -H_TOP + 0.50, H_TOP - 0.50, Z_PAR_TOP + 0.01, Z_PAR_TOP + 0.09, -H_TOP + 0.50, H_TOP - 0.50)

    # 5. Alta garitta/torretta angolare in pietra rustica + camino/comignolo addossato (foto 49A/49B/05/10)
    kit.box(m.CI, 0.55, 4.35, Z_PAR_TOP - 0.05, 12.15, -4.35, -0.55)
    kit.box(m.LA, 0.55, 4.35, 12.15, 12.35, -4.35, -0.55)
    # Piccole finestrelle nella garitta
    kit.box(m.BU, 2.25, 2.75, 11.15, 11.68, -4.42, -4.28)
    kit.box(m.BU, 4.28, 4.42, 11.05, 11.62, -2.75, -2.25)
    # Comignolo/torrino del camino appena più alto sul retro della garitta (foto 01/05/10)
    kit.box(m.CI, 1.35, 2.75, 12.15, 12.88, -1.65, -0.55)
    kit.box(m.SC, 1.30, 2.80, 12.88, 12.98, -1.70, -0.50)

    # 6. Porte e finestre con infissi blu scuro (foto 49A/49B/05/10)
    # Porta bassa lato k=1 (sinistra in 49A)
    add_finestra(1, -0.56, 0.56, 0.0, 2.15, mat_fondo=m.LE, infisso_blu=True)
    # Finestrella alta verticale e finestrino basso lato k=1
    add_finestra(1, -0.35, 0.35, 5.25, 6.72, mat_fondo=m.BU, infisso_blu=True)
    add_finestra(1, 0.92, 1.38, 4.88, 5.65, mat_fondo=m.BU, infisso_blu=True)
    # Finestrella quadrata centrale sugli altri 3 lati
    for k in (0, 2, 3):
        add_finestra(k, -0.44, 0.44, 5.65, 6.68, mat_fondo=m.BU, infisso_blu=True)

    # 7. Muretto a secco calcareo sul davanti (-Y) e fascia continua di macchia mediterranea (foto 49A/49B)
    kit.box(m.SE, -7.8, 7.8, -0.25, 0.95, -7.95, -7.35)
    kit.box(m.PI, -7.85, 7.85, 0.95, 1.06, -8.00, -7.30)
    for i in range(18):
        x = -6.8 + i * (13.6 / 17.0) + caso.uniform(-0.20, 0.20)
        d = -6.25 + caso.uniform(-0.35, 0.45)
        tc.cespo(m, x, d, caso.uniform(0.85, 1.35), caso.uniform(0.95, 1.75), 3500 + i,
                 foglie=38, z0=0.05, scuro=m.VI, chiaro=m.VF)
    for i in range(22):
        ang = -35.0 + i * (250.0 / 21.0) + caso.uniform(-3.0, 3.0)
        rr = H_BASE + 1.05 + caso.uniform(-0.18, 0.35)
        cx, cd = rr * math.cos(math.radians(ang)), rr * math.sin(math.radians(ang))
        tc.cespo(m, cx, cd, caso.uniform(0.92, 1.38), caso.uniform(0.75, 1.35), 3600 + i,
                 foglie=36, z0=0.04, scuro=m.VI, chiaro=m.VF)


def costruisci():
    costruisci_torre()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PI, m.PN, m.MO, m.CI, m.LA, m.SL, m.SE))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(
            ob, occhi=[(x, y, 1.7) for x in (-18, 0, 18) for y in (-18, 0, 18) if (x or y)] + [(0, 0, 16)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci_fini = ("conci", 128, 12, 6, 0.04, 0.0025, 0.06)
    img = scultura.pietre_texture("torresabea_", 1575, {
        m.PO: rumore(0.11, 0.022), m.PE: rumore(0.11, 0.022),
        m.PI: conci_fini, m.PN: rumore(0.08, 0.014),
        m.PC: rumore(0.09, 0.016), m.PR: rumore(0.09, 0.016),
        m.MO: rumore(0.10, 0.018), m.SC: rumore(0.09, 0.015), m.CI: rumore(0.12, 0.022),
        m.SL: rumore(0.09, 0.015), m.LA: rumore(0.14, 0.026), m.SE: rumore(0.14, 0.026),
        m.BU: rumore(0.04, 0.0), m.LE: rumore(0.08, 0.010), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.18, 0.03), m.VF: rumore(0.16, 0.0), m.RO: rumore(0.12, 0.020),
        m.CE: rumore(0.08, 0.012), m.BI: rumore(0.05, 0.008), m.SD: rumore(0.12, 0.018),
        m.CO: rumore(0.08, 0.014), m.VE: rumore(0.15, 0.020), m.GH: rumore(0.12, 0.016),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
