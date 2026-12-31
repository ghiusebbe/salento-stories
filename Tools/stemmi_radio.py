#!/usr/bin/env python3
"""I loghi delle radio per la ruota: smalto e cromo come gli stemmi delle marche (Tools/stemmi.py), figure in rilievo.

Scrive Assets/Salento/Resources/Salento/Hud/radio_<nome>.png (256 px, sfondo trasparente).
Quattro sagome diverse, col nome su una fascia davanti: nella ruota sono alti un centinaio di punti e si deve leggere quello.
Il tamburello di Radio Norma è quello del logo del gioco; le altre figure vengono da Tools/sorgenti/hud/radio (LEGGIMI.md).

Uso:  python3 Tools/stemmi_radio.py [nome...]                    tutti, o solo quelli scritti (norma grecia teleramo eden spenta)
      python3 Tools/stemmi_radio.py --prova <cartella> [nome...]  a 768 px in un'altra cartella, senza toccare il gioco
Serve: pip install numpy pillow scipy fonttools
"""
import sys

from genera_hud import HUD, _sagoma
from stemmi import *

L, C, CREMA = 1200, 600, (.93, .87, .72)
SCURO = (.085, .070, .065)


def fondo(colore, seme):
    """Il bollo della radio spenta. Cornice di cromo, corona di smalto colorato per il nome, e la sagoma del campo in mezzo."""
    t = Tela(L, L)
    i = cornice(t, t.ovale(C, C, 590, 590), 46, seme)
    t.metti(i, smalto(t, i, colore, seme))
    crepe(t, i, 170, seme + 2)
    return t, t.ovale(C, C, 372, 372)


def campo(t, m, colore, seme):
    pezzo(t, allarga(m, 13), 9, ombra=(0, 6, 8, .4))
    t.metti(m, smalto(t, m, colore, seme, .32, .08), contatto=.25)


def nome(t, sopra, sotto, carattere, corpo=150, colore=CREMA, passo=1.5, peso=None, giu=0):
    """Il nome lungo la corona: sopra dritto, sotto rovesciato perché si legga."""
    def posa(m, seme):
        m = allarga(m, 2)
        t.metti(m, smalto(t, m, colore, seme, .05, .04), (4, 7, 6, .6), .45)
    posa(t.arco(sopra, corpo, C, C, 457, passo, peso, carattere), 5)
    if sotto:
        f = ImageFont.truetype(os.path.join(CARATTERI, carattere), int(corpo * 1.4))
        if peso: f.set_variation_by_axes([peso])
        larghi, alto = [f.getlength(c) * passo * .97 for c in sotto], f.getbbox("E", anchor="ms")
        a, o = sum(larghi) / 2, np.zeros((L, L), np.uint8)
        for c, w in zip(sotto, larghi):
            g = Image.new("L", (L, L))
            ImageDraw.Draw(g).text((C, C + 457 + giu + (alto[3] - alto[1]) / 2), c, font=f, fill=255, anchor="ms")
            o = np.maximum(o, np.asarray(g.rotate(-math.degrees((a - w / 2) / 457), center=(C, C), resample=Image.BICUBIC)))
            a -= w
        posa(o > 127, 6)


def figura(t, quale, lato, cx, cy):
    """Una sagoma di game-icons.net, larga (o alta) `lato`."""
    m = _sagoma(quale, 1024, "radio")
    ys, xs = np.nonzero(m)
    im = Image.fromarray((m[ys.min():ys.max() + 1, xs.min():xs.max() + 1] * 255).astype(np.uint8))
    k = lato / max(im.size)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    o = Image.new("L", (L, L))
    o.paste(im, (round(cx - im.width / 2), round(cy - im.height / 2)))
    return np.asarray(o) > 127


def smaltata(t, m, colore, seme=7, bordo=10):
    """Figura di smalto con l'orlo scuro e un po' di luce sulla gobba."""
    t.metti(allarga(m, bordo), tinta(t, SCURO), (6, 10, 8, .5), .3)
    luce = .26 * np.clip(rilievo(m, "gonfio", 30, .8, 4) @ RIFLESSO, 0, 1)**12
    t.metti(m, smalto(t, m, colore, seme, .12, .05) + luce[..., None])


def sagomato(t, m, colore, seme, larg=30):
    """Il corpo di un logo che non è tondo: orlo di cromo che segue la sagoma e smalto dentro. Restituisce il campo."""
    i = cornice(t, m, larg, seme)
    t.metti(i, smalto(t, i, colore, seme))
    crepe(t, i, 170, seme + 2)
    return i


def cartello(t, scritta, cy, w, h, colore, larg, carattere, lettere=CREMA, peso=None, gradi=0., spazio=0., seme=11, grasso=3):
    """La fascia col nome, che passa davanti a tutto: è la cosa che si deve leggere nella ruota."""
    def gira(m):
        return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).rotate(gradi, center=(C, cy), resample=Image.BICUBIC)) > 127
    m = gira(t.rett(C, cy, w, h, 26))
    t.metti(allarga(m, 9), tinta(t, SCURO), (0, 14, 14, .6), .5)
    pezzo(t, m, 9, ombra=None)
    m = stringi(m, 13)
    t.metti(m, smalto(t, m, colore, seme, .22, .10))
    x = allarga(gira(t.testo(scritta, larg, C, cy, spazio, peso, carattere)), grasso)
    t.metti(x, smalto(t, x, lettere, seme + 1, .05, .04), (4, 7, 6, .6), .45)


def foglia(t, x, y, lungo, largo, gradi):
    a, meta = math.radians(gradi), [(lungo * k / 20, largo / 2 * math.sin(math.pi * (k / 20) ** .8)) for k in range(21)]
    return t.poli([(x + u * math.cos(a) - v * math.sin(a), y - u * math.sin(a) - v * math.cos(a)) for u, v in meta + [(u, -v) for u, v in meta[::-1]]])


def norma():
    """Il tamburello della pizzica, con la pelle rossa e il nome di traverso."""
    t = Tela(L, L)
    pelle = t.ovale(C, C, 440, 440)
    t.metti(pelle, smalto(t, pelle, (.66, .085, .070), 3))
    raggi = pelle & (np.cos(np.arctan2(t.Y - C, t.X - C) * 12) > .25)
    t.metti(raggi, smalto(t, pelle, (.80, .17, .09), 4))
    anello = np.asarray(Image.open(os.path.join(HUD, "tamburello.png")).convert("RGBA").resize((1190, 1190), Image.LANCZOS), np.float32) / 255
    z = slice(5, 1195)
    t.c[z, z] = t.c[z, z] * (1 - anello[..., 3:]) + anello[..., :3] * anello[..., 3:]
    t.a[z, z] = np.maximum(t.a[z, z], anello[..., 3])
    r = allarga(t.testo("RADIO", 430, C, 385, .10, None, "Rye.ttf"), 3)
    t.metti(allarga(r, 9), tinta(t, SCURO), (4, 7, 6, .4))
    t.metti(r, smalto(t, r, CREMA, 8, .05, .04))
    cartello(t, "NORMA", 640, 1150, 330, (.93, .86, .68), 1010, "Rye.ttf", (.62, .075, .06), gradi=7, grasso=5)
    return t


def grecia():
    """Un sole greco a punte, il microfono d'epoca e la greca sopra e sotto il nome."""
    t = Tela(L, L)
    punte = t.poli([(C + (596 if k % 2 else 470) * math.sin(math.pi * k / 16), C - (596 if k % 2 else 470) * math.cos(math.pi * k / 16)) for k in range(32)])
    m = sagomato(t, liscia(punte, 7), (.95, .72, .18), 4, 26)
    disco = t.ovale(C, C, 420, 420)
    pezzo(t, allarga(disco, 12), 10, ombra=(0, 6, 8, .4))
    t.metti(disco, smalto(t, disco, (.075, .30, .66), 5), contatto=.25)
    smaltata(t, figura(t, "microfono", 640, C, 470), (.90, .90, .88), 9, 14)
    cartello(t, "GRECÌA", 800, 1130, 350, (.94, .94, .92), 960, "ArchivoBlack.ttf", (.06, .20, .50), grasso=2)
    q = 1040 / 16                                                                          # la greca: un gancio ogni passo
    for y0, verso in ((646, 1), (954, -1)):
        for k in range(16):
            x0 = C - 520 + q * k
            g = np.zeros((L, L), bool)
            for x, y, w, h in ((0, 0, q, 7), (0, 0, 8, 27), (0, 20, 40, 7), (33, 11, 8, 16), (18, 11, 20, 6)):
                y = y if verso > 0 else -y - h
                g[round(y0 + y):round(y0 + y + h), round(x0 + x):round(x0 + x + w)] = True
            t.metti(g, tinta(t, (.10, .33, .66)))
    return t


def teleramo():
    """Il televisore di una volta: per antenne due rami d'ulivo, sullo schermo il pallone giallorosso."""
    t = Tela(L, L)
    for s in (-1, 1):
        x1, y1 = C + s * 400, 150
        for passata in (0, 1):                                                             # prima gli orli scuri, poi i colori
            ramo = t.poli([(C + s * 40 - 9, 350), (C + s * 40 + 9, 350), (x1 + 6, y1), (x1 - 6, y1)])
            pezzi = [(ramo, (.36, .25, .12))]
            for k in range(5):
                u = .22 + .165 * k
                x, y = C + s * 40 + (x1 - C - s * 40) * u, 350 + (y1 - 350) * u
                a = 29 if s > 0 else 151
                pezzi += [(foglia(t, x, y, 132, 56, a + 50), (.36, .52, .17)), (foglia(t, x, y, 132, 56, a - 50), (.27, .43, .14))]
            pezzi.append((foglia(t, x1, y1 + 14, 110, 50, 29 if s > 0 else 151), (.36, .52, .17)))
            for m, c in pezzi:
                if passata:
                    t.metti(m, smalto(t, m, c, 8, .14, .05))
                else:
                    t.metti(allarga(m, 9), tinta(t, SCURO))
    for s in (-1, 1):
        g = t.poli([(C + s * 330, 1090), (C + s * 400, 1090), (C + s * 440, 1190), (C + s * 400, 1190)])
        t.metti(allarga(g, 9), tinta(t, SCURO))
        t.metti(g, smalto(t, g, (.30, .15, .07), 8))
    sagomato(t, t.rett(C, 710, 1180, 780, 120), (.62, .070, .080), 6, 34)
    sch = liscia(t.rett(C, 590, 860, 440, 130), 16)
    pezzo(t, allarga(sch, 15), 12, ombra=(0, 6, 8, .4))
    t.metti(sch, smalto(t, sch, (.95, .73, .18), 7, .34, .10), contatto=.3)
    palla = t.ovale(C, 590, 180, 180)
    t.metti(allarga(palla, 12), tinta(t, SCURO), (6, 10, 9, .55), .4)
    t.metti(palla, smalto(t, palla, (.96, .94, .88), 9, .25, .08))
    toppe = figura(t, "pallone", 350, C, 590) & palla
    luce = .20 * np.clip(rilievo(palla, "gonfio", 170, 1., 12) @ RIFLESSO, 0, 1)**10
    t.metti(toppe, smalto(t, palla, (.62, .06, .07), 10, .25, .06) + luce[..., None])
    for y in (500, 590):
        k = t.ovale(1107, y, 32, 32)
        pezzo(t, k, 14, ORO)
    cartello(t, "TELERAMO", 950, 1150, 240, (.10, .085, .080), 1040, "Oswald.ttf", (.97, .78, .22), 700, spazio=.02, grasso=4)
    return t


def eden():
    """Una pala di fico d'India verde, gialla e rossa, coi frutti in testa e le cuffie."""
    t = Tela(L, L)
    arco = t.ovale(C, 590, 545, 520) & ~t.ovale(C, 590, 480, 455) & (t.Y < 640)
    t.metti(allarga(arco, 10), tinta(t, SCURO))
    pezzo(t, arco, 26, ombra=None)
    for x, y, g in ((420, 215, 18), (600, 160, 0), (780, 215, -18)):
        a = math.radians(g)
        dx, dy = t.X - x, t.Y - y
        u, v = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        f = (u / 78) ** 2 + (v / 122) ** 2 <= 1
        smaltata(t, f, (.80, .13, .10), 6, 10)
        t.metti(((u / 40) ** 2 + ((v + 104) / 15) ** 2 <= 1), tinta(t, (.42, .05, .05)))
        for p, q in ((-34, -20), (32, -30), (0, 20)):
            t.metti((u - p) ** 2 + (v - q) ** 2 <= 70, tinta(t, (.98, .82, .45)))
    pala = liscia(t.poli([(C + (410 + 40 * math.sin(k)) * math.cos(k) , 700 - 455 * math.sin(k)) for k in np.linspace(0, 2 * math.pi, 200)]), 6)
    i = sagomato(t, pala, (.95, .74, .16), 8, 28)
    for sopra, colore in ((True, (.14, .47, .20)), (False, (.75, .10, .08))):
        curva = 34 * np.cos((t.X - C) / 260)
        fascia = i & ((t.Y < 520 - curva) if sopra else (t.Y > 930 + curva))
        t.metti(fascia, smalto(t, i, colore, 8))
    for y in range(330, 1140, 95):                                                         # le spine, a ciuffi di tre
        for x in range(290 + (y // 95 % 2) * 65, 960, 130):
            if stringi(i, 34)[y, x]:
                for g in (-28, 0, 28):
                    t.metti(foglia(t, x, y, 34, 9, 90 + g), tinta(t, (.98, .95, .82)), (2, 3, 2, .5))
    for s in (-1, 1):
        c = t.rett(C + s * 505, 690, 165, 330, 70)
        smaltata(t, c, (.13, .12, .12), 9, 11)
        pezzo(t, t.rett(C + s * 545, 690, 34, 210, 16), 12)
    cartello(t, "EDEN", 725, 1010, 350, (.085, .085, .080), 850, "Bungee.ttf", (.97, .78, .20), grasso=2)
    return t


def spenta():
    t, m = fondo((.20, .185, .175), 8)
    nome(t, "SPENTA", None, "Oswald.ttf", 120, (.70, .67, .62), 1.8, 600)
    campo(t, m, (.10, .092, .088), 9)
    smaltata(t, figura(t, "spenta", 500, C, C), (.74, .71, .66), 9, 9)
    return t


LOGHI = {f.__name__: f for f in (norma, grecia, teleramo, eden, spenta)}

if __name__ == "__main__":
    arg, cartella, lato = sys.argv[1:], HUD, 256
    if arg[:1] == ["--prova"]:
        cartella, lato, arg = arg[1], 768, arg[2:]
        os.makedirs(cartella, exist_ok=True)
    for q in arg or LOGHI:
        salva(LOGHI[q](), "radio_" + q, [cartella], lato)
