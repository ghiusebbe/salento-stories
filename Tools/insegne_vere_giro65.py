"""Le insegne di Gallipoli rifatte, prima parte (sessantacinquesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("gallipoli_malea")
def f():
    """Ristorante: la falce di luna che tira su il mare: due onde, e il nome sulla prima."""
    strada((3.2, 1.55))
    r = .470
    e = [(r * math.cos(t), r * math.sin(t)) for t in [math.radians(52 + 256 * k / 60) for k in range(61)]]
    c = .200
    q = math.hypot(e[0][0] - c, e[0][1])
    t0 = math.degrees(math.atan2(e[0][1], e[0][0] - c))
    i = [(c + q * math.cos(t), q * math.sin(t)) for t in [math.radians(360 - t0 - (360 - 2 * t0) * k / 50) for k in range(1, 50)]]
    sagomato([spostata(verso_su(e + i), .860, .240, 200)], .070, liscio(col("giallo"), .3, .5, .08), .010, .024)
    d = [(-1.46 + .0365 * k, .030 + .070 * math.sin(k * .235 + 1.2) + .110 * math.exp(-((-1.46 + .0365 * k - .86) / .5) ** 2)) for k in range(81)]
    pannello(verso_su([(-1.46, -.66), (1.46, -.66)] + d[::-1]), plastica("petrolio", .2, .7, .06), .060, .030, smusso=.014)
    d = [(-1.46 + .0365 * k, -.060 + .060 * math.sin(k * .235 - .8)) for k in range(81)]
    z = pannello(verso_su([(-1.46, -.70), (1.46, -.70)] + d[::-1]), plastica("blu", .2, .7, .06), .060, .070, smusso=.014)
    sagomato([riga([(x, y - .035) for x, y in d], .016)], .0006, pittura("celeste", .05), z, .0001)
    piatta("MAREA", LIMELIGHT, 0, -.320, z, 2.10, .330, pittura("crema", .03), spazio=.06)
    piatta("cucina salentina", JOSEFINO, 0, -.580, z, 1.50, .130, pittura("giallo", .03), peso=700)


@insegna("gallipoli_gusto_di_mare")
def f():
    """Ristorante: l'ostrica aperta, ruvida fuori e lucida dentro, con la sua perla."""
    strada((3.2, 1.5))
    r = random.Random(5)
    def o(a, b, m, s):
        return [(a * (1 + m * math.sin(5 * t + s) * .5 + m * math.sin(11 * t + 2 * s) * .4 + r.uniform(-m, m) * .35) * math.cos(t), b * (1 + m * math.sin(4 * t + s) + r.uniform(-m, m) * .5) * math.sin(t) + .05 * math.cos(t)) for t in [2 * math.pi * k / 90 for k in range(90)]]
    for k, c in enumerate((((.20, .20, .17), (.09, .10, .09)), ((.34, .33, .28), (.17, .17, .15)), ((.25, .26, .24), (.12, .13, .12)))):
        sagomato([o(1.44 - .055 * k, .640 - .035 * k, .030, k * 1.7)], .030, granuloso(c[0], c[1], 20, .012, .7), .010 + .020 * k, .012)
    a = verso_su(curva([(-1.24, 0), (-1.02, .36), (-.3, .48), (.5, .50), (1.10, .36), (1.26, .05), (1.02, -.34), (.3, -.47), (-.5, -.46), (-1.06, -.32)], True, 10))
    z = pannello(a, liscio((.84, .82, .78), .06, 1., .02), .016, .078, smusso=.010)
    sagomato([largo_(a, -.050), largo_(a, -.062)[::-1]], .0006, pittura((.62, .58, .70), .05), z, .0001)
    tornito([(0, 0), (.125, .020), (.150, .090), (.120, .170), (.060, .205), (0, .214)], liscio((.90, .86, .84), .04, 1., 0), .960, .020, z - .006, "Z", 50)
    piatta("Gusto di Mare", PLAYBALL, -.160, .100, z, 1.86, .400, pittura("petrolio", .03), grasso=.010)
    piatta("cucina salentina", JOSEFINO, -.160, -.240, z, 1.36, .130, pittura("bordeaux", .03), peso=700)


@insegna("gallipoli_mojno")
def f():
    """Pizzeria: il mulino a vento imbiancato, con le quattro pale a graticcio, e il sacco di farina del nome."""
    strada((3.2, 1.55))
    mu, le = pittura("panna", .15), vero("dark_wood", .6, forza=.4, luce=1.6)
    x, y = -.860, .080
    sagomato([verso_su([(-.43, -.70), (.43, -.70), (.27, .30), (-.27, .30)])], .060, mu, .010, .020, x, 0)
    sagomato([verso_su([(-.33, .28), (.33, .28), (0, .64)])], .080, pittura("mattone", .1), .010, .014, x, 0)
    sagomato([arcata(.210, .340, .10)], .003, pittura("bosco", .1), .0702, .001, x, -.530)
    for k in range(4):
        g = 24 + 90 * k
        t = math.radians(g)
        p = lambda u, v: (x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t))
        b = .100 + .0012 * (k % 2)
        sagomato([verso_su([p(.16, .012), p(.60, .012), p(.60, .190), p(.16, .190)])], .006, stoffa("crema", .1, .05), b - .002, .001)
        for v in (.012, .100, .190):
            sagomato([verso_su([p(.16, v - .009), p(.61, v - .009), p(.61, v + .009), p(.16, v + .009)])], .016, le, b, .002)
        for u in (.16, .25, .34, .43, .52, .605):
            sagomato([verso_su([p(u - .008, 0), p(u + .008, 0), p(u + .008, .20), p(u - .008, .20)])], .012, le, b + .0006, .002)
        sagomato([verso_su([p(0, -.016), p(.60, -.016), p(.60, .016), p(0, .016)])], .022, le, b + .0012, .003)
    borchia(x, y, .122, .050, metallo("ottone", .2, .1, .2))
    a = verso_su(curva([(-.84, -.34), (-.86, .10), (-.78, .36), (-.4, .32), (0, .36), (.4, .32), (.78, .36), (.86, .10), (.84, -.34), (.4, -.38), (-.4, -.38)], True, 8))
    z = pannello(a, granuloso((.78, .66, .46), (.66, .53, .34), 60, .008, .95), .070, .012, x=.600, y=-.220, smusso=.040)
    piatta("MOJNÒ", ALFA, .600, -.150, z, 1.24, .320, pittura("bordeaux", .05))
    piatta("pizze · rustici", OSWALD, .600, -.390, z, 1.00, .110, pittura("petrolio", .05), peso=600)
    sul_muro("panzerotti", OSWALD, .640, .320, .90, .140, pittura("bordeaux", .05))


@insegna("gallipoli_del_vigo")
def f():
    """Trattoria: le due case che quasi si toccano, e l'arco che le tiene lontane porta il nome."""
    strada((3.2, 1.55))
    sagomato([rett(2.0, 1.10, .002)], .010, liscio((.030, .035, .060), .7, .1, 0), .002, .001, 0, -.180)
    sagomato([verso_su([(-.52, -.72), (.52, -.72), (.10, -.10), (-.10, -.10)])], .004, pittura("tortora", .2), .0125, .001)
    for k in range(5):
        y = -.68 + .130 * k * (1 - .06 * k)
        m = .50 - (y + .72) * .66
        sagomato([rett(2 * m, .012, .002)], .002, pittura("ardesia", .1), .0168, .0004, 0, y)
    for s, c, im in ((-1, "terracotta", "bosco"), (1, "ocra", "petrolio")):
        z = pannello(rett(.62, 1.44, .006), pittura(c, .25), .070, .010, x=s * 1.160, smusso=.006)
        scatola(.70, .050, .100, pittura("panna", .1), s * 1.145, .710, .010, .008)
        for y in (.330, -.300):
            sagomato([rett(.300, .380, .004)], .010, pittura("panna", .1), z - .002, .003, s * 1.160, y)
            sagomato([rett(.230, .310, .002)], .002, acceso((.95, .60, .22), .5), z + .0085, .0004, s * 1.160, y)
            for q in (-1, 1):
                persiana(.110, .330, pittura(im, .1), s * 1.160 + q * .190, y, z + .001, .026, .012)
    a = [(-.90, .60), (-.90, .04)] + [(-.90 + 1.80 * k / 40, .04 + .190 * math.sin(math.pi * k / 40)) for k in range(1, 40)] + [(.90, .04), (.90, .60)]
    z = pannello(verso_su(a), vero("sandstone_cracks", 1.2, tinge=(.86, .72, .50), forza=.4, luce=1.2), .100, .020, smusso=.010)
    piatta("DEL VICO", CINZEL, 0, .410, z, 1.56, .270, pittura("bordeaux", .05), peso=800, spazio=.03)
    zt = pannello(rett(1.50, .190, .02), pittura("crema", .08), .014, .034, y=-.560, smusso=.003)
    piatta("cucina salentina", CINZEL, 0, -.560, zt, 1.30, .105, pittura("bosco", .03), peso=800)
    tubo([(0, .235, .090), (0, .150, .090)], .006, metallo("ferro"), morbido=False)
    sagomato([verso_su([(-.060, -.06), (.060, -.06), (.085, .12), (0, .17), (-.085, .12)])], .050, acceso((1., .68, .28), 1.8), .070, .010, 0, -.010)


@insegna("gallipoli_la_sdazione")
def f():
    """Trattoria: il binario visto dal ponte: traversine, rotaie lucide, e il cartello blu della fermata in mezzo."""
    strada((3.2, 1.4))
    le, fe = vero("dark_wood", .8, 90, forza=.4, luce=1.5), metallo("ferro", .25, .3, .3)
    for k in range(11):
        sagomato([rett(.150, 1.24, .012)], .050, le, .010, .010, -1.360 + .272 * k, 0)
    for s in (-1, 1):
        scatola(2.96, .130, .016, fe, 0, s * .450, .058, .004)
        scatola(2.96, .050, .060, metallo("alluminio", .15, .2, .2), 0, s * .450, .070, .010)
        for k in range(11):
            for q in (-1, 1):
                bullone(-1.360 + .272 * k, s * .450 + q * .050, .074, .012, fe)
    z = pannello(rett(2.50, .620, .05), liscio(col("blu"), .15, .9, .08), .026, .066, smusso=.006)
    a = rett(2.50, .620, .05)
    filetto(a, .030, .014, pittura("bianco", .05), z)
    piatta("LA STAZIONE", OVERPASS, 0, .070, z, 2.16, .270, pittura("bianco", .03))
    piatta("cucina salentina", OVERPASS, 0, -.190, z, 1.40, .120, pittura("giallo", .03))


@insegna("gallipoli_focaccia_olio_e_fantasia")
def f():
    """Forno: la bottiglia d'olio rovesciata: il filo scende, fa la pozza, e nella pozza c'è il nome."""
    strada((3.2, 1.6))
    vt = liscio((.030, .080, .026), .05, 1., .02)
    b = [(0, .165), (.06, .190), (.66, .190), (.78, .165), (.86, .070), (1.08, .058), (1.12, .070), (1.12, 0)]
    a = verso_su([(x, y) for x, y in b] + [(x, -y) for x, y in b[::-1]])
    a = [(-1.40 + x * math.cos(-.16) - y * math.sin(-.16), .580 + x * math.sin(-.16) + y * math.cos(-.16)) for x, y in a]
    z = pannello(a, vt, .100, .020, smusso=.044)
    sagomato([rett(.42, .250, .01)], .003, pittura("crema", .1), z - .0005, .0006, -1.070, .530, -9)
    figura_("olive", -1.070, .530, z + .0028, .200, pittura("bosco", .05), gradi=-9)
    ol = liscio((.86, .58, .06), .04, 1., 0)
    tubo([(-.30, .400, .070), (-.16, .345, .070), (-.08, .20, .070), (-.06, .10, .055), (-.06, .07, .044)], .034, ol)
    p = verso_su(curva([(-1.44, -.30), (-1.30, .00), (-.90, .06), (-.40, .15), (.10, .10), (.60, .22), (1.10, .14), (1.44, -.10), (1.40, -.45), (1.05, -.68), (.30, -.70), (-.40, -.74), (-1.10, -.66)], True, 10))
    z = pannello(p, ol, .040, .010, smusso=.030)
    piatta("Focaccia", LOBSTER, .060, -.115, z, 1.40, .250, pittura("bordeaux", .03))
    piatta("Olio e Fantasia", LOBSTER, 0, -.395, z, 1.70, .205, pittura("bosco", .03))
    piatta("cucina salentina", LOBSTER, 0, -.610, z, 1.00, .110, pittura("bordeaux", .03))
    for x, y, q in ((1.00, .420, .065), (.72, .520, .040), (1.24, .560, .045)):
        sagomato([ovale(q, q, 30)], .030, ol, .010, .022, x, y)


@insegna("gallipoli_il_candido_di_paola_fiorini")
def f():
    """Abbigliamento: il ramo di cotone coi batuffoli aperti, prima che qualcuno ne faccia una camicia."""
    strada((3.2, 1.45))
    ra, bi = pittura("marrone", .2), granuloso((.90, .89, .86), (.78, .77, .74), 30, .010, .95)
    tubo([(-1.44, .22, .040), (-.8, .36, .040), (0, .28, .040), (.8, .40, .040), (1.42, .30, .040)], .017, ra)
    r = random.Random(4)
    for k, (x, y) in enumerate(((-1.20, .42), (-.74, .24), (-.28, .46), (.20, .22), (.66, .48), (1.14, .32))):
        g = r.uniform(0, 90)
        for j in range(5):
            sagomato([goccia(0, 0, .250, .100, g + 72 * j)], .010, pittura("cacao", .1), .034 + .0004 * j + .0001 * k, .004, x, y)
        for j in range(4):
            t = math.radians(g + 30 + 90 * j)
            sagomato([ovale(.105, .100, 24)], .080, bi, .040 + .004 * j, .050, x + .080 * math.cos(t), y + .080 * math.sin(t))
    ma = liscio(col("petrolio"), .3, .5, .05)
    scritta("Il Candido", PLAYFAIR, -.420, -.190, .012, 1.94, .380, ma, d=.030, grasso=.008, smusso=.004)
    scritta("di Paola", PLAYBALL, 1.020, -.190, .012, .84, .300, liscio(col("carminio"), .3, .5, .05), d=.020, smusso=.003, grasso=.004)
    sul_muro("moda donna · uomo", JOSEFINO, 0, -.540, 1.80, .150, pittura("bordeaux", .05))


@insegna("gallipoli_mamamgi")
def f():
    """Trattoria: la gavetta d'alluminio del nonno, coi ganci chiusi e le ammaccature di trent'anni."""
    strada((3.2, 1.4))
    al = metallo("alluminio", .30, .5, .8)
    tubo([(-.52, .46, .050), (-.52, .600, .050), (.52, .600, .050), (.52, .46, .050)], .020, metallo("ferro", .3, .2, .2), morbido=False)
    a = rett(2.80, 1.06, .24)
    pannello(a, al, .060, .010, y=-.060, smusso=.020)
    z = pannello(rett(2.90, .80, .26), al, .060, .050, y=.060, smusso=.030)
    b = spostata(rett(2.66, .580, .19), 0, .060)
    sagomato([b, largo_(b, -.020)[::-1]], .006, al, z - .001, .003)
    for s in (-1, 1):
        sagomato([rett(.150, .360, .03)], .020, metallo("ottone", .25, .3, .4), z - .004, .006, s * .920, -.330)
        bullone(s * .920, -.230, z + .014, .022, metallo("ferro"))
        sagomato([rett(.090, .050, .01)], .020, metallo("ferro", .3), z + .010, .005, s * .920, -.440)
    piatta("MA MANGI!", RYE, 0, .150, z, 2.20, .300, pittura("bordeaux", .05))
    piatta("cucina salentina", OSWALD, 0, -.110, z, 1.26, .130, pittura("notte", .05), peso=600)


@insegna("gallipoli_yellow_scabece")
def f():
    """Pesce: il mastello di doghe della fiera, colmo di mollica allo zafferano, coi pescetti che spuntano."""
    strada((3.2, 1.55))
    r = random.Random(8)
    gi = granuloso((.92, .62, .06), (.76, .42, .02), 30, .012, .8)
    c = [(-1.30 + .065 * k, .17 + .20 * math.sin(math.pi * k / 40) ** .7 + r.uniform(0, .030)) for k in range(41)]
    sagomato([verso_su([(-1.30, .0), (1.30, .0)] + c[::-1])], .070, gi, .014, .024)
    ar = metallo("alluminio", .18, .2, .3)
    for k in range(9):
        x, g = -1.04 + .26 * k, r.uniform(55, 125)
        t = math.radians(g)
        y = .30 + .05 * math.sin(math.pi * k / 8)
        q = [(.20, 0), (.15, .038), (.04, .050), (-.10, .028), (-.19, .065), (-.17, 0), (-.19, -.065), (-.10, -.028), (.04, -.050), (.15, -.038)]
        sagomato([spostata(verso_su(curva(q, True, 5)), x, y + .08, g + 180)], .026, ar, .070 + .0007 * k, .010)
    le = vero("coated_pine_02", .9, 90, tinge=(.52, .33, .16), forza=.6)
    n = 15
    for k in range(n):
        u, v = -1 + 2 * k / n, -1 + 2 * (k + 1) / n
        sagomato([verso_su([(1.44 * u + .003, .20), (1.44 * v - .003, .20), (1.24 * v - .003, -.70), (1.24 * u + .003, -.70)])], .090, le, .040, .008)
    fe = metallo("ferro", .3, .4, .5)
    for y, w in ((.110, 2.85), (-.590, 2.54)):
        sagomato([rett(w, .080, .004)], .012, fe, .124, .004, 0, y)
        for s in (-1, 1):
            bullone(s * .2, y, .135, .014, fe)
    z = pannello(rett(2.36, .540, .02), pittura("giallo", .15), .012, .126, y=-.240, smusso=.003)
    piatta("SCAPECE GIALLA", ALFA, 0, -.170, z, 2.14, .230, pittura("bordeaux", .04))
    piatta("cucina salentina", OSWALD, 0, -.400, z, 1.26, .120, pittura("notte", .04), peso=600)


@insegna("gallipoli_maravija_paninodderia")
def f():
    """Paninoteca: il tramezzino a strati tagliato di netto, con lo stecchino, l'oliva e la bandierina."""
    strada((3.2, 1.6))
    pa, cr = granuloso((.93, .84, .66), (.84, .71, .50), 20, .006, .9), pittura("ocra", .1)
    def fetta(y, h, z, d):
        pannello(rett(2.90, h, .09), cr, d - .006, z, y=y, smusso=.012)
        return pannello(rett(2.84, h - .05, .07), pa, .010, z + d - .008, y=y, smusso=.004)
    fetta(-.560, .340, .010, .080)
    o = [(-1.46 + .0365 * k, -.330 + .030 * math.sin(k * .9)) for k in range(81)]
    sagomato([verso_su(o + [(x, y + .110) for x, y in o[::-1]])], .090, plastica("verde", .3, .5, .05), .014, .016)
    for k in range(6):
        sagomato([rett(.460, .090, .035)], .090, liscio((.70, .07, .04), .1, .9, .02), .010, .016, -1.20 + .48 * k, -.175)
    b = [(-1.44, -.110)] + [(-1.44 + .0576 * k, -.110 - (.100 if k % 10 == 5 else .050 if k % 5 == 0 else 0)) for k in range(1, 50)] + [(1.44, -.110), (1.44, .0), (-1.44, .0)]
    sagomato([verso_su(b)], .100, liscio(col("giallo"), .25, .6, .03), .012, .014)
    sagomato([rett(2.86, .080, .03)], .088, liscio((.86, .42, .38), .2, .7, .03), .010, .016, 0, .030)
    tubo([(-1.06, .40, .060), (-1.06, .76, .060)], .012, pittura("sabbia", .1), morbido=False)
    sagomato([ovale(.070, .090, 30)], .080, liscio(col("oliva"), .1, .9, .02), .024, .036, -1.06, .600)
    z = fetta(.270, .440, .012, .090)
    piatta("MARAVIGLIA", CHANGO, 0, .270, z, 2.50, .290, pittura("carminio", .03))
    piatta("PANINOTTERIA", CHANGO, 0, -.560, .0935, 2.10, .170, pittura("bosco", .03))
    scritta("cucina salentina", CHANGO, .290, .610, .012, 1.80, .140, liscio(col("bordeaux"), .3, .4, .05), d=.016)


@insegna("gallipoli_il_candido")
def f():
    """Abbigliamento: il cigno sull'acqua ferma, candido di nome e di fatto."""
    strada((3.2, 1.55))
    bi = liscio((.88, .87, .84), .35, .4, .05)
    a = verso_su(curva([(1.46, .36), (1.02, .20), (.35, .25), (-.35, .16), (-.72, .00), (-.78, .18), (-.72, .40), (-.84, .62), (-1.06, .68), (-1.24, .58), (-1.34, .46), (-1.18, .44), (-1.02, .46), (-.96, .34), (-1.06, .14), (-1.20, -.10), (-1.20, -.36), (-.9, -.58), (0, -.66), (.8, -.60), (1.24, -.28)], True, 8))
    z = pannello(a, bi, .080, .012, smusso=.030)
    sagomato([verso_su(curva([(-1.26, .58), (-1.32, .44), (-1.47, .36), (-1.38, .50)], True, 8))], .060, liscio(col("arancio"), .2, .7, .03), .050, .016)
    sagomato([ovale(.022, .022, 20)], .006, liscio((.02, .02, .02), .1, .9, 0), z - .001, .002, -1.140, .560)
    om = pittura((.66, .68, .72), .05)
    for k in range(3):
        sagomato([riga([(.40 + .12 * k + .30 * u, .12 - .075 * k + .10 * u * u) for u in [j / 12 for j in range(13)]], .012)], .0006, om, z, .0001)
    piatta("Il Candido", PARISIENNE, -.060, -.140, z, 1.90, .400, pittura("petrolio", .03), grasso=.010)
    piatta("moda donna · uomo", JOSEFINO, 0, -.470, z, 1.30, .115, pittura("petrolio", .03), peso=700)
    for k, c in enumerate(("petrolio", "azzurro")):
        y = -.640 - .060 * k
        sagomato([riga([(-1.46 + .0365 * j, y + .014 * math.sin(j * .5 + k)) for j in range(81)], .040)], .030, plastica(c, .15, .8, .03), .096 + .004 * k, .010)


@insegna("gallipoli_manna_cia")
def f():
    """Trattoria: la pirofila della parmigiana appena uscita dal forno, con la crosta e due foglie di basilico."""
    strada((3.2, 1.35))
    ce = liscio(col("carminio"), .1, 1., .05)
    for s in (-1, 1):
        sagomato([ovale(.210, .230, 50), ovale(.100, .120, 40)[::-1]], .050, ce, .030, .018, s * 1.260, 0)
    a = ovale(1.270, .600, 120, .62)
    pannello(a, ce, .070, .010, smusso=.020)
    sagomato([a, largo_(a, -.055)[::-1]], .030, ce, .076, .012)
    r = random.Random(2)
    cr = granuloso((.84, .50, .14), (.66, .26, .05), 14, .012, .5)
    z = pannello(largo_(a, -.050), cr, .012, .076, smusso=.003)
    for k in range(26):
        t, q = r.uniform(0, 6.28), r.uniform(.90, .96)
        sagomato([ovale(r.uniform(.03, .07), r.uniform(.02, .035), 16)], .004, liscio((.34, .10, .03) if k % 3 else (.62, .07, .03), .3, .5, .02), z - .0005 + .00005 * k, .001, 1.16 * q * math.cos(t), .50 * q * math.sin(t), r.uniform(0, 180))
    ba = liscio(col("verde"), .3, .5, .05)
    for k, g in enumerate((20, 95, 160)):
        sagomato([goccia(-.900, .220, .240, .130, g)], .014, ba, z + .003 + .004 * k, .004)
    piatta("Mamma Pia", OLEO, .060, .060, z, 1.70, .380, pittura("bordeaux", .03))
    piatta("cucina salentina", OLEO, .040, -.270, z, 1.20, .135, pittura("bosco", .03))


@insegna("gallipoli_la_lampara_pesce_lab")
def f():
    """Ristorante di pesce: la barca di notte con la lampara accesa a prua, e i pesci che vengono a vedere."""
    strada((3.2, 1.6))
    for j, (c, y0) in enumerate((("notte", -.16), ("petrolio", -.28))):
        o = [(-1.46 + .0365 * k, y0 + .028 * math.sin(k * .42 + 2 * j)) for k in range(81)]
        zm = pannello(verso_su([(-1.46, -.73), (1.46, -.73)] + o[::-1]), plastica(c, .2, .7, .05), .030, .010 + .060 * j, smusso=.008)
    sagomato([verso_su([(-1.20, -.29), (-1.10, -.29), (-.66, -.70), (-1.44, -.70)])], .001, pittura((.20, .46, .44), .03), zm, .0002)
    a = verso_su(curva([(-1.10, .30), (-.94, .24), (0, .15), (.9, .22), (1.44, .40), (1.34, .05), (1.12, -.22), (0, -.27), (-.74, -.22), (-.98, .02)], True, 8))
    z = pannello(a, pittura("bianco", .15, legno=True), .060, .044, smusso=.014)
    sagomato([riga([(-1.08, .295), (-.92, .245), (0, .155), (.9, .225), (1.42, .395)], .040)], .030, pittura("carminio", .1), z - .010, .006)
    piatta("La Lampara", LOBSTER, .170, .000, z, 1.66, .290, pittura("blu", .04))
    fe = metallo("ferro", .3, .2, .3)
    tubo([(-.86, .22, .060), (-.90, .62, .060), (-1.16, .66, .060), (-1.18, .52, .060)], .016, fe)
    sagomato([verso_su([(-.17, 0), (.17, 0), (.07, .14), (-.07, .14)])], .070, metallo("ottone", .2, .2, .3), .030, .020, -1.190, .380)
    sagomato([ovale(.115, .105, 40)], .060, acceso((1., .78, .36), 2.6), .034, .026, -1.190, .320)
    piatta("PESCE LAB", OSWALD, .300, -.420, zm, 1.10, .150, pittura("giallo", .03), peso=700, spazio=.05)
    piatta("cucina salentina", OSWALD, .300, -.620, zm, 1.20, .120, pittura("crema", .03), peso=600)
    ar = metallo("alluminio", .15, .1, .2)
    q = verso_su(curva([(.12, 0), (.08, .030), (0, .036), (-.07, .014), (-.12, .040), (-.105, 0), (-.12, -.040), (-.07, -.014), (0, -.036), (.08, -.030)], True, 5))
    for k, (x, y, g) in enumerate(((-.56, -.46, 165), (-.94, -.52, 120), (-1.24, -.62, 60), (-.52, -.63, 172), (-1.02, -.66, 100))):
        sagomato([spostata(q, x, y, g)], .010, ar, zm + .002 + .0005 * k, .003)


@insegna("gallipoli_f_k_bottega")
def f():
    """Regali: la parolaccia, per educazione, coi due fiori al posto delle lettere che non si possono dire."""
    strada((3.2, 1.55))
    ma = plastica("carminio", .25, .6, .05)
    scritta("F", TITAN, -1.130, .250, .012, None, .660, ma, d=.070, smusso=.012)
    scritta("K", TITAN, 1.110, .250, .012, None, .660, ma, d=.070, smusso=.012)
    for x, c, g in ((-.400, "giallo", 0), (.360, "fucsia", 18)):
        for k in range(6):
            sagomato([goccia(x + .03 * math.cos(math.radians(g + 60 * k)), .250 + .03 * math.sin(math.radians(g + 60 * k)), .330, .190, g + 60 * k)], .050, plastica(c, .25, .6, .05), .012 + .0008 * k, .018)
        tornito([(0, 0), (.095, 0), (.090, .030), (.050, .050), (0, .056)], plastica("arancio" if c == "giallo" else "crema", .25, .6, .03), x, .250, .055, "Z", 40)
    z = pannello(rett(2.90, .440, .22), plastica("blu", .25, .6, .06), .050, .012, y=-.420, smusso=.014)
    piatta("BOTTEGA", TITAN, -.560, -.420, z, 1.40, .250, pittura("crema", .03))
    piatta("idee regalo", TITAN, .780, -.420, z, 1.00, .150, pittura("giallo", .03))


@insegna("gallipoli_rosinerra")
def f():
    """Ristorante: la rosa quasi nera col gambo lungo tre metri, che con le spine sottolinea il nome."""
    strada((3.2, 1.45))
    ve = liscio((.030, .11, .035), .4, .4, .08)
    g = [(-1.06, .10), (-.90, -.26), (-.4, -.36), (.4, -.30), (1.0, -.36), (1.45, -.28)]
    tubo([(x, y, .040) for x, y in g], .024, ve)
    for x, y, s in ((-.66, -.335, 1), (-.20, -.355, -1), (.22, -.315, 1), (.62, -.315, -1), (1.02, -.36, 1), (1.28, -.325, -1)):
        sagomato([verso_su([(x - .045, y), (x + .045, y), (x + .035, y + s * .110)])], .020, ve, .030, .005)
    for x, y, a in ((-.50, -.37, 215), (1.12, -.34, 40)):
        sagomato([goccia(x + .13 * math.cos(math.radians(a)), y + .13 * math.sin(math.radians(a)), .330, .170, a + 180)], .016, ve, .034, .005)
    r = random.Random(3)
    for k in range(30):
        q = .340 * (1 - k / 30) ** .8
        t = 2.4 * k
        c = (.110 - .0016 * k, .006, .020) if k % 2 else (.055, .004, .014)
        sagomato([ovale(.170 * (1 - .6 * k / 30), .135 * (1 - .6 * k / 30), 26)], .020, liscio(c, .35, .5, .03), .030 + .0045 * k, .009, -1.060 + q * math.cos(t), .240 + q * math.sin(t), math.degrees(t) + 90)
    scritta("Rosinerra", PLAYBALL, .470, .100, .012, 1.86, .480, liscio((.10, .006, .020), .25, .6, .03), d=.034, grasso=.012, smusso=.005)
    sul_muro("cucina salentina", PLAYBALL, .300, -.560, 1.56, .180, pittura("bosco", .05), grasso=.006)


@insegna("gallipoli_xo_bis")
def f():
    """Abbigliamento: il nome scritto sulla sabbia: due legnetti fanno la X, un giro di conchiglie fa la O."""
    strada((3.2, 1.45))
    sa = granuloso((.86, .70, .44), (.72, .54, .30), 40, .008, .95)
    z = pannello(rotta(2.90, 1.26, .020, .07, 6), sa, .040, .010, smusso=.010)
    sc = pittura((.17, .085, .035), .06)
    le = vero("coated_pine_02", .5, tinge=(.40, .26, .14), forza=.6)
    for k, g in enumerate((52, -50)):
        sagomato([spostata(verso_su(curva([(-.37, -.030), (-.1, -.045), (.37, -.022), (.36, .024), (.05, .036), (-.36, .034)], True, 6)), -1.040, .140, g)], .040, le, z + .024 * k, .014)
    for k in range(14):
        t = 2 * math.pi * k / 14
        x, y = -.340 + .250 * math.cos(t), .100 + .260 * math.sin(t)
        c = ("crema", "salmone", "panna", "cipria")[k % 4]
        v = [(0, -.050)] + [(.070 * math.cos(u), .010 + .062 * math.sin(u) * (1 + .05 * (j % 2))) for j, u in enumerate([math.pi * (-.10 + 1.20 * j / 14) for j in range(15)])]
        sagomato([verso_su(v)], .022, liscio(col(c), .3, .5, .05), z + .0005 * (k % 3), .008, x, y, math.degrees(t) - 90)
    sagomato([rett(.200, .046, .02)], .030, le, z, .010, -.400, .490, -28)
    piatta("BIS", AMATIC, .760, .130, z, 1.20, .560, sc, grasso=.022, peso=700)
    piatta("moda donna · uomo", AMATIC, .050, -.440, z, 1.90, .190, sc, grasso=.008, peso=700)
    for s in (-1, 1):
        sagomato([riga([(-.10 + s * .018 + 0, -.20), (1.30, -.235 + s * .016)], .008)], .0006, sc, z, .0001)


@insegna("gallipoli_da_clala")
def f():
    """Trattoria: la tendina a quadretti della vetrina, infilata sul bastone d'ottone, col nome ricamato."""
    strada((3.2, 1.45))
    ot = metallo("ottone", .2, .2, .3)
    tubo([(-1.44, .58, .060), (1.44, .58, .060)], .024, ot, morbido=False)
    for s in (-1, 1):
        tornito([(0, -.02), (.040, 0), (.056, .035), (.040, .070), (0, .085)], ot, s * 1.400, .58, .020, "Z", 30)
    for k in range(13):
        sagomato([cerchio(.062, 30), cerchio(.046, 30)[::-1]], .014, ot, .052, .004, -1.260 + .210 * k, .545)
    n = 14
    g = [(-1.36, .49), (-1.36, -.52)]
    for k in range(n):
        g += [(-1.36 + 2.72 * (k + u) / n, -.52 - .090 * math.sin(math.pi * u)) for u in [j / 8 for j in range(1, 9)]]
    g = verso_su(g + [(1.36, .49)])
    z = pannello(g, stoffa("panna", .1, .05), .016, .030, smusso=.004)
    ro = pittura((.74, .30, .26), .05)
    for k in range(14):
        ritaglia([spostata(rett(.097, 1.4, 0), -1.263 + .1943 * k, 0)], g, ro, z, d=.0006)
    for k in range(6):
        ritaglia([spostata(rett(2.9, .097, 0), 0, .420 - .1943 * k)], g, pittura((.66, .16, .14), .05), z + .0005, d=.0006)
    zt = pannello(smerlata(2.10, .660, .05), stoffa("panna", .1, .03), .008, z + .003, y=-.030, smusso=.002)
    piatta("da Clala", PACIFICO, 0, .060, zt, 1.60, .380, pittura("carminio", .03))
    piatta("cucina salentina", PACIFICO, 0, -.240, zt, 1.06, .130, pittura("bosco", .03))


@insegna("gallipoli_we_grirr_braceria")
def f():
    """Braceria: il forchettone da brace col manico di legno, e la salsiccia già presa."""
    strada((3.2, 1.3))
    le, ac = vero("lacquered_cherry_wood", .9, forza=.5, luce=1.1), metallo("alluminio", .18, .2, .3)
    a = verso_su(curva([(-1.46, .10), (-1.40, .36), (-1.0, .40), (-.3, .34), (.28, .30), (.34, .10), (.28, -.10), (-.3, -.14), (-1.0, -.20), (-1.40, -.16)], True, 8))
    for s in (-1, 1):
        tubo([(.54, .10, .050), (.66, .10 + s * .12, .050), (.86, .10 + s * .17, .050), (1.46, .10 + s * .15, .050)], .026, ac)
    sagomato([rett(.34, .150, .02)], .050, ac, .024, .014, .440, .100)
    sagomato([rett(.110, .430, .02)], .100, metallo("ottone", .2, .2, .3), .010, .018, .270, .100)
    z = pannello(a, le, .090, .010, smusso=.030)
    sa = liscio((.40, .090, .035), .2, .7, .06)
    tubo([(1.06, -.34, .080), (1.00, -.10, .090), (1.04, .12, .090), (1.14, .34, .090), (1.10, .54, .080)], .105, sa)
    for y in (-.20, 0, .22, .42):
        sagomato([rett(.170, .018, .006)], .006, liscio((.05, .02, .012), .6, .1, 0), .186, .002, 1.045 + .09 * max(0, y), y, 24)
    bullone(-1.300, .110, z - .004, .030, metallo("ottone", .2))
    piatta("WE GRILL", RYE, -.500, .170, z, 1.36, .240, pittura("crema", .04))
    piatta("BRACERIA", RYE, -.500, -.050, z, 1.00, .115, pittura("giallo", .04))
    sul_muro("cucina salentina", RYE, -.400, -.430, 1.80, .190, pittura("bordeaux", .05))


@insegna("gallipoli_al_pescadore")
def f():
    """Ristorante: il sughero con la lenza avvolta, l'amo puntato e il piombo che penzola."""
    strada((3.2, 1.45))
    su = granuloso((.66, .44, .24), (.40, .24, .12), 26, .010, .9)
    b = []
    for s, v in ((1, [(1.44, .50), (1.20, .26), (1.20, -.26), (1.44, -.50)]), (-1, [(-1.44, -.50), (-1.20, -.26), (-1.20, .26), (-1.44, .50)])):
        b += v
    a = verso_su(raccorda([(x, y + .100) for x, y in b + [b[0]]], .07)[:-1])
    z = pannello(a, su, .070, .012, smusso=.016)
    fi = liscio((.30, .62, .66), .1, .9, 0)
    for k in range(8):
        for s in (-1, 1):
            y = .100 + s * (.225 - .012 * k)
            tubo([(-1.215, y * .9 + .01, .040), (-1.19, y, z + .006), (1.19, y + .006 * math.sin(k), z + .006), (1.215, y * .9 + .01, .040)], .0045, fi, morbido=False)
    fe = metallo("alluminio", .12, .1, .2)
    tubo([(1.00, -.110, z + .008), (1.06, -.34, .060), (1.00, -.52, .040)], .0055, fi)
    sagomato([goccia(1.000, -.580, .220, .100, 90)], .060, metallo("ferro", .35, .3, .3), .012, .024)
    tubo([(-1.06, .46, z + .020), (-.84, .46, z + .020), (-.72, .45, z + .020), (-.70, .385, z + .020), (-.78, .35, z + .020), (-.86, .38, z + .020)], .013, fe)
    sagomato([verso_su([(-.875, .365), (-.845, .395), (-.885, .425)])], .012, fe, z + .014, .002)
    piatta("Al Pescatore", LOBSTER, 0, .110, z, 1.90, .300, pittura("notte", .04))
    sul_muro("cucina salentina", LOBSTER, -.160, -.560, 1.50, .180, pittura("bordeaux", .05))


@insegna("gallipoli_ortoflutta")
def f():
    """Fruttivendolo: una banana lunga tre metri, matura al punto giusto, col suo bollino."""
    strada((3.2, 1.5))
    gi = liscio(tinta("#e3ac12"), .3, .5, .04)
    a = verso_su(curva([(-1.44, .42), (-1.30, .02), (-.90, -.38), (-.30, -.62), (.35, -.62), (.95, -.38), (1.30, .02), (1.40, .46), (1.45, .62), (1.32, .66), (1.20, .46), (.86, .18), (.35, .06), (-.30, .06), (-.85, .20), (-1.22, .44), (-1.38, .52)], True, 8))
    z = pannello(a, gi, .100, .012, smusso=.048)
    ma = liscio((.10, .055, .02), .6, .2, .05)
    ritaglia([spostata(rett(.5, .20, 0), 1.40, .66)], a, ma, z - .020, d=.024, bordo=.002)
    ritaglia([spostata(cerchio(.110, 30), -1.44, .46)], a, ma, z - .030, d=.034, bordo=.002)
    br = liscio((.42, .22, .04), .5, .3, .03)
    r = random.Random(9)
    for k in range(26):
        x = r.uniform(-1.15, 1.15)
        y = -.52 + .46 * (abs(x) / 1.2) ** 2 + r.uniform(-.01, .04)
        sagomato([ovale(r.uniform(.008, .026), r.uniform(.006, .012), 12)], .0006, br, z - .0002 + .00004 * k, .0001, x, y, 40 * x)
    piatta("ORTOFRUTTA", LILITA, -.080, -.240, z, 1.86, .300, pittura("bosco", .03))
    zb = pannello(ovale(.180, .130, 50), liscio(col("blu"), .1, .9, .02), .003, z + .0012, x=1.060, y=-.060, gradi=34, smusso=.001)
    piatta("BIO", LILITA, 1.060, -.060, zb, .22, .110, pittura("crema", .02), gradi=34)
    sul_muro("frutta · verdura", LILITA, 0, .350, 1.50, .190, pittura("bordeaux", .05))


@insegna("gallipoli_absorut")
def f():
    """Abbigliamento: la pochette di seta nel taschino, piegata a tre punte, e il taschino porta il nome."""
    strada((3.2, 1.5))
    for k, (x, g, c) in enumerate(((-.62, 14, "fucsia"), (.62, -14, "fucsia"), (0, 0, "fucsia"))):
        a = spostata(verso_su([(-.62, -.55), (.62, -.55), (.44, .10), (0, .44), (-.44, .10)]), x, .220, g)
        se = liscio(col(c), .25, .7, .03)
        z = pannello(a, se, .016, .014 + .020 * k, smusso=.006)
        sagomato([largo_(a, -.030), largo_(a, -.042)[::-1]], .0006, pittura("crema", .03), z, .0001)
    st = stoffa("notte", .12, .05)
    b = verso_su([(-1.44, .10), (1.44, .14), (1.40, -.68), (-1.40, -.68)])
    z = pannello(b, st, .040, .076, smusso=.010)
    zf = pannello(verso_su([(-1.46, -.12), (1.46, -.08), (1.46, .16), (-1.46, .12)]), st, .014, z, smusso=.006)
    cuciti(verso_su([(-1.43, -.10), (1.43, -.06), (1.43, .14), (-1.43, .10)]), pittura("azzurro", .05), zf + .001, .05, .004)
    piatta("ABSORUT", POIRET, 0, -.300, z, 2.30, .270, pittura("crema", .03), grasso=.020, spazio=.05)
    piatta("moda donna · uomo", JOSEFINO, 0, -.540, z, 1.50, .130, pittura("rosa", .03), peso=700)


@insegna("gallipoli_barbera_bottega_fernando")
def f():
    """Barbiere: la coramella di cuoio appesa al gancio, e il rasoio a mano appena affilato."""
    strada((3.2, 1.45))
    cu, ot = vero("brown_leather", .5, tinge=(.30, .13, .06), forza=.5), metallo("ottone", .2, .2, .3)
    sagomato([cerchio(.120, 40), cerchio(.085, 40)[::-1]], .024, ot, .030, .008, -1.350, .300)
    z = pannello(verso_su([(-1.22, .52), (1.16, .56), (1.16, .04), (-1.22, .08)]), cu, .040, .014, smusso=.010)
    sagomato([rett(.120, .480, .01)], .020, ot, z - .006, .006, -1.190, .300)
    sagomato([rett(.340, .300, .12)], .080, vero("dark_wood", .5, forza=.4, luce=1.4), .012, .030, 1.290, .300)
    for y in (.20, .40):
        bullone(1.080, y, z, .020, ot)
    piatta("BARBERA", SANCREEK, -.040, .300, z, 1.86, .320, pittura("crema", .04))
    ac = metallo("alluminio", .10, .1, .2)
    sagomato([verso_su([(-1.46, -.20), (-.44, -.20), (-.36, -.28), (-.36, -.46), (-.44, -.52), (-1.40, -.52), (-1.46, -.44)])], .016, ac, .050, .006)
    sagomato([riga([(-1.44, -.49), (-.42, -.49)], .010)], .0006, pittura("bianco", 0), .0662, .0001)
    h = pannello(verso_su(curva([(-.40, -.30), (0, -.20), (.7, -.19), (1.30, -.26), (1.46, -.42), (1.30, -.56), (.7, -.60), (0, -.58), (-.38, -.46)], True, 8)), liscio((.78, .70, .54), .15, .8, .05), .040, .046, smusso=.016)
    bullone(-.270, -.390, h - .002, .024, ot)
    piatta("BOTTEGA FERNANDO", SANCREEK, .540, -.340, h, 1.36, .135, pittura("bordeaux", .03))
    piatta("taglio · piega", SANCREEK, .540, -.490, h, .90, .100, pittura("notte", .03))


costruisci_tutte()
