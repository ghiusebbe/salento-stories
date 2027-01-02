"""
Quello che si prende in mano al bar (Core/Spuntino.cs, Missions/AlBanco.cs): il pasticciotto, in cinque forme come il panino, e il caffè in ghiaccio; la tazzina del
tabacchi e di casa, e la moka (Missions/CaffeDellaMoka.cs).

    pasticciotto_0  incartato       pasticciotto_1  scartato, intero       pasticciotto_2, 3  morsi, con la crema      pasticciotto_4  il tovagliolo
    caffe_ghiaccio  il bicchiere    caffe_ghiaccio_cubetti  il ghiaccio    (il caffè lo disegna il gioco, perché resti in piano: Core/Liquido.cs)
    caffe_tazzina   la tazzina      caffe_tazzina_piattino  il piattino    moka   la caffettiera, zero sul manico      caffe_filo   il caffè che scende

Non vuole Blender:  python3 Tools/modelli/spuntini_bar.py
Coordinate di Unity: y verso il morso (o verso l'orlo), zero dove stringe la mano. Le misure del bicchiere sono le stesse di Core/Liquido.cs,
quelle della tazzina si leggono da Cibo.Tazzina (Core/Spuntino.cs).
"""
import json
import os
import re

import numpy as np
from PIL import Image, ImageFilter

import panino as P

LUNGO = P.lungo("Pasticciotto")
FONDO, LARGO, ALTO = -0.022, 0.033, 0.022               # il capo in fondo, mezza larghezza, mezza altezza: 10 x 6,6 x 4,4 cm
CARTA = -0.040                                          # il fondo del tovagliolo
RIQ = {"frolla": (0, 0), "crema": (1, 0), "pasta": (0, 1), "carta": (1, 1)}
LIQ = open(os.path.join(P.RADICE, "Scripts", "Core", "Liquido.cs"), encoding="utf-8").read()
G = {k: float(re.search(r"\b" + k + r" = (-?[\d.]+)f", LIQ).group(1)) for k in ("Fondo", "Orlo", "RaggioFondo", "RaggioOrlo", "MezzoCubetto")}

TAZZA = [float(x) for x in re.findall(r"(-?[\d.]+)f", re.search(r"Vaso = new\[\] \{(.*?)\}", open(os.path.join(P.RADICE, "Scripts", "Core", "Spuntino.cs"), encoding="utf-8").read()).group(1))]
PIEDE = -0.038                                          # il fondo della tazzina; il piattino è spesso altri 4,5 mm


def texture():
    r, L = np.random.default_rng(9), 128

    def nuvole(passo):
        g = Image.fromarray((r.random((L // passo + 2, L // passo + 2)) * 255).astype(np.uint8))
        return np.asarray(g.resize((L, L), Image.BICUBIC), float) / 255

    def tinta(a, b, k):
        k = np.clip(k, 0, 1)[..., None]
        return np.array(a) * (1 - k) + np.array(b) * k

    y, x = np.mgrid[0:L, 0:L] / L
    # u gira attorno al pasticciotto: in mezzo c'è la cima, lucida d'uovo e più scura; i fianchi restano chiari
    cima = np.exp(-((x - 0.5) / 0.20) ** 2)
    frolla = tinta((222, 166, 92), (176, 104, 44), cima * 0.75 + (nuvole(32) - 0.5) * 0.7 + (nuvole(8) - 0.5) * 0.35)
    frolla += (np.exp(-((x - 0.42) / 0.05) ** 2) * 20)[..., None] + (r.random((L, L, 1)) - 0.5) * 12
    crema = tinta((250, 218, 112), (238, 194, 78), nuvole(16)) + (r.random((L, L, 1)) - 0.5) * 6
    pasta = tinta((236, 200, 138), (214, 168, 100), nuvole(8)) + (r.random((L, L, 1)) - 0.5) * 18
    carta = tinta((246, 244, 238), (226, 222, 214), nuvole(32))
    for _ in range(14):
        a, b = r.uniform(0, np.pi), r.uniform(0, 1)
        d = (x - 0.5) * np.cos(a) + (y - 0.5) * np.sin(a) - (b - 0.5)
        carta += (np.exp(-(d / 0.008) ** 2) * 9 - np.exp(-((d - 0.018) / 0.01) ** 2) * 20)[..., None]
    fascia = np.abs((y * 3) % 1 - 0.5) < 0.035            # due righe azzurre sottili, da pasticceria
    carta[fascia] = carta[fascia] * 0.35 + np.array((74, 116, 158)) * 0.65
    def gira(q):                                          # u si chiude su se stesso: ai due capi lo stesso colore
        k = np.clip(1 - np.minimum(x, 1 - x) / 0.14, 0, 1)[..., None] * 0.5
        return q * (1 - k) + q[:, ::-1] * k
    frolla, carta = gira(frolla), gira(carta)
    img = np.zeros((L * 2, L * 2, 3))
    for (cx, cy), q in ((RIQ["frolla"], frolla), (RIQ["crema"], crema), (RIQ["pasta"], pasta), (RIQ["carta"], carta)):
        img[(1 - cy) * L:(2 - cy) * L, cx * L:(cx + 1) * L] = np.asarray(Image.fromarray(np.clip(q, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)), float)
    Image.fromarray(img.astype(np.uint8)).save(os.path.join(P.RISORSE, "Textures", "props", "put_pasticciotto.png"))


def taglio(x, z, lungo):
    u = x / LARGO
    return lungo - 0.010 + 0.013 * u * u + 0.0018 * np.cos(u * 10) + 0.0012 * np.sin(z * 300)


def giro(k=1.0, n=24):
    """Il profilo di traverso: sotto piatto e più stretto, com'è lo stampo, sopra a cupola. Si parte da sotto: la cima è a metà giro."""
    a = np.arange(n) / n * 2 * np.pi - np.pi / 2
    c, s = np.cos(a), np.sin(a)
    x = np.sign(c) * np.abs(c) ** 0.8 * LARGO * np.where(s < 0, 1 + 0.16 * s, 1)
    z = np.where(s > 0, s * ALTO, np.sign(s) * np.abs(s) ** 0.45 * ALTO * 0.80)
    return x * k, z * k


def pasta(f, lungo, intero):
    x, z = giro()
    cima = lungo - 0.0005 if intero else None
    file = []
    for u in (0.02, 0.06, 0.13, 0.24, 0.4, 0.58, 0.74, 0.86, 0.94, 0.985):
        fine = np.full(len(x), cima) if intero else taglio(x, z, lungo)
        y = FONDO + u * (fine - FONDO) if u < 0.98 or intero else fine
        k = np.sqrt(np.clip(1 - (1 - np.clip((y - FONDO) / 0.036, 0, 1)) ** 2, 0.02, 1)) * np.sqrt(np.clip(1 - (1 - np.clip((LUNGO[0] - y) / 0.036, 0, 1)) ** 2, 0.02, 1))
        file.append(np.stack([x * k, y, z * k], 1))
    Q = np.stack(file)
    f.griglia(Q, "frolla")
    f.griglia(np.stack([np.broadcast_to([0, FONDO, 0], Q[0].shape), Q[0]]), "frolla")
    if intero:
        f.griglia(np.stack([Q[-1], np.broadcast_to([0, lungo + 0.0005, 0], Q[0].shape)]), "frolla")
        return
    orlo = Q[-1]
    c = np.array([0, taglio(0.0, 0.0, lungo), 0.001])
    dentro = c + (orlo - c) * [0.80, 0.9, 0.72]           # la frolla è spessa mezzo centimetro, poi c'è la crema
    f.griglia(np.stack([orlo, dentro]), "pasta")
    gobba = c + (orlo - c) * [0.45, 0.5, 0.42] + [0, 0.0016, 0]
    f.griglia(np.stack([dentro, gobba, np.broadcast_to(c + [0, 0.0012, 0], orlo.shape)]), "crema")


def tovagliolo(f, alto, chiuso):
    n, r = 20, np.random.default_rng(21)
    x, z = giro(1.09, n)
    a = np.arange(n) / n * 2 * np.pi
    file = []
    for i, u in enumerate((0.0, 0.07, 0.16, 0.32, 0.5, 0.68, 0.84, 0.93, 1.0)):
        y = CARTA + u * (alto - CARTA)
        k = ([0.22, 0.26, 0.70, 1, 1.02, 1, 0.74, 0.30, 0.24] if chiuso else [0.22, 0.26, 0.66, 0.95, 1, 1.02, 1.04, 1.08, 1.13])[i]
        orlo = (0.007 * np.sin(a * 2 + 0.6) + 0.004 * np.sin(a * 5)) * u ** 6 * (0.3 if chiuso else 1)
        file.append(np.stack([x * k * (1 + r.uniform(-0.03, 0.03, n)), y + orlo, z * k * (1 + r.uniform(-0.03, 0.03, n))], 1))
    Q = np.stack(file)
    f.griglia(Q, "carta")
    if not chiuso:
        f.griglia(Q[3:] * [0.98, 1, 0.98], "carta", rovescia=True)


def palla(f):
    r, a, file = np.random.default_rng(4), np.arange(10) / 10 * 2 * np.pi, []
    for h in np.linspace(-np.pi / 2, np.pi / 2, 8):
        k = 0.018 * (1 + r.uniform(-0.22, 0.16, 10)) if abs(h) < 1.5 else np.full(10, 0.015)
        file.append(np.stack([np.cos(a) * np.cos(h) * k, np.sin(h) * k * 1.2, np.sin(a) * np.cos(h) * k], 1))
    f.griglia(np.stack(file), "carta")


def gira(profilo, n=20):
    """Un solido tondo attorno a y da una linea (raggio, altezza) che va dal basso verso l'alto sul fuori."""
    a = np.arange(n + 1) / n * 2 * np.pi
    p = np.array(profilo, float)
    d = np.gradient(p, axis=0)
    v, nn, t = [], [], []
    for (r, y), (dr, dy) in zip(p, d):
        k = np.hypot(dr, dy) or 1
        for q in a:
            v += [r * np.cos(q), y, r * np.sin(q)]
            nn += [dy / k * np.cos(q), -dr / k, dy / k * np.sin(q)]
    for i in range(len(p) - 1):
        for j in range(n):
            b, c = i * (n + 1) + j, (i + 1) * (n + 1) + j
            t += [b, c, b + 1, b + 1, c, c + 1]
    return v, nn, t


def parte(m, v, n, t):
    return {"m": m, "v": [round(float(x), 5) for x in v], "n": [round(float(x), 3) for x in n], "uv": [0] * (len(v) // 3 * 2), "t": t}


def scrivi(nome, materiali, parti):
    json.dump({"materials": [{"name": a, "color": c} for a, c in materiali], "parts": parti}, open(os.path.join(P.RISORSE, "Props", nome + ".json"), "w"), separators=(",", ":"))
    print(nome, sum(len(p["t"]) // 3 for p in parti), "triangoli")


def bicchiere():
    s, q = 0.0016, 0.006                                # vetro sottile, fondo spesso
    rf, ro, y0, y1 = G["RaggioFondo"] + s, G["RaggioOrlo"] + s, G["Fondo"] - q - 0.001, G["Orlo"]
    fuori = gira([(0.0005, y0), (rf - 0.002, y0), (rf, y0 + 0.002), (ro, y1)])
    dentro = gira([(ro - 0.0012, y1), (rf - s + 0.0003, G["Fondo"] - 0.0006), (0.0005, G["Fondo"] - 0.0006)])
    orlo = gira([(ro, y1 - 0.0016), (ro + 0.0003, y1 - 0.0004), (ro - 0.0006, y1 + 0.0005), (ro - 0.0016, y1 - 0.0004), (ro - 0.0014, y1 - 0.0016)])
    piede = gira([(0.0005, y0 + 0.0008), (rf - 0.0022, y0 + 0.0008), (rf - 0.0004, y0 + 0.0026)])
    scrivi("caffe_ghiaccio", [("vetro_chiaro", [0.8, 0.9, 0.95]), ("orlo_vetro", [0.80, 0.86, 0.85])], [parte(0, *fuori), parte(0, *dentro), parte(1, *orlo), parte(1, *piede)])


def cubetti():
    """Tre cubetti smussati, il pelo del caffè a y = 0: un terzo resta fuori."""
    m, v, nn, t = G["MezzoCubetto"] * 0.78, [], [], []
    for (cx, cz, g, su, k) in ((-0.0105, 0.004, 20, 0.0018, 1.0), (0.0095, 0.0085, 64, 0.0004, 0.92), (0.0045, -0.0115, 41, 0.0026, 0.96)):
        g = np.radians(g)
        R = np.array([[np.cos(g), 0, np.sin(g)], [0, 1, 0], [-np.sin(g), 0, np.cos(g)]]) @ np.array([[1, 0, 0], [0, 0.97, -0.24], [0, 0.24, 0.97]])
        for asse in range(3):
            for s in (-1, 1):
                e, b, c = np.eye(3)[asse] * s, np.eye(3)[(asse + 1) % 3], np.eye(3)[(asse + 2) % 3]
                i = len(v) // 3
                for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    w = R @ ((e + b * p * 0.86 + c * q * 0.86) * m * k) + [cx, su, cz]
                    v += list(w)
                    nn += list(R @ (e * 0.9 + (b * p + c * q) * 0.3) / 1.0)
                t += [i, i + 1, i + 2, i, i + 2, i + 3] if s > 0 else [i, i + 2, i + 1, i, i + 3, i + 2]      # in Unity il davanti è in senso orario
                # il bisello verso la faccia accanto
                for p in (-1, 1):
                    j = len(v) // 3
                    for w in (e + b * p * 0.86 - c * 0.86, e + b * p * 0.86 + c * 0.86, e * 0.86 + b * p + c * 0.86, e * 0.86 + b * p - c * 0.86):
                        v += list(R @ (w * m * k) + [cx, su, cz])
                        nn += list(R @ (e + b * p) * 0.707)
                    t += [j, j + 1, j + 2, j, j + 2, j + 3] if s * p < 0 else [j, j + 2, j + 1, j, j + 3, j + 2]
    scrivi("caffe_ghiaccio_cubetti", [("ghiaccio_bar", [0.86, 0.84, 0.80])], [parte(0, v, nn, t)])


def unisci(*pezzi):
    v, n, t = [], [], []
    for a, b, c in pezzi:
        t += [i + len(v) // 3 for i in c]
        v += a
        n += b
    return v, n, t


def sposta(p, d):
    return [x + d[i % 3] for i, x in enumerate(p[0])], p[1], p[2]


def tubo(punti, raggi, lati=8):
    """Un tondino lungo una linea nel piano x-y, chiuso ai capi; raggi: in x-y e di traverso."""
    c = np.array([[*q, 0] for q in punti], float)
    d = np.gradient(c, axis=0)
    d /= np.linalg.norm(d, axis=1)[:, None]
    v, nn, t = [], [], []
    for p, e, (r, z) in zip(c, d, raggi):
        fianco = np.array([-e[1], e[0], 0])
        for j in range(lati + 1):
            a = j / lati * 2 * np.pi
            v += list(p + fianco * r * np.cos(a) + np.array([0, 0, z]) * np.sin(a))
            w = fianco * np.cos(a) / r + np.array([0, 0, 1]) * np.sin(a) / z
            nn += list(w / np.linalg.norm(w))
    k = lati + 1
    for i in range(len(c) - 1):
        for j in range(lati):
            b, q = i * k + j, (i + 1) * k + j
            t += [b, b + 1, q, b + 1, q + 1, q]
    for i, segno in ((0, -1), (len(c) - 1, 1)):
        o = len(v) // 3
        v += list(c[i])
        nn += list(d[i] * segno)
        for j in range(lati + 1):
            v += v[(i * k + j) * 3:(i * k + j) * 3 + 3]
            nn += list(d[i] * segno)
        for j in range(lati):
            t += [o, o + 2 + j, o + 1 + j] if segno < 0 else [o, o + 1 + j, o + 2 + j]
    return v, nn, t


def tazzina():
    """Porcellana spessa, con un filo blu sotto l'orlo. Il manico sta verso x: in mano guarda via dal palmo."""
    f, o, rf, ro = TAZZA[:4]
    fuori = gira([(0.0005, PIEDE), (0.0175, PIEDE), (0.0185, PIEDE + 0.002), (0.0180, PIEDE + 0.004), (0.0235, f + 0.004), (0.0285, -0.012), (0.0315, 0.006), (ro + 0.0025, o - 0.002)], 24)
    orlo = gira([(ro + 0.0025, o - 0.002), (ro + 0.0022, o), (ro + 0.0012, o + 0.001), (ro, o + 0.0004), (ro - 0.0004, o - 0.001)], 24)
    dentro = gira([(ro - 0.0003, o - 0.001), (rf + 0.0003, f - 0.0005), (0.0005, f - 0.0005)], 24)
    manico = tubo([(0.029, 0.018), (0.039, 0.0205), (0.0475, 0.017), (0.051, 0.008), (0.048, -0.002), (0.040, -0.009), (0.028, -0.011)], [(0.0026, 0.0042)] * 7)
    filo = gira([(ro + 0.0017, o - 0.0078), (ro + 0.0026, o - 0.0075), (ro + 0.0029, o - 0.0052), (ro + 0.0022, o - 0.0049)], 24)
    bianco, blu = ("porcellana", [0.93, 0.92, 0.88]), ("filo_blu", [0.16, 0.28, 0.50])
    scrivi("caffe_tazzina", [bianco, blu], [parte(0, *unisci(fuori, orlo, dentro, manico)), parte(1, *filo)])
    y = PIEDE - 0.0045
    sotto = gira([(0.0005, y), (0.024, y), (0.030, y + 0.0015), (0.0545, y + 0.0075), (0.0555, y + 0.009)], 24)
    sopra = gira([(0.0555, y + 0.009), (0.0535, y + 0.009), (0.031, y + 0.0042), (0.022, y + 0.0042), (0.0005, y + 0.0042)], 24)
    giro = gira([(0.0520, y + 0.00905), (0.0490, y + 0.00842)], 24)
    scrivi("caffe_tazzina_piattino", [bianco, blu], [parte(0, *unisci(sotto, sopra)), parte(1, *giro)])


def sfaccetta(profilo, n=8):
    """Come gira, ma a facce piane: ogni quadretto ha la sua luce."""
    a = (np.arange(n + 1) + 0.5) / n * 2 * np.pi
    v, nn, t = [], [], []
    for (r0, y0), (r1, y1) in zip(profilo, profilo[1:]):
        for j in range(n):
            q = [np.array([r * np.cos(g), y, r * np.sin(g)]) for r, y, g in ((r0, y0, a[j]), (r1, y1, a[j]), (r0, y0, a[j + 1]), (r1, y1, a[j + 1]))]
            m = (a[j] + a[j + 1]) / 2
            w = np.array([(y1 - y0) * np.cos(m), r0 - r1, (y1 - y0) * np.sin(m)])
            w /= np.linalg.norm(w)
            b = len(v) // 3
            for p in q:
                v += list(p)
                nn += list(w)
            t += [b, b + 1, b + 2, b + 2, b + 1, b + 3]
    return v, nn, t


def moka():
    """La caffettiera da tre: otto facce, la vita stretta, manico e pomello neri. Lo zero è dove si stringe il manico, il becco guarda verso x."""
    d = (0.094, -0.1035, 0)
    sotto = sfaccetta([(0.0005, 0), (0.048, 0), (0.050, 0.008), (0.038, 0.080)])
    vita = gira([(0.030, 0.0795), (0.0395, 0.080), (0.0405, 0.082), (0.0405, 0.090), (0.0395, 0.092), (0.030, 0.0925)], 16)
    sopra = sfaccetta([(0.037, 0.092), (0.049, 0.164)])
    coperchio = sfaccetta([(0.050, 0.164), (0.051, 0.168), (0.030, 0.181), (0.0005, 0.185)])
    becco = tubo([(0.040, 0.136), (0.050, 0.150), (0.0575, 0.1615)], [(0.006, 0.013), (0.006, 0.011), (0.0035, 0.005)])
    valvola = sposta(gira([(0.0005, 0.0), (0.005, 0.0), (0.005, 0.005), (0.0005, 0.006)], 8), (0, 0, 0))
    valvola = ([x for i in range(0, len(valvola[0]), 3) for x in (valvola[0][i], 0.045 + valvola[0][i + 2], -0.042 - valvola[0][i + 1])], [x for i in range(0, len(valvola[1]), 3) for x in (valvola[1][i], valvola[1][i + 2], -valvola[1][i + 1])], valvola[2])
    manico = tubo([(-0.044, 0.152), (-0.062, 0.160), (-0.080, 0.160), (-0.0905, 0.150), (-0.094, 0.130), (-0.094, 0.090), (-0.090, 0.062)],
                  [(0.006, 0.008), (0.006, 0.008), (0.007, 0.009), (0.008, 0.010), (0.009, 0.011), (0.009, 0.011), (0.006, 0.008)])
    pomello = gira([(0.0005, 0.184), (0.005, 0.185), (0.006, 0.190), (0.011, 0.196), (0.011, 0.202), (0.006, 0.207), (0.0005, 0.208)], 10)
    scrivi("moka", [("moka_alluminio", [0.70, 0.71, 0.73]), ("moka_nero", [0.09, 0.085, 0.085])],
           [parte(0, *sposta(unisci(sotto, vita, sopra, coperchio, becco, valvola), d)), parte(1, *sposta(unisci(manico, pomello), d))])
    scrivi("caffe_filo", [("caffe_tazzina_dentro", [0.13, 0.065, 0.03])], [parte(0, *gira([(0.0005, -1), (0.0016, -1), (0.0024, 0), (0.0005, 0)], 6))])


def main():
    P.RIQ.clear(); P.RIQ.update(RIQ)
    texture()
    forme = [lambda f: tovagliolo(f, LUNGO[0] + 0.030, True)]
    for i, l in enumerate(LUNGO):
        forme.append(lambda f, l=l, i=i: (pasta(f, l, i == 0), tovagliolo(f, 0.020, False)))
    forme.append(palla)
    for i, fai in enumerate(forme):
        f = P.Forma("pasticciotto")
        fai(f)
        f.salva(f"pasticciotto_{i}")
    bicchiere()
    cubetti()
    tazzina()
    moka()


if __name__ == "__main__":
    main()
