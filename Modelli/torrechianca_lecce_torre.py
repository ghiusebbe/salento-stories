"""
Torre Chianca di Lecce (XVI sec.): il rudere di una torre tonda a scarpa sulla riva. Muro di pietrame spesso circa 2,3 m,
cima rotta fra 3,9 e 8,5 m, dentro le macerie.

Il modello guarda il mondo come la mappa (heading 0): x = est, d = sud; gli angoli sono di bussola visti dal centro.

    blender -b Modelli/torrechianca_lecce_torre.blend --python Modelli/torrechianca_lecce_torre.py [-- bozza]
    blender -b Modelli/torrechianca_lecce_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/torrechianca_lecce_torre/LEGGIMI.md.
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit  # noqa: E402
import scultura  # noqa: E402
import torri_cesareo as tc  # noqa: E402
from casarano_casaranello import pietrame  # noqa: E402

ID = "torrechianca_lecce_torre"
m = tc.materiali("tchi_", {
    "PO": (0.82, 0.74, 0.57), "PE": (0.68, 0.55, 0.34), "PI": (0.82, 0.75, 0.59), "PN": (0.55, 0.48, 0.36),
    "PC": (0.60, 0.52, 0.38), "PR": (0.70, 0.59, 0.42), "MO": (0.67, 0.58, 0.43), "SC": (0.62, 0.53, 0.38),
    "CI": (0.76, 0.68, 0.52), "SL": (0.60, 0.54, 0.42), "LA": (0.52, 0.46, 0.34), "SE": (0.80, 0.72, 0.55),
    "BU": (0.08, 0.07, 0.06), "LE": (0.35, 0.28, 0.20), "FE": (0.16, 0.15, 0.15), "VI": (0.45, 0.44, 0.24),
    "VF": (0.58, 0.55, 0.30), "RO": (0.62, 0.56, 0.45), "CE": (0.66, 0.62, 0.55), "BI": (0.74, 0.67, 0.52),
})

R = 6.4             # raggio al piede (ortofoto: 12,8 m di diametro)
S = 0.145           # quanto rientra ogni metro di muro (dalle foto)
RI = 3.9            # raggio interno
FONDO = -0.9
PAVIMENTO = 2.6     # le macerie dentro
SEME = 1569
SPICCHI = 112
# la cima, ogni 6 gradi di bussola da nord: ricavata incrociando i profili delle quattro foto
CIMA = (5.2, 5.25, 5.4, 5.55, 5.75, 5.95, 6.5, 6.6, 6.5, 6.05, 5.65, 5.35, 5.0, 4.95, 4.8, 4.95, 5.1, 4.9, 5.55, 5.9,
        6.25, 6.45, 6.45, 6.2, 5.8, 5.25, 4.4, 5.25, 5.65, 6.0, 6.05, 6.0, 5.25, 4.9, 4.75, 4.15, 3.85, 3.9, 4.25, 4.9,
        5.0, 5.05, 4.95, 5.45, 6.15, 6.75, 7.8, 8.0, 8.2, 8.35, 8.45, 8.5, 8.5, 8.2, 7.85, 4.85, 4.85, 4.85, 4.9, 5.0)

# il pietrame a facce aperte ha un materiale suo, se no kit.build ne gira il verso a caso
PELLE = m.SE + "_pelle"
kit.COLORS[PELLE], kit.TILE[PELLE] = kit.COLORS[m.SE], 2.0
PELLE_CHIARA = m.PI + "_pelle"
kit.COLORS[PELLE_CHIARA], kit.TILE[PELLE_CHIARA] = kit.COLORS[m.PI], 2.0


def cima(az):
    i = (az % 360) / 6.0
    a, f = int(i), i - int(i)
    return CIMA[a % 60] * (1 - f) + CIMA[(a + 1) % 60] * f


def punto(az, r, z):
    a = math.radians(az)
    return kit.P(r * math.sin(a), z, -r * math.cos(a))


# le spaccature che scendono lungo il muro (foto): angolo, profondità, quota da cui partono
FESSURE = ((160, 0.55, 5.2), (207, 0.3, 4.2), (297, 0.35, 6.3))


def rientro(az, z):
    """quanto il muro è spaccato all'indietro: il labbro è netto da una parte, a scivolo dall'altra, e va a zigzag."""
    for centro, fondo, alto in FESSURE:
        zigzag = 3.5 * (2 * abs((z / 1.7 + centro * 0.13) % 2 - 1) - 1)
        d = (az - centro - zigzag + 180) % 360 - 180
        if -1.0 <= d < 15 and z < alto:
            return fondo * (1 - max(d, 0.0) / 15)
    return 0.0


def fuori(z, az=None):
    return R - S * max(z, 0.0) - (0.0 if az is None else rientro(az, z))


def pezzo(mat, a0, a1, z0, z1, r0, r1=None):
    """uno spicchio di muro fra due angoli: dentro a r0 (a piombo), fuori a scarpa (o a r1)."""
    v = []
    for z in (z0, z1):
        e0, e1 = (fuori(z, a0), fuori(z, a1)) if r1 is None else (r1, r1)
        v += [punto(a0, r0, z), punto(a1, r0, z), punto(a1, e1, z), punto(a0, e0, z)]
    kit.add(mat, v, [[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def sasso(mat, az, r, z, g, caso, schiaccia=0.7):
    """pietra rotta irregolare."""
    a = math.radians(az)
    x, d, n, giro = r * math.sin(a), -r * math.cos(a), 5, caso.uniform(0, 1.3)
    anelli = []
    for f, h in ((1.0, -0.4), (0.9, 0.25), (0.45, 0.62)):
        anelli += [kit.P(x + g * f * caso.uniform(0.75, 1.2) * math.cos(giro + 6.283 * i / n), z + g * h * schiaccia * caso.uniform(0.7, 1.3),
                         d + g * f * caso.uniform(0.75, 1.2) * math.sin(giro + 6.283 * i / n)) for i in range(n)]
    kit.add(mat, anelli, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(2) for i in range(n)]
            + [list(range(2 * n, 3 * n)), list(range(n))[::-1]])


def faccia(mat, az, z, larga, alta, spicco, caso):
    """una pietra che sporge dalla faccia esterna."""
    n, giro = 5, caso.uniform(0, 1.2)
    punti = [(larga * caso.uniform(0.8, 1.25) * math.cos(giro + 6.283 * j / n), alta * caso.uniform(0.8, 1.25) * math.sin(giro + 6.283 * j / n)) for j in range(n)]
    v = [punto(az + math.degrees(a * f / fuori(z)), fuori(z + b * f, az + math.degrees(a * f / fuori(z))) + q, z + b * f) for f, q in ((1.0, -0.03), (0.66, spicco)) for a, b in punti]
    kit.add(mat, v, [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)] + [list(range(n, 2 * n))])


def muro():
    caso = random.Random(SEME)
    passo = 360.0 / SPICCHI
    for i in range(SPICCHI):
        a0, a1 = i * passo, (i + 1) * passo
        alto = cima(a0 + passo / 2) + caso.uniform(-0.12, 0.1)
        dentro_r = RI + caso.uniform(-0.08, 0.08)
        quote = [FONDO, alto]
        if any(rientro(a, z * 0.4) for a in (a0, a1) for z in range(22)):     # sulle spaccature il muro va a fette
            quote = [FONDO] + [0.4 * k for k in range(1, int(alto / 0.4))] + [alto]
        for z0, z1 in zip(quote, quote[1:]):
            pezzo(m.SE, a0, a1, z0, z1, dentro_r)
        for _ in range(4):                                      # pietre rotte sulla cima
            sasso(caso.choice((m.SE, m.SE, m.PI, m.PC)), a0 + caso.uniform(0, passo), caso.uniform(RI + 0.15, fuori(alto) - 0.18),
                  alto - 0.02, caso.uniform(0.1, 0.26), caso)


def pelle():
    """il paramento di pietre irregolari: fitte, sporgenti, di tre tinte."""
    caso = random.Random(SEME + 1)
    z = 0.45
    while z < 8.4:
        alta = caso.uniform(0.085, 0.14)
        az = caso.uniform(0, 4)
        fine = az + 360
        while az < fine:
            larga = caso.uniform(0.11, 0.3)
            passo = math.degrees((1.85 * larga + caso.uniform(0.0, 0.04)) / fuori(z))
            mezzo = az + passo / 2
            zz = z + caso.uniform(-0.05, 0.05)
            if zz + alta < min(cima(mezzo - 2), cima(mezzo), cima(mezzo + 2)) - 0.12 and caso.random() < 0.93:
                mat = caso.choices((PELLE, PELLE_CHIARA, m.PO), (6, 3, 1))[0]
                if 0.3 < rientro(mezzo, zz) and caso.random() < 0.5:                     # in fondo alle spaccature la pietra è più scura
                    mat = m.PC
                faccia(mat, mezzo, zz, larga, alta, caso.uniform(0.01, 0.05), caso)
            az += passo
        z += 2 * alta * 0.9


def dentro():
    """pietre anche sulla faccia interna e sulle spaccature, se no il muro rotto sembra tagliato col coltello."""
    caso = random.Random(SEME + 4)
    for _ in range(520):
        az, z = caso.uniform(0, 360), caso.uniform(PAVIMENTO, 8.3)
        if z < min(cima(az - 2), cima(az), cima(az + 2)) - 0.2:
            sasso(caso.choice((m.SE, m.SE, m.PI, m.PC)), az, RI - 0.01, z, caso.uniform(0.1, 0.2), caso, 0.8)
    passo = 360.0 / SPICCHI
    for i in range(SPICCHI):
        az = i * passo
        a, b = sorted((cima(az - passo / 2), cima(az + passo / 2)))
        for _ in range(int((b - a) * 14)):
            z = caso.uniform(a, b)
            sasso(caso.choice((m.SE, m.PC, m.PI)), az, caso.uniform(RI + 0.1, fuori(z) - 0.1), z, caso.uniform(0.09, 0.2), caso, 0.9)


def conci():
    """lo zoccolo di blocchi squadrati e le liste di conci che si vedono nelle foto."""
    caso = random.Random(SEME + 2)
    for giro, (z0, z1) in enumerate(((-0.1, 0.2), (0.2, 0.46))):
        az = giro * 2.0
        while az < 360:
            w = math.degrees(caso.uniform(0.35, 0.7) / R)
            pezzo(m.CI if caso.random() < 0.6 else m.PE, az + 0.15, az + w - 0.15, z0 + 0.01, z1, R - 0.3, R + (0.12, 0.06)[giro])
            az += w
    for az0, z0, z1 in ((91, 0.45, 3.9), (50, 0.45, 3.5), (117, 0.45, 4.3)):
        z, i = z0, 0
        while z < z1:
            w = math.degrees((0.5 if i % 2 else 0.3) / fuori(z))
            pezzo(m.CI, az0 - w / 2, az0 + w / 2, z + 0.012, z + 0.27, fuori(z) - 0.4, fuori(z) + 0.09)
            z, i = z + 0.28, i + 1


def interno():
    """le macerie dentro, più alte a ovest."""
    caso = random.Random(SEME + 3)
    n = 40
    for i in range(n):
        a0, a1 = 360 * i / n, 360 * (i + 1) / n
        pezzo(m.LA, a0, a1, FONDO, PAVIMENTO, 0.05, RI + 0.05)
    for _ in range(300):
        az, r = caso.uniform(0, 360), RI * math.sqrt(caso.random()) * 0.95
        monte = max(0.0, -math.sin(math.radians(az))) * r / RI * 1.4
        sasso(caso.choice((m.SE, m.PC, m.PI, m.PN)), az, r, PAVIMENTO + monte * caso.uniform(0.2, 1.0), caso.uniform(0.15, 0.5), caso, 0.9)


def intorno():
    caso = random.Random(SEME + 5)
    ter = tc.terreno(ID)

    def quota(x, d):
        p = kit.P(x, 0.0, d)
        return ter(p[0], -p[1])
    for i in range(70):                                         # pietre cadute e ciuffi ai piedi
        az, r = caso.uniform(0, 360), R + caso.uniform(0.15, 2.0)
        a = math.radians(az)
        x, d = r * math.sin(a), -r * math.cos(a)
        if i % 3 == 0:
            tc.masso(m.RO, x, d, quota(x, d), caso.uniform(0.1, 0.32), SEME + i)
        else:
            tc.cespo(m, x, d, caso.uniform(0.15, 0.42), caso.uniform(0.14, 0.36), SEME + i, foglie=60, z0=quota(x, d))
    for az, r, g, h in ((166, 7.2, 1.1, 1.8), (172, 7.5, 0.7, 1.1), (200, 7.4, 0.7, 0.9)):     # il cespuglio grande a sud-sud-est
        a = math.radians(az)
        x, d = r * math.sin(a), -r * math.cos(a)
        tc.cespo(m, x, d, g, h, SEME + az, foglie=260, z0=quota(x, d))
    a = math.radians(77)                                        # quello cresciuto in cima, a est
    tc.cespo(m, 5.1 * math.sin(a), -5.1 * math.cos(a), 0.6, 0.9, SEME + 77, foglie=160, z0=cima(77) - 0.25)
    for az, z in ((95, 4.6), (245, 4.2), (300, 3.0), (110, 3.4), (262, 5.2), (70, 3.9)):          # ciuffi nelle fessure
        a = math.radians(az)
        r = fuori(z)
        tc.cespo(m, r * math.sin(a), -r * math.cos(a), 0.22, 0.25, SEME + az, foglie=30, z0=z)


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    muro()
    pelle()
    dentro()
    conci()
    interno()
    intorno()

    def urto():
        for i in range(20):
            a0, a1 = 18 * i, 18 * (i + 1)
            alto = max(0.6, min(cima(a0), cima(a0 + 9), cima(a1)) - 0.1)
            pezzo(m.PO, a0, a1, FONDO, alto, RI, fuori(alto / 2))
    tc.solo_urto(urto)


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    kit.FLAT_SHEETS = tuple(kit.FLAT_SHEETS) + (PELLE, PELLE_CHIARA)
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.55, True
    ob["lod1_fermi"] = ",".join((m.SE, m.LA, m.CI, m.PE))
    ob["lod1_via"] = ",".join((m.VF, m.VI, m.RO, m.PO, PELLE, PELLE_CHIARA))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-0.7, occhi=[(0.0, 0.0, 9.0), (2.0, -1.0, 6.0), (-2.0, 1.0, 6.0)]))
    scultura.collisioni_fine(ID + "_collisioni")
    scultura.vesti(ob, texture())
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    conci_ = lambda v, fuga, macchia: ("conci", 256, 8, 4, v, fuga, macchia)
    img = scultura.pietre_texture("tchi_", SEME, {
        m.PO: conci_(0.08, 0.82, 0.12), m.PE: conci_(0.09, 0.82, 0.12), m.PI: rumore(0.14, 0.03), m.PN: rumore(0.16, 0.05),
        m.PC: rumore(0.18, 0.05), m.CI: rumore(0.10, 0.012), m.LA: rumore(0.20, 0.06),
        m.VI: rumore(0.20, 0.05), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.12, 0.03)})
    img[m.SE] = pietrame(m.SE, 16, SEME, prefisso="tchi_")
    img[PELLE], img[PELLE_CHIARA] = img[m.SE], img[m.PI]
    return img


if __name__ == "__main__":
    main()
