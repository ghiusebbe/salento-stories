"""Le insegne di Otranto, seconda parte (cinquantatreesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py, insegne_sagome.py e insegne_rapide.py (pezzi in una riga sola). Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403
from insegne_rapide import *  # noqa: E402,F403


@insegna("otranto_gammaliello")
def f():
    """Ristorante: il cammello cameriere: il piatto del giorno lo tiene sulla gobba, sotto la cloche."""
    strada((3.2, 1.9))
    x = -.90
    ca = pittura("ocra", .03, lucido=.3)
    for u in (-.38, -.20, .06, .24):
        asse(x + u, -.60, .10, .46, ca, .08, .03, .04)
        asse(x + u, -.81, .13, .06, "cacao", .09, .032, .02)
    filo([(x - .46, -.16), (x - .58, -.30), (x - .56, -.44)], .020, ca, .05)
    molle([(x - .48, -.18), (x - .28, .10), (x - .08, .20), (x + .14, .08), (x + .34, -.16), (x + .28, -.44), (x - .40, -.44)], ca, .12, .05)
    striscia([(x + .26, -.24), (x + .46, -.10), (x + .44, .30)], .16, ca, .10, .06)
    z = molle([(x + .32, .44), (x + .46, .50), (x + .62, .36), (x + .66, .24), (x + .52, .18), (x + .34, .26)], ca, .12, .07)
    uovo(x + .34, .50, .035, .075, ca, .07, .08, 20)
    occhi(x + .46, .39, .0001, .045, z, (.010, -.008))
    segno([(x + .54, .24), (x + .60, .23), (x + .65, .27)], .014, pittura("cacao", 0), z - .012)
    for s in (-1, 1):
        duro([(x + .43, .02), (x + .43 + s * .12, .09), (x + .43 + s * .12, -.05)], "carminio", .05, .16, .015)
    ac = metallo("acciaio", .05, .1, .08)
    pezzo([(x - .08 + .26 * math.cos(math.radians(g)), .24 + .25 * math.sin(math.radians(g))) for g in range(0, 181, 8)], ac, .11, .10)
    uovo(x - .08, .23, .34, .040, ac, .12, .10)
    disco(x - .08, .52, .040, ac, .07, .12)
    filo([(x - .20, .30), (x - .18, .38), (x - .12, .43)], .010, "bianco", .215)
    scritta("petrolio", "ocra", YESEVA, "Gammaliello", "cucina salentina")


@insegna("otranto_cobo_dei_mori")
def f():
    """Bar: la grotta coi tre pipistrelli a testa in su, per una volta, e il tesoro nel forziere è il caffè."""
    strada((3.2, 1.9))
    x = -.90
    pi = granuloso((.62, .52, .42), (.44, .36, .28), 10, .014, .95)
    duro([(x - .64, -.82), (x - .62, .14), (x - .46, .58), (x - .18, .82), (x + .20, .80), (x + .48, .54), (x + .62, .10), (x + .62, -.82)], pi, .09, .015, .05)
    z = molle([(x - .44, -.78), (x - .42, .10), (x - .20, .52), (x + .16, .54), (x + .42, .10), (x + .44, -.78)], "nero", .008, .104, .002)
    for u, v, q in ((-.20, .12, .052), (.12, .34, .044), (.22, .04, .040)):
        for s in (-1, 1):
            pezzo([(x + u + s * q * .8, v + q * .8), (x + u + s * q * 3.6, v + q * 1.6), (x + u + s * q * 3.2, v - q * .6), (x + u + s * q * 2.2, v + q * .1), (x + u + s * q * 1.3, v - q * 1.1)], "lilla", .03, z, .006)
            pezzo([(x + u + s * q * .3, v + q * 1.6), (x + u + s * q * 1.3, v + q * 2.6), (x + u + s * q * 1.4, v + q * 1.0)], "viola", .04, z, .006)
        zb = uovo(x + u, v, q * 1.7, q * 2.0, "viola", .06, z + .004)
        viso(x + u, v + q * .4, q * .72, q * .52, zb, "crema")
    le = legno("medio")
    zf = asse(x, -.60, .66, .34, le, .14, .10, .02)
    duro([(x - .33, -.36), (x + .33, -.36), (x + .27, -.14), (x - .27, -.14)], le, .10, .105, .04)
    for u in (-.25, .25):
        asse(x + u, -.60, .055, .35, metallo("ottone", .1, .1, .08), .145, .10, .01)
    asse(x, -.48, .12, .13, metallo("ottone", .1, .1, .08), .03, zf, .02)
    r = random.Random(6)
    for k in range(14):
        uovo(x - .26 + .040 * k, -.37 + r.uniform(-.02, .05), .052, .036, "marrone" if k % 2 else "cacao", .05, .18 + .001 * k, r.uniform(0, 180))
    for u, v in ((-.28, -.80), (.30, -.79), (.44, -.82)):
        uovo(x + u, v, .050, .034, "marrone", .05, .12, 30)
    scritta("nero", "ocra", SANCREEK, ("Covo", "dei Mori"), "caffè · aperitivi", legno=True, cn="crema")


@insegna("otranto_fotoglafia_bazar")
def f():
    """Foto: la lampada magica del bazar: il genio esce, ma prima di esaudirti vuole farti una foto."""
    strada((3.2, 1.9))
    x = -.90
    ot = metallo("ottone", .05, .1, .06)
    asse(x, -.80, .46, .08, ot, .12, .03, .03)
    asse(x, -.72, .14, .14, ot, .10, .03, .02)
    anello(x - .44, -.48, .15, .045, ot, .06, .03)
    striscia([(x + .22, -.52), (x + .44, -.50), (x + .60, -.32)], .12, ot, .09, .035)
    molle([(x - .40, -.42), (x, -.32), (x + .36, -.42), (x + .20, -.66), (x - .20, -.66)], ot, .14, .04)
    molle([(x + .58, -.30), (x + .40, -.14), (x + .10, -.20), (x - .10, -.04), (x + .24, .04), (x + .50, -.06)], "azzurro", .07, .05)
    molle([(x - .30, .30), (x + .30, .30), (x + .34, .06), (x + .10, -.10), (x - .16, -.08), (x - .34, .06)], "azzurro", .11, .06)
    z = molle([(x - .19, .64), (x, .70), (x + .19, .64), (x + .18, .40), (x, .28), (x - .18, .40)], "azzurro", .12, .08)
    molle([(x - .22, .62), (x + .22, .62), (x + .16, .82), (x, .88), (x - .16, .82)], "carminio", .13, .09)
    disco(x, .70, .045, metallo("oro"), .04, .21)
    occhi(x - .08, .54, .0001, .042, z, (.008, 0))
    for s in (-1, 1):
        striscia([(x + s * .30, .22), (x + s * .48, .28), (x + s * .24, .42)], .11, "azzurro", .08, .12)
    zc = asse(x + .10, .46, .32, .22, "nero", .09, .20, .03)
    zd = disco(x + .10, .45, .085, metallo("acciaio", .05, .1, .08), .04, zc)
    disco(x + .10, .45, .058, liscio((.10, .14, .24), .02, 1., 0), .006, zd, .002)
    asse(x + .02, .59, .09, .05, "nero", .08, .20, .01)
    LUCI.append(pannello(stella(0, 0, 8, .13, .05), acceso((1., .95, .70), 1.), .012, .03, x=x + .42, y=.72, smusso=.003))
    scritta("viola", "giallo", BERK, ("Fotografia", "& Bazar"), "foto · stampe", x=.78, w=1.32)


@insegna("otranto_canal_d_otlanto")
def f():
    """Regali: il pacco regalo che attraversa il canale a nuoto, con la cuffia di fiocco e gli occhialini."""
    strada((3.2, 1.9))
    x = -.90
    Y = -.10
    striscia([(x - .34, Y + .06), (x - .54, Y + .36), (x - .30, Y + .54)], .13, "salmone", .08, .03)
    z = asse(x, Y + .10, .66, .62, "carminio", .13, .05, .04, -10)
    pezzo(rett(.11, .625, .005), "giallo", .008, z, .002, x=x, y=Y + .10, gradi=-10)
    occhi(x + .02, Y + .24, .12, .070, z + .014, (.016, 0))
    for s in (-1, 1):
        anello(x + .02 + s * .12, Y + .24, .098, .030, "azzurro", .030, z + .010)
    filo([(x - .06, Y + .25), (x + .02, Y + .27), (x + .10, Y + .25)], .014, "azzurro", z + .03)
    uovo(x + .03, Y + .06, .075, .055, "nero", .006, z + .009)
    for s in (-1, 1):
        pezzo(spostata(raccorda(gi([(0, 0), (s * .26, .16), (s * .30, -.06)]), .03), x + .06, Y + .44), "giallo", .07, .09, .020)
    disco(x + .06, Y + .44, .065, "giallo", .09, .09)
    for j, (c, v) in enumerate((("blu", -.20), ("azzurro", -.36), ("petrolio", -.52))):
        p = [(x - .64 + .08 * k, Y + v + .045 * math.sin(k * 1.25 + j)) for k in range(17)]
        pezzo(curva(p, False, 4) + [(x + .64, Y + v - .20), (x - .64, Y + v - .20)], c, .05, .12 + .035 * j, .010)
    striscia([(x + .32, Y - .02), (x + .56, Y + .02), (x + .62, Y - .18)], .12, "salmone", .08, .10)
    for u, v, q in ((.50, .24, .04), (.58, .38, .03), (-.56, -.04, .035)):
        disco(x + u, Y + v, q, "bianco", .05, .03)
    scritta("blu", "giallo", SHRIK, ("Canal", "d'Otranto"), "idee regalo")


@insegna("otranto_la_carina_idrusa")
def f():
    """Ristorante: la triglia più carina del porto: rossetto, neo, ciglia lunghe e il velo di prezzemolo."""
    strada((3.2, 1.9))
    x = -.92
    ro = pittura("salmone", 0, lucido=1.)
    molle([(x - .34, .0), (x - .60, .32), (x - .46, .02), (x - .60, -.30)], "carminio", .07, .03)
    molle([(x - .14, .24), (x + .06, .54), (x + .24, .28)], "carminio", .06, .035)
    z = molle([(x - .44, .0), (x - .16, .26), (x + .18, .32), (x + .48, .12), (x + .52, -.06), (x + .22, -.30), (x - .16, -.26)], ro, .14, .05)
    for i in range(3):
        for j in range(3):
            segno([(x - .26 + .13 * i, .12 - .14 * j), (x - .21 + .13 * i, .05 - .14 * j), (x - .26 + .13 * i, -.02 - .14 * j)], .018, pittura("carminio", 0), z - .004)
    occhi(x + .28, .10, .0001, .085, z, (.018, .006))
    for k in range(3):
        filo([(x + .22 + .05 * k, .18), (x + .18 + .07 * k, .27)], .010, "nero", z + .006, True)
    for s in (-1, 1):
        pezzo(cuore(0, 0, .050), "carminio", .05, z - .05, x=x + .54, y=-.05 - .01 * s, gradi=90 if s > 0 else 80) if s > 0 else disco(x + .30, -.08, .050, "rosa", .004, z - .002, .001)
    disco(x + .42, -.14, .013, "nero", .004, z - .006, .001)
    for k, g in enumerate((70, 110, 150, 190)):
        pezzo(goccia(0, 0, .28, .12, 180), "verde" if k % 2 else "bosco", .04, .17 + .002 * k, x=x + .10 + .09 * math.cos(math.radians(g)), y=.32 + .09 * math.sin(math.radians(g)), gradi=g)
    for k in range(6):
        disco(x - .10 + .085 * k, -.34 - .035 * math.sin(math.pi * k / 5), .036, pittura("bianco", 0, lucido=1.), .06, .12)
    pezzo(goccia(0, 0, .20, .12, 90), "verde", .05, .16, x=x + .12, y=-.56, gradi=180)
    uovo(x, -.76, .62, .075, pittura("bianco", 0, lucido=1.), .11, .02)
    scritta("carminio", "crema", PARISIENNE, ("La Carina", "Idrusa"), "cucina salentina", cn="crema")


@insegna("otranto_gelato_natulale")
def f():
    """Gelateria: il gelato naturale per davvero: nasce dal vaso, mette le foglie e fiorisce a palline."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x, -.44), (x + .03, -.10), (x, .20)], .030, "verde", .05)
    filo([(x + .02, -.16), (x - .22, .06), (x - .34, .28)], .022, "verde", .05)
    filo([(x + .02, -.06), (x + .24, .06), (x + .36, .18)], .022, "verde", .05)
    for s, v, g in ((-1, -.30, 155), (1, -.26, 20), (1, .04, -12)):
        pezzo(goccia(0, 0, .30, .13, 180), "verde", .04, .06, x=x + s * .15, y=v, gradi=g)
    ci = granuloso((.92, .68, .36), (.80, .54, .24), 20, .004, .6)
    for u, v, q, c, e in ((0, .22, 1., "rosa", 1), (-.38, .30, .62, "menta", 0), (.42, .20, .62, "giallo", 0)):
        duro([(x + u - .15 * q, v + .16 * q), (x + u + .15 * q, v + .16 * q), (x + u + .02, v - .22 * q), (x + u - .02, v - .22 * q)], ci, .10, .07, .02)
        zz = disco(x + u, v + .28 * q, .20 * q, c, .13, .075)
        for k in range(5):
            disco(x + u + (-.16 + .08 * k) * q, v + .16 * q, .055 * q, c, .12, .08 + .001 * k)
        viso(x + u, v + .30 * q, .070 * q, .042 * q, zz)
    disco(x + .03, .72, .045, "carminio", .06, .12)
    te = pittura("terracotta", .05, lucido=.2)
    duro([(x - .32, -.46), (x + .32, -.46), (x + .23, -.82), (x - .23, -.82)], te, .13, .05, .02)
    asse(x, -.45, .74, .12, te, .15, .045, .02)
    for k in range(5):
        disco(x - .24 + .12 * k, -.63, .028, "crema", .005, .182, .001)
    scritta("menta", "bosco", LECKERLI, ("Gelato", "Naturale"), "gelati · spumoni", cn="bosco", c2="carminio", cm="bosco")


@insegna("otranto_junala")
def f():
    """Abbigliamento: la luna che si prova il vestito di stelle, appesa alla sua gruccia."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x, .74), (x, .84), (x + .06, .89), (x + .07, .82)], .013, metallo("acciaio"), .05)
    duro([(x - .30, .56), (x, .76), (x + .30, .56), (x + .30, .51), (x, .68), (x - .30, .51)], legno("medio"), .05, .03, .01)
    a = [(x + .04 + .40 * math.cos(math.radians(g)), .34 + .40 * math.sin(math.radians(g))) for g in range(50, 311, 8)]
    b = [(x + .17 + .30 * math.cos(math.radians(g)), .34 + .31 * math.sin(math.radians(g))) for g in range(296, 63, -8)]
    z = pezzo(a + b, "giallo", .12, .07, .022)
    occhi(x - .22, .42, .0001, .045, z, (.010, 0))
    segno([(x - .22, .22), (x - .16, .18), (x - .11, .20)], .018, pittura("carminio", 0), z)
    disco(x - .27, .28, .030, "arancio", .003, z, .001)
    zv = molle([(x - .16, .02), (x + .18, .04), (x + .28, -.24), (x + .54, -.70), (x + .20, -.80), (x, -.74), (x - .22, -.80), (x - .54, -.70), (x - .26, -.24)], "notte", .11, .05)
    asse(x + .01, -.10, .42, .07, metallo("oro", .06, .1, .08), .125, .05, .02)
    r = random.Random(3)
    for u, v, q in ((-.10, -.28, .05), (.14, -.34, .04), (-.24, -.52, .05), (.02, -.50, .06), (.28, -.56, .05), (-.12, -.68, .04), (.14, -.68, .045), (-.40, -.68, .035), (.42, -.70, .03)):
        pezzo(stella(0, 0, 5, q, q * .42), "giallo", .008, zv - .002, .002, x=x + u, y=v, gradi=r.uniform(0, 70))
    scritta("notte", "giallo", DAFOE, "Junala", "moda donna · uomo", cn="giallo", cm="crema")


@insegna("otranto_l_otrandina")
def f():
    """Abbigliamento: la bambolina di carta da ritagliare, con le linguette ai vestiti e le forbici già pronte."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, .0, 1.20, 1.74, "bianco", .03, .012, .02)
    b = x - .24
    for s in (-1, 1):
        asse(b + s * .08, -.54, .09, .42, "salmone", .03, .045, .03)
        asse(b + s * .10, -.76, .14, .07, "nero", .035, .045, .03)
        striscia([(b + s * .12, .18), (b + s * .27, -.04), (b + s * .22, -.18)], .075, "salmone", .03, .046)
    duro([(b - .15, .24), (b + .15, .24), (b + .11, .0), (b + .15, -.36), (b - .15, -.36), (b - .11, .0)], "bianco", .035, .047, .03)
    for v in (.14, .02, -.10):
        disco(b, v, .014, "rosa", .006, .084, .001)
    for s in (-1, 1):
        molle([(b, .76), (b + s * .18, .68), (b + s * .22, .40), (b + s * .12, .30)], "cacao", .03, .045)
    z = disco(b, .48, .17, "salmone", .04, .055)
    viso(b, .48, .070, .038, z, "carminio")
    molle([(b - .17, .54), (b, .68), (b + .17, .54), (b, .58)], "cacao", .02, z - .004, .005)
    d = x + .32
    for u, v, g in ((-.18, .58, 0), (.18, .58, 0), (-.20, .16, 90), (.20, .16, 90)):
        asse(d + u * .8, v, .075, .14, "panna", .012, .044, .01, g)
    duro([(d - .17, .52), (d - .07, .44), (d + .07, .44), (d + .17, .52), (d + .12, .14), (d + .25, -.30), (d - .25, -.30), (d - .12, .14)], "carminio", .03, .050, .02)
    for i in range(4):
        for j in range(2):
            disco(d - .14 + .09 * i, -.20 + .12 * j + .10 * (i in (1, 2)) * j, .020, "bianco", .004, .084, .001)
    asse(d, .12, .28, .05, "giallo", .034, .052, .01)
    ac = metallo("acciaio", .05, .1, .08)
    for s in (-1, 1):
        asse(d + s * .035, -.52, .032, .28, ac, .03, .06 + .006 * s, .01, s * 14)
        anello(d - s * .07, -.72, .065, .020, "azzurro", .03, .05)
    for k in range(7):
        asse(x + .03, .74 - .22 * k, .012, .11, "grigio", .003, .043, .003)
    scritta("fucsia", "crema", OLEO, "L'Otrantina", "moda donna · uomo", cn="crema", cm="crema")


@insegna("otranto_nirogi")
def f():
    """Regali: la gru di carta che porta un pacchetto appeso al becco: tutto piegato a mano."""
    strada((3.2, 1.9))
    x = -.90
    Y = .06
    for p, c, z in (([(-.10, -.10), (-.56, .62), (-.02, .20)], "carminio", .04), ([(-.02, .20), (-.56, .62), (-.30, .66)], "mattone", .045),
                    ([(.10, -.10), (.34, .74), (.02, .20)], "mattone", .05), ([(.02, .20), (.34, .74), (.10, .70)], "carminio", .055),
                    ([(-.16, .10), (.16, .10), (0, -.40)], "carminio", .075), ([(-.16, .10), (0, -.40), (-.34, -.10)], "bordeaux", .065),
                    ([(-.26, -.10), (-.62, .10), (-.10, -.26)], "mattone", .03), ([(.06, -.24), (.16, .10), (.46, .34), (.38, .10)], "mattone", .06),
                    ([(.46, .34), (.62, .16), (.38, .18)], "carminio", .07)):
        pezzo([(x + u, Y + v) for u, v in p], c, .030, z, .005)
    sagomato([poligono(18, .022)], .006, pittura("nero", 0), .105, .001, x + .455, Y + .245)
    filo([(x + .61, Y + .17), (x + .56, Y - .12)], .008, corda_(), .10, True)
    zp = asse(x + .54, Y - .28, .24, .24, "azzurro", .11, .05, .02, 6)
    asse(x + .54, Y - .28, .045, .245, "giallo", .006, zp, .004, 6)
    asse(x + .54, Y - .28, .245, .045, "giallo", .0065, zp, .004, 6)
    for s in (-1, 1):
        uovo(x + .55 + s * .055, Y - .13, .060, .032, "giallo", .05, .08, s * 24)
    for u, v in ((-.46, -.50), (-.20, -.66), (.12, -.62)):
        filo([(x + u - .10, Y + v), (x + u, Y + v + .04), (x + u + .10, Y + v)], .014, "bianco", .02)
    scritta("bianco", "carminio", JOSEFINO, "Nirogi", "idee regalo", cn="carminio", cm="nero")


@insegna("otranto_tower_o_clock_mininanie")
def f():
    """Regali: la torre che l'orologio non ce l'ha in cima: lo porta al polso, e lo guarda ogni minuto."""
    strada((3.2, 1.9))
    x = -.90
    pi = granuloso((.92, .80, .58), (.78, .64, .42), 14, .008, .9)
    z = duro([(x - .28, .52), (x + .28, .52), (x + .36, -.82), (x - .36, -.82)], pi, .13, .04, .02)
    asse(x, .56, .76, .13, pi, .15, .035, .02)
    for k in range(4):
        asse(x - .30 + .20 * k, .70, .12, .18, pi, .14, .036, .01)
    filo([(x + .24, .78), (x + .24, .92)], .010, "nero", .08, True)
    pezzo([(x + .25, .92), (x + .46, .86), (x + .25, .80)], "carminio", .03, .07)
    viso(x, .26, .12, .065, z, guarda=(-.018, -.028))
    pezzo([(x - .13, -.82), (x + .13, -.82)] + [(x + .13 * math.cos(math.radians(g)), -.52 + .13 * math.sin(math.radians(g))) for g in range(0, 181, 12)], "cacao", .012, z, .003)
    for u, v in ((-.18, -.18), (.20, -.30), (-.22, -.48), (.16, .02)):
        asse(x + u, v, .13, .050, "sabbia", .006, z, .01)
    striscia([(x + .32, .16), (x + .58, .0), (x + .40, -.20), (x + .02, -.16)], .14, pi, .09, .14)
    disco(x - .06, -.16, .095, pi, .10, .145)
    asse(x + .20, -.19, .12, .20, "bordeaux", .10, .145, .02, -6)
    zo = disco(x + .20, -.19, .125, metallo("oro", .05, .1, .08), .05, .22)
    zq = disco(x + .20, -.19, .095, "bianco", .006, zo, .002)
    filo([(x + .20, -.19), (x + .20, -.12)], .009, "nero", zq + .004, True)
    filo([(x + .20, -.19), (x + .255, -.19)], .009, "nero", zq + .004, True)
    striscia([(x - .32, .16), (x - .52, -.04), (x - .48, -.28)], .13, pi, .09, .05)
    scritta("bordeaux", "crema", SANCREEK, ("Tower", "O'Clock"), "idee regalo", cn="crema")


@insegna("otranto_oggetdistica")
def f():
    """Regali: la palla di vetro con dentro il castello: la agiti e invece della neve scende la sabbia."""
    strada((3.2, 1.9))
    x = -.90
    disco(x, .14, .62, liscio((.80, .90, .94), .03, 1., 0), .05, .015)
    z = disco(x, .14, .56, "azzurro", .008, .064, .002)
    sa = granuloso((.94, .78, .50), (.84, .64, .34), 30, .006, .95)
    pezzo([(x + .545 * math.cos(math.radians(g)), .14 + .545 * math.sin(math.radians(g))) for g in range(212, 329, 6)], sa, .06, z, .012)
    pi = granuloso((.92, .80, .58), (.78, .64, .42), 14, .006, .9)
    asse(x, .02, .50, .36, pi, .05, z + .002, .01)
    for u, h in ((-.26, .50), (.26, .44), (0, .58)):
        asse(x + u, -.14 + h / 2, .19, h, pi, .08, z + .003, .015)
        for k in range(3):
            asse(x + u - .065 + .065 * k, -.12 + h, .040, .07, pi, .08, z + .003, .006)
    pezzo([(x - .06, -.14), (x + .06, -.14)] + [(x + .06 * math.cos(math.radians(g)), .0 + .07 * math.sin(math.radians(g))) for g in range(0, 181, 15)], "cacao", .006, z + .083, .002)
    viso(x, .24, .045, .026, z + .083)
    r = random.Random(2)
    for k in range(26):
        g, q = r.uniform(0, 360), .50 * math.sqrt(r.random())
        disco(x + q * math.cos(math.radians(g)), .18 + q * .85 * math.sin(math.radians(g)), .014, "giallo", .02, .17 + .0003 * k)
    segno([(x - .46, .30), (x - .38, .48), (x - .24, .60)], .034, pittura("bianco", 0, lucido=1.), .16)
    duro([(x - .42, -.44), (x + .42, -.44), (x + .54, -.80), (x - .54, -.80)], "carminio", .14, .03, .04)
    zt = asse(x, -.62, .62, .18, metallo("ottone", .08, .1, .08), .012, .168, .02)
    piatta("saluti e sabbia", CAVEAT, x, -.62, zt, .54, .10, pittura("nero", 0), peso=700)
    scritta("petrolio", "giallo", CHANGO, "Oggettistica", "idee regalo", x=.78, w=1.32)


@insegna("otranto_maiolano")
def f():
    """Gioielleria: il maialino che l'anello al naso lo porta col brillante, e gli orecchini di ghianda d'oro."""
    strada((3.2, 1.9))
    x = -.90
    ro = pittura("rosa", 0, lucido=1.)
    oro = metallo("oro", .05, .1, .06)
    for s in (-1, 1):
        duro([(x + s * .16, .50), (x + s * .46, .78), (x + s * .48, .34)], ro, .09, .04, .06)
        duro([(x + s * .24, .50), (x + s * .41, .66), (x + s * .42, .42)], "salmone", .010, .128, .04)
        filo([(x + s * .46, .32), (x + s * .47, .20)], .008, oro, .10, True)
        pezzo(goccia(0, 0, .22, .13, 270), oro, .08, .07, x=x + s * .47, y=.04)
        uovo(x + s * .47, .12, .075, .035, "marrone", .09, .07)
    z = molle([(x - .36, .46), (x, .60), (x + .36, .46), (x + .46, .06), (x + .28, -.30), (x - .28, -.30), (x - .46, .06)], ro, .14, .05)
    occhi(x, .28, .18, .062, z, (0, -.012))
    for s in (-1, 1):
        for k in range(2):
            filo([(x + s * (.22 + .03 * k), .33), (x + s * (.25 + .05 * k), .39)], .008, "nero", z + .004, True)
        disco(x + s * .30, .08, .070, "salmone", .004, z - .003, .001)
    zn = uovo(x, .02, .21, .15, "salmone", .09, z - .01)
    for s in (-1, 1):
        uovo(x + s * .070, .03, .030, .050, "bordeaux", .005, zn, 0, .001)
    anello(x, -.22, .17, .034, oro, .045, zn - .02, 1.15)
    pezzo([(-.15, .06), (-.09, .13), (.09, .13), (.15, .06), (0, -.13)], liscio((.78, .92, .98), .02, 1., 0), .08, zn - .01, .022, x=x, y=-.47)
    segno([(x - .15, -.41), (x + .15, -.41)], .010, pittura("bianco", 0), zn + .071)
    for u, v in ((-.22, -.52), (.24, -.44), (.18, -.64)):
        pezzo(stella(0, 0, 4, .07, .018), "bianco", .02, .03, x=x + u, y=v)
    scritta("notte", "ocra", YESEVA, "Maiolano", "oro · argento", cn="giallo", cm="crema")


@insegna("otranto_remix_bijoox")
def f():
    """Gioielleria: il diamante dj, con le cuffie di perle e due anelli che girano sui piatti."""
    strada((3.2, 1.9))
    x = -.90
    di = liscio((.62, .84, .96), .02, 1., .05)
    z = pezzo([(x - .44, .40), (x - .24, .62), (x + .24, .62), (x + .44, .40), (x, -.20)], di, .12, .05, .020)
    for p, c in (([(-.42, .39), (-.14, .39), (-.02, -.14)], "azzurro"), ([(.42, .39), (.14, .39), (.02, -.14)], "azzurro"), ([(-.22, .60), (0, .60), (-.12, .41)], "celeste"), ([(.22, .60), (0, .60), (.12, .41)], "celeste")):
        pezzo([(x + u, v) for u, v in p], c, .005, z, .001)
    viso(x, .26, .090, .052, z + .005, "notte")
    for k in range(13):
        g = 8 + 164 * k / 12
        disco(x + .50 * math.cos(math.radians(g)), .42 + .40 * math.sin(math.radians(g)), .052, pittura("bianco", 0, lucido=1.), .08, .08)
    for s in (-1, 1):
        uovo(x + s * .48, .36, .095, .15, "fucsia", .13, .07)
        uovo(x + s * .48, .36, .050, .09, metallo("oro", .06, .1, .08), .04, .18)
    zc = duro([(x - .60, -.30), (x + .60, -.30), (x + .64, -.80), (x - .64, -.80)], "nero", .11, .03, .04)
    for s in (-1, 1):
        disco(x + s * .34, -.55, .195, "ardesia", .020, zc)
        anello(x + s * .34, -.55, .155, .045, metallo("oro" if s > 0 else "acciaio", .05, .1, .06), .030, zc + .018)
        disco(x + s * .34, -.55, .035, "carminio" if s < 0 else "verde", .035, zc + .018)
    for k, c in enumerate(("giallo", "verde", "fucsia")):
        asse(x, -.42 - .12 * k, .09, .05, c, .025, zc, .012)
    for u, v in ((-.58, .78), (.60, .74)):
        disco(x + u, v - .08, .040, "viola", .04, .03, .012)
        filo([(x + u + .035, v - .08), (x + u + .035, v + .07), (x + u + .09, v + .03)], .010, "viola", .05, True)
    scritta("viola", "fucsia", AUDIO, ("Remix", "Bijoux"), "oro · argento", c2="giallo", cn="crema")


@insegna("otranto_sofush")
def f():
    """Rosticceria: il pesce snob in monocolo e cilindro, che esce dal cartoccio solo per presentarsi."""
    strada((3.2, 1.9))
    x = -.90
    for k, u in enumerate((-.34, -.22, .24, .36)):
        asse(x + u, -.10 + .03 * (k % 2), .09, .46, "giallo", .07, .035 + .003 * k, .01, -u * 40)
    bl = pittura("petrolio", 0, lucido=1.)
    z = molle([(x - .20, -.30), (x - .28, .14), (x - .16, .46), (x, .56), (x + .16, .46), (x + .28, .14), (x + .20, -.30)], bl, .13, .05)
    for s in (-1, 1):
        pezzo(goccia(0, 0, .26, .14, 180), bl, .05, .05, x=x + s * .33, y=.10, gradi=20 if s > 0 else 160)
    molle([(x - .14, -.28), (x - .17, .0), (x, .08), (x + .17, .0), (x + .14, -.28)], "celeste", .008, z - .003, .002)
    viso(x, .30, .105, .056, z, umore=0, giu=.15, guarda=(0, -.012))
    anello(x + .105, .30, .085, .016, metallo("oro", .05, .1, .08), .02, z + .008)
    filo([(x + .19, .28), (x + .25, .10), (x + .20, -.08)], .006, metallo("oro"), z + .01)
    segno([(x - .17, .38), (x - .05, .385)], .022, pittura("nero", 0), z)
    uovo(x, .55, .30, .050, "nero", .13, .07)
    duro([(x - .18, .55), (x + .18, .55), (x + .20, .88), (x - .20, .88)], "nero", .12, .068, .03)
    asse(x, .61, .37, .07, "carminio", .125, .07, .01)
    for s in (-1, 1):
        duro([(x, -.06), (x + s * .13, .0), (x + s * .13, -.12)], "carminio", .04, z, .012)
    ct = pittura("panna", .04, lucido=.1)
    zc = pezzo([(x - .50, -.16), (x - .26, -.24), (x, -.20), (x + .26, -.24), (x + .50, -.16), (x + .06, -.86), (x - .06, -.86)], ct, .05, .17, .012)
    for k in range(5):
        asse(x, -.34 - .09 * k, .58 - .13 * k, .016, "grigio", .003, zc, .003)
    scritta("bianco", "petrolio", PLAYBALL, "So Fish", "pizze · rustici · panzerotti", cn="petrolio", cm="carminio")


@insegna("otranto_sumner")
def f():
    """Borse: la sporta di paglia da spiaggia: dentro c'è finita tutta l'estate, sole compreso."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(9):
        g = 10 + 20 * k
        pezzo([(0, .05), (.17, 0), (0, -.05)], "arancio", .04, .025, x=x - .10 + .32 * math.cos(math.radians(g)), y=.26 + .32 * math.sin(math.radians(g)), gradi=g)
    zs = disco(x - .10, .26, .30, "giallo", .09, .035)
    for s in (-1, 1):
        uovo(x - .10 + s * .10, .34, .085, .060, "nero", .020, zs)
    filo([(x - .14, .35), (x - .06, .35)], .010, "nero", zs + .01, True)
    segno([(x - .18, .20), (x - .10, .16), (x - .02, .20)], .020, pittura("carminio", 0), zs)
    duro([(x + .24, .58), (x + .36, .62), (x + .46, .10), (x + .32, .06)], "azzurro", .08, .04, .05)
    asse(x + .31, .63, .09, .09, "bianco", .07, .045, .02, -14)
    anello(x, .02, .44, .055, "mattone", .05, .05, 1.15)
    pa = granuloso((.92, .74, .42), (.78, .58, .28), 16, .012, .95)
    z = duro([(x - .54, .06), (x + .54, .06), (x + .44, -.76), (x - .44, -.76)], pa, .13, .07, .06)
    for j in range(6):
        w = .50 - .018 * j
        filo([(x - w + w * 2 * k / 16, -.06 - .125 * j + .016 * (-1) ** (k + j)) for k in range(17)], .010, "ocra", z)
    asse(x, .05, 1.12, .10, "fucsia", .15, .065, .02)
    for k in range(9):
        disco(x - .48 + .12 * k, -.02, .034, ("fucsia", "giallo", "azzurro")[k % 3], .05, z + .01)
    pezzo(stella(0, 0, 5, .15, .08), "arancio", .05, z, .018, x=x + .22, y=-.44, gradi=12)
    scritta("arancio", "crema", PAYTONE, "Summer", "borse · accessori", cn="crema", cm="crema")


@insegna("otranto_idlo")
def f():
    """Caffè: l'idrante rosso che quando si apre non spegne niente: accende, perché butta caffè."""
    strada((3.2, 1.9))
    x = -.98
    ro = pittura("carminio", 0, lucido=.9)
    asse(x, -.80, .62, .10, ro, .14, .03, .03)
    z = asse(x, -.26, .42, 1.04, ro, .13, .04, .04)
    asse(x, .24, .58, .10, ro, .15, .035, .03)
    pezzo([(x + .25 * math.cos(math.radians(g)), .28 + .28 * math.sin(math.radians(g))) for g in range(0, 181, 8)], ro, .13, .04)
    asse(x, .62, .12, .14, metallo("ottone", .08, .1, .08), .09, .06, .02)
    viso(x, .06, .10, .056, z)
    zd = disco(x, -.34, .15, metallo("ottone", .08, .1, .08), .05, z)
    pezzo(poligono(5, .06), ro, .05, zd, x=x, y=-.34)
    asse(x - .29, -.10, .16, .22, metallo("ottone", .08, .1, .08), .11, .05, .03)
    asse(x + .29, -.10, .16, .22, metallo("ottone", .08, .1, .08), .11, .05, .03)
    for k, (c, r_) in enumerate((("cacao", .17), ("marrone", .09))):
        striscia([(x + .36, -.10), (x + .58, -.08), (x + .72, -.26), (x + .74, -.52)], r_, c, .07 + .012 * k, .05)
    tazza(x + .74, -.62, .18, "bianco", .09, manico=1)
    uovo(x + .74, -.80, .28, .040, "bianco", .09, .05)
    for u, v, q in ((.60, .08, .035), (.76, .02, .028), (.90, -.14, .032)):
        pezzo(goccia(0, 0, q * 2.4, q * 1.3, 90), "marrone", .04, .04, x=x + u, y=v)
    scritta("azzurro", "bianco", BOWLBY, "Idro", "caffè · cornetti · pasticciotti", x=.82, w=1.22, cn="bianco", cm="crema")


@insegna("otranto_sdop_art")
def f():
    """Borse: il cartello dello stop che l'hanno preso i pittori: ci hanno messo il manico e adesso è una borsa."""
    strada((3.2, 1.9))
    x = -.90
    anello(x, .46, .28, .055, "nero", .07, .03, 1.25)
    b = [(x + .62 * math.cos(math.radians(22.5 + 45 * k)), -.20 + .62 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    c = [(x + .56 * math.cos(math.radians(22.5 + 45 * k)), -.20 + .56 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    z = pezzo(b, "bianco", .12, .04, .020)
    zz = pezzo(c, "carminio", .008, z, .002)
    piatta("STOP", OSWALD, x, -.16, zz, .84, .34, pittura("bianco", 0), peso=700)
    r = random.Random(9)
    for u, v, q, cc in ((-.36, .18, .11, "giallo"), (.34, -.46, .13, "azzurro"), (-.26, -.56, .10, "verde"), (.34, .16, .09, "viola")):
        disco(x + u, v, q, cc, .012, zz, .004)
        for k in range(6):
            g = 60 * k + r.uniform(-20, 20)
            d = q * r.uniform(1.25, 1.5)
            disco(x + u + d * math.cos(math.radians(g)), v + d * math.sin(math.radians(g)), q * r.uniform(.14, .26), cc, .010, zz, .003)
        striscia([(x + u, v), (x + u + .01, v - q * 1.9)], q * .36, cc, .011, zz, True)
    oro = metallo("oro", .06, .1, .08)
    for s in (-1, 1):
        asse(x + s * .25, .36, .11, .10, oro, .15, .04, .02)
    asse(x + .46, .36, .050, .56, legno("chiaro"), .06, .16, .02, -38)
    pezzo(goccia(0, 0, .20, .10, 90), "giallo", .07, .155, x=x + .27, y=.13, gradi=142)
    scritta("nero", "carminio", KNEWAVE, "Stop Art", "borse · accessori", cn="giallo")


@insegna("otranto_da_selgio")
def f():
    """Ristorante: la foca cameriere, che il vassoio lo porta sul naso e non è mai caduto niente. Quasi."""
    strada((3.2, 1.9))
    x = -.90
    gr = pittura("ardesia", 0, lucido=1.)
    molle([(x - .40, -.60), (x - .66, -.50), (x - .62, -.66), (x - .66, -.82), (x - .36, -.74)], gr, .08, .03)
    z = molle([(x - .46, -.64), (x - .20, -.40), (x - .10, .04), (x + .04, .34), (x + .22, .42), (x + .34, .30), (x + .36, -.10), (x + .36, -.52), (x + .24, -.78), (x - .30, -.80)], gr, .13, .04)
    molle([(x + .10, .04), (x + .28, .06), (x + .30, -.40), (x + .16, -.66), (x + .02, -.50)], "grigio", .008, z - .003, .002)
    molle([(x + .0, -.40), (x - .14, -.70), (x - .02, -.82), (x + .12, -.56)], gr, .06, z - .03)
    occhi(x + .14, .26, .070, .042, z, (.006, .010))
    uovo(x + .24, .42, .085, .070, gr, .11, .07)
    disco(x + .26, .49, .042, "nero", .07, .12)
    for s in (-1, 1):
        for k in range(2):
            filo([(x + .24 + s * .05, .41), (x + .24 + s * .22, .39 - .05 * k)], .006, "nero", .185, True)
        duro([(x + .17, .07), (x + .17 + s * .13, .14), (x + .17 + s * .13, .0)], "carminio", .05, z, .015)
    ac = metallo("acciaio", .05, .1, .08)
    uovo(x + .24, .56, .40, .038, ac, .12, .08, -5)
    zp = disco(x + .10, .70, .115, "carminio", .10, .09)
    viso(x + .10, .70, .040, .026, zp, "crema", umore=0)
    pezzo(stella(0, 0, 5, .07, .03), "verde", .02, .18, x=x + .10, y=.81)
    uovo(x + .36, .65, .13, .075, crosta(), .09, .09, -5)
    pezzo(goccia(0, 0, .20, .10, 180), "verde", .05, .05, x=x - .30, y=.06, gradi=200)
    scritta("petrolio", "crema", LILITA, "Da Selgio", "cucina salentina")


@insegna("otranto_o_di_otlanto")
def f():
    """Calzature: la O di Otranto che si è messa gli scarponcini e se ne va, a bocca aperta, a fare due passi."""
    strada((3.2, 1.9))
    x = -.90
    bl = pittura("azzurro", 0, lucido=.9)
    for s, g in ((-1, -18), (1, 20)):
        striscia([(x + s * .18, -.34), (x + s * .26, -.60)], .10, bl, .08, .03)
        u = x + s * .28 + .05
        duro([(u - .14, -.52), (u + .02, -.52), (u + .05, -.64), (u + .20, -.68), (u + .20, -.78), (u - .14, -.78)], "marrone", .12, .04 + .002 * s, .04)
        asse(u + .03, -.80, .36, .06, "nero", .13, .038 + .002 * s, .02)
        for k in range(2):
            filo([(u - .02 + .03 * k, -.57 - .06 * k), (u + .06 + .03 * k, -.55 - .06 * k)], .009, "giallo", .165, True)
    o, w = ovale(.46, .56, 60), ovale(.19, .25, 50)
    sagomato([spostata(o, x, .20), spostata(w, x, .10)[::-1]], .13, bl, .05, .045)
    uovo(x, .10, .195, .255, "bordeaux", .03, .04)
    uovo(x, -.04, .12, .08, "carminio", .04, .065)
    occhi(x, .52, .15, .080, .180, (.020, .010))
    for s in (-1, 1):
        segno([(x + s * .09, .645), (x + s * .17, .665), (x + s * .25, .63)], .024, pittura("notte", 0), .178)
        striscia([(x + s * .42, .18), (x + s * .58, .06 + .12 * s), (x + s * .54, .20 + .22 * s)], .10, bl, .08, .03)
    for v, l in ((-.30, .16), (-.48, .12)):
        filo([(x - .62, v), (x - .62 + l, v)], .014, "bianco", .02, True)
    scritta("bianco", "azzurro", CHANGO, ("O", "di Otranto"), "scarpe · borse", cn="azzurro", c2="carminio", cm="marrone")


@insegna("otranto_raggiandi")
def f():
    """Abbigliamento: il sole che al posto dei raggi ha le cravatte: dodici, una per ogni ora di luce."""
    strada((3.2, 1.9))
    x = -.90
    c = ("carminio", "azzurro", "verde", "viola", "arancio", "petrolio")
    for k in range(12):
        g = 30 * k + 15
        a = pezzo([(0, .040), (.06, .026), (.22, .062), (.29, 0), (.22, -.062), (.06, -.026), (0, -.040)], c[k % 6], .05, .03 + .002 * k, .010, x=x + .33 * math.cos(math.radians(g)), y=.02 + .33 * math.sin(math.radians(g)), gradi=g)
        for j in range(2):
            d = .33 + .13 + .065 * j
            pezzo(rett(.022, .070 + .016 * j, .002), "crema", .004, a - .001, .001, x=x + d * math.cos(math.radians(g)), y=.02 + d * math.sin(math.radians(g)), gradi=g + 24)
    z = disco(x, .02, .345, "giallo", .14, .05)
    viso(x, .07, .125, .062, z)
    for s in (-1, 1):
        disco(x + s * .21, -.05, .050, "arancio", .004, z, .001)
        duro([(x, -.25), (x + s * .17, -.16), (x + s * .17, -.34)], "nero", .06, z - .02, .020)
    disco(x, -.25, .044, "nero", .07, z - .02)
    scritta("bordeaux", "giallo", PAYTONE, "Raggianti", "moda donna · uomo", cn="giallo", cm="crema", x=.76, w=1.34)


@insegna("otranto_fisoddi")
def f():
    """Gelateria: il ghiacciolo doppio che non si vuole spezzare: si tengono per mano e ti guardano male."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("chiaro")
    for s, c, c2 in ((-1, "carminio", "fucsia"), (1, "verde", "limone")):
        o = x + s * .25
        asse(o, -.62, .11, .46, le, .05, .05, .05)
        z = duro([(o - .22, .58), (o - .12, .78), (o + .12, .78), (o + .22, .58), (o + .22, -.42), (o - .22, -.42)], c, .13, .04 + .002 * s, .07)
        duro([(o - .22, .46), (o - .22, .60), (o - .12, .78), (o + .12, .78), (o + .22, .60), (o + .22, .46), (o + .11, .36), (o, .46), (o - .11, .36)], c2, .020, z - .010, .03)
        occhi(o, .16, .085, .058, z, (-s * .012, -.006))
        for e in (-1, 1):
            segno([(o + e * .04, .225), (o + e * .15, .27)], .024, pittura("nero", 0), z)
        segno([(o - .06, -.01), (o, .01), (o + .06, -.01)], .020, pittura("nero", 0), z)
        striscia([(o - s * .14, -.16), (x, -.24)], .085, c, .05, z - .01)
    disco(x, -.24, .070, "crema", .07, z - .01)
    for u, v in ((-.42, -.56), (.44, -.52), (-.40, -.74)):
        pezzo(goccia(0, 0, .12, .060, 90), "carminio" if u < 0 else "verde", .04, .03, x=x + u, y=v)
    scritta("crema", "carminio", FREDOKA, "Fisoddi", "gelati · spumoni", cn="carminio", cm="bosco")


@insegna("otranto_ai_basdioni")
def f():
    """Ristorante: il cannone dei bastioni spara polpette: la guerra è finita, adesso si mangia."""
    strada((3.2, 1.5))
    x = -.96
    pi = granuloso((.92, .80, .58), (.78, .64, .42), 14, .008, .9)
    duro([(x - .50, -.26), (x + .50, -.26), (x + .58, -.68), (x - .58, -.68)], pi, .12, .02, .02)
    for k in range(4):
        asse(x - .42 + .28 * k, -.22, .17, .16, pi, .13, .02, .01)
    for j in range(2):
        for k in range(4):
            asse(x - .40 + .26 * k + .10 * j, -.40 - .15 * j, .19, .09, "sabbia", .008, .140, .01)
    fe = pittura("nero", .02, lucido=.7)
    z = pezzo(raccorda(gi([(-.34, .15), (.34, .11), (.36, .15), (.44, .15), (.44, -.15), (.36, -.15), (.34, -.11), (-.34, -.15), (-.42, 0)]), .03), fe, .13, .06, .024, x=x - .10, y=.12, gradi=24)
    viso(x - .22, .10, .070, .044, z, "crema")
    filo([(x - .48, -.02), (x - .58, .06), (x - .54, .16)], .012, corda_(), .10)
    disco(x - .54, .18, .040, "arancio", .04, .09)
    zr = disco(x - .14, -.12, .16, legno("medio"), .07, .17)
    anello(x - .14, -.12, .16, .035, "cacao", .02, zr - .006)
    disco(x - .14, -.12, .040, "cacao", .03, zr)
    po = granuloso((.56, .32, .16), (.40, .20, .10), 10, .010, .7)
    for u, v, q in ((.46, .40, .105), (.66, .58, .085)):
        zz = disco(x + u, v, q, po, .10, .05)
        viso(x + u, v + .01, q * .38, q * .24, zz, "crema")
    for u, v, q in ((.34, .22, .07), (.28, .38, .05), (.46, .22, .05)):
        disco(x + u, v, q, "bianco", .05, .03)
    scritta("bordeaux", "ocra", CINZEL, ("Ai", "Bastioni"), "cucina salentina", y=0, x=.80, w=1.28, fm=CINZEL, cn="crema")


@insegna("otranto_la_guglia")
def f():
    """Bar: lo shaker che si crede cattedrale: rosone di fetta d'arancia, portale e guglia in cima."""
    strada((3.2, 1.9))
    x = -.90
    ac = metallo("acciaio", .05, .1, .08)
    z = duro([(x - .30, .16), (x + .30, .16), (x + .25, -.80), (x - .25, -.80)], ac, .13, .05, .03)
    asse(x, .18, .68, .08, ac, .15, .045, .02)
    duro([(x - .28, .22), (x + .28, .22), (x + .14, .46), (x - .14, .46)], ac, .13, .05, .02)
    pezzo([(x - .12, .46), (x + .12, .46), (x, .92)], ac, .11, .055, .016)
    for s in (-1, 1):
        asse(x + s * .42, -.42, .13, .76, ac, .10, .04, .02)
        pezzo([(x + s * .42 - .08, -.06), (x + s * .42 + .08, -.06), (x + s * .42, .24)], ac, .10, .042, .014)
        filo([(x + s * .30, -.02), (x + s * .42, -.10)], .020, ac, .08, True)
    zo = disco(x, -.10, .19, "arancio", .030, z)
    zz = disco(x, -.10, .165, "crema", .006, zo - .002, .001)
    for k in range(8):
        g = 45 * k
        duro([(x + .03 * math.cos(math.radians(g)), -.10 + .03 * math.sin(math.radians(g))), (x + .15 * math.cos(math.radians(g - 17)), -.10 + .15 * math.sin(math.radians(g - 17))), (x + .15 * math.cos(math.radians(g + 17)), -.10 + .15 * math.sin(math.radians(g + 17)))], "arancio", .006, zz, .010, .001)
    pezzo([(x - .12, -.78), (x + .12, -.78)] + [(x + .12 * math.cos(math.radians(g)), -.52 + .12 * math.sin(math.radians(g))) for g in range(0, 181, 12)], "bordeaux", .014, z, .003)
    occhi(x, .33, .070, .044, .180, (0, -.008))
    for u, v in ((-.24, .72), (.26, .70), (.40, .50)):
        pezzo(stella(0, 0, 4, .07, .018), "giallo", .02, .02, x=x + u, y=v)
    scritta("viola", "crema", CINZEL, "La Guglia", "caffè · aperitivi", fm=JOSEFINO, cn="crema")


@insegna("otranto_gio_beachweer")
def f():
    """Calzature: la ciabatta in vacanza: occhiali scuri, abbronzatura a righe e la stuoia sotto la schiena."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(7):
        asse(x, -.72 + .24 * k, 1.20, .23, ("giallo", "bianco", "fucsia", "bianco")[k % 4], .025, .012, .01)
    for k in range(9):
        for v in (-.88, .88):
            asse(x - .54 + .135 * k, v, .018, .09, "giallo", .012, .012, .006)
    m = lambda p: [(x + a * .97 + b * .24, a * -.24 + b * .97) for a, b in p]
    a = m([(-.20, .66), (0, .74), (.22, .62), (.25, .30), (.16, -.10), (.19, -.50), (.0, -.70), (-.19, -.50), (-.15, -.10), (-.26, .30)])
    molle(a, "nero", .05, .04)
    z = molle([(x + (u - x) * .93, v * .93) for u, v in a], "azzurro", .06, .08, .020)
    for v in (-.18, -.30):
        striscia(m([(-.12, v), (.13, v)]), .035, "celeste", .004, z, True)
    o = m([(0, .40)])[0]
    for s in (-1, 1):
        filo([o] + m([(s * .15, .24), (s * .21, .02)]), .038, "carminio", z + .04)
    filo([m([(0, .44)])[0], o], .034, "carminio", z + .035, True)
    for s in (-1, 1):
        uovo(*m([(s * .10, -.02 + .0)])[0], .080, .058, "nero", .030, z + .01, -14)
    filo(m([(-.05, -.01), (.05, -.01)]), .010, "nero", z + .03, True)
    segno(m([(-.08, -.42), (0, -.47), (.08, -.42)]), .022, pittura("bordeaux", 0), z)
    zc = disco(x + .46, -.58, .10, "arancio", .07, .04)
    filo([(x + .46, -.52), (x + .52, -.36)], .010, "bianco", .11, True)
    pezzo(stella(0, 0, 5, .12, .06), "arancio", .04, .04, x=x - .44, y=-.60, gradi=10)
    scritta("petrolio", "giallo", KNEWAVE, ("Giò", "Beachwear"), "scarpe · borse", x=.76, w=1.34)


@insegna("otranto_santamalea")
def f():
    """Bar: la medusa santa, che l'aureola ce l'ha e coi tentacoli serve da bere a tutti senza pungere nessuno."""
    strada((3.2, 1.9))
    x = -.90
    anello(x, .80, .25, .035, metallo("oro", .06, .1, .08), .035, .05, .32)
    ce = pittura("lilla", 0, lucido=1.)
    for k, u in enumerate((-.24, -.12, 0, .12, .24)):
        striscia([(x + u, .08), (x + u - .05, -.16), (x + u + .05, -.38), (x + u - .03, -.62 - .05 * (k % 2))], .065, "viola" if k % 2 else ce, .06, .03 + .002 * k)
    z = molle([(x - .46, .14), (x - .38, .46), (x, .66), (x + .38, .46), (x + .46, .14), (x + .22, .06), (x, .10), (x - .22, .06)], ce, .14, .05)
    for k in range(7):
        disco(x - .39 + .13 * k, .09, .060, "viola", .12, .07 + .001 * k)
    viso(x, .32, .14, .066, z, giu=.14)
    for s in (-1, 1):
        disco(x + s * .26, .24, .046, "rosa", .004, z, .001)
        striscia([(x + s * .34, .08), (x + s * .46, -.12), (x + s * .48, -.24)], .065, ce, .06, .05)
    ve = liscio((.86, .93, .94), .03, 1., 0)
    for s, c in ((-1, "arancio"), (1, "verde")):
        o = x + s * .48
        pezzo([(o - .15, -.24), (o + .15, -.24), (o + .015, -.44), (o - .015, -.44)], ve, .07, .08, .014)
        pezzo([(o - .11, -.27), (o + .11, -.27), (o + .010, -.41), (o - .010, -.41)], c, .008, .151, .002)
        asse(o, -.52, .026, .18, ve, .05, .085, .008)
        uovo(o, -.62, .09, .022, ve, .07, .08)
    for u, v, q in ((-.56, .62, .04), (.58, .58, .05), (.52, .74, .03)):
        disco(x + u, v, q, "celeste", .04, .03)
    scritta("blu", "lilla", LOBSTER, "Santa Marea", "caffè · aperitivi", cn="crema")


@insegna("otranto_blu_oceano")
def f():
    """Gioielleria: la collana con la coda di balena: il resto della balena è ancora sott'acqua, costa troppo."""
    strada((3.2, 1.9))
    x = -.90
    ac = metallo("acciaio", .05, .08, .04)
    n = 27
    for k in range(n):
        g = 200 + 140 * k / (n - 1)
        t = (k - (n - 1) / 2) / ((n - 1) / 2)
        disco(x + .50 * t * (1 + .10 * (1 - t * t)), .78 - .74 * (1 - abs(t) ** 2.1), .032, ac if k % 2 else "azzurro", .04, .03)
    anello(x, -.02, .065, .020, ac, .03, .05)
    bl = pittura("blu", 0, lucido=1.)
    z = molle([(x, -.18), (x - .18, -.06), (x - .48, -.02), (x - .58, .06), (x - .44, -.26), (x - .16, -.36), (x - .10, -.60), (x + .10, -.60), (x + .16, -.36), (x + .44, -.26), (x + .58, .06), (x + .48, -.02), (x + .18, -.06)], bl, .11, .05)
    segno([(x - .40, -.10), (x - .18, -.20), (x - .06, -.34)], .014, pittura("celeste", 0), z - .004)
    segno([(x + .40, -.10), (x + .18, -.20), (x + .06, -.34)], .014, pittura("celeste", 0), z - .004)
    disco(x, -.26, .050, liscio((.80, .93, .98), .02, 1., 0), .05, z - .01)
    for j, c in enumerate(("petrolio", "azzurro")):
        p = [(x - .46 + .077 * k, -.58 - .09 * j + .035 * math.sin(k * 1.5 + 2 * j)) for k in range(13)]
        pezzo(curva(p, False, 4) + [(x + .40 - .06 * j, -.72 - .05 * j), (x, -.84), (x - .40 + .06 * j, -.72 - .05 * j)], c, .05, .13 + .03 * j, .010)
    for s in (-1, 1):
        for k in range(2):
            pezzo(goccia(0, 0, .11, .055, 90), "celeste", .04, .05, x=x + s * (.24 + .16 * k), y=-.44 + .06 * k)
    scritta("notte", "celeste", YESEVA, "Blu Oceano", "oro · argento", cn="celeste", cm="crema")


@insegna("otranto_bippo")
def f():
    """Ristorante: l'ippopotamo col bavaglino: ordina per tre, lascia la mancia e si fa il bagno nella zuppiera."""
    strada((3.2, 1.9))
    x = -.90
    gr = pittura("ardesia", 0, lucido=.9)
    for s in (-1, 1):
        disco(x + s * .30, .64, .10, gr, .09, .04)
        disco(x + s * .30, .64, .050, "rosa", .006, .128, .001)
    z = molle([(x - .32, .56), (x, .68), (x + .32, .56), (x + .34, .14), (x - .34, .14)], gr, .13, .05)
    occhi(x, .44, .17, .066, z, (0, -.010))
    zm = molle([(x - .42, .20), (x, .32), (x + .42, .20), (x + .46, -.06), (x + .24, -.22), (x - .24, -.22), (x - .46, -.06)], gr, .13, .09)
    for s in (-1, 1):
        uovo(x + s * .17, .16, .036, .050, "nero", .005, zm, 0, .001)
        asse(x + s * .20, -.10, .085, .12, "bianco", .03, zm - .01, .02)
        disco(x + s * .34, .06, .050, "rosa", .004, zm - .003, .001)
    segno([(x - .32, -.03), (x, -.08), (x + .32, -.03)], .026, pittura("nero", 0), zm)
    duro([(x - .24, -.18), (x + .24, -.18), (x + .20, -.52), (x - .20, -.52)], "bianco", .05, .17, .05)
    for i in range(4):
        for j in range(3):
            if (i + j) % 2:
                asse(x - .15 + .10 * i, -.28 - .09 * j, .085, .080, "carminio", .005, .220, .005)
    ce = pittura("bianco", 0, lucido=1.)
    zz = molle([(x - .58, -.46), (x, -.50), (x + .58, -.46), (x + .40, -.78), (x, -.84), (x - .40, -.78)], "azzurro", .13, .10)
    for k in range(6):
        disco(x - .30 + .12 * k, -.66 - .02 * abs(k - 2.5), .030, "bianco", .006, zz, .001)
    asse(x + .60, -.06, .050, .46, metallo("acciaio", .05, .1, .08), .05, .05, .02)
    for u in (-.05, 0, .05):
        asse(x + .60 + u, .24, .026, .18, metallo("acciaio", .05, .1, .08), .04, .05, .01)
    scritta("petrolio", "giallo", CHANGO, "Bippò", "cucina salentina", cn="giallo", cm="crema")


@insegna("otranto_stabire")
def f():
    """Abbigliamento: lo stabile in giacca e cravatta: tre piani, balconi stirati e il colletto inamidato."""
    strada((3.2, 1.9))
    x = -.90
    z = duro([(x - .44, .70), (x + .44, .70), (x + .48, -.82), (x - .48, -.82)], "sabbia", .11, .03, .015)
    asse(x, .74, 1.00, .09, "mattone", .15, .03, .015)
    asse(x + .30, .86, .10, .16, "mattone", .09, .03, .01)
    for s in (-1, 1):
        occhi(x + s * .20, .50, .0001, .060, z + .010, (0, 0))
        anello(x + s * .20, .50, .11, .030, "verde", .014, z)
    segno([(x - .09, .32), (x, .28), (x + .09, .32)], .024, pittura("bordeaux", 0), z)
    for s in (-1, 1):
        duro([(x + s * .48, .18), (x + s * .14, .18), (x + s * .03, -.34), (x + s * .03, -.82), (x + s * .50, -.82)], "notte", .030, z, .015)
        duro([(x + s * .30, .19), (x + s * .12, .19), (x + s * .03, -.32), (x + s * .18, -.10)], "blu", .020, z + .030, .010)
        duro([(x + s * .02, .15), (x + s * .17, .25), (x + s * .22, .12), (x + s * .09, .02)], "bianco", .030, z + .035, .010)
        for v in (-.38, -.64):
            LUCI.append(pannello(rett(.12, .15, .01), acceso((1., .76, .34), .9), .006, z + .030, x=x + s * .29, y=v, smusso=.002))
            asse(x + s * .29, v - .10, .18, .03, "crema", .05, z + .030, .008)
    pezzo([(x - .05, .10), (x + .05, .10), (x + .03, .02), (x + .07, -.28), (x, -.38), (x - .07, -.28), (x - .03, .02)], "carminio", .03, z + .055, .008)
    duro([(x - .08, -.82), (x + .08, -.82), (x + .08, -.56), (x - .08, -.56)], "cacao", .012, z + .032, .02)
    for s in (-1, 1):
        striscia([(x + s * .48, .10), (x + s * .62, -.14), (x + s * .56, -.40)], .13, "notte", .09, .04)
        disco(x + s * .55, -.46, .070, "sabbia", .08, .045)
    scritta("bordeaux", "crema", ALFA, "Stabile", "moda donna · uomo", cn="crema")


@insegna("otranto_cosda")
def f():
    """Caffè: il faro a righe della costa: la lanterna è una tazza, e la notte fa luce col profumo."""
    strada((3.2, 1.9))
    x = -.90
    sc = granuloso((.60, .54, .48), (.44, .38, .34), 10, .014, .95)
    molle([(x - .58, -.64), (x - .26, -.50), (x + .20, -.54), (x + .56, -.66), (x + .50, -.84), (x - .52, -.84)], sc, .13, .03)
    for k in range(5):
        a, b = .24 - .020 * k, .24 - .020 * (k + 1)
        v = -.56 + .185 * k
        z = duro([(x - a, v), (x + a, v), (x + b, v + .19), (x - b, v + .19)], "carminio" if k % 2 == 0 else "bianco", .12, .05 + .0004 * k, .004, .012)
    viso(x, .10, .070, .042, z + .002, "nero")
    asse(x, .38, .44, .06, "nero", .15, .045, .02)
    for k in range(6):
        filo([(x - .19 + .076 * k, .40), (x - .19 + .076 * k, .50)], .008, "nero", .17, True)
    filo([(x - .21, .50), (x + .21, .50)], .010, "nero", .17, True)
    tazza(x, .62, .20, "giallo", .05, manico=1)
    for s in (-1, 1):
        LUCI.append(pannello(gi([(s * .28, .62), (s * .60, .78), (s * .60, .50)]), acceso((1., .86, .40), .5), .008, .012, x=x, y=0, smusso=.002))
    for j, c in enumerate(("azzurro", "petrolio")):
        filo([(x - .62 + .155 * k, -.76 - .08 * j + .03 * (-1) ** (j + k)) for k in range(9)], .030, c, .17 + .02 * j)
    scritta("blu", "crema", SANSITA, "Costa", "caffè · cornetti · pasticciotti", cn="crema")


@insegna("otranto_antica_otranto")
def f():
    """Ristorante: l'albero della vita del mosaico, ma nei tondi, al posto delle bestie, c'è il menù."""
    strada((3.2, 1.9))
    x = -.90
    r = random.Random(5)
    z0 = asse(x, 0, 1.20, 1.76, "sabbia", .05, .012, .03)
    for i in range(9):
        for j in range(13):
            asse(x - .532 + .133 * i, -.80 + .133 * j, .112, .112, ("crema", "panna", "crema", "sabbia")[r.randrange(4)], .008, z0 - .001, .01, r.uniform(-4, 4))
    tr = pittura("marrone", .04, lucido=.2)
    striscia([(x, -.66), (x + .02, -.10), (x, .60)], .11, tr, .05, z0 + .006)
    for v, l in ((-.28, .38), (.10, .38), (.44, .30)):
        for s in (-1, 1):
            striscia([(x, v - .10), (x + s * l * .55, v - .04), (x + s * l, v + .06)], .055, tr, .04, z0 + .008)
    for k, (u, v, c) in enumerate(((-.38, -.16, "azzurro"), (.38, -.16, "carminio"), (-.38, .24, "verde"), (.38, .24, "giallo"), (-.28, .60, "viola"), (.28, .60, "arancio"), (0, .72, "bosco"))):
        disco(x + u, v, .165, "bordeaux", .05, z0 + .012)
        zz = disco(x + u, v, .135, "crema", .008, z0 + .060, .002)
        if k == 0:
            uovo(x + u + .015, v, .080, .045, c, .03, zz)
            pezzo([(x + u - .05, v), (x + u - .115, v + .05), (x + u - .115, v - .05)], c, .03, zz)
        elif k in (1, 5):
            disco(x + u, v - .01, .075, c, .04, zz)
            pezzo(stella(0, 0, 5, .05, .02), "verde", .01, zz + .040, x=x + u, y=v + .05)
        elif k == 3:
            pezzo([(x + u - .09, v - .05), (x + u + .09, v - .05), (x + u + .09, v + .02), (x + u - .05, v + .07)], c, .04, zz)
        elif k == 4:
            for a, b in ((-.04, .03), (.04, .03), (0, -.03), (0, .05), (-.0, -.07)):
                disco(x + u + a, v + b, .034, c, .04, zz)
        else:
            for g in (60, 90, 120):
                pezzo(goccia(0, 0, .15, .06, 180), c, .02, zz + .001 * g / 30, x=x + u + .04 * math.cos(math.radians(g)), y=v + .04 * math.sin(math.radians(g)) - .03, gradi=g)
    for s in (-1, 1):
        zl = uovo(x + s * .24, -.70, .17, .09, "ardesia", .08, z0 + .012)
        disco(x + s * .38, -.64, .075, "ardesia", .08, z0 + .016)
        occhi(x + s * .39, -.63, .0001, .022, z0 + .104)
        filo([(x + s * .44, -.66), (x + s * .48, -.76), (x + s * .53, -.74)], .018, "ardesia", z0 + .05)
    scritta("bordeaux", "ocra", CINZEL, ("Antica", "Otranto"), "cucina salentina", fm=CINZEL, cn="crema")


@insegna("otranto_gualdieri_gioco_e_sport")
def f():
    """Abbigliamento: il guantone da portiere che para tutto: il pallone, la trottola e pure il cartellino."""
    strada((3.2, 1.9))
    x = -.90
    gu = pittura("verde", .02, lucido=.5)
    asse(x, -.64, .46, .36, "nero", .13, .04, .05)
    asse(x, -.60, .48, .09, "giallo", .14, .04, .02)
    z = molle([(x - .30, .12), (x + .30, .12), (x + .28, -.44), (x - .28, -.44)], gu, .13, .05)
    for k, (u, h, g) in enumerate(((-.25, .40, 12), (-.085, .50, 4), (.085, .50, -4), (.25, .40, -12))):
        asse(x + u * 1.18, .14 + h / 2, .145, h, gu, .12, .05 + .002 * k, .07, g)
        asse(x + u * 1.24, .10 + h * .78, .085, h * .30, "giallo", .008, .170 + .002 * k, .03, g)
    striscia([(x + .22, -.26), (x + .46, -.10), (x + .54, .10)], .16, gu, .11, .045)
    viso(x, -.22, .12, .058, z, "crema")
    b = disco(x + .0, .28, .20, "bianco", .10, .17)
    pezzo(poligono(5, .075), "nero", .008, b, .002, x=x, y=.28, gradi=18)
    for k in range(5):
        g = 18 + 72 * k
        filo([(x + .07 * math.cos(math.radians(g)), .28 + .07 * math.sin(math.radians(g))), (x + .15 * math.cos(math.radians(g)), .28 + .15 * math.sin(math.radians(g)))], .006, "nero", b, True)
    asse(x - .52, .40, .16, .24, "carminio", .03, .03, .02, 14)
    pezzo([(x + .40, .62), (x + .64, .62), (x + .54, .38), (x + .50, .38)], "fucsia", .09, .05, .020)
    asse(x + .52, .57, .22, .045, "giallo", .095, .05, .01)
    asse(x + .52, .69, .035, .12, legno("chiaro"), .05, .07, .01)
    scritta("bosco", "giallo", BANGERS, ("Gualdieri", "Gioco e Sport"), "moda donna · uomo", cn="crema", x=.78, w=1.32)


@insegna("otranto_l_altelnativa_pizzeria")
def f():
    """Ristorante: la fetta punk: cresta di rucola, piercing d'acciughe e il chiodo di pelle. L'alternativa."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(7):
        g = 60 + 10 * k
        pezzo(goccia(0, 0, .36, .11, 180), "verde" if k % 2 else "limone", .06, .03 + .003 * k, x=x - .18 + .06 * k, y=.52, gradi=150 - 20 * k)
    for s in (-1, 1):
        striscia([(x + s * .30, .0), (x + s * .52, -.16), (x + s * .46, -.42)], .15, "nero", .09, .04)
        disco(x + s * .45, -.48, .070, "giallo", .08, .05)
    z = duro([(x - .48, .44), (x + .48, .44), (x + .06, -.72), (x - .06, -.72)], "giallo", .12, .05, .05)
    asse(x, .47, 1.06, .16, crosta(), .15, .045, .07)
    viso(x, .22, .15, .066, z + .002, umore=0, giu=.20)
    for s in (-1, 1):
        segno([(x + s * .07, .30), (x + s * .23, .34)], .026, pittura("nero", 0), z)
    anello(x + .05, .01, .034, .012, metallo("acciaio", .05, .1, .08), .02, z)
    for u, v, q in ((-.27, .32, .045), (.30, .30, .05)):
        disco(x + u, v, q, "carminio", .010, z - .002)
    for s in (-1, 1):
        duro([(x + s * .36, .06), (x + s * .08, -.10), (x + s * .03, -.50), (x + s * .03, -.76), (x + s * .26, -.72)], "nero", .07, z - .05, .03)
        duro([(x + s * .30, .03), (x + s * .10, -.09), (x + s * .06, -.34), (x + s * .22, -.16)], "ardesia", .020, z + .020, .01)
        for k in range(3):
            disco(x + s * (.25 - .01 * k), -.26 - .13 * k, .020, metallo("acciaio", .05, .1, .08), .02, z + .020)
        asse(x + s * .13, -.80, .17, .12, "nero", .12, .03, .03)
    scritta("nero", "verde", SHRIK, ("L'Alternativa", "Pizzeria"), "cucina salentina", cn="crema", c2="limone")


@insegna("otranto_giardino_bar")
def f():
    """Caffè: lo gnomo del giardino col cornetto al posto della pala: le rose possono aspettare."""
    strada((3.2, 1.9))
    x = -.90
    for k in range(9):
        pezzo(goccia(0, 0, .20, .07, 90), "verde" if k % 2 else "bosco", .05, .15 + .002 * k, x=x - .54 + .135 * k, y=-.78, gradi=(-1) ** k * 8)
    for s in (-1, 1):
        uovo(x + s * .15, -.72, .15, .075, "cacao", .12, .06)
    z = molle([(x - .28, -.0), (x + .28, .0), (x + .38, -.40), (x + .30, -.68), (x - .30, -.68), (x - .38, -.40)], "azzurro", .12, .05)
    asse(x, -.48, .72, .09, "nero", .135, .045, .02)
    asse(x, -.48, .13, .12, metallo("oro", .06, .1, .08), .15, .045, .02)
    zt = disco(x, .22, .21, "salmone", .11, .08)
    molle([(x - .25, .22), (x - .12, .10), (x, .14), (x + .12, .10), (x + .25, .22), (x + .22, -.18), (x, -.42), (x - .22, -.18)], "bianco", .07, .14)
    occhi(x, .28, .085, .046, zt, (.008, -.006))
    disco(x, .18, .062, "rosa", .06, .19)
    segno([(x - .05, .07), (x, .045), (x + .05, .07)], .020, pittura("carminio", 0), .211)
    molle([(x - .28, .36), (x, .42), (x + .28, .36), (x + .16, .62), (x + .10, .86), (x - .02, .90), (x - .14, .62)], "carminio", .13, .07)
    for s in (-1, 1):
        striscia([(x + s * .30, -.06), (x + s * .52, -.16), (x + s * .48, .04)], .12, "azzurro", .08, .05)
    tazza(x - .47, .14, .12, "giallo", .10, manico=-1)
    for k in range(5):
        t = -1 + .5 * k
        uovo(x + .48 + .13 * t, .16 + .05 * (1 - t * t), .075 - .02 * abs(t), .065 - .02 * abs(t), crosta(), .08, .10 + .002 * (2 - abs(k - 2)), -50 * t)
    scritta("bosco", "crema", LECKERLI, ("Giardino", "Bar"), "caffè · cornetti · pasticciotti", legno=True)


@insegna("otranto_vige")
def f():
    """Ottica: il vichingo che finalmente ci vede: occhiali tondi fra le corna, e si accorge che è sbarcato a Otranto."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        molle([(x + s * .28, .48), (x + s * .52, .56), (x + s * .58, .86), (x + s * .46, .70), (x + s * .28, .66)], "crema", .09, .04)
    z = molle([(x - .32, .36), (x + .32, .36), (x + .34, .02), (x + .20, -.20), (x - .20, -.20), (x - .34, .02)], "salmone", .12, .05)
    pezzo([(x + .36 * math.cos(math.radians(g)), .38 + .36 * math.sin(math.radians(g))) for g in range(0, 181, 7)], metallo("acciaio", .12, .1, .12), .14, .05, .030)
    asse(x, .38, .80, .11, metallo("ottone", .08, .1, .08), .16, .048, .03)
    for k in range(5):
        disco(x - .30 + .15 * k, .38, .022, metallo("acciaio"), .02, .206)
    ba = pittura("arancio", .03, lucido=.3)
    molle([(x - .36, .06), (x - .16, -.06), (x, -.01), (x + .16, -.06), (x + .36, .06), (x + .34, -.40), (x + .16, -.62), (x, -.56), (x - .16, -.62), (x - .34, -.40)], ba, .08, .13)
    for s in (-1, 1):
        for k in range(3):
            disco(x + s * .19, -.60 - .085 * k, .065 - .008 * k, ba, .09, .12 + .002 * k)
        asse(x + s * .19, -.79, .09, .04, "carminio", .10, .12, .01)
        disco(x + s * .15, .18, .125, "bianco", .006, z, .001)
        occhi(x + s * .15, .18, .0001, .060, z + .007, (0, 0))
        anello(x + s * .15, .18, .145, .030, "nero", .035, z)
    filo([(x - .03, .20), (x + .03, .20)], .014, "nero", z + .02, True)
    uovo(x, .06, .060, .045, "rosa", .06, z)
    segno([(x - .09, -.15), (x, -.20), (x + .09, -.15)], .026, pittura("bordeaux", 0), .212)
    scritta("petrolio", "arancio", ALFA, "Vigè", "occhiali · lenti", cn="crema")


@insegna("otranto_41_parallelo")
def f():
    """Rosticceria: il mappamondo di pizza: i continenti sono mozzarella e al quarantunesimo c'è sempre fila."""
    strada((3.2, 1.9))
    x = -.90
    ot = metallo("ottone", .06, .1, .06)
    a = [(x + .60 * math.cos(math.radians(g)), .16 + .60 * math.sin(math.radians(g))) for g in range(-100, 71, 8)]
    pezzo(gi(riga(a, .055)), ot, .07, .05, .016)
    asse(x, -.62, .07, .30, ot, .08, .05, .02)
    uovo(x, -.79, .36, .060, ot, .12, .04)
    z = disco(x, .16, .52, crosta(), .09, .04)
    zz = disco(x, .16, .46, "carminio", .030, z - .020, .010)
    for p in ([(-.30, .34), (-.10, .40), (-.06, .26), (-.18, .16), (-.16, .04), (-.28, .14)], [(-.16, -.06), (-.04, -.02), (-.02, -.18), (-.12, -.34), (-.20, -.18)], [(.04, .34), (.26, .36), (.38, .18), (.22, .16), (.10, .22)], [(.06, .10), (.22, .10), (.26, -.06), (.16, -.28), (.08, -.10)], [(.28, -.20), (.38, -.16), (.34, -.28)]):
        molle([(x + u, .16 + v) for u, v in p], "crema", .020, zz - .004, .008)
    filo([(x - .43, .33), (x, .28), (x + .43, .33)], .014, "nero", zz + .018)
    for u, v, g in ((-.30, -.06, 30), (.0, -.30, -20), (.02, .46, 10)):
        uovo(x + u, .16 + v * .9, .050, .026, "verde", .014, zz, g)
    occhi(x, .12, .12, .062, zz + .020, (0, 0))
    segno([(x - .09, -.03), (x, -.08), (x + .09, -.03)], .024, pittura("nero", 0), zz + .018)
    zc = asse(x + .46, .52, .30, .16, "giallo", .03, .14, .03, 12)
    piatta("41°", ALFA, x + .46, .52, zc, None, .10, pittura("blu", 0), gradi=12)
    scritta("blu", "giallo", PAYTONE, ("41°", "Parallelo"), "pizze · rustici · panzerotti", x=.78, w=1.32)


@insegna("otranto_del_figo")
def f():
    """Gelateria: il fico che sa di esserlo: occhiali da sole, catenina d'oro e il cono in mano per posa."""
    strada((3.2, 1.9))
    x = -.90
    for g in (-34, 0, 30):
        pezzo(goccia(0, 0, .36, .16, 90), "verde", .04, .03, x=x + .05 * g / 30, y=.60, gradi=-g)
    z = molle([(x, .66), (x - .12, .48), (x - .36, .14), (x - .44, -.22), (x - .26, -.58), (x, -.66), (x + .26, -.58), (x + .44, -.22), (x + .36, .14), (x + .12, .48)], "viola", .14, .05)
    asse(x, .66, .08, .14, "verde", .09, .06, .03)
    for s in (-1, 1):
        for k in range(2):
            segno([(x + s * .05 * (k + 1), .46), (x + s * .17 * (k + 1), .24 - .04 * k)], .010, pittura("lilla", 0), z - .004)
        duro([(x + s * .03, .16), (x + s * .30, .18), (x + s * .27, -.0), (x + s * .15, -.05), (x + s * .05, .01)], "nero", .035, z, .03)
        filo([(x + s * .10, .12), (x + s * .15, .05)], .008, "bianco", z + .036, True)
    asse(x, .14, .12, .030, "nero", .030, z + .002, .01)
    segno([(x - .10, -.16), (x + .02, -.20), (x + .14, -.12)], .030, pittura("crema", 0), z)
    for k in range(9):
        g = 205 + 130 * k / 8
        disco(x + .33 * math.cos(math.radians(g)), -.18 + .24 * math.sin(math.radians(g)), .028, metallo("oro", .05, .1, .06), .03, z - .008)
    for s in (-1, 1):
        asse(x + s * .14, -.74, .07, .18, "viola", .07, .04, .03)
        uovo(x + s * .18, -.83, .11, .040, "bianco", .09, .045)
    striscia([(x - .38, -.16), (x - .58, -.28), (x - .44, -.42)], .09, "viola", .07, .06)
    striscia([(x + .38, -.16), (x + .56, -.10), (x + .54, .08)], .09, "viola", .07, .06)
    pezzo([(x + .46, .24), (x + .62, .24), (x + .55, .02)], granuloso((.92, .68, .36), (.80, .54, .24), 20, .004, .6), .08, .11, .014)
    disco(x + .54, .31, .105, "crema", .11, .105)
    scritta("viola", "verde", LOBSTER, "Del Fico", "gelati · spumoni", cn="crema", cm="limone")


@insegna("otranto_cometa_martano")
def f():
    """Dolciumi: la cometa è una caramella lanciata: la testa incartata, la coda di confetti e zucchero filato."""
    strada((3.2, 1.9))
    x = -.90
    for k, (c, d) in enumerate((("rosa", .16), ("lilla", .02), ("celeste", -.12))):
        striscia([(x - .10, .28 + d * .5), (x + .24, .0 + d * .8), (x + .56, -.48 + d * 1.9)], .17, c, .06, .02 + .004 * k)
        disco(x + .56, -.48 + d * 1.9, .085, c, .06, .0215 + .004 * k)
    r = random.Random(4)
    for k in range(12):
        t = .15 + .07 * k
        uovo(x + .0 + .58 * t, .20 - .62 * t + r.uniform(-.16, .16) * (.5 + t), .048, .032, pittura(("bianco", "fucsia", "giallo", "azzurro")[k % 4], 0, lucido=1.), .05, .085 + .001 * k, r.uniform(0, 180))
    g = 135
    for s in (-1, 1):
        o = (x - .22 + s * .28 * math.cos(math.radians(g)), .36 + s * .28 * math.sin(math.radians(g)))
        pezzo([(0, 0), (.22, .15), (.17, .05), (.25, 0), (.17, -.05), (.22, -.15)], "giallo", .06, .07, .012, x=o[0], y=o[1], gradi=g if s > 0 else g + 180)
    z = disco(x - .22, .36, .31, "carminio", .14, .08)
    for k in range(5):
        a0 = 72 * k
        segno([(x - .22 + .08 * math.cos(math.radians(a0)), .36 + .08 * math.sin(math.radians(a0))), (x - .22 + .18 * math.cos(math.radians(a0 + 24)), .36 + .18 * math.sin(math.radians(a0 + 24))), (x - .22 + .26 * math.cos(math.radians(a0 + 56)), .36 + .26 * math.sin(math.radians(a0 + 56)))], .040, pittura("crema", 0), z - .004)
    disco(x - .22, .36, .17, "crema", .012, z - .001)
    viso(x - .22, .38, .065, .042, z + .011)
    for u, v, q in ((.30, .66, .07), (.50, .40, .05), (-.46, -.22, .06), (-.14, -.52, .07), (.14, -.74, .05)):
        pezzo(stella(0, 0, 5, q, q * .42), "giallo", .025, .015, x=x + u, y=v)
    scritta("notte", "giallo", SANSITA, ("Cometa", "Martano"), "dolci · confetti", cn="crema")


@insegna("otranto_malika_co")
def f():
    """Regali: l'elefantina Malika con la gualdrappa ricamata, che il regalo te lo porge con la proboscide."""
    strada((3.2, 1.9))
    x = -.94
    gr = pittura("grigio", .02, lucido=.4)
    for u in (-.42, -.24, .06, .22):
        asse(x + u, -.58, .15, .48, gr, .10, .03 + .01 * (u in (-.24, .22)), .05)
    filo([(x - .52, -.10), (x - .60, -.26), (x - .56, -.36)], .018, gr, .05)
    molle([(x - .52, -.10), (x - .34, .20), (x + .04, .24), (x + .30, .06), (x + .28, -.40), (x - .46, -.42)], gr, .13, .04)
    duro([(x - .36, .20), (x + .02, .24), (x + .06, -.28), (x - .40, -.28)], "fucsia", .025, .160, .04)
    asse(x - .17, -.26, .48, .06, "giallo", .03, .165, .01)
    for k in range(3):
        disco(x - .31 + .14 * k, -.08, .045, ("giallo", "azzurro", "giallo")[k], .012, .186)
    for k in range(6):
        pezzo(goccia(0, 0, .07, .035, 90), "giallo", .02, .166, x=x - .38 + .084 * k, y=-.33)
    z = molle([(x + .14, .50), (x + .36, .56), (x + .52, .40), (x + .50, .14), (x + .32, .0), (x + .14, .14)], gr, .13, .08)
    molle([(x + .22, .44), (x + .0, .48), (x - .06, .24), (x + .06, .04), (x + .22, .12)], "ardesia", .05, .16)
    striscia([(x + .46, .18), (x + .60, -.06), (x + .66, -.26), (x + .78, -.24)], .12, gr, .09, .10)
    occhi(x + .36, .34, .0001, .046, z, (.010, 0))
    for k in range(2):
        filo([(x + .33 + .04 * k, .385), (x + .31 + .05 * k, .43)], .007, "nero", z + .004, True)
    segno([(x + .32, .14), (x + .38, .11), (x + .43, .14)], .018, pittura("bordeaux", 0), z)
    oro = metallo("oro", .06, .1, .08)
    duro([(x + .18, .52), (x + .48, .52), (x + .50, .70), (x + .40, .62), (x + .33, .76), (x + .26, .62), (x + .16, .70)], oro, .08, .11, .010)
    disco(x + .33, .55, .030, "carminio", .02, .19)
    zp = asse(x + .76, -.08, .22, .20, "azzurro", .11, .08, .015)
    asse(x + .76, -.08, .045, .205, "giallo", .008, zp, .004)
    for s in (-1, 1):
        uovo(x + .76 + s * .050, .05, .055, .030, "giallo", .05, .11, s * 24)
    scritta("viola", "giallo", BERK, "Malika & Co", "idee regalo", x=.86, w=1.16, cn="giallo", cm="crema")


@insegna("otranto_ahmed_pascie")
def f():
    """Ristorante: il gatto pascià: sta sul cuscino, non fa niente e si fa portare le alici sul vassoio."""
    strada((3.2, 1.9))
    x = -.90
    ga = pittura("arancio", .02, lucido=.4)
    molle([(x - .60, -.52), (x, -.46), (x + .60, -.52), (x + .56, -.80), (x, -.76), (x - .56, -.80)], "viola", .12, .03)
    for s in (-1, 1):
        filo([(x + s * .57, -.68), (x + s * .60, -.84)], .020, "giallo", .09, True)
    striscia([(x + .34, -.44), (x + .58, -.34), (x + .54, -.06)], .12, ga, .09, .05)
    z = molle([(x - .24, .16), (x + .24, .16), (x + .42, -.20), (x + .40, -.52), (x - .40, -.52), (x - .42, -.20)], ga, .13, .06)
    molle([(x - .18, -.02), (x + .18, -.02), (x + .26, -.28), (x + .20, -.48), (x - .20, -.48), (x - .26, -.28)], "crema", .010, z - .003, .003)
    for s in (-1, 1):
        pezzo([(x + s * .12, .54), (x + s * .34, .78), (x + s * .36, .40)], ga, .09, .07)
        pezzo([(x + s * .19, .56), (x + s * .30, .68), (x + s * .31, .48)], "rosa", .008, .158, .002)
        uovo(x + s * .20, -.52, .16, .085, ga, .09, .15)
        for k in range(3):
            filo([(x + s * (.36 - .02 * k), .46 - .09 * k), (x + s * (.26 - .01 * k), .43 - .08 * k)], .016, "mattone", .205, True)
    zt = molle([(x - .32, .50), (x, .60), (x + .32, .50), (x + .36, .24), (x, .06), (x - .36, .24)], ga, .13, .08)
    for s in (-1, 1):
        segno([(x + s * .15 - .07, .39), (x + s * .15, .36), (x + s * .15 + .07, .39)], .026, pittura("nero", 0), zt)
        filo([(x + s * .12, .26), (x + s * .40, .29)], .006, "nero", zt + .006, True)
        filo([(x + s * .12, .23), (x + s * .39, .20)], .006, "nero", zt + .006, True)
    uovo(x, .29, .040, .028, "rosa", .03, zt)
    segno([(x - .08, .21), (x - .04, .18), (x, .22), (x + .04, .18), (x + .08, .21)], .016, pittura("nero", 0), zt)
    duro([(x - .17, .58), (x + .17, .58), (x + .21, .80), (x + .08, .70), (x, .86), (x - .08, .70), (x - .21, .80)], metallo("oro", .06, .1, .08), .09, .09, .010)
    disco(x, .63, .034, "carminio", .03, .18)
    asse(x, .07, .42, .07, "viola", .05, .17, .03)
    disco(x, .03, .050, metallo("oro", .06, .1, .08), .05, .20)
    uovo(x, -.34, .30, .045, metallo("acciaio", .05, .1, .08), .05, .20)
    for k in range(3):
        pezzo([(0, .0), (-.06, .032), (-.15, .0), (-.06, -.032)], "azzurro", .03, .235, .008, x=x - .06 + .12 * k, y=-.29, gradi=12)
    scritta("petrolio", "ocra", YESEVA, ("Ahmed", "Pascià"), "cucina salentina", cn="crema")


@insegna("otranto_plimo_trattoria")
def f():
    """Ristorante: il podio dei primi: oro alle orecchiette, argento ai ravioli, bronzo al brodino che piange."""
    strada((3.2, 1.9))
    x = -.90
    for u, h, c, t in ((-.42, .42, "grigio", "2"), (.42, .30, "mattone", "3"), (0, .62, "giallo", "1")):
        z = asse(x + u, -.84 + h / 2, .41, h, c, .13, .03, .02)
        piatta(t, ALFA, x + u, -.84 + h / 2, z, None, .20, pittura("bianco" if t != "1" else "carminio", 0))
    pi = pittura("bianco", 0, lucido=1.)
    for u, v, q, e, c in ((0, -.20, .26, 1, "crema"), (-.42, -.40, .20, 0, "giallo"), (.42, -.52, .20, -1, "ocra")):
        zz = pezzo([(x + u - q, v + .22), (x + u + q, v + .22), (x + u + q * .5, v), (x + u - q * .5, v)], pi, .13, .06, .024)
        viso(x + u, v + .135, q * .30, q * .17, zz, umore=e, giu=q * .36)
        n = 7
        for k in range(n):
            t = -1 + 2 * k / (n - 1)
            if e == 1:
                disco(x + u + q * .78 * t, v + .25 + .05 * (1 - t * t), .060, c, .10, .07 + .002 * k)
                disco(x + u + q * .78 * t, v + .25 + .05 * (1 - t * t), .034, "sabbia", .006, .169 + .002 * k, .001)
            elif e == 0 and k % 2 == 0:
                asse(x + u + q * .66 * t, v + .26 + .03 * (k == 2) + .02, .12, .10, c, .10, .07 + .002 * k, .01, 8 * t)
        if e == -1:
            uovo(x + u, v + .225, q * .92, .030, c, .135, .062)
            pezzo(goccia(0, 0, .07, .035, 90), "azzurro", .012, zz, x=x + u - .065, y=v + .07)
    duro([(x - .15, .18), (x + .15, .18), (x + .20, .42), (x + .08, .32), (x, .46), (x - .08, .32), (x - .20, .42)], metallo("oro", .06, .1, .08), .08, .10, .010)
    r = random.Random(7)
    for k in range(12):
        asse(x + r.uniform(-.6, .6), r.uniform(.40, .84), .07, .030, ("carminio", "verde", "azzurro", "giallo")[k % 4], .02, .015, .006, r.uniform(0, 180))
    scritta("carminio", "giallo", CHANGO, ("Primo", "Trattoria"), "cucina salentina", cn="giallo", c2="crema")


@insegna("otranto_lo_sfiziu")
def f():
    """Ristorante: l'oliva spadaccina: maschera, mantello e uno stuzzicadenti che non perdona."""
    strada((3.2, 1.9))
    x = -.90
    molle([(x - .18, .28), (x + .10, .26), (x + .20, -.30), (x + .10, -.66), (x - .30, -.72), (x - .60, -.58), (x - .42, -.10)], "carminio", .05, .02)
    ol = pittura("oliva", 0, lucido=1.)
    for s in (-1, 1):
        striscia([(x + s * .12, -.34), (x + s * (.20 if s < 0 else .34), -.58), (x + s * (.24 if s < 0 else .36), -.76)], .085, ol, .07, .05)
        uovo(x + s * (.24 if s < 0 else .36) + .05, -.80, .12, .045, "nero", .10, .055)
    z = uovo(x, .02, .36, .44, ol, .14, .06)
    asse(x, .16, .70, .17, "nero", .030, z - .012, .07)
    occhi(x + .03, .16, .12, .056, z + .019, (.016, 0))
    molle([(x + .03, -.02), (x - .06, .01), (x - .17, -.03), (x - .05, -.07), (x + .03, -.05), (x + .11, -.07), (x + .23, -.03), (x + .12, .01)], "nero", .020, z, .006)
    segno([(x - .04, -.14), (x + .05, -.17), (x + .13, -.12)], .022, pittura("crema", 0), z)
    uovo(x, .46, .44, .065, "nero", .13, .08, 6)
    molle([(x - .20, .48), (x + .20, .50), (x + .14, .70), (x - .14, .68)], "nero", .12, .075)
    pezzo(goccia(0, 0, .40, .14, 180), "bianco", .04, .18, x=x - .14, y=.60, gradi=140)
    disco(x + .04, .56, .060, "carminio", .04, .19)
    striscia([(x + .30, .0), (x + .48, .08), (x + .52, .20)], .085, ol, .07, .12)
    le = legno("chiaro")
    pezzo([(x + .46, .12), (x + .50, .10), (x + .72, .84), (x + .68, .82)], le, .035, .17, .008)
    anello(x + .51, .22, .070, .024, metallo("oro", .06, .1, .08), .05, .16, .6)
    for v, l in ((.56, .14), (.70, .10)):
        filo([(x + .48 - l, v + .04), (x + .50, v)], .010, "bianco", .03, True)
    scritta("bosco", "crema", SANCREEK, "Lo Sfizio", "cucina salentina", x=.84, w=1.20, cn="crema")


@insegna("otranto_salentu_lu_sule_lu_oceano_lu")
def f():
    """Abbigliamento: il trio più famoso del Salento in posa: il sole, il mare e il vento, che soffia sulle sciarpe."""
    strada((3.2, 1.9))
    Y = .34
    a = -1.0
    for k in range(12):
        g = 30 * k
        pezzo([(0, .065), (.17 if k % 2 else .13, 0), (0, -.065)], "arancio", .05, .02, x=a + .30 * math.cos(math.radians(g)), y=Y + .02 + .30 * math.sin(math.radians(g)), gradi=g)
    z = disco(a, Y + .02, .30, "giallo", .12, .04)
    viso(a, Y + .07, .10, .054, z)
    b = .02
    z = molle([(b - .42, Y - .32), (b - .38, Y + .0), (b - .20, Y + .30), (b + .10, Y + .38), (b + .30, Y + .22), (b + .26, Y + .08), (b + .12, Y + .14), (b + .06, Y + .0), (b + .22, Y - .16), (b + .46, Y - .32)], "azzurro", .12, .04)
    for u, v, q in ((.30, .20, .060), (.24, .06, .050), (.22, .32, .055), (.36, .30, .030), (.04, .40, .055)):
        disco(b + u, Y + v, q, "bianco", .11, .06)
    viso(b - .12, Y + .06, .085, .050, z, "crema")
    c = 1.02
    for k, (u, v, q) in enumerate(((-.22, -.04, .20), (.0, .12, .25), (.22, -.02, .20), (.0, -.10, .22))):
        zn = disco(c + u, Y + v, q, "bianco", .11, .04 + .004 * k)
    occhi(c - .06, Y + .06, .080, .046, zn + .001, (-.014, 0))
    disco(c - .10, Y - .08, .045, "blu", .010, zn)
    for s in (-1, 1):
        disco(c - .06 + s * .16, Y - .05, .042, "rosa", .004, zn, .001)
    for k in range(3):
        filo([(c - .24, Y - .06 - .03 * k), (c - .40, Y - .03 - .08 * k), (c - .54, Y - .08 - .08 * k)], .012, "celeste", .17)
    for o, c1, c2 in ((a, "carminio", "bianco"), (b - .10, "giallo", "blu"), (c, "viola", "giallo")):
        asse(o, Y - .30, .42, .12, c1, .15, .05, .05)
        striscia([(o - .10, Y - .30), (o - .30, Y - .26), (o - .46, Y - .33)], .11, c1, .05, .15)
        asse(o - .36, Y - .285, .035, .11, c2, .008, .200, .004, 14)
    scritta("blu", "giallo", LOBSTER, "Lu Sule Lu Mare Lu Ientu", "moda donna · uomo", x=0, w=2.86, y=-.58, h=.66, cn="crema")


@insegna("otranto_netduno")
def f():
    """Ristorante: Nettuno a pranzo: barba di onde, corona di conchiglie, e il tridente l'ha sempre usato da forchetta."""
    strada((3.2, 1.9))
    x = -.96
    molle([(x - .36, -.30), (x + .36, -.30), (x + .50, -.60), (x + .44, -.84), (x - .44, -.84), (x - .50, -.60)], "petrolio", .09, .02)
    z = molle([(x - .28, .46), (x, .54), (x + .28, .46), (x + .28, .10), (x, -.06), (x - .28, .10)], "salmone", .12, .05)
    viso(x, .30, .105, .052, z, umore=0, giu=.24)
    for s in (-1, 1):
        segno([(x + s * .05, .39), (x + s * .18, .42)], .034, pittura("celeste", 0), z)
    uovo(x, .20, .050, .060, "rosa", .05, z - .006)
    on = ("azzurro", "celeste", "azzurro", "celeste", "azzurro")
    for k, u in enumerate((-.26, -.13, 0, .13, .26)):
        striscia([(x + u, .10), (x + u * 1.25 - .05, -.14), (x + u * 1.1 + .05, -.38), (x + u * .7 - .03, -.64 + .25 * abs(u))], .16, on[k], .08, .12 + .003 * k)
    for s in (-1, 1):
        molle([(x, .13), (x + s * .12, .17), (x + s * .30, .10), (x + s * .34, .19), (x + s * .24, .01), (x + s * .06, .05)], "bianco", .05, .19, .014)
    uovo(x, .03, .060, .035, "bordeaux", .01, .200)
    oro = metallo("oro", .06, .1, .08)
    asse(x, .54, .62, .11, oro, .13, .05, .03)
    for k, c in enumerate(("salmone", "crema", "rosa", "crema", "salmone")):
        o = x - .24 + .12 * k
        for g in (50, 70, 90, 110, 130):
            pezzo(goccia(0, 0, .20 if k == 2 else .16, .06, 180), c, .06, .09 + .0004 * g, .010, x=o + .06 * math.cos(math.radians(g)), y=.60 + .06 * math.sin(math.radians(g)), gradi=g)
    t = x + .62
    asse(t, -.16, .060, 1.20, oro, .06, .05, .02)
    asse(t, .46, .30, .060, oro, .06, .052, .02)
    for u in (-.13, 0, .13):
        pezzo([(t + u - .024, .46), (t + u + .024, .46), (t + u + .045, .70), (t + u, .84), (t + u - .045, .70)], oro, .06, .050, .012)
    zp = disco(t, .58, .085, "carminio", .07, .10)
    viso(t, .59, .030, .020, zp, "crema")
    striscia([(x + .34, -.44), (x + .54, -.40), (x + .62, -.20)], .11, "salmone", .08, .09)
    scritta("blu", "ocra", CINZEL, "Nettuno", "cucina salentina", x=.80, w=1.28, fm=CINZEL, cn="giallo", cm="crema")


costruisci_tutte()
