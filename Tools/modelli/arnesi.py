"""
Le cose che la gente di paese tiene in mano (Core/Arnese.cs). Non vuole Blender:

    python3 Tools/modelli/arnesi.py       # scrive Textures/props/put_arnesi.png e Props/<nome>.json

    scopa              di saggina; y lungo il manico, zero dove tocca terra
    bastone            da passeggio, col manico ricurvo; y in su, zero in punta
    chitarra           classica; y verso la paletta, z dalla parte delle corde, zero al centro della buca
    chitarra_custodia  aperta per terra con gli spiccioli; z verso il coperchio, y in su
    sedia_paglia       la seggia impagliata che si porta fuori dalla porta; lo schienale a -z, zero a terra
    zappa              manico di legno e lama; y lungo il manico dalla parte delle mani, la lama verso z, zero all'occhio del ferro
    pertica            la canna lunga con cui si battono gli ulivi; zero in fondo, y verso la punta
    rete_olive         la rete verde stesa sotto l'ulivo, con le olive cadute (texture sua, put_rete.png); y in su, zero a terra
    carriola           piena di pietre; le stanghe verso -z, zero a terra
    pietra_muro        una pietra del muretto a secco, zero al centro
    busta_1, busta_2   la spesa: sacchetto del supermercato, e di carta col pane; zero dove stringe la mano, pende in giu'

Misure vere, in metri; una texture sola da 512.
"""
import json
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

QUI = os.path.dirname(os.path.abspath(__file__))
RISORSE = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento")
L = 512
# i riquadri della texture: x, y, larghezza, altezza in pixel, dall'alto
RIQ = {"tavola": (0, 0, 208, 272), "fasce": (208, 0, 112, 136), "tastiera": (320, 0, 32, 272), "paletta": (352, 0, 48, 96), "legno": (400, 0, 112, 136),
       "saggina": (208, 136, 112, 136), "nero": (352, 96, 48, 176), "velluto": (400, 136, 112, 136), "metallo": (0, 272, 48, 48), "soldi": (48, 272, 64, 48),
       "plastica": (0, 320, 192, 192), "carta": (192, 320, 128, 192), "pane": (320, 320, 96, 96), "verdura": (416, 320, 96, 96), "osso": (112, 272, 48, 48),
       "corde": (160, 272, 48, 48), "spago": (208, 272, 48, 48), "arancia": (256, 272, 48, 48), "paglia": (320, 416, 96, 96),
       "pietra": (416, 416, 96, 96), "ruggine": (304, 272, 48, 48), "olive": (352, 272, 64, 48), "vernice": (416, 272, 48, 48), "ferro": (464, 272, 48, 48)}
TAVOLA = (-0.190, 0.190, -0.335, 0.160)                     # che pezzo di chitarra copre il riquadro "tavola"


def texture():
    r = np.random.default_rng(7)
    im = np.zeros((L, L, 3))

    def nuvole(w, h, px, py):
        g = Image.fromarray((r.random((h // py + 2, w // px + 2)) * 255).astype(np.uint8))
        return np.asarray(g.resize((w, h), Image.BICUBIC), float) / 255

    def tinta(a, b, k):
        k = np.clip(k, 0, 1)[..., None]
        return np.array(a, float) * (1 - k) + np.array(b, float) * k

    def metti(che, a):
        x, y, w, h = RIQ[che]
        im[y:y + h, x:x + w] = a

    def vene(che, a, b, fitte=3, lungo=60):                  # venature lungo y
        x, y, w, h = RIQ[che]
        return tinta(a, b, nuvole(w, h, fitte, lungo) * 0.7 + nuvole(w, h, 24, 90) * 0.5 - 0.1)

    # la tavola: abete, la rosetta attorno alla buca, il battipenna
    x, y, w, h = RIQ["tavola"]
    a = vene("tavola", (226, 176, 104), (190, 130, 66), 2, 120)
    X = TAVOLA[0] + (np.arange(w) + 0.5) / w * (TAVOLA[1] - TAVOLA[0])
    Y = TAVOLA[3] - (np.arange(h) + 0.5) / h * (TAVOLA[3] - TAVOLA[2])
    X, Y = np.meshgrid(X, Y)
    d, ang = np.hypot(X, Y), np.arctan2(Y, X)
    a[d < 0.064] = (70, 34, 18)
    a[(d < 0.061) & (np.sin(ang * 46) * np.sin((d - 0.049) * 520) > 0)] = (176, 112, 54)
    for q in (0.0625, 0.0505, 0.0485):
        a[np.abs(d - q) < 0.0012] = (232, 208, 160)
    a[d < 0.0428] = (26, 15, 9)
    metti("tavola", a)
    metti("fasce", vene("fasce", (112, 52, 26), (62, 26, 14), 4, 70))
    metti("legno", vene("legno", (186, 134, 78), (136, 88, 46), 5, 60))
    # la tastiera coi tasti d'ottone: dal capotasto (in alto) alla buca, alle distanze vere
    x, y, w, h = RIQ["tastiera"]
    a = vene("tastiera", (48, 28, 20), (30, 17, 12), 3, 40)
    for n in range(1, 20):
        k = (0.65 - 0.65 / 2 ** (n / 12)) / 0.435
        if k < 1:
            a[int(k * h):int(k * h) + 2] = (206, 186, 130)
    metti("tastiera", a)
    a = vene("paletta", (88, 42, 24), (52, 24, 14), 4, 50)
    for cx in (16, 32):
        a[18:72, cx - 3:cx + 3] = (18, 10, 7)
    metti("paletta", a)
    # la saggina: steli, e tre cuciture di spago
    x, y, w, h = RIQ["saggina"]
    a = tinta((206, 164, 88), (136, 92, 40), nuvole(w, h, 2, 50) * 0.9 + nuvole(w, h, 14, 30) * 0.3 - 0.1)
    for k in (0.22, 0.34, 0.46):
        a[int(k * h):int(k * h) + 4] = (150, 40, 34)
        a[int(k * h) + 4:int(k * h) + 5] *= 0.6
    a[int(h * 0.86):] *= np.linspace(1, 0.72, h - int(h * 0.86))[:, None, None]
    metti("saggina", a)
    for che, c, s in (("nero", (34, 32, 34), 9), ("velluto", (118, 22, 32), 14), ("metallo", (176, 172, 160), 10), ("osso", (232, 224, 200), 6), ("corde", (214, 206, 186), 6),
                      ("spago", (150, 40, 34), 10), ("arancia", (226, 120, 30), 14)):
        x, y, w, h = RIQ[che]
        metti(che, np.array(c, float) + (nuvole(w, h, 6, 6)[..., None] - 0.5) * s * 2)
    x, y, w, h = RIQ["soldi"]
    a = np.zeros((h, w, 3)) + (196, 150, 70)
    a[:, w // 2:] = (150, 168, 150)                          # mezza moneta, mezza banconota
    a[4:h - 4, w // 2 + 4:w - 4] = (176, 190, 168)
    a[14:34, w // 2 + 10:w // 2 + 20] = (120, 140, 126)
    metti("soldi", a)
    # il sacchetto: bianco lucido, pieghe che salgono ai manici, due fasce verdi senza nessuna marca
    x, y, w, h = RIQ["plastica"]
    u, v = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    pieghe = np.sin(u * 44 + np.sin(v * 9 + u * 6) * 1.6) * np.clip(1.1 - v * 1.3, 0, 1) + nuvole(w, h, 20, 34) * 1.6 - 0.8
    a = np.array((226, 228, 226), float) + pieghe[..., None] * 13
    for k, t in ((0.52, 0.045), (0.60, 0.018)):
        a = np.where((np.abs(v - k) < t)[..., None], np.array((44, 128, 76)) + pieghe[..., None] * 9, a)
    metti("plastica", a)
    x, y, w, h = RIQ["carta"]
    u, v = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    a = tinta((196, 158, 108), (168, 128, 82), nuvole(w, h, 12, 18)) + (r.random((h, w, 1)) - 0.5) * 9
    a[:, [int(w * k) for k in (0.25, 0.5, 0.75)]] *= 0.82
    a[int(h * 0.03):int(h * 0.05)] *= 0.86
    metti("carta", a)
    x, y, w, h = RIQ["pane"]
    u, v = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    a = tinta((206, 142, 72), (150, 86, 38), nuvole(w, h, 20, 20) * 0.9)
    for k in (0.2, 0.5, 0.8):
        g = np.exp(-(((v - k - 0.15 * (u - 0.5)) / 0.05) ** 2))[..., None] * 0.7
        a = a * (1 - g) + np.array((234, 202, 146)) * g
    metti("pane", a)
    metti("verdura", tinta((72, 118, 42), (128, 166, 74), nuvole(RIQ["verdura"][2], RIQ["verdura"][3], 5, 40)))
    # la paglia intrecciata: quattro spicchi di corda che si chiudono al centro
    x, y, w, h = RIQ["paglia"]
    u, v = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h))
    giri = np.maximum(np.abs(u), np.abs(v))
    a = tinta((214, 178, 104), (150, 112, 54), 0.5 + 0.5 * np.sin(giri * 60) + (nuvole(w, h, 6, 6) - 0.5) * 0.6)
    a[np.abs(np.abs(u) - np.abs(v)) < 0.03] *= 0.7
    metti("paglia", a)
    # la pietra leccese dei muretti, coi licheni; ferro, ruggine, vernice verde scrostata; un mucchio di olive
    r = np.random.default_rng(21)
    w, h = RIQ["pietra"][2:]
    a = tinta((206, 196, 172), (158, 148, 126), nuvole(w, h, 14, 14) * 0.8 + nuvole(w, h, 4, 4) * 0.35 - 0.1)
    a = np.where((nuvole(w, h, 11, 11) > 0.74)[..., None], a * 0.5 + np.array((120, 116, 100)) * 0.5, a)
    a = np.where((nuvole(w, h, 9, 9) > 0.82)[..., None], a * 0.45 + np.array((196, 158, 74)) * 0.55, a)
    metti("pietra", a * 0.92)
    metti("ruggine", tinta((122, 74, 44), (84, 50, 34), nuvole(48, 48, 6, 6)))
    metti("ferro", tinta((120, 120, 118), (74, 70, 66), nuvole(48, 48, 5, 9)))
    k = nuvole(48, 48, 6, 6)
    metti("vernice", np.where((k > 0.68)[..., None], np.array((116, 70, 42)), tinta((52, 92, 66), (36, 70, 50), nuvole(48, 48, 9, 9))))
    metti("olive", mucchio(r, 64, 48, 150))
    out = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))
    out.save(os.path.join(RISORSE, "Textures", "props", "put_arnesi.png"), optimize=True)


def mucchio(r, w, h, n, sfondo=(44, 50, 24)):
    """Olive viste da sopra, una sull'altra: verdi, qualcuna gia' viola."""
    a = np.zeros((h, w, 3)) + sfondo
    X, Y = np.meshgrid(np.arange(w), np.arange(h))
    for _ in range(n):
        oliva(a, X, Y, r, r.uniform(0, w), r.uniform(0, h), 3.4)
    return a


def oliva(a, X, Y, r, cx, cy, lungo):
    g, c = r.uniform(0, np.pi), np.array(((112, 126, 48), (134, 142, 62), (86, 98, 40), (72, 46, 58), (46, 34, 46))[r.integers(0, 5)], float)
    u, v = (X - cx) * np.cos(g) + (Y - cy) * np.sin(g), -(X - cx) * np.sin(g) + (Y - cy) * np.cos(g)
    d = np.hypot(u / lungo, v / (lungo * 0.68))
    a[d < 1.18] *= 0.72
    k = d < 1
    a[k] = c * (1.12 - 0.5 * d[k][:, None] ** 2)
    a[np.hypot(X - cx + lungo * 0.25, Y - cy + lungo * 0.25) < lungo * 0.22] += 45


RETE, LATO_RETE = 5.6, 512


def texture_rete():
    """Maglia fitta verde, le pieghe, le foglie secche e le olive cadute (di piu' dove pende la chioma)."""
    r = np.random.default_rng(33)
    X, Y = np.meshgrid(np.arange(LATO_RETE), np.arange(LATO_RETE))
    g = lambda p: np.asarray(Image.fromarray((r.random((LATO_RETE // p + 2,) * 2) * 255).astype(np.uint8)).resize((LATO_RETE,) * 2, Image.BICUBIC), float) / 255
    a = np.array((40, 84, 46), float) + (g(60) - 0.5)[..., None] * 34 + (g(14) - 0.5)[..., None] * 16
    a *= np.where((X % 4 == 0) | (Y % 4 == 0), 1.16, 0.90)[..., None]                       # la maglia
    for _ in range(9):                                                                       # pieghe
        q, c = r.uniform(0, np.pi), r.uniform(0.15, 0.85, 2) * LATO_RETE
        d = (X - c[0]) * np.sin(q) - (Y - c[1]) * np.cos(q) + np.sin((X + Y) * 0.02 + q * 9) * 7
        lungo = np.exp(-(((X - c[0]) * np.cos(q) + (Y - c[1]) * np.sin(q)) / 120) ** 2)
        a *= (1 + 0.24 * lungo * (np.exp(-((d - 2) / 3) ** 2) - np.exp(-((d + 3) / 4) ** 2)))[..., None]
    for _ in range(420):                                                                     # foglie d'ulivo
        cx, cy, q, c = *r.uniform(0, LATO_RETE, 2), r.uniform(0, np.pi), ((122, 128, 84), (142, 126, 78), (92, 106, 66))[r.integers(0, 3)]
        u, v = (X - cx) * np.cos(q) + (Y - cy) * np.sin(q), -(X - cx) * np.sin(q) + (Y - cy) * np.cos(q)
        a[np.hypot(u / 2.9, v / 0.9) < 1] = c
    for _ in range(900):
        q, d = r.uniform(0, 2 * np.pi), abs(r.normal(0.27, 0.10)) * LATO_RETE
        x, y = int(LATO_RETE / 2 + np.cos(q) * d), int(LATO_RETE / 2 + np.sin(q) * d)
        if 3 < x < LATO_RETE - 4 and 3 < y < LATO_RETE - 4:
            p = np.s_[y - 3:y + 4, x - 3:x + 4]
            oliva(a[p], X[p], Y[p], r, x, y, 1.45)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(os.path.join(RISORSE, "Textures", "props", "put_rete.png"), optimize=True)


class Forma:
    """Un pezzo per volta: dentro un pezzo le normali sono lisce, fra due pezzi c'e' lo spigolo."""
    def __init__(self):
        self.v, self.n, self.uv, self.t = [], [], [], []

    def pezzo(self, V, UV, T, che):
        V, UV, T = np.asarray(V, float), np.clip(np.asarray(UV, float), 0, 1), np.asarray(T, int)
        k = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
        T, k = T[np.linalg.norm(k, axis=1) > 1e-11], k[np.linalg.norm(k, axis=1) > 1e-11]
        _, g = np.unique(np.round(V, 6), axis=0, return_inverse=True)
        g = g.ravel()
        s = np.zeros((g.max() + 1, 3))
        for j in range(3):
            np.add.at(s, g[T[:, j]], k)
        N = s[g] / np.maximum(np.linalg.norm(s[g], axis=1), 1e-12)[:, None]
        x, y, w, h = RIQ[che]
        m = 1.5
        base = sum(len(q) for q in self.v)
        self.v.append(V); self.n.append(N); self.t.append(T + base)
        self.uv.append(np.c_[(x + m + UV[:, 0] * (w - 2 * m)) / L, 1 - (y + m + UV[:, 1] * (h - 2 * m)) / L])
        return self

    def griglia(self, P, che, uv=None, chiuso=False, rovescia=False, due=False):
        """P [file, colonne, 3]; il dritto e' dalla parte di (colonna dopo) x (fila dopo)."""
        P = np.asarray(P, float)
        if chiuso:
            P = np.concatenate([P, P[:, :1]], 1)
        n, m = P.shape[:2]
        if uv is None:
            u, w = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, n))
            uv = np.stack([u, w], 2)
        elif chiuso and uv.shape[1] == m - 1:
            uv = np.concatenate([uv, uv[:, :1]], 1)
        a = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)[None]).ravel()
        T = np.concatenate([np.c_[a, a + 1, a + m], np.c_[a + 1, a + m + 1, a + m]])
        if rovescia:
            T = T[:, ::-1]
        self.pezzo(P.reshape(-1, 3), uv.reshape(-1, 2), T, che)
        if due:
            self.pezzo(P.reshape(-1, 3), uv.reshape(-1, 2), T[:, ::-1], che)
        return self

    def tubo(self, punti, raggi, che, lati=8, schiaccia=1.0, tappi=True):
        p = np.asarray(punti, float)
        raggi = np.broadcast_to(np.asarray(raggi, float), len(p))
        d = np.gradient(p, axis=0)
        d /= np.linalg.norm(d, axis=1)[:, None]
        x = np.array([1.0, 0, 0]) if abs(d[0][0]) < 0.9 else np.array([0, 0, 1.0])
        file = []
        for q, t, r in zip(p, d, raggi):
            x = x - t * (x @ t); x /= np.linalg.norm(x)
            y = np.cross(t, x)
            a = np.arange(lati) * 2 * np.pi / lati
            file.append(q + r * (np.cos(a)[:, None] * x + np.sin(a)[:, None] * y * schiaccia))
        if tappi:
            file = [np.repeat(p[:1], lati, 0)] + file + [np.repeat(p[-1:], lati, 0)]
        return self.griglia(np.stack(file), che, chiuso=True)

    def scatola(self, c, m, che):
        c, m = np.asarray(c, float), np.asarray(m, float) / 2
        for k in range(3):
            for s in (-1, 1):
                a, b = (k + 1) % 3, (k + 2) % 3
                q = np.zeros((2, 2, 3))
                for i in range(2):
                    for j in range(2):
                        q[i, j, k], q[i, j, a], q[i, j, b] = s, 2 * j - 1, 2 * i - 1
                self.griglia(c + q * m, che, rovescia=s < 0)
        return self

    def salva(self, nome, foglio="put_arnesi"):
        v, n, uv, t = np.concatenate(self.v), np.concatenate(self.n), np.concatenate(self.uv), np.concatenate(self.t)
        verso = (np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]) * n[t].mean(1)).sum(1) > 0
        assert verso.mean() > 0.9, nome + ": facce girate al contrario, in Unity si vedrebbe dall'interno"
        d = {"materials": [{"name": "arnesi" if foglio == "put_arnesi" else foglio[4:], "tex": "props/" + foglio, "cutout": False, "color": [1, 1, 1]}],
             "parts": [{"m": 0, "v": [round(float(x), 5) for x in v.ravel()], "n": [round(float(x), 3) for x in n.ravel()],
                        "uv": [round(float(x), 4) for x in uv.ravel()], "t": [int(x) for x in t.ravel()]}]}      # come gli altri pezzi in Props: (b-a) x (c-a) guarda fuori, con la normale
        json.dump(d, open(os.path.join(RISORSE, "Props", nome + ".json"), "w"), separators=(",", ":"))
        print(f"{nome:18s} {len(t):5d} triangoli, cm", np.round(np.ptp(v, axis=0) * 100).astype(int))


def curva(punti, n):
    """Catmull-Rom per i punti dati."""
    p = np.asarray(punti, float)
    q = np.concatenate([[2 * p[0] - p[1]], p, [2 * p[-1] - p[-2]]])
    out = []
    for s in np.linspace(0, len(p) - 1, n):
        i = min(int(s), len(p) - 2); u = s - i
        a, b, c, d = q[i:i + 4]
        out.append(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(out)


CONTORNO = [(0, -0.330), (0.085, -0.326), (0.155, -0.288), (0.183, -0.205), (0.168, -0.120), (0.128, -0.045), (0.118, 0.005), (0.130, 0.060), (0.140, 0.100), (0.122, 0.142), (0.062, 0.155), (0, 0.155)]


def sagoma(f, fondo, che, x0=1.0, n=30, rovescia=False, uv=None, y0=0.0):
    """Il piano della cassa della chitarra, a z = fondo."""
    c = curva(CONTORNO, n) * [x0, x0] + [0, y0]
    col = np.array([-1, -0.5, 0, 0.5, 1.0])
    P = np.stack([np.c_[c[:, 0] * k, c[:, 1], np.full(n, fondo)] for k in col], 1)
    return f.griglia(P, che, uv=uv(P) if uv else None, rovescia=rovescia)


def giro(n=30, x0=1.0):
    c = curva(CONTORNO, n) * x0
    return np.concatenate([c, (c * [-1, 1])[::-1][1:-1]])


def chitarra():
    f = Forma()
    dentro = lambda P: np.stack([(P[..., 0] - TAVOLA[0]) / (TAVOLA[1] - TAVOLA[0]), (TAVOLA[3] - P[..., 1]) / (TAVOLA[3] - TAVOLA[2])], 2)
    sagoma(f, 0.0, "tavola", uv=dentro)
    sagoma(f, -0.095, "fasce", rovescia=True)
    g = giro()
    f.griglia(np.stack([np.c_[g, np.full(len(g), z)] for z in (-0.095, -0.0475, 0.0)]), "fasce", chiuso=True)
    f.griglia(np.stack([np.c_[g * k, np.full(len(g), z)] for k, z in ((1.0, -0.0005), (1.006, 0.0005), (0.985, 0.0012))]), "osso", chiuso=True)      # il filetto chiaro sul bordo
    # manico: dietro tondo, davanti la tastiera coi tasti
    a = np.linspace(0, np.pi, 7)
    f.griglia(np.stack([np.c_[np.cos(a) * r, np.full(7, y), -np.sin(a) * 0.021] for y, r in ((0.150, 0.030), (0.315, 0.028), (0.487, 0.026))]), "fasce")
    f.griglia(np.array([[(x, y, z) for x in (-0.022, 0, 0.022)] for y, z in ((0.155, -0.088), (0.165, -0.05), (0.195, -0.019))]), "fasce")          # il tacco
    for lato in (-1, 1):
        f.griglia(np.array([[(lato * 0.022, 0.155, -0.088), (lato * 0.022, 0.155, 0)], [(lato * 0.022, 0.195, -0.019), (lato * 0.022, 0.195, 0)]]), "fasce", rovescia=lato > 0)
    tasti = np.array([[(-r, y, 0.006), (r, y, 0.006)] for y, r in ((0.480, 0.026), (0.045, 0.0305))])
    f.griglia(tasti, "tastiera", rovescia=True)
    for lato in (-1, 1):
        f.griglia(np.array([[(lato * 0.026, 0.480, -0.001), (lato * 0.026, 0.480, 0.006)], [(lato * 0.0305, 0.045, -0.001), (lato * 0.0305, 0.045, 0.006)]]), "nero", rovescia=lato < 0)
    f.scatola((0, 0.482, 0.005), (0.053, 0.006, 0.012), "osso")                                            # capotasto
    # paletta, un po' piegata all'indietro, coi bischeri
    P = lambda y, z: (0, 0.485 + y * 0.97, z - y * 0.24)
    for z, rov in ((0.002, True), (-0.016, False)):
        f.griglia(np.array([[(-r, *P(y, z)[1:]), (r, *P(y, z)[1:])] for y, r in ((0.19, 0.030), (0.17, 0.037), (0.02, 0.034), (0.0, 0.026))]), "paletta", rovescia=rov)
    for lato in (-1, 1):
        f.griglia(np.array([[(lato * r, *P(y, -0.016)[1:]), (lato * r, *P(y, 0.002)[1:])] for y, r in ((0.19, 0.030), (0.17, 0.037), (0.02, 0.034), (0.0, 0.026))]), "fasce", rovescia=lato > 0)
        for y in (0.045, 0.090, 0.135):
            q = np.array(P(y, -0.007))
            f.tubo([q + [lato * 0.034, 0, 0], q + [lato * 0.052, 0, 0]], 0.0028, "metallo", 5)
            f.tubo([q + [lato * 0.052, 0, -0.008], q + [lato * 0.052, 0, 0.008]], [0.007, 0.007], "osso", 6)
    f.griglia(np.array([[(-0.030, *P(0.19, -0.016)[1:]), (0.030, *P(0.19, -0.016)[1:])], [(-0.030, *P(0.19, 0.002)[1:]), (0.030, *P(0.19, 0.002)[1:])]]), "fasce", rovescia=True)
    # ponte e corde
    f.scatola((0, -0.170, 0.004), (0.176, 0.028, 0.008), "nero")
    f.scatola((0, -0.168, 0.010), (0.076, 0.004, 0.005), "osso")
    for i in range(6):
        k = (i - 2.5) / 2.5
        s = 0.0011 if i > 2 else 0.0016
        a, b = np.array([k * 0.029, -0.170, 0.0125]), np.array([k * 0.021, 0.484, 0.0112])
        f.griglia(np.array([[a - [s, 0, 0], a + [0, 0, 0.0008], a + [s, 0, 0]], [b - [s, 0, 0], b + [0, 0, 0.0008], b + [s, 0, 0]]]), "metallo" if i < 3 else "corde")
    f.salva("chitarra")


def custodia():
    f = Forma()
    g = giro(24, 1.12)
    collo = [(0.055, 0.19), (0.060, 0.50), (0.062, 0.72), (0.0, 0.735)]
    c = curva(CONTORNO, 22)[:-2] * 1.12
    c = np.concatenate([c, collo])
    g = np.concatenate([c, (c * [-1, 1])[::-1][1:-1]])
    terra = lambda p, y: np.c_[p[:, 1], np.full(len(p), y), p[:, 0]]                                       # di traverso, lunga sulla x
    f.griglia(np.stack([terra(g, y) for y in (0.0, 0.115)]), "nero", chiuso=True)
    f.griglia(np.stack([terra(g * 0.965, y) for y in (0.115, 0.03)]), "velluto", chiuso=True)
    f.griglia(np.stack([terra(g, 0.115), terra(g * 0.965, 0.115)]), "metallo", chiuso=True)
    n = len(c)
    P = np.stack([np.c_[c[:, 1] * 0.97, np.full(n, 0.03), c[:, 0] * 0.965 * k] for k in (-1, 0, 1)], 1)
    f.griglia(P, "velluto")
    # il coperchio, aperto all'indietro (z): gira attorno al fianco
    a = np.radians(108)
    z0 = 0.205
    def su(p, alto):
        u, h = z0 - p[:, 0], alto
        return np.c_[p[:, 1], 0.118 + u * np.sin(a), z0 - u * np.cos(a) + h]
    f.griglia(np.stack([su(g, 0.045), su(g, 0.0)]), "nero", chiuso=True, rovescia=True)
    for alto, che, rov in ((0.006, "velluto", True), (0.045, "nero", False)):
        P = np.stack([su(np.c_[c[:, 0] * k, c[:, 1]], alto) for k in (-1, 0, 1)], 1)
        f.griglia(P, che, rovescia=rov)
    r = np.random.default_rng(11)
    for i in range(26):
        x, z = r.normal(-0.10, 0.085), r.normal(0, 0.055)
        if x > 0.14 or x < -0.3 or abs(z) > 0.14:
            continue
        q, b = r.uniform(0.0095, 0.013), np.arange(8) * np.pi / 4
        y = 0.032 + r.uniform(0, 0.004)
        disco = np.stack([np.c_[x + np.cos(b) * q * k, np.full(8, h), z + np.sin(b) * q * k] for k, h in ((1, y - 0.002), (1, y + 0.001), (0, y + 0.0011))])
        f.griglia(disco, "soldi", uv=np.full((3, 8, 2), 0.2), chiuso=True, rovescia=True)
    for x, z, g_ in ((-0.16, 0.07, 0.5), (-0.03, -0.05, -0.8), (0.05, 0.05, 1.9)):                          # tre banconote
        u, w = np.array([np.cos(g_), 0, np.sin(g_)]), np.array([-np.sin(g_), 0, np.cos(g_)])
        P = np.array([[np.array([x, 0.039 + 0.006 * (i == 1), z]) + u * 0.060 * (i - 1) + w * 0.031 * j for j in (-1, 1)] for i in range(3)])
        f.griglia(P, "soldi", uv=np.array([[(0.53 + 0.46 * i / 2, 0.0), (0.53 + 0.46 * i / 2, 1.0)] for i in range(3)]), due=True)
    f.salva("chitarra_custodia")


def scopa():
    f = Forma()
    f.tubo([(0, 0.30, 0), (0, 0.9, 0), (0, 1.365, 0), (0, 1.38, 0)], [0.0125, 0.0125, 0.0120, 0.006], "legno", 8)
    f.tubo([(0, 0.325, 0), (0, 0.36, 0), (0, 0.405, 0)], [0.027, 0.021, 0.0145], "spago", 8)
    a = np.arange(20) * 2 * np.pi / 20
    r = np.random.default_rng(2)
    file = []
    for y, x, z in ((0.345, 0.026, 0.024), (0.30, 0.050, 0.030), (0.24, 0.088, 0.031), (0.17, 0.112, 0.029), (0.09, 0.132, 0.030), (0.0, 0.150, 0.034)):
        s = 1 + (r.uniform(-0.05, 0.05, 20) if y < 0.2 else 0)
        c = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** 0.75
        file.append(np.c_[c * x * s, np.full(20, y) + (r.uniform(0, 0.016, 20) if y == 0 else 0), np.sin(a) * z])
    f.griglia(np.stack(file), "saggina", chiuso=True)
    f.griglia(np.stack([file[-1], file[-1] * [0.0, 0, 0] + [0, 0.03, 0]]), "saggina", uv=np.stack([np.c_[a * 0 + 0.5, a * 0 + 0.97]] * 2), chiuso=True)
    f.salva("scopa")


def bastone():
    f = Forma()
    p = [(0, 0.0, 0), (0, 0.02, 0), (0, 0.45, 0), (0, 0.79, 0)] + [(0, 0.80 + np.sin(a) * 0.046, 0.046 - np.cos(a) * 0.046) for a in np.linspace(0.1, np.pi * 1.12, 9)]
    f.tubo(p, [0.011, 0.0095, 0.0098, 0.0115] + [0.0125] * 8 + [0.011], "fasce", 8)
    f.tubo([(0, 0.0, 0), (0, 0.035, 0)], [0.0135, 0.0125], "nero", 8)
    f.salva("bastone")


def sedia_paglia():
    f = Forma()
    for s in (-1, 1):
        f.tubo([(s * 0.185, 0, 0.17), (s * 0.19, 0.455, 0.175)], [0.014, 0.018], "legno", 7)
        f.tubo([(s * 0.16, 0, -0.19), (s * 0.165, 0.44, -0.165), (s * 0.17, 0.70, -0.195), (s * 0.172, 0.89, -0.235)], [0.014, 0.018, 0.016, 0.012], "legno", 7)
        for y, za, zd in ((0.14, 0.17, -0.18), (0.27, 0.172, -0.175)):
            f.tubo([(s * 0.186, y, za), (s * 0.162, y, zd)], 0.009, "legno", 6)
    for y in (0.19, 0.31):
        f.tubo([(-0.187, y, 0.171), (0.187, y, 0.171)], 0.009, "legno", 6)
    f.tubo([(-0.162, 0.24, -0.177), (0.162, 0.24, -0.177)], 0.009, "legno", 6)
    for y, z, alto in ((0.58, -0.18, 0.045), (0.70, -0.196, 0.045), (0.83, -0.222, 0.055)):                # le tre stecche, appena curve
        x = np.linspace(-0.168, 0.168, 7)
        zz = z - 0.018 * np.cos(x / 0.168 * np.pi / 2)
        for dz, rov in ((0.005, False), (-0.005, True)):
            f.griglia(np.stack([np.c_[x, np.full(7, y + alto / 2), zz + dz], np.c_[x, np.full(7, y - alto / 2), zz + dz]]), "legno", rovescia=not rov)
        f.griglia(np.stack([np.c_[x, np.full(7, y + alto / 2), zz + dz] for dz in (0.005, -0.005)]), "legno")
    # la seduta: un cuscino di paglia che gira sopra e sotto i traversi
    P, n = [], 9
    for i in range(n):
        v = i / (n - 1)
        largo = 0.168 + (0.196 - 0.168) * v
        P.append([(-largo + 2 * largo * j / (n - 1), 0.446 - 0.012 * np.sin(np.pi * v) * np.sin(np.pi * j / (n - 1)), -0.170 + 0.350 * v) for j in range(n)])
    P = np.array(P)
    f.griglia(P, "paglia", rovescia=True)
    f.griglia(P - [0, 0.03, 0], "paglia")
    bordo = np.concatenate([P[0], P[1:, -1], P[-1, ::-1][1:], P[::-1, 0][1:-1]])
    f.griglia(np.stack([bordo, bordo - [0, 0.03, 0]]), "paglia", uv=np.stack([np.c_[np.linspace(0, 1, len(bordo)), np.full(len(bordo), k)] for k in (0.0, 0.12)]), chiuso=True)
    f.salva("sedia_paglia")


def busta_1():
    """Il sacchetto di plastica, pieno: si tende in fondo e si stringe verso i due manici."""
    f = Forma()
    a = np.arange(20) * 2 * np.pi / 20
    r = np.random.default_rng(9)
    gonfia = 1 + r.uniform(-0.05, 0.07, 20)
    file = []
    for y, x, z, g in ((-0.475, 0.02, 0.015, 0), (-0.470, 0.085, 0.055, .5), (-0.44, 0.125, 0.080, 1), (-0.36, 0.142, 0.092, 1), (-0.27, 0.140, 0.082, 1), (-0.20, 0.130, 0.052, .6), (-0.155, 0.122, 0.030, .3)):
        file.append(np.c_[np.cos(a) * x * (1 + (gonfia - 1) * g), np.full(20, y), np.sin(a) * z * (1 + (gonfia - 1) * g)])
    f.griglia(np.stack(file[::-1]), "plastica", chiuso=True, rovescia=True)
    f.griglia(np.stack([file[-1], file[-1] * [0.9, 1, 0.8] - [0, 0.05, 0]]), "plastica", chiuso=True, rovescia=True)
    for lato in (-1, 1):                                                                                   # i manici: due strisce che si chiudono nella mano
        c = curva([(lato * 0.085, -0.165), (lato * 0.070, -0.110), (lato * 0.040, -0.045), (lato * 0.012, -0.008), (0, 0.002)], 8)
        largo = np.linspace(0.036, 0.011, 8)
        f.griglia(np.stack([np.c_[c, largo * s] for s in (-0.6, 0, 0.6)], 1), "plastica", due=True)
    f.tubo([(-0.045, 0, 0), (0.045, 0, 0)], 0.008, "osso", 6)
    # quello che spunta: il sedano e due arance
    for x, z, k in ((-0.05, 0.01, -0.3), (-0.03, -0.012, 0.1), (-0.06, -0.005, -0.1)):
        f.tubo([(x, -0.25, z), (x + k * 0.03, -0.14, z), (x + k * 0.10, -0.06, z + 0.01)], [0.010, 0.008, 0.016], "verdura", 6, 0.6)
    f.salva("busta_1")


def busta_2():
    """Il sacco di carta coi manici di cordino, e due filoni di pane che spuntano."""
    f = Forma()
    x, z, y0, y1 = 0.13, 0.075, -0.50, -0.17
    q = np.array([(-x, -z), (0, -z), (x, -z), (x, 0), (x, z), (0, z), (-x, z), (-x, 0)])
    dentro = np.array([1, 1, 1, 0.86, 1, 1, 1, 0.86])                                                      # la piega sui fianchi
    for i in range(8):
        j = (i + 1) % 8
        P = []
        for y, k in ((y1, dentro), (y1 - 0.12, 0.5 + 0.5 * dentro), (y0, np.ones(8))):
            P.append([(q[m][0] * k[m], y, q[m][1]) for m in (i, j)])
        f.griglia(np.array(P), "carta", uv=np.array([[(i / 8, w), ((i + 1) / 8, w)] for w in (0, 0.36, 1)]), due=True)
    f.scatola((0, y0 + 0.002, 0), (2 * x, 0.004, 2 * z), "carta")
    for s in (-1, 1):
        f.tubo([(-0.06, y1 - 0.01, s * z), (-0.055, -0.07, s * 0.035), (-0.03, -0.008, s * 0.005), (0.03, -0.008, s * 0.005), (0.055, -0.07, s * 0.035), (0.06, y1 - 0.01, s * z)], 0.0032, "osso", 5)
    f.tubo([(-0.045, 0, 0), (0.045, 0, 0)], 0.007, "osso", 6)
    for xx, zz, k, su in ((-0.055, 0.02, -0.12, 0.03), (0.06, -0.02, 0.16, -0.01)):
        f.tubo([(xx - k * 0.3, -0.42, zz), (xx - k * 0.1, -0.30, zz), (xx + k * 0.1, -0.16 + su, zz), (xx + k * 0.26, -0.09 + su, zz), (xx + k * 0.30, -0.075 + su, zz)], [0.030, 0.034, 0.033, 0.024, 0.010], "pane", 9)
    f.salva("busta_2")


def zappa():
    f = Forma()
    f.tubo([(0, -0.045, 0), (0, 0.10, 0), (0, 0.55, 0.004), (0, 1.12, 0), (0, 1.16, 0), (0, 1.168, 0)], [0.0185, 0.0175, 0.0155, 0.0160, 0.0165, 0.010], "legno", 8)
    f.tubo([(0, -0.030, 0), (0, 0.030, 0)], [0.027, 0.025], "ferro", 8)                                     # l'occhio
    lama = [(0.018, 0.000, 0.022, 0.006), (0.050, -0.004, 0.055, 0.005), (0.078, -0.016, 0.120, 0.004), (0.084, -0.034, 0.185, 0.003), (0.080, -0.046, 0.218, 0.001)]      # mezza larghezza, y, z, mezzo spessore
    for s, rov in ((1, True), (-1, False)):
        f.griglia(np.array([[(-x, y + s * k, z), (0, y + s * k, z), (x, y + s * k, z)] for x, y, z, k in lama]), "ferro", rovescia=rov)
    for s in (-1, 1):
        f.griglia(np.array([[(s * x, y - k, z), (s * x, y + k, z)] for x, y, z, k in lama]), "ferro", rovescia=s > 0)
    f.salva("zappa")


def pertica():
    f = Forma()
    y = np.linspace(0, 2.8, 9)
    f.tubo(np.c_[np.sin(y * 1.4) * 0.008, y, np.cos(y * 1.1) * 0.006 - 0.006], np.linspace(0.0175, 0.0095, 9), "legno", 7)
    for q in (0.42, 0.95, 1.50, 2.05, 2.50):                                                                # i nodi
        f.tubo([(np.sin(q * 1.4) * 0.008, q - 0.008, np.cos(q * 1.1) * 0.006 - 0.006), (np.sin(q * 1.4) * 0.008, q + 0.008, np.cos(q * 1.1) * 0.006 - 0.006)], 0.0205 - q * 0.0032, "legno", 7)
    f.salva("pertica")


def rete_olive():
    """Stesa a terra, coi bordi storti e qualche piega; un mucchietto di olive gia' raccolte con le mani."""
    f, n, r = Forma(), 17, np.random.default_rng(4)
    k = np.linspace(-1, 1, n)
    X, Z = np.meshgrid(k, k)
    b = r.uniform(-1, 1, (n, n))
    for _ in range(2):
        b = (b + np.roll(b, 1, 0) + np.roll(b, -1, 0) + np.roll(b, 1, 1) + np.roll(b, -1, 1)) / 5
    bordo = np.maximum(np.abs(X), np.abs(Z))
    y = 0.028 + np.clip(b, -0.3, 0.6) * 0.07
    y = np.where(bordo > 0.99, 0.010 + np.clip(b, 0, 1) * 0.03, y)
    m = RETE / 2
    P = np.stack([X * m * (1 + 0.05 * np.sin(Z * 5 + 1) + 0.03 * b), y, Z * m * (1 + 0.05 * np.sin(X * 4.3) - 0.03 * b)], 2)
    RIQ["rete"] = (0, 0, LATO_RETE, LATO_RETE)
    f.griglia(P, "rete", rovescia=True)
    f.salva("rete_olive", "put_rete")


def sasso(f, c, m, seme, che="pietra", giro=0.0):
    """Una pietra sbozzata: una scatola con gli spigoli mangiati. m: misure intere."""
    r, V = np.random.default_rng(seme), []
    for y, k in ((-1, 0.80), (-0.62, 1.0), (0.55, 0.97), (1, 0.74)):
        for i in range(10):
            a = 2 * np.pi * i / 10
            u, w = np.cos(a), np.sin(a)
            q = 1 / max(abs(u), abs(w)) ** 0.72                                             # quasi quadrata
            V.append((u * q * k * r.uniform(0.93, 1.06), y + r.uniform(-0.10, 0.10), w * q * k * r.uniform(0.93, 1.06)))
    V = np.array(V) * np.array(m) / 2
    V = V @ np.array([[np.cos(giro), 0, np.sin(giro)], [0, 1, 0], [-np.sin(giro), 0, np.cos(giro)]]) + c
    P = V.reshape(4, 10, 3)
    P = np.concatenate([np.repeat(P[:1].mean(1, keepdims=True), 10, 1), P, np.repeat(P[-1:].mean(1, keepdims=True), 10, 1)])
    u0 = r.uniform(0, 0.3, 2)
    for i in range(5):                                                                       # una fila per volta: fra una e l'altra c'e' lo spigolo
        uv = np.stack([np.stack([u0[0] + np.abs(np.linspace(-1, 1, 11)) * 0.66, np.full(11, u0[1] + (i + j) * 0.12)], 1) for j in range(2)])
        f.griglia(P[i:i + 2], che, uv=uv, chiuso=True, rovescia=True)


def pietra_muro():
    f = Forma()
    sasso(f, np.zeros(3), (0.27, 0.15, 0.20), 3)
    f.salva("pietra_muro")


def cassa_olive():
    """Una cassetta di legno piena d'olive: tre assi per lato, 46 x 32 x 25 cm."""
    f = Forma()
    for s in (-1, 1):
        for y in (0.045, 0.125, 0.205):
            f.scatola((0, y, s * 0.152), (0.46, 0.068, 0.011), "legno")
            f.scatola((s * 0.222, y, 0), (0.011, 0.068, 0.294), "legno")
        for z in (-1, 1):
            f.scatola((s * 0.208, 0.125, z * 0.137), (0.020, 0.25, 0.020), "legno")
    x, z = np.meshgrid(np.linspace(-0.216, 0.216, 5), np.linspace(-0.146, 0.146, 4))
    f.griglia(np.stack([x, 0.205 + 0.040 * (1 - (x / 0.216) ** 2) * (1 - (z / 0.146) ** 2) + 0.006 * np.sin(x * 60 + z * 47), z], 2), "olive", rovescia=True)
    f.salva("cassa_olive")


def carriola():
    f = Forma()
    # la vasca: larga sopra, piu' alta davanti
    giro = lambda y, x, za, zd: np.array([(-x, y, za), (0, y, za - 0.01), (x, y, za), (x, y, (za + zd) / 2), (x * 0.92, y, zd), (0, y, zd + 0.02), (-x * 0.92, y, zd), (-x, y, (za + zd) / 2)])
    sopra, sotto = giro(0.56, 0.30, -0.36, 0.44), giro(0.28, 0.18, -0.20, 0.20)
    sopra[3:, 1] += np.array([0.02, 0.05, 0.05, 0.05, 0.02])
    f.griglia(np.stack([sotto, sopra]), "vernice", chiuso=True, rovescia=False, due=True)
    f.griglia(np.stack([sotto, np.repeat(sotto.mean(0)[None], 8, 0)]), "vernice", chiuso=True, due=True)
    f.tubo(np.concatenate([sopra, sopra[:1]]), 0.011, "ruggine", 5, tappi=False)
    for s in (-1, 1):
        f.tubo([(s * 0.05, 0.19, 0.58), (s * 0.15, 0.27, 0.22), (s * 0.20, 0.33, -0.20), (s * 0.27, 0.52, -0.62), (s * 0.28, 0.56, -0.86)], 0.0155, "ferro", 7)
        f.tubo([(s * 0.28, 0.557, -0.76), (s * 0.28, 0.562, -0.875)], 0.020, "nero", 7)
        f.tubo([(s * 0.19, 0.32, -0.14), (s * 0.24, 0.015, -0.30)], 0.012, "ferro", 6)
        f.tubo([(s * 0.24, 0.012, -0.34), (s * 0.24, 0.012, -0.22)], 0.012, "ferro", 6)
    f.tubo([(-0.24, 0.10, -0.255), (0.24, 0.10, -0.255)], 0.008, "ferro", 5)
    f.tubo([(-0.065, 0.19, 0.58), (0.065, 0.19, 0.58)], 0.010, "ferro", 6)
    a = np.linspace(0, 2 * np.pi, 15)
    f.tubo(np.c_[a * 0, 0.19 + np.sin(a) * 0.145, 0.58 + np.cos(a) * 0.145], 0.044, "nero", 7, tappi=False)
    f.griglia(np.stack([np.c_[np.full(15, x), 0.19 + np.sin(a) * q, 0.58 + np.cos(a) * q] for x, q in ((0.022, 0.0), (0.022, 0.115), (-0.022, 0.115), (-0.022, 0.0))]), "ruggine", due=True)
    r = np.random.default_rng(12)
    for i, (x, y, z) in enumerate([(-0.12, 0.49, -0.17), (0.12, 0.49, -0.15), (-0.13, 0.50, 0.07), (0.12, 0.50, 0.09), (0.0, 0.51, 0.27), (-0.09, 0.61, -0.12), (0.11, 0.61, -0.04), (-0.02, 0.62, 0.14), (0.0, 0.725, -0.15)]):
        sasso(f, (x, y, z), (r.uniform(0.20, 0.235), r.uniform(0.12, 0.15), r.uniform(0.16, 0.20)), 40 + i, giro=r.uniform(-0.3, 0.3))
    f.salva("carriola")


def main():
    texture()
    texture_rete()
    for q in (scopa, bastone, sedia_paglia, chitarra, custodia, busta_1, busta_2, zappa, pertica, rete_olive, cassa_olive, carriola, pietra_muro):
        q()


if __name__ == "__main__":
    main()
