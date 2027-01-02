"""Le insegne di Aradeo rifatte, prima parte (settantaseiesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("aradeo_kiarissima")
def f():
    """Estetica: la conchiglia aperta con la perla dentro, e la perla è quella che ha fatto la pulizia del viso."""
    strada((3.2, 1.6))
    sm = liscio(tinta("#f3c9cf"), .12, .9, .02)
    n = 11
    for k in range(n):
        t = math.radians(168 - 156 * k / (n - 1))
        l = .84 + .46 * abs(math.cos(t)) ** 1.5
        sagomato([ovale(l / 2, .155, 50)], .050 + .002 * (k % 2), sm if k % 2 else liscio(tinta("#f9dfe0"), .12, .9, .02), .012 + .003 * abs(k - 5), .024, l / 2 * math.cos(t), -.12 + l / 2 * math.sin(t), math.degrees(t))
    sagomato([cerchio(.270, 50)], .066, sm, .012, .010, 0, .060)
    z = pannello(verso_su(curva([(-1.36, -.06), (-.70, -.02), (0, .02), (.70, -.02), (1.36, -.06), (1.10, -.46), (.50, -.70), (-.50, -.70), (-1.10, -.46)], True, 8)), liscio(tinta("#e59aa8"), .12, .9, .02), .120, .012, smusso=.044)
    tornito([(0, 0), (.13, .01), (.170, .07), (.150, .15), (.08, .20), (0, .22)], liscio(col("bianco"), .04, 1., 0), 0, .130, .060, "Z", 50)
    piatta("Kiarissima", PLAYBALL, 0, -.245, z, 1.80, .300, pittura("bordeaux", .03), grasso=.010)
    piatta("bellezza · benessere", JOSEFINO, 0, -.545, z, 1.10, .105, pittura("bordeaux", .03), peso=700)


@insegna("aradeo_brindisino")
def f():
    """Gioielleria: la piramide di coppe delle feste. In cima, al posto della ciliegina, un brillante."""
    strada((3.2, 1.6))
    ve = liscio((.86, .93, .95), .03, 1., 0)
    oro = liscio((.95, .68, .18), .05, .9, 0)
    for j, n in enumerate((4, 3, 2)):
        y = -.060 + .250 * j
        for i in range(n):
            x = (i - (n - 1) / 2) * .400
            sagomato([verso_su(curva([(x - .185, y + .190), (x - .165, y + .100), (x - .08, y + .060), (x + .08, y + .060), (x + .165, y + .100), (x + .185, y + .190)], False, 4))], .070, ve, .014 + .002 * (i % 2), .016)
            sagomato([verso_su(curva([(x - .165, y + .160), (x - .140, y + .105), (x - .07, y + .078), (x + .07, y + .078), (x + .140, y + .105), (x + .165, y + .160)], False, 4))], .004, oro, .084 + .002 * (i % 2), .001)
            sagomato([rett(.022, .080, .004)], .030, ve, .030, .008, x, y + .030)
            sagomato([rett(.170, .018, .008)], .060, ve, .018, .006, x, y - .012)
    di = liscio((.72, .90, .98), .02, 1., 0)
    sagomato([verso_su([(-.150, .680), (-.090, .740), (.090, .740), (.150, .680), (0, .570)])], .060, di, .030, .018)
    z = pannello(nastro(2.90, .400, .14, .0), liscio(col("bordeaux"), .2, .7, .04), .040, .012, y=-.290, orlo=metallo("oro", .16), largo=.014, smusso=.006)
    piatta("Brindisino", OLEO, 0, -.285, z, 1.80, .290, pittura("crema", .03))
    sul_muro("gioielli · orologi", JOSEFINO, 0, -.630, 1.70, .150, pittura("bordeaux", .05), peso=700)
    for s in (-1, 1):
        for x, y, q in ((.98, .34, .030), (1.12, .52, .020), (1.24, .22, .024), (.90, .60, .016), (1.34, .42, .034)):
            borchia(s * x, y, .012, q, oro)


@insegna("aradeo_vetrina_dei_sonni")
def f():
    """Abbigliamento: il berretto da notte, lungo tre metri, col pompon. Dorme da quando hanno aperto."""
    strada((3.2, 1.6))
    a = verso_su(curva([(-1.20, -.50), (-1.22, .10), (-.96, .50), (-.50, .66), (.10, .62), (.66, .40), (1.06, .06), (1.24, -.26), (1.08, -.30), (.84, -.14), (.62, -.16), (.56, -.50)], False, 8))
    st = stoffa("blu", .08, .03)
    z = pannello(a, st, .100, .012, smusso=.050)
    for x, y, q in ((-.90, .36, .034), (-.20, .52, .030), (.34, .42, .036), (.78, .16, .030), (-1.04, .02, .028), (.40, -.10, .028), (.98, -.06, .024)):
        sagomato([verso_su([(x + (q if j % 2 == 0 else q * .42) * math.cos(math.radians(90 + 36 * j)), y + (q if j % 2 == 0 else q * .42) * math.sin(math.radians(90 + 36 * j))) for j in range(10)])], .001, pittura("giallo", .03), z, .0001)
    bo = granuloso((.93, .91, .87), (.80, .77, .72), 40, .016, .95)
    sagomato([rett(2.00, .270, .13)], .140, bo, .012, .060, -.330, -.490)
    tornito([(0, 0), (.14, .0), (.18, .06), (.15, .14), (0, .18)], bo, 1.270, -.370, .010, "Z", 40)
    piatta("Vetrina", LOBSTER, -.420, .260, z, .98, .270, pittura("crema", .03))
    piatta("dei Sonni", LOBSTER, -.300, -.090, z, 1.24, .290, pittura("giallo", .03))
    piatta("moda donna · uomo", JOSEFINO, -.330, -.490, .1525, 1.40, .120, pittura("blu", .03), peso=700)
    for x, y, h in ((.92, .48, .15), (1.12, .58, .19), (1.34, .66, .11)):
        scritta("z", LOBSTER, x, y, .012, None, h, liscio(col("viola"), .3, .5, .04), d=.022, smusso=.003)


@insegna("aradeo_l_erba_del_vicino")
def f():
    """Giocattoli: la staccionata, e dietro l'erba del vicino, che è più alta. Pure la palla sta di là."""
    strada((3.2, 1.6))
    r = random.Random(9)
    ve = [liscio(c, .5, .3, .03) for c in ((.07, .36, .06), (.12, .46, .09), (.05, .27, .05))]
    for k in range(210):
        x = r.uniform(-1.36, 1.36)
        l = r.uniform(.30, .46) if x > 0 else r.uniform(.05, .13)
        m = ve[k % 3] if x > 0 else liscio(((.62, .50, .20), (.72, .60, .28), (.52, .42, .18))[k % 3], .7, .1, .05)
        sagomato([goccia(x, .30, l, .040, 90 + r.uniform(-16, 16))], .008, m, .012 + .0002 * k, .002)
    tornito([(0, 0), (.13, .01), (.17, .08), (.13, .16), (0, .20)], liscio(col("carminio"), .1, .9, .02), .800, .560, .016, "Z", 50)
    bi = vero("coated_pine_02", .9, tinge=(.95, .94, .90), forza=.5, luce=1.5)
    for k in range(11):
        x = -1.360 + .272 * k
        sagomato([verso_su([(x - .085, -.72), (x + .085, -.72), (x + .085, .34), (x, .46), (x - .085, .34)])], .030, bi, .060, .008)
    z = pannello(rett(2.94, .340, .01), bi, .030, .092, y=.090, smusso=.006)
    z2 = pannello(rett(2.94, .230, .01), bi, .030, .092, y=-.430, smusso=.006)
    piatta("L'Erba del Vicino", LILITA, 0, .095, z, 2.50, .250, pittura("bosco", .04))
    piatta("giochi · giocattoli", LILITA, 0, -.430, z2, 1.60, .150, pittura("carminio", .04))


@insegna("aradeo_oro_zecchino")
def f():
    """Gioielleria: la bacinella del cercatore d'oro, con le pepite rimaste sul fondo. L'acqua era del Canale Asso."""
    strada((3.2, 1.6))
    fe = metallo("ferro", .25, .25, .4)
    sagomato([ovale(1.46, .74, 110)], .050, fe, .012, .024)
    sagomato([ovale(1.40, .69, 110), ovale(1.33, .64, 110)[::-1]], .026, metallo("ottone", .25, .2, .3), .058, .010)
    z = pannello(ovale(1.33, .64, 110), liscio((.10, .22, .25), .06, 1., .02), .004, .060, smusso=.001)
    oro = metallo("oro", .12, .1, .2)
    r = random.Random(13)
    for k in range(120):
        t = r.uniform(3.5, 5.95)
        q = r.uniform(.66, .95)
        x, y = 1.30 * q * math.cos(t), .61 * q * math.sin(t)
        if y > -.33:
            continue
        sagomato([poligono(r.choice((5, 6, 7)), r.uniform(.014, .046), r.uniform(0, 70))], .018 + .0003 * k, oro, z - .002, .006, x, y)
    for k in range(60):
        t = r.uniform(0, 6.28)
        q = r.uniform(.74, .96)
        borchia(1.30 * q * math.cos(t), .61 * q * math.sin(t), z, r.uniform(.005, .012), oro)
    scritta("Oro Zecchino", ABRIL, 0, .170, z, 2.06, .320, oro, d=.026, smusso=.006)
    piatta("gioielli · orologi", JOSEFINO, 0, -.135, z + .0005, 1.40, .140, pittura("crema", .03), peso=700)


@insegna("aradeo_artigiano_e_mezzo")
def f():
    """Abbigliamento: un bottone e mezzo. L'altra metà la stanno ancora facendo."""
    strada((3.2, 1.6))
    for cx, c, met in ((-.740, "petrolio", False), (.790, "carminio", True)):
        m = liscio(col(c), .12, .9, .03)
        a = [(x + cx, y) for x, y in cerchio(.700, 100)]
        b = [(x + cx, y) for x, y in cerchio(.590, 100)]
        if met:
            zig = [(cx + .22 + (.05 if j % 2 else -.05), -.66 + 1.32 * j / 10) for j in range(1, 10)]
            a = [p for p in a if p[0] < cx + .22]
            b = [p for p in b if p[0] < cx + .15]
            a = sorted(a, key=lambda p: math.atan2(p[1], p[0] - cx) % (2 * math.pi)) + zig
            b = sorted(b, key=lambda p: math.atan2(p[1], p[0] - cx) % (2 * math.pi)) + [(px - .07, py * .82) for px, py in zig]
        sagomato([verso_su(a)], .110, m, .012, .036)
        z = pannello(verso_su(b), liscio(tuple(v * .78 for v in col(c)), .15, .8, .03), .004, .1205, smusso=.001)
        for dx, dy in ((-.11, .36), (.11, .36)):
            sagomato([cerchio(.052, 24)], .003, liscio((.02, .02, .02), .8, 0, 0), z, .0006, cx + dx, dy)
        tubo([(cx - .11, .36, z + .006), (cx, .38, z + .040), (cx + .11, .36, z + .006)], .016, corda_((.95, .93, .86)))
        if not met:
            piatta("Artigiano", OLEO, cx, .010, z, 1.06, .270, pittura("crema", .03))
            piatta("abiti · maglie", JOSEFINO, cx, -.260, z, .76, .110, pittura("giallo", .03), peso=700)
        else:
            piatta("e Mezzo", OLEO, cx - .190, .010, z, .68, .260, pittura("crema", .03))
            piatta("jeans", JOSEFINO, cx - .190, -.260, z, .32, .110, pittura("giallo", .03), peso=700)
    ga = pittura("bianco", .05)
    for k in range(7):
        t = math.radians(-54 + 18 * k)
        sagomato([rett(.110, .016, .004)], .003, ga, .010, .0005, .790 + .66 * math.cos(t), .66 * math.sin(t), math.degrees(t) + 90)


@insegna("aradeo_mente_locale")
def f():
    """Copisteria: il fazzoletto col nodo, per ricordarsi le fotocopie. Ma quali, le fotocopie?"""
    strada((3.2, 1.6))
    st = stoffa("bianco", .07, .02)
    az = pittura("blu", .05)
    a = verso_su(curva([(-1.00, .60), (-.40, .64), (.30, .58), (.96, .62), (1.30, .30), (1.42, -.10), (1.30, -.50), (.60, -.60), (-.20, -.56), (-.96, -.62), (-1.10, -.20), (-1.04, .20)], True, 7))
    z = pannello(a, st, .040, .012, smusso=.016)
    for d, w in ((-.060, .016), (-.096, .006)):
        sagomato([largo_(a, d), largo_(a, d - w)[::-1]], .0008, az, z, .0001)
    for s in (-1, 1):
        sagomato([verso_su(curva([(-.98, .44), (-1.30, .62 if s > 0 else .30), (-1.47, .70 if s > 0 else .14), (-1.40, .46 if s > 0 else -.06), (-1.20, .36), (-1.00, .34)], True, 6))], .050, st, .040 + .004 * s, .022)
    tornito([(0, 0), (.13, .01), (.170, .07), (.14, .14), (0, .18)], st, -1.060, .400, .030, "Z", 40)
    tubo([(-1.18, .52, .130), (-1.04, .47, .235), (-.94, .30, .140)], .020, stoffa("tortora", .07, .02))
    piatta("Mente Locale", LOBSTER, .170, .130, z + .0005, 2.02, .360, pittura("blu", .03))
    piatta("stampe · fotocopie", JOSEFINO, .170, -.250, z + .0005, 1.60, .150, pittura("carminio", .03), peso=700)


@insegna("aradeo_fa_azzurro")
def f():
    """Regali: il carillon a manovella, azzurro. Suona una nota sola, però la suona benissimo."""
    strada((3.2, 1.55))
    az, ot = liscio(col("azzurro"), .15, .8, .04), metallo("ottone", .14, .1, .2)
    z = pannello(rett(2.50, .760, .05), az, .130, .012, x=-.200, y=-.300, smusso=.024)
    sagomato([rett(2.60, .060, .02)], .145, ot, .012, .010, -.200, -.690)
    tubo([(1.04, -.30, .080), (1.24, -.30, .080)], .026, ot, morbido=False)
    tubo([(1.24, -.30, .080), (1.24, .06, .080)], .026, ot, morbido=False)
    tornito([(0, 0), (.07, .0), (.10, .05), (.07, .12), (0, .14)], liscio(col("carminio"), .1, .9, .02), 1.270, .110, .050, "Z", 30)
    sagomato([rett(1.86, .250, .125)], .120, ot, .012, .060, -.260, .260)
    r = random.Random(4)
    for k in range(60):
        borchia(-1.10 + 1.68 * r.random(), .165 + .19 * r.random(), .118, .012, metallo("alluminio", .1))
    for k in range(30):
        x = -1.150 + .0615 * k
        sagomato([rett(.046, .110, .006)], .030, metallo("alluminio", .12), .060, .006, x, .110)
    piatta("Fa Azzurro", LECKERLI, -.200, -.215, z, 1.90, .330, pittura("crema", .03))
    piatta("idee regalo", JOSEFINO, -.200, -.500, z, 1.00, .140, pittura("notte", .03), peso=700)
    for x, y, c in ((-1.20, .56, "blu"), (.90, .46, "azzurro"), (1.28, .52, "blu")):
        m = liscio(col(c), .2, .7, .03)
        sagomato([ovale(.070, .052, 24)], .030, m, .012, .010, x, y, 22)
        sagomato([rett(.022, .210, .005)], .024, m, .014, .006, x + .056, y + .110)


@insegna("aradeo_il_troiano")
def f():
    """Macelleria: la lancia del guerriero, che strada facendo ha infilzato le bombette. Lo scudo fa da piatto."""
    strada((3.2, 1.55))
    le, br = vero("oak_veneer_01", .6, forza=.4, luce=1.1), metallo("ottone", .18, .3, .35)
    tubo([(-1.40, 0, .060), (1.16, 0, .060)], .030, le, morbido=False)
    sagomato([verso_su([(1.12, .06), (1.22, .15), (1.47, 0), (1.22, -.15), (1.12, -.06)])], .040, metallo("alluminio", .1), .044, .016)
    ca = [granuloso(c, tuple(v * .6 for v in c), 15, .012, .5) for c in ((.48, .20, .10), (.58, .28, .14))]
    for s in (-1, 1):
        for k in range(2):
            sagomato([rett(.190, .300, .09)], .130, ca[k], .012, .056, s * (.840 + .210 * k), 0)
        sagomato([rett(.030, .250, .01)], .100, liscio(col("verde"), .4, .4, .03), .020, .006, s * .945, 0)
    sagomato([cerchio(.735, 100)], .140, br, .012, .030)
    z = pannello(cerchio(.620, 90), liscio(col("carminio"), .2, .7, .05), .006, .149, smusso=.002)
    n = 36
    for k in range(n):
        t = 2 * math.pi * k / n
        borchia(.678 * math.cos(t), .678 * math.sin(t), .150, .020, br)
    figura_("bull-horns", 0, .360, z, .460, pittura("crema", .03))
    piatta("Il Troiano", CINZEL, 0, .060, z, 1.08, .230, pittura("crema", .03), peso=900)
    piatta("bombette", JOSEFINO, 0, -.200, z, .74, .140, pittura("giallo", .03), peso=700)
    piatta("salsiccia", JOSEFINO, 0, -.390, z, .58, .130, pittura("giallo", .03), peso=700)


@insegna("aradeo_al_percorso")
def f():
    """Caffè: il gioco dell'oca. Casella diciannove: fermo un giro a prendere il caffè."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, 1.48, .05), liscio(col("crema"), .4, .4, .05), .024, .010, orlo=vero("dark_wood", .5, luce=1.5), largo=.030, smusso=.006)
    co = ("carminio", "giallo", "petrolio", "arancio", "verde")
    q = .262
    P = [(-1.300 + q * k, .590) for k in range(11)] + [(1.320, .590 - .2360 * k) for k in range(1, 6)] + [(1.320 - q * k, -.590) for k in range(1, 11)] + [(-1.300, -.590 + .2360 * k) for k in range(1, 4)]
    for k, (x, y) in enumerate(P):
        h = .220
        sagomato([rett(q - .014, h, .020)], .008, liscio(col(co[k % 5]), .3, .6, .04), z, .002, x, y)
        t = "CAFFÈ" if k == 18 else str(k + 1)
        piatta(t, LILITA, x, y, z + .0085, .18 if k == 18 else (.07 if k < 9 else .13), .060 if k == 18 else .110, pittura("bordeaux" if co[k % 5] in ("giallo", "arancio") else "crema", .02))
    piatta("Al Percorso", LILITA, .040, .130, z, 2.00, .330, pittura("carminio", .03))
    piatta("espressino · cornetti", JOSEFINO, .040, -.220, z, 1.70, .150, pittura("petrolio", .03), peso=700)
    for x, y, c in ((-1.300, .610, "blu"), (-.250, .610, "carminio")):
        tornito([(0, 0), (.070, .0), (.066, .02), (.034, .07), (.030, .10), (.046, .13), (.030, .17), (0, .18)], liscio(col(c), .1, .9, .02), x, y, z + .008, "Z", 26)


@insegna("aradeo_cocco_locco")
def f():
    """Caffè: dieci mezzi cocchi in fila, una lettera per ciascuno. Uno ha già preso la via del mare."""
    strada((3.2, 1.6))
    gu = granuloso((.28, .15, .07), (.14, .07, .03), 26, .016, .9)
    bi = liscio((.96, .95, .90), .2, .7, .02)
    for j, t in enumerate(("COCCO", "LOCCO")):
        for k, c in enumerate(t):
            x, y = -1.120 + .560 * k, .420 - .580 * j
            if j == 1 and k == 4:
                x, y = 1.190, -.230
            g = ((-6, 5, -3, 7, -5), (4, -6, 5, -4, 24))[j][k]
            sagomato([cerchio(.268, 50)], .120, gu, .012, .050, x, y)
            sagomato([cerchio(.226, 50)], .010, bi, .124, .004, x, y)
            sagomato([cerchio(.172, 44)], .002, liscio((.84, .86, .84), .1, .9, 0), .1335, .0005, x, y)
            piatta(c, CHANGO, x, y, .1358, .24, .220, pittura("carminio" if j == 0 else "bosco", .03), gradi=g)
    sul_muro("espressino · cornetti", JOSEFINO, -.140, -.630, 2.00, .150, pittura("bordeaux", .05), peso=700)


@insegna("aradeo_minerva")
def f():
    """Macelleria: la bustina dei minerva, aperta. Per accendere la brace ne basta uno, per il resto ci pensano loro."""
    strada((3.2, 1.6))
    ca = liscio(col("bordeaux"), .3, .6, .05)
    sagomato([rett(2.80, .900, .02)], .016, liscio(col("crema"), .6, .2, .04), .010, .003, 0, .250)
    le = vero("oak_veneer_01", .4, forza=.3, luce=1.5)
    for j in range(2):
        for k in range(19):
            x = -1.270 + .1400 * k + .070 * j
            if x > 1.30 or (j == 1 and k == 13):
                continue
            h = .55 if j == 0 else .44
            sagomato([rett(.068, h + .30, .004)], .012, le, .030 + .020 * j, .003, x, h / 2 - .10)
            sagomato([ovale(.046, .066, 20)], .030, liscio(col("carminio"), .45, .4, .02), .026 + .020 * j, .012, x, h + .070)
    z = pannello(rett(2.94, .820, .02), ca, .040, .074, y=-.330, smusso=.006)
    sagomato([rett(2.94, .100, .003)], .002, granuloso((.17, .11, .09), (.10, .06, .05), 90, .002, .95), z, .0005, 0, -.650)
    sagomato([rett(.260, .030, .008)], .012, metallo("alluminio", .1), z, .003, .190, -.570)
    figura_("owl", -1.160, -.250, z, .380, pittura("giallo", .03))
    piatta("Minerva", CINZEL, .190, -.160, z, 1.90, .290, pittura("crema", .03), peso=900)
    piatta("bombette · salsiccia", JOSEFINO, .190, -.440, z, 1.60, .135, pittura("giallo", .03), peso=700)


@insegna("aradeo_palazzo_magro")
def f():
    """Ristorante: il citofono del palazzo più stretto di Aradeo: tanti campanelli, e a tavola risponde uno."""
    strada((3.2, 1.45))
    ot = metallo("ottone", .18, .25, .3)
    z = pannello(rett(2.94, 1.32, .06), ot, .050, .012, smusso=.016)
    for x in (-1.39, 1.39):
        for y in (-.58, .58):
            bullone(x, y, z, .030, ot)
    sagomato([rett(.560, .920, .04)], .004, liscio((.05, .045, .04), .5, .3, .03), z - .002, .001, -1.030, 0)
    for k in range(9):
        sagomato([rett(.440, .034, .012)], .004, liscio((.012, .012, .012), .8, 0, 0), z + .002, .0008, -1.030, .360 - .090 * k)
    zt = pannello(rett(1.90, .540, .03), liscio(col("crema"), .2, .7, .03), .006, z, x=.290, y=.280, orlo=metallo("ottone", .1), largo=.016, smusso=.002)
    piatta("Palazzo Magro", OSWALD, .290, .290, zt, 1.64, .300, pittura("bordeaux", .03), peso=700)
    for j, t in enumerate(("cucina salentina", "chi la dura la digerisce")):
        y = -.160 - .260 * j
        zr = pannello(rett(1.50, .190, .02), liscio(col("crema"), .2, .7, .03), .004, z, x=.090, y=y, smusso=.001)
        piatta(t, JOSEFINO, .090, y, zr, 1.10 if j == 0 else 1.34, .120 if j == 0 else .105, pittura("notte", .03), peso=700)
        sagomato([cerchio(.088, 40)], .020, metallo("alluminio", .12), z, .008, 1.090, y)
        sagomato([cerchio(.056, 30)], .016, liscio(col("carminio" if j == 0 else "bianco"), .1, .9, .02), z + .018, .007, 1.090, y)


costruisci_tutte()
