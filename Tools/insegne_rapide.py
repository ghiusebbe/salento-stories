"""Pezzi pronti per disegnare in fretta le insegne dei giri dal 49 in poi: targa, faccine e sagome in una riga sola.

Si importa dopo insegne_officina.py e insegne_sagome.py. Ogni pezzo sta un soffio più avanti di quello di prima (`_poco`):
due facce alla stessa quota fanno macchie nere. Le misure sono in metri, lo zero al centro dell'insegna.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


def gi(p):
    """Il contorno sempre nel verso giusto, antiorario."""
    return p if area(p) > 0 else p[::-1]


def targa(x, y, w, h, fondo, filo, righe, legno=False, r=.05, z=.010, d=.034):
    """La targa col filo dipinto e le sue righe: (testo, carattere, quanto sta su, larghezza, altezza, colore)."""
    zt = pannello(rett(w, h, r), pittura(fondo, .13, lucido=.35, legno=legno), d, z, x=x, y=y, filo=pittura(filo, .05), dentro=.030, spesso=.012, smusso=.008)
    for t, c, dy, larg, alt, colore in righe:
        piatta(t, c, x, y + dy, zt, larg, alt, pittura(colore, .04))
    return zt


def stella(x, y, punte, r1, r2, gira=90):
    """Una stella a punte: r1 fuori, r2 nelle rientranze."""
    return [(x + (r1 if j % 2 == 0 else r2) * math.cos(math.radians(gira + 180 * j / punte)), y + (r1 if j % 2 == 0 else r2) * math.sin(math.radians(gira + 180 * j / punte))) for j in range(2 * punte)]


def occhi(x, y, passo, q, z, guarda=(0, 0)):
    """Due occhi tondi: q il raggio, passo la mezza distanza (quasi zero = un occhio solo), guarda dove stanno le pupille."""
    for s in (-1, 1) if passo > .001 else (1,):
        sagomato([poligono(28, q)], .006, pittura("bianco", 0), z, .001, x + s * passo, y)
        sagomato([poligono(20, q * .5)], .004, pittura("nero", 0), z + .006, .001, x + s * passo + guarda[0], y + guarda[1])


def segno(punti, largo, mat, z, d=.004):
    """Una riga dipinta, morbida, che passa per i punti."""
    sagomato([gi(riga(curva(punti, False, 6), largo))], d, mat, z, .0008)


_conta = [0]


def _poco():
    _conta[0] = (_conta[0] + 1) % 60
    return .0001 * _conta[0]


def tinta(c):
    """Il nome di un colore diventa vernice; un materiale resta com'è."""
    return pittura(c, .02, lucido=.55) if isinstance(c, str) else c


def pezzo(a, c, d=.06, z=.020, s=None, x=0, y=0, gradi=0):
    """Una sagoma a punti. s: lo smusso. Da solo resta piccolo: più largo dello spigolo, lascia spicchi neri agli angoli vivi."""
    return pannello(spostata(gi(a), x, y, gradi), tinta(c), d, z + _poco(), smusso=min(d * .38, .018) if s is None else s)


def molle(a, c, d=.08, z=.020, s=None, **k):
    """Una sagoma tonda che passa per i punti."""
    return pezzo(curva(a), c, d, z, min(d * .38, .05) if s is None else s, **k)


def duro(a, c, d=.06, z=.020, r=.03, s=None, **k):
    """Una sagoma dritta con gli spigoli smussati."""
    return pezzo(raccorda(gi(a), r), c, d, z, min(d * .38, max(r * .9, .012)) if s is None else s, **k)


def disco(x, y, q, c, d=.06, z=.020, s=None):
    return pezzo(poligono(44, q), c, d, z, min(d * .38, q * .4) if s is None else s, x, y)


def uovo(x, y, a, b, c, d=.06, z=.020, gradi=0, s=None):
    """Un ovale: a e b sono le mezze misure."""
    return pezzo(ovale(a, b, 48), c, d, z, min(d * .38, a * .4, b * .4) if s is None else s, x, y, gradi)


def asse(x, y, w, h, c, d=.05, z=.020, r=.02, gradi=0, s=None):
    """Un rettangolo."""
    return pezzo(rett(w, h, min(r, w * .48, h * .48)), c, d, z, min(d * .38, w * .3, h * .3, max(r * .9, .012)) if s is None else s, x, y, gradi)


def striscia(p, largo, c, d=.05, z=.020, dritta=False):
    """Una fascia larga `largo` lungo i punti: gambe, braccia, code, nastri."""
    return pezzo(riga(p if dritta else curva(p, False, 10), largo), c, d, z, min(d * .38, largo * .3, .020))


def anello(x, y, q, spesso, c, d=.04, z=.020, a=1.):
    """Un cerchio vuoto (a schiaccia in altezza)."""
    sagomato([spostata(ovale(q, q * a, 50), x, y), spostata(ovale(q - spesso, q * a - spesso, 50), x, y)[::-1]], d, tinta(c), z + _poco(), min(d * .35, spesso * .35))
    return z + d


def filo(p, r, c, z=.020, dritto=False):
    """Un tondino lungo i punti piani."""
    tubo([(u, v, z + _poco() * .3) for u, v in p], r, tinta(c), morbido=not dritto)


def cuore(x, y, q):
    """I punti di un cuore largo 2q."""
    return [(x + q * math.sin(t) ** 3, y + q / 16 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [2 * math.pi * i / 50 for i in range(50)]]


def viso(x, y, passo, q, z, bocca="bordeaux", guarda=(0, 0), giu=None, largo=None, umore=1):
    """Occhi e bocca sulla faccia di quota z. umore: 1 ride, 0 serio, -1 triste."""
    occhi(x, y, passo, q, z, guarda)
    g, l = giu or q * 2.1, largo or passo * .9
    segno([(x - l, y - g), (x, y - g - umore * l * .38), (x + l, y - g)], max(.014, q * .38), pittura(bocca, 0), z + .0006)


def scritta(fondo, bordo, font, nome, motto, x=.70, w=1.44, y=-.04, h=None, cn="crema", cm="giallo", fm=OSWALD, legno=False, z=.010, c2=None):
    """La targa col nome e il motto. NON usarla accanto a un pupazzetto: l'utente ha bocciato lo schema (insegne-vere.md, correzione 4)."""
    if isinstance(nome, str):
        k = (h or .88) / .88
        righe = ((nome, font, .110 * k, w - .24, .275 * k, cn), (motto, fm, -.232 * k, w - .30, .135 * k, cm))
    else:
        h = h or .94
        k = h / .94
        righe = ((nome[0], font, .255 * k, w - .30, .190 * k, cn), (nome[1], font, -.005 * k, w - .26, .205 * k, c2 or cm), (motto, fm, -.312 * k, w - .28, .122 * k, cn if c2 is None else cm))
    return targa(x, y, w, h or .88, fondo, bordo, righe, legno=legno, z=z)


def tazza(x, y, q, c, z=.030, manico=1, caffe="cacao"):
    """Una tazzina larga 2q, col centro in (x, y). Restituisce la quota della faccia."""
    if manico:
        anello(x + manico * q * .98, y + q * .06, q * .42, q * .15, c, .050, z + .004)
    t = molle([(x - q, y + q * .62), (x + q, y + q * .62), (x + q * .86, y - q * .30), (x + q * .42, y - q * .74), (x - q * .42, y - q * .74), (x - q * .86, y - q * .30)], c, .110, z, min(.046, q * .2))
    uovo(x, y + q * .60, q * .80, q * .11, caffe, .024, z + .100)
    return t


def legno(c="chiaro"):
    """Legno vero: chiaro, medio o scuro."""
    return {"chiaro": lambda: vero("oak_veneer_01", .6, tinge=(.86, .64, .40), luce=1.1), "medio": lambda: vero("wood_table_worn", .8, tinge=(.68, .46, .28), luce=1.3),
            "scuro": lambda: vero("lacquered_cherry_wood", .5, tinge=(.54, .28, .14), lucido=.5)}[c]()


def crosta():
    """Pane e pasta cotta."""
    return granuloso((.90, .64, .30), (.72, .44, .16), 9, .008, .7)
