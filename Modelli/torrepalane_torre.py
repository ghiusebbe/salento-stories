"""
Torre Palane (Marina Serra, Tricase, XVI sec.): torre costiera quadrata in blocchi di arenaria locale,
con piede a scarpa, cordone, fila fitta di beccatelli, sopraelevazione sul lato sud-ovest con grande
caditoia sporgente e finestrella rettangolare, porta alla base e terrazzino con pilastrini e catene.

    blender -b Modelli/torrepalane_torre.blend --python Modelli/torrepalane_torre.py [-- bozza]
    blender -b Modelli/torrepalane_torre.blend --python Tools/blender_landmark.py -- esporta

Riferimenti: cinque foto su Wikimedia Commons (Category:Torre Palane (Marina Serra, Tricase)) e voce Wikipedia.
Fonti e stime: Tools/sorgenti/torrepalane_torre/LEGGIMI.md.
Facce (convenzione torri_cesareo.quattro):
  0 = facciata nord-ovest (ingresso, terrazzino con pilastrini e catene, sopraelevazione a destra)
  1 = fianco sud-ovest (grande caditoia a sinistra, finestra ad arco sotto di essa, sopraelevazione intera)
  2 = retro sud-est lato mare (finestrella ribassata, sopraelevazione a sinistra)
  3 = fianco nord-est (lato non fotografato da vicino: stimato)
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from galatone_crocifisso import prisma  # noqa: E402
from kit import ball, box, tube, wedge  # noqa: E402
from scultura import corsa, lastra  # noqa: E402

ID = "torrepalane_torre"
# Colori dell'arenaria chiara dorata di Marina Serra (da foto in luce diurna, senza tinta arancio)
m = tc.materiali("tpal_", {
    "PO": (0.79, 0.72, 0.59),       # conci base (arenaria chiara dorata)
    "PE": (0.75, 0.68, 0.55),       # conci leggermente più caldi/consumati
    "PI": (0.81, 0.75, 0.63),       # conci appena più chiari
    "PN": (0.72, 0.66, 0.55),       # conci appena più grigi (parapetto/patina)
    "PC": (0.67, 0.61, 0.52),       # patina leggermente più scura in alto
    "PR": (0.74, 0.68, 0.57),       # parapetti, mensole, beccatelli
    "MO": (0.73, 0.66, 0.54),       # cordoni e spalle dei vani
    "SC": (0.78, 0.71, 0.58),       # fianchi
    "CI": (0.80, 0.75, 0.65),       # lastre / cornici
    "SL": (0.73, 0.70, 0.64),       # gradini / panchina
    "LA": (0.70, 0.67, 0.60),       # lastrico / terrazzo
    "SE": (0.66, 0.62, 0.54),       # pietrame
    "BU": (0.08, 0.07, 0.06),       # interno vani (buio)
    "LE": (0.28, 0.19, 0.13),       # portone legno scuro caldo
    "FE": (0.30, 0.30, 0.32),       # inferriate e catene grigio ferro leggibile
    "VI": (0.17, 0.25, 0.10),       # cespugli scuri
    "VF": (0.28, 0.37, 0.15),       # cespugli chiari
    "RO": (0.71, 0.68, 0.61),       # roccia calcarea chiara di Marina Serra
    "CE": (0.70, 0.68, 0.64),       # terrazzino di cemento
    "BI": (0.84, 0.80, 0.71),       # pietra chiara pilastrini
    "SD": (0.60, 0.55, 0.47),       # passaggi
    "CO": (0.70, 0.65, 0.55),       # copertina
    "VE": (0.36, 0.39, 0.20),       # erba rada
    "GH": (0.72, 0.69, 0.62),       # ghiaia
    "TE": (0.62, 0.34, 0.22),       # terracotta
    "RS": (0.48, 0.18, 0.15),       # fiori scuri
    "RF": (0.72, 0.26, 0.22),       # fiori chiari
})

# Misure in metri (scala dalla porta moderna ~2,25 m;Wikipedia riporta ~15 m totali col basamento roccioso)
H = 4.60          # mezzo lato del corpo parallelepipedo sopra il cordone (lato 9,20 m)
SCARPA = 0.55     # sporgenza della scarpa a terra (lato alla base 10,30 m)
ZT = 4.10         # quota del cordone marcapiano
ZC = 9.80         # quota della fila di beccatelli / cornice superiore
ZP = 11.75        # quota del parapetto principale
ZS = 13.55        # quota della sopraelevazione (lato caditoia)
FONDO = -0.80     # muri scendono sotto lo zero per coprire dislivelli della roccia

T = tc.Torre(m, H, SCARPA, ZT, ZC, seme=507, fondo=FONDO, corso=0.28)
T.quanti = {m.PE: 0.24, m.PO: 0.08, m.PN: 0.12, m.PC: 0.10}


def scegli_pietra(k):
    """Variazione fine e naturale dei corsi di arenaria, senza chiazze geometriche a mimetica."""
    def f(x, z):
        # Rumore deterministico per posizione del blocco (non onde diagonali ampie)
        h = math.sin(x * 12.9898 + z * 78.233 + k * 37.719) * 43758.5453
        r = h - math.floor(h)
        n = tc.macchie(x, z, 0.95, 1.15, k * 2.3 + 0.7) * 0.4
        if z > ZC - 0.1:
            return m.PC if (r + n * 0.3) > 0.62 else m.PN
        if z < ZT:
            if r < 0.25:
                return m.PI
            if r < 0.65:
                return m.PO
            return m.PE if r < 0.88 else m.PN
        v = r + n * 0.15
        if v < 0.20:
            return m.PI
        if v < 0.58:
            return m.PO
        if v < 0.82:
            return m.PE
        return m.PN
    return f


def finestra_ribassata(cx, z0, w, h, prof=0.28, grata=True):
    """Finestrella bassa ad arco ribassato incassata con davanzale, archivolto e inferriata."""
    hw = w / 2
    zb = z0 + h * 0.72
    r = (hw * hw + (h - (zb - z0)) ** 2) / (2 * max(0.05, h - (zb - z0)))
    # Contorno apertura: davanzale + fianchi + arco ribassato
    pts = [(-hw, z0), (hw, z0), (hw, zb)]
    n = 8
    for i in range(1, n):
        t = i / n
        ax = hw - w * t
        az = zb + (math.sqrt(max(0.0, r * r - ax * ax)) - math.sqrt(max(0.0, r * r - hw * hw)))
        pts.append((ax, az))
    pts.append((-hw, zb))
    # Spostiamo in cx
    pts = [(cx + px, pz) for px, pz in pts]
    # Cornice di spalla / archivolto leggermente sporgente
    ext = [(cx + (px - cx) * 1.18, pz + (0.08 if pz > zb else -0.04)) for px, pz in pts]
    # Fondo scuro dentro il vano
    prisma(m.BU, pts, -prof, -0.04)
    # Davanzale sporgente
    box(m.MO, cx - hw - 0.10, cx + hw + 0.10, z0 - 0.10, z0 + 0.02, -prof, 0.08)
    # Arco/ghiera in conci sopra
    for i in range(2, len(pts) - 1):
        p0, p1 = pts[i], pts[i + 1]
        e0, e1 = ext[i], ext[i + 1]
        prisma(m.MO, [p0, p1, e1, e0], -prof, 0.04)
    # Inferriata in ferro leggibile davanti al fondo buio
    if grata:
        for dx in (-hw * 0.48, 0.0, hw * 0.48):
            box(m.FE, cx + dx - 0.022, cx + dx + 0.022, z0 + 0.02, z0 + h * 0.88, -0.05, -0.01)
        box(m.FE, cx - hw + 0.02, cx + hw - 0.02, z0 + h * 0.40, z0 + h * 0.45, -0.05, -0.01)


def finestra_arco(cx, z0, w, h, prof=0.34):
    """Porta originaria del primo piano trasformata in finestra ad arco a tutto sesto con inferriata."""
    hw = w / 2
    zb = z0 + h - hw
    # Arco a tutto sesto salendo da destra a sinistra
    arco = [(cx + hw * math.cos(math.pi * i / 10), zb + hw * math.sin(math.pi * i / 10)) for i in range(11)]
    pts = [(cx - hw, z0), (cx + hw, z0)] + arco
    prisma(m.BU, pts, -prof, -0.08)
    # Davanzale e stipiti
    box(m.MO, cx - hw - 0.12, cx + hw + 0.12, z0 - 0.12, z0 + 0.02, -prof, 0.09)
    box(m.MO, cx - hw - 0.11, cx - hw, z0, zb, -prof, 0.06)
    box(m.MO, cx + hw, cx + hw + 0.11, z0, zb, -prof, 0.06)
    # Ghiera dell'arco
    for i in range(10):
        a0, a1 = math.pi * i / 10, math.pi * (i + 1) / 10
        r_in, r_out = hw, hw + 0.15
        q = [
            (cx + r_in * math.cos(a0), zb + r_in * math.sin(a0)),
            (cx + r_in * math.cos(a1), zb + r_in * math.sin(a1)),
            (cx + r_out * math.cos(a1), zb + r_out * math.sin(a1)),
            (cx + r_out * math.cos(a0), zb + r_out * math.sin(a0)),
        ]
        prisma(m.MO, q, -prof, 0.06)
    # Inferriata a sbarre verticali e orizzontali ben visibili
    for dx in (-hw * 0.62, -hw * 0.21, hw * 0.21, hw * 0.62):
        zt = zb + math.sqrt(max(0.0, hw * hw - dx * dx))
        box(m.FE, cx + dx - 0.022, cx + dx + 0.022, z0 + 0.02, zt - 0.02, -0.06, -0.02)
    for frac in (0.28, 0.56, 0.80):
        zz = z0 + (zb - z0) * frac
        box(m.FE, cx - hw + 0.02, cx + hw - 0.02, zz - 0.022, zz + 0.022, -0.06, -0.02)


def porta_ingresso(cx, w, h):
    """Porta moderna alla base della faccia nord-ovest (lato scarpa): stipiti, architrave, doghe in legno e sbarre."""
    hw = w / 2
    s_b = T.esce(0.0)
    s_t = T.esce(h)
    # Vano scuro di sfondo
    prisma(m.BU, [(cx - hw, -0.05), (cx + hw, -0.05), (cx + hw, h), (cx - hw, h)], -0.35, s_b - 0.02)
    # Anta in legno scuro leggermente incassata ma ben leggibile
    box(m.LE, cx - hw + 0.03, cx + hw - 0.03, 0.02, h - 0.04, 0.14, s_t + 0.02)
    # Doghe / montanti verticali in rilievo e sbarre orizzontali
    for dx in (-hw * 0.55, 0.0, hw * 0.55):
        box(m.FE, cx + dx - 0.020, cx + dx + 0.020, 0.04, h - 0.06, s_t + 0.01, s_t + 0.045)
    for zz in (0.62, 1.25, 1.88):
        box(m.FE, cx - hw + 0.03, cx + hw - 0.03, zz - 0.025, zz + 0.025, s_t + 0.01, s_t + 0.048)
    # Cornice di pietra
    box(m.MO, cx - hw - 0.15, cx - hw, -0.10, h + 0.14, 0.0, s_b + 0.04)
    box(m.MO, cx + hw, cx + hw + 0.15, -0.10, h + 0.14, 0.0, s_b + 0.04)
    box(m.MO, cx - hw - 0.18, cx + hw + 0.18, h, h + 0.20, 0.0, s_t + 0.12)


def beccatelli(x0, x1, z0=9.30, z1=9.80, passo=0.68, sp=0.22):
    """Fila fitta di mensoline / beccatelli in pietra che reggono il parapetto."""
    n = max(2, int((x1 - x0) / passo))
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        T.mensola(x, 0.11, z0, z1, sp, m.PR)
    # Fascia orizzontale appena sopra i beccatelli
    box(m.MO, x0 - 0.14, x1 + 0.14, z1 - 0.02, z1 + 0.16, -0.05, sp + 0.05)


def caditoia(cx, z0=10.65, z1=12.60, w=1.22, sp=0.74):
    """Grande caditoia sporgente della sopraelevazione (faccia sud-ovest), retta da due mensoloni."""
    hw = w / 2
    # Due mensoloni sagomati
    for s in (-1, 1):
        T.mensola(cx + s * (hw - 0.14), 0.15, z0 - 0.68, z0 + 0.04, sp, m.PR)
    # Parapetto/corpo della caditoia (aperto sotto!)
    box(m.PR, cx - hw, cx - hw + 0.22, z0, z1, -0.05, sp)          # fianco sx
    box(m.PR, cx + hw - 0.22, cx + hw, z0, z1, -0.05, sp)          # fianco dx
    box(m.PR, cx - hw, cx + hw, z0, z1, sp - 0.22, sp)             # fronte
    box(m.MO, cx - hw - 0.04, cx + hw + 0.04, z1 - 0.12, z1 + 0.08, -0.05, sp + 0.05)  # cimasa inclinata
    # Ombra/buco della caditoia sul fondo
    box(m.BU, cx - hw + 0.22, cx + hw - 0.22, z0, z0 + 0.26, 0.02, sp - 0.22)
    # Piccola feritoia quadrata sulla fronte della caditoia
    box(m.BU, cx - 0.11, cx + 0.11, z0 + 1.05, z0 + 1.30, sp - 0.23, sp + 0.02)
    box(m.MO, cx - 0.15, cx + 0.15, z0 + 1.00, z0 + 1.05, sp - 0.12, sp + 0.03)


def corpo_torre():
    """Costruisce i 4 muri a scarpa con conci, cordone, vani, beccatelli, sopraelevazione e terrazzo."""
    # Vani per ogni faccia: (x0, x1, z0, z1, profondità) -> lascia il foro nella pelle di conci
    vani = {
        0: [(-1.65, -0.55, -0.05, 2.25, -0.35), (-0.82, 0.12, 4.90, 5.75, -0.30)],
        1: [(-2.28, -1.22, 4.65, 6.25, -0.35), (1.28, 2.12, 4.85, 5.55, -0.28),
            (0.42, 1.02, 11.65, 12.75, -0.28), (0.42, 0.68, 1.52, 1.78, -0.25)],
        2: [(-0.78, 0.08, 4.90, 5.55, -0.28), (0.92, 1.18, 1.38, 1.64, -0.25)],
        3: [(-0.35, 0.35, 5.10, 5.95, -0.28)],
    }

    # Nucleo interno solido (così non si vede mai attraverso le fessure fra i conci)
    tc.tronco(m.POn, H + SCARPA - 0.18, FONDO, H - 0.18, ZT)
    box(m.POn, -H + 0.18, H - 0.18, ZT, ZP - 0.35, -H + 0.18, H - 0.18)

    # Le quattro pareti in conci
    for k in range(4):
        T.parete(k, scegli_pietra(k), vani[k])
        T.fondo_lontano(k, vani[k], m.POn, m.PNn)

    # Cordone torico marcapiano su tutto il perimetro
    corsa(m.MO, T.giro(0.0), [(0.0, ZT - 0.10), (0.14, ZT - 0.08), (0.18, ZT), (0.14, ZT + 0.08), (0.0, ZT + 0.10)])

    # Dettagli faccia per faccia
    for k, h in T.quattro():
        if k == 0:
            # Facciata nord-ovest: porta, finestrella ribassata, beccatelli, sopraelevazione a destra
            porta_ingresso(-1.10, 1.10, 2.25)
            finestra_ribassata(-0.35, 4.90, 0.94, 0.82, prof=0.28)
            beccatelli(-h + 0.18, h - 0.18, ZC - 0.50, ZC, passo=0.68, sp=0.22)
            # Parapetto base a sinistra, sopraelevazione a destra (da x=-0.50 fino allo spigolo +h)
            box(m.PNn, -h - 0.14, -0.50, ZC + 0.14, ZP, -0.55, 0.16)
            box(m.PNn, -h - 0.16, -0.50, ZP - 0.18, ZP + 0.04, -0.58, 0.18)
            box(m.PNn, -0.50, h + 0.16, ZC + 0.14, ZS, -0.55, 0.16)
            box(m.PNn, -0.50, h + 0.18, ZS - 0.16, ZS + 0.04, -0.58, 0.18)

        elif k == 1:
            # Fianco sud-ovest: finestra ad arco, finestrella ribassata, feritoia, caditoia, sopraelevazione intera
            finestra_arco(-1.75, 4.65, 1.06, 1.60, prof=0.34)
            finestra_ribassata(1.70, 4.85, 0.84, 0.70, prof=0.28)
            box(m.BU, -0.22, -0.06, 7.20, 8.75, -0.22, 0.02)     # sottile feritoia verticale
            box(m.BU, 0.42, 0.68, 1.52, 1.78, -0.25, T.esce(1.65) + 0.01)
            beccatelli(-h + 0.18, h - 0.18, ZC - 0.50, ZC, passo=0.68, sp=0.22)
            # Sopraelevazione su tutta la faccia con foro per la finestrella rettangolare
            box(m.PNn, -h - 0.16, 0.42, ZC + 0.14, ZS, -0.55, 0.16)
            box(m.PNn, 1.02, h + 0.16, ZC + 0.14, ZS, -0.55, 0.16)
            box(m.PNn, 0.42, 1.02, ZC + 0.14, 11.65, -0.55, 0.16)
            box(m.PNn, 0.42, 1.02, 12.75, ZS, -0.55, 0.16)
            box(m.PNn, -h - 0.18, h + 0.18, ZS - 0.16, ZS + 0.04, -0.58, 0.18)
            # Cornice chiara della finestrella rettangolare
            box(m.CI, 0.34, 1.10, 11.58, 11.66, -0.28, 0.21)
            box(m.CI, 0.34, 1.10, 12.74, 12.82, -0.28, 0.21)
            box(m.CI, 0.34, 0.43, 11.65, 12.75, -0.28, 0.21)
            box(m.CI, 1.01, 1.10, 11.65, 12.75, -0.28, 0.21)
            box(m.BU, 0.42, 1.02, 11.65, 12.75, -0.35, 0.10)
            # Grande caditoia sporgente sopra la finestra ad arco
            caditoia(-1.75, z0=10.65, z1=12.60, w=1.22, sp=0.74)

        elif k == 2:
            # Retro sud-est (mare): finestrella ribassata, foro in scarpa, sopraelevazione a sinistra
            finestra_ribassata(-0.35, 4.90, 0.86, 0.65, prof=0.28)
            box(m.BU, 0.92, 1.18, 1.38, 1.64, -0.25, T.esce(1.50) + 0.01)
            beccatelli(-h + 0.18, h - 0.18, ZC - 0.50, ZC, passo=0.68, sp=0.22)
            # Sopraelevazione a sinistra (continua dallo spigolo della faccia 1), parapetto base a destra
            box(m.PNn, -h - 0.16, 0.40, ZC + 0.14, ZS, -0.55, 0.16)
            box(m.PNn, -h - 0.18, 0.40, ZS - 0.16, ZS + 0.04, -0.58, 0.18)
            box(m.PNn, 0.40, h + 0.14, ZC + 0.14, ZP, -0.55, 0.16)
            box(m.PNn, 0.40, h + 0.16, ZP - 0.18, ZP + 0.04, -0.58, 0.18)

        else:
            # Fianco nord-est (stimato): una finestrella ribassata e beccatelli
            finestra_ribassata(0.0, 5.10, 0.72, 0.82, prof=0.28)
            beccatelli(-h + 0.18, h - 0.18, ZC - 0.50, ZC, passo=0.68, sp=0.22)
            box(m.PNn, -h - 0.14, h + 0.14, ZC + 0.14, ZP, -0.55, 0.16)
            box(m.PNn, -h - 0.16, h + 0.16, ZP - 0.18, ZP + 0.04, -0.58, 0.18)

    # Terrazzo pavimentato interno al parapetto
    box(m.LA, -H + 0.35, H - 0.35, ZP - 1.10, ZP - 0.85, -H + 0.35, H - 0.35)
    # Volume interno coperto della sopraelevazione (stanza di guardia/scala in alto a sud-ovest)
    box(m.PNn, -0.50, H - 0.30, ZP - 0.90, ZS - 0.30, -H + 0.30, H - 0.30)
    box(m.LA, -0.45, H - 0.35, ZS - 0.30, ZS - 0.18, -H + 0.35, H - 0.35)

    # Piccola cupoletta/botola di pietra sul terrazzo (lato nord-est, sbuca sopra il parapetto come in foto 1)
    kit.lathe(m.PR, -3.25, -3.05, ZP - 0.35,
              [(0.0, 0.85), (0.55, 0.85), (0.90, 0.80), (1.18, 0.68), (1.38, 0.44), (1.46, 0.18), (1.48, 0.0)],
              seg=14)


def terrazzino_e_rocce():
    """Terrazzino in cemento davanti alla porta (faccia 0) con pilastrini, catene, panchina e rocce."""
    prima = kit.frame[:]
    telaio, h = next((t, w) for k, (t, w) in enumerate(tc.quattro(0.0, 0.0, H, H)) if k == 0)
    kit.frame[:] = telaio

    # Platea in cemento davanti alla porta, leggermente sporgente verso sinistra come in foto 1
    z_t = 0.06
    box(m.CE, -h - 1.65, h - 1.55, -0.90, z_t, SCARPA - 0.10, SCARPA + 2.65)
    # Panchina bassa in pietra a destra della porta (addossata alla scarpa)
    box(m.SL, -0.35, h - 0.65, z_t, z_t + 0.42, SCARPA - 0.05, SCARPA + 0.65)
    box(m.CI, -0.40, h - 0.60, z_t + 0.42, z_t + 0.50, SCARPA - 0.05, SCARPA + 0.70)

    # Pilastrini bassi lungo il bordo anteriore e sinistro del terrazzino, uniti da catene
    pali = [(-h - 1.40, SCARPA + 2.40), (-h + 0.60, SCARPA + 2.40), (-h + 2.80, SCARPA + 2.40), (h - 1.80, SCARPA + 2.40)]
    for px, pd in pali:
        box(m.BI, px - 0.14, px + 0.14, z_t, z_t + 0.72, pd - 0.14, pd + 0.14)
        box(m.CI, px - 0.16, px + 0.16, z_t + 0.72, z_t + 0.78, pd - 0.16, pd + 0.16)
    # Catene leggermente curve tra i pilastrini (coordinate locali: kit.tube applica già kit.P)
    for (ax, ad), (bx, bd) in zip(pali, pali[1:]):
        pts = [(ax + (bx - ax) * (i / 8), z_t + 0.58 - 0.16 * math.sin(math.pi * i / 8), ad + (bd - ad) * (i / 8)) for i in range(9)]
        for p0, p1 in zip(pts, pts[1:]):
            tube(m.FE, p0, p1, 0.032, 0.032, seg=6)

    kit.frame[:] = prima

    # Scogliera bassa continua sui fianchi sud-ovest (+X) e sud-est (-Y), lasciando LIBERO il terrazzino d'ingresso
    rocce_pos = [
        (5.5, -3.9, 1.05, 0.46), (5.8, -2.5, 1.15, 0.56), (6.0, -1.1, 1.05, 0.48),
        (5.9, 0.3, 1.20, 0.58), (5.7, 1.7, 1.10, 0.52), (5.5, 3.0, 0.90, 0.38),
        (4.2, -5.5, 1.05, 0.48), (2.7, -5.9, 1.20, 0.54), (1.1, -6.1, 1.15, 0.50),
        (-0.6, -6.0, 1.05, 0.46), (-2.2, -5.8, 1.15, 0.52), (-3.8, -5.5, 0.95, 0.44),
        (-5.2, -4.6, 0.95, 0.46), (-5.8, -2.4, 0.95, 0.45), (-5.9, 0.2, 0.90, 0.40),
    ]
    for i, (rx, rd, rr, ha) in enumerate(rocce_pos):
        tc.masso(m.RO, rx, rd, -0.08, rr, 600 + i, alto=ha, m=8)
    for i, (cx, cd, rr, hh) in enumerate(((5.8, -0.4, 0.55, 0.42), (5.4, 2.3, 0.45, 0.36), (-5.4, -3.5, 0.58, 0.44), (2.0, -5.8, 0.52, 0.38))):
        tc.cespo(m, cx, cd, rr, hh, 700 + i, foglie=70, z0=0.0)


def costruisci():
    corpo_torre()
    terrazzino_e_rocce()


if __name__ == "__main__":
    bozza = "bozza" in sys.argv
    kit.start()
    costruisci()
    ob = kit.build(ID)
    ob["lod1_min"] = 0.55
    ob["lod1_fermi"] = ",".join(m.MURI + (m.POn, m.PNn, m.LA, m.CE, m.RO, m.BU, m.LE))
    ob["lod1_via"] = ",".join((m.VF,))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, occhi=[(x, y, 1.7) for x in (-12, 0, 12) for y in (-12, 0, 12) if (x or y)]))
    scultura.lontano_fine(ob, ID + "_lontano")
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    conci = lambda v, fuga, ms: ("conci", 256, 7, 4, v, fuga, ms)
    img = scultura.pietre_texture("torrepalane_", 1569, {
        m.PO: conci(0.055, 0.88, 0.06), m.PE: conci(0.095, 0.78, 0.09), m.PI: conci(0.045, 0.90, 0.04),
        m.PN: conci(0.065, 0.88, 0.08), m.PC: conci(0.08, 0.86, 0.11),
        m.POn: conci(0.055, 0.90, 0.06), m.PEn: conci(0.095, 0.80, 0.08), m.PNn: conci(0.065, 0.88, 0.08),
        m.PR: rumore(0.08, 0.015), m.MO: rumore(0.11, 0.018), m.SC: conci(0.05, 0.90, 0.06),
        m.CI: rumore(0.06, 0.01), m.SL: rumore(0.07, 0.01), m.LA: ("conci", 128, 5, 4, 0.05, 0.88, 0.05),
        m.SE: conci(0.09, 0.75, 0.08), m.BU: rumore(0.05, 0.0), m.LE: rumore(0.10, 0.0),
        m.FE: rumore(0.05, 0.0), m.VI: rumore(0.20, 0.05), m.VF: rumore(0.18, 0.0),
        m.RO: rumore(0.16, 0.03), m.CE: rumore(0.07, 0.008), m.BI: rumore(0.05, 0.006),
        m.SD: rumore(0.08, 0.01), m.CO: rumore(0.07, 0.01), m.VE: rumore(0.15, 0.02),
        m.GH: rumore(0.12, 0.02), m.TE: rumore(0.08, 0.01), m.RS: rumore(0.12, 0.01), m.RF: rumore(0.12, 0.01),
    })
    scultura.vesti(ob, img)
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()
