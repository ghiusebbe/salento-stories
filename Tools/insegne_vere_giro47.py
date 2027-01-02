"""Le insegne di Maglie, prima parte (quarantasettesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("maglie_portaruri")
def f():
    """Calzature: lo zerbino con le scarpe lasciate fuori dalla porta: qui si entra scalzi e si esce nuovi."""
    strada((3.2, 1.85))
    zb = granuloso((.72, .50, .28), (.54, .36, .18), 40, .014, .95)
    z = pannello(rett(2.860, .860, .04), zb, .050, .012, y=-.460, smusso=.016)
    sagomato([spostata(rett(2.700, .700, .03), 0, -.460), spostata(rett(2.640, .640, .025), 0, -.460)[::-1]], .004, pittura("nero", 0, lucido=0), z, .001)
    piatta("Portaruri", ALFA, 0, -.390, z, 1.960, .250, pittura("nero", 0))
    piatta("scarpe · borse", ALFA, 0, -.675, z, 1.120, .100, pittura("bordeaux", 0))
    def scarpa(x, c, j):
        co = pittura(c, .02, lucido=.9)
        zz = pannello(gi(curva([(x - .270, .360), (x - .070, .380), (x + .020, .230), (x + .220, .170), (x + .300, .060), (x + .280, .010), (x - .280, .010), (x - .290, .160)])), co, .120, .050 + .006 * j, smusso=.046)
        pannello(rett(.580, .040, .012), pittura("nero", 0), .140, .050 + .006 * j, x=x + .002, y=-.010, smusso=.012)
        pannello(rett(.150, .090, .01), pittura("nero", 0), .140, .051 + .006 * j, x=x - .210, y=-.010, smusso=.014)
        for k in range(3):
            tubo([(x - .050 + .040 * k, .330 - .060 * k, zz - .004), (x + .030 + .040 * k, .330 - .055 * k, zz - .016)], .010, pittura("crema", 0), morbido=False)
    scarpa(-1.080, "cacao", 0); scarpa(-.480, "cacao", 1)
    for j, x in enumerate((.300, .900)):
        ro = pittura("carminio", .02, lucido=1.)
        pannello(gi(curva([(x - .260, .420), (x - .140, .400), (x + .040, .170), (x + .260, .080), (x + .320, .010), (x + .140, .010), (x - .100, .100), (x - .230, .220)])), ro, .110, .050 + .006 * j, smusso=.040)
        pannello(gi([(x - .260, .360), (x - .180, .260), (x - .225, -.020), (x - .255, -.020)]), ro, .060, .056 + .006 * j, smusso=.018)
    for x, c in ((-.780, "bosco"), (.620, "fucsia")):
        for s in (-1, 0, 1):
            tubo([(x + s * .100, .560, .030), (x + s * .130 + .030, .660, .030), (x + s * .130 - .020, .760, .030)], .016, pittura("bianco", 0))
    pannello(rett(2.860, .060, .01), pittura("tortora", .05), .120, .012, y=-.020, smusso=.018)


@insegna("maglie_artigri")
def f():
    """Abbigliamento: la zampata del gatto sulla stoffa: tre tagli netti, e viene fuori la fodera."""
    strada((3.2, 1.85))
    st = stoffa("ardesia")
    z = pannello(rett(2.860, 1.780, .03), st, .060, .012, smusso=.016)
    for k in range(4):
        u = -1.160 + .240 * k
        a = gi(curva([(u + .100, .760 - .060 * abs(k - 1.5)), (u + .120, .300), (u + .040, -.200), (u - .100, -.700 + .060 * abs(k - 1.5)), (u - .050, -.200), (u + .020, .300)]))
        pannello(largo_(a, .016), pittura("crema", 0, lucido=.1), .006, z - .001, smusso=.001)
        pannello(a, pittura("fucsia", 0, lucido=.6), .006, z + .003, smusso=.001)
    X, Y = .560, .560
    ne = pittura("nero", .02, lucido=.3)
    zp = pannello(ovale(.240, .190, 36), ne, .060, z, x=X, y=Y - .060, smusso=.028)
    pannello(gi(curva([(X - .120, Y - .060), (X, Y + .030), (X + .120, Y - .060), (X + .060, Y - .160), (X - .060, Y - .160)])), pittura("rosa", 0, lucido=.5), .016, zp - .004, smusso=.007)
    for k, (u, v) in enumerate(((-.220, .110), (-.080, .200), (.080, .200), (.220, .110))):
        zz = pannello(ovale(.080, .090, 24), ne, .060, z + .002 * k, x=X + u, y=Y + v - .040, smusso=.026)
        pannello(ovale(.040, .046, 18), pittura("rosa", 0, lucido=.5), .010, zz - .003, x=X + u, y=Y + v - .044, smusso=.004)
    piatta("Gli Artigli", KNEWAVE, .560, -.060, z, 1.480, .300, pittura("crema", 0))
    piatta("moda donna · uomo", OSWALD, .560, -.480, z, 1.300, .150, pittura("fucsia", 0))


costruisci_tutte()
