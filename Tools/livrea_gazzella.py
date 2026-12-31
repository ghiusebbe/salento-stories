"""Livrea della Gazzella dei Carabinieri (414) ridisegnata a forme piene, 500 px per metro.

La livrea l'aveva dipinta Nano Banana su viste piccole (Tools/livree_viste.py, 200 px/m): in gioco lettere e saetta venivano
sgranate. Qui posizioni, inclinazioni e colori sono quelli del dipinto, misurati sulle viste di allora (nella storia di git,
Modelli/veicoli_esterni/dipinto_414_*.png); le scritte sono in Liberation Sans Bold, agganciata a quelle dipinte.
Cambiato rispetto al dipinto: "112" un po' più piccolo e avanti (sul bordo dietro veniva tagliato), via il lampeggiante finto
dipinto sul tetto e i puntini chiari attorno ai vetri, blu anche fuori dalla sagoma (il grigio di prima, da lontano, sbavava sui bordi).

Tutte le misure qui sotto sono in pixel delle viste di partenza: 200 = 1 metro.
Uso (Pillow + numpy):  python3 Tools/livrea_gazzella.py   ->  Modelli/veicoli_esterni/dipinto_414_{sinistra,destra,sopra}.png
Poi:  blender -b --python Modelli/veicoli_esterni.py -- 414   e i passi di veicoli-stile.md (targa, stemma, versione da lontano)."""
import json
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "Modelli", "veicoli_esterni", "dipinto_414")
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
PX_M = 500
K = PX_M / 200                  # dalle misure ai pixel dell'immagine
S = 3                           # si disegna tre volte più grande e si riduce: bordi morbidi
BLU, BIANCO, TETTO, ROSSO = (4, 5, 31), (238, 239, 244), (237, 238, 232), (214, 26, 30)
FIANCO, SOPRA = (834, 364), (442, 834)

# saetta sul fianco sinistro: bordo alto e bordo basso (x, y), poi la punta che torna indietro e la coda che finisce contro il 112
ALTO = [(104, 199), (132, 194.5), (168, 192.8), (204, 189.6), (240, 187.6), (276, 184.4), (312, 181.4), (348, 179.2), (384, 177), (420, 174.8),
        (456, 172.5), (492, 170.4), (528, 168.6), (564, 167), (600, 165), (636, 162.6), (672, 160.4), (720.7, 158.3)]
BASSO = [(104, 200.4), (132, 197.8), (168, 196), (204, 193.6), (240, 191.6), (276, 190), (312, 188), (348, 186.6), (384, 184.6), (420, 183.2),
         (456, 181.4), (492, 180), (528, 177.8), (564, 176.6), (600, 175), (636, 173.4), (691, 171.3)]
CODA = [(683.5, 187.3), (704, 186.3), (704, 191.9), (657.5, 195.8)]
# bordo basso del tetto bianco, visto di fianco
GRONDA = [(364, 76), (400, 65.2), (430, 60.2), (460, 57.4), (490, 55.9), (520, 55.6), (550, 56.4), (580, 57.8), (610, 60.4), (640, 65), (670, 71.5), (714, 80)]
# metà larghezza del tetto bianco visto dall'alto, dalla coda al parabrezza (asse a x = 221)
MEZZO_TETTO = [(120, 95), (140, 97), (154, 101.5), (178, 101), (192, 98.5), (214, 97.5), (360, 97.5), (394, 99.5), (430, 101.5), (456, 105), (462, 106)]
# scritte: affine (a, b, c, d, e, f) da altezze di maiuscola a pixel, trovata per confronto col dipinto
SCRITTE = {"sinistra": [("CARABINIERI", (27.905, -3.818, 313.609, -0.797, 28.328, 211.854)), ("112", (20.0, -2.3, 701.5, -0.6, 20.6, 175.6))],
           "sopra": [("CARABINIERI", (16.191, 0, 146.4, 0, 15.8, 744.7))]}


def curva(punti, grado=3, passo=6):
    """Punti misurati a occhio sui pixel -> curva liscia che ci passa in mezzo."""
    x, y = np.array(punti, float).T
    c = np.polyfit(x, y, grado)
    xs = np.append(np.arange(x[0], x[-1], passo), x[-1])
    return list(zip(xs, np.polyval(c, xs)))


def specchia(affine, testo):
    """La stessa scritta sul fianco destro: posto e inclinazione allo specchio, lettere dritte."""
    a, b, c, d, e, f = affine
    x0, _, x1, _ = ImageFont.truetype(FONT, 700).getbbox(testo)
    larga = (x1 - x0) / altezza(testo)
    return (a, -b, FIANCO[0] - c - a * larga, -d, e, f + d * larga)


def altezza(testo):
    _, y0, _, y1 = ImageFont.truetype(FONT, 700).getbbox(testo)
    return y1 - y0


class Vista:
    def __init__(self, misure):
        self.finale = (round(misure[0] * K), round(misure[1] * K))
        self.img = Image.new("RGB", (self.finale[0] * S, self.finale[1] * S), BLU)
        self.d = ImageDraw.Draw(self.img)

    def forma(self, punti, colore):
        self.d.polygon([(x * K * S, y * K * S) for x, y in punti], fill=colore)

    def scritta(self, testo, affine, colore=BIANCO, filo=0):
        """filo = contorno blu attorno alle lettere, dove passano sopra la saetta."""
        f = ImageFont.truetype(FONT, 700)
        x0, y0, x1, y1 = f.getbbox(testo)
        h, m = y1 - y0, 40
        lettere = Image.new("L", (x1 - x0 + 2 * m, h + 2 * m), 0)
        ImageDraw.Draw(lettere).text((m - x0, m - y0), testo, font=f, fill=255)
        a, b, c, d, e, g = affine
        M = np.diag([K * S, K * S, 1]) @ np.array([[a, b, c], [d, e, g], [0, 0, 1]]) @ np.array([[1 / h, 0, -m / h], [0, 1 / h, -m / h], [0, 0, 1]])
        maschera = lettere.transform(self.img.size, Image.AFFINE, np.linalg.inv(M)[:2].ravel(), Image.BICUBIC)
        if filo:
            box = tuple(int(q) for q in np.add(maschera.getbbox(), (-40, -40, 40, 40)))
            largo = maschera.crop(box).filter(ImageFilter.MaxFilter(2 * round(filo * K * S) + 1))
            self.img.paste(BLU, box[:2], largo)
        self.img.paste(colore, (0, 0), maschera)

    def salva(self, nome):
        self.img.resize(self.finale, Image.BOX).save(f"{BASE}_{nome}.png", optimize=True)
        print(nome, self.finale)


def main():
    saetta = curva(ALTO) + CODA + curva(BASSO)[::-1]
    gronda = curva(GRONDA, 4)
    tetto = [(gronda[0][0], 0)] + gronda + [(gronda[-1][0], 0)]
    for nome, x_ in (("sinistra", lambda x: x), ("destra", lambda x: FIANCO[0] - x)):
        v = Vista(FIANCO)
        v.forma([(x_(x), y) for x, y in tetto], TETTO)
        v.forma([(x_(x), y) for x, y in saetta], ROSSO)
        for testo, a in SCRITTE["sinistra"]:
            v.scritta(testo, a if nome == "sinistra" else specchia(a, testo), filo=1.3 if testo == "112" else 0)
        v.salva(nome)
    v = Vista(SOPRA)
    ys = np.arange(MEZZO_TETTO[0][0], MEZZO_TETTO[-1][0] + 1, 2)
    mezzo = np.interp(ys, *np.array(MEZZO_TETTO, float).T)
    mezzo = np.convolve(np.pad(mezzo, 4, mode="edge"), np.ones(9) / 9, "valid")
    davanti = [(221 + t * mezzo[-1], 474 - 12 * t * t) for t in np.linspace(1, -1, 25)]       # il bordo sul parabrezza è una curva
    v.forma([(221 + m, y) for y, m in zip(ys, mezzo)] + davanti + [(221 - m, y) for y, m in zip(ys, mezzo)][::-1], TETTO)
    for testo, a in SCRITTE["sopra"]:
        v.scritta(testo, a)
    v.salva("sopra")
    viste = json.load(open(BASE + "_viste.json"))
    for q in viste.values():
        q["px_m"] = PX_M
    json.dump(viste, open(BASE + "_viste.json", "w"), indent=1)


if __name__ == "__main__":
    main()
