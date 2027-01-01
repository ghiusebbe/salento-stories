"""Le insegne di Santa Maria al Bagno, seconda parte (trentaduesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


def gi(p):
    """Il contorno sempre nel verso giusto, antiorario."""
    return p if area(p) > 0 else p[::-1]


@insegna("santamaria_tramontanos")
def f():
    """Ristorante: il segnavento sul tetto, col pesce che punta sempre a tramontana."""
    strada((3.2, 1.65))
    fe = pittura("nero", .16, lucido=.4)
    tubo([(0, -.25, .030), (0, .770, .030)], .020, fe, morbido=False)
    tubo([(-.460, .060, .024), (.460, .060, .024)], .013, fe, morbido=False)
    piatta("O", CINZEL, -.580, .060, .016, None, .150, fe, peso=900); piatta("E", CINZEL, .580, .060, .016, None, .150, fe, peso=900)
    pannello(gi(curva([(-1.20, .440), (-.90, .610), (-.30, .680), (.40, .590), (.84, .470), (1.10, .640), (1.24, .660), (1.16, .440), (1.24, .220), (1.10, .240), (.84, .410), (.40, .290), (-.30, .220), (-.90, .280)])), metallo("rame", .3, .3, .3), .040, .036, smusso=.016)
    sagomato([poligono(20, .034)], .006, fe, .075, .002, -.930, .470)
    for k in range(5):
        sagomato([gi(riga(curva([(-.56 + .22 * k, .600 - .01 * k), (-.48 + .22 * k, .450), (-.56 + .22 * k, .310 + .01 * k)], False, 8), .018))], .004, fe, .0755, .001)
    z = pannello(rett(2.86, .640, .04), pittura("petrolio", .15, legno=True), .060, .010, y=-.450, filo=pittura("crema", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("Tramontanos", SANCREEK, 0, -.370, z, 2.30, .270, pittura("crema", .05))
    piatta("pesce fresco", SANCREEK, 0, -.640, z, 1.00, .110, pittura("giallo", .03))


@insegna("santamaria_art_nuvola")
def f():
    """Ristorante: la nuvola disegnata come si disegnava nel Novecento appena nato, tutta riccioli."""
    strada((3.2, 1.6))
    a = fusa(*[spostata(poligono(50, q), x, y) for x, y, q in ((-1.00, -.100, .420), (-.560, .260, .440), (.080, .380, .380), (.620, .220, .420), (1.03, -.120, .400), (0, -.120, .560), (-.50, -.220, .420), (.56, -.220, .420))], tondo=.04)
    pannello(a, pittura("viola", .10, lucido=.4), .040, .010, smusso=.014)
    sagomato([largo_(a, -.050), largo_(a, -.075)[::-1]], .010, metallo("oro", .2, .1, .1), .048, .003)
    oro_ = metallo("oro", .2, .1, .1)
    for x, y, r_, v, p in ((-.560, .370, .150, 1, 200), (.080, .500, .120, -1, 20), (.620, .340, .150, -1, 340), (-1.120, -.030, .130, 1, 200), (1.130, -.030, .130, -1, 340)):
        O.ricciolo(x, y, .056, r_, 1.6, oro_, .012, v, p)
    piatta("Art Nuvola", LIMELIGHT, 0, .060, .050, 1.64, .250, pittura("crema", .05))
    piatta("antipasti · primi · dolci", LIMELIGHT, 0, -.230, .050, 1.60, .110, pittura("lilla", .02))


@insegna("santamaria_a_bagnomarino")
def f():
    """Bar: la vasca coi piedi di leone, piena di mare fino all'orlo."""
    strada((3.2, 1.1))
    bi = liscio((.90, .90, .87), .10, 1., .04)
    ot = metallo("ottone", .2, .14, .1)
    for s in (-1, 1):
        pannello(gi(curva([(s * .70, -.260), (s * .76, -.380), (s * .88, -.480), (s * 1.00, -.480), (s * 1.02, -.420), (s * .92, -.370), (s * .94, -.260)])), ot, .060, .010, smusso=.018)
    sagomato([gi([(-1.24, .240)] + [(-1.24 + .062 * k, .395 + .050 * math.sin(.95 * k)) for k in range(41)] + [(1.24, .240)])], .040, liscio(col("acqua"), .05, 1., 0), .012, .008)
    r = random.Random(5)
    for k in range(7):
        pannello(poligono(24, .060 + .020 * (k % 3)), pittura("bianco", 0, lucido=.7), .040, .030, x=-1.02 + .34 * k, y=.430 + .012 * (k % 2), smusso=.018)
    z = pannello(gi(curva([(-1.34, .250), (-1.24, -.040), (-1.00, -.260), (-.40, -.330), (.40, -.330), (1.00, -.260), (1.24, -.040), (1.34, .250), (0, .250)])), bi, .090, .012, smusso=.040)
    pannello(rett(2.90, .090, .044), bi, .110, .010, y=.265, smusso=.036)
    piatta("A Bagnomarino", LOBSTER, 0, .060, z, 1.90, .230, pittura("petrolio", .05))
    piatta("cocktail · aperitivi", LOBSTER, 0, -.185, z, 1.16, .110, pittura("carminio", .02))


@insegna("santamaria_le_quattro_palline")
def f():
    """Gelateria: quattro palline in fila nella barchetta di cialda. Cinque no."""
    strada((3.2, 1.1))
    for k, c in enumerate(("rosa", "marrone", "crema", "menta")):
        x = -.930 + .620 * k
        a = gi(curva([(x + (.330 + .018 * (j % 2)) * math.cos(2 * math.pi * j / 18), .170 + (.310 + .016 * (j % 2)) * math.sin(2 * math.pi * j / 18)) for j in range(18)]))
        pannello(a, granuloso(tuple(min(1, u * 1.06) for u in col(c)), tuple(u * .84 for u in col(c)), 16, .005, .5), .080, .010 + .004 * (k % 2), smusso=.050)
    w = granuloso((.86, .60, .28), (.72, .44, .16), 14, .003, .7)
    b = gi(curva([(-1.43, .060), (-1.20, -.300), (-.80, -.480), (0, -.510), (.80, -.480), (1.20, -.300), (1.43, .060), (.80, -.010), (0, -.030), (-.80, -.010)]))
    z = pannello(b, w, .060, .060, smusso=.026)
    piatta("Le Quattro Palline", LOBSTER, 0, -.150, z, 1.96, .190, pittura("bordeaux", .05))
    piatta("gelati · granite", LOBSTER, 0, -.370, z, .92, .105, pittura("cacao", .02))


@insegna("santamaria_niu_ciocola")
def f():
    """Pasticceria: la tavoletta di cioccolato, con la stagnola aperta e un angolo già mangiato."""
    strada((3.2, 1.4))
    ci = liscio((.16, .060, .028), .22, .8, .04)
    r = [(-1.43, -.560), (-.300, -.560), (-.300, .560), (-1.05, .560), (-1.10, .440), (-1.20, .420), (-1.23, .310), (-1.36, .290), (-1.43, .200)]
    pannello(gi(r), ci, .046, .012, smusso=.012)
    for i in range(4):
        for j in range(4):
            x, y = -1.285 + .285 * i, -.420 + .280 * j
            if (i == 0 and j > 1):
                continue
            pannello(rett(.250, .245, .016), ci, .026, .050, x=x, y=y, smusso=.016)
            sagomato([rett(.150, .145, .008), rett(.130, .125, .004)[::-1]], .004, ci, .0755, .001, x, y)
    sg = metallo("acciaio", .2, .05, .05)
    d = [(-.330 + (.060 if k % 2 else -.050) * (1 + .3 * math.sin(3 * k)), -.600 + 1.200 * k / 15) for k in range(16)]
    pannello(gi([(.1, -.600)] + [(.1, .600)] + d[::-1]), sg, .016, .078, smusso=.004)
    z = pannello(rett(1.66, 1.20, .02), pittura("carminio", .08, lucido=.4), .086, .012, x=.600, smusso=.018)
    for s in (-1, 1):
        scatola(1.66, .030, .0016, metallo("oro", .2, .1, .1), .600, s * .500, z, 0)
    piatta("Niu", LIMELIGHT, .600, .270, z, None, .240, pittura("crema", .05))
    piatta("Ciocolà", LIMELIGHT, .600, -.060, z, 1.34, .260, pittura("crema", .05))
    piatta("pasticciotti · fruttoni", LIMELIGHT, .600, -.350, z, 1.30, .100, pittura("ocra", .02))


@insegna("santamaria_il_pergolato")
def f():
    """Ristorante: la pergola con l'uva che pende, e il nome all'ombra."""
    strada((3.2, 1.8))
    le = vero("wood_table_worn", 1., tinge=(.50, .32, .18), forza=.7, luce=1.3)
    for s in (-1, 1):
        pannello(rett(.130, 1.50, .01), le, .070, .012, x=s * 1.250, y=-.070, smusso=.012)
    pannello(rett(2.90, .130, .01), le, .090, .016, y=.620, smusso=.014)
    for k in range(9):
        pannello(rett(.080, .250, .01), le, .070, .050, x=-1.240 + .310 * k, y=.700, smusso=.012)
    fo = [pittura(c, .08, lucido=.3) for c in ("verde", "bosco", "salvia")]
    r = random.Random(21)
    foglia = [(0, -.11), (.05, -.10), (.11, -.12), (.10, -.04), (.15, .02), (.08, .04), (.07, .11), (0, .08), (-.07, .11), (-.08, .04), (-.15, .02), (-.10, -.04), (-.11, -.12), (-.05, -.10)]
    for k in range(26):
        x = -1.300 + 2.600 * k / 25
        pannello(gi(spostata(foglia, 0, 0, r.uniform(-60, 60))), fo[k % 3], .014, .110 + .005 * (k % 4), x=x, y=.560 + r.uniform(-.060, .100), smusso=.005)
    uv = [liscio(c, .2, .9, .05) for c in ((.16, .05, .20), (.24, .07, .24))]
    for x, n in ((-.900, 5), (-.300, 4), (.300, 5), (.900, 4)):
        for i in range(n):
            for j in range(n - i):
                pannello(poligono(18, .050), uv[(i + j) % 2], .060, .030 + .004 * ((i * 2 + j) % 5), x=x - .078 * (n - i - 1) / 2 + .078 * j, y=.400 - .074 * i, smusso=.030)
    z = pannello(rett(2.24, .740, .04), pittura("crema", .12, legno=True), .030, .012, y=-.400, filo=pittura("bosco", .04), dentro=.030, spesso=.012, smusso=.008)
    piatta("Il Pergolato", LOBSTER, 0, -.310, z, 1.76, .290, pittura("bosco", .05))
    piatta("crudi · fritture di mare", LOBSTER, 0, -.605, z, 1.50, .120, pittura("bordeaux", .03))


@insegna("santamaria_di_mareggiata")
def f():
    """Osteria: il mare del teatrino, tre file di onde di legno e la barchetta che balla."""
    strada((3.2, 1.7))
    def onde(y, h, n, c, z):
        p = []
        for k in range(n):
            x = -1.43 + 2.86 * k / n
            w = 2.86 / n
            p += [(x, y), (x + .28 * w, y + h * .30), (x + .55 * w, y + h * .92), (x + .84 * w, y + h), (x + .70 * w, y + h * .66), (x + .80 * w, y + h * .20)]
        a = gi([(-1.43, -.740)] + [(1.43, -.740), (1.43, y)] + p[::-1])
        return pannello(gi(raccorda(a + a[:1], .02)), pittura(c, .10, lucido=.4), .030, z, smusso=.007)
    onde(.260, .300, 6, "notte", .010)
    le = pittura("carminio", .08, lucido=.3)
    b = lambda p: gi(spostata(p, .250, .520, 14))
    pannello(b([(-.420, .060), (.420, .060), (.280, -.140), (-.280, -.140)]), le, .034, .044, smusso=.010)
    tubo([(.250 - .01, .560, .056), (.170, .810, .056)], .012, pittura("cacao", 0), morbido=False)
    pannello(b([(.030, .090), (.330, .090), (-.020, .300)]), pittura("crema", .05), .014, .050, smusso=.004)
    onde(.040, .280, 7, "petrolio", .082)
    z = onde(-.200, .240, 8, "azzurro", .114)
    zp = pannello(rett(2.30, .520, .06), pittura("crema", .12, legno=True), .024, z - .001, y=-.420, filo=pittura("blu", .04), dentro=.028, spesso=.011, smusso=.006)
    piatta("Di Mareggiata", PAYTONE, 0, -.355, zp, 1.90, .220, pittura("blu", .05))
    piatta("crudi · fritture di mare", PAYTONE, 0, -.570, zp, 1.46, .100, pittura("carminio", .02))


@insegna("santamaria_friggipescheria")
def f():
    """Rosticceria: il frittino infilzato: tre pesci dorati sulla forchetta lunga."""
    strada((3.2, 1.45))
    ac = metallo("acciaio", .18, .1, .1)
    pannello(rett(1.30, .080, .03), ac, .040, .020, x=.780, y=.390, smusso=.016)
    pannello(rett(.420, .130, .06), plastica("carminio", .2, .8), .060, .012, x=1.220, y=.390, smusso=.026)
    pannello(gi(curva([(.16, .390 + .05), (-.06, .580), (-.20, .600), (-.20, .180), (-.06, .200), (.16, .390 - .05)])), ac, .036, .020, smusso=.014)
    for y in (.210, .390, .570):
        pannello(gi([(-.16, y - .022), (-.16, y + .022), (-1.38, y + .012), (-1.43, y), (-1.38, y - .012)]), ac, .020, .022, smusso=.008)
    fr = granuloso((.90, .62, .24), (.68, .36, .10), 16, .007, .8)
    pe = gi(curva([(-.32, 0), (-.20, .120), (.02, .140), (.20, .030), (.34, .130), (.32, 0), (.34, -.130), (.20, -.030), (.02, -.140), (-.20, -.120)]))
    for k, x in enumerate((-1.100, -.760, -.420)):
        pannello(spostata(pe, 0, 0, 84 + 6 * k), fr, .050, .040 + .004 * (k % 2), x=x, y=.390, smusso=.024)
        sagomato([poligono(16, .018)], .004, pittura("nero", 0), .089 + .004 * (k % 2), .001, x + .035, .180)
    z = pannello(rett(2.86, .620, .05), pittura("giallo", .12, lucido=.3), .050, .010, y=-.360, filo=pittura("carminio", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("Friggipescheria", LILITA, 0, -.280, z, 2.30, .250, pittura("carminio", .05))
    piatta("fritti · pesce · pittule", LILITA, 0, -.545, z, 1.50, .115, pittura("blu", .03))


@insegna("santamaria_piccatilly")
def f():
    """Bar: l'autobus rosso a due piani, che ferma a Santa Maria al Bagno."""
    strada((3.2, 1.75))
    ro = pittura("rosso", .08, lucido=.7)
    a = gi(raccorda([(0, -.600), (1.40, -.600), (1.43, -.100), (1.36, .780), (-1.40, .780), (-1.40, -.600), (0, -.600)], .09))
    z = pannello(a, ro, .090, .010, smusso=.028)
    ve = liscio((.50, .68, .76), .05, 1., 0)
    for k in range(6):
        sagomato([rett(.370, .280, .05)], .0016, ve, z, .0004, -1.140 + .430 * k, .560)
    for k in range(5):
        sagomato([rett(.370, .250, .05)], .0016, ve, z, .0004, -1.140 + .430 * k, -.190)
    sagomato([rett(.330, .560, .05)], .0016, ve, z, .0004, 1.160, -.240)
    scatola(.012, .560, .0026, ro, 1.160, -.240, z, 0)
    zp = pannello(rett(2.66, .330, .02), pittura("crema", .08), .010, z, y=.185, smusso=.003)
    piatta("Piccadilly", CINZEL, -.380, .185, zp, 1.60, .200, pittura("notte", .04), peso=900)
    piatta("caffè", CINZEL, .880, .255, zp, None, .095, pittura("carminio", .02), peso=900)
    piatta("aperitivi", CINZEL, .880, .110, zp, .62, .095, pittura("carminio", .02), peso=900)
    scatola(2.70, .030, .0016, pittura("crema", .04), 0, -.420, z, 0)
    for x in (-.880, .760):
        sagomato([gi([(x + .270 * math.cos(math.radians(g)), -.598 + .250 * math.sin(math.radians(g))) for g in range(0, 181, 6)])], .0022, pittura("nero", .0, lucido=0), z, .0003)
        pannello(poligono(50, .200), liscio((.035, .035, .038), .6, .2, .05), .080, .050, x=x, y=-.610, smusso=.026)
        sagomato([poligono(40, .100)], .010, metallo("acciaio", .2, .1, .1), .129, .004, x, -.610)


@insegna("santamaria_scala_pinta")
def f():
    """Pub: la scala da imbianchino, e su ogni piolo una pinta."""
    strada((3.2, 1.75))
    le = vero("oak_veneer_01", .8, tinge=(.82, .60, .34), luce=1.3)
    for s in (-1, 1):
        pannello(gi([(-1.02 + s * .400, -.800), (-1.02 + s * .490, -.800), (-1.02 + s * .390, .780), (-1.02 + s * .300, .780)]), le, .050, .012, smusso=.012)
    for y in (-.600, -.120, .360):
        pannello(rett(.840, .070, .01), le, .070, .020, x=-1.02, y=y, smusso=.012)
        for s in (-1, 1):
            x = -1.02 + s * .160
            b = gi([(x - .085, y + .036), (x + .085, y + .036), (x + .115, y + .340), (x - .115, y + .340)])
            zb = pannello(b, liscio((.86, .50, .07) if s < 0 else (.30, .11, .035), .08, 1., 0), .060, .030, smusso=.014)
            pannello(gi([(x - .122, y + .280), (x + .122, y + .280), (x + .125, y + .365), (x - .125, y + .365)]), pittura("panna", 0, lucido=.3), .066, .030, smusso=.018)
    z = pannello(rett(1.90, .960, .04), pittura("nero", .12, lucido=.3), .034, .010, x=.480, y=.0, filo=pittura("ocra", .05), dentro=.032, spesso=.012, smusso=.008)
    piatta("Scala", ALFA, .480, .240, z, None, .230, pittura("crema", .05))
    piatta("Pinta", ALFA, .480, -.060, z, None, .230, pittura("ocra", .05))
    piatta("birre alla spina · musica", ALFA, .480, -.325, z, 1.60, .105, pittura("crema", .02))


@insegna("santamaria_al_ricciolo")
def f():
    """Trattoria: i tentacoli che si arricciano da soli, uno di qua e uno di là."""
    strada((3.2, 1.4))
    vi = pittura((.52, .10, .22), .06, lucido=.7)
    z = pannello(rett(1.90, .860, .06), pittura("crema", .12, legno=True), .034, .010, y=.0, filo=pittura("bordeaux", .05), dentro=.032, spesso=.012, smusso=.008)
    for s in (-1, 1):
        p = []
        for k in range(48):
            t = k / 47
            g = -1.9 + 7.6 * t
            q = .330 * (1 - t) ** .9 + .030
            p.append((s * (1.080 + q * math.cos(g)), .250 + q * math.sin(g) * 1.0, t))
        base = [(s * .500, -.630), (s * .800, -.560), (s * .960, -.330)]
        linea = [(x, y) for x, y in base] + [(x, y) for x, y, t in p]
        n = len(linea)
        su, giu = [], []
        for k, (x, y) in enumerate(linea):
            a, b = linea[max(0, k - 1)], linea[min(n - 1, k + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            l = math.hypot(dx, dy) or 1
            w = .085 * (1 - k / n) ** .7 + .012
            su.append((x - dy / l * w, y + dx / l * w)); giu.append((x + dy / l * w, y - dx / l * w))
        pannello(gi(su + giu[::-1]), vi, .060, .050, smusso=.016)
        for k in range(1, n - 8, 3):
            x, y = linea[k]
            w = .085 * (1 - k / n) ** .7 + .012
            sagomato([poligono(18, w * .42), poligono(18, w * .18)[::-1]], .010, pittura("rosa", .03, lucido=.5), .108, .003, x, y)
    piatta("Al Ricciolo", LOBSTER, 0, .100, z, 1.30, .260, pittura("bordeaux", .05))
    piatta("crudi · fritture di mare", LOBSTER, 0, -.190, z, 1.24, .115, pittura("petrolio", .03))


@insegna("santamaria_enotrio")
def f():
    """Enoteca: il trio: rosso, rosato e bianco, in farfallino come un'orchestra."""
    strada((3.2, 1.75))
    for k, (x, c) in enumerate(((-1.060, (.28, .015, .05)), (0, (.86, .36, .34)), (1.060, (.90, .78, .36)))):
        y0 = .080 if k == 1 else .0
        ve = liscio((.78, .86, .88), .05, 1., 0)
        co = gi(curva([(x - .270, y0 + .700), (x - .330, y0 + .420), (x - .250, y0 + .160), (x, y0 + .060), (x + .250, y0 + .160), (x + .330, y0 + .420), (x + .270, y0 + .700), (x, y0 + .715)]))
        z = pannello(co, ve, .060, .014, smusso=.026)
        ritaglia([gi([(x - 1, -1), (x + 1, -1), (x + 1, y0 + .500), (x - 1, y0 + .500)])], co, liscio(c, .06, 1., 0), z, .0016, -.034)
        pannello(rett(.050, .420, .01), ve, .040, .020, x=x, y=y0 - .120, smusso=.014)
        figura_("bow-tie", x, y0 - .010, .062, .300, pittura("nero", .03, lucido=.5), d=.020)
        for s in (-1, 1):
            sagomato([poligono(16, .022)], .003, pittura("panna" if k == 0 else "nero", 0), z + .0016, .0006, x + s * .090, y0 + .370)
        sagomato([gi(riga(curva([(x - .080, y0 + .285), (x, y0 + .235), (x + .080, y0 + .285)], False, 6), .018))], .003, pittura("panna" if k == 0 else "nero", 0), z + .0016, .0004)
    z = pannello(rett(2.86, .620, .04), pittura("bordeaux", .14, legno=True), .070, .012, y=-.510, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("Enotrio", LIMELIGHT, 0, -.430, z, 1.60, .260, pittura("crema", .05))
    piatta("vini · taglieri", LIMELIGHT, 0, -.690, z, .96, .105, pittura("giallo", .03))


@insegna("santamaria_da_ginotto")
def f():
    """Ristorante: la O perfetta, fatta a mano libera con una pennellata sola."""
    strada((3.2, 1.55))
    z = pannello(rett(2.88, 1.36, .015), pittura("crema", .14, lucido=0), .030, .010, smusso=.006)
    ro = pittura("carminio", .05, lucido=.3)
    x0 = -.780
    r = random.Random(6)
    e, i = [], []
    for k in range(97):
        t = k / 96
        g = math.radians(80 + 352 * t)
        w = .060 + .030 * math.sin(math.pi * t) + r.uniform(-.003, .003) - .034 * max(0, t - .80) / .20
        q = .470
        e.append((x0 + (q + w) * math.cos(g), (q + w) * math.sin(g)))
        i.append((x0 + (q - w) * math.cos(g), (q - w) * math.sin(g)))
    sagomato([gi(e + i[::-1])], .0024, ro, z, .0005)
    for d in (-.022, .004, .026):
        sagomato([gi(riga([(x0 + (.470 + d) * math.cos(math.radians(g)), (.470 + d) * math.sin(math.radians(g))) for g in range(380, 430, 5)], .006))], .0012, pittura("crema", 0, lucido=0), z + .0022, .0002)
    piatta("da", YESEVA, x0, .060, z, None, .200, pittura("notte", .03, lucido=0))
    piatta("Ginotto", YESEVA, .560, .110, z, 1.44, .330, pittura("notte", .04, lucido=0))
    piatta("antipasti · primi · dolci", YESEVA, .560, -.240, z, 1.44, .115, pittura("carminio", .02, lucido=0))


@insegna("santamaria_gusto_d_aceto")
def f():
    """Bar: l'oliera della trattoria: l'aceto, l'olio, e il nome sul vassoio."""
    strada((3.2, 1.45))
    ve = liscio((.70, .80, .80), .05, 1., 0)
    for s, c, t in ((-1, (.30, .03, .04), "A"), (1, (.66, .56, .07), "O")):
        x = s * 1.080
        co = gi(curva([(x - .060, .420), (x - .080, .250), (x - .270, .060), (x - .290, -.160), (x - .200, -.300), (x, -.315), (x + .200, -.300), (x + .290, -.160), (x + .270, .060), (x + .080, .250), (x + .060, .420), (x, .425)]))
        sagomato([spostata(ovale(.130, .170, 40), x + s * .190, .190), spostata(ovale(.088, .125, 40), x + s * .190, .190)[::-1]], .024, ve, .020, .008)
        z = pannello(co, ve, .070, .014, smusso=.030)
        ritaglia([gi([(x - 1, -1), (x + 1, -1), (x + 1, .060), (x - 1, .060)])], co, liscio(c, .05, 1., 0), z, .0016, -.036)
        pannello(poligono(30, .074), plastica("nero", .2, .8), .060, .020, x=x, y=.480, smusso=.026)
        ze = pannello(poligono(36, .110), pittura("crema", .06), .003, z + .0016, x=x, y=-.130, smusso=.0006)
        piatta(t, YESEVA, x, -.130, ze, None, .120, pittura("bordeaux" if s < 0 else "bosco", 0))
    z = pannello(rett(1.36, .640, .05), pittura("bosco", .14, lucido=.3), .034, .012, y=.100, filo=pittura("ocra", .05), dentro=.028, spesso=.011, smusso=.008)
    piatta("Gusto", OLEO, 0, .250, z, None, .200, pittura("crema", .05))
    piatta("d'Aceto", OLEO, 0, -.005, z, None, .200, pittura("crema", .05))
    zb = pannello(rett(2.88, .270, .06), vero("smoked_walnut_veneer", 1., tinge=(.42, .22, .10), forza=.6, luce=1.2, lucido=.4), .110, .012, y=-.450, smusso=.022)
    piatta("vini · taglieri", OLEO, 0, -.450, zb, 1.20, .125, pittura("crema", .04))


@insegna("santamaria_il_trulletto")
def f():
    """Ristorante: tre trulli vicini, col pinnacolo, e la porta di quello in mezzo è accesa."""
    strada((3.2, 1.8), alone=.08)
    pi = granuloso((.52, .49, .44), (.36, .34, .31), 26, .006, .9)
    bi = pittura("bianco", .10, lucido=.05)
    r = random.Random(14)
    for x, q, y0 in ((-.940, .80, -.140), (.940, .80, -.140), (0, 1., -.140)):
        zt = .012 if q < 1 else .040
        pannello(gi([(x - .480 * q, y0), (x + .480 * q, y0), (x + .460 * q, y0 + .300 * q), (x - .460 * q, y0 + .300 * q)]), bi, .050, zt, smusso=.014)
        n = 8
        for k in range(n):
            w = .540 * q * (1 - k / (n + .6)) ** 1.05
            pannello(rett(2 * w, .078 * q, .014), pi, .066 - .004 * k, zt, x=x + r.uniform(-.006, .006), y=y0 + .320 * q + .072 * q * k, smusso=.016)
        y1 = y0 + .320 * q + .072 * q * n
        pannello(rett(.100 * q, .050, .01), bi, .050, zt, x=x, y=y1 - .010, smusso=.012)
        pannello(poligono(24, .044 * q), bi, .050, zt + .002, x=x, y=y1 + .050 * q, smusso=.020)
        p = spostata(arcata(.180 * q, .220 * q, .080 * q), x, y0 + .110 * q)
        if q == 1.:
            LUCI.append(sagomato([p], .004, acceso((1., .62, .22), .8), zt + .050, .001))
        else:
            sagomato([p], .004, pittura("bosco", .05), zt + .050, .001)
    z = pannello(rett(2.86, .620, .04), vero("wood_table_worn", 1., tinge=(.36, .20, .10), forza=.7, luce=1.2), .100, .012, y=-.470, smusso=.016)
    piatta("Il Trulletto", BERK, 0, -.395, z, 2.00, .270, pittura("crema", .05))
    piatta("cucina di casa", BERK, 0, -.650, z, 1.10, .115, pittura("giallo", .03))


@insegna("santamaria_lu_rizzu")
def f():
    """Ristorante: un riccio pure lui, ma quello di terra, sceso al mare per mangiare l'altro."""
    strada((3.2, 1.1))
    ac = [pittura(c, .05, lucido=.2) for c in ("cacao", "marrone", "nero")]
    r = random.Random(7)
    k = 0
    for q, zz in ((1., .012), (.90, .022), (.80, .032)):
        for g in range(4, 182, 5):
            a = math.radians(g + 2.5 * (k % 2))
            x, y = .260 + 1.060 * q * math.cos(a), -.400 + .800 * q * math.sin(a)
            u = math.degrees(math.atan2(y + .400, (x - .260) * .72)) + r.uniform(-7, 7)
            pannello(gi(spostata([(-.09, -.024), (.130, 0), (-.09, .024)], x, y, u)), ac[k % 3], .020, zz + .002 * (k % 4), smusso=.006)
            k += 1
    a = gi([(.260 + 1.000 * .80 * math.cos(math.radians(g)) * 1.10, -.400 + .640 * math.sin(math.radians(g))) for g in range(0, 181, 4)])
    z = pannello(a, pittura("marrone", .06, lucido=.2), .060, .020, smusso=.020)
    mu = pittura("sabbia", .06, lucido=.2)
    pannello(gi(curva([(-.420, .060), (-.760, -.020), (-1.080, -.200), (-1.360, -.290), (-1.380, -.370), (-1.00, -.440), (-.420, -.450), (-.300, -.200)])), mu, .064, .030, smusso=.026)
    pannello(poligono(26, .066), pittura("nero", 0, lucido=.9), .060, .050, x=-1.375, y=-.300, smusso=.026)
    sagomato([poligono(22, .040)], .006, pittura("nero", 0, lucido=1.), .0935, .002, -.840, -.150)
    sagomato([gi(riga(curva([(-1.20, -.370), (-1.06, -.390), (-.94, -.330)], False, 6), .018))], .003, pittura("cacao", 0), .0935, .0005)
    for x in (-.50, .20, .80):
        pannello(ovale(.110, .046, 24), mu, .040, .050, x=x, y=-.455, smusso=.014)
    piatta("Lu Rizzu", CHANGO, .300, -.090, z, 1.30, .220, pittura("crema", .05))
    piatta("cucina di mare", CHANGO, .300, -.300, z, 1.14, .100, pittura("giallo", .03))


@insegna("santamaria_lu_bagnu")
def f():
    """Market: la paperella di gomma, che al bagno ci va anche lei."""
    strada((3.2, 1.6))
    gi_ = liscio(col("giallo"), .16, .9, .04)
    a = gi(curva([(-1.10, -.420), (-1.20, -.160), (-1.06, .060), (-.96, .160), (-1.10, .330), (-1.06, .560), (-.84, .700), (-.58, .640), (-.44, .440), (-.48, .220), (-.38, .110), (.20, .120), (.80, .140), (1.14, .240), (1.40, .440), (1.38, .060), (1.16, -.280), (.84, -.470), (-.10, -.540), (-.80, -.530)]))
    z = pannello(a, gi_, .090, .014, smusso=.046)
    pannello(gi(curva([(-1.06, .470), (-1.24, .450), (-1.42, .360), (-1.36, .280), (-1.18, .290), (-1.02, .330)])), liscio(col("arancio"), .16, .9, .04), .070, .060, smusso=.024)
    sagomato([ovale(.050, .070, 30)], .008, pittura("nero", 0, lucido=1.), z - .002, .003, -.860, .500)
    sagomato([poligono(14, .016)], .004, pittura("bianco", 0), z + .006, .001, -.845, .525)
    sagomato([gi([(-1.43, -.740)] + [(1.43, -.740)] + [(1.43 - .0715 * k, -.480 + .040 * math.sin(1.2 * k)) for k in range(41)])], .050, liscio(col("azzurro"), .05, 1., 0), .090, .010)
    piatta("Lu Bagnu", LILITA, .200, -.110, z + .001, 1.64, .300, pittura("blu", .05))
    piatta("alimentari · mare", LILITA, 0, -.630, .140, 1.50, .130, pittura("panna", .03))


@insegna("santamaria_il_corallino")
def f():
    """Ristorante: due rami di corallo rosso che abbracciano il nome."""
    strada((3.2, 1.3))
    ro = liscio(col("rosso"), .25, .7, .05)
    z = pannello(ovale(1.04, .480, 90, .9), pittura("petrolio", .14, lucido=.4), .034, .010, filo=pittura("crema", .04), dentro=.034, spesso=.012, smusso=.008)
    r = random.Random(12)
    def ramo(x, y, g, l, q, n):
        x1, y1 = x + l * math.cos(math.radians(g)), y + l * math.sin(math.radians(g))
        if abs(x1) > 1.40 or abs(y1) > .58 or (x1 / 1.02) ** 2 + (y1 / .47) ** 2 < 1.:
            if n < 3:
                return
        tubo([(x, y, .060), ((x + x1) / 2 + r.uniform(-.015, .015), (y + y1) / 2 + r.uniform(-.015, .015), .064), (x1, y1, .060)], q, ro)
        pannello(poligono(14, q * 1.15), ro, q * 1.7, .058 - q * .8, x=x1, y=y1, smusso=q * .6)
        if n > 0:
            ramo(x1, y1, g + r.uniform(18, 34), l * .84, q * .80, n - 1)
            ramo(x1, y1, g - r.uniform(18, 34), l * .84, q * .80, n - 1)
    for s in (-1, 1):
        for (x, y, g, l) in ((.34, -.560, 2, .300), (.90, -.440, 24, .190), (1.07, -.300, 70, .200), (1.120, .0, 82, .180), (1.02, .300, 110, .170)):
            ramo(s * x, y, g if s > 0 else 180 - g, l, .036, 3)
    piatta("Il Corallino", LOBSTER, 0, .070, z, 1.56, .260, pittura("crema", .05))
    piatta("crudi · fritture di mare", LOBSTER, 0, -.215, z, 1.20, .110, pittura("salmone", .03))


@insegna("santamaria_lu_coppu")
def f():
    """Friggitoria: la fila di coppi del tetto, di terracotta, e sotto il fritto al riparo."""
    strada((3.2, 1.5))
    te = [granuloso(c, d, 14, .005, .9) for c, d in (((.74, .36, .18), (.58, .25, .11)), ((.68, .31, .15), (.52, .21, .09)), ((.80, .44, .24), (.62, .29, .13)))]
    pannello(rett(2.80, .380, .01), pittura("cacao", .05, lucido=0), .010, .010, y=.380, smusso=.001)
    for j, y in enumerate((.540, .330)):
        for k in range(11):
            x = -1.300 + .260 * k
            b = gi([(x - .100, y + .170), (x - .130, y - .130), (x + .130, y - .130), (x + .100, y + .170)])
            pannello(b, te[(k * 2 + j) % 3], .070, .020 + .030 * j, smusso=.044)
            sagomato([gi([(x + .118 * math.cos(math.radians(g)), y - .128 + .060 * math.sin(math.radians(g))) for g in range(0, 181, 12)])], .006, pittura("cacao", 0, lucido=0), .088 + .030 * j, .001) if j else None
    z = pannello(rett(2.86, .820, .03), pittura("crema", .16, legno=True), .040, .010, y=-.280, filo=pittura("mattone", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Lu Coppu", ALFA, 0, -.190, z, 1.90, .310, pittura("mattone", .05))
    piatta("fritto · panzerotti", ALFA, 0, -.510, z, 1.50, .135, pittura("bosco", .03))


@insegna("santamaria_cinque_colonne")
def f():
    """Ristorante: le colonne sono cinque, contate, e reggono il nome."""
    strada((3.2, 1.5))
    pi = vero("sandstone_cracks", .9, tinge=(.86, .76, .58), forza=.45, luce=1.3)
    for j, (w, y) in enumerate(((2.90, -.680), (2.78, -.600))):
        pannello(rett(w, .080, .006), pi, .110 - .020 * j, .010, y=y, smusso=.012)
    pannello(rett(2.60, .600, .005), pittura("notte", .08), .006, .010, y=-.270, smusso=.001)
    for k in range(5):
        x = -1.160 + .580 * k
        pannello(gi([(x - .110, -.540), (x + .110, -.540), (x + .092, -.010), (x - .092, -.010)]), pi, .070, .014, smusso=.030)
        for d in (-.046, 0, .046):
            scatola(.010, .460, .0016, pittura("marrone", 0, lucido=0), x + d, -.280, .0838, 0)
        pannello(rett(.290, .060, .012), pi, .084, .012, x=x, y=-.540, smusso=.016)
        pannello(rett(.260, .050, .020), pi, .080, .012, x=x, y=-.010, smusso=.018)
        pannello(rett(.300, .050, .006), pi, .090, .012, x=x, y=.035, smusso=.010)
    z = pannello(rett(2.84, .520, .008), pi, .100, .010, y=.320, smusso=.014)
    pannello(rett(2.90, .090, .008), pi, .130, .010, y=.620, smusso=.020)
    piatta("Cinque Colonne", CINZEL, 0, .395, z, 2.40, .220, pittura("bordeaux", .04), peso=900)
    piatta("ciceri e tria · orecchiette", CINZEL, 0, .160, z, 1.90, .105, pittura("notte", .02), peso=800)


costruisci_tutte()
