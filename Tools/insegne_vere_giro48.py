"""Le insegne di Maglie, seconda parte (quarantottesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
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
    """Due occhi tondi: q il raggio, passo la mezza distanza, guarda dove stanno le pupille."""
    for s in (-1, 1):
        sagomato([poligono(28, q)], .006, pittura("bianco", 0), z, .001, x + s * passo, y)
        sagomato([poligono(20, q * .5)], .004, pittura("nero", 0), z + .006, .001, x + s * passo + guarda[0], y + guarda[1])


def segno(punti, largo, mat, z, d=.004):
    """Una riga dipinta, morbida, che passa per i punti."""
    sagomato([gi(riga(curva(punti, False, 6), largo))], d, mat, z, .0008)


@insegna("maglie_eulobar")
def f():
    """Caffè: le stelle d'Europa in tondo sulla bandiera: in mezzo, invece del niente, il caffè."""
    strada((3.2, 1.7))
    z = pannello(rett(2.880, 1.560, .04), pittura("blu", .05, lucido=.3), .050, .012, smusso=.014)
    x = -.740
    for k in range(12):
        g = math.radians(30 * k + 90)
        pannello(stella(x + .570 * math.cos(g), .010 + .570 * math.sin(g), 5, .096, .038), pittura("giallo", 0, lucido=.6), .034, z, smusso=.010)
    ce = pittura("bianco", 0, lucido=1.)
    sagomato([spostata(ovale(.100, .096, 28), x + .290, .040), spostata(ovale(.056, .054, 28), x + .284, .040)[::-1]], .050, ce, z, .018)
    zc = pannello(gi(curva([(x - .290, .190), (x + .290, .190), (x + .250, -.090), (x + .120, -.190), (x - .120, -.190), (x - .250, -.090)])), ce, .090, z, smusso=.040)
    pannello(ovale(.240, .034, 30), pittura("cacao", 0, lucido=.9), .020, zc - .010, x=x, y=.180, smusso=.006)
    pannello(ovale(.360, .034, 36), ce, .060, z, x=x, y=-.230, smusso=.014)
    piatta("Eurobar", PAYTONE, .680, .100, z, 1.260, .260, pittura("giallo", 0))
    piatta("caffè · cornetti · pasticciotti", OSWALD, .680, -.240, z, 1.260, .130, pittura("crema", 0))


@insegna("maglie_supermercati_dak")
def f():
    """Supermercato: il cassonetto chiaro della catena, con le stesse lettere blu e le due righe rosse."""
    strada((3.2, 1.3))
    pannello(rett(2.900, 1.140, .17), pittura("azzurro", .03, lucido=.8), .060, .012, smusso=.022)
    z = pannello(rett(2.800, 1.040, .13), plastica("bianco", .05, .5), .050, .050, smusso=.018)
    bl, ro = pittura("azzurro", 0), pittura("carminio", 0)
    piatta("DAK", SHRIK, -.620, .060, z, 1.260, .440, bl)
    for k in range(2):
        pannello(gi([(-1.260 + .040 * k, -.270 - .060 * k), (.060 + .020 * k, -.270 - .060 * k), (.050 + .020 * k, -.302 - .060 * k), (-1.270 + .040 * k, -.302 - .060 * k)]), ro, .005, z, smusso=.001)
    piatta("supermercati", SHRIK, .740, .200, z, 1.140, .150, ro)
    piatta("spesa di tutti", SHRIK, .740, -.050, z, 1.060, .140, bl)
    piatta("i giorni", SHRIK, .740, -.290, z, None, .140, bl)


costruisci_tutte()
