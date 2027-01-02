"""Le insegne di Maglie rifatte, terza parte (sessantaquattresimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("maglie_il_cantone_dei_golosi")
def f():
    """Bar: la caramella incartata, a righe, coi due ciuffi di cellofan attorcigliati."""
    strada((3.2, 1.35))
    ro, cr = liscio(col("carminio"), .08, 1., .03), liscio(col("crema"), .08, 1., .03)
    for s in (-1, 1):
        for k in range(7):
            g = -48 + 16 * k
            sagomato([verso_su([(0, -.030), (.50, -.085), (.455, 0), (.50, .085), (0, .030)])], .016, ro if k % 2 == 0 else cr, .020 + .004 * (k % 2) + .0005 * k, .005, s * .990, 0, g if s > 0 else 180 - g)
    a = ovale(1.10, .560, 100, .75)
    z = pannello(a, ro, .080, .030, smusso=.040)
    for s in (-1, 1):
        for k in range(3):
            x = s * (.72 + .13 * k)
            ritaglia([[(x - .030, -.7), (x + .030, -.7), (x + .030 + .10, .7), (x - .030 + .10, .7)]], a, cr, z - .0010, d=.003, bordo=-.030)
    zt = pannello(ovale(.900, .400, 90, .8), cr, .010, z + .003, smusso=.004)
    piatta("Il Cantone", PACIFICO, 0, .170, zt, 1.16, .250, pittura("carminio", .03))
    piatta("dei Golosi", PACIFICO, 0, -.080, zt, 1.16, .250, pittura("carminio", .03))
    piatta("caffè · pasticciotti", PACIFICO, 0, -.280, zt, 1.00, .115, pittura("cacao", .03))


@insegna("maglie_berami")
def f():
    """Trattoria: la lettera d'amore: la busta chiusa dalla ceralacca, e un bacio stampato."""
    strada((3.2, 1.4))
    ca = pittura(tinta("#f0dfc4"), .06)
    a = rett(2.86, 1.24, .012)
    z = pannello(a, ca, .012, .010, smusso=.002)
    li = pittura((.62, .50, .36), .05)
    sagomato([riga([(-1.42, -.61), (-.30, -.02)], .008), riga([(1.42, -.61), (.30, -.02)], .008)], .0006, li, z, .0001)
    zf = pannello(verso_su(raccorda([(-1.43, .62), (0, .06), (1.43, .62), (-1.43, .62)], .05)[:-1]), pittura(tinta("#e6d0ae"), .06), .006, z + .001, smusso=.002)
    ce = liscio((.50, .02, .03), .12, .9, .03)
    r = random.Random(3)
    b = [((.205 + .020 * math.sin(3 * t) + .012 * math.sin(7 * t)) * math.cos(t), (.200 + .020 * math.sin(3 * t) + .012 * math.sin(5 * t)) * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]]
    sagomato([b], .026, ce, zf, .012, 0, .190)
    sagomato([cerchio(.140, 50), cerchio(.126, 50)[::-1]], .006, ce, zf + .026, .002, 0, .190)
    figura_("hearts", 0, .190, zf + .026, .170, liscio((.70, .06, .06), .12, .9, 0), d=.005)
    piatta("Bel", PARISIENNE, -.560, -.220, z + .001, .70, .330, pittura("bordeaux", .03), grasso=.012)
    piatta("Ami", PARISIENNE, .500, -.220, z + .001, .84, .330, pittura("bordeaux", .03), grasso=.012)
    piatta("cucina salentina", PARISIENNE, 0, -.480, z + .001, 1.30, .160, pittura("bordeaux", .03), grasso=.006)
    la = pittura("rosso", .25)
    for s in (-1, 1):
        p = [(-.15, 0), (-.07, s * .060), (-.02, s * (.070 if s > 0 else .085)), (0, s * (.055 if s > 0 else .088)), (.02, s * (.070 if s > 0 else .085)), (.07, s * .060), (.15, 0), (0, s * .012)]
        sagomato([spostata(verso_su(curva(p, True, 6)), 1.14, -.150, 18)], .0006, la, z + .001, .0001)


@insegna("maglie_officima_della_birra")
def f():
    """Birreria: l'apribottiglie di ferro, grosso come un attrezzo d'officina, e il tappo appena saltato."""
    strada((3.2, 1.4))
    fe, ro = metallo("alluminio", .22, .25, .4), plastica("rosso", .25, .7, .06)
    o = ovale(.440, .450, 80)
    bu = verso_su(raccorda([(-.24, -.24), (-.20, .25), (.26, .25), (.26, -.24), (.06, -.24), (.02, -.14), (-.06, -.14), (-.10, -.24), (-.24, -.24)], .05)[:-1])
    sagomato([o, bu[::-1]], .060, fe, .010, .014, -1.020, .060)
    scatola(.34, .250, .050, fe, -.520, .060, .012, .010)
    z = pannello(rett(1.960, .620, .16), ro, .100, .010, x=.490, y=.060, smusso=.034)
    sagomato([cerchio(.062, 30), cerchio(.040, 24)[::-1]], .008, fe, z - .002, .003, 1.340, .060)
    sagomato([cerchio(.040, 24)], .001, liscio((.03, .02, .02), .8, 0, 0), z, .0002, 1.340, .060)
    piatta("OFFICINA", BLACKOPS, .420, .165, z, 1.50, .240, pittura("crema", .04))
    piatta("DELLA BIRRA", BLACKOPS, .420, -.090, z, 1.50, .170, pittura("giallo", .04))
    t = [((.118 + (.012 if k % 2 else -.004)) * math.cos(math.pi * k / 21), (.118 + (.012 if k % 2 else -.004)) * math.sin(math.pi * k / 21)) for k in range(42)]
    sagomato([t], .040, liscio(col("giallo"), .15, .9, .05), .012, .014, -1.300, -.510)
    sagomato([cerchio(.060, 30)], .001, pittura("carminio", .05), .0525, .0002, -1.300, -.510)
    sul_muro("birre · panini", BLACKOPS, .300, -.480, 1.60, .170, pittura("bordeaux", .05))


@insegna("maglie_max_rispalmio")
def f():
    """Market: il porcellino salvadanaio, lungo, con la moneta a metà nella fessura."""
    strada((3.2, 1.55))
    ro = liscio(tinta("#e58f97"), .07, 1., .04)
    sagomato([cerchio(.170, 50)], .030, metallo("oro", .2, .1, .2), .050, .006, -.10, .600)
    for x in (-.86, -.56, .46, .78):
        sagomato([rett(.200, .300, .05)], .080, ro, .014, .030, x, -.580)
    tubo([(-1.18, .12, .05), (-1.34, .22, .05), (-1.40, .08, .05), (-1.30, .04, .05), (-1.34, .30, .05), (-1.46, .34, .05)], .022, ro)
    a = verso_su(curva([(-1.24, 0), (-1.10, .38), (-.5, .55), (.2, .55), (.74, .44), (1.10, .30), (1.26, .06), (1.18, -.24), (.80, -.44), (.1, -.52), (-.6, -.50), (-1.12, -.34)], True, 10))
    for x, g in ((.62, 62), (.84, 40)):
        sagomato([goccia(x, .36, .300, .200, g)], .050, ro, .030 + .01 * (x > .7), .020)
    z = pannello(a, ro, .110, .012, smusso=.060)
    sagomato([ovale(.120, .170, 40)], .070, ro, .080, .024, 1.330, -.020)
    for s in (-1, 1):
        sagomato([ovale(.020, .038, 16)], .002, liscio((.35, .08, .09), .5, .2, 0), .1502, .0004, 1.330 + s * .042, -.020)
    sagomato([rett(.420, .030, .015)], .002, liscio((.2, .03, .04), .6, 0, 0), z - .001, .0004, -.10, .470)
    sagomato([cerchio(.030, 20)], .008, liscio((.03, .02, .02), .1, .9, 0), z - .002, .003, .980, .150)
    piatta("Massimo", LILITA, -.120, .240, z + .001, 1.24, .240, pittura("bordeaux", .03))
    piatta("RISPARMIO", LILITA, -.120, -.030, z + .001, 1.84, .290, pittura("blu", .03))
    piatta("alimentari · casa", LILITA, -.120, -.300, z + .001, 1.24, .130, pittura("bordeaux", .03))


@insegna("maglie_occhiari_ff")
def f():
    """Ottica: la valigetta delle lenti di prova, in fila nel velluto, ognuna con la sua linguetta."""
    strada((3.2, 1.4))
    le, ve = vero("lacquered_cherry_wood", 1., forza=.5, luce=1.3), stoffa("blu", .15, .05)
    a = rett(2.92, 1.24, .04)
    sagomato([a, rett(2.76, 1.08, .02)[::-1]], .070, le, .010, .012)
    sagomato([rett(2.80, 1.12, .02)], .012, ve, .012, .001)
    for j, y in enumerate((.370, -.370)):
        for k in range(9):
            x = -1.200 + .300 * k
            c = ("rosso", "nero")[j]
            me = metallo("ottone" if j == 0 else "alluminio", .2, .1, .2)
            sagomato([cerchio(.118, 40), cerchio(.098, 40)[::-1]], .014, me, .034, .004, x, y)
            sagomato([cerchio(.100, 40)], .004, liscio((.66, .80, .88) if k % 3 else ((.85, .55, .45) if j == 0 else (.55, .75, .55)), .03, 1., 0), .034, .001, x, y)
            sagomato([ovale(.050, .012, 16)], .0006, pittura("bianco", 0), .0382, .0001, x - .025, y + .045, 30)
            sagomato([rett(.046, .060, .01)], .010, me, .034, .003, x, y - .135 if j == 0 else y + .135)
    z = pannello(rett(2.60, .330, .02), pittura("crema", .08), .020, .046, smusso=.003)
    piatta("OCCHIALI FF", POIRET, 0, .010, z, 1.90, .210, pittura("blu", .03), grasso=.012, spazio=.04)
    zb = pannello(rett(1.30, .140, .01), metallo("ottone", .25, .15, .2), .010, .082, y=-.565, smusso=.003)
    piatta("occhiali · lenti", JOSEFINO, 0, -.565, zb, 1.06, .100, pittura("nero", .02), peso=700)


@insegna("maglie_rimnel")
def f():
    """Estetica: lo scovolino del mascara, coricato, e la riga nera che ha appena lasciato."""
    strada((3.2, 1.05))
    ner, oro = liscio((.022, .018, .024), .15, .9, .02), metallo("oro", .18, .1, .15)
    sagomato([rett(1.90, .440, .10)], .110, liscio(col("fucsia"), .1, 1., .03), .010, .040, -.500, .060)
    sagomato([rett(.120, .450, .02)], .112, oro, .010, .020, .490, .060)
    tubo([(.53, .060, .064), (.72, .060, .064)], .022, ner, morbido=False)
    tubo([(.70, .060, .064), (1.44, .060, .064)], .034, ner, morbido=False)
    for k in range(38):
        x = .745 + .0185 * k
        h = .165 * math.sin(math.pi * (.10 + .80 * k / 37)) ** .6
        for s in (-1, 1):
            tubo([(x, .060, .064), (x + .022 * s, .060 + s * h, .064 + .01 * (k % 3))], .0062, ner, morbido=False)
    piatta("Rimmel", DAFOE, -.520, .070, .1206, 1.50, .340, pittura("crema", .02), grasso=.008)
    sagomato([verso_su(curva([(-1.44, -.36), (-.6, -.285), (.5, -.29), (1.46, -.39), (.5, -.46), (-.6, -.47), (-1.30, -.44)], True, 8))], .004, ner, .0102, .001)
    piatta("bellezza · benessere", JOSEFINO, -.080, -.376, .0143, 1.56, .125, pittura("crema", .02), peso=700)


@insegna("maglie_ci_sushi_asian_cibo")
def f():
    """Cucina: il nigiri: il cuscino di riso, la fetta di salmone rigata e la striscia d'alga col nome."""
    strada((3.2, 1.4))
    ri = liscio((.88, .87, .82), .3, .6, .02)
    r = random.Random(7)
    sagomato([rett(2.66, .480, .20)], .060, ri, .010, .030, 0, -.300)
    for k in range(420):
        x, y = r.uniform(-1.28, 1.28), -.300 + r.uniform(-.235, .235)
        if abs(x) > 1.16 and abs(y + .3) > .15:
            continue
        sagomato([ovale(.040, .017, 12)], .016, ri, .062 + .00004 * k, .008, x, y, r.uniform(0, 180))
    a = verso_su(curva([(-1.46, -.10), (-1.40, .30), (-.9, .54), (0, .60), (.9, .54), (1.40, .30), (1.46, -.10), (1.1, -.16), (0, -.10), (-1.1, -.16)], True, 10))
    z = pannello(a, liscio((.88, .30, .10), .1, 1., .02), .080, .050, smusso=.036)
    for k in range(13):
        x = -1.44 + .225 * k
        ritaglia([riga([(x, -.2), (x + .09, .10), (x + .25, .35), (x + .50, .65)], .026)], a, liscio((.96, .66, .46), .1, 1., 0), z + .00002 * k, d=.0008, bordo=-.032)
    al = liscio((.016, .036, .022), .2, .7, .05)
    zt = pannello(rett(1.84, .470, .02), al, .008, z + .002, y=.200, smusso=.003)
    piatta("Sì Sushi", KNEWAVE, 0, .255, zt, 1.36, .270, pittura("crema", .03))
    piatta("ASIAN FOOD", RIGHTEOUS, 0, .045, zt, 1.10, .125, pittura("giallo", .03), spazio=.05)
    zb = pannello(rett(2.00, .190, .02), al, .008, .102, y=-.390, smusso=.003)
    piatta("pizze · rustici · panzerotti", RIGHTEOUS, 0, -.390, zb, 1.80, .120, pittura("crema", .03))


@insegna("maglie_topa")
def f():
    """Tabacchi: il battiscopa col buco del topo: dentro è buio, fuori spunta solo la coda."""
    strada((3.2, 1.3))
    bi = pittura("crema", .2, legno=True)
    bu = [(1.02 + .230 * math.cos(t), -.260 + .310 * math.sin(t)) for t in [math.pi * k / 30 for k in range(31)]]
    b = [(-1.46, .440), (-1.46, -.570), (.790, -.570)] + bu[::-1] + [(1.250, -.570), (1.46, -.570), (1.46, .440)]
    z = pannello(verso_su(b), bi, .050, .012, smusso=.006)
    for y, h, d_ in ((.480, .090, .070), (.380, .040, .062)):
        scatola(2.94, h, d_, bi, 0, y, .012, .012)
    sagomato([[(.800, -.560)] + bu[::-1] + [(1.240, -.560)]], .004, liscio((.012, .010, .012), .9, 0, 0), .0102, .0005)
    gr = liscio(tinta("#d98f92"), .35, .5, .03)
    tubo([(1.06, -.44, .020), (1.02, -.50, .050), (.90, -.540, .080), (.60, -.540, .080), (.34, -.50, .080), (.16, -.545, .080), (-.06, -.53, .080)], .018, gr)
    figura_("cheese-wedge", .62, .140, z, .300, pittura("ocra", .05))
    piatta("Topà", TITAN, -.450, .030, z, 1.64, .420, pittura("bordeaux", .04))
    piatta("sali e tabacchi", TITAN, -.560, -.330, z, 1.50, .160, pittura("petrolio", .04))


@insegna("maglie_il_pasticci9")
def f():
    """Pasticceria: il nove di pasta frolla, dorato, con la crema nell'occhiello e l'amarena."""
    strada((3.2, 1.5))
    fr = granuloso((.80, .52, .20), (.62, .34, .10), 24, .004, .45)
    x, y = .970, .190
    co = fusa(spostata(cerchio(.440, 80), x, y), verso_su(curva([(x + .43, y + .10), (x + .44, y - .30), (x + .24, y - .72), (x - .12, y - .86), (x - .20, y - .70), (x + .02, y - .56), (x + .14, y - .30), (x + .10, y)], True, 8)), tondo=.03)
    sagomato([co], .080, fr, .010, .036)
    sagomato([cerchio(.235, 60)], .060, liscio((.95, .80, .38), .15, .9, .02), .044, .030, x, y)
    tornito([(0, 0), (.075, .010), (.088, .050), (.060, .090), (0, .100)], liscio((.30, .010, .02), .05, 1., 0), x, y, .100, "Z", 40)
    for k in range(22):
        t = 2 * math.pi * k / 22
        sagomato([ovale(.050, .036, 14)], .012, fr, .084, .006, x + .375 * math.cos(t), y + .375 * math.sin(t), math.degrees(t))
    ma = liscio((.10, .032, .012), .2, .8, .03)
    scritta("IL", CHANGO, -1.260, .440, .012, None, .190, ma, d=.030, smusso=.005)
    scritta("Pasticci", CHANGO, -.470, .100, .012, 1.90, .420, ma, d=.050, smusso=.008)
    z = pannello(rett(1.96, .300, .15), ma, .020, .010, x=-.470, y=-.360, smusso=.006)
    piatta("caffè · cornetti · pasticciotti", CHANGO, -.470, -.360, z, 1.70, .135, pittura("crema", .03))


@insegna("maglie_alda_group_supermelcati")
def f():
    """Supermercato: il cestino rosso di plastica, a rete, coi due manici."""
    strada((3.2, 1.55))
    ro = plastica("rosso", .22, .8, .05)
    fe = liscio((.05, .05, .055), .4, .5, .05)
    tubo([(-.98, .20, .030), (-.84, .62, .030), (.84, .62, .030), (.98, .20, .030)], .022, fe, morbido=False)
    tubo([(-.44, .625, .030), (.44, .625, .030)], .044, fe, morbido=False)
    a = [(-1.36, .24), (1.36, .24), (1.16, -.66), (-1.16, -.66)]
    sagomato([verso_su(raccorda(a + [a[0]], .05)[:-1])], .010, liscio((.16, .012, .012), .6, .1, 0), .010, .002)
    for k in range(19):
        t = -1 + k / 9
        sagomato([verso_su([(1.33 * t - .020, .22), (1.33 * t + .020, .22), (1.13 * t + .020, -.64), (1.13 * t - .020, -.64)])], .030, ro, .020, .006)
    for k in range(6):
        y = .10 - .140 * k
        w = 1.36 + (y - .24) * .222
        scatola(2 * w - .03, .036, .030, ro, 0, y, .0206, .006)
    sagomato([rett(2.94, .150, .05)], .090, ro, .010, .024, 0, .250)
    sagomato([rett(2.34, .070, .03)], .070, ro, .010, .018, 0, -.650)
    z = pannello(rett(2.14, .600, .04), pittura("bianco", .05), .010, .054, y=-.190, smusso=.002)
    piatta("ALBA GROUP", ARCHIVO, 0, -.065, z, 1.84, .230, pittura("rosso", .03))
    piatta("SUPERMERCATI", ARCHIVO, 0, -.290, z, 1.84, .170, pittura("blu", .03))
    piatta("spesa di tutti i giorni", ARCHIVO, 0, .250, .1002, 1.80, .115, pittura("bianco", .03))


@insegna("maglie_de_matdeis")
def f():
    """Abbigliamento: il taschino della giacca gessata, col fazzoletto a tre punte."""
    strada((3.2, 1.35))
    a = rett(2.92, 1.26, .02)
    z = pannello(a, stoffa(tinta("#2b3348"), .12, .08), .018, .010, smusso=.005)
    for k in range(25):
        ritaglia([spostata(rett(.005, 2, .001), -1.44 + .120 * k, 0)], a, pittura("grigio", .1), z, d=.0005, bordo=-.006)
    fz = stoffa("carminio", .15, .03)
    for x0, y1, x1, k in ((.50, .500, .36, 0), (.84, .560, .80, 1), (1.14, .480, 1.20, 2)):
        sagomato([verso_su([(x0 - .20, .02), (x0 + .20, .02), (x1 + .02, y1)])], .010, fz, z + .003 + .005 * k, .004)
        sagomato([riga([(x0 - .17, .05), (x1, y1 - .05), (x0 + .17, .05)], .009)], .0006, pittura("crema", .03), z + .0131 + .005 * k, .0001)
    b = [(.18, -.02), (1.38, .08), (1.38, -.18), (.18, -.28)]
    zb = pannello(verso_su(b), stoffa(tinta("#333d56"), .12, .05), .014, z + .020, smusso=.004)
    cuciti([(.20, -.265), (1.36, -.165), (1.36, .062), (.20, -.038), (.20, -.265)], pittura("crema", .03), zb, .035, .003)
    piatta("su misura", PLAYBALL, .780, -.100, zb, 1.00, .150, pittura("giallo", .03), gradi=4.8)
    piatta("De", PLAYFAIR, -1.090, .215, z + .001, .44, .280, pittura("crema", .03), peso=900)
    piatta("Matdeis", PLAYFAIR, -.640, -.080, z + .001, 1.34, .310, pittura("crema", .03), peso=900)
    piatta("moda donna · uomo", PLAYFAIR, -.640, -.410, z + .001, 1.34, .130, pittura("giallo", .03), peso=800)


@insegna("maglie_officime_cavour_bistrot")
def f():
    """Bistrot: il banco degli ingranaggi: tre ruote dentate che si mordono, e il nome sulla traversa."""
    strada((3.2, 1.6))
    def ruota(q, n, x, y, m_, z, g=0):
        p = []
        for k in range(n):
            t, w = 2 * math.pi * (k + g) / n, 2 * math.pi / n
            p += [(q * .88 * math.cos(t - .30 * w), q * .88 * math.sin(t - .30 * w)), (q * math.cos(t - .17 * w), q * math.sin(t - .17 * w)), (q * math.cos(t + .17 * w), q * math.sin(t + .17 * w)), (q * .88 * math.cos(t + .30 * w), q * .88 * math.sin(t + .30 * w))]
        fo = [spostata(cerchio(q * .17, 24), q * .50 * math.cos(2 * math.pi * k / 5), q * .50 * math.sin(2 * math.pi * k / 5))[::-1] for k in range(5)]
        sagomato([p] + fo, .050, m_, z, .010, x, y)
        sagomato([cerchio(q * .22, 30)], .070, m_, z, .010, x, y)
    ruota(.560, 18, -.880, .150, metallo("ferro", .35, .3, .5), .010)
    ruota(.440, 15, .0, .290, metallo("rame", .3, .25, .5), .012, .5)
    ruota(.560, 18, .890, .150, metallo("ottone", .3, .25, .5), .010, .3)
    z = pannello(rett(2.92, .560, .03), vero("blue_metal_plate", 1.2, tinge=(.10, .16, .17), forza=.5, luce=1.3), .030, .086, y=-.330, smusso=.006)
    for s in (-1, 1):
        for k in range(3):
            borchia(s * 1.39, -.53 + .200 * k, z, .022, metallo("ottone", .3, .2, .4))
    piatta("OFFICINE CAVOUR", BEBAS, 0, -.235, z, 2.44, .280, pittura("crema", .05), spazio=.02)
    piatta("bistrot · caffè · aperitivi", BEBAS, 0, -.490, z, 1.70, .140, pittura("arancio", .05), spazio=.03)


@insegna("maglie_dibino")
def f():
    """Enoteca: il bicchiere rovesciato, e la pozza di vino che prende la forma dell'insegna."""
    strada((3.2, 1.4))
    vi = liscio((.20, .008, .030), .03, 1., .01)
    a = fusa(verso_su(curva([(-.40, .10), (-.30, .46), (.30, .56), (1.0, .50), (1.42, .28), (1.44, -.12), (1.16, -.42), (.5, -.46), (-.1, -.52), (-.48, -.36), (-.55, -.05)], True, 10)), tondo=.02)
    z = pannello(a, vi, .018, .010, smusso=.010)
    for x, y, q in ((1.40, -.50, .050), (1.22, .61, .036), (-.62, -.52, .042)):
        sagomato([cerchio(q, 24)], .016, vi, .010, .008, x, y)
    ve = liscio((.62, .72, .74), .03, 1., 0)
    co = [(-.46, -.30), (-.46, .30), (-.66, .345), (-.90, .290), (-1.04, .120), (-1.08, .030), (-1.38, .024), (-1.38, .300), (-1.44, .300), (-1.44, -.300), (-1.38, -.300), (-1.38, -.024), (-1.08, -.030), (-1.04, -.120), (-.90, -.290), (-.66, -.345)]
    g = spostata(verso_su(raccorda(co + [co[0]], .02)[:-1]), 0, .02, 6)
    sagomato([g], .060, ve, .030, .018)
    ritaglia([spostata([(-.44, -.27), (-.44, .0), (-1.00, -.13), (-.86, -.265), (-.66, -.315)], 0, .02, 6)], g, vi, .0902, d=.002, bordo=-.010)
    sagomato([spostata(rett(.30, .030, .015), -.72, .18, 12)], .001, pittura("bianco", 0), .0925, .0003)
    piatta("Divino", PARISIENNE, .470, .090, z, 1.60, .470, pittura("crema", .02), grasso=.014)
    piatta("vini del Salento", JOSEFINO, .440, -.300, z, 1.24, .140, pittura("rosa", .02), peso=700)


@insegna("maglie_tabas")
def f():
    """Aperitivi: cinque stuzzichini in fila sul tagliere, con gli stecchini, e una lettera sotto ognuno."""
    strada((3.2, 1.5))
    le = vero("oak_veneer_01", 1., tinge=(.62, .40, .20), forza=.6, luce=1.4)
    z = pannello(rett(2.92, .760, .10), le, .060, .010, y=-.300, smusso=.016)
    pa = granuloso((.80, .56, .26), (.62, .38, .14), 20, .005, .5)
    for k, l in enumerate("TAPAS"):
        x = -1.120 + .560 * k
        sagomato([rett(.440, .090, .035)], .090, pa, .020, .020, x, .125)
        tubo([(x, .17, .066), (x, .700, .066)], .008, vero("coated_pine_02", .4, tinge=(.80, .62, .36), forza=.4), morbido=False)
        if k in (0, 3):
            sagomato([rett(.400, .050, .02)], .084, liscio((.60, .16, .10), .25, .7, .02), .024, .012, x, .195)
            tornito([(0, 0), (.060, .01), (.072, .05), (.050, .09), (0, .10)], liscio(col("oliva"), .1, .9, .02), x, .320, .020, "Z", 30)
        elif k in (1, 4):
            sagomato([lunetta(.400, .130)], .080, liscio((.90, .70, .24), .2, .7, .02), .024, .024, x, .235)
            sagomato([cerchio(.060, 24)], .070, liscio(col("rosso"), .08, 1., 0), .032, .028, x, .380)
        else:
            sagomato([rett(.390, .120, .03)], .080, liscio((.92, .88, .76), .25, .6, .02), .024, .018, x, .225)
            sagomato([goccia(x - .10, .320, .200, .080, 20)], .020, liscio(col("verde"), .2, .7, .02), .050, .008)
        sagomato([cerchio(.024, 16)], .040, liscio(col(("rosso", "giallo", "blu", "verde", "arancio")[k]), .15, .9, 0), .046, .014, x, .690)
        piatta(l, ALFA, x, -.180, z, None, .340, pittura("carminio", .04))
    piatta("caffè · aperitivi", ALFA, 0, -.520, z, 1.60, .150, pittura("cacao", .04))


@insegna("maglie_rosamma")
def f():
    """Lavanderia: gli asciugamani piegati uno sull'altro, puliti, con la riga e la costa tonda."""
    strada((3.2, 1.5))
    for k, (c, r_, w, x, h, y) in enumerate((("rosa", "carminio", 2.80, 0, .300, -.540), ("crema", "petrolio", 2.90, -.01, .560, -.085), ("celeste", "blu", 2.66, .03, .280, .365))):
        q = h / 2 - .004
        for j in range(3):
            sagomato([spostata(rett(w - .03 * j, h / 3 - .006, h / 6 - .004), 0, h / 3 * (j - 1))], .050, stoffa(c, .06, .05), .010, .020, x, y)
        z = pannello(rett(w, h, q * .55), stoffa(c, .06, .05), .060, .020, x=x + .04, y=y, smusso=.028)
        for s in (-1, 1):
            for d_ in ((.0, .05) if k != 1 else (0,)):
                scatola(.026, h - .060, .0016, pittura(r_, .03), x + s * (w / 2 - .190 - d_), y, z - .0004, .0004)
    zr = .080
    piatta("Rosamma", LECKERLI, .03, -.070, zr, 2.00, .400, pittura("carminio", .03))
    piatta("lavanderia", LECKERLI, .05, .365, zr, 1.20, .190, pittura("blu", .03))
    piatta("stireria", LECKERLI, .03, -.540, zr, 1.00, .190, pittura("bordeaux", .03))


@insegna("maglie_luigu_xiv")
def f():
    """Tabacchi: la cornice dorata da reggia, a volute e foglie, col sole del re in cima."""
    strada((3.2, 1.6))
    oro = metallo("oro", .25, .25, .5)
    sagomato([rett(2.66, 1.02, .05), rett(2.24, .640, .03)[::-1]], .050, oro, .010, .018, 0, -.110)
    for s in (-1, 1):
        for sy in (-1, 1):
            cx, cy = s * 1.230, -.110 + sy * .420
            for g in (0, 45, 90, 135, 180, 225, 270, 315):
                sagomato([goccia(cx, cy, .215, .100, g)], .030, oro, .050 + .0004 * (g / 45), .014)
            borchia(cx, cy, .082, .050, oro)
    for s in (-1, 1):
        for k in range(8):
            x = s * (.170 + .115 * k)
            sagomato([goccia(x, -.620, .150, .080, 0 if s > 0 else 180)], .024, oro, .056 + .0006 * k, .012)
            if k > 1:
                sagomato([goccia(x, .400, .150, .080, 0 if s > 0 else 180)], .024, oro, .056 + .0006 * k, .012)
        for k in range(4):
            sagomato([goccia(s * 1.230, -.110 + .0 + (-.17 + .110 * k), .150, .080, 90)], .024, oro, .056 + .0006 * k, .012)
    for k in range(20):
        t = 2 * math.pi * k / 20
        l = .300 if k % 2 == 0 else .220
        sagomato([verso_su([(.10 * math.cos(t - .15), .10 * math.sin(t - .15)), (l * math.cos(t), l * math.sin(t)), (.10 * math.cos(t + .15), .10 * math.sin(t + .15))])], .020, oro, .062 + .0006 * (k % 2), .005, 0, .440)
    tornito([(0, 0), (.150, 0), (.145, .020), (.10, .040), (0, .050)], oro, 0, .440, .078, "Z", 50)
    z = pannello(rett(2.26, .660, .03), stoffa("blu", .2, .05), .006, .020, y=-.110, smusso=.001)
    for x in (-.96, .96):
        for y in (.06, -.28):
            figura_("fleur-de-lys", x, y, z, .120, pittura("oro", .03))
    piatta("Luigi XIV", GOTICO, 0, -.050, z, 1.60, .330, pittura("crema", .03))
    piatta("sali e tabacchi", CINZEL, 0, -.325, z, 1.30, .125, pittura("giallo", .03), peso=900)


@insegna("maglie_pasticceria_policalita")
def f():
    """Pasticceria: l'éclair: la pasta soffiata, la glassa al cioccolato che cola e la crema in mezzo."""
    strada((3.2, 1.25))
    pa = granuloso((.78, .46, .16), (.56, .27, .07), 12, .006, .45)
    sagomato([rett(2.88, .340, .17)], .090, pa, .010, .040, 0, -.300)
    cr = liscio((.95, .82, .46), .2, .8, .02)
    for k in range(17):
        tornito([(0, 0), (.090, .01), (.105, .05), (.070, .09), (0, .11)], cr, -1.240 + .155 * k, -.165, .020, "Z", 24)
    sagomato([rett(2.92, .620, .31)], .080, pa, .016, .040, 0, .180)
    r = random.Random(11)
    p = [(-1.30, .18), (-1.14, .40), (-.6, .44), (.6, .44), (1.14, .40), (1.30, .18)]
    gi = [(1.26, -.01)]
    x = 1.12
    while x > -1.15:
        gi += [(x, -.045 - r.uniform(0, .055)), (x - .075, -.02)]
        x -= .165
    z = pannello(verso_su(curva(p + gi + [(-1.26, .0)], True, 6)), liscio((.085, .030, .012), .05, 1., .01), .024, .086, smusso=.014)
    piatta("Policalita", LOBSTER, 0, .245, z, 1.80, .280, pittura("crema", .03))
    piatta("PASTICCERIA", JOSEFINO, 0, .025, z, 1.30, .095, pittura("giallo", .03), peso=700, spazio=.06)
    zb = pannello(rett(2.00, .180, .09), liscio(col("crema"), .3, .6, .03), .012, .100, y=-.350, smusso=.003)
    piatta("pasticciotti · dolci salentini", LOBSTER, 0, -.350, zb, 1.76, .130, pittura("carminio", .03))


@insegna("maglie_paiamo")
def f():
    """Macelleria: lo scontrino lungo lungo, che esce arricciato: paiamo, e poi mangiamo."""
    strada((3.2, 1.5))
    b = [(-1.20, -.60)] + [(-1.20 + .0 + (.030 if k % 2 else 0), -.60 + .10 * k) for k in range(1, 12)] + [(1.06, .50), (1.06, -.60)]
    z = pannello(verso_su(b), pittura("bianco", .05), .005, .014, smusso=.001)
    tornito([(0, -.550), (.170, -.550), (.170, .550), (0, .550)], pittura("bianco", .04), 1.140, -.050, .120, "Y", 50)
    ne = pittura("nero", .05)
    piatta("PAIAMO", OVERPASS, -.120, .270, z, 1.90, .370, pittura("carminio", .04), peso=900, spazio=.03)
    for k, (t, c) in enumerate((("carne", "9,00"), ("fornello", "gratis"), ("il conto", "a te"))):
        y = -.085 - .150 * k
        piatta(t, PIXEL, -.820 + .0, y, z, .62 if k else .50, .105, ne)
        piatta(c, PIXEL, .700, y, z, .42, .100, ne)
        for j in range(11):
            sagomato([cerchio(.008, 8)], .0005, ne, z, .0001, -.42 + .080 * j, y - .030)
    for k in range(2):
        scatola(1.96, .007, .0005, ne, -.120, .040 - .535 * k, z, 0)


@insegna("maglie_coiffeor")
def f():
    """Parrucchiere: la bombola della lacca, coricata, che spruzza la sua nuvoletta."""
    strada((3.2, 1.25))
    oro, ro = metallo("oro", .18, .1, .15), liscio(tinta("#d84f6a"), .08, 1., .03)
    sagomato([rett(2.10, .760, .05)], .120, ro, .010, .050, -.380, .030)
    sagomato([rett(.090, .800, .02)], .124, metallo("alluminio", .15, .1, .2), .010, .024, -1.410, .030)
    sagomato([verso_su(raccorda([(.66, -.35), (.86, -.18), (.86, .24), (.66, .41), (.66, -.35)], .03)[:-1])], .110, metallo("alluminio", .15, .1, .2), .012, .040)
    sagomato([rett(.160, .260, .04)], .100, liscio(col("crema"), .2, .8, .03), .020, .030, .920, .030)
    r = random.Random(3)
    nu = liscio((.90, .90, .92), .6, .2, 0)
    for k in range(70):
        u = r.random()
        q = .014 + .050 * u * r.uniform(.5, 1)
        x, y = 1.02 + .40 * u, .060 + (.04 + .44 * u) * r.uniform(-1, 1)
        tornito([(0, 0), (q * .8, q * .3), (q, q * .9), (q * .7, q * 1.5), (0, q * 1.8)], nu, min(x, 1.47 - q), y, .020, "Z", 14)
    z = .1302
    for y in (.345, -.285):
        scatola(2.00, .018, .003, oro, -.380, y, z - .002, .0006)
    piatta("Coiffeur", MOLLE, -.380, .100, z, 1.74, .360, pittura("crema", .02))
    piatta("taglio · piega", JOSEFINO, -.380, -.175, z, 1.20, .135, pittura("crema", .02), peso=700)


@insegna("maglie_eliodecnica_de_santis")
def f():
    """Cartoleria: la tavola del progetto, blu con le righe bianche, mezza arrotolata, e il nome quotato."""
    strada((3.2, 1.4))
    bl = pittura(tinta("#1d4f8c"), .06)
    a = rett(2.60, 1.20, .004)
    z = pannello(spostata(a, -.14, 0), bl, .006, .012, smusso=.001)
    bi, fi = pittura("bianco", .05), pittura((.25, .45, .68), .03)
    for k in range(25):
        scatola(.003, 1.18, .0004, fi, -1.40 + .105 * k, 0, z, 0)
    for k in range(11):
        scatola(2.56, .003, .0004, fi, -.14, -.53 + .106 * k, z + .00005, 0)
    tornito([(0, -.600), (.120, -.600), (.120, .600), (0, .600)], bl, 1.220, 0, .090, "Y", 50)
    tornito([(0, 0), (.110, 0), (.110, .004), (0, .004)], pittura("bianco", .05), 1.220, .602, .090, "Y", 40)
    for l in ([(-1.34, .44), (1.02, .44)], [(-1.34, .38), (-1.34, .50)], [(1.02, .38), (1.02, .50)], [(-1.34, -.50), (1.02, -.50)]):
        sagomato([riga(l, .007)], .0006, bi, z + .0006, .0001)
    for s, x in ((1, -1.34), (-1, 1.02)):
        sagomato([verso_su([(x, .44), (x + s * .07, .462), (x + s * .07, .418)])], .0006, bi, z + .0007, .0001)
    piatta("ELIOTECNICA", AUDIO, -.160, .200, z + .0008, 2.20, .250, bi)
    piatta("DE SANCTIS", AUDIO, -.160, -.090, z + .0008, 2.00, .230, bi)
    piatta("cartoleria · scuola", AUDIO, -.160, -.360, z + .0008, 1.50, .140, pittura("giallo", .03))
    zq = pannello(rett(.400, .130, .003), bl, .0008, z + .0008, x=-.160, y=.450, smusso=.0001)
    piatta("2,36 m", AUDIO, -.160, .450, zq, .32, .085, bi)


@insegna("maglie_grand_goulmet")
def f():
    """Rosticceria: il cappellone del cuoco, a sbuffi, largo quanto la porta, col nome sulla fascia."""
    strada((3.2, 1.55))
    bi = liscio((.90, .89, .86), .7, .2, .04)
    for k, (x, y, a, b) in enumerate(((-1.06, .22, .40, .34), (1.06, .22, .40, .34), (-.62, .36, .44, .36), (.62, .36, .44, .36), (-.10, .40, .48, .34), (.20, .34, .44, .32))):
        sagomato([ovale(a, b, 60)], .060 + .004 * k, bi, .010, .044, x, y)
    for k in range(11):
        x = -1.10 + .220 * k
        tubo([(x * 1.05, .22 + .05 * (k % 2), .072), (x * .98, .06, .084), (x * .95, -.10, .080)], .010, liscio((.78, .77, .74), .7, .1, 0))
    z = pannello(rett(2.52, .660, .05), bi, .100, .012, y=-.390, smusso=.020)
    for y in (-.095, -.690):
        scatola(2.48, .018, .002, pittura("carminio", .03), 0, y, z - .0004, .0004)
    piatta("Grand Gourmet", LOBSTER, 0, -.300, z, 2.16, .290, pittura("carminio", .03))
    piatta("pizze · rustici · panzerotti", LOBSTER, 0, -.560, z, 1.80, .145, pittura("bosco", .03))


@insegna("maglie_fericita")
def f():
    """Bar: la coccinella che apre le ali, coi sette puntini contati."""
    strada((3.2, 1.35))
    ro, ne = liscio(col("rosso"), .07, 1., .03), liscio((.022, .020, .022), .1, .9, .02)
    sagomato([ovale(.330, .400, 60)], .060, ne, .010, .030, 1.110, 0)
    for s in (-1, 1):
        tubo([(1.28, s * .20, .050), (1.38, s * .36, .060), (1.45, s * .40, .060)], .014, ne)
        for x in (-.72, -.10, .52):
            tubo([(x, s * .48, .030), (x - .05, s * .590, .040), (x - .16, s * .615, .020)], .018, ne)
        sagomato([ovale(.070, .100, 30, .9)], .004, pittura("crema", .02), .0705, .001, 1.190, s * .190)
    a = ovale(1.24, .530, 110, .85)
    z = pannello(a, ro, .090, .016, x=-.200, smusso=.046)
    for x, y, q in ((-1.14, .18, .090), (-.66, .36, .080), (-.08, .39, .075), (.56, .32, .085), (-1.10, -.22, .085), (-.52, -.40, .070), (.66, -.30, .085)):
        ritaglia([spostata(cerchio(q, 30), x, y)], spostata(a, -.200, 0), ne, z - .0004, d=.003, bordo=-.036)
    piatta("Felicità", LECKERLI, -.220, .070, z + .003, 1.62, .400, pittura("crema", .02))
    piatta("caffè · pasticciotti", LECKERLI, -.160, -.235, z + .003, 1.24, .150, pittura("crema", .02))


@insegna("maglie_somi_vetelinaria")
def f():
    """Veterinario: lo stetoscopio che gira attorno al nome, e ascolta una zampa."""
    strada((3.2, 1.5))
    go, ac = liscio(col("petrolio"), .25, .7, .04), metallo("alluminio", .15, .1, .2)
    z = pannello(rett(2.20, .860, .14), liscio(col("crema"), .3, .5, .05), .020, .010, x=-.160, y=-.010, smusso=.006)
    tubo([(-1.20, .640, .060), (-1.42, .46, .050), (-1.44, 0, .046), (-1.38, -.46, .046), (-1.0, -.62, .046), (0, -.62, .046), (.90, -.62, .046), (1.24, -.50, .046), (1.24, -.28, .050)], .036, go)
    tubo([(-1.20, .640, .060), (-.40, .625, .060), (-.18, .655, .060)], .020, ac)
    tubo([(-1.20, .640, .060), (-.60, .540, .064), (-.18, .520, .070)], .020, ac)
    for y in (.655, .520):
        sagomato([ovale(.055, .040, 20)], .050, liscio((.04, .04, .045), .3, .6, .02), .040, .020, -.140, y)
    sagomato([cerchio(.270, 70)], .050, ac, .020, .018, 1.190, .020)
    sagomato([cerchio(.215, 60)], .004, liscio(col("bianco"), .2, .8, .03), .0702, .001, 1.190, .020)
    figura_("paw", 1.190, .020, .0745, .260, pittura("arancio", .03))
    piatta("SOMA", FREDOKA, -.200, .170, z, 1.50, .340, pittura("petrolio", .03), peso=700, spazio=.03)
    piatta("veterinaria", FREDOKA, -.200, -.120, z, 1.44, .190, pittura("arancio", .03), peso=700)
    piatta("tutto per gli animali", FREDOKA, -.200, -.330, z, 1.36, .115, pittura("petrolio", .03), peso=600)


@insegna("maglie_bar_caffetteria_bis")
def f():
    """Bar: la bacheca di feltro a righe con le lettere bianche infilate, e una B di scorta rimasta storta."""
    strada((3.2, 1.1))
    fe = stoffa(tinta("#23262b"), .15, .05)
    a = rett(2.90, .980, .02)
    z = pannello(a, fe, .016, .010, smusso=.003)
    for k in range(23):
        scatola(2.84, .010, .0006, liscio((.006, .006, .008), .9, 0, 0), 0, -.462 + .042 * k, z, 0)
    for s in (-1, 1):
        scatola(2.94, .055, .050, vero("oak_veneer_01", .8, forza=.5), 0, s * .495, .010, .006)
        scatola(.055, 1.040, .050, vero("oak_veneer_01", .8, forza=.5), s * 1.450, 0, .0102, .006)
    bi = plastica("bianco", .3, .6, .03)
    for t, y, w, h, m_ in (("BAR", .290, .74, .240, plastica("giallo", .3, .6, .03)), ("CAFFETTERIA", -.005, 2.44, .250, bi)):
        scritta(t, MONT, (-.84 if t == "BAR" else 0), y, z + .001, w, h, m_, d=.010, smusso=.002, peso=800, spazio=.05)
    scritta("BIS", MONT, .860, .290, z + .001, .70, .240, plastica("rosso", .3, .6, .03), d=.010, smusso=.002, peso=800, spazio=.05)
    scritta("caffè · cornetti · pasticciotti", MONT, 0, -.295, z + .001, 2.20, .125, bi, d=.006, smusso=.001, peso=700)


@insegna("maglie_luru_s")
def f():
    """Birreria: il pretzel lungo, col sale grosso, e il nome che ci passa in mezzo."""
    strada((3.2, 1.6))
    pr = granuloso((.46, .19, .055), (.34, .12, .03), 14, .004, .18)
    p = [(.0, -.60), (-.62, -.60), (-1.24, -.44), (-1.36, .06), (-1.10, .50), (-.58, .58), (-.10, .28), (.30, -.30), (.62, -.66)]
    for s in (1, -1):
        tubo([(s * x, y, .060 + (.050 if s < 0 and 5 <= k <= 7 else 0)) for k, (x, y) in enumerate(p)], .088, pr)
    r = random.Random(4)
    sa = liscio((.94, .94, .92), .2, .8, 0)
    q = curva(p, False, 10)
    for k in range(54):
        x, y = r.choice(q[:-4])
        s = r.choice((-1, 1))
        if abs(y) < .36 and abs(x) < 1.1:
            continue
        scatola(.026, .022, .022, sa, s * x + r.uniform(-.05, .05), y + r.uniform(-.05, .05), .138, .004, gradi=r.uniform(0, 90))
    z = pannello(nastro(2.94, .440, .12), pittura("blu", .06, lucido=.4), .016, .215, y=-.040, smusso=.004)
    piatta("Luru's", CHANGO, 0, -.030, z, 1.50, .310, pittura("crema", .03))
    zb = pannello(rett(1.20, .190, .03), pittura("giallo", .06), .012, .216, y=-.400, smusso=.003)
    piatta("birre · panini", CHANGO, 0, -.400, zb, 1.04, .125, pittura("blu", .03))


@insegna("maglie_sotto_sotdo_intimo_toma")
def f():
    """Intimo: i mutandoni a cuoricini del nonno, stesi larghi, con l'elastico e la scritta sull'elastico."""
    strada((3.2, 1.5))
    st = stoffa("bianco", .2, .05)
    a = verso_su(raccorda([(-1.18, .36), (1.18, .36), (1.46, -.56), (.30, -.66), (0, -.34), (-.30, -.66), (-1.46, -.56), (-1.18, .36)], .05)[:-1])
    z = pannello(a, st, .020, .012, smusso=.008)
    r = random.Random(8)
    cuo = lambda x, y, q, g: spostata(verso_su([(q * .9 * math.sin(t) ** 3, q * (.80 * math.cos(t) - .33 * math.cos(2 * t) - .12 * math.cos(3 * t))) for t in [2 * math.pi * k / 24 for k in range(24)]]), x, y, g)
    for j in range(5):
        for i in range(11):
            x, y = -1.35 + .270 * i + (.135 if j % 2 else 0), .22 - .190 * j
            if abs(x) < 1.06 and -.30 < y < .30:
                continue
            ritaglia([cuo(x, y, .048, r.uniform(-20, 20))], a, pittura("rosso", .03), z, d=.0006, bordo=-.014)
    for s in (-1, 1):
        cuciti([(s * 1.395, -.500), (s * .32, -.595)], pittura("rosso", .03), z, .040, .0035)
    sagomato([rett(2.44, .260, .03)], .034, stoffa("rosso", .1, .05), .012, .010, 0, .480)
    for k in range(40):
        scatola(.010, .240, .004, stoffa("carminio", .1, .05), -1.17 + .060 * k, .480, .0445, .001)
    zt = pannello(rett(1.90, .190, .02), stoffa("bianco", .1, .03), .004, .050, y=.480, smusso=.0008)
    piatta("INTIMO TONA", ARCHIVO, 0, .480, zt, 1.50, .135, pittura("nero", .03))
    piatta("Sotto Sotto", LOBSTER, 0, .090, z + .001, 1.96, .330, pittura("carminio", .03))
    piatta("moda donna · uomo", LOBSTER, 0, -.185, z + .001, 1.40, .135, pittura("blu", .03))


@insegna("maglie_kemzia")
def f():
    """Bar: la lanterna di lamiera traforata, accesa dentro: la luce esce dai buchi a stella."""
    strada((3.2, 1.45), sole=.7, cielo=.5, alone=.25)
    a = ovale(1.44, .660, 110, .8)
    luc = acceso((1., .62, .22), 2.2)
    o = sagomato([largo_(a, -.03)], .004, luc, .012, .0005)
    LUCI.append(o)
    bu = []
    def st(x, y, q, n=8, k0=.50):
        return [(x + q * (1 if k % 2 == 0 else k0) * math.cos(math.pi * k / n), y + q * (1 if k % 2 == 0 else k0) * math.sin(math.pi * k / n)) for k in range(2 * n)]
    for k in range(34):
        t = 2 * math.pi * k / 34
        s_ = lambda v: math.copysign(abs(v) ** .8, v)
        x, y = 1.33 * s_(math.cos(t)), .565 * s_(math.sin(t))
        bu.append(spostata(cerchio(.028, 12), x, y))
    for k in range(20):
        t = 2 * math.pi * (k + .5) / 20
        s_ = lambda v: math.copysign(abs(v) ** .8, v)
        bu.append(st(1.17 * s_(math.cos(t)), .425 * s_(math.sin(t)), .068))
    sagomato([a] + [verso_su(b)[::-1] for b in bu], .016, metallo("rame", .3, .35, .5), .030, .004)
    z = pannello(ovale(.970, .330, 90, .75), metallo("rame", .35, .2, .4), .010, .0465, smusso=.004)
    z = pannello(ovale(.930, .295, 90, .75), liscio((.030, .040, .060), .2, .8, .03), .004, z - .001, smusso=.001)
    piatta("Kemzia", BERK, 0, .055, z, 1.40, .310, pittura("giallo", .02))
    piatta("caffè · aperitivi", BERK, 0, -.170, z, 1.04, .130, pittura("crema", .02))


@insegna("maglie_le_cafe_bis")
def f():
    """Bar: due chicchi di caffè tostati, grossi come sedie: il primo è il cafè, il secondo è il bis."""
    strada((3.2, 1.45))
    for x, a, b, c, zz in ((-.500, .960, .560, (.125, .046, .016), .010), (.920, .550, .470, (.20, .080, .028), .030)):
        y = .110
        z = pannello(ovale(a, b, 100, .9), liscio(c, .12, .9, .08), .090, zz, x=x, y=y, smusso=.060)
        for s in (-1, 1):
            p = [(x + t * a * .93, y + s * .0 + (.250 if s > 0 else -.235) * b / .56 + .030 * math.sin(t * 4)) for t in [-.80 + .08 * k for k in range(21)]]
            if s < 0:
                sagomato([riga(p, .050)], .001, liscio((.030, .010, .004), .8, 0, 0), z, .0002)
    piatta("Le Cafè", PACIFICO, -.500, .150, .1006, 1.50, .440, pittura("crema", .03))
    piatta("Bis", PACIFICO, .920, .160, .1206, .74, .380, pittura("giallo", .03))
    sul_muro("caffè · cornetti · pasticciotti", PACIFICO, 0, -.580, 2.20, .170, pittura("cacao", .05))


@insegna("maglie_tlendy")
def f():
    """Abbigliamento: il grafico della moda: le colonne salgono, e sopra ogni colonna c'è una lettera."""
    strada((3.2, 1.6))
    cc = ("petrolio", "verde", "giallo", "arancio", "rosso", "fucsia")
    for k, l in enumerate("TRENDY"):
        x, h = -1.175 + .470 * k, .130 + .105 * k
        m_ = liscio(col(cc[k]), .15, .9, .03)
        sagomato([rett(.400, h, .015)], .050, m_, .010, .008, x, -.480 + h / 2)
        scritta(l, BOWLBY, x, -.480 + h + .175, .012, None, .290, m_, d=.045, smusso=.006)
    ne = liscio((.05, .04, .06), .3, .6, .03)
    tubo([(-1.38, .17, .030), (-.70, .33, .030), (-.45, .28, .030), (.42, .54, .030), (.62, .50, .030), (1.00, .655, .030)], .016, ne, morbido=False)
    sagomato([verso_su([(.96, .735), (1.18, .735), (1.05, .580)])], .032, ne, .014, .004)
    z = pannello(rett(2.90, .200, .02), ne, .030, .010, y=-.600, smusso=.005)
    piatta("moda donna · uomo", BOWLBY, 0, -.600, z, 1.90, .135, pittura("crema", .03))


costruisci_tutte()
