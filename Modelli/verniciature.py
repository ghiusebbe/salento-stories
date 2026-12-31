"""
Le verniciature dell'officina: due colori, strisce e grafiche, stese dal "sarto" (Modelli/tuning.py) sulle linee vere di ogni auto.
Progetto: Docs/Salento/OFFICINA_PEZZI.md, "Verniciature".

Ogni disegno è una sagoma in due viste, di lato e dall'alto, proiettata sulla sola lamiera verniciata: vetri, fari e paraurti
neri restano fuori da soli. Nella sagoma non ci sono colori ma la distanza dal bordo (0,5 = bordo, +-4 cm): il bordo resta netto
anche con pochi punti, e il filetto che lo segue si ricava dalla stessa immagine.

    blender -b --python Modelli/verniciature.py -- misure 428 549
    blender -b --python Modelli/verniciature.py -- esporta [id...]     # senza id: tutte le auto; scrive i file per il gioco
    blender -b --python Modelli/verniciature.py -- render <cartella> <disegno> <id> <r,g,b> <r,g,b> [dietro|fianco|davanti] [bozza]
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tuning  # noqa: E402
import vernici_officina  # noqa: E402
import veicoli_lontani  # noqa: E402

LUNGO, ALTO, LARGO = 512, 256, 256        # punti della sagoma: lungo l'auto, in altezza, in larghezza
CALCE = (237, 237, 233)                   # il bianco del filetto sul bordo
SFUMA = 0.04                              # metri fra il bordo e il valore estremo


class Linee:
    """Le linee dell'auto su cui si appoggiano i disegni."""

    def __init__(self, auto):
        self.auto = auto
        tutti = [p for n in ("Scocca", "ParaurtiAnt", "ParaurtiPost", "Porta0", "Porta1") if n in auto.pezzi for p in auto._punti(n)]
        self.y0, self.y1 = min(p.y for p in tutti) - 0.03, max(p.y for p in tutti) + 0.03
        xs = [p.x for p in auto._punti("Scocca")]
        self.mezzo = (min(xs) + max(xs)) / 2          # qualche modello non è centrato
        self.mezza = (max(xs) - min(xs)) / 2
        self.z1 = max(p.z for p in tutti) + 0.03
        self.ys = np.linspace(self.y0, self.y1, LUNGO)
        self._cintura()
        self._spalla()
        ruote = [np.array(auto._punti(f"Ruota{k}")) for k in range(4)]
        assi = sorted(float((r[:, 1].min() + r[:, 1].max()) / 2) for r in ruote)
        self.asse_ant, self.asse_post = (assi[0] + assi[1]) / 2, (assi[2] + assi[3]) / 2
        self.raggio = float(np.mean([np.ptp(r[:, 2]) for r in ruote])) / 2
        self.sotto_porta = float(np.percentile([p.z for p in auto._punti("Porta0")], 2))

    def _cintura(self):
        """La linea sotto i finestrini (retta), l'angolo basso del parabrezza e dove il tetto finisce dietro."""
        a = self.auto
        punti = []
        for n in a.pezzi:
            if n.startswith("Vetro_Lato"):
                for k in a.isole(n):
                    if np.ptp(k[:, 1]) > 0.18:
                        basso = k[k[:, 2] < k[:, 2].min() + 0.35 * np.ptp(k[:, 2])]
                        for lato in (basso[:, 1] < basso[:, 1].mean(), basso[:, 1] >= basso[:, 1].mean()):
                            if lato.any():
                                q = basso[lato]
                                punti.append(q[q[:, 2].argmin()])
        if "Vetro_Parabrezza" in a.pezzi:
            par = np.array(a._punti("Vetro_Parabrezza"))
            largo = np.abs(par[:, 0] - self.mezzo)
            self.vetro_ant, self.base_vetro = float(par[largo > 0.85 * largo.max()][:, 1].min()), float(par[:, 1].min())
        else:                                          # parabrezza unito alla scocca: comincia dove finisce il cofano
            y = min(q[1] for q in punti)
            while a.quota(self.mezzo + 0.6 * self.mezza, y) is None or a.quota(self.mezzo + 0.6 * self.mezza, y) > min(q[2] for q in punti) + 0.04:
                y -= 0.02
            self.vetro_ant = self.base_vetro = float(y)
        if punti:
            p = np.array(punti)
            m, q = np.polyfit(p[:, 1], p[:, 2], 1) if np.ptp(p[:, 1]) > 0.5 else (0.0, p[:, 2].min())
            q = min(q, float((p[:, 2] - m * p[:, 1]).min()) + 0.03)
        else:
            m, q = 0.0, float(par[:, 2].min())           # senza finestrini: la base del parabrezza
        self.cint = m * self.ys + q - 0.012
        # il tetto dietro finisce dove la lamiera scende sotto la cintura (baule) o dove finisce l'auto (portellone)
        self.tetto_fine = self.y1
        for y in np.arange(a.fine_tetto, a.coda, 0.02):
            zz = [z for z in (a.quota(self.mezzo + s * f * self.mezza, float(y)) for s in (-1, 1) for f in (0.45, 0.60)) if z]
            if zz and max(zz) < m * y + q + 0.03:
                self.tetto_fine = float(y)
                break
        # baule o cassone più alti della cintura: ci si ferma all'angolo basso del lunotto, o dietro la cabina
        if a.forma() == "cassone":
            for y in np.arange(self.vetro_ant + 0.6, a.coda, 0.02):
                z = a.quota(self.mezzo + 0.5 * self.mezza, float(y))
                if z and z < a.tetto - 0.30:
                    self.tetto_fine = min(self.tetto_fine, float(y) + 0.02)
                    break
        elif a.baule:
            ripiano = a.baule[0]
            if "Vetro_Lunotto" in a.pezzi:
                lun = np.array(a._punti("Vetro_Lunotto"))
                largo = np.abs(lun[:, 0] - self.mezzo)
                ripiano = min(ripiano, float(lun[largo > 0.8 * largo.max()][:, 1].max()) + 0.03)
            self.tetto_fine = min(self.tetto_fine, ripiano)

    def _spalla(self):
        """La quota dove la fiancata comincia a girare verso l'alto, lungo tutta l'auto."""
        a, fuori = self.auto, []
        for y, c in zip(self.ys, self.cint):
            righe = []
            for z in np.arange(0.35, c, 0.02):
                p = a.muso_intero.ray_cast(Vector((self.mezzo + 3, float(y), float(z))), Vector((-1, 0, 0)))[0]
                if p and p.x > self.mezzo + 0.3:
                    righe.append((float(z), p.x - self.mezzo))
            if not righe:
                fuori.append(np.nan)
                continue
            piu = max(x for _, x in righe)
            fuori.append(max(z for z, x in righe if x > piu - 0.05))
        s = np.array(fuori)
        buoni = ~np.isnan(s)
        s = np.interp(self.ys, self.ys[buoni], s[buoni])
        n = 25                                         # la mediana toglie maniglie, frecce e passaruota; la media liscia
        s = np.array([np.median(s[max(0, i - n):i + n + 1]) for i in range(LUNGO)])
        t = np.linspace(-1, 1, LUNGO)                  # una curva sola dal muso alla coda: sui parafanghi tondi farebbe le onde
        s = np.polyval(np.polyfit(t, s, 2), t)
        self.spalla = np.minimum(s, self.cint - 0.045)


# ---- disegni: ognuno dà la distanza dal bordo (positiva dentro), in metri ------------------------------
def sopra_linea(l, z, linea):
    return (z - linea) / np.sqrt(1 + np.gradient(linea, l.ys) ** 2)


def tetto(l, y, z):
    """Tetto e montanti di un altro colore, fino alla linea dei finestrini."""
    return np.minimum(sopra_linea(l, z, l.cint), np.minimum(y - l.vetro_ant - 0.004, l.tetto_fine - y))


def due_toni(l, y, z):
    """Sopra la spalla un colore, sotto un altro: cofano, tetto e baule insieme."""
    return sopra_linea(l, z, l.spalla)


def fascia_bassa(l, y, z):
    """La parte bassa di un altro colore, paraurti compresi."""
    return max(l.raggio * 2 * 0.72, l.sotto_porta + 0.17) - z


def filetto(l, y, z):
    """Una riga sottile poco sotto la spalla, dal muso alla coda, con una riga più fine sotto."""
    d = sopra_linea(l, z, l.spalla - 0.035)
    return np.maximum(0.007 - np.abs(d), 0.003 - np.abs(d + 0.018))


def banda(l, y, z):
    """Banda bassa fra le ruote, con la riga sottile sopra."""
    b = l.sotto_porta + 0.045
    d = np.maximum(0.05 - np.abs(z - b - 0.05), 0.008 - np.abs(z - b - 0.128))
    return np.minimum(d, np.minimum(y - l.asse_ant, l.asse_post - y))


def strisce(l, y, x):
    """Due strisce da corsa dal muso alla coda."""
    w = l.mezza * 0.115
    return w - np.abs(np.abs(x) - w - 0.028)


def striscia_storta(l, y, x):
    """Una striscia larga dalla parte di chi guida, con la riga sottile accanto."""
    w = l.mezza * 0.13
    c = l.mezza * 0.36
    return np.maximum(w - np.abs(x - c), 0.012 - np.abs(x - c + w + 0.040))


def cofano(l, y, x):
    """Riquadro scuro sul cofano, come sulle auto da rally: non abbaglia chi guida."""
    a, b = l.auto.muso + 0.16, l.base_vetro - 0.05
    m, r = (a + b) / 2, 0.09
    largo = l.mezza * (0.56 + 0.14 * (y - a) / max(0.2, b - a))
    dx, dy = np.abs(x) - (largo - r), np.abs(y - m) - ((b - a) / 2 - r)
    return r - (np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) + np.minimum(np.maximum(dx, dy), 0))


# ---- grafiche: più fogli e due strati (secondo colore, terzo colore); danno le distanze per ogni foglio --------------------
def poligono(y, q, punti):
    """Distanza dal bordo di un poligono chiuso, positiva dentro."""
    p = np.asarray(punti, float)
    meno, dentro = np.full(y.shape, 9e9), np.zeros(y.shape, bool)
    for (ay, aq), (by, bq) in zip(p, np.roll(p, -1, axis=0)):
        ey, eq, wy, wq = by - ay, bq - aq, y - ay, q - aq
        t = np.clip((wy * ey + wq * eq) / max(1e-12, ey * ey + eq * eq), 0, 1)
        meno = np.minimum(meno, (wy - t * ey) ** 2 + (wq - t * eq) ** 2)
        if ay != by:
            dentro ^= ((ay > y) != (by > y)) & (q < eq * (y - ay) / ey + aq)
    return np.where(dentro, 1, -1) * np.sqrt(meno)


def tratto(y, q, punti, w0, w1=None):
    """Distanza dal bordo di una linea spezzata larga w0 (mezza larghezza), che finisce larga w1."""
    p, d = np.asarray(punti, float), np.full(y.shape, -9.0)
    w1, n = w0 if w1 is None else w1, len(p) - 1
    for k in range(n):
        (ay, aq), (by, bq) = p[k], p[k + 1]
        ey, eq = by - ay, bq - aq
        t = np.clip(((y - ay) * ey + (q - aq) * eq) / max(1e-12, ey * ey + eq * eq), 0, 1)
        d = np.maximum(d, w0 + (w1 - w0) * (k + t) / n - np.hypot(y - ay - t * ey, q - aq - t * eq))
    return d


def bezier(a, b, c, d, n=14):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * np.array(a) + 3 * t * (1 - t) ** 2 * np.array(b) + 3 * t * t * (1 - t) * np.array(c) + t ** 3 * np.array(d)


def lingue(da, valli, punte, curva=0.0):
    """Contorno di una fiamma che parte piena da "da" e finisce a lingue: valli tonde e punte sottili, dal basso in alto."""
    giro = [(da, valli[0][1])]
    for k, (py, pq) in enumerate(punte):
        (ay, aq), (by, bq) = valli[k], valli[k + 1]
        alto = bq - aq
        piega = curva * abs(alto) * (1 if k % 2 else -1) if curva else 0.0          # le lingue serpeggiano, una in su e una in giù
        giro += [tuple(v) for v in bezier((ay, aq), (ay - 0.05, aq + 0.55 * alto), (ay + 0.62 * (py - ay), aq + 0.10 * alto + piega), (py, pq))]
        giro += [tuple(v) for v in bezier((py, pq), (by + 0.50 * (py - by), bq - 0.22 * alto + piega), (by - 0.05, bq - 0.55 * alto), (by, bq))]
    return giro + [(da, valli[-1][1])]


def fianco(l):
    """Il riquadro libero della fiancata, sulla portiera davanti: y da, y a, z da, z a."""
    p = np.array(l.auto._punti("Porta0"))
    y0, y1 = np.percentile(p[:, 1], 3), np.percentile(p[:, 1], 97)
    alto = min(float(np.interp((y0 + y1) / 2, l.ys, l.cint)) - 0.03, float(np.interp((y0 + y1) / 2, l.ys, l.spalla)) + 0.10)
    return float(y0), float(y1), l.sotto_porta + 0.04, alto


def fiamme(l, y, z, yy, x):
    """Fiamme da hot rod: il muso è pieno, le lingue corrono sul cofano e sulle fiancate."""
    passo = l.asse_post - l.asse_ant
    b, a = l.sotto_porta - 0.02, float(np.interp(l.asse_ant + 0.4 * passo, l.ys, l.spalla)) - 0.01
    h, v = a - b, l.asse_ant + l.raggio * 1.05
    valli = [(v, b), (v + 0.16, b + 0.30 * h), (v + 0.05, b + 0.55 * h), (v + 0.20, b + 0.78 * h), (v - 0.05, a + 0.02)]
    punte = [(v + 0.30 * passo, b + 0.24 * h), (v + 0.58 * passo, b + 0.34 * h), (v + 0.36 * passo, b + 0.72 * h), (v + 0.70 * passo, b + 0.84 * h)]
    lato = np.minimum(poligono(y, z, lingue(l.y0 - 1, valli, punte, 0.75)), np.interp(l.ys, l.ys, l.spalla + 0.30)[None, :] - z)
    m, k = l.auto.muso, l.base_vetro - l.auto.muso
    larghi, fondo = np.array([-1.3, -0.62, -0.20, 0.20, 0.62, 1.3]) * l.mezza, np.array([0.42, 0.30, 0.40, 0.40, 0.30, 0.42])
    valli = [(m + f * k, w) for f, w in zip(fondo, larghi)]
    punte = [(m + f * k, w * l.mezza) for f, w in ((0.86, -0.80), (0.80, -0.36), (0.97, 0.0), (0.80, 0.36), (0.86, 0.80))]
    alto = poligono(yy, x, lingue(l.y0 - 1, valli, punte))
    return {"lato": [lato, lato - 0.014], "alto": [alto, alto - 0.020]}


def onde(l, y, z):
    """Il mare in burrasca sulla parte bassa: creste che si arricciano verso la coda, con la schiuma."""
    base, h = l.sotto_porta + 0.10, 0.62 * (float(np.median(l.spalla)) - l.sotto_porta - 0.10)
    n = max(5, round((l.y1 - l.y0) / 0.62))
    p = (l.y1 - l.y0) / n
    t = np.linspace(-1, n + 1, 60 * (n + 2))
    onda = (0.5 + 0.5 * np.cos(2 * np.pi * t)) ** 1.7 * (0.80 + 0.20 * np.cos(2 * np.pi * t / 2.0 + 0.6))
    qui = l.y0 + t * p                                                # sui paraurti, visti di faccia, le onde diventerebbero righe: lì il mare è calmo
    onda = onda * np.clip((qui - l.asse_ant + 1.5 * l.raggio) / 0.5, 0, 1) * np.clip((l.asse_post + 1.3 * l.raggio - qui) / 0.5, 0, 1)
    giro = list(zip(qui + 0.42 * p * onda ** 2, base + h * onda))
    d = poligono(y, z, [(l.y0 - 2, -1)] + giro + [(l.y1 + 2, -1)])
    schiuma = np.minimum(d - 0.022, 0.042 - d)
    return {"lato": [d, schiuma]}


CIFRE = {"0": [[(.5, 1), (.1, .85), (0, .5), (.1, .15), (.5, 0), (.9, .15), (1, .5), (.9, .85), (.5, 1)]], "1": [[(.15, .75), (.6, 1), (.6, 0)]],
         "2": [[(.05, .78), (.25, .97), (.6, 1), (.92, .85), (.92, .62), (0, 0), (1, 0)]], "3": [[(.05, .9), (.5, 1), (.92, .85), (.9, .62), (.45, .53), (.95, .42), (.97, .15), (.5, 0), (.02, .1)]],
         "4": [[(.75, 0), (.75, 1), (0, .3), (1, .3)]], "5": [[(.95, 1), (.15, 1), (.08, .55), (.5, .64), (.93, .5), (.97, .2), (.55, 0), (.02, .08)]],
         "6": [[(.85, .97), (.3, .8), (.02, .4), (.12, .1), (.5, 0), (.9, .1), (.97, .35), (.75, .56), (.4, .57), (.06, .38)]], "7": [[(0, 1), (1, 1), (.35, 0)]],
         "8": [[(.5, .54), (.1, .7), (.15, .93), (.5, 1), (.85, .93), (.9, .7), (.5, .54), (.03, .35), (.08, .08), (.5, 0), (.92, .08), (.97, .35), (.5, .54)]],
         "9": [[(.15, .03), (.7, .2), (.98, .6), (.88, .9), (.5, 1), (.1, .9), (.03, .65), (.25, .44), (.6, .43), (.94, .62)]]}


def cartello(u, v, numero, r):
    """Tabella tonda con un numero: bordo e cifre del secondo colore, fondo chiaro. u verso destra, v verso l'alto, dal centro."""
    tondo, h = r - np.hypot(u, v), r * 1.02
    w, s = h * 0.50, h * 0.095
    largo = len(numero) * w + (len(numero) - 1) * w * 0.42
    cifre = np.full(u.shape, -9.0)
    for k, c in enumerate(numero):
        for linea in CIFRE[c]:
            x0 = -largo / 2 + k * w * 1.42
            cifre = np.maximum(cifre, tratto(u, v, [(x0 + a * w, (b - 0.5) * h) for a, b in linea], s))
    return [tondo, np.minimum(tondo - 0.018, -cifre)]


def lamiera_libera(l, y, r):
    """Quanta parte di un tondo sul cofano è lamiera verniciata, vista dall'alto (0-1): prese d'aria, fari e vetri no."""
    si, tutti = 0, 0
    for a in np.linspace(-1, 1, 9):
        for b in np.linspace(-1, 1, 9):
            if a * a + b * b > 1:
                continue
            tutti += 1
            da, meglio = Vector((l.mezzo + a * r, y + b * r, 4)), (-9, False)
            for n, o in l.auto.pezzi.items():
                if o.type != "MESH" or n.startswith("Mod_Opt_"):
                    continue
                inv = o.matrix_world.inverted()
                ok, dove, _, k = o.ray_cast(inv @ da, (inv.to_3x3() @ Vector((0, 0, -1))).normalized())
                if ok:
                    m = o.material_slots[o.data.polygons[k].material_index].material
                    meglio = max(meglio, ((o.matrix_world @ dove).z, bool(m and m.name.startswith(tuning.VERNICE))))
            si += meglio[1]
    return si / tutti


def numero(l, y, z, yy, x):
    """Il numero di gara sulle portiere e sul cofano."""
    n = str(int(l.auto.id) % 90 + 10)
    a, b, c, d = fianco(l)
    r = min(0.23, 0.47 * (d - c), 0.42 * (b - a))
    cy, cz = (a + b) / 2, (c + d) / 2
    m, k = l.auto.muso, l.base_vetro - l.auto.muso
    r2 = min(0.22, 0.30 * k)
    alto = cartello(x, yy - (m + 0.55 * k), n, r2)
    if r2 < 0.14 or lamiera_libera(l, m + 0.55 * k, r2) < 0.93:       # cofano corto o con le prese d'aria: solo sulle portiere
        alto = [np.full(x.shape, -9.0)] * 2
    return {"lato": cartello(y - cy, z - cz, n, r) + cartello(cy - y, z - cz, n, r), "alto": alto}


def posto_taranta(l):
    """Il centro del cofano e quanto è lunga la bestia."""
    a, b = l.auto.muso + 0.10, l.base_vetro - 0.04
    return (a + b) / 2, min((b - a) / 1.30, l.mezza * 1.15)


def taranta(l, yy, x):
    """La taranta sul cofano, con la testa verso il muso."""
    cy, s = posto_taranta(l)
    u, v = np.abs(x) / s, (yy - cy) / s
    d = np.maximum(1 - np.hypot(u / 0.150, (v - 0.215) / 0.215), -9) * 0.150
    d = np.maximum(d, (1 - np.hypot(u / 0.105, (v + 0.070) / 0.120)) * 0.105)
    for giro in ([(0.06, -0.13), (0.24, -0.34), (0.27, -0.52), (0.20, -0.64)], [(0.08, -0.09), (0.36, -0.22), (0.50, -0.34), (0.52, -0.50)],
                 [(0.08, -0.04), (0.36, 0.02), (0.52, 0.16), (0.58, 0.34)], [(0.06, 0.00), (0.26, 0.16), (0.36, 0.42), (0.34, 0.64)]):
        d = np.maximum(d, tratto(v, u, [(q, p) for p, q in giro], 0.030, 0.008))
    d = np.maximum(d, tratto(v, u, [(-0.16, 0.035), (-0.25, 0.055)], 0.022, 0.010))
    croce = np.maximum(np.minimum(0.016 - np.abs(u) + 0.0, 0.10 - np.abs(v - 0.21)), np.minimum(0.055 - u, 0.016 - np.abs(v - 0.17)))
    return {"alto": [d * s, croce * s]}


def luminarie(l, y, z):
    """Le luminarie della festa: archetti lungo la fiancata, con le lampadine accese."""
    da, a = l.asse_ant + 1.22 * l.raggio, l.asse_post - 1.22 * l.raggio       # solo fra le ruote: sui parafanghi tondi gli archetti si spezzano
    p = (a - da) / max(4, round((a - da) / 0.29))
    m, k = np.polyfit(*(v[(l.ys > l.asse_ant) & (l.ys < l.asse_post)] for v in (l.ys, l.spalla)), 1)      # una retta: sul muso la spalla scende
    q = z - (m * y + k - 0.03 - 0.62 * p)
    u = np.mod(y - da, p) - p / 2
    r = np.hypot(u, q)
    d = np.where(q >= 0, 0.008 - np.abs(r - 0.42 * p), -9)
    d = np.maximum(d, np.where(q >= 0, 0.006 - np.abs(r - 0.24 * p), -9))
    d = np.maximum(d, 0.008 - np.abs(q + 0.005))
    palo = np.abs(np.abs(u) - p / 2)
    d = np.maximum(d, np.minimum(0.008 - palo, np.minimum(0.42 * p - q, q + 0.24 * p)))
    luci = np.full(y.shape, -9.0)
    for k in range(9):
        t = math.pi * k / 8
        luci = np.maximum(luci, 0.014 - np.hypot(u - 0.42 * p * math.cos(t), q - 0.42 * p * math.sin(t)))
    for k in range(8):                                               # i raggi del rosone e la fila che pende
        t = math.pi * (k + 0.5) / 8
        luci = np.maximum(luci, 0.009 - np.hypot(u - 0.24 * p * math.cos(t), q - 0.24 * p * math.sin(t)))
    luci = np.maximum(luci, 0.024 - np.hypot(u, q - 0.07 * p))
    giu = 0.13 * p * np.cos(np.clip(u / p, -0.5, 0.5) * math.pi) + 0.05 * p
    pende = np.mod(u + p / 14, p / 7) - p / 14
    luci = np.maximum(luci, 0.011 - np.hypot(pende, q + giu))
    ferma = np.minimum(y - da, a - y) + 0.016
    return {"lato": [np.minimum(d, ferma), np.minimum(luci, ferma)]}


def scacchi(l, y, z):
    """Scacchi sul retro della fiancata, che si sciolgono verso il muso."""
    lato = 0.095
    a, b = l.sotto_porta + 0.03, l.spalla[None, :] - 0.02
    yy = y - 0.35 * (z - a)                                           # inclinati, come se corressero
    i, j = np.floor(yy / lato), np.floor((z - a) / lato)
    u, v = np.abs(yy - (i + 0.5) * lato), np.abs(z - a - (j + 0.5) * lato)
    inizio, fine = l.asse_ant + l.raggio * 1.1, l.asse_post - 0.1
    pieno = np.clip(((i + 0.5) * lato - inizio) / (fine - inizio), 0, 1) ** 0.75
    d = np.where((i + j) % 2 == 0, pieno * lato * 0.5 - np.maximum(u, v), -9)
    d = np.where(pieno > 0.12, d, -9)
    return {"lato": [np.minimum(d, np.minimum(z - a, b - z))]}


def saetta(l, y, z):
    """Una saetta dal parafango davanti alla coda."""
    a, b = l.sotto_porta + 0.05, float(np.interp((l.asse_ant + l.asse_post) / 2, l.ys, l.spalla)) - 0.01
    h, da, lungo = b - a, l.asse_ant + l.raggio * 1.15, l.asse_post - l.asse_ant
    f = [(0.00, 0.62), (0.40, 0.30), (0.375, 0.52), (0.78, 0.36), (0.755, 0.62), (1.22, 1.0), (0.60, 0.92), (0.635, 0.70), (0.24, 0.80), (0.27, 0.58)]
    return {"lato": [poligono(y, z, [(da + u * lungo * 0.95, a + v * h) for u, v in f])]}


# ---- secondo gruppo ------------------------------------------------------------------------------------------------------
def ovale(u, v, cu, cv, a, b, giro=0.0):
    """Distanza (quasi giusta) dal bordo di un ovale con semiassi a, b, girato di "giro"."""
    k, h = math.cos(giro), math.sin(giro)
    p, q = (u - cu) * k + (v - cv) * h, -(u - cu) * h + (v - cv) * k
    r = np.hypot(p / a, q / b)
    return (1 - r) * r / np.maximum(1e-6, np.hypot(p / a ** 2, q / b ** 2))


def arco(cu, cv, r0, r1, da, a, n=16):
    """Punti di una spirale: angoli in giri, raggio da r0 a r1."""
    return [(cu + (r0 + (r1 - r0) * k / n) * math.cos(2 * math.pi * (da + (a - da) * k / n)),
             cv + (r0 + (r1 - r0) * k / n) * math.sin(2 * math.pi * (da + (a - da) * k / n))) for k in range(n + 1)]


def sul_cofano(l, yy, x):
    """Coordinate di una figura sul cofano: u verso la sinistra dell'auto, v verso il parabrezza, unità = lunghezza della figura."""
    cy, s = posto_taranta(l)
    return x / s, (yy - cy) / s, s


def sole(l, yy, x):
    """Il sole del Salento: raggi dritti e raggi a fiamma, disco d'oro."""
    u, v, s = sul_cofano(l, yy, x)
    d = 0.235 - np.hypot(u, v)
    for k in range(16):
        t = 2 * math.pi * k / 16
        p, q = u * math.cos(t) + v * math.sin(t), -u * math.sin(t) + v * math.cos(t)
        if k % 2:
            q = q - 0.022 * np.sin((p - 0.26) * 22)
        lungo, largo = (0.60, 0.050) if k % 2 == 0 else (0.53, 0.040)
        d = np.maximum(d, np.where(p > 0.20, np.minimum(p - 0.262, largo * (lungo - p) / (lungo - 0.262) - np.abs(q)), -9))
    return {"alto": [d * s, (0.205 - np.hypot(u, v)) * s]}


def polpo(l, yy, x):
    """Il polpo, con la testa verso il parabrezza e i tentacoli arricciati verso il muso."""
    u, v, s = sul_cofano(l, yy, x)
    u = np.abs(u)
    d = np.maximum(ovale(u, v, 0, 0.36, 0.165, 0.215), ovale(u, v, 0, 0.13, 0.125, 0.11))
    for a, b, c_, e, verso in (((0.03, 0.08), (0.05, -0.20), (0.03, -0.42), (0.09, 0.115), 1), ((0.07, 0.08), (0.20, -0.10), (0.27, -0.28), (0.09, 0.110), 1),
                               ((0.09, 0.11), (0.30, 0.02), (0.44, -0.08), (0.09, 0.105), 1), ((0.09, 0.15), (0.26, 0.22), (0.42, 0.18), (0.08, 0.095), 1)):
        r = e[1]
        tent = [tuple(w) for w in bezier(a, b, (c_[0] - 0.02 * verso, c_[1] + 0.10), c_, 10)]
        tent += arco(c_[0] + r, c_[1], r, 0.028, 0.5, 1.45, 20)[1:]
        d = np.maximum(d, tratto(u, v, tent, 0.046, 0.012))
    occhi = ovale(u, v, 0.075, 0.165, 0.030, 0.038)
    return {"alto": [d * s, (occhi - 0.004) * s]}


def rosone(l, yy, x):
    """Il rosone barocco, come sulle facciate di Lecce."""
    u, v, s = sul_cofano(l, yy, x)
    r, t = np.hypot(u, v), np.arctan2(v, u)
    r0 = 0.50
    d = np.maximum(0.022 - np.abs(r - r0 + 0.022), 0.012 - np.abs(r - 0.405))
    n = 12
    a = (np.mod(t / (2 * math.pi) * n, 1) - 0.5) * 2 * math.pi / n                   # angolo dal centro dello spicchio
    b = (np.mod(t / (2 * math.pi) * n + 0.5, 1) - 0.5) * 2 * math.pi / n
    d = np.maximum(d, np.minimum(0.010 - r * np.abs(np.sin(b)), np.minimum(r - 0.13, 0.36 - r)))       # colonnine
    pu, pv = r * np.cos(a), r * np.sin(a)
    d = np.maximum(d, np.where(pu > 0.315, 0.011 - np.abs(np.hypot(pu - 0.315, pv) - 0.078), -9))        # archetti
    d = np.maximum(d, 0.014 - np.abs(r - 0.125))
    d = np.maximum(d, 0.075 * (0.8 + 0.25 * np.cos(8 * t)) - r)
    m = 24
    e = (np.mod(t / (2 * math.pi) * m, 1) - 0.5) * 2 * math.pi / m
    perle = 0.017 - np.hypot(r * np.cos(e) - 0.436, r * np.sin(e))
    return {"alto": [np.maximum(d, perle) * s, np.maximum(perle - 0.004, 0.026 - r) * s]}


def ragnatela(l, yy, x):
    """Una ragnatela che copre il cofano."""
    a, b = l.auto.muso + 0.24, l.base_vetro - 0.03                     # non sul paraurti, dove i fili si allungherebbero
    cy, cx = a + 0.62 * (b - a), 0.10 * l.mezza
    u, v = x - cx, yy - cy
    r, t = np.hypot(u, v), np.arctan2(v, u) + 0.13
    n = 14
    f = (np.mod(t / (2 * math.pi) * n, 1) - 0.5)
    d = 0.0065 - r * np.abs(np.sin((0.5 - np.abs(f)) * 2 * math.pi / n))
    cala = 1 - 0.16 * (1 - (2 * f) ** 2)                               # i fili pendono fra un raggio e l'altro
    for k in range(1, 12):
        d = np.maximum(d, 0.0055 - np.abs(r - cala * 0.055 * k ** 1.22))
    return {"alto": [np.minimum(d, np.minimum(yy - a, b - yy))]}


def stella(l, y, z, yy, x):
    """Una stella col bordo sulle portiere e sul cofano."""
    def punte(u, v, r):
        return poligono(u, v, [(rr * math.sin(math.pi * k / 5), rr * math.cos(math.pi * k / 5)) for k in range(10) for rr in [r if k % 2 == 0 else r * 0.40]])
    a, b, c_, d = fianco(l)
    r = min(0.27, 0.52 * (d - c_), 0.46 * (b - a))
    q = punte(y - (a + b) / 2, z - (c_ + d) / 2 + 0.05 * r, r)
    m, k = l.auto.muso, l.base_vetro - l.auto.muso
    r2 = min(0.27, 0.36 * k)
    alto = punte(x, yy - (m + 0.53 * k), r2)
    if r2 < 0.16 or lamiera_libera(l, m + 0.53 * k, 0.8 * r2) < 0.93:
        alto = np.full(x.shape, -9.0)
    return {"lato": [q, q - 0.022], "alto": [alto, alto - 0.022]}


def fichi(l, y, z):
    """Le pale di fico d'India che crescono lungo la fiancata, coi frutti maturi."""
    a, h = l.sotto_porta - 0.02, float(np.interp((l.asse_ant + l.asse_post) / 2, l.ys, l.spalla)) - l.sotto_porta + 0.02
    da, lungo = l.asse_ant + 1.25 * l.raggio, l.asse_post - l.asse_ant - 2.5 * l.raggio
    d, frutti = np.full(y.shape, -9.0), np.full(y.shape, -9.0)

    def pala(cy, cz, r, giro, coi_frutti):
        nonlocal d, frutti
        nuova = ovale(y, z, cy, cz, r * 0.72, r, -giro)
        d = np.maximum(np.minimum(d, -nuova - 0.008), nuova)               # un filo di vernice stacca una pala dall'altra
        frutti = np.minimum(frutti, -nuova - 0.006)
        for f in coi_frutti:
            t = giro + f
            frutti = np.maximum(frutti, ovale(y, z, cy + 1.10 * r * 0.80 * math.sin(t), cz + 1.12 * r * math.cos(t), r * 0.15, r * 0.24, -t))
        for i in range(-1, 2):                                              # spine
            for j in range(-2, 3):
                pu, pv = (i + 0.5 * (j % 2)) * 0.36 * r, j * 0.34 * r
                if (pu / 0.72) ** 2 + pv ** 2 < (0.80 * r) ** 2:
                    qy, qz = cy + pu * math.cos(giro) + pv * math.sin(giro), cz - pu * math.sin(giro) + pv * math.cos(giro)
                    d = np.minimum(d, np.hypot(y - qy, z - qz) - 0.007)
    for k, (pos, alto, verso) in enumerate(((0.13, 0.92, 1), (0.47, 0.70, -1), (0.82, 1.0, 1))):
        r, cy = 0.27 * h * alto, da + pos * lungo
        pala(cy, a + 0.75 * r, r, 0.10 * verso, ())
        pala(cy + verso * 0.62 * r, a + 2.05 * r, 0.74 * r, 0.62 * verso, (-0.35, 0.05, 0.45))
        pala(cy - verso * 0.55 * r, a + 2.10 * r, 0.80 * r, -0.42 * verso, (-0.40, 0.0, 0.40))
        if alto > 0.8:
            pala(cy - verso * 1.02 * r, a + 3.05 * r, 0.52 * r, -0.30 * verso, (-0.4, 0.15))
    return {"lato": [d, frutti]}


def ulivo(l, y, z):
    """Un ramo d'ulivo lungo la fiancata, con le olive."""
    da, a = l.asse_ant + 1.15 * l.raggio, l.asse_post + 0.9 * l.raggio
    lungo = a - da
    m, k = np.polyfit(*(v[(l.ys > l.asse_ant) & (l.ys < l.asse_post)] for v in (l.ys, l.spalla)), 1)
    h = m * (da + a) / 2 + k - l.sotto_porta
    asse = lambda t: (a - t * lungo, m * (a - t * lungo) + k - 0.36 * h + 0.10 * h * math.sin(t * 5.2) - 0.12 * h * t)
    punti = [asse(t) for t in np.linspace(0, 1, 30)]
    d, olive = tratto(y, z, punti, 0.013, 0.004), np.full(y.shape, -9.0)
    n = max(9, round(lungo / 0.125))
    for i in range(n):
        t = 0.03 + 0.95 * i / (n - 1)
        py, pz = asse(t)
        for lato in (1, -1):
            r = (0.115 - 0.035 * t) * min(1, h / 0.36)
            g = lato * (0.62 + 0.12 * math.sin(i * 2.1 + lato))                       # angolo fra foglia e ramo
            uy, uz = -math.cos(g), math.sin(g)
            u, v = (y - py) * uy + (z - pz) * uz, -(y - py) * uz + (z - pz) * uy
            p = np.clip((u - 0.004) / (2 * r), 0, 1)
            d = np.maximum(d, np.where((u > 0) & (u < 2 * r), 0.30 * r * np.sin(math.pi * p ** 0.85) - np.abs(v), -9))
        if i % 2 and i < n - 1:
            lato = 1 if i % 4 == 1 else -1
            oy, oz = py + 0.045, pz + lato * 0.050
            olive = np.maximum(olive, ovale(y, z, oy, oz, 0.031, 0.023))
    d = np.maximum(np.minimum(d, -olive - 0.006), -9)
    return {"lato": [d, olive]}


def geco(l, y, z):
    """Il geco che si arrampica sulla fiancata, come sui muri di casa: corpo a esse, dita coi cuscinetti, coda arricciata."""
    n = 150
    t = np.linspace(0, 1, n)                                              # dal muso alla punta della coda
    piega = 0.60 * np.sin(2 * math.pi * (t * 1.25 + 0.02)) * (0.45 + 0.75 * t) - 6.2 * np.clip((t - 0.74) / 0.26, 0, 1) ** 1.8
    px, pq = -np.cumsum(np.cos(piega)) / n, -np.cumsum(np.sin(piega)) / n  # p = avanti, q = a sinistra del geco
    r = np.interp(t, (0, 0.02, 0.06, 0.10, 0.145, 0.18, 0.23, 0.31, 0.39, 0.45, 0.49, 0.54, 0.62, 0.75, 0.9, 1),
                  (0.018, 0.031, 0.051, 0.060, 0.047, 0.040, 0.052, 0.066, 0.058, 0.042, 0.030, 0.035, 0.030, 0.019, 0.011, 0.005))
    r = np.convolve(np.pad(r, 3, mode="edge"), np.ones(7) / 7, mode="valid")

    def posto_(tt, di_lato, avanti=0.0):
        """Un punto accanto alla schiena, all'altezza tt."""
        k = min(n - 1, int(tt * n))
        c, s_ = math.cos(piega[k]), math.sin(piega[k])
        return px[k] + c * avanti - s_ * di_lato, pq[k] + s_ * avanti + c * di_lato
    zampe = []
    for tt, verso, gomito, mano, dita in ((0.215, 1, (0.045, 0.115), (0.155, 0.125), 0.10), (0.215, -1, (-0.060, 0.105), (0.020, 0.170), 0.75),
                                          (0.435, 1, (0.060, 0.115), (-0.050, 0.165), 2.00), (0.435, -1, (0.095, 0.095), (0.085, 0.185), 1.05)):
        zampe.append((posto_(tt, 0.02 * verso), posto_(tt, gomito[1] * verso, gomito[0]), posto_(tt, mano[1] * verso, mano[0]),
                      piega[int(tt * n)] + dita * verso, tt > 0.3))
    # quanto è grande: più che si può fra le ruote, sotto i vetri
    a0, a1 = l.asse_ant + 1.22 * l.raggio, l.asse_post - 1.22 * l.raggio
    b0 = l.sotto_porta + 0.03
    b1 = float(np.interp((a0 + a1) / 2, l.ys, l.spalla)) - 0.035
    sale = 0.36
    c, s_ = math.cos(sale), math.sin(sale)
    tutti = np.array([(q, w) for q, w in zip(px, pq)] + [(m[0] + 0.075 * math.cos(g), m[1] + 0.075 * math.sin(g)) for _, _, m, g, _ in zampe] + [m for _, _, m, _, _ in zampe])
    gy, gz = -(tutti[:, 0] * c - tutti[:, 1] * s_), tutti[:, 0] * s_ + tutti[:, 1] * c       # avanti = verso il muso dell'auto
    k = min((b1 - b0) / (np.ptp(gz) + 0.03), (a1 - a0) / (np.ptp(gy) + 0.03), 1.25)
    v0, w0 = (a0 + a1) / 2 - k * (gy.min() + gy.max()) / 2, (b0 + b1) / 2 - k * (gz.min() + gz.max()) / 2
    e, f = -(y - v0) / k, (z - w0) / k
    p, q = e * c + f * s_, -e * s_ + f * c

    def fondi(a, b, m=0.022):                                             # unione morbida: la zampa nasce dal corpo
        h = np.clip(0.5 + (a - b) / (2 * m), 0, 1)
        return a * h + b * (1 - h) + m * h * (1 - h)
    d = np.full(y.shape, -9.0)
    for i in range(n):
        d = np.maximum(d, r[i] - np.hypot(p - px[i], q - pq[i]))
    occhi = [posto_(0.088, lato * 0.049) for lato in (1, -1)]
    for o in occhi:
        d = fondi(d, 0.021 - np.hypot(p - o[0], q - o[1]), 0.008)
    piedi = np.full(y.shape, -9.0)
    for spalla_, gomito, mano, g, dietro in zampe:
        w = (0.032, 0.025, 0.016) if dietro else (0.027, 0.020, 0.014)
        d = fondi(d, np.maximum(tratto(p, q, [spalla_, gomito], w[0], w[1]), tratto(p, q, [gomito, mano], w[1], w[2])))
        piedi = np.maximum(piedi, 0.021 - np.hypot(p - mano[0], q - mano[1]))
        for j in range(-2, 3):
            lungo = 0.070 - 0.006 * abs(j)
            dito = (mano[0] + lungo * math.cos(g + 0.55 * j), mano[1] + lungo * math.sin(g + 0.55 * j))
            piedi = np.maximum(piedi, np.maximum(tratto(p, q, [mano, dito], 0.0095, 0.0075), 0.0150 - np.hypot(p - dito[0], q - dito[1])))
    d = fondi(d, piedi, 0.006)
    # il disegno della schiena: macchie in fila, anelli sulla coda, occhi con la pupilla a fessura
    macchie = np.full(y.shape, -9.0)
    for i, tt in enumerate(np.linspace(0.185, 0.455, 7)):
        for lato in (1, -1):
            o = posto_(tt + 0.010 * lato, lato * 0.52 * float(np.interp(tt, t, r)))
            macchie = np.maximum(macchie, (0.0125 if i % 2 else 0.0095) - np.hypot(p - o[0], q - o[1]))
    for tt in (0.53, 0.59, 0.65, 0.71, 0.77):
        w = 0.72 * float(np.interp(tt, t, r))
        macchie = np.maximum(macchie, tratto(p, q, [posto_(tt, -w, -0.008), posto_(tt, 0, 0.004), posto_(tt, w, -0.008)], 0.0062))
    for o in occhi:
        g = piega[int(0.088 * n)]
        u, v = (p - o[0]) * math.cos(g) + (q - o[1]) * math.sin(g), -(p - o[0]) * math.sin(g) + (q - o[1]) * math.cos(g)
        macchie = np.maximum(macchie, np.minimum(0.0155 - np.hypot(u, v), np.maximum(np.abs(v) - 0.0042, np.abs(u) - 0.011)))
    return {"lato": [d * k, macchie * k]}


# auto con una modanatura nera proprio dove correrebbero le righe: di quanto alzarle (m)
SOPRA_MODANATURA = {"436": 0.12, "492": 0.12, "546": 0.12, "412": 0.13, "408": 0.08, "404": 0.08, "406": 0.05}


def settanta(l, y, z):
    """Tre righe anni '70: corrono sulla fiancata e dietro salgono verso il tetto."""
    w, su = 0.050, l.asse_post - 0.9 * l.raggio
    m, k = np.polyfit(*(v[(l.ys > l.asse_ant) & (l.ys < l.asse_post)] for v in (l.ys, l.spalla)), 1)
    base = l.sotto_porta + 0.42 * (m * su + k - l.sotto_porta) + SOPRA_MODANATURA.get(l.auto.id, 0)
    r = 0.42                                                            # raggio della curva
    piega = math.radians(52)
    fuori = np.full(y.shape, -9.0)
    # distanza con segno dall'asse: retta, arco, retta in salita
    cy, cz = su, base + r
    ang = np.arctan2(y - cy, cz - z)
    py, pz = cy + r * math.sin(piega), cz - r * math.cos(piega)
    sale = -(y - py) * math.sin(piega) + (z - pz) * math.cos(piega)
    lontano = (y - py) * math.cos(piega) + (z - pz) * math.sin(piega) > 0
    o = np.where(y < su, z - base, np.where(lontano & (y > su), sale, np.where((ang >= 0) & (ang <= piega + 0.02) & (z < cz), r - np.hypot(y - cy, z - cz), fuori)))
    riga = lambda c0: w * 0.44 - np.abs(o - c0)
    davanti = y - l.asse_ant - 0.8 * l.raggio                         # partono dalla ruota: sui musi tondi si storcerebbero
    return {"lato": [np.minimum(np.maximum(riga(w), riga(-w)), davanti), np.minimum(riga(0), davanti)]}


def mimetico(l, y, z, yy, x):
    """Mimetico da bosco: chiazze larghe coi bordi frastagliati. Il disegno gira tutta l'auto senza salti: fianco sinistro, cofano e tetto, fianco destro."""
    caso = np.random.default_rng(int(l.auto.id))

    def nuvola(quanta):
        onde_ = [(k * caso.uniform(0.75, 1.3), math.pi * (i + caso.uniform(0, 1)) / m, caso.uniform(0, 2 * math.pi), amp / math.sqrt(m))
                 for k, m, amp in ((8.0, 9, 1.0), (17, 9, 0.62), (36, 11, 0.30), (70, 11, 0.13)) for i in range(m)]

        def campo(a, b):
            v, ga, gb = (np.zeros(a.shape) for _ in range(3))
            for k, dove, fase, amp in onde_:
                ka, kb = 0.72 * k * math.cos(dove), 1.2 * k * math.sin(dove)        # chiazze un po' coricate
                arg = ka * a + kb * b + fase
                v += amp * np.sin(arg)
                ga += amp * ka * np.cos(arg)
                gb += amp * kb * np.cos(arg)
            return v, np.hypot(ga, gb)
        prova_ = campo(*np.meshgrid(np.linspace(0, 6, 160), np.linspace(0, 5, 130)))[0]
        soglia = np.quantile(prova_, 1 - quanta)                             # la stessa parte di lamiera su ogni auto
        return lambda a, b: (lambda v, g: (v - soglia) / np.maximum(5.0, g))(*campo(a, b))
    due, tre = nuvola(0.42), nuvola(0.25)
    su = float(np.interp((l.asse_ant + l.asse_post) / 2, l.ys, l.spalla))
    destra = 2 * su + 2 * l.mezza - z                                        # giù per il fianco destro
    sopra = su + l.mezza - x
    return {"lato": [due(y, z), tre(y, z), due(y, destra), tre(y, destra)], "alto": [due(yy, sopra), tre(yy, sopra)]}


def graffi(l, y, z):
    """Quattro unghiate di traverso sulla fiancata."""
    a, su = l.sotto_porta + 0.03, float(np.interp((l.asse_ant + l.asse_post) / 2, l.ys, l.spalla)) - 0.02
    h, mezzo = su - a, (l.asse_ant + l.asse_post) / 2 - 0.05
    d = np.full(y.shape, -9.0)
    for k, (scende, sale) in enumerate(((0.80, 0.06), (1.0, 0.0), (0.94, 0.02), (0.72, 0.10))):
        t = np.linspace(0, 1, 24)
        q = np.c_[mezzo + (k - 1.5) * 0.52 * h - 0.62 * h + 1.30 * h * (sale + (scende - sale) * t), su - h * (sale + (scende - sale) * t) + 0.10 * h * np.sin(math.pi * t)]
        n = np.gradient(q, axis=0)
        n = np.c_[-n[:, 1], n[:, 0]] / np.hypot(n[:, 0], n[:, 1])[:, None]
        w = (0.105 * h * t ** 0.35 * (1 - t) ** 0.8 * (1 + 0.16 * np.sin(31 * t + 2 * k)))[:, None]      # larga dove entra, sottile dove esce
        d = np.maximum(d, poligono(y, z, list(map(tuple, q + n * w)) + list(map(tuple, (q - n * w * 0.8)[::-1]))))
    return {"lato": [d]}


def tribale(l, y, z):
    """Lame curve incrociate, come sul tuning dei primi anni Duemila."""
    a, h = l.sotto_porta + 0.03, float(np.interp((l.asse_ant + l.asse_post) / 2, l.ys, l.spalla)) - l.sotto_porta - 0.03
    da, lungo = l.asse_ant + 1.2 * l.raggio, l.asse_post - l.asse_ant - 0.9 * l.raggio
    d = np.full(y.shape, -9.0)

    def lama(p0, p1, p2, p3, grossa, taglio=0.0):
        nonlocal d
        q = bezier(p0, p1, p2, p3, 22)
        q = np.c_[da + q[:, 0] * lungo, a + q[:, 1] * h]
        t = np.linspace(0, 1, 22)
        n = np.gradient(q, axis=0)
        n = np.c_[-n[:, 1], n[:, 0]] / np.maximum(1e-9, np.hypot(n[:, 0], n[:, 1]))[:, None]
        w = grossa * h * (t ** 0.55) * (1 - t) ** 0.9 * 2.1
        nuova = poligono(y, z, list(map(tuple, q + n * w[:, None])) + list(map(tuple, (q - n * w[:, None] * 0.35)[::-1])))
        d = np.maximum(np.minimum(d, -nuova - 0.011), nuova)
    lama((0.00, 0.40), (0.25, 0.95), (0.60, 0.95), (1.05, 0.72), 0.11)
    lama((0.02, 0.62), (0.22, 0.05), (0.55, 0.05), (0.98, 0.40), 0.11)
    lama((0.20, 0.20), (0.34, 0.62), (0.58, 0.72), (0.88, 0.56), 0.085)
    lama((0.10, 0.75), (0.16, 1.02), (0.28, 1.08), (0.46, 1.02), 0.06)
    lama((0.14, 0.22), (0.20, -0.02), (0.34, -0.04), (0.50, 0.02), 0.06)
    lama((0.52, 0.86), (0.62, 0.62), (0.78, 0.98), (1.18, 0.98), 0.06)
    lama((0.46, 0.14), (0.58, 0.36), (0.74, 0.08), (1.00, 0.16), 0.055)
    return {"lato": [d]}


NO = {"541": ("tetto",), "425": ("filetto",), "412": ("sole", "geco"), "429": ("sole",), "427": ("ragnatela",),   # motore dietro: il tetto finirebbe sulla coda; furgone: la riga s'inarca; cofano a gradino
      **{i: ("geco",) for i in ("404", "406", "408", "436", "492")}}                                                  # la modanatura nera lo taglierebbe a metà
ABBASTANZA = {"fascia_bassa": 0.5, "cofano": 0.4}       # metri quadri: sotto, il disegno quasi non si vede (plastica nera, cofano corto)
CORSA_D_EPOCA = {"401", "402", "474", "546", "547"}      # d'epoca, ma le strisce le hanno portate davvero
#           nome            sagoma          vista     solo fianchi  filetto chiaro lungo il bordo (metri)
DISEGNI = {"tetto": (tetto, "lato", False, 0.0),
           "due_toni": (due_toni, "lato", False, 0.010),
           "fascia_bassa": (fascia_bassa, "lato", False, 0.007),
           "filetto": (filetto, "lato", True, 0.0),
           "banda": (banda, "lato", True, 0.0),
           "strisce": (strisce, "alto", False, 0.0),
           "striscia_storta": (striscia_storta, "alto", False, 0.0),
           "cofano": (cofano, "alto", False, 0.0)}
NERO, ORO, LUCE = (28, 28, 34), (250, 196, 40), (255, 226, 120)
S, F, A = vernici_officina.LATO, vernici_officina.SOLO_FIANCHI, vernici_officina.ALTO | vernici_officina.SOLO_SOPRA
#            nome          fogli      segni   filetto  terzo colore
GRAFICHE = {"fiamme": (fiamme, S | F | A, 0.0, ORO),
            "onde": (onde, S, 0.0, CALCE),
            "numero": (numero, S | F | A, 0.0, CALCE),
            "taranta": (taranta, A, 0.0, CALCE),
            "luminarie": (luminarie, S | F, 0.0, LUCE),
            "scacchi": (scacchi, S | F, 0.0, CALCE),
            "saetta": (saetta, S | F, 0.014, CALCE),
            "sole": (sole, A, 0.0, ORO),
            "polpo": (polpo, A, 0.0, CALCE),
            "rosone": (rosone, A, 0.0, ORO),
            "ragnatela": (ragnatela, A, 0.0, CALCE),
            "stella": (stella, S | F | A, 0.0, CALCE),
            "fichi": (fichi, S | F, 0.0, (196, 44, 70)),
            "ulivo": (ulivo, S | F, 0.0, (122, 78, 138)),
            "geco": (geco, S | F, 0.0, ORO),
            "settanta": (settanta, S | F, 0.0, (232, 122, 36)),
            "mimetico": (mimetico, S | F | A | vernici_officina.GIRA, 0.0, (52, 46, 38)),
            "graffi": (graffi, S | F, 0.0, CALCE),
            "tribale": (tribale, S | F, 0.0, CALCE)}


def scelti(auto):
    """I disegni che stanno bene a quest'auto, dal più adatto."""
    if tuning.di_servizio(auto.id):
        return []
    tema, forma, g = auto.tema(), auto.forma(), auto.grinta()[0]
    if tema == "epoca":
        nomi = ["due_toni", "tetto", "fascia_bassa"] + (["strisce"] if g >= 0 or auto.id in CORSA_D_EPOCA else [])
    elif tema == "fuoristrada":
        nomi = ["tetto", "fascia_bassa", "cofano"]
    elif tema == "famiglia":
        nomi = ["fascia_bassa", "tetto", "filetto"]
    elif tema == "elegante":
        nomi = ["due_toni", "fascia_bassa", "filetto"]
    elif tuning.DATI[auto.id]["classe"] == "supercar":
        nomi = ["strisce", "striscia_storta", "banda"]
    else:
        nomi = ["strisce", "tetto", "striscia_storta", "banda", "cofano"]
    l = Linee(auto)
    return [n for n in nomi if n not in NO.get(auto.id, ()) and not (n == "tetto" and forma == "aperta") and area(l, n) > ABBASTANZA.get(n, 0)]


SUL_COFANO = ("taranta", "sole", "polpo", "rosone", "ragnatela")
IN_VENDITA = ("numero", "scacchi", "saetta", "onde", "taranta", "luminarie", "fiamme",
              "stella", "graffi", "settanta", "ragnatela", "sole", "geco", "polpo", "ulivo", "tribale", "rosone", "fichi", "mimetico")      # le grafiche approvate: solo queste vanno nel gioco


def grafiche(auto):
    """Le grafiche che stanno bene a quest'auto, dalla più adatta. Alle eleganti solo le luminarie: il resto le renderebbe ridicole."""
    if tuning.di_servizio(auto.id):
        return []
    tema = auto.tema()
    nomi = {"epoca": ["numero", "fiamme", "luminarie", "settanta", "sole", "rosone", "fichi", "ulivo"],
            "fuoristrada": ["onde", "taranta", "saetta", "mimetico", "stella", "polpo", "fichi", "geco"],
            "famiglia": ["onde", "luminarie", "settanta", "sole", "fichi", "ulivo", "geco"],
            "elegante": ["luminarie", "rosone", "ulivo"]}.get(tema)
    if nomi is None:
        nomi = ["fiamme", "saetta", "scacchi", "numero", "taranta", "tribale", "graffi", "ragnatela"]
        if tuning.DATI[auto.id]["classe"] != "supercar":
            nomi += ["onde", "polpo", "sole", "geco", "settanta"]
    if any(n in SUL_COFANO for n in nomi):                             # una figura sul cofano vuole un cofano lungo e senza buchi
        l = Linee(auto)
        cy, s = posto_taranta(l)
        if s < 0.45 or lamiera_libera(l, cy, 0.42 * s) < 0.95:
            nomi = [n for n in nomi if n not in SUL_COFANO]
    return [n for n in nomi if n not in NO.get(auto.id, ())]


def sagoma(l, nome):
    """L'immagine della sagoma, valori 0-1: righe = altezza dal basso (vista di lato) o x crescente (dall'alto)."""
    f, vista, _, _ = DISEGNI[nome]
    altra = np.linspace(0, l.z1, ALTO) if vista == "lato" else np.linspace(-l.mezza - 0.05, l.mezza + 0.05, LARGO)
    y, q = np.meshgrid(l.ys, altra)
    return np.clip(0.5 + f(l, y, q) / (2 * SFUMA), 0, 1)


def area(l, nome):
    """Metri quadri di lamiera, vista da fuori, che il disegno colora."""
    s, (_, vista, fianchi, _), tot = sagoma(l, nome), DISEGNI[nome], 0.0
    for n in ("Scocca", "ParaurtiAnt", "ParaurtiPost", "Porta0", "Porta1"):
        if n not in l.auto.pezzi:
            continue
        o = l.auto.pezzi[n]
        for p in o.data.polygons:
            m = o.material_slots[p.material_index].material
            if not m or not m.name.startswith(tuning.VERNICE):
                continue
            c, d = o.matrix_world @ p.center, (o.matrix_world.to_3x3() @ p.normal).normalized()
            fuori = Vector((c.x - l.mezzo, 0, c.z - 0.5))
            if d.z < -0.5 or d.dot(fuori) < 0 or (fianchi and abs(d.x) < 0.6):      # il sotto e i bordi interni non contano
                continue
            a = (c.y - l.y0) / (l.y1 - l.y0)
            b = c.z / l.z1 if vista == "lato" else (c.x - l.mezzo + l.mezza + 0.05) / (2 * l.mezza + 0.1)
            if s[min(s.shape[0] - 1, max(0, int(b * s.shape[0]))), min(LUNGO - 1, max(0, int(a * LUNGO)))] > 0.5:
                tot += p.area * o.matrix_world.to_scale().x ** 2
    return tot


def fogli(l, nome):
    """Il disegno come lo vuole il gioco: fogli di lato e dall'alto (valori 0-1), segni, filetto in metri, terzo colore."""
    if nome in DISEGNI:
        _, vista, fianchi, riga = DISEGNI[nome]
        s = [sagoma(l, nome)]
        return {"lato": s if vista == "lato" else [], "alto": s if vista == "alto" else [], "riga": riga, "terzo": CALCE,
                "segni": (vernici_officina.LATO if vista == "lato" else vernici_officina.ALTO) | (vernici_officina.SOLO_FIANCHI if fianchi else 0)}
    f, segni, riga, terzo = GRAFICHE[nome]
    y, z = np.meshgrid(l.ys, np.linspace(0, l.z1, ALTO))
    yy, x = np.meshgrid(l.ys, np.linspace(-l.mezza - 0.05, l.mezza + 0.05, LARGO))
    servono = ([y, z] if segni & vernici_officina.LATO else []) + ([yy, x] if segni & vernici_officina.ALTO else [])
    d = f(l, *servono)
    netto = lambda ff: [np.clip(0.5 + q / (2 * SFUMA), 0, 1) for q in ff]
    return {"lato": netto(d.get("lato", [])), "alto": netto(d.get("alto", [])), "riga": riga, "terzo": terzo, "segni": segni}


def vernicia(l, nome, uno, due):
    """Il materiale "vernice" dell'auto col disegno: gli stessi conti di Verniciatura.cginc, coi nodi di Blender."""
    d = fogli(l, nome)

    def immagine(ff, quale):
        px = np.zeros((*ff[0].shape, 4), dtype=np.float32)
        strati = ff if len(ff) > 1 else [ff[0], np.zeros_like(ff[0])]
        strati = strati if len(strati) == 4 else strati * 2
        out = []
        for k in range(2):                      # un'immagine per fianco: l'alfa in Blender dà noie
            im = bpy.data.images.new(f"{quale}{k}_{nome}", px.shape[1], px.shape[0], float_buffer=True, is_data=True)
            px[..., 0], px[..., 1], px[..., 3] = strati[2 * k], strati[2 * k + 1], 1
            im.pixels.foreach_set(px.ravel())
            out.append(im)
        return out
    lato = immagine(d["lato"], "lato") if d["lato"] else None
    alto = immagine(d["alto"], "alto") if d["alto"] else None
    chiaro = tuple((c / 255 / 12.92) if c < 11 else ((c / 255 + 0.055) / 1.055) ** 2.4 for c in d["terzo"])
    fine, riga = 0.0015 / (2 * SFUMA), d["riga"] / (2 * SFUMA)
    for m in bpy.data.materials:
        if not (m.name.startswith(tuning.VERNICE) and m.use_nodes):
            continue
        nt = m.node_tree
        nodo = lambda tipo, **k: _nodo(nt, tipo, **k)

        def conto(op, *vv):
            n = nodo("Math", operation=op)
            for k, v in enumerate(vv):
                if isinstance(v, (int, float)):
                    n.inputs[k].default_value = v
                else:
                    nt.links.new(v, n.inputs[k])
            return n.outputs[0]

        def passo(v, bordo):
            r = nodo("MapRange")
            r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = bordo - fine, bordo + fine
            nt.links.new(v, r.inputs["Value"])
            return r.outputs[0]

        def scala(uscita, a, z):
            r = nodo("MapRange", clamp=False)
            r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = a, z
            nt.links.new(uscita, r.inputs["Value"])
            return r.outputs[0]

        def leggi(im, u, v):
            com, tex, sep = nodo("CombineXYZ"), nodo("TexImage"), nodo("SeparateColor")
            tex.image, tex.extension, tex.interpolation = im, "EXTEND", "Linear"
            nt.links.new(u, com.inputs[0])
            nt.links.new(v, com.inputs[1])
            nt.links.new(com.outputs[0], tex.inputs[0])
            nt.links.new(tex.outputs[0], sep.inputs[0])
            return sep.outputs[0], sep.outputs[1]
        b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Roughness"].default_value = 0.35
        geo, sep, sn = nodo("NewGeometry"), nodo("SeparateXYZ"), nodo("SeparateXYZ")
        nt.links.new(geo.outputs["Position"], sep.inputs[0])
        nt.links.new(geo.outputs["Normal"], sn.inputs[0])
        fianco_ = conto("MULTIPLY", conto("GREATER_THAN", conto("ABSOLUTE", sn.outputs[0]), 0.6),
                        conto("GREATER_THAN", conto("ABSOLUTE", conto("SUBTRACT", sep.outputs["X"], l.mezzo)), 0.3))
        lungo = girato = scala(sep.outputs["Y"], l.y0, l.y1)
        testa, vestito = 0, fianco_
        if d["segni"] & vernici_officina.GIRA:
            testa = conto("MULTIPLY", conto("SUBTRACT", 1, fianco_), conto("LESS_THAN", conto("ABSOLUTE", sn.outputs[2]), 0.6))
            verso = conto("SUBTRACT", conto("MULTIPLY", conto("LESS_THAN", sep.outputs["Y"], (l.asse_ant + l.asse_post) / 2), 2), 1)
            dentro = conto("DIVIDE", conto("SUBTRACT", l.mezzo + l.mezza + 0.05, sep.outputs["X"]), l.y1 - l.y0)
            girato = conto("ADD", lungo, conto("MULTIPLY", conto("MULTIPLY", testa, verso), dentro))
            vestito = conto("MAXIMUM", fianco_, testa)
        uno_, due_, filo_ = [], [], []
        if lato:
            v = scala(sep.outputs["Z"], 0, l.z1)
            sin, des = leggi(lato[0], girato, v), leggi(lato[1], girato, v)
            a_destra = conto("MULTIPLY", conto("LESS_THAN", sep.outputs["X"], l.mezzo), conto("SUBTRACT", 1, testa))
            r, g = (conto("ADD", conto("MULTIPLY", p, conto("SUBTRACT", 1, a_destra)), conto("MULTIPLY", q, a_destra)) for p, q in zip(sin, des))
            peso = vestito if d["segni"] & vernici_officina.SOLO_FIANCHI else 1
            uno_.append(conto("MULTIPLY", passo(r, 0.5), peso))
            due_.append(conto("MULTIPLY", passo(g, 0.5), peso))
            filo_.append(conto("MULTIPLY", passo(r, 0.5 - riga), peso))
        if alto:
            r, g = leggi(alto[0], lungo, scala(sep.outputs["X"], l.mezzo - l.mezza - 0.05, l.mezzo + l.mezza + 0.05))
            peso = conto("SUBTRACT", 1, vestito) if d["segni"] & vernici_officina.SOLO_SOPRA else 1
            uno_.append(conto("MULTIPLY", passo(r, 0.5), peso))
            due_.append(conto("MULTIPLY", passo(g, 0.5), peso))
            filo_.append(conto("MULTIPLY", passo(r, 0.5 - riga), peso))
        unisci = lambda vv: vv[0] if len(vv) == 1 else conto("MAXIMUM", *vv)

        def sopra(sotto, quanto, col):
            mix = nodo("Mix", data_type="RGBA")
            if isinstance(sotto, tuple):
                mix.inputs[6].default_value = (*sotto, 1)
            else:
                nt.links.new(sotto, mix.inputs[6])
            mix.inputs[7].default_value = (*col, 1)
            nt.links.new(quanto, mix.inputs[0])
            return mix.outputs[2]
        colore = sopra(uno, unisci(filo_), chiaro) if riga else uno
        colore = sopra(sopra(colore, unisci(uno_), due), unisci(due_), chiaro)
        nt.links.new(colore, b.inputs["Base Color"])


def per_il_gioco(l, nome):
    """Un disegno nel formato di Tools/vernici_officina.py."""
    d = fogli(l, nome)
    numeri = lambda ff: [np.round(f * 255).astype(np.uint8).tobytes() for f in ff]
    return {"nome": nome, "segni": d["segni"], "riga": d["riga"] / (2 * SFUMA), "terzo": d["terzo"], "lato": numeri(d["lato"]), "alto": numeri(d["alto"])}


def posto(l):
    """Dal centro delle ruote, nelle coordinate del gioco, ai fogli (il primo e l'ultimo punto cadono a metà del loro quadretto)."""
    c = sum((l.auto.pezzi[f"Ruota{k}"].matrix_world.translation for k in range(4)), Vector()) / 4

    def retta(q, m, punti):
        return ((q * (punti - 1) + 0.5) / punti, m * (punti - 1) / punti)
    lungo, largo = l.y1 - l.y0, 2 * l.mezza + 0.1
    return (*retta((c.y - l.y0) / lungo, -1 / lungo, LUNGO), *retta(c.z / l.z1, 1 / l.z1, ALTO), *retta((c.x - l.mezzo + largo / 2) / largo, -1 / largo, LARGO))


def esporta(ids):
    for i in ids:
        auto = tuning.Auto(i)
        nomi = scelti(auto) + [n for n in grafiche(auto) if n in IN_VENDITA]
        if not nomi:
            continue
        l = Linee(auto)
        path = os.path.join(vernici_officina.USCITA, i + ".bytes")
        os.makedirs(vernici_officina.USCITA, exist_ok=True)
        vernici_officina.scrivi(path, veicoli_lontani.impronta(os.path.join(tuning.VEICOLI, i + ".fbx")), posto(l), LUNGO, ALTO, [per_il_gioco(l, n) for n in nomi])
        veicoli_lontani.scrivi_meta(path)
        print("ESPORTA", i, *nomi, os.path.getsize(path) // 1024, "KB", flush=True)
    veicoli_lontani.scrivi_meta(vernici_officina.USCITA)


def _nodo(nt, tipo, **k):
    n = nt.nodes.new("ShaderNode" + tipo)
    for a, v in k.items():
        setattr(n, a, v)
    return n


def main():
    arg = sys.argv[sys.argv.index("--") + 1:]
    if arg[0] == "misure":
        for i in arg[1:]:
            l = Linee(tuning.Auto(i))
            print("MISURE", i, f"mezzo {l.mezzo:.2f} vetro {l.vetro_ant:.2f} (base {l.base_vetro:.2f}) tetto fino a {l.tetto_fine:.2f} di {l.y1:.2f} | cintura {l.cint[0]:.2f}..{l.cint[-1]:.2f}"
                  f" spalla {l.spalla[20]:.2f} {l.spalla[LUNGO // 2]:.2f} {l.spalla[-20]:.2f} | assi {l.asse_ant:.2f} {l.asse_post:.2f} raggio {l.raggio:.2f} porta {l.sotto_porta:.2f}")
    elif arg[0] == "esporta":
        esporta(arg[1:] or [r["id"] for r in json.load(open(tuning.SCELTE, encoding="utf-8")) if not tuning.di_servizio(r["id"])])
    elif arg[0] == "render":
        cartella, nome, ident = arg[1:4]
        uno, due = (tuple(float(c) for c in a.split(",")) for a in arg[4:6])
        auto = tuning.Auto(ident)
        vernicia(Linee(auto), nome, uno, due)
        viste = [v for v in ("dietro", "fianco", "davanti") if v in arg] or ("davanti",)
        tuning.render(auto, os.path.join(cartella, f"{nome}_{ident}"), None, None, viste)


if __name__ == "__main__":
    main()
