"""Le insegne di Otranto, prima parte (cinquantaduesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py, insegne_sagome.py e insegne_rapide.py (pezzi in una riga sola). Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403
from insegne_rapide import *  # noqa: E402,F403


@insegna("otranto_artigianato_salentinu")
def f():
    """Regali: il vaso di terracotta che si dipinge da solo, col pennello in mano e la lingua fuori."""
    strada((3.2, 1.9))
    x = -.90
    te = pittura("terracotta", .04, lucido=.3)
    striscia([(x - .30, .22), (x - .56, .10), (x - .46, -.16), (x - .30, -.22)], .12, te, .08, .03)
    z = molle([(x - .22, .56), (x + .22, .56), (x + .20, .36), (x + .44, .02), (x + .30, -.50), (x + .20, -.74), (x - .20, -.74), (x - .30, -.50), (x - .44, .02), (x - .20, .36)], te, .13, .05)
    asse(x, .58, .56, .11, te, .15, .045, .04)
    viso(x, .10, .13, .064, z, guarda=(.016, -.022))
    uovo(x + .05, -.10, .035, .055, "rosa", .012, z + .002)
    filo([(x - .34 + .085 * k, -.32 + .03 * (-1) ** k) for k in range(7)], .014, "crema", z, True)
    for k in range(4):
        disco(x - .30 + .12 * k, -.44, .028, "petrolio", .006, z)
    striscia([(x + .34, .24), (x + .60, .06), (x + .44, -.20)], .12, te, .09, .10)
    asse(x + .36, -.32, .040, .34, legno("chiaro"), .05, .20, .015, -38)
    pezzo(goccia(0, 0, .16, .07, 180), "petrolio", .05, .20, x=x + .22, y=-.44, gradi=50)
    for u, h, c in ((-.10, .30, "giallo"), (.02, .36, "carminio"), (.13, .28, "azzurro")):
        filo([(x + u * .6, .60), (x + u, .60 + h * .5)], .014, legno("chiaro"), .05, True)
        disco(x + u, .62 + h * .6, .055, c, .06, .03)
    scritta("petrolio", "crema", LOBSTER, ("Artigianato", "Salentino"), "idee regalo", c2="giallo", legno=True)


@insegna("otranto_cheaky_pas")
def f():
    """Abbigliamento: la maglietta impertinente che fa la linguaccia e le orecchie con le maniche."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, .74, .60, .05, legno("medio"), .05, .02, .02)
    filo([(x, .76), (x, .84), (x + .06, .88), (x + .07, .80)], .014, metallo("acciaio"), .04)
    z = duro([(x - .20, .70), (x - .08, .62), (x + .08, .62), (x + .20, .70), (x + .60, .48), (x + .48, .12), (x + .34, .20), (x + .36, -.72), (x - .36, -.72), (x - .34, .20), (x - .48, .12), (x - .60, .48)], "giallo", .09, .04, .03)
    occhi(x, .16, .15, .105, z, (.026, .020))
    segno([(x - .24, .30), (x - .15, .36), (x - .06, .32)], .030, pittura("nero", 0), z)
    segno([(x + .06, .34), (x + .15, .42), (x + .24, .38)], .030, pittura("nero", 0), z)
    segno([(x - .22, -.10), (x, -.20), (x + .22, -.10)], .034, pittura("bordeaux", 0), z)
    zl = molle([(x - .10, -.18), (x + .12, -.17), (x + .14, -.42), (x + .02, -.52), (x - .10, -.42)], "rosa", .05, z)
    filo([(x + .02, -.22), (x + .02, -.42)], .008, "carminio", zl, True)
    for s in (-1, 1):
        filo([(x + s * .36, .24), (x + s * .46, .18)], .008, "ocra", z, True)
    scritta("nero", "giallo", KNEWAVE, ("Cheaky", "Pas"), "moda donna · uomo", c2="giallo")


@insegna("otranto_il_maniero")
def f():
    """Ristorante: il fantasma del maniero, che di notte non trascina catene: serve a tavola."""
    strada((3.2, 1.9))
    x = -.90
    pi = granuloso((.58, .56, .54), (.42, .40, .40), 12, .008, .9)
    duro([(x - .58, .40), (x + .30, .40), (x + .30, -.82), (x - .58, -.82)], pi, .07, .012, .01)
    for k in range(4):
        asse(x - .49 + .233 * k, .50, .15, .20, pi, .075, .012, .01)
    pezzo([(x - .36, -.82), (x + .08, -.82)] + [(x - .14 + .22 * math.cos(math.radians(g)), -.06 + .22 * math.sin(math.radians(g))) for g in range(0, 181, 10)], "nero", .006, .083, .001)
    LUCI.append(pannello(rett(.10, .20, .04), acceso((1., .74, .30), 1.1), .006, .084, x=x - .14, y=.30, smusso=.002))
    a = [(x - .18, .34), (x + .10, .46), (x + .36, .30), (x + .42, -.10), (x + .48, -.66), (x + .34, -.58), (x + .22, -.70), (x + .10, -.58), (x - .04, -.70), (x - .18, -.58), (x - .30, -.66), (x - .24, -.10)]
    z = molle(a, pittura("bianco", 0, lucido=.3), .09, .10, .034)
    viso(x + .10, .18, .11, .058, z, "nero")
    for u in (-.06, .26):
        disco(x + u, .04, .034, "rosa", .003, z, .001)
    striscia([(x + .32, .06), (x + .48, .14), (x + .52, .30)], .11, pittura("bianco", 0, lucido=.3), .06, .15)
    ac = metallo("acciaio", .05, .1, .08)
    uovo(x + .44, .40, .26, .035, ac, .08, .15)
    pezzo([(x + .44 + .20 * math.cos(math.radians(g)), .43 + .18 * math.sin(math.radians(g))) for g in range(0, 181, 9)], ac, .08, .152)
    disco(x + .44, .64, .030, ac, .05, .16)
    scritta("bosco", "ocra", CINZEL, ("Il", "Maniero"), "cucina salentina", x=.82, w=1.24, fm=CINZEL, legno=True)


@insegna("otranto_blupar")
def f():
    """Ristorante: il granchio blu al bancone: tutti lo volevano cacciare, e lui s'è messo a servire."""
    strada((3.2, 1.9))
    x = -.90
    bl = pittura("blu", 0, lucido=1.)
    for s in (-1, 1):
        for k in range(3):
            striscia([(x + s * .30, -.20 - .07 * k), (x + s * (.54 - .05 * k), -.18 - .12 * k), (x + s * (.52 - .08 * k), -.38 - .13 * k)], .075, "azzurro", .07, .03 + .002 * k)
        striscia([(x + s * .32, .02), (x + s * .52, .16), (x + s * .42, .38)], .11, bl, .09, .05)
        pezzo(goccia(0, 0, .36, .22, 90), bl, .11, .06, .03, x=x + s * .40, y=.50, gradi=s * 14)
        pezzo([(0, .22), (-.05, .0), (.05, .0)], "celeste", .012, .168, .002, x=x + s * .42, y=.52, gradi=s * 14)
        filo([(x + s * .12, .14), (x + s * .13, .30)], .022, bl, .10, True)
        ze = disco(x + s * .13, .34, .085, "bianco", .08, .09)
        disco(x + s * .13 + .010, .33, .040, "nero", .008, ze, .002)
    z = molle([(x - .42, .06), (x, .20), (x + .42, .06), (x + .36, -.28), (x, -.40), (x - .36, -.28)], bl, .14, .06)
    segno([(x - .14, -.06), (x, -.13), (x + .14, -.06)], .026, pittura("crema", 0), z)
    for s in (-1, 1):
        molle([(x, -.26), (x + s * .15, -.19), (x + s * .15, -.34)], "carminio", .04, z - .01)
    disco(x, -.26, .035, "bordeaux", .05, z - .01)
    for u in (-.05, 0, .05):
        asse(x + .41 + u, .86, .020, .13, metallo("acciaio"), .03, .09, .006)
    scritta("bianco", "blu", PAYTONE, "Blu Bar", "cucina salentina", cn="blu", cm="azzurro")


@insegna("otranto_malinero")
def f():
    """Ristorante: l'ancora in congedo: berretto, baffi di due alici e la cima per cravatta."""
    strada((3.2, 1.9))
    x = -.90
    fe = pittura("notte", .03, lucido=.7)
    striscia([(x - .52, -.24), (x - .40, -.58), (x, -.76), (x + .40, -.58), (x + .52, -.24)], .17, fe, .12, .03)
    for s in (-1, 1):
        pezzo([(x + s * .38, -.28), (x + s * .68, -.30), (x + s * .53, -.04)], fe, .12, .032)
    z = duro([(x - .18, .46), (x + .18, .46), (x + .14, -.74), (x - .14, -.74)], fe, .13, .04, .05)
    asse(x, -.14, .72, .13, legno("medio"), .12, .06, .05)
    zt = disco(x, .36, .26, "salmone", .13, .07)
    viso(x, .40, .10, .050, zt, giu=.20)
    for s in (-1, 1):
        pezzo(goccia(0, 0, .26, .10, 180), metallo("acciaio", .05, .1, .08), .05, zt - .01, .02, x=x + s * .13, y=.26, gradi=0 if s > 0 else 180)
        disco(x + s * .05, .275, .012, "nero", .004, zt + .040, .001)
    uovo(x, .60, .30, .065, "nero", .14, .075)
    molle([(x - .32, .66), (x + .32, .66), (x + .28, .84), (x, .88), (x - .28, .84)], "bianco", .13, .07)
    disco(x, .74, .050, metallo("oro"), .03, .19)
    filo([(x - .16, .10), (x, .04), (x + .16, .10), (x + .04, -.02), (x + .08, -.28)], .030, corda_(), .20)
    scritta("blu", "crema", SANCREEK, "Marinero", "cucina salentina", legno=True)


@insegna("otranto_rhjs")
def f():
    """Abbigliamento: quattro magliette stese, una lettera l'una: le vocali sono ancora in lavatrice."""
    strada((3.2, 1.9))
    filo([(-1.48, .76), (-.70, .68), (0, .66), (.70, .68), (1.48, .76)], .014, corda_(), .05)
    for k, (t, c, cl) in enumerate((("R", "carminio", "crema"), ("H", "giallo", "blu"), ("J", "petrolio", "crema"), ("S", "viola", "giallo"))):
        u = -1.02 + .68 * k
        g = (-3, 2, -2, 3)[k]
        z = pezzo(raccorda(gi([(-.12, .30), (-.05, .24), (.05, .24), (.12, .30), (.31, .18), (.25, .0), (.17, .05), (.18, -.44), (-.18, -.44), (-.17, .05), (-.25, .0), (-.31, .18)]), .02), c, .06, .05, .014, x=u, y=.38, gradi=g)
        piatta(t, BOWLBY, u, .24, z, None, .26, pittura(cl, 0))
        for s in (-1, 1):
            asse(u + s * .10, .68, .045, .13, legno("chiaro"), .05, .10, .01)
    scritta("nero", "crema", AUDIO, "RHJS", "moda donna · uomo", x=0, w=2.30, y=-.56, h=.66, cn="giallo", cm="crema")


@insegna("otranto_risrey")
def f():
    """Abbigliamento: la gruccia che si crede re: corona in testa, mantello d'ermellino e niente sotto."""
    strada((3.2, 1.9))
    x = -.90
    oro = metallo("oro", .06, .1, .08)
    er = pittura("bianco", 0, lucido=.2)
    duro([(x - .30, .30), (x + .30, .30), (x + .58, -.80), (x - .58, -.80)], "carminio", .07, .02, .04)
    for s in (-1, 1):
        striscia([(x + s * .16, .30), (x + s * .30, -.20), (x + s * .52, -.74)], .15, er, .08, .05, True)
        for k in range(5):
            pezzo(goccia(0, 0, .07, .03, 270), "nero", .004, .131, .001, x=x + s * (.19 + .075 * k), y=.16 - .20 * k)
    striscia([(x - .40, .30), (x - .18, .20), (x, .17), (x + .18, .20), (x + .40, .30)], .19, er, .09, .07)
    for k in range(5):
        pezzo(goccia(0, 0, .08, .034, 270), "nero", .004, .162, .001, x=x - .32 + .16 * k, y=(.25, .19, .165, .19, .25)[k])
    le = legno("medio")
    z = duro([(x - .46, .30), (x - .42, .40), (x - .10, .52), (x + .10, .52), (x + .42, .40), (x + .46, .30), (x + .10, .38), (x - .10, .38)], le, .10, .10, .03)
    viso(x, .46, .060, .036, z, "crema", giu=.065)
    duro([(x - .20, .56), (x + .20, .56), (x + .26, .84), (x + .12, .70), (x, .88), (x - .12, .70), (x - .26, .84)], oro, .10, .09, .012)
    for u, c in ((-.11, "carminio"), (0, "azzurro"), (.11, "carminio")):
        disco(x + u, .62, .030, c, .02, .188)
    scritta("viola", "ocra", YESEVA, "Risrey", "moda donna · uomo")


@insegna("otranto_mamala")
def f():
    """Abbigliamento: la chioccia che veste tutti sotto l'ala: tre pulcini, tre sciarpe fatte a mano."""
    strada((3.2, 1.9))
    x = -.90
    for k, g in enumerate((158, 140, 122)):
        pezzo(goccia(0, 0, .40, .16, 180), ("mattone", "arancio", "mattone")[k], .07, .02 + .003 * k, x=x - .36 + .14 * math.cos(math.radians(g)), y=.06 + .20 * math.sin(math.radians(g)), gradi=g)
    z = molle([(x - .48, .04), (x - .16, .14), (x + .06, .40), (x + .14, .66), (x + .32, .70), (x + .44, .50), (x + .46, .10), (x + .36, -.30), (x, -.46), (x - .36, -.34)], "arancio", .13, .05)
    for u, v in ((.18, .76), (.28, .80), (.37, .74)):
        disco(x + u, v, .060, "carminio", .08, .06)
    pezzo([(x + .41, .60), (x + .60, .52), (x + .42, .46)], "giallo", .06, .08)
    occhi(x + .30, .58, .0001, .055, z, (.012, -.014))
    uovo(x + .44, .38, .035, .065, "carminio", .05, .10)
    striscia([(x + .06, .34), (x + .26, .26), (x + .46, .32)], .11, "viola", .06, z - .02)
    molle([(x - .40, .0), (x - .04, .06), (x + .16, -.10), (x + .06, -.36), (x - .22, -.40), (x - .42, -.22)], "mattone", .04, z - .004)
    for k, (u, c) in enumerate(((-.36, "azzurro"), (.02, "fucsia"), (.38, "verde"))):
        zp = uovo(x + u, -.58, .15, .17, "giallo", .11, .15 + .004 * k)
        viso(x + u, -.52, .050, .030, zp, "arancio")
        asse(x + u, -.66, .24, .065, c, .04, zp - .01, .02)
        asse(x + u + .07, -.73, .06, .13, c, .04, zp - .012, .02)
        for s in (-1, 1):
            filo([(x + u + s * .05, -.74), (x + u + s * .06, -.82)], .012, "arancio", .17, True)
    scritta("bordeaux", "crema", OLEO, "Mamala", "moda donna · uomo", cn="crema")


@insegna("otranto_borghi_d_otlanto")
def f():
    """Bar: la moka che è un borgo intero: finestre accese, panni stesi e la torre che sbuffa caffè."""
    strada((3.2, 1.9))
    x = -.90
    pi = granuloso((.92, .82, .62), (.80, .68, .46), 14, .006, .9)
    striscia([(x + .32, .42), (x + .58, .40), (x + .58, .0), (x + .44, -.06)], .10, "nero", .09, .03, True)
    z = duro([(x - .40, -.16), (x + .40, -.16), (x + .50, -.80), (x - .50, -.80)], pi, .12, .04, .02)
    asse(x, -.10, .74, .12, legno("medio"), .14, .035, .02)
    z2 = duro([(x - .32, -.04), (x + .32, -.04), (x + .44, .52), (x - .54, .52), (x - .38, .36)], pi, .12, .04, .02)
    duro([(x - .46, .54), (x + .46, .54), (x + .08, .72), (x - .08, .72)], "mattone", .14, .035, .015)
    disco(x, .76, .055, "nero", .08, .06)
    for u, v, w, h in ((-.20, .30, .11, .17), (.06, .32, .11, .17), (.26, .28, .09, .15), (-.10, .08, .11, .15), (.18, .06, .11, .15), (-.30, -.34, .11, .17), (.30, -.36, .11, .17)):
        zz = z2 if v > -.1 else z
        LUCI.append(pannello(rett(w, h, .02), acceso((1., .74, .32), .9), .006, zz, x=x + u, y=v, smusso=.002))
        asse(x + u, v - h / 2 - .02, w + .06, .035, "verde", .03, zz, .008)
    pezzo([(x - .11, -.80), (x + .11, -.80)] + [(x + .11 * math.cos(math.radians(g)), -.52 + .11 * math.sin(math.radians(g))) for g in range(0, 181, 12)], "petrolio", .012, z, .003)
    filo([(x - .34, -.20), (x, -.26), (x + .34, -.20)], .007, corda_(), z + .02)
    for u, c in ((-.18, "carminio"), (-.04, "bianco"), (.10, "azzurro"), (.22, "giallo")):
        asse(x + u, -.31, .08, .11, c, .012, z + .014, .01)
    for k, (u, v, q) in enumerate(((-.58, .60, .06), (-.60, .74, .08))):
        disco(x + u, v, q, "bianco", .04, .02 + .002 * k)
    scritta("mattone", "crema", YESEVA, ("Borghi", "d'Otranto"), "caffè · aperitivi", x=.76, w=1.34)


@insegna("otranto_il_colsaro")
def f():
    """Ristorante: il pesce spada corsaro, che la sciabola ce l'ha già in faccia: bandana, cicatrice e orecchino."""
    strada((3.2, 1.9))
    bl = pittura("blu", 0, lucido=.9)
    Y = .24
    pezzo([(.78, Y + .06), (1.50, Y + .02), (.78, Y - .05)], metallo("acciaio", .05, .1, .08), .05, .08, .012)
    pezzo([(-1.10, Y), (-1.44, Y + .34), (-1.34, Y), (-1.44, Y - .34)], bl, .06, .04)
    pezzo([(-.20, Y + .20), (-.08, Y + .60), (.24, Y + .22)], bl, .06, .04)
    pezzo([(-.10, Y - .18), (-.30, Y - .44), (.16, Y - .22)], bl, .06, .04)
    z = molle([(-1.16, Y), (-.60, Y + .18), (.10, Y + .28), (.60, Y + .20), (.86, Y + .02), (.60, Y - .18), (.10, Y - .24), (-.60, Y - .14)], bl, .14, .05)
    molle([(-.90, Y - .06), (-.20, Y - .08), (.60, Y - .08), (.78, Y - .04), (.56, Y - .17), (.10, Y - .23), (-.56, Y - .13)], "celeste", .010, z - .004, .003)
    duro([(.30, Y + .30), (.66, Y + .20), (.70, Y + .09), (.28, Y + .12)], "carminio", .05, z - .03, .03)
    for u, v in ((.38, .20), (.50, .17), (.60, .14), (.46, .24)):
        disco(u, Y + v, .020, "bianco", .004, z + .020, .001)
    for g in (150, 196):
        pezzo(goccia(0, 0, .26, .11, 180), "carminio", .05, z - .03, x=.24, y=Y + .22, gradi=g)
    occhi(.56, Y + .02, .0001, .055, z, (.014, 0))
    filo([(.30, Y + .06), (.38, Y - .08)], .010, "rosa", z, True)
    anello(.34, Y - .14, .055, .014, metallo("oro", .06, .1, .08), .02, z)
    segno([(.58, Y - .09), (.68, Y - .07), (.76, Y - .02)], .020, pittura("nero", 0), z)
    scritta("nero", "ocra", SANCREEK, "Il Corsaro", "cucina salentina", x=0, w=2.60, y=-.58, h=.66, legno=True)


@insegna("otranto_riva_22")
def f():
    """Ristorante: l'ombrellone ventidue, prenotato da una frisa con gli occhiali che fa il bagno di sole."""
    strada((3.2, 1.9))
    x = -.90
    sa = granuloso((.94, .80, .54), (.84, .66, .38), 30, .008, .95)
    molle([(x - .62, -.56), (x, -.48), (x + .60, -.56), (x + .58, -.82), (x - .60, -.82)], sa, .09, .02)
    asse(x + .24, .04, .045, 1.20, legno("chiaro"), .05, .03, .015, 8)
    for k in range(6):
        a0, a1 = 8 + 180 * k / 6, 8 + 180 * (k + 1) / 6
        pezzo([(x + .10, .34)] + [(x + .10 + .58 * math.cos(math.radians(a0 + (a1 - a0) * j / 6)), .34 + .50 * math.sin(math.radians(a0 + (a1 - a0) * j / 6))) for j in range(7)], "azzurro" if k % 2 else "bianco", .09, .05, .012)
    zt = disco(x + .10, .58, .15, "giallo", .03, .14)
    piatta("22", ALFA, x + .10, .58, zt, .20, .13, pittura("blu", 0))
    duro([(x - .58, -.30), (x - .48, -.30), (x - .36, -.62), (x + .10, -.62), (x + .10, -.70), (x - .42, -.70)], "carminio", .11, .07, .02)
    z = disco(x - .22, -.30, .24, crosta(), .12, .09)
    for s in (-1, 1):
        uovo(x - .22 + s * .09, -.26, .080, .060, "nero", .024, z)
    filo([(x - .26, -.25), (x - .18, -.25)], .010, "nero", z + .012, True)
    segno([(x - .30, -.38), (x - .22, -.42), (x - .14, -.38)], .020, pittura("bordeaux", 0), z)
    for s in (0, 1):
        striscia([(x - .06, -.46 - .05 * s), (x + .12, -.52), (x + .26, -.50 - .08 * s)], .055, crosta(), .05, .12 + .003 * s)
    filo([(x + .30 + .07 * k, -.66 + .03 * (-1) ** k) for k in range(5)], .018, "azzurro", .12)
    scritta("azzurro", "bianco", FREDOKA, "Riva 22", "cucina salentina", cn="bianco")


@insegna("otranto_la_madlegada")
def f():
    """Abbigliamento: il gallo dell'alba che non si è ancora svegliato: pigiama a righe, mascherina e sbadiglio."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(9):
        g = 180 * k / 8
        striscia([(x + .50 * math.cos(math.radians(g)), .06 + .50 * math.sin(math.radians(g))), (x + .62 * math.cos(math.radians(g)), .06 + .68 * math.sin(math.radians(g)))], .05, "arancio" if k % 2 else "giallo", .03, .012, True)
    pezzo([(x + .46 * math.cos(math.radians(g)), .06 + .48 * math.sin(math.radians(g))) for g in range(0, 181, 6)], "arancio", .03, .012)
    zb = molle([(x - .28, .04), (x + .28, .04), (x + .42, -.40), (x + .34, -.72), (x - .34, -.72), (x - .42, -.40)], "celeste", .11, .05)
    for k in range(5):
        asse(x - .28 + .14 * k, -.36, .050, .56 if k in (1, 2, 3) else .40, "bianco", .005, zb - .003, .02)
    for v in (-.18, -.36, -.54):
        disco(x, v, .026, "blu", .014, zb)
    z = molle([(x - .22, .40), (x, .50), (x + .22, .40), (x + .24, .14), (x, -.02), (x - .24, .14)], "carminio", .12, .07)
    for u, v in ((-.12, .54), (.0, .60), (.12, .54)):
        disco(x + u, v, .085, "mattone", .09, .05)
    asse(x, .32, .48, .15, "viola", .04, z - .01, .06)
    for s in (-1, 1):
        segno([(x + s * .11 - .055, .33), (x + s * .11, .30), (x + s * .11 + .055, .33)], .018, pittura("crema", 0), z + .030)
    pezzo([(x - .10, .22), (x + .10, .22), (x, .12)], "giallo", .07, z)
    pezzo([(x - .08, .06), (x + .08, .06), (x, -.04)], "giallo", .06, z)
    uovo(x, .10, .060, .045, "bordeaux", .020, z - .002)
    for s in (-1, 1):
        uovo(x + s * .42, -.24, .11, .22, "carminio", .07, .09, s * 16)
        for e in (-1, 0, 1):
            filo([(x + s * .16, -.72), (x + s * .16 + .06 * e, -.84)], .016, "giallo", .07, True)
    scritta("viola", "arancio", DAFOE, ("La", "Madrugada"), "moda donna · uomo", cn="crema", x=.76, w=1.34)


@insegna("otranto_peccato_di_mosto")
def f():
    """Ristorante: il serpente del paradiso che ha cambiato frutto: niente mela, un acino d'uva."""
    strada((3.2, 1.9))
    x = -.90
    ve = liscio((.86, .93, .94), .03, 1., 0)
    asse(x, -.50, .06, .46, ve, .07, .05, .02)
    uovo(x, -.76, .28, .055, ve, .09, .04)
    z = molle([(x - .26, .48), (x + .26, .48), (x + .34, .14), (x + .22, -.18), (x, -.30), (x - .22, -.18), (x - .34, .14)], ve, .08, .04)
    zz = molle([(x - .29, .20), (x + .29, .20), (x + .20, -.14), (x, -.25), (x - .20, -.14)], "bordeaux", .010, z - .002, .003)
    sv = pittura("verde", 0, lucido=.9)
    striscia([(x + .24, -.74), (x + .16, -.56), (x - .16, -.46), (x - .18, -.34), (x + .30, -.12), (x + .40, .02), (x + .10, .12), (x - .34, .10), (x - .46, .28), (x - .36, .46), (x - .12, .56)], .12, sv, .08, .125)
    for u, v in ((-.02, -.50), (.04, -.24), (.24, -.16), (-.14, .11), (.26, .09), (-.44, .24)):
        disco(x + u, v, .030, "giallo", .006, .205, .001)
    zt = uovo(x - .02, .62, .19, .14, sv, .12, .13)
    occhi(x + .01, .67, .075, .044, zt, (.014, -.010))
    segno([(x - .04, .57), (x + .05, .55), (x + .12, .58)], .018, pittura("nero", 0), zt)
    filo([(x + .15, .58), (x + .28, .56), (x + .33, .59)], .010, "carminio", .18)
    disco(x + .44, .54, .095, pittura("viola", 0, lucido=1.), .11, .10)
    pezzo(goccia(0, 0, .17, .08, 180), "verde", .03, .14, x=x + .50, y=.68, gradi=40)
    scritta("bordeaux", "giallo", SANSITA, ("Peccato", "di Mosto"), "cucina salentina", legno=True)


@insegna("otranto_l_altlo_baffo")
def f():
    """Ristorante: un baffo è nero e pettinato, l'altro è uno spaghetto al pomodoro. Nessuno glielo ha detto."""
    strada((3.2, 1.9))
    x = -.90
    z = molle([(x - .40, .44), (x, .58), (x + .40, .44), (x + .42, -.10), (x + .24, -.50), (x, -.58), (x - .24, -.50), (x - .42, -.10)], "salmone", .13, .04)
    for s in (-1, 1):
        disco(x + s * .43, .06, .085, "salmone", .09, .045)
    viso(x, .20, .15, .070, z, giu=.56, guarda=(.010, -.030))
    for s in (-1, 1):
        segno([(x + s * .07, .34), (x + s * .15, .39 + .03 * s), (x + s * .24, .34)], .036, pittura("nero", 0), z)
    uovo(x, .02, .070, .095, "rosa", .06, z - .01)
    molle([(x - .02, -.10), (x - .22, -.06), (x - .44, -.14), (x - .60, .02), (x - .56, -.18), (x - .36, -.30), (x - .10, -.22)], "nero", .07, z)
    pa = pittura("giallo", 0, lucido=.6)
    for k in range(4):
        filo([(x + .02, -.12 - .03 * k), (x + .22, -.10 - .035 * k), (x + .44, -.18 - .03 * k), (x + .60 - .03 * k, -.04 - .05 * k), (x + .52 - .02 * k, .06 - .06 * k)], .020, pa, z + .02 + .004 * k)
    for u, v in ((.18, -.13), (.36, -.20)):
        disco(x + u, v, .045, "carminio", .04, z + .03)
    duro([(x - .30, .50), (x + .30, .50), (x + .26, .64), (x - .26, .64)], "bianco", .15, .035, .03)
    for k, u in enumerate((-.20, 0, .20)):
        disco(x + u, .74, .14, "bianco", .14, .036 + .002 * k)
    asse(x, -.72, .62, .18, "bianco", .07, .03, .06)
    for s in (-1, 1):
        molle([(x, -.72), (x + s * .18, -.63), (x + s * .18, -.81)], "carminio", .05, .10)
    scritta("bosco", "crema", LOBSTER, ("L'Altro", "Baffo"), "cucina salentina")


@insegna("otranto_sosda_e_gusta")
def f():
    """Rosticceria: il parchimetro che non vuole monete: si mangia un panzerotto e ti dà un'ora."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, -.60, .13, .50, "grigio", .08, .03, .03)
    asse(x, -.82, .50, .09, "grigio", .11, .025, .03)
    z = duro([(x - .32, -.34), (x + .32, -.34), (x + .36, .36), (x + .24, .74), (x - .24, .74), (x - .36, .36)], pittura("azzurro", .02, lucido=.9), .13, .04, .09)
    zp = asse(x, .50, .36, .28, "bianco", .012, z, .05)
    piatta("P", OSWALD, x - .09, .50, zp, None, .20, pittura("blu", 0), peso=700)
    piatta("1 h", OSWALD, x + .08, .50, zp, None, .12, pittura("carminio", 0))
    occhi(x, .22, .14, .075, z, (.016, -.020))
    uovo(x, -.06, .22, .13, "nero", .008, z)
    for k in range(4):
        asse(x - .12 + .08 * k, .035, .070, .06, "bianco", .020, z + .004, .012)
    zc = pezzo([(x + .22 + .30 * math.cos(math.radians(g)), -.18 + .24 * math.sin(math.radians(g))) for g in range(0, 181, 9)], crosta(), .10, z + .01, .034)
    for k in range(7):
        g = 180 * k / 6
        disco(x + .22 + .29 * math.cos(math.radians(g)), -.18 + .23 * math.sin(math.radians(g)), .045, crosta(), .07, z + .02 + .002 * k)
    for u, v in ((-.02, -.24), (-.06, -.30)):
        pezzo(goccia(0, 0, .09, .045, 90), "carminio", .03, z, x=x + u, y=v)
    scritta("azzurro", "bianco", PAYTONE, ("Sosta", "e Gusta"), "pizze · rustici · panzerotti", cn="bianco", cm="crema")


@insegna("otranto_spinmaker")
def f():
    """Bar: la barca col vento in poppa: lo spinnaker è una fetta d'arancia e lo scafo un calice di spritz."""
    strada((3.2, 1.9))
    x = -.90
    ve = liscio((.84, .92, .94), .03, 1., 0)
    for k, c in enumerate(("petrolio", "azzurro")):
        filo([(x - .62 + .155 * j, -.74 - .08 * k + .035 * (-1) ** (j + k)) for j in range(9)], .028, c, .05 + .03 * k)
    z = duro([(x - .52, -.28), (x + .54, -.28), (x + .34, -.64), (x - .36, -.64)], ve, .11, .05, .06)
    duro([(x - .45, -.34), (x + .47, -.34), (x + .31, -.59), (x - .32, -.59)], liscio((.98, .42, .06), .05, 1., .2), .010, z - .002, .05, .003)
    viso(x, -.43, .10, .046, z + .008, "crema")
    asse(x - .08, .28, .036, 1.14, legno("chiaro"), .06, .04, .01)
    pezzo([(x - .12, .80), (x - .12, -.18), (x - .50, -.18)], "bianco", .04, .05)
    b = [(x - .02, .74), (x + .30, .68), (x + .54, .34), (x + .50, .02), (x + .30, -.16)]
    molle([(x - .03, .78), (x + .32, .70), (x + .58, .34), (x + .54, .0), (x + .30, -.18), (x + .12, .20)], "arancio", .08, .06, .024)
    zz = molle([(x + .03, .70), (x + .30, .62), (x + .51, .32), (x + .48, .03), (x + .31, -.11), (x + .17, .22)], "crema", .006, .137, .002)
    for a, c, d in (((.06, .66), (.20, .36), (.31, .58)), ((.34, .56), (.21, .33), (.47, .33)), ((.48, .27), (.22, .27), (.46, .05)), ((.43, .02), (.21, .20), (.31, -.07))):
        duro([(x + a[0], a[1]), (x + c[0], c[1]), (x + d[0], d[1])], "arancio", .008, zz, .02, .002)
    pezzo([(x - .08, .88), (x + .12, .84), (x - .08, .80)], "carminio", .03, .05)
    scritta("blu", "arancio", SHRIK, "Spinnaker", "caffè · aperitivi", cn="crema")


@insegna("otranto_iabapa")
def f():
    """Abbigliamento: il papà canguro: il marsupio ce l'ha lui, e dentro il piccolo col cappellino."""
    strada((3.2, 1.9))
    x = -.90
    ca = pittura("ocra", .03, lucido=.3)
    striscia([(x - .22, -.54), (x - .50, -.72), (x - .62, -.56)], .13, ca, .08, .03)
    for s in (-1, 1):
        uovo(x + s * .14, .78, .065, .17, ca, .07, .04, -s * 12)
        uovo(x + s * .14, .77, .032, .11, "rosa", .006, .108, -s * 12, .001)
        uovo(x + s * .24, -.78, .20, .065, ca, .12, .05)
    z = molle([(x - .18, .20), (x + .18, .20), (x + .36, -.24), (x + .34, -.64), (x, -.76), (x - .34, -.64), (x - .36, -.24)], ca, .12, .05)
    duro([(x - .20, .18), (x + .20, .18), (x + .32, -.14), (x - .32, -.14)], "petrolio", .030, z - .016, .03)
    zt = molle([(x - .20, .56), (x, .64), (x + .20, .56), (x + .18, .32), (x, .18), (x - .18, .32)], ca, .12, .08)
    viso(x, .48, .090, .046, zt, giu=.17)
    uovo(x, .38, .050, .035, "nero", .03, zt - .004)
    for s in (-1, 1):
        duro([(x, .20), (x + s * .15, .27), (x + s * .15, .12)], "carminio", .05, z + .02, .015)
        striscia([(x + s * .28, .06), (x + s * .48, -.10), (x + s * .36, -.28)], .10, ca, .07, .12)
    zp = disco(x, -.28, .15, "giallo", .10, z - .01)
    viso(x, -.28, .050, .030, zp)
    pezzo([(x + .15 * math.cos(math.radians(g)), -.23 + .14 * math.sin(math.radians(g))) for g in range(0, 181, 10)], "carminio", .11, z - .008)
    asse(x + .12, -.22, .18, .035, "carminio", .12, z - .008, .014)
    molle([(x - .28, -.36), (x, -.42), (x + .28, -.36), (x + .26, -.62), (x, -.70), (x - .26, -.62)], "sabbia", .13, z - .01, .03)
    scritta("petrolio", "giallo", CHANGO, "Iabapà", "moda donna · uomo")


@insegna("otranto_idlusa")
def f():
    """Enoteca: la bella Idrusa è una bottiglia: velo, perle e uno sguardo che ferma una flotta."""
    strada((3.2, 1.9))
    x = -.90
    molle([(x, .88), (x + .30, .68), (x + .40, .10), (x + .54, -.66), (x + .34, -.80), (x - .34, -.80), (x - .54, -.66), (x - .40, .10), (x - .30, .68)], "cipria", .05, .015)
    ve = liscio((.06, .20, .12), .04, 1., .05)
    z = molle([(x - .13, .64), (x + .13, .64), (x + .14, .30), (x + .32, .08), (x + .32, -.72), (x, -.78), (x - .32, -.72), (x - .32, .08), (x - .14, .30)], ve, .13, .05)
    asse(x, .70, .30, .15, "bordeaux", .15, .045, .03)
    oro = metallo("oro", .06, .1, .08)
    duro([(x - .18, .76), (x + .18, .76), (x + .22, .90), (x + .09, .82), (x, .92), (x - .09, .82), (x - .22, .90)], oro, .10, .07, .010)
    zt = asse(x, -.22, .52, .56, "crema", .012, z - .002, .06)
    for s in (-1, 1):
        segno([(x + s * .11 - .06, -.11), (x + s * .11, -.08), (x + s * .11 + .06, -.11)], .016, pittura("nero", 0), zt)
        disco(x + s * .11, -.14, .032, "verde", .006, zt, .002)
        disco(x + s * .11, -.14, .014, "nero", .004, zt + .007, .001)
        disco(x + s * .17, -.24, .032, "rosa", .003, zt, .001)
    pezzo(cuore(0, 0, .050), "carminio", .008, zt, .002, x=x, y=-.34)
    for k in range(9):
        g = 200 + 140 * k / 8
        disco(x + .25 * math.cos(math.radians(g)), .30 + .24 * math.sin(math.radians(g)), .030, pittura("bianco", 0, lucido=1.), .04, z - .012)
    disco(x, .00, .040, "carminio", .05, z - .01)
    scritta("bordeaux", "ocra", PLAYBALL, "Idrusa", "vini del Salento", cn="crema")


@insegna("otranto_l_ortare")
def f():
    """Ristorante: lo spaventapasseri che non spaventa: il passero gli sta sul cappello e aspetta il pranzo."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, -.48, .08, .70, legno("medio"), .06, .02, .02)
    asse(x, .06, 1.16, .07, legno("medio"), .06, .03, .02)
    pa = pittura("giallo", .05, lucido=.1)
    for s in (-1, 1):
        for k in range(4):
            filo([(x + s * .52, .06), (x + s * .64, .14 - .055 * k)], .012, pa, .07, True)
    z = duro([(x - .48, .18), (x + .48, .18), (x + .48, -.06), (x + .26, -.08), (x + .30, -.52), (x - .30, -.52), (x - .26, -.08), (x - .48, -.06)], "carminio", .09, .05, .03)
    for u, v, c, g in ((-.14, -.28, "azzurro", 10), (.15, -.14, "giallo", -14)):
        asse(x + u, v, .17, .17, c, .010, z, .02, g)
    for k in range(6):
        filo([(x - .25 + .10 * k, -.50), (x - .28 + .11 * k, -.64)], .012, pa, .07, True)
    zt = disco(x, .34, .24, pittura("sabbia", .05, lucido=.1), .12, .07)
    viso(x, .36, .095, .052, zt)
    pezzo([(x - .03, .32), (x + .03, .32), (x + .16, .26)], "arancio", .05, zt)
    uovo(x, .52, .38, .055, pa, .13, .09)
    molle([(x - .20, .54), (x + .20, .54), (x + .15, .74), (x - .15, .74)], pa, .12, .085)
    asse(x, .57, .40, .05, "verde", .13, .088, .01)
    b = x + .02
    molle([(b - .14, .80), (b - .02, .87), (b + .10, .86), (b + .12, .76), (b - .02, .72)], "marrone", .08, .10)
    pezzo([(b + .11, .84), (b + .19, .81), (b + .11, .78)], "giallo", .03, .14)
    occhi(b + .07, .82, .0001, .020, .183, (.003, 0))
    for u, c in ((-.44, "arancio"), (.44, "viola")):
        pezzo(goccia(0, 0, .30, .14, 270), c, .08, .05, x=x + u, y=-.66)
        for g in (-24, 0, 24):
            pezzo(goccia(0, 0, .15, .05, 90), "verde", .04, .05, x=x + u + .03 * g / 24, y=-.50, gradi=-g)
    scritta("verde", "crema", CHANGO, "L'Ortale", "cucina salentina", legno=True)


@insegna("otranto_la_botte_del_barone")
def f():
    """Bevande: il barone è una botte con la fascia e la medaglia, e il rubinetto al posto giusto del naso."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("medio")
    z = molle([(x - .36, .44), (x + .36, .44), (x + .50, -.12), (x + .36, -.66), (x - .36, -.66), (x - .50, -.12)], le, .13, .05, .04)
    for u in (-.22, -.07, .08, .23):
        filo([(x + u, .42), (x + u * 1.25, -.12), (x + u, -.64)], .005, "cacao", z)
    me = metallo("acciaio", .15, .1, .15)
    for v, w in ((.34, .82), (-.56, .82)):
        asse(x, v, w, .07, me, .145, .046, .02)
    duro([(x - .44, .14), (x - .36, .30), (x + .44, -.38), (x + .38, -.52)], "carminio", .020, z - .006, .02)
    occhi(x, .12, .15, .068, z + .016, (0, 0))
    anello(x + .15, .12, .105, .020, metallo("oro", .06, .1, .08), .02, z + .018)
    filo([(x + .25, .09), (x + .32, -.16), (x + .28, -.34)], .007, metallo("oro"), z + .02)
    ot = metallo("ottone", .06, .1, .06)
    asse(x, -.02, .10, .15, ot, .12, z, .03)
    asse(x, .07, .20, .045, ot, .05, z + .10, .02)
    for s in (-1, 1):
        molle([(x, -.14), (x + s * .14, -.10), (x + s * .30, -.14), (x + s * .32, -.05), (x + s * .22, -.20), (x + s * .08, -.22)], "grigio", .04, z + .014, .014)
    disco(x + .28, -.42, .075, metallo("oro", .06, .1, .08), .03, z + .014)
    oro = metallo("oro", .06, .1, .08)
    asse(x, .52, .60, .09, oro, .13, .05, .03)
    for k in range(5):
        filo([(x - .24 + .12 * k, .54), (x - .28 + .14 * k, .70)], .012, oro, .11, True)
        disco(x - .28 + .14 * k, .74, .050, pittura("bianco", 0, lucido=1.), .07, .08)
    for s in (-1, 1):
        asse(x + s * .24, -.78, .16, .14, "nero", .11, .04, .04)
    scritta("nero", "ocra", ALFA, ("La Botte", "del Barone"), "bevande · vini", legno=True, x=.78, w=1.32)


@insegna("otranto_vicoro_matto")
def f():
    """Ristorante: nel vicolo matto le case si sporgono così tanto che finiscono per darsi un bacio."""
    strada((3.2, 1.9))
    x = -.90
    for s, c, t in ((-1, "rosa", "mattone"), (1, "giallo", "petrolio")):
        p = [(x + s * .62, -.80), (x + s * .20, -.80), (x + s * .28, -.30), (x + s * .05, .28), (x + s * .40, .44), (x + s * .58, -.10)]
        z = duro(p, c, .11, .03 + .003 * s, .03)
        duro([(x + s * .0, .26), (x + s * .18, .66), (x + s * .50, .46)], t, .14, .03 + .003 * s, .03)
        occhi(x + s * .30, .22, .065, .040, z, (-s * .012, 0))
        uovo(x + s * .055, .14, .070, .055, "carminio", .12, .05 + .004 * s, s * 20)
        LUCI.append(pannello(rett(.11, .16, .02), acceso((1., .76, .34), .9), .006, z, x=x + s * .42, y=-.14, smusso=.002))
        asse(x + s * .42, -.24, .17, .04, legno("medio"), .03, z, .01)
        pezzo([(x + s * .34, -.80), (x + s * .52, -.80), (x + s * .52, -.56), (x + s * .43, -.48), (x + s * .34, -.56)], "bosco", .012, z, .003)
    filo([(x - .30, -.02), (x, -.10), (x + .30, -.02)], .007, corda_(), .10)
    for u, c in ((-.14, "azzurro"), (0, "crema"), (.14, "carminio")):
        asse(x + u, -.16, .10, .13, c, .016, .09, .01)
    asse(x, -.84, 1.28, .07, "grigio", .12, .02, .02)
    for u, v, q in ((-.06, .62, .055), (.06, .76, .070), (-.02, .88, .045)):
        pezzo(cuore(0, 0, q), "carminio", .03, .02, x=x + u, y=v)
    scritta("viola", "giallo", BERK, ("Vicolo", "Matto"), "cucina salentina")


@insegna("otranto_la_dimora_di_idrusa")
def f():
    """Abbigliamento: la gonna a palazzo, nel senso vero: portone, balcone e una finestra accesa."""
    strada((3.2, 1.9))
    x = -.90
    z = duro([(x - .16, .24), (x + .16, .24), (x + .58, -.78), (x - .58, -.78)], "crema", .11, .03, .03)
    for v, w in ((-.10, .60), (-.46, .90)):
        asse(x, v, w, .045, "sabbia", .04, z - .01, .01)
    asse(x, -.78, 1.22, .08, "sabbia", .15, .025, .02)
    pezzo([(x - .13, -.76), (x + .13, -.76)] + [(x + .13 * math.cos(math.radians(g)), -.62 + .11 * math.sin(math.radians(g))) for g in range(0, 181, 12)], "bosco", .014, z, .003)
    for u, v, l in ((-.34, -.62, 0), (.34, -.62, 0), (-.18, -.26, 0), (.18, -.26, 1), (0, .05, 0)):
        if l:
            LUCI.append(pannello(rett(.12, .18, .02), acceso((1., .74, .32), 1.), .008, z, x=x + u, y=v, smusso=.002))
        else:
            asse(x + u, v, .12, .17, "azzurro", .008, z, .02)
        for s in (-1, 1):
            asse(x + u + s * .085, v, .045, .18, "verde", .016, z, .006)
    asse(x + .18, -.38, .30, .035, "sabbia", .06, z, .01)
    for k in range(6):
        filo([(x + .06 + .048 * k, -.37), (x + .06 + .048 * k, -.28)], .007, "nero", z + .05, True)
    zb = duro([(x - .17, .24), (x + .17, .24), (x + .22, .56), (x + .07, .46), (x - .07, .46), (x - .22, .56)], "bordeaux", .11, .04, .02)
    for s in (-1, 1):
        filo([(x + s * .20, .54), (x + s * .14, .72), (x, .76)], .012, "bordeaux", .08)
        disco(x + s * .24, .48, .075, "bordeaux", .10, .035)
    filo([(x, .74), (x, .84), (x + .05, .88), (x + .07, .82)], .012, metallo("acciaio"), .06)
    asse(x, .24, .36, .06, metallo("oro", .08, .1, .08), .13, .035, .02)
    scritta("bordeaux", "crema", YESEVA, ("La Dimora", "di Idrusa"), "moda donna · uomo")


@insegna("otranto_maie")
def f():
    """Borse: la borsetta piramide, coi gradini dei Maya e il sole per chiusura: la profezia è il prezzo."""
    strada((3.2, 1.9))
    x = -.90
    cu = pittura("mattone", .03, lucido=.5)
    anello(x, .30, .34, .060, "cacao", .06, .03, 1.5)
    for k in range(4):
        z = asse(x, -.70 + .25 * k, 1.20 - .25 * k, .26, cu if k % 2 else "terracotta", .13 - .004 * k, .04, .02)
        for j in range(7 - k):
            asse(x + (j - (6 - k) / 2) * .155, -.70 + .25 * k, .085, .085, "giallo" if (j + k) % 2 else "petrolio", .006, z, .01, 45)
    asse(x, -.45, .26, .76, "crema", .15, .04, .01)
    for k in range(7):
        asse(x, -.78 + .105 * k, .26, .022, "sabbia", .010, .189, .004)
    oro = metallo("oro", .06, .1, .08)
    for k in range(12):
        g = 30 * k
        pezzo([(.15, .035), (.25, 0), (.15, -.035)], oro, .03, .16, x=x, y=.16, gradi=g)
    zs = disco(x, .16, .165, oro, .06, .16)
    viso(x, .18, .060, .032, zs, "bordeaux")
    scritta("petrolio", "giallo", LILITA, "Maie", "borse · accessori", cn="giallo", cm="crema")


@insegna("otranto_il_cicrope")
def f():
    """Abbigliamento: il ciclope che si è fatto fare il dolcevita su misura, e strizza l'unico occhio."""
    strada((3.2, 1.9))
    x = -.90
    la = granuloso((.60, .16, .14), (.46, .10, .10), 30, .006, .95)
    molle([(x - .36, -.24), (x + .36, -.24), (x + .60, -.46), (x + .60, -.82), (x - .60, -.82), (x - .60, -.46)], la, .11, .03)
    asse(x, -.20, .56, .20, la, .15, .05, .06)
    for k in range(7):
        asse(x - .21 + .07 * k, -.20, .016, .18, "bordeaux", .010, .194, .004)
    z = molle([(x - .36, .44), (x, .62), (x + .36, .44), (x + .40, .08), (x + .24, -.16), (x - .24, -.16), (x - .40, .08)], "salvia", .14, .06)
    for s in (-1, 1):
        disco(x + s * .41, .20, .085, "salvia", .09, .06)
    sagomato([poligono(44, .19)], .020, pittura("bianco", 0, lucido=1.), z, .006, x, .26)
    sagomato([poligono(34, .100)], .010, pittura("azzurro", 0), z + .020, .003, x + .020, .25)
    sagomato([poligono(26, .052)], .008, pittura("nero", 0), z + .030, .002, x + .024, .25)
    disco(x + .050, .285, .018, "bianco", .004, z + .038, .001)
    striscia([(x - .22, .44), (x, .52), (x + .22, .44)], .070, "nero", .04, z)
    segno([(x - .15, -.01), (x, -.07), (x + .17, .01)], .030, pittura("bordeaux", 0), z)
    pezzo([(x + .05, -.045), (x + .12, -.025), (x + .085, -.10)], "bianco", .012, z + .002)
    pezzo([(-.06, -.04), (.06, -.04), (.0, .20)], "crema", .08, .09, x=x, y=.64)
    scritta("notte", "giallo", BOWLBY, ("Il", "Ciclope"), "moda donna · uomo", c2="giallo")


@insegna("otranto_ontine")
def f():
    """Abbigliamento: il vestito d'acqua appeso alla gruccia: l'orlo sono tre ondine, e ci nuota un pesce."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x, .68), (x, .78), (x + .06, .84), (x + .08, .76)], .014, metallo("acciaio"), .05)
    duro([(x - .34, .58), (x, .70), (x + .34, .58), (x + .34, .53), (x, .62), (x - .34, .53)], legno("medio"), .05, .03, .01)
    for k, (c, v, d) in enumerate((("blu", -.72, 0), ("azzurro", -.50, .5), ("celeste", -.28, 0))):
        w = .58 - .12 * k
        a = [(x - .12, .10), (x + .12, .10), (x + w, v + .06)]
        n = 6 - k
        for j in range(n):
            t0 = x + w - 2 * w * j / n
            a += [(t0 - w / n * .5, v - .08), (t0 - w / n * 1.3, v + .0), (t0 - 2 * w / n, v + .06)]
        duro(a, c, .06, .03 + .034 * k, .02)
    z = duro([(x - .22, .58), (x - .10, .40), (x + .10, .40), (x + .22, .58), (x + .17, .20), (x + .13, .06), (x - .13, .06), (x - .17, .20)], "azzurro", .12, .05, .02)
    asse(x, .08, .30, .06, "bianco", .14, .05, .02)
    zp = molle([(x - .08, -.14), (x + .06, -.07), (x + .18, -.14), (x + .06, -.21)], "arancio", .03, .156, .010)
    pezzo([(x - .06, -.14), (x - .17, -.07), (x - .17, -.21)], "arancio", .03, .156)
    occhi(x + .10, -.125, .0001, .020, zp, (.003, 0))
    for u, v, q in ((.28, -.02, .025), (.33, .07, .018), (.27, .15, .014)):
        disco(x + u, v, q, "bianco", .03, .05)
    scritta("petrolio", "celeste", PARISIENNE, "Ondine", "moda donna · uomo", cm="celeste")


@insegna("otranto_the_cole")
def f():
    """Abbigliamento: il torsolo di mela in giacca e cravatta: conta quello che hai dentro, ma vestito bene."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x, .66), (x + .04, .80)], .026, "marrone", .06, True)
    pezzo(goccia(0, 0, .26, .12, 180), "verde", .04, .07, x=x + .18, y=.82, gradi=14)
    po = pittura("crema", .02, lucido=.5)
    ros = pittura("carminio", 0, lucido=1.)
    z = molle([(x - .30, .56), (x + .30, .56), (x + .16, .30), (x + .12, .0), (x + .18, -.30), (x + .28, -.52), (x - .28, -.52), (x - .18, -.30), (x - .12, .0), (x - .16, .30)], po, .12, .05)
    molle([(x - .40, .58), (x - .20, .70), (x, .62), (x + .20, .70), (x + .40, .58), (x + .30, .46), (x, .50), (x - .30, .46)], ros, .15, .045)
    viso(x, .28, .075, .044, z)
    for s in (-1, 1):
        duro([(x + s * .06, .06), (x + s * .34, .0), (x + s * .46, -.16), (x + s * .44, -.66), (x + s * .03, -.66), (x + s * .03, -.28)], "notte", .11, .09 + .002 * s, .03)
        duro([(x + s * .08, .07), (x + s * .22, .00), (x + s * .16, -.12), (x + s * .03, -.30)], "blu", .03, .198 + .002 * s, .01)
    molle([(x - .36, -.64), (x + .36, -.64), (x + .30, -.78), (x + .10, -.84), (x - .10, -.84), (x - .30, -.78)], ros, .13, .045)
    pezzo([(x - .05, .04), (x + .05, .04), (x + .03, -.04), (x + .07, -.24), (x, -.32), (x - .07, -.24), (x - .03, -.04)], "giallo", .03, .205)
    for v in (-.42, -.54):
        disco(x + .08, v, .022, metallo("oro"), .02, .20)
    scritta("nero", "carminio", JOSEFINO, "The Core", "moda donna · uomo", fm=JOSEFINO)


@insegna("otranto_impelo")
def f():
    """Abbigliamento: il pinguino imperatore sul serio: alloro in testa, toga rossa e dito puntato, se l'avesse."""
    strada((3.2, 1.9))
    x = -.90
    ne = pittura("nero", 0, lucido=.6)
    for s in (-1, 1):
        uovo(x + s * .15, -.80, .15, .050, "arancio", .11, .05)
    striscia([(x + .30, .16), (x + .50, .34), (x + .56, .58)], .13, ne, .08, .04)
    a = molle([(x - .22, .62), (x, .72), (x + .22, .62), (x + .30, .30), (x + .40, -.20), (x + .32, -.70), (x - .32, -.70), (x - .40, -.20), (x - .30, .30)], ne, .12, .05)
    z = molle([(x - .18, .18), (x, .24), (x + .18, .18), (x + .28, -.20), (x + .22, -.64), (x - .22, -.64), (x - .28, -.20)], "bianco", .012, a - .003, .004)
    for s in (-1, 1):
        uovo(x + s * .19, .36, .060, .11, "giallo", .006, a - .002, 0, .002)
    occhi(x, .48, .085, .048, a, (0, 0))
    pezzo([(x - .06, .42), (x + .06, .42), (x, .28)], "arancio", .06, a)
    duro([(x - .36, .22), (x - .16, .24), (x + .38, -.34), (x + .42, -.70), (x + .12, -.74), (x - .44, -.12)], "carminio", .05, z - .006, .05)
    filo([(x - .18, .22), (x + .36, -.34)], .014, metallo("oro"), z + .044)
    filo([(x - .36, .02), (x + .14, -.68)], .010, "bordeaux", z + .042)
    disco(x - .24, .17, .050, metallo("oro", .06, .1, .08), .04, z + .03)
    for s in (-1, 1):
        for k in range(5):
            g = 20 + 26 * k
            pezzo(goccia(0, 0, .14, .055, 180), metallo("oro", .06, .1, .08), .025, a - .03 + .002 * k, x=x + s * .27 * math.cos(math.radians(g)), y=.52 + .24 * math.sin(math.radians(g)), gradi=(g + 60) if s > 0 else (120 - g))
    scritta("bordeaux", "ocra", CINZEL, "Impero", "moda donna · uomo", cn="giallo", cm="crema", fm=CINZEL)


@insegna("otranto_napabijri")
def f():
    """Abbigliamento: l'orso polare in vacanza nel Salento, che il piumino arancione non se lo toglie mai."""
    strada((3.2, 1.9))
    x = -.90
    bi = pittura("bianco", 0, lucido=.3)
    for s in (-1, 1):
        asse(x + s * .17, -.74, .24, .20, bi, .11, .04, .07)
        striscia([(x + s * .32, .06), (x + s * .52, -.16), (x + s * .46, -.40)], .19, "arancio", .10, .035)
        disco(x + s * .46, -.46, .095, bi, .10, .04)
        disco(x + s * .22, .78, .095, bi, .09, .04)
        disco(x + s * .22, .78, .048, "cipria", .006, .128, .001)
    for k in range(4):
        z = asse(x, .02 - .175 * k, (.64, .74, .78, .76)[k], .19, "arancio", .12, .05 + .002 * k, .08)
    filo([(x, .10), (x, -.58)], .012, metallo("acciaio"), z - .004, True)
    asse(x + .20, -.06, .17, .09, "blu", .012, z - .006, .01)
    zt = molle([(x - .30, .62), (x, .76), (x + .30, .62), (x + .32, .34), (x, .16), (x - .32, .34)], bi, .13, .07)
    occhi(x, .54, .12, .042, zt, (0, 0))
    uovo(x, .38, .13, .10, "crema", .05, zt - .01)
    uovo(x, .43, .050, .036, "nero", .03, zt + .034)
    segno([(x - .05, .34), (x, .32), (x + .05, .34)], .014, pittura("nero", 0), zt + .040)
    for k in range(7):
        g = 200 + 140 * k / 6
        disco(x + .36 * math.cos(math.radians(g)), .26 + .18 * math.sin(math.radians(g)), .080, "sabbia", .09, .11 + .002 * k)
    for u, v in ((-.56, .50), (.56, .42)):
        pezzo(goccia(0, 0, .11, .06, 90), "azzurro", .03, .02, x=x + u, y=v)
    scritta("notte", "arancio", PAYTONE, "Napabijri", "moda donna · uomo", cn="bianco", cm="arancio")


@insegna("otranto_friggitoria_guglia_matta")
def f():
    """Ristorante: la guglia di calamari fritti, anello su anello fino al cielo, e in cima un gamberetto di vedetta."""
    strada((3.2, 1.9))
    x = -.90
    fr = crosta()
    pi = granuloso((.92, .82, .62), (.80, .68, .46), 14, .006, .9)
    duro([(x - .46, -.56), (x + .46, -.56), (x + .52, -.82), (x - .52, -.82)], pi, .13, .03, .02)
    for k in range(7):
        w = .40 - .050 * k
        z = uovo(x + .035 * (-1) ** k, -.46 + .165 * k, w, .105, fr, .13, .04 + .003 * k, 5 * (-1) ** k)
        uovo(x + .035 * (-1) ** k, -.44 + .165 * k, w * .50, .030, "ocra", .004, z - .002, 5 * (-1) ** k, .001)
    for s in (-1, 1):
        for k in range(2):
            pezzo(goccia(0, 0, .28 - .05 * k, .10, 90), fr, .08, .035, x=x + s * (.50 - .06 * k), y=-.38 + .30 * k, gradi=s * 10)
    viso(x + .0, -.30, .14, .070, .19, guarda=(.014, .014))
    filo([(x - .05, .62), (x + .06, .70), (x + .04, .82), (x - .06, .86), (x - .12, .80)], .042, "salmone", .09)
    occhi(x - .075, .875, .0001, .020, .135, (0, 0))
    for s in (-1, 1):
        filo([(x - .12, .84), (x - .22, .88 + .03 * s)], .006, "carminio", .12)
    for k in range(5):
        disco(x - .40 + .20 * k, -.56, .075, "giallo" if k % 2 else fr, .10, .07 + .002 * k)
    scritta("petrolio", "giallo", CHANGO, ("Friggitoria", "Guglia Matta"), "cucina salentina", x=.76, w=1.36)


@insegna("otranto_classe_81")
def f():
    """Ristorante: la musicassetta dell'81 col nastro che esce: è uno spaghetto, e si riavvolge con la forchetta."""
    strada((3.2, 1.9))
    x = -.90
    z = asse(x, .26, 1.16, .76, "nero", .10, .03, .06)
    zz = asse(x, .32, 1.02, .52, "crema", .010, z - .002, .04)
    for v, c in ((.52, "carminio"), (.47, "arancio"), (.42, "giallo")):
        asse(x, v, 1.02, .050, c, .004, zz, .004)
    asse(x, .24, .70, .24, "nero", .006, zz, .10)
    for s in (-1, 1):
        zr = disco(x + s * .22, .24, .090, "bianco", .012, zz + .006)
        disco(x + s * .22 + .012, .235, .040, "nero", .006, zr, .001)
        for k in range(6):
            g = 60 * k
            disco(x + s * .22 + .068 * math.cos(math.radians(g)), .24 + .068 * math.sin(math.radians(g)), .010, "grigio", .004, zr, .001)
    segno([(x - .08, .18), (x, .15), (x + .08, .18)], .018, pittura("crema", 0), zz + .008)
    duro([(x - .36, -.11), (x + .36, -.11), (x + .30, .01), (x - .30, .01)], "ardesia", .014, z, .01)
    sp = pittura("giallo", 0, lucido=.6)
    filo([(x - .24, -.12), (x - .30, -.30), (x - .10, -.34), (x - .20, -.50), (x + .02, -.56), (x + .22, -.46), (x + .30, -.34)], .018, sp, .07)
    filo([(x + .22, -.12), (x + .12, -.26), (x + .26, -.34), (x + .34, -.30)], .018, sp, .075)
    ac = metallo("acciaio", .05, .1, .08)
    for u in (-.06, -.02, .02, .06):
        asse(x + .34 + u, -.34, .020, .22, ac, .04, .08, .008)
    asse(x + .34, -.47, .16, .08, ac, .04, .08, .03)
    asse(x + .34, -.68, .045, .36, ac, .04, .08, .02)
    for k in range(4):
        uovo(x + .34, -.28 - .04 * k, .11 - .01 * abs(k - 1), .030, sp, .07, .10 + .002 * k, 8 * (-1) ** k)
    scritta("bordeaux", "giallo", SHRIK, "Classe 81", "cucina salentina", cn="crema")


@insegna("otranto_l_ora_di_mezzu")
def f():
    """Ristorante: l'orologio a cucù che a mezzogiorno non fa cucù: fa uscire un pollo arrosto."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("medio")
    duro([(x - .40, .30), (x + .40, .30), (x + .40, -.44), (x - .40, -.44)], le, .11, .03, .02)
    pezzo([(x - .40, .28), (x + .40, .28), (x, .70)], le, .11, .0305, .012)
    for s in (-1, 1):
        striscia([(x, .78), (x + s * .56, .26)], .12, "mattone", .15, .03, True)
    zq = disco(x, -.14, .25, "crema", .03, .14)
    for k in range(12):
        g = 30 * k
        asse(x + .20 * math.cos(math.radians(g)), -.14 + .20 * math.sin(math.radians(g)), .045 if k % 3 == 0 else .025, .014, "nero", .004, zq, .002, g)
    for l, w in ((.12, .030), (.17, .018)):
        asse(x, -.14 + l / 2, w, l, "nero", .008, zq + .002, .006)
    disco(x, -.14, .022, "carminio", .014, zq)
    pezzo([(x - .15, .18), (x + .15, .18)] + [(x + .15 * math.cos(math.radians(g)), .34 + .13 * math.sin(math.radians(g))) for g in range(0, 181, 12)], "nero", .006, .141, .001)
    for s in (-1, 1):
        duro([(x + s * .16, .18), (x + s * .30, .14), (x + s * .30, .42), (x + s * .16, .44)], "verde", .03, .141, .01)
    po = pittura("ocra", 0, lucido=1.)
    z = uovo(x, .29, .13, .10, po, .10, .16)
    for s in (-1, 1):
        uovo(x + s * .12, .24, .070, .038, po, .07, .18, s * 30)
        disco(x + s * .19, .28, .022, "bianco", .05, .19)
    occhi(x, .31, .045, .026, z, (0, 0))
    for s, l in ((-1, .22), (1, .30)):
        filo([(x + s * .16, -.44), (x + s * .16, -.44 - l)], .008, metallo("ottone"), .06, True)
        pezzo(goccia(0, 0, .20, .09, 90), metallo("ottone", .1, .1, .08), .06, .04, x=x + s * .16, y=-.50 - l)
    scritta("bosco", "ocra", OLEO, ("L'Ora", "di Mezzo"), "cucina salentina", legno=True)


@insegna("otranto_ice_damy")
def f():
    """Gelateria: la dama col gonnellone di cialda, la parrucca di panna e il ventaglio di wafer."""
    strada((3.2, 1.9))
    x = -.90
    ci = granuloso((.92, .68, .36), (.80, .54, .24), 20, .004, .6)
    z = duro([(x - .10, .10), (x + .10, .10), (x + .46, -.80), (x - .46, -.80)], ci, .12, .03, .03)
    for k in range(4):
        v = -.10 - .18 * k
        w = .13 + .40 * (.10 - v) * .95
        filo([(x - w, v), (x + w * .9, v - .14)], .010, "marrone", z, True)
        filo([(x + w, v), (x - w * .9, v - .14)], .010, "marrone", z + .002, True)
    for k in range(7):
        disco(x - .42 + .14 * k, -.80, .085, "rosa" if k % 2 else "bianco", .13, .04 + .002 * k)
    duro([(x - .12, .06), (x + .12, .06), (x + .20, .30), (x - .20, .30)], "fucsia", .12, .05, .03)
    zt = molle([(x - .16, .56), (x, .62), (x + .16, .56), (x + .15, .40), (x, .28), (x - .15, .40)], "cipria", .12, .08)
    viso(x, .47, .065, .034, zt, "carminio")
    disco(x - .09, .39, .012, "nero", .003, zt, .0005)
    for k, (u, v, q) in enumerate(((-.20, .54, .09), (.20, .54, .09), (-.17, .66, .11), (.17, .66, .11), (0, .70, .14), (-.06, .82, .09))):
        disco(x + u, v, q, "bianco", .11, .06 + .003 * k)
    disco(x - .04, .90, .050, "carminio", .07, .11)
    for s in (-1, 1):
        striscia([(x + s * .17, .24), (x + s * .36, .10), (x + s * (.44 if s > 0 else .30), (.24 if s > 0 else -.10))], .075, "cipria", .06, .11)
    for k in range(6):
        pezzo([(0, 0), (.26, -.035), (.28, 0), (.26, .035)], "giallo" if k % 2 else ci, .030, .15 + .003 * k, x=x + .44, y=.24, gradi=20 + 24 * k)
    scritta("fucsia", "bianco", LIMELIGHT, "Ice Damy", "gelati · spumoni", cn="bianco", cm="crema", x=.76, w=1.34)


@insegna("otranto_berledibi")
def f():
    """Calzature: lo scarpone e la scarpina col tacco, che hanno annodato i lacci e non si lasciano più."""
    strada((3.2, 1.9))
    x = -.90
    ma = pittura("marrone", .03, lucido=.5)
    z = duro([(x - .56, .44), (x - .22, .44), (x - .20, .02), (x - .02, -.14), (x - .02, -.40), (x - .58, -.40)], ma, .13, .04, .07)
    asse(x - .30, -.45, .60, .11, "nero", .15, .035, .03)
    asse(x - .39, .46, .38, .09, "sabbia", .15, .035, .04)
    viso(x - .38, .20, .085, .050, z, "crema", guarda=(.014, 0))
    for k in range(3):
        filo([(x - .30 + .05 * k, -.02 - .07 * k), (x - .18 + .05 * k, .03 - .07 * k)], .014, "giallo", z, True)
    ro = pittura("carminio", 0, lucido=1.)
    zs = molle([(x + .58, .20), (x + .52, .30), (x + .40, .02), (x + .24, -.16), (x + .04, -.28), (x + .06, -.40), (x + .24, -.38), (x + .46, -.14)], ro, .12, .08, .030)
    pezzo([(x + .48, .06), (x + .60, .16), (x + .57, -.48), (x + .52, -.48)], ro, .08, .07)
    occhi(x + .32, -.16, .050, .036, zs, (-.010, 0))
    filo([(x - .12, .0), (x + .02, .20), (x + .12, .10), (x + .0, .06), (x + .14, .24), (x + .26, .0)], .014, "giallo", .20)
    for u, v, q in ((-.06, .52, .07), (.10, .66, .09), (.02, .82, .05)):
        pezzo(cuore(0, 0, q), "fucsia", .03, .02, x=x + u, y=v)
    asse(x, -.60, 1.24, .12, legno("scuro"), .12, .02, .03)
    scritta("crema", "marrone", OLEO, "Berledibi", "scarpe · borse", cn="carminio", cm="marrone")


@insegna("otranto_di_borina")
def f():
    """Caffè: il cornetto che naviga di bolina, tutto sbandato, con la vela fatta di tovagliolo e il caffè sottovento."""
    strada((3.2, 1.7))
    x = -.90
    m = lambda p: [(x + a * math.cos(.28) + b * math.sin(.28), -.20 - a * math.sin(.28) + b * math.cos(.28)) for a, b in p]
    cr = crosta()
    for k in range(7):
        t = -1 + 2 * k / 6
        u, v = m([(.50 * t, -.14 + .20 * t * t)])[0]
        z = uovo(u, v, .17 - .06 * abs(t), .15 - .05 * abs(t), cr, .12 - .01 * abs(t), .05 + .003 * (3 - abs(k - 3)), -16 + 46 * t)
    viso(*m([(.10, -.14)])[0], .085, .042, .182)
    pezzo(m([(-.015, .02), (.015, .02), (.015, .98), (-.015, .98)]), legno("medio"), .05, .05)
    pezzo(m([(.04, .94), (.48, .12), (.04, .10)]), "bianco", .04, .055)
    pezzo(m([(.06, .46), (.27, .46), (.35, .34), (.06, .34)]), "carminio", .004, .098, .001)
    pezzo(m([(-.04, .86), (-.36, .14), (-.04, .12)]), "azzurro", .04, .055)
    for k, c in enumerate(("cacao", "marrone")):
        filo([(x - .62 + .155 * j, -.62 - .09 * k + .035 * (-1) ** (j + k)) for j in range(9)], .034, c, .06 + .02 * k)
    for v in (.34, .18):
        filo([(x - .64, v), (x - .54, v + .03), (x - .44, v)], .012, "bianco", .02)
    scritta("petrolio", "crema", DAFOE, "Di Bolina", "caffè · cornetti · pasticciotti", x=.76, w=1.34)


@insegna("otranto_contlovento")
def f():
    """Abbigliamento: l'ombrello rovesciato dal vento, e il cappotto che ci si aggrappa coi piedi per aria."""
    strada((3.2, 1.9))
    x = -.86
    o = (x - .30, .44)
    for k in range(5):
        a0, a1 = 50 + 30 * k, 50 + 30 * (k + 1)
        pezzo([o] + [(o[0] + .40 * math.cos(math.radians(a)), o[1] + .40 * math.sin(math.radians(a))) for a in (a0, a0 + 8, a0 + 15, a0 + 22, a1)], "carminio" if k % 2 else "giallo", .05, .03, .010)
        filo([o, (o[0] + .43 * math.cos(math.radians(a0)), o[1] + .43 * math.sin(math.radians(a0)))], .009, "nero", .085, True)
    filo([o, (x - .04, .06), (x + .0, .0), (x + .06, .02)], .018, legno("medio"), .10)
    m = lambda p: [(x + .22 + a * math.cos(.62) + b * math.sin(.62), -.28 - a * math.sin(.62) + b * math.cos(.62)) for a, b in p]
    striscia(m([(-.18, .22), (-.24, .36), (-.14, .46)]), .11, "petrolio", .08, .09)
    z = duro(m([(-.18, .30), (.18, .30), (.30, -.44), (-.26, -.44)]), "petrolio", .11, .05, .03)
    striscia(m([(.18, .22), (.34, .08), (.44, .22)]), .11, "petrolio", .08, .06)
    for v in (.10, -.08, -.26):
        disco(*m([(.02, v)])[0], .030, "giallo", .02, z)
    for s in (-1, 1):
        duro(m([(s * .02, .32), (s * .18, .30), (s * .10, .12)]), "acqua", .02, z, .01)
        asse(*m([(s * .12, -.54)])[0], .09, .20, "cacao", .08, .05, .03, -35)
    zt = disco(*m([(0, .44)])[0], .13, "salmone", .10, .08)
    viso(*m([(0, .45)])[0], .045, .030, zt, umore=-1)
    for v, l in ((.30, .30), (.10, .22), (-.46, .36), (-.64, .24)):
        filo([(x + (.60 if v > 0 else -.20), v), (x + (.60 if v > 0 else -.20) - l * .5, v + .03), (x + (.60 if v > 0 else -.20) - l, v)], .012, "bianco", .02)
    scritta("blu", "crema", KNEWAVE, "Controvento", "moda donna · uomo", x=.78, w=1.32)


@insegna("otranto_terlazza_san_pietro")
def f():
    """Ristorante: le chiavi di San Pietro: una apre il paradiso, l'altra è una forchetta e apre l'appetito."""
    strada((3.2, 1.9))
    x = -.90
    oro, ac = metallo("oro", .06, .1, .08), metallo("acciaio", .05, .1, .08)
    def giro(p, g):
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        return [(x + a * c - b * s, -.08 + a * s + b * c) for a, b in p]
    pezzo(giro([(-.035, -.40), (.035, -.40), (.035, .62), (-.035, .62)], 38), oro, .06, .05, .014)
    for b0, l in ((.58, .20), (.42, .15)):
        pezzo(giro([(0, b0 - .045), (l, b0 - .045), (l, b0 + .045), (0, b0 + .045)], 38), oro, .06, .05, .012)
    for k in range(3):
        c = giro([((0, -.13, .13)[k], (-.66, -.48, -.48)[k])], 38)[0]
        anello(*c, .13, .045, oro, .07, .045 + .002 * k)
    pezzo(giro([(-.035, -.70), (.035, -.70), (.030, .36), (-.030, .36)], -38), ac, .06, .11, .014)
    pezzo(raccorda(gi(giro([(-.12, .46), (-.06, .34), (.06, .34), (.12, .46)], -38)), .02), ac, .06, .111, .014)
    for u in (-.10, -.034, .034, .10):
        pezzo(giro([(u - .018, .42), (u + .018, .42), (u + .014, .72), (u - .014, .72)], -38), ac, .05, .112, .010)
    anello(x, .72, .24, .035, oro, .04, .06, .30)
    z = disco(x, -.06, .15, "carminio", .08, .16)
    viso(x, -.04, .055, .034, z, "crema")
    pezzo(stella(0, 0, 5, .09, .035), "verde", .02, .235, x=x, y=.07)
    for k in range(5):
        disco(x - .52 + .26 * k, -.80, .13, "bianco", .08, .02 + .003 * k)
    scritta("azzurro", "crema", YESEVA, ("Terrazza", "San Pietro"), "cucina salentina", cn="bianco")


@insegna("otranto_teodola")
def f():
    """Regali: l'imperatrice Teodora nel mosaico, con l'aureola, le perle e un pacco regalo fra le mani."""
    strada((3.2, 1.9))
    x = -.90
    r = random.Random(8)
    z0 = asse(x, 0, 1.20, 1.74, "petrolio", .05, .012, .03)
    for i in range(8):
        for j in range(12):
            asse(x - .525 + .15 * i, -.79 + .143 * j, .125, .118, ("ocra", "giallo", "ocra", "arancio")[r.randrange(4)], .008, z0 - .001, .01, r.uniform(-4, 4))
    oro = metallo("oro", .06, .1, .08)
    disco(x, .36, .38, oro, .03, z0 + .004)
    duro([(x - .22, .06), (x + .22, .06), (x + .44, -.84), (x - .44, -.84)], "viola", .07, z0 + .006, .05)
    z = molle([(x - .19, .50), (x, .56), (x + .19, .50), (x + .18, .22), (x, .06), (x - .18, .22)], "cipria", .09, z0 + .02)
    viso(x, .34, .080, .050, z, "carminio")
    for s in (-1, 1):
        molle([(x + s * .15, .52), (x + s * .25, .44), (x + s * .24, .20), (x + s * .17, .24)], "cacao", .07, z0 + .03)
        for k in range(4):
            disco(x + s * .25, .30 - .07 * k, .026, pittura("bianco", 0, lucido=1.), .04, .15)
    duro([(x - .24, .50), (x + .24, .50), (x + .28, .72), (x - .28, .72)], oro, .10, z0 + .03, .02)
    for k in range(5):
        disco(x - .20 + .10 * k, .61, .034, ("carminio", "verde")[k % 2], .02, z0 + .125)
        disco(x - .24 + .12 * k, .75, .036, pittura("bianco", 0, lucido=1.), .07, z0 + .04)
    zp = asse(x, -.42, .40, .34, "carminio", .10, .14, .02)
    asse(x, -.42, .07, .35, "giallo", .104, .14, .006)
    asse(x, -.42, .41, .07, "giallo", .1045, .14, .006)
    for s in (-1, 1):
        uovo(x + s * .09, -.20, .10, .050, "giallo", .05, .16, s * 26)
        disco(x + s * .23, -.44, .075, "cipria", .07, .19)
    scritta("viola", "ocra", CINZEL, "Teodola", "idee regalo", cn="giallo", cm="crema", fm=CINZEL)


@insegna("otranto_il_orto_del_re")
def f():
    """Regali: sua maestà il carciofo, con la corona, lo scettro di carota e il mantello di foglie."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, -.66, .17, .36, "verde", .10, .03, .05)
    k = 0
    for j, (n, q, v) in enumerate(((5, .42, -.30), (6, .36, -.12), (5, .28, .06))):
        for i in range(n):
            g = -62 + 124 * i / (n - 1)
            pezzo(goccia(0, 0, .46, .24, 90), ("verde", "salvia", "bosco")[(i + j) % 3], .07, .04 + .02 * j + .002 * i, .022, x=x + q * math.sin(math.radians(g)), y=v + .10 * math.cos(math.radians(g)), gradi=-g * .6)
    z = molle([(x - .25, .10), (x, .24), (x + .25, .10), (x + .24, -.22), (x, -.42), (x - .24, -.22)], "salvia", .09, .13)
    viso(x, -.02, .10, .056, z)
    duro([(x - .28, .36), (x + .28, .36), (x + .36, .74), (x + .16, .56), (x, .80), (x - .16, .56), (x - .36, .74)], metallo("oro", .06, .1, .08), .11, .12, .012)
    for u, c in ((-.16, "carminio"), (0, "viola"), (.16, "carminio")):
        disco(x + u, .45, .040, c, .03, .226)
    asse(x + .54, -.24, .035, .60, metallo("oro"), .05, .13, .015)
    pezzo(goccia(0, 0, .36, .14, 270), "arancio", .09, .12, x=x + .54, y=.20)
    for g in (-24, 0, 24):
        pezzo(goccia(0, 0, .18, .055, 90), "verde", .04, .13, x=x + .54 + .03 * g / 24, y=.40, gradi=-g)
    scritta("bosco", "giallo", YESEVA, ("L'Orto", "del Re"), "idee regalo", x=.76, w=1.34)


@insegna("otranto_erledue")
def f():
    """Abbigliamento: due erre gemelle allo specchio, una col papillon e l'altra col fiocco."""
    strada((3.2, 1.9))
    x = -.90
    for s, c in ((-1, "petrolio"), (1, "carminio")):
        o = x + s * .05
        asse(o + s * .09, -.06, .18, 1.28, c, .12, .04 + .002 * s, .03)
        striscia([(o + s * .10, .49), (o + s * .36, .49), (o + s * .48, .30), (o + s * .36, .08), (o + s * .10, .08)], .18, c, .12, .0405 + .002 * s)
        striscia([(o + s * .24, .04), (o + s * .48, -.66)], .18, c, .12, .041 + .002 * s, True)
        occhi(o + s * .09, .30, .0001, .060, .170, (-s * .014, 0))
        for e in (-1, 1):
            molle([(o + s * .09, -.14), (o + s * .09 + e * .12, -.07), (o + s * .09 + e * .12, -.21)], "giallo" if s < 0 else "rosa", .04, .170) if s < 0 else molle([(o + s * .12, .64), (o + s * .12 + e * .13, .73), (o + s * .12 + e * .13, .57)], "rosa", .06, .10)
    segno([(x - .17, .15), (x - .13, .12), (x - .08, .14)], .018, pittura("crema", 0), .171)
    segno([(x + .08, .14), (x + .13, .12), (x + .17, .15)], .018, pittura("crema", 0), .171)
    asse(x, -.02, .020, 1.60, metallo("acciaio"), .02, .012, .006)
    scritta("crema", "petrolio", BOWLBY, "Erre Due", "moda donna · uomo", cn="petrolio", cm="carminio")


@insegna("otranto_i_vilrani_d_aragona")
def f():
    """Ristorante: il villano col cappello di paglia che lo scudo d'Aragona lo usa per vassoio."""
    strada((3.2, 1.9))
    x = -.90
    molle([(x - .32, .0), (x + .32, .0), (x + .44, -.40), (x + .40, -.80), (x - .40, -.80), (x - .44, -.40)], "marrone", .10, .02)
    z = molle([(x - .24, .46), (x, .52), (x + .24, .46), (x + .25, .16), (x, -.04), (x - .25, .16)], "salmone", .12, .06)
    viso(x, .30, .095, .050, z, giu=.19)
    uovo(x, .21, .055, .050, "rosa", .05, z - .006)
    for k in range(6):
        disco(x - .20 + .08 * k, .04 - .03 * (1 - abs(k - 2.5) / 2.5), .050, "cacao", .07, .11 + .002 * k)
    pa = granuloso((.94, .78, .42), (.80, .60, .26), 24, .010, .95)
    uovo(x, .50, .50, .085, pa, .12, .09)
    molle([(x - .25, .52), (x + .25, .52), (x + .20, .80), (x, .86), (x - .20, .80)], pa, .12, .085)
    asse(x, .57, .50, .06, "carminio", .125, .088, .015)
    filo([(x + .22, .62), (x + .36, .76), (x + .40, .88)], .012, pa, .15)
    for s in (-1, 1):
        striscia([(x + s * .32, -.08), (x + s * .54, -.22), (x + s * .44, -.38)], .13, "crema", .08, .05)
    sc = [(x - .42, -.24), (x + .42, -.24), (x + .42, -.52), (x + .26, -.74), (x, -.86), (x - .26, -.74), (x - .42, -.52)]
    zs = duro(sc, "giallo", .06, .14, .04)
    for u, h in ((-.27, .36), (-.09, .50), (.09, .50), (.27, .36)):
        asse(x + u, -.27 - h / 2, .080, h, "carminio", .008, zs - .001, .006)
    for u, c, q in ((-.24, crosta(), .10), (.0, "carminio", .09), (.22, "giallo", .10)):
        disco(x + u, -.17, q, c, .09, .13)
    scritta("carminio", "giallo", SANCREEK, ("I Villani", "d'Aragona"), "cucina salentina", legno=True)


@insegna("otranto_sungrasses_brands")
def f():
    """Ottica: gli occhiali da sole giganti: in una lente c'è ancora il mare, nell'altra è già il tramonto."""
    strada((3.2, 1.9))
    Y = .36
    for s, c, n in ((-1, "celeste", 0), (1, "arancio", 1)):
        a = [(s * .18, Y + .32), (s * 1.22, Y + .36), (s * 1.18, Y - .14), (s * .84, Y - .40), (s * .44, Y - .36), (s * .22, Y - .08)]
        duro(a, "nero", .10, .03, .10)
        b = [(s * .27, Y + .25), (s * 1.13, Y + .28), (s * 1.09, Y - .11), (s * .80, Y - .32), (s * .48, Y - .29), (s * .30, Y - .05)]
        z = duro(b, c, .008, .129, .07, .002)
        o = s * .70
        duro([(o - s * .36, Y - .04), (o + s * .38, Y - .04), (o + s * .34, Y - .14), (o + s * .10, Y - .28), (o - s * .18, Y - .26), (o - s * .34, Y - .10)], "blu" if s < 0 else "viola", .006, z, .03, .001)
        if s < 0:
            disco(o - .22, Y + .13, .070, "giallo", .008, z, .002)
            pezzo([(o + .04, Y + .18), (o + .04, Y - .02), (o + .22, Y - .02)], "bianco", .012, z + .004, .003)
            pezzo([(o - .10, Y - .04), (o + .24, Y - .04), (o + .16, Y - .11), (o - .04, Y - .11)], "carminio", .014, z + .004, .003)
        else:
            pezzo([(o + .19 * math.cos(math.radians(g)), Y - .035 + .19 * math.sin(math.radians(g))) for g in range(0, 181, 9)], "giallo", .008, z, .002)
            for k in range(3):
                asse(o, Y - .09 - .05 * k, .24 - .06 * k, .018, "giallo", .004, z + .007, .006)
        disco(s * 1.16, Y + .26, .035, metallo("oro"), .03, .12)
    striscia([(-.24, Y + .22), (0, Y + .30), (.24, Y + .22)], .09, "nero", .10, .032)
    scritta("giallo", "nero", PAYTONE, "Sunglasses Brands", "occhiali · lenti", x=0, w=2.60, y=-.56, h=.66, cn="nero", cm="carminio")


@insegna("otranto_la_pignada")
def f():
    """Ristorante: la pignatta delle feste, l'asinello di carta a frange: dentro però ci sono i legumi."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x - .04, .88), (x - .04, .20)], .012, corda_(), .03, True)
    c = ("carminio", "giallo", "verde", "azzurro", "fucsia")
    for u in (-.38, -.24, .14, .28):
        for k in range(4):
            asse(x + u, -.36 - .10 * k, .13, .11, c[(k + 2) % 5], .09, .04 + .004 * k, .01)
    for k in range(5):
        z = asse(x - .05, .16 - .11 * k, .92, .13, c[k], .11 + .003 * k, .05, .02)
        for j in range(8):
            pezzo([(-.05, 0), (.05, 0), (0, -.05)], c[k], .11 + .003 * k, .05, x=x - .45 + .115 * j, y=.10 - .11 * k)
    for k in range(4):
        asse(x + .33 + .045 * k, .24 + .11 * k, .26, .13, c[(k + 3) % 5], .11, .055 + .004 * k, .02, -14)
    asse(x + .56, .46, .22, .20, "crema", .12, .06, .06, -14)
    for u, g in ((.36, 12), (.47, -4)):
        uovo(x + u, .76, .045, .13, "fucsia", .08, .06, g)
    occhi(x + .46, .54, .0001, .050, .19, (.010, 0))
    segno([(x + .52, .42), (x + .58, .40), (x + .64, .42)], .016, pittura("carminio", 0), .181)
    for k in range(3):
        filo([(x - .50, .14), (x - .58, .0 - .04 * k), (x - .56 + .02 * k, -.16)], .016, c[k], .06)
    for u, v, cc in ((-.14, -.58, "ocra"), (.02, -.66, "carminio"), (-.06, -.76, "ocra"), (.08, -.80, "verde"), (-.18, -.80, "marrone")):
        uovo(x + u, v, .045, .032, cc, .05, .02, 30)
    scritta("fucsia", "giallo", CHANGO, "La Pignata", "cucina salentina", cn="crema", x=.78, w=1.32)


@insegna("otranto_moro")
def f():
    """Bar: il chicco moro e ricciolo, col pettine in mano e lo sguardo da attore del cinema muto."""
    strada((3.2, 1.9))
    x = -.90
    ca = pittura("cacao", .02, lucido=1.)
    for s in (-1, 1):
        asse(x + s * .14, -.72, .10, .22, "crema", .08, .04, .03)
        uovo(x + s * .18, -.83, .12, .045, "nero", .10, .045)
    z = uovo(x, -.06, .42, .58, ca, .14, .05)
    for k, (u, v, q) in enumerate(((-.28, .38, .12), (-.14, .48, .14), (.04, .52, .15), (.20, .46, .14), (.32, .34, .11), (.10, .64, .11), (.20, .70, .08))):
        disco(x + u, v, q, "nero", .13, .08 + .003 * k)
        anello(x + u, v, q * .55, .012, "ardesia", .006, .205 + .003 * k)
    for s in (-1, 1):
        segno([(x + s * .15 - .08, .12), (x + s * .15, .15), (x + s * .15 + .08, .12)], .030, pittura("nero", 0), z)
        sagomato([poligono(28, .066)], .006, pittura("bianco", 0), z, .001, x + s * .15, .03)
        sagomato([poligono(20, .034)], .004, pittura("nero", 0), z + .006, .001, x + s * .15 + .012, .03)
    segno([(x - .11, -.20), (x + .02, -.24), (x + .14, -.16)], .030, pittura("crema", 0), z)
    segno([(x - .04, -.32), (x + .03, -.44), (x - .02, -.58)], .026, pittura("nero", 0), z - .004)
    for s in (-1, 1):
        molle([(x, -.40), (x + s * .17, -.31), (x + s * .17, -.49)], "carminio", .05, z - .01)
    striscia([(x + .38, -.06), (x + .58, .06), (x + .54, .28)], .09, ca, .07, .07)
    asse(x + .52, .40, .10, .32, "giallo", .05, .13, .02, 12)
    for k in range(6):
        asse(x + .44 - .010 * k, .30 + .045 * k, .10, .018, "giallo", .045, .131, .005, 12)
    scritta("cacao", "ocra", LIMELIGHT, "Moro", "caffè · aperitivi", cn="crema", legno=True)


costruisci_tutte()
