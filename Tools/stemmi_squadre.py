#!/usr/bin/env python3
"""
Gli stemmi delle dieci squadre inventate di SalentoBet (SalentoActivities.s_teams), per le maglie e per chi li vorra' sui tabelloni.

    python3 Tools/stemmi_squadre.py <cartella> [squadra ...]      # un PNG trasparente da 1600 x 1900 per squadra

  Devono RICORDARE gli stemmi veri (utente, gennaio 2027: "falli che ricordino i loghi veri"): lo stesso soggetto, preso dallo stemma della
  citta' o dal simbolo della squadra, ma disegnato da zero, col nome e i colori che la squadra ha nel gioco. Mai ricalcare il logo vero.
  Lecce la lupa sotto il leccio, Gallipoli il gallo col motto latino, Nardo' il toro incoronato sulla fonte, Galatina la civetta con le chiavi
  e la stella, Maglie i tre anelli intrecciati, Otranto la torre col serpente, Tricase le tre case, il pino e la stella, Copertino il pino fra
  C e P, Soleto il sole, Cutrofiano il cavaliere.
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
        d = nd.distance_transform_edt(np.asarray(m) < 128) / Z; return s.metti(Image.fromarray((np.clip((w - d) * Z + .5, 0, 1) * 255).astype(np.uint8)), c, dentro)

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


# ---- le squadre
def galatina():
    """Civetta, chiavi di San Pietro e la stella sopra lo scudo."""
    s = Stemma(); r, scuro = (196, 28, 42), (112, 12, 26); st = s.stella(800, 165, 150); s.alone(st, 16, scuro); s.metti(st, ORO)
    c = s.bordi(s.scudo(190, 1410, 330, 1150, 1850, scavo=-46), (22, scuro), (34, BIANCO), (12, scuro), (0, r))
    capo = s.metti(s.rett(0, 300, W, 640), BIANCO, c); s.metti(s.rett(0, 628, W, 646), scuro, c); s.metti(s.testo("GALATINA", 800, 508, 960, "Oswald", 178, 9), r)
    for l in (1, -1):                                     # le chiavi in croce: anello a trifoglio in basso, ingegno in alto verso fuori
        a = .66; p = lambda u, v, l=l: (800 + l * (u * np.cos(a) + v * np.sin(a)), 1120 - v * np.cos(a) + u * np.sin(a)); q = lambda u0, v0, u1, v1: s.poli(p(u0, v0), p(u1, v0), p(u1, v1), p(u0, v1))
        k = [q(-27, -330, 27, 560), q(0, 400, 150, 545), q(-48, 330, 48, 362), q(-48, -262, 48, -230)] + [s.tondo(*p(u, v), 76) for u, v in ((-82, -372), (82, -372), (0, -470))]; k = functools.reduce(ImageChops.lighter, k)
        for f in [q(64, 452, 152, 492)] + [s.tondo(*p(u, v), 33) for u, v in ((-82, -372), (82, -372), (0, -470))]: k = ImageChops.subtract(k, f)
        s.alone(k, 13, scuro, c); s.metti(k, ORO, c)
    u = s.fig("civetta", 800, 1110, alta=610); p = nd.binary_fill_holes(np.asarray(u) > 127); p = Image.fromarray((p * 255).astype(np.uint8)); s.alone(p, 20, scuro, c); s.metti(p, scuro, c); s.metti(u, BIANCO, c)
    s.metti(s.testo("FC", 800, 1655, 150, "Oswald", 130, 9), BIANCO); return s.finito()


def lecce():
    """La lupa sotto il leccio, le strisce giallorosse."""
    s = Stemma(); r, g, blu = (200, 26, 38), (248, 206, 40), (20, 36, 84)
    c = s.bordi(s.scudo(170, 1430, 60, 1000, 1840, scavo=-40), (26, blu), (26, g), (14, blu), (0, g))
    for k in range(4): s.metti(s.rett(292 + k * 290, 0, 292 + k * 290 + 145, H), r, c)
    s.metti(s.rett(0, 0, W, 372), blu, c); s.metti(s.rett(0, 372, W, 396), g, c); s.metti(s.testo("LUPI LECCE", 800, 238, 1010, "Oswald", 168, 9), g)
    t = s.tondo(800, 1020, 490); i = s.bordi(t, (20, blu), (14, g), (12, blu), (0, BIANCO))
    s.metti(s.poli((742, 960), (858, 960), (872, 1180), (930, 1390), (670, 1390), (728, 1180)), (92, 58, 34), i)
    for l in (-1, 1): s.metti(s.linea([(800 + l * 20, 1060), (800 + l * 150, 930)], 44), (92, 58, 34), i)
    for x, y, q in ((-235, 860, 130), (235, 860, 130), (-120, 760, 150), (120, 750, 150), (0, 690, 130), (0, 880, 150), (-300, 945, 70), (300, 945, 70)): s.metti(s.tondo(800 + x, y, q), (28, 96, 52), i)
    for x, y, q in ((-215, 830, 74), (150, 715, 84), (-60, 720, 78), (250, 850, 62), (10, 860, 78)): s.metti(ImageChops.subtract(s.tondo(800 + x, y, q), s.tondo(800 + x + 16, y + 22, q)), (74, 150, 84), i)
    s.metti(s.tondo(800, 1790, 760, 420), (52, 126, 62), i); l = s.fig("lupa", 782, 1245, larga=670); s.alone(l, 15, BIANCO, i); s.metti(l, NERO, i); return s.finito()


def gallipoli():
    """Il gallo incoronato sul giallorosso, il mare e il motto."""
    s = Stemma(); r, g, n = (206, 40, 36), (246, 200, 40), (52, 12, 16)
    c = s.bordi(s.scudo(200, 1400, 60, 1150, 1760, "svizzero", 34), (24, n), (22, BIANCO), (12, n), (0, g)); s.metti(s.rett(800, 0, W, H), r, c)
    s.onde(1330, ((24, 84, 150), BIANCO, (24, 84, 150), BIANCO, (24, 84, 150), (24, 84, 150), (24, 84, 150)), c)
    s.metti(s.rett(0, 0, W, 375), n, c); s.metti(s.testo("GALLIPOLI", 800, 262, 900, "Antonio-Bold", 138), BIANCO)
    f = s.fig("gallo", 790, 900, alta=860); p = Image.fromarray((nd.binary_fill_holes(np.asarray(f) > 127) * 255).astype(np.uint8)); s.alone(p, 18, n, c); s.metti(p, n, c); s.metti(f, BIANCO, c)
    s.cartiglio("SEMPER AD MARE", 800, 380, 1240, .46, 150, g, (196, 140, 20), n, n, "Cinzel", 104, 5); return s.finito()


def nardo():
    """Il toro con la corona e la zampa sulla fonte."""
    s = Stemma(); g, scuro = (122, 20, 42), (62, 6, 20)
    c = s.bordi(s.scudo(170, 1430, 130, 1000, 1850, "ovale"), (24, scuro), (34, BIANCO), (12, scuro), (0, g))
    s.metti(s.tondo(800, 2080, 1150, 900), scuro, c)
    for k, (w, h) in enumerate(((170, 190), (105, 250), (45, 285))): [s.metti(s.linea([(440 + q * w * np.sin(u * np.pi / 2), 1330 - h * np.sin(u * np.pi * .72)) for u in np.linspace(0, 1, 30)], 17), (150, 204, 232), c) for q in (-1, 1)]
    s.metti(s.tondo(440, 1345, 205, 34), (150, 204, 232), c)
    t = s.fig("toro", 850, 950, larga=920); s.alone(t, 14, scuro, c); s.metti(t, BIANCO, c)
    k = s.fig("corona", 528, 738, larga=185, gradi=12); s.alone(k, 9, scuro, c); s.metti(k, ORO, c)
    s.metti(s.testo("NARDÒ", 800, 408, 720, "Graduate-Regular", 250, 11), BIANCO); s.metti(s.testo("GRANATA", 800, 1545, 560, "Graduate-Regular", 118, 7), ORO); return s.finito()


def maglie():
    """I tre anelli intrecciati, le maglie della catena."""
    s = Stemma(); a, n = (40, 142, 212), (18, 38, 78); cy = 950
    c = s.bordi(s.tondo(800, cy, 760), (20, n), (22, BIANCO), (190, n), (14, BIANCO), (0, a))
    for k in range(7): s.metti(s.rett(330 + k * 145, 0, 330 + k * 145 + 72, H), (96, 176, 228), c)
    P = [(800, cy - 130), (645, cy + 135), (955, cy + 135)]; R, w = 205, 62
    def anello(x, y, a0, a1, e=0):
        m = ImageChops.subtract(s.tondo(x, y, R + (w + e) / 2), s.tondo(x, y, R - (w + e) / 2))
        return m if a1 - a0 > 6 else ImageChops.multiply(m, s.poli((x, y), *[(x + 400 * np.cos(q), y + 400 * np.sin(q)) for q in np.linspace(a0, a1, 12)]))
    for x, y in P: s.metti(anello(x, y, 0, 2 * np.pi, 26), n, c); s.metti(anello(x, y, 0, 2 * np.pi), (232, 234, 238), c)
    for i in range(3):                                   # ognuno passa sopra al seguente in un incrocio e sotto nell'altro
        (x, y), (u, v) = P[i], P[(i + 1) % 3]; dx, dy = u - x, v - y; l = np.hypot(dx, dy); b = np.arctan2(dy, dx) + np.arccos(l / 2 / R); s.metti(anello(x, y, b - .30, b + .30, 26), n, c); s.metti(anello(x, y, b - .36, b + .36), (232, 234, 238), c)
    s.metti(s.arco("MAGLIE", 800, cy, 568, 168, "Overpass", 44, grasso=15), BIANCO); s.metti(s.arco("SPORT", 800, cy, 684, 148, "Overpass", 44, True, 13), (126, 200, 244))
    for l in (-1, 1): s.metti(s.stella(800 + l * 620, cy + 30, 52), BIANCO)
    return s.finito()


def otranto():
    """La torre col serpente, il mare e il sole che nasce a est."""
    s = Stemma(); b, g, n = (22, 66, 158), (250, 212, 54), (12, 26, 70)
    c = s.bordi(s.scudo(210, 1390, 60, 1190, 1850, "punta", -30), (24, n), (30, g), (12, n), (0, b))
    for k in range(20): q = k * np.pi / 10; s.metti(s.poli((800, 1180), (800 + 1400 * np.cos(q - .075), 1180 + 1400 * np.sin(q - .075)), (800 + 1400 * np.cos(q + .075), 1180 + 1400 * np.sin(q + .075))), (40, 96, 196), c)
    s.metti(s.tondo(800, 1190, 400), g, c); s.metti(s.rett(0, 1225, W, H), (18, 48, 122), c); s.onde(1262, (BIANCO, (96, 156, 226), BIANCO, (96, 156, 226), BIANCO), c, 24, 170)
    s.metti(s.rett(0, 0, W, 350), n, c); s.metti(s.testo("OTRANTO EST", 800, 226, 960, "Antonio-Bold", 150), g); pietra, buio = (236, 228, 208), (150, 138, 118)
    def serpe(u): return 800 - 250 * np.cos(u), 1290 - 92 * u / np.pi * 1.45
    def spira(a, z): return [serpe(u) for u in np.linspace(a, z, 40)]
    def striscia(p, w=66): m = s.linea(p, w + 26); s.metti(m, n, c); s.metti(s.linea(p, w), (64, 158, 74), c)
    for k in range(2): striscia(spira(np.pi * (2 * k + 1), np.pi * (2 * k + 2)))
    striscia([(1050, 620), (1010, 575), (900, 540), (700, 520), (620, 520)]); t = s.poli((610, 1330), (652, 640), (948, 640), (990, 1330)); cima = s.rett(618, 560, 982, 660); merli = [s.rett(618 + k * 103, 490, 618 + k * 103 + 55, 590) for k in range(4)]; tutto = functools.reduce(ImageChops.lighter, [t, cima] + merli)
    s.alone(tutto, 13, n, c); s.metti(tutto, pietra, c); s.metti(s.rett(618, 650, 982, 664), buio, c); s.metti(s.rett(760, 740, 840, 870, 40), n, c)
    for y, x in ((720, 690), (800, 880), (930, 700), (990, 900), (1110, 690), (1200, 890)): s.metti(s.rett(x - 34, y, x + 34, y + 13), buio, c)
    for k in range(3): striscia(spira(np.pi * 2 * k, np.pi * (2 * k + 1)))
    striscia([(440 + 200 * u, 462 + 62 * u + 20 * np.sin(u * 2 * np.pi)) for u in np.linspace(0, 1, 30)], 60)
    h = s.poli((470, 405), (400, 400), (318, 440), (306, 468), (400, 508), (478, 504)); s.alone(h, 12, n, c); s.metti(h, (64, 158, 74), c); s.metti(s.tondo(402, 440, 13), n, c)
    return s.finito()


def tricase():
    """Partito: le tre case da una parte, il pino e la stella dall'altra."""
    s = Stemma(); a, n = (234, 112, 24), (26, 26, 30)
    c = s.bordi(s.scudo(190, 1410, 70, 1180, 1830, scavo=-34), (24, n), (30, BIANCO), (12, n), (0, a)); s.metti(s.rett(800, 0, W, H), n, c)
    s.metti(s.rett(0, 0, W, 400), BIANCO, c); s.metti(s.rett(0, 400, W, 418), n, c); s.metti(s.testo("TRICASE", 800, 262, 900, "ArchivoBlack", 170), n)
    def casa(x, y, w, h):
        corpo = s.rett(x - w / 2, y - h, x + w / 2, y); tetto = s.poli((x - w / 2 - 34, y - h), (x, y - h - w * .42), (x + w / 2 + 34, y - h)); u = ImageChops.lighter(corpo, tetto); s.alone(u, 13, n, c); s.metti(corpo, BIANCO, c); s.metti(tetto, (150, 40, 24), c)
        s.metti(s.rett(x - 24, y - 96, x + 24, y), n, c); [s.metti(s.rett(x + q * w * .28 - 18, y - h + 40, x + q * w * .28 + 18, y - h + 88), n, c) for q in (-1, 1)]
    casa(560, 830, 210, 190); casa(445, 1120, 190, 190); casa(670, 1180, 196, 200); s.metti(s.poli((0, 1180), (800, 1180), (800, H), (0, H)), (176, 74, 10), c)
    s.metti(s.rett(800, 1180, W, H), (52, 52, 58), c); pino(s, 1085, 1190, 1.02, (58, 150, 78), (176, 112, 62), c); s.metti(s.stella(1085, 560, 82), BIANCO, c)
    s.metti(s.rett(792, 418, 808, H), BIANCO, c); p = s.tondo(800, 1440, 150); i = s.bordi(p, (14, n), (0, BIANCO)); s.metti(s.stella(800, 1440, 66, 5, .81), n, i)
    for k in range(5): q = k * 2 * np.pi / 5; s.metti(s.linea([(800 + 55 * np.sin(q), 1440 - 55 * np.cos(q)), (800 + 108 * np.sin(q), 1440 - 108 * np.cos(q))], 11), n, i); s.metti(s.stella(800 + 138 * np.sin(q), 1440 - 138 * np.cos(q), 48, 5, .81, np.pi), n, i)
    return s.finito()


def copertino():
    """Il pino sradicato fra la C e la P, sull'oro; attorno il biancoverde."""
    s = Stemma(); v, sc = (20, 118, 60), (8, 56, 30); cy = 950
    c = s.bordi(s.tondo(800, cy, 700, 860), (22, sc), (22, BIANCO), (170, v), (16, BIANCO), (12, sc), (0, (244, 202, 66)))
    for k in range(-4, 5):
        if k % 2: s.metti(s.rett(800 + k * 92 - 46, 1290, 800 + k * 92 + 46, H), BIANCO, c)
        else: s.metti(s.rett(800 + k * 92 - 46, 1290, 800 + k * 92 + 46, H), v, c)
    s.metti(s.rett(0, 1280, W, 1296), sc, c); pino(s, 800, 1170, 1.25, v, (104, 62, 34), c, True)
    for t, x in (("C", 480), ("P", 1120)): s.metti(s.testo(t, x, 1010, 118, "Cinzel", 170, 21), sc)
    s.metti(s.arco("COPERTINO", 800, cy, 536, 128, "Overpass", 30, grasso=13, alto=694), BIANCO); return s.finito()


def soleto():
    """Il sole raggiato, coi raggi che escono dal tondo."""
    s = Stemma(); v, sc, g = (112, 42, 142), (52, 14, 74), (248, 200, 52); cy = 950; raggi = []
    for k in range(24):
        q = k * np.pi / 12; p = lambda r, w, e=0: (800 + r * np.sin(q) + w * np.cos(q), cy - r * np.cos(q) + w * np.sin(q))
        if k % 2 == 0: raggi.append(s.poli(p(560, -72), p(780, 0), p(560, 72)))
        else: u = np.linspace(0, 1, 20); raggi.append(s.poli(*[p(560 + 190 * x, 20 * np.sin(x * 2 * np.pi) - 44 * (1 - x)) for x in u], *[p(560 + 190 * x, 20 * np.sin(x * 2 * np.pi) + 44 * (1 - x)) for x in u[::-1]]))
    r = functools.reduce(ImageChops.lighter, raggi); s.alone(r, 20, sc); s.metti(r, g)
    c = s.bordi(s.tondo(800, cy, 625), (18, sc), (20, BIANCO), (165, v), (16, BIANCO), (0, sc))
    d = functools.reduce(ImageChops.lighter, [s.poli((800 + 205 * np.sin(q - .15), cy - 205 * np.cos(q - .15)), (800 + (365 if k % 2 else 310) * np.sin(q), cy - (365 if k % 2 else 310) * np.cos(q)), (800 + 205 * np.sin(q + .15), cy - 205 * np.cos(q + .15))) for k in range(16) for q in [k * np.pi / 8]])
    s.metti(d, g, c); s.metti(s.tondo(800, cy, 218), sc, c); s.metti(s.tondo(800, cy, 198), g, c)
    for l in (-1, 1):                                     # il viso del sole
        s.metti(s.tondo(800 + l * 72, cy - 34, 30, 20), BIANCO); s.metti(s.tondo(800 + l * 72, cy - 34, 15), sc); s.metti(s.linea([(800 + l * (30 + 84 * u), cy - 80 - 20 * np.sin(u * np.pi)) for u in np.linspace(0, 1, 20)], 12), sc)
    s.metti(s.linea([(806, cy - 50), (792, cy + 26), (772, cy + 36), (812, cy + 42)], 11), sc); s.metti(s.linea([(800 + 62 * x, cy + 92 + 20 * (1 - x * x)) for x in np.linspace(-1, 1, 20)], 13), sc)
    s.metti(s.arco("SOLETO", 800, cy, 458, 142, "Righteous", 34), BIANCO); s.metti(s.arco("CALCIO", 800, cy, 556, 124, "Righteous", 30, True), g); return s.finito()


def cutrofiano():
    """Il cavaliere, oro su nero."""
    s = Stemma(); n, g, sc = (30, 30, 34), (238, 192, 48), (14, 14, 16)
    c = s.bordi(s.scudo(200, 1400, 60, 1080, 1850, "punta"), (26, g), (14, sc), (16, g), (0, n))
    for k in range(9): s.metti(s.rett(292 + k * 128, 0, 292 + k * 128 + 9, H), (128, 102, 30), c)
    s.metti(s.rett(0, 0, W, 350), g, c); s.metti(s.testo("CUTROFIANO", 800, 228, 960, "Oswald", 166, 9), sc)
    s.metti(s.poli((0, 1275), (W, 1275), (W, H), (0, H)), (92, 108, 46), c); s.metti(s.rett(0, 1262, W, 1280), g, c)
    f = s.fig("cavaliere", 790, 880, larga=850); asta = s.linea([(868, 960), (968, 410)], 18); drappo = s.poli((970, 410), (1230, 440), (1150, 490), (1222, 556), (946, 542)); manto = s.poli((800, 585), (690, 610), (560, 720), (420, 770), (500, 830), (470, 890), (640, 870), (760, 800)); piume = s.poli((800, 470), (770, 428), (700, 420), (650, 470), (640, 540), (690, 500), (740, 498))
    for m in (asta, drappo, manto, piume, f): s.alone(m, 20, sc, c)
    s.metti(asta, (196, 152, 60), c); [s.metti(q, (196, 34, 36), c) for q in (drappo, manto, piume)]; s.metti(f, BIANCO, c); [s.metti(s.rett(786, y, 846, y + 10), sc, c) for y in (508, 530)]; s.metti(s.testo("1957", 800, 1410, 260, "Oswald", 110, 7), g); return s.finito()


SQUADRE = {f.__name__: f for f in (galatina, lecce, gallipoli, nardo, maglie, otranto, tricase, copertino, soleto, cutrofiano)}

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    os.makedirs(sys.argv[1], exist_ok=True)
    for k in sys.argv[2:] or SQUADRE: SQUADRE[k]().save(os.path.join(sys.argv[1], k + ".png"), optimize=True); print("fatto", k)
