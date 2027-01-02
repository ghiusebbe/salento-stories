#!/usr/bin/env python3
"""
Le magliette di Uccio: stoffa, taglio e stampa sulle immagini della maglietta Rocketbox (Male_Adult_16, MIT).

    python3 Tools/magliette.py <cartella con m019_body_color.tga e _normal.tga> [id ...] [--fuori <cartella>]

  Scrive <fuori>/<id>_tex/m019_body_{color,normal}.png. Il modello e' sempre uccio_su_maglietta.fbx: cambia solo la cartella.
  Le stampe (utente, gennaio 2027) NON devono sembrare fatte dall'IA: ogni maglietta copia un TIPO che esiste (college, palestra,
  staff di festa, surf a righe, baseball, torneo, officina, concerto, souvenir) e non due volte lo stesso. Uno o due inchiostri
  pieni, scritte vere del posto; niente mascotte, retini, ombre o proverbi. Niente marchi veri: solo nomi del gioco o di paesi.
  A PIOMBO: la stampa non segue la pelle del modello (le lettere si storcevano su petto e scapole) ma la maglietta che cade, con le
  braccia giu': Tools/sorgenti/magliette/forma.npz dice per ogni punto dell'immagine quanto sta di lato (misurato sulla stoffa) e a che
  altezza. Se cambia il modello si rifa': python3 Tools/magliette.py --forma <uccio_su_maglietta*.fbx>
  Gli altri gruppi (strada, sport, base) stanno in Tools/magliette_gruppi.py: qui ci sono le vintage e gli attrezzi.
  Serve: pip install numpy pillow scipy
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

QUI = os.path.dirname(os.path.abspath(__file__))
N = 2048
FORMA = os.path.join(QUI, "sorgenti", "magliette", "forma%s.npz")   # una per taglio: "", "_oversize", "_lunga"...
BLU, BIANCO, ROSSO, NERO, CREMA = (28, 44, 76), (238, 236, 228), (168, 30, 36), (24, 24, 26), (236, 224, 196)


class Stampa:
    """Un foglio trasparente di 2800 pixel: righe di testo, dritte o ad arco, una tinta per volta."""
    def __init__(self, alto=3000):
        self.im, self.l = Image.new("RGBA", (2800, alto), (0, 0, 0, 0)), 2800

    def maschera(self, testo, base, px, car="Graduate-Regular", raggio=None, spazio=0, grasso=0, alta=1., x=None, larga=None):
        f = lambda q: ImageFont.truetype(os.path.join(QUI, "caratteri", car + ".ttf"), q)
        conta = lambda q: sum(f(q).getlength(c) for c in testo) + spazio * (len(testo) - 1)
        if larga: px = int(px * (larga - spazio * (len(testo) - 1)) / (conta(px) - spazio * (len(testo) - 1)))
        t = Image.new("L", self.im.size, 0); cx = self.l / 2 if x is None else x
        if not raggio and not spazio:                   # corsivi e righe semplici: il testo intero, le lettere restano legate
            pezzi = [(testo, f(px).getlength(testo))]
        else: pezzi = [(c, f(px).getlength(c)) for c in testo]
        giu = -(sum(w + spazio for _, w in pezzi) - spazio) / 2
        for c, w in pezzi:
            m = Image.new("L", (int(w) + 2 * px, px * 3), 0)
            ImageDraw.Draw(m).text((px, px * 2), c, font=f(px), fill=255, anchor="ls")
            if grasso: m = Image.fromarray(nd.maximum_filter(np.asarray(m), grasso | 1))
            m = m.resize((m.width, round(m.height * alta)), Image.LANCZOS)
            o = (round(cx + (0 if raggio else giu + w / 2) - w / 2 - px), round(base - px * 2 * alta))
            if raggio:
                z = Image.new("L", t.size, 0); z.paste(m, o)
                z = z.rotate(-math.degrees((giu + w / 2) / raggio), Image.BICUBIC, center=(cx, base + raggio))
                t.paste(255, (0, 0), z)
            else: t.paste(255, o, m)
            giu += w + spazio
        return t

    def tinta(self, m, colore): self.im.paste(tuple(colore) + (255,), (0, 0), m if isinstance(m, Image.Image) else Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)))
    def riga(self, testo, base, px, colore, **k): self.tinta(self.maschera(testo, base, px, **k), colore)
    def barra(self, x0, y0, x1, y1, colore): ImageDraw.Draw(self.im).rectangle((x0, y0, x1, y1), fill=tuple(colore) + (255,))

    def filo(self, testo, base, px, colore, strati, **k):
        """Lettere piene, stacco di stoffa e contorno fuori; dentro G e A niente schegge."""
        pieno, stacco, fuori = (np.asarray(self.maschera(testo, base, px, grasso=g, **k), np.float32) / 255 for g in strati)
        lab, _ = nd.label(stacco < .5)
        self.tinta(np.maximum(pieno, np.minimum(fuori, 1 - stacco) * nd.binary_dilation(lab == lab[0, 0], iterations=3)), colore)

    def finita(self):
        b = self.im.getbbox()
        assert b[0] > 0 and b[1] > 0 and b[2] < self.l and b[3] < self.im.height, "stampa tagliata dal bordo del foglio"
        return self.im.crop(b)


def college():
    """Felpa di squadra: nome ad arco col filo attorno, anno fra due righe (1793: Galatina diventa citta')."""
    s = Stampa()
    s.filo("GALATINA", 860, 428, BLU, (41, 79, 121), raggio=3000, spazio=56, alta=1.28)
    s.riga("1793", 1290, 300, BLU, spazio=48, grasso=23, alta=1.28)
    for x in (660, 1880): s.barra(x, 1134, x + 260, 1162, BLU)
    return s.finita()


def palestra():
    """Ora di ginnastica, anni '80: PROPRIETA' DI ..., nome, taglia in un ovale, materia sotto."""
    s = Stampa()
    s.riga("LICEO VALLONE", 690, 262, ROSSO, car="ArchivoBlack", raggio=2300, spazio=12)
    d = ImageDraw.Draw(s.im)
    d.ellipse((980, 800, 1820, 1290), outline=ROSSO + (255,), width=34)
    s.riga("XL", 1175, 360, ROSSO, grasso=23)
    s.riga("EDUCAZIONE FISICA", 1560, 250, ROSSO, car="ArchivoBlack", larga=2300)
    s.riga("GALATINA", 1810, 200, ROSSO, car="ArchivoBlack", larga=1150)
    return s.finita()


def festa():
    s = Stampa()
    s.riga("FESTA PATRONALE", 500, 250, NERO, car="BebasNeue", larga=1900)
    s.riga("SANTI PIETRO E PAOLO", 780, 250, NERO, car="BebasNeue", larga=1900)
    s.barra(450, 850, 2350, 872, NERO)
    s.riga("GALATINA  28 - 29 - 30 GIUGNO", 1075, 200, NERO, car="BebasNeue", larga=1900)
    return s.finita()


def staff():
    s = Stampa(); s.riga("STAFF", 1200, 900, NERO, car="ArchivoBlack", larga=2500); return s.finita()


def surf():
    s = Stampa(); s.riga("Gallipoli", 1200, 700, (30, 62, 84), car="Shrikhand", larga=2300); return s.finita()


def baseball():
    """Corsivo in salita con la coda sotto, e il numero piccolo a lato."""
    s = Stampa()
    m = np.asarray(s.maschera("Galatone", 1200, 700, car="OleoScript-Bold", larga=2100), np.float32) / 255
    c = Image.new("L", s.im.size, 0)
    su = [(2440 - 1830 * t, 1215 + 150 * math.sin(math.pi * min(1, t * .9)) + 60 * t) for t in np.linspace(0, 1, 60)]
    giu = [(x + 20, y + 14 + 92 * math.sin(math.pi * min(1, .12 + .88 * (1 - i / 59))) ** .8) for i, (x, y) in enumerate(su)]
    ImageDraw.Draw(c).polygon(su + giu[::-1], fill=255)
    t = Image.fromarray((np.maximum(m, np.asarray(c, np.float32) / 255) * 255).astype(np.uint8)).rotate(9, Image.BICUBIC, center=(1400, 1200))
    s.tinta(t, BLU)
    s.riga("17", 2060, 480, BLU, grasso=35, x=1980)
    return s.finita()


def torneo():
    s = Stampa()
    s.riga("TORNEO DI CALCETTO", 500, 250, BIANCO, car="Oswald", grasso=9, larga=2000)
    s.riga("RIONI DI ARADEO", 800, 250, BIANCO, car="Oswald", grasso=9, larga=2000)
    s.riga("ESTATE '94", 1200, 250, BIANCO, car="Oswald", grasso=13, larga=1500)
    return s.finita()


def dieci():
    s = Stampa(); s.riga("10", 2000, 1500, BIANCO, car="ArchivoBlack"); return s.finita()


def officina(grande):
    s = Stampa(); g = (236, 184, 40)
    if not grande:
        s.riga("Don Mimmo", 1200, 600, g, car="OleoScript-Bold", larga=2000); return s.finita()
    s.riga("OFFICINA", 500, 300, BIANCO, car="ArchivoBlack", larga=2300)
    s.riga("Don Mimmo", 1000, 600, g, car="OleoScript-Bold", larga=2300)
    s.barra(250, 1180, 2550, 1206, BIANCO)
    s.riga("MECCANICA - GOMME - CARROZZERIA", 1390, 200, BIANCO, car="Oswald", larga=2300)
    s.riga("GALATINA (LE)", 1640, 200, BIANCO, car="Oswald", larga=1000)
    return s.finita()


def concerto():
    s = Stampa()
    s.riga("PIZZICA", 800, 700, BIANCO, car="BebasNeue", larga=2300)
    s.riga("IN PIAZZA", 1400, 700, ROSSO, car="BebasNeue", larga=2300)
    s.riga("RADIO NORMA  -  ESTATE SALENTINA", 1680, 150, BIANCO, car="BebasNeue", larga=2300)
    return s.finita()


def date():
    s = Stampa(3000); y = 400
    s.riga("PIZZICA IN PIAZZA", y, 300, ROSSO, car="BebasNeue", larga=2100)
    for g, p in (("12/7", "GALATONE"), ("19/7", "MARTANO"), ("26/7", "OTRANTO"), ("2/8", "GALLIPOLI"), ("9/8", "NARDÒ"), ("16/8", "MAGLIE"), ("23/8", "LECCE"), ("30/8", "GALATINA")):
        y += 270
        for t, x, a in ((g, 560, "ls"), (p, 1050, "ls")):
            ImageDraw.Draw(s.im).text((x, y), t, font=ImageFont.truetype(os.path.join(QUI, "caratteri", "BebasNeue.ttf"), 260), fill=BIANCO + (255,), anchor=a)
    return s.finita()


def souvenir():
    """Bancarella sul lungomare: il nome ripetuto in quattro colori."""
    s = Stampa(); cols = ((222, 92, 58), (232, 158, 58), (40, 138, 142), (30, 74, 118))
    for i, c in enumerate(cols):
        b, k = 500 + i * 400, dict(car="Righteous", larga=2400)
        m = np.asarray(s.maschera("OTRANTO", b, 500, grasso=9, **k), np.float32) / 255
        s.tinta(m, c)
    s.riga("SALENTO - ITALIA", 1950, 200, cols[3], car="Poppins-Medium", grasso=7, spazio=14)
    return s.finita()


# --- i paesi grandi (almeno tre a testa) e quelli medi (una): ogni volta un tipo diverso, legato a una cosa vera del posto
def colonna(colore, car, *righe):
    """Righe centrate una sotto l'altra: (testo, linea di base, larghezza[, quanto ingrossare])."""
    s = Stampa()
    for t, b, larga, *g in righe: s.riga(t, b, 400, colore, car=car, larga=larga, grasso=(g or [0])[0])
    return s


def cartapesta():
    """Lecce: il timbro tondo della bottega (quella del gioco)."""
    s = Stampa(); c = (150, 62, 40); d = ImageDraw.Draw(s.im)
    for a, w in ((1180, 40), (1110, 12), (640, 12)): d.ellipse((1400 - a, 1500 - a, 1400 + a, 1500 + a), outline=c + (255,), width=w)
    s.riga("BOTTEGA DELLA", 1500 - 760, 290, c, car="Oswald", raggio=760, spazio=38, grasso=9)
    s.riga("CARTAPESTA", 1500 + 975, 290, c, car="Oswald", raggio=-975, spazio=60, grasso=9)
    s.riga("LECCE", 1640, 420, c, car="Oswald", grasso=13, larga=960)
    return s.finita()


def monumenti():
    """Lecce: l'elenco con la e commerciale, da negozio di museo."""
    s = Stampa(); f = ImageFont.truetype(os.path.join(QUI, "caratteri", "Poppins-Medium.ttf"), 300)
    for i, t in enumerate(("Santa Croce&", "Porta Napoli&", "San Matteo&", "Sant'Oronzo.")): ImageDraw.Draw(s.im).text((300, 500 + i * 350), t, font=f, fill=(70, 52, 38, 255), anchor="ls")
    return s.finita()


def nardo():
    """Il nome in verticale, lungo un fianco."""
    s = Stampa(3600)
    for i, l in enumerate("NARDÒ"): s.riga(l, 800 + i * 590, 600, (232, 226, 210), car="ArchivoBlack")
    return s.finita()


def selvaggio():
    """Nardo': la maglietta del parco."""
    c = (38, 82, 50); s = colonna(c, "Righteous", ("PORTOSELVAGGIO", 900, 2300), ("NARDÒ", 1560, 1300))
    s.riga("PARCO NATURALE", 560, 210, c, car="Poppins-Medium", spazio=60, grasso=9)
    for i, h in enumerate((44, 30, 18)): s.barra(250, 1010 + i * 62, 2550, 1010 + i * 62 + h, c)
    return s.finita()


def vela(dietro):
    """Tricase Porto: la scuola di vela; dietro il numero della randa."""
    c = (26, 48, 92)
    if dietro: return colonna(c, "ArchivoBlack", ("ITA", 800, 1100), ("739", 1560, 1700)).finita()
    s = colonna(c, "JosefinSans-SemiBold", ("SCUOLA VELA", 700, 2300, 15), ("TRICASE PORTO", 1130, 2300, 15))
    s.barra(250, 780, 2550, 806, (190, 40, 44)); s.barra(250, 838, 2550, 864, c); return s.finita()


def campo():
    s = colonna(BIANCO, "LilitaOne", ("TRICASE", 1050, 2200), ("ESTATE 1989", 1380, 1700))
    s.riga("CAMPO SCUOLA", 430, 300, BIANCO, car="LilitaOne", raggio=2600, spazio=24); return s.finita()


def ciclisti():
    """Casarano: la fascia sul petto delle maglie da corridore."""
    s = Stampa(); c = (150, 26, 34)
    s.riga("GRUPPO CICLISTICO", 500, 200, c, car="JosefinSans-SemiBold", grasso=11, larga=1900)
    s.riga("CASARANO", 860, 300, c, car="ArchivoBlack", larga=2300); return s.finita()


def scarpe():
    """Casarano: il paese delle fabbriche di scarpe."""
    c = (40, 44, 52); s = colonna(c, "Oswald", ("CALZATURIFICIO", 520, 2300, 9), ("CASARANO", 1010, 2300, 13), ("REPARTO SUOLE", 1330, 1500, 7))
    ImageDraw.Draw(s.im).rectangle((130, 120, 2670, 1450), outline=c + (255,), width=30); return s.finita()


def csrn():
    return colonna((236, 232, 220), "Antonio-Bold", ("CSRN", 1300, 2300), ("CASARANO, LE", 1560, 1100)).finita()


def est():
    """Otranto: il comune piu' a est d'Italia."""
    s = Stampa(); c = (206, 74, 40); s.riga("EST", 1500, 1000, c, car="ArchivoBlack", larga=2400)
    s.riga("Otranto  18\u00b029' E", 1800, 200, c, car="Poppins-Medium", larga=2400); return s.finita()


def sub(grande):
    """Otranto: il centro immersioni, con la bandiera dei sub (rossa, diagonale bianca)."""
    s = Stampa(); d = ImageDraw.Draw(s.im); d.rectangle((700, 200, 2100, 1150), fill=(196, 32, 40, 255))
    d.polygon(((700, 200), (980, 200), (2100, 960), (2100, 1150), (1820, 1150), (700, 390)), fill=BIANCO + (255,))
    if grande:
        s.riga("OTRANTO", 1620, 400, BIANCO, car="ArchivoBlack", larga=2300); s.riga("CENTRO IMMERSIONI", 1880, 300, BIANCO, car="ArchivoBlack", larga=2300)
    return s.finita()


def maglie():
    """Una maglia con scritto Maglie: fatta come l'etichetta cucita dentro."""
    s = Stampa(); c = (30, 30, 32); ImageDraw.Draw(s.im).rectangle((300, 300, 2500, 1560), outline=c + (255,), width=26)
    s.riga("MAGLIE", 820, 400, c, car="Poppins-Medium", grasso=17, larga=1800)
    s.barra(500, 930, 2300, 942, c)
    s.riga("100% COTONE", 1160, 200, c, car="CourierPrime", grasso=7, larga=1300); s.riga("LAVARE A 30\u00b0", 1400, 200, c, car="CourierPrime", grasso=7, larga=1300)
    return s.finita()


def autoscuola(dietro):
    """Maglie: il regalo dell'autoscuola, dietro la P dei principianti."""
    if dietro:
        s = Stampa(); s.barra(700, 400, 2100, 2200, BIANCO); s.riga("P", 1870, 1750, NERO, car="ArchivoBlack"); return s.finita()
    return colonna(BIANCO, "Overpass", ("AUTOSCUOLA", 500, 2300, 21), ("MAGLIE", 1000, 2300, 31), ("PATENTI A - B - C", 1260, 1900, 9)).finita()


def nastro():
    s = Stampa(); s.riga("MAGLIE   MAGLIE   MAGLIE   MAGLIE   MAGLIE", 500, 200, BIANCO, car="Poppins-Medium", grasso=3, larga=2760); return s.finita()


def pallavolo():
    """Copertino: nome sopra, numero grande col filo."""
    s = colonna(BIANCO, "Graduate-Regular", ("COPERTINO", 560, 2300, 23), ("PALLAVOLO", 2060, 1500, 13))
    s.filo("7", 1700, 900, BIANCO, (61, 111, 161), alta=1.1); return s.finita()


def maturita(dietro):
    """Copertino: la maglietta della quinta, dietro i nomi di tutti."""
    c = (250, 214, 60)
    if not dietro: return colonna(c, "TitanOne-Regular", ("QUINTA B", 700, 2300), ("MATURITÀ '97", 1120, 2300), ("COPERTINO", 1400, 1400)).finita()
    s = colonna(c, "TitanOne-Regular", ("SIAMO FUORI!", 500, 2400)); f = ImageFont.truetype(os.path.join(QUI, "caratteri", "CaveatBrush.ttf"), 290)
    for i, n in enumerate("Antonio Anna Cosimo Chiara Giuseppe Daniela Luigi Elisa Marco Lucia Pierpaolo Serena Salvatore Tiziana".split()):
        ImageDraw.Draw(s.im).text((300 + (i % 2) * 1250, 860 + (i // 2) * 270), n, font=f, fill=BIANCO + (255,), anchor="ls")
    return s.finita()


def pesce():
    """Gallipoli: l'etichetta piena, lettere a vuoto."""
    s = Stampa(); s.barra(200, 300, 2600, 1200, (22, 72, 138))
    s.riga("MERCATO DEL PESCE", 690, 300, BIANCO, car="Poppins-Medium", grasso=9, larga=2050)
    s.riga("GALLIPOLI", 1050, 300, BIANCO, car="Poppins-Medium", grasso=9, larga=2050); return s.finita()


def notte():
    """Gallipoli: serate di fine anni '90."""
    s = Stampa(); s.riga("Gallipoli", 800, 700, (240, 70, 150), car="MrDafoe", larga=2400)
    s.riga("BY NIGHT", 1130, 200, (70, 214, 220), car="Audiowide", larga=1500); s.riga("ESTATE 99", 1370, 150, BIANCO, car="Audiowide", larga=1000); return s.finita()


def kallipolis():
    """Il nome greco di Gallipoli: la citta' bella."""
    s = Stampa(); s.riga("KALLIPOLIS", 700, 400, BIANCO, car="Cinzel", larga=2500, grasso=9); s.riga("città bella", 1060, 200, BIANCO, car="Poppins-Medium", larga=1000); return s.finita()


def banda(dietro):
    """Squinzano: paese di bande da giro."""
    o = (226, 178, 74)
    if dietro: return colonna(o, "PlayfairDisplay-Bold", ("GRANCASSA", 900, 2300, 9)).finita()
    s = colonna(o, "PlayfairDisplay-Bold", ("BANDA", 800, 1500, 9), ("CITTÀ DI SQUINZANO", 1150, 2000, 7)); s.barra(400, 890, 2400, 908, o); return s.finita()


def vendemmia():
    s = Stampa(); c = (104, 24, 46); s.riga("Vendemmia", 800, 600, c, car="Yesteryear", larga=2300)
    s.riga("SALICE SALENTINO", 1160, 200, c, car="Oswald", grasso=7, larga=2000); s.riga("1998", 1480, 260, c, car="Oswald", spazio=40, grasso=9); return s.finita()


def tennis():
    return colonna((24, 84, 56), "DMSerifDisplay", ("CIRCOLO TENNIS", 500, 2000), ("Ugento", 1000, 1500)).finita()


def volo():
    """San Pancrazio: la vecchia pista dei bombardieri, scritta a mascherina."""
    return colonna((222, 212, 178), "BlackOpsOne", ("CAMPO DI VOLO", 600, 2100), ("SAN PANCRAZIO", 950, 2400), ("1943", 1400, 1000)).finita()


def cutrofiano():
    """Il paese dei vasai: terracotta su terracotta."""
    s = Stampa(); c = (226, 176, 142); s.riga("terra cotta", 700, 500, c, car="DMSerifDisplay", larga=2300)
    s.riga("CUTROFIANO", 960, 150, c, car="Poppins-Medium", spazio=70); return s.finita()


def leuca():
    return colonna((240, 236, 222), "Poppins-Medium", ("leuca", 700, 1100), ("39\u00b048'N  18\u00b022'E", 1060, 2300)).finita()


# --- la linea nuova (negozio normale): oggi si vendono tinte unite, loghi piccoli, blocchi di colore, righe marinare, tessuti lavati.
def scritta(testo, colore, car="Poppins-Medium", spazio=0, grasso=0, alta=1.):
    s = Stampa(); s.riga(testo, 1400, 500, colore, car=car, spazio=spazio, grasso=grasso, alta=alta, larga=2300); return s.finita()


def controra():
    """La schiena: una parola grande, l'orario sotto e il paese. Le ore in cui al Salento non si chiama nessuno."""
    s = Stampa(); c = (38, 64, 52)
    s.riga("controra", 800, 600, c, car="PaytoneOne", larga=2500)
    s.barra(150, 960, 2650, 976, c)
    d = ImageDraw.Draw(s.im); f = ImageFont.truetype(os.path.join(QUI, "caratteri", "Poppins-Medium.ttf"), 190)
    d.text((150, 1210), "14:00 - 17:00", font=f, fill=c + (255,), anchor="ls"); d.text((2650, 1210), "Salento", font=f, fill=c + (255,), anchor="rs")
    return s.finita()


def forma(fbx, nome):
    """Da modello in piedi, a braccia giu', a forma.npz: lato e altezza (decimi di millimetro) per ogni punto del busto, 1 ogni 4 pixel."""
    import fbx_corpo as F
    c = F.Corpo(fbx); v = c.posa(*F.Clip("Gesto_Fermo_Loop").a(0)); q = N // 4
    uv = c.uvc[c.c] * [q, -q] + [0, q]; p = np.stack([-v[:, 0], v[:, 1], v[:, 2]], 1)[c.t]
    m = uv.mean(1); corpo = np.array(["body" in c.mat[k].lower() for k in c.m])
    M = np.full((q, q, 5), np.nan); c.posa(); T = np.stack([np.abs(c.posa()[:, 0]), c.posa()[:, 1]], 1)[c.t]      # anche dov'e' nella posa a T
    p = np.concatenate([p, T], 2)
    for t, w in zip(uv[corpo], p[corpo]):
        a, b = np.floor(t.min(0) - 1).astype(int), np.ceil(t.max(0) + 1).astype(int)
        gx, gy = np.meshgrid(np.arange(max(a[0], 0), min(b[0], q)), np.arange(max(a[1], 0), min(b[1], q)))
        A = np.array([t[1] - t[0], t[2] - t[0]]).T
        if abs(np.linalg.det(A)) < 1e-9: continue
        k = np.linalg.solve(A, np.stack([gx.ravel() + .5 - t[0, 0], gy.ravel() + .5 - t[0, 1]]))
        d = (k[0] > -.02) & (k[1] > -.02) & (k.sum(0) < 1.02)
        M[gy.ravel()[d], gx.ravel()[d]] = w[0] + k[:, d].T @ np.array([w[1] - w[0], w[2] - w[0]])
    vuoti = np.isnan(M[..., 0]); i = nd.distance_transform_edt(vuoti, return_distances=False, return_indices=True); M = M[i[0], i[1]]
    T_ = M[..., 3:]; S = M[:, ::-1]; X, Z, P = (M[..., 0] - S[..., 0]) / 2, (M[..., 1] + S[..., 1]) / 2, (M[..., 2] + S[..., 2]) / 2   # tolta la torsione della posa
    lato = np.empty_like(X); riga = np.arange(q) > 235; busto = np.abs(np.arange(q) - q / 2)[None] < 92
    for davanti in (True, False):                       # la curva del petto (o della schiena) svolta in piano: le lettere di lato non si stringono
        z = (riga == davanti)[:, None] & busto & ~vuoti & (Z > 1.18) & (Z < 1.38); bordi = np.arange(0, .24, .01)
        prof = np.array([np.median(P[z & (np.abs(X) >= a) & (np.abs(X) < a + .01)]) if (z & (np.abs(X) >= a) & (np.abs(X) < a + .01)).any() else np.nan for a in bordi])
        ok = ~np.isnan(prof); prof = nd.gaussian_filter1d(np.interp(bordi, bordi[ok], prof[ok]), 1.5)
        arco = np.r_[0, np.cumsum(np.hypot(.01, np.diff(prof)))]
        l = np.sign(X) * np.interp(np.abs(X), bordi, arco); lato[riga == davanti] = l[riga == davanti]
    lato[~riga] *= -1
    np.savez_compressed(FORMA % nome, tx=(T_[..., 0] * 1e4).astype(np.int16), ty=(T_[..., 1] * 1e4).astype(np.int16), lato=(lato * 1e4).astype(np.int16), alto=(Z * 1e4).astype(np.int16))
    print("forma", nome, "lato", lato[~vuoti].min(), lato[~vuoti].max(), "alto", Z[~vuoti].min(), Z[~vuoti].max())


def piombo(fit="", quali=("lato", "alto")):
    """Lato e altezza in pixel di stampa (11 al centimetro), a piena grandezza; tx e ty: dove sta nella posa a T."""
    f = np.load(FORMA % fit); g = (np.mgrid[0:N, 0:N] + .5) / 4 - .5
    return [nd.map_coordinates(f[k].astype(np.float32) * .11, g, order=1, mode="nearest") for k in quali]


def taglio(fit, st, pieghe, orlo, r):
    """Dove c'e' stoffa, pieghe e bordi per manica lunga e canotta: il modello e' quasi lo stesso, cambia che cosa e' coperto."""
    if fit not in ("_lunga", "_canotta"): return st, pieghe, orlo
    yy, xx = np.mgrid[0:N, 0:N]; tx, ty = piombo(fit, ("tx", "ty")); st, pieghe, orlo = st[..., 0].copy(), pieghe.copy(), orlo[..., 0].copy()
    lati = ((xx < 690) | (xx > 1358)) & (yy > 850); d = 1100.                       # pixel per metro
    if fit == "_lunga":
        braccio = lati & (yy > 1112) & (ty > 1.25 * d); orlo[braccio] = 0; st[braccio] = np.clip((.692 * d - tx[braccio]) / 1.5 + .5, 0, 1)
        caso = np.random.default_rng(5); g = nd.gaussian_filter(caso.normal(0, 1, (N, N)).astype(np.float32), (7, 46)); g /= g.std()
        f = 1 + g * (.035 + .085 * np.exp(-((tx - .47 * d) / 75) ** 2)) + .22 * (r[..., 1] - .5)
        k = np.clip((yy - 1085) / 60., 0, 1); pieghe = np.where(lati, pieghe * (1 - k) + f * k, pieghe)
        orlo = np.where(braccio, np.clip((tx - .655 * d) / 1.5, 0, 1), orlo)        # il polsino
        vicino = np.where(lati, np.clip(1.6 - np.abs(yy - 1180) / 90., 0, 1), 0); pieghe = 1 + (pieghe - 1) * (1 - vicino)      # dove la manica corta si salda al braccio: liscio, se no si vede la riga
        r[:] = r * (1 - vicino[..., None]) + np.array([.5, .5, 1.], np.float32) * vicino[..., None]
    else:
        torso = (xx > 640) & (xx < 1400); x = np.abs(xx - 1024.)   # disegnata nell'immagine: la spalla e' alla riga 960, davanti sotto
        giro = np.interp(yy, [700, 730, 775, 840, 900, 960, 1015, 1065, 1110, 1145, 1166], [300, 244, 212, 192, 183, 180, 176, 180, 200, 240, 300])
        pieno = torso & (x < giro) & (np.hypot(x / 114, (yy - 950) / np.where(yy > 950, 165., 78.)) > 1)
        dentro = nd.gaussian_filter(nd.distance_transform_edt(pieno) - nd.distance_transform_edt(~pieno), 1.2)
        dentro = np.where(torso, dentro, -99.)
        via = np.clip(.5 - dentro / 1.6, 0, 1); liscia = 1. + .18 * (nd.gaussian_filter(pieghe, 14) - 1)
        st = np.where(torso, st * (1 - via), 0 * st); orlo = np.where(torso, np.clip((13 - dentro) / 1.5, 0, 1), 0)
        k = np.where(lati, np.clip((1400 - yy) / 165., 0, 1), via > .5)[..., None]; r[:] = r * (1 - k) + np.array([.5, .5, 1.], np.float32) * k      # sulla pelle niente pieghe di stoffa
        return st[..., None], np.where(via > .5, liscia, pieghe), orlo[..., None]
    return st[..., None], pieghe, orlo[..., None]


def stoffa_e_rilievo(da):
    """Toglie stampa straniera, marchietto e orologio; da' immagine, rilievo, maschera della stoffa, pieghe e girocollo."""
    apri = lambda q: np.asarray(Image.open(os.path.join(da, "m019_body_%s.tga" % q)).convert("RGB"), np.float32) / 255
    c, r = apri("color").copy(), apri("normal").copy()
    yy, xx = np.mgrid[0:N, 0:N]
    c[1180:, 1480:] = c[1180:, :568][:, ::-1]           # il braccio con l'orologio = specchio dell'altro
    m = r[1180:, :568][:, ::-1].copy(); m[..., 0] = 1 - m[..., 0]; r[1180:, 1480:] = m
    luce = c @ np.array([.3, .59, .11], np.float32)
    st = (c[..., 2] > c[..., 0] * 1.12) & (c[..., 2] > .06)
    st &= ((xx > 640) & (xx < 1400) & (yy < 1790)) | ((yy > 860) & (yy < 1230) & ((xx < 660) | (xx > 1390)))
    st = nd.binary_closing(nd.binary_opening(st), iterations=6) | st
    buco = ((xx > 870) & (xx < 1180) & (yy > 1075) & (yy < 1520)) | ((xx > 1000) & (xx < 1060) & (yy > 860) & (yy < 915))
    ok = (st & ~buco).astype(np.float32); num = np.zeros_like(luce); den = np.zeros_like(luce)
    for s, p in ((14, 1), (40, .02), (120, .0004)):     # si riempie da intorno, le pieghe tornano dal rilievo
        num += p * nd.gaussian_filter(luce * ok, s); den += p * nd.gaussian_filter(ok, s)
    nx, ny = (r[..., 0] - .5) * 2, (r[..., 1] - .5) * 2
    pieno = num / np.maximum(den, 1e-9) * (1 + .22 * nd.gaussian_filter(ny, 1.5) + .1 * nd.gaussian_filter(nx, 1.5))
    a = nd.gaussian_filter(buco.astype(np.float32), 5)
    luce = luce * (1 - a) + pieno * a
    pieghe = luce / np.median(luce[st & (yy > 950) & (yy < 1700) & (xx > 800) & (xx < 1250)])
    collo = (xx > 930) & (xx < 1120) & (yy > 920) & (yy < 1042) & (pieghe < .72)
    lab, _ = nd.label(nd.binary_closing(collo, iterations=4))
    collo = nd.binary_fill_holes(lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    giro = np.clip(18.5 - nd.distance_transform_edt(~collo), 0, 1)
    orlo = np.maximum(giro, np.clip((yy - 1124.) / 1.5, 0, 1) * ((xx < 660) | (xx > 1390)) * (yy < 1230))
    return c, r, nd.gaussian_filter(st.astype(np.float32), .8)[..., None], pieghe, orlo[..., None], xx


RIGHE = ((0, 44, (206, 84, 44)), (50, 88, (232, 160, 62)), (94, 122, (240, 208, 128)), (128, 150, (66, 142, 146)), (156, 170, (30, 62, 84)))


def veste(pieghe, orlo, xx, base, bordo=None, melange=0., fit="", davanti=None, dietro=None, raglan=None, righe=None,
          marinare=None, sotto=None, fianchi=None, lavata=0., taschino=False, trama=None, maniche=None):
    """davanti / dietro: (stampa, larga, quanto sotto il collo[, spostata verso il cuore]), in pixel: circa 11 per centimetro; anche una lista.
    trama(lato, giu, davanti): coppie (dove, colore) sul busto, in pixel dal centro e sotto l'ascella."""
    yy = np.mgrid[0:N, 0:N][0]; torso = (xx > 640) & (xx < 1400)
    caso = np.random.default_rng(7); rum = lambda s: nd.gaussian_filter(caso.normal(0, 1, (N, N)).astype(np.float32), s)
    fino, fili = rum(.8), rum((.9, 4.5)) + .7 * rum((4, 1.)); fino /= fino.std(); fili /= fili.std()
    lato, alto = piombo(fit)
    alb = np.broadcast_to(np.array(base, np.float32), (N, N, 3)).copy()
    if raglan:                                          # la manica colorata arriva al collo, tagliata in diagonale
        t = np.where(yy > 965, (yy - 965) / 185., (965 - yy) / 250.)
        alb[(~torso & (yy < 1300)) | (torso & (t < 1) & (np.abs(xx - 1024) > 92 + 180 * t))] = raglan
    for a, b, c in righe or ():                         # girano attorno al petto: davanti e dietro alla stessa distanza dall'ascella
        d = alto[1165, 1024] - alto                     # la stessa altezza tutto attorno
        alb[torso & (d >= a) & (d < b)] = np.array(c) / 255.
    giu_ = alto[1165, 1024] - alto                          # pixel di stampa sotto l'ascella
    ombra = np.ones((N, N), np.float32)
    if marinare:                                        # righe da 1 cm ogni 2,6, dal petto in giu'; sulle maniche seguono il braccio
        m = (torso & (giu_ > -45) & (np.mod(giu_ + 45, 29) < 11)) | (~torso & (yy > 985) & (yy < 1112) & (np.mod(yy - 985, 29) < 11))
        alb[m] = marinare
    for dove, c in trama(lato, giu_, yy >= 940) if trama else ():
        m = (torso * np.clip(dove, 0, 1).astype(np.float32))[..., None]; alb = alb * (1 - m) + np.array(c, np.float32) * m
    if maniche: alb[~torso] = maniche
    if sotto:                                           # due colori a blocchi, con la cucitura
        alb[torso & (giu_ > 40)] = sotto; ombra *= 1 - .35 * (torso & (np.abs(giu_ - 40) < 1.6))
    if fianchi:                                         # maglia tecnica: pannelli ai lati e cucitura piatta
        bordo_ = 214 + 14 * np.cos(giu_ / 90.) + .9 * np.clip(20 - giu_, 0, 60); alb[torso & (np.abs(lato) > bordo_) & (giu_ > -20)] = fianchi
        ombra *= 1 - .3 * (torso & (np.abs(np.abs(lato) - bordo_) < 1.5) & (giu_ > -20))
    if lavata:                                          # tinta in capo: chiazze larghe e creste scolorite
        g = rum(26) ; g2 = rum(7); g = g / g.std() + .5 * g2 / g2.std()
        alb *= (1 + lavata * g + 1.6 * lavata * np.clip(pieghe - 1, -.3, .3) / .15)[..., None]
    if taschino:                                        # 10 x 11,5 cm, sul cuore, punta bassa; cuciture e ombra, niente colore diverso
        u, w = lato - 92, alto[1042, 1024] - 92 - alto
        fuori = np.maximum(np.maximum(np.abs(u) - 54, -w), w - 118 + np.abs(u) * .28) * np.where(yy >= 940, 1, np.nan)
        fuori = np.where(torso & np.isfinite(fuori), fuori, 99.)
        ombra *= 1 - .30 * np.exp(-(fuori / 1.6) ** 2) - .16 * np.exp(-((fuori - 3) / 4.) ** 2) * (w > 4)
        ombra *= 1 - .22 * ((fuori < -5) & (fuori > -7)) - .22 * ((np.abs(w - 20) < 1.1) & (fuori < 0))
    alb *= (1 + .018 * fino + melange * fili)[..., None]
    for st, giu in [(q, g) for l, g in ((davanti, False), (dietro, True)) for q in (l if isinstance(l, list) else [l]) if q]:
        (im, larga, y), x0 = st[:3], (st[3:] or (0,))[0]; h = larga * im.height / im.width; su = alto[905 if giu else 1042, 1024] - y
        im = im.resize((larga * 3, round(h * 3)), Image.LANCZOS)
        p = np.pad(np.asarray(im, np.float32) / 255, ((9, 9), (9, 9), (0, 0))); p[..., :3] *= p[..., 3:]
        p = nd.gaussian_filter(p, (1, 1, 0))
        z = torso & ((yy < 940) if giu else (yy >= 940)) & (np.abs(lato - x0) < larga / 2 + 2) & (alto < su + 2) & (alto > su - h - 2)
        q = np.stack([(su - alto[z]) * 3 + 8.5, (lato[z] - x0 + larga / 2) * 3 + 8.5])
        p = np.stack([nd.map_coordinates(p[..., k], q, order=1) for k in range(4)], 1)
        usura = .97 * (1 - .10 * np.clip(np.abs(fino[z]) - 1.3, 0, 1))[:, None]     # lavata qualche volta
        alb[z] = alb[z] * (1 - p[:, 3:] * usura) + p[:, :3] * usura
    b = np.array(bordo or [x * .93 for x in base], np.float32) * (1 + .1 * np.sin(xx * 1.05))[..., None]
    return np.clip((alb * (1 - orlo) + b * orlo) * ombra[..., None] * (np.clip(pieghe, .25, 1.25) ** 1.15)[..., None], 0, 1)


GIALLO = (.80, .80, .06)      # un bianco sopra .80 al sole si brucia e perde le pieghe
# per il negozio dell'usato
USATE = {
    "uccio_maglietta": lambda: dict(base=(.66, .665, .675), bordo=(.11, .17, .29), melange=.05, davanti=(college(), 372, 78)),
    "uccio_maglietta_palestra": lambda: dict(base=(.79, .79, .775), davanti=(palestra(), 305, 85)),
    "uccio_maglietta_festa": lambda: dict(base=GIALLO, davanti=(festa(), 290, 88), dietro=(staff(), 350, 185)),
    "uccio_maglietta_surf": lambda: dict(base=(.80, .75, .645), righe=RIGHE, davanti=(surf(), 330, 310)),
    "uccio_maglietta_baseball": lambda: dict(base=(.79, .78, .755), bordo=(.11, .17, .29), raglan=(.11, .17, .29), davanti=(baseball(), 370, 95)),
    "uccio_maglietta_torneo": lambda: dict(base=(.07, .33, .19), davanti=(torneo(), 285, 90), dietro=(dieci(), 280, 175)),
    "uccio_maglietta_officina": lambda: dict(base=(.10, .15, .27), davanti=(officina(False), 260, 100), dietro=(officina(True), 360, 180)),
    "uccio_maglietta_concerto": lambda: dict(base=(.075, .075, .08), davanti=(concerto(), 300, 88), dietro=(date(), 320, 165)),
    "uccio_maglietta_souvenir": lambda: dict(base=(.79, .79, .78), bordo=(.16, .50, .52), davanti=(souvenir(), 295, 88)),
    "uccio_maglietta_cartapesta": lambda: dict(base=(.80, .76, .67), davanti=(cartapesta(), 250, 80)),
    "uccio_maglietta_selvaggio": lambda: dict(base=(.72, .72, .60), davanti=(selvaggio(), 295, 90)),
    "uccio_maglietta_rugby": lambda: dict(base=(.33, .06, .10), bordo=(.78, .77, .73), righe=[(a, a + 62, (200, 196, 184)) for a in range(-30, 700, 124)], davanti=(scritta("NARDÒ", (200, 196, 184), "Graduate-Regular", grasso=17), 86, 42, 72)),
    "uccio_maglietta_vela": lambda: dict(base=(.55, .69, .80), davanti=(vela(False), 280, 95), dietro=(vela(True), 250, 180)),
    "uccio_maglietta_campo": lambda: dict(base=(.78, .32, .06), davanti=(campo(), 290, 88)),
    "uccio_maglietta_ciclisti": lambda: dict(base=(.13, .22, .46), righe=((-48, 48, (212, 208, 196)),), davanti=(ciclisti(), 250, 66)),
    "uccio_maglietta_scarpe": lambda: dict(base=(.50, .56, .62), davanti=(scarpe(), 260, 90)),
    "uccio_maglietta_sub": lambda: dict(base=(.05, .10, .17), davanti=(sub(False), 62, 85, 88), dietro=(sub(True), 290, 175)),
    "uccio_maglietta_autoscuola": lambda: dict(base=(.62, .08, .09), davanti=(autoscuola(False), 280, 90), dietro=(autoscuola(True), 190, 175)),
    "uccio_maglietta_pallavolo": lambda: dict(base=(.07, .20, .52), bordo=(.79, .79, .78), davanti=(pallavolo(), 230, 75)),
    "uccio_maglietta_maturita": lambda: dict(base=(.24, .10, .40), davanti=(maturita(False), 285, 90), dietro=(maturita(True), 300, 170)),
    "uccio_maglietta_notte": lambda: dict(base=(.07, .07, .08), davanti=(notte(), 300, 88)),
    "uccio_maglietta_banda": lambda: dict(base=(.27, .05, .09), davanti=(banda(False), 285, 90), dietro=(banda(True), 300, 190)),
    "uccio_maglietta_vendemmia": lambda: dict(base=(.74, .72, .66), melange=.025, davanti=(vendemmia(), 290, 90)),
    "uccio_maglietta_tennis": lambda: dict(base=(.80, .80, .78), bordo=(.10, .33, .22), davanti=(tennis(), 105, 85, 82)),
    "uccio_maglietta_volo": lambda: dict(base=(.25, .27, .17), davanti=(volo(), 290, 90)),
}

# per il negozio normale. CIELO e' la catena di abbigliamento del gioco.
NUOVE = {
    "uccio_maglietta_taschino": lambda: dict(base=(.80, .80, .79), bordo=(.77, .77, .76), taschino=True),
    "uccio_maglietta_cielo": lambda: dict(base=(.07, .07, .075), davanti=(scritta("cielo", BIANCO, "Comfortaa-Bold"), 62, 85, 92)),
    "uccio_maglietta_righe": lambda: dict(base=(.80, .785, .74), marinare=(.09, .13, .24)),
    "uccio_maglietta_blocchi": lambda: dict(base=(.80, .77, .69), bordo=(.13, .26, .21), sotto=(.13, .26, .21)),
    "uccio_maglietta_controra": lambda: dict(base=(.79, .75, .66), davanti=(scritta("controra", (38, 64, 52), "PaytoneOne"), 92, 88, 88), dietro=(controra(), 330, 165)),
    "uccio_maglietta_lavata": lambda: dict(base=(.235, .24, .25), lavata=.045, davanti=(scritta("LECCE", (150, 150, 148), "Montserrat", spazio=260, grasso=17), 130, 120)),
    "uccio_maglietta_coordinate": lambda: dict(base=(.46, .52, .43), davanti=(leuca(), 190, 120)),
    "uccio_maglietta_tecnica": lambda: dict(base=(.10, .105, .115), fianchi=(.70, .80, .06), davanti=(scritta("cielo sport", (214, 236, 40), "Comfortaa-Bold"), 88, 85, 88)),
    "uccio_maglietta_scirocco": lambda: dict(base=(.62, .25, .15), davanti=(scritta("SCIROCCO", (240, 228, 204), "Antonio-Bold", alta=1.7), 290, 95)),
    "uccio_maglietta_monumenti": lambda: dict(base=(.72, .66, .54), davanti=(monumenti(), 230, 95)),
    "uccio_maglietta_nardo": lambda: dict(base=(.10, .17, .15), davanti=(nardo(), 62, 75, -95)),
    "uccio_maglietta_trecolori": lambda: dict(base=(.10, .15, .25), righe=((-400, 10, (26, 38, 64)), (10, 125, (206, 198, 178)), (125, 900, (164, 70, 44))), davanti=(scritta("tricase", (26, 38, 64), "Poppins-Medium", grasso=9), 92, 150, 78)),
    "uccio_maglietta_csrn": lambda: dict(base=(.17, .22, .38), davanti=(csrn(), 250, 95)),
    "uccio_maglietta_est": lambda: dict(base=(.80, .79, .76), davanti=(est(), 270, 95)),
    "uccio_maglietta_etichetta": lambda: dict(base=(.78, .77, .74), davanti=(maglie(), 190, 95)),
    "uccio_maglietta_nastro": lambda: dict(base=(.60, .62, .64), righe=((-24, 10, (30, 30, 34)),), davanti=(nastro(), 380, 92)),
    "uccio_maglietta_tono": lambda: dict(base=(.20, .31, .22), davanti=(scritta("COPERTINO", (32, 52, 36), "ArchivoBlack", alta=1.5), 320, 95)),
    "uccio_maglietta_pesce": lambda: dict(base=(.80, .80, .79), davanti=(pesce(), 210, 95)),
    "uccio_maglietta_kallipolis": lambda: dict(base=(.09, .17, .36), davanti=(kallipolis(), 260, 105)),
    "uccio_maglietta_cutrofiano": lambda: dict(base=(.50, .24, .15), lavata=.03, davanti=(cutrofiano(), 230, 105)),
}
MAGLIETTE = {**USATE, **NUOVE}


def main():
    a, pos, fuori = sys.argv[1:], [], os.path.join(QUI, "..", "Assets/Salento/Resources/Salento/Personaggi")
    while a:
        x = a.pop(0)
        if x == "--fuori": fuori = a.pop(0)
        elif x == "--forma": return [forma(f, os.path.basename(f)[18:-4]) for f in a]
        else: pos.append(x)
    if not pos: sys.exit(__doc__)
    c, r, st, pieghe, orlo, xx = stoffa_e_rilievo(pos[0])
    pelle = np.clip(c * np.array([.8213, .7625, .7717], np.float32), 0, 1)      # il colore delle mani di Uccio
    for k in pos[1:] or MAGLIETTE:
        q = MAGLIETTE[k](); rn = r.copy(); s, pg, o = taglio(q.get("fit", ""), st, pieghe, orlo, rn); nuda = pelle
        if q.get("fit") == "_canotta":                  # spalle: il colore del braccio, mosso appena
            tinta = np.median(pelle[1235:1330, 120:480], (0, 1)); yy = np.mgrid[0:N, 0:N][0]; caso = np.random.default_rng(3)
            z = np.where((xx > 640) & (xx < 1400), 0, np.clip((yy - 1235) / 170., 0, 1))[..., None]; z = z * z * (3 - 2 * z)      # sul braccio sfuma nella pelle vera
            mosso = sum(nd.gaussian_filter(caso.normal(0, 1, (N, N)).astype(np.float32), q) * q * w for q, w in ((3, .05), (14, .05)))
            nuda = tinta * (np.clip(nd.gaussian_filter(pg, 9), .9, 1.06) + np.clip(mosso, -.05, .05))[..., None] * (1 - z) + pelle * z
        v = nuda * (1 - s) + veste(pg, o, xx, **q) * s
        d = os.path.join(fuori, k + "_tex"); os.makedirs(d, exist_ok=True)
        for q, im in (("color", v), ("normal", rn)):
            Image.fromarray((im * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(os.path.join(d, "m019_body_%s.png" % q))
        print("fatta", d)


if __name__ == "__main__":
    main()
