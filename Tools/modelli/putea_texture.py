#!/usr/bin/env python3
"""
I disegni dell'alimentari di Nardò (Tools/modelli/putea.py): etichette, cartelli, e il foglio dei cibi (legumi, pasta, croste, tagli di salume).
Marche inventate. Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/putea_texture.py     scrive Assets/Salento/Resources/Salento/Textures/props/put_*.png
"""
import math
import os
import random

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:                       # dentro Blender servono solo POSTI e CIBI
    pass

QUI = os.path.dirname(os.path.abspath(__file__))
USCITA = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento", "Textures", "props")
LARGO, ALTO, S = 1024, 512, 4

# x, y, larghezza, altezza nel foglio delle etichette: lo legge anche putea.py
POSTI = {f"vaso{i}": (i % 4 * 256, i // 4 * 64, 256, 64) for i in range(8)}                 # fasce dei barattoli di vetro: il contenuto e l'etichetta
POSTI.update({f"latta{i}": (i * 256, 128, 256, 96) for i in range(4)})
POSTI.update({f"vino{i}": (i * 128, 224, 128, 64) for i in range(4)})
POSTI.update({f"pacco{i}": (512 + i * 80, 224, 80, 112) for i in range(6)})
POSTI.update(lavagna=(0, 288, 176, 224), credito=(176, 288, 208, 112), olio=(384, 288, 128, 112), premio=(176, 400, 80, 112), quadrante=(256, 400, 112, 112), uscita=(368, 400, 144, 54),
             aperto=(368, 454, 144, 58), insegna=(512, 336, 480, 64))
POSTI.update({f"prezzo{i}": (512 + i % 6 * 80, 400 + i // 6 * 56, 80, 56) for i in range(12)})

# dodici quadrati da 128 px: quattro per riga
CIBI = ("ceci", "fave", "lenticchie", "fagioli", "orecchiette", "sagne", "ditali", "taralli", "mortadella", "salame", "prosciutto", "cacio", "crosta", "cotenna", "budello", "pane")


def car(nome, px):
    return ImageFont.truetype(os.path.join(QUI, "..", "caratteri", nome), max(1, int(px * S)))


def scrivi(d, x, y, testo, nome, px, colore, largo=None):
    """Centrato in (x, y); si stringe finché sta in largo."""
    f = car(nome, px)
    while largo and d.textlength(testo, f) > largo * S:
        px -= 0.5
        f = car(nome, px)
    d.text((x * S, y * S), testo, font=f, fill=colore, anchor="mm")


VASI = (("LAMPASCIONI", (150, 84, 104), (196, 138, 150)), ("POMODORI SECCHI", (140, 34, 22), (186, 62, 38)), ("CARCIOFINI", (122, 132, 62), (164, 170, 96)), ("MELANZANE", (110, 78, 48), (170, 136, 90)),
        ("RICOTTA FORTE", (222, 196, 150), (238, 220, 184)), ("PEPERONI", (196, 60, 24), (232, 142, 34)), ("OLIVE CELLINE", (52, 36, 46), (88, 62, 76)), ("COTOGNATA", (172, 84, 24), (206, 122, 46)))
LATTE = (("PELATI", "di Nardò", (184, 34, 28), (250, 240, 214)), ("TONNO", "in olio d'oliva", (28, 74, 138), (250, 222, 110)), ("CECI", "lessati", (222, 184, 96), (78, 44, 24)), ("ALICI", "sotto sale", (226, 222, 206), (26, 62, 104)))
VINI = (("Negroamaro", (238, 226, 198), (92, 22, 30)), ("Primitivo", (38, 30, 32), (214, 176, 96)), ("Rosato", (250, 236, 230), (200, 74, 84)), ("Malvasia", (244, 236, 200), (110, 112, 42)))
PACCHI = (("ORECCHIETTE", "di grano arso", (52, 78, 120)), ("SAGNE", "ncannulate", (150, 44, 36)), ("FRISE", "d'orzo", (170, 116, 52)), ("TARALLI", "al finocchio", (76, 108, 60)), ("FARINA", "di grano duro", (214, 196, 150)), ("CAFFÈ", "macinato", (66, 38, 26)))
PREZZI = ("CECI\n€ 3 /kg", "FAVE\n€ 2,80 /kg", "LENTICCHIE\n€ 4 /kg", "FAGIOLI\n€ 3,50 /kg", "PECORINO\n€ 16 /kg", "CACIOCAVALLO\n€ 14 /kg", "MORTADELLA\n€ 12 /kg", "CAPOCOLLO\n€ 24 /kg", "OLIVE\n€ 7 /kg", "POMODORI\n€ 2 /kg", "LIMONI\n€ 1,80 /kg",
          "PANE\n€ 3 /kg")


def etichette():
    im = Image.new("RGB", (LARGO * S, ALTO * S), (200, 190, 170))
    c = random.Random(8)

    def pezzo(nome, fondo):
        _, _, w, h = POSTI[nome]
        p = Image.new("RGB", (w * S, h * S), fondo)
        return p, ImageDraw.Draw(p), w, h

    def metti(nome, p):
        im.paste(p, (POSTI[nome][0] * S, POSTI[nome][1] * S))

    def r(d, a, **k):
        d.rectangle([v * S for v in a], **k)

    for i, (nome, scuro, chiaro) in enumerate(VASI):                     # quello che si vede dal vetro, con l'etichetta bianca davanti e dietro
        p, d, w, h = pezzo(f"vaso{i}", scuro)
        for k in range(150):
            x, y, a = c.uniform(0, w), c.uniform(0, h), c.uniform(4, 9)
            t = c.uniform(0, 1)
            q = tuple(int(scuro[j] + (chiaro[j] - scuro[j]) * t) for j in range(3))
            b = a * c.uniform(0.5, 0.9)
            for ox in (-w, 0, w):
                d.ellipse([(x + ox - a) * S, (y - b) * S, (x + ox + a) * S, (y + b) * S], fill=q, outline=tuple(int(v * 0.7) for v in q), width=S // 2)
        for cx in (64, 192):
            r(d, (cx - 42, 15, cx + 42, 53), fill=(246, 240, 222))
            r(d, (cx - 40, 17, cx + 40, 51), outline=(150, 112, 60), width=S // 2)
            scrivi(d, cx, 29, nome, "Oswald.ttf", 13, (64, 40, 28), 74)
            scrivi(d, cx, 43, "fatti in casa", "CaveatBrush.ttf", 10, (150, 44, 36), 70)
        metti(f"vaso{i}", p)
    for i, (nome, sotto, fondo, scuro) in enumerate(LATTE):
        p, d, w, h = pezzo(f"latta{i}", fondo)
        r(d, (0, 7, w, 10), fill=scuro); r(d, (0, h - 11, w, h - 8), fill=scuro)
        for cx in (64, 192):
            scrivi(d, cx, 40, nome, "GravitasOne.ttf", 25, scuro, 108)
            scrivi(d, cx, 66, sotto, "Lobster-Regular.ttf", 15, scuro, 104)
        metti(f"latta{i}", p)
    for i, (nome, fondo, scuro) in enumerate(VINI):
        p, d, w, h = pezzo(f"vino{i}", fondo)
        for cx in (32, 96):
            r(d, (cx - 29, 4, cx + 29, h - 4), outline=scuro, width=S // 2)
            d.ellipse([(cx - 7) * S, 9 * S, (cx + 7) * S, 23 * S], outline=scuro, width=S)
            scrivi(d, cx, 16, "N", "PlayfairDisplay-Bold.ttf", 9, scuro)
            scrivi(d, cx, 36, nome, "Playball-Regular.ttf", 14, scuro, 52)
            scrivi(d, cx, 51, "SALENTO", "Marcellus.ttf", 7, scuro, 50)
        metti(f"vino{i}", p)
    for i, (nome, sotto, tinta) in enumerate(PACCHI):
        p, d, w, h = pezzo(f"pacco{i}", (232, 222, 196) if i != 4 else (244, 238, 222))
        scuro = (60, 40, 26) if sum(tinta) > 430 else tinta
        r(d, (0, 0, w, 20), fill=tinta); r(d, (0, h - 9, w, h), fill=tinta)
        scrivi(d, w / 2, 11, "IL RIPIANO", "BerkshireSwash.ttf", 10, (250, 242, 220) if sum(tinta) < 430 else (70, 44, 28), 64)
        scrivi(d, w / 2, 38, nome, "Oswald.ttf", 17, scuro, 72)
        scrivi(d, w / 2, 54, sotto, "CaveatBrush.ttf", 11, (110, 70, 44), 70)
        d.ellipse([18 * S, 64 * S, (w - 18) * S, 98 * S], fill=(214, 176, 104), outline=scuro, width=S)
        for k in range(26):
            a, q = c.uniform(0, math.tau), math.sqrt(c.random())
            x, y = w / 2 + 18 * q * math.cos(a), 81 + 13 * q * math.sin(a)
            d.ellipse([(x - 4) * S, (y - 3) * S, (x + 4) * S, (y + 3) * S], fill=(236, 204, 138), outline=(160, 116, 56), width=S // 2)
        metti(f"pacco{i}", p)
    p, d, w, h = pezzo("lavagna", (42, 48, 46))
    gesso, giallo = (236, 234, 224), (244, 214, 120)
    scrivi(d, w / 2, 24, "PANINI", "AmaticSC.ttf", 36, giallo, 150)
    for k, (a, b) in enumerate((("cu la mortadella", "3"), ("cu lu capicoddhru", "4"), ("casu e pummidori", "3"), ("cu li marangiane", "3"), ("cu tuttu", "5"))):
        y = 62 + k * 28
        d.text((14 * S, y * S), a, font=car("CaveatBrush.ttf", 17), fill=gesso, anchor="lm")
        d.text(((w - 14) * S, y * S), "€" + b, font=car("CaveatBrush.ttf", 17), fill=giallo, anchor="rm")
    scrivi(d, w / 2, 206, "la friseddhra te la sponzi sulu", "CaveatBrush.ttf", 12, (190, 196, 188), 156)
    metti("lavagna", p)
    p, d, w, h = pezzo("credito", (240, 232, 206))
    r(d, (4, 4, w - 5, h - 5), outline=(150, 44, 36), width=S * 2)
    scrivi(d, w / 2, 32, "LI SORDI NU SE MPRESTANU", "Oswald.ttf", 18, (120, 30, 26), 186)
    scrivi(d, w / 2, 58, "la mortadella mancu", "Lobster-Regular.ttf", 20, (64, 40, 28), 180)
    scrivi(d, w / 2, 86, "la Direzione", "CaveatBrush.ttf", 14, (110, 80, 60), 120)
    metti("credito", p)
    p, d, w, h = pezzo("olio", (196, 180, 74))
    r(d, (5, 5, w - 6, h - 6), outline=(60, 66, 26), width=S * 2)
    scrivi(d, w / 2, 30, "OLIU", "GravitasOne.ttf", 28, (52, 58, 22), 104)
    scrivi(d, w / 2, 56, "de la Cellina", "Lobster-Regular.ttf", 17, (52, 58, 22), 104)
    for s in (-1, 1):
        for k in range(4):
            x, y = w / 2 + s * (8 + k * 11), 84 - k * 3
            d.ellipse([(x - 6) * S, (y - 3 - k % 2 * 5) * S, (x + 6) * S, (y + 3 - k % 2 * 5) * S], fill=(74, 92, 40))
    metti("olio", p)
    p, d, w, h = pezzo("premio", (242, 234, 210))                        # il diploma
    r(d, (3, 3, w - 4, h - 4), outline=(176, 134, 62), width=S)
    scrivi(d, w / 2, 17, "1° PREMIO", "Oswald.ttf", 13, (120, 30, 26), 66)
    scrivi(d, w / 2, 33, "Sagra", "Parisienne.ttf", 16, (64, 44, 34), 66)
    scrivi(d, w / 2, 47, "della Friseddhra", "Parisienne.ttf", 12, (64, 44, 34), 68)
    scrivi(d, w / 2, 62, "1987", "PlayfairDisplay-Bold.ttf", 12, (64, 44, 34))
    for s in (-1, 1):
        d.polygon([((40 + s * 2) * S, 86 * S), ((40 + s * 12) * S, 106 * S), ((40 + s * 5) * S, 104 * S), (40 * S, 92 * S)], fill=(30, 62, 120))
    d.ellipse([29 * S, 71 * S, 51 * S, 93 * S], fill=(44, 84, 156), outline=(214, 176, 84), width=S * 2)
    scrivi(d, w / 2, 82, "1", "ArchivoBlack.ttf", 12, (250, 240, 214))
    metti("premio", p)
    p, d, w, h = pezzo("quadrante", (240, 236, 222))
    for k in range(40):
        a = math.radians(-90 + k * 9)
        q = 42 if k % 5 == 0 else 46
        d.line([((56 + q * math.cos(a)) * S, (56 + q * math.sin(a)) * S), ((56 + 51 * math.cos(a)) * S, (56 + 51 * math.sin(a)) * S)], fill=(40, 34, 32), width=S if k % 5 == 0 else S // 2)
        if k % 5 == 0:
            scrivi(d, 56 + 33 * math.cos(a), 56 + 33 * math.sin(a), str(k // 5), "ArchivoBlack.ttf", 11, (40, 34, 32))
    scrivi(d, 56, 72, "kg", "Lobster-Regular.ttf", 11, (150, 32, 26))
    metti("quadrante", p)
    for nome, fondo, scuro, testo in (("uscita", (18, 104, 58), (240, 246, 240), "USCITA"), ("aperto", (150, 44, 36), (250, 242, 220), "APERTO")):
        p, d, w, h = pezzo(nome, fondo)
        scrivi(d, w / 2, h / 2, testo, "ArchivoBlack.ttf", 25, scuro, w - 20)
        metti(nome, p)
    p, d, w, h = pezzo("insegna", (202, 160, 106))
    for k in range(60):                                                 # vena del rovere, come l'insegna di fuori
        y = c.uniform(0, h)
        d.line([(x * S, (y + 2 * math.sin(x / 60 + k)) * S) for x in range(0, w + 12, 12)], fill=(186, 144, 92) if k % 2 else (214, 174, 120), width=S // 2)
    scrivi(d, w / 2, 33, "Salumi  ·  Formaggi  ·  Conserve", "BerkshireSwash.ttf", 34, (70, 48, 44), w - 24)
    metti("insegna", p)
    for i, t in enumerate(PREZZI):
        p, d, w, h = pezzo(f"prezzo{i}", (40, 46, 44))
        r(d, (1, 1, w - 2, h - 2), outline=(196, 160, 104), width=S * 2)
        a, b = t.split("\n")
        scrivi(d, w / 2, 20, a, "CaveatBrush.ttf", 17, (244, 240, 228), 68)
        scrivi(d, w / 2, 39, b, "CaveatBrush.ttf", 15, (244, 214, 120), 68)
        metti(f"prezzo{i}", p)
    im.resize((LARGO, ALTO), Image.LANCZOS).save(os.path.join(USCITA, "put_etichette.png"), optimize=True)


def cibi():
    """Sedici quadrati da 128. I mucchi e le croste si ripetono senza giunture; i tagli di salume sono un tondo che riempie il quadrato."""
    n = 128
    tutto = Image.new("RGB", (n * 4, n * 4))
    c = random.Random(5)

    def misto(a, b, t):
        return tuple(int(a[j] + (b[j] - a[j]) * t) for j in range(3))

    def mucchio(fondo, a, b, quanti, disegna):
        im = Image.new("RGB", (n * S, n * S), fondo)
        d = ImageDraw.Draw(im)
        for k in range(quanti):
            x, y, g, t = c.uniform(0, n), c.uniform(0, n), c.uniform(0, math.tau), min(1, k / quanti * 0.75 + c.uniform(0, 0.25))
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    if -20 < x + ox < n + 20 and -20 < y + oy < n + 20:
                        disegna(d, x + ox, y + oy, g, misto(a, b, t))
        return im

    def ovale(lx, ly, riga=None):
        def f(d, x, y, g, t):
            def giro(k, q=0.0):
                return [((x + q + lx * k * math.cos(a) * math.cos(g) - ly * k * math.sin(a) * math.sin(g)) * S, (y + q + lx * k * math.cos(a) * math.sin(g) + ly * k * math.sin(a) * math.cos(g)) * S) for a in (i * math.tau / 14 for i in range(14))]
            d.polygon(giro(1.12, 0.9), fill=misto(t, (30, 16, 8), 0.62))
            d.polygon(giro(1.0), fill=t)
            d.polygon(giro(0.45, -ly * 0.25), fill=misto(t, (255, 250, 235), 0.28))
            if riga:
                d.line([((x - lx * 0.5 * math.cos(g)) * S, (y - lx * 0.5 * math.sin(g)) * S), ((x + lx * 0.5 * math.cos(g)) * S, (y + lx * 0.5 * math.sin(g)) * S)], fill=riga, width=S)
        return f

    def orecchietta(d, x, y, g, t):
        d.ellipse([(x - 6.6) * S, (y - 5.6) * S, (x + 8) * S, (y + 7.4) * S], fill=misto(t, (60, 34, 14), 0.6))
        d.ellipse([(x - 7) * S, (y - 6) * S, (x + 7) * S, (y + 6) * S], fill=t)
        q = (math.cos(g), math.sin(g))
        d.ellipse([(x - 4.4 + q[0]) * S, (y - 3.6 + q[1]) * S, (x + 4.4 + q[0]) * S, (y + 3.6 + q[1]) * S], fill=misto(t, (120, 78, 34), 0.42))
        d.ellipse([(x - 2.4 + q[0] * 2) * S, (y - 1.8 + q[1] * 2) * S, (x + 2.4 + q[0] * 2) * S, (y + 1.8 + q[1] * 2) * S], fill=misto(t, (150, 100, 50), 0.3))

    def sagna(d, x, y, g, t):
        pt = [(x + k * 3.2 * math.cos(g) - 2.6 * math.sin(k * 1.1) * math.sin(g), y + k * 3.2 * math.sin(g) + 2.6 * math.sin(k * 1.1) * math.cos(g)) for k in range(-7, 8)]
        d.line([((a + 1) * S, (b + 1.3) * S) for a, b in pt], fill=misto(t, (60, 34, 14), 0.6), width=int(5.4 * S), joint="curve")
        d.line([(a * S, b * S) for a, b in pt], fill=t, width=int(4.4 * S), joint="curve")
        for a, b in pt[1::3]:
            d.ellipse([(a - 1.4) * S, (b - 1.4) * S, (a + 1.4) * S, (b + 1.4) * S], fill=misto(t, (120, 78, 34), 0.45))

    def ditale(d, x, y, g, t):
        a, b = math.cos(g) * 4, math.sin(g) * 4
        d.line([((x - a + 1) * S, (y - b + 1.3) * S), ((x + a + 1) * S, (y + b + 1.3) * S)], fill=misto(t, (60, 34, 14), 0.6), width=int(8 * S))
        d.line([((x - a) * S, (y - b) * S), ((x + a) * S, (y + b) * S)], fill=t, width=int(7 * S))
        d.ellipse([(x + a - 3.3) * S, (y + b - 3.3) * S, (x + a + 3.3) * S, (y + b + 3.3) * S], fill=misto(t, (70, 40, 16), 0.65), outline=misto(t, (255, 255, 255), 0.2), width=S // 2)

    def tarallo(d, x, y, g, t):
        d.ellipse([(x - 9) * S, (y - 7) * S, (x + 11) * S, (y + 10) * S], outline=misto(t, (50, 26, 10), 0.6), width=int(5.5 * S))
        d.ellipse([(x - 10) * S, (y - 8.5) * S, (x + 10) * S, (y + 8.5) * S], outline=t, width=int(5.2 * S))
        d.ellipse([(x - 8) * S, (y - 6.5) * S, (x + 8) * S, (y + 6.5) * S], outline=misto(t, (255, 240, 200), 0.35), width=int(1.3 * S))

    def nuvole(base, altra, forza, macchie, grana=5):
        """Una superficie mossa: macchie larghe sfumate e una grana fine, senza giunture."""
        im = Image.new("RGB", (n * S, n * S), base)
        d = ImageDraw.Draw(im)
        for _ in range(macchie):
            x, y, g = c.uniform(0, n), c.uniform(0, n), c.uniform(5, 18)
            t = misto(base, altra, c.uniform(0, forza))
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    d.ellipse([(x + ox - g) * S, (y + oy - g * 0.7) * S, (x + ox + g) * S, (y + oy + g * 0.7) * S], fill=t)
        largo = Image.new("RGB", (n * S * 2, n * S * 2))
        for a in (0, 1):
            for b in (0, 1):
                largo.paste(im, (a * n * S, b * n * S))
        im = largo.filter(ImageFilter.GaussianBlur(grana * S)).crop((n * S // 2, n * S // 2, n * S * 3 // 2, n * S * 3 // 2))
        d = ImageDraw.Draw(im)
        for _ in range(700):
            x, y = c.uniform(0, n), c.uniform(0, n)
            d.point((x * S, y * S), fill=altra)
        return im

    def tondo(fondo, bordo, dentro):
        im = Image.new("RGB", (n * S, n * S), bordo)
        d = ImageDraw.Draw(im)
        d.ellipse([3 * S, 3 * S, (n - 3) * S, (n - 3) * S], fill=fondo)
        dentro(d)
        return im

    def fette(quanti, misura, colore, raggio=57):
        def f(d):
            for _ in range(quanti):
                a, q, g = c.uniform(0, math.tau), raggio * math.sqrt(c.random()), c.uniform(*misura)
                x, y = 64 + q * math.cos(a), 64 + q * math.sin(a)
                p = [((x + g * c.uniform(0.7, 1.2) * math.cos(b)) * S, (y + g * c.uniform(0.6, 1.1) * math.sin(b)) * S) for b in (k * math.tau / 7 for k in range(7))]
                d.polygon(p, fill=misto(colore, (255, 255, 255), c.uniform(0, 0.25)))
        return f

    def prosciutto(d):                                                  # il taglio del crudo: magro scuro, righe di grasso
        for q, t in ((60, (238, 214, 190)), (51, (150, 42, 40)), (38, (172, 58, 50))):
            d.ellipse([(64 - q) * S, (64 - q) * S, (64 + q) * S, (64 + q) * S], fill=t)
        for k in range(7):
            a = k * 0.9
            d.line([((64 + 44 * math.cos(a + s * 0.3) * (1 - s * 0.16)) * S, (64 + 44 * math.sin(a + s * 0.3) * (1 - s * 0.16)) * S) for s in range(5)], fill=(226, 180, 158), width=int(2.4 * S))
        d.ellipse([54 * S, 70 * S, 72 * S, 86 * S], fill=(236, 226, 206), outline=(180, 150, 120), width=S)

    pezzi = {
        "ceci": mucchio((96, 62, 28), (196, 148, 80), (240, 206, 140), 620, ovale(4.6, 4.2)), "fave": mucchio((70, 46, 24), (150, 112, 62), (206, 172, 112), 330, ovale(8.0, 5.6, (88, 58, 32))),
        "lenticchie": mucchio((62, 42, 22), (112, 84, 44), (168, 138, 82), 1300, ovale(3.1, 2.7)), "fagioli": mucchio((84, 40, 30), (204, 172, 146), (240, 222, 200), 460, ovale(6.6, 3.9, (150, 62, 50))),
        "orecchiette": mucchio((126, 88, 42), (214, 174, 104), (246, 220, 160), 330, orecchietta), "sagne": mucchio((130, 92, 46), (212, 170, 100), (246, 218, 156), 130, sagna),
        "ditali": mucchio((126, 88, 42), (216, 172, 92), (250, 218, 140), 420, ditale), "taralli": mucchio((104, 62, 26), (190, 128, 62), (232, 180, 104), 170, tarallo),
        "mortadella": tondo((232, 158, 150), (176, 70, 62), fette(36, (2.4, 5.4), (248, 226, 214))), "salame": tondo((150, 40, 36), (214, 196, 170), fette(190, (1.0, 2.6), (238, 210, 190))),
        "prosciutto": tondo((238, 214, 190), (150, 104, 62), prosciutto), "cacio": nuvole((238, 216, 158), (252, 240, 204), 1, 60),
        "crosta": nuvole((196, 146, 74), (128, 82, 36), 0.9, 90, 3), "cotenna": nuvole((182, 124, 74), (110, 62, 34), 0.9, 80, 4), "budello": nuvole((156, 84, 66), (224, 206, 186), 0.9, 110, 2),
        "pane": nuvole((178, 112, 52), (232, 198, 142), 0.9, 70, 3)}
    for i, nome in enumerate(CIBI):
        tutto.paste(pezzi[nome].resize((n, n), Image.LANCZOS), (i % 4 * n, i // 4 * n))
    for nome in CIBI[:8] + CIBI[11:]:                                   # quelli che si ripetono stanno anche da soli: nel foglio non si possono ripetere
        pezzi[nome].resize((n, n), Image.LANCZOS).save(os.path.join(USCITA, f"put_{nome}.png"), optimize=True)
    tagli = Image.new("RGB", (n * 4, n))
    for i, nome in enumerate(("mortadella", "salame", "prosciutto", "cacio")):
        tagli.paste(pezzi[nome].resize((n, n), Image.LANCZOS), (i * n, 0))
    tagli.save(os.path.join(USCITA, "put_tagli.png"), optimize=True)
    return tutto


def pavimento():
    """Graniglia a scacchi, crema e verde salvia, con le fughe."""
    n, c = 128, random.Random(2)
    im = Image.new("RGB", (n * S, n * S))
    d = ImageDraw.Draw(im)
    for i in range(2):
        for j in range(2):
            base = (222, 212, 188) if (i + j) % 2 else (92, 116, 104)
            d.rectangle([i * 64 * S, j * 64 * S, (i + 1) * 64 * S, (j + 1) * 64 * S], fill=base)
            for _ in range(420):
                x, y, g, t = c.uniform(i * 64 + 2, i * 64 + 62), c.uniform(j * 64 + 2, j * 64 + 62), c.uniform(0.4, 1.3), c.choice((-36, -20, 18, 30))
                d.ellipse([(x - g) * S, (y - g) * S, (x + g) * S, (y + g) * S], fill=tuple(max(0, min(255, v + t)) for v in base))
            d.rectangle([i * 64 * S, j * 64 * S, (i + 1) * 64 * S, (j + 1) * 64 * S], outline=(120, 112, 96), width=S // 2)
    im.resize((n, n), Image.LANCZOS).save(os.path.join(USCITA, "put_pavimento.png"), optimize=True)


def rovere():
    """Legno chiaro come l'insegna di fuori: la vena va lungo v."""
    n, c = 256, random.Random(9)
    im = Image.new("RGB", (n * 2, n * 2), (202, 160, 106))
    d = ImageDraw.Draw(im)
    for k in range(300):
        x, t, f = c.uniform(0, n), c.choice((-26, -16, -8, 10, 16)), c.uniform(0, math.tau)
        col = tuple(max(0, min(255, v + t + c.randint(-4, 4))) for v in (202, 160, 106))
        for ox in (-n, 0, n):
            d.line([((x + ox + 3 * math.sin(y * math.tau / n + f) + 1.5 * math.sin(y * 2 * math.tau / n + f)) * 2, y * 2) for y in range(0, n + 8, 8)], fill=col, width=c.choice((1, 2, 2, 3, 5)))
    im.resize((n, n), Image.LANCZOS).save(os.path.join(USCITA, "put_rovere.png"), optimize=True)


def iuta():
    n, c = 64, random.Random(4)
    im = Image.new("RGB", (n * S, n * S), (142, 110, 70))
    d = ImageDraw.Draw(im)
    for k in range(0, n, 4):
        for q in range(0, n, 4):
            t = c.randint(-14, 14)
            su = (k + q) // 4 % 2
            a = (q * S, (k + 0.6) * S, (q + 3.9) * S, (k + 3.4) * S) if su else ((q + 0.6) * S, k * S, (q + 3.4) * S, (k + 3.9) * S)
            d.rectangle(a, fill=tuple(v + t for v in ((196, 162, 112) if su else (180, 146, 98))))
    im.resize((n, n), Image.LANCZOS).save(os.path.join(USCITA, "put_iuta.png"), optimize=True)


def vimini():
    n = 64
    im = Image.new("RGB", (n * S, n * S), (96, 64, 34))
    d = ImageDraw.Draw(im)
    for r in range(8):
        for k in range(4):
            x, y = (k + (r % 2) * 0.5) * 16, r * 8
            for ox in (-n, 0, n):
                d.rounded_rectangle([(x + ox + 0.5) * S, (y + 0.8) * S, (x + ox + 15.5) * S, (y + 7.2) * S], 3 * S, fill=(190, 142, 84))
                d.rounded_rectangle([(x + ox + 2) * S, (y + 1.6) * S, (x + ox + 14) * S, (y + 3.4) * S], S, fill=(220, 178, 118))
    im.resize((n, n), Image.LANCZOS).save(os.path.join(USCITA, "put_vimini.png"), optimize=True)


if __name__ == "__main__":
    etichette()
    cibi()
    pavimento()
    rovere()
    iuta()
    vimini()
