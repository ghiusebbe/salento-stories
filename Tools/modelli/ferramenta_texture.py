#!/usr/bin/env python3
"""
I disegni della ferramenta (Tools/modelli/ferramenta.py): etichette dei barattoli, cartelli, quadrante della bilancia, metro; e tre motivi che si
ripetono (chiodi alla rinfusa, rete dei setacci, corda). Marche inventate. Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/ferramenta_texture.py     scrive Assets/Salento/Resources/Salento/Textures/props/fer_*.png
"""
import math
import os
import random

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:                       # dentro Blender serve solo POSTI
    pass

QUI = os.path.dirname(os.path.abspath(__file__))
USCITA = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento", "Textures", "props")
LARGO, ALTO, S = 1024, 512, 4
VERNICI = ((168, 40, 34), (230, 182, 44), (36, 80, 146), (54, 112, 70), (238, 232, 216), (198, 98, 42), (112, 70, 46), (98, 160, 186))
NOMI = (("TERRA ROSSA", "antiruggine"), ("LU SULE", "smalto lucido"), ("TRAMONTANA", "smalto marino"), ("ULIVO", "impregnante"), ("CALCE", "pittura da muro"), ("SCIROCCO", "smalto caldo"),
        ("TUFO SCURO", "per legno"), ("ONDA", "smalto satinato"))
# x, y, larghezza, altezza nel foglio: lo legge anche ferramenta.py
POSTI = {f"latta{i}": (i % 4 * 256, i // 4 * 128, 256, 128) for i in range(8)}
POSTI.update({f"spray{i}": (i * 64, 256, 64, 128) for i in range(8)})
POSTI.update(chiavi=(512, 256, 256, 128), credito=(768, 256, 256, 128), quadrante=(0, 384, 128, 128), uscita=(128, 384, 128, 48), metro=(256, 384, 256, 24), arrotino=(512, 384, 256, 128),
             scatola=(768, 384, 256, 128))
POSTI.update({f"prezzo{i}": (128 + i % 2 * 64, 448 + i // 2 * 32, 64, 32) for i in range(4)})


def car(nome, px):
    return ImageFont.truetype(os.path.join(QUI, "..", "caratteri", nome), int(px * S))


def scrivi(d, x, y, testo, nome, px, colore, largo=None):
    """Centrato in (x, y); si stringe finché sta in largo."""
    f = car(nome, px)
    while largo and d.textlength(testo, f) > largo * S:
        px -= 0.5
        f = car(nome, px)
    d.text((x * S, y * S), testo, font=f, fill=colore, anchor="mm")


def foglio():
    im = Image.new("RGB", (LARGO * S, ALTO * S), (200, 190, 170))

    def pezzo(nome, fondo):
        x, y, w, h = POSTI[nome]
        p = Image.new("RGB", (w * S, h * S), fondo)
        return p, ImageDraw.Draw(p), w, h, (x * S, y * S)

    def r(d, a, **k):
        d.rectangle([v * S for v in a], **k)

    for i, (c, (nome, sotto)) in enumerate(zip(VERNICI, NOMI)):
        chiaro = sum(c) > 430
        scuro = (44, 34, 28) if chiaro else (250, 242, 220)
        p, d, w, h, dove = pezzo(f"latta{i}", c)
        r(d, (0, 6, w, 9), fill=scuro); r(d, (0, h - 10, w, h - 7), fill=scuro)
        for cx in (64, 192):                                             # due facce uguali: da ogni lato se ne legge una
            d.ellipse([(cx - 56) * S, 18 * S, (cx + 56) * S, 96 * S], fill=(250, 244, 226), outline=scuro, width=2 * S)
            scrivi(d, cx, 50, nome, "GravitasOne.ttf", 22, tuple(int(v * 0.62) for v in c) if chiaro else c, 96)
            scrivi(d, cx, 72, sotto, "Fredoka-SemiBold.ttf", 12, (60, 50, 44), 78)
            scrivi(d, cx, 107, "LU PENNELLU" if i % 2 else "MESCIU TINTA", "ArchivoBlack.ttf", 10, scuro)
        im.paste(p, dove)
        p, d, w, h, dove = pezzo(f"spray{i}", c)
        r(d, (0, 30, w, 92), fill=(250, 244, 226)); r(d, (0, 96, w, 99), fill=scuro)
        for cx in (16, 48):
            d.ellipse([(cx - 9) * S, 38 * S, (cx + 9) * S, 56 * S], fill=c)
            scrivi(d, cx, 70, "SPRAY", "ArchivoBlack.ttf", 9, (50, 42, 38), 27)
            scrivi(d, cx, 82, "400 ml", "Fredoka-SemiBold.ttf", 8, (50, 42, 38))
        im.paste(p, dove)

    p, d, w, h, dove = pezzo("chiavi", (232, 184, 52))
    r(d, (5, 5, w - 6, h - 6), outline=(52, 36, 26), width=3 * S)
    scrivi(d, w / 2, 38, "SI FANNO CHIAVI", "ArchivoBlack.ttf", 24, (52, 36, 26), 222)
    d.ellipse([40 * S, 62 * S, 74 * S, 96 * S], outline=(52, 36, 26), width=8 * S)
    r(d, (72, 75, 128, 83), fill=(52, 36, 26)); r(d, (106, 83, 112, 94), fill=(52, 36, 26)); r(d, (118, 83, 124, 91), fill=(52, 36, 26))
    scrivi(d, 184, 72, "in 5 minuti", "Lobster-Regular.ttf", 20, (150, 32, 26), 106)
    scrivi(d, 184, 95, "(del Salento)", "Lobster-Regular.ttf", 15, (52, 36, 26), 106)
    im.paste(p, dove)

    p, d, w, h, dove = pezzo("credito", (244, 236, 214))
    r(d, (5, 5, w - 6, h - 6), outline=(150, 32, 26), width=3 * S)
    scrivi(d, w / 2, 36, "OGGI", "GravitasOne.ttf", 25, (150, 32, 26))
    scrivi(d, w / 2, 66, "NON SI FA CREDITO", "ArchivoBlack.ttf", 20, (40, 34, 32), 222)
    scrivi(d, w / 2, 99, "domani sì", "Lobster-Regular.ttf", 26, (150, 32, 26))
    im.paste(p, dove)

    p, d, w, h, dove = pezzo("arrotino", (38, 82, 62))
    r(d, (5, 5, w - 6, h - 6), outline=(232, 214, 168), width=2 * S)
    scrivi(d, w / 2, 32, "SI AFFILANO", "ArchivoBlack.ttf", 20, (244, 232, 200))
    scrivi(d, w / 2, 64, "forbici, coltelli, roncole", "Lobster-Regular.ttf", 22, (236, 196, 96), 226)
    scrivi(d, w / 2, 98, "IL MARTEDÌ MATTINA", "ArchivoBlack.ttf", 14, (244, 232, 200), 222)
    im.paste(p, dove)

    p, d, w, h, dove = pezzo("scatola", (186, 148, 100))
    scrivi(d, w / 2, 46, "CHIODI CAPATOSTA", "BlackOpsOne.ttf", 26, (92, 58, 34), 226)
    scrivi(d, w / 2, 84, "NON SI PIEGANO (QUASI)", "ArchivoBlack.ttf", 14, (92, 58, 34), 226)
    im.paste(p, dove)

    p, d, w, h, dove = pezzo("quadrante", (238, 232, 216))
    for k in range(60):
        a = math.tau * k / 60
        l = 10 if k % 5 == 0 else 5
        d.line([((64 + q * math.sin(a)) * S, (64 - q * math.cos(a)) * S) for q in (60 - l, 60)], fill=(40, 36, 34), width=(2 if k % 5 == 0 else 1) * S)
        if k % 10 == 0:
            scrivi(d, 64 + 40 * math.sin(a), 64 - 40 * math.cos(a), str(k // 5), "ArchivoBlack.ttf", 14, (40, 36, 34))
    scrivi(d, 64, 78, "kg", "Fredoka-SemiBold.ttf", 12, (150, 32, 26))
    im.paste(p, dove)

    p, d, w, h, dove = pezzo("uscita", (14, 112, 62))
    scrivi(d, 52, 25, "USCITA", "ArchivoBlack.ttf", 21, (240, 255, 244), 84)
    r(d, (107, 9, 112, 27), fill=(240, 255, 244)); d.polygon([(100 * S, 25 * S), (119 * S, 25 * S), (109.5 * S, 39 * S)], fill=(240, 255, 244))
    im.paste(p, dove)

    p, d, w, h, dove = pezzo("metro", (214, 170, 84))
    for k in range(101):
        x = 1 + k * 2.54
        d.line([(x * S, 0), (x * S, (10 if k % 10 == 0 else 7 if k % 5 == 0 else 4) * S)], fill=(50, 34, 20), width=S if k % 10 == 0 else S // 2)
        if k % 10 == 0 and 0 < k < 100:
            scrivi(d, x, 17, str(k), "ArchivoBlack.ttf", 8, (50, 34, 20))
    im.paste(p, dove)
    for i, t in enumerate(("€ 3 /kg", "€ 4 /kg", "€ 5 /kg", "€ 40")):
        p, d, w, h, dove = pezzo(f"prezzo{i}", (246, 240, 220))
        r(d, (1, 1, w - 2, h - 2), outline=(150, 32, 26), width=S)
        scrivi(d, w / 2, h / 2, t, "ArchivoBlack.ttf", 14, (40, 34, 32), 54)
        im.paste(p, dove)
    im.resize((LARGO, ALTO), Image.LANCZOS).save(os.path.join(USCITA, "fer_etichette.png"), optimize=True)


def ripetuto(nome, n, disegna):
    """Un motivo senza giunture: ogni segno è ripetuto attorno al bordo."""
    im = Image.new("RGB", (n * S, n * S))
    d = ImageDraw.Draw(im)
    disegna(d, n)
    im.resize((n, n), Image.LANCZOS).save(os.path.join(USCITA, nome + ".png"), optimize=True)


def chiodi(d, n):
    c = random.Random(3)
    d.rectangle([0, 0, n * S, n * S], fill=(58, 58, 58))
    for k in range(330):
        x, y, a, l = c.uniform(0, n), c.uniform(0, n), c.uniform(0, math.pi), c.uniform(20, 27)
        t = int(90 + 150 * (k / 330) + c.uniform(-22, 15))
        dx, dy = math.cos(a) * l / 2, math.sin(a) * l / 2
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                p = [((x + ox + s * dx) * S, (y + oy + s * dy) * S) for s in (-1, 1)]
                d.line([(q[0] + S * 1.2, q[1] + S * 1.4) for q in p], fill=(34, 34, 34), width=int(3.2 * S))
                d.line(p, fill=(t, t, t), width=int(2.2 * S))
                d.ellipse([p[1][0] - 2.8 * S, p[1][1] - 2.8 * S, p[1][0] + 2.8 * S, p[1][1] + 2.8 * S], fill=(min(255, t + 16),) * 3)


def rete(d, n):
    d.rectangle([0, 0, n * S, n * S], fill=(112, 98, 72))
    for k in range(0, n, 8):
        d.rectangle([0, k * S, n * S, (k + 2) * S], fill=(188, 186, 178))
        d.rectangle([k * S, 0, (k + 2) * S, n * S], fill=(206, 204, 196))


def corda(d, n):
    d.rectangle([0, 0, n * S, n * S], fill=(150, 150, 150))
    for k in range(-2, 4):                                               # i trefoli, di sbieco
        o = k * n / 2
        d.polygon([(o * S, 0), ((o + n * 0.36) * S, 0), ((o + n * 0.86) * S, n * S), ((o + n * 0.5) * S, n * S)], fill=(244, 244, 244))


if __name__ == "__main__":
    foglio()
    ripetuto("fer_chiodi", 128, chiodi)
    ripetuto("fer_rete", 64, rete)
    ripetuto("fer_corda", 32, corda)
