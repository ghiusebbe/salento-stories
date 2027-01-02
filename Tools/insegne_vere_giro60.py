"""Le insegne di Casarano rifatte, seconda parte (sessantesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("casarano_nostrano")
def f():
    """Cocktail bar: lo shaker d'acciaio coricato, col nome serigrafato sul fianco."""
    strada((3.2, 1.35))
    cro = metallo("alluminio", .22, .1, .3)
    tornio_x([(0, -1.46), (.300, -1.45), (.330, -1.40), (.440, .30), (.450, .34), (.450, .40), (.440, .42), (.420, .80), (.330, .96), (.210, 1.02), (.205, 1.04), (.215, 1.06), (.205, 1.38), (.150, 1.45), (0, 1.46)], cro, 0, .060, .020)
    z = .020 + .440
    zt = pannello([(-1.24, -.205), (.20, -.255), (.20, .255), (-1.24, .205)], pittura("bosco", .1, lucido=.5), .012, z + .003, x=0, y=.060, smusso=.004)
    piatta("Nostrano", LOBSTER, -.520, .120, zt, 1.26, .280, pittura("crema", .03))
    piatta("cocktail · aperitivi", LOBSTER, -.520, -.070, zt, 1.02, .110, pittura("ocra", .03))
    figura_("martini", .560, .070, z + .006, .260, pittura("bosco", .03))


@insegna("casarano_work_poco")
def f():
    """Barbiere: un'amaca a righe tesa fra due ganci, col nome che ci dorme dentro."""
    strada((3.2, 1.45))
    su = lambda x: -.020 + .36 * (x / 1.16) ** 2
    giu = lambda x: -.600 + .62 * (x / 1.16) ** 2
    xs = [-1.16 + 2.32 * k / 40 for k in range(41)]
    a = [(x, giu(x)) for x in xs] + [(x, su(x) + .10) for x in xs[::-1]]
    z = pannello(a, stoffa("crema", .3, .1), .024, .020, smusso=.006)
    for k in range(9):
        if k % 2 == 0:
            t0, t1 = k / 9, (k + .999) / 9
            f_ = lambda x, t: giu(x) + (su(x) + .10 - giu(x)) * t
            ritaglia([[(x, f_(x, t0)) for x in xs] + [(x, f_(x, t1)) for x in xs[::-1]]], a, stoffa("petrolio", .3, .1), z)
    for s in (-1, 1):
        for k in range(6):
            tubo([(s * 1.15, .235 + .042 * k, .032), (s * 1.30, .46 + .018 * k, .038), (s * 1.42, .585, .040)], .006, corda_())
        sagomato(anello(.050, .050, .014, 24), .012, metallo("ottone"), .034, .003, s * 1.43, .590)
    pi = lambda x, y: (x, y + .25 * (x / 1.16) ** 2)
    zt = pannello([(x, -.395 + .25 * (x / 1.16) ** 2) for x in (-.92 + .092 * k for k in range(21))] + [(x, .045 + .25 * (x / 1.16) ** 2) for x in (.92 - .092 * k for k in range(21))], stoffa("carminio", .3, .1), .006, z + .001, smusso=.002)
    piatta("Work Poco", RIGHTEOUS, 0, -.110, zt, 1.56, .250, pittura("crema", .03), piega=pi)
    piatta("barba · capelli", RIGHTEOUS, 0, -.325, zt, .84, .100, pittura("giallo", .03), piega=pi)


@insegna("casarano_con_l_acca")
def f():
    """Estetica: una H larga quanto la vetrina, e il nome sta sulla stanga di mezzo."""
    strada((3.2, 1.5))
    a = [(-1.44, -.66), (-.98, -.66), (-.98, -.270), (.98, -.270), (.98, -.66), (1.44, -.66), (1.44, .66), (.98, .66), (.98, .270), (-.98, .270), (-.98, .66), (-1.44, .66)]
    z = pannello(raccorda([(0, -.270)] + a[3:] + a[:3] + [(0, -.270)], .06)[:-1], liscio(col("lilla"), .12, .9, .05), .070, .010, smusso=.022)
    piatta("CON L'ACCA", COMFORTAA, 0, .070, z, 1.90, .230, pittura("viola", .03), grasso=.010)
    piatta("bellezza · benessere", COMFORTAA, 0, -.140, z, 1.40, .110, pittura("viola", .03), grasso=.002)
    for s in (-1, 1):
        figura_("daisy", s * 1.210, 0, z, .300, pittura("bianco", .03))


@insegna("casarano_cane_sciolto")
def f():
    """Animali: il guinzaglio rosso rimasto lì da solo, col moschettone aperto."""
    strada((3.2, 1.05))
    g = lambda x: .050 * math.sin(x * 3.2 + .6)
    xs = [-1.46 + 2.40 * k / 70 for k in range(71)]
    a = [(x, -.270 + g(x)) for x in xs] + [(x, .270 + g(x)) for x in xs[::-1]]
    z = pannello(a, stoffa("rosso", .2, .1), .022, .010, smusso=.007)
    for d in (-.235, .235):
        for k in range(44):
            x = -1.43 + .054 * k
            scatola(.030, .007, .0006, pittura("crema", .03), x, d + g(x), z, 0, math.degrees(math.atan(.16 * math.cos(x * 3.2 + .6))))
    cro = metallo("cromo", .2, .1, .2)
    yy = g(.94)
    scatola(.050, .600, .034, cro, .950, yy, .010, .008)
    tornio_x([(0, .96), (.060, .97), (.060, 1.08), (.036, 1.10), (.036, 1.16), (0, 1.17)], cro, 0, yy, .040)
    tubo([(1.14, yy, .040), (1.17, yy + .15, .040), (1.32, yy + .19, .040), (1.44, yy + .06, .040), (1.42, yy - .09, .040), (1.32, yy - .14, .040)], .028, cro)
    pi = lambda x, y: (x, y + .050 * math.sin((x - .26) * 3.2 + .6))
    piatta("Cane Sciolto", LILITA, -.260, .060, z + .001, 2.00, .270, pittura("crema", .03), piega=pi)
    piatta("tutto per gli animali", LILITA, -.260, -.160, z + .001, 1.40, .100, pittura("giallo", .03), piega=pi)


@insegna("casarano_bocca_di_leone")
def f():
    """Mobili: il frontale di un cassettone antico, coi due leoni d'ottone per maniglie."""
    strada((3.2, 1.5))
    leg = vero("lacquered_cherry_wood", 1.2, tinge=(.34, .13, .065), forza=.6, lucido=.3)
    scatola(2.94, .090, .090, leg, 0, .640, .010, .020)
    scatola(2.84, 1.16, .030, leg, 0, .010, .010, .006)
    scatola(2.94, .100, .090, leg, 0, -.620, .010, .020)
    z = pannello(rett(2.66, .960, .01), vero("smoked_walnut_veneer", 1.5, tinge=(.50, .24, .12), forza=.5, luce=1.3), .034, .040, y=.010, smusso=.016)
    ott = metallo("ottone", .2, .15, .3)
    for s in (-1, 1):
        sagomato([cerchio(.190, 50), cerchio(.165, 50)[::-1]], .016, ott, z, .006, s * 1.080, .060)
        figura_("lion", s * 1.080, .060, z, .290, ott, d=.016)
        sagomato(anello(.120, .120, .022, 40), .018, ott, z + .006, .006, s * 1.080, -.150)
    piatta("BOCCA", CINZEL, 0, .260, z, 1.14, .220, pittura((.085, .025, .015), .03), peso=900)
    piatta("DI LEONE", CINZEL, 0, -.030, z, 1.56, .230, pittura((.085, .025, .015), .03), peso=900)
    piatta("mobili · arredo", CINZEL, 0, -.310, z, 1.06, .120, pittura((.085, .025, .015), .03), peso=800)


@insegna("casarano_sirio")
def f():
    """Profumi: il cielo di gennaio con le costellazioni unite a righe, e la stella più grossa sulla i."""
    strada((3.2, 1.3))
    a = ovale(1.45, .585, 150, .7)
    z = pannello(a, liscio((.014, .026, .085), .15, .9, .03), .030, .010, smusso=.012)
    r = random.Random(18)
    cre = pittura("crema", .02)
    for k in range(70):
        ritaglia([spostata(cerchio(r.choice((.005, .007, .010)), 8), r.uniform(-1.4, 1.4), r.uniform(-.54, .54))], a, cre, z, bordo=-.03)
    for p in ([(-1.24, .22), (-1.08, .40), (-.84, .33), (-.60, .45)], [(-1.24, .22), (-1.16, -.06), (-1.28, -.24)], [(1.28, .18), (1.10, .36), (.90, .30)], [(1.28, .18), (1.18, -.10), (1.28, -.30), (1.02, -.40)], [(-1.02, -.42), (-.80, -.34), (-.62, -.46)]):
        sagomato([riga(p, .006)], .0005, pittura("celeste", .02), z, .0001)
        for j, (x, y) in enumerate(p):
            sagomato([cerchio(.018, 16)], .0008, cre, z + .0002 + r.random() * .0012, .0001, x, y)
    piatta("SIRIO", ITALIANA, 0, .040, z + .001, 1.74, .400, pittura("crema", .02), grasso=.010)
    for g in (0, 45):
        q = (.170, .018) if g == 0 else (.085, .014)
        sagomato([spostata([(q[0] * (1 if j % 2 == 0 else 0) * math.cos(math.pi * j / 4) + (q[1] * math.cos(math.pi * j / 4) if j % 2 else 0), q[0] * (1 if j % 2 == 0 else 0) * math.sin(math.pi * j / 4) + (q[1] * math.sin(math.pi * j / 4) if j % 2 else 0)) for j in range(8)], .0, .0, g)], .0008, pittura("giallo", .02), z + .002, .0001, -.300, .400)
    piatta("cosmesi · profumi", ITALIANA, 0, -.330, z + .001, 1.30, .125, pittura("giallo", .02), grasso=.004)


@insegna("casarano_sud_est")
def f():
    """Bar: l'ago della bussola, metà rosso e metà bianco, che punta dove sorge il sole."""
    strada((3.2, 1.4))
    g = -7
    for s, c in ((-1, "panna"), (1, "rosso")):
        for v, k in ((1, 1.), (-1, .78)):
            b = [(0, 0), (s * 1.47, 0), (0, v * .520)]
            m = liscio(tuple(k * q for q in col(c)), .2, .7, .08)
            sagomato([verso_su(spostata(b, 0, .02, g))], .040, m, .010, .003)
    ott = metallo("ottone", .18, .1, .2)
    sagomato([cerchio(.480, 80)], .030, ott, .052, .010, 0, .020)
    sagomato([cerchio(.420, 80)], .006, liscio(col("notte"), .15, .8, .03), .083, .002, 0, .020)
    zz = .0892
    piatta("SUD", LIMELIGHT, 0, .165, zz, .62, .220, pittura("crema", .02))
    piatta("EST", LIMELIGHT, 0, -.110, zz, .60, .220, pittura("crema", .02))
    piatta("N", LIMELIGHT, 0, .345, zz, None, .070, pittura("ocra", .02))
    q = spostata([(-.860, 0), (.860, 0)], 0, .02, g)
    piatta("colazioni", LIMELIGHT, *q[0], .0505, .62, .125, pittura("carminio", .03), gradi=g)
    piatta("aperitivi", LIMELIGHT, *q[1], .0505, .60, .130, pittura("crema", .03), gradi=g)


@insegna("casarano_salotto_22")
def f():
    """Estetica: la parete del salotto buono, carta da parati a righe, boiserie e il numero nel medaglione."""
    strada((3.2, 1.5))
    a = rett(2.88, 1.24, .01)
    z = pannello(a, liscio(tinta("#6d1f3c"), .7, .1, .08), .020, .010)
    for k in range(16):
        ritaglia([spostata(rett(.090, 1.3, .001), -1.35 + .180 * k, 0)], a, liscio(tinta("#7f2a4b"), .5, .3, .05), z, bordo=-.0005)
    for k in range(15):
        for j in range(4):
            figura_("fleur-de-lys", -1.26 + .180 * k, .48 - .205 * j, z + .0008, .070, pittura("rosa", .05))
    leg = pittura("crema", .1, legno=True)
    scatola(2.92, .340, .030, leg, 0, -.480, .020, .004)
    scatola(2.96, .050, .060, leg, 0, -.300, .020, .012)
    piatta("bellezza · benessere", JOSEFINO, 0, -.485, .0502, 1.70, .140, pittura("bordeaux", .03))
    zt = pannello(cartiglio(2.06, .620), pittura("crema", .1, lucido=.5), .026, z + .001, y=.140, filo=pittura("oro", .03), dentro=.030, spesso=.010, smusso=.006)
    piatta("Salotto 22", PLAYFAIR, 0, .140, zt, 1.62, .280, pittura("bordeaux", .03))


@insegna("casarano_bio_e_bionde")
def f():
    """Parrucchiera: una chioma bionda sciolta, ciocca su ciocca, lunga quanto la vetrina."""
    strada((3.2, 1.45))
    r = random.Random(22)
    toni = [liscio(c, .3, .7, .03) for c in ((.72, .42, .10), (.82, .53, .17), (.62, .33, .07), (.88, .63, .27))]
    xs = [k / 40 for k in range(41)]
    for k in range(46):
        y0 = .52 - 1.04 * ((k * 17) % 46) / 45
        fa, am = r.uniform(-.3, .3), r.uniform(.045, .085)
        lun = r.uniform(.93, 1.0)
        c = [(-1.45 + 2.90 * u * lun, y0 * (1 - .18 * u) + am * math.sin(u * 8.5 + fa)) for u in xs]
        lar = lambda u: .060 * min(1, 14 * u + .55) * (1 - u ** 5) + .004
        sagomato([verso_su([(x, y - lar(u)) for (x, y), u in zip(c, xs)] + [(x, y + lar(u)) for (x, y), u in zip(c[::-1], xs[::-1])])], .020, toni[k % 4], .010 + .0005 * ((k * 7) % 46), .005)
    z = .0545
    scritta("Bio e Bionde", KAUSHAN, 0, .120, z, 2.20, .400, pittura("bordeaux", .04, lucido=.5), d=.012, grasso=.012, smusso=.003)
    zt = pannello(nastro(1.50, .200, .08), pittura("bordeaux", .06, lucido=.4), .012, z, y=-.330)
    piatta("taglio · piega", KAUSHAN, 0, -.330, zt, .98, .135, pittura("crema", .03))


@insegna("casarano_terre_di_tabacco")
def f():
    """Vini: la fascetta del sigaro srotolata, rossa e oro, col medaglione in mezzo."""
    strada((3.2, 1.45))
    a = raccorda([(0, .25), (-1.20, .25), (-1.46, .16), (-1.46, -.16), (-1.20, -.25), (0, -.25), (1.20, -.25), (1.46, -.16), (1.46, .16), (1.20, .25), (0, .25)], .05)[:-1]
    car = liscio(col("carminio"), .35, .5, .08)
    ori = pittura("oro", .05)
    b = fusa(verso_su(a), ovale(1.02, .640, 90, .9), tondo=.03)
    z = pannello(b, car, .016, .010, smusso=.003)
    filetto(b, .030, .012, ori, z)
    filetto(ovale(1.02, .640, 90, .9), .090, .006, ori, z)
    for s in (-1, 1):
        figura_("linden-leaf", s * 1.200, 0, z, .240, ori, gradi=90 * s)
    figura_("imperial-crown", 0, .430, z, .230, ori)
    piatta("Terre", GOTICO, 0, .210, z, .74, .200, pittura("crema", .03))
    piatta("di Tabacco", GOTICO, 0, -.065, z, 1.56, .280, pittura("crema", .03))
    piatta("vini del Salento", GOTICO, 0, -.350, z, 1.00, .130, ori)


@insegna("casarano_iwesh")
def f():
    """Lavanderia: il cruscotto della lavatrice, con la manopola, le spie e il programma sul display."""
    strada((3.2, 1.4))
    z = pannello(rett(2.90, 1.10, .08), liscio(col("bianco"), .2, .7, .08), .050, .010, smusso=.020)
    gri = pittura("grigio", .05)
    x, y = -.970, .020
    for k in range(13):
        t = math.radians(-130 + 21.7 * k)
        scatola(.014, .050, .0006, gri if k != 4 else pittura("rosso", .03), x + .400 * math.sin(t), y + .400 * math.cos(t), z, 0, 130 - 21.7 * k)
    tornito([(.330, 0), (.330, .030), (.290, .050), (.285, .080), (0, .085)], liscio((.80, .80, .80), .25, .6, .05), x, y, z, "Z", 60)
    sagomato([rett(.085, .480, .03)], .034, liscio((.70, .70, .71), .25, .6, .05), z + .084, .010, x, y, 45)
    sagomato([rett(.014, .130, .004)], .0008, pittura("rosso", .03), z + .1182, .0001, *spostata([(0, .15)], x, y, 45)[0], 45)
    zd = pannello(rett(1.74, .520, .03), liscio((.010, .022, .030), .08, 1., 0), .006, z, x=.420, y=.140)
    piatta("iWesh", AUDIO, .420, .140, zd, 1.34, .300, pittura("acqua", .0))
    for k in range(4):
        sagomato([rett(.290, .100, .05)], .016, liscio((.72, .72, .73), .3, .5, .05), z, .005, -.235 + .435 * k, -.245)
        sagomato([cerchio(.016, 12)], .001, liscio(col("verde" if k == 1 else "grigio"), .2, .8, 0), z + .016, .0002, -.235 + .435 * k, -.245)
    piatta("lavanderia · stireria", MONT, .420, -.415, z, 1.60, .125, pittura("blu", .03), peso=700)


@insegna("casarano_nabucco")
def f():
    """Prodotti tipici: le mura di Babilonia, mattoni smaltati blu, rosette gialle e merli a gradini."""
    strada((3.2, 1.55))
    blu = [liscio(c, .14, .9, .1) for c in ((.020, .085, .27), (.028, .11, .33), (.016, .065, .22))]
    r = random.Random(7)
    for j in range(8):
        y = -.640 + .136 * j
        x = -1.44
        while x < 1.43:
            w = min(1.44 - x, .30 if x > -1.44 or j % 2 == 0 else .15)
            scatola(w - .008, .128, .050, r.choice(blu), x + w / 2, y, .010 + r.uniform(0, .004), .006)
            x += w
    for k in range(7):
        x = -1.236 + .412 * k
        for j, w in enumerate((.300, .180, .070)):
            scatola(w, .068, .050, blu[j], x, .420 + .070 * j, .010, .005)
    gia, cre = liscio(col("ocra"), .15, .9, .05), liscio(col("crema"), .15, .9, .05)
    for y in (.290, -.590):
        for k in range(15):
            x = -1.33 + .190 * k
            for g in range(0, 360, 60):
                sagomato([goccia(0, 0, .050, .030, g)], .003, cre, .0645, .001, x, y)
            sagomato([cerchio(.016, 12)], .003, gia, .0665, .001, x, y)
    scritta("NABUCCO", CINZEL, 0, .010, .0645, 2.10, .310, gia, d=.014, smusso=.004, peso=900)
    piatta("prodotti tipici", CINZEL, 0, -.365, .0646, 1.30, .140, cre, peso=800)


@insegna("casarano_vanitosa")
def f():
    """Parrucchiera: il nome si guarda allo specchio, e lo specchio lo ripete a testa in giù."""
    strada((3.2, 1.45))
    a = rett(2.90, 1.24, .62)
    z = pannello(a, liscio((.030, .012, .030), .05, 1., .02), .034, .010, filo=pittura("oro", .03), dentro=.030, spesso=.010, smusso=.010)
    piatta("Vanitosa", MOLLE, 0, .240, z, 1.90, .360, pittura("rosa", .02))
    b = lettere(testo="Vanitosa", font=MOLLE, larg=1.90, alt=.360, tondo=.001)
    scatola(2.20, .006, .0006, pittura("oro", .02), 0, .010, z, 0)
    for k in range(6):
        y0, y1 = -.20 + .065 * k, -.20 + .065 * (k + 1)
        p = margine(b, 0, .0004, dentro=[(-2, y0), (2, y0), (2, y1), (-2, y1)])
        if p:
            c = .70 - .10 * k
            sagomato([[(x, -y * .8) for x, y in q][::-1] for q in p], .0006, liscio(tuple(v * c for v in col("fucsia")), .4, .3, 0), z, .0001, 0, -.175)
    piatta("taglio · piega", POIRET, 0, -.455, z, 1.10, .130, pittura("oro", .02), grasso=.004)


@insegna("casarano_scartoffia")
def f():
    """Fotocopie: un mucchio di fogli sparsi, tenuti alla meglio da una graffetta gigante."""
    strada((3.2, 1.5))
    r = random.Random(30)
    for k in range(13):
        sagomato([rett(.84, .60, .003)], .004, liscio(tuple(v * r.uniform(.86, 1.) for v in col(("bianco", "panna", "bianco", "giallo", "bianco", "celeste")[k % 6])), .8, .05, .1), .010 + .0052 * k, .0006, -1.00 + 2.00 * ((k * 5) % 13) / 12, r.uniform(-.34, .34), r.uniform(-20, 20))
    z = pannello(spostata(rett(2.20, .860, .004), 0, 0, -2), liscio(col("bianco"), .75, .05, .1), .005, .080, smusso=.0008)
    q = lambda x, y: spostata([(x, y)], 0, 0, -2)[0]
    piatta("SCARTOFFIA", OVERPASS, *q(0, .120), z, 1.90, .260, pittura("nero", .1), peso=900, gradi=-2)
    for k in range(3):
        scatola(1.86 - (.5 if k == 2 else 0), .012, .0005, sbiadito((.1, .1, .1), (.7, .7, .68), .3), *q(-(.25 if k == 2 else 0), -.095 - .050 * k), z, 0, -2)
    piatta("stampe · fotocopie", OVERPASS, *q(0, -.315), z, 1.30, .120, pittura("blu", .05), peso=800, gradi=-2)
    acc = metallo("cromo", .2, .1, .1)
    tubo([(x - 1.00, y + .46, .096) for x, y in raccorda([(.06, -.34), (.06, .16), (-.06, .16), (-.06, -.20), (.02, -.20), (.02, .08)], .035)], .009, acc, morbido=False)


@insegna("casarano_fumo_lento")
def f():
    """Tabacchi: la scatola dei fiammiferi svedesi, mezza aperta, coi cerini in fila."""
    strada((3.2, 1.35))
    car = liscio(tinta("#c9a06a"), .8, .05, .1)
    sagomato([rett(1.20, 1.00, .01)], .050, car, .010, .004, .860, 0)
    sagomato([rett(1.10, .900, .01)], .002, liscio((.10, .055, .025), .9, 0, 0), .060, .0004, .860, 0)
    leg = vero("coated_pine_02", .4, tinge=(.80, .64, .42), forza=.5, luce=1.5)
    for k in range(13):
        y = -.390 + .065 * k
        scatola(.72, .040, .030, leg, 1.000, y, .060, .004)
        sagomato([ovale(.062, .034, 20)], .040, liscio(col("rosso"), .6, .2, .05), .058, .016, 1.350, y)
    z = pannello(rett(2.16, 1.06, .01), liscio(col("giallo"), .6, .15, .12), .090, .010, x=-.370, smusso=.006)
    sagomato([rett(2.06, .96, .006), rett(2.02, .92, .006)[::-1]], .0006, pittura("carminio", .05), z, .0001, -.370, 0)
    figura_("flame", -1.140, .060, z, .340, pittura("rosso", .04))
    piatta("FUMO", RYE, -.160, .205, z, 1.20, .240, pittura("nero", .05))
    piatta("LENTO", RYE, -.160, -.090, z, 1.26, .240, pittura("carminio", .05))
    piatta("tabacchi · giochi · ricariche", OSWALD, -.370, -.360, z, 1.76, .115, pittura("nero", .05))


@insegna("casarano_teiera")
def f():
    """Bar: la teiera di porcellana bianca e blu, panciuta e larga, col nome sulla pancia."""
    strada((3.2, 1.6))
    por = liscio(col("bianco"), .08, 1., .05)
    blu = pittura("blu", .04, lucido=.7)
    tubo([(.92, .28, .050), (1.30, .42, .055), (1.45, .10, .055), (1.30, -.26, .050), (.94, -.36, .050)], .060, por)
    b = verso_su(curva([(-.84, -.30), (-1.10, -.10), (-1.22, .22), (-1.46, .40), (-1.36, .46), (-1.10, .34), (-.92, .16), (-.80, .05)]))
    sagomato([b], .080, por, .010, .034)
    a = verso_su(curva([(-.70, .44), (0, .48), (.70, .44), (1.04, .10), (1.00, -.34), (.62, -.60), (0, -.64), (-.62, -.60), (-1.00, -.34), (-1.04, .10)]))
    z = pannello(a, por, .120, .010, smusso=.050)
    sagomato([ovale(.60, .085, 50)], .050, por, .050, .022, 0, .490)
    tornito([(.0, .0), (.050, .0), (.034, .04), (.066, .08), (.050, .13), (0, .145)], blu, 0, .560, .080)
    for y in (.345, -.500):
        for k in range(11):
            x = -.60 + .12 * k
            sagomato([verso_su([(x - .045, y), (x, y - .035), (x + .045, y), (x, y + .035)])], .0006, blu, z, .0001)
    piatta("Teiera", OLEO, 0, .060, z, 1.50, .380, blu)
    piatta("caffè leccese · rustici", OLEO, 0, -.310, z, 1.44, .145, pittura("carminio", .04))


@insegna("casarano_pizza_stretta")
def f():
    """Pizzeria: la morsa da banco che stringe la seconda parola, finché non ci sta per forza."""
    strada((3.2, 1.45))
    fer = metallo("ferro", .45, .25, .4)
    verde = pittura("bosco", .25, lucido=.5)
    tornio_x([(0, .60), (.055, .60), (.055, 1.18), (.090, 1.18), (.090, 1.26), (0, 1.26)], fer, 0, .020, .070)
    tubo([(1.34, .420, .090), (1.34, -.380, .090)], .022, fer, morbido=False)
    tornio_x([(0, 1.25), (.070, 1.25), (.070, 1.42), (0, 1.42)], fer, 0, .020, .080)
    for s, x in ((-1, .045), (1, .655)):
        sagomato([rett(.130, .900, .012)], .110, verde, .010, .010, x, .020)
        scatola(.020, .760, .126, metallo("alluminio", .4, .1, .2), x - s * .066, .020, .008, .003)
    scritta("PIZZA", ALFA, -.740, .020, .010, 1.34, .400, pittura("carminio", .1, lucido=.5), d=.060, smusso=.008)
    b = lettere(testo="STRETTA", font=ALFA, larg=1.3, alt=.300, tondo=.001)
    k = .400 / (2 * max(p[0] for q in b for p in q))
    sagomato([[(x * k, y * 2.0) for x, y in q] for q in b], .050, pittura("ocra", .1, lucido=.5), .010, .004, .350, .020)
    z = pannello(rett(2.90, .200, .02), verde, .050, .010, y=-.560, smusso=.008)
    piatta("pizze · calzoni", ALFA, 0, -.560, z, 1.40, .125, pittura("crema", .03))


@insegna("casarano_stoccafisso")
def f():
    """Stoffe: la pezza sul rotolo di cartone, srotolata fin giù, con la fantasia a pescetti."""
    strada((3.2, 1.6))
    tornio_x([(0, -1.47), (.060, -1.47), (.060, 1.47), (0, 1.47)], liscio(tinta("#a5793f"), .8, .05, .1), 0, .520, .090)
    st = stoffa("acqua", .25, .1)
    tornio_x([(0, -1.34), (.150, -1.34), (.155, -1.30), (.155, 1.30), (.150, 1.34), (0, 1.34)], st, 0, .520, .020)
    xs = [-1.34 + 2.68 * k / 90 for k in range(91)]
    a = [(x, -.680 + (.022 if k % 2 else -.0)) for k, x in enumerate(xs)] + [(1.34, .46), (-1.34, .46)]
    z = pannello(a, st, .022, .060, smusso=.006)
    for j, y in enumerate((.290, .100, -.090, -.280, -.470, -.610)):
        for k in range(8):
            x = -1.20 + .342 * k + (.170 if j % 2 else 0)
            if abs(x) < 1.25 and (abs(x) > 1.02 or abs(y + .13) > .36):
                figura_("double-fish", x, y, z, .170, pittura("petrolio", .05))
    zt = pannello(rett(2.10, .640, .03), stoffa("crema", .25, .1), .010, z + .001, y=-.110, smusso=.003)
    cuciti(spostata(rett(2.03, .570, .02), 0, -.110), pittura("petrolio", .03), zt, .050, .0035)
    piatta("Stoccafisso", OLEO, 0, -.030, zt, 1.78, .300, pittura("petrolio", .03))
    piatta("stoffe · tende · corredi", OLEO, 0, -.290, zt, 1.34, .130, pittura("carminio", .03))


@insegna("casarano_da_ughetto")
def f():
    """Pasticceria: la torta di compleanno vista da sopra, coi ciuffi di panna attorno e il nome scritto a sac à poche."""
    strada((3.2, 1.5))
    sagomato([rett(2.94, 1.34, .10)], .010, metallo("oro", .3, .1, .2), .006, .003)
    z = pannello(rett(2.76, 1.16, .10), liscio(col("rosa"), .35, .5, .03), .060, .016, smusso=.026)
    pan = liscio(col("bianco"), .3, .6, 0)
    for x, y, _ in perle([rett(2.58, .980, .08) + [rett(2.58, .980, .08)[0]]], .128):
        tornito([(.064, 0), (.058, .020), (.040, .040), (.016, .062), (0, .070)], pan, x, y, z - .002, "Z", 10)
    for k, x in enumerate((-1.29, -.645, 0, .645, 1.29)):
        for y in (.490, -.490):
            sagomato([cerchio(.046, 24)], .040, liscio(col("rosso"), .05, 1., 0), z + .045, .020, x, y)
    scritta("Da Ughetto", PACIFICO, 0, .080, z, 2.04, .440, pittura((.075, .028, .014), .03, lucido=.6), d=.018, smusso=.004)
    piatta("pasticciotti · dolci salentini", PACIFICO, 0, -.280, z, 1.74, .150, pittura("bordeaux", .03))


@insegna("casarano_nocciole_fiele")
def f():
    """Dolci: la stecca di torrone tagliata, bianca, con le nocciole intere che spuntano."""
    strada((3.2, 1.35))
    a = rotta(2.84, 1.02, .007, .06, 17)
    sagomato([largo_(a, .012)], .010, liscio(col("panna"), .7, .1, .1), .010, .002)
    z = pannello(a, granuloso((.84, .78, .66), (.78, .70, .56), 14, .006, .3), .070, .014, smusso=.012)
    r = random.Random(11)
    noc, buc = liscio((.62, .40, .20), .4, .3, .05), liscio((.26, .11, .045), .5, .3, .05)
    for k in range(64):
        x, y = r.uniform(-1.34, 1.34), r.choice((-1, 1)) * r.uniform(.30, .45)
        if k > 50:
            x, y = r.choice((-1, 1)) * r.uniform(1.18, 1.34), r.uniform(-.3, .3)
        q = r.uniform(.036, .055)
        ritaglia([spostata(ovale(q, q * .86, 18), x, y)], a, buc, z + .00005 * k, d=.001, bordo=-.016)
        ritaglia([spostata(ovale(q * .8, q * .68, 18), x, y)], a, noc, z + .0045 + .00005 * k, d=.001, bordo=-.02)
    cio = pittura((.10, .040, .018), .04)
    piatta("Nocciole & Fiele", SANSITA, 0, .050, z + .009, 2.16, .270, cio)
    piatta("torte · pasta di mandorla", SANSITA, 0, -.190, z + .009, 1.40, .115, pittura("bosco", .03))


@insegna("casarano_bellissimario")
def f():
    """Estetica: lo specchio appannato del bagno, e il nome scritto col dito nel vapore."""
    strada((3.2, 1.45))
    a = rett(2.84, 1.18, .20)
    sagomato([largo_(a, .035)], .020, metallo("cromo", .2, .1, .2), .010, .008)
    z = pannello(a, liscio((.60, .68, .70), .75, .15, .1), .012, .030)
    sp = liscio((.075, .125, .150), .05, 1., 0)
    r = random.Random(13)
    b = lettere(testo="BellissiMario", font=CAVEAT, larg=2.20, alt=.440, tondo=.001, allarga=.007)
    sagomato(b, .0006, sp, z, .0001, 0, .110)
    for x, y, l in ((-.86, -.02, .22), (-.18, -.03, .32), (.36, -.01, .18), (.93, -.02, .36)):
        sagomato([riga([(x, y), (x + .006, y - l)], .014)], .0006, sp, z + .0003, .0001)
        sagomato([ovale(.016, .024, 16)], .006, liscio((.5, .65, .7), .03, 1., 0), z, .004, x + .006, y - l)
    for k in range(50):
        sagomato([cerchio(r.uniform(.005, .012), 10)], .003, liscio((.72, .80, .82), .04, 1., 0), z, .001, r.uniform(-1.32, 1.32), r.uniform(-.52, .52))
    piatta("bellezza · benessere", CAVEAT, .060, -.400, z + .0008, 1.40, .170, sp, grasso=.003)


@insegna("casarano_buongusdaio")
def f():
    """Trattoria: il tagliere d'ulivo col manico, il nome inciso e due fette di salame rimaste."""
    strada((3.2, 1.4))
    a = verso_su(curva([(-1.38, .0), (-1.34, -.42), (-1.10, -.53), (.66, -.53), (.92, -.42), (1.02, -.16), (1.30, -.14), (1.46, 0), (1.30, .14), (1.02, .16), (.92, .42), (.66, .53), (-1.10, .53), (-1.34, .42)]))
    buco = spostata(cerchio(.050, 24), 1.330, 0)
    leg = vero("oak_veneer_01", 1.5, tinge=(.70, .46, .24), forza=.75, luce=1.3)
    sagomato([a, buco[::-1]], .046, leg, .010, .014)
    z = .0562
    bru = pittura((.085, .035, .016), .05)
    b = largo_(verso_su(curva([(-1.38, .0), (-1.34, -.42), (-1.10, -.53), (.60, -.53), (.86, -.42), (.94, 0), (.86, .42), (.60, .53), (-1.10, .53), (-1.34, .42)])), -.070)
    sagomato([b, largo_(b, -.014)[::-1]], .0005, bru, z, .0001)
    piatta("Buongustaio", OLEO, -.220, .120, z + .0006, 1.88, .360, bru)
    piatta("cucina salentina", OLEO, -.420, -.235, z + .0006, 1.26, .140, pittura("carminio", .04))
    sal, gra = liscio(tinta("#8e2f2c"), .4, .5, .03), liscio(tinta("#e3c2b4"), .4, .4, 0)
    r = random.Random(4)
    for i, (x, y) in enumerate(((.480, -.250), (.690, -.160))):
        sagomato([cerchio(.145, 40)], .012, gra, z + .0005 + .012 * i, .002, x, y)
        sagomato([cerchio(.136, 40)], .001, sal, z + .0126 + .012 * i, .0002, x, y)
        for k in range(16):
            t, q = r.uniform(0, 6.28), .115 * r.random() ** .5
            sagomato([ovale(.013, .009, 8)], .0005, gra, z + .0137 + .012 * i, .0001, x + q * math.cos(t), y + q * math.sin(t), r.uniform(0, 180))


@insegna("casarano_biuti_e_sole")
def f():
    """Estetica: il telo da mare disteso, a strisce larghe arancio e gialle, con un angolo ripiegato."""
    strada((3.2, 1.45))
    a = [(-1.42, -.56), (1.42, -.56), (1.42, .22), (1.00, .56), (-1.42, .56)]
    z = pannello(a, stoffa("crema", .5, .1), .018, .010, smusso=.006)
    for k, c in enumerate(("arancio", "giallo", "fucsia", "giallo", "arancio")):
        ritaglia([spostata(rett(.300, 1.3, .001), (-1.20, -.60, 0, .60, 1.20)[k], 0)], a, stoffa(c, .5, .1), z, bordo=-.006)
    sagomato([verso_su([(1.42, .22), (1.00, .56), (.94, .14)])], .012, stoffa("crema", .5, .1), z + .002, .004)
    zt = pannello(ovale(1.00, .430, 100, .9), stoffa("crema", .4, .1), .006, z + .0015, x=-.060, smusso=.002)
    for k in range(40):
        t = 2 * math.pi * k / 40
        g = math.degrees(math.atan2(math.sin(t) * 2.2, math.cos(t)))
        ritaglia([goccia(-.060 + 1.02 * math.cos(t), .445 * math.sin(t), .120, .070, g)], a, stoffa("rosso", .3, .1), z + .0018, bordo=-.006)
    piatta("Biuti", CHANGO, -.060, .200, zt, .98, .240, pittura("arancio", .03))
    piatta("e Sole", CHANGO, -.060, -.070, zt, 1.20, .250, pittura("fucsia", .03))
    piatta("bellezza · benessere", FREDOKA, -.060, -.295, zt, 1.06, .105, pittura("petrolio", .03))


@insegna("casarano_gnamme")
def f():
    """Torte: la torta a strati tagliata dritta, panna e cioccolato, con un morso tirato via dall'angolo."""
    strada((3.2, 1.5))
    mor = [spostata(cerchio(.150, 30), *p) for p in ((1.40, .58), (1.22, .52), (1.14, .36), (1.24, .20), (1.42, .14), (1.40, .40), (1.30, .34))]
    strati = ((-.520, .240, (.15, .060, .028)), (-.370, .070, None), (-.215, .240, (.15, .060, .028)), (-.060, .070, None), (.095, .240, (.15, .060, .028)), (.300, .190, "fucsia"))
    for k, (y, h, c) in enumerate(strati):
        a = margine([spostata(rett(2.84, h + .01, .02 if c != "fucsia" else .05), 0, y)], 0, .002, meno=mor)
        m = liscio(col("panna"), .4, .5, 0) if c is None else liscio(col(c), .2, .8, .03) if isinstance(c, str) else granuloso(c, (.09, .034, .015), 40, .006)
        sagomato(a, .060 + (.012 if c is None else .020 if c == "fucsia" else 0), m, .010, .012)
    r = random.Random(2)
    for k in range(13):
        x = -1.38 + .195 * k
        l = r.uniform(.08, .26)
        sagomato([rett(.090, l + .14, .045)], .020, liscio(col("fucsia"), .2, .8, .03), .066, .010, x, .240 - l / 2)
    for k in range(7):
        tornito([(.085, 0), (.095, .03), (.060, .08), (.030, .12), (0, .145)], liscio(col("panna"), .4, .5, 0), -1.20 + .33 * k, .385, .050)
    scritta("GNAMME!", TITAN, -.100, -.120, .088, 2.10, .440, liscio(col("giallo"), .2, .7, .02), d=.014, smusso=.004)
    zt = pannello(rett(1.90, .170, .01), liscio(col("fucsia"), .2, .8, .03), .016, .082, x=-.100, y=-.520)
    piatta("torte · pasta di mandorla", TITAN, -.100, -.520, zt, 1.60, .105, pittura("crema", .02))


@insegna("casarano_le_fornaie_belle")
def f():
    """Forno: l'insegna ad arco del Novecento, verde bottiglia, con due mazzi di spighe che si incrociano sotto."""
    strada((3.2, 1.6))
    a = raccorda([(0, -.34), (-1.36, -.34), (-1.36, .20), (-.90, .34), (-.50, .58), (0, .66), (.50, .58), (.90, .34), (1.36, .20), (1.36, -.34), (0, -.34)], .06)[:-1]
    a = verso_su(a)
    gra, sci = metallo("oro", .3, .15, .25), metallo("ottone", .3, .15, .3)
    for s in (-1, 1):
        for d in (-.07, .0, .07):
            x0, y0, x1, y1 = s * -.34, -.46 + d * .5, s * 1.36, -.52 + d * 1.5
            p = curva([(x0, y0), ((x0 + x1) / 2, -.60 + d), (x1, y1)], False, 12)
            tubo([(x, y, .040 + .01 * (d > 0)) for x, y in p], .009, sci, morbido=False)
            for k in range(8):
                x, y = p[-1 - int(k * 1.5)]
                for v in (-1, 1):
                    sagomato([goccia(0, 0, .105, .046, (90 - s * 90) + v * 30 + s * 8)], .016, gra, .040 + .010 * (d > 0), .006, x - s * .03, y)
    z = pannello(a, pittura("bosco", .15, lucido=.6), .040, .060, filo=pittura("oro", .04), dentro=.035, spesso=.012, smusso=.010)
    piatta("Le Fornaie", LOBSTER, 0, .330, z, 1.10, .260, pittura("crema", .03))
    piatta("Belle", LOBSTER, 0, .010, z, .98, .330, pittura("oro", .03))
    for s, t in ((-1, "puccia · pizzi"), (1, "friselle")):
        piatta(t, LOBSTER, s * .900, -.060, z, .62 if s < 0 else .50, .125, pittura("crema", .03))


@insegna("casarano_pretino")
def f():
    """Forno: una tonaca vista da vicino: il nero, il colletto bianco e i bottoncini in fila."""
    strada((3.2, 1.3))
    ner = stoffa((.018, .018, .022), .3, .1)
    z = pannello(rett(2.88, 1.10, .05), ner, .030, .010, smusso=.014)
    sagomato([rett(.420, .320, .02)], .014, liscio(col("bianco"), .3, .5, .05), z, .005, -1.110, .380)
    for s in (-1, 1):
        sagomato([verso_su([(-1.110 + s * .160, .545), (-1.110 + s * .330, .545), (-1.110 + s * .250, .180), (-1.110 + s * .120, .200)])], .026, ner, z, .008)
    scatola(.012, 1.06, .004, ner, -1.000, -.03, z, .001)
    for k in range(6):
        borchia(-1.110, .130 - .120 * k, z, .030, liscio((.040, .040, .046), .2, .8, 0))
    piatta("Pretino", PLAYFAIR, .260, .110, z, 1.86, .380, pittura("crema", .03))
    piatta("pane · friselle · pizzi", PLAYFAIR, .260, -.270, z, 1.50, .140, pittura("ocra", .03))


@insegna("casarano_lulu")
def f():
    """Accessori: un fiocco di raso fucsia largo tre metri, col nome sulle due ali."""
    strada((3.2, 1.55))
    ras = liscio(col("fucsia"), .22, .7, .03)
    scu = liscio(tuple(v * .55 for v in col("fucsia")), .3, .6, .03)
    for s in (-1, 1):
        sagomato([verso_su(curva([(s * .05, -.02), (s * .40, -.30), (s * .62, -.68), (s * .86, -.54), (s * 1.08, -.58), (s * .80, -.20), (s * .30, .06)], True, 8))], .024, scu, .010, .008)
        a = verso_su(curva([(s * .10, .0), (s * .36, .30), (s * .90, .56), (s * 1.40, .50), (s * 1.46, .10), (s * 1.38, -.28), (s * .90, -.30), (s * .36, -.16)], True, 8))
        z = pannello(a, ras, .090, .030, smusso=.036)
        for k, (y0, y1) in enumerate(((.05, .30), (-.02, -.18))):
            sagomato([verso_su(curva([(s * .16, y0 * .5), (s * .40, y1 * .8), (s * .62, y1 * 1.25), (s * .38, y1 * .55)], True, 6))], .0006, scu, z, .0001)
        piatta("Lu" if s < 0 else "lù", PACIFICO, s * .930, .130, z + .001, None, .440, pittura("bianco", .02))
    sagomato([rett(.300, .420, .09)], .130, ras, .030, .050, 0, .0)
    zt = pannello(rett(1.76, .200, .10), pittura("bordeaux", .08, lucido=.4), .020, .060, y=-.560)
    piatta("moda · accessori", COMFORTAA, 0, -.560, zt, 1.36, .115, pittura("rosa", .02), grasso=.003)


@insegna("casarano_le_ombre")
def f():
    """Lampade: le lettere bianche in piedi sotto una luce radente, e le loro ombre lunghe sulla parete gialla."""
    strada((3.2, 1.45))
    a = rett(2.90, 1.24, .02)
    z = pannello(a, liscio(tinta("#e6b646"), .7, .1, .08), .024, .010)
    ins = [(l, x, al) for l, x, al, _ in in_fila("LE OMBRE", ARCHIVO, 2.30, .360, .035)]
    omb = liscio(tinta("#8a5a1c"), .8, 0, 0)
    for l, x, al in ins:
        if l == " ":
            continue
        b = lettere(testo=l, font=ARCHIVO, larg=9, alt=al, tondo=.001)
        y0 = min(p[1] for q in b for p in q)
        o = [[(px + x + (py - y0) * .95, .190 + y0 - (py - y0) * 1.25) for px, py in q][::-1] for q in b]
        sagomato(margine(o, 0, .0005, dentro=largo_(a, -.010)), .0006, omb, z, .0001)
        sagomato(b, .050, liscio(col("bianco"), .4, .4, .05), z, .004, x, .190)
    zt = pannello(rett(1.40, .160, .01), liscio(tinta("#8a5a1c"), .6, .1, .05), .012, z + .001, x=-.620, y=-.480)
    piatta("lampadari · lampade", JOSEFINO, -.620, -.480, zt, 1.24, .105, pittura("crema", .02))


@insegna("casarano_officina_gomitoli")
def f():
    """Filati: un pezzo di maglia a dritto visto da vicino, coi ferri infilati in cima."""
    strada((3.2, 1.55))
    lana = [stoffa(c, .10, .1) for c in ("petrolio", "ocra", "petrolio")]
    pu, pv = .0960, .1040
    for i in range(30):
        for j in range(11):
            c = lana[1] if j in (1, 9) else lana[0]
            x, y = -1.392 + pu * i, -.600 + pv * j
            for s in (-1, 1):
                sagomato([ovale(.066, .030, 16)], .036, c, .010 + .0008 * (j % 3), .016, x + s * .023, y, s * 54)
    leg = vero("oak_veneer_01", .5, tinge=(.66, .44, .22), forza=.5, luce=1.3)
    for g, y in ((1.5, .600), (-1.5, .640)):
        q = spostata([(-1.44, 0), (1.44, 0)], 0, y, g)
        tubo([(*q[0], .055), (*q[1], .055)], .017, leg, morbido=False)
        borchia(*q[0 if g > 0 else 1], .040, .042, pittura("carminio", .05, lucido=.6))
    z = pannello(rett(2.24, .720, .05), stoffa("crema", .20, .1), .014, .046, y=-.080, smusso=.005)
    cuciti(spostata(rett(2.17, .650, .04), 0, -.080), pittura("carminio", .03), z, .060, .0045)
    piatta("Officina", FREDOKA, 0, .150, z, 1.04, .190, pittura("petrolio", .03))
    piatta("Gomitoli", FREDOKA, 0, -.110, z, 1.50, .250, pittura("carminio", .03))
    piatta("intimo · pigiami · casa", FREDOKA, 0, -.330, z, 1.44, .115, pittura("petrolio", .03))


@insegna("casarano_melicalt")
def f():
    """Cartoleria: il righello giallo, tre metri giusti, con le tacche e i numeri."""
    strada((3.2, .95))
    a = rett(2.92, .700, .02)
    z = pannello(a, plastica("giallo", .25, .6), .020, .010, smusso=.008)
    ner = pittura("nero", .05)
    for k in range(101):
        x = -1.40 + .028 * k
        h = .130 if k % 10 == 0 else .090 if k % 5 == 0 else .055
        scatola(.006 if k % 10 else .009, h, .0005, ner, x, .345 - h / 2, z, 0)
        if k % 10 == 0 and 0 < k < 100:
            piatta(str(k // 10), OVERPASS, x, .170, z, None, .060, ner, peso=800)
    figura_("tomato", -1.180, -.130, z, .250, pittura("rosso", .04))
    piatta("Melicalt", FREDOKA, -.160, -.060, z, 1.50, .290, pittura("rosso", .04))
    piatta("cartoleria", FREDOKA, 1.010, -.050, z, .70, .125, pittura("blu", .04))
    piatta("scuola", FREDOKA, 1.010, -.200, z, .48, .115, pittura("blu", .04))
    piatta("cm", OVERPASS, -1.320, .170, z, None, .050, ner, peso=800)


@insegna("casarano_mio_nipote")
def f():
    """Moda: il gagliardetto di feltro della squadra dell'oratorio, a punta, coi bordi e i lacci."""
    strada((3.2, 1.45))
    a = [(-1.32, .600), (-1.32, -.600), (1.46, -.02), (1.46, .02)]
    fel = granuloso(col("bosco"), tuple(v * .8 for v in col("bosco")), 70, .002)
    z = pannello(verso_su(a), fel, .012, .012, smusso=.003)
    scatola(.130, 1.24, .018, granuloso(col("crema"), (.7, .62, .48), 70, .002), -1.320, 0, .010, .003)
    for y in (.50, .18, -.18, -.50):
        tubo([(-1.34, y, .032), (-1.43, y + .03, .030), (-1.47, y - .06, .020)], .010, stoffa("crema", .1, .05))
    sagomato([verso_su([(-1.20, .490), (-1.20, -.490), (1.20, 0)]), verso_su([(-1.175, .455), (-1.175, -.455), (1.11, 0)])[::-1]], .0008, pittura("ocra", .05), z, .0001)
    pi = lambda x, y: (x, y * (1 - .22 * (x + .42) / .7))
    piatta("MIO NIPOTE", ALFA, -.420, .060, z, 1.36, .300, granuloso(col("crema"), (.72, .64, .50), 70, .002), piega=pi)
    piatta("moda · accessori", ALFA, -.700, -.205, z, .84, .105, pittura("ocra", .05))


@insegna("casarano_donna_kebab")
def f():
    """Kebab: la piadina arrotolata nella stagnola, coricata, con la roba che esce dal capo."""
    strada((3.2, 1.35))
    r = random.Random(8)
    for k in range(46):
        c = ("cacao", "mattone", "verde", "rosso", "bianco", "cacao")[k % 6]
        sagomato([ovale(r.uniform(.06, .12), r.uniform(.022, .045), 16)], .030, liscio(col(c), .3, .5, .05), .050 + .0024 * (k % 18), .010, r.uniform(1.10, 1.36), r.uniform(-.34, .34), r.uniform(0, 180))
    pia = granuloso((.78, .58, .34), (.56, .34, .16), 7, .005, .4)
    sagomato([verso_su(curva([(-.4, -.42), (.9, -.44), (1.22, -.38), (1.26, 0), (1.22, .38), (.9, .44), (-.4, .42)], True, 6))], .120, pia, .010, .056)
    bor = [(.62 + (.06 if k % 2 else -.02) + r.uniform(-.02, .02), -.47 + .94 * k / 14) for k in range(15)]
    a = verso_su([(-1.20, -.40), (-.6, -.46)] + bor + [(-.6, .46), (-1.20, .40)])
    sta = metallo("alluminio", .22, .1, .1)
    for s in (-1, 1):
        sagomato([verso_su([(-1.14, s * .38), (-1.46, s * r.uniform(.2, .34)), (-1.40, s * .05), (-1.14, 0)])], .060, sta, .012, .020)
    z = pannello(a, sta, .140, .010, smusso=.050)
    for k in range(22):
        x, y = r.uniform(-1.1, .5), r.uniform(-.38, .38)
        sagomato([verso_su([(x, y), (x + r.uniform(.04, .12), y + r.uniform(-.06, .06)), (x + r.uniform(-.02, .05), y + r.uniform(.03, .08))])], .003, sta, z, .001)
    zt = pannello(rett(1.64, .640, .03), liscio(col("rosso"), .5, .3, .08), .008, z + .002, x=-.290, smusso=.002)
    piatta("Donna Kebab", OLEO, -.290, .080, zt, 1.46, .260, pittura("bianco", .03))
    piatta("kebab · piadine · patatine", OLEO, -.290, -.170, zt, 1.40, .115, pittura("giallo", .03))


@insegna("casarano_manca_gel")
def f():
    """Gelateria: le lettere di gelato lucido, e dove manca una A è rimasto solo il segno."""
    strada((3.2, 1.35))
    z = pannello(rett(2.90, 1.12, .20), liscio(col("menta"), .2, .8, .03), .030, .010, smusso=.014)
    col_ = {"M": "fucsia", "N": "crema", "C": "cacao", "G": "rosa", "E": "giallo", "L": "rosso"}
    visto = 0
    for l, x, al, m in in_fila("MANCA GEL", PAYTONE, 2.56, .440, .035):
        if l == " ":
            continue
        if l == "A":
            visto += 1
            if visto == 1:
                b = lettere(testo=l, font=PAYTONE, larg=9, alt=al, tondo=.002)
                e = [q for q in b if abs(area(q)) == max(abs(area(v)) for v in b)][0]
                cuciti([(px + x, py + .110) for px, py in e], pittura("petrolio", .03), z, .062, .006)
                piatta("?", PAYTONE, x, .090, z, None, .170, pittura("petrolio", .03))
                continue
        scritta(l, PAYTONE, x, .110, z, None, al, liscio(col(col_.get(l, "arancio")), .08, 1., 0), d=.050, smusso=.010)
    piatta("gelati · spumoni", PAYTONE, 0, -.345, z, 1.44, .140, pittura("petrolio", .03))


@insegna("casarano_stile_ottone")
def f():
    """Gioielleria: il ventaglio di raggi d'ottone degli anni Trenta su lacca nera."""
    strada((3.2, 1.6))
    a = [(-1.44, -.66), (1.44, -.66), (1.44, -.30), (1.16, -.30), (1.16, .06), (.84, .06), (.84, .36), (.48, .36), (.48, .62), (-.48, .62), (-.48, .36), (-.84, .36), (-.84, .06), (-1.16, .06), (-1.16, -.30), (-1.44, -.30)]
    ott = metallo("ottone", .18, .1, .2)
    sagomato([largo_(a, .026)], .020, ott, .010, .005)
    z = pannello(a, liscio((.012, .012, .014), .07, 1., .03), .020, .024)
    for k in range(19):
        t = math.pi * (k + .5) / 19
        p = [(.44 * math.cos(t), -.300 + .36 * math.sin(t)), (2.2 * math.cos(t), -.300 + 2.2 * math.sin(t))]
        ritaglia([riga(p, .020 if k % 2 else .010)], a, ott, z, d=.005, bordo=-.030)
    zt = pannello(rett(2.72, .520, .01), liscio((.012, .012, .014), .07, 1., .03), .022, z + .004, y=-.370)
    filetto(spostata(rett(2.72, .520, .01), 0, -.370), .022, .008, pittura("oro", .03), zt)
    scritta("STILE OTTONE", LIMELIGHT, 0, -.310, zt, 2.40, .230, ott, d=.014, smusso=.004)
    piatta("oro · argento", LIMELIGHT, 0, -.525, zt, .96, .100, pittura("crema", .02))


@insegna("casarano_stile_intimo")
def f():
    """Intimo: una striscia di pizzo nero cucita su raso cipria, col nastrino in cima."""
    strada((3.2, 1.45))
    z = pannello(rett(2.88, 1.10, .05), liscio(tinta("#dba9a0"), .25, .6, .05), .022, .010, smusso=.010)
    ner = stoffa((.030, .022, .028), .12, .05)
    for s in (-1, 1):
        n = 20
        on = [(-1.43 + 2.86 * k / 200, s * (.330 - .060 * abs(math.sin(math.pi * n * k / 200)))) for k in range(201)]
        a = verso_su(on + [(1.43, s * .530), (-1.43, s * .530)])
        buchi = []
        for k in range(n):
            x = -1.43 + 2.86 * (k + .5) / n
            buchi += [goccia(x, s * .395, .060, .038, g) for g in (30, 90, 150, 210, 270, 330)] if k % 2 == 0 else [spostata(cerchio(.030, 12), x, s * .395), spostata(cerchio(.014, 8), x - .045, s * .46), spostata(cerchio(.014, 8), x + .045, s * .46)]
            buchi.append(spostata(rett(.100, .022, .004), x, s * .505))
        sagomato(margine([a], 0, .0008, meno=buchi), .003, ner, z, .0004)
    piatta("Stile Intimo", PARISIENNE, 0, .080, z + .001, 2.10, .350, pittura("bordeaux", .03), grasso=.008)
    piatta("moda donna · uomo", JOSEFINO, 0, -.180, z + .001, 1.30, .105, pittura("bordeaux", .03))
    for s in (-1, 1):
        sagomato([verso_su(curva([(0, .55), (s * .10, .66), (s * .24, .66), (s * .22, .54), (s * .08, .52)], True, 6))], .020, liscio(col("carminio"), .2, .7, 0), z, .008)
    sagomato([ovale(.040, .050, 20)], .030, liscio(col("carminio"), .2, .7, 0), z + .004, .010, 0, .570)


@insegna("casarano_mezza_emme")
def f():
    """Lavanderia: il fustino del detersivo di una volta, coi vortici blu e la scritta che sbianca."""
    strada((3.2, 1.5))
    a = rett(2.84, 1.26, .02)
    z = pannello(a, liscio(col("arancio"), .45, .4, .1), .060, .010, smusso=.008)
    for k in range(14):
        t0 = 2 * math.pi * k / 14
        q0 = [(r_ * math.cos(t0 + r_ * 1.1) * 1.3, r_ * math.sin(t0 + r_ * 1.1)) for r_ in (.1 * j for j in range(19))]
        q1 = [(r_ * math.cos(t0 + .224 + r_ * 1.1) * 1.3, r_ * math.sin(t0 + .224 + r_ * 1.1)) for r_ in (.1 * j for j in range(19))]
        ritaglia([verso_su(q0 + q1[:0:-1])], a, liscio(col("giallo"), .45, .4, .1), z, bordo=-.008)
    b = ovale(1.24, .440, 110, .95)
    zt = pannello(b, liscio(col("blu"), .4, .5, .05), .004, z + .001, filo=pittura("bianco", .02), dentro=.026, spesso=.014, smusso=.001)
    piatta("MEZZA", ARCHIVO, 0, .210, zt, 1.16, .190, pittura("bianco", .02))
    piatta("EMME", ARCHIVO, 0, -.050, zt, 1.60, .260, pittura("giallo", .02))
    piatta("lavanderia · stireria", ARCHIVO, 0, -.300, zt, .92, .095, pittura("bianco", .02))
    sagomato([largo_(scoppio(.235, .150, 11, .05), 0)], .003, liscio(col("rosso"), .4, .4, 0), z + .006, .0006, 1.110, .440, 12)
    piatta("½", ARCHIVO, 1.110, .440, z + .0092, None, .150, pittura("bianco", .02), gradi=12)


@insegna("casarano_coiffeor")
def f():
    """Parrucchiera: il phon anni Sessanta coricato, color menta, col nome sul tubo e l'aria che esce."""
    strada((3.2, 1.55))
    cro = metallo("cromo", .2, .1, .15)
    men = liscio(col("menta"), .12, .9, .05)
    sagomato([verso_su(curva([(-.72, -.10), (-.44, -.10), (-.34, -.40), (-.38, -.70), (-.62, -.70), (-.70, -.40)], True, 6))], .080, liscio(col("cacao"), .2, .8, .05), .010, .030)
    sagomato([cerchio(.450, 70)], .110, cro, .008, .030, -.860, .140)
    a = verso_su(curva([(-1.30, .14), (-1.18, -.24), (-.80, -.33), (.0, -.20), (.66, -.16), (.66, .44), (.0, .48), (-.80, .61), (-1.18, .52)], True, 8))
    z = pannello(a, men, .140, .012, smusso=.060)
    scatola(.100, .680, .150, cro, .700, .140, .010, .014)
    for k, y in enumerate((-.10, .06, .22, .38)):
        p = [(.82 + .03 * j, y + .030 * math.sin(j * .55 + k)) for j in range(21 - (k % 2) * 3)]
        sagomato([striscia(p, .034)[0]], .010, pittura("celeste", .05), .012, .003)
    piatta("Coiffeur", DAFOE, -.270, .140, z + .001, 1.46, .360, pittura("bordeaux", .03), grasso=.006)
    sul_muro("taglio · piega", DAFOE, .620, -.480, 1.30, .230, pittura("bordeaux", .05))


@insegna("casarano_timido")
def f():
    """Abbigliamento: il nome si nasconde dietro un'asse, e fuori spuntano solo le punte."""
    strada((3.2, 1.35))
    ins = in_fila("timido", FREDOKA, 2.30, .620, .050)
    for k, (l, x, al, m) in enumerate(ins):
        scritta(l, FREDOKA, x, .070 + (.0 if l in "mo" else .06), .012, None, (al if l in "tid" else al * .76), liscio(col("salmone"), .3, .5, .05), d=.040, grasso=.006, smusso=.010)
    z = pannello(rett(2.90, .440, .02), pittura("grigio", .2, legno=True), .030, .062, y=-.290, smusso=.006)
    piatta("moda donna · uomo", FREDOKA, 0, -.290, z, 1.86, .160, pittura("crema", .04))


@insegna("casarano_orlando_furioso")
def f():
    """Abbigliamento: la spada del paladino coricata, col nome inciso sulla lama."""
    strada((3.2, 1.3))
    acc, oro = metallo("alluminio", .2, .1, .3), metallo("oro", .22, .15, .25)
    a = verso_su([(-.76, -.250), (1.12, -.230), (1.47, 0), (1.12, .230), (-.76, .250)])
    z = pannello(a, acc, .036, .020, smusso=.014)
    scatola(.120, 1.06, .070, oro, -.800, 0, .010, .020)
    for s in (-1, 1):
        borchia(-.800, s * .530, .020, .078, oro)
    tornio_x([(0, -1.34), (.060, -1.33), (.075, -1.10), (.060, -.88), (0, -.86)], vero("brown_leather", .3, tinge=(.34, .06, .05)), 0, 0, .030)
    for k in range(8):
        tornio_x([(.070, -1.31 + .056 * k), (.080, -1.305 + .056 * k), (.070, -1.30 + .056 * k)], oro, 0, 0, .030)
    borchia(-1.390, 0, .020, .085, oro)
    piatta("Orlando Furioso", GOTICO, .250, .050, z, 1.68, .250, pittura("bordeaux", .03))
    piatta("abiti · maglie · jeans", GOTICO, .190, -.160, z, 1.10, .110, pittura("nero", .03))


@insegna("casarano_salento_da_bere")
def f():
    """Birreria: il fianco della cassa di plastica delle birre, con le maniglie e i colli delle bottiglie in fila."""
    strada((3.2, 1.6))
    ve, tap = liscio((.20, .085, .025), .05, 1., 0), metallo("oro", .25, .1, .15)
    for k in range(9):
        x = -1.160 + .290 * k
        tornito([(.085, 0), (.080, .10), (.046, .20), (.042, .30), (.050, .31), (.050, .34)], ve, x, .330, .070, n=24)
        tornito([(.056, 0), (.056, .035), (.040, .050), (0, .052)], tap, x, .670, .070, n=24)
    gia = plastica("giallo", .35, .5)
    a = rett(2.90, .980, .04)
    buchi = [spostata(rett(.440, .130, .05), s * 1.060, .310) for s in (-1, 1)]
    sagomato([a] + [b[::-1] for b in buchi], .060, gia, .060, .014, 0, -.150)
    for b in buchi:
        sagomato([spostata(largo_(b, .030), 0, -.150), spostata(b, 0, -.150)[::-1]], .012, gia, .118, .005)
    z = .1202
    for s in (-1, 1):
        for k in range(3):
            scatola(.030, .480, .012, gia, s * (1.38 - .075 * k), -.300, z - .001, .004)
    piatta("SALENTO", ALFA, 0, .010, z, 1.52, .270, pittura("carminio", .05))
    piatta("DA BERE", ALFA, 0, -.260, z, 1.40, .210, pittura("nero", .05))
    piatta("birre alla spina · musica", OSWALD, 0, -.500, z, 1.60, .125, pittura("carminio", .05))


@insegna("casarano_ghiotta_pinsa")
def f():
    """Pizzeria: la latta grande dei pelati, acciaio a onde sopra e sotto e l'etichetta tutta attorno."""
    strada((3.2, 1.5))
    lat = metallo("alluminio", .25, .15, .25)
    for s in (-1, 1):
        for k in range(3):
            scatola(2.84 + (.06 if k == 2 else 0), .050, .070 + (.020 if k == 2 else 0), lat, 0, s * (.540 + .054 * k), .010, .020)
    z = pannello(rett(2.82, 1.04, .01), liscio(col("rosso"), .35, .5, .08), .066, .010, smusso=.020)
    for s in (-1, 1):
        scatola(2.78, .040, .0008, pittura("bosco", .03), 0, s * .455, z, 0)
        scatola(2.78, .012, .0008, pittura("crema", .03), 0, s * .420, z, 0)
        figura_("tomato", s * 1.130, .020, z, .420, liscio(tinta("#f04a32"), .25, .6, 0))
        figura_("tomato", s * 1.130, .020, z + .0012, .360, liscio(tinta("#8e1713"), .3, .5, 0))
    zt = pannello(cartiglio(1.66, .740), liscio(col("crema"), .4, .3, .05), .003, z, filo=pittura("bosco", .03), dentro=.026, spesso=.010, smusso=.0008)
    piatta("Ghiotta", LOBSTER, 0, .170, zt, 1.10, .270, pittura("carminio", .03))
    piatta("PINSA", ALFA, 0, -.080, zt, 1.06, .200, pittura("bosco", .03))
    piatta("pizze · rustici · panzerotti", OSWALD, 0, -.265, zt, 1.16, .090, pittura("nero", .03))


costruisci_tutte()
