"""
Le figure della sala slot (Tools/modelli/sala_slot.py), coi colori del marchio SalentoBet: rosso, bianco e antracite. Serve Pillow (sessioni cloud).

    python3 Tools/modelli/sala_slot_texture.py

Due fogli, con le caselle scritte qui sotto: `sala_schermi` (tutto quello che è acceso: televisori, insegne, totem, distributore) e
`sala_cartelli` (la carta: manifesti, regolamento, schedine). Poi i materiali che si ripetono: gres, moquette, imbottito, doghe, soffitto.
"""
import math
import os

import numpy as np
try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:                                                       # dentro Blender: servono solo le caselle dei fogli
    Image = None

from negozio_texture import USCITA, carattere, scritta

LOGO = os.path.join(USCITA, "..", "..", "Hud", "logo_salentobet.png")
K = 2
ROSSO, SCURO, NERO, BIANCO, ORO = (222, 32, 42), (34, 35, 41), (18, 18, 22), (248, 246, 242), (246, 190, 62)

# ---- nome -> (x, y, larghezza, altezza), origine in alto a sinistra
SCHERMI = {"quote": (0, 0, 480, 270), "classifica": (480, 0, 480, 270), "calcio": (0, 270, 480, 270), "marchio": (480, 270, 480, 270),
           "nastro": (0, 540, 1024, 36), "insegna": (0, 576, 600, 120), "slot": (600, 576, 424, 120), "totem": (0, 700, 176, 300), "distributore": (176, 700, 226, 300),
           "uscita": (402, 700, 150, 50), "cassa1": (402, 750, 150, 50), "cassa2": (402, 800, 150, 50), "terminale": (402, 850, 200, 150), "cambio": (602, 700, 180, 300),
           "jackpot": (782, 700, 242, 130), "caffe": (782, 830, 120, 170), "orologio": (902, 830, 120, 50), "gira": (902, 880, 120, 120)}
CARTELLI = {"diciotto": (0, 0, 200, 260), "gioca": (200, 0, 200, 260), "torneo": (400, 0, 200, 260), "vincite": (600, 0, 200, 260), "orari": (800, 0, 224, 130), "fumo": (800, 130, 130, 130),
            "regolamento": (0, 260, 170, 240), "bonus": (170, 260, 430, 180), "schedina": (600, 260, 100, 170), "schedina2": (700, 260, 100, 170), "giornale": (800, 260, 224, 170),
            "virtuali": (170, 440, 300, 60), "privato": (470, 440, 130, 50), "targa": (600, 430, 424, 70)}
SQUADRE = ["Galatina FC", "Lupi Lecce", "Gallipoli Mare", "Nardò Granata", "Otranto Est", "Maglie Sport", "Tricase", "Copertino", "Soleto", "Cutrofiano"]      # le stesse di SalentoActivities.cs


def foglio(w, h, fondo):
    im = Image.new("RGB", (w * K, h * K), fondo)
    return im, ImageDraw.Draw(im)


def salva(im, nome, misura, colori=0):
    im = im.convert("RGB").resize(misura, Image.LANCZOS)
    if colori:
        im = im.quantize(colori, dither=Image.Dither.NONE).convert("RGB")
    im.save(os.path.join(USCITA, nome + ".png"), optimize=True)
    print(nome, im.size, os.path.getsize(os.path.join(USCITA, nome + ".png")))


def testo(d, t, x, y, misura, col, nome="Oswald", dove="lm"):
    d.text((x, y), t, font=carattere(nome, misura), fill=col, anchor=dove)


def sfumato(w, h, su, giu, tondo=None):
    """Fondo sfumato; tondo = (colore, x, y, raggio) aggiunge una luce morbida."""
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.broadcast_to(np.array(su, float) * (1 - t) + np.array(giu, float) * t, (h, w, 3)).copy()
    if tondo:
        col, cx, cy, r = tondo
        yy, xx = np.mgrid[0:h, 0:w]
        f = np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1)[..., None] ** 1.5
        a = a * (1 - f) + np.array(col, float) * f
    return Image.fromarray(a.astype(np.uint8))


def logo(larga):
    """Il marchio bianco, senza il riquadro rosso: (immagine, maschera)."""
    im = Image.open(LOGO).convert("RGBA")
    a = np.asarray(im, float)
    m = np.clip((a[..., 1] - 70) / 150, 0, 1) * (a[..., 3] > 200)          # il bianco ha tanto verde, il rosso no
    m[:6], m[-6:], m[:, :6], m[:, -6:] = 0, 0, 0, 0
    righe, colonne = np.where(m.max(1) > 0.5)[0], np.where(m.max(0) > 0.5)[0]
    m = Image.fromarray((m * 255).astype(np.uint8)).crop((colonne[0], righe[0], colonne[-1] + 1, righe[-1] + 1))
    return m.resize((int(larga), int(larga * m.height / m.width)), Image.LANCZOS)


def metti_logo(im, cx, cy, larga, col=BIANCO):
    m = logo(larga)
    im.paste(Image.new("RGB", m.size, col), (int(cx - m.width / 2), int(cy - m.height / 2)), m)


def alone(im, cx, cy, disegna, col, sfoca, misura):
    """Scritta al neon: la luce sfocata attorno e il tubo quasi bianco."""
    m = Image.new("L", misura, 0)
    disegna(ImageDraw.Draw(m))
    g = m.filter(ImageFilter.GaussianBlur(sfoca))
    fondo = np.asarray(im, float)
    for strato, forza in ((g, 1.5), (m.filter(ImageFilter.GaussianBlur(sfoca / 4)), 1.0)):
        fondo += np.asarray(strato, float)[..., None] / 255 * np.array(col, float) * forza
    fondo = np.clip(fondo, 0, 255)
    t = (np.asarray(m, float) / 255)[..., None]
    chiaro = np.array(col, float) * 0.35 + 255 * 0.65
    return Image.fromarray((fondo * (1 - t) + chiaro * t).astype(np.uint8))


# ------------------------------------------------------------------ quello che è acceso

def s_quote(w, h):
    im = sfumato(w, h, (40, 41, 49), (22, 22, 28))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h * .15), fill=ROSSO)
    metti_logo(im, w * .2, h * .075, w * .3)
    testo(d, "VIRTUALINI", w * .97, h * .078, h * .085, BIANCO, dove="rm")
    for k, t in enumerate("1X2"):
        testo(d, t, w * (.655 + k * .125), h * .205, h * .06, (170, 172, 184), dove="mm")
    caso = np.random.default_rng(3)
    for r in range(5):
        y = h * (.25 + r * .148)
        d.rounded_rectangle((w * .02, y, w * .98, y + h * .13), h * .02, fill=(56, 57, 67) if r % 2 else (48, 49, 58))
        testo(d, SQUADRE[r * 2], w * .1, y + h * .037, h * .055, BIANCO)
        testo(d, SQUADRE[r * 2 + 1], w * .1, y + h * .094, h * .055, (206, 208, 216))
        testo(d, f"18:{r * 3 + 10}", w * .035, y + h * .065, h * .04, ORO)
        for k in range(3):
            x = w * (.6 + k * .125)
            d.rounded_rectangle((x, y + h * .02, x + w * .11, y + h * .11), h * .015, fill=ORO if (r, k) in ((1, 0), (3, 2)) else BIANCO)
            testo(d, f"{1.3 + caso.random() * 3.2:.2f}".replace(".", ","), x + w * .055, y + h * .066, h * .062, NERO, dove="mm")
    return im


def s_classifica(w, h):
    im = sfumato(w, h, (246, 246, 248), (222, 223, 230))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h * .15), fill=SCURO)
    d.rectangle((0, h * .15, w, h * .165), fill=ROSSO)
    testo(d, "CAMPIONATO VIRTUALE", w * .03, h * .078, h * .085, BIANCO)
    testo(d, "24ª", w * .97, h * .078, h * .085, ORO, dove="rm")
    for r in range(10):
        y = h * (.18 + r * .081)
        if r % 2:
            d.rectangle((0, y, w, y + h * .081), fill=(232, 232, 238))
        d.rectangle((0, y + h * .008, w * .07, y + h * .073), fill=(46, 142, 76) if r < 3 else ROSSO if r > 7 else (104, 106, 118))
        testo(d, str(r + 1), w * .035, y + h * .041, h * .055, BIANCO, dove="mm")
        testo(d, SQUADRE[(r * 7 + 3) % 10], w * .1, y + h * .041, h * .058, NERO)
        for k, v in enumerate((16 - r, 3 + r % 4, 58 - r * 5)):
            testo(d, str(v), w * (.72 + k * .11), y + h * .041, h * .055, ROSSO if k == 2 else (80, 82, 92), dove="mm")
    return im


def s_calcio(w, h):
    """Un corner visto dalla tribuna."""
    im = sfumato(w, h, (70, 150, 66), (36, 104, 44), ((116, 186, 92), w * .5, h * .45, w * .5))
    d = ImageDraw.Draw(im)
    for k in range(-4, 12, 2):
        d.polygon([(w * (.1 * k + .1), h * .3), (w * (.1 * k + .2), h * .3), (w * (.15 * k + .05), h), (w * (.15 * k - .1), h)], fill=(62, 142, 60))
    d.rectangle((0, 0, w, h * .24), fill=(44, 46, 62))
    caso = np.random.default_rng(5)
    for _ in range(900):                                                  # la gente in tribuna
        x, y = caso.random() * w, caso.random() * h * .22
        c = ((214, 60, 54), (240, 236, 226), (244, 196, 70), (70, 110, 180), (60, 62, 74))[caso.integers(5)]
        d.ellipse((x, y, x + w * .009, y + w * .009), fill=c)
    d.rectangle((0, h * .24, w, h * .3), fill=ROSSO)
    for k in range(3):
        metti_logo(im, w * (.17 + k * .33), h * .27, w * .18)
    r = max(2, int(h * .009))
    d.line((0, h * .36, w, h * .36), fill=BIANCO, width=r)
    d.line([(w * .2, h * .36), (w * .1, h * .78), (w * .82, h * .78), (w * .74, h * .36)], fill=BIANCO, width=r)
    d.line([(w * .34, h * .36), (w * .3, h * .5), (w * .62, h * .5), (w * .6, h * .36)], fill=BIANCO, width=r)
    d.rectangle((w * .4, h * .2, w * .54, h * .36), outline=BIANCO, width=r)
    for k, (x, y) in enumerate(((.33, .55), (.42, .47), (.5, .58), (.56, .5), (.66, .62), (.46, .72), (.25, .66), (.47, .4), (.72, .5), (.38, .8), (.85, .7))):
        c, s = ((240, 240, 236) if k % 2 else ROSSO), h * (.07 + y * .07)
        x, y = w * x, h * y
        d.ellipse((x - s * .3, y - s * .07, x + s * .5, y + s * .1), fill=(30, 86, 38))
        d.rectangle((x - s * .13, y - s * .5, x - s * .02, y), fill=NERO if k % 2 else BIANCO)
        d.rectangle((x + s * .03, y - s * .5, x + s * .14, y), fill=NERO if k % 2 else BIANCO)
        d.rounded_rectangle((x - s * .2, y - s * 1.05, x + s * .2, y - s * .42), s * .08, fill=c)
        d.ellipse((x - s * .12, y - s * 1.35, x + s * .12, y - s * 1.06), fill=(196, 146, 110))
    d.ellipse((w * .58, h * .4, w * .6, h * .4 + w * .02), fill=BIANCO)
    d.rectangle((w * .03, h * .05, w * .44, h * .15), fill=NERO)
    d.rectangle((w * .2, h * .05, w * .27, h * .15), fill=ROSSO)
    testo(d, "GAL", w * .115, h * .101, h * .075, BIANCO, dove="mm")
    testo(d, "2-1", w * .235, h * .101, h * .07, BIANCO, dove="mm")
    testo(d, "NAR", w * .32, h * .101, h * .075, BIANCO, dove="mm")
    testo(d, "78'", w * .405, h * .101, h * .06, ORO, dove="mm")
    return im


def s_marchio(w, h):
    im = sfumato(w, h, (236, 40, 50), (150, 14, 24), ((255, 92, 86), w * .5, h * .4, w * .55))
    d = ImageDraw.Draw(im, "RGBA")
    for k in range(-2, 9):
        d.polygon([(w * k * .16, h), (w * (k * .16 + .07), h), (w * (k * .16 + .25), 0), (w * (k * .16 + .18), 0)], fill=(255, 255, 255, 16))
    metti_logo(im, w * .5, h * .42, w * .8)
    d.rectangle((0, h * .74, w, h), fill=SCURO)
    testo(d, "Chi vince offre il caffè.", w * .5, h * .87, h * .115, ORO, "KaushanScript", "mm")
    return im


def s_nastro(w, h):
    """Il pannello a led: le lettere diventano puntini."""
    p = Image.new("L", (w // 8, h // 8), 0)
    d = ImageDraw.Draw(p)
    d.text((2, p.height / 2), "GALATINA 2-1 NARDO'   LECCE 0-0 OTRANTO", font=carattere("Poppins-Medium", p.height * 1.15), fill=255, anchor="lm")
    a = np.asarray(p, float) / 255
    a = np.kron(a, np.ones((8, 8)))[:h, :w]
    a = np.pad(a, ((0, h - a.shape[0]), (0, w - a.shape[1])))
    yy, xx = np.mgrid[0:h, 0:w]
    punto = np.clip(1.25 - np.hypot(xx % 8 - 3.5, yy % 8 - 3.5) / 3.6, 0, 1)
    return Image.fromarray((np.array((18, 12, 12)) + (punto * (0.07 + a * .93))[..., None] * np.array((255, 140, 30))).clip(0, 255).astype(np.uint8))


def s_insegna(w, h):
    im = sfumato(w, h, (236, 42, 50), (186, 20, 30), ((255, 84, 80), w * .5, h * .4, w * .5))
    metti_logo(im, w * .5, h * .4, w * .62)
    testo(ImageDraw.Draw(im), "SCOMMESSE  ·  VIRTUALI  ·  SLOT", w * .5, h * .83, h * .17, BIANCO, dove="mm")
    return im


def s_slot(w, h):
    im = sfumato(w, h, (38, 8, 16), (24, 6, 12))
    f = carattere("Yesteryear", h * .88)
    im = alone(im, 0, 0, lambda d: d.text((w * .5, h * .47), "Area Slot", font=f, fill=255, anchor="mm"), (255, 60, 110), h * .09, (w, h))
    return alone(im, 0, 0, lambda d: d.rounded_rectangle((h * .1, h * .1, w - h * .1, h * .9), h * .2, outline=255, width=int(h * .03)), (255, 170, 50), h * .06, (w, h))


def s_totem(w, h):
    im = sfumato(w, h, (44, 45, 54), (24, 24, 30))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h * .13), fill=ROSSO)
    metti_logo(im, w * .5, h * .065, w * .8)
    testo(d, "Fatti la schedina", w * .5, h * .185, h * .05, BIANCO, dove="mm")
    for k, (t, c) in enumerate((("CALCIO", (46, 142, 76)), ("CAVALLI", (196, 120, 40)), ("VIRTUALI", ROSSO), ("RISCUOTI", (58, 108, 180)))):
        x, y = w * (.06 + .46 * (k % 2)), h * (.24 + .19 * (k // 2))
        d.rounded_rectangle((x, y, x + w * .42, y + h * .165), w * .03, fill=c)
        testo(d, t, x + w * .21, y + h * .085, h * .048, BIANCO, dove="mm")
    for k in range(3):
        y = h * (.64 + k * .06)
        d.rounded_rectangle((w * .06, y, w * .94, y + h * .048), w * .02, fill=(64, 65, 76))
        testo(d, SQUADRE[k * 2], w * .1, y + h * .024, h * .03, BIANCO)
        testo(d, ("1,85", "2,40", "3,10")[k], w * .9, y + h * .024, h * .032, ORO, dove="rm")
    d.rounded_rectangle((w * .06, h * .85, w * .94, h * .96), w * .04, fill=ORO)
    testo(d, "TOCCA PER GIOCARE", w * .5, h * .906, h * .05, NERO, dove="mm")
    return im


def s_distributore(w, h):
    """La vetrina illuminata del distributore: sei file di merendine e lattine."""
    im = sfumato(w, h, (226, 234, 240), (188, 198, 208))
    d = ImageDraw.Draw(im)
    nomi = ["TARALLI", "FRISE", "CIPSTER", "CIOCCO", "MUSTAZZÒ", "COTOGNATA", "GAZZOSA", "COLA TUA", "ACQUA", "SPUMA", "TÈ PESCA", "CHINÒ"]
    col = [(216, 150, 60), (190, 110, 60), ROSSO, (110, 60, 40), (80, 46, 36), (206, 90, 40), (90, 170, 200), (150, 24, 30), (120, 180, 220), (220, 130, 50), (230, 170, 80), (60, 36, 40)]
    for r in range(6):
        y0, y1 = h * r / 6, h * (r + 1) / 6
        for c in range(5):
            i = (r * 2 + c // 3) % 12
            x = w * (c + .5) / 5
            l, a = (w * .075, h * .125) if r < 3 else (w * .05, h * .12)
            for s in (1, 0):
                f = tuple(int(q * (1 - .35 * s)) for q in col[i])
                d.rounded_rectangle((x - l + s * 5, y1 - h * .025 - a - s * 4, x + l + s * 5, y1 - h * .025 - s * 4), w * (.012 if r < 3 else .03), fill=f)
            d.rectangle((x - l, y1 - h * .025 - a * .62, x + l, y1 - h * .025 - a * .32), fill=BIANCO)
            scritta(d, nomi[i], x, y1 - h * .025 - a * .47, l * 1.8, a * .22, NERO)
        d.rectangle((0, y1 - h * .025, w, y1 - h * .004), fill=(60, 62, 70))
        for c in range(5):
            d.rectangle((w * (c + .5) / 5 - w * .035, y1 - h * .022, w * (c + .5) / 5 + w * .035, y1 - h * .007), fill=(250, 240, 190))
    return im


def s_caffe(w, h):
    im = sfumato(w, h, (70, 38, 22), (30, 16, 10), ((170, 100, 50), w * .5, h * .5, w * .7))
    d = ImageDraw.Draw(im)
    testo(d, "Caffè", w * .5, h * .17, h * .2, (252, 226, 180), "Lobster-Regular", "mm")
    d.pieslice((w * .22, h * .3, w * .7, h * .86), 0, 180, fill=BIANCO)
    d.ellipse((w * .22, h * .52, w * .7, h * .64), fill=(226, 220, 210))
    d.ellipse((w * .26, h * .54, w * .66, h * .62), fill=(72, 36, 18))
    d.arc((w * .62, h * .58, w * .84, h * .76), -90, 110, fill=BIANCO, width=int(w * .04))
    for k in range(3):
        x = w * (.36 + k * .1)
        d.line([(x + math.sin(t * .8) * w * .018, h * (.48 - t * .02)) for t in range(8)], fill=(240, 226, 206), width=int(w * .014))
    testo(d, "€ 0,70", w * .5, h * .92, h * .1, ORO, dove="mm")
    return im


def s_semplice(w, h, t, col, fondo=NERO, nome="Oswald", misura=.62):
    im = Image.new("RGB", (w, h), fondo)
    d = ImageDraw.Draw(im)
    f = carattere(nome, h * misura)
    while d.textlength(t, font=f) > w * .9:
        misura *= .95
        f = carattere(nome, h * misura)
    d.text((w / 2, h * .5), t, font=f, fill=col, anchor="mm")
    return im


def s_terminale(w, h):
    im = sfumato(w, h, (236, 237, 242), (212, 214, 222))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h * .16), fill=ROSSO)
    metti_logo(im, w * .24, h * .08, w * .4)
    for r in range(6):
        d.rectangle((w * .04, h * (.22 + r * .125), w * .58, h * (.31 + r * .125)), fill=BIANCO)
        testo(d, SQUADRE[r], w * .07, h * (.265 + r * .125), h * .07, NERO)
    for r in range(4):
        for c in range(3):
            d.rounded_rectangle((w * (.63 + c * .12), h * (.22 + r * .15), w * (.73 + c * .12), h * (.34 + r * .15)), 6, fill=SCURO)
            testo(d, "123456789 0 "[r * 3 + c], w * (.68 + c * .12), h * (.28 + r * .15), h * .08, BIANCO, dove="mm")
    d.rounded_rectangle((w * .63, h * .84, w * .97, h * .95), 6, fill=(46, 142, 76))
    return im


def s_cambio(w, h):
    im = sfumato(w, h, (250, 196, 60), (226, 130, 24))
    d = ImageDraw.Draw(im)
    scritta(d, "CAMBIA\nMONETE", w * .5, h * .17, w * .86, h * .24, NERO, "ArchivoBlack")
    caso = np.random.default_rng(9)
    for _ in range(46):
        x, y = w * (.08 + caso.random() * .84), h * (.66 + caso.random() * .3)
        r = w * .07
        d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 112, 50))
        d.ellipse((x - r * .9, y - r, x + r * .9, y + r * .8), fill=(226, 206, 160))
        d.ellipse((x - r * .55, y - r * .65, x + r * .55, y + r * .45), fill=(206, 160, 76))
    for k, c in enumerate(((74, 130, 180), (196, 90, 80), (90, 150, 100))):
        y = h * (.345 + k * .09)
        d.rounded_rectangle((w * .16, y, w * .84, y + h * .075), 8, fill=c)
        testo(d, "€ " + ("20", "10", "5")[k], w * .5, y + h * .037, h * .06, BIANCO, dove="mm")
    return im


def s_jackpot(w, h):
    im = sfumato(w, h, (70, 8, 20), (22, 4, 10), ((190, 30, 50), w * .5, h * .5, w * .6))
    im = alone(im, 0, 0, lambda d: d.text((w * .5, h * .27), "JACKPOT", font=carattere("Bungee", h * .33), fill=255, anchor="mm"), (255, 170, 40), h * .05, (w, h))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((w * .06, h * .5, w * .94, h * .9), h * .05, fill=NERO)
    testo(d, "€ 12.480,50", w * .5, h * .7, h * .33, (255, 196, 70), "Overpass", "mm")
    return im


def s_gira(w, h):
    """La ruota della fortuna sullo schermo piccolo."""
    im = sfumato(w, h, (40, 10, 50), (16, 6, 30))
    d = ImageDraw.Draw(im)
    for k in range(12):
        d.pieslice((w * .06, h * .06, w * .94, h * .94), k * 30, k * 30 + 30, fill=(ROSSO, ORO, (60, 130, 190), BIANCO)[k % 4])
    d.ellipse((w * .36, h * .36, w * .64, h * .64), fill=SCURO)
    testo(d, "€", w * .5, h * .5, h * .2, ORO, dove="mm")
    d.polygon([(w * .44, h * .0), (w * .56, h * .0), (w * .5, h * .14)], fill=BIANCO)
    return im


def schermi():
    im, _ = foglio(1024, 1024, NERO)
    fatti = {"quote": s_quote, "classifica": s_classifica, "calcio": s_calcio, "marchio": s_marchio, "nastro": s_nastro, "insegna": s_insegna, "slot": s_slot, "totem": s_totem,
             "distributore": s_distributore, "terminale": s_terminale, "cambio": s_cambio, "jackpot": s_jackpot, "caffe": s_caffe, "gira": s_gira,
             "uscita": lambda w, h: s_semplice(w, h, "USCITA", BIANCO, (16, 126, 62)), "cassa1": lambda w, h: s_semplice(w, h, "CASSA 1", (90, 255, 130)),
             "cassa2": lambda w, h: s_semplice(w, h, "CASSA 2", (90, 255, 130)), "orologio": lambda w, h: s_semplice(w, h, "18:24", (255, 70, 50), nome="Overpass", misura=.8)}
    for nome, (x, y, w, h) in SCHERMI.items():
        im.paste(fatti[nome](w * K, h * K), (x * K, y * K))
    salva(im, "sala_schermi", (1024, 1024), 255)


# ------------------------------------------------------------------ la carta

def riquadro(d, n, fondo):
    x, y, w, h = (v * K for v in CARTELLI[n])
    d.rectangle((x, y, x + w - 1, y + h - 1), fill=fondo)
    return x, y, w, h


def cartelli():
    im, d = foglio(1024, 512, (200, 196, 190))
    x, y, w, h = riquadro(d, "diciotto", BIANCO)
    d.ellipse((x + w * .17, y + h * .06, x + w * .83, y + h * .06 + w * .66), fill=ROSSO)
    d.ellipse((x + w * .25, y + h * .06 + w * .08, x + w * .75, y + h * .06 + w * .58), fill=BIANCO)
    scritta(d, "18+", x + w * .5, y + h * .06 + w * .33, w * .4, h * .2, NERO, "ArchivoBlack")
    scritta(d, "VIETATO\nAI MINORI", x + w * .5, y + h * .73, w * .84, h * .24, ROSSO)
    scritta(d, "documento, grazie", x + w * .5, y + h * .92, w * .8, h * .07, SCURO)
    x, y, w, h = riquadro(d, "gioca", (36, 92, 78))
    scritta(d, "Gioca\ncon la testa", x + w * .5, y + h * .24, w * .86, h * .32, BIANCO, "Lobster-Regular")
    d.rectangle((x + w * .2, y + h * .46, x + w * .8, y + h * .47), fill=ORO)
    scritta(d, "Il gioco può dare\ndipendenza.\nSe non ti diverti più,\nsmetti e parlane.", x + w * .5, y + h * .65, w * .84, h * .28, (222, 236, 226))
    scritta(d, "Chiedi alla cassa", x + w * .5, y + h * .91, w * .8, h * .06, ORO)
    x, y, w, h = riquadro(d, "torneo", (20, 46, 96))
    raggi = Image.new("RGB", (w, h), (20, 46, 96))
    dr = ImageDraw.Draw(raggi)
    for k in range(14):
        a = k * math.tau / 14
        dr.polygon([(w * .5, h * .55), (w * (.5 + 1.5 * math.cos(a)), h * .55 + w * 1.5 * math.sin(a)), (w * (.5 + 1.5 * math.cos(a + .2)), h * .55 + w * 1.5 * math.sin(a + .2))], fill=(30, 62, 122))
    im.paste(raggi, (x, y))
    scritta(d, "COPPA\nDE LU SALENTU", x + w * .5, y + h * .17, w * .86, h * .24, ORO, "AlfaSlabOne")
    cx, cy = x + w * .5, y + h * .53                                         # la coppa
    d.arc((cx - w * .3, cy - h * .15, cx - w * .05, cy + h * .06), 90, 270, fill=(206, 150, 40), width=10)
    d.arc((cx + w * .05, cy - h * .15, cx + w * .3, cy + h * .06), -90, 90, fill=(206, 150, 40), width=10)
    d.pieslice((cx - w * .2, cy - h * .36, cx + w * .2, cy + h * .14), 0, 180, fill=ORO)
    d.rectangle((cx - w * .2, cy - h * .14, cx + w * .2, cy - h * .1), fill=(255, 226, 130))
    d.rectangle((cx - w * .03, cy + h * .12, cx + w * .03, cy + h * .2), fill=(206, 150, 40))
    d.rectangle((cx - w * .14, cy + h * .2, cx + w * .14, cy + h * .25), fill=SCURO)
    scritta(d, "stasera alle 21\nsu tutti gli schermi", x + w * .5, y + h * .88, w * .84, h * .13, BIANCO)
    x, y, w, h = riquadro(d, "vincite", ORO)
    scritta(d, "QUI\nVINTI", x + w * .5, y + h * .2, w * .8, h * .3, NERO, "ArchivoBlack")
    d.rectangle((x + w * .06, y + h * .41, x + w * .94, y + h * .66), fill=ROSSO)
    scritta(d, "€ 3.240", x + w * .5, y + h * .535, w * .8, h * .18, BIANCO, "ArchivoBlack")
    scritta(d, "con 2 euro\nlu Pippi de lu bar", x + w * .5, y + h * .82, w * .84, h * .2, NERO)
    x, y, w, h = riquadro(d, "orari", SCURO)
    scritta(d, "ORARI", x + w * .5, y + h * .16, w * .5, h * .2, ORO)
    for k, (a, b) in enumerate((("lun - ven", "9 - 24"), ("sabato", "9 - 2"), ("domenica", "sempre"))):
        testo(d, a, x + w * .1, y + h * (.42 + k * .2), h * .16, BIANCO)
        testo(d, b, x + w * .9, y + h * (.42 + k * .2), h * .16, ROSSO if k == 2 else BIANCO, dove="rm")
    x, y, w, h = riquadro(d, "fumo", BIANCO)
    d.rectangle((x + w * .24, y + h * .46, x + w * .62, y + h * .56), fill=NERO)
    d.rectangle((x + w * .65, y + h * .46, x + w * .74, y + h * .56), fill=(206, 110, 50))
    d.ellipse((x + w * .1, y + h * .1, x + w * .9, y + h * .9), outline=ROSSO, width=int(w * .1))
    d.line((x + w * .22, y + h * .22, x + w * .78, y + h * .78), fill=ROSSO, width=int(w * .1))
    x, y, w, h = riquadro(d, "regolamento", (246, 244, 236))
    scritta(d, "REGOLAMENTO", x + w * .5, y + h * .08, w * .8, h * .08, ROSSO)
    for k in range(19):
        d.rectangle((x + w * .1, y + h * (.16 + k * .037), x + w * (.9 if k % 5 != 4 else .55), y + h * (.172 + k * .037)), fill=(120, 118, 114))
    d.ellipse((x + w * .6, y + h * .82, x + w * .88, y + h * .82 + w * .28), outline=(70, 90, 170), width=5)
    x, y, w, h = riquadro(d, "bonus", ROSSO)
    im.paste(sfumato(w, h, (232, 38, 48), (160, 16, 26), ((255, 96, 86), w * .25, h * .5, w * .5)), (x, y))
    scritta(d, "50 €", x + w * .25, y + h * .45, w * .42, h * .62, BIANCO, "ArchivoBlack")
    scritta(d, "DI BENVENUTO", x + w * .25, y + h * .84, w * .42, h * .13, ORO)
    scritta(d, "la prima schedina\nte la paga la casa", x + w * .73, y + h * .36, w * .44, h * .36, BIANCO, "KaushanScript")
    scritta(d, "(le altre no)", x + w * .73, y + h * .72, w * .36, h * .12, (255, 206, 200))
    for n, col in (("schedina", (238, 176, 184)), ("schedina2", (196, 222, 190))):
        x, y, w, h = riquadro(d, n, tuple(min(255, c + 30) for c in col))
        d.rectangle((x, y, x + w, y + h * .12), fill=ROSSO if n == "schedina" else (50, 120, 70))
        scritta(d, "SCHEDINA", x + w * .5, y + h * .06, w * .8, h * .08, BIANCO)
        for r in range(12):
            d.rectangle((x + w * .06, y + h * (.17 + r * .067), x + w * .55, y + h * (.19 + r * .067)), fill=(120, 90, 94))
            for c in range(3):
                d.rectangle((x + w * (.62 + c * .12), y + h * (.155 + r * .067), x + w * (.71 + c * .12), y + h * (.205 + r * .067)), outline=(130, 80, 84), width=2,
                            fill=NERO if (r * 5 + 2) % 3 == c and r < 7 else None)
    x, y, w, h = riquadro(d, "giornale", (232, 226, 212))
    scritta(d, "LU SPORTIVU", x + w * .5, y + h * .12, w * .86, h * .2, NERO, "AbrilFatface")
    d.rectangle((x + w * .05, y + h * .25, x + w * .95, y + h * .265), fill=NERO)
    scritta(d, "RIGORE!", x + w * .28, y + h * .38, w * .44, h * .16, ROSSO, "ArchivoBlack")
    im.paste((70, 130, 74), (int(x + w * .54), int(y + h * .3), int(x + w * .95), int(y + h * .66)))
    for c, x0 in ((11, .05), (6, .54)):
        for k in range(c):
            yy = y + h * ((.5 if c == 11 else .71) + k * .043)
            d.rectangle((x + w * x0, yy, x + w * (x0 + .41), yy + h * .014), fill=(120, 114, 106))
    x, y, w, h = riquadro(d, "virtuali", NERO)
    scritta(d, "CALCIO  ·  CAVALLI  ·  VIRTUALI", x + w * .5, y + h * .5, w * .9, h * .46, BIANCO)
    x, y, w, h = riquadro(d, "privato", SCURO)
    scritta(d, "PRIVATO", x + w * .5, y + h * .5, w * .7, h * .5, BIANCO)
    x, y, w, h = riquadro(d, "targa", ROSSO)
    metti_logo(im, x + w * .5, y + h * .5, w * .66)
    salva(im, "sala_cartelli", (1024, 512), 255)


# ------------------------------------------------------------------ i materiali che si ripetono

def nuvole(n, celle, caso):
    g = np.tile(caso.random((celle, celle)), (3, 3))
    return np.asarray(Image.fromarray((g * 255).astype(np.uint8)).resize((n * 3, n * 3), Image.BICUBIC), float)[n:2 * n, n:2 * n] / 127.5 - 1


def gres():
    """Gres effetto cemento, quattro lastre da 60 cm in 1,2 m: ognuna ha il suo tono, fughe sottili."""
    n, caso = 512, np.random.default_rng(4)
    m = nuvole(n, 5, caso) * 7 + nuvole(n, 17, caso) * 5 + nuvole(n, 90, caso) * 3 + caso.normal(0, 2, (n, n))
    a = np.array((150, 146, 141), float) + m[..., None]
    yy, xx = np.mgrid[0:n, 0:n]
    lastra = (xx // 256) + 2 * (yy // 256)
    a += np.choose(lastra, (0, -7, 5, -3))[..., None]
    f = np.minimum(np.minimum(xx % 256, 255 - xx % 256), np.minimum(yy % 256, 255 - yy % 256))
    a[f < 2] = (92, 89, 86)
    a[(f >= 2) & (f < 4)] += 8
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "sala_gres", (256, 256), 128)


def moquette():
    """La moquette dell'angolo slot: soli e tarante oro sul rosso scuro, come nei casinò ma nostrana (una ripetizione = 1,1 m)."""
    n = 1024
    im = Image.new("RGB", (n, n), (104, 18, 30))
    d = ImageDraw.Draw(im)
    for cx, cy in ((n / 2, n / 2), (0, 0), (n, 0), (0, n), (n, n)):
        for k in range(16):
            a = k * math.tau / 16
            r = n * (.3 if k % 2 else .25)
            d.polygon([(cx + r * math.cos(a), cy + r * math.sin(a)), (cx + n * .17 * math.cos(a + .17), cy + n * .17 * math.sin(a + .17)), (cx + n * .17 * math.cos(a - .17), cy + n * .17 * math.sin(a - .17))],
                      fill=(206, 148, 58) if k % 2 else (168, 50, 44))
        for r, c in ((.18, (34, 22, 38)), (.155, (206, 148, 58)), (.14, (58, 18, 34))):
            d.ellipse((cx - n * r, cy - n * r, cx + n * r, cy + n * r), fill=c)
        for s in (-1, 1):                                                 # la taranta
            for k in range(4):
                a = -.9 + k * .6
                p = [(cx, cy), (cx + s * n * .06 * math.cos(a), cy + n * .06 * math.sin(a) - n * .02), (cx + s * n * .1 * math.cos(a), cy + n * .1 * math.sin(a) + n * .012)]
                d.line(p, fill=(222, 170, 80), width=9, joint="curve")
        d.ellipse((cx - n * .03, cy - n * .022, cx + n * .03, cy + n * .06), fill=(222, 170, 80))
        d.ellipse((cx - n * .02, cy - n * .05, cx + n * .02, cy - n * .012), fill=(222, 170, 80))
    for cx, cy in ((n / 2, 0), (0, n / 2), (n / 2, n), (n, n / 2)):
        for r, c in ((.12, (206, 148, 58)), (.1, (104, 18, 30)), (.07, (44, 58, 92)), (.035, (206, 148, 58))):
            d.polygon([(cx + n * r, cy), (cx, cy + n * r), (cx - n * r, cy), (cx, cy - n * r)], fill=c)
    caso = np.random.default_rng(6)
    a = np.asarray(im.resize((256, 256), Image.LANCZOS), float)
    a = a * (1 + caso.normal(0, .07, (256, 256)))[..., None]                 # il pelo
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "sala_moquette", (256, 256), 128)


def imbottito():
    """La parete imbottita a rombi coi bottoni (una ripetizione = 40 x 40 cm)."""
    n = 256
    yy, xx = np.mgrid[0:n, 0:n] / n
    u, v = (xx + yy) % 1, (xx - yy) % 1
    pu, pv = 1 - (2 * u - 1) ** 2, 1 - (2 * v - 1) ** 2
    alto = np.sqrt(np.clip(pu * pv, 0, 1))
    gy, gx = np.gradient(np.pad(alto, 1, mode="wrap"))
    luce = .62 + .42 * alto + (gy[1:-1, 1:-1] * 9 - gx[1:-1, 1:-1] * 3)
    a = np.array((132, 24, 38), float) * luce[..., None]
    lucido = np.clip(1 - np.hypot(u - .36, v - .6) * 5, 0, 1)[..., None]
    a += lucido * 46
    for cx, cy in ((0, 0), (.5, .5), (1, 0), (0, 1), (1, 1)):
        r = np.hypot(xx - cx, yy - cy)
        a[r < .045] = (206, 156, 78)
        a[r < .02] = (246, 210, 130)
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "sala_imbottito", (128, 128), 64)


def doghe():
    """Listelli di legno scuro in piedi (una ripetizione = 32 cm, otto listelli)."""
    n, caso = 512, np.random.default_rng(8)
    a = np.zeros((n, n, 3))
    for k in range(8):
        x0, x1 = k * 64, k * 64 + 46
        tono = np.array((118, 78, 52), float) * (1 + caso.normal() * .1)
        vena = np.cumsum(caso.normal(0, 1, 46)) * 1.2 + caso.normal(0, 5, 46)
        onda = nuvole(n, 6, caso)[:, :46] * 7
        a[:, x0:x1] = tono + (vena - vena.mean())[None, :, None] + onda[..., None]
        a[:, x0:x0 + 5] *= 1.24
        a[:, x1 - 7:x1] *= .68
        a[:, x1:x0 + 64] = (22, 18, 18)
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "sala_doghe", (256, 256), 96)


def soffitto():
    """Il controsoffitto: un quadrotto di fibra da 60 cm col suo profilo."""
    n, caso = 512, np.random.default_rng(12)
    a = np.array((206, 204, 200), float) + (nuvole(n, 20, caso) * 4 + caso.normal(0, 3, (n, n)))[..., None]
    for _ in range(900):                                                  # i forellini della fibra
        x, y, r = caso.integers(0, n), caso.integers(0, n), caso.integers(1, 4)
        a[y:y + r, x:x + r * 2] -= 46
    yy, xx = np.mgrid[0:n, 0:n]
    f = np.minimum(np.minimum(xx, n - 1 - xx), np.minimum(yy, n - 1 - yy))
    a[f < 24] = (146, 144, 142)
    a[f < 13] = (232, 232, 230)
    salva(Image.fromarray(a.clip(0, 255).astype(np.uint8)), "sala_soffitto", (128, 128), 64)


if __name__ == "__main__":
    for f in (schermi, cartelli, gres, moquette, imbottito, doghe, soffitto):
        f()
