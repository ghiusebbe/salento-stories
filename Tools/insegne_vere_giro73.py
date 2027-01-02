"""Le insegne di Galatone rifatte, terza parte (settantatreesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("galatone_schiuma_e_vapore")
def f():
    """Lavanderia: il cerchietto delle bolle di sapone: un soffio, e il bucato è già pulito."""
    strada((3.2, 1.5))
    pl = liscio(col("fucsia"), .15, .8, .03)
    sagomato([cerchio(.300, 60), cerchio(.225, 60)[::-1]], .060, pl, .030, .024, -1.140, .300)
    for k in range(18):
        sagomato([rett(.030, .050, .008)], .060, pl, .030, .006, -1.140 + .305 * math.cos(math.radians(20 * k)), .300 + .305 * math.sin(math.radians(20 * k)), 20 * k - 90)
    tubo([(-1.140, .0, .060), (-1.140, -.68, .060)], .034, pl, morbido=False)
    sagomato([cerchio(.225, 50)], .004, liscio((.66, .86, .92), .03, 1., 0), .050, .001, -1.140, .300)
    bo = [(.62, .74, .96), (.72, .90, .92), (.94, .76, .90)]
    def bolla(x, y, q, k):
        z = .012
        tornito([(0, 0), (q * .8, .0), (q, q * .24), (q * .88, q * .42), (q * .5, q * .54), (0, q * .58)], liscio(bo[k % 3], .03, 1., 0), x, y, z, "Z", 60)
        t = [(x + q * .74 * math.cos(math.radians(g)), y + q * .74 * math.sin(math.radians(g)), z + q * .53) for g in range(112, 160, 8)]
        tubo(t, q * .035, liscio(col("bianco"), .1, .9, 0))
    bolla(.380, .060, .620, 0)
    bolla(1.130, .400, .290, 1)
    bolla(1.200, -.340, .250, 2)
    for k, (x, y, q) in enumerate(((-.62, .46, .11), (-.44, .20, .07), (-.66, .02, .06), (-.40, -.52, .12), (-.72, -.42, .08), (.86, .66, .07), (.90, -.56, .09), (1.44, .02, .05), (-.24, .62, .06), (-.84, -.62, .05))):
        bolla(x, y, q, k)
    zz = .012 + .620 * .58 + .004
    piatta("Schiuma", LOBSTER, .380, .220, zz, .86, .240, pittura("blu", .02))
    piatta("e Vapore", LOBSTER, .380, -.030, zz, .80, .230, pittura("fucsia", .02))
    piatta("lavanderia", JOSEFINO, .380, -.220, zz, .56, .090, pittura("notte", .02), peso=700)
    piatta("stireria", JOSEFINO, .380, -.335, zz, .40, .080, pittura("notte", .02), peso=700)


@insegna("galatone_del_viale")
def f():
    """Barbiere: gli alberi del viale, appena passati dal barbiere: la cresta, il caschetto, lo sfumato."""
    strada((3.2, 1.55))
    le = vero("dark_wood", .4, forza=.5, luce=1.4)
    ve = [granuloso(c, tuple(v * .55 for v in c), 18, .024, .9) for c in ((.12, .36, .09), (.17, .44, .12), (.10, .30, .12))]
    ch = [curva([(-.24, 0), (-.27, .26), (-.16, .44), (0, .48), (.16, .44), (.27, .26), (.24, 0), (0, -.06)], True, 6),
          verso_su(raccorda([(-.25, .0), (.25, .0), (.25, .44), (-.25, .44), (-.25, .0)], .03)[:-1]),
          verso_su([(-.23, 0), (-.25, .24), (-.20, .25), (-.18, .46), (-.10, .28), (-.04, .52), (.04, .28), (.12, .48), (.17, .25), (.25, .24), (.23, 0)]),
          curva([(-.16, -.04), (-.29, .10), (-.24, .24), (-.30, .36), (-.12, .44), (0, .52), (.12, .44), (.30, .36), (.24, .24), (.29, .10), (.16, -.04)], True, 6),
          verso_su([(-.27, -.02), (.27, -.02), (.16, .18), (.20, .18), (.0, .54), (-.20, .18), (-.16, .18)])]
    for k, c in enumerate(ch):
        x = -1.180 + .590 * k
        sagomato([rett(.060, .36, .01)], .050, le, .014, .012, x, .0)
        sagomato([spostata(verso_su(c), x, .170)], .090, ve[k % 3], .012, .040)
    z = pannello(rett(2.94, .380, .05), liscio(col("crema"), .25, .6, .05), .080, .012, y=-.270, orlo=liscio(col("bosco"), .3, .5, .05), largo=.022, smusso=.008)
    piatta("DEL VIALE", LIMELIGHT, 0, -.265, z, 2.20, .250, pittura("bosco", .03))
    sul_muro("barba · capelli", LIMELIGHT, 0, -.620, 1.50, .140, pittura("bordeaux", .05))


@insegna("galatone_la_pernice")
def f():
    """Rosticceria: il nido della pernice, e invece delle uova cova i panzerotti."""
    strada((3.2, 1.45))
    r = random.Random(14)
    pa = granuloso((.84, .54, .22), (.60, .31, .09), 11, .012, .6)
    for x, y, g in ((-.82, .08, 14), (-.28, .05, 5), (.30, .05, -6), (.84, .08, -14)):
        b = verso_su([(.34 * math.cos(math.pi * j / 24), .30 * math.sin(math.pi * j / 24)) for j in range(25)])
        sagomato([spostata(b, x, y, g)], .090, pa, .012, .050)
        t = math.radians(g)
        for j in range(1, 12):
            px, py = .318 * math.cos(math.pi * j / 12), .280 * math.sin(math.pi * j / 12)
            sagomato([spostata(rett(.012, .060, .002), x + px * math.cos(t) - py * math.sin(t), y + px * math.sin(t) + py * math.cos(t), g + 180 * j / 12 - 90)], .004, liscio((.48, .22, .06), .6, .2, .04), .094, .001)
    le = [liscio(c, .7, .1, .06) for c in ((.38, .22, .09), (.50, .31, .13), (.28, .15, .06), (.60, .42, .20))]
    sagomato([verso_su(curva([(-1.34, .16), (-1.20, -.30), (-.70, -.60), (0, -.66), (.70, -.60), (1.20, -.30), (1.34, .16), (.70, .02), (0, -.02), (-.70, .02)], True, 7))], .060, le[2], .012, .030)
    for k in range(170):
        u = r.random()
        q = -1.40 + 2.80 * r.random()
        top, bot = .10 + .10 * abs(q) / 1.4, -.66 + .62 * (abs(q) / 1.4) ** 2.4
        y = bot + (top - bot) * u
        g = 26 * q / 1.4 * (1 - .2 * u) + r.uniform(-20, 20)
        l = r.uniform(.24, .46)
        t = math.radians(g)
        a, b = (q - l / 2 * math.cos(t), y - l / 2 * math.sin(t)), (q + l / 2 * math.cos(t), y + l / 2 * math.sin(t))
        if max(abs(a[0]), abs(b[0])) > 1.47 or min(a[1], b[1]) < -.68:
            continue
        tubo([(*a, .070), (q, y + .02, .084 + .012 * r.random()), (*b, .070)], r.uniform(.009, .015), le[k % 4])
    z = pannello(ovale(.960, .250, 80, .7), liscio(col("crema"), .3, .5, .05), .020, .112, y=-.260, smusso=.006)
    piatta("La Pernice", LECKERLI, 0, -.215, z, 1.40, .270, pittura("bordeaux", .03))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.410, z, 1.20, .090, pittura("bosco", .03), peso=700)


@insegna("galatone_unicorno")
def f():
    """Barbiere: il corno a torciglione, d'oro, e la criniera arcobaleno appena lavata."""
    strada((3.2, 1.45))
    oro = metallo("oro", .14, .15, .2)
    n = 15
    for k in range(n):
        x0, x1 = -.46 - .067 * k, -.46 - .067 * (k + 1)
        h = lambda x: .235 * (1 - (-.46 - x) / 1.03)
        a = [(x0 + .030, h(x0)), (x1 + .030, max(.006, h(x1))), (x1 - .030, -max(.006, h(x1))), (x0 - .030, -h(x0))]
        sagomato([spostata(verso_su(raccorda(a + [a[0]], .006)[:-1]), 0, .320)], .100 - .004 * k, oro, .014, .030 - .001 * k)
    cl = ("carminio", "arancio", "giallo", "verde", "celeste", "viola", "fucsia")
    for k, c in enumerate(cl):
        y = .56 - .080 * k
        m = liscio(col(c), .18, .8, .03)
        for d in (0, .028):
            p = [(-.46, .50 - .060 * k - d, .050)]
            for j in range(1, 13):
                u = j / 12
                p.append((-.46 + 1.90 * u, y - d + .050 * math.sin(u * 7 + .25 * k) - .05 * u, .050 + .010 * (k % 2)))
            tubo(p, .030, m)
    sagomato([rett(.110, .560, .05)], .130, liscio(col("bianco"), .2, .7, .03), .012, .050, -.450, .320)
    scritta("Unicorno", LOBSTER, 0, -.280, .012, 2.20, .400, liscio(col("viola"), .25, .6, .05), d=.036, smusso=.006)
    sul_muro("barba · capelli", JOSEFINO, 0, -.620, 1.50, .140, pittura("bordeaux", .05), peso=700)


@insegna("galatone_ristorati")
def f():
    """Braceria: il soffietto del camino, di legno e cuoio, che tiene viva la brace."""
    strada((3.2, 1.35))
    le, cu = vero("lacquered_cherry_wood", .8, forza=.5, luce=1.3), vero("brown_leather", .5, forza=.5, luce=.9)
    a = verso_su(curva([(-1.02, .0), (-.98, .30), (-.60, .54), (-.10, .58), (.36, .42), (.74, .20), (.90, .10), (.90, -.10), (.74, -.20), (.36, -.42), (-.10, -.58), (-.60, -.54), (-.98, -.30)], True, 8))
    sagomato([largo_(a, .030)], .060, cu, .012, .024)
    z = pannello(a, le, .040, .066, smusso=.014)
    m = verso_su(raccorda([(-.98, .070), (-1.34, .060), (-1.46, .100), (-1.46, -.100), (-1.34, -.060), (-.98, -.070), (-.98, .070)], .04)[:-1])
    sagomato([m], .090, le, .016, .030)
    for k in range(34):
        p = largo_(a, -.030)
        borchia(*p[int(k * len(p) / 34)], z, .018, metallo("ottone", .2))
    tubo([(.88, 0, .060), (1.12, 0, .060)], .060, metallo("ottone", .2, .2, .3), morbido=False)
    tubo([(1.10, 0, .060), (1.28, 0, .060)], .038, metallo("ottone", .2, .2, .3), morbido=False)
    for k, (y, l, c) in enumerate(((0, .20, 3.), (.10, .17, 2.2), (-.10, .17, 2.2), (.20, .12, 1.6), (-.20, .12, 1.6))):
        sagomato([goccia(1.290, y * .5, l, .070, math.degrees(math.atan2(y, .26)))], .016, acceso((1., .36 + .10 * (k == 0), .05), c), .030 + .004 * k, .006)
    piatta("Ristorati", OLEO, -.130, .080, z, 1.36, .330, pittura("crema", .03))
    piatta("carne alla brace", OLEO, -.140, -.210, z, 1.06, .150, pittura("giallo", .03))


@insegna("galatone_federico_ii")
def f():
    """Parrucchiere: il castello a otto torri di Federico, basso e largo, visto proprio dal portone."""
    strada((3.2, 1.45))
    pi, sc = vero("sandstone_cracks", 1.2, forza=.5, luce=1.35), vero("sandstone_cracks", .7, forza=.5, luce=.95)
    for s in (-1, 1):
        sagomato([verso_su([(s * .52, -.52), (s * 1.22, -.48), (s * 1.22, .30), (s * .52, .34)])], .070, sc, .012, .006)
        sagomato([verso_su([(s * 1.08, -.50), (s * 1.44, -.50), (s * 1.44, .42), (s * 1.08, .42)])], .100, pi, .012, .014)
        sagomato([verso_su([(s * .42, -.56), (s * .84, -.56), (s * .84, .52), (s * .42, .52)])], .130, pi, .012, .018)
        for x in (1.26, .63):
            sagomato([rett(.026, .150, .004)], .002, liscio((.04, .03, .02), .9, 0, 0), .1135 if x > 1 else .1435, .0005, s * x, -.300)
        for x, w, y in ((1.26, .400, .44), (.63, .460, .54)):
            scatola(w, .046, .050, pi, s * x, y, .080 if x > 1 else .110, .008)
    zc = pannello(rett(.900, .960, .01), pi, .080, .012, y=-.060, smusso=.006)
    sagomato([arcata(.300, .420)], .004, liscio((.05, .03, .02), .9, 0, 0), zc, .001, 0, -.330)
    sagomato([verso_su([(-.240, -.100), (.240, -.100), (0, .060)])], .020, pi, zc, .006)
    for x in (-.190, .190):
        sagomato([rett(.050, .420, .01)], .024, pi, zc, .008, x, -.320)
    zs = pannello(rett(2.96, .190, .01), sc, .150, .012, y=-.615, smusso=.010)
    z = pannello(nastro(2.50, .330, .12, .0), liscio(col("bordeaux"), .25, .6, .05), .020, .150, y=.160, orlo=metallo("oro", .2), largo=.014, smusso=.004)
    piatta("FEDERICO II", CINZEL, 0, .160, z, 1.94, .230, pittura("crema", .03), peso=900)
    piatta("taglio · piega", CINZEL, 0, -.615, zs, 1.40, .120, pittura("bordeaux", .05), peso=900)


@insegna("galatone_vitello")
def f():
    """Pasticceria: il bidone del latte coricato, appena munto, e la goccia che diventa crema."""
    strada((3.2, 1.3))
    al = metallo("alluminio", .17, .25, .35)
    a = verso_su(raccorda([(-1.40, .46), (.40, .46), (.84, .28), (1.10, .26), (1.10, -.26), (.84, -.28), (.40, -.46), (-1.40, -.46), (-1.40, .46)], .07)[:-1])
    z = pannello(a, al, .120, .012, smusso=.056)
    for x, h in ((-1.420, .98), (.400, .97), (.860, .62)):
        sagomato([rett(.060, h, .02)], .134, al, .010, .022, x, 0)
    sagomato([rett(.200, .660, .04)], .140, al, .012, .040, 1.200, 0)
    sagomato([rett(.090, .300, .03)], .110, al, .016, .030, 1.330, 0)
    for s in (-1, 1):
        tubo([(.46, s * .40, .070), (.50, s * .53, .070), (.76, s * .53, .070), (.84, s * .30, .070)], .022, al)
    zt = pannello(rett(1.56, .640, .10), liscio(col("crema"), .2, .7, .04), .010, z, x=-.520, orlo=liscio(col("bordeaux"), .3, .5, .04), largo=.018, smusso=.003)
    piatta("Vitello", OLEO, -.520, .070, zt, 1.24, .380, pittura("bordeaux", .03))
    piatta("pasticciotti · fruttoni", JOSEFINO, -.520, -.210, zt, 1.32, .115, pittura("bosco", .03), peso=700)
    la = liscio(col("crema"), .08, .9, .02)
    sagomato([verso_su(curva([(1.30, -.10), (1.42, -.16), (1.44, -.34), (1.47, -.46), (1.42, -.56), (1.34, -.46), (1.36, -.30), (1.28, -.20)], True, 6))], .040, la, .100, .016)


@insegna("galatone_azalea")
def f():
    """Fiori: la siepe d'azalee in piena primavera: le foglie ci sono, ma non si vedono."""
    strada((3.2, 1.5))
    r = random.Random(17)
    fo = [liscio((.06, .24 + .05 * k, .06), .5, .3, .05) for k in range(3)]
    for k in range(70):
        x = r.uniform(-1.30, 1.30)
        y = r.uniform(-.14, .50 - .20 * (abs(x) / 1.3) ** 2)
        g = r.uniform(0, 360)
        t = math.radians(g)
        if abs(x + .17 * math.cos(t)) < 1.47 and y + .17 * math.sin(t) < .70:
            sagomato([goccia(x, y, .19, .085, g)], .010, fo[k % 3], .012 + .0012 * k, .004)
    cl = [col("fucsia"), col("rosa"), tuple(v * .8 for v in col("fucsia")), (.95, .40, .62)]
    pt = []
    for _ in range(900):
        x = r.uniform(-1.32, 1.32)
        y = r.uniform(-.06, .54 - .24 * (abs(x) / 1.32) ** 2)
        if all((x - a) ** 2 + (y - b) ** 2 > .175 ** 2 for a, b in pt):
            pt.append((x, y))
    for k, (x, y) in enumerate(pt):
        zz = .100 + .006 * (k % 5)
        m = liscio(cl[k % 4], .5, .3, .03)
        o = r.uniform(0, 72)
        for g in range(5):
            t = math.radians(72 * g + o)
            sagomato([ovale(.074, .056, 16)], .012, m, zz + .0016 * g, .005, x + .066 * math.cos(t), y + .066 * math.sin(t), 72 * g + o)
        for g in range(3):
            t = math.radians(120 * g + o)
            borchia(x + .030 * math.cos(t), y + .030 * math.sin(t), zz + .020, .009, liscio(col("giallo"), .4, .3, .02))
    z = pannello(rett(2.90, .480, .03), vero("oak_veneer_01", .9, forza=.5, luce=1.1), .130, .012, y=-.380, smusso=.016)
    for s in (-1, 1):
        scatola(.090, .54, .020, vero("dark_wood", .6, forza=.4, luce=1.4), s * 1.360, -.380, z, .006)
    piatta("Azalea", MOLLE, -.420, -.370, z, 1.34, .340, pittura("bordeaux", .03))
    piatta("fiori", JOSEFINO, .820, -.290, z, .46, .150, pittura("bosco", .03), peso=700)
    piatta("piante", JOSEFINO, .820, -.480, z, .56, .150, pittura("bosco", .03), peso=700)


@insegna("galatone_eurocima")
def f():
    """Casalinghi: la montagna da scalare, e in cima, al posto della bandiera, un piatto lavato."""
    strada((3.2, 1.6))
    gr = [liscio(c, .6, .2, .06) for c in ((.24, .33, .42), (.17, .24, .33), (.31, .41, .50), (.20, .29, .38))]
    mo = (([(-1.46, -.70), (-.86, .14), (-.60, -.70)], 0, .0), ([(-.86, .14), (-.60, -.70), (-.10, -.70)], 1, .0),
          ([(.10, -.70), (.84, .24), (.92, -.70)], 2, .002), ([(.84, .24), (.92, -.70), (1.46, -.70)], 1, .002),
          ([(-.92, -.70), (-.10, .56), (.06, -.70)], 2, .020), ([(-.10, .56), (.06, -.70), (.76, -.70)], 3, .020))
    for p, k, d in mo:
        sagomato([verso_su(p)], .040, gr[k], .012 + d, .004)
    ne = liscio(col("bianco"), .5, .3, .02)
    for p, d in (([(-.86, .14), (-1.05, -.13), (-.95, -.08), (-.84, -.17), (-.72, -.07), (-.64, -.10)], 0), ([(.84, .24), (.64, -.02), (.74, .02), (.84, -.07), (.94, .02), (1.05, -.06)], .002), ([(-.10, .56), (-.34, .18), (-.22, .25), (-.09, .12), (.04, .23), (.19, .14)], .020)):
        sagomato([verso_su(p)], .006, ne, .0525 + d, .002)
    tubo([(-.10, .54, .060), (-.10, .70, .060)], .010, metallo("alluminio"), morbido=False)
    sagomato([cerchio(.150, 50)], .020, ne, .070, .010, .070, .610)
    sagomato([cerchio(.100, 40), cerchio(.090, 40)[::-1]], .002, pittura("carminio", .02), .0905, .0005, .070, .610)
    piatta("€", ARCHIVO, .070, .610, .0905, .09, .110, pittura("carminio", .02))
    z = pannello(nastro(2.90, .400, .12, .0), liscio(col("carminio"), .25, .6, .05), .030, .080, y=-.300, smusso=.008)
    piatta("EUROCIMA", ALFA, 0, -.300, z, 2.10, .270, pittura("crema", .03))
    zb = pannello(rett(2.00, .190, .03), liscio(col("crema"), .3, .5, .05), .020, .080, y=-.630, smusso=.006)
    piatta("casalinghi · regali", ALFA, 0, -.630, zb, 1.70, .125, pittura("bordeaux", .03))


@insegna("galatone_angora")
def f():
    """Rosticceria: il panzerotto d'angora, con le orecchie lunghe e il codino. Scotta, e poi fa le fusa."""
    strada((3.2, 1.55))
    pa = granuloso((.84, .55, .24), (.62, .33, .10), 10, .014, .6)
    b = verso_su(raccorda([(1.18 * math.cos(math.pi * j / 40), -.50 + .72 * math.sin(math.pi * j / 40)) for j in range(41)] + [(1.18, -.50)], .03)[:-1])
    for x, g in ((.58, 62), (.80, 38)):
        sagomato([goccia(x, -.06 if g > 50 else -.10, .80, .270, g)], .050, pa, .012, .030)
        sagomato([goccia(x + .05 * math.cos(math.radians(g)), -.02 if g > 50 else -.07, .60, .130, g)], .008, liscio(col("rosa"), .5, .3, .03), .0625, .003)
    z = pannello(b, pa, .110, .014, smusso=.080)
    for j in range(1, 24):
        t = math.pi * j / 24
        sagomato([rett(.020, .110, .004)], .006, liscio((.48, .22, .06), .6, .2, .04), z - .024, .002, 1.095 * math.cos(t), -.50 + .645 * math.sin(t), math.degrees(t) - 90)
    r = random.Random(3)
    bi = liscio(col("bianco"), .8, .1, .02)
    for k in range(150):
        t = r.uniform(0, 6.283)
        q = r.uniform(.05, .22)
        tubo([(-1.18 + .04 * math.cos(t), -.34 + .04 * math.sin(t), .060), (-1.18 + q * math.cos(t), -.34 + q * math.sin(t), .050 + .08 * r.random())], .010, bi, morbido=False)
    borchia(-1.18, -.34, .030, .120, bi)
    piatta("Angorà", LOBSTER, 0, -.130, z, 1.30, .370, pittura("bordeaux", .03))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.400, z, 1.60, .120, pittura("bosco", .03), peso=700)
    sul_muro("da accarezzare", CAVEAT, -.740, .480, 1.00, .190, pittura("bordeaux", .05), peso=700)


@insegna("galatone_fiesta_e_siesta")
def f():
    """Bar: mezzo sole e mezza luna nello stesso tondo: fino a mezzogiorno fiesta, poi si vede."""
    strada((3.2, 1.55))
    so, lu = liscio(col("giallo"), .2, .7, .04), liscio(col("blu"), .2, .7, .04)
    for k in range(9):
        t = math.radians(96 + 21 * k)
        l = .19 if k % 2 else .13
        x, y = .47 * math.cos(t), .03 + .47 * math.sin(t)
        n = (-math.sin(t) * .085, math.cos(t) * .085)
        sagomato([verso_su([(x - n[0], y - n[1]), (x + l * math.cos(t), y + l * math.sin(t)), (x + n[0], y + n[1])])], .030, liscio(col("arancio" if k % 2 else "giallo"), .2, .7, .04), .012, .010)
    for s, m in ((-1, so), (1, lu)):
        sagomato([verso_su([(s * .46 * math.sin(math.pi * j / 40), .03 + .46 * math.cos(math.pi * j / 40)) for j in range(41)])], .070, m, .012, .020)
    sagomato([verso_su([(.33 * math.sin(math.pi * j / 30), .03 + .33 * math.cos(math.pi * j / 30)) for j in range(31)] + [(.13 * math.sin(math.pi * j / 30), .03 + .33 * math.cos(math.pi * j / 30)) for j in range(30, -1, -1)])], .020, liscio(col("crema"), .2, .7, .03), .083, .008)
    for x, y, q in ((.64, .44, .050), (.74, -.34, .040), (.56, -.52, .030), (.62, .62, .028)):
        sagomato([verso_su([(x + (q if j % 2 == 0 else q * .42) * math.cos(math.radians(90 + 36 * j)), y + (q if j % 2 == 0 else q * .42) * math.sin(math.radians(90 + 36 * j))) for j in range(10)])], .016, liscio(col("crema"), .2, .7, .03), .012, .005)
    scritta("Fiesta", LOBSTER, -1.070, .040, .012, .78, .360, liscio(col("carminio"), .25, .6, .05), d=.040, smusso=.006)
    scritta("Siesta", LOBSTER, 1.000, .040, .012, .78, .360, liscio(col("blu"), .25, .6, .05), d=.040, smusso=.006)
    sul_muro("caffè in ghiaccio · latte di mandorla", JOSEFINO, 0, -.690, 2.50, .125, pittura("bordeaux", .05), peso=700)


@insegna("galatone_denise_cuaffe")
def f():
    """Parrucchiera: la tazza di cappuccino con la messa in piega: tutta schiuma, boccoli e forcine."""
    strada((3.2, 1.6))
    ta = liscio(col("rosa"), .10, .9, .03)
    a = verso_su(curva([(-1.02, .02), (-.98, -.26), (-.76, -.52), (-.44, -.64), (.44, -.64), (.76, -.52), (.98, -.26), (1.02, .02)], False, 7))
    tubo([(.94, -.08, .060), (1.28, -.02, .060), (1.34, -.24, .060), (1.12, -.40, .060), (.82, -.44, .060)], .042, ta)
    z = pannello(a, ta, .110, .014, smusso=.050)
    sagomato([ovale(1.34, .050, 60)], .040, ta, .016, .016, 0, -.690)
    sc = [granuloso(c, tuple(v * .82 for v in c), 26, .006, .6) for c in ((.90, .78, .58), (.82, .62, .38), (.94, .86, .72))]
    def boccolo(x, y, q, s, k):
        p = [(x + s * (q * (1 - u / 30)) * math.cos(.44 * u), y + (q * (1 - u / 30)) * math.sin(.44 * u), .060 + .0022 * u) for u in range(28)]
        tubo(p, q * .20, sc[k % 3])
    sagomato([verso_su(curva([(-.98, .04), (-1.00, .24), (-.72, .42), (-.34, .58), (.10, .66), (.50, .52), (.84, .34), (.98, .18), (.96, .02)], True, 7))], .060, sc[1], .012, .034)
    for k, (x, y, q, s) in enumerate(((-.82, .20, .20, 1), (-.46, .36, .22, -1), (-.04, .46, .25, 1), (.40, .38, .22, -1), (.78, .20, .20, 1), (-.60, .12, .13, -1), (-.20, .18, .15, 1), (.18, .18, .15, -1), (.56, .12, .13, 1))):
        boccolo(x, y, q, s, k)
    for x, y, g in ((-.64, .48, 120), (.62, .52, 60)):
        t = math.radians(g)
        for d in (-.014, .014):
            tubo([(x + d, y, .130), (x + d + .20 * math.cos(t), y + .20 * math.sin(t), .100)], .007, liscio((.04, .03, .03), .2, .8, 0), morbido=False)
    piatta("Denise Cuaffè", PLAYBALL, 0, -.190, z, 1.56, .300, pittura("bordeaux", .03), grasso=.008)
    piatta("taglio · piega", JOSEFINO, 0, -.450, z, .96, .130, pittura("bordeaux", .03), peso=700)


@insegna("galatone_convinto")
def f():
    """Trattoria: il megafono, che le cose buone le dice a voce alta."""
    strada((3.2, 1.45))
    ro = liscio(col("carminio"), .15, .8, .04)
    a = verso_su(curva([(-.94, .17), (-.4, .24), (.3, .38), (.80, .56), (.93, .60), (.93, -.60), (.80, -.56), (.3, -.38), (-.4, -.24), (-.94, -.17)], False, 6))
    z = pannello(a, liscio(col("crema"), .2, .7, .04), .110, .012, smusso=.050)
    sagomato([rett(.130, 1.32, .04)], .150, ro, .010, .034, .920, 0)
    sagomato([rett(.360, .440, .06)], .120, ro, .012, .040, -1.100, 0)
    sagomato([rett(.110, .300, .03)], .100, liscio((.05, .05, .055), .4, .5, .04), .014, .030, -1.330, 0)
    sagomato([verso_su(raccorda([(-1.06, -.18), (-.90, -.18), (-.84, -.60), (-1.02, -.60), (-1.06, -.18)], .03)[:-1])], .080, ro, .012, .024)
    for g, l in ((38, .36), (14, .42), (-14, .42), (-38, .36)):
        t = math.radians(g)
        x, y = 1.05, .62 * g / 52
        sagomato([spostata(rett(l * .78, .046, .012), x + l * .46 * math.cos(t), y + l * .46 * math.sin(t), g)], .030, liscio(col("arancio"), .2, .7, .04), .012, .010)
    piatta("CONVINTO", TITAN, .010, .020, z, 1.56, .270, pittura("carminio", .03))
    sul_muro("antipasti", TITAN, -.560, .500, .96, .170, pittura("bosco", .05))
    sul_muro("primi · dolci", TITAN, -.160, -.560, 1.00, .160, pittura("bosco", .05))


@insegna("galatone_pianeta_pc")
def f():
    """Elettronica: il casco dell'astronauta. Nella visiera non si vede la Terra: si vede il negozio."""
    strada((3.2, 1.6))
    bi = plastica("bianco", .2, .7, .05)
    a = verso_su(curva([(-1.16, -.30), (-1.24, .10), (-1.02, .50), (-.50, .71), (0, .74), (.50, .71), (1.02, .50), (1.24, .10), (1.16, -.30), (.84, -.52), (-.84, -.52)], True, 8))
    sagomato([rett(2.10, .260, .08)], .110, plastica("grigio", .3, .5, .05), .012, .040, 0, -.600)
    for k in range(11):
        borchia(-.90 + .18 * k, -.610, .122, .024, metallo("alluminio"))
    z = pannello(a, bi, .120, .020, smusso=.080)
    for s in (-1, 1):
        sagomato([cerchio(.200, 50)], .130, plastica("carminio", .2, .7, .04), .014, .030, s * 1.240, .060)
        sagomato([cerchio(.110, 40)], .020, metallo("alluminio", .15), .1445, .006, s * 1.240, .060)
    v = verso_su(curva([(-.98, .08), (-.84, .40), (-.40, .54), (.40, .54), (.84, .40), (.98, .08), (.84, -.28), (.40, -.40), (-.40, -.40), (-.84, -.28)], True, 8))
    sagomato([largo_(v, .050)], .030, metallo("oro", .2, .1, .2), z - .012, .012)
    zv = pannello(v, liscio((.018, .030, .085), .05, 1., 0), .012, z + .010, smusso=.006)
    r = random.Random(5)
    for k in range(26):
        x, y = r.uniform(-.80, .80), r.uniform(-.32, .46)
        if not -.25 < y < .32:
            sagomato([cerchio(r.uniform(.005, .011), 10)], .0006, acceso((1., 1., 1.), 1.2), zv, .0001, x, y)
    piatta("PIANETA PC", AUDIO, 0, .130, zv, 1.62, .250, pittura("crema", .02))
    piatta("elettronica · casa", AUDIO, 0, -.140, zv, 1.20, .115, pittura("giallo", .02))


@insegna("galatone_buoni_e_villani")
def f():
    """Arredamento: il ciak del film: scena prima, soggiorno; scena seconda, resa dei conti in cucina."""
    strada((3.2, 1.6))
    ne = liscio((.045, .046, .052), .45, .4, .08)
    z = pannello(rett(2.70, .960, .03), ne, .050, .012, y=-.250, smusso=.010)
    bi = pittura("crema", .05)
    for y0, g, x0 in ((.310, 0, 0), (.520, 7, .0)):
        q = spostata(rett(2.70, .170, .01), x0, y0 + (.03 if g else 0), g)
        zs = pannello(q, ne, .060, .016 if g else .012, smusso=.006)
        t = math.radians(g)
        st = []
        for k in range(7):
            x = -1.16 + .40 * k
            s = -1 if g else 1
            p = [(x - .10 - s * .07, -.085), (x + .10 - s * .07, -.085), (x + .10 + s * .07, .085), (x - .10 + s * .07, .085)]
            st.append(verso_su([(x0 + px * math.cos(t) - py * math.sin(t), y0 + (.03 if g else 0) + px * math.sin(t) + py * math.cos(t)) for px, py in p]))
        for p in st:
            ritaglia([p], q, bi, zs - .0005, d=.002, bordo=-.004)
    sagomato([cerchio(.100, 40)], .030, metallo("alluminio", .2, .2, .3), .070, .010, -1.270, .340)
    sagomato([rett(2.56, .010, .002)], .0008, bi, z, .0002, 0, -.420)
    for x in (-.40, .46):
        sagomato([rett(.010, .280, .002)], .0008, bi, z, .0002, x, -.570)
    piatta("Buoni e Villani", RYE, 0, -.090, z, 2.36, .340, bi)
    piatta("mobili", RYE, -.840, -.570, z, .64, .150, pittura("giallo", .03))
    piatta("arredo", RYE, .030, -.570, z, .64, .150, pittura("giallo", .03))
    piatta("scena 1", CAVEAT, .880, -.570, z, .62, .160, bi, peso=700)


@insegna("galatone_emme_creazioni")
def f():
    """Maglieria: il metro giallo della sarta, srotolato e piegato a emme."""
    strada((3.2, 1.5))
    gi, gs = liscio(col("giallo"), .35, .5, .04), liscio(tuple(v * .72 for v in col("giallo")), .35, .5, .04)
    ne = pittura("nero", .02)
    w = .135
    P = [(-1.24, -.52), (-.98, .50), (-.62, -.24), (-.26, .50), (.0, -.52)]
    for k in range(4):
        (x0, y0), (x1, y1) = P[k], P[k + 1]
        l = math.hypot(x1 - x0, y1 - y0)
        g = math.degrees(math.atan2(y1 - y0, x1 - x0))
        t = math.radians(g)
        zz = .012 + .010 * k
        sagomato([spostata(rett(l + .10, w * 1.5, .004), (x0 + x1) / 2, (y0 + y1) / 2, g)], .010, gi if k % 2 == 0 else gs, zz, .002)
        for j in range(int(l / .042)):
            u = -l / 2 + .030 + .042 * j
            h = .085 if j % 5 == 0 else .046
            c = (u, w * .75 - h / 2 - .004)
            sagomato([spostata(rett(.008, h, .001), (x0 + x1) / 2 + c[0] * math.cos(t) - c[1] * math.sin(t), (y0 + y1) / 2 + c[0] * math.sin(t) + c[1] * math.cos(t), g)], .0006, ne, zz + .0102, .0001)
    for x, y, g in ((-1.27, -.60, 75.7), (.02, -.60, -75.7)):
        sagomato([rett(.060, w * 1.5 + .01, .004)], .024, metallo("ottone", .2), .034 if x > 0 else .012, .005, x, y, g)
    scritta("Emme", PLAYBALL, .800, .270, .012, 1.16, .420, liscio(col("bordeaux"), .25, .6, .05), d=.034, grasso=.010, smusso=.005)
    scritta("Creazioni", PLAYBALL, .800, -.160, .012, 1.30, .380, liscio(col("bordeaux"), .25, .6, .05), d=.034, grasso=.003, smusso=.005)
    sul_muro("maglie · abiti", JOSEFINO, .800, -.530, 1.16, .150, pittura("petrolio", .05), peso=700)


@insegna("galatone_dolci_pensioni")
def f():
    """Pasticceria: le pantofole a quadri del nonno, una accanto all'altra, e dentro ci ha nascosto i dolci."""
    strada((3.2, 1.5))
    for s, c in ((-1, "carminio"), (1, "petrolio")):
        x0 = s * .745
        T = lambda p: [(x0 + x, y) for x, y in p]
        sagomato([verso_su(T(curva([(-.70, -.30), (-.72, -.46), (-.40, -.50), (.30, -.50), (.68, -.46), (.70, -.30)], False, 5)))], .090, vero("brown_leather", .5, forza=.4, luce=1.3), .012, .020)
        b = verso_su(T(curva([(-.70, -.32), (-.70, .12), (-.60, .34), (-.50, .30), (-.44, .08), (-.16, .06), (.10, .30), (.40, .26), (.64, .04), (.71, -.20), (.68, -.34), (0, -.36)], True, 7)))
        st = stoffa(c, .08, .04)
        pa = granuloso((.82, .50, .20), (.60, .30, .09), 16, .010, .6)
        for dx, yy, q in ((-.34, .17, .12), (-.17, .18, .11), (-.26, .30, .11)):
            sagomato([ovale(q * 1.15, q * .80, 30)], .050 + .01 * (yy > .2), pa, .014 - .03 * dx, .024, x0 + dx, yy)
        z = pannello(b, st, .100, .012, smusso=.056)
        for k in range(-7, 8):
            ritaglia([spostata(rett(.034, 2, .001), x0 + .12 * k, 0, 20)], b, pittura(tuple(v * .45 for v in col(c)), .05), z - .001, d=.0014, bordo=-.060)
            ritaglia([spostata(rett(2, .034, .001), x0, .12 * k, 8)], b, pittura(tuple(min(1, v * 1.7 + .05) for v in col(c)), .05), z - .001, d=.0019, bordo=-.060)
        tubo([(x0 - .46, .20, .110), (x0 - .40, .06, .114), (x0 - .14, .05, .114), (x0 + .10, .29, .112)], .030, stoffa("crema", .05, .03))
        zt = pannello(rett(1.10, .300, .06), liscio(col("crema"), .3, .5, .04), .012, z + .002, x=x0 + .030, y=-.150, smusso=.003)
        piatta("Dolci" if s < 0 else "Pensioni", LOBSTER, x0 + .030, -.145, zt, .92, .250, pittura("bordeaux", .03))
    sul_muro("pasticciotti · dolci salentini", JOSEFINO, 0, -.630, 2.20, .140, pittura("bordeaux", .05), peso=700)


@insegna("galatone_gustava")
def f():
    """Trattoria: il macinapepe del ristorante, quello esagerato, coricato perché in piedi non ci sta."""
    strada((3.2, 1.3))
    le = vero("lacquered_cherry_wood", .9, forza=.5, luce=1.2)
    p = [(-1.34, .40), (-1.16, .44), (-1.02, .32), (-.80, .29), (-.2, .33), (.30, .33), (.50, .24), (.62, .22), (.70, .34), (.90, .42), (1.12, .36), (1.24, .16)]
    a = verso_su(curva(p + [(x, -y) for x, y in p[::-1]], True, 6))
    z = pannello(a, le, .130, .012, smusso=.070)
    ot = metallo("ottone", .15, .1, .2)
    for x, h in ((-1.380, .760), (.600, .500)):
        sagomato([rett(.060, h, .02)], .146, ot, .010, .024, x, 0)
    tubo([(1.22, 0, .070), (1.30, 0, .070)], .030, ot, morbido=False)
    tornito([(0, 0), (.060, .0), (.082, .04), (.060, .09), (0, .11)], ot, 1.370, 0, .030, "Z", 30)
    zt = pannello(rett(1.44, .440, .20), liscio(col("crema"), .2, .7, .04), .012, z - .002, x=-.270, orlo=ot, largo=.014, smusso=.003)
    piatta("Gustava", DMSERIF, -.270, .050, zt, 1.14, .290, pittura("bordeaux", .03))
    piatta("cucina salentina", JOSEFINO, -.270, -.155, zt, .94, .095, pittura("bosco", .03), peso=700)
    r = random.Random(7)
    for k in range(46):
        q = r.uniform(.010, .024)
        x, y = -1.43 + r.uniform(-.03, .46) * r.random(), -.42 - .15 * r.random()
        sagomato([ovale(q, q * .8, 7)], .016, liscio((.07, .05, .04) if k % 4 else (.50, .40, .28), .7, .2, 0), .012 + .0006 * k, .005, max(-1.44, x), y, r.uniform(0, 180))


@insegna("galatone_la_scossa")
def f():
    """Parrucchiere: il fulmine, e i capelli dritti di chi ha toccato la maniglia."""
    strada((3.2, 1.5))
    r = random.Random(12)
    a = [(-1.44, .12), (-.70, .52), (-.62, .26), (.34, .46), (.30, .20), (1.46, .30), (.56, -.52), (.62, -.24), (-.38, -.50), (-.30, -.20)]
    a = verso_su(a)
    ca = [liscio(tinta(c), .25, .7, .02) for c in ("#2b1a12", "#4a2b1b", "#1c110c")]
    for k in range(90):
        t = 2 * math.pi * (k + r.random() * .6) / 90
        c, s = math.cos(t), math.sin(t)
        x0, y0 = .86 * c, .22 * s
        l = r.uniform(.78, 1.)
        x1, y1 = 1.46 * l * c, .70 * l * s
        m = ((x0 + x1) / 2 - s * .03 * (-1) ** k, (y0 + y1) / 2 + c * .03 * (-1) ** k)
        tubo([(x0, y0, .030), (*m, .032), (x1, y1, .022)], .009, ca[k % 3])
    sagomato([largo_(a, .040)], .030, liscio(col("bordeaux"), .25, .6, .04), .040, .006)
    z = pannello(a, liscio(col("giallo"), .15, .8, .03), .060, .050, smusso=.022)
    piatta("La Scossa", BANGERS, .020, .020, z, 1.40, .290, pittura("bordeaux", .03), gradi=-4)
    sul_muro("taglio", BANGERS, -1.060, -.600, .60, .180, pittura("bordeaux", .05))
    sul_muro("piega", BANGERS, 1.140, -.600, .54, .180, pittura("bordeaux", .05))


costruisci_tutte()
