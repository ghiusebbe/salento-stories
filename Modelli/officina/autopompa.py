"""Ricetta: autopompa dei Vigili del Fuoco (veicolo 573 del gioco), l'autocarro da 15 tonnellate con la cabina doppia e le sette serrande che
i comandi italiani hanno in servizio dagli anni '90: fatto da zero coi riferimenti trovati online.

Riferimenti (restano fuori dal repo; qui solo le misure lette):
- quattro foto di mezzi uguali della stessa serie (autocentroindivisa.it, (c) MDS; indirizzi e letture in autopompa_foto.json): fianco,
  tre quarti davanti, tre quarti dietro dai due lati. Dai punti riconosciuti in piu' foto e dalla simmetria del mezzo si ricava dov'era la
  macchina fotografica e poi la posizione vera di ogni linea (Tools/foto_simmetria.py: errore medio 1,0-1,7 pixel);
- scala dalla larghezza della furgonatura (2,45 m; col paraurti e i parafanghi 2,50, il massimo di legge); ne vengono 7,65 m di lunghezza (7,80
  col lampeggiante che sporge dietro), 3,09 di altezza coi lampeggianti e 4,20 di passo, d'accordo con le schede trovate (7,60-7,63 x 2,50 x 3,0);
- tetto e scale: le foto dall'alto di un modellino della stessa autopompa (max-model.blogspot.com), solo per la disposizione.
Misure in autopompa_misure.py. Muso verso -Y, sinistra = +X, terra a z = 0. Niente stemmi ne' scritte del costruttore.

Uso: blender -b --python Modelli/officina/autopompa.py -- <cartella> [blocco]   prova: .blend, triangoli e zip li'
     blender -b --python Modelli/officina/autopompa.py                          zip in Modelli/veicoli_esterni/
"""
import math
import os
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit                                                                         # noqa: E402
import corriera as co                                                              # noqa: E402
import autopompa_misure as m                                                       # noqa: E402
from corriera import ARANCIO, CHIARO, NERO, ROSSO, centro, tab                      # noqa: E402

R, Y_ANT, Y_POST = m.R, m.Y_ANT, m.Y_POST
SERRANDA, PIANO = 2, 3                                               # materiali della scocca oltre a vernice (0) e nero (1)
ROSSI, BIANCO, GIALLO, BLU = (0.74, 0.06, 0.05), (0.88, 0.87, 0.83), (0.95, 0.62, 0.05), (0.04, 0.12, 0.72)
CARATTERE = os.path.join(kit.MODELLI, "..", "Tools", "caratteri", "ArchivoBlack.ttf")

forma = co.Forma(
    quote=(0.735, 0.90, 1.067, 1.30, 1.55, 1.70, 1.834, 1.850, 2.10, 2.35, 2.60, 2.69, 2.715),
    larga=tab((0.735, 1.118), (1.067, 1.138), (1.30, 1.150), (1.55, 1.152), (1.85, 1.143), (2.60, 1.103), (2.69, 1.093), (2.715, 1.082)),
    muso=tab((0.735, -3.425), (1.067, -3.428), (1.834, -3.415), (1.850, -3.338), (2.69, -3.118), (2.715, -3.095)),
    coda=tab((0.735, -0.212), (1.55, -0.225), (2.60, -0.290), (2.715, -0.315)),
    spigolo_av=tab((0.735, 0.97), (1.834, 0.97), (1.85, 0.975), (2.10, 0.972), (2.35, 0.955), (2.60, 0.922), (2.69, 0.910), (2.715, 0.900)),
    spigolo_di=tab((0.735, 1.06), (1.55, 1.092), (2.60, 1.043), (2.715, 1.02)),
    bomba_av=0.055, bomba_di=0.0,
    incasso_av=(0.0, 0.0, tab((0.735, -2.75), (1.85, -2.75), (2.715, -2.68))),
    incasso_di=(0.0, 0.0, tab((0.735, -0.272), (1.55, -0.285), (2.60, -0.350), (2.715, -0.375))),
    gronda=2.715, colmo=(-2.55, -0.65),
    tetto_lato=tab((0, 0), (0.04, 0.022), (0.10, 0.044), (0.19, 0.060), (0.35, 0.072), (0.60, 0.082), (1, 0.085)),
    tetto_av=tab((0, 0), (0.04, 0.012), (0.10, 0.028), (0.19, 0.045), (0.35, 0.062), (0.60, 0.078), (1, 0.085)),
    tetto_di=tab((0, 0), (0.04, 0.022), (0.10, 0.042), (0.19, 0.056), (0.35, 0.068), (0.60, 0.080), (1, 0.085)),
    tondo=2.6, lato=(-1.9, -1.1))

SOTTO = m.CAB_Z[1]                                                   # filo del rosso davanti alla ruota
# sotto questa sagoma la cabina si taglia via: davanti alla ruota c'e' la scaletta bianca, attorno il parafango
_su = [p for p in m.ATTACCO if p[1] > SOTTO or p[0] > -2.0]
GIRO = [(-3.95, 0.30), (-3.95, SOTTO), (-2.668, SOTTO)] + _su + [(-1.39, 0.30)]


def cabina():
    """Il guscio della cabina, tagliato sotto il muso e attorno alla ruota. Ritorna (guscio intero, guscio tagliato)."""
    intera = forma.lamiera()
    arco = [(Y_ANT, R, 1.9, 0.48, GIRO)]
    bm, vasche = kit.passaruota(intera.copy(), arco, x_fuori=1.10)
    vasche.free()
    bm.normal_update()
    for f in kit.facce_passaruota(bm, arco):
        f.material_index = NERO
    for f in bm.faces:
        c = centro(f)
        if f.normal.z < -0.7 and c.z < 1.10 or c.z < SOTTO - 0.01 and c.y < -2.6:
            f.material_index = NERO
    return intera, bm


def cassa():
    """La furgonatura: fianchi, vano delle ruote, canale del telaio sotto, piano del tetto fra le due sponde."""
    (y0, y1), x, (zb, zp, zt) = m.CASSA_Y, m.CASSA_X, m.CASSA_Z
    bm = bmesh.new()
    kit.prisma(bm, [(y0, zb), (1.450, zb), (1.450, 1.150), (2.725, 1.150), (2.725, zb), (3.835, zb), (y1, 0.690), (y1, zt), (y0, zt)], 0, -x, x)
    canale, vasca = bmesh.new(), bmesh.new()
    kit.scatola(canale, m.VANO_DI[0], m.VANO_DI[1], -1, 5, 0, m.VANO_DI[3])
    kit.scatola(vasca, -x + 0.045, x - 0.045, -1, 5, zp, 3.5)
    fanali = bmesh.new()
    kit.scatola(fanali, -x + 0.030, x - 0.030, 3.930, 5, 0, m.VANO_DI[2])                                       # dietro il rosso finisce sopra i fanali
    bm = kit._booleano(bm, [canale, vasca, fanali])
    canale.free()
    fanali.free()
    vasca.free()
    bm.normal_update()
    spigoli = [e for e in bm.edges if all(abs(abs(v.co.x) - x) < 1e-3 and (abs(v.co.y - y1) < 1e-3 or abs(v.co.y - y0) < 1e-3) for v in e.verts)
               and abs(e.verts[0].co.y - e.verts[1].co.y) < 1e-3]
    bmesh.ops.bevel(bm, geom=spigoli, offset=0.016, segments=2, affect="EDGES")
    bm.normal_update()
    intera = bm.copy()
    for f in bm.faces:
        c = centro(f)
        ruota = 1.44 < c.y < 2.73 and c.z < 1.16 and abs(f.normal.x) < 0.5
        coda = c.z < m.VANO_DI[2] + 0.001 and c.y > 3.90 and abs(c.x) < x - 0.02
        if ruota or coda or f.normal.z < -0.7 or (abs(c.x) < 0.67 and c.z < m.VANO_DI[3] + 0.001 and abs(f.normal.y) < 0.5):
            f.material_index = NERO
        elif f.normal.z > 0.7 and c.z < zp + 0.01:
            f.material_index = PIANO
    return intera, bm


def serrande(bm, ap):
    """Le sette serrande: incavo con le stecche (materiale con la trama), guide di alluminio, maniglia nera, righe gialle sotto."""
    def scava(poli, vista, s, n):
        for f in kit.incavo_vista(bm, poli, vista, s, fondo=0.022, materiale=SERRANDA, convesso=True):
            f.normal_update()
            if abs(f.normal.dot(n)) < 0.5:
                f.material_index = NERO
    x = m.CASSA_X
    for s in (1, -1):
        for (a, z0, b), (ma, mb, mz0, mz1) in zip(m.SERRANDE, m.MANIGLIE_SERR):
            z1 = m.FASCIA_ALTA
            if s > 0 and a == m.NASPO_VANO[0]:                                                              # questa si apre: vedi naspo()
                for f in kit.incavo_vista(bm, kit.riquadro(a, z0, b, z1), "fianco", s, fondo=x - m.NASPO_VANO[2], materiale=PIANO, convesso=True):
                    f.normal_update()
                for q in ((a, a + 0.030), (b - 0.030, b)):
                    kit.scatola(ap.allu, x - 0.050, x + 0.003, *q, z0, z1)
                continue
            scava(kit.riquadro(a, z0, b, z1), "fianco", s, Vector((s, 0, 0)))
            for q in ((a, a + 0.030, z0, z1), (b - 0.030, b, z0, z1)):
                kit.scatola(ap.allu, *sorted((s * (x - 0.024), s * (x + 0.003))), *q)
            kit.scatola(ap.allu, *sorted((s * (x - 0.024), s * (x - 0.006))), a + 0.03, b - 0.03, z0, mz1 + 0.022)          # stecca di fondo, liscia
            maniglia(ap, (s * (x - 0.006), (ma + mb) / 2, (mz0 + mz1) / 2), (0, 1, 0), (s, 0, 0), mb - ma)
        for a, z0, b, z1 in m.GIALLE:
            kit.scatola(ap.giallo, *sorted((s * (x - 0.01), s * (x + 0.004))), a, b, z0, z1)
    w, z0, z1 = m.SERRANDA_DI
    y = m.CASSA_Y[1]
    scava(kit.riquadro(-w, z0, w, z1), "dietro", 1, Vector((0, 1, 0)))
    for q in (-w, w - 0.030):
        kit.scatola(ap.allu, q, q + 0.030, y - 0.024, y + 0.003, z0, z1)
    kit.scatola(ap.allu, -w + 0.03, w - 0.03, y - 0.024, y - 0.006, z0, z0 + 0.135)
    maniglia(ap, (0.015, y - 0.006, z0 + 0.075), (1, 0, 0), (0, 1, 0), 0.36)
    for s in (1, -1):
        kit.scatola(ap.giallo, *sorted((s * 0.557, s * (x - 0.018))), y - 0.01, y + 0.004, 1.199, 1.255)
        kit.scatola(ap.giallo, *sorted((s * 0.557, s * 0.613)), y - 0.01, y + 0.004, 0.923 if s < 0 else 0.923, 1.199)
    kit.scatola(ap.giallo, -0.557, 0.557, y - 0.01, y + 0.004, 0.951, z0 - 0.002)


def naspo(off, ap):
    """La serranda che si apre (dietro a sinistra) e quello che c'è dentro. Pezzi a parte, per il gioco: il telo, che sale e si accorcia; la stecca di
    fondo con la maniglia; il rullo col tubo, che gira attorno al suo asse. La lancia la mette il gioco sui due ganci (Core/Lancia.cs)."""
    a, b, x0 = m.NASPO_VANO
    _, z0, _ = next(q for q in m.SERRANDE if q[0] == a)
    ma, mb, mz0, mz1 = m.MANIGLIE_SERR[m.SERRANDE.index((a, z0, b))]
    z1, x = m.FASCIA_ALTA, m.CASSA_X
    telo = bmesh.new()
    f = telo.faces.new([telo.verts.new((x - 0.022, y, z)) for y, z in ((a + 0.028, z0), (b - 0.028, z0), (b - 0.028, z1), (a + 0.028, z1))])
    f.normal_update()
    if f.normal.x < 0:
        f.normal_flip()
    kit.uv_scatola(telo, telo.faces, 5.0)
    off.oggetto("Shutter_Telo", telo, off.colori["serranda"])

    class Fondo:
        nero = bmesh.new()
    allu = bmesh.new()
    kit.scatola(allu, x - 0.030, x - 0.006, a + 0.032, b - 0.032, z0, mz1 + 0.022)
    maniglia(Fondo, (x - 0.006, (ma + mb) / 2, (mz0 + mz1) / 2), (0, 1, 0), (1, 0, 0), mb - ma)
    kit.uv_punto(Fondo.nero, Fondo.nero.faces)
    for n, bm, mt in (("Shutter_Fondo", allu, off.colori["allu"]), ("Shutter_Fondo_Maniglia", Fondo.nero, off.m("fessura"))):
        bm.normal_update()
        off.oggetto(n, bm, mt)

    # il rullo: due dischi rossi e il tubo avvolto in spire, piu' il mozzo d'ottone
    cx, cz, ya, yb, r = m.NASPO
    giri = 9
    tubo, dischi, mozzo = bmesh.new(), bmesh.new(), bmesh.new()
    passo = (yb - ya - 0.03) / giri
    righe = [(ya + 0.015, r - 0.095)]
    for i in range(giri):
        for k, h in ((0.12, 0.018), (0.5, 0.034), (0.88, 0.018)):
            righe.append((ya + 0.015 + passo * (i + k), r - 0.085 + h))
        righe.append((ya + 0.015 + passo * (i + 1), r - 0.085))
    kit.unisci(tubo, kit.loft([[(cx + q * math.cos(g), y, cz + q * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 20, endpoint=False)] for y, q in righe]))
    for y in (ya, yb):
        kit.tubo(dischi, (cx, y - 0.007, cz), (cx, y + 0.007, cz), r, seg=24)
        for k in range(3):                                                                               # le razze si vedono girare
            g = 2 * math.pi * k / 3
            for s in (1, -1):
                p = Vector((cx, y + s * 0.010, cz))
                kit.tubo(mozzo, p + Vector((math.cos(g), 0, math.sin(g))) * 0.05, p + Vector((math.cos(g), 0, math.sin(g))) * (r - 0.02), 0.009, seg=5)
    kit.tubo(mozzo, (cx, ya - 0.045, cz), (cx, yb + 0.045, cz), 0.036, seg=12)
    bmesh.ops.recalc_face_normals(tubo, faces=tubo.faces)
    for n, bm, mt in (("Hose_Reel_Tubo", tubo, off.colori["tela"]), ("Hose_Reel_Dischi", dischi, off.colori["rossa"]), ("Hose_Reel_Mozzo", mozzo, off.colori["ottone"])):
        bm.normal_update()
        kit.liscia(off.oggetto(n, bm, mt), 40)

    # fissi, con la scocca: le staffe del rullo, i ganci della lancia, il ripiano coi rotoli di scorta, l'estintore
    for y in (ya - 0.040, yb + 0.040):
        kit.prisma(ap.nero, [(cx - 0.16, z0), (cx + 0.16, z0), (cx + 0.035, cz + 0.05), (cx - 0.035, cz + 0.05)], 1, y - 0.008, y + 0.008)
    lx, lz, ly = m.NASPO_LANCIA
    for y in (ly + 0.17, ly - 0.36):
        kit.scatola(ap.nero, x0, lx + 0.045, y - 0.012, y + 0.012, lz - 0.058, lz - 0.040)
        kit.scatola(ap.nero, lx + 0.033, lx + 0.045, y - 0.012, y + 0.012, lz - 0.040, lz - 0.010)
    rip = 1.800
    kit.scatola(ap.allu, x0, x - 0.10, a + 0.005, b - 0.005, rip - 0.022, rip)
    def rotolo(y, z, q):
        for h, c in ((q, ap.tela), (q * 0.72, ap.nero), (q * 0.66, ap.tela), (q * 0.36, ap.nero), (q * 0.30, ap.tela)):      # le spire, viste di faccia
            k = (q - h) * 0.02
            kit.tubo(c, (x - 0.30, y, z + q), (x - 0.17 + k, y, z + q), h, seg=18)
        kit.tubo(ap.ottone, (x - 0.24, y + q * 0.45, z + 2 * q - 0.01), (x - 0.24, y + q * 0.45 + 0.07, z + 2 * q - 0.01), 0.034, seg=10)
    for y in (a + 0.22, a + 0.58, a + 0.94):
        rotolo(y, rip, 0.155)
    rotolo(b - 0.24, z0, 0.165)
    ex, ey = x - 0.24, b - 0.15
    ez = z0 + 0.40
    kit.scatola(ap.allu, x0, x - 0.10, yb + 0.075, b - 0.005, ez - 0.022, ez)
    kit.tubo(ap.rossa, (ex, ey, ez), (ex, ey, ez + 0.36), 0.070, seg=14)
    kit.tubo(ap.rossa, (ex, ey, ez + 0.36), (ex, ey, ez + 0.41), 0.070, seg=14, r2=0.026)
    kit.scatola(ap.nero, ex - 0.018, ex + 0.018, ey - 0.030, ey + 0.095, ez + 0.41, ez + 0.455)


def maniglia(ap, c, lungo, fuori, l):
    """Barra nera della serranda: due piedini e il corrimano."""
    c, u, n = Vector(c), Vector(lungo), Vector(fuori)
    def barra(a, b, h0, h1, z):
        q = [c + u * p + n * h + Vector((0, 0, k)) for p in (a, b) for h in (h0, h1) for k in (-z, z)]
        lo, hi = [min(p[i] for p in q) for i in range(3)], [max(p[i] for p in q) for i in range(3)]
        kit.scatola(ap.nero, lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
    barra(-l / 2, l / 2, 0.014, 0.028, 0.017)
    for a in (-l / 2, l / 2 - 0.035):
        barra(a, a + 0.035, 0.0, 0.020, 0.015)


def ricampiona(pts, giunta, n1, n2):
    """Linea aperta divisa alla giunta, con `n1` e `n2` tratti uguali."""
    P = np.array(pts, float)
    k = int(np.argmin(np.hypot(*(P - np.array(giunta)).T)))
    out = []
    for q, n in ((P[:k + 1], n1), (P[k:], n2)):
        t = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))])
        g = np.linspace(0, t[-1], n + 1)
        out += [(float(np.interp(v, t, q[:, 0])), float(np.interp(v, t, q[:, 1]))) for v in g][(1 if out else 0):]
    return out


def parafanghi(ap):
    """Parafanghi bianchi davanti: dall'attacco sulla cabina al labbro sopra la gomma, con la giunta fra i due pezzi; dentro, la vasca nera."""
    A, L = ricampiona(m.ATTACCO, m.GIUNTA[0], 11, 9), ricampiona(m.LABBRO, m.GIUNTA[1], 11, 9)
    c = Vector((0, Y_ANT, R + 0.05))
    for s in (1, -1):
        righe, buio = [], []
        for (ya, za), (yl, zl) in zip(A, L):
            a, l = Vector((0, ya, za)), Vector((0, yl, zl))
            f = (a - l).normalized()
            p = [(a - f * 0.004, 1.095), (a, 1.158), (a - f * 0.014, 1.186), (a.lerp(l, 0.45), 1.222), (a.lerp(l, 0.86), 1.240), (l, 1.238), (l + f * 0.012, 1.222)]
            righe.append([ap.bianco.verts.new((s * x, q.y, q.z)) for q, x in p])
            buio.append([ap.nero.verts.new((s * x, q.y, q.z)) for q, x in ((l + f * 0.012, 1.224), (l + f * 0.012, 0.62))])
        for bm, g in ((ap.bianco, righe), (ap.nero, buio)):
            for a, b in zip(g, g[1:]):
                for i in range(len(a) - 1):
                    q = bm.faces.new((a[i], b[i], b[i + 1], a[i + 1]))
                    q.normal_update()
                    d = centro(q) - c
                    d.x = 0
                    fuori = -d if bm is ap.nero or i == 5 else (d if i < 1 else Vector((s, 0, 0)) + d * 0.3)
                    if q.normal.dot(fuori) < 0:
                        q.normal_flip()
        k = 11                                                                                        # la giunta: riga scura di traverso
        pts = [v.co.copy() for v in righe[k]][1:6]
        for p, q in zip(pts, pts[1:]):
            kit.tubo(ap.nero, p, q, 0.004, seg=4)
        for r in (righe[0], righe[-1]):                                                               # i due capi chiusi
            q = ap.bianco.faces.new([ap.bianco.verts.new(v.co) for v in r])
            q.normal_update()
            if q.normal.dot(Vector((0, r[1].co.y - Y_ANT, 0))) < 0:
                q.normal_flip()


def scaletta(ap):
    """La scaletta bianca davanti alla ruota: parete in fondo, fiancata davanti col bordo, due gradini neri; dietro, la pedana e il montante."""
    for s in (1, -1):
        X = lambda a, b: sorted((s * a, s * b))
        y0, y1 = -3.268, -2.80
        kit.prisma(ap.bianco, [(y0, 0.470), (y0, SOTTO), (-2.67, SOTTO), (-2.74, 0.96), (-2.80, 0.72), (y1 - 0.02, 0.470)], 0, *X(0.86, 0.885))         # parete in fondo
        kit.prisma(ap.bianco, [(y0, 0.470), (y0, SOTTO - 0.002), (y0 + 0.028, SOTTO - 0.002), (y0 + 0.028, 0.470)], 0, *X(0.86, 1.150))                  # fiancata davanti
        kit.scatola(ap.bianco, *X(0.86, 1.158), y0, -2.90, 0.460, 0.545, smusso=0.012)                                                                       # fondo
        kit.prisma(ap.bianco, [(-2.940, 0.480), (-2.870, 0.62), (-2.815, 0.90), (-2.745, 1.03), (-2.715, SOTTO), (-2.655, SOTTO), (-2.695, 1.03), (-2.770, 0.90), (-2.825, 0.62), (-2.895, 0.480)], 0, *X(0.86, 1.162))         # verso la ruota
        kit.prisma(ap.bianco, [(-3.24, SOTTO - 0.02), (-2.67, SOTTO - 0.02), (-2.67, SOTTO), (-3.24, SOTTO)], 0, *X(0.86, 1.130))
        for z, a in ((0.878, -2.812), (0.545, -2.890)):
            kit.scatola(ap.plastica, *X(0.88, 1.140), y0 + 0.030, a, z, z + 0.030)
        # pedana di lamiera mandorlata sotto la porta di dietro, montante bianco
        a, b = -1.350, -0.430
        kit.scatola(ap.lamiera, *X(1.040, 1.075), a, b, 0.480, 0.735)
        kit.scatola(ap.lamiera, *X(1.040, 1.215), a, b, 0.452, 0.482)
        kit.scatola(ap.bianco, *X(1.020, 1.120), b, b + 0.100, 0.440, 0.735, smusso=0.010)
        kit.prisma(ap.nero, [(-1.44, 0.62), (-1.40, 0.62), (-1.30, 0.26), (-1.33, 0.25)], 0, *X(0.86, 1.20))                                                # paraspruzzi
        kit.prisma(ap.nero, [(2.80, 0.60), (2.83, 0.60), (2.89, 0.20), (2.86, 0.20)], 0, *X(0.63, 1.20))


def cornici(ap):
    """Il pannello bianco attorno alle ruote dietro, con l'arco schiacciato."""
    for s in (1, -1):
        kit.prisma(ap.bianco, list(m.CORNICE) + m.ARCO_POST[::-1], 0, *sorted((s * 1.110, s * 1.240)))
        g = m.ARCO_POST
        for (a, za), (b, zb) in zip(g, g[1:]):                                                         # vasca nera
            q = ap.nero.faces.new([ap.nero.verts.new((s * x, y, z)) for x, y, z in ((0.62, a, za + 0.002), (1.115, a, za + 0.002), (1.115, b, zb + 0.002), (0.62, b, zb + 0.002))])
            q.normal_update()
            if q.normal.dot(Vector((0, (a + b) / 2 - Y_POST, (za + zb) / 2 - R))) > 0:
                q.normal_flip()


def paraurti(ap):
    """Il paraurti di lamiera bianca: gira sugli spigoli, coi vani dei fari, delle trombe e della feritoia."""
    bm = bmesh.new()
    z0, z1 = m.PARA_Z
    P = co.giro_pianta(m.PARAURTI)
    co.a_profilo(bm, P, [(-0.075, z1), (-0.014, z1), (-0.003, z1 - 0.006), (0.0, z1 - 0.018), (0.0, z0 + 0.018), (-0.003, z0 + 0.006), (-0.014, z0), (-0.075, z0)])
    bm.normal_update()
    vano = lambda q, r, f=0.055: kit.incavo_vista(bm, kit.riquadro(*q, r, 2), "fronte", 1, fondo=f, materiale=1, scelta=lambda k: k.normal.y < -0.5, convesso=True)
    for s in (1, -1):
        a, za, b, zb = m.FARO_BUCA
        vano((min(s * a, s * b), za, max(s * a, s * b), zb), 0.020)
    vano(m.BUCA_SX, 0.030)
    vano(m.BUCA_TROMBE, 0.022)
    return bm


def riq(q, r=0.0, n=3):
    return kit.riquadro(*q, r, n)


avanti = lambda f, s: centro(f).y < -2.95 and f.normal.y < -0.15
lato = lambda f, s: centro(f).x * s > 0.85 and centro(f).y < -0.2 and f.normal.x * s > 0.3


def vetri(off, bm):
    """Zone nere (le gomme dei vetri) e dentro i vetri: parabrezza, deflettore e finestrino della porta, fisso, porta dietro."""
    par = [(-x, z) for x, z in m.PARABREZZA[:0:-1]] + list(m.PARABREZZA)
    par = [p for p in par if p[0] != 0]
    co.finestra(bm, par, "fronte", 1, lambda f: avanti(f, 1) and centro(f).z > 1.851)
    zone = [("Windshield", kit.allarga(par, -0.020), "fronte", 1, avanti)]
    for s in (1, -1):
        n = "Glass_Driver" if s > 0 else "Glass_Passanger"
        k = 2 if s > 0 else 4
        for nome, q, g in ((n, m.QUARTINO, 0.010), (n, m.VETRO_AV, 0.012), ("Glass_Side_%d" % k, riq(m.VETRO_2, 0.045), 0.018), ("Glass_Side_%d" % (k + 1), riq(m.VETRO_3, 0.045), 0.018)):
            co.finestra(bm, kit.allarga(q, g), "fianco", s, lambda f, s=s: lato(f, s))
            zone.append((nome, kit.allarga(q, -0.004), "fianco", s, lato))
    co.lastre(off, bm, zone)
    return zone


def linee(ap):
    """Fessure delle porte, pieghe della fiancata, gocciolatoio, giunte della furgonatura."""
    for s in (1, -1):
        F = lambda pts, l=0.010, h=0.002, p=0.034, d=None, s=s: ap.filo([ap.fianco(y, z, s) for y, z in pts], l, h, passo=p, dove=d)
        av = m.PORTA_AV
        F([(y + 0.007, z) for y, z in av[:4]] + [(av[4][0] + 0.009, av[4][1] - 0.007)], p=0.045)         # il bordo davanti corre sullo spigolo tondo: fitto
        F([(av[4][0] + 0.009, av[4][1] - 0.007), (av[5][0], av[5][1] - 0.007), (av[6][0] - 0.007, av[6][1] - 0.007)] + [(y - 0.007, z) for y, z in av[7:]], p=0.12)
        F(m.PORTA_DI, p=0.2)
        F([m.PORTA_DI[-1], (-0.90, 0.738), m.PORTA_DI[0]], p=0.2)
        for q in m.PIEGHE:                                                                             # pieghe: un filo di vernice che sporge
            for a, b in zip(q, q[1:]):
                F([(a[0] + 0.012, a[1]), (b[0] - 0.012, b[1])], 0.020, 0.005, 0.2, ap.tinta)
        F([(-3.02, 2.716), (-2.6, 2.716), (-1.5, 2.716), (-0.40, 2.716)], 0.022, 0.012, 0.5, ap.tinta)
        g0, g1, z0, z1 = m.FASCIA_CAB
        for a, b in ((g0 + 0.014, -2.130), (-2.104, -1.342), (-1.322, -0.446), (-0.424, g1 - 0.012)):       # la riga gialla, spezzata dalle porte
            F([(a, (z0 + z1) / 2), (b, (z0 + z1) / 2)], z1 - z0, 0.004, 0.035 if a < -3 else 0.10, ap.giallo)
        for y0, y1, z0, z1 in m.MANIGLIE:
            kit.unisci(ap.nero, kit.decalco(ap.src, riq((y0, z0, y1, z1), 0.018, 2), "fianco", s, 0.006, 1)[0])
            x = abs(ap.fianco((y0 + y1) / 2, (z0 + z1) / 2, s).x)
            kit.scatola(ap.plastica, *sorted((s * (x + 0.002), s * (x + 0.020))), y0 + 0.020, y1 - 0.035, (z0 + z1) / 2 - 0.012, (z0 + z1) / 2 + 0.022, smusso=0.005)
        for y in (1.376, 2.750):
            F([(y, m.FASCIA_ALTA + 0.004), (y, 2.848)], 0.007, p=1)
        F([(-0.070, m.FASCIA_ALTA + 0.009), (4.055, m.FASCIA_ALTA + 0.009)], 0.007, p=5)
        F([(-0.062, 0.54), (-0.062, 2.45)], 0.006, p=5)
        F([(4.040, 0.84), (4.040, 2.45)], 0.006, p=5)
        F([(3.836, 0.47), (3.836, 0.778)], 0.008, p=1)


def lente(dest, c, n, l, h, sp, rett, r=0.012, su=None):
    """Lampada squadrata: faccia davanti (centro `c`, normale `n`) col ritaglio `rett` dell'atlante delle luci, fianchi neri."""
    c, n = Vector(c), Vector(n).normalized()
    u = Vector((0, 0, 1)).cross(n).normalized()
    w = n.cross(u)
    out = bmesh.new()
    q = riq((-l / 2, -h / 2, l / 2, h / 2), r, 1)
    a = [out.verts.new(c + u * x + w * y) for x, y in q]
    b = [out.verts.new(c + u * x + w * y - n * sp) for x, y in q]
    f = out.faces.new(a)
    kit.uv_piano(out, [f], u, w, rett)
    lati = [out.faces.new((a[i - 1], b[i - 1], b[i], a[i])) for i in range(len(a))]
    kit.uv_punto(out, lati, kit.UV_NERO_LUCI)
    out.normal_update()
    if f.normal.dot(n) < 0:
        bmesh.ops.reverse_faces(out, faces=out.faces[:])
    kit.unisci(dest, out)


def testo(dest, t, u0, u1, z0, z1, punto, normale):
    """Una parola dentro il riquadro letto sulle foto: `punto(u, z)` la posa sulla lamiera (u cresce verso la destra di chi legge)."""
    co.CARATTERE = CARATTERE
    bm = co.scritta(t, z1 - z0, 2)
    lo, hi = min(v.co.x for v in bm.verts), max(v.co.x for v in bm.verts)
    for v in bm.verts:
        v.co = punto(u0 + (u1 - u0) * (v.co.x - lo) / (hi - lo), (z0 + z1) / 2 + v.co.y)
    gira(dest, bm, normale)


def gira(dest, bm, normale):
    bm.normal_update()
    n = Vector(normale)
    for f in bm.faces:
        if f.normal.dot(n) < 0:
            f.normal_flip()
    kit.unisci(dest, bm)


def disco_telefono(dest, u0, z0, r, punto, normale):
    """Il tondo accanto al 115: un cerchio, la cornetta a sinistra e i fori del disco a destra."""
    bm = bmesh.new()
    P = lambda k, a: (u0 + r * k * math.cos(a), z0 + r * k * math.sin(a))
    def arco(k0, k1, a0, a1, n):
        g = [math.radians(a) for a in np.linspace(a0, a1, n + 1)]
        v = [[bm.verts.new(punto(*P(k, a))) for k in (k0, k1)] for a in g]
        for a, b in zip(v, v[1:]):
            bm.faces.new((a[0], a[1], b[1], b[0]))
    arco(0.87, 1.0, 0, 360, 24)
    arco(0.50, 0.74, 118, 242, 8)
    arco(0.34, 0.74, 88, 118, 2)
    arco(0.34, 0.74, 242, 272, 2)
    for a in range(-75, 80, 25):
        x, z = P(0.60, math.radians(a))
        bm.faces.new([bm.verts.new(punto(x + r * 0.085 * i, z + r * 0.085 * j)) for i, j in ((-1, 0), (0, -1), (1, 0), (0, 1))])
    gira(dest, bm, normale)


def scritte(ap):
    """VIGILI DEL FUOCO e 115 sui fianchi, sulla cabina e sul muso."""
    d, x = ap.scritte, m.CASSA_X + 0.003
    z0, z1 = m.SCRITTE_Z
    for t, (a, b) in m.SCRITTE.items():
        testo(d, t, a, b, z0, z1, lambda u, z: Vector((x, u, z)), (1, 0, 0))
    disco_telefono(d, m.DISCO[0], (z0 + z1) / 2, m.DISCO[1], lambda u, z: Vector((x, u, z)), (1, 0, 0))
    for t, (a, b) in m.SCRITTE_DX.items():                                                            # a destra si legge dalla coda al muso
        testo(d, t, -a, -b, z0, z1, lambda u, z: Vector((-x, -u, z)), (-1, 0, 0))
    disco_telefono(d, -m.DISCO_DX, (z0 + z1) / 2, m.DISCO[1], lambda u, z: Vector((-x, -u, z)), (-1, 0, 0))
    (yd, zd, rd), (a, b, za, zb) = m.CAB_115
    l = (b - yd) + rd                                                                                 # tutto largo quanto il pannello: a destra il disco resta a sinistra di chi legge
    for s in (1, -1):
        p = (lambda u, z: ap.fianco(u, z, 1, 0.003)) if s > 0 else (lambda u, z: ap.fianco(yd - rd + b - u, z, -1, 0.003))
        testo(d, "115", a, b, za, zb, p, (s, 0, 0))
        disco_telefono(d, yd, zd, rd, p, (s, 0, 0))
    w, za, zb = m.SCRITTA_MUSO
    testo(d, "VIGILI DEL FUOCO", -w / 2, w / 2, za, zb, lambda u, z: ap.davanti(u, z, -m.RIENTRO + 0.003), (0, -1, 0))


def muso(bm, ap):
    """Il cofano: pannello rientrato con le tre feritoie, maniglie, luci blu; sotto, la fascia nera fino al paraurti."""
    davanti = lambda f: centro(f).y < -3.2 and f.normal.y < -0.5
    kit.incavo_vista(bm, riq((-0.970, 1.100, 0.970, 1.680)), "fronte", 1, fondo=m.RIENTRO, materiale=None, scelta=davanti, bordo=0.010, convesso=True)
    for a, z0, z1 in m.FERITOIE:
        kit.incavo_vista(bm, riq((-a, z0, a, z1)), "fronte", 1, fondo=0.030, scelta=davanti, convesso=True)
        for t in (1, -1):                                                                              # ai capi due tappi di plastica, in mezzo una stecca
            x = t * (a - 0.115)
            y = ap.davanti(x, z0).y + m.RIENTRO
            kit.scatola(ap.plastica, x - 0.112, x + 0.112, y + 0.012, y + 0.026, z0 + 0.003, z1 - 0.003)
        if z1 - z0 > 0.06:
            z, an = (z0 + z1) / 2, []
            for x in np.linspace(-a + 0.23, a - 0.23, 5):
                y = ap.davanti(float(x), z).y + m.RIENTRO + 0.014
                an.append([(float(x), y + p, z + q) for p, q in ((0, -0.004), (0, 0.004), (0.014, 0.004), (0.014, -0.004))])
            kit.unisci(ap.plastica, kit.loft(an))
    a, b, z0, z1 = m.MANIGLIE_COFANO
    X, Z, l, h = m.BLU_GRIGLIA
    y = ap.davanti(X, Z).y
    for s in (1, -1):
        kit.incavo_vista(bm, riq((min(s * a, s * b), z0, max(s * a, s * b), z1), 0.008, 1), "fronte", 1, fondo=0.028, scelta=davanti, convesso=True)
        blu(ap, (s * X, y - 0.030, Z), (0, -1, 0), l, h, 0.075)
        ap.filo([ap.davanti(s * x, z) for x, z in ((1.002, 1.072), (1.002, 1.30), (1.002, 1.60), (1.002, 1.832))], 0.011, 0.002, passo=0.2)       # fra cofano e cantonale
    ap.filo([ap.davanti(x, m.COFANO_PIEGA) for x in np.linspace(-0.985, 0.985, 9)], 0.012, 0.004, passo=0.3)                                    # sotto il labbro del cofano
    P = [(x * 0.985, y + 0.030) for x, y in forma.pianta(SOTTO)[:9] if y < -3.29]                               # si ferma alla scaletta
    co.a_profilo(ap.nero, co.giro_pianta(P), [(-0.05, 0.930), (0.0, 0.930), (0.0, SOTTO + 0.004), (-0.05, SOTTO + 0.004)])


def mattonella(dest, c, n, l, h, a, b, r):
    """Scatolina smussata larga `l` e alta `h` che guarda verso `n`, da `a` a `b` davanti al punto `c`."""
    c, n = Vector(c), Vector(n).normalized()
    u = Vector((0, 0, 1)).cross(n).normalized()
    w = n.cross(u)
    kit.unisci(dest, kit.loft([[tuple(c + n * k + u * x * q + w * y * q) for x, y in riq((-l / 2, -h / 2, l / 2, h / 2), r, 1)] for k, q in ((a, 1.0), (b - 0.010, 1.0), (b, 0.90))]))


def blu(ap, c, n, l, h, sp):
    """Luce blu squadrata: scatola nera e, davanti, la lente."""
    mattonella(ap.nero, c, n, l, h, -sp, 0.0, 0.014)
    mattonella(ap.blu, c, n, l * 0.86, h * 0.80, -0.02, 0.016, 0.012)


def fari(ap, luci):
    """Dentro i vani del paraurti: fari, trombe; sopra le frecce, sotto i fendinebbia, la targa."""
    F = luci["Headlights"]
    yp = lambda x: float(np.interp(abs(x), [p[0] for p in m.PARAURTI], [p[1] for p in m.PARAURTI]))
    for s in (1, -1):
        a, z0, b, z1 = m.FARO_VETRO
        x, y = s * (a + b) / 2, yp((a + b) / 2)
        kit.scatola(ap.nero, x - 0.150, x + 0.150, y + 0.022, y + 0.060, z0 - 0.018, z1 + 0.018, smusso=0.008)
        lente(F, (x, y + 0.012, (z0 + z1) / 2), (0, -1, 0), b - a, z1 - z0, 0.02, kit.rett_luce("faro_rettangolare"), 0.018)
        kit.scatola(ap.bianco, *sorted((s * 0.592, s * 0.680)), yp(0.62) + 0.030, yp(0.62) + 0.055, 0.700, 0.880)
        a, z0, b, z1 = m.FRECCIA
        n = Vector((s * 0.13, -1, 0)).normalized()
        lente(F, (s * (a + b) / 2, yp((a + b) / 2) - 0.010, (z0 + z1) / 2), n, b - a, z1 - z0, 0.02, ARANCIO, 0.006)
        a, z0, b, z1 = m.FENDINEBBIA
        x, z = s * (a + b) / 2, (z0 + z1) / 2
        kit.scatola(ap.nero, x - 0.108, x + 0.108, -3.375, -3.300, z - 0.060, z + 0.060, smusso=0.010)
        lente(F, (x, -3.382, z), (0, -1, 0), b - a - 0.012, z1 - z0 - 0.014, 0.012, kit.rett_luce("fendinebbia"), 0.010)
        kit.scatola(ap.nero, x - 0.02, x + 0.02, -3.36, -3.32, z + 0.05, m.PARA_Z[0] + 0.02)
        x = s * 0.465                                                                                 # le due viti nella gola, e la giunta del paraurti
        for z in (0.690, 0.860):
            kit.disco(ap.cromo, (x, yp(0.465) - 0.004, z), (0, -1, 0), 0.010, seg=6, spessore=0.012)
        kit.scatola(ap.nero, *sorted((s * 0.500, s * 0.504)), yp(0.5) - 0.002, yp(0.5) + 0.01, m.PARA_Z[0] + 0.012, m.PARA_Z[1] - 0.010)
    a, z0, b, z1 = m.BUCA_TROMBE
    for x in (a + 0.088, b - 0.088):
        c = Vector((x, yp(x) + 0.004, (z0 + z1) / 2))
        kit.unisci(ap.plastica, kit.loft([[tuple(c + Vector((r * math.cos(t), d, r * math.sin(t)))) for t in np.linspace(0, 2 * math.pi, 15)[:-1]]
                                          for r, d in ((0.062, 0.030), (0.063, 0.0), (0.055, -0.002), (0.034, 0.020), (0.018, 0.036))]))
        kit.disco(ap.allu, c + Vector((0, 0.018, 0)), (0, -1, 0), 0.014, seg=8, spessore=0.02)
    a, z0, b, z1 = m.TARGA_ANT
    y = yp(0.1) - 0.004
    kit.prisma(luci["Numberplate_Front"], [(y - 0.006, z0), (y + 0.006, z0), (y + 0.006, z1), (y - 0.006, z1)], 0, a, b)


def specchi(ap):
    """Specchi grandi su tubo nero coi soffietti; a destra anche il grandangolo sopra."""
    for s in (1, -1):
        X = lambda *p: Vector((s * p[0], p[1], p[2]))
        def testa(c, l, h, sp=0.085):
            c = X(*c)
            q = [(l / 2 * math.copysign(abs(math.cos(t)) ** 0.5, math.cos(t)), h / 2 * math.copysign(abs(math.sin(t)) ** 0.5, math.sin(t))) for t in np.linspace(0, 2 * math.pi, 13)[:-1]]
            kit.unisci(ap.nero, kit.loft([[(c.x + u * k, c.y + y, c.z + v * k) for u, v in q] for y, k in ((0.030, 0.96), (0.018, 1.0), (-0.015, 0.95), (-sp + 0.030, 0.45))]))
            f = ap.cromo.faces.new([ap.cromo.verts.new((c.x + u * 0.88, c.y + 0.032, c.z + v * 0.92)) for u, v in q])
            f.normal_update()
            if f.normal.y < 0:
                f.normal_flip()
        if s > 0:
            testa((1.392, -2.920, 2.290), 0.185, 0.340)
        else:
            testa((1.392, -2.920, 2.080), 0.175, 0.340)
            testa((1.392, -2.920, 2.395), 0.185, 0.170)
        giro = [(1.270, -2.930, 2.606), (1.340, -2.935, 2.588), (1.385, -2.940, 2.550), (1.402, -2.945, 2.490), (1.400, -2.950, 2.300), (1.388, -2.950, 2.060), (1.365, -2.955, 1.905), (1.310, -2.960, 1.825), (1.230, -2.960, 1.790)]
        co.tubi(ap.nero, [X(*p) for p in giro], 0.013, 6)
        for a, b, l, h, g in (((1.065, -2.955, 2.605), (1.285, -2.930, 2.606), 0.055, 0.080, 1.0), ((1.100, -2.915, 1.790), (1.245, -2.950, 1.790), 0.165, 0.150, 3.0)):
            a, b = X(*a), X(*b)                                                                       # soffietti di gomma, dal piede quadrato al tubo
            asse = (b - a).normalized()
            w = Vector((0, 0, 1))
            u = asse.cross(w).normalized()
            an = []
            for i, t in enumerate(np.linspace(0, 1, 9)):
                k = (1 - 0.75 * t ** g) * (1.0 if i % 2 == 0 else 0.88) / 2
                an.append([tuple(a.lerp(b, float(t)) + u * (x * l * k) + w * (z * h * k)) for x, z in ((1, 0.55), (0.55, 1), (-0.55, 1), (-1, 0.55), (-1, -0.55), (-0.55, -1), (0.55, -1), (1, -0.55))])
            kit.unisci(ap.nero, kit.loft(an))


def tergicristalli(ap):
    for perno, gomito, fine, a, b in (((0.610, 1.866), (0.545, 1.932), (0.145, 1.950), (-0.146, 1.953), (0.527, 1.920)),
                                      ((-0.237, 1.866), (-0.318, 1.933), (-0.665, 1.945), (-0.930, 1.932), (-0.325, 1.919))):
        kit.disco(ap.nero, ap.davanti(*perno, 0.030), (0, -1, 0), 0.022, seg=8, spessore=0.04)
        co.tubi(ap.nero, [ap.davanti(*perno, 0.030), ap.davanti(*gomito, 0.040), ap.davanti(*fine, 0.036)], 0.010, 5)
        co.tubi(ap.nero, [ap.davanti(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 0.014) for t in (0, 0.35, 0.7, 1)], 0.009, 4)


def visiera(ap, luci):
    """La visiera grigia sul bordo del tetto, i due lumini chiari agli angoli."""
    an = []
    for x in (-1.075, -1.04, -0.95, -0.75, -0.40, 0, 0.40, 0.75, 0.95, 1.04, 1.075):
        k = min(1.0, (1.08 - abs(x)) / 0.13) ** 0.5                                                      # ai capi si abbassa e si chiude
        y = -3.155 + 0.075 * (x / 0.95) ** 2 + 0.06 * (1 - k)
        z = 2.712 - 0.012 * abs(x) ** 3
        an.append([(x, y + a, z + b * k) for a, b in ((0.030, -0.004), (-0.012, 0.016), (-0.014, 0.034), (0.030, 0.066), (0.100, 0.090), (0.220, 0.102), (0.340, 0.098), (0.420, 0.060), (0.430, 0.0))])
    b = kit.loft(an)
    kit.unisci(ap.plastica, b)
    for s in (1, -1):
        p, _ = ap.tocca((s * 0.962, -9, 2.684), (0, 1, 0))
        n = Vector((s * 0.35, -0.90, 0.20)).normalized()
        mattonella(ap.bianco, p, n, 0.140, 0.062, -0.020, 0.010, 0.014)
        lente(luci["Headlights"], p + n * 0.013, n, 0.084, 0.034, 0.01, CHIARO, 0.006)


def lampeggianti(off):
    """I tre lampeggianti a cilindro: basi nere (`Lightbar_Base`) e lenti blu a parte, che il convertitore chiama LenteSx e LenteDx."""
    base, sx, dx = bmesh.new(), bmesh.new(), bmesh.new()
    x, y, z0, z1, r = m.LAMPEGGIANTE
    xd, yd, zd, zc, rd = m.LAMPEGGIANTE_DI
    for d, c, k, r in ((sx, (x, y, z0), z1 - z0, r), (dx, (-x, y, z0), z1 - z0, r), (sx, (xd, yd, zd), zc - zd, rd)):
        c = Vector(c)
        g = lambda rr, h: [(c.x + rr * math.cos(t), c.y + rr * math.sin(t), c.z + h) for t in np.linspace(0, 2 * math.pi, 17)[:-1]]
        kit.unisci(base, kit.loft([g(r * 1.28, -0.03), g(r * 1.28, 0.012), g(r * 1.10, 0.030), g(r * 1.06, 0.062)]))
        kit.unisci(d, kit.loft([g(r, 0.055), g(r, 0.078), g(r * 0.955, k - 0.030), g(r * 0.90, k - 0.008), g(r * 0.70, k)]))
    kit.scatola(base, xd - 0.06, xd + 0.06, m.CASSA_Y[1] - 0.01, yd + 0.05, zd - 0.045, zd - 0.02)
    for nome, b, mt in (("Lightbar_Base", base, off.m("fessura")), ("Lightbar_LenteSx", sx, off.colori["luce"]), ("Lightbar_LenteDx", dx, off.colori["luce"])):
        b.normal_update()
        kit.uv_punto(b, b.faces)
        kit.liscia(off.oggetto(nome, b, mt), 50)


def fianchi(ap, luci):
    """Lucine arancioni, chiusura del cassetto, gradino estraibile, presa d'aria dietro la cabina."""
    F = luci["Headlights"]
    for s in (1, -1):
        for x, y, z, l, h in ((1.226, -1.757, 1.092, 0.062, 0.062), (1.236, -1.445, 0.660, 0.045, 0.085), (m.CASSA_X, 1.400, 0.670, 0.045, 0.090), (m.CASSA_X, 4.010, 0.700, 0.055, 0.080)):
            lente(F, (s * (x + 0.012), y, z), (s, 0, 0), l, h, 0.03, ARANCIO, 0.008)
        kit.luce_tonda(F, (s * 1.246, -1.572, 0.535), (s, 0, 0), 0.028, ARANCIO, seg=10, spessore=0.03)
        x = m.CASSA_X
        kit.scatola(ap.nero, *sorted((s * (x - 0.01), s * (x + 0.004))), 3.260, 3.395, 0.640, 0.705)
        kit.scatola(ap.plastica, *sorted((s * x, s * (x + 0.010))), 3.275, 3.380, 0.675, 0.692)
        kit.scatola(ap.nero, *sorted((s * 0.72, s * 1.200)), 0.0, 1.360, 0.392, 0.440, smusso=0.008)
        kit.scatola(ap.plastica, *sorted((s * 0.75, s * 1.206)), 0.03, 1.330, 0.398, 0.412)
    # la colonna nera a lamelle dell'aria, dietro la cabina a sinistra; in mezzo, il buio fra cabina e furgonatura
    z = np.linspace(1.68, 2.56, 19)
    q = [(0.90, 1.66)] + [p for a, b in zip(z, z[1:]) for p in ((1.105, float(a)), (1.080, float(b) - 0.004))] + [(0.90, 2.56)]
    kit.prisma(ap.nero, q, 1, -0.205, -0.090)
    kit.prisma(ap.nero, [(0.62, 0.95), (1.02, 0.95), (1.06, 1.66), (0.90, 1.70)], 1, -0.190, -0.090)
    kit.scatola(ap.nero, -0.95, 0.90, -0.240, -0.070, 0.80, 2.56)


def dietro(ap, luci):
    """La coda: scala di alluminio sul mandorlato, luci, piastre a strisce, telaio coi bocchettoni."""
    y = m.CASSA_Y[1]
    T = luci["Taillights"]
    a, z0, b, z1 = m.MANDORLATO
    kit.scatola(ap.lamiera, a, b, y - 0.01, y + 0.005, z0, z1)
    kit.scatola(ap.nero, a, b, y - 0.01, y + 0.004, z1, 2.603)
    (xa, xb), yy, z0, z1 = m.SCALA
    for x in (xa, xb):                                                                                # scala
        kit.scatola(ap.allu, x - 0.022, x + 0.022, yy - 0.030, yy + 0.030, z0, z1 + 0.012)
        kit.scatola(ap.allu, x - 0.022, x + 0.022, 3.830, yy + 0.030, z1 - 0.030, z1 + 0.012)
        for z in (1.280, 2.250):                                                                      # piastre che la tengono, ganci sotto
            kit.scatola(ap.allu, x - 0.030, x - 0.022, y, yy + 0.020, z - 0.055, z + 0.055)
            kit.scatola(ap.plastica, x - 0.040, x + 0.010, y, y + 0.030, z - 0.260, z - 0.150)
    for z in m.PIOLI:
        kit.scatola(ap.allu, xa + 0.022, xb - 0.022, yy - 0.015, yy + 0.015, z - 0.014, z + 0.014)
    D = lambda pts, l=0.007: ap.filo([Vector((x, y, z)) for x, z in pts], l, 0.002, passo=9)
    D([(0.566, 1.26), (0.566, 2.600)])
    D([(-0.566, 1.26), (-0.566, 2.600)])
    D([(0.566, 2.500), (-0.566, 2.500)])
    x0, x1, zz0, zz1 = -1.094, -0.923, 0.828, 1.050
    kit.unisci(ap.tinta, kit.loft([[(x, y + h, z) for x, z in riq((x0 - e, zz0 - e, x1 + e, zz1 + e), 0.02, 2)] for h, e in ((-0.004, 0.022), (0.007, 0.018), (0.009, 0.008))]))
    kit.scatola(ap.nero, x0 + 0.028, x1 - 0.028, y, y + 0.012, zz0 + 0.02, zz1 - 0.01)
    for s in (1, -1):
        a, z0, b, z1 = m.FANALE_DI
        kit.scatola(ap.nero, *sorted((s * (a - 0.01), s * (b + 0.004))), y - 0.120, y - 0.020, z0 - 0.006, z1 + 0.004)
        for p, q, r in ((0, 0.24, ROSSO if s > 0 else CHIARO), (0.24, 0.78, ROSSO), (0.78, 1, ARANCIO)):
            lente(T, (s * (a + (b - a) * (p + q) / 2), y - 0.008, (z0 + z1) / 2), (0, 1, 0), (b - a) * (q - p) - 0.004, z1 - z0 - 0.008, 0.02, r, 0.004)
        X, Z, l, h = m.BLU_DI
        blu(ap, (s * X, y + 0.055, Z), (0, 1, 0), l, h, 0.06)
        kit.disco(ap.nero, (s * 1.140, y + 0.012, 2.526), (0, 1, 0), 0.044, seg=12, spessore=0.02)
        kit.luce_tonda(T, (s * 1.140, y + 0.013, 2.526), (0, 1, 0), 0.036, ROSSO, seg=12, spessore=0.01, bombatura=0.016, anelli=2)
        a, z0, b, z1, yy = m.PIASTRE                                                                    # piastre: strisce rosse di sbieco sul giallo
        kit.scatola(ap.giallo, *sorted((s * a, s * b)), yy - 0.008, yy, z0, z1)
        h = z1 - z0
        for i in range(3):                                                                            # salgono verso il centro, come nelle foto
            c = b - 0.330 * i
            q = ritaglia([(c, z0), (c - h, z1), (c - h - 0.165, z1), (c - 0.165, z0)], a, b)
            if len(q) < 3:
                continue
            f = ap.rosso.faces.new([ap.rosso.verts.new((s * x, yy + 0.002, z)) for x, z in q])
            f.normal_update()
            if f.normal.y < 0:
                f.normal_flip()
    kit.scatola(ap.nero, -1.10, 1.10, 3.850, 3.930, 0.500, 0.625)                                       # barra sotto
    a, z0, b, z1 = m.TARGA_POST
    kit.prisma(luci["Numberplate_Rear"], [(3.938, z0), (3.950, z0), (3.950, z1), (3.938, z1)], 0, a, b)
    for x, z, r in ((0.600, 0.700, 0.056), (-0.532, 0.729, 0.042)):                                       # bocchettoni d'ottone
        kit.tubo(ap.ottone, (x, 3.70, z), (x, 3.985, z), r * 0.75, seg=10)
        kit.tubo(ap.ottone, (x, 3.985, z), (x, 4.030, z), r, seg=12)
        kit.disco(ap.nero, (x, 4.032, z), (0, 1, 0), r * 0.45, seg=8, spessore=0.01)
    kit.scatola(ap.nero, -0.46, 0.46, 3.70, 3.80, 0.640, 0.945)
    kit.disco(ap.plastica, (0.02, 3.806, 0.850), (0, 1, 0), 0.030, seg=8, spessore=0.02)


def ritaglia(q, a, b):
    """Il poligono (x, z) fra le due verticali a e b."""
    for lim, segno in ((a, 1), (b, -1)):
        out = []
        for p, r in zip(q, q[1:] + q[:1]):
            dp, dr = (p[0] - lim) * segno, (r[0] - lim) * segno
            if dp >= 0:
                out.append(p)
            if dp * dr < 0:
                t = dp / (dp - dr)
                out.append((p[0] + (r[0] - p[0]) * t, p[1] + (r[1] - p[1]) * t))
        q = out
    return q


def scala(dest, x0, x1, y0, y1, z, pioli, h=0.075, spesso=0.030):
    for x in (x0, x1 - spesso):
        kit.scatola(dest, x, x + spesso, y0, y1, z, z + h)
    for y in np.linspace(y0 + 0.15, y1 - 0.15, pioli):
        kit.scatola(dest, x0 + spesso, x1 - spesso, float(y) - 0.014, float(y) + 0.014, z + h / 2 - 0.014, z + h / 2 + 0.014)


def tetto(ap):
    """Sul tetto: cassone di alluminio a sinistra con una scala sopra, a destra la scala italiana sui cavalletti, mancorrenti, rullo."""
    z, y1 = m.CASSA_Z[1], m.CASSA_Y[1]
    kit.scatola(ap.lamiera, 0.240, 0.780, 0.550, 3.420, z, z + 0.205, smusso=0.008)
    scala(ap.legno, 0.330, 0.700, 0.700, 3.300, z + 0.215, 9)
    for y in (1.15, 2.75):
        kit.scatola(ap.allu, 0.232, 0.788, y - 0.030, y + 0.030, z + 0.10, z + 0.300)
    for y in (0.80, 2.05, 3.55):                                                                       # cavalletti
        kit.scatola(ap.nero, -1.060, -0.360, y - 0.025, y + 0.025, z + 0.150, z + 0.185)
        for x in (-1.05, -0.40):
            kit.scatola(ap.nero, x - 0.02, x + 0.02, y - 0.020, y + 0.020, z, z + 0.155)
    scala(ap.legno, -1.020, -0.560, 0.620, 3.920, z + 0.188, 11)
    scala(ap.legno, -0.980, -0.600, 0.900, 3.700, z + 0.268, 9, 0.065)
    kit.scatola(ap.legno, -0.300, -0.120, 0.70, 3.30, z + 0.02, z + 0.110)
    kit.scatola(ap.bianco, -1.120, -0.620, 0.020, 0.480, z, z + 0.255, smusso=0.015)                      # cassetta bianca davanti
    kit.scatola(ap.nero, 0.250, 1.160, -0.040, 0.100, z, z + 0.215)
    a, b, y, zr, r = m.RULLO
    kit.tubo(ap.bianco, (a, y, zr), (b, y, zr), r, seg=10)
    for x in (a + 0.010, b - 0.010):
        kit.scatola(ap.nero, x - 0.012, x + 0.012, y1 - 0.120, y + 0.034, z - 0.01, zr + 0.034)
    co.tubi(ap.nero, [(0.526, 4.070, 2.560), (0.533, 4.135, 2.600), (0.540, 4.150, 2.785), (0.500, 4.150, 2.836), (-0.385, 4.062, 2.836), (-0.434, 4.050, 2.795), (-0.446, 4.050, z)], 0.014, 6)
    co.tubi(ap.nero, [(0.274, 4.120, 2.836), (0.274, 4.050, z)], 0.012, 6)
    co.tubi(ap.nero, [(0.274, 4.090, 2.725), (-0.438, 4.050, 2.725)], 0.012, 6)
    co.tubi(ap.nero, [(1.195, 4.070, 2.630), (1.180, 4.145, 2.670), (1.174, 4.150, 2.895), (1.168, 4.095, 2.940), (1.168, 3.760, 2.940), (1.168, 3.700, 2.900), (1.168, 3.700, 2.610)], 0.014, 6)
    x = ap.sopra(0.10, -2.20)
    kit.disco(ap.nero, x + Vector((0, 0, 0.02)), (0, 0, 1), 0.022, seg=8, spessore=0.03)                  # antenna
    kit.tubo(ap.nero, x, x + Vector((0.0, 0.17, 0.52)), 0.005, seg=4, r2=0.003)


def interni(off):
    """Sedili davanti, plancia, volante; dietro la panca coi respiratori gialli dei pompieri."""
    piano = 1.300
    sedile, giallo = off.colori["sedile"], off.colori["giallo"]
    co.posto_guida(off, 0.60, -2.30, 1.235, (-3.235, -2.960, 1.33, 1.890, 1.00), 0.225, sedile)
    bm, t, g = bmesh.new(), bmesh.new(), bmesh.new()
    kit.scatola(bm, -1.070, 1.070, -3.200, -0.330, piano - 0.012, piano)
    kit.scatola(bm, -0.26, 0.26, -3.05, -1.70, piano, 1.560, smusso=0.04)                                  # cofano del motore
    for x in (-0.60,):
        co.poltrona(t, x, -2.30, 1.235, 0.50)
        kit.scatola(bm, x - 0.17, x + 0.17, -2.60, -2.25, piano, 1.53)
    kit.scatola(bm, -1.00, 1.00, -1.960, -1.640, piano, 1.640)                                              # mobile dei respiratori
    kit.scatola(bm, -1.00, 1.00, -1.860, -1.820, 1.640, 2.330)
    for x in (-0.72, -0.36, 0.36, 0.72):
        kit.tubo(g, (x, -1.735, 1.660), (x, -1.735, 2.120), 0.078, seg=10)
        kit.tubo(g, (x, -1.735, 2.120), (x, -1.735, 2.185), 0.078, seg=10, r2=0.030)
        kit.tubo(bm, (x, -1.735, 2.185), (x, -1.735, 2.245), 0.020, seg=6)
    kit.scatola(bm, -1.02, 1.02, -0.860, -0.400, piano, 1.560)                                              # panca dietro
    for x in (-0.76, -0.25, 0.25, 0.76):
        co.poltrona(t, x, -0.470, 1.215, 0.47)
    kit.scatola(bm, -0.92, 0.92, -2.98, -2.90, 2.560, 2.660)
    for b in (bm, t, g):
        b.normal_update()
    kit.uv_interni(bm, bm.faces)
    kit.uv_punto(t, t.faces)
    kit.uv_punto(g, g.faces)
    off.oggetto("Interior", bm, off.m("interni"))
    off.oggetto("Interior_Sedili", t, sedile)
    kit.liscia(off.oggetto("Interior_Bombole", g, giallo), 40)


def telaio(off):
    """Sotto: longheroni, assali con le balestre, motore e cambio sotto la cabina, albero, serbatoio, marmitta."""
    bm = bmesh.new()
    for s in (1, -1):
        X = lambda a, b: sorted((s * a, s * b))
        kit.scatola(bm, *X(0.38, 0.46), -3.30, 3.84, 0.700, 0.930)
        for y in (Y_ANT, Y_POST):
            q = [(-0.72, 0.690), (-0.36, 0.615), (0, 0.590), (0.36, 0.615), (0.72, 0.690), (0.72, 0.715), (0.36, 0.655), (0, 0.650), (-0.36, 0.655), (-0.72, 0.715)]
            kit.prisma(bm, [(y + a, b) for a, b in q], 0, *X(0.40, 0.48))
        kit.tubo(bm, (s * 0.92, Y_ANT, R), (s * 1.03, Y_ANT, R), 0.10, seg=10)
    kit.tubo(bm, (-0.94, Y_ANT, R - 0.06), (0.94, Y_ANT, R - 0.06), 0.055, seg=8)
    kit.tubo(bm, (-0.80, Y_POST, R), (0.80, Y_POST, R), 0.090, seg=8)
    kit.scatola(bm, -0.19, 0.19, Y_POST - 0.24, Y_POST + 0.22, R - 0.19, R + 0.20, smusso=0.07)
    kit.scatola(bm, -0.33, 0.33, -3.05, -1.75, 0.560, 1.20, smusso=0.05)
    kit.scatola(bm, -0.18, 0.18, -1.75, -1.05, 0.600, 0.95, smusso=0.05)
    kit.scatola(bm, -0.44, 0.44, -3.34, -3.26, 0.480, 1.00)                                                 # radiatore
    kit.tubo(bm, (0, -1.05, 0.720), (0, Y_POST - 0.24, R + 0.04), 0.045, seg=7)
    for y in (-1.20, -0.20, 0.90, 3.05, 3.70):
        kit.scatola(bm, -0.40, 0.40, y - 0.04, y + 0.04, 0.740, 0.900)
    kit.tubo(bm, (-0.72, -1.20, 0.62), (-0.72, -0.35, 0.62), 0.13, seg=10)
    kit.tubo(bm, (-0.72, -0.35, 0.60), (-0.95, -0.10, 0.52), 0.045, seg=6)
    kit.scatola(bm, 0.52, 0.98, -1.25, -0.45, 0.480, 0.900, smusso=0.05)                                     # serbatoio
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    kit.uv_punto(bm, bm.faces, kit.UV_SOTTO)
    kit.liscia(off.oggetto("Bottom", bm, off.m("sotto")), 40)


def intero(off):
    ap = None
    cab0, cab = cabina()
    cassa0, bm = cassa()
    liscia = cab0
    kit.unisci(liscia, cassa0)
    liscia.normal_update()
    ap = pezzi(liscia)
    luci = {k: bmesh.new() for k in ("Headlights", "Taillights", "Numberplate_Rear", "Numberplate_Front")}
    if "blocco" in kit.argomenti():
        serrande(bm, ap)
        parafanghi(ap)
        scaletta(ap)
        cornici(ap)
        kit.unisci(bm, cab)
        chiudi(off, bm, ap, paraurti(ap))
        return co.ruote(off, R, Y_ANT, Y_POST, x_fuori=1.215)
    vetri(off, cab)
    muso(cab, ap)
    serrande(bm, ap)
    linee(ap)
    scritte(ap)
    parafanghi(ap)
    scaletta(ap)
    cornici(ap)
    para = paraurti(ap)
    fari(ap, luci)
    specchi(ap)
    tergicristalli(ap)
    visiera(ap, luci)
    fianchi(ap, luci)
    dietro(ap, luci)
    tetto(ap)
    kit.unisci(bm, cab)
    prima = sum(len(f.verts) - 2 for f in bm.faces)
    kit.alleggerisci(bm, 1.2)
    print("[autopompa] scocca:", prima, "triangoli, alleggerita", sum(len(f.verts) - 2 for f in bm.faces))
    chiudi(off, bm, ap, para)
    lampeggianti(off)
    interni(off)
    telaio(off)
    co.ruote(off, R, Y_ANT, Y_POST, x_fuori=1.215)
    for nome, b in luci.items():
        b.normal_update()
        off.oggetto(nome, b, off.m("targa" if nome.startswith("Number") else "luci"))


def pezzi(liscia):
    ap = co.Appoggio(liscia)
    ap.bianco, ap.giallo, ap.allu, ap.lamiera, ap.blu, ap.scritte, ap.rosso, ap.ottone, ap.legno, ap.tela, ap.rossa = (bmesh.new() for _ in range(11))
    return ap


def trama(nome, disegno):
    """Materiale con una texture piccola che si ripete, disegnata qui (niente foto): `disegno` = matrice alta x larga di RGB 0-1, riga 0 in basso."""
    h, w = disegno.shape[:2]
    img = bpy.data.images.new(nome, w, h)
    img.pixels.foreach_set(np.dstack([disegno, np.ones((h, w))]).astype(np.float32).ravel())
    img.pack()
    mt = co.materiale(nome, (1, 1, 1))
    t = mt.node_tree.nodes.new("ShaderNodeTexImage")
    t.image = img
    mt.node_tree.links.new(t.outputs["Color"], mt.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    return mt


def stecche():
    """Quattro stecche di serranda da 5 cm: appena bombate, con la fessura scura."""
    v = (np.arange(256) % 64) / 64
    k = 0.90 + 0.10 * np.sin(np.pi * np.clip((v - 0.10) / 0.90, 0, 1)) ** 0.6
    k = np.where(v < 0.06, 0.42, np.where(v < 0.11, 0.72, k))
    return np.repeat((k[:, None] * np.array([0.73, 0.725, 0.695]))[:, None, :], 16, axis=1)


def mandorlato():
    """Lamiera mandorlata: una mattonella da 10 cm con le mandorle girate un verso si' e uno no."""
    n = 128
    y, x = np.mgrid[0:n, 0:n] / n
    k = np.full((n, n), 0.60)
    for i in range(4):
        for j in range(4):
            cx, cy, g = (i + 0.5) / 4, (j + 0.5) / 4, 1 if (i + j) % 2 else -1
            dx, dy = (x - cx + 0.5) % 1 - 0.5, (y - cy + 0.5) % 1 - 0.5
            a, b = (dx + g * dy) / 2 ** 0.5, (dy - g * dx) / 2 ** 0.5
            d = (a / 0.125) ** 2 + (b / 0.042) ** 2
            k = np.where(d < 1, 0.80 - 0.10 * d, np.where(d < 1.5, 0.48, k))
    return k[..., None] * np.array([1.0, 0.99, 0.96])


def chiudi(off, bm, ap, para):
    mat = {"bianco": co.materiale("Bianco_VF", BIANCO), "giallo": co.materiale("Giallo_VF", GIALLO), "allu": co.materiale("Alluminio", (0.74, 0.74, 0.72)),
           "blu": co.materiale("Blu_Spento", BLU), "luce": co.materiale("Luce_Blu", (0.10, 0.36, 0.96)), "sedile": co.materiale("Sedile_VF", (0.10, 0.10, 0.11)),
           "rosso": co.materiale("Rosso_Strisce", (0.93, 0.20, 0.10)), "ottone": co.materiale("Ottone", (0.62, 0.49, 0.22)), "tela": co.materiale("Tela_Tubo", (0.78, 0.74, 0.64)), "rossa": co.materiale("Rosso_Naspo", (0.66, 0.07, 0.06)), "legno": co.materiale("Scala_Legno", (0.76, 0.57, 0.24)),
           "scritte": co.materiale("Scritta_Bianca", (0.93, 0.93, 0.90)),
           "serranda": trama("Serranda", stecche()), "lamiera": trama("Mandorlato", mandorlato())}
    off.colori = mat
    naspo(off, ap)
    ap.tinta.normal_update()
    kit.unisci(bm, ap.tinta, 0)
    bm.normal_update()
    f_di = lambda k: [f for f in bm.faces if f.material_index == k]
    kit.uv_scatola(bm, f_di(0))
    kit.uv_punto(bm, f_di(NERO))
    kit.uv_scatola(bm, f_di(SERRANDA), 5.0)
    kit.uv_scatola(bm, f_di(PIANO), 10.0)
    o = off.oggetto("Body", bm, off.m("corpo"), off.m("fessura"), mat["serranda"], mat["lamiera"])
    kit.liscia(o, 32, pesata=True)
    kit.uv_punto(para, para.faces)
    para.normal_update()
    kit.liscia(off.oggetto("Bumper_Front", para, mat["bianco"], off.m("fessura")), 32, pesata=True)
    for nome, b, mt, uv in (("Body_Seams", ap.nero, off.m("fessura"), None), ("Body_Plastics", ap.plastica, off.m("sotto"), kit.UV_PLASTICA),
                            ("Body_Listelli", ap.chiaro, off.m("sotto"), co.UV_GRIGIO), ("Body_Chrome", ap.cromo, off.m("cromo"), "scatola"),
                            ("Body_Bianco", ap.bianco, mat["bianco"], None), ("Body_Giallo", ap.giallo, mat["giallo"], None),
                            ("Body_Alluminio", ap.allu, mat["allu"], None), ("Body_Mandorlato", ap.lamiera, mat["lamiera"], "scatola"),
                            ("Body_Blu", ap.blu, mat["blu"], None), ("Body_Scritte", ap.scritte, mat["scritte"], None),
                            ("Body_Strisce", ap.rosso, mat["rosso"], None), ("Body_Ottone", ap.ottone, mat["ottone"], None), ("Body_Tela", ap.tela, mat["tela"], None), ("Body_Rossa", ap.rossa, mat["rossa"], None), ("Body_Scale", ap.legno, mat["legno"], None)):
        if not len(b.faces):
            continue
        b.normal_update()
        if uv == "scatola":
            kit.uv_scatola(b, b.faces, 10.0 if b is ap.lamiera else 1.0)
        else:
            kit.uv_punto(b, b.faces, *([uv] if uv else []))
        kit.liscia(off.oggetto(nome, b, mt), 35)


def main():
    off = kit.Officina("autopompa")
    intero(off)
    off.consegna(kit.argomenti()[0] if kit.argomenti() else None)


if __name__ == "__main__":
    main()
