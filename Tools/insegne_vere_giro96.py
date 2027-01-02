"""Le insegne di Nardò, undicesima parte (novantaseiesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_notizie_di_ieri")
def f():
    """Edicola: il giornale di ieri, arrotolato con l'elastico. Le notizie sono vecchie, ma a Nardò non lo sa ancora nessuno."""
    strada((3.2, 1.2))
    ca, gr = liscio(tinta("#efebdd"), .9, .1, .05), liscio(tinta("#cfcaba"), .9, .1, .04)
    z = pannello(rett(2.50, .780, .04), ca, .190, .012, x=-.100, smusso=.030)
    sagomato([rett(2.44, .050, .01)], .010, gr, .150, .003, -.100, -.300)
    sagomato([ovale(.250 / 2, .780 / 2, 60)], .190, gr, .014, .020, 1.170, 0)
    for k in range(5):
        q = .36 - .07 * k
        tubo([(1.170 + q * .30 * math.cos(t), q * math.sin(t), .206) for t in [2 * math.pi * j / 36 for j in range(36)]], .007, liscio(tinta("#8d887a"), .9, .1, 0), True)
    sagomato([ovale(.200 / 2, .780 / 2, 50)], .150, gr, .012, .030, -1.350, 0)
    n = pittura("ardesia", .15)
    r = random.Random(2)
    for s in (-1, 1):
        for c in range(6):
            for k in range(2):
                sagomato([rett(r.uniform(.22, .32), .014, .002)], .0006, n, z - .008, .0002, -1.12 + .40 * c, s * (.285 - .034 * k))
    for x in (-1.020, .860):
        sagomato([rett(.060, .800, .02)], .210, liscio(col("carminio"), .35, .6, .01), .012, .020, x, 0)
    piatta("NOTIZIE", DMSERIF, -.080, .100, z + .002, 1.40, .230, pittura("nero", .08))
    piatta("DI IERI", DMSERIF, -.080, -.140, z + .002, 1.00, .200, pittura("nero", .08))
    sul_muro("giornali · riviste", JOSEFINO, 0, -.515, 1.50, .130, pittura("bordeaux", .05), peso=700)


@insegna("nardo_penna_market")
def f():
    """Supermercato: il piumino per la polvere, che di penne ne ha centoventi. La spesa si fa, e intanto si dà una passata agli scaffali."""
    strada((3.2, 1.5))
    a = verso_su(raccorda([(-1.46, -.08), (-.10, -.15), (.14, -.10), (.14, .22), (-.10, .27), (-1.46, .20), (-1.46, -.08)], .07)[:-1])
    C = [liscio(tinta(c), .85, .15, .01) for c in ("#d8402a", "#f0a21c", "#2f8fb0", "#e8607a", "#f6c445")]
    r = random.Random(7)
    k = 0
    for x0, n, l in ((1.00, 13, .46), (.76, 17, .52), (.50, 17, .52), (.26, 15, .50)):
        for j in range(n):
            g = -104 + 208 * j / (n - 1)
            x = x0 + .04 * r.random()
            t = math.radians(g)
            ll = min(l, (.66) / max(.2, abs(math.sin(t))), (1.47 - x) / max(.05, math.cos(t)) if math.cos(t) > .2 else 9)
            sagomato([goccia(x, .060, ll, .150, g)], .016, C[(k * 2 + j) % 5], .014 + .0016 * k, .005)
            k += 1
    sagomato([rett(.120, .460, .03)], .170, metallo("ottone", .12), .020, .030, .160, .060)
    z = pannello(a, liscio(col("petrolio"), .15, .85, .02), .130, .012, smusso=.050)
    piatta("PENNA MARKET", LILITA, -.660, .060, z + .003, 1.30, .220, pittura("crema", .02))
    sul_muro("spesa di", JOSEFINO, -.780, -.350, 1.00, .200, pittura("bordeaux", .05), peso=700)
    sul_muro("tutti i giorni", JOSEFINO, -.700, -.590, 1.30, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_marea_elettrica")
def f():
    """Elettricità: l'anguilla elettrica, che in coda ha la spina. Duecento volt puliti, e non si paga il canone."""
    strada((3.2, 1.5))
    p = curva([(-1.10, .10), (-.72, .32), (-.20, .30), (.30, .04), (.72, .06), (1.02, .26), (1.18, .34)], False, 12)
    n = len(p)
    ve, pa = liscio(tinta("#2f6f5a"), .10, .92, .02), liscio(tinta("#d9c75a"), .2, .8, .01)
    su, gi, me = [], [], []
    for k, (x, y) in enumerate(p):
        x0, y0 = p[max(0, k - 1)]
        x1, y1 = p[min(n - 1, k + 1)]
        l = math.hypot(x1 - x0, y1 - y0)
        nx, ny = -(y1 - y0) / l, (x1 - x0) / l
        q = .225 * (1 - .78 * (k / (n - 1)) ** 1.6)
        su.append((x + nx * q, y + ny * q))
        gi.append((x - nx * q, y - ny * q))
        me.append((x - nx * q * 1.30, y - ny * q * 1.30))
    sagomato([verso_su(p[3:] + me[3:][::-1])], .050, pa, .016, .020)
    a = verso_su(su[2:] + gi[2:][::-1] + curva([gi[2], (-1.24, -.14), (-1.42, -.06), (-1.44, .12), (-1.30, .30), su[2]], False, 6)[1:-1])
    z = pannello(a, ve, .120, .020, smusso=.050)
    borchia(-1.26, .15, z - .006, .034, liscio(col("giallo"), .2, .8, 0))
    borchia(-1.265, .15, z + .012, .017, liscio((.02, .02, .02), .1, 1., 0))
    tubo([(-1.43, .02, z - .05), (-1.30, .00, z - .004), (-1.16, .05, z + .002)], .008, liscio(tinta("#123a2e"), .5, .4, 0))
    sp = spostata(rett(.190, .200, .04), 1.240, .375, 22)
    ne = liscio((.05, .05, .055), .4, .5, .02)
    sagomato([verso_su(sp)], .110, ne, .020, .024)
    for d in (-.050, .050):
        x, y = 1.240 - d * math.sin(math.radians(22)), .375 + d * math.cos(math.radians(22))
        tubo([(x + .08, y + .03, .075), (x + .20, y + .08, .075)], .016, metallo("ottone", .12), morbido=False)
    for x, y, g, q in ((-.96, .58, 10, .9), (.30, .44, -12, 1.), (.70, .52, 14, .8)):
        f_ = [(.00, .13), (-.07, -.01), (-.005, -.01), (-.04, -.14), (.08, .03), (.015, .03), (.06, .13)]
        sagomato([verso_su(spostata([(u * q, v * q) for u, v in f_], x, y, g))], .024, liscio(col("giallo"), .3, .6, 0), .012, .005)
    scritta("Marea Elettrica", LOBSTER, 0, -.330, .012, 2.60, .400, liscio(col("blu"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("cavi · lampadine · prese", JOSEFINO, 0, -.640, 2.00, .150, pittura("bordeaux", .05), peso=700)


@insegna("nardo_roxana")
def f():
    """Bar: il nasone di Cirano che spunta da sotto al cappello, e sulla punta la rosa per Roxana. Lei intanto ordina un leccese."""
    strada((3.2, 1.6))
    ne, pe = liscio(tinta("#3a2a4a"), .8, .2, .02), liscio(tinta("#e2a67c"), .5, .45, .02)
    sagomato([verso_su(curva([(-1.20, .30), (-.90, .24), (-.60, .22), (-.22, .06), (.06, -.16), (.00, -.30), (-.22, -.32), (-.50, -.28), (-.62, -.34), (-.60, -.60), (-.78, -.72), (-1.00, -.66), (-1.16, -.40), (-1.26, .0)], True, 8))], .100, pe, .014, .040)
    tubo([(-.86, .12, .114), (-.76, .07, .116), (-.64, .10, .114)], .012, liscio(tinta("#2c180e"), .6, .3, 0))
    sagomato([verso_su(curva([(-.66, -.33), (-.50, -.36), (-.28, -.42), (-.14, -.56), (-.30, -.52), (-.50, -.48), (-.70, -.44)], True, 6))], .040, liscio(tinta("#2c180e"), .6, .3, .02), .096, .014)
    a = verso_su(curva([(-1.46, .26), (-1.10, .22), (-.60, .26), (-.10, .36), (-.26, .46), (-.56, .46), (-.66, .68), (-.96, .72), (-1.20, .62), (-1.26, .42)], True, 8))
    sagomato([a], .140, ne, .024, .040)
    for k in range(11):
        t = k / 10
        sagomato([goccia(-1.18 + .40 * t * 1.2, .44 + .08 * math.sin(3 * t), .22, .100, 150 - 110 * t)], .016, liscio(col("carminio"), .8, .1, .01), .168 + .002 * k, .005)
    tubo([(.02, -.16, .090), (.22, -.02, .080), (.30, .22, .080)], .020, liscio(col("bosco"), .4, .5, 0))
    sagomato([goccia(.20, -.02, .17, .090, 200)], .014, liscio(col("verde"), .4, .5, 0), .080, .004)
    ro = [liscio(tinta(c), .5, .4, .01) for c in ("#a3142a", "#c81f38", "#8a0f22")]
    for j, (m, q) in enumerate(((6, .150), (5, .110), (4, .070))):
        for k in range(m):
            t = 2 * math.pi * k / m + .5 * j
            sagomato([ovale(q * 1.1 / 2, q / 2, 24)], .030, ro[(j + k) % 3], .085 + .016 * j + .0015 * k, .012, .30 + q * .55 * math.cos(t), .34 + q * .55 * math.sin(t))
    borchia(.30, .34, .150, .034, ro[1])
    scritta("Roxana", LOBSTER, .950, .020, .012, 1.02, .400, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("caffè leccese", JOSEFINO, .740, -.350, 1.40, .210, pittura("bosco", .05), peso=700)
    sul_muro("rustici", JOSEFINO, .740, -.610, .80, .200, pittura("bosco", .05), peso=700)


@insegna("nardo_tentativi_d_arte")
def f():
    """Belle arti: il pasticciotto attaccato al muro col nastro. Tentativo numero dodici: gli altri undici se li è mangiati il critico."""
    strada((3.2, 1.6))
    z = pannello(rett(2.92, 1.50, .01), liscio(tinta("#f4f1ea"), .9, .1, .03), .030, .012, smusso=.006)
    cx, cy = -.840, .060
    pa = granuloso((.86, .56, .22), (.64, .34, .09), 18, .010, .5)
    zp = pannello(ovale(1.000 / 2, .720 / 2, 80), pa, .130, z - .002, x=cx, y=cy, smusso=.060)
    sagomato([ovale(.820 / 2, .550 / 2, 70), ovale(.780 / 2, .515 / 2, 70)[::-1]], .006, liscio(tinta("#a8642a"), .6, .3, .02), zp - .006, .002, cx, cy)
    na = liscio(tinta("#a9adb2"), .30, .75, .04)
    sagomato([rotta(1.300, .230, .008, .04, 3)], .008, na, zp + .002, .003, cx, cy, 34)
    for k in range(5):
        sagomato([spostata(rett(.006, .220, .001), cx + (-.44 + .22 * k) * math.cos(math.radians(34)), cy + (-.44 + .22 * k) * math.sin(math.radians(34)), 34)], .001, liscio(tinta("#8a8e94"), .5, .5, 0), zp + .010, .0003)
    piatta("TENTATIVI", ABRIL, .640, .420, z + .002, 1.34, .270, pittura("nero", .03))
    piatta("D'ARTE", ABRIL, .640, .110, z + .002, 1.00, .270, pittura("carminio", .03))
    zt = pannello(rett(1.16, .500, .008), liscio(col("bianco"), .7, .3, .02), .010, z, x=.640, y=-.370, smusso=.003)
    piatta("colori · tele", JOSEFINO, .640, -.270, zt + .001, .96, .140, pittura("nero", .03), peso=700)
    piatta("pennelli", JOSEFINO, .640, -.460, zt + .001, .66, .140, pittura("nero", .03), peso=700)


@insegna("nardo_coffee_taim")
def f():
    """Bar: la moka con l'orologio al posto della pancia. Segna sempre le dieci e dieci: ora del caffè, e del secondo caffè."""
    strada((3.2, 1.6))
    al = metallo("alluminio", .14, .05, .15)
    ne = liscio((.05, .05, .055), .25, .7, .02)
    cx = -.860
    sagomato([verso_su([(cx - .46, -.74), (cx + .46, -.74), (cx + .32, -.20), (cx - .32, -.20)])], .150, al, .012, .024)
    sagomato([rett(.700, .100, .03)], .180, al, .012, .026, cx, -.160)
    sagomato([verso_su([(cx - .32, -.12), (cx + .32, -.12), (cx + .44, .42), (cx - .58, .46), (cx - .42, .34)])], .150, al, .012, .024)
    sagomato([verso_su([(cx - .46, .44), (cx + .46, .44), (cx + .14, .62), (cx - .14, .62)])], .140, al, .014, .020)
    borchia(cx, .690, .060, .060, ne)
    tubo([(cx + .40, .36, .080), (cx + .68, .36, .080), (cx + .64, .0, .080), (cx + .54, -.10, .080)], .046, ne)
    for x in (-.15, .15):
        tubo([(cx + x * .9, -.10, .162), (cx + x * 1.3, .42, .162)], .006, liscio(tinta("#8a8e94"), .4, .6, 0), morbido=False)
        tubo([(cx + x * 1.0, -.22, .162), (cx + x * 1.45, -.72, .162)], .006, liscio(tinta("#8a8e94"), .4, .6, 0), morbido=False)
    sagomato([cerchio(.235, 60)], .030, liscio(col("carminio"), .2, .8, .02), .158, .010, cx, -.460)
    sagomato([cerchio(.200, 60)], .004, liscio(col("crema"), .3, .6, .02), .188, .001, cx, -.460)
    for k in range(12):
        t = math.radians(30 * k)
        sagomato([rett(.036 if k % 3 == 0 else .020, .010, .001)], .002, ne, .192, .0004, cx + .170 * math.cos(t), -.460 + .170 * math.sin(t), 30 * k)
    for g, l, q in ((150, .100, .011), (30, .145, .008)):
        t = math.radians(g)
        tubo([(cx, -.460, .197), (cx + l * math.cos(t), -.460 + l * math.sin(t), .197)], q, ne, morbido=False)
    scritta("Coffee", LOBSTER, .640, .420, .012, 1.40, .400, liscio(col("marrone"), .2, .7, .04), d=.042, smusso=.007)
    scritta("Taim", LOBSTER, .660, .000, .012, 1.16, .400, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("caffè leccese", JOSEFINO, .660, -.370, 1.40, .200, pittura("bosco", .05), peso=700)
    sul_muro("rustici", JOSEFINO, .660, -.620, .80, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_peccato_di_gola")
def f():
    """Rosticceria: la grata del confessionale, e di là c'è un panzerotto. Tre pittule e un'Avemaria, e siamo pari."""
    strada((3.2, 1.05))
    le = vero("dark_wood", .8, luce=1.0)
    z = pannello(rett(2.94, .960, .02), le, .060, .012, smusso=.016)
    cx = -1.020
    def arc(w, h):
        return verso_su([(cx - w, -.400), (cx + w, -.400), (cx + w, .08)] + [(cx + w * math.cos(t), .08 + h * math.sin(t)) for t in [math.pi * k / 24 for k in range(1, 24)]] + [(cx - w, .08)])
    sagomato([arc(.350, .340)], .050, vero("oak_veneer_01", .5, luce=.8), z - .004, .014)
    sagomato([arc(.290, .285)], .004, liscio((.05, .03, .025), .9, 0, 0), z + .046, .001)
    pa = granuloso((.90, .62, .26), (.66, .38, .10), 14, .014, .7)
    pz = [(cx + .250 * math.cos(t), -.160 + .260 * math.sin(t)) for t in [math.pi * k / 30 for k in range(31)]]
    sagomato([verso_su(pz)], .040, pa, z + .050, .018)
    for k in range(9):
        t = math.pi * (k + .5) / 9
        borchia(cx + .240 * math.cos(t), -.160 + .250 * math.sin(t), z + .060, .026, pa)
    ot = metallo("ottone", .15)
    for k in range(-6, 7):
        for s in (-1, 1):
            q = []
            for j in range(41):
                y = -.40 + .78 * j / 40
                x = .098 * k + s * (y + .05) * .8
                if abs(x) < .285 and (y < .08 or (x / .285) ** 2 + ((y - .08) / .28) ** 2 < 1):
                    q.append((cx + x, y, z + .100 + .004 * s))
            if len(q) > 2:
                tubo([q[0], q[-1]], .007, ot, morbido=False)
    piatta("Peccato di Gola", LOBSTER, .400, .110, z + .002, 1.94, .340, pittura("giallo", .03))
    piatta("pittule · panzerotti", JOSEFINO, .400, -.240, z + .002, 1.66, .185, pittura("crema", .03), peso=700)


@insegna("nardo_il_borgo_nuovo")
def f():
    """Pizzeria: la piantina del borgo nuovo, blu come le fanno i geometri. In mezzo, al posto della piazza, hanno approvato una pizza."""
    strada((3.2, 1.1))
    z = pannello(rett(2.92, 1.00, .01), liscio(tinta("#1f4f95"), .85, .1, .04), .014, .014, smusso=.003)
    li = liscio(tinta("#dbe8f7"), .8, .1, 0)
    gr = liscio(tinta("#3a69ab"), .85, .1, 0)
    for k in range(27):
        sagomato([rett(.004, .980, .001)], .0004, gr, z, .0001, -1.43 + .110 * k, 0)
    for k in range(9):
        sagomato([rett(2.900, .004, .001)], .0004, gr, z + .00005, .0001, 0, -.44 + .110 * k)
    def casa(x, y, w, h):
        sagomato([rett(w, h, .002), rett(w - .024, h - .024, .002)[::-1]], .003, li, z + .0006, .0004, x, y)
        sagomato([rett(.010, h - .02, .001)], .003, li, z + .0006, .0004, x + w * .12, y)
    for x, y, w, h in ((-1.24, .32, .30, .24), (-.84, .36, .26, .18), (-1.27, -.02, .24, .28), (-1.24, -.34, .30, .22), (-.84, -.38, .28, .16), (-.44, .36, .24, .18), (-.44, -.38, .24, .16)):
        casa(x, y, w, h)
    px = -.730
    sagomato([cerchio(.215, 50)], .024, granuloso((.88, .62, .30), (.66, .40, .14), 18, .008, .8), z, .010, px, -.005)
    sagomato([cerchio(.175, 50)], .004, liscio(tinta("#c8351c"), .3, .6, .02), z + .022, .001, px, -.005)
    for x, y in ((.07, .06), (-.08, .04), (.0, -.08), (.09, -.07)):
        sagomato([cerchio(.032, 20)], .003, liscio(tinta("#fff6e0"), .35, .6, 0), z + .026, .001, px + x, -.005 + y)
    piatta("Il Borgo", LOBSTER, .560, .250, z + .003, 1.20, .300, pittura("crema", .03))
    piatta("Nuovo", LOBSTER, .560, -.080, z + .003, 1.00, .290, pittura("giallo", .03))
    piatta("forno a legna", JOSEFINO, .560, -.340, z + .003, 1.24, .150, pittura("crema", .03), peso=700)


@insegna("nardo_da_selenite")
def f():
    """Panificio: l'alba vista dalla Luna, e quella che sorge è una puccia. Selenite sforna alle quattro, ora lunare."""
    strada((3.2, 1.0))
    z = pannello(rett(2.94, .920, .02), liscio(tinta("#10142b"), .8, .2, .02), .020, .012, smusso=.004)
    r = random.Random(9)
    for k in range(60):
        x, y = r.uniform(-1.42, 1.42), r.uniform(-.10, .43)
        sagomato([cerchio(r.uniform(.004, .010), 6)], .001, acceso((1., .97, .85), 1.), z, .0003, x, y)
    pu = granuloso((.84, .56, .26), (.58, .33, .11), 16, .014, .8)
    sagomato([verso_su([(-.980 + .330 * math.cos(t), -.060 + .330 * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]])], .080, pu, z, .040)
    for x, y, g in ((-1.06, .06, 50), (-.94, .08, 50), (-.82, .10, 50)):
        sagomato([goccia(x - .05, y - .05, .18, .034, g)], .004, liscio(tinta("#f6e3b8"), .9, 0, 0), z + .078, .001)
    lu = granuloso((.62, .61, .58), (.46, .45, .43), 9, .016, .95)
    a = curva([(-1.46, -.16), (-.80, -.10), (0, -.13), (.80, -.10), (1.46, -.18)], False, 8) + [(1.46, -.455), (-1.46, -.455)]
    zl = pannello(verso_su(a), lu, .110, .014, smusso=.020)
    for x, y, w in ((-1.22, -.24, .20), (1.22, -.26, .24), (-1.00, -.37, .14), (.98, -.39, .12)):
        sagomato([ovale(w / 2, w * .36 / 2, 30), ovale(w * .74 / 2, w * .22 / 2, 30)[::-1]], .012, lu, zl - .002, .005, x, y)
    piatta("Da Selenite", LOBSTER, .400, .155, z + .003, 1.76, .360, pittura("giallo", .02))
    piatta("puccia · pizzi · friselle", JOSEFINO, 0, -.300, zl + .006, 1.70, .145, pittura("nero", .02), peso=700)


@insegna("nardo_gold_en_plein")
def f():
    """Bar: la roulette, ferma sul trentacinque. Chi indovina beve gratis; chi no, beve lo stesso."""
    strada((3.2, 1.6))
    le, oro = vero("lacquered_cherry_wood", .8, luce=1.0), metallo("oro", .08)
    R = lambda q: [(q * 1.94 * math.cos(t), q * math.sin(t)) for t in [2 * math.pi * k / 110 for k in range(110)]]
    z = pannello(R(.752), le, .090, .012, smusso=.030)
    sagomato([R(.640), R(.626)[::-1]], .012, oro, z, .004)
    n = 24
    for k in range(n):
        t0, t1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        c = "verde" if k == 0 else "carminio" if k % 2 else "nero"
        p = [(.450 * 1.94 * math.cos(t0), .450 * math.sin(t0)), (.624 * 1.94 * math.cos(t0), .624 * math.sin(t0)), (.626 * 1.94 * math.cos((t0 + t1) / 2), .626 * math.sin((t0 + t1) / 2)), (.624 * 1.94 * math.cos(t1), .624 * math.sin(t1)), (.450 * 1.94 * math.cos(t1), .450 * math.sin(t1))]
        sagomato([verso_su(p)], .004, liscio(col(c), .2, .8, .01), z, .0008)
        tubo([(.450 * 1.94 * math.cos(t0), .450 * math.sin(t0), z + .005), (.626 * 1.94 * math.cos(t0), .626 * math.sin(t0), z + .005)], .006, oro, morbido=False)
    num = ("0", "32", "15", "19", "4", "21", "2", "25", "17", "34", "6", "27", "13", "36", "11", "30", "8", "23", "10", "35", "24", "16", "33", "1")
    for k, v in enumerate(num):
        t = 2 * math.pi * (k + .5) / n
        piatta(v, OSWALD, .540 * 1.94 * math.cos(t), .540 * math.sin(t), z + .006, .12, .070, pittura("crema", .02), peso=700)
    zc = pannello(R(.446), liscio(tinta("#f4ead0"), .3, .6, .03), .016, z, smusso=.005)
    t = 2 * math.pi * 19.5 / n
    borchia(.480 * 1.94 * math.cos(t), .480 * math.sin(t), z + .010, .036, liscio(col("bianco"), .1, .9, 0))
    piatta("Gold en Plein", LOBSTER, 0, .070, zc + .002, 1.36, .290, pittura("bordeaux", .02))
    piatta("colazioni · aperitivi", JOSEFINO, 0, -.190, zc + .002, 1.10, .120, pittura("bosco", .02), peso=700)


@insegna("nardo_l_erbaccia")
def f():
    """Libreria: l'erbaccia strappata con tutta la radice, che è più lunga di lei. Crescono così, le idee: dove nessuno le ha seminate."""
    strada((3.2, 1.6))
    ra = liscio(tinta("#a87c4f"), .85, .1, .03)
    p = curva([(-.30, .36), (.10, .30), (.50, .36), (.90, .28), (1.20, .34), (1.47, .30)], False, 9)
    n = len(p)
    sagomato([verso_su([(x, y + .085 * (1 - .9 * k / (n - 1))) for k, (x, y) in enumerate(p)] + [(x, y - .085 * (1 - .9 * k / (n - 1))) for k, (x, y) in enumerate(p)][::-1])], .070, ra, .020, .026)
    for x, y, dx, dy in ((.14, .30, .22, .20), (.44, .34, .18, -.18), (.72, .33, .24, .18), (1.00, .30, .20, -.16), (.26, .32, .10, -.16)):
        tubo([(x, y, .050), (x + dx * .5, y + dy * .7, .044), (x + dx, y + dy, .036)], .014, ra)
    ve = [liscio(tinta(c), .5, .4, .02) for c in ("#4f8a35", "#3d7029", "#6aa545")]
    for k, (g, l) in enumerate(((186, .86), (208, .80), (164, .82), (230, .52), (142, .56), (254, .36))):
        d = []
        for j in range(7):
            t = j / 6
            w = .030 + .085 * math.sin(math.pi * min(1, t * 1.02)) ** .8
            d += [(l * (t - .015), w * .45), (l * (t + .05), w)] if j < 6 else [(l, .0)]
        q = [(0, .018)] + d + [(x, -y) for x, y in d[-2::-1]] + [(0, -.018)]
        q = [(x, max(-.73, min(.74, y))) for x, y in spostata(q, -.300, .360, g)]
        sagomato([verso_su(q)], .016, ve[k % 3], .020 + .007 * k, .005)
    tubo([(-.30, .36, .080), (-.50, .46, .090), (-.66, .62, .090)], .020, ve[2])
    gi = [liscio(tinta(c), .6, .3, .01) for c in ("#f6c020", "#ffd84a")]
    for j, (m, q) in enumerate(((18, .175), (14, .130), (9, .080))):
        for k in range(m):
            sagomato([goccia(-.70, .575, q, .046, 360 / m * k + 9 * j)], .010, gi[(k + j) % 2], .100 + .012 * j + .0005 * k, .003)
    scritta("L'Erbaccia", LOBSTER, .440, -.250, .012, 1.96, .500, liscio(col("bosco"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("libri · eventi", JOSEFINO, .300, -.640, 1.50, .180, pittura("bordeaux", .05), peso=700)


@insegna("nardo_oculato")
def f():
    """Ottica: la porta di casa con lo spioncino, e di là qualcuno che guarda. Ha visto benissimo, ma dice che non c'è."""
    strada((3.2, 1.1))
    le = vero("lacquered_cherry_wood", .9, luce=.95)
    z = pannello(rett(2.94, 1.00, .01), le, .050, .012, smusso=.012)
    for x, w in ((.420, 1.960),):
        sagomato([rett(w, .840, .01), rett(w - .070, .770, .01)[::-1]], .020, le, z - .002, .008, x, 0)
    ot = metallo("ottone", .10, .1, .1)
    cx = -1.040
    sagomato([cerchio(.350, 70), cerchio(.245, 60)[::-1]], .080, ot, z - .002, .030, cx, 0)
    sagomato([cerchio(.250, 60)], .010, liscio(tinta("#f4f1ea"), .08, .95, 0), z, .004, cx, 0)
    sagomato([cerchio(.165, 50)], .006, liscio(tinta("#3f7f9a"), .1, .9, 0), z + .010, .002, cx + .03, -.01)
    sagomato([cerchio(.085, 40)], .004, liscio((.02, .02, .02), .05, 1., 0), z + .016, .001, cx + .03, -.01)
    sagomato([cerchio(.030, 20)], .003, liscio(col("bianco"), .1, .9, 0), z + .020, .001, cx - .02, .05)
    sagomato([verso_su([(cx + .248 * math.cos(t), .248 * math.sin(t)) for t in [math.radians(g) for g in range(24, 157, 6)]] + [(cx - .12, .13), (cx, .155), (cx + .12, .13)])], .016, liscio(tinta("#e2a67c"), .5, .4, .01), z + .010, .004)
    for k in range(8):
        t = math.radians(45 * k + 22)
        bullone(cx + .297 * math.cos(t), .297 * math.sin(t), z + .070, .020, ot)
    piatta("OCULATO", LILITA, .420, .120, z + .002, 1.60, .330, pittura("crema", .02))
    piatta("occhiali da vista · da sole", JOSEFINO, .420, -.220, z + .002, 1.66, .150, pittura("giallo", .02), peso=700)


@insegna("nardo_nikolo_bicc")
def f():
    """Ristorante: le tre palle d'oro di san Nicola, che qui sono arancini. Il santo le regalava, Nikolò fa lo sconto."""
    strada((3.2, 1.6))
    oro = metallo("oro", .10)
    sagomato([rett(1.240, .080, .03)], .100, oro, .012, .024, -.780, -.600)
    for s in (-1, 1):
        tubo([(-.780 + s * .40, -.64, .070), (-.780 + s * .52, -.735, .070)], .030, oro)
    ar = [granuloso(a, b, 16, .022, .7) for a, b in (((.94, .60, .18), (.72, .38, .07)), ((.90, .55, .15), (.66, .34, .06)))]
    for k, (x, y, q) in enumerate(((-1.100, -.270, .300), (-.460, -.270, .300), (-.780, .250, .310))):
        e = [(q * math.cos(t) * (1 + .014 * math.sin(5 * t + k)), q * math.sin(t) * (1 + .014 * math.cos(4 * t))) for t in [2 * math.pi * j / 60 for j in range(60)]]
        sagomato([verso_su(e)], .220, ar[k % 2], .016 + .004 * k, .130, x, y)
        sagomato([goccia(x - .04, y + q * .1, .20, .100, 60 - 40 * k)], .010, liscio(col("verde"), .4, .5, 0), .238, .003) if k == 2 else None
    for k in range(11):
        t = math.radians(20 + 14 * k)
        if 24 < math.degrees(t) < 156:
            sagomato([spostata([(0, -.016), (.090, 0), (0, .016)], -.780 + .400 * math.cos(t), min(.64, .250 + .400 * math.sin(t)), math.degrees(t))], .020, oro, .012, .005)
    scritta("Nikolò", LOBSTER, .700, .400, .012, 1.34, .410, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("Bicc", LOBSTER, .700, -.020, .012, .96, .400, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("antipasti · primi", JOSEFINO, .700, -.380, 1.44, .190, pittura("bosco", .05), peso=700)
    sul_muro("dolci", JOSEFINO, .700, -.620, .56, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_fascion")
def f():
    """Bar: la fascia di Miss, di raso, con la coccarda. Ha vinto lei, nonostante il panino in mano durante la sfilata."""
    strada((3.2, 1.3))
    ra = liscio(tinta("#f0c8d4"), .18, .8, .02)
    a = verso_su(curva([(-1.46, .04), (-.80, .26), (0, .30), (.80, .16), (1.40, -.10), (1.44, -.50), (.80, -.32), (0, -.18), (-.80, -.22), (-1.44, -.40)], True, 9))
    z = pannello(a, ra, .050, .012, smusso=.016)
    fu = metallo("oro", .12)
    for d in (.030, -.030):
        q = curva([(-1.42, .0), (-.80, .22), (0, .26), (.80, .12), (1.38, -.13)] if d > 0 else [(-1.41, -.35), (-.80, -.175), (0, -.135), (.80, -.27), (1.40, -.44)], False, 9)
        tubo([(x, y, z) for x, y in q], .010, fu)
    cx, cy = -1.060, .120
    for j, (q, c) in enumerate(((.320, "carminio"), (.240, "crema"), (.160, "carminio"))):
        p = [(cx + (q if k % 2 == 0 else q * .88) * math.cos(math.pi * k / 18), cy + (q if k % 2 == 0 else q * .88) * math.sin(math.pi * k / 18)) for k in range(36)]
        sagomato([p], .022, liscio(col(c), .25, .7, .01), z + .004 + .022 * j, .006)
    for g in (250, 285):
        t = math.radians(g)
        q = spostata([(0, -.070), (.56, -.080), (.50, 0), (.56, .080), (0, .070)], cx, cy, g)
        sagomato([verso_su(q)], .012, liscio(col("carminio"), .25, .7, .01), z - .006 + .002 * (g > 260), .004)
    sagomato([cerchio(.110, 40)], .010, fu, z + .070, .006, cx, cy)
    piatta("1", ALFA, cx, cy, z + .082, .10, .130, pittura("bordeaux", .02))
    piatta("FASCION", LIMELIGHT, .260, .030, z + .004, 1.36, .230, pittura("bordeaux", .02), grasso=.012, gradi=-5)
    sul_muro("caffè in ghiaccio · panini", JOSEFINO, .260, -.530, 2.10, .180, pittura("bosco", .05), peso=700)


@insegna("nardo_todos")
def f():
    """Supermercato: tutti quanti nel carrello. Il carrello ha detto basta, loro hanno detto un'altra cosa sola e poi andiamo."""
    strada((3.2, 1.6))
    r = random.Random(11)
    gr = metallo("alluminio", .15)
    cose = [("rett", -1.02, .34, .26, .48, "giallo", 6), ("rett", -.72, .40, .22, .58, "petrolio", -5), ("ov", -.42, .28, .32, .32, "arancio", 0), ("rett", -.14, .38, .24, .56, "carminio", 8), ("ov", .14, .28, .36, .30, "verde", 0), ("rett", .44, .40, .20, .60, "viola", -7), ("rett", .72, .32, .30, .46, "blu", 5), ("ov", 1.00, .26, .28, .28, "carminio", 0), ("rett", -.90, .18, .30, .30, "fucsia", -10), ("rett", .26, .44, .16, .56, "bosco", 4)]
    for k, (t, x, y, w, h, c, g) in enumerate(cose):
        m = liscio(col(c), .25, .7, .02)
        if t == "rett":
            zc = pannello(rett(w, h, .025), m, .090, .014 + .003 * k, x=x, y=y, gradi=g, smusso=.018)
            sagomato([rett(w * .8, h * .26, .01)], .002, liscio(col("crema"), .4, .5, 0), zc, .0005, x - math.sin(math.radians(g)) * h * .14, y + h * .14, g)
        else:
            sagomato([ovale(w / 2, h / 2, 40)], .130, m, .014 + .003 * k, .060, x, y)
    for k in range(5):
        y = .16 - .125 * k
        tubo([(-1.22 + .045 * k, y, .175), (1.20 - .045 * k, y, .175)], .012, gr, morbido=False)
    for k in range(20):
        t = k / 19
        tubo([(-1.22 + 2.42 * t, .16, .170), (-1.04 + 2.06 * t, -.34, .170)], .008, gr, morbido=False)
    tubo([(1.20, .16, .170), (1.34, .30, .150), (1.47, .32, .140)], .026, liscio(col("carminio"), .3, .6, .02))
    tubo([(-1.02, -.34, .140), (-1.00, -.52, .120), (1.00, -.52, .120), (1.02, -.34, .140)], .018, gr, morbido=False)
    for x in (-.86, .86):
        sagomato([cerchio(.095, 40)], .070, liscio((.05, .05, .055), .6, .3, .02), .050, .020, x, -.640)
        borchia(x, -.640, .120, .034, gr)
    zt = pannello(rett(1.66, .400, .04), liscio(col("crema"), .35, .6, .02), .014, .190, x=0, y=-.085, smusso=.004)
    piatta("TODOS", PAYTONE, 0, -.085, zt + .001, 1.40, .320, pittura("carminio", .02))
    sul_muro("spesa di tutti i giorni", JOSEFINO, 0, -.660, 1.40, .140, pittura("bosco", .05), peso=700)


@insegna("nardo_fon")
def f():
    """Parrucchiere: il casco asciugacapelli, quello dove si legge la rivista. Da lì sotto si sente tutto: si fa solo finta di no."""
    strada((3.2, 1.6))
    me, ne = liscio(tinta("#7fc4b8"), .10, .92, .02), liscio((.05, .05, .055), .5, .4, .02)
    cr = metallo("alluminio", .08)
    a = [(-.35 + 1.060 * math.cos(t), -.20 + .880 * math.sin(t)) for t in [math.pi * k / 50 for k in range(51)]]
    a = [(-1.41, -.36)] + a[::-1] + [(.71, -.36)]
    z = pannello(verso_su(a), me, .190, .012, smusso=.110)
    sagomato([rett(2.240, .130, .05)], .210, cr, .014, .036, -.350, -.400)
    for k in range(17):
        sagomato([rett(.060, .080, .02)], .006, ne, .222, .002, -1.310 + .120 * k, -.400)
    sagomato([rett(.300, .060, .03)], .180, cr, .012, .024, -.350, .690)
    tubo([(.60, .20, .080), (.90, .36, .080), (1.14, .20, .080), (1.20, -.20, .080), (1.20, -.76, .080)], .046, cr)
    for k in range(3):
        borchia(.34, .10 - .11 * k, z - .030 - .012 * k, .034, liscio(col("carminio" if k == 0 else "crema"), .2, .8, 0))
    piatta("FON", RIGHTEOUS, -.480, .090, z + .004, 1.24, .500, pittura("bordeaux", .02))
    for k in range(4):
        x = -1.00 + .430 * k
        tubo([(x, -.52, .030), (x + .05, -.58, .030), (x - .04, -.64, .030), (x + .02, -.72, .030)], .014, liscio(col("carminio"), .6, .3, 0))
    zt = pannello(rett(.560, .440, .05), liscio(col("crema"), .6, .3, .02), .030, .130, x=1.180, y=-.440, smusso=.008)
    piatta("taglio", JOSEFINO, 1.180, -.350, zt + .001, .46, .140, pittura("bordeaux", .02), peso=700)
    piatta("piega", JOSEFINO, 1.180, -.540, zt + .001, .44, .140, pittura("bordeaux", .02), peso=700)


@insegna("nardo_visioni")
def f():
    """Ottica: la sfera di cristallo. Vede nel futuro: nel vostro ci sono un paio di progressive, e una montatura rossa."""
    strada((3.2, 1.6))
    cx, cy = -.820, .120
    vi = [liscio(tinta(c), .06, .98, 0) for c in ("#6a4fb0", "#8a74cf", "#b7a8ea", "#e0daf8")]
    for k in range(4):
        q = .610 - .120 * k
        sagomato([cerchio(q, 80)], .150 - .010 * k, vi[k], .020 + .018 * k, .080, cx - .025 * k, cy + .030 * k)
    zt = .020 + .018 * 3 + .150 - .030
    mo = liscio(col("carminio"), .15, .85, .01)
    for s in (-1, 1):
        sagomato([[(cx + s * .190 + x, cy - .02 + y) for x, y in ovale(.300 / 2, .220 / 2, 40)], [(cx + s * .190 + x, cy - .02 + y) for x, y in ovale(.240 / 2, .160 / 2, 40)][::-1]], .020, mo, zt + .004, .006)
        tubo([(cx + s * .335, cy + .02, zt + .014), (cx + s * .410, cy + .06, zt + .006)], .014, mo, morbido=False)
    tubo([(cx - .05, cy, zt + .014), (cx, cy + .03, zt + .018), (cx + .05, cy, zt + .014)], .012, mo)
    ot = metallo("ottone", .12)
    sagomato([verso_su(curva([(cx - .46, -.36), (cx - .30, -.46), (cx - .44, -.72), (cx + .44, -.72), (cx + .30, -.46), (cx + .46, -.36), (cx, -.42)], True, 6))], .210, ot, .014, .040)
    for x, y, l in ((-1.38, .62, .09), (-.18, .66, .10), (-.14, -.20, .07), (-1.44, -.14, .07)):
        sagomato([[(x + q * math.cos(t), y + q * math.sin(t)) for t, q in [(math.pi / 4 * k, l if k % 2 == 0 else l * .22) for k in range(8)]]], .012, liscio(col("giallo"), .3, .6, 0), .012, .002)
    scritta("Visioni", LOBSTER, .680, .240, .012, 1.50, .500, liscio(col("viola"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("occhiali", JOSEFINO, .700, -.220, 1.00, .220, pittura("bordeaux", .05), peso=700)
    sul_muro("lenti", JOSEFINO, .700, -.510, .60, .210, pittura("bordeaux", .05), peso=700)


@insegna("nardo_blenda")
def f():
    """Bar: il frullatore, acceso, con dentro il nome. Ci hanno messo di tutto: frutta, musica e due che non si parlavano."""
    strada((3.2, 1.6))
    ne, cr = liscio((.05, .05, .055), .25, .7, .02), metallo("alluminio", .1)
    sagomato([verso_su(raccorda([(-.50, -.74), (.50, -.74), (.38, -.46), (-.38, -.46), (-.50, -.74)], .04)[:-1])], .190, liscio(col("carminio"), .15, .85, .02), .012, .040)
    for s in (-1, 0, 1):
        borchia(s * .16, -.620, .196, .042, cr)
    b = verso_su(raccorda([(-.40, -.44), (.40, -.44), (.84, .54), (-.84, .54), (-.40, -.44)], .05)[:-1])
    fa = (("#e0452f", -.44, -.26), ("#f08a2c", -.26, -.04), ("#f7c33a", -.04, .20), ("#e8608a", .20, .42))
    z = pannello(b, liscio(tinta("#dcebee"), .05, 1., 0), .130, .020, smusso=.024)
    for k, (c, y0, y1) in enumerate(fa):
        on = [(-1.0 + .05 * j, y1 + .022 * math.sin(9 * (-1. + .05 * j) + k)) for j in range(41)]
        so = [(-1.0 + .05 * j, y0 + (.022 * math.sin(9 * (-1. + .05 * j) + k - 1) if k else 0)) for j in range(41)]
        ritaglia([verso_su(so + on[::-1])], b, liscio(tinta(c), .06, .96, 0), z - .002, .004, -.040)
    sagomato([rett(1.760, .110, .04)], .170, ne, .014, .030, 0, .590)
    sagomato([rett(.400, .090, .03)], .140, ne, .014, .026, 0, .690)
    tubo([(.76, .42, .080), (1.06, .38, .080), (.94, .0, .080), (.58, -.14, .080)], .044, liscio(tinta("#dcebee"), .05, 1., 0))
    piatta("Blenda", LILITA, 0, .120, z + .006, 1.06, .330, pittura("bordeaux", .02))
    for x, y, q, c in ((-1.10, .40, .090, "arancio"), (-1.34, .14, .070, "fucsia"), (1.34, .46, .075, "giallo"), (-1.20, .66, .055, "verde")):
        sagomato([goccia(x, y - q, q * 2.2, q * 1.5, 110)], .030, liscio(col(c), .08, .95, 0), .012, .014)
    sul_muro("aperitivi", JOSEFINO, -1.000, -.380, .92, .190, pittura("bordeaux", .05), peso=700)
    sul_muro("musica", JOSEFINO, 1.020, -.380, .74, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_al_mezzo_litro")
def f():
    """Ristorante: il mezzo litro di vetro, coricato, pieno fino alla riga. Dopo la riga è un litro, e dopo il litro è un'altra storia."""
    strada((3.2, 1.0))
    ve, vi = liscio(tinta("#d7e8e4"), .04, 1., 0), liscio(tinta("#7a1226"), .05, .96, 0)
    a = curva([(-1.44, -.28), (-1.46, .10), (-1.44, .38), (-.90, .42), (-.10, .40), (.36, .24), (.66, .16), (1.10, .18), (1.40, .28), (1.46, .26), (1.46, -.16), (1.40, -.18), (1.10, -.08), (.66, -.06), (.36, -.14), (-.10, -.30), (-.90, -.32)], True, 7)
    a = verso_su(a)
    z = pannello(a, ve, .110, .012, smusso=.050)
    ritaglia([verso_su([(-1.6, -.5), (.34, -.5), (.34, .6), (-1.6, .6)])], a, vi, z - .002, .006, -.046)
    sagomato([rett(.012, .380, .002)], .003, liscio(col("bianco"), .4, .5, 0), z + .005, .0008, .360, .045)
    piatta("½ L", OSWALD, .600, .055, z + .003, .36, .130, pittura("bordeaux", .02), peso=700)
    piatta("Al Mezzo Litro", LOBSTER, -.540, .055, z + .008, 1.56, .320, pittura("crema", .02))
    sul_muro("cucina di casa", JOSEFINO, .200, -.415, 1.30, .130, pittura("bosco", .05), peso=700)


costruisci_tutte()
