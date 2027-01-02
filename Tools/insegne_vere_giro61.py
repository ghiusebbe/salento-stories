"""Le insegne di Casarano rifatte, terza parte (sessantunesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("casarano_belle_parti")
def f():
    """Colori: il pennello largo da muro, coricato, che ha appena tirato la riga di vernice col nome."""
    strada((3.2, 1.35))
    r = random.Random(5)
    bor = [(1.00, -.36), (1.00, .36), (-1.30, .35)] + [(-1.46 + r.uniform(0, .20), .33 - .073 * k) for k in range(10)] + [(-1.30, -.35)]
    z = pannello(verso_su(bor), liscio(col("fucsia"), .15, .9, .03), .012, .010, smusso=.006)
    for k in range(12):
        y = -.32 + .058 * k
        scatola(r.uniform(.8, 1.6), .006, .0006, liscio(tuple(v * .8 for v in col("fucsia")), .2, .8, 0), r.uniform(-.7, .2), y, z, 0)
    for k in range(34):
        y = -.37 + .0224 * k
        tubo([(.98, y, .050), (.72 + r.uniform(-.03, .03), y * 1.02, .034)], .012, liscio((.55 + r.uniform(-.1, .1), .40, .22), .7, .2, .1) if k % 3 else liscio(col("fucsia"), .2, .8, 0))
    scatola(.200, .840, .080, metallo("alluminio", .25, .2, .3), 1.060, 0, .020, .010)
    sagomato([verso_su(curva([(1.14, .40), (1.20, .16), (1.48, .12), (1.48, -.12), (1.20, -.16), (1.14, -.40)], True, 6))], .050, pittura("giallo", .1, lucido=.5), .030, .018)
    piatta("Belle Parti", KNEWAVE, -.320, .060, z + .001, 1.86, .400, pittura("crema", .03))
    piatta("colori · tele · pennelli", KNEWAVE, -.320, -.240, z + .001, 1.40, .120, pittura("giallo", .03))


@insegna("casarano_la_saputella")
def f():
    """Forno: la bocca del forno a legna, arco di mattoni, la brace dentro e il nome che ci gira sopra."""
    strada((3.2, 1.6), alone=.2)
    sagomato([[(-.98, -.72), (.98, -.72)] + [(.98 * math.cos(t), -.42 + .72 * math.sin(t)) for t in (math.pi * k / 40 for k in range(41))]], .030, pittura("crema", .2), .010, .008)
    mat = [liscio(c, .8, .1, .2) for c in ((.48, .17, .09), (.40, .13, .07), (.54, .21, .11))]
    for k in range(17):
        a0, a1 = math.pi * k / 17 + .012, math.pi * (k + 1) / 17 - .012
        p = [(q * math.cos(a) * 1.36, -.42 + q * math.sin(a) * .98) for q, a in ((.46, a0), (.66, a0), (.66, (a0 + a1) / 2), (.66, a1), (.46, a1), (.46, (a0 + a1) / 2))]
        sagomato([verso_su(p)], .030, mat[k % 3], .036, .006)
    for s in (-1, 1):
        scatola(.270, .250, .030, mat[1], s * .760, -.550, .036, .006)
    sagomato([[(-.62, -.68), (.62, -.68)] + [(.62 * math.cos(t), -.42 + .44 * math.sin(t)) for t in (math.pi * k / 30 for k in range(31))]], .004, liscio((.030, .012, .008), .9, 0, 0), .038, .0005)
    r = random.Random(3)
    for k, (c, f_) in enumerate((("rosso", 2.2), ("arancio", 2.6), ("giallo", 3.0))):
        for j in range(7 - k):
            x = (j - (6 - k) / 2) * .155
            h = (.34 - .07 * k) * r.uniform(.75, 1.1)
            b = verso_su(curva([(x - .07, -.62), (x - .09, -.54), (x - .01, -.62 + h), (x + .03, -.58 + h * .5), (x + .08, -.52), (x + .06, -.62)], True, 6))
            o = sagomato([b], .002, acceso(col(c), f_), .043 + .003 * k, .0005)
            if o is not None:
                LUCI.append(o)
    z = pannello(nastro(2.90, .380, .10), pittura("carminio", .1, lucido=.4), .020, .072, y=.440)
    piatta("La Saputella", OLEO, 0, .440, z, 2.16, .280, pittura("crema", .03))
    for s, t in ((-1, "forno"), (1, "a legna")):
        piatta(t, OLEO, s * 1.235, -.300, .0405, .42, .120, pittura("carminio", .05))


@insegna("casarano_sushu_maki")
def f():
    """Cucina: le due bacchette laccate che tengono per aria il nome, e sotto la barchetta di legno."""
    strada((3.2, 1.5))
    lac = liscio((.50, .035, .030), .12, .9, .03)
    a = verso_su(curva([(-1.46, .02), (-1.20, -.26), (-.9, -.56), (.9, -.56), (1.20, -.26), (1.46, .02), (1.10, -.10), (0, -.14), (-1.10, -.10)], True, 6))
    z = pannello(a, vero("coated_pine_02", .9, tinge=(.78, .58, .34), forza=.6, luce=1.4), .050, .010, smusso=.012)
    for s in (-1, 1):
        scatola(.060, .36, .024, vero("dark_wood", .5), s * .800, -.330, z - .004, .006)
    piatta("cucina salentina", RIGHTEOUS, 0, -.350, z, 1.30, .150, pittura("bordeaux", .03))
    for l, x, al, m in in_fila("SUSHI MAKI", BOWLBY, 2.30, .400, .030):
        if l != " ":
            scritta(l, BOWLBY, x, .230, .012, None, al, liscio(col("salmone" if x < .25 else "notte"), .15, .9, .03), d=.050, smusso=.006)
    tubo([(-1.46, .520, .085), (1.46, .440, .085)], .030, lac, morbido=False)
    tubo([(-1.46, .640, .050), (1.46, .520, .050)], .030, lac, morbido=False)


@insegna("casarano_alaknos")
def f():
    """Trattoria: otto zampe da ragno di ferro che reggono un nome di ferro."""
    strada((3.2, 1.5))
    fer = metallo("ferro", .4, .2, .3)
    for s in (-1, 1):
        for k, (x0, x1, y1, x2, y2) in enumerate(((.30, .62, .62, .95, .30), (.62, 1.02, .66, 1.46, .10), (.62, 1.06, -.56, 1.46, -.10), (.30, .66, -.62, .98, -.68))):
            tubo([(s * x0, 0, .050), (s * x1, y1, .070), (s * x2, y2, .012)], .020, fer, morbido=False)
            borchia(s * x1, y1, .058, .034, fer)
    z = pannello(ovale(1.06, .400, 100, .8), liscio((.030, .030, .034), .2, .7, .1), .050, .040, smusso=.020)
    piatta("ALAKNOS", ANTON, 0, .070, z, 1.50, .300, pittura("rosso", .03), spazio=.03)
    piatta("cucina salentina", ANTON, 0, -.220, z, 1.06, .120, pittura("crema", .03), spazio=.03)


@insegna("casarano_lilla")
def f():
    """Fiori: una pannocchia di lillà coricata, centinaia di fiorellini a quattro petali, e il nome in mezzo."""
    strada((3.2, 1.5))
    toni = [liscio(c, .5, .3, .03) for c in ((.50, .32, .68), (.62, .45, .78), (.40, .22, .58), (.72, .58, .84))]
    cu = liscio(col("giallo"), .4, .3, 0)
    for k in range(3):
        sagomato([goccia(.80, 0, .64, .32, (-38, 0, 38)[k])], .014, pittura("bosco", .1), .010 + .004 * k, .004)
    r = random.Random(10)
    for k in range(340):
        u = r.random()
        h = .56 * math.sin(math.pi * min(1, .12 + .80 * u)) ** .7
        x, y = -1.38 + 2.30 * u, r.uniform(-1, 1) * h
        g, q = r.uniform(0, 90), r.uniform(.062, .082)
        m = toni[r.randrange(4)]
        z = .030 + .00013 * k
        sagomato(margine([goccia(0, 0, q, q * .82, g + 90 * j) for j in range(4)], 0, .002), .006, m, z, .002, x, y)
        sagomato([cerchio(.008, 8)], .002, cu, z + .006, .0005, x, y)
    zt = pannello(ovale(.94, .300, 80, .9), liscio(col("crema"), .4, .4, .05), .010, .082, x=-.180, smusso=.003)
    piatta("Lillà", LECKERLI, -.180, .050, zt, 1.06, .340, pittura("viola", .03))
    piatta("fiori · piante", LECKERLI, -.180, -.200, zt, .86, .120, pittura("bosco", .03))


@insegna("casarano_sottozero")
def f():
    """Pizzeria: il termometro steso per largo, col mercurio fermo prima dello zero."""
    strada((3.2, 1.35))
    a = fusa(rett(2.60, .760, .36), spostata(cerchio(.480), -1.00, 0), tondo=.02)
    z = pannello(a, liscio(col("bianco"), .15, .8, .05), .030, .010, smusso=.012)
    ve = fusa(spostata(rett(1.96, .110, .055), .18, -.205), spostata(cerchio(.300), -1.00, 0), tondo=.02)
    sagomato([ve], .012, liscio((.70, .80, .84), .05, 1., 0), z, .005)
    sagomato([fusa(spostata(rett(.92, .060, .030), -.44, -.205), spostata(cerchio(.240), -1.00, 0), tondo=.02)], .006, liscio(col("rosso"), .06, 1., 0), z + .012, .003)
    for k in range(13):
        x = -.56 + .135 * k
        scatola(.008, .050 if k % 4 else .075, .0006, pittura("nero", .03), x, -.115, z, 0)
    piatta("0°", OVERPASS, -.560 + .135 * 8, -.325, z, None, .080, pittura("rosso", .03), peso=900)
    piatta("Sottozero", RIGHTEOUS, .270, .105, z, 1.66, .290, pittura("blu", .03))
    sul_muro("pizze · calzoni", RIGHTEOUS, .300, -.530, 1.40, .140, pittura("blu", .05))


@insegna("casarano_augusto_arreda")
def f():
    """Mobili: la poltrona a tre posti col nome sui cuscini, e l'alloro dell'imperatore ricamato."""
    strada((3.2, 1.05))
    vel = stoffa("bosco", .25, .1)
    vel2 = stoffa(tuple(v * 1.25 for v in col("bosco")), .25, .1)
    for s in (-1, 1):
        scatola(.060, .070, .060, vero("dark_wood", .4), s * 1.220, -.455, .020, .006)
    sagomato([rett(2.56, .560, .12)], .050, vel, .010, .020, 0, .190)
    for k in range(3):
        z = pannello(rett(.790, .440, .07), vel2, .050, .050, x=-.800 + .800 * k, y=.170, smusso=.026)
    scatola(2.52, .260, .100, vel, 0, -.270, .010, .030)
    for s in (-1, 1):
        sagomato([rett(.250, .720, .11)], .130, vel, .010, .040, s * 1.320, -.060)
    for k, t in enumerate(("AU", "GUS", "TO")):
        piatta(t, CINZEL, -.800 + .800 * k, .170, z, None, .250, pittura("oro", .03), peso=900)
    piatta("ARREDA", CINZEL, -.530, -.265, .1102, .96, .150, pittura("crema", .03), peso=900)
    piatta("mobili · arredo", CINZEL, .600, -.265, .1102, 1.02, .110, pittura("crema", .03), peso=800)


@insegna("casarano_effeddi_moda")
def f():
    """Moda: la pellicola srotolata, e in ogni fotogramma un pezzo del nome."""
    strada((3.2, 1.3))
    a = spostata(rett(2.90, .900, .01), 0, 0, 0)
    buchi = [spostata(rett(.085, .060, .014), -1.37 + .1522 * k, s * .385) for k in range(19) for s in (-1, 1)]
    sagomato([a] + [b[::-1] for b in buchi], .016, liscio((.030, .022, .020), .2, .8, .05), .022, .002)
    for k, (t, c, d) in enumerate((("EF", "giallo", "bordeaux"), ("FET", "giallo", "bordeaux"), ("TO", "giallo", "bordeaux"), ("MO", "petrolio", "crema"), ("DA", "petrolio", "crema"))):
        x = -1.150 + .575 * k
        z = pannello(rett(.535, .600, .03), liscio(col(c), .25, .6, .03), .003, .0385, x=x, smusso=.0008)
        piatta(t, PLAYFAIR, x, .015, z, .45, .270, pittura(d, .03), peso=900)
    sul_muro("moda donna · uomo", PLAYFAIR, 0, -.550, 1.60, .135, pittura("bordeaux", .05))


@insegna("casarano_cadilac")
def f():
    """Pizza da asporto: il muso cromato di un macchinone anni Cinquanta, la griglia e i due fanali tondi."""
    strada((3.2, 1.45), alone=.15)
    cro = metallo("cromo", .18, .1, .15)
    ros = liscio(tinta("#d98a93"), .10, .9, .05)
    z = pannello(verso_su(curva([(-1.44, -.20), (-1.47, .24), (-1.30, .48), (-.80, .50), (0, .56), (.80, .50), (1.30, .48), (1.47, .24), (1.44, -.20), (0, -.24)], True, 6)), ros, .060, .010, smusso=.030)
    for s in (-1, 1):
        sagomato([cerchio(.215, 50)], .040, cro, z - .004, .012, s * 1.140, .200)
        o = sagomato([cerchio(.170, 50)], .014, acceso((1., .86, .55), 1.5), z + .036, .010, s * 1.140, .200)
        LUCI.append(o)
    scritta("Cadilàc", DAFOE, 0, .200, z, 1.56, .480, pittura("bordeaux", .05, lucido=.6), d=.012, grasso=.034, smusso=.003)
    scritta("Cadilàc", DAFOE, 0, .200, z + .0125, 1.56, .480, pittura("crema", .03, lucido=.6), d=.010, grasso=.008, smusso=.003)
    sagomato([rett(2.72, .300, .10)], .030, liscio((.02, .02, .022), .4, .4, 0), .050, .010, 0, -.300)
    for k in range(27):
        scatola(.030, .270, .030, cro, -1.27 + .0977 * k, -.300, .070, .006)
    zb = pannello(rett(2.94, .220, .11), cro, .060, .080, y=-.540, smusso=.022)
    zt = pannello(rett(1.90, .170, .01), liscio(col("crema"), .4, .3, .05), .006, zb, y=-.540, smusso=.001)
    piatta("PIZZA AL METRO · ASPORTO", OSWALD, 0, -.540, zt, 1.70, .110, pittura("nero", .03), spazio=.05)


@insegna("casarano_vanesia")
def f():
    """Estetica: la farfalla con le ali larghe quanto la vetrina; il nome sta sulle macchie."""
    strada((3.2, 1.6))
    ner = liscio((.030, .018, .022), .3, .5, .05)
    ara = liscio(tinta("#d2541c"), .25, .6, .05)
    for s in (-1, 1):
        for a, x in ((curva([(.04, .02), (.20, .44), (.74, .70), (1.30, .72), (1.47, .52), (1.36, .18), (1.08, -.10), (.40, -.14)], True, 8), 0), (curva([(.04, -.02), (.40, -.10), (.96, -.16), (1.16, -.40), (1.04, -.68), (.66, -.74), (.24, -.50)], True, 8), 1)):
            b = verso_su([(s * px, py) for px, py in a])
            z = pannello(b, ner, .024, .012 if x else .022, smusso=.008)
            sagomato([largo_(b, -.075)], .002, ara, z, .0005)
        for px, py, q in ((1.26, .615, .030), (1.395, .50, .034), (1.34, .33, .028), (1.10, .665, .026), (1.06, -.55, .028), (.90, -.67, .026), (1.095, -.40, .024)):
            sagomato([cerchio(q, 16)], .0008, pittura("crema", .02), .0455 + .003, .0002, s * px, py)
    tornito([(0, 0)] + [(.055, .01), (.06, .03), (0, .09)], ner, 0, 0, .040)
    sagomato([ovale(.070, .440, 40)], .070, ner, .030, .030, 0, -.05)
    for s in (-1, 1):
        tubo([(s * .02, .36, .060), (s * .12, .56, .060), (s * .26, .68, .050)], .009, ner)
    zt = pannello(rett(1.94, .330, .165), ner, .020, .104, y=.140, smusso=.006)
    piatta("VANESIA", LIMELIGHT, 0, .140, zt, 1.56, .235, pittura("crema", .02))
    zb = pannello(rett(1.50, .170, .085), ner, .020, .104, y=-.380, smusso=.006)
    piatta("bellezza · benessere", LIMELIGHT, 0, -.380, zb, 1.26, .100, pittura("giallo", .02))


@insegna("casarano_legno_storto")
def f():
    """Mobili: una tavola venuta storta come un'onda, e le lettere le vanno dietro."""
    strada((3.2, 1.4))
    g = lambda x: .135 * math.sin(x * 2.4 + .3) + .03 * x
    xs = [-1.46 + 2.92 * k / 70 for k in range(71)]
    r = random.Random(7)
    a = [(x, -.360 + g(x) + .012 * math.sin(x * 11)) for x in xs] + [(x, .350 + g(x) + .012 * math.sin(x * 9 + 2)) for x in xs[::-1]]
    z = pannello(a, vero("smoked_walnut_veneer", 1.6, tinge=(.46, .27, .14), forza=.6, luce=1.3), .050, .010, smusso=.010)
    for k in range(7):
        y = -.28 + .095 * k
        sagomato([striscia([(x, y + g(x) * 1.0 + .010 * math.sin(x * 6 + k)) for x in xs[3:-3]], .005)[0]], .0005, liscio((.13, .065, .03), .8, 0, 0), z, .0001)
    for x, y in ((-1.18, -.22), (1.24, .20)):
        sagomato(anello(.060, .036, .010, 24) + [ovale(.026, .016, 16)], .0006, liscio((.11, .05, .025), .8, 0, 0), z + .0006, .0001, x, y + g(x))
    pi = lambda x, y: (x, y + g(x))
    piatta("Legno Storto", RYE, 0, .070, z + .001, 2.20, .300, pittura((.085, .03, .015), .05), piega=pi)
    piatta("mobili · arredo", RYE, 0, -.215, z + .001, 1.20, .130, pittura("bordeaux", .04), piega=pi)


@insegna("casarano_punto_e_virgola")
def f():
    """Trattoria: un punto e virgola grosso come una ruota, e il piatto è il punto."""
    strada((3.2, 1.6))
    por, blu = liscio(col("bianco"), .08, 1., .05), pittura("blu", .04, lucido=.6)
    z = pannello(cerchio(.400, 80), por, .030, .010, x=-1.040, y=.290, smusso=.012)
    filetto(spostata(cerchio(.400, 80), -1.040, .290), .030, .030, blu, z)
    figura_("wheat", -1.040, .290, z, .420, pittura("ocra", .03))
    sagomato([verso_su(curva([(-1.02, -.16), (-.78, -.20), (-.70, -.40), (-.84, -.64), (-1.14, -.76), (-.98, -.56), (-1.14, -.50), (-1.22, -.30)], True, 8))], .040, blu, .010, .014)
    for t, y, w, h in (("Punto", .330, 1.60, .420), ("e Virgola", -.120, 1.86, .400)):
        scritta(t, ABRIL, .470, y, .010, w, h, blu, d=.040, smusso=.006)
    sul_muro("ciceri e tria · orecchiette", ABRIL, .470, -.500, 1.80, .145, pittura("carminio", .05))


@insegna("casarano_solidoro_fotoglafi")
def f():
    """Fotografi: il barattolo di grasso giallo visto da sopra, col coperchio aperto a diaframma."""
    strada((3.2, 1.45))
    z = pannello(rett(2.90, 1.16, .58), liscio(col("giallo"), .25, .7, .12), .050, .010, smusso=.020)
    ner = liscio((.025, .025, .028), .25, .6, .05)
    sagomato([cerchio(.500, 80)], .030, metallo("alluminio", .25, .15, .3), z, .010, -.870, 0)
    sagomato([cerchio(.430, 80)], .004, ner, z + .030, .001, -.870, 0)
    for k in range(8):
        t0, t1 = 2 * math.pi * k / 8, 2 * math.pi * (k + 1) / 8
        p = [(.420 * math.cos(t0), .420 * math.sin(t0)), (.420 * math.cos(t0 + .39), .420 * math.sin(t0 + .39)), (.420 * math.cos(t1), .420 * math.sin(t1)), (.160 * math.cos(t1 + .5), .160 * math.sin(t1 + .5)), (.160 * math.cos(t0 + .5), .160 * math.sin(t0 + .5))]
        sagomato([verso_su(p)], .003, liscio((.10 + .02 * (k % 2),) * 3, .3, .6, 0), z + .0345, .001, -.870, 0)
    sagomato([poligono(8, .158)], .002, liscio((.10, .16, .30), .05, 1., 0), z + .038, .0005, -.870, 0)
    piatta("SOLIDOLO", ARCHIVO, .440, .190, z, 1.52, .250, ner)
    piatta("FOTOGRAFI", ARCHIVO, .440, -.085, z, 1.52, .215, pittura("carminio", .04))
    piatta("foto · stampe", ARCHIVO, .400, -.340, z, .96, .120, ner)


@insegna("casarano_pinsa_stella")
def f():
    """Pizzeria: le luminarie della festa: la stella di legno bianco con le lampadine e l'arco col nome."""
    strada((3.2, 1.6), sole=1.2, cielo=.5, alone=.15)
    bia = pittura("bianco", .1, legno=True)
    st = [(.43 * (1 if k % 2 == 0 else .46) * math.sin(math.pi * k / 8), .43 * (1 if k % 2 == 0 else .46) * math.cos(math.pi * k / 8)) for k in range(16)]
    a = fusa(verso_su(curva([(-1.45, -.36), (-1.42, .06), (-.9, .24), (0, .32), (.9, .24), (1.42, .06), (1.45, -.36), (.8, -.44), (0, -.48), (-.8, -.44)], True, 8)), spostata(verso_su(st), 0, .330), tondo=.01)
    z = pannello(a, bia, .030, .010, smusso=.006)
    sagomato([[(px * .55, py * .55) for px, py in verso_su(st)]], .010, pittura("rosso", .04), z, .002, 0, .395)
    toni = [acceso(c, 2.6) for c in ((1., .72, .30), (1., .16, .10), (.20, .85, .30), (.20, .42, 1.))]
    for k, (x, y, _) in enumerate(perle([largo_(a, -.040) + [largo_(a, -.040)[0]]], .078)):
        o = tornito([(.016, 0), (.020, .012), (.014, .026), (0, .032)], toni[k % 4], x, y, z, "Z", 10)
        LUCI.append(o)
    piatta("Pinsa Stella", OLEO, 0, -.030, z, 2.20, .330, pittura("carminio", .03))
    piatta("pizze · rustici · panzerotti", OLEO, 0, -.315, z, 1.70, .130, pittura("blu", .03))


@insegna("casarano_silver")
def f():
    """Parrucchiere: il pettine d'argento, lungo tre metri, coi denti in giù e il nome sul dorso."""
    strada((3.2, 1.3))
    arg = metallo("alluminio", .16, .08, .2)
    d = []
    x = -1.34
    while x < 1.33:
        w, p = (.030, .052) if x < .2 else (.046, .084)
        d.append(spostata(rett(w, .620, w * .45), x + w / 2, -.240))
        x += p
    a = margine([spostata(raccorda([(0, -.23), (-1.45, -.23), (-1.45, .10), (-1.25, .25), (0, .30), (1.25, .25), (1.45, .10), (1.45, -.23), (0, -.23)], .06)[:-1][::-1], 0, .250)] + d + [spostata(rett(.090, .640, .03), s * 1.400, -.230) for s in (-1, 1)], 0, .003)
    sagomato(a, .030, arg, .010, .008)
    z = .0402
    piatta("SILVER", MONT, -.10, .300, z, 1.70, .290, pittura("nero", .03), peso=900, spazio=.04)
    zt = pannello(rett(1.80, .170, .02), pittura("nero", .08, lucido=.5), .012, z + .004, y=-.240)
    piatta("taglio · colore · piega", MONT, 0, -.240, zt, 1.56, .110, pittura("bianco", .02), peso=700)


@insegna("casarano_charlotte")
def f():
    """Birreria: la charlotte rovesciata: savoiardi in fila tutto attorno, il nastro rosa col fiocco."""
    strada((3.2, 1.05))
    sav = granuloso((.80, .58, .30), (.90, .78, .58), 40, .006, .2)
    for k in range(16):
        x = -1.35 + .180 * k
        sagomato([rett(.172, .820, .080)], .080, sav, .010 + .001 * (k % 2), .032, x, -.020 + .014 * (k % 2))
    z = pannello(rett(2.92, .500, .01), liscio(tinta("#e79bb0"), .25, .6, .03), .010, .088, y=-.010, smusso=.003)
    piatta("Charlotte", PLAYBALL, 0, .055, z, 1.90, .310, pittura("bordeaux", .03), grasso=.004)
    piatta("birre artigianali", PLAYBALL, 0, -.175, z, 1.20, .120, pittura("bordeaux", .03))
    for s in (-1, 1):
        sagomato([verso_su(curva([(1.20, .0), (1.20 + s * .07, .10), (1.20 + s * .19, .12), (1.20 + s * .18, -.08), (1.20 + s * .07, -.06)], True, 6))], .030, liscio(tinta("#d06d8b"), .25, .6, .03), z, .010)
    sagomato([rett(.060, .080, .02)], .040, liscio(tinta("#d06d8b"), .25, .6, .03), z, .010, 1.20, .010)
    for k in range(5):
        sagomato([cerchio(.040, 20)], .030, liscio(col("rosso"), .08, 1., 0), .070, .014, -1.08 + .540 * k, .400)


@insegna("casarano_il_centrino")
def f():
    """Merceria: il centrino all'uncinetto della nonna, un cerchio a rete dentro l'altro, e il nome al centro."""
    strada((3.2, 1.6))
    r0 = lambda t, q, w: ((1.02 + w) * q * 1.42 * math.cos(t), (1.02 + w) * q * .70 * math.sin(t))
    cot = stoffa("crema", .08, .05)
    for q, lo, am in ((1.0, 24, .030), (.90, 0, 0), (.78, 0, 0)):
        p = [r0(t, q, am * abs(math.sin(lo * t / 2)) if lo else 0) for t in (2 * math.pi * k / 240 for k in range(240))]
        tubo([(x * .985, y * .985, .024) for x, y in p], .013, cot, chiuso=True, morbido=False)
    for k in range(48):
        t = 2 * math.pi * k / 48
        for q0, q1, d in ((.90, 1.0, .065), (.90, 1.0, -.065)):
            p0, p1 = r0(t, q0, 0), r0(t + d, q1, 0)
            tubo([(p0[0] * .985, p0[1] * .985, .020), (p1[0] * .985, p1[1] * .985, .020)], .0065, cot, morbido=False)
        p0, p1 = r0(t, .78, 0), r0(t, .90, 0)
        tubo([(p0[0] * .985, p0[1] * .985, .020), (p1[0] * .985, p1[1] * .985, .020)], .009, cot, morbido=False)
    z = pannello(ovale(1.105, .545, 100), stoffa("crema", .12, .05), .016, .016, smusso=.004)
    filetto(ovale(1.105, .545, 100), .060, .010, pittura("carminio", .03), z)
    piatta("Il Centrino", PARISIENNE, 0, .080, z, 1.66, .360, pittura("carminio", .03), grasso=.009)
    piatta("bottoni · filati · intimo", JOSEFINO, 0, -.230, z, 1.34, .120, pittura("carminio", .03))


@insegna("casarano_sciccheria")
def f():
    """Parrucchiera: il cappello a tesa larga visto di profilo, nero, col nastro dove sta scritto il nome."""
    strada((3.2, 1.1))
    ner = stoffa((.022, .018, .024), .12, .05)
    sagomato([verso_su(curva([(-1.47, -.20), (-1.10, -.06), (-.5, .02), (.5, .02), (1.10, -.06), (1.47, -.20), (1.16, -.32), (.5, -.40), (-.5, -.40), (-1.16, -.32)], True, 8))], .060, ner, .010, .026)
    a = verso_su(raccorda([(0, -.30), (-1.06, -.28), (-.98, .30), (-.80, .48), (-.10, .40), (.0, .385), (.10, .40), (.80, .48), (.98, .30), (1.06, -.28), (0, -.30)], .07)[:-1])
    z = pannello(a, ner, .070, .030, smusso=.030)
    zt = pannello(verso_su([(-1.050, -.200), (1.050, -.200), (1.018, .185), (-1.018, .185)]), liscio(col("fucsia"), .2, .7, .03), .010, z, smusso=.003)
    piatta("SCICCHERIA", LIMELIGHT, 0, -.005, zt, 1.80, .250, pittura("crema", .02))
    piatta("taglio · colore · piega", LIMELIGHT, 0, -.305, .1005, 1.30, .105, pittura("crema", .02))
    figura_("rose", .900, .300, z, .220, liscio(col("fucsia"), .3, .5, 0), d=.014)


@insegna("casarano_il_convento")
def f():
    """Bomboniere: il sacchetto dei confetti appiattito, tulle bianco, nastro e confetti che spuntano."""
    strada((3.2, 1.55))
    r = random.Random(14)
    tu = stoffa("bianco", .10, .03)
    a = verso_su(curva([(-1.34, -.50), (-.5, -.60), (.55, -.52), (.84, -.14), (.84, .14), (.55, .52), (-.5, .60), (-1.34, .50), (-1.47, 0)], True, 8))
    sagomato([verso_su([(.80, -.10), (.80, .10)] + [(1.20 + (.27 if k % 2 else .20), .58 - 1.16 * k / 12) for k in range(13)])], .020, tu, .012, .006)
    z = pannello(a, tu, .070, .010, smusso=.040)
    co = [liscio(col(c), .12, .9, 0) for c in ("rosa", "bianco", "celeste", "giallo", "menta")]
    for k in range(54):
        t = r.uniform(0, 6.283)
        x, y = -.30 + 1.02 * math.cos(t) * r.uniform(.96, 1.02), .485 * math.sin(t) * r.uniform(.90, 1.02)
        ritaglia([spostata(ovale(.062, .040, 20), x, y, r.uniform(0, 180))], a, co[k % 5], z + .0002 * k, d=.010, bordo=-.03)
    sagomato([rett(.110, .360, .04)], .060, liscio(col("oro"), .2, .7, 0), .030, .016, .830, 0)
    for s in (-1, 1):
        sagomato([verso_su(curva([(.84, 0), (.90, s * .20), (1.04, s * .30), (1.10, s * .14)], True, 6))], .020, liscio(col("oro"), .2, .7, 0), .080, .008)
    zt = pannello(ovale(.92, .380, 80, .9), liscio(col("crema"), .5, .3, .03), .006, z + .021, x=-.320, smusso=.002)
    piatta("Il Convento", GOTICO, -.320, .060, zt, 1.46, .290, pittura("bordeaux", .03))
    piatta("bomboniere · confetti", GOTICO, -.320, -.200, zt, 1.20, .120, pittura("cacao", .03))


@insegna("casarano_endemico")
def f():
    """Salumeria: il prosciutto intero coricato, con l'osso che esce e il nome sulla cotenna."""
    strada((3.2, 1.35))
    for dy in (-.050, .050):
        tornito([(0, 0), (.070, .01), (.060, .08), (0, .10)], liscio(col("crema"), .4, .4, .1), 1.400, dy, .020)
    scatola(.300, .100, .060, liscio(col("crema"), .4, .4, .1), 1.270, 0, .020, .020)
    a = verso_su(curva([(-1.46, .02), (-1.34, .40), (-.80, .56), (-.10, .50), (.50, .28), (1.00, .15), (1.22, .11), (1.22, -.11), (1.00, -.15), (.50, -.26), (-.10, -.44), (-.80, -.54), (-1.34, -.36)], True, 8))
    sagomato([a], .060, liscio(tinta("#8b4a2a"), .35, .6, .15), .010, .030)
    b = verso_su(curva([(-1.38, .02), (-1.28, .33), (-.80, .47), (-.14, .41), (.44, .20), (.84, .06), (.84, -.06), (.44, -.18), (-.14, -.35), (-.80, -.45), (-1.28, -.30)], True, 8))
    z = pannello(b, liscio(tinta("#e8c9b0"), .3, .6, .05), .006, .070, smusso=.002)
    z = pannello(largo_(b, -.045), liscio(tinta("#9c2b2a"), .25, .7, .05), .004, z, smusso=.001)
    for p in ([(-1.2, .20), (-.8, .33), (-.3, .31)], [(-1.24, -.18), (-.9, -.32), (-.4, -.30)], [(.1, .24), (.35, .14), (.6, .05)]):
        sagomato([striscia(curva(p, False, 10), .018)[0]], .0006, liscio(tinta("#e8b9a4"), .3, .5, 0), z, .0001)
    piatta("Endemico", OLEO, -.420, .060, z + .001, 1.56, .320, pittura("crema", .02))
    piatta("salumi · formaggi · pane", OLEO, -.480, -.205, z + .001, 1.24, .115, pittura("crema", .02))


@insegna("casarano_fast_food_lento")
def f():
    """Paninoteca: una lumaca di neon che striscia sotto la scritta FAST FOOD, e LENTO che resta indietro."""
    strada((3.2, 1.45), sole=.5, cielo=.28, alone=.2)
    z = pannello(rett(2.90, 1.16, .05), liscio((.020, .018, .026), .3, .5, .05), .030, .010)
    for l, x, al, m in in_fila("FAST FOOD", RACING, 2.30, .300, .02):
        if l != " ":
            b = lettere(testo=l, font=RACING, larg=9, alt=al, tondo=.001)
            o = sagomato(b, .020, acceso((1., .20, .08), 2.0), z + .004, .003, x + .10, .280)
            LUCI.append(o)
    b = lettere(testo="LENTO", font=RACING, larg=9, alt=.300, tondo=.001)
    o = sagomato(b, .020, acceso((1., .72, .16), 1.9), z + .004, .003, -.56, -.100)
    LUCI.append(o)
    sp = [(.98 + (.02 + .0175 * q) * math.cos(q - 1.2), -.110 + (.02 + .0175 * q) * math.sin(q - 1.2)) for q in (.3 * k for k in range(37))]
    neon([sp, curva([(.40, -.060), (.44, -.200), (.56, -.300), (.90, -.310), (1.34, -.320)], False, 6), [(.30, -.050), (.44, -.200)]], (.25, 1., .40), z + .010, r=.011, forza=1.5)
    piatta("panini · patatine", RACING, -.42, -.430, z, 1.50, .130, pittura("bianco", .0))


@insegna("casarano_emjoy_pub")
def f():
    """Pub: il bancone visto di faccia, con sei spine d'ottone e il nome sulla pedana di legno."""
    strada((3.2, 1.6))
    leg = vero("lacquered_cherry_wood", 1.1, tinge=(.30, .12, .06), forza=.6, lucido=.3)
    ott = metallo("ottone", .18, .1, .2)
    scatola(2.94, .080, .110, leg, 0, .190, .010, .020)
    z = pannello(rett(2.84, .840, .01), leg, .050, .010, y=-.270, smusso=.006)
    zt = pannello(rett(2.56, .620, .01), liscio(tinta("#123c2c"), .2, .7, .05), .010, z, y=-.290, filo=pittura("oro", .03), dentro=.024, spesso=.008, smusso=.004)
    piatta("ENJOY PUB", RYE, 0, -.215, zt, 2.10, .280, pittura("crema", .03))
    piatta("cucina salentina", RYE, 0, -.460, zt, 1.30, .125, pittura("oro", .03))
    for k, c in enumerate(("rosso", "crema", "nero", "giallo", "verde", "blu")):
        x = -1.15 + .46 * k
        scatola(.080, .250, .060, ott, x, .340, .030, .024)
        scatola(.040, .060, .120, ott, x, .330, .030, .016)
        sagomato([verso_su(curva([(x - .030, .46), (x - .070, .70), (x - .05, .77), (x + .05, .77), (x + .070, .70), (x + .030, .46)], True, 6))], .050, pittura(c, .1, lucido=.6), .050, .018)


@insegna("casarano_marilena")
def f():
    """Bar: il vassoio d'argento a manici con la scritta incisa e due tazzine di caffè."""
    strada((3.2, 1.45))
    arg = metallo("alluminio", .18, .1, .25)
    for s in (-1, 1):
        tubo([(s * 1.28, .22, .030), (s * 1.44, .16, .060), (s * 1.47, 0, .064), (s * 1.44, -.16, .060), (s * 1.28, -.22, .030)], .026, arg)
    a = ovale(1.34, .620, 120, .8)
    sagomato([a], .030, arg, .010, .012)
    sagomato([largo_(a, -.012), largo_(a, -.075)[::-1]], .020, arg, .036, .008)
    z = .0402
    for s in (-1, 1):
        x, y = s * .970, .020
        sagomato([cerchio(.205, 60)], .012, liscio(col("bianco"), .08, 1., .02), z, .005, x, y)
        sagomato([cerchio(.120, 50), cerchio(.104, 50)[::-1]], .050, liscio(col("bianco"), .08, 1., .02), z + .010, .006, x, y)
        sagomato([cerchio(.106, 50)], .040, liscio((.13, .055, .022), .15, .8, 0), z + .010, .002, x, y)
        sagomato(anello(.045, .036, .014, 24), .024, liscio(col("bianco"), .08, 1., .02), z + .014, .006, x + .040, y - .150)
    piatta("Marilena", PARISIENNE, 0, .100, z, 1.44, .360, pittura("bordeaux", .03), grasso=.010)
    piatta("caffè leccese · dolci", JOSEFINO, 0, -.250, z, 1.20, .130, pittura("nero", .03), peso=700)


@insegna("casarano_app_e_punto")
def f():
    """Telefonia: la conversazione: due nuvolette di messaggio, e il punto è il puntino di chi scrive."""
    strada((3.2, 1.55))
    def nuvola(w, h, s):
        b = rett(w, h, .17)
        return fusa(b, verso_su([(s * (w / 2 - .32), -h / 2 + .02), (s * (w / 2 - .10), -h / 2 - .13), (s * (w / 2 - .12), -h / 2 + .10)]), tondo=.006)
    z = pannello(nuvola(1.70, .640, -1), liscio(col("bianco"), .15, .8, .05), .040, .010, x=-.580, y=.390, smusso=.014)
    piatta("App", FREDOKA, -.580, .380, z, 1.10, .400, pittura("petrolio", .03))
    z = pannello(nuvola(2.10, .560, 1), liscio(tinta("#2f9e5d"), .15, .8, .05), .040, .024, x=.380, y=-.300, smusso=.014)
    piatta("e Punto", FREDOKA, .180, -.295, z, 1.30, .330, pittura("bianco", .02))
    for k in range(3):
        sagomato([cerchio(.050, 24)], .016, liscio(col("bianco"), .15, .8, 0), z, .006, 1.000 + .135 * k, -.370)
    sul_muro("smartphone", FREDOKA, .860, .480, 1.00, .150, pittura("petrolio", .05))
    sul_muro("ricariche", FREDOKA, .860, .280, .80, .140, pittura("petrolio", .05))


@insegna("casarano_big_ben_pizza")
def f():
    """Pizzeria: l'orologio della torre, ma il quadrante è una pizza e le lancette sono coltello e forchetta."""
    strada((3.2, 1.6))
    pie = granuloso((.66, .54, .36), (.56, .44, .28), 9, .004)
    for s in (-1, 1):
        sagomato([rett(.72, .660, .01)], .040, pie, .010, .008, s * 1.080, -.060)
        for y in (.270, -.390):
            scatola(.76, .060, .060, pie, s * 1.080, y, .010, .012)
    sagomato([rett(1.50, 1.50, .02)], .050, pie, .008, .010)
    sagomato([cerchio(.710, 100)], .040, granuloso((.66, .38, .16), (.46, .22, .08), 9, .010), .050, .020)
    sagomato([cerchio(.610, 100)], .004, liscio(tinta("#b8321c"), .3, .6, .03), .090, .001)
    r = random.Random(3)
    for k in range(26):
        t, q = r.uniform(0, 6.283), .52 * r.random() ** .5
        g = r.uniform(.05, .10)
        ritaglia([curva([(q * math.cos(t) + g * r.uniform(.7, 1.3) * math.cos(u), q * math.sin(t) + g * r.uniform(.7, 1.3) * math.sin(u)) for u in (6.283 * j / 7 for j in range(7))])], cerchio(.60), liscio(col("crema"), .3, .6, .03), .0945 + .0003 * k, d=.001, bordo=-.01)
    for k in range(12):
        t = math.pi * k / 6
        sagomato([cerchio(.042, 20)], .010, liscio((.05, .04, .045), .15, .9, 0), .104, .004, .530 * math.sin(t), .530 * math.cos(t))
    acc = metallo("cromo", .18, .1, .1)
    sagomato([spostata(verso_su([(-.020, -.08), (.030, -.08), (.036, .40), (-.006, .46), (-.030, .30)]), 0, 0, 24)], .010, acc, .128, .003)
    sagomato([spostata(rett(.036, .34, .01), .135, .050, -70)] + [spostata(rett(.014, .13, .004), .325 + .012 * j, .120 - .034 * j, -70) for j in (-1, 0, 1)], .010, acc, .117, .003)
    for s, t, h in ((-1, "BIG", .300), (1, "BEN", .300)):
        piatta(t, ABRIL, s * 1.100, .060, .0505, .58, h, pittura("bordeaux", .04))
        piatta("pizza" if s < 0 else "rustici", ABRIL, s * 1.100, -.240, .0505, .54, .150, pittura("nero", .04))
    z = pannello(rett(1.50, .220, .02), pittura("bordeaux", .1, lucido=.5), .016, .100, y=-.620)
    piatta("panzerotti", ABRIL, 0, -.620, z, 1.10, .160, pittura("crema", .03))


@insegna("casarano_vaporetto")
def f():
    """Tabacchi: il vaporetto visto di fianco, bianco e nero, col fumo che esce dal fumaiolo."""
    strada((3.2, 1.55))
    bia = pittura("bianco", .15, lucido=.5)
    for k, (x, y, q) in enumerate(((.02, .44, .07), (.13, .53, .09), (.30, .60, .11), (.52, .64, .10), (.74, .665, .08))):
        sagomato([cerchio(q, 30)], .030, liscio((.74, .74, .76), .8, .05, .05), .012 + .003 * k, .014, x, y)
    sagomato([verso_su([(-.16, .22), (.02, .22), (.05, .46), (-.13, .46)])], .050, pittura("carminio", .1, lucido=.5), .020, .010)
    scatola(.200, .050, .060, pittura("nero", .1), -.040, .440, .018, .010)
    z = pannello(rett(2.10, .330, .03), bia, .040, .010, x=-.080, y=.090, smusso=.008)
    scatola(2.26, .050, .070, pittura("nero", .1, lucido=.5), -.080, .265, .010, .010)
    for k in range(9):
        sagomato([rett(.160, .180, .03)], .004, liscio((.16, .25, .32), .05, 1., 0), z, .001, -.96 + .220 * k, .090)
    a = verso_su(curva([(-1.44, -.02), (-1.30, -.36), (-1.06, -.56), (1.06, -.56), (1.36, -.24), (1.47, .06), (1.0, -.06), (0, -.09), (-1.0, -.08)], True, 8))
    z = pannello(a, pittura("nero", .12, lucido=.5), .070, .012, smusso=.020)
    filetto(a, .030, .012, pittura("carminio", .05), z)
    piatta("Vaporetto", LOBSTER, 0, -.225, z, 1.60, .270, pittura("crema", .03))
    piatta("sali e tabacchi", LOBSTER, 0, -.440, z, 1.14, .125, pittura("ocra", .03))


@insegna("casarano_gi_er")
def f():
    """Parrucchiere: la forcina, una sola, dritta sopra e a onde sotto, e il nome ci sta infilato."""
    strada((3.2, 1.4))
    met = liscio((.030, .026, .030), .15, .9, .03)
    su = [(1.20 - 2.6 * k / 30, .330, .060) for k in range(31)]
    gi = [(-1.38 + .0 + 2.58 * k / 60, -.300 + .070 * math.sin(k / 60 * 26) * min(1, k / 8), .040) for k in range(1, 61)]
    tubo(su + [(-1.46, .24, .056), (-1.49, .02, .050), (-1.46, -.22, .044)] + gi, .032, met, morbido=False)
    borchia(1.220, .330, .050, .044, met)
    borchia(gi[-1][0] + .01, gi[-1][1], .030, .044, met)
    for l, x, al, m in in_fila("GI ER", LIMELIGHT, 1.90, .460, .05):
        if l != " ":
            scritta(l, LIMELIGHT, x, .020, .012, None, al, pittura("fucsia", .08, lucido=.6), d=.050, smusso=.008)
    sul_muro("taglio · piega", LIMELIGHT, 0, -.530, 1.40, .150, pittura("bordeaux", .05))


@insegna("casarano_garibalda")
def f():
    """Pasticceria: la camicia rossa: il petto con la doppia fila di bottoni e il fazzoletto, niente facce."""
    strada((3.2, 1.45))
    ros = stoffa(tinta("#a81a1a"), .25, .1)
    z = pannello(rett(2.88, 1.20, .08), ros, .030, .010, smusso=.014)
    pla = [(-1.14, .60), (1.14, .60), (.94, -.60), (-.94, -.60)]
    sagomato([verso_su([(x, y * .97) for x, y in pla])], .012, stoffa(tinta("#bb2322"), .25, .1), z, .004)
    zp = z + .0122
    cuciti(largo_(verso_su([(x, y * .97) for x, y in pla]), -.030), pittura("oro", .03), zp, .050, .0036)
    oro = metallo("oro", .18, .1, .2)
    for s in (-1, 1):
        for k in range(5):
            y = .440 - .220 * k
            tornito([(.050, 0), (.048, .012), (.034, .026), (0, .032)], oro, s * (1.02 + .167 * y), y, zp, "Z", 24)
    sagomato([verso_su(curva([(-.52, .60), (0, .46), (.52, .60)], False, 8) + [(.52, .60), (0, .30)][1:])], .010, stoffa("verde", .2, .05), zp, .003)
    piatta("Garibalda", ABRIL, 0, .080, zp, 1.60, .310, pittura("crema", .02))
    piatta("pasticciotti", ABRIL, 0, -.220, zp, 1.00, .140, pittura("giallo", .02))
    piatta("dolci salentini", ABRIL, 0, -.410, zp, 1.10, .130, pittura("giallo", .02))


@insegna("casarano_marcellina")
def f():
    """Fiori: una fila di vasi di coccio, uno per lettera, ognuno con la sua pianta."""
    strada((3.2, 1.45))
    ver = [pittura(c, .1) for c in ("bosco", "verde", "oliva")]
    r = random.Random(20)
    coc = granuloso((.52, .21, .10), (.42, .16, .07), 20, .003)
    scatola(2.94, .070, .110, pittura("bosco", .2, legno=True), 0, -.440, .010, .010)
    for k, l in enumerate("MARCELLINA"):
        x = -1.305 + .290 * k
        sagomato([verso_su([(x - .095, -.400), (x + .095, -.400), (x + .125, -.080), (x - .125, -.080)])], .090, coc, .016, .020)
        scatola(.276, .080, .104, coc, x, -.060, .014, .016)
        piatta(l, LILITA, x, -.240, .1065, .17, .200, pittura("crema", .03))
        fi = ("rosso", "giallo", "fucsia", "bianco", "viola", "arancio", "rosa", "giallo", "rosso", "celeste")[k]
        for j in range(7):
            g = 90 + (j - 3) * 24 + r.uniform(-6, 6)
            l_ = r.uniform(.22, .34)
            sagomato([goccia(x, -.02, l_, .080, g)], .008, ver[j % 3], .030 + .0045 * j + .0004 * k, .003)
        for j in range(3):
            px, py = x + (j - 1) * .085, .270 + (.09 if j == 1 else 0) + r.uniform(-.03, .03)
            tubo([(x, 0, .040), (px, py, .050)], .005, ver[0], morbido=False)
            sagomato([ovale(.045, .045, 12)] if k % 3 else margine([goccia(0, 0, .062, .034, 72 * q) for q in range(5)], 0, .002), .014, liscio(col(fi), .5, .3, 0), .054, .005, px, py)
            sagomato([cerchio(.014, 10)], .004, liscio(col("giallo" if fi != "giallo" else "cacao"), .5, .3, 0), .068, .001, px, py)
    zt = pannello(rett(1.50, .180, .02), pittura("crema", .1, lucido=.4), .016, .010, y=-.590)
    piatta("fiori · piante", LILITA, 0, -.590, zt, 1.20, .125, pittura("bosco", .03))


@insegna("casarano_miraggio_pulito")
def f():
    """Lavanderia: le dune rosa, il sole, e il nome che trema nell'aria calda sopra la sabbia."""
    strada((3.2, 1.45))
    a = rett(2.88, 1.20, .60)
    z = pannello(a, liscio(tinta("#8fc7d8"), .4, .4, .03), .020, .010, smusso=.008)
    ritaglia([spostata(cerchio(.210, 50), .900, .250)], a, liscio(col("giallo"), .4, .4, 0), z, bordo=-.01)
    for k, (c, y, am, fa) in enumerate((("#e9b98a", -.06, .05, .4), ("#dc9a68", -.20, .06, 2.0), ("#c67c4e", -.36, .05, 3.9))):
        xs = [-1.5 + 3.0 * j / 60 for j in range(61)]
        ritaglia([[(-1.5, -.7), (1.5, -.7)] + [(x, y + am * math.sin(x * 2.6 + fa)) for x in xs[::-1]]], a, liscio(tinta(c), .7, .1, .03), z + .001 + .002 * k, d=.002, bordo=-.008)
    pi = lambda x, y: (x + .010 * math.sin(y * 60), y)
    piatta("Miraggio", PACIFICO, -.100, .240, z + .002, 1.44, .360, pittura("bianco", .02), piega=pi)
    piatta("Pulito", PACIFICO, 0, -.120, z + .0072, 1.10, .320, pittura("petrolio", .02))
    piatta("lavaggio · stiro", PACIFICO, 0, -.440, z + .0082, 1.10, .150, pittura("crema", .02))


@insegna("casarano_ripetenti_del_mare")
def f():
    """Articoli sportivi: la tavola da surf coricata, a strisce, con la pinna e un morso d'acqua sotto."""
    strada((3.2, 1.35))
    a = verso_su(curva([(-1.47, 0), (-1.20, .28), (-.50, .42), (.40, .41), (1.10, .27), (1.47, .03), (1.10, -.25), (.40, -.40), (-.50, -.42), (-1.20, -.28)], True, 10))
    z = pannello(a, liscio(col("crema"), .10, .95, .05), .050, .012, smusso=.024)
    for y0, y1, c in ((.30, .46, "petrolio"), (-.46, -.30, "arancio")):
        ritaglia([[(-1.6, y0), (1.6, y0), (1.6, y1), (-1.6, y1)]], a, liscio(col(c), .10, .95, .03), z, bordo=-.025)
    for s, c in ((-1, "arancio"), (1, "petrolio")):
        for k in range(3):
            ritaglia([spostata(rett(.040, 1.0, .001), s * (1.18 + .065 * k), 0, 14)], a, liscio(col(c), .10, .95, .03), z + .0008, bordo=-.025)
    piatta("Ripetenti", MOLLE, -.060, .130, z + .001, 1.50, .290, pittura("petrolio", .03))
    piatta("DEL MARE", RACING, .020, -.130, z + .001, 1.10, .170, pittura("arancio", .03))
    sul_muro("articoli sportivi", RACING, 0, -.540, 1.40, .135, pittura("petrolio", .05))


@insegna("casarano_colpo_di_sole")
def f():
    """Pizzeria: il sole che spacca il muro: crepe tutto attorno, mezza sfera gialla e il nome dentro."""
    strada((3.2, 1.6))
    r = random.Random(16)
    ner = liscio((.06, .045, .035), .9, 0, 0)
    for k in range(18):
        t = 2 * math.pi * (k + .5) / 18
        p, x, y = [], 1.08 * math.cos(t), .46 * math.sin(t)
        n = 5
        for j in range(n + 1):
            p.append((max(-1.5, min(1.5, x)), max(-.76, min(.76, y))))
            x += .085 * math.cos(t) + r.uniform(-.035, .035)
            y += .055 * math.sin(t) + r.uniform(-.035, .035)
        for j in range(n):
            sagomato([riga([p[j], p[j + 1]], .020 - .0036 * j)], .0006, ner, .002 + .0001 * k, .0001)
    for k in range(20):
        t = 2 * math.pi * k / 20
        g = math.degrees(math.atan2(.50 * math.sin(t), 1.10 * math.cos(t)))
        sagomato([verso_su(spostata([(0, -.060), (.240, 0), (0, .060)], 1.06 * math.cos(t), .48 * math.sin(t), g))], .030, pittura("arancio", .1, lucido=.5), .012, .008)
    z = pannello(ovale(1.14, .550, 120), liscio(col("giallo"), .2, .8, .05), .070, .016, smusso=.040)
    piatta("Colpo", TITAN, 0, .230, z, .96, .240, pittura("carminio", .03))
    piatta("di Sole", TITAN, 0, -.050, z, 1.40, .290, pittura("carminio", .03))
    piatta("pizze · rustici · panzerotti", FREDOKA, 0, -.310, z, 1.26, .110, pittura("cacao", .03))


@insegna("casarano_danicafe")
def f():
    """Bar: il timbro sulla macchia di caffè: la tazza ha lasciato il cerchio e dentro c'è il nome."""
    strada((3.2, 1.45))
    a = rett(2.88, 1.22, .02)
    z = pannello(a, liscio(col("panna"), .6, .2, .08), .020, .010)
    for x, y, q, w in ((-.870, .060, .440, .036), (.960, -.150, .340, .026), (.640, .330, .200, .018)):
        b = [(x + (q + .006 * math.sin(7 * t) + .004 * math.sin(13 * t)) * math.cos(t), y + (q + .006 * math.sin(7 * t)) * math.sin(t)) for t in (2 * math.pi * k / 90 for k in range(90))]
        e = [(x + (q - w * (.75 + .25 * math.sin(3 * t + x))) * math.cos(t), y + (q - w * (.75 + .25 * math.sin(3 * t + x))) * math.sin(t)) for t in (2 * math.pi * k / 90 for k in range(90))]
        sagomato([b, e[::-1]], .0006, liscio((.50, .29, .14), .6, .2, 0), z + .0002 * (x > .7), .0001)
    r = random.Random(4)
    for k in range(22):
        ritaglia([spostata(cerchio(r.uniform(.006, .024), 14), r.uniform(-1.3, 1.3), r.uniform(-.55, .55))], a, liscio((.46, .26, .12), .6, .2, 0), z + .0004, bordo=-.004)
    piatta("Danicafè", SANSITA, 0, .070, z + .0016, 2.10, .400, pittura((.13, .050, .020), .03))
    piatta("caffè · aperitivi", SANSITA, 0, -.330, z + .0016, 1.30, .145, pittura("carminio", .03))


@insegna("casarano_giallo_limone")
def f():
    """Giocattoli: il trenino di legno: la locomotiva e quattro vagoncini gialli che portano le lettere."""
    strada((3.2, 1.45))
    leg = vero("coated_pine_02", .5, tinge=(.76, .56, .30), forza=.5, luce=1.4)
    gia, ros, blu, ver = (pittura(c, .1, lucido=.5, legno=True) for c in ("giallo", "rosso", "blu", "verde"))
    def ruote(xs, y=-.420):
        for x in xs:
            sagomato([cerchio(.088, 36)], .050, ros, .050, .012, x, y)
            sagomato([cerchio(.030, 20)], .016, leg, .098, .005, x, y)
    scatola(1.06, .120, .060, leg, -.900, -.330, .020, .010)
    scatola(.340, .560, .080, ros, -1.240, .010, .020, .014)
    scatola(.420, .070, .100, blu, -1.240, .320, .016, .012)
    tornio_x([(0, -1.06), (.200, -1.06), (.210, -1.04), (.210, -.46), (.160, -.40), (0, -.39)], ver, 0, -.080, .020)
    scatola(.110, .230, .070, gia, -.560, .210, .020, .012)
    scatola(.170, .050, .080, gia, -.560, .330, .016, .010)
    sagomato([rett(.180, .200, .03)], .004, liscio((.14, .24, .32), .05, 1., 0), .100, .001, -1.240, .110)
    ruote((-1.25, -.90, -.55))
    scatola(1.66, .100, .060, leg, .610, -.340, .020, .010)
    z = pannello(rett(1.70, .640, .03), gia, .080, .020, x=.610, y=.030, smusso=.014)
    piatta("GIALLO", LILITA, .610, .180, z, 1.40, .240, pittura("verde", .03))
    piatta("LIMONE", LILITA, .610, -.110, z, 1.46, .250, pittura("rosso", .03))
    ruote((-.06, .610, 1.28))
    scatola(.120, .040, .030, leg, -.310, -.330, .030, .005)
    zt = pannello(rett(1.70, .170, .02), pittura("crema", .1, lucido=.4), .016, .010, x=.100, y=-.605)
    piatta("giochi · giocattoli", FREDOKA, .100, -.605, zt, 1.50, .115, pittura("blu", .03))


@insegna("casarano_direttissima")
def f():
    """Forno: il tabellone delle partenze alla stazione, con le palette nere che girano."""
    strada((3.2, 1.45))
    z = pannello(rett(2.92, 1.24, .03), metallo("alluminio", .4, .2, .3), .050, .010, smusso=.010)
    pal, gia = liscio((.026, .026, .030), .35, .4, .05), pittura("giallo", .0)
    def riga_(t, x0, y, w, h, c, q):
        for k, l in enumerate(t):
            x = x0 + (k + .5) * w
            zz = pannello(rett(w - .012, h, .008), pal, .008, z, x=x, y=y, smusso=.002)
            if l != " ":
                piatta(l, OVERPASS, x, y, zz, w * .74, q, c, peso=800)
            scatola(w - .012, .006, .0008, liscio((0, 0, 0), .9, 0, 0), x, y, zz + .0012, 0)
    riga_("DIRETTISSIMA", -1.380, .250, .230, .420, gia, .280)
    riga_("FORNO A LEGNA", -1.380, -.170, .140, .220, pittura("bianco", .0), .125)
    riga_("18:30", .610, -.170, .154, .220, pittura("bianco", .0), .125)
    riga_("PANE CALDO   BIN 1", -1.380, -.440, .140, .200, pittura("bianco", .0), .110)
    for k in range(2):
        sagomato([cerchio(.040, 20)], .006, liscio(col("verde" if k else "rosso"), .1, .9, 0), z, .002, 1.24 + .11 * k, -.440)


@insegna("casarano_le_palmente")
def f():
    """Bar: una foglia di palma sola, lunga quanto l'insegna, tagliata nella lamiera verde."""
    strada((3.2, 1.6))
    ver = [liscio(c, .3, .6, .08) for c in ((.040, .20, .085), (.055, .26, .11), (.030, .16, .070))]
    ne = lambda u: (-1.30 + 2.60 * u, -.30 + .62 * math.sin(u * 2.2) * .8)
    for k in range(24):
        u = .04 + .94 * k / 23
        x, y = ne(u)
        x1, y1 = ne(u + .01)
        g = math.degrees(math.atan2(y1 - y, x1 - x))
        for s in (-1, 1):
            l = .66 * math.sin(math.pi * (.16 + .74 * u)) + .08
            a = g + s * (64 - 34 * u)
            ex, ey = x + l * math.cos(math.radians(a)), y + l * math.sin(math.radians(a))
            f_ = min(1, (.72 - y) / max(1e-6, ey - y) if ey > .72 else 1, (-.72 - y) / min(-1e-6, ey - y) if ey < -.72 else 1, (1.46 - x) / max(1e-6, ex - x) if ex > 1.46 else 1)
            sagomato([goccia(x, y, l * f_, .100, a)], .012, ver[(k + (s > 0)) % 3], .012 + .002 * (k % 5), .004)
    tubo([(*ne(k / 20), .036) for k in range(21)], .018, liscio((.42, .36, .12), .4, .4, .05), morbido=False)
    zt = pannello(rett(2.20, .560, .28), pittura("crema", .1, lucido=.5), .020, .052, y=-.020, smusso=.008)
    piatta("Le Palmente", LOBSTER, 0, .070, zt, 1.80, .300, pittura("bosco", .03))
    piatta("colazioni · centrifugati", LOBSTER, 0, -.170, zt, 1.34, .125, pittura("arancio", .03))


@insegna("casarano_pappagallo")
def f():
    """Scarpe: un'ala di pappagallo aperta, file di penne rosse, gialle, verdi e blu."""
    strada((3.2, 1.1))
    for j, (c, l, y0) in enumerate((("blu", .62, .10), ("verde", .50, .18), ("giallo", .38, .26), ("rosso", .28, .34))):
        m = [liscio(tuple(v * q for v in col(c)), .35, .5, .05) for q in (1., .82, 1.15)]
        n = 20 + j * 2
        for k in range(n):
            u = k / (n - 1)
            x = -1.34 + 2.60 * u
            g = -118 + 50 * u
            y = y0 + .10 * math.sin(math.pi * u)
            l_ = min(l, (.495 + y) / max(.2, -math.sin(math.radians(g))))
            ex = x + l_ * math.cos(math.radians(g))
            if abs(ex) > 1.45:
                l_ *= .55
            sagomato([spostata(raccorda([(0, -.05), (l_ * .8, -.060), (l_, 0), (l_ * .8, .060), (0, .05)], .03), x, y, g)], .010, m[k % 3], .010 + .010 * j + .0016 * (k % 4), .004)
    sagomato([verso_su(curva([(-1.44, .30), (-1.0, .46), (0, .495), (1.0, .46), (1.44, .30), (1.0, .30), (0, .35), (-1.0, .30)], True, 8))], .030, liscio(col("rosso"), .35, .5, .05), .050, .012)
    zt = pannello(rett(2.20, .400, .20), pittura("notte", .08, lucido=.5), .014, .064, y=-.060, smusso=.005)
    piatta("Pappagallo", LILITA, 0, .005, zt, 1.80, .270, pittura("crema", .02))
    piatta("scarpe · borse", LILITA, 0, -.195, zt, .80, .100, pittura("giallo", .02))


@insegna("casarano_pane_poesia")
def f():
    """Forno: la penna d'oca che è una spiga, e la riga che ha appena scritto col nome."""
    strada((3.2, 1.55))
    oro = pittura("oro", .05)
    z = pannello(rotta(2.84, 1.16, .006, .07, 9), liscio(tinta("#ecd9ae"), .8, .05, .2), .012, .010, smusso=.002)
    piatta("Pane", GREAT, -.620, .290, z, 1.10, .380, pittura("nero", .03), grasso=.011)
    piatta("& Poesia", GREAT, -.160, -.150, z, 1.50, .380, pittura("nero", .03), grasso=.011)
    piatta("pane di grano duro · taralli", PLAYFAIR, -.120, -.445, z, 1.80, .120, pittura("carminio", .03))
    ax = lambda u: (.78 + .52 * u + .05 * math.sin(u * 3), -.20 + .86 * u)
    gra = metallo("oro", .3, .15, .25)
    tubo([(*ax(k / 12), z + .030) for k in range(13)], .010, gra, morbido=False)
    for k in range(9):
        u = .36 + .070 * k
        x, y = ax(u)
        for s in (-1, 1):
            g = 59 + s * 30
            sagomato([goccia(x, y, .150, .064, g)], .020, gra, z + .022, .008)
    sagomato([goccia(ax(1.02)[0], ax(1.02)[1], .150, .060, 60)], .020, gra, z + .024, .008)
    x, y = ax(0)
    sagomato([verso_su([(x - .05, y - .085), (x + .026, y + .002), (x - .012, y + .030)])], .012, pittura("nero", .03), z + .020, .003)
    sagomato([curva([(.66, -.28), (.70, -.33), (.76, -.30), (.72, -.25)])], .0008, pittura("nero", .03), z, .0001)


@insegna("casarano_ferramenta_del_gusto")
def f():
    """Trattoria: la chiave inglese stesa per largo, tutta d'un pezzo, col nome stampato nell'acciaio."""
    strada((3.2, 1.35))
    acc = metallo("cromo", .28, .15, .3)
    bo = verso_su([(-1.60, -.170), (-.96, -.190), (-.90, 0), (-.96, .190), (-1.60, .170)])
    sagomato([rett(1.60, .560, .03)], .049, acc, .012, .010, .18, 0)
    sagomato(margine([spostata(cerchio(.500, 60), -1.00, 0)], 0, .004, meno=[bo]), .052, acc, .012, .010)
    sagomato([cerchio(.390, 60)], .050, acc, .012, .010, 1.07, 0)
    sagomato([poligono(6, .215)], .0008, liscio((.03, .03, .034), .6, .2, 0), .0630, .0001, 1.07, 0)
    z = .0622
    zt = pannello(rett(1.50, .460, .05), liscio(col("carminio"), .2, .7, .1), .006, z, x=-.020, smusso=.002)
    piatta("FERRAMENTA", STAAT, -.020, .100, zt, 1.34, .205, pittura("crema", .03), spazio=.02)
    piatta("DEL GUSTO", STAAT, -.020, -.110, zt, 1.20, .170, pittura("giallo", .03), spazio=.02)
    sul_muro("ciceri e tria · orecchiette", STAAT, 0, -.560, 2.00, .135, pittura("carminio", .05))


@insegna("casarano_usato_garantito")
def f():
    """Cucina di casa: il fondo della padella di ferro, nero di vent'anni, col nome grattato via."""
    strada((3.2, 1.5))
    fer = granuloso((.045, .040, .038), (.085, .060, .045), 9, .004, .3)
    sagomato([verso_su(curva([(.20, -.12), (.90, -.09), (1.40, -.12), (1.47, 0), (1.40, .12), (.90, .09), (.20, .12)], True, 6))], .040, metallo("ferro", .45, .3, .4), .020, .016)
    sagomato([cerchio(.040, 20)], .0008, liscio((.8, .76, .66), .8, 0, 0), .0605, .0001, 1.370, 0)
    a = spostata(ovale(1.16, .690, 120, .95), -.300, 0)
    sagomato([a], .060, fer, .010, .024)
    z = pannello(largo_(a, -.060), fer, .010, .066, smusso=.004)
    filetto(largo_(a, -.060), .030, .008, metallo("rame", .3), z)
    piatta("USATO", STAAT, -.300, .200, z, 1.30, .300, pittura("crema", .18), spazio=.02)
    piatta("GARANTITO", STAAT, -.300, -.120, z, 1.72, .290, pittura("arancio", .12), spazio=.02)
    piatta("cucina di casa", STAAT, -.300, -.390, z, 1.00, .130, pittura("crema", .1), spazio=.02)


@insegna("casarano_la_vita_amara")
def f():
    """Bar: la bustina di zucchero, di carta, strappata da un lato, e dentro non c'è niente."""
    strada((3.2, 1.05))
    a = [(-1.44, -.460), (1.28, -.460)] + [(1.28 + (.055 if k % 2 else -.01) + .012 * (k % 3), -.400 + .085 * k) for k in range(10)] + [(1.28, .460), (-1.44, .460)]
    z = pannello(a, liscio(col("bianco"), .6, .2, .08), .020, .010, smusso=.006)
    for x in (-1.400, -1.370, -1.340, -1.310):
        scatola(.008, .900, .002, liscio((.70, .70, .70), .6, .2, 0), x, 0, z, .0005)
    b = [(-1.240, -.400), (1.060, -.400), (1.060, .400), (-1.240, .400)]
    sagomato([b], .0006, pittura((.16, .065, .030), .03), z, .0001)
    figura_("coffee-cup", -.960, .020, z + .001, .430, pittura("crema", .02))
    piatta("La Vita Amara", PLAYBALL, .190, .090, z + .001, 1.58, .320, pittura("crema", .02))
    piatta("caffè leccese · rustici", JOSEFINO, .190, -.235, z + .001, 1.40, .125, pittura("ocra", .02))
    r = random.Random(4)
    for k in range(16):
        scatola(.014, .014, .010, liscio(col("bianco"), .3, .6, 0), r.uniform(1.36, 1.47), r.uniform(-.48, -.1), .010, .002, r.uniform(0, 90))


costruisci_tutte()
