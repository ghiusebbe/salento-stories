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


@insegna("casarano_nostrano")
def f():
    """Bar: il pomodoro di casa nostra coi baffi, che fa da shaker e si dà le arie."""
    strada((3.2, 1.9))
    x = -.90
    ac = metallo("acciaio", .05, .1, .08)
    for s in (-1, 1):
        striscia([(x + s * .40, -.14), (x + s * .64, .10), (x + s * .36, .54)], .09, "carminio", .07, .06)
        disco(x + s * .33, .56, .07, "crema", .08, .10)
        asse(x + s * .16, -.68, .11, .24, "verde", .08, .03, .03)
        uovo(x + s * .20, -.80, .13, .05, "cacao", .09, .032)
    z = molle([(x - .30, .10), (x, .04), (x + .30, .10), (x + .44, -.20), (x + .26, -.56), (x - .26, -.56), (x - .44, -.20)], "carminio", .14, .04)
    pezzo(stella(0, 0, 5, .24, .08), "verde", .04, z - .02, x=x, y=.06)
    viso(x, -.14, .13, .058, z, "crema", guarda=(0, .016), giu=.28)
    for s in (-1, 1):
        molle([(x, -.26), (x + s * .12, -.23), (x + s * .28, -.28), (x + s * .30, -.20), (x + s * .24, -.33), (x + s * .10, -.33)], "nero", .03, z)
    duro([(x - .18, .44), (x + .18, .44), (x + .13, .22), (x - .13, .22)], ac, .12, .05, .03)
    duro([(x - .18, .46), (x + .18, .46), (x + .12, .70), (x - .12, .70)], ac, .12, .05, .03)
    asse(x, .75, .14, .10, ac, .10, .05, .03)
    for k, (u, v) in enumerate(((-.34, .76), (.34, .78), (-.44, .66), (.46, .68))):
        pezzo(goccia(0, 0, .09, .05, 90), "celeste", .03, .02, x=x + u, y=v)
    scritta("bosco", "giallo", LOBSTER, "Nostrano", "cocktail · aperitivi", cn="crema")


@insegna("casarano_work_poco")
def f():
    """Barbiere: il barbiere che lavora poco: steso lui sulla poltrona, col cartello torno subito."""
    strada((3.2, 1.9))
    x = -.88
    ac = metallo("acciaio", .05, .1, .08)
    asse(x, -.80, .50, .07, ac, .10, .03, .03)
    asse(x, -.66, .12, .26, ac, .08, .03, .02)
    striscia([(x - .54, .28), (x - .26, -.38), (x + .34, -.38), (x + .58, -.60)], .20, "carminio", .10, .03)
    asse(x - .02, -.18, .50, .09, "cacao", .13, .035, .04)
    striscia([(x - .40, .12), (x - .18, -.20), (x + .20, -.22)], .22, "bianco", .09, .08)
    striscia([(x + .16, -.22), (x + .44, -.24), (x + .66, -.48)], .15, "blu", .08, .081)
    duro([(x + .58, -.48), (x + .74, -.40), (x + .82, -.54), (x + .66, -.62)], "nero", .09, .082, .03)
    z = disco(x - .50, .36, .20, "salmone", .11, .08)
    molle([(x - .70, .42), (x - .58, .60), (x - .36, .58), (x - .30, .42), (x - .48, .48)], "nero", .10, .10)
    for s in (-1, 1):
        segno([(x - .50 + s * .08 - .04, .38), (x - .50 + s * .08, .35), (x - .50 + s * .08 + .04, .38)], .018, pittura("nero", 0), z)
    for s in (-1, 1):
        molle([(x - .50, .28), (x - .50 + s * .09, .30), (x - .50 + s * .15, .26), (x - .50 + s * .08, .25)], "nero", .02, z)
    for k, q in enumerate((.10, .14, .18)):
        piatta("z", BOWLBY, x - .16 + .17 * k, .50 + .14 * k, .012, None, q, pittura("blu", 0))
    z2 = asse(x + .24, .14, .50, .24, "crema", .03, .03, .02, -6)
    piatta("torno subito", CAVEAT, x + .24, .14, z2, .44, .10, pittura("carminio", 0), peso=700, gradi=-6)
    scritta("nero", "carminio", OSWALD, "Work Poco", "barba · capelli", x=.80, w=1.26, cn="crema")


@insegna("casarano_con_l_acca")
def f():
    """Estetica: l'acca muta che si fa la maschera coi cetrioli sugli occhi: non dice niente, si rilassa."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        asse(x + s * .32, -.06, .34, 1.40, "viola", .13, .03, .05)
    z = asse(x, -.06, .70, .38, "viola", .13, .0302, .04)
    for s in (-1, 1):
        zz = disco(x + s * .17, .02, .12, "verde", .03, z + .004)
        disco(x + s * .17, .02, .095, "salvia", .006, zz, .001)
        for k in range(6):
            uovo(x + s * .17 + .05 * math.cos(math.radians(60 * k)), .02 + .05 * math.sin(math.radians(60 * k)), .010, .018, "crema", .003, zz + .006, 60 * k - 90, .0005)
    segno([(x - .07, -.15), (x + .07, -.15)], .026, pittura("crema", 0), z)
    molle([(x - .52, .58), (x - .48, .80), (x, .90), (x + .48, .80), (x + .52, .58), (x, .66)], "bianco", .14, .05)
    molle([(x + .30, .70), (x + .62, .78), (x + .60, .54), (x + .42, .56)], "bianco", .12, .06)
    for u, v, q in ((-.58, -.60, .07), (-.66, -.44, .04), (.60, -.56, .08), (.68, -.38, .045), (.56, -.72, .05)):
        disco(x + u, v, q, liscio((.86, .90, .97), .03, 1., 0), .05, .04)
    scritta("lilla", "viola", LIMELIGHT, "Con l'Acca", "bellezza · benessere", cn="viola", cm="viola")


@insegna("casarano_cane_sciolto")
def f():
    """Animali: il bassotto scappato col guinzaglio che sventola e la cuccia ancora attaccata."""
    strada((3.2, 1.2))
    x = -.92
    ma = "ocra"
    asse(x - .10, -.06, .70, .25, ma, .12, .04, .11)
    for u, v, w in ((-.36, -.20, -.52), (-.20, -.24, -.14), (.12, -.24, .00), (.22, -.20, .38)):
        striscia([(x + u, -.08), (x + (u + w) / 2, v - .02), (x + w, -.36)], .07, ma, .07, .05)
    striscia([(x - .42, .0), (x - .56, .12), (x - .54, .28)], .05, ma, .06, .045)
    z = molle([(x + .18, .30), (x + .36, .40), (x + .52, .28), (x + .66, .18), (x + .62, .08), (x + .34, .04), (x + .20, .10)], ma, .13, .06)
    molle([(x + .22, .36), (x + .04, .40), (x - .06, .26), (x + .10, .18), (x + .24, .22)], "marrone", .05, z - .03)
    disco(x + .66, .16, .040, "nero", .11, .09)
    occhi(x + .40, .26, .0001, .046, z, (.014, 0))
    segno([(x + .42, .12), (x + .50, .10), (x + .58, .13)], .016, pittura("nero", 0), z)
    asse(x + .18, .12, .08, .26, "carminio", .15, .05, .02, 20)
    filo([(x + .10, .06), (x - .10, .30), (x - .30, .18), (x - .44, .42), (x - .64, .34)], .018, "carminio", .17)
    for k in range(3):
        asse(x - .58, -.12 - .10 * k, .16, .024, "tortora", .02, .012, .01)
    scritta("bianco", "nero", CHANGO, "Cane Sciolto", "tutto per gli animali", x=.74, w=1.40, y=0, cn="nero", cm="carminio")


@insegna("casarano_bocca_di_leone")
def f():
    """Arredamento: la poltrona leone: i braccioli sono le zampe, la spalliera la criniera, ci si siede in bocca."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(14):
        g = -20 + 220 * k / 13
        uovo(x + .44 * math.cos(math.radians(g)), .30 + .42 * math.sin(math.radians(g)), .20, .12, "mattone" if k % 2 else "marrone", .09, .02 + .001 * k, g)
    z = disco(x, .30, .42, "ocra", .12, .05)
    occhi(x, .42, .16, .060, z, (0, -.010))
    duro([(x - .09, .34), (x + .09, .34), (x, .22)], "cacao", .05, z, .02)
    for s in (-1, 1):
        uovo(x + s * .11, .16, .12, .09, "crema", .05, z - .006)
        for k in range(2):
            disco(x + s * (.10 + .04 * k), .17 - .03 * k, .010, "cacao", .003, z + .046, .0005)
    molle([(x - .40, .00), (x, .08), (x + .40, .00), (x + .42, -.30), (x - .42, -.30)], "bordeaux", .09, .10)
    asse(x, -.36, .84, .24, "carminio", .14, .08, .08)
    for k in range(4):
        pezzo([(-.05, .05), (.05, .05), (0, -.06)], "bianco", .03, .19, x=x - .24 + .16 * k, y=.02)
    for s in (-1, 1):
        asse(x + s * .52, -.32, .24, .56, "ocra", .15, .06, .10)
        for k in (-1, 0, 1):
            uovo(x + s * .52 + .075 * k, -.60, .052, .075, "ocra", .12, .10)
    asse(x, -.58, .84, .20, "marrone", .12, .05, .03)
    for s in (-1, 1):
        asse(x + s * .44, -.76, .09, .16, legno("scuro"), .08, .04, .02)
    scritta("bordeaux", "ocra", CINZEL, ("Bocca", "di Leone"), "mobili · arredo", x=.78, w=1.34, fm=CINZEL)


@insegna("casarano_sirio")
def f():
    """Profumeria: la stella più lucente, tappo di un flacone che profuma tutta la notte."""
    strada((3.2, 1.6))
    x = -.84
    z = disco(x, 0, .68, "notte", .03, .012)
    for u, v, q in ((-.48, .30, .05), (.50, .22, .04), (-.56, -.10, .035), (.54, -.26, .05), (-.36, .54, .035), (-.44, -.40, .045), (.34, .54, .03)):
        pezzo(stella(0, 0, 4, q, q * .3), "giallo", .006, z, .001, x=x + u, y=v)
    oro = metallo("oro", .06, .1, .08)
    pezzo(stella(0, 0, 8, .34, .12), oro, .07, z + .02, .02, x=x, y=.34)
    zs = disco(x, .34, .15, oro, .09, z + .03)
    viso(x, .36, .055, .030, zs, "bordeaux")
    asse(x, .10, .16, .08, oro, .08, z + .01, .02)
    zb = molle([(x - .14, .06), (x + .14, .06), (x + .30, -.14), (x + .26, -.50), (x - .26, -.50), (x - .30, -.14)], liscio((.56, .74, .94), .03, 1., .1), .12, z + .01)
    pezzo(rett(.30, .16, .02), "crema", .006, zb, x=x, y=-.26)
    piatta("n° 1", PLAYBALL, x, -.26, zb + .010, .22, .09, pittura("notte", 0))
    scritta("notte", "giallo", CINZEL, "Sirio", "cosmesi · profumi", y=0, fm=JOSEFINO)


@insegna("casarano_sud_est")
def f():
    """Bar: il trenino littorina delle Sud Est col cornetto al posto del faro: ferma a ogni caffè."""
    strada((3.2, 1.9))
    Y = .34
    z = duro([(-1.40, Y + .36), (1.18, Y + .36), (1.40, Y + .06), (1.40, Y - .32), (-1.40, Y - .32)], "crema", .13, .03, .08)
    duro([(-1.38, Y - .08), (1.38, Y - .08), (1.385, Y - .30), (-1.38, Y - .30)], "mattone", .008, z, .03)
    asse(-.06, Y + .40, 2.30, .06, "ardesia", .11, .04, .02)
    for k in range(5):
        u = -1.16 + .42 * k
        asse(u, Y + .12, .30, .26, "celeste", .010, z, .04)
        if k != 3:
            zt = disco(u, Y + .08, .09, ("salmone", "marrone", crosta(), "salmone", "ocra")[k], .04, z + .004)
            viso(u, Y + .09, .032, .018, zt, "bordeaux")
    duro([(1.00, Y + .26), (1.15, Y + .26), (1.33, Y + .04), (1.00, Y + .04)], "celeste", .010, z, .02)
    figura_("croissant", 1.24, Y - .10, z + .012, .22, pittura("giallo", 0), d=.03)
    for u in (-1.10, -.80, .80, 1.10):
        zr = disco(u, Y - .42, .11, "nero", .09, .05)
        disco(u, Y - .42, .05, metallo("acciaio", .1), .012, zr)
    asse(0, Y - .55, 2.94, .035, metallo("acciaio", .1), .05, .03, .01)
    scritta("mattone", "crema", ALFA, "Sud Est", "colazioni · aperitivi", x=0, w=2.60, y=-.58, h=.64)


@insegna("casarano_salotto_22")
def f():
    """Estetica: le due paperelle in salotto col ventaglio: al ventidue si chiacchiera mentre lo smalto asciuga."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, -.10, 1.24, .60, "fucsia", .09, .02, .14)
    for k in range(4):
        disco(x - .42 + .28 * k, .04, .026, metallo("oro", .1, .1, .08), .02, .105)
    for s in (-1, 1):
        u = x + s * .28
        zc = molle([(u - s * .26, .04), (u - s * .06, -.10), (u + s * .20, .00), (u + s * .24, -.26), (u + s * .10, -.42), (u - s * .18, -.42), (u - s * .28, -.20)], "giallo", .11, .11)
        zt = disco(u - s * .06, .18, .16, "giallo", .12, .115)
        duro([(u - s * .18, .20), (u - s * .36, .16), (u - s * .34, .10), (u - s * .17, .08)], "arancio", .06, .15, .015)
        occhi(u - s * .09, .23, .0001, .044, zt, (-s * .012, 0))
        asse(u - s * .04, .36, .22, .10, "bianco", .12, .12, .04, s * 10)
        striscia([(u + s * .06, -.16), (u - s * .02, -.28), (u - s * .14, -.26)], .07, "ocra", .03, zc)
        for k in range(3):
            disco(u - s * .17 + .022 * (k - 1), -.24 + .03 * (k == 1), .018, "carminio", .02, zc + .026)
    asse(x, -.48, 1.30, .22, "viola", .15, .08, .08)
    for s in (-1, 1):
        asse(x + s * .60, -.30, .18, .46, "viola", .16, .09, .08)
        asse(x + s * .54, -.66, .07, .16, metallo("oro", .1, .1, .08), .07, .04, .02)
    for k, g in enumerate((60, 90, 120)):
        filo([(x + .10 * math.cos(math.radians(g)), .46 + .10 * math.sin(math.radians(g))), (x + .28 * math.cos(math.radians(g)), .46 + .28 * math.sin(math.radians(g)))], .012, "fucsia", .02, True)
    scritta("nero", "fucsia", LIMELIGHT, "Salotto 22", "bellezza · benessere", cn="crema", cm="rosa", fm=JOSEFINO)


@insegna("casarano_bio_e_bionde")
def f():
    """Parrucchiere: la pannocchia di granturco, bionda naturale dalla punta alle radici."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(9):
        u = -.20 + .05 * k
        striscia([(x + u * .5, .50), (x + u * 1.2, .76), (x + u * 2.2 + .04 * (-1) ** k, .84), (x + u * 2.9, .58)], .05, ("giallo", "ocra", "panna")[k % 3], .05, .03 + .002 * k)
    molle([(x - .24, .46), (x, .66), (x + .24, .46), (x + .27, -.10), (x + .16, -.60), (x - .16, -.60), (x - .27, -.10)], "ocra", .09, .03)
    for j in range(10):
        v = .46 - .105 * j
        w = .25 * (1 - abs((j - 3.5) / 8.5) ** 2.2)
        n = 5
        for i in range(n):
            zk = asse(x + (i - 2) * w * .42, v, w * .41, .098, "giallo" if (i + j) % 4 else "panna", .055, .10 + .0002 * (i + j), .035)
    occhi(x, .20, .11, .062, .166, (0, 0))
    for s in (-1, 1):
        for k in range(3):
            filo([(x + s * .11 + (k - 1) * .035, .26), (x + s * .11 + (k - 1) * .06, .31)], .008, "nero", .172, True)
    segno([(x - .09, .02), (x, -.03), (x + .09, .02)], .032, pittura("carminio", 0), .166)
    for s in (-1, 1):
        molle([(x + s * .02, -.84), (x + s * .24, -.60), (x + s * .44, -.10), (x + s * .46, .18), (x + s * .24, -.10), (x + s * .10, -.44)], "verde" if s > 0 else "bosco", .09, .11)
    scritta("giallo", "bosco", OLEO, ("Bio", "e Bionde"), "taglio · piega", cn="bosco", c2="marrone", cm="bosco")


@insegna("casarano_terre_di_tabacco")
def f():
    """Enoteca: la foglia di tabacco grande come una vela, coi campi dentro e la bottiglia per trullo."""
    strada((3.2, 1.9))
    x = -.90
    z = molle([(x - .06, -.80), (x - .42, -.44), (x - .56, .04), (x - .36, .54), (x + .04, .86), (x + .38, .50), (x + .54, .02), (x + .38, -.46), (x + .06, -.80)], "verde", .08, .02)
    segno([(x, -.82), (x + .02, .0), (x + .04, .76)], .034, pittura("bosco", 0), z)
    for s in (-1, 1):
        for k in range(5):
            v = -.56 + .24 * k
            segno([(x + .01, v), (x + s * .20, v + .12), (x + s * (.40 - .05 * abs(k - 2)), v + .17)], .020, pittura("bosco", 0), z + .001)
    vt = liscio((.34, .05, .09), .05, 1., 0)
    zb = molle([(x - .07, .48), (x + .07, .48), (x + .08, .22), (x + .22, .04), (x + .22, -.56), (x - .22, -.56), (x - .22, .04), (x - .08, .22)], vt, .11, z)
    asse(x, .50, .17, .14, metallo("oro", .1, .1, .08), .12, z, .02)
    ze = asse(x, -.22, .38, .44, "crema", .010, zb, .02)
    asse(x, -.36, .36, .12, "mattone", .004, ze, .01)
    duro([(x - .11, -.30), (x + .11, -.30), (x, -.06)], "grigio", .006, ze + .004, .01)
    asse(x, -.33, .20, .08, "bianco", .008, ze + .004, .01)
    disco(x + .12, -.08, .030, "giallo", .004, ze)
    scritta("cacao", "ocra", BERK, ("Terre", "di Tabacco"), "vini del Salento", legno=True)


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


@insegna("casarano_iwesh")
def f():
    """Lavanderia: la lavatrice-telefono: l'oblò è il tasto, e le bolle sono le applicazioni."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, 0, .92, 1.76, "nero", .09, .012, .16)
    z = asse(x, .02, .80, 1.52, "celeste", .010, .104, .08)
    asse(x, .82, .20, .030, "grigio", .008, .104, .012)
    ico = ("carminio", "giallo", "verde", "viola", "arancio", "bianco")
    for i in range(3):
        for j in range(2):
            zi = asse(x - .25 + .25 * i, .62 - .24 * j, .18, .18, ico[i + 3 * j], .020, z, .045)
            if (i + j) % 2:
                disco(x - .25 + .25 * i, .62 - .24 * j, .05, "crema", .004, zi, .001)
            else:
                pezzo([(-.05, .04), (-.02, .06), (.02, .06), (.05, .04), (.04, .01), (.03, .02), (.03, -.05), (-.03, -.05), (-.03, .02), (-.04, .01)], "crema", .004, zi, .001, x=x - .25 + .25 * i, y=.62 - .24 * j)
    anello(x, -.28, .36, .07, metallo("acciaio", .05, .1, .08), .05, z)
    zo = disco(x, -.28, .295, liscio((.16, .46, .66), .03, 1., .05), .016, z)
    striscia([(x - .27, -.24), (x - .14, -.18), (x, -.25), (x + .14, -.19), (x + .27, -.26)], .05, "bianco", .016, zo)
    viso(x, -.34, .09, .050, zo, "crema")
    for u, v, q in ((-.56, .30, .09), (-.62, .12, .05), (.56, -.50, .08), (.62, -.30, .05), (.58, .60, .06)):
        disco(x + u, v, q, liscio((.86, .94, .98), .03, 1., 0), .06, .03)
    scritta("azzurro", "bianco", AUDIO, "iWesh", "lavanderia · stireria", x=.78, w=1.32, cn="bianco", cm="crema")


@insegna("casarano_nabucco")
def f():
    """Alimentari: il re di Babilonia con la barba di caciocavalli e i giardini pensili di peperoncini."""
    strada((3.2, 1.9))
    x = -.90
    for u, l in ((-.52, .26), (-.44, .40), (.44, .40), (.52, .26)):
        filo([(x + u, .70), (x + u, .70 - l)], .010, "verde", .03, True)
        for k in range(int(l / .09)):
            pezzo(goccia(0, 0, .13, .055, 270), "carminio", .035, .034, x=x + u + .035 * (-1) ** k, y=.60 - .09 * k, gradi=20 * (-1) ** k)
    duro([(x - .30, .36), (x + .30, .36), (x + .24, .86), (x - .24, .86)], metallo("oro", .1, .1, .08), .13, .04, .04)
    for k in range(5):
        disco(x - .20 + .10 * k, .46, .035, ("carminio", "azzurro")[k % 2], .03, .160)
    for s in (-1, 1):
        disco(x + s * .34, .10, .13, "nero", .09, .03)
        disco(x + s * .36, -.08, .11, "nero", .09, .031)
    z = molle([(x - .30, .36), (x + .30, .36), (x + .30, .06), (x + .18, -.14), (x - .18, -.14), (x - .30, .06)], "salmone", .12, .05)
    viso(x, .22, .12, .052, z, umore=0, giu=.22)
    pezzo([(x - .05, .18), (x + .05, .18), (x + .07, .04), (x - .07, .04)], "salmone", .05, z - .01)
    k = 0
    for j, n in enumerate((4, 3, 2)):
        for i in range(n):
            u, v = x + (i - (n - 1) / 2) * .175, -.20 - .20 * j
            pezzo(goccia(0, 0, .30, .20, 270), "giallo" if (i + j) % 2 else "ocra", .11, .05 + .002 * k, x=u, y=v - .03)
            filo([(u - .05, v + .05), (u + .05, v + .05)], .012, corda_(), .15 + .002 * k, True)
            k += 1
    scritta("blu", "ocra", CINZEL, "Nabucco", "prodotti tipici", cn="giallo", cm="crema", fm=CINZEL)


@insegna("casarano_vanitosa")
def f():
    """Parrucchiere: la spazzola che si specchia nello specchietto: le setole sono la sua pettinatura."""
    strada((3.2, 1.9))
    x = -1.00
    asse(x, -.56, .15, .58, "fucsia", .10, .04, .07)
    for k in range(9):
        g = 0 + 180 * k / 8
        striscia([(x + .26 * math.cos(math.radians(g)), .28 + .32 * math.sin(math.radians(g))), (x + .42 * math.cos(math.radians(g)), .28 + .54 * math.sin(math.radians(g)))], .05, "nero", .05, .03, True)
        disco(x + .42 * math.cos(math.radians(g)), .28 + .54 * math.sin(math.radians(g)), .036, "giallo", .05, .04)
    z = uovo(x, .16, .30, .46, "fucsia", .13, .05)
    zz = uovo(x, .16, .24, .38, "cipria", .010, z - .002)
    occhi(x, .24, .10, .054, zz, (.020, .004))
    for s in (-1, 1):
        for k in range(3):
            filo([(x + s * .10 + (k - 1) * .035, .29), (x + s * .10 + (k - 1) * .06, .35)], .008, "nero", zz + .006, True)
    pezzo(cuore(0, 0, .065), "carminio", .016, zz, x=x, y=.03)
    u = x + .60
    oro = metallo("oro", .06, .1, .08)
    striscia([(x + .06, -.34), (x + .34, -.36), (u - .02, -.30)], .07, "fucsia", .06, .06)
    asse(u, -.38, .07, .38, oro, .07, .07, .03)
    anello(u, .02, .24, .045, oro, .06, .05)
    zs = disco(u, .02, .20, liscio((.80, .90, .95), .02, 1., 0), .012, .07)
    uovo(u, .00, .09, .14, "fucsia", .004, zs)
    for s in (-1, 1):
        disco(u + s * .034, .03, .014, "bianco", .003, zs + .005, .0005)
    scritta("petrolio", "rosa", DAFOE, "Vanitosa", "taglio · piega", x=.82, w=1.24, cn="crema", cm="rosa")


@insegna("casarano_scartoffia")
def f():
    """Copisteria: la montagna di scartoffie, e sotto si vedono solo gli occhi e la penna dell'impiegato."""
    strada((3.2, 1.9))
    x = -.85
    r = random.Random(4)
    for k in range(17):
        v = -.78 + .088 * k
        w = 1.10 - .038 * k
        asse(x + r.uniform(-.06, .06), v, w, .070, ("bianco", "panna", "crema", "celeste", "giallo")[(k * 3) % 5], .10 + .002 * (k % 5), .03 + .002 * (k % 3), .008, r.uniform(-4, 4))
    duro([(x - .22, .76), (x + .06, .84), (x + .12, .66), (x - .16, .58)], "bianco", .02, .10, .01)
    zz = asse(x, -.10, .66, .32, "nero", .010, .150, .10)
    occhi(x, -.08, .15, .085, zz, (0, .014))
    filo([(x + .18, -.16), (x + .52, .34)], .030, "blu", .19, True)
    pezzo([(0, 0), (.05, .09), (-.03, .11)], metallo("oro"), .03, .19, x=x + .15, y=-.24, gradi=-20)
    for u, v, g in ((-.52, .54, 24), (.50, .60, -30), (.58, -.02, 14), (-.56, .16, -18)):
        asse(x + u, v, .18, .24, "bianco", .010, .020, .008, g)
        for j in range(3):
            asse(x + u, v + .05 * (j - 1), .11, .010, "grigio", .002, .032, .003, g)
    scritta("bordeaux", "crema", ALFA, "Scartoffia", "stampe · fotocopie", x=.78, w=1.34)


@insegna("casarano_fumo_lento")
def f():
    """Tabacchi: la lumaca che fuma la pipa: il guscio è la nuvola arrotolata, la fretta non c'è."""
    strada((3.2, 1.9))
    x = -.90
    striscia([(x - .62, -.66), (x - .10, -.62), (x + .30, -.58), (x + .42, -.20), (x + .42, .10)], .24, "ocra", .11, .03)
    asse(x - .06, -.73, 1.16, .14, "ocra", .11, .031, .07)
    z = disco(x + .42, .14, .19, "ocra", .13, .04)
    for s in (-1, 1):
        filo([(x + .42 + s * .06, .28), (x + .42 + s * .14, .52)], .018, "ocra", .07)
        sagomato([poligono(24, .060)], .05, pittura("bianco", 0), .06, .015, x + .42 + s * .15, .56)
        disco(x + .43 + s * .15, .56, .030, "nero", .006, .111, .001)
    segno([(x + .32, .10), (x + .40, .05), (x + .50, .08)], .020, pittura("cacao", 0), z)
    zg = disco(x - .16, -.18, .44, "grigio", .13, .05)
    p = [(x - .16 + (.36 - .00036 * g) * math.cos(math.radians(g)), -.18 + (.36 - .00036 * g) * math.sin(math.radians(g))) for g in range(0, 901, 20)]
    striscia(p, .040, "bianco", .014, zg, True)
    filo([(x + .50, .06), (x + .62, -.02), (x + .64, -.08)], .020, "nero", .19)
    asse(x + .66, -.10, .13, .17, legno("scuro"), .10, .12, .03)
    for k, (u, v, q) in enumerate(((.66, .12, .05), (.70, .30, .07), (.64, .78, .09))):
        disco(x + u, v, q, "bianco", .05, .02)
    scritta("viola", "ocra", OLEO, ("Fumo", "Lento"), "tabacchi · giochi · ricariche", x=.80, w=1.28)


@insegna("casarano_teiera")
def f():
    """Bar: la teiera inglese in bombetta che versa il caffè leccese, e fa finta di niente."""
    strada((3.2, 1.9))
    x = -.84
    po = pittura("bianco", 0, lucido=1.)
    anello(x - .44, -.10, .25, .075, po, .08, .05, 1.1)
    striscia([(x + .28, -.28), (x + .50, -.06), (x + .66, .14)], .14, po, .10, .04)
    duro([(x + .58, .18), (x + .74, .10), (x + .78, .16), (x + .62, .26)], po, .11, .045, .015)
    z = molle([(x - .24, .26), (x + .24, .26), (x + .44, -.10), (x + .34, -.44), (x - .34, -.44), (x - .44, -.10)], po, .14, .05)
    asse(x, -.50, .46, .08, po, .12, .05, .03)
    for u, v in ((-.28, -.30), (.28, -.32), (.0, -.38)):
        for k in range(5):
            disco(x + u + .035 * math.cos(math.radians(72 * k)), v + .035 * math.sin(math.radians(72 * k)), .024, "blu", .003, z - .006, .0005)
    viso(x, .04, .12, .054, z, umore=0, giu=.24)
    anello(x + .12, .04, .085, .014, metallo("oro", .08, .1, .08), .014, z + .01)
    for s in (-1, 1):
        molle([(x, -.10), (x + s * .10, -.06), (x + s * .20, -.10), (x + s * .10, -.13)], "blu", .012, z)
    uovo(x, .30, .32, .045, "nero", .13, .06)
    molle([(x - .20, .32), (x + .20, .32), (x + .20, .52), (x, .64), (x - .20, .52)], "nero", .13, .055)
    asse(x, .37, .40, .05, "carminio", .136, .056, .01)
    filo([(x + .74, .14), (x + .82, -.10), (x + .82, -.46)], .022, "cacao", .08)
    tazza(x + .80, -.62, .15, "blu", .05)
    uovo(x + .80, -.75, .24, .035, "blu", .08, .04)
    scritta("blu", "crema", YESEVA, "Teiera", "caffè leccese · rustici", x=.84, w=1.20)


@insegna("casarano_pizza_stretta")
def f():
    """Pizzeria: la pizza col corsetto: i lacci tirano, la mozzarella protesta."""
    strada((3.2, 1.9))
    x = -.90
    cr = crosta()
    a = curva([(x - .34, .66), (x, .82), (x + .34, .66), (x + .44, .40), (x + .22, .00), (x + .44, -.42), (x + .34, -.70), (x, -.84), (x - .34, -.70), (x - .44, -.42), (x - .22, .00), (x - .44, .40)])
    z = pezzo(a, cr, .10, .02)
    zz = pezzo(largo_(a, -.075), "carminio", .012, z - .003)
    for u, v, q in ((-.20, .56, .09), (.18, .60, .08), (-.16, -.56, .10), (.20, -.52, .08), (.04, -.70, .06)):
        disco(x + u, v, q, "crema", .014, zz)
    for u, v, g in ((.0, .68, 20), (-.26, -.38, 60), (.26, -.66, -20)):
        uovo(x + u, v, .06, .03, "verde", .012, zz + .012, g)
    occhi(x, .44, .11, .060, zz + .002, (0, -.010))
    uovo(x, .29, .05, .034, "bordeaux", .006, zz + .002)
    co = molle([(x - .36, .22), (x, .14), (x + .36, .22), (x + .27, .00), (x + .36, -.28), (x, -.22), (x - .36, -.28), (x - .27, .00)], "viola", .05, zz - .01)
    for k in range(4):
        v = .11 - .085 * k
        filo([(x - .07, v), (x + .07, v - .075)], .010, "giallo", co, True)
        filo([(x + .07, v), (x - .07, v - .075)], .010, "giallo", co + .006, True)
        for s in (-1, 1):
            disco(x + s * .075, v, .016, metallo("oro"), .012, co)
    for s in (-1, 1):
        filo([(x + s * .07, -.22), (x + s * .46, -.10), (x + s * .62, -.14)], .012, "giallo", .16)
    scritta("bordeaux", "giallo", BANGERS, ("Pizza", "Stretta"), "pizze · calzoni", w=1.30, x=.76)


@insegna("casarano_stoccafisso")
def f():
    """Tessuti: lo stoccafisso appeso ad asciugare fra le stoffe: a pois pure lui, per non sfigurare."""
    strada((3.2, 1.9))
    asse(0, .78, 2.90, .07, legno("medio"), .08, .03, .02)
    for k, (u, w, c, c2) in enumerate(((-1.16, .46, "carminio", "crema"), (-.60, .44, "giallo", "bordeaux"), (.62, .44, "verde", "giallo"), (1.16, .46, "azzurro", "bianco"))):
        l = .78 + .06 * (k % 2)
        z = pezzo([(u - w / 2, .84), (u + w / 2, .84)] + [(u + w / 2 - w * j / 8, .84 - l + .03 * math.sin(j * 1.6)) for j in range(9)], c, .05, .08, .014)
        for j in range(5):
            if k % 2:
                asse(u - w / 2 + w * (j + .5) / 5, .84 - l / 2 + .02, .03, l - .16, c2, .004, z, .004)
            else:
                asse(u, .70 - .13 * j, w - .03, .034, c2, .004, z, .004)
    filo([(0, .80), (0, .66)], .014, corda_(), .06, True)
    z = molle([(-.07, .68), (.07, .68), (.17, .44), (.20, .10), (.06, -.10), (-.06, -.10), (-.20, .10), (-.17, .44)], "sabbia", .11, .05)
    for u, v in ((-.07, .50), (.07, .42), (-.09, .34), (.06, .28), (.0, .58)):
        disco(u, v, .026, "carminio", .004, z, .001)
    viso(0, .14, .08, .044, z, umore=0)
    for s in (-1, 1):
        pezzo([(s * .17, .36), (s * .32, .24), (s * .18, .18)], "tortora", .05, .06)
    scritta("bosco", "crema", LOBSTER, "Stoccafisso", "stoffe · tende · corredi", x=0, w=2.50, y=-.54, h=.70)


@insegna("casarano_da_ughetto")
def f():
    """Pasticceria: Ughetto, il pasticciotto più piccolo di casa, in braccio alla torta della mamma."""
    strada((3.2, 1.9))
    x = -.90
    uovo(x, -.76, .62, .07, pittura("bianco", 0, lucido=1.), .12, .02)
    z = asse(x, -.34, .96, .76, "rosa", .13, .03, .10)
    for k in range(8):
        asse(x - .42 + .12 * k, -.06 - .05 * (k % 2), .118, .22 + .10 * (k % 2), "bianco", .05, z - .03, .055)
    viso(x - .18, -.36, .09, .046, z, "bordeaux", guarda=(.014, .006))
    for k in range(3):
        disco(x - .32 + .32 * k, .10, .07, "carminio", .10, .05)
    for s in (-1, 1):
        striscia([(x + s * .44, -.34), (x + s * .62, -.24), (x + s * .40, -.06)] if s < 0 else [(x + .44, -.50), (x + .40, -.66), (x + .08, -.62)], .08, "rosa", .07, .17)
    cr = crosta()
    zu = uovo(x + .24, -.34, .25, .19, cr, .09, z + .004)
    for k in range(14):
        disco(x + .24 + .24 * math.cos(math.radians(25.7 * k)), -.34 + .18 * math.sin(math.radians(25.7 * k)), .030, cr, .07, z + .004)
    viso(x + .24, -.32, .07, .036, zu, "bordeaux")
    molle([(x + .04, -.18), (x + .24, -.12), (x + .44, -.18), (x + .36, -.04), (x + .24, .02), (x + .12, -.04)], "azzurro", .08, z + .03)
    disco(x + .24, .03, .030, "giallo", .06, z + .04)
    for u, c in ((-.24, "giallo"), (.0, "azzurro")):
        asse(x + u, .38, .05, .34, c, .05, .05, .02)
        LUCI.append(pannello(goccia(0, 0, .12, .07, 90), acceso((1., .66, .2), 1.), .024, .07, x=x + u, y=.62, smusso=.010))
    scritta("carminio", "crema", LECKERLI, "Da Ughetto", "pasticciotti · dolci salentini")


@insegna("casarano_nocciole_fiele")
def f():
    """Pasticceria: la nocciola dolce e la goccia di fiele sulla stessa altalena: indovina chi pesa di più."""
    strada((3.2, 1.9))
    x = -.90
    duro([(x - .16, -.80), (x + .16, -.80), (x, -.24)], legno("scuro"), .12, .03, .02)
    asse(x, -.20, 1.34, .09, legno("medio"), .10, .05, .03, 12)
    disco(x, -.20, .05, metallo("ottone"), .05, .14)
    a = x - .44
    z = molle([(a - .22, .10), (a, .22), (a + .22, .10), (a + .20, -.14), (a, -.24), (a - .20, -.14)], granuloso((.62, .36, .18), (.48, .26, .12), 20, .003, .4), .13, .06)
    molle([(a - .24, .10), (a, .0), (a + .24, .10), (a + .16, .28), (a, .34), (a - .16, .28)], "sabbia", .14, .058)
    viso(a, -.04, .08, .044, z, "crema")
    b = x + .44
    z = molle([(b, .62), (b + .10, .40), (b + .24, .16), (b + .16, -.04), (b, -.10), (b - .16, -.04), (b - .24, .16), (b - .10, .40)], liscio((.42, .62, .12), .04, 1., .1), .13, .06)
    viso(b, .20, .08, .044, z, "bosco", umore=-1)
    for s in (-1, 1):
        segno([(b + s * .03, .27), (b + s * .13, .31)], .020, pittura("bosco", 0), z)
    for u, v in ((-.60, .50), (-.44, .62), (-.28, .50)):
        pezzo(cuore(0, 0, .05), "carminio", .03, .02, x=x + u, y=v)
    scritta("cacao", "ocra", YESEVA, ("Nocciole", "& Fiele"), "torte · pasta di mandorla", legno=True, x=.76, w=1.36)


@insegna("casarano_bellissimario")
def f():
    """Estetica: Mario, bellissimo: la statua greca coi bigodini nella barba e la crema sul naso."""
    strada((3.2, 1.9))
    x = -.90
    ma = pittura("bianco", 0, lucido=.9)
    duro([(x - .46, -.84), (x + .46, -.84), (x + .40, -.52), (x + .14, -.40), (x - .14, -.40), (x - .40, -.52)], ma, .12, .02, .05)
    asse(x, -.38, .28, .30, ma, .10, .03, .05)
    z = molle([(x - .28, .46), (x + .28, .46), (x + .29, .16), (x + .20, -.14), (x - .20, -.14), (x - .29, .16)], ma, .13, .05)
    for k in range(9):
        g = 22.5 * k
        disco(x + .27 * math.cos(math.radians(g)), .48 + .24 * math.sin(math.radians(g)), .105, "crema", .11, .04 + .002 * k)
    disco(x, .54, .20, "crema", .12, .05)
    for k in range(5):
        asse(x - .20 + .10 * k, -.16 - .07 * (2 - abs(k - 2)), .088, .17, ("fucsia", "celeste")[k % 2], .13, .07, .035)
    for s in (-1, 1):
        segno([(x + s * .12 - .05, .26), (x + s * .12, .23), (x + s * .12 + .05, .26)], .018, pittura("grigio", 0), z)
        segno([(x + s * .12 - .06, .34), (x + s * .12, .37), (x + s * .12 + .06, .34)], .016, pittura("grigio", 0), z)
    duro([(x - .035, .30), (x + .035, .30), (x + .055, .10), (x - .055, .10)], ma, .05, z, .02)
    disco(x, .12, .050, "rosa", .04, z + .03)
    segno([(x - .07, .00), (x, -.03), (x + .07, .00)], .022, pittura("carminio", 0), z)
    scritta("nero", "rosa", PARISIENNE, "BellissiMario", "bellezza · benessere", cn="crema", cm="rosa", fm=JOSEFINO)


@insegna("casarano_buongusdaio")
def f():
    """Ristorante: la lingua di Menelik che lecca i baffi: la bocca sola, gigante, col tovagliolo."""
    strada((3.2, 1.9))
    x = -.90
    z = molle([(x - .58, .16), (x - .30, .40), (x, .30), (x + .30, .40), (x + .58, .16), (x + .36, -.24), (x, -.36), (x - .36, -.24)], "carminio", .13, .04)
    zi = molle([(x - .44, .14), (x, .16), (x + .44, .14), (x + .26, -.12), (x, -.20), (x - .26, -.12)], "nero", .008, z)
    for k in range(6):
        asse(x - .30 + .12 * k, .10, .112, .12, "bianco", .03, zi, .03)
    striscia([(x + .10, -.10), (x + .34, -.04), (x + .46, .22), (x + .36, .40)], .17, "rosa", .07, z + .01)
    disco(x + .36, .41, .085, "rosa", .07, z + .0105)
    for s in (-1, 1):
        molle([(x, .46), (x + s * .18, .58), (x + s * .46, .50), (x + s * .62, .66), (x + s * .48, .76), (x + s * .18, .70)], "cacao", .09, .05)
    duro([(x - .36, -.40), (x + .36, -.40), (x + .20, -.66), (x, -.86), (x - .20, -.66)], "bianco", .06, .02, .03)
    for k in range(4):
        asse(x, -.45 - .09 * k, .52 - .13 * k, .030, "azzurro", .004, .0825, .006)
    scritta("notte", "ocra", SHRIK, "Buongustaio", "cucina salentina", x=.78, w=1.36)


@insegna("casarano_biuti_e_sole")
def f():
    """Estetica: il sole in poltrona con la cremina sul naso e le fette di cetriolo, che si abbronza da solo."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(14):
        g = 360 * k / 14
        pezzo([(0, .085), (.22 if k % 2 else .15, 0), (0, -.085)], "arancio" if k % 2 else "giallo", .06, .02, x=x + .46 * math.cos(math.radians(g)), y=.16 + .46 * math.sin(math.radians(g)), gradi=g)
    z = disco(x, .16, .45, "giallo", .13, .04)
    molle([(x - .46, .28), (x - .30, .60), (x, .70), (x + .30, .60), (x + .46, .28), (x, .42)], "bianco", .06, z - .03)
    for s in (-1, 1):
        zz = disco(x + s * .17, .20, .115, "verde", .03, z)
        disco(x + s * .17, .20, .092, "salvia", .004, zz, .001)
        for k in range(5):
            disco(x + s * .17 + .045 * math.cos(math.radians(72 * k)), .20 + .045 * math.sin(math.radians(72 * k)), .010, "crema", .003, zz + .004, .0005)
        disco(x + s * .30, .02, .055, "arancio", .004, z, .001)
    segno([(x - .13, -.03), (x, -.10), (x + .13, -.03)], .032, pittura("carminio", 0), z)
    disco(x, .08, .055, "bianco", .03, z)
    asse(x, -.50, 1.20, .15, "azzurro", .12, .05, .06)
    for k in range(5):
        asse(x - .48 + .24 * k, -.50, .11, .15, "bianco", .008, .166, .01)
    for s in (-1, 1):
        asse(x + s * .40, -.70, .06, .32, legno("chiaro"), .08, .04, .02, s * 18)
    scritta("arancio", "crema", FREDOKA, ("Biuti", "e Sole"), "bellezza · benessere", cn="crema", c2="bordeaux", cm="crema")


@insegna("casarano_gnamme")
def f():
    """Pasticceria: la torta morsa tre volte: gnam, gnam e gnamme, e il piatto è già preoccupato."""
    strada((3.2, 1.9))
    x = -.90
    uovo(x, -.62, .64, .09, pittura("bianco", 0, lucido=1.), .12, .02)
    viso(x, -.62, .10, .034, .145, umore=-1, giu=.05)
    for y0, y1, c in ((-.52, -.24, "cacao"), (-.24, -.16, "crema"), (-.16, .12, "cacao"), (.12, .20, "crema"), (.20, .48, "cacao")):
        a = []
        for j in range(13):
            v = y0 + (y1 - y0) * j / 12
            u = .30 + .14 * abs(math.sin((v + .52) * math.pi / .34))
            a.append((x + u, v))
        pezzo([(x - .54, y1), (x - .54, y0)] + a, c, .12 + .006 * (c == "crema"), .04, .018)
    molle([(x - .60, .46), (x - .56, .62), (x - .10, .66), (x + .34, .60), (x + .34, .46), (x + .20, .34), (x + .08, .46), (x - .10, .30), (x - .26, .44), (x - .42, .26)], "rosa", .14, .05)
    disco(x - .14, .73, .09, "carminio", .10, .06)
    for u, v, q in ((.56, .46, .034), (.62, .26, .024), (.54, -.04, .028), (.66, .06, .020), (.58, -.30, .030)):
        disco(x + u, v, q, "cacao", .04, .02)
    piatta("gnam", LILITA, x - .22, .04, .180, .34, .11, pittura("crema", 0), gradi=8)
    scritta("fucsia", "crema", LILITA, "Gnamme", "torte · pasta di mandorla")


@insegna("casarano_le_fornaie_belle")
def f():
    """Panificio: le tre fornaie sono tre pucce col fazzoletto e le guance infarinate."""
    strada((3.2, 1.9))
    cr = crosta()
    for k, (x, y, q, c) in enumerate(((-1.00, .30, .36, "carminio"), (1.00, .30, .36, "verde"), (0, .40, .42, "azzurro"))):
        pezzo([(x + .78 * q, y + .40 * q), (x + 1.24 * q, y + .74 * q), (x + 1.20 * q, y + .36 * q)], c, .05, .03)
        pezzo([(x + .78 * q, y + .40 * q), (x + 1.20 * q, y + .20 * q), (x + 1.02 * q, y + .02 * q)], c, .05, .032)
        z = disco(x, y, q, cr, .14, .04)
        fa = [(x + q * 1.04 * math.cos(math.radians(g)), y + q * 1.04 * math.sin(math.radians(g))) for g in range(12, 169, 6)]
        zf = pezzo(fa + [(x - q * .5, y + q * .44), (x, y + q * .56), (x + q * .5, y + q * .44)], c, .15, .045)
        for i in range(5):
            g = 40 + 25 * i
            disco(x + q * .82 * math.cos(math.radians(g)), y + q * .82 * math.sin(math.radians(g)), .030, "crema", .003, zf, .001)
        viso(x, y + q * .10, q * .30, q * .15, z, "carminio")
        for s in (-1, 1):
            disco(x + s * q * .58, y - q * .22, q * .14, "bianco", .004, z - .002, .001)
    scritta("mattone", "crema", LOBSTER, "Le Fornaie Belle", "puccia · pizzi · friselle", x=0, w=2.50, y=-.53, h=.74, legno=True)


@insegna("casarano_pretino")
def f():
    """Panificio: il filoncino in abito nero col collarino: benedice i clienti con una spiga."""
    strada((3.2, 1.55))
    x = -.90
    cr = crosta()
    duro([(x - .30, -.06), (x + .30, -.06), (x + .42, -.72), (x - .42, -.72)], "nero", .11, .03, .06)
    for k in range(4):
        disco(x, -.22 - .13 * k, .024, "carminio", .02, .142)
    z = asse(x, .22, .46, .62, cr, .13, .04, .21)
    asse(x, -.06, .40, .11, "nero", .14, .045, .04)
    asse(x, -.06, .12, .10, "bianco", .15, .046, .01)
    viso(x, .22, .10, .050, z)
    uovo(x, .50, .44, .05, "nero", .14, .05)
    molle([(x - .18, .52), (x + .18, .52), (x + .14, .70), (x - .14, .70)], "nero", .12, .05)
    for s in (-1, 1):
        striscia([(x + s * .30, -.14), (x + s * .50, -.28), (x + s * .46, -.02) if s > 0 else (x - .24, -.36)], .11, "nero", .08, .06)
    disco(x + .46, .03, .06, cr, .07, .08)
    filo([(x + .46, .0), (x + .54, .34)], .012, "ocra", .12)
    for k in range(4):
        for s in (-1, 1):
            uovo(x + .525 + s * .035 + .012 * k, .26 + .07 * k, .022, .044, "giallo", .04, .11, -s * 26)
    scritta("bordeaux", "crema", CINZEL, "Pretino", "pane · friselle · pizzi", y=0)


@insegna("casarano_lulu")
def f():
    """Abbigliamento: la volpina di Pomerania col fiocco, la borsetta e l'aria di chi ha visto Parigi."""
    strada((3.2, 1.9))
    x = -.90
    pe = granuloso((.96, .80, .56), (.84, .62, .36), 14, .014, .9)
    for k in range(12):
        g = 30 * k
        disco(x + .32 * math.cos(math.radians(g)), -.34 + .28 * math.sin(math.radians(g)), .15, pe, .09, .02 + .001 * k)
    for s in (-1, 1):
        asse(x + s * .18, -.74, .12, .20, pe, .10, .04, .05)
        pezzo([(x + s * .10, .52), (x + s * .34, .46), (x + s * .30, .78)], pe, .09, .04)
    for k in range(14):
        g = 360 * k / 14
        disco(x + .31 * math.cos(math.radians(g)), .26 + .30 * math.sin(math.radians(g)), .12, pe, .10, .05 + .001 * k)
    z = disco(x, .24, .30, pe, .14, .06)
    uovo(x, .14, .14, .10, "crema", .05, z - .01)
    occhi(x, .28, .12, .054, z, (0, 0))
    disco(x, .18, .038, "nero", .04, z + .03)
    segno([(x - .05, .09), (x, .07), (x + .05, .09)], .016, pittura("bordeaux", 0), z + .042)
    for s in (-1, 1):
        duro([(x + s * .01, .58), (x + s * .20, .70), (x + s * .20, .46)], "fucsia", .07, .15, .03)
    disco(x, .58, .050, "fucsia", .09, .15)
    asse(x, -.10, .44, .07, "fucsia", .06, .15, .03)
    pezzo(cuore(0, 0, .055), metallo("oro", .08, .1, .08), .03, .20, x=x, y=-.17)
    zb = duro([(x + .30, -.40), (x + .62, -.40), (x + .66, -.66), (x + .26, -.66)], "nero", .09, .13, .03)
    filo([(x + .36, -.40), (x + .46, -.18), (x + .56, -.40)], .014, metallo("oro"), .17)
    asse(x + .46, -.48, .08, .04, metallo("oro"), .02, zb, .01)
    scritta("cacao", "rosa", PARISIENNE, "Lulù", "moda · accessori", cn="rosa", cm="crema")


@insegna("casarano_le_ombre")
def f():
    """Illuminazione: la lampada accesa, e sul muro l'ombra non è la sua: è un gatto."""
    strada((3.2, 1.9))
    x = -.90
    LUCI.append(pannello(poligono(60, .70), acceso((1., .84, .50), .55), .006, .012, x=x + .02, y=.10, smusso=.002))
    om = pittura("nero", 0)
    molle([(x + .14, -.60), (x + .10, -.20), (x + .20, .04), (x + .34, .06), (x + .50, -.10), (x + .58, -.60)], om, .006, .020, .002)
    disco(x + .24, .16, .18, om, .006, .020, .002)
    for s in (-1, 1):
        pezzo([(x + .24 + s * .04, .30), (x + .24 + s * .16, .22), (x + .24 + s * .15, .44)], om, .006, .020, .002)
    striscia([(x + .54, -.54), (x + .70, -.40), (x + .62, -.16)], .06, om, .006, .020)
    for s in (-1, 1):
        uovo(x + .24 + s * .07, .18, .034, .024, "giallo", .003, .060, 0, .0005)
    a = x - .26
    uovo(a, -.70, .28, .07, "carminio", .12, .05)
    filo([(a, -.66), (a - .16, -.30), (a - .02, .10)], .026, metallo("ottone", .08, .1, .08), .09)
    disco(a - .15, -.30, .045, metallo("ottone"), .06, .07)
    z = duro([(a - .12, .44), (a + .06, .52), (a + .38, .20), (a - .16, -.06)], "carminio", .13, .07, .04)
    LUCI.append(pannello(ovale(.28, .07, 40), acceso((1., .90, .62), 1.2), .03, .17, x=a + .10, y=.07, gradi=25, smusso=.008))
    scritta("nero", "giallo", LIMELIGHT, "Le Ombre", "lampadari · lampade", cn="giallo", cm="crema", fm=JOSEFINO)


@insegna("casarano_officina_gomitoli")
def f():
    """Intimo: i gomitoli in officina: uno sul crick, uno che stringe i dadi coi ferri da calza."""
    strada((3.2, 1.9))
    x = -.90
    def gom(u, v, q, c, c2, z0):
        z = disco(u, v, q, c, .14, z0)
        for k in range(6):
            a = -50 + 20 * k
            p = [(u + q * .90 * math.cos(math.radians(a + 20)) * t, v + q * .30 * (k - 2.5) * .55 + q * .16 * math.cos(t * 1.5)) for t in (-.94 + .05 * abs(k - 2.5), -.4, .4, .94 - .05 * abs(k - 2.5))]
            filo(p, .011, c2, z - .006)
        return z
    asse(x - .24, -.78, .74, .08, "giallo", .12, .03, .03)
    for s in (-1, 1):
        asse(x - .24, -.60, .44, .06, "giallo", .09, .04 + .01 * s, .02, s * 38)
    asse(x - .24, -.44, .50, .07, "giallo", .13, .035, .03)
    z = gom(x - .24, -.06, .36, "carminio", "rosa", .04)
    viso(x - .24, -.02, .12, .060, z + .006, "crema")
    z = gom(x + .40, .46, .28, "azzurro", "celeste", .04)
    viso(x + .40, .50, .09, .046, z + .006, "crema", guarda=(-.012, -.012))
    molle([(x + .14, .62), (x + .40, .68), (x + .68, .60), (x + .58, .78), (x + .24, .80)], "blu", .13, .07)
    asse(x + .16, .63, .26, .05, "blu", .13, .075, .02, 6)
    for s in (0, 1):
        filo([(x + .58 - .20 * s, .32), (x + .36 + .26 * s, -.30)], .018, legno("chiaro"), .19 + .01 * s, True)
        disco(x + .36 + .26 * s, -.32, .034, "giallo", .05, .17)
    filo([(x - .02, -.36), (x + .30, -.64), (x + .62, -.60), (x + .56, -.76)], .016, "carminio", .03)
    scritta("petrolio", "crema", PAYTONE, ("Officina", "Gomitoli"), "intimo · pigiami · casa", x=.80, w=1.28)


@insegna("casarano_melicalt")
def f():
    """Cartoleria: la mela sul quaderno col segnalibro che è il suo verme: studioso, di nome Calt."""
    strada((3.2, 1.05))
    x = -.94
    z = asse(x, .0, 1.06, .92, "azzurro", .07, .012, .03)
    asse(x + .02, .0, .94, .84, "bianco", .010, z, .01)
    for k in range(6):
        asse(x + .02, -.32 + .13 * k, .92, .007, "celeste", .002, z + .012, .002)
    for k in range(5):
        anello(x - .50, -.34 + .17 * k, .045, .014, metallo("acciaio"), .03, z + .004)
    zm = molle([(x, .20), (x + .20, .26), (x + .32, .06), (x + .20, -.28), (x, -.24), (x - .20, -.28), (x - .32, .06), (x - .20, .26)], "carminio", .10, z + .014)
    viso(x - .06, .04, .09, .046, zm, "crema")
    filo([(x, .20), (x + .03, .36)], .016, "cacao", z + .07)
    uovo(x + .13, .34, .10, .045, "verde", .05, z + .05, 20)
    striscia([(x + .22, -.02), (x + .36, .06), (x + .44, .22)], .085, "verde", .07, zm - .03)
    zv = disco(x + .44, .25, .075, "verde", .08, zm - .028)
    occhi(x + .44, .27, .028, .022, zv)
    duro([(x + .34, .32), (x + .54, .32), (x + .44, .40)], "nero", .03, zv - .02, .005)
    scritta("verde", "crema", FREDOKA, "Melicalt", "cartoleria · scuola", y=0, x=.74, w=1.36)


@insegna("casarano_mio_nipote")
def f():
    """Abbigliamento: il pacco della zia: il maglione fatto a mano con due colli, casomai al nipote servisse."""
    strada((3.2, 1.9))
    x = -.85
    la = granuloso((.20, .44, .26), (.12, .32, .18), 30, .006, .95)
    for s in (-1, 1):
        striscia([(x + s * .36, .30), (x + s * .55, -.06), (x + s * .57, -.50)], .20, la, .09, .03)
        asse(x + s * .57, -.56, .21, .12, "carminio", .11, .025, .04)
    z = duro([(x - .46, .40), (x + .46, .40), (x + .42, -.66), (x - .42, -.66)], la, .11, .035, .06)
    asse(x, -.68, .88, .12, "carminio", .12, .032, .04)
    for s in (-1, 1):
        asse(x + s * .22, .50, .30, .22, "carminio", .12, .04, .05)
    disco(x - .22, .68, .15, "salmone", .10, .03)
    viso(x - .22, .70, .055, .032, .136)
    molle([(x - .38, .72), (x - .22, .78), (x - .06, .72), (x - .12, .86), (x - .32, .86)], "marrone", .10, .05)
    piatta("?", ALFA, x + .22, .70, .012, None, .20, pittura("carminio", 0))
    for k in range(7):
        pezzo([(-.05, -.04), (.05, -.04), (0, .05)], "crema", .005, z - .002, .001, x=x - .33 + .11 * k, y=.18)
        pezzo([(-.05, .04), (.05, .04), (0, -.05)], "giallo", .005, z - .002, .001, x=x - .33 + .11 * k, y=-.44)
    zc = z - .002
    asse(x - .03, -.14, .16, .15, "marrone", .005, zc, .02)
    for u in (-.09, .03):
        asse(x + u, -.25, .03, .12, "marrone", .005, zc + .0004, .005)
    asse(x + .08, .0, .035, .20, "marrone", .005, zc + .0008, .005)
    asse(x + .12, .08, .13, .05, "marrone", .005, zc + .0012, .01)
    for s in (-1, 1):
        filo([(x + .08, .10), (x + .08 + s * .06, .15)], .007, "marrone", zc, True)
    scritta("bosco", "crema", CAVEAT, "Mio Nipote", "moda · accessori", cn="crema")


@insegna("casarano_donna_kebab")
def f():
    """Kebab: la matrona romana col vestito che è lo spiedo: gira su se stessa e perde qualche fettina."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, -.82, .70, .06, metallo("acciaio", .1), .12, .03, .03)
    asse(x, -.74, .07, .16, metallo("acciaio", .1), .08, .04, .02)
    w = (.20, .25, .31, .36, .39, .40, .38, .34)
    for k in range(8):
        v = .12 - .105 * k
        asse(x + .012 * (-1) ** k, v, w[k] * 2, .118, ("marrone", "mattone", "ocra")[k % 3], .13 + .006 * (k % 2), .03 + .003 * (k % 3), .05)
    for s in (-1, 1):
        striscia([(x + s * .20, .12), (x + s * .46, .02), (x + s * .36, -.24)], .085, "salmone", .07, .14)
    z = molle([(x - .18, .56), (x + .18, .56), (x + .19, .34), (x, .18), (x - .19, .34)], "salmone", .12, .06)
    for k in range(7):
        disco(x + .22 * math.cos(math.radians(30 * k)), .58 + .18 * math.sin(math.radians(30 * k)), .095, "nero", .10, .045 + .002 * k)
    disco(x, .80, .09, "nero", .09, .05)
    viso(x, .42, .075, .038, z, "carminio")
    for k in range(5):
        uovo(x - .16 + .08 * k, .58 + .02 * (2 - abs(k - 2)), .050, .022, "verde", .03, .155, 40 - 20 * k)
    for s in (-1, 1):
        disco(x + s * .20, .30, .030, metallo("oro"), .05, .10)
    for u, v, g in ((.56, -.40, 30), (.62, -.60, -14), (-.58, -.52, 50)):
        uovo(x + u, v, .09, .035, "mattone", .04, .02, g)
    scritta("azzurro", "giallo", CHANGO, ("Donna", "Kebab"), "kebab · piadine · patatine", cn="crema")


@insegna("casarano_manca_gel")
def f():
    """Gelateria: il cono vuoto col post-it: manca il gel, e la pallina scappa in monopattino."""
    strada((3.2, 1.85))
    x = -1.16
    ci = granuloso((.92, .70, .38), (.78, .54, .24), 20, .004, .6)
    z = duro([(x - .26, .26), (x + .26, .26), (x, -.78)], ci, .11, .03, .04)
    for s in (-1, 1):
        for k in range(3):
            filo([(x - s * (.20 - .05 * k), .20 - .26 * k), (x + s * (.10 - .04 * k), -.06 - .24 * k)], .007, "marrone", z - .002, True)
    asse(x, .28, .60, .10, ci, .13, .032, .04)
    zp = asse(x + .06, .52, .36, .28, "giallo", .016, .05, .01, 8)
    piatta("torna", CAVEAT, x + .05, .57, zp, .26, .09, pittura("nero", 0), peso=700, gradi=8)
    piatta("alle 5", CAVEAT, x + .07, .47, zp, .26, .09, pittura("nero", 0), peso=700, gradi=8)
    u = x + .78
    for v, w in ((-.10, .18), (.06, .14), (-.26, .12)):
        asse(u - .50, v, w, .024, "tortora", .02, .012, .01)
    zz = disco(u, -.14, .25, "rosa", .13, .06)
    for k in range(6):
        disco(u - .22 + .088 * k, -.34 + .02 * (k % 2), .065, "rosa", .11, .065)
    viso(u + .04, -.08, .085, .050, zz, "bordeaux", guarda=(.014, 0))
    disco(u, .14, .06, "carminio", .09, .08)
    asse(u - .02, -.52, .62, .06, "azzurro", .09, .05, .03)
    filo([(u + .28, -.52), (u + .36, .04), (u + .26, .06)], .022, metallo("acciaio", .1), .08, True)
    striscia([(u + .18, -.16), (u + .30, .02)], .05, "rosa", .05, .15, True)
    for s in (-1, 1):
        zr = disco(u - .02 + s * .28, -.62, .10, "nero", .09, .06)
        disco(u - .02 + s * .28, -.62, .045, "bianco", .010, zr)
    scritta("menta", "crema", PAYTONE, ("Manca", "Gel"), "gelati · spumoni", x=.84, w=1.20, cn="cacao", c2="carminio", cm="cacao")


@insegna("casarano_stile_ottone")
def f():
    """Gioielleria: il maestro Ottone è un trombone lucidato che porta l'anello di fidanzamento al bavero."""
    strada((3.2, 1.9))
    x = -.90
    ot = metallo("ottone", .05, .08, .05)
    filo([(x - .30, -.70), (x - .30, .46), (x - .22, .60), (x - .10, .60), (x - .02, .46), (x - .02, -.44)], .032, ot, .06)
    filo([(x - .20, -.66), (x - .20, .36)], .018, ot, .05, True)
    molle([(x - .06, .10), (x + .02, .10), (x + .06, -.16), (x + .24, -.50), (x + .30, -.58), (x - .34, -.58), (x - .28, -.50), (x - .10, -.16)], ot, .13, .055)
    uovo(x - .02, -.58, .36, .07, ot, .14, .06)
    uovo(x - .02, -.585, .28, .040, "cacao", .006, .202)
    occhi(x - .02, -.28, .064, .046, .19, (.006, .004))
    for s in (-1, 1):
        duro([(x - .02 + s * .02, -.06), (x - .02 + s * .17, .02), (x - .02 + s * .17, -.14)], "carminio", .05, .17, .02)
    a = x + .48
    anello(a, .22, .21, .045, metallo("oro", .05, .08, .05), .05, .05)
    di = liscio((.80, .93, .98), .02, 1., .15)
    duro([(a - .17, .56), (a - .09, .68), (a + .09, .68), (a + .17, .56), (a, .38)], di, .10, .05, .01, .02)
    for s in (-1, 1):
        filo([(a + s * .15, .56), (a, .40)], .006, "bianco", .152, True)
    for u, v, q in ((-.26, .78, .05), (.24, .80, .06), (.26, .44, .04)):
        pezzo(stella(0, 0, 4, q, q * .28), "bianco", .02, .02, x=a + u, y=v)
    scritta("notte", "ocra", LIMELIGHT, ("Stile", "Ottone"), "oro · argento", x=.80, w=1.28, fm=JOSEFINO)


@insegna("casarano_stile_intimo")
def f():
    """Abbigliamento: il comò di camera: dal cassetto la sottoveste fa l'occhiolino dietro la chiave."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("scuro")
    asse(x, .16, 1.24, .08, le, .16, .02, .02)
    asse(x, -.34, 1.14, .92, le, .12, .02, .03)
    for s in (-1, 1):
        asse(x + s * .46, -.84, .11, .09, le, .10, .03, .03)
    for k, v in enumerate((-.06, -.36, -.66)):
        asse(x, v, 1.02, .25, legno("medio"), .03 + (.05 if k == 0 else 0), .135, .02)
        for s in (-1, 1):
            disco(x + s * .30, v, .036, metallo("ottone"), .04, .17 + (.05 if k == 0 else 0))
    se = pittura("rosa", 0, lucido=.9)
    z = duro([(x - .26, .56), (x - .12, .46), (x, .54), (x + .12, .46), (x + .26, .56), (x + .30, .02), (x - .30, .02)], se, .06, .17, .04)
    for s in (-1, 1):
        filo([(x + s * .24, .54), (x + s * .18, .84)], .012, se, .19)
    asse(x, .88, .46, .03, legno("chiaro"), .04, .17, .01)
    for k in range(8):
        disco(x - .26 + .075 * k, .05, .040, "bianco", .07, .17)
    occhi(x - .10, .32, .0001, .050, z)
    segno([(x + .05, .33), (x + .10, .30), (x + .15, .33)], .018, pittura("bordeaux", 0), z)
    pezzo(cuore(0, 0, .05), "carminio", .014, z, x=x, y=.20)
    scritta("rosa", "bordeaux", PLAYBALL, ("Stile", "Intimo"), "moda donna · uomo", cn="bordeaux", c2="carminio", cm="bordeaux")


@insegna("casarano_mezza_emme")
def f():
    """Lavanderia: la emme tagliata a metà dal ferro da stiro: l'altra metà è ancora in lavatrice."""
    strada((3.2, 1.9))
    x = -.94
    st = pittura("bianco", .0, lucido=.1)
    z = duro([(x - .56, -.70), (x - .30, -.70), (x - .30, .22), (x - .04, -.20), (x + .0, -.20), (x + .0, .28), (x - .24, .70), (x - .56, .70)], st, .07, .02, .02)
    for k in range(6):
        asse(x - .43, -.54 + .22 * k, .22, .022, "azzurro", .003, z, .004)
    for k in range(5):
        asse(x + .03, -.10 + .10 * k, .018, .055, "carminio", .02, .03, .005)
    fe = metallo("acciaio", .05, .1, .08)
    zf = molle([(x + .10, -.50), (x + .62, -.50), (x + .64, -.26), (x + .50, -.10), (x + .28, -.16), (x + .12, -.32)], "carminio", .13, .05)
    duro([(x + .02, -.50), (x + .66, -.50), (x + .66, -.60), (x + .00, -.60)], fe, .15, .045, .02)
    filo([(x + .28, -.14), (x + .30, .10), (x + .56, .10), (x + .58, -.12)], .045, "nero", .10)
    viso(x + .38, -.30, .09, .044, zf, "crema")
    for k, (u, v, q) in enumerate(((.20, .38, .08), (.34, .52, .11), (.52, .44, .08), (.48, .70, .07))):
        disco(x + u, v, q, "bianco", .05, .02 + .002 * k)
    scritta("azzurro", "crema", ALFA, "Mezza Emme", "lavanderia · stireria", x=.80, w=1.28)


@insegna("casarano_coiffeor")
def f():
    """Parrucchiere: la torre di capelli alla Maria Antonietta, col veliero in cima e le forbici per timone."""
    strada((3.2, 1.9))
    x = -.90
    pa = pittura("cipria", .0, lucido=.4)
    for k, (v, w) in enumerate(((.00, .56), (.16, .58), (.32, .52), (.46, .42))):
        asse(x, v, w, .20, pa, .12, .03 + .003 * k, .10)
    for s in (-1, 1):
        for k in range(3):
            zz = disco(x + s * (.34 - .01 * k), -.06 - .17 * k, .095, pa, .11, .035 + .002 * k)
            anello(x + s * (.34 - .01 * k), -.06 - .17 * k, .055, .016, "rosa", .006, zz)
    z = molle([(x - .22, -.04), (x + .22, -.04), (x + .22, -.28), (x, -.50), (x - .22, -.28)], "salmone", .13, .06)
    for s in (-1, 1):
        segno([(x + s * .09 - .04, -.18), (x + s * .09, -.21), (x + s * .09 + .04, -.18)], .016, pittura("nero", 0), z)
        disco(x + s * .14, -.28, .035, "rosa", .003, z, .001)
    sagomato([poligono(12, .012)], .004, pittura("nero", 0), z, .001, x + .10, -.34)
    pezzo(cuore(0, 0, .040), "carminio", .012, z, x=x, y=-.35)
    duro([(x - .34, -.86), (x + .34, -.86), (x + .22, -.58), (x + .08, -.50), (x - .08, -.50), (x - .22, -.58)], "viola", .09, .03, .04)
    asse(x, -.53, .24, .05, "nero", .11, .04, .02)
    duro([(x - .28, .62), (x + .28, .62), (x + .18, .50), (x - .18, .50)], legno("medio"), .10, .08, .02)
    asse(x, .74, .022, .26, legno("scuro"), .04, .09, .006)
    duro([(x + .02, .84), (x + .22, .66), (x + .02, .66)], "bianco", .03, .10, .01)
    duro([(x - .02, .82), (x - .18, .66), (x - .02, .66)], "carminio", .03, .10, .01)
    for s in (-1, 1):
        asse(x + .42, .48, .030, .40, metallo("acciaio", .05, .1, .08), .03, .06 + .01 * s, .01, s * 16)
        anello(x + .42 + s * .07, .26, .060, .018, "fucsia", .03, .06)
    scritta("viola", "rosa", PARISIENNE, "Coiffeur", "taglio · piega", cn="rosa", cm="crema", fm=JOSEFINO)


@insegna("casarano_timido")
def f():
    """Abbigliamento: il cappotto che si nasconde dietro la tenda del camerino: si vedono occhi e scarpe."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, .78, 1.30, .05, metallo("ottone", .1, .1, .08), .07, .05, .02)
    asse(x + .18, .06, .56, 1.16, "ardesia", .07, .015, .10)
    z = molle([(x - .02, .44), (x + .18, .54), (x + .38, .44), (x + .36, .14), (x + .18, .06), (x, .14)], "ardesia", .11, .04)
    duro([(x + .02, .06), (x + .18, .14), (x + .34, .06), (x + .30, -.06), (x + .18, .02), (x + .06, -.06)], "grigio", .10, .05, .02)
    occhi(x + .18, .32, .09, .060, z, (.014, -.014))
    for s in (-1, 1):
        disco(x + .18 + s * .14, .20, .034, "rosa", .003, z, .001)
    for k in range(6):
        u = x - .58 + .105 * k
        asse(u, .0, .112, 1.44 - .02 * (k % 2), "carminio" if k % 2 else "bordeaux", .09 + .008 * (k % 2), .07, .03)
        anello(u, .76, .045, .012, metallo("ottone"), .03, .08)
    for k in range(4):
        uovo(x + .02, .14 - .065 * k, .055, .028, "salmone", .05, .15)
    for s in (0, 1):
        uovo(x + .12 + .24 * s, -.66, .12, .065, "nero", .10, .06, -10 + 20 * s)
        asse(x + .10 + .24 * s, -.54, .11, .16, "blu", .07, .04, .02)
    scritta("grigio", "crema", CAVEAT, "timido", "moda donna · uomo", cn="nero", cm="bordeaux", h=.80)


@insegna("casarano_orlando_furioso")
def f():
    """Abbigliamento: il paladino Orlando furioso perché l'armatura si è ristretta in lavatrice."""
    strada((3.2, 1.9))
    x = -.90
    ac = metallo("acciaio", .08, .1, .1)
    for s in (-1, 1):
        striscia([(x + s * .26, .14), (x + s * .58, .22), (x + s * .52, .56)], .12, "salmone", .09, .04)
        disco(x + s * .51, .60, .095, "salmone", .10, .05)
        disco(x + s * .28, .14, .13, ac, .12, .06)
        asse(x + s * .15, -.62, .20, .32, "verde", .09, .03, .05)
        asse(x + s * .17, -.80, .26, .11, ac, .11, .04, .05)
    molle([(x - .30, .0), (x + .30, .0), (x + .32, -.40), (x, -.52), (x - .32, -.40)], "salmone", .11, .035)
    z = duro([(x - .26, .18), (x + .26, .18), (x + .22, -.18), (x - .22, -.18)], ac, .13, .05, .05)
    pezzo([(-.07, .08), (.07, .08), (.06, -.04), (0, -.10), (-.06, -.04)], "carminio", .012, z, x=x, y=.0)
    disco(x, -.30, .022, "mattone", .004, .146, .001)
    zt = molle([(x - .19, .54), (x + .19, .54), (x + .20, .32), (x, .18), (x - .20, .32)], "rosso", .12, .07)
    occhi(x, .40, .080, .044, zt, (0, 0))
    for s in (-1, 1):
        segno([(x + s * .02, .44), (x + s * .15, .50)], .030, pittura("nero", 0), zt + .012)
    asse(x, .27, .18, .060, "bianco", .010, zt, .02)
    for k in range(3):
        asse(x - .045 + .045 * k, .27, .008, .058, "nero", .003, zt + .010, .002)
    molle([(x - .21, .50), (x + .21, .50), (x + .18, .72), (x, .80), (x - .18, .72)], ac, .14, .065)
    for k in range(3):
        striscia([(x, .78), (x + .12 + .08 * k, .86 - .03 * k), (x + .24 + .07 * k, .78 - .08 * k)], .06, "carminio", .05, .05 + .004 * k)
    scritta("bosco", "giallo", KNEWAVE, ("Orlando", "Furioso"), "abiti · maglie · jeans", x=.80, w=1.28)


@insegna("casarano_salento_da_bere")
def f():
    """Pub: il tacco d'Italia è un boccale: i due mari ai lati, la schiuma sopra e gli ulivi a galla."""
    strada((3.2, 1.9))
    x = -.86
    for s, c in ((-1, "azzurro"), (1, "petrolio")):
        for k in range(3):
            v = -.20 - .20 * k
            filo([(x + s * (.44 + .02 * k), v), (x + s * (.50 + .02 * k), v + .04), (x + s * (.56 + .02 * k), v), (x + s * (.61 + .02 * k), v + .04)], .016, c, .03)
    be = liscio((.98, .66, .12), .05, 1., .1)
    a = [(x - .40, .36), (x + .28, .36), (x + .34, .10), (x + .42, -.20), (x + .34, -.54), (x + .22, -.84), (x + .08, -.74), (x - .02, -.44), (x - .18, -.20), (x - .36, .00)]
    duro(a, liscio((.84, .92, .94), .03, 1., 0), .10, .03, .05)
    z = pezzo(largo_(raccorda(gi(a), .05), -.045), be, .05, .10)
    anello(x - .46, .16, .17, .050, liscio((.84, .92, .94), .03, 1., 0), .07, .04, 1.1)
    viso(x + .06, .08, .11, .056, z, "marrone")
    for u, v, q in ((.10, -.28, .022), (.20, -.44, .018), (.24, -.20, .016), (.02, -.24, .014), (.20, -.62, .016)):
        disco(x + u, v, q, "crema", .008, z)
    for k, (u, v, q) in enumerate(((-.34, .42, .13), (-.14, .48, .15), (.08, .46, .15), (.26, .42, .12))):
        disco(x + u, v, q, "bianco", .13, .05 + .003 * k)
    for u, v in ((-.20, .62), (.16, .60)):
        asse(x + u, v + .02, .045, .16, legno("medio"), .05, .06, .015)
        for k, (a_, b_, q) in enumerate(((-.07, .12, .08), (.07, .12, .08), (0, .19, .085))):
            disco(x + u + a_, v + b_, q * .95, "salvia" if k % 2 else "oliva", .07, .05 + .003 * k)
    scritta("notte", "ocra", SANCREEK, ("Salento", "da Bere"), "birre alla spina · musica", legno=True, x=.80, w=1.28)


@insegna("casarano_ghiotta_pinsa")
def f():
    """Rosticceria: la pinsa ovale che mangia un pezzo di se stessa: le è venuta troppo buona."""
    strada((3.2, 1.9))
    x = -.90
    cr = crosta()
    z = uovo(x - .04, .02, .60, .44, cr, .11, .03, 18)
    zz = uovo(x - .04, .02, .51, .355, "crema", .014, z - .004, 18)
    for u, v, q in ((-.36, .0, .085), (.02, .30, .075), (.30, .30, .065), (-.30, -.22, .07), (.28, -.10, .05)):
        disco(x + u, v, q, "carminio", .016, zz)
    for u, v, g in ((-.18, .22, 30), (.20, .18, -30), (-.44, -.16, 60), (.36, .10, 10)):
        uovo(x + u, v, .075, .032, "verde", .014, zz, g)
    occhi(x - .06, .12, .11, .066, zz, (.016, -.018))
    molle([(x - .20, -.04), (x - .02, -.07), (x + .18, -.02), (x + .12, -.22), (x - .04, -.27), (x - .18, -.18)], "bordeaux", .008, zz)
    for k in range(4):
        asse(x - .115 + .068 * k, -.072, .058, .045, "bianco", .010, zz + .008, .012)
    fe = duro([(x + .06, -.12), (x + .40, -.30), (x + .28, -.52)], cr, .08, zz + .02, .03)
    duro([(x + .10, -.16), (x + .34, -.30), (x + .26, -.44)], "crema", .006, fe, .02)
    disco(x + .25, -.32, .040, "carminio", .008, fe + .006)
    striscia([(x + .50, -.14), (x + .60, -.44), (x + .38, -.46)], .085, cr, .07, zz + .01)
    for u, v in ((.10, -.50), (.0, -.62), (.20, -.66)):
        disco(x + u, v, .022, cr, .03, .02)
    scritta("mattone", "crema", SANSITA, ("Ghiotta", "Pinsa"), "pizze · rustici · panzerotti", x=.78, w=1.32)


costruisci_tutte()
