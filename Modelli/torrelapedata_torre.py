"""
Torre San Giovanni la Pedata (Gallipoli, località Lido San Giovanni, XVI-XVII sec.):
torre costiera integra a pianta quadrata (10,40 m di lato alla base), con corpo inferiore
tronco-piramidale in conci caldi di carparo, coronamento controscarpato sorretto da
quattro grossi mensoloni con tre profonde caditoie ad arco per ogni lato, parapetto
dritto con cornice superiore, piccola garitta quadrata in un angolo del terrazzo,
porta al piano terra, finestrella centrale su ogni lato e tre paracarri cubici sul piazzale.

    blender -b Modelli/torrelapedata_torre.blend --python Modelli/torrelapedata_torre.py [-- bozza]
    blender -b Modelli/torrelapedata_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti (foto reali fuori dal repo + 4 fonti scritte):
  - Wikimedia Commons: Torre_san_giovanni_la_pedata_alba.jpg (CC0)
  - gallipolinelsalento.it/torre-san-giovanni-la-pedata/
  - Wikipedia, torricostieredelsalento.com, CartApulia (Regione Puglia)
Fonti e stime: Tools/sorgenti/torrelapedata_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torrelapedata_torre"
m = tc.materiali("tlpd_", {
    "PO": (0.79, 0.70, 0.58),       # carparo caldo dorato-rosato (foto gallipolinelsalento)
    "PE": (0.75, 0.66, 0.54),       # velatura calda appena più vissuta
    "PI": (0.83, 0.74, 0.61),       # conci chiari restaurati del coronamento e paracarri
    "PN": (0.58, 0.49, 0.40),       # ombra calda dentro i sottarchi delle caditoie
    "PC": (0.76, 0.67, 0.55),
    "PR": (0.80, 0.71, 0.59),
    "MO": (0.72, 0.63, 0.52),       # cordone/listello sotto i mensoloni
    "SC": (0.71, 0.62, 0.51),       # copertine, soglie e cornici
    "CI": (0.81, 0.72, 0.60),       # conci della garitta sul terrazzo
    "SL": (0.68, 0.61, 0.51),       # terrazzo superiore
    "LA": (0.64, 0.57, 0.48),
    "SE": (0.75, 0.67, 0.57),
    "BU": (0.12, 0.12, 0.13),       # interno scuro porta/finestre
    "LE": (0.24, 0.18, 0.13),       # porta/infisso
    "FE": (0.68, 0.58, 0.42),       # corrimano chiaro metallico sul terrazzo
    "VI": (0.18, 0.28, 0.12),
    "VF": (0.28, 0.40, 0.16),
    "RO": (0.78, 0.74, 0.68),
    "CE": (0.70, 0.66, 0.59),
    "BI": (0.85, 0.82, 0.76),
    "SD": (0.62, 0.55, 0.46),
    "CO": (0.76, 0.71, 0.63),
    "VE": (0.34, 0.43, 0.18),
    "GH": (0.74, 0.70, 0.62),
    "TE": (0.62, 0.48, 0.34),
    "RS": (0.48, 0.43, 0.16),
    "RF": (0.75, 0.66, 0.18),
})

H_BASE = 5.20       # 10,40 m per lato (De Salve / Torri Costiere del Salento)
H_NECK = 4.25       # 8,50 m al collo sotto le caditoie
H_TOP = 4.82        # 9,64 m al filo esterno del coronamento
Z_NECK = 7.25       # quota base delle piombatoie/caditoie
Z_ARCH_TOP = 9.35   # chiave degli archi delle 3 caditoie
Z_COR_TOP = 9.68    # cima del coronamento controscarpato
Z_PAR_TOP = 10.68   # cima del parapetto dritto


def h_scarpa(z):
    t = max(0.0, min(1.0, z / Z_NECK))
    return H_BASE + (H_NECK - H_BASE) * t


def h_contro(z):
    t = max(0.0, min(1.0, (z - Z_NECK) / (Z_COR_TOP - Z_NECK)))
    return H_NECK + (H_TOP - H_NECK) * t


def quad_face(mat, p0, p1, p2, p3, thick=0.0, nrm=(0, 0, -1)):
    """Crea una faccia solida (se thick > 0) o un quad piatto."""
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
    """Ruota il punto sul lato -d di k * 90° attorno al centro."""
    if k == 0:
        return (x, z, d)
    if k == 1:
        return (-d, z, x)
    if k == 2:
        return (-x, z, -d)
    return (d, z, -x)


def rot_vec(vx, vz, vd, k):
    return rot_pt(vx, vz, vd, k)


def add_lato_caditoie(k, caso):
    """Costruisce il coronamento controscarpato con 3 profondi archi e 4 mensoloni su un lato."""
    # Quattro mensoloni/spigoli triangolari che reggono le 3 caditoie ad arco
    xs = [-H_NECK, -1.42, 1.42, H_NECK]
    ws = [0.68, 0.56, 0.56, 0.68]  # mezze larghezze alla base (angoli più larghi)
    for idx in range(4):
        xc = xs[idx]
        hw = ws[idx]
        if idx == 0:
            xa, xb = -H_NECK, -H_NECK + 1.02
            xat, xbt = -H_TOP, -H_TOP + 1.18
        elif idx == 3:
            xa, xb = H_NECK - 1.02, H_NECK
            xat, xbt = H_TOP - 1.18, H_TOP
        else:
            xa, xb = xc - hw, xc + hw
            xat, xbt = xc * 1.04 - hw * 0.62, xc * 1.04 + hw * 0.62

        # Pilastro/mensolone a sezione trapezoidale che sporge da H_NECK a H_TOP
        n_liv = 6
        for j in range(n_liv):
            za = Z_NECK + (Z_COR_TOP - Z_NECK) * j / n_liv
            zb = Z_NECK + (Z_COR_TOP - Z_NECK) * (j + 1) / n_liv
            ta = j / n_liv
            tb = (j + 1) / n_liv
            da = -h_contro(za)
            db = -h_contro(zb)
            x0a, x1a = xa + (xat - xa) * ta, xb + (xbt - xb) * ta
            x0b, x1b = xa + (xat - xa) * tb, xb + (xbt - xb) * tb
            d_in = -(H_NECK - 0.34)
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

        # Listello/mensola aggettante alla base del pilastro
        d0 = -H_NECK - 0.14
        d1 = -H_NECK + 0.18
        v = [
            kit.P(*rot_pt(xa, Z_NECK - 0.16, d0, k)), kit.P(*rot_pt(xb, Z_NECK - 0.16, d0, k)),
            kit.P(*rot_pt(xb, Z_NECK, d0, k)), kit.P(*rot_pt(xa, Z_NECK, d0, k)),
            kit.P(*rot_pt(xa, Z_NECK - 0.16, d1, k)), kit.P(*rot_pt(xb, Z_NECK - 0.16, d1, k)),
            kit.P(*rot_pt(xb, Z_NECK, d1, k)), kit.P(*rot_pt(xa, Z_NECK, d1, k)),
        ]
        faces = [
            [0, 1, 2, 3], [5, 4, 7, 6],
            [0, 4, 7, 3], [1, 2, 6, 5],
            [3, 7, 6, 2], [0, 1, 5, 4],
        ]
        kit.add(m.MO, v, faces)

    # Tre archi ciechi/piombatoie tra i quattro mensoloni (sottarco pulito e profondo)
    for xc in (-2.42, 0.0, 2.42):
        r_ax = 0.88
        z_spring = 8.40
        z_rise = Z_ARCH_TOP - z_spring
        n_a = 14
        for i in range(n_a):
            t0 = math.pi * i / n_a
            t1 = math.pi * (i + 1) / n_a
            x0 = xc - r_ax * math.cos(t0)
            x1 = xc - r_ax * math.cos(t1)
            z0 = z_spring + z_rise * math.sin(t0)
            z1 = z_spring + z_rise * math.sin(t1)
            d0 = -h_contro(z0)
            d1 = -h_contro(z1)
            d_top = -H_TOP
            d_in = -(H_NECK - 0.34)
            # Vela piena sopra l'arco fino a Z_COR_TOP
            v = [
                kit.P(*rot_pt(x0, z0, d0, k)), kit.P(*rot_pt(x1, z1, d1, k)),
                kit.P(*rot_pt(x1, Z_COR_TOP, d_top, k)), kit.P(*rot_pt(x0, Z_COR_TOP, d_top, k)),
                kit.P(*rot_pt(x0, z0, d_in, k)), kit.P(*rot_pt(x1, z1, d_in, k)),
                kit.P(*rot_pt(x1, Z_COR_TOP, d_in, k)), kit.P(*rot_pt(x0, Z_COR_TOP, d_in, k)),
            ]
            faces = [
                [0, 1, 2, 3], [5, 4, 7, 6],
                [0, 4, 7, 3], [1, 2, 6, 5],
                [3, 7, 6, 2], [0, 1, 5, 4],
            ]
            kit.add(m.PI, v, faces)


def add_finestra(k, x0, x1, z0, z1, mat_fondo=None):
    """Finestra o porta incassata e incorniciata su una delle facce scarpate."""
    bu = mat_fondo or m.BU
    da = -h_scarpa(z0)
    db = -h_scarpa(z1)
    # Fondo scuro appena sporgente dal filo (+0.04) dentro cornice (+0.14)
    quad_face(bu, rot_pt(x0, z0, da - 0.04, k), rot_pt(x1, z0, da - 0.04, k),
              rot_pt(x1, z1, db - 0.04, k), rot_pt(x0, z1, db - 0.04, k),
              thick=0.06, nrm=rot_vec(0, 0, 1, k))
    # Cornice in pietra
    cw = 0.14
    for fx0, fx1, fz0, fz1 in (
        (x0 - cw, x0, z0 - cw, z1 + cw),
        (x1, x1 + cw, z0 - cw, z1 + cw),
        (x0 - cw, x1 + cw, z0 - cw, z0),
        (x0 - cw, x1 + cw, z1, z1 + cw),
    ):
        fa = -h_scarpa(fz0)
        fb = -h_scarpa(fz1)
        quad_face(m.SC, rot_pt(fx0, fz0, fa - 0.12, k), rot_pt(fx1, fz0, fa - 0.12, k),
                  rot_pt(fx1, fz1, fb - 0.12, k), rot_pt(fx0, fz1, fb - 0.12, k),
                  thick=0.18, nrm=rot_vec(0, 0, 1, k))


def costruisci_torre():
    caso = random.Random(1608)

    # 1. Corpo tronco-piramidale solido (z = -0.35 .. Z_NECK) in conci caldi
    n_liv = 8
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

    # Nucleo interno superiore arretrato dietro le caditoie (ombra pulita e profonda)
    kit.box(m.PN, -H_NECK + 0.28, H_NECK - 0.28, Z_NECK - 0.05, Z_COR_TOP - 0.02, -H_NECK + 0.28, H_NECK - 0.28)
    # Listello continuo sottile sotto le caditoie su tutto il giro
    kit.box(m.MO, -H_NECK - 0.07, H_NECK + 0.07, Z_NECK - 0.14, Z_NECK, -H_NECK - 0.07, H_NECK + 0.07)

    # 2. Coronamento controscarpato con 3 caditoie ad arco per lato (12 totali)
    for k in range(4):
        add_lato_caditoie(k, caso)

    # 3. Parapetto superiore dritto + cornice sommitale (z = Z_COR_TOP .. Z_PAR_TOP)
    kit.box(m.PI, -H_TOP, H_TOP, Z_COR_TOP, Z_PAR_TOP, -H_TOP, H_TOP)
    kit.box(m.SC, -H_TOP - 0.08, H_TOP + 0.08, Z_PAR_TOP, Z_PAR_TOP + 0.12, -H_TOP - 0.08, H_TOP + 0.08)
    # Incasso piatto del terrazzo appena sotto il bordo
    kit.box(m.SL, -H_TOP + 0.52, H_TOP - 0.52, Z_PAR_TOP + 0.02, Z_PAR_TOP + 0.14, -H_TOP + 0.52, H_TOP - 0.52)

    # 4. Piccola garitta quadrata a gradone nell'angolo sinistro sul terrazzo (foto 01 e 02)
    kit.box(m.CI, 0.85, 4.30, Z_PAR_TOP + 0.08, 11.58, -4.30, -1.05)
    kit.box(m.CI, 0.35, 0.85, Z_PAR_TOP + 0.08, 11.22, -4.30, -1.85)
    kit.box(m.SC, 0.78, 4.37, 11.58, 11.68, -4.37, -0.98)
    # Ringhierina bassa metallica chiara e sottile sull'altro lato del terrazzo (foto 02)
    kit.box(m.FE, -4.35, 0.32, Z_PAR_TOP + 0.42, Z_PAR_TOP + 0.48, -4.34, -4.28)
    for px in (-4.30, -2.75, -1.20, 0.25):
        kit.box(m.FE, px - 0.03, px + 0.03, Z_PAR_TOP + 0.10, Z_PAR_TOP + 0.44, -4.34, -4.28)

    # 5. Porta al piano terra (lato ingresso k=0, -Y) e finestrella centrale slanciata su ogni lato
    add_finestra(0, -0.52, 0.52, 0.02, 2.30, mat_fondo=m.BU)
    da_p = -h_scarpa(0.02)
    db_p = -h_scarpa(1.82)
    quad_face(m.LE, (-0.44, 0.04, da_p - 0.05), (0.44, 0.04, da_p - 0.05),
              (0.44, 1.82, db_p - 0.05), (-0.44, 1.82, db_p - 0.05),
              thick=0.05, nrm=(0, 0, 1))
    # Piccolo cartello informativo chiaro sul lato interno della porta (foto 02)
    quad_face(m.BI, (-0.30, 1.05, -h_scarpa(1.05) - 0.08), (0.30, 1.05, -h_scarpa(1.05) - 0.08),
              (0.30, 1.55, -h_scarpa(1.55) - 0.08), (-0.30, 1.55, -h_scarpa(1.55) - 0.08),
              thick=0.02, nrm=(0, 0, 1))
    for k in range(4):
        add_finestra(k, -0.42, 0.42, 5.10, 6.32, mat_fondo=m.BU)

    # 6. Tre paracarri cubici chiari più bassi e distanziati sul piazzale (foto 01 e 02)
    for px in (-4.05, 0.0, 4.05):
        kit.box(m.PI, px - 0.38, px + 0.38, -0.10, 0.64, -7.35, -6.58)
        kit.box(m.SC, px - 0.40, px + 0.40, 0.62, 0.69, -7.38, -6.55)


def costruisci():
    costruisci_torre()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.PN, m.CI, m.SC, m.SL))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(
            ob, occhi=[(x, y, 1.7) for x in (-18, 0, 18) for y in (-18, 0, 18) if (x or y)] + [(0, 0, 16)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci_fini = ("conci", 128, 12, 6, 0.035, 0.006, 0.05)
    img = scultura.pietre_texture("torrelapedata_", 1608, {
        m.PO: rumore(0.09, 0.018), m.PE: rumore(0.10, 0.020),
        m.PI: conci_fini, m.PN: rumore(0.10, 0.016),
        m.PC: rumore(0.08, 0.014), m.PR: rumore(0.08, 0.014),
        m.MO: rumore(0.08, 0.014), m.SC: rumore(0.08, 0.014), m.CI: conci_fini,
        m.SL: rumore(0.08, 0.014), m.LA: rumore(0.10, 0.016), m.SE: rumore(0.08, 0.014),
        m.BU: rumore(0.04, 0.0), m.LE: rumore(0.10, 0.010), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.18, 0.03), m.VF: rumore(0.16, 0.0), m.RO: rumore(0.12, 0.020),
        m.CE: rumore(0.08, 0.012), m.BI: rumore(0.05, 0.008), m.SD: rumore(0.12, 0.018),
        m.CO: rumore(0.08, 0.014), m.VE: rumore(0.15, 0.020), m.GH: rumore(0.12, 0.016),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
