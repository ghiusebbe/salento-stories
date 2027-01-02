"""Le insegne di Casarano, seconda parte (cinquantesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py, insegne_sagome.py e insegne_rapide.py (pezzi in una riga sola). Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403
from insegne_rapide import *  # noqa: E402,F403


@insegna("casarano_super_omega")
def f():
    """Supermercato: il cassonetto di catena: la omega è un sacchetto della spesa coi manici."""
    strada((3.2, 1.3))
    pannello(rett(2.900, 1.140, .10), pittura("verde", .03, lucido=.8), .060, .012, smusso=.022)
    z = pannello(rett(2.800, 1.040, .07), plastica("giallo", .05, .5), .050, .050, smusso=.018)
    bo = pittura("bosco", 0)
    x = -.98
    p = [(x - .34, -.30), (x - .15, -.30), (x - .19, -.16)] + [(x + .29 * math.cos(math.radians(g)), .10 + .29 * math.sin(math.radians(g))) for g in range(232, -53, -12)] + [(x + .19, -.16), (x + .15, -.30), (x + .34, -.30)]
    sagomato([gi(riga(p, .115))], .012, bo, z, .004)
    viso(x, .12, .07, .038, z, "carminio")
    piatta("Súper", PAYTONE, .42, .250, z, 1.50, .27, pittura("carminio", 0))
    piatta("Omega", PAYTONE, .42, -.060, z, 1.60, .32, bo)
    piatta("spesa di tutti i giorni", OSWALD, .42, -.370, z, 1.50, .13, pittura("carminio", 0))


costruisci_tutte()
