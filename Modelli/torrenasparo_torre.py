"""
Torre Nasparo (Tiggiano, 1565): rudere della torre costiera troncoconica (diametro 11 m alla base)
e cilindrica sopra il cordone, in pietrame irregolare con dime verticali e coronamento di conci di
carparo. Oggi resta il dente alto sul lato nord-est (circa 10,6 m), una spalla media sul lato opposto
e una profonda breccia a V invasa dalla macchia mediterranea; attorno il muretto a secco curvo del
belvedere e la scogliera calcarea.

    blender -b Modelli/torrenasparo_torre.blend --python Modelli/torrenasparo_torre.py [-- bozza]
    blender -b Modelli/torrenasparo_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti: tre foto su Wikimedia Commons (File:Torre_Nasparo_Marina_di_Tiggiano.jpg,
File:Torre_Nasparo_-_Tiggiano.JPG, File:Torre_Nasparo_Tiggiano.jpg) e voce Wikipedia.
Fonti e stime: Tools/sorgenti/torrenasparo_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from kit import box  # noqa: E402

ID = "torrenasparo_torre"
# Colori della pietra calcarea chiara (corpo basso) e dell'arenaria dorata (dente alto) da foto reali
m = tc.materiali("tnas_", {
    "PO": (0.76, 0.72, 0.63),       # pietrame chiaro calcareo
    "PE": (0.74, 0.69, 0.59),       # pietra appena più calda
    "PI": (0.78, 0.74, 0.66),       # calcare appena più chiaro
    "PN": (0.71, 0.67, 0.58),       # pietra appena più grigia
    "PC": (0.67, 0.63, 0.54),       # patina / ombra rovinata
    "PR": (0.78, 0.70, 0.54),       # conci dorati di carparo (parte alta)
    "MO": (0.75, 0.69, 0.56),       # cordone e dime verticali
    "SC": (0.75, 0.71, 0.62),       # fianchi
    "CI": (0.79, 0.75, 0.68),       # lastroni belvedere
    "SL": (0.72, 0.69, 0.63),       # gradini
    "LA": (0.68, 0.65, 0.58),       # terra/pavimento interno rudere
    "SE": (0.74, 0.71, 0.63),       # muretto a secco curvo
    "BU": (0.12, 0.11, 0.09),       # crepe/buio interno
    "LE": (0.28, 0.19, 0.13),       # legno
    "FE": (0.28, 0.28, 0.30),       # ferro
    "VI": (0.17, 0.25, 0.10),       # vegetazione scura sulle crepe
    "VF": (0.28, 0.38, 0.15),       # foglie verdi
    "RO": (0.74, 0.71, 0.64),       # rocce calcaree chiare
    "CE": (0.68, 0.65, 0.58),       # base
    "BI": (0.82, 0.79, 0.72),       # pietra chiara
    "SD": (0.60, 0.55, 0.47),       # passaggi
    "CO": (0.72, 0.68, 0.60),       # copertina muretto
    "VE": (0.34, 0.38, 0.18),       # erba dentro il rudere
    "GH": (0.70, 0.67, 0.60),       # ghiaia
    "TE": (0.62, 0.34, 0.22),       # terracotta
    "RS": (0.60, 0.52, 0.15),       # cespugli fioriti gialli (come in foto 1!)
    "RF": (0.78, 0.68, 0.18),       # fiori gialli
})

# Misure principali (Wikipedia: diametro alla base 11 m -> R0 = 5.50 m)
R0 = 5.50         # raggio esterno a terra (diametro 11,0 m)
R1 = 3.95         # raggio esterno al cordone
SPESSORE = 1.30   # spessore medio del muro della torre
ZT = 6.20         # quota del cordone torico
FONDO = -0.80     # affonda nel terreno per evitare fessure su terreno inclinato
N_SEG = 72        # segmenti attorno alla circonferenza per un profilo frastagliato naturale


def raggio_ext(z):
    """Raggio esterno: tronco di cono fino al cordone ZT, poi cilindro."""
    if z <= ZT:
        t = max(0.0, (z - 0.0) / ZT)
        return R0 + (R1 - R0) * t
    return R1


def profilo_rudere(deg):
    """Altezza del rudere (metri sopra z=0) in funzione dell'angolo in gradi:
    0° = lato belvedere/terra (verso -Y, come la foto 1), 90° = destra (verso +X),
    180° = lato mare (verso +Y), 270° = sinistra (verso -X, lato crollato basso)."""
    a = deg % 360.0
    # Punti chiave letti dalle due foto (angolo, quota in metri)
    punti = [
        (0, 4.70),      # centro della breccia a V (foto 1)
        (16, 5.20),
        (30, 7.60),     # salita verso il dente alto
        (42, 10.45),    # dente alto di sinistra/destra in foto 1
        (56, 10.65),    # colmo in conci dorati
        (72, 10.25),
        (86, 7.90),     # brusco salto verso il lato crollato (foto 2)
        (108, 6.25),
        (132, 4.85),
        (162, 3.60),    # lato mare basso
        (195, 2.85),    # punto più basso a gradoni (foto 2)
        (225, 3.35),
        (260, 4.20),
        (285, 5.45),
        (308, 6.95),    # spalla media a sinistra in foto 1
        (324, 7.25),
        (340, 6.65),
        (352, 5.20),
        (360, 4.70),
    ]
    for (a0, z0), (a1, z1) in zip(punti, punti[1:]):
        if a0 <= a <= a1:
            t = (a - a0) / max(1e-6, (a1 - a0))
            # Leggera irregolarità scalettata da pietre crollate
            noise = 0.14 * math.sin(a * 0.45) + 0.08 * math.cos(a * 1.1)
            return z0 + (z1 - z0) * t + noise
    return 4.70


def punto_cerchio(deg, r, z):
    """Coordinate nel sistema di kit.P (faccia 0 guarda verso -Y -> ang=0 a (0, z, R))."""
    rad = math.radians(deg)
    return (r * math.sin(rad), z, r * math.cos(rad))


def costruisci_torre_rudere():
    """Costruisce il volume solido e chiuso della torre troncoconica cava con cordone e dime."""
    caso = random.Random(565)
    # 1. Anelli del profilo del rudere: per ogni spicchio i, costruiamo la colonna cava chiusa
    for i in range(N_SEG):
        a0 = 360.0 * i / N_SEG
        a1 = 360.0 * (i + 1) / N_SEG
        am = (a0 + a1) * 0.5
        zt_max = profilo_rudere(am)
        # Discretizziamo verticalmente in fasce fitte (~0.75 m) per una tessitura naturale senza strisce larghe
        livelli = [FONDO, 0.0, 0.8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.5, ZT]
        if zt_max > ZT + 0.15:
            z = ZT
            while z + 0.72 < zt_max:
                z += 0.72
                livelli.append(z)
        livelli = [z for z in livelli if z < zt_max - 0.10] + [zt_max]

        for j in range(len(livelli) - 1):
            za, zb = livelli[j], livelli[j + 1]
            ra_e, rb_e = raggio_ext(za), raggio_ext(zb)
            ra_i, rb_i = max(1.8, ra_e - SPESSORE), max(1.8, rb_e - SPESSORE)
            # Scelta materiale: in alto (sopra ZT) conci dorati di carparo, sotto pietrame calcareo misto
            r = caso.random()
            if za >= ZT - 0.05:
                mat = m.PR if r > 0.3 else m.MO
            elif (am > 24 and am < 34) or (am > 78 and am < 88) or (am > 300 and am < 310):
                # Dime verticali in conci regolari (come descritto su Wikipedia!)
                mat = m.MO if r > 0.35 else m.PE
            else:
                mat = m.PO if r < 0.45 else (m.PE if r < 0.72 else (m.PI if r < 0.88 else m.PN))

            v = [
                kit.P(*punto_cerchio(a0, ra_e, za)), kit.P(*punto_cerchio(a1, ra_e, za)),
                kit.P(*punto_cerchio(a1, rb_e, zb)), kit.P(*punto_cerchio(a0, rb_e, zb)),
                kit.P(*punto_cerchio(a0, ra_i, za)), kit.P(*punto_cerchio(a1, ra_i, za)),
                kit.P(*punto_cerchio(a1, rb_i, zb)), kit.P(*punto_cerchio(a0, rb_i, zb)),
            ]
            # Solido chiuso per lo spicchio: esterno, interno, cima (se ultimo livello), base (se primo), fianchi ai bordi
            faces = [
                [0, 1, 2, 3],     # faccia esterna
                [5, 4, 7, 6],     # faccia interna
                [4, 0, 3, 7],     # taglio laterale sinistro
                [1, 5, 6, 2],     # taglio laterale destro
            ]
            if j == len(livelli) - 2:
                faces.append([3, 2, 6, 7])   # cresta del rudere
            if j == 0:
                faces.append([4, 5, 1, 0])   # fondo sotto terra
            kit.add(mat, v, faces)

        # Cordone torico sporgente sui soli tratti ancora in piedi oltre ZT
        if zt_max > ZT + 0.15:
            rc = R1
            prof = [(rc - 0.04, ZT - 0.12), (rc + 0.15, ZT - 0.08), (rc + 0.18, ZT), (rc + 0.15, ZT + 0.08), (rc - 0.04, ZT + 0.12)]
            np_ = len(prof)
            vc = [kit.P(*punto_cerchio(ang, rr, zz)) for ang in (a0, a1) for rr, zz in prof]
            fc = [[k, (k + 1) % np_, np_ + (k + 1) % np_, np_ + k] for k in range(np_)]
            fc += [list(range(np_))[::-1], list(range(np_, 2 * np_))]
            kit.add(m.MO, vc, fc)

    # 2. Terreno interno alla torre (cisterna crollata coperta di erba e pietrame)
    centro_b = kit.P(0.0, 0.45, 0.0)
    anello = [kit.P(*punto_cerchio(360.0 * i / 24, R0 - SPESSORE + 0.3, 0.35 + 0.15 * math.sin(i))) for i in range(24)]
    kit.add(m.VE, anello + [centro_b], [[i, (i + 1) % 24, 24] for i in range(24)])


def vegetazione_e_contorno():
    """Ciuffi di macchia mediterranea e fiori gialli nelle crepe, muretto a secco curvo e scogliera calcarea."""
    caso = random.Random(566)
    # 1. Vegetazione incastrata sulle crepe e nella breccia a V (esattamente come in foto 1!)
    ciuffi = [
        # (angolo_deg, quota_z, raggio, altezza, fiorito)
        (0, 4.55, 0.85, 0.65, True),    # grande cespuglio giallo-verde nella breccia a V
        (-8, 4.85, 0.72, 0.58, False),
        (12, 4.20, 0.68, 0.52, True),
        (352, 5.10, 0.58, 0.45, False),
        (340, 3.80, 0.52, 0.40, True),
        (332, 2.30, 0.55, 0.42, False),
        (18, 2.60, 0.48, 0.38, False),
        (28, 3.90, 0.45, 0.35, False),
        (5, 1.85, 0.50, 0.42, True),
        (318, 6.20, 0.50, 0.40, False),
        (64, 5.10, 0.42, 0.34, False),
        (140, 3.10, 0.60, 0.46, False),
        (180, 2.65, 0.65, 0.48, False),
        (235, 3.55, 0.58, 0.42, False),
    ]
    for idx, (ang, z, r, h, fiori) in enumerate(ciuffi):
        re = raggio_ext(z) - 0.12
        px, pz, pd = punto_cerchio(ang, re, z)
        if fiori:
            tc.cespo(m, px, pd, r, h, 800 + idx, foglie=55, z0=pz - r * 0.25, scuro=m.VI, chiaro=m.RF)
        else:
            tc.cespo(m, px, pd, r, h, 800 + idx, foglie=45, z0=pz - r * 0.25, scuro=m.VI, chiaro=m.VF)

    # 2. Muretto basso a secco curvo del belvedere davanti alla torre (lato foto 1: faccia 0 -> d positivo)
    punti_muro = []
    for i in range(13):
        ang = -68.0 + 136.0 * i / 12.0
        rad = math.radians(ang)
        rm = 7.85 + 0.35 * math.sin(i * 0.6)
        punti_muro.append((rm * math.sin(rad), rm * math.cos(rad)))
    tc.muretto(m, punti_muro, alto=0.68, largo=0.48, seme=567, sassi=0.7)

    # 3. Camminamento continuo di lastroni tangenti lungo la curva del belvedere (come in foto 1)
    for i in range(17):
        ang = -58.0 + 116.0 * i / 16.0
        rad = math.radians(ang)
        rl = 8.92 + 0.08 * math.sin(i * 1.1)
        lx, ld = rl * math.sin(rad), rl * math.cos(rad)
        tx, td = math.cos(rad), -math.sin(rad)
        nx, nd = math.sin(rad), math.cos(rad)
        hw, hl = 0.42, 0.34
        pts = [
            (lx - tx * hw - nx * hl, ld - td * hw - nd * hl),
            (lx + tx * hw - nx * hl, ld + td * hw - nd * hl),
            (lx + tx * hw + nx * hl, ld + td * hw + nd * hl),
            (lx - tx * hw + nx * hl, ld - td * hw + nd * hl),
        ]
        vb = [kit.P(px, -0.04, pd) for px, pd in pts] + [kit.P(px, 0.08, pd) for px, pd in pts]
        kit.add(m.CI, vb, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])

    # 4. Scogliera calcarea chiara continua attorno ai fianchi e dietro la torre (lato crollato/mare)
    for i in range(18):
        ang = 68.0 + 224.0 * i / 17.0
        rad = math.radians(ang)
        rr = 6.05 + caso.uniform(-0.35, 0.55)
        rx, rd = rr * math.sin(rad), rr * math.cos(rad)
        tc.masso(m.RO, rx, rd, -0.10, caso.uniform(0.95, 1.35), 900 + i, alto=caso.uniform(0.42, 0.72), m=8)


def costruisci():
    costruisci_torre_rudere()
    vegetazione_e_contorno()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.50
    ob["lod1_fermi"] = ",".join((m.PO, m.PE, m.PI, m.PN, m.PR, m.MO, m.SE, m.RO))
    ob["lod1_via"] = ",".join((m.VF, m.RF))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-12, 0, 12) for y in (-12, 0, 12) if (x or y)]))
    rumore = lambda v, r=0.008: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 7, 4, v, fuga, ms)
    img = scultura.pietre_texture("torrenasparo_", 1565, {
        m.PO: conci(0.06, 0.85, 0.06), m.PE: conci(0.075, 0.82, 0.07), m.PI: conci(0.05, 0.88, 0.05),
        m.PN: conci(0.07, 0.86, 0.07), m.PC: conci(0.08, 0.84, 0.09), m.PR: conci(0.055, 0.88, 0.06),
        m.MO: rumore(0.09, 0.015), m.SC: conci(0.06, 0.86, 0.06), m.CI: rumore(0.06, 0.01),
        m.SL: rumore(0.07, 0.01), m.LA: rumore(0.10, 0.015), m.SE: conci(0.08, 0.78, 0.08),
        m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0), m.FE: rumore(0.05, 0.0),
        m.VI: rumore(0.20, 0.04), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.15, 0.03),
        m.CE: rumore(0.07, 0.008), m.BI: rumore(0.05, 0.006), m.SD: rumore(0.08, 0.01),
        m.CO: rumore(0.07, 0.01), m.VE: rumore(0.16, 0.02), m.GH: rumore(0.12, 0.02),
        m.TE: rumore(0.08, 0.01), m.RS: rumore(0.14, 0.02), m.RF: rumore(0.14, 0.02),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
