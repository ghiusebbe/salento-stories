#!/usr/bin/env python3
"""
Gli stemmi delle dieci squadre inventate di SalentoBet (SalentoActivities.s_teams), per le maglie e per chi li vorra' sui tabelloni.

    python3 Tools/stemmi_squadre.py <cartella> [squadra ...]      # un PNG trasparente da 1600 x 1900 per squadra

  Devono ricordare gli stemmi delle SQUADRE, non quelli dei paesi (utente, gennaio 2027): stessa impostazione e stessi colori del club, ma
  disegno nostro, nome del gioco, niente anni, sigle o motti veri, e almeno una cosa diversa che si vede. Mai ricalcare.
  Galatina bianconera con stella e tricolore (civetta al posto dell'anno), Lecce blu e oro con l'albero (la lupa ulula), Gallipoli meta' e meta'
  col gallo e il nastro, Nardo' granata col toro e la citta', Maglie tre anelli e rondine, Otranto corona, nastro e serpenti, Tricase tondo
  rossoblu', Copertino ovale rossoverde, Soleto nero con la guglia, Cutrofiano palo bianco col cavaliere.
  Si disegnano al doppio e si rimpiccioliscono; i bordi seguono la sagoma (distanza dal contorno), quindi sono uguali tutto attorno.
  Figure in Tools/sorgenti/squadre (LEGGIMI.md). Serve: pip install numpy pillow scipy fonttools shapely
"""
import functools
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont
from scipy import ndimage as nd

QUI = os.path.dirname(os.path.abspath(__file__)); W, H, Z = 1600, 1900, 2
BIANCO, NERO, ORO = (242, 239, 230), (24, 24, 28), (236, 190, 44)


@functools.lru_cache(None)
def figura(nome):
    """La sagoma di una figura, da svg o png, ritagliata."""
    base = os.path.join(QUI, "sorgenti", "squadre", nome)
    if os.path.exists(base + ".png"): return Image.open(base + ".png").convert("L")
    import lettere
    prima, lettere.FIGURE = lettere.FIGURE, os.path.dirname(base); g = lettere.figura(nome, 1.); lettere.FIGURE = prima; im = Image.new("L", (2400, 4800), 0)
    for q in g:
        t = Image.new("L", im.size, 0); ImageDraw.Draw(t).polygon([(1200 + x * 2200, 2400 - y * 2200) for x, y in q], fill=255); im = ImageChops.difference(im, t)
    return im.crop(im.getbbox())


class Stemma:
    def __init__(s): s.im = Image.new("RGB", (W * Z, H * Z), (0, 0, 0)); s.a = Image.new("L", s.im.size, 0)

    # --- maschere
    def vuota(s): m = Image.new("L", s.im.size, 0); return m, ImageDraw.Draw(m)
    def poli(s, *p): m, d = s.vuota(); d.polygon([(x * Z, y * Z) for x, y in p], fill=255); return m
    def tondo(s, x, y, r, r2=None): m, d = s.vuota(); r2 = r2 or r; d.ellipse([q * Z for q in (x - r, y - r2, x + r, y + r2)], fill=255); return m
    def rett(s, x0, y0, x1, y1, r=0): m, d = s.vuota(); d.rounded_rectangle([q * Z for q in (x0, y0, x1, y1)], r * Z, fill=255); return m

    def linea(s, punti, w, tonda=True):
        m, d = s.vuota(); p = [(x * Z, y * Z) for x, y in punti]; d.line(p, fill=255, width=round(w * Z), joint="curve")
        if tonda: [d.ellipse((x - w * Z / 2, y - w * Z / 2, x + w * Z / 2, y + w * Z / 2), fill=255) for x, y in (p[0], p[-1])]
        return m

    def scudo(s, x0, x1, y0, spalla, punta, tipo="tondo", scavo=0):
        """Mezzo contorno disegnato e specchiato. tipo: tondo, punta, svizzero (orecchie in alto)."""
        c, l = (x0 + x1) / 2, (x1 - x0) / 2; t = np.linspace(0, 1, 60)
        su = [(c + l * q, y0 + scavo * np.sin(np.pi * q) * (1 if tipo != "svizzero" else 1.6)) for q in t]
        if tipo == "punta": giu = [(c + l, spalla), (c, punta)]
        elif tipo == "ovale": giu = [(c + l * np.cos(q * np.pi / 2), spalla + (punta - spalla) * np.sin(q * np.pi / 2)) for q in t]
        else: giu = [(c + l * (1 - q ** 2.4), spalla + (punta - spalla) * (1 - (1 - q) ** 1.55)) for q in t]
        d = su + giu; return s.poli(*d, *[(2 * c - x, y) for x, y in d[::-1]])

    def fig(s, nome, x, y, larga=None, alta=None, gradi=0, specchio=False):
        """La figura centrata in x, y."""
        q = figura(nome) if isinstance(nome, str) else nome
        if specchio: q = q.transpose(Image.FLIP_LEFT_RIGHT)
        k = Z * (larga / q.width if larga else alta / q.height); q = q.resize((round(q.width * k), round(q.height * k)), Image.LANCZOS)
        if gradi: q = q.rotate(gradi, Image.BICUBIC, expand=True)
        m, _ = s.vuota(); m.paste(q, (round(x * Z - q.width / 2), round(y * Z - q.height / 2))); return m

    def testo(s, t, x, y, larga, car="Oswald", alta=None, grasso=0):
        """Una riga larga quanto si vuole, centrata in x, y; alta: altezza delle lettere (le stira, poco)."""
        f = ImageFont.truetype(os.path.join(QUI, "caratteri", car + ".ttf"), 400); b = f.getbbox(t); q = Image.new("L", (b[2] - b[0] + 60, b[3] - b[1] + 60), 0)
        ImageDraw.Draw(q).text((30 - b[0], 30 - b[1]), t, font=f, fill=255)
        if grasso: q = Image.fromarray(nd.maximum_filter(np.asarray(q), grasso | 1))
        q = q.crop(q.getbbox()); w = round(larga * Z); h = round((alta or larga * q.height / q.width) * Z); q = q.resize((w, h), Image.LANCZOS); m, _ = s.vuota(); m.paste(q, (round(x * Z - w / 2), round(y * Z - h / 2))); return m

    def arco(s, t, cx, cy, r, px, car="Oswald", spazio=0, sotto=False, grasso=0, alto=None):
        """Lettere su un cerchio di raggio r (alla base delle lettere) o su un ovale (alto = l'altro raggio): in alto o, con sotto, in basso e dritte."""
        f = ImageFont.truetype(os.path.join(QUI, "caratteri", car + ".ttf"), px * Z); w = [f.getlength(c) / Z + spazio for c in t]; m, _ = s.vuota(); v = -1 if not sotto else 1; b = alto or r
        u = np.linspace(-np.pi * .8, np.pi * .8, 2001); x, y = cx + r * np.sin(u), cy + v * b * np.cos(u); l = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]; l -= l[1000]; a = -sum(w) / 2
        for c, q in zip(t, w):
            g = np.interp(a + q / 2, l, u); a += q; n = px * Z * 3; i = Image.new("L", (n, n), 0); ImageDraw.Draw(i).text((n / 2, n / 2), c, font=f, fill=255, anchor="ms")
            if grasso: i = Image.fromarray(nd.maximum_filter(np.asarray(i), grasso | 1))
            i = i.rotate(-np.degrees(np.arctan2(-v * b * np.sin(g), r * np.cos(g))), Image.BICUBIC); o = Image.new("L", m.size, 0)
            o.paste(i, (round((cx + r * np.sin(g)) * Z - n / 2), round((cy + v * b * np.cos(g)) * Z - n / 2))); m = ImageChops.lighter(m, o)
        return m

    # --- colore
    def metti(s, m, c, dentro=None):
        if dentro is not None: m = ImageChops.multiply(m, dentro)
        s.im.paste(tuple(c), (0, 0), m); s.a = ImageChops.lighter(s.a, m); return m

    def bordi(s, m, *strati):
        """strati: (larghezza, colore) dal contorno verso dentro; restituisce il campo che resta."""
        d = nd.distance_transform_edt(np.asarray(m) > 127) / Z; giu = 0; s.metti(m, strati[0][1])
        for i, (w, c) in enumerate(strati):
            giu += w; r = Image.fromarray((np.clip((d - giu) * Z + .5, 0, 1) * 255).astype(np.uint8))
            if i + 1 < len(strati): s.metti(r, strati[i + 1][1])
        return r

    def alone(s, m, w, c, dentro=None):
        """Un contorno attorno alla figura, poi la figura la si mette sopra."""
        b = m.getbbox(); g = round(w * Z) + 4; b = (max(0, b[0] - g), max(0, b[1] - g), min(m.width, b[2] + g), min(m.height, b[3] + g))   # solo li' attorno: tre volte piu' svelto
        d = nd.distance_transform_edt(np.asarray(m.crop(b)) < 128) / Z; o = Image.new("L", m.size, 0); o.paste(Image.fromarray((np.clip((w - d) * Z + .5, 0, 1) * 255).astype(np.uint8)), b[:2]); return s.metti(o, c, dentro)

    def stella(s, x, y, r, punte=5, k=.40, gira=0): return s.poli(*[(x + (r if i % 2 == 0 else r * k) * np.sin(i * np.pi / punte + gira), y - (r if i % 2 == 0 else r * k) * np.cos(i * np.pi / punte + gira)) for i in range(punte * 2)])

    def cartiglio(s, t, cx, cy, r, mezzo, alto, colore, ombra, filo, inchiostro, car="Oswald", px=None, spazio=6):
        """Il nastro curvo in basso col motto, con le code piegate. cx, cy, r: il cerchio (verso il basso) su cui corre."""
        a = np.linspace(-mezzo, mezzo, 60); p = lambda g, q: (cx + q * np.sin(g), cy + q * np.cos(g))
        for l in (-1, 1):
            g = [l * (mezzo - .05), l * (mezzo + .13)]; giu = 46; coda = s.poli(p(g[0], r - alto / 2 - giu), p(g[1], r - alto / 2 - giu), p(l * (mezzo + .085), r - giu), p(g[1], r + alto / 2 - giu), p(g[0], r + alto / 2 - giu)); s.alone(coda, 10, filo); s.metti(coda, ombra)
        n = s.poli(*[p(g, r - alto / 2) for g in a], *[p(g, r + alto / 2) for g in a[::-1]]); s.alone(n, 10, filo); s.metti(n, colore)
        px = px or round(alto * .78); s.metti(s.arco(t, cx, cy, r + px * .36, px, car, spazio, True), inchiostro)

    def onde(s, y, righe, campo, w=34, passo=200):
        x = np.linspace(0, W, 400)
        for i, c in enumerate(righe):
            yy = y + i * w * 1.9 + 20 * np.sin(x / passo * 2 * np.pi + i * 1.7); s.metti(s.poli(*zip(x, yy), (W, yy[-1] + w), *zip(x[::-1], (yy + w)[::-1])), c, campo)

    def finito(s): o = s.im.copy(); o.putalpha(s.a); return o.resize((W, H), Image.LANCZOS)


def pino(s, x, y, k, chioma, tronco, campo=None, radici=False):
    """Il pino marittimo a ombrello."""
    t = s.poli((x - 26 * k, y), (x - 15 * k, y - 300 * k), (x + 15 * k, y - 300 * k), (x + 26 * k, y)); s.metti(t, tronco, campo)
    for l in (-1, 1): s.metti(s.linea([(x, y - 210 * k), (x + l * 95 * k, y - 330 * k)], 20 * k), tronco, campo)
    if radici: [s.metti(s.linea([(x, y - 10 * k), (x + q * 50 * k, y + 30 * k), (x + q * 92 * k, y + (62 - 14 * abs(q)) * k)], 17 * k), tronco, campo) for q in (-1, -.35, .35, 1)]
    for dx, dy, a, b in ((-125, -345, 120, 62), (125, -345, 120, 62), (0, -365, 150, 72), (-62, -425, 125, 66), (70, -425, 120, 64), (0, -480, 88, 48)): s.metti(s.tondo(x + dx * k, y + dy * k, a * k, b * k), chioma, campo)


# ---- pezzi in comune
def scudetto(s, x0, x1, y0, punta, pancia=.10, cupola=50, q0=2.3):
    """Lo scudetto delle societa' di calcio: orlo alto appena arcuato, fianchi pieni che chiudono a punta."""
    c, l = (x0 + x1) / 2, (x1 - x0) / 2; q = np.linspace(0, 1, 90); su = [(c + l * t, y0 - cupola * (1 - t * t)) for t in np.linspace(0, 1, 30)]
    d = su + [(c + l * (1 - t ** q0) * (1 + pancia * np.sin(np.pi * t)), y0 + (punta - y0) * t) for t in q]; return s.poli(*d, *[(2 * c - x, y) for x, y in d[::-1]])


def curva(*p, n=90):
    """Una linea morbida per i punti dati."""
    from scipy.interpolate import CubicSpline
    p = np.array(p, float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; return [tuple(q) for q in CubicSpline(t, p)(np.linspace(0, t[-1], n))]


def muraria(s, x, y, w, colore, filo, campo=None):
    """La corona di citta': il giro di mura con le torri."""
    h = w * .2; m = [s.rett(x - w * .42, y - h, x + w * .42, y)] + [s.rett(x + k * w * .2 - w * .07, y - h * 1.75, x + k * w * .2 + w * .07, y - h * .8) for k in range(-2, 3)]
    m = functools.reduce(ImageChops.lighter, m); s.alone(m, max(5, w * .018), filo, campo); s.metti(m, colore, campo); s.metti(s.rett(x - w * .42, y - h * .42, x + w * .42, y - h * .30), filo, campo)
    for k in range(-2, 3): s.metti(s.rett(x + k * w * .2 - w * .014, y - h * 1.45, x + k * w * .2 + w * .014, y - h * 1.05), filo, campo)


def piena(m): return Image.fromarray((nd.binary_fill_holes(np.asarray(m) > 127) * 255).astype(np.uint8))
def unisci(*m): return functools.reduce(ImageChops.lighter, m)


def albero(s, x, y, k):
    """Il leccio a rami nudi e foglie, tutto di una tinta: rami che si dividono sempre uguali, con le radici."""
    caso = np.random.default_rng(11); m, d = s.vuota(); foglie = []
    def ramo(x, y, a, l, w, n):
        u, v = x + l * np.sin(a), y - l * np.cos(a); d.line([(x * Z, y * Z), (u * Z, v * Z)], fill=255, width=max(2, round(w * Z))); d.ellipse([(u - w / 2) * Z, (v - w / 2) * Z, (u + w / 2) * Z, (v + w / 2) * Z], fill=255)
        if n <= 2: foglie.append((u, v, a))
        if n: [ramo(u, v, a + g + caso.uniform(-.10, .10), l * caso.uniform(.70, .84), w * .66, n - 1) for g in ((-.52, .44) if n % 2 else (-.40, .06, .50))]
    d.polygon([(q * Z, r * Z) for q, r in ((x - 34 * k, y), (x - 20 * k, y - 250 * k), (x + 20 * k, y - 250 * k), (x + 34 * k, y))], fill=255)
    for a in (-.95, -.32, .30, .92): ramo(x, y - 225 * k, a, 128 * k, 27 * k, 5)
    for a in (-1.25, -.7, -.2, .25, .75, 1.3): u = np.linspace(0, 1, 12); d.line([((x + a * 130 * k * q) * Z, (y - 6 + 95 * k * q * (1.25 - abs(a) * .65) + 7 * np.sin(q * 9)) * Z) for q in u], fill=255, width=round(13 * k * Z), joint="curve")
    for u, v, a in foglie:
        for g in (-.9, 0, .9): c = (u + 17 * k * np.sin(a + g), v - 17 * k * np.cos(a + g)); d.polygon([((c[0] + 17 * k * np.cos(t) * np.sin(a + g) + 8.5 * k * np.sin(t) * np.cos(a + g)) * Z, (c[1] - 17 * k * np.cos(t) * np.cos(a + g) + 8.5 * k * np.sin(t) * np.sin(a + g)) * Z) for t in np.linspace(0, 6.3, 14)], fill=255)
    return m


# ---- le squadre
def galatina():
    """Bianconero con la stella e il tricolore di traverso; al posto dell'anno la civetta."""
    s = Stemma(); c = s.bordi(scudetto(s, 190, 1410, 110, 1850, .05, 20), (44, NERO), (0, BIANCO)); v = lambda y, w: s.poli((0, y + 900), (W, y - 300), (W, y - 300 + w), (0, y + 900 + w))
    s.metti(v(790, 82), (20, 130, 62), c); s.metti(v(912, 82), (204, 30, 40), c)
    s.metti(s.rett(0, 0, W, 372), NERO, c); s.metti(s.testo("GALATINA FC", 800, 240, 1040, "Oswald", 178, 9), BIANCO)
    s.metti(s.stella(520, 690, 235), NERO, c); u = s.fig("civetta", 925, 1290, alta=330); p = piena(u); s.alone(p, 20, BIANCO, c); s.metti(p, BIANCO, c); s.metti(u, NERO, c)
    return s.finito()


def lecce():
    """Blu e oro: l'albero e la lupa, che qui ulula."""
    s = Stemma(); blu, o = (16, 36, 84), (212, 170, 104); c = s.bordi(scudetto(s, 190, 1410, 110, 1860, .05, 26), (22, o), (10, blu), (8, o), (0, blu))
    s.metti(s.testo("LUPI", 800, 236, 330, "Cinzel", 118, 9), o); s.metti(s.testo("LECCE", 800, 436, 880, "Cinzel", 196, 13), o)
    for y, q in ((585, (246, 206, 40)), (611, (200, 26, 38))): [s.metti(s.rett(x[0], y, x[1], y + 26), q, c) for x in ((0, 690), (910, W))]
    s.metti(albero(s, 800, 1455, 1.1), o, c); t = s.stella(800, 611, 52); s.alone(t, 14, blu, c); s.metti(t, o, c)
    l = s.fig("lupa", 690, 1440, alta=235); s.alone(l, 16, blu, c); s.metti(l, o, c); return s.finito()


def gallipoli():
    """Giallo e rosso, il gallo d'oro col nastro del motto."""
    s = Stemma(); r, g, n, o = (214, 34, 38), (252, 222, 44), (40, 26, 14), (176, 128, 50); c = s.bordi(scudetto(s, 170, 1430, 150, 1850, .09, 36), (30, o), (0, g)); s.metti(s.rett(800, 0, W, H), r, c)
    s.metti(s.testo("GALLIPOLI", 800, 318, 940, "Montserrat", 138, 23), n); s.metti(s.testo("MARE", 800, 462, 330, "Montserrat", 80, 15), n)
    f = s.fig("gallo", 815, 985, alta=830); p = piena(f); s.alone(p, 14, n, c); s.metti(p, n, c); s.metti(f, (206, 152, 62), c)
    a = curva((330, 830), (420, 900), (440, 1060), (520, 1230), (690, 1375), (860, 1415), (1020, 1375), (1110, 1285)); n_ = s.linea(a, 118, False); s.alone(n_, 11, n, c); s.metti(n_, BIANCO, c)
    for (x, y), q in ((a[0], -1), (a[-1], 1)): k = s.poli(*((x - 52, y + 32), (x + 62, y - 42), (x + 20, y - 130), (x - 30, y - 70), (x - 110, y - 90)) if q < 0 else ((x - 40, y - 46), (x + 30, y + 52), (x + 130, y + 30), (x + 78, y - 26), (x + 96, y - 110))); s.alone(k, 11, n, c); s.metti(k, (150, 150, 150) if q > 0 else n, c)
    s.metti(s.arco("SEMPER AD MARE", 812, 905, 532, 66, "Cinzel", 2, True, 5), n); return s.finito()


def nardo():
    """Granata e argento: il profilo della citta' e il toro che carica."""
    s = Stemma(); g, su, sc, ar = (104, 24, 28), (150, 34, 38), (70, 14, 18), (188, 190, 194); c = s.bordi(scudetto(s, 190, 1410, 150, 1850, .07, 40), (30, ar), (10, (120, 122, 126)), (0, su))
    casa = [(0, 1010), (230, 1010), (230, 905), (300, 905), (300, 960), (380, 960), (380, 690), (404, 690), (404, 600), (430, 540), (456, 600), (456, 690), (480, 690), (480, 900), (590, 900), (590, 850), (640, 790), (690, 850), (690, 930), (800, 930), (800, 880), (900, 880), (900, 930), (1010, 930), (1010, 760), (1040, 760), (1040, 690), (1080, 640), (1120, 690), (1120, 760), (1150, 760), (1150, 900), (1260, 900), (1260, 980), (W, 980), (W, H), (0, H)]
    s.metti(s.poli(*casa), g, c); s.metti(s.poli((0, 1290), (560, 1230), (1000, 1270), (W, 1180), (W, H), (0, H)), sc, c)
    s.metti(s.testo("Nardò", 800, 395, 760, "Comfortaa-Bold", 270, 13), ar); q = figura("toro"); corna = Image.new("L", q.size, 0); z = (0, round(q.height * .24), round(q.width * .145), round(q.height * .435)); corna.paste(q.crop(z), z[:2]); t = s.fig("toro", 800, 1005, larga=800, gradi=5, specchio=True); s.alone(t, 14, sc, c); s.metti(t, (214, 72, 66), c)
    s.metti(t, (164, 40, 42), ImageChops.multiply(c, ImageChops.subtract(t, ImageChops.offset(t, 14 * Z, -34 * Z)))); s.metti(s.fig(corna, 800, 1005, larga=800, gradi=5, specchio=True), (232, 226, 214), c); s.metti(s.testo("GRANATA", 800, 1462, 420, "Comfortaa-Bold", 80, 9), ar); return s.finito()


def maglie():
    """Rosso a righe coi tre anelli d'oro; sopra, la rondine."""
    s = Stemma(); r, sc, o = (178, 26, 32), (140, 16, 24), (246, 190, 48); cy = 1200
    u = s.fig("rondine", 800, 340, alta=600, gradi=14); s.alone(u, 30, NERO); s.metti(u, BIANCO)
    c = s.bordi(s.scudo(290, 1310, 680, 1320, 1870, "tondo", -30), (40, NERO), (12, o), (0, r)); [s.metti(s.rett(410 + k * 170, 0, 410 + k * 170 + 85, H), sc, c) for k in range(6)]
    P = [(800, cy - 130), (665, cy + 105), (935, cy + 105)]; R, w = 180, 50
    def anello(x, y, a0, a1, e=0):
        m = ImageChops.subtract(s.tondo(x, y, R + (w + e) / 2), s.tondo(x, y, R - (w + e) / 2)); return m if a1 - a0 > 6 else ImageChops.multiply(m, s.poli((x, y), *[(x + 400 * np.cos(q), y + 400 * np.sin(q)) for q in np.linspace(a0, a1, 12)]))
    for x, y in P: s.metti(anello(x, y, 0, 2 * np.pi, 24), NERO, c); s.metti(anello(x, y, 0, 2 * np.pi), o, c)
    for i in range(3):                                   # ognuno passa sopra al seguente in un incrocio e sotto nell'altro
        (x, y), (u_, v) = P[i], P[(i + 1) % 3]; l = np.hypot(u_ - x, v - y); b = np.arctan2(v - y, u_ - x) + np.arccos(l / 2 / R); s.metti(anello(x, y, b - .30, b + .30, 24), NERO, c); s.metti(anello(x, y, b - .38, b + .38), o, c)
    s.metti(s.rett(0, 700, W, 838), NERO, c); s.metti(s.testo("MAGLIE SPORT", 800, 772, 820, "Oswald", 92, 7), o); s.metti(s.stella(800, 1640, 62), o); return s.finito()


def otranto():
    """Azzurro a strisce, corona, nastro col nome e due serpenti ai lati; dentro, la torre."""
    s = Stemma(); b, a, n, o = (28, 92, 158), (120, 186, 226), (14, 30, 66), (240, 180, 56)
    for l in (-1, 1):
        p = lambda *q: [(800 + l * (x - 800), y) for x, y in q]; corpo = curva(*p((860, 1690), (1100, 1740), (1320, 1650), (1380, 1470), (1310, 1300), (1260, 1130), (1310, 970), (1320, 830), (1270, 710), (1330, 620), (1420, 610)), n=160); m = s.linea(corpo, 74); s.alone(m, 15, n); s.metti(m, b)
        for i in range(8, 150, 7): s.metti(s.tondo(*corpo[i], 13), a)
        t = s.poli(*p(*curva((1380, 560), (1450, 545), (1530, 600), (1565, 640), (1510, 668), (1440, 676), (1380, 655)))); k = [s.linea(p((1560, 640), (1592, 652)), 9), s.linea(p((1540, 655), (1572, 690)), 9)]
        for q in k: s.metti(q, (200, 40, 44))
        s.alone(t, 14, n); s.metti(t, b); s.metti(s.tondo(*p((1478, 598))[0], 17), BIANCO); s.metti(s.tondo(*p((1484, 598))[0], 8), n); s.metti(s.linea(p((1450, 640), (1552, 642)), 7), n)
    c = s.bordi(s.scudo(400, 1200, 500, 1250, 1800, "tondo", -30), (16, n), (26, BIANCO), (14, n), (0, a)); [s.metti(s.rett(456 + k * 172, 0, 456 + k * 172 + 86, H), BIANCO, c) for k in range(5)]
    k = s.fig("corona", 800, 300, larga=540); k = unisci(k, s.rett(560, 395, 1040, 440)); s.alone(k, 15, n); s.metti(k, o)
    torre = unisci(s.poli((680, 1120), (712, 690), (888, 690), (920, 1120)), s.rett(684, 620, 916, 700), *[s.rett(684 + q * 88, 570, 684 + q * 88 + 56, 640) for q in range(3)]); s.alone(torre, 13, n, c); s.metti(torre, b, c); s.metti(s.rett(770, 770, 830, 880, 30), a, c); s.metti(s.rett(684, 696, 916, 708), n, c)
    s.onde(1400, (b, BIANCO, b, b, b, b, b), c, 46, 190)
    for l in (-1, 1): q = s.poli(*[(800 + l * (x - 800), y) for x, y in ((1180, 1120), (1450, 1060), (1390, 1160), (1470, 1270), (1180, 1300))]); s.alone(q, 13, n); s.metti(q, (18, 62, 116))
    x = np.linspace(-1, 1, 50); f = lambda y: [(800 + 490 * u, y - 62 * (1 - u * u)) for u in x]; q = s.poli(*f(1150), *f(1352)[::-1]); s.alone(q, 14, n); s.metti(q, b)
    s.metti(s.arco("OTRANTO EST", 800, 3120, 1902, 146, "Oswald", 7, False, 9), BIANCO); return s.finito()


def tricase():
    """Tondo rossoblu' col nome nell'anello; in mezzo case, pino e stella."""
    s = Stemma(); b, r, v = (24, 104, 170), (206, 36, 46), (40, 146, 74); cy = 950; c = s.bordi(s.tondo(800, cy, 770), (26, b), (22, r), (212, BIANCO), (16, b), (0, (206, 230, 244)))
    s.metti(s.arco("TRICASE", 800, cy, 566, 176, "Overpass", 46, grasso=27), r); s.metti(s.arco("CALCIO", 800, cy, 694, 150, "Overpass", 34, True, 21), b)
    for l in (-1, 1): s.metti(s.stella(800 + l * 622, cy + 60, 44), b)
    i = s.bordi(s.scudo(520, 1080, 610, 1010, 1330, "tondo"), (18, BIANCO), (0, r)); s.metti(s.rett(800, 0, W, H), b, i); s.metti(s.poli((0, 1180), (800, 1120), (W, 1200), (W, H), (0, H)), v, i)
    for x, h in ((752, 730), (668, 800), (584, 870)): m = unisci(s.rett(x - 39, h, x + 39, 1160), s.poli((x - 39, h), (x, h - 52), (x + 39, h))); s.alone(m, 9, r, i); s.metti(m, BIANCO, i); s.metti(s.rett(x - 12, h + 40, x + 12, h + 84), r, i)
    pino(s, 935, 1190, .66, v, (120, 74, 42), i); s.metti(s.stella(935, 745, 50), BIANCO, i); return s.finito()


def copertino():
    """Ovale rossoverde a strisce, la fascia bianca col nome, il pino fra C e P nello scudetto."""
    s = Stemma(); v, r, o = (18, 112, 62), (200, 32, 42), (196, 132, 70); cy = 950; c = s.bordi(s.tondo(800, cy, 620, 890), (30, o), (16, BIANCO), (0, v)); [s.metti(s.rett(800 + k * 260 - 65, 0, 800 + k * 260 + 65, H), r, c) for k in range(-3, 4)]
    x = np.linspace(-1, 1, 50); f = lambda y: [(800 + 640 * u, y - 90 * (1 - u * u)) for u in x]; q = s.poli(*f(590), *f(880)[::-1]); s.alone(q, 18, o, c); s.metti(q, BIANCO, c)
    s.metti(s.arco("COPERTINO", 800, 3070, 2312, 196, "Oswald", 9, False, 11), NERO); s.metti(s.arco("CALCIO", 800, 2650, 2200, 150, "Oswald", 14, False, 9), BIANCO)
    a = s.fig("alloro", 800, 1385, larga=600); s.alone(a, 9, (8, 52, 28), c); s.metti(a, BIANCO, c); i = s.bordi(s.scudo(640, 960, 1120, 1420, 1610, "tondo"), (12, (8, 52, 28)), (12, BIANCO), (0, (244, 206, 72)))
    pino(s, 800, 1500, .62, v, (104, 62, 34), i, True); [s.metti(s.testo(t, x_, 1400, 52, "Cinzel", 78, 11), NERO) for t, x_ in (("C", 706), ("P", 894))]; muraria(s, 800, 1094, 330, BIANCO, (8, 52, 28), c); return s.finito()


def soleto():
    """Nero e oro col bordo scritto; la guglia sulle strisce giallorosse e il sole dietro."""
    s = Stemma(); r, g, o, t, sc = (204, 36, 36), (250, 200, 44), (226, 170, 52), (196, 116, 52), (96, 48, 20); c = s.bordi(scudetto(s, 210, 1390, 160, 1850, .12, 130), (20, o), (12, NERO), (10, o), (0, NERO))
    arco = unisci(s.tondo(800, 800, 385), s.rett(415, 800, 1185, 1240)); i = s.bordi(arco, (16, o), (0, g)); [s.metti(s.rett(800 + k * 196 - 49, 0, 800 + k * 196 + 49, H), r, i) for k in range(-3, 4)]
    s.metti(s.tondo(800, 800, 240), g, i); [s.metti(s.poli((800 + 255 * np.sin(q - .07), 800 - 255 * np.cos(q - .07)), (800 + 360 * np.sin(q), 800 - 360 * np.cos(q)), (800 + 255 * np.sin(q + .07), 800 - 255 * np.cos(q + .07))), g, i) for q in np.arange(-1.9, 2, .27)]
    piani = [(150, 1240, 1060), (132, 1060, 890), (116, 890, 735), (98, 735, 615)]; g_ = [s.poli((800 - w, y), (800 - w + 6, z), (800 + w - 6, z), (800 + w, y)) for w, y, z in piani] + [s.rett(800 - w - 16, z - 10, 800 + w + 16, z + 14) for w, _, z in piani]
    cupola = [s.poli((716, 612), (730, 560), (764, 500), (784, 440), (800, 410), (816, 440), (836, 500), (870, 560), (884, 612)), s.linea([(800, 420), (800, 372)], 9), s.linea([(784, 390), (816, 390)], 8)]; m = unisci(*g_, *cupola); s.alone(m, 12, sc, i); s.metti(m, t, i)
    for w, y, z in piani:
        s.metti(s.rett(800 - w - 16, z + 12, 800 + w + 16, z + 19), sc, i); h = (y - z) * .56
        for l in (-1, 1): s.metti(unisci(s.rett(800 + l * w * .42 - w * .2, y - h, 800 + l * w * .42 + w * .2, y - 22), s.tondo(800 + l * w * .42, y - h, w * .2)), sc, i)
    for x in (-34, 0, 34): s.metti(s.linea([(800 + x * .35, 470), (800 + x, 600)], 6), sc, i)
    f = s.rett(0, 1240, W, 1470); s.metti(f, NERO, c); s.metti(s.rett(0, 1232, W, 1244), o, c); s.metti(s.testo("SOLETO", 800, 1356, 560, "Oswald", 156, 11), BIANCO)
    for k in range(-4, 5): s.metti(s.rett(800 + k * 98 - 49, 1482, 800 + k * 98 + 49, H), r if k % 2 == 0 else g, c)
    s.metti(s.arco("CALCIO", 800, 800, 424, 112, "Oswald", 50, False, 7), g); return s.finito()


def cutrofiano():
    """Biancazzurro: il palo bianco in mezzo col cavaliere dal mantello rosso."""
    s = Stemma(); b, sc, ca = (20, 74, 166), (10, 34, 84), (126, 74, 40); c = s.bordi(s.scudo(180, 1420, 90, 1150, 1850, "tondo"), (40, b), (26, BIANCO), (0, b)); s.metti(s.rett(480, 0, 1120, H), BIANCO, c)
    s.metti(s.rett(0, 0, W, 470), b, c); s.metti(s.rett(0, 470, W, 492), BIANCO, c); s.metti(s.testo("CALCIO", 800, 210, 300, "ArchivoBlack", 66), BIANCO); s.metti(s.testo("CUTROFIANO", 800, 352, 1020, "ArchivoBlack", 150), BIANCO)
    K = .74; T = lambda *p: [(800 + (x - 800) * K, 985 + (y - 790) * K) for x, y in p]; f = s.fig("cavaliere", *T((790, 790))[0], larga=850 * K); s.metti(s.tondo(800, 1420, 330, 140), (72, 150, 70), c); s.metti(s.rett(0, 1420, W, H), BIANCO, ImageChops.multiply(c, s.rett(480, 0, 1120, H)))
    asta = s.linea(T((878, 870), (968, 320)), 15); drappo = s.poli(*T((970, 320), (1230, 350), (1150, 400), (1222, 466), (946, 452))); manto = s.poli(*T((800, 495), (690, 520), (560, 630), (420, 680), (500, 740), (470, 800), (640, 780), (760, 710))); piume = s.poli(*T((800, 380), (770, 338), (700, 330), (650, 380), (640, 450), (690, 410), (740, 408)))
    cav = s.poli(*T((700, 360), (1010, 360), (990, 560), (880, 660), (880, 770), (740, 780), (745, 640), (700, 600)))
    for m in (asta, drappo, manto, piume, piena(f)): s.alone(m, 11, sc)
    s.metti(asta, (196, 152, 60)); s.metti(drappo, b); [s.metti(q, (204, 36, 40)) for q in (manto, piume)]; s.metti(f, ca); s.metti(f, (222, 226, 234), cav)
    p = s.tondo(800, 1545, 105); i = s.bordi(p, (11, sc), (0, BIANCO)); s.metti(s.stella(800, 1545, 46, 5, .81), sc, i)
    for k in range(5): q = k * 2 * np.pi / 5; s.metti(s.linea([(800 + 38 * np.sin(q), 1545 - 38 * np.cos(q)), (800 + 76 * np.sin(q), 1545 - 76 * np.cos(q))], 8), sc, i); s.metti(s.stella(800 + 97 * np.sin(q), 1545 - 97 * np.cos(q), 34, 5, .81, np.pi), sc, i)
    return s.finito()


SQUADRE = {f.__name__: f for f in (galatina, lecce, gallipoli, nardo, maglie, otranto, tricase, copertino, soleto, cutrofiano)}

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    os.makedirs(sys.argv[1], exist_ok=True)
    for k in sys.argv[2:] or SQUADRE: SQUADRE[k]().save(os.path.join(sys.argv[1], k + ".png"), optimize=True); print("fatto", k)
