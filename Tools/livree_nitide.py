"""Livree dipinte ridisegnate a forme piene, 500 px per metro: Gazzella (414), Pantera (415), ambulanza (416), taxi (420),
auto dei Vigili del Fuoco (544).

Le aveva dipinte Nano Banana su viste piccole (Tools/livree_viste.py, 200 px/m): in gioco lettere e strisce venivano sgranate.
Qui posizioni, inclinazioni e colori sono quelli dei dipinti, misurati sulle viste di allora (nella storia di git,
Modelli/veicoli_esterni/dipinto_<id>_*.png). Le scritte sono in Liberation Sans Bold o Archivo Black, agganciate a quelle dipinte.
Tolto da tutte: quello che il dipinto aveva "fotografato" dai pezzi veri e stampato sulla lamiera sotto (lampeggiante, insegna del
taxi, specchietti, maniglie del taxi) e gli sbaffi attorno a vetri e fanali. Fuori dalla sagoma c'è il colore della carrozzeria: il grigio
di prima, da lontano, sbavava sui bordi.
Gazzella: "112" un po' più piccolo e avanti, perché sul bordo dietro veniva tagliato. Pantera: via la riga illeggibile sotto "113".

Tutte le misure qui sotto sono in pixel delle viste di partenza: 200 = 1 metro. Si disegna il fianco sinistro (muso a sinistra);
il destro è lo specchio, con le scritte dritte.
Uso (Pillow + numpy):  python3 Tools/livree_nitide.py [414 415 416 420 544]   ->  Modelli/veicoli_esterni/dipinto_<id>_{sinistra,destra,sopra}.png
Poi:  blender -b --python Modelli/veicoli_esterni.py -- <id>   e i passi di veicoli-stile.md (targa, stemma, versione da lontano)."""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARTELLA = os.path.join(ROOT, "Modelli", "veicoli_esterni")
LIBERATION = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
ARCHIVO = os.path.join(ROOT, "Tools", "caratteri", "ArchivoBlack.ttf")
PX_M = 500
K = PX_M / 200                  # dalle misure ai pixel dell'immagine
S = 3                           # si disegna tre volte più grande e si riduce: bordi morbidi


def curva(punti, grado=3, passo=6):
    """Punti misurati a occhio sui pixel -> curva liscia che ci passa in mezzo."""
    x, y = np.array(punti, float).T
    c = np.polyfit(x, y, grado)
    xs = np.append(np.arange(x[0], x[-1], passo), x[-1])
    return list(zip(xs, np.polyval(c, xs)))


def smussa(punti, giri=3):
    """Spezzata -> linea con gli angoli arrotondati (taglia gli angoli, gli estremi restano fermi)."""
    p = np.array(punti, float)
    for _ in range(giri):
        a, b = p[:-1], p[1:]
        p = np.vstack([p[:1], np.stack([a * .75 + b * .25, a * .25 + b * .75], 1).reshape(-1, 2), p[-1:]])
    return [tuple(q) for q in p]


def misura(testo, font):
    """Larghezza e altezza della scritta, a corpo 700."""
    x0, y0, x1, y1 = ImageFont.truetype(font, 700).getbbox(testo)
    return x1 - x0, y1 - y0


def riquadro(testo, x0, y0, x1, y1, font=LIBERATION):
    """Affine che fa entrare la scritta nel riquadro; con x0 > x1 viene allo specchio."""
    w, h = misura(testo, font)
    return ((x1 - x0) * h / w, 0, x0, 0, y1 - y0, y0)


class Vista:
    """Una vista piatta. `specchio` disegna tutto al rovescio (fianco destro), tranne le lettere."""

    def __init__(self, misure, fondo, specchio=False):
        self.larga, self.specchio, self.fondo = misure[0], specchio, fondo
        self.finale = (round(misure[0] * K), round(misure[1] * K))
        self.img = Image.new("RGB", (self.finale[0] * S, self.finale[1] * S), fondo)
        self.d = ImageDraw.Draw(self.img)

    def _punti(self, punti):
        return [((self.larga - x if self.specchio else x) * K * S, y * K * S) for x, y in punti]

    def forma(self, punti, colore):
        self.d.polygon(self._punti(punti), fill=colore)

    def tondo(self, x0, y0, x1, y1, raggio, colore):
        (a, b), (c, d) = self._punti([(x0, y0), (x1, y1)])
        self.d.rounded_rectangle((min(a, c), b, max(a, c), d), raggio * K * S, fill=colore)

    def linea(self, punti, spessore, colore):
        """colore = un colore, o una funzione da x al colore (per le strisce che sfumano)."""
        p = np.array(self._punti(punti))
        t = np.gradient(p, axis=0)
        n = np.stack([-t[:, 1], t[:, 0]], 1) / np.hypot(t[:, 0], t[:, 1])[:, None] * spessore * K * S / 2
        bordo = [tuple(q) for q in np.vstack([p + n, (p - n)[::-1]])]
        if not callable(colore):
            self.d.polygon(bordo, fill=colore)
            return
        maschera = Image.new("L", self.img.size, 0)
        ImageDraw.Draw(maschera).polygon(bordo, fill=255)
        x = np.arange(self.img.width) / (K * S)
        riga = np.array([colore(q) for q in (self.larga - x if self.specchio else x)], np.uint8)[None]
        self.img.paste(Image.fromarray(riga).resize(self.img.size, Image.NEAREST), (0, 0), maschera)

    def velo(self, linee, spessore=1.8, quanto=0.91):
        """Fughe delle porte: una riga appena più scura di quello che c'è sotto."""
        m = Image.new("L", self.img.size, 255)
        d = ImageDraw.Draw(m)
        for punti in linee:
            d.line(self._punti(punti), fill=round(255 * quanto), width=round(spessore * K * S), joint="curve")
        self.img = ImageChops.multiply(self.img, Image.merge("RGB", (m, m, m)))
        self.d = ImageDraw.Draw(self.img)

    def scritta(self, testo, affine, colore, filo=0, font=LIBERATION, arco=0, senza_piede=False):
        """affine = (a, b, c, d, e, f) da altezze di maiuscola a pixel. filo = contorno color carrozzeria attorno alle lettere,
        dove passano sopra una striscia. arco = di quanto scende il centro della scritta (cofani bombati).
        senza_piede = gli 1 come nei dipinti, senza la stanghetta sotto."""
        w, h = misura(testo, font)
        a, b, c, d, e, g = affine
        if self.specchio:       # stesso posto e inclinazione allo specchio, lettere dritte
            b, c, d, g = -b, self.larga - c - a * w / h, -d, g + d * w / h
        f = ImageFont.truetype(font, 700)
        x0, y0, _, _ = f.getbbox(testo)
        m = 40
        lettere = Image.new("L", (w + 2 * m, h + 2 * m), 0)
        ImageDraw.Draw(lettere).text((m - x0, m - y0), testo, font=f, fill=255)
        if senza_piede:
            a_ = np.array(lettere)
            for i in (i for i, q in enumerate(testo) if q == "1"):
                s0, s1 = (round(m - x0 + f.getlength(testo[:j])) for j in (i, i + 1))
                a_[m + round(h * 0.6):m + h, s0:s1] = a_[m + round(h * 0.6), s0:s1]
            lettere = Image.fromarray(a_)
        if arco:
            t = (np.arange(w + 2 * m) - m) / w * 2 - 1
            giu = np.round(arco / e * h * np.clip(1 - t * t, 0, 1)).astype(int)
            foglio = np.zeros((h + 2 * m + giu.max(), w + 2 * m), np.uint8)
            for i, q in enumerate(giu):
                foglio[q:q + h + 2 * m, i] = np.asarray(lettere)[:, i]
            lettere = Image.fromarray(foglio)
        M = np.diag([K * S, K * S, 1]) @ np.array([[a, b, c], [d, e, g], [0, 0, 1]]) @ np.array([[1 / h, 0, -m / h], [0, 1 / h, -m / h], [0, 0, 1]])
        maschera = lettere.transform(self.img.size, Image.AFFINE, np.linalg.inv(M)[:2].ravel(), Image.BICUBIC)
        if filo:
            box = tuple(int(q) for q in np.add(maschera.getbbox(), (-40, -40, 40, 40)))
            largo = maschera.crop(box).filter(ImageFilter.MaxFilter(2 * round(filo * K * S) + 1))
            self.img.paste(self.fondo, box[:2], largo)
        self.img.paste(colore, (0, 0), maschera)

    def salva(self, id_, nome):
        self.img.resize(self.finale, Image.BOX).save(os.path.join(CARTELLA, f"dipinto_{id_}_{nome}.png"), optimize=True)
        print(id_, nome, self.finale)


def sfuma(da, a, x0, x1):
    """Colore che passa da `da` ad `a` fra x0 e x1."""
    return lambda x: tuple(round(p + (q - p) * min(max((x - x0) / (x1 - x0), 0), 1)) for p, q in zip(da, a))


def due_lati(v, asse, forme, colore):
    """Vista dall'alto: ogni forma e la sua gemella dall'altra parte dell'asse."""
    for punti in forme:
        v.forma(punti, colore)
        v.forma([(2 * asse - x, y) for x, y in punti], colore)


def rett(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# ---- 414, Gazzella dei Carabinieri ---------------------------------------------------------------------
BLU_CC, BIANCO_CC, TETTO_CC, ROSSO_CC = (4, 5, 31), (238, 239, 244), (237, 238, 232), (214, 26, 30)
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


def gazzella_fianco(v):
    gronda = curva(GRONDA, 4)
    v.forma([(gronda[0][0], 0)] + gronda + [(gronda[-1][0], 0)], TETTO_CC)
    v.forma(curva(ALTO) + CODA + curva(BASSO)[::-1], ROSSO_CC)
    v.scritta("CARABINIERI", (27.905, -3.818, 313.609, -0.797, 28.328, 211.854), BIANCO_CC)
    v.scritta("112", (20.0, -2.3, 701.5, -0.6, 20.6, 175.6), BIANCO_CC, filo=1.3)


def gazzella_sopra(v):
    ys = np.arange(MEZZO_TETTO[0][0], MEZZO_TETTO[-1][0] + 1, 2)
    mezzo = np.interp(ys, *np.array(MEZZO_TETTO, float).T)
    mezzo = np.convolve(np.pad(mezzo, 4, mode="edge"), np.ones(9) / 9, "valid")
    davanti = [(221 + t * mezzo[-1], 474 - 12 * t * t) for t in np.linspace(1, -1, 25)]       # il bordo sul parabrezza è una curva
    v.forma([(221 + m, y) for y, m in zip(ys, mezzo)] + davanti + [(221 - m, y) for y, m in zip(ys, mezzo)][::-1], TETTO_CC)
    v.scritta("CARABINIERI", (16.191, 0, 146.4, 0, 15.8, 744.7), BIANCO_CC)


# ---- 415, Pantera della Polizia ------------------------------------------------------------------------
AZZURRO, BIANCO_PS, BLU_RIGA, BLU_MANIGLIA = (69, 110, 163), (232, 233, 233), (76, 104, 142), (42, 86, 145)
VERDE, ROSSO_PS, FARO_PS, NERO = (52, 118, 88), (176, 40, 52), (221, 230, 236), (24, 25, 28)


def pantera_fianco(v):
    # fascia bianca: bordo alto dal cofano alla coda, dietro il vetro sale fino al baule; bordo basso di ritorno
    alto = smussa([(200, 152), (216, 149.2), (240, 147), (262, 145.4), (272, 147), (284, 153), (294, 156.3), (304, 156.4)], 2) + \
        [(400, 152), (500, 146.5), (600, 142.3), (700, 139.5), (725, 138.8), (725, 137.6), (711, 122.6), (868, 122.6), (900, 130), (900, 193), (891.5, 196)]
    basso = [(200, 153.6)] + smussa([(214, 154.8), (221, 156), (240, 170), (260, 184.5), (271, 191.2), (280, 192.2), (300, 191.8)], 2) + \
        [(400, 189.3), (500, 187), (600, 183), (680, 180.4)] + smussa([(740, 180), (762, 180), (774, 183), (800, 195), (820, 201.4)], 2) + \
        [(840, 206.6), (860, 211), (880, 215.4), (891.5, 217.6)]
    v.forma(alto + basso[::-1], BIANCO_PS)
    # tricolore: verde e rosso corrono sul bordo basso e sfumano alla maniglia, dove il verde diventa la riga blu
    verde = smussa([(217, 151.2), (223, 152.6), (240, 160.5), (258, 173.5), (268, 180.6), (278, 182.3), (300, 181.9)], 2)
    verde += [(x, 181.9 + (174.4 - 181.9) * (x - 300) / 175) for x in range(305, 476, 5)]
    v.linea(verde, 5.4, sfuma(VERDE, BLU_RIGA, 400, 465))
    rosso = smussa([(196, 153.2), (215, 153.4), (222, 155), (240, 168.2), (260, 182.7), (271, 189.8), (280, 191), (300, 190.6)], 2)
    rosso += [(x, 190.6 + (185.5 - 190.6) * (x - 300) / 185) for x in range(305, 486, 5)]
    v.linea(rosso, 3.6, lambda x: sfuma(AZZURRO, ROSSO_PS, 196, 222)(x) if x < 300 else sfuma(ROSSO_PS, BIANCO_PS, 400, 482)(x))
    v.linea([(505, 171.3), (600, 167.5), (650, 165.8)] + smussa([(690, 163.8), (750, 163), (768, 163.6), (800, 172), (820, 177.4)], 2) +
            [(840, 182.4), (860, 186.8), (880, 191), (897, 195.4)], 3.2, BLU_RIGA)
    for x, y in ((491.5, 173.7), (674, 166)):
        v.tondo(x - 21.5, y - 8.2, x + 21.5, y + 8.2, 6, AZZURRO)
        v.tondo(x - 14, y - 3.6, x + 14, y + 3.6, 3, BLU_MANIGLIA)
    v.forma([(60, 223), (79, 180), (90, 173), (100, 169.5), (116, 166), (120.5, 180), (111, 185.5), (104, 196), (96, 215)], FARO_PS)
    v.forma([(112.5, 214), (120, 214), (111.5, 236), (105, 236)], (150, 58, 50))
    v.forma([(541, 67), (549, 67), (535, 137.5), (525, 137.5)], NERO)          # montante fra le due porte
    v.forma(rett(40, 291, 124, 300), NERO)                                       # labbro sotto il paraurti
    v.scritta("POLIZIA", (47.002, -0.323, 347.983, -1.62, 48.943, 210.977), BIANCO_PS, font=ARCHIVO)
    v.scritta("113", (19.758, 0.34, 813.07, -0.156, 21.673, 138.567), AZZURRO, font=ARCHIVO, senza_piede=True)


def pantera_sopra(v):
    due_lati(v, 229.5, [[(78, 870), (111, 893), (115, 932), (101, 925.5), (86, 914), (74.5, 895)]], FARO_PS)
    due_lati(v, 229.5, [rett(82, 457, 95, 464)], NERO)
    v.forma([(147, 940), (229.5, 951), (312, 940), (312, 949), (229.5, 963), (147, 949)], NERO)
    v.linea([(147, 931), (229.5, 945.6), (312, 931)], 2.6, (203, 208, 213))
    v.scritta("POLIZIA", riquadro("POLIZIA", 149.5, 882, 307.5, 911), BIANCO_PS, arco=3.4)


# ---- 416, ambulanza del 118 ----------------------------------------------------------------------------
BIANCO_118, ARANCIO, BLU_118, VETRO = (247, 247, 242), (252, 84, 8), (9, 92, 163), (10, 11, 14)
CORNICE = (30, 30, 30)


def ambulanza_fianco(v):
    v.forma(rett(50.5, 299, 1041, 338), ARANCIO)            # non fino in fondo: oltre ci sono solo cerniere e bordi dei fanali
    v.forma(rett(50.5, 344.4, 1041, 358), BLU_118)
    v.forma(smussa([(275, 119), (288, 110.5), (306, 104.6)], 2) + [(1120, 104.6), (1120, 118.6), (276, 118.6)], ARANCIO)
    v.velo([[(262, 129), (1000, 129)],                                                                       # gronda
            [(276, 138), (398, 138), (398, 443), (286, 443)] + smussa([(284, 438), (276, 420), (264, 395), (248, 374), (222, 360)], 2),
            [(180, 360), (180, 264)] + smussa([(181, 252), (186, 243), (203, 228), (276, 138)], 2),
            rett(414, 138, 666, 443) + [(414, 138)]])
    v.forma([(672, 147), (791.5, 147), (779, 199.5), (672, 199.5)], VETRO)                                  # finestrino dietro
    for x in (345.5, 433.5):
        v.tondo(x, 270.4, x + 33, 276.8, 2, (188, 190, 187))
    for x, lente in ((505.5, (92, 97, 92)), (545.5, (92, 8, 14)), (829.5, (92, 97, 92)), (869.5, (92, 8, 14))):
        v.forma(rett(x, 67.5, x + 32, 86.6), CORNICE)
        v.forma(rett(x + 2, 69.5, x + 30, 84.6), lente)
    v.scritta("EMERGENZA SANITARIA", riquadro("EMERGENZA SANITARIA", 426, 306.4, 790.5, 329.2), (250, 246, 238))
    v.scritta("118", riquadro("118", 831.5, 180, 986, 255), BLU_118, senza_piede=True)


def ambulanza_sopra(v):
    due_lati(v, 277, [rett(152, 133, 177.5, 158), rett(116, 218, 122.5, 251), rett(115, 258, 121.5, 290.5), rett(110.5, 541, 117, 574.5),
                      rett(110.5, 582, 117.5, 615.5), rett(138.5, 872, 167.5, 878.4), rett(175, 874.4, 204.5, 880.4)], (36, 36, 34))
    due_lati(v, 277, [[(93, 734.5), (104, 734.5), (104, 836), (90, 836), (90, 738)], [(96, 876), (90.5, 908), (88, 908), (88, 898), (91, 876)]], VETRO)
    due_lati(v, 277, [[(116, 988.5), (150, 993), (180, 996), (220, 998), (261.5, 998), (261.5, 1010.5), (200, 1008.5), (150, 1006), (116, 1001)]],
             (104, 106, 104))                                                                                # fra una feritoia e l'altra
    v.scritta("AMBULANZA", riquadro("AMBULANZA", 408, 1036, 146.5, 1064), ARANCIO, arco=5)      # al rovescio: si legge nello specchietto


# ---- 420, taxi -----------------------------------------------------------------------------------------
BIANCO_TAXI, NERO_TAXI = (242, 242, 237), (14, 14, 14)


def taxi_fianco(v):
    v.velo([smussa([(285, 176), (281, 200), (281, 240), (285, 280), (290, 308)], 2) + [(521, 301.5), (600, 298), (640, 296.6)] +
            smussa([(652, 296), (664, 288), (690, 254), (722, 210), (736, 180), (740, 155), (735, 132)], 2),
            smussa([(526, 150), (522, 190), (521, 240), (521, 301.5)], 2),
            [(110, 222.5), (140, 232), (148, 241)], [(820, 231), (872, 223), (888, 204)]])
    v.forma([(530, 72), (549, 70), (537, 149.4), (524, 150.6)], NERO)                                       # montante fra le due porte
    v.forma([(334, 125), (366, 113), (400, 97.3), (435, 82.6), (480, 74.3), (533, 70.4), (533, 80), (480, 85), (437, 95), (370, 125), (338, 136)], NERO)
    v.linea([(283, 155), (283, 171.5)], 4, NERO)
    v.linea([(282, 172), (345, 166), (432, 157.6)], 2.4, NERO)
    v.scritta("TAXI", (42.375, 0.261, 331.776, 0.004, 43.453, 205.873), NERO_TAXI)
    v.scritta("COMUNE DI LECCE", riquadro("COMUNE DI LECCE", 331, 256, 468.5, 267.4), NERO_TAXI)
    v.scritta("37", (33.104, -0.213, 579.583, 0.271, 34.315, 205.154), NERO_TAXI)


def taxi_sopra(v):
    due_lati(v, 210, [rett(73, 447.5, 87, 455)], NERO)


# ---- 544, auto dei Vigili del Fuoco --------------------------------------------------------------------
ROSSO_VF, BIANCO_VF, CROMO, FILO_CROMO = (203, 16, 46), (248, 248, 247), (179, 181, 181), (128, 126, 126)


def vigili_fianco(v):
    # tetto, montanti davanti e dietro: tutto quello che sta sopra la linea dei vetri
    v.forma([(355, 153.5), (366, 145), (363, 143), (446, 71), (446, 40), (840, 40), (862, 70.3), (941, 138), (896, 147), (881, 151.2), (380, 151.6),
             (376, 153.5)], BIANCO_VF)
    v.linea([(378, 152.5), (466, 72), (560, 71), (827, 70.2), (891, 146)], 2, CROMO)                          # cornice dei vetri
    v.linea([(464, 74.4), (556, 73.6)], 3.2, CROMO)
    v.forma([(553, 72.5), (560, 72.5), (549.5, 152.4), (543, 152.4)], NERO)                                  # montante fra le due porte
    v.forma(rett(70, 187.4, 369.6, 212.4), BIANCO_VF)
    v.forma(rett(660, 187.4, 958, 212.4), BIANCO_VF)
    porte = [smussa([(347.5, 160), (341.5, 182), (340.5, 212), (345, 243), (349, 262)], 2) + [(349.5, 273)],
             smussa([(544, 153), (542, 180), (541, 212), (543.5, 235), (547.5, 261)], 2),
             smussa([(705, 154), (706.5, 180), (704, 188), (690, 198), (677.5, 211), (670, 224), (665, 245), (662, 260)], 2)]
    v.velo(porte, quanto=0.84)
    v.forma(rett(316, 261.8, 676, 300), CROMO)                                                               # sottoporta
    v.linea([(318, 261.8), (674, 261.8)], 1.2, FILO_CROMO)
    # profili dei passaruota: il pieno arriva dentro la ruota, dove la carrozzeria non c'è
    davanti = [(158, 259), (166.3, 212.6), (182.5, 199.6), (213.5, 191.6), (263.5, 193), (284, 198.6), (300, 213), (305.5, 218), (321.5, 262), (321.5, 273)]
    dietro = [(669, 273), (679.6, 226), (683.8, 215.5), (689, 212), (702.5, 202.2), (736, 197.3), (766, 199.8), (778, 202), (792, 201.7), (805.3, 212.6),
              (811.3, 218), (825, 258)]
    for profilo in (davanti, dietro):
        v.forma(profilo + [(profilo[-1][0], 300), (profilo[0][0], 300)], CROMO)
        v.linea(profilo, 1.3, FILO_CROMO)
    for x in (505, 665):                                                                                     # maniglie
        v.tondo(x, 172.7, x + 28.4, 179.2, 1.2, (194, 190, 189))
    v.forma(rett(124.5, 222.6, 149.6, 228.8), (46, 14, 18))                                                  # luce di lato
    v.forma([(60, 213), (89.8, 213), (97, 256), (60, 256)], CROMO)                                          # paraurti che girano sul fianco
    v.forma(rett(60, 221, 87.6, 225), NERO)
    v.forma(rett(950.8, 225.6, 985, 254), CROMO)
    v.forma(rett(953, 229, 985, 236.6), NERO)
    v.scritta("VIGILI DEL FUOCO", riquadro("VIGILI DEL FUOCO", 376.4, 188.4, 653.6, 211.8), BIANCO_VF)
    v.scritta("115", riquadro("115", 882, 160.2, 925.4, 181.2), BIANCO_VF, senza_piede=True)


def vigili_sopra(v):
    v.velo([[(66.5, 664), (67, 931), (206, 943), (345, 931), (345.5, 664)], [(104, 680), (123, 935), (129, 957)], [(308, 680), (289, 935), (283, 957)]], quanto=0.86)
    v.forma([(88, 171.5), (324, 171.5), (324, 577), (206, 598), (88, 577)], BIANCO_VF)
    due_lati(v, 206, [[(95, 555), (91.5, 561), (60, 629), (54, 655), (52.5, 672), (62, 658.6), (67, 655), (94.5, 577.5), (100, 570)],      # montanti
                      [(57, 292), (64, 292), (96, 336), (96, 343), (90, 341), (66, 318), (57, 317)], [(62, 127), (68, 134), (66, 137), (62, 137)]], BIANCO_VF)
    due_lati(v, 206, [[(74, 639), (90, 639), (90, 668), (66.5, 656.5)]], VETRO)
    due_lati(v, 206, [rett(70, 476.5, 81, 482.5)], NERO)
    v.linea([(84.6, 83.2), (327.4, 83.2), (305.5, 163), (106.5, 163), (84.6, 83.2)], 2, CROMO)               # cornice del lunotto
    v.linea([(66, 657.6), (100, 673.4), (150, 681), (206, 683.6), (262, 681), (312, 673.4), (346, 657.6)], 1.8, CROMO)
    for lato in (1, -1):                                                                                     # filo cromato sotto i vetri
        for punti in ([(65.6, 137), (62.2, 291)], [(62.2, 322), (62.2, 474)], [(61.8, 490), (61.8, 612)]):
            v.linea([(206 - lato * (206 - x), y) for x, y in punti], 1.8, CROMO)
    v.scritta("VIGILI DEL FUOCO", riquadro("VIGILI DEL FUOCO", 128, 916.4, 284, 930), BIANCO_VF)


LIVREE = {  # misure del fianco e della vista dall'alto, colore della carrozzeria (lo stesso di "retro" in veicoli_esterni.json), disegni
    "414": ((834, 364), (442, 834), BLU_CC, gazzella_fianco, gazzella_sopra),
    "415": ((992, 358), (459, 992), AZZURRO, pantera_fianco, pantera_sopra),
    "416": ((1119, 557), (555, 1119), BIANCO_118, ambulanza_fianco, ambulanza_sopra),
    "420": ((980, 397), (420, 980), BIANCO_TAXI, taxi_fianco, taxi_sopra),
    "544": ((1026, 348), (412, 1026), ROSSO_VF, vigili_fianco, vigili_sopra),
}


def main():
    for id_ in sys.argv[1:] or LIVREE:
        fianco, alto, fondo, disegna_fianco, disegna_sopra = LIVREE[id_]
        for nome in ("sinistra", "destra"):
            v = Vista(fianco, fondo, specchio=nome == "destra")
            disegna_fianco(v)
            v.salva(id_, nome)
        v = Vista(alto, fondo)
        disegna_sopra(v)
        v.salva(id_, "sopra")
        file_viste = os.path.join(CARTELLA, f"dipinto_{id_}_viste.json")
        viste = json.load(open(file_viste))
        for q in viste.values():
            q["px_m"] = PX_M
        json.dump(viste, open(file_viste, "w"), indent=1)


if __name__ == "__main__":
    main()
