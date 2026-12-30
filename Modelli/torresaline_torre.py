"""
Torre delle Saline (Manduria / Salina dei Monaci): ricostruzione fedele alla foto
ufficiale della Regione Puglia (25_Torre+della+Salina.jpg, misure_regione.png) e
alle 6 foto Wikimedia Commons (set 2023 e gen 2024).

Composizione reale sul fronte verso l'acqua (lato salina, +d):
  1. Deposito del sale a 3 campate (~19,5 m di fronte):
     - campata sinistra: muro in tufo dorato con estradosso curvo basso e feritoia;
     - campata centrale: arco ribassato buio profondo con doppia ghiera (più basso delle due volte);
     - campata destra: grande volta a botte interamente a vista in sezione, con doppia
       ghiera radiale di conci e tamponamento interno in conci di tufo eroso.
  2. Pendio verde/duna coperto di macchia mediterranea tra deposito e torre.
  3. Torre delle Saline dietro il pendio: due pilastri verticali stretti e vicini
     in tufo dorato caldo, separati da uno squarcio netto, con rilievi fini (3-8 cm).

    blender -b Modelli/torresaline_torre.blend --python Modelli/torresaline_torre.py [-- bozza]
    blender -b Modelli/torresaline_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e coordinate CTR/GPS: Tools/sorgenti/torresaline_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402

ID = "torresaline_torre"
m = tc.materiali("tsal_", {
    "PO": (0.76, 0.67, 0.50),       # tufo dorato-ocra caldo (foto Regione Puglia)
    "PE": (0.69, 0.61, 0.46),       # velatura appena più scura / vissuta
    "PI": (0.81, 0.72, 0.54),       # conci chiari al sole e ghiere
    "PN": (0.55, 0.49, 0.38),       # ombre e base corrosa
    "PC": (0.73, 0.65, 0.49),       # pilastri superiori della torre
    "PR": (0.75, 0.66, 0.49),
    "MO": (0.65, 0.58, 0.45),       # cordone e soglie
    "SC": (0.66, 0.58, 0.44),       # macerie e conci spezzati
    "CI": (0.75, 0.66, 0.49),       # conci in rilievo
    "SL": (0.61, 0.55, 0.43),
    "LA": (0.70, 0.62, 0.47),
    "SE": (0.71, 0.62, 0.46),
    "BU": (0.08, 0.07, 0.06),       # interno scuro profondo dell'arco
    "LE": (0.30, 0.22, 0.14),
    "FE": (0.28, 0.28, 0.29),
    "VI": (0.16, 0.25, 0.09),       # macchia mediterranea scura
    "VF": (0.28, 0.39, 0.15),       # cespugli soleggiati
    "RO": (0.73, 0.66, 0.52),
    "CE": (0.66, 0.59, 0.46),
    "BI": (0.82, 0.77, 0.64),
    "SD": (0.58, 0.51, 0.39),
    "CO": (0.73, 0.65, 0.49),
    "VE": (0.31, 0.39, 0.16),
    "GH": (0.69, 0.62, 0.48),
    "TE": (0.54, 0.46, 0.32),
    "RS": (0.48, 0.43, 0.19),
    "RF": (0.66, 0.58, 0.22),
})


def box_local(mat, x0, x1, z0, z1, d0, d1):
    v = [
        kit.P(x0, z0, d0), kit.P(x1, z0, d0), kit.P(x1, z0, d1), kit.P(x0, z0, d1),
        kit.P(x0, z1, d0), kit.P(x1, z1, d0), kit.P(x1, z1, d1), kit.P(x0, z1, d1),
    ]
    kit.add(mat, v, [
        [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7],
        [4, 5, 6, 7], [3, 2, 1, 0],
    ])


def rilievo_corsi(rng, x0, x1, z0, z1, d_face, side=+1, prob=0.62, skip_fn=None):
    """Aggiunge piccoli conci piatti in rilievo (3-8 cm) in corsi regolari su una faccia verticale."""
    tinte = (m.PO, m.PE, m.CI, m.PI)
    z = z0
    while z < z1 - 0.20:
        h = rng.uniform(0.26, 0.34)
        x = x0 + rng.uniform(0.0, 0.32)
        while x < x1 - 0.28:
            w = rng.uniform(0.42, 0.80)
            xc = x + w * 0.44
            if skip_fn is None or not skip_fn(xc, z + h * 0.5):
                if rng.random() < prob:
                    sp = rng.uniform(0.03, 0.085)
                    mat = m.PN if rng.random() < 0.14 else rng.choice(tinte)
                    if side > 0:
                        box_local(mat, x, min(x1, x + w * 0.88), z, min(z1, z + h * 0.90), d_face - 0.02, d_face + sp)
                    else:
                        box_local(mat, x, min(x1, x + w * 0.88), z, min(z1, z + h * 0.90), d_face - sp, d_face + 0.02)
            x += w + rng.uniform(0.08, 0.26)
        z += h


def rilievo_corsi_x(rng, d0, d1, z0, z1, x_face, side=+1, prob=0.55):
    tinte = (m.PO, m.PE, m.CI, m.PI)
    z = z0
    while z < z1 - 0.20:
        h = rng.uniform(0.26, 0.34)
        d = d0 + rng.uniform(0.0, 0.32)
        while d < d1 - 0.28:
            w = rng.uniform(0.42, 0.78)
            if rng.random() < prob:
                sp = rng.uniform(0.03, 0.08)
                mat = m.PN if rng.random() < 0.14 else rng.choice(tinte)
                if side > 0:
                    box_local(mat, x_face - 0.02, x_face + sp, z, min(z1, z + h * 0.90), d, min(d1, d + w * 0.88))
                else:
                    box_local(mat, x_face - sp, x_face + 0.02, z, min(z1, z + h * 0.90), d, min(d1, d + w * 0.88))
            d += w + rng.uniform(0.08, 0.26)
        z += h


def volta_piena(mat, cx, rx, z_imp, rz, z_base, d0, d1, seg=16, mat_top=None):
    """Solido estruso con profilo superiore semiellittico liscio (zero scalini)."""
    if mat_top is None:
        mat_top = mat
    pts_top = []
    for k in range(seg + 1):
        a = math.pi * (1.0 - k / seg)
        pts_top.append((cx + rx * math.cos(a), z_imp + rz * math.sin(a)))
    # Fronte (d1), retro (d0)
    f_top = [kit.P(x, z, d1) for x, z in pts_top]
    b_top = [kit.P(x, z, d0) for x, z in pts_top]
    f_bl, f_br = kit.P(pts_top[0][0], z_base, d1), kit.P(pts_top[-1][0], z_base, d1)
    b_bl, b_br = kit.P(pts_top[0][0], z_base, d0), kit.P(pts_top[-1][0], z_base, d0)
    # Estradosso continuo
    for k in range(seg):
        kit.add(mat_top, [f_top[k], f_top[k + 1], b_top[k + 1], b_top[k]], [[0, 1, 2, 3]])
    # Ventaglio fronte e retro (chiuso su base rettangolare)
    for k in range(seg):
        anchor_f = f_bl if k < seg // 2 else f_br
        anchor_b = b_bl if k < seg // 2 else b_br
        kit.add(mat, [anchor_f, f_top[k + 1], f_top[k]], [[0, 1, 2]])
        kit.add(mat, [anchor_b, b_top[k], b_top[k + 1]], [[0, 1, 2]])
    # Triangolo centrale tra f_bl, f_br e il vertice centrale della curva
    mid = seg // 2
    kit.add(mat, [f_bl, f_br, f_top[mid]], [[0, 1, 2]])
    kit.add(mat, [b_br, b_bl, b_top[mid]], [[0, 1, 2]])
    # Fianchi verticali e fondo
    kit.add(mat, [b_bl, f_bl, f_top[0], b_top[0]], [[0, 1, 2, 3]])
    kit.add(mat, [f_br, b_br, b_top[-1], f_top[-1]], [[0, 1, 2, 3]])
    kit.add(mat, [b_bl, b_br, f_br, f_bl], [[0, 1, 2, 3]])


def arco_ghiera(mat_a, mat_b, cx, rx_in, rx_out, z_imp, rz_in, rz_out, d0, d1, seg=14):
    """Ghiera continua di conci radiali a cuneo lungo un arco semiellittico."""
    for k in range(seg):
        a0 = math.pi * (1.0 - k / seg)
        a1 = math.pi * (1.0 - (k + 1) / seg)
        i0 = (cx + rx_in * math.cos(a0), z_imp + rz_in * math.sin(a0))
        i1 = (cx + rx_in * math.cos(a1), z_imp + rz_in * math.sin(a1))
        o1 = (cx + rx_out * math.cos(a1), z_imp + rz_out * math.sin(a1))
        o0 = (cx + rx_out * math.cos(a0), z_imp + rz_out * math.sin(a0))
        f = [kit.P(x, z, d1) for x, z in (i0, i1, o1, o0)]
        b = [kit.P(x, z, d0) for x, z in (i0, i1, o1, o0)]
        mat = mat_a if k % 2 == 0 else mat_b
        kit.add(mat, f, [[0, 1, 2, 3]])
        kit.add(mat, [b[3], b[2], b[1], b[0]], [[0, 1, 2, 3]])
        kit.add(mat, [f[3], f[2], b[2], b[3]], [[0, 1, 2, 3]])
        kit.add(mat, [b[0], b[1], f[1], f[0]], [[0, 1, 2, 3]])
        if k == 0:
            kit.add(mat, [b[0], f[0], f[3], b[3]], [[0, 1, 2, 3]])
        if k == seg - 1:
            kit.add(mat, [f[1], b[1], b[2], f[2]], [[0, 1, 2, 3]])


def costruisci_deposito_tre_campate(rng):
    """
    Misure ricavate da misure_regione.png (40,8 px/m):
      - fronte totale ~19,5 m: x da -9,75 a +9,75, facciata lato acqua a d = 8,60 m
      - campata sinistra: -9,75 .. -1,75 (muro alto ~1,96 m, estradosso curvo fino a ~2,65 m)
      - campata centrale: -1,75 .. +1,85 (arco basso 1,25 m largo, colmo arco ~2,60 m)
      - campata destra:   +1,85 .. +9,75 (grande volta a botte aperta in sezione con doppia ghiera!)
    """
    d_out = 8.60
    d_back = 3.20

    # === 1. CAMPATA SINISTRA (-9.75 .. -1.75) ===
    box_local(m.PO, -9.75, -1.75, -0.35, 1.98, d_back, d_out)
    # Estradosso curvo liscio sopra la metà sinistra (misure_regione.png)
    volta_piena(m.PO, -6.0, 2.65, 1.92, 0.72, 1.85, d_back + 0.2, d_out - 0.14, seg=14, mat_top=m.PI)
    # Piccola feritoia orizzontale scura (misure_regione.png x=300..320)
    box_local(m.BU, -3.45, -2.85, 0.72, 0.96, d_out - 0.45, d_out + 0.04)
    # Rilievi in conci sul fronte sinistro
    rilievo_corsi(rng, -9.60, -1.85, 0.15, 1.92, d_out, side=+1, prob=0.72,
                  skip_fn=lambda x, z: (-3.6 < x < -2.7 and 0.6 < z < 1.1))

    # === 2. CAMPATA CENTRALE CON ARCO RIBASSATO (-1.75 .. +1.85) ===
    ax0, ax1 = -0.62, 0.68
    cx_a = (ax0 + ax1) * 0.5
    r_a = (ax1 - ax0) * 0.5
    z_imp_c = 0.85
    # Spalle ai lati dell'arco
    box_local(m.PO, -1.75, ax0, -0.35, 1.85, d_back + 0.4, d_out)
    box_local(m.PO, ax1, 1.85, -0.35, 1.85, d_back + 0.4, d_out)
    # Intradosso scuro dell'arco ribassato
    seg_c = 12
    for k in range(seg_c):
        a0 = math.pi * (k / seg_c)
        a1 = math.pi * ((k + 1) / seg_c)
        x_i0, z_i0 = cx_a + r_a * math.cos(a0), z_imp_c + r_a * 0.72 * math.sin(a0)
        x_i1, z_i1 = cx_a + r_a * math.cos(a1), z_imp_c + r_a * 0.72 * math.sin(a1)
        v = [kit.P(x_i0, z_i0, d_out), kit.P(x_i1, z_i1, d_out),
             kit.P(x_i1, z_i1, d_out - 2.0), kit.P(x_i0, z_i0, d_out - 2.0)]
        kit.add(m.PE, v, [[0, 1, 2, 3]])
    # Ghiera continua di conci radiali a cuneo
    arco_ghiera(m.PI, m.CI, cx_a, r_a, r_a + 0.30, z_imp_c, r_a * 0.72, r_a * 0.72 + 0.34,
                d_out - 0.35, d_out + 0.08, seg=12)
    # Corpo pieno curvo liscio sopra la ghiera centrale
    volta_piena(m.PO, cx_a, 1.65, 1.62, 0.56, 1.55, d_back + 0.4, d_out - 0.06, seg=12, mat_top=m.PE)
    # Fondo buio profondo dell'arco centrale
    box_local(m.BU, ax0 - 0.15, ax1 + 0.15, -0.1, 1.65, d_out - 2.45, d_out - 1.85)
    rilievo_corsi(rng, -1.70, 1.80, 0.15, 1.65, d_out, side=+1, prob=0.58,
                  skip_fn=lambda x, z: (ax0 - 0.12 < x < ax1 + 0.12 and z < 1.55))

    # === 3. CAMPATA DESTRA: VOLTA A BOTTE ESPOSTA IN SEZIONE (+1.85 .. +9.75) ===
    cx_r = 5.65
    r_v = 2.40
    z_imp_r = 0.30
    # Raccordo sinistro tra campata centrale e volta destra
    box_local(m.PO, 1.85, cx_r - r_v + 0.15, -0.35, 1.85, d_back + 0.4, d_out)
    # Parete semicircolare liscia di tamponamento interno della volta destra (misure_regione.png!)
    volta_piena(m.PO, cx_r, r_v, z_imp_r, r_v * 0.96, -0.35, d_back + 0.15, d_out - 0.12, seg=16, mat_top=m.PE)
    # Doppia ghiera radiale liscia di conci a cuneo bene in vista lungo l'arco della volta!
    arco_ghiera(m.PI, m.CI, cx_r, r_v - 0.08, r_v + 0.22, z_imp_r, (r_v - 0.08) * 0.96, (r_v + 0.22) * 0.96,
                d_out - 0.22, d_out + 0.12, seg=16)
    arco_ghiera(m.PE, m.CI, cx_r, r_v + 0.20, r_v + 0.42, z_imp_r, (r_v + 0.20) * 0.96, (r_v + 0.42) * 0.96,
                d_out - 0.45, d_out - 0.06, seg=16)

    # Rilievi in conci fitti dentro la lunetta della volta destra (molto leggibili nella foto!)
    rilievo_corsi(rng, cx_r - r_v + 0.25, cx_r + r_v - 0.25, 0.25, z_imp_r + r_v * 0.86, d_out - 0.12, side=+1, prob=0.78,
                  skip_fn=lambda x, z: ((x - cx_r) / (r_v * 0.92)) ** 2 + ((z - z_imp_r) / (r_v * 0.88)) ** 2 > 0.90)
    # Raccordo destro
    box_local(m.PE, cx_r + r_v - 0.10, 9.45, -0.35, 1.45, d_back + 0.5, d_out - 0.25)


def costruisci_pendio_macchia():
    """Pendio/duna verde rialzato e chiuso a terra su tutti i lati tra deposito e torre."""
    # Collina chiusa: sale da d=3.20 (z=0.30) a cresta d=-1.10 (z=3.05), scende a terra sul retro d=-3.90 (z=-0.35)
    v = [
        # Fronte (d=3.20)
        kit.P(-8.5, -0.35, 3.20), kit.P(8.5, -0.35, 3.20),
        kit.P(8.2, 0.85, 3.20), kit.P(-8.2, 0.85, 3.20),
        # Cresta arrotondata sotto la torre (d=-1.10)
        kit.P(-7.0, 2.95, -1.10), kit.P(7.0, 2.95, -1.10),
        # Base retro (d=-3.90)
        kit.P(-7.8, -0.35, -3.90), kit.P(7.8, -0.35, -3.90),
    ]
    kit.add(m.TE, v, [
        [0, 1, 2, 3],     # fronte basso
        [3, 2, 5, 4],     # pendio verso la salina
        [4, 5, 7, 6],     # discesa chiusa sul retro
        [0, 3, 4, 6],     # fianco sinistro
        [1, 7, 5, 2],     # fianco destro
        [6, 7, 1, 0],     # fondo
    ])

    rng = random.Random(909)
    # Macchia folta che copre il pendio (misure_regione.png: collina verde tra y=200 e y=90)
    pendio = [
        (-7.2, 2.2, 2.3, 2.6), (-4.8, 2.0, 2.5, 3.1), (-2.2, 2.1, 2.6, 3.4),
        (0.5, 2.0, 2.7, 3.6), (3.2, 2.1, 2.5, 3.3), (5.8, 2.2, 2.4, 2.9),
        (-5.6, 0.2, 2.6, 3.8), (-2.8, 0.1, 2.7, 4.3), (0.0, 0.2, 2.8, 4.5),
        (2.8, 0.1, 2.6, 4.2), (5.4, 0.2, 2.5, 3.7),
        # Macchia sul retro della duna per ammorbidire la discesa
        (-5.2, -2.5, 2.2, 2.6), (-2.0, -2.7, 2.3, 2.8), (1.0, -2.6, 2.1, 2.4),
        (6.4, -2.5, 2.0, 2.3),
        # Cespugli bassi sul bordo acqua davanti al deposito
        (-8.6, 9.1, 1.7, 1.05), (-6.4, 9.3, 1.8, 1.25), (-4.2, 9.1, 1.6, 0.95),
        (-2.2, 9.2, 1.5, 1.15), (2.2, 9.2, 1.6, 1.10), (4.5, 9.4, 1.7, 1.05),
        (7.1, 9.1, 1.8, 1.20), (8.9, 8.8, 1.6, 1.00),
    ]
    for i, (cx, cd, rad, hh) in enumerate(pendio):
        tc.cespo(m, cx + rng.uniform(-0.25, 0.25), cd + rng.uniform(-0.25, 0.25),
                 rad, hh, 9300 + i, foglie=40, z0=0.0, scuro=m.VI, chiaro=m.VF)


def costruisci_torre_dietro(rng):
    """
    Torre delle Saline dietro il pendio: NON due pilastri sottili, ma due grandi
    muraglioni spessi di una torre quadrata in rovina (commons_1.jpg, commons_2.jpg,
    regione_puglia_25.jpg):
      - Muraglione sinistro (x=1.65..3.65, profondo d=-5.35..-0.45): parte massiccia
        con cordone marcapiano a z=5.40 m e imposta curva della volta a botte crollata
        sul lato affacciato verso lo squarcio.
      - Muraglione destro/angolare (x=4.45..5.60, profondo d=-5.55..-0.55): spigolo
        d'angolo della torre con cordone marcapiano a z=5.40 m, base più ampia e profilo
        superiore rotto a gradoni diagonali verso il retro.
      - Vista dal fronte salina (regione_puglia_25.jpg): la prospettiva mostra i due
        tronconi separati dallo squarcio netto (~0,80 m).
    """
    z_cord = 5.40

    # === 1. MURAGLIONE SINISTRO (massiccio, con imposta della volta crollata) ===
    # Base continua fino al cordone
    box_local(m.PO, 1.45, 3.70, -0.35, z_cord, -5.25, -0.40)
    # Cordone marcapiano sporgente
    box_local(m.MO, 1.32, 3.82, z_cord, z_cord + 0.24, -5.38, -0.28)
    # Corpo superiore sopra il cordone (più stretto verso il fronte salina come nella foto)
    box_local(m.PO, 1.65, 3.65, z_cord + 0.24, 8.65, -4.75, -0.45)
    # Cima irregolare spezzata sul muraglione sinistro (niente piano piatto col righello)
    cime_sx = [
        (1.68, 2.38, -4.65, -2.55, 9.18, m.PI),
        (2.35, 2.95, -4.75, -1.65, 9.48, m.PO),
        (2.90, 3.58, -4.15, -0.52, 8.95, m.PE),
        (1.72, 2.48, -2.60, -0.48, 9.32, m.PI),
        (2.45, 3.10, -1.70, -0.50, 9.08, m.CI),
        (3.05, 3.62, -1.10, -0.48, 8.78, m.PO),
    ]
    for x0, x1, d0, d1, zt, mat in cime_sx:
        box_local(mat, x0, x1, 8.60, zt, d0, d1)
    # Conci sporgenti irregolari sul bordo destro dello squarcio del muraglione sinistro
    for (zt, zb, d0, d1, sp, mat) in [
        (8.62, 8.20, -2.20, -1.35, 0.20, m.SC),
        (7.75, 7.22, -1.55, -0.78, 0.16, m.PI),
        (6.88, 6.42, -2.40, -1.60, 0.22, m.PE),
        (6.10, 5.72, -1.35, -0.62, 0.18, m.CI),
    ]:
        box_local(mat, 3.62, 3.62 + sp, zb, zt, d0, d1)
    # Imposta curva della volta a botte interna crollata sul fianco destro/squarcio (commons_2.jpg)
    for k in range(8):
        a = (k / 8.0) * (math.pi * 0.48)
        z0 = z_cord + 0.40 + 2.70 * math.sin(a)
        z1 = z_cord + 0.40 + 2.70 * math.sin((k + 1) / 8.0 * (math.pi * 0.48))
        sp = 0.28 + 0.34 * (1.0 - math.cos(a))
        box_local(m.SC if k % 2 else m.PE, 3.62, 3.62 + sp, z0, z1 + 0.08, -4.25, -2.55)
    # Rilievi in conci sul muraglione sinistro
    rilievo_corsi(rng, 1.55, 3.60, 2.20, z_cord - 0.10, -0.40, side=+1, prob=0.72)
    rilievo_corsi(rng, 1.70, 3.60, z_cord + 0.30, 8.60, -0.45, side=+1, prob=0.70)
    rilievo_corsi(rng, 1.55, 3.60, 1.20, z_cord - 0.10, -5.25, side=-1, prob=0.72)
    rilievo_corsi(rng, 1.70, 3.60, z_cord + 0.30, 8.60, -4.75, side=-1, prob=0.70)
    rilievo_corsi_x(rng, -5.10, -0.50, 2.00, z_cord - 0.10, 1.45, side=-1, prob=0.65)
    rilievo_corsi_x(rng, -4.70, -0.55, z_cord + 0.30, 8.60, 1.65, side=-1, prob=0.65)
    rilievo_corsi_x(rng, -4.70, -0.55, z_cord + 0.30, 8.60, 3.65, side=+1, prob=0.58)

    # === 2. MURAGLIONE DESTRO / SPIGOLO ANGOLARE (commons_1.jpg & commons_2.jpg) ===
    # Base larga continua fino al cordone (più estesa anche sul lato destro x=6.35)
    box_local(m.PC, 4.45, 5.75, -0.35, z_cord, -5.65, -0.55)
    box_local(m.PO, 5.65, 6.40, -0.35, 3.65, -4.80, -1.35)
    # Cordone marcapiano continuo attorno allo spigolo
    box_local(m.MO, 4.32, 5.88, z_cord, z_cord + 0.24, -5.78, -0.42)
    # Parete superiore sopra il cordone con cima e DISCESA IRREGOLARE a crollo naturale
    box_local(m.PC, 4.45, 5.60, z_cord + 0.24, 8.55, -2.35, -0.60)
    cime_dx = [
        (4.48, 5.05, -2.30, -0.68, 9.38, m.PI),
        (5.00, 5.56, -2.10, -0.64, 9.02, m.PC),
        (4.52, 5.42, -1.45, -0.66, 9.22, m.PO),
    ]
    for x0, x1, d0, d1, zt, mat in cime_dx:
        box_local(mat, x0, x1, 8.50, zt, d0, d1)
    # Discesa diagonale irregolare (salti piccoli e grandi alternati, spessori vari in x)
    gradoni = [
        (4.48, 5.58, -2.85, -2.30, 8.75, m.PC),
        (4.56, 5.48, -3.20, -2.80, 7.62, m.PE),   # salto netto giù
        (4.48, 5.60, -3.62, -3.15, 7.98, m.PI),   # dente che risale leggermente!
        (4.52, 5.50, -4.25, -3.58, 6.84, m.PC),   # tratto più lungo e basso
        (4.60, 5.56, -4.60, -4.20, 6.52, m.PO),
        (4.48, 5.46, -5.08, -4.55, 7.05, m.SC),   # blocco superstite sporgente
        (4.56, 5.54, -5.42, -5.04, 6.08, m.PC),
        (4.48, 5.58, -5.65, -5.38, 5.76, m.PE),
    ]
    for x0, x1, d0, d1, zt, mat in gradoni:
        box_local(mat, x0, x1, z_cord + 0.24, zt, d0, d1)
    # Conci irregolari sporgenti sul bordo sinistro dello squarcio del muraglione destro
    for (zt, zb, d0, d1, sp, mat) in [
        (8.40, 7.92, -1.95, -1.10, 0.16, m.SC),
        (7.25, 6.80, -2.30, -1.45, 0.18, m.PI),
        (6.40, 5.95, -1.70, -0.85, 0.14, m.PE),
    ]:
        box_local(mat, 4.45 - sp, 4.48, zb, zt, d0, d1)
    # Piccola nicchia/erosione ombrosa naturale lato acqua (al posto del rettangolo nero finto)
    box_local(m.PN, 4.82, 5.22, 6.95, 7.60, -0.68, -0.57)
    # Rilievi in conci sul muraglione destro
    rilievo_corsi(rng, 4.48, 5.70, 2.20, z_cord - 0.10, -0.55, side=+1, prob=0.70)
    rilievo_corsi(rng, 4.48, 5.58, z_cord + 0.30, 8.55, -0.60, side=+1, prob=0.68,
                  skip_fn=lambda x, z: (4.76 < x < 5.28 and 6.85 < z < 7.70))
    rilievo_corsi(rng, 4.48, 5.70, 1.20, z_cord - 0.10, -5.65, side=-1, prob=0.70)
    rilievo_corsi_x(rng, -5.55, -0.65, 2.00, z_cord - 0.10, 5.75, side=+1, prob=0.72)
    rilievo_corsi_x(rng, -2.30, -0.65, z_cord + 0.30, 8.50, 5.60, side=+1, prob=0.68)
    rilievo_corsi_x(rng, -5.55, -0.65, 2.00, z_cord - 0.10, 4.45, side=-1, prob=0.65)
    rilievo_corsi_x(rng, -2.30, -0.65, z_cord + 0.30, 8.50, 4.45, side=-1, prob=0.62)

    # Muretto basso di collegamento sul retro tra i due tronconi (come base crollata in commons_2.jpg)
    box_local(m.PE, 3.60, 4.55, -0.35, 3.10, -5.15, -3.55)
    rilievo_corsi(rng, 3.62, 4.52, 0.80, 3.00, -5.15, side=-1, prob=0.65)


def main():
    bozza = "bozza" in sys.argv
    rng = random.Random(1001)
    kit.start()
    costruisci_deposito_tre_campate(rng)
    costruisci_pendio_macchia()
    costruisci_torre_dietro(rng)
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.MO, m.CI, m.SC, m.PC, m.PR))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(
            ob, occhi=[(x, y, 2.2) for x in (-28, 0, 28) for y in (-28, 0, 28) if (x or y)] + [(0, 0, 24)]))
    rumore = lambda v, r=0.028: ("rumore", 128, v, r)
    img = scultura.pietre_texture("torresaline_", 1580, {
        m.PO: rumore(0.14, 0.030), m.PE: rumore(0.15, 0.032), m.PC: rumore(0.14, 0.028),
        m.PR: rumore(0.14, 0.028), m.PI: rumore(0.12, 0.024), m.PN: rumore(0.16, 0.034),
        m.MO: rumore(0.12, 0.022), m.SC: rumore(0.15, 0.030), m.CI: rumore(0.13, 0.026),
        m.SL: rumore(0.10, 0.018), m.LA: rumore(0.10, 0.018), m.SE: rumore(0.10, 0.018),
        m.BU: rumore(0.04, 0.0), m.LE: rumore(0.10, 0.010), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.19, 0.032), m.VF: rumore(0.17, 0.0), m.RO: rumore(0.11, 0.018),
        m.CE: rumore(0.09, 0.014), m.BI: rumore(0.06, 0.010), m.SD: rumore(0.11, 0.016),
        m.CO: rumore(0.10, 0.018), m.VE: rumore(0.15, 0.020), m.GH: rumore(0.11, 0.016),
        m.TE: rumore(0.10, 0.016), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli (bozza={bozza})")
    kit.save()


if __name__ == "__main__":
    main()
