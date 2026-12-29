"""
Torre Specchia Grande (Corsano): basamento troncoconico intonacato liscio con cordone torico e
parapetto superiore, caratterizzato dalla scala esterna elicoidale in muratura che sale lungo la
parete fino al terrazzo, e dalla casermetta quadrangolare in conci chiari addossata sul lato terra
(costruita nel XX secolo).

    blender -b Modelli/torrespecchiagrande_torre.blend --python Modelli/torrespecchiagrande_torre.py [-- bozza]
    blender -b Modelli/torrespecchiagrande_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti: due foto su Wikimedia Commons (File:30A_-_Torre_Specchia_Grande.jpg,
File:30B_-_Torre_Specchia_Grande.jpg, CC BY-SA 4.0) e voce Wikipedia.
Fonti e stime: Tools/sorgenti/torrespecchiagrande_torre/LEGGIMI.md.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from kit import box  # noqa: E402

ID = "torrespecchiagrande_torre"
m = tc.materiali("tsgr_", {
    "PO": (0.79, 0.77, 0.71),       # conci chiari grigi casermetta
    "PE": (0.76, 0.74, 0.68),       # conci attico
    "PI": (0.85, 0.78, 0.66),       # intonaco crema caldo della torre (stacca dalla casermetta!)
    "PN": (0.77, 0.71, 0.60),       # intonaco leggermente patinato
    "PC": (0.72, 0.66, 0.56),       # patina più scura sotto il cordone
    "PR": (0.77, 0.72, 0.64),       # gradini / spalle scala
    "MO": (0.74, 0.70, 0.62),       # cordone, cimasa e cornicione casermetta
    "SC": (0.78, 0.74, 0.66),       # fianchi
    "CI": (0.82, 0.79, 0.72),       # davanzali e zoccolo chiaro
    "SL": (0.76, 0.73, 0.66),       # gradini della scala esterna
    "LA": (0.72, 0.69, 0.62),       # pavimento terrazzo e tetto casermetta
    "SE": (0.76, 0.73, 0.66),       # muretto a secco di fondo
    "BU": (0.09, 0.08, 0.07),       # interno vani (buio)
    "LE": (0.28, 0.19, 0.13),       # porta scura casermetta
    "FE": (0.34, 0.23, 0.18),       # inferriate color ferro ruggine (come foto 30A)
    "VI": (0.18, 0.26, 0.10),       # erba/cespugli scuri
    "VF": (0.28, 0.37, 0.14),       # foglie verdi
    "RO": (0.75, 0.72, 0.65),       # pietra chiara
    "CE": (0.74, 0.72, 0.67),       # base cemento
    "BI": (0.86, 0.84, 0.79),       # vialetto chiaro ghiaia/pietra
    "SD": (0.64, 0.59, 0.51),       # passaggi
    "CO": (0.74, 0.71, 0.64),       # copertina
    "VE": (0.32, 0.40, 0.18),       # prato attorno
    "GH": (0.82, 0.80, 0.75),       # ghiaia
    "TE": (0.62, 0.34, 0.22),       # terracotta
    "RS": (0.50, 0.18, 0.15),
    "RF": (0.70, 0.26, 0.22),
})

# Misure principali della torre troncoconica (calibrate sulle foto 30A e 30B)
R0 = 4.90         # raggio a terra (diametro ~9,8 m)
R1 = 4.10         # raggio al cordone
R2 = 3.95         # raggio in cima al parapetto
ZT = 5.05         # quota cordone torico
ZP = 6.75         # quota cima del parapetto
FONDO = -0.60
N_SEG = 64


def raggio(z):
    if z <= ZT:
        return R0 + (R1 - R0) * max(0.0, z / ZT)
    return R1 + (R2 - R1) * min(1.0, (z - ZT) / (ZP - ZT))


def p3(deg, r, z):
    rad = math.radians(deg)
    return (r * math.sin(rad), z, r * math.cos(rad))


def corpo_torre():
    """Basamento troncoconico intonacato liscio, cordone torico, parapetto e scala esterna elicoidale."""
    # Anello esterno e interno chiuso (senza facce girate male in Unity)
    prof = [
        (R0 + 0.18, FONDO), (R0 + 0.18, 0.14), (R0, 0.18),
        (R1, ZT - 0.10), (R1 + 0.18, ZT - 0.06), (R1 + 0.21, ZT), (R1 + 0.18, ZT + 0.06), (R1, ZT + 0.10),
        (R2, ZP - 0.10), (R2 + 0.09, ZP - 0.06), (R2 + 0.09, ZP + 0.06), (R2 - 0.55, ZP + 0.06),
        (R2 - 0.55, ZP - 0.70), (0.0, ZP - 0.70), (0.0, FONDO),
    ]
    np_ = len(prof)
    for i in range(N_SEG):
        a0, a1 = 360.0 * i / N_SEG, 360.0 * (i + 1) / N_SEG
        v = [kit.P(*p3(ang, rr, zz)) for ang in (a0, a1) for rr, zz in prof]
        for k in range(np_ - 1):
            # Salta gli spicchi degenerati sul centro (r=0)
            if prof[k][0] == 0.0 and prof[k + 1][0] == 0.0:
                continue
            mat = m.MO if (3 <= k <= 6 or 8 <= k <= 10) else (m.LA if k >= 11 else (m.CI if k <= 1 else m.PI))
            kit.add(mat, [v[k], v[k + 1], v[np_ + k + 1], v[np_ + k]], [[0, 1, 2, 3]])

    # Doccione/foro rettangolare scuro sul parapetto lato mare (foto 30A: ang ~ 0°)
    px, pz, pd = p3(0.0, R2 + 0.02, ZT + 1.05)
    box(m.BU, px - 0.18, px + 0.18, pz - 0.13, pz + 0.13, pd - 0.15, pd + 0.06)
    box(m.MO, px - 0.24, px + 0.24, pz - 0.18, pz - 0.13, pd - 0.10, pd + 0.10)
    box(m.MO, px - 0.24, px + 0.24, pz + 0.13, pz + 0.18, pd - 0.10, pd + 0.10)

    # Scala esterna elicoidale addossata alla parete (foto 30B: sale sul lato sinistro/est-sud -> angolo 110° -> 225°)
    n_grad = 24
    ang0, ang1 = 108.0, 218.0
    for i in range(n_grad):
        t0, t1 = i / n_grad, (i + 1) / n_grad
        a0, a1 = ang0 + (ang1 - ang0) * t0, ang0 + (ang1 - ang0) * t1
        z_top = (ZP - 0.08) * t1
        # Sostegno in muratura sotto il gradino fino a terra
        ri0, ri1 = raggio(z_top) - 0.15, raggio(0.0) - 0.15
        ro_t = raggio(z_top) + 0.85
        ro_b = raggio(0.0) + 0.85
        v = [
            kit.P(*p3(a0, ri1, FONDO)), kit.P(*p3(a1, ri1, FONDO)),
            kit.P(*p3(a1, ro_b, FONDO)), kit.P(*p3(a0, ro_b, FONDO)),
            kit.P(*p3(a0, ri0, z_top)), kit.P(*p3(a1, ri0, z_top)),
            kit.P(*p3(a1, ro_t, z_top)), kit.P(*p3(a0, ro_t, z_top)),
        ]
        faces = [[0, 1, 2, 3], [4, 7, 6, 5], [1, 5, 6, 2], [0, 3, 7, 4], [2, 6, 7, 3], [0, 4, 5, 1]]
        kit.add(m.PR, v, faces)
        # Pedata in pietra sporgente appena di 4 cm sopra il blocco
        vp = [
            kit.P(*p3(a0 - 0.3, ri0, z_top)), kit.P(*p3(a1 + 0.3, ri0, z_top)),
            kit.P(*p3(a1 + 0.3, ro_t + 0.05, z_top)), kit.P(*p3(a0 - 0.3, ro_t + 0.05, z_top)),
            kit.P(*p3(a0 - 0.3, ri0, z_top + 0.07)), kit.P(*p3(a1 + 0.3, ri0, z_top + 0.07)),
            kit.P(*p3(a1 + 0.3, ro_t + 0.05, z_top + 0.07)), kit.P(*p3(a0 - 0.3, ro_t + 0.05, z_top + 0.07)),
        ]
        kit.add(m.SL, vp, faces)


def casermetta():
    """Corpo di fabbrica quadrangolare in conci chiari addossato sul lato sinistro/terra (foto 30A)."""
    x0, x1 = -10.8, -3.5
    d0, d1 = -3.8, 1.8
    h = 4.35
    # Corpo principale
    box(m.PO, x0, x1, FONDO, h, d0, d1)
    # Cornicione e attico basso
    box(m.MO, x0 - 0.16, x1 + 0.16, h - 0.25, h + 0.05, d0 - 0.16, d1 + 0.16)
    box(m.PE, x0 - 0.08, x1 + 0.08, h + 0.05, h + 0.55, d0 - 0.08, d1 + 0.08)
    box(m.MO, x0 - 0.14, x1 + 0.14, h + 0.55, h + 0.68, d0 - 0.14, d1 + 0.14)
    # Tetto piano incassato
    box(m.LA, x0 + 0.25, x1 - 0.25, h + 0.10, h + 0.32, d0 + 0.25, d1 - 0.25)

    # Finestra alta rettangolare con inferriata color ferro ruggine sulla facciata frontale (+d = d1)
    fx = -7.65
    fw, fz0, fz1 = 1.15, 1.10, 3.05
    box(m.BU, fx - fw / 2, fx + fw / 2, fz0, fz1, d1 - 0.08, d1 + 0.04)
    box(m.CI, fx - fw / 2 - 0.14, fx + fw / 2 + 0.14, fz0 - 0.12, fz0 + 0.02, d1 - 0.05, d1 + 0.16)
    box(m.MO, fx - fw / 2 - 0.12, fx - fw / 2, fz0, fz1 + 0.12, d1 - 0.04, d1 + 0.10)
    box(m.MO, fx + fw / 2, fx + fw / 2 + 0.12, fz0, fz1 + 0.12, d1 - 0.04, d1 + 0.10)
    box(m.MO, fx - fw / 2 - 0.14, fx + fw / 2 + 0.14, fz1, fz1 + 0.18, d1 - 0.04, d1 + 0.12)
    # Inferriata ben leggibile davanti al fondo buio
    for dx in (-0.40, -0.14, 0.14, 0.40):
        box(m.FE, fx + dx - 0.025, fx + dx + 0.025, fz0 + 0.02, fz1 - 0.02, d1 + 0.05, d1 + 0.09)
    for zz in (1.55, 2.08, 2.60):
        box(m.FE, fx - fw / 2 + 0.02, fx + fw / 2 - 0.02, zz - 0.025, zz + 0.025, d1 + 0.05, d1 + 0.09)

    # Seconda finestra più piccola sul fianco sinistro (x = x0)
    box(m.BU, x0 - 0.04, x0 + 0.08, 1.40, 2.85, -1.6, -0.5)
    box(m.CI, x0 - 0.14, x0 + 0.04, 1.28, 1.42, -1.72, -0.38)
    box(m.MO, x0 - 0.10, x0 + 0.04, 2.85, 3.00, -1.72, -0.38)
    for dz in (-1.35, -1.05, -0.75):
        box(m.FE, x0 - 0.09, x0 - 0.05, 1.42, 2.83, dz - 0.022, dz + 0.022)

    # Porta d'ingresso verso la torre sul lato destro della facciata frontale
    px = -5.10
    box(m.BU, px - 0.55, px + 0.55, 0.0, 2.55, d1 - 0.08, d1 + 0.04)
    box(m.LE, px - 0.50, px + 0.50, 0.02, 2.50, d1 - 0.04, d1 + 0.06)
    box(m.MO, px - 0.68, px - 0.55, 0.0, 2.68, d1 - 0.04, d1 + 0.12)
    box(m.MO, px + 0.55, px + 0.68, 0.0, 2.68, d1 - 0.04, d1 + 0.12)
    box(m.MO, px - 0.70, px + 0.70, 2.55, 2.72, d1 - 0.04, d1 + 0.14)


def contorno():
    """Zoccolo/piazzale di pietra attorno alla scala e muretto a secco basso sul retro."""
    # Piastra sottile chiara di ghiaia/cemento attorno al piede della torre lato foto 30A
    box(m.BI, -4.5, 5.5, -0.15, 0.04, 4.2, 6.8)
    # Tratto di muretto a secco basso dietro sul lato est/nord (foto 30A)
    punti = [(5.2, 2.8), (7.6, 2.4), (9.8, 1.6), (11.2, 0.2)]
    tc.muretto(m, punti, alto=0.82, largo=0.50, seme=571, sassi=0.7)


def costruisci():
    corpo_torre()
    casermetta()
    contorno()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.50
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.PR, m.MO, m.SL, m.LA, m.SE, m.BU, m.LE))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-14, 0, 14) for y in (-14, 0, 14) if (x or y)]))
    rumore = lambda v, r=0.008: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 7, 4, v, fuga, ms)
    img = scultura.pietre_texture("torrespecchiagrande_", 1570, {
        m.PO: conci(0.045, 0.90, 0.04), m.PE: conci(0.055, 0.88, 0.05),
        m.PI: rumore(0.055, 0.012), m.PN: rumore(0.065, 0.015), m.PC: rumore(0.075, 0.018),
        m.PR: rumore(0.06, 0.012), m.MO: rumore(0.075, 0.012), m.SC: rumore(0.06, 0.012),
        m.CI: rumore(0.05, 0.008), m.SL: rumore(0.06, 0.01), m.LA: rumore(0.08, 0.012),
        m.SE: conci(0.08, 0.78, 0.08), m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0),
        m.FE: rumore(0.06, 0.0), m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0),
        m.RO: rumore(0.12, 0.02), m.CE: rumore(0.06, 0.008), m.BI: rumore(0.05, 0.006),
        m.SD: rumore(0.08, 0.01), m.CO: rumore(0.07, 0.01), m.VE: rumore(0.16, 0.02),
        m.GH: rumore(0.09, 0.015), m.TE: rumore(0.08, 0.01), m.RS: rumore(0.12, 0.01), m.RF: rumore(0.12, 0.01),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
