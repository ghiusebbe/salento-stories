"""
Le figure dell'officina (Tools/modelli/officina.py): il pavimento tutto intero, la parete, la lamiera del tetto e il foglio dei cartelli. Serve Pillow (sessioni cloud).

    python3 Tools/modelli/officina_texture.py

Il pavimento è un'immagine sola grande quanto la stanza (11,6 x 13,6 m): così macchie d'olio, gomme e strisce stanno al posto giusto.
Il calendario lo disegna Tools/genera_calendario_officina.py. Marche tutte inventate.
"""
import math
import os

import numpy as np

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:                                                       # dentro Blender: servono solo le caselle del foglio
    Image = None

from negozio_texture import USCITA, carattere, scritta

K = 2
STANZA = (11.6, 13.6)
# ---- nome -> (x, y, larghezza, altezza), origine in alto a sinistra
CARTELLI = {"tariffe": (0, 0, 200, 270), "gomme": (200, 0, 200, 270), "olio": (400, 0, 200, 270), "rally": (600, 0, 200, 270), "credito": (800, 0, 224, 130), "fumo": (800, 130, 110, 110),
            "testa": (910, 130, 114, 110), "dipinta": (0, 270, 700, 110), "filtri": (700, 270, 108, 70), "freni": (808, 270, 108, 70), "cinghie": (916, 270, 108, 70), "lampadine": (700, 340, 108, 70),
            "batteria": (808, 340, 108, 70), "latta": (916, 340, 108, 100), "targa1": (0, 380, 170, 40), "targa2": (170, 380, 170, 40), "targa3": (340, 380, 170, 40), "diploma": (510, 380, 150, 110),
            "piano": (0, 420, 340, 60), "orologio": (700, 410, 100, 100), "foto": (340, 420, 160, 90), "barattolo": (808, 440, 216, 70)}


def salva(im, nome, misura, colori=0):
    im = im.convert("RGB").resize(misura, Image.LANCZOS)
    if colori:
        im = im.quantize(colori, dither=Image.Dither.NONE).convert("RGB")
    im.save(os.path.join(USCITA, nome + ".png"), optimize=True)
    print(nome, im.size, os.path.getsize(os.path.join(USCITA, nome + ".png")))


def nuvole(w, h, cx, cy, caso):
    """Rumore morbido fra -1 e 1 che si ripete senza giunture."""
    g = np.tile(caso.random((cy, cx)), (3, 3))
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((w * 3, h * 3), Image.BICUBIC), float)[h:2 * h, w:2 * w] / 127.5 - 1


def maschera(w, h, disegna, sfoca=0):
    m = Image.new("L", (w, h), 0)
    disegna(ImageDraw.Draw(m))
    if sfoca:
        m = m.filter(ImageFilter.GaussianBlur(sfoca))
    return np.asarray(m, float)[..., None] / 255


def chiazza(d, x, y, r, caso, pieno=255):
    """Una macchia dal bordo ondulato, con qualche goccia attorno."""
    f = caso.random(3) * 6.28
    p = []
    for k in range(40):
        a = k * math.tau / 40
        q = r * (1 + .16 * math.sin(a * 3 + f[0]) + .1 * math.sin(a * 5 + f[1]) + .05 * math.sin(a * 11 + f[2]))
        p.append((x + q * math.cos(a), y + q * math.sin(a) * .8))
    d.polygon(p, fill=pieno)
    for _ in range(7):
        a, q, s = caso.random() * 6.28, r * (1.15 + caso.random() * .6), r * (.04 + caso.random() * .08)
        d.ellipse((x + q * math.cos(a) - s, y + q * math.sin(a) * .8 - s, x + q * math.cos(a) + s, y + q * math.sin(a) * .8 + s), fill=pieno)


def pavimento():
    n, caso = 1024, np.random.default_rng(7)
    px, py = n / STANZA[0], n / STANZA[1]
    def P(x, y):                                                          # da metri (centro stanza, y verso il fondo) a pixel
        return (x + STANZA[0] / 2) * px, (STANZA[1] / 2 - y) * py
    m = nuvole(n, n, 4, 5, caso) * 9 + nuvole(n, n, 14, 16, caso) * 7 + nuvole(n, n, 60, 70, caso) * 5 + caso.normal(0, 4.5, (n, n))
    a = np.array((142, 137, 128), float) + m[..., None] * np.array((1, .98, .92))
    yy, xx = np.mgrid[0:n, 0:n]
    lastra = ((xx * 3 // n) + (yy * 4 // n) * 3)
    a += caso.normal(0, 4, 12)[lastra][..., None]
    g = maschera(n, n, lambda d: [d.line((n * k / 3, 0, n * k / 3, n), fill=255, width=4) for k in (1, 2)] + [d.line((0, n * k / 4, n, n * k / 4), fill=255, width=4) for k in (1, 2, 3)], .8)
    a = a * (1 - g * .55)
    def crepe(d):
        for _ in range(7):
            x, y, b = caso.random() * n, caso.random() * n, caso.random() * 6.28
            p = [(x, y)]
            for _ in range(14):
                b += caso.normal() * .5
                x, y = x + 13 * math.cos(b), y + 13 * math.sin(b)
                p.append((x, y))
            d.line(p, fill=150, width=1)
    a *= 1 - maschera(n, n, crepe, .5) * .45
    # le strisce gialle del posto auto, mangiate dalle gomme
    def strisce(d):
        for s in (-1, 1):
            d.rectangle((*P(s * 2.55 - .06, 3.2), *P(s * 2.55 + .06, -3.6)), fill=255)
        d.rectangle((*P(-2.61, 3.26), *P(2.61, 3.14)), fill=255)
    usura = np.clip(.95 + nuvole(n, n, 40, 46, caso) * .8 + nuvole(n, n, 120, 140, caso) * .5, 0, 1)[..., None]
    s = maschera(n, n, strisce, .7) * usura * .86
    a = a * (1 - s) + np.array((206, 158, 42)) * s
    def zebra(d):                                                         # attorno alla griglia di scolo, giallo e nero
        x0, y0 = P(-1.4, 4.85)
        x1, y1 = P(1.4, 4.35)
        for k in range(-3, 28):
            q = x0 + k * 18
            d.polygon([(q, y1), (q + 9, y1), (q + 9 + (y1 - y0), y0), (q + (y1 - y0), y0)], fill=255)
        for r in ((0, 0, x0, n), (x1, 0, n, n)):
            d.rectangle(r, fill=0)
    s = maschera(n, n, zebra, .6) * usura * .8
    a = a * (1 - s) + np.array((206, 158, 42)) * s
    # le gommate dalla serranda al ponte, e qualcuna storta
    def gommate(d):
        for x0, x1, w in ((-.78, -.74, .2), (.78, .74, .2), (-.95, -.7, .17), (.62, .82, .17), (-.6, -.8, .15), (.95, .78, .15)):
            d.line([P(x0 + (x1 - x0) * t, -6.8 + 8.4 * t) for t in (0, .3, .6, 1)], fill=105, width=int(w * px))
        for c, r, t0 in (((3.9, -5.6), 3.4, 2.2), ((-3.9, -5.4), 3.5, .55)):
            p = [P(c[0] + r * math.cos(t0 + k * .05), c[1] + r * math.sin(t0 + k * .05)) for k in range(12)]
            d.line(p, fill=90, width=int(.17 * px))
    battistrada = .75 + .25 * ((yy // 3) % 2)[..., None]
    a *= 1 - maschera(n, n, gommate, 2.5) * battistrada * .62
    # olio: aloni vecchi e larghi, poi macchie fresche e lucide
    def aloni(d):
        for x, y, r in ((.1, 1.2, 1.1), (-.3, -1.2, .8), (-3.6, 1.6, .9), (-2.6, 4.9, .8), (3.4, 4.9, .9), (-3.9, -2.2, .7), (3.6, -3.9, .6), (.4, 3.9, .7), (4.1, .2, .7)):
            chiazza(d, *P(x, y), r * px, caso, 150)
    a *= 1 - maschera(n, n, aloni, 14) * .55
    def fresche(d):
        for x, y, r in ((.18, 1.35, .42), (-.45, -.9, .22), (.75, 2.4, .15), (-3.3, .7, .25), (3.5, 4.7, .3), (-2.5, 4.8, .18), (2.95, -3.3, .15), (.1, .3, .12), (-4.1, 3.4, .2)):
            chiazza(d, *P(x, y), r * px, caso)
    f = maschera(n, n, fresche, 1.0) * .88
    lucido = np.clip(nuvole(n, n, 22, 26, caso), 0, 1)[..., None] * np.array((26, 30, 40))
    a = a * (1 - f) + (np.array((36, 32, 30)) + lucido) * f
    def segatura(d):
        for _ in range(900):
            x, y = P(2.9 + caso.normal() * .28, -3.2 + caso.normal() * .2)
            d.point((x, y), fill=255)
            d.point((x + 1, y), fill=200)
    s = maschera(n, n, segatura) * .7
    a = a * (1 - s) + np.array((196, 158, 104)) * s
    bordo = np.minimum(np.minimum(xx, n - xx) / px, np.minimum(yy, n - yy) / py)[..., None]      # lo sporco contro i muri
    a *= 1 - .38 * np.clip(1 - (bordo - .3) / .6, 0, 1)
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "off_terra", (n, n), 96)


def parete():
    """Una parete alta 4,4 m, lunga 8,8 m, poi si ripete: smalto verde in basso, filo scuro, intonaco ingiallito coi tufi che spuntano dove è caduto."""
    w, h, caso = 1024, 512, np.random.default_rng(11)
    m = h / 4.4
    v = ((h - np.arange(h)) / m)[:, None]
    g = nuvole(w, h, 6, 3, caso) * .5 + nuvole(w, h, 22, 11, caso) * .3 + nuvole(w, h, 90, 45, caso) * .2
    a = np.where((v < 1.35)[..., None], np.array((58, 92, 80), float), np.array((206, 188, 150), float)) * (1 + .17 * g[..., None])
    # i tufi sotto l'intonaco caduto
    tufi = np.array((190, 152, 100), float) * (1 + .1 * nuvole(w, h, 50, 30, caso)[..., None])
    yy, xx = np.mgrid[0:h, 0:w]
    riga = (yy // 29)
    fuga = ((yy % 29) < 2) | (((xx + (riga % 2) * 32) % 64) < 2)
    tono = caso.normal(1, .07, (40, 40))[riga % 40, ((xx + (riga % 2) * 32) // 64) % 16]
    tufi *= tono[..., None]
    tufi[fuga] = (120, 100, 74)
    def buchi(d):
        for x, y, r in ((130, 300, 46), (640, 120, 34), (676, 150, 26), (880, 338, 30), (400, 60, 24)):
            for ox in (-w, 0, w):
                caso2 = np.random.default_rng(int(x))
                chiazza(d, x + ox, y, r, caso2)
    b = maschera(w, h, buchi, .8)
    orlo = maschera(w, h, buchi, 3)
    a = a * (1 - np.clip(orlo - b, 0, 1) * .4)
    a = a * (1 - b) + tufi * b
    filo = (v >= 1.35) & (v < 1.41)
    a[np.broadcast_to(filo, (h, w))] = (38, 42, 40)
    def scrosta(d):
        for _ in range(70):
            x, y, r = caso.random() * w, h - caso.random() ** 2 * 1.25 * m, 1 + caso.random() * 4
            d.ellipse((x - r, y - r, x + r * 1.5, y + r), fill=255)
    s = maschera(w, h, scrosta, .5) * (v < 1.35)[..., None]
    a = a * (1 - s) + np.array((176, 166, 140)) * s
    def colature(d):
        for _ in range(34):
            x, y, l = caso.random() * w, caso.random() * h * .5, 20 + caso.random() * 130
            d.line((x, y, x + caso.normal() * 2, y + l), fill=int(60 + caso.random() * 90), width=int(1 + caso.random() * 5))
    a *= 1 - maschera(w, h, colature, 2.2) * .3
    def crepe(d):
        for _ in range(6):
            x, y, b0 = 40 + caso.random() * (w - 200), caso.random() * h * .55, caso.random() * 2 - 1
            p = [(x, y)]
            for _ in range(12):
                b0 += caso.normal() * .5
                x, y = x + 9 * math.cos(b0 + .8), y + 9 * math.sin(b0 + .8)
                p.append((x, y))
            d.line(p, fill=190, width=2)
    a *= 1 - maschera(w, h, crepe, .6) * .45
    a *= (1 - .42 * np.clip(1 - v / .45, 0, 1) - .16 * np.clip(1 - (v - 1.41) / 1.0, 0, 1) * (v >= 1.41) - .3 * np.clip((v - 3.5) / .9, 0, 1))[..., None]
    a += caso.normal(0, 3, (h, w, 1))
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "off_parete", (w, h), 255)


def lamiera():
    """La lamiera grecata del tetto (una ripetizione = 1 m: cinque onde), zincata, con la ruggine sulle viti."""
    n, caso = 512, np.random.default_rng(5)
    x = np.arange(n) / n * 5 % 1
    l = np.select([x < .36, x < .5, x < .86], [1.0, .62, .8], 1.18)
    a = np.array((150, 152, 150), float) * l[None, :, None] * (1 + .09 * nuvole(n, n, 9, 9, caso) + .06 * nuvole(n, n, 50, 20, caso))[..., None]
    r = np.clip(nuvole(n, n, 7, 12, caso) * 1.6 - .75, 0, 1)[..., None]
    a = a * (1 - r * .7) + np.array((138, 84, 50)) * r * .7
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "off_lamiera", (256, 256), 96)


# ------------------------------------------------------------------ il foglio dei cartelli

def cartelli():
    im = Image.new("RGB", (1024 * K, 512 * K), (120, 110, 96))
    d = ImageDraw.Draw(im)
    def riq(n, fondo):
        x, y, w, h = (v * K for v in CARTELLI[n])
        d.rectangle((x, y, x + w - 1, y + h - 1), fill=fondo)
        return x, y, w, h
    BIANCO, NERO, ROSSO, GIALLO, BLU = (240, 234, 218), (30, 28, 28), (190, 36, 32), (240, 186, 44), (30, 66, 120)
    x, y, w, h = riq("tariffe", (34, 54, 46))                                # la lavagna coi prezzi
    d.rectangle((x + 4, y + 4, x + w - 5, y + h - 5), outline=(150, 110, 70), width=8)
    scritta(d, "TARIFFE", x + w * .5, y + h * .1, w * .6, h * .09, GIALLO)
    for k, (a, b) in enumerate((("olio e filtro", "40"), ("freni", "60"), ("gomme, l'una", "15"), ("frizione", "250"), ("carrozzeria", "si vede"), ("solo guardare", "gratis"), ("guardare e\nparlare", "20"))):
        yy = y + h * (.22 + k * .105)
        d.text((x + w * .09, yy), a, font=carattere("CaveatBrush", h * (.062 if "\n" not in a else .055)), fill=BIANCO, anchor="lm" if "\n" not in a else None, spacing=0) if "\n" not in a else \
            d.multiline_text((x + w * .09, yy - h * .03), a, font=carattere("CaveatBrush", h * .058), fill=BIANCO, spacing=-6)
        d.text((x + w * .92, yy), b if b[0].isalpha() else "€ " + b, font=carattere("CaveatBrush", h * .066), fill=GIALLO, anchor="rm")
    x, y, w, h = riq("gomme", GIALLO)
    cx, cy, r = x + w * .5, y + h * .5, w * .4
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=NERO)
    for k in range(40):
        a = k * math.tau / 40
        d.line((cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a), cx + r * math.cos(a + .05), cy + r * math.sin(a + .05)), fill=(80, 76, 70), width=6)
    d.ellipse((cx - r * .62, cy - r * .62, cx + r * .62, cy + r * .62), fill=(196, 198, 202))
    for k in range(5):
        a = k * math.tau / 5 - .3
        d.polygon([(cx + r * .2 * math.cos(a - .5), cy + r * .2 * math.sin(a - .5)), (cx + r * .56 * math.cos(a - .25), cy + r * .56 * math.sin(a - .25)), (cx + r * .56 * math.cos(a + .25), cy + r * .56 * math.sin(a + .25)),
                   (cx + r * .2 * math.cos(a + .5), cy + r * .2 * math.sin(a + .5))], fill=(110, 112, 118))
    scritta(d, "GOMME TARALLO", x + w * .5, y + h * .11, w * .9, h * .12, ROSSO, "AlfaSlabOne")
    scritta(d, "Tonde. Nere.\nChe altro vuoi?", x + w * .5, y + h * .88, w * .84, h * .15, NERO, "Oswald")
    x, y, w, h = riq("olio", (164, 30, 30))
    d.polygon([(x, y + h), (x + w, y + h * .45), (x + w, y + h)], fill=(120, 18, 22))
    d.rounded_rectangle((x + w * .28, y + h * .3, x + w * .72, y + h * .78), 16, fill=GIALLO)          # la latta, con la goccia
    d.rectangle((x + w * .55, y + h * .25, x + w * .66, y + h * .31), fill=NERO)
    d.rectangle((x + w * .28, y + h * .42, x + w * .72, y + h * .66), fill=BIANCO)
    d.polygon([(x + w * .5, y + h * .44), (x + w * .42, y + h * .56), (x + w * .58, y + h * .56)], fill=NERO)
    d.ellipse((x + w * .415, y + h * .51, x + w * .585, y + h * .64), fill=NERO)
    scritta(d, "Olio Nunzio", x + w * .5, y + h * .13, w * .88, h * .17, BIANCO, "Lobster-Regular")
    scritta(d, "extravergine per motori", x + w * .5, y + h * .89, w * .86, h * .08, GIALLO)
    x, y, w, h = riq("rally", (232, 150, 60))
    for k in range(7):
        d.rectangle((x, y + h * (.25 + k * .05), x + w, y + h * (.275 + k * .05)), fill=(214, 92, 44))
    d.ellipse((x + w * .3, y + h * .2, x + w * .7, y + h * .2 + w * .4), fill=(250, 222, 130))
    d.rectangle((x, y + h * .62, x + w, y + h), fill=(120, 62, 40))
    for k in range(4):
        d.ellipse((x + w * (.02 + k * .06), y + h * (.56 + (k % 2) * .03), x + w * (.26 + k * .06), y + h * .72), fill=(214, 170, 120))
    d.polygon([(x + w * .26, y + h * .66), (x + w * .28, y + h * .58), (x + w * .42, y + h * .56), (x + w * .5, y + h * .49), (x + w * .7, y + h * .49), (x + w * .78, y + h * .56), (x + w * .9, y + h * .58), (x + w * .92, y + h * .66)], fill=BLU)
    d.polygon([(x + w * .47, y + h * .555), (x + w * .53, y + h * .505), (x + w * .67, y + h * .505), (x + w * .73, y + h * .555)], fill=(190, 214, 224))
    for q in (.38, .8):
        d.ellipse((x + w * q - 22, y + h * .66 - 24, x + w * q + 22, y + h * .66 + 20), fill=NERO)
        d.ellipse((x + w * q - 9, y + h * .66 - 11, x + w * q + 9, y + h * .66 + 7), fill=BIANCO)
    scritta(d, "RALLY", x + w * .5, y + h * .1, w * .86, h * .15, NERO, "RacingSansOne")
    scritta(d, "DEGLI ULIVI 1987", x + w * .5, y + h * .8, w * .86, h * .09, BIANCO, "RacingSansOne")
    scritta(d, "Galatina  ·  Maglie  ·  e ritorno, se parte", x + w * .5, y + h * .91, w * .88, h * .05, GIALLO)
    x, y, w, h = riq("credito", BIANCO)
    d.rectangle((x + 6, y + 6, x + w - 7, y + h - 7), outline=ROSSO, width=6)
    scritta(d, "OGGI NON SI FA CREDITO", x + w * .5, y + h * .3, w * .86, h * .2, NERO)
    scritta(d, "domani nemmeno", x + w * .5, y + h * .66, w * .8, h * .3, ROSSO, "CaveatBrush")
    x, y, w, h = riq("fumo", BIANCO)
    d.rectangle((x + w * .22, y + h * .46, x + w * .64, y + h * .56), fill=NERO)
    d.ellipse((x + w * .08, y + h * .08, x + w * .92, y + h * .92), outline=ROSSO, width=int(w * .1))
    d.line((x + w * .21, y + h * .21, x + w * .79, y + h * .79), fill=ROSSO, width=int(w * .1))
    x, y, w, h = riq("testa", GIALLO)
    d.polygon([(x + w * .5, y + h * .08), (x + w * .92, y + h * .7), (x + w * .08, y + h * .7)], fill=NERO)
    d.polygon([(x + w * .5, y + h * .2), (x + w * .8, y + h * .64), (x + w * .2, y + h * .64)], fill=GIALLO)
    scritta(d, "!", x + w * .5, y + h * .46, w * .2, h * .28, NERO, "ArchivoBlack")
    scritta(d, "OCCHIO ALLA TESTA", x + w * .5, y + h * .85, w * .86, h * .14, NERO)
    x, y, w, h = riq("dipinta", (222, 210, 180))                              # la scritta fatta a mano sul muro
    t = Image.new("RGB", (w, h), (222, 210, 180))
    ImageDraw.Draw(t).rectangle((8, 8, w - 9, h - 9), outline=(150, 44, 34), width=8)
    scritta(ImageDraw.Draw(t), "GOMME  ·  FRENI  ·  MARMITTE", w * .5, h * .5, w * .9, h * .6, (150, 44, 34), "Staatliches")
    caso = np.random.default_rng(3)
    a, fondo = np.asarray(t, float), np.array((214, 196, 158), float)
    c = np.clip(.72 + nuvole(w, h, 60, 12, caso) * .5 + nuvole(w, h, 200, 40, caso) * .4, 0, 1)[..., None]
    a = (a * c + fondo * (1 - c)) * (1 + .05 * nuvole(w, h, 30, 6, caso))[..., None]
    im.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (x, y))
    for n, t, c in (("filtri", "FILTRI", ROSSO), ("freni", "FRENI", BLU), ("cinghie", "CINGHIE", (40, 110, 66)), ("lampadine", "LAMPADINE", NERO)):
        x, y, w, h = riq(n, (190, 148, 98))
        d.rectangle((x + w * .06, y + h * .22, x + w * .94, y + h * .78), fill=BIANCO)
        d.rectangle((x + w * .06, y + h * .22, x + w * .94, y + h * .32), fill=c)
        scritta(d, t, x + w * .5, y + h * .56, w * .78, h * .3, c, "Staatliches")
    x, y, w, h = riq("batteria", (40, 42, 48))
    d.rectangle((x, y + h * .3, x + w, y + h * .8), fill=GIALLO)
    scritta(d, "TRONU 12V", x + w * .5, y + h * .55, w * .86, h * .36, NERO, "RacingSansOne")
    x, y, w, h = riq("latta", (164, 30, 30))
    d.rectangle((x, y + h * .32, x + w, y + h * .74), fill=BIANCO)
    scritta(d, "Olio Nunzio", x + w * .5, y + h * .17, w * .86, h * .24, GIALLO, "Lobster-Regular")
    scritta(d, "15W-40", x + w * .5, y + h * .53, w * .7, h * .3, NERO)
    x, y, w, h = riq("barattolo", (52, 70, 92))                              # la fascia che gira attorno ai barattoli di vernice
    for k, (c, t) in enumerate(((ROSSO, "ROSSO"), (BLU, "BLU"), ((240, 236, 226), "BIANCO"), (GIALLO, "GIALLO"))):
        d.rectangle((x + w * k / 4, y, x + w * (k + 1) / 4, y + h), fill=(206, 204, 198))
        d.rectangle((x + w * k / 4, y + h * .2, x + w * (k + 1) / 4, y + h * .8), fill=c)
        scritta(d, t, x + w * (k + .5) / 4, y + h * .5, w * .2, h * .26, NERO if k > 1 else BIANCO)
    for n, t in (("targa1", "LE 418372"), ("targa2", "LE 207715"), ("targa3", "BR 130964")):
        x, y, w, h = riq(n, (24, 24, 28) if n != "targa2" else (226, 222, 210))
        scritta(d, t, x + w * .5, y + h * .5, w * .86, h * .66, (240, 236, 222) if n != "targa2" else NERO, "Overpass")
    x, y, w, h = riq("diploma", (238, 226, 196))
    d.rectangle((x + 8, y + 8, x + w - 9, y + h - 9), outline=(150, 110, 60), width=5)
    scritta(d, "Diploma", x + w * .5, y + h * .24, w * .5, h * .2, (90, 50, 30), "GreatVibes")
    scritta(d, "di meccanico quasi laureato", x + w * .5, y + h * .44, w * .74, h * .1, (70, 60, 50))
    for k in range(3):
        d.line((x + w * .2, y + h * (.58 + k * .09), x + w * .8, y + h * (.58 + k * .09)), fill=(150, 136, 110), width=3)
    d.ellipse((x + w * .74, y + h * .68, x + w * .88, y + h * .88), fill=ROSSO)
    x, y, w, h = riq("piano", NERO)
    t = Image.new("RGB", (w, h), NERO)                                        # su un foglio a parte, così le strisce non escono
    dt = ImageDraw.Draw(t)
    for k in range(-2, 24):
        dt.polygon([(k * 60, h), (k * 60 + 30, h), (k * 60 + 30 + h, 0), (k * 60 + h, 0)], fill=GIALLO)
    dt.rectangle((w * .1, h * .14, w * .9, h * .86), fill=NERO)
    scritta(dt, "USCIRE PIANO  ·  C'È LA SIGNORA", w * .5, h * .5, w * .74, h * .5, GIALLO)
    im.paste(t, (x, y))
    x, y, w, h = riq("orologio", BLU)
    d.ellipse((x + w * .04, y + h * .04, x + w * .96, y + h * .96), fill=(236, 232, 220))
    for k in range(12):
        a = k * math.tau / 12
        d.line((x + w * (.5 + .36 * math.cos(a)), y + h * (.5 + .36 * math.sin(a)), x + w * (.5 + .42 * math.cos(a)), y + h * (.5 + .42 * math.sin(a))), fill=NERO, width=7)
    scritta(d, "Tarallo", x + w * .5, y + h * .32, w * .4, h * .1, ROSSO)
    for a, l, s in ((-2.5, .22, 9), (-.5, .34, 6)):
        d.line((x + w * .5, y + h * .5, x + w * (.5 + l * math.cos(a)), y + h * (.5 + l * math.sin(a))), fill=NERO, width=s)
    x, y, w, h = riq("foto", (206, 190, 156))                                 # la foto della prima macchina
    d.rectangle((x + w * .05, y + h * .08, x + w * .95, y + h * .92), fill=(190, 176, 146))
    d.rectangle((x + w * .05, y + h * .6, x + w * .95, y + h * .92), fill=(146, 130, 102))
    d.polygon([(x + w * .2, y + h * .72), (x + w * .22, y + h * .55), (x + w * .36, y + h * .52), (x + w * .44, y + h * .36), (x + w * .66, y + h * .36), (x + w * .74, y + h * .53), (x + w * .82, y + h * .58), (x + w * .82, y + h * .72)], fill=(110, 94, 74))
    d.polygon([(x + w * .41, y + h * .52), (x + w * .47, y + h * .4), (x + w * .64, y + h * .4), (x + w * .69, y + h * .52)], fill=(204, 196, 172))
    for q in (.32, .7):
        d.ellipse((x + w * q - 15, y + h * .72 - 15, x + w * q + 15, y + h * .72 + 15), fill=(60, 50, 40))
    d.rounded_rectangle((x + w * .84, y + h * .34, x + w * .91, y + h * .84), 8, fill=(84, 72, 58))
    d.ellipse((x + w * .85, y + h * .22, x + w * .9, y + h * .33), fill=(170, 146, 116))
    salva(im, "off_cartelli", (1024, 512), 255)


if __name__ == "__main__":
    for f in (pavimento, parete, lamiera, cartelli):
        f()
