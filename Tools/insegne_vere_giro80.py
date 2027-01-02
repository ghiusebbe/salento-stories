"""Le insegne di Tricase rifatte, terza parte (ottantesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("tricase_vanidy")
def f():
    """Profumeria: la ruota del pavone. Del pavone si vede solo quella: lui è allo specchio."""
    strada((3.2, 1.3))
    ve = [liscio(tinta(c), .25, .7, .03) for c in ("#1f6f5c", "#2d8a6a")]
    for q, n, l, w in ((0, 17, 1.0, .250), (1, 14, .78, .230), (2, 11, .56, .210)):
        for j in range(n):
            t = math.radians(4 + 172 * (j + .5) / n)
            e = 1 + .36 * abs(math.cos(t)) ** 1.3
            x0, y0 = .10 * math.cos(t), -.48
            L = l * 1.06 * e
            sagomato([goccia(x0, y0, L, w, math.degrees(t))], .022, ve[j % 2], .012 + .022 * q + .0012 * (j % 2), .006)
            xo, yo = x0 + L * .78 * math.cos(t), y0 + L * .78 * math.sin(t)
            zo = .0345 + .022 * q + .0012 * (j % 2)
            for a, c in ((.066, "#e0a93a"), (.046, "#2b9fb0"), (.026, "#1d2f78")):
                sagomato([ovale(a * 1.15, a, 24)], .003, liscio(tinta(c), .15, .8, .02), zo, .0006, xo, yo, math.degrees(t))
                zo += .003
    z = pannello(nastro(2.70, .400, .14, .0), liscio(col("viola"), .2, .7, .04), .040, .090, y=-.400, orlo=metallo("oro", .16), largo=.014, smusso=.006)
    piatta("VANITY", LIMELIGHT, 0, -.345, z, 1.50, .230, pittura("crema", .02), grasso=.006)
    piatta("cosmesi · profumi", JOSEFINO, 0, -.530, z, 1.20, .090, pittura("giallo", .02), peso=700)


@insegna("tricase_rocco_felsini")
def f():
    """Regali: la torre degli scacchi, coricata. Ha perso la partita, però s'è fatta notare."""
    strada((3.2, 1.5))
    av = liscio(tinta("#eadfc4"), .12, .9, .04)
    a = verso_su(raccorda([(-1.44, -.66), (-1.26, -.66), (-1.20, -.50), (-1.04, -.50), (-.96, -.40), (.66, -.34), (.74, -.50), (.92, -.56), (1.44, -.56), (1.44, .56), (.92, .56), (.74, .50), (.66, .34), (-.96, .40), (-1.04, .50), (-1.20, .50), (-1.26, .66), (-1.44, .66), (-1.44, -.66)], .03)[:-1])
    z = pannello(a, av, .130, .012, smusso=.050)
    for y in (-.27, .27):
        sagomato([rett(.300, .190, .01)], .003, liscio((.10, .07, .05), .7, .2, 0), z - .002, .0008, 1.300, y)
    for x, h in ((-1.10, .88), (.80, .90)):
        sagomato([rett(.030, h, .012)], .012, av, z - .004, .005, x, 0)
    piatta("Rocco Felsini", PLAYFAIR, -.140, .070, z, 1.44, .280, pittura("bordeaux", .03), peso=900)
    piatta("idee regalo", JOSEFINO, -.140, -.190, z, .96, .130, pittura("petrolio", .03), peso=700)


@insegna("tricase_ieto")
def f():
    """Telefonia: la cabina rossa, coricata a riposare. Ne ha sentite tante che ormai non si alza."""
    strada((3.2, 1.5))
    ro, ve = liscio(col("carminio"), .18, .8, .05), liscio(tinta("#bfe0e6"), .05, 1., 0)
    z = pannello(rett(2.94, 1.26, .04), ro, .090, .012, smusso=.018)
    sagomato([rett(.120, 1.38, .03)], .120, ro, .010, .018, -1.400, 0)
    sagomato([rett(.130, 1.38, .03)], .120, ro, .010, .018, 1.395, 0)
    for j in range(3):
        for k in range(5):
            sagomato([rett(.220, .280, .012)], .004, ve, z - .002, .001, -1.120 + .252 * k, .330 - .330 * j)
    zt = pannello(rett(1.20, .900, .03), liscio(col("crema"), .2, .7, .03), .010, z, x=.680, smusso=.003)
    piatta("Ieto", TITAN, .680, .170, zt, 1.00, .380, pittura("carminio", .03))
    piatta("smartphone", JOSEFINO, .680, -.170, zt, .96, .130, pittura("notte", .03), peso=700)
    piatta("ricariche", JOSEFINO, .680, -.340, zt, .74, .130, pittura("notte", .03), peso=700)
    ne = liscio((.05, .05, .055), .15, .9, .03)
    tubo([(-1.02, .14, z + .050), (-.90, .26, z + .066), (-.62, .28, z + .070), (-.34, .26, z + .066), (-.22, .14, z + .050)], .040, ne)
    for x in (-1.03, -.21):
        sagomato([ovale(.110, .070, 30)], .080, ne, z + .004, .026, x, .120)
    tubo([(-.62 + .060 * math.sin(k * 1.05) + .002 * k, .100 - .0115 * k, z + .030 + .020 * math.cos(k * 1.05)) for k in range(54)], .011, ne)


@insegna("tricase_vision_ottica_salentina_doc")
def f():
    """Ottica: il caleidoscopio. Chi ci guarda dentro vede benissimo, ma non si sa che cosa."""
    strada((3.2, 1.5))
    tu = liscio(col("blu"), .2, .7, .04)
    z = pannello(rett(2.00, 1.10, .04), tu, .120, .012, x=-.460, smusso=.045)
    ot = metallo("ottone", .16, .15, .2)
    for x in (-1.40, .40):
        sagomato([rett(.110, 1.20, .03)], .150, ot, .010, .030, x, 0)
    cx = .810
    sagomato([cerchio(.640, 90)], .110, ot, .012, .024, cx, 0)
    zf = pannello([(x + cx, y) for x, y in cerchio(.570, 90)], liscio((.05, .03, .08), .1, .9, 0), .004, .1205, smusso=.001)
    C = ("carminio", "giallo", "petrolio", "fucsia", "arancio", "azzurro")
    for j in range(6):
        g = 60 * j
        r_ = lambda x, y: (cx + x * math.cos(math.radians(g)) - y * math.sin(math.radians(g)), x * math.sin(math.radians(g)) + y * math.cos(math.radians(g)))
        for i, (b, c) in enumerate((([(.05, 0), (.25, .11), (.45, 0), (.25, -.11)], 0), ([(.30, .17), (.46, .13), (.48, .27), (.34, .30)], 1), ([(.46, .0), (.56, .06), (.56, -.06)], 2), ([(.30, -.17), (.46, -.13), (.48, -.27), (.34, -.30)], 3), ([(.12, .07), (.24, .14), (.20, .0346 + .17)], 4), ([(.14, 0), (.25, .05), (.36, 0), (.25, -.05)], 5))):
            sagomato([verso_su([r_(*p) for p in b])], .012, liscio(col(C[c]), .05, 1., 0), zf + .0002 * i + (.012 if i == 5 else 0), .003)
    borchia(cx, 0, zf + .004, .046, liscio(col("limone"), .05, 1., 0))
    piatta("VISION OTTICA", RIGHTEOUS, -.500, .250, z, 1.54, .200, pittura("crema", .03))
    piatta("Salentina Doc", LOBSTER, -.500, -.030, z, 1.44, .250, pittura("giallo", .03))
    piatta("occhiali · lenti", JOSEFINO, -.500, -.330, z, 1.10, .135, pittura("crema", .03), peso=700)


@insegna("tricase_cazzado")
def f():
    """Estetica: i sassi caldi messi in pila. Chi respira troppo forte li ricomincia da capo."""
    strada((3.2, 1.6))
    def sasso(x, y, a, b, c, d, s, g=0):
        r = random.Random(s)
        p = [(a * (1 + r.uniform(-.05, .05)) * math.cos(2 * math.pi * j / 12), b * (1 + r.uniform(-.06, .06)) * math.sin(2 * math.pi * j / 12)) for j in range(12)]
        return pannello(spostata(verso_su(curva(p, True, 7)), x, y, g), liscio(tinta(c), .5, .4, .06), d, .012, smusso=d * .42)
    sasso(.06, .655, .24, .085, "#6a7378", .100, 1, 4)
    sasso(-.05, .480, .44, .115, "#8d9499", .110, 2, -3)
    z = sasso(.03, .130, 1.02, .245, "#59636a", .130, 3)
    z2 = sasso(0, -.440, 1.42, .320, "#7b848a", .140, 4)
    piatta("Cazzado", PARISIENNE, .03, .145, z, 1.20, .340, pittura("crema", .03), grasso=.010)
    piatta("bellezza · benessere", JOSEFINO, 0, -.440, z2, 1.90, .170, pittura("crema", .03), peso=700)
    for g, x in ((35, .34), (60, .30)):
        sagomato([goccia(x, .690 - (.02 if g == 35 else 0), .24 if g == 35 else .10, .085, g - 20)], .014, liscio(col("verde"), .3, .6, .03), .060 + .004 * (g == 35), .005)


@insegna("tricase_dimora_della_scarpa")
def f():
    """Calzature: la scarpa con la porta, le finestre e il comignolo. Il portone è il quarantaquattro."""
    strada((3.2, 1.6))
    cu = liscio(tinta("#a8552c"), .3, .6, .05)
    a = verso_su(raccorda([(-1.30, -.54), (1.44, -.54), (1.46, -.24), (1.20, -.02), (.60, .10), (.10, .22), (-.10, .62), (-1.22, .62), (-1.30, .20), (-1.30, -.54)], .12)[:-1])
    z = pannello(a, cu, .120, .012, smusso=.045)
    sagomato([rett(2.80, .120, .03)], .150, liscio(tinta("#4a2a18"), .6, .3, .05), .010, .014, .070, -.600)
    sagomato([rett(.380, .220, .02)], .150, liscio(tinta("#4a2a18"), .6, .3, .05), .011, .014, -1.130, -.650)
    te = liscio(col("carminio"), .3, .6, .04)
    sagomato([verso_su([(-1.42, .56), (.06, .56), (-.18, .76), (-1.18, .76)])], .160, te, .014, .014)
    for x in (-.94, -.50):
        zf = pannello(rett(.200, .130, .01), liscio(col("bianco"), .4, .5, .02), .010, z, x=x, y=.410, smusso=.003)
        sagomato([rett(.160, .090, .006)], .002, liscio(col("giallo"), .1, .8, 0), zf, .0004, x, .410)
        sagomato([rett(.010, .096, .002)], .004, liscio(col("bianco"), .4, .5, .02), zf, .001, x, .410)
    zp = pannello(arcata(.250, .300, .100), liscio(col("petrolio"), .3, .6, .04), .014, z, x=-1.040, y=-.290, smusso=.004)
    piatta("44", OSWALD, -1.040, -.180, zp, None, .070, pittura("crema", .02), peso=700)
    borchia(-.960, -.310, zp, .016, metallo("ottone", .12))
    piatta("Dimora", LOBSTER, -.370, .080, z, .84, .230, pittura("crema", .03))
    piatta("della Scarpa", LOBSTER, .200, -.190, z, 1.60, .280, pittura("crema", .03))
    piatta("scarpe · borse", JOSEFINO, .260, -.430, z, 1.20, .120, pittura("giallo", .03), peso=700)
    fi = corda_((.95, .93, .86))
    for k in range(3):
        tubo([(.060 + .150 * k, .200 - .040 * k, z - .006), (.140 + .150 * k, .130 - .045 * k, z + .016), (.110 + .150 * k, .060 - .045 * k, z - .002)], .014, fi)


@insegna("tricase_scacap")
def f():
    """Abbigliamento: il cappellino con la visiera. Si porta all'indietro, tranne quando c'è il sole davanti."""
    strada((3.2, 1.6))
    te, vi = stoffa("bordeaux", .07, .03), stoffa("petrolio", .07, .03)
    a = [(-1.02, -.34)] + [(-.10 + .92 * math.cos(math.radians(180 - 6 * k)), -.34 + 1.02 * math.sin(math.radians(6 * k))) for k in range(1, 30)] + [(.82, -.34)]
    z = pannello(verso_su(a), te, .130, .012, smusso=.055)
    sagomato([verso_su(curva([(.30, -.28), (.80, -.26), (1.20, -.34), (1.46, -.52), (1.38, -.62), (.90, -.54), (.30, -.50), (-.20, -.48), (-.50, -.42)], True, 8))], .150, vi, .020, .036)
    sagomato([rett(1.84, .070, .02)], .022, te, z - .012, .008, -.100, -.325)
    for x1 in (-.66, .46):
        c = [(-.10 + (x1 + .10) * math.sin(math.pi / 2 * (1 - k / 14)) ** 1., -.30 + .96 * math.sin(math.pi / 2 * k / 14), z + .004 - .020 * (k / 14) ** 4) for k in range(13)]
        tubo(c, .0055, corda_((.90, .75, .45)))
    tornito([(0, 0), (.060, 0), (.050, .03), (0, .04)], vi, -.10, .665, .060, "Z", 30)
    piatta("SCACAP", ALFA, -.100, .070, z, 1.20, .300, pittura("crema", .04))
    sul_muro("moda", JOSEFINO, 1.140, .300, .50, .170, pittura("bordeaux", .05), peso=700)
    sul_muro("donna · uomo", JOSEFINO, -.500, -.650, 1.50, .160, pittura("bordeaux", .05), peso=700)


@insegna("tricase_la_madia_salentina_doc")
def f():
    """Panificio: il setaccio della farina, di traverso. Quello che passa diventa pane, il resto taralli."""
    strada((3.2, 1.1))
    le = vero("oak_veneer_01", .7, forza=.5, luce=1.1)
    sagomato([ovale(1.46, .470, 110)], .100, le, .012, .018, 0, .040)
    sagomato([ovale(1.40, .415, 110), ovale(1.34, .375, 110)[::-1]], .024, le, .108, .010, 0, .040)
    z = pannello([(x, y + .040) for x, y in ovale(1.345, .380, 110)], liscio(tinta("#8a8d90"), .4, .5, .03), .004, .096, smusso=.001)
    al = liscio(tinta("#b9bdc0"), .25, .8, .02)
    for k in range(-26, 27):
        x = k * .050
        h = .380 * math.sqrt(max(0, 1 - (x / 1.345) ** 2))
        if h > .03:
            sagomato([rett(.005, 2 * h - .01, .001)], .002, al, z, .0004, x, .040)
    for k in range(-7, 8):
        y = k * .050
        w = 1.345 * math.sqrt(max(0, 1 - (y / .380) ** 2))
        if w > .05:
            sagomato([rett(2 * w - .01, .005, .001)], .0026, al, z, .0004, 0, y + .040)
    fa = granuloso((.97, .96, .92), (.84, .82, .76), 50, .008, .98)
    zf = pannello([(x, y + .040) for x, y in verso_su(curva([(-1.14, .0), (-.90, .22), (-.30, .28), (.30, .26), (.90, .24), (1.16, .02), (.90, -.22), (.20, -.27), (-.40, -.26), (-.94, -.20)], True, 7))], fa, .014, z + .002, smusso=.006)
    piatta("La Madia", LOBSTER, 0, .160, zf, 1.26, .250, pittura("bordeaux", .03))
    piatta("Salentina Doc", LOBSTER, 0, -.095, zf, 1.20, .190, pittura("bosco", .03))
    r = random.Random(8)
    for k in range(90):
        sagomato([cerchio(r.uniform(.005, .015), 8)], .006, fa, .012, .002, r.uniform(-1.3, 1.3), r.uniform(-.53, -.40))
    zt = pannello(rett(1.90, .160, .03), liscio(col("crema"), .3, .6, .03), .018, .114, y=-.430, smusso=.005)
    piatta("pane · friselle · pizzi", JOSEFINO, 0, -.430, zt, 1.60, .110, pittura("bordeaux", .03), peso=700)


@insegna("tricase_chimaski_caffe")
def f():
    """Caffè: il taccuino del poeta, con la macchia della tazza. La poesia è uscita bene, la macchia meglio."""
    strada((3.2, 1.6))
    sagomato([rett(2.92, 1.44, .06)], .030, liscio((.06, .055, .05), .6, .3, .05), .010, .010)
    z = pannello(rett(2.80, 1.34, .03), liscio(tinta("#f3e8cf"), .8, .1, .05), .020, .030, smusso=.006)
    for k in range(7):
        sagomato([rett(2.66, .005, .001)], .0008, pittura("celeste", .05), z, .0001, 0, .430 - .160 * k)
    r = random.Random(3)
    ma = liscio(tinta("#9a6638"), .6, .3, .03)
    for q, w, x, y, d in ((.400, .030, .860, -.130, .0010), (.376, .012, .880, -.140, .0012)):
        o = [(x + (q + .006 * math.sin(5 * t) + .004 * math.sin(11 * t)) * math.cos(t), y + (q + .006 * math.sin(4 * t)) * math.sin(t)) for t in [2 * math.pi * j / 90 for j in range(90)]]
        i_ = [(x + (q - w - .012 * math.sin(3 * t + 1)) * math.cos(t), y + (q - w - .010 * math.sin(2 * t)) * math.sin(t)) for t in [2 * math.pi * j / 90 for j in range(90)]]
        sagomato([o, i_[::-1]], d, ma, z + .0008, .0001)
    for k in range(9):
        sagomato([cerchio(r.uniform(.008, .026), 16)], .001, ma, z + .0010, .0001, .860 + r.uniform(-.56, .50), r.uniform(-.60, .44))
    piatta("Chimaski", CAVEAT, -.380, .290, z + .0022, 1.90, .480, pittura("notte", .03), peso=700, grasso=.010)
    piatta("CAFFÈ", STAAT, -.520, -.090, z + .0022, 1.00, .240, pittura("carminio", .03))
    piatta("cornetti · pasticciotti", CAVEAT, -.440, -.420, z + .0022, 1.60, .190, pittura("notte", .03), peso=700, grasso=.003)
    for k in range(13):
        x = -1.30 + .2166 * k
        sagomato([cerchio(.024, 16)], .001, liscio((.03, .03, .03), .8, 0, 0), z, .0002, x, .590)
        tubo([(x, .590, z + .004), (x - .012, .660, z + .046), (x, .735, .040)], .011, metallo("alluminio", .12))


@insegna("tricase_la_puccie_loca")
def f():
    """Rosticceria: la puccia che torna dalla festa: il cappellino, le stelle filanti, e di cosa c'era dentro non si ricorda."""
    strada((3.2, 1.4))
    cr = granuloso((.86, .62, .34), (.66, .40, .16), 12, .014, .7)
    sagomato([verso_su(curva([(-1.18, -.10), (-1.10, -.38), (-.50, -.54), (.50, -.54), (1.10, -.38), (1.18, -.10), (0, -.06)], True, 8))], .110, cr, .012, .045)
    for c, y, d, a in (("carminio", -.060, .118, .020), ("verde", -.020, .126, .036), ("giallo", .020, .112, .012)):
        sagomato([verso_su([(-1.26 + 2.52 * j / 50, y + .060) for j in range(51)] + [(1.26 - 2.52 * j / 50, y - .040 + a * math.sin(j * 1.3)) for j in range(51)])], d, liscio(col(c), .25, .7, .03), .014, .014)
    z = pannello(verso_su(curva([(-1.20, .060), (-1.12, .34), (-.60, .50), (0, .54), (.60, .50), (1.12, .34), (1.20, .060), (0, .040)], True, 8)), cr, .150, .012, smusso=.050)
    piatta("La Puccia Loca", KNEWAVE, 0, .270, z, 1.80, .290, pittura("bordeaux", .03))
    for cx, cy, g in ((-1.00, .52, 24),):
        b = [(-.170, 0), (.170, 0), (0, .24)]
        t = math.radians(g)
        sagomato([verso_su([(cx + x * math.cos(t) - y * math.sin(t), cy - .06 + x * math.sin(t) + y * math.cos(t)) for x, y in b])], .060, liscio(col("petrolio"), .2, .7, .03), .165, .014)
        borchia(cx - .24 * math.sin(t), cy - .06 + .24 * math.cos(t), .190, .040, liscio(col("giallo"), .2, .7, .03))
    for c, x0, y0, s in (("fucsia", 1.00, .60, 1), ("azzurro", -1.34, .10, -1), ("giallo", 1.36, .24, -1)):
        tubo([(x0 + .060 * math.cos(t * .8) + .0015 * t * s, y0 - .0165 * t, .060 + .030 * math.sin(t * .8)) for t in range(38)], .014, liscio(col(c), .4, .5, .03))
    z2 = pannello(rett(2.00, .190, .06), liscio(col("crema"), .3, .6, .03), .020, .124, y=-.390, smusso=.006)
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.390, z2, 1.84, .125, pittura("carminio", .03), peso=700)


@insegna("tricase_farina_forno_bread")
def f():
    """Panificio: il pane in cassetta, già affettato. Una fetta è scappata e si è fatta tostare."""
    strada((3.2, 1.5))
    cr, mo = liscio(tinta("#b9773a"), .5, .4, .05), granuloso((.95, .87, .68), (.84, .72, .48), 30, .008, .9)
    def fetta(s, x, y, g=0):
        b = curva([(-.44, -.50), (.44, -.50), (.46, .14), (.56, .34), (.42, .54), (0, .58), (-.42, .54), (-.56, .34), (-.46, .14)], True, 7)
        return [spostata(verso_su([(px * s, py * s) for px, py in b]), x, y, g)]
    for k in range(8):
        sagomato(fetta(1.12, -.86 + .092 * k, 0), .034, cr, .012 + .010 * k, .012)
    f_ = fetta(1.12, -.120, 0)[0]
    z = pannello(f_, cr, .020, .096, smusso=.008)
    z = pannello(largo_(f_, -.045), mo, .006, z - .002, smusso=.002)
    piatta("FARINA", ALFA, -.120, .290, z, .88, .210, pittura("bordeaux", .03))
    piatta("Forno", OLEO, -.120, .020, z, .70, .230, pittura("bosco", .03))
    piatta("& bread", OLEO, -.120, -.260, z, .74, .200, pittura("bordeaux", .03))
    g_ = fetta(.86, 1.000, .170, -12)[0]
    zt = pannello(g_, liscio(tinta("#6b3a17"), .6, .3, .05), .030, .020, smusso=.010)
    zt = pannello(largo_(g_, -.040), granuloso((.72, .44, .18), (.50, .26, .08), 30, .008, .9), .006, zt - .002, smusso=.002)
    for k, t in enumerate(("pane", "friselle", "pizzi")):
        piatta(t, JOSEFINO, 1.000 - .030 + .030 * k, .330 - .175 * k, zt, .58, .125, pittura("crema", .02), gradi=-12, peso=700)
    r = random.Random(4)
    for k in range(22):
        sagomato([poligono(5, r.uniform(.008, .020), r.uniform(0, 70))], .010, cr, .012, .003, r.uniform(.60, 1.44), r.uniform(-.66, -.46))


@insegna("tricase_l_aiala")
def f():
    """Market: lo spaventapasseri dell'aia, a braccia aperte. I passeri fanno la spesa lo stesso."""
    strada((3.2, 1.6))
    st = stoffa("petrolio", .09, .05)
    pg = [liscio(c, .7, .2, .04) for c in ((.70, .48, .14), (.58, .36, .09), (.82, .62, .26))]
    r = random.Random(17)
    for s in (-1, 1):
        for k in range(22):
            y = .10 + r.uniform(-.08, .08)
            tubo([(s * 1.20, y, .060), (s * r.uniform(1.38, 1.47), y + r.uniform(-.10, .10), .050 + r.uniform(-.02, .03))], .009, pg[k % 3])
    z = pannello(verso_su(curva([(-1.30, .26), (-.50, .28), (0, .24), (.50, .28), (1.30, .26), (1.32, -.06), (.72, -.10), (.66, -.50), (.76, -.72), (-.76, -.72), (-.66, -.50), (-.72, -.10), (-1.32, -.06)], True, 6)), st, .080, .012, smusso=.026)
    for s in (-1, 1):
        sagomato([rett(.060, .360, .02)], .094, corda_((.80, .64, .38)), .012, .010, s * 1.22, .100)
    for x, y, c, g in ((-.92, .09, "carminio", 8), (.50, -.58, "giallo", -10)):
        pannello(spostata(rett(.200, .190, .01), x, y, g), stoffa(c, .04, .03), .006, z, smusso=.002)
    for k in range(16):
        g = 200 + 140 * k / 15
        t = math.radians(g)
        tubo([(.16 * math.cos(t), .36 + .06 * math.sin(t), .080), (.30 * math.cos(t), .34 + .12 * math.sin(t), .104)], .010, pg[k % 3])
    sagomato([ovale(.190, .200, 40)], .110, liscio(tinta("#dcb878"), .8, .2, .05), .020, .050, 0, .420)
    sagomato([ovale(.480, .070, 50)], .120, pg[0], .030, .024, 0, .520)
    sagomato([verso_su(raccorda([(-.24, .52), (.24, .52), (.16, .74), (-.16, .74), (-.24, .52)], .05)[:-1])], .130, pg[0], .028, .030)
    sagomato([rett(.430, .050, .01)], .010, stoffa("carminio", .04), .153, .003, 0, .562)
    piatta("L'Aia", CHANGO, .060, .075, z + .006, 1.20, .250, pittura("crema", .04))
    piatta("alimentari", JOSEFINO, 0, -.210, z, 1.04, .140, pittura("giallo", .04), peso=700)
    piatta("casa", JOSEFINO, 0, -.400, z, .44, .140, pittura("giallo", .04), peso=700)


@insegna("tricase_cosi_andonia")
def f():
    """Tabaccheria: il posacenere di vetro del salotto. Nessuno fuma più, ma guai a chi lo sposta."""
    strada((3.2, 1.5))
    ve = liscio(tinta("#8c3b2a"), .03, 1., 0)
    a = [(1.46 * math.copysign(abs(math.cos(t)) ** .55, math.cos(t)), .70 * math.copysign(abs(math.sin(t)) ** .55, math.sin(t))) for t in [2 * math.pi * k / 120 for k in range(120)]]
    z = pannello(a, ve, .120, .012, smusso=.050)
    sagomato([[(x * .84, y * .72) for x, y in a]], .004, liscio(tinta("#5d2118"), .04, 1., 0), z - .002, .002)
    for x, y, w, h in ((0, .600, .170, .170), (0, -.600, .170, .170), (-1.350, 0, .210, .150), (1.350, 0, .210, .150)):
        sagomato([rett(w, h, .05)], .003, liscio(tinta("#471710"), .05, 1., 0), z - .001, .001, x, y)
    piatta("Cosi Andonia", OLEO, 0, .120, z + .003, 2.00, .360, pittura("crema", .02))
    piatta("sali e tabacchi", JOSEFINO, 0, -.240, z + .003, 1.50, .160, pittura("giallo", .02), peso=700)
    tubo([(1.02, -.03, z + .050), (1.46, .01, z + .060)], .050, liscio(col("bianco"), .6, .3, .02), morbido=False)
    tubo([(.94, -.037, z + .049), (1.02, -.03, z + .050)], .048, liscio((.45, .43, .42), .95, 0, .1), morbido=False)
    c = [(.92 + .020 * math.sin(k * .5) + .003 * k, .02 + .026 * k, z + .060) for k in range(24)]
    tubo(c, .009, liscio(col("bianco"), .6, .2, 0))


@insegna("tricase_tempo_out")
def f():
    """Sport: la lavagnetta del mister, con lo schema. Undici crocette, e sbagliano strada tutte insieme."""
    strada((3.2, 1.6))
    ve = liscio(tinta("#2f7d46"), .4, .4, .04)
    z = pannello(rett(2.94, 1.48, .06), ve, .030, .012, orlo=metallo("alluminio", .15), largo=.034, smusso=.010)
    bi = pittura("bianco", .06)
    sagomato([rett(2.76, 1.30, .01), rett(2.74, 1.28, .01)[::-1]], .001, bi, z, .0002)
    sagomato([cerchio(.470, 80), cerchio(.458, 80)[::-1]], .001, bi, z, .0002)
    for s in (-1, 1):
        sagomato([rett(.440, .760, .004), rett(.420, .740, .004)[::-1]], .001, bi, z, .0002, s * 1.160, 0)
    zc = pannello(rett(1.90, .640, .06), ve, .0016, z + .001, smusso=.0002)
    piatta("TIME OFF", BLACKOPS, 0, .090, zc, 1.80, .330, pittura("crema", .03))
    piatta("articoli sportivi", JOSEFINO, 0, -.205, zc, 1.40, .145, pittura("giallo", .03), peso=700)
    gi, ro = pittura("giallo", .04), pittura("rosa", .04)
    for x, y in ((-1.18, .16), (-1.12, -.22), (-.60, .52), (-.50, -.52), (.10, .54)):
        for g in (45, -45):
            sagomato([rett(.130, .022, .006)], .0016 + .0002 * (g > 0), gi, z + .001, .0003, x, y, g)
    for x, y in ((1.14, .22), (1.18, -.16), (.62, -.54), (.66, .50)):
        sagomato([cerchio(.056, 30), cerchio(.034, 30)[::-1]], .0016, ro, z + .001, .0003, x, y)
    for p in ([(-.50, .54), (-.24, .60), (-.02, .56)], [(-.40, -.52), (-.10, -.44), (.16, -.56), (.46, -.50)]):
        c = curva(p, False, 8)
        for k in range(0, len(c) - 1, 2):
            (x0, y0), (x1, y1) = c[k], c[k + 1]
            sagomato([spostata(rett(math.dist(c[k], c[k + 1]), .014, .003), (x0 + x1) / 2, (y0 + y1) / 2, math.degrees(math.atan2(y1 - y0, x1 - x0)))], .0014, bi, z + .001, .0002)


@insegna("tricase_oikos_regali_3")
def f():
    """Regali: tre casette per gli uccelli sullo stesso ramo. La terza è in affitto."""
    strada((3.2, 1.6))
    le = liscio(tinta("#6b4526"), .7, .2, .05)
    tubo([(-1.46, .58, .050), (-.60, .66, .056), (.30, .60, .050), (1.46, .68, .050)], .036, le)
    for x, g in ((-1.20, 110), (.22, 70), (1.24, 60)):
        sagomato([goccia(x, .64, .15, .090, g)], .012, liscio(col("verde"), .4, .5, .03), .060, .004)
    for x, w, t, fo, al, c, te in ((-.88, 1.02, "Oikos", LILITA, .250, "crema", "carminio"), (.30, 1.02, "Regali", LILITA, .250, "giallo", "petrolio"), (1.14, .50, "3", LILITA, .300, "crema", "bosco")):
        tubo([(x, .62, .060), (x, .46, .060)], .010, corda_((.80, .64, .38)), morbido=False)
        z = pannello(rett(w, .740, .01), liscio(col(c), .5, .4, .06), .090, .012, x=x, y=-.120, smusso=.012)
        sagomato([verso_su([(x - w / 2 - .070, .200), (x + w / 2 + .070, .200), (x, .480)])], .130, liscio(col(te), .4, .5, .05), .010, .012)
        sagomato([cerchio(.078, 40)], .002, liscio((.03, .025, .02), .8, 0, 0), z, .0005, x, .100)
        tubo([(x, -.020, z), (x, -.020, z + .070)], .016, le, morbido=False)
        piatta(t, fo, x, -.220, z, w - .18, al, pittura("bordeaux", .04))
        sagomato([rett(w + .080, .050, .01)], .140, le, .010, .010, x, -.500)
    sul_muro("idee regalo", JOSEFINO, -.280, -.655, 1.40, .150, pittura("bordeaux", .05), peso=700)


@insegna("tricase_locos")
def f():
    """Libreria: il segnalibro di cuoio col fiocchetto, lungo tre metri. Il libro è ancora a pagina dieci."""
    strada((3.2, 1.2))
    cu = vero("brown_leather", .7, tinge=(.62, .16, .14), forza=.5, luce=1.5)
    a = verso_su([(-1.46, -.44), (.74, -.44), (.96, 0), (.74, .44), (-1.46, .44)])
    z = pannello(a, cu, .040, .012, smusso=.012)
    cuciti(largo_(a, -.050), corda_((.90, .75, .45)), z, .060, .006)
    oro = pittura("giallo", .05)
    for s in (-1, 1):
        figura_("fleur-de-lys", -1.220, s * .215, z, .210, oro)
    piatta("LOGOS", CINZEL, -.280, .090, z, 1.50, .360, oro, peso=900)
    piatta("libri · eventi", JOSEFINO, -.280, -.220, z, 1.20, .140, pittura("crema", .04), peso=700)
    sagomato([cerchio(.055, 30), cerchio(.030, 30)[::-1]], .014, metallo("ottone", .15), z - .004, .004, .800, 0)
    se = [corda_(c) for c in ((.85, .62, .16), (.70, .48, .10))]
    tubo([(.80, 0, z + .010), (.94, .05, z + .030), (1.06, .02, .070)], .014, se[0])
    sagomato([rett(.110, .130, .04)], .090, liscio((.70, .48, .10), .5, .4, .03), .020, .030, 1.100, .010)
    r = random.Random(2)
    for k in range(34):
        t = -1 + 2 * ((k * .618) % 1)
        tubo([(1.14, .01 + .045 * t, .060 + .030 * r.random()), (1.30, .005 + .100 * t, .050 + .040 * r.random()), (1.45 + r.uniform(-.03, .02), .0 + .170 * t, .040 + .030 * r.random())], .010, se[k % 2])


@insegna("tricase_ciullia")
def f():
    """Ottica: il contagocce del collirio. Tre gocce per occhio, e la quarta sempre sulla camicia."""
    strada((3.2, 1.4))
    go = liscio(col("carminio"), .25, .7, .04)
    sagomato([verso_su(curva([(-1.46, .0), (-1.38, .30), (-1.10, .36), (-.86, .24), (-.72, .20), (-.72, -.20), (-.86, -.24), (-1.10, -.36), (-1.38, -.30)], True, 8))], .140, go, .012, .060)
    for x in (-.70, -.62):
        sagomato([rett(.050, .480 if x < -.65 else .440, .02)], .150, go, .010, .020, x, 0)
    ve = liscio(tinta("#d3ecf2"), .03, 1., 0)
    a = verso_su(raccorda([(-.60, .32), (.72, .32), (.98, .10), (1.22, .08), (1.22, -.08), (.98, -.10), (.72, -.32), (-.60, -.32), (-.60, .32)], .06)[:-1])
    z = pannello(a, ve, .110, .012, smusso=.040)
    piatta("Ciullia", LECKERLI, .060, .055, z, 1.10, .290, pittura("petrolio", .02))
    piatta("occhiali · lenti", JOSEFINO, .060, -.190, z, 1.00, .120, pittura("bordeaux", .02), peso=700)
    ac = liscio(tinta("#4fb4d8"), .03, 1., 0)
    for x, y, q in ((1.34, -.10, .9), (1.36, -.36, 1.1), (1.34, -.62, .7)):
        b = [(x + .070 * q * math.sin(t) * (1 - .0), y + .080 * q * math.cos(t) + (.07 * q * max(0, math.cos(t)) ** 6)) for t in [2 * math.pi * k / 40 for k in range(40)]]
        sagomato([verso_su(b)], .060, ac, .016, .026)


@insegna("tricase_it_stile")
def f():
    """Profumeria: la bottiglietta coi bastoncini, quella che profuma l'ingresso. E pure la posta."""
    strada((3.2, 1.6))
    le = [liscio(tinta(c), .7, .2, .03) for c in ("#c99a5c", "#a87a3e")]
    for k, g in enumerate((64, 74, 84, 96, 106, 116)):
        t = math.radians(g)
        x = -.86 + .030 * (k - 2.5)
        tubo([(x, -.10, .060 + .008 * (k % 3)), (x + .84 * math.cos(t), -.10 + .84 * math.sin(t), .060 + .010 * (k % 3))], .017, le[k % 2], morbido=False)
    z = pannello(verso_su(raccorda([(-1.40, -.72), (-.32, -.72), (-.32, -.16), (-.70, .08), (-.70, .18), (-1.02, .18), (-1.02, .08), (-1.40, -.16), (-1.40, -.72)], .07)[:-1]), liscio(tinta("#d98ba0"), .04, 1., 0), .120, .012, smusso=.045)
    sagomato([rett(.360, .090, .02)], .140, metallo("oro", .14), .010, .018, -.860, .200)
    zt = pannello(rett(.780, .360, .02), liscio(col("crema"), .5, .4, .03), .004, z, x=-.860, y=-.440, orlo=metallo("oro", .16), largo=.010, smusso=.001)
    piatta("cosmesi", JOSEFINO, -.860, -.370, zt, .60, .110, pittura("bordeaux", .03), peso=700)
    piatta("profumi", JOSEFINO, -.860, -.525, zt, .60, .110, pittura("bordeaux", .03), peso=700)
    scritta("It", PLAYBALL, .300, .330, .012, None, .460, liscio(col("bordeaux"), .2, .7, .03), d=.036, grasso=.008, smusso=.005)
    scritta("Stile", PLAYBALL, .700, -.200, .012, 1.40, .520, liscio(col("bordeaux"), .2, .7, .03), d=.036, grasso=.008, smusso=.005)


@insegna("tricase_maisto_arredo_intelni")
def f():
    """Arredamento: la lampada da disegno che illumina il nome. Il maestro è uscito, la luce l'ha lasciata accesa."""
    strada((3.2, 1.6))
    ro, al = liscio(col("carminio"), .12, .9, .04), metallo("alluminio", .15)
    z = pannello(rett(2.10, 1.00, .02), vero("smoked_walnut_veneer", .8, luce=1.5), .040, .012, x=.400, y=-.240, smusso=.010)
    sagomato([verso_su([(.10, .24), (.90, .24), (1.40, -.72), (-.55, -.72)])], .0008, liscio((.42, .25, .10), .5, .4, 0), z, .0001)
    piatta("Maistro", OLEO, .400, -.060, z + .001, 1.60, .330, pittura("crema", .03))
    piatta("ARREDO INTERNI", JOSEFINO, .400, -.360, z + .001, 1.70, .150, pittura("giallo", .03), peso=700)
    piatta("mobili · arredo", JOSEFINO, .400, -.580, z + .001, 1.10, .120, pittura("crema", .03), peso=700)
    sagomato([lunetta(.560, .150)], .120, ro, .012, .040, -1.160, -.650)
    for d in (-.022, .022):
        tubo([(-1.16 + d, -.60, .070), (-1.34 + d, .10, .080)], .012, al, morbido=False)
        tubo([(-1.34, .10 + d, .084), (.06, .60 + d, .100)], .012, al, morbido=False)
    for x, y in ((-1.16, -.58), (-1.34, .10), (.06, .60)):
        tornito([(0, 0), (.046, 0), (.046, .02), (.02, .03), (0, .03)], ro, x, y, .090, "Z", 24)
    sagomato([verso_su(curva([(.06, .70), (.40, .74), (.60, .66), (.84, .36), (.20, .30), (.16, .56)], True, 7))], .130, ro, .050, .050)
    sagomato([spostata(ovale(.300, .040, 40), .520, .320, 5)], .100, acceso((1., .86, .50), 2.2), .060, .020)


@insegna("tricase_kalisma_parrucchiera_per_don")
def f():
    """Parrucchiera: il cerchietto col fiocco. Tiene su i capelli, la mattina e pure il morale."""
    strada((3.2, 1.6))
    st, sc = stoffa("carminio", .07, .03), stoffa("bordeaux", .07, .03)
    o = [(1.42 * math.cos(math.radians(180 - 3 * k)), -.62 + 1.20 * math.sin(math.radians(3 * k))) for k in range(61)]
    i_ = [(1.22 * math.cos(math.radians(3 * k)), -.62 + .98 * math.sin(math.radians(3 * k))) for k in range(61)]
    sagomato([verso_su(o + i_)], .110, st, .012, .040)
    for k in range(3, 58, 4):
        if 20 < k < 40:
            continue
        t = math.radians(3 * k)
        sagomato([cerchio(.036, 20)], .002, liscio(col("crema"), .5, .4, .02), .1215, .0006, 1.32 * math.cos(t), -.62 + 1.09 * math.sin(t))
    for s in (-1, 1):
        sagomato([verso_su(curva([(s * .03, .50), (s * .26, .72), (s * .52, .70), (s * .50, .46), (s * .44, .28), (s * .22, .36)], True, 7))], .100, sc, .090, .040)
    sagomato([rett(.140, .190, .05)], .130, st, .090, .044, 0, .505)
    scritta("Carisma", LOBSTER, 0, -.010, .012, 1.60, .360, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.007)
    sul_muro("parrucchiera per donna", JOSEFINO, 0, -.360, 1.90, .140, pittura("bordeaux", .05), peso=700)
    sul_muro("taglio · piega", JOSEFINO, 0, -.600, 1.24, .140, pittura("petrolio", .05), peso=700)


costruisci_tutte()
