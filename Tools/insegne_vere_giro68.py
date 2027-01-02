"""Le insegne di Copertino rifatte, prima parte (sessantottesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("copertino_maniero")
def f():
    """Bar: la mazza ferrata appesa nel salone del castello: il manico porta il nome, la palla sta buona alla catena."""
    strada((3.2, 1.45))
    le, fe = vero("dark_wood", .8, forza=.4, luce=1.3), metallo("ferro", .28, .3, .3)
    z = pannello(rett(2.24, .420, .07), le, .100, .012, x=-.340, y=.280, smusso=.036)
    for x in (-1.380, .720):
        sagomato([rett(.110, .470, .02)], .114, fe, .010, .014, x, .280)
        for y in (.13, .43):
            bullone(x, y, .122, .020, fe)
    sagomato([cerchio(.070, 30), cerchio(.042, 30)[::-1]], .024, fe, .050, .008, .840, .280)
    catena((.890, .280, .070), (1.200, .060, .070), fe, .075, .011)
    x, y, q = 1.140, -.300, .240
    tornito([(0, 0), (q * .7, .02), (q, .10), (q * .92, .19), (q * .6, .27), (0, .31)], fe, x, y, .010, "Z", 50)
    for k in range(10):
        t = 2 * math.pi * k / 10
        sagomato([verso_su([(.18, -.040), (.345, 0), (.18, .040)])], .030, fe, .080, .008, x, y, math.degrees(t))
    for a, b in ((-.09, .07), (.09, .06), (0, -.09), (-.10, -.06), (.11, -.05)):
        tornito([(.036, 0), (.018, .05), (0, .09)], fe, x + a, y + b, .270, "Z", 14)
    piatta("Maniero", GOTICO, -.330, .285, z, 1.70, .330, pittura("crema", .04), grasso=.006)
    sul_muro("caffè · cornetti", GOTICO, -.420, -.190, 1.70, .200, pittura("bordeaux", .05))
    sul_muro("pasticciotti", GOTICO, -.420, -.470, 1.20, .190, pittura("bordeaux", .05))


@insegna("copertino_hart_mod")
def f():
    """Abbigliamento: le corna del cervo, larghe tre metri, e il nome in mezzo al posto della testa."""
    strada((3.2, 1.55))
    co = granuloso((.62, .46, .28), (.44, .30, .17), 22, .008, .6)
    for s in (-1, 1):
        g = [(.16, -.20), (.44, -.24), (.82, -.14), (1.14, .10), (1.34, .44), (1.38, .68)]
        tubo([(s * x, y, .060) for x, y in g], .046, co)
        for a, b, c, r in (((.46, -.23), (.44, .10), (.36, .38), .032), ((.80, -.15), (.76, .22), (.66, .56), .032), ((1.06, .03), (1.04, .34), (.96, .66), .030), ((1.24, .24), (1.38, .30), (1.46, .42), .024)):
            tubo([(s * a[0], a[1], .060), (s * b[0], b[1], .066), (s * c[0], c[1], .060)], r, co)
            tornito([(0, 0), (r, 0), (r * .5, .05), (0, .08)], co, s * c[0], c[1] - .01, .060, "Y", 14)
    z = pannello(scudo(1.060, .860), vero("dark_wood", .6, forza=.4, luce=1.4), .060, .100, y=-.260, smusso=.016)
    piatta("HART", ABRIL, 0, -.060, z, .86, .290, pittura("crema", .03))
    piatta("MOD", ABRIL, 0, -.370, z, .62, .240, pittura("giallo", .03))
    sul_muro("moda", ABRIL, -1.000, -.520, .62, .180, pittura("bordeaux", .05))
    sul_muro("accessori", ABRIL, 1.000, -.520, .86, .180, pittura("bordeaux", .05))


@insegna("copertino_volersi_benino")
def f():
    """Estetica: la borsa dell'acqua calda, di gomma rosa a righine, col tappo avvitato."""
    strada((3.2, 1.4))
    go = plastica("rosa", .35, .5, .05)
    a = verso_su(raccorda([(-1.44, .40), (-1.44, -.40), (-1.30, -.62), (.70, -.62), (.98, -.44), (1.08, -.20), (1.08, .20), (.98, .44), (.70, .62), (-1.30, .62), (-1.44, .40)], .12)[:-1])
    z = pannello(a, go, .110, .012, smusso=.050)
    sagomato([rett(.220, .360, .03)], .100, go, .014, .030, 1.130, 0)
    sagomato([rett(.110, .520, .04)], .110, go, .012, .024, 1.230, 0)
    tornito([(0, 0), (.110, 0), (.110, .10), (.090, .12), (0, .12)], liscio(col("carminio"), .2, .8, .04), 1.280, 0, .070, "X", 30)
    ri = [spostata(rett(.018, 1.02, .008), -1.24 + .070 * k, 0) for k in range(31) if abs(-1.24 + .07 * k + .180) > .92]
    for q in ri:
        sagomato([q], .010, go, z - .003, .004)
    b = spostata(ovale(.900, .440, 90, .7), -.180, 0)
    sagomato([b, largo_(b, -.022)[::-1]], .010, go, z - .003, .004)
    piatta("Volersi", PACIFICO, -.180, .170, z, 1.10, .290, pittura("carminio", .03))
    piatta("Benino", PACIFICO, -.180, -.090, z, 1.10, .270, pittura("carminio", .03))
    piatta("bellezza · benessere", JOSEFINO, -.180, -.305, z, 1.12, .110, pittura("bordeaux", .03), peso=700)


@insegna("copertino_sr_silver")
def f():
    """Gioielleria: l'orologio da taschino d'argento, e la catena che scende a sottolineare il nome."""
    strada((3.2, 1.55))
    ar = metallo("alluminio", .12, .15, .2)
    x, y = -.900, -.060
    sagomato([cerchio(.560, 100)], .070, ar, .010, .026, x, y)
    sagomato([cerchio(.480, 90)], .004, liscio(col("panna"), .15, .9, .03), .080, .001, x, y)
    sagomato([cerchio(.500, 90), cerchio(.476, 90)[::-1]], .012, ar, .078, .004, x, y)
    sagomato([rett(.090, .110, .02)], .060, ar, .014, .014, x, y + .600)
    sagomato([cerchio(.100, 40), cerchio(.070, 40)[::-1]], .024, ar, .030, .008, x, y + .690)
    ne = pittura("notte", .03)
    for k, r in enumerate(("XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI")):
        t = math.radians(90 - 30 * k)
        piatta(r, CINZEL, x + .385 * math.cos(t), y + .385 * math.sin(t), .0842, .120, .084, ne, peso=800)
    sagomato([verso_su([(-.020, -.05), (.020, -.05), (0, .250)])], .005, ne, .086, .001, x, y, 58)
    sagomato([verso_su([(-.016, -.06), (.016, -.06), (0, .360)])], .005, ne, .092, .001, x, y, -62)
    borchia(x, y, .096, .026, ar)
    p = [(-.80, .63), (-.44, .50), (-.28, .12), (.10, -.24), (.75, -.25), (1.25, -.12), (1.40, .10)]
    c = curva(p, False, 4)
    for a, b in zip(c, c[1:]):
        catena((a[0], a[1], .040), (b[0], b[1], .040), ar, .052, .008)
    sagomato([rett(.050, .240, .016)], .030, ar, .026, .008, 1.410, .160)
    scritta("Sr Silver", PLAYBALL, .600, .190, .012, 1.42, .430, liscio(col("petrolio"), .25, .6, .05), d=.034, grasso=.010, smusso=.005)
    sul_muro("gioielli · orologi", JOSEFINO, .560, -.500, 1.66, .160, pittura("bordeaux", .05), peso=700)


@insegna("copertino_disfo_store")
def f():
    """Arredamento: la sedia smontata nel telaietto del modellino, pezzo per pezzo: disfarla è facile."""
    strada((3.2, 1.5))
    pl = plastica("arancio", .3, .5, .05)
    a = rett(2.90, 1.36, .05)
    sagomato([a, largo_(a, -.055)[::-1]], .050, pl, .014, .014)
    scatola(.046, 1.28, .040, pl, -.560, 0, .016, .010)
    scatola(.90, .042, .036, pl, -1.000, -.090, .016, .010)
    for k, (x, y, w, h) in enumerate(((-1.180, .270, .300, .480), (-.800, .360, .300, .300))):
        sagomato([rett(w, h, .03)], .040, pl, .018, .010, x, y)
        sagomato([rett(.030, .110, .004)], .030, pl, .018, .006, x, y + h / 2 + .040)
    for k in range(3):
        sagomato([rett(.160, .030, .006)], .006, liscio((.30, .07, .01), .6, .2, 0), .0575, .001, -1.180, .130 + .140 * k)
    for k in range(4):
        x = -1.300 + .190 * k
        sagomato([rett(.050, .360, .012)], .040, pl, .018, .010, x, -.380)
        sagomato([rett(.022, .080, .004)], .026, pl, .018, .004, x, -.140)
        sagomato([rett(.022, .100, .004)], .026, pl, .018, .004, x, -.600)
        piatta(str(k + 1), OVERPASS, x + .070, -.300, .0104, .05, .070, pittura("bordeaux", .03))
    z = pannello(rett(1.90, 1.10, .03), pittura("crema", .06), .020, .030, x=.440, smusso=.004)
    for s in (-1, 1):
        scatola(.050, .120, .034, pl, .440, s * .600, .016, .008)
    piatta("DISFO", RIGHTEOUS, .440, .250, z, 1.60, .390, pittura("arancio", .03))
    piatta("STORE", RIGHTEOUS, .440, -.110, z, 1.24, .230, pittura("petrolio", .03), spazio=.06)
    piatta("mobili · arredo", RIGHTEOUS, .440, -.380, z, 1.30, .140, pittura("bordeaux", .03))


@insegna("copertino_martinella")
def f():
    """Ottica: la campanella d'ottone della scuola, coricata, col manico di legno e il batacchio fuori."""
    strada((3.2, 1.45))
    ot, le = metallo("ottone", .16, .2, .3), vero("lacquered_cherry_wood", .6, forza=.5, luce=1.1)
    a = verso_su(curva([(-.50, .17), (-.30, .32), (.3, .42), (.9, .48), (1.20, .565), (1.27, .575), (1.27, -.575), (1.20, -.565), (.9, -.48), (.3, -.42), (-.30, -.32), (-.50, -.17)], True, 8))
    z = pannello(a, ot, .120, .012, smusso=.060)
    sagomato([rett(.060, 1.250, .03)], .136, ot, .010, .024, 1.270, 0)
    tubo([(1.28, 0, .070), (1.38, 0, .070)], .022, metallo("ferro"), morbido=False)
    borchia(1.420, 0, .030, .068, metallo("ferro", .3, .2, .2))
    b = verso_su(curva([(-.48, .070), (-.62, .105), (-.84, .080), (-1.04, .062), (-1.24, .110), (-1.40, .125), (-1.46, 0), (-1.40, -.125), (-1.24, -.110), (-1.04, -.062), (-.84, -.080), (-.62, -.105), (-.48, -.070)], True, 7))
    sagomato([b], .120, le, .012, .044)
    sagomato([rett(.070, .300, .02)], .130, ot, .010, .020, -.510, 0)
    for x, h in ((-.20, .700), (1.07, 1.02)):
        sagomato([rett(.018, h, .004)], .008, ot, z - .004, .003, x, 0)
    piatta("Martinella", OLEO, .430, .080, z, 1.20, .360, pittura((.10, .008, .010), .02), grasso=.006)
    piatta("occhiali · lenti", OLEO, .420, -.220, z, .94, .140, pittura("notte", .03))


@insegna("copertino_foto_mossa")
def f():
    """Fotografo: il nome venuto mosso, dentro il mirino della macchina, con la spia rossa accesa."""
    strada((3.2, 1.5))
    z = pannello(rett(2.92, 1.38, .10), liscio((.040, .042, .050), .3, .6, .06), .050, .012, smusso=.016)
    bi = pittura("bianco", .03)
    for sx in (-1, 1):
        for sy in (-1, 1):
            q = [(0, 0), (-sx * .300, 0), (-sx * .300, -sy * .034), (-sx * .034, -sy * .034), (-sx * .034, -sy * .250), (0, -sy * .250)]
            sagomato([spostata(verso_su(q), sx * 1.340, sy * .580)], .004, bi, z, .001)
    for t, y, w, h in (("FOTO", .270, 1.60, .420), ("MOSSA", -.180, 2.10, .420)):
        for k, (dx, c) in enumerate(((-.110, (.06, .16, .22)), (-.070, (.10, .30, .38)), (-.034, (.18, .50, .58)), (.090, (.26, .07, .09)), (.054, (.46, .11, .13)))):
            piatta(t, ANTON, dx, y, z + .0004 * (k + 1), w, h, pittura(c, 0), spazio=.02)
        piatta(t, ANTON, 0, y, z + .0030, w, h, pittura("crema", .02), spazio=.02)
    piatta("foto · stampe", OVERPASS, 0, -.520, z, 1.20, .130, pittura("giallo", .02))
    sagomato([cerchio(.050, 30)], .010, acceso((1., .05, .03), 2.2), z, .003, 1.110, .440)
    piatta("REC", OVERPASS, .930, .440, z, .20, .090, pittura("crema", .02))


@insegna("copertino_cotdon_pub")
def f():
    """Pub: un bastoncino di cotone lungo tre metri, coi due batuffoli, e il nome sullo stecco."""
    strada((3.2, 1.05))
    bi = granuloso((.92, .91, .88), (.80, .79, .76), 34, .014, .95)
    z = pannello(rett(2.00, .420, .06), plastica("azzurro", .25, .6, .05), .100, .012, smusso=.040)
    for s in (-1, 1):
        a = verso_su(curva([(.78, .17), (.88, .25), (1.08, .31), (1.28, .28), (1.43, .17), (1.48, 0), (1.43, -.17), (1.28, -.28), (1.08, -.31), (.88, -.25), (.78, -.17), (.76, 0)], True, 7))
        sagomato([verso_su([(s * px, py) for px, py in a])], .170, bi, .010, .070)
    piatta("COTTON PUB", CHANGO, 0, .050, z, 1.44, .220, pittura("crema", .03))
    piatta("cucina salentina", CHANGO, 0, -.130, z, 1.20, .100, pittura("notte", .03))


@insegna("copertino_latino_print")
def f():
    """Copisteria: la tavoletta di cera dei Romani, a due ante, con lo stilo: la prima stampante del mondo."""
    strada((3.2, 1.45))
    le, ce = vero("dark_wood", .9, forza=.4, luce=1.5), granuloso((.34, .035, .030), (.26, .022, .020), 30, .003, .35)
    for s in (-1, 1):
        pannello(rett(1.42, 1.26, .03), le, .060, .010, x=s * .740, smusso=.010)
        a = rett(1.22, 1.06, .02)
        sagomato([rett(1.24, 1.08, .02)], .006, ce, .068, .001, s * .740, 0)
        sagomato([rett(1.44, 1.28, .03), a[::-1]], .024, le, .068, .008, s * .740, 0)
    for y in (-.32, .32):
        for q in (-.030, .030):
            tubo([(-.08, y + q, .090), (-.03, y + q, .112), (.03, y + q, .112), (.08, y + q, .090)], .012, corda_((.58, .44, .26)))
    z = .074
    cr = pittura("crema", .04)
    piatta("LATINO", CINZEL, -.740, .140, z, 1.08, .250, cr, peso=900)
    piatta("PRINT", CINZEL, .740, .140, z, 1.00, .250, cr, peso=900)
    gi = pittura("giallo", .04)
    piatta("STAMPE", CINZEL, -.740, -.230, z, .84, .150, gi, peso=800)
    piatta("FOTOCOPIE", CINZEL, .700, -.230, z, .98, .150, gi, peso=800)
    for s in (-1, 1):
        sagomato([rett(1.02, .010, .002)], .0006, cr, z, .0001, s * .740, -.060)
    ot = metallo("ottone", .18, .2, .2)
    tubo([(.34, -.52, .120), (1.36, -.34, .120)], .020, ot, morbido=False)
    sagomato([verso_su([(-.05, -.022), (.09, -.060), (.09, .060), (-.05, .022)])], .016, ot, .112, .004, 1.400, -.332, 10)


@insegna("copertino_zoia")
def f():
    """Borse: il marsupio anni Novanta, fucsia e viola, con la cerniera aperta a metà e la cinghia allacciata."""
    strada((3.2, 1.35))
    fu, vi = stoffa("fucsia", .1, .04), stoffa("viola", .1, .04)
    for s in (-1, 1):
        sagomato([verso_su(raccorda([(s * .90, .36), (s * 1.48, .25), (s * 1.48, .05), (s * .90, -.06), (s * .90, .36)], .01)[:-1])], .020, stoffa("nero", .08, .03), .012, .006)
        sagomato([rett(.100, .300, .02)], .040, liscio((.04, .04, .045), .3, .5, .04), .012, .010, s * 1.330, .150)
    a = verso_su(curva([(-1.10, .44), (-.6, .52), (0, .54), (.6, .52), (1.10, .44), (1.20, .10), (1.06, -.34), (.66, -.56), (0, -.60), (-.66, -.56), (-1.06, -.34), (-1.20, .10)], True, 8))
    z = pannello(a, fu, .120, .012, smusso=.070)
    ritaglia([[(-2, .22), (2, .22), (2, 1), (-2, 1)]], a, vi, z - .0005, d=.002, bordo=-.066)
    sagomato([rett(2.00, .080, .03)], .010, liscio((.030, .030, .035), .5, .3, 0), z, .003, 0, .215)
    ot = metallo("ottone", .18, .1, .2)
    for k in range(64):
        x = -.96 + .030 * k
        sagomato([rett(.016, .034, .003)], .006, ot, z + .010, .002, x, .215 + (.009 if k % 2 else -.009))
    sagomato([rett(.110, .100, .02)], .016, ot, z + .012, .005, .560, .215)
    sagomato([rett(.050, .240, .016)], .012, liscio(col("giallo"), .25, .6, .03), z + .022, .004, .580, .080, 10)
    piatta("ZOIA", BUNGEE, -.060, -.110, z, 1.10, .380, pittura("giallo", .03))
    piatta("borse · accessori", OVERPASS, 0, -.430, z, 1.10, .115, pittura("crema", .03))


@insegna("copertino_oro_17_e_mezzo")
def f():
    """Gioielleria: la pepita grossa come una porta, col nome battuto sopra e i suoi diciassette carati e mezzo."""
    strada((3.2, 1.5))
    r = random.Random(14)
    def sasso(a, b, m):
        v = [r.uniform(-m, m) for _ in range(16)]
        return curva([(a * (1 + v[k]) * math.cos(2 * math.pi * k / 16), b * (1 + v[(k * 5) % 16]) * math.sin(2 * math.pi * k / 16)) for k in range(16)], True, 6)
    oro = metallo("oro", .22, .25, .5)
    a = verso_su(sasso(1.36, .620, .065))
    z = pannello(a, oro, .130, .010, smusso=.080)
    for k in range(26):
        t = r.uniform(0, 6.28)
        q = r.uniform(.05, .115)
        x, y = 1.16 * math.cos(t), .49 * math.sin(t)
        tornito([(0, 0), (q, .0), (q * .86, q * .28), (q * .5, q * .5), (0, q * .58)], oro, x, y, z - .030, "Z", 18)
    zt = pannello(ovale(1.020, .400, 90, .7), oro, .012, z - .002, smusso=.006)
    sc = pittura((.16, .065, .015), .03)
    piatta("ORO", ALFA, -.500, .050, zt, .84, .330, sc)
    piatta("17", ALFA, .290, .050, zt, .52, .370, sc)
    piatta("½", ALFA, .730, .060, zt, .28, .330, sc)
    piatta("oro · argento", OVERPASS, 0, -.260, zt, 1.00, .130, sc)


@insegna("copertino_non_m_amo")
def f():
    """Bar: l'ultimo petalo della margherita: gli altri sono già per terra, e la risposta è venuta male."""
    strada((3.2, 1.55))
    bi = liscio(col("bianco"), .4, .3, .04)
    x, y = -1.000, .160
    ve = liscio((.05, .18, .05), .4, .4, .05)
    tubo([(x, y, .030), (x + .04, -.30, .030), (x - .05, -.74, .030)], .026, ve)
    for g, l in ((62, 1.), (98, .9), (186, .95)):
        t = math.radians(g)
        sagomato([ovale(.190 * l, .078, 30)], .022, bi, .030, .008, x + .300 * math.cos(t), y + .300 * math.sin(t), g)
    for k in range(13):
        t = math.radians(-60 + 27 * k)
        sagomato([rett(.050, .018, .004)], .014, ve, .024, .003, x + .165 * math.cos(t), y + .165 * math.sin(t), -60 + 27 * k)
    tornito([(0, 0), (.150, 0), (.158, .03), (.110, .07), (0, .085)], granuloso((.92, .62, .06), (.74, .42, .02), 60, .008, .8), x, y, .040, "Z", 40)
    r = random.Random(6)
    for k, px in enumerate((-.66, -.30, .02, .14, .52, .86, 1.00, 1.34)):
        sagomato([ovale(.150, .060, 28)], .016, bi, .012 + .006 * (k % 3), .006, px, -.640 + r.uniform(-.04, .05), r.uniform(-60, 60))
    scritta("Non", LOBSTER, .300, .440, .012, None, .330, liscio(col("petrolio"), .25, .6, .05), d=.034, smusso=.005)
    scritta("M'amo", LOBSTER, .440, .050, .012, 1.66, .420, liscio(col("carminio"), .25, .6, .05), d=.034, smusso=.005)
    sul_muro("colazioni · centrifugati", LOBSTER, .440, -.350, 1.84, .190, pittura("petrolio", .05))


@insegna("copertino_vecchia_osteria")
def f():
    """Osteria: il ferro di cavallo appeso per fortuna, coricato, coi chiodi ancora al loro posto."""
    strada((3.2, 1.1))
    fe = metallo("ferro", .32, .5, .7)
    fu = curva([(1.40, .47), (.5, .505), (-.5, .50), (-1.10, .40), (-1.44, .16), (-1.44, -.16), (-1.10, -.40), (-.5, -.50), (.5, -.505), (1.40, -.47)], False, 8)
    de = curva([(1.40, -.305), (.5, -.315), (-.4, -.31), (-.86, -.24), (-1.14, -.10), (-1.14, .10), (-.86, .24), (-.4, .31), (.5, .315), (1.40, .305)], False, 8)
    sagomato([verso_su(raccorda(list(fu) + list(de) + [fu[0]], .01)[:-1])], .060, fe, .012, .016)
    for s in (-1, 1):
        for x in (-.64, -.16, .32, .80):
            sagomato([rett(.110, .050, .008)], .004, liscio((.02, .018, .016), .8, 0, 0), .0715, .001, x, s * .408)
            sagomato([rett(.066, .034, .008)], .014, metallo("alluminio", .3, .3, .3), .074, .005, x, s * .408)
    scritta("Vecchia Osteria", YESTER, .200, .060, .012, 2.10, .330, liscio(col("bordeaux"), .3, .5, .05), d=.022, grasso=.004, smusso=.003)
    sul_muro("cucina salentina", JOSEFINO, .200, -.200, 1.40, .120, pittura("bosco", .05), peso=700)


@insegna("copertino_gioielli_del_lago")
def f():
    """Gioielleria: lo stagno con le ninfee, e sulle foglie, al posto delle rane, le pietre preziose."""
    strada((3.2, 1.5))
    a = verso_su(curva([(-1.46, .06), (-1.20, .48), (-.60, .60), (0, .54), (.66, .64), (1.24, .46), (1.46, .0), (1.22, -.46), (.60, -.60), (0, -.54), (-.70, -.64), (-1.24, -.46)], True, 9))
    sagomato([largo_(a, .0)], .030, granuloso((.50, .46, .38), (.34, .31, .25), 18, .010, .9), .010, .010)
    z = pannello(largo_(a, -.050), liscio((.030, .20, .30), .04, 1., 0), .006, .036, smusso=.001)
    for x, y, q in ((-.90, .30, .20), (.80, -.24, .15), (.30, .40, .14)):
        for j in range(2):
            b = ovale(q * (1.5 + .5 * j), q * (.9 + .3 * j), 50)
            sagomato([b, largo_(b, -.010)[::-1]], .0006, pittura((.22, .46, .54), 0), z, .0001, x, y)
    fo = liscio((.06, .24, .08), .25, .7, .04)
    for x, y, q, g, c in ((-1.060, .300, .220, 30, (.50, .01, .05)), (-1.120, -.240, .170, 200, None), (1.110, .250, .210, 120, (.02, .30, .16)), (.960, -.360, .200, 300, (.05, .12, .52)), (-.560, -.430, .140, 80, None)):
        b = [(0, 0)] + [(q * math.cos(t), q * .80 * math.sin(t)) for t in [math.radians(g + 18 + 324 * k / 40) for k in range(41)]]
        sagomato([verso_su(b)], .012, fo, z + .001, .004, x, y)
        if c:
            tornito([(0, 0), (.085, .010), (.100, .030), (.062, .066), (0, .068)], liscio(c, .03, 1., 0), x, y - .01, z + .012, "Z", 8)
            sagomato([poligono(8, .106, 22.5), poligono(8, .092, 22.5)[::-1]], .024, metallo("oro", .15, .1, .1), z + .012, .004, x, y - .01)
        else:
            for k in range(8):
                t = math.radians(45 * k + 10)
                sagomato([goccia(x + .060 * math.cos(t), y + .060 * math.sin(t), .120, .060, 45 * k + 10)], .014, pittura("rosa" if k % 2 else "bianco", .03), z + .012 + .003 * (k % 2), .005)
    piatta("Gioielli", PLAYBALL, 0, .215, z + .002, 1.36, .290, pittura("crema", .03), grasso=.010)
    piatta("del Lago", PLAYBALL, 0, -.110, z + .003, 1.36, .280, pittura("crema", .03), grasso=.010)
    piatta("oro · argento", JOSEFINO, .140, -.370, z + .002, 1.00, .130, pittura("giallo", .03), peso=700)


@insegna("copertino_donna_sole")
def f():
    """Parrucchiera: il mezzo sole che spunta, e al posto dei raggi ha le ciocche appena fatte."""
    strada((3.2, 1.6))
    cc = (liscio(tinta("#e0a024"), .25, .7, .03), liscio(tinta("#c9701a"), .25, .7, .03), liscio(tinta("#efc04a"), .25, .7, .03))
    for k in range(19):
        g = math.radians(4 + 172 * k / 18)
        q = .66 + .05 * (k % 2) + .20 * abs(math.cos(g)) ** 1.2
        c, s = math.cos(g), math.sin(g)
        l = []
        for j in range(15):
            u = j / 14
            d = .34 + (q + .22 * abs(c) - .06) * u
            w = .055 * math.sin(u * 7.2 + k) * u ** .7
            l.append((d * c * 1.06 - w * s, -.56 + d * s * 1.12 + w * c, .030 + .005 * (k % 3)))
        tubo(l, .046 - .004 * (k % 2), cc[k % 3])
    b = [(.720 * math.cos(math.pi * j / 60) * 1.25, -.60 + .640 * math.sin(math.pi * j / 60)) for j in range(61)]
    z = pannello(verso_su(b), liscio(col("giallo"), .25, .6, .04), .060, .070, smusso=.020)
    scatola(2.90, .170, .110, plastica("carminio", .25, .6, .05), 0, -.660, .012, .016)
    piatta("Donna", PACIFICO, 0, -.180, z, .90, .250, pittura("carminio", .03))
    piatta("Sole", PACIFICO, 0, -.420, z, .76, .250, pittura("carminio", .03))
    piatta("taglio · piega", JOSEFINO, 0, -.660, .1222, 1.30, .120, pittura("crema", .03), peso=700)


@insegna("copertino_ritocco_d_arte")
def f():
    """Restauro: la cornice mezza rifatta: di qua è tornata d'oro, di là c'è ancora il gesso scrostato."""
    strada((3.2, 1.55))
    oro, ge = metallo("oro", .18, .1, .2), granuloso((.72, .66, .55), (.50, .43, .33), 12, .014, .95)
    for s, m in ((-1, ge), (1, oro)):
        b = [(0, .71), (s * 1.45, .71), (s * 1.45, -.71), (0, -.71), (0, -.48), (s * 1.21, -.48), (s * 1.21, .48), (0, .48)]
        sagomato([verso_su(b)], .060, m, .012, .018)
        b = [(0, .66), (s * 1.40, .66), (s * 1.40, -.66), (0, -.66), (0, -.61), (s * 1.35, -.61), (s * 1.35, .61), (0, .61)]
        sagomato([verso_su(b)], .020, m, .068, .008)
        for y in (-.545, .545):
            for k in range(7):
                if s < 0 and (k * 3 + (y > 0)) % 5 == 0:
                    continue
                sagomato([ovale(.072, .032, 24)], .022, m, .066, .010, s * (.11 + .19 * k), y)
        for y in (-.36, -.12, .12, .36):
            if s > 0 or y != .12:
                sagomato([ovale(.032, .072, 24)], .022, m, .066, .010, s * 1.285, y)
        for y in (-.60, .60):
            tornito([(0, 0), (.110, .0), (.100, .03), (.060, .05), (0, .060)], m, s * 1.330, y, .062, "Z", 30)
    z = pannello(rett(2.44, .980, .01), liscio(col("bordeaux"), .5, .3, .05), .010, .012, smusso=.002)
    piatta("Ritocco d'Arte", PLAYBALL, 0, .090, z, 2.06, .420, pittura("crema", .03), grasso=.010)
    piatta("mobili · arredo", JOSEFINO, 0, -.300, z, 1.30, .150, pittura("giallo", .03), peso=700)


@insegna("copertino_pinguino_freddo")
def f():
    """Surgelati: la vaschetta del ghiaccio, azzurra, e in ogni cubetto è gelata una lettera."""
    strada((3.2, 1.35))
    va = plastica("azzurro", .2, .7, .05)
    pannello(rett(2.94, 1.22, .10), va, .070, .010, smusso=.020)
    gh = liscio((.70, .86, .92), .03, 1., 0)
    r = random.Random(2)
    for j, (t, n) in enumerate((("PINGUINO", 8), ("FREDDO", 8))):
        for k in range(n):
            x, y = -1.246 + .356 * k, .330 - .380 * j
            i = k if j == 0 else k - 1
            c = t[i] if 0 <= i < len(t) else ""
            sagomato([rett(.326, .345, .04)], .006, liscio((.02, .12, .24), .5, .3, 0), .0795, .001, x, y)
            z = pannello(rett(.296, .312, .05), gh, .060, .084, x=x, y=y, gradi=r.uniform(-3, 3), smusso=.024)
            if c:
                piatta(c, LILITA, x, y, z + .001, .220, .250, pittura("blu", .02))
            else:
                figura_("fishbone", x, y, z + .001, .210, pittura("petrolio", .02))
    zt = pannello(rett(2.70, .220, .05), pittura("blu", .05), .010, .080, y=-.450, smusso=.003)
    piatta("pesce · verdure · gelati", LILITA, 0, -.450, zt, 2.10, .150, pittura("crema", .03))


@insegna("copertino_fratelli_bevi")
def f():
    """Fotocopie: lo stesso foglio copiato cinque volte, e ogni copia è un po' più pallida della prima."""
    strada((3.2, 1.55))
    for k in range(5):
        u = 4 - k
        x, y, g = -.14 + .070 * u, .150 - .092 * u, .6 * u - 1.2
        gg = .22 + .13 * u
        z = pannello(rett(2.50, .960, .006), pittura((.90 - .03 * u, .88 - .03 * u, .83 - .03 * u), .04), .006, .010 + .012 * k, x=x, y=y, gradi=g, smusso=.001)
        ne = pittura((gg, gg, gg + .02) if u else "notte", .02)
        if u:
            piatta("FRATELLI BEVI", OSWALD, x, y - .438, z, 2.30, .062, ne, gradi=g, peso=700)
    x, y = -.14, .150
    piatta("Fratelli", LOBSTER, x - .040, y + .250, z, 1.30, .330, pittura("notte", .02), gradi=-1.2)
    piatta("Bevi", LOBSTER, x - .050, y - .090, z, 1.00, .360, pittura("carminio", .02), gradi=-1.2)
    piatta("stampe · fotocopie", OSWALD, x - .060, y - .370, z, 1.60, .140, pittura("notte", .02), gradi=-1.2, peso=700)
    sagomato([rett(.460, .140, .03)], .050, metallo("ferro", .25, .1, .1), z - .004, .016, x + .02, y + .500, -1.2)


@insegna("copertino_principessa_botter")
def f():
    """Pub: i materassi della principessa, uno sull'altro, e in fondo il luppolo al posto del pisello."""
    strada((3.2, 1.6))
    r = random.Random(7)
    le = vero("dark_wood", .8, forza=.4, luce=1.5)
    for s in (-1, 1):
        scatola(.090, 1.44, .110, le, s * 1.420, -.040, .010, .016)
        tornito([(0, 0), (.060, .01), (.070, .05), (.040, .10), (0, .11)], metallo("ottone", .2), s * 1.420, .670, .066, "Y", 24)
    y = -.700
    for k, (c, c2, h) in enumerate((("blu", "celeste", .17), ("verde", "crema", .17), ("rosa", "fucsia", .52), ("giallo", "arancio", .17), ("viola", "lilla", .17))):
        x = r.uniform(-.03, .03)
        z = pannello(spostata(rett(2.68, h, min(.08, h * .45)), x, y + h / 2), stoffa(c, .1, .04), .120, .014, smusso=.040)
        for v in (y + .030, y + h - .030):
            sagomato([rett(2.58, .016, .006)], .012, stoffa(c2, .1, .03), z - .018, .004, x, v)
        if h < .3:
            for j in range(17):
                sagomato([cerchio(.018, 14)], .004, pittura(c2, .03), z - .001, .001, x - 1.20 + .15 * j, y + h / 2)
        y += h + .006
    sagomato([rett(.560, .170, .07)], .100, stoffa("bianco", .1, .03), .020, .040, -.800, y + .080, 3)
    piatta("Principessa Botter", LOBSTER, 0, -.030, .1345, 2.30, .280, pittura("bordeaux", .03))
    ve = liscio((.26, .44, .08), .4, .4, .03)
    for k in range(7):
        sagomato([goccia(1.06 + .03 * (k % 2) - .015, -.600 + .022 * k, .110, .090, 90)], .020, ve, .136 + .005 * k, .007)
    piatta("birre · panini", LOBSTER, 0, -.235, .1345, 1.10, .120, pittura("bordeaux", .03))


@insegna("copertino_incolto_store")
def f():
    """Abbigliamento: il nome mezzo mangiato dall'erba alta, coi papaveri che nessuno ha tagliato."""
    strada((3.2, 1.55))
    scritta("INCOLTO", ALFA, 0, .160, .012, 2.70, .520, liscio(col("bordeaux"), .3, .5, .06), d=.060, smusso=.010)
    r = random.Random(11)
    ve = [liscio(c, .5, .3, .06) for c in ((.07, .22, .05), (.12, .30, .06), (.05, .16, .05), (.20, .34, .09))]
    for k in range(150):
        x = -1.46 + 2.92 * k / 149
        h = r.uniform(.28, .62) * (1.15 if r.random() < .2 else 1)
        d = r.uniform(-.13, .13)
        w = r.uniform(.016, .028)
        x1 = max(-1.48, min(1.48, x + d))
        q = [(x - w, -.72), (x + w, -.72), ((x + x1) / 2 + w * .7, -.72 + h * .6), (x1, -.72 + h), ((x + x1) / 2 - w * .7, -.72 + h * .6)]
        sagomato([verso_su(q)], .006, ve[k % 4], .076 + .0007 * (k * 37 % 50), .002)
    for x, y in ((-1.10, .02), (-.30, -.04), (.52, .06), (1.22, -.02)):
        tubo([(x - .03, -.70, .120), (x, y, .120)], .009, ve[0], morbido=False)
        for g in (0, 90, 180, 270):
            t = math.radians(g + 20)
            sagomato([ovale(.085, .075, 24)], .012, liscio((.70, .03, .015), .4, .4, .03), .122 + .003 * (g // 90), .005, x + .060 * math.cos(t), y + .060 * math.sin(t), g + 20)
        sagomato([cerchio(.034, 20)], .018, liscio((.02, .02, .02), .6, .2, 0), .134, .006, x, y)
    z = pannello(rett(1.90, .220, .02), pittura("crema", .06), .016, .130, y=-.560, smusso=.003)
    piatta("STORE · moda donna · uomo", ALFA, 0, -.560, z, 1.76, .110, pittura("bosco", .03))


@insegna("copertino_malerba")
def f():
    """Erboristeria: la bustina della tisana, con le erbe che si vedono dentro, lo spago e il cartellino."""
    strada((3.2, 1.45))
    a = verso_su([(-1.44, .40), (-1.20, .62), (.56, .62), (.56, -.62), (-1.20, -.62), (-1.44, -.40)])
    sagomato([a], .030, granuloso((.86, .80, .66), (.78, .71, .55), 90, .003, .9), .010, .010)
    r = random.Random(4)
    er = [liscio(c, .7, .1, .1) for c in ((.16, .20, .06), (.25, .22, .07), (.10, .14, .05), (.34, .24, .10), (.42, .16, .20))]
    for k in range(190):
        x, y = r.uniform(-1.16, .44), r.uniform(-.50, .50)
        if abs(x + .36) < .74 and abs(y) < .34:
            continue
        sagomato([ovale(r.uniform(.02, .05), r.uniform(.010, .020), 10)], .004, er[k % 5], .0385 + .00003 * k, .001, x, y, r.uniform(0, 180))
    b = [largo_(a, -.030), largo_(a, -.060)[::-1]]
    sagomato(b, .003, pittura("sabbia", .1), .0405, .001)
    z = pannello(rett(1.44, .660, .02), pittura("crema", .06), .008, .046, x=-.360, smusso=.002)
    piatta("MALERBA", BOWLBY, -.360, .070, z, 1.30, .260, pittura("bosco", .04))
    piatta("tisane · erbe · miele", JOSEFINO, -.360, -.200, z, 1.20, .125, pittura("bordeaux", .03), peso=700)
    tubo([(.56, .0, .045), (.72, .16, .030), (.88, .02, .030), (.96, .20, .034), (1.08, .22, .050)], .009, corda_((.86, .84, .76)))
    t = verso_su(raccorda([(.92, .46), (1.46, .46), (1.46, -.44), (.92, -.44), (.92, .46)], .03)[:-1])
    zt = pannello(t, pittura("bosco", .05), .012, .012, smusso=.003)
    sagomato([rett(.060, .030, .006)], .010, metallo("alluminio", .15), zt + .001, .003, 1.090, .240)
    figura_("curled-leaf", 1.190, -.020, zt, .380, pittura("crema", .04))


costruisci_tutte()
