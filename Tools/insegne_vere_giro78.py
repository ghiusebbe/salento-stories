"""Le insegne di Tricase rifatte, prima parte (settantottesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("tricase_bavaria_lohenglin")
def f():
    """Pub: l'elmo con le ali del cavaliere, appoggiato al bancone. Il cigno l'ha parcheggiato fuori."""
    strada((3.2, 1.6))
    fe, ot = metallo("alluminio", .22, .3, .5), metallo("ottone", .18, .2, .3)
    bi = liscio(col("panna"), .5, .4, .04)
    for s in (-1, 1):
        for k in range(6):
            g = 12 + 13 * k
            l = .78 - .075 * k
            sagomato([goccia(s * .62, .060, l, .190, g if s > 0 else 180 - g)], .030, bi, .012 + .012 * k, .012)
    a = [(-.80, .0)] + [(.80 * math.cos(math.radians(180 - 6 * k)), .72 * math.sin(math.radians(6 * k))) for k in range(1, 30)] + [(.80, .0)]
    sagomato([verso_su(a)], .150, fe, .012, .060)
    sagomato([verso_su([(-.055, .05), (.055, .05), (.050, .735), (-.050, .735)])], .040, ot, .145, .012)
    z = pannello(rett(2.60, .420, .05), ot, .190, .012, y=-.170, smusso=.020)
    zt = pannello(rett(2.44, .290, .03), liscio(col("notte"), .2, .7, .04), .006, z, y=-.170, smusso=.002)
    for s in (-1, 1):
        for y in (-.02, -.32):
            bullone(s * 1.255, y, z, .022, ot)
    piatta("BAVARIA LOHENGRIN", CINZEL, 0, -.170, zt, 2.30, .210, pittura("giallo", .03), peso=900)
    sul_muro("birre · panini", JOSEFINO, 0, -.590, 1.30, .170, pittura("bordeaux", .05), peso=700)


@insegna("tricase_renado")
def f():
    """Alimentari: la treccia d'aglio. Coi vampiri funziona, coi parenti meno."""
    strada((3.2, 1.45))
    ag = [liscio(tinta(c), .45, .5, .03) for c in ("#f5efe2", "#ece0d2")]
    vi = liscio(tinta("#b98fa0"), .5, .4, .03)
    gb = vero("rough_linen", .3, tinge=(.72, .62, .40), forza=.6)
    for d, ph in ((0, 0), (1, 2.09), (2, 4.18)):
        tubo([(-1.42 + 2.84 * j / 60, .340 + .060 * math.sin(j * .62 + ph), .060 + .030 * math.cos(j * .62 + ph)) for j in range(61)], .034, gb)
    for k in range(9):
        x, y = -1.200 + .300 * k, .340 + (.120 if k % 2 else -.060)
        for j, dx in enumerate((-.085, .085, -.045, .045, 0)):
            sagomato([ovale(.085, .145, 30)], .070 + .016 * j, ag[j % 2], .060, .034, x + dx, y, -dx * 120)
        sagomato([goccia(x, y + .090, .130, .060, 90)], .150, ag[1], .050, .016)
        borchia(x, y - .135, .100, .030, vi)
    z = pannello(rett(2.10, .560, .04), vero("oak_veneer_01", .7, forza=.5, luce=1.1), .050, .012, y=-.390, smusso=.014)
    piatta("Renado", LOBSTER, 0, -.315, z, 1.40, .310, pittura("bosco", .04))
    piatta("prodotti tipici", JOSEFINO, 0, -.575, z, 1.30, .125, pittura("bordeaux", .04), peso=700)
    for s in (-1, 1):
        tubo([(s * .86, .22, .030), (s * .86, -.12, .050)], .014, corda_((.80, .64, .38)), morbido=False)


@insegna("tricase_millenium_bottega")
def f():
    """Abbigliamento: il dischetto del Duemila. Doveva fermarsi tutto, invece si sono fermati solo i saldi."""
    strada((3.2, 1.6))
    pl = liscio(col("petrolio"), .28, .6, .04)
    a = [(-1.44, -.74), (1.44, -.74), (1.44, .60), (1.30, .74), (-1.44, .74)]
    z = pannello(a, pl, .060, .012, smusso=.016)
    sagomato([rett(1.36, .400, .02)], .016, metallo("alluminio", .18, .2, .4), z, .005, -.120, .540)
    sagomato([rett(.220, .300, .01)], .003, liscio((.03, .03, .035), .5, .4, 0), z + .0155, .0008, .320, .550)
    sagomato([rett(.110, .110, .006)], .004, liscio((.03, .03, .035), .5, .4, 0), z, .0008, 1.300, -.620)
    zt = pannello(rett(2.36, .960, .03), liscio(col("crema"), .4, .4, .04), .004, z, y=-.240, smusso=.001)
    sagomato([rett(2.36, .120, .02)], .002, pittura("carminio", .03), zt, .0003, 0, .180)
    for y in (-.235, -.545):
        sagomato([rett(2.16, .006, .001)], .001, pittura("azzurro", .03), zt, .0002, 0, y)
    piatta("Millenium", AUDIO, 0, -.040, zt, 2.00, .270, pittura("notte", .03), grasso=.008)
    piatta("BOTTEGA", AUDIO, 0, -.395, zt, 1.50, .190, pittura("carminio", .03), grasso=.008)
    piatta("moda donna · uomo", JOSEFINO, 0, -.630, zt, 1.50, .110, pittura("notte", .03), peso=700)
    piatta("1999", PIXEL, .860, .182, zt + .0025, .34, .080, pittura("crema", .02))


@insegna("tricase_widd")
def f():
    """Profumeria: le striscioline di carta per provare i profumi. Alla quarta non si sente più niente."""
    strada((3.2, 1.6))
    ca = liscio(col("panna"), .7, .2, .02)
    for k, (c, t, g) in enumerate((("fucsia", "W", 14), ("viola", "I", 5), ("petrolio", "D", -5), ("arancio", "D", -14))):
        x = (-1.02, -.35, .35, 1.02)[k]
        y = (.02, .10, .10, .02)[k]
        sagomato([arcata(.430, 1.06, .110)], .020, ca, .014 + .004 * k, .004, x, y - .050, g)
        sagomato([arcata(.430, .600, .110)], .003, liscio(col(c), .25, .7, .03), .0345 + .004 * k, .0008, x - .230 * math.sin(math.radians(g)), y - .050 + .230 * math.cos(math.radians(g)), g)
        piatta(t, CHANGO, x - .220 * math.sin(math.radians(g)), y + .220 * math.cos(math.radians(g)) - .03, .038 + .004 * k, .34, .380, pittura("crema", .02), gradi=g)
    z = pannello(rett(2.10, .260, .05), liscio(col("bordeaux"), .2, .7, .04), .030, .048, y=-.560, orlo=metallo("oro", .18), largo=.014, smusso=.006)
    piatta("cosmesi · profumi", JOSEFINO, 0, -.560, z, 1.70, .150, pittura("crema", .03), peso=700)


@insegna("tricase_il_cantone_della_frutta")
def f():
    """Fruttivendolo: la melagrana spaccata, coi chicchi che saltano fuori. Chi li conta trova parcheggio."""
    strada((3.2, 1.6))
    bu = liscio(tinta("#b5342c"), .2, .8, .05)
    po = liscio(tinta("#f4e3b8"), .5, .4, .03)
    a = curva([(-1.20, .40), (-.60, .64), (0, .68), (.60, .64), (1.20, .40), (1.38, .0), (1.20, -.44), (.60, -.68), (0, -.72), (-.60, -.68), (-1.20, -.44), (-1.38, 0)], True, 8)
    z = pannello(verso_su(a), bu, .110, .012, smusso=.050)
    b = largo_(verso_su(a), -.085)
    z = pannello(b, po, .008, z - .004, smusso=.003)
    r = random.Random(31)
    ch = [liscio(c, .06, 1., 0) for c in ((.62, .02, .06), (.78, .05, .10), (.48, .01, .04))]
    k = 0
    for j in range(-9, 10):
        for i in range(-20, 21):
            x, y = i * .068 + (.034 if j % 2 else 0), j * .066
            q = (x / 1.22) ** 2 + (y / .56) ** 2
            if q > 1 or (abs(x) < .96 and -.300 < y < .330):
                continue
            k += 1
            sagomato([ovale(.033, .027, 12)], .030, ch[k % 3], z + .0002 * (k % 5), .012, x + r.uniform(-.006, .006), y + r.uniform(-.006, .006), r.uniform(0, 180))
    for d in (-.10, 0, .10):
        sagomato([goccia(1.36, .0, .120, .080, d * 400)], .050, bu, .030 + abs(d) * .1, .014)
    piatta("Il Cantone", CHANGO, 0, .185, z + .0005, 1.50, .220, pittura("bordeaux", .03))
    piatta("della Frutta", CHANGO, 0, -.055, z + .0005, 1.70, .210, pittura("bosco", .03))
    piatta("frutta · verdura", JOSEFINO, 0, -.235, z + .0005, 1.20, .105, pittura("bordeaux", .03), peso=700)


@insegna("tricase_vecchio_forno_stefanizzi")
def f():
    """Panetteria: il pacco di farina da un chilo, caduto di lato, e la farina sul bancone fa il resto."""
    strada((3.2, 1.5))
    ca = liscio(tinta("#e9dcc0"), .75, .2, .05)
    a = verso_su([(-1.44, -.50), (.62, -.56), (.70, -.50), (.70, .50), (.62, .56), (-1.44, .50)])
    z = pannello([(x, y + .08) for x, y in a], ca, .110, .012, smusso=.030)
    for x in (-1.36, -1.28):
        sagomato([rett(.010, .980, .003)], .003, liscio(tinta("#cdbb95"), .8, .1, .04), z, .001, x, .080)
    zb = pannello(rett(1.66, .900, .02), liscio(col("mattone"), .5, .3, .05), .003, z, x=-.400, y=.080, smusso=.0006)
    zb = pannello(rett(1.58, .820, .02), ca, .003, zb, x=-.400, y=.080, smusso=.0006)
    piatta("VECCHIO FORNO", ALFA, -.400, .330, zb, 1.44, .170, pittura("mattone", .05))
    piatta("Stefanizzi", LOBSTER, -.400, .080, zb, 1.44, .300, pittura("bordeaux", .05))
    piatta("pane · friselle · pizzi", JOSEFINO, -.400, -.190, zb, 1.44, .125, pittura("bosco", .05), peso=700)
    fa = granuloso((.97, .96, .92), (.84, .82, .76), 50, .008, .98)
    f_ = verso_su(curva([(.66, .46), (.90, .20), (1.10, -.10), (1.36, -.36), (1.46, -.60), (1.20, -.68), (.60, -.66), (.0, -.69), (-.10, -.62), (.40, -.54), (.64, -.44)], True, 7))
    sagomato([f_], .090, fa, .020, .050)
    r = random.Random(3)
    for k in range(40):
        sagomato([cerchio(r.uniform(.006, .020), 10)], .008, fa, .012, .003, r.uniform(.82, 1.46), r.uniform(-.40, .50))


@insegna("tricase_kasawike")
def f():
    """Bazar: la scopa di saggina, coricata. Una volta ci volavano, adesso al massimo ci spazzano."""
    strada((3.2, 1.4))
    tubo([(-1.46, .040, .080), (.30, .040, .080)], .044, liscio(col("carminio"), .2, .7, .04), morbido=False)
    r = random.Random(12)
    sg = [vero("rough_linen", .3, tinge=c, forza=.5) for c in ((.86, .66, .30), (.74, .52, .20), (.94, .76, .42))]
    for k in range(150):
        t = (k * .618) % 1 - .5
        y0, y1 = .040 + t * .30, .040 + t * 1.14 + r.uniform(-.03, .03)
        tubo([(.24, y0, .070 + .050 * (1 - abs(2 * t)) * r.random()), (.80, (y0 * .5 + y1 * .5) + t * .10, .080 + .050 * r.random()), (1.34 + r.uniform(-.05, .11), y1, .050 + .050 * r.random())], .012, sg[k % 3])
    for x, h in ((.30, .36), (.44, .46), (.60, .58)):
        sagomato([rett(.040, h, .014)], .050, liscio(col("carminio"), .4, .5, .04), .120, .014, x, .040)
    scritta("Kasawike", PAYTONE, -.640, .340, .012, 1.50, .270, liscio(col("petrolio"), .2, .7, .04), d=.036, smusso=.006)
    sul_muro("casalinghi", JOSEFINO, -.700, -.200, 1.20, .160, pittura("bordeaux", .05), peso=700)
    sul_muro("regali", JOSEFINO, -.700, -.440, .70, .160, pittura("bordeaux", .05), peso=700)


@insegna("tricase_mada_concept_bottega")
def f():
    """Arredamento: il foglio delle istruzioni, e la vite che avanza sempre. L'armadio comunque sta in piedi."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, 1.46, .02), liscio(col("bianco"), .6, .3, .04), .024, .012, smusso=.004)
    ne = pittura("notte", .04)
    sagomato([rett(.010, 1.30, .001)], .001, ne, z, .0002, .640, 0)
    piatta("MADÀ", ARCHIVO, -.420, .360, z, 1.70, .400, ne)
    piatta("concept bottega", ARCHIVO, -.420, .010, z, 1.70, .170, pittura("carminio", .03))
    piatta("mobili · arredo", JOSEFINO, -.420, -.230, z, 1.20, .130, ne, peso=700)
    for k, t in enumerate(("1x", "4x")):
        x = -1.06 + .74 * k
        piatta(t, ARCHIVO, x, -.530, z, .14, .100, ne)
    sagomato([poligono(6, .080, 10), poligono(6, .040, 10)[::-1]], .020, metallo("alluminio", .15), z, .005, -.820, -.530)
    for k in range(4):
        sagomato([rett(.050, .170, .020)], .024, vero("oak_veneer_01", .3, forza=.4, luce=1.2), z + .0003 * k, .010, -.140 + .085 * k, -.530)
    x0 = 1.060
    for w, h, x, y in ((.56, .030, x0, .480), (.030, .46, x0 - .265, .240), (.030, .46, x0 + .265, .240), (.56, .030, x0, .250), (.56, .030, x0, .020)):
        sagomato([rett(w, h, .003)], .003 + .0004 * (w > .1), ne, z, .0006, x, y)
    sagomato([freccia(.20, .140, .10, .36)], .003, pittura("carminio", .03), z, .0006, x0, -.110, -90)
    vi = metallo("alluminio", .12, .1, .2)
    sagomato([poligono(40, .100)], .050, vi, z + .020, .018, x0 - .250, -.440)
    sagomato([rett(.120, .020, .004)], .003, liscio((.03, .03, .03), .8, 0, 0), z + .0695, .0006, x0 - .250, -.440, 30)
    sagomato([rett(.120, .020, .004)], .003, liscio((.03, .03, .03), .8, 0, 0), z + .0698, .0006, x0 - .250, -.440, 120)
    tubo([(x0 - .16, -.440, z + .030), (x0 + .24, -.440, z + .030), (x0 + .32, -.440, z + .012)], .024, vi, morbido=False)
    for k in range(8):
        tubo([(x0 - .10 + .044 * k, -.474, z + .030), (x0 - .088 + .044 * k, -.440, z + .058), (x0 - .076 + .044 * k, -.406, z + .030)], .007, vi)
    piatta("avanza", CAVEAT, x0 + .06, -.620, z, .42, .110, pittura("carminio", .03), peso=700)


@insegna("tricase_del_poporo")
def f():
    """Bar: lo striscione del corteo. Si chiede una cosa sola: cornetti caldi per tutti."""
    strada((3.2, 1.6))
    le = vero("oak_veneer_01", .5, forza=.5, luce=1.0)
    for s in (-1, 1):
        tubo([(s * 1.37, -.76, .060), (s * 1.41, .74, .060)], .038, le, morbido=False)
    te = stoffa("carminio", .08, .03)
    z = pannello(spostata(onda(2.80, .960, .040, 2), 0, .150), te, .036, .040, smusso=.010)
    for s in (-1, 1):
        for y in (-.20, .15, .50):
            tubo([(s * 1.33, y + .03, .050), (s * 1.38, y + .05, .112), (s * 1.44, y, .060)], .012, corda_((.95, .93, .86)))
    piatta("DEL POPOLO", ANTON, 0, .235, z, 2.40, .440, pittura("crema", .06), grasso=.004)
    piatta("caffè · cornetti · pasticciotti", OSWALD, 0, -.155, z, 2.20, .140, pittura("giallo", .04), peso=700)
    bu = [liscio(tinta(c), .6, .3, .03) for c in ("#b9855f", "#e2ad86", "#8a5c3e")]
    for k, x in enumerate((-.95, -.56, -.18, .20, .58, .96)):
        h = (-.50, -.46, -.52, -.45, -.51, -.47)[k]
        tornito([(0, 0), (.085, .0), (.110, .05), (.085, .10), (0, .12)], liscio(((.10, .06, .03), (.30, .16, .06), (.05, .04, .04))[k % 3], .7, .2, .03), x, h + .025, .030, "Z", 30)
        sagomato([ovale(.088, .100, 30)], .120, bu[k % 3], .040, .050, x, h)
        sagomato([arcata(.300, .140, .080)], .070, stoffa(("petrolio", "giallo", "bosco", "azzurro", "crema", "viola")[k], .07, .03), .012, .030, x, -.680)


@insegna("tricase_mata")
def f():
    """Abbigliamento: la muleta del torero, tutta rossa. Il toro è entrato a chiedere se c'è la XL."""
    strada((3.2, 1.6))
    st, sf = stoffa("carminio", .09, .03), stoffa("giallo", .08, .03)
    tubo([(-1.46, .560, .120), (1.30, .640, .120)], .026, vero("dark_wood", .4, luce=1.5), morbido=False)
    tubo([(1.24, .640, .120), (1.46, .645, .120)], .012, metallo("alluminio", .1), morbido=False)
    a = verso_su(curva([(-1.24, .56), (0, .60), (1.16, .62), (1.20, .30), (1.36, -.16), (1.44, -.56), (1.06, -.48), (.70, -.66), (.30, -.50), (-.10, -.70), (-.50, -.50), (-.90, -.66), (-1.34, -.40), (-1.30, .0)], True, 7))
    sagomato([[(x - .03, y - .030) for x, y in a]], .030, sf, .012, .012)
    z = pannello(a, st, .050, .046, smusso=.020)
    for x0, y0, x1, y1 in ((-1.02, .46, -1.16, -.30), (.98, .48, 1.22, -.28), (1.06, .30, 1.30, -.44), (-1.10, .10, -1.08, -.46)):
        sagomato([verso_su([(x0 - .008, y0), (x0 + .008, y0), (x1 + .030, y1), (x1 - .030, y1)])], .016, st, z - .004, .006)
    scritta("Matà", PLAYBALL, .020, .130, z, 1.50, .560, metallo("oro", .16, .05, .1), d=.024, grasso=.010, smusso=.005)
    piatta("moda donna · uomo", JOSEFINO, .020, -.340, z, 1.56, .140, pittura("crema", .03), peso=700)


@insegna("tricase_zocgo")
def f():
    """Pescheria: lo stivale di gomma giallo, e il pesce ci si è infilato dentro da solo. Dice che sta caldo."""
    strada((3.2, 1.6))
    go = liscio(col("giallo"), .14, .9, .04)
    al = metallo("alluminio", .2, .2, .5)
    for g, l in ((158, .40), (202, .40)):
        sagomato([goccia(-1.06, .200, l, .220, g)], .040, al, .030 + .004 * (g > 180), .014)
    sagomato([ovale(.300, .130, 40)], .080, al, .014, .040, -.960, .200)
    a = verso_su(raccorda([(-.94, .56), (.62, .50), (1.08, .46), (1.30, .30), (1.36, -.20), (1.40, -.52), (1.22, -.70), (.96, -.64), (.84, -.30), (.70, -.16), (-.94, -.12), (-.94, .56)], .10)[:-1])
    z = pannello(a, go, .140, .012, smusso=.055)
    su = liscio(tinta("#3b3a38"), .6, .3, .05)
    sagomato([verso_su(raccorda([(1.10, .50), (1.36, .34), (1.45, -.20), (1.48, -.54), (1.36, -.64), (1.36, -.20), (1.28, .28), (1.06, .44), (1.10, .50)], .03)[:-1])], .150, su, .010, .020)
    sagomato([rett(.120, .760, .04)], .170, go, .010, .050, -.880, .220)
    piatta("Zocgo", CHANGO, .060, .230, z, 1.36, .360, pittura("petrolio", .03))
    sagomato([rett(1.50, .012, .002)], .002, pittura("petrolio", .03), z, .0004, .060, .000)
    sul_muro("pesce fresco", JOSEFINO, -.180, -.400, 1.80, .210, pittura("petrolio", .05), peso=700)


@insegna("tricase_malio_lecci")
def f():
    """Abbigliamento: la ghianda del leccio, col suo cappuccio a squame: la prima coppola della storia."""
    strada((3.2, 1.45))
    a = verso_su(curva([(-.50, .50), (.20, .52), (.80, .42), (1.20, .18), (1.42, .02), (1.44, -.02), (1.20, -.18), (.80, -.42), (.20, -.52), (-.50, -.50)], False, 8))
    z = pannello(a, liscio(tinta("#c79a4b"), .18, .8, .05), .120, .012, smusso=.055)
    c = verso_su(curva([(-.46, .60), (-.80, .60), (-1.10, .40), (-1.22, .0), (-1.10, -.40), (-.80, -.60), (-.46, -.60), (-.40, 0)], True, 8))
    sagomato([c], .130, vero("dark_wood", .5, luce=1.4), .012, .050)
    sq = [liscio(tinta(t), .6, .3, .04) for t in ("#8a6a3c", "#76582f", "#9a7946")]
    k = 0
    for i in range(7):
        x = -1.06 + .100 * i
        m = .60 * math.sqrt(max(0, 1 - ((x + .50) / .74) ** 2)) if x < -.5 else .58
        n = max(2, int(m / .062))
        for j in range(-n, n + 1):
            y = m * .96 * j / n
            k += 1
            sagomato([goccia(x - .05, y, .170, .130, 0)], .022, sq[k % 3], .134 + .0035 * i + .001 * (j % 2), .008)
    tubo([(-1.18, .0, .070), (-1.34, .04, .070), (-1.46, .16, .070)], .034, liscio(tinta("#6b4a24"), .6, .3, .04))
    piatta("Malio Lecci", PLAYFAIR, .440, .075, z, 1.52, .310, pittura("bosco", .03), peso=900)
    piatta("moda donna · uomo", JOSEFINO, .400, -.215, z, 1.20, .115, pittura("bordeaux", .03), peso=700)


@insegna("tricase_erliquez_viaggi")
def f():
    """Viaggi: le frecce al bivio, una per vacanza. Quella che punta in giù è per chi resta a casa."""
    strada((3.2, 1.6))
    le = vero("rough_wood", 1.0, forza=.6, luce=1.1)
    sagomato([rett(.130, 1.48, .012)], .080, le, .012, .016, .080, -.020)
    F = (("Erliquez", LOBSTER, "petrolio", .470, 2.50, .440, 1, 3, .300), ("VIAGGI", ALFA, "carminio", .020, 2.10, .360, -1, -3, .220), ("viaggi · vacanze", JOSEFINO, "bosco", -.370, 2.10, .280, 1, 2, .140))
    for t, fo, c, y, w, h, s, g, al in F:
        b = [(-w / 2, -h / 2), (w / 2 - .20, -h / 2), (w / 2, 0), (w / 2 - .20, h / 2), (-w / 2, h / 2), (-w / 2 + .05, 0)]
        if s < 0:
            b = [(-x, yy) for x, yy in b][::-1]
        z = pannello(b, liscio(col(c), .5, .4, .08), .040, .094, x=.080 * s, y=y, gradi=g, smusso=.008)
        piatta(t, fo, .080 * s - s * .050, y, z, w - .50, al, pittura("crema", .05), gradi=g)
    sagomato([[(-.13, .14), (.13, .14), (.13, -.04), (0, -.15), (-.13, -.04)][::-1]], .030, liscio(col("giallo"), .5, .4, .08), .094, .006, .080, -.630)
    piatta("casa", LILITA, .080, -.590, .1245, .20, .080, pittura("bordeaux", .03))


@insegna("tricase_le_maulo")
def f():
    """Parrucchiere: l'acconciatura di corte con la nave in cima. In auto si tiene il tettuccio aperto."""
    strada((3.2, 1.6))
    ca = [liscio(tinta(c), .5, .4, .03) for c in ("#e9e3dc", "#d8d0c8", "#f2eee8")]
    for k, (w, y, h) in enumerate(((2.40, -.380, .30), (2.20, -.170, .30), (1.86, .030, .28), (1.44, .200, .26))):
        n = 9 - k
        for j in range(n):
            x = (j - (n - 1) / 2) * w / n
            sagomato([ovale(w / n * .72, h / 2, 30)], .090 + .012 * (k % 2), ca[(j + k) % 3], .012 + .004 * (j % 2), .040, x, y, 24 if j % 2 else -24)
    for s in (-1, 1):
        for k in range(3):
            x, y = s * (1.20 + .02 * k), -.250 - .170 * k
            tornito([(0, 0), (.095, .0), (.115, .05), (.095, .10), (.05, .12), (.04, .08), (0, .07)], ca[k % 3], x, y, .020, "Z", 30)
    onde = liscio(col("azzurro"), .1, .9, .02)
    sagomato([verso_su([(-.70 + 1.40 * j / 40, .370 + .025 * math.sin(j * .95)) for j in range(41)] + [(.62, .270), (-.62, .270)])], .070, onde, .090, .014)
    figura_("caravel", 0, .560, .060, .420, liscio(col("carminio"), .3, .6, .03), d=.030)
    z = pannello(nastro(2.50, .400, .14, .0), liscio(col("bordeaux"), .25, .6, .04), .030, .130, y=-.140, orlo=metallo("oro", .18), largo=.014, smusso=.006)
    piatta("Le Maulò", GREAT, 0, -.130, z, 1.60, .310, pittura("crema", .03), grasso=.012)
    sul_muro("taglio · piega", JOSEFINO, 0, -.660, 1.40, .150, pittura("bordeaux", .05), peso=700)


@insegna("tricase_stella_blu")
def f():
    """Abbigliamento: la rosa dei venti, tutta blu. Il nord è la vetrina, il resto è passeggio."""
    strada((3.2, 1.6))
    bl, ch = liscio(col("blu"), .18, .8, .04), liscio(col("azzurro"), .18, .8, .04)
    cx = -.780
    sagomato([cerchio(.640, 90), cerchio(.600, 90)[::-1]], .024, metallo("ottone", .2), .012, .006, cx, 0)
    for giro, r0, r1, z0 in ((45, .50, .150, .016), (0, .74, .150, .034)):
        for k in range(4):
            t = math.radians(giro + 90 * k)
            for s, m in ((1, bl), (-1, ch)):
                u = t + s * math.radians(45)
                sagomato([verso_su([(cx, 0), (cx + r0 * math.cos(t), r0 * math.sin(t)), (cx + r1 * math.cos(u), r1 * math.sin(u))])], .030, m, z0 + .0006 * (s > 0), .004)
    borchia(cx, 0, .064, .050, metallo("ottone", .12))
    scritta("Stella", LOBSTER, .720, .330, .012, 1.36, .380, bl, d=.036, smusso=.006)
    scritta("Blu", LOBSTER, .720, -.140, .012, None, .380, ch, d=.036, smusso=.006)
    sul_muro("moda donna · uomo", JOSEFINO, .700, -.540, 1.44, .140, pittura("notte", .05), peso=700)


@insegna("tricase_studio_novafodo")
def f():
    """Fotografo: la bacinella della camera oscura, e la foto che viene a galla. Ha gli occhi chiusi, come al solito."""
    strada((3.2, 1.6))
    va = liscio(col("carminio"), .2, .8, .05)
    a = verso_su(raccorda([(-1.44, -.66), (1.20, -.66), (1.20, -.30), (1.46, -.20), (1.46, .20), (1.20, .30), (1.20, .66), (-1.44, .66), (-1.44, -.66)], .08)[:-1])
    sagomato([a], .060, va, .012, .022)
    sagomato([rett(2.64, 1.32, .08), rett(2.44, 1.12, .05)[::-1]], .070, va, .060, .020, -.120, 0)
    z = pannello(rett(2.46, 1.14, .05), liscio((.16, .03, .03), .03, 1., 0), .006, .068, x=-.120, smusso=.001)
    ft = pannello(spostata(rett(1.96, .860, .01), -.160, .0, -3), liscio(col("bianco"), .3, .7, .02), .010, z + .002, smusso=.002)
    fi = pannello(spostata(rett(1.84, .740, .006), -.160, .0, -3), liscio((.20, .20, .21), .25, .7, .02), .002, ft, smusso=.0004)
    piatta("Studio", OSWALD, -.160, .200, fi, .80, .190, pittura("crema", .03), gradi=-3, peso=700)
    piatta("Nuova Foto", OSWALD, -.160, -.035, fi, 1.60, .260, pittura("bianco", .03), gradi=-3, peso=700)
    piatta("foto · stampe", JOSEFINO, -.170, -.265, fi, .96, .110, pittura("giallo", .03), gradi=-3, peso=700)
    pi = metallo("alluminio", .12)
    for d in (-.05, .05):
        tubo([(.70, .32 + d * .3, ft + .030), (1.02, .50 + d, ft + .070), (1.36, .70 + d * .7, ft + .060)], .022, pi)
    sagomato([rett(.110, .060, .02)], .040, liscio(col("nero"), .4, .5, .02), ft + .002, .010, .700, .320, 30)


@insegna("tricase_miclochips_copycenter")
def f():
    """Copisteria: il microchip lungo tre metri. Di micro è rimasto il resto che danno alla cassa."""
    strada((3.2, 1.3))
    pi = metallo("alluminio", .14, .1, .2)
    for k in range(12):
        x = -1.265 + .230 * k
        for s in (-1, 1):
            sagomato([rett(.110, .120, .010)], .036, pi, .050, .010, x, s * .470)
            sagomato([rett(.060, .160, .008)], .024, pi, .012, .006, x, s * .550)
    z = pannello(rett(2.90, .900, .03), liscio((.045, .046, .052), .42, .5, .05), .110, .030, smusso=.030)
    sagomato([[(.120 * math.cos(math.radians(-90 + 9 * j)), .120 * math.sin(math.radians(-90 + 9 * j))) for j in range(21)]], .002, liscio((.015, .015, .018), .7, .2, 0), z, .0004, -1.415, 0)
    sagomato([cerchio(.040, 30)], .002, liscio((.015, .015, .018), .7, .2, 0), z, .0004, -1.240, -.320)
    piatta("MICROCHIPS", AUDIO, .060, .165, z, 2.30, .250, pittura("crema", .04), grasso=.010)
    piatta("copycenter", AUDIO, .060, -.100, z, 1.60, .170, pittura("menta", .04), grasso=.006)
    piatta("stampe · fototessere", JOSEFINO, .060, -.315, z, 1.60, .125, pittura("crema", .04), peso=700)


@insegna("tricase_peruso")
def f():
    """Lavanderia: la cesta dei panni sporchi, piena. Il calzino spaiato è fuori, che cerca ancora."""
    strada((3.2, 1.6))
    pa = [stoffa(c, .07, .03) for c in ("azzurro", "crema", "rosa", "giallo", "menta", "bianco")]
    r = random.Random(8)
    for k in range(14):
        x = -1.10 + .170 * k
        y = .28 + .18 * math.sin(k * 1.9) * .5
        b = curva([(x + (.26 + r.uniform(-.06, .05)) * math.cos(t), y + (.20 + r.uniform(-.04, .05)) * math.sin(t)) for t in [2 * math.pi * j / 7 for j in range(7)]], True, 6)
        sagomato([verso_su(b)], .060 + .006 * (k % 3), pa[k % 6], .016 + .012 * (k * 5 % 4), .030)
    vi = [vero("rough_linen", .3, tinge=c, forza=.6) for c in ((.72, .50, .26), (.60, .40, .20))]
    for j in range(7):
        y = -.680 + .135 * j
        w = 1.16 + .020 * j
        for k in range(21):
            x = -w + 2 * w * k / 20
            sagomato([rett(.150, .124, .050)], .030 if (j + k) % 2 else .050, vi[(j + k) % 2], .060, .014, x, y)
    sagomato([rett(2.62, .110, .05)], .090, vi[0], .050, .030, 0, .215)
    z = pannello(rett(1.90, .600, .06), liscio(col("crema"), .4, .4, .04), .020, .104, y=-.260, orlo=stoffa("blu", .05), largo=.020, smusso=.006)
    piatta("Peruso", LECKERLI, 0, -.190, z, 1.40, .320, pittura("blu", .03))
    piatta("lavanderia · stireria", JOSEFINO, 0, -.440, z, 1.56, .125, pittura("carminio", .03), peso=700)
    ca = verso_su(curva([(1.28, .70), (1.46, .70), (1.45, .44), (1.38, .30), (1.18, .26), (1.10, .36), (1.24, .46)], True, 7))
    sagomato([ca], .040, stoffa("carminio", .06, .03), .100, .016)


@insegna("tricase_la_plima")
def f():
    """Ristorante: la leva del cambio, ferma in prima. Poi viene il secondo, il contorno e la retromarcia."""
    strada((3.2, 1.6))
    cu = liscio((.05, .048, .05), .55, .35, .05)
    al = metallo("alluminio", .14, .1, .2)
    cx = -.820
    z = pannello([(x + cx, y) for x, y in rett(1.26, 1.40, .24)], cu, .050, .012, orlo=al, largo=.030, smusso=.014)
    nr = liscio((.01, .01, .01), .8, 0, 0)
    for x in (-.34, 0, .34):
        sagomato([rett(.062, .800, .028)], .002 + .0002 * (x == 0), nr, z, .0004, cx + x, 0)
    sagomato([rett(.740, .062, .028)], .0026, nr, z, .0004, cx, 0)
    for k, (t, x, y) in enumerate((("1", -.34, .530), ("3", 0, .530), ("5", .34, .530), ("2", -.34, -.530), ("4", 0, -.530), ("R", .34, -.530))):
        if k:
            piatta(t, OSWALD, cx + x, y, z, None, .140, pittura("crema", .03), peso=700)
    tornito([(0, 0), (.060, .0), (.050, .06), (.100, .09), (.185, .16), (.190, .22), (.150, .28), (0, .31)], liscio(col("carminio"), .05, 1., .02), cx - .340, .400, z, "Z", 60)
    piatta("1", OSWALD, cx - .340, .400, z + .3105, None, .150, pittura("crema", .02), peso=700)
    scritta("La Prima", OLEO, .680, .140, .012, 1.44, .400, liscio(col("carminio"), .2, .8, .04), d=.040, smusso=.007)
    sul_muro("cucina salentina", JOSEFINO, .680, -.270, 1.44, .160, pittura("petrolio", .05), peso=700)


@insegna("tricase_mirre_idee")
def f():
    """Market: il cruciverba lasciato a metà sul bancone. Sette verticale, alimenti: finiti ieri."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, 1.48, .01), liscio(col("crema"), .7, .2, .05), .024, .012, smusso=.003)
    ne = liscio((.05, .05, .055), .6, .3, .03)
    q = .290
    G = ["#....#..#", "MILLE#.#.", ".#..#IDEE", "#...#...#"]
    num = 0
    for j, riga_ in enumerate(G):
        for i, c in enumerate(riga_):
            x, y = (i - 4) * (q + .024), .540 - j * (q + .018)
            if c == "#":
                sagomato([rett(q, q, .004)], .003, ne, z, .0006, x, y)
                continue
            sagomato([rett(q, q, .004)], .003, liscio(col("bianco"), .6, .3, .02), z, .0006, x, y)
            sagomato([rett(q + .020, q + .014, .004)], .0012, ne, z, .0002, x, y)
            if c == ".":
                num += 1
                if num % 3 == 1:
                    piatta(str(num), OSWALD, x - .095, y + .092, z + .0032, None, .056, pittura("notte", .02), peso=700)
            else:
                piatta(c, LILITA, x, y - .012, z + .0032, None, .215, pittura("carminio" if j == 1 else "blu", .02))
    piatta("alimentari · casa", JOSEFINO, -.330, -.640, z, 1.60, .130, pittura("notte", .03), peso=700)
    tubo([(.66, -.600, z + .034), (1.24, -.640, z + .034)], .034, liscio(col("blu"), .12, .9, .02), morbido=False)
    tubo([(.66, -.600, z + .034), (.58, -.594, z + .030)], .016, metallo("ottone", .12), morbido=False)
    tubo([(1.24, -.640, z + .034), (1.40, -.651, z + .034)], .036, liscio(col("carminio"), .12, .9, .02), morbido=False)


costruisci_tutte()
