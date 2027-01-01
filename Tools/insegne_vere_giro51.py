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


@insegna("casarano_belle_parti")
def f():
    """Belle arti: il quadro cubista: un occhio qua, il naso là, la bocca di traverso. Le parti sono belle tutte."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, 0, 1.24, 1.70, metallo("oro", .2, .1, .12), .09, .012, .02)
    z = asse(x, 0, 1.04, 1.50, "crema", .010, .104, .008)
    for p, c in (([(-.50, .73), (.02, .73), (-.10, .20), (-.50, .06)], "azzurro"), ([(.03, .73), (.50, .73), (.50, .14), (-.08, .22)], "giallo"), ([(-.50, .04), (-.10, .18), (.06, -.30), (-.50, -.44)], "rosa"), ([(-.08, .20), (.50, .12), (.50, -.38), (.08, -.28)], "verde"), ([(-.50, -.46), (.06, -.32), (.02, -.73), (-.50, -.73)], "arancio"), ([(.08, -.30), (.50, -.40), (.50, -.73), (.04, -.73)], "viola")):
        duro([(x + u, v) for u, v in p], c, .012, z, .006, .003)
    zf = z + .046
    occhi(x - .24, .42, .0001, .13, zf, (.02, 0))
    molle([(x + .06, -.02), (x + .26, .10), (x + .44, .0), (x + .26, -.10)], "bianco", .010, zf)
    disco(x + .26, .0, .060, "blu", .006, zf + .042)
    duro([(x + .08, .60), (x + .30, .30), (x + .04, .28)], "salmone", .03, zf, .02)
    molle([(x - .36, -.14), (x - .14, -.06), (x + .02, -.18), (x - .16, -.24)], "carminio", .014, zf)
    for k in range(3):
        striscia([(x - .40 + .12 * k, -.52), (x - .34 + .12 * k, -.62), (x - .40 + .12 * k, -.70)], .03, "bordeaux", .006, zf)
    striscia([(x + .16, -.66), (x + .58, -.20)], .05, legno("chiaro"), .05, .17, True)
    pezzo(goccia(0, 0, .22, .11, 180), "carminio", .05, .168, x=x + .10, y=-.72, gradi=47)
    scritta("bianco", "blu", KNEWAVE, ("Belle", "Parti"), "colori · tele · pennelli", x=.78, w=1.30, cn="carminio", c2="blu", cm="nero")


@insegna("casarano_la_saputella")
def f():
    """Pizzeria: la fetta di pizza prima della classe: trecce, occhiali e la mano sempre alzata."""
    strada((3.2, 1.9))
    x = -.90
    cr = crosta()
    striscia([(x + .22, .10), (x + .52, .30), (x + .50, .66)], .08, cr, .07, .05)
    disco(x + .50, .72, .075, cr, .08, .05)
    asse(x + .50, .84, .035, .12, cr, .07, .055, .015)
    z = duro([(x - .44, .44), (x + .44, .44), (x + .04, -.72), (x - .04, -.72)], "giallo", .12, .04, .04)
    duro([(x - .34, .38), (x + .34, .38), (x + .02, -.56), (x - .02, -.56)], "ocra", .006, z - .002, .04)
    asse(x, .46, 1.00, .17, cr, .15, .035, .08)
    for u, v, q in ((-.06, -.28, .06), (.12, -.02, .045), (-.20, .06, .04)):
        disco(x + u, v, q, "carminio", .014, z)
    viso(x, .22, .13, .066, z + .006, giu=.20)
    for s in (-1, 1):
        anello(x + s * .13, .22, .105, .020, "nero", .024, z + .006)
    filo([(x - .03, .23), (x, .245), (x + .03, .23)], .010, "nero", z + .02)
    for s in (-1, 1):
        for k in range(4):
            uovo(x + s * (.50 + .02 * k), .40 - .12 * k, .065, .075, "marrone", .08, .05 + .002 * k)
        duro([(x + s * .57 - .08, .02), (x + s * .57 + .08, .02), (x + s * .57 + .04, -.06), (x + s * .57 - .04, -.06)], "azzurro", .09, .05, .015)
    for s in (-1, 1):
        asse(x + s * .07, -.76, .05, .12, cr, .06, .03, .02)
    scritta("bosco", "crema", CAVEAT, ("La", "Saputella"), "forno a legna", legno=True, cn="crema")


@insegna("casarano_sushu_maki")
def f():
    """Ristorante: la scuola di maki in vasca: tre rotolini con la cuffia che nuotano in salsa di soia."""
    strada((3.2, 1.9))
    asse(0, .10, 2.90, .92, "nero", .06, .012, .20)
    asse(0, .10, 2.76, .78, liscio((.20, .08, .04), .05, 1., 0), .020, .058, .16)
    ri = granuloso((.97, .96, .92), (.86, .83, .76), 26, .006, .8)
    for k, (u, v, c, cu) in enumerate(((-.96, .16, "salmone", "carminio"), (0, .26, "giallo", "azzurro"), (.96, .16, "verde", "fucsia"))):
        disco(u, v, .34, "nero", .12, .07)
        z = disco(u, v, .28, ri, .014, .19)
        zz = disco(u, v - .03, .17, c, .014, z)
        viso(u, v - .01, .065, .038, zz, "nero")
        pezzo([(u + .36 * math.cos(math.radians(g)), v + .36 * math.sin(math.radians(g))) for g in range(28, 153, 6)], cu, .15, .075)
        for s in (-1, 1):
            striscia([(u + s * .30, v - .08), (u + s * .44, v + .02 * s), (u + s * .50, v - .12)], .07, ri, .05, .08)
        filo([(u - .42, v - .28), (u - .28, v - .24), (u - .14, v - .28), (u, v - .24), (u + .14, v - .28), (u + .28, v - .24), (u + .42, v - .28)], .014, "bianco", .20)
    for s in (-1, 1):
        filo([(s * .50, .78), (s * .44, -.24)], .020, "carminio", .10, True)
    scritta("carminio", "crema", KNEWAVE, "Sushi Maki", "cucina salentina", x=0, w=2.50, y=-.62, h=.58, z=.05)


@insegna("casarano_alaknos")
def f():
    """Ristorante: la ragna tessitrice del mito: al telaio fila spaghetti, e il pomodoro fa da nodo."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("scuro")
    for s in (-1, 1):
        asse(x + s * .58, 0, .09, 1.70, le, .11, .02, .03)
    for v in (.76, -.76):
        asse(x, v, 1.36, .09, le, .12, .025, .03)
    pa = pittura("giallo", .0, lucido=.5)
    for k in range(13):
        filo([(x - .48 + .08 * k, .74), (x - .48 + .08 * k, -.74)], .012, pa, .07, True)
    for j in range(6):
        filo([(x - .52 + .08 * k, -.66 + .085 * j + .012 * (-1) ** (k + j)) for k in range(14)], .018, "ocra", .09)
    for s in (-1, 1):
        for k in range(4):
            g = (58, 22, -14, -50)[k]
            filo([(x + s * .10, .24), (x + s * (.30 + .02 * k), .26 + .22 * math.sin(math.radians(g)) + .06), (x + s * .44, .22 + .40 * math.sin(math.radians(g)))], .020, "nero", .14)
    uovo(x, .38, .21, .19, "nero", .12, .13)
    z = disco(x, .14, .16, "nero", .12, .15)
    viso(x, .16, .065, .046, z, "crema")
    disco(x - .24, -.24, .075, "carminio", .06, .11)
    pezzo(stella(0, 0, 5, .05, .02), "verde", .01, .17, .002, x=x - .24, y=-.22)
    uovo(x + .22, -.36, .07, .034, "verde", .03, .12, 30)
    scritta("petrolio", "ocra", CINZEL, "Alaknos", "cucina salentina", legno=True, cn="giallo", cm="crema", fm=CINZEL)


@insegna("casarano_lilla")
def f():
    """Fiori: il ramo di lillà pettinato come una signora, con la veletta di farfalle e il vaso a sbuffo."""
    strada((3.2, 1.9))
    x = -.90
    r = random.Random(3)
    filo([(x, -.50), (x - .02, -.10), (x, .30)], .024, "verde", .03)
    for s in (-1, 1):
        for v, g in ((-.18, 30), (-.34, 8)):
            pezzo(cuore(0, 0, .15), "verde" if v > -.3 else "bosco", .04, .03, x=x + s * .32, y=v + .04, gradi=-s * (90 - g))
    k = 0
    for j in range(8):
        v = -.02 + .115 * j
        w = .36 * math.sin(math.pi * (j + 1.6) / 10.5)
        for i in range(4):
            u = (i - 1.5) / 1.5 * w
            a, b = x + u + r.uniform(-.02, .02), v + r.uniform(-.02, .02) + .04 * (1.5 - abs(i - 1.5))
            zz = pezzo([(.095 * math.cos(math.radians(g)) * (.55 + .45 * abs(math.cos(math.radians(2 * g)))), .095 * math.sin(math.radians(g)) * (.55 + .45 * abs(math.cos(math.radians(2 * g))))) for g in range(0, 360, 10)], ("lilla", "viola", "rosa")[(i * 2 + j) % 3], .05, .05 + .0014 * k, x=a, y=b, gradi=r.uniform(0, 90))
            disco(a, b, .018, "giallo", .008, zz, .002)
            k += 1
    z = molle([(x - .20, -.36), (x + .20, -.36), (x + .34, -.58), (x + .22, -.84), (x - .22, -.84), (x - .34, -.58)], pittura("bianco", 0, lucido=1.), .13, .06)
    viso(x, -.56, .10, .048, z, "viola")
    asse(x, -.37, .46, .05, "viola", .14, .06, .02)
    scritta("lilla", "bianco", DAFOE, "Lillà", "fiori · piante", cn="viola", cm="viola")


@insegna("casarano_sottozero")
def f():
    """Pizzeria: il pinguino pizzaiolo che apre la pizza sul ghiaccio: il forno è l'unico posto caldo."""
    strada((3.2, 1.9))
    x = -.90
    gh = liscio((.74, .90, .98), .04, 1., .05)
    duro([(x - .66, -.56), (x - .30, -.50), (x + .20, -.56), (x + .66, -.50), (x + .60, -.82), (x - .58, -.82)], gh, .13, .03, .04)
    for s in (-1, 1):
        uovo(x + s * .14, -.50, .14, .05, "arancio", .10, .12)
    a = molle([(x - .24, .46), (x, .56), (x + .24, .46), (x + .36, -.10), (x + .26, -.46), (x - .26, -.46), (x - .36, -.10)], "nero", .12, .05)
    z = molle([(x - .18, .32), (x, .24), (x + .18, .32), (x + .24, -.10), (x + .18, -.40), (x - .18, -.40), (x - .24, -.10)], "bianco", .012, a - .003)
    occhi(x, .30, .10, .056, z, (.0, .012))
    pezzo([(x - .07, .24), (x + .07, .24), (x, .12)], "arancio", .06, z)
    striscia([(x - .30, .22), (x - .50, .36), (x - .44, .60)], .12, "nero", .07, .04)
    striscia([(x + .30, .20), (x + .52, .30), (x + .46, .56)], .12, "nero", .07, .04)
    zp = uovo(x, .74, .58, .11, crosta(), .07, .06)
    uovo(x, .745, .50, .075, "carminio", .010, zp - .002)
    for u in (-.34, -.12, .12, .32):
        disco(x + u, .74 + .02 * (-1) ** int(u * 10), .036, "crema", .008, zp + .010)
    asse(x, -.04, .50, .07, "carminio", .02, z - .004, .02)
    duro([(x + .08, -.06), (x + .18, -.06), (x + .20, -.28), (x + .10, -.28)], "carminio", .022, z - .004, .02)
    for u, v in ((-.62, .16), (.64, .06), (-.54, -.22)):
        for g in (0, 60, 120):
            asse(x + u, v, .17, .022, "bianco", .02, .012 + .002 * g / 60, .008, g)
    scritta("blu", "azzurro", FREDOKA, "Sottozero", "pizze · calzoni", cn="bianco", cm="celeste")


@insegna("casarano_augusto_arreda")
def f():
    """Arredamento: il busto di Augusto col metro giallo in mano: il divano lo vuole imperiale."""
    strada((3.2, 1.15))
    x = -.96
    ma = pittura("bianco", 0, lucido=.9)
    molle([(x - .46, -.52), (x + .46, -.52), (x + .36, -.24), (x + .12, -.14), (x - .12, -.14), (x - .36, -.24)], ma, .11, .03)
    striscia([(x - .40, -.50), (x - .10, -.26), (x + .18, -.22)], .12, "carminio", .05, .11)
    z = molle([(x - .19, .24), (x, .30), (x + .19, .24), (x + .18, .02), (x, -.18), (x - .18, .02)], ma, .13, .06)
    for k in range(7):
        g = 180 * k / 6
        disco(x + .17 * math.cos(math.radians(g)), .24 + .14 * math.sin(math.radians(g)), .075, "crema", .12, .055 + .002 * k)
    for s in (-1, 1):
        for k in range(4):
            g = 14 + 20 * k
            uovo(x + s * .23 * math.cos(math.radians(g)), .24 + .21 * math.sin(math.radians(g)), .072, .030, metallo("oro", .08, .1, .08), .04, .17, s * (g + 60) if s > 0 else 180 - g - 60)
        segno([(x + s * .07 - .035, .12), (x + s * .07 + .035, .12)], .020, pittura("ardesia", 0), z)
    segno([(x - .05, -.07), (x + .05, -.07)], .018, pittura("ardesia", 0), z)
    asse(x + .42, -.10, .24, .20, "nero", .09, .10, .04)
    zm = asse(x + .47, .22, .075, .54, "giallo", .02, .12, .004)
    for k in range(7):
        asse(x + .455, .01 + .07 * k, .045 if k % 2 else .03, .010, "nero", .003, zm, .002)
    scritta("bordeaux", "ocra", CINZEL, ("Augusto", "Arreda"), "mobili · arredo", y=0, x=.74, w=1.36, cn="crema", fm=CINZEL)


@insegna("casarano_effeddi_moda")
def f():
    """Abbigliamento: il domino di giacchette: cade la prima e vanno giù tutte. L'effetto moda è questo."""
    strada((3.2, 1.9))
    Y = .24
    asse(0, Y - .50, 2.90, .07, legno("medio"), .11, .03, .02)
    for k, (c, c2) in enumerate((("carminio", "crema"), ("giallo", "blu"), ("verde", "crema"), ("viola", "giallo"), ("azzurro", "bianco"), ("fucsia", "crema"))):
        g = (-50, -40, -30, -20, -10, 0)[k]
        u = -1.24 + .40 * k + (.06 * (k == 5))
        m = lambda p: [(u + a * math.cos(math.radians(g)) - b * math.sin(math.radians(g)), Y - .45 + a * math.sin(math.radians(g)) + b * math.cos(math.radians(g))) for a, b in p]
        zg = .03 + .012 * k
        z = duro(m([(-.15, 0), (.15, 0), (.17, .74), (.06, .84), (-.06, .84), (-.17, .74)]), c, .08, zg, .03)
        pezzo(m([(-.06, .84), (.06, .84), (0, .50)]), c2, .006, z, .002)
        for b in (.14, .28, .42):
            pezzo(m(spostata(poligono(16, .020), 0, b)), c2, .010, z, .003)
        for s in (-1, 1):
            pezzo(m(spostata(rett(.08, .10, .03), s * .07, -.02)), "nero", .09, zg - .006)
    pezzo([(1.18, .86), (1.40, .74), (1.18, .62)], "arancio", .05, .03)
    filo([(1.02, .50), (1.10, .72), (1.20, .74)], .020, "arancio", .04)
    scritta("nero", "fucsia", LIMELIGHT, "Effetto Moda", "moda donna · uomo", x=0, w=2.60, y=-.60, h=.62, cn="crema")


@insegna("casarano_cadilac")
def f():
    """Pizzeria: la decappottabile rosa con le pinne, e per capote un trancio di pizza al metro."""
    strada((3.2, 1.9))
    Y = .22
    ro = pittura("rosa", .0, lucido=1.)
    cr = pittura("bianco", 0, lucido=.9)
    z = duro([(-1.40, Y + .26), (-1.06, Y + .08), (-.30, Y + .08), (.30, Y + .08), (1.20, Y + .04), (1.40, Y - .06), (1.40, Y - .28), (-1.40, Y - .28)], ro, .14, .04, .05)
    asse(-.02, Y - .17, 2.60, .07, metallo("acciaio", .05, .1, .08), .012, z, .02)
    duro([(.16, Y + .08), (.26, Y + .08), (.12, Y + .44), (.05, Y + .44)], liscio((.82, .92, .95), .03, 1., 0), .06, .07, .01)
    ct = crosta()
    zp = duro([(-1.00, Y + .46), (.20, Y + .46), (.22, Y + .62), (-.98, Y + .62)], ct, .11, .08, .04)
    duro([(-.94, Y + .57), (.16, Y + .57), (.16, Y + .68), (-.92, Y + .68)], "carminio", .12, .075, .03)
    for k in range(6):
        disco(-.84 + .19 * k, Y + .66, .060, "crema", .125, .078)
    asse(-.94, Y + .28, .035, .40, metallo("acciaio", .05, .1, .08), .05, .05, .01)
    for u, c in ((-.52, "salmone"), (-.12, "salmone")):
        zt = disco(u, Y + .26, .145, c, .09, .03)
        viso(u, Y + .25, .052, .030, zt)
        molle([(u - .15, Y + .30), (u, Y + .45), (u + .15, Y + .30), (u, Y + .35)], "nero" if u < -.3 else "giallo", .10, .035)
    for u in (-.92, .88):
        zr = disco(u, Y - .30, .22, "nero", .13, .06)
        disco(u, Y - .30, .15, cr, .010, zr)
        disco(u, Y - .30, .09, metallo("acciaio", .05, .1, .08), .030, zr + .006)
    for s in (0, 1):
        disco(1.30, Y - .06 - .10 * s, .045, "giallo" if s == 0 else "bianco", .10, .09)
    pezzo([(-1.42, Y + .10), (-1.28, Y + .14), (-1.30, Y + .02)], "carminio", .06, .15)
    scritta("azzurro", "crema", DAFOE, "Cadilàc", "pizza al metro · asporto", x=0, w=2.50, y=-.60, h=.64, cn="crema", cm="crema")


@insegna("casarano_vanesia")
def f():
    """Estetica: la farfalla che si trucca le ali da sola, col rossetto in una zampina e il piumino nell'altra."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        za = molle([(x + s * .04, .16), (x + s * .30, .64), (x + s * .60, .62), (x + s * .62, .26), (x + s * .34, .02)], "viola", .05, .03)
        zb = molle([(x + s * .04, .02), (x + s * .36, .0), (x + s * .52, -.24), (x + s * .36, -.54), (x + s * .12, -.36)], "fucsia", .05, .034)
        molle([(x + s * .20, .24), (x + s * .34, .52), (x + s * .52, .50), (x + s * .50, .28)], "lilla", .006, za, .002)
        disco(x + s * .42, .41, .075, "giallo", .008, za + .005, .002)
        disco(x + s * .42, .41, .035, "nero", .006, za + .012, .001)
        uovo(x + s * .30, -.24, .09, .15, "rosa", .006, zb, s * 24, .002)
        filo([(x + s * .05, .36), (x + s * .12, .62), (x + s * .22, .78)], .014, "nero", .10)
        disco(x + s * .22, .79, .034, "giallo", .05, .08)
    z = molle([(x - .10, .06), (x, .14), (x + .10, .06), (x + .07, -.36), (x, -.56), (x - .07, -.36)], "cacao", .11, .08)
    zt = disco(x, .26, .17, "salmone", .12, .09)
    viso(x, .29, .068, .040, zt, "carminio")
    for s in (-1, 1):
        for k in range(2):
            filo([(x + s * (.085 + .03 * k), .325), (x + s * (.11 + .045 * k), .365)], .007, "nero", zt + .006, True)
        disco(x + s * .11, .20, .030, "rosa", .003, zt, .001)
    striscia([(x + .06, .02), (x + .26, -.04), (x + .28, .12)], .04, "cacao", .05, .16)
    asse(x + .29, .17, .065, .12, metallo("oro", .1, .1, .08), .05, .17, .01)
    duro([(x + .26, .22), (x + .32, .22), (x + .32, .34), (x + .26, .29)], "carminio", .045, .172, .01)
    striscia([(x - .06, .02), (x - .26, -.08), (x - .34, .04)], .04, "cacao", .05, .16)
    disco(x - .36, .09, .085, "bianco", .07, .165)
    scritta("nero", "viola", PLAYBALL, "Vanesia", "bellezza · benessere", cn="rosa", cm="crema")


@insegna("casarano_legno_storto")
def f():
    """Arredamento: la sedia ubriaca: quattro gambe, quattro opinioni, e il martello scappa in punta di piedi."""
    strada((3.2, 1.75))
    x = -.96
    le, ls = legno("chiaro"), legno("medio")
    striscia([(x - .30, -.16), (x - .44, .20), (x - .24, .46), (x - .36, .80)], .10, le, .08, .03)
    striscia([(x + .18, -.16), (x + .08, .20), (x + .28, .50), (x + .20, .78)], .10, le, .08, .031)
    for v, g in ((.66, -6), (.44, 8), (.18, -4)):
        asse(x - .05, v, .60, .11, ls, .06, .05, .03, g)
    z = duro([(x - .48, -.10), (x + .40, -.02), (x + .44, -.22), (x - .46, -.28)], le, .15, .04, .04)
    for p in ([(-.38, -.24), (-.30, -.50), (-.46, -.80)], [(-.12, -.22), (-.18, -.50), (-.04, -.78)], [(.16, -.20), (.30, -.46), (.18, -.80)], [(.36, -.18), (.46, -.50), (.56, -.76)]):
        striscia([(x + u, v) for u, v in p], .09, ls, .09, .04)
    viso(x - .03, -.12, .10, .042, z, "cacao", umore=0, giu=.075)
    u = x + .74
    asse(u, .10, .07, .54, legno("scuro"), .07, .06, .03, -12)
    zm = asse(u + .07, .42, .30, .16, metallo("acciaio", .1, .1, .1), .11, .05, .03, -12)
    occhi(u + .07, .42, .05, .030, zm, (.008, 0))
    for s in (-1, 1):
        filo([(u - .05, -.14), (u - .05 + s * .09, -.30), (u - .05 + s * .09 + .04, -.34)], .012, "nero", .08)
    scritta("petrolio", "ocra", SANCREEK, ("Legno", "Storto"), "mobili · arredo", legno=True, x=.84, w=1.20)


@insegna("casarano_punto_e_virgola")
def f():
    """Ristorante: il punto è un cece e la virgola è una tria fritta: si fa pausa, poi si ricomincia a mangiare."""
    strada((3.2, 1.9))
    x = -1.02
    ce = granuloso((.94, .76, .44), (.82, .60, .30), 10, .005, .6)
    z = disco(x, .38, .30, ce, .15, .03)
    pezzo([(-.05, 0), (.05, 0), (0, .09)], ce, .10, .04, x=x + .10, y=.66)
    viso(x, .40, .11, .060, z)
    v = molle([(x - .28, -.22), (x - .06, .0), (x + .24, -.08), (x + .32, -.34), (x + .16, -.66), (x - .20, -.84), (x - .24, -.78), (x - .02, -.56), (x - .04, -.44), (x - .24, -.40)], "ocra", .14, .035)
    viso(x + .05, -.20, .10, .050, v)
    for a, b, q in ((.20, -.44, .024), (.12, -.56, .018), (-.14, -.26, .016), (.24, -.30, .016)):
        disco(x + a, b, q, "marrone", .004, v, .001)
    u = x + .50
    for s in (-1, 1):
        striscia([(u - .02, .30 * s * .5 + .08), (u + .10, .08 + .16 * s)], .034, "crema", .02, .012, True)
    for k in range(3):
        filo([(u - .04 + .07 * k, -.50), (u - .01 + .07 * k, -.42), (u - .05 + .07 * k, -.34)], .012, "bianco", .02)
    scritta("notte", "crema", YESEVA, ("Punto", "e Virgola"), "ciceri e tria · orecchiette", x=.72, w=1.46)


@insegna("casarano_solidoro_fotoglafi")
def f():
    """Foto: la macchina a soffietto d'oro con l'uccellino che esce davvero, e fa la foto lui."""
    strada((3.2, 1.9))
    x = -.92
    for p in ([(0, -.20), (-.44, -.84)], [(0, -.20), (.0, -.84)], [(0, -.20), (.44, -.84)]):
        striscia([(x + u, v) for u, v in p], .065, legno("medio"), .07, .03, True)
    asse(x, .20, .96, .84, legno("scuro"), .09, .03, .03)
    for k in range(4):
        w = .78 - .10 * k
        asse(x, .20, w, w * .92, "bordeaux" if k % 2 else "nero", .032, .12 + .022 * k, .02)
    oro = metallo("oro", .06, .1, .08)
    z = disco(x, .20, .20, oro, .06, .205)
    disco(x, .20, .145, liscio((.10, .14, .22), .02, 1., 0), .012, z - .002)
    disco(x - .05, .26, .030, "bianco", .004, z + .012, .001)
    asse(x - .28, .68, .30, .15, oro, .09, .04, .03)
    LUCI.append(pannello(rett(.24, .09, .02), acceso((1., .95, .80), 1.2), .008, .132, x=x - .28, y=.68, smusso=.002))
    asse(x + .24, .64, .16, .09, oro, .09, .04, .02)
    a = []
    for k in range(9):
        a.append((x + .10 + .055 * k, .12 - .04 * (-1) ** k - .025 * k))
    filo(a, .014, metallo("acciaio"), .24, True)
    b, c = x + .64, -.10
    zu = molle([(b - .14, c), (b - .04, c + .14), (b + .10, c + .12), (b + .15, c - .02), (b + .04, c - .14), (b - .10, c - .12)], "giallo", .10, .17)
    occhi(b + .03, c + .05, .0001, .038, zu, (.008, 0))
    pezzo([(b + .12, c + .05), (b + .24, c + .02), (b + .12, c - .02)], "arancio", .05, .19)
    for k in range(3):
        pezzo(goccia(0, 0, .11, .04, 90 - 30 * (k - 1)), "carminio", .03, .18, x=b - .02 + .035 * k, y=c + .17)
    scritta("nero", "ocra", LIMELIGHT, ("Solidolo", "Fotografi"), "foto · stampe", x=.84, w=1.22, cn="giallo", c2="crema")


@insegna("casarano_pinsa_stella")
def f():
    """Rosticceria: la pinsa cometa: la stella è di pasta, la coda è mozzarella che fila nel cielo."""
    strada((3.2, 1.9))
    x = -1.02
    for k, (v, d) in enumerate(((.10, .00), (-.06, .03), (-.22, .10), (-.36, .20))):
        p = [(x + .10, v * .8 + .10), (x + .60, v - .10 - d), (x + 1.10, v * 1.2 - .26 - d)]
        striscia(p, .10 - .012 * k, "crema", .05, .02 + .004 * k)
        disco(p[-1][0], p[-1][1], .055, "crema", .05, .021 + .004 * k)
    cr = crosta()
    z = pezzo(raccorda(stella(0, 0, 5, .54, .28), .05), cr, .12, .05, x=x, y=.14)
    zz = pezzo(raccorda(stella(0, 0, 5, .42, .215), .04), "carminio", .014, z - .003, x=x, y=.14)
    viso(x, .16, .10, .056, zz, "crema")
    for g in (90, 162, 234, 306, 18):
        disco(x + .29 * math.cos(math.radians(g)), .14 + .29 * math.sin(math.radians(g)), .045, "crema", .014, zz)
    for g in (54, 198, 270):
        uovo(x + .18 * math.cos(math.radians(g)), .14 + .18 * math.sin(math.radians(g)), .045, .022, "verde", .014, zz, g)
    for u, v, q in ((-.36, .74, .05), (.44, .72, .06), (-.40, -.50, .05), (.06, -.66, .07)):
        pezzo(stella(0, 0, 4, q, q * .32), "giallo", .02, .014, x=x + u, y=v)
    scritta("notte", "giallo", PAYTONE, "Pinsa Stella", "pizze · rustici · panzerotti", x=.66, w=1.60, y=.30, z=.03)


@insegna("casarano_silver")
def f():
    """Parrucchiere: il pirata d'argento, gamba di pettine e uncino fatto con le forbici."""
    strada((3.2, 1.9))
    x = -.90
    ar = metallo("acciaio", .04, .08, .05)
    asse(x - .13, -.66, .15, .30, "nero", .09, .04, .04)
    asse(x + .15, -.62, .05, .40, "giallo", .07, .05, .01)
    for k in range(6):
        asse(x + .23, -.48 - .058 * k, .14, .028, "giallo", .06, .052, .01)
    duro([(x - .30, .02), (x + .30, .02), (x + .36, -.50), (x - .36, -.50)], "blu", .11, .035, .05)
    asse(x, -.24, .70, .08, "cacao", .12, .034, .02)
    asse(x, -.24, .12, .11, metallo("oro"), .14, .034, .02)
    for k in range(2):
        disco(x, -.06 - .07 * k, .022, metallo("oro"), .03, .14)
    striscia([(x - .28, -.02), (x - .52, -.16), (x - .44, -.38)], .12, "blu", .08, .06)
    disco(x - .43, -.42, .075, "salmone", .09, .06)
    striscia([(x + .28, -.02), (x + .50, .04), (x + .54, .20)], .12, "blu", .08, .06)
    for s in (-1, 1):
        asse(x + .55 + s * .02, .44, .032, .34, ar, .03, .09 + .010 * s, .01, s * 14)
        anello(x + .55 - s * .07, .24, .065, .020, "carminio", .04, .08)
    z = molle([(x - .22, .46), (x, .52), (x + .22, .46), (x + .22, .20), (x, .02), (x - .22, .20)], "salmone", .12, .06)
    for k in range(5):
        striscia([(x - .18 + .09 * k, .16), (x - .20 + .10 * k, .02), (x - .14 + .07 * k, -.08)], .075, ar, .05, z - .03)
    sagomato([poligono(26, .052)], .006, pittura("bianco", 0), z, .001, x - .09, .32)
    sagomato([poligono(18, .026)], .004, pittura("nero", 0), z + .006, .001, x - .085, .32)
    disco(x + .09, .32, .062, "nero", .014, z)
    filo([(x + .20, .24), (x + .09, .32), (x - .14, .46)], .010, "nero", z + .004)
    segno([(x - .05, .19), (x + .02, .17), (x + .08, .20)], .022, pittura("carminio", 0), z + .004)
    molle([(x - .42, .46), (x - .24, .66), (x, .80), (x + .24, .66), (x + .42, .46), (x, .54)], "nero", .13, .07)
    pezzo(stella(0, 0, 5, .07, .03), ar, .02, .20, x=x, y=.64)
    scritta("nero", "grigio", CINZEL, "Silver", "taglio · colore · piega", cn="bianco", cm="celeste", fm=JOSEFINO)


@insegna("casarano_charlotte")
def f():
    """Pub: la torta charlotte è un cerchio di boccali stretti dal nastro, con la schiuma per panna."""
    strada((3.2, 1.2))
    x = -.96
    be = liscio((.98, .66, .12), .05, 1., .1)
    for k in range(7):
        u = -.42 + .14 * k
        asse(x + u, -.12, .136, .60, be, .11 - .008 * abs(k - 3), .04, .05)
        uovo(x + u, .17, .068, .055, "bianco", .11, .046)
    for k, (u, v, q) in enumerate(((-.34, .28, .11), (-.16, .33, .13), (.04, .35, .14), (.22, .32, .12), (.36, .26, .10))):
        disco(x + u, v, q, "bianco", .12, .05 + .003 * k)
    disco(x + .02, .48, .070, "carminio", .09, .09)
    z = asse(x, -.18, 1.02, .15, "viola", .130, .042, .02)
    for s in (-1, 1):
        molle([(x, -.18), (x + s * .18, -.04), (x + s * .26, -.18), (x + s * .18, -.32)], "fucsia", .05, z - .01)
    disco(x, -.18, .055, "fucsia", .07, z - .01)
    uovo(x, -.46, .62, .06, pittura("bianco", 0, lucido=1.), .12, .03)
    scritta("viola", "giallo", OLEO, "Charlotte", "birre artigianali", y=0, x=.74, w=1.36)


@insegna("casarano_il_centrino")
def f():
    """Merceria: il centrino all'uncinetto della nonna, finito sul televisore: qui ha vinto lui, è più grande."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, -.04, 1.16, 1.20, legno("medio"), .08, .012, .08)
    asse(x - .08, -.14, .80, .80, liscio((.14, .24, .28), .06, .9, 0), .03, .09, .10)
    for v in (.0, -.16):
        disco(x + .46, v, .05, "nero", .05, .09)
    bi = pittura("bianco", 0, lucido=.1)
    Y = .34
    for n, q, d in ((16, .50, .085), (12, .34, .07), (8, .20, .055)):
        for k in range(n):
            g = math.radians(360 * k / n)
            anello(x + q * math.cos(g), Y + q * math.sin(g), d, .022, bi, .018, .135)
    for q in (.43, .28):
        anello(x, Y, q, .030, bi, .018, .137)
    for k in range(8):
        g = 45 * k
        filo([(x + .05 * math.cos(math.radians(g)), Y + .05 * math.sin(math.radians(g))), (x + .43 * math.cos(math.radians(g)), Y + .43 * math.sin(math.radians(g)))], .010, bi, .146, True)
    z = disco(x, Y, .11, bi, .03, .136)
    viso(x, Y + .01, .038, .022, z, "carminio")
    filo([(x + .50, .06), (x + .60, -.20), (x + .50, -.44), (x + .58, -.66)], .010, bi, .14)
    disco(x + .58, -.72, .13, "rosa", .12, .10)
    for g in (-30, 10, 50):
        filo([(x + .58 - .11 * math.cos(math.radians(g)), -.72 - .11 * math.sin(math.radians(g))), (x + .58 + .11 * math.cos(math.radians(g)), -.72 + .11 * math.sin(math.radians(g)))], .006, "bordeaux", .222, True)
    scritta("bianco", "bordeaux", PARISIENNE, "Il Centrino", "bottoni · filati · intimo", x=.78, w=1.34, cn="bordeaux", cm="bordeaux")


@insegna("casarano_sciccheria")
def f():
    """Parrucchiere: la gallinella col turbante e il collier, uscita dal casco più scicca di tutto il pollaio."""
    strada((3.2, 1.55))
    x = -.92
    z0 = duro([(x - .46, .14), (x - .42, .50), (x - .16, .70), (x + .16, .70), (x + .42, .50), (x + .46, .14)], pittura("celeste", 0, lucido=1.), .07, .016, .10)
    asse(x + .50, -.18, .05, 1.06, metallo("acciaio", .1), .05, .016, .02)
    molle([(x - .34, -.72), (x + .34, -.72), (x + .40, -.40), (x + .16, -.16), (x - .16, -.16), (x - .40, -.40)], "crema", .12, .04)
    for s in (-1, 1):
        molle([(x + s * .20, -.30), (x + s * .46, -.38), (x + s * .40, -.60), (x + s * .22, -.56)], "sabbia", .06, .12)
    z = molle([(x - .18, .24), (x + .18, .24), (x + .18, .0), (x + .14, -.22), (x - .14, -.22), (x - .18, .0)], "crema", .13, .06)
    for s in (-1, 1):
        segno([(x + s * .09 - .045, .11), (x + s * .09, .08), (x + s * .09 + .045, .11)], .020, pittura("nero", 0), z)
        for k in range(2):
            filo([(x + s * (.10 + .03 * k), .085), (x + s * (.12 + .045 * k), .050)], .007, "nero", z + .002, True)
    pezzo([(-.05, .03), (.05, .03), (0, -.07)], "arancio", .06, z, x=x, y=.0)
    uovo(x, -.11, .03, .05, "carminio", .05, z - .01)
    for k in range(4):
        uovo(x, .25 + .065 * k, .22 - .035 * k, .060, "fucsia" if k % 2 else "viola", .12, .07 + .003 * k, 8 * (-1) ** k)
    disco(x, .30, .045, metallo("oro", .05, .1, .08), .04, .19)
    for k in range(7):
        g = 200 + 140 * k / 6
        disco(x + .19 * math.cos(math.radians(g)), -.10 + .13 * math.sin(math.radians(g)), .032, pittura("bianco", 0, lucido=1.), .04, .17)
    scritta("notte", "fucsia", LIMELIGHT, "Sciccheria", "taglio · colore · piega", y=0, cn="rosa", cm="crema", fm=JOSEFINO)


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


@insegna("casarano_il_convento")
def f():
    """Bomboniere: la suorina confetto che lancia confetti: la clausura fa eccezione per i matrimoni."""
    strada((3.2, 1.9))
    x = -.92
    duro([(x - .30, .30), (x + .30, .30), (x + .50, -.82), (x - .50, -.82)], "nero", .10, .02, .08)
    duro([(x - .24, .06), (x + .24, .06), (x + .20, -.30), (x, -.40), (x - .20, -.30)], "bianco", .05, .09, .08)
    molle([(x - .38, .28), (x - .30, .74), (x, .88), (x + .30, .74), (x + .38, .28), (x, .10)], "nero", .09, .05)
    uovo(x, .44, .26, .32, "bianco", .06, .11)
    z = uovo(x, .43, .19, .25, pittura("cipria", 0, lucido=1.), .09, .12)
    viso(x, .46, .075, .040, z, "carminio")
    for s in (-1, 1):
        disco(x + s * .13, .36, .030, "rosa", .003, z - .002, .001)
    striscia([(x + .26, .02), (x + .50, .10), (x + .56, .38)], .15, "nero", .08, .07)
    disco(x + .57, .43, .075, "cipria", .09, .08)
    zs = molle([(x - .46, -.16), (x - .14, -.16), (x - .08, -.44), (x - .30, -.54), (x - .52, -.44)], "celeste", .11, .14)
    asse(x - .30, -.15, .22, .05, "rosa", .13, .14, .02)
    molle([(x - .44, -.06), (x - .30, -.16), (x - .16, -.06), (x - .30, .0)], "celeste", .08, .145)
    for k, (u, v, g, c) in enumerate(((.38, .66, 30, "rosa"), (.56, .78, -20, "bianco"), (.72, .62, 50, "celeste"), (.76, .30, 80, "bianco"), (.70, .02, 110, "rosa"), (.62, -.24, 60, "celeste"), (.74, -.46, 20, "bianco"), (.60, -.64, -30, "rosa"))):
        uovo(x + u, v, .070, .046, pittura(c, 0, lucido=1.), .05, .02 + .001 * k, g)
    scritta("celeste", "bianco", YESEVA, "Il Convento", "bomboniere · confetti", x=.84, w=1.22, cn="blu", cm="blu")


@insegna("casarano_endemico")
def f():
    """Alimentari: sotto la campana di vetro dell'orto botanico cresce una specie unica: il caciocavallo in fiore."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, -.72, 1.06, .16, legno("scuro"), .15, .02, .05)
    duro([(x - .36, -.66), (x + .36, -.66), (x + .28, -.48), (x - .28, -.48)], granuloso((.36, .22, .12), (.22, .12, .06), 10, .014, .9), .10, .04, .04)
    filo([(x, -.50), (x + .03, -.10), (x, .14)], .026, "verde", .07)
    for s, v, g in ((1, -.34, 24), (-1, -.22, 156), (1, -.06, 30)):
        pezzo(goccia(0, 0, .32, .13, 180), "verde" if s > 0 else "bosco", .04, .08, x=x + s * .18, y=v + .04, gradi=g)
    for k in range(8):
        g = 45 * k
        uovo(x + .23 * math.cos(math.radians(g)), .36 + .23 * math.sin(math.radians(g)), .15, .070, "mattone" if k % 2 else "carminio", .05, .08 + .001 * k, g)
    z = molle([(x - .08, .58), (x + .08, .58), (x + .06, .50), (x + .19, .34), (x, .16), (x - .19, .34), (x - .06, .50)], "giallo", .11, .10)
    viso(x, .36, .070, .036, z, "marrone")
    filo([(x - .07, .52), (x + .07, .52)], .012, corda_(), .19, True)
    a = [(x + .50 * math.cos(math.radians(g)), .30 + .54 * math.sin(math.radians(g))) for g in range(0, 181, 6)]
    p = [(x + .50, -.64)] + a + [(x - .50, -.64)]
    sagomato([gi(riga(p, .030))], .04, liscio((.84, .93, .95), .03, 1., 0), .13, .010)
    disco(x, .88, .045, liscio((.84, .93, .95), .03, 1., 0), .07, .12)
    filo([(x - .41, -.30), (x - .41, .24), (x - .36, .46)], .009, "bianco", .15)
    zt = asse(x, -.72, .60, .09, metallo("ottone", .1, .1, .08), .012, .172, .01)
    piatta("specie protetta", OSWALD, x, -.72, zt, .52, .055, pittura("nero", 0))
    scritta("bosco", "crema", YESEVA, "Endemico", "salumi · formaggi · pane", x=.76, w=1.34)


@insegna("casarano_fast_food_lento")
def f():
    """Paninoteca: l'hamburger lumaca col casco da corsa: velocissimo nelle intenzioni."""
    strada((3.2, 1.9))
    x = -.84
    asse(x + .04, -.60, 1.24, .17, "sabbia", .11, .03, .08)
    striscia([(x + .44, -.58), (x + .56, -.30), (x + .50, .04)], .19, "sabbia", .11, .032)
    b = x - .14
    cr = crosta()
    asse(b, -.42, .80, .17, cr, .14, .05, .07)
    asse(b, -.30, .86, .11, "marrone", .15, .05, .05)
    duro([(b - .42, -.24), (b + .42, -.24), (b + .30, -.32), (b + .10, -.25), (b - .10, -.34), (b - .30, -.25)], "giallo", .155, .052, .01)
    asse(b, -.20, .82, .07, "carminio", .15, .05, .03)
    molle([(b - .46, -.14), (b - .24, -.20), (b, -.14), (b + .24, -.20), (b + .46, -.14), (b + .30, -.08), (b - .30, -.08)], "verde", .155, .05)
    z = duro([(b - .40, -.10), (b + .40, -.10), (b + .36, .14), (b + .16, .30), (b - .16, .30), (b - .36, .14)], cr, .15, .05, .08)
    for u, v in ((-.18, .14), (-.02, .22), (.16, .12), (.02, .06), (-.24, .0), (.24, .0)):
        uovo(b + u, v, .026, .016, "crema", .008, z, 40 * u * 10)
    h = x + .52
    zt = disco(h, .18, .17, "sabbia", .12, .05)
    viso(h + .02, .16, .070, .042, zt, guarda=(.012, 0))
    pezzo([(h + .20 * math.cos(math.radians(g)), .22 + .20 * math.sin(math.radians(g))) for g in range(0, 181, 8)], "carminio", .14, .055)
    asse(h, .32, .06, .19, "bianco", .145, .056, .01)
    for s in (-1, 1):
        filo([(h + s * .08, .38), (h + s * .13, .56)], .014, "sabbia", .09)
        disco(h + s * .13, .57, .036, "nero", .05, .08)
    for v, l in ((.04, .20), (-.16, .14), (-.40, .18)):
        asse(x - .62, v, l * .7, .030, "arancio", .02, .012, .01)
    scritta("carminio", "giallo", BANGERS, ("Fast Food", "Lento"), "panini · patatine", x=.84, w=1.22, cn="crema")


@insegna("casarano_emjoy_pub")
def f():
    """Ristorante: la maniglia del bagno con l'omino che esulta: no, è la spina della birra, e balla coi boccali."""
    strada((3.2, 1.9))
    x = -.90
    ot = metallo("ottone", .06, .1, .06)
    asse(x, -.36, .30, .96, ot, .13, .04, .12)
    asse(x, -.82, .62, .08, ot, .12, .03, .03)
    asse(x, .06, 1.00, .14, ot, .12, .05, .06)
    for s, c in ((-1, "carminio"), (0, "verde"), (1, "blu")):
        h = .44 + .08 * (s == 0)
        z = duro([(x + s * .36 - .07, .14), (x + s * .36 + .07, .14), (x + s * .36 + .10, .14 + h), (x + s * .36, .22 + h), (x + s * .36 - .10, .14 + h)], c, .10, .06, .04)
        viso(x + s * .36, .14 + h * .70, .042, .028, z, "crema")
        filo([(x + s * .36, .0), (x + s * .36, -.10), (x + s * .36 + .0, -.16)], .028, ot, .14, True)
    for s in (-1, 1):
        u = x + s * .40
        anello(u + s * .17, -.48, .095, .030, liscio((.84, .92, .94), .03, 1., 0), .05, .07, 1.3)
        zb = asse(u, -.48, .30, .38, liscio((.98, .66, .12), .05, 1., .1), .11, .06, .03)
        for k in range(3):
            disco(u - .10 + .10 * k, -.29 + .02 * (k == 1), .075, "bianco", .12, .065 + .002 * k)
        viso(u, -.44, .060, .034, zb, "marrone")
    scritta("bosco", "ocra", BERK, "Enjoy Pub", "cucina salentina", legno=True)


@insegna("casarano_marilena")
def f():
    """Caffetteria: la barca Marilena ormeggiata nella tazza: la vela è un tovagliolo, il remo un cucchiaino."""
    strada((3.2, 1.9))
    x = -.92
    uovo(x, -.80, .66, .06, pittura("bianco", 0, lucido=1.), .13, .02)
    z = tazza(x, -.42, .50, "azzurro", .04)
    viso(x, -.48, .13, .058, z, "crema")
    for k in range(4):
        disco(x - .36 + .24 * k, -.10, .10, "bianco", .07, .16 + .002 * k)
    duro([(x - .44, .14), (x + .44, .14), (x + .30, -.08), (x - .28, -.08)], "carminio", .12, .09, .04)
    asse(x, .12, .84, .05, "crema", .13, .088, .02)
    piatta("Marilena", CAVEAT, x, .03, .213, .44, .09, pittura("crema", 0), peso=700)
    asse(x, .50, .035, .74, legno("medio"), .05, .07, .01)
    duro([(x + .04, .82), (x + .46, .22), (x + .04, .22)], "bianco", .04, .08, .02)
    duro([(x - .04, .74), (x - .34, .22), (x - .04, .22)], "giallo", .04, .08, .02)
    ac = metallo("acciaio", .05, .1, .08)
    striscia([(x + .34, .30), (x + .62, -.18)], .035, ac, .04, .22, True)
    uovo(x + .66, -.25, .09, .060, ac, .05, .215, -60)
    for u, v in ((-.58, .46), (-.44, .62)):
        filo([(x + u - .08, v + .02), (x + u - .03, v + .05), (x + u, v), (x + u + .03, v + .05), (x + u + .08, v + .02)], .010, "bianco", .02)
    scritta("blu", "giallo", LOBSTER, "Marilena", "caffè leccese · dolci", x=.80, w=1.28)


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


@insegna("casarano_app_e_punto")
def f():
    """Telefonia: lo smartphone sarto: i punti della cucitura gli tengono insieme lo schermo crepato."""
    strada((3.2, 1.9))
    x = -.90
    asse(x, .0, .90, 1.70, "nero", .10, .02, .14)
    z = asse(x, .02, .78, 1.42, "azzurro", .010, .118, .05)
    asse(x, .80, .18, .024, "grigio", .006, .12, .01)
    p = [(x - .36, .44), (x - .12, .30), (x - .04, .12), (x + .18, .04), (x + .37, -.16)]
    filo(p, .008, "nero", z, True)
    for a, b in zip(p, p[1:]):
        for t in (.25, .75):
            u, v = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            g = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
            filo([(u - .05 * math.cos(g), v - .05 * math.sin(g)), (u + .05 * math.cos(g), v + .05 * math.sin(g))], .010, "carminio", z + .004, True)
    viso(x, -.34, .14, .070, z, "blu", guarda=(.020, .020))
    for s, c in ((-1, "giallo"), (1, "verde")):
        asse(x + s * .22, .56, .17, .17, c, .016, z, .04)
    filo([(x + .37, -.16), (x + .56, -.02), (x + .62, .26)], .012, "carminio", .15)
    asse(x + .60, .46, .030, .46, metallo("acciaio", .05, .1, .08), .03, .13, .014, -14)
    uovo(x - .50, -.56, .11, .14, metallo("ottone", .1, .1, .08), .10, .11)
    for i in range(3):
        for j in range(3):
            disco(x - .55 + .05 * i, -.62 + .06 * j, .010, "marrone", .003, .222, .0005)
    scritta("giallo", "nero", AUDIO, ("App", "e Punto"), "smartphone · ricariche", x=.80, w=1.28, cn="nero", c2="carminio", cm="nero")


@insegna("casarano_big_ben_pizza")
def f():
    """Pizzeria: l'orologio di Londra col quadrante di pizza: le lancette segnano sempre ora di cena."""
    strada((3.2, 1.9))
    x = -.90
    pi = granuloso((.86, .72, .48), (.70, .56, .34), 14, .005, .8)
    asse(x, -.30, .76, 1.14, pi, .10, .02, .02)
    for k in range(5):
        asse(x - .28 + .14 * k, -.58, .05, .48, "cacao", .006, .12, .02)
    duro([(x - .46, .52), (x + .46, .52), (x + .12, .78), (x + .03, .90), (x - .03, .90), (x - .12, .78)], "bosco", .13, .025, .015)
    asse(x, .50, 1.00, .07, metallo("oro", .1, .1, .08), .15, .022, .02)
    z = disco(x, .10, .48, crosta(), .09, .09)
    zz = disco(x, .10, .395, "carminio", .012, z - .003)
    zc = disco(x, .10, .35, "crema", .006, zz - .001)
    for k in range(12):
        g = 30 * k
        if k % 3 == 0:
            disco(x + .295 * math.cos(math.radians(g)), .10 + .295 * math.sin(math.radians(g)), .045, "carminio", .014, zc)
        else:
            uovo(x + .295 * math.cos(math.radians(g)), .10 + .295 * math.sin(math.radians(g)), .036, .018, "verde", .010, zc, g)
    viso(x, .15, .10, .046, zc, giu=.20)
    for g, l in ((60, .20), (90, .27)):
        asse(x + l / 2 * math.cos(math.radians(g)), .10 + l / 2 * math.sin(math.radians(g)), l, .030, "nero", .010, zc + .014, .012, g)
    disco(x, .10, .030, metallo("oro"), .024, zc + .014)
    scritta("nero", "ocra", ALFA, ("Big Ben", "Pizza"), "pizze · rustici · panzerotti", cn="crema", x=.76, w=1.34)


@insegna("casarano_vaporetto")
def f():
    """Tabacchi: il vaporetto del canale col sigaro per fumaiolo, e un piccione che non ha timbrato."""
    strada((3.2, 1.9))
    Y = .20
    z = duro([(-1.36, Y + .04), (1.40, Y + .04), (1.22, Y - .36), (-1.26, Y - .36)], "nero", .13, .05, .06)
    asse(.02, Y - .02, 2.72, .09, "giallo", .14, .048, .02)
    z2 = asse(-.10, Y + .22, 1.90, .36, "bianco", .11, .04, .03)
    for k in range(6):
        zf = asse(-.90 + .32 * k, Y + .22, .24, .22, "celeste", .008, z2, .02)
        if k in (1, 3, 4):
            zt = disco(-.90 + .32 * k, Y + .18, .078, ("", "salmone", "", "sabbia", "salmone")[k], .03, zf)
            viso(-.90 + .32 * k, Y + .19, .028, .016, zt)
    asse(-.10, Y + .43, 2.04, .07, "carminio", .13, .035, .02)
    ta = granuloso((.46, .26, .13), (.32, .17, .08), 16, .006, .7)
    asse(.30, Y + .56, .15, .30, ta, .13, .03, .05)
    asse(.30, Y + .50, .158, .05, metallo("oro"), .135, .03, .01)
    LUCI.append(pannello(rett(.13, .035, .015), acceso((1., .36, .08), 1.2), .05, .07, x=.30, y=Y + .705, smusso=.01))
    for k, (u, v, q) in enumerate(((.46, .58, .06), (.62, .62, .085), (.84, .60, .10))):
        disco(u, Y + v - .04, q, "bianco", .05, .02 + .002 * k)
    b, c = -.86, Y + .56
    zp = molle([(b - .16, c - .02), (b - .04, c + .08), (b + .08, c + .05), (b + .10, c - .08), (b - .06, c - .09)], "grigio", .08, .06)
    zt = disco(b + .10, c + .09, .062, "ardesia", .08, .065)
    occhi(b + .115, c + .10, .0001, .022, zt, (.004, 0))
    pezzo([(b + .15, c + .11), (b + .22, c + .08), (b + .15, c + .06)], "arancio", .04, .08)
    viso(1.00, Y - .18, .075, .042, z, "crema")
    for k in range(6):
        filo([(-1.44 + .42 * k, Y - .40), (-1.34 + .42 * k, Y - .35), (-1.24 + .42 * k, Y - .40), (-1.13 + .42 * k, Y - .36), (-1.03 + .42 * k, Y - .40)], .020, "azzurro" if k % 2 else "petrolio", .17 + .002 * k)
    scritta("bordeaux", "ocra", SANCREEK, "Vaporetto", "sali e tabacchi", x=0, w=2.40, y=-.60, h=.64, cn="crema")


@insegna("casarano_gi_er")
def f():
    """Parrucchiere: la G e la R che si fanno la piega a vicenda: la G ha il phon, la R la spazzola."""
    strada((3.2, 1.9))
    x = -.90
    a, b = x - .32, x + .36
    p = [(a + .26 * math.cos(math.radians(g)), .06 + .42 * math.sin(math.radians(g))) for g in range(48, 331, 12)]
    striscia(p + [(a + .25, .0), (a + .02, .0)], .17, "viola", .12, .04, True)
    for k in range(4):
        striscia([(a - .16 + .10 * k, .46), (a - .24 + .10 * k, .66), (a - .12 + .10 * k, .80 - .03 * k)], .07, "giallo", .07, .03 + .003 * k)
    asse(b - .18, .0, .17, .94, "fucsia", .12, .04, .04)
    striscia([(b - .18, .38), (b + .10, .38), (b + .20, .22), (b + .10, .04), (b - .16, .04)], .16, "fucsia", .12, .0405)
    striscia([(b - .04, .02), (b + .20, -.44)], .17, "fucsia", .12, .041, True)
    for k in range(5):
        disco(b - .20 + .09 * k, .52 + .04 * (k % 2), .085, "marrone", .10, .03 + .002 * k)
    occhi(a - .17, .18, .050, .040, .17, (.010, 0))
    occhi(b - .18, .20, .046, .038, .17, (-.010, 0))
    segno([(a - .24, -.04), (a - .18, -.08), (a - .12, -.06)], .020, pittura("crema", 0), .168)
    segno([(b - .23, -.02), (b - .18, -.06), (b - .13, -.02)], .020, pittura("crema", 0), .168)
    asse(a + .06, -.56, .30, .18, "azzurro", .10, .08, .08)
    asse(a + .0, -.72, .09, .22, "azzurro", .08, .085, .03, -10)
    asse(a + .24, -.56, .08, .13, "nero", .11, .078, .02)
    for v in (-.05, 0, .05):
        filo([(a + .32, -.56 + v), (a + .40, -.55 + v * 1.4), (a + .47, -.57 + v * 1.8)], .009, "bianco", .10)
    scritta("nero", "fucsia", BOWLBY, "Gi Er", "taglio · piega", cn="crema", cm="rosa", x=.84, w=1.22)


@insegna("casarano_garibalda")
def f():
    """Pasticceria: l'eroina dei due mondi, dolce e salato: barba di panna, poncho di pan di Spagna."""
    strada((3.2, 1.9))
    x = -.90
    pa = granuloso((.96, .78, .42), (.86, .62, .28), 12, .006, .8)
    duro([(x - .18, .0), (x + .18, .0), (x + .60, -.72), (x - .60, -.72)], pa, .11, .03, .06)
    for k, c in enumerate(("carminio", "bianco", "verde")):
        w = .36 + .13 * k
        duro([(x - w + .06, -.32 - .13 * k), (x + w - .06, -.32 - .13 * k), (x + w, -.40 - .13 * k), (x - w, -.40 - .13 * k)], c, .006, .138, .008, .002)
    for k in range(9):
        disco(x - .56 + .14 * k, -.74, .065, "bianco", .08, .07)
    z = molle([(x - .24, .46), (x, .52), (x + .24, .46), (x + .24, .18), (x, .0), (x - .24, .18)], "salmone", .12, .06)
    viso(x, .32, .10, .050, z, giu=.14)
    for k, (u, v, q) in enumerate(((-.25, .18, .085), (-.19, .04, .10), (-.07, -.05, .10), (.07, -.05, .10), (.19, .04, .10), (.25, .18, .085), (0, .02, .09))):
        disco(x + u, v, q, "bianco", .10, .08 + .002 * k)
    disco(x, .26, .035, "rosa", .04, z - .01)
    segno([(x - .05, .12), (x, .095), (x + .05, .12)], .020, pittura("carminio", 0), .184)
    uovo(x, .54, .32, .055, "nero", .13, .065)
    asse(x, .66, .48, .24, "nero", .12, .06, .06)
    asse(x, .60, .49, .05, metallo("oro", .1, .1, .08), .126, .06, .01)
    disco(x + .12, .72, .055, "carminio", .06, .15)
    for u, v in ((-.56, .52), (.56, .50)):
        uovo(x + u, v, .13, .09, crosta(), .07, .03, 20 if u < 0 else -20)
        uovo(x + u, v, .07, .045, "giallo", .006, .102, 20 if u < 0 else -20)
    scritta("carminio", "crema", BERK, "Garibalda", "pasticciotti · dolci salentini", cn="crema")


@insegna("casarano_marcellina")
def f():
    """Fiori: il cesto di Marcellina, una rana innaffiatrice seduta tra i tulipani con la pioggia in tasca."""
    strada((3.2, 1.9))
    x = -.90
    for k, (u, h, c) in enumerate(((-.54, .46, "carminio"), (-.34, .66, "giallo"), (.34, .66, "fucsia"), (.54, .46, "arancio"))):
        filo([(x + u * .8, -.50), (x + u, h - .16)], .018, "verde", .03)
        pezzo(goccia(0, 0, .34, .10, 250 if u < 0 else 290), "bosco", .03, .032, x=x + u * .88, y=-.14)
        duro([(x + u - .12, h + .14), (x + u - .06, h + .04), (x + u, h + .15), (x + u + .06, h + .04), (x + u + .12, h + .14), (x + u + .11, h - .08), (x + u, h - .16), (x + u - .11, h - .08)], c, .07, .04, .02)
    ve = "verde"
    molle([(x - .24, .04), (x + .24, .04), (x + .32, -.30), (x + .24, -.54), (x - .24, -.54), (x - .32, -.30)], ve, .11, .06)
    for s in (-1, 1):
        disco(x + s * .15, .40, .11, ve, .11, .065)
    z = uovo(x, .20, .32, .22, ve, .13, .07)
    for s in (-1, 1):
        sagomato([poligono(28, .078)], .006, pittura("bianco", 0), z, .001, x + s * .15, .40)
        sagomato([poligono(20, .038)], .004, pittura("nero", 0), z + .006, .001, x + s * .15, .40)
        disco(x + s * .23, .16, .040, "rosa", .003, z, .001)
    segno([(x - .17, .16), (x, .07), (x + .17, .16)], .026, pittura("bosco", 0), z)
    zc = duro([(x - .58, -.38), (x + .58, -.38), (x + .44, -.84), (x - .44, -.84)], legno("medio"), .13, .07, .04)
    for j in range(3):
        for k in range(7):
            asse(x - .42 + .14 * k, -.48 - .13 * j, .115, .050, "ocra" if (j + k) % 2 else "sabbia", .012, zc - .002, .015)
    asse(x, -.37, 1.24, .08, legno("scuro"), .16, .065, .03)
    zi = asse(x + .30, -.10, .22, .20, "azzurro", .08, .19, .03)
    filo([(x + .40, -.12), (x + .54, -.02), (x + .58, .04)], .020, "azzurro", .22)
    for k in range(3):
        pezzo(goccia(0, 0, .07, .040, 90), "celeste", .02, .20, x=x + .58 + .05 * (k - 1), y=-.06 - .07 * k)
    scritta("petrolio", "rosa", OLEO, "Marcellina", "fiori · piante", x=.80, w=1.28)


@insegna("casarano_miraggio_pulito")
def f():
    """Lavanderia: nel deserto di sabbia l'oasi è una tinozza con la camicia stesa fra due palme."""
    strada((3.2, 1.9))
    x = -.90
    z0 = asse(x, .02, 1.34, 1.66, "giallo", .03, .012, .04)
    disco(x + .36, .58, .16, "bianco", .010, z0)
    sa = granuloso((.94, .78, .50), (.84, .64, .34), 30, .008, .95)
    duro([(x - .67, -.30), (x - .30, -.16), (x + .10, -.32), (x + .40, -.20), (x + .67, -.34), (x + .67, -.81), (x - .67, -.81)], sa, .05, .03, .03)
    for s, h in ((-1, .34), (1, .24)):
        u = x + s * .50
        striscia([(u, -.44), (u - s * .05, -.10), (u - s * .02, h)], .075, legno("medio"), .06, .06)
        for k, g in enumerate((15, 60, 120, 165, 200, -20)):
            pezzo(goccia(0, 0, .30, .085, 180), "verde" if k % 2 else "bosco", .03, .10 + .002 * k, x=u - s * .02 + .11 * math.cos(math.radians(g)), y=h + .11 * math.sin(math.radians(g)), gradi=g)
    filo([(x - .50, .16), (x, .08), (x + .48, .12)], .008, corda_(), .10)
    zc = duro([(x - .18, .12), (x + .18, .12), (x + .30, -.04), (x + .22, -.11), (x + .15, -.04), (x + .15, -.30), (x - .15, -.30), (x - .15, -.04), (x - .22, -.11), (x - .30, -.04)], "bianco", .05, .11, .02)
    viso(x, -.02, .055, .032, zc, "azzurro")
    for v in (-.14, -.22):
        disco(x, v, .012, "celeste", .003, zc, .0005)
    zt = duro([(x - .38, -.42), (x + .38, -.42), (x + .30, -.72), (x - .30, -.72)], metallo("acciaio", .08, .1, .1), .12, .09, .03)
    for k, (u, v, q) in enumerate(((-.26, -.40, .08), (-.10, -.36, .10), (.08, -.37, .09), (.25, -.40, .08), (.16, -.24, .04), (-.20, -.22, .035))):
        disco(x + u, v, q, liscio((.86, .94, .98), .03, 1., 0), .08, .10 + .002 * k)
    scritta("azzurro", "giallo", SHRIK, ("Miraggio", "Pulito"), "lavaggio · stiro", x=.80, w=1.28, cn="bianco")


@insegna("casarano_ripetenti_del_mare")
def f():
    """Sport: il banco di pesci è un banco di scuola: il ripetente ha le pinne, la maschera e il zero in pagella."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("medio")
    asse(x, -.36, 1.24, .12, le, .15, .05, .03)
    for s in (-1, 1):
        asse(x + s * .50, -.62, .08, .42, metallo("acciaio", .1), .08, .04, .02)
    z = molle([(x - .36, .30), (x, .52), (x + .34, .30), (x + .38, -.04), (x + .28, -.32), (x - .30, -.32), (x - .40, -.04)], "azzurro", .13, .06)
    pezzo([(x - .12, .48), (x + .08, .80), (x + .20, .44)], "blu", .07, .05)
    molle([(x - .24, -.02), (x, .04), (x + .24, -.02), (x + .20, -.31), (x - .20, -.31)], "celeste", .010, z - .003)
    asse(x, .20, .64, .30, "nero", .05, z - .02, .12)
    zm = asse(x, .20, .52, .19, liscio((.82, .92, .96), .03, 1., 0), .010, z + .028, .08)
    occhi(x, .20, .13, .062, zm, (.016, -.010))
    segno([(x - .11, .0), (x, .03), (x + .11, .0)], .026, pittura("notte", 0), z + .008)
    filo([(x + .44, .0), (x + .52, .30), (x + .50, .76)], .032, "arancio", .09)
    asse(x + .50, .78, .09, .09, "carminio", .09, .07, .02)
    for s in (-1, 1):
        pezzo([(x + s * .34, .02), (x + s * .60, -.14), (x + s * .40, -.20)], "blu", .06, .12)
    zf = asse(x - .47, .50, .28, .36, "bianco", .020, .03, .01, 10)
    piatta("0", CAVEAT, x - .47, .52, zf, None, .22, pittura("rosso", 0), peso=700, gradi=10)
    for s in (-1, 1):
        duro([(x + s * .12 - .05, -.44), (x + s * .12 + .05, -.44), (x + s * .26 + .12, -.82), (x + s * .26 - .12, -.82)], "giallo", .06, .07 + .004 * s, .03)
    scritta("blu", "giallo", BANGERS, ("Ripetenti", "del Mare"), "articoli sportivi", x=.80, w=1.28)


@insegna("casarano_colpo_di_sole")
def f():
    """Pizzeria: il sole che ha preso un colpo di sole: impacco in fronte, termometro, e la pizza lo sventola."""
    strada((3.2, 1.85))
    x = -.94
    for k in range(14):
        g = 360 * k / 14
        pezzo([(0, .075), (.20 if k % 2 else .28, 0), (0, -.075)], "giallo" if k % 2 else "arancio", .05, .02, x=x + .45 * math.cos(math.radians(g)), y=.04 + .45 * math.sin(math.radians(g)), gradi=g)
    z = disco(x, .04, .45, "arancio", .13, .04)
    for s in (-1, 1):
        disco(x + s * .27, -.06, .080, "carminio", .004, z, .001)
        p = [(x + s * .16 + (.085 - .00012 * g) * math.cos(math.radians(g)), .12 + (.085 - .00012 * g) * math.sin(math.radians(g))) for g in range(0, 631, 30)]
        filo(p, .012, "nero", z + .002)
    uovo(x, -.16, .080, .055, "bordeaux", .006, z)
    filo([(x + .02, -.15), (x + .26, -.30)], .020, "bianco", z + .02, True)
    disco(x + .03, -.155, .024, "carminio", .03, z + .01)
    duro([(x - .30, .30), (x + .30, .36), (x + .26, .52), (x - .26, .46)], "bianco", .08, z - .04, .05)
    asse(x, .41, .46, .025, "azzurro", .004, z + .042, .006, 5)
    for k, (u, v) in enumerate(((-.38, .36), (-.44, .20), (.40, .34))):
        pezzo(goccia(0, 0, .10, .060, 90), "celeste", .03, .15, x=x + u, y=v)
    b = x + .58
    cr = crosta()
    zf = duro([(b - .12, -.28), (b + .20, -.12), (b - .02, -.74)], "giallo", .06, .16, .02)
    asse(b + .05, -.19, .42, .10, cr, .09, .155, .045, 26)
    for u, v in ((.02, -.34), (-.02, -.50), (.08, -.28)):
        disco(b + u, v, .036, "carminio", .010, zf)
    for s in (-1, 1):
        filo([(b - .20, -.66 + .07 * s), (b - .26, -.60 + .07 * s), (b - .28, -.52 + .07 * s)], .010, "bianco", .17)
    scritta("bordeaux", "giallo", LILITA, ("Colpo", "di Sole"), "pizze · rustici · panzerotti", x=.82, w=1.24, cn="crema")


@insegna("casarano_danicafe")
def f():
    """Bar: il chicco di caffè pugile, campione dei pesi macchiati: cintura d'oro e guantoni a tazzina."""
    strada((3.2, 1.9))
    x = -.90
    ca = pittura("marrone", .02, lucido=.9)
    for s in (-1, 1):
        asse(x + s * .15, -.62, .11, .30, ca, .08, .04, .04)
        duro([(x + s * .15 - .08, -.72), (x + s * .15 + .08, -.72), (x + s * .15 + .08 + .07 * (s > 0), -.84), (x + s * .15 - .08 - .07 * (s < 0), -.84)], "carminio", .10, .035, .02)
        striscia([(x + s * .32, .08), (x + s * .56, .10), (x + s * .50, .40)], .10, ca, .08, .06)
    z = uovo(x, .10, .38, .54, ca, .14, .05)
    segno([(x + .02, .60), (x - .05, .44), (x + .03, .30)], .030, pittura("nero", 0), z)
    viso(x, .20, .13, .062, z, "crema")
    for s in (-1, 1):
        segno([(x + s * .05, .27), (x + s * .20, .32)], .028, pittura("nero", 0), z + .010)
        tazza(x + s * .47, .56, .12, "carminio", .11, manico=s)
    duro([(x - .38, -.20), (x + .38, -.20), (x + .32, -.50), (x + .04, -.50), (x, -.42), (x - .04, -.50), (x - .32, -.50)], "azzurro", .15, .048, .03)
    asse(x, -.16, .78, .11, "nero", .155, .046, .03)
    uovo(x, -.16, .15, .11, metallo("oro", .05, .1, .08), .04, .19)
    pezzo(stella(0, 0, 5, .06, .025), "carminio", .010, .230, .003, x=x, y=-.16)
    scritta("nero", "ocra", BOWLBY, "Danicafè", "caffè · aperitivi", cn="crema")


@insegna("casarano_giallo_limone")
def f():
    """Giocattoli: il limone a rotelle che si tira con lo spago, con l'anatroccolo limone in coda."""
    strada((3.2, 1.9))
    x, Y = -.80, .18
    gi_ = pittura("giallo", .0, lucido=.9)
    z = molle([(x - .62, Y), (x - .46, Y + .10), (x - .30, Y + .30), (x, Y + .38), (x + .30, Y + .30), (x + .46, Y + .10), (x + .62, Y), (x + .46, Y - .10), (x + .30, Y - .28), (x, Y - .34), (x - .30, Y - .28), (x - .46, Y - .10)], gi_, .14, .05)
    viso(x + .16, Y + .08, .11, .062, z, guarda=(.014, 0))
    for u, v in ((-.24, .14), (-.34, -.04), (-.14, -.16), (-.10, .22), (-.24, -.12)):
        disco(x + u, Y + v, .014, "ocra", .003, z, .0005)
    uovo(x - .10, Y + .46, .16, .07, "verde", .05, .07, 24)
    def ruote(u, d, q, c):
        for s in (-1, 1):
            zr = disco(u + s * d, Y - .40, q, c, .09, .09)
            disco(u + s * d, Y - .40, q * .4, "crema", .012, zr)
    ruote(x, .28, .15, "carminio")
    a = .38
    filo([(x + .60, Y), (.0, Y - .14), (a - .24, Y - .10)], .012, corda_(), .09)
    zb = molle([(a - .24, Y - .06), (a - .04, Y - .12), (a + .20, Y - .02), (a + .22, Y - .22), (a + .08, Y - .32), (a - .16, Y - .30)], gi_, .11, .06)
    zt = disco(a - .12, Y + .06, .14, gi_, .12, .065)
    occhi(a - .15, Y + .10, .0001, .036, zt, (-.008, 0))
    pezzo([(a - .24, Y + .08), (a - .38, Y + .04), (a - .24, Y + .0)], "arancio", .06, .09)
    ruote(a, .12, .09, "azzurro")
    for k, (c, t) in enumerate((("carminio", "A"), ("azzurro", "B"), ("verde", "C"))):
        u, v = ((.86, Y - .34), (1.20, Y - .34), (1.02, Y - .02))[k]
        zc = asse(u, v, .29, .29, c, .13, .03, .03)
        piatta(t, FREDOKA, u, v, zc, None, .17, pittura("crema", 0))
    for u, v, q in ((.72, .78, .05), (1.28, .58, .06), (.24, .74, .05)):
        pezzo(stella(0, 0, 5, q, q * .42), "arancio", .02, .012, x=u, y=v)
    scritta("bosco", "giallo", FREDOKA, "Giallo Limone", "giochi · giocattoli", x=0, w=2.60, y=-.62, h=.56, cn="giallo", cm="crema")


@insegna("casarano_direttissima")
def f():
    """Pizzeria: il treno rapido che esce dal forno: la galleria è di mattoni, i vagoni sono tranci."""
    strada((3.2, 1.75))
    x, Y = -1.00, .10
    for k in range(11):
        g = 180 * k / 10
        asse(x + .50 * math.cos(math.radians(g)), Y + .02 + .50 * math.sin(math.radians(g)), .17, .145, "mattone" if k % 2 else "terracotta", .14, .03, .01, g)
    for s in (-1, 1):
        for k in range(2):
            asse(x + s * .50, Y - .13 - .15 * k, .17, .14, "terracotta" if k else "mattone", .14, .03, .01)
    pezzo([(x - .42, Y - .28), (x + .42, Y - .28)] + [(x + .42 * math.cos(math.radians(g)), Y + .02 + .42 * math.sin(math.radians(g))) for g in range(0, 181, 10)], "nero", .02, .02)
    LUCI.append(pannello(goccia(0, 0, .40, .26, 90), acceso((1., .46, .10), .9), .010, .045, x=x - .10, y=Y + .10, smusso=.003))
    asse(.26, Y - .33, 2.40, .035, metallo("acciaio", .1), .06, .03, .01)
    cr = crosta()
    for u in (-.56, .0):
        asse(u, Y - .10, .48, .26, cr, .12, .07, .04)
        asse(u, Y + .04, .46, .09, "carminio", .13, .068, .03)
        for e in (-.15, 0, .15):
            disco(u + e, Y + .07, .050, "crema", .135, .07)
        for e in (-.14, .14):
            disco(u + e, Y - .25, .070, "nero", .10, .08)
    for u in (-.28, .28):
        asse(u, Y - .14, .10, .04, "nero", .06, .09, .01)
    z = duro([(.34, Y - .22), (1.34, Y - .22), (1.42, Y - .10), (1.14, Y + .20), (.34, Y + .26)], "verde", .14, .07, .07)
    duro([(.36, Y - .09), (1.34, Y - .09), (1.36, Y - .16), (.36, Y - .16)], "crema", .006, z, .01)
    duro([(1.00, Y + .14), (1.13, Y + .13), (1.27, Y - .02), (1.00, Y - .02)], "celeste", .008, z, .02)
    occhi(1.10, Y + .05, .050, .034, z + .008, (.008, 0))
    for e in (.52, .86):
        asse(e, Y + .06, .22, .15, "giallo", .008, z, .03)
    for u in (.56, .86, 1.14):
        disco(u, Y - .25, .070, "nero", .10, .08)
    for v, l in ((.44, .40), (.56, .26), (.34, .22)):
        asse(.70 - l * .4, Y + v, l, .026, "bianco", .02, .012, .01)
    scritta("bordeaux", "crema", ALFA, "Direttissima", "forno a legna", x=0, w=2.60, y=-.54, h=.60, cn="crema")


@insegna("casarano_le_palmente")
def f():
    """Caffè: le due palme che si abbracciano a forma di cuore, con l'amaca e l'arancia che ci dorme dentro."""
    strada((3.2, 1.85))
    x = -.90
    uovo(x, -.76, .66, .10, granuloso((.94, .78, .50), (.84, .64, .34), 30, .008, .95), .10, .02)
    for s in (-1, 1):
        p = [(x + s * .10, -.74), (x + s * .46, -.30), (x + s * .48, .10), (x + s * .24, .38)]
        striscia(p, .10, legno("medio"), .08, .04)
        for k in range(7):
            t = curva(p, False, 10)[3 + 4 * k]
            asse(t[0], t[1], .11, .018, "cacao", .084, .04, .006, s * (-40 + 24 * k) + 20)
        for k, g in enumerate((-30, 10, 50, 95, 140, 185)):
            a = g if s > 0 else 180 - g
            pezzo(goccia(0, 0, .36, .11, 180), "verde" if k % 2 else "bosco", .035, .11 + .002 * k, x=x + s * .24 + .14 * math.cos(math.radians(a)), y=.42 + .14 * math.sin(math.radians(a)), gradi=a)
        for k in range(2):
            disco(x + s * (.20 + .08 * k), .34, .050, "marrone", .07, .13)
    molle([(x - .42, .0), (x - .16, -.18), (x + .16, -.18), (x + .42, .0), (x + .18, -.32), (x - .18, -.32)], "carminio", .08, .13)
    z = disco(x, -.08, .17, "arancio", .12, .10)
    for s in (-1, 1):
        segno([(x + s * .065 - .035, -.04), (x + s * .065, -.065), (x + s * .065 + .035, -.04)], .016, pittura("marrone", 0), z)
    disco(x, -.12, .022, "bordeaux", .004, z, .001)
    uovo(x + .05, .11, .055, .026, "verde", .03, .15, 30)
    scritta("petrolio", "giallo", LECKERLI, "Le Palmente", "colazioni · centrifugati", x=.78, w=1.32)


@insegna("casarano_pappagallo")
def f():
    """Calzature: il pappagallo con una scarpa diversa per zampa, e una terza in testa per cresta."""
    strada((3.2, 1.55))
    x = -.94
    for k, c in enumerate(("giallo", "azzurro", "carminio")):
        striscia([(x - .18, -.20), (x - .36 - .05 * k, -.44 + .06 * k), (x - .52 - .05 * k, -.54 + .13 * k)], .10, c, .05, .03 + .004 * k)
    z = molle([(x - .18, .36), (x + .06, .46), (x + .24, .30), (x + .28, -.04), (x + .14, -.34), (x - .14, -.34), (x - .26, -.04)], "verde", .13, .05)
    molle([(x - .24, .12), (x - .06, .14), (x - .04, -.14), (x - .20, -.36), (x - .30, -.14)], "azzurro", .04, z - .01)
    disco(x + .09, .28, .125, "bianco", .010, z - .002)
    occhi(x + .09, .29, .0001, .058, z + .010, (.012, 0))
    molle([(x + .20, .36), (x + .40, .32), (x + .44, .10), (x + .34, .16), (x + .22, .16)], "nero", .09, .09)
    def scarpa(u, v, c, t):
        duro([(u - .12, v + .12), (u + .0, v + .12), (u + .05, v + .03), (u + .19, v - .02), (u + .20, v - .09), (u - .13, v - .09)], c, .11, .06, .025)
        asse(u + .035, v - .095, .34, .04, t, .12, .058, .01)
        for e in range(2):
            filo([(u - .01 + .05 * e, v + .07 - .03 * e), (u + .05 + .05 * e, v + .10 - .03 * e)], .008, t, .165, True)
    for s, c, t in ((-1, "carminio", "bianco"), (1, "giallo", "nero")):
        filo([(x + s * .10, -.32), (x + s * .13, -.48)], .022, "arancio", .08, True)
        scarpa(x + s * .15 + .0, -.58, c, t)
    scarpa(x + .0, .60, "fucsia", "crema")
    scritta("bosco", "giallo", CHANGO, "Pappagallo", "scarpe · borse", y=0, x=.76, w=1.34)


@insegna("casarano_pane_poesia")
def f():
    """Panificio: il poeta filone col calamaio e la penna d'oca, che scrive versi sulla pergamena di pasta."""
    strada((3.2, 1.9))
    x = -.90
    cr = crosta()
    duro([(x - .32, .0), (x + .32, .0), (x + .44, -.56), (x - .44, -.56)], "viola", .10, .03, .06)
    molle([(x - .18, .04), (x, -.02), (x + .18, .04), (x + .10, -.22), (x, -.14), (x - .10, -.22)], "crema", .05, .12)
    z = asse(x, .34, .44, .72, cr, .13, .05, .20)
    viso(x, .32, .10, .050, z, guarda=(.010, -.012))
    molle([(x - .28, .58), (x - .12, .80), (x + .24, .82), (x + .36, .62), (x + .10, .60)], "viola", .11, .07)
    striscia([(x + .22, .74), (x + .46, .80), (x + .58, .64)], .05, "giallo", .03, .12)
    striscia([(x + .32, -.10), (x + .54, -.24), (x + .34, -.42)], .12, "viola", .08, .11)
    disco(x + .31, -.44, .065, cr, .08, .12)
    pezzo(goccia(0, 0, .52, .13, 270), "bianco", .03, .16, x=x + .42, y=-.10, gradi=-24)
    filo([(x + .26, -.54), (x + .48, .08)], .008, "tortora", .195, True)
    zp = asse(x - .06, -.66, 1.12, .32, "crema", .07, .10, .03)
    for s in (-1, 1):
        asse(x - .06 + s * .56, -.66, .09, .38, "sabbia", .11, .09, .04)
    piatta("O pane, o mio pane", CAVEAT, x - .06, -.60, zp, .92, .10, pittura("marrone", 0), peso=700)
    piatta("che crosta che tieni", CAVEAT, x - .06, -.72, zp, .92, .10, pittura("marrone", 0), peso=700)
    scritta("bordeaux", "ocra", PLAYBALL, "Pane & Poesia", "pane di grano duro · taralli", x=.78, w=1.34, legno=True)


@insegna("casarano_ferramenta_del_gusto")
def f():
    """Ristorante: la cassetta degli attrezzi del cuoco: martello di melanzana, chiave-forchetta, viti di fusilli."""
    strada((3.2, 1.9))
    x = -.90
    ac = metallo("acciaio", .05, .1, .08)
    asse(x - .34, .30, .075, .70, legno("chiaro"), .07, .05, .03, 8)
    molle([(x - .62, .62), (x - .40, .74), (x - .12, .72), (x - .10, .60), (x - .36, .58), (x - .58, .52)], liscio((.28, .10, .34), .04, 1., 0), .12, .05)
    molle([(x - .14, .74), (x - .02, .76), (x - .04, .58), (x - .14, .58)], "verde", .12, .055)
    asse(x + .08, .26, .085, .64, ac, .05, .05, .02)
    asse(x + .08, .60, .24, .10, ac, .05, .05, .04)
    for u in (-.095, -.032, .032, .095):
        asse(x + .08 + u, .74, .030, .22, ac, .05, .05, .01)
    fu = pittura("giallo", .0, lucido=.5)
    for k in range(6):
        asse(x + .40 + .012 * (-1) ** k, .06 + .095 * k, .19, .070, fu if k % 2 else "ocra", .09, .05 + .002 * k, .03, 26)
    uovo(x + .40, .66, .13, .060, fu, .10, .05)
    z = duro([(x - .64, .06), (x + .64, .06), (x + .58, -.66), (x - .58, -.66)], "carminio", .14, .08, .04)
    asse(x, .05, 1.34, .09, "bordeaux", .16, .078, .03)
    viso(x, -.24, .18, .076, z, "crema")
    for s in (-1, 1):
        asse(x + s * .44, -.06, .13, .12, ac, .03, z, .02)
        asse(x + s * .44, -.72, .16, .07, "nero", .12, .08, .02)
    for u, v in ((-.48, -.50), (.48, -.50)):
        zo = disco(x + u, v, .070, crosta(), .03, z)
        disco(x + u, v, .036, "ocra", .003, zo, .001)
    scritta("blu", "giallo", ALFA, ("Ferramenta", "del Gusto"), "ciceri e tria · orecchiette", x=.80, w=1.30)


@insegna("casarano_usato_garantito")
def f():
    """Ristorante: la polpetta di ieri coi cerotti e la coccarda del concessionario: un solo proprietario."""
    strada((3.2, 1.9))
    x = -.90
    uovo(x, -.66, .66, .10, pittura("bianco", 0, lucido=1.), .11, .02)
    uovo(x, -.60, .48, .065, "carminio", .10, .05)
    z = disco(x, -.12, .46, granuloso((.56, .32, .16), (.40, .20, .10), 10, .012, .7), .15, .05)
    viso(x, -.06, .15, .072, z + .002, "crema")
    for u, v, g in ((-.24, .20, 40), (.28, -.34, 30)):
        zz = asse(x + u, v, .26, .09, "salmone", .012, z, .04, g)
        asse(x + u, v, .085, .088, "cipria", .006, zz, .01, g)
    b, c = x + .40, .36
    for s in (-1, 1):
        duro([(b + s * .02, c - .10), (b + s * .14, c - .14), (b + s * .18, c - .44), (b + s * .10, c - .38), (b + s * .04, c - .44)], "blu", .03, .20 + .002 * s, .008)
    for k in range(12):
        g = 30 * k
        disco(b + .17 * math.cos(math.radians(g)), c + .17 * math.sin(math.radians(g)), .062, "blu" if k % 2 else "azzurro", .03, .21 + .0008 * k)
    zc = disco(b, c, .155, "giallo", .03, .235)
    piatta("100%", ALFA, b, c, zc, .23, .10, pittura("blu", 0))
    zt = asse(x - .36, .60, .56, .24, "giallo", .03, .05, .02, 8)
    piatta("come nuova", CAVEAT, x - .36, .60, zt, .48, .12, pittura("carminio", 0), peso=700, gradi=8)
    filo([(x - .30, .48), (x - .18, .28)], .008, corda_(), .10)
    scritta("bosco", "giallo", CHANGO, ("Usato", "Garantito"), "cucina di casa", x=.80, w=1.30, cn="crema")


@insegna("casarano_la_vita_amara")
def f():
    """Bar: il caffè senza zucchero con la lacrima, e la zolletta che se ne va col fagotto."""
    strada((3.2, 1.2))
    x = -1.12
    uovo(x, -.46, .38, .05, "bianco", .11, .02)
    z = tazza(x, -.14, .30, "nero", .04)
    viso(x, -.14, .10, .052, z, "crema", umore=-1)
    pezzo(goccia(0, 0, .10, .055, 90), "azzurro", .02, z, x=x - .12, y=-.24)
    for u in (-.10, .06):
        filo([(x + u, .14), (x + u + .03, .24), (x + u - .03, .34), (x + u + .01, .44)], .014, "tortora", .04)
    b = x + .70
    zu = asse(b, -.20, .30, .30, pittura("bianco", 0, lucido=.1), .13, .05, .03, -6)
    viso(b + .02, -.17, .060, .034, zu, "grigio", guarda=(.008, 0), umore=0)
    for s in (-1, 1):
        filo([(b + s * .07, -.34), (b + s * .10, -.50), (b + s * .10 + .05, -.50)], .014, "nero", .08)
    filo([(b + .06, -.10), (b - .22, .22)], .012, legno("medio"), .19, True)
    disco(b - .24, .24, .11, "carminio", .10, .14)
    for g in (30, 120, 210):
        disco(b - .24 + .055 * math.cos(math.radians(g)), .24 + .055 * math.sin(math.radians(g)), .016, "crema", .003, .242, .0005)
    scritta("nero", "crema", LIMELIGHT, "La Vita Amara", "caffè leccese · rustici", y=0, x=.82, w=1.24, cn="crema", cm="ocra")


costruisci_tutte()
