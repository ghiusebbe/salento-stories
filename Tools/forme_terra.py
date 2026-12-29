"""Frecce e scritte sull'asfalto come forme piene, senza trasparenza: sul telefono l'immagine segnali_terra.png ritagliata
usciva come un riquadro bianco. Legge le caselle del foglio, segue il contorno di ogni disegno e lo divide in triangoli.

  python3 Tools/forme_terra.py [--foglio file.png]      (lo chiama anche genera_segnali.py)

Scrive in segnali.json, per ogni voce di "terra":  v = angoli (x, y da 0 a 1000 nella casella, y verso l'alto),
t = triangoli (numeri di angoli, tre a tre, in senso orario visti dall'alto), giallo = true se è vernice gialla.
Si controlla da solo: ridisegna i triangoli e li confronta col foglio.
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento")
LATO = 256
TOLLERANZA = 0.5     # pixel della casella: 1 cm su una freccia di 5 m


def contorni(a):
    """Giri chiusi attorno al pieno (a >= 0,5), col bordo fra un pixel e l'altro. Il pieno sta sempre dalla stessa parte."""
    a = np.pad(a, 1)
    segue = {}
    pieno = a >= 0.5
    for y, x in np.argwhere((pieno[:-1, :-1] != pieno[1:, 1:]) | (pieno[1:, :-1] != pieno[:-1, 1:]) | (pieno[:-1, :-1] != pieno[1:, :-1])):
        c = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]
        q = [pieno[j, i] for i, j in c]
        esce = [k for k in range(4) if q[k] and not q[(k + 1) % 4]]
        entra = [k for k in range(4) if not q[k] and q[(k + 1) % 4]]
        for k in esce:                                   # nel caso a scacchi i due pieni restano staccati
            e = next(j % 4 for j in range(k + 3, k - 1, -1) if j % 4 in entra)
            segue[lato(c, k)] = (lato(c, e), a)
    giri = []
    while segue:
        inizio = p = next(iter(segue))
        giro = []
        while p in segue:
            giro.append(punto(p, a))
            p = segue.pop(p)[0]
        assert p == inizio, "contorno aperto"
        giri.append(giro)
    return giri


def lato(c, k):
    return tuple(sorted((c[k], c[(k + 1) % 4])))


def punto(l, a):
    (x0, y0), (x1, y1) = l
    p, q = a[y0, x0], a[y1, x1]
    t = (0.5 - p) / (q - p)
    return (x0 + (x1 - x0) * t - 0.5, y0 + (y1 - y0) * t - 0.5)      # tolto il bordo, col centro del pixel a mezzo


def sfoltisci(giro):
    """Douglas-Peucker su un giro chiuso."""
    p = np.array(giro)
    lontano = int(np.argmax(((p - p[0]) ** 2).sum(1)))

    def taglia(i, j):
        if j <= i + 1:
            return [i]
        a, b = p[i], p[j % len(p)]
        d, m = b - a, p[i + 1:j] - a
        dist = abs(d[0] * m[:, 1] - d[1] * m[:, 0]) / (np.hypot(*d) + 1e-9)
        k = int(np.argmax(dist))
        return [i] if dist[k] <= TOLLERANZA else taglia(i, i + 1 + k) + taglia(i + 1 + k, j)
    q = [tuple(p[i]) for i in taglia(0, lontano) + taglia(lontano, len(p))]
    # il punto di partenza è a caso: se sta su un lato dritto non serve
    return [b for a, b, c in zip(q[-1:] + q[:-1], q, q[1:] + q[:1])
            if abs(gira(a, b, c)) > 0.3 * (np.hypot(c[0] - a[0], c[1] - a[1]) + 1e-9)]


def gira(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def area(g):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(g, g[1:] + g[:1])) / 2


def dentro(p, g):
    s = False
    for a, b in zip(g, g[1:] + g[:1]):
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) / (b[1] - a[1]) * (b[0] - a[0]):
            s = not s
    return s


def incrocia(a, b, c, d):
    return gira(a, b, c) * gira(a, b, d) < 0 and gira(c, d, a) * gira(c, d, b) < 0


def triangoli(fuori, buchi):
    """Prima ogni buco si apre con un taglio verso il bordo, poi si staccano le orecchie."""
    g = list(fuori)
    buchi = sorted(buchi, key=lambda b: -max(x for x, _ in b))
    while buchi:
        b = buchi.pop(0)
        lati = [l for k in [g, b] + buchi for l in zip(k, k[1:] + k[:1])]
        coppie = sorted(((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2, i, j) for i, p in enumerate(g) for j, q in enumerate(b))
        i, j = next((i, j) for _, i, j in coppie if not any(incrocia(g[i], b[j], *l) for l in lati))
        g = g[:i + 1] + b[j:] + b[:j + 1] + g[i:]
    esito = []
    while len(g) > 3:
        meglio = None
        for i in range(len(g)):
            a, b, c = g[i - 1], g[i], g[(i + 1) % len(g)]
            s = gira(a, b, c)
            if s <= 1e-9:
                continue
            if any(p not in (a, b, c) and gira(a, b, p) >= 0 and gira(b, c, p) >= 0 and gira(c, a, p) >= 0 for p in g):
                continue
            lati = max((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2, (b[0] - c[0]) ** 2 + (b[1] - c[1]) ** 2, (c[0] - a[0]) ** 2 + (c[1] - a[1]) ** 2)
            if meglio is None or s / lati > meglio[0]:   # prima i triangoli meno a scheggia
                meglio = (s / lati, i)
        if meglio is None:                               # resta solo un giro schiacciato
            k = next((i for i in range(len(g)) if abs(gira(g[i - 1], g[i], g[(i + 1) % len(g)])) <= 1e-9), None)
            assert k is not None, "poligono che non si taglia"
            g.pop(k)
            continue
        i = meglio[1]
        esito.append((g[i - 1], g[i], g[(i + 1) % len(g)]))
        g.pop(i)
    if len(g) == 3 and gira(*g) > 1e-9:
        esito.append(tuple(g))
    return esito


def forma(casella):
    a = np.asarray(casella.getchannel("A")).astype(float) / 255
    giri = [sfoltisci(g) for g in contorni(a)]
    giri = [g for g in giri if len(g) >= 3 and abs(area(g)) > 2]
    segno = 1 if area(max(giri, key=lambda g: abs(area(g)))) > 0 else -1
    giri = [g if segno > 0 else g[::-1] for g in giri]
    fuori = [g for g in giri if area(g) > 0]
    buchi = [g for g in giri if area(g) < 0]
    tri = []
    for f in fuori:
        # un buco è del contorno più piccolo che lo contiene
        miei = [b for b in buchi if min((k for k in fuori if dentro(b[0], k)), key=area) is f]
        tri += triangoli(f, miei)
    numeri, v, t = {}, [], []
    for x in tri:
        n = []
        for p in x:
            q = (round(p[0] / LATO * 1000), round(1000 - p[1] / LATO * 1000))
            if q not in numeri:
                numeri[q] = len(numeri)
                v += q
            n.append(numeri[q])
        storto = gira(*[(v[2 * k], v[2 * k + 1]) for k in n])
        assert storto < 3000, "triangolo rovesciato"
        if storto < 0:                                   # le schegge schiacciate dall'arrotondamento non servono
            t += n
    # controllo: i triangoli devono ricoprire il disegno
    k = 4
    im = Image.new("L", (LATO * k, LATO * k))
    d = ImageDraw.Draw(im)
    for i in range(0, len(t), 3):
        q = [(v[2 * n], v[2 * n + 1]) for n in t[i:i + 3]]
        d.polygon([(x / 1000 * LATO * k, (1000 - y) / 1000 * LATO * k) for x, y in q], fill=255)
    fatto = np.asarray(im.resize((LATO, LATO), Image.BOX)).astype(float) / 255
    diverso = float((abs(fatto - a) > 0.6).mean())
    m = np.asarray(casella.convert("RGB"))[a > 0.9].mean(0)
    return v, t, bool(m[2] < 128), diverso, im


def aggiungi(terra, foglio):
    """Mette v, t e giallo nelle voci di "terra"; ridà le immagini di controllo."""
    prove = []
    for s in terra:
        x, y = s["c"] % 8 * LATO, s["c"] // 8 * LATO
        s["v"], s["t"], giallo, diverso, im = forma(foglio.crop((x, y, x + LATO, y + LATO)))
        s.pop("giallo", None)
        if giallo:
            s["giallo"] = True
        print(f"{s['k']:24} {len(s['t']) // 3:4} triangoli, pixel diversi {diverso:.2%}")
        assert diverso < 0.003, s["k"]
        prove.append((s["c"], giallo, im))
    return prove


def main():
    dove = os.path.join(RES, "segnali.json")
    dati = json.load(open(dove, encoding="utf-8"))
    prove = aggiungi(dati["terra"], Image.open(os.path.join(RES, "Textures", "segnali_terra.png")).convert("RGBA"))
    json.dump(dati, open(dove, "w", encoding="utf-8"), ensure_ascii=False)
    if "--foglio" in sys.argv:
        f = Image.new("RGB", (8 * LATO, 4 * LATO), (75, 75, 75))
        for c, giallo, im in prove:
            m = im.resize((LATO, LATO), Image.BOX)
            f.paste(Image.new("RGB", m.size, (219, 178, 36) if giallo else (245, 245, 245)), (c % 8 * LATO, c // 8 * LATO), m)
        f.save(sys.argv[-1])


if __name__ == "__main__":
    main()
