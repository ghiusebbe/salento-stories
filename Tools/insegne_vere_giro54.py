"""Le insegne di Otranto, terza parte (cinquantaquattresimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py, insegne_sagome.py e insegne_rapide.py (pezzi in una riga sola). Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403
from insegne_rapide import *  # noqa: E402,F403


@insegna("otranto_del_molo")
def f():
    """Bar: la bitta del molo col berretto da capitano, e legata con la cima c'è la tazzina, che non scappi."""
    strada((3.2, 1.7))
    x = -.94
    pi = granuloso((.80, .76, .68), (.64, .60, .52), 14, .008, .95)
    asse(x + .06, -.66, 1.12, .24, pi, .12, .02, .03)
    fe = pittura("carminio", .03, lucido=.8)
    z = duro([(x - .24, -.54), (x + .24, -.54), (x + .17, -.30), (x + .17, .10), (x - .17, .10), (x - .17, -.30)], fe, .13, .05, .05)
    uovo(x, .18, .32, .17, fe, .14, .06)
    viso(x, .17, .12, .060, .205)
    uovo(x, .36, .28, .055, "nero", .14, .07)
    molle([(x - .30, .42), (x + .30, .42), (x + .26, .62), (x, .68), (x - .26, .62)], "bianco", .13, .065)
    disco(x, .50, .050, metallo("oro"), .03, .19)
    for k in range(3):
        striscia([(x - .20, -.18 - .075 * k), (x, -.22 - .075 * k), (x + .20, -.18 - .075 * k)], .070, corda_(), .05, z - .02)
    filo([(x + .18, -.28), (x + .34, -.36), (x + .46, -.24)], .024, corda_(), .14)
    tazza(x + .50, -.20, .15, "bianco", .10, manico=1)
    scritta("blu", "crema", SHRIK, "Del Molo", "caffè · cornetti · pasticciotti", x=.84, w=1.20, cn="crema")


@insegna("otranto_la_polpelia")
def f():
    """Rosticceria: il polpo che fa tutto da solo: otto braccia, otto fritture, e nessun aiutante da pagare."""
    strada((3.2, 1.9))
    x = -.90
    po = pittura("fucsia", 0, lucido=1.)
    pu = ((-.56, .30), (-.56, -.14), (-.42, -.56), (-.15, -.72), (.15, -.72), (.42, -.56), (.56, -.14), (.56, .30))
    for k, (u, v) in enumerate(pu):
        striscia([(x + u * .20, .06), (x + u * .70, -.06 + v * .35), (x + u, v)], .11, po, .08, .03 + .003 * k)
    z = molle([(x - .28, .08), (x - .32, .46), (x - .18, .76), (x + .18, .76), (x + .32, .46), (x + .28, .08), (x, -.10)], po, .15, .06)
    viso(x, .30, .13, .066, z)
    for s in (-1, 1):
        disco(x + s * .22, .18, .046, "rosa", .004, z - .002, .001)
    duro([(x - .22, .70), (x + .22, .70), (x + .20, .82), (x - .20, .82)], "bianco", .13, .07, .02)
    for u in (-.13, 0, .13):
        disco(x + u, .86, .075, "bianco", .12, .072 + abs(u) * .01)
    fr = crosta()
    for k, (u, v) in enumerate(pu):
        o = (x + u, v)
        if k % 4 == 0:
            disco(*o, .075, granuloso((.56, .32, .16), (.40, .20, .10), 10, .010, .7), .09, .10)
        elif k % 4 == 1:
            anello(*o, .078, .034, fr, .05, .11)
        elif k % 4 == 2:
            pezzo([(o[0] + .10 * math.cos(math.radians(g)), o[1] - .03 + .09 * math.sin(math.radians(g))) for g in range(0, 181, 12)], fr, .07, .11, .020)
        else:
            asse(*o, .07, .17, "giallo", .07, .11, .01, 20)
    scritta("petrolio", "giallo", CHANGO, "La Polperia", "pizze · rustici · panzerotti", cn="crema")


@insegna("otranto_c_era_una_vorta")
def f():
    """Ristorante: il libro delle fiabe aperto: il castello è una pagnotta e il drago soffia sotto la pentola."""
    strada((3.2, 1.9))
    x = -.90
    duro([(x - .62, -.60), (x, -.72), (x + .62, -.60), (x + .62, -.12), (x, -.24), (x - .62, -.12)], "bordeaux", .07, .02, .02)
    for s in (-1, 1):
        duro([(x, -.66), (x + s * .57, -.55), (x + s * .57, -.10), (x + s * .30, -.10), (x, -.20)], "panna", .06, .085 + .002 * s, .02)
        for k in range(3):
            filo([(x + s * .10, -.34 - .09 * k), (x + s * .48, -.26 - .09 * k)], .007, "grigio", .147, True)
    cr = crosta()
    asse(x - .22, .08, .46, .36, cr, .10, .05, .03)
    for u, h in ((-.44, .62), (-.22, .78), (.0, .56)):
        asse(x + u, -.10 + h / 2, .17, h, cr, .12, .055, .03)
        pezzo([(x + u - .13, -.12 + h), (x + u + .13, -.12 + h), (x + u, .10 + h)], "carminio", .13, .05, .012)
    pezzo([(x - .30, -.10), (x - .14, -.10)] + [(x - .22 + .08 * math.cos(math.radians(g)), .04 + .09 * math.sin(math.radians(g))) for g in range(0, 181, 15)], "cacao", .010, .176, .002)
    viso(x - .22, .34, .045, .028, .175)
    ve = pittura("verde", 0, lucido=.9)
    striscia([(x + .06, -.18), (x + .20, .06), (x + .44, .0), (x + .50, .24)], .13, ve, .09, .10)
    zd = uovo(x + .46, .34, .15, .10, ve, .12, .11)
    occhi(x + .47, .39, .0001, .038, zd, (-.010, 0))
    for k in range(3):
        pezzo([(-.04, 0), (.04, 0), (0, .09)], "giallo", .05, .10, x=x + .22 + .10 * k, y=.10 + .01 * k)
    for g, c, q in ((0, "arancio", .24), (0, "giallo", .14)):
        pezzo(goccia(0, 0, q, q * .5, 180), c, .04, .14 + .02 * (c == "giallo"), x=x + .28, y=.34)
    asse(x + .14, .52, .24, .17, "nero", .09, .17, .03)
    asse(x + .14, .62, .28, .035, "ardesia", .10, .17, .01)
    scritta("viola", "ocra", BERK, ("C'era", "una Volta"), "cucina salentina", cn="crema", x=.76, w=1.34)


@insegna("otranto_alessandlo_merola")
def f():
    """Panificio: Alessandro Magno di pane: elmo di crosta, cimiero di spighe, conquista tutto prima delle otto."""
    strada((3.2, 1.9))
    x = -.90
    cr = crosta()
    for k in range(9):
        g = 160 - 17 * k
        pezzo(goccia(0, 0, .30, .11, 180), "giallo" if k % 2 else "ocra", .06, .03 + .002 * k, x=x + .36 * math.cos(math.radians(g)), y=.38 + .34 * math.sin(math.radians(g)), gradi=g)
    molle([(x - .36, -.50), (x + .36, -.50), (x + .54, -.66), (x + .52, -.84), (x - .52, -.84), (x - .54, -.66)], "carminio", .10, .02)
    z = molle([(x - .24, .36), (x + .24, .36), (x + .27, .0), (x + .14, -.34), (x, -.42), (x - .14, -.34), (x - .27, .0)], "salmone", .11, .05)
    el = pezzo([(x + .40 * math.cos(math.radians(g)), .28 + .38 * math.sin(math.radians(g))) for g in range(0, 181, 7)] + [(x - .40, -.10), (x - .30, -.40), (x - .17, -.28), (x - .20, .04), (x - .30, .18), (x - .06, .20), (x - .04, -.04), (x + .04, -.04), (x + .06, .20), (x + .30, .18), (x + .20, .04), (x + .17, -.28), (x + .30, -.40), (x + .40, -.10)], cr, .15, .055, .022)
    occhi(x, .09, .125, .054, z + .015, (0, 0))
    segno([(x - .07, -.20), (x, -.24), (x + .07, -.20)], .024, pittura("bordeaux", 0), z)
    for s in (-1, 1):
        for k in range(3):
            filo([(x + s * (.12 + .08 * k), .54 - .05 * k), (x + s * (.20 + .08 * k), .42 - .05 * k)], .012, "crema", el, True)
    le = legno("medio")
    asse(x + .56, -.20, .050, 1.20, le, .05, .09, .02)
    uovo(x + .56, .52, .085, .20, cr, .08, .09)
    for k in range(3):
        filo([(x + .52, .44 + .07 * k), (x + .60, .48 + .07 * k)], .010, "crema", .17, True)
    zs = disco(x - .38, -.52, .22, cr, .09, .11)
    disco(x - .38, -.52, .070, "sabbia", .03, zs - .008)
    for k in range(6):
        g = 60 * k
        filo([(x - .38 + .09 * math.cos(math.radians(g)), -.52 + .09 * math.sin(math.radians(g))), (x - .38 + .17 * math.cos(math.radians(g + 22)), -.52 + .17 * math.sin(math.radians(g + 22)))], .010, "crema", zs - .004, True)
    scritta("bordeaux", "giallo", CINZEL, ("Alessandlo", "Merola"), "pane · friselle · pizzi", fm=CINZEL, cn="crema", x=.80, w=1.28)


@insegna("otranto_i_perasgi")
def f():
    """Rosticceria: la barca dei Pelasgi è una pizza intera, coi remi di mozzarella filante e la vela di crosta."""
    strada((3.2, 1.9))
    cr = crosta()
    filo([(-1.48 + .185 * k, -.16 + .035 * (-1) ** k) for k in range(17)], .040, "petrolio", .03)
    asse(0, .44, .050, .88, legno("medio"), .07, .04, .02)
    zv = duro([(-.50, .80), (.50, .80), (.44, .34), (-.44, .34)], "panna", .06, .10, .05)
    for u in (-.30, 0, .30):
        asse(u, .57, .11, .44, "carminio", .006, zv - .001, .01)
    viso(0, .60, .14, .066, zv + .005, "nero")
    for s in (-1, 1):
        for k in range(4):
            u = s * (.22 + .26 * k)
            filo([(u, .12), (u + s * .10, -.30)], .020, "crema", .15, True)
            uovo(u + s * .11, -.33, .045, .075, "crema", .05, .13, s * 12)
    z = molle([(-1.30, .34), (-1.16, .10), (-.90, -.06), (.90, -.06), (1.16, .10), (1.30, .34), (1.04, .20), (.60, .16), (-.60, .16), (-1.04, .20)], cr, .13, .06)
    for k in range(7):
        disco(-.78 + .26 * k, .05, .075, "carminio" if k % 2 else "bosco", .03, z - .01)
        disco(-.78 + .26 * k, .05, .028, "crema", .01, z + .018)
    for s in (-1, 1):
        disco(s * 1.32, .38, .075, cr, .10, .07)
    scritta("petrolio", "ocra", CINZEL, "I Pelasgi", "pizze · rustici · panzerotti", x=0, w=2.50, y=-.62, h=.60, cn="crema")


@insegna("otranto_gilo_di_boa")
def f():
    """Ristorante: la boa a strisce che gira su sé stessa col piatto in testa, mentre le barchette le fanno il giro."""
    strada((3.2, 1.9))
    x = -.90
    for a, c, z in ((.60, "petrolio", .02), (.48, "azzurro", .035), (.36, "celeste", .05)):
        uovo(x, -.56, a, a * .42, c, .05, z)
    z = molle([(x - .26, -.54), (x + .26, -.54), (x + .30, -.20), (x + .14, .16), (x + .10, .42), (x - .10, .42), (x - .14, .16), (x - .30, -.20)], "carminio", .14, .08)
    duro([(x - .285, -.28), (x + .285, -.28), (x + .24, -.06), (x - .24, -.06)], "bianco", .150, .078, .02)
    duro([(x - .125, .18), (x + .125, .18), (x + .105, .30), (x - .105, .30)], "bianco", .150, .078, .01)
    viso(x, .10, .075, .048, z)
    asse(x, .48, .06, .14, metallo("acciaio"), .06, .08, .01)
    uovo(x, .58, .34, .050, pittura("bianco", 0, lucido=1.), .12, .06)
    for k, (u, c) in enumerate(((-.16, "salmone"), (.0, "giallo"), (.16, "verde"))):
        disco(x + u, .66, .085, c, .09, .07 + .003 * k)
    LUCI.append(pannello(poligono(20, .045), acceso((1., .82, .30), 1.3), .04, .09, x=x, y=.80, smusso=.01))
    for s, v, c in ((-1, -.40, "giallo"), (1, -.66, "fucsia")):
        o = x + s * .46
        pezzo([(o - .13, v), (o + .13, v), (o + .08, v - .09), (o - .08, v - .09)], legno("medio"), .06, .11, .010)
        pezzo([(o, v + .24), (o, v + .02), (o + .13, v + .02)], c, .03, .12)
    filo([(x - .44, .02), (x - .56, .22), (x - .40, .38)], .016, "bianco", .03)
    pezzo([(0, .05), (.11, 0), (0, -.05)], "bianco", .03, .02, .006, x=x - .42, y=.37, gradi=28)
    scritta("carminio", "crema", PAYTONE, ("Giro", "di Boa"), "cucina salentina", cn="crema")


@insegna("otranto_moemia")
def f():
    """Ristorante: le mura messapiche fatte di friselle e pezzi di pecorino, con la sentinella che assaggia."""
    strada((3.2, 1.9))
    r = random.Random(4)
    cr = crosta()
    for j in range(3):
        u = -1.44
        while u < 1.30:
            w = r.uniform(.26, .42)
            w = min(w, 1.46 - u)
            c = (cr, "panna", "giallo", "sabbia")[r.randrange(4)]
            z = asse(u + w / 2, -.10 + .20 * j, w - .020, .185, c, .11 + r.uniform(0, .02), .03, .035)
            if c == "giallo":
                for k in range(3):
                    disco(u + w * (.25 + .22 * k), -.12 + .20 * j + .04 * (k % 2), .022, "ocra", .004, z - .001, .001)
            u += w
    for k in range(8):
        if k not in (3, 4):
            asse(-1.32 + .376 * k, .50, .20, .17, cr if k % 2 else "panna", .12, .03, .03)
    zz = molle([(-.20, .46), (.20, .46), (.22, .62), (.12, .70), (-.12, .70), (-.22, .62)], "carminio", .09, .02)
    zt = disco(0, .72, .15, "salmone", .10, .05)
    viso(0, .72, .060, .036, zt)
    pezzo([(.17 * math.cos(math.radians(g)), .76 + .15 * math.sin(math.radians(g))) for g in range(0, 181, 9)], metallo("ottone", .08, .1, .08), .12, .05)
    asse(.34, .66, .030, .56, legno("medio"), .04, .15, .01)
    for u in (-.04, 0, .04):
        asse(.34 + u, .88, .020, .12, metallo("acciaio"), .03, .15, .005)
    disco(.28, .54, .050, "salmone", .06, .15)
    scritta("bordeaux", "ocra", CINZEL, "Moenia", "cucina salentina", x=0, w=2.60, y=-.57, h=.66, fm=CINZEL, cn="crema")


@insegna("otranto_bolghese")
def f():
    """Caffè: la tazzina borghese: monocolo, mignolo alzato e il giornale sotto al braccio."""
    strada((3.2, 1.15))
    x = -1.0
    uovo(x, -.44, .42, .055, "bianco", .10, .03)
    z = duro([(x - .30, .24), (x + .30, .24), (x + .18, -.40), (x - .18, -.40)], pittura("bianco", 0, lucido=1.), .13, .05, .08)
    uovo(x, .24, .29, .045, "cacao", .135, .052)
    viso(x, .06, .11, .050, z, umore=0, giu=.15)
    anello(x + .11, .06, .078, .014, metallo("oro", .05, .1, .06), .02, z + .008)
    filo([(x + .18, .03), (x + .22, -.12), (x + .14, -.24)], .006, metallo("oro"), z + .008)
    for s in (-1, 1):
        molle([(x, -.05), (x + s * .08, -.02), (x + s * .16, -.06), (x + s * .18, .0), (x + s * .12, -.09), (x + s * .03, -.085)], "nero", .016, z, .005)
    striscia([(x + .28, .10), (x + .46, .0), (x + .42, .20)], .065, "bianco", .07, .05)
    filo([(x + .43, .20), (x + .50, .32)], .016, "bianco", .09, True)
    uovo(x, .36, .22, .030, "nero", .10, .07)
    duro([(x - .14, .36), (x + .14, .36), (x + .15, .53), (x - .15, .53)], "nero", .09, .068, .02)
    asse(x, .395, .28, .035, "carminio", .095, .07, .006)
    zg = asse(x - .36, -.06, .11, .40, "panna", .05, .15, .02, -14)
    for k in range(4):
        asse(x - .385 + .016 * k, .05 - .07 * k, .07, .014, "ardesia", .004, zg, .002, -14)
    scritta("bordeaux", "ocra", LIMELIGHT, "Borghese", "caffè · cornetti · pasticciotti", x=.72, w=1.50, y=0, h=.92, cn="crema")


@insegna("otranto_amare_pesce_food")
def f():
    """Ristorante: due pesci che si baciano e fanno un cuore; la lisca in mezzo fa finta di non vedere."""
    strada((3.2, 1.9))
    x = -.90
    for s, c, c2 in ((-1, "azzurro", "blu"), (1, "salmone", "carminio")):
        pezzo([(x + s * .04, -.64), (x + s * .30, -.78), (x + s * .06, -.84), (x - s * .08, -.74)], c2, .07, .04 + .003 * s)
        z = molle([(x + s * .02, -.66), (x + s * .36, -.30), (x + s * .54, .10), (x + s * .48, .42), (x + s * .28, .52), (x + s * .10, .42), (x + s * .03, .20), (x + s * .16, .02), (x + s * .12, -.28)], c, .13, .05 + .003 * s)
        occhi(x + s * .25, .32, .0001, .062, z, (-s * .016, -.006))
        disco(x + s * .34, .18, .046, "rosa", .004, z - .002, .001)
        pezzo(goccia(0, 0, .28, .16, 180), c2, .06, .04, x=x + s * .48, y=-.02, gradi=-30 if s > 0 else 210)
        for k in range(3):
            segno([(x + s * (.20 + .05 * k), -.06 - .11 * k + .05), (x + s * (.28 + .03 * k), -.10 - .11 * k + .03), (x + s * (.34 - .02 * k), -.02 - .11 * k + .02)], .014, pittura(c2, 0), z - .004)
        uovo(x + s * .035, .25, .050, .040, "carminio", .10, .09 + .002 * s)
    for u, v, q in ((0, .68, .10), (-.22, .76, .06), (.24, .74, .07)):
        pezzo(cuore(0, 0, q), "carminio", .05, .03, x=x + u, y=v)
    scritta("blu", "salmone", LOBSTER, ("Amarè", "Pesce"), "cucina salentina", cn="crema", c2="salmone", cm="crema")


@insegna("otranto_nord_est")
def f():
    """Caffè: la bussola che punta sempre sul cornetto: a nord-est di chiunque, a qualunque ora."""
    strada((3.2, 1.9))
    x = -.90
    ot = metallo("ottone", .05, .1, .06)
    anello(x, .80, .09, .030, ot, .05, .03)
    asse(x, .70, .13, .12, ot, .10, .03, .02)
    disco(x, .04, .62, ot, .10, .03)
    z = disco(x, .04, .54, "crema", .010, .128, .002)
    for t, u, v in (("N", 0, .43), ("S", 0, -.43), ("O", -.43, 0), ("E", .43, 0)):
        piatta(t, ALFA, x + u, .04 + v, z, None, .12, pittura("carminio" if t == "N" else "blu", 0))
    for k in range(24):
        g = 15 * k
        if k % 6:
            asse(x + .49 * math.cos(math.radians(g)), .04 + .49 * math.sin(math.radians(g)), .045, .014, "blu", .004, z, .002, g)
    viso(x, .12, .12, .056, z, giu=.28)
    pezzo([(0, .060), (.30, 0), (0, -.060)], "carminio", .03, z + .004, .006, x=x, y=.04, gradi=45)
    pezzo([(0, .060), (.30, 0), (0, -.060)], "blu", .03, z + .004, .006, x=x, y=.04, gradi=225)
    disco(x, .04, .050, ot, .05, z + .004)
    for k in range(5):
        t = -1 + .5 * k
        a = math.radians(-45)
        u, v = .17 * t, -.06 * t * t
        uovo(x + .42 + u * math.cos(a) - v * math.sin(a), .46 + u * math.sin(a) + v * math.cos(a), .095 - .025 * abs(t), .085 - .025 * abs(t), crosta(), .10 - .01 * abs(t), .12 + .002 * (2 - abs(k - 2)), -45 - 35 * t)
    scritta("blu", "giallo", PAYTONE, "Nord Est", "caffè · cornetti · pasticciotti", cn="crema")


@insegna("otranto_la_colnacchia_e_il_mosto")
def f():
    """Ristorante: la gazza ladra non ruba gioielli: ruba il mosto dal tino, con la cannuccia."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("medio")
    for s in (-1, 1):
        asse(x + .22 + s * .26, -.80, .09, .12, "cacao", .08, .03, .02)
    zt = duro([(x - .14, -.18), (x + .58, -.18), (x + .52, -.76), (x - .08, -.76)], le, .13, .04, .03)
    for v in (-.30, -.62):
        asse(x + .22, v, .68 - .06 * (v < -.5), .06, metallo("acciaio", .12, .1, .12), .145, .036, .01)
    for u in (.04, .22, .40):
        filo([(x + u, -.20), (x + .22 + (u - .22) * .9, -.74)], .006, "cacao", zt, True)
    uovo(x + .22, -.17, .36, .070, "viola", .14, .045)
    for k in range(6):
        disco(x + .0 + .09 * k, -.13 + .02 * (k % 2), .060, "viola" if k % 2 else "bordeaux", .10, .09 + .002 * k)
    ne = pittura("nero", 0, lucido=.8)
    pezzo([(x - .30, -.20), (x - .62, -.74), (x - .48, -.80), (x - .16, -.28)], "petrolio", .06, .04, .014)
    z = molle([(x - .42, .10), (x - .26, .40), (x - .04, .42), (x + .06, .18), (x - .04, -.18), (x - .26, -.32), (x - .42, -.18)], ne, .12, .06)
    molle([(x - .10, .22), (x + .04, .16), (x - .04, -.14), (x - .20, -.24), (x - .22, -.02)], "bianco", .010, z - .004, .003)
    molle([(x - .38, .06), (x - .24, .14), (x - .18, -.10), (x - .34, -.36), (x - .44, -.20)], "petrolio", .05, z - .01)
    zh = disco(x - .02, .50, .20, ne, .13, .08)
    occhi(x + .05, .55, .0001, .056, zh, (.012, -.012))
    pezzo([(x + .14, .58), (x + .40, .44), (x + .15, .42)], "ardesia", .07, .12)
    filo([(x + .38, .46), (x + .32, .20), (x + .28, -.14)], .024, "giallo", .17, True)
    anello(x + .30, .66, .060, .020, metallo("oro", .05, .1, .06), .04, .04)
    for s in (0, 1):
        filo([(x - .22 + .12 * s, -.28), (x - .20 + .12 * s, -.44)], .014, "ardesia", .08, True)
    scritta("bordeaux", "ocra", OLEO, ("La Gazza", "e il Mosto"), "cucina salentina", cn="crema", x=.80, w=1.28)


@insegna("otranto_scalo_risdopub")
def f():
    """Bar: la valigia in scalo a Otranto che ha perso l'aereo apposta: cappello, birra e nessuna fretta."""
    strada((3.2, 1.9))
    x = -.90
    cu = pittura("marrone", .04, lucido=.4)
    for s in (-1, 1):
        asse(x + s * .24, -.72, .09, .24, cu, .07, .04, .03)
        uovo(x + s * .28, -.82, .14, .050, "nero", .10, .045)
    anello(x, .34, .15, .045, "cacao", .07, .04, .8)
    z = asse(x, -.14, .96, .90, cu, .14, .05, .08)
    for s in (-1, 1):
        asse(x + s * .34, -.14, .075, .91, "cacao", .012, z - .003, .01)
        asse(x + s * .34, .18, .11, .08, metallo("ottone", .08, .1, .08), .02, z + .006, .01)
    viso(x, .06, .12, .062, z)
    for u, v, c, t, g in ((-.14, -.36, "giallo", "OTR", -10), (.17, -.44, "azzurro", "BDS", 12)):
        ze = asse(x + u, v, .24, .15, c, .008, z, .03, g)
        piatta(t, OSWALD, x + u, v, ze, None, .08, pittura("nero", 0), peso=700, gradi=g)
    pezzo(stella(0, 0, 5, .07, .03), "carminio", .006, z, .001, x=x + .08, y=-.22)
    uovo(x, .36, .40, .060, "sabbia", .13, .09)
    molle([(x - .22, .38), (x + .22, .38), (x + .18, .62), (x, .58), (x - .18, .62)], "sabbia", .13, .085)
    asse(x, .43, .43, .06, "nero", .135, .088, .01)
    striscia([(x + .46, -.06), (x + .58, .04), (x + .52, .20)], .09, cu, .07, .05)
    o = x + .52
    zb = asse(o, .36, .18, .26, "giallo", .09, .10, .03)
    for k in range(3):
        disco(o - .06 + .06 * k, .50, .060, "bianco", .09, .105 + .002 * k)
    scritta("petrolio", "giallo", ALFA, ("Scalo", "Ristopub"), "caffè · aperitivi", cn="crema", x=.80, w=1.28)


@insegna("otranto_frondemare_ristorante")
def f():
    """Ristorante: la finestra sul mare col tavolo già apparecchiato: fuori passa una vela, dentro passa il fritto."""
    strada((3.2, 1.9))
    x = -.90
    duro([(x - .42, .76), (x + .42, .76), (x + .42, -.56), (x - .42, -.56)], "crema", .10, .02, .02)
    z = asse(x, .12, .70, 1.14, "celeste", .006, .119, .005, 0)
    asse(x, -.14, .70, .62, "azzurro", .008, z - .001, .005)
    for k in range(3):
        filo([(x - .30 + .10 * j, .06 - .14 * k + .016 * (-1) ** j) for j in range(7)], .010, "bianco", z + .006)
    disco(x - .18, .50, .095, "giallo", .012, z)
    pezzo([(x + .10, .48), (x + .10, .12), (x + .28, .12)], "bianco", .020, z + .004, .006)
    pezzo([(x + .07, .42), (x + .07, .12), (x - .04, .12)], "carminio", .020, z + .004, .006)
    pezzo([(x - .06, .09), (x + .30, .09), (x + .22, .01), (x + .0, .01)], legno("medio"), .024, z + .004, .006)
    for s in (-1, 1):
        duro([(x + s * .42, .74), (x + s * .62, .80), (x + s * .62, -.60), (x + s * .42, -.54)], "verde", .05, .07, .015)
        for k in range(8):
            asse(x + s * .52, .60 - .155 * k, .13, .035, "bosco", .014, .115, .008)
    asse(x, -.58, 1.16, .09, "bianco", .15, .03, .02)
    duro([(x - .52, -.62), (x + .52, -.62), (x + .46, -.84), (x - .46, -.84)], "carminio", .05, .12, .015)
    for k in range(5):
        asse(x - .40 + .20 * k, -.73, .070, .20, "bianco", .004, .169, .004)
    uovo(x - .12, -.48, .26, .040, pittura("bianco", 0, lucido=1.), .10, .15)
    for k in range(4):
        anello(x - .24 + .08 * k, -.40 + .03 * (k % 2), .055, .026, crosta(), .04, .17 + .006 * k)
    ve = liscio((.86, .93, .94), .03, 1., 0)
    duro([(x + .22, -.26), (x + .38, -.26), (x + .34, -.44), (x + .26, -.44)], ve, .05, .17, .02)
    duro([(x + .235, -.32), (x + .365, -.32), (x + .335, -.43), (x + .265, -.43)], "giallo", .006, .219, .015, .002)
    asse(x + .30, -.49, .022, .09, ve, .03, .17, .005)
    scritta("blu", "crema", YESEVA, ("Frontemare", "Ristorante"), "cucina salentina", x=.78, w=1.32, cn="crema")


@insegna("otranto_lu_tada_n_zinu")
def f():
    """Ristorante: lu Tata 'n Zinu alla brace: coppola, grembiule e il forchettone che nessuno gli può toccare."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        striscia([(x + s * .30, .04), (x + s * .52, -.16), (x + s * .34, -.34)], .14, "crema", .09, .05)
    z = molle([(x - .32, .10), (x + .32, .10), (x + .42, -.30), (x + .34, -.62), (x - .34, -.62), (x - .42, -.30)], "crema", .12, .05)
    duro([(x - .16, .10), (x + .16, .10), (x + .32, -.16), (x + .34, -.64), (x - .34, -.64), (x - .32, -.16)], "carminio", .020, z - .010, .03)
    asse(x, -.38, .34, .20, "bordeaux", .016, z + .006, .03)
    zt = molle([(x - .22, .52), (x, .58), (x + .22, .52), (x + .24, .26), (x, .06), (x - .24, .26)], "salmone", .12, .08)
    viso(x, .40, .090, .046, zt, umore=0, giu=.22)
    uovo(x, .30, .060, .055, "rosa", .05, zt - .006)
    molle([(x, .25), (x - .10, .27), (x - .22, .21), (x - .24, .27), (x - .17, .15), (x, .18), (x + .17, .15), (x + .24, .27), (x + .22, .21), (x + .10, .27)], "grigio", .05, zt, .012)
    molle([(x - .28, .52), (x + .16, .52), (x + .36, .46), (x + .30, .60), (x + .12, .72), (x - .18, .72), (x - .30, .62)], "ardesia", .15, .075)
    ac = metallo("acciaio", .05, .1, .08)
    asse(x + .50, .10, .040, .70, ac, .04, .15, .01)
    asse(x + .50, .46, .17, .040, ac, .04, .151, .01)
    for u in (-.065, .065):
        asse(x + .50 + u, .58, .030, .26, ac, .04, .15, .01)
    asse(x + .50, .60, .22, .11, "mattone", .07, .18, .04, 6)
    disco(x + .46, -.18, .075, "salmone", .08, .16)
    for k in range(6):
        pezzo(goccia(0, 0, .26 - .04 * (k % 2), .12, 90), "arancio" if k % 2 else "giallo", .05, .15 + .003 * k, x=x - .42 + .168 * k, y=-.72)
    for k in range(5):
        disco(x - .44 + .22 * k, -.82, .085, "nero", .09, .17 + .002 * k)
    scritta("nero", "arancio", SANCREEK, ("Lu Tata", "N'Zinu"), "cucina salentina", legno=True, cn="crema")


@insegna("otranto_edu")
def f():
    """Abbigliamento: la matita che si disegna il vestito addosso: righe, bottoni e anche il colletto."""
    strada((3.2, 1.9))
    x = -.90
    f_ = asse(x, .0, 1.16, 1.70, "panna", .03, .012, .02, 0)
    for k in range(7):
        asse(x, .66 - .22 * k, 1.10, .010, "celeste", .003, f_, .002)
    for s in (-1, 1):
        filo([(x + s * .10, .22), (x + s * .24, .12), (x + s * .42, -.14), (x + s * .30, -.20), (x + s * .20, -.08), (x + s * .40, -.66), (x, -.66)], .014, "blu", f_, True)
    for k in range(5):
        v = -.10 - .12 * k
        w = .17 + .05 * k
        filo([(x - w, v), (x - w * .3, v - .03), (x + w * .3, v + .02), (x + w, v - .01)], .012, "carminio", f_ + .002)
    z = duro([(x - .11, .22), (x + .11, .22), (x + .11, .66), (x - .11, .66)], "giallo", .11, .05, .01)
    for s in (-1, 1):
        filo([(x + s * .045, .24), (x + s * .045, .64)], .006, "ocra", z, True)
        striscia([(x + s * .11, .40), (x + s * .30, .30), (x + s * (.40 if s > 0 else .34), (.46 if s > 0 else .06))], .050, "giallo", .05, .07)
    viso(x, .48, .050, .034, z)
    asse(x, .69, .24, .07, metallo("acciaio", .05, .1, .08), .12, .05, .01)
    asse(x, .78, .22, .13, "rosa", .11, .05, .04)
    pezzo([(x - .11, .22), (x + .11, .22), (x, .02)], "crema", .10, .05, .010)
    pezzo([(x - .035, .085), (x + .035, .085), (x, .02)], "nero", .104, .05, .008)
    asse(x + .46, .50, .05, .30, "carminio", .05, .10, .01, -30)
    pezzo([(-.025, 0), (.025, 0), (0, -.07)], "nero", .05, .10, .006, x=x + .385, y=.37, gradi=-30)
    scritta("giallo", "nero", FREDOKA, "Edù", "moda donna · uomo", cn="nero", cm="carminio", x=.78, w=1.30)


@insegna("otranto_al_tardufo")
def f():
    """Ristorante: il cane da tartufi col naso per terra: il tartufo ce l'ha in testa da un'ora."""
    strada((3.2, 1.9))
    X = .10
    duro([(-1.46, -.10), (1.46, -.10), (1.46, -.20), (-1.46, -.20)], "verde", .12, .03, .02)
    for k in range(20):
        pezzo([(-.04, 0), (.04, 0), (.01, .12 + .03 * (k % 3))], "verde" if k % 2 else "bosco", .05, .05, .008, x=-1.38 + .145 * k, y=-.12)
    ca = pittura("marrone", .03, lucido=.3)
    for u in (-.78, -.58, .10, .30):
        asse(X + u, .06, .12, .36, ca, .09, .04 + .01 * (u in (-.58, .30)), .05)
    striscia([(X - .78, .40), (X - 1.02, .58), (X - .98, .78)], .09, ca, .07, .04)
    molle([(X - .88, .42), (X - .40, .54), (X + .30, .50), (X + .46, .28), (X + .28, .12), (X - .30, .14), (X - .80, .16)], ca, .13, .05)
    for u, v, a, b in ((-.46, .40, .18, .10), (.06, .30, .14, .09)):
        uovo(X + u, v, a, b, "crema", .006, .178, 12, .001)
    z = molle([(X + .28, .50), (X + .52, .58), (X + .70, .44), (X + .90, .12), (X + .86, -.02), (X + .72, -.02), (X + .44, .16)], ca, .14, .08)
    uovo(X + .88, -.01, .075, .060, "nero", .10, .14)
    occhi(X + .60, .36, .0001, .052, z, (.014, -.018))
    molle([(X + .40, .54), (X + .26, .44), (X + .24, .14), (X + .38, .10), (X + .48, .34)], "cacao", .06, z - .01)
    tr = granuloso((.20, .14, .10), (.08, .05, .04), 8, .020, .9)
    zt = molle([(X + .40, .60), (X + .46, .76), (X + .62, .78), (X + .70, .64), (X + .56, .54)], tr, .13, .09)
    viso(X + .55, .67, .050, .030, zt, "crema")
    for k in range(3):
        filo([(X + .98 + .07 * k, .06 + .03 * k), (X + 1.03 + .07 * k, .12 + .04 * k), (X + 1.0 + .07 * k, .19 + .04 * k)], .010, "bianco", .04)
    scritta("cacao", "ocra", OLEO, "Al Tartufo", "cucina salentina", x=0, w=2.50, y=-.60, h=.62, cn="crema", legno=True)


@insegna("otranto_i_soubenir_di_otranto")
def f():
    """Regali: la calamita vera, a ferro di cavallo, che si è attaccata tutti i souvenir del lungomare."""
    strada((3.2, 1.9))
    x = -.90
    a = [(x + .42 * math.cos(math.radians(g)), .28 + .42 * math.sin(math.radians(g))) for g in range(0, 181, 9)]
    b = [(x + .20 * math.cos(math.radians(g)), .28 + .20 * math.sin(math.radians(g))) for g in range(180, -1, -9)]
    z = pezzo(a + [(x - .42, -.14), (x - .20, -.14)] + b + [(x + .20, -.14), (x + .42, -.14)], "carminio", .13, .04, .020)
    for s in (-1, 1):
        asse(x + s * .31, -.20, .23, .17, metallo("acciaio", .05, .1, .08), .135, .04, .015)
    viso(x, .52, .15, .060, z, "crema", giu=.001, largo=.001)
    segno([(x - .08, .58), (x, .55), (x + .08, .58)], .022, pittura("crema", 0), z)
    for s in (-1, 1):
        for k in range(2):
            filo([(x + s * (.50 + .07 * k), -.06), (x + s * (.52 + .07 * k), -.20), (x + s * (.48 + .07 * k), -.34)], .012, "giallo", .03)
    pi = granuloso((.92, .80, .58), (.78, .64, .42), 14, .006, .9)
    o = x - .38
    asse(o, -.50, .22, .38, pi, .10, .09, .01)
    for k in range(3):
        asse(o - .08 + .08 * k, -.30, .05, .07, pi, .10, .09, .006)
    asse(o, -.54, .06, .12, "cacao", .006, .188, .01)
    o = x - .10
    zf = molle([(o - .12, -.46), (o + .03, -.37), (o + .13, -.46), (o + .03, -.55)], "azzurro", .07, .12)
    pezzo([(o - .09, -.46), (o - .19, -.38), (o - .19, -.54)], "azzurro", .07, .118)
    occhi(o + .05, -.44, .0001, .024, zf)
    o = x + .18
    pezzo(stella(0, 0, 5, .14, .07), "arancio", .07, .13, .016, x=o, y=-.50, gradi=10)
    o = x + .44
    duro([(o - .09, -.34), (o + .09, -.34), (o + .07, -.60), (o - .07, -.60)], "giallo", .09, .10, .02)
    anello(o + .11, -.46, .055, .020, "giallo", .04, .11)
    zf = asse(x + .02, -.76, .46, .16, "crema", .04, .10, .02, -4)
    piatta("OTRANTO", OSWALD, x + .02, -.76, zf, .38, .09, pittura("blu", 0), peso=700, gradi=-4)
    scritta("giallo", "carminio", LILITA, ("I Souvenir", "di Otranto"), "idee regalo", cn="carminio", c2="blu", cm="nero")


@insegna("otranto_tesori_del_nord")
def f():
    """Gioielleria: la nave vichinga che torna carica: invece degli scudi ha anelli, e la vela è un brillante."""
    strada((3.2, 1.9))
    oro = metallo("oro", .05, .1, .06)
    le = legno("medio")
    asse(0, .46, .050, .76, le, .06, .03, .02)
    di = liscio((.66, .86, .96), .02, 1., .05)
    z = pezzo([(-.46, .66), (-.28, .84), (.28, .84), (.46, .66), (0, .20)], di, .09, .07, .018)
    for p, c in (([(-.44, .65), (-.16, .65), (-.02, .25)], "azzurro"), ([(.44, .65), (.16, .65), (.02, .25)], "azzurro"), ([(-.26, .82), (0, .82), (-.14, .67)], "celeste"), ([(.26, .82), (0, .82), (.14, .67)], "celeste")):
        pezzo(p, c, .005, z, .001)
    viso(0, .58, .080, .042, z + .005, "notte")
    zs = molle([(-1.18, .40), (-1.06, .14), (-.76, -.14), (.76, -.14), (1.06, .14), (1.18, .40), (.92, .18), (.50, .10), (-.50, .10), (-.92, .18)], le, .13, .05)
    for s in (-1, 1):
        striscia([(s * 1.12, .24), (s * 1.28, .46), (s * 1.16, .66)], .11, le, .09, .06)
    uovo(1.08, .70, .16, .095, "carminio", .12, .07)
    occhi(1.10, .74, .0001, .038, .19, (-.010, 0))
    for k in range(3):
        pezzo([(-.03, 0), (.03, 0), (0, .09)], "giallo", .05, .09, .008, x=1.16 + .06 * (k - 1), y=.78 - .02 * abs(k - 1))
    for k, c in enumerate(("carminio", "verde", "azzurro", "viola", "carminio", "verde", "azzurro")):
        u = -.72 + .24 * k
        anello(u, -.01, .095, .030, oro, .05, zs - .006)
        disco(u, .095, .042, liscio({"carminio": (.80, .05, .10), "verde": (.05, .50, .25), "azzurro": (.10, .40, .85), "viola": (.40, .12, .60)}[c], .02, 1., .1), .05, zs + .01)
    for j, c in enumerate(("petrolio", "azzurro")):
        filo([(-1.48 + .185 * k, -.17 - .05 * j + .025 * (-1) ** (j + k)) for k in range(17)], .030, c, .10 + .02 * j)
    scritta("notte", "ocra", CINZEL, "Tesori del Nord", "oro · argento", x=0, w=2.60, y=-.60, h=.62, fm=CINZEL, cn="giallo", cm="crema")


@insegna("otranto_baguedderia")
def f():
    """Rosticceria: la baguette bassotto: lunga lunga, imbottita di tutto, e la coda scodinzola briciole."""
    strada((3.2, 1.9))
    cr = crosta()
    Y = .34
    for u in (-.92, -.70, .56, .78):
        asse(u, Y - .32, .13, .30, cr, .09, .04, .05)
    striscia([(-1.08, Y + .04), (-1.30, Y + .20), (-1.26, Y + .38)], .08, cr, .07, .04)
    for k in range(3):
        disco(-1.40 + .05 * k, Y + .44 - .09 * k, .020, cr, .03, .03)
    z0 = asse(-.10, Y - .09, 2.06, .24, cr, .13, .05, .11)
    filo([(-1.02 + .10 * k, Y + .05 + .03 * (-1) ** k) for k in range(20)], .050, "verde", .10)
    for k in range(7):
        disco(-.90 + .27 * k, Y + .05, .080, "carminio" if k % 2 else "rosa", .09, .09 + .002 * k)
    asse(-.10, Y + .08, 1.92, .035, "giallo", .13, .062, .01)
    z = asse(-.10, Y + .21, 2.06, .26, cr, .15, .05, .12)
    for k in range(6):
        segno([(-.96 + .30 * k, Y + .27), (-.84 + .30 * k, Y + .21), (-.76 + .30 * k, Y + .13)], .035, pittura("crema", 0), z - .004)
    zt = molle([(.80, Y + .46), (1.06, Y + .52), (1.24, Y + .38), (1.46, Y + .28), (1.44, Y + .14), (1.16, Y + .10), (.84, Y + .16)], cr, .14, .09)
    molle([(.90, Y + .46), (.74, Y + .36), (.74, Y + .02), (.90, Y - .02), (1.00, Y + .24)], "marrone", .07, zt - .01)
    occhi(1.12, Y + .36, .0001, .050, zt, (.014, 0))
    uovo(1.45, Y + .28, .050, .045, "nero", .08, .16)
    segno([(1.20, Y + .19), (1.28, Y + .165), (1.37, Y + .19)], .018, pittura("bordeaux", 0), zt)
    asse(.86, Y + .06, .10, .36, "azzurro", .05, .18, .03, 12)
    scritta("carminio", "crema", LECKERLI, "Baguetteria", "pizze · rustici · panzerotti", x=0, w=2.60, y=-.56, h=.66, cn="crema")


@insegna("otranto_dinedde")
def f():
    """Ristorante: la dinette della barca: due sardine a cena nella scatoletta, a lume di candela."""
    strada((3.2, 1.9))
    ac = metallo("acciaio", .05, .1, .08)
    asse(0, .22, 2.50, .78, ac, .10, .03, .24)
    z = asse(0, .22, 2.30, .60, "blu", .006, .128, .18)
    striscia([(-1.22, .46), (-1.38, .66), (-1.20, .82), (-.96, .74)], .16, ac, .05, .05)
    for k in range(3):
        filo([(-1.00 + .13 * j, .40 + .02 * (-1) ** (j + k) - .17 * k) for j in range(16)], .006, "azzurro", z)
    for s, c, c2 in ((-1, "celeste", "azzurro"), (1, "rosa", "fucsia")):
        o = s * .74
        pezzo([(o + s * .16, -.02), (o + s * .36, .10), (o + s * .36, -.16)], c2, .05, z)
        zf = molle([(o - .13, .48), (o + .13, .48), (o + .20, .20), (o + .14, -.04), (o - .14, -.04), (o - .20, .20)], c, .11, z + .01)
        viso(o - s * .02, .32, .075, .046, zf, guarda=(-s * .014, 0))
        duro([(o, .06), (o - .10, .13), (o - .10, .0)], "nero" if s < 0 else "giallo", .03, zf, .01)
        duro([(o, .06), (o + .10, .13), (o + .10, .0)], "nero" if s < 0 else "giallo", .03, zf, .01)
        pezzo(goccia(0, 0, .24, .11, 180), c2, .05, zf - .05, x=o - s * .17, y=.10, gradi=150 if s > 0 else 30)
    zt = duro([(-.38, .04), (.38, .04), (.44, -.12), (-.44, -.12)], "bianco", .09, z + .05, .03)
    for k in range(5):
        asse(-.34 + .17 * k, -.05, .070, .13, "carminio", .004, zt - .001, .004)
    asse(0, .17, .07, .26, "crema", .07, z + .06, .015)
    LUCI.append(pannello(goccia(0, 0, .18, .085, 90), acceso((1., .74, .22), 1.4), .04, z + .08, x=0, y=.37, smusso=.01))
    for s in (-1, 1):
        uovo(s * .22, .06, .12, .026, pittura("bianco", 0, lucido=1.), .08, z + .07)
        disco(s * .22, .09, .045, "giallo", .06, z + .09)
    scritta("petrolio", "crema", SHRIK, "Dinette", "cucina salentina", x=0, w=2.50, y=-.58, h=.64, cn="crema")


@insegna("otranto_ebt")
def f():
    """Abbigliamento: tre etichette appese al filo, una lettera a testa: il prezzo sta dietro, per educazione."""
    strada((3.2, 1.15))
    filo([(-1.48, .46), (-.80, .42), (-.10, .45)], .012, corda_(), .05)
    for k, (t, c, cl) in enumerate((("E", "giallo", "nero"), ("B", "carminio", "crema"), ("T", "azzurro", "crema"))):
        u = -1.22 + .44 * k
        g = (-5, 3, -3)[k]
        z = pezzo([(-.10, .26), (.10, .26), (.18, .16), (.18, -.44), (-.18, -.44), (-.18, .16)], c, .07, .05, .014, x=u, y=.06, gradi=g)
        disco(u, .25, .032, "nero", .006, z, .002)
        filo([(u, .25), (u - .02, .36), (u, .43)], .008, corda_(), z + .004)
        piatta(t, BOWLBY, u, -.06, z, None, .26, pittura(cl, 0), gradi=g)
        occhi(u, .15, .055, .030, z, (.006 * (1 - k), -.006))
    scritta("nero", "crema", BOWLBY, "EBT", "moda donna · uomo", x=.76, w=1.42, y=0, h=.92, cn="giallo", cm="crema")


@insegna("otranto_cala_dei_nolmanni")
def f():
    """Ristorante: l'elmo normanno capovolto è la pentola della zuppa, e un granchio c'ha preso casa."""
    strada((3.2, 1.9))
    x = -.90
    ac = metallo("acciaio", .10, .1, .10)
    ot = metallo("ottone", .08, .1, .08)
    for k in range(5):
        pezzo(goccia(0, 0, .30 - .05 * (k % 2), .13, 90), "arancio" if k % 2 else "giallo", .05, .03 + .003 * k, x=x - .28 + .14 * k, y=-.80)
    for s in (-1, 1):
        asse(x + s * .36, -.56, .05, .50, "cacao", .06, .03, .01, s * 8)
    asse(x, -.34, .96, .05, "cacao", .07, .032, .01)
    z = molle([(x - .48, .20), (x + .48, .20), (x + .42, -.18), (x + .20, -.50), (x, -.66), (x - .20, -.50), (x - .42, -.18)], ac, .14, .06)
    asse(x, .18, 1.06, .13, ot, .16, .055, .03)
    asse(x, -.18, .10, .70, ot, .03, z - .010, .02)
    for k in range(6):
        disco(x - .44 + .176 * k, .18, .024, ac, .02, .212)
    for s in (-1, 1):
        anello(x + s * .56, .16, .085, .032, ot, .05, .05)
    uovo(x, .25, .44, .060, "carminio", .13, .06)
    for u, v, c in ((-.34, .30, "nero"), (.36, .30, "nero"), (-.20, .33, "salmone")):
        uovo(x + u, v, .085, .050, c, .08, .12, 30 * (1 if u > 0 else -1))
    gr = pittura("arancio", 0, lucido=1.)
    for s in (-1, 1):
        striscia([(x + .04 + s * .18, .40), (x + .04 + s * .34, .50), (x + .04 + s * .30, .62)], .06, gr, .06, .13)
        pezzo(goccia(0, 0, .22, .15, 90), gr, .07, .14, .018, x=x + .04 + s * .29, y=.72, gradi=s * 12)
        filo([(x + .04 + s * .07, .48), (x + .04 + s * .08, .60)], .015, gr, .16, True)
        occhi(x + .04 + s * .08, .62, .0001, .046, .17, (-s * .008, 0))
    zg = uovo(x + .04, .42, .21, .12, gr, .12, .12)
    segno([(x - .02, .40), (x + .04, .37), (x + .10, .40)], .018, pittura("bordeaux", 0), zg)
    scritta("petrolio", "ocra", CINZEL, ("Cala dei", "Normanni"), "cucina salentina", fm=CINZEL, cn="crema", x=.80, w=1.28)


@insegna("otranto_il_salaceno")
def f():
    """Abbigliamento: il saraceno delle giostre medievali, il manichino girevole col bersaglio: ora regge le grucce."""
    strada((3.2, 1.15))
    x = -1.0
    le = legno("chiaro")
    asse(x, -.50, .50, .08, legno("medio"), .11, .03, .02)
    asse(x, -.38, .08, .24, legno("medio"), .07, .03, .01)
    asse(x, .06, .98, .065, legno("medio"), .06, .05, .02)
    z = molle([(x - .18, .14), (x + .18, .14), (x + .21, -.30), (x - .21, -.30)], le, .11, .07)
    for q, c in ((.155, "carminio"), (.105, "bianco"), (.055, "carminio")):
        z = disco(x, -.09, q, c, .012, z - .001, .003)
    zt = disco(x, .28, .15, le, .11, .08)
    viso(x, .25, .060, .034, zt)
    pezzo([(x + .165 * math.cos(math.radians(g)), .31 + .16 * math.sin(math.radians(g))) for g in range(0, 181, 9)], metallo("acciaio", .10, .1, .10), .13, .08, .020)
    asse(x, .315, .36, .045, metallo("ottone", .08, .1, .08), .14, .08, .01)
    pezzo(goccia(0, 0, .20, .09, 180), "carminio", .05, .10, x=x + .01, y=.47, gradi=24)
    for s, c in ((-1, "carminio"), (1, "giallo")):
        o = x + s * .38
        filo([(o, .10), (o, .02)], .009, metallo("acciaio"), .11, True)
        pezzo([(o, .04), (o + .13, -.03), (o + .13, -.06), (o - .13, -.06), (o - .13, -.03)], "cacao", .03, .09, .005)
        duro([(o - .12, -.04), (o - .04, -.08), (o + .04, -.08), (o + .12, -.04), (o + .10, -.36), (o - .10, -.36)], c, .05, .10, .01)
    scritta("bordeaux", "ocra", SANCREEK, "Il Saraceno", "moda donna · uomo", x=.72, w=1.50, y=0, h=.92, cn="crema")


@insegna("otranto_da_nomma_tina")
def f():
    """Ristorante: nonna Tina affacciata dalla pentola: crocchia, occhiali e mestolo, che serve anche per educare."""
    strada((3.2, 1.15))
    x = -1.0
    disco(x, .44, .095, "grigio", .10, .05)
    uovo(x, .28, .24, .17, "grigio", .11, .055)
    z = molle([(x - .17, .30), (x, .36), (x + .17, .30), (x + .17, .08), (x, -.08), (x - .17, .08)], "salmone", .11, .08)
    viso(x, .19, .080, .036, z, "carminio")
    for s in (-1, 1):
        anello(x + s * .080, .19, .066, .014, metallo("oro", .05, .1, .06), .02, z + .006)
        disco(x + s * .13, .09, .032, "rosa", .004, z - .002, .001)
    filo([(x - .016, .20), (x + .016, .20)], .008, metallo("oro"), z + .014, True)
    te = pittura("terracotta", .04, lucido=.5)
    zp = duro([(x - .36, -.06), (x + .36, -.06), (x + .32, -.50), (x - .32, -.50)], te, .13, .09, .07)
    asse(x, -.06, .80, .075, te, .15, .088, .03)
    for s in (-1, 1):
        anello(x + s * .40, -.22, .075, .035, te, .05, .10)
        uovo(x + s * .20, -.03, .080, .045, "salmone", .06, .20)
    for k in range(5):
        pezzo(goccia(0, 0, .10, .05, 90), "giallo" if k % 2 else "verde", .010, zp, .002, x=x - .20 + .10 * k, y=-.30)
    asse(x + .36, .22, .035, .44, legno("chiaro"), .05, .16, .01, -14)
    uovo(x + .42, .45, .085, .055, legno("chiaro"), .06, .16, -14)
    scritta("crema", "carminio", LOBSTER, "Da Nonna Tina", "cucina salentina", x=.72, w=1.50, y=0, h=.92, cn="carminio", cm="bosco")


@insegna("otranto_milamare")
def f():
    """Ristorante: il cannocchiale panoramico a gettone: ci guardi dentro e vedi solo il pranzo che arriva."""
    strada((3.2, 1.9))
    x = -.90
    ac = pittura("azzurro", .03, lucido=.8)
    asse(x - .06, -.50, .14, .62, ac, .10, .03, .03)
    asse(x - .06, -.81, .50, .09, ac, .13, .025, .03)
    asse(x - .06, -.16, .30, .12, metallo("acciaio", .06, .1, .08), .12, .035, .03)
    z = asse(x - .08, .20, .66, .52, ac, .14, .05, .16)
    viso(x - .20, .22, .085, .052, z, guarda=(.018, 0))
    for v in (.34, .07):
        disco(x + .32, v, .165, metallo("acciaio", .06, .1, .08), .13, .06 + .002 * (v > .2))
    zz = disco(x + .32, .34, .130, "celeste", .008, .190, .002)
    uovo(x + .32, .31, .085, .030, "bianco", .010, zz, 0, .003)
    disco(x + .32, .345, .046, crosta(), .016, zz + .004)
    zz = disco(x + .32, .07, .130, "azzurro", .008, .188, .002)
    molle([(x + .25, .07), (x + .33, .115), (x + .39, .07), (x + .33, .025)], "arancio", .014, zz, .004)
    pezzo([(x + .27, .07), (x + .215, .115), (x + .215, .025)], "arancio", .014, zz, .003)
    asse(x - .22, .50, .16, .09, "giallo", .10, .06, .02)
    zs = disco(x - .30, -.44, .095, metallo("oro", .05, .1, .06), .05, .12)
    piatta("1", ALFA, x - .30, -.44, zs, None, .09, pittura("cacao", 0))
    for j, c in enumerate(("petrolio", "azzurro")):
        filo([(x - .62 + .155 * k, -.66 - .10 * j + .03 * (-1) ** (j + k)) for k in range(9)], .030, c, .16 + .02 * j)
    for u, v in ((.10, .70), (.44, .64), (-.44, .74)):
        filo([(x + u - .10, v + .04), (x + u - .03, v + .06), (x + u, v), (x + u + .03, v + .06), (x + u + .10, v + .04)], .012, "bianco", .03)
    scritta("bianco", "azzurro", SANSITA, "Miramare", "cucina salentina", cn="blu", cm="azzurro")


@insegna("otranto_santi_brigandi")
def f():
    """Caffè: la stessa tazzina due volte: una con l'aureola, l'altra col cappellaccio. Il caffè è uguale."""
    strada((3.2, 1.9))
    oro = metallo("oro", .05, .1, .06)
    for s, c in ((-1, "bianco"), (1, "nero")):
        o = s * .72
        co = pittura(c, 0, lucido=1.)
        uovo(o, -.12, .50, .055, co, .10, .03)
        anello(o + s * .36, .16, .13, .050, co, .07, .04)
        z = duro([(o - .34, .42), (o + .34, .42), (o + .20, -.10), (o - .20, -.10)], co, .14, .05, .08)
        uovo(o, .42, .33, .050, "cacao", .145, .052)
        if s < 0:
            viso(o, .22, .12, .060, z, guarda=(0, .016))
            anello(o, .72, .24, .040, oro, .04, .05, .32)
            for e in (-1, 1):
                for k in range(3):
                    pezzo(goccia(0, 0, .30 - .05 * k, .11, 180), "panna", .05, .025 + .004 * k, x=o + e * .33, y=.26 - .09 * k, gradi=(22 - 20 * k) if e > 0 else (158 + 20 * k))
        else:
            viso(o, .20, .12, .060, z, "crema", umore=0)
            for e in (-1, 1):
                segno([(o + e * .05, .27), (o + e * .19, .32)], .028, pittura("crema", 0), z)
            segno([(o + .19, .08), (o + .25, -.02)], .012, pittura("rosa", 0), z)
            uovo(o, .50, .48, .070, "marrone", .15, .06)
            pezzo([(o - .22, .52), (o + .22, .52), (o + .10, .86), (o - .10, .86)], "marrone", .14, .055, .020)
            asse(o, .57, .42, .06, "carminio", .145, .057, .01)
            pezzo(goccia(0, 0, .30, .10, 180), "verde", .03, .20, x=o + .14, y=.62, gradi=60)
    piatta("&", LOBSTER, 0, .22, .0, None, .34, pittura("carminio", 0))
    scritta("bordeaux", "ocra", SANCREEK, "Santi & Briganti", "caffè · cornetti · pasticciotti", x=0, w=2.70, y=-.56, h=.66, cn="crema")


@insegna("otranto_retro_sapore")
def f():
    """Ristorante: la radio di una volta che al posto della manopola ha un peperoncino, e trasmette solo ragù."""
    strada((3.2, 1.9))
    le = legno("medio")
    for s in (-1, 1):
        asse(s * .80, -.16, .18, .09, "nero", .10, .03, .02)
    z = asse(0, .32, 2.20, .92, le, .13, .04, .20)
    zs = asse(-.50, .34, .94, .66, "crema", .010, z - .002, .12)
    for k in range(7):
        asse(-.50, .58 - .08 * k, .80, .026, "ocra", .010, zs, .010)
    occhi(-.50, .44, .17, .085, zs + .012, (.016, 0))
    segno([(-.64, .22), (-.50, .15), (-.36, .22)], .034, pittura("bordeaux", 0), zs + .010)
    LUCI.append(pannello(rett(.84, .28, .05), acceso((1., .78, .40), .55), .008, z, x=.52, y=.52, smusso=.002))
    for k, t in enumerate(("ragù", "sugo", "pane")):
        piatta(t, OSWALD, .24 + .28 * k, .57, z + .008, None, .070, pittura("bordeaux", 0), peso=600)
        filo([(.24 + .28 * k, .44), (.24 + .28 * k, .50)], .006, "bordeaux", z + .009, True)
    asse(.42, .52, .016, .24, "carminio", .006, z + .010, .002)
    zm = disco(.76, .18, .13, "crema", .04, z)
    for k in range(10):
        g = 36 * k
        filo([(.76 + .11 * math.cos(math.radians(g)), .18 + .11 * math.sin(math.radians(g))), (.76 + .165 * math.cos(math.radians(g)), .18 + .165 * math.sin(math.radians(g)))], .007, "crema", z, True)
    molle([(.66, .24), (.74, .26), (.84, .16), (.90, .04), (.80, .08), (.68, .14)], "carminio", .05, zm)
    filo([(.68, .22), (.60, .28)], .016, "verde", zm + .03, True)
    for k in range(4):
        disco(.20 + .10 * k, .15, .036, metallo("ottone", .08, .1, .08), .03, z)
    filo([(.70, .78), (1.10, .93)], .014, metallo("acciaio"), .08, True)
    for u, v in ((-1.26, .62), (-1.30, .30), (1.28, .40)):
        filo([(u, v - .05), (u, v + .14), (u + .09, v + .10)], .014, "carminio", .04, True)
        uovo(u - .030, v - .05, .050, .036, "carminio", .04, .03, 20)
    scritta("petrolio", "giallo", LIMELIGHT, "Retro Sapore", "cucina salentina", x=0, w=2.60, y=-.57, h=.66, cn="crema")


@insegna("otranto_bianco")
def f():
    """Ristorante: il piatto bianco su tovaglia bianca sul muro bianco: lo trovi dalla macchia di sugo."""
    strada((3.2, 1.2))
    x = -1.0
    bi = pittura("bianco", 0, lucido=.3)
    asse(x, .01, .94, 1.02, bi, .04, .012, .03)
    for k in range(6):
        disco(x - .40 + .16 * k, -.49, .058, bi, .04, .010 + .002 * k)
    disco(x, .04, .36, pittura("bianco", 0, lucido=1.), .05, .055)
    z = disco(x, .04, .25, pittura("panna", 0, lucido=1.), .020, .098)
    viso(x, .09, .085, .048, z, "grigio")
    r = random.Random(3)
    m = molle([(x + .14, -.14), (x + .24, -.10), (x + .31, -.17), (x + .28, -.28), (x + .16, -.30), (x + .10, -.22)], pittura("carminio", 0, lucido=1.), .016, .104, .006)
    for u, v, q in ((.34, -.32, .030), (.38, -.20, .020), (.24, -.38, .024)):
        disco(x + u, v, q, pittura("carminio", 0, lucido=1.), .012, .052 if u > .3 else .060)
    ac = metallo("acciaio", .05, .1, .08)
    asse(x - .42, -.06, .030, .46, ac, .03, .055, .01)
    asse(x - .42, .22, .10, .030, ac, .03, .056, .01)
    for u in (-.038, 0, .038):
        asse(x - .42 + u, .30, .018, .16, ac, .03, .055, .005)
    scritta("bianco", "grigio", JOSEFINO, "Bianco", "cucina salentina", x=.72, w=1.50, y=0, h=.94, fm=JOSEFINO, cn="grigio", cm="carminio")


@insegna("otranto_condre")
def f():
    """Abbigliamento: i due calzini spaiati che si fanno il contropelo: uno a righe, l'altro a pallini, mai d'accordo."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x - .62, .80), (x, .74), (x + .62, .80)], .012, corda_(), .10)
    for s, c, c2 in ((-1, "azzurro", "giallo"), (1, "carminio", "crema")):
        o = x + s * .32
        z = duro([(o - .17, .66), (o + .17, .66), (o + .17, -.52), (o - .17, -.52)], c, .11, .04 + .003 * s, .06)
        uovo(o + s * .10, -.56, .22, .16, c, .11, .039 + .003 * s)
        uovo(o + s * .24, -.58, .085, .12, c2, .115, .039 + .003 * s)
        asse(o, .62, .37, .13, c2, .13, .038, .03)
        if s < 0:
            for v in (.02, -.13, -.28):
                asse(o, v, .335, .065, c2, .006, z - .001, .004)
        else:
            for u, v in ((-.08, .04), (.08, -.04), (-.06, -.14), (.09, -.22), (-.05, -.32)):
                disco(o + u, v, .036, c2, .006, z - .001, .002)
        viso(o, .34, .070, .048, z, "nero" if s < 0 else "crema", umore=-1, guarda=(-s * .016, 0), giu=.16)
        for e in (-1, 1):
            segno([(o + e * .03, .42), (o + e * .12, .455)], .022, pittura("nero" if s < 0 else "crema", 0), z)
        asse(o, .74, .050, .17, legno("chiaro"), .05, .17, .01)
    for g in (60, 90, 120):
        filo([(x + .05 * math.cos(math.radians(g)), .42 + .05 * math.sin(math.radians(g))), (x + .15 * math.cos(math.radians(g)), .44 + .16 * math.sin(math.radians(g)))], .014, "giallo", .05, True)
    scritta("nero", "giallo", KNEWAVE, "Contre", "moda donna · uomo", cn="giallo", cm="crema")


@insegna("otranto_holus")
def f():
    """Ristorante: l'occhio di Horus, che ha visto come fate la pasta al forno e non approva la besciamella."""
    strada((3.2, 1.9))
    x = -.90
    oro = metallo("oro", .05, .1, .06)
    te = pittura("petrolio", 0, lucido=.8)
    pezzo([(x + .60 * math.cos(math.radians(22.5 + 45 * k)), .0 + .84 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)], "sabbia", .05, .012, .014)
    z0 = .061
    molle([(x - .48, .18), (x - .20, .40), (x + .12, .40), (x + .50, .14), (x + .14, .02), (x - .20, .0)], "bianco", .05, z0)
    striscia([(x - .50, .18), (x - .22, .41), (x + .14, .41), (x + .52, .14)], .075, "notte", .07, z0 + .01)
    striscia([(x - .50, .18), (x - .20, .0), (x + .14, .01), (x + .52, .14)], .065, "notte", .07, z0 + .012)
    disco(x - .01, .21, .155, te, .05, z0 + .035)
    zp = disco(x - .01, .21, .085, "nero", .02, z0 + .08)
    disco(x + .03, .26, .028, "bianco", .006, zp, .002)
    striscia([(x - .48, .44), (x - .18, .64), (x + .18, .62), (x + .50, .40)], .095, oro, .07, z0 + .01)
    striscia([(x - .06, -.03), (x - .08, -.26), (x - .14, -.48)], .085, "notte", .07, z0 + .008, True)
    a = [(x + .14, -.02), (x + .10, -.24), (x + .20, -.44), (x + .36, -.46), (x + .40, -.32), (x + .28, -.28)]
    striscia(a, .070, oro, .07, z0 + .014)
    zpi = pezzo([(x - .44, -.44), (x + .20, -.44), (x + .14, -.64), (x - .38, -.64)], "terracotta", .10, z0 + .02, .016)
    for k in range(6):
        asse(x - .37 + .10 * k, -.43 + .012 * (k % 2), .085, .060, "giallo" if k % 2 else "arancio", .09, z0 + .028 + .002 * k, .012, (-1) ** k * 10)
    scritta("notte", "ocra", CINZEL, "Horus", "cucina salentina", fm=CINZEL, cn="giallo", cm="crema")


@insegna("otranto_il_panetdiere")
def f():
    """Panificio: il panettiere che inforna alle quattro: la pala, il cappello e gli occhi ancora mezzi chiusi."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        striscia([(x + s * .30, -.02), (x + s * .52, -.20), (x + s * (.46 if s > 0 else .30), (-.02 if s > 0 else -.40))], .14, "bianco", .09, .05)
    z = molle([(x - .32, .06), (x + .32, .06), (x + .42, -.36), (x + .36, -.80), (x - .36, -.80), (x - .42, -.36)], "bianco", .12, .05)
    duro([(x - .20, -.08), (x + .20, -.08), (x + .34, -.34), (x + .34, -.78), (x - .34, -.78), (x - .34, -.34)], "azzurro", .016, z - .008, .03)
    pezzo([(-.15, 0), (.15, 0)] + [(.15 * math.cos(math.radians(-g)), .18 * math.sin(math.radians(-g))) for g in range(12, 169, 12)], "blu", .012, z + .006, .003, x=x, y=-.40)
    zt = molle([(x - .22, .40), (x, .46), (x + .22, .40), (x + .22, .14), (x, -.04), (x - .22, .14)], "salmone", .12, .08)
    for s in (-1, 1):
        disco(x + s * .09, .29, .046, "bianco", .004, zt, .001)
        disco(x + s * .09, .275, .020, "nero", .004, zt + .003, .001)
        pezzo([(x + s * .09 + .050 * math.cos(math.radians(g)), .292 + .050 * math.sin(math.radians(g))) for g in range(0, 181, 15)], "cipria", .010, zt, .002)
    uovo(x, .20, .050, .045, "rosa", .05, zt - .006)
    molle([(x, .15), (x - .09, .17), (x - .19, .12), (x - .08, .09), (x, .115), (x + .08, .09), (x + .19, .12), (x + .09, .17)], "cacao", .03, zt, .008)
    uovo(x, .04, .035, .028, "bordeaux", .010, zt - .002)
    asse(x, .46, .46, .13, "bianco", .15, .07, .03)
    for k, (u, v, q) in enumerate(((-.19, .62, .13), (.19, .62, .13), (0, .68, .16))):
        disco(x + u, v, q, "bianco", .14, .066 + .003 * k)
    le = legno("chiaro")
    asse(x + .50, -.10, .050, 1.10, le, .05, .15, .02)
    duro([(x + .34, .34), (x + .64, .34), (x + .64, .66), (x + .58, .76), (x + .40, .76), (x + .34, .66)], le, .05, .151, .03)
    uovo(x + .49, .55, .13, .11, crosta(), .08, .195)
    for k in range(3):
        filo([(x + .43 + .05 * k, .50), (x + .47 + .05 * k, .60)], .011, "crema", .270, True)
    disco(x + .47, -.06, .070, "salmone", .08, .16)
    scritta("bordeaux", "ocra", LECKERLI, ("Il", "Panettiere"), "pane · friselle · pizzi", cn="crema", x=.80, w=1.28, legno=True)


@insegna("otranto_panaleo_calzature")
def f():
    """Calzature: il millepiedi alla prova scarpe: ne vuole quaranta, e tutte diverse."""
    strada((3.2, 1.9))
    c = ("verde", "limone")
    sc = ("carminio", "azzurro", "giallo", "viola", "arancio", "fucsia", "blu")
    P = [(-1.24 + .30 * k, .24 + .09 * math.sin(k * 1.1)) for k in range(8)]
    for k, (u, v) in enumerate(P[:-1]):
        for e in (0, 1):
            o = u - .07 + .15 * e
            filo([(o, v - .14), (o + .01, .0)], .022, "bosco", .05 + .01 * e, True)
            cc = sc[(2 * k + e) % 7]
            duro([(o - .06, .04), (o + .03, .04), (o + .05, -.03), (o + .13, -.06), (o + .13, -.12), (o - .06, -.12)], cc, .08, .06 + .012 * e, .025)
            asse(o + .035, -.13, .20, .025, "nero", .085, .06 + .012 * e, .006)
    for k, (u, v) in enumerate(P):
        q = .185 if k < 7 else .25
        z = disco(u, v + (.10 if k == 7 else 0), q, c[k % 2] if k < 7 else "verde", .13, .05 + .006 * k)
    u, v = P[7][0], P[7][1] + .10
    viso(u, v + .03, .095, .060, z)
    for s in (-1, 1):
        disco(u + s * .16, v - .07, .038, "rosa", .004, z, .001)
        filo([(u + s * .10, v + .20), (u + s * .18, v + .38)], .016, "bosco", .10)
        disco(u + s * .18, v + .40, .045, "carminio", .07, .07)
    asse(1.32, .12, .30, .18, "crema", .11, .03, .01)
    asse(1.32, .22, .33, .06, "carminio", .12, .03, .01)
    scritta("viola", "giallo", PAYTONE, "Panaleo Calzature", "scarpe · borse", x=0, w=2.70, y=-.55, h=.68, cn="crema")


@insegna("otranto_pundo_spesa")
def f():
    """Supermercato: il puntino sulla i che fa la spesa: tondo, rosso e col carrello più grande di lui."""
    strada((3.2, 1.9))
    x = -.90
    ac = metallo("acciaio", .05, .1, .08)
    for s in (-1, 1):
        filo([(x - .26 + s * .12, -.34), (x - .26 + s * (.20 if s > 0 else .24), -.68)], .034, "carminio", .05)
        uovo(x - .22 + s * .20, -.74, .13, .055, "bianco", .10, .045)
    z = disco(x - .26, .06, .36, pittura("carminio", 0, lucido=1.), .14, .05)
    viso(x - .22, .12, .12, .068, z, "crema", guarda=(.018, -.004))
    disco(x - .42, .28, .050, "rosa", .004, z - .003, .001)
    striscia([(x + .02, .0), (x + .14, -.10), (x + .20, .04)], .070, "carminio", .06, .16)
    filo([(x + .14, .10), (x + .24, .08), (x + .32, -.44), (x + .62, -.44)], .020, ac, .12, True)
    a = [(x + .22, .06), (x + .68, .06), (x + .60, -.34), (x + .30, -.34)]
    duro(a, "azzurro", .07, .05, .02)
    for k in range(4):
        filo([(x + .25 + .125 * k, .05), (x + .31 + .090 * k, -.33)], .010, ac, .125, True)
    for v in (.05, -.14, -.33):
        filo([(x + .22 + (.06 - v) * .20, v), (x + .68 - (.06 - v) * .20, v)], .010, ac, .126, True)
    for u in (.36, .58):
        disco(x + u, -.54, .055, "nero", .07, .09)
    uovo(x + .30, .20, .080, .20, crosta(), .07, .04, 12)
    asse(x + .46, .20, .14, .28, "bianco", .07, .045, .02)
    asse(x + .46, .18, .145, .09, "azzurro", .072, .045, .004)
    for g in (-22, 0, 22):
        pezzo(goccia(0, 0, .26, .09, 90), "verde", .05, .04, x=x + .61 + .03 * g / 22, y=.14, gradi=-g)
    disco(x + .38, .10, .070, "arancio", .07, .06)
    scritta("carminio", "crema", FREDOKA, ("Punto", "Spesa"), "spesa di tutti i giorni", cn="crema", x=.84, w=1.20)


@insegna("otranto_fodo_ottica_urso")
def f():
    """Ottica: l'orso fotografo cogli occhiali: la macchina l'ha scambiata per un vasetto di miele, ma scatta bene."""
    strada((3.2, 1.9))
    x = -.90
    ma = pittura("marrone", .02, lucido=.3)
    for s in (-1, 1):
        disco(x + s * .32, .66, .14, ma, .10, .04)
        disco(x + s * .32, .66, .075, "sabbia", .006, .137, .001)
        striscia([(x + s * .38, -.44), (x + s * .52, -.24), (x + s * .30, -.18)], .17, ma, .10, .12)
    molle([(x - .36, -.16), (x + .36, -.16), (x + .48, -.52), (x + .44, -.84), (x - .44, -.84), (x - .48, -.52)], ma, .11, .03)
    z = molle([(x - .40, .46), (x, .68), (x + .40, .46), (x + .42, .12), (x, -.10), (x - .42, .12)], ma, .14, .05)
    for s in (-1, 1):
        disco(x + s * .18, .36, .125, liscio((.82, .92, .96), .03, 1., 0), .010, z, .003)
        occhi(x + s * .18, .36, .0001, .058, z + .011, (0, -.012))
        anello(x + s * .18, .36, .145, .034, "carminio", .035, z)
    filo([(x - .05, .38), (x, .40), (x + .05, .38)], .016, "carminio", z + .02)
    uovo(x, .12, .17, .12, "sabbia", .06, z - .01)
    uovo(x, .18, .060, .042, "nero", .04, z + .045)
    segno([(x - .06, .07), (x, .045), (x + .06, .07)], .018, pittura("nero", 0), z + .050)
    zc = asse(x, -.38, .58, .36, "nero", .11, .16, .04)
    asse(x, -.255, .58, .09, metallo("acciaio", .05, .1, .08), .115, .16, .02)
    asse(x - .19, -.17, .12, .07, metallo("acciaio"), .08, .17, .01)
    zl = disco(x, -.41, .15, metallo("acciaio", .05, .1, .08), .05, zc)
    disco(x, -.41, .105, liscio((.10, .14, .30), .02, 1., 0), .012, zl, .004)
    disco(x + .04, -.37, .026, "bianco", .004, zl + .012, .001)
    LUCI.append(pannello(rett(.11, .055, .01), acceso((1., .95, .75), 1.2), .010, zc + .004, x=x + .19, y=-.255, smusso=.002))
    for s in (-1, 1):
        disco(x + s * .31, -.40, .085, ma, .09, .20)
    scritta("petrolio", "giallo", CHANGO, ("Foto Ottica", "Orso"), "occhiali · lenti", cn="crema", x=.80, w=1.28)


@insegna("otranto_da_biagiu")
def f():
    """Pescheria: Biagiu è uno scorfano col berretto di lana: brutto come il mare grosso, fresco come stamattina."""
    strada((3.2, 1.9))
    x = -.92
    sc = pittura("mattone", .02, lucido=.9)
    molle([(x - .36, .06), (x - .60, .30), (x - .54, .04), (x - .60, -.26)], "arancio", .07, .03)
    for k in range(6):
        pezzo([(-.05, 0), (.05, 0), (-.02, .26 - .025 * abs(k - 2))], "arancio", .05, .035, .010, x=x - .28 + .085 * k, y=.24 + .03 * (2.5 - abs(k - 2.5)), gradi=8)
    z = molle([(x - .42, .06), (x - .20, .30), (x + .20, .40), (x + .50, .24), (x + .56, -.06), (x + .34, -.34), (x - .10, -.34), (x - .38, -.10)], sc, .14, .05)
    for u, v, q in ((-.22, .12, .05), (-.08, .22, .036), (-.14, -.08, .042), (.02, -.22, .05), (-.26, -.04, .026)):
        disco(x + u, v, q, "bordeaux", .006, z - .003, .002)
    occhi(x + .30, .18, .11, .078, z, (.006, -.012))
    segno([(x + .10, -.06), (x + .26, -.14), (x + .42, -.14), (x + .54, -.04)], .032, pittura("nero", 0), z - .006)
    pezzo([(x + .24, -.13), (x + .30, -.145), (x + .27, -.07)], "bianco", .014, z - .002)
    pezzo([(x + .40, -.145), (x + .46, -.12), (x + .44, -.06)], "bianco", .014, z - .002)
    pezzo(goccia(0, 0, .34, .22, 180), "arancio", .06, z - .03, x=x + .02, y=-.06, gradi=210)
    molle([(x + .10, .36), (x + .48, .30), (x + .46, .50), (x + .34, .66), (x + .18, .62)], "blu", .14, .07)
    asse(x + .29, .345, .44, .10, "azzurro", .16, .065, .04, -9)
    disco(x + .28, .68, .070, "bianco", .11, .08)
    r = random.Random(1)
    for k in range(13):
        pezzo([(.07 * math.cos(math.radians(60 * j)), .06 * math.sin(math.radians(60 * j))) for j in range(6)], liscio((.84, .94, .98), .04, 1., 0), .07, .10 + .003 * k, .014, x=x - .54 + .088 * k, y=-.46 + .05 * (k % 2), gradi=r.uniform(0, 60))
    asse(x, -.68, 1.16, .34, legno("medio"), .12, .06, .02)
    for v in (-.60, -.76):
        filo([(x - .55, v), (x + .55, v)], .005, "cacao", .178, True)
    zf = asse(x + .02, -.68, .46, .18, "crema", .02, .175, .02, 3)
    piatta("fresco!", CAVEAT, x + .02, -.68, zf, .36, .12, pittura("carminio", 0), peso=700, gradi=3)
    scritta("blu", "crema", SHRIK, "Da Biagiu", "pesce fresco", cn="crema")


@insegna("otranto_nalada")
def f():
    """Rosticceria: l'arancino che nuota: cuffia, occhialini e il mare è una padella d'olio a centosettanta gradi."""
    strada((3.2, 1.9))
    x = -.90
    pa = pittura("nero", .03, lucido=.6)
    asse(x + .60, -.38, .30, .10, legno("scuro"), .07, .05, .04)
    z0 = molle([(x - .60, -.24), (x + .54, -.24), (x + .44, -.62), (x + .24, -.74), (x - .30, -.74), (x - .50, -.62)], pa, .13, .04)
    uovo(x - .03, -.24, .56, .085, "giallo", .15, .045)
    fr = crosta()
    z = molle([(x - .32, -.20), (x - .28, .16), (x - .10, .44), (x + .02, .50), (x + .14, .44), (x + .28, .16), (x + .30, -.20), (x, -.28)], fr, .14, .07)
    molle([(x - .20, .26), (x - .10, .46), (x + .02, .54), (x + .14, .46), (x + .24, .26), (x, .32)], "carminio", .05, z - .03)
    for s in (-1, 1):
        anello(x + .01 + s * .11, .12, .092, .030, "azzurro", .030, z)
        occhi(x + .01 + s * .11, .12, .0001, .056, z + .004, (0, 0))
    filo([(x - .20, .12), (x - .29, .14)], .014, "azzurro", z - .01, True)
    filo([(x + .22, .12), (x + .29, .14)], .014, "azzurro", z - .01, True)
    uovo(x + .01, -.08, .060, .045, "bordeaux", .006, z)
    striscia([(x + .26, .02), (x + .48, .22), (x + .60, .04)], .11, fr, .08, .06)
    striscia([(x - .26, -.04), (x - .46, -.10), (x - .52, -.20)], .11, fr, .08, .06)
    for u, v, q in ((-.44, .02, .045), (-.52, .18, .030), (.44, -.14, .050), (.36, -.20, .036), (-.34, -.20, .050), (-.40, .30, .022)):
        disco(x + u, v, q, "limone", .05, .17)
    for k in range(4):
        pezzo(goccia(0, 0, .18, .09, 90), "azzurro", .05, .03, x=x - .33 + .19 * k, y=-.83)
    for k in range(3):
        filo([(x - .30 + .28 * k, .62), (x - .26 + .28 * k, .70), (x - .30 + .28 * k, .78), (x - .26 + .28 * k, .86)], .014, "bianco", .03)
    scritta("arancio", "crema", PAYTONE, "Nalada", "pizze · rustici · panzerotti", cn="crema", cm="crema")


@insegna("otranto_otlanto_kids")
def f():
    """Abbigliamento: il castello di Otranto fatto coi cubi, e i merli sono cappellini messi ad asciugare."""
    strada((3.2, 1.9))
    c = ("carminio", "giallo", "azzurro", "verde", "viola", "arancio")
    k = 0
    Q = .27
    for u, n in ((-1.16, 3), (-.88, 2), (-.60, 2), (-.14, 2), (.14, 2), (.60, 2), (.88, 2), (1.16, 3)):
        for j in range(n):
            z = asse(u, -.03 + .28 * j, Q, Q, c[(k * 5 + j * 2) % 6], .13 + .002 * (k % 3), .04, .03)
            zz = asse(u, -.03 + .28 * j, Q * .76, Q * .76, "crema", .006, z - .001, .02)
            if (u, j) in ((-.60, 1), (.60, 1)):
                viso(u, .27, .050, .032, zz)
            elif k % 3 == 0:
                pezzo(stella(0, 0, 5, .080, .035), c[(k + 1) % 6], .006, zz, .001, x=u, y=-.03 + .28 * j)
            elif k % 3 == 1:
                pezzo(cuore(0, 0, .065), c[(k + 2) % 6], .006, zz, .001, x=u, y=-.03 + .28 * j)
            else:
                disco(u, -.03 + .28 * j, .060, c[(k + 3) % 6], .006, zz, .001)
            k += 1
    pezzo([(-.14, .38), (.14, .38), (.14, .44), (-.14, .44)], "carminio", .13, .05)
    for i, (u, v) in enumerate(((-1.16, .68), (-.74, .40), (0, .46), (.74, .40), (1.16, .68))):
        cc = c[(i * 2 + 1) % 6]
        pezzo([(u + .125 * math.cos(math.radians(g)), v + .13 * math.sin(math.radians(g))) for g in range(0, 181, 10)], cc, .12, .05, .018)
        asse(u + .11, v + .015, .20, .035, cc, .13, .05, .014)
        disco(u, v + .13, .024, "bianco", .08, .08)
    pezzo([(-.09, -.16), (.09, -.16)] + [(.09 * math.cos(math.radians(g)), .03 + .09 * math.sin(math.radians(g))) for g in range(0, 181, 12)], "cacao", .14, .10, .010)
    scritta("azzurro", "giallo", FREDOKA, "Otranto Kids", "moda bimbo", x=0, w=2.60, y=-.55, h=.68, cn="bianco", cm="crema")


@insegna("otranto_telence")
def f():
    """Rosticceria: il bruco peloso di mare? No: la stecca di rustici in fila indiana che va in spiaggia."""
    strada((3.2, 1.9))
    cr = crosta()
    Y = .28
    filo([(-1.46, -.14), (1.46, -.14)], .030, granuloso((.94, .80, .54), (.84, .66, .38), 30, .008, .95), .04, True)
    for k in range(5):
        u = -1.16 + .56 * k
        for s in (-1, 1):
            filo([(u + s * .09, .06), (u + s * .12 + .03 * (-1) ** k, -.08)], .022, "marrone", .06, True)
        z = disco(u, Y, .24, cr, .12, .05 + .002 * k)
        zz = disco(u, Y, .17, "giallo" if k % 2 else "sabbia", .020, z - .010, .008)
        viso(u, Y + .04, .065, .040, zz, guarda=(.010, 0), giu=.09)
        for j in range(12):
            g = 30 * j
            filo([(u + .185 * math.cos(math.radians(g)), Y + .185 * math.sin(math.radians(g))), (u + .225 * math.cos(math.radians(g)), Y + .225 * math.sin(math.radians(g)))], .007, "marrone", z, True)
        if k < 4:
            filo([(u + .22, Y - .06), (u + .28, Y - .10), (u + .34, Y - .06)], .020, "marrone", .08)
    u = -1.16
    uovo(u, Y + .22, .26, .045, "sabbia", .12, .07)
    pezzo([(u + .15 * math.cos(math.radians(g)), Y + .23 + .15 * math.sin(math.radians(g))) for g in range(0, 181, 10)], "sabbia", .12, .068)
    u = -.60
    anello(u, Y - .10, .29, .085, "carminio", .06, .15, .5)
    u = -.04
    for s in (-1, 1):
        uovo(u + s * .065, Y + .04, .058, .046, "nero", .016, .182)
    u = .52
    asse(u + .28, Y + .30, .025, .62, legno("chiaro"), .04, .03, .008)
    for k in range(6):
        pezzo([(u + .28, Y + .60)] + [(u + .28 + .28 * math.cos(math.radians(30 * k + 6 * j)), Y + .34 + .28 * math.sin(math.radians(30 * k + 6 * j))) for j in range(6)], "azzurro" if k % 2 else "bianco", .06, .05, .008)
    u = 1.08
    disco(u + .25, Y + .30, .11, "fucsia", .09, .10)
    disco(u + .25, Y + .30, .055, "giallo", .012, .187)
    scritta("bordeaux", "giallo", SHRIK, "Telence", "pizze · rustici · panzerotti", x=0, w=2.50, y=-.57, h=.66, cn="crema")


@insegna("otranto_frudda_piu")
def f():
    """Frutta e verdura: i più della matematica fatti di zucchine e carote: la somma dà sempre macedonia."""
    strada((3.2, 1.9))
    Y = .34
    me = pittura("carminio", 0, lucido=1.)
    z = molle([(-1.22, Y + .24), (-1.00, Y + .22), (-.78, Y + .24), (-.70, Y - .02), (-.84, Y - .30), (-1.00, Y - .28), (-1.16, Y - .30), (-1.30, Y - .02)], me, .14, .05)
    viso(-1.0, Y + .02, .11, .060, z)
    filo([(-1.0, Y + .20), (-.96, Y + .36)], .020, "marrone", .10, True)
    pezzo(goccia(0, 0, .22, .11, 180), "verde", .04, .09, x=-.88, y=Y + .36, gradi=16)
    for u, c, c2 in ((-.48, "verde", "limone"), (.52, "arancio", "giallo")):
        asse(u, Y, .36, .105, c, .09, .05, .05)
        asse(u, Y, .105, .36, c, .10, .052, .05)
        for e in (-1, 1):
            disco(u + e * .172, Y, .030, c2, .06, .055)
    ba = pittura("giallo", 0, lucido=.9)
    zb = molle([(-.18, Y + .34), (-.10, Y + .36), (-.02, Y + .06), (.12, Y - .12), (.28, Y - .20), (.22, Y - .30), (.02, Y - .28), (-.16, Y - .10), (-.22, Y + .14)], ba, .12, .05)
    pezzo([(-.18, Y + .34), (-.10, Y + .36), (-.11, Y + .44), (-.17, Y + .43)], "cacao", .10, .055, .012)
    occhi(-.07, Y + .02, .055, .042, zb, (.006, 0))
    segno([(-.09, Y - .11), (-.01, Y - .15), (.07, Y - .17)], .020, pittura("cacao", 0), zb - .004)
    k = 0
    for j, n in enumerate((4, 3, 2, 1)):
        for i in range(n):
            o = (1.02 - .135 * (n - 1) / 2 + .135 * i, Y + .18 - .125 * j)
            zu = disco(*o, .078, pittura("viola" if k % 3 else "bordeaux", 0, lucido=1.), .11, .05 + .003 * k)
            k += 1
    viso(1.02, Y + .08, .070, .042, .175, "crema", giu=.13)
    pezzo(goccia(0, 0, .28, .16, 180), "verde", .05, .07, x=1.04, y=Y + .32, gradi=20)
    scritta("bosco", "giallo", PAYTONE, "Frutta Più", "frutta · verdura", x=0, w=2.50, y=-.53, h=.70, cn="crema")


@insegna("otranto_clean_flesh")
def f():
    """Lavanderia: la molletta col naso all'insù che annusa il lenzuolo appena steso: sa di sole e di tramontana."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x - .62, .58), (x, .50), (x + .62, .56)], .013, corda_(), .09)
    zl = molle([(x - .56, .52), (x - .30, .48), (x - .06, .50), (x - .04, -.10), (x - .10, -.56), (x - .30, -.50), (x - .54, -.60), (x - .58, .0)], "bianco", .05, .03)
    for u in (-.44, -.28, -.16):
        segno([(x + u, .36), (x + u + .03, .0), (x + u - .01, -.44)], .014, pittura("celeste", 0), zl - .003)
    asse(x - .48, .56, .055, .17, "giallo", .06, .10, .01)
    asse(x - .14, .55, .055, .17, "carminio", .06, .10, .01)
    le = legno("chiaro")
    z = duro([(x + .14, .70), (x + .28, .70), (x + .30, .34), (x + .30, -.66), (x + .10, -.66), (x + .10, .34)], le, .12, .11, .03)
    duro([(x + .33, .70), (x + .45, .66), (x + .48, .30), (x + .52, -.60), (x + .36, -.64), (x + .32, .30)], le, .10, .09, .03)
    ac = metallo("acciaio", .05, .1, .08)
    for k in range(3):
        asse(x + .29, .42 - .045 * k, .40, .028, ac, .14, .10 + .001 * k, .01, -4)
    viso(x + .20, .16, .055, .040, z, guarda=(-.012, .004), giu=.20)
    pezzo(goccia(0, 0, .18, .10, 180), "rosa", .05, z, x=x + .17, y=.07, gradi=160)
    for k in range(3):
        filo([(x - .02 - .02 * k, .18 - .09 * k), (x + .03, .20 - .09 * k), (x + .07, .17 - .09 * k)], .010, "azzurro", .13)
    for u, v, q in ((-.50, -.72, .08), (-.34, -.78, .055), (-.20, -.70, .065), (.58, .20, .05), (.58, .04, .032)):
        zb = disco(x + u, v, q, liscio((.72, .88, .96), .02, 1., .1), .05, .04)
        disco(x + u - q * .3, v + q * .35, q * .2, "bianco", .004, zb, .001)
    scritta("azzurro", "bianco", FREDOKA, ("Clean", "& Fresh"), "lavanderia · stireria", cn="bianco", cm="crema")


@insegna("otranto_il_ghioddone")
def f():
    """Ristorante: il ghiottone è tutto bocca: un faccione che si è già mangiato mezza insegna."""
    strada((3.2, 1.9))
    x = -.90
    ve = pittura("arancio", 0, lucido=.8)
    for s in (-1, 1):
        asse(x + s * .22, -.74, .13, .20, ve, .10, .03, .04)
        uovo(x + s * .25, -.83, .15, .050, "bordeaux", .11, .035)
        striscia([(x + s * .48, .06), (x + s * .60, .18), (x + s * .56, .38)], .095, ve, .08, .04)
    z = molle([(x - .46, .50), (x, .74), (x + .46, .50), (x + .56, .0), (x + .44, -.50), (x, -.70), (x - .44, -.50), (x - .56, .0)], ve, .14, .04)
    occhi(x, .44, .15, .095, z, (.006, -.030))
    molle([(x - .42, .16), (x, .26), (x + .42, .16), (x + .40, -.22), (x + .20, -.46), (x - .20, -.46), (x - .40, -.22)], "nero", .010, z - .002, .003)
    molle([(x - .22, -.24), (x, -.17), (x + .22, -.24), (x + .14, -.43), (x - .14, -.43)], "carminio", .030, z + .004, .010)
    for k in range(5):
        u = -.28 + .14 * k
        duro([(x + u - .058, .195 + .02 * (1 - abs(k - 2) / 2)), (x + u + .058, .195 + .02 * (1 - abs(k - 2) / 2)), (x + u + .050, .08), (x + u - .050, .08)], "bianco", .030, z + .004, .015)
    uovo(x + .02, -.06, .23, .10, crosta(), .08, z + .02)
    uovo(x - .18, -.06, .045, .070, "crema", .06, z + .04)
    uovo(x + .22, -.06, .045, .070, "crema", .06, z + .04)
    asse(x + .56, .58, .030, .40, metallo("acciaio", .05, .1, .08), .04, .12, .01)
    for e in (-.04, 0, .04):
        asse(x + .56 + e, .80, .018, .12, metallo("acciaio", .05, .1, .08), .04, .12, .005)
    asse(x - .56, .60, .050, .44, metallo("acciaio", .05, .1, .08), .04, .12, .02)
    duro([(x - .28, -.56), (x + .28, -.56), (x + .18, -.76), (x, -.66), (x - .18, -.76)], "bianco", .04, z - .03, .02)
    zt = scritta("bordeaux", "giallo", ALFA, ("Il", "Ghiottone"), "cucina salentina", cn="crema", x=.80, w=1.28)


@insegna("otranto_bordelline")
def f():
    """Bar: il bicchiere in equilibrio sul filo del confine, con l'ombrellino, e la dogana che chiude un occhio."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        for k in range(6):
            asse(x + s * .56, -.76 + .22 * k, .11, .215, "carminio" if k % 2 else "bianco", .10, .03 + .001 * k, .01)
        disco(x + s * .56, .52, .075, metallo("oro", .06, .1, .08), .09, .035)
    filo([(x - .56, -.34), (x, -.44), (x + .56, -.34)], .020, corda_(), .09)
    ve = liscio((.86, .93, .94), .03, 1., 0)
    for s in (-1, 1):
        filo([(x + s * .09, -.20), (x + s * (.10 if s < 0 else .15), -.38)], .026, "nero", .11, True)
        uovo(x + s * (.10 if s < 0 else .15), -.41, .090, .035, "nero", .08, .10)
    z = pezzo([(x - .32, .46), (x + .26, .50), (x + .15, -.20), (x - .15, -.22)], ve, .12, .07, .022)
    pezzo([(x - .27, .26), (x + .21, .29), (x + .125, -.16), (x - .125, -.18)], liscio((.98, .46, .08), .05, 1., .2), .008, z, .002)
    viso(x - .03, .12, .090, .054, z + .008)
    disco(x - .26, .48, .135, "arancio", .05, .15)
    disco(x - .26, .48, .100, "giallo", .008, .197, .001)
    striscia([(x + .18, .08), (x + .34, .18), (x + .36, .34)], .055, ve, .05, .09)
    striscia([(x - .22, .02), (x - .36, .04), (x - .42, .16)], .055, ve, .05, .09)
    asse(x + .36, .52, .020, .50, legno("chiaro"), .03, .12, .005)
    for k in range(6):
        a0 = 30 * k
        pezzo([(x + .36, .66)] + [(x + .36 + .22 * math.cos(math.radians(a0 + 6 * j)), .66 + .20 * math.sin(math.radians(a0 + 6 * j))) for j in range(6)], "fucsia" if k % 2 else "giallo", .05, .11, .008)
    for k in range(4):
        asse(x - .33 + .22 * k, -.66, .12, .035, "giallo", .03, .02, .006)
    scritta("nero", "fucsia", AUDIO, "Borderline", "caffè · aperitivi", cn="crema", cm="giallo", x=.84, w=1.20)


costruisci_tutte()
