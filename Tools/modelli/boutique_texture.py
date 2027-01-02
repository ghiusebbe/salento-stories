#!/usr/bin/env python3
"""
I disegni di Abbigliamento Cielo, a Galatina (Tools/modelli/boutique.py): cartelli dell'allestimento, scatole, specchio, tabella delle taglie, metro da
sarta, cassa; parquet a spina di pesce e tappeto. Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/boutique_texture.py     scrive Assets/Salento/Resources/Salento/Textures/props/bou_*.png
"""
import math
import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
try:
    from PIL import Image, ImageDraw
    from radio_texture import S, USCITA, r, scrivi
except ImportError:                       # dentro Blender serve solo POSTI
    pass

LARGO, ALTO = 1024, 512
PETROLIO, PANNA, CIPRIA, ORO, NERO, TERRA = (14, 90, 100), (246, 240, 228), (232, 190, 176), (206, 164, 92), (34, 32, 34), (186, 92, 62)

# x, y, larghezza, altezza nel foglio (in unità, 2 pixel l'una nel file): lo legge anche boutique.py
POSTI = dict(nome=(0, 0, 400, 112), arrivo=(400, 0, 208, 272), manifesto0=(608, 0, 144, 200), manifesto1=(752, 0, 144, 200), taglie=(896, 0, 128, 168), specchio=(0, 112, 192, 400), scatola=(192, 112, 208, 80), prova=(192, 192, 208, 80),
             metro=(192, 272, 416, 24), cartone=(192, 296, 160, 112), cassa=(352, 296, 128, 80), tasti=(480, 296, 128, 80), uscita=(608, 200, 144, 54), orari=(752, 200, 144, 112), colori=(896, 168, 128, 96), tappeto=(608, 312, 288, 200),
             sconto=(896, 264, 128, 96), quaderno=(352, 376, 112, 80))


def fogli():
    im = Image.new("RGB", (LARGO * S, ALTO * S), PANNA)
    caso = random.Random(8)

    def pezzo(nome, fondo):
        w, h = POSTI[nome][2:]
        t = Image.new("RGB", (w * S, h * S), fondo)
        return t, ImageDraw.Draw(t), w, h

    def metti(nome, t):
        im.paste(t, (POSTI[nome][0] * S, POSTI[nome][1] * S))

    def nuvola(d, x, y, k, c):
        for dx, dy, a in ((-16, 2, 10), (-4, -5, 14), (12, 0, 11)):
            d.ellipse([(x + (dx - a) * k) * S, (y + (dy - a) * k) * S, (x + (dx + a) * k) * S, (y + (dy + a) * k) * S], fill=c)
        r(d, x - 24 * k, y + 1 * k, x + 22 * k, y + 12 * k, c, 5 * k)

    t, d, w, h = pezzo("nome", PETROLIO)
    nuvola(d, 56, 56, 1.3, PANNA)
    scrivi(d, 236, 46, "CIELO", "Marcellus.ttf", 62, PANNA, 260)
    scrivi(d, 236, 91, "moda donna · uomo", "Marcellus.ttf", 17, ORO, 260)
    metti("nome", t)
    t, d, w, h = pezzo("arrivo", PANNA)
    d.rectangle([8 * S, 8 * S, (w - 8) * S, (h - 8) * S], outline=PETROLIO, width=2 * S)
    scrivi(d, w / 2, 46, "Nuova", "GreatVibes.ttf", 46, TERRA, w - 40)
    scrivi(d, w / 2, 92, "COLLEZIONE", "Marcellus.ttf", 31, PETROLIO, w - 36)
    scrivi(d, w / 2, 126, "IN ARRIVO", "Marcellus.ttf", 31, PETROLIO, w - 36)
    d.line([60 * S, 152 * S, (w - 60) * S, 152 * S], fill=ORO, width=2 * S)
    for k, c in enumerate(("il corriere ha detto", "«domani» tre volte:", "ci crediamo ancora")):
        scrivi(d, w / 2, 176 + k * 20, c, "Poppins-Medium.ttf", 14, NERO, w - 36)
    nuvola(d, w / 2, 244, 0.8, CIPRIA)
    metti("arrivo", t)
    t, d, w, h = pezzo("manifesto0", CIPRIA)                        # ago, filo e sole
    d.ellipse([32 * S, 26 * S, 112 * S, 106 * S], fill=TERRA)
    d.line([(20 + k * 1.05) * S if q == 0 else (120 + 16 * math.sin(k / 9)) * S for k in range(100) for q in range(2)], fill=PETROLIO, width=2 * S)
    d.line([30 * S, 150 * S, 116 * S, 46 * S], fill=NERO, width=4 * S)
    d.ellipse([108 * S, 42 * S, 120 * S, 54 * S], outline=NERO, width=2 * S)
    scrivi(d, w / 2, 178, "SU MISURA", "Marcellus.ttf", 21, NERO, w - 18)
    metti("manifesto0", t)
    t, d, w, h = pezzo("manifesto1", PETROLIO)                     # una gruccia e la luna
    d.ellipse([46 * S, 20 * S, 98 * S, 72 * S], fill=PANNA)
    d.arc([64 * S, 62 * S, 82 * S, 80 * S], 150, 420, fill=ORO, width=3 * S)
    d.line([72 * S, 80 * S, 72 * S, 90 * S], fill=ORO, width=3 * S)
    d.line([72 * S, 90 * S, 20 * S, 122 * S, 124 * S, 122 * S, 72 * S, 90 * S], fill=ORO, width=4 * S, joint="curve")
    scrivi(d, w / 2, 152, "la domenica", "GreatVibes.ttf", 25, PANNA, w - 18)
    scrivi(d, w / 2, 178, "SI ESCE BENE", "Marcellus.ttf", 16, PANNA, w - 18)
    metti("manifesto1", t)
    t, d, w, h = pezzo("taglie", PANNA)
    r(d, 0, 0, w, 30, TERRA)
    scrivi(d, w / 2, 15, "LE TAGLIE", "ArchivoBlack.ttf", 16, PANNA, w - 10)
    for k, (a, b) in enumerate((("S", "prima di Natale"), ("M", "dopo Natale"), ("L", "dopo Pasqua"), ("XL", "dopo il matrimonio"), ("XXL", "il matrimonio era qui"))):
        y = 47 + k * 25
        scrivi(d, 20, y, a, "ArchivoBlack.ttf", 14, PETROLIO, 32)
        scrivi(d, 81, y, b, "Poppins-Medium.ttf", 10, NERO, 86)
        d.line([8 * S, (y + 12) * S, (w - 8) * S, (y + 12) * S], fill=CIPRIA, width=S)
    metti("taglie", t)

    w, h = POSTI["specchio"][2:]                                     # specchio: niente riflessi veri, una luce in diagonale
    t = Image.new("RGB", (w, h))
    px = t.load()
    for y in range(h):
        for x in range(w):
            u, v = x / w, y / h
            b = 0.86 - 0.26 * v + 0.10 * math.exp(-((u + v * 0.55 - 0.62) * 9) ** 2) + 0.06 * math.exp(-((u + v * 0.55 - 0.86) * 16) ** 2)
            px[x, y] = tuple(int(min(255, c * b)) for c in (214, 226, 228))
    im.paste(t.resize((w * S, h * S), Image.BICUBIC), (POSTI["specchio"][0] * S, POSTI["specchio"][1] * S))

    t, d, w, h = pezzo("scatola", PETROLIO)
    r(d, 40, 14, w - 40, h - 14, PANNA)
    scrivi(d, w / 2, 32, "CIELO", "Marcellus.ttf", 25, PETROLIO, 110)
    scrivi(d, w / 2, 54, "fragile, c'è un'idea", "Poppins-Medium.ttf", 9, NERO, 116)
    metti("scatola", t)
    t, d, w, h = pezzo("prova", TERRA)
    scrivi(d, w / 2, 30, "CAMERINO", "Marcellus.ttf", 30, PANNA, w - 20)
    scrivi(d, w / 2, 60, "uno alla volta, pure i fidanzati", "Poppins-Medium.ttf", 12, PANNA, w - 20)
    metti("prova", t)
    t, d, w, h = pezzo("metro", (246, 212, 92))
    for k in range(105):
        d.line([k * 4 * S, 0, k * 4 * S, (13 if k % 10 == 0 else 9 if k % 5 == 0 else 5) * S], fill=NERO, width=S)
    for k in range(1, 11):
        scrivi(d, k * 40 - 8, 17, str(k * 10), "Oswald.ttf", 9, TERRA)
    metti("metro", t)
    t, d, w, h = pezzo("cartone", (196, 154, 104))
    for k in range(60):
        g = caso.randint(-8, 8)
        y = caso.uniform(0, h)
        r(d, 0, y, w, y + 1, (196 + g, 154 + g, 104 + g))
    r(d, 66, 0, 94, h, (214, 180, 130))
    scrivi(d, 34, 30, "ALTO", "Oswald.ttf", 16, (110, 76, 44))
    scrivi(d, 34, 50, "FRAGILE", "Oswald.ttf", 11, (150, 40, 30))
    r(d, 102, 62, 152, 100, (246, 244, 238))
    for k in range(18):
        r(d, 106 + k * 2.4, 66, 106 + k * 2.4 + caso.choice((0.8, 1.5)), 84, NERO)
    scrivi(d, 127, 92, "Galatina (LE)", "Oswald.ttf", 7, NERO, 46)
    metti("cartone", t)
    t, d, w, h = pezzo("cassa", (24, 46, 52))
    scrivi(d, w / 2, 24, "TOTALE", "Oswald.ttf", 15, (150, 214, 210))
    scrivi(d, w / 2, 52, "0,00 €", "ArchivoBlack.ttf", 26, (236, 250, 240), w - 14)
    metti("cassa", t)
    t, d, w, h = pezzo("tasti", (222, 218, 208))
    for k in range(20):
        r(d, 6 + k % 5 * 24, 6 + k // 5 * 18, 26 + k % 5 * 24, 20 + k // 5 * 18, TERRA if k == 19 else PETROLIO if k % 5 == 4 else (250, 248, 242), 2)
    metti("tasti", t)
    t, d, w, h = pezzo("uscita", (20, 120, 62))
    scrivi(d, w / 2, h / 2 - 2, "USCITA", "ArchivoBlack.ttf", 27, (255, 255, 255), w - 20)
    metti("uscita", t)
    t, d, w, h = pezzo("orari", PANNA)
    r(d, 0, 0, w, 24, PETROLIO)
    scrivi(d, w / 2, 12, "ORARIO", "Marcellus.ttf", 16, PANNA)
    for k, c in enumerate(("9 - 13  /  17 - 20:30", "giovedì pomeriggio chiuso", "controra: non bussare", "festa patronale: speriamo")):
        scrivi(d, w / 2, 40 + k * 18, c, "Poppins-Medium.ttf", 10.5, NERO, w - 12)
    metti("orari", t)
    t, d, w, h = pezzo("colori", PANNA)                            # campioni di stoffa
    for k, c in enumerate((PETROLIO, TERRA, CIPRIA, ORO, (92, 108, 74), (238, 226, 200), (60, 66, 96), (150, 52, 58))):
        x, y = 8 + k % 4 * 29, 8 + k // 4 * 42
        r(d, x, y, x + 25, y + 30, c)
        for q in range(8):
            d.line([(x + q * 3.2) * S, y * S, (x + q * 3.2) * S, (y + 30) * S], fill=tuple(int(v * 0.9) for v in c), width=S)
        r(d, x + 3, y + 33, x + 22, y + 36, (150, 146, 138))
    metti("colori", t)
    t, d, w, h = pezzo("sconto", TERRA)
    scrivi(d, w / 2, 24, "SCONTI", "ArchivoBlack.ttf", 23, PANNA, w - 14)
    scrivi(d, w / 2, 52, "ai parenti", "GreatVibes.ttf", 24, PANNA, w - 14)
    scrivi(d, w / 2, 78, "(fino al secondo grado)", "Poppins-Medium.ttf", 9, PANNA, w - 14)
    metti("sconto", t)
    t, d, w, h = pezzo("quaderno", (250, 248, 240))
    for k in range(9):
        d.line([0, (10 + k * 8) * S, w * S, (10 + k * 8) * S], fill=(190, 204, 222), width=S)
    for k, c in enumerate(("Signora Pina: orlo", "Cosimo: allargare", "Cosimo: allargare ancora")):
        scrivi(d, w / 2, 14 + k * 16, c, "CaveatBrush.ttf", 11, (40, 56, 110), w - 8)
    metti("quaderno", t)
    t, d, w, h = pezzo("tappeto", CIPRIA)
    for k, (a, c) in enumerate(((0, TERRA), (8, PANNA), (12, PETROLIO), (26, PANNA), (30, CIPRIA))):
        d.rectangle([a * S, a * S, (w - a) * S, (h - a) * S], fill=c)
    for x in range(4):
        for y in range(3):
            cx, cy = 30 + (w - 60) * (x + 0.5) / 4, 30 + (h - 60) * (y + 0.5) / 3
            d.polygon([((cx + 22 * math.cos(a)) * S, (cy + 18 * math.sin(a)) * S) for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2)], fill=PETROLIO if (x + y) % 2 else TERRA)
            d.polygon([((cx + 10 * math.cos(a)) * S, (cy + 8 * math.sin(a)) * S) for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2)], fill=PANNA)
    metti("tappeto", t)
    im.resize((LARGO * 2, ALTO * 2), Image.LANCZOS).save(os.path.join(USCITA, "bou_fogli.png"))


def parquet():
    """Spina di pesce di rovere chiaro: si ripete a ogni lato, listelli 1 x 4, 16 per lato."""
    n, s, u = 256, 6, 16
    caso = random.Random(3)
    im = Image.new("RGB", (n * s, n * s), (150, 110, 70))
    d = ImageDraw.Draw(im)
    lati = n // u
    for y in range(lati):
        for x in range(lati):
            k = (x - y) % 8
            if k not in (0, 7):                                       # un listello comincia dove la spina fa 0 (steso) o 7 (in piedi)
                continue
            w, h = (4, 1) if k == 0 else (1, 4)
            g = caso.randint(-13, 11)
            c, v = (200 + g, 158 + g, 108 + g // 2), (188 + g, 146 + g, 97 + g // 2)
            for ox in (0, -lati):
                for oy in (0, -lati):
                    a, b = (x + ox) * u * s, (y + oy) * u * s
                    d.rectangle([a + 2, b + 2, a + w * u * s - 3, b + h * u * s - 3], fill=c)
                    vene = random.Random(x * 31 + y)                  # le vene, lungo il listello
                    for q in range(13):
                        m, e = vene.uniform(5, u * s - 6), vene.randint(-9, 4)
                        i, f = sorted((vene.uniform(4, 4 * u * s - 5), vene.uniform(4, 4 * u * s - 5)))
                        d.line([a + i, b + m, a + f, b + m + vene.uniform(-3, 3)] if w > h else [a + m, b + i, a + m + vene.uniform(-3, 3), b + f], fill=tuple(z + e for z in v), width=vene.choice((2, 3, 4)))
    im.resize((512, 512), Image.LANCZOS).save(os.path.join(USCITA, "bou_parquet.png"))


if __name__ == "__main__":
    fogli()
    parquet()
