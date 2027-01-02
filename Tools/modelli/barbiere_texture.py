#!/usr/bin/env python3
"""
I disegni del Salone di Mesciu Rafeli, il barbiere di Galatina (Tools/modelli/barbiere.py): insegna, listino, foto dei tagli, manifesti, diploma,
etichette, palo a strisce; cementine a scacchi e piastrelle a punta di diamante. Le foto dei tagli sono quelli veri del gioco addosso a Uccio
(Tools/modelli/texture/barbiere_tagli.jpg, otto riquadri fatti con Tools/anteprima_barbe.py). Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/barbiere_texture.py && python3 Tools/modelli/finiture_texture.py     scrive Textures/props/bar_*.png, poi i rilievi
"""
import math
import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
try:
    import numpy as np
    from PIL import Image, ImageDraw, ImageEnhance
    from radio_texture import S, USCITA, r, scrivi
except ImportError:                       # dentro Blender serve solo POSTI
    pass

LARGO, ALTO = 1024, 512
BORDO, PANNA, ORO, NERO, BLU, VERDE, ROSSO = (112, 24, 34), (246, 238, 220), (206, 164, 92), (34, 30, 30), (34, 62, 122), (40, 92, 74), (186, 34, 36)

# x, y, larghezza, altezza nel foglio (in unità, 2 pixel l'una nel file): lo legge anche barbiere.py
POSTI = dict(nome=(0, 0, 400, 100), listino=(400, 0, 176, 240), calendario=(576, 0, 112, 152), diploma=(688, 0, 144, 104), gagliardetto=(832, 0, 80, 120), rivista0=(912, 0, 56, 76), rivista1=(968, 0, 56, 76), rivista2=(912, 76, 56, 76),
             rivista3=(968, 76, 56, 76), manifesto0=(576, 152, 112, 152), manifesto1=(688, 104, 112, 152), orari=(800, 120, 112, 84), uscita=(800, 204, 144, 54), talco=(912, 152, 56, 64), cassa=(968, 152, 56, 36), quaderno=(944, 216, 80, 60),
             palo=(0, 308, 96, 192), credito=(96, 308, 176, 84), regole=(96, 392, 176, 108), giornale=(272, 308, 128, 160), stuoia=(400, 320, 200, 120), vetrina=(600, 304, 240, 120), tasti=(600, 424, 96, 64), forbici=(840, 276, 184, 184))
POSTI.update({f"foto{i}": (i % 4 * 96, 100 + i // 4 * 104, 96, 104) for i in range(8)})
POSTI.update({f"boccia{i}": (400 + i % 3 * 56, 240 + i // 3 * 40, 56, 40) for i in range(6)})


def forbici(d, x, y, k, c, apre=24):
    """Un paio di forbici aperte, di k unità."""
    for s in (-1, 1):
        a = math.radians(90 + s * apre / 2)
        dx, dy = math.cos(a), -math.sin(a)
        nx, ny = -dy, dx
        p = [(x - nx * k * 0.03, y - ny * k * 0.03), (x + nx * k * 0.045 * s, y + ny * k * 0.045 * s), (x + dx * k * 0.62, y + dy * k * 0.62)]
        d.polygon([(u * S, v * S) for u, v in p], fill=c)
        d.line([x * S, y * S, (x - dx * k * 0.26) * S, (y - dy * k * 0.26) * S], fill=c, width=int(k * 0.05 * S))
        cx, cy, rr = x - dx * k * 0.36, y - dy * k * 0.36, k * 0.105
        d.ellipse([(cx - rr) * S, (cy - rr) * S, (cx + rr) * S, (cy + rr) * S], outline=c, width=int(k * 0.035 * S))
    d.ellipse([(x - k * 0.028) * S, (y - k * 0.028) * S, (x + k * 0.028) * S, (y + k * 0.028) * S], fill=ORO)


def fogli():
    im = Image.new("RGB", (LARGO * S, ALTO * S), PANNA)
    caso = random.Random(61)

    def pezzo(nome, fondo):
        w, h = POSTI[nome][2:]
        t = Image.new("RGB", (w * S, h * S), fondo)
        return t, ImageDraw.Draw(t), w, h

    def metti(nome, t):
        im.paste(t, (POSTI[nome][0] * S, POSTI[nome][1] * S))

    def filo(d, w, h, a, c, sp=1.5):
        d.rectangle([a * S, a * S, (w - a) * S, (h - a) * S], outline=c, width=int(sp * S))

    t, d, w, h = pezzo("nome", BORDO)
    filo(d, w, h, 6, ORO)
    forbici(d, 46, 56, 62, PANNA)
    forbici(d, w - 46, 56, 62, PANNA)
    scrivi(d, w / 2, 24, "SALONE", "Limelight.ttf", 20, ORO, 260)
    scrivi(d, w / 2, 52, "Mesciu Rafeli", "Lobster-Regular.ttf", 42, PANNA, 276)
    scrivi(d, w / 2, 83, "barba e capelli dal 1961", "Poppins-Medium.ttf", 13, ORO, 260)
    metti("nome", t)

    t, d, w, h = pezzo("listino", (38, 34, 34))                     # la lavagna dei prezzi
    filo(d, w, h, 5, ORO)
    scrivi(d, w / 2, 24, "LISTINO", "Limelight.ttf", 24, ORO, w - 30)
    for k, (a, b) in enumerate((("Macchinetta", "8"), ("Taglio", "15"), ("Taglio con la moda", "25"), ("Barba", "10"), ("Baffi", "8"), ("Riporto", "offerta"), ("Consigli", "gratis"), ("Silenzio", "50"))):
        y = 54 + k * 18.5
        f = 13
        from radio_texture import car
        d.text((14 * S, y * S), a, font=car("CaveatBrush.ttf", f + 3), fill=PANNA, anchor="lm")
        d.text(((w - 14) * S, y * S), b + (" €" if b.isdigit() else ""), font=car("CaveatBrush.ttf", f + 3), fill=ORO, anchor="rm")
        d.line([14 * S, (y + 9) * S, (w - 14) * S, (y + 9) * S], fill=(74, 68, 66), width=S // 2)
    scrivi(d, w / 2, 212, "chi ripensa paga due volte", "CaveatBrush.ttf", 14, (226, 150, 130), w - 24)
    metti("listino", t)

    t, d, w, h = pezzo("calendario", PANNA)
    r(d, 0, 0, w, 74, (96, 158, 196))
    d.polygon([(0, 74 * S), (0, 56 * S), (30 * S, 48 * S), (60 * S, 58 * S), (w * S, 50 * S), (w * S, 74 * S)], fill=(210, 186, 130))
    r(d, 60, 24, 74, 60, (232, 212, 168))
    d.polygon([(58 * S, 24 * S), (67 * S, 10 * S), (76 * S, 24 * S)], fill=(186, 108, 70))
    scrivi(d, w / 2, 84, "GIUGNO", "Limelight.ttf", 15, BORDO, w - 10)
    for k in range(30):
        x, y = 12 + (k + 3) % 7 * 14.6, 99 + (k + 3) // 7 * 10.4
        festa = k + 1 == 29
        if festa:
            d.ellipse([(x - 6) * S, (y - 5) * S, (x + 6) * S, (y + 5) * S], outline=ROSSO, width=S)
        scrivi(d, x, y, str(k + 1), "Oswald.ttf", 8, ROSSO if festa or (k + 3) % 7 == 6 else NERO)
    metti("calendario", t)

    t, d, w, h = pezzo("diploma", (244, 232, 200))
    filo(d, w, h, 5, ORO)
    filo(d, w, h, 9, BORDO, 0.7)
    scrivi(d, w / 2, 22, "DIPLOMA", "Cinzel.ttf", 17, BORDO, w - 30)
    scrivi(d, w / 2, 41, "Rafeli Marra", "GreatVibes.ttf", 22, NERO, w - 30)
    scrivi(d, w / 2, 59, "maestro di forbice e di chiacchiera", "Poppins-Medium.ttf", 7.5, NERO, w - 26)
    scrivi(d, w / 2, 71, "Scuola Barbieri di Galatina, 1961", "Poppins-Medium.ttf", 6.5, (90, 76, 60), w - 26)
    d.ellipse([(w - 38) * S, 74 * S, (w - 18) * S, 94 * S], fill=ROSSO)
    forbici(d, w - 28, 86, 16, PANNA)
    metti("diploma", t)

    t, d, w, h = pezzo("gagliardetto", (196, 176, 140))             # il gagliardetto della squadra del bar: triangolo sul legno
    d.polygon([(4 * S, 6 * S), (76 * S, 6 * S), (76 * S, 74 * S), (40 * S, 116 * S), (4 * S, 74 * S)], fill=BLU)
    d.polygon([(28 * S, 6 * S), (52 * S, 6 * S), (52 * S, 102 * S), (40 * S, 116 * S), (28 * S, 102 * S)], fill=PANNA)
    r(d, 4, 34, 76, 68, PANNA)
    scrivi(d, w / 2, 20, "S.S.", "Graduate-Regular.ttf", 11, BORDO)
    scrivi(d, w / 2, 45, "SAN PIETRO", "Graduate-Regular.ttf", 11, BORDO, 64)
    scrivi(d, w / 2, 59, "Galatina", "Graduate-Regular.ttf", 9, NERO, 60)
    scrivi(d, w / 2, 84, "penultimi", "CaveatBrush.ttf", 10, ROSSO, 24)
    metti("gagliardetto", t)

    for k, (a, b, c, fondo, su) in enumerate((("CIUFFO", "il gel è tornato", "60 pagine di nuche", (206, 92, 62), PANNA), ("PETTINE", "mullet: perché no", "risponde il medico", (52, 108, 120), PANNA),
                                               ("Cronaca Rosa", "lei, lui e il fruttivendolo", "foto sfocate", (232, 176, 190), BORDO), ("MOTORI", "l'Ape truccata", "vola, ma poco", (226, 190, 70), NERO))):
        t, d, w, h = pezzo(f"rivista{k}", fondo)
        scrivi(d, w / 2, 11, a, "ArchivoBlack.ttf", 14, su, w - 6)
        foto = Image.open(os.path.join(QUI, "texture", "barbiere_tagli.jpg")).crop(((k * 2 + 1) * 240 % 1920, 0, (k * 2 + 1) * 240 % 1920 + 240, 260)) if k < 2 else None
        if foto:
            t.paste(foto.resize((36 * S, 38 * S), Image.LANCZOS), (10 * S, 20 * S))
        else:
            for q in range(5):
                d.ellipse([(8 + q * 9) * S, (26 + q % 2 * 8) * S, (20 + q * 9) * S, (48 + q % 2 * 4) * S], fill=tuple(int(v * (0.6 + 0.08 * q)) for v in fondo))
        scrivi(d, w / 2, 63, b, "Poppins-Medium.ttf", 6, su, w - 6)
        scrivi(d, w / 2, 71, c, "Poppins-Medium.ttf", 5, su, w - 6)
        metti(f"rivista{k}", t)

    t, d, w, h = pezzo("manifesto0", (238, 220, 178))              # brillantina
    d.ellipse([16 * S, 30 * S, 96 * S, 110 * S], fill=(222, 120, 62))
    d.pieslice([34 * S, 46 * S, 78 * S, 104 * S], 180, 360, fill=NERO)
    d.ellipse([38 * S, 56 * S, 74 * S, 104 * S], fill=(236, 196, 156))
    d.polygon([(36 * S, 70 * S), (34 * S, 50 * S), (62 * S, 42 * S), (82 * S, 54 * S), (74 * S, 64 * S), (48 * S, 62 * S)], fill=NERO)
    d.line([50 * S, 90 * S, 56 * S, 87 * S, 62 * S, 90 * S], fill=NERO, width=3 * S)
    scrivi(d, w / 2, 16, "BRILLANTINA", "Limelight.ttf", 16, BORDO, w - 10)
    scrivi(d, w / 2, 122, "Taranta", "Lobster-Regular.ttf", 24, BORDO, w - 10)
    scrivi(d, w / 2, 142, "tiene pure con lo scirocco", "Poppins-Medium.ttf", 7.5, NERO, w - 10)
    metti("manifesto0", t)
    t, d, w, h = pezzo("manifesto1", (30, 74, 80))                 # il rasoio
    d.polygon([(20 * S, 40 * S), (82 * S, 30 * S), (88 * S, 44 * S), (24 * S, 58 * S)], fill=(214, 222, 224))
    d.polygon([(22 * S, 56 * S), (30 * S, 54 * S), (72 * S, 104 * S), (62 * S, 110 * S)], fill=BORDO)
    d.ellipse([19 * S, 50 * S, 29 * S, 60 * S], fill=ORO)
    scrivi(d, w / 2, 16, "LA BARBA", "Limelight.ttf", 18, PANNA, w - 12)
    scrivi(d, w / 2, 126, "con calma", "GreatVibes.ttf", 25, ORO, w - 12)
    scrivi(d, w / 2, 144, "chi starnutisce firma", "Poppins-Medium.ttf", 7.5, PANNA, w - 12)
    metti("manifesto1", t)

    t, d, w, h = pezzo("orari", PANNA)
    r(d, 0, 0, w, 20, BORDO)
    scrivi(d, w / 2, 10, "ORARIO", "Limelight.ttf", 13, PANNA)
    for k, c in enumerate(("martedì - sabato", "8:30 - 13  /  16:30 - 20", "lunedì riposano le forbici", "matrimoni: prenotare")):
        scrivi(d, w / 2, 30 + k * 14, c, "Poppins-Medium.ttf", 8, NERO, w - 10)
    metti("orari", t)
    t, d, w, h = pezzo("uscita", (20, 120, 62))
    scrivi(d, w / 2, h / 2 - 2, "USCITA", "ArchivoBlack.ttf", 27, (255, 255, 255), w - 20)
    metti("uscita", t)
    t, d, w, h = pezzo("talco", (236, 240, 244))
    r(d, 0, 0, w, 14, BLU)
    r(d, 0, 50, w, h, BLU)
    scrivi(d, w / 2, 25, "TALCO", "ArchivoBlack.ttf", 13, BLU, w - 8)
    scrivi(d, w / 2, 40, "Nuvola", "Lobster-Regular.ttf", 13, ROSSO, w - 8)
    metti("talco", t)
    t, d, w, h = pezzo("cassa", (26, 44, 40))
    scrivi(d, w / 2, 11, "TOTALE", "Oswald.ttf", 8, (150, 214, 170))
    scrivi(d, w / 2, 25, "15,00 €", "ArchivoBlack.ttf", 11, (220, 250, 220), w - 6)
    metti("cassa", t)
    t, d, w, h = pezzo("tasti", (214, 208, 196))
    for k in range(20):
        r(d, 5 + k % 5 * 18, 5 + k // 5 * 14, 20 + k % 5 * 18, 16 + k // 5 * 14, BORDO if k == 19 else VERDE if k % 5 == 4 else (250, 248, 242), 2)
    metti("tasti", t)
    t, d, w, h = pezzo("quaderno", (250, 248, 240))
    for k in range(7):
        d.line([0, (10 + k * 8) * S, w * S, (10 + k * 8) * S], fill=(190, 204, 222), width=S)
    for k, c in enumerate(("9:00 Chiccu, barba", "9:30 Chiccu, ripensa", "10 lo sposo (piange)", "11 il suocero (ride)")):
        scrivi(d, w / 2, 12 + k * 12, c, "CaveatBrush.ttf", 9, (40, 56, 110), w - 8)
    metti("quaderno", t)

    t, d, w, h = pezzo("palo", PANNA)                              # gira attorno al cilindro: le strisce si chiudono sui lati e in altezza
    for k in range(-3, 6):
        for a, c in ((0, ROSSO), (48, BLU)):
            y = k * 96 + a
            d.polygon([(0, y * S), (w * S, (y + 96) * S), (w * S, (y + 120) * S), (0, (y + 24) * S)], fill=c)
    metti("palo", t)

    t, d, w, h = pezzo("credito", PANNA)
    filo(d, w, h, 4, ROSSO, 2)
    scrivi(d, w / 2, 21, "OGGI NON SI FA CREDITO", "ArchivoBlack.ttf", 13, ROSSO, w - 20)
    scrivi(d, w / 2, 44, "domani sì", "Lobster-Regular.ttf", 25, NERO, w - 20)
    scrivi(d, w / 2, 67, "(il cartello è del 1974)", "Poppins-Medium.ttf", 9, NERO, w - 20)
    metti("credito", t)
    t, d, w, h = pezzo("regole", (236, 226, 196))
    scrivi(d, w / 2, 15, "REGOLE DEL SALONE", "Limelight.ttf", 14, BORDO, w - 14)
    for k, c in enumerate(("1. Chi si muove, peggio per l'orecchio", "2. Il riporto non si commenta", "3. Di politica si parla solo a rasoio chiuso", "4. Chi è in fila non dà consigli", "5. Il parente paga uguale")):
        scrivi(d, w / 2, 33 + k * 15, c, "Poppins-Medium.ttf", 8.5, NERO, w - 12)
    metti("regole", t)

    t, d, w, h = pezzo("giornale", (232, 228, 216))
    scrivi(d, w / 2, 13, "La Voce del Salento", "UnifrakturCook.ttf", 17, NERO, w - 8)
    d.line([4 * S, 24 * S, (w - 4) * S, 24 * S], fill=NERO, width=S)
    scrivi(d, w / 2, 34, "SCIROCCO: TERZO GIORNO", "Oswald.ttf", 12, NERO, w - 8)
    scrivi(d, w / 2, 47, "barbieri in trincea, crolla il ciuffo", "Oswald.ttf", 8, NERO, w - 8)
    r(d, 6, 56, 70, 100, (150, 146, 138))
    d.polygon([(6 * S, 100 * S), (26 * S, 72 * S), (44 * S, 90 * S), (58 * S, 78 * S), (70 * S, 100 * S)], fill=(104, 100, 94))
    for x0, x1, y0, y1 in ((76, 122, 56, 154), (6, 38, 106, 154), (42, 70, 106, 154)):
        y = y0
        while y < y1:
            r(d, x0, y, x1 - (caso.randint(2, 14) if caso.random() < 0.25 else 0), y + 1.1, (120, 116, 110))
            y += 2.8
    metti("giornale", t)

    t, d, w, h = pezzo("stuoia", (94, 66, 44))
    for k in range(w * 3):
        x, y = caso.uniform(0, w), caso.uniform(0, h)
        g = caso.randint(-14, 12)
        d.line([x * S, y * S, (x + caso.uniform(-1.5, 1.5)) * S, (y + 3) * S], fill=(94 + g, 66 + g, 44 + g), width=S // 2)
    filo(d, w, h, 7, (40, 30, 24), 3)
    scrivi(d, w / 2, h / 2 - 12, "SALUTE", "AlfaSlabOne.ttf", 36, (34, 26, 22), w - 40)
    scrivi(d, w / 2, h / 2 + 22, "e barba fatta", "Lobster-Regular.ttf", 20, (34, 26, 22), w - 40)
    metti("stuoia", t)

    t, d, w, h = pezzo("vetrina", BORDO)                           # il pannello grande fra i due specchi
    filo(d, w, h, 5, ORO)
    scrivi(d, w / 2, 32, "Il cliente ha sempre ragione", "Lobster-Regular.ttf", 20, PANNA, w - 24)
    scrivi(d, w / 2, 62, "ma le forbici", "Poppins-Medium.ttf", 13, ORO, w - 24)
    scrivi(d, w / 2, 86, "LE TENGO IO", "Limelight.ttf", 25, PANNA, w - 24)
    metti("vetrina", t)

    t, d, w, h = pezzo("forbici", PANNA)                           # stemma tondo
    d.ellipse([2 * S, 2 * S, (w - 2) * S, (h - 2) * S], fill=BORDO)
    d.ellipse([9 * S, 9 * S, (w - 9) * S, (h - 9) * S], outline=ORO, width=2 * S)
    forbici(d, w / 2, h / 2 + 8, 110, PANNA, 40)
    scrivi(d, w / 2, h - 26, "1961", "Limelight.ttf", 17, ORO)
    metti("forbici", t)

    tagli = Image.open(os.path.join(QUI, "texture", "barbiere_tagli.jpg"))
    for k, nome in enumerate(("CIUFFO", "MULLET", "RICCI", "BUZZCUT", "RIPORTO", "CRESTA", "CASCHETTO", "WOLFCUT")):
        t, d, w, h = pezzo(f"foto{k}", PANNA)
        f = tagli.crop((k * 240, 0, k * 240 + 240, 260)).resize((88 * S, 84 * S), Image.LANCZOS)      # un po' stampata male, come le foto appese da anni
        f = Image.blend(ImageEnhance.Contrast(f).enhance(1.12), Image.new("RGB", f.size, (236, 196, 130)), 0.13)
        t.paste(f, (4 * S, 4 * S))
        scrivi(d, w / 2, 96, nome, "Limelight.ttf", 10.5, BORDO, w - 10)
        metti(f"foto{k}", t)

    for k, (a, b, fondo, su) in enumerate((("Dopobarba", "MAESTRALE", (28, 84, 132), PANNA), ("Acqua di", "ULIVO", (74, 104, 56), PANNA), ("Lozione", "CAPELLI SÌ", (196, 132, 44), NERO),
                                           ("Brillantina", "TARANTA", (150, 32, 34), PANNA), ("Shampoo", "CAMOMILLA", (238, 210, 110), NERO), ("Alcol", "90°", (232, 232, 236), ROSSO))):
        t, d, w, h = pezzo(f"boccia{k}", fondo)
        for x in (w * 0.25, w * 0.75):                                # due facce: la scritta si legge da qualunque parte
            scrivi(d, x, 13, a, "Poppins-Medium.ttf", 5, su, w / 2 - 3)
            scrivi(d, x, 24, b, "ArchivoBlack.ttf", 7, su, w / 2 - 3)
        d.line([0, 5 * S, w * S, 5 * S], fill=ORO, width=S)
        d.line([0, (h - 5) * S, w * S, (h - 5) * S], fill=ORO, width=S)
        metti(f"boccia{k}", t)
    im.resize((LARGO * 2, ALTO * 2), Image.LANCZOS).save(os.path.join(USCITA, "bar_fogli.png"))


def macchie(seme, n, px):
    """Macchie morbide che si ripetono, fra -1 e 1."""
    g = np.random.default_rng(seme).random((n, n))
    t = np.asarray(Image.fromarray((np.tile(g, (3, 3)) * 255).astype(np.uint8)).resize((px * 3, px * 3), Image.BICUBIC), float)
    return t[px:2 * px, px:2 * px] / 127.5 - 1


def cementine():
    """Scacchi crema e verde bottiglia, 4 x 4, ognuna un po' diversa e consumata, con la fuga sottile."""
    px, n = 512, 4
    lato = px // n
    caso = np.random.default_rng(9)
    yy, xx = np.mgrid[0:px, 0:px]
    ix, iy = xx // lato, yy // lato
    chiara = (ix + iy) % 2 == 0
    im = np.where(chiara[..., None], (226, 214, 188), (44, 62, 56)).astype(float)
    im += (caso.uniform(-7, 7, (n, n))[iy, ix] + 5 * macchie(1, 24, px) + 4 * macchie(2, 110, px))[..., None]
    vena = np.clip(1 - np.abs(macchie(3, 7, px) + 0.4 * macchie(4, 19, px)) * 16, 0, 1)
    im += (vena * np.where(chiara, -13, 15))[..., None]
    fx, fy = xx % lato, yy % lato
    bordo = np.minimum(np.minimum(fx, lato - 1 - fx), np.minimum(fy, lato - 1 - fy))
    im = np.where((bordo < 1.5)[..., None], (112, 104, 92), im)
    im *= np.where(bordo < 4, 0.94, 1)[..., None]
    Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(os.path.join(USCITA, "bar_cementine.png"), optimize=True)


def piastrelle():
    """Piastrelle bianche smussate, 2 x 1, a mattoncino: lo smusso prende luce da sopra."""
    px, nx, ny = 512, 4, 8
    w, h = px // nx, px // ny
    caso = np.random.default_rng(4)
    yy, xx = np.mgrid[0:px, 0:px]
    iy = yy // h
    x = (xx + (iy % 2) * (w // 2)) % px
    ix = x // w
    fx, fy = x % w, yy % h
    b = 9
    su, giu, sx, dx = fy, h - 1 - fy, fx, w - 1 - fx
    m = np.minimum(np.minimum(su, giu), np.minimum(sx, dx))
    im = np.full((px, px, 3), (238, 234, 222), float) + (caso.uniform(-5, 4, (ny, nx))[iy, ix] + 2.5 * macchie(5, 40, px))[..., None]
    smusso = m < b
    for lato, k in ((su, 1.045), (giu, 0.86), (sx, 0.97), (dx, 0.92)):
        im[smusso & (lato == m)] *= k
    im = np.where((m < 1.2)[..., None], (176, 168, 152), im)
    Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(os.path.join(USCITA, "bar_piastrelle.png"), optimize=True)


if __name__ == "__main__":
    fogli()
    cementine()
    piastrelle()
