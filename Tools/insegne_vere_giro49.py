"""Le insegne di Casarano, prima parte (quarantanovesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py, insegne_sagome.py e insegne_rapide.py (pezzi in una riga sola). Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403
from insegne_rapide import *  # noqa: E402,F403


@insegna("casarano_eurotendone")
def f():
    """Tende: il tendone da sole a righe blu con le stelle d'Europa in fila sulla balza."""
    strada((3.2, 1.9))
    for k in range(13):
        u = -1.32 + .22 * k
        duro([(u - .11, .80), (u + .11, .80), (u * 1.10 + .121, .14), (u * 1.10 - .121, .14)], "blu" if k % 2 == 0 else "crema", .09 + .004 * (k % 2), .05, .004, .012)
        pezzo([(u * 1.10 - .119, .15), (u * 1.10 + .119, .15)] + [(u * 1.10 + .119 * math.cos(math.radians(g)), .02 + .10 * math.sin(math.radians(g))) for g in range(0, -181, -15)], "blu" if k % 2 == 0 else "crema", .05, .10, .012)
        pezzo(stella(0, 0, 5, .062, .026), "giallo" if k % 2 == 0 else "blu", .008, .152, .002, x=u * 1.10, y=.05)
    asse(0, .83, 2.90, .07, metallo("acciaio", .1), .10, .05, .02)
    scritta("azzurro", "giallo", PAYTONE, "Eurotendone", "tende da sole · da casa", x=0, w=2.50, y=-.49, h=.76, cn="crema")
    for s in (-1, 1):
        filo([(s * 1.36, .06), (s * 1.36, -.72)], .012, corda_(), .04, True)
        disco(s * 1.36, -.76, .05, "giallo", .07, .03)


costruisci_tutte()
