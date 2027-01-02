"""Le insegne di Gallipoli rifatte, seconda parte (sessantaseiesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("gallipoli_bomo")
def f():
    """Tabacchi: le due O del nome sono bombe nere dei cartoni animati, con la miccia già accesa."""
    strada((3.2, 1.55))
    def punte_(q):
        return [(q * (1 if k % 2 == 0 else .45) * math.cos(math.pi * k / 9), q * (1 if k % 2 == 0 else .45) * math.sin(math.pi * k / 9)) for k in range(18)]
    ma = plastica("carminio", .25, .6, .05)
    scritta("B", CHANGO, -1.130, -.020, .012, None, .600, ma, d=.070, smusso=.012)
    scritta("M", CHANGO, .300, -.020, .012, None, .600, ma, d=.070, smusso=.012)
    ne = liscio((.030, .030, .036), .10, 1., .04)
    for x in (-.420, 1.090):
        tornito([(0, 0), (.24, .006), (.335, .060), (.340, .100), (.27, .180), (.14, .225), (0, .238)], ne, x, -.040, .010, "Z", 60)
        sagomato([cerchio(.17, 50), cerchio(.07, 40)[::-1]], .004, pittura("crema", .03), .2352, .001, x, -.040)
        scatola(.150, .100, .100, ne, x + .165, .290, .030, .012, -30)
        tubo([(x + .190, .330, .080), (x + .230, .440, .090), (x + .170, .530, .090), (x + .215, .600, .090)], .014, corda_())
        sagomato([punte_(.095)], .010, acceso((1., .55, .10), 2.4), .084, .002, x + .215, .610)
        sagomato([punte_(.050)], .010, acceso((1., .90, .55), 3.), .096, .002, x + .215, .610)
    sul_muro("sali e tabacchi", CHANGO, 0, -.570, 2.00, .200, pittura("nero", .05))


@insegna("gallipoli_avandgarde_raho")
def f():
    """Scarpe: la scatola appena aperta, la carta velina che esce e il coperchio dietro."""
    strada((3.2, 1.5))
    ca, sc = pittura("arancio", .08), pittura("bordeaux", .08)
    sagomato([rett(2.90, .330, .01)], .030, ca, .008, .006, .030, .480, 3)
    sagomato([rett(2.80, .230, .01)], .004, sc, .0382, .001, .030, .480, 3)
    r = random.Random(4)
    for j in range(3):
        v = [(-1.36, -.10), (1.36, -.10)] + [(1.36 - 2.72 * k / 22, .14 + .05 * (2 - j) + (.10 if k % 2 else 0) + r.uniform(-.03, .04)) for k in range(23)]
        sagomato([verso_su(v)], .010, pittura(tinta(("#f4ece0", "#e8ddca", "#f7f1e6")[j]), .03), .040 + .014 * j, .003)
    z = pannello(rett(2.90, .700, .012), ca, .110, .010, y=-.300, smusso=.008)
    sagomato([spostata(rett(2.90, .700, .012), 0, -.300), spostata(rett(2.84, .640, .008), 0, -.300)[::-1]], .002, sc, z, .0004)
    piatta("AVANTGARDE", BEBAS, -.300, -.190, z, 1.98, .300, pittura("crema", .03), spazio=.03)
    piatta("RAHU", BEBAS, -.910, -.480, z, .76, .200, sc, spazio=.08)
    piatta("scarpe · borse", OSWALD, .100, -.480, z, .96, .130, pittura("crema", .03), peso=600)
    ze = pannello(rett(.460, .560, .01), pittura("bianco", .05), .003, z + .001, x=1.130, y=-.300, smusso=.001)
    figura_("ballerina-shoes", 1.130, -.200, ze, .190, pittura("nero", .03))
    piatta("37", OSWALD, 1.130, -.500, ze, .22, .110, pittura("nero", .03), peso=700)


@insegna("gallipoli_agadha")
def f():
    """Ristorante: la fetta d'agata lucidata, a fasce blu e viola, col cristallo in mezzo."""
    strada((3.2, 1.45))
    r = random.Random(6)
    f_ = [r.uniform(0, 6.28) for _ in range(5)]
    def o(a, b, m):
        return [(a * (1 + m * (math.sin(2 * t + f_[0]) * .5 + math.sin(3 * t + f_[1]) * .4 + math.sin(7 * t + f_[2]) * .16 + math.sin(13 * t + f_[3]) * .07)) * math.cos(t), b * (1 + m * (math.sin(2 * t + f_[0]) * .5 + math.sin(3 * t + f_[1]) * .4 + math.sin(7 * t + f_[2]) * .16 + math.sin(13 * t + f_[3]) * .07)) * math.sin(t)) for t in [2 * math.pi * k / 180 for k in range(180)]]
    sagomato([o(1.40, .630, .10)], .070, granuloso((.34, .27, .20), (.18, .14, .11), 20, .012, .8), .010, .016)
    fa = ("crema", "viola", "lilla", "notte", "azzurro", "crema", "blu", "celeste", "viola", "crema", "notte")
    for k, c in enumerate(fa):
        u = (0, .020, .045, .085, .110, .140, .152, .185, .210, .235, .247)[k]
        sagomato([o(1.360 - u, .590 - u, .10 - .004 * k)], .006, liscio(col(c), .05, 1., .02), .0765 + .0008 * k, .0005)
    z = .0905
    piatta("AGADHA", RIGHTEOUS, 0, .070, z, 1.56, .290, pittura("crema", .02), spazio=.03)
    piatta("cucina salentina", RIGHTEOUS, 0, -.160, z, 1.04, .110, pittura("giallo", .02))


@insegna("gallipoli_caffe_cattedrale")
def f():
    """Caffè: la facciata barocca di carparo, con le volute, e al posto del rosone la tazzina vista da sopra."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", 1.2, tinge=(.84, .66, .42), forza=.4, luce=1.2)
    a = [(-1.44, -.74), (1.44, -.74), (1.44, -.08), (1.20, -.06), (1.02, .02), (.86, .16), (.72, .32), (.62, .42), (.50, .46), (.50, .60), (.26, .68), (0, .75)]
    a = verso_su(a + [(-x, y) for x, y in a[1:-1][::-1]])
    z = pannello(a, pi, .070, .010, smusso=.012)
    for y, w, d_ in ((-.040, 2.94, .110), (-.700, 2.94, .110), (.470, 1.06, .100)):
        scatola(w, .066, d_, pi, 0, y, .010, .012)
    for s in (-1, 1):
        ricciolo(s * 1.02, .110, .080, .085, 1.6, pi, .016, s)
        for x in (1.380, .0):
            if x:
                sagomato([rett(.110, .560, .02)], .040, pi, z - .002, .012, s * x, -.370)
    sagomato([cerchio(.235, 70)], .024, liscio(col("bianco"), .08, 1., .02), z, .010, 0, .215)
    sagomato([cerchio(.170, 60), cerchio(.140, 60)[::-1]], .040, liscio(col("bianco"), .08, 1., .02), z + .020, .010, 0, .215)
    sagomato([cerchio(.145, 50)], .004, liscio((.14, .055, .018), .08, .9, 0), z + .030, .001, 0, .215)
    for k in range(8):
        sagomato([goccia(.012 * math.cos(math.pi * k / 4), .215 + .012 * math.sin(math.pi * k / 4), .110, .046, 45 * k)], .0006, pittura("sabbia", .03), z + .0342 + .00004 * k, .0001)
    sagomato([rett(.100, .040, .016)], .020, liscio(col("bianco"), .08, 1., .02), z + .024, .006, .200, .215)
    piatta("Caffè Cattedrale", ABRIL, 0, -.270, z, 2.46, .290, pittura("bordeaux", .05))
    piatta("cornetti · pasticciotti", ABRIL, 0, -.540, z, 1.70, .130, pittura("bosco", .05))


@insegna("gallipoli_malvin")
def f():
    """Pizzeria: la mozzarella che non si stacca: la fetta tirata da una parte, e i fili che reggono il nome."""
    strada((3.2, 1.45))
    cr, mo, po = granuloso((.80, .50, .18), (.58, .30, .08), 16, .008, .6), liscio((.92, .86, .70), .15, .8, .02), liscio((.66, .06, .02), .2, .8, .03)
    for s, g, x in ((-1, 0, -1.02), (1, 180, 1.02)):
        b = verso_su([(-.400, .560), (-.400, -.560), (.340, 0)])
        sagomato([spostata(verso_su(raccorda(b + [b[0]], .05)[:-1]), x, .060, g)], .050, po, .012, .014)
        sagomato([spostata(rett(.150, 1.24, .07), x + s * .400, .060)], .100, cr, .010, .036)
        sagomato([spostata(verso_su(curva([(-.300, .380), (-.300, -.360), (-.06, -.26), (.10, -.12), (.380, -.05), (.380, .06), (.08, .14), (-.08, .28)], True, 7)), x, .060, g)], .016, mo, .058, .007)
        for px, py in ((-.20, .18), (-.16, -.16), (.06, .00)):
            sagomato([cerchio(.060, 30)], .010, liscio((.44, .035, .02), .3, .6, .03), .072, .003, x + px if s < 0 else x - px, .060 + py)
    for k, y in enumerate((.400, .300, -.190, -.290)):
        y0 = .060 + (.20 - .11 * k if k < 2 else -.02 - .08 * (k - 2))
        tubo([(-.86, y0, .070), (-.50, y * .9, .066), (0, y - .045, .060), (.50, y * .9, .066), (.86, y0, .070)], .013 + .003 * (k % 2), mo)
    scritta("MALVIN", LILITA, 0, .055, .030, 1.18, .300, liscio(col("bordeaux"), .25, .7, .04), d=.046, smusso=.007)
    sul_muro("pizze · rustici · panzerotti", LILITA, 0, -.600, 2.30, .170, pittura("bosco", .05))


@insegna("gallipoli_desen")
def f():
    """Gioielleria: il paio d'orecchini a pendente, e in mezzo il nome appeso alla stessa catena."""
    strada((3.2, 1.5))
    oro = metallo("oro", .14, .1, .1)
    for s in (-1, 1):
        x = s * 1.110
        tubo([(x - .01, .50, .060), (x + .03, .66, .070), (x + .09, .62, .060), (x + .07, .50, .030)], .013, oro)
        tornito([(0, 0), (.090, .006), (.100, .024), (.070, .040), (0, .046)], oro, x, .440, .040, "Z", 40)
        sagomato([poligono(8, .058)], .030, liscio((.44, .01, .05), .03, 1., 0), .080, .014, x, .440)
        sagomato([verso_su([(x - .05, .36), (x + .05, .36), (x + .300, -.02), (x - .300, -.02)]), spostata(rett(.100, .09, .02), x, .12)[::-1]], .030, oro, .040, .008)
        for k in range(5):
            u = x - .240 + .120 * k
            catena((u, -.02, .060), (u, -.16 - .09 * (2 - abs(k - 2)), .060), oro, .034, .0045)
            sagomato([goccia(u, -.300 - .09 * (2 - abs(k - 2)), .190, .088, 90)], .050, liscio((.44, .01, .05) if k % 2 == 0 else (.02, .22, .14), .03, 1., 0), .036, .022)
    tubo([(-.92, .44, .060), (-.5, .33, .050), (0, .30, .050), (.5, .33, .050), (.92, .44, .060)], .008, oro)
    scritta("DESEN", MARCELLUS, 0, .020, .016, 1.44, .360, metallo("oro", .2, .15, .2), d=.034, grasso=.014, smusso=.005, spazio=.04)
    sul_muro("oro · argento", MARCELLUS, 0, -.400, 1.20, .150, pittura("bordeaux", .05), grasso=.006)


@insegna("gallipoli_le_garibardine")
def f():
    """Trattoria: il fazzoletto rosso dei garibaldini, annodato, coi pallini bianchi e l'orlo."""
    strada((3.2, 1.55))
    ro = stoffa("rosso", .14, .05)
    for s, g in ((-1, 205), (1, -25)):
        sagomato([verso_su(curva([(s * .04, .50), (s * .22, .66), (s * .42, .72), (s * .40, .58), (s * .22, .46)], True, 6))], .026, ro, .050, .010)
    a = verso_su(curva([(-1.46, .46), (-.75, .47), (-.2, .50), (.2, .50), (.75, .47), (1.46, .46), (1.05, .10), (.62, -.32), (.18, -.68), (0, -.75), (-.18, -.68), (-.62, -.32), (-1.05, .10)], True, 6))
    z = pannello(a, ro, .024, .012, smusso=.008)
    bi = pittura("crema", .04)
    sagomato([largo_(a, -.045), largo_(a, -.060)[::-1]], .0008, bi, z, .0001)
    pu = []
    for j in range(13):
        for k in range(26):
            x, y = -1.38 + .112 * k + .056 * (j % 2), .36 - .092 * j
            if abs(x) < 1.46 - max(0, .46 - y) * 1.18 - .17 and not (abs(x) < 1.06 and -.06 < y < .36) and not (abs(x) < .60 and -.30 < y < 0):
                pu.append(spostata(cerchio(.022, 16), x, y))
    sagomato(pu, .0008, bi, z, .0001)
    tornito([(0, 0), (.085, 0), (.095, .030), (.070, .064), (0, .072)], ro, 0, .520, .040, "Z", 30)
    piatta("Le Garibaldine", RYE, 0, .195, z, 1.72, .240, pittura("crema", .04))
    piatta("cucina salentina", RYE, 0, -.130, z, 1.04, .120, pittura("giallo", .04))


@insegna("gallipoli_vecchia_trattoria_cucina_sal")
def f():
    """Trattoria: il tavolo apparecchiato visto di fianco: la tovaglia lunga a quadri, il pane, il fiasco e due bicchieri."""
    strada((3.2, 1.6))
    le = vero("dark_wood", .7, 90, forza=.4, luce=1.5)
    for s in (-1, 1):
        scatola(.090, .30, .060, le, s * 1.22, -.620, .010, .012)
    n = 16
    g = [(-1.46, .20), (-1.46, -.46)]
    for k in range(n):
        g += [(-1.46 + 2.92 * (k + u) / n, -.46 - .060 * math.sin(math.pi * u)) for u in [j / 6 for j in range(1, 7)]]
    g = verso_su(g + [(1.46, .20)])
    z = pannello(g, stoffa("panna", .1, .05), .050, .030, smusso=.010)
    ro = pittura((.66, .14, .12), .05)
    for k in range(13):
        ritaglia([spostata(rett(.110, 1.4, 0), -1.32 + .22 * k, -.1)], g, pittura((.80, .40, .36), .05), z - .0005, d=.0010, bordo=-.012)
    for k in range(3):
        ritaglia([spostata(rett(3.1, .110, 0), 0, .100 - .22 * k)], g, ro, z + .0010, d=.0008, bordo=-.012)
    scatola(2.96, .050, .100, stoffa("panna", .1, .05), 0, .205, .014, .018)
    zt = pannello(rett(2.20, .520, .03), pittura("crema", .05), .010, z + .002, y=-.130, smusso=.003)
    piatta("Vecchia Trattoria", YESTER, 0, -.050, zt, 1.96, .290, pittura("bordeaux", .03), grasso=.010)
    piatta("CUCINA SALENTINA", JOSEFINO, 0, -.310, zt, 1.56, .115, pittura("bosco", .03), peso=700)
    sagomato([verso_su(curva([(-1.16, .24), (-1.20, .36), (-.98, .50), (-.62, .50), (-.40, .36), (-.44, .24)], True, 8))], .100, granuloso((.66, .38, .14), (.46, .23, .07), 18, .008, .7), .020, .040)
    for k in range(3):
        sagomato([rett(.022, .130, .008)], .004, pittura("sabbia", .1), .1185, .001, -.96 + .16 * k, .400, -24)
    tornito([(0, 0), (.120, .01), (.150, .07), (.145, .16), (.06, .27), (.036, .36), (.034, .47), (0, .47)], liscio((.03, .10, .03), .05, 1., .02), .240, .225, .090, "Y", 40)
    tornito([(.100, -.004), (.136, .01), (.158, .07), (.154, .14), (.150, .15)], granuloso((.72, .52, .24), (.52, .34, .12), 50, .008, .9), .240, .225, .090, "Y", 40)
    for x in (.70, .96):
        tornito([(0, 0), (.058, 0), (.076, .19), (.070, .19), (.060, .02)], liscio((.72, .78, .78), .03, 1., 0), x, .225, .080, "Y", 30)
        tornito([(0, .012), (.056, .012), (.066, .120), (0, .120)], liscio((.26, .008, .03), .05, 1., 0), x, .225, .080, "Y", 30)


@insegna("gallipoli_lena_market_di_rizzerro_lena")
def f():
    """Alimentari: il registratore di cassa di una volta, coi tasti tondi, la manovella e il cassetto che porta il nome."""
    strada((3.2, 1.6))
    ro, ot = liscio(col("bosco"), .18, .9, .06), metallo("ottone", .2, .2, .35)
    b = verso_su(raccorda([(-1.16, -.30), (1.16, -.30), (1.06, .30), (.80, .48), (-.80, .48), (-1.06, .30), (-1.16, -.30)], .10)[:-1])
    z = pannello(b, ro, .070, .012, smusso=.020)
    sagomato([rett(1.60, .330, .04)], .060, ot, .010, .012, 0, .570)
    zv = pannello(rett(1.48, .220, .02), pittura("crema", .03), .004, .068, y=.580, smusso=.001)
    piatta("TOTALE  0,00", OVERPASS, 0, .580, zv, 1.20, .130, pittura("nero", .03))
    for j in range(3):
        for k in range(9):
            x, y = -.800 + .200 * k, .330 - .175 * j
            tornito([(0, 0), (.062, 0), (.066, .020), (.056, .034), (0, .036)], ot, x, y, z - .004, "Z", 26)
            sagomato([cerchio(.050, 26)], .003, pittura("crema" if (j + k) % 4 else "carminio", .05), z + .0315, .001, x, y)
            piatta("123456789LENA€%+="[(j * 9 + k) % 16], OVERPASS, x, y, z + .0345, .050, .052, pittura("nero" if (j + k) % 4 else "crema", 0))
    tubo([(1.10, .00, .060), (1.30, .00, .060), (1.34, .26, .070)], .024, ot)
    borchia(1.345, .300, .075, .060, liscio((.05, .04, .04), .1, .9, 0))
    z = pannello(rett(2.92, .420, .03), ro, .120, .010, y=-.530, smusso=.016)
    filetto(spostata(rett(2.92, .420, .03), 0, -.530), .030, .008, ot, z)
    piatta("LENA MARKET", LIMELIGHT, -.380, -.530, z, 1.80, .250, pittura("crema", .03))
    piatta("alimentari", JOSEFINO, 1.000, -.465, z, .68, .120, pittura("giallo", .03), peso=700)
    piatta("casa", JOSEFINO, 1.000, -.610, z, .36, .095, pittura("giallo", .03), peso=700)


@insegna("gallipoli_sant_angero")
def f():
    """Ristorante: le due ali spiegate, penna per penna, e in mezzo solo il nome."""
    strada((3.2, 1.5))
    for s in (-1, 1):
        for j, (n, l, w, c) in enumerate(((11, .78, .135, "bianco"), (9, .52, .125, "panna"), (7, .30, .115, "bianco"))):
            for k in range(n):
                v = k / (n - 1)
                g = math.radians(82 - 112 * v)
                x0, y0 = .700 + .050 * math.sin(math.pi * v), .060 - .300 * v
                q = l * (1 - .34 * v ** 1.5)
                sagomato([ovale(q / 2, w / 2, 30)], .018, liscio(col(c), .4, .3, .04), .010 + .024 * j + .0022 * k, .006, s * (x0 + q * .5 * math.cos(g)), y0 + q * .46 * math.sin(g), s * math.degrees(g))
        tubo([(s * .700, .100, .090), (s * .740, -.060, .090), (s * .690, -.280, .080)], .050, liscio(col("bianco"), .4, .3, .04))
    scritta("Sant'Angelo", PLAYBALL, 0, .020, .012, 1.26, .300, liscio(col("blu"), .25, .6, .05), d=.034, grasso=.006, smusso=.005)
    sagomato([ovale(.260, .070, 50), ovale(.215, .040, 50)[::-1]], .024, metallo("oro", .15, .1, .1), .060, .010, 0, .440, 6)
    sul_muro("cucina salentina", PLAYBALL, 0, -.610, 1.56, .180, pittura("bordeaux", .05), grasso=.006)


@insegna("gallipoli_il_cattedrale")
def f():
    """Regali: le canne dell'organo della cattedrale, d'argento, che escono dalla cassa di noce col nome."""
    strada((3.2, 1.6))
    st, no, oro = metallo("alluminio", .18, .2, .2), vero("dark_wood", 1., forza=.4, luce=1.5), metallo("oro", .2, .15, .2)
    n = 25
    for k in range(n):
        u = abs(k - 12) / 12
        h = .40 + .52 * (.5 + .5 * math.cos(math.pi * 3 * u)) * (1 - .25 * u)
        x = -1.320 + .110 * k
        tornito([(0, 0), (.020, 0), (.048, .10), (.049, .10 + h - .01), (.040, .10 + h), (0, .10 + h)], st, x, -.290, .062, "Y", 20)
        sagomato([verso_su([(-.026, 0), (.026, 0), (.020, .034), (0, .070), (-.020, .034)])], .006, liscio((.03, .03, .03), .6, 0, 0), .106, .001, x, -.165)
    for s in (-1, 1):
        scatola(.080, .96, .120, no, s * 1.415, -.020, .010, .012)
        tornito([(0, 0), (.050, .0), (.030, .05), (.050, .10), (.020, .17), (0, .18)], oro, s * 1.415, .460, .070, "Y", 24)
    z = pannello(rett(2.94, .520, .012), no, .130, .010, y=-.480, smusso=.010)
    filetto(spostata(rett(2.94, .520, .012), 0, -.480), .034, .008, oro, z)
    piatta("LA CATTEDRALE", CINZEL, 0, -.415, z, 2.40, .240, pittura("crema", .03), peso=800)
    piatta("idee regalo", CINZEL, 0, -.630, z, 1.00, .110, pittura("giallo", .03), peso=700)


@insegna("gallipoli_vecchia_farmacia")
def f():
    """Regali: la cassettiera dello speziale, coi cassettini di noce e le targhette di porcellana."""
    strada((3.2, 1.55))
    no, ot = vero("lacquered_cherry_wood", .9, forza=.5, luce=1.2), metallo("ottone", .2, .25, .35)
    sagomato([rett(2.94, 1.38, .01)], .030, vero("dark_wood", .8, forza=.4), .008, .006, 0, 0)
    for s in (-1, 1):
        scatola(2.98, .060, .120, no, 0, s * .690, .010, .014)
    er = ("SALVIA", "ANICE", "MALVA", "ALLORO", "MIRTO", "TIMO", "CAMOMILLA", "MENTA", "NEPETA", "FINOCCHIO")
    for j, y in enumerate((.500, -.520)):
        for k in range(5):
            x = -1.156 + .578 * k
            z = pannello(rett(.555, .270, .01), no, .050, .030, x=x, y=y, smusso=.008)
            zt = pannello(rett(.400, .100, .02), liscio(col("bianco"), .08, 1., .03), .006, z, x=x, y=y + .050, smusso=.002)
            piatta(er[j * 5 + k], CINZEL, x, y + .050, zt, .340, .056, pittura("blu", .02), peso=700)
            tornito([(0, 0), (.018, 0), (.014, .016), (.030, .032), (.024, .046), (0, .050)], ot, x, y - .066, z, "Z", 24)
    z = pannello(rett(2.86, .700, .01), no, .056, .030, y=-.010, smusso=.010)
    a = cartiglio(2.60, .580)
    zt = pannello(a, liscio(col("bianco"), .08, 1., .04), .012, z, y=-.010, smusso=.004)
    sagomato([spostata(largo_(a, -.030), 0, -.010), spostata(largo_(a, -.044), 0, -.010)[::-1]], .0006, pittura("blu", .03), zt, .0001)
    piatta("Vecchia Farmacia", ABRIL, 0, .060, zt, 2.10, .270, pittura("blu", .03))
    piatta("idee regalo", ABRIL, 0, -.180, zt, .80, .120, pittura("carminio", .03))


@insegna("gallipoli_dimola_muzio")
def f():
    """Ristorante: il balcone del palazzo nobile, con la ringhiera panciuta e le mensole di pietra."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", 1., tinge=(.84, .68, .46), forza=.4, luce=1.2)
    fe = metallo("ferro", .35, .2, .3)
    scatola(2.94, .120, .200, pi, 0, -.300, .010, .014)
    scatola(2.84, .050, .170, pi, 0, -.380, .010, .010)
    z = pannello(arcata(2.60, .680, .10), pittura("bosco", .15, legno=True), .030, .010, y=.265, smusso=.006)
    sagomato([arcata(2.76, .760, .10), arcata(2.58, .660, .10)[::-1]], .050, pi, .010, .012, 0, .290)
    n = 29
    for k in range(n):
        x = -1.400 + .100 * k
        tubo([(x, -.240, .150), (x, -.200, .200), (x, -.120, .215), (x, -.020, .160), (x, .060, .150)], .010, fe)
    scatola(2.92, .034, .030, fe, 0, .070, .140, .006)
    scatola(2.92, .024, .024, fe, 0, -.232, .140, .005)
    piatta("DIMORA MUZZIO", CINZEL, 0, .345, z, 2.20, .250, pittura("crema", .04), peso=800)
    for x in (-1.20, 1.20):
        a = verso_su(curva([(-.11, .18), (.11, .18), (.10, .02), (.04, -.14), (-.05, -.18), (-.09, -.05)], True, 6))
        sagomato([spostata(a, x, -.565)], .130, pi, .010, .020)
        ricciolo(x, -.470, .142, .060, 1.5, pi, .012, 1)
    zt = pannello(rett(2.00, .230, .02), pittura("crema", .08), .016, .010, y=-.570, smusso=.003)
    piatta("cucina salentina", CINZEL, 0, -.570, zt, 1.70, .130, pittura("bordeaux", .03), peso=800)


@insegna("gallipoli_il_minuto_ortofrutta_da_alfr")
def f():
    """Fruttivendolo: la fetta d'arancia che fa da orologio: le lancette segnano un minuto alle dodici."""
    strada((3.2, 1.6))
    x, y = -.830, .020
    bu, al, po = granuloso((.90, .36, .03), (.76, .24, .01), 40, .006, .5), liscio((.90, .80, .62), .5, .2, 0), liscio((.90, .34, .02), .06, 1., .02)
    sagomato([cerchio(.660, 100)], .060, bu, .010, .018, x, y)
    sagomato([cerchio(.615, 90)], .006, al, .068, .002, x, y)
    for k in range(12):
        t = [math.radians(30 * k + 15 + v) for v in (-12.2, 12.2)]
        b = [(.100 * math.cos(math.radians(30 * k + 15)), .100 * math.sin(math.radians(30 * k + 15)))] + [(.575 * math.cos(u), .575 * math.sin(u)) for u in [t[0] + (t[1] - t[0]) * j / 8 for j in range(9)]]
        sagomato([verso_su(raccorda(b + [b[0]], .03)[:-1])], .012, po, .072, .005, x, y)
    ne = pittura("notte", .03)
    sagomato([rett(.050, .340, .02)], .012, ne, .100, .003, x + .010, y + .150, -3)
    sagomato([rett(.036, .520, .014)], .012, ne, .114, .003, x - .027, y + .235, 6)
    tornito([(0, 0), (.046, 0), (.040, .020), (0, .026)], metallo("ottone", .2), x, y, .120, "Z", 30)
    v = liscio(col("verde"), .3, .5, .05)
    scritta("Il Minuto", LOBSTER, .660, .340, .012, 1.54, .370, liscio(col("bosco"), .3, .5, .05), d=.034, smusso=.005)
    z = pannello(verso_su([(-.18, .16), (1.46, .16), (1.46, -.16), (-.10, -.16)]), v, .024, .012, x=0, y=-.070, smusso=.006)
    piatta("ORTOFRUTTA", LILITA, .690, -.070, z, 1.30, .210, pittura("crema", .03))
    sul_muro("da Alfredo", LOBSTER, .680, -.360, 1.20, .200, pittura("bordeaux", .05))
    sul_muro("frutta · verdura", LILITA, .680, -.600, 1.30, .140, pittura("bosco", .05))


@insegna("gallipoli_you_cibo_e_piacele")
def f():
    """Ristorante: l'adesivo dei convegni, quello che si attacca alla giacca: «Ciao, mi chiamo»."""
    strada((3.2, 1.5))
    a = rett(2.84, 1.34, .16)
    z = pannello(a, liscio(col("blu"), .3, .6, .05), .014, .010, smusso=.003, gradi=-2)
    b = spostata(verso_su(raccorda([(-1.36, .17), (1.36, .17), (1.36, -.46), (-1.36, -.46), (-1.36, .17)], .03)[:-1]), 0, 0, -2)
    zb = pannello(b, pittura("bianco", .05), .0015, z, smusso=.0004)
    piatta("CIAO, mi chiamo", ARCHIVO, 0, .420, z, 1.90, .240, pittura("bianco", .03), gradi=-2)
    piatta("Cibo e Piacere", KNEWAVE, 0, -.140, zb, 2.30, .400, pittura("nero", .03), gradi=-2)
    piatta("cucina salentina", ARCHIVO, -.02, -.560, z, 1.30, .130, pittura("giallo", .03), gradi=-2)


@insegna("gallipoli_la_parma")
def f():
    """Bar: la palma, ma della mano: aperta, con le linee della vita e quella del caffè."""
    strada((3.2, 1.05))
    pe = liscio((.80, .50, .32), .5, .3, .03)
    d = [([(.30, .240), (.90, .300), (1.24, .300)], .078), ([(.34, .090), (.98, .110), (1.43, .100)], .080), ([(.34, -.070), (.96, -.085), (1.36, -.105)], .078), ([(.28, -.220), (.80, -.260), (1.14, -.300)], .068), ([(-.34, .200), (-.10, .390), (.20, .440)], .072)]
    an = [verso_su(curva([(-.96, .21), (-.5, .27), (.10, .36), (.46, .32), (.52, 0), (.44, -.31), (.0, -.37), (-.5, -.27), (-.96, -.21)], True, 8))]
    for p, q in d:
        an.append(verso_su(riga(p, 2 * q)))
        an.append(spostata(cerchio(q, 30), *p[-1]))
    a = fusa(*[verso_su(x) for x in an], tondo=.022)
    z = pannello(a, pe, .050, .012, smusso=.018)
    li = pittura((.50, .22, .13), .05)
    for p in ([(.40, .20), (.10, .215), (-.30, .235)], [(.30, -.290), (.0, -.270), (-.30, -.235)]):
        sagomato([riga(curva(p, False, 8), .012)], .0006, li, z, .0001)
    for x, y, g in ((.80, .295, 3), (.94, .110, 0), (.90, -.082, 0), (.76, -.258, -5)):
        for u in (0, .020):
            sagomato([rett(.008, .100, .002)], .0006, li, z, .0001, x + u, y, g)
    st = stoffa("petrolio", .1, .05)
    zs = pannello(rett(.420, .620, .03), st, .060, .012, x=-1.250, smusso=.012)
    sagomato([rett(.080, .640, .02)], .070, pittura("crema", .05), .012, .010, -1.010, 0)
    figura_("coffee-cup", -1.250, .020, zs, .300, pittura("crema", .04))
    piatta("La Palma", PACIFICO, -.180, .020, z, 1.14, .310, pittura("bordeaux", .03))
    sul_muro("caffè · cornetti", OSWALD, -.340, -.430, 1.00, .110, pittura("bordeaux", .05))


@insegna("gallipoli_zuccherino_vita")
def f():
    """Ristorante: la vasca da bagno coi piedi di leone, piena di schiuma: questa è la bella vita."""
    strada((3.2, 1.55))
    bi, oro = liscio(col("bianco"), .06, 1., .03), metallo("oro", .18, .1, .15)
    r = random.Random(5)
    sc = liscio((.84, .90, .93), .15, .9, 0)
    for k in range(46):
        x = r.uniform(-1.04, 1.04)
        q = r.uniform(.07, .150)
        y = .22 + r.uniform(0, .20) * (1 - (x / 1.2) ** 2)
        tornito([(0, 0), (q, .01), (q * .92, q * .40), (q * .5, q * .84), (0, q * .96)], sc, x, y, .012 + .001 * k, "Z", 26)
    for s in (-1, 1):
        sagomato([verso_su(curva([(s * .96, -.42), (s * 1.12, -.50), (s * 1.10, -.62), (s * 1.20, -.69), (s * 1.02, -.70), (s * .92, -.58)], True, 6))], .080, oro, .020, .020)
    a = verso_su(curva([(-1.40, .20), (-1.28, -.16), (-1.06, -.44), (-.7, -.56), (0, -.58), (.7, -.56), (1.06, -.44), (1.28, -.16), (1.40, .20), (.7, .17), (0, .165), (-.7, .17)], True, 8))
    z = pannello(a, liscio(col("rosa"), .08, 1., .03), .090, .014, smusso=.040)
    tubo([(-1.40, .225, .070), (-.7, .190, .070), (0, .180, .070), (.7, .190, .070), (1.40, .225, .070)], .046, bi)
    tubo([(1.24, .22, .060), (1.24, .56, .060), (1.14, .62, .070), (1.02, .58, .080), (1.00, .48, .080)], .028, oro)
    for s in (-1, 1):
        borchia(1.24 + s * .080, .46, .060, .038, oro)
    piatta("Bella Vita", PACIFICO, 0, -.140, z, 1.70, .370, pittura("bordeaux", .03))
    piatta("cucina salentina", PACIFICO, 0, -.440, z, 1.00, .125, pittura("petrolio", .03))


@insegna("gallipoli_primavela")
def f():
    """Prodotti tipici: l'innaffiatoio di lamiera verde, e dove cade l'acqua nascono i fiori."""
    strada((3.2, 1.6))
    la, ot = liscio(col("verde"), .25, .7, .10), metallo("ottone", .2, .2, .3)
    tubo([(-1.30, -.40, .060), (-1.47, -.05, .060), (-1.34, .42, .060), (-.90, .62, .060), (-.40, .50, .060)], .034, la)
    sagomato([verso_su([(.28, -.44), (.28, -.16), (1.00, .44), (1.08, .36)])], .080, la, .020, .024)
    sagomato([verso_su([(.94, .48), (1.16, .30), (1.26, .44), (1.10, .60)])], .100, ot, .014, .020)
    a = verso_su(raccorda([(-1.36, -.58), (.44, -.58), (.36, .36), (-1.28, .36), (-1.36, -.58)], .06)[:-1])
    z = pannello(a, la, .110, .012, smusso=.030)
    for y in (.300, -.520):
        sagomato([rett(1.64 + .12 * (y < 0), .034, .012)], .012, la, z - .004, .005, -.46, y)
    piatta("PRIMAVERA", SANSITA, -.460, -.010, z, 1.54, .290, pittura("crema", .03))
    piatta("prodotti tipici", SANSITA, -.460, -.300, z, 1.20, .150, pittura("giallo", .03))
    ac = liscio((.34, .62, .78), .04, 1., 0)
    for k in range(5):
        for j in range(3):
            x = 1.16 + .050 * k + .020 * j
            sagomato([goccia(x + .03 * j, .34 - .15 * j - .03 * (k % 2) + .02 * k, .075, .030, 80)], .016, ac, .030, .006) if x < 1.42 else None
    for x, y, c, h in ((.66, -.36, "fucsia", .30), (.94, -.26, "giallo", .40), (1.20, -.34, "rosso", .32), (1.38, -.44, "lilla", .22)):
        tubo([(x, -.70, .030), (x + .02, y, .034)], .012, liscio(col("bosco"), .4, .4, .05))
        sagomato([goccia(x + .060, -.58, .180, .070, 50)], .012, liscio(col("bosco"), .4, .4, .05), .036, .004)
        for k in range(6):
            t = math.radians(60 * k)
            sagomato([goccia(x + .02 + .062 * math.cos(t), y + .062 * math.sin(t), .124, .086, 60 * k + 180)], .018, pittura(c, .05), .040 + .0006 * k, .005)
        sagomato([cerchio(.032, 20)], .024, pittura("arancio", .05), .046, .008, x + .02, y)


@insegna("gallipoli_scafud_oceano")
def f():
    """Ristorante: la pinna da sub, lunga tre metri, con le nervature e il cinturino."""
    strada((3.2, 1.35))
    go, ne = plastica("blu", .25, .7, .06), liscio((.035, .035, .040), .45, .4, .06)
    a = verso_su(curva([(-.66, .22), (-.1, .30), (.7, .42), (1.40, .52), (1.45, .20), (1.36, 0), (1.45, -.20), (1.40, -.52), (.7, -.42), (-.1, -.30), (-.66, -.22)], True, 8))
    z = pannello(a, go, .040, .012, smusso=.012)
    for s in (-1, 1):
        sagomato([riga([(-.70, s * .215), (-.1, s * .295), (.7, s * .415), (1.40, s * .510)], .070)], .070, ne, .010, .018)
    b = verso_su(curva([(-1.30, .26), (-.95, .33), (-.60, .27), (-.46, 0), (-.60, -.27), (-.95, -.33), (-1.30, -.26), (-1.18, 0)], True, 8))
    zb = pannello(b, ne, .100, .012, smusso=.034)
    sagomato([ovale(.150, .110, 40)], .004, liscio((.010, .010, .012), .9, 0, 0), zb - .001, .001, -.900, 0)
    tubo([(-1.22, .24, .070), (-1.42, .14, .080), (-1.46, 0, .080), (-1.42, -.14, .080), (-1.22, -.24, .070)], .028, ne)
    sagomato([rett(.080, .110, .01)], .060, plastica("giallo", .3, .6, .05), .050, .012, -1.335, .195, 32)
    piatta("SCAFUD", RACING, .480, .090, z, 1.50, .310, pittura("bianco", .03))
    piatta("OCEANO", RACING, .480, -.190, z, 1.06, .160, pittura("giallo", .03), spazio=.05)
    sul_muro("cucina salentina", RACING, -.760, -.520, 1.30, .150, pittura("blu", .05))


@insegna("gallipoli_rupino")
def f():
    """Ristorante: il rubino, tagliato a mano, con tutte le facce e il nome sulla tavola."""
    strada((3.2, 1.45))
    def ot(w, h, q):
        return [(-w + q, h), (-w, h - q), (-w, -h + q), (-w + q, -h), (w - q, -h), (w, -h + q), (w, h - q), (w - q, h)]
    fu, de = ot(1.44, .660, .300), ot(1.02, .400, .180)
    cc = ((.60, .012, .050), (.34, .005, .024), (.48, .008, .036), (.24, .004, .016), (.30, .004, .020), (.20, .003, .014), (.52, .010, .040), (.72, .030, .080))
    sagomato([verso_su(fu)], .030, liscio((.22, .004, .016), .05, 1., 0), .010, .004)
    for k in range(8):
        a, b, c, d = fu[k], fu[(k + 1) % 8], de[(k + 1) % 8], de[k]
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        for j, t in enumerate(([a, m, d], [m, b, c], [m, c, d])):
            g = [(sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3)]
            t = [(p[0] * .992 + g[0][0] * .008, p[1] * .992 + g[0][1] * .008) for p in t]
            kk = (1.10, .78, .95)[j]
            sagomato([verso_su(t)], .020, liscio(tuple(v * kk for v in cc[k]), .04, 1., 0), .034 + .002 * j, .003)
    z = pannello(verso_su(de), liscio((.38, .006, .028), .04, 1., 0), .016, .046, smusso=.006)
    piatta("RUBINO", LIMELIGHT, 0, .070, z, 1.66, .330, pittura("crema", .02), spazio=.04)
    piatta("cucina salentina", JOSEFINO, 0, -.220, z, 1.30, .125, pittura("rosa", .02), peso=700)
    for x, y, q in ((-1.14, .46, .120), (1.22, -.34, .080)):
        sagomato([rett(.016, 2 * q, .002)], .001, pittura("bianco", 0), .070, .0002, x, y)
        sagomato([rett(2 * q, .016, .002)], .001, pittura("bianco", 0), .0714, .0002, x, y)


@insegna("gallipoli_il_principe_della_pizza")
def f():
    """Pizzeria: la corona del principe: la fascia è di cornicione e le punte sono cinque fette."""
    strada((3.2, 1.6))
    cr, mo, po = granuloso((.82, .54, .20), (.62, .34, .09), 16, .010, .55), liscio((.92, .86, .70), .2, .7, .02), liscio((.66, .06, .02), .2, .8, .03)
    oro = metallo("oro", .18, .1, .15)
    r = random.Random(7)
    for k in range(5):
        x, h = -1.140 + .570 * k, (.74, .84, .92, .84, .74)[k]
        g = (9, 4, 0, -4, -9)[k]
        b = verso_su([(-.275, 0), (.275, 0), (0, h)])
        t = lambda a: spostata(a, x, -.14, g)
        sagomato([t(verso_su(raccorda(b + [b[0]], .03)[:-1]))], .050, po, .012 + .002 * (k % 2), .012)
        sagomato([t(verso_su(curva([(-.190, .08), (.190, .08), (.130, .26), (.070, h * .48), (.020, h * .74), (-.040, h * .52), (-.130, .28)], True, 6)))], .016, mo, .058, .007)
        for px, py in ((-.08, .17), (.07, .28), (0, h * .55)):
            a = spostata(cerchio(.050, 28), px, py)
            sagomato([t(a)], .010, liscio((.44, .035, .02), .3, .6, .03), .073, .003)
        q = (x - h * math.sin(math.radians(g)), -.14 + h * math.cos(math.radians(g)))
        tornito([(0, 0), (.050, .004), (.066, .05), (.050, .096), (0, .104)], oro, q[0], min(q[1], .700), .020, "Z", 30)
    a = verso_su(curva([(-1.44, -.04), (-.7, -.11), (0, -.13), (.7, -.11), (1.44, -.04), (1.40, -.56), (.7, -.66), (0, -.69), (-.7, -.66), (-1.40, -.56)], True, 8))
    z = pannello(a, cr, .100, .012, smusso=.040)
    zt = pannello(verso_su(curva([(-1.26, -.13), (-.6, -.18), (0, -.19), (.6, -.18), (1.26, -.13), (1.24, -.49), (.6, -.58), (0, -.61), (-.6, -.58), (-1.24, -.49)], True, 8)), liscio(col("bordeaux"), .3, .6, .05), .010, z, smusso=.003)
    piatta("Il Principe della Pizza", LOBSTER, 0, -.330, zt, 2.20, .250, pittura("giallo", .03))
    piatta("cucina salentina", LOBSTER, 0, -.515, zt, .96, .110, pittura("crema", .03))


@insegna("gallipoli_il_porpo")
def f():
    """Ristorante: un tentacolo solo, lungo tre metri, che si arriccia attorno al nome."""
    strada((3.2, 1.5))
    vi, ve = liscio((.40, .045, .09), .12, .9, .05), liscio((.80, .46, .42), .2, .8, .03)
    p = [(-1.45, -.30), (-1.0, -.46), (-.4, -.52), (.3, -.50), (.9, -.40), (1.24, -.14), (1.30, .22), (1.10, .48), (.80, .50), (.66, .32), (.78, .18), (.92, .24)]
    c = curva(p, False, 10)
    n = len(c)
    su, giu = [], []
    for k, (x, y) in enumerate(c):
        a, b = c[max(0, k - 1)], c[min(n - 1, k + 1)]
        q = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / q, (b[0] - a[0]) / q
        w = .185 * (1 - k / (n - 1)) ** .75 + .020
        su.append((x + nx * w, y + ny * w))
        giu.append((x - nx * w, y - ny * w))
    sagomato([verso_su(su + giu[::-1])], .090, vi, .012, .030)
    s0 = 4
    while s0 < n - 4:
        x, y = c[s0]
        w = .185 * (1 - s0 / (n - 1)) ** .75 + .020
        a, b = c[s0 - 1], c[s0 + 1]
        q = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / q, (b[0] - a[0]) / q
        m = w * .42
        tornito([(m * .45, .0), (m * .62, .018), (m * .95, .024), (m, .006), (m, 0)], ve, x + nx * w * .38, y + ny * w * .38, .098, "Z", 24)
        s0 += max(2, int(w * 26))
    scritta("Il Polpo", LOBSTER, -.440, .180, .012, 1.80, .480, liscio(col("petrolio"), .25, .6, .05), d=.040, smusso=.006)
    sul_muro("cucina salentina", LOBSTER, -.300, -.180, 1.10, .130, pittura("bordeaux", .05))


costruisci_tutte()
