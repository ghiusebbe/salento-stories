"""
Torre dell'Alto Lido (Sannicola / Montagna Spaccata, XVI sec.): torre costiera
circolare integra e priva di coronamento o piombatoie, con zoccolo troncoconico
scarpato fino al cordone torico (4,70 m), tamburo cilindrico leggermente rastremato,
ringhiera metallica circolare e torrino d'accesso sul terrazzo.

Lato monte: grande porta levatoia alta parzialmente murata, tubo esterno lungo lo
zoccolo e chiazze di lichene arancione sulla pietra.
Lato mare: porta recente al piano terra con inferriata e due gradini bianchi,
lapide chiara a sinistra, piccola finestra quadrata sul tamburo e feritoia sotto
il cordone torico.

    blender -b Modelli/torrealtolido_torre.blend --python Modelli/torrealtolido_torre.py [-- bozza]
    blender -b Modelli/torrealtolido_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure su griglia pixel: Tools/sorgenti/torrealtolido_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torrealtolido_torre"
m = tc.materiali("talt_", {
    "PO": (0.64, 0.59, 0.52),       # pietra calcarea grigio-beige calda (foto 01/02/05/06)
    "PE": (0.58, 0.53, 0.46),       # conci più scuri / zone ombrose
    "PI": (0.79, 0.76, 0.70),       # gradini bianchi e lapide lato mare
    "PN": (0.44, 0.40, 0.35),       # zone invecchiate / muschio scuro
    "PC": (0.68, 0.63, 0.55),       # tamburo superiore appena più chiaro
    "PR": (0.62, 0.57, 0.49),       # muratura di riempimento porta levatoia
    "MO": (0.59, 0.54, 0.47),       # cordone torico
    "SC": (0.56, 0.51, 0.44),       # cornice / soglia
    "CI": (0.65, 0.60, 0.52),       # conci stipiti e torrino
    "SL": (0.57, 0.53, 0.47),       # terrazzo superiore
    "LA": (0.61, 0.56, 0.49),       # copertina parapetto
    "SE": (0.67, 0.61, 0.53),
    "BU": (0.09, 0.08, 0.07),       # vani scuri (porte, finestre, feritoia)
    "LE": (0.28, 0.19, 0.12),       # telaio ligneo residuo porta levatoia
    "FE": (0.26, 0.27, 0.29),       # ringhiera, tubo, inferriata
    "VI": (0.19, 0.29, 0.12),       # macchia mediterranea scura
    "VF": (0.31, 0.43, 0.18),       # cespugli soleggiati / fichi d'India
    "RO": (0.74, 0.71, 0.64),
    "CE": (0.62, 0.59, 0.53),       # calcestruzzo torrino
    "BI": (0.83, 0.80, 0.75),       # gradini e lapide
    "SD": (0.55, 0.49, 0.42),
    "CO": (0.66, 0.61, 0.53),
    "VE": (0.35, 0.44, 0.19),
    "GH": (0.69, 0.65, 0.58),
    "TE": (0.58, 0.47, 0.34),
    "RS": (0.68, 0.42, 0.14),       # lichene arancione tipico sul lato monte
    "RF": (0.78, 0.50, 0.17),       # lichene arancione più vivo
})

# Misure ricavate da griglia pixel (misure_02_monte.png, toro a 4,70 m -> 42,8 px/m)
R_BASE = 4.77
R_CORD = 3.74
R_TORO = 3.88
R_TOP = 3.66
Z_CORD = 4.70
Z_TOR_TOP = 5.03
Z_TERR = 9.04
Z_TOP = 9.28
Z_RAIL = 10.56
N_SEG = 64


def p_cyl(deg, r, z):
    rad = math.radians(deg)
    return (r * math.cos(rad), z, r * math.sin(rad))


def r_scarpa(z):
    t = max(0.0, min(1.0, z / Z_CORD))
    return R_BASE + (R_CORD - R_BASE) * t


def r_tamburo(z):
    t = max(0.0, min(1.0, (z - Z_TOR_TOP) / (Z_TOP - Z_TOR_TOP)))
    return R_CORD + (R_TOP - R_CORD) * t


def add_quad_ring(mat, a0, a1, r_e0, r_e1, r_i0, r_i1, z0, z1,
                  top=False, bot=False, side0=False, side1=False):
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


def add_curved_band(mat, a0, a1, r_fn_in, r_fn_out, z0, z1, step=3.2,
                    top=True, bot=True, side0=True, side1=True):
    """Fascia curva suddivisa che segue perfettamente cono o cilindro."""
    ri0 = r_fn_in(z0) if callable(r_fn_in) else r_fn_in
    ri1 = r_fn_in(z1) if callable(r_fn_in) else r_fn_in
    re0 = r_fn_out(z0) if callable(r_fn_out) else r_fn_out
    re1 = r_fn_out(z1) if callable(r_fn_out) else r_fn_out
    n = max(1, int(math.ceil(abs(a1 - a0) / step)))
    for k in range(n):
        aa = a0 + (a1 - a0) * k / n
        ab = a0 + (a1 - a0) * (k + 1) / n
        add_quad_ring(mat, aa, ab, re0, re1, ri0, ri1, z0, z1,
                      top=top, bot=bot, side0=(side0 and k == 0), side1=(side1 and k == n - 1))


def add_cilindro_profilo(mat, profili, seg=N_SEG):
    """Rivoluzione chiusa lungo profili [(r, z), ...]."""
    for i in range(len(profili) - 1):
        r0, z0 = profili[i]
        r1, z1 = profili[i + 1]
        for k in range(seg):
            a0 = 360.0 * k / seg
            a1 = 360.0 * (k + 1) / seg
            v = [
                kit.P(*p_cyl(a0, r0, z0)), kit.P(*p_cyl(a1, r0, z0)),
                kit.P(*p_cyl(a1, r1, z1)), kit.P(*p_cyl(a0, r1, z1)),
            ]
            kit.add(mat, v, [[0, 1, 2, 3]])


def add_disco(mat, r, z, seg=N_SEG, up=True):
    c = kit.P(0.0, z, 0.0)
    verts = [c] + [kit.P(*p_cyl(360.0 * k / seg, r, z)) for k in range(seg)]
    faces = []
    for k in range(seg):
        i1 = 1 + k
        i2 = 1 + (k + 1) % seg
        faces.append([0, i1, i2] if up else [0, i2, i1])
    kit.add(mat, verts, faces)


def norm_deg(a):
    while a < -180.0:
        a += 360.0
    while a >= 180.0:
        a -= 360.0
    return a


def in_hole(a_mid, z_mid, holes):
    for (a0, a1, z0, z1) in holes:
        if z0 <= z_mid <= z1:
            da = norm_deg(a_mid - (a0 + a1) * 0.5)
            hw = (a1 - a0) * 0.5
            if abs(da) <= hw:
                return True
    return False


def add_superficie_bucata(mat, r_fn, z_vals, ang_vals, holes):
    """Superficie di rivoluzione con tagli veri in corrispondenza di holes [(a0,a1,z0,z1), ...]."""
    for iz in range(len(z_vals) - 1):
        z0, z1 = z_vals[iz], z_vals[iz + 1]
        z_mid = (z0 + z1) * 0.5
        r0, r1 = r_fn(z0), r_fn(z1)
        for ia in range(len(ang_vals) - 1):
            a0, a1 = ang_vals[ia], ang_vals[ia + 1]
            a_mid = (a0 + a1) * 0.5
            if in_hole(a_mid, z_mid, holes):
                continue
            v = [
                kit.P(*p_cyl(a0, r0, z0)), kit.P(*p_cyl(a1, r0, z0)),
                kit.P(*p_cyl(a1, r1, z1)), kit.P(*p_cyl(a0, r1, z1)),
            ]
            kit.add(mat, v, [[0, 1, 2, 3]])


def add_incasso_vero(mat_spalla, mat_fondo, a0, a1, z0, z1, r_out_fn, r_back_fn, step=2.5):
    """Costruisce un incasso profondo vero nel muro (spalle, architrave, davanzale e fondo)."""
    n = max(1, int(math.ceil(abs(a1 - a0) / step)))
    r_o0, r_o1 = r_out_fn(z0), r_out_fn(z1)
    r_b0, r_b1 = r_back_fn(z0), r_back_fn(z1)
    # Fondo arretrato
    for k in range(n):
        aa = a0 + (a1 - a0) * k / n
        ab = a0 + (a1 - a0) * (k + 1) / n
        v = [
            kit.P(*p_cyl(aa, r_b0, z0)), kit.P(*p_cyl(ab, r_b0, z0)),
            kit.P(*p_cyl(ab, r_b1, z1)), kit.P(*p_cyl(aa, r_b1, z1)),
        ]
        kit.add(mat_fondo, v, [[0, 1, 2, 3]])
        # Architrave (lato alto, faccia rivolta verso il basso)
        vt = [
            kit.P(*p_cyl(aa, r_o1, z1)), kit.P(*p_cyl(ab, r_o1, z1)),
            kit.P(*p_cyl(ab, r_b1, z1)), kit.P(*p_cyl(aa, r_b1, z1)),
        ]
        kit.add(mat_spalla, vt, [[0, 1, 2, 3]])
        # Soglia / davanzale (lato basso, faccia rivolta verso l'alto)
        vb = [
            kit.P(*p_cyl(aa, r_b0, z0)), kit.P(*p_cyl(ab, r_b0, z0)),
            kit.P(*p_cyl(ab, r_o0, z0)), kit.P(*p_cyl(aa, r_o0, z0)),
        ]
        kit.add(mat_spalla, vb, [[0, 1, 2, 3]])
    # Spalla sinistra (a0)
    vs0 = [
        kit.P(*p_cyl(a0, r_b0, z0)), kit.P(*p_cyl(a0, r_o0, z0)),
        kit.P(*p_cyl(a0, r_o1, z1)), kit.P(*p_cyl(a0, r_b1, z1)),
    ]
    kit.add(mat_spalla, vs0, [[0, 1, 2, 3]])
    # Spalla destra (a1)
    vs1 = [
        kit.P(*p_cyl(a1, r_o0, z0)), kit.P(*p_cyl(a1, r_b0, z0)),
        kit.P(*p_cyl(a1, r_b1, z1)), kit.P(*p_cyl(a1, r_o1, z1)),
    ]
    kit.add(mat_spalla, vs1, [[0, 1, 2, 3]])


# Definizione esatta dei 4 vani scavati nel muro (angoli in gradi, quote in metri)
HOLE_PORTA_MONTE = (-6.8, 6.8, 5.70, 8.53)       # porta levatoia alta (lato monte)
HOLE_PORTA_MARE = (173.8, 186.2, 0.32, 2.45)     # porta moderna piano terra (lato mare)
HOLE_FIN_MARE = (181.5, 190.5, 6.72, 7.48)       # finestrella superiore (lato mare)
HOLE_FER_MARE = (145.6, 150.4, 4.08, 4.40)       # feritoia sotto il toro (lato mare)


def _griglia_angoli(punti_extra):
    base = [i * 360.0 / N_SEG for i in range(N_SEG + 1)]
    tutti = set(round(a % 360.0, 3) for a in base)
    for a in punti_extra:
        tutti.add(round(a % 360.0, 3))
    out = sorted(tutti)
    if out[-1] < 360.0:
        out.append(360.0)
    return out


def _griglia_quote(z_min, z_max, extra):
    tutti = set([round(z_min, 3), round(z_max, 3)])
    for z in extra:
        if z_min <= z <= z_max:
            tutti.add(round(z, 3))
    return sorted(tutti)


def costruisci_torre():
    ang_base = _griglia_angoli([173.8, 186.2, 145.6, 150.4])
    z_base = _griglia_quote(-0.35, Z_CORD, [0.0, 0.32, 2.45, 4.08, 4.40])
    # 1. Zoccolo troncoconico scarpato con tagli veri per porta terra e feritoia
    add_superficie_bucata(
        m.PO,
        lambda z: R_BASE + 0.08 if z < -0.1 else r_scarpa(z),
        z_base, ang_base,
        [HOLE_PORTA_MARE, HOLE_FER_MARE],
    )

    # 2. Cordone torico marcapiano (sezione arrotondata a 4 tratti)
    add_cilindro_profilo(m.MO, [
        (R_CORD, Z_CORD),
        (R_TORO - 0.02, Z_CORD + 0.06),
        (R_TORO, (Z_CORD + Z_TOR_TOP) * 0.5),
        (R_TORO - 0.02, Z_TOR_TOP - 0.06),
        (R_CORD, Z_TOR_TOP),
    ])

    # 3. Tamburo cilindrico superiore con tagli veri per porta levatoia e finestrella
    ang_tamb = _griglia_angoli([-6.8, 6.8, 181.5, 190.5])
    z_tamb = _griglia_quote(Z_TOR_TOP, Z_TOP, [5.70, 6.72, 6.95, 7.48, 8.53])
    add_superficie_bucata(
        m.PC, r_tamburo, z_tamb, ang_tamb,
        [HOLE_PORTA_MONTE, HOLE_FIN_MARE],
    )

    # 4. Terrazzo superiore e piccolo parapetto circolare
    add_disco(m.SL, R_TOP - 0.28, Z_TERR, up=True)
    r_in_par = R_TOP - 0.30
    for k in range(N_SEG):
        a0 = 360.0 * k / N_SEG
        a1 = 360.0 * (k + 1) / N_SEG
        add_quad_ring(m.LA, a0, a1, R_TOP, R_TOP, r_in_par, r_in_par,
                      Z_TERR, Z_TOP, top=True, bot=False, side0=False, side1=False)

    # 5. Chiazze di lichene arancione: piccoli frammenti organici irregolari sparsi
    rng = random.Random(501)
    for (ac, zc, n_pts, spread_a, spread_z) in [
        (-13, 3.35, 18, 8.5, 0.85),
        (-16, 4.78, 12, 14.0, 0.10),
        (8, 4.78, 10, 12.0, 0.09),
    ]:
        for _ in range(n_pts):
            a_p = ac + rng.gauss(0, spread_a * 0.45)
            z_p = zc + rng.gauss(0, spread_z * 0.45)
            da = rng.uniform(0.9, 2.3)
            dz = rng.uniform(0.05, 0.15)
            mat_l = m.RF if rng.random() < 0.45 else m.RS
            def r_off(z):
                if Z_CORD - 0.02 <= z <= Z_TOR_TOP + 0.02:
                    return R_TORO + 0.008
                return r_scarpa(z) + 0.008
            # Piccoli rombi/ovoidi piatti invece di rettangoli netti
            r_c = r_off(z_p)
            v_l = [
                kit.P(*p_cyl(a_p - da, r_c, z_p)),
                kit.P(*p_cyl(a_p, r_off(z_p - dz), z_p - dz)),
                kit.P(*p_cyl(a_p + da, r_c, z_p)),
                kit.P(*p_cyl(a_p, r_off(z_p + dz), z_p + dz)),
            ]
            kit.add(mat_l, v_l, [[0, 1, 2, 3]])


def costruisci_ringhiera_e_torrino():
    # Ringhiera metallica circolare (misurata ~1,28 m sopra il parapetto)
    r_r = R_TOP - 0.10
    z_top_r = Z_RAIL
    z_mid_r = Z_TOP + 0.06
    # Corrimano superiore e basso
    for z_bar, thick in [(z_top_r, 0.036), (z_mid_r, 0.025)]:
        add_curved_band(m.FE, 0.0, 360.0, r_r - thick, r_r + thick,
                        z_bar - thick * 0.6, z_bar + thick * 0.6,
                        step=6.0, top=True, bot=True, side0=False, side1=False)
    # Montanti verticali fitti (circa 72 aste sottili)
    n_bars = 72
    for k in range(n_bars):
        ang = 360.0 * k / n_bars
        w_ang = 0.24
        add_curved_band(m.FE, ang - w_ang, ang + w_ang, r_r - 0.018, r_r + 0.018,
                        Z_TOP, z_top_r, step=1.0, top=False, bot=False, side0=True, side1=True)

    # Torrino / blocco d'accesso rettangolare sul terrazzo (visibile in foto 01, 02, 03, 05)
    # Posizionato verso il lato monte-sinistra rispetto alla porta levatoia
    cx, cz_pos = 1.15, -1.65
    w, d, h = 1.65, 1.10, 1.90
    y0 = Z_TERR
    y1 = Z_TOP + 1.68
    x0, x1 = cx - w * 0.5, cx + w * 0.5
    z0, z1 = cz_pos - d * 0.5, cz_pos + d * 0.5
    v = [
        kit.P(x0, y0, z0), kit.P(x1, y0, z0), kit.P(x1, y0, z1), kit.P(x0, y0, z1),
        kit.P(x0, y1, z0), kit.P(x1, y1, z0), kit.P(x1, y1 + 0.08, z1), kit.P(x0, y1 + 0.08, z1),
    ]
    kit.add(m.CE, v, [
        [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7],
    ])
    # Piccolo muretto spalla a lato
    add_curved_band(m.CI, -46, -26, r_in_par_val() - 0.12, r_in_par_val() + 0.04,
                    Z_TERR, Z_TOP + 0.14, step=4.0)


def r_in_par_val():
    return R_TOP - 0.30


def costruisci_aperture():
    # === LATO MONTE (-6.8..6.8°, z=5.70..8.53): porta levatoia profonda, tamponata in alto ===
    a0, a1, zm0, zm1 = HOLE_PORTA_MONTE
    # Metà superiore (6.95..8.53): muratura di tamponamento incassata ~0,48 m dentro lo spessore
    add_incasso_vero(m.PC, m.PR, a0, a1, 6.95, zm1,
                     r_tamburo, lambda z: r_tamburo(z) - 0.48, step=2.5)
    # Metà inferiore (5.70..6.95): vano buio profondo ~0,90 m dentro lo spessore
    add_incasso_vero(m.PC, m.BU, a0, a1, zm0, 6.95,
                     r_tamburo, lambda z: r_tamburo(z) - 0.90, step=2.5)
    # Traversa e montante residui in legno appena arretrati dentro la bocca del vano
    add_curved_band(m.LE, a0 + 0.1, a1 - 0.1,
                    lambda z: r_tamburo(z) - 0.18, lambda z: r_tamburo(z) - 0.02,
                    6.76, 6.84, step=4.0)
    add_curved_band(m.LE, -0.7, 0.7,
                    lambda z: r_tamburo(z) - 0.18, lambda z: r_tamburo(z) - 0.04,
                    zm0, 6.92, step=1.4)

    # Tubo di scolo metallico verticale/inclinato lungo lo zoccolo (foto 01/02/05)
    add_curved_band(m.FE, 3.5, 4.9,
                    lambda z: r_scarpa(z) + 0.01, lambda z: r_scarpa(z) + 0.08,
                    0.0, Z_CORD - 0.12, step=1.5)

    # === LATO MARE (173.8..186.2°, z=0.32..2.45): porta profonda nel basamento scarpato ===
    b0, b1, zs0, zs1 = HOLE_PORTA_MARE
    # Parete di fondo verticale a r = 3.74 m -> incasso naturale ~1,00 m sotto, ~0,50 m sopra!
    add_incasso_vero(m.PO, m.BU, b0, b1, zs0, zs1,
                     r_scarpa, lambda z: R_CORD, step=2.5)
    # Inferriata metallica incassata DENTRO il vano (r = 3.86 m)
    r_gate = R_CORD + 0.12
    for zb in [0.65, 1.05, 1.45, 1.85, 2.22]:
        add_curved_band(m.FE, b0 + 0.2, b1 - 0.2,
                        r_gate - 0.02, r_gate + 0.025,
                        zb - 0.025, zb + 0.025, step=3.0)
    for ang_g in [176.0, 178.0, 180.0, 182.0, 184.0]:
        add_curved_band(m.FE, ang_g - 0.22, ang_g + 0.22,
                        r_gate - 0.02, r_gate + 0.025,
                        zs0, zs1, step=1.0)
    # Due gradini bianchi in pietra alla base della porta
    add_curved_band(m.BI, b0 - 1.5, b1 + 1.5,
                    R_BASE - 0.25, R_BASE + 0.42, -0.05, 0.16, step=3.0)
    add_curved_band(m.BI, b0 - 1.1, b1 + 1.1,
                    R_BASE - 0.25, R_BASE + 0.22, 0.16, 0.32, step=3.0)

    # Lapide bianca piatta a sinistra della porta (foto 06)
    add_curved_band(m.BI, b1 + 3.2, b1 + 7.5,
                    lambda z: r_scarpa(z) + 0.004, lambda z: r_scarpa(z) + 0.028,
                    1.68, 2.18, step=2.5)

    # Finestrella quadrata superiore lato mare (181.5..190.5°, z=6.72..7.48): incasso ~0,60 m
    f0, f1, zf0, zf1 = HOLE_FIN_MARE
    add_incasso_vero(m.PC, m.BU, f0, f1, zf0, zf1,
                     r_tamburo, lambda z: r_tamburo(z) - 0.60, step=2.5)

    # Feritoia quadrata sotto il toro lato mare (145.6..150.4°, z=4.08..4.40): incasso ~0,55 m
    q0, q1, zq0, zq1 = HOLE_FER_MARE
    add_incasso_vero(m.PO, m.BU, q0, q1, zq0, zq1,
                     r_scarpa, lambda z: r_scarpa(z) - 0.55, step=2.0)


def costruisci_contorno():
    # Leggera macchia mediterranea ai margini, senza coprire le porte
    rng = random.Random(502)
    gruppi = [
        (38, 5.4, 1.00, 0.62), (52, 5.6, 0.85, 0.54),
        (-58, 5.4, 0.95, 0.60), (-72, 5.7, 0.82, 0.48),
        (118, 5.5, 1.00, 0.60), (132, 5.3, 0.78, 0.45),
        (-128, 5.4, 1.05, 0.65), (-142, 5.6, 0.88, 0.52),
    ]
    for i, (ang, dist, rad, hh) in enumerate(gruppi):
        cx = dist * math.cos(math.radians(ang))
        cd = dist * math.sin(math.radians(ang))
        tc.cespo(m, cx, cd, rad, hh, 5200 + i, foglie=30, z0=0.02, scuro=m.VI, chiaro=m.VF)


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci_torre()
    costruisci_ringhiera_e_torrino()
    costruisci_aperture()
    costruisci_contorno()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.MO, m.CI, m.SC, m.SL, m.PC, m.CE))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(
            ob, occhi=[(x, y, 1.7) for x in (-20, 0, 20) for y in (-20, 0, 20) if (x or y)] + [(0, 0, 16)]))
    rumore = lambda v, r=0.01: ("rumore", 128, v, r)
    conci = lambda corsi, per_riga, var=0.10, fuga=0.005, macchie=0.02: (
        "conci", 128, corsi, per_riga, var, fuga, macchie)
    img = scultura.pietre_texture("torrealtolido_", 1565, {
        m.PO: rumore(0.11, 0.020),
        m.PE: rumore(0.12, 0.022),
        m.PC: rumore(0.10, 0.018),
        m.PR: rumore(0.12, 0.020),
        m.PI: rumore(0.05, 0.008),
        m.PN: rumore(0.12, 0.022),
        m.MO: rumore(0.09, 0.016),
        m.SC: rumore(0.09, 0.015),
        m.CI: rumore(0.09, 0.014),
        m.SL: rumore(0.08, 0.014),
        m.LA: rumore(0.09, 0.015),
        m.SE: rumore(0.08, 0.014),
        m.BU: rumore(0.04, 0.0),
        m.LE: rumore(0.10, 0.010),
        m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.18, 0.03),
        m.VF: rumore(0.16, 0.0),
        m.RO: rumore(0.12, 0.020),
        m.CE: rumore(0.08, 0.012),
        m.BI: rumore(0.05, 0.008),
        m.SD: rumore(0.12, 0.018),
        m.CO: rumore(0.08, 0.014),
        m.VE: rumore(0.15, 0.020),
        m.GH: rumore(0.12, 0.016),
        m.TE: rumore(0.08, 0.01),
        m.RS: rumore(0.14, 0.02),
        m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli (bozza={bozza})")
    kit.save()


if __name__ == "__main__":
    main()
