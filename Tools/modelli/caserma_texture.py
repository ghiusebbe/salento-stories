#!/usr/bin/env python3
"""
I disegni della caserma dei Carabinieri di Galatina (Tools/modelli/caserma.py): bacheca delle taglie, avvisi, schermi, faldoni, carta del Salento,
targhe, scritte della cella; graniglia per terra e smalto alle pareti. Facce, nomi e numeri inventati. Caratteri: Tools/caratteri (OFL).

    python3 Tools/modelli/caserma_texture.py     scrive Assets/Salento/Resources/Salento/Textures/props/cas_*.png
"""
import json
import math
import os
import random
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
try:
    from PIL import Image, ImageDraw
    from radio_texture import DATI, S, USCITA, r, scrivi
except ImportError:                       # dentro Blender serve solo POSTI
    pass

LARGO, ALTO = 1024, 512
BLU, ROSSO, PANNA, NERO, ORO = (18, 32, 74), (186, 36, 32), (240, 232, 212), (28, 28, 32), (214, 172, 84)

# x, y, larghezza, altezza nel foglio (in unità, 2 pixel l'una nel file): lo legge anche caserma.py
POSTI = {f"taglia{i}": (i * 112, 0, 112, 152) for i in range(4)}
POSTI.update(targa=(448, 0, 320, 64), carta=(768, 0, 256, 200), numero=(448, 64, 128, 88), verbale=(576, 64, 96, 88), desktop=(672, 64, 96, 88), legge=(0, 152, 160, 112), smarrita=(160, 152, 104, 112), fumo=(264, 152, 104, 112), calendario=(368, 152, 104, 148),
             faldoni0=(472, 152, 256, 72), faldoni1=(472, 224, 256, 72), reato=(728, 200, 128, 64), sportello=(856, 200, 168, 48), cella=(0, 300, 384, 128), uscita=(856, 248, 144, 54), diploma0=(384, 300, 112, 84), diploma1=(496, 300, 112, 84),
             italia=(608, 300, 96, 64), europa=(704, 300, 96, 64), sughero=(800, 304, 128, 128), privato=(608, 364, 160, 48), taglie=(384, 384, 224, 44), tastiera=(0, 428, 192, 64), materasso=(192, 428, 192, 64), anguria=(928, 304, 96, 64), estintore=(928, 368, 56, 56), ordine=(768, 364, 32, 64))


def volto(d, cx, cy, k, seme):
    """Una faccia disegnata alla buona, da identikit: nessuno di vero."""
    c = random.Random(seme)
    linea = (50, 44, 40)
    d.ellipse([(cx - 19 * k) * S, (cy - 24 * k) * S, (cx + 19 * k) * S, (cy + 24 * k) * S], fill=(214, 198, 170), outline=linea, width=int(1.2 * S))
    if seme % 2:                                                      # la coppola
        d.pieslice([(cx - 23 * k) * S, (cy - 34 * k) * S, (cx + 23 * k) * S, (cy + 4 * k) * S], 180, 360, fill=linea)
        r(d, cx - 27 * k, cy - 16 * k, cx + 25 * k, cy - 12 * k, linea, 1)
    else:
        d.pieslice([(cx - 20 * k) * S, (cy - 27 * k) * S, (cx + 20 * k) * S, (cy + 8 * k) * S], 185, 355, fill=linea)
        d.pieslice([(cx - 17 * k) * S, (cy - 17 * k) * S, (cx + 17 * k) * S, (cy + 8 * k) * S], 180, 360, fill=(214, 198, 170))
    for s in (-1, 1):
        d.ellipse([(cx + s * 8 * k - 2.4 * k) * S, (cy - 4 * k) * S, (cx + s * 8 * k + 2.4 * k) * S, (cy) * S], fill=linea)
        d.line([(cx + s * 4 * k) * S, (cy - 7 * k + c.uniform(-1, 1)) * S, (cx + s * 13 * k) * S, (cy - 9 * k) * S], fill=linea, width=int(2 * S * k))
    d.line([(cx) * S, (cy - 2 * k) * S, (cx + 3 * k) * S, (cy + 7 * k) * S, (cx - 1 * k) * S, (cy + 8 * k) * S], fill=linea, width=int(1.3 * S * k))
    d.line([(cx - 7 * k) * S, (cy + 15 * k) * S, (cx + 7 * k) * S, (cy + 14 * k) * S], fill=linea, width=int(1.8 * S * k))
    if seme in (1, 2):                                                # baffi
        d.pieslice([(cx - 10 * k) * S, (cy + 8 * k) * S, (cx + 10 * k) * S, (cy + 17 * k) * S], 180, 360, fill=linea)
    if seme == 3:
        d.line([(cx + 9 * k) * S, (cy + 2 * k) * S, (cx + 14 * k) * S, (cy + 13 * k) * S], fill=(150, 60, 50), width=int(1.5 * S))


def fogli():
    im = Image.new("RGB", (LARGO * S, ALTO * S), PANNA)
    caso = random.Random(6)

    def pezzo(nome, fondo):
        w, h = POSTI[nome][2:]
        t = Image.new("RGB", (w * S, h * S), fondo)
        return t, ImageDraw.Draw(t), w, h

    def metti(nome, t):
        im.paste(t, (POSTI[nome][0] * S, POSTI[nome][1] * S))

    for i, (chi, dove, quanto) in enumerate((("GLI ESATTORI", "cava di tufo", 800), ("IL CORRIERE", "Soleto, sotto la guglia", 1000), ("I TAGLIEGGIATORI", "porto di Gallipoli", 1400), ("LA BANDA", "castello di Copertino", 1800))):
        t, d, w, h = pezzo(f"taglia{i}", ((240, 232, 206), (244, 238, 220), (236, 226, 198), (242, 234, 212))[i])
        r(d, 0, 0, w, 24, ROSSO)
        scrivi(d, w / 2, 12, "RICERCATI" if i != 1 else "RICERCATO", "Oswald.ttf", 18, PANNA, w - 8)
        if i == 1:
            volto(d, w / 2, 62, 1.15, 2)
        else:
            for k, s in ((0, (-27, 4)), (1, (27, 4)), (2, (0, -2))):
                volto(d, w / 2 + s[0], 62 + s[1], 0.82, (k * 2 + i) % 5 + 1)
        scrivi(d, w / 2, 106, chi, "ArchivoBlack.ttf", 13, NERO, w - 8)
        scrivi(d, w / 2, 121, dove, "Poppins-Medium.ttf", 9, NERO, w - 8)
        scrivi(d, w / 2, 139, "RICOMPENSA", "Oswald.ttf", 14, ROSSO, w - 8)
        metti(f"taglia{i}", t)

    t, d, w, h = pezzo("targa", BLU)
    d.rectangle([3 * S, 3 * S, (w - 3) * S, (h - 3) * S], outline=ORO, width=int(1.6 * S))
    scrivi(d, w / 2, 25, "CARABINIERI", "Marcellus.ttf", 29, ORO, w - 20)
    scrivi(d, w / 2, 48, "COMPAGNIA DI GALATINA", "Marcellus.ttf", 13, PANNA, w - 20)
    metti("targa", t)

    t, d, w, h = pezzo("carta", (176, 206, 222))                      # la penisola, dalla costa vera del gioco, coi paesi e le puntine
    mondo = json.load(open(os.path.join(DATI, "world.json"), encoding="utf-8"))
    costa = mondo.get("coastline") or []
    ll = [(p["lon"], p["lat"]) for p in costa] if costa and isinstance(costa[0], dict) else list(zip(costa[1::2], costa[0::2]))
    if ll:
        x0, x1, y0, y1 = 17.62, 18.58, 39.76, 40.55
        k = min((w - 12) / ((x1 - x0) * 0.764), (h - 12) / (y1 - y0))
        q = lambda lo, la: (((lo - (x0 + x1) / 2) * 0.764 * k + w / 2) * S, (h / 2 - (la - (y0 + y1) / 2) * k) * S)
        d.polygon([q(*p) for p in ll], fill=(232, 222, 190), outline=(110, 96, 70))
        for a in mondo["towns"]:
            x, y = q(a["lon"], a["lat"])
            g = 2.2 * S
            d.ellipse([x - g, y - g, x + g, y + g], fill=(120, 90, 60))
            if a["id"] in ("lecce", "galatina", "gallipoli", "otranto", "nardo", "copertino", "maglie", "leuca", "tricase"):
                scrivi(d, x / S + 2, y / S - 6, a["name"].split(" (")[0], "Oswald.ttf", 8, NERO)
            if a["id"] in ("galatina", "copertino", "gallipoli", "soleto"):
                d.ellipse([x - 3.6 * S, y - 3.6 * S, x + 3.6 * S, y + 3.6 * S], fill=ROSSO)
    d.rectangle([0, 0, w * S - 1, h * S - 1], outline=(110, 96, 70), width=2 * S)
    scrivi(d, 40, 186, "TERRA D'OTRANTO", "Marcellus.ttf", 9, NERO, 74)
    metti("carta", t)

    t, d, w, h = pezzo("numero", (14, 14, 16))
    scrivi(d, w / 2, 15, "SERVIAMO IL N.", "Oswald.ttf", 13, (255, 190, 90), w - 10)
    scrivi(d, w / 2, 54, "04", "PressStart2P.ttf", 40, (255, 60, 40), w - 14)
    metti("numero", t)
    t, d, w, h = pezzo("verbale", (236, 240, 246))
    r(d, 0, 0, w, 12, BLU)
    scrivi(d, w / 2, 6, "DENUNCIA N. 4417", "Oswald.ttf", 8, PANNA, w - 6)
    for k, c in enumerate(("Oggetto: Ape 50, celeste", "Rubata: tre volte", "Ritrovata: due", "Testimoni: tutto il bar", "Hanno visto: niente")):
        d.text((5 * S, (17 + k * 12) * S), c, font=__import__("radio_texture").car("Poppins-Medium.ttf", 6.6), fill=NERO)
    r(d, 5, 79, 40, 85, (60, 140, 80), 1)
    metti("verbale", t)
    t, d, w, h = pezzo("desktop", (30, 52, 104))
    for k in range(9):
        r(d, 6 + k % 3 * 14, 8 + k // 3 * 18, 15 + k % 3 * 14, 17 + k // 3 * 18, ((236, 200, 90), (220, 224, 232), (120, 190, 240))[k % 3], 1)
    r(d, 50, 20, 90, 60, (238, 240, 244), 1)
    r(d, 50, 20, 90, 26, (80, 120, 200), 1)
    for k in range(5):                                                # il solitario
        r(d, 53 + k * 7, 30, 59 + k * 7, 39 + k * 3, (40, 130, 70) if k % 2 else ROSSO)
    r(d, 0, 81, w, h, (16, 24, 48))
    metti("desktop", t)

    t, d, w, h = pezzo("legge", (246, 244, 236))
    scrivi(d, w / 2, 16, "AVVISO", "ArchivoBlack.ttf", 20, ROSSO)
    for k, c in enumerate(("Le denunce contro ignoti", "si fanno il martedì.", "Quelle contro il vicino", "tutti i giorni, in fila.")):
        scrivi(d, w / 2, 38 + k * 15, c, "Poppins-Medium.ttf", 11, NERO, w - 12)
    scrivi(d, w / 2, 102, "Il Comandante", "GreatVibes.ttf", 13, BLU)
    metti("legge", t)
    t, d, w, h = pezzo("smarrita", (252, 236, 150))
    scrivi(d, w / 2, 14, "SMARRITA", "ArchivoBlack.ttf", 16, NERO, w - 8)
    r(d, 24, 44, 80, 66, (236, 236, 232), 5)                           # la Panda bianca
    r(d, 34, 32, 70, 50, (236, 236, 232), 4)
    r(d, 38, 35, 51, 46, (90, 110, 130), 1)
    r(d, 54, 35, 66, 46, (90, 110, 130), 1)
    for x in (36, 68):
        d.ellipse([(x - 6) * S, 60 * S, (x + 6) * S, 72 * S], fill=NERO)
    scrivi(d, w / 2, 84, "auto bianca, tipo utilitaria", "Poppins-Medium.ttf", 7.5, NERO, w - 8)
    scrivi(d, w / 2, 97, "dentro c'era mio suocero", "Poppins-Medium.ttf", 7.5, NERO, w - 8)
    metti("smarrita", t)
    t, d, w, h = pezzo("fumo", PANNA)
    d.ellipse([22 * S, 8 * S, 82 * S, 68 * S], outline=ROSSO, width=7 * S)
    r(d, 32, 34, 72, 41, (250, 250, 250))
    r(d, 64, 34, 72, 41, (230, 130, 60))
    d.line([33 * S, 19 * S, 71 * S, 57 * S], fill=ROSSO, width=7 * S)
    scrivi(d, w / 2, 82, "VIETATO FUMARE", "Oswald.ttf", 13, NERO, w - 8)
    scrivi(d, w / 2, 98, "anche al Maresciallo", "Poppins-Medium.ttf", 8, NERO, w - 8)
    metti("fumo", t)
    t, d, w, h = pezzo("calendario", (248, 246, 240))
    r(d, 0, 0, w, 82, BLU)
    d.polygon([(0, 82 * S), (30 * S, 44 * S), (52 * S, 66 * S), (74 * S, 36 * S), (w * S, 82 * S)], fill=(60, 84, 140))
    d.ellipse([70 * S, 10 * S, 90 * S, 30 * S], fill=ORO)
    scrivi(d, w / 2, 92, "AGOSTO", "Oswald.ttf", 12, ROSSO)
    for k in range(31):
        scrivi(d, 11 + k % 7 * 13.6, 104 + k // 7 * 9.4, str(k + 1), "Oswald.ttf", 7.5, ROSSO if k in (14, 15) or k % 7 == 6 else NERO)
    metti("calendario", t)

    for q in range(2):                                                # faldoni di taglio
        t, d, w, h = pezzo(f"faldoni{q}", (40, 36, 34))
        x = 1
        while x < w - 12:
            l = caso.choice((12, 14, 14, 17))
            c = caso.choice(((52, 84, 134), (150, 48, 40), (70, 106, 80), (190, 160, 96), (90, 90, 98), (52, 84, 134)))
            giu = caso.choice((2, 2, 4))
            r(d, x, giu, x + l, h, c)
            r(d, x + 2, 12 + giu, x + l - 2, 34, (244, 240, 228))
            for k in range(3):
                r(d, x + 3.5, 16 + giu + k * 5, x + l - 3.5, 17.5 + giu + k * 5, (110, 110, 120))
            d.ellipse([(x + l / 2 - 2.6) * S, 52 * S, (x + l / 2 + 2.6) * S, 57.2 * S], fill=(24, 24, 26))
            x += l + 0.7
        metti(f"faldoni{q}", t)

    t, d, w, h = pezzo("reato", (214, 176, 120))
    r(d, 8, 8, w - 8, h - 8, (250, 246, 234))
    scrivi(d, w / 2, 24, "CORPO DEL REATO", "Oswald.ttf", 15, ROSSO, w - 24)
    scrivi(d, w / 2, 44, "non mangiare", "Poppins-Medium.ttf", 11, NERO, w - 24)
    metti("reato", t)
    t, d, w, h = pezzo("sportello", BLU)
    scrivi(d, w / 2, 17, "DENUNCE", "ArchivoBlack.ttf", 22, PANNA, w - 12)
    scrivi(d, w / 2, 37, "si prega di non urlare", "Poppins-Medium.ttf", 10, ORO, w - 12)
    metti("sportello", t)
    t, d, w, h = pezzo("uscita", (20, 120, 62))
    scrivi(d, w / 2, h / 2 - 2, "USCITA", "ArchivoBlack.ttf", 27, (255, 255, 255), w - 20)
    metti("uscita", t)
    t, d, w, h = pezzo("privato", (236, 236, 230))
    scrivi(d, w / 2, 16, "MAR. GRECO", "ArchivoBlack.ttf", 20, NERO, w - 14)
    scrivi(d, w / 2, 36, "bussare piano", "Poppins-Medium.ttf", 11, NERO, w - 14)
    metti("privato", t)
    t, d, w, h = pezzo("taglie", ROSSO)
    scrivi(d, w / 2, 21, "BACHECA TAGLIE", "ArchivoBlack.ttf", 23, PANNA, w - 14)
    metti("taglie", t)

    t, d, w, h = pezzo("cella", (206, 196, 170))                      # il muro della cella: giorni contati e scritte
    for k in range(900):
        x, y, g = caso.randrange(w), caso.randrange(h), caso.randint(-10, 8)
        r(d, x, y, x + caso.randint(1, 6), y + caso.randint(1, 3), (206 + g, 196 + g, 170 + g))
    for g in range(9):
        x, y = 18 + g % 5 * 30, 20 + g // 5 * 24
        for k in range(4):
            d.line([(x + k * 5) * S, y * S, (x + k * 5 + 1) * S, (y + 15) * S], fill=(96, 84, 70), width=int(1.2 * S))
        if g < 8:
            d.line([(x - 3) * S, (y + 12) * S, (x + 19) * S, (y + 3) * S], fill=(96, 84, 70), width=int(1.2 * S))
    for x, y, che, px in ((270, 26, "ERA GIÀ ROTTA", 22), (90, 92, "il vigile ha ragione,", 15), (92, 108, "ma non gliela do", 15), (280, 64, "il caffè qui è buono", 17), (292, 100, "GINO ♥ NESSUNO", 15)):
        scrivi(d, x, y, che.replace(" ♥ ", " ama "), "CaveatBrush.ttf", px, (88, 76, 66))
    metti("cella", t)

    for q in range(2):
        t, d, w, h = pezzo(f"diploma{q}", (244, 236, 214))
        d.rectangle([5 * S, 5 * S, (w - 5) * S, (h - 5) * S], outline=ORO, width=int(1.4 * S))
        scrivi(d, w / 2, 20, ("Encomio", "Attestato")[q], "GreatVibes.ttf", 21, BLU)
        scrivi(d, w / 2, 40, ("al Mar. GRECO", "di Pazienza")[q], "Marcellus.ttf", 11, NERO, w - 18)
        scrivi(d, w / 2, 54, ("per trent'anni a Galatina", "ventimila denunce ascoltate")[q], "Poppins-Medium.ttf", 7, NERO, w - 16)
        d.ellipse([(w - 30) * S, (h - 28) * S, (w - 14) * S, (h - 12) * S], fill=ROSSO)
        metti(f"diploma{q}", t)

    t, d, w, h = pezzo("italia", (244, 244, 240))
    r(d, 0, 0, w / 3, h, (20, 130, 70))
    r(d, w * 2 / 3, 0, w, h, (200, 40, 46))
    metti("italia", t)
    t, d, w, h = pezzo("europa", (20, 50, 150))
    for k in range(12):
        a = k * math.tau / 12
        x, y = w / 2 + 21 * math.cos(a), h / 2 + 21 * math.sin(a)
        d.polygon([((x + (4.6 if q % 2 == 0 else 1.8) * math.sin(q * math.pi / 5)) * S, (y - (4.6 if q % 2 == 0 else 1.8) * math.cos(q * math.pi / 5)) * S) for q in range(10)], fill=(250, 210, 50))
    metti("europa", t)
    t, d, w, h = pezzo("sughero", (196, 146, 92))
    for k in range(2600):
        x, y, g = caso.uniform(0, w), caso.uniform(0, h), caso.randint(-30, 22)
        r(d, x, y, x + 1.4, y + 1.4, (196 + g, 146 + g, 92 + g))
    metti("sughero", t)
    t, d, w, h = pezzo("tastiera", (206, 204, 194))
    for k in range(4):
        for q in range(15):
            r(d, 6 + q * 12, 6 + k * 11, 16 + q * 12, 15 + k * 11, (238, 236, 226), 1.5)
    r(d, 50, 50, 126, 59, (238, 236, 226), 1.5)
    metti("tastiera", t)
    t, d, w, h = pezzo("materasso", (226, 222, 208))
    for k in range(16):
        r(d, k * 12, 0, k * 12 + 4, h, (96, 120, 160))
    metti("materasso", t)
    t, d, w, h = pezzo("anguria", (58, 120, 52))                      # la buccia, a strisce frastagliate
    for k in range(8):
        x = k * 12 + 6
        bordo = [(x + s * (2.6 + caso.uniform(-1.3, 1.5)), y) for s, ys in ((-1, range(0, 65, 4)), (1, range(64, -1, -4))) for y in ys]
        d.polygon([(a * S, b * S) for a, b in bordo], fill=(24, 66, 34))
    for k in range(260):
        x, y = caso.uniform(0, w), caso.uniform(0, h)
        r(d, x, y, x + 0.8, y + 1.4, (88, 148, 70))
    metti("anguria", t)
    t, d, w, h = pezzo("estintore", ROSSO)
    r(d, 24, 16, 36, 46, PANNA, 4)
    r(d, 26, 9, 34, 15, PANNA, 1)
    d.line([34 * S, 11 * S, 43 * S, 14 * S, 43 * S, 30 * S], fill=PANNA, width=int(2.4 * S), joint="curve")
    d.rectangle([2 * S, 2 * S, (w - 2) * S, (h - 2) * S], outline=PANNA, width=S)
    metti("estintore", t)
    im.resize((LARGO * 2, ALTO * 2), Image.LANCZOS).save(os.path.join(USCITA, "cas_fogli.png"))


def graniglia():
    """Marmette di graniglia da 40 cm, 2 per lato: cemento chiaro, sassolini di marmo di tutte le misure, la fuga scura e il bordo un po' consumato."""
    n, s = 1024, 2
    caso = random.Random(9)
    l = n * s // 2
    im = Image.new("RGB", (n * s, n * s), (120, 112, 101))
    for q in range(4):
        b = (-9, 5, 8, -3)[q]
        lastra = Image.new("RGB", (l, l), (200 + b, 191 + b, 176 + b))
        d = ImageDraw.Draw(lastra)
        for grandi, quanti in (((1.5, 4), 5200), ((4, 9), 1500), ((9, 17), 260)):
            for k in range(quanti):
                x, y, g = caso.uniform(0, l), caso.uniform(0, l), caso.uniform(*grandi) * s / 2
                c = caso.choice(((234, 228, 215), (234, 228, 215), (160, 151, 140), (112, 105, 99), (181, 138, 112), (224, 212, 190), (134, 137, 140)))
                a = caso.uniform(0, 6.3)
                d.polygon([(x + g * caso.uniform(0.6, 1.2) * math.cos(a + e), y + g * caso.uniform(0.6, 1.2) * math.sin(a + e)) for e in (0, 1.3, 2.6, 4, 5.2)], fill=c)
        x, y = q % 2 * l, q // 2 * l
        f = 3 * s // 2
        im.paste(Image.blend(lastra, Image.new("RGB", (l, l), (150, 141, 128)), 0.45), (x, y))
        im.paste(lastra.crop((0, 0, l - 4 * f, l - 4 * f)), (x + 2 * f, y + 2 * f))
        d = ImageDraw.Draw(im)
        d.rectangle([x, y, x + l - 1, y + l - 1], outline=(104, 96, 86), width=f)
    im.resize((n, n), Image.LANCZOS).save(os.path.join(USCITA, "cas_graniglia.png"))


def bandiere():
    """Italia ed Europa, 1,5 x 1 m l'una: trama della stoffa, orli cuciti, la fascia dell'asta."""
    import numpy as np
    l, h = 768, 512
    im = Image.new("RGB", (l * 2, h * 2))
    for x, c in enumerate(((0, 140, 69), (244, 245, 240), (205, 33, 42))):
        im.paste(c, (x * 512, 0, x * 512 + 512, h))
    eu = Image.new("RGB", (l * 4, h * 4), (0, 51, 153))
    d = ImageDraw.Draw(eu)
    for k in range(12):
        a = k * math.tau / 12
        cx, cy = (l / 2 + h / 3 * math.sin(a)) * 4, (h / 2 - h / 3 * math.cos(a)) * 4
        d.polygon([q for i in range(10) for q in (cx + (h / 18 if i % 2 == 0 else h / 18 * 0.382) * 4 * math.sin(i * math.pi / 5), cy - (h / 18 if i % 2 == 0 else h / 18 * 0.382) * 4 * math.cos(i * math.pi / 5))], fill=(255, 204, 0))
    im.paste(im.crop((0, 0, 1536, h)).resize((l, h), Image.LANCZOS), (0, 0))
    im.paste(eu.resize((l, h), Image.LANCZOS), (l, 0))
    a = np.asarray(im.crop((0, 0, l * 2, h)), float)
    yy, xx = np.mgrid[0:h, 0:l * 2]
    x1 = xx % l
    trama = 0.965 + 0.035 * np.where((xx // 2 + yy // 2) % 2 == 0, 1, -1) * 0.6 + np.random.default_rng(3).normal(0, 0.012, (h, l * 2))
    orlo = np.minimum(np.minimum(yy, h - 1 - yy), l - 1 - x1)
    trama = trama * np.where(orlo < 9, 0.93, 1) * np.where((orlo > 7) & (orlo < 10) & ((xx + yy) % 8 < 5), 0.84, 1)
    a = a * trama[..., None]
    a[x1 < 16] = (np.array([238, 236, 228]) * trama[..., None])[x1 < 16]      # la fascia di tela dove passa l'asta
    Image.fromarray(np.clip(a, 0, 255).astype("uint8")).resize((1024, 512), Image.LANCZOS).save(os.path.join(USCITA, "cas_bandiere.png"))


if __name__ == "__main__":
    fogli()
    graniglia()
    bandiere()
