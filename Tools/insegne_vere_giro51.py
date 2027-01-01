"""Le insegne di Casarano, terza parte (cinquantunesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py, insegne_sagome.py e insegne_rapide.py (pezzi in una riga sola). Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403
from insegne_rapide import *  # noqa: E402,F403


@insegna("casarano_lo_zampino")
def f():
    """Animali: il gatto che ci ha messo lo zampino: la zampa nella vernice fresca dell'insegna, in flagrante."""
    strada((3.2, 1.9))
    x = -.98
    z = pannello(rett(2.90, .92, .05), pittura("verde", .04, lucido=.9), .034, .012, y=-.38, filo=pittura("crema", .0), dentro=.030, spesso=.012, smusso=.008)
    gr = pittura("grigio", .02, lucido=.3)
    for s in (-1, 1):
        duro([(x + s * .10, .58), (x + s * .36, .50), (x + s * .32, .88)], gr, .08, .05, .03)
        pezzo([(x + s * .17, .60), (x + s * .31, .56), (x + s * .29, .76)], "rosa", .010, .128)
    zt = molle([(x - .36, .52), (x, .66), (x + .36, .52), (x + .38, .24), (x, .02), (x - .38, .24)], gr, .12, .06)
    occhi(x, .36, .15, .072, zt, (.030, -.030))
    uovo(x, .24, .042, .030, "rosa", .03, zt)
    segno([(x - .08, .17), (x, .21), (x + .08, .17)], .018, pittura("nero", 0), zt)
    for s in (-1, 1):
        for k in range(3):
            filo([(x + s * .16, .22 - .03 * k), (x + s * .46, .28 - .09 * k)], .006, "nero", zt, True)
    striscia([(x - .24, .10), (x - .30, -.16)], .18, gr, .09, .08, True)
    striscia([(x + .26, .14), (x + .48, .06), (x + .58, -.20)], .18, gr, .09, .081)
    for u, v in ((x - .30, -.20), (x + .60, -.26)):
        disco(u, v, .125, gr, .10, .085)
        for e in (-1, 1):
            filo([(u + e * .035, v - .05), (u + e * .035, v - .115)], .007, "nero", .188, True)
    for a, b, g in ((.14, -.64, -20), (.44, -.70, 10), (1.28, -.66, 14)):
        uovo(a, b, .060, .046, "crema", .004, z, g, .001)
        for e in (-1, 0, 1):
            disco(a + .052 * e - .012 * g / 20, b + .072 - .012 * abs(e), .022, "crema", .004, z, .001)
    piatta("Lo Zampino", CHANGO, .62, -.26, z, 1.36, .19, pittura("crema", 0))
    piatta("tutto per gli animali", OSWALD, -.56, -.66, z, 1.10, .13, pittura("giallo", 0))


@insegna("casarano_il_chiostro_delle_pizze")
def f():
    """Pizzeria: il chiostro con le pizze sotto gli archi, una per cella, e quella di mezzo che prega di lievitare."""
    strada((3.2, 1.85))
    pi = granuloso((.92, .80, .56), (.78, .64, .40), 14, .006, .9)
    cr = crosta()
    zm = asse(0, .30, 2.90, 1.10, pi, .05, .012, .02)
    asse(0, .84, 2.98, .09, pi, .15, .012, .02)
    for k in range(5):
        u = -1.12 + .56 * k
        a = [(u - .21, -.24), (u + .21, -.24)] + [(u + .21 * math.cos(math.radians(g)), .46 + .21 * math.sin(math.radians(g))) for g in range(0, 181, 10)]
        pezzo(a, "notte", .006, zm, .001)
        z = disco(u, .24, .185, cr, .09, .07)
        zz = disco(u, .24, .145, ("carminio", "crema", "carminio", "verde", "carminio")[k], .010, z - .002)
        if k == 2:
            for s in (-1, 1):
                segno([(u + s * .055 - .03, .28), (u + s * .055, .26), (u + s * .055 + .03, .28)], .014, pittura("crema", 0), zz)
            uovo(u, .19, .018, .022, "crema", .003, zz)
            anello(u, .56, .13, .022, metallo("oro", .06, .1, .08), .02, .09, .36)
        else:
            for i in range(5):
                g = 72 * i + 20 * k
                disco(u + .085 * math.cos(math.radians(g)), .24 + .085 * math.sin(math.radians(g)), .030, ("crema", "carminio", "", "giallo", "verde")[k], .008, zz, .002)
    for k in range(6):
        u = -1.40 + .56 * k
        asse(u, .12, .09, .70, pi, .13, .03, .03)
        for v in (.46, -.22):
            asse(u, v, .16, .07, pi, .15, .028, .02)
    scritta("bordeaux", "ocra", CINZEL, "Il Chiostro delle Pizze", "forno a legna", x=0, w=2.86, y=-.58, h=.62, cn="crema", fm=CINZEL)


costruisci_tutte()
