"""Le insegne di Cutrofiano rifatte, prima parte (settantaquattresimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


def al(s, x, y):
    """Lo stesso pezzo a destra (s = 1) o allo specchio (s = -1)."""
    return verso_su([(s * a, b) for a, b in zip(x, y)])


def morsi(a, giri):
    """La sagoma coi morsi tondi tolti dal bordo: giri [(x, y, raggio)]."""
    a = fitto(verso_su(a), .012)
    for x, y, q in giri:
        giu = [math.hypot(px - x, py - y) < q for px, py in a]
        if not any(giu) or all(giu):
            continue
        k = next(i for i in range(len(a)) if giu[i] and not giu[i - 1])
        a, giu = a[k:] + a[:k], giu[k:] + giu[:k]
        n = giu.index(False)
        t0 = math.atan2(a[0][1] - y, a[0][0] - x)
        t1 = math.atan2(a[n - 1][1] - y, a[n - 1][0] - x)
        while t1 > t0:
            t1 -= 2 * math.pi
        a = [(x + q * math.cos(t0 + (t1 - t0) * i / 16), y + q * math.sin(t0 + (t1 - t0) * i / 16)) for i in range(17)] + a[n:]
    return a


@insegna("cutrofiano_fogrie")
def f():
    """Fiori: la foglia di monstera, e la e commerciale potata a cespuglio nel vaso."""
    strada((3.2, 1.6))
    ve = granuloso((.11, .36, .09), (.05, .20, .05), 18, .022, .9)
    scritta("&", ALFA, -1.020, .230, .020, None, .88, ve, d=.080, smusso=.018)
    tc = vero("plastered_wall", .6, tinge=(.72, .30, .14), forza=.8, luce=1.1)
    sagomato([verso_su([(-1.30, -.30), (-.74, -.30), (-.82, -.72), (-1.22, -.72)])], .110, tc, .012, .024)
    sagomato([rett(.680, .130, .02)], .130, tc, .012, .024, -1.020, -.270)
    fo = liscio((.07, .33, .09), .25, .7, .03)
    a = [ovale(.90, .40, 60, .9)]
    for x, g, l in ((-.50, 118, .52), (-.14, 84, .60), (.26, 72, .62), (.64, 56, .60), (.92, 32, .56)):
        for s in (-1, 1):
            a.append(goccia(x - .30 * math.cos(math.radians(g)), s * .06, l + .10, .330, s * g))
    a = [spostata(verso_su(p), .440, .0) if k == 0 else spostata(verso_su(p), .300, .0) for k, p in enumerate(a)]
    a = [[(min(1.47, px), py) for px, py in p] for p in a]
    sagomato([fusa(*a)], .050, fo, .012, .010)
    z = .0622
    sagomato([riga([(-.46, .01), (1.34, -.01)], .020)], .006, liscio((.30, .56, .16), .3, .5, .02), z, .002)
    piatta("Foglie", LOBSTER, .460, .200, z + .0005, 1.20, .340, pittura("crema", .03))
    piatta("fiori · piante", JOSEFINO, .460, -.190, z + .0005, 1.02, .140, pittura("giallo", .03), peso=700)


@insegna("cutrofiano_erre_gioielli")
def f():
    """Gioielleria: la scatolina dell'anello, aperta: nel raso del coperchio il nome, nel velluto il sì."""
    strada((3.2, 1.6))
    cu = liscio(col("bordeaux"), .3, .5, .04)
    c = verso_su(raccorda([(-1.30, .02), (1.30, .02), (1.18, .74), (-1.18, .74), (-1.30, .02)], .10)[:-1])
    z = pannello(c, cu, .060, .012, smusso=.022)
    z = pannello(largo_(c, -.055), stoffa("crema", .08, .02), .010, z - .006, orlo=metallo("oro", .18), largo=.012, smusso=.004)
    piatta("Erre", PLAYBALL, -.620, .375, z, .94, .330, pittura("bordeaux", .03), grasso=.008)
    piatta("Gioielli", PLAYBALL, .420, .375, z, 1.14, .330, pittura("bordeaux", .03), grasso=.008)
    b = verso_su(raccorda([(-1.30, -.04), (1.30, -.04), (1.42, -.70), (-1.42, -.70), (-1.30, -.04)], .08)[:-1])
    z = pannello(b, cu, .120, .012, smusso=.030)
    sagomato([rett(2.60, .030, .01)], .130, metallo("oro", .18), .012, .006, 0, -.060)
    zv = pannello(rett(.900, .280, .10), stoffa("notte", .06, .02), .030, z - .004, y=-.250, smusso=.016)
    oro = metallo("oro", .12, .1, .2)
    sagomato([ovale(.250, .150, 60), ovale(.205, .110, 60)[::-1]], .030, oro, zv + .002, .012, 0, -.215)
    di = liscio((.80, .92, .98), .02, 1., 0)
    sagomato([verso_su([(-.110, -.02), (-.070, .045), (.070, .045), (.110, -.02), (0, -.120)])], .050, di, zv + .034, .016, 0, -.060)
    piatta("gioielli · orologi", JOSEFINO, 0, -.555, z, 1.50, .140, pittura("crema", .03), peso=700)


@insegna("cutrofiano_da_pippino")
def f():
    """Bar: il portatovaglioli di lamiera del bancone, quello che ne prendi uno e ne escono sei."""
    strada((3.2, 1.6))
    al_, ca = metallo("alluminio", .14, .2, .3), stoffa("bianco", .1, .02)
    for k, (x, g, h) in enumerate(((-.80, 7, .42), (-.36, -4, .52), (.10, 3, .46), (.52, -7, .54), (.88, 9, .40))):
        sagomato([spostata(verso_su([(-.36, -.30), (.36, -.30), (.34, h - .14), (.02, h), (-.34, h - .12)]), x, .24, g)], .020, ca, .012 + .006 * k, .004)
        sagomato([spostata(riga([(-.02, h - .03), (-.06, -.20)], .010), x, .24, g)], .001, pittura("tortora", 0), .0325 + .006 * k, .0002)
    a = verso_su(raccorda([(-1.44, -.66), (1.44, -.66), (1.44, .24), (.66, .24), (.50, .10), (-.50, .10), (-.66, .24), (-1.44, .24), (-1.44, -.66)], .09)[:-1])
    z = pannello(a, al_, .110, .012, smusso=.040)
    zt = pannello(rett(2.48, .560, .06), liscio(col("carminio"), .2, .7, .04), .010, z, y=-.300, smusso=.003)
    piatta("da Pippino", OLEO, 0, -.225, zt, 1.80, .300, pittura("crema", .03))
    piatta("caffè leccese · rustici", JOSEFINO, 0, -.475, zt, 1.70, .120, pittura("giallo", .03), peso=700)
    for x in (-1.10, 1.10):
        sagomato([rett(.420, .050, .02)], .080, liscio((.04, .04, .045), .6, .2, 0), .010, .010, x, -.700)


@insegna("cutrofiano_m_abbuffo")
def f():
    """Gelateria: il biscotto gelato grande quanto la porta. I due morsi sono di chi assaggia soltanto."""
    strada((3.2, 1.45))
    bi = granuloso((.34, .17, .075), (.20, .09, .04), 20, .006, .7)
    a = morsi(rett(2.90, 1.24, .12), ((1.44, .60, .20), (1.22, .66, .17), (1.46, .36, .16), (-1.46, -.62, .18), (-1.26, -.66, .14)))
    sagomato([largo_(a, -.030)], .040, bi, .012, .008)
    sagomato([a], .070, liscio(tinta("#f6e3b4"), .25, .7, .02), .052, .008)
    sagomato([largo_(a, -.052)], .040, bi, .122, .008)
    z = .1622
    for x in [-1.26 + .28 * k for k in range(10)]:
        for y in (-.50, .50):
            if (x > .9 and y > 0) or (x < -1.1 and y < 0):
                continue
            sagomato([cerchio(.024, 16)], .0006, pittura((.06, .025, .01), 0), z, .0001, x, y)
    piatta("M'Abbuffo", LILITA, -.060, .090, z, 2.24, .400, pittura("crema", .03))
    piatta("gelati · spumoni", LILITA, 0, -.255, z, 1.50, .170, pittura("rosa", .03))


@insegna("cutrofiano_delle_spine")
def f():
    """Bar: il letto di chiodi del fachiro, col cuscino e il caffè già servito in camera."""
    strada((3.2, 1.5))
    le, ac = vero("dark_wood", .9, forza=.4, luce=1.6), metallo("alluminio", .2, .15, .2)
    for k in range(48):
        x = -1.40 + 2.80 * k / 47
        sagomato([verso_su([(x - .018, -.02), (x + .018, -.02), (x, .250)])], .016, ac, .030 + .030 * (k % 2), .004)
    z = pannello(rett(2.92, .560, .03), le, .110, .012, y=-.270, smusso=.016)
    for x in (-1.28, 1.28):
        sagomato([rett(.160, .180, .02)], .090, le, .014, .012, x, -.620)
    cu = stoffa("carminio", .08, .03)
    sagomato([verso_su(curva([(-1.44, .28), (-1.30, .25), (-.80, .25), (-.66, .28), (-.70, .40), (-.66, .54), (-.80, .50), (-1.30, .50), (-1.44, .54), (-1.40, .40)], True, 6))], .110, cu, .012, .052)
    bi = liscio(col("bianco"), .1, .9, .02)
    sagomato([verso_su(curva([(.70, .58), (.72, .44), (.82, .33), (1.06, .33), (1.16, .44), (1.18, .58)], False, 5))], .100, bi, .014, .030)
    tubo([(1.14, .54, .060), (1.28, .52, .060), (1.28, .42, .060), (1.12, .40, .060)], .022, bi)
    sagomato([ovale(.380, .034, 40)], .120, bi, .012, .014, .94, .290)
    for x in (.84, 1.02):
        tubo([(x, .62, .040), (x + .03, .655, .040), (x - .01, .70, .040)], .009, bi)
    piatta("Delle Spine", SANCREEK, 0, -.180, z, 2.20, .270, pittura("crema", .03))
    piatta("caffè in ghiaccio · panini", JOSEFINO, 0, -.430, z, 1.90, .125, pittura("giallo", .03), peso=700)


@insegna("cutrofiano_don_giovanni")
def f():
    """Abbigliamento: le fototessere delle conquiste, una striscia a fisarmonica. L'ultima è finta di niente."""
    strada((3.2, 1.5))
    v = (("DON", "carminio"), ("GIO", "petrolio"), ("VAN", "viola"), ("NI", "ocra"))
    w = .735
    for k, (t, c) in enumerate(v):
        x0, x1 = -1.47 + w * k, -1.47 + w * (k + 1)
        d0, d1 = (.060, 0) if k % 2 == 0 else (0, .060)
        b = [(x0, -.66 + d0), (x1, -.66 + d1), (x1, .60 + d1), (x0, .60 + d0)]
        cl = .94 if k % 2 == 0 else .80
        z = pannello(verso_su(b), liscio(tuple(q * cl for q in col("bianco")), .3, .6, .03), .016, .012 + .004 * (k % 2), smusso=.003)
        m = .055
        i = [(x0 + m, -.16 + d0), (x1 - m, -.16 + d1), (x1 - m, .54 + d1), (x0 + m, .54 + d0)]
        sagomato([verso_su(i)], .002, liscio(tuple(q * cl for q in col(c)), .3, .6, .03), z, .0005)
        piatta(t, PLAYFAIR, (x0 + x1) / 2, .225, z + .0022, .53, .290, pittura("crema", .02), peso=900)
        figura_("hearts", (x0 + x1) / 2, -.310, z, .190, pittura(c, .03))
        if k < 3:
            for s in (1, -1):
                sagomato([spostata(rett(.300, .020, .004), (x0 + x1) / 2, -.310, 38 * s)], .0012 + .0004 * (s > 0), pittura("nero", 0), z + .0030, .0002)
        if k < 3:
            piatta(("moda", "e", "accessori", "")[k], JOSEFINO, (x0 + x1) / 2, -.525, z, .56, .130, pittura("notte", .03), peso=700)


@insegna("cutrofiano_idee_usate")
def f():
    """Telefonia: il telefono a mattone del novanta, usato pochissimo: pesava troppo."""
    strada((3.2, 1.5))
    ne = plastica("ardesia", .35, .4, .06)
    sagomato([rett(.420, .120, .05)], .090, liscio((.03, .03, .035), .4, .4, .03), .014, .036, -1.270, .410)
    z = pannello(verso_su(raccorda([(-1.10, .54), (1.30, .54), (1.46, .36), (1.46, -.36), (1.30, -.54), (-1.10, -.54), (-1.10, .54)], .09)[:-1]), ne, .130, .012, smusso=.040)
    zs = pannello(rett(1.40, .760, .05), liscio((.03, .03, .035), .3, .6, .03), .008, z, x=-.290, smusso=.003)
    zv = pannello(rett(1.28, .640, .02), liscio((.46, .62, .18), .15, .8, .03), .002, zs, x=-.290, smusso=.0005)
    nv = pittura((.05, .10, .03), .02)
    piatta("IDEE", PIXEL, -.200, .150, zv, .80, .200, nv)
    piatta("USATE", PIXEL, -.290, -.130, zv, 1.04, .220, nv)
    for k in range(4):
        sagomato([rett(.026, .030 + .024 * k, .002)], .0006, nv, zv, .0001, -.870 + .036 * k, .230 + .012 * k)
    for r_ in range(4):
        for c in range(3):
            x, y = .600 + .220 * r_, .290 - .290 * c
            zt = pannello(rett(.170, .210, .05), plastica("grigio", .3, .5, .04), .026, z, x=x, y=y, smusso=.010)
            piatta("123456789*0#"[r_ * 3 + c], OVERPASS, x, y, zt, .09, .100, pittura("nero", 0), peso=700)
    sul_muro("smartphone · ricariche", JOSEFINO, .160, -.655, 1.90, .120, pittura("bordeaux", .05), peso=700)


@insegna("cutrofiano_il_brigantino")
def f():
    """Tabacchi: il cannone del brigantino, appena usato. Il fumo, qui, si vende sfuso."""
    strada((3.2, 1.5))
    br = metallo("ottone", .22, .3, .4)
    p = [(-1.06, .30), (-.70, .30), (-.20, .27), (.50, .22), (.94, .19), (1.00, .25), (1.12, .25)]
    a = verso_su(p + [(x, -y) for x, y in p[::-1]])
    z = pannello([(x, y + .14) for x, y in a], br, .130, .030, smusso=.080)
    for x, h in ((-.90, .66), (.66, .47), (1.06, .56)):
        sagomato([rett(.060, h, .02)], .150, br, .020, .024, x, .140)
    tornito([(0, 0), (.07, .01), (.10, .06), (.07, .12), (0, .14)], br, -1.220, .140, .030, "Z", 30)
    sagomato([rett(.120, .120, .03)], .080, br, .034, .020, -1.100, .140)
    le = vero("dark_wood", .7, forza=.5, luce=1.6)
    sagomato([verso_su([(-1.20, -.20), (-.50, -.20), (-.30, -.10), (.36, -.10), (.36, -.40), (-1.20, -.40)])], .100, le, .012, .016)
    for x in (-.96, .12):
        sagomato([cerchio(.200, 50)], .150, le, .014, .018, x, -.440)
        sagomato([cerchio(.060, 30)], .020, metallo("ferro", .3), .164, .006, x, -.440)
    r = random.Random(4)
    for k in range(11):
        q = r.uniform(.06, .14)
        x = 1.19 + .18 * r.random()
        y = .18 + .38 * r.random()
        tornito([(0, 0), (q, q * .2), (q * .8, q * .5), (0, q * .7)], liscio((.72, .71, .69), .8, .1, .02), min(x, 1.47 - q), y, .012 + .008 * k, "Z", 24)
    piatta("Il Brigantino", PLAYBALL, -.120, .140, z + .001, 1.36, .300, pittura("notte", .03), grasso=.010)
    sul_muro("tabacchi · giochi", JOSEFINO, .940, -.300, 1.02, .140, pittura("bordeaux", .05), peso=700)
    sul_muro("ricariche", JOSEFINO, .940, -.510, .62, .140, pittura("bordeaux", .05), peso=700)


@insegna("cutrofiano_sbroglio")
def f():
    """Parrucchiere: il labirinto dei nodi, col pettine all'ingresso. L'uscita c'è, fidati."""
    strada((3.2, 1.55))
    z = pannello(rett(2.94, 1.44, .05), liscio(col("crema"), .3, .5, .04), .020, .010, smusso=.006)
    m = liscio(col("viola"), .25, .7, .03)
    M = [((-1.40, .66), (-1.40, -.66)), ((-1.40, -.66), (1.40, -.66)), ((1.40, -.66), (1.40, .42)), ((1.40, .66), (-1.14, .66)),
         ((-1.26, .52), (.20, .52)), ((.34, .66), (.34, .52)), ((.34, .52), (1.26, .52)), ((1.26, .52), (1.26, -.24)), ((1.26, -.38), (1.26, -.52)), ((1.26, -.52), (-.30, -.52)),
         ((-.44, -.66), (-.44, -.52)), ((-.44, -.52), (-1.26, -.52)), ((-1.26, -.52), (-1.26, .10)), ((-1.26, .24), (-1.26, .52)),
         ((-1.12, .38), (1.12, .38)), ((1.12, .38), (1.12, -.38)), ((1.12, -.38), (.16, -.38)), ((.02, -.38), (-1.12, -.38)), ((-1.12, -.38), (-1.12, .38))]
    for k, (a, b) in enumerate(M):
        w, h = abs(a[0] - b[0]) + .046, abs(a[1] - b[1]) + .046
        sagomato([rett(w, h, .010)], .036 + .0006 * (k % 7), m, z, .006, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    piatta("Sbroglio", LOBSTER, 0, .080, z, 1.80, .400, pittura("carminio", .03))
    piatta("taglio · piega", JOSEFINO, 0, -.250, z, 1.10, .130, pittura("petrolio", .03), peso=700)


@insegna("cutrofiano_didone")
def f():
    """Gioielleria: il gran collare della regina di Cartagine, a mezza luna, perline e lamine d'oro."""
    strada((3.2, 1.6))
    oro = metallo("oro", .14, .1, .2)
    cy = .62
    M = lambda q, t: (q * math.cos(t), cy - q * .92 * math.sin(t))
    fa = lambda q0, q1: verso_su([M(q1, math.pi * j / 80) for j in range(81)] + [M(q0, math.pi * j / 80) for j in range(80, -1, -1)])
    sagomato([fa(.34, 1.40)], .030, oro, .012, .010)
    co = ("blu", "carminio", "acqua", "notte", "arancio")
    for k, (q, r_) in enumerate(((.42, .036), (1.02, .040), (1.335, .052))):
        n = int(math.pi * q / (r_ * 2.1))
        for j in range(n + 1):
            x, y = M(q, .03 + (math.pi - .06) * j / n)
            borchia(x, y, .040, r_, liscio(col(co[(j % 2) + k]), .08, .9, .03))
    z = pannello(fa(.50, .95), liscio(col("blu"), .12, .9, .03), .010, .042, smusso=.003)
    for j in range(27):
        t = .08 + (math.pi - .16) * j / 26
        x, y = M(1.17, t)
        sagomato([goccia(x + .09 * math.cos(t), y - .09 * math.sin(t), .18, .090, 180 - math.degrees(t))], .018, liscio(col("carminio" if j % 2 else "acqua"), .1, .9, .03), .042, .006)
    sagomato([rett(2.90, .090, .03)], .050, oro, .012, .014, 0, .655)
    zt = pannello(rett(2.06, .400, .16), liscio(col("crema"), .15, .8, .03), .016, .084, y=.200, orlo=oro, largo=.020, smusso=.004)
    piatta("DIDONE", CINZEL, 0, .200, zt, 1.60, .250, pittura("bordeaux", .03), peso=900)
    zb = pannello(nastro(1.66, .190, .08, .0), liscio(col("bordeaux"), .25, .6, .04), .014, .084, y=-.420, smusso=.004)
    piatta("gioielli · orologi", CINZEL, 0, -.420, zb, 1.24, .105, pittura("crema", .03), peso=800)


@insegna("cutrofiano_maulo")
def f():
    """Trattoria: il tappo a corona della gazzosa, aperto e schiacciato, e la forchettata che gli gira attorno."""
    strada((3.2, 1.6))
    ro = liscio(col("carminio"), .15, .8, .04)
    n = 30
    a = verso_su([((1.02 + .050 * (k % 2)) * math.cos(math.pi * k / n), (.70 + .034 * (k % 2)) * math.sin(math.pi * k / n)) for k in range(2 * n)])
    z = pannello(a, ro, .060, .012, smusso=.030)
    z = pannello(ovale(.90, .59, 90), liscio(col("crema"), .2, .7, .03), .010, z - .004, smusso=.004)
    i = ovale(.85, .545, 90)
    sagomato([i, ovale(.83, .525, 90)[::-1]], .001, pittura("carminio", .02), z, .0002)
    piatta("Maulo", LOBSTER, 0, .085, z, 1.30, .400, pittura("carminio", .03))
    piatta("cucina salentina", JOSEFINO, 0, -.240, z, 1.04, .130, pittura("bosco", .03), peso=700)
    ac = metallo("alluminio", .12, .1, .2)
    for s in (-1, 1):
        sagomato([rett(.050, .86, .02)], .030, ac, .016, .010, s * 1.300, -.280)
        sagomato([ovale(.060, .15, 20)], .034, ac, .014, .012, s * 1.300, -.600)
    sagomato([rett(.190, .200, .06)], .034, ac, .014, .010, -1.300, .220)
    for k in range(4):
        sagomato([rett(.028, .360, .010)], .030, ac, .015, .008, -1.381 + .054 * k, .480)
    sagomato([al(1, (1.255, 1.255, 1.300, 1.370, 1.385, 1.360, 1.325), (.10, .66, .69, .58, .36, .18, .10))], .030, ac, .013, .008)


@insegna("cutrofiano_rosy_e_daria")
def f():
    """Estetica: due palloncini, uno rosa e uno d'aria. Anche l'altro è d'aria, ma non si dice."""
    strada((3.2, 1.35))
    for s, t, c, k in ((-1, "Rosy", "rosa", "bordeaux"), (1, "Daria", "celeste", "blu")):
        x = s * .800
        m = liscio(col(c), .06, 1., .02)
        b = verso_su([(x + .64 * math.cos(u) , .150 + .455 * math.sin(u)) for u in [2 * math.pi * j / 90 for j in range(90)]])
        z = pannello(b, m, .170, .012, smusso=.120)
        sagomato([verso_su([(x - .060, -.385), (x + .060, -.385), (x, -.290)])], .050, m, .030, .010)
        tubo([(x, -.38, .040), (x * .80, -.46, .030), (x * .44, -.44, .030), (x * .20, -.52, .030), (0, -.56, .030)], .010, corda_((.92, .90, .84)))
        tubo([(x - .40, .440, .150), (x - .25, .520, .140), (x - .08, .555, .125)], .014, liscio(col("bianco"), .1, .9, 0))
        piatta(t, PACIFICO, x, .140, z, .86, .340, pittura(k, .03))
    scritta("e", PACIFICO, 0, .130, .012, None, .190, liscio(col("viola"), .3, .5, .04), d=.030, smusso=.004)
    sul_muro("bellezza", JOSEFINO, -.860, -.580, .66, .140, pittura("bordeaux", .05), peso=700)
    sul_muro("benessere", JOSEFINO, .860, -.580, .78, .140, pittura("bordeaux", .05), peso=700)


@insegna("cutrofiano_draghetto")
def f():
    """Macelleria: l'uovo di drago, a scaglie, messo a covare sulla brace. Una crepa c'è già."""
    strada((3.2, 1.6))
    o = ovale(1.06, .64, 90)
    o = [(x + .06 * (1 - (y / .64) ** 2), y + .10) for x, y in o]
    o = verso_su(o)
    ba = liscio((.05, .22, .10), .25, .7, .04)
    sagomato([o], .060, ba, .012, .030)
    sc = [liscio(c, .18, .8, .04) for c in ((.10, .40, .16), (.15, .50, .20), (.07, .32, .13))]
    for j in range(9):
        y = .72 - .155 * j
        for i in range(-7, 8):
            x = .175 * i + (.0875 if j % 2 else 0)
            if (x / 1.06) ** 2 + ((y - .12) / .60) ** 2 < 1 and not (abs(x) < .84 and -.10 < y < .34):
                sagomato([spostata(verso_su([(-.090, .060), (.090, .060), (.080, -.030), (0, -.100), (-.080, -.030)]), x, y)], .016, sc[(i * 2 + j) % 3], .070 + .004 * j + .0006 * (i % 3), .005)
    z = pannello(rett(1.80, .600, .14), liscio(col("crema"), .2, .7, .04), .020, .112, y=.110, orlo=metallo("oro", .2), largo=.018, smusso=.004)
    piatta("Draghetto", OLEO, 0, .190, z, 1.52, .290, pittura("bordeaux", .03))
    piatta("bombette · salsiccia", JOSEFINO, 0, -.070, z, 1.44, .120, pittura("bosco", .03), peso=700)
    r = random.Random(3)
    for k in range(26):
        x = -1.36 + 2.72 * k / 25
        sagomato([poligono(6, r.uniform(.08, .12), r.uniform(0, 60))], .060, acceso((1., .20, .02), 1.6) if k % 3 == 1 else liscio((.05, .045, .045), .9, .05, .1), .060 + .004 * (k % 5), .018, x, -.640 + .030 * (k % 2))
    for k, x in enumerate((-1.24, -.98, .98, 1.24)):
        figura_("flame", x, -.380 + .05 * (k in (1, 2)), .030, .240, acceso((1., .40, .05), 2.), d=.020)


@insegna("cutrofiano_o_non_essere")
def f():
    """Estetica: le due caselle del modulo. Essere: lasciata in bianco. L'altra: crocetta, e si rilassa."""
    strada((3.2, 1.5))
    for y, q, c in ((.460, .300, "tortora"), (-.080, .520, "petrolio")):
        x = -1.190
        a = spostata(rett(q, q, .03), x, y)
        sagomato([a, largo_(a, -.050)[::-1]], .050, liscio(col(c), .25, .6, .04), .012, .012)
        sagomato([largo_(a, -.040)], .010, liscio(col("crema"), .3, .5, .03), .012, .002)
    sul_muro("essere", DMSERIF, -.470, .460, .78, .190, pittura("ardesia", .15))
    ro = liscio(col("carminio"), .2, .7, .03)
    sagomato([verso_su(curva([(-1.38, -.02), (-1.30, .02), (-1.20, -.15), (-.98, .30), (-.86, .34), (-1.16, -.30), (-1.24, -.30)], True, 6))], .050, ro, .066, .014)
    scritta("O Non", ABRIL, .340, .170, .012, 1.70, .350, liscio(col("petrolio"), .25, .6, .04), d=.040, smusso=.005)
    scritta("Essere", ABRIL, .340, -.250, .012, 1.74, .350, liscio(col("petrolio"), .25, .6, .04), d=.040, smusso=.005)
    sul_muro("bellezza · benessere", JOSEFINO, 0, -.620, 2.00, .150, pittura("bordeaux", .05), peso=700)


@insegna("cutrofiano_kalorie")
def f():
    """Pizzeria: il tapis roulant, e chi corre è la pizza. Prima lei, poi tocca a te."""
    strada((3.2, 1.6))
    gr, ne = plastica("grigio", .25, .5, .05), liscio((.04, .04, .045), .5, .3, .04)
    sagomato([rett(2.86, .430, .21)], .090, ne, .012, .020, 0, -.430)
    z = pannello(rett(2.12, .330, .04), liscio(col("carminio"), .2, .7, .04), .110, .014, y=-.430, smusso=.012)
    for x in (-1.24, 1.24):
        sagomato([cerchio(.130, 40)], .110, gr, .014, .016, x, -.430)
        borchia(x, -.430, .124, .040, metallo("alluminio"))
    piatta("KALÒRIE", BUNGEE, 0, -.430, z, 1.80, .220, pittura("crema", .03))
    tubo([(1.00, -.26, .050), (1.22, .46, .050)], .036, gr, morbido=False)
    sagomato([spostata(rett(.420, .270, .04), 1.220, .540, -14)], .070, ne, .030, .016)
    sagomato([spostata(rett(.340, .190, .02), 1.220, .540, -14)], .003, liscio((.02, .10, .03), .1, .9, 0), .1005, .001)
    piatta("999", PIXEL, 1.220, .540, .1037, .26, .100, acceso((.3, 1., .3), 1.6), gradi=-14)
    tubo([(1.12, .36, .060), (.86, .33, .060)], .026, gr, morbido=False)
    cx, cy = -.60, .250
    cr = granuloso((.82, .52, .22), (.55, .28, .08), 9, .016, .7)
    sagomato([cerchio(.470, 70)], .070, cr, .020, .034, cx, cy)
    sagomato([cerchio(.400, 60)], .004, liscio(col("carminio"), .2, .7, .03), .088, .001, cx, cy)
    sagomato([cerchio(.360, 20)], .005, liscio(tinta("#f4e2ac"), .3, .6, .03), .0925, .002, cx, cy)
    for k in range(6):
        t = math.radians(60 * k + 20)
        sagomato([cerchio(.062, 24)], .006, liscio(col("mattone"), .3, .6, .04), .0977, .002, cx + .23 * math.cos(t), cy + .23 * math.sin(t))
    for k in range(3):
        sagomato([rett(.28 - .05 * k, .026, .010)], .020, liscio(col("arancio"), .3, .6, .04), .012, .006, -1.290, .45 - .17 * k)
    sul_muro("forno", OVERPASS, .350, .540, .54, .170, pittura("bordeaux", .05), peso=900)
    sul_muro("a legna", OVERPASS, .350, .300, .66, .170, pittura("bordeaux", .05), peso=900)


@insegna("cutrofiano_tuera_ristorante_pizzeria")
def f():
    """Ristorante: lo sportello di ghisa della cucina a legna, col fuoco che si vede dalle fessure."""
    strada((3.2, 1.6))
    gh, ot = metallo("ferro", .3, .3, .35), metallo("ottone", .16, .1, .2)
    sagomato([rett(2.94, 1.48, .06)], .050, liscio(col("bordeaux"), .12, .9, .05), .010, .012)
    z = pannello(rett(2.52, 1.28, .10), gh, .050, .060, x=.060, smusso=.016)
    sagomato([rett(2.30, .270, .06)], .003, acceso((1., .28, .04), 2.4), z - .001, .001, .060, -.420)
    for k in range(12):
        sagomato([rett(.090, .290, .010)], .016, gh, z + .001, .005, -.995 + .1918 * k, -.420)
    a = spostata(rett(2.34, .740, .06), .060, .190)
    sagomato([a, largo_(a, -.026)[::-1]], .012, ot, z, .005)
    piatta("TUERA", LIMELIGHT, .060, .370, z, 1.60, .280, ot)
    piatta("ristorante pizzeria", JOSEFINO, .060, .115, z, 1.90, .160, pittura("crema", .03), peso=700)
    piatta("cucina salentina", JOSEFINO, .060, -.070, z, 1.30, .110, pittura("giallo", .03), peso=700)
    for y in (.40, -.40):
        sagomato([rett(.220, .130, .03)], .080, ot, .060, .014, -1.290, y)
    tubo([(1.40, .22, .080), (1.40, .18, .150), (1.40, -.18, .150), (1.40, -.22, .080)], .030, ot)


@insegna("cutrofiano_john_e_i_nemici")
def f():
    """Animali: la pallina da tennis contesa. John ce l'ha in bocca, i nemici aspettano che si distragga."""
    strada((3.2, 1.1))
    pe = granuloso((.72, .82, .10), (.56, .68, .06), 40, .007, .95)
    b = morsi(spostata(cerchio(.500, 80), -.930, 0), [(-.930 + .51 * math.cos(math.radians(t)), .51 * math.sin(math.radians(t)), .085) for t in (196, 226, 256)])
    z = pannello(b, pe, .140, .012, smusso=.040)
    bi = liscio(col("bianco"), .6, .2, .02)
    for s in (-1, 1):
        tubo([(-.930 + .36 * math.sin(u / 10 * 2.4 - 1.2) , s * (.44 - .24 * math.cos(u / 10 * 2.4 - 1.2)), .140 + .010 * math.cos(u / 10 * 2.4 - 1.2)) for u in range(11)], .016, bi)
    piatta("John", KAUSHAN, -.930, .0, z + .002, .66, .300, pittura("bordeaux", .03))
    scritta("e i Nemici", KAUSHAN, .520, .130, .012, 1.72, .400, liscio(col("petrolio"), .25, .6, .05), d=.036, smusso=.006)
    sul_muro("crocchette · toelettatura", JOSEFINO, .520, -.260, 1.72, .140, pittura("bordeaux", .05), peso=700)
    for k in range(5):
        figura_("paw", -.230 + .36 * k, -.450 + .030 * (k % 2), .012, .110, liscio(col("petrolio"), .3, .5, .04), d=.014)


@insegna("cutrofiano_dell_ignaro")
def f():
    """Drogheria: il cappello da somaro, di carta, con le orecchie. Chiedigli pure dov'è il pepe."""
    strada((3.2, 1.6))
    ca = liscio(col("crema"), .4, .4, .04)
    gr = stoffa("grigio", .08, .04)
    for s in (-1, 1):
        t = 90 - s * 26
        sagomato([goccia(s * .86, -.24, .94, .320, t)], .050, gr, .012, .024)
        sagomato([goccia(s * .90, -.12, .68, .170, t)], .008, stoffa("rosa", .08, .03), .0625, .003)
    z = pannello(verso_su(curva([(-.74, -.24), (-.42, .22), (-.14, .66), (0, .76), (.14, .66), (.42, .22), (.74, -.24)], False, 5)), ca, .090, .070, smusso=.030)
    zf = pannello(verso_su(raccorda([(-1.44, -.20), (1.44, -.20), (1.38, -.72), (-1.38, -.72), (-1.44, -.20)], .05)[:-1]), liscio(col("carminio"), .25, .6, .04), .060, .120, smusso=.014)
    piatta("?", CHANGO, 0, .300, z, .26, .360, pittura("carminio", .03))
    piatta("Dell'Ignaro", LILITA, 0, -.370, zf, 2.10, .290, pittura("crema", .03))
    piatta("spezie · legumi · detersivi", JOSEFINO, 0, -.620, zf, 2.06, .125, pittura("giallo", .03), peso=700)


@insegna("cutrofiano_amatissimo")
def f():
    """Copisteria: la fotocopiatrice innamorata: un originale, e cuori finché c'è carta."""
    strada((3.2, 1.55))
    gr, sc = plastica("crema", .3, .5, .05), plastica("ardesia", .35, .4, .05)
    sagomato([rett(1.62, .170, .04)], .120, sc, .012, .030, -.640, .600)
    z = pannello(rett(1.76, 1.08, .06), gr, .120, .012, x=-.580, y=-.060, smusso=.024)
    sagomato([rett(1.60, .016, .004)], .004, liscio((.02, .02, .02), .8, 0, 0), z - .002, .001, -.580, .380)
    for k, c in enumerate(("verde", "carminio", "giallo")):
        borchia(-1.290 + .110 * k, .300 + .0, z, .034, liscio(col(c), .1, .9, .02))
    sagomato([rett(.420, .100, .02)], .003, liscio((.10, .20, .12), .1, .9, 0), z, .001, .0, .300)
    piatta("Amatissimo", LOBSTER, -.580, .060, z, 1.56, .310, pittura("carminio", .03))
    for y in (-.230, -.440):
        sagomato([rett(1.50, .160, .02)], .012, plastica("grigio", .3, .5, .05), z, .004, -.580, y)
    piatta("stampe", JOSEFINO, -.580, -.230, z + .0125, .70, .115, pittura("notte", .03), peso=700)
    piatta("fotocopie", JOSEFINO, -.580, -.440, z + .0125, .86, .115, pittura("notte", .03), peso=700)
    sagomato([rett(.060, .100, .01)], .110, sc, .020, .010, .330, .100)
    ro = ("carminio", "fucsia", "rosa", "cipria")
    for k, (x, y, g) in enumerate(((.62, .110, 0), (.86, -.06, -16), (1.07, -.27, -30), (1.20, -.48, -8))):
        zc = pannello(spostata(rett(.440, .400, .01), x, y, g), liscio(col("bianco"), .4, .3, .02), .008, .060 + .012 * k, smusso=.001)
        figura_("hearts", x, y, zc, .260, pittura(ro[k], .03), gradi=g)
    for k, (x, y) in enumerate(((.70, .56), (1.10, .42), (1.34, .64))):
        figura_("hearts", x, y, .012, .16 + .04 * (k == 1), liscio(col(ro[k]), .2, .7, .03), d=.020)


@insegna("cutrofiano_gatta_savia")
def f():
    """Cartoleria: la matita da tre metri foderata di corda, così la gatta ci studia e ci si fa le unghie."""
    strada((3.2, 1.25))
    le = vero("oak_veneer_01", .5, forza=.3, luce=1.4)
    gi = liscio(col("giallo"), .2, .7, .04)
    sagomato([rett(2.10, .660, .02)], .100, gi, .012, .030, -.100, .060)
    co = [corda_((.72, .55, .31)), corda_((.64, .47, .25))]
    for k in range(13):
        for s in (-1, 1):
            x = (-.100 + s * .78) + (k - 6) * .038
            tubo([(x - .010, -.28, .070), (x - .006, -.22, .116), (x + .006, .34, .116), (x + .010, .40, .070)], .020, co[k % 2])
    sagomato([verso_su([(.95, .39), (1.34, .15), (1.34, -.03), (.95, -.27)])], .090, le, .012, .030)
    sagomato([verso_su([(1.32, .165), (1.47, .06), (1.32, -.045)])], .070, liscio((.04, .04, .045), .3, .6, 0), .020, .016)
    sagomato([rett(.130, .680, .02)], .110, metallo("alluminio", .15), .012, .020, -1.200, .060)
    sagomato([rett(.220, .640, .09)], .110, liscio(col("rosa"), .5, .3, .04), .010, .040, -1.350, .060)
    z = pannello(rett(1.20, .620, .03), liscio(col("bordeaux"), .2, .7, .04), .016, .116, x=-.100, y=.060, smusso=.004)
    piatta("Gatta Savia", LOBSTER, -.100, .120, z, 1.06, .290, pittura("crema", .03))
    piatta("cartoleria · scuola", JOSEFINO, -.100, -.130, z, 1.00, .110, pittura("giallo", .03), peso=700)
    for x0, y0 in ((-.96, .30), (.56, .32)):
        for k in range(3):
            sagomato([verso_su([(x0 + .09 * k, y0), (x0 + .09 * k + .020, y0 - .01), (x0 + .09 * k + .14, y0 - .44)])], .003, liscio((.20, .11, .04), .8, .1, 0), .141, .0008)
    r = random.Random(3)
    for k in range(16):
        x = r.uniform(.50, 1.40)
        sagomato([goccia(x, -.500, .15, .060, r.uniform(0, 360))], .012, le if k % 3 else gi, .012 + .004 * k, .003)
    figura_("cat", -.960, -.430, .012, .300, liscio((.05, .045, .05), .4, .5, .02), d=.030)


costruisci_tutte()
