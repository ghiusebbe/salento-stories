#!/usr/bin/env python3
"""
I disegni della casa da comprare (Tools/modelli/casa_interno.py e casa_quarto.py): cementine, maioliche, tovaglia, tappeto, quadri, piatti.
Tutto disegnato qui; noce, intonaco, conci e marmo sono quelli di tabacchi_texture.py.

    python3 Tools/modelli/casa_texture.py       scrive Assets/Salento/Resources/Salento/Textures/props/casa_*.png
"""
import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from casa_fogli import FOGLIO
from negozio_texture import carattere

QUI = os.path.dirname(os.path.abspath(__file__))
USCITA = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento", "Textures", "props")
K = 4                                           # si disegna quattro volte più grande, poi si rimpicciolisce
caso = np.random.default_rng(11)


def salva(im, nome, lato=256, colori=128):
    im = im.convert("RGB").resize(lato if isinstance(lato, tuple) else (lato, lato), Image.LANCZOS)
    im.quantize(colori, dither=Image.Dither.NONE).convert("RGB").save(os.path.join(USCITA, nome + ".png"), optimize=True)


def car(misura):
    return carattere("Oswald", misura)


def consuma(im, forza=10, celle=24):
    """Macchie e usura: larghe, che si ripetono senza giunture."""
    a = np.asarray(im.convert("RGB"), float)
    g = caso.random((celle, celle))
    h, w = a.shape[:2]
    t = np.asarray(Image.fromarray((np.tile(g, (3, 3)) * 255).astype(np.uint8)).resize((w * 3, h * 3), Image.BICUBIC), float)[h:2 * h, w:2 * w] / 127.5 - 1
    return Image.fromarray(np.clip(a + t[..., None] * forza, 0, 255).astype(np.uint8))


def petalo(d, cx, cy, ang, lungo, largo, col, da=0.0):
    p = []
    for s in (1, -1):
        for k in range(9) if s > 0 else range(8, -1, -1):
            t = k / 8
            r, w = da + lungo * t, largo * math.sin(math.pi * t) * s
            p.append((cx + r * math.cos(ang) - w * math.sin(ang), cy + r * math.sin(ang) + w * math.cos(ang)))
    d.polygon(p, fill=col)


def cerchio(d, x, y, r, **k):
    d.ellipse((x - r, y - r, x + r, y + r), **k)


def cementine(nome, fondo, uno, due, tre, tipo):
    """Quattro cementine da 20 cm (una ripetizione = 40 cm)."""
    L = 128 * K
    im = Image.new("RGB", (2 * L, 2 * L), fondo)
    d = ImageDraw.Draw(im)
    for i in range(2):
        for j in range(2):
            x, y = i * L, j * L
            cx, cy = x + L / 2, y + L / 2
            if tipo == "rosone":
                for a in (0, 1):
                    for b in (0, 1):
                        d.pieslice((x + a * L - L * 0.36, y + b * L - L * 0.36, x + a * L + L * 0.36, y + b * L + L * 0.36), 0, 360, fill=uno)
                        d.pieslice((x + a * L - L * 0.27, y + b * L - L * 0.27, x + a * L + L * 0.27, y + b * L + L * 0.27), 0, 360, fill=fondo)
                        d.pieslice((x + a * L - L * 0.17, y + b * L - L * 0.17, x + a * L + L * 0.17, y + b * L + L * 0.17), 0, 360, fill=due)
                for k in range(8):
                    petalo(d, cx, cy, k * math.pi / 4, L * (0.36 if k % 2 == 0 else 0.3), L * 0.07, due if k % 2 == 0 else tre)
                cerchio(d, cx, cy, L * 0.07, fill=uno)
            else:                                # stella a otto punte dentro un ottagono
                q = L * 0.29
                d.polygon([(x + a, y + b) for a, b in ((q, 0), (L - q, 0), (L, q), (L, L - q), (L - q, L), (q, L), (0, L - q), (0, q))], fill=uno)
                m = L * 0.03
                d.polygon([(x + a, y + b) for a, b in ((q + m, 2 * m), (L - q - m, 2 * m), (L - 2 * m, q + m), (L - 2 * m, L - q - m), (L - q - m, L - 2 * m), (q + m, L - 2 * m), (2 * m, L - q - m), (2 * m, q + m))], fill=fondo)
                for k in range(8):
                    a = k * math.pi / 4
                    r = L * 0.4
                    pu, pa = (cx + r * math.cos(a), cy + r * math.sin(a)), (cx + r * 0.42 * math.cos(a + math.pi / 8), cy + r * 0.42 * math.sin(a + math.pi / 8))
                    pb = (cx + r * 0.42 * math.cos(a - math.pi / 8), cy + r * 0.42 * math.sin(a - math.pi / 8))
                    d.polygon([pu, pa, (cx, cy)], fill=due)
                    d.polygon([pu, pb, (cx, cy)], fill=tre)
                cerchio(d, cx, cy, L * 0.08, fill=fondo)
                cerchio(d, cx, cy, L * 0.045, fill=uno)
    im = consuma(im, 9, 14)
    d = ImageDraw.Draw(im)
    for k in range(3):
        for c in ((k * L - K * 0.7, 0, k * L + K * 0.7, 2 * L), (0, k * L - K * 0.7, 2 * L, k * L + K * 0.7)):
            d.rectangle(c, fill=(104, 92, 78))
    salva(im, nome)


def bordo():
    """La greca attorno alla stanza: una cementina di fascia ogni 20 cm, ripetuta nel verso lungo (u)."""
    L = 128 * K
    im = Image.new("RGB", (2 * L, L), (226, 212, 180))
    d = ImageDraw.Draw(im)
    blu, rosso = (44, 62, 92), (150, 56, 44)
    d.rectangle((0, 0, 2 * L, L * 0.13), fill=blu)
    d.rectangle((0, L * 0.87, 2 * L, L), fill=blu)
    for i in range(4):
        x = i * L / 2
        g, t = L / 2, L * 0.055
        linea = [(0, .74), (.1, .74), (.1, .26), (.86, .26), (.86, .62), (.38, .62), (.38, .46), (.62, .46)]
        d.line([(x + a * g, b * L) for a, b in linea], fill=rosso, width=int(t), joint="curve")
        d.line([(x + .1 * g, .74 * L), (x + g, .74 * L)], fill=rosso, width=int(t))
    im = consuma(im, 9, 14)
    d = ImageDraw.Draw(im)
    for k in range(3):
        d.rectangle((k * L - K * 0.7, 0, k * L + K * 0.7, L), fill=(104, 92, 78))
    salva(im, "casa_bordo", (256, 128))


def maioliche():
    """Piastrelle dipinte a mano da 15 cm dietro la cucina: 4 x 4 (una ripetizione = 60 cm), fiore blu e limoni alternati."""
    L = 64 * K
    im = Image.new("RGB", (4 * L, 4 * L), (238, 234, 222))
    d = ImageDraw.Draw(im)
    blu, celeste, verde, giallo = (40, 74, 142), (120, 158, 204), (86, 124, 66), (236, 192, 54)
    for i in range(4):
        for j in range(4):
            x, y = i * L, j * L
            t = int(caso.integers(-7, 5))
            d.rectangle((x, y, x + L, y + L), fill=(240 + t, 236 + t, 224 + t))
            cx, cy = x + L / 2, y + L / 2
            for a in (0, 1):
                for b in (0, 1):
                    cerchio(d, x + a * L, y + b * L, L * 0.17, outline=blu, width=int(K * 1.6))
                    for k in range(8):
                        petalo(d, x + a * L, y + b * L, k * math.pi / 4, L * 0.12, L * 0.03, celeste)
            if (i + j) % 2:
                for k in range(6):
                    petalo(d, cx, cy, k * math.pi / 3, L * 0.27, L * 0.075, blu if k % 2 else celeste, L * 0.03)
                cerchio(d, cx, cy, L * 0.06, fill=giallo)
            else:
                petalo(d, cx + L * 0.05, cy - L * 0.12, -2.5, L * 0.28, L * 0.07, verde)
                petalo(d, cx + L * 0.05, cy - L * 0.12, -0.5, L * 0.24, L * 0.06, verde)
                petalo(d, cx - L * 0.17, cy + L * 0.14, -0.6, L * 0.38, L * 0.15, giallo)
                d.line((cx - L * 0.08, cy + L * 0.06, cx + L * 0.07, cy - L * 0.04), fill=(250, 226, 130), width=int(K * 1.5))
    im = im.filter(ImageFilter.GaussianBlur(K * 0.5))
    d = ImageDraw.Draw(im)
    for k in range(5):
        for c in ((k * L - K * 0.6, 0, k * L + K * 0.6, 4 * L), (0, k * L - K * 0.6, 4 * L, k * L + K * 0.6)):
            d.rectangle(c, fill=(176, 168, 150))
    salva(im, "casa_maioliche")


def quadretti():
    """Cotone a quadretti rossi, per tovaglia e tendina: una ripetizione = 24 cm."""
    n = 64 * K
    a = np.ones((n, n, 3)) * (244, 238, 226)
    c = (np.arange(n) // (n // 8)) % 2 == 0
    f = np.where(c[:, None] & c[None], 0.95, np.where(c[:, None] | c[None], 0.5, 0.0))[..., None]
    a = a * (1 - f) + np.array((186, 44, 42)) * f
    a += caso.normal(0, 5, (n, n, 1))
    salva(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "casa_quadretti", 64)


def tappeto():
    """Una 'pezzara', il tappeto di strisce di stoffa: il foglio intero è il tappeto, lungo in verticale."""
    L, H = 128 * K, 256 * K
    im = Image.new("RGB", (L, H), (200, 180, 150))
    d = ImageDraw.Draw(im)
    tinte = [(160, 60, 48), (224, 206, 172), (58, 82, 110), (214, 162, 74), (96, 112, 78), (190, 120, 96), (120, 52, 60), (230, 218, 190)]
    y, u = 0, -1
    while y < H:
        h = int(caso.integers(5, 15) * K / 1.6)
        k = int(caso.integers(len(tinte)))
        k, u = (k + (k == u)) % len(tinte), k
        x = 0
        while x < L:
            w = int(caso.integers(20, 60) * K / 2)
            t = int(caso.integers(-14, 14))
            d.rectangle((x, y, x + w, y + h), fill=tuple(int(v + t) for v in tinte[k]))
            x += w
        d.line((0, y, L, y), fill=(90, 74, 60), width=K)
        y += h
    salva(consuma(im, 10, 30), "casa_tappeto", (128, 256))


# ------------------------------------------------------------------ il foglio dei quadri e dei piatti (512 x 512, caselle in FOGLIO)



def cielo(d, w, h, su, giu):
    for y in range(h):
        t = y / h
        d.line((0, y, w, y), fill=tuple(int(a + (b - a) * t) for a, b in zip(su, giu)))


def quadro_mare(w, h):
    """Una torre costiera sul mare, al tramonto, a macchie larghe come dipinta."""
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    cielo(d, w, int(h * 0.56), (104, 148, 186), (246, 198, 132))
    cerchio(d, w * 0.3, h * 0.47, h * 0.07, fill=(255, 236, 176))
    for y in range(int(h * 0.55), h):
        t = (y - h * 0.55) / (h * 0.45)
        d.line((0, y, w, y), fill=(int(70 - 30 * t), int(142 - 40 * t), int(164 - 30 * t)))
    for _ in range(150):
        x, y = caso.random() * w, h * (0.57 + 0.43 * caso.random())
        vicino = abs(x - w * 0.3) < w * 0.07
        d.line((x, y, x + w * 0.05, y), fill=(250, 214, 150) if vicino else (110, 178, 190), width=max(1, int(h * 0.009)))
    d.polygon([(w * .45, h * .62), (w * .56, h * .55), (w * .8, h * .52), (w, h * .5), (w, h), (w * .58, h), (w * .5, h * .8)], fill=(150, 116, 78))
    d.polygon([(w * .5, h * .8), (w * .62, h * .68), (w * .8, h * .66), (w, h * .6), (w, h), (w * .58, h)], fill=(112, 86, 62))
    d.polygon([(w * .68, h * .54), (w * .7, h * .24), (w * .86, h * .24), (w * .88, h * .54)], fill=(222, 186, 128))
    d.polygon([(w * .8, h * .54), (w * .8, h * .24), (w * .86, h * .24), (w * .88, h * .54)], fill=(170, 130, 88))
    for k in range(4):
        d.rectangle((w * (.695 + .043 * k), h * .2, w * (.72 + .043 * k), h * .25), fill=(214, 176, 118))
    d.rectangle((w * .745, h * .34, w * .77, h * .42), fill=(70, 50, 40))
    for _ in range(60):
        x, y = w * (.58 + .42 * caso.random()), h * (.7 + .3 * caso.random())
        cerchio(d, x, y, h * 0.018, fill=(92, 110, 58) if caso.random() < .6 else (140, 104, 70))
    return im.filter(ImageFilter.ModeFilter(7)).filter(ImageFilter.GaussianBlur(1))


def quadro_ulivo(w, h):
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    cielo(d, w, int(h * 0.62), (128, 176, 206), (232, 226, 196))
    d.rectangle((0, h * .6, w, h), fill=(168, 84, 50))
    for _ in range(160):
        x, y = caso.random() * w, h * (.62 + .38 * caso.random())
        d.line((x, y, x + w * .08, y), fill=[(188, 102, 62), (146, 70, 42), (150, 140, 70)][int(caso.integers(3))], width=3)
    d.rectangle((0, h * .57, w, h * .62), fill=(196, 180, 148))
    for k in range(18):
        d.line((w * k / 18, h * .57, w * k / 18 + 3, h * .62), fill=(140, 124, 98), width=2)
    for s in ((.5, .4, .1), (.43, .46, .07), (.58, .44, .07)):
        d.line([(w * .5, h * .86), (w * (.5 + (s[0] - .5) * .5), h * .66), (w * s[0], h * s[1])], fill=(92, 72, 54), width=int(w * s[2]), joint="curve")
    d.polygon([(w * .36, h * .88), (w * .45, h * .7), (w * .56, h * .7), (w * .66, h * .88)], fill=(92, 72, 54))
    for _ in range(420):
        a, r = caso.random() * 6.28, caso.random() ** .6
        x, y = w * (.5 + .42 * r * math.cos(a)), h * (.32 + .22 * r * math.sin(a))
        cerchio(d, x, y, w * .03, fill=[(104, 124, 80), (134, 150, 104), (74, 94, 60), (168, 178, 132)][int(caso.integers(4))])
    return im.filter(ImageFilter.ModeFilter(5)).filter(ImageFilter.GaussianBlur(1))


def persona(d, x, y, a, vestito, gonna=False, pelle=(196, 172, 144), capelli=(54, 44, 36)):
    """Una figurina da foto vecchia: testa, busto, gambe."""
    if gonna:
        d.polygon([(x - a * .1, y - a * .6), (x + a * .1, y - a * .6), (x + a * .24, y), (x - a * .24, y)], fill=vestito)
    else:
        d.rectangle((x - a * .1, y - a * .5, x + a * .1, y), fill=vestito)
    d.rounded_rectangle((x - a * .15, y - a * .8, x + a * .15, y - a * .42), a * .06, fill=vestito)
    cerchio(d, x, y - a * .89, a * .095, fill=capelli)
    cerchio(d, x, y - a * .87, a * .078, fill=pelle)


def foto_sposi(w, h):
    im = Image.new("RGB", (w, h), (186, 168, 138))
    d = ImageDraw.Draw(im)
    d.rectangle((w * .08, h * .05, w * .92, h), fill=(168, 148, 118))
    d.pieslice((w * .25, h * .08, w * .75, h * .5), 180, 360, fill=(118, 100, 78))
    d.rectangle((w * .25, h * .29, w * .75, h * .86), fill=(118, 100, 78))
    d.rectangle((0, h * .86, w, h), fill=(150, 130, 102))
    persona(d, w * .38, h * .93, h * .62, (52, 44, 38))
    persona(d, w * .62, h * .93, h * .57, (236, 226, 206), True)
    cerchio(d, w * .55, h * .6, w * .06, fill=(206, 190, 164))
    return im.filter(ImageFilter.GaussianBlur(K * .5))


def foto_classe(w, h):
    im = Image.new("RGB", (w, h), (192, 176, 146))
    d = ImageDraw.Draw(im)
    for k in range(4):
        d.rectangle((w * (.06 + .24 * k), h * .08, w * (.2 + .24 * k), h * .42), fill=(122, 106, 84))
    d.rectangle((0, h * .88, w, h), fill=(146, 128, 100))
    for r, y, n in ((0, .74, 8), (1, .95, 7)):
        for k in range(n):
            persona(d, w * (.1 + .8 * (k + .5 * r * .5) / (n - .5)), h * y, h * (.46 + .05 * caso.random()), [(70, 60, 50), (96, 84, 70), (220, 208, 184)][int(caso.integers(3))], caso.random() < .4)
    return im.filter(ImageFilter.GaussianBlur(K * .4))


def foto_barca(w, h):
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    cielo(d, w, int(h * .5), (120, 172, 206), (214, 226, 220))
    cielo2 = ImageDraw.Draw(im)
    cielo2.rectangle((0, h * .5, w, h), fill=(64, 136, 152))
    for _ in range(50):
        x, y = caso.random() * w, h * (.52 + .48 * caso.random())
        d.line((x, y, x + w * .08, y), fill=(96, 170, 180), width=3)
    d.polygon([(w * .14, h * .56), (w * .88, h * .5), (w * .76, h * .78), (w * .26, h * .78)], fill=(36, 84, 150))
    d.line([(w * .14, h * .56), (w * .88, h * .5)], fill=(236, 230, 214), width=int(h * .05))
    d.line([(w * .2, h * .7), (w * .8, h * .68)], fill=(196, 56, 46), width=int(h * .03))
    persona(d, w * .42, h * .62, h * .44, (196, 60, 48))
    persona(d, w * .6, h * .62, h * .36, (240, 236, 220))
    return im.filter(ImageFilter.GaussianBlur(K * .4))


def piatto(w, h, galletto):
    """I piatti di Cutrofiano e Grottaglie: il galletto, e i fiori blu a spugna."""
    im = Image.new("RGB", (w, h), (238, 226, 200))
    d = ImageDraw.Draw(im)
    blu, rosso, verde, giallo = (36, 66, 134), (178, 44, 36), (58, 104, 62), (226, 164, 48)
    c = w / 2
    cerchio(d, c, c, c, fill=(236, 230, 212))
    cerchio(d, c, c, c * .95, outline=blu, width=int(w * .03))
    cerchio(d, c, c, c * .68, outline=(206, 196, 170), width=int(w * .012))
    for k in range(20):
        a = k * math.tau / 20
        petalo(d, c, c, a, c * .15, c * .05, blu if galletto else [rosso, blu][k % 2], c * .73)
    if galletto:
        def P(*q):
            return [(w * (.5 + x * .36), h * (.5 - y * .36)) for x, y in q]
        for k, col in enumerate((verde, blu, rosso, verde)):        # la coda
            d.line(P((-.3, .0), (-.72, .25 + .2 * k), (-.95 + .1 * k, .0 + .34 * k)), fill=col, width=int(w * .038), joint="curve")
        d.polygon(P((-.5, .1), (-.3, -.4), (.1, -.5), (.4, -.2), (.52, .5), (.42, .85), (.2, .82), (.08, .3), (-.2, .15)), fill=giallo)
        d.polygon(P((-.35, .02), (-.1, -.3), (.2, -.2), (.05, .12)), fill=rosso)
        d.polygon(P((.2, .8), (.2, 1.02), (.28, .92), (.34, 1.06), (.4, .92), (.5, 1.0), (.47, .78)), fill=rosso)
        d.polygon(P((.5, .78), (.72, .7), (.5, .64)), fill=(224, 120, 40))
        d.polygon(P((.44, .62), (.56, .6), (.5, .44)), fill=rosso)
        cerchio(d, *P((.4, .74))[0], w * .012, fill=(20, 20, 20))
        for x in (-.02, .16):
            d.line(P((x, -.45), (x, -.78), (x + .13, -.8)), fill=(200, 110, 40), width=int(w * .022))
        d.line(P((-.7, -.82), (.7, -.82)), fill=verde, width=int(w * .03))
    else:
        for k in range(8):
            petalo(d, c, c, k * math.tau / 8, c * .46, c * .13, blu if k % 2 else verde, c * .1)
        cerchio(d, c, c, c * .14, fill=giallo)
    return im


def calendario(w, h):
    im = Image.new("RGB", (w, h), (244, 240, 230))
    im.paste(quadro_ulivo(w, int(h * 1.1)).crop((0, int(h * .2), w, int(h * .72))), (0, 0))
    d = ImageDraw.Draw(im)
    d.text((w / 2, h * .575), "AGOSTO", fill=(178, 40, 36), anchor="mm", font=car(h * .09))
    for r in range(5):
        for c in range(7):
            d.rectangle((w * (.08 + .122 * c), h * (.64 + .066 * r), w * (.15 + .122 * c), h * (.675 + .066 * r)), fill=(190, 50, 44) if c == 6 else (80, 76, 70))
    return im


def giornale(w, h):
    im = Image.new("RGB", (w, h), (230, 224, 208))
    d = ImageDraw.Draw(im)
    d.rectangle((w * .05, h * .06, w * .95, h * .17), fill=(50, 46, 44))
    for c in range(3):
        for r in range(15):
            if c == 1 and 2 < r < 10:
                continue
            d.rectangle((w * (.06 + .31 * c), h * (.24 + .048 * r), w * (.06 + .31 * c + .26 - .08 * (r % 5 == 4)), h * (.26 + .048 * r)), fill=(120, 114, 106))
    d.rectangle((w * .37, h * .37, w * .63, h * .7), fill=(136, 130, 122))
    return im


def libri(w, h):
    im = Image.new("RGB", (w, h), (44, 34, 28))
    d = ImageDraw.Draw(im)
    x = 0
    tinte = [(122, 40, 36), (36, 62, 92), (196, 160, 92), (62, 90, 62), (210, 198, 170), (84, 56, 44), (150, 92, 48), (52, 48, 56)]
    while x < w:
        l, a, c = w * (.022 + .025 * caso.random()), h * (.72 + .26 * caso.random()), tinte[int(caso.integers(len(tinte)))]
        d.rectangle((x, h - a, x + l, h), fill=c)
        d.rectangle((x + l * .15, h - a * .86, x + l * .85, h - a * .78), fill=(226, 196, 120))
        d.rectangle((x + l * .15, h - a * .2, x + l * .85, h - a * .14), fill=(226, 196, 120))
        d.line((x + l, h - a, x + l, h), fill=(26, 20, 18), width=3)
        x += l
    return im


def barattoli(w, h):
    """Le etichette dei barattoli in fila: sale, zucchero, caffè, farina."""
    im = Image.new("RGB", (w, h), (238, 232, 214))
    d = ImageDraw.Draw(im)
    font = car(h * .22)
    for k, s in enumerate(("SALE", "ZUCCHERO", "CAFFÈ", "FARINA")):
        x = w / 4 * k
        d.rectangle((x, 0, x + w / 4, h * .12), fill=(44, 74, 134))
        d.rectangle((x, h * .88, x + w / 4, h), fill=(44, 74, 134))
        d.text((x + w / 8, h * .5), s, fill=(44, 74, 134), anchor="mm", font=font if len(s) < 7 else car(h * .17))
        for a in (.25, .76):
            for j in range(5):
                petalo(d, x + w / 8, h * a, j * 1.257, h * .07, h * .025, (178, 50, 42))
    return im


def pesci(w, h):
    im = Image.new("RGB", (w, h), (214, 226, 222))
    d = ImageDraw.Draw(im)
    for k, c in enumerate(((54, 96, 132), (190, 90, 62), (70, 120, 110))):
        y, s = h * (.24 + .27 * k), 1 if k % 2 else -1
        d.ellipse((w * .22, y - h * .09, w * .74, y + h * .09), fill=c)
        b = w * (.24 if s > 0 else .72)
        d.polygon([(b, y), (b - s * w * .14, y - h * .1), (b - s * w * .14, y + h * .1)], fill=c)
        cerchio(d, w * (.64 if s > 0 else .32), y - h * .02, h * .018, fill=(20, 20, 20))
    return im


def scheda(w, h):
    """Cartello 'vendesi' che sta sul portone."""
    im = Image.new("RGB", (w, h), (236, 150, 30))
    d = ImageDraw.Draw(im)
    d.rectangle((w * .03, h * .04, w * .97, h * .96), outline=(40, 34, 30), width=int(w * .012))
    for t, y, a, c in (("VENDESI", .3, .27, (40, 34, 30)), ("casa con garage", .58, .125, (40, 34, 30)), ("trattativa riservata", .8, .1, (150, 30, 26))):
        d.text((w / 2, h * y), t, fill=c, anchor="mm", font=car(h * a))
    return im


def foglio():
    S = 3
    im = Image.new("RGB", (512 * S, 512 * S), (120, 84, 54))
    fa = {"mare": quadro_mare, "ulivo": quadro_ulivo, "sposi": foto_sposi, "classe": foto_classe, "barca": foto_barca, "galletto": lambda w, h: piatto(w, h, True), "fiorato": lambda w, h: piatto(w, h, False),
          "calendario": calendario, "giornale": giornale, "libri": libri, "barattoli": barattoli, "pesci": pesci, "scheda": scheda}
    for n, (x, y, w, h) in FOGLIO.items():
        im.paste(fa[n](w * S, h * S), (x * S, y * S))
    salva(im, "casa_foglio", 512, 255)


def portoncino():
    """Un'anta di portone salentino verde: tre specchi con la cornice (il foglio intero = un'anta), consumata in basso."""
    w, h = 128 * K, 256 * K
    im = Image.new("RGB", (w, h), (44, 84, 66))
    d = ImageDraw.Draw(im)
    chiaro, scuro, dentro = (72, 116, 94), (22, 48, 38), (38, 74, 58)
    for y0, y1 in ((.05, .17), (.21, .55), (.6, .93)):
        a = (w * .13, h * y0, w * .87, h * y1)
        d.rectangle(a, fill=scuro)
        d.rectangle((a[0] + 2 * K, a[1] + 2 * K, a[2] + K, a[3] + K), fill=chiaro)
        d.rectangle((a[0] + 2 * K, a[1] + 2 * K, a[2] - K, a[3] - K), fill=dentro)
        b = (a[0] + 10 * K, a[1] + 10 * K, a[2] - 10 * K, a[3] - 10 * K)
        d.rectangle(b, fill=chiaro)
        d.rectangle((b[0] + 2 * K, b[1] + 2 * K, b[2], b[3]), fill=scuro)
        d.rectangle((b[0] + 2 * K, b[1] + 2 * K, b[2] - 2 * K, b[3] - 2 * K), fill=(48, 90, 71))
    a = np.asarray(consuma(im, 9, 26), float)
    y = np.linspace(0, 1, h)[:, None, None]
    a = a * (1 - .3 * np.clip((y - .86) / .14, 0, 1)) + np.array((120, 104, 82)) * .3 * np.clip((y - .86) / .14, 0, 1)
    salva(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), "casa_portoncino", (128, 256))


def persiana():
    """Un'anta di persiana verde scuro: telaio e stecche con l'ombra sotto ognuna."""
    w, h = 64 * K, 256 * K
    im = Image.new("RGB", (w, h), (40, 78, 62))
    d = ImageDraw.Draw(im)
    for y0, y1 in ((.05, .47), (.53, .95)):
        n = 13
        p = h * (y1 - y0) / n
        for k in range(n):
            y = h * y0 + k * p
            d.rectangle((w * .15, y, w * .85, y + p), fill=(24, 50, 40))
            d.rectangle((w * .15, y, w * .85, y + p * .62), fill=(52, 96, 77))
            d.rectangle((w * .15, y, w * .85, y + p * .12), fill=(84, 128, 106))
    salva(consuma(im, 7, 20), "casa_persiana", (64, 256))


def calce():
    """Calce tinteggiata a mano, quasi bianca: il colore lo dà la tinta del materiale. Nuvole larghe, pennellate, qualche scrostatura."""
    n = 256 * K
    im = consuma(consuma(consuma(Image.new("RGB", (n, n), (238, 236, 232)), 5, 4), 4, 17), 4, 60)
    d = ImageDraw.Draw(im)
    for _ in range(500):                                              # le pennellate incrociate
        x, y, a = caso.random() * n, caso.random() * n, caso.choice((0.6, -0.7)) + caso.normal() * 0.25
        l, c = 40 + caso.random() * 90, int(caso.choice((234, 239)) + caso.normal() * 1.5)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                d.line((x + ox, y + oy, x + ox + l * math.cos(a), y + oy + l * math.sin(a)), fill=(c, c, c - 3), width=3)
    salva(im.filter(ImageFilter.GaussianBlur(7)), "casa_calce", 256)


def fregio():
    """Le fasce dipinte a stampino fra lo zoccolo e la parete (una ripetizione = 24 cm): in alto quella della cucina, in basso quella della camera."""
    w, h = 128 * K, 64 * K
    im = Image.new("RGB", (w, 2 * h))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h), fill=(238, 224, 190))                   # cucina: limoni e foglie su crema, fra due filetti
    for y in (0.0, 0.9):
        d.rectangle((0, h * y, w, h * (y + .1)), fill=(64, 92, 84))
    for k in range(3):
        x = w * (k + .5) / 3
        for s in (-1, 1):
            petalo(d, x, h * .5, math.pi / 2 * s + .9, w * .17, w * .035, (92, 124, 84), w * .03)
            petalo(d, x, h * .5, math.pi / 2 * s - .9, w * .17, w * .035, (122, 148, 96), w * .03)
        petalo(d, x - w * .085, h * .5, 0, w * .17, w * .058, (226, 172, 52))
        cerchio(d, x - w / 6, h * .5, w * .018, fill=(178, 78, 52))
    d.rectangle((0, h, w, 2 * h), fill=(232, 226, 210))               # camera: onda e rosette blu
    for y in (1.0, 1.9):
        d.rectangle((0, h * y, w, h * (y + .1)), fill=(64, 94, 122))
    p = [(x, h * 1.5 + h * .2 * math.sin(x / w * 2 * math.tau)) for x in range(-20, w + 20, 6)]
    d.line(p, fill=(84, 120, 146), width=int(h * .05), joint="curve")
    for k in range(4):
        x, y = w * (k + .5) / 4, h * 1.5 - h * .14 * (1 if k % 2 == 0 else -1)
        for a in range(5):
            petalo(d, x, y, a * math.tau / 5 - .3, h * .15, h * .05, (176, 84, 70))
        cerchio(d, x, y, h * .035, fill=(236, 190, 90))
    salva(consuma(im, 7, 24), "casa_fregio", (128, 128))


if __name__ == "__main__":
    import sys
    if "--muri" in sys.argv:
        calce()
        fregio()
        sys.exit()
    calce()
    fregio()
    cementine("casa_cementine_cucina", (230, 216, 184), (46, 66, 98), (196, 132, 56), (152, 88, 44), "stella")
    cementine("casa_cementine_letto", (228, 212, 184), (96, 118, 98), (150, 62, 52), (206, 156, 86), "rosone")
    bordo()
    maioliche()
    quadretti()
    tappeto()
    foglio()
    portoncino()
    persiana()
