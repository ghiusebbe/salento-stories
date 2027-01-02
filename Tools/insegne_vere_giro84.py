"""Le insegne di Tricase rifatte, settima parte (ottantaquattresimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("tricase_tligel")
def f():
    """Pescheria: la cassetta di polistirolo col ghiaccio, e le code che escono. Dentro si sta freschi, ma stretti."""
    strada((3.2, 1.5))
    ac = [liscio(tinta(c), .15, .9, .03) for c in ("#5f8fa8", "#86aebd", "#47788f", "#c9755a")]
    for k, (x, g, l, c) in enumerate(((-1.10, 104, .50, 0), (-.66, 84, .56, 1), (-.20, 98, .46, 3), (.24, 78, .58, 2), (.70, 94, .48, 0), (1.14, 72, .52, 1))):
        t = math.radians(g)
        q = lambda a, b: (x + a * math.cos(t) - b * math.sin(t), .06 + a * math.sin(t) + b * math.cos(t))
        sagomato([verso_su(curva([q(0, .15), (q(l * .5, .10)), q(l * .82, .035), q(l * 1.16, .20), q(l * 1.04, 0), q(l * 1.16, -.20), q(l * .82, -.035), q(l * .5, -.10), q(0, -.15)], True, 7))], .070, ac[c], .016 + .004 * (k % 2), .026)
    gh = [liscio(tinta(c), .03, 1., 0) for c in ("#dff2f8", "#c3e4ef", "#f2fbfd")]
    r = random.Random(9)
    for k in range(44):
        x = -1.28 + 2.56 * ((k * .618) % 1)
        sagomato([[(a + x, b + .150 + r.uniform(-.03, .09)) for a, b in poligono(r.choice((4, 5)), r.uniform(.055, .095), r.uniform(0, 90))]], .060, gh[k % 3], .070 + .002 * (k % 9), .016)
    z = pannello(verso_su(raccorda([(-1.44, .140), (1.44, .140), (1.34, -.68), (-1.34, -.68), (-1.44, .140)], .06)[:-1]), granuloso((.97, .97, .96), (.86, .87, .88), 60, .006, .9), .150, .012, smusso=.030)
    for s in (-1, 1):
        sagomato([rett(.220, .080, .04)], .003, liscio((.55, .56, .58), .9, 0, 0), z - .002, .0008, s * 1.180, -.100)
    piatta("TLIGEL", STAAT, 0, -.170, z + .002, 1.70, .360, pittura("blu", .04))
    piatta("pesce fresco", JOSEFINO, 0, -.500, z + .002, 1.30, .165, pittura("carminio", .04), peso=700)


@insegna("tricase_casdel_di_salve")
def f():
    """Enoteca: il castello coi merli, fatto tutto di tappi. L'assedio dura dalle sette alle nove di sera."""
    strada((3.2, 1.6))
    r = random.Random(41)
    su = [granuloso(c, d, 70, .004, .85) for c, d in (((.82, .62, .40), (.62, .42, .22)), ((.76, .55, .34), (.55, .36, .18)), ((.88, .70, .48), (.68, .48, .28)))]
    vi = pittura("bordeaux", .1)
    l, h = .2420, .1180
    def muro(x0, n, y0, righe, d):
        for j in range(righe):
            for k in range(n):
                if j == righe - 1 and k % 2:
                    continue
                x, y = x0 + l * (k + .5), y0 + h * (j + .5)
                sagomato([rett(l - .010, h - .008, .022)], d, su[r.randrange(3)], .012, .034, x, y)
                sagomato([rett(.014, h - .040, .004)], .001, vi, .012 + d - .0006, .0002, x + (.085 if (j + k) % 2 else -.085), y)
    muro(-1.452, 3, -.740, 12, .110)
    muro(.726, 3, -.740, 12, .110)
    muro(-.726, 6, -.740, 9, .080)
    z = pannello(rett(2.50, .560, .03), liscio(col("bordeaux"), .3, .6, .04), .030, .124, y=-.060, orlo=metallo("oro", .18), largo=.014, smusso=.006)
    piatta("Castello di Salve", YESTER, 0, .050, z, 2.20, .320, pittura("crema", .03))
    piatta("vini del Salento", JOSEFINO, 0, -.220, z, 1.40, .130, pittura("giallo", .03), peso=700)
    sagomato([arcata(.360, .380, .170)], .030, liscio((.06, .035, .03), .8, .1, 0), .080, .004, 0, -.560)


@insegna("tricase_pisanerri")
def f():
    """Caffè: le tazzine impilate che pendono. Sono così da anni, e i turisti si fanno la foto mentre le reggono."""
    strada((3.2, 1.6))
    bi = liscio(col("bianco"), .06, .95, .02)
    t = math.radians(-9)
    C = ("carminio", "petrolio", "giallo", "verde")
    for k in range(4):
        o = lambda a, b: (-1.02 + a * math.cos(t) - (b) * math.sin(t), -.66 + a * math.sin(t) + b * math.cos(t))
        y = .345 * k
        z0 = .016 + .010 * k
        sagomato([verso_su([o(-.34, y), o(.34, y), o(.28, y - .045), o(-.28, y - .045)])], .100, bi, z0, .016)
        sagomato([verso_su(curva([o(-.270, y + .290), o(-.250, y + .130), o(-.150, y + .020), o(.150, y + .020), o(.250, y + .130), o(.270, y + .290)], False, 6))], .120, bi, z0 + .002, .044)
        sagomato([verso_su([o(-.262, y + .215), o(.262, y + .215), o(.256, y + .165), o(-.256, y + .165)])], .004, liscio(col(C[k]), .1, .9, .02), z0 + .119, .001)
        s = 1 if k % 2 else -1
        tubo([(*o(s * .25, y + .230), z0 + .06), (*o(s * .37, y + .210), z0 + .07), (*o(s * .35, y + .100), z0 + .07), (*o(s * .20, y + .075), z0 + .06)], .024, bi)
    scritta("Pisanerri", LOBSTER, .500, .240, .012, 1.80, .480, liscio(col("petrolio"), .2, .7, .04), d=.040, smusso=.007)
    sul_muro("caffè · cornetti", JOSEFINO, .500, -.200, 1.50, .170, pittura("bordeaux", .05), peso=700)
    sul_muro("pasticciotti", JOSEFINO, .500, -.480, 1.14, .170, pittura("bordeaux", .05), peso=700)


@insegna("tricase_bellezza_time")
def f():
    """Estetica: il contaminuti della cucina. Maschera al cetriolo: venti minuti. Lasagne: pure."""
    strada((3.2, 1.6))
    ro = liscio(tinta("#e77a92"), .08, .95, .02)
    sagomato([cerchio(.720, 100)], .110, ro, .012, .050, -.740, 0)
    zf = pannello([(x - .740, y) for x, y in cerchio(.590, 90)], liscio(col("crema"), .3, .6, .03), .008, .120, smusso=.002)
    for k in range(60):
        g = math.radians(90 - 6 * k)
        l = .075 if k % 5 == 0 else .036
        sagomato([rett(l, .010, .001)], .001, pittura("notte", .03), zf, .0002, -.740 + (.560 - l / 2) * math.cos(g), (.560 - l / 2) * math.sin(g), 90 - 6 * k)
    for k in range(6):
        g = math.radians(90 - 60 * k)
        piatta(str(k * 10), JOSEFINO, -.740 + .415 * math.cos(g), .415 * math.sin(g), zf, None, .105, pittura("carminio", .03), peso=700)
    sagomato([spostata(rett(.560, .150, .07), -.740, 0, 58)], .090, ro, zf, .044)
    sagomato([cerchio(.170, 50)], .060, ro, zf, .026, -.740, 0)
    sagomato([spostata(rett(.130, .024, .008), -.740 + .200 * math.cos(math.radians(58)), .200 * math.sin(math.radians(58)), 58)], .003, pittura("crema", .02), zf + .089, .001)
    scritta("Bellezza", LECKERLI, .760, .330, .012, 1.34, .390, liscio(col("bordeaux"), .2, .7, .04), d=.038, smusso=.006)
    scritta("TIME", LIMELIGHT, .760, -.080, .012, .96, .290, liscio(tinta("#c93c62"), .2, .7, .04), d=.038, grasso=.008, smusso=.005)
    sul_muro("benessere", JOSEFINO, .760, -.450, 1.10, .170, pittura("bordeaux", .05), peso=700)


@insegna("tricase_rivendita_n_3")
def f():
    """Tabacchi: il rotolo dei numerini: si prende e si aspetta. Oggi, come ieri, stiamo servendo il tre."""
    strada((3.2, 1.5))
    ro = liscio(col("carminio"), .1, .95, .04)
    z = pannello(verso_su(raccorda([(-1.44, -.68), (-1.44, .30), (-1.10, .68), (-.56, .68), (-.22, .30), (-.22, -.10), (-.50, -.68), (-1.44, -.68)], .12)[:-1]), ro, .130, .012, smusso=.045)
    sagomato([cerchio(.300, 70)], .010, liscio(tinta("#f0e6cc"), .8, .1, .04), z - .002, .002, -.830, .200)
    for q in (.260, .215, .170):
        sagomato([cerchio(q, 70), cerchio(q - .006, 70)[::-1]], .001, liscio(tinta("#b8a888"), .8, .1, 0), z + .008, .0002, -.830, .200)
    sagomato([cerchio(.085, 40)], .004, liscio((.09, .07, .06), .7, .2, 0), z + .008, .001, -.830, .200)
    piatta("PRENDI", JOSEFINO, -.870, -.290, z + .002, .74, .120, pittura("crema", .03), peso=700)
    piatta("il numero", JOSEFINO, -.870, -.460, z + .002, .74, .110, pittura("crema", .03), peso=700)
    def bigl(x0, x1, y, h):
        n = 11
        p = [(x0, y + h / 2)] + [(x0 + (.022 if k % 2 else 0), y + h / 2 - h * k / n) for k in range(1, n)] + [(x0, y - h / 2)] + [(x1, y - h / 2)] + [(x1 + (.022 if k % 2 else 0), y - h / 2 + h * k / n) for k in range(1, n)] + [(x1, y + h / 2)]
        return verso_su(p)
    ca = liscio(tinta("#f7efdb"), .8, .1, .04)
    z1 = pannello(bigl(-.200, .980, .100, .880), ca, .012, .060, smusso=.002)
    z2 = pannello(bigl(1.000, 1.440, .060, .880), ca, .012, .046, smusso=.002)
    piatta("RIVENDITA", OSWALD, .400, .370, z1, .96, .170, pittura("bosco", .03), peso=700)
    piatta("N. 3", ALFA, .400, -.010, z1, .90, .400, pittura("carminio", .03))
    piatta("N. 4", ALFA, 1.220, .020, z2, .34, .200, pittura("salmone", .1))
    sul_muro("sali e tabacchi", JOSEFINO, .600, -.580, 1.50, .170, pittura("bordeaux", .05), peso=700)


@insegna("tricase_chiosdro_degli_scolopi")
def f():
    """Ristorante: il chiostro, con gli archi, le colonnine e il pozzo in mezzo. I frati non ci sono più, la cucina sì."""
    strada((3.2, 1.6))
    pi, om = vero("sandstone_cracks", .9, tinge=(.92, .80, .58), forza=.5, luce=1.4), liscio(tinta("#4a3a33"), .9, 0, .05)
    sagomato([rett(2.90, .980, .01)], .010, om, .010, .002, 0, -.250)
    ve = [liscio(tinta(c), .5, .4, .03) for c in ("#3f7a3c", "#5f9a4c")]
    for k in range(5):
        x = -1.160 + .580 * k
        if k == 2:
            sagomato([rett(.300, .230, .02)], .030, pi, .020, .010, x, -.540)
            sagomato([rett(.360, .050, .01)], .036, pi, .020, .010, x, -.410)
            tubo([(x - .13, -.40, .040), (x - .13, -.16, .040), (x, -.10, .040), (x + .13, -.16, .040), (x + .13, -.40, .040)], .010, liscio((.05, .05, .05), .5, .4, .05), morbido=False)
        else:
            for j, (g, l) in enumerate(((60, .26), (90, .34), (120, .26), (40, .20), (140, .20))):
                sagomato([goccia(x, -.62, l, .090, g)], .012, ve[j % 2], .020 + .002 * j, .004)
    w = .580
    p = [(-1.46, .740), (-1.46, .000)]
    for k in range(5):
        x = -1.160 + w * k
        p += [(x - .225, .000)] + [(x + .225 * math.cos(math.radians(180 - 12 * j)), .225 * math.sin(math.radians(12 * j))) for j in range(1, 15)] + [(x + .225, .000)]
    p += [(1.46, .000), (1.46, .740)]
    z = pannello(verso_su(p), pi, .090, .020, smusso=.012)
    for k in range(6):
        x = -1.450 + w * k
        x = max(-1.405, min(1.405, x))
        sagomato([rett(.088, .540, .02)], .080, pi, .020, .030, x, -.310)
        sagomato([rett(.120, .060, .01)], .092, pi, .020, .012, x, -.030)
        sagomato([rett(.120, .060, .01)], .092, pi, .020, .012, x, -.600)
    pannello(rett(2.94, .130, .01), pi, .110, .012, y=-.690, smusso=.012)
    sagomato([rett(2.94, .070, .01)], .120, pi, .014, .014, 0, .740)
    piatta("Chiostro degli Scolopi", CINZEL, 0, .510, z + .001, 2.60, .215, pittura("bordeaux", .03), peso=900)
    piatta("cucina salentina", JOSEFINO, 0, .305, z + .001, 1.20, .105, pittura("bordeaux", .03), peso=700)


@insegna("tricase_profumo_di_vanigria")
def f():
    """Pasticceria: il fiore della vaniglia coi baccelli. Il profumo arriva in piazza, il pasticciotto no: finisce prima."""
    strada((3.2, 1.1))
    ba = [liscio(tinta(c), .3, .6, .04) for c in ("#3a2013", "#54301c")]
    for k, (y, d) in enumerate(((-.455, .05), (-.395, -.03))):
        tubo([(-1.30 + .14 * k, y - .02, .040), (-.50, y + d * .4, .046), (.40, y - d * .3, .046), (1.10, y + .02, .040), (1.44 - .08 * k, y + .08 + .05 * k, .036)], .026, ba[k])
    pe = liscio(tinta("#f6e9b8"), .4, .5, .02)
    cx, cy = -1.040, .090
    for j, (g, l, w) in enumerate(((90, .44, .17), (18, .44, .17), (162, .42, .17), (-54, .42, .17), (234, .42, .17))):
        sagomato([goccia(cx, cy, l, w, g)], .022, pe, .060 + .003 * j, .009)
    ce = liscio(tinta("#e8b93a"), .3, .6, .02)
    sagomato([verso_su(curva([(cx - .05, cy + .08), (cx + .05, cy + .08), (cx + .13, cy - .10), (cx + .10, cy - .20), (cx, cy - .15), (cx - .10, cy - .20), (cx - .13, cy - .10)], True, 6))], .060, ce, .078, .024)
    sagomato([ovale(.040, .070, 20)], .070, liscio(tinta("#8a4a1c"), .5, .4, 0), .080, .016, cx, cy - .030)
    scritta("Profumo", PLAYBALL, .380, .340, .012, 1.50, .290, liscio(col("marrone"), .2, .7, .04), d=.034, grasso=.010, smusso=.005)
    scritta("di Vaniglia", PLAYBALL, .380, .010, .012, 1.76, .310, liscio(col("marrone"), .2, .7, .04), d=.034, grasso=.010, smusso=.005)
    sul_muro("pasticciotti · dolci salentini", JOSEFINO, .380, -.245, 1.96, .120, pittura("bordeaux", .05), peso=700)


@insegna("tricase_galrone")
def f():
    """Ristorante: i galloni del sergente maggiore, cuciti sulla manica. In cucina si dice sì chef, e pure sì signore."""
    strada((3.2, 1.5))
    z = pannello(verso_su(raccorda([(-1.46, .66), (1.46, .66), (1.46, -.30), (0, -.70), (-1.46, -.30), (-1.46, .66)], .08)[:-1]), stoffa("bosco", .09, .05), .040, .012, smusso=.012)
    gi = stoffa("giallo", .04, .03)
    for k in range(2):
        y = -.330 - .145 * k
        a = [(-1.36 + .10 * k, y + .31), (0, y - .065), (1.36 - .10 * k, y + .31), (1.36 - .10 * k, y + .215), (0, y - .160), (-1.36 + .10 * k, y + .215)]
        pannello(verso_su(a), gi, .016, z, smusso=.006)
    cuciti([(-1.40, .60), (1.40, .60), (1.40, .602), (-1.40, .602)], corda_((.90, .75, .35)), z, .060, .005)
    piatta("Galrone", RYE, 0, .290, z + .001, 2.20, .380, pittura("crema", .04))
    piatta("cucina salentina", JOSEFINO, 0, -.070, z + .001, 1.50, .155, pittura("giallo", .04), peso=700)


@insegna("tricase_crepelia_movida")
def f():
    """Rosticceria: la crespella piegata a ventaglio, con la cioccolata che scappa. Dopo mezzanotte vale come cena."""
    strada((3.2, 1.6))
    cr = granuloso((.93, .76, .46), (.74, .48, .20), 9, .006, .7)
    for k in range(3):
        d = .050 * (2 - k)
        a = [(-1.40 + d, .60 - d * .2)] + [(-1.40 + d + 2.80 * j / 24 - 2 * d * j / 24, .60 - d * .2 + .100 * math.sin(math.pi * j / 24) + .012 * math.sin(j * 2.3 + k)) for j in range(1, 24)] + [(1.40 - d, .60 - d * .2), (.10 + .12 * (k - 1), -.72 + .04 * abs(k - 1)), (-.10 + .12 * (k - 1), -.72 + .04 * abs(k - 1))]
        z = pannello(verso_su(a), cr, .030, .012 + .024 * k, smusso=.012)
    ch = liscio(tinta("#4a2211"), .05, 1., 0)
    r = random.Random(2)
    b = [(-1.30, .70), (1.30, .70)]
    b += [(1.30 - 2.60 * j / 26, (.52 if j % 2 == 0 else .44 - .14 * r.random())) for j in range(27)]
    sagomato([verso_su(curva(b, True, 4))], .030, ch, z - .004, .014)
    piatta("Creperia", LOBSTER, 0, .210, z + .002, 1.40, .290, pittura("bordeaux", .03))
    piatta("MOVIDA", TITAN, 0, -.085, z + .002, 1.00, .210, pittura("carminio", .03))
    piatta("pizze · rustici", JOSEFINO, 0, -.295, z + .002, .74, .095, pittura("bosco", .03), peso=700)
    sul_muro("panzerotti", JOSEFINO, .980, -.560, .84, .140, pittura("bordeaux", .05), peso=700)


@insegna("tricase_verde_world_bar")
def f():
    """Caffè: il mondo ridotto a un cavolo. È verde, è tondo e a foglie: la Terra, vista da chi ha fame."""
    strada((3.2, 1.6))
    V = [liscio(tinta(c), .4, .5, .03) for c in ("#2f6b35", "#3f8442", "#57a052", "#7cbb68", "#a8d48a")]
    cx = -.780
    for i, (q, n) in enumerate(((.70, 9), (.56, 8), (.42, 6), (.28, 5))):
        for j in range(n):
            t = 2 * math.pi * j / n + i * .5
            a = curva([(0, -q * .46), (q * .34, -q * .42), (q * .52, 0), (q * .34, q * .44), (0, q * .52), (-q * .34, q * .44), (-q * .52, 0), (-q * .34, -q * .42)], True, 5)
            x, y = cx + q * .50 * math.cos(t), q * .50 * math.sin(t)
            g = math.degrees(t) - 90
            z0 = .012 + .026 * i + .0020 * j
            sagomato([spostata(verso_su(a), x, y, g)], .026, V[i], z0, .011)
            tubo([(x - q * .30 * math.cos(t), y - q * .30 * math.sin(t), z0 + .027), (x + q * .42 * math.cos(t), y + q * .42 * math.sin(t), z0 + .026)], .007, V[min(4, i + 2)], morbido=False)
    sagomato([cerchio(.150, 50)], .130, V[4], .020, .060, cx, 0)
    scritta("Mondo", LILITA, .720, .380, .012, 1.30, .330, liscio(col("verde"), .2, .7, .04), d=.038, smusso=.006)
    scritta("Verde", LILITA, .720, .020, .012, 1.20, .330, liscio(col("bosco"), .2, .7, .04), d=.038, smusso=.006)
    sul_muro("BAR", LILITA, .720, -.310, .46, .190, pittura("carminio", .05))
    sul_muro("caffè · cornetti", JOSEFINO, .720, -.580, 1.30, .150, pittura("bordeaux", .05), peso=700)


@insegna("tricase_bordone")
def f():
    """Gioielleria: il bordone del pellegrino, tutto d'oro, con la zucca e la conchiglia. Santiago è da quella parte."""
    strada((3.2, 1.3))
    oro = metallo("oro", .1, .05, .08)
    tubo([(-1.44, .400, .070), (1.30, .400, .070)], .034, oro, morbido=False)
    tornito([(0, 0), (.030, 0), (.060, .02), (.030, .05), (0, .06)], oro, -.02, .400, .100, "Z", 24)
    for x, a, b in ((-1.42, .070, .050), (1.24, .060, .060), (1.38, .090, .084), (.94, .028, .060), (-.94, .028, .060)):
        sagomato([ovale(a, b, 40)], .110, oro, .016, .030, x, .400)
    ro = liscio(col("carminio"), .1, .9, 0)
    borchia(1.38, .400, .120, .046, ro)
    co = corda_((.75, .16, .18))
    tubo([(-1.10, .400, .110), (-1.16, .300, .090), (-1.13, .200, .080)], .012, co)
    sagomato([verso_su(curva([(-1.13, .22), (-1.03, .14), (-1.06, .04), (-.90, -.14), (-.96, -.36), (-1.13, -.42), (-1.30, -.36), (-1.36, -.14), (-1.20, .04), (-1.23, .14)], True, 7))], .100, oro, .012, .046)
    tubo([(1.06, .400, .110), (1.14, .300, .090), (1.13, .190, .080)], .012, co)
    for k in range(7):
        g = 210 + 20 * k
        t = math.radians(g)
        sagomato([verso_su([(1.13, .190), (1.13 + .50 * math.cos(t - .17), .190 + .50 * math.sin(t - .17)), (1.13 + .53 * math.cos(t), .190 + .53 * math.sin(t)), (1.13 + .50 * math.cos(t + .17), .190 + .50 * math.sin(t + .17))])], .040, oro, .014 + .0012 * (k % 2), .014)
    scritta("Bordone", YESEVA, -.110, .020, .012, 1.50, .330, liscio(col("blu"), .2, .7, .04), d=.038, smusso=.006)
    sul_muro("oro · argento", JOSEFINO, -.110, -.350, 1.30, .165, pittura("bordeaux", .05), peso=700)


@insegna("tricase_frudda_doc")
def f():
    """Frutta e verdura: la mela col bollino. Il bollino va tolto prima di mangiare: lo scriviamo perché è già successo."""
    strada((3.2, 1.6))
    ro = liscio(tinta("#c72f2c"), .07, .98, .02)
    a = verso_su(curva([(0, .46), (.40, .62), (1.00, .56), (1.38, .20), (1.34, -.24), (.96, -.60), (.40, -.74), (0, -.66), (-.40, -.74), (-.96, -.60), (-1.34, -.24), (-1.38, .20), (-1.00, .56), (-.40, .62)], True, 9))
    z = pannello(a, ro, .160, .012, smusso=.075)
    tubo([(.0, .46, .120), (.02, .62, .130), (.10, .76, .120)], .026, liscio(tinta("#5a3318"), .6, .3, .05))
    sagomato([goccia(.08, .62, .52, .20, 12)], .020, liscio(col("verde"), .3, .6, .03), .172, .007)
    zt = pannello(ovale(.980, .420, 90), liscio(col("bianco"), .3, .7, .02), .004, z - .001, y=-.080, smusso=.001)
    sagomato([[(x, y - .080) for x, y in ovale(.940, .385, 90)], [(x, y - .080) for x, y in ovale(.905, .355, 90)][::-1]], .001, pittura("blu", .02), zt, .0002)
    piatta("FRUTTA", LILITA, -.200, .030, zt, .98, .240, pittura("blu", .02))
    piatta("DOC", LILITA, .560, .030, zt, .42, .240, pittura("carminio", .02))
    piatta("frutta · verdura", JOSEFINO, 0, -.240, zt, 1.10, .120, pittura("bosco", .02), peso=700)


@insegna("tricase_lalem")
def f():
    """Lavanderia: la camicia stirata e piegata, pronta per il cassetto. Il colletto torna come nuovo, chi la porta no."""
    strada((3.2, 1.1))
    az, sc = stoffa("celeste", .07, .02), stoffa("azzurro", .07, .02)
    z = pannello(rett(2.90, 1.00, .07), az, .080, .012, smusso=.034)
    sagomato([rett(.200, .960, .02)], .006, az, z - .001, .002, -.900, 0)
    for y in (.02, -.20, -.40):
        zb = z + .005
        sagomato([cerchio(.030, 24)], .010, liscio(col("bianco"), .05, 1., 0), zb, .004, -.900, y)
    sagomato([verso_su(raccorda([(-.90, .20), (-1.34, .46), (-1.30, .14), (-1.04, -.02), (-.90, .20)], .03)[:-1])], .034, sc, z, .012)
    sagomato([verso_su(raccorda([(-.90, .20), (-.46, .46), (-.50, .14), (-.76, -.02), (-.90, .20)], .03)[:-1])], .034, sc, z + .001, .012)
    sagomato([verso_su([(-1.30, .47), (-.50, .47), (-.58, .34), (-1.22, .34)])], .020, liscio(tinta("#33496e"), .8, .1, 0), z, .004)
    zt = pannello(rett(1.64, .700, .03), liscio(col("crema"), .7, .2, .03), .008, z, x=.540, smusso=.002)
    piatta("Lalem", PACIFICO, .540, .080, zt, 1.24, .400, pittura("blu", .03))
    piatta("lavanderia · stireria", JOSEFINO, .540, -.230, zt, 1.44, .125, pittura("carminio", .03), peso=700)


@insegna("tricase_made_in_nord")
def f():
    """Ristorante: il palo coi cartelli che non vanno d'accordo. Il nord c'è, la cucina però è sempre giù."""
    strada((3.2, 1.6))
    gr = metallo("alluminio", .25, .2, .2)
    sagomato([rett(.100, 1.50, .04)], .070, gr, .012, .024, 0, 0)
    bi = liscio(col("bianco"), .3, .6, .04)
    def cartello(y, h, verso, x0, x1, c, t, fo, al, tc, g=0, w=None):
        s = 1 if verso > 0 else -1
        p = [(x0, h / 2), (x1 - .20, h / 2), (x1, 0), (x1 - .20, -h / 2), (x0, -h / 2)] if s > 0 else [(x0 + .20, h / 2), (x1, h / 2), (x1, -h / 2), (x0 + .20, -h / 2), (x0, 0)]
        t_ = math.radians(g)
        a = verso_su([(x * math.cos(t_) - b * math.sin(t_), y + x * math.sin(t_) + b * math.cos(t_)) for x, b in p])
        z = pannello(a, liscio(col(c), .3, .6, .05), .034, .084, smusso=.005)
        sagomato([largo_(a, -.022), largo_(a, -.034)[::-1]], .001, bi, z, .0002)
        xm = (x0 + x1) / 2 - s * .07
        piatta(t, fo, xm * math.cos(t_), y + xm * math.sin(t_), z + .001, w or (x1 - x0 - .42), al, pittura(tc, .03), gradi=g, peso=700 if fo in (OSWALD, JOSEFINO) else None)
    cartello(.480, .420, 1, -1.10, 1.44, "blu", "MADE IN", OVERPASS, .250, "crema", 3)
    cartello(-.040, .420, -1, -1.44, .84, "bosco", "NORD", OVERPASS, .270, "crema", -2, 1.20)
    cartello(-.510, .320, 1, -.90, 1.44, "bordeaux", "cucina salentina", JOSEFINO, .165, "giallo", -3)


@insegna("tricase_hair_stutio")
def f():
    """Parrucchiere: la parrucca sulla mensola, riccia. Il padrone giura che è da esposizione."""
    strada((3.2, 1.6))
    le = vero("oak_veneer_01", .6, forza=.4, luce=1.2)
    cx = -.820
    r = random.Random(77)
    R_ = [liscio(tinta(c), .35, .6, .02) for c in ("#a8341c", "#c4481f", "#8a2614", "#d9662c")]
    sagomato([verso_su(raccorda([(cx - .30, -.58), (cx + .30, -.58), (cx + .12, -.46), (cx + .12, -.24), (cx - .12, -.24), (cx - .12, -.46), (cx - .30, -.58)], .03)[:-1])], .080, le, .012, .024)
    sagomato([ovale(.270, .350, 50)], .100, liscio(tinta("#e9dfcc"), .7, .2, .03), .012, .050, cx, .020)
    k = 0
    for q, n in ((.56, 20), (.46, 17), (.36, 12), (.24, 7), (.10, 3)):
        for j in range(n):
            g = -24 + 228 * j / (n - 1)
            t = math.radians(g)
            x, y = cx + q * 1.06 * math.cos(t), .140 + q * .98 * math.sin(t)
            if y > .76 or x < -1.46:
                continue
            k += 1
            p = [(x + (.014 + .0026 * i) * math.cos(i * .62 + k), min(.775, y + (.014 + .0026 * i) * math.sin(i * .62 + k)), .100 + .010 * (k % 4)) for i in range(24)]
            tubo(p, .018, R_[k % 4])
    pannello(rett(2.94, .140, .02), le, .120, .012, y=-.670, smusso=.016)
    scritta("Hair", LOBSTER, .660, .410, .012, 1.00, .400, liscio(col("bosco"), .2, .7, .04), d=.038, smusso=.006)
    scritta("STUDIO", ALFA, .660, .010, .012, 1.44, .260, liscio(col("carminio"), .2, .7, .04), d=.038, smusso=.006)
    sul_muro("taglio · piega", JOSEFINO, .660, -.360, 1.34, .175, pittura("bordeaux", .05), peso=700)


@insegna("tricase_slulp")
def f():
    """Rosticceria: il bicchierone con la cannuccia a ricciolo. Il rumore del nome è quello degli ultimi due centimetri."""
    strada((3.2, 1.6))
    sagomato([verso_su(raccorda([(-1.40, .22), (-.62, .22), (-.74, -.72), (-1.28, -.72), (-1.40, .22)], .05)[:-1])], .130, liscio(col("carminio"), .2, .8, .03), .012, .050)
    for k in range(3):
        x = -1.19 + .18 * k
        sagomato([verso_su([(x, .20), (x + .080, .20), (x + .070 - .02 * (k - 1), -.70), (x + .010 - .02 * (k - 1), -.70)])], .002, pittura("crema", .03), .1405, .0004)
    sagomato([rett(.900, .100, .04)], .160, liscio(col("bianco"), .1, .9, .02), .010, .034, -1.010, .250)
    ca = liscio(col("azzurro"), .1, .95, 0)
    p = [(-.98, .28, .080), (-.94, .40, .080)]
    for k in range(41):
        t = -math.pi / 2 + 2 * math.pi * 2.0 * k / 40
        p.append((-.80 + .36 * k / 40 + .130 * math.cos(t), .560 + .130 * math.sin(t), .070 + .060 * k / 40))
    p += [(.00, .44, .120), (.60, .46, .100), (1.10, .56, .090), (1.42, .62, .080)]
    tubo(p, .026, ca)
    scritta("SLURP", BANGERS, .480, .040, .012, 1.80, .520, liscio(col("carminio"), .2, .7, .03), d=.040, smusso=.006)
    sul_muro("pizze · rustici", JOSEFINO, .480, -.380, 1.40, .165, pittura("bordeaux", .05), peso=700)
    sul_muro("panzerotti", JOSEFINO, .480, -.610, 1.00, .165, pittura("petrolio", .05), peso=700)


@insegna("tricase_lux_pub")
def f():
    """Ristorante: la lampada verde del notaio, accesa. Sotto quella luce anche il conto sembra un atto ufficiale."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .13, .1, .15)
    sagomato([rett(2.94, 1.52, .04)], .024, liscio(tinta("#2a1a12"), .5, .4, .05), .010, .008)
    sagomato([verso_su([(-1.20, .16), (1.20, .16), (1.42, -.56), (-1.42, -.56)])], .002, liscio(tinta("#8a5a2c"), .6, .3, 0), .034, .0006)
    sagomato([verso_su([(-.90, .16), (.90, .16), (1.16, -.56), (-1.16, -.56)])], .002, liscio(tinta("#c08a48"), .6, .3, 0), .036, .0006)
    z = pannello(verso_su(curva([(-1.16, .66), (-.60, .70), (.60, .70), (1.16, .66), (1.32, .40), (1.36, .17), (0, .165), (-1.36, .17), (-1.32, .40)], True, 7)), liscio(tinta("#1f7a4a"), .03, 1., 0), .130, .034, smusso=.060)
    sagomato([rett(2.66, .040, .01)], .020, acceso((1., .86, .50), 2.), .120, .006, 0, .150)
    for s in (-1, 1):
        sagomato([rett(.060, .200, .02)], .100, ot, .034, .018, s * 1.400, .300)
    piatta("LUX", LIMELIGHT, 0, .420, z + .002, 1.40, .360, pittura("crema", .02), grasso=.010)
    piatta("PUB", ALFA, 0, -.110, .0385, 1.10, .320, pittura("bordeaux", .03))
    piatta("cucina salentina", JOSEFINO, 0, -.420, .0385, 1.60, .160, pittura("bordeaux", .03), peso=700)
    sagomato([rett(1.20, .110, .05)], .130, ot, .020, .034, 0, -.670)
    tubo([(1.05, .160, .140), (1.05, -.02, .140)], .006, ot, morbido=False)
    borchia(1.05, -.03, .130, .022, ot)


@insegna("tricase_foto_andlea")
def f():
    """Foto: il rullino con la pellicola che esce. Trentasei pose, e in trentacinque qualcuno ha gli occhi chiusi."""
    strada((3.2, 1.5))
    ne = liscio((.05, .05, .055), .25, .7, .04)
    for y in (-.660, .660):
        sagomato([rett(.840, .100, .04)], .150, ne, .010, .034, -.990, y)
    z = pannello(rett(.760, 1.240, .06), liscio(col("giallo"), .15, .9, .04), .140, .014, x=-.990, smusso=.060)
    sagomato([rett(.752, .300, .004)], .001, pittura("carminio", .03), z, .0002, -.990, -.340)
    piatta("36", ANTON, -.990, .190, z + .002, .52, .420, pittura("nero", .03))
    piatta("POSE", ANTON, -.990, -.340, z + .002, .44, .180, pittura("crema", .03))
    a = verso_su([(-.66, .50), (1.10, .50), (1.16, .10), (1.46, .06), (1.46, -.50), (-.66, -.50)])
    zp = pannello(a, liscio(tinta("#3a2018"), .1, .9, .02), .014, .050, smusso=.003)
    bu = liscio(tinta("#c9b58a"), .9, 0, 0)
    for k in range(17):
        x = -.52 + .117 * k
        sagomato([rett(.058, .050, .010)], .001, bu, zp, .0002, x, -.430)
        if x < 1.02:
            sagomato([rett(.058, .050, .010)], .001, bu, zp, .0002, x, .430)
    zt = pannello([(x + .30, y) for x, y in rett(1.60, .700, .02)], liscio(tinta("#d9803a"), .3, .6, .03), .002, zp, smusso=.0005)
    piatta("FOTO", ANTON, .30, .200, zt, .70, .200, pittura("crema", .02))
    piatta("Andlea", LOBSTER, .30, -.070, zt, 1.30, .330, pittura("bordeaux", .02))
    piatta("stampe", JOSEFINO, .30, -.275, zt, .56, .095, pittura("crema", .02), peso=700)


@insegna("tricase_mater_officina")
def f():
    """Bar: il pistone con la sua biella, coricato. Su e giù tutta la mattina, come chi sta al banco."""
    strada((3.2, 1.3))
    al, fe = metallo("alluminio", .18, .2, .25), metallo("ferro", .3, .1, .3)
    sagomato([verso_su(raccorda([(.10, -.16), (1.00, -.12), (1.00, .12), (.10, .16), (.10, -.16)], .03)[:-1])], .100, fe, .020, .034)
    sagomato([cerchio(.380, 80), cerchio(.240, 60)[::-1]], .130, fe, .012, .034, 1.060, 0)
    sagomato([cerchio(.232, 60), cerchio(.205, 60)[::-1]], .140, metallo("rame", .15), .012, .010, 1.060, 0)
    for y in (-.420, .420):
        sagomato([rett(.200, .120, .03)], .110, fe, .012, .020, 1.060, y)
    z = pannello(rett(1.90, 1.180, .07), al, .150, .012, x=-.510, smusso=.060)
    for x in (-1.320, -1.210, -1.100):
        sagomato([rett(.040, 1.190, .01)], .157, liscio((.10, .10, .11), .5, .4, .05), .010, .008, x, 0)
    zt = pannello(rett(1.30, .760, .05), liscio(col("carminio"), .15, .85, .04), .006, z, x=-.340, smusso=.002)
    piatta("MATER", BLACKOPS, -.340, .190, zt, 1.10, .240, pittura("crema", .03))
    piatta("officina", LOBSTER, -.340, -.050, zt, .84, .230, pittura("giallo", .03))
    piatta("caffè · aperitivi", JOSEFINO, -.340, -.265, zt, 1.14, .115, pittura("crema", .03), peso=700)


@insegna("tricase_simpiosi_farmabio")
def f():
    """Supermercato: due carote cresciute abbracciate. Separarle si può, ma ci rimane male pure il contadino."""
    strada((3.2, 1.6))
    ar = [liscio(tinta(c), .3, .6, .03) for c in ("#e07a24", "#f09a3c")]
    N = 48
    def car(f0):
        c = []
        for k in range(N + 1):
            x = -.78 + 2.20 * k / N
            sp = .190 * (1 - .55 * k / N)
            c.append((x, .470 + sp * math.sin(2 * math.pi * 1.5 * k / N + f0), .100 + .055 * math.cos(2 * math.pi * 1.5 * k / N + f0), .135 * (1 - (k / N) ** 2.2) + .012))
        return c
    for j, f0 in enumerate((0, math.pi)):
        c = car(f0)
        for k in range(0, N, 1):
            x, y, zz, q = c[k]
            x1, y1, z1, _ = c[k + 1]
            tubo([(x, y, zz * .6 + .02 + q * .2), (x1 + .006, y1, z1 * .6 + .02 + q * .2)], q * .74, ar[j], morbido=False)
    ve = [liscio(tinta(c), .5, .4, .03) for c in ("#3c8a3f", "#5fab4e", "#2a6b3a")]
    for k, g in enumerate((130, 150, 168, 186, 204, 222, 238)):
        sagomato([goccia(-.84, .470, .56 - .05 * abs(k - 3), .085, g)], .016, ve[k % 3], .070 + .003 * k, .006)
    scritta("Simbiosi", LOBSTER, -.400, -.160, .012, 1.80, .440, liscio(col("bosco"), .2, .7, .04), d=.038, smusso=.006)
    scritta("BIO", TITAN, 1.000, -.170, .012, .70, .330, liscio(tinta("#d96a1a"), .2, .7, .03), d=.038, smusso=.006)
    sul_muro("spesa di tutti i giorni", JOSEFINO, 0, -.590, 2.20, .170, pittura("bordeaux", .05), peso=700)


costruisci_tutte()
