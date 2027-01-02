#!/usr/bin/env python3
"""
Disegni messi da parte per un negozio da ragazzi ancora da fare (nati per Uvs, che però è più classico: il nome nei disegni va cambiato): cartelli dei reparti, manifesti, tavole da skate, scatole di scarpe, cabinato,
murale, cassa; cemento lisciato e mattoni dipinti. Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/urban_texture.py   scrive Assets/Salento/Resources/Salento/Textures/props/urban_*.png
"""
import math
import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    from radio_texture import S, USCITA, r, scrivi
except ImportError:                       # dentro Blender serve solo POSTI
    pass

LARGO, ALTO = 1024, 512
NOTTE, CARTA, ARANCIO, GIALLO, MENTA, NERO, ROSSO = (38, 57, 77), (242, 230, 201), (236, 106, 44), (250, 196, 50), (92, 190, 168), (28, 28, 32), (206, 52, 48)
SCATOLE = (("TARANTA", ROSSO, CARTA, "42"), ("SCIROCCO", GIALLO, NERO, "44"), ("TRAMONTANA", NOTTE, CARTA, "39"), ("CONTRORA", MENTA, NERO, "41"))

# x, y, larghezza, altezza nel foglio (in unità, 2 pixel l'una nel file): lo legge anche uvs.py
POSTI = dict(fianco=(264, 0, 88, 176), manifesto0=(352, 0, 120, 168), manifesto1=(472, 0, 120, 168), manifesto2=(592, 0, 120, 168), specchio=(712, 0, 96, 256), video=(808, 0, 192, 112),
             felpe=(0, 176, 168, 56), magliette=(168, 176, 168, 56), jeans=(336, 176, 168, 56), scarpe=(504, 176, 168, 56), arrivo=(0, 232, 168, 120), camerini=(168, 232, 208, 48), attesa=(376, 232, 160, 56),
             offerta=(536, 232, 128, 80), uscita=(808, 112, 144, 54), taglie=(808, 166, 192, 16), adesivi=(808, 182, 208, 112), cassa=(0, 352, 128, 80), tasti=(0, 432, 128, 80), insegna_gioco=(128, 352, 128, 36),
             gioco=(128, 388, 112, 88), plancia=(128, 476, 112, 36), misura=(256, 352, 48, 112), orari=(304, 352, 128, 100), borsa=(432, 352, 72, 80), uno=(504, 352, 40, 40), due=(544, 352, 40, 40), disco=(584, 352, 72, 72),
             turni=(304, 452, 96, 60), cartone=(664, 312, 128, 90), calzini=(664, 402, 128, 56), wifi=(664, 458, 128, 54), murale=(792, 294, 232, 218))
POSTI.update({f"tavola{k}": (k * 44, 0, 44, 176) for k in range(6)})
POSTI.update({f"scatola{k}": (168 + k * 104, 312, 104, 40) for k in range(4)})


def taranta(d, x, y, k, c):
    """Il ragno della taranta, visto da sopra."""
    for s in (-1, 1):
        for a, (e, f) in enumerate(((-15, -13), (-19, -3), (-19, 7), (-14, 17))):
            d.line([(x + s * 4 * k) * S, (y + (a * 2.6 - 4) * k) * S, (x - s * e * 0.62 * k) * S, (y + (f * 0.9 - 5) * k) * S, (x - s * e * k) * S, (y + f * k) * S], fill=c, width=max(1, int(1.9 * k * S)), joint="curve")
    d.ellipse([(x - 6.5 * k) * S, (y - 1 * k) * S, (x + 6.5 * k) * S, (y + 15 * k) * S], fill=c)
    d.ellipse([(x - 4.5 * k) * S, (y - 8 * k) * S, (x + 4.5 * k) * S, (y + 1.5 * k) * S], fill=c)


def pasticciotto(d, x, y, k):
    d.ellipse([(x - 15 * k) * S, (y - 9 * k) * S, (x + 15 * k) * S, (y + 9 * k) * S], fill=(150, 84, 36))
    d.ellipse([(x - 13.5 * k) * S, (y - 8.5 * k) * S, (x + 13.5 * k) * S, (y + 6.5 * k) * S], fill=(222, 152, 72))
    d.ellipse([(x - 9 * k) * S, (y - 6.5 * k) * S, (x + 4 * k) * S, (y - 1 * k) * S], fill=(238, 184, 104))


def pala(d, x, y, l, h, c, frutti, caso):
    """Una pala di fico d'India, coi frutti sul bordo."""
    d.ellipse([(x - l) * S, (y - h) * S, (x + l) * S, (y + h) * S], fill=c)
    for k in range(9):
        a, q = caso.uniform(0, 6.28), caso.uniform(0.2, 0.75)
        u, v = x + l * q * math.cos(a), y + h * q * math.sin(a)
        d.line([(u - 0.8) * S, (v - 0.8) * S, (u + 0.8) * S, (v + 0.8) * S], fill=(226, 232, 190), width=max(1, S // 3))
    for k in range(frutti):
        a = -math.pi / 2 + (k - (frutti - 1) / 2) * 0.6
        u, v = x + l * math.cos(a), y + h * math.sin(a)
        d.ellipse([(u - 2.9) * S, (v - 4) * S, (u + 2.9) * S, (v + 3) * S], fill=ROSSO)


def tavole(im):
    caso = random.Random(4)
    for k in range(6):
        w, h = 44, 176
        t = Image.new("RGB", (w * S, h * S), (CARTA, NERO, ARANCIO, (150, 206, 196), NOTTE, GIALLO)[k])
        d = ImageDraw.Draw(t)
        if k == 0:
            for q in range(7):
                pasticciotto(d, 12 + (q % 2) * 20, 20 + q * 23, 0.82)
        elif k == 1:
            for q in range(7):
                d.line([w / 2 * S, 60 * S, (w / 2 + 60 * math.cos(q * 0.9)) * S, (60 + 130 * math.sin(q * 0.9)) * S], fill=(70, 70, 78), width=S // 2)
            for q in range(1, 9):
                d.ellipse([(22 - q * 9) * S, (60 - q * 13) * S, (22 + q * 9) * S, (60 + q * 13) * S], outline=(70, 70, 78), width=S // 2)
            taranta(d, 22, 58, 1.0, ROSSO)
            scrivi(d, 22, 128, "NU", "Bangers.ttf", 26, CARTA, 40)
            scrivi(d, 22, 148, "MOZZICA", "Bangers.ttf", 13, CARTA, 40)
        elif k == 2:
            d.ellipse([5 * S, 40 * S, 39 * S, 74 * S], fill=GIALLO)
            for q in range(7):
                y = 82 + q * 14
                d.line([v for x in range(0, 46, 2) for v in (x * S, (y + 3 * math.sin(x / 7 + q)) * S)], fill=(NOTTE, (40, 120, 150), MENTA)[q % 3], width=8 * S)
        elif k == 3:
            for x, y, l, z, f in ((22, 140, 13, 30, 0), (11, 92, 9, 22, 2), (31, 80, 10, 25, 3), (20, 46, 8, 19, 3)):
                pala(d, x, y, l, z, (58, 122 - f * 6, 72), f, caso)
        elif k == 4:
            for q in range(12):
                for u in range(3):
                    if (q + u) % 2:
                        r(d, u * 14.7, q * 14.7, u * 14.7 + 14.7, q * 14.7 + 14.7, CARTA)
            r(d, 6, 62, 38, 114, ARANCIO, 4)
            scrivi(d, 22, 88, "LE", "ArchivoBlack.ttf", 24, CARTA, 30)
        else:
            for q, c in enumerate("UVS"):
                scrivi(d, 22, 46 + q * 42, c, "ArchivoBlack.ttf", 44, NERO, 40)
        im.paste(t, (k * w * S, 0))


def fogli():
    im = Image.new("RGB", (LARGO * S, ALTO * S), CARTA)
    caso = random.Random(12)

    def pezzo(nome, fondo):
        w, h = POSTI[nome][2:]
        t = Image.new("RGB", (w * S, h * S), fondo)
        return t, ImageDraw.Draw(t), w, h

    def metti(nome, t):
        im.paste(t, (POSTI[nome][0] * S, POSTI[nome][1] * S))

    tavole(im)
    for nome, fondo, tinta, titolo, sotto in (("felpe", NERO, GIALLO, "FELPE", "per la tramontana"), ("magliette", ARANCIO, CARTA, "MAGLIETTE", "una scritta, mille rimpianti"),
                                              ("jeans", NOTTE, CARTA, "JEANS", "già rotti: costano di più"), ("scarpe", GIALLO, NERO, "SCARPE", "il 43 è finito, come sempre")):
        t, d, w, h = pezzo(nome, fondo)
        scrivi(d, w / 2, 22, titolo, "ArchivoBlack.ttf", 31, tinta, w - 16)
        scrivi(d, w / 2, 45, sotto, "Poppins-Medium.ttf", 10.5, tinta, w - 16)
        metti(nome, t)

    # manifesti
    t, d, w, h = pezzo("manifesto0", ARANCIO)
    for k in range(12):
        a = k * math.tau / 12
        d.polygon([(w / 2 + v[0]) * S if q == 0 else (70 + v[1]) * S for v in ((0, 0), (150 * math.cos(a), 150 * math.sin(a)), (150 * math.cos(a + 0.26), 150 * math.sin(a + 0.26))) for q in (0, 1)], fill=(246, 136, 62))
    scrivi(d, w / 2, 28, "SALDI", "ArchivoBlack.ttf", 31, CARTA, w - 12)
    scrivi(d, w / 2, 76, "-10%", "ArchivoBlack.ttf", 44, NERO, w - 10)
    r(d, 10, 104, w - 10, 126, NERO)
    scrivi(d, w / 2, 115, "sul prezzo di domani", "Poppins-Medium.ttf", 9.5, CARTA, w - 26)
    scrivi(d, w / 2, 148, "fino a esaurimento del commesso", "Poppins-Medium.ttf", 7, NERO, w - 10)
    metti("manifesto0", t)
    t, d, w, h = pezzo("manifesto1", NERO)
    for q in range(1, 9):
        d.ellipse([(60 - q * 14) * S, (62 - q * 14) * S, (60 + q * 14) * S, (62 + q * 14) * S], outline=(62, 62, 72), width=S // 2)
    for q in range(8):
        d.line([60 * S, 62 * S, (60 + 120 * math.cos(q * 0.785)) * S, (62 + 120 * math.sin(q * 0.785)) * S], fill=(62, 62, 72), width=S // 2)
    taranta(d, 60, 58, 1.9, GIALLO)
    r(d, 0, 108, w, h, GIALLO)
    scrivi(d, w / 2, 126, "SKATE & PIZZICA", "ArchivoBlack.ttf", 14, NERO, w - 10)
    scrivi(d, w / 2, 143, "villa di Galatina, sabato sera", "Poppins-Medium.ttf", 7.5, NERO, w - 10)
    scrivi(d, w / 2, 156, "portare caschetto e tamburello", "Poppins-Medium.ttf", 7.5, NERO, w - 10)
    metti("manifesto1", t)
    t, d, w, h = pezzo("manifesto2", MENTA)
    d.ellipse([22 * S, 16 * S, 98 * S, 92 * S], fill=CARTA)
    pala(d, 60, 74, 15, 30, (52, 116, 70), 0, caso)
    pala(d, 46, 44, 10, 18, (62, 132, 78), 3, caso)
    pala(d, 76, 48, 10, 18, (62, 132, 78), 2, caso)
    r(d, 44, 58, 57, 65, NERO, 2)                                    # il fico d'India con gli occhiali da sole
    r(d, 62, 58, 75, 65, NERO, 2)
    r(d, 55, 60, 64, 62, NERO)
    scrivi(d, w / 2, 122, "STAI FRESCO", "ArchivoBlack.ttf", 16, NERO, w - 10)
    scrivi(d, w / 2, 142, "aria condizionata", "Poppins-Medium.ttf", 9, NERO, w - 10)
    scrivi(d, w / 2, 155, "dal 15 agosto al 16", "Poppins-Medium.ttf", 9, NERO, w - 10)
    metti("manifesto2", t)

    w, h = POSTI["specchio"][2:]
    yy, xx = np.mgrid[0:h * S, 0:w * S]
    u, v = xx / (w * S), yy / (h * S)
    b = 0.84 - 0.24 * v + 0.10 * np.exp(-((u + v * 0.55 - 0.62) * 9) ** 2) + 0.06 * np.exp(-((u + v * 0.55 - 0.86) * 16) ** 2)
    metti("specchio", Image.fromarray(np.clip(b[..., None] * np.array([206, 218, 226]), 0, 255).astype("uint8")))

    t, d, w, h = pezzo("video", (20, 30, 44))                        # il televisore: la pubblicità del negozio
    for k in range(9):
        d.polygon([c * S for c in (k * 30 - 40, 0, k * 30 - 24, 0, k * 30 - 64, h, k * 30 - 80, h)], fill=(30, 46, 66))
    scrivi(d, 64, 48, "UVS", "ArchivoBlack.ttf", 46, CARTA, 110)
    scrivi(d, 64, 82, "vestiti normali", "Poppins-Medium.ttf", 11, GIALLO, 110)
    d.ellipse([124 * S, 22 * S, 178 * S, 76 * S], fill=ARANCIO)
    taranta(d, 151, 46, 1.15, NERO)
    r(d, 0, 98, w, h, ROSSO)
    scrivi(d, w / 2, 105, "ULTIM'ORA: è arrivato un cappello", "Oswald.ttf", 9.5, CARTA, w - 10)
    metti("video", t)

    t, d, w, h = pezzo("arrivo", CARTA)
    r(d, 0, 0, w, 34, NERO)
    scrivi(d, w / 2, 17, "COLLEZIONE NUOVA", "ArchivoBlack.ttf", 15, GIALLO, w - 12)
    scrivi(d, w / 2, 56, "IN VIAGGIO", "ArchivoBlack.ttf", 24, ARANCIO, w - 14)
    for k, c in enumerate(("il furgone è uscito da Lecce", "tre settimane fa:", "a Galatina ci arrivi, se non ti fermi")):
        scrivi(d, w / 2, 80 + k * 13, c, "Poppins-Medium.ttf", 9, NERO, w - 14)
    metti("arrivo", t)
    t, d, w, h = pezzo("camerini", NERO)
    scrivi(d, w / 2, 17, "CAMERINI", "ArchivoBlack.ttf", 23, CARTA, w - 12)
    scrivi(d, w / 2, 38, "massimo 3 capi, minimo 1 specchiata", "Poppins-Medium.ttf", 9.5, GIALLO, w - 12)
    metti("camerini", t)
    t, d, w, h = pezzo("attesa", NOTTE)
    scrivi(d, w / 2, 20, "ATTESA FIDANZATI", "ArchivoBlack.ttf", 16, CARTA, w - 12)
    scrivi(d, w / 2, 41, "tempo medio: due ore e un caffè", "Poppins-Medium.ttf", 8.5, GIALLO, w - 12)
    metti("attesa", t)
    t, d, w, h = pezzo("offerta", ROSSO)
    scrivi(d, w / 2, 16, "TUTTO A", "ArchivoBlack.ttf", 14, CARTA, w - 12)
    scrivi(d, w / 2, 42, "9,90", "ArchivoBlack.ttf", 36, GIALLO, w - 12)
    scrivi(d, w / 2, 70, "tranne quello che ti piace", "Poppins-Medium.ttf", 8, CARTA, w - 10)
    metti("offerta", t)
    t, d, w, h = pezzo("uscita", (20, 120, 62))
    scrivi(d, w / 2, h / 2 - 2, "USCITA", "ArchivoBlack.ttf", 27, (255, 255, 255), w - 20)
    metti("uscita", t)
    t, d, w, h = pezzo("taglie", CARTA)
    for k, c in enumerate(("28", "30", "32", "34", "36", "dopo Pasqua")):
        r(d, k * 32 + 1, 1, k * 32 + 31, h - 1, GIALLO if k < 5 else ROSSO, 2)
        scrivi(d, k * 32 + 16, h / 2, c, "ArchivoBlack.ttf", 11, NERO if k < 5 else CARTA, 28)
    metti("taglie", t)

    t, d, w, h = pezzo("adesivi", NOTTE)                            # il davanti del banco, pieno di adesivi
    for k in range(46):                                              # graffi della vernice
        x, y = caso.uniform(0, w), caso.uniform(0, h)
        d.line([x * S, y * S, (x + caso.uniform(-7, 7)) * S, (y + caso.uniform(-3, 3)) * S], fill=(56, 78, 102), width=S // 2)

    def adesivo(x, y, a, disegna, aw=60, ah=40):
        """Un adesivo col bordo bianco, storto: disegna(d, w, h)."""
        q = Image.new("RGBA", (aw * S, ah * S), (0, 0, 0, 0))
        disegna(ImageDraw.Draw(q), aw, ah)
        q = q.rotate(a, Image.BICUBIC, expand=True)
        t.paste(q, (int(x * S - q.width / 2), int(y * S - q.height / 2)), q)

    def tondo(c, dentro):
        def f(e, aw, ah):
            e.ellipse([0, 0, aw * S - 1, ah * S - 1], fill=(250, 248, 240))
            e.ellipse([1.6 * S, 1.6 * S, (aw - 1.6) * S, (ah - 1.6) * S], fill=c)
            dentro(e)
        return f

    def striscia(c, testo, tinta, car="ArchivoBlack.ttf", g=12):
        def f(e, aw, ah):
            r(e, 0, 0, aw, ah, (250, 248, 240), 3)
            r(e, 1.4, 1.4, aw - 1.4, ah - 1.4, c, 2)
            scrivi(e, aw / 2, ah / 2, testo, car, g, tinta, aw - 7)
        return f

    adesivo(28, 27, 8, tondo(GIALLO, lambda e: taranta(e, 20, 18, 0.86, NERO)), 40, 40)
    adesivo(79, 20, -6, striscia(ROSSO, "MENA!", CARTA, "Bangers.ttf", 19), 54, 22)
    adesivo(141, 22, 5, striscia(CARTA, "SUD SUD SUD", NERO), 62, 20)
    adesivo(186, 28, -9, tondo(CARTA, lambda e: pasticciotto(e, 18, 18, 0.9)), 36, 36)
    adesivo(34, 80, -7, striscia(MENTA, "LU SULE", NERO, "Shrikhand.ttf", 14), 56, 22)
    adesivo(88, 62, 10, tondo(ARANCIO, lambda e: scrivi(e, 19, 19, "UVS", "ArchivoBlack.ttf", 14, CARTA, 30)), 38, 38)
    adesivo(146, 64, -4, striscia(NERO, "VIETATO APPOGGIARSI", GIALLO, "Oswald.ttf", 11), 70, 20)
    adesivo(104, 96, -3, striscia(GIALLO, "io freno per i ricci", NERO, "CaveatBrush.ttf", 13), 80, 18)
    adesivo(182, 88, 7, tondo((150, 206, 196), lambda e: pala(e, 18, 20, 9, 12, (58, 122, 72), 3, caso)), 36, 36)
    metti("adesivi", t)

    t, d, w, h = pezzo("cassa", (20, 30, 44))
    scrivi(d, w / 2, 22, "TOTALE", "Oswald.ttf", 15, (160, 190, 220))
    scrivi(d, w / 2, 50, "9,90 €", "ArchivoBlack.ttf", 27, GIALLO, w - 14)
    metti("cassa", t)
    t, d, w, h = pezzo("tasti", (60, 62, 70))
    for k in range(20):
        r(d, 6 + k % 5 * 24, 6 + k // 5 * 18, 26 + k % 5 * 24, 20 + k // 5 * 18, ARANCIO if k == 19 else MENTA if k % 5 == 4 else (232, 230, 224), 2)
    metti("tasti", t)

    # il cabinato: Taranta Attack
    t, d, w, h = pezzo("insegna_gioco", (30, 16, 52))
    scrivi(d, w / 2, 18, "TARANTA ATTACK", "Bungee.ttf", 15, GIALLO, w - 10)
    metti("insegna_gioco", t)
    t, d, w, h = pezzo("gioco", (8, 8, 18))
    for k in range(40):
        x, y = caso.uniform(0, w), caso.uniform(0, h)
        r(d, x, y, x + 0.7, y + 0.7, (120, 120, 150))
    for riga in range(3):
        for k in range(6):
            taranta(d, 17 + k * 15.6, 20 + riga * 14, 0.34, (ROSSO, GIALLO, MENTA)[riga])
    pasticciotto(d, 58, 78, 0.42)
    r(d, 57.4, 58, 58.6, 68, CARTA)
    for k in range(4):
        r(d, 12 + k * 26, 65, 24 + k * 26, 70, (200, 160, 100))
    scrivi(d, 24, 7, "PUNTI 004310", "PressStart2P.ttf", 3.6, CARTA, 44)
    scrivi(d, 86, 7, "VITE 1", "PressStart2P.ttf", 3.6, CARTA, 30)
    metti("gioco", t)
    t, d, w, h = pezzo("plancia", (30, 16, 52))
    for k in range(4):
        r(d, 0, 4 + k * 8, w, 7 + k * 8, (70, 30, 96))
    scrivi(d, 27, 31, "MUOVI", "Oswald.ttf", 6, CARTA)
    scrivi(d, 79, 31, "SPARA", "Oswald.ttf", 6, CARTA)
    metti("plancia", t)
    t, d, w, h = pezzo("fianco", (30, 16, 52))
    for k in range(7):
        d.line([0, (176 - k * 9) * S, 88 * S, (110 - k * 9) * S], fill=(ROSSO, ARANCIO, GIALLO, MENTA, (70, 150, 200), (120, 80, 180), (70, 30, 96))[k], width=6 * S)
    taranta(d, 46, 54, 2.0, GIALLO)
    metti("fianco", t)

    t, d, w, h = pezzo("misura", (214, 216, 220))                    # il misuratore dei piedi
    for k in range(11):
        y = 8 + k * 7.6
        d.line([6 * S, y * S, (20 if k % 2 == 0 else 14) * S, y * S], fill=NERO, width=S // 2)
        if k % 2 == 0:
            scrivi(d, 29, y, str(46 - k), "Oswald.ttf", 7, NERO)
    r(d, 4, 94, w - 4, 108, ROSSO, 3)
    scrivi(d, w / 2, 101, "TALLONE", "Oswald.ttf", 7, CARTA)
    metti("misura", t)
    t, d, w, h = pezzo("orari", CARTA)
    r(d, 0, 0, w, 22, ARANCIO)
    scrivi(d, w / 2, 11, "APERTO", "ArchivoBlack.ttf", 14, CARTA)
    for k, c in enumerate(("9:30 - 13 / 17 - 21", "lunedì mattina: forse", "domenica: in piazza", "controra: dormiamo")):
        scrivi(d, w / 2, 36 + k * 16, c, "Poppins-Medium.ttf", 9, NERO, w - 12)
    metti("orari", t)
    t, d, w, h = pezzo("borsa", ARANCIO)
    scrivi(d, w / 2, 36, "UVS", "ArchivoBlack.ttf", 26, CARTA, w - 12)
    scrivi(d, w / 2, 60, "già che c'eri", "Poppins-Medium.ttf", 7.5, CARTA, w - 10)
    metti("borsa", t)
    for nome, c, f in (("uno", "1", GIALLO), ("due", "2", ARANCIO)):
        t, d, w, h = pezzo(nome, f)
        scrivi(d, w / 2, h / 2, c, "ArchivoBlack.ttf", 27, NERO)
        metti(nome, t)
    t, d, w, h = pezzo("disco", (22, 22, 24))
    for k in range(7):
        a = 4 + k * 2.6
        d.ellipse([a * S, a * S, (w - a) * S, (h - a) * S], outline=(46, 46, 50), width=S // 3)
    d.ellipse([24 * S, 24 * S, 48 * S, 48 * S], fill=ROSSO)
    scrivi(d, 36, 30, "PIZZICA", "Oswald.ttf", 5, CARTA)
    d.ellipse([35 * S, 35 * S, 37 * S, 37 * S], fill=CARTA)
    metti("disco", t)
    t, d, w, h = pezzo("turni", (250, 248, 240))
    for k, c in enumerate(("TURNI", "lun: io", "mar: sempre io", "sab: mio cugino (boh)")):
        scrivi(d, w / 2, 10 + k * 13, c, "CaveatBrush.ttf", 11 if k else 13, (40, 56, 110) if k else ROSSO, w - 8)
    metti("turni", t)
    for k, (nome, c, tinta, numero) in enumerate(SCATOLE):           # il capo delle scatole di scarpe
        t, d, w, h = pezzo(f"scatola{k}", c)
        scrivi(d, 36, 20, nome, "ArchivoBlack.ttf", 12, tinta, 62)
        r(d, 72, 6, 99, 34, (250, 248, 240), 1)
        scrivi(d, 85.5, 15, numero, "ArchivoBlack.ttf", 13, NERO)
        for q in range(10):
            r(d, 75 + q * 2.2, 24, 75 + q * 2.2 + caso.choice((0.7, 1.4)), 31, NERO)
        metti(f"scatola{k}", t)
    t, d, w, h = pezzo("cartone", (196, 154, 104))
    for k in range(50):
        g, y = caso.randint(-8, 8), caso.uniform(0, h)
        r(d, 0, y, w, y + 1, (196 + g, 154 + g, 104 + g))
    r(d, 52, 0, 76, h, (214, 180, 130))
    scrivi(d, 26, 30, "UVS", "ArchivoBlack.ttf", 17, NOTTE, 46)
    scrivi(d, 26, 52, "grucce", "CaveatBrush.ttf", 15, ROSSO, 46)
    scrivi(d, 26, 68, "(altre)", "CaveatBrush.ttf", 12, ROSSO, 46)
    r(d, 82, 44, 122, 78, (246, 244, 238))
    for k in range(14):
        r(d, 85 + k * 2.4, 48, 85 + k * 2.4 + caso.choice((0.8, 1.5)), 65, NERO)
    scrivi(d, 102, 72, "Galatina (LE)", "Oswald.ttf", 6.5, NERO, 38)
    metti("cartone", t)
    t, d, w, h = pezzo("calzini", MENTA)
    scrivi(d, w / 2, 20, "PROVA SCARPE", "ArchivoBlack.ttf", 14, NERO, w - 10)
    scrivi(d, w / 2, 40, "solo con calzini onesti", "Poppins-Medium.ttf", 8.5, NERO, w - 10)
    metti("calzini", t)
    t, d, w, h = pezzo("wifi", CARTA)
    for k in (18, 12, 6):
        d.arc([(24 - k) * S, (36 - k) * S, (24 + k) * S, (36 + k) * S], 225, 315, fill=NOTTE, width=int(2.6 * S))
    d.ellipse([22 * S, 33 * S, 26 * S, 37 * S], fill=NOTTE)
    scrivi(d, 84, 19, "WI-FI", "ArchivoBlack.ttf", 16, NOTTE, 76)
    scrivi(d, 84, 37, "la password è del vicino", "Poppins-Medium.ttf", 7, NERO, 78)
    metti("wifi", t)

    # il murale: sole, mare, e una taranta in cuffia
    t, d, w, h = pezzo("murale", (238, 112, 70))
    for k, c in enumerate(((238, 112, 70), (244, 140, 72), (250, 168, 78), (252, 196, 96))):
        r(d, 0, k * 32, w, h, c)
    d.ellipse([66 * S, 36 * S, 166 * S, 136 * S], fill=(255, 236, 170))
    for q in range(9):
        y = 126 + q * 11
        d.line([v for x in range(-4, w + 6, 3) for v in (x * S, (y + 4 * math.sin(x / 13 + q * 1.3)) * S)], fill=(NOTTE, (34, 92, 128), (48, 140, 160), MENTA)[q % 4], width=13 * S)
    pala(d, 24, 190, 20, 44, (40, 92, 62), 0, caso)
    pala(d, 10, 136, 13, 26, (52, 112, 70), 3, caso)
    pala(d, 42, 142, 14, 28, (52, 112, 70), 4, caso)
    pala(d, 212, 196, 18, 38, (40, 92, 62), 0, caso)
    pala(d, 200, 152, 13, 25, (52, 112, 70), 3, caso)
    taranta(d, 117, 84, 3.0, NERO)
    d.arc([100 * S, 44 * S, 134 * S, 84 * S], 180, 360, fill=(206, 52, 48), width=5 * S)      # le cuffie
    for x in (98, 128):
        r(d, x, 58, x + 8, 78, (206, 52, 48), 3)
    for x in (112, 122):
        d.ellipse([(x - 2.6) * S, 66 * S, (x + 2.6) * S, 71 * S], fill=(250, 248, 240))
    scrivi(d, w / 2, 176, "BALLA CA TI PASSA", "Knewave.ttf", 24, (250, 248, 240), w - 70)
    metti("murale", t)
    im.resize((LARGO * 2, ALTO * 2), Image.LANCZOS).save(os.path.join(USCITA, "urban_fogli.png"))


def rumore(n, passo, seme):
    """Macchie morbide che si ripetono ai bordi, fra -1 e 1."""
    g = np.random.default_rng(seme).random((passo, passo))
    g = np.tile(g, (3, 3))
    im = Image.fromarray((g * 255).astype("uint8")).resize((3 * n, 3 * n), Image.BICUBIC).crop((n, n, 2 * n, 2 * n))
    return np.asarray(im, float) / 127.5 - 1


def cemento():
    """Cemento lisciato: nuvole, granelli, qualche crepa sottile."""
    n = 1024
    a = np.full((n, n), 158.0) + 9 * rumore(n, 4, 1) + 7 * rumore(n, 11, 2) + 4 * rumore(n, 37, 3) + np.random.default_rng(4).normal(0, 3.2, (n, n))
    im = Image.fromarray(np.clip(np.stack([a * 1.0, a * 0.985, a * 0.955], -1), 0, 255).astype("uint8"))
    d = ImageDraw.Draw(im)
    caso = random.Random(6)
    for x, y, g in ((130, 210, 0.4), (700, 640, 2.4)):
        for k in range(46):
            g += caso.uniform(-0.45, 0.45)
            u, v = x + 8 * math.cos(g), y + 8 * math.sin(g)
            d.line([x, y, u, v], fill=(124, 120, 114), width=2)
            x, y = u, v
    for k in range(900):
        x, y, c = caso.uniform(4, n - 5), caso.uniform(4, n - 5), caso.choice((134, 142, 178, 186))
        d.ellipse([x - 1.6, y - 1.6, x + 1.6, y + 1.6], fill=(c, c - 2, c - 6))
    im.resize((512, 512), Image.LANCZOS).save(os.path.join(USCITA, "urban_cemento.png"))


def mattoni():
    """Mattoni dipinti di bianco, con la malta incavata e la vernice consumata sugli spigoli: 10 x 32 a ripetizione (2,6 x 2,56 m)."""
    n, col, rig = 1024, 10, 32
    caso = random.Random(9)
    im = Image.new("RGB", (n, n), (196, 190, 180))
    d = ImageDraw.Draw(im)
    l, h = n / col, n / rig
    for j in range(rig):
        for i in range(-1, col + 1):
            g = random.Random((i % col) * 101 + j).randint(-7, 6)
            x = (i + (0.5 if j % 2 else 0)) * l
            d.rounded_rectangle([x + 3, j * h + 3, x + l - 3, j * h + h - 3], 4, fill=(232 + g, 228 + g, 218 + g))
            d.line([x + 6, j * h + h - 4, x + l - 6, j * h + h - 4], fill=(206, 200, 190), width=2)
            d.line([x + 6, j * h + 4, x + l - 6, j * h + 4], fill=(246, 243, 236), width=2)
    for k in range(70):                                              # scheggiature: sotto si vede il cotto
        i, j = caso.randrange(col - 1), caso.randrange(rig)
        x, y = (i + (0.5 if j % 2 else 0)) * l + caso.choice((8, l - 14)), (j + 0.5) * h + caso.uniform(-8, 8)
        d.polygon([(x + caso.uniform(-8, 8), y + caso.uniform(-5, 5)) for _ in range(5)], fill=(178, 122, 92))
    a = np.asarray(im, float) + (5 * rumore(n, 9, 7) + np.random.default_rng(8).normal(0, 2.4, (n, n)))[..., None]
    Image.fromarray(np.clip(a, 0, 255).astype("uint8")).resize((512, 512), Image.LANCZOS).save(os.path.join(USCITA, "urban_mattoni.png"))


if __name__ == "__main__":
    fogli()
    cemento()
    mattoni()
