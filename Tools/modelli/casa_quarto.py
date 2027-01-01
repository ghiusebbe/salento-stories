"""
La casa da comprare di Via Quarto, a Galatina, vista da fuori ("casa_quarto"): palazzetto a due piani, portoncino ad arco, balcone di ferro
a petto d'oca sulle mensole, garage con la serranda (che mette il gioco: "serrande" in world.json). Più "casa_vendesi", il cartello che sta
sul balcone finché non la si compra (Missions/Casa.cs).

La pianta, le altezze e il posto sono quelli veri della casa della mappa; la facciata è inventata. Dentro: casa_interno.py.

Convenzioni: facciata sul piano y = 0, verso -Y; x a destra guardandola dalla strada; l'origine a metà facciata, a terra.

    python3 Tools/modelli/tabacchi_texture.py ; python3 Tools/modelli/casa_texture.py
    blender -b -t 4 --python Tools/modelli/casa_quarto.py                # esporta e fa le anteprime (-- --piccole -v1: solo una, in fretta)
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune  # noqa: E402
import casa_interno as CI  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
from _comune import _collega, box, cilindro, esporta_prop, materiale, nuova_scena, srgb  # noqa: E402
from negozio import T, palla, quadro, tondo, tornito  # noqa: E402

PIANTA = [(-4.5, 0), (4.5, 0), (4.3, 8.0), (2.3, 8.1), (2.3, 10.6), (4.4, 10.4), (4.4, 17.6), (-4.7, 17.4)]     # antioraria vista dall'alto, dalla strada
ALTO, SOLAIO, TETTO = 9.3, 4.45, 8.5          # in cima al parapetto, marcapiano, terrazza
PORTA, FINESTRA, GARAGE = (-2.7, 1.3, 2.35), (-0.55, 0.9, 1.15, 2.75), (2.65, 2.9, 2.55)        # x, larga, alta (la finestra: x, larga, da, a)
SOPRA = ((-2.7, 1.0, 5.3, 7.3, False), (0.0, 1.15, 4.6, 7.3, True), (2.7, 1.0, 5.3, 7.3, False))  # x, larga, da, a, balcone
G_DENTRO = (0.85, 4.15, 7.0, 2.95)            # il garage dentro: da x a x, fondo, soffitto
FONDO = 0.28                                  # quanto rientrano porte e finestre
PAVIMENTO = 0.1


def tavolozza():
    M = CI.tavolozza()
    for k, t, col in (("facciata", "intonaco", (255, 218, 194)), ("calce", "intonaco", (250, 250, 255)), ("cemento", "intonaco", (186, 190, 204)), ("chianche", "conci", (236, 232, 226))):
        M[k] = N.tex("casa_f_" + k, "tab_" + t)
        M[k]["tinta"] = True
        M[k].diffuse_color = (*srgb(*col)[:3], 1)
    for k, t in (("portoncino", "casa_portoncino"), ("persiana", "casa_persiana"), ("quadretti", "casa_quadretti")):
        M[k] = N.tex("casa_t_" + k, t) if k == "portoncino" else N.tex("deco_casa_" + k, t)
    M["fregio"] = N.tex("deco_casa_conci", "tab_conci")               # sporgenze piccole: niente collisione
    for k, c in {"ferro": (38, 42, 44), "ottone": (196, 152, 72), "cotto": (184, 104, 66), "legno": (38, 74, 58), "bianco": (238, 236, 228), "zinco": (150, 152, 150), "buio": (30, 34, 38), "azzurro": (96, 138, 170)}.items():
        M["d_" + k] = materiale("deco_casa_" + k, srgb(*c))
    M["vetro"] = materiale("deco_vetro_casa", srgb(70, 92, 104), 0.2)
    M["lanterna"] = materiale("deco_lanterna", srgb(255, 214, 140), emissione=srgb(255, 200, 120))
    M["foglie_e"] = materiale("foglie_casa", srgb(70, 112, 52))
    M["fiore"] = materiale("foglie_fiore_casa", srgb(196, 46, 70))
    return M


VESTITI = {**CI.VESTITI, "facciata": 2.6, "calce": 2.6, "cemento": 2.6, "chianche": 1.0, "fregio": 1.0, "quadretti": 0.5}


def faccia(punti, mat, verso):
    """Un poligono piano girato dalla parte di 'verso'."""
    bm = bmesh.new()
    f = bm.faces.new([bm.verts.new(p) for p in punti])
    bm.normal_update()
    if f.normal.dot(Vector(verso)) < 0:
        f.normal_flip()
    me = bpy.data.meshes.new("muro")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    ob = bpy.data.objects.new("muro", me)
    _collega(ob)
    return ob


def muro(a, b, z0, z1, mat, fuori, fori=(), y=None):
    """Parete dritta da a a b (x, y) coi buchi rettangolari (da, a lungo il muro, da z, a z)."""
    l = math.dist(a, b)
    u = Vector((b[0] - a[0], b[1] - a[1], 0)) / l
    xs = sorted({0.0, l, *(q for f in fori for q in f[:2])})
    for x0, x1 in zip(xs, xs[1:]):
        m = (x0 + x1) / 2
        zs = [z0]
        for f in sorted((f for f in fori if f[0] < m < f[1]), key=lambda f: f[2]):
            zs += [f[2], f[3]]
        zs.append(z1)
        for p, q in zip(zs[::2], zs[1::2]):
            if q - p > 0.001:
                o = Vector((a[0], a[1], 0))
                faccia([o + u * x0 + Vector((0, 0, p)), o + u * x1 + Vector((0, 0, p)), o + u * x1 + Vector((0, 0, q)), o + u * x0 + Vector((0, 0, q))], mat, fuori)


def mazzette(x, l, z0, z1, mat, fondo=FONDO, sotto=True, sopra=True):
    """I lati del vano, fra il filo del muro e l'infisso."""
    for s in (-1, 1):
        faccia([(x + s * l / 2, 0, z0), (x + s * l / 2, fondo, z0), (x + s * l / 2, fondo, z1), (x + s * l / 2, 0, z1)], mat, (-s, 0, 0))
    if sopra:
        faccia([(x - l / 2, 0, z1), (x + l / 2, 0, z1), (x + l / 2, fondo, z1), (x - l / 2, fondo, z1)], mat, (0, 0, -1))
    if sotto:
        faccia([(x - l / 2, 0, z0), (x + l / 2, 0, z0), (x + l / 2, fondo, z0), (x - l / 2, fondo, z0)], mat, (0, 0, 1))


def estruso(profilo, x0, x1, mat):
    """Un profilo nel piano (y, z) allungato da x0 a x1: mensole, cornici."""
    bm = bmesh.new()
    a, b = [[bm.verts.new((x, *p)) for p in profilo] for x in (x0, x1)]
    n = len(profilo)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(a[::-1])
    bm.faces.new(b)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("profilo")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    _collega(bpy.data.objects.new("profilo", me))


def cornice(z, sporge, alta, x0=-4.5, x1=4.5, mat=None):
    """Cornice modanata: gola, listello e gocciolatoio."""
    s, h = sporge, alta
    estruso([(0, z), (-s * .25, z), (-s * .25, z + h * .2), (-s * .45, z + h * .35), (-s * .75, z + h * .5), (-s * .8, z + h * .62), (-s, z + h * .62), (-s, z + h * .92), (-s * .9, z + h), (0, z + h)], x0, x1, mat)


def tubo(nome, punti, r, mat, lati=5):
    return _comune.tubo(nome, punti, [r] * len(punti), mat, lati)


def porta(M):
    x, l, h = PORTA
    r = l / 2
    # le due ante e l'arco col sopraluce di ferro a raggiera
    for s in (-1, 1):
        quadro("anta", (x + s * l / 4, FONDO, h / 2 + 0.06), l / 2, h - 0.12, M["portoncino"], "-y")
        tornito("battente", [(0.05, 0), (0.055, 0.012), (0.02, 0.03), (0.018, 0.045)], M["d_ottone"], T(x + s * 0.24, FONDO, 1.38, math.pi / 2), 12)
        tubo("anello", [(x + s * 0.24 + 0.05 * math.sin(a), FONDO - 0.05, 1.34 - 0.05 + 0.05 * math.cos(a)) for a in [k * math.tau / 10 for k in range(11)]], 0.008, M["d_ottone"], 5)
    box("battuta", (x, FONDO - 0.02, 0.1), (0.05, 0.04, h - 0.12), M["d_legno"])
    box("pomello", (x + 0.08, FONDO - 0.05, 1.05), (0.03, 0.05, 0.16), M["d_ottone"])
    box("traverso", (x, FONDO - 0.02, h - 0.06), (l, 0.06, 0.1), M["d_legno"])
    n = 14
    giro = [(x + r * math.cos(math.pi * k / n), h + r * math.sin(math.pi * k / n)) for k in range(n + 1)]
    faccia([(a, FONDO + 0.02, b) for a, b in giro], M["vetro"], (0, -1, 0))
    for k in range(1, 6):
        a = math.pi * k / 6
        tubo("raggio", [(x + 0.17 * math.cos(a), FONDO - 0.02, h + 0.17 * math.sin(a)), (x + (r - 0.02) * math.cos(a), FONDO - 0.02, h + (r - 0.02) * math.sin(a))], 0.011, M["d_ferro"])
    for q in (0.17, 0.42):
        tubo("arco_ferro", [(x + q * math.cos(math.pi * k / 10), FONDO - 0.02, h + q * math.sin(math.pi * k / 10)) for k in range(11)], 0.012, M["d_ferro"])
    # il muro sopra l'arco, dentro il rettangolo lasciato da facciata()
    for a, b in zip(giro, giro[1:]):
        faccia([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], 0, h + r + 0.02), (a[0], 0, h + r + 0.02)], M["conci"], (0, -1, 0))
        m = ((a[0] + b[0]) / 2 - x, (a[1] + b[1]) / 2 - h)
        faccia([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], FONDO + 0.02, b[1]), (a[0], FONDO + 0.02, a[1])], M["conci"], (-m[0], 0, -m[1]))
    mazzette(x, l, 0.0, h, M["conci"], FONDO, sotto=False, sopra=False)
    box("soglia", (x, FONDO / 2 - 0.06, -0.3), (l + 0.1, FONDO + 0.16, 0.42), M["marmo"])
    # paraste, ghiera dell'arco, chiave con lo scudo, cornicetta
    for s in (-1, 1):
        box("parasta", (x + s * (r + 0.17), -0.05, 0), (0.26, 0.1, h - 0.02), M["fregio"])
        box("parasta_base", (x + s * (r + 0.17), -0.07, 0), (0.32, 0.14, 0.42), M["fregio"])
        for k, (d, a) in enumerate(((0.05, 0.05), (0.09, 0.05), (0.13, 0.05))):
            box("capitello", (x + s * (r + 0.17), -0.05 - d / 2, h - 0.17 + k * 0.05), (0.26 + d, 0.1 + d, a), M["fregio"])
    for q0, q1, sp in ((r + 0.02, r + 0.2, 0.06), (r + 0.2, r + 0.28, 0.1)):
        g = [(math.cos(math.pi * k / n), math.sin(math.pi * k / n)) for k in range(n + 1)]
        for a, b in zip(g, g[1:]):
            P = lambda c, q, y: (x + c[0] * q, y, h + c[1] * q)
            m = (a[0] + b[0], 0, a[1] + b[1])
            faccia([P(a, q0, -sp), P(b, q0, -sp), P(b, q1, -sp), P(a, q1, -sp)], M["fregio"], (0, -1, 0))
            faccia([P(a, q1, -sp), P(b, q1, -sp), P(b, q1, 0), P(a, q1, 0)], M["fregio"], m)
            faccia([P(a, q0, -sp), P(b, q0, -sp), P(b, q0, 0), P(a, q0, 0)], M["fregio"], (-m[0], 0, -m[2]))
    z = h + r
    estruso([(0, z - 0.06), (-0.14, z - 0.02), (-0.2, z + 0.36), (-0.24, z + 0.4), (-0.24, z + 0.46), (0, z + 0.46)], x - 0.13, x + 0.13, M["fregio"])
    tornito("scudo", [(0.1, 0), (0.1, 0.03), (0.07, 0.05), (0.002, 0.06)], M["fregio"], T(x, -0.16, z + 0.19, math.pi / 2) @ Matrix.Diagonal((0.95, 1.4, 1, 1)), 14)
    cornice(z + 0.46, 0.2, 0.16, x - r - 0.45, x + r + 0.45, M["fregio"])
    # lanterna a muro, campanello, due vasi
    lx, lz = x - r - 0.66, 2.55
    tubo("braccio", [(lx, 0, lz + 0.25), (lx, -0.14, lz + 0.34), (lx, -0.28, lz + 0.3), (lx, -0.3, lz + 0.2)], 0.014, M["d_ferro"])
    tornito("lanterna", [(0.05, 0), (0.095, 0.2)], M["lanterna"], T(lx, -0.3, lz - 0.06), 6)
    tornito("lanterna_tetto", [(0.115, 0), (0.05, 0.07), (0.012, 0.1)], M["d_ferro"], T(lx, -0.3, lz + 0.14), 6)
    tornito("lanterna_base", [(0.02, -0.04), (0.055, 0)], M["d_ferro"], T(lx, -0.3, lz - 0.06), 6)
    box("campanello", (x + r + 0.42, -0.015, 1.25), (0.1, 0.03, 0.16), M["d_ottone"])
    palla("campanello_tasto", (x + r + 0.42, -0.035, 1.35), 0.014, M["d_bianco"], 1, 8, 4)


def vaso(M, x, y, r, rng, fiori):
    tornito("vaso", [(r * .7, 0), (r * .95, r * 1.4), (r * 1.08, r * 1.42), (r * 1.08, r * 1.62), (r * .9, r * 1.62)], M["d_cotto"], T(x, y, 0.0), 14)
    for k in range(16):
        a, d = k * 2.4, r * (0.35 + 0.75 * (k % 4) / 3)
        palla("foglie", (x + d * math.cos(a), y + d * math.sin(a), r * 1.9 + r * 0.42 * (k % 5) * (1.2 - d / r * 0.5)), r * 0.42, M["fiore" if fiori and k % 4 == 1 else "foglie_e"], 0.8, 6, 4)


def finestra(M, x, l, z0, z1, aperta, mensola=True):
    """Infisso coi vetri in fondo al vano, mostra di pietra con la cimasa, persiane chiuse o aperte contro il muro."""
    mazzette(x, l, z0, z1, M["conci"])
    h, zc = z1 - z0, (z0 + z1) / 2
    if aperta:
        faccia([(x - l / 2, FONDO, z0), (x + l / 2, FONDO, z0), (x + l / 2, FONDO, z1), (x - l / 2, FONDO, z1)], M["vetro"], (0, -1, 0))
        for w, cx in ((0.07, x - l / 2 + 0.035), (0.07, x + l / 2 - 0.035), (0.09, x)):
            box("infisso", (cx, FONDO - 0.02, z0), (w, 0.05, h), M["d_bianco"])
        for z, w in ((z0, 0.1), (z1 - 0.07, 0.07), (z0 + h * 0.62, 0.04)):
            box("infisso", (x, FONDO - 0.02, z), (l, 0.045, w), M["d_bianco"])
        for s in (-1, 1):
            c = x + s * (l * 0.75 + 0.2)
            box("persiana_spessore", (c, -0.1, z0 + 0.03), (l / 2 - 0.02, 0.03, h - 0.06), M["d_legno"])
            quadro("persiana", (c, -0.118, zc), l / 2, h - 0.04, M["persiana"], "-y")
    else:
        for s in (-1, 1):
            quadro("persiana", (x + s * l / 4, 0.1, zc), l / 2, h, M["persiana"], "-y")
        box("battuta", (x, 0.085, z0), (0.05, 0.04, h), M["d_legno"])
    for s in (-1, 1):                                                 # la mostra, con le orecchie in alto
        box("mostra", (x + s * (l / 2 + 0.08), -0.03, z0), (0.16, 0.06, h + 0.14), M["fregio"])
        box("orecchia", (x + s * (l / 2 + 0.14), -0.035, z1 - 0.12), (0.2, 0.07, 0.26), M["fregio"])
    box("mostra", (x, -0.03, z1), (l, 0.06, 0.14), M["fregio"])
    cornice(z1 + 0.26, 0.22, 0.17, x - l / 2 - 0.3, x + l / 2 + 0.3, M["fregio"])
    for s in (-1, 1):
        tornito("voluta", [(0.05, -0.05), (0.05, 0.05)], M["fregio"], T(x + s * (l / 2 + 0.18), -0.07, z1 + 0.2, 0, math.pi / 2), 10)
    if mensola:
        cornice(z0 - 0.14, 0.17, 0.14, x - l / 2 - 0.24, x + l / 2 + 0.24, M["fregio"])


def balcone(M, x, larga, z, rng):
    sp = 0.95
    box("balcone", (x, -sp / 2, z - 0.15), (larga, sp, 0.11), M["conci"])
    cornice(z - 0.3, 0.1, 0.15, x - larga / 2, x + larga / 2, M["fregio"])
    for s in (-1, 1):                                                 # l'orlo sagomato della lastra
        box("orlo", (x + s * larga / 2, -sp / 2, z - 0.13), (0.08, sp + 0.08, 0.07), M["fregio"])
    box("orlo", (x, -sp, z - 0.13), (larga + 0.08, 0.08, 0.07), M["fregio"])
    for k in range(4):                                                # quattro mensole a voluta
        mx = x + (k - 1.5) * (larga - 0.36) / 3
        estruso([(0, z - 0.15), (-sp + 0.14, z - 0.15), (-sp + 0.1, z - 0.28), (-sp + 0.22, z - 0.38), (-0.5, z - 0.4), (-0.34, z - 0.52), (-0.24, z - 0.76), (-0.12, z - 0.86), (0, z - 0.88)], mx - 0.1, mx + 0.1, M["fregio"])
        for y, q, r in ((-sp + 0.2, z - 0.29, 0.1), (-0.13, z - 0.77, 0.08)):
            tornito("voluta", [(r * 0.5, -0.125), (r, -0.115), (r, 0.115), (r * 0.5, 0.125)], M["fregio"], T(mx, y, q, 0, math.pi / 2), 12)
    # la ringhiera a petto d'oca
    def bara(px, py, nx, ny):
        p = [(0.0, 0.0), (0.1, 0.12), (0.14, 0.27), (0.07, 0.48), (0.0, 0.66), (0.0, 0.98)]
        tubo("bacchetta", [(px + nx * a, py + ny * a, z + b) for a, b in p], 0.009, M["d_ferro"], 4)
    l = larga / 2 - 0.05
    n = 24
    for k in range(n + 1):
        bara(x - l + 2 * l * k / n, -sp + 0.06, 0, -1)
    for s in (-1, 1):
        for k in range(1, 9):
            bara(x + s * l, -sp + 0.06 + (sp - 0.06) * k / 9, s, 0)
    for h, r in ((0.02, 0.014), (0.66, 0.011), (0.98, 0.02)):
        tubo("corrimano", [(x - l, 0, z + h), (x - l, -sp + 0.06, z + h), (x + l, -sp + 0.06, z + h), (x + l, 0, z + h)], r, M["d_ferro"], 6)
    for s in (-1, 1):
        palla("pomo", (x + s * l, -sp + 0.06, z + 1.03), 0.04, M["d_ottone"], 1, 10, 6)
    box("ringhiera_ferma", (x, -sp + 0.06, z), (larga - 0.1, 0.06, 0.98), M["vetro"]) if False else None
    for s in (-1, 1):                                                 # gerani
        gia = set(bpy.context.scene.objects)
        vaso(M, 0, 0, 0.15, rng, True)
        for o in set(bpy.context.scene.objects) - gia:
            o.data.transform(T(x + s * (larga / 2 - 0.3), -0.55, z - 0.03))


def garage(M, rng):
    x, l, h = GARAGE
    a, b, fondo, alto = G_DENTRO
    t = 0.3
    mazzette(x, l, -0.25, h, M["conci"], t, sotto=False)
    for s in (-1, 1):
        box("stipite", (x + s * (l / 2 + 0.12), -0.04, 0), (0.24, 0.08, h), M["fregio"])
    estruso([(0, h), (-0.08, h), (-0.08, h + 0.3), (-0.12, h + 0.32), (-0.12, h + 0.38), (0, h + 0.38)], x - l / 2 - 0.24, x + l / 2 + 0.24, M["fregio"])
    for k in range(-3, 4):                                            # l'architrave a cunei
        estruso([(-0.082, h + 0.02), (-0.095, h + 0.02), (-0.095, h + 0.29), (-0.082, h + 0.29)], x + k * 0.42 - 0.19, x + k * 0.42 + 0.19, M["fregio"])
    # dentro: muri di calce, pavimento di cemento, travi
    p = [(a, t), (b, t), (b, fondo), (a, fondo)]
    faccia([(*q, PAVIMENTO) for q in p], M["cemento"], (0, 0, 1))
    faccia([(x - l / 2, 0.0, PAVIMENTO), (x + l / 2, 0.0, PAVIMENTO), (x + l / 2, t, PAVIMENTO), (x - l / 2, t, PAVIMENTO)], M["cemento"], (0, 0, 1))
    faccia([(x - l / 2, 0, PAVIMENTO), (x + l / 2, 0, PAVIMENTO), (x + l / 2, -0.45, -0.02), (x - l / 2, -0.45, -0.02)], M["cemento"], (0, 0, 1))
    faccia([(*q, alto) for q in p], M["calce"], (0, 0, -1))
    muro((a, t), (b, t), PAVIMENTO, alto, M["calce"], (0, 1, 0), [(x - l / 2 - a, x + l / 2 - a, PAVIMENTO, h)])
    for q0, q1, v in (((b, t), (b, fondo), (-1, 0, 0)), ((a, t), (a, fondo), (1, 0, 0)), ((a, fondo), (b, fondo), (0, -1, 0))):
        muro(q0, q1, PAVIMENTO, alto, M["calce"], v)
    for k in range(1, 4):
        box("trave", ((a + b) / 2, t + k * (fondo - t) / 4, alto - 0.14), (b - a, 0.16, 0.14), M["noce_scuro"])
    for s, q in ((1, a), (-1, b)):                                    # fascia di smalto grigio
        box("fascia", (q + s * 0.006, (t + fondo) / 2, PAVIMENTO), (0.012, fondo - t, 0.9), M["d_zinco"])
    # in fondo: scaffale coi barattoli, damigiane, la scala, la ruota appesa
    for z in (0.5, 1.05, 1.6):
        box("ripiano", ((a + b) / 2 - 0.5, fondo - 0.2, z), (1.7, 0.36, 0.04), M["noce"])
    for s in (-1, 1):
        box("montante", ((a + b) / 2 - 0.5 + s * 0.85, fondo - 0.2, PAVIMENTO), (0.05, 0.36, 1.75), M["noce_scuro"])
    for z in (0.54, 1.09):
        for k in range(7):
            c = ((a + b) / 2 - 1.22 + k * 0.24, fondo - 0.2 + 0.04 * (k % 2), z)
            r = 0.07 + 0.02 * ((k * 5 + int(z * 10)) % 3)
            tornito("latta", [(r, 0), (r, 0.2), (r * 0.9, 0.21)], M[("d_azzurro", "d_cotto", "d_zinco", "d_bianco")[(k * 3 + int(z * 10)) % 4]], T(*c), 10)
    for k in range(3):
        box("cassetta", ((a + b) / 2 - 1.05 + k * 0.5, fondo - 0.2, 1.64), (0.42, 0.3, 0.2), M["noce"])
    for k, (dx, r) in enumerate(((0.75, 0.21), (1.2, 0.19))):
        g = T((a + b) / 2 + dx, fondo - 0.28, PAVIMENTO)
        tornito("damigiana", [(r * .8, 0), (r, 0.08), (r, 0.26), (r * .6, 0.38)], M["d_cotto"], g, 14)
        tornito("damigiana_vetro", [(r * .6, 0.38), (0.05, 0.47), (0.035, 0.56), (0.045, 0.57), (0.045, 0.6)], M["d_legno"], g, 12)
    for s in (-1, 1):
        tubo("scala", [(b - 0.34 + 0.0, 4.4 + s * 0.2, PAVIMENTO), (b - 0.06, 4.4 + s * 0.17, 2.5)], 0.022, M["noce"])
    for k in range(7):
        f = (k + 0.7) / 7.6
        tubo("piolo", [(b - 0.34 + 0.28 * f, 4.4 - 0.19, PAVIMENTO + 2.4 * f), (b - 0.34 + 0.28 * f, 4.4 + 0.19, PAVIMENTO + 2.4 * f)], 0.015, M["noce"])
    tornito("gomma", [(0.17, -0.09), (0.28, -0.09), (0.31, -0.05), (0.31, 0.05), (0.28, 0.09), (0.17, 0.09)], M["d_buio"], T(a + 0.12, 5.2, 1.7, 0, math.pi / 2), 18)
    box("neon_attacco", ((a + b) / 2, 3.4, alto - 0.2), (0.12, 1.3, 0.05), M["d_bianco"])
    box("lampada", ((a + b) / 2, 3.4, alto - 0.235), (0.05, 1.2, 0.035), M["lanterna"])


def resto(M, rng):
    """Fianchi, retro, terrazza: semplici, si vedono poco."""
    n = len(PIANTA)
    for i in range(1, n):
        a, b = Vector(PIANTA[i]), Vector(PIANTA[(i + 1) % n])
        d = (b - a).normalized()
        fuori = (d.y, -d.x, 0)
        l = (b - a).length
        fori = []
        if i == n - 1:                                                # il fianco libero, a sud: tre finestrelle per piano
            fori = [(l - y - 0.45, l - y + 0.45, z, z + 1.35) for y in (4.2, 9.0, 13.6) for z in (1.5, 5.6)]
        elif i == n - 2:
            fori = [(c - 0.55, c + 0.55, z, z + 1.9) for c in (2.2, 6.6) for z in (0.3, 5.2)]
        muro(a, b, -0.6, ALTO, M["facciata"], fuori, fori)
        o = Vector((a.x, a.y, 0))
        u, w = Vector((d.x, d.y, 0)), Vector(fuori)
        for c0, c1, z0, z1 in fori:                                   # persiane chiuse a filo, con la mostra
            m = o + u * (c0 + c1) / 2
            ang = math.atan2(u.y, u.x)
            for s in (-1, 1):
                q = quadro("persiana", (0, 0, 0), (c1 - c0) / 2, z1 - z0, M["persiana"], "-y")
                q.data.transform(T(m.x + u.x * s * (c1 - c0) / 4 - w.x * 0.06, m.y + u.y * s * (c1 - c0) / 4 - w.y * 0.06, (z0 + z1) / 2, 0, 0, ang))
            for cx, cz, lx, lz in ((0, z1, c1 - c0 + 0.28, 0.14), (0, z0 - 0.12, c1 - c0 + 0.34, 0.12), (-(c1 - c0) / 2 - 0.07, z0, 0.14, z1 - z0), ((c1 - c0) / 2 + 0.07, z0, 0.14, z1 - z0)):
                box("mostra", (0, 0, 0), (lx, 0.16, lz), M["fregio"]).data.transform(T(m.x + u.x * cx - w.x * 0.03, m.y + u.y * cx - w.y * 0.03, cz, 0, 0, ang))
        # dentro il parapetto
        faccia([(*a, TETTO), (*b, TETTO), (*b, ALTO), (*a, ALTO)], M["calce"], (-fuori[0], -fuori[1], 0)).data.transform(Matrix.Translation(-w * 0.25))
        box("copertina", (0, 0, 0), (l + 0.1, 0.34, 0.07), M["fregio"]).data.transform(T(m_x(a, b) - w.x * 0.1, m_y(a, b) - w.y * 0.1, ALTO, 0, 0, math.atan2(u.y, u.x)))
    faccia([(-4.5, 0.25, TETTO), (4.5, 0.25, TETTO), (4.5, 0.25, ALTO), (-4.5, 0.25, ALTO)], M["calce"], (0, 1, 0))
    bm_tetto = faccia([(*p, TETTO) for p in PIANTA], M["chianche"], (0, 0, 1))
    bm_tetto.name = "terrazza"
    # il torrino della scala, la cisterna, l'antenna, i panni stesi
    box("torrino", (-2.9, 12.2, TETTO), (2.6, 3.4, 2.4), M["facciata"])
    box("torrino_tetto", (-2.9, 12.2, TETTO + 2.4), (2.9, 3.7, 0.14), M["fregio"])
    quadro("torrino_porta", (-2.9, 10.49, TETTO + 1.05), 0.9, 2.1, M["persiana"], "-y")
    cilindro("cisterna", (2.6, 14.6, TETTO + 0.3), 0.6, 1.2, M["d_bianco"], 16)
    for s in (-1, 1):
        box("cisterna_piede", (2.6 + s * 0.35, 14.6, TETTO), (0.2, 1.0, 0.3), M["conci"])
    tubo("antenna", [(-1.9, 13.4, TETTO + 2.5), (-1.9, 13.4, TETTO + 4.8)], 0.02, M["d_ferro"])
    tubo("antenna", [(-2.5, 13.4, TETTO + 4.6), (-1.3, 13.4, TETTO + 4.6)], 0.012, M["d_ferro"])
    for k in range(7):
        q = 0.5 - 0.04 * k
        tubo("antenna", [(-2.4 + 0.17 * k, 13.4 - q / 2, TETTO + 4.6), (-2.4 + 0.17 * k, 13.4 + q / 2, TETTO + 4.6)], 0.007, M["d_ferro"], 4)
    for y in (4.0, 8.0):
        tubo("palo", [(-2.5, y, TETTO), (-2.5, y, TETTO + 1.9)], 0.025, M["d_ferro"])
    tubo("filo", [(-2.5, 4.0, TETTO + 1.85), (-2.5, 6.0, TETTO + 1.76), (-2.5, 8.0, TETTO + 1.85)], 0.006, M["d_bianco"], 4)
    for y, l, h, m in ((4.7, 0.9, 1.1, "quadretti"), (5.8, 0.8, 0.9, "d_bianco"), (6.75, 0.5, 0.6, "d_azzurro"), (7.4, 0.5, 0.7, "d_bianco")):
        for v in ("+x", "-x"):
            quadro("panni", (-2.5 + (0.005 if v == "+x" else -0.005), y, TETTO + 1.78 - h / 2), l, h, M[m], v)


def m_x(a, b):
    return (a.x + b.x) / 2


def m_y(a, b):
    return (a.y + b.y) / 2


def casa(M):
    rng = random.Random(4)
    vani_sotto = [(4.5 + PORTA[0] - PORTA[1] / 2, 4.5 + PORTA[0] + PORTA[1] / 2, -0.6, PORTA[2] + PORTA[1] / 2 + 0.02),
                  (4.5 + FINESTRA[0] - FINESTRA[1] / 2, 4.5 + FINESTRA[0] + FINESTRA[1] / 2, FINESTRA[2], FINESTRA[3]),
                  (4.5 + GARAGE[0] - GARAGE[1] / 2, 4.5 + GARAGE[0] + GARAGE[1] / 2, -0.6, GARAGE[2])]
    muro((-4.5, 0), (4.5, 0), -0.6, SOLAIO, M["conci"], (0, -1, 0), vani_sotto)
    muro((-4.5, 0), (4.5, 0), SOLAIO, ALTO, M["facciata"], (0, -1, 0), [(4.5 + x - l / 2, 4.5 + x + l / 2, a, b) for x, l, a, b, _ in SOPRA])
    # zoccolo, marcapiano, spigoli a bugne, cornicione coi dentelli, parapetto
    bordi = [-4.5] + [q for x, l in sorted(((PORTA[0], PORTA[1] + 0.66), (GARAGE[0], GARAGE[1] + 0.48))) for q in (x - l / 2, x + l / 2)] + [4.5]
    for a, b in zip(bordi[::2], bordi[1::2]):
        if b - a > 0.05:
            box("zoccolo", ((a + b) / 2, -0.035, -0.5), (b - a, 0.07, 1.25), M["fregio"])
            box("zoccolo_filo", ((a + b) / 2, -0.05, 0.75), (b - a, 0.1, 0.07), M["fregio"])
    cornice(SOLAIO - 0.12, 0.16, 0.22, mat=M["fregio"])
    for s in (-1, 1):
        for k in range(10):
            z = SOLAIO + 0.14 + k * 0.345
            box("bugna", (s * (4.5 - (0.24 if k % 2 else 0.17)), -0.02, z), (0.48 if k % 2 else 0.34, 0.04, 0.31), M["fregio"])
    cornice(TETTO - 0.42, 0.5, 0.42, -4.55, 4.55, M["fregio"])
    for k in range(30):
        box("dentello", (-4.35 + k * 0.3, -0.13, TETTO - 0.5), (0.15, 0.26, 0.13), M["fregio"])
    box("copertina", (0, 0.1, ALTO), (9.1, 0.36, 0.08), M["fregio"])
    porta(M)
    mazz = FINESTRA
    finestra(M, mazz[0], mazz[1], mazz[2], mazz[3], True)
    for k in range(6):                                                # la grata a terra
        tubo("grata", [(mazz[0] - 0.39 + k * 0.156, 0.03, mazz[2]), (mazz[0] - 0.39 + k * 0.156, 0.03, mazz[3])], 0.011, M["d_ferro"], 4)
    for z in (1.5, 1.95, 2.4):
        tubo("grata", [(mazz[0] - 0.45, 0.03, z), (mazz[0] + 0.45, 0.03, z)], 0.011, M["d_ferro"], 4)
    for x, l, a, b, balc in SOPRA:
        finestra(M, x, l, a, b, balc, not balc)
    balcone(M, 0.0, 2.9, SOPRA[1][2], rng)
    garage(M, rng)
    vaso(M, PORTA[0] - 1.25, -0.24, 0.2, rng, True)
    vaso(M, FINESTRA[0] + 0.1, -0.24, 0.17, rng, False)
    tubo("pluviale", [(4.36, -0.07, 0.2), (4.36, -0.07, TETTO - 0.5)], 0.045, M["d_zinco"], 8)
    resto(M, rng)


def vendesi(M):
    """Il cartello legato alla ringhiera: origine in mezzo."""
    CI.figura(M, "scheda", (0, -0.012, 0), 1.3, "-y")
    box("cartello", (0, 0, -0.51), (1.33, 0.02, 1.03), M["d_legno"])


def vesti(M):
    prima = CI.VESTITI
    CI.VESTITI = VESTITI
    CI.vesti(M)
    CI.VESTITI = prima


VEDUTE = (((-5.2, -12.5, 1.9), (0.0, 0, 4.3), 24), ((2.2, -7.0, 1.7), (-1.0, 0, 2.3), 24), ((1.6, -4.5, 1.7), (2.9, 4, 1.2), 22), ((-15, -14, 15), (0, 7, 5), 30))


def luce_esterna(M):
    s = bpy.data.objects.new("Sole", bpy.data.lights.new("Sole", "SUN"))
    _collega(s)
    s.rotation_euler = (math.radians(48), 0, math.radians(-38))
    s.data.energy, s.data.angle, s.data.color = 4.2, 0.02, (1, 0.93, 0.82)
    w = bpy.data.worlds.new("Cielo")
    bpy.context.scene.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.62, 0.9, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.75
    bpy.context.scene.view_settings.view_transform = "Standard"
    bpy.context.scene.view_settings.exposure = -0.25
    box("via", (0, -8, -0.3), (60, 12.9, 0.18), materiale("v_asfalto", srgb(96, 94, 92)))
    box("marciapiede", (-6.0, -0.8, -0.2), (14.4, 1.5, 0.3), materiale("v_marciapiede", srgb(178, 170, 156)))
    box("marciapiede", (10, -0.8, -0.2), (11.8, 1.5, 0.3), materiale("v_marciapiede", srgb(178, 170, 156)))
    box("scivolo", (2.65, -0.8, -0.3), (2.9, 1.5, 0.37), materiale("v_marciapiede", srgb(178, 170, 156)))
    box("vicino", (9.5, 5, 0), (10, 10, 5.1), materiale("v_vicino", srgb(226, 208, 178)))


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    M = tavolozza()
    vendesi(M)
    vesti(M)
    esporta_prop("casa_vendesi")
    nuova_scena()
    _comune._materiali.clear()
    M = tavolozza()
    casa(M)
    vesti(M)
    print("PIANI STACCATI", _comune.stacca_piani())
    print("TRIANGOLI", N.dividi())
    esporta_prop("casa_quarto", luci=[round(PORTA[0] - PORTA[1] / 2 - 0.66, 2), 2.55, -0.3])
    if "--senza-anteprima" not in args:
        gia = set(bpy.context.scene.objects)
        if "--venduta" not in args:
            vendesi(M)
            for o in set(bpy.context.scene.objects) - gia:
                o.data.transform(T(0.0, -1.1, SOPRA[1][2] + 0.5))
        luce_esterna(M)
        TB.collega_texture()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        piccola = "--piccole" in args
        for k, (da, verso, lente) in enumerate(VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"casa_quarto_{k + 1}", da, verso, lente, [((2.65, 3.4, 2.5), 60, (1, 0.9, 0.75))] if k == 2 else [], 10 if piccola else 20, *((960, 540) if piccola else (1280, 720)))
