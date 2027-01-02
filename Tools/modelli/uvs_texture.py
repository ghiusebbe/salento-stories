#!/usr/bin/env python3
"""
I disegni dei negozi Uvs (Tools/modelli/uvs.py), catena di vestiti per la famiglia: cartelli dei reparti, manifesti, scatole, cassa;
pavimento di gres e pannelli del controsoffitto. Due fogli con le stesse caselle: quello di tutti e quello degli Uvs Kids (varianti.json).
Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/uvs_texture.py     scrive Assets/Salento/Resources/Salento/Textures/props/uvs_*.png
"""
import math
import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
try:
    import numpy as np
    from PIL import Image, ImageDraw
    from radio_texture import S, USCITA, car, r, scrivi
except ImportError:                       # dentro Blender serve solo POSTI
    pass

LARGO, ALTO = 1024, 512
MARCELLUS = "Marcellus.ttf"
TESSERE = (70, 142, 208), (255, 196, 52), (196, 56, 52)
NERO, BIANCO = (40, 42, 48), (250, 249, 245)
# x, y, larghezza, altezza nel foglio (in unità, 2 pixel l'una nel file): lo legge anche uvs.py
POSTI = dict(logo=(0, 0, 400, 112), camerini=(400, 0, 208, 48), attesa=(400, 48, 160, 56), offerta=(608, 0, 128, 80), uscita=(736, 0, 144, 54), orari=(880, 0, 128, 100),
             reparto0=(0, 112, 168, 56), reparto1=(168, 112, 168, 56), reparto2=(336, 112, 168, 56), reparto3=(504, 112, 168, 56), reparto4=(672, 112, 168, 56),
             manifesto0=(0, 168, 120, 168), manifesto1=(120, 168, 120, 168), manifesto2=(240, 168, 120, 168), specchio=(360, 168, 96, 256), cambi=(456, 168, 168, 120), video=(624, 168, 192, 112),
             cassa=(816, 168, 128, 80), tasti=(816, 248, 128, 80), uno=(944, 168, 40, 40), due=(984, 168, 40, 40), tessera=(944, 208, 80, 52), borsa=(944, 260, 72, 80),
             cartone=(648, 288, 128, 90), zerbino=(776, 340, 152, 80), taglie=(456, 440, 192, 16), freccia=(240, 408, 120, 60), turni=(360, 424, 96, 60), giraffa=(928, 340, 72, 172), tappeto=(648, 420, 128, 92))
POSTI.update(scatola=(0, 336, 200, 64), etichette=(0, 400, 240, 24))
POSTI.update({f"prezzo{k}": (456 + k * 48, 288, 48, 28) for k in range(4)})

# i colori e le lettere sono quelli delle insegne (Tools/insegne_vere_galatina.py real_uvs, insegne_vere_paesi.py copertino_uvs_kids): lastra nera e Marcellus bianco, e per i bambini le tessere colorate
TUTTI = dict(blu=(47, 46, 48), crema=(250, 249, 245), accento=(178, 58, 48), chiaro=(190, 186, 178), sabbia=(226, 212, 190), nome="UVS", caselle=("GIROCOLLO", "A V", "COLLO ALTO", "SOTTOGIACCA"), motto="vestiamo la famiglia, cugini compresi",
             reparti=(("UOMO", "camicie che non si stirano da sole"), ("DONNA", "con calma: lui aspetta fuori"), ("MAGLIERIA", "la lana pizzica, la nonna di più"), ("CAPPOTTI", "servono due settimane, ma servono"), ("BAMBINO", "cresce: prendi due numeri in più")))
KIDS = dict(blu=(70, 142, 208), crema=(255, 255, 250), accento=(196, 56, 52), chiaro=(255, 196, 52), sabbia=(255, 236, 190), nome="UVS KIDS", caselle=("3 ANNI", "5 ANNI", "8 ANNI", "12 ANNI"), motto="crescono in fretta: torna presto",
            reparti=(("0-6 ANNI", "piange in tutte le taglie"), ("7-12 ANNI", "sceglie da solo, paghi tu"), ("MAGLIONCINI", "la nonna dice che fa freddo"), ("GIACCHETTI", "mettilo, che fuori c'è vento"), ("GREMBIULI", "puliti fino alle nove")))


def marchio(d, x, y, alte, p, scuro=False):
    """Il logo delle insegne, centrato in (x, y): tre lettere Marcellus molto larghe, o le tre tessere coi «Kids» a pastello. alte = altezza delle lettere."""
    if p is TUTTI:
        for q, c in enumerate("UVS"):
            scrivi(d, x + (q - 1) * alte * 1.95, y, c, MARCELLUS, alte * 1.42, p["blu"] if scuro else p["crema"])
        return
    x -= alte * 1.1
    if alte < 13:                                                     # piccolo, su fondo colorato: la sua etichetta bianca
        r(d, x - alte * 2.6, y - alte * 1.3, x + alte * 5.1, y + alte * 1.3, BIANCO, alte * 0.2)
    for q, (c, t) in enumerate(zip("UVS", TESSERE)):
        cx = x + (q - 1) * alte * 1.58
        r(d, cx - alte * 0.73, y - alte * 0.97, cx + alte * 0.73, y + alte * 0.97, t, alte * 0.13)
        scrivi(d, cx, y, c, MARCELLUS, alte * 1.42, BIANCO)
    for c, dx, dy, t in (("K", 2.75, 0.0, (58, 128, 82)), ("i", 3.3, 0.12, TESSERE[2]), ("d", 3.82, 0.0, TESSERE[0]), ("s", 4.42, 0.14, (240, 124, 52))):
        scrivi(d, x + dx * alte, y + dy * alte, c, "Knewave.ttf", alte * 1.3, t)


def fogli(file, p):
    BLU, CREMA, ACC, CHI, SAB = p["blu"], p["crema"], p["accento"], p["chiaro"], p["sabbia"]
    im = Image.new("RGB", (LARGO * S, ALTO * S), BIANCO)
    caso = random.Random(5)

    def pezzo(nome, fondo):
        w, h = POSTI[nome][2:]
        t = Image.new("RGB", (w * S, h * S), fondo)
        return t, ImageDraw.Draw(t), w, h

    def metti(nome, t):
        im.paste(t, (POSTI[nome][0] * S, POSTI[nome][1] * S))

    TESTO, TITOLO = "Poppins-Medium.ttf", MARCELLUS
    t, d, w, h = pezzo("logo", BLU if p is TUTTI else BIANCO)
    marchio(d, w / 2, 47, 48 if p is TUTTI else 34, p)
    scrivi(d, w / 2, 97, p["motto"], MARCELLUS, 15, CREMA if p is TUTTI else NERO, w - 40)
    metti("logo", t)
    for k, (a, b) in enumerate(p["reparti"]):
        t, d, w, h = pezzo(f"reparto{k}", BIANCO if k != 4 else CHI)
        r(d, 0, 0, 7, h, ACC)
        scrivi(d, w / 2 + 3, 23, a, TITOLO, 31, BLU, w - 22)
        scrivi(d, w / 2 + 3, 44, b, TESTO, 9.2, NERO, w - 22)
        metti(f"reparto{k}", t)
    t, d, w, h = pezzo("camerini", BLU)
    scrivi(d, w / 2, 18, "CAMERINI", TITOLO, 24, CREMA, w - 12)
    scrivi(d, w / 2, 37, "tre capi alla volta, uno specchio per tutti", TESTO, 8.6, CHI, w - 12)
    metti("camerini", t)
    t, d, w, h = pezzo("attesa", BIANCO)
    d.rectangle([3 * S, 3 * S, (w - 3) * S, (h - 3) * S], outline=BLU, width=S)
    scrivi(d, w / 2, 22, "POSTO DEI MARITI" if p is TUTTI else "POSTO DEI NONNI", TITOLO, 17, BLU, w - 14)
    scrivi(d, w / 2, 40, "attesa media: due ore e un caffè", TESTO, 8.2, NERO, w - 14)
    metti("attesa", t)
    t, d, w, h = pezzo("offerta", ACC)
    scrivi(d, w / 2, 31, "3 x 2", "ArchivoBlack.ttf", 36, BIANCO, w - 12)
    scrivi(d, w / 2, 63, "il terzo se lo prende tuo cugino", TESTO, 7.6, BIANCO, w - 8)
    metti("offerta", t)
    t, d, w, h = pezzo("uscita", (20, 120, 62))
    scrivi(d, w / 2, h / 2 - 2, "USCITA", "ArchivoBlack.ttf", 27, (255, 255, 255), w - 20)
    metti("uscita", t)
    t, d, w, h = pezzo("orari", BIANCO)
    r(d, 0, 0, w, 24, BLU)
    scrivi(d, w / 2, 13, "ORARIO", TITOLO, 15, CREMA)
    for k, c in enumerate(("9 - 13  /  17 - 20:30", "sabato: pieno", "domenica: pranzo da mamma", "controra: chiuso, ovvio")):
        scrivi(d, w / 2, 38 + k * 16, c, TESTO, 8.6, NERO, w - 10)
    metti("orari", t)

    # manifesti
    t, d, w, h = pezzo("manifesto0", ACC)
    d.ellipse([10 * S, 26 * S, 110 * S, 126 * S], fill=BIANCO)
    scrivi(d, w / 2, 15, "SALDI", TITOLO, 21, BIANCO, w - 12)
    scrivi(d, w / 2, 72, "-20%", "ArchivoBlack.ttf", 36, ACC, 90)
    scrivi(d, w / 2, 99, "su una cosa", TESTO, 9.5, NERO, 84)
    scrivi(d, w / 2, 142, "quale, non lo sappiamo", TESTO, 9, BIANCO, w - 12)
    scrivi(d, w / 2, 155, "nemmeno noi", TESTO, 9, BIANCO, w - 12)
    metti("manifesto0", t)
    t, d, w, h = pezzo("manifesto1", SAB)                           # una gruccia col fiocco: il vestito ce lo metti tu
    d.ellipse([14 * S, 12 * S, 106 * S, 104 * S], fill=CREMA)
    d.arc([54 * S, 24 * S, 70 * S, 40 * S], 150, 400, fill=BLU, width=3 * S)
    d.line([v * S for v in (62, 39, 60.5, 47)], fill=BLU, width=3 * S)
    d.line([v * S for v in (60, 47, 24, 72, 27, 76, 93, 76, 96, 72, 60, 47)], fill=BLU, width=5 * S, joint="curve")
    for s in (-1, 1):
        d.polygon([v * S for v in (60, 48, 60 + s * 17, 39, 60 + s * 15, 56)], fill=ACC)
        d.polygon([v * S for v in (60, 48, 60 + s * 9, 70, 60 + s * 3, 68)], fill=ACC)
    scrivi(d, w / 2, 124, "L'ABITO BUONO", TITOLO, 17, BLU, w - 10)
    scrivi(d, w / 2, 141, "matrimoni, battesimi", TESTO, 8.6, NERO, w - 10)
    scrivi(d, w / 2, 154, "e una multa da contestare", TESTO, 8.6, NERO, w - 10)
    metti("manifesto1", t)
    t, d, w, h = pezzo("manifesto2", CHI)                           # torre e mare
    r(d, 0, 74, w, 108, BLU)
    for q in range(3):
        d.line([v for x in range(-2, w + 4, 3) for v in (x * S, (82 + q * 9 + 1.6 * math.sin(x / 5 + q)) * S)], fill=CHI, width=S)
    d.ellipse([78 * S, 14 * S, 104 * S, 40 * S], fill=CREMA)
    d.polygon([v * S for v in (18, 76, 22, 38, 46, 38, 50, 76)], fill=SAB)
    r(d, 19, 32, 49, 39, SAB)
    r(d, 31, 50, 37, 58, NERO)
    r(d, 0, 108, w, h, BIANCO)
    scrivi(d, w / 2, 124, "BENTORNATO", TITOLO, 18, BLU, w - 10)
    scrivi(d, w / 2, 141, "ad agosto siamo tutti qui.", TESTO, 8.4, NERO, w - 10)
    scrivi(d, w / 2, 154, "Tutti. Insieme.", TESTO, 8.4, NERO, w - 10)
    metti("manifesto2", t)

    w, h = POSTI["specchio"][2:]
    yy, xx = np.mgrid[0:h * S, 0:w * S]
    u, v = xx / (w * S), yy / (h * S)
    b = 0.88 - 0.22 * v + 0.10 * np.exp(-((u + v * 0.55 - 0.62) * 9) ** 2) + 0.06 * np.exp(-((u + v * 0.55 - 0.86) * 16) ** 2)
    metti("specchio", Image.fromarray(np.clip(b[..., None] * np.array([214, 224, 230]), 0, 255).astype("uint8")))

    t, d, w, h = pezzo("cambi", BIANCO)
    r(d, 0, 0, w, 30, BLU)
    scrivi(d, w / 2, 16, "CAMBI E RESI", TITOLO, 18, CREMA, w - 12)
    for k, c in enumerate(("entro 30 giorni", "con lo scontrino,", "il cartellino e la faccia tosta", "«me l'ha regalato mia zia»", "non è un difetto")):
        scrivi(d, w / 2, 44 + k * 15.5, c, TESTO, 9.4, ACC if k == 3 else NERO, w - 14)
    metti("cambi", t)
    t, d, w, h = pezzo("video", BLU)
    d.ellipse([112 * S, -18 * S, 228 * S, 98 * S], fill=CHI)
    for k, c in enumerate((BIANCO, ACC, CREMA, BIANCO)):
        r(d, 130, 70 - k * 13, 178, 81 - k * 13, c, 5)
    marchio(d, 56, 38, 17 if p is TUTTI else 12, p)
    scrivi(d, 62, 70, "collezione nuova", TESTO, 10.5, BIANCO, 104)
    r(d, 0, 92, w, h, ACC)
    scrivi(d, w / 2, 102, "in arrivo: il corriere è a pranzo", TESTO, 9.5, BIANCO, w - 10)
    metti("video", t)
    t, d, w, h = pezzo("cassa", BIANCO)
    r(d, 0, 0, w, 20, BLU)
    scrivi(d, w / 2, 11, "TOTALE", TITOLO, 13, CREMA)
    scrivi(d, w / 2, 50, "14,90 €", MARCELLUS, 29, BLU, w - 14)
    metti("cassa", t)
    t, d, w, h = pezzo("tasti", (226, 226, 222))
    for k in range(20):
        r(d, 6 + k % 5 * 24, 6 + k // 5 * 18, 26 + k % 5 * 24, 20 + k // 5 * 18, ACC if k == 19 else BLU if k % 5 == 4 else BIANCO, 2)
        if k % 5 < 3 and k < 15:
            scrivi(d, 16 + k % 5 * 24, 13 + k // 5 * 18, str(9 - (k // 5 * 3 + 2 - k % 5)), TESTO, 8, NERO)
    metti("tasti", t)
    for nome, c in (("uno", "1"), ("due", "2")):
        t, d, w, h = pezzo(nome, BIANCO)
        scrivi(d, w / 2, h / 2 + 1, c, TITOLO, 30, BLU)
        metti(nome, t)
    t, d, w, h = pezzo("tessera", ACC)
    r(d, 4, 4, w - 4, h - 4, BLU, 5)
    marchio(d, w / 2, 20, 9.5 if p is TUTTI else 7, p)
    scrivi(d, w / 2, 37, "CARTA PUNTI", TESTO, 6.6, CHI, w - 14)
    metti("tessera", t)
    t, d, w, h = pezzo("borsa", BLU)
    marchio(d, w / 2, 34, 10.5 if p is TUTTI else 8, p)
    scrivi(d, w / 2, 58, "è robusta: riusala", TESTO, 6.4, CHI, w - 8)
    metti("borsa", t)
    for k, (a, b, c) in enumerate((("9,90", "€", BIANCO), ("14,90", "€", BIANCO), ("3x2", "", ACC), ("NUOVO", "", BLU))):
        t, d, w, h = pezzo(f"prezzo{k}", c)
        scrivi(d, w / 2, h / 2 + 0.5, (a + " " + b).strip(), "ArchivoBlack.ttf", 12, BIANCO if k > 1 else ACC, w - 7)
        d.rectangle([S, S, (w - 1) * S, (h - 1) * S], outline=BLU, width=S // 2)
        metti(f"prezzo{k}", t)

    t, d, w, h = pezzo("scatola", CREMA)                            # il fianco delle scatole chiuse: fascia blu, nome, finestrella della taglia
    r(d, 0, 0, w, 9, BLU)
    r(d, 0, h - 5, w, h, ACC)
    marchio(d, 66, 34, 18 if p is TUTTI else 14, p, True)
    r(d, 132, 18, 190, 50, BIANCO)
    d.rectangle([132 * S, 18 * S, 190 * S, 50 * S], outline=BLU, width=S)
    scrivi(d, 161, 28, "TAGLIA", TESTO, 7, NERO, 50)
    scrivi(d, 161, 41, "forse M", TITOLO, 11, ACC, 52)
    metti("scatola", t)
    t, d, w, h = pezzo("etichette", BIANCO)                          # i cartellini delle caselle
    for k, e in enumerate(p["caselle"]):
        d.rectangle([(k * 60 + 1) * S, S, (k * 60 + 59) * S, (h - 1) * S], outline=BLU, width=S)
        scrivi(d, k * 60 + 30, h / 2 + 0.5, e, TITOLO, 10, BLU, 52)
    metti("etichette", t)
    t, d, w, h = pezzo("taglie", BIANCO)
    for k, c in enumerate(("XS", "S", "M", "L", "XL", "XXL")):
        scrivi(d, k * 32 + 16, h / 2 + 0.5, c, "ArchivoBlack.ttf", 10, BLU, 28)
        d.line([k * 32 * S, 0, k * 32 * S, h * S], fill=CHI, width=S)
    metti("taglie", t)
    t, d, w, h = pezzo("freccia", BLU)
    scrivi(d, 76, 31, "CASSA", TITOLO, 25, CREMA, 76)
    d.line([v * S for v in (12, 30, 32, 30)], fill=CREMA, width=4 * S)
    d.polygon([v * S for v in (18, 20, 6, 30, 18, 40)], fill=CREMA)
    metti("freccia", t)
    t, d, w, h = pezzo("turni", (252, 250, 232))
    for k, c in enumerate(("TURNI DI NATALE", "Anna: no", "Rita: nemmeno", "Cosimo: in ferie dal '98")):
        scrivi(d, w / 2, 10 + k * 13, c, "CaveatBrush.ttf", 11, (40, 56, 110) if k else ACC, w - 8)
    metti("turni", t)
    t, d, w, h = pezzo("cartone", (196, 154, 104))
    for k in range(50):
        g, y = caso.randint(-8, 8), caso.uniform(0, h)
        r(d, 0, y, w, y + 1, (196 + g, 154 + g, 104 + g))
    r(d, 52, 0, 76, h, (214, 180, 130))
    scrivi(d, 26, 32, "UVS", MARCELLUS, 17, (47, 46, 48), 46)
    scrivi(d, 26, 56, "grucce", "CaveatBrush.ttf", 15, (170, 50, 40), 46)
    r(d, 82, 44, 122, 78, (246, 244, 238))
    for k in range(14):
        r(d, 85 + k * 2.4, 48, 85 + k * 2.4 + caso.choice((0.8, 1.5)), 70, NERO)
    metti("cartone", t)
    t, d, w, h = pezzo("zerbino", (112, 92, 70))
    for k in range(1500):
        x, y, g = caso.uniform(0, w), caso.uniform(0, h), caso.randint(-16, 16)
        d.line([x * S, y * S, (x + 1.4) * S, (y + caso.uniform(-1, 1)) * S], fill=(112 + g, 92 + g, 70 + g), width=S // 2)
    d.rectangle([5 * S, 5 * S, (w - 5) * S, (h - 5) * S], outline=(50, 42, 34), width=2 * S)
    scrivi(d, w / 2, 33, "TRASI", "AlfaSlabOne.ttf", 27, (50, 42, 34), w - 30)
    scrivi(d, w / 2, 59, "ca nu' mozzicamu", "CaveatBrush.ttf", 15, (50, 42, 34), w - 24)
    metti("zerbino", t)
    t, d, w, h = pezzo("tappeto", CREMA)
    for k, c in enumerate((BLU, CREMA, ACC, CREMA, BLU, SAB)):
        d.rectangle([k * 4 * S, k * 4 * S, (w - k * 4) * S, (h - k * 4) * S], fill=c)
    for x in range(5):
        for y in range(3):
            cx, cy = 29 + x * 17.5, 29 + y * 17
            d.polygon([v * S for v in (cx, cy - 7, cx + 7, cy, cx, cy + 7, cx - 7, cy)], fill=BLU if (x + y) % 2 else ACC)
    metti("tappeto", t)
    t, d, w, h = pezzo("giraffa", CREMA if p is KIDS else CHI)                               # il metro dei bambini
    r(d, 30, 44, 44, h, (244, 196, 92))
    d.ellipse([24 * S, 22 * S, 58 * S, 48 * S], fill=(244, 196, 92))
    for x in (34, 42):
        r(d, x, 12, x + 2.5, 25, (150, 96, 46))
        d.ellipse([(x - 1.5) * S, 9 * S, (x + 4) * S, 14 * S], fill=(150, 96, 46))
    d.ellipse([44 * S, 29 * S, 48 * S, 33 * S], fill=NERO)
    for k in range(9):
        y = 56 + k * 13
        d.ellipse([(32 + k % 2 * 5) * S, y * S, (38 + k % 2 * 5) * S, (y + 7) * S], fill=(150, 96, 46))
    for k in range(12):
        y = h - 8 - k * 13
        d.line([0, y * S, (14 if k % 2 == 0 else 8) * S, y * S], fill=BLU, width=S)
        if k % 2 == 0 and k < 11:
            scrivi(d, 20, y, str(60 + k * 10), "Oswald.ttf", 6.5, BLU)
    metti("giraffa", t)
    im.resize((LARGO * 2, ALTO * 2), Image.LANCZOS).save(os.path.join(USCITA, file))


def rumore(n, passo, seme):
    """Macchie morbide che si ripetono ai bordi, fra -1 e 1."""
    g = np.tile(np.random.default_rng(seme).random((passo, passo)), (3, 3))
    return np.asarray(Image.fromarray((g * 255).astype("uint8")).resize((3 * n, 3 * n), Image.BICUBIC).crop((n, n, 2 * n, 2 * n)), float) / 127.5 - 1


def gres():
    """Quattro per quattro lastre di gres da 60 cm, color pietra chiara."""
    n, k = 1024, 4
    a = np.random.default_rng(2).normal(0, 2.6, (n, n)) + 4 * rumore(n, 13, 3) + 3 * rumore(n, 41, 4)
    l = n // k
    for i in range(k):
        for j in range(k):
            a[i * l:(i + 1) * l, j * l:(j + 1) * l] += random.Random(i * 7 + j).uniform(-5, 5)
    im = np.stack([216 + a, 207 + a, 192 + a * 0.95], -1)
    for q in range(k):                                                # la fuga, e accanto il bordo che prende luce
        for asse in (0, 1):
            for s, c in ((0, 158), (1, 158), (2, 172), (3, 228), (n // k - 1, 172)):
                riga = np.full((n, 3), [c, c * 0.955, c * 0.885])
                if asse:
                    im[:, q * l + s] = riga
                else:
                    im[q * l + s, :] = riga
    Image.fromarray(np.clip(im, 0, 255).astype("uint8")).resize((512, 512), Image.LANCZOS).save(os.path.join(USCITA, "uvs_gres.png"))


def soffitto():
    """Il pannello forato del controsoffitto: quattro da 60 cm, col telaio di metallo."""
    n = 1024
    caso = random.Random(4)
    im = Image.new("RGB", (n, n), (238, 237, 231))
    d = ImageDraw.Draw(im)
    for k in range(5200):
        x, y, a = caso.uniform(0, n), caso.uniform(0, n), caso.choice((1, 1.4, 2.2))
        c = caso.choice((214, 205, 222))
        d.ellipse([x - a, y - a, x + a, y + a], fill=(c, c - 1, c - 6))
    for q in (0, n // 2):
        for a, b in (((q, 0, q + 11, n), (248, 248, 246)), ((q + 11, 0, q + 14, n), (184, 183, 178)), ((0, q, n, q + 11), (248, 248, 246)), ((0, q + 11, n, q + 14), (184, 183, 178))):
            d.rectangle(a, fill=b)
    im.resize((256, 256), Image.LANCZOS).save(os.path.join(USCITA, "uvs_soffitto.png"))


if __name__ == "__main__":
    fogli("uvs_fogli.png", TUTTI)
    fogli("uvs_kids_fogli.png", KIDS)
    gres()
    soffitto()
