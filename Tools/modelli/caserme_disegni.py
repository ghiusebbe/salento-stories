#!/usr/bin/env python3
"""I disegni di caserme, commissariati e Vigili del Fuoco (solo numpy e pillow). Li usa Tools/modelli/caserme.py.

    python3 Tools/modelli/caserme_disegni.py

  Textures/props/caserme.png            otto file di otto campate (128 pixel = 3,3 m per un piano): intonaco chiaro, il colore lo dà il materiale
  Textures/props/caserme_luci.png       dove c'è vetro, per le finestre accese di notte (shader Salento/Palazzo)
  Textures/props/caserme_pezzi.png      insegne, targhe, bandiere, porte, tetto, cemento, metallo (e caserme_pezzi_luci.png)
  Textures/props/caserme_ferri.png      grata delle finestre e traliccio dell'antenna, con la trasparenza

Insegne con le sole scritte: gli stemmi veri dei corpi non si copiano.
"""
import os
import random
import sys
import uuid

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gallipoli_mercato import nuvole  # noqa: E402

QUI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento")
C, LATO, K = 128, 1024, 2                             # riquadro, lato del disegno, quanto più grande si disegna
PERSIANE, TAPPARELLE, NASTRO, GRATE, CIECO, ZOCCOLO, GARAGE, TORRE = (C * i for i in range(8))      # le file
INTONACO, PIETRA, VETRO = (236, 232, 222), (206, 196, 174), (44, 54, 62)
META = open(os.path.join(RES, "Textures", "facciata_r1.png.meta"), encoding="utf-8").read()

# foglio dei pezzi, 1024 x 512: riquadri in pixel
INSEGNE = {"CARABINIERI": ((16, 30, 66), (240, 240, 236)), "QUESTURA": ((22, 74, 140), (244, 244, 240)),
           "POLIZIA DI STATO": ((22, 74, 140), (244, 244, 240)), "VIGILI DEL FUOCO": ((168, 24, 20), (248, 240, 224))}
R_INSEGNA = {n: (0, 84 * i, 512, 84 * i + 84) for i, n in enumerate(INSEGNE)}
TARGHE = ["STAZIONE CARABINIERI", "COMPAGNIA CARABINIERI", "TENENZA CARABINIERI", "COMANDO PROVINCIALE",
          "QUESTURA DI LECCE", "COMMISSARIATO DI P.S.", "COMANDO DEI VIGILI DEL FUOCO", "DISTACCAMENTO VV.F."]
R_TARGA = {n: (512 + 128 * (i % 4), 84 * (i // 4), 640 + 128 * (i % 4), 84 * (i // 4) + 84) for i, n in enumerate(TARGHE)}
R = {"italia": (512, 168, 608, 232), "europa": (608, 168, 704, 232), "115": (704, 168, 832, 232), "clima": (832, 168, 896, 232), "cisterna": (896, 168, 1024, 232),
     "porta": (512, 236, 640, 396), "portoncino": (640, 236, 720, 396), "cemento": (0, 340, 128, 468), "tetto": (128, 340, 256, 468),
     "scuro": (258, 340, 318, 468), "chiaro": (322, 340, 382, 468), "rosso": (386, 340, 414, 468), "bianco": (418, 340, 446, 468),
     "sotto": (450, 340, 508, 468), "lampada": (724, 240, 756, 272), "giallo": (724, 280, 756, 312), "marmo": (764, 240, 892, 368), "sbarra": (896, 240, 1020, 256)}


def scala(c, k):
    return tuple(int(max(0, min(255, v * k))) for v in c)


def carattere(nome, alto):
    return ImageFont.truetype(os.path.join(QUI, "..", "caratteri", nome + ".ttf"), alto)


class Foglio:
    def __init__(self, w, h, fondo):
        self.im, self.lu = Image.new("RGB", (w * K, h * K), fondo), Image.new("L", (w * K, h * K), 0)
        self.d, self.dl = ImageDraw.Draw(self.im), ImageDraw.Draw(self.lu)

    def r(self, x0, y0, x1, y1, c):
        self.d.rectangle((round(x0 * K), round(y0 * K), round(x1 * K) - 1, round(y1 * K) - 1), fill=c)

    def l(self, x0, y0, x1, y1, q=255):
        self.dl.rectangle((round(x0 * K), round(y0 * K), round(x1 * K) - 1, round(y1 * K) - 1), fill=q)

    def scritta(self, testo, x0, y0, x1, y1, nome, colore, luce=0, ombra=None):
        """La scritta più grande che ci sta, in mezzo al riquadro."""
        alto = int((y1 - y0) * K * 1.5)
        while True:
            f = carattere(nome, alto)
            a, b, c, e = f.getbbox(testo)
            if c - a <= (x1 - x0) * K and e - b <= (y1 - y0) * K:
                break
            alto -= 2
        x, y = ((x0 + x1) * K - (c - a)) / 2 - a, ((y0 + y1) * K - (e - b)) / 2 - b
        if ombra:
            self.d.text((x + 2 * K * .7, y + 2 * K * .9), testo, font=f, fill=ombra)
        self.d.text((x, y), testo, font=f, fill=colore)
        if luce:
            self.dl.text((x, y), testo, font=f, fill=luce)


def vetri(f, x0, y0, x1, y1, r, ante=2, telaio=(214, 212, 204)):
    """Una finestra a due ante: telaio, vetro col cielo riflesso e la tenda dietro."""
    f.r(x0, y0, x1, y1, telaio)
    w = (x1 - x0 - 2) / ante
    for a in range(ante):
        q = r.uniform(.15, .55)
        v = (int(40 + 80 * q), int(50 + 88 * q), int(60 + 92 * q))
        xa, xb = x0 + 2 + a * w, x0 + a * w + w
        f.r(xa, y0 + 2, xb, y1 - 2, v)
        f.r(xa, y0 + 2, xb, y0 + 7, scala(v, .6))
        f.r(xa, y0 + 2, xa + 1.5, y1 - 2, scala(v, .65))
        f.l(xa + 1, y0 + 3, xb - 1, y1 - 3)
        if r.random() < .45:                            # la tenda bianca
            f.r(xa + 2, y0 + 5, xb - 1, y1 - 2, scala((170, 172, 168), r.uniform(.72, .95)))
    f.r(x0, (y0 + y1) / 2 + 9, x1, (y0 + y1) / 2 + 10.4, telaio)


def muri():
    r = random.Random(5)
    f = Foglio(LATO, LATO, INTONACO)
    for i in range(8):
        x = i * C
        # persiane alla salentina, cornice di pietra e davanzale
        y, legno = PERSIANE, [(66, 88, 70), (66, 88, 70), (70, 90, 72), (62, 84, 68)][i % 4]
        f.r(x + 36, y + 27, x + 92, y + 97, PIETRA)
        f.r(x + 36, y + 27, x + 92, y + 28.5, scala(PIETRA, 1.12))
        f.r(x + 41, y + 33, x + 87, y + 92, (40, 42, 42))
        chiuse = i in (2, 5)
        if not chiuse:
            vetri(f, x + 42, y + 34, x + 86, y + 92, r)
        for a, b in (((41, 63.5), (64.5, 87)) if chiuse else ((16, 40), (88, 112))):
            f.r(x + a - 1, y + 32, x + b + 1.5, y + 94, scala(INTONACO, .72))        # l'ombra sul muro
            f.r(x + a, y + 32, x + b, y + 92, legno)
            for k in range(13):
                f.r(x + a + 3, y + 35 + k * 4.3, x + b - 3, y + 37 + k * 4.3, scala(legno, .66))
                f.r(x + a + 3, y + 37 + k * 4.3, x + b - 3, y + 37.8 + k * 4.3, scala(legno, 1.25))
        f.r(x + 33, y + 92, x + 95, y + 97, scala(PIETRA, 1.06))
        f.r(x + 34, y + 97, x + 94, y + 100, scala(INTONACO, .70))
        # tapparelle a varie altezze, infissi d'alluminio
        y = TAPPARELLE
        f.r(x + 31, y + 30, x + 97, y + 96, scala(INTONACO, .84))
        vetri(f, x + 34, y + 33, x + 94, y + 93, r, 2, (188, 188, 184))
        giu = [14, 26, 60, 9, 38, 18, 60, 22][i]
        f.r(x + 34, y + 33, x + 94, y + 33 + giu, (196, 190, 172))
        for k in range(int(giu / 3)):
            f.r(x + 34, y + 33 + k * 3, x + 94, y + 34 + k * 3, (150, 145, 130))
        f.l(x + 34, y + 33, x + 94, y + 33 + giu, 0)
        f.r(x + 30, y + 93, x + 98, y + 97, scala(PIETRA, 1.02))
        f.r(x + 31, y + 97, x + 97, y + 100, scala(INTONACO, .72))
        # finestre a nastro: vetri scuri fra due fasce di cemento
        y = NASTRO
        f.r(x, y + 34, x + C, y + 98, (54, 56, 56))
        for a in range(4):
            q = r.uniform(.15, .6)
            v = (int(38 + 78 * q), int(50 + 88 * q), int(60 + 92 * q))
            xa = x + a * 32 + 1.5
            f.r(xa, y + 37, xa + 29, y + 95, v)
            f.r(xa, y + 37, xa + 29, y + 42, scala(v, .6))
            f.r(xa, y + 74, xa + 29, y + 75.5, (54, 56, 56))
            f.l(xa + 1, y + 38, xa + 28, y + 94)
            if r.random() < .35:
                h = r.randint(8, 34)
                f.r(xa, y + 37, xa + 29, y + 37 + h, (176, 174, 162))
        for a in range(2):
            f.r(x + a * 64, y, x + a * 64 + 1.2, y + 34, scala(INTONACO, .80))
            f.r(x + a * 64, y + 98, x + a * 64 + 1.2, y + C, scala(INTONACO, .80))
        f.r(x, y + 98, x + C, y + 100, scala(INTONACO, .66))
        # piano terra: finestra con la grata, zoccolo
        for y in (GRATE, ZOCCOLO):
            f.r(x, y + 102, x + C, y + C, scala(PIETRA, .80))
            f.r(x, y + 100.5, x + C, y + 102.5, scala(PIETRA, 1.04))
            for a in range(3):
                f.r(x + a * 42.67, y + 102.5, x + a * 42.67 + 1, y + C, scala(PIETRA, .62))
        y = GRATE
        f.r(x + 36, y + 28, x + 92, y + 88, PIETRA)
        f.r(x + 41, y + 33, x + 87, y + 84, (34, 36, 38))
        vetri(f, x + 43, y + 35, x + 85, y + 84, r)
        f.r(x + 33, y + 84, x + 95, y + 89, scala(PIETRA, 1.05))
        f.r(x + 34, y + 89, x + 94, y + 92, scala(INTONACO, .72))
        # rimesse dei Vigili del Fuoco: porta rossa a pannelli fra due pilastri di cemento
        y = GARAGE
        f.r(x, y, x + C, y + C, scala(INTONACO, .97))
        f.r(x + 9, y + 18, x + 119, y + C, (52, 48, 46))
        for k in range(6):
            ya, yb = y + 21 + k * 17.8, y + 21 + (k + 1) * 17.8
            rosso = scala((178, 34, 26), r.uniform(.93, 1.05))
            f.r(x + 12, ya, x + 116, yb, rosso)
            f.r(x + 12, ya, x + 116, ya + 1.3, scala(rosso, 1.25))
            f.r(x + 12, yb - 1.8, x + 116, yb, scala(rosso, .55))
            for a in range(4):
                xa = x + 16 + a * 25
                if k == 2:
                    q = r.uniform(.2, .6)
                    f.r(xa, ya + 3, xa + 21, yb - 4, (int(40 + 80 * q), int(48 + 86 * q), int(54 + 90 * q)))
                    f.l(xa + 1, ya + 4, xa + 20, yb - 5)
                else:
                    f.r(xa, ya + 4, xa + 21, ya + 5, scala(rosso, .78))
                    f.r(xa, yb - 5, xa + 21, yb - 4, scala(rosso, 1.15))
        f.scritta(str(i + 1), x + 55, y + 3, x + 73, y + 16, "Oswald", (60, 58, 54))
        # castello di manovra: solaio, finestrone vuoto e ringhiera
        y = TORRE
        f.r(x, y, x + C, y + C, (206, 200, 188))
        f.r(x, y, x + C, y + 14, (176, 170, 158))
        f.r(x, y + 14, x + C, y + 17, (112, 106, 98))
        f.r(x + 28, y + 30, x + 100, y + C - 8, (42, 40, 38))
        f.r(x + 28, y + 30, x + 34, y + C - 8, (88, 84, 78))
        for a in range(3):
            f.r(x + 28, y + 82 + a * 13, x + 100, y + 84.5 + a * 13, (186, 40, 30))
        f.r(x + 24, y + C - 8, x + 104, y + C - 3, (168, 162, 150))
    # macchie, colature sotto i davanzali e in cima, umido in basso; tutto si ripete sui lati
    a = np.asarray(f.im.resize((LATO, LATO), Image.LANCZOS), float)
    n1, n2 = np.tile(nuvole(512, 5, 3), (2, 2)), np.tile(nuvole(512, 24, 8), (2, 2))
    colata = np.repeat(np.tile(nuvole(512, 60, 5)[:1], (1, 2)), LATO, 0)
    yy = np.arange(LATO)[:, None] % C
    a *= (.90 + .16 * n1 + .05 * (n2 - .5))[..., None]
    alto = np.where(np.arange(LATO)[:, None] < GARAGE, np.clip(1 - yy / 60, 0, 1), 0)
    a *= (1 - .16 * alto * np.clip(colata * 2.2 - .9, 0, 1))[..., None]
    a[GRATE:CIECO] *= (1 - .20 * np.clip((yy[GRATE:CIECO] - 84) / 44, 0, 1) * n2[GRATE:CIECO])[..., None]
    a[ZOCCOLO:GARAGE] *= (1 - .20 * np.clip((yy[ZOCCOLO:GARAGE] - 84) / 44, 0, 1) * n2[ZOCCOLO:GARAGE])[..., None]
    a += np.random.default_rng(2).normal(0, 2.2, a.shape[:2])[..., None]
    salva(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "caserme")
    salva(f.lu.resize((LATO // 2, LATO // 2), Image.BOX), "caserme_luci")


def pezzi():
    r = random.Random(9)
    f = Foglio(1024, 512, (150, 146, 138))
    for nome, (fondo, lettere) in INSEGNE.items():      # cassonetti luminosi: bordo di metallo, pannello più scuro ai lati
        x0, y0, x1, y1 = R_INSEGNA[nome]
        f.r(x0, y0, x1, y1, (92, 94, 96))
        f.r(x0 + 2, y0 + 2, x1 - 2, y0 + 4, (176, 178, 178))
        f.r(x0 + 6, y0 + 6, x1 - 6, y1 - 6, scala(fondo, .72))
        f.r(x0 + 9, y0 + 9, x1 - 9, y1 - 9, fondo)
        f.l(x0 + 9, y0 + 9, x1 - 9, y1 - 9, 46)
        f.scritta(nome, x0 + 26, y0 + 20, x1 - 26, y1 - 20, "Montserrat-ExtraBold" if os.path.exists(os.path.join(QUI, "..", "caratteri", "Montserrat-ExtraBold.ttf")) else "ArchivoBlack", lettere, 255, scala(fondo, .5))
    for nome, (x0, y0, x1, y1) in R_TARGA.items():      # targhe di marmo con le lettere incise, quattro borchie
        ros = nome.endswith(("VV.F.", "FUOCO"))
        blu = nome.startswith(("QUES", "COMMI"))
        f.r(x0, y0, x1, y1, (120, 114, 104))
        f.r(x0 + 2, y0 + 2, x1 - 3, y1 - 3, (150, 30, 24) if ros else (28, 74, 132) if blu else (226, 222, 210))
        for a, b in ((7, 7), (118, 7), (7, 74), (118, 74)):
            f.r(x0 + a, y0 + b, x0 + a + 3, y0 + b + 3, (176, 150, 84))
        parole = nome.split(" ")
        righe = [parole[0], " ".join(parole[1:])] if len(nome) < 24 else ["COMANDO", "VIGILI", "DEL FUOCO"]
        alto = 56 / len(righe)
        for i, t in enumerate(righe):
            f.scritta(t, x0 + 12, y0 + 14 + i * alto + 2, x1 - 13, y0 + 14 + (i + 1) * alto - 3, "Oswald", (240, 236, 226) if ros or blu else (40, 40, 44))
    x0, y0, x1, y1 = R["italia"]
    for i, c in enumerate(((22, 128, 66), (236, 234, 226), (196, 34, 42))):
        f.r(x0 + i * 32, y0, x0 + i * 32 + 32, y1, c)
    x0, y0, x1, y1 = R["europa"]
    f.r(x0, y0, x1, y1, (26, 54, 142))
    for i in range(12):
        a = i * np.pi / 6
        f.scritta("*", x0 + 48 + 19 * np.sin(a) - 5, y0 + 32 - 19 * np.cos(a) - 5, x0 + 53 + 19 * np.sin(a), y0 + 37 - 19 * np.cos(a), "ArchivoBlack", (244, 208, 56))
    x0, y0, x1, y1 = R["115"]
    f.r(x0, y0, x1, y1, (176, 30, 24))
    f.scritta("115", x0 + 14, y0 + 9, x1 - 14, y1 - 9, "ArchivoBlack", (246, 240, 226))
    x0, y0, x1, y1 = R["clima"]                         # motore del condizionatore
    f.r(x0, y0, x1, y1, (214, 212, 204))
    f.d.ellipse([v * K for v in (x0 + 8, y0 + 10, x0 + 48, y0 + 54)], fill=(70, 72, 72))
    for k in range(9):
        f.r(x0 + 8, y0 + 13 + k * 4.6, x0 + 48, y0 + 14.2 + k * 4.6, (150, 150, 146))
    f.r(x0 + 53, y0 + 8, x0 + 60, y1 - 8, (184, 182, 174))
    x0, y0, x1, y1 = R["cisterna"]
    for k in range(32):
        f.r(x0 + k * 4, y0, x0 + k * 4 + 4, y1, scala((186, 190, 190), .72 + .36 * abs(np.sin(k * .8))))
    x0, y0, x1, y1 = R["porta"]                         # ingresso: due ante a vetri col telaio blu scuro, sopraluce
    f.r(x0, y0, x1, y1, (42, 48, 58))
    f.r(x0 + 6, y0 + 6, x1 - 6, y0 + 30, (150, 168, 172))
    f.l(x0 + 6, y0 + 6, x1 - 6, y0 + 30)
    for a in (6, 66):
        f.r(x0 + a, y0 + 36, x0 + a + 56, y1 - 4, (58, 66, 78))
        f.r(x0 + a + 6, y0 + 42, x0 + a + 50, y1 - 44, (112, 130, 138))
        f.r(x0 + a + 6, y0 + 42, x0 + a + 50, y0 + 58, (76, 90, 98))
        f.d.polygon([(v + (x0 + a if i % 2 == 0 else y0)) * K for i, v in enumerate((14, 104, 34, 62, 42, 62, 22, 104))], fill=(150, 166, 172))
        f.l(x0 + a + 6, y0 + 42, x0 + a + 50, y1 - 44, 190)
        f.r(x0 + a + 6, y1 - 36, x0 + a + 50, y1 - 12, (48, 55, 66))
    f.r(x0 + 58, y0 + 84, x0 + 61, y0 + 116, (206, 204, 196))
    f.r(x0 + 68, y0 + 84, x0 + 71, y0 + 116, (206, 204, 196))
    x0, y0, x1, y1 = R["portoncino"]
    f.r(x0, y0, x1, y1, (60, 62, 64))
    f.r(x0 + 5, y0 + 5, x1 - 5, y1 - 3, (96, 100, 102))
    f.r(x0 + 12, y0 + 14, x1 - 12, y0 + 64, (70, 82, 90))
    f.l(x0 + 12, y0 + 14, x1 - 12, y0 + 64)
    f.r(x0 + 62, y0 + 84, x0 + 68, y0 + 100, (200, 198, 190))
    for nome, c in (("cemento", (182, 178, 168)), ("tetto", (168, 160, 148)), ("scuro", (52, 54, 56)), ("chiaro", (206, 206, 200)), ("rosso", (178, 34, 26)),
                    ("bianco", (232, 230, 222)), ("sotto", (150, 144, 132)), ("lampada", (250, 240, 214)), ("giallo", (222, 178, 40)), ("marmo", (214, 206, 188))):
        x0, y0, x1, y1 = R[nome]
        f.r(x0 - 2, y0 - 2, x1 + 2, y1 + 2, c)
    x0, y0, x1, y1 = R["tetto"]                         # guaina a teli
    for k in range(4):
        f.r(x0 + k * 32, y0, x0 + k * 32 + 1.4, y1, (132, 126, 116))
    x0, y0, x1, y1 = R["marmo"]
    f.r(x0, y0 + 63, x1, y0 + 64, (176, 168, 150))
    x0, y0, x1, y1 = R["sbarra"]
    for k in range(4):
        f.r(x0 + k * 31, y0, x0 + k * 31 + 16, y1, (190, 34, 28))
        f.r(x0 + k * 31 + 16, y0, x0 + k * 31 + 31, y1, (236, 234, 226))
    f.l(*R["lampada"])
    a = np.asarray(f.im.resize((1024, 512), Image.LANCZOS), float)
    n = np.tile(nuvole(512, 9, 41), (1, 2))
    a *= (.93 + .12 * n)[..., None]
    a[340:468, :256] *= (.86 + .26 * np.tile(nuvole(128, 5, 6), (1, 2)))[..., None]
    salva(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "caserme_pezzi")
    salva(f.lu.resize((1024, 512), Image.BOX), "caserme_pezzi_luci")
    im = Image.new("RGBA", (256, 256), (62, 64, 64, 0))  # a sinistra la grata, a destra il traliccio bianco e rosso
    d = ImageDraw.Draw(im)
    for k in range(7):
        x = 3 + k * 19
        d.rectangle((x, 0, x + 5, 255), fill=(66, 68, 70, 255))
        d.rectangle((x, 0, x + 1, 255), fill=(112, 114, 114, 255))
    for y in (2, 82, 168, 247):
        d.rectangle((0, y, 122, y + 6), fill=(74, 76, 78, 255))
    for m in range(2):
        c = ((190, 40, 32, 255), (232, 230, 224, 255))[m]
        t = Image.new("RGBA", (128, 128), c[:3] + (0,))
        e = ImageDraw.Draw(t)
        for x in (2, 112):
            e.rectangle((x, 0, x + 13, 127), fill=c)
        for a in (0, 64):
            e.line((8, a, 120, a + 32), fill=scala(c[:3], .85) + (255,), width=8)
            e.line((120, a + 32, 8, a + 64), fill=scala(c[:3], .85) + (255,), width=8)
        im.paste(t, (128, m * 128))
    salva(im.resize((128, 128), Image.LANCZOS), "caserme_ferri")


def salva(im, nome):
    p = os.path.join(RES, "Textures", "props", nome + ".png")
    (im.quantize(230, dither=Image.Dither.FLOYDSTEINBERG) if im.mode == "RGB" else im).save(p, optimize=True)
    if not os.path.exists(p + ".meta"):
        righe = META.split("\n")
        righe[1] = "guid: " + uuid.uuid4().hex
        open(p + ".meta", "w", encoding="utf-8").write("\n".join(righe))
    print(f"{nome}.png {im.size[0]}x{im.size[1]} {os.path.getsize(p) // 1024} KB")


if __name__ == "__main__":
    muri()
    pezzi()
