"""Le insegne di Nardò, seconda parte (ottantasettesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_dottor_orafo")
def f():
    """Gioielleria: la ricetta del dottore. Tre carati dopo i pasti, e la firma che si legge solo dall'orafo."""
    strada((3.2, 1.5))
    sagomato([spostata(rett(2.84, 1.34, .02), .02, -.01, 1.6)], .012, liscio(tinta("#dcd5c2"), .8, .1, .05), .010, .003)
    z = pannello(rett(2.84, 1.34, .02), liscio(tinta("#f8f5ec"), .8, .1, .05), .016, .024, smusso=.002)
    ro, bl = metallo("oro", .14), pittura("blu", .04)
    sagomato([rett(2.84, .050, .004)], .001, ro, z, .0002, 0, .600)
    sagomato([[(x - 1.120, y + .330) for x, y in [(.05, .15), (.05, .05), (.15, .05), (.15, -.05), (.05, -.05), (.05, -.15), (-.05, -.15), (-.05, -.05), (-.15, -.05), (-.15, .05), (-.05, .05), (-.05, .15)]][::-1]], .016, ro, z, .005)
    piatta("Dottor Orafo", LOBSTER, .200, .320, z + .001, 2.10, .330, bl)
    for y in (.070, -.140, -.350):
        sagomato([rett(2.50, .007, .001)], .0008, pittura("ardesia", .1), z, .0002, 0, y)
    piatta("oro · argento", CAVEAT, -.560, .0, z + .001, 1.30, .210, pittura("notte", .03), peso=700, grasso=.004)
    piatta("3 carati dopo i pasti", CAVEAT, -.420, -.225, z + .001, 1.60, .170, pittura("notte", .03), peso=700, grasso=.003)
    tubo([(.50 + .80 * k / 60, -.520 + .09 * math.sin(k * .9) * (1 - k / 75) + .03 * math.sin(k * .37), z + .003) for k in range(61)], .007, liscio(col("notte"), .5, .4, 0))
    oro = metallo("oro", .12)
    sagomato([ovale(.130, .140, 60), ovale(.096, .106, 60)[::-1]], .040, oro, z, .014, .980, -.110)
    sagomato([poligono(8, .084, 22.5)], .060, liscio(tinta("#cfeefa"), .02, 1., 0), z + .006, .026, .980, .060)


@insegna("nardo_novebi")
def f():
    """Abbigliamento: il banco di scuola della nona B, inciso col compasso. Sotto c'è ancora la gomma di Marzullo, che non è mai stato interrogato."""
    strada((3.2, 1.5))
    fe = metallo("ferro", .5, .2, .4)
    for s in (-1, 1):
        tubo([(s * 1.20, -.30, .040), (s * 1.30, -.72, .040)], .030, liscio(col("verde"), .4, .5, .06), morbido=False)
    z = pannello(rett(2.94, 1.14, .06), vero("oak_veneer_01", 1.0, luce=1.0), .070, .014, y=.120, smusso=.014)
    sagomato([rett(1.20, .070, .035)], .003, liscio((.10, .06, .03), .9, 0, 0), z, .0008, -.60, .600)
    sagomato([cerchio(.090, 40)], .003, liscio((.03, .03, .035), .6, .2, 0), z, .0008, 1.260, .560)
    tubo([(-1.10, .604, z + .016), (-.20, .604, z + .016)], .016, liscio(col("giallo"), .2, .8, .03), morbido=False)
    sc = liscio(tinta("#24120a"), .9, 0, 0)
    piatta("NOVEBI", RYE, 0, .250, z + .001, 2.20, .380, sc)
    piatta("moda donna · uomo", JOSEFINO, 0, -.100, z + .001, 1.60, .150, pittura("blu", .1), peso=700)
    r = random.Random(7)
    for t, x, y, g, a in (("W la 3A", -1.10, -.300, 8, .090), ("Anna + Gino", .86, -.310, -6, .100), ("che noia", -.10, -.345, 3, .080)):
        piatta(t, CAVEAT, x, y, z + .001, .56, a, pittura("notte", .15), peso=700, gradi=g)
    for k in range(18):
        x, y = r.uniform(-1.38, 1.38), r.uniform(-.38, .56)
        sagomato([spostata(rett(r.uniform(.08, .24), .004, .001), x, y, r.uniform(-60, 60))], .0006, liscio(tinta("#6b4322"), .9, 0, 0), z, .0002)
    sagomato([verso_su(curva([(1.28, -.28), (1.36, -.24), (1.42, -.30), (1.38, -.38), (1.30, -.36)], True, 5))], .024, liscio(tinta("#f4a3c0"), .3, .6, 0), z, .012)


@insegna("nardo_dunegall")
def f():
    """Pub: l'arpa irlandese, che qui la suona chiunque dopo la terza birra. Mancano due corde, e si sente."""
    strada((3.2, 1.6))
    oro = metallo("oro", .2, .2, .3)
    cx = -.920
    tubo([(cx - .42, .58, .070), (cx - .46, .20, .070), (cx - .46, -.30, .070), (cx - .34, -.68, .070)], .050, oro)
    tubo([(cx - .34, -.68, .070), (cx + .46, .30, .070)], .060, oro, morbido=False)
    tubo([(cx - .42, .58, .070), (cx - .22, .70, .070), (cx + .04, .50, .070), (cx + .26, .36, .070), (cx + .50, .54, .070), (cx + .46, .30, .070)], .050, oro)
    borchia(cx - .42, .60, .080, .075, oro)
    for k in range(9):
        if k in (3, 6):
            continue
        t = (k + 1) / 10
        x = cx - .36 + .78 * t
        y1 = -.68 + .98 * t + .02
        y2 = [.64, .62, .58, .54, .49, .45, .42, .40, .42][k]
        tubo([(x, y1, .075), (x, y2, .075)], .0045, metallo("ottone", .1), morbido=False)
    scritta("Dunegall", ALFA, .580, .180, .012, 1.72, .470, liscio(col("bosco"), .2, .7, .04), d=.042, smusso=.005)
    sul_muro("birre", JOSEFINO, .580, -.240, .70, .210, pittura("bordeaux", .05), peso=700)
    sul_muro("artigianali", JOSEFINO, .580, -.510, 1.24, .210, pittura("bordeaux", .05), peso=700)


@insegna("nardo_martinetto")
def f():
    """Arredamento: il martinetto a pantografo, quello della macchina, che tiene su un divano. Serviva a cercare il telecomando."""
    strada((3.2, 1.6))
    ro, ac = liscio(col("carminio"), .25, .8, .05), metallo("alluminio", .25, .1, .3)
    sagomato([rett(1.40, .070, .02)], .100, ro, .012, .014, 0, -.700)
    P = [(0, -.66), (-.90, -.340), (0, -.02), (.90, -.340)]
    for u, v in zip(P, P[1:] + P[:1]):
        g = math.degrees(math.atan2(v[1] - u[1], v[0] - u[0]))
        sagomato([rett(math.dist(u, v) + .10, .110, .050)], .060, ro, .030, .014, (u[0] + v[0]) / 2, (u[1] + v[1]) / 2, g)
    tubo([(-1.10, -.340, .120), (1.20, -.340, .120)], .026, ac, morbido=False)
    for k in range(30):
        sagomato([rett(.012, .066, .004)], .010, ac, .136, .003, -.80 + .055 * k, -.340, 12)
    for x, y in P:
        sagomato([cerchio(.070, 30)], .120, ac, .020, .010, x, y)
    sagomato([cerchio(.060, 30), cerchio(.034, 30)[::-1]], .030, ac, .105, .008, 1.240, -.340)
    st = liscio(col("petrolio"), .8, .2, .04)
    for s in (-1, 1):
        sagomato([rett(.060, .120, .01)], .060, vero("dark_wood", .4, luce=1.2), .030, .008, s * 1.160, .060)
        pannello(rett(.300, .440, .13), st, .150, .014, x=s * 1.290, y=.300, smusso=.040)
    z = pannello(rett(2.36, .440, .08), st, .110, .016, y=.520, smusso=.034)
    pannello(rett(2.30, .170, .05), liscio(tinta("#12535d"), .8, .2, .04), .150, .014, y=.170, smusso=.040)
    piatta("MARTINETTO", BOWLBY, 0, .530, z + .002, 2.10, .270, pittura("crema", .03))
    piatta("mobili · arredo", JOSEFINO, 0, .165, .166, 1.20, .125, pittura("giallo", .03), peso=700)


@insegna("nardo_riflessi_spenti")
def f():
    """Illuminazione: la candela appena spenta, col filo di fumo. Con la bolletta di adesso, è il modello più venduto."""
    strada((3.2, 1.6))
    cx = -1.060
    ce = liscio(tinta("#f3e8cf"), .35, .6, .02)
    ot = metallo("ottone", .2, .3, .3)
    sagomato([ovale(.400, .090, 60)], .090, ot, .012, .030, cx, -.640)
    sagomato([rett(.260, .130, .03)], .110, ot, .016, .030, cx, -.560)
    sagomato([rett(.200, .640, .04)], .120, ce, .014, .050, cx, -.200)
    for x, y, l in ((-.070, .06, .24), (.030, .07, .34), (.085, .05, .16)):
        sagomato([rett(.050, l, .024)], .040, ce, .110, .016, cx + x, y - l / 2 + .03)
    tubo([(cx, .11, .080), (cx + .010, .19, .085), (cx - .012, .24, .085)], .011, liscio((.06, .05, .05), .9, 0, 0))
    borchia(cx - .012, .245, .088, .014, acceso((1., .30, .06), .8))
    fu = liscio(tinta("#8d8f98"), .9, .05, 0)
    tubo([(cx - .01, .27, .050), (cx + .08, .38, .050), (cx - .06, .50, .050), (cx + .06, .62, .050), (cx + .34, .72, .050), (cx + .80, .68, .050), (cx + 1.30, .735, .050), (cx + 1.90, .68, .050), (cx + 2.46, .73, .050)], .016, fu)
    scritta("Riflessi", PLAYBALL, .440, .340, .012, 1.70, .440, liscio(col("petrolio"), .2, .7, .04), d=.036, grasso=.010, smusso=.003)
    scritta("SPENTI", RIGHTEOUS, .440, -.100, .012, 1.70, .320, liscio(col("ardesia"), .2, .7, .04), d=.036, smusso=.005)
    sul_muro("lampadari · lampade", JOSEFINO, .440, -.500, 1.84, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_pizza_d_autore")
def f():
    """Pizzeria: quattro volte la stessa pizza, in quattro colori, come al museo. All'asta ha fatto sette euro e cinquanta, bibita esclusa."""
    strada((3.2, 1.6))
    Q = (("#f2c230", "#d6336c", "#2b8c8c", "#1f2b5c"), ("#3aa6a0", "#f5e04f", "#d9402f", "#ffffff"), ("#e2457a", "#3f5fc4", "#f6b32b", "#fdf3d8"), ("#7b4fb0", "#f28a2e", "#8ed04f", "#2a1a3c"))
    for k, (f0, c1, c2, c3) in enumerate(Q):
        x = -1.110 + .740 * k
        z = pannello(rett(.720, .960, .005), liscio(tinta(f0), .5, .4, .03), .030, .012, x=x, y=.290, smusso=.004)
        sagomato([verso_su([(x + (.320 + .012 * math.sin(5 * t)) * math.cos(t), .300 + (.320 + .012 * math.cos(6 * t)) * math.sin(t)) for t in [2 * math.pi * j / 60 for j in range(60)]])], .010, liscio(tinta(c1), .5, .4, .02), z, .003)
        sagomato([verso_su([(x + (.262 + .016 * math.sin(7 * t)) * math.cos(t), .300 + (.262 + .016 * math.cos(5 * t)) * math.sin(t)) for t in [2 * math.pi * j / 60 for j in range(60)]])], .004, liscio(tinta(c2), .5, .4, .02), z + .010, .001)
        for a, q in ((20, .15), (95, .17), (165, .14), (235, .17), (305, .15)):
            sagomato([cerchio(.060, 30)], .004, liscio(tinta(c3), .5, .4, .02), z + .014, .001, x + q * math.cos(math.radians(a)), .300 + q * math.sin(math.radians(a)))
        sagomato([goccia(x - .02, .28, .15, .075, 50 + 70 * k)], .004, liscio(tinta(c1), .5, .4, 0), z + .019, .001)
    z = pannello(rett(2.94, .480, .005), liscio(col("bianco"), .6, .3, .04), .034, .012, y=-.480, smusso=.004)
    piatta("PIZZA D'AUTORE", BEBAS, -.0, -.405, z + .001, 2.30, .250, pittura("nero", .03))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.620, z + .001, 2.00, .125, pittura("carminio", .03), peso=700)


@insegna("nardo_sciarm_er")
def f():
    """Parrucchiere: la molletta nera per capelli, lunga tre metri. È quella che hai perso nel 2009, l'abbiamo trovata noi."""
    strada((3.2, 1.0))
    ne = liscio((.05, .045, .055), .12, .9, .02)
    tubo([(1.34, .340, .060), (.60, .400, .060), (-.70, .400, .060), (-1.28, .350, .060), (-1.46, .0, .060), (-1.28, -.350, .060), (-.90, -.400, .060)], .044, ne)
    tubo([(-.90, -.400, .060)] + [(-.90 + .18 * k, -.400 + (.045 if k % 2 else -.045), .060) for k in range(1, 9)] + [(.80, -.400, .060), (1.42, -.380, .060)], .044, ne)
    borchia(1.36, .340, .060, .058, ne)
    borchia(1.42, -.380, .060, .058, ne)
    scritta("Sciarm Er", LOBSTER, .0, .050, .012, 2.00, .400, liscio(col("fucsia"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("taglio · piega", JOSEFINO, .0, -.245, 1.10, .120, pittura("notte", .05), peso=700)


@insegna("nardo_anestesi")
def f():
    """Estetica: la siringa dell'anestesia, caricata a crema rosa. Non si sente niente, tranne il conto."""
    strada((3.2, 1.3))
    ve, ac = liscio(tinta("#e9f4f6"), .05, 1., 0), metallo("alluminio", .12)
    tubo([(1.02, 0, .090), (1.47, 0, .090)], .010, ac, morbido=False)
    sagomato([verso_su([(.78, .110), (1.04, .046), (1.04, -.046), (.78, -.110)])], .090, liscio(col("petrolio"), .2, .8, .03), .040, .024)
    sagomato([rett(.460, .070, .01)], .060, ve, .050, .016, -1.180, 0)
    sagomato([rett(.070, .440, .030)], .100, ve, .030, .024, -1.420, 0)
    sagomato([rett(.070, .860, .030)], .100, ve, .030, .024, -.960, 0)
    z = pannello(rett(1.76, .600, .08), ve, .110, .016, x=-.060, smusso=.040)
    zl = pannello(rett(1.42, .500, .05), liscio(tinta("#f48fb1"), .1, .9, 0), .006, z - .002, x=.090, smusso=.002)
    sagomato([rett(.110, .520, .02)], .012, liscio((.06, .06, .065), .5, .4, 0), z - .002, .003, -.700, 0)
    for k in range(11):
        sagomato([rett(.008, .100 if k % 5 else .160, .002)], .001, pittura("notte", .03), zl, .0002, -.52 + .125 * k, .190 - (.0 if k % 5 else .03))
    piatta("Anestesì", FREDOKA, .090, -.030, zl + .001, 1.26, .280, pittura("bordeaux", .02))
    sul_muro("bellezza · benessere", JOSEFINO, .0, -.510, 1.74, .160, pittura("bordeaux", .05), peso=700)
    borchia(1.48, -.090, .030, .026, liscio(tinta("#f48fb1"), .1, .9, 0))


@insegna("nardo_boccapiena")
def f():
    """Ristorante: il criceto con le guance piene. Ha ordinato ciceri e tria, e la risposta alla domanda arriva fra dieci minuti."""
    strada((3.2, 1.6))
    cx, cy = -.840, -.02
    pe = [granuloso(a, b, 60, .006, .9) for a, b in (((.82, .52, .24), (.70, .40, .16)), ((.97, .91, .80), (.90, .82, .68)))]
    for s in (-1, 1):
        sagomato([ovale(.150, .160, 40)], .060, pe[0], .014, .026, cx + s * .330, cy + .520)
        sagomato([ovale(.090, .100, 40)], .012, liscio(tinta("#eaa3a0"), .6, .3, 0), .072, .004, cx + s * .330, cy + .515)
    sagomato([verso_su(curva([(cx, cy + .62), (cx + .36, cy + .46), (cx + .56, cy + .04), (cx + .60, cy - .30), (cx + .34, cy - .66), (cx, cy - .70), (cx - .34, cy - .66), (cx - .60, cy - .30), (cx - .56, cy + .04), (cx - .36, cy + .46)], True, 7))], .090, pe[0], .016, .050)
    for s in (-1, 1):
        sagomato([ovale(.300, .270, 60)], .070, pe[1], .080 + .001 * s, .055, cx + s * .285, cy - .270)
        borchia(cx + s * .185, cy + .190, .110, .058, liscio((.02, .02, .025), .05, 1., 0))
        sagomato([cerchio(.016, 16)], .002, liscio(col("bianco"), .2, .8, 0), .170, .0005, cx + s * .185 + .02, cy + .215)
        for k in range(3):
            tubo([(cx + s * .26, cy - .16 - .06 * k, .150), (cx + s * .58, cy - .06 - .12 * k, .150)], .004, liscio(col("marrone"), .5, .3, 0), morbido=False)
    sagomato([ovale(.060, .042, 30)], .030, liscio(tinta("#d9696e"), .3, .6, 0), .140, .016, cx, cy - .040)
    for k in range(4):
        tubo([(cx - .05 + .03 * k, cy - .15, .150), (cx - .09 + .05 * k, cy - .28, .175), (cx - .12 + .07 * k + .02 * math.sin(k * 2), cy - .42, .165)], .016, liscio(tinta("#f0d28a"), .4, .5, .01))
    scritta("Bocca", CHANGO, .680, .360, .012, 1.40, .330, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.006)
    scritta("piena", CHANGO, .680, .0, .012, 1.40, .330, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.006)
    sul_muro("ciceri e tria", JOSEFINO, .680, -.350, 1.20, .170, pittura("bosco", .05), peso=700)
    sul_muro("orecchiette", JOSEFINO, .680, -.590, 1.10, .170, pittura("bosco", .05), peso=700)


@insegna("nardo_biga_25")
def f():
    """Pizzeria: la ciotola con la biga che cresce sotto il canovaccio. Venticinque ore di riposo: lavorasse lei così."""
    strada((3.2, 1.6))
    pa = liscio(tinta("#f3e3bf"), .7, .3, .03)
    sagomato([verso_su(curva([(-1.20, -.02), (-1.22, .22), (-.94, .46), (-.56, .52), (-.24, .68), (.24, .70), (.60, .54), (.98, .46), (1.24, .20), (1.20, -.02), (.5, -.10), (-.5, -.10)], True, 9))], .110, pa, .020, .075)
    for x, y, q in ((-.60, .30, .050), (-.10, .50, .070), (.34, .34, .045), (.80, .26, .060), (-.94, .16, .040), (.10, .24, .035)):
        borchia(x, y, .118, q, pa)
    st = stoffa("bianco", .05, .03)
    sagomato([verso_su(curva([(.44, .66), (.98, .58), (1.40, .26), (1.46, -.18), (1.34, -.34), (1.18, -.20), (1.02, -.30), (.88, -.10), (.70, .10), (.52, .30)], True, 7))], .020, st, .170, .008)
    for k in range(3):
        sagomato([spostata(rett((.56, .66, .56)[k], .026, .004), .94 + .070 * k, .30 + .068 * k, -46)], .002, pittura("carminio", .04), .190, .0005)
    a = raccorda([(-1.34, .04), (1.34, .04), (.96, -.70), (-.96, -.70), (-1.34, .04)], .14)[:-1]
    z = pannello(verso_su(a), liscio(tinta("#2f6f8f"), .1, .95, .03), .150, .012, smusso=.050)
    sagomato([rett(2.76, .090, .04)], .172, liscio(col("crema"), .1, .95, .03), .010, .036, 0, .030)
    piatta("BIGA", LILITA, -.300, -.230, z + .002, 1.00, .310, pittura("crema", .03))
    piatta("25", LILITA, .520, -.230, z + .002, .46, .310, pittura("giallo", .03))
    piatta("forno a legna", JOSEFINO, 0, -.540, z + .002, 1.20, .150, pittura("crema", .03), peso=700)


@insegna("nardo_via_sellai")
def f():
    """Boutique: la sella di cuoio, cucita a mano come quando la via era piena di sellai. Il cavallo parcheggia dove può."""
    strada((3.2, 1.6))
    cu, sc = vero("brown_leather", .7, luce=1.15), vero("brown_leather", .5, luce=.6)
    a = curva([(-1.40, .46), (-1.10, .66), (-.62, .42), (-.10, .30), (.50, .36), (.96, .62), (1.34, .74), (1.42, .58), (1.16, .30), (1.06, -.10), (.86, -.46), (.30, -.62), (-.30, -.62), (-.84, -.48), (-1.06, -.12), (-1.20, .22)], True, 9)
    z = pannello(verso_su(a), cu, .120, .012, smusso=.045)
    b = curva([(-.98, .28), (-.50, .16), (.0, .10), (.50, .14), (.98, .32), (.86, -.08), (.68, -.38), (.24, -.50), (-.24, -.50), (-.68, -.40), (-.90, -.06)], True, 9)
    z2 = pannello(verso_su(b), cu, .030, z - .004, smusso=.010)
    cuciti(largo_(verso_su(b), -.030), liscio(col("crema"), .6, .3, 0), z2 + .001, .050, .005)
    for s in (-1, 1):
        tubo([(s * .96, -.34, .130), (s * 1.16, -.50, .120)], .018, sc, morbido=False)
        x = s * 1.240
        tubo([(x - .13, -.70, .100), (x - .12, -.56, .100), (x, -.46, .100), (x + .12, -.56, .100), (x + .13, -.70, .100)], .020, metallo("ottone", .15))
        sagomato([rett(.320, .050, .015)], .050, metallo("ottone", .15), .076, .010, x, -.715)
    for x, y in ((-1.16, .52), (1.20, .60)):
        borchia(x, y, z - .004, .034, metallo("ottone", .15))
    piatta("Via Sellai", LOBSTER, 0, -.060, z2 + .002, 1.50, .320, pittura("crema", .04))
    piatta("moda donna", JOSEFINO, 0, -.350, z2 + .002, .96, .140, pittura("giallo", .04), peso=700)


@insegna("nardo_nonna_pina")
def f():
    """Osteria: la dentiera della nonna nel bicchiere, che ride da sola. Vuol dire che la nonna ha finito di cucinare, e guarda la televisione."""
    strada((3.2, 1.6))
    cx = -.980
    ve = liscio(tinta("#d3edf3"), .03, 1., 0)
    sagomato([verso_su([(cx - .46, .72), (cx + .46, .72), (cx + .36, -.72), (cx - .36, -.72)])], .050, ve, .012, .020)
    sagomato([verso_su([(cx - .425, .44), (cx + .425, .44), (cx + .345, -.66), (cx - .345, -.66)])], .008, liscio(tinta("#9ed7e3"), .03, 1., 0), .060, .002)
    ge, de = liscio(tinta("#e46f7e"), .2, .8, 0), liscio(tinta("#fffdf3"), .1, .9, 0)
    for s in (-1, 1):
        a = curva([(cx - .30, s * .05), (cx - .31, s * .26), (cx - .16, s * .34), (cx + .16, s * .34), (cx + .31, s * .26), (cx + .30, s * .05)], False, 7)
        sagomato([spostata(verso_su([(x - cx, y) for x, y in a]), cx, -.100 + s * .045)], .050, ge, .070, .022)
        for k in range(6):
            x = cx - .245 + .098 * k
            sagomato([rett(.088, .170 if 0 < k < 5 else .140, .034)], .050, de, .084, .020, x, -.100 + s * (.100 - .006 * abs(k - 2.5)))
    for x, y, q in ((-.24, .36, .030), (.20, .32, .022), (.05, .40, .018), (-.10, .28, .014)):
        borchia(cx + x, y, .066, q, ve)
    scritta("Nonna", PACIFICO, .600, .360, .012, 1.50, .440, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    scritta("Pina", PACIFICO, .600, -.110, .012, 1.16, .440, liscio(col("petrolio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("antipasti · primi · dolci", JOSEFINO, .580, -.600, 1.80, .160, pittura("bordeaux", .05), peso=700)


@insegna("nardo_reginetta_3_0")
def f():
    """Pizzeria: la chiavetta USB, con dentro la margherita aggiornata. Si infila nel computer, però poi il computer unge."""
    strada((3.2, 1.3))
    ac = metallo("alluminio", .15, .1, .1)
    sagomato([rett(.560, .620, .02)], .090, ac, .020, .010, 1.180, 0)
    for s in (-1, 1):
        sagomato([rett(.130, .130, .008)], .003, liscio((.04, .04, .045), .9, 0, 0), .109, .0008, 1.220, s * .150)
    cr = granuloso((.86, .60, .30), (.64, .36, .14), 16, .012, .8)
    z = pannello(rett(2.38, 1.16, .20), cr, .120, .012, x=-.270, smusso=.045)
    zs = pannello([(x - .270, y) for x, y in curva([(-1.02, -.36), (-1.04, 0), (-1.00, .38), (-.50, .44), (0, .41), (.50, .45), (1.02, .38), (1.05, 0), (1.01, -.38), (.50, -.43), (0, -.45), (-.50, -.42)], True, 8)], liscio(col("carminio"), .25, .7, .02), .008, z - .002, smusso=.003)
    r = random.Random(5)
    for x, y, q in ((-1.14, .28, .11), (-.72, -.33, .10), (-.10, .33, .11), (.46, -.32, .11), (.56, .28, .09), (-.30, -.35, .08)):
        sagomato([verso_su(curva([(x + q * r.uniform(.8, 1.15) * math.cos(2 * math.pi * j / 9), y + q * .8 * r.uniform(.8, 1.1) * math.sin(2 * math.pi * j / 9)) for j in range(9)], True, 4))], .008, liscio(tinta("#fff8e6"), .3, .6, 0), zs - .001, .003)
    for x, y, g in ((-1.10, -.28, 40), (.12, .34, 160), (.66, -.20, 80)):
        sagomato([goccia(x, y, .18, .090, g)], .006, liscio(col("verde"), .4, .5, 0), zs + .008, .002)
    piatta("REGINETTA", LILITA, -.270, .100, zs + .009, 1.70, .300, pittura("crema", .02))
    piatta("3.0", LILITA, -.820, -.170, zs + .009, None, .200, pittura("giallo", .02))
    piatta("al metro · asporto", JOSEFINO, .020, -.170, zs + .009, 1.14, .130, pittura("crema", .02), peso=700)


@insegna("nardo_piterlandia")
def f():
    """Pizzeria: il cappello verde con la penna rossa, di quello che non voleva crescere. Con l'impasto lievitato bene, non ha avuto scelta."""
    strada((3.2, 1.6))
    fe = granuloso((.16, .45, .21), (.11, .34, .15), 80, .005, .95)
    a = curva([(-1.20, -.20), (-.90, .24), (-.40, .52), (.20, .70), (.50, .66), (.66, .36), (1.00, .02), (1.20, -.24), (.50, -.34), (-.60, -.32)], True, 9)
    sagomato([verso_su(a)], .110, fe, .014, .055)
    sagomato([verso_su(curva([(.10, .68), (.34, .40), (.30, .10), (.40, .10), (.44, .42), (.30, .70)], True, 7))], .010, liscio(tinta("#2c6b35"), .9, .1, 0), .118, .004)
    b = curva([(-1.46, -.24), (-1.20, -.10), (-.40, -.18), (.40, -.18), (1.10, -.12), (1.47, .02), (1.42, -.28), (1.06, -.62), (.40, -.72), (-.50, -.72), (-1.14, -.58)], True, 9)
    z = pannello(verso_su(b), granuloso((.11, .36, .16), (.07, .27, .11), 80, .005, .95), .140, .020, smusso=.040)
    ro = [liscio(tinta(c), .4, .5, .01) for c in ("#cf2f2c", "#b32322")]
    px, py, g = -.66, -.16, 128
    t = math.radians(g)
    n = 26
    for s in (-1, 1):
        p = [(k / n * 1.06, 0) for k in range(n + 1)] + [(k / n * 1.06, s * .150 * math.sin(math.pi * (k / n) ** .8) * (1 if k % 5 else .78)) for k in range(n, -1, -1)]
        sagomato([verso_su([(px + u * math.cos(t) - v * math.sin(t), py + u * math.sin(t) + v * math.cos(t)) for u, v in p])], .014, ro[s > 0], .150, .004)
    tubo([(px - .05 * math.cos(t), py - .05 * math.sin(t), .168), (px + 1.02 * math.cos(t), py + 1.02 * math.sin(t), .168)], .010, liscio(col("crema"), .4, .5, 0), morbido=False)
    piatta("Piterlandia", LOBSTER, .0, -.350, z + .002, 1.90, .290, pittura("crema", .03))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.610, z + .002, 1.60, .120, pittura("limone", .03), peso=700)


@insegna("nardo_enea")
def f():
    """Estetica: il cavallo di Troia, con lo sportellino aperto. Dentro non c'erano i soldati: c'erano sei estetiste con la ceretta."""
    strada((3.2, 1.6))
    le, sc = vero("brown_planks_03", .7, luce=1.2), vero("dark_wood", .5, luce=1.3)
    pannello(rett(2.10, .120, .02), sc, .100, .016, x=-.380, y=-.500, smusso=.010)
    for x in (-1.16, .40):
        sagomato([cerchio(.170, 60)], .060, sc, .110, .012, x, -.560)
        sagomato([cerchio(.110, 50), cerchio(.085, 50)[::-1]], .008, le, .168, .003, x, -.560)
        borchia(x, -.560, .168, .040, metallo("ottone", .2))
    for x in (-1.16, -.86, .06, .36):
        sagomato([rett(.150, .440, .02)], .070, le, .030, .012, x, -.240)
    sagomato([verso_su(raccorda([(.10, .10), (.44, .74), (.60, .74), (.98, .50), (1.02, .36), (.86, .30), (.66, .36), (.52, .0), (.10, .10)], .03)[:-1])], .080, le, .024, .014)
    for k in range(6):
        sagomato([rett(.130, .070, .01)], .100, sc, .018, .010, .06 + .068 * k, .14 + .112 * k, 60)
    sagomato([verso_su([(.44, .70), (.50, .78), (.58, .70)])], .080, le, .026, .008)
    borchia(.700, .560, .100, .030, liscio((.03, .03, .03), .1, .9, 0))
    tubo([(-1.30, .18, .060), (-1.44, .0, .060), (-1.43, -.30, .050)], .040, sc)
    z = pannello(rett(1.90, .580, .10), le, .130, .016, x=-.390, y=.030, smusso=.026)
    piatta("ENEA", ABRIL, -.390, .050, z + .002, 1.40, .360, pittura("crema", .03))
    sul_muro("bellezza", JOSEFINO, 1.040, -.080, .76, .170, pittura("bordeaux", .05), peso=700)
    sul_muro("benessere", JOSEFINO, 1.040, -.300, .80, .170, pittura("bordeaux", .05), peso=700)


@insegna("nardo_breddo_coffee")
def f():
    """Caffè: la fetta di pane che si butta nella tazza, a bomba. Lo spruzzo è compreso, il bagnino no."""
    strada((3.2, 1.6))
    cr, mo = liscio(tinta("#9a5a24"), .5, .5, .04), granuloso((.96, .86, .64), (.88, .74, .48), 30, .005, .9)
    p = raccorda([(-.40, -.52), (-.42, .10), (-.54, .24), (-.44, .48), (0, .54), (.44, .48), (.54, .24), (.42, .10), (.40, -.52), (-.40, -.52)], .09)[:-1]
    z = pannello(spostata(verso_su(p), -.30, .22, 14), cr, .090, .014, smusso=.016)
    pannello(spostata(largo_(verso_su(p), -.055), -.30, .22, 14), mo, .004, z - .001, smusso=.001)
    ca = liscio(tinta("#4a2510"), .08, .97, 0)
    for x, y, l, g in ((-1.00, .0, .44, 118), (-.82, .02, .34, 100), (.40, .02, .46, 62), (.62, .0, .36, 48), (.24, .04, .26, 84), (-1.20, -.02, .28, 140)):
        sagomato([goccia(x, y, l, .120, g)], .050, ca, .110, .022)
    for x, y, q in ((-1.28, .40, .034), (-.92, .60, .026), (.76, .46, .036), (.98, .28, .026), (.50, .64, .022)):
        borchia(x, y, .040, q, ca)
    tubo([(1.10, -.10, .080), (1.40, -.08, .090), (1.42, -.44, .090), (.98, -.52, .080)], .052, liscio(col("petrolio"), .1, .95, .03))
    a = curva([(-1.30, .02), (-1.24, -.34), (-.96, -.66), (-.60, -.74), (.40, -.74), (.76, -.66), (1.06, -.34), (1.12, .02)], False, 8)
    z = pannello(verso_su(a), liscio(col("petrolio"), .1, .95, .03), .160, .016, smusso=.045)
    sagomato([rett(2.44, .050, .024)], .172, liscio(tinta("#12555f"), .1, .95, .03), .014, .018, -.090, .020)
    piatta("BREDDO", TITAN, -.090, -.220, z + .002, 1.60, .270, pittura("crema", .03))
    piatta("& Coffee", LOBSTER, -.090, -.510, z + .002, 1.00, .210, pittura("giallo", .03))
    sul_muro("espressino", JOSEFINO, 1.020, .700, .84, .130, pittura("bordeaux", .05), peso=700)


@insegna("nardo_zacchete")
def f():
    """Ottica: la trappola per topi, con gli occhiali al posto del formaggio. Zacchete, e non li perdi più."""
    strada((3.2, 1.5))
    le, fe = vero("stained_pine", .8, luce=1.2), metallo("alluminio", .18, .1, .3)
    z = pannello(rett(2.92, 1.36, .03), le, .080, .012, smusso=.014)
    tubo([(-.32, .56, z + .030), (-1.20, .56, z + .050), (-1.32, .46, z + .050), (-1.32, -.46, z + .050), (-1.20, -.56, z + .050), (-.32, -.56, z + .030)], .024, fe, morbido=False)
    for s in (-1, 1):
        for k in range(9):
            tubo([(-.32 + .052 * math.cos(t), s * (.20 + .042 * k), z + .034 + .046 * math.sin(t)) for t in [2 * math.pi * j / 12 for j in range(12)]], .015, fe, True)
    sagomato([rett(.060, 1.24, .02)], .030, fe, z + .016, .010, -.32, 0)
    oc = liscio(col("carminio"), .15, .9, .02)
    for s in (-1, 1):
        sagomato([[(-.84 + x, s * .215 + y) for x, y in ovale(.150, .185, 50)], [(-.84 + x, s * .215 + y) for x, y in ovale(.112, .147, 50)][::-1]], .036, oc, z + .006, .010)
        sagomato([ovale(.115, .150, 50)], .004, liscio(tinta("#bfe6f2"), .03, 1., 0), z + .016, .001, -.84, s * .215)
        tubo([(-.96, s * .32, z + .030), (-1.10, s * .37, z + .035)], .016, oc, morbido=False)
    tubo([(-.80, -.04, z + .030), (-.77, 0, z + .034), (-.80, .04, z + .030)], .018, oc)
    piatta("Zacchete!", LILITA, .600, .170, z + .002, 1.56, .360, pittura("crema", .04))
    piatta("occhiali · lenti", JOSEFINO, .600, -.240, z + .002, 1.40, .170, pittura("giallo", .04), peso=700)


@insegna("nardo_osamma")
def f():
    """Bar: il ramo d'ulivo benedetto, quello della Domenica delle Palme. Resta dietro al quadro fino all'anno dopo, come certi clienti al banco."""
    strada((3.2, 1.6))
    le = vero("rough_wood", .4, luce=.8)
    c = curva([(-1.46, -.20), (-1.10, .24), (-.50, .52), (.20, .60), (.90, .50), (1.44, .26)], False, 10)
    tubo([(x, y, .070) for x, y in c], .024, le)
    fo = [liscio(tinta(q), .4, .5, .03) for q in ("#5c7a44", "#7c9a63", "#a9bb94")]
    n = 0
    for k in range(3, len(c) - 1, 2):
        x, y = c[k]
        dx, dy = c[k + 1][0] - c[k - 1][0], c[k + 1][1] - c[k - 1][1]
        g = math.degrees(math.atan2(dy, dx))
        for s in (-1, 1):
            l = .27 if s > 0 else .30
            if y + l * math.sin(math.radians(g + s * 46)) > .74:
                l = .20
            if abs(x + l * math.cos(math.radians(g + s * 46))) < 1.47:
                sagomato([goccia(x, y, l, .080, g + s * 46)], .012, fo[n % 3], .050 + .002 * (n % 7), .004)
            n += 1
    for x, y in ((-.84, .28), (-.14, .40), (.46, .42), (1.02, .32), (-1.16, .04)):
        sagomato([ovale(.050, .070, 30)], .060, liscio(tinta("#3a2a3f"), .15, .85, .02), .060, .034, x, y)
    for s in (-1, 1):
        sagomato([goccia(-1.30, -.02, .36, .130, 250 + s * 24)], .014, liscio(col("carminio"), .4, .5, .02), .084 + .002 * s, .005)
    borchia(-1.30, -.02, .090, .045, liscio(col("carminio"), .4, .5, .02))
    scritta("OSANNA", YESEVA, .120, -.060, .012, 2.10, .400, liscio(col("bordeaux"), .2, .7, .04), d=.042, smusso=.006)
    sul_muro("caffè · aperitivi", JOSEFINO, .120, -.500, 1.60, .200, pittura("bosco", .05), peso=700)


@insegna("nardo_viavai_griffe")
def f():
    """Abbigliamento: la porta girevole dell'albergo. Si entra con la tuta, si esce con la giacca, e qualcuno gira ancora."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .18, .2, .2)
    ve = [liscio(tinta(c), .04, 1., 0) for c in ("#bfe0e6", "#a3cfd8", "#d8eef1")]
    for s in (-1, 1):
        sagomato([rett(.400, 1.02, .01)], .060, ve[1], .012, .006, s * 1.200, -.190)
        for x in (1.000, 1.420):
            sagomato([rett(.060, 1.06, .01)], .110, ot, .012, .012, s * x, -.190)
    for x0, x1, k in ((-.96, -.50, 0), (-.50, .02, 2), (.02, .56, 1), (.56, .96, 0)):
        sagomato([rett(x1 - x0 - .01, .98, .004)], .030 + .015 * (k > 0), ve[k], .012, .004, (x0 + x1) / 2, -.200)
    for x, d in ((-.50, .070), (.02, .130), (.56, .070)):
        sagomato([rett(.050, 1.00, .01)], d, ot, .012, .012, x, -.195)
    for x in (-.28, .30):
        sagomato([rett(.300, .050, .02)], .060, ot, .040, .012, x, -.220)
    for x, m, g in ((-.74, "carminio", 0), (.76, "blu", 0)):
        sagomato([cerchio(.085, 30)], .010, liscio(tinta("#caa07c"), .6, .3, 0), .044, .003, x, .100)
        sc = liscio(col("notte"), .6, .3, .02)
        tubo([(x - .05, -.28, .050), (x - .12, -.66, .050)], .042, sc, morbido=False)
        tubo([(x + .05, -.28, .050), (x + .08, -.48, .050), (x + .16, -.64, .050)], .042, sc, morbido=False)
        sagomato([rett(.220, .360, .07)], .030, liscio(col(m), .6, .3, .02), .060, .014, x, -.160)
        tubo([(x - .11, -.05, .085), (x - .17, -.20, .090), (x - .10, -.30, .095)], .032, liscio(col(m), .6, .3, .02), morbido=False)
        tubo([(x + .11, -.05, .085), (x + .17, -.18, .090), (x + .21, -.28, .095)], .032, liscio(col(m), .6, .3, .02), morbido=False)
    sagomato([rett(2.94, .070, .01)], .120, liscio(tinta("#6c6a68"), .7, .2, .05), .012, .012, 0, -.725)
    z = pannello(rett(2.94, .470, .04), liscio(col("notte"), .15, .85, .04), .150, .012, y=.520, smusso=.030)
    piatta("Viavai GRIFFE", ABRIL, 0, .580, z + .002, 2.30, .240, pittura("giallo", .03))
    piatta("moda · accessori", JOSEFINO, 0, .365, z + .002, 1.20, .105, pittura("crema", .03), peso=700)


@insegna("nardo_carino")
def f():
    """Tipografia: il torchio, con la vite e la stanga. Si tira una volta, e il manifesto viene carino. Alla seconda viene storto."""
    strada((3.2, 1.6))
    le, fe = vero("dark_wood", .8, luce=1.4), metallo("ferro", .4, .2, .4)
    for s in (-1, 1):
        pannello(rett(.170, 1.46, .02), le, .110, .012, x=s * 1.240, y=0, smusso=.014)
    pannello(rett(2.66, .200, .02), le, .130, .014, y=.630, smusso=.016)
    pannello(rett(2.80, .130, .02), le, .130, .014, y=-.660, smusso=.014)
    sagomato([rett(.140, .300, .01)], .110, fe, .030, .020, 0, .420)
    for k in range(6):
        sagomato([rett(.180, .020, .008)], .124, fe, .030, .006, 0, .53 - .045 * k, 9)
    tubo([(-.05, .330, .150), (.90, .400, .160)], .030, le, morbido=False)
    borchia(.92, .402, .160, .052, fe)
    pannello(rett(2.10, .130, .02), le, .120, .014, y=.220, smusso=.014)
    z = pannello(rett(2.16, .720, .01), liscio(tinta("#f7f1e0"), .8, .1, .05), .010, .060, y=-.220, smusso=.002)
    piatta("CARINO", ALFA, 0, -.110, z + .001, 1.76, .290, pittura("carminio", .10))
    sagomato([rett(1.76, .012, .002)], .001, pittura("nero", .05), z, .0002, 0, -.290)
    piatta("stampe · biglietti · manifesti", PLAYFAIR, 0, -.400, z + .001, 1.90, .130, pittura("nero", .05), peso=900)


costruisci_tutte()
