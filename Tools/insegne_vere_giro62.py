"""Le insegne di Maglie rifatte, prima parte (sessantaduesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("maglie_joay_bistrot")
def f():
    """Trattoria: lo schienale di una sedia da bistrot, paglia intrecciata a due colori."""
    strada((3.2, 1.35))
    bam = liscio((.55, .30, .12), .25, .7, .15)
    fo = rett(2.80, 1.04, .30)
    sagomato([fo], .016, liscio(col("crema"), .4, .3, .1), .010, .004)
    sca = [spostata(rett(.058, .040, .006), -1.40 + .062 * i, -.50 + .044 * k) for i in range(46) for k in range(24) if (i + k) % 2 or (i % 8 == k % 8)]
    sca = [q for q in sca if all(abs(x) < 1.36 and abs(y) < .48 and (abs(x) < 1.10 or abs(y) < .22 or math.hypot(abs(x) - 1.10, abs(y) - .22) < .262) for x, y in q)]
    for k in range(3):
        sagomato(sca[k::3], .003, liscio(col("petrolio"), .35, .4, .05), .0262, .0006)
    a = largo_(fo, .020)
    tubo([(x, y, .040) for x, y in a + [a[0]]], .040, bam, True)
    z = pannello(ovale(1.08, .350, 90, .8), liscio(col("bordeaux"), .2, .8, .08), .016, .036, smusso=.006)
    filetto(ovale(1.08, .350, 90, .8), .030, .009, pittura("oro", .03), z)
    piatta("Joay Bistrot", PLAYBALL, 0, .060, z + .001, 1.66, .300, pittura("crema", .03), grasso=.004)
    piatta("cucina salentina", JOSEFINO, 0, -.190, z + .001, 1.06, .120, pittura("ocra", .03), peso=700)


@insegna("maglie_mucu")
def f():
    """Abbigliamento: il calzino a righe, lungo quanto la vetrina, col tallone e la punta di un altro colore."""
    strada((3.2, 1.45))
    lana = [stoffa(c, .12, .1) for c in ("ocra", "crema")]
    a = verso_su(raccorda([(-1.46, .02), (-1.46, .56), (.95, .56), (1.40, .46), (1.46, .10), (1.34, -.34), (1.24, -.62), (.86, -.64), (.72, -.30), (.60, .02), (-1.46, .02)], .14)[:-1])
    z = pannello(a, stoffa("petrolio", .12, .1), .040, .010, smusso=.018)
    for k in range(3):
        ritaglia([spostata(rett(.075, 2, .001), -1.36 + .130 * k, 0)], a, lana[k % 2], z - .0005, d=.003, bordo=-.016)
    ritaglia([spostata(cerchio(.40, 50), 1.44, .52)], a, lana[0], z - .0005, d=.003, bordo=-.016)
    ritaglia([spostata(rett(1.4, .5, .001), 1.0, -.62)], a, lana[0], z - .0005, d=.003, bordo=-.016)
    scritta("MUCU", PAYTONE, .010, .290, z - .002, 1.60, .400, pittura("crema", .03), d=.012, smusso=.004)
    sul_muro("moda donna · uomo", PAYTONE, -.400, -.200, 1.80, .150, pittura("petrolio", .05))


@insegna("maglie_crassico")
def f():
    """Bar: il capitello ionico, coi due riccioli di marmo, e il nome inciso sull'abaco."""
    strada((3.2, 1.45))
    m = marmo()
    sagomato([rett(2.90, .420, .010)], .090, m, .010, .010, 0, .440)
    sagomato([rett(2.10, .340, .010)], .050, m, .010, .010, 0, .070)
    for s in (-1, 1):
        sagomato([cerchio(.400, 80)], .080, m, .010, .016, s * 1.040, -.060)
        p = [(s * 1.040 + s * (.350 - .0185 * t) * math.cos(1.57 - t * .62), -.060 + (.350 - .0185 * t) * math.sin(1.57 - t * .62)) for t in [k * .22 for k in range(76)]]
        tubo([(x, y, .092) for x, y in p], .016, m)
        sagomato([cerchio(.060, 24)], .020, metallo("oro", .25, .1, .2), .088, .008, s * 1.040, -.060)
    for k in range(7):
        sagomato([ovale(.092, .130, 30)], .030, m, .055, .014, -.540 + .180 * k, .090)
    for k in range(9):
        scatola(.120, .300, .050, m, -.620 + .155 * k, -.300, .010, .030)
    piatta("CLASSICO", CINZEL, 0, .440, .1006, 2.50, .280, pittura("bordeaux", .05), peso=900, spazio=.03)
    z = pannello(rett(1.30, .190, .01), m, .020, .070, y=-.300, smusso=.004)
    piatta("caffè · aperitivi", CINZEL, 0, -.300, z, 1.14, .125, pittura("bordeaux", .05), peso=900)


@insegna("maglie_molea")
def f():
    """Cartoleria: la gomma per cancellare, mezza rosa e mezza blu, consumata su un angolo."""
    strada((3.2, 1.35))
    a = verso_su(raccorda([(-1.20, .46), (1.46, .46), (1.26, -.46), (-1.16, -.46), (-1.46, -.16), (-1.40, .22), (-1.20, .46)], .09)[:-1])
    gom = lambda c: granuloso(col(c), tuple(v * .82 for v in col(c)), 60, .002, .7)
    z = pannello(a, gom("salmone"), .080, .010, smusso=.030)
    ritaglia([[(.72, -.7), (1.7, -.7), (1.7, .7), (.86, .7)]], a, gom("azzurro"), z, d=.001, bordo=-.030)
    sagomato([[(.700, -.43), (.720, -.43), (.845, .43), (.825, .43)]], .0006, pittura("bianco", .05), z + .0012, .0001)
    r = random.Random(4)
    for k in range(16):
        g = r.uniform(0, 180)
        scatola(r.uniform(.05, .11), .020, .012, gom("salmone"), r.uniform(-1.48, -.95), r.uniform(-.63, -.52), .010, .005, gradi=g)
    piatta("Molea", FREDOKA, -.300, .080, z + .001, 1.66, .440, pittura("bordeaux", .03), peso=700)
    piatta("cartoleria · scuola", FREDOKA, -.260, -.265, z + .001, 1.42, .140, pittura("blu", .03), peso=600)


@insegna("maglie_outret_trandy")
def f():
    """Outlet: il rotolo del nastro da pacchi, che si srotola col nome stampato sopra."""
    strada((3.2, 1.45))
    av = liscio((.62, .40, .18), .15, .9, .06)
    sagomato([cerchio(.520, 90), cerchio(.300, 70)[::-1]], .120, liscio((.52, .32, .13), .2, .8, .06), .010, .010, -.930, .110)
    sagomato([cerchio(.318, 70), cerchio(.255, 70)[::-1]], .126, liscio((.48, .36, .24), .9, 0, .2), .010, .006, -.930, .110)
    for q in (.36, .40, .44, .48):
        sagomato(anello(q, q, .006, 80), .0006, liscio((.36, .21, .08), .3, .5, 0), .1302, .0001, -.930, .110)
    b = [(-.94, -.410)] + [(1.44 + (.035 if k % 2 else 0), -.410 + .0865 * k) for k in range(10)] + [(-.58, .368), (-.47, .110), (-.58, -.150)]
    z = pannello(verso_su(b), av, .006, .136, smusso=.002)
    piatta("OUTLET", ARCHIVO, .480, .190, z, 1.70, .270, pittura("crema", .04))
    piatta("TRENDY", ARCHIVO, .480, -.130, z, 1.70, .270, pittura("carminio", .04))
    sul_muro("moda donna · uomo", ARCHIVO, .480, -.560, 1.66, .140, pittura("cacao", .05))


@insegna("maglie_arghilo")
def f():
    """Maglieria: il gomitolo rosso, e il filo che se ne va a sottolineare il nome."""
    strada((3.2, 1.45))
    la = stoffa("carminio", .06, .1)
    sagomato([cerchio(.540, 80)], .100, la, .010, .090, -.900, .080)
    r = random.Random(8)
    for k in range(44):
        g, o = math.radians((k // 11) * 47 + r.uniform(-4, 4)), -.46 + .092 * (k % 11)
        m_ = math.sqrt(max(.01, .535 ** 2 - o * o))
        p = []
        for j in range(13):
            u = -1 + j / 6
            x, y = u * m_ * .97, o * (1 - .25 * u * u)
            d_ = (x * x + y * y) / .30
            p.append((-.900 + x * math.cos(g) - y * math.sin(g), .080 + x * math.sin(g) + y * math.cos(g), .030 + .088 * math.sqrt(max(0, 1 - d_)) + .0035 * (k // 11)))
        tubo(p, .015, la)
    scritta("Arghilò", LECKERLI, .560, .150, .012, 1.74, .520, la, d=.040, grasso=.006, smusso=.006)
    tubo([(-.98, -.440, .05), (-.60, -.520, .030), (-.20, -.330, .030), (.30, -.260, .030), (.90, -.330, .030), (1.30, -.240, .030), (1.47, -.350, .030)], .016, la)
    sul_muro("moda donna · uomo", LECKERLI, .560, -.510, 1.56, .140, pittura("bordeaux", .05))


@insegna("maglie_zerododici_of_benettone")
def f():
    """Bambini: il bavaglino della festa, a quadretti, col fiocco dietro e la prima pappa."""
    strada((3.2, 1.6))
    a = margine([ovale(1.44, .700, 120, .72)], 0, .004, meno=[spostata(ovale(.360, .300, 60), 0, .700)], dentro=None)[0]
    z = pannello(verso_su(a), stoffa("bianco", .2, .05), .020, .012, smusso=.006)
    for k in range(25):
        ritaglia([spostata(rett(.060, 2, .001), -1.44 + .120 * k, 0)], a, stoffa("celeste", .2, .05), z - .0003 + .00001 * k, d=.0008, bordo=-.010)
    for k in range(12):
        ritaglia([spostata(rett(3.2, .060, .001), 0, -.660 + .120 * k)], a, liscio((.32, .58, .80), .8, 0, .05), z + .0010 + .00001 * k, d=.0005, bordo=-.010) if k % 2 else None
    o = largo_(a, -.004)
    tubo([(x, y, .030) for x, y in o + [o[0]]], .024, stoffa("rosso", .1, .05), True)
    zt = pannello(ovale(1.14, .400, 90, .7), stoffa("crema", .2, .05), .006, z + .002, y=-.130, smusso=.002)
    cuciti(spostata(ovale(1.10, .365, 90, .7), 0, -.130), pittura("rosso", .03), zt, .050, .0035)
    piatta("ZERODODICI", TITAN, 0, -.040, zt, 1.86, .250, pittura("rosso", .03))
    piatta("of Benettone", TITAN, 0, -.250, zt, 1.00, .130, pittura("blu", .03))
    piatta("moda donna · uomo", FREDOKA, 0, -.400, zt, 1.06, .095, pittura("blu", .03), peso=600)


@insegna("maglie_colucci_spordswear")
def f():
    """Sport: il pettorale della corsa, con le quattro spille da balia e un po' di pieghe."""
    strada((3.2, 1.5))
    r = random.Random(6)
    a = verso_su(curva([(-1.44, .64), (-.5, .62), (.4, .655), (1.44, .63), (1.42, .1), (1.45, -.63), (.5, -.61), (-.4, -.645), (-1.45, -.62), (-1.43, 0)], True, 8))
    z = pannello(a, pittura("bianco", .1), .008, .020, smusso=.002)
    ritaglia([spostata(rett(3.2, .34, .001), 0, .560)], a, pittura("arancio", .05), z, d=.0006, bordo=-.004)
    ritaglia([spostata(rett(3.2, .26, .001), 0, -.560)], a, pittura("blu", .05), z, d=.0006, bordo=-.004)
    piatta("COLLUCCI", RACING, 0, .150, z + .0004, 2.30, .380, pittura("blu", .03))
    piatta("SPORTSWEAR", RACING, 0, -.215, z + .0004, 2.00, .250, pittura("arancio", .03))
    piatta("moda donna · uomo", RACING, 0, -.530, z + .001, 1.50, .125, pittura("bianco", .03))
    acc = metallo("cromo", .15, .1, .2)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 1.29, sy * .530
            tubo([(x - .11, y + .03, z + .012), (x + .09, y + .03, z + .014), (x + .125, y + .008, z + .014), (x + .09, y - .014, z + .014), (x - .11, y - .012, z + .010)], .0075, acc, morbido=False)
            sagomato([rett(.060, .070, .02)], .016, acc, z + .004, .006, x - .115, y + .010)


@insegna("maglie_shoas_kids")
def f():
    """Scarpe per bambini: due strappi di velcro incrociati sulla tomaia, coi puntini e le stelle."""
    strada((3.2, 1.1))
    a = rett(2.92, .960, .14)
    z = pannello(a, stoffa("blu", .12, .05), .030, .010, smusso=.010)
    cuciti(largo_(a, -.040) + [largo_(a, -.040)[0]], pittura("bianco", .03), z, .045, .004)
    for k in range(4):
        sagomato([cerchio(.046, 30), cerchio(.022, 20)[::-1]], .010, metallo("alluminio", .25, .1, .3), z, .003, -1.290, .345 - .230 * k)
    for (t, y, c, f_, w, x) in (("SHOES", .225, "rosso", "bianco", 2.30, .10), ("KIDS", -.165, "giallo", "blu", 2.30, -.02)):
        b = spostata(raccorda([(-1.16, -.165), (1.16, -.165), (1.30, 0), (1.16, .165), (-1.16, .165), (-1.16, -.165)], .05)[:-1], x, y)
        zb = pannello(verso_su(b), stoffa(c, .12, .05), .022, z, smusso=.008)
        bb = largo_(verso_su(b), -.026)
        cuciti(bb + [bb[0]], pittura("bianco", .03), zb, .040, .0032)
        piatta(t, CHANGO, x - .060, y, zb, 1.30, .215, pittura(f_, .03), spazio=.06)
    piatta("scarpe · borse", FREDOKA, 0, -.405, z, .96, .095, pittura("bianco", .03), peso=700)


@insegna("maglie_furbo_ottica")
def f():
    """Ottica: la tavola dei puntini colorati per vedere chi distingue i colori; chi legge FURBO passa."""
    strada((3.2, 1.5))
    a = ovale(1.45, .690, 110, .75)
    z = pannello(a, liscio(col("crema"), .3, .5, .05), .020, .010, smusso=.006)
    q = [[(x, y + .070) for x, y in p] for p in lettere(testo="FURBO", font=TITAN, larg=2.40, alt=.600, tondo=.001)]
    sagomato(q, .0004, pittura((.90, .58, .44), .03), z, .0001)
    def dentro_lettera(x, y):
        n = False
        for p in q:
            for i in range(len(p)):
                (x0, y0), (x1, y1) = p[i], p[i - 1]
                if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
                    n = not n
        return n
    r = random.Random(12)
    fuori = [pittura(c, .03) for c in ((.44, .60, .34), (.52, .66, .38), (.64, .72, .46), (.50, .64, .44))]
    den = [pittura(c, .03) for c in ((.50, .03, .02), (.62, .07, .02), (.40, .01, .03))]
    messi = []
    gr = {}
    for k in range(26000):
        x, y = r.uniform(-1.42, 1.42), r.uniform(-.67, .67)
        if abs(x / 1.40) ** 2.67 + abs(y / .645) ** 2.67 > 1 or (abs(x) < .84 and -.560 < y < -.330):
            continue
        d_ = r.choice((.022, .026, .030)) if k < 9000 else .015
        c = (int(x / .07), int(y / .07))
        if any((x - u) ** 2 + (y - v) ** 2 < (d_ + w + .003) ** 2 for i in (-1, 0, 1) for j in (-1, 0, 1) for u, v, w in gr.get((c[0] + i, c[1] + j), ())):
            continue
        gr.setdefault(c, []).append((x, y, d_))
        messi.append((x, y, d_))
    for m_, pu in ((0, 0), (1, 1), (2, 2), (3, 3)):
        v = [spostata(cerchio(d_, 14), x, y) for i, (x, y, d_) in enumerate(messi) if i % 4 == m_ and not dentro_lettera(x, y)]
        sagomato(v, .0010, fuori[m_], z, .0001)
    for m_ in range(3):
        v = [spostata(cerchio(d_, 14), x, y) for i, (x, y, d_) in enumerate(messi) if i % 3 == m_ and dentro_lettera(x, y)]
        sagomato(v, .0010, den[m_], z, .0001)
    piatta("OTTICA · occhiali · lenti", FREDOKA, 0, -.445, z, 1.56, .130, pittura("bordeaux", .03), peso=700)


@insegna("maglie_portaluri_pelledderia")
def f():
    """Pelletteria: il portafoglio aperto, con le tessere a sinistra e due banconote che sporgono."""
    strada((3.2, 1.35))
    cu, cu2 = vero("brown_leather", .9, tinge=(.34, .15, .06), forza=.5, luce=1.5), vero("brown_leather", .9, tinge=(.22, .09, .035), forza=.5, luce=1.3)
    for k, (c, y) in enumerate((("salvia", .10), ("rosa", .05))):
        zb = pannello(rett(2.50, .60, .01), pittura(c, .1), .004, .014 + .006 * k, x=.04 * k, y=.250 + y, smusso=.001)
        filetto(spostata(rett(2.50, .60, .01), .04 * k, .250 + y), .022, .006, pittura("bosco" if k == 0 else "bordeaux", .05), zb)
    for s in (-1, 1):
        sagomato([rett(1.440, 1.000, .08)], .040, cu2, .028, .014, s * .735, -.110)
        z = .0682
        b = spostata(rett(1.360, .920, .06), s * .735, -.110)
        cuciti(b + [b[0]], pittura("sabbia", .05), z, .036, .0035)
    for k, c in enumerate(("blu", "rosso", "crema")):
        pannello(rett(1.10, .30, .03), plastica(c), .003, .0685 + .0062 * k, x=-.735, y=.190 - .100 * k, smusso=.0006)
        pannello(rett(1.24, .30, .02), cu, .003, .0685 + .0031 + .0062 * k, x=-.735, y=.120 - .100 * k, smusso=.001)
    zs = pannello(rett(1.24, .620, .03), cu, .008, .0900, x=-.735, y=-.190, smusso=.003)
    scritta("PORTARURI", ABRIL, -.735, -.120, zs, 1.06, .200, metallo("oro", .25, .1, .1), d=.005, smusso=.001)
    piatta("pelletteria", PLAYBALL, -.735, -.340, zs, .80, .150, pittura("ocra", .03))
    zs = pannello(rett(1.24, .800, .03), cu, .008, .0685, x=.735, y=-.110, smusso=.003)
    piatta("borse", ABRIL, .735, .040, zs, .86, .200, pittura("crema", .03))
    piatta("accessori", ABRIL, .735, -.230, zs, 1.00, .180, pittura("crema", .03))


@insegna("maglie_l_arte_del_sapore")
def f():
    """Pasticceria: la sac-à-poche che ha appena scritto il nome con la crema."""
    strada((3.2, 1.45))
    cre = liscio((.92, .80, .48), .3, .7, .02)
    st = stoffa("bianco", .3, .08)
    a = verso_su(curva([(-1.46, .60), (-1.20, .66), (-.98, .52), (-.50, .10), (-.56, .02), (-1.20, .14), (-1.48, .34)], True, 8))
    z = pannello(a, st, .090, .010, smusso=.040)
    for k in range(3):
        sagomato([striscia([(-1.38 + .05 * k, .50 - .09 * k), (-.66, .10 + .02 * k)], .007)[0]], .004, stoffa("grigio", .3, .1), z - .002, .001)
    sagomato([verso_su([(-.57, .005), (-.49, .105), (-.30, -.01), (-.33, -.055)])], .070, metallo("alluminio", .2, .1, .3), .020, .014)
    tubo([(-.30, -.04, .050), (-.24, -.13, .040), (-.28, -.22, .034), (-.45, -.255, .034)], .030, cre)
    scritta("L'Arte del Sapore", PACIFICO, .500, .330, .012, 1.90, .440, liscio((.17, .05, .022), .25, .8, .05), d=.040, grasso=.006, smusso=.010)
    z = pannello(rett(2.90, .300, .15), liscio((.17, .05, .022), .25, .8, .05), .020, .010, y=-.470, smusso=.008)
    tubo([(x, -.470 + .125 * math.sin(7 * x) * 0 + .130, z + .004) for x in [-1.38 + .1 * k for k in range(28)]], .012, cre)
    piatta("pasticciotti · dolci salentini", PACIFICO, 0, -.490, z, 2.00, .160, pittura("crema", .03))


@insegna("maglie_low_desugn")
def f():
    """Abbigliamento: il limbo: l'asta è bassa e le lettere ci passano sotto schiacciate."""
    strada((3.2, 1.35))
    leg = [vero("stained_pine", .5), pittura("nero", .1)]
    for s in (-1, 1):
        scatola(.070, 1.20, .050, leg[0], s * 1.380, -.010, .010, .010)
        for k in range(4):
            tubo([(s * 1.380, -.18 + .18 * k, .060), (s * 1.380 - s * .090, -.18 + .18 * k, .075)], .013, leg[1], morbido=False)
    tubo([(-1.48, .205, .085), (1.48, .205, .085)], .030, pittura("rosso", .05), morbido=False)
    for k in range(7):
        tubo([(-1.20 + .40 * k - .08, .205, .085), (-1.20 + .40 * k + .08, .205, .085)], .0325, pittura("crema", .05), morbido=False)
    mu = [liscio(col(c), .2, .8, .03) for c in ("petrolio", "arancio", "fucsia")]
    for k, l in enumerate("LOW"):
        q = lettere(testo=l, font=TITAN, larg=3., alt=.370, tondo=.001)
        sagomato([[(px * 1.75, py) for px, py in a] for a in q], .050, mu[k], .012, .008, (-.80, -.06, .80)[k], -.080)
    sul_muro("DESIGN", TITAN, 0, .420, 1.90, .250, pittura("bordeaux", .05), spazio=.10)
    sul_muro("moda donna · uomo", TITAN, 0, -.480, 1.80, .145, pittura("bordeaux", .05))


@insegna("maglie_indimo_maglie")
def f():
    """Intimo e maglieria: il cassetto aperto del comò, coi calzini arrotolati in fila e i due pomelli."""
    strada((3.2, 1.45))
    le = pittura("menta", .15, legno=True)
    sagomato([rett(2.66, .400, .02)], .012, vero("coated_pine_02", .8, tinge=(.50, .34, .18), forza=.5), .010, .004, 0, .440)
    for s in (-1, 1):
        scatola(.060, .440, .060, le, s * 1.340, .420, .010, .006)
    cc = ("carminio", "crema", "petrolio", "ocra", "cipria", "blu", "verde", "arancio")
    for k, c in enumerate(cc):
        x = -1.120 + .320 * k
        sagomato([cerchio(.148, 44)], .060, stoffa(c, .08, .05), .024 + .0008 * (k % 2), .040, x, .420)
        m_ = stoffa(cc[(k + 3) % 8], .08, .05)
        p = [(x + (.118 - .0125 * t) * math.cos(t * 1.05 + k), .420 + (.118 - .0125 * t) * math.sin(t * 1.05 + k), .084) for t in [j * .4 for j in range(21)]]
        tubo(p, .0085, m_)
    z = pannello(rett(2.90, .860, .03), le, .100, .012, y=-.210, smusso=.014)
    b = spostata(rett(2.66, .640, .02), 0, -.210)
    sagomato([b, largo_(b, -.026)[::-1]], .010, le, z - .002, .004)
    for s in (-1, 1):
        tornito([(0, 0), (.040, 0), (.034, .020), (.072, .046), (.066, .076), (.030, .092), (0, .094)], metallo("ottone", .2, .1, .2), s * 1.130, -.210, z, "Z", 40)
    piatta("Intimo Maglie", PARISIENNE, 0, -.140, z, 1.90, .360, pittura("bordeaux", .03), grasso=.010)
    piatta("moda donna · uomo", JOSEFINO, 0, -.420, z, 1.40, .130, pittura("bosco", .03), peso=700)


@insegna("maglie_oltle")
def f():
    """Abbigliamento: il muro di mattoni sfondato: la parola è passata dall'altra parte, e l'ultima lettera è già fuori."""
    strada((3.2, 1.35))
    r = random.Random(3)
    mat = [liscio(c, .85, .05, .25) for c in ((.46, .16, .09), (.38, .12, .07), (.52, .21, .12))]
    for j in range(11):
        for i in range(9):
            x, y = -1.36 + .225 * i + (.112 if j % 2 else 0), -.545 + .108 * j
            if (x + .28) ** 2 / .72 ** 2 * 1.0 + y ** 2 / .40 ** 2 < 1 + r.uniform(-.06, .06) or x > .66:
                continue
            scatola(.214, .097, .060 + r.uniform(0, .012), mat[r.randrange(3)], x, y, .010, .006, gradi=r.uniform(-1, 1))
    for k in range(9):
        scatola(r.uniform(.07, .13), r.uniform(.05, .09), .050, mat[k % 3], r.uniform(.72, 1.42), -.575 + r.uniform(0, .05), .010, .008, gradi=r.uniform(0, 90))
    gi = liscio(col("giallo"), .2, .8, .03)
    for l, x, y, g in (("O", -.700, 0, 0), ("L", -.270, .01, 0), ("T", .140, 0, -2), ("R", .590, .02, -5), ("E", 1.150, .09, -14)):
        scritta(l, ANTON, x, y, .075 if l in "TRE" else .020, None, .520, gi, d=.045, smusso=.007, gradi=g)
    sul_muro("moda donna", ANTON, 1.090, -.330, .76, .130, pittura("carminio", .05))
    sul_muro("uomo", ANTON, 1.060, .520, .42, .130, pittura("carminio", .05))


@insegna("maglie_locanda_dei_semprici")
def f():
    """Trattoria: il foglio dell'erbario del convento, con le erbe seccate fermate da striscette di carta."""
    strada((3.2, 1.45))
    a = rotta(2.90, 1.30, .010, .06, 9)
    z = pannello(a, granuloso((.84, .74, .52), (.76, .64, .42), 30, .002, .8), .010, .012, smusso=.003)
    filetto(rett(2.76, 1.16, .01), 0, .006, pittura("marrone", .1), z)
    ve = [pittura(c, .15) for c in ((.17, .24, .09), (.26, .30, .13), (.14, .20, .12))]
    r = random.Random(2)
    for s in (-1, 1):
        g = [(s * 1.130 + .05 * math.sin(t * 3 + s), -.50 + 1.0 * t) for t in [k / 14 for k in range(15)]]
        sagomato([riga(g, .012)], .004, ve[2], z, .001)
        for k in range(1, 15):
            for q in (-1, 1):
                l = (.20 if s < 0 else .135) * (1.1 - .55 * k / 15)
                sagomato([goccia(g[k][0], g[k][1], l, l * (.26 if s < 0 else .62), 90 - q * (48 if s < 0 else 62))], .003, ve[(k + (q > 0)) % 3], z + .001 + .0002 * k, .001)
        for y, d_ in ((-.40, 12), (.12, -9)):
            pannello(rett(.20, .042, .002), pittura("crema", .1), .002, z + .008, x=s * 1.13, y=y, gradi=d_, smusso=.0004)
    piatta("Locanda", BERK, 0, .340, z, 1.10, .270, pittura("bosco", .05))
    piatta("dei Semplici", BERK, 0, .030, z, 1.56, .290, pittura("bosco", .05))
    sagomato([rett(1.10, .006, .001)], .0006, pittura("marrone", .1), z, .0001, 0, -.170)
    piatta("cucina salentina", BERK, 0, -.330, z, 1.30, .160, pittura("carminio", .05))


@insegna("maglie_fior_di_focaccia")
def f():
    """Forno: la focaccia intera con le fossette d'olio, e sopra i fiori fatti di pomodorini, olive e cipolla."""
    strada((3.2, 1.45))
    a = verso_su(curva([(-1.42, .30), (-1.10, .62), (-.3, .60), (.5, .64), (1.20, .58), (1.45, .22), (1.42, -.36), (1.05, -.62), (.2, -.60), (-.6, -.64), (-1.22, -.56), (-1.46, -.16)], True, 8))
    z = pannello(a, granuloso((.80, .52, .20), (.58, .30, .09), 14, .008, .55), .070, .010, smusso=.034)
    r = random.Random(5)
    for k in range(34):
        x, y = r.uniform(-1.30, 1.30), r.choice((-1, 1)) * r.uniform(.36, .50)
        sagomato([ovale(r.uniform(.025, .045), r.uniform(.020, .030), 16)], .0008, liscio((.50, .30, .06), .05, 1., 0), z + .00003 * k, .0002, x, y)
    pe, ol, fo = liscio(col("rosso"), .1, .9, .02), liscio((.06, .05, .03), .1, .9, 0), pittura("bosco", .05)
    for x, y, q in ((-1.12, .28, 1.), (-1.05, -.30, .85), (1.10, .30, .9), (1.16, -.26, 1.05)):
        sagomato([riga([(x, y), (x + .05, y - .16 * q), (x + .02, y - .28 * q)], .012)], .004, fo, z + .0012, .001)
        for g in (200, -20):
            sagomato([goccia(x + .045, y - .17 * q, .12 * q, .05, g)], .004, fo, z + .0014, .001)
        for j in range(6):
            t = math.pi * j / 3
            sagomato([ovale(.064 * q, .046 * q, 22)], .022, pe, z + .002, .009, x + .100 * q * math.cos(t), y + .100 * q * math.sin(t), 60 * j)
        sagomato([cerchio(.046 * q, 22)], .028, ol, z + .002, .006, x, y)
    piatta("Fior di", LOBSTER, -.0, .300, z + .001, .90, .260, pittura("bordeaux", .03))
    piatta("Focaccia", LOBSTER, 0, -.020, z + .001, 1.64, .370, pittura("bordeaux", .03))
    piatta("pane · friselle · pizzi", LOBSTER, 0, -.330, z + .001, 1.40, .140, pittura("bosco", .03))


@insegna("maglie_santi_spiliti")
def f():
    """Trattoria: la raggiera dorata degli altari, a punte lunghe e corte, col nome nell'ovale azzurro."""
    strada((3.2, 1.6))
    oro = metallo("oro", .28, .25, .4)
    r = random.Random(1)
    for k in range(72):
        t = 2 * math.pi * k / 72
        l = (1., .80, .90, .76)[k % 4]
        c, s = math.cos(t), math.sin(t)
        q = .030
        p = [(.80 * c * 1.0 - q * s, .36 * s + q * c), (.80 * c + q * s, .36 * s - q * c), (1.47 * l * c, .74 * l * s)]
        if k % 2:
            p = [p[0], p[1], (1.47 * l * c + .012 * s, .74 * l * s - .012 * c), (1.47 * l * c - .012 * s, .74 * l * s + .012 * c)]
        sagomato([verso_su(p)], .016, oro, .014 + .004 * (k % 4), .003)
    z = pannello(ovale(1.04, .480, 110), oro, .030, .036, smusso=.012)
    z = pannello(ovale(.970, .415, 110), liscio(tinta("#2f5f8a"), .3, .5, .08), .006, z - .002, smusso=.002)
    piatta("Santi Spiriti", GOTICO, 0, .070, z, 1.66, .330, pittura("crema", .03))
    piatta("cucina salentina", GOTICO, 0, -.220, z, 1.00, .130, pittura("giallo", .03))


@insegna("maglie_beipei")
def f():
    """Abbigliamento: sette bottoni grossi come piatti, uno per lettera, cuciti su un pezzo di panno."""
    strada((3.2, 1.2))
    a = [(x, y) for x, y in rotta(2.90, .960, .006, .05, 4)]
    z = pannello(a, stoffa("salvia", .15, .1), .014, .010, smusso=.004)
    cc = ("rosso", "giallo", "petrolio", "fucsia", "arancio", "blu", "verde")
    for k, l in enumerate("BEIPEI"):
        x = -1.175 + .470 * k
        m_ = liscio(col(cc[k]), .12, .9, .03)
        sagomato([cerchio(.215, 60)], .024, m_, z, .010, x, .110)
        sagomato([cerchio(.215, 60), cerchio(.180, 60)[::-1]], .012, m_, z + .022, .005, x, .110)
        piatta(l, BOWLBY, x, .110, z + .0245, None, .200, pittura("crema" if cc[k] not in ("giallo",) else "bordeaux", .03))
        for s in (-1, 1):
            tubo([(x + s * .145, .135, z + .024), (x + s * .145, .085, z + .024)], .008, pittura("crema", .05), morbido=False)
    piatta("moda donna · uomo", BOWLBY, 0, -.290, z, 1.84, .140, pittura("bordeaux", .03))


@insegna("maglie_ettore_maluccio")
def f():
    """Ferramenta: la cassetta degli attrezzi rossa, chiusa coi due ganci, col manico e un po' ammaccata."""
    strada((3.2, 1.45))
    ro = liscio(col("carminio"), .22, .8, .22)
    ac = metallo("alluminio", .25, .3, .5)
    tubo([(-.52, .400, .055), (-.50, .600, .055), (.50, .600, .055), (.52, .400, .055)], .034, ac, morbido=False)
    tubo([(-.40, .600, .055), (.40, .600, .055)], .048, liscio((.03, .03, .032), .5, .3, .05), morbido=False)
    sagomato([verso_su(raccorda([(-1.44, .10), (-1.30, .44), (1.30, .44), (1.44, .10), (-1.44, .10)], .05)[:-1])], .090, ro, .010, .016)
    z = pannello(rett(2.90, .700, .03), ro, .080, .010, y=-.270, smusso=.014)
    for s in (-1, 1):
        scatola(.160, .230, .020, ac, s * 1.040, .080, .100, .008)
        scatola(.100, .060, .024, ac, s * 1.040, .020, .118, .008)
        scatola(.110, .700, .006, ac, s * 1.370, -.270, z, .003)
        for k in range(4):
            borchia(s * 1.370, -.54 + .18 * k, z + .006, .014, ac)
    piatta("ETTORE MALUCCIO", ANTON, 0, -.205, z, 2.30, .270, pittura("crema", .06), spazio=.02)
    piatta("ferramenta · casalinghi", ANTON, 0, -.465, z, 1.50, .140, pittura("giallo", .05), spazio=.02)


@insegna("maglie_matlicoti")
def f():
    """Abbigliamento: la spalliera di velluto imbottita a bottoni, e il nome che ci affonda."""
    strada((3.2, 1.35))
    ve = liscio(tinta("#c9652a"), .55, .5, .05)
    px, py = .290, .200
    for j in range(-3, 4):
        for i in range(-6, 7):
            x, y = i * px + (px / 2 if j % 2 else 0), j * py
            if abs(x) > 1.33 or abs(y) > .50:
                continue
            q = [(x - px / 2 + .006, y), (x, y - py + .006), (x + px / 2 - .006, y), (x, y + py - .006)]
            b = [p for p in dentro([q], rett(2.70, 1.02, .10)) if abs(area(p)) > .004]
            for p in b:
                sagomato([verso_su(raccorda(list(p) + [p[0]], .008)[:-1])], .050, ve, .010 + .0002 * ((i + j) % 3), .012)
    for j in range(-2, 3):
        for i in range(-5, 6):
            x, y = i * px + (0 if j % 2 else px / 2), j * py
            if abs(x) < 1.28:
                borchia(x, y, .044, .020, metallo("oro", .2, .1, .1))
    o = rett(2.80, 1.12, .14)
    tubo([(x, y, .050) for x, y in o + [o[0]]], .042, vero("dark_wood", .5), True)
    z = pannello(rett(2.10, .480, .24), liscio(col("crema"), .4, .3, .05), .016, .066, smusso=.006)
    piatta("Matlicoti", PLAYFAIR, 0, .085, z, 1.60, .300, pittura("bordeaux", .03), peso=900)
    piatta("moda donna · uomo", PLAYFAIR, 0, -.170, z, 1.20, .110, pittura("arancio", .03), peso=800)


@insegna("maglie_due_volte_da_umbelto")
def f():
    """Trattoria: il secondo giro: due piatti fondi uguali, accavallati, e il fazzoletto col nome."""
    strada((3.2, 1.1))
    for s, t in ((-1, "Due"), (1, "Volte")):
        por = liscio(col("bianco"), .06, 1., .04)
        x = s * .960
        sagomato([ovale(.520, .500, 90)], .024, por, .010, .010, x, 0)
        z = pannello(ovale(.380, .365, 80), liscio((.86, .84, .78), .06, 1., .02), .004, .0342, x=x, smusso=.002)
        sagomato(anello(.455, .437, .012, 90), .0006, pittura("carminio", .03), .0342, .0001, x, 0)
        sagomato(anello(.490, .471, .020, 90), .0006, pittura("carminio", .03), .0342, .0001, x, 0)
        piatta(t, OLEO, x, .0, z, .62, .230 if s < 0 else .220, pittura("carminio", .03))
    for s in (-1, 1):
        po = metallo("alluminio", .15, .1, .2)
    z = pannello(rett(1.160, .600, .02), stoffa("petrolio", .2, .05), .010, .062, smusso=.003)
    b = rett(1.100, .540, .01)
    cuciti(b + [b[0]], pittura("crema", .03), z, .040, .0032)
    piatta("da Umbelto", OLEO, 0, .090, z, 1.00, .210, pittura("crema", .03))
    piatta("cucina salentina", OLEO, 0, -.120, z, .94, .115, pittura("giallo", .03))


@insegna("maglie_2002")
def f():
    """Bar: 2002, e gli zeri sono due cd: quelli masterizzati per gli amici."""
    strada((3.2, 1.3))
    ar = liscio(col("blu"), .15, .9, .04)
    for s in (-1, 1):
        scritta("2", RIGHTEOUS, s * 1.170, .130, .012, None, .700, ar, d=.050, smusso=.008)
        x = s * .400
        sagomato([cerchio(.365, 100), cerchio(.060, 40)[::-1]], .010, metallo("cromo", .12, .05, .05), .030, .003, x, .130)
        cl = ((.85, .25, .55), (.95, .70, .20), (.25, .75, .45), (.25, .50, .90))
        for g in (20, 200):
            for k, c in enumerate(cl):
                t0, t1 = math.radians(g + 13 * k + 40 * s), math.radians(g + 13 * k + 12 + 40 * s)
                p = [(.345 * math.cos(t0), .345 * math.sin(t0)), (.345 * math.cos(t1), .345 * math.sin(t1)), (.150 * math.cos(t1), .150 * math.sin(t1)), (.150 * math.cos(t0), .150 * math.sin(t0))]
                sagomato([verso_su(p)], .0006, liscio(c, .1, 1., 0), .0402, .0001, x, .130)
        sagomato([cerchio(.120, 50), cerchio(.062, 40)[::-1]], .002, liscio((.75, .80, .84), .05, 1., 0), .0402, .0006, x, .130)
    z = pannello(rett(2.60, .240, .12), pittura("arancio", .05, lucido=.5), .020, .012, y=-.450, smusso=.006)
    piatta("caffè · cornetti · pasticciotti", RIGHTEOUS, 0, -.455, z, 2.30, .140, pittura("blu", .03))


@insegna("maglie_panino_dream")
def f():
    """Trattoria: la nuvoletta del sogno: in basso due bolle, e sopra, al posto del sogno, il nome."""
    strada((3.2, 1.6))
    nu = liscio(col("bianco"), .35, .5, .03)
    cer = [(-1.06, .12, .36), (-.66, .36, .36), (-.16, .42, .33), (.36, .40, .36), (.84, .30, .36), (1.10, .04, .34), (.70, -.14, .30), (.10, -.18, .30), (-.50, -.16, .32)]
    a = fusa(*[spostata(cerchio(q, 50), x, y) for x, y, q in cer], spostata(rett(1.8, .5, .1), 0, .12), tondo=.02)
    sagomato([largo_(a, .022)], .030, pittura("blu", .05), .010, .008)
    z = pannello(a, nu, .020, .038, smusso=.010)
    for x, y, q in ((-.96, -.440, .115), (-1.20, -.620, .075)):
        sagomato([cerchio(q + .016, 40)], .024, pittura("blu", .05), .010, .008, x, y)
        sagomato([cerchio(q, 40)], .020, nu, .030, .008, x, y)
    piatta("Panino", LILITA, -.02, .440, z, 1.20, .290, pittura("carminio", .03))
    piatta("Dream", LILITA, 0, .135, z, 1.30, .310, pittura("blu", .03))
    piatta("cucina salentina", LILITA, 0, -.115, z, 1.30, .135, pittura("arancio", .03))
    pa = granuloso((.72, .40, .14), (.58, .28, .08), 20, .004, .4)
    x = .86
    sagomato([rett(.96, .100, .05)], .060, pa, .012, .020, x, -.690)
    sagomato([onda(1.00, .060, .016, 6)], .070, pittura("verde", .05), .012, .010, x, -.625)
    sagomato([lunetta(.94, .170)], .064, pa, .012, .024, x, -.520)


@insegna("maglie_loffledo")
def f():
    """Gioielli: il braccialetto con la piastrina: maglie grosse d'oro ai lati e il nome inciso."""
    strada((3.2, 1.15))
    oro = metallo("oro", .18, .1, .15)
    for s in (-1, 1):
        for k in range(4):
            x = s * (1.010 + .130 * k)
            if k % 2:
                sagomato([spostata(rett(.190, .050, .024), 0, 0)], .050, oro, .018, .016, x, .100)
            else:
                sagomato([rett(.210, .260, .100), rett(.110, .160, .050)[::-1]], .040, oro, .022, .014, x, .100)
    z = pannello(rett(1.840, .560, .16), oro, .050, .020, y=.100, smusso=.018)
    b = spostata(rett(1.700, .420, .11), 0, .100)
    filetto(b, 0, .010, pittura("bordeaux", .05), z)
    piatta("Loffledo", GREAT, 0, .110, z, 1.60, .420, pittura("bordeaux", .03), grasso=.012)
    sul_muro("ORO · ARGENTO", CINZEL, 0, -.380, 1.50, .140, pittura("bordeaux", .05), peso=900, spazio=.05)


@insegna("maglie_amerie")
def f():
    """Trattoria: la grattugia di latta, coricata, coi buchi in fila e il nome sulla banda liscia."""
    strada((3.2, 1.2))
    la = metallo("alluminio", .28, .25, .5)
    sagomato([rett(.480, .600, .20), rett(.330, .440, .13)[::-1]], .050, pittura("rosso", .15, lucido=.5), .020, .014, -1.210, .030)
    a = verso_su(raccorda([(-1.12, -.34), (-1.12, .40), (1.45, .52), (1.45, -.46), (-1.12, -.34)], .05)[:-1])
    z = pannello(a, la, .070, .010, smusso=.014)
    nero = liscio((.03, .03, .034), .8, 0, 0)
    for i in range(23):
        for s in (-1, 1):
            for j in range(2):
                x = -.98 + .104 * i + (.052 if j else 0)
                y = s * (.300 + .018 * (x + 1) / 1.2 * 2 + .082 * j) + .030
                if abs(y - .03) > .46 or x > 1.38:
                    continue
                sagomato([cerchio(.026, 18)], .0008, nero, z, .0002, x, y)
                sagomato([verso_su([(.026 * math.cos(t), .026 * math.sin(t)) for t in [math.pi * k / 8 for k in range(9)]])], .012, la, z, .004, x, y + .004)
    zt = pannello(rett(2.24, .410, .02), pittura("crema", .12), .004, z + .012, x=.160, y=.030, smusso=.001)
    piatta("AMERIE", ALFA, .160, .085, zt, 1.70, .230, pittura("carminio", .05), spazio=.03)
    piatta("cucina salentina", ALFA, .160, -.110, zt, 1.16, .110, pittura("bosco", .05))


@insegna("maglie_giolgio_santese")
def f():
    """Ottica: la pezzuola per le lenti, coi bordi a zigzag e un angolo piegato."""
    strada((3.2, 1.45))
    n, m = 40, 18
    zz = lambda k: .028 if k % 2 else 0
    b = [(-1.42 + 2.84 * k / n, -.64 + zz(k)) for k in range(n)] + [(1.42 + zz(k), -.64 + 1.28 * k / m) for k in range(m - 7)]
    yt = b[-1][1]
    b += [(.84, .64)] + [(x, .64 + zz(k) * 0 + (.028 if k % 2 else 0)) for k, x in enumerate([.78 - .0710 * i for i in range(31)])] + [(-1.42 - zz(k), .64 - 1.28 * k / m) for k in range(m)]
    a = verso_su(b)
    st = stoffa("celeste", .08, .03)
    z = pannello(a, st, .010, .012, smusso=.003)
    for k in range(-9, 10):
        ritaglia([riga([(k * .30 - .7, -.7), (k * .30 + .7, .7)], .010)], a, liscio(tuple(min(1, v * 1.25) for v in col("celeste")), .7, 0, 0), z + .00002 * k + .0003, d=.0004, bordo=-.030)
    sagomato([verso_su([(.84, .64), (1.42, yt), (.90, yt - .03)])], .012, stoffa("petrolio", .08, .03), z + .002, .003)
    piatta("Giolgio", POPPINS, -.320, .280, z + .001, 1.30, .330, pittura("notte", .03), peso=800)
    piatta("Santese", POPPINS, -.080, -.070, z + .001, 1.60, .330, pittura("notte", .03), peso=800)
    piatta("occhiali · lenti", POPPINS, -.080, -.420, z + .001, 1.36, .150, pittura("bordeaux", .03), peso=700)


@insegna("maglie_arancinelia_siciliana")
def f():
    """Rosticceria: la sponda del carretto siciliano, dipinta a riquadri, triangoli e soli."""
    strada((3.2, 1.35))
    a = rett(2.92, 1.10, .03)
    z = pannello(a, pittura("giallo", .15, legno=True), .040, .010, smusso=.008)
    for s in (-1, 1):
        for k in range(22):
            x = -1.386 + .132 * k
            sagomato([verso_su([(x - .060, s * .530), (x + .060, s * .530), (x, s * .425)])], .0008, pittura(("rosso", "blu", "verde")[k % 3], .12), z, .0002)
        sagomato([rett(2.84, .012, .001)], .0009, pittura("crema", .08), z, .0002, 0, s * .405)
    for s in (-1, 1):
        x = s * 1.220
        sagomato([rett(.400, .740, .01)], .006, pittura("crema", .1), z, .002, x, 0)
        for k in range(16):
            t = math.pi * k / 8
            sagomato([goccia(.085 * math.cos(t), .085 * math.sin(t), .095, .040, math.degrees(t))], .0008, pittura(("rosso", "arancio")[k % 2], .05), z + .006, .0002, x, 0)
        sagomato([cerchio(.085, 40)], .0010, pittura("giallo", .05), z + .006, .0002, x, 0)
        for sy in (-1, 1):
            for j in (-1, 0, 1):
                sagomato([poligono(4, .050)], .0008, pittura("blu" if j else "verde", .05), z + .006, .0002, x + .115 * j, sy * .275)
    piatta("Arancineria", SANCREEK, 0, .215, z + .001, 1.86, .290, pittura("carminio", .05))
    piatta("Siciliana", SANCREEK, 0, -.085, z + .001, 1.50, .250, pittura("blu", .05))
    piatta("pizze · rustici · panzerotti", ALFA, 0, -.320, z + .001, 1.66, .115, pittura("bosco", .05))


costruisci_tutte()
