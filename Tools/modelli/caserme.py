#!/usr/bin/env python3
"""Caserme dei Carabinieri, commissariati e Vigili del Fuoco: modelli e luoghi in world.json. Senza Blender: numpy, pillow e shapely.

    python3 Tools/modelli/caserme.py [--disegni] [id ...]

Legge Tools/sorgenti/caserme.json (posti veri, piante, altezze: vedi la sua _note) e scrive
  Props/<id>.json            l'edificio: sta tutto alla quota della porta (campo 'rigido' del luogo)
  Props/<id>_terra.json      piazzale, recinto e cancello, che seguono il terreno (li aggiunge LandmarkBuilder)
  world.json                 un luogo per caserma, fra le due righe "caserme"
Con --disegni rifà anche i fogli (caserme_disegni.py). Va rilanciato se cambiano le vie attorno o il rilievo.

Gli assi del modello sono quelli del mondo (x est, z nord): 'heading' dice solo dove guarda la facciata, e 'modelYaw' lo annulla.
Le facciate sono "di tipo": piante, altezze, piani e posto sono veri, porte e finestre no (nessuna foto da terra di queste sedi).
"""
import json
import math
import os
import random
import re
import struct
import sys
import uuid
import zlib

import numpy as np
import shapely
from shapely import affinity
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import nearest_points, polylabel, unary_union

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [QUI, os.path.join(QUI, "..")]
from binario import Pezzo  # noqa: E402
import caserme_disegni as D  # noqa: E402
from proiezione import Proiezione  # noqa: E402

RES = D.RES
C, LATO = D.C, D.LATO
CAMPATA, BOX, SOGLIA = 3.3, 4.4, .30                  # m: una finestra, una rimessa, altezza dell'ingresso da terra
COLORI = {"bianco": (.98, .98, .97), "panna": (1, .95, .84), "giallo": (1, .92, .73), "ocra": (.97, .85, .67), "pietra": (.96, .90, .78), "grigio": (.86, .87, .87)}
W = json.load(open(os.path.join(RES, "world.json"), encoding="utf-8"))
PRO = Proiezione(W)
KX = 111320 * math.cos(math.radians(W["origin"]["lat"]))
PAESI = {t["id"]: t for t in W["towns"]}
STRADE = json.load(open(os.path.join(RES, "strade.json"), encoding="utf-8"))["roads"]
LARGHE = {r["id"]: r.get("width", 7) for r in W["roads"]}


# ------------------------------------------------------------------ terreno e dintorni

_b = open(os.path.join(RES, "rilievo.bytes"), "rb").read()
_nx, _nz = struct.unpack("<ii", _b[4:12])
_gx, _gz, _cella = struct.unpack("<fff", _b[12:24])
_h = np.frombuffer(_b, "<i2", _nx * _nz, 24).reshape(_nz, _nx) / 100


def quota(x, z):
    u, v = (x - _gx) / _cella, (z - _gz) / _cella
    i, j = int(u), int(v)
    a, c = u - i, v - j
    return (_h[j, i] * (1 - a) + _h[j, i + 1] * a) * (1 - c) + (_h[j + 1, i] * (1 - a) + _h[j + 1, i + 1] * a) * c


class Dintorni:
    """Vie, strade e case attorno a un punto, in metri dal centro del paese."""
    _paesi = {}

    def __init__(self, paese, x, y, raggio=130):
        t = PAESI[paese]
        self.ox, self.oz = map(float, PRO.gioco(t["lat"], t["lon"]))
        if paese not in self._paesi:
            d = json.load(open(os.path.join(RES, "towns", paese + ".json"), encoding="utf-8"))
            self._paesi[paese] = (d, (d["centerLon"] - t["lon"]) * KX, (d["centerLat"] - t["lat"]) * 110574)
        d, dx, dy = self._paesi[paese]
        qui, vie = box(x - raggio, y - raggio, x + raggio, y + raggio), []
        self.assi = []                                 # (linea, mezza carreggiata)
        for v in d["ways"]:
            p = [(v["points"][i] + dx, v["points"][i + 1] + dy) for i in range(0, len(v["points"]), 2)]
            if v["kind"] in ("footway", "path", "steps", "cycleway") or len(p) < 2 or not LineString(p).intersects(qui):
                continue
            m = v.get("marciapiede", -1)
            self.assi.append((LineString(p), v["width"] / 2))
            vie.append(LineString(p).buffer(v["width"] / 2 + (m if m >= 0 else 1.8) + .15, cap_style="flat"))
        for r in STRADE:
            p = [(r["points"][i] - self.ox, r["points"][i + 1] - self.oz) for i in range(0, len(r["points"]), 2)]
            if len(p) > 1 and LineString(p).intersects(qui):
                if r["id"] != "ferrovia":              # i binari sono un ostacolo, non una via su cui affacciarsi
                    self.assi.append((LineString(p), LARGHE.get(r["id"], 7) / 2))
                vie.append(LineString(p).buffer(LARGHE.get(r["id"], 7) / 2 + .8, cap_style="flat"))
        self.vie = unary_union(vie)
        self.asfalto = unary_union([a.buffer(m, cap_style="flat") for a, m in self.assi])
        case = []
        for b in d["buildings"]:
            p = [(b["points"][i] + dx, b["points"][i + 1] + dy) for i in range(0, len(b["points"]), 2)]
            if len(p) > 3 and qui.contains(Point(p[0])):
                case.append(Polygon(p).buffer(0))
        self.case = case

    def q(self, x, y):
        return quota(self.ox + x, self.oz + y)


def pezzi_di(g):
    return [p for p in getattr(g, "geoms", [g]) if p.geom_type == "Polygon" and not p.is_empty]


def verso(az):
    return math.sin(math.radians(az)), math.cos(math.radians(az))


def azimut(x, y):
    return math.degrees(math.atan2(x, y)) % 360


def scarto(a, b):
    return abs((a - b + 180) % 360 - 180)


def antiorario(p):
    p = [tuple(q) for q in p]
    return p if Polygon(p).exterior.is_ccw else p[::-1]


# ------------------------------------------------------------------ attrezzi

def uv(x0, y0, x1, y1, w=LATO, h=LATO, m=.6):
    """Riquadro in pixel (y dall'alto) -> basso-sinistra, alto-sinistra, alto-destra, basso-destra."""
    a, b, c, e = (x0 + m) / w, (x1 - m) / w, 1 - (y1 - m) / h, 1 - (y0 + m) / h
    return [(a, c), (a, e), (b, e), (b, c)]


def zona(nome):
    return uv(*(D.R.get(nome) or D.R_TARGA.get(nome) or D.R_INSEGNA[nome]), 1024, 512, 1.2)


class Modello:
    def __init__(self, colore, seme):
        self.p, self.r = {}, random.Random(seme)
        self.muro_, self.deco_ = "caserme_" + colore, "deco_caserme_" + colore
        self.colore, self.luci = colore, []

    def faccia(self, m, punti, uv_, su):
        self.p.setdefault(m, Pezzo()).faccia(punti, uv_, su)

    def muro(self, a, b, h0, h1, riga, campate, k, v0=0.0, v1=1.0, m=None):
        """Parete da a (sinistra, vista da fuori) a b, alta h0-h1, con 'campate' riquadri della fila 'riga' dal k-esimo in poi; v0-v1 = parte del riquadro in altezza.
        Le u e le v intere in più non cambiano il disegno: cambiano quali finestre si accendono di notte."""
        if math.dist(a, b) < .02 or h1 - h0 < .02:
            return
        su, sv = self.r.randint(0, 40), self.r.randint(0, 40)
        u0, u1 = k / 8 + su, (k + campate) / 8 + su
        y = lambda v: 1 - (riga + C - .6 - (C - 1.2) * v) / LATO + sv
        self.faccia(m or self.muro_, [(a[0], h0, a[1]), (a[0], h1, a[1]), (b[0], h1, b[1]), (b[0], h0, b[1])],
                    [(u0, y(v0)), (u0, y(v1)), (u1, y(v1)), (u1, y(v0))], (b[1] - a[1], 0, a[0] - b[0]))

    def cassa(self, o, t, u0, u1, d0, d1, y0, y1, z, m="deco_caserme_pezzi", davanti=None, sotto=True, dietro=False):
        """Scatola nel sistema di una parete: o = punto sul muro, t = verso destra (vista da fuori), u lungo il muro, d in fuori."""
        n = (t[1], -t[0])
        P = lambda u, y, d: (o[0] + t[0] * u + n[0] * d, y, o[1] + t[1] * u + n[1] * d)
        q = z if isinstance(z, list) else zona(z)
        self.faccia(m, [P(u0, y0, d1), P(u0, y1, d1), P(u1, y1, d1), P(u1, y0, d1)], davanti or q, (n[0], 0, n[1]))
        self.faccia(m, [P(u0, y0, d0), P(u0, y1, d0), P(u0, y1, d1), P(u0, y0, d1)], q, (-t[0], 0, -t[1]))
        self.faccia(m, [P(u1, y0, d1), P(u1, y1, d1), P(u1, y1, d0), P(u1, y0, d0)], q, (t[0], 0, t[1]))
        self.faccia(m, [P(u0, y1, d1), P(u0, y1, d0), P(u1, y1, d0), P(u1, y1, d1)], q, (0, 1, 0))
        if sotto:
            self.faccia(m, [P(u0, y0, d1), P(u0, y0, d0), P(u1, y0, d0), P(u1, y0, d1)], q, (0, -1, 0))
        if dietro:
            self.faccia(m, [P(u1, y0, d0), P(u1, y1, d0), P(u0, y1, d0), P(u0, y0, d0)], q, (-n[0], 0, -n[1]))

    def trave(self, a, b, r, z, m="deco_caserme_pezzi", lati=4):
        a, b = np.array(a, float), np.array(b, float)
        d = (b - a) / np.linalg.norm(b - a)
        e = np.cross(d, (0, 1, 0) if abs(d[1]) < .9 else (1, 0, 0))
        e /= np.linalg.norm(e)
        f = np.cross(d, e)
        g = [e * math.cos(k * 2 * math.pi / lati + .785) * r + f * math.sin(k * 2 * math.pi / lati + .785) * r for k in range(lati)]
        for k in range(lati):
            p, q = g[k], g[(k + 1) % lati]
            self.faccia(m, [a + p, b + p, b + q, a + q], zona(z), p + q)

    def due(self, m, punti, uv_):
        n = np.cross(np.subtract(punti[1], punti[0]), np.subtract(punti[2], punti[0]))
        self.faccia(m, punti, uv_, n)
        self.faccia(m, punti, uv_, -n)

    def piano(self, g, y, m, passo, su=1, z=None):
        """Un poligono steso in piano; il disegno si ripete ogni 'passo' metri (z = riquadro del foglio dei pezzi, senza ripetizione)."""
        for p in pezzi_di(g):
            x0, y0, x1, y1 = p.bounds
            for t in shapely.constrained_delaunay_triangles(p).geoms:
                q = list(t.exterior.coords)[:3]
                if t.area < .004:
                    continue
                if z:
                    a, b = zona(z)[0], zona(z)[2]
                    w = [(a[0] + (b[0] - a[0]) * (u - x0) / (x1 - x0), a[1] + (b[1] - a[1]) * (v - y0) / (y1 - y0)) for u, v in q]
                else:
                    w = [(u / passo, v / passo) for u, v in q]
                self.faccia(m, [(u, y, v) for u, v in q], w, (0, su, 0))

    def scrivi(self, nome):
        """Un file della libreria (Props/<nome>.json)."""
        mats, parti, tot = [], [], 0
        for m, p in self.p.items():
            n = m.replace("deco_", "")
            if n == "caserme_pezzi":
                w = {"name": m, "color": [1, 1, 1], "tex": "props/caserme_pezzi", "luci": "props/caserme_pezzi_luci", "celle": [8, 6], "accese": 1}
            elif n == "caserme_ferri":
                w = {"name": m, "color": [1, 1, 1], "tex": "props/caserme_ferri", "cutout": True}
            elif n == "caserme_ringhiera":
                w = {"name": m, "color": [1, 1, 1], "tex": "cancellata", "cutout": True}
            elif n == "caserme_piazzale":
                w = {"name": m, "color": [.82, .82, .82], "tex": "asfalto_nuovo"}
            else:
                w = {"name": m, "color": list(COLORI[n[8:]]), "tex": "props/caserme", "luci": "props/caserme_luci", "celle": [8, 8], "accese": .4}
            parti.append({"m": len(mats), "v": [round(float(c), 3) for c in np.array(p.v).ravel()], "n": [round(float(c), 2) for c in np.array(p.n).ravel()],
                          "uv": [round(float(c), 4) for c in np.array(p.uv).ravel()], "t": p.t})
            mats.append(w)
            tot += len(p.t) // 3
        d = {"materials": mats, "parts": parti}
        if self.luci:
            d["luci"] = [round(v, 2) for v in self.luci]
        f = os.path.join(RES, "Props", nome + ".json")
        json.dump(d, open(f, "w"), separators=(",", ":"))
        if not os.path.exists(f + ".meta"):
            open(f + ".meta", "w").write("fileFormatVersion: 2\nguid: " + uuid.uuid4().hex + "\nTextScriptImporter:\n  externalObjects: {}\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n")
        return tot, os.path.getsize(f) // 1024


# ------------------------------------------------------------------ l'edificio

def tratti(a, b, ostacoli):
    """Divide il lato a-b dove comincia o finisce un muro vicino: [(da, a, altezza coperta)], in parti del lato."""
    L = math.dist(a, b)
    t, n = ((b[0] - a[0]) / L, (b[1] - a[1]) / L), ((b[1] - a[1]) / L, (a[0] - b[0]) / L)
    riga = LineString([(a[0] + n[0] * .35, a[1] + n[1] * .35), (b[0] + n[0] * .35, b[1] + n[1] * .35)])
    tagli, visti = {0.0, 1.0}, []
    for g, h in ostacoli:
        for s in getattr(riga.intersection(g), "geoms", [riga.intersection(g)]):
            if s.length > .3:
                u = sorted(riga.project(Point(c)) / L for c in (s.coords[0], s.coords[-1]))
                visti.append((u[0], u[1], h))
                tagli |= {0.0 if u[0] * L < .4 else u[0], 1.0 if (1 - u[1]) * L < .4 else u[1]}
    s = sorted(tagli)
    return [(p, q, max([h for u, v, h in visti if u - .01 < (p + q) / 2 < v + .01], default=0)) for p, q in zip(s, s[1:]) if (q - p) * L > .05]


def edificio(l, m, corpi, dint, porta, base):
    """Tutti i volumi, in metri dal punto del luogo. corpi: [(anello antiorario, dati)]."""
    r = m.r
    o0 = (0, 0)
    vicini = [(g.buffer(-.05), 99) for g in dint]
    alti = l["corpo"] != "vf" and r.random() < .6
    fila = D.PERSIANE if alti else D.TAPPARELLE
    for i, (p, c) in enumerate(corpi):
        h, tipo = c["h"], c.get("tipo", "")
        altri = [(Polygon(q).buffer(-.05), e["h"] + .55) for j, (q, e) in enumerate(corpi) if j != i]
        garage = tipo == "garage"
        rim = min(5.0, h - .35)
        piani = c["piani"] if not garage else 1 + int(h - rim > 2.7)
        H = [0] + [h * (f + 1) / piani for f in range(piani)] if not garage else [0, rim, h][: 2 + (h - rim > .05)]
        for a, b in zip(p, p[1:] + p[:1]):
            L = math.dist(a, b)
            if L < .05:
                continue
            t, n = ((b[0] - a[0]) / L, (b[1] - a[1]) / L), ((b[1] - a[1]) / L, (a[0] - b[0]) / L)
            P = lambda u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
            az = azimut(*n)
            m.muro(a, b, base, 0, D.CIECO, L / CAMPATA, r.random() * 8, 0, min(1, -base / 3.4))
            box_qui = garage and L > 4 and scarto(az, c["aperto"]) < 20
            k0 = r.randint(0, 7)
            for u0, u1, coperto in tratti(a, b, altri + vicini):
                l_ = (u1 - u0) * L
                cieco = coperto > h or l_ < (1.5 if tipo != "nastro" else .9)
                libero = 0 < coperto <= h
                # il portone sta in questo tratto?
                qui = porta["corpo"] == i and porta["a"] == a and u0 <= porta["u"] <= u1
                passo = BOX if box_qui else 5.2 if tipo == "torre" else CAMPATA
                nb = max(1, round(l_ / passo))
                sp = l_ / nb
                kp = min(nb - 1, int((porta["u"] - u0) / (u1 - u0) * nb)) if qui else -1
                if qui:
                    porta["u"] = u0 + (kp + .5) * sp / L
                for f in range(len(H) - 1):
                    y0, y1 = H[f], H[f + 1]
                    if libero:
                        if y1 <= coperto:
                            continue
                        if y0 < coperto:                # sopra il tetto della parte bassa: solo muro
                            m.muro(P(u0), P(u1), coperto - .5, y1, D.CIECO, l_ / CAMPATA, r.random() * 8, 1 - (y1 - coperto + .5) / (y1 - y0) if y1 - y0 > .6 else 0, 1)
                            continue
                    if tipo == "torre":
                        riga = D.TORRE if L > 3 and scarto(az, l["fronte"]) < 100 else D.CIECO
                        m.muro(P(u0), P(u1), y0, y1, riga, 1, k0)
                        continue
                    if garage and f == 0 and box_qui and not cieco:
                        g0 = kp if qui else nb          # l'ingresso prende il posto di una rimessa
                        for x0, x1 in ((0, g0), (g0 + 1, nb)):
                            if x1 > x0:
                                m.muro(P(u0 + x0 * sp / L), P(u0 + x1 * sp / L), y0, y1, D.GARAGE, x1 - x0, x0 % 8)
                        if qui:
                            m.muro(P(u0 + kp * sp / L), P(u0 + (kp + 1) * sp / L), y0, y1, D.ZOCCOLO, 1.3, k0)
                        for x in range(nb + 1):         # pilastri fra una rimessa e l'altra, e la trave sopra
                            m.cassa(P(u0 + x * sp / L), t, -.18 if x else 0, .18 if x < nb else 0, 0, .22, base, y1, "cemento", sotto=False)
                        m.cassa(P(u0), t, 0, l_, 0, .30, y1 - .30, y1 + .02, "cemento")
                        continue
                    bassa = y1 - y0 < 2.5
                    riga = (D.ZOCCOLO if f == 0 else D.CIECO) if cieco or bassa else D.NASTRO if tipo == "nastro" and f else D.GRATE if f == 0 else fila
                    v1 = 1 if not bassa else min(1, (y1 - y0) / 3.4)
                    if riga in (D.ZOCCOLO, D.CIECO):
                        m.muro(P(u0), P(u1), y0, y1, riga, l_ / CAMPATA, r.random() * 8, 1 - v1 if f else 0, 1 if f else v1)
                        continue
                    if qui and f < 2:                   # attorno all'ingresso, e sotto l'insegna e le bandiere, muro liscio
                        for x0, x1 in ((0, kp), (kp + 1, nb)):
                            if x1 > x0:
                                m.muro(P(u0 + x0 * sp / L), P(u0 + x1 * sp / L), y0, y1, riga, x1 - x0, k0 + f + x0)
                        m.muro(P(u0 + kp * sp / L), P(u0 + (kp + 1) * sp / L), y0, y1, D.CIECO if f else D.ZOCCOLO, 1, k0)
                    else:
                        m.muro(P(u0), P(u1), y0, y1, riga, nb, k0 + f)
                    e = y1 - y0
                    if riga == D.NASTRO:                # le fasce sporgono dal filo dei vetri
                        m.cassa(P(u0), t, 0, l_, 0, .16, y0 + e * .10, y0 + e * .235, "cemento")
                        m.cassa(P(u0), t, 0, l_, 0, .22, y0 + e * .735, y0 + e * .80, "cemento")
                        continue
                    for x in range(nb):
                        if qui and f < 2 and x == kp:
                            continue
                        w = {D.PERSIANE: 62, D.TAPPARELLE: 68, D.GRATE: 62}[riga] / C * sp / 2
                        y = y0 + e * {D.PERSIANE: 31, D.TAPPARELLE: 31, D.GRATE: 39}[riga] / C
                        o = P(u0 + (x + .5) * sp / L)
                        m.cassa(o, t, -w, w, 0, .11, y, y + .07, "marmo", sotto=False)
                        if riga == D.GRATE and scarto(az, l["fronte"]) < 100:   # inferriata staccata dal muro
                            w, ya, yb = 25 / C * sp, y0 + e * 42 / C, y0 + e * 97 / C
                            q = lambda u, yy: (o[0] + t[0] * u + n[0] * .10, yy, o[1] + t[1] * u + n[1] * .10)
                            m.faccia("deco_caserme_ferri", [q(-w, ya), q(-w, yb), q(w, yb), q(w, ya)], [(0, 0), (0, 1), (.48, 1), (.48, 0)], (n[0], 0, n[1]))
                if not cieco and tipo in ("", "nastro") and L > 2.5 and not libero:
                    for f in range(1, len(H) - 1):      # marcapiano
                        if tipo == "":
                            m.cassa(P(u0), t, 0, l_, 0, .07, H[f] - .10, H[f] + .08, "marmo", sotto=False)
                    if l_ > 6:                          # pluviale vicino allo spigolo
                        q = P(u0 + .35 / L)
                        q = (q[0] + n[0] * .07, q[1] + n[1] * .07)
                        m.trave((q[0], base * .3, q[1]), (q[0], h, q[1]), .06, "sotto", lati=3)
                    if scarto(az, l["fronte"]) > 100 and tipo == "":    # motori dei condizionatori, dietro
                        for f in range(1 if piani > 1 else 0, piani):
                            if r.random() < .75:
                                q = P(u0 + (r.randint(0, nb - 1) + .02) * sp / L)
                                m.cassa(q, t, 0, .85, .06, .38, H[f] + .35 + (1.9 if f == 0 else 0), H[f] + .95 + (1.9 if f == 0 else 0), "chiaro", davanti=zona("clima"))
        tetto(m, p, h, altri, tipo)
    ingresso(l, m, porta, corpi)
    copertura(l, m, corpi, porta)


def tetto(m, p, h, altri, tipo):
    """Solaio, parapetto alto mezzo metro e copertina di pietra che sporge."""
    m.piano(Polygon(p), h - .02, "caserme_pezzi", 0, z="tetto")
    q = []
    for i, b in enumerate(p):                           # gli spigoli spostati in fuori: servono a chiudere la copertina ad angolo
        a, c = p[i - 1], p[(i + 1) % len(p)]
        n1, n2 = [np.array(((y[1] - x[1]), (x[0] - y[0]))) / max(1e-6, math.dist(x, y)) for x, y in ((a, b), (b, c))]
        s = n1 + n2
        q.append(s / max(.5, float(s @ s) / 2) if float(s @ s) > .2 else n1)
    Q = lambda i, d: (p[i][0] + q[i][0] * d, p[i][1] + q[i][1] * d)
    f, top = .10, h + (.55 if tipo != "torre" else .9)
    for i in range(len(p)):
        j = (i + 1) % len(p)
        L = math.dist(p[i], p[j])
        if L < .05:
            continue
        if any(alto > h + .6 and g.buffer(.25).contains(Point((p[i][0] + p[j][0]) / 2, (p[i][1] + p[j][1]) / 2)) for g, alto in altri):
            continue                                    # contro un corpo più alto il parapetto non serve
        su = (p[j][1] - p[i][1], 0, p[i][0] - p[j][0])
        A, B = Q(i, 0), Q(j, 0)
        m.muro(A, B, h, top - .12, D.CIECO, L / CAMPATA, i * 1.7, .1, .28)
        A2, B2 = Q(i, -.24), Q(j, -.24)
        m.muro(B2, A2, h - .02, top - .12, D.CIECO, L / CAMPATA, i * 1.3, .1, .28)
        A3, B3, A4, B4 = Q(i, f), Q(j, f), Q(i, -.30), Q(j, -.30)
        z = zona("marmo")
        m.faccia("deco_caserme_pezzi", [(A3[0], top - .12, A3[1]), (A3[0], top, A3[1]), (B3[0], top, B3[1]), (B3[0], top - .12, B3[1])], z, su)
        m.faccia("caserme_pezzi", [(A3[0], top, A3[1]), (A4[0], top, A4[1]), (B4[0], top, B4[1]), (B3[0], top, B3[1])], z, (0, 1, 0))
        m.faccia("deco_caserme_pezzi", [(A3[0], top - .12, A3[1]), (A[0], top - .12, A[1]), (B[0], top - .12, B[1]), (B3[0], top - .12, B3[1])], zona("sotto"), (0, -1, 0))


def ingresso(l, m, porta, corpi):
    """Gradini, portale, pensilina, insegna luminosa, targa, bandiere, telecamera."""
    a, b = porta["a"], porta["b"]
    L = math.dist(a, b)
    t, n = ((b[0] - a[0]) / L, (b[1] - a[1]) / L), ((b[1] - a[1]) / L, (a[0] - b[0]) / L)
    o = (a[0] + t[0] * porta["u"] * L, a[1] + t[1] * porta["u"] * L)
    c = corpi[porta["corpo"]][1]
    h, piani = c["h"], max(1, c["piani"])
    P = lambda u, y, d: (o[0] + t[0] * u + n[0] * d, y, o[1] + t[1] * u + n[1] * d)
    stretta = min(porta["u"], 1 - porta["u"]) * L
    e = min(1.0, max(.62, (stretta - .15) / 1.75))      # su una facciata stretta tutto il portale si stringe
    g = l["_gradini"]                                   # dove la via passa a filo del muro i gradini non escono sulla carreggiata
    m.cassa(o, t, -1.75 * e, 1.75 * e, 0, g, -.6, SOGLIA / 2, "marmo", "caserme_pezzi", sotto=False)
    m.cassa(o, t, -1.5 * e, 1.5 * e, 0, g * .72, SOGLIA / 2 - .02, SOGLIA, "marmo", "caserme_pezzi", sotto=False)
    luce = min(2.45, h - .80)                           # sotto un tetto basso il portale si abbassa
    m.faccia("caserme_pezzi", [P(-1.02 * e, SOGLIA, .04), P(-1.02 * e, SOGLIA + luce, .04), P(1.02 * e, SOGLIA + luce, .04), P(1.02 * e, SOGLIA, .04)], zona("porta"), (n[0], 0, n[1]))
    pietra = "marmo" if l["corpo"] != "vf" else "cemento"
    for s in (-1, 1):
        m.cassa(o, t, min(s * 1.02 * e, s * 1.42 * e), max(s * 1.02 * e, s * 1.42 * e), 0, .24, SOGLIA - .3, SOGLIA + luce + .05, pietra, "caserme_pezzi", sotto=False)
    y = SOGLIA + luce
    m.cassa(o, t, -1.42 * e, 1.42 * e, 0, .24, y, y + .16, pietra)
    m.cassa(o, t, -1.95 * e, 1.95 * e, 0, 1.30, y + .16, y + .32, "scuro", "caserme_pezzi")
    m.cassa(o, t, -.22, .22, .5, .72, y + .10, y + .16, "lampada")
    garage = c.get("tipo") == "garage"
    larga = min(L - .3, 5.0 if not garage else 6.4)
    if garage:                                          # in mezzo alla facciata, sopra le rimesse
        yi = max(min(5.0, h - .35) + .12, h - .42)
        ui = (.5 - porta["u"]) * L
    else:
        yi = y + .52
        ui = max(-(porta["u"] * L) + larga / 2 + .15, min((1 - porta["u"]) * L - larga / 2 - .15, 0))
    alta = larga * 84 / 512
    m.cassa(o, t, ui - larga / 2, ui + larga / 2, .10, .30, yi, yi + alta, "scuro", davanti=zona(l["insegna"]))
    for s in (-1, 1):
        m.cassa(o, t, ui + s * larga * .36 - .05, ui + s * larga * .36 + .05, 0, .12, yi + .1, yi + .2, "scuro")
    m.cassa(o, t, 1.62 * e, 1.62 * e + .74, 0, .05, 1.45, 1.94, "marmo", davanti=zona(l["targa"]))
    m.cassa(o, t, -1.62 * e - .26, -1.62 * e, 0, .08, 1.35, 1.72, "scuro")                                   # il citofono
    if h > 14:                                          # i palazzi alti la ripetono grande in cima
        g = min(L - 1, 10.5)
        um = (.5 - porta["u"]) * L
        m.cassa(o, t, um - g / 2, um + g / 2, .22, .55, h - .30, h - .30 + g * 84 / 512, "scuro", davanti=zona(l["insegna"]), dietro=True)
    # due aste inclinate ai lati dell'insegna (o sul bordo del tetto, se ai lati non c'è posto): Italia, Europa; il drappo pende morbido
    lati_ = not garage and -porta["u"] * L + 1.3 < ui - larga / 2 and ui + larga / 2 < (1 - porta["u"]) * L - 1.3
    tetto_ = not lati_ and not garage
    ya = h - .1 if tetto_ else min(h - .1, y + 1.1 if lati_ else y + .55)
    for s, band in ((-1, "italia"), (1, "europa")):
        ub = (ui + s * (larga / 2 + .3)) if lati_ else s * .42 * e
        base_, cima = np.array(P(ub, ya, .02)), np.array(P(ub + s * .5 * e, ya + 1.45, 1.35))
        if tetto_:
            cima = np.array(P(ub + s * .9, ya + 2.2, .45))
        m.trave(base_, cima, .025, "chiaro", lati=3)
        d = (cima - base_) / np.linalg.norm(cima - base_)
        q0, q1 = base_ + d * (1.25 if tetto_ else .85), base_ + d * (2.35 if tetto_ else 1.95)
        x0, y0, x1, y1 = D.R[band]
        volo = []
        for k in range(5):
            f = k / 4
            giu = np.array((t[0] * s * .10 * f + n[0] * .16 * math.sin(f * 5 + s), -1.30 * f, t[1] * s * .10 * f + n[1] * .16 * math.sin(f * 5 + s)))
            volo.append((q0 + giu, q1 + giu * np.array((1, .94, 1)) - (q1 - q0) * .22 * f, (x0 + 1 + (x1 - x0 - 2) * f) / 1024))
        for (a0, a1, u0), (b0, b1, u1) in zip(volo, volo[1:]):
            m.due("deco_caserme_pezzi", [a0, a1, b1, b0], [(u0, 1 - (y1 - 1) / 512), (u0, 1 - (y0 + 1) / 512), (u1, 1 - (y0 + 1) / 512), (u1, 1 - (y1 - 1) / 512)])
    for s in (-1, 1):                                   # telecamere
        if stretta > 3.2:
            q = P(s * 2.9, SOGLIA + 2.9, 0)
            m.trave(q, P(s * 2.9, SOGLIA + 2.9, .30), .025, "chiaro", lati=3)
            m.trave(P(s * 2.9, SOGLIA + 2.84, .18), P(s * 3.02, SOGLIA + 2.74, .56), .065, "bianco")
    m.luci += [round(v, 2) for v in P(0, y - .1, 1.1)]


def copertura(l, m, corpi, porta):
    """Vano scala, traliccio della radio con le antenne, macchine e cisterne sul tetto; torretta di Ugento; castello di manovra."""
    r = m.r
    a, b = porta["a"], porta["b"]
    L = math.dist(a, b)
    t = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
    n = (t[1], -t[0])
    if l.get("torretta"):
        x, y, ra, su = l["torretta"]
        x, y = x + l["_dx"], y + l["_dy"]
        h, N = corpi[0][1]["h"], 12
        g = [(x + ra * math.cos(k * 2 * math.pi / N), y + ra * math.sin(k * 2 * math.pi / N)) for k in range(N)]
        for k in range(N):
            m.muro(g[k], g[(k + 1) % N], h, h + su, D.TAPPARELLE if k % 2 else D.CIECO, .55, k + .22 if k % 2 else k)
        tetto(m, g, h + su, [], "")
    grandi = sorted((c for c in corpi if c[1].get("tipo") != "torre"), key=lambda c: -Polygon(c[0]).area * (1 if c[1]["h"] > 4.3 or len(corpi) == 1 else .1))
    p, c = grandi[0]
    dentro = Polygon(p).buffer(-1.2)
    if dentro.is_empty:
        return
    dentro = max(pezzi_di(dentro), key=lambda g: g.area)
    h = c["h"]
    u, v = polylabel(dentro, .3).coords[0]
    if l.get("torretta"):
        u, v = u + 4.5, v - 3
    R = lambda cu, cv, w, d: affinity.rotate(box(cu - w / 2, cv - d / 2, cu + w / 2, cv + d / 2), math.degrees(math.atan2(t[1], t[0])), origin=(cu, cv))
    presi = []
    if c.get("tipo") != "garage" and dentro.contains(R(u, v, 3.4, 2.8)):
        g = antiorario(list(R(u, v, 3.4, 2.8).exterior.coords)[:-1])
        for x, y in zip(g, g[1:] + g[:1]):
            m.muro(x, y, h - .02, h + 2.5, D.CIECO, 1, r.random() * 8, .1, .9)
        m.piano(Polygon(g).buffer(.15, join_style="mitre"), h + 2.62, "caserme_pezzi", 0, z="cemento")
        G = antiorario(list(Polygon(g).buffer(.15, join_style="mitre").exterior.coords)[:-1])
        for x, y in zip(G, G[1:] + G[:1]):
            m.faccia("deco_caserme_pezzi", [(x[0], h + 2.48, x[1]), (x[0], h + 2.62, x[1]), (y[0], h + 2.62, y[1]), (y[0], h + 2.48, y[1])], zona("cemento"), (y[1] - x[1], 0, x[0] - y[0]))
        o = (u + n[0] * 1.4, v + n[1] * 1.4)
        m.cassa(o, t, -.45, .45, 0, .04, h, h + 2.05, "scuro", davanti=zona("portoncino"))
        presi.append(R(u, v, 4.6, 4.6))
        alto = h + 2.62
        piede = (u - t[0] * .9, v - t[1] * .9)
    else:
        alto, piede = h, (u, v)
        presi.append(R(u, v, 1.6, 1.6))
    if l.get("antenna"):                                # traliccio a tre facce, bianco e rosso, con le aste in cima
        A, lato = l["antenna"], .42
        g = [(piede[0] + lato * .577 * math.cos(k * 2.0944 + .5), piede[1] + lato * .577 * math.sin(k * 2.0944 + .5)) for k in range(3)]
        for k in range(3):
            x, y = g[k], g[(k + 1) % 3]
            m.due("deco_caserme_ferri", [(x[0], alto, x[1]), (x[0], alto + A, x[1]), (y[0], alto + A, y[1]), (y[0], alto, y[1])], [(.5, 0), (.5, A / 1.7), (1, A / 1.7), (1, 0)])
        m.trave((piede[0], alto + A - .5, piede[1]), (piede[0], alto + A + 2.6, piede[1]), .035, "bianco", lati=3)
        for k, (q, s) in enumerate(((.62, 1.0), (.80, -1.0), (.93, 1.0))):
            y = alto + A * q
            fuori = (piede[0] + t[0] * .75 * s, piede[1] + t[1] * .75 * s)
            m.trave((piede[0], y, piede[1]), (fuori[0], y, fuori[1]), .025, "scuro", lati=3)
            m.trave((fuori[0], y - .3, fuori[1]), (fuori[0], y + 1.3, fuori[1]), .025, "chiaro", lati=3)
    for k in range(9):                                  # macchine e cisterne, dove c'è posto
        x0, y0, x1, y1 = dentro.bounds
        q = R(r.uniform(x0, x1), r.uniform(y0, y1), 1.7, 1.2)
        if not dentro.contains(q) or any(q.distance(z) < .6 for z in presi) or len(presi) > 4:
            continue
        presi.append(q)
        g, cis = antiorario(list(q.exterior.coords)[:-1]), len(presi) == 2
        for x, y in zip(g, g[1:] + g[:1]):
            m.faccia("deco_caserme_pezzi", [(x[0], h, x[1]), (x[0], h + 1.15, x[1]), (y[0], h + 1.15, y[1]), (y[0], h, y[1])], zona("cisterna" if cis else "clima"), (y[1] - x[1], 0, x[0] - y[0]))
        m.piano(q, h + 1.15, "deco_caserme_pezzi", 0, z="chiaro")
    for p, c in corpi:                                  # il castello di manovra: solai che sporgono e il numero in alto
        if c.get("tipo") != "torre":
            continue
        for f in range(1, c["piani"]):
            y = c["h"] * f / c["piani"]
            for x, z in zip(p, p[1:] + p[:1]):
                q = math.dist(x, z)
                m.cassa(x, ((z[0] - x[0]) / q, (z[1] - x[1]) / q), -.18, q + .18, 0, .18, y - .10, y + .10, "cemento")
        for x, z in zip(p, p[1:] + p[:1]):
            q = math.dist(x, z)
            m.cassa(x, ((z[0] - x[0]) / q, (z[1] - x[1]) / q), q / 2 - 1.4, q / 2 + 1.4, 0, .10, c["h"] - 1.7, c["h"] - .3, "rosso", davanti=zona("115"))


# ------------------------------------------------------------------ il piazzale

def lungo_strada(l, dint):
    """Il lotto accanto a una strada fra i paesi: sposta e gira le piante. Rende la funzione che porta un punto vero in quello di gioco."""
    q = Point(l["accanto"])
    asse, mezza = min(dint.assi, key=lambda a: a[0].distance(q))
    s = asse.project(q)
    a, b = asse.interpolate(max(0, s - 6)), asse.interpolate(min(asse.length, s + 6))
    t = np.array((b.x - a.x, b.y - a.y)) / math.dist((a.x, a.y), (b.x, b.y))
    n = np.array((t[1], -t[0]))
    if n @ np.array(verso(l["lato"])) < 0:
        n = -n
    giro = -(azimut(*-n) - l["fronte"])                 # in senso antiorario, per shapely
    o = asse.interpolate(s)
    U = unary_union([affinity.rotate(Polygon(c["pianta"]), giro, origin=(0, 0)) for c in l["corpi"]])
    p = np.array(U.exterior.coords if U.geom_type == "Polygon" else [c for g in U.geoms for c in g.exterior.coords])
    d, u = p @ n, p @ t
    sposta = np.array((o.x, o.y)) + n * (mezza + l["arretra"] - d.min()) - t * (u.min() + u.max()) / 2
    l["fronte"] = azimut(*-n)
    return lambda g: affinity.translate(affinity.rotate(g, giro, origin=(0, 0)), *sposta)


def piazzale(l, U, dint, porta_o, fuori):
    """Il cortile: un rettangolo attorno all'edificio, tagliato sul filo delle vie, col cancello davanti all'ingresso."""
    fx, fy = fuori
    t, n = np.array((fy, -fx)), np.array((fx, fy))      # t verso destra guardando in fuori
    p = np.array([c for g in pezzi_di(U) for c in g.exterior.coords])
    lati, dietro = l["cortile"]
    u0, u1, d0, d1 = (p @ t).min() - lati, (p @ t).max() + lati, (p @ n).min() - dietro, (p @ n).max()
    raggio = LineString([porta_o, (porta_o[0] + fx * 90, porta_o[1] + fy * 90)]).intersection(dint.asfalto)
    lontano = Point(porta_o).distance(raggio) + float(np.array(porta_o) @ n) if not raggio.is_empty else d1 + 12
    Q = lambda u, d: tuple(t * u + n * d)
    Y = Polygon([Q(u0, d0), Q(u1, d0), Q(u1, lontano + 1), Q(u0, lontano + 1)]).difference(dint.vie.buffer(.05))
    Y = max(pezzi_di(Y), key=lambda g: g.intersection(U).area)
    Y = Y.buffer(-1.5, join_style="mitre").buffer(1.5, join_style="mitre").simplify(.35)
    return max(pezzi_di(Y), key=lambda g: g.intersection(U).area), t, n


def recinto(l, m, Y, U, dint, porta_o, n, t, O):
    """Muretto con la ringhiera, pilastri, cancello scorrevole aperto, sbarra alzata, targa e insegna sul muro, lampioni."""
    largo = 8.0 if l["corpo"] == "vf" else 5.4
    r = LineString([porta_o, tuple(np.array(porta_o) + n * 90)]).intersection(Y.exterior)
    g = max(getattr(r, "geoms", [r]), key=lambda q: Point(porta_o).distance(q)) if not r.is_empty else nearest_points(Y.exterior, dint.asfalto)[0]
    g = Point(g.coords[0])
    s = Y.exterior.project(g)
    k0, k1 = Y.exterior.interpolate(s - 2), Y.exterior.interpolate(s + 2)
    d = np.array((k1.x - k0.x, k1.y - k0.y))
    d /= np.linalg.norm(d)                              # lungo il muro, col cortile a sinistra: fuori sta a destra
    if Y.contains(Point(g.x + d[1] * .5, g.y - d[0] * .5)):       # shapely non promette un verso: se gira in orario, sbarra e scritte finirebbero dentro
        d = -d
        print(f"  {l['id']}: contorno in orario, girato")
    e = np.array((d[1], -d[0]))
    G = lambda u, v: tuple(np.array((g.x, g.y)) + d * u + e * v)
    linee = Y.exterior.difference(Polygon([G(-largo / 2, -2), G(largo / 2, -2), G(largo / 2, 2), G(-largo / 2, 2)])).difference(U.buffer(.4))
    for q in getattr(linee, "geoms", [linee]):
        c = list(q.coords)
        for a, b in zip(c, c[1:]):
            L = math.dist(a, b)
            if L < .5:
                continue
            tt = ((b[0] - a[0]) / L, (b[1] - a[1]) / L)
            nn = (tt[1], -tt[0])
            A, B = [(x[0] + nn[0] * .12 - O[0], x[1] + nn[1] * .12 - O[1]) for x in (a, b)]
            A2, B2 = [(x[0] - nn[0] * .12 - O[0], x[1] - nn[1] * .12 - O[1]) for x in (a, b)]
            m.muro(A, B, -.4, .85, D.CIECO, L / CAMPATA, m.r.random() * 8, .05, .40)
            m.muro(B2, A2, -.4, .85, D.CIECO, L / CAMPATA, m.r.random() * 8, .05, .40)
            o = (a[0] - O[0], a[1] - O[1])
            m.cassa(o, tt, 0, L, -.17, .17, .85, .93, "marmo", "caserme_pezzi")
            k = max(1, round(L / 1.6))
            P = lambda u, y: (o[0] + tt[0] * u, y, o[1] + tt[1] * u)
            m.due("caserme_ringhiera", [P(0, .93), P(0, 2.25), P(L, 2.25), P(L, .93)], [(0, 0), (0, 1), (k, 1), (k, 0)])
            x = L / max(1, round(L / 7))
            for j in range(round(L / x) + 1):
                m.cassa(o, tt, j * x - .2, j * x + .2, -.2, .2, -.4, 2.42, "cemento", "caserme_pezzi", dietro=True)
    g0 = G(0, 0)
    g0 = (g0[0] - O[0], g0[1] - O[1])
    for s_ in (-1, 1):
        x = s_ * (largo / 2 + .15)
        m.cassa(g0, tuple(d), x - .28, x + .28, -.28, .28, -.4, 2.7, "marmo", "caserme_pezzi", dietro=True)
    fine = largo * 1.42                                  # l'anta si ferma prima dell'angolo del recinto
    while fine > largo and not Y.buffer(.05).contains(Point(G(fine + .2, -.42))):
        fine -= .1
    a, b = [(g0[0] + d[0] * u - e[0] * .42, g0[1] + d[1] * u - e[1] * .42) for u in (largo / 2 - .5, fine)]
    m.due("caserme_ringhiera", [(a[0], .08, a[1]), (a[0], 2.2, a[1]), (b[0], 2.2, b[1]), (b[0], .08, b[1])], [(0, 0), (0, 1), (4, 1), (4, 0)])
    x = (g0[0] - d[0] * (largo / 2 - .3) - e[0] * 1.6, g0[1] - d[1] * (largo / 2 - .3) - e[1] * 1.6)           # la sbarra, alzata
    m.cassa(x, tuple(d), -.17, .17, -.17, .17, 0, 1.05, "giallo", "caserme_pezzi", dietro=True)
    m.trave((x[0], .95, x[1]), (x[0] + d[0] * 1.0, .95 + 3.6, x[1] + d[1] * 1.0), .05, "sbarra", "deco_caserme_pezzi")
    lato = -1 if largo > 6 else 1
    m.cassa((g0[0] + e[0] * .28, g0[1] + e[1] * .28), tuple(d), -(largo / 2 + .15) - .26, -(largo / 2 + .15) + .26, 0, .04, 1.45, 1.80, "marmo", davanti=zona(l["targa"]))
    c = -(largo / 2 + .5 + 1.9)
    if Y.exterior.distance(Point(G(c - 1.7, 0))) < .3 and Y.exterior.distance(Point(G(c + 1.7, 0))) < .3:
        m.cassa((g0[0], g0[1]), tuple(d), c - 1.6, c + 1.6, .17, .30, 1.18, 1.70, "scuro", davanti=zona(l["insegna"]))
    return g, d, e, largo


def parcheggi(l, m, Y, U, g, porta_o, n, t, O, e, largo):
    """Le strisce dei posti riservati e i mezzi di servizio: (numero, x, y, gradi)."""
    grandi = [k for k in l["mezzi"] if k == 573]
    piccoli = [k for k in l["mezzi"] if k != 573]
    corsia = LineString([(g.x, g.y), porta_o]).buffer(largo / 2 - .3)
    libero = Y.buffer(-.7).difference(U.buffer(1.0)).difference(corsia)
    fuori, c = [], Y.bounds
    for gruppo, w, lungo in ((grandi, 4.0, 9.5), (piccoli, 2.6, 5.2)):
        while gruppo:
            meglio, stretti = None, Y.exterior
            for quanti in range(len(gruppo), 0, -1):
                for a in (t, n):                        # auto di fianco o di punta rispetto alla facciata
                    b = np.array((-a[1], a[0]))
                    for x in np.arange(c[0], c[2], 1.0):
                        for y in np.arange(c[1], c[3], 1.0):
                            v = Point(x, y).distance(Point(porta_o)) + .5 * stretti.distance(Point(x, y))
                            if meglio is not None and v >= meglio[0]:
                                continue
                            q = np.array((x, y))
                            if libero.contains(Polygon([tuple(q + a * u + b * z) for u, z in ((-w * quanti / 2, -lungo / 2), (w * quanti / 2, -lungo / 2), (w * quanti / 2, lungo / 2), (-w * quanti / 2, lungo / 2))])):
                                meglio = (v, q, a, b)
                if meglio:
                    break
            if not meglio:
                print("  ATTENZIONE: nessun posto per", gruppo, l["id"])
                break
            _, q, a, b = meglio
            for j in range(quanti + 1):
                c0, c1 = [q + a * (w * (j - quanti / 2)) + b * s * lungo / 2 - np.array(O) for s in (-1, 1)]
                m.piano(LineString([tuple(c0), tuple(c1)]).buffer(.06, cap_style="flat"), .062, "deco_caserme_pezzi", 0, z="bianco" if w < 3 else "giallo")
            libero = libero.difference(Polygon([tuple(q + a * u * w * quanti / 2 + b * v * (lungo / 2 + .3)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]).buffer(.4))
            muso = b if b @ (np.array((g.x, g.y)) - q) > 0 else -b                       # muso verso il cancello
            for j, k in enumerate(gruppo[:quanti]):
                fuori.append((k, *(q + a * (w * (j + .5 - quanti / 2)) - np.array(O)), azimut(*muso)))
            gruppo = gruppo[quanti:]
    return fuori, libero


def in_strada(l, dint, porta_o, n, muri):
    """Dentro i paesi i mezzi stanno al marciapiede davanti all'ingresso, nel verso di marcia."""
    q = Point(porta_o)
    assi = sorted(dint.assi, key=lambda a: a[0].distance(q))
    fuori, messe = [], []
    for asse, mezza in assi[:3]:
        s0 = asse.project(q)
        if asse.distance(q) > 45:
            break
        altri = unary_union([a.buffer(m + 2.5) for a, m in dint.assi if a is not asse])
        for passo in (5, -5, 10.5, -10.5, 16, -16, 21.5, -21.5, 27, -27):      # mai davanti alla porta: da lì esce chi è stato arrestato
            s = s0 + passo
            if len(fuori) >= len(l["mezzi"]) or not 5 < s < asse.length - 5:
                continue
            a, b = asse.interpolate(s - 1), asse.interpolate(s + 1)
            d = np.array((b.x - a.x, b.y - a.y))
            d /= np.linalg.norm(d)
            c = asse.interpolate(s)
            lato = 1 if d[0] * (q.y - c.y) - d[1] * (q.x - c.x) > 0 else -1       # 1 = la caserma sta a sinistra
            f = np.array((-d[1], d[0])) * lato
            if mezza < 2.4:
                continue
            for dentro in (.55, 1.15):                  # accostata come le altre auto parcheggiate; tutta sull'asfalto dove il marciapiede non c'è
                p = np.array((c.x, c.y)) + f * (mezza - dentro)
                sagoma = LineString([tuple(p - d * 2.4), tuple(p + d * 2.4)]).buffer(1.1, cap_style="flat")
                if not altri.contains(Point(tuple(p))) and not any(sagoma.intersects(g) for g in muri + messe):
                    break
            else:
                continue
            messe.append(sagoma.buffer(.25))
            fuori.append((l["mezzi"][len(fuori)], *p, azimut(*(-d if lato == 1 else d))))
    return fuori


# ------------------------------------------------------------------ un luogo

def luogo(l):
    seme = zlib.crc32(l["id"].encode())
    m, terra = Modello(l["colore"], seme), Modello(l["colore"], seme + 1)
    vero = np.array(l["vero"])
    dint = Dintorni(l["paese"], *(l.get("accanto") or l["vero"]))
    if l.get("accanto"):
        dove = lungo_strada(l, dint)
    else:
        dove = lambda g: affinity.translate(g, *vero)
    giro0 = json_fronte[l["id"]]
    delta = l["fronte"] - giro0
    corpi = []
    for c in l["corpi"]:
        c = dict(c)
        if "aperto" in c:
            c["aperto"] = (c["aperto"] + delta) % 360
        corpi.append((antiorario(list(dove(Polygon(c["pianta"])).exterior.coords)[:-1]), c))
    U = unary_union([Polygon(p).buffer(.02) for p, _ in corpi])
    fx, fy = verso(l["fronte"])
    vicini = [q for g in dint.case for q in pezzi_di(g.difference(U.buffer(.35))) if q.area > 4 and q.distance(U) < 3] if not l.get("strada") else []
    # la porta: il lato più largo e più avanti fra quelli liberi che guardano dove dice 'fronte'
    meglio = None
    for i, (p, c) in enumerate(corpi):
        if c.get("tipo") == "torre":
            continue
        altri = [(Polygon(q).buffer(-.05), 99) for j, (q, _) in enumerate(corpi) if j != i] + [(g.buffer(-.05), 99) for g in vicini]
        for a, b in zip(p, p[1:] + p[:1]):
            L = math.dist(a, b)
            if L < 2.4:
                continue
            az = azimut(b[1] - a[1], a[0] - b[0])
            if scarto(az, l["fronte"]) > 50:
                continue
            for u0, u1, h in tratti(a, b, altri):
                if h or (u1 - u0) * L < 2.4:
                    continue
                w, mezzo = (u1 - u0) * L, (u0 + u1) / 2
                q = (a[0] + (b[0] - a[0]) * mezzo, a[1] + (b[1] - a[1]) * mezzo)
                v = min(w, 14) - scarto(az, l["fronte"]) * .12 + (q[0] * fx + q[1] * fy) * .55 + (8 if c.get("porta") else 0) + (4 if c.get("tipo") == "garage" and "ingresso" not in l else 0)
                if meglio is None or v > meglio[0]:
                    u = mezzo
                    if c.get("tipo") == "garage" and scarto(az, c["aperto"]) < 20:
                        u = u1 - (u1 - u0) / max(1, round(w / BOX)) / 2
                    meglio = (v, {"corpo": i, "a": a, "b": b, "u": u}, az)
    _, porta, az = meglio
    q = lambda u: (porta["a"][0] + (porta["b"][0] - porta["a"][0]) * u, porta["a"][1] + (porta["b"][1] - porta["a"][1]) * u)
    # il punto del luogo: sul marciapiede davanti alla porta; lì il modello prende la sua quota
    n = np.array(verso(az))
    O = np.array(q(porta["u"])) + n * 1.2
    O = (round(float(O[0]), 1), round(float(O[1]), 1))
    q0 = dint.q(*O)
    giu = min(dint.q(*c) for p, _ in corpi for c in p) - q0
    su = max(dint.q(*c) for p, _ in corpi for c in p) - q0
    base = min(-.8, giu - .5)
    sposta = lambda p: [(x - O[0], y - O[1]) for x, y in p]
    corpi0 = [(sposta(p), c) for p, c in corpi]
    porta0 = dict(porta, a=corpi0[porta["corpo"]][0][corpi[porta["corpo"]][0].index(porta["a"])], b=sposta([porta["b"]])[0])
    if l.get("torretta"):
        l["_dx"], l["_dy"] = vero - np.array(O)
    l["_gradini"] = min(1.45, max(.5, Point(q(porta["u"])).distance(dint.asfalto) - .05))
    edificio(l, m, corpi0, [affinity.translate(g, -O[0], -O[1]) for g in vicini], porta0, base)
    porta_o = q(porta0["u"])
    poi = {"id": l["id"], "name": l["nome"]}
    if l.get("cortile"):
        Y, t, _ = piazzale(l, U, dint, porta_o, (fx, fy))
        suolo = Y.difference(U.buffer(-.1))
        terra.piano(affinity.translate(suolo, -O[0], -O[1]), .05, "caserme_piazzale", 8)
        g, d, e, largo = recinto(l, terra, Y, U, dint, porta_o, np.array((fx, fy)), t, O)
        # lo scivolo dal cancello all'asfalto
        G = np.array((g.x, g.y))
        s = Polygon([tuple(G + d * u + e * v) for u, v in ((-largo / 2, -.1), (largo / 2, -.1), (largo / 2 + 1, 12), (-largo / 2 - 1, 12))]).difference(dint.asfalto.buffer(-.15))
        s = [q_ for q_ in pezzi_di(s) if q_.distance(g) < .5]
        if s:
            terra.piano(affinity.translate(s[0], -O[0], -O[1]), .045, "caserme_piazzale", 8)
        mezzi, libero = parcheggi(l, terra, Y, U, g, porta_o, np.array((fx, fy)), t, O, e, largo)
        verde = []                                       # palme e oleandri negli angoli liberi
        for c in sorted(list(Y.buffer(-1.5, join_style="mitre").exterior.coords)[:-1], key=lambda c: Point(c).distance(Point(porta_o))):
            if libero.buffer(.8).contains(Point(c)) and all(math.dist(c, v) > 7 for v in verde) and Point(c).distance(g) > 6 and len(verde) < 4:
                verde.append(c)
        for i, c in enumerate(verde[:2]):                # i due più vicini hanno accanto un lampione
            x, z = c[0] - O[0] + .9 * (1 if i else -1), c[1] - O[1]
            if not Y.buffer(-.6).contains(Point(x + O[0], z + O[1])):
                x = c[0] - O[0]
                verde[i] = None
            terra.trave((x, -.2, z), (x, 5.4, z), .06, "scuro", "caserme_pezzi")
            terra.cassa((x, z), (1, 0), -.14, .14, -.32, .32, 5.4, 5.52, "scuro")
            terra.piano(box(x - .12, z - .3, x + .12, z + .3), 5.39, "deco_caserme_pezzi", 0, -1, z="lampada")
            m.luci += [round(x, 2), 5.3, round(z, 2)]
        ch, sh = math.cos(math.radians((az + 180) % 360)), math.sin(math.radians((az + 180) % 360))
        arredi = []
        for i, c in enumerate(v for v in verde if v):
            x, z = c[0] - O[0], c[1] - O[1]
            arredi.append(f"{('palma_2', 'arbusto_oleandro_1', 'palma_3', 'arbusto_oleandro_2')[(i + seme) % 4]}:{x * ch - z * sh:.1f},{x * sh + z * ch:.1f},{.8 if (i + seme) % 2 == 0 else 1}")
        libera = Y.union(U).buffer(.12)
    else:
        Y, arredi = None, []
        mezzi = [(k, x - O[0], y - O[1], a) for k, x, y, a in in_strada(l, dint, porta_o, n, [U] + vicini + dint.case)]
        if l.get("area"):
            libera = unary_union([Polygon([tuple(np.array(p) + vero) for p in l["area"]]), U]) if l.get("case") else Polygon([tuple(np.array(p) + vero) for p in l["area"]])
        else:
            libera = U.buffer(.15)
    giro = lambda g: ";".join(f"{round(x - O[0], 1):g},{round(y - O[1], 1):g}" for x, y in list(g.simplify(.15).exterior.coords)[:-1])
    anello = lambda g: giro(max(pezzi_di(g), key=lambda q: q.area))
    poi |= {"town": l["paese"], "lat": 0, "lon": 0, "offset": {"x": O[0], "y": O[1]}}
    poi |= {"landmark": "caserma", "modello": l["id"], "rigido": True, "clearRadius": 0, "clearArea": anello(libera), "heading": round((az + 180) % 360, 1), "modelYaw": -round((az + 180) % 360, 1)}
    poi["ingombro"] = anello(Y.union(U)) if Y is not None else "|".join(giro(g) for g in pezzi_di(U))      # i passanti ci girano attorno
    if l["corpo"] == "cc":                               # dove ricompare chi è stato arrestato: oltre i gradini, sul marciapiede se ci sta
        poi["uscita"] = round(max(l["_gradini"] + .4, min(3.0, Point(porta_o).distance(dint.asfalto) - .45)) - 1.2, 2)
    if Y is not None and l.get("strada"):
        poi["lastricato"] = anello(Y)
    if arredi:
        poi["arredi"] = ";".join(arredi)
    if mezzi:
        poi["mezzi"] = ";".join(f"{k},{x:.1f},{y:.1f},{a:.0f}" for k, x, y, a in mezzi)
    for k in ("stanza", "interno"):                      # dove si entra davvero (World/StanzeVere.cs, Interno.cs): si scrive in caserme.json
        if k in l:
            poi[k] = l[k]
    tri, kb = m.scrivi(l["id"])
    if terra.p:
        a, b = terra.scrivi(l["id"] + "_terra")
        tri, kb = tri + a, kb + b
    via = Point(porta_o).distance(dint.asfalto)
    muro = (Y if Y is not None else U).distance(dint.asfalto)
    dal_vero = math.dist(np.array(U.centroid.coords[0]), vero + np.array(unary_union([Polygon(c["pianta"]) for c in l["corpi"]]).centroid.coords[0]))
    print(f"{l['id']:24s} porta {az:4.0f}° a {via:4.1f} m dall'asfalto (filo {muro:4.1f})  dal vero {dal_vero:4.0f} m  dislivello {giu:+.1f}/{su:+.1f}  {tri} tri {kb} KB  mezzi {len(mezzi)}/{len(l['mezzi'])}")
    return poi, {"U": U, "Y": Y, "libera": libera, "porta": porta_o, "O": O, "mezzi": mezzi, "vicini": vicini, "az": az}


json_fronte = {}


def main():
    voglio = [a for a in sys.argv[1:] if not a.startswith("-")]
    if "--disegni" in sys.argv:
        D.muri()
        D.pezzi()
    tutti = json.load(open(os.path.join(QUI, "..", "sorgenti", "caserme.json"), encoding="utf-8"))["luoghi"]
    json_fronte.update({l["id"]: l["fronte"] for l in tutti})
    f = os.path.join(RES, "world.json")
    testo = open(f, encoding="utf-8").read()
    fatti = {json.loads(r.strip().rstrip(","))["id"]: r.strip().rstrip(",") for r in testo.split("\n") if r.strip().startswith('{ "id": "caserma_')}
    for l in tutti:
        if not voglio or l["id"] in voglio:
            fatti[l["id"]] = re.sub(r"^\{|\}$", lambda k: "{ " if k[0] == "{" else " }", json.dumps(luogo(l)[0], ensure_ascii=False))
    righe = [r for r in testo.split("\n") if not r.strip().startswith('{ "id": "caserma_')]
    fine = max(i for i, r in enumerate(righe) if r.strip() == "]")
    ultima = max(i for i in range(fine) if righe[i].strip())
    righe[ultima] = righe[ultima].rstrip().rstrip(",") + ","
    nuove = [""] + ["    " + fatti[l["id"]] + "," for l in tutti if l["id"] in fatti]
    nuove[-1] = nuove[-1].rstrip(",")
    righe[ultima + 1:fine] = nuove
    nuovo = "\n".join(righe)
    json.loads(nuovo)
    open(f, "w", encoding="utf-8").write(nuovo)


if __name__ == "__main__":
    main()
