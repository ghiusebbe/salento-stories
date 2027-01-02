#!/usr/bin/env python3
"""
Le magliette di Uccio a gruppi, ognuno col suo taglio (utente, gennaio 2027: prima i tagli, poi grafiche in gruppi sensati).

    python3 Tools/magliette_gruppi.py <cartella con m019_body_color.tga e _normal.tga> [gruppo o id ...] [--fuori <cartella>]

  vintage  taglio normale, stampe stile anni '80-'90: quelle di Tools/magliette.py (negozio dell'usato)
  calcio   le dieci squadre delle partite di SalentoBet (SalaBet.cs: stessi colori), ognuna col suo disegno, stemma e sponsor
  tufo     marca di strada, larghe: il quadrato con TU sopra FO
  riccio   marca da skate, larghe: il riccio di mare
  strale   marca sportiva, aderenti e canotta; fa anche le maglie da calcio: il fulmine
  ostro    marca di mare, taglio normale: il tondo con le onde
  geco     marca da polo, pulite: un geco ricamato sul cuore
  base     tinta unita e righe, senza marca in vista (negozio Cielo)
  Ogni marca e' inventata e ha un logo solo, pochi colori e quattro o cinque capi che stanno bene insieme, come una collezione vera: non
  frasi sul Salento (utente: "con piu' criterio, squadre di calcio o brand finti, non per forza reference alle parole").
"""
import functools
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw
from scipy import ndimage as nd

import magliette as M
from magliette import BIANCO, CREMA, NERO, Stampa, scritta

ROSSO, GIALLO, ORO, BLU, VERDE = (200, 30, 40), (244, 206, 44), (236, 196, 40), (22, 50, 128), (20, 92, 50)
f1 = lambda c: tuple(x / 255 for x in c)
AA = 4                          # i loghi si disegnano quattro volte piu' grandi


def foglio(w, h): im = Image.new("L", (w * AA, h * AA), 0); return im, ImageDraw.Draw(im)


def tinta(m, c):
    """Una maschera diventa una stampa di un colore, ritagliata."""
    im = Image.new("RGBA", m.size, tuple(c) + (255,)); im.putalpha(m); return im.crop(m.getbbox())


def accosta(sopra, sotto, larga=1., aria=.18, lato=False):
    """Logo e nome: uno sopra l'altro (larga = nome rispetto al logo) o di fianco (larga = altezza del nome rispetto al logo)."""
    k = larga * (sopra.height / sotto.height if lato else sopra.width / sotto.width); sotto = sotto.resize((round(sotto.width * k), round(sotto.height * k)), Image.LANCZOS)
    if lato: w, h, a, b = sopra.width + round(sopra.height * aria) + sotto.width, max(sopra.height, sotto.height), (0, 0), (sopra.width + round(sopra.height * aria), (sopra.height - sotto.height) // 2)
    else: w = max(sopra.width, sotto.width); g = round(sopra.height * aria); h, a, b = sopra.height + g + sotto.height, ((w - sopra.width) // 2, 0), ((w - sotto.width) // 2, sopra.height + g)
    o = Image.new("RGBA", (w, h), (0, 0, 0, 0)); o.paste(sopra, a, sopra); o.paste(sotto, b, sotto); return o


@functools.lru_cache(None)
def figura(nome):
    """Una sagoma di Tools/sorgenti/insegne (game-icons.net, CC BY 3.0), nera su niente."""
    import lettere
    g = lettere.figura(nome, 1.); im = Image.new("L", (1200, 2400), 0)
    for q in (g.geoms if hasattr(g, "geoms") else [g]) if not isinstance(g, list) else g:
        t = Image.new("L", im.size, 0); d = ImageDraw.Draw(t); fuori, buchi = (q.exterior.coords, [b.coords for b in q.interiors]) if hasattr(q, "exterior") else (q, [])
        d.polygon([(600 + x * 1100, 1200 - y * 1100) for x, y in fuori], fill=255)
        for b in buchi: d.polygon([(600 + x * 1100, 1200 - y * 1100) for x, y in b], fill=0)
        im = ImageChops.difference(im, t)
    return im.crop(im.getbbox())


# ---- i loghi delle marche, come maschere
def l_tufo():
    """TU sopra FO in un quadrato pieno, lettere in negativo."""
    im, d = foglio(400, 400); d.rectangle((0, 0, 400 * AA, 400 * AA), fill=255)
    for i, c in enumerate("TUFO"):
        g = Stampa(); g.riga(c, 1500, 900, NERO, car="ArchivoBlack"); t = np.asarray(g.finita().getchannel("A").resize((158 * AA, 158 * AA), Image.LANCZOS)); x, y = (31 + i % 2 * 180) * AA, (31 + i // 2 * 180) * AA
        im.paste(0, (x, y), Image.fromarray(t))
    return im


def l_riccio(buco=True):
    """Il riccio di mare visto da sopra: aculei di tre lunghezze e il guscio."""
    im, d = foglio(600, 600); c = 300 * AA
    for k in range(30):
        a = k * np.pi / 15; r = (292, 225, 262, 205)[k % 4] * AA; w = .085
        d.polygon([(c + 120 * AA * np.sin(a + s * w * 1.6), c - 120 * AA * np.cos(a + s * w * 1.6)) for s in (-1, 1)] + [(c + r * np.sin(a), c - r * np.cos(a))], fill=255)
    d.ellipse((c - 138 * AA, c - 138 * AA, c + 138 * AA, c + 138 * AA), fill=255)
    if buco:
        for k in range(10):
            a = k * np.pi / 5
            for r, q in ((106, 9), (80, 7), (57, 5)): x, y = c + r * AA * np.sin(a), c - r * AA * np.cos(a); d.ellipse((x - q * AA, y - q * AA, x + q * AA, y + q * AA), fill=0)
        d.ellipse((c - 24 * AA, c - 24 * AA, c + 24 * AA, c + 24 * AA), fill=0)
    return im


def l_strale():
    """Un fulmine fatto di due cunei che si sfiorano."""
    im, d = foglio(360, 420); p = lambda *q: [(x * AA, y * AA) for x, y in q]
    d.polygon(p((0, 238), (236, 0), (196, 196), (196, 238)), fill=255); d.polygon(p((360, 182), (124, 420), (164, 224), (164, 182)), fill=255); d.line(p((196, 176), (164, 244)), fill=0, width=1); return im


def l_ostro():
    """Un tondo con tre onde che lo tagliano."""
    im, d = foglio(500, 500); d.ellipse((0, 0, 500 * AA, 500 * AA), fill=255); x = np.linspace(0, 500, 200)
    for k, (y0, w) in enumerate(((240, 22), (320, 30), (408, 38))):
        y = y0 + 26 * np.sin(x / 500 * 2 * np.pi * 1.25 + k * .9); d.polygon([(a * AA, b * AA) for a, b in zip(x, y - w / 2)] + [(a * AA, b * AA) for a, b in zip(x[::-1], (y + w / 2)[::-1])], fill=0)
    return im


tufo, riccio, strale, ostro = (lambda c, f=f: tinta(f(), c) for f in (l_tufo, l_riccio, l_strale, l_ostro))
NOMI = {"tufo": ("tufo", "ArchivoBlack"), "riccio": ("Riccio", "Knewave"), "strale": ("STRALE", "RacingSansOne"), "ostro": ("ostro", "Righteous")}
nome = lambda m, c: scritta(NOMI[m][0], c, NOMI[m][1])


def griglia(logo, colori, colonne, aria=.16):
    """Lo stesso logo in fila o in tabella, uno per colore."""
    l = logo(colori[0]); w, h = l.size; p = round(w * (1 + aria)); r = -(-len(colori) // colonne); o = Image.new("RGBA", (p * colonne - p + w, p * r - p + h), (0, 0, 0, 0))
    for i, c in enumerate(colori):
        if c: q = logo(c); o.paste(q, (i % colonne * p, i // colonne * p), q)
    return o


def taglia(im, x0=0., y0=0., x1=1., y1=1.): return im.crop((round(im.width * x0), round(im.height * y0), round(im.width * x1), round(im.height * y1)))
def gira(im, g): im = im.rotate(g, Image.BICUBIC, expand=True); return im.crop(im.getbbox())


CUORE, DESTRA = 90, -90
davanti_su = lambda im, larga, y=86: (im, larga, y, CUORE)
TUFO = {
    "nera": lambda: dict(base=(.07, .07, .075), davanti=davanti_su(tufo(CREMA), 46), dietro=(tufo(CREMA), 250, 130)),
    "sabbia": lambda: dict(base=(.68, .60, .47), davanti=(nome("tufo", (128, 108, 78)), 330, 120)),
    "mattone": lambda: dict(base=(.50, .17, .12), davanti=davanti_su(nome("tufo", (238, 214, 190)), 78), dietro=(griglia(tufo, [(238, 214, 190)] * 4 + [(232, 150, 60)] + [(238, 214, 190)] * 4, 3), 300, 125)),
    "grigia": lambda: dict(base=(.55, .555, .565), melange=.05, davanti=(griglia(tufo, [NERO] * 5, 5, .45), 300, 110)),
    "salvia": lambda: dict(base=(.38, .44, .35), davanti=davanti_su(tufo((30, 42, 32)), 46), dietro=(gira(nome("tufo", (30, 42, 32)), 90), 130, 110)),
}
VIOLA, LIME = (74, 38, 122), (196, 226, 66)
RICCIO = {
    "bianca": lambda: dict(base=(.79, .79, .78), davanti=davanti_su(accosta(riccio(VIOLA), nome("riccio", VIOLA), 1.1, .08), 62), dietro=(riccio(VIOLA), 320, 120)),
    "nera": lambda: dict(base=(.07, .07, .075), davanti=(accosta(riccio(LIME), nome("riccio", LIME), 1.25, .03), 210, 95)),
    "viola": lambda: dict(base=(.25, .15, .40), davanti=davanti_su(nome("riccio", (240, 150, 170)), 92), dietro=(griglia(riccio, [(240, 150, 170), (236, 110, 90), (244, 190, 80)], 1, -.12), 165, 110)),
    "ottanio": lambda: dict(base=(.07, .28, .31), davanti=davanti_su(nome("riccio", CREMA), 92), dietro=(accosta(griglia(riccio, [CREMA] * 9, 3, .06), nome("riccio", CREMA), .55, .05), 300, 115)),
    "pesca": lambda: dict(base=(.80, .55, .42), davanti=(accosta(taglia(riccio((120, 36, 40)), 0, 0, 1, .5), nome("riccio", (120, 36, 40)), .5, .12), 290, 120)),
}
STRALE = {
    "nera": lambda: dict(base=(.085, .09, .10), fianchi=(.66, .77, .07), davanti=davanti_su(accosta(strale((206, 232, 40)), nome("strale", (206, 232, 40)), .5, .25, True), 96)),
    "bianca": lambda: dict(base=(.80, .80, .80), davanti=[(strale(ROSSO), 190, 105)], dietro=(nome("strale", ROSSO), 190, 75)),
    "rossa": lambda: dict(base=(.66, .09, .08), trama=lambda x, y, d: [((np.where(d, 1, -1) * x * .55 + y > 120) * d, (.30, .03, .05)), ((np.abs(np.where(d, 1, -1) * x * .55 + y - 112) < 7) * d, (.80, .79, .77))], davanti=davanti_su(strale(BIANCO), 50)),
    "blu": lambda: dict(fit="_canotta", base=(.07, .19, .50), trama=lambda x, y, d: [((np.abs(np.abs(x) - 205) < 9) & (y > 70), (.80, .80, .79))], bordo=(.80, .80, .79), davanti=(accosta(strale(BIANCO), nome("strale", BIANCO), 1.5, .12), 150, 130)),
    "grigia": lambda: dict(base=(.40, .42, .45), melange=.05, davanti=(nome("strale", (244, 110, 40)), 240, 110), dietro=(strale((244, 110, 40)), 60, 60)),
}
NAVY, CORALLO = (24, 42, 78), (226, 98, 72)
OSTRO = {
    "bianca": lambda: dict(base=(.80, .80, .79), davanti=davanti_su(ostro(NAVY), 50), dietro=(accosta(ostro(NAVY), nome("ostro", NAVY), .8, .12), 230, 130)),
    "navy": lambda: dict(base=(.08, .13, .25), davanti=(accosta(ostro(CREMA), nome("ostro", CREMA), 1.9, .28, False), 150, 110)),
    "tramonto": lambda: dict(base=(.80, .76, .66), righe=((10, 44, CORALLO), (44, 78, (238, 168, 74)), (78, 112, (64, 140, 148)), (112, 146, NAVY)), davanti=davanti_su(nome("ostro", NAVY), 74)),
    "acqua": lambda: dict(base=(.42, .64, .64), davanti=davanti_su(nome("ostro", BIANCO), 74), dietro=(griglia(ostro, [BIANCO, CORALLO, NAVY], 3, .12), 290, 130)),
}
geco = lambda c, y=88: (tinta(figura("gecko"), c), 34, y, CUORE)
GECO = {
    "verde": lambda: dict(base=(.06, .22, .15), bordo=(.79, .78, .74), davanti=geco((240, 236, 224))),
    "panna": lambda: dict(base=(.80, .78, .71), bordo=(.09, .13, .24), davanti=geco(VERDE)),
    "azzurra": lambda: dict(base=(.50, .65, .79), davanti=geco(NAVY)),
    "righe": lambda: dict(base=(.79, .78, .75), bordo=(.42, .07, .11), righe=[(a, a + 20, (112, 22, 34)) for a in range(140, 700, 62)], davanti=geco((112, 22, 34))),
    "bordeaux": lambda: dict(fit="_lunga", base=(.30, .05, .09), davanti=geco((240, 236, 224))),
}


# ---- calcio
def stemma(squadra):
    import stemmi_squadre
    im = stemmi_squadre.SQUADRE[squadra](); return im.crop(im.getbbox())


def numero(n, colore, bordo=None, car="Graduate-Regular"):
    s = Stampa()
    if bordo: s.riga(n, 1900, 1500, bordo, car=car, grasso=109, alta=1.15)
    s.riga(n, 1900, 1500, colore, car=car, grasso=45, alta=1.15); return s.finita()


def sponsor(colore, *righe, car="ArchivoBlack", fondo=None, orlo=None):
    """fondo: il riquadro pulito che sulle maglie a righe vere sta dietro allo sponsor; orlo: contorno delle lettere."""
    s = Stampa(); y = 600
    for t, px in righe:
        y += px * .95
        if orlo: s.riga(t, y, px, orlo, car=car, grasso=61)
        s.riga(t, y, px, colore, car=car)
    im = s.finita()
    if fondo: o = Image.new("RGBA", (im.width + 200, im.height + 200), tuple(fondo) + (255,)); o.paste(im, (100, 100), im); im = o
    return im


def divisa(base, altro, n, st, sp, trama=None, segno=BIANCO, contorno=None, larga=230, y=174, bordo=None, giu=0, **k):
    """Stemma sul cuore, fulmine della Strale dall'altra parte, sponsor in mezzo, numero dietro."""
    cifra = 92 if len(n) == 1 else 180
    return dict(fit="", base=f1(base), bordo=f1(bordo or altro), trama=trama, davanti=[(st, round(82 * min(1, st.width / st.height * 1.2)), 52 + giu, CUORE), (strale(segno), 34, 84 + giu, DESTRA), (sp, larga, y)],
                dietro=[(numero(n, segno, contorno), cifra + 28, 140), (strale(segno), 24, 62)], **k)


strisce = lambda w, c: lambda x, y, d: [(np.mod(x + w / 2, 2 * w) < w, f1(c))]
righine = lambda p, w, c: lambda x, y, d: [(np.abs(np.mod(x + p / 2, p) - p / 2) < w / 2, f1(c))]
banda = lambda a, b, c: lambda x, y, d: [((y > a) & (y < b), f1(c))]
N_, B_ = NERO, BIANCO
GRANATA, ROSSOMA, ROSSOTR, ROSSOCO, BLU = (128, 22, 44), (168, 26, 32), (196, 34, 44), (188, 32, 42), (24, 66, 142)
CALCIO = {
    # una V bianca sul petto
    "galatina": lambda: divisa((206, 205, 201), N_, "10", stemma("galatina"), sponsor(N_, ("CAFFÈ QUINTA", 300)), lambda x, y, d: [((np.abs(y - 2 + np.abs(x) * .85) < 17) * d, f1(N_))], segno=N_, y=204, giu=30),
    "lecce": lambda: divisa((232, 190, 30), ROSSO, "9", stemma("lecce"), sponsor(ROSSO, ("SalentoBet", 360), car="Poppins-Medium"), segno=ROSSO, maniche=f1(ROSSO)),
    "gallipoli": lambda: divisa((204, 48, 38), ORO, "7", stemma("gallipoli"), sponsor(B_, ("Birra Ruffo", 520), car="Lobster-Regular", orlo=(150, 24, 24)), lambda x, y, d: [(np.abs(y - 105 + np.where(d, 1, -1) * x * 1.05) < 62, f1(ORO))], contorno=(150, 24, 24), larga=250),
    "nardo": lambda: divisa(GRANATA, B_, "4", stemma("nardo"), sponsor(GRANATA, ("LANCETTA", 360), car="Oswald"), banda(44, 120, B_), larga=180, y=180, contorno=GRANATA),
    "maglie": lambda: divisa(ROSSOMA, N_, "8", stemma("maglie"), sponsor(N_, ("DAK", 600)), lambda x, y, d: [(np.where(d, x, -x) > 0, f1((236, 178, 40)))], segno=N_, larga=140),
    "otranto": lambda: divisa((96, 166, 212), B_, "11", stemma("otranto"), sponsor(NAVY, ("CITRONA", 400), car="Righteous", fondo=(232, 232, 228)), strisce(70, (232, 232, 228)), segno=NAVY, contorno=B_, larga=220),
    "tricase": lambda: divisa(BLU, ROSSOTR, "5", stemma("tricase"), sponsor(B_, ("CONAT", 400), car="RacingSansOne", fondo=BLU), lambda x, y, d: [(np.mod(y + 30, 124) < 62, f1(ROSSOTR))], larga=220, contorno=BLU),
    "copertino": lambda: divisa((20, 108, 58), ROSSOCO, "6", stemma("copertino"), sponsor(B_, ("EURONIX", 400), car="Audiowide", fondo=(20, 108, 58)), strisce(54, ROSSOCO), contorno=(12, 62, 34), larga=250),
    "soleto": lambda: divisa((34, 34, 38), ORO, "3", stemma("soleto"), sponsor(ORO, ("UNIAUREO", 320), car="Poppins-Medium"), lambda x, y, d: [(((y > 212) & (y < 240)) * d, f1(ROSSOTR)), (((y > 240) & (y < 268)) * d, f1(ORO))], segno=ORO),
    "cutrofiano": lambda: divisa((28, 92, 186), B_, "1", stemma("cutrofiano"), sponsor((16, 52, 120), ("BANCA IMPOPOLARE", 225), ("PUGLIESE", 225)), lambda x, y, d: [(np.abs(x) < 105, f1((232, 232, 228)))], segno=(16, 52, 120), larga=190),
}
BASE = {
    "marinara": lambda: dict(fit="_lunga", base=(.80, .785, .74), marinare=(.09, .13, .24)), "lunga_blu": lambda: dict(fit="_lunga", base=(.09, .13, .23)), "lunga_grigia": lambda: dict(fit="_lunga", base=(.52, .525, .535), melange=.05),
    "larga_bianca": lambda: dict(fit="_oversize", base=(.80, .80, .79)), "larga_nera": lambda: dict(fit="_oversize", base=(.07, .07, .075)), "larga_sabbia": lambda: dict(fit="_oversize", base=(.66, .58, .46)),
    "aderente_nera": lambda: dict(fit="_aderente", base=(.07, .07, .075)), "aderente_bianca": lambda: dict(fit="_aderente", base=(.80, .80, .79)),
    "canotta_bianca": lambda: dict(fit="_canotta", base=(.80, .80, .79)),
}


def gruppo(chi, fit, d): return {"uccio_maglietta_%s_%s" % (chi, k): (lambda f=f: {"fit": fit, **f()}) for k, f in d.items()}


GRUPPI = {"vintage": dict(M.MAGLIETTE), "calcio": gruppo("calcio", "", CALCIO), "tufo": gruppo("tufo", "_oversize", TUFO), "riccio": gruppo("riccio", "_oversize", RICCIO),
          "strale": gruppo("strale", "_aderente", STRALE), "ostro": gruppo("ostro", "", OSTRO), "geco": gruppo("geco", "", GECO), "base": gruppo("base", "", BASE)}

if __name__ == "__main__":
    for g in GRUPPI.values(): M.MAGLIETTE.update(g)
    sys.argv[1:] = [y for x in sys.argv[1:] for y in (GRUPPI.get(x) or [x])]
    M.main()
