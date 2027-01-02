#!/usr/bin/env python3
"""
I disegni di Radio Grecìa (Tools/modelli/radio.py): mixer, schermi, dischi, manifesti, carta dei paesi grichi, pannelli fonoassorbenti, cementine con la
greca. Lo stemma è quello della radio nel gioco (Hud/radio_grecia.png). Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/radio_texture.py     scrive Assets/Salento/Resources/Salento/Textures/props/rad_*.png
"""
import math
import os
import random

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:                       # dentro Blender serve solo POSTI
    pass

QUI = os.path.dirname(os.path.abspath(__file__))
DATI = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento")
USCITA = os.path.join(DATI, "Textures", "props")
LARGO, ALTO, S = 1024, 512, 4
NOTTE, BLU, OCRA, PANNA, ROSSO, NERO = (18, 32, 62), (30, 74, 156), (232, 176, 66), (244, 236, 216), (200, 40, 34), (26, 26, 30)

# x, y, larghezza, altezza nel foglio (in unità: nel file ognuna è 2 pixel, se no da vicino le scritte si impastano): lo legge anche radio.py
POSTI = dict(logo=(0, 0, 208, 208), mixer=(208, 0, 384, 160), onde=(592, 0, 176, 104), scaletta=(768, 0, 176, 104), onda=(592, 104, 208, 56), silenzio=(800, 104, 144, 56), mappa=(0, 208, 176, 208),
             manifesto0=(176, 208, 112, 152), manifesto1=(288, 208, 112, 152), manifesto2=(400, 208, 112, 152), dorsi0=(512, 160, 256, 64), dorsi1=(768, 160, 256, 64), dorsi2=(512, 224, 256, 64), dorsi3=(768, 224, 256, 64),
             apparato0=(512, 288, 160, 48), apparato1=(512, 336, 160, 48), apparato2=(512, 384, 160, 48), bobina=(672, 288, 96, 96), kalos=(176, 360, 336, 56), uscita=(672, 384, 144, 54), frequenza=(0, 416, 256, 64),
             foglio0=(944, 0, 80, 104), foglio1=(944, 104, 80, 56))
POSTI.update({f"disco{i}": (768 + i % 2 * 80, 288 + i // 2 * 80, 80, 80) for i in range(2)})
POSTI.update({f"disco{i}": (256 + (i - 2) * 96, 416, 96, 96) for i in range(2, 6)})
POSTI.update(disco4=(928, 384, 80, 80), disco5=(560, 434, 78, 78), disco6=(928, 288, 80, 80), disco7=(848, 384, 80, 80))


def car(nome, px):
    return ImageFont.truetype(os.path.join(QUI, "..", "caratteri", nome), max(1, int(px * S)))


def scrivi(d, x, y, testo, nome, px, colore, largo=None):
    """Centrato in (x, y); si stringe finché sta in largo."""
    f = car(nome, px)
    while largo and d.textlength(testo, f) > largo * S:
        px -= 0.5
        f = car(nome, px)
    d.text((x * S, y * S), testo, font=f, fill=colore, anchor="mm")


def r(d, x0, y0, x1, y1, colore, tondo=0, **k):
    d.rounded_rectangle((x0 * S, y0 * S, x1 * S - 1, y1 * S - 1), tondo * S, fill=colore, **k)


def greca(d, x0, y, largo, a, colore, sp):
    """Un fregio a meandro alto a."""
    n = max(1, round(largo / (a * 1.25)))
    p = largo / n
    for k in range(n):
        x = x0 + k * p
        pt = [(0, 1), (0, 0), (0.8, 0), (0.8, 0.72), (0.36, 0.72), (0.36, 0.38), (0.5, 0.38)]
        d.line([((x + u * p) * S, (y + v * a) * S) for u, v in pt], fill=colore, width=int(sp * S), joint="curve")
        d.line([(x * S, (y + a) * S), ((x - 0.2 * p) * S, (y + a) * S)], fill=colore, width=int(sp * S))
    d.line([((x0) * S, (y + a) * S), ((x0 + largo) * S, (y + a) * S)], fill=colore, width=int(sp * S))


def fogli():
    im = Image.new("RGB", (LARGO * S, ALTO * S), NOTTE)
    caso = random.Random(4)

    def pezzo(nome, fondo):
        w, h = POSTI[nome][2:]
        t = Image.new("RGB", (w * S, h * S), fondo)
        return t, ImageDraw.Draw(t), w, h

    def metti(nome, t):
        im.paste(t, (POSTI[nome][0] * S, POSTI[nome][1] * S))

    t, d, w, h = pezzo("logo", (22, 38, 70))                     # lo stesso blu del fondale
    st = Image.open(os.path.join(DATI, "Hud", "radio_grecia.png")).convert("RGBA").resize((200 * S, 200 * S), Image.LANCZOS)
    t.paste(st, (4 * S, 4 * S), st)
    metti("logo", t)

    t, d, w, h = pezzo("mixer", (54, 57, 64))
    for k in range(16):                                               # le strisce: luci, manopole, tasti, cursore
        x = 8 + k * 18.5
        r(d, x, 4, x + 17, h - 4, (40, 43, 50) if k % 2 else (46, 49, 57), 1)
        for q in range(5):
            r(d, x + 3, 8 + q * 3, x + 6, 10 + q * 3, ((220, 50, 40), (236, 180, 50), (80, 210, 90), (80, 210, 90), (80, 210, 90))[q] if q >= caso.randint(0, 4) else (30, 40, 34))
        for q in range(4):
            c = ((200, 62, 52), (236, 190, 70), (70, 140, 210), (210, 210, 214))[q]
            cx, cy, a = x + 8.5, 30 + q * 13, caso.uniform(-2.2, 2.2)
            d.ellipse([(cx - 4.5) * S, (cy - 4.5) * S, (cx + 4.5) * S, (cy + 4.5) * S], fill=c)
            d.line([cx * S, cy * S, (cx + 4 * math.sin(a)) * S, (cy - 4 * math.cos(a)) * S], fill=NERO, width=int(1.2 * S))
        r(d, x + 3, 80, x + 14, 86, (226, 60, 46) if k in (0, 3, 9) else (96, 98, 104), 1)
        r(d, x + 7.5, 92, x + 9.5, 150, (16, 16, 18))
        for q in range(7):                                            # le tacche accanto al cursore (cursori e manopole li fa radio.py, in rilievo)
            r(d, x + 2.5, 95 + q * 8.5, x + 5.5, 95.7 + q * 8.5, (150, 152, 158))
    r(d, 308, 6, 378, 44, (12, 30, 24), 2)
    for k in range(2):
        for q in range(16):
            r(d, 313 + q * 4, 12 + k * 15, 316 + q * 4, 23 + k * 15, (70, 220, 110) if q < 10 else (240, 190, 60) if q < 13 else (80, 36, 30))
    for k in range(12):
        r(d, 310 + k % 4 * 17, 52 + k // 4 * 15, 323 + k % 4 * 17, 63 + k // 4 * 15, ((70, 140, 210), OCRA, (200, 62, 52), (120, 124, 130))[(k * 5) % 4], 1.5)
    for k in range(3):
        r(d, 321 + k * 20, 102, 323 + k * 20, 152, (16, 16, 18))
    metti("mixer", t)

    t, d, w, h = pezzo("onde", (10, 18, 34))                          # il montaggio dell'audio
    r(d, 0, 0, w, 12, (30, 44, 74))
    scrivi(d, 62, 6, "GIORNALE DELLE 8 — montaggio", "Poppins-Medium.ttf", 7, (200, 214, 236), 116)
    for riga, c in enumerate(((94, 200, 250), (240, 190, 80))):
        y, v = 36 + riga * 38, 0.5
        for x in range(4, w - 4):
            v = min(1, max(0.06, v + caso.uniform(-0.28, 0.28)))
            a = 15 * v * (0.25 if 60 < x < 72 or 128 < x < 136 else 1)
            d.line([x * S, (y - a) * S, x * S, (y + a) * S], fill=c, width=S)
    r(d, 96, 14, 97.5, 92, (250, 60, 50))
    r(d, 0, 94, w, h, (30, 44, 74))
    metti("onde", t)

    t, d, w, h = pezzo("scaletta", (238, 240, 244))
    r(d, 0, 0, w, 15, BLU)
    scrivi(d, w / 2, 7.5, "RADIO GRECÌA · SCALETTA", "Oswald.ttf", 9, (255, 255, 255), w - 10)
    for k, (ora, cosa) in enumerate((("07:00", "Rassegna stampa"), ("08:00", "Giornale radio"), ("08:20", "Telefonate (calma)"), ("09:00", "Kalinifta, a richiesta"), ("10:00", "Il meteo di chi ha l'orto"), ("11:00", "Necrologi e auguri"))):
        y = 23 + k * 13.5
        r(d, 4, y - 6, w - 4, y + 6, (255, 226, 120) if k == 1 else (224, 228, 236) if k % 2 else (238, 240, 244))
        d.text((8 * S, y * S), ora, font=car("Oswald.ttf", 8.5), fill=ROSSO, anchor="lm")
        d.text((40 * S, y * S), cosa, font=car("Poppins-Medium.ttf", 8), fill=(30, 34, 46), anchor="lm")
    metti("scaletta", t)

    t, d, w, h = pezzo("onda", (232, 34, 26))
    d.rounded_rectangle([3 * S, 3 * S, (w - 3) * S, (h - 3) * S], 6 * S, outline=(255, 214, 190), width=int(2.4 * S))
    scrivi(d, w / 2, h / 2 - 2, "IN ONDA", "ArchivoBlack.ttf", 38, (255, 246, 232), w - 20)
    metti("onda", t)

    t, d, w, h = pezzo("silenzio", PANNA)
    r(d, 3, 3, w - 3, h - 3, ROSSO, 3)
    scrivi(d, w / 2, 21, "SILENZIO", "ArchivoBlack.ttf", 24, PANNA, w - 16)
    scrivi(d, w / 2, 43, "qui si sente tutto", "Poppins-Medium.ttf", 11, PANNA, w - 16)
    metti("silenzio", t)

    t, d, w, h = pezzo("mappa", (236, 224, 190))                      # i paesi grichi, messi come stanno davvero
    d.rectangle([5 * S, 5 * S, (w - 5) * S, (h - 5) * S], outline=(120, 84, 50), width=int(1.2 * S))
    scrivi(d, w / 2, 18, "GRECÌA SALENTINA", "Marcellus.ttf", 15, (30, 60, 120), w - 20)
    paesi = {"Calimera": (18.279, 40.249), "Martano": (18.303, 40.201), "Castrignano": (18.299, 40.175), "Melpignano": (18.292, 40.158), "Corigliano": (18.257, 40.159), "Zollino": (18.249, 40.206), "Sternatia": (18.226, 40.220),
             "Soleto": (18.207, 40.188), "Martignano": (18.258, 40.238), "Cutrofiano": (18.202, 40.126), "Sogliano": (18.199, 40.150), "Carpignano": (18.339, 40.196)}
    pt = {n: (18 + (lo - 18.19) / 0.155 * 128, 194 - (la - 40.118) / 0.137 * 158) for n, (lo, la) in paesi.items()}
    for a, b in (("Calimera", "Martignano"), ("Martignano", "Sternatia"), ("Sternatia", "Zollino"), ("Zollino", "Soleto"), ("Zollino", "Martano"), ("Martano", "Calimera"), ("Martano", "Castrignano"), ("Castrignano", "Melpignano"), ("Melpignano", "Corigliano"),
                 ("Corigliano", "Soleto"), ("Corigliano", "Sogliano"), ("Sogliano", "Cutrofiano"), ("Martano", "Carpignano"), ("Zollino", "Corigliano")):
        d.line([c * S for c in (*pt[a], *pt[b])], fill=(190, 130, 80), width=int(1.6 * S))
    for n, (x, y) in pt.items():
        nostro = n == "Corigliano"
        g = 5 if nostro else 2.6
        d.ellipse([(x - g) * S, (y - g) * S, (x + g) * S, (y + g) * S], fill=ROSSO if nostro else (30, 60, 120))
        sotto = n in ("Melpignano", "Cutrofiano", "Soleto")
        scrivi(d, min(max(x, 27), w - 29), y + (9 if sotto else -8), n, "Oswald.ttf", 9.5 if nostro else 8.5, (70, 44, 26))
    metti("mappa", t)

    t, d, w, h = pezzo("manifesto0", (196, 46, 34))                   # la notte della pizzica: il tamburello
    d.ellipse([20 * S, 34 * S, 92 * S, 106 * S], fill=(238, 214, 168), outline=(120, 70, 30), width=5 * S)
    for k in range(9):
        a = k * math.tau / 9
        x, y = 56 + 35 * math.cos(a), 70 + 35 * math.sin(a)
        d.ellipse([(x - 4) * S, (y - 4) * S, (x + 4) * S, (y + 4) * S], fill=OCRA)
    scrivi(d, 56, 17, "PIZZICA", "Bangers.ttf", 25, PANNA, 104)
    scrivi(d, 56, 121, "tutta la notte", "Yesteryear.ttf", 17, PANNA, 100)
    scrivi(d, 56, 140, "CORIGLIANO · PIAZZA CASTELLO", "Oswald.ttf", 9, OCRA, 102)
    metti("manifesto0", t)
    t, d, w, h = pezzo("manifesto1", (18, 32, 72))                    # Kalinifta: luna e mare
    d.ellipse([34 * S, 26 * S, 78 * S, 70 * S], fill=(250, 236, 190))
    for k in range(7):
        l = 40 - k * 4
        r(d, 56 - l / 2, 88 + k * 5, 56 + l / 2, 90 + k * 5, (240, 214, 140), 1)
    r(d, 0, 82, w, 84, (90, 130, 190))
    scrivi(d, 56, 16, "KALINIFTA", "AbrilFatface.ttf", 20, OCRA, 104)
    scrivi(d, 56, 138, "le serenate in griko, ogni sera", "Poppins-Medium.ttf", 7.5, PANNA, 104)
    metti("manifesto1", t)
    t, d, w, h = pezzo("manifesto2", OCRA)
    t.paste(Image.open(os.path.join(DATI, "Hud", "radio_grecia.png")).convert("RGB").crop((70, 12, 186, 128)).resize((72 * S, 72 * S), Image.LANCZOS), (20 * S, 40 * S))
    scrivi(d, 56, 14, "LE NOTIZIE", "ArchivoBlack.ttf", 17, NOTTE, 104)
    scrivi(d, 56, 30, "CON NINETTA", "ArchivoBlack.ttf", 13, ROSSO, 104)
    scrivi(d, 56, 124, "ogni mattina dalle 7", "Oswald.ttf", 11, NOTTE, 104)
    scrivi(d, 56, 140, "anche quelle che non piacciono", "Poppins-Medium.ttf", 7, NOTTE, 104)
    metti("manifesto2", t)

    for q in range(4):                                                # dorsi dei dischi, di taglio
        t, d, w, h = pezzo(f"dorsi{q}", (30, 24, 22))
        x = 0.5
        while x < w - 1:
            l = caso.choice((1.6, 2, 2, 2.4, 3, 4))
            c = caso.choice(((214, 204, 184), (176, 44, 36), (30, 70, 130), (224, 168, 60), (40, 40, 44), (60, 110, 80), (236, 228, 210), (120, 60, 90), (196, 110, 50), (96, 128, 150)))
            giu = caso.choice((0, 0, 1, 2))
            r(d, x, 3 + giu, x + l, h, c)
            if l > 1.9:
                r(d, x + l * 0.3, 10 + giu, x + l * 0.7, caso.randint(26, 50), tuple(int(v * 0.5) if sum(c) > 380 else min(255, int(v * 1.5) + 60) for v in c))
            x += l + 0.35
        metti(f"dorsi{q}", t)

    copertine = (("LU SULE", "E LU ENTU", (232, 120, 50), (250, 222, 120)), ("EVÒ CE ESÙ", "canti grichi", (40, 86, 110), PANNA), ("LI TAMBURRI", "de San Rocco", (150, 30, 30), OCRA), ("FICHE", "& FRISEDDHRE", (86, 116, 60), PANNA),
                 ("SCIROCCO", "swing", (210, 180, 130), (90, 40, 30)), ("MARE", "D'INVERNO", (70, 110, 140), (230, 236, 240)), ("LISCIO", "de Cutrufianu", (190, 90, 120), (250, 230, 210)), ("LUNA", "ROSSA", (28, 24, 40), (214, 60, 46)))
    for k, (a, b, fondo, c) in enumerate(copertine):
        t, d, w, h = pezzo(f"disco{k}", fondo)
        if k % 4 == 0:
            for q in range(16):
                an = q * math.tau / 16
                d.polygon([(w / 2 * S, h * 0.62 * S)] + [((w / 2 + 90 * math.cos(an + e)) * S, (h * 0.62 + 90 * math.sin(an + e)) * S) for e in (-0.09, 0.09)], fill=tuple(int((x + y) / 2) for x, y in zip(fondo, c)))
        elif k % 4 == 1:
            for q in range(6):
                d.arc([(-10 + q * 16) * S, 44 * S, (14 + q * 16) * S, 68 * S], 180, 360, fill=c, width=2 * S)
        elif k % 4 == 2:
            d.ellipse([(w / 2 - 20) * S, (h * 0.66 - 20) * S, (w / 2 + 20) * S, (h * 0.66 + 20) * S], fill=c)
            d.ellipse([(w / 2 - 15) * S, (h * 0.66 - 15) * S, (w / 2 + 15) * S, (h * 0.66 + 15) * S], fill=PANNA)
        else:
            d.ellipse([(w * 0.28) * S, (h * 0.42) * S, (w * 0.72) * S, (h * 0.86) * S], fill=c)
        scrivi(d, w / 2, h * 0.16, a, "LilitaOne.ttf", 16, c, w - 8)
        scrivi(d, w / 2, h * 0.33, b, "Poppins-Medium.ttf", 9, c, w - 8)
        metti(f"disco{k}", t)

    for q in range(3):                                                # gli apparati del mobile
        t, d, w, h = pezzo(f"apparato{q}", (40, 42, 48))
        d.rectangle([S, S, (w - 1) * S, (h - 1) * S], outline=(84, 88, 96), width=S)
        for x in (5, w - 5):
            for y in (6, h - 6):
                d.ellipse([(x - 2) * S, (y - 2) * S, (x + 2) * S, (y + 2) * S], fill=(150, 152, 158))
        if q == 0:
            r(d, 14, 8, 78, 26, (16, 44, 30), 1)
            scrivi(d, 46, 17, "101.7 MHz", "PressStart2P.ttf", 6.5, (110, 250, 140), 60)
            for k in range(8):
                r(d, 88 + k * 8, 10, 94 + k * 8, 20, OCRA if k == 2 else (100, 104, 112), 1)
            scrivi(d, 46, 37, "TRASMETTITORE", "Oswald.ttf", 8, (200, 204, 210))
        elif q == 1:
            for k in range(20):
                a = 4 + 12 * abs(math.sin(k * 0.55)) + caso.uniform(0, 4)
                r(d, 14 + k * 6.8, 10, 15.5 + k * 6.8, 40, (14, 14, 16))
                r(d, 12.5 + k * 6.8, 40 - a - 6, 17 + k * 6.8, 40 - a - 2, PANNA, 0.5)
        else:
            r(d, 14, 14, 90, 22, (16, 16, 18), 1)
            for k in range(5):
                r(d, 100 + k * 10, 12, 108 + k * 10, 22, (110, 114, 122), 1)
            r(d, 14, 30, 50, 40, (120, 20, 16), 1)
            scrivi(d, 32, 35, "04 12:38", "PressStart2P.ttf", 4, (255, 120, 90))
            r(d, 60, 32, 64, 38, (80, 240, 110))
        metti(f"apparato{q}", t)

    t, d, w, h = pezzo("bobina", (150, 154, 160))                     # il registratore: bobina vista di faccia
    d.ellipse([2 * S, 2 * S, 94 * S, 94 * S], fill=(196, 198, 202))
    d.ellipse([12 * S, 12 * S, 84 * S, 84 * S], fill=(70, 40, 28))
    for k in range(3):
        a = k * math.tau / 3
        d.polygon([(48 * S, 48 * S)] + [((48 + 46 * math.cos(a + e)) * S, (48 + 46 * math.sin(a + e)) * S) for e in (-0.3, 0.3)], fill=(206, 208, 212))
    d.ellipse([34 * S, 34 * S, 62 * S, 62 * S], fill=(216, 218, 222))
    d.ellipse([43 * S, 43 * S, 53 * S, 53 * S], fill=NERO)
    metti("bobina", t)

    t, d, w, h = pezzo("kalos", BLU)
    greca(d, 8, 5, w - 16, 7, OCRA, 1.3)
    greca(d, 8, 44, w - 16, 7, OCRA, 1.3)
    scrivi(d, w / 2, 27, "KALÒS ÌRTATE", "Marcellus.ttf", 27, PANNA, w - 30)
    metti("kalos", t)
    t, d, w, h = pezzo("frequenza", NOTTE)
    scrivi(d, w / 2, 25, "101.7 FM", "ArchivoBlack.ttf", 36, OCRA, w - 20)
    scrivi(d, w / 2, 52, "se non tira tramontana", "Poppins-Medium.ttf", 11, PANNA, w - 20)
    metti("frequenza", t)
    t, d, w, h = pezzo("uscita", (20, 120, 62))
    scrivi(d, w / 2, h / 2 - 2, "USCITA", "ArchivoBlack.ttf", 27, (255, 255, 255), w - 20)
    metti("uscita", t)
    for q, (w0, righe) in enumerate(((80, 13), (80, 6))):             # fogli battuti a macchina
        t, d, w, h = pezzo(f"foglio{q}", (246, 242, 230))
        r(d, 8, 6, 50, 10, ROSSO if q == 0 else BLU)
        for k in range(righe):
            r(d, 8, 16 + k * 6.3, caso.randint(44, 72), 18 + k * 6.3, (90, 90, 98))
        metti(f"foglio{q}", t)
    im.resize((LARGO * 2, ALTO * 2), Image.LANCZOS).save(os.path.join(USCITA, "rad_fogli.png"))


def fono():
    """Quattro per quattro piramidi di spugna, luce da sopra."""
    n, p = 256, 64
    im = Image.new("RGB", (n, n))
    px = im.load()
    caso = random.Random(4)
    for y in range(n):
        for x in range(n):
            u, v = (x % p) / p - 0.5 + 1 / 128, (y % p) / p - 0.5 + 1 / 128
            if abs(v) > abs(u):
                l = 1.28 if v < 0 else 0.6
            else:
                l = 1.02 if u < 0 else 0.84
            l *= 0.72 + 0.4 * (1 - 2 * max(abs(u), abs(v))) + caso.uniform(-0.045, 0.045)
            px[x, y] = tuple(min(255, int(c * l)) for c in (48, 70, 112))
    im.save(os.path.join(USCITA, "rad_fono.png"))


def pavimento():
    """Cementine: quattro mattonelle, bordo a greca che gira e stella in mezzo."""
    n, s = 512, 3
    im = Image.new("RGB", (n * s, n * s), (226, 214, 188))
    d = ImageDraw.Draw(im)
    caso = random.Random(2)
    l = n * s // 2
    for q in range(4):
        ox, oy = q % 2 * l, q // 2 * l
        b = caso.randint(-5, 5)
        d.rectangle([ox, oy, ox + l, oy + l], fill=(226 + b, 214 + b, 188 + b))
        for a, c in ((0.49, (44, 78, 128)), (0.40, (226 + b, 214 + b, 188 + b)), (0.375, (206, 152, 70)), (0.35, (226 + b, 214 + b, 188 + b))):
            d.rectangle([ox + l * (0.5 - a), oy + l * (0.5 - a), ox + l * (0.5 + a), oy + l * (0.5 + a)], fill=c)
        cx, cy = ox + l / 2, oy + l / 2
        for k in range(8):
            a = k * math.pi / 4
            f = 0.31 if k % 2 == 0 else 0.25
            for e, c in ((0.3, (44, 78, 128)), (-0.3, (96, 130, 172))):
                d.polygon([(cx, cy), (cx + l * f * math.cos(a), cy + l * f * math.sin(a)), (cx + l * 0.12 * math.cos(a + e * 1.3), cy + l * 0.12 * math.sin(a + e * 1.3))], fill=c)
        d.ellipse([cx - l * .05, cy - l * .05, cx + l * .05, cy + l * .05], fill=(206, 152, 70))
        for sx in (0, 1):
            for sy in (0, 1):
                x, y = ox + sx * l, oy + sy * l
                d.ellipse([x - l * .07, y - l * .07, x + l * .07, y + l * .07], fill=(206, 152, 70))
    for k in range(3):
        d.line([k * l, 0, k * l, n * s], fill=(150, 138, 116), width=9)
        d.line([0, k * l, n * s, k * l], fill=(150, 138, 116), width=9)
    im = im.resize((n, n), Image.LANCZOS)
    px = im.load()
    for y in range(n):
        for x in range(n):
            g = caso.randint(-5, 5)
            px[x, y] = tuple(max(0, min(255, c + g)) for c in px[x, y])
    im.save(os.path.join(USCITA, "rad_pavimento.png"))


def moquette():
    caso = random.Random(3)
    im = Image.new("RGB", (256, 256))
    im.putdata([tuple(int(c * (1 + g)) for c in (44, 56, 84)) for g in (caso.uniform(-0.16, 0.16) for _ in range(256 * 256))])
    im.save(os.path.join(USCITA, "rad_moquette.png"))


if __name__ == "__main__":
    fogli()
    fono()
    pavimento()
    moquette()
