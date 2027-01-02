"""Le insegne di Galatone rifatte, prima parte (settantunesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("galatone_da_santinello")
def f():
    """Trattoria: l'ex voto, il cuore d'argento coi raggi e la fiamma. Per grazia ricevuta: una porzione doppia."""
    strada((3.2, 1.6))
    ar, oro = metallo("alluminio", .14, .2, .3), metallo("oro", .18, .15, .2)
    for k in range(44):
        t = 2 * math.pi * (k + .5) / 44
        c, s = math.cos(t), math.sin(t)
        l = 1.0 if k % 2 else .84
        x, y = .60 * c, -.02 + .40 * s
        x1, y1 = 1.46 * l * c, -.02 + .70 * l * s
        n = (-s * .050, c * .050)
        sagomato([verso_su([(x - n[0], y - n[1]), (x1, y1), (x + n[0], y + n[1])])], .016, oro, .012 + .003 * (k % 2), .005)
    cu = curva([(0, -.66), (-.50, -.34), (-.92, .02), (-1.00, .30), (-.78, .50), (-.38, .50), (0, .28), (.38, .50), (.78, .50), (1.00, .30), (.92, .02), (.50, -.34)], True, 9)
    z = pannello(verso_su(cu), ar, .100, .030, smusso=.060)
    i = largo_(verso_su(cu), -.085)
    z = pannello(largo_(verso_su(cu), -.085), liscio(col("carminio"), .12, .9, .03), .010, z - .003, smusso=.004)
    for a, l, m, zz in ((0, .30, "carminio", .10), (22, .22, "arancio", .11), (-22, .22, "arancio", .112)):
        sagomato([goccia(0, .36, l + .08, .15, 90 + a)], .020, liscio(col(m), .2, .7, .03), zz, .008)
    piatta("da Santinello", YESTER, 0, .080, z, 1.32, .270, pittura("crema", .03), grasso=.008)
    piatta("ciceri e tria", JOSEFINO, 0, -.180, z, .80, .120, pittura("giallo", .03), peso=700)
    piatta("orecchiette", JOSEFINO, 0, -.315, z, .54, .100, pittura("giallo", .03), peso=700)


@insegna("galatone_gli_ozi_di_capua")
def f():
    """Tabacchi: l'elefante di Annibale, parcheggiato. Il padrone è in ozio, e il nome sta sulla gualdrappa."""
    strada((3.2, 1.6))
    gr = liscio((.30, .31, .34), .5, .3, .05)
    figura_("elephant", 0, .020, .012, 1.66, gr, d=.060)
    for s in (-1, 1):
        for k in range(3):
            sagomato([goccia(s * (1.02 + .17 * k), -.72, .46 - .05 * k, .15, 90 - s * (18 + 9 * k))], .020, liscio((.10, .30 - .03 * k, .09), .5, .3, .05), .012 + .006 * k, .007)
    a = [(-1.36, .30), (1.36, .30), (1.36, -.16)] + [(1.36 - 2.72 * (j + .5) / 9, -.25 if j % 2 == 0 else -.16) for j in range(9)] + [(-1.36, -.16)]
    z = pannello(verso_su(a), stoffa("carminio", .1, .04), .030, .090, smusso=.010)
    for y in (.245, -.115):
        sagomato([rett(2.62, .026, .004)], .004, stoffa("giallo", .05, .03), z, .001, 0, y)
    for j in range(0, 9, 2):
        borchia(1.36 - 2.72 * (j + .5) / 9, -.262, .100, .030, metallo("oro", .2))
    piatta("Gli Ozi di Capua", CINZEL, 0, .065, z, 2.44, .240, pittura("crema", .03), grasso=.006)
    sul_muro("sali", CINZEL, -1.180, .560, .46, .170, pittura("bordeaux", .05), peso=800)
    sul_muro("tabacchi", CINZEL, 1.120, .560, .66, .150, pittura("bordeaux", .05), peso=800)


@insegna("galatone_vecchia_martinica")
def f():
    """Salumeria: la mappa dell'isola, strappata, col tratteggio e la croce: il tesoro è un prosciutto."""
    strada((3.2, 1.5))
    r = random.Random(21)
    b = []
    for (x0, y0), (x1, y1) in (((-1.44, -.62), (1.44, -.66)), ((1.44, -.66), (1.42, .64)), ((1.42, .64), (-1.42, .66)), ((-1.42, .66), (-1.44, -.62))):
        n = 16 if abs(x1 - x0) > 1 else 8
        for j in range(n):
            b.append((x0 + (x1 - x0) * j / n + r.uniform(-.022, .022), y0 + (y1 - y0) * j / n + r.uniform(-.026, .026)))
    z = pannello(verso_su(b), granuloso((.84, .68, .40), (.64, .45, .20), 9, .006, .9), .016, .020, smusso=.003)
    i = verso_su(curva([(-1.24, .02), (-1.02, .38), (-.5, .50), (.02, .42), (.5, .50), (.98, .34), (1.22, .06), (1.04, -.28), (.58, -.36), (.1, -.30), (-.42, -.40), (-.96, -.34)], True, 8))
    sagomato([largo_(i, .045)], .0006, pittura((.30, .50, .52), .1), z, .0001)
    sagomato([largo_(i, .020)], .0006, pittura((.66, .48, .22), .1), z + .0007, .0001)
    sagomato([i], .0006, pittura((.90, .78, .50), .1), z + .0014, .0001)
    zz = z + .0021
    piatta("Vecchia", RYE, -.300, .250, zz, 1.00, .220, pittura("bordeaux", .04))
    piatta("Martinica", RYE, -.060, -.030, zz, 1.50, .290, pittura("bordeaux", .04))
    for j in range(8):
        t = j / 7
        sagomato([rett(.060, .018, .003)], .0008, pittura("carminio", .03), zz, .0001, -.70 + 1.36 * t, -.240 + .035 * math.sin(t * 9), 10 * math.cos(t * 9))
    for g in (45, -45):
        sagomato([rett(.170, .038, .004)], .0008 + .0003 * (g > 0), pittura("carminio", .03), zz, .0001, .860, -.190, g)
    figura_("ham-shank", .930, .220, zz, .330, pittura("mattone", .04))
    piatta("salumi · formaggi · pane", JOSEFINO, 0, -.540, z, 1.90, .115, pittura("petrolio", .04), peso=700)


@insegna("galatone_nevergreen")
def f():
    """Fiori: il prato sintetico arrotolato, verde per contratto, con le margherite già incluse."""
    strada((3.2, 1.35))
    r = random.Random(5)
    ve = [liscio(c, .6, .2, .04) for c in ((.08, .34, .06), (.12, .44, .08), (.06, .26, .05), (.18, .50, .10))]
    sagomato([rett(2.50, .980, .02)], .030, liscio((.05, .20, .04), .8, .1, 0), .012, .004, .160, 0)
    for k in range(760):
        x, y = r.uniform(-.98, 1.38), r.uniform(-.47, .44)
        if abs(x - .22) < .92 and abs(y + .02) < .30:
            continue
        sagomato([goccia(x, y, r.uniform(.06, .11), .016, 90 + r.uniform(-34, 34))], .004, ve[k % 4], .0425 + .00003 * k, .001)
    sagomato([rett(.490, 1.08, .03)], .100, ve[0], .012, .020, -1.200, 0)
    for k in range(420):
        x, y = r.uniform(-.235, .235), r.uniform(-.52, .48)
        sagomato([goccia(-1.20 + x, y, r.uniform(.05, .09), .016, 90 + r.uniform(-34, 34))], .004, ve[(k + int(x > 0)) % 4], .1125 - .9 * x * x + .00003 * k, .001)
    for x, y in ((-.60, .36), (1.24, .34), (1.28, -.34), (-.62, -.38), (.40, .38), (-1.18, .20), (-1.26, -.30), (.86, -.40)):
        zz = .140 if x < -1 else .072
        for g in range(7):
            sagomato([goccia(x, y, .070, .034, g * 360 / 7)], .006, liscio(col("bianco"), .5, .2, .02), zz + .0008 * g, .002)
        borchia(x, y, zz + .008, .020, liscio(col("giallo"), .5, .3, .02))
    z = pannello(rett(1.78, .540, .04), liscio(col("crema"), .3, .5, .04), .020, .060, x=.220, y=-.010, smusso=.005)
    piatta("NEVERGREEN", TITAN, .220, .075, z, 1.58, .250, pittura("bosco", .03))
    piatta("fiori · piante", JOSEFINO, .220, -.160, z, .96, .130, pittura("carminio", .03), peso=700)


@insegna("galatone_sciascia")
def f():
    """Bar: il thermos da spiaggia, scozzese, coricato: dentro il ghiaccio resiste fino a sera."""
    strada((3.2, 1.25))
    a = verso_su(raccorda([(-1.16, .46), (.74, .46), (.90, .32), (.90, -.32), (.74, -.46), (-1.16, -.46), (-1.16, .46)], .06)[:-1])
    z = pannello(a, liscio(col("carminio"), .18, .8, .05), .110, .012, smusso=.060)
    for k in range(8):
        x = -1.02 + .245 * k
        ritaglia([spostata(rett(.090, 2, .001), x, 0)], a, liscio(col("notte"), .2, .7, .04), z - .002, d=.0026, bordo=-.030)
        ritaglia([spostata(rett(.018, 2, .001), x + .110, 0)], a, liscio(col("giallo"), .2, .7, .04), z - .002, d=.0032, bordo=-.030)
    for y in (-.33, .33):
        ritaglia([spostata(rett(4, .070, .001), 0, y)], a, liscio(col("bosco"), .2, .7, .04), z - .002, d=.0038, bordo=-.030)
        ritaglia([spostata(rett(4, .014, .001), 0, y * .80)], a, liscio(col("crema"), .2, .7, .04), z - .002, d=.0044, bordo=-.030)
    al = metallo("alluminio", .14, .15, .2)
    sagomato([rett(.100, .960, .03)], .120, al, .010, .030, -1.200, 0)
    sagomato([rett(.080, .700, .02)], .120, al, .012, .024, .930, 0)
    sagomato([verso_su(raccorda([(.97, .31), (1.38, .26), (1.38, -.26), (.97, -.31), (.97, .31)], .05)[:-1])], .100, liscio(col("crema"), .2, .8, .04), .014, .044)
    sagomato([rett(.050, .580, .02)], .110, liscio(col("crema"), .2, .8, .04), .012, .020, 1.400, 0)
    zt = pannello(rett(1.62, .500, .06), liscio(col("crema"), .2, .7, .04), .012, z + .002, x=-.150, smusso=.003)
    piatta("Sciascià", LOBSTER, -.150, .060, zt, 1.34, .330, pittura("carminio", .03))
    piatta("caffè in ghiaccio · panini", JOSEFINO, -.150, -.175, zt, 1.42, .110, pittura("notte", .03), peso=700)


@insegna("galatone_movida_lenta")
def f():
    """Bar: l'audiocassetta col nastro uscito: la movida c'è, ma prima va riavvolta con la matita."""
    strada((3.2, 1.5))
    z = pannello(rett(2.20, 1.26, .09), liscio(col("petrolio"), .2, .7, .05), .070, .012, x=-.320, y=.060, smusso=.018)
    zt = pannello(rett(2.00, .800, .06), liscio(col("crema"), .3, .5, .05), .008, z, x=-.320, y=.160, smusso=.003)
    for k, c in enumerate(("carminio", "arancio", "giallo")):
        sagomato([rett(2.00, .060, .002)], .001, pittura(c, .03), zt, .0002, -.320, -.060 - .066 * k)
    sagomato([rett(1.00, .250, .12)], .003, liscio((.03, .03, .035), .2, .7, .03), zt + .0015, .001, -.320, -.110)
    for s in (-1, 1):
        sagomato([cerchio(.100, 40)], .010, liscio(col("bianco"), .2, .7, .03), zt + .004, .003, -.320 + s * .330, -.110)
        sagomato([cerchio(.056, 30)], .003, liscio((.03, .03, .035), .4, .5, 0), zt + .0145, .001, -.320 + s * .330, -.110)
        for g in range(6):
            t = math.radians(60 * g + 12)
            sagomato([rett(.026, .018, .002)], .006, liscio(col("bianco"), .2, .7, .03), zt + .015, .001, -.320 + s * .330 + .048 * math.cos(t), -.110 + .048 * math.sin(t), 60 * g + 12)
    sagomato([verso_su([(-.98, -.56), (.34, -.56), (.24, -.34), (-.88, -.34)])], .014, liscio(col("petrolio"), .2, .7, .05), z, .005)
    for x in (-1.32, .68):
        for y in (-.49, .61):
            bullone(x, y, z, .030, metallo("alluminio"))
    na = liscio((.10, .045, .025), .12, .9, .02)
    tubo([(-.60, -.56, .060), (-.50, -.68, .050), (-.10, -.66, .030), (.50, -.70, .030), (.94, -.60, .030), (1.10, -.30, .030), (.96, -.10, .030), (1.20, .06, .030), (1.42, -.14, .030), (1.36, -.46, .030), (1.10, -.56, .034), (1.20, -.30, .040), (1.40, .24, .030), (1.20, .46, .030), (1.00, .30, .030), (1.20, .20, .036), (1.44, .50, .030), (1.30, .66, .030)], .013, na)
    piatta("Movida Lenta", PACIFICO, -.320, .350, zt, 1.80, .320, pittura("petrolio", .03))
    piatta("aperitivi · musica", JOSEFINO, -.320, -.450, z + .0145, .94, .110, pittura("crema", .03), peso=700)


@insegna("galatone_mimi_e_coco")
def f():
    """Bar: i due bicchieri col filo: di qua Mimì, di là Cocò. Pronto, mi senti? Sì, sto qui."""
    strada((3.2, 1.3))
    for s, t, c in ((-1, "Mimì", "carminio"), (1, "Cocò", "petrolio")):
        a = verso_su([(s * 1.46, .50), (s * .36, .36), (s * .36, -.28), (s * 1.46, -.42)])
        z = pannello(a, liscio(col("crema"), .3, .5, .04), .090, .012, smusso=.040)
        sagomato([verso_su([(s * 1.40, .52), (s * 1.47, .53), (s * 1.47, -.45), (s * 1.40, -.44)])], .110, liscio(col("bianco"), .25, .6, .03), .010, .024)
        for v in (.05, .87):
            x0, x1 = s * (.36 + 1.10 * v), s * (.36 + 1.10 * (v + .07))
            q = lambda x: (.36 + .14 * (abs(x) - .36) / 1.10, -.28 - .14 * (abs(x) - .36) / 1.10)
            sagomato([verso_su([(x0, q(x0)[0] - .045), (x1, q(x1)[0] - .045), (x1, q(x1)[1] + .045), (x0, q(x0)[1] + .045)])], .003, pittura(c, .03), z, .001)
        piatta(t, LOBSTER, s * .900, .060, z, .66, .330, pittura(c, .03))
    co = corda_((.80, .70, .48))
    tubo([(-.37, .04, .060), (-.20, -.02, .050), (0, -.04, .050), (.20, -.02, .050), (.37, .04, .060)], .014, co)
    scritta("e", LOBSTER, 0, .200, .012, None, .220, liscio(col("bordeaux"), .3, .5, .05), d=.030, smusso=.004)
    sul_muro("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.560, 2.20, .130, pittura("bordeaux", .05), peso=700)


@insegna("galatone_negroni_sbagliato")
def f():
    """Pub: il bersaglio delle freccette, e le freccette tutte fuori. Sbagliato, ma con stile."""
    strada((3.2, 1.6))
    x, y = -.900, .020
    fa = (("nero", .580), ("bosco", .470), ("crema", .440), ("carminio", .290), ("crema", .260), ("bosco", .110), ("carminio", .055))
    sagomato([cerchio(.600, 90)], .040, liscio((.05, .05, .055), .5, .3, .05), .012, .010, x, y)
    for i, (c, q) in enumerate(fa):
        sagomato([cerchio(q, 80)], .002, pittura(c, .05), .0524 + .0021 * i, .0004, x, y)
    for k in range(0, 20, 2):
        t0, t1 = math.radians(18 * k - 9), math.radians(18 * k + 9)
        for q0, q1 in ((.300, .436), (.120, .256)):
            sagomato([verso_su([(q0 * math.cos(t0), q0 * math.sin(t0)), (q1 * math.cos(t0), q1 * math.sin(t0)), (q1 * math.cos(t1), q1 * math.sin(t1)), (q0 * math.cos(t1), q0 * math.sin(t1))])], .0008, pittura("nero", .05), .0672, .0002, x, y)
    for k in range(20):
        t = math.radians(18 * k + 9)
        piatta(str(k + 1), OSWALD, x + .525 * math.cos(t), y + .525 * math.sin(t), .0548, .07, .062, pittura("crema", .03), peso=700)
    for fx, fy, g, c in ((-.170, .525, 28, "carminio"), (1.06, -.36, 24, "petrolio")):
        t = math.radians(g)
        d = (math.cos(t), math.sin(t))
        P = lambda u, zz: (fx + d[0] * u, fy + d[1] * u, zz)
        tubo([P(-.09, .020), P(0, .060)], .006, metallo("alluminio"), morbido=False)
        tubo([P(0, .060), P(.14, .090)], .018, metallo("ottone", .2), morbido=False)
        if c:
            tubo([P(.14, .090), P(.24, .105)], .008, metallo("alluminio"), morbido=False)
            for s in (-1, 1):
                n = (-d[1] * s, d[0] * s)
                q = [(fx + d[0] * u + n[0] * w, fy + d[1] * u + n[1] * w) for u, w in ((.22, 0), (.27, .060), (.39, .060), (.36, 0))]
                sagomato([verso_su(q)], .006, liscio(col(c), .3, .5, .03), .106, .002)
    scritta("Negroni", KAUSHAN, .580, .260, .012, 1.62, .400, liscio(col("carminio"), .25, .6, .05), d=.034, smusso=.005)
    scritta("Sbagliato", KAUSHAN, .620, -.140, .012, 1.60, .360, liscio(col("arancio"), .25, .6, .05), d=.034, smusso=.005, gradi=-4)
    sul_muro("birre · panini", OSWALD, .440, -.620, 1.30, .170, pittura("bosco", .05), peso=700)


@insegna("galatone_san_bastianello")
def f():
    """Bar: il martirio dell'oliva: tre stecchini che la trapassano, e lei sorniona nell'aperitivo."""
    strada((3.2, 1.5))
    z = pannello(ovale(1.040, .480, 90, .85), liscio(tinta("#7d8f2c"), .10, .9, .03), .130, .012, smusso=.080)
    le = vero("oak_veneer_01", .4, forza=.3, luce=1.3)
    for x0, y0, x1, y1, c in ((-.74, .30, -1.36, .62, "carminio"), (.0, .44, .0, .58, "giallo"), (.74, .30, 1.36, .62, "petrolio")):
        tubo([(x0, y0, .110), (x1, y1, .110)], .016, le, morbido=False)
        tornito([(0, 0), (.050, .02), (.062, .05), (.050, .08), (0, .10)], liscio(col(c), .1, .9, .03), x1, y1, .060, "Z", 26)
        x2, y2 = -x0 * 1.02, -y0 * 1.06
        if x0:
            tubo([(x2, y2, .100), (x2 - (x1 - x0) * .62, y2 - (y1 - y0) * .62, .060)], .016, le, morbido=False)
        else:
            tubo([(0, -.45, .100), (0, -.62, .060)], .016, le, morbido=False)
    sagomato([ovale(.085, .150, 40)], .012, liscio((.16, .20, .03), .4, .4, 0), z - .034, .004, .850, 0)
    sagomato([ovale(.066, .128, 40)], .040, liscio(col("carminio"), .08, .9, .03), z - .030, .018, .852, 0)
    piatta("San Bastianello", OLEO, -.110, .060, z, 1.56, .310, pittura("crema", .03))
    piatta("caffè · aperitivi", OLEO, -.110, -.210, z, 1.06, .140, pittura("giallo", .03))


@insegna("galatone_mamma_tua")
def f():
    """Trattoria: la ciabatta di mamma, in volo. Ha la mira migliore di tutta la provincia."""
    strada((3.2, 1.5))
    ce = liscio(col("bordeaux"), .4, .4, .04)
    for y, x0, x1 in ((.42, -1.46, -1.02), (.20, -1.40, -1.10), (-.06, -1.47, -1.12), (-.30, -1.38, -.98), (-.52, -1.44, -.84)):
        tubo([(x0, y, .024), (x1, y + .05, .024)], .016, ce, morbido=False)
    G = 7
    su = curva([(-.98, .0), (-.90, .30), (-.50, .36), (.10, .34), (.70, .46), (1.24, .36), (1.44, .02), (1.24, -.34), (.70, -.44), (.10, -.33), (-.50, -.36), (-.90, -.30)], True, 8)
    sagomato([spostata(verso_su(su), 0, 0, G)], .070, vero("brown_leather", .7, forza=.4, luce=1.5), .012, .020)
    sagomato([spostata(largo_(verso_su(su), -.055), 0, 0, G)], .006, stoffa("cipria", .1, .04), .083, .002)
    fa = curva([(.02, .46), (.70, .56), (1.26, .44), (1.40, .10), (1.38, -.14), (1.26, -.42), (.70, -.54), (.02, -.46), (-.20, 0)], True, 8)
    z = pannello(spostata(verso_su(fa), 0, 0, G), stoffa("carminio", .1, .04), .070, .050, smusso=.046)
    t = math.radians(G)
    R = lambda x, y: (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t))
    piatta("Mamma", LECKERLI, *R(.620, .150), z, 1.16, .300, pittura("crema", .03), gradi=G)
    piatta("Tua", LECKERLI, *R(.620, -.170), z, .66, .290, pittura("giallo", .03), gradi=G)
    sul_muro("antipasti · primi · dolci", JOSEFINO, .100, -.640, 2.10, .140, pittura("petrolio", .05), peso=700)


@insegna("galatone_visconte_store")
def f():
    """Abbigliamento: la giacca del visconte dimezzato: la parte buona di qua, la gramigna di là."""
    strada((3.2, 1.5))
    ot = metallo("ottone", .15, .1, .2)
    for s, c, t, m in ((-1, "notte", "Visconte", "crema"), (1, "bordeaux", "Store", "crema")):
        st = stoffa(c, .1, .04)
        b = [(.10, .46), (.34, .64), (1.02, .56), (1.47, -.34), (1.22, -.46), (1.00, -.02), (1.00, -.62), (.10, -.66), (.16, -.44), (.08, -.22), (.15, .0), (.07, .20)]
        z = pannello(verso_su([(s * x, y) for x, y in b]), st, .060, .012, smusso=.024)
        r_ = [(.11, .44), (.32, .62), (.46, .42), (.35, .37), (.39, .30), (.09, -.12)]
        sagomato([verso_su([(s * x, y) for x, y in r_])], .012, stoffa("grigio" if s < 0 else "rosa", .1, .03), z - .002, .004)
        sagomato([rett(.290, .070, .01)], .010, st, z, .003, s * .740, -.360)
        for y in (-.30, -.46):
            borchia(s * .22, y, z, .030, ot)
        piatta(t, PLAYFAIR, s * .610, -.090, z + .014, .74, .230, pittura(m, .03), peso=900)
    sul_muro("abiti", JOSEFINO, -1.270, .560, .36, .140, pittura("bordeaux", .05), peso=700)
    sul_muro("jeans", JOSEFINO, 1.280, .560, .36, .140, pittura("bordeaux", .05), peso=700)


@insegna("galatone_quale")
def f():
    """Bar: il gioco delle tre tazzine. Sotto una c'è il chicco: quale?"""
    strada((3.2, 1.4))
    le = vero("dark_wood", .9, forza=.4, luce=1.5)
    zt = pannello(rett(2.92, .340, .05), le, .110, .010, y=-.520, smusso=.016)
    for k, (c, y, g) in enumerate((("carminio", 0, 0), ("petrolio", .13, 9), ("giallo", 0, 0))):
        x = -.960 + .960 * k
        m = liscio(col(c), .12, .9, .03)
        R = lambda p: spostata(verso_su(p), x, .06 + y, g)
        sagomato([R(curva([(-.37, -.36), (-.35, .10), (-.24, .34), (-.10, .38), (.10, .38), (.24, .34), (.35, .10), (.37, -.36)], False, 5))], .100, m, .014, .046)
        sagomato([spostata(rett(.300, .070, .02), *(R([(0, .41), (.01, .41), (0, .42)])[0]), g)], .070, m, .020, .016)
        a = R([(.34, -.20), (.52, -.14), (.52, .14), (.36, .16), (.37, .09), (.45, .06), (.45, -.07), (.35, -.11)])
        sagomato([a], .040, m, .030, .014)
        piatta("?", CHANGO, x, .03 + y, .1145, .34, .430, pittura("crema" if c != "giallo" else "bordeaux", .02), gradi=g)
    for s in (-1, 1):
        sagomato([ovale(.085, .032, 30)], .030, liscio((.16, .06, .02), .2, .7, .03), .030, .010, .02, -.262 + s * .036)
    piatta("QUALE?", CHANGO, -.720, -.520, zt, 1.10, .220, pittura("crema", .03))
    piatta("caffè · aperitivi", CHANGO, .700, -.520, zt, 1.16, .120, pittura("giallo", .03))


@insegna("galatone_mariangiola")
def f():
    """Parrucchiera: lo specchio a tre ante della pettiniera, che ti fa vedere anche di dietro."""
    strada((3.2, 1.5))
    oro = metallo("oro", .18, .15, .25)
    sp = liscio((.66, .78, .84), .04, 1., 0)
    c = verso_su(curva([(-.70, -.54), (-.72, .30), (-.50, .48), (-.20, .52), (0, .68), (.20, .52), (.50, .48), (.72, .30), (.70, -.54)], False, 6))
    z = pannello(c, oro, .060, .020, smusso=.018)
    i = largo_(c, -.065)
    z = pannello(i, sp, .004, z, smusso=.001)
    for s in (-1, 1):
        a = verso_su([(s * .74, -.54), (s * .74, .30), (s * .96, .46), (s * 1.28, .50), (s * 1.44, .34), (s * 1.46, -.64)])
        z1 = pannello(a, oro, .060, .030, smusso=.018)
        z1 = pannello(largo_(a, -.065), sp, .004, z1, smusso=.001)
        figura_("rose" if s < 0 else "comb", s * 1.100, .0, z1, .380, pittura("carminio", .03))
        for y in (-.36, .16):
            sagomato([rett(.060, .120, .01)], .080, oro, .024, .010, s * .725, y)
    for dx, w in ((-.46, .05), (-.36, .02)):
        sagomato([verso_su([(dx, .40), (dx + w, .40), (dx - .16 + w, -.10), (dx - .16, -.10)])], .0006, pittura("bianco", 0), z, .0001)
    piatta("Mariangiola", PLAYBALL, .020, .060, z + .001, 1.10, .340, pittura("bordeaux", .03), grasso=.008)
    sagomato([rett(.900, .018, .006)], .002, oro, z, .0006, 0, -.170)
    piatta("taglio · colore · piega", JOSEFINO, 0, -.330, z + .001, 1.08, .100, pittura("notte", .03), peso=700)
    sagomato([rett(2.96, .070, .02)], .130, vero("lacquered_cherry_wood", .8, forza=.4, luce=1.3), .010, .014, 0, -.680)


@insegna("galatone_tulipano")
def f():
    """Lavanderia: il flacone dell'ammorbidente coricato, profumo tulipano, col tappo che fa da misurino."""
    strada((3.2, 1.4))
    pl = plastica("rosa", .2, .7, .04)
    a = verso_su(raccorda([(-1.44, .50), (-.60, .50), (-.34, .56), (.50, .56), (.84, .24), (1.02, .22), (1.02, -.22), (.84, -.24), (.56, -.56), (-1.44, -.56), (-1.44, .50)], .10)[:-1])
    m = [spostata(rett(.560, .150, .07), -.900, .400)]
    z = pannello(a, pl, .120, .012, smusso=.050)
    sagomato([m[0]], .004, liscio(tuple(v * .35 for v in col("rosa")), .6, .2, 0), z - .001, .002)
    b = plastica("fucsia", .2, .7, .04)
    sagomato([rett(.400, .540, .04)], .120, b, .012, .040, 1.230, 0)
    for k in range(7):
        sagomato([rett(.360, .018, .006)], .010, b, .126, .004, 1.230, -.21 + .07 * k)
    zt = pannello(rett(1.90, .720, .12), liscio(col("crema"), .25, .6, .03), .008, z, x=-.390, y=-.080, smusso=.003)
    for g, c in ((-30, "fucsia"), (30, "fucsia"), (0, "carminio")):
        sagomato([goccia(-1.130, -.050, .300, .170, 90 + g)], .004, pittura(c, .03), zt + .0045 * (g == 0), .001)
    sagomato([rett(.024, .280, .004)], .002, pittura("bosco", .03), zt, .0005, -1.130, -.210)
    sagomato([goccia(-1.130, -.330, .240, .080, 50)], .003, pittura("bosco", .03), zt, .001)
    piatta("Tulipano", LOBSTER, -.210, .0, zt, 1.34, .340, pittura("fucsia", .03))
    piatta("lavanderia · stireria", JOSEFINO, -.210, -.290, zt, 1.24, .115, pittura("bosco", .03), peso=700)


@insegna("galatone_effe_effe")
def f():
    """Parrucchiere: le due effe sono due pettini, coi denti larghi e i denti stretti."""
    strada((3.2, 1.6))
    for s, c, x0 in ((0, "carminio", -1.30), (1, "petrolio", .10)):
        m = liscio(col(c), .15, .8, .04)
        sagomato([rett(.250, 1.36, .07)], .070, m, .012, .024, x0 + .125, .0)
        for y, w in ((.580, 1.16), (.130, .96)):
            sagomato([verso_su(raccorda([(x0 + .02, y + .100), (x0 + w, y + .100), (x0 + w, y - .050), (x0 + .02, y - .050), (x0 + .02, y + .100)], .03)[:-1])], .070, m, .0135, .020)
            n = 9 if y > .3 else 15
            l0 = x0 + .30
            for k in range(n):
                x = l0 + (w - .36) * k / (n - 1)
                q = (w - .36) / (n - 1) * .30
                sagomato([verso_su([(x - q, y - .02), (x + q, y - .02), (x + q * .5, y - .250), (x - q * .5, y - .250)])], .050, m, .016, .010)
    sul_muro("Effe", LOBSTER, -.560, -.335, .90, .240, pittura("carminio", .05))
    sul_muro("Effe", LOBSTER, .880, -.335, .90, .240, pittura("petrolio", .05))
    sul_muro("taglio", JOSEFINO, -.560, -.620, .50, .150, pittura("bordeaux", .05), peso=700)
    sul_muro("piega", JOSEFINO, .880, -.620, .50, .150, pittura("bordeaux", .05), peso=700)


@insegna("galatone_spilucco")
def f():
    """Pasticceria: la guantiera della domenica, prima del pranzo. Qualcuno ha già spiluccato."""
    strada((3.2, 1.55))
    a = verso_su(smerlata(2.90, 1.40, .050))
    z = pannello(a, liscio(col("bianco"), .4, .3, .03), .020, .012, smusso=.006)
    sagomato([largo_(a, -.075)], .004, metallo("oro", .25, .1, .2), z - .002, .001)
    zz = z + .003
    r = random.Random(3)
    pa = granuloso((.80, .48, .18), (.60, .30, .09), 18, .008, .6)
    ci = liscio((.13, .05, .025), .15, .8, .03)
    def pezzo(x, y, morso=False, frutto=False):
        o = ovale(.170, .115, 40)
        if morso:
            o = [(px, py) if px < .04 + .03 * math.sin(py * 60) else (.04 + .03 * math.sin(py * 60), py) for px, py in o]
        sagomato([spostata(verso_su(o), x, y)], .070, ci if frutto else pa, zz, .034)
        if morso:
            sagomato([spostata(rett(.050, .150, .02), x + .030, y)], .050, liscio((.95, .76, .30), .2, .7, .02), zz, .012)
        elif frutto:
            tubo([(x - .11, y + .02, zz + .074), (x - .04, y - .03, zz + .074), (x + .03, y + .03, zz + .074), (x + .11, y - .02, zz + .074)], .008, liscio(col("crema"), .2, .8, .02))
    for k in range(6):
        for y in (.460, -.460):
            x = -1.05 + .42 * k
            if (k, y) in ((4, -.460), (2, .460)):
                continue
            pezzo(x, y, (k, y) in ((1, -.460), (5, .460)), (k + (y > 0)) % 2 == 0)
    for x0, y0 in ((.63, -.46), (-.21, .46), (-.52, -.42), (1.16, .42)):
        for k in range(12):
            borchia(x0 + r.uniform(-.13, .13), y0 + r.uniform(-.09, .09), zz, r.uniform(.007, .015), pa)
    zt = pannello(nastro(2.66, .480, .14, .0), liscio(col("carminio"), .25, .6, .04), .014, zz + .006, smusso=.004)
    piatta("Spilucco", LECKERLI, 0, .050, zt, 1.50, .290, pittura("crema", .03))
    piatta("pasticciotti · fruttoni", JOSEFINO, 0, -.160, zt, 1.30, .105, pittura("giallo", .03), peso=700)


@insegna("galatone_giannette")
def f():
    """Estetica: la pinzetta lunga tre metri, per le sopracciglia importanti."""
    strada((3.2, 1.25))
    ac = metallo("alluminio", .12, .15, .2)
    for s in (-1, 1):
        b = [(-1.46, s * .02), (-1.40, s * .16), (-1.10, s * .30), (-.40, s * .42), (.50, s * .40), (1.10, s * .22), (1.44, s * .035), (1.45, s * .006), (1.06, s * .100), (.50, s * .275), (-.40, s * .295), (-1.06, s * .180), (-1.28, s * .06), (-1.30, 0)]
        sagomato([verso_su(raccorda(b + [b[0]], .03)[:-1])], .060, ac, .016 + .001 * (s > 0), .018)
        for k in range(5):
            sagomato([rett(.018, .090, .004)], .010, ac, .074, .003, -.20 + .060 * k, s * .355)
    scritta("Giannette", PARISIENNE, -.140, .030, .012, 1.76, .400, liscio(col("fucsia"), .25, .6, .04), d=.030, grasso=.014, smusso=.004)
    tubo([(1.44, .0, .050), (1.47, .18, .040), (1.42, .40, .030)], .008, liscio((.03, .02, .015), .4, .4, 0))
    sul_muro("bellezza · benessere", JOSEFINO, 0, -.545, 1.70, .130, pittura("bordeaux", .05), peso=700)


@insegna("galatone_piramide")
def f():
    """Ottica: il prisma: entra una luce bianca qualunque, ed escono i colori che prima non vedevi."""
    strada((3.2, 1.5))
    z0 = pannello(rett(2.94, 1.38, .05), liscio((.035, .037, .050), .3, .6, .05), .040, .010, smusso=.010)
    T = [(-1.16, -.44), (-.04, -.44), (-.60, .52)]
    sagomato([verso_su([(-1.45, -.20), (-1.45, -.24), (-.86, .02), (-.86, .05)])], .001, acceso((1., 1., 1.), 1.6), z0, .0002)
    ar = ("carminio", "arancio", "giallo", "verde", "azzurro", "viola")
    for k, c in enumerate(ar):
        sagomato([verso_su([(-.38, .100 - .018 * k), (-.38, .082 - .018 * k), (1.44, -.080 - .088 * k), (1.44, .008 - .088 * k)])], .001, acceso(tuple(v ** .9 for v in col(c)), 1.2), z0 + .0001 * k, .0002)
    ve = liscio((.58, .76, .84), .03, 1., 0)
    t = verso_su(T)
    z = pannello(t, ve, .060, z0, smusso=.020)
    sagomato([t, largo_(t, -.030)[::-1]], .004, acceso((.8, .95, 1.), .9), z, .001)
    sagomato([largo_(t, -.090)], .002, liscio((.10, .20, .28), .05, 1., 0), z, .001)
    piatta("Piramide", JOSEFINO, .700, .340, z0, 1.28, .290, pittura("crema", .02), peso=600)
    piatta("occhiali · lenti", JOSEFINO, .700, -.600, z0, 1.10, .110, pittura("crema", .02), peso=600)
    figura_("sunglasses", -.600, -.200, z + .0025, .420, pittura("crema", .02))


costruisci_tutte()
