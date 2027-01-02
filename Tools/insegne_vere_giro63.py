"""Le insegne di Maglie rifatte, seconda parte (sessantatreesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("maglie_gioie_samalcanda")
def f():
    """Regali: lo scrigno del mercante, col coperchio bombato, la serratura e le monete che traboccano."""
    strada((3.2, 1.3))
    le, fe, oro = vero("dark_wood", 1.1, tinge=(.34, .17, .07), forza=.5, luce=1.5), metallo("ottone", .3, .3, .4), metallo("oro", .2, .1, .2)
    r = random.Random(4)
    for k in range(64):
        x = r.uniform(-1.20, 1.20)
        sagomato([cerchio(.058, 26)], .012, oro, .030 + .0008 * k, .004, x, .050 + r.uniform(-.02, .07))
    for k in range(14):
        c = ("rosso", "verde", "blu", "viola")[k % 4]
        sagomato([poligono(6, .052)], .030, liscio(col(c), .04, 1., 0), .085 + .0005 * k, .014, -1.10 + .170 * k, .110 + .012 * (k % 3))
    sagomato([[(-1.42, .22), (1.42, .22), (1.34, .46), (1.05, .56), (-1.05, .56), (-1.34, .46)]], .060, le, .010, .020)
    z = pannello(rett(2.84, .620, .02), le, .110, .012, y=-.290, smusso=.012)
    for x in (-1.16, 1.16):
        scatola(.110, .630, .012, fe, x, -.290, z, .004)
        scatola(.110, .340, .012, fe, x, .380, .070, .004)
        for k in range(4):
            borchia(x, -.54 + .165 * k, z + .012, .018, oro)
    piatta("Gioie Samarcanda", BERK, 0, -.215, z, 2.00, .290, pittura("giallo", .05))
    piatta("idee regalo", BERK, 0, -.455, z, .90, .150, pittura("crema", .05))


@insegna("maglie_holus")
def f():
    """Trattoria: le ali del falco aperte da una parte all'altra, penna per penna, e il disco del sole."""
    strada((3.2, 1.35))
    cc = [liscio(col(c), .25, .6, .06) for c in ("blu", "petrolio", "carminio")]
    oro = metallo("oro", .25, .15, .25)
    for s in (-1, 1):
        for g, (n, r0, l, m_) in enumerate(((13, .34, 1.14, 0), (11, .30, .78, 1), (9, .26, .46, 2))):
            for k in range(n):
                t = k / (n - 1)
                x0, y0 = s * (.24 + .46 * (1 - t) * .5), .34 - .30 * t
                g_ = 2 - 46 * t
                l_ = l * (1 - .42 * t)
                b = [(0, -.045), (l_ - .045, -.045), (l_, 0), (l_ - .045, .045), (0, .045)]
                p = spostata(raccorda(b + [b[0]], .03)[:-1], x0, y0, g_ if s > 0 else 180 - g_)
                sagomato([verso_su(p)], .010, oro, .012 + .016 * g + .0009 * k, .003)
                q = spostata([(0, -.030), (l_ - .050, -.030), (l_ - .022, 0), (l_ - .050, .030), (0, .030)], x0, y0, g_ if s > 0 else 180 - g_)
                sagomato([verso_su(q)], .002, cc[m_] if k % 2 else cc[(m_ + 1) % 3], .0221 + .016 * g + .0009 * k, .0006)
    z = pannello(ovale(.640, .440, 90), oro, .020, .075, y=.040, smusso=.010)
    z = pannello(ovale(.595, .395, 90), liscio(col("carminio"), .12, .9, .04), .006, z - .002, y=.040, smusso=.003)
    piatta("HORUS", CINZEL, 0, .110, z, .96, .260, pittura("crema", .03), peso=900)
    piatta("cucina salentina", CINZEL, 0, -.120, z, .84, .090, pittura("giallo", .03), peso=900)


@insegna("maglie_whoreman")
def f():
    """Abbigliamento: lo smoking visto da vicino: i revers di raso, la camicia a pieghe e il farfallino."""
    strada((3.2, 1.35))
    a = rett(2.90, 1.24, .03)
    z = pannello(a, stoffa(tinta("#1c1c22"), .2, .05), .020, .010, smusso=.006)
    ritaglia([[(-.66, .70), (.66, .70), (.16, -.70), (-.16, -.70)]], a, stoffa("bianco", .2, .02), z, d=.002, bordo=-.004)
    for k in range(5):
        for s in (-1, 1):
            ritaglia([[(s * (.10 + .105 * k), .70), (s * (.10 + .105 * k) + .008, .70), (s * (.03 + .020 * k) + .008, -.70), (s * (.03 + .020 * k), -.70)]], a, pittura("grigio", .02), z + .0021, d=.0006, bordo=-.004)
    ra = liscio((.030, .030, .036), .12, .9, .02)
    for s in (-1, 1):
        sagomato([verso_su([(s * .620, .600), (s * 1.000, .600), (s * 1.060, .300), (s * .900, .260), (s * .960, .180), (s * .16, -.600), (s * .12, -.600)])], .016, ra, z + .003, .006)
    fa = liscio(col("carminio"), .25, .6, .03)
    for s in (-1, 1):
        sagomato([verso_su(curva([(s * .04, .440), (s * .22, .560), (s * .40, .575), (s * .42, .440), (s * .40, .305), (s * .22, .320)], True, 6))], .040, fa, z + .022, .018)
    sagomato([rett(.130, .150, .04)], .050, fa, z + .030, .018, 0, .440)
    zt = pannello(rett(2.64, .400, .02), liscio((.030, .030, .036), .12, .9, .02), .010, z + .030, y=-.200, smusso=.004)
    filetto(spostata(rett(2.64, .400, .02), 0, -.200), .018, .008, metallo("oro", .2, .1, .1), zt)
    piatta("Gentleman", PLAYBALL, 0, -.145, zt, 1.70, .270, pittura("crema", .02), grasso=.004)
    piatta("moda donna · uomo", JOSEFINO, 0, -.330, zt, 1.20, .090, pittura("ocra", .02), peso=700)


@insegna("maglie_la_dimora_della_pipa")
def f():
    """Tabacchi: la rastrelliera di noce con cinque pipe in piedi, una diversa dall'altra."""
    strada((3.2, 1.5))
    no = vero("smoked_walnut_veneer", 1.2, tinge=(.40, .22, .11), forza=.5, luce=1.4)
    sagomato([arcata(2.80, .860, .14)], .020, no, .010, .006, 0, .240)
    rad = [liscio(c, .15, .8, .05) for c in ((.28, .08, .03), (.16, .05, .025), (.42, .18, .06), (.10, .035, .02), (.50, .44, .34))]
    ne = liscio((.02, .02, .022), .1, .9, 0)
    for k in range(5):
        x = -1.08 + .540 * k
        sagomato([verso_su(curva([(x - .110, .175), (x - .125, .02), (x - .060, -.060), (x + .060, -.050), (x + .115, .02), (x + .105, .175)], True, 6)) if k % 2 == 0 else verso_su(raccorda([(x - .105, .180), (x - .090, -.050), (x + .090, -.050), (x + .105, .180), (x - .105, .180)], .035)[:-1])], .080, rad[k], .032, .030)
        sagomato([ovale(.088, .016, 24)], .030, ne, .070, .003, x, .172)
        tubo([(x + .075, -.005, .070), (x + .185, .070, .075), (x + .205, .260, .070)], .026, rad[k])
        tubo([(x + .205, .255, .070), (x + .200, .420, .060), (x + .165, .520, .056)], .017, ne)
        sagomato([rett(.060, .024, .008)], .060, metallo("oro", .2, .1, .1), .040, .006, x + .205, .255)
    z = pannello(rett(2.94, .480, .03), no, .110, .012, y=-.300, smusso=.014)
    piatta("La Dimora della Pipa", OLEO, 0, -.235, z, 2.56, .250, pittura("crema", .04))
    piatta("sali e tabacchi", OLEO, 0, -.440, z, 1.10, .125, pittura("ocra", .04))


@insegna("maglie_powar")
def f():
    """Cartoleria: la spina della corrente, coricata, col filo che fa il giro sotto il nome."""
    strada((3.2, 1.35))
    gi, ne = plastica("giallo", .25, .7, .06), liscio((.04, .04, .045), .4, .4, .05)
    a = verso_su(raccorda([(-1.02, -.18), (-.84, -.42), (1.02, -.46), (1.02, .58), (-.84, .54), (-1.02, .30), (-1.02, -.18)], .09)[:-1])
    z = pannello(a, gi, .110, .010, smusso=.034)
    for y in (.34, -.22):
        sagomato([rett(.420, .100, .045)], .060, metallo("ottone", .2, .15, .2), .036, .018, 1.220, y)
    sagomato([rett(.130, .940, .03)], .120, ne, .010, .020, 1.000, .060)
    for k in range(4):
        sagomato([rett(.044, .300 - .030 * k, .016)], .090, ne, .020, .014, -1.050 - .058 * k, .060)
    tubo([(-1.22, .060, .060), (-1.40, .030, .050), (-1.43, -.30, .040), (-1.22, -.560, .036), (-.4, -.590, .036), (.5, -.560, .036), (1.47, -.590, .036)], .030, ne)
    piatta("POWER", BLACKOPS, -.030, .160, z, 1.56, .370, ne, spazio=.02)
    piatta("cartoleria · scuola", POPPINS, -.030, -.200, z, 1.40, .150, pittura("carminio", .03), peso=700)


@insegna("maglie_salvadore_caputo_shoes")
def f():
    """Calzature: il calzascarpe di corno, lungo tre metri, con la cordicella per appenderlo."""
    strada((3.2, 1.25))
    a = verso_su(curva([(-1.44, .02), (-1.34, .22), (-.96, .34), (-.2, .40), (.8, .46), (1.28, .42), (1.46, .18), (1.47, -.08), (1.30, -.34), (.8, -.40), (-.2, -.34), (-.96, -.26), (-1.34, -.16)], True, 10))
    z = pannello(a, liscio((.42, .22, .085), .08, 1., .05), .050, .010, smusso=.030)
    r = random.Random(3)
    for k in range(9):
        y = -.28 + .075 * k
        p = [(x, y * (1 + .12 * x) + .03 * math.sin(x * 2 + k)) for x in [-1.3 + .1 * i for i in range(27)]]
        ritaglia([riga(p, .012 + .014 * r.random())], a, liscio(((.58, .36, .17), (.30, .14, .05))[k % 2], .08, 1., 0), z + .00005 * k, d=.0005, bordo=-.05)
    sagomato([cerchio(.062, 30), cerchio(.036, 24)[::-1]], .012, metallo("ottone", .2, .1, .2), z, .004, -1.270, .030)
    tubo([(-1.270, .030, z + .018), (-1.36, .28, z), (-1.44, .50, .030), (-1.30, .56, .030), (-1.20, .36, z), (-1.262, .050, z + .018)], .012, corda_())
    piatta("Salvadore Caputo", PLAYBALL, .170, .130, z + .001, 2.20, .290, pittura("crema", .03), grasso=.004)
    piatta("SHOES · scarpe e borse", JOSEFINO, .220, -.165, z + .001, 1.60, .130, pittura("crema", .03), peso=700)


@insegna("maglie_orazio_75")
def f():
    """Bar: il rotolo del poeta latino, aperto sui due bastoni, scritto in capitali rosse."""
    strada((3.2, 1.45))
    pa = granuloso((.82, .68, .42), (.70, .54, .28), 26, .002, .8)
    xs = [-1.18 + 2.36 * k / 40 for k in range(41)]
    a = [(x, -.52 + .012 * math.sin(x * 5)) for x in xs] + [(x, .52 + .012 * math.sin(x * 4 + 1)) for x in xs[::-1]]
    z = pannello(a, pa, .012, .030, smusso=.003)
    le, oro = vero("dark_wood", .4), metallo("ottone", .2, .15, .2)
    for s in (-1, 1):
        tornito([(0, -.540), (.100, -.540), (.112, -.520), (.112, .520), (.100, .540), (0, .540)], pa, s * 1.240, 0, .100, "Y", 40)
        for t in (-1, 1):
            tornito([(0, 0), (.036, .0), (.036, .05 * t), (.052, .07 * t), (.052, .09 * t), (.030, .11 * t), (.034, .13 * t), (0, .155 * t)], oro, s * 1.240, t * .535, .100, "Y", 30)
    piatta("ORAZIO", CINZEL, -.300, .160, z, 1.30, .330, pittura("carminio", .05), peso=900)
    piatta("LXXV", CINZEL, .740, .160, z, .56, .330, pittura("notte", .05), peso=900)
    for y in (.400, -.085):
        sagomato([rett(1.94, .007, .001)], .0006, pittura("carminio", .1), z, .0001, 0, y)
    piatta("caffè · cornetti · pasticciotti", CINZEL, 0, -.235, z, 1.90, .125, pittura("notte", .05), peso=900)
    piatta("orazio 75", CAVEAT, .680, -.415, z, .50, .100, pittura("carminio", .05), peso=700)


@insegna("maglie_visionoddica_cillo")
def f():
    """Ottica: cillu, le ciglia: un occhio largo quanto il muro, con le ciglia lunghe e il nome al posto dell'iride."""
    strada((3.2, 1.6))
    ner = liscio((.030, .025, .035), .25, .6, .03)
    su = [(-1.30 + 2.60 * k / 40, -.13 + .56 * math.sin(math.pi * k / 40) ** .8) for k in range(41)]
    giu = [(-1.30 + 2.60 * k / 40, -.13 - .46 * math.sin(math.pi * k / 40) ** .8) for k in range(41)]
    for k in range(13):
        i = 2 + 3 * k
        x, y = su[i]
        u = (k - 6) / 6
        l = .30 - .07 * abs(u)
        p = curva([(x - .034, y - .02), (x + u * l * .45 - .020, y + l * .62), (x + u * l * .85 + .03 * u, y + l * 1.0), (x + u * l * .45 + .030, y + l * .50), (x + .034, y - .02)], True, 5)
        sagomato([verso_su(p)], .020, ner, .012 + .0004 * k, .006)
    a = verso_su(su + giu[::-1][1:-1])
    sagomato([largo_(a, .035)], .030, ner, .014, .010)
    z = pannello(a, liscio(col("bianco"), .12, .9, .02), .010, .040, smusso=.004)
    ritaglia([spostata(cerchio(.500, 90), 0, -.130)], a, liscio(col("petrolio"), .1, 1., .02), z, d=.003, bordo=-.004)
    for k in range(40):
        t = math.pi * k / 20
        ritaglia([[(.40 * math.cos(t - .016), -.13 + .40 * math.sin(t - .016)), (.49 * math.cos(t), -.13 + .49 * math.sin(t)), (.40 * math.cos(t + .016), -.13 + .40 * math.sin(t + .016))]], a, liscio(col("acqua"), .1, 1., 0), z + .0031, d=.0005, bordo=-.006)
    ritaglia([spostata(cerchio(.400, 90), 0, -.130)], a, ner, z + .0037, d=.0008, bordo=-.006)
    piatta("CILLU", JOSEFINO, 0, -.120, z + .0046, .66, .240, pittura("bianco", .02), peso=700)
    sagomato([ovale(.050, .034, 24)], .001, pittura("bianco", 0), z + .0046, .0002, .130, .120, 30)
    for s, t in ((-1, "Visione"), (1, "Ottica")):
        piatta(t, JOSEFINO, s * .820, -.070, z + .001, .58, .160, pittura("notte", .03), peso=700)
    piatta("occhiali", JOSEFINO, -.800, -.255, z + .001, .44, .100, pittura("petrolio", .03), peso=700)
    piatta("lenti", JOSEFINO, .800, -.255, z + .001, .28, .100, pittura("petrolio", .03), peso=700)


@insegna("maglie_focacceria_capudo")
def f():
    """Focacceria: la teglia di ferro nero tagliata a quadrati, e ne manca già uno."""
    strada((3.2, 1.45))
    fe = metallo("ferro", .45, .5, .6)
    sagomato([rett(2.92, 1.24, .09)], .012, fe, .010, .003)
    sagomato([rett(2.92, 1.24, .09), rett(2.78, 1.10, .05)[::-1]], .070, fe, .010, .012)
    fo = granuloso((.78, .50, .18), (.56, .28, .08), 14, .006, .5)
    ro, ol = liscio(col("rosso"), .1, .9, .02), liscio((.05, .05, .02), .1, .9, 0)
    r = random.Random(7)
    for i in range(6):
        for j in range(3):
            x, y = -1.125 + .450 * i, -.355 + .355 * j
            if i == 5 and j == 0:
                for k in range(8):
                    sagomato([cerchio(r.uniform(.006, .014), 8)], .008, fo, .0222, .002, x + r.uniform(-.15, .15), y + r.uniform(-.1, .1))
                continue
            sagomato([rett(.432, .338, .030)], .046 + .0006 * ((i + j) % 2), fo, .022, .014, x, y)
            if j == 0 or i in (0, 5) and j != 1:
                for k in range(3):
                    u, v = x + r.uniform(-.14, .14), y + r.uniform(-.1, .1)
                    sagomato([cerchio(.040, 20)], .014, ro if k < 2 else ol, .0675 + .0004 * k, .006, u, v)
    zt = pannello(rett(2.20, .560, .02), pittura("crema", .1), .006, .070, y=.190, smusso=.001)
    filetto(spostata(rett(2.20, .560, .02), 0, .190), .024, .008, pittura("carminio", .05), zt)
    piatta("FOCACCERIA", ALFA, 0, .330, zt, 1.60, .150, pittura("bosco", .05))
    piatta("Capudo", ALFA, 0, .110, zt, 1.50, .250, pittura("carminio", .05))
    zb = pannello(rett(1.60, .180, .02), pittura("carminio", .1), .006, .0835, y=-.360, smusso=.001)
    piatta("pane · friselle · pizzi", ALFA, 0, -.360, zb, 1.44, .115, pittura("crema", .05))


@insegna("maglie_prind_co")
def f():
    """Stampe: la stampante che ha appena cacciato fuori il foglio, con le quattro strisce d'inchiostro."""
    strada((3.2, 1.55))
    gr, sc = plastica(tinta("#cfd2d2"), .35, .5, .08), plastica(tinta("#3b4046"), .35, .5, .08)
    sagomato([rett(2.30, .30, .05)], .070, sc, .010, .014, 0, .560)
    z = pannello(rett(2.90, .420, .10), gr, .120, .012, y=.300, smusso=.026)
    sagomato([rett(2.50, .060, .03)], .004, liscio((.015, .015, .018), .6, .1, 0), z, .001, 0, .150)
    for k, c in enumerate(("azzurro", "fucsia", "giallo", "nero")):
        sagomato([cerchio(.040, 24)], .010, liscio(col(c), .1, .9, 0), z, .004, .90 + .110 * k, .360)
    piatta("stampe · fototessere", POPPINS, -.300, .345, z, 1.70, .140, pittura("nero", .03), peso=700)
    zp = pannello(rett(2.34, .820, .004), pittura("bianco", .04), .004, z + .006, y=-.260, smusso=.0006)
    for k, (c, d_) in enumerate((("azzurro", .018), ("fucsia", .006), ("giallo", -.006))):
        piatta("PRINT&CO", ARCHIVO, d_, -.180 + d_ * .7, zp + .0006 * k, 2.06, .360, pittura(c, .02))
    piatta("PRINT&CO", ARCHIVO, 0, -.180, zp + .0024, 2.06, .360, pittura("nero", .03))
    for k, c in enumerate(("azzurro", "fucsia", "giallo", "nero", "arancio", "verde", "viola")):
        scatola(.290, .100, .0008, pittura(c, .03), -.90 + .300 * k, -.530, zp, 0)


@insegna("maglie_leopaldi")
def f():
    """Bar: il manto del leopardo, macchia per macchia, e la coda che se ne va a destra."""
    strada((3.2, 1.4))
    ma = stoffa(tinta("#d99a3c"), .15, .08)
    a = verso_su(curva([(-1.40, .10), (-1.30, .48), (-.7, .58), (.4, .56), (1.02, .46), (1.16, .05), (1.00, -.44), (.3, -.56), (-.7, -.58), (-1.28, -.48)], True, 10))
    tubo([(1.05, -.10, .034), (1.30, -.28, .034), (1.42, .02, .034), (1.30, .32, .034), (1.40, .54, .034)], .046, ma)
    tubo([(1.345, .46, .036), (1.40, .54, .036), (1.44, .58, .036)], .052, stoffa("cacao", .15, .05))
    z = pannello(a, ma, .040, .010, smusso=.020)
    r = random.Random(9)
    fatti = []
    sc, me = pittura((.055, .025, .012), .05), pittura((.42, .19, .05), .05)
    for _ in range(4000):
        x, y, q = r.uniform(-1.3, 1.05), r.uniform(-.52, .52), r.uniform(.050, .078)
        if abs(x + .12) < 1.04 and abs(y - .02) < .33 or any((x - u) ** 2 + (y - v) ** 2 < (q + w + .018) ** 2 for u, v, w in fatti):
            continue
        fatti.append((x, y, q))
        ritaglia([spostata(ovale(q * .62, q * .55, 18), x, y)], a, me, z, d=.0005, bordo=-.024)
        n, t0 = r.choice((3, 4)), r.uniform(0, 6)
        for k in range(n):
            t = t0 + 2 * math.pi * k / n
            ritaglia([spostata(ovale(q * .52, q * .27, 14), x + q * .78 * math.cos(t), y + q * .78 * math.sin(t), math.degrees(t) + 90)], a, sc, z + .0006 + .0001 * k, d=.0005, bordo=-.024)
    piatta("Leopaldi", LILITA, -.120, .100, z + .001, 1.90, .360, sc)
    piatta("caffè · cornetti · pasticciotti", LILITA, -.120, -.185, z + .001, 1.84, .140, pittura("carminio", .03))


@insegna("maglie_pede_1979")
def f():
    """Calzature: l'impronta di un piede nudo, come quella bagnata vicino alla piscina."""
    strada((3.2, 1.35))
    m_ = liscio(col("blu"), .12, .9, .03)
    a = verso_su(curva([(-1.44, .02), (-1.32, .34), (-.98, .40), (-.5, .30), (.1, .32), (.62, .50), (1.00, .46), (1.08, .02), (.92, -.40), (.5, -.50), (-.2, -.40), (-.9, -.38), (-1.32, -.30)], True, 10))
    z = pannello(a, m_, .030, .010, smusso=.012)
    for x, y, q, p, g in ((1.225, .400, .170, .125, 12), (1.290, .165, .105, .078, 4), (1.265, -.010, .092, .070, -6), (1.205, -.175, .083, .065, -16), (1.110, -.335, .076, .062, -30)):
        sagomato([ovale(q, p, 40)], .030, m_, .010, .012, x, y, g)
    piatta("Pede", FREDOKA, -.620, .010, z, 1.14, .430, pittura("crema", .03), peso=700)
    piatta("1979", FREDOKA, .470, .120, z, .86, .330, pittura("giallo", .03), peso=700)
    piatta("scarpe · borse", FREDOKA, .440, -.215, z, .90, .145, pittura("crema", .03), peso=600)


@insegna("maglie_l_uomo_hairdlesser_toto")
def f():
    """Barbiere: la poltrona no, il boccettone di brillantina sì: etichetta verde, tappo d'ottone, coricato."""
    strada((3.2, 1.25))
    ve = liscio((.06, .20, .11), .04, 1., .03)
    a = verso_su(raccorda([(-1.46, -.46), (.72, -.46), (.96, -.20), (1.10, -.18), (1.10, .24), (.96, .26), (.72, .52), (-1.46, .52), (-1.46, -.46)], .08)[:-1])
    z = pannello(a, ve, .070, .010, smusso=.034)
    sagomato([rett(.330, .520, .03)], .090, metallo("ottone", .2, .15, .25), .010, .018, 1.290, .030)
    for k in range(7):
        scatola(.014, .500, .006, metallo("ottone", .3, .2, .4), 1.180 + .037 * k, .030, .098, .003)
    zt = pannello(rett(1.90, .760, .04), pittura("crema", .12), .004, z - .001, x=-.400, y=.030, smusso=.001)
    b = spostata(rett(1.90, .760, .04), -.400, .030)
    filetto(b, .026, .012, pittura("bosco", .05), zt)
    filetto(b, .048, .004, pittura("carminio", .05), zt)
    piatta("L'Uomo", LOBSTER, -.400, .205, zt, 1.00, .250, pittura("carminio", .04))
    piatta("HAIRDRESSER", LIMELIGHT, -.400, -.055, zt, 1.62, .180, pittura("bosco", .04))
    piatta("taglio · piega", LOBSTER, -.400, -.245, zt, .86, .125, pittura("carminio", .04))


@insegna("maglie_prondo_bio")
def f():
    """Market: il baccello di piselli aperto, e ogni pisello è una lettera."""
    strada((3.2, 1.4))
    ve, ch = liscio(col("verde"), .3, .6, .06), liscio(tuple(min(1, v * 1.5) for v in col("bosco")), .35, .5, .05)
    a = verso_su(curva([(-1.44, .30), (-1.0, .02), (-.4, -.14), (.4, -.14), (1.0, .02), (1.40, .32), (1.18, .48), (.5, .60), (-.5, .60), (-1.14, .48)], True, 10))
    sagomato([a], .030, ch, .010, .012)
    tubo([(1.34, .32, .036), (1.42, .44, .036), (1.47, .58, .036)], .024, ch)
    for k, l in enumerate("PRONTO"):
        x = -.875 + .350 * k
        y = .250 - .050 * (1 - abs(k - 2.5) / 2.5)
        tornito([(0, 0), (.160, .006), (.184, .040), (.178, .080), (.150, .112), (.100, .126), (0, .130)], liscio((.42, .62, .12), .2, .8, .02), x, y, .030, "Z", 50)
        piatta(l, TITAN, x, y, .1605, None, .190, pittura("crema", .02))
    sagomato([verso_su(curva([(-1.44, .28), (-1.0, .05), (-.4, -.07), (.4, -.07), (1.0, .05), (1.40, .30), (1.10, -.20), (.5, -.40), (-.5, -.40), (-1.10, -.20)], True, 10))], .070, ve, .060, .026)
    piatta("BIO", TITAN, -.560, -.240, .1306, .60, .190, pittura("giallo", .03))
    piatta("alimentari · casa", TITAN, .330, -.240, .1306, 1.00, .120, pittura("crema", .03))


@insegna("maglie_i_feudi_di_magrie")
def f():
    """Trattoria: il gonfalone del feudo, mezzo rosso e mezzo oro, appeso all'asta con le punte sotto."""
    strada((3.2, 1.6))
    oro = metallo("ottone", .25, .15, .3)
    tubo([(-1.46, .640, .060), (1.46, .640, .060)], .026, vero("dark_wood", .4), morbido=False)
    for s in (-1, 1):
        tornito([(0, 0)] + [(.050, .01), (.055, .035), (.030, .060), (0, .09)], oro, s * 1.455, .640, .060, "Z", 30)
    n = 7
    p = [(-1.36, .600)] + [q for k in range(n) for q in ((-1.36 + 2.72 * k / n, -.420), (-1.36 + 2.72 * (k + .5) / n, -.690))] + [(1.36, -.420), (1.36, .600)]
    a = verso_su(p)
    z = pannello(a, stoffa("carminio", .2, .08), .012, .030, smusso=.003)
    for k in range(n):
        if k % 2:
            ritaglia([spostata(rett(2.72 / n, 2, .001), -1.36 + 2.72 * (k + .5) / n, 0)], a, stoffa("ocra", .2, .08), z + .00001 * k, d=.0012, bordo=-.004)
    for k in range(9):
        sagomato([rett(.080, .110, .01)], .012, stoffa("carminio", .2, .05), .080, .003, -1.24 + .310 * k, .630)
    zt = pannello(rett(2.20, .560, .02), stoffa("crema", .25, .05), .006, z + .003, y=.120, smusso=.001)
    filetto(spostata(rett(2.20, .560, .02), 0, .120), .024, .010, pittura("carminio", .05), zt)
    piatta("I Feudi di Maglie", GOTICO, 0, .180, zt, 1.96, .300, pittura("bordeaux", .04))
    piatta("cucina salentina", GOTICO, 0, -.070, zt, 1.10, .130, pittura("bosco", .04))


@insegna("maglie_marden")
def f():
    """Abbigliamento: l'etichetta cucita dentro la maglia, coi simboli del lavaggio."""
    strada((3.2, 1.3))
    a = rett(2.90, 1.14, .012)
    sagomato([rett(2.96, 1.20, .03)], .006, stoffa("petrolio", .1, .05), .010, .002)
    z = pannello(a, stoffa("bianco", .3, .05), .006, .0162, smusso=.001)
    for s in (-1, 1):
        cuciti([(s * 1.400, -.52), (s * 1.400, .52)], pittura("petrolio", .03), z, .050, .005)
    n = pittura("nero", .03)
    piatta("MARDEN", MONT, 0, .255, z, 2.10, .340, n, peso=900, spazio=.05)
    piatta("moda donna · uomo", MONT, 0, -.010, z, 1.40, .120, pittura("carminio", .03), peso=700)
    y = -.320
    t = .014
    def li(p):
        sagomato([riga(p, t)], .0006, n, z, .0001)
    x = -.92
    li([(x - .15, y + .09), (x - .11, y - .11), (x + .11, y - .11), (x + .15, y + .09)])
    li([(x - .14, y + .05), (x - .07, y + .025), (x, y + .05), (x + .07, y + .025), (x + .14, y + .05)])
    piatta("30", MONT, x, y - .035, z, None, .070, n, peso=800)
    x = -.46
    li([(x, y + .12), (x + .14, y - .11), (x - .14, y - .11), (x, y + .12), (x + .01, y + .10)])
    x = 0
    li([(x - .12, y - .12), (x + .12, y - .12), (x + .12, y + .12), (x - .12, y + .12), (x - .12, y - .127)])
    sagomato(anello(.098, .098, t, 40), .0006, n, z + .0007, .0001, x, y)
    sagomato([cerchio(.018, 14)], .0006, n, z + .0007, .0001, x, y)
    x = .46
    li([(x - .16, y - .10), (x + .15, y - .10), (x + .11, y + .07), (x - .03, y + .07)])
    li([(x - .16, y - .10), (x - .10, y - .005), (x + .125, y - .005)])
    sagomato([cerchio(.015, 14)], .0006, n, z + .0007, .0001, x + .01, y - .053)
    x = .92
    sagomato(anello(.120, .120, t, 40), .0006, n, z, .0001, x, y)
    piatta("P", MONT, x, y, z, None, .120, n, peso=800)


@insegna("maglie_accodo")
def f():
    """Bar: sei tazzine in fila indiana, ognuna col manico della vicina: si accodano anche loro."""
    strada((3.2, 1.35))
    cc = ("rosso", "giallo", "petrolio", "arancio", "blu", "verde")
    po = liscio(col("bianco"), .06, 1., .03)
    for k, l in enumerate("ACCODO"):
        x = -1.215 + .472 * k
        tubo([(x + .165, .270, .060), (x + .270, .250, .060), (x + .262, .100, .060), (x + .140, .050, .060)], .022, liscio(col(cc[k]), .08, 1., .03))
        sagomato([verso_su(raccorda([(x - .200, .340), (x - .175, .060), (x - .090, -.060), (x + .090, -.060), (x + .175, .060), (x + .200, .340), (x - .200, .340)], .05)[:-1])], .080, liscio(col(cc[k]), .08, 1., .03), .012, .026)
        sagomato([ovale(.190, .024, 30)], .060, liscio((.16, .07, .03), .1, .9, 0), .030, .004, x, .345)
        sagomato([ovale(.235, .030, 40)], .100, po, .012, .012, x, -.080)
        piatta(l, CHANGO, x, .140, .0925, None, .200, pittura("crema" if cc[k] != "giallo" else "bordeaux", .02))
        if k % 2 == 0:
            tubo([(x - .03, .40, .03), (x + .03, .46, .03), (x - .03, .53, .03), (x + .02, .60, .03)], .010, po)
    z = pannello(rett(2.90, .300, .02), vero("lacquered_cherry_wood", 1.2, forza=.5), .100, .010, y=-.300, smusso=.010)
    piatta("caffè · cornetti · pasticciotti", CHANGO, 0, -.300, z, 2.50, .150, pittura("crema", .03))


@insegna("maglie_la_cascima")
def f():
    """Trattoria: il portone rosso del fienile, con le croci bianche e la rotaia di ferro."""
    strada((3.2, 1.55))
    ro, bi = pittura("carminio", .25, legno=True), pittura("crema", .2, legno=True)
    fe = metallo("ferro", .4, .3, .4)
    scatola(2.96, .060, .030, fe, 0, .660, .030, .006)
    for s in (-1, 1):
        for k in range(8):
            scatola(.166, 1.200, .030, ro, s * (.100 + .178 * k), -.010, .012, .006)
        for x in (.35, 1.10):
            scatola(.060, .200, .020, fe, s * x, .600, .062, .005)
            tornito([(0, 0), (.065, 0), (.070, .010), (.065, .030), (0, .034)], fe, s * x, .690, .058, "Z", 30)
        for y in (.520, -.540):
            scatola(1.400, .110, .020, bi, s * .720, y, .0425, .005)
        for x in (.075, 1.365):
            scatola(.110, 1.160, .020, bi, s * x, -.010, .0422, .005)
        l = math.hypot(1.18, .95)
        for q in (-1, 1):
            scatola(l, .100, .018, bi, s * .720, -.010, .0415 + .0012 * q, .004, gradi=q * math.degrees(math.atan2(.95, 1.18)))
    z = pannello(rett(2.30, .600, .03), pittura("crema", .12, legno=True), .024, .068, smusso=.005)
    filetto(rett(2.30, .600, .03), .028, .010, pittura("carminio", .1), z)
    piatta("La Cascina", RYE, 0, .080, z, 1.90, .290, pittura("carminio", .05))
    piatta("cucina salentina", RYE, 0, -.185, z, 1.20, .125, pittura("cacao", .05))


@insegna("maglie_puzzobio_sport")
def f():
    """Sport: le corsie della piscina viste dall'alto, coi galleggianti rossi e bianchi."""
    strada((3.2, 1.4))
    a = rett(2.92, 1.24, .05)
    sagomato([a], .030, liscio(col("bianco"), .15, .8, .05), .010, .008)
    b = rett(2.80, 1.12, .03)
    z = pannello(b, liscio(tinta("#39a9c9"), .05, 1., .02), .003, .0405, smusso=.0005)
    for y in (.37, 0, -.37):
        for s in (-1, 1):
            pass
        sagomato([rett(2.40, .040, .001)], .0006, pittura(tinta("#1f6f94"), .02), z, .0001, 0, y)
    r = random.Random(3)
    for k in range(60):
        x, y = r.uniform(-1.3, 1.2), r.uniform(-.52, .52)
        sagomato([riga([(x, y), (x + .05, y + .012), (x + .10, y)], .006)], .0005, pittura("menta", .02), z + .0008 + .00001 * k, .0001)
    for y in (.300, -.300):
        for k in range(46):
            c = "rosso" if k < 5 or k > 40 or (k // 3) % 2 else "bianco"
            tornito([(0, -.026), (.026, -.022), (.034, 0), (.026, .022), (0, .026)], plastica(c), -1.350 + .060 * k, y, z + .016, "X", 14)
    piatta("POZZOBIO", RACING, 0, .030, z + .002, 2.40, .360, pittura("bianco", .02))
    piatta("SPORT", RACING, -.0, .425, z + .002, 1.00, .175, pittura("giallo", .02), spazio=.06)
    piatta("articoli sportivi", RACING, 0, -.430, z + .002, 1.40, .140, pittura("bianco", .02))


@insegna("maglie_sciuscie")
def f():
    """Abbigliamento: la cassetta dello sciuscià, col poggiapiede sopra, le spazzole e il lucido."""
    strada((3.2, 1.5))
    le, le2 = vero("wood_table_worn", 1., tinge=(.50, .29, .13), forza=.6, luce=1.4), vero("wood_table_worn", 1., tinge=(.36, .19, .08), forza=.6, luce=1.3)
    sagomato([verso_su(raccorda([(-.30, .24), (-.17, .46), (.17, .46), (.30, .24), (-.30, .24)], .02)[:-1])], .070, le2, .014, .010)
    sagomato([verso_su(curva([(-.50, .60), (-.44, .68), (.10, .67), (.46, .69), (.54, .59), (.40, .50), (0, .53), (-.38, .50)], True, 6))], .090, le, .010, .020)
    sagomato([rett(.62, .100, .04)], .050, le, .030, .016, -.960, .370)
    for k in range(30):
        tubo([(-1.25 + .020 * k, .325, .055), (-1.255 + .0205 * k, .235, .055)], .010, liscio((.05, .035, .025), .8, .1, 0), morbido=False)
    sagomato([rett(.400, .160, .03)], .070, liscio(col("carminio"), .2, .8, .08), .020, .014, .960, .305)
    sagomato([rett(.420, .060, .02)], .080, metallo("ottone", .2, .15, .25), .018, .012, .960, .395)
    z = pannello(rett(2.90, .860, .03), le, .100, .010, y=-.210, smusso=.014)
    for s in (-1, 1):
        for y in (.13, -.55):
            borchia(s * 1.38, y, z, .020, metallo("ottone", .25, .2, .3))
    piatta("Sciuscià", YESTER, 0, -.110, z, 2.10, .420, pittura("crema", .05))
    piatta("moda donna · uomo", JOSEFINO, 0, -.490, z, 1.56, .135, pittura("giallo", .05), peso=700)


@insegna("maglie_l_allegra_scotdona")
def f():
    """Trattoria: il campanaccio di bronzo della scottona, col collare di cuoio e il batacchio."""
    strada((3.2, 1.6))
    cu, br = vero("brown_leather", .9, tinge=(.32, .14, .055), forza=.5, luce=1.5), metallo("bronzo", .32, .3, .5)
    a = rett(2.94, .250, .10)
    z = pannello(a, cu, .034, .012, y=.570, smusso=.010)
    b = largo_(spostata(a, 0, .570), -.030)
    cuciti(b + [b[0]], pittura("crema", .04), z, .045, .0035)
    for s in (-1, 1):
        for k in range(3):
            figura_("daisy", s * (.74 + .250 * k), .570, z, .180, pittura("crema" if k % 2 else "giallo", .05))
    sagomato([rett(.560, .220, .08), rett(.400, .120, .04)[::-1]], .050, br, z - .004, .014, 0, .480)
    sagomato([ovale(.120, .100, 30)], .060, metallo("ferro", .4, .2, .3), .030, .030, 0, -.650)
    c = verso_su(curva([(-.80, .36), (0, .42), (.80, .36), (.98, .10), (1.08, -.30), (1.20, -.56), (0, -.62), (-1.20, -.56), (-1.08, -.30), (-.98, .10)], True, 8))
    zc = pannello(c, br, .090, .052, smusso=.040)
    piatta("L'Allegra", LOBSTER, 0, .195, zc, 1.10, .230, pittura("bordeaux", .04))
    piatta("Scottona", LOBSTER, 0, -.110, zc, 1.66, .340, pittura("bordeaux", .04))
    piatta("cucina salentina", LOBSTER, 0, -.420, zc, 1.34, .150, pittura((.06, .03, .015), .04))


@insegna("maglie_monia_hair_desugn")
def f():
    """Parrucchiera: la treccia castana, tre ciocche che si accavallano, chiusa col nastro."""
    strada((3.2, 1.4))
    toni = [liscio(c, .3, .7, .03) for c in ((.30, .13, .05), (.40, .19, .075), (.24, .10, .04))]
    fi = [liscio(c, .35, .7, 0) for c in ((.16, .06, .025), (.56, .30, .13))]
    for s in (-1, 1):
        for k in range(13):
            x = -1.30 + .190 * k
            q = 1. - .022 * k
            g = s * 32
            sagomato([ovale(.190 * q, .088 * q, 40)], .056, toni[(k + (s > 0)) % 3], .010 + .0022 * (2 * k + (s > 0)) % .05, .026, x + (.095 if s > 0 else 0), .395 + s * .068 * q, g)
    m_ = curva([(1.16, .30), (1.30, .26), (1.47, .30), (1.42, .40), (1.47, .52), (1.28, .53), (1.16, .48)], True, 5)
    sagomato([verso_su(m_)], .050, toni[1], .012, .020)
    fu = liscio(col("fucsia"), .2, .8, .03)
    sagomato([rett(.090, .260, .03)], .100, fu, .012, .020, 1.150, .395)
    for s in (-1, 1):
        sagomato([goccia(1.150, .395, .230, .130, 90 + s * 90 * 0 + (70 if s > 0 else -70))], .030, fu, .090 + .002 * s, .010)
    z = pannello(rett(2.90, .740, .10), liscio(col("crema"), .3, .5, .05), .030, .010, y=-.260, smusso=.010)
    piatta("Monica", DAFOE, -.560, -.180, z, 1.40, .420, pittura("fucsia", .03), grasso=.008)
    piatta("HAIR DESIGN", JOSEFINO, .720, -.160, z, 1.16, .200, pittura("cacao", .03), peso=700)
    piatta("taglio · piega", JOSEFINO, .720, -.430, z, .96, .130, pittura("fucsia", .03), peso=700)


@insegna("maglie_ragmo")
def f():
    """Macelleria: lo spiedino: cinque cubi di carne, una lettera l'uno, coi peperoni in mezzo."""
    strada((3.2, 1.2))
    le = vero("coated_pine_02", .4, tinge=(.74, .54, .30), forza=.6)
    tubo([(-1.48, .110, .060), (1.48, .110, .060)], .020, le, morbido=False)
    ca = [granuloso((.34, .10, .045), (.20, .055, .025), 18, .007, .35), granuloso((.42, .15, .06), (.24, .07, .03), 16, .007, .35)]
    r = random.Random(4)
    for k, l in enumerate("RAGNO"):
        x = -1.120 + .560 * k
        b = curva([(-.19, -.20), (0, -.225), (.19, -.20), (.215, 0), (.19, .20), (0, .225), (-.19, .20), (-.215, 0)], True, 6)
        sagomato([verso_su(b)], .110, ca[k % 2], .010, .034, x, .110, r.uniform(-5, 5))
        piatta(l, ALFA, x, .110, .1212, None, .270, pittura("crema", .03))
        if k < 4:
            sagomato([verso_su(curva([(-.040, -.17), (.035, -.19), (.050, 0), (.030, .19), (-.045, .17), (-.030, 0)], True, 6))], .080, liscio(col(("verde", "giallo", "rosso", "verde")[k]), .1, .9, .04), .020, .022, x + .280, .110, r.uniform(-8, 8))
    z = pannello(rett(2.00, .230, .02), liscio((.05, .05, .055), .5, .2, .1), .024, .010, y=-.400, smusso=.005)
    piatta("carne · fornello", ALFA, 0, -.400, z, 1.60, .145, pittura("giallo", .03))


@insegna("maglie_lealcopy")
def f():
    """Copisteria: la spillatrice rossa aperta a becco, e il foglio che sta per essere spillato."""
    strada((3.2, 1.55))
    ro, ac = plastica("carminio", .2, .8, .05), metallo("alluminio", .2, .1, .25)
    a = verso_su(raccorda([(-1.44, .02), (-1.44, .34), (-1.20, .50), (1.20, .66), (1.42, .58), (1.46, .36), (1.30, .22), (-1.44, .02)], .09)[:-1])
    sagomato([verso_su([(-1.30, .02), (1.28, .22), (1.30, .12), (-1.30, -.06)])], .060, ac, .030, .006)
    z = pannello(a, ro, .110, .012, smusso=.030)
    g = math.degrees(math.atan2(.175, 2.5))
    piatta("LEALCOPY", ARCHIVO, 0, .345, z, 2.10, .270, pittura("crema", .03), gradi=g)
    tornito([(0, 0), (.080, 0), (.085, .012), (.060, .024), (0, .026)], ac, -1.270, .170, z, "Z", 30)
    for k, y in enumerate((-.24, -.215)):
        pannello(spostata(rett(2.20, .44, .004), 0, 0, 1.2 * k), pittura(("bianco", "crema")[k], .05), .003, .040 + .006 * k, x=.420 - .05 * k, y=-.245 + .010 * k, smusso=.0004)
    piatta("stampe · fototessere", ARCHIVO, .330, -.240, .0495, 1.84, .145, pittura("blu", .03), gradi=1.2)
    for k in range(2):
        scatola(1.84 - .4 * k, .010, .0006, pittura("grigio", .03), .330 - .2 * k, -.360 - .040 * k, .0495, 0, gradi=1.2)
    sagomato([rett(2.92, .170, .06)], .090, plastica("nero", .3, .5, .05), .010, .022, 0, -.620)
    tubo([(-1.38, -.600, .060), (-1.40, -.30, .060), (-1.30, .03, .060)], .034, ac)


@insegna("maglie_malrie")
def f():
    """Trattoria: la campana d'argento del cameriere, che si alza e sotto c'è il nome."""
    strada((3.2, 1.6))
    ar = metallo("alluminio", .12, .08, .2)
    sagomato([[(-1.06, .02)] + [(1.06 * math.cos(t), .02 + .560 * math.sin(t)) for t in [math.pi - math.pi * k / 50 for k in range(51)]][1:-1] + [(1.06, .02)]][0:1], .100, ar, .010, .050)
    for q in (.90, .97):
        pass
    sagomato([rett(2.30, .070, .035)], .110, ar, .012, .020, 0, .020)
    tornito([(0, 0), (.050, .004), (.060, .030), (.040, .060), (0, .068)], metallo("ottone", .2, .1, .2), 0, .655, .040, "Z", 30)
    sagomato([rett(.050, .060, .01)], .050, ar, .030, .010, 0, .595)
    ca = acceso((1., .80, .45), .9)
    z = pannello(rett(2.30, .360, .02), liscio(col("crema"), .4, .3, .05), .020, .030, y=-.250, smusso=.004)
    scritta("Malriè", PARISIENNE, 0, .270, .108, 1.50, .400, pittura("bordeaux", .03), d=.010, grasso=.018, smusso=.002)
    piatta("cucina salentina", JOSEFINO, 0, -.255, z, 1.80, .190, pittura("bordeaux", .03), peso=700)
    sagomato([verso_su(raccorda([(-1.46, -.44), (1.46, -.44), (1.20, -.60), (-1.20, -.60), (-1.46, -.44)], .05)[:-1])], .100, ar, .012, .026)


@insegna("maglie_pizzeria_da_jelly")
def f():
    """Pizzeria: il budino di gelatina rossa, a spicchi, che trema sul piatto."""
    strada((3.2, 1.1))
    ge, ge2 = liscio((.72, .045, .050), .03, 1., 0), liscio((.86, .12, .10), .03, 1., 0)
    sagomato([ovale(1.46, .110, 90)], .060, liscio(col("bianco"), .06, 1., .03), .010, .020, 0, -.415)
    n = 9
    for k in range(n):
        x0, x1 = -1.0 + 2.0 * k / n, -1.0 + 2.0 * (k + 1) / n
        p = [(1.22 * x0, -.400), (1.22 * x1, -.400), (1.06 * x1, .24), (1.02 * (x0 + x1) / 2, .40 - .05 * ((x0 + x1) / 2) ** 2), (1.06 * x0, .24)]
        sagomato([verso_su(raccorda(p + [p[0]], .05)[:-1])], .070, ge if k % 2 else ge2, .020 + .0006 * (k % 2), .034)
    for x, y, g in ((-.98, .25, 60), (.20, .385, 5)):
        sagomato([ovale(.075, .018, 20)], .002, pittura("bianco", 0), .0905, .0005, x, y, g)
    b = [(1.06 * math.cos(t) * (1 + .03 * math.sin(5 * t)), .330 * abs(math.sin(t)) ** .6 * (1 if math.sin(t) > 0 else -1)) for t in [2 * math.pi * k / 90 for k in range(90)]]
    z = pannello(verso_su(b), liscio(col("crema"), .2, .8, .03), .010, .0925, y=-.020, smusso=.004)
    piatta("Pizzeria da Jelly", CHANGO, 0, .050, z, 1.76, .250, pittura("carminio", .03))
    piatta("cucina salentina", CHANGO, 0, -.190, z, 1.20, .120, pittura("bosco", .03))


@insegna("maglie_da_albelto")
def f():
    """Macelleria: il pacco di carta gialla legato con lo spago, come lo fa il macellaio."""
    strada((3.2, 1.35))
    ca = granuloso((.78, .58, .30), (.70, .50, .24), 50, .002, .8)
    a = verso_su(curva([(-1.44, -.50), (-1.46, 0), (-1.42, .50), (-.7, .55), (.1, .53), (.8, .56), (1.42, .50), (1.46, 0), (1.43, -.50), (.7, -.55), (-.1, -.53), (-.8, -.56)], True, 8))
    z = pannello(a, ca, .080, .010, smusso=.030)
    for s in (-1, 1):
        ritaglia([[(s * 1.44, .50), (s * 1.02, 0), (s * 1.44, -.50), (s * 1.50, -.50), (s * 1.50, .50)]], a, granuloso((.70, .50, .24), (.62, .43, .19), 50, .002, .8), z - .0006, d=.004, bordo=-.030)
    sp = corda_((.78, .70, .56))
    for p in ([(-1.20, .56), (-1.20, -.56)], [(1.20, .56), (1.20, -.56)], [(-1.47, .400), (1.47, .400)], [(-1.47, -.440), (1.47, -.440)]):
        (x0, y0), (x1, y1) = p
        tubo([(x0, y0, .030), (x0 * .97, y0 * .97 if x0 == x1 else y0, z + .010), (x1 * .97, y1 * .97 if x0 == x1 else y1, z + .010), (x1, y1, .030)], .013, sp, morbido=False)
    for s in (-1, 1):
        tubo([(1.20, .400, z + .020), (1.20 + s * .09, .490, z + .024), (1.20 + s * .18, .440, z + .024), (1.20 + s * .10, .385, z + .024), (1.20, .400, z + .020)], .012, sp, True)
    piatta("da Albelto", KAUSHAN, -.0, .080, z, 2.06, .360, pittura("carminio", .05))
    piatta("carne · fornello", KAUSHAN, 0, -.270, z, 1.34, .170, pittura("notte", .05))


@insegna("maglie_bis")
def f():
    """Tabacchi: il gratta e vinci, grattato con la moneta proprio dove c'è scritto BIS."""
    strada((3.2, 1.45))
    a = rett(2.90, 1.28, .04)
    z = pannello(a, liscio(col("viola"), .2, .8, .04), .012, .010, smusso=.003)
    for k in range(24):
        if k % 2:
            t0, t1 = 2 * math.pi * k / 24, 2 * math.pi * (k + 1) / 24
            ritaglia([verso_su([(0, 0), (3 * math.cos(t0), 3 * math.sin(t0)), (3 * math.cos(t1), 3 * math.sin(t1))])], a, liscio(col("fucsia"), .2, .8, .04), z + .00001 * k, d=.0005, bordo=-.006)
    b = rett(2.30, .600, .05)
    zb = pannello(b, metallo("alluminio", .35, .15, .1), .002, z + .001, y=.080, smusso=.0004)
    r = random.Random(6)
    st = []
    y = -.20
    for k in range(12):
        x0, x1 = -.92 + r.uniform(-.1, .1), .92 + r.uniform(-.1, .1)
        st.append(riga([(x0, -.19 + .045 * k), ((x0 + x1) / 2, -.19 + .045 * k + r.uniform(-.02, .02)), (x1, -.16 + .045 * k)], .062))
    g = fusa(*st, tondo=.004)
    ritaglia([spostata(g, 0, .020)], spostata(b, 0, .080), pittura("giallo", .03), zb, d=.0008, bordo=-.010)
    piatta("BIS", BOWLBY, 0, .080, zb + .001, 1.30, .400, pittura("carminio", .03), spazio=.08)
    piatta("sali e tabacchi", BOWLBY, 0, -.430, z + .002, 1.90, .170, pittura("giallo", .03))
    for s in (-1, 1):
        piatta("€", BOWLBY, s * 1.28, -.430, z + .002, None, .200, pittura("bianco", .03))
    piatta("gratta qui", BOWLBY, 0, .500, z + .002, .90, .110, pittura("bianco", .03))
    sagomato([cerchio(.170, 60), cerchio(.120, 50)[::-1]], .026, metallo("ottone", .2, .1, .2), zb + .002, .006, 1.120, -.110)
    sagomato([cerchio(.126, 50)], .022, metallo("alluminio", .2, .1, .2), zb + .0015, .004, 1.120, -.110)


@insegna("maglie_momsal")
def f():
    """Profumi: il tubetto di crema schiacciato in fondo, col tappo svitato e il ricciolo di crema."""
    strada((3.2, 1.3))
    a = verso_su(curva([(-1.24, -.46), (-1.24, 0), (-1.24, .46), (-.6, .43), (.2, .37), (.80, .28), (.94, 0), (.80, -.28), (.2, -.37), (-.6, -.43)], True, 8))
    tu = liscio(tinta("#e9b9b0"), .12, .9, .03)
    z = pannello(a, tu, .100, .010, smusso=.040)
    sagomato([rett(.220, .960, .02)], .030, liscio(tinta("#d59a90"), .15, .9, .03), .040, .008, -1.350, 0)
    for k in range(6):
        scatola(.012, .920, .006, liscio(tinta("#b9766c"), .2, .7, .03), -1.435 + .033 * k, 0, .069, .002)
    oro = metallo("oro", .2, .1, .15)
    sagomato([rett(.100, .300, .02)], .080, oro, .020, .014, .960, 0)
    tubo([(1.00, 0, .060), (1.14, .02, .060), (1.24, -.10, .055), (1.16, -.24, .050), (1.34, -.34, .046), (1.44, -.22, .046), (1.38, -.12, .046)], .050, liscio(col("bianco"), .15, .9, .02))
    sagomato([cerchio(.180, 50)], .100, oro, .010, .020, 1.270, .350)
    sagomato([cerchio(.130, 40), cerchio(.110, 40)[::-1]], .004, oro, .110, .001, 1.270, .350)
    piatta("Momsal", ITALIANA, -.240, .080, z, 1.60, .330, pittura("bordeaux", .03), grasso=.006)
    piatta("cosmesi · profumi", ITALIANA, -.240, -.200, z, 1.30, .125, pittura("bordeaux", .03), grasso=.003)


costruisci_tutte()
