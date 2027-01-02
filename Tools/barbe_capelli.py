# Barbe e capigliature di Uccio, per il barbiere. Tutto fatto qui, pelo per pelo, sulla sua testa: niente pezzi di altre teste.
# Uso: blender -b --python Tools/barbe_capelli.py -- [--fuori <cartella>] [--solo capelli_ricci,barba_piena,base] (senza --solo: tutto, circa 3 minuti)
#   Poi Tools/anteprima_barbe.py per guardarli. Serve git lfs pull --include="Assets/Salento/Resources/Salento/Personaggi/uccio*.fbx"
# Che cosa scrive (in Modelli/barbiere):
#   viso_rasato.png      la faccia di Uccio senza capelli e senza barba, stesso disegno di m027_head_color.png
#   cranio.json          di quanto si spostano i punti della testa quando i capelli non ci sono più (il modello ha il loro volume dentro)
#                        "vestiti": quanto è spostata la testa in ogni vestito; lo stesso scarto va dato al cranio E alle ciocche
#   ciocche.png          il foglio con la trasparenza, uno per tutti i pezzi
#   capelli_<id>.png/.fbx, barba_<id>.png/.fbx    il velo di peli da stendere sul viso rasato, e le ciocche (chi è rasato non ha l'FBX)
# Come si mette insieme: testa col cranio spostato + viso rasato + velo dei capelli + velo della barba; le ciocche si attaccano all'osso DEF-head.
#   Ogni taglio va con ogni barba. Le ciocche delle barbe hanno le stesse forme del viso della testa (bocca, smorfie): stesso peso, si muovono insieme.
# Un taglio nuovo: un metodo di Barbiere (verso dei peli, quota sopra la pelle, zona) e una riga in CAPELLI o BARBE.
import bpy, json, math, os, sys
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

QUI = os.path.dirname(os.path.abspath(__file__))
GIOCO = os.path.abspath(os.path.join(QUI, "..", "Assets", "Salento", "Resources", "Salento", "Personaggi"))
N = 1024
rng = np.random.default_rng(7)
LUM = np.array([.2126, .7152, .0722], np.float32)


# ---------- immagini ----------
def leggi_png(f):
    im = bpy.data.images.load(f, check_existing=False); w, h = im.size
    a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
    return a.reshape(h, w, 4)[::-1].copy()


def scrivi_png(f, a):
    h, w = a.shape[:2]
    if a.shape[2] == 3: a = np.dstack([a, np.ones((h, w), np.float32)])
    im = bpy.data.images.new("x", w, h, alpha=True); im.alpha_mode = 'CHANNEL_PACKED'
    im.pixels.foreach_set(np.ascontiguousarray(np.clip(a, 0, 1)[::-1], np.float32).ravel())
    im.filepath_raw = f; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)


def sfoca(m, r):
    r = max(1, int(r)); m = m.astype(np.float32)
    for _ in range(3):
        for asse in (0, 1):
            c = np.cumsum(np.pad(m, [(r + 1, r) if i == asse else (0, 0) for i in range(m.ndim)], mode="edge"), axis=asse, dtype=np.float64)
            n = m.shape[asse]
            m = ((np.take(c, range(2 * r + 1, 2 * r + 1 + n), asse) - np.take(c, range(0, n), asse)) / (2 * r + 1)).astype(np.float32)
    return m


def gradino(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def riempi(a, buono):
    """Riempie dove buono è falso, dal bordo verso dentro: media a scale sempre più larghe, poi lisciata."""
    w = buono.astype(np.float32); livelli = [(a * w[..., None], w)]
    while min(livelli[-1][1].shape) > 2:
        x, y = livelli[-1]
        r = lambda q: (q[0::2, 0::2] + q[1::2, 0::2] + q[0::2, 1::2] + q[1::2, 1::2]) / 4
        livelli.append((r(x), r(y)))
    x, y = livelli[-1]; su = x / np.maximum(y, 1e-6)[..., None]
    for x, y in livelli[-2::-1]:
        su = np.repeat(np.repeat(su, 2, 0), 2, 1); su = sfoca(su, 1)[:x.shape[0], :x.shape[1]]
        k = np.minimum(y, 1)[..., None]; su = np.where(y[..., None] > 1e-4, x / np.maximum(y, 1e-6)[..., None], su) * k + su * (1 - k)
    for r in (24, 12, 6, 3):
        s = sfoca(su, r); su = np.where(buono[..., None], a, s)
    return su


def poligono(punti, n=N):
    """1 dentro il poligono (punti su 1024, dall'alto a sinistra)."""
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) * (1024 / n); d = np.zeros((n, n), bool); p = punti
    for i in range(len(p)):
        (x0, y0), (x1, y1) = p[i - 1], p[i]
        if y0 == y1: continue
        d ^= ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return d


def doppio(punti): return [(1024 - x, y) for x, y in punti[::-1]]


# ---------- la testa ----------
class Testa:
    def __init__(self, file):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.fbx(filepath=file, use_anim=False)
        self.o = o = next(o for o in bpy.data.objects if o.type == 'MESH'); self.a = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
        me = o.data; self.mw = o.matrix_world.copy(); n = len(me.vertices)
        v = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", v); M = np.array(self.mw)
        self.v0 = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
        im = next(i for i, m in enumerate(me.materials) if "head" in m.name)
        uv = me.uv_layers.active.data; self.tri, self.uvt = [], []
        for q in me.polygons:
            if q.material_index != im: continue
            l = list(q.loop_indices)
            for i in range(1, len(l) - 1):
                k = (l[0], l[i], l[i + 1]); self.tri.append([me.loops[j].vertex_index for j in k]); self.uvt.append([(uv[j].uv.x * N, (1 - uv[j].uv.y) * N) for j in k])
        self.tri = np.array(self.tri); self.uvt = np.array(self.uvt, np.float32)
        self.corpo = [list(q.vertices) for q in me.polygons if q.material_index != im]
        self.vicini = {}
        for a, b, c in self.tri:
            for i, j in ((a, b), (b, c), (c, a)): self.vicini.setdefault(i, set()).add(j); self.vicini.setdefault(j, set()).add(i)
        self.uvv = np.zeros((n, 2), np.float32); self.uvv[self.tri.ravel()] = self.uvt.reshape(-1, 2)      # un angolo qualsiasi
        self.raster()

    def normali(self, v):
        n = np.zeros_like(v); f = np.cross(v[self.tri[:, 1]] - v[self.tri[:, 0]], v[self.tri[:, 2]] - v[self.tri[:, 0]])
        for i in range(3): np.add.at(n, self.tri[:, i], f)
        return n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]

    def raster(self):
        """Per ogni pixel del disegno: triangolo e pesi, così qualunque forma della testa diventa una mappa."""
        self.chi = np.full((N, N), -1, np.int32); self.bar = np.zeros((N, N, 3), np.float32)
        for k, (A, B, D) in enumerate(self.uvt):
            x0, y0 = np.maximum(np.floor(np.min((A, B, D), 0)).astype(int) - 1, 0); x1, y1 = np.minimum(np.ceil(np.max((A, B, D), 0)).astype(int) + 2, N)
            if x1 <= x0 or y1 <= y0: continue
            Y, X = np.mgrid[y0:y1, x0:x1]; X = X + .5; Y = Y + .5
            d = (B[0] - A[0]) * (D[1] - A[1]) - (B[1] - A[1]) * (D[0] - A[0])
            if abs(d) < 1e-9: continue
            u = ((X - A[0]) * (D[1] - A[1]) - (Y - A[1]) * (D[0] - A[0])) / d; w = ((B[0] - A[0]) * (Y - A[1]) - (B[1] - A[1]) * (X - A[0])) / d
            s = (u >= -1e-4) & (w >= -1e-4) & (u + w <= 1.0001)
            self.chi[y0:y1, x0:x1][s] = k; self.bar[y0:y1, x0:x1][s] = np.stack([1 - u - w, u, w], -1)[s]
        self.vale = self.chi >= 0

    def mappa(self, per_vertice):
        """Un valore per vertice steso sul disegno."""
        return (per_vertice[self.tri[self.chi]] * self.bar[..., None]).sum(2) * self.vale[..., None]

    def prendi(self, m, i=None):
        """Il contrario: il valore di una mappa su ogni vertice."""
        p = np.clip(self.uvv if i is None else self.uvv[i], 0, N - 1).astype(int); return m[p[:, 1], p[:, 0]]


# la linea dei capelli, metà destra del disegno (occhi a 440 e 584, orecchie a 250 e 774)
LINEA = [(512, 126), (560, 133), (612, 146), (640, 158), (655, 190), (668, 230), (690, 275), (706, 310), (708, 352), (730, 356), (738, 318), (758, 300), (796, 302), (824, 332),
         (836, 385), (852, 428), (890, 448), (960, 458), (1040, 462), (1040, -20), (512, -20)]
# quello che oggi è coperto dai capelli dipinti, con basette, ciuffi e peli sul collo
VECCHI = [(512, 152), (560, 168), (600, 184), (624, 190), (638, 240), (662, 292), (684, 400), (700, 440), (728, 442), (731, 370), (730, 345), (737, 321), (751, 311), (775, 307), (795, 315), (807, 330),
          (818, 350), (822, 372), (834, 390), (842, 420), (850, 505), (910, 545), (1040, 568), (1040, -20), (512, -20)]
CIUFFO_SX = [(150, 366), (200, 366), (206, 396), (216, 425), (206, 480), (190, 520), (150, 520)]      # il ciuffo dipinto dietro un orecchio solo
ORECCHIO = [(732, 345), (738, 322), (752, 312), (775, 308), (795, 316), (806, 330), (817, 350), (821, 368), (812, 395), (790, 418), (765, 425), (747, 418), (740, 390), (733, 370)]


def dentro_due(p): return poligono(p) | poligono(doppio(p))


def orecchie(): return dentro_due(ORECCHIO)


def grana(pelle, x0, y0, x1, y1, lato=40):
    """La grana della pelle presa da un riquadro pulito e stesa dappertutto a pezzetti sfumati."""
    q = pelle[y0:y1, x0:x1]; q = q - sfoca(q, 6); out = np.zeros((N, N, 3), np.float32); tot = np.zeros((N, N, 1), np.float32)
    r = np.linspace(-1, 1, lato); f = ((1 - np.abs(r)) ** .5)[:, None] * ((1 - np.abs(r)) ** .5)[None]; f = (f + .01)[..., None].astype(np.float32)
    for y in range(0, N - lato, lato // 2):
        for x in range(0, N - lato, lato // 2):
            a, b = rng.integers(0, q.shape[0] - lato), rng.integers(0, q.shape[1] - lato); z = q[a:a + lato, b:b + lato]
            if rng.random() < .5: z = z[:, ::-1]
            out[y:y + lato, x:x + lato] += z * f; tot[y:y + lato, x:x + lato] += f * f
    return out / np.sqrt(np.maximum(tot, 1e-6))


def pelle_nuda(t, col):
    """La pelle di Uccio senza capelli né barba: il colore entra dai bordi, la grana è quella della sua fronte."""
    c = col[..., :3]; via = (dentro_due(VECCHI) | poligono(CIUFFO_SX)) & ~orecchie()
    buono = t.vale & ~via & (np.mgrid[0:N, 0:N][0] < 740)
    y = np.mgrid[0:N, 0:N][0]
    sorg = buono & ~((y > 430) & (y < 556) & (sfoca(via.astype(np.float32), 20) > .02))      # i peli sul collo non fanno da sorgente
    lontano = sfoca(orecchie().astype(np.float32), 7) < .02                     # nemmeno l'ombra delle orecchie
    f = riempi(sfoca(c, 2), sorg & lontano); g = grana(c, 430, 184, 600, 238)
    k = sfoca(via.astype(np.float32), 3); k = np.where(orecchie(), 0, np.clip(k * 1.6, 0, 1))[..., None]
    nuda = c * (1 - k) + (sfoca(f, 8) + g) * k
    return nuda, f, g, via


def viso_rasato(t, nuda, g):
    """Via l'ombra della barba: il colore della mandibola torna quello delle guance, senza perdere le forme del mento."""
    zona = poligono([(300, 372), (345, 395), (420, 402), (450, 372), (512, 374), (574, 372), (604, 402), (679, 395), (724, 372), (745, 440), (760, 500), (700, 560), (600, 600), (512, 606), (424, 600), (324, 560), (264, 500), (279, 440)])
    labbra = poligono([(452, 414), (480, 400), (512, 402), (544, 400), (572, 414), (545, 430), (512, 436), (479, 430)])
    k = sfoca(zona.astype(np.float32), 14) * (1 - sfoca(labbra.astype(np.float32), 3))
    pel = nuda.copy(); fuori = t.vale & (sfoca(zona.astype(np.float32), 6) < .01) & (np.mgrid[0:N, 0:N][0] < 740)
    liscio = sfoca(riempi(sfoca(pel, 3), fuori | (labbra & False)), 10)
    largo = sfoca(pel, 16); forma = sfoca(pel @ LUM, 7)[..., None] / np.maximum(sfoca(pel @ LUM, 30)[..., None], .01)      # rilievi dipinti: pieghe, fossetta
    nuovo = liscio * np.clip(forma, .86, 1.1) + g * .8
    return pel * (1 - k[..., None] * .92) + nuovo * k[..., None] * .92


# Il cranio sotto i capelli: raggio dal centro in ogni direzione, misurato su tre teste calve vere (Rocketbox Male_Adult_13 e 14, Business_Male_04).
# A occhio era venuto sproporzionato: nuca 2 cm troppo in fuori e spigolo sulla fronte.
CENTRO_T = np.array([0, .015, 1.70])
RAGGIO = [0.070544, -0.002107, 0.033058, -0.005258, 0.016163, -0.013226, 0.003811, -0.007353, 0.007309, -0.006488, -0.004452, 0.029017,
          7e-06, 0.016692, 0.003087, 0.006707, -0.005645, 0.011368, 0.005252, -0.005611, -0.003792, 0.00847, 0.003144, 0.000203,
          0.004882, -0.010205, 0.00478, 0.000393, 0.007073, 0.002532, -0.000869, 0.001195, -0.00427, -0.009729]


def raggio(d):
    x2, y, z = d[:, 0] ** 2, d[:, 1], d[:, 2]
    return np.stack([x2 ** a * y ** b * z ** c for a in range(3) for b in range(6) for c in range(6) if 2 * a + b + c <= 5], 1) @ np.array(RAGGIO) + .003 * np.sqrt(x2)


def cranio(t):
    """La testa senza il volume dei capelli."""
    v = t.v0.copy(); via = dentro_due(VECCHI) & ~orecchie(); w = t.prendi(sfoca(via.astype(np.float32), 9))
    testa = np.zeros(len(v), bool); testa[t.tri.ravel()] = True; w[~testa] = 0
    w = np.clip(np.where(t.prendi(sfoca(orecchie().astype(np.float32), 2)) > .3, 0, w) * 1.25, 0, 1)
    quanti = np.bincount(t.tri.ravel(), minlength=len(v)); w[v[:, 2] < 1.572] = 0      # il collo resta fermo: lì ogni vestito l'ha tagliato a modo suo
    i = np.where(w > .01)[0]; d = v[i] - CENTRO_T; r = np.linalg.norm(d, axis=1); d /= r[:, None]
    v[i] = CENTRO_T + d * (r + (np.minimum(raggio(d), r + .004) - r) * w[i])[:, None]
    mobili = np.array([i for i in np.where(w > .05)[0] if i in t.vicini]); L = [np.array(sorted(t.vicini[i])) for i in mobili]; k = np.clip(w[mobili] * 2, 0, 1)[:, None]
    for giro in range(10):
        for passo in (.5, -.52): v[mobili] += (np.array([v[q].mean(0) for q in L]) - v[mobili]) * passo * k
    # la nuca: i capelli finivano con un labbro ripiegato; i suoi punti si stendono fra collo e cranio
    nuca = np.array([i for i in np.where(testa & (t.v0[:, 1] < .012) & (t.v0[:, 2] < 1.632) & (t.v0[:, 2] > 1.574) & (np.abs(t.v0[:, 0]) < .062))[0] if i in t.vicini and len(t.vicini[i]) == quanti[i]])      # i punti sull'orlo della pelle restano fermi
    L = [np.array(sorted(t.vicini[i])) for i in nuca]
    for giro in range(150): v[nuca] = np.array([v[q].mean(0) for q in L])
    return v


# ---------- peli dipinti sulla pelle ----------
class Verso:
    """Da un campo di direzioni nello spazio (funzione del punto) agli spostamenti in pixel sul disegno, per metro di pelo."""
    def __init__(self, t, v):
        self.t = t; self.P = t.mappa(v); self.n = t.mappa(t.normali(v)); self.n /= np.maximum(np.linalg.norm(self.n, axis=2), 1e-9)[..., None]
        P = riempi_vicino(self.P, t.vale); self.Jx = np.gradient(sfoca(P, 1), axis=1); self.Jy = np.gradient(sfoca(P, 1), axis=0)
        self.area = np.linalg.norm(np.cross(self.Jx, self.Jy), axis=2) * t.vale

    def pixel(self, flusso):
        D = flusso(self.P); D = D - (D * self.n).sum(2, keepdims=True) * self.n; D /= np.maximum(np.linalg.norm(D, axis=2), 1e-9)[..., None]
        a, b, c = (self.Jx ** 2).sum(2), (self.Jx * self.Jy).sum(2), (self.Jy ** 2).sum(2); e, f = (self.Jx * D).sum(2), (self.Jy * D).sum(2)
        det = np.maximum(a * c - b * b, 1e-16); q = np.stack([(c * e - b * f) / det, (a * f - b * e) / det], -1)
        m = np.linalg.norm(q, axis=2, keepdims=True); return q * np.minimum(1, 6000 / np.maximum(m, 1e-9))


def riempi_vicino(a, buono, giri=12):
    a = a.copy(); b = buono.copy()
    for _ in range(giri):
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            k = ~b & np.roll(b, (dy, dx), (0, 1)); a[k] = np.roll(a, (dy, dx), (0, 1))[k]; b = b | k
    return a


class Strato:
    """Un velo di peli: colore e copertura, a 2048 mentre si disegna e a 1024 quando si usa."""
    def __init__(self, t): self.t = t; self.a = np.zeros((2 * N, 2 * N), np.float32); self.c = np.zeros((2 * N, 2 * N, 3), np.float32)

    def peli(self, verso, flusso, quanti, zona, lungo, tinta, opaco=.9, storto=.25, punta=.35, grosso=1):
        """quanti: peli per cm2; zona: mappa 0..1; lungo: mappa in metri; tinta(t) -> colore (t 0 scuro, 1 chiaro)."""
        p = np.clip(zona, 0, 1) * verso.area; tot = p.sum(); n = int(quanti * tot * 1e4)
        if n < 1: return self
        c = np.cumsum(p.ravel()); i = np.searchsorted(c, rng.random(n) * c[-1]); i = np.minimum(i, N * N - 1); y, x = np.divmod(i, N)
        lu = (lungo if np.ndim(lungo) else np.full((N, N), lungo))[y, x] * rng.uniform(.6, 1.15, n); F = verso.pixel(flusso)
        q = np.stack([x, y], 1) + rng.random((n, 2)); an = rng.normal(0, storto, n); co, si = np.cos(an), np.sin(an)
        curva = rng.normal(0, storto * .8, n); S = int(np.clip(np.percentile(lu, 99) * 2400, 3, 130)); base = rng.random(n); col = tinta(base)
        al = np.zeros_like(self.a); cc = self.c.copy()
        for s in range(S):
            k = s / (S - 1); xi, yi = np.clip(q[:, 0].astype(int), 0, N - 1), np.clip(q[:, 1].astype(int), 0, N - 1)
            vivo = self.t.vale[yi, xi]; X, Y = np.clip((q * 2).astype(int), 0, 2 * N - 1).T
            o = opaco * (1 - gradino(k, 1 - punta, 1.25)); luce = (.82 + .3 * k)
            for g in range(grosso if k < .7 else 1):
                j = np.minimum(X + g, 2 * N - 1); np.maximum.at(al, (Y[vivo], j[vivo]), np.float32(o)); cc[Y[vivo], j[vivo]] = col[vivo] * luce
            d = F[yi, xi]; r = an + curva * k; co, si = np.cos(r)[:, None], np.sin(r)[:, None]
            q = q + (d * co + np.stack([-d[:, 1], d[:, 0]], 1) * si) * (lu / (S - 1))[:, None]
        self.c = np.where(al[..., None] > 0, cc, self.c); self.a = 1 - (1 - self.a) * (1 - al); return self

    def velo(self, zona, colore, quanto):
        """L'ombra dei peli appena sotto la pelle."""
        z = np.repeat(np.repeat(np.clip(zona * quanto, 0, 1), 2, 0), 2, 1); tot = self.a + z * (1 - self.a)
        self.c = np.where(tot[..., None] > 1e-4, (self.c * self.a[..., None] + np.asarray(colore, np.float32) * (z * (1 - self.a))[..., None]) / np.maximum(tot, 1e-4)[..., None], self.c); self.a = tot; return self

    def finito(self):
        m = lambda q: (q[0::2, 0::2] + q[1::2, 0::2] + q[0::2, 1::2] + q[1::2, 1::2]) / 4
        a = m(self.a); c = m(self.c * self.a[..., None]) / np.maximum(a, 1e-4)[..., None]
        pieno = riempi_vicino(np.dstack([c, a]), self.t.vale, 10)       # oltre il bordo del disegno, se no la cucitura dietro la testa si vede
        c, a = pieno[..., :3], pieno[..., 3]; b = a > .02; c = riempi_vicino(c, b, 8)
        return np.dstack([c, a]).astype(np.float32)


def sopra(base, strato):
    a = strato[..., 3:4]; return base[..., :3] * (1 - a) + strato[..., :3] * a


def rampa(col):
    """I castani veri dei capelli di Uccio, dal più scuro al più chiaro."""
    c = col[dentro_due([(x, y) for x, y in LINEA]) & (np.mgrid[0:N, 0:N][0] > 20) & ~orecchie()][:, :3]; c = c[(c @ LUM > .03) & (c @ LUM < .4)]
    c = c[np.argsort(c @ LUM)]; R = np.array([c[int(q * (len(c) - 1)) - 400 if q > .5 else int(q * (len(c) - 1)):][:400].mean(0) for q in np.linspace(.02, .98, 24)])
    return lambda k: np.stack([np.interp(np.clip(k, 0, 1), np.linspace(0, 1, 24), R[:, i]) for i in range(3)], -1).astype(np.float32)


# ---------- versi dei capelli ----------
def verso_naturale(q):
    """Dalla rosa in cima: avanti sulla fronte, giù sui lati e dietro."""
    r = np.array([.012, -.045, 1.80]); d = q - r; d = d / np.maximum(np.linalg.norm(d, axis=-1), 1e-6)[..., None]
    giu = gradino(1.76 - q[..., 2], 0, .06)[..., None]; return d + np.array([0, 0, -1.]) * giu * 1.2


def verso_barba(q):
    """Giù sulle guance e sul mento, di lato sotto il naso, avanti e giù sotto la mandibola."""
    d = np.zeros_like(q); d[..., 2] = -1; d[..., 0] = np.sign(q[..., 0]) * .25; d[..., 1] = .25
    return d


# ---------- ciocche: strisce di peli con la trasparenza ----------
TIPI = ("liscio", "mosso", "riccio", "barba")      # le quattro righe del foglio, otto ciocche per riga


def foglio(tinta):
    """Il foglio delle ciocche (1024 x 1024): ogni casella è un ciuffo disegnato pelo per pelo, radice in alto."""
    W = 2 * N; cella, riga = W // 8, W // 4; C = np.zeros((W, W, 3), np.float32); A = np.zeros((W, W), np.float32)
    for r, tipo in enumerate(TIPI):
        for k in range(8):
            n = {"liscio": 210, "mosso": 190, "riccio": 150, "barba": 150}[tipo]; gruppi = rng.integers(5, 9); gr = rng.integers(0, gruppi, n); gx = np.sort(rng.uniform(.14, .86, gruppi)); gf = rng.uniform(0, 6.28, gruppi); gl = rng.uniform(.72, 1, gruppi)
            x0 = gx[gr] * .55 + rng.uniform(.1, .9, n) * .45; prof = rng.random(n); o = np.argsort(prof); S = riga * 2; q = np.linspace(0, 1, S)[None]
            stretto = {"liscio": .45, "mosso": .4, "riccio": .2, "barba": .55}[tipo]; cx = gx[gr] * .8 + .1
            x = x0[:, None] + (cx - x0)[:, None] * stretto * q ** 1.4 + rng.normal(0, .05, n)[:, None] * q ** 2
            if tipo == "mosso": x = x + .07 * np.sin(q * 7.5 + gf[gr][:, None] + rng.normal(0, .25, n)[:, None]) * q ** .6
            if tipo == "riccio": x = x + .12 * np.sin(q * 17 + gf[gr][:, None] + rng.normal(0, .5, n)[:, None]) * (q * 3).clip(0, 1)
            if tipo == "barba": x = x + .03 * np.sin(q * 11 + rng.uniform(0, 6, n)[:, None]) * q
            lu = gl[gr] * (1 - .35 * rng.random(n) ** 2); lu[rng.random(n) < .1] = 1; comincia = rng.random(n) ** 2 * .05
            y = comincia[:, None] + q * (lu - comincia)[:, None] * .985
            if tipo == "riccio": y = y + .018 * np.cos(q * 17 + gf[gr][:, None]) * (q * 3).clip(0, 1)
            tono = np.clip(.27 + .55 * prof[:, None] + rng.normal(0, .1, n)[:, None] + (gl[gr][:, None] - .86) * .8, 0, 1)
            luce = (.80 + .20 * gradino(q, 0, .3) if tipo == 'barba' else .62 + .38 * gradino(q, 0, .35)) + .34 * np.exp(-((q - .42 - (gl[gr][:, None] - .86)) / .13) ** 2)
            col = tinta(tono * np.ones_like(q)) * luce[..., None]; spesso = np.where(q < .72, 2, 1) + (tipo == "barba") * (q < .5)
            X = np.clip((x * cella).astype(int), 2, cella - 4) + k * cella; Y = np.clip((y * riga).astype(int), 0, riga - 2) + r * riga
            for g in range(3):
                for i in o:
                    m = spesso[0] > g; C[Y[i][m], X[i][m] + g] = col[i][m]; A[Y[i][m], X[i][m] + g] = 1
    m = lambda q: (q[0::2, 0::2] + q[1::2, 0::2] + q[0::2, 1::2] + q[1::2, 1::2]) / 4
    a = m(A); c = m(C * A[..., None]) / np.maximum(a, 1e-4)[..., None]; c = riempi_vicino(c, a > .05, 10); c = np.where((riempi_vicino(a[..., None], a > .05, 10)[..., 0] > 0)[..., None], c, tinta(np.float32(.3)))
    return np.dstack([c, np.clip(a * 1.35, 0, 1)]).astype(np.float32)


class Pezzo:
    """Le ciocche di un taglio (o di una barba): punti, facce, disegno, normali."""
    def __init__(self, t, v, verso=None):
        self.t, self.v = t, v; self.V, self.F, self.U, self.Nn = [], [], [], []
        self.nv = t.normali(v); self.tri = [tuple(int(i) for i in q) for q in t.tri if v[q[0], 2] > 1.5]
        self.b = BVHTree.FromPolygons([Vector(p) for p in v], self.tri); self.verso = verso or Verso(t, v)
        self.vesti = BVHTree.FromPolygons([Vector(p) for p in v], t.corpo)

    def sup(self, p):
        q, _, i, d = self.b.find_nearest(Vector(p)); T = self.tri[i]; w = np.array([1 / (1e-5 + np.linalg.norm(self.v[j] - np.array(q))) for j in T])
        n = (self.nv[list(T)] * w[:, None]).sum(0); n /= np.linalg.norm(n); q = np.array(q); return q, n, float((p - q) @ n)

    def radici(self, zona, passo):
        """Radici sparse in modo regolare: mai due più vicine di "passo" metri."""
        P = self.verso.P; p = (np.clip(zona, 0, 1) * self.verso.area).ravel(); c = np.cumsum(p); i = np.searchsorted(c, rng.random(9000) * c[-1]).clip(0, N * N - 1)
        pts = P.reshape(-1, 3)[i]; pts = pts + 0; presi, self.dove = [], []
        for j, q in zip(i, pts):
            if not presi or ((np.array(presi) - q) ** 2).sum(1).min() > passo * passo: presi.append(q); self.dove.append(j)
        return np.array(presi)

    def ciocca(self, radice, flusso, lungo, largo, quota, tipo, pezzi=6, gira=.6, peso=0., alza=.5, onda=0., rotola=.12, fuori=.0, stacca=0., piatta=False, tetto=9.):
        """Una ciocca che cresce dalla radice seguendo il flusso, alla quota chiesta sopra la pelle."""
        p = np.array(radice, float); q, n, _ = self.sup(p); asse = np.eye(3); passo = lungo / pezzi
        d = flusso(p[None])[0]; d = d - (d @ n) * n; d /= max(np.linalg.norm(d), 1e-9); an = rng.normal(0, .18); d = d * math.cos(an) + np.cross(n, d) * math.sin(an)
        d = d * math.cos(alza) + n * math.sin(alza); linea, norm = [q - n * .002], [n]; fase = rng.uniform(0, 6.28); lato0 = None
        for k in range(1, pezzi + 1):
            s = k / pezzi; f = flusso(p[None])[0]; f = f / max(np.linalg.norm(f), 1e-9); f = f - (f @ n) * n * (1 - fuori)
            d = d * (1 - gira) + f * gira + np.array([0, 0, -1.]) * peso * s; d /= max(np.linalg.norm(d), 1e-9); p = p + d * passo
            q, n2, h = self.sup(p); H = quota(q, s) + rng.normal(0, .0007)
            lontano = np.linalg.norm(p - q) > .03
            if h < H: p = p + n2 * (H - h)
            elif not lontano and stacca < 1: p = p - n2 * (h - H) * .7 * (1 - stacca)
            if p[2] < 1.60:
                c, cn, _, dd = self.vesti.find_nearest(Vector(p))
                if c is not None and dd < .015 and ((p - np.array(c)) @ np.array(cn) < .006): p = np.array(c) + np.array(cn) * .006
            p = sopra_il_colletto(p); ra = math.hypot(p[0], p[1] - .015)
            if ra > tetto and p[2] > 1.58: p[0] *= tetto / ra; p[1] = .015 + (p[1] - .015) * tetto / ra
            n = n2 if not lontano else n * .7 + n2 * .3; n = n / np.linalg.norm(n)
            z = p.copy()
            if onda: lat = np.cross(d, n); z = z + (lat * math.sin(fase + s * 9) + n * (math.cos(fase + s * 9) * .5 + .5)) * onda * min(1, s * 2)
            linea.append(z); norm.append(n)
        linea = np.array(linea); tg = np.gradient(linea, axis=0); tg /= np.maximum(np.linalg.norm(tg, axis=1), 1e-9)[:, None]; colonna = int(rng.integers(0, 8)); r = TIPI.index(tipo); specchio = rng.random() < .5
        base = len(self.V); ro = rng.normal(0, rotola); centro = CENTRO_T
        for k in range(pezzi + 1):
            s = k / pezzi; lat = np.cross(tg[k], norm[k]); lat /= max(np.linalg.norm(lat), 1e-9); lat = lat * math.cos(ro) + norm[k] * math.sin(ro)
            l = largo * (.8 + .25 * math.sin(math.pi * min(1, s * 1.2)) - .25 * s ** 2) / 2; u0, u1 = (colonna + .03) / 8, (colonna + .97) / 8
            if specchio: u0, u1 = u1, u0
            arco = norm[k] * largo * .10
            fila = ((-1, u0), (1, u1)) if piatta else ((-1, u0), (0, (u0 + u1) / 2), (1, u1)); w = len(fila)
            for e, u in fila:
                x = linea[k] + lat * l * e + (arco if e == 0 else -arco * .6); self.V.append(x); self.U.append((u, 1 - (r + .004 + .99 * s) / 4))
                fu = x - centro; fu /= np.linalg.norm(fu); m = norm[k] * .65 + fu * .35 + lat * e * .28; self.Nn.append(m / np.linalg.norm(m))
            if k:
                a = base + w * (k - 1); b = base + w * k
                for j in range(w - 1): self.F.append((a + j, a + j + 1, b + j + 1, b + j))

    def ricciolo(self, radice, flusso, quota, h, raggio_=.0062, giri=1.7, largo=.0095, pezzi=8):
        """Un ricciolo: un nastro di peli avvolto a molla, appoggiato alla quota chiesta."""
        q, n, _ = self.sup(np.array(radice)); H = quota(q, 1.) * h; d = flusso(q[None])[0]; d = d - (d @ n) * n; d /= max(np.linalg.norm(d), 1e-9); an = rng.normal(0, .9)
        d = d * math.cos(an) + np.cross(n, d) * math.sin(an); asse = d * .8 + n * rng.uniform(.1, .8); asse /= np.linalg.norm(asse); a = n - (n @ asse) * asse; a /= np.linalg.norm(a); b = np.cross(asse, a) * rng.choice((-1, 1))
        da = rng.uniform(0, 6.28); R_ = raggio_ * rng.uniform(.75, 1.3); col = int(rng.integers(0, 8)); base = len(self.V); lu = rng.uniform(.016, .026); c0 = q + n * (H - R_ * .6) - asse * lu * .5
        for k in range(pezzi + 1):
            s = k / pezzi; an = da + s * giri * 6.28; u = a * math.cos(an) + b * math.sin(an); R2 = R_ * (1 - .25 * s); w = largo * (1 - .45 * s) / 2
            for e, x in ((-1, .12), (1, .88)):
                self.V.append(c0 + asse * (lu * s + e * w) + u * R2); m = u * .6 + n * .6; self.Nn.append(m / np.linalg.norm(m)); self.U.append(((col + x) / 8, 1 - (1.03 + .93 * s) / 4))
            if k: i = base + 2 * k; self.F.append((i - 2, i - 1, i + 1, i))

    def oggetto(self, nome, mat):
        me = bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float, p)) for p in self.V], [], self.F); uv = me.uv_layers.new(name="UVMap")
        for l in me.loops: uv.data[l.index].uv = self.U[l.vertex_index]
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.update(); me.normals_split_custom_set_from_vertices([tuple(map(float, n)) for n in self.Nn])
        me.materials.append(mat); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o


def materiale(nome, im):
    m = bpy.data.materials.new(nome); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; x = m.node_tree.nodes.new("ShaderNodeTexImage"); x.image = im
    m.node_tree.links.new(x.outputs[0], b.inputs["Base Color"]); m.node_tree.links.new(x.outputs[1], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = .8; b.inputs["Specular IOR Level"].default_value = .10
    m.surface_render_method = 'DITHERED'; return m


def calotta(pz, quota, zona, quanto=.45):
    """Sotto le ciocche, una cuffia piena di capelli: fra una ciocca e l'altra si vede capello e non pelle."""
    t, v = pz.t, pz.v; z = t.prendi(sfoca(zona.astype(np.float32), 4)); base = {}
    for T in t.tri:
        if z[T].min() < .5 or v[T, 2].min() < 1.5: continue
        for i in T:
            if i in base: continue
            k = gradino(z[i], .5, .95); base[i] = len(pz.V); pz.V.append(v[i] + pz.nv[i] * (quota(v[i], 1.) * quanto * k - .001 * (1 - k))); pz.Nn.append(pz.nv[i])
            an = math.atan2(v[i, 0], v[i, 1]); pz.U.append(((.5 + .25 * math.sin(an * 2)) / 8, 1 - (.55 + .15 * math.cos(v[i, 2] * 60)) / 4))
        pz.F.append(tuple(base[i] for i in T))


# ---------- gli stili ----------
NUCA_Z, ORECCHIE_Z, CIMA_Z = 1.60, 1.694, 1.80
g1 = lambda x, a, b: float(gradino(x, a, b))


class Barbiere:
    """Tiene pronta la testa rasata; ogni metodo è un taglio o una barba e restituisce (velo dipinto, ciocche o None)."""
    def __init__(self, file=None, col=None):
        self.t = t = Testa(file or os.path.join(GIOCO, "uccio.fbx")); self.col = leggi_png(col or os.path.join(GIOCO, "uccio_tex", "m027_head_color.png"))
        self.R = rampa(self.col); self.v = cranio(t); self.V = Verso(t, self.v); self.P = riempi_vicino(self.V.P, t.vale, 30)
        yy, xx = np.mgrid[0:N, 0:N]; fronte = (np.abs(xx - 512) < 158) & (yy < 215)      # sulla fronte comanda l'altezza vera, non il disegno
        self.linea = np.where(fronte, self.P[..., 2] > 1.7725 - 9.5 * self.P[..., 0] ** 2, dentro_due(LINEA)) & ~orecchie() & ~((self.P[..., 1] < .0) & (self.P[..., 2] < 1.606))
        self.dentro = sfoca(self.linea.astype(np.float32), 26); self.sopra_orecchio = ~((self.P[..., 2] < 1.712) & (self.P[..., 1] > -.012))
        self.bordo = sfoca(rng.random((N, N)), 5); self.bordo = (self.bordo - self.bordo.mean()) / self.bordo.std()
        self.z = self.morbida(self.linea)
        labbra = dentro_due(LABBRA); self.niente = sfoca(labbra.astype(np.float32), 1)

    def pulita(self):
        nuda, _, g, _ = pelle_nuda(self.t, self.col); return viso_rasato(self.t, nuda, g)

    def morbida(self, m, r=7):
        """Il bordo di una zona di capelli: sfumato e irregolare, mai tagliato con le forbici."""
        m = sfoca(m.astype(np.float32), r); return np.where(orecchie(), 0, gradino(m + self.bordo * .07 * (m > .02), .18, .80))

    def pz(self): return Pezzo(self.t, self.v, self.V)

    def corti(self, lungo, pieno=1., basso=1.62, alto=1.70, flusso=verso_naturale, zona=None, velo=.55):
        """Il rasato coi peli veri; basso e alto: dove comincia e dove finisce la sfumatura (pieno=0: senza)."""
        z = self.z if zona is None else self.morbida(self.linea & zona, 11); sf = gradino(self.P[..., 2], basso, alto); k = 1 - pieno + pieno * sf
        lu = lungo if np.ndim(lungo) else .0012 + (lungo - .0012) * k
        return Strato(self.t).velo(z * (.12 + .88 * k), self.R(.12), velo).peli(self.V, flusso, 200, z * (.3 + .7 * k), lu, lambda q: self.R(q * .8))

    def fondo(self, s, zona, quanto=.92): return s.velo(self.morbida(self.linea & zona, 4), self.R(.04), quanto)

    def semina(self, pz, zona, strati, flusso, quota, tipo, **k):
        for giro, (passo, lungo, largo, h) in enumerate(strati):
            for r in pz.radici((self.linea & zona).astype(np.float32), passo):
                k["piatta"] = giro == 0; l = (lungo(r) if callable(lungo) else lungo) * rng.uniform(.85, 1.12); pz.ciocca(r, flusso, l, largo * rng.uniform(.85, 1.15), lambda q, s, h=h: quota(q, s) * h, tipo, **k)
        return pz

    def attacco(self, pz, su, fl, lungo=.024):
        """Una fila di ciocche corte e basse lungo l'attaccatura: dalla pelle alla massa senza scalino."""
        z = self.linea & su & (self.dentro < .74) & (self.P[..., 1] > .0) & self.sopra_orecchio
        for r in pz.radici(z.astype(np.float32), .0068): pz.ciocca(r, fl, lungo * rng.uniform(.7, 1.2), .012, lambda q, s: .0012 + .0035 * s, "liscio", pezzi=3, alza=.22, rotola=.05, piatta=True)
        return pz

    # --- capelli ---
    def zero(self): return Strato(self.t).velo(self.z, self.R(.15), .13).peli(self.V, verso_naturale, 130, self.z, .0006, self.R, opaco=.4), None
    def macchinetta(self): return self.corti(.0032, pieno=.6, basso=1.59, alto=1.67, velo=.52), None

    def sfumatura(self):
        """Corti e spettinati in cima, pettinati in avanti, lati sfumati."""
        su = self.P[..., 2] > 1.742; s = self.fondo(self.corti(.006, basso=1.63, alto=1.752), su)
        quota = lambda q, k: .0015 + g1(q[2], 1.735, 1.78) * .012 * min(1, k * 2.5)
        fl = lambda q: np.stack([np.sign(q[..., 0]) * .12, np.ones(q.shape[:-1]), np.zeros(q.shape[:-1]) - .2], -1)
        pz = self.pz(); calotta(pz, quota, self.linea & (su)); return s, self.semina(pz, su, ((.0115, .028, .016, .8), (.013, .030, .015, 1.15)), fl, quota, "liscio", alza=.8, pezzi=4, rotola=.25)

    def ciuffo(self):
        """Lati sfumati e ciuffo alto tirato indietro."""
        su = self.P[..., 2] > 1.738; s = self.fondo(self.corti(.007, basso=1.615, alto=1.735), su)
        quota = lambda q, k: .002 + (g1(q[2], 1.725, 1.765) * .012 + g1(q[2], 1.74, 1.78) * g1(q[1], 0, .085) * .030) * min(1, k * 2.2)
        def fl(q): a = gradino(q[..., 2], 1.72, 1.75)[..., None]; return verso_naturale(q) * (1 - a) + np.array([.25, -1, 0]) * a
        pz = self.pz(); calotta(pz, quota, self.linea & (su)); self.attacco(pz, su, fl); return s, self.semina(pz, su, ((.0135, .056, .022, .75), (.0155, .060, .021, 1.)), fl, quota, "liscio", alza=.9)

    def riga(self):
        """La riga di lato, pettinata col pettine bagnato: il taglio della domenica."""
        R0 = .030; x = self.P[..., 0]; su = self.P[..., 2] > 1.705; riga = (np.abs(x - R0) < .0016) & (self.P[..., 1] > -.03) & (self.P[..., 2] > 1.74)
        larga = sfoca(riga.astype(np.float32), 4) > .03; vera = self.z; self.z = vera * (1 - np.clip(sfoca(riga.astype(np.float32), 2) * 2.2, 0, .9)); s = self.corti(.005, basso=1.60, alto=1.66, velo=.7); self.z = vera; self.fondo(s, su & ~larga)
        quota = lambda q, k: .002 + (g1(q[2], 1.69, 1.75) * .007 + g1(q[2], 1.75, 1.79) * g1(R0 - q[0], .0, .03) * .009) * min(1, k * 2) * (.35 + .65 * g1(abs(q[0] - R0), .0, .012))
        def fl(q):
            v_ = np.where(q[..., 0] > R0, 1., -1.); giu = gradino(1.785 - q[..., 2], 0, .05); ind = -.35 - .5 * gradino(.0 - q[..., 1], 0, .05)
            return np.stack([v_ * (1 - giu * .6), np.broadcast_to(ind, v_.shape), -giu * 1.2], -1)
        pz = self.pz(); calotta(pz, quota, self.linea & (su & ~larga) & (self.dentro > .9), .3); self.attacco(pz, su & ~riga, fl); return s, self.semina(pz, su & ~riga & self.sopra_orecchio, ((.0135, .050, .021, .75), (.0155, .056, .020, 1.)), fl, quota, "liscio", alza=.25, rotola=.06)

    def indietro(self):
        """Tutti indietro col gel."""
        su = self.P[..., 2] > 1.64; s = self.fondo(self.corti(.010, pieno=.5, basso=1.59, alto=1.63, velo=.7), su)
        quota = lambda q, k: .0018 + (g1(q[2], 1.66, 1.74) * .004 + g1(q[2], 1.76, 1.79) * .006) * min(1, k * 2)
        fl = lambda q: np.stack([q[..., 0] * 1.5, -np.ones(q.shape[:-1]), -.25 - 1.1 * gradino(-q[..., 1], .02, .07)], -1)
        pz = self.pz(); calotta(pz, quota, self.linea & (su), .3); self.attacco(pz, su, fl); return s, self.semina(pz, su & self.sopra_orecchio, ((.0145, .060, .023, .75), (.0165, .070, .021, 1.05)), fl, quota, "liscio", alza=.12, rotola=.05)

    def caschetto(self):
        """Anni Sessanta: frangia e basette coperte."""
        tutto = self.P[..., 2] > 1.60; s = self.fondo(self.corti(.010, pieno=.3, basso=1.59, alto=1.62, velo=.8), tutto)
        quota = lambda q, k: .003 + (.006 + g1(q[2], 1.68, 1.76) * .010) * min(1, k * 2.2)
        pz = self.pz(); calotta(pz, quota, self.linea & (tutto))
        def lu(r): orlo = 1.754 if r[1] > .045 else 1.662 if r[1] > -.02 else 1.600; return max(.020, (r[2] - orlo) + .6 * max(0, .085 - max(abs(r[0]), abs(r[1] - .01))))
        return s, self.semina(pz, tutto, ((.0150, lu, .026, .8), (.0165, lu, .025, 1.1)), verso_naturale, quota, "liscio", alza=.2, peso=.15, pezzi=7, rotola=.05, tetto=.097)

    def ricci(self):
        """Una testa di ricci."""
        su = self.P[..., 2] > 1.655; s = self.fondo(self.corti(.006, pieno=.8, basso=1.60, alto=1.66, velo=.7), su)
        quota = lambda q, k: .002 + (.006 + g1(q[2], 1.66, 1.77) * .026) * min(1, k * 1.5)
        pz = self.pz(); calotta(pz, lambda q, k: quota(q, k), self.linea & su & (self.dentro > .97), .42)
        for passo, h, su in ((.0118, .66, su), (.0108, 1.0, su), (.0082, 1.0, su & (self.dentro < .88) & (self.P[..., 1] > -.01))):
            for r, j in zip(pz.radici((self.linea & su & ((self.P[..., 2] > 1.715) | (self.dentro > .62))).astype(np.float32), passo), pz.dove): pz.ricciolo(r, verso_naturale, quota, h * (.50 + .50 * g1(self.dentro.ravel()[j], .5, .95)))
        return s, pz

    def lunghi(self):
        """Lunghi fino alle spalle, riga in mezzo."""
        tutto = self.P[..., 2] > 1.61; s = self.fondo(self.corti(.010, pieno=.2, basso=1.59, alto=1.62, velo=.8), tutto & (np.abs(self.P[..., 0]) > .0015))
        quota = lambda q, k: .003 + (.007 + g1(q[2], 1.70, 1.78) * .007) * min(1, k * 3) * (.4 + .6 * g1(abs(q[0]), 0, .02)) + .010 * g1(q[1], .025, .05) * g1(1.735 - q[2], 0, .02)
        def fl(q): giu = gradino(1.798 - q[..., 2], 0, .032); return np.stack([np.sign(q[..., 0]) * (1 - giu * .75), -.30 - 1.3 * gradino(q[..., 1], .01, .06), -giu * 1.6], -1)
        pz = self.pz(); calotta(pz, quota, self.linea & (tutto), .5); self.attacco(pz, tutto, lambda q: np.stack([np.sign(q[..., 0]), -.9 + 0 * q[..., 1], 0 * q[..., 2]], -1)); lu = lambda r: .10 + max(0, r[2] - 1.60) * .78
        return s, self.semina(pz, tutto, ((.0185, lu, .032, .8), (.021, lu, .029, 1.15)), fl, quota, "mosso", alza=.35, peso=.45, pezzi=9, onda=.003, fuori=.4, tetto=.100)

    def codino(self):
        """Lati rasati e codino in cima alla nuca."""
        pz = self.pz(); q, n, _ = pz.sup(np.array([0, -.085, 1.772])); B = q + n * .008; su = self.P[..., 2] > 1.728; s = self.fondo(self.corti(.004, basso=1.60, alto=1.68), su)
        quota = lambda q, k: .0015 + g1(q[2], 1.725, 1.76) * .0045 * min(1, k * 2)
        fl = lambda q: B - q
        calotta(pz, quota, self.linea & (su), .3); self.attacco(pz, su, fl); lu = lambda r: min(.11, np.linalg.norm(r - B) * .95)
        self.semina(pz, su, ((.0135, lu, .021, .75), (.0155, lu, .019, 1.05)), fl, quota, "liscio", alza=.1, rotola=.05)
        palla(pz, q + n * .021, .023); return s, pz

    def cresta(self):
        """La cresta: una striscia in mezzo, il resto a zero."""
        su = (np.abs(self.P[..., 0]) < .019 + .006 * gradino(self.P[..., 1], -.02, .06)) & (self.P[..., 2] > 1.67); s = self.fondo(self.corti(.0022, pieno=.3, basso=1.60, alto=1.64, velo=.4), su)
        quota = lambda q, k: .002; fl = lambda q: np.stack([-q[..., 0] * 4, -.35 + 0 * q[..., 1], .9 + 0 * q[..., 2]], -1); pz = self.pz()
        lu = lambda r: .026 + .030 * g1(r[2], 1.70, 1.785)
        return s, self.semina(pz, su, ((.0062, lu, .016, 1), (.0085, lu, .016, 1)), fl, quota, "liscio", alza=1.35, gira=.18, stacca=1, fuori=1, pezzi=5, rotola=.5)

    def mullet(self):
        """Corti davanti e sui lati, lunghi dietro: lo porta il cugino."""
        dietro = (self.P[..., 1] < -.005) & (self.P[..., 2] > 1.605); su = (self.P[..., 2] > 1.735) | dietro; s = self.fondo(self.corti(.007, basso=1.62, alto=1.70), su)
        quota = lambda q, k: .002 + g1(q[2], 1.72, 1.775) * .012 * min(1, k * 2.5) + g1(-q[1], 0, .04) * .006 * min(1, k * 2)
        def fl(q):
            a = gradino(-q[..., 1], -.035, .0)[..., None]; return np.stack([np.sign(q[..., 0]) * .2, .9 + 0 * q[..., 1], 0 * q[..., 2]], -1) * (1 - a) + np.stack([q[..., 0] * 3, -.5 + 0 * q[..., 1], -.25 - 2 * gradino(1.79 - q[..., 2], 0, .05)], -1) * a
        pz = self.pz(); calotta(pz, quota, self.linea & (su)); lu = lambda r: .030 if r[1] > .02 else .05 + .05 * g1(-r[1], -.02, .03) + .02 * g1(1.75 - r[2], 0, .06)
        return s, self.semina(pz, su, ((.0140, lu, .021, .8), (.0155, lu, .020, 1.1)), fl, quota, "mosso", alza=.5, peso=.2, pezzi=7, fuori=.2)

    def mullet_lungo(self):
        """Il mullet che arriva alle spalle: davanti e ai lati come l'altro, dietro la coda piena."""
        dietro = (self.P[..., 1] < -.005) & (self.P[..., 2] > 1.605); su = (self.P[..., 2] > 1.735) | dietro; s = self.fondo(self.corti(.007, basso=1.62, alto=1.70), su)
        quota = lambda q, k: .002 + g1(q[2], 1.72, 1.775) * .013 * min(1, k * 2.5) + g1(-q[1], 0, .04) * .009 * min(1, k * 2)
        def fl(q):
            a = gradino(-q[..., 1], -.035, .0)[..., None]; return np.stack([np.sign(q[..., 0]) * .2, .9 + 0 * q[..., 1], 0 * q[..., 2]], -1) * (1 - a) + np.stack([q[..., 0] * 3, -.5 + 0 * q[..., 1], -.25 - 2 * gradino(1.79 - q[..., 2], 0, .05)], -1) * a
        lu = lambda r: .032 if r[1] > .02 else .05 + (.120 + max(0, r[2] - 1.60) * .60) * g1(-r[1], -.015, .03)
        pz = self.pz(); calotta(pz, quota, self.linea & su)
        return s, self.semina(pz, su, ((.0145, lu, .023, .8), (.0160, lu, .022, 1.15)), fl, quota, "mosso", alza=.5, peso=.25, pezzi=9, onda=.0035, fuori=.35, tetto=.098)

    def buzzcut(self):
        """Il buzzcut: tutto alla stessa altezza, un centimetro scarso, attaccatura netta e appena sfumato sulla nuca."""
        su = self.P[..., 2] > 1.655; s = self.fondo(self.corti(.0055, pieno=.75, basso=1.60, alto=1.675, velo=.8), su, .6); pz = self.pz(); zona = su & self.sopra_orecchio
        for r in pz.radici((self.linea & zona & (self.dentro > .56)).astype(np.float32), .0062):
            pz.ciocca(r, verso_naturale, rng.uniform(.0075, .0105), .0115, lambda q, k: .0012 + .0042 * k * g1(q[2], 1.655, 1.70), "barba", pezzi=2, alza=.5, rotola=.3, piatta=True)
        return s, pz

    def _wolf(self, lungo):
        """Scalato e spettinato: volume in cima, frangia aperta a tendina, ciuffi ai lati e la nuca che si allunga."""
        tutto = self.P[..., 2] > 1.61; s = self.fondo(self.corti(.010, pieno=.3, basso=1.59, alto=1.62, velo=.8), tutto)
        quota = lambda q, k: .003 + (.007 + g1(q[2], 1.715, 1.775) * .011) * min(1, k * 2.4) * (1 - .35 * g1(k, .6, 1))
        def fl(q):
            x = q[..., 0]; lato = np.sign(x) * gradino(np.abs(x), 0, .018); giu = gradino(1.775 - q[..., 2], 0, .05); av = gradino(q[..., 1], .005, .05)
            a = np.stack([lato * (1.0 - .55 * giu), .75 - .55 * giu, -.15 - 1.3 * giu], -1); d = np.stack([x * 5, -.75 + .3 * giu, -.15 - 1.9 * giu], -1); return a * av[..., None] + d * (1 - av[..., None])
        def coda(r):                    # lo strato di sotto: davanti agli zigomi, dietro al colletto (o alle spalle)
            d = g1(-r[1], -.03, .035); orlo = (1.672 - .060 * lungo) * (1 - d) + (1.590 - .125 * lungo) * d; return max(.035, (r[2] - orlo) * (1.0 if r[2] < 1.76 else 1.12) + .01)
        def scala(r): return max(.034, coda(r) * (.60 if lungo else .62)) if abs(r[0]) > .03 or r[1] < .03 else .050      # vicino alla riga corte: mai negli occhi
        def cima(r): return rng.uniform(.036, .052) * (1.15 if lungo else 1)
        mezzo = (np.abs(self.P[..., 0]) < .0085) & (self.P[..., 1] > .035); alta = (self.P[..., 2] > 1.742) & ~mezzo;      # in mezzo alla fronte la tendina si apre
        pz = self.pz(); calotta(pz, quota, self.linea & tutto & (self.dentro > .8), .4)
        k = dict(peso=.22, onda=.003, fuori=.35, tetto=.106, rotola=.3)
        self.semina(pz, tutto & ~mezzo, ((.0175, coda, .024, .8), (.0180, scala, .021, 1.1)), fl, quota, "mosso", alza=.35, pezzi=10 if lungo else 7, **k)
        return s, self.semina(pz, alta, ((.0150, cima, .020, 1.12),), fl, quota, "mosso", alza=.3, pezzi=5, **dict(k, fuori=.1))

    def wolfcut(self): return self._wolf(0)
    def wolfcut_lungo(self): return self._wolf(1)

    def _chierica(self): return (self.P[..., 2] < 1.752 - .030 * gradino(self.P[..., 1], .0, .055)) & ((self.P[..., 1] < .046) | (self.P[..., 2] < 1.708))

    def stempiato(self):
        """Solo la corona: sopra non c'è più niente da tagliare."""
        giro = self._chierica(); su = giro & (self.P[..., 2] > 1.635); s = self.corti(.007, pieno=.6, basso=1.59, alto=1.65, zona=giro, velo=.72)
        s.peli(self.V, verso_naturale, 22, self.morbida(self.linea & ~giro, 9), .005, self.R, opaco=.28)
        quota = lambda q, k: .0015 + .0055 * min(1, k * 2)
        fl = lambda q: np.stack([q[..., 0] * 2, -.7 + 0 * q[..., 1], -.9 + 0 * q[..., 2]], -1); pz = self.pz()
        return s, self.semina(pz, su & (sfoca((self.linea & giro).astype(np.float32), 9) > .8), ((.0115, .022, .016, .6), (.0125, .024, .016, 1)), fl, quota, "liscio", alza=.35, pezzi=4)

    def riporto(self):
        """La corona più il riporto: tre ciocche lunghe da un orecchio all'altro, e speriamo che non tiri tramontana."""
        s, pz = self.stempiato(); quota = lambda q, k: .0022 + .002 * math.sin(k * 3.1)
        for y in np.linspace(-.030, .062, 13):
            for j in range(2):
                r = np.array([.074, y + rng.normal(0, .002), 1.745 + .004 * j]); fl = lambda q: np.stack([-1 + 0 * q[..., 0], .10 + 0 * q[..., 1], np.clip(q[..., 0] * 16, -1.2, 1.2)], -1)
                pz.ciocca(r, fl, rng.uniform(.135, .165), rng.uniform(.006, .011), quota, "liscio", pezzi=10, alza=.05, gira=.7, rotola=.02)
        return s, pz

    # --- barbe ---
    def zb(self, poli, r=3): return sfoca(dentro_due(poli).astype(np.float32), r) * (1 - self.niente)

    def dip(self, parti, velo=.5, lungo=.003, quanti=230, tono=.75):
        s = Strato(self.t)
        for z, fl in parti: s.velo(z, self.R(.10), velo).peli(self.V, fl, quanti, z, lungo, lambda q: self.R(q * tono), storto=.4)
        return s

    def folta(self, pz, zona, fl, strati, quota, **k):
        for giro, (passo, lungo, largo, h) in enumerate(strati):
            k["piatta"] = giro < len(strati) - 1
            for r in pz.radici((zona > .6).astype(np.float32), passo):
                l = (lungo(r) if callable(lungo) else lungo) * rng.uniform(.65, 1.25) * (.55 + .45 * g1(r[1], .035, .08)); pz.ciocca(r, fl, l, largo * rng.uniform(.85, 1.15), lambda q, s, h=h: quota(q, s) * h, "barba", **{"alza": .55, "pezzi": 4, "rotola": .22, **k})
        return pz

    def b_ombra(self): z = self.zb(BARBA, 7); return self.dip([(z, verso_barba), (self.zb(BAFFI, 4), verso_baffi)], velo=.10, lungo=.0011, quanti=110), None
    def b_corta(self):
        s = self.dip([(self.zb(BARBA), verso_barba), (self.zb(BAFFI), verso_baffi)], velo=.55, lungo=.0045); return s, None

    def b_baffi(self, lungo=.015):
        z = self.zb(BAFFI, 2); s = self.dip([(z, verso_baffi)], velo=.75, lungo=.004); q = lambda p, k: .0012 + .0045 * math.sin(min(1, k * 1.3) * 2.2)
        return s, self.folta(self.pz(), z, verso_baffi, ((.0042, lungo, .007, .6), (.005, lungo, .007, 1)), q, alza=.45, rotola=.15)

    def b_manubrio(self):
        """Baffi a manubrio, con la cera: le punte tornano su."""
        s, pz = self.b_baffi(.014)
        for lato in (-1, 1):      # la punta: un ricciolo di cera che esce di lato e torna su
            for k in range(7):
                v0 = rng.normal(0, .0009); g = np.linspace(0, 1, 8); an = -2.2 + g * 2.9; rr = .0088 + .0006 * rng.normal()
                linea = np.stack([lato * (.0315 + rr * np.cos(an) * 1.05 + .004 * g), np.interp(.030 + rr * np.cos(an), [.02, .045], [.1285, .1175]) + .0015 * (k % 3), 1.6245 + rr * np.sin(an) + v0], 1)
                base = len(pz.V); col = int(rng.integers(0, 8)); tg = np.gradient(linea, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]; fuori = np.array([lato * .35, .93, 0])
                for i in range(8):
                    w = np.cross(tg[i], fuori); w /= np.linalg.norm(w); l = .0034 * (1 - .75 * g[i] ** 1.5)
                    for e, u in ((-1, .1), (1, .9)): pz.V.append(linea[i] + w * l * e); pz.Nn.append((fuori + w * e * .5) / np.linalg.norm(fuori + w * e * .5)); pz.U.append(((col + u) / 8, 1 - (3.02 + .7 * g[i]) / 4))
                    if i: j = base + 2 * i; pz.F.append((j - 2, j - 1, j + 1, j) if lato > 0 else (j, j + 1, j - 1, j - 2))
        return s, pz

    def b_pizzetto(self):
        z, b = self.zb(PIZZETTO, 2), self.zb(BAFFI, 2); s = self.dip([(z, verso_barba), (b, verso_baffi)], velo=.7, lungo=.0045); s2 = self.zb(BARBA, 7); s.peli(self.V, verso_barba, 80, s2, .0008, self.R, opaco=.5)
        q = lambda p, k: .001 + .005 * min(1, k * 2); pz = self.folta(self.pz(), z, verso_barba, ((.0055, .011, .009, .6), (.0065, .013, .009, 1.1)), q)
        return s, self.folta(pz, b, verso_baffi, ((.0045, .011, .007, .8),), lambda p, k: .001 + .0035 * min(1, k * 2), alza=.4)

    def b_mosca(self):
        z = self.zb(MOSCA, 1); s = self.dip([(z, verso_barba)], velo=.8, lungo=.004); return s, self.folta(self.pz(), z, verso_barba, ((.0035, .009, .006, 1),), lambda p, k: .001 + .003 * min(1, k * 2))

    def b_basettoni(self):
        """Basettoni larghi fino alla mandibola, mento pulito."""
        z = self.zb(BASETTONI); s = self.dip([(z, verso_barba)], velo=.7, lungo=.005); q = lambda p, k: .001 + .008 * min(1, k * 2)
        return s, self.folta(self.pz(), z, verso_barba, ((.0075, .016, .012, .6), (.0085, .018, .012, 1)), q)

    def b_piena(self):
        z, b = self.zb(BARBA), self.zb(BAFFI, 2); s = self.dip([(z, verso_barba), (b, verso_baffi)], velo=.82, lungo=.005)
        q = lambda p, k: .001 + (.005 + .007 * g1(1.625 - p[2], 0, .03)) * min(1, k * 2); pz = self.folta(self.pz(), z, verso_barba, ((.0085, .016, .013, .55), (.0095, .020, .013, .85), (.0105, .022, .012, 1.15)), q)
        return s, self.folta(pz, b, verso_baffi, ((.0045, .013, .008, .7), (.0055, .013, .008, 1.1)), lambda p, k: .0015 + .0045 * min(1, k * 2), alza=.4)

    def b_lunga(self):
        """Barbone da eremita della Serra."""
        s, pz = self.b_piena(); z = self.zb(BARBA) * (self.P[..., 2] < 1.612) * (self.P[..., 1] > .055)
        fl = lambda q: np.stack([-q[..., 0] * 5, .30 + 0 * q[..., 1], -1 + 0 * q[..., 2]], -1); lu = lambda r: .035 + .045 * g1(.05 - abs(r[0]), 0, .05)
        return s, self.folta(pz, z, fl, ((.0085, lu, .017, .8), (.0095, lu, .018, 1.1)), lambda p, k: .004 + .008 * min(1, k * 2), alza=.5, pezzi=7, peso=.5, fuori=1, stacca=1, gira=.45)


LABBRA = [(512, 404), (530, 399), (548, 406), (572, 414), (548, 428), (512, 434)]
BAFFI = [(512, 386), (530, 381), (552, 386), (574, 400), (590, 420), (588, 434), (578, 428), (568, 413), (545, 404), (528, 399), (512, 403)]
MOSCA = [(512, 436), (527, 438), (522, 456), (512, 462)]
PIZZETTO = [(512, 437), (526, 439), (530, 452), (556, 452), (576, 440), (580, 424), (594, 424), (606, 446), (606, 490), (592, 524), (560, 542), (512, 548)]
BARBA = [(512, 437), (526, 439), (532, 450), (556, 450), (574, 438), (578, 424), (592, 418), (630, 420), (664, 408), (684, 380), (692, 330), (708, 322), (729, 344), (733, 400), (738, 440), (728, 484), (698, 524), (650, 550), (590, 566), (512, 570)]
BASETTONI = [(692, 330), (708, 322), (729, 344), (733, 400), (738, 440), (728, 478), (690, 505), (650, 500), (622, 470), (622, 436), (655, 412), (682, 385)]


def verso_baffi(q): s = np.sign(q[..., 0]); return np.stack([s, 0 * s - .1, -.45 - .9 * gradino(np.abs(q[..., 0]), .012, .024)], -1)


def palla(pz, c, r):
    """Il codino: ciocche avvolte a gomitolo, con l'elastico."""
    for k in range(26):
        asse = rng.normal(size=3); asse /= np.linalg.norm(asse); a = np.cross(asse, [.3, .5, .8]); a /= np.linalg.norm(a); b = np.cross(asse, a); raggio_ = r * (.72 if k < 9 else rng.uniform(.9, 1.06)); col = int(rng.integers(0, 8)); base = len(pz.V); da = rng.uniform(0, 6.28)
        for i in range(8):
            an = da + i * .62; n = a * math.cos(an) + b * math.sin(an)
            for e, u in ((-1, .06), (0, .5), (1, .94)):
                m = n + asse * e * .34; m /= np.linalg.norm(m); pz.V.append(c + m * raggio_ * np.array([1, .9, .92])); pz.Nn.append(m); pz.U.append(((col + u) / 8, 1 - (.30 + .60 * i / 7) / 4))
            if i:
                for j in (0, 1): x, y = base + 3 * (i - 1) + j, base + 3 * i + j; pz.F.append((x, x + 1, y + 1, y))


CAPELLI = {"zero": "A zero", "macchinetta": "Macchinetta", "buzzcut": "Buzzcut", "sfumatura": "Sfumatura corta", "ciuffo": "Ciuffo alto", "riga": "Riga di lato", "indietro": "Tutti indietro", "caschetto": "Caschetto anni Sessanta",
           "ricci": "Ricci", "lunghi": "Lunghi", "codino": "Codino", "cresta": "Cresta", "mullet": "Mullet", "mullet_lungo": "Mullet lungo", "wolfcut": "Wolfcut corto", "wolfcut_lungo": "Wolfcut lungo", "stempiato": "Stempiato", "riporto": "Riporto"}
BARBE = {"ombra": "Barba di due giorni", "corta": "Barba corta", "baffi": "Baffi", "manubrio": "Baffi a manubrio", "pizzetto": "Pizzetto", "mosca": "Mosca", "basettoni": "Basettoni", "piena": "Barba piena", "lunga": "Barbone"}


def forme_del_viso(b, o):
    """Le ciocche di una barba prendono le forme del viso dal punto di pelle più vicino."""
    chiavi = b.t.o.data.shape_keys.key_blocks; n = len(b.t.o.data.vertices); M = np.array(b.t.mw)[:3, :3]; co = lambda k: (lambda a: (k.data.foreach_get("co", a), a.reshape(-1, 3))[1])(np.empty(n * 3, np.float32))
    base = co(chiavi[0]); pz = b.pz(); dove, pesi = [], []; tetti = o.data.vertices
    for v in tetti:
        q, _, i, _ = pz.b.find_nearest(v.co); T = pz.tri[i]; w = np.array([1 / (1e-5 + np.linalg.norm(b.v[j] - np.array(q))) for j in T]); dove.append(T); pesi.append(w / w.sum())
    dove, pesi = np.array(dove), np.array(pesi)[..., None]; mie = np.array([v.co for v in tetti]); o.shape_key_add(name="Basis")
    for k in chiavi[1:]:
        d = (co(k) - base) @ M.T; x = mie + (d[dove] * pesi).sum(1); s = o.shape_key_add(name=k.name); s.data.foreach_set("co", x.astype(np.float32).ravel())


COLLETTI = np.zeros((25, 36))      # [spicchio dietro la testa da -60 a +60 gradi, altezza da 1.42 in su ogni 5 mm]: quanto sporge il vestito dalla colonna del collo
CAPPUCCIO = np.zeros((25, 36))      # lo stesso per la felpa: i capelli lunghi ci cadono dentro, quindi non la devono bucare


def colletto(f, scarto, C):
    """Aggiunge alla tabella C la sporgenza di un vestito, vista dalla testa."""
    o = next(o for o in bpy.data.objects if o.type == 'MESH'); M = np.array(o.matrix_world); v = np.array([q.co for q in o.data.vertices]) @ M[:3, :3].T + M[:3, 3] - scarto
    im = next(i for i, m in enumerate(o.data.materials) if "head" in m.name); B = BVHTree.FromPolygons([Vector(q) for q in v], [list(q.vertices) for q in o.data.polygons if q.material_index != im])
    for i in range(25):
        a = math.radians(-60 + 5 * i); d = Vector((math.sin(a), -math.cos(a), 0))
        for j in range(36):
            x = B.ray_cast(Vector((0, 0, 1.42 + .005 * j)) + d * .15, -d, .15)[0]      # da fuori verso il collo: il primo che si incontra
            if x is not None: C[i, j] = max(C[i, j], math.hypot(x[0], x[1]))


def sopra_il_colletto(p):
    a = math.degrees(math.atan2(p[0], -p[1]))
    if abs(a) > 60 or p[2] > 1.60: return p
    m = .062 + max(0, p[2] - 1.53) * .6; p = np.array([max(-m, min(m, p[0])), p[1], p[2]]); a = math.degrees(math.atan2(p[0], -p[1]))      # la coda scende stretta, non a ventaglio
    i, j = int(round((a + 60) / 5)), min(35, max(0, int((p[2] - 1.42) / .005))); r = COLLETTI[max(0, i - 1):i + 2, max(0, j - 1):j + 5].max() + .006; h = math.hypot(p[0], p[1])
    c = CAPPUCCIO[max(0, i - 1):i + 2, max(0, j - 1):j + 2]; c = c[c > 0].min() - .008 if (c > 0).any() else 9
    k = 1 + (max(r, min(h, c)) / max(h, 1e-6) - 1) * float(gradino(1.60 - p[2], 0, .035)); return np.array([p[0] * k, p[1] * k, p[2]])


def scarti_dei_vestiti():
    """La testa è la stessa in tutti i vestiti, ma ognuno la tiene un po' più su o più avanti rispetto all'osso: di quanto (metri, assi di Blender)."""
    def punti(f): t = Testa(f); i = np.unique(t.tri); return {tuple(np.round(t.uvv[j], 1)): t.v0[j] for j in i if t.v0[j, 2] > 1.62}
    base = punti(os.path.join(GIOCO, "uccio.fbx")); colletto("uccio.fbx", np.zeros(3), CAPPUCCIO); r = {"uccio": np.zeros(3)}
    for f in sorted(os.listdir(GIOCO)):
        if not (f.startswith("uccio_") and f.endswith(".fbx")): continue
        q = punti(os.path.join(GIOCO, f)); d = np.array([q[k] - base[k] for k in base if k in q]); m = np.median(d, 0); r[f[:-4]] = m
        colletto(f, m, COLLETTI); giusti = (np.abs(d - m).max(1) < 2e-4).mean(); print("VESTITO", f, np.round(m * 1000, 1), "mm, uguali %.0f%%" % (giusti * 100))
        if giusti < .95: raise SystemExit(f + ": la testa non è più quella di uccio.fbx, il cranio va rifatto")
    return r


def main():
    global rng
    arg = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    fuori = os.path.abspath(arg[arg.index("--fuori") + 1] if "--fuori" in arg else os.path.join(QUI, "..", "Modelli", "barbiere")); os.makedirs(fuori, exist_ok=True)
    tutti = ["base"] + ["capelli_" + k for k in CAPELLI] + ["barba_" + k for k in BARBE]; solo = arg[arg.index("--solo") + 1].split(",") if "--solo" in arg else tutti
    for x in solo:
        if x not in tutti: raise SystemExit("non conosco " + x + "; ci sono: " + ", ".join(tutti))
    scarti = scarti_dei_vestiti() if "base" in solo or any(x[8:] in ("lunghi", "mullet", "mullet_lungo", "caschetto", "wolfcut", "wolfcut_lungo") for x in solo) else {}
    b = Barbiere()
    if "base" in solo:
        rng = np.random.default_rng(1); scrivi_png(os.path.join(fuori, "viso_rasato.png"), b.pulita()); scrivi_png(os.path.join(fuori, "ciocche.png"), foglio(b.R))
        d = b.v - b.t.v0; i = np.where(np.linalg.norm(d, axis=1) > 2e-5)[0]; u = lambda a: [round(float(-a[0]), 5), round(float(a[2]), 5), round(float(a[1]), 5)]      # assi di Unity
        json.dump({"nota": "punti della testa di Uccio a riposo (metri, assi di Unity) e spostamento quando i capelli non ci sono; da Tools/barbe_capelli.py", "vestiti": {k: u(a) for k, a in scarti.items()}, "punti": [u(b.t.v0[j]) + u(d[j]) for j in i]}, open(os.path.join(fuori, "cranio.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print("SCRITTO base", len(i), "punti del cranio")
    im = bpy.data.images.new("ciocche", 8, 8, alpha=True); im.filepath_raw = os.path.join(fuori, "ciocche.png"); mat = materiale("uccio_ciocche", im)
    for x in solo:
        if x == "base": continue
        che, id = x.split("_", 1); rng = np.random.default_rng(sum(map(ord, x))); s, pz = getattr(b, id if che == "capelli" else "b_" + id)(); scrivi_png(os.path.join(fuori, x + ".png"), s.finito()); tri = 0
        if pz and pz.F:
            o = pz.oggetto(x, mat); tri = sum(len(f) - 2 for f in pz.F)
            if che == "barba": forme_del_viso(b, o)
            bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
            bpy.ops.export_scene.fbx(filepath=os.path.join(fuori, x + ".fbx"), use_selection=True, bake_anim=False, path_mode='RELATIVE', embed_textures=False, apply_scale_options='FBX_SCALE_UNITS', axis_forward='Z')
        print("SCRITTO", x, tri, "triangoli")


if __name__ == "__main__": main()
