"""
Torre Suda (Racale, XVI sec.): torre costiera circolare integra e ben conservata,
con zoccolo scarpato fino al cordone torico, tamburo cilindrico intonacato chiaro caldo,
corona fitta di piccoli beccatelli, parapetto circolare più alto sul lato d'ingresso,
garitta/casetta di vedetta poligonale in conci di pietra leccese in cima, caditoia a
mensola sul fianco sinistro e lunga scala esterna ad arco rampante con parapetti pieni.

    blender -b Modelli/torresuda_torre.blend --python Modelli/torresuda_torre.py [-- bozza]
    blender -b Modelli/torresuda_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti (8 foto reali da Wikimedia Commons, tenute solo fuori dal repo):
  - Category:Torre Suda (Torre Suda, Racale): 46A, 46B, L07 886, L07 887,
    Torre Suda - Racale.jpg, Torre suda.JPG, Torre Suda.jpg, Torre suda.jpg
Fonti e stime: Tools/sorgenti/torresuda_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torresuda_torre"
m = tc.materiali("tsud_", {
    "PO": (0.80, 0.74, 0.65),       # intonaco calcareo chiaro caldo (foto 03/04/07)
    "PE": (0.76, 0.70, 0.61),       # velatura appena più scura
    "PI": (0.83, 0.78, 0.69),       # pietra chiara gradini e copertina
    "PN": (0.72, 0.65, 0.56),       # tono più scuro sotto cornicione / ombre
    "PC": (0.75, 0.67, 0.57),
    "PR": (0.78, 0.70, 0.59),
    "MO": (0.70, 0.65, 0.56),       # cordone torico e beccatelli
    "SC": (0.68, 0.62, 0.52),       # gradini, soglia, caditoia
    "CI": (0.73, 0.65, 0.53),       # conci caldi pietra leccese (garitta e stipiti)
    "SL": (0.66, 0.61, 0.53),       # terrazzo superiore
    "LA": (0.64, 0.58, 0.49),
    "SE": (0.77, 0.71, 0.62),
    "BU": (0.11, 0.09, 0.08),       # vani scuri (porte, finestre, cannoniere)
    "LE": (0.28, 0.19, 0.12),       # portone ligneo
    "FE": (0.30, 0.30, 0.31),
    "VI": (0.17, 0.28, 0.11),       # macchia verde scura
    "VF": (0.28, 0.42, 0.17),       # cespugli soleggiati
    "RO": (0.78, 0.75, 0.69),
    "CE": (0.70, 0.66, 0.59),
    "BI": (0.86, 0.83, 0.78),
    "SD": (0.62, 0.55, 0.46),
    "CO": (0.76, 0.71, 0.63),
    "VE": (0.34, 0.43, 0.18),
    "GH": (0.74, 0.70, 0.62),
    "TE": (0.62, 0.48, 0.34),
    "RS": (0.48, 0.43, 0.16),
    "RF": (0.75, 0.66, 0.18),
})

R_BASE = 5.85
R_CORD = 4.95
R_TAMB = 4.95
Z_CORD = 4.65
Z_TOR_TOP = 5.02
Z_BECC_BOT = 8.95
Z_BECC_TOP = 9.28
Z_PAR_LOW = 10.30
Z_PAR_HIGH = 11.15
N_SEG = 72


def p_cyl(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def r_scarpa(z):
    t = max(0.0, min(1.0, z / Z_CORD))
    return R_BASE + (R_CORD - R_BASE) * t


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


def add_curved_band(mat, a0, a1, r_in, r_out, z0, z1, step=3.5, top=True, bot=True, side0=True, side1=True):
    """Fascia curva suddivisa (step <= 4°) che segue il cilindro senza venir bucata dal muro."""
    n = max(1, int(math.ceil(abs(a1 - a0) / step)))
    for k in range(n):
        aa = a0 + (a1 - a0) * k / n
        ab = a0 + (a1 - a0) * (k + 1) / n
        add_quad_ring(mat, aa, ab, r_out, r_out, r_in, r_in, z0, z1,
                      top=top, bot=bot, side0=(side0 and k == 0), side1=(side1 and k == n - 1))


def add_apertura_curva(ang_c, half_ang, z0, z1, r_wall, mat_buio=None, mat_corn=None):
    """Apertura curva incorniciata su tamburo cilindrico con fondo BU visibile (+0.04 m)."""
    bu = mat_buio or m.BU
    co = mat_corn or m.CI
    # Fondo scuro appena davanti al filo del muro (+0.04) dentro stipiti (+0.15)
    add_curved_band(bu, ang_c - half_ang, ang_c + half_ang, r_wall - 0.10, r_wall + 0.04, z0, z1, step=3.2)
    # Stipiti e davanzale sporgenti
    add_curved_band(co, ang_c - half_ang - 1.1, ang_c - half_ang, r_wall - 0.05, r_wall + 0.15, z0 - 0.08, z1 + 0.08, step=2.5)
    add_curved_band(co, ang_c + half_ang, ang_c + half_ang + 1.1, r_wall - 0.05, r_wall + 0.15, z0 - 0.08, z1 + 0.08, step=2.5)
    add_curved_band(co, ang_c - half_ang - 1.1, ang_c + half_ang + 1.1, r_wall - 0.05, r_wall + 0.16, z0 - 0.08, z0, step=3.2)
    add_curved_band(co, ang_c - half_ang - 1.1, ang_c + half_ang + 1.1, r_wall - 0.05, r_wall + 0.16, z1, z1 + 0.09, step=3.2)


def add_box_rad(mat, ang_deg, r0, r1, w_half, z0, z1):
    """Scatola solida allineata radialmente rispetto al centro della torre."""
    rad = math.radians(ang_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    px, pd = -sa, ca

    def pt(rr, ww, zz):
        return kit.P(rr * ca + ww * px, zz, rr * sa + ww * pd)

    v = [
        pt(r0, -w_half, z0), pt(r0, w_half, z0), pt(r0, w_half, z1), pt(r0, -w_half, z1),
        pt(r1, -w_half, z0), pt(r1, w_half, z0), pt(r1, w_half, z1), pt(r1, -w_half, z1),
    ]
    faces = [
        [0, 3, 2, 1], [4, 5, 6, 7],
        [0, 1, 5, 4], [2, 3, 7, 6],
        [0, 4, 7, 3], [1, 2, 6, 5],
    ]
    kit.add(mat, v, faces)


def add_scala_rampante():
    """Lunga scala esterna verso -Y con arco a tutto sesto sotto la soglia (foto 02/04/06/07)."""
    x0, x1 = -1.05, 1.05
    pw = 0.38
    d_start = -14.2
    d_end = -4.90
    d_arch0 = -7.65
    d_arch1 = -5.05
    z_top = 4.95
    z_par_add = 0.92
    r_arch = (d_arch1 - d_arch0) * 0.5
    d_ac = (d_arch0 + d_arch1) * 0.5
    z_spring = 2.65

    def z_rampa(d):
        t = (d - d_start) / (d_arch1 - d_start)
        t = max(0.0, min(1.0, t))
        return t * z_top

    # Parapetti pieni inclinati (sinistro e destro) con arco passante sotto la soglia
    n_s = 28
    for sx0, sx1 in ((x0 - pw, x0), (x1, x1 + pw)):
        for i in range(n_s):
            da = d_start + (d_end - d_start) * i / n_s
            db = d_start + (d_end - d_start) * (i + 1) / n_s
            dm = 0.5 * (da + db)
            zt_a = z_rampa(da) + z_par_add
            zt_b = z_rampa(db) + z_par_add
            if d_arch0 < dm < d_arch1:
                dx_a = max(-r_arch, min(r_arch, da - d_ac))
                dx_b = max(-r_arch, min(r_arch, db - d_ac))
                zb_a = z_spring + math.sqrt(max(0.0, r_arch * r_arch - dx_a * dx_a))
                zb_b = z_spring + math.sqrt(max(0.0, r_arch * r_arch - dx_b * dx_b))
            else:
                zb_a = -0.35
                zb_b = -0.35
            v = [
                kit.P(sx0, zb_a, da), kit.P(sx1, zb_a, da),
                kit.P(sx1, zt_a, da), kit.P(sx0, zt_a, da),
                kit.P(sx0, zb_b, db), kit.P(sx1, zb_b, db),
                kit.P(sx1, zt_b, db), kit.P(sx0, zt_b, db),
            ]
            faces = [
                [0, 3, 2, 1], [4, 5, 6, 7],
                [0, 4, 7, 3], [1, 2, 6, 5],
                [3, 7, 6, 2], [0, 1, 5, 4],
            ]
            kit.add(m.PO, v, faces)

    # Sottarco in pietra (soletta curva sopra il vuoto dell'arco)
    for i in range(14):
        da = d_arch0 + (d_arch1 - d_arch0) * i / 14
        db = d_arch0 + (d_arch1 - d_arch0) * (i + 1) / 14
        dx_a = max(-r_arch, min(r_arch, da - d_ac))
        dx_b = max(-r_arch, min(r_arch, db - d_ac))
        zb_a = z_spring + math.sqrt(max(0.0, r_arch * r_arch - dx_a * dx_a))
        zb_b = z_spring + math.sqrt(max(0.0, r_arch * r_arch - dx_b * dx_b))
        zt_a = z_rampa(da)
        zt_b = z_rampa(db)
        v = [
            kit.P(x0, zb_a, da), kit.P(x1, zb_a, da),
            kit.P(x1, zt_a, da), kit.P(x0, zt_a, da),
            kit.P(x0, zb_b, db), kit.P(x1, zb_b, db),
            kit.P(x1, zt_b, db), kit.P(x0, zt_b, db),
        ]
        faces = [
            [0, 3, 2, 1], [4, 5, 6, 7],
            [0, 4, 7, 3], [1, 2, 6, 5],
            [3, 7, 6, 2], [0, 1, 5, 4],
        ]
        kit.add(m.SC, v, faces)

    # Corpo pieno sotto i gradini (prima dell'arco)
    kit.box(m.PO, x0, x1, -0.35, z_rampa(d_arch0), d_start, d_arch0)
    # Pianerottolo davanti alla porta
    kit.box(m.PI, x0, x1, z_top - 0.16, z_top, d_arch1, -4.45)

    # 18 gradini piatti in pietra
    n_grad = 18
    for g in range(n_grad):
        ga = d_start + (d_arch1 - d_start) * g / n_grad
        gb = d_start + (d_arch1 - d_start) * (g + 1) / n_grad
        gz = z_top * (g + 1) / n_grad
        gz0 = z_top * g / n_grad - 0.12
        kit.box(m.PI, x0, x1, max(-0.20, gz0), gz, ga, gb + 0.04)


def costruisci_torre():
    caso = random.Random(1570)

    # 1. Zoccolo scarpato troncoconico (z = -0.35 .. Z_CORD)
    n_liv = 6
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        for j in range(n_liv):
            za = -0.35 + (Z_CORD + 0.35) * j / n_liv
            zb = -0.35 + (Z_CORD + 0.35) * (j + 1) / n_liv
            ra, rb = r_scarpa(za), r_scarpa(zb)
            mat = m.PO if caso.random() < 0.78 else m.PE
            add_quad_ring(mat, a0, a1, ra, rb, ra - 1.25, rb - 1.25, za, zb,
                          top=(j == n_liv - 1), bot=(j == 0))

    # 2. Cordone torico continuo in pietra (z = Z_CORD .. Z_TOR_TOP)
    n_tor = 8
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        for j in range(n_tor):
            t0 = math.pi * j / n_tor
            t1 = math.pi * (j + 1) / n_tor
            za = Z_CORD + (Z_TOR_TOP - Z_CORD) * (j / n_tor)
            zb = Z_CORD + (Z_TOR_TOP - Z_CORD) * ((j + 1) / n_tor)
            ra = R_CORD + 0.22 * math.sin(t0)
            rb = R_CORD + 0.22 * math.sin(t1)
            add_quad_ring(m.MO, a0, a1, ra, rb, R_CORD - 0.55, R_CORD - 0.55, za, zb,
                          top=(j == n_tor - 1), bot=(j == 0))

    # 3. Tamburo cilindrico principale (z = Z_TOR_TOP .. Z_BECC_TOP)
    n_tam = 6
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        for j in range(n_tam):
            za = Z_TOR_TOP + (Z_BECC_TOP - Z_TOR_TOP) * j / n_tam
            zb = Z_TOR_TOP + (Z_BECC_TOP - Z_TOR_TOP) * (j + 1) / n_tam
            mat = m.PO if caso.random() < 0.76 else m.PE
            add_quad_ring(mat, a0, a1, R_TAMB, R_TAMB, R_TAMB - 1.15, R_TAMB - 1.15, za, zb,
                          top=(j == n_tam - 1), bot=(j == 0))

    # 4. Corona di piccoli beccatelli (mensoline radiali fitte su tutto il giro)
    for k in range(48):
        ang = k * (360.0 / 48.0)
        # Salta esattamente sopra la nicchia della porta
        da = ((ang + 90.0 + 180.0) % 360.0) - 180.0
        if abs(da) < 10.5:
            continue
        add_box_rad(m.MO, ang, R_TAMB - 0.08, R_TAMB + 0.17, 0.10, Z_BECC_BOT, Z_BECC_TOP)
        add_box_rad(m.MO, ang, R_TAMB - 0.08, R_TAMB + 0.10, 0.08, Z_BECC_BOT - 0.11, Z_BECC_BOT)

    # 5. Leggero toro/cornice sopra i beccatelli e parapetto circolare (più alto sul lato scala)
    add_curved_band(m.MO, 0.0, 360.0, R_TAMB - 0.35, R_TAMB + 0.12, Z_BECC_TOP, Z_BECC_TOP + 0.12, step=5.0)
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        am = 0.5 * (a0 + a1)
        # Lato ingresso (-165°..-15° circa) ha parapetto rialzato (foto 02/04/05/07)
        da = ((am + 95.0 + 180.0) % 360.0) - 180.0
        z_top_p = Z_PAR_HIGH if abs(da) < 72.0 else Z_PAR_LOW
        mat_p = m.PE if abs(da) < 72.0 else m.PO
        add_quad_ring(mat_p, a0, a1, R_TAMB, R_TAMB, R_TAMB - 0.85, R_TAMB - 0.85,
                      Z_BECC_TOP + 0.12, z_top_p, top=True, bot=False,
                      side0=(abs(da) >= 70.0 and abs(da) <= 74.0), side1=(abs(da) >= 70.0 and abs(da) <= 74.0))

    # 6. Terrazzo superiore piatto
    z_ter = Z_BECC_TOP + 0.05
    r_int = R_TAMB - 0.80
    vc = kit.P(0.0, z_ter, 0.0)
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        kit.add(m.SL, [vc, kit.P(*p_cyl(a1, r_int, z_ter)), kit.P(*p_cyl(a0, r_int, z_ter))], [[0, 1, 2]])

    # 7. Garitta / casetta di vedetta poligonale in pietra leccese in cima (sopra ingresso -Y)
    kit.box(m.CI, -1.95, 1.95, z_ter, 12.65, -4.65, -1.35)
    kit.box(m.SC, -2.02, 2.02, 12.65, 12.78, -4.72, -1.28)
    # Piccola garitta/caditoia frontale sopra la scala (foto 02/04/06/07)
    kit.box(m.CI, -0.68, 0.68, 10.95, 12.35, -5.05, -4.55)
    kit.box(m.BU, -0.34, 0.34, 11.45, 12.02, -5.11, -4.92)
    kit.box(m.SC, -0.46, 0.46, 11.35, 11.45, -5.14, -4.90)
    kit.box(m.SC, -0.46, 0.46, 12.02, 12.14, -5.14, -4.90)

    # 8. Caditoia aggettante a mensola sul fianco sinistro guardando la porta (-58°, foto 02/04/06/07)
    ang_cad = -58.0
    add_box_rad(m.CI, ang_cad, R_TAMB - 0.15, R_TAMB + 0.52, 0.58, 9.25, 10.22)
    add_box_rad(m.SC, ang_cad - 4.2, R_TAMB - 0.10, R_TAMB + 0.48, 0.13, 8.85, 9.25)
    add_box_rad(m.SC, ang_cad + 4.2, R_TAMB - 0.10, R_TAMB + 0.48, 0.13, 8.85, 9.25)

    # 9. Porta levatoia alta al primo piano sopra la scala (ang = -90°)
    # Nicchia alta incassata (porta scura in legno + sopra lunetta in ombra)
    add_curved_band(m.BU, -98.5, -81.5, R_TAMB - 0.10, R_TAMB + 0.04, 5.05, 7.65, step=3.0)
    add_curved_band(m.LE, -97.0, -83.0, R_TAMB - 0.06, R_TAMB + 0.06, 5.02, 6.42, step=3.0)
    add_curved_band(m.CI, -100.2, -98.5, R_TAMB - 0.06, R_TAMB + 0.16, 4.95, 7.78, step=2.0)
    add_curved_band(m.CI, -81.5, -79.8, R_TAMB - 0.06, R_TAMB + 0.16, 4.95, 7.78, step=2.0)
    add_curved_band(m.CI, -100.2, -79.8, R_TAMB - 0.06, R_TAMB + 0.17, 7.65, 7.82, step=3.0)

    # 10. Cannoniera/finestre ad arco ribassato subito sopra il cordolo (foto 01 e 03)
    for ang_c in (-160.0, 20.0, 115.0):
        add_apertura_curva(ang_c, 6.2, 5.05, 5.72, R_TAMB, mat_buio=m.BU, mat_corn=m.SC)

    # 11. Finestrelle quadrate piccole sul tamburo e sul parapetto alto (foto 01/02/04/06)
    add_apertura_curva(-56.0, 2.2, 6.38, 6.76, R_TAMB, mat_buio=m.BU, mat_corn=m.SC)
    add_apertura_curva(68.0, 2.8, 6.95, 7.72, R_TAMB, mat_buio=m.BU, mat_corn=m.SC)
    add_apertura_curva(-26.0, 2.3, 10.42, 10.82, R_TAMB, mat_buio=m.BU, mat_corn=m.SC)

    # 12. Scala esterna ad arco rampante
    add_scala_rampante()

    # 13. Fascia bassa e continua di macchia mediterranea ai piedi della torre (foto 03/04/07)
    for i in range(18):
        ang = -62.0 + i * (112.0 / 17.0) + caso.uniform(-2.0, 2.0)
        rr = R_BASE + 0.45 + caso.uniform(-0.10, 0.22)
        cx, cd = rr * math.cos(math.radians(ang)), rr * math.sin(math.radians(ang))
        tc.cespo(m, cx, cd, caso.uniform(0.72, 1.05), caso.uniform(0.45, 0.78), 3100 + i,
                 foglie=34, z0=0.02, scuro=m.VI, chiaro=m.VF)
    for i in range(12):
        ang = -168.0 + i * (62.0 / 11.0) + caso.uniform(-2.0, 2.0)
        rr = R_BASE + 0.45 + caso.uniform(-0.10, 0.22)
        cx, cd = rr * math.cos(math.radians(ang)), rr * math.sin(math.radians(ang))
        tc.cespo(m, cx, cd, caso.uniform(0.68, 0.98), caso.uniform(0.42, 0.74), 3200 + i,
                 foglie=34, z0=0.02, scuro=m.VI, chiaro=m.VF)


def costruisci():
    costruisci_torre()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.MO, m.CI, m.SC, m.SL))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(
            ob, occhi=[(x, y, 1.7) for x in (-20, 0, 20) for y in (-20, 0, 20) if (x or y)] + [(0, 0, 16)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    img = scultura.pietre_texture("torresuda_", 1570, {
        m.PO: rumore(0.08, 0.014), m.PE: rumore(0.09, 0.016), m.PI: rumore(0.06, 0.010),
        m.PN: rumore(0.09, 0.016), m.PC: rumore(0.08, 0.014), m.PR: rumore(0.08, 0.014),
        m.MO: rumore(0.08, 0.014), m.SC: rumore(0.09, 0.015), m.CI: rumore(0.09, 0.015),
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
