"""Le insegne di Aradeo rifatte, seconda parte (settantasettesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


def cerchio(r, n=40):
    return poligono(n, r)


def verso_su(a):
    """La sagoma girata dalla parte giusta."""
    return a if area(a) > 0 else a[::-1]


@insegna("aradeo_budino_cafe")
def f():
    """Ristorante: lo stampo di rame del budino, a coste, quello appeso in cucina che non si tocca."""
    strada((3.2, 1.6))
    ra = metallo("rame", .16, .2, .3)
    for k in range(9):
        x = -1.120 + .280 * k
        h = .30 + .20 * math.cos(x * 1.05)
        sagomato([arcata(.270, .50 + h, .150)], .130 + .006 * (k % 2), ra, .012, .050, x, .020 + h / 2)
    sagomato([ovale(.58, .090, 50)], .110, ra, .012, .040, 0, .655)
    z = pannello(rett(2.90, .540, .10), ra, .160, .012, y=-.400, smusso=.030)
    for y in (-.155, -.645):
        sagomato([rett(2.94, .050, .02)], .186, ra, .012, .016, 0, y)
    zt = pannello(rett(2.60, .400, .06), liscio(col("crema"), .2, .7, .03), .008, z, y=-.400, smusso=.003)
    piatta("Budino Cafè", LOBSTER, -.040, -.335, zt, 1.70, .250, pittura("bordeaux", .03))
    piatta("antipasti · primi · dolci", JOSEFINO, 0, -.535, zt, 1.60, .095, pittura("bosco", .03), peso=700)


@insegna("aradeo_sapori_salatini")
def f():
    """Panificio: la saliera rovesciata. Porta male, ma sui taralli sta benissimo."""
    strada((3.2, 1.4))
    ve = liscio((.80, .89, .91), .05, 1., 0)
    a = verso_su(raccorda([(-1.44, .44), (.52, .36), (.52, -.36), (-1.44, -.44), (-1.44, .44)], .08)[:-1])
    z = pannello([(x, y + .100) for x, y in a], ve, .120, .012, smusso=.050)
    b = verso_su(raccorda([(-1.38, .36), (.20, .28), (.34, -.30), (-1.38, -.36), (-1.38, .36)], .05)[:-1])
    sagomato([[(x, y + .100) for x, y in b]], .004, granuloso((.97, .97, .96), (.82, .84, .86), 60, .004, .9), z - .002, .001)
    al = metallo("alluminio", .14, .15, .25)
    c = verso_su(curva([(.50, .40), (.72, .42), (.92, .30), (1.00, .0), (.92, -.30), (.72, -.42), (.50, -.40)], False, 7))
    sagomato([[(x, y + .100) for x, y in c]], .150, al, .012, .050)
    for x, y in ((.86, .0), (.82, .15), (.82, -.15), (.73, .07), (.73, -.07)):
        sagomato([cerchio(.024, 16)], .003, liscio((.02, .02, .02), .8, 0, 0), .1615, .0006, x, y + .100)
    r = random.Random(5)
    sa = liscio((.98, .98, .97), .2, .7, 0)
    for k in range(90):
        u = r.random() ** .7
        x, y = 1.03 + .42 * u, .100 - .62 * u * r.random() + r.uniform(-.12, .10)
        sagomato([rett(.032, .032, .003)], .022, sa, .012 + .0003 * k, .004, x, max(-.62, y), r.uniform(0, 90))
    zt = pannello(rett(1.64, .520, .08), liscio(col("carminio"), .2, .7, .04), .010, z + .002, x=-.490, y=.100, smusso=.003)
    piatta("Sapori Salatini", OLEO, -.490, .175, zt, 1.48, .270, pittura("crema", .03))
    piatta("pane di grano duro", JOSEFINO, -.490, -.055, zt, 1.20, .115, pittura("giallo", .03), peso=700)
    ta = granuloso((.84, .56, .25), (.62, .34, .11), 14, .010, .5)
    for k, (x, y) in enumerate(((-1.20, -.540), (-.94, -.560), (-.68, -.545))):
        sagomato(anello(.110, .090, .052), .060, ta, .012 + .004 * k, .024, x, y)
    sul_muro("taralli", OLEO, -.120, -.540, .60, .180, pittura("bordeaux", .05))


@insegna("aradeo_la_mela_acerba")
def f():
    """Abbigliamento: il torsolo. Acerba o no, se la sono mangiata lo stesso."""
    strada((3.2, 1.2))
    vr, po = liscio((.42, .66, .10), .12, .9, .03), liscio((.95, .91, .70), .35, .5, .03)
    a = verso_su(curva([(-1.20, .40), (-1.02, .50), (-.84, .40), (-.50, .27), (0, .24), (.50, .27), (.84, .40), (1.02, .50), (1.20, .40), (1.26, .0), (1.20, -.40), (1.02, -.50), (.84, -.40), (.50, -.27), (0, -.24), (-.50, -.27), (-.84, -.40), (-1.02, -.50), (-1.20, -.40), (-1.26, 0)], True, 7))
    z = pannello(a, po, .110, .012, smusso=.040)
    for s in (-1, 1):
        sagomato([verso_su(curva([(s * 1.27, .0), (s * 1.215, .415), (s * 1.02, .515), (s * .83, .41), (s * .93, .20), (s * .90, 0), (s * .93, -.20), (s * .83, -.41), (s * 1.02, -.515), (s * 1.215, -.415)], True, 7))], .130, vr, .010, .050)
    tubo([(1.24, .02, .060), (1.36, .05, .060), (1.45, .13, .060)], .026, liscio((.25, .14, .05), .6, .3, .04))
    sagomato([goccia(1.33, .060, .30, .130, 118)], .024, liscio((.14, .42, .09), .3, .6, .03), .030, .010)
    piatta("La Mela Acerba", FREDOKA, 0, .060, z, 1.60, .250, pittura("bosco", .03), peso=700)
    piatta("moda · accessori", JOSEFINO, 0, -.135, z, .98, .110, pittura("carminio", .03), peso=700)


@insegna("aradeo_del_teatrino")
def f():
    """Caffè: la croce del burattinaio, di legno, e appese ai fili le fette d'arancia che ballano."""
    strada((3.2, 1.1))
    le = vero("oak_veneer_01", .8, forza=.5, luce=1.05)
    sagomato([rett(.220, .300, .08)], .060, le, .012, .014, 0, .360)
    z = pannello(rett(2.90, .390, .10), le, .070, .030, y=.230, smusso=.020)
    piatta("del Teatrino", LECKERLI, 0, .245, z, 1.90, .300, pittura("bordeaux", .03))
    fi = corda_((.95, .93, .86))
    bu = liscio(col("arancio"), .3, .6, .03)
    for k, (x, y, g) in enumerate(((-1.28, -.320, 10), (-.92, -.240, -14), (.92, -.240, 14), (1.28, -.320, -10))):
        tubo([(x, .030, .070), (x, y + .17, .070)], .006, fi, morbido=False)
        borchia(x, .070, z, .020, metallo("ottone", .2))
        sagomato([cerchio(.165, 40)], .040, bu, .030, .010, x, y)
        sagomato([cerchio(.142, 36)], .003, liscio(col("panna"), .3, .5, .02), .0695, .0006, x, y)
        for j in range(8):
            sagomato([verso_su([(x + .018 * math.cos(math.radians(45 * j + g)), y + .018 * math.sin(math.radians(45 * j + g))), (x + .128 * math.cos(math.radians(45 * j + g - 18)), y + .128 * math.sin(math.radians(45 * j + g - 18))), (x + .134 * math.cos(math.radians(45 * j + g)), y + .134 * math.sin(math.radians(45 * j + g))), (x + .128 * math.cos(math.radians(45 * j + g + 18)), y + .128 * math.sin(math.radians(45 * j + g + 18)))])], .003, liscio((.98, .55, .08), .1, .9, 0), .0724, .0008)
    for s in (-1, 1):
        tubo([(s * .56, .030, .070), (s * .56, -.150, .070)], .006, fi, morbido=False)
        borchia(s * .56, .070, z, .020, metallo("ottone", .2))
    zt = pannello(rett(1.46, .290, .04), liscio(col("carminio"), .2, .7, .04), .030, .050, y=-.290, orlo=metallo("oro", .2), largo=.014, smusso=.006)
    piatta("colazioni · centrifugati", JOSEFINO, 0, -.290, zt, 1.28, .130, pittura("crema", .03), peso=700)


@insegna("aradeo_lucciola")
def f():
    """Fiori: il barattolo con le lucciole dentro. A fine serata si riapre, che l'estate serve a tutti."""
    strada((3.2, 1.5))
    ve = liscio((.055, .10, .16), .04, 1., 0)
    a = verso_su(raccorda([(-1.42, .56), (.92, .56), (1.06, .42), (1.06, -.42), (.92, -.56), (-1.42, -.56), (-1.42, .56)], .12)[:-1])
    z = pannello(a, ve, .130, .012, smusso=.050)
    r = random.Random(7)
    for k in range(26):
        x, h = -1.30 + .090 * k, r.uniform(.12, .34)
        if x < .90:
            sagomato([goccia(x, -.47, h, .040, 90 + r.uniform(-20, 20))], .004, liscio((.10, .34 + .1 * (k % 2), .10), .4, .4, 0), z + .0002 * k, .001)
    for s in (-1, 1):
        sagomato([rett(.060, 1.16, .02)], .150, metallo("ottone", .18, .2, .3), .010, .018, 1.100 + .035 * s, 0)
    sagomato([rett(.250, 1.10, .05)], .140, metallo("ottone", .18, .2, .3), .012, .040, 1.290, 0)
    for k in range(4):
        sagomato([cerchio(.022, 14)], .003, liscio((.02, .02, .02), .8, 0, 0), .1515, .0006, 1.290, -.27 + .18 * k)
    for x, y, d in ((-1.18, .34, .05), (-.96, -.16, .036), (.72, .40, .05), (.84, -.10, .04), (-.30, .46, .034), (.30, -.34, .036), (-.62, -.34, .030), (.20, .44, .028)):
        sagomato([cerchio(d * 1.9, 24)], .0006, acceso((.55, .62, .10), .55), z + .006, .0001, x, y)
        borchia(x, y, z + .007, d * .8, acceso((1., .92, .22), 3.2))
    piatta("Lucciola", PACIFICO, -.160, .080, z + .008, 1.50, .400, acceso((1., .86, .30), 1.35))
    piatta("fiori · piante", JOSEFINO, -.160, -.210, z + .008, 1.00, .130, pittura("crema", .02), peso=700)


@insegna("aradeo_burg_e_pizz")
def f():
    """Paninoteca: il panino che al posto del pane ha due pizze. La dieta comincia lunedì, di un altro anno."""
    strada((3.2, 1.6))
    cr = granuloso((.84, .54, .23), (.58, .30, .09), 10, .016, .6)
    a = verso_su(curva([(-1.42, .16), (-1.44, .30), (-1.10, .56), (-.50, .70), (.50, .70), (1.10, .56), (1.44, .30), (1.42, .16)], False, 7))
    z = pannello(a, cr, .130, .012, smusso=.050)
    sagomato([verso_su(curva([(-1.24, .30), (-.96, .52), (-.44, .63), (.44, .63), (.96, .52), (1.24, .30), (.80, .25), (.40, .30), (0, .25), (-.40, .30), (-.80, .25)], True, 6))], .006, liscio(tinta("#f6e2a6"), .25, .7, .03), z - .002, .002)
    for x, yy in ((-1.00, .400), (1.00, .400), (-.72, .540), (.72, .540)):
        sagomato([cerchio(.062, 24)], .006, liscio(col("carminio"), .2, .7, .03), z + .0045, .002, x, yy)
    piatta("Burg'e'Pizz", LILITA, 0, .430, z + .0045, 1.44, .270, pittura("bordeaux", .03))
    la = liscio((.20, .52, .10), .3, .6, .03)
    sagomato([verso_su([(-1.46 + 2.92 * j / 60, .130) for j in range(61)] + [(1.46 - 2.92 * j / 60, .030 + .034 * math.sin(j * 1.25)) for j in range(61)])], .140, la, .014, .020)
    sagomato([rett(2.76, .110, .05)], .130, liscio(col("carminio"), .12, .9, .03), .013, .030, 0, .010)
    zc = pannello(rett(2.90, .280, .13), granuloso((.30, .14, .07), (.17, .07, .03), 16, .018, .7), .140, .012, y=-.160, smusso=.040)
    gi = liscio((.98, .70, .10), .12, .8, .02)
    sagomato([verso_su([(-1.30, -.030), (1.30, -.030), (1.22, -.070), (.92, -.060), (.78, -.150), (.64, -.060), (-.50, -.060), (-.66, -.180), (-.82, -.060), (-1.22, -.070)])], .012, gi, zc, .004)
    piatta("hamburger · panini", LILITA, 0, -.195, zc + .0005, 1.20, .125, pittura("crema", .03))
    b = verso_su(curva([(-1.42, -.330), (-1.44, -.46), (-1.20, -.62), (-.50, -.70), (.50, -.70), (1.20, -.62), (1.44, -.46), (1.42, -.330)], False, 7))
    sagomato([b], .130, cr, .012, .050)


@insegna("aradeo_minervetta")
def f():
    """Pizzeria: il tempietto della dea, e fra le colonne c'è il forno acceso. Le offerte si fanno alla cassa."""
    strada((3.2, 1.6))
    ma = vero("plastered_wall", 1.3, tinge=(.94, .92, .87), forza=.35, luce=1.5)
    sagomato([rett(2.40, .640, .005)], .020, liscio((.07, .025, .02), .8, .1, .05), .010, .002, 0, -.270)
    for x, w, h, c in ((0, .62, .54, (1., .22, .02)), (-.28, .36, .40, (1., .30, .03)), (.28, .36, .42, (1., .30, .03)), (0, .34, .34, (1., .70, .16))):
        figura_("flame", x, -.580 + h / 2, .032 + .006 * (w < .4) + .004 * (c[1] > .5) + .002 * (x > 0), w * .74, acceso(c, 2.2), d=.010, alt=h)
    for x in (-1.20, -.74, .74, 1.20):
        sagomato([rett(.190, .600, .01)], .100, ma, .034, .050, x, -.270)
        for d in (-.05, 0, .05):
            sagomato([rett(.012, .560, .004)], .003, liscio((.45, .43, .40), .8, .1, 0), .132, .0006, x + d, -.270)
        for y in (.040, -.570):
            sagomato([rett(.250, .060, .01)], .130, ma, .030, .014, x, y)
    z = pannello(rett(2.86, .300, .01), ma, .130, .012, y=.215, smusso=.008)
    sagomato([verso_su([(-1.47, .370), (1.47, .370), (0, .760)])], .120, ma, .012, .010)
    sagomato([verso_su([(-1.08, .410), (1.08, .410), (0, .690)])], .004, liscio(col("carminio"), .4, .4, .05), .1305, .001)
    figura_("owl", 0, .510, .135, .190, pittura("crema", .03))
    for w, y in ((2.80, -.630), (2.94, -.695)):
        sagomato([rett(w, .066, .006)], .150 + .02 * (w > 2.9), ma, .012, .008, 0, y)
    piatta("MINERVETTA", CINZEL, 0, .215, z, 2.20, .210, pittura("bordeaux", .05), peso=900)
    zt = pannello(rett(1.06, .170, .03), liscio(col("bordeaux"), .3, .5, .04), .020, .070, y=-.500, smusso=.005)
    piatta("forno a legna", CINZEL, 0, -.500, zt, .90, .105, pittura("crema", .03), peso=800)


@insegna("aradeo_i_pizzeddari")
def f():
    """Ristorante: il banco infarinato, col nome scritto col dito e le palline a lievitare. Non appoggiarsi."""
    strada((3.2, 1.5))
    z = pannello(rett(2.94, 1.38, .03), vero("dark_wood", 1.1, forza=.5, luce=1.7), .050, .012, smusso=.012)
    fa = granuloso((.96, .94, .88), (.80, .77, .70), 46, .003, .98)
    sagomato([verso_su(curva([(-1.24, .10), (-1.10, .46), (-.50, .56), (.20, .50), (.90, .58), (1.24, .36), (1.16, .02), (1.28, -.22), (.90, -.34), (.10, -.26), (-.70, -.34), (-1.14, -.22)], True, 8))], .003, fa, z, .001)
    r = random.Random(2)
    for k in range(120):
        t = r.uniform(0, 6.28)
        q = r.uniform(1., 1.25)
        x, y = 1.18 * q * math.cos(t), .08 + .44 * q * math.sin(t)
        if abs(x) < 1.42 and abs(y) < .64:
            sagomato([cerchio(r.uniform(.004, .014), 8)], .001, fa, z + .00002 * k, .0002, x, y)
    piatta("I Pizzaioli", CAVEAT, 0, .140, z + .0035, 2.00, .440, pittura("bordeaux", .02), peso=700, grasso=.008)
    im = liscio((.95, .89, .74), .55, .3, .02)
    for k in range(4):
        tornito([(0, 0), (.11, .0), (.145, .05), (.12, .10), (.06, .125), (0, .13)], im, 1.240 - .300 * k, -.500, z, "Z", 40)
    piatta("cucina salentina", JOSEFINO, -.660, -.490, z, 1.30, .150, pittura("crema", .03), peso=700)


@insegna("aradeo_gorgonia")
def f():
    """Ottica: la gorgonia, che è un corallo, e si è tenuta gli occhiali che la corrente le ha portato."""
    strada((3.2, 1.6))
    r = random.Random(23)
    co = [liscio(c, .5, .3, .03) for c in ((.78, .12, .16), (.88, .20, .22))]
    def ramo(x, y, g, l, q, n):
        t = math.radians(g)
        x1, y1 = x + l * math.cos(t), y + l * math.sin(t)
        if abs(x1) > 1.44 or y1 > .73 or y1 < -.70:
            return
        tubo([(x, y, .030), ((x + x1) / 2 + r.uniform(-.01, .01), (y + y1) / 2 + r.uniform(-.01, .01), .034), (x1, y1, .030)], q, co[n % 2])
        if n:
            for d in (-24, 22) if n % 2 else (-20, 4, 26):
                ramo(x1, y1, g + d + r.uniform(-8, 8), l * r.uniform(.80, .95), max(.008, q * .78), n - 1)
    for g in (24, 48, 72, 92, 112, 134, 156):
        ramo(0, -.62, g, .34 if 60 < g < 120 else .46, .040, 4)
    sagomato([ovale(.34, .080, 30)], .080, vero("rough_linen", .3, tinge=(.45, .42, .38), forza=.8), .012, .030, 0, -.680)
    ne = liscio((.035, .03, .03), .1, 1., .02)
    for s, t in ((-1, "Gorg"), (1, "onia")):
        a = spostata(rett(1.02, .620, .24), s * .600, .130)
        zl = pannello(largo_(a, -.030), liscio(col("crema"), .05, 1., 0), .020, .090, smusso=.004)
        sagomato([a, largo_(a, -.060)[::-1]], .050, ne, .086, .016)
        piatta(t, CHANGO, s * .600, .130, zl, .76, .270, pittura("carminio", .02))
        sagomato([verso_su([(s * 1.08, .32), (s * 1.24, .36), (s * 1.24, .24), (s * 1.09, .20)])], .040, ne, .084, .010)
    tubo([(-.110, .190, .110), (0, .240, .120), (.110, .190, .110)], .030, ne)
    zt = pannello(nastro(2.50, .220, .10, .0), liscio(col("petrolio"), .25, .6, .04), .016, .090, y=-.420, smusso=.005)
    piatta("occhiali da vista · da sole", JOSEFINO, 0, -.420, zt, 2.00, .125, pittura("crema", .03), peso=700)


@insegna("aradeo_mela_romana")
def f():
    """Abbigliamento: la toga appesa a due mele, piegata come si deve. Taglia unica dal primo secolo."""
    strada((3.2, 1.55))
    st, po = stoffa("panna", .10, .02), stoffa("carminio", .08, .03)
    M = lambda u, d: (-1.20 + 2.40 * u, .46 - d * 4 * u * (1 - u))
    for k in range(7):
        d0, d1 = .10 + .145 * k, .10 + .145 * (k + 1)
        s = [M(j / 30, d0 - .05) for j in range(31)] + [M(j / 30, d1) for j in range(30, -1, -1)]
        sagomato([verso_su(s)], .030, po if k == 6 else st, .012 + .012 * k, .016)
    for s in (-1, 1):
        for k in range(3):
            x = s * (1.12 + .110 * k)
            sagomato([verso_su([(x - .070, .46), (x + .070, .46), (x + .080, -.60 + .10 * k), (x - .080, -.66 + .10 * k)])], .030, po if k == 2 else st, .020 + .012 * (2 - k), .012)
        ro = liscio(col("carminio"), .08, .9, .03)
        sagomato([verso_su([(s * 1.20 + .190 * math.cos(t) * (1 - .10 * max(0, -math.sin(t))), .510 + .180 * math.sin(t) - (.030 * math.exp(-((t - math.pi / 2) / .30) ** 2))) for t in [2 * math.pi * j / 60 for j in range(60)]])], .130, ro, .030, .055)
        tubo([(s * 1.20, .640, .090), (s * 1.215, .730, .090)], .014, liscio((.25, .14, .05), .6, .3, .04), morbido=False)
        sagomato([goccia(s * 1.20 + .02, .660, .150, .070, 24)], .012, liscio((.10, .36, .08), .3, .6, .03), .120, .004)
    zt = pannello(rett(1.90, .400, .03), vero("plastered_wall", 1.2, tinge=(.94, .92, .87), forza=.35, luce=1.5), .040, .110, y=-.040, smusso=.008)
    piatta("MELA ROMANA", CINZEL, 0, .030, zt, 1.70, .200, pittura("bordeaux", .04), peso=900)
    piatta("moda donna · uomo", CINZEL, 0, -.150, zt, 1.20, .090, pittura("bordeaux", .04), peso=800)


@insegna("aradeo_carni_indecise")
def f():
    """Macelleria: il tiro alla fune fra manzo e maiale. Il fazzoletto sta in mezzo da una vita."""
    strada((3.2, 1.5))
    fu = corda_((.80, .64, .38))
    for d in (-.022, .022):
        tubo([(-1.46 + 2.92 * j / 40, .400 + d * math.cos(j * 1.3), .060 + .020 * math.sin(j * 1.3) * (1 if d > 0 else -1)) for j in range(41)], .030, fu)
    for s, n, c in ((-1, "cow", "bordeaux"), (1, "pig", "rosa")):
        zt = pannello(cerchio(.300, 60), liscio(col("crema"), .2, .7, .04), .050, .090, x=s * 1.100, y=.400, orlo=liscio(col("carminio"), .2, .7, .04), largo=.030, smusso=.010)
        figura_(n, s * 1.100, .400, zt, .400, pittura(c, .03))
    fa = stoffa("carminio", .07, .03)
    sagomato([rett(.130, .150, .04)], .070, fa, .050, .024, 0, .400)
    for g, l in ((-104, .300), (-74, .270)):
        sagomato([goccia(0, .350, l, .150, g)], .016, fa, .060 + .006 * (g < -90), .006)
    for s in (-1, 1):
        for k in range(3):
            sagomato([freccia(.150, .150, .6, .4) if s > 0 else [(-x, y) for x, y in freccia(.150, .150, .6, .4)][::-1]], .020, liscio(col("arancio"), .3, .6, .04), .012, .006, s * (.260 + .170 * k), .620)
    scritta("Carni Indecise", ALFA, 0, -.170, .012, 2.70, .330, liscio(col("carminio"), .2, .7, .05), d=.044, smusso=.007)
    sul_muro("bombette · salsiccia", JOSEFINO, 0, -.560, 2.00, .160, pittura("bosco", .05), peso=700)


@insegna("aradeo_li_frizzuri")
def f():
    """Ristorante: i frizzuli appena sfilati dal ferretto, lunghi come la porta, ancora arricciati."""
    strada((3.2, 1.1))
    pa = [liscio(tinta(c), .45, .5, .02) for c in ("#eecb78", "#e3b95c")]
    for y, f0 in ((.410, 0), (-.410, 1.5)):
        for h, (m, ph) in enumerate(((pa[0], 0), (pa[1], math.pi))):
            p = []
            for j in range(241):
                t = j / 240
                u = t * 2 * math.pi * 15 + ph + f0
                p.append((-1.42 + 2.84 * t, y + .070 * math.sin(u) + .012 * math.sin(t * 9), .070 + .045 * math.cos(u)))
            tubo(p, .027, m)
    tubo([(-1.47, .410, .070), (1.47, .422, .070)], .010, metallo("alluminio", .15), morbido=False)
    scritta("Li Frizzuli", LOBSTER, -.040, .070, .012, 2.10, .370, liscio(col("carminio"), .25, .6, .05), d=.040, smusso=.006)
    sul_muro("cucina salentina", JOSEFINO, 0, -.235, 1.50, .125, pittura("bosco", .05), peso=700)


@insegna("aradeo_luigi_xv")
def f():
    """Parrucchiere: il canapé del re, dorato e di velluto. Ci si siede in tre, si aspetta in piedi."""
    strada((3.2, 1.6))
    oro = metallo("oro", .16, .2, .3)
    ve = stoffa("petrolio", .07, .03)
    a = verso_su(curva([(-1.30, -.16), (-1.40, .20), (-1.20, .42), (-.70, .44), (-.36, .62), (0, .72), (.36, .62), (.70, .44), (1.20, .42), (1.40, .20), (1.30, -.16)], False, 8))
    z = pannello(a, oro, .070, .012, smusso=.026)
    z = pannello(largo_(a, -.075), ve, .030, z - .010, smusso=.020)
    sagomato([rett(2.50, .240, .10)], .140, ve, .030, .050, 0, -.270)
    z3 = pannello(rett(2.80, .130, .04), oro, .150, .012, y=-.440, smusso=.024)
    for s in (-1, 1):
        sagomato([verso_su(curva([(s * 1.26, .08), (s * 1.44, .06), (s * 1.47, -.06), (s * 1.38, -.14), (s * 1.40, -.42), (s * 1.28, -.42), (s * 1.28, -.10)], True, 6))], .150, oro, .012, .030)
        for x in (1.26, .44):
            sagomato([verso_su(curva([(s * x - .05, -.48), (s * x + .05, -.48), (s * (x + .03) + .03, -.62), (s * (x - .01) + .03, -.72), (s * (x - .01) - .03, -.72), (s * (x + .01) - .03, -.60)], True, 6))], .100, oro, .014, .024)
    figura_("fleur-de-lys", 0, .590, z + .001, .150, oro, d=.008)
    piatta("LUIGI XV", CINZEL, 0, .230, z + .001, 1.80, .300, pittura("crema", .03), peso=900)
    piatta("taglio · piega", CINZEL, 0, -.035, z + .001, 1.20, .110, pittura("giallo", .03), peso=800)
    for k in range(9):
        borchia(-1.08 + .27 * k, -.440, z3, .022, metallo("oro", .1))


@insegna("aradeo_l_angolo_dei_sospiri")
def f():
    """Gelateria: il ponte dei sospiri, che d'estate cola. Sotto non passano gondole, passano lingue."""
    strada((3.2, 1.6))
    pi = vero("plastered_wall", 1.2, tinge=(.94, .91, .84), forza=.4, luce=1.45)
    for s in (-1, 1):
        sagomato([rett(.330, 1.36, .008)], .070, vero("plastered_wall", .9, tinge=(.84, .60, .42), forza=.5, luce=1.3), .010, .006, s * 1.300, -.040)
        sagomato([arcata(.130, .190, .060)], .004, liscio((.05, .04, .05), .6, .3, 0), .0795, .001, s * 1.320, -.340)
    n = 30
    sotto = [(-1.14 + 2.28 * j / n, -.300 + .310 * math.sin(math.pi * j / n) ** .8) for j in range(n + 1)]
    sopra = [(1.14 - 2.28 * j / n, .420 + .200 * math.sin(math.pi * j / n)) for j in range(n + 1)]
    z = pannello(verso_su([(-1.14, -.44)] + sotto + [(1.14, -.44)] + sopra), pi, .120, .012, smusso=.012)
    gel = [liscio(tinta(c), .2, .8, .02) for c in ("#f4a9b8", "#f8ecc8", "#a9dcc3")]
    for k, (x0, x1) in enumerate(((-1.20, -.36), (-.42, .44), (.38, 1.20))):
        g = [(x0 + (x1 - x0) * j / 12, .420 + .200 * math.cos(math.pi / 2 * (x0 + (x1 - x0) * j / 12) / 1.2) + .085) for j in range(13)]
        b = []
        for j in range(25):
            x = x1 - (x1 - x0) * j / 24
            b.append((x, .420 + .200 * math.cos(math.pi / 2 * x / 1.2) - .035 - .060 * abs(math.sin(j * .62 + k)) - (.090 if j in (7, 8, 17) else 0)))
        sagomato([verso_su(curva(g + b, True, 2))], .150 + .006 * (k % 2), gel[k], .012, .030)
    piatta("L'Angolo", PLAYBALL, 0, .310, z, 1.10, .220, pittura("bordeaux", .03), grasso=.008)
    piatta("dei Sospiri", PLAYBALL, 0, .110, z, 1.36, .210, pittura("bordeaux", .03), grasso=.008)
    for s in (-1, 1):
        zf = pannello(arcata(.190, .260, .060), liscio((.06, .05, .07), .5, .3, 0), .003, z, x=s * .880, y=.060, smusso=.0006)
        for d in (-.045, 0, .045):
            sagomato([rett(.012, .290, .002)], .006, pi, zf, .001, s * .880 + d, .070)
    ac = liscio((.20, .50, .58), .08, 1., 0)
    sagomato([verso_su([(-1.12 + 2.24 * j / 40, -.560 + .016 * math.sin(j * .9)) for j in range(41)] + [(1.12, -.720), (-1.12, -.720)])], .060, ac, .010, .010)
    piatta("gelato artigianale", JOSEFINO, 0, -.642, .0705, 1.70, .120, pittura("crema", .03), peso=700)
    figura_("ice-cream-cone", 0, -.300, .012, .260, liscio(col("carminio"), .3, .5, .04), d=.030)


costruisci_tutte()
