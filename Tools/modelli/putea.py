"""
Interno dell'alimentari "Il Ripiano del Gusto", a Nardò in Piazza San Domenico (oggetto unico "putea_interno"): ci si entra a piedi dalla porta
(World/StanzeVere.cs). Chi sta alla cassa, il panino e la rapina sono di Missions/Tabacchi.cs: per questo bancone, cassa e porta stanno dove li ha
il tabacchi. Stessa stanza, 5,6 x 6,6 m sotto una volta a crociera, ma di rovere chiaro come l'insegna di fuori.

In fondo i cassetti della pasta sfusa coi vetri, i ripiani dei barattoli e l'affettatrice; appesi sopra il bancone prosciutti, capocolli e caciocavalli; a
sinistra lo scaffale delle conserve e i sacchi dei legumi; a destra il vino (botte, damigiane, capasone) e le bibite; in vetrina la frutta.

Guscio, volta e cassa sono di negozio.py e tabacchi.py; la brocca è di Poly Haven (CC0), con officina.arredo. Scritte: Tools/caratteri (OFL).

Convenzioni (come tabacchi.py): origine al centro del pavimento, porta a -Y, bancone verso +Y. In Unity (x, z, y). Gli ingombri sono ripetuti in
Tabacchi.cs: si cambiano insieme.

    python3 Tools/modelli/putea_texture.py                                # etichette, cartelli, cibi, legno, iuta, vimini
    git lfs pull --include="Tools/ref_models/polyhaven/jug_01/**"
    blender -b -t 4 --python Tools/modelli/putea.py                       # esporta e fa le anteprime
    blender -b -t 4 --python Tools/modelli/putea.py -- --piccole -v1      # solo la prima veduta, in fretta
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
import luce_cotta as LC  # noqa: E402
import negozio as N  # noqa: E402
import tabacchi as TB  # noqa: E402
import officina as O  # noqa: E402
import ferramenta as F  # noqa: E402
import apri_stanze  # noqa: E402
import putea_texture as PT  # noqa: E402
from _comune import box, cilindro, esporta_prop, materiale, nuova_scena, srgb, tubo  # noqa: E402
from ferramenta import _disco, _oggetto, gira, sagoma  # noqa: E402
from negozio import ALTA, BANCO_ALTO, BANCO_FONDO, BANCO_Y, LARGA, T, X, Y, cartello, palla, quadro, tornito  # noqa: E402

NOME = "putea_interno"
MUCCHI = {"ceci": 0.15, "fave": 0.24, "lenticchie": 0.14, "fagioli": 0.17, "orecchiette": 0.2, "sagne": 0.28, "ditali": 0.15, "taralli": 0.34}      # metri che copre la texture


def tavolozza():
    M = TB.tavolozza()
    for k, v in {"salvia": (92, 116, 104), "spago": (214, 190, 146), "ferro": (72, 74, 78), "zinco": (176, 180, 184), "coccio": (176, 98, 62), "coccio_chiaro": (206, 158, 112), "vetro": (196, 210, 190),
                 "vetro_verde": (62, 86, 52), "vetro_scuro": (38, 44, 34), "vetro_rosa": (222, 130, 126), "oro": (210, 170, 84), "arancia": (238, 142, 40), "pomodoro": (202, 48, 34), "melanzana": (74, 36, 66),
                 "aglio": (238, 228, 212), "olive": (70, 62, 36), "salamoia": (110, 112, 62), "ricotta": (250, 246, 234), "carta": (226, 206, 168), "pomodorino": (214, 66, 34), "vino": (92, 20, 34), "mortadella": (206, 132, 124)}.items():
        M[k] = materiale("put_" + k, srgb(*v))
    for k in ("rovere", "iuta", "vimini", "cacio", "crosta", "cotenna", "budello", "pane", "tagli", "etichette", *MUCCHI):
        M[k] = N.tex("put_t_" + k, "put_" + k)
    M["luce_uscita"] = N.tex("neon_put_uscita", "put_etichette")
    M["rovere_scuro"] = N.tex("put_t_rovere_scuro", "put_rovere")
    M["rovere_scuro"]["tinta"] = True                                 # lo stesso legno, più scuro
    M["rovere_scuro"].diffuse_color = (*srgb(190, 158, 132)[:3], 1)
    M["cementine"] = N.tex("put_t_pavimento", "put_pavimento")
    M.update(noce=M["rovere"], noce_scuro=M["rovere_scuro"], legno=M["rovere"], fascia=M["rovere_scuro"])      # i nomi che si aspettano negozio.py e tabacchi.py
    return M


def riq(nome, dentro=0.6):
    """Il pezzo del foglio, come lo vuole quadro()."""
    x, y, w, h = PT.POSTI[nome]
    return ((x + dentro) / 1024, 1 - (y + h - dentro) / 512, (x + w - dentro) / 1024, 1 - (y + dentro) / 512)


def foglio(M, nome, centro, l, verso, h=None, pende=0.0, bordo=None):
    _, _, w, a = PT.POSTI[nome]
    h = h or l * a / w
    if bordo:
        dx, dy = {"-y": (0, 1), "+y": (0, -1), "+x": (-1, 0), "-x": (1, 0)}[verso]
        box("tavoletta", (centro[0] + dx * 0.012, centro[1] + dy * 0.012, centro[2] - h / 2 - 0.015), (0.02 if dx else l + 0.03, 0.02 if dy else l + 0.03, h + 0.03), M[bordo])
    return quadro("fig_" + nome, centro, l, h, M["etichette"], verso, riq(nome), pende)


def prezzo(M, i, x, y, z, verso="-y", l=0.13):
    """Il cartellino di lavagna sul suo stecco."""
    dx, dy = {"-y": (0, 0.005), "+x": (-0.005, 0), "-x": (0.005, 0)}[verso]
    box("stecco", (x + dx, y + dy, z - 0.06), (0.006, 0.006, 0.08), M["carta"])
    box("cartellino", (x + dx, y + dy, z + 0.01), (0.006 if dx else l, 0.006 if dy else l, l * 0.7), M["nero"])
    q = {"-y": (0, 0.0015), "+x": (-0.0015, 0), "-x": (0.0015, 0)}[verso]
    quadro("prezzo", (x - q[0], y - q[1], z + 0.01 + l * 0.35), l, l * 0.7, M["etichette"], verso, riq(f"prezzo{i}"))


def fascia(M, nome, raggio, z0, z1, posa, lati):
    """Un'etichetta che gira tutta attorno."""
    u0, v0, u1, v1 = riq(nome)
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    giu, su = ([bm.verts.new((raggio * math.cos(a * math.tau / lati), raggio * math.sin(a * math.tau / lati), z)) for a in range(lati)] for z in (z0, z1))
    for a in range(lati):
        b = (a + 1) % lati
        f = bm.faces.new((giu[a], giu[b], su[b], su[a]))
        f.smooth = True
        for lo, (q, v) in zip(f.loops, ((a, v0), (a + 1, v0), (a + 1, v1), (a, v1))):
            lo[lay].uv = (u0 + (u1 - u0) * q / lati, v)
    return _oggetto("fascia", bm, M["etichette"], posa)


def aperto(nome, profilo, mat, posa, lati=14, uv=None, mosso=0.0, r=None):
    """Come tornito, senza i due tondi che lo chiudono; mosso: di quanto si storce il contorno (i sacchi)."""
    ob = tornito(nome, profilo, mat, Matrix.Identity(4), lati, uv)
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if len(f.verts) > 4], context="FACES_ONLY")
    if mosso:
        f1, f2 = r.uniform(0, 6), r.uniform(0, 6)
        for v in bm.verts:
            a = math.atan2(v.co.y, v.co.x)
            k = 1 + mosso * (math.sin(3 * a + f1 + v.co.z * 5) + 0.6 * math.sin(5 * a + f2))
            v.co.x *= k
            v.co.y *= k
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.transform(posa)
    return ob


# ------------------------------------------------------------------ le cose che si vendono

def vaso(M, quale, x, y, z, raggio=0.047, alto=0.14, giro=0.0, panno=False):
    """Un barattolo di vetro: si vede quello che c'è dentro; tappo d'oro, o il fazzoletto legato con lo spago."""
    m = T(x, y, z, 0, 0, giro)
    fascia(M, f"vaso{quale}", raggio, 0.0, alto * 0.78, m, 10)
    aperto("vaso_collo", [(raggio, alto * 0.78), (raggio * 0.84, alto * 0.88)], M["vetro"], m, 10)
    if panno:
        aperto("vaso_panno", [(raggio * 1.14, alto * 0.8), (raggio * 0.9, alto * 0.9), (raggio * 0.94, alto), (0.001, alto * 1.01)], M["rosso" if quale % 2 else "ricotta"], m, 10)
    else:
        tornito("vaso_tappo", [(raggio * 0.9, alto * 0.87), (raggio * 0.9, alto * 0.99), (raggio * 0.82, alto), (0.001, alto)], M["oro"], m, 10)


def latta(M, quale, x, y, z, raggio=0.05, alto=0.11, giro=0.0):
    m = T(x, y, z, 0, 0, giro)
    fascia(M, f"latta{quale}", raggio, 0.006, alto - 0.006, m, 12)
    tornito("latta_bordo", [(raggio * 1.03, alto - 0.007), (raggio * 1.03, alto), (raggio * 0.94, alto), (raggio * 0.92, alto - 0.004), (0.001, alto - 0.004)], M["zinco"], m, 12)
    aperto("latta_piede", [(raggio * 1.03, 0.0), (raggio * 1.03, 0.007)], M["zinco"], m, 12)


def bottiglia(M, quale, x, y, z, giro=0.0, k=1.0):
    """Vino: 0 e 1 rosso in vetro scuro, 2 rosato, 3 bianco."""
    m = T(x, y, z, 0, 0, giro)
    v = M[("vetro_scuro", "vetro_scuro", "vetro_rosa", "salamoia")[quale]]
    tornito("bottiglia", [(0.036 * k, 0.0), (0.037 * k, 0.19 * k), (0.03 * k, 0.215 * k), (0.014 * k, 0.24 * k), (0.0135 * k, 0.295 * k)], v, m, 10)
    fascia(M, f"vino{quale}", 0.0378 * k, 0.05 * k, 0.15 * k, m, 10)
    tornito("capsula", [(0.0155 * k, 0.25 * k), (0.0155 * k, 0.298 * k), (0.001, 0.3 * k)], M[("vino", "oro", "rosa", "verde")[quale]], m, 8)


def pacco(M, quale, x, y, z, verso, l=0.13, h=0.2, p=0.07):
    """Un sacchetto di carta piegato in cima, con la figura davanti."""
    lungo = verso[1] == "y"
    box("pacco", (x, y, z), (l, p, h) if lungo else (p, l, h), M["carta"])
    q = {"-y": (0, -p / 2 - 0.001), "+x": (p / 2 + 0.001, 0), "-x": (-p / 2 - 0.001, 0)}[verso]
    quadro("pacco_figura", (x + q[0], y + q[1], z + h / 2), l, h, M["etichette"], verso, riq(f"pacco{quale}"))
    box("pacco_cima", (x, y, z + h), (l * 0.96, p * 0.3, 0.018) if lungo else (p * 0.3, l * 0.96, 0.018), M["carta"])


def taglio(M, quale, raggio, posa, lati=16):
    """La faccia tagliata: 0 mortadella, 1 salame, 2 prosciutto, 3 formaggio."""
    return _disco(M["tagli"], raggio, posa, 1, 0, lati, (quale / 4 + 0.006, 0.024, (quale + 1) / 4 - 0.006, 0.976))


def spago(M, x, y, su, giu):
    box("spago", (x, y, giu), (0.006, 0.006, su - giu), M["spago"])


def prosciutto(M, x, y, su, giro, k=1.0):
    """Il prosciutto col suo zoccolo, appeso per lo stinco."""
    spago(M, x, y, su, su - 0.09)
    m = T(x, y, su - 0.09, 0, 0, giro) @ Matrix.Scale(k, 4)
    tornito("prosciutto", [(0.02, 0.0), (0.03, -0.05), (0.034, -0.13), (0.07, -0.22), (0.125, -0.33), (0.138, -0.43), (0.115, -0.53), (0.055, -0.59), (0.01, -0.6)][::-1], M["cotenna"], m @ Matrix.Diagonal((1, 0.58, 1, 1)), 14, (0, 0, 2, 2))
    gira(aperto("prosciutto_magro", [(0.001, 0.014), (0.07, 0.006), (0.095, -0.012)][::-1], M["budello"], Matrix.Diagonal((0.9, 1.5, 1, 1)), 14, (0, 0, 1, 1)), m @ T(0.0, -0.068, -0.4, math.pi / 2 - 0.1))
    tornito("zoccolo", [(0.016, 0.0), (0.02, 0.018), (0.008, 0.045)], M["nero"], m, 8)
    gira(aperto("legaccio", [(0.031, -0.012), (0.036, 0.0), (0.031, 0.012)], M["spago"], T(0, 0, 0), 8), m @ T(0, 0, -0.05))


def capocollo(M, x, y, su, lungo, raggio, r):
    """Capocollo o salame legato a mano: la rete di spago gira attorno."""
    spago(M, x, y, su, su - 0.07)
    m = T(x, y, su - 0.07, 0, 0, r.uniform(0, 3))
    tornito("capocollo", [(0.008, -lungo), (raggio * 0.7, -lungo + raggio * 0.5), (raggio, -lungo * 0.78), (raggio * 0.96, -lungo * 0.3), (raggio * 0.66, -raggio * 0.5), (0.008, 0.0)], M["budello"], m, 10, (r.random(), 0, 2, lungo / 0.16))
    for q in range(max(2, round(lungo / 0.075))):
        z = -lungo + raggio * 0.7 + q * (lungo - raggio * 1.3) / max(1, round(lungo / 0.075) - 1)
        aperto("rete", [(raggio * 0.99, z - 0.004), (raggio * 1.05, z), (raggio * 0.99, z + 0.004)], M["spago"], m, 10)


def caciocavalli(M, x, y, su):
    """Una coppia a cavallo della sbarra."""
    for s in (-1, 1):
        gira(box("spago", (0, 0, -0.13), (0.006, 0.006, 0.13), M["spago"]), T(x, y, su, 0, -s * 0.42))
        tornito("caciocavallo", [(0.006, -0.3), (0.045, -0.29), (0.078, -0.24), (0.083, -0.18), (0.06, -0.11), (0.022, -0.07), (0.022, -0.055), (0.038, -0.035), (0.036, -0.012), (0.01, 0.0)], M["cacio"],
                T(x + s * 0.062, y, su - 0.1 - 0.012 * s), 12, (s * 0.3, 0, 1, 1))


def treccia(M, x, y, su, quanti, che, r, lungo=0.05):
    """Aglio, peperoncini o pomodorini appesi: un grappolo che scende."""
    box("spago", (x, y, su - quanti * lungo * 0.5), (0.008, 0.008, quanti * lungo * 0.5), M["spago"])
    for k in range(quanti):
        a, z = k * 2.4, su - 0.04 - k * lungo * 0.5
        if che == "aglio":
            tornito("aglio", [(0.006, -0.028), (0.026, -0.018), (0.029, -0.002), (0.012, 0.018), (0.005, 0.034)], M["aglio"], T(x + 0.028 * math.cos(a), y + 0.028 * math.sin(a), z), 8)
        elif che == "pomodorino":
            palla("pomodorino", (x + 0.03 * math.cos(a), y + 0.03 * math.sin(a), z), r.uniform(0.018, 0.024), M["pomodorino" if k % 4 else "pomodoro"], 0.95, 7, 4)
        else:
            tornito("peperoncino", [(0.002, -0.09), (0.011, -0.03), (0.004, 0.0)], M["peperoncino"], T(x + 0.016 * math.cos(a), y + 0.016 * math.sin(a), z, 0.5 * math.sin(a), -0.5 * math.cos(a)), 5)


def forma(M, x, y, z, raggio, alto, crosta="crosta", spicchio=None):
    """Una forma di formaggio; spicchio: gradi dove è stata tagliata una fetta."""
    if spicchio is None:
        tornito("forma", [(raggio * 0.95, 0.0), (raggio, alto * 0.2), (raggio, alto * 0.8), (raggio * 0.95, alto)], M[crosta], T(x, y, z), 20, (0, 0, 4, 1))
        return
    lati, da = 18, math.radians(spicchio)
    quanto = math.tau - math.radians(70)
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new()
    giu = [bm.verts.new((raggio * math.cos(da + quanto * k / lati), raggio * math.sin(da + quanto * k / lati), 0)) for k in range(lati + 1)]
    su = [bm.verts.new((v.co.x, v.co.y, alto)) for v in giu]
    for k in range(lati):
        f = bm.faces.new((giu[k], giu[k + 1], su[k + 1], su[k]))
        f.smooth = True
        for lo, (u, v) in zip(f.loops, ((k, 0), (k + 1, 0), (k + 1, 1), (k, 1))):
            lo[lay].uv = (u * 4 / lati, v)
    cima = bm.verts.new((0, 0, alto))
    for k in range(lati):
        f = bm.faces.new((cima, su[k], su[k + 1]))
        for lo in f.loops:
            lo[lay].uv = (lo.vert.co.x / 0.15, lo.vert.co.y / 0.15)
    _oggetto("forma", bm, M[crosta], T(x, y, z))
    for k in (0, lati):                                                 # le due facce del taglio, bianche
        a, n = da + quanto * k / lati, 1 if k else -1
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new()
        q = [bm.verts.new(p) for p in ((0, 0, 0), (raggio * math.cos(a), raggio * math.sin(a), 0), (raggio * math.cos(a), raggio * math.sin(a), alto), (0, 0, alto))]
        f = bm.faces.new(q if n < 0 else q[::-1])
        for lo in f.loops:
            lo[lay].uv = (lo.vert.co.xy.length / 0.2, lo.vert.co.z / 0.2)
        _oggetto("taglio", bm, M["cacio"], T(x, y, z))


def cesto(M, x, y, z, raggio, alto):
    aperto("cesto", [(raggio * 0.8, 0.0), (raggio, alto), (raggio * 1.05, alto + 0.012), (raggio * 1.02, alto + 0.022), (raggio * 0.94, alto + 0.008), (raggio * 0.78, alto * 0.3)], M["vimini"], T(x, y, z), 16, (0, 0, round(raggio * 26), 2))


def sacco(M, x, y, che, r, raggio=0.21, alto=0.46, pala=None):
    """Il sacco di iuta aperto, col bordo rimboccato, pieno fin quasi all'orlo."""
    m = T(x, y, 0, 0, 0, r.uniform(0, 6))
    aperto("sacco", [(raggio * 0.82, 0.0), (raggio * 1.04, 0.05), (raggio * 1.1, alto * 0.45), (raggio * 0.98, alto * 0.82), (raggio * 1.02, alto * 0.84), (raggio * 1.1, alto * 0.9), (raggio * 1.08, alto), (raggio * 0.98, alto * 1.02),
                     (raggio * 0.9, alto * 0.9)], M["iuta"], m, 18, (0, 0, 16, 7), 0.03, r)
    _disco(M[che], raggio * 0.955, m @ T(0, 0, alto * 0.93), MUCCHI[che], 0.05, 18)
    if pala is not None:                                                # la sessola
        q = T(x, y, alto * 0.93 + 0.05, 0, 0, pala) @ T(0.04, 0, 0.0, 0, -0.35, 0)
        bm = bmesh.new()
        giro = [-1.25 + 2.5 * k / 6 for k in range(7)]
        a = [bm.verts.new((0.0, 0.045 * math.sin(t), -0.045 * math.cos(t) + 0.045)) for t in giro]
        b = [bm.verts.new((-0.13 + 0.02 * abs(t), 0.05 * math.sin(t), -0.045 * math.cos(t) + 0.045)) for t in giro]
        for k in range(6):
            bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
        bm.faces.new(a[::-1])
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.004)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        _oggetto("sessola", bm, M["zinco"], q)
        gira(cilindro("sessola_manico", (0, 0, 0), 0.011, 0.1, M["rovere_scuro"], lati=8), q @ T(0.0, 0, 0.022, 0, math.pi / 2))


# ------------------------------------------------------------------ in fondo

def affettatrice(M, x, y, z):
    """Quella rossa col volano: base, colonna, lama, carrello col pezzo di mortadella."""
    ottone, rosso = M["ottone"], M["rosso"]
    for a in (-0.22, 0.2):
        for b in (-0.13, 0.13):
            cilindro("piede", (x + a, y + b, z), 0.016, 0.02, M["nero"], lati=8)
    box("affettatrice_base", (x, y, z + 0.02), (0.52, 0.32, 0.05), rosso)
    box("affettatrice_filo", (x, y, z + 0.07), (0.49, 0.29, 0.006), ottone)
    box("affettatrice_corpo", (x + 0.1, y + 0.08, z + 0.07), (0.2, 0.13, 0.16), rosso)
    gira(tornito("affettatrice_motore", [(0.05, 0.0), (0.068, 0.02), (0.068, 0.13), (0.05, 0.15)], rosso, T(0, 0, 0), 14), T(x + 0.1, y + 0.17, z + 0.2, math.pi / 2))
    gira(tornito("lama", [(0.146, 0.0), (0.15, 0.003), (0.1, 0.011), (0.03, 0.013)], M["acciaio"], T(0, 0, 0), 24), T(x + 0.07, y - 0.005, z + 0.235, math.pi / 2))
    gira(tornito("lama_mozzo", [(0.034, 0.0), (0.03, 0.018), (0.012, 0.024)], rosso, T(0, 0, 0), 12), T(x + 0.07, y - 0.015, z + 0.235, math.pi / 2))
    gira(aperto("lama_guardia", [(0.153, -0.012), (0.165, -0.008), (0.165, 0.012), (0.153, 0.014)], M["zinco"], T(0, 0, 0), 24), T(x + 0.07, y - 0.002, z + 0.235, math.pi / 2))
    v = T(x + 0.325, y + 0.02, z + 0.24, 0, math.pi / 2)                  # il volano, con le razze storte
    gira(aperto("volano", [(0.15, -0.014), (0.172, -0.01), (0.172, 0.01), (0.15, 0.014), (0.146, 0.0), (0.15, -0.014)], rosso, T(0, 0, 0), 24), v)
    gira(tornito("volano_mozzo", [(0.03, -0.016), (0.03, 0.016), (0.012, 0.024)], ottone, T(0, 0, 0), 12), v)
    for k in range(5):
        a = k * math.tau / 5
        gira(tubo("razza", [(0.02 * math.cos(a), 0.02 * math.sin(a), 0), (0.09 * math.cos(a + 0.22), 0.09 * math.sin(a + 0.22), 0), (0.152 * math.cos(a), 0.152 * math.sin(a), 0)], [0.011, 0.008, 0.01], rosso, 6), v)
    gira(cilindro("asse", (0, 0, -0.16), 0.014, 0.16, M["acciaio"], lati=8), v)
    gira(tornito("manopola", [(0.012, 0.0), (0.018, 0.02), (0.013, 0.07), (0.004, 0.078)], M["rovere_scuro"], T(0, 0, 0), 10), v @ T(0.13, 0, 0.014))
    box("carrello", (x - 0.1, y - 0.1, z + 0.085), (0.24, 0.13, 0.012), M["acciaio"])
    box("carrello_sponda", (x - 0.215, y - 0.1, z + 0.097), (0.008, 0.13, 0.06), M["acciaio"])
    m = T(x - 0.2, y - 0.1, z + 0.15, 0, math.pi / 2)
    tornito("mortadella", [(0.052, 0.0), (0.054, 0.012), (0.054, 0.19)], M["mortadella"], m, 14)
    taglio(M, 0, 0.0535, m @ T(0, 0, 0.1905))
    tubo("premi", [(x - 0.13, y - 0.04, z + 0.1), (x - 0.13, y - 0.04, z + 0.24), (x - 0.13, y - 0.1, z + 0.235)], [0.007, 0.007, 0.007], ottone, 6)


def pastiera(M, r):
    """Dietro il banco: due file di cassetti col vetro, si vede la pasta; sopra il piano di marmo e i ripiani coi barattoli."""
    x0, x1, p = -X + 0.02, 1.36, 0.42
    c, l, f = (x0 + x1) / 2, x1 - x0, Y - p
    box("pastiera", (c, Y - p / 2, 0.08), (l, p, 0.86), M["rovere_scuro"])
    box("pastiera_zoccolo", (c, Y - p / 2 + 0.03, 0), (l, p - 0.06, 0.08), M["nero"])
    box("pastiera_piano", (c, Y - p / 2 - 0.01, 0.94), (l + 0.02, p + 0.03, 0.04), M["marmo"])
    n, che = 8, ("orecchiette", "ditali", "sagne", "ceci", "orecchiette", "sagne", "ditali", "lenticchie", "sagne", "fagioli", "orecchiette", "ditali", "taralli", "orecchiette", "fave", "sagne")
    passo = l / n
    for i in range(n):
        for j in range(2):
            a, z, h = x0 + (i + 0.5) * passo, 0.12 + j * 0.41, 0.37
            w = passo - 0.05
            box("cassetto_cornice", (a, f - 0.008, z), (w, 0.016, h), M["rovere"])
            m = che[i + n * j]
            k = MUCCHI[m]
            u = r.random()
            quadro("vetro_pasta", (a, f - 0.0175, z + 0.15), w - 0.07, 0.2, M[m], "-y", (u, u, u + (w - 0.07) / k, u + 0.2 / k))
            box("cassetto_labbro", (a, f - 0.022, z + 0.255), (w - 0.06, 0.012, 0.012), M["rovere_scuro"])
            box("maniglia", (a, f - 0.03, z + 0.3), (0.085, 0.022, 0.014), M["ottone"])
            box("maniglia_targa", (a, f - 0.019, z + 0.285), (0.1, 0.005, 0.045), M["ottone"])
    # le piastrelle e i ripiani
    box("fondo_piastrelle", (c, Y - 0.006, 0.98), (l, 0.012, 1.42), M["piastrelle"])
    for q, z in enumerate((1.44, 1.76, 2.08)):
        box("ripiano", (c, Y - 0.11, z - 0.03), (l, 0.2, 0.03), M["rovere"])
        for x in (x0 + 0.02, x0 + l / 3, x0 + l * 2 / 3, x1 - 0.02):
            sagoma("mensola", [(0, 0), (0, -0.12), (0.025, -0.11), (0.14, -0.02), (0.15, 0)], 0.025, M["rovere_scuro"], T(x, Y, z - 0.03, 0, 0, -math.pi / 2))
        x, quale = x0 + 0.08, (q * 3 + 1) % 8
        while x < x1 - 0.06:
            for _ in range(r.choice((3, 4, 4))):
                if x > x1 - 0.06:
                    break
                k = (1.0, 1.08, 1.2)[q]
                if r.random() > 0.05:
                    vaso(M, quale, x, Y - 0.12 - r.uniform(0, 0.012), z, 0.045 * k, 0.15 * k, r.uniform(-0.35, 0.35), quale in (4, 7))
                x += 0.095 * k + 0.008
            quale = (quale + r.choice((1, 3))) % 8
            x += 0.015
    # il fregio, di rovere come l'insegna di fuori
    box("fregio", (c, Y - 0.06, 2.42), (l, 0.12, 0.4), M["rovere"])
    foglio(M, "insegna", (0.22, Y - 0.1215, 2.62), 2.2, "-y", 0.3)
    for z, d in ((2.4, 0.16), (2.8, 0.18)):
        box("fregio_filo", (c, Y - d / 2, z), (l + 0.04, d, 0.035), M["rovere_scuro"])
    for k in range(7):                                                  # in cima al fregio, i barattoli grandi
        vaso(M, (2, 5, 6, 1, 0, 3, 5)[k], x0 + 0.5 + k * 0.52, Y - 0.09, 2.835, 0.066, 0.2, 0.2 - 0.1 * (k % 3))
    # sul piano di marmo
    z = 0.98
    affettatrice(M, -0.35, Y - 0.24, z)
    box("tagliere", (-1.15, Y - 0.24, z), (0.5, 0.3, 0.035), M["rovere_scuro"])
    gira(tornito("prosciutto_tagliere", [(0.02, 0.0), (0.03, 0.06), (0.036, 0.15), (0.075, 0.24), (0.1, 0.32)], M["cotenna"], Matrix.Diagonal((1, 0.75, 1, 1)), 14, (0, 0, 2, 2)), T(-1.36, Y - 0.24, z + 0.115, 0, math.pi / 2 - 0.1))
    gira(taglio(M, 2, 0.099, Matrix.Diagonal((1, 0.75, 1, 1))), T(-1.36, Y - 0.24, z + 0.115, 0, math.pi / 2 - 0.1) @ T(0, 0, 0.3205))
    box("coltello", (-1.1, Y - 0.37, z + 0.036), (0.26, 0.022, 0.003), M["acciaio"])
    box("coltello_manico", (-0.91, Y - 0.37, z + 0.035), (0.12, 0.022, 0.016), M["nero"])
    for k, (x, y, rr) in enumerate(((-2.45, 0.24, 0.15), (-2.12, 0.27, 0.15), (-1.78, 0.22, 0.14), (-2.28, 0.24, 0.13))):      # le pagnotte
        tornito("pagnotta", [(rr * 0.8, 0.0), (rr, 0.035), (rr * 0.92, 0.085), (rr * 0.55, 0.125), (0.001, 0.135)], M["pane"], T(x, Y - y, z + (0.115 if k == 3 else 0)), 14, (k * 0.3, 0, 3, 1))
    prezzo(M, 11, -1.95, Y - 0.43, z + 0.06)
    for k in range(3):                                                  # la carta da banco, in rotoli
        gira(cilindro("rotolo", (0, 0, 0), 0.045, 0.34, M["carta" if k else "ricotta"], lati=12), T(0.5 + k * 0.095, Y - 0.4, z + 0.045, -math.pi / 2))
    for k, q in enumerate((4, 1, 3)):
        pacco(M, q, 0.95 + k * 0.15, Y - 0.25, z, "-y")


def bancone(M, r):
    y, z = BANCO_Y, BANCO_ALTO
    box("banco", (0, y + BANCO_FONDO / 2 + 0.03, 0.1), (LARGA, BANCO_FONDO - 0.08, z - 0.15), M["rovere"])
    box("banco_zoccolo", (0, y + BANCO_FONDO / 2 + 0.05, 0), (LARGA, BANCO_FONDO - 0.1, 0.1), M["nero"])
    box("banco_piano", (0, y + BANCO_FONDO / 2, z - 0.045), (LARGA, BANCO_FONDO + 0.06, 0.045), M["marmo"])
    TB.pannelli(M, -X + 0.03, X - 0.03, y + 0.07, 0.1, z - 0.15, 6)
    passo = (LARGA - 0.06) / 6
    for k in range(6):                                                  # negli specchi, le maioliche bianche
        box("banco_maioliche", (-X + 0.03 + (k + 0.5) * passo, y + 0.055, 0.25), (passo - 0.24, 0.012, 0.56), M["piastrelle"])
    foglio(M, "lavagna", (-0.46, y + 0.0375, 0.53), 0.46, "-y", bordo="rovere_scuro")
    # la vetrina dei formaggi: basamento di marmo, montanti d'ottone e il listello dove stava il vetro
    a, b = -2.68, -0.72
    c, l, p = (a + b) / 2, b - a, 0.44
    box("formaggi_base", (c, y + 0.3, z), (l, p, 0.035), M["rovere_scuro"])
    for x in (a + 0.01, c, b - 0.01):
        for s in (-1, 1):
            box("montante", (x, y + 0.3 + s * (p / 2 - 0.008), z + 0.035), (0.014, 0.014, 0.3), M["ottone"])
        box("montante", (x, y + 0.3, z + 0.335), (0.014, p, 0.012), M["ottone"])
    for s in (-1, 1):
        box("listello", (c, y + 0.3 + s * (p / 2 - 0.008), z + 0.335), (l, 0.014, 0.014), M["ottone"])
    q = z + 0.035
    forma(M, -2.47, y + 0.3, q, 0.155, 0.1, "crosta")
    forma(M, -2.47, y + 0.3, q + 0.1, 0.15, 0.095, "crosta", 235)
    forma(M, -2.11, y + 0.34, q, 0.14, 0.09, "cacio", 230)
    for k in range(5):                                                  # le ricotte nei cestini
        aperto("fuscella", [(0.05, 0.0), (0.062, 0.055), (0.066, 0.06), (0.06, 0.055)], M["vimini"], T(-1.78 + (k % 3) * 0.14, y + 0.2 + (k // 3) * 0.17, q), 12, (0, 0, 4, 1))
        tornito("ricotta", [(0.058, 0.045), (0.056, 0.07), (0.04, 0.085), (0.001, 0.09)], M["ricotta"], T(-1.78 + (k % 3) * 0.14, y + 0.2 + (k // 3) * 0.17, q), 12)
    for k in range(4):                                                  # le mozzarelle nel piatto
        palla("mozzarella", (-2.13 + (k % 2) * 0.085, y + 0.145 + 0.005 * k, q + 0.043), 0.04, M["ricotta"], 0.9, 10, 6)
    m = T(-1.24, y + 0.36, q + 0.116, 0, math.pi / 2)                    # la mortadella grande, intera e tagliata davanti
    gira(tornito("mortadella", [(0.06, -0.0), (0.1, 0.03), (0.112, 0.08), (0.112, 0.36)], M["mortadella"], T(0, 0, 0), 18), m)
    taglio(M, 0, 0.1115, m @ T(0, 0, 0.361), 18)
    for k in range(3):
        gira(aperto("mortadella_spago", [(0.112, -0.004), (0.117, 0.0), (0.112, 0.004)], M["spago"], T(0, 0, 0), 18), m @ T(0, 0, 0.1 + k * 0.09))
    for k in range(4):                                                  # fette già pronte, e due salami davanti
        taglio(M, 0, 0.075, T(-1.12 + k * 0.035, y + 0.17, q + 0.006 + k * 0.004, 0.02, 0.03), 14)
    for k in range(2):
        m = T(-1.44, y + 0.15 + k * 0.08, q + 0.034, 0, math.pi / 2, 0.06 * k)
        tornito("salame", [(0.012, -0.02), (0.032, 0.01), (0.034, 0.19)], M["budello"], m, 12, (k * 0.4, 0, 2, 2))
        taglio(M, 1, 0.0338, m @ T(0, 0, 0.1905), 12)
    for i, x in ((4, -2.5), (5, -2.12), (6, -1.05)):
        prezzo(M, i, x, y + 0.075, q + 0.06, l=0.12)
    N.cassa(M, N.CASSA_X, z, M["grigio"])            # il cassetto che si apre è un pezzo a parte, grigio (tabacchi_cassetto)
    # la bilancia col quadrante
    bx, by = 0.16, y + 0.34
    box("bilancia_base", (bx, by, z), (0.3, 0.24, 0.05), M["bianco"])
    box("bilancia_corpo", (bx, by + 0.04, z + 0.05), (0.21, 0.1, 0.2), M["bianco"])
    gira(aperto("bilancia_ghiera", [(0.1, 0.0), (0.1, 0.016), (0.091, 0.02), (0.088, 0.012)], M["ottone"], T(0, 0, 0), 20), T(bx, by - 0.01, z + 0.16, math.pi / 2))
    gira(_disco(M["etichette"], 0.09, Matrix.Identity(4), 1, 0, 20, riq("quadrante")), T(bx, by - 0.022, z + 0.16, math.pi / 2))
    gira(box("bilancia_ago", (0, 0, -0.012), (0.006, 0.004, 0.075), M["rosso"]), T(bx, by - 0.026, z + 0.16, 0, 0.35))
    tornito("bilancia_piatto", [(0.03, 0.0), (0.15, 0.03), (0.165, 0.055), (0.15, 0.04), (0.001, 0.012)], M["zinco"], T(bx, by, z + 0.25), 16)
    _disco(M["carta"], 0.1, T(bx, by, z + 0.283), 1, 0, 12)
    # a destra: olive in salamoia nei vasi di coccio, taralli nel cesto, l'olio
    for k, (x, che) in enumerate(((1.28, "olive"), (1.6, "lampascioni"))):
        aperto("ciotola", [(0.08, 0.0), (0.14, 0.09), (0.15, 0.12), (0.142, 0.126), (0.13, 0.1)], M["coccio"], T(x, y + 0.27, z), 16)
        _disco(M["salamoia"], 0.134, T(x, y + 0.27, z + 0.1), 1, 0, 16)
        for g in range(26):
            a, d = g * 2.4, 0.115 * math.sqrt((g + 0.5) / 26)
            palla("oliva", (x + d * math.cos(a), y + 0.27 + d * math.sin(a), z + 0.104 + 0.012 * (1 - d / 0.115)), 0.016 if che == "olive" else 0.019, M["olive" if che == "olive" and g % 3 else "salamoia" if che == "olive" else "melanzana" if g % 3 else "rosa"], 0.85, 6, 4)
    prezzo(M, 8, 1.28, y + 0.095, z + 0.06)
    cesto(M, 2.0, y + 0.28, z, 0.16, 0.12)
    _disco(M["taralli"], 0.145, T(2.0, y + 0.28, z + 0.112), MUCCHI["taralli"], 0.06, 16)
    for k, (dx, dy) in enumerate(((0, 0), (0.15, 0.03), (0.07, -0.14))):
        box("oliera", (2.37 + dx, y + 0.34 + dy, z), (0.12, 0.09, 0.2), M["ottone"])
        foglio(M, "olio", (2.37 + dx, y + 0.2945 + dy, z + 0.1), 0.118, "-y", 0.19)
        cilindro("oliera_tappo", (2.4 + dx, y + 0.34 + dy, z + 0.2), 0.014, 0.018, M["nero"], lati=8)


def appesi(M, r):
    """La sbarra sopra i formaggi; il resto del bancone è libero, se no non si vedono chi serve e l'insegna."""
    y, z = BANCO_Y + 0.34, 2.74
    tubo("sbarra", [(-X, y, z), (-0.84, y, z)], [0.016, 0.016], M["ferro"], 8)
    for x in (-1.9, -0.88):                                             # i tiranti fino alla volta
        box("tirante", (x, y, z), (0.014, 0.014, 0.72), M["ferro"])
    prosciutto(M, -2.55, y, z, 0.2)
    capocollo(M, -2.3, y, z, 0.36, 0.05, r)
    caciocavalli(M, -2.08, y, z)
    for k in range(3):
        capocollo(M, -1.88 + k * 0.095, y + 0.03 * (k % 2), z, (0.4, 0.3, 0.36)[k], (0.045, 0.034, 0.045)[k], r)
    prosciutto(M, -1.44, y, z, -0.15, 0.95)
    caciocavalli(M, -1.17, y, z)
    treccia(M, -0.99, y, z, 13, "peperoncino", r)
    treccia(M, -0.9, y, z, 12, "aglio", r)


# ------------------------------------------------------------------ le pareti

def scaffale(M, r):
    """A sinistra le conserve: tre campate di rovere con la cimasa."""
    x, y0, y1, d, alto = -X, -1.72, 0.92, 0.36, 2.16
    c = x + d / 2
    box("scaffale_fondo", (x + 0.012, (y0 + y1) / 2, 0), (0.02, y1 - y0, alto), M["rovere"])
    l = (y1 - y0) / 3
    for k in range(4):
        box("scaffale_fianco", (c, y0 + k * l, 0), (d, 0.035, alto), M["rovere_scuro"])
    for z in (0.08, 0.5, 0.86, 1.18, 1.5, 1.82, alto):
        box("scaffale_ripiano", (c, (y0 + y1) / 2, z), (d, y1 - y0, 0.026), M["rovere_scuro" if z == alto else "rovere"])
    box("scaffale_cimasa", (c + 0.01, (y0 + y1) / 2, alto + 0.026), (d + 0.05, y1 - y0 + 0.06, 0.04), M["rovere_scuro"])
    piani = ((0.526, ("latta", 0.05, 0.11)), (0.886, ("vaso", 0.055, 0.17)), (1.206, ("pacco", 0.065, 0.2)), (1.526, ("vaso", 0.046, 0.14)), (1.846, ("latta", 0.05, 0.11)))
    for k in range(3):
        a, b = y0 + k * l + 0.03, y0 + (k + 1) * l - 0.03
        for p, (z, (che, raggio, h)) in enumerate(piani):
            if k == 1:                                                  # la campata di mezzo scambia i piani, se no sembra una tappezzeria
                che, raggio, h = {"latta": ("pacco", 0.065, 0.2), "pacco": ("latta", 0.05, 0.11), "vaso": ("vaso", 0.05, 0.15)}[che]
            y, quale = a + raggio + 0.005, r.randrange(8)
            while y + raggio < b:
                fuori = x + d - raggio - 0.02 - r.uniform(0, 0.02)
                if r.random() > 0.07:
                    if che == "latta":
                        for q in range(2 if r.random() > 0.15 else 1):
                            latta(M, quale % 4, fuori, y, z + q * 0.111, raggio, h, r.uniform(-0.3, 0.3))
                    elif che == "vaso":
                        vaso(M, quale, fuori, y, z, raggio, h, r.uniform(-0.3, 0.3) + math.pi / 2 * 0, quale in (4, 7))
                    else:
                        pacco(M, quale % 6, x + d - 0.055 - r.uniform(0, 0.02), y, z, "+x")
                y += raggio * 2 + 0.01
                if r.random() < 0.3:
                    quale = r.randrange(8)
    # in basso le cassette con cipolle, patate e taralli; in cima cesti e una brocca
    for k, che in enumerate(("fave", "taralli", "ceci")):
        y = y0 + (k + 0.5) * l
        for s in (-1, 1):
            box("cassettone_fianco", (c + 0.01, y + s * (l / 2 - 0.05), 0.106), (0.32, 0.015, 0.22), M["rovere"])
        box("cassettone", (x + d - 0.02, y, 0.106), (0.018, l - 0.085, 0.22), M["rovere"])
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new()
        g = [[bm.verts.new((x + 0.03 + (d - 0.06) * i / 3, y + (l - 0.1) * (j / 4 - 0.5), 0.3 + (0 if i in (0, 3) or j in (0, 4) else 0.035))) for j in range(5)] for i in range(4)]
        for i in range(3):
            for j in range(4):
                f = bm.faces.new((g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]))
                f.smooth = True
                for lo in f.loops:
                    lo[lay].uv = (lo.vert.co.x / MUCCHI[che], lo.vert.co.y / MUCCHI[che])
        _oggetto("mucchio", bm, M[che], T(0, 0, 0))
    cesto(M, c, -1.25, alto + 0.066, 0.15, 0.13)
    for k in range(9):                                                  # taralli grandi, infilati alla rinfusa
        a = k * 2.4
        gira(aperto("friseddhra", [(0.055, -0.012), (0.06, 0.0), (0.05, 0.016), (0.03, 0.016), (0.02, 0.0), (0.028, -0.012), (0.055, -0.012)], M["pane"], T(0, 0, 0), 10, (k * 0.2, 0, 1, 1)), T(c + 0.07 * math.cos(a), -1.25 + 0.07 * math.sin(a), alto + 0.19 + 0.012 * (k % 3), 0.5 * math.sin(a), 0.5 * math.cos(a)))
    O.arredo("jug_01", 420, 128, (c, -0.5, alto + 0.066), rot=1.0)
    cesto(M, c, 0.25, alto + 0.066, 0.16, 0.17)
    for k in range(5):
        gira(tornito("filone", [(0.006, 0.0), (0.03, 0.04), (0.032, 0.34), (0.006, 0.38)], M["pane"], T(0, 0, 0), 8, (k * 0.2, 0, 1, 3)), T(c - 0.04 + 0.03 * (k % 3), 0.2 + k * 0.03, alto + 0.09, 0.25 - 0.1 * k, 0.2 * (k % 3 - 1)))


def legumi(M, r):
    """I sacchi fra lo scaffale e la porta, due file, con la sessola nei ceci."""
    for k, (x, y, che, i) in enumerate(((-2.5, -2.08, "ceci", 0), (-2.5, -2.56, "lenticchie", 2), (-2.48, -3.02, "fagioli", 3), (-2.02, -2.94, "fave", 1))):
        sacco(M, x, y, che, r, 0.215 if k else 0.225, (0.5, 0.46, 0.52, 0.42)[k], (0.4, None, None, 2.2)[k])
        prezzo(M, i, x + 0.13, y + 0.02, (0.5, 0.46, 0.52, 0.42)[k] + 0.07, "+x", 0.14)


def botte(M, x, y, raggio, alta):
    """La botte in piedi: le doghe panciute, i cerchi di ferro, il fondo incassato, la spina."""
    m = T(x, y, 0)
    pancia = [(raggio * (1 + 0.17 * math.sin(math.pi * k / 8)), alta * k / 8) for k in range(9)]
    aperto("botte", pancia + [(raggio * 0.9, alta), (raggio * 0.89, alta - 0.025)], M["rovere_scuro"], m, 22, (0, 0, 8, 1))
    _disco(M["rovere"], raggio * 0.9, m @ T(0, 0, alta - 0.024), 0.5, 0, 22)
    for a in range(5):                                                  # le fessure fra le assi del fondo
        q = (a - 2) * raggio * 0.34
        box("botte_fessura", (x + q, y, alta - 0.0238), (0.004, 2 * math.sqrt((raggio * 0.88) ** 2 - q * q), 0.001), M["nero"])
    for z in (0.05, 0.2, 0.3, 0.57, 0.67, 0.82):
        q = raggio * (1 + 0.17 * math.sin(math.pi * z / alta))
        g = raggio * 0.17 * math.pi / alta * math.cos(math.pi * z / alta) * 0.018
        aperto("cerchio", [(q + 0.002 - g, z - 0.018), (q + 0.006 - g, z - 0.017), (q + 0.006 + g, z + 0.017), (q + 0.002 + g, z + 0.018)], M["ferro"], m, 22)
    q = raggio * 1.07
    gira(cilindro("spina", (0, 0, 0), 0.014, 0.09, M["ottone"], lati=8), T(x - q + 0.01, y - 0.02, 0.13, 0, -math.pi / 2))
    box("spina_chiave", (x - q - 0.06, y - 0.02, 0.14), (0.014, 0.05, 0.03), M["ottone"])
    cilindro("spina_becco", (x - q - 0.072, y - 0.02, 0.09), 0.009, 0.04, M["ottone"], lati=8)


def damigiana(M, x, y, raggio, giro):
    """Il vino sfuso nella damigiana impagliata, col tappo di sughero."""
    m = T(x, y, 0, 0, 0, giro)
    aperto("damigiana_paglia", [(raggio * 0.82, 0.0), (raggio * 0.97, 0.04), (raggio, raggio * 1.1), (raggio * 0.96, raggio * 1.35), (raggio * 1.0, raggio * 1.38), (raggio * 0.94, raggio * 1.42)], M["vimini"], m, 18, (0, 0, 9, 4))
    aperto("damigiana", [(raggio * 0.95, raggio * 1.36), (raggio * 0.86, raggio * 1.62), (raggio * 0.5, raggio * 1.92), (raggio * 0.2, raggio * 2.06), (raggio * 0.17, raggio * 2.34), (raggio * 0.2, raggio * 2.36), (raggio * 0.2, raggio * 2.42)], M["vetro_verde"], m, 18)
    cilindro("sughero", (x, y, raggio * 2.4), raggio * 0.16, 0.05, M["legno_chiaro"], lati=10)
    for s in (-1, 1):
        gira(tubo("damigiana_manico", [(raggio * 0.97, 0.05, raggio * 1.1), (raggio * 1.13, 0.045, raggio * 1.2), (raggio * 1.13, -0.045, raggio * 1.2), (raggio * 0.97, -0.05, raggio * 1.1)], [0.012] * 4, M["vimini"], 6), m @ Matrix.Rotation(math.pi / 2 * (s + 1), 4, "Z"))


def cantina(M, r):
    """A destra il vino: la botte in piedi che fa da tavolino, le damigiane, il capasone, due mensole di bottiglie; poi le bibite fredde."""
    bx, by, alta = X - 0.36, -0.52, 0.87
    botte(M, bx, by, 0.27, alta)
    box("tagliere", (bx - 0.02, by + 0.02, alta), (0.34, 0.24, 0.02), M["rovere_scuro"], 0.3)      # l'assaggio
    forma(M, bx - 0.05, by + 0.05, alta + 0.02, 0.07, 0.05, "crosta", 200)
    for k in range(5):
        gira(taglio(M, 1, 0.022, T(0, 0, 0), 10), T(bx + 0.04 + 0.02 * (k % 3), by - 0.05 + k * 0.014, alta + 0.023 + k * 0.003, 0.05, 0.08))
    bottiglia(M, 0, bx + 0.08, by + 0.16, alta, 2.9)
    for k in range(2):                                                  # i due bicchieri, col vino
        tornito("bicchiere", [(0.022, 0.0), (0.028, 0.055), (0.001, 0.056)], M["vino"], T(bx - 0.13 + k * 0.03, by - 0.13 + k * 0.09, alta), 10)
        aperto("bicchiere_orlo", [(0.0282, 0.055), (0.031, 0.085), (0.029, 0.085), (0.0275, 0.056)], M["vetro"], T(bx - 0.13 + k * 0.03, by - 0.13 + k * 0.09, alta), 10)
    damigiana(M, X - 0.34, -1.14, 0.26, 0.3)
    damigiana(M, X - 0.27, -1.62, 0.2, 1.1)
    m = T(X - 0.3, -2.06, 0)                                            # lu capasone: la giara del vino, con le anse
    tornito("capasone", [(0.13, 0.0), (0.2, 0.15), (0.245, 0.4), (0.235, 0.6), (0.17, 0.76), (0.12, 0.81), (0.125, 0.85), (0.14, 0.87), (0.135, 0.885), (0.11, 0.885)], M["coccio_chiaro"], m, 20)
    tornito("capasone_smalto", [(0.2375, 0.6), (0.173, 0.76), (0.1235, 0.81), (0.129, 0.85)], M["salvia"], m @ T(0, 0, 0.001), 20)
    cilindro("capasone_tappo", (X - 0.3, -2.06, 0.875), 0.115, 0.03, M["rovere_scuro"], lati=14)
    for s in (-1, 1):
        tubo("ansa", [(X - 0.3, -2.06 + s * 0.2, 0.68), (X - 0.3, -2.06 + s * 0.27, 0.72), (X - 0.3, -2.06 + s * 0.24, 0.8), (X - 0.3, -2.06 + s * 0.125, 0.81)], [0.016] * 4, M["coccio_chiaro"], 7)
    y0, y1 = -2.36, 0.0
    for q, z in enumerate((1.32, 1.76)):
        box("mensola_vino", (X - 0.11, (y0 + y1) / 2, z - 0.035), (0.22, y1 - y0, 0.035), M["rovere"])
        box("mensola_filo", (X - 0.215, (y0 + y1) / 2, z + 0.05), (0.008, y1 - y0, 0.008), M["ottone"])
        for y in (y0 + 0.15, (y0 + y1) / 2, y1 - 0.15):
            sagoma("mensola", [(0, 0), (0, -0.14), (0.03, -0.13), (0.16, -0.02), (0.17, 0)], 0.03, M["rovere_scuro"], T(X, y, z - 0.035, 0, 0, math.pi))
            box("mensola_filo_piede", (X - 0.215, y, z), (0.008, 0.008, 0.05), M["ottone"])
        y, quale = y0 + 0.07, q * 2
        while y < y1 - 0.05:
            if r.random() > 0.06:
                bottiglia(M, quale % 4, X - 0.1 - r.uniform(0, 0.02), y, z, r.uniform(-0.2, 0.2) + math.pi / 2, 1.04)
            y += 0.094
            if r.random() < 0.22:
                quale += 1
    N.frigo(M, 0.56, 1, ("cola", "gazzosa", "birra", "acqua", "succo"), r)
    foglio(M, "credito", (X - 0.026, 2.25, 1.85), 0.66, "-x", bordo="rovere_scuro")
    foglio(M, "premio", (-X + 0.026, 2.3, 1.95), 0.34, "+x", bordo="rovere_scuro")
    for k in range(5):                                                  # i pomodorini appesi per l'inverno, e l'aglio
        y = -2.72 + k * 0.16 - (0.2 if k > 2 else 0) * 0
        tubo("chiodo", [(X, y, 2.26), (X - 0.07, y, 2.27)], [0.005, 0.005], M["ferro"], 5)
        treccia(M, X - 0.065, y, 2.27, (20, 24, 14, 22, 13)[k], ("pomodorino", "pomodorino", "aglio", "pomodorino", "peperoncino")[k], r, 0.048)


def cassetta(M, x, y, z, frutto, r):
    """Una cassetta di assicelle inclinata verso chi entra, piena a due strati."""
    m = T(x, y, z, math.radians(-14))
    gira(box("cassetta_fondo", (0, 0, 0), (0.46, 0.34, 0.012), M["legno_chiaro"]), m)
    for s in (-1, 1):
        for h in (0.012, 0.068):
            gira(box("cassetta_asse", (0, s * 0.168, h), (0.47, 0.01, 0.046), M["legno_chiaro"]), m)
            gira(box("cassetta_testa", (s * 0.23, 0, h), (0.01, 0.33, 0.046), M["legno_chiaro"]), m)
        for t in (-1, 1):
            gira(box("cassetta_spigolo", (s * 0.212, t * 0.15, 0.01), (0.026, 0.026, 0.125), M["legno_chiaro"]), m)
    g, schiaccia = {"arancia": (0.038, 0.97), "pomodoro": (0.034, 0.82), "limone": (0.029, 1.25), "melanzana": (0.034, 1)}[frutto]
    if frutto == "melanzana":
        for q in range(9):
            a = T(-0.17 + 0.068 * (q if q < 6 else q - 5.5), r.uniform(-0.03, 0.03), 0.045 if q < 6 else 0.1, math.pi / 2, 0, r.uniform(-0.12, 0.12) + (math.pi if q % 2 else 0))
            tornito("melanzana", [(0.006, -0.115), (0.026, -0.1), (0.037, -0.05), (0.03, 0.03), (0.016, 0.085), (0.006, 0.1)], M["melanzana"], m @ a, 8)
            tornito("melanzana_picciolo", [(0.021, 0.074), (0.013, 0.1), (0.005, 0.125)], M["foglie"], m @ a, 6)
        return
    for strato in range(2):
        riga, yy = 0, -0.15 + g + strato * g * 0.6
        while yy < 0.155 - g + 0.01:
            xx = -0.215 + g + (g if (riga + strato) % 2 else 0)
            while xx < 0.222 - g:
                c = m @ Vector((xx + r.uniform(-0.004, 0.004), yy + r.uniform(-0.004, 0.004), 0.02 + g * 0.9 + strato * g * 1.35))
                sotto = [(g * 0.75, -g * schiaccia * 0.66)] if strato else []      # di quelli sotto si vede solo il sopra
                tornito(frutto, sotto + [(g, 0), (g * 0.75, g * schiaccia * 0.66), (0.002, g * schiaccia * 0.97)], M[frutto],
                        T(*c, r.uniform(-1, 1) if frutto == "limone" else 0.2, r.uniform(-1, 1) if frutto == "limone" else 0, r.uniform(0, 3)), 8 if strato else 6)
                if frutto == "pomodoro" and strato:
                    cilindro("picciolo", (c.x, c.y, c.z + g * schiaccia * 0.9), 0.012, 0.004, M["foglie"], lati=5)
                xx += g * 2.04
            yy += g * 1.8
            riga += 1


def frutta(M, r):
    """In vetrina, a destra della porta: il banchetto a gradini con le cassette."""
    cx = 1.62
    box("frutta_banco", (cx, -Y + 0.3, 0), (1.44, 0.52, 0.44), M["rovere_scuro"])
    box("frutta_gradino", (cx, -Y + 0.68, 0), (1.44, 0.3, 0.16), M["rovere_scuro"])
    for fila, (y, z, che) in enumerate(((-Y + 0.27, 0.47, ("arancia", "pomodoro", "limone")), (-Y + 0.66, 0.19, ("melanzana", "pomodoro", "arancia")))):
        for k, f in enumerate(che):
            cassetta(M, cx - 0.48 + k * 0.48, y, z, f, r)
    for i, x in ((9, cx), (10, cx + 0.48)):                            # si leggono da dentro
        gira(box("cartellino", (0, 0, 0), (0.15, 0.008, 0.105), M["nero"]), T(x, -Y + 0.47, 0.62))
        quadro("prezzo", (x, -Y + 0.4755, 0.6725), 0.14, 0.098, M["etichette"], "+y", riq(f"prezzo{i}"))


def interno(M):
    r = random.Random(7)
    N.guscio(M, True)
    quadro("uscita_scritta", (0, -Y + 0.0565, N.VETRINA[3] + 0.18), 0.42, 0.1575, M["luce_uscita"], "+y", riq("uscita"))
    x0, x1, _, z1 = N.VETRINA
    N.quadro("strada", ((x0 + x1) / 2, -Y - 0.1, z1 / 2), x1 - x0, z1, M["strada"], "+y", (0, 0, 1, 1))
    pastiera(M, r)
    N.porta_retro(M, 1.98)
    cartello(M, "orologio", (1.98, Y - 0.03, 2.55), 0.36, "-y", 0, 0.03)
    bancone(M, r)
    appesi(M, r)
    scaffale(M, r)
    legumi(M, r)
    cantina(M, r)
    frutta(M, r)
    for k, x in enumerate((-2.2, -1.95, -1.7, -1.3, -1.05, -0.8)):       # barattoli sul davanzale: da fuori si capisce che cos'è
        vaso(M, (1, 5, 2, 0, 7, 6)[k], x, -Y - 0.01, 0.592, 0.065, 0.2, math.pi / 2, k in (1, 4))
    for ob in [o for o in bpy.data.objects if o.name.startswith(("sorgente_", "Icosphere"))]:      # gli originali degli arredi: finirebbero nel gioco
        bpy.data.objects.remove(ob, do_unlink=True)
    TB.vesti(M)


VEDUTE = (((0.45, -2.95, 1.62), (-0.35, 2.0, 1.4), 17), ((1.3, 0.75, 1.65), (-2.6, -1.9, 1.05), 17), ((-1.0, 0.7, 1.65), (2.7, -1.3, 1.05), 17), ((-0.5, -0.45, 1.6), (-0.95, 3.2, 1.5), 20))

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    _comune._materiali.clear()
    interno(tavolozza())
    print("PIANI STACCATI", _comune.stacca_piani())
    TB.collega_texture()
    LC.affina()
    bpy.data.objects["uscita"].visible_diffuse = False
    LC.cuoci(TB.LUCI, 32 if "--piccole" in args else 160, forza_luci=1.0)
    print("TRIANGOLI", N.dividi())
    esporta_prop(NOME)
    apri_stanze.apri(NOME)                                              # la porta vera la mette il gioco: World/StanzeVere.cs
    finta = os.path.join(apri_stanze.PROPS, NOME + "_porta.json")       # la porta ferma serve solo alle stanze della Gym
    if os.path.exists(finta):
        os.remove(finta)
    if "--senza-anteprima" not in args:
        LC.anteprima()
        viste = [int(a[2:]) for a in args if a.startswith("-v")]
        for k, (da, verso, lente) in enumerate(VEDUTE):
            if not viste or k + 1 in viste:
                N.scatta(f"{NOME}_{k + 1}", da, verso, lente, [], 16, 1280, 720)
