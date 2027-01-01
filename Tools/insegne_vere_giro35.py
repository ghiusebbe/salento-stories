"""Le insegne di Ugento, prima parte (trentacinquesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("ugento_salentinelli")
def f():
    """Enoteca: le bottiglie di guardia, sull'attenti col colbacco: le salentinelle."""
    strada((3.2, 1.7))
    ve = liscio(col("bosco"), .12, .9, 0)
    pe = granuloso((.045, .042, .045), (.10, .095, .10), 60, .012, .9)
    for k in range(6):
        x = -1.150 + .460 * k
        pannello(gi(raccorda([(x, -.300), (x + .125, -.300), (x + .125, .110), (x + .048, .230), (x + .048, .430), (x - .048, .430), (x - .048, .230), (x - .125, .110), (x - .125, -.300), (x, -.300)], .03)), ve, .090, .012, smusso=.030)
        pannello(gi(curva([(x - .120, .420), (x - .135, .600), (x - .070, .770), (x + .070, .770), (x + .135, .600), (x + .120, .420), (x, .390)])), pe, .100, .020, smusso=.034)
        tubo([(x - .085, .400, .100), (x - .05, .300, .108), (x + .05, .300, .108), (x + .085, .400, .100)], .007, metallo("ottone", .2))
        zz = pannello(rett(.190, .190, .01), pittura("carminio", .05), .004, .100, x=x, y=-.040, smusso=.001)
        for y in (-.09, -.04, .01):
            sagomato([poligono(16, .014)], .004, pittura("giallo", 0), zz, .001, x, y)
    z = pannello(rett(2.86, .600, .04), pittura("notte", .14, legno=True), .070, .050, y=-.480, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("Salentinelli", YESEVA, 0, -.400, z, 1.90, .250, pittura("crema", .05))
    piatta("vino sfuso · bottiglie", YESEVA, 0, -.650, z, 1.40, .110, pittura("giallo", .03))


@insegna("ugento_frank_senatra")
def f():
    """Pub: il microfono d'acciaio degli anni Cinquanta, che ha sentito di tutto."""
    strada((3.2, 1.7))
    ac = metallo("acciaio", .12, .1, .1)
    x = -1.000
    tubo([(x, -.300, .030), (x, -.780, .030)], .030, ac, morbido=False)
    pannello(rett(.560, .080, .035), ac, .060, .010, x=x, y=-.770, smusso=.022)
    pannello(rett(.300, .110, .04), ac, .080, .014, x=x, y=-.330, smusso=.024)
    z = pannello(spostata(ovale(.350, .510, 60, .72), x, .210), ac, .110, .012, smusso=.050)
    for k in range(7):
        xx = x - .225 + .075 * k
        h = .400 * (1 - ((xx - x) / .36) ** 2) ** .5
        for s in (-1, 1):
            pannello(rett(.036, h - .060, .016), pittura("nero", 0), .004, z - .002, x=xx, y=.210 + s * (.070 + (h - .06) / 2), smusso=.001)
    pannello(rett(.690, .110, .03), ac, .030, z - .010, x=x, y=.210, smusso=.014)
    zp = pannello(rett(1.86, .980, .05), pittura("petrolio", .14, lucido=.4), .034, .010, x=.500, filo=pittura("crema", .05), dentro=.036, spesso=.012, smusso=.008)
    piatta("Frank", DAFOE, .380, .240, zp, None, .260, pittura("crema", .05))
    piatta("Senatra", DAFOE, .580, -.040, zp, None, .260, pittura("crema", .05))
    piatta("birre · panini", OSWALD, .500, -.330, zp, 1.00, .110, pittura("giallo", .03), peso=700)


@insegna("ugento_barone")
def f():
    """Ristorante: il tovagliolo del barone, piegato a ventaglio e infilato nell'anello d'argento."""
    strada((3.2, 1.55))
    st = [stoffa(c) for c in ("crema", "bianco")]
    n = 13
    for k in range(n):
        g = math.radians(168 - 156 * k / (n - 1))
        h = .100
        p = [(.16 * math.cos(g + h * 1.2), .16 * math.sin(g + h * 1.2)), (.16 * math.cos(g - h * 1.2), .16 * math.sin(g - h * 1.2)), (1.420 * math.cos(g - h), 1.060 * math.sin(g - h)), (1.430 * math.cos(g), 1.090 * math.sin(g)), (1.420 * math.cos(g + h), 1.060 * math.sin(g + h))]
        pannello(gi([(x, y - .360) for x, y in p]), st[k % 2], .016, .010 + .005 * k, smusso=.003)
    z = pannello(rett(2.20, .560, .28), pittura("bordeaux", .12, lucido=.5), .040, .084, y=-.420, filo=metallo("oro", .2), dentro=.032, spesso=.013, smusso=.012)
    piatta("Barone", CINZEL, 0, -.340, z, 1.56, .250, pittura("crema", .05), peso=900)
    piatta("cucina salentina", CINZEL, 0, -.570, z, 1.20, .095, pittura("ocra", .02), peso=900)
    figura_("queen-crown", 0, .270, .088, .420, pittura("bordeaux", .04), d=.010)


@insegna("ugento_alba_rossa")
def f():
    """Macelleria: l'alba rossa, coi raggi che partono da dietro il bancone."""
    strada((3.2, 1.6))
    for k in range(15):
        g = math.radians(6 + 168 * k / 14)
        l = 1.0 if k % 2 == 0 else .86
        h = .045
        p = [(.60 * math.cos(g + h), .60 * math.sin(g + h)), (.60 * math.cos(g - h), .60 * math.sin(g - h)), (1.420 * l * math.cos(g - h * .8), 1.140 * l * math.sin(g - h * .8)), (1.420 * l * math.cos(g + h * .8), 1.140 * l * math.sin(g + h * .8))]
        pannello(gi([(x, y - .400) for x, y in p]), pittura("arancio" if k % 2 else "giallo", .07, lucido=.4), .030, .010 + .002 * (k % 2), smusso=.008)
    z = pannello(gi([(.720 * math.cos(math.radians(g)), .720 * math.sin(math.radians(g)) - .400) for g in range(0, 181, 4)]), pittura("rosso", .08, lucido=.5), .070, .014, smusso=.026)
    figura_("cow", 0, .030, z, .520, pittura("crema", .04), d=.008)
    zp = pannello(rett(2.86, .560, .04), pittura("bordeaux", .14, lucido=.4), .100, .012, y=-.480, filo=pittura("crema", .05), dentro=.028, spesso=.012, smusso=.012)
    piatta("Alba Rossa", ALFA, 0, -.400, zp, 2.00, .230, pittura("crema", .05))
    piatta("bombette · salsiccia", ALFA, 0, -.640, zp, 1.44, .105, pittura("giallo", .03))


@insegna("ugento_il_trifoglio")
def f():
    """Fiori: il trifoglio, tre foglie a cuore. La quarta la stanno ancora cercando."""
    strada((3.2, 1.7))
    x0, y0 = -.900, .140
    fo = pittura("verde", .07, lucido=.5)
    tubo([(x0, y0, .030), (x0 + .05, -.36, .030), (x0 + .20, -.78, .030)], .034, fo)
    cu = [(0, 0), (.20, .22), (.44, .36), (.60, .20), (.52, .0), (.60, -.20), (.44, -.36), (.20, -.22)]
    for k, g in enumerate((90, 200, 340)):
        z = pannello(gi(spostata(curva(cu), x0, y0, g)), fo, .060, .012 + .003 * k, smusso=.026)
        sagomato([gi(spostata(curva([(.10, .0), (.28, .17), (.40, .18), (.36, .0), (.40, -.18), (.28, -.17)]), x0, y0, g))], .0016, pittura("menta", .03), z - .0005, .0003)
    zp = pannello(rett(1.72, .800, .05), pittura("bosco", .14, legno=True), .034, .010, x=.560, y=-.200, filo=pittura("crema", .05), dentro=.032, spesso=.012, smusso=.008)
    piatta("Il Trifoglio", LECKERLI, .580, -.110, zp, 1.44, .250, pittura("crema", .05))
    piatta("fiori · piante", LECKERLI, .580, -.400, zp, .96, .120, pittura("giallo", .03))


@insegna("ugento_due_pomodori")
def f():
    """Pizzeria: due pomodori, contati. Uno dice due e l'altro dice pomodori."""
    strada((3.2, 1.6))
    ro = liscio(col("rosso"), .12, .95, .03)
    ve = pittura("bosco", .05, lucido=.4)
    for x, w, h in ((-.920, .500, .470), (.480, .940, .560)):
        z = pannello(gi(spostata(curva([(0, h * .92), (w * .45, h), (w * .92, h * .55), (w, -h * .1), (w * .72, -h * .80), (0, -h), (-w * .72, -h * .80), (-w, -h * .1), (-w * .92, h * .55), (-w * .45, h)]), x, .0)), ro, .110, .012, smusso=.056)
        for k in range(5):
            g = (200, 245, 295, 340, 90)[k]
            l = .300 if k < 4 else .190
            pannello(gi(spostata(curva([(0, .045), (l * .5, .055), (l, 0), (l * .5, -.055), (0, -.045)]), x, h * .96, g)), ve, .018, z - .006 + .003 * k, smusso=.007)
        tubo([(x, h * .94, z + .012), (x + .03, h + .12, z + .02), (x + .09, h + .19, z)], .026, ve)
    piatta("Due", OLEO, -.920, -.060, .1226, None, .290, pittura("panna", .05))
    piatta("Pomodori", OLEO, .480, .050, .1226, 1.44, .280, pittura("panna", .05))
    piatta("pizze · rustici", OLEO, .480, -.215, .1226, 1.10, .115, pittura("giallo", .03))
    piatta("panzerotti", OLEO, .480, -.375, .1226, None, .110, pittura("giallo", .03))


@insegna("ugento_permanent_stock")
def f():
    """Intimo: i boxer stesi, larghi come la porta, a pois. Lo stock è permanente."""
    strada((3.2, 1.55))
    a = gi(raccorda([(0, .560), (1.10, .560), (1.42, -.640), (.20, -.700), (0, -.330), (-.20, -.700), (-1.42, -.640), (-1.10, .560), (0, .560)], .05))
    z = pannello(a, stoffa("azzurro"), .040, .012, smusso=.016)
    b = largo_(a, -.060)
    for j in range(9):
        for k in range(15):
            x, y = -1.36 + .200 * k + (.10 if j % 2 else 0), .30 - .125 * j
            if O.nel_pieno(x, y, [b]) and not (abs(x) < 1.02 and -.300 < y < .260):
                sagomato([poligono(20, .024)], .0016, pittura("panna", 0, lucido=0), z, .0002, x, y)
    ze = pannello(rett(2.30, .250, .02), stoffa("notte"), .050, .012, y=.560, smusso=.014)
    piatta("intimo · pigiami · casa", FREDOKA, 0, .560, ze, 1.70, .130, pittura("giallo", .02, lucido=0))
    piatta("Permanent", FREDOKA, 0, .140, z + .0003, 1.60, .240, pittura("notte", .04, lucido=0))
    piatta("Stock", FREDOKA, 0, -.140, z + .0003, None, .240, pittura("carminio", .04, lucido=0))
    for s in (-1, 1):
        tubo([(s * 1.395, -.570, z), (s * .86, -.600, z), (s * .245, -.625, z)], .007, pittura("panna", 0))


@insegna("ugento_peluche")
def f():
    """Tabacchi: l'orso di peluche che sbircia da sopra la targa. Lui non fuma."""
    strada((3.2, 1.65))
    pe = granuloso((.62, .38, .19), (.44, .25, .11), 50, .012, .95)
    ch = granuloso((.90, .74, .52), (.80, .62, .40), 50, .010, .95)
    ne = liscio((.02, .018, .018), .1, 1., 0)
    for s in (-1, 1):
        pannello(poligono(40, .215), pe, .070, .010, x=s * .440, y=.530, smusso=.034)
        pannello(poligono(40, .125), ch, .020, .072, x=s * .440, y=.530, smusso=.009)
    z = pannello(ovale(.640, .560, 60), pe, .100, .014, y=.160, smusso=.050)
    pannello(ovale(.270, .200, 40), ch, .050, z - .012, y=.060, smusso=.026)
    pannello(ovale(.085, .060, 30), ne, .030, z + .030, y=.140, smusso=.015)
    for s in (-1, 1):
        pannello(poligono(24, .046), ne, .026, z - .004, x=s * .230, y=.270, smusso=.013)
        sagomato([poligono(12, .012)], .003, pittura("bianco", 0), z + .022, .0005, s * .230 + .014, .286)
    zp = pannello(rett(2.86, .640, .06), pittura("blu", .13, lucido=.4), .060, .100, y=-.450, filo=pittura("panna", .05), dentro=.030, spesso=.012, smusso=.012)
    for s in (-1, 1):
        pannello(ovale(.190, .130, 36), pe, .060, zp - .02, x=s * .820, y=-.150, smusso=.030)
    piatta("Peluche", LILITA, 0, -.400, zp, 1.40, .240, pittura("panna", .05))
    piatta("sali e tabacchi", LILITA, 0, -.645, zp, 1.10, .115, pittura("giallo", .03))


@insegna("ugento_haus_of_barba")
def f():
    """Barbiere: il palo del barbiere, coricato per farci stare il nome."""
    strada((3.2, 1.15))
    ac = metallo("acciaio", .12, .1, .1)
    a = rett(2.30, .640, .03)
    z = pannello(a, pittura("panna", .07, lucido=.7), .090, .014, smusso=.040)
    for k in range(-2, 9):
        x = -1.30 + .360 * k
        ritaglia([gi([(x, -.40), (x + .130, -.40), (x + .480, .40), (x + .350, .40)])], a, pittura("carminio" if k % 2 else "blu", .05, lucido=.7), z, .0012, -.042)
    for s in (-1, 1):
        pannello(rett(.150, .760, .03), ac, .120, .012, x=s * 1.200, smusso=.030)
        pannello(rett(.070, .560, .03), ac, .090, .012, x=s * 1.290, smusso=.026)
        pannello(poligono(36, .130), ac, .100, .010, x=s * 1.330 - s * .03, smusso=.046)
    zp = pannello(rett(1.90, .470, .235), pittura("notte", .12, lucido=.5), .020, z + .003, filo=pittura("ocra", .05), dentro=.026, spesso=.011, smusso=.006)
    piatta("Haus of Barba", BERK, 0, .060, zp, 1.50, .190, pittura("crema", .05))
    piatta("barba · capelli", BERK, 0, -.135, zp, .96, .095, pittura("giallo", .03))


@insegna("ugento_alloro")
def f():
    """Profumeria: un ramo d'alloro solo, lungo quanto il nome, con le bacche nere."""
    strada((3.2, 1.45))
    fo = [pittura(c, .07, lucido=.5) for c in ("bosco", "verde", "oliva")]
    tubo([(-1.40, .240, .030), (-.70, .390, .034), (.10, .430, .034), (.80, .380, .034), (1.34, .250, .030)], .018, pittura("marrone", .05))
    def yy(x): return .430 - .100 * ((x - .05) / 1.35) ** 2 * 1.8
    for k in range(15):
        x = -1.24 + .172 * k
        s = 1 if k % 2 else -1
        l = .330
        b = gi(curva([(0, 0), (l * .35, .066), (l * .7, .050), (l, 0), (l * .7, -.050), (l * .35, -.066)]))
        pannello(spostata(b, x, yy(x) + s * .010, s * 42 - 8 * x), fo[k % 3], .018, .030 + .003 * (k % 4), smusso=.007)
        g = math.radians(s * 42 - 8 * x)
        tubo([(x, yy(x) + s * .010, .052), (x + l * .8 * math.cos(g), yy(x) + s * .010 + l * .8 * math.sin(g), .052)], .004, pittura("menta", 0), morbido=False)
    for x, d in ((-.98, -.100), (-.46, .110), (.06, -.110), (.58, .110), (1.06, -.110)):
        pannello(poligono(24, .046), liscio(col("notte"), .1, .9, 0), .050, .040, x=x, y=yy(x) + d, smusso=.022)
    z = pannello(rett(2.30, .640, .32), pittura("crema", .10, lucido=.3), .034, .012, y=-.340, filo=pittura("bosco", .05), dentro=.032, spesso=.012, smusso=.008)
    piatta("Alloro", PLAYBALL, 0, -.260, z, None, .270, pittura("bosco", .05), grasso=.006)
    piatta("cosmesi · profumi", YESEVA, 0, -.500, z, 1.10, .100, pittura("bordeaux", .03))


@insegna("ugento_il_meteorite")
def f():
    """Gelateria: una palla di gelato che arriva dallo spazio, con la scia e il cono che la aspetta."""
    strada((3.2, 1.7))
    def sc(q): return gi(curva([(-.90 + .0, .600 * q + .02), (-.30, .660 * q), (.60, .480 * q + .14), (1.42, .440 * q + .16), (.84, .220 * q + .06), (1.20, .10 * q), (.60, -.10 * q), (.86, -.330 * q), (.10, -.420 * q), (-.60, -.620 * q), (-.90, -.600 * q)]))
    pannello(sc(1.), pittura("carminio", .07, lucido=.5), .030, .010, smusso=.010)
    pannello(gi(curva([(-.90, .470), (-.20, .520), (.70, .420), (1.16, .440), (.62, .240), (.86, .080), (.30, -.090), (.50, -.240), (-.20, -.340), (-.90, -.480)])), pittura("arancio", .06, lucido=.5), .030, .030, smusso=.010)
    r = random.Random(6)
    b = [(.620 * (1 + .012 * math.sin(7 * 2 * math.pi * k / 60) + .02 * math.sin(3 * 2 * math.pi * k / 60)) * math.cos(2 * math.pi * k / 60), .620 * (1 + .012 * math.sin(7 * 2 * math.pi * k / 60)) * math.sin(2 * math.pi * k / 60)) for k in range(60)]
    z = pannello(spostata(gi(b), -.790, 0), granuloso((.96, .80, .80), (.88, .62, .64), 9, .012, .5), .120, .020, smusso=.060)
    for x, y, q in ((-1.06, .290, .080), (-.62, .370, .060), (-1.16, -.120, .060), (-.96, -.370, .085), (-.50, -.330, .065)):
        sagomato([poligono(30, q), poligono(30, q * .70)[::-1]], .016, granuloso((.96, .80, .80), (.88, .62, .64), 9, .012, .5), z - .008, .006, x, y)
        sagomato([poligono(30, q * .72)], .002, pittura("rosa", .04), z, .0004, x, y)
    zp = pannello(rett(1.74, .700, .05), pittura("notte", .12, lucido=.5), .030, .080, x=.540, y=-.420, filo=pittura("giallo", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Il Meteorite", CHANGO, .540, -.350, zp, 1.46, .220, pittura("panna", .05))
    piatta("gelato artigianale", CHANGO, .540, -.600, zp, 1.30, .110, pittura("giallo", .03))


@insegna("ugento_padellamalma")
def f():
    """Rosticceria: il sugo che straborda e cola giù dalla tavola. Roba da leccarsi le dita."""
    strada((3.2, 1.55))
    z = pannello(rett(2.80, 1.20, .05), vero("wood_table_worn", .6, tinge=(.50, .31, .17), forza=.5, luce=1.5), .044, .010, y=-.040, smusso=.010)
    su = liscio((.62, .085, .03), .10, 1., .04)
    g = [(-1.43, .700), (-1.43, .200)]
    r = random.Random(12)
    for k, (x, l) in enumerate(((-1.28, -.300), (-1.02, .140), (-.76, .260), (-.50, .220), (-.20, .270), (.14, .230), (.46, .265), (.76, .200), (1.04, .100), (1.29, -.480))):
        w = .075
        g += [(x - w, .300), (x - w * .9, l + .06), (x, l), (x + w * .9, l + .06), (x + w, .300), (x + .130, .345)]
    g = g[:-1] + [(1.43, .300), (1.43, .700)]
    zs = pannello(gi(raccorda(g + g[:1], .05)), su, .050, z - .014, smusso=.022)
    for x, y, q in ((-1.28, -.470, .050), (1.28, -.640, .040), (-1.24, -.610, .026)):
        pannello(poligono(24, q), su, .030, z - .004, x=x, y=y, smusso=.014)
    for k, (x, y) in enumerate(((-1.10, .560), (-.64, .480), (-.12, .570), (.36, .480), (.82, .570), (1.20, .470))):
        pannello(spostata(ovale(.110, .046, 24), x, y, 30 * k), pittura("verde", .05, lucido=.5), .014, zs - .003, smusso=.005)
    piatta("Padellamalma", PAYTONE, 0, -.060, z, 2.20, .270, pittura("crema", .05))
    piatta("pizze · rustici · panzerotti", PAYTONE, 0, -.390, z, 1.90, .125, pittura("giallo", .03))


@insegna("ugento_dante_e_beatrice")
def f():
    """Estetica: due metà dello stesso cuore, una per lui e una per lei, cucite dalla freccia."""
    strada((3.2, 1.75))
    L_ = gi([(0, .480)] + curva([(-.30, .740), (-.80, .760), (-1.20, .420), (-1.10, -.080), (-.60, -.500), (0, -.840)], False, 8) + [(-.10, -.520), (.06, -.240), (-.10, .060), (.06, .290)])
    R_ = gi([(0, .480), (.06, .290), (-.10, .060), (.06, -.240), (-.10, -.520), (0, -.840)] + curva([(0, -.840), (.60, -.500), (1.10, -.080), (1.20, .420), (.80, .760), (.30, .740), (0, .480)], False, 8)[1:-1])
    zl = pannello(spostata(L_, -.045, 0), pittura("carminio", .08, lucido=.6), .070, .012, smusso=.014)
    zr = pannello(spostata(R_, .045, 0), pittura("rosa", .08, lucido=.6), .070, .012, smusso=.014)
    oro_ = metallo("oro", .2, .1, .1)
    tubo([(-1.38, .060, .040), (1.30, .060, .040)], .018, oro_, morbido=False)
    pannello(gi([(1.44, .060), (1.22, .160), (1.27, .060), (1.22, -.040)]), oro_, .040, .020, smusso=.012)
    for k in range(3):
        for s in (-1, 1):
            pannello(gi([(-1.25 - .06 * k, .060), (-1.20 - .06 * k, .060), (-1.27 - .06 * k, .060 + s * .110), (-1.32 - .06 * k, .060 + s * .110)]), oro_, .020, .030, smusso=.005)
    piatta("Dante", DAFOE, -.600, .330, zl, .84, .250, pittura("panna", .05))
    piatta("e", DAFOE, -.560, .060, zl, None, .150, pittura("panna", .05))
    piatta("Beatrice", DAFOE, .610, .200, zr, 1.00, .260, pittura("bordeaux", .05), grasso=.006)
    piatta("bellezza", OLEO, -.480, -.220, zl, .62, .120, pittura("cipria", .02))
    piatta("benessere", OLEO, .480, -.220, zr, .68, .110, pittura("bordeaux", .02))


@insegna("ugento_meri")
def f():
    """Profumeria: lo specchio a mano della toletta, coricato, e dentro ci si vede il nome."""
    strada((3.2, 1.72))
    oro_ = metallo("oro", .25, .15, .1)
    pannello(gi(curva([(.30, .060), (.70, .050), (1.00, .100), (1.24, .060), (1.42, .0), (1.24, -.060), (1.00, -.100), (.70, -.050), (.30, -.060)])), oro_, .056, .012, smusso=.024)
    z = pannello(ovale(.930, .660, 70), oro_, .070, .012, x=-.500, smusso=.030)
    zs = pannello(ovale(.800, .530, 70), pittura("cipria", .05, lucido=.8), .006, z - .004, x=-.500, smusso=.002)
    sagomato([gi([(-1.10, .170), (-.72, .440), (-.64, .440), (-1.13, .090)])], .0012, pittura("panna", 0, lucido=.9), zs, .0002)
    for k, g in enumerate((90, 30, 150)):
        pannello(spostata(goccia(0, 0, .130, .080, 0), -.500 + .0 + .05 * math.cos(math.radians(g)), .630 + .05 * math.sin(math.radians(g)), g), oro_, .050, .030, smusso=.018)
    piatta("Meri", PLAYBALL, -.480, .020, zs + .0012, None, .330, pittura("bordeaux", .05), grasso=.007)
    piatta("cosmesi · profumi", YESEVA, -.500, -.290, zs + .0012, .96, .095, pittura("bordeaux", .02))


@insegna("ugento_quasi_centrale")
def f():
    """Caffè: la piantina del paese: la piazza è là, e noi stiamo qui, due passi più in giù."""
    strada((3.2, 1.55))
    a = rett(2.86, 1.38, .03)
    z = pannello(a, pittura("sabbia", .08, lucido=.3), .034, .010, smusso=.006)
    b = largo_(a, -.050)
    bi = pittura("bianco", .03)
    px, py = -.260, .330
    for g, l in ((8, .100), (64, .070), (118, .060), (150, .050), (-38, .070)):
        ritaglia([spostata(rett(5, l), px, py, g)], b, bi, z, .0010 + .0001 * (g % 7), 0)
    ritaglia([gi([(1.0, 1), (1.6, 1), (1.6, -.1), (1.34, .1)])], b, pittura("menta", .03), z + .0016, .0005, 0)
    sagomato([poligono(50, .190)], .0008, pittura("ocra", .04), z + .0022, .0002, px, py)
    sagomato([poligono(30, .070)], .0008, pittura("celeste", .02), z + .0032, .0002, px, py)
    piatta("piazza", JOSEFINO, px + .420, py + .225, z + .0022, None, .085, pittura("mattone", 0), peso=700)
    sx, sy = -1.050, .060
    pannello(gi(curva([(sx, sy - .260), (sx - .190, sy + .060), (sx - .190, sy + .230), (sx, sy + .350), (sx + .190, sy + .230), (sx + .190, sy + .060)])), plastica("carminio", .15, .9), .060, z + .004, smusso=.026)
    pannello(poligono(36, .090), pittura("panna", 0), .004, z + .063, x=sx, y=sy + .160, smusso=.001)
    zp = pannello(rett(2.10, .560, .05), pittura("bordeaux", .12, lucido=.4), .030, z + .005, x=.310, y=-.370, smusso=.008)
    piatta("Quasi Centrale", JOSEFINO, .310, -.290, zp, 1.80, .190, pittura("crema", .05), peso=700)
    piatta("espressino · cornetti", JOSEFINO, .310, -.500, zp, 1.30, .095, pittura("giallo", .03), peso=700)


@insegna("ugento_la_bombola")
def f():
    """Ferramenta: la bombola del gas, coricata, col rubinetto e il collare."""
    strada((3.2, 1.3))
    az = pittura("celeste", .16, lucido=.6)
    a = gi(raccorda([(0, -.540), (1.00, -.540), (1.14, 0), (1.00, .540), (-1.30, .540), (-1.42, 0), (-1.30, -.540), (0, -.540)], .16))
    for s in (-1, 1):
        pannello(rett(.100, .300, .02), az, .060, .012, x=1.190, y=s * .250, smusso=.014)
    pannello(rett(.090, .820, .02), az, .070, .012, x=1.270, smusso=.014)
    pannello(rett(.180, .140, .02), metallo("ottone", .2, .15), .070, .014, x=1.160, smusso=.024)
    z = pannello(a, az, .110, .012, smusso=.052)
    for x in (-1.020, .900):
        tubo([(x, -.535, z - .035), (x, -.47, z), (x, .47, z), (x, .535, z - .035)], .012, az, morbido=False)
    zp = pannello(rett(1.72, .800, .04), pittura("panna", .08, lucido=.4), .003, z, x=-.060, smusso=.0006)
    piatta("La Bombola", LILITA, -.060, .130, zp, 1.48, .250, pittura("rosso", .05))
    piatta("ferramenta", LILITA, -.060, -.120, zp, .98, .125, pittura("notte", .03))
    piatta("casalinghi", LILITA, -.060, -.270, zp, None, .120, pittura("notte", .03))


@insegna("ugento_sidecar")
def f():
    """Bazar: il sidecar da solo, che la moto è rimasta a casa."""
    strada((3.2, 1.55))
    ro, cr = pittura("bosco", .09, lucido=.8), metallo("acciaio", .1, .08, .08)
    ne = plastica("nero", .5, .3)
    pannello(gi([(.220, .360), (.300, .360), (.160, .720), (.070, .720)]), liscio((.72, .84, .86), .05, 1., 0), .020, .040, smusso=.006)
    pannello(rett(.560, .150, .06), vero("lacquered_cherry_wood", .5, tinge=(.50, .20, .07)), .070, .020, x=-.340, y=.370, smusso=.030)
    a = gi(curva([(1.42, .030), (1.18, .250), (.66, .370), (.24, .390), (-.64, .380), (-1.10, .360), (-1.28, .100), (-1.20, -.220), (-.70, -.330), (.50, -.330), (1.18, -.200)]))
    z = pannello(a, ro, .100, .020, smusso=.050)
    tubo([(-1.12, -.06, z - .030), (-.60, -.290, z + .001), (.50, -.290, z + .001), (1.22, -.08, z - .030)], .010, cr)
    pannello(poligono(60, .330), ne, .070, z + .004, x=-.700, y=-.400, smusso=.032)
    pannello(poligono(50, .215), cr, .020, z + .064, x=-.700, y=-.400, smusso=.010)
    pannello(poligono(30, .070), ro, .030, z + .080, x=-.700, y=-.400, smusso=.014)
    pannello(poligono(36, .090), cr, .060, .060, x=1.060, y=.290, smusso=.030)
    piatta("Sidecar", LECKERLI, .140, .140, z, 1.30, .290, pittura("crema", .05))
    piatta("casalinghi · regali", LECKERLI, .330, -.110, z, 1.10, .120, pittura("giallo", .03))


@insegna("ugento_rivendita_6")
def f():
    """Tabacchi: la pallina del lotto, col sei sottolineato, che se no pare un nove."""
    strada((3.2, 1.45))
    x = -.860
    z = pannello(poligono(90, .640), liscio(col("giallo"), .10, .95, .03), .110, .012, x=x, smusso=.056)
    zb = pannello(poligono(70, .420), pittura("bianco", .03, lucido=.8), .006, z - .002, x=x, smusso=.002)
    piatta("6", PAYTONE, x, .030, zb, None, .480, pittura("nero", .03))
    scatola(.300, .034, .003, pittura("nero", .03), x, -.290, zb, .001)
    sagomato([spostata(ovale(.170, .060, 30), x - .330, .440, 38)], .0016, pittura("crema", 0, lucido=.9), z - .010, .0005)
    zp = pannello(rett(1.76, .860, .05), pittura("notte", .13, lucido=.4), .034, .010, x=.540, filo=pittura("giallo", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Rivendita 6", LILITA, .560, .160, zp, 1.44, .240, pittura("crema", .05))
    piatta("tabacchi · giochi", LILITA, .560, -.090, zp, 1.16, .120, pittura("giallo", .03))
    piatta("ricariche", LILITA, .560, -.250, zp, None, .115, pittura("giallo", .03))


@insegna("ugento_ozen")
def f():
    """Caffè: il giardinetto zen, con la sabbia pettinata attorno ai sassi e a una tazzina."""
    strada((3.2, 1.5))
    sa = granuloso((.90, .84, .70), (.84, .77, .62), 60, .002, .9)
    le = vero("wood_table_worn", 1., tinge=(.34, .21, .12), forza=.5, luce=1.2)
    a = rett(2.72, 1.20, .02)
    z = pannello(a, sa, .030, .012, smusso=.002)
    b = largo_(a, -.030)
    P = ((-.980, .220, .170, .130), (-.720, -.300, .120, .090), (1.010, -.100, .170, .170))
    def libero(x, y, chi):
        return O.nel_pieno(x, y, [b]) and all(k == chi or ((x - q[0]) / (q[2] + .25)) ** 2 + ((y - q[1]) / (q[3] + .25)) ** 2 > 1 for k, q in enumerate(P))
    def pezzi(l, chi):
        c = []
        for p in l + [None]:
            if p and libero(p[0], p[1], chi):
                c.append((p[0], p[1], z))
            else:
                if len(c) > 3:
                    tubo(c, .0085, sa, morbido=False)
                c = []
    for k, (x, y, u, v) in enumerate(P):
        for j in range(4):
            q = .050 + .055 * j
            pezzi([(x + (u + q) * math.cos(2 * math.pi * t / 60), y + (v + q) * math.sin(2 * math.pi * t / 60)) for t in range(61)], k)
    for j in range(21):
        pezzi([(-1.34 + .0335 * t, -.580 + .058 * j + .012 * math.sin(t * .22)) for t in range(81)], 9)
    for k in (0, 1):
        x, y, u, v = P[k]
        pannello(ovale(u, v, 40, .9), granuloso((.30, .31, .32), (.20, .21, .22), 26, .002, .45), .080, z - .006, x=x, y=y, smusso=.040)
    x, y = P[2][0], P[2][1]
    pannello(poligono(50, .170), pittura("bianco", .02, lucido=.9), .030, z, x=x, y=y, smusso=.012)
    sagomato([poligono(40, .105), poligono(40, .088)[::-1]], .040, pittura("bianco", 0, lucido=.9), z + .026, .005, x, y)
    sagomato([poligono(40, .090)], .010, liscio((.20, .085, .025), .1, .9, 0), z + .026, .001, x, y)
    for s in (-1, 1):
        pannello(rett(2.86, .090, .01), le, .070, .010, y=s * .620, smusso=.010)
        pannello(rett(.090, 1.16, .01), le, .066, .010, x=s * 1.385, smusso=.010)
    zp = pannello(rett(1.20, .560, .02), vero("wood_table_worn", 1., tinge=(.34, .21, .12), forza=.4, luce=1.2), .024, z + .003, x=.120, y=.160, smusso=.006)
    piatta("Ozen", JOSEFINO, .120, .250, zp, None, .230, pittura("crema", .04), peso=700)
    piatta("caffè · cornetti", JOSEFINO, .120, .060, zp, .90, .085, pittura("giallo", .02), peso=700)
    piatta("pasticciotti", JOSEFINO, .120, -.050, zp, None, .078, pittura("giallo", .02), peso=700)


@insegna("ugento_del_ricorso")
def f():
    """Pizzeria: il martelletto del giudice. La seduta è tolta, la pizza no."""
    strada((3.2, 1.5))
    le = vero("lacquered_cherry_wood", .5, tinge=(.52, .22, .08), forza=.3, luce=1.3, lucido=.6)
    ot = metallo("ottone", .15, .1, .1)
    tubo([(-.70, .330, .060), (1.30, .570, .060)], .040, le, morbido=False)
    pannello(spostata(ovale(.100, .060, 30), 1.340, .575, 7), le, .080, .020, smusso=.034)
    g = 7
    a = spostata(rett(.400, .760, .05), -.960, .300, g)
    pannello(a, le, .120, .012, smusso=.050)
    for s in (-1, 1):
        u = math.radians(g)
        pannello(spostata(rett(.500, .130, .04), -.960 - s * .340 * math.sin(u), .300 + s * .340 * math.cos(u), g), le, .130, .012, smusso=.046)
        pannello(spostata(rett(.415, .034, .008), -.960 - s * .210 * math.sin(u), .300 + s * .210 * math.cos(u), g), ot, .126, .012, smusso=.040)
    z = pannello(rett(2.86, .640, .05), pittura("notte", .14, legno=True), .060, .010, y=-.400, filo=pittura("ocra", .05), dentro=.030, spesso=.012, smusso=.010)
    piatta("Del Ricorso", YESEVA, 0, -.310, z, 2.00, .250, pittura("crema", .05))
    piatta("pizze · rustici · panzerotti", YESEVA, 0, -.580, z, 1.70, .110, pittura("giallo", .03))


@insegna("ugento_a_catinelle")
def f():
    """Abbigliamento: il catino azzurro sotto la pioggia. Vestiti, a catinelle."""
    strada((3.2, 1.82))
    ac = liscio((.30, .58, .78), .05, 1., 0)
    for x, y in ((-1.16, .560), (-.78, .700), (-.52, .440), (-.16, .640), (.22, .480), (.56, .700), (.86, .440), (1.20, .610), (-1.00, .330), (.40, .310), (1.10, .320), (-.24, .330)):
        pannello(spostata(goccia(0, 0, .170, .090, 90), x, y), ac, .036, .010, smusso=.016)
    pl = plastica("azzurro", .2, .8)
    a = gi(raccorda([(0, -.780), (.92, -.780), (1.22, .130), (-1.22, .130), (-.92, -.780), (0, -.780)], .08))
    z = pannello(a, pl, .100, .012, smusso=.040)
    pannello(rett(2.64, .130, .06), pl, .130, .010, y=.130, smusso=.046)
    for s in (-1, 1):
        sagomato([spostata(ovale(.130, .100, 36), s * 1.300, .020), spostata(ovale(.080, .050, 36), s * 1.300, .020)[::-1]], .050, pl, .030, .018)
    piatta("A Catinelle", FREDOKA, 0, -.160, z, 1.70, .270, pittura("panna", .05))
    piatta("moda donna · uomo", FREDOKA, 0, -.460, z, 1.36, .125, pittura("giallo", .03))


@insegna("ugento_pinto_store")
def f():
    """Abbigliamento: il mantello pezzato di un cavallo pinto, steso come un tappeto."""
    strada((3.2, 1.6))
    a = gi(curva([(-1.40, .640), (-1.06, .560), (-.50, .480), (0, .520), (.50, .480), (1.06, .560), (1.40, .640), (1.43, .440), (1.16, .220), (1.12, -.160), (1.40, -.480), (1.36, -.690), (1.04, -.600), (.50, -.480), (0, -.530), (-.50, -.480), (-1.04, -.600), (-1.36, -.690), (-1.40, -.480), (-1.12, -.160), (-1.16, .220), (-1.43, .440)]))
    pl = granuloso((.94, .89, .80), (.88, .82, .72), 40, .004, .9)
    z = pannello(a, pl, .034, .012, smusso=.012)
    r = random.Random(5)
    ma = granuloso((.40, .20, .09), (.28, .13, .05), 40, .004, .9)
    for x, y, q in ((-1.16, .500, .22), (-.58, .430, .17), (.20, .470, .18), (.94, .480, .24), (1.30, .30, .13), (-1.10, -.08, .15), (1.14, -.26, .18), (-1.20, -.560, .22), (-.66, -.440, .15), (.02, -.470, .17), (.66, -.450, .17), (1.26, -.600, .10), (-1.34, .30, .08)):
        m = [(x + q * r.uniform(.72, 1.25) * math.cos(2 * math.pi * k / 9), y + q * r.uniform(.72, 1.25) * math.sin(2 * math.pi * k / 9)) for k in range(9)]
        ritaglia([gi(curva(m))], a, ma, z - .0005, .0018, -.012)
    piatta("Pinto Store", SANCREEK, 0, .080, z + .0014, 1.90, .300, pittura("nero", .05, lucido=0))
    piatta("moda · accessori", SANCREEK, 0, -.220, z + .0014, 1.30, .125, pittura("carminio", .03, lucido=0))


@insegna("ugento_causu")
def f():
    """Pasticceria: l'alzatina coi pasticciotti, sotto la campana di vetro."""
    strada((3.2, 1.7))
    x = -.960
    pannello(gi(curva([(x - .440, -.140), (x - .430, .260), (x - .260, .560), (x, .640), (x + .260, .560), (x + .430, .260), (x + .440, -.140), (x, -.140)])), liscio((.74, .86, .88), .05, 1., 0), .020, .010, smusso=.008)
    pannello(poligono(30, .050), metallo("ottone", .2), .050, .010, x=x, y=.690, smusso=.022)
    do = granuloso((.88, .60, .26), (.70, .40, .13), 10, .003, .4)
    for dx, y in ((-.270, -.040), (0, -.040), (.270, -.040), (-.135, .140), (.135, .140), (0, .320)):
        pannello(gi(raccorda([(x + dx, y - .080), (x + dx + .100, y - .080), (x + dx + .130, y + .030), (x + dx + .070, y + .085), (x + dx - .070, y + .085), (x + dx - .130, y + .030), (x + dx - .100, y - .080), (x + dx, y - .080)], .03)), do, .070, .030, smusso=.030)
    ce = pittura("bianco", .04, lucido=.8)
    pannello(rett(1.06, .090, .04), ce, .110, .010, x=x, y=-.170, smusso=.030)
    pannello(gi(curva([(x - .09, -.20), (x + .09, -.20), (x + .06, -.44), (x + .30, -.66), (x, -.70), (x - .30, -.66), (x - .06, -.44)])), ce, .080, .010, smusso=.030)
    zp = pannello(rett(1.80, .940, .05), pittura("bordeaux", .13, lucido=.4), .034, .010, x=.520, y=-.050, filo=pittura("ocra", .05), dentro=.036, spesso=.012, smusso=.008)
    piatta("Causu", LOBSTER, .520, .160, zp, None, .340, pittura("crema", .05))
    piatta("caffè · cornetti", LOBSTER, .520, -.160, zp, 1.10, .130, pittura("ocra", .03))
    piatta("pasticciotti", LOBSTER, .520, -.330, zp, None, .125, pittura("ocra", .03))


@insegna("ugento_eventualmente")
def f():
    """Fiori: il tulipano col gambo a punto interrogativo. Si vedrà."""
    strada((3.2, 1.1))
    x = -1.080
    ve = pittura("bosco", .05, lucido=.5)
    pannello(gi(curva([(x - .250, .170), (x - .170, .400), (x + .080, .440), (x + .225, .260), (x + .170, .060), (x + .050, -.030), (x + .040, -.190), (x - .050, -.190), (x - .050, .0), (x + .080, .140), (x + .110, .270), (x + .030, .345), (x - .090, .310), (x - .150, .150)], True, 8)), ve, .046, .012, smusso=.020)
    t = [(0, -.140), (.110, -.090), (.140, .060), (.130, .210), (.060, .110), (0, .220), (-.060, .110), (-.130, .210), (-.140, .060), (-.110, -.090)]
    pannello(spostata(gi(raccorda(t + t[:1], .018)), x - .190, .050, 176), pittura("carminio", .05, lucido=.6), .060, .024, smusso=.022)
    pannello(poligono(30, .085), pittura("carminio", .05, lucido=.6), .060, .014, x=x - .005, y=-.370, smusso=.028)
    z = pannello(rett(2.20, .860, .05), pittura("crema", .12, legno=True), .034, .010, x=.320, filo=pittura("bosco", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Eventualmente", LOBSTER, .320, .100, z, 1.86, .270, pittura("bosco", .05))
    piatta("fiori · piante", LOBSTER, .320, -.215, z, 1.04, .135, pittura("carminio", .03))


@insegna("ugento_annunzio")
def f():
    """Parrucchiere: l'annuncio coi bigliettini da strappare, e due se li sono già presi."""
    strada((3.2, 1.65))
    ca = pittura("bianco", .05, lucido=0)
    z = pannello(rett(2.70, .960, .004), ca, .012, .012, y=.240, smusso=.0015)
    ne = pittura("nero", 0, lucido=0)
    piatta("offresi", "CourierPrime.ttf", 0, .590, z, None, .080, pittura("ardesia", 0, lucido=0))
    piatta("Annunzio", ALFA, 0, .320, z, 1.90, .300, pittura("bordeaux", .04, lucido=0))
    piatta("taglio · colore · piega", "CourierPrime.ttf", 0, -.020, z, 1.90, .130, ne, grasso=.003)
    r = random.Random(2)
    for k in range(10):
        x = -1.215 + .270 * k
        if k in (3, 7):
            continue
        g = r.uniform(-4, 4)
        zz = pannello(spostata(rett(.250, .560, .003), x + .28 * math.sin(math.radians(g)), -.240 - .280, g), ca, .010, .011 + .0012 * (k % 3), smusso=.0012)
        piatta("Annunzio", ALFA, x - .035 + .28 * math.sin(math.radians(g)), -.520, zz, None, .050, pittura("bordeaux", 0, lucido=0), gradi=90 + g)
        piatta("vieni quando vuoi", "CourierPrime.ttf", x + .055 + .28 * math.sin(math.radians(g)), -.520, zz, .46, .042, ne, gradi=90 + g)
    for s in (-1, 1):
        pannello(poligono(30, .050), plastica("rosso", .15, .9), .034, z, x=s * 1.240, y=.620, smusso=.016)


@insegna("ugento_c_era_due_volte")
def f():
    """Gioielleria: due anelli uguali intrecciati: la stessa favola, ma due volte."""
    strada((3.2, 1.75))
    oro_ = metallo("oro", .12, .08, .08)
    for s, zt in ((-1, .040), (1, .070)):
        x = s * .560
        tubo([(x + .760 * math.cos(2 * math.pi * k / 80), -.140 + .600 * math.sin(2 * math.pi * k / 80), zt + (.030 * math.sin(2 * math.pi * k / 80 * 1) * s)) for k in range(80)], .046, oro_, chiuso=True)
        pannello(gi([(x - .130, .420), (x + .130, .420), (x + .090, .520), (x - .090, .520)]), oro_, .070, .050, smusso=.018)
        ge = liscio(col("celeste" if s < 0 else "fucsia"), .03, 1., 0)
        pannello(gi([(x - .190, .670), (x - .110, .770), (x + .110, .770), (x + .190, .670), (x, .470)]), ge, .060, .076, smusso=.022)
        sagomato([gi([(x - .170, .664), (x + .170, .664), (x + .165, .674), (x - .165, .674)])], .003, pittura("bianco", 0), .1345, .0004)
    z = pannello(rett(2.20, .620, .31), pittura("notte", .12, lucido=.5), .030, .125, y=-.140, filo=oro_, dentro=.030, spesso=.012, smusso=.008)
    piatta("C'era Due Volte", PLAYBALL, 0, -.060, z, 1.76, .230, pittura("crema", .05), grasso=.005)
    piatta("gioielli · orologi", YESEVA, 0, -.300, z, 1.04, .095, pittura("ocra", .02))


@insegna("ugento_tua")
def f():
    """Ottica: gli occhiali che si leggono da soli: una lente la T, il ponte la U, l'altra lente la A."""
    strada((3.2, 1.45))
    mo = plastica("carminio", .12, .95)
    for s, t in ((-1, "T"), (1, "A")):
        x = s * .800
        e, i = spostata(ovale(.600, .470, 60, .80), x, .120), spostata(ovale(.480, .350, 60, .80), x, .120)
        sagomato([e, i[::-1]], .070, mo, .012, .026)
        pannello(ovale(.490, .360, 60, .80), liscio((.86, .92, .93), .05, 1., 0), .008, .020, x=x, y=.120, smusso=.002)
        piatta(t, ALFA, x, .120, .028, None, .440, pittura("notte", .04))
        pannello(rett(.090, .140, .03), mo, .060, .012, x=s * 1.390, y=.240, smusso=.022)
    pannello(gi(raccorda([(-.250, .420), (-.130, .420), (-.130, .130), (0, .060), (.130, .130), (.130, .420), (.250, .420), (.250, .060), (.130, -.080), (-.130, -.080), (-.250, .060), (-.250, .420)], .03)), mo, .076, .016, smusso=.026)
    z = pannello(rett(2.30, .280, .14), pittura("notte", .10, lucido=.4), .034, .010, y=-.530, smusso=.008)
    piatta("occhiali da vista · da sole", PAYTONE, 0, -.530, z, 1.96, .130, pittura("crema", .03))


@insegna("ugento_la_puccia_pazza")
def f():
    """Rosticceria: la puccia coi capelli di rucola, un occhio grande e uno piccolo, e la lingua di prosciutto."""
    strada((3.2, 1.75))
    pa = granuloso((.90, .68, .40), (.74, .48, .22), 6, .006, .7)
    r = random.Random(8)
    ve = [pittura(c, .05, lucido=.4) for c in ("verde", "bosco", "salvia")]
    x0 = -.830
    for k in range(13):
        g = 150 - 10 * k + r.uniform(-6, 6)
        l = r.uniform(.24, .36)
        b = gi(curva([(0, -.03), (l * .3, -.08), (l * .5, -.03), (l * .75, -.07), (l, 0), (l * .75, .07), (l * .5, .03), (l * .3, .08), (0, .03)]))
        pannello(spostata(b, x0 + .50 * math.cos(math.radians(g)), .06 + .46 * math.sin(math.radians(g)), g), ve[k % 3], .016, .010 + .004 * (k % 4), smusso=.006)
    z = pannello(ovale(.600, .560, 60, .94), pa, .110, .014, x=x0, y=-.040, smusso=.052)
    for dx, y, q, p in ((-.200, .170, .170, .060), (.190, .190, .110, .048)):
        pannello(poligono(36, q), pittura("bianco", .02, lucido=.9), .030, z - .004, x=x0 + dx, y=y, smusso=.012)
        pannello(poligono(24, p), pittura("nero", 0, lucido=.9), .010, z + .024, x=x0 + dx + .040, y=y - .030 if dx < 0 else y + .030, smusso=.004)
    sagomato([gi(curva([(x0 - .350, -.140), (x0, -.200), (x0 + .360, -.090), (x0 + .220, -.330), (x0, -.390), (x0 - .230, -.330)]))], .004, pittura("bordeaux", 0), z, .001)
    pannello(gi(curva([(x0 - .02, -.240), (x0 + .240, -.210), (x0 + .310, -.440), (x0 + .240, -.650), (x0 + .100, -.650), (x0 + .020, -.440)])), pittura("salmone", .04, lucido=.7), .026, z + .004, smusso=.011)
    zp = pannello(rett(1.64, .940, .05), pittura("viola", .13, lucido=.4), .034, .010, x=.610, y=-.060, filo=pittura("giallo", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("La Puccia", BANGERS, .620, .190, zp, 1.24, .260, pittura("panna", .05), gradi=-3)
    piatta("Pazza", BANGERS, .620, -.120, zp, None, .240, pittura("giallo", .05), gradi=4)
    piatta("pucce · rustici", LILITA, .620, -.370, zp, 1.06, .120, pittura("panna", .03))


@insegna("ugento_venerdi_lab")
def f():
    """Parrucchiere: la beuta del laboratorio, col colore nuovo che bolle e fa schiuma."""
    strada((3.2, 1.7))
    x = -.900
    ve = liscio((.80, .88, .90), .05, 1., 0)
    a = gi(raccorda([(x, -.780), (x + .520, -.780), (x + .130, .120), (x + .130, .500), (x - .130, .500), (x - .130, .120), (x - .520, -.780), (x, -.780)], .06))
    z = pannello(a, ve, .060, .012, smusso=.024)
    b = largo_(a, -.044)
    ritaglia([gi([(x - 1, -.9), (x + 1, -.9), (x + 1, -.200), (x - 1, -.200)])], b, liscio(col("fucsia"), .08, .95, .02), z - .001, .003, 0)
    for k in range(4):
        scatola(.130, .012, .002, pittura("bianco", 0), x - .300 + .060 * k + .0, -.640 + .130 * k, z + .002, 0)
    for dx, y, q in ((.10, -.50, .050), (.22, -.62, .034), (.02, -.34, .036), (.18, -.32, .024)):
        sagomato([poligono(24, q), poligono(24, q * .72)[::-1]], .003, pittura("cipria", 0), z + .002, .0006, x + dx, y)
    pannello(rett(.350, .070, .03), ve, .080, .010, x=x, y=.510, smusso=.026)
    for dx, y, q, c in ((-.060, .600, .100, "fucsia"), (.090, .630, .080, "rosa"), (.010, .730, .070, "rosa"), (.200, .720, .040, "fucsia"), (-.150, .740, .036, "rosa")):
        pannello(poligono(30, q), pittura(c, .03, lucido=.7), .050, .020, x=x + dx, y=y, smusso=.022)
    zp = pannello(rett(1.72, .900, .05), pittura("notte", .12, lucido=.5), .034, .010, x=.560, y=-.100, filo=pittura("fucsia", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Venerdì", AUDIO, .570, .140, zp, 1.36, .220, pittura("crema", .04))
    piatta("LAB", AUDIO, .570, -.120, zp, None, .190, pittura("fucsia", .04))
    piatta("taglio · colore · piega", JOSEFINO, .570, -.370, zp, 1.30, .100, pittura("crema", .02), peso=700)


costruisci_tutte()
