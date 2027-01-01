"""
Il panino con la mortadella che Uccio si mangia (Core/Spuntino.cs): sei forme, accese una alla volta nel gioco.

    panino_0  incartato, come lo porge il salumiere        panino_2..4  dopo ogni boccone, col morso
    panino_1  scartato, intero                             panino_5     la carta appallottolata

Un filone di grano duro tagliato in due, le fette che sporgono e la carta paglia attorno al capo che si tiene in mano. Non vuole Blender:

    python3 Tools/modelli/panino.py            # scrive Textures/props/put_panino.png e Props/panino_0..5.json

Coordinate di Unity: y verso il morso, zero dove stringe la mano; x la larghezza (dalla parte del palmo), z lo spessore. Le lunghezze sono
quelle di Lungo in Core/Spuntino.cs: si cambiano insieme.
"""
import json
import os
import re

import numpy as np
from PIL import Image, ImageFilter

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.join(QUI, "..", "..", "Assets", "Salento")
RISORSE = os.path.join(RADICE, "Resources", "Salento")


def lungo(cibo):
    """Le lunghezze prima di ogni boccone, dalla ricetta in Core/Spuntino.cs."""
    cs = open(os.path.join(RADICE, "Scripts", "Core", "Spuntino.cs"), encoding="utf-8").read()
    ricetta = re.search(r"Cibo " + cibo + r" = new Cibo\s*\{(.*?)\};", cs, re.S).group(1)
    return [float(x) for x in re.findall(r"([\d.]+)f", re.search(r"Lungo = new\[\] \{(.*?)\}", ricetta).group(1))]


LUNGO = lungo("Panino")
FONDO, LARGO, SPESSO = -0.055, 0.037, 0.031        # il capo in fondo, mezza larghezza, mezzo spessore
ORLO = 0.048                                        # fin dove arriva la carta aperta
RIQ = {"crosta": (0, 0), "mollica": (1, 0), "mortadella": (0, 1), "carta": (1, 1)}


def texture():
    r = np.random.default_rng(5)
    L = 128

    def nuvole(passo):
        g = Image.fromarray((r.random((L // passo + 2, L // passo + 2)) * 255).astype(np.uint8))
        return np.asarray(g.resize((L, L), Image.BICUBIC), float) / 255

    def tinta(a, b, k):
        k = np.clip(k, 0, 1)[..., None]
        return np.array(a) * (1 - k) + np.array(b) * k

    y, x = np.mgrid[0:L, 0:L] / L
    crosta = tinta((206, 142, 72), (150, 86, 38), nuvole(32) * 0.7 + nuvole(8) * 0.5 - 0.15)
    for a in (0.18, 0.43, 0.68, 0.93):              # i tagli del fornaio, chiari e infarinati
        d = np.abs(y - a - 0.12 * (x - 0.5) + 0.012 * np.sin(x * 20))
        crosta = crosta * (1 - 0.75 * np.exp(-(d / 0.028) ** 2))[..., None] + np.array((232, 198, 140)) * (0.75 * np.exp(-(d / 0.028) ** 2))[..., None]
    crosta += (r.random((L, L, 1)) - 0.5) * 16
    mollica = tinta((244, 226, 176), (226, 200, 142), nuvole(16))
    for _ in range(150):
        cx, cy, q = r.integers(0, L), r.integers(0, L), r.uniform(1, 3.4)
        m = ((x * L - cx) ** 2 + ((y * L - cy) * 1.5) ** 2) < q * q
        mollica[m] = (206, 174, 116)
    mort = tinta((238, 158, 152), (226, 136, 134), nuvole(16))
    for _ in range(26):
        cx, cy, q = r.integers(0, L), r.integers(0, L), r.uniform(3, 7)
        mort[((x * L - cx) ** 2 + ((y * L - cy) * 1.3) ** 2) < q * q] = (250, 228, 216)
    for _ in range(12):
        cx, cy = r.integers(0, L), r.integers(0, L)
        mort[((x * L - cx) ** 2 + (y * L - cy) ** 2) < 5] = (150, 170, 84)        # i pistacchi
    carta = tinta((214, 184, 128), (190, 156, 98), nuvole(32) * 0.8)
    for _ in range(16):                             # le pieghe
        a, b = r.uniform(0, np.pi), r.uniform(0, 1)
        d = (x - 0.5) * np.cos(a) + (y - 0.5) * np.sin(a) - (b - 0.5)
        carta += (np.exp(-(d / 0.008) ** 2) * 22 - np.exp(-((d - 0.018) / 0.01) ** 2) * 24)[..., None]
    unto = np.clip(nuvole(32) - 0.62, 0, 1)[..., None] * 1.6      # l'olio che passa
    carta = carta * (1 - unto * 0.45)
    img = np.zeros((L * 2, L * 2, 3))
    for (cx, cy), q in ((RIQ["crosta"], crosta), (RIQ["mollica"], mollica), (RIQ["mortadella"], mort), (RIQ["carta"], carta)):
        img[(1 - cy) * L:(2 - cy) * L, cx * L:(cx + 1) * L] = np.asarray(Image.fromarray(np.clip(q, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), float)
    Image.fromarray(img.astype(np.uint8)).save(os.path.join(RISORSE, "Textures", "props", "put_panino.png"))


class Forma:
    def __init__(self, nome="panino"):
        self.nome = nome
        self.v, self.uv, self.t, self.liscio = [], [], [], []

    def griglia(self, P, che, chiuso=True, rovescia=False, ripeti=(1.0, 1.0)):
        """P: [file, colonne, 3]. Gli spigoli vivi nascono da pezzi separati: dentro un pezzo le normali sono lisce."""
        n, m = P.shape[:2]
        q = P if not chiuso else np.concatenate([P, P[:, :1]], 1)
        c, base = q.shape[1], len(self.v)
        ox, oy = RIQ[che]
        for i in range(n):
            for j in range(c):
                u, w = j / (c - 1) * ripeti[0], i / max(n - 1, 1) * ripeti[1]
                self.v.append(q[i, j])
                self.uv.append(((ox + 0.03 + 0.94 * min(u, 1)) / 2, (oy + 0.03 + 0.94 * min(w, 1)) / 2))
        t = []
        for i in range(n - 1):
            for j in range(c - 1):
                a, b, d, e = base + i * c + j, base + i * c + j + 1, base + (i + 1) * c + j, base + (i + 1) * c + j + 1
                t += [(a, d, b), (b, d, e)]
        self.t += [x[::-1] for x in t] if rovescia else t
        return self

    def triangoli(self):
        v, t = np.array(self.v), np.array(self.t)
        k = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])
        buoni = np.linalg.norm(k, axis=1) > 1e-10
        t, k = t[buoni], k[buoni]
        n = np.zeros_like(v)
        for j in range(3):
            np.add.at(n, t[:, j], k)
        # il bordo che si chiude su se stesso: stessa normale dove i punti coincidono dentro lo stesso pezzo
        chiave = np.c_[np.round(v, 6), np.array([0 if u[0] < 0.5 else 1 for u in self.uv]), np.array([0 if u[1] < 0.5 else 1 for u in self.uv])]
        _, g = np.unique(chiave, axis=0, return_inverse=True)
        g = g.ravel()
        lato = np.sign(np.einsum("ij,ij->i", n, n[np.unique(g, return_index=True)[1]][g]) + 1e-12)      # dritto e rovescio della carta no
        s = np.zeros((g.max() + 1, 3))
        np.add.at(s, g[lato > 0], n[lato > 0])
        n = np.where((lato > 0)[:, None], s[g], n)
        return v, n / np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None], np.array(self.uv), t

    def salva(self, nome):
        v, n, uv, t = self.triangoli()
        d = {"materials": [{"name": self.nome, "tex": "props/put_" + self.nome, "cutout": False, "color": [1, 1, 1]}],
             "parts": [{"m": 0, "v": [round(float(x), 5) for x in v.ravel()], "n": [round(float(x), 3) for x in n.ravel()],
                        "uv": [round(float(x), 4) for x in uv.ravel()], "t": [int(x) for x in t.ravel()]}]}
        json.dump(d, open(os.path.join(RISORSE, "Props", nome + ".json"), "w"), separators=(",", ":"))
        print(nome, len(t), "triangoli, lungo", round(float(np.ptp(v[:, 1])) * 100, 1), "cm")


def grosso(y, lungo=LUNGO[0]):
    """Il filone è tondo ai capi."""
    a = np.clip((y - FONDO) / 0.030, 0, 1)
    b = np.clip((lungo - y) / 0.040, 0, 1)
    return np.sqrt(np.clip(1 - (1 - a) ** 2, 0, 1)) * np.sqrt(np.clip(1 - (1 - b) ** 2, 0, 1))


def taglio(x, z, lungo):
    """Dove finisce il pane dopo un morso: l'arco dei denti, più indietro in mezzo."""
    u = x / LARGO
    return lungo - 0.013 + 0.017 * u * u + 0.0022 * np.cos(u * 11) + 0.0015 * np.sin(z * 260)


def pane(f, lungo, intero):
    mezzi = np.linspace(0, np.pi, 11)
    for s in (1, -1):                               # sopra e sotto la mortadella
        X0, Z0 = np.cos(mezzi), np.sin(mezzi)
        giro = np.stack([np.r_[X0, np.linspace(-1, 1, 5)[1:-1]], np.r_[Z0, np.zeros(3)]], 1)     # mezzaluna: crosta e fetta di taglio
        nom = np.stack([giro[:, 0] * LARGO, s * (0.004 + giro[:, 1] * (SPESSO - 0.004))], 1)
        fine = np.full(len(nom), lungo - 0.0005) if intero else taglio(nom[:, 0], nom[:, 1], lungo)
        file = []
        for u in (0, 0.03, 0.08, 0.16, 0.3, 0.5, 0.7, 0.85, 0.95, 1.0):
            y = FONDO + 0.0005 + u * (fine - FONDO - 0.0005)
            k = np.maximum(grosso(y), 0.02)
            file.append(np.stack([nom[:, 0] * k, y, nom[:, 1] * k], 1))
        P = np.stack(file)
        f.griglia(P[:, :11], "crosta", chiuso=False, rovescia=s < 0)
        f.griglia(np.concatenate([P[:, 10:], P[:, :1]], 1), "mollica", chiuso=False, rovescia=s < 0)
        orlo = P[-1]
        if intero:
            f.griglia(np.stack([orlo, np.broadcast_to([0, lungo + 0.001, 0], orlo.shape)]), "crosta", rovescia=s < 0)
            continue
        c = orlo.mean(0)
        c[1] = taglio(0.0, s * 0.015, lungo) - 0.002
        cerchi = [orlo] + [np.stack([c[0] + (orlo[:, 0] - c[0]) * k, c[1] + (orlo[:, 1] - c[1]) * k ** 1.5 + 0.0012 * np.sin(np.arange(len(orlo)) * 2.1) * (0 < k), c[2] + (orlo[:, 2] - c[2]) * k], 1) for k in (0.55, 0.0)]
        f.griglia(np.stack(cerchi), "mollica", rovescia=s < 0, ripeti=(1, 1))


def mortadella(f, lungo, intero):
    """Tre fette ondulate che escono dai lati e dalla punta."""
    x = np.linspace(-1, 1, 9)
    for k, z in enumerate((-0.0026, 0.0, 0.0026)):
        file = []
        for u in np.linspace(0, 1, 9):
            fine = lungo - 0.005 if intero else taglio(x * LARGO, z, lungo) + 0.002
            y = 0.02 + u * (fine - 0.02)
            esce = np.clip((y - ORLO + 0.004) / 0.012, 0, 1)            # sotto la carta no
            largo = (LARGO - 0.001 + (0.0055 + 0.0015 * np.sin(u * 17 + k * 2)) * esce) * np.maximum(grosso(y), 0.3)
            onda = np.abs(x) ** 4 * 0.0035 * np.sin(u * 23 + k * 2.2 + x * 2)
            file.append(np.stack([x * largo, np.broadcast_to(y, x.shape), (z + onda) * np.maximum(grosso(y), 0.2)], 1))
        P = np.stack(file)
        f.griglia(P, "mortadella", chiuso=False, rovescia=True)
        f.griglia(P - [0, 0, 0.0009], "mortadella", chiuso=False)


def carta(f, alto, chiusa):
    """Attorno al capo che si tiene in mano, pizzicata in fondo; 'chiusa' = copre tutto e si pizzica anche davanti."""
    n = 22
    a = np.arange(n) / n * 2 * np.pi
    r = np.random.default_rng(11)
    file = []
    for i, u in enumerate((0.0, 0.05, 0.12, 0.3, 0.5, 0.7, 0.86, 0.94, 1.0)):
        y = FONDO - 0.012 + u * (alto - FONDO + 0.012)
        if chiusa:
            k = [0.25, 0.3, 0.72, 1, 1, 1, 0.9, 0.5, 0.16][i]
        else:
            k = [0.25, 0.3, 0.72, 1, 1, 1, 1.0, 1.04, 1.10][i]
        mosso = 1 + 0.05 * np.sin(a * 5 + u * 4) + r.uniform(-0.025, 0.025, n)
        orlo = (0.009 * np.sin(a * 3 + 1) + 0.005 * np.sin(a * 7)) * (u ** 6) * (0.4 if chiusa else 1)
        file.append(np.stack([np.cos(a) * (LARGO + 0.0035) * k * mosso, y + orlo, np.sin(a) * (SPESSO + 0.0035) * k * mosso], 1))
    P = np.stack(file)
    f.griglia(P, "carta")
    if not chiusa:
        f.griglia(P[3:] * [0.985, 1, 0.985], "carta", rovescia=True)


def palla(f):
    r = np.random.default_rng(3)
    a, file = np.arange(10) / 10 * 2 * np.pi, []
    for h in np.linspace(-np.pi / 2, np.pi / 2, 8):
        k = 0.021 * (1 + r.uniform(-0.22, 0.16, 10)) if abs(h) < 1.5 else np.full(10, 0.018)
        file.append(np.stack([np.cos(a) * np.cos(h) * k, np.sin(h) * k * 1.25, np.sin(a) * np.cos(h) * k], 1))
    f.griglia(np.stack(file), "carta")


def main():
    texture()
    f = Forma()
    carta(f, LUNGO[0] + 0.014, True)
    f.salva("panino_0")
    for i, l in enumerate(LUNGO):
        f = Forma()
        pane(f, l, i == 0)
        mortadella(f, l, i == 0)
        carta(f, ORLO, False)
        f.salva(f"panino_{i + 1}")
    f = Forma()
    palla(f)
    f.salva("panino_5")


if __name__ == "__main__":
    main()
