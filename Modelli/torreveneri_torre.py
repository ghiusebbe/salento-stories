"""
Torre Veneri (Frigole, Lecce, 1582): il rudere quadrato sul mare, a conci, col piede a scarpa, il cordone, il parapetto rotto
e il moncone sull'angolo sud-ovest. Il lato verso terra (ovest) ha il paramento crollato in basso: sotto si vede il nucleo di pietre.

Il modello guarda il mondo come la mappa (heading 0): x = est, d = sud. Facce: 0 sud, 1 est (mare), 2 nord, 3 ovest; in ognuna
u corre a destra di chi la guarda.

    blender -b Modelli/torreveneri_torre.blend --python Modelli/torreveneri_torre.py [-- bozza]
    blender -b Modelli/torreveneri_torre.blend --python Tools/blender_landmark.py -- esporta

Fonti e misure: Tools/sorgenti/torreveneri_torre/LEGGIMI.md.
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

ID = "torreveneri_torre"
m = tc.materiali("tven_", {
    "PO": (0.66, 0.59, 0.46), "PE": (0.60, 0.52, 0.39), "PI": (0.70, 0.64, 0.51), "PN": (0.58, 0.54, 0.45),
    "PC": (0.56, 0.49, 0.37), "PR": (0.68, 0.59, 0.43), "MO": (0.70, 0.63, 0.50), "SC": (0.66, 0.58, 0.44),
    "CI": (0.74, 0.68, 0.55), "SL": (0.60, 0.54, 0.42), "LA": (0.55, 0.50, 0.38), "SE": (0.72, 0.65, 0.51),
    "BU": (0.08, 0.07, 0.06), "LE": (0.35, 0.28, 0.20), "FE": (0.20, 0.19, 0.18), "VI": (0.33, 0.40, 0.18),
    "VF": (0.48, 0.55, 0.26), "RO": (0.64, 0.58, 0.46), "CE": (0.66, 0.62, 0.55), "BI": (0.74, 0.67, 0.52),
})

A = 5.4             # mezzo lato al cordone (foto aerea e foto da terra insieme)
S = 0.07            # scarpa: metri per metro sotto il cordone
ZC = 7.72           # cordone
NUCLEO = 0.85       # spessore del paramento sopra il nucleo pieno
FONDO = -0.8
SEME = 1582
CORSO = 0.27

PELLE = m.SE + "_pelle"
kit.COLORS[PELLE], kit.TILE[PELLE] = kit.COLORS[m.SE], 2.0
kit.FLAT_SHEETS = tuple(kit.FLAT_SHEETS) + (PELLE,)

# cima del parapetto lungo ogni faccia: (u, quota). Ovest e sud dalla foto, nord ed est a occhio
CIME = {
    0: ((-5.5, 10.4), (-4.4, 9.2), (-3.6, 8.7), (0.3, 8.8), (2.5, 9.0), (5.5, 9.3)),
    1: ((-5.5, 9.3), (-3.0, 8.7), (-0.5, 9.2), (2.0, 8.8), (5.5, 9.5)),
    2: ((-5.5, 9.5), (-2.0, 9.6), (0.5, 9.3), (3.0, 9.4), (5.5, 9.8)),
    3: ((-5.5, 9.9), (-4.9, 9.9), (-2.2, 9.3), (0.1, 9.1), (1.8, 9.2), (2.4, 9.7), (3.0, 10.6), (5.5, 10.4)),
}
# dove il paramento è crollato: (rientro in metri, contorno (u, quota))
CROLLI = {
    3: ((0.45, ((-6.6, 3.8), (-2.7, 3.6), (-2.8, 5.0), (-1.2, 5.0), (-0.5, -0.9), (-6.6, -0.9))),
        (0.55, ((-0.2, 5.4), (1.4, 5.3), (1.9, 3.8), (3.3, 3.7), (4.0, 3.1), (5.1, 1.9), (5.3, -0.9), (0.2, -0.9)))),
    0: ((0.4, ((-2.6, 2.2), (0.0, 3.3), (-0.2, 1.6), (4.5, 1.7), (2.8, 0.8), (-3.1, 0.7))),
        (0.2, ((-6.0, 0.7), (6.0, 0.7), (6.0, -0.9), (-6.0, -0.9)))),
    1: ((0.45, ((-4.5, 2.6), (-1.0, 3.4), (1.5, 2.2), (4.6, 2.8), (4.2, -0.9), (-4.8, -0.9))),),
    2: ((0.45, ((1.4, 6.2), (3.8, 5.6), (4.4, 3.4), (2.6, 2.6), (1.2, 4.0))),
        (0.35, ((-4.0, 1.6), (6.0, 2.4), (6.0, -0.9), (-4.0, -0.9)))),
}
# aperture: (u0, u1, z0, z1)
VANI = {0: ((-1.5, -1.02, 5.8, 6.85),), 3: ((-0.85, -0.1, 5.55, 6.85),), 2: ((-2.6, -2.1, 5.7, 6.5), (-2.5, -2.05, 3.6, 4.3)), 1: ()}


def mezzo(z):
    return A + S * max(0.0, ZC - z)


def punto(k, u, z, r):
    """dalla faccia k (u a destra, r = distanza dall'asse) al modello."""
    x, d = ((u, r), (r, -u), (-u, -r), (-r, u))[k]
    return kit.P(x, z, d)


def dentro_poligono(u, z, p):
    ok = False
    for (ax, ay), (bx, by) in zip(p, p[1:] + p[:1]):
        if (ay > z) != (by > z) and u < (bx - ax) * (z - ay) / (by - ay) + ax:
            ok = not ok
    return ok


def crollo(k, u, z):
    # l'orlo è frastagliato: si sposta di un concio qua e là
    du = 0.22 * math.sin(7.1 * z + u * 2.3 + k) + 0.12 * math.sin(13.7 * z - u * 5.1)
    dz = 0.16 * math.sin(5.3 * u + z * 3.1) + 0.1 * math.sin(11.9 * u - z * 6.7)
    return max([r for r, p in CROLLI[k] if dentro_poligono(u + du, z + dz, p)] or [0.0])


def cima(k, u):
    p = CIME[k]
    if u <= p[0][0]:
        return p[0][1]
    for (a, za), (b, zb) in zip(p, p[1:]):
        if u <= b:
            return za + (zb - za) * (u - a) / (b - a)
    return p[-1][1]


def blocco(mat, k, u0, u1, z0, z1, r0, r1, orlo=(False, False)):
    """pezzo di muro della faccia k fra u0..u1 e z0..z1: fronte a mezzo(z)-r0, retro a mezzo(z)-r1; agli spigoli è tagliato a 45 gradi."""
    v = []
    for r in (r1, r0):
        for u, z in ((u0, z0), (u1, z0), (u1, z1), (u0, z1)):
            h = mezzo(z) - r
            uu = -h if orlo[0] and u == u0 else h if orlo[1] and u == u1 else max(-h, min(h, u))
            v.append(punto(k, uu, z, h))
    kit.add(mat, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def sasso(mat, k, u, z, r, larga, alta, spicco, caso):
    """pietra rotta che sporge a distanza r dall'asse."""
    n, giro = 5, caso.uniform(0, 1.2)
    punti = [(larga * caso.uniform(0.8, 1.2) * math.cos(giro + 6.283 * j / n), alta * caso.uniform(0.8, 1.2) * math.sin(giro + 6.283 * j / n)) for j in range(n)]
    v = [punto(k, u + a * f, z + b * f, r + q) for f, q in ((1.0, -0.05), (0.7, spicco)) for a, b in punti]
    kit.add(mat, v, [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)] + [list(range(n, 2 * n))])


def faccia(k):
    caso = random.Random(SEME + 11 * k)
    z, riga = FONDO, 0
    while z < 11.0:
        z1 = ZC if z < ZC <= z + CORSO * 1.4 else z + CORSO
        zm = (z + z1) / 2
        h = mezzo(zm)
        u = -h
        while u < h - 0.01:
            largo = caso.uniform(0.45, 0.8)
            fine = h if h - u - largo < 0.25 else u + largo
            um = (u + fine) / 2
            tagli = [u, fine] + [e for v in VANI[k] if v[2] < zm < v[3] for e in v[:2] if u < e < fine]
            tagli.sort()
            for a, b in zip(tagli, tagli[1:]):
                c = (a + b) / 2
                if b - a < 0.03 or any(v[0] < c < v[1] and v[2] < zm < v[3] for v in VANI[k]):
                    continue
                alto = cima(k, c) + caso.uniform(-0.18, 0.12)
                if zm > alto:
                    continue
                ero = crollo(k, c, zm)
                rotto = ero > 0 or z1 > ZC + 0.2
                r0 = ero + (caso.uniform(-0.03, 0.14) if rotto else caso.uniform(-0.015, 0.03))
                if not rotto and caso.random() < (0.16 if k == 3 else 0.05):      # concio roso o caduto
                    r0 += caso.uniform(0.06, 0.16)
                if ero:
                    mat = caso.choice((m.SC, m.PC, m.SC))
                else:
                    mac = tc.macchie(c, zm, 0.8, 1.0, 0.9 + k)
                    mat = m.PN if (k == 3 and mac > 0.1) or (z1 > ZC and mac > -0.2) else m.PE if mac < -0.45 else m.PI if mac > 0.5 else m.PO
                    if caso.random() < 0.3:                        # ogni tanto un concio di un'altra tinta
                        mat = caso.choice((m.PE, m.PN, m.PI, m.PO))
                    mat = getattr(m, ("POn", "PEn", "PIn", "PNn")[(m.PO, m.PE, m.PI, m.PN).index(mat)])
                fuga = 0.006
                blocco(mat, k, a + (fuga if a > -h else 0), b - (fuga if b < h else 0), z + 0.004, z1, r0, NUCLEO,
                       (a <= -h + 0.001, b >= h - 0.001))
            u = fine
        z = z1
        riga += 1

    # il pietrame a vista: nei crolli, e le pietre smosse del parapetto
    z = FONDO + 0.3
    while z < 11.0:
        h = mezzo(z)
        u = -h + caso.uniform(0.1, 0.4)
        while u < h - 0.15:
            pu, pz = u + caso.uniform(-0.05, 0.05), z + caso.uniform(-0.05, 0.05)
            u += caso.uniform(0.34, 0.5)
            ero = crollo(k, pu, pz)
            alto = cima(k, pu)
            if (not ero and not ZC + 0.2 < pz) or pz > alto - 0.12 or any(v[0] - 0.2 < pu < v[1] + 0.2 and v[2] - 0.2 < pz < v[3] + 0.2 for v in VANI[k]):
                continue
            if not ero and caso.random() < 0.35:
                continue
            sasso(caso.choice((PELLE, PELLE, m.PI, m.MO)), k, pu, pz, mezzo(pz) - ero - 0.02, caso.uniform(0.09, 0.2), caso.uniform(0.07, 0.13),
                  caso.uniform(0.03, 0.2 if ero else 0.1), caso)
        z += 0.24

    # pietre rose e sporgenze sul paramento rimasto: tante a ovest, poche sugli altri lati
    for _ in range((260, 120, 160, 420)[k] if k != 0 else 110):
        z = caso.uniform(0.2, ZC - 0.2)
        u = caso.uniform(-mezzo(z) + 0.25, mezzo(z) - 0.25)
        if crollo(k, u, z) or any(v[0] - 0.3 < u < v[1] + 0.3 and v[2] - 0.3 < z < v[3] + 0.3 for v in VANI[k]):
            continue
        sasso(caso.choice((m.PN, m.MO, m.PE, m.SC)), k, u, z, mezzo(z) - 0.02, caso.uniform(0.05, 0.13), caso.uniform(0.04, 0.09), caso.uniform(0.01, 0.04), caso)

    # la costola rimasta in piedi in mezzo al lato ovest
    if k == 3:
        z = -0.5
        while z < 5.2:
            for du in (-0.18, 0.18):
                sasso(caso.choice((m.MO, m.PI, PELLE)), k, -0.75 + du + caso.uniform(-0.08, 0.08), z, mezzo(z) - 0.12, 0.22, 0.14, caso.uniform(0.08, 0.2), caso)
            z += 0.24

    # il cordone, rotto qua e là
    u = -A - 0.12
    while u < A + 0.1:
        lungo = caso.uniform(0.5, 1.1)
        b = min(A + 0.12, u + lungo)
        if caso.random() < 0.9:
            for z0, z1, sp in ((ZC - 0.1, ZC - 0.04, 0.08), (ZC - 0.04, ZC + 0.06, 0.15), (ZC + 0.06, ZC + 0.11, 0.07)):
                v = []
                for s in (-0.2, sp):
                    for uu, zz in ((u, z0), (b - 0.015, z0), (b - 0.015, z1), (u, z1)):
                        h = A + s
                        v.append(punto(k, max(-h, min(h, uu)), zz, h))
                kit.add(m.CI, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        u = b

    for u0, u1, z0, z1 in VANI[k]:
        blocco(m.BU, k, u0 - 0.05, u1 + 0.05, z0 - 0.05, z1 + 0.05, 0.6, 0.75)      # il buio in fondo
        for z, sp in ((z1, 0.03), (z0 - 0.14, 0.06)):      # architrave e davanzale
            blocco(m.CI, k, u0 - 0.14, u1 + 0.14, z, z + 0.14, -sp, 0.6)
        x = (u0 + u1) / 2                                  # la sbarra rimasta
        h = mezzo(z0) - 0.3
        v = [punto(k, x + a, z, h + b) for z in (z0, z1) for a, b in ((-0.02, -0.02), (0.02, -0.02), (0.02, 0.02), (-0.02, 0.02))]
        kit.add(m.FE, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])


def nucleo():
    tc.tronco(m.SC, mezzo(FONDO) - NUCLEO + 0.02, FONDO, mezzo(ZC) - NUCLEO + 0.02, ZC)
    tc.tronco(m.SC, A - NUCLEO + 0.02, ZC, A - NUCLEO + 0.02, 8.6)
    # sul terrazzo: terra, erba e il moncone della scala nell'angolo sud-ovest
    caso = random.Random(SEME + 3)
    h = A - NUCLEO
    kit.box(m.LA, -h, h, 8.4, 8.62, -h, h)
    for i in range(70):
        x, d = caso.uniform(-h + 0.3, h - 0.3), caso.uniform(-h + 0.3, h - 0.3)
        if i % 2:
            tc.cespo(m, x, d, caso.uniform(0.2, 0.5), caso.uniform(0.15, 0.35), SEME + i, foglie=24, z0=8.6)
        else:
            tc.masso(m.RO, x, d, 8.62, caso.uniform(0.15, 0.4), SEME + i)
    z, i = 8.6, 0
    while z < 10.45:                                        # il moncone: conci a corsi, rotto in cima
        x0, x1 = -A + 0.02, -4.1 - 0.12 * (i % 2)
        d0, d1 = 2.9 + 0.1 * ((i + 1) % 2) + max(0.0, z - 9.8), A - 0.02
        r = [(x0, d0), (x1, d0), (x1, d1), (x0, d1)]
        v = [kit.P(x, zz, d) for zz in (z + 0.008, z + CORSO) for x, d in r]
        kit.add(m.PIn if i % 3 else m.PNn, v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])
        z += CORSO
        i += 1
    for _ in range(60):
        x, d = caso.uniform(-A + 0.2, -4.2), caso.uniform(3.0, A - 0.2)
        tc.masso(m.RO, x, d, 10.4 + caso.uniform(-0.15, 0.1), caso.uniform(0.1, 0.22), SEME + 200 + _)


def intorno():
    """il dosso di terra su cui sta, le pietre cadute e l'erba."""
    caso = random.Random(SEME + 5)
    ter = tc.terreno(ID)

    def quota(x, d):
        p = kit.P(x, 0.0, d)
        return ter(p[0], -p[1])

    def dosso(x, d):
        # alto sotto l'angolo sud-est, niente a nord-ovest
        return max(0.0, 1.35 - 0.3 * math.hypot(x - 4.0, d - 5.2))
    n = 26
    xs = [-9 + 18 * i / n for i in range(n + 1)]
    v = [kit.P(x, quota(x, d) + dosso(x, d) - 0.04, d) for d in xs for x in xs]
    f = [[j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1] for j in range(n) for i in range(n)
         if max(dosso(xs[i + a], xs[j + b]) for a in (0, 1) for b in (0, 1)) > 0.01]
    kit.add(m.LA, v, f)
    for i in range(150):
        k = caso.randrange(4)
        u, r = caso.uniform(-6.6, 6.6), mezzo(0) + caso.uniform(-0.1, 1.9 if k != 1 else 0.9)
        x, d = ((u, r), (r, -u), (-u, -r), (-r, u))[k]
        z = quota(x, d) + dosso(x, d)
        if i % 3 == 0:
            tc.masso(m.RO, x, d, z, caso.uniform(0.14, 0.42), SEME + i)
        else:
            tc.cespo(m, x, d, caso.uniform(0.18, 0.45), caso.uniform(0.16, 0.4), SEME + i, foglie=26, z0=z - 0.05)


def torre():
    sol = scultura.collisioni_inizio()
    sol(False)
    nucleo()
    for k in range(4):
        faccia(k)
    intorno()

    def urto():
        tc.tronco(m.PO, mezzo(FONDO) - 0.1, FONDO, A, ZC)
        tc.tronco(m.PO, A, ZC, A, 9.1)
    tc.solo_urto(urto)


def main():
    bozza = "bozza" in sys.argv
    kit.start()
    torre()
    ob = kit.build(ID)
    ob["lod1_min"], ob["lod1_spigoli"] = 0.45, True
    ob["lod1_fermi"] = ",".join((m.SC, m.LA, m.CI, m.BU))
    ob["lod1_via"] = ",".join((m.VF, m.VI, m.RO, m.FE, PELLE))
    if not bozza:
        print("facce mai visibili tolte:", scultura.togli_nascoste(ob, suolo=-0.7))
    scultura.collisioni_fine(ID + "_collisioni")
    scultura.vesti(ob, texture())
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


def texture():
    rumore = lambda v, r=0.006: ("rumore", 128, v, r)
    conci = lambda v, fuga, macchia: ("conci", 256, 8, 4, v, fuga, macchia)
    img = scultura.pietre_texture("tven_", SEME, {
        m.PO: conci(0.14, 0.72, 0.22), m.PE: conci(0.15, 0.70, 0.22), m.PI: conci(0.11, 0.76, 0.18), m.PN: conci(0.15, 0.72, 0.24),
        m.PC: rumore(0.18, 0.05), m.SC: rumore(0.18, 0.04), m.MO: rumore(0.14, 0.03), m.CI: rumore(0.12, 0.012), m.LA: rumore(0.20, 0.06),
        m.BU: rumore(0.05, 0.0), m.FE: rumore(0.06, 0.0), m.VI: rumore(0.20, 0.05), m.VF: rumore(0.18, 0.0), m.RO: rumore(0.12, 0.03)})
    img[m.SE] = pietrame(m.SE, 14, SEME, prefisso="tven_")
    img[PELLE] = img[m.SE]
    return img


if __name__ == "__main__":
    main()
