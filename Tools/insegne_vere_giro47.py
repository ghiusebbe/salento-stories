"""Le insegne di Maglie, prima parte (quarantasettesimo giro, gennaio 2027): una funzione per insegna.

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


def targa(x, y, w, h, fondo, filo, righe, legno=False, r=.05, z=.010, d=.034):
    """La targa col filo dipinto e le sue righe: (testo, carattere, quanto sta su, larghezza, altezza, colore)."""
    zt = pannello(rett(w, h, r), pittura(fondo, .13, lucido=.35, legno=legno), d, z, x=x, y=y, filo=pittura(filo, .05), dentro=.030, spesso=.012, smusso=.008)
    for t, c, dy, larg, alt, colore in righe:
        piatta(t, c, x, y + dy, zt, larg, alt, pittura(colore, .04))
    return zt


def stella(x, y, punte, r1, r2, gira=90):
    """Una stella a punte: r1 fuori, r2 nelle rientranze."""
    return [(x + (r1 if j % 2 == 0 else r2) * math.cos(math.radians(gira + 180 * j / punte)), y + (r1 if j % 2 == 0 else r2) * math.sin(math.radians(gira + 180 * j / punte))) for j in range(2 * punte)]


def occhi(x, y, passo, q, z, guarda=(0, 0)):
    """Due occhi tondi: q il raggio, passo la mezza distanza, guarda dove stanno le pupille."""
    for s in (-1, 1):
        sagomato([poligono(28, q)], .006, pittura("bianco", 0), z, .001, x + s * passo, y)
        sagomato([poligono(20, q * .5)], .004, pittura("nero", 0), z + .006, .001, x + s * passo + guarda[0], y + guarda[1])


def segno(punti, largo, mat, z, d=.004):
    """Una riga dipinta, morbida, che passa per i punti."""
    sagomato([gi(riga(curva(punti, False, 6), largo))], d, mat, z, .0008)


@insegna("maglie_joay_bistrot")
def f():
    """Ristorante: la pentola che ride di gioia e fa saltare il coperchio."""
    strada((3.2, 1.9))
    x = -.900
    ro = pittura("rosso", .03, lucido=.9)
    for s in (-1, 1):
        sagomato([spostata(rett(.260, .180, .07), x + s * .540, -.160), spostata(rett(.160, .090, .04), x + s * .540, -.160)[::-1]], .050, ro, .040, .020)
    z = pannello(gi(raccorda([(x - .500, .060), (x + .500, .060), (x + .460, -.780), (x - .460, -.780)], .12)), ro, .140, .024, smusso=.056)
    pannello(rett(1.060, .070, .03), ro, .160, .024, x=x, y=.060, smusso=.030)
    occhi(x, -.180, .160, .070, z, (0, .014))
    pannello(gi(curva([(x - .220, -.360), (x, -.400), (x + .220, -.360), (x + .120, -.600), (x - .120, -.600)])), pittura("bordeaux", 0), .010, z, smusso=.003)
    pannello(ovale(.100, .050, 26), pittura("rosa", 0), .012, z + .006, x=x, y=-.570, smusso=.004)
    m = lambda p: gi(spostata(p, x + .060, .460, 18))
    pannello(m([(.500 * math.cos(math.radians(g)), .200 * math.sin(math.radians(g))) for g in range(0, 181, 6)]), ro, .110, .020, smusso=.046)
    pannello(m(spostata(rett(1.060, .060, .028), 0, -.010)), ro, .130, .018, smusso=.026)
    pannello(m(spostata(poligono(28, .070), 0, .240)), pittura("nero", 0, lucido=.7), .090, .030, smusso=.030)
    for u, v, c in ((-.400, .300, "giallo"), (-.160, .240, "verde"), (.160, .240, "arancio"), (.440, .300, "giallo")):
        pannello(stella(x + u, v, 5, .070, .032), pittura(c, 0), .030, .020, smusso=.008)
    targa(.700, -.040, 1.440, .900, "giallo", "carminio", (("Joay", PAYTONE, .230, None, .260, "carminio"), ("Bistrot", PAYTONE, -.050, None, .170, "carminio"), ("cucina salentina", PAYTONE, -.310, 1.120, .120, "bordeaux")))


@insegna("maglie_mucu")
def f():
    """Abbigliamento: la mucca alla moda: le macchie gliele ha disegnate lo stilista, e al collo porta la cravatta."""
    strada((3.2, 1.9))
    x = -.920
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(.230, .560), (.360, .820), (.440, .800), (.400, .600), (.300, .480)])]), pittura("sabbia", 0, lucido=.6), .060, .020, smusso=.024)
        pannello(gi([(x + s * u, v) for u, v in curva([(.280, .440), (.540, .520), (.620, .400), (.480, .280), (.290, .300)])]), pittura("bianco" if s < 0 else "nero", 0, lucido=.3), .060, .026, smusso=.024)
    z = pannello(gi(curva([(x - .320, .560), (x, .640), (x + .320, .560), (x + .320, .200), (x + .220, -.100), (x - .220, -.100), (x - .320, .200)])), pittura("bianco", .02, lucido=.4), .120, .034, smusso=.050)
    pannello(gi(curva([(x + .060, .520), (x + .240, .500), (x + .250, .300), (x + .130, .240), (x + .030, .360)])), pittura("nero", 0, lucido=.4), .006, z - .001, smusso=.002)
    occhi(x, .380, .150, .058, z + .004, (0, 0))
    zm = pannello(ovale(.270, .170, 44), pittura("rosa", .0, lucido=.6), .050, z - .010, x=x, y=-.020, smusso=.022)
    for s in (-1, 1):
        sagomato([ovale(.030, .044, 18)], .003, pittura("bordeaux", 0), zm, .0005, x + s * .100, .030)
    segno([(x - .120, -.080), (x, -.120), (x + .120, -.080)], .020, pittura("bordeaux", 0), zm)
    for s in (-1, 1):
        pannello(gi([(x, -.200), (x + s * .260, -.150), (x + s * .200, -.420)]), pittura("bianco", .0, lucido=.2), .060, .040 + (.002 if s > 0 else 0), smusso=.018)
    cr = pittura("fucsia", 0, lucido=.6)
    pannello(gi([(x - .070, -.200), (x + .070, -.200), (x + .044, -.330), (x - .044, -.330)]), cr, .050, .070, smusso=.018)
    pannello(gi([(x - .046, -.340), (x + .046, -.340), (x + .110, -.740), (x, -.860), (x - .110, -.740)]), cr, .050, .068, smusso=.020)
    targa(.680, -.040, 1.480, .880, "nero", "fucsia", (("MUCU", BOWLBY, .110, 1.200, .290, "crema"), ("moda donna · uomo", OSWALD, -.230, 1.160, .135, "fucsia")))


@insegna("maglie_crassico")
def f():
    """Bar: il busto antico col tovagliolo e la tazzina: il classico non passa mai di moda."""
    strada((3.2, 1.9))
    x = -.920
    ma = pittura("bianco", .06, lucido=.3)
    pannello(rett(.700, .140, .02), ma, .140, .014, x=x, y=-.800, smusso=.030)
    pannello(gi(curva([(x - .440, -.720), (x - .400, -.420), (x - .160, -.260), (x + .160, -.260), (x + .400, -.420), (x + .440, -.720)])), ma, .120, .016, smusso=.044)
    pannello(rett(.240, .340, .06), ma, .100, .020, x=x, y=-.220, smusso=.040)
    z = pannello(ovale(.270, .350, 50), ma, .130, .030, x=x, y=.220, smusso=.054)
    for k, (u, v) in enumerate(((-.260, .380), (-.190, .520), (-.070, .600), (.070, .600), (.190, .520), (.260, .380), (-.130, .460), (.0, .490), (.130, .460))):
        pannello(poligono(24, .105), ma, .110, .050 + .002 * k, x=x + u, y=v, smusso=.044)
    for s in (-1, 1):
        for k in range(4):
            pannello(gi([(x + s * (u - x), v) for u, v in spostata(curva([(0, 0), (.060, .036), (.150, 0), (.060, -.036)]), x + .250 - .060 * k, .440 + .085 * k, 110 + 14 * k)]), metallo("oro", .1, .1, .1), .030, .164 + .002 * k, smusso=.011)
        pannello(ovale(.050, .026, 18), pittura("grigio", 0), .006, z - .002, x=x + s * .105, y=.260, smusso=.002)
    pannello(gi(raccorda([(x - .026, .250), (x + .026, .250), (x + .050, .110), (x - .050, .110)], .016)), ma, .040, z - .006, smusso=.016)
    segno([(x - .070, .020), (x, .000), (x + .080, .030)], .022, pittura("grigio", 0), z - .004)
    ce = pittura("carminio", .0, lucido=1.)
    sagomato([spostata(ovale(.090, .080, 26), x + .200, -.440), spostata(ovale(.050, .046, 26), x + .194, -.440)[::-1]], .040, ce, .150, .012)
    pannello(gi(curva([(x - .190, -.330), (x + .190, -.330), (x + .150, -.540), (x, -.590), (x - .150, -.540)])), ce, .080, .140, smusso=.034)
    targa(.680, -.040, 1.480, .880, "petrolio", "ocra", (("Classico", CINZEL, .110, 1.260, .210, "crema"), ("caffè · aperitivi", CINZEL, -.220, 1.100, .120, "giallo")))


@insegna("maglie_molea")
def f():
    """Cartoleria: la mola di pietra che tempera la matita: gira, e vengono fuori i riccioli."""
    strada((3.2, 1.85))
    x = -.980
    pi = granuloso((.78, .74, .66), (.58, .54, .46), 16, .010, .95)
    z = pannello(poligono(70, .520), pi, .150, .014, x=x, y=.060, smusso=.036)
    for k in range(12):
        g = math.radians(30 * k)
        tubo([(x + .140 * math.cos(g), .060 + .140 * math.sin(g), z), (x + .440 * math.cos(g + .24), .060 + .440 * math.sin(g + .24), z)], .010, pittura("tortora", 0), morbido=False)
    pannello(poligono(4, .110), vero("oak_veneer_01", .3, tinge=(.66, .44, .26)), .030, z, x=x, y=.060, gradi=45, smusso=.010)
    m = lambda p: gi(spostata(p, x + .320, .440, 24))
    pannello(m([(0, 0), (.070, .026), (.070, -.026)]), pittura("nero", 0), .030, z + .016, smusso=.008)
    pannello(m([(.060, .022), (.220, .076), (.220, -.076), (.060, -.022)]), vero("oak_veneer_01", .3, tinge=(.88, .68, .44)), .080, z + .006, smusso=.018)
    for j, (a, b, c) in enumerate(((.076, .026, "ocra"), (.026, -.026, "giallo"), (-.026, -.076, "ocra"))):
        pannello(m([(.215, a), (.880, a), (.880, b), (.215, b)]), pittura(c, .02, lucido=.8), .080, z + .006 + .002 * (j == 1), smusso=.014)
    pannello(m([(.875, .078), (.970, .078), (.970, -.078), (.875, -.078)]), metallo("acciaio", .1), .084, z + .006, smusso=.016)
    for k, (u, v) in enumerate(((.360, -.300), (.180, -.560), (-.140, -.700), (-.420, -.560))):
        pannello(gi([(x + u + q * math.cos(math.radians(g)), v + q * math.sin(math.radians(g))) for q, g in [(.110, 30 + 24 * i) for i in range(11)] + [(.050, 270 - 24 * i) for i in range(11)]]), vero("oak_veneer_01", .3, tinge=(.90, .70, .46)), .030, .020 + .002 * k, smusso=.010)
    targa(.700, -.400, 1.440, .860, "blu", "crema", (("Molea", LILITA, .110, 1.120, .290, "crema"), ("cartoleria · scuola", LILITA, -.215, 1.200, .125, "giallo")), z=.030)


@insegna("maglie_outret_trandy")
def f():
    """Abbigliamento: il cartellino col prezzo tagliato tre volte, e lui che se ne vanta."""
    strada((3.2, 1.9))
    x = -.900
    m = lambda p: gi(spostata(p, x, -.040, -8))
    a = m(raccorda([(-.420, -.760), (.420, -.760), (.420, .420), (.200, .700), (-.200, .700), (-.420, .420)], .06))
    z = pannello(a, pittura("giallo", .03, lucido=.5), .050, .020, smusso=.020)
    sagomato([largo_(a, -.040), largo_(a, -.054)[::-1]], .004, pittura("carminio", 0), z, .001)
    q = lambda u, v: spostata([(u, v)], x, -.040, -8)[0]
    o = q(0, .560)
    sagomato([spostata(poligono(30, .070), *o), spostata(poligono(30, .036), *o)[::-1]], .012, metallo("ottone", .1, .1, .1), z, .004)
    tubo([(*o, z + .014), (o[0] + .060, .720, .080), (o[0] + .260, .880, .040)], .014, corda_())
    for s in (-1, 1):
        e = q(s * .150, .330)
        sagomato([poligono(26, .070)], .005, pittura("bianco", 0), z, .001, *e)
        sagomato([poligono(20, .036)], .004, pittura("nero", 0), z + .005, .001, e[0] + .008, e[1])
    segno([q(-.140, .180), q(0, .120), q(.140, .180)], .026, pittura("nero", 0), z)
    for k, (t, y, h) in enumerate((("90", -.020, .120), ("60", -.190, .120), ("30", -.360, .120))):
        o = q(0, y)
        piatta("€ " + t, OSWALD, o[0], o[1], z, None, h, pittura("nero", 0), gradi=-8, peso=500)
        tubo([(*q(-.200, y - .030), z + .006), (*q(.200, y + .030), z + .006)], .011, pittura("carminio", 0), morbido=False)
    o = q(0, -.590)
    piatta("€ 9", OSWALD, o[0], o[1], z, None, .200, pittura("carminio", 0), gradi=-8, peso=700)
    targa(.700, -.040, 1.440, .900, "carminio", "giallo", (("Outlet", SHRIK, .230, 1.000, .210, "crema"), ("Trendy", SHRIK, -.050, 1.140, .220, "giallo"), ("moda donna · uomo", OSWALD, -.310, 1.120, .120, "crema")))


@insegna("maglie_arghilo")
def f():
    """Abbigliamento: il gomitolo che si chiede «a chi lo do?», con il filo che fa la «ò»."""
    strada((3.2, 1.8))
    x = -.900
    ro = pittura("viola", .03, lucido=.3)
    z = pannello(poligono(60, .520), ro, .130, .020, x=x, y=.120, smusso=.058)
    for k, g in enumerate((20, 20, 20, -50, -50, -50, 75, 75)):
        e = (-.24, 0, .24, -.24, 0, .24, -.12, .14)[k]
        p = []
        for i in range(13):
            t = -1 + 2 * i / 12
            l = math.sqrt(max(0, .480 ** 2 - e * e))
            a = spostata([(t * l, e + .060 * (1 - t * t) * (1 if e >= 0 else -1))], x, .120, g)[0]
            p.append((*a, z - .006 - .030 * abs(t) ** 3 + .0005 * k))
        tubo(p, .018, pittura("lilla" if k % 2 else "fucsia", .02))
    occhi(x, .200, .160, .068, z + .014, (.014, 0))
    segno([(x - .060, .010), (x + .030, .020), (x + .100, .000)], .028, pittura("crema", 0), z + .014)
    tubo([(x - .100, -.380, .060), (x - .300, -.560, .030), (x - .100, -.700, .030), (x + .240, -.640, .030), (x + .500, -.700, .030), (x + .800, -.680, .030), (x + 1.300, -.700, .030), (x + 2.100, -.660, .030)], .020, pittura("viola", .03))
    piatta("?", LILITA, x + .600, .520, .012, None, .240, pittura("fucsia", 0))
    targa(.700, -.020, 1.420, .880, "viola", "crema", (("Arghilò", LECKERLI, .110, 1.200, .270, "crema"), ("moda donna · uomo", OSWALD, -.235, 1.140, .130, "giallo")))


@insegna("maglie_zerododici_of_benettone")
def f():
    """Abbigliamento: il metro da sarta per i piccoli: da zero a dodici, con la felpa appesa in cima."""
    strada((3.2, 1.9))
    x = -1.140
    z = pannello(rett(.420, 1.760, .03), pittura("giallo", .03, lucido=.5), .040, .012, x=x, smusso=.012)
    for k in range(13):
        y = -.800 + .1333 * k
        scatola(.180 if k % 3 == 0 else .090, .014, .003, pittura("nero", 0), x - .200 + (.090 if k % 3 == 0 else .045), y, z, 0)
        if k % 3 == 0:
            piatta(str(k), OSWALD, x + .100, y, z, None, .100, pittura("carminio", 0), peso=600)
    def omino(u, y, q, c, j):
        pe = pittura("salmone", 0, lucido=.3)
        for s in (-1, 1):
            pannello(rett(.070 * q, .240 * q, .03 * q), pittura("blu", 0), .060, .020, x=u + s * .060 * q, y=y + .110 * q, smusso=.022)
            pannello(spostata(rett(.090 * q, .280 * q, .04 * q), u + s * .190 * q, y + .400 * q, s * 24), pittura(c, 0), .060, .022 + .001 * s, smusso=.026 * q)
        pannello(gi(raccorda([(u - .140 * q, y + .190 * q), (u + .140 * q, y + .190 * q), (u + .150 * q, y + .540 * q), (u - .150 * q, y + .540 * q)], .05 * q)), pittura(c, 0), .090, .024, smusso=.030 * q)
        zt = pannello(poligono(36, .150 * q), pe, .100, .024, x=u, y=y + .690 * q, smusso=.040 * q)
        pannello(gi([(u + .160 * q * math.cos(math.radians(g)), y + (.720 + .140 * math.sin(math.radians(g))) * q) for g in range(0, 181, 10)]), pittura(("marrone", "arancio", "nero")[j], 0), .110, .026, smusso=.030 * q)
        occhi(u, y + .680 * q, .052 * q, .028 * q, zt, (0, 0))
    omino(-.700, -.840, .700, "carminio", 0)
    omino(-.350, -.840, 1.000, "verde", 1)
    omino(.040, -.840, 1.400, "azzurro", 2)
    targa(.940, .120, 1.000, 1.060, "verde", "crema", (("Zero", FREDOKA, .360, None, .170, "crema"), ("dodici", FREDOKA, .140, None, .190, "giallo"), ("of Benettone", FREDOKA, -.130, .840, .110, "crema"), ("moda donna · uomo", OSWALD, -.380, .840, .090, "crema")))


@insegna("maglie_colucci_spordswear")
def f():
    """Abbigliamento: la tuta che fa ginnastica da sola, con la fascia di spugna sul collo."""
    strada((3.2, 1.9))
    x = -.920
    bl = pittura("blu", .02, lucido=.3)
    for s in (-1, 1):
        p = curva([(x + s * .200, .340), (x + s * .460, .460), (x + s * .440, .800)], False, 8)
        pannello(gi(riga(p, .150)), bl, .090, .020, smusso=.040)
        tubo([(u, v, .112) for u, v in p[2:-2]], .016, pittura("bianco", 0))
        pannello(rett(.170, .060, .02), pittura("bianco", 0), .100, .018, x=x + s * .440, y=.790, smusso=.026)
    for s, g in ((-1, [(-.100, -.200), (-.180, -.500), (-.160, -.800)]), (1, [(.100, -.200), (.440, -.260), (.420, -.640)])):
        p = curva([(x + u, v) for u, v in g], False, 8)
        pannello(gi(riga(p, .180)), bl, .090, .020 + .001 * s, smusso=.044)
        tubo([(u, v, .114) for u, v in p[2:-2]], .016, pittura("bianco", 0))
        pannello(rett(.280, .100, .046), pittura("carminio", 0, lucido=.7), .100, .030, x=p[-1][0] + s * .050, y=p[-1][1] - .030, smusso=.036)
    z = pannello(gi(raccorda([(x - .260, .400), (x + .260, .400), (x + .230, -.240), (x - .230, -.240)], .06)), bl, .120, .024, smusso=.050)
    scatola(.014, .600, .004, pittura("bianco", 0), x, .080, z, 0)
    pannello(rett(.340, .100, .04), pittura("bianco", 0, lucido=0), .130, .030, x=x, y=.430, smusso=.040)
    piatta("9", ALFA, x + .120, .160, z, None, .150, pittura("giallo", 0))
    targa(.700, -.040, 1.440, .900, "blu", "crema", (("Collucci", BANGERS, .230, 1.160, .230, "giallo"), ("Sportswear", BANGERS, -.050, 1.160, .170, "crema"), ("moda donna · uomo", OSWALD, -.310, 1.120, .120, "giallo")))


@insegna("maglie_shoas_kids")
def f():
    """Calzature: le scarpine coi lacci annodati fra loro: lo scherzo più vecchio della scuola."""
    strada((3.2, 1.6))
    for k, (x, c, g) in enumerate(((-1.060, "carminio", 1), (-.380, "azzurro", 1))):
        co = pittura(c, .02, lucido=.6)
        z = pannello(gi(curva([(x - .250, .440), (x - .020, .440), (x + .030, .220), (x + .220, .120), (x + .290, -.020), (x + .270, -.120), (x - .270, -.120), (x - .280, .100)])), co, .120, .030 + .004 * k, smusso=.048)
        pannello(rett(.600, .090, .04), pittura("bianco", 0, lucido=.6), .140, .030 + .004 * k, x=x + .005, y=-.140, smusso=.034)
        occhi(x + .120, .060, .050, .038, z, (.008, 0))
        for j in range(3):
            tubo([(x - .090 + .030 * j, .380 - .080 * j, z - .002), (x + .050 + .040 * j, .400 - .100 * j, z - .006)], .014, pittura("bianco", 0), morbido=False)
    tubo([(-1.020, .420, .150), (-.900, .600, .150), (-.740, .560, .160), (-.700, .500, .170), (-.560, .580, .160), (-.440, .580, .150), (-.380, .430, .150)], .018, pittura("bianco", 0))
    for s in (-1, 1):
        sagomato([gi(spostata(ovale(.110, .056, 24), -.710 + s * .100, .640, s * 24)), gi(spostata(ovale(.080, .030, 24), -.710 + s * .100, .640, s * 24))[::-1]], .024, pittura("bianco", 0), .150 + (.002 if s > 0 else 0), .009)
    targa(.740, .160, 1.300, .860, "arancio", "crema", (("Shoes Kids", FREDOKA, .110, 1.100, .190, "crema"), ("scarpe · borse", FREDOKA, -.210, 1.000, .130, "bordeaux")))
    for k in range(7):
        x = -1.300 + .420 * k
        pannello(spostata(ovale(.080, .040, 22), x, -.420 - .080 * (k % 2), 0), pittura(("carminio", "azzurro")[k % 2], 0), .016, .012, smusso=.005)
        pannello(ovale(.034, .030, 16), pittura(("carminio", "azzurro")[k % 2], 0), .016, .012, x=x - .130, y=-.420 - .080 * (k % 2), smusso=.005)


@insegna("maglie_furbo_ottica")
def f():
    """Ottica: la volpe con gli occhiali: il più furbo ci vede meglio."""
    strada((3.2, 1.9))
    x = -.900
    ar = pittura("arancio", .03, lucido=.5)
    for s in (-1, 1):
        pannello(gi(raccorda([(x + s * .120, .440), (x + s * .460, .840), (x + s * .520, .240)], .05)), ar, .080, .020 + .001 * s, smusso=.034)
        pannello(gi(raccorda([(x + s * .260, .460), (x + s * .430, .680), (x + s * .450, .320)], .03)), pittura("crema", 0), .010, .096, smusso=.003)
    z = pannello(gi(raccorda([(x - .540, .340), (x, .480), (x + .540, .340), (x + .380, -.100), (x, -.640), (x - .380, -.100)], .10)), ar, .120, .030, smusso=.052)
    for s in (-1, 1):
        pannello(gi(raccorda([(x + s * .010, -.580), (x + s * .340, -.110), (x + s * .490, .220), (x + s * .200, .020), (x + s * .010, -.160)], .04)), pittura("crema", 0, lucido=.3), .012, z - .008 + (.001 if s > 0 else 0), smusso=.004)
    pannello(ovale(.080, .060, 26), pittura("nero", 0, lucido=.9), .060, z, x=x, y=-.560, smusso=.026)
    ne = pittura("petrolio", 0, lucido=.9)
    for s in (-1, 1):
        sagomato([spostata(poligono(50, .210), x + s * .240, .140), spostata(poligono(50, .160), x + s * .240, .140)[::-1]], .040, ne, z + .008, .014)
        zz = pannello(poligono(40, .164), pittura("bianco", 0, lucido=1.), .010, z + .006, x=x + s * .240, y=.140, smusso=.002)
        sagomato([ovale(.050, .070, 24)], .004, pittura("nero", 0), zz, .001, x + s * .240 + .040, .130)
        pannello(gi([(x + s * .240 + .170 * math.cos(math.radians(g)), .140 + .166 * math.sin(math.radians(g))) for g in range(18, 163, 9)]), ar, .012, zz + .003, smusso=.004)
    tubo([(x - .050, .170, z + .030), (x, .200, z + .034), (x + .050, .170, z + .030)], .020, ne)
    targa(.720, -.040, 1.400, .880, "petrolio", "crema", (("Furbo Ottica", CHANGO, .110, 1.240, .170, "crema"), ("occhiali · lenti", OSWALD, -.215, 1.040, .140, "giallo")))


@insegna("maglie_portaluri_pelledderia")
def f():
    """Borse: la porta di cuoio con la maniglia: è una borsa, o è l'ingresso?"""
    strada((3.2, 1.75))
    x = -.920
    cu = pittura("mattone", .06, lucido=.6)
    sagomato([gi(curva([(x - .280, .380), (x - .240, .720), (x, .820), (x + .240, .720), (x + .280, .380)])), gi(curva([(x - .200, .360), (x - .170, .660), (x, .740), (x + .170, .660), (x + .200, .360)]))[::-1]], .070, pittura("cacao", .04, lucido=.7), .020, .024)
    z = pannello(rett(1.020, 1.280, .10), cu, .120, .024, x=x, y=-.180, smusso=.046)
    for s in (-1, 1):
        for y, h in ((.140, .400), (-.440, .540)):
            a = spostata(rett(.360, h, .03), x + s * .230, y)
            pannello(a, pittura("terracotta", .05, lucido=.6), .020, z - .004, smusso=.009)
            n = 9
            for k in range(n):
                for e in (-1, 1):
                    scatola(.022, .006, .003, pittura("crema", 0), x + s * .230 - .140 + .280 * k / (n - 1), y + e * (h / 2 - .030), z + .016, 0)
    scatola(.010, 1.160, .004, pittura("cacao", 0), x, -.180, z, 0)
    ot = metallo("ottone", .1, .1, .08)
    pannello(rett(.110, .190, .03), ot, .024, z, x=x + .004, y=-.120, smusso=.009)
    sagomato([poligono(18, .020)], .003, pittura("nero", 0), z + .024, .0005, x + .004, -.160)
    pannello(poligono(28, .052), ot, .050, z + .020, x=x + .004, y=-.080, smusso=.022)
    targa(.700, -.060, 1.440, .880, "cacao", "ocra", (("Portaruri", BERK, .230, 1.220, .230, "giallo"), ("Pelletteria", BERK, -.040, 1.040, .170, "crema"), ("borse · accessori", OSWALD, -.300, 1.060, .125, "giallo")), legno=True)


@insegna("maglie_l_arte_del_sapore")
def f():
    """Pasticceria: la tavolozza del pittore coi pasticcini al posto dei colori, e la frusta per pennello."""
    strada((3.2, 1.9))
    x = -.820
    le = vero("oak_veneer_01", .7, tinge=(.84, .60, .36), luce=1.1)
    a = gi(curva([(x - .620, .100), (x - .480, .480), (x - .080, .680), (x + .380, .600), (x + .580, .260), (x + .440, .020), (x + .200, -.040), (x + .160, -.200), (x + .240, -.420), (x + .040, -.560), (x - .340, -.440), (x - .560, -.200)]))
    b = spostata(ovale(.110, .090, 30), x + .010, -.340)
    sagomato([a, b[::-1]], .070, le, .020, .024)
    z = .090
    for k, (u, v, c) in enumerate(((-.420, .040, "carminio"), (-.360, .300, "giallo"), (-.090, .470, "verde"), (.210, .440, "azzurro"), (.400, .240, "fucsia"))):
        pannello(poligono(12, .130), granuloso((.88, .62, .32), (.72, .44, .18), 14, .004, .7), .060, z - .002, x=x + u, y=v, smusso=.022)
        zz = pannello(poligono(36, .100), pittura(c, 0, lucido=1.), .030, z + .050, x=x + u, y=v, smusso=.014)
        pannello(poligono(22, .036), pittura("bianco" if k != 1 else "carminio", 0, lucido=.8), .040, zz - .004, x=x + u, y=v, smusso=.016)
    ac = metallo("acciaio", .1, .1, .08)
    q = lambda u, v, zz: (*spostata([(u, v)], x + .040, .060, -44)[0], zz)
    tubo([q(.200, 0, .170), q(1.000, 0, .120)], .036, pittura("carminio", 0, lucido=.8), morbido=False)
    for w in (-.120, -.050, .050, .120):
        tubo([q(.200, 0, .170), q(.0, w, .180), q(-.220, w * .9, .186), q(-.330, 0, .186)], .010, ac)
    targa(.760, .060, 1.320, .960, "cipria", "bordeaux", (("L'Arte", PARISIENNE, .260, None, .250, "bordeaux"), ("del Sapore", PARISIENNE, -.020, 1.080, .210, "bordeaux"), ("pasticciotti · dolci salentini", OSWALD, -.310, 1.140, .105, "carminio")), z=.030)


@insegna("maglie_low_desugn")
def f():
    """Abbigliamento: il bassotto lunghissimo col maglione a righe: più low di così."""
    strada((3.2, 1.55))
    ma = pittura("marrone", .03, lucido=.5)
    Y = .300
    for x in (-1.060, -.860, .700, .900):
        pannello(rett(.120, .260, .05), ma, .080, .020 + .004 * (x in (-.860, .700)), x=x, y=Y - .260, smusso=.036)
    tubo([(-1.200, Y + .060, .070), (-1.380, Y + .200, .060), (-1.400, Y + .360, .050)], .036, ma)
    pannello(gi(curva([(-1.240, Y + .080), (-1.000, Y + .170), (.600, Y + .170), (1.000, Y + .160), (1.000, Y - .140), (.600, Y - .190), (-1.000, Y - .190), (-1.240, Y - .100)])), ma, .120, .030, smusso=.056)
    for k in range(11):
        pannello(rett(.139, .400 + .002 * (k % 2), .02), pittura("carminio" if k % 2 else "crema", 0, lucido=.1), .134 + .003 * (k % 2), .028, x=-.900 + .138 * k, y=Y - .010, smusso=.018)
    z = pannello(gi(curva([(.800, Y + .120), (.860, Y + .400), (1.080, Y + .420), (1.280, Y + .280), (1.440, Y + .220), (1.440, Y + .100), (1.200, Y + .060), (.980, Y - .020)])), ma, .120, .060, smusso=.050)
    pannello(gi(curva([(.860, Y + .380), (.980, Y + .340), (.960, Y + .060), (.860, Y - .060), (.760, Y + .060)])), pittura("cacao", .02, lucido=.5), .050, z - .020, smusso=.022)
    pannello(ovale(.046, .038, 20), pittura("nero", 0, lucido=1.), .100, .090, x=1.430, y=Y + .200, smusso=.016)
    sagomato([poligono(22, .046)], .005, pittura("bianco", 0), z, .001, 1.110, Y + .300)
    sagomato([poligono(18, .024)], .004, pittura("nero", 0), z + .005, .001, 1.120, Y + .300)
    targa(0, -.420, 2.840, .620, "petrolio", "crema", (("Low Design", AUDIO, .090, 1.900, .230, "crema"), ("moda donna · uomo", AUDIO, -.165, 1.400, .115, "giallo")))


@insegna("maglie_indimo_maglie")
def f():
    """Abbigliamento: il cassetto aperto dei calzini, ognuno con la sua metà. Quasi."""
    strada((3.2, 1.85))
    le = vero("lacquered_cherry_wood", .8, tinge=(.56, .34, .20), lucido=.5)
    for k, (x, c, r1, g) in enumerate(((-1.060, "carminio", "crema", 8), (-.640, "carminio", "crema", -6), (-.200, "azzurro", "giallo", 6), (.240, "azzurro", "giallo", -8), (.680, "verde", "bianco", 4), (1.100, "fucsia", "nero", -6))):
        m = lambda p: gi(spostata(p, x, .260, g))
        a = curva([(-.110, .480), (.090, .480), (.100, .140), (.240, .060), (.250, -.080), (.100, -.140), (-.080, -.100), (-.120, .060)], True, 6)
        z = pannello(m(a), pittura(c, .02, lucido=.1), .070, .030 + .004 * (k % 2), smusso=.030)
        pannello(m(spostata(rett(.220, .080, .02), -.010, .470)), pittura(r1, 0, lucido=.1), .082, .028 + .004 * (k % 2), smusso=.022)
        for v in (.340, .260):
            pannello(m(spostata(rett(.180, .034, .006), -.008, v)), pittura(r1, 0, lucido=.1), .006, z - .002, smusso=.002)
    z = pannello(rett(2.860, .960, .03), le, .100, .110, y=-.420, smusso=.030)
    z = pannello(rett(2.700, .800, .02), pittura("crema", .04, lucido=.4), .014, z - .004, y=-.420, smusso=.005)
    piatta("Intimo Maglie", PLAYBALL, 0, -.240, z, 1.900, .270, pittura("bordeaux", 0))
    piatta("moda donna · uomo", YESEVA, 0, -.690, z, 1.200, .100, pittura("bordeaux", 0))
    for s in (-1, 1):
        pannello(poligono(36, .090), metallo("ottone", .1, .1, .08), .070, z, x=s * 1.120, y=-.420, smusso=.034)


@insegna("maglie_portaruri")
def f():
    """Calzature: lo zerbino con le scarpe lasciate fuori dalla porta: qui si entra scalzi e si esce nuovi."""
    strada((3.2, 1.85))
    zb = granuloso((.72, .50, .28), (.54, .36, .18), 40, .014, .95)
    z = pannello(rett(2.860, .860, .04), zb, .050, .012, y=-.460, smusso=.016)
    sagomato([spostata(rett(2.700, .700, .03), 0, -.460), spostata(rett(2.640, .640, .025), 0, -.460)[::-1]], .004, pittura("nero", 0, lucido=0), z, .001)
    piatta("Portaruri", ALFA, 0, -.390, z, 1.960, .250, pittura("nero", 0))
    piatta("scarpe · borse", ALFA, 0, -.675, z, 1.120, .100, pittura("bordeaux", 0))
    def scarpa(x, c, j):
        co = pittura(c, .02, lucido=.9)
        zz = pannello(gi(curva([(x - .270, .360), (x - .070, .380), (x + .020, .230), (x + .220, .170), (x + .300, .060), (x + .280, .010), (x - .280, .010), (x - .290, .160)])), co, .120, .050 + .006 * j, smusso=.046)
        pannello(rett(.580, .040, .012), pittura("nero", 0), .140, .050 + .006 * j, x=x + .002, y=-.010, smusso=.012)
        pannello(rett(.150, .090, .01), pittura("nero", 0), .140, .051 + .006 * j, x=x - .210, y=-.010, smusso=.014)
        for k in range(3):
            tubo([(x - .050 + .040 * k, .330 - .060 * k, zz - .004), (x + .030 + .040 * k, .330 - .055 * k, zz - .016)], .010, pittura("crema", 0), morbido=False)
    scarpa(-1.080, "cacao", 0); scarpa(-.480, "cacao", 1)
    for j, x in enumerate((.300, .900)):
        ro = pittura("carminio", .02, lucido=1.)
        pannello(gi(curva([(x - .260, .420), (x - .140, .400), (x + .040, .170), (x + .260, .080), (x + .320, .010), (x + .140, .010), (x - .100, .100), (x - .230, .220)])), ro, .110, .050 + .006 * j, smusso=.040)
        pannello(gi([(x - .260, .360), (x - .180, .260), (x - .225, -.020), (x - .255, -.020)]), ro, .060, .056 + .006 * j, smusso=.018)
    for x, c in ((-.780, "bosco"), (.620, "fucsia")):
        for s in (-1, 0, 1):
            tubo([(x + s * .100, .560, .030), (x + s * .130 + .030, .660, .030), (x + s * .130 - .020, .760, .030)], .016, pittura("bianco", 0))
    pannello(rett(2.860, .060, .01), pittura("tortora", .05), .120, .012, y=-.020, smusso=.018)


@insegna("maglie_oltle")
def f():
    """Abbigliamento: la scala appoggiata al muro con la giacca che ci sale: la moda va oltre."""
    strada((3.2, 1.9))
    le = vero("oak_veneer_01", .6, tinge=(.78, .54, .32), luce=1.1)
    for u in (-.160, .160):
        tubo([(-1.060 + u, -.860, .040), (-.860 + u, .880, .040)], .030, le, morbido=False)
    for k in range(8):
        y = -.720 + .215 * k
        u = -1.060 + .2 * (y + .86) / 1.74
        tubo([(u - .170, y, .050), (u + .170, y, .050)], .024, le, morbido=False)
    x = -.930
    gi_ = pittura("blu", .02, lucido=.3)
    for s, p in ((-1, [(x - .180, .200), (x - .340, .060), (x - .260, -.120)]), (1, [(x + .180, .200), (x + .360, .340), (x + .260, .560)])):
        pannello(gi(riga(curva(p, False, 8), .150)), gi_, .080, .080 + .001 * s, smusso=.036)
        pannello(poligono(24, .066), pittura("salmone", 0), .070, .082, x=p[-1][0], y=p[-1][1], smusso=.030)
    z = pannello(gi(raccorda([(x - .220, .260), (x + .220, .260), (x + .260, -.420), (x - .260, -.420)], .05)), gi_, .110, .084, smusso=.046)
    pannello(gi([(x - .110, .260), (x + .110, .260), (x, -.100)]), pittura("bianco", 0), .008, z - .002, smusso=.002)
    pannello(gi([(x - .034, .230), (x + .034, .230), (x + .044, -.040), (x, -.090), (x - .044, -.040)]), pittura("carminio", 0, lucido=.6), .012, z + .006, smusso=.004)
    for s in (-1, 1):
        pannello(gi([(x + s * .110, .264), (x + s * .200, .264), (x + s * .190, .060), (x, -.120)]), gi_, .018, z - .004 + (.001 if s > 0 else 0), smusso=.006)
    for v in (-.200, -.310):
        sagomato([poligono(18, .024)], .006, metallo("ottone", .1, .1, .1), z, .002, x + .030, v)
    targa(.640, -.060, 1.540, .880, "notte", "crema", (("Oltre", AUDIO, .110, 1.240, .290, "crema"), ("moda donna · uomo", AUDIO, -.235, 1.260, .115, "giallo")))


@insegna("maglie_locanda_dei_semprici")
def f():
    """Ristorante: la margherita di campo nella gavetta: le cose semplici, apparecchiate bene."""
    strada((3.2, 1.9))
    x = -.920
    for k, (u, h, c) in enumerate(((-.280, .380, "carminio"), (.020, .600, "bianco"), (.310, .340, "giallo"))):
        tubo([(x + u * .5, -.240, .040), (x + u * .8, h - .300, .040), (x + u, h, .040)], .018, pittura("bosco", 0))
        q = .200 if k == 1 else .150
        if c == "carminio":
            for j in range(4):
                g = 90 * j + 30
                pannello(poligono(28, .110), pittura("carminio", 0, lucido=.4), .030, .050 + .002 * j, x=x + u + .080 * math.cos(math.radians(g)), y=h + .080 * math.sin(math.radians(g)), smusso=.014)
            pannello(poligono(22, .050), pittura("nero", 0), .040, .060, x=x + u, y=h, smusso=.016)
        else:
            for j in range(11):
                g = 360 * j / 11
                pannello(gi(spostata(curva([(.040, 0), (.100, .040), (q, 0), (.100, -.040)]), x + u, h, g)), pittura(c, 0, lucido=.3), .024, .050 + .0012 * j, smusso=.010)
            pannello(poligono(26, .064), pittura("giallo" if k == 1 else "marrone", 0), .050, .060, x=x + u, y=h, smusso=.022)
    for s, v in ((-1, .020), (1, -.060)):
        pannello(gi([(x + s * u, v + w) for u, w in curva([(.020, -.060), (.180, .100), (.420, .120), (.260, -.020)])]), pittura("verde", .02, lucido=.4), .026, .046, smusso=.010)
    la = pittura("bianco", .04, lucido=1.)
    sagomato([spostata(ovale(.150, .180, 32), x + .440, -.460), spostata(ovale(.090, .116, 32), x + .430, -.460)[::-1]], .050, la, .050, .018)
    z = pannello(gi(raccorda([(x - .410, -.160), (x + .410, -.160), (x + .380, -.800), (x - .380, -.800)], .06)), la, .140, .050, smusso=.050)
    pannello(rett(.860, .050, .02), pittura("blu", 0, lucido=1.), .156, .050, x=x, y=-.150, smusso=.020)
    occhi(x, -.380, .110, .050, z, (0, .008))
    segno([(x - .100, -.520), (x, -.570), (x + .100, -.520)], .024, pittura("blu", 0), z)
    targa(.700, -.060, 1.440, .920, "bosco", "crema", (("Locanda", LOBSTER, .250, 1.080, .240, "crema"), ("dei Semplici", LOBSTER, -.020, 1.140, .190, "giallo"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "crema")), legno=True)


@insegna("maglie_fior_di_focaccia")
def f():
    """Panificio: la focaccia tonda a fiore: pomodorini per petali e origano per polline."""
    strada((3.2, 1.9))
    x = -.920
    fo = granuloso((.92, .70, .36), (.74, .46, .16), 7, .010, .7)
    for k in range(8):
        g = 45 * k
        pannello(spostata(ovale(.240, .200, 30), x + .400 * math.cos(math.radians(g)), .080 + .400 * math.sin(math.radians(g)), g), fo, .100, .020 + .002 * k, smusso=.044)
        zz = pannello(poligono(30, .100), pittura("carminio", .02, lucido=1.), .050, .100 + .002 * k, x=x + .430 * math.cos(math.radians(g)), y=.080 + .430 * math.sin(math.radians(g)), smusso=.022)
        pannello(ovale(.030, .016, 14), pittura("crema", 0), .004, zz - .002, x=x + .430 * math.cos(math.radians(g)) - .030, y=.080 + .430 * math.sin(math.radians(g)) + .030, smusso=.001)
    z = pannello(poligono(50, .310), fo, .130, .050, x=x, y=.080, smusso=.052)
    r = random.Random(3)
    for k in range(26):
        q, g = .230 * math.sqrt(r.random()), r.uniform(0, 360)
        u, v = x + q * math.cos(math.radians(g)), .080 + q * math.sin(math.radians(g))
        if abs(u - x) < .17 and -.04 < v < .20:
            continue
        pannello(spostata(ovale(.018, .009, 10), u, v, g * 3), pittura("bosco", 0), .005, z, smusso=.001)
    occhi(x, .130, .090, .046, z, (0, 0))
    segno([(x - .080, .030), (x, -.010), (x + .080, .030)], .022, pittura("marrone", 0), z)
    tubo([(x, -.560, .020), (x + .020, -.720, .020), (x, -.880, .020)], .030, pittura("verde", 0))
    targa(.720, -.040, 1.400, .900, "verde", "crema", (("Fior di", SANSITA, .250, None, .190, "crema"), ("Focaccia", SANSITA, -.010, 1.160, .230, "giallo"), ("pane · friselle · pizzi", OSWALD, -.310, 1.120, .120, "crema")))


@insegna("maglie_santi_spiliti")
def f():
    """Ristorante: tre fantasmini in fila, con l'aureola e il bicchierino: spiriti sì, ma santi."""
    strada((3.2, 1.9))
    for k, (x, y, q, c) in enumerate(((-1.000, .240, .92, "ocra"), (0, .300, 1.05, "carminio"), (1.000, .240, .92, "verde"))):
        fa = pittura("bianco", 0, lucido=.3)
        a = [(x - .270 * q, y - .340 * q)] + [(x + .270 * q * math.cos(math.radians(g)), y + (.120 + .270 * math.sin(math.radians(g))) * q) for g in range(180, -1, -9)] + [(x + .270 * q, y - .340 * q), (x + .180 * q, y - .260 * q), (x + .090 * q, y - .340 * q), (x, y - .260 * q), (x - .090 * q, y - .340 * q), (x - .180 * q, y - .260 * q)]
        z = pannello(gi(a), fa, .100, .030, smusso=.040)
        for s in (-1, 1):
            sagomato([ovale(.034 * q, .050 * q, 20)], .004, pittura("nero", 0), z, .001, x + s * .090 * q, y + .140 * q)
            pannello(ovale(.034, .020, 16), pittura("rosa", 0), .003, z - .0005, x=x + s * .170 * q, y=y + .050 * q, smusso=.0005)
        segno([(x - .050, y + .040), (x, y + .015), (x + .050, y + .040)], .018, pittura("nero", 0), z)
        sagomato([spostata(ovale(.190, .060, 40), x, y + .470 * q), spostata(ovale(.155, .034, 40), x, y + .470 * q)[::-1]], .026, metallo("oro", .08, .1, .08), .060, .010)
        X = x + .330 * q
        pannello(gi([(X - .070, y + .040), (X + .070, y + .040), (X + .050, y - .140), (X - .050, y - .140)]), liscio((.86, .93, .94), .03, 1., 0), .060, .070, smusso=.018)
        pannello(gi([(X - .052, y - .020), (X + .052, y - .020), (X + .040, y - .125), (X - .040, y - .125)]), pittura(c, 0, lucido=1.), .006, .128, smusso=.002)
    targa(0, -.520, 2.820, .720, "viola", "giallo", (("Santi Spiriti", BERK, .095, 2.060, .290, "crema"), ("cucina salentina", BERK, -.215, 1.300, .130, "giallo")), z=.030)


@insegna("maglie_beipei")
def f():
    """Abbigliamento: il panda in kimono a fiori, serissimo: è arrivata la collezione nuova."""
    strada((3.2, 1.9))
    x = -.920
    ne = pittura("nero", .02, lucido=.3)
    for s in (-1, 1):
        pannello(poligono(34, .140), ne, .090, .020, x=x + s * .310, y=.700, smusso=.040)
        pannello(gi([(x + s * u, v) for u, v in ((.200, -.060), (.620, -.200), (.560, -.560), (.240, -.400))]), pittura("carminio", .02, lucido=.3), .080, .024 + .001 * s, smusso=.026)
        pannello(poligono(26, .080), ne, .070, .030, x=x + s * .570, y=-.420, smusso=.032)
    zk = pannello(gi(raccorda([(x - .280, .020), (x + .280, .020), (x + .360, -.840), (x - .360, -.840)], .05)), pittura("carminio", .02, lucido=.3), .100, .034, smusso=.040)
    pannello(rett(.640, .150, .02), pittura("giallo", 0, lucido=.4), .114, .032, x=x, y=-.430, smusso=.018)
    for s in (-1, 1):
        pannello(gi(riga([(x + s * .180, .040), (x - s * .030, -.340)], .070)), pittura("crema", 0), .012, zk - .003 + (.001 if s > 0 else 0), smusso=.004)
    for u, v in ((-.200, -.640), (.160, -.700), (.0, -.600)):
        for k in range(5):
            pannello(poligono(16, .032), pittura("rosa", 0), .005, zk - .001 + .0003 * k, x=x + u + .040 * math.cos(math.radians(72 * k)), y=v + .040 * math.sin(math.radians(72 * k)), smusso=.001)
    z = pannello(ovale(.420, .360, 56), pittura("bianco", .02, lucido=.3), .130, .040, x=x, y=.380, smusso=.056)
    for s in (-1, 1):
        pannello(spostata(ovale(.110, .086, 28), x + s * .165, .400, -s * 40), ne, .006, z - .001, smusso=.002)
        sagomato([poligono(22, .046)], .005, pittura("bianco", 0), z + .005, .001, x + s * .150, .410)
        sagomato([poligono(18, .026)], .004, pittura("nero", 0), z + .010, .001, x + s * .150, .410)
    pannello(ovale(.050, .036, 20), ne, .030, z - .002, x=x, y=.270, smusso=.012)
    segno([(x - .060, .190), (x + .060, .190)], .018, pittura("nero", 0), z)
    targa(.700, -.040, 1.440, .880, "nero", "carminio", (("Beipei", SHRIK, .110, 1.160, .290, "crema"), ("moda donna · uomo", OSWALD, -.235, 1.140, .135, "giallo")))


@insegna("maglie_ettore_maluccio")
def f():
    """Ferramenta: il chiodo storto col cerotto in testa: si è fatto maluccio, ma tiene."""
    strada((3.2, 1.9))
    x = -.920
    ac = metallo("acciaio", .1, .12, .08)
    p = curva([(x + .020, .420), (x - .020, .100), (x + .120, -.200), (x + .020, -.480), (x - .060, -.640)], False, 10)
    pannello(gi(riga(p, .190)), ac, .120, .020, smusso=.054)
    pannello(gi([(x - .160, -.610), (x + .034, -.680), (x - .130, -.900)]), ac, .090, .030, smusso=.034)
    z = pannello(ovale(.420, .170, 50), ac, .160, .030, x=x, y=.560, smusso=.054)
    occhi(x + .010, .560, .110, .050, z, (.006, -.008))
    segno([(x - .060, .200), (x + .010, .230), (x + .080, .200)], .026, pittura("nero", 0), .142)
    for k, g in enumerate((38, -38)):
        zz = pannello(spostata(rett(.290, .100, .046), x + .300, .670, g), pittura("salmone", 0, lucido=.3), .020, z - .020 + .012 * k, smusso=.007)
    pannello(spostata(rett(.080, .080, .01), x + .300, .670, -38), pittura("crema", 0), .006, zz, smusso=.002)
    for u, v in ((-.400, .840), (-.540, .700), (-.560, .500)):
        pannello(stella(x + u, v - .02, 5, .070, .030), pittura("giallo", 0), .020, .012, smusso=.006)
    targa(.700, -.040, 1.440, .920, "carminio", "giallo", (("Ettore", ALFA, .250, None, .190, "crema"), ("Maluccio", ALFA, -.010, 1.200, .200, "giallo"), ("ferramenta · casalinghi", OSWALD, -.310, 1.180, .120, "crema")))


@insegna("maglie_matlicoti")
def f():
    """Abbigliamento: la maglia con le maniche così lunghe che si allaccia da sola col fiocco."""
    strada((3.2, 1.9))
    x = -.900
    ve = stoffa("verde")
    for s in (-1, 1):
        p = curva([(x + s * .240, .480), (x + s * .480, .200), (x + s * .460, -.200), (x + s * .140, -.240)], False, 10)
        pannello(gi(riga(p, .150)), ve, .080, .020 + .050 * (s > 0), smusso=.034)
    z = pannello(gi(raccorda([(x - .300, .560), (x - .110, .600), (x + .110, .600), (x + .300, .560), (x + .290, -.760), (x - .290, -.760)], .04)), ve, .100, .030, smusso=.036)
    sagomato([gi([(x + .140 * math.cos(math.radians(g)), .600 + .110 * math.sin(math.radians(g))) for g in range(180, 361, 9)])], .006, pittura("bosco", 0), z, .002)
    for s in (-1, 1):
        sagomato([gi([(x + s * u, v) for u, v in curva([(.020, -.240), (.180, -.080), (.340, -.080), (.340, -.280), (.160, -.320)])]), gi([(x + s * u, v) for u, v in curva([(.120, -.230), (.200, -.150), (.270, -.150), (.270, -.230), (.180, -.260)])])[::-1]], .060, ve, z + .004 + (.002 if s > 0 else 0), .020)
        pannello(gi([(x + s * u, v) for u, v in ((.0, -.260), (.090, -.280), (.220, -.560), (.110, -.600))]), ve, .040, z + .004 + (.001 if s > 0 else 0), smusso=.014)
    pannello(rett(.140, .130, .04), ve, .080, z + .010, x=x, y=-.240, smusso=.034)
    occhi(x, .300, .100, .050, z, (0, -.010))
    segno([(x - .070, .160), (x, .130), (x + .070, .160)], .022, pittura("crema", 0), z)
    targa(.700, -.040, 1.440, .880, "bosco", "crema", (("Matlicoti", OLEO, .110, 1.240, .240, "crema"), ("moda donna · uomo", OSWALD, -.225, 1.140, .135, "giallo")))


@insegna("maglie_due_volte_da_umbelto")
def f():
    """Ristorante: due piatti uguali, perché da Umbelto il bis è compreso nel nome."""
    strada((3.2, 1.2))
    for s in (-1, 1):
        x = s * 1.060
        pannello(poligono(60, .380), pittura("bianco", .02, lucido=1.), .050, .014, x=x, y=.040, smusso=.020)
        zz = pannello(poligono(60, .270), pittura("crema", 0, lucido=.8), .006, .064, x=x, y=.040, smusso=.002)
        for k in range(5):
            tubo([(x + (.060 + .036 * k) * math.cos(math.radians(g + 40 * k)), .040 + (.060 + .036 * k) * math.sin(math.radians(g + 40 * k)) * .9, zz + .012) for g in range(0, 320, 20)], .018, pittura("giallo", 0, lucido=.6))
        pannello(poligono(28, .096), pittura("carminio", 0, lucido=.9), .046, zz + .012, x=x, y=.040, smusso=.020)
        pannello(gi(spostata(curva([(-.050, 0), (0, .034), (.060, 0), (0, -.034)]), x + .010, .060, 40)), pittura("verde", 0), .010, zz + .056, smusso=.004)
    targa(0, .010, 1.400, 1.040, "bordeaux", "crema", (("Due Volte", LOBSTER, .290, 1.120, .220, "giallo"), ("da Umbelto", LOBSTER, .000, 1.140, .190, "crema"), ("cucina salentina", OSWALD, -.330, 1.060, .125, "giallo")), z=.060)


@insegna("maglie_artigri")
def f():
    """Abbigliamento: la zampata del gatto sulla stoffa: tre tagli netti, e viene fuori la fodera."""
    strada((3.2, 1.85))
    st = stoffa("ardesia")
    z = pannello(rett(2.860, 1.780, .03), st, .060, .012, smusso=.016)
    for k in range(4):
        u = -1.160 + .240 * k
        a = gi(curva([(u + .100, .760 - .060 * abs(k - 1.5)), (u + .120, .300), (u + .040, -.200), (u - .100, -.700 + .060 * abs(k - 1.5)), (u - .050, -.200), (u + .020, .300)]))
        pannello(largo_(a, .016), pittura("crema", 0, lucido=.1), .006, z - .001, smusso=.001)
        pannello(a, pittura("fucsia", 0, lucido=.6), .006, z + .003, smusso=.001)
    X, Y = .560, .560
    ne = pittura("nero", .02, lucido=.3)
    zp = pannello(ovale(.240, .190, 36), ne, .060, z, x=X, y=Y - .060, smusso=.028)
    pannello(gi(curva([(X - .120, Y - .060), (X, Y + .030), (X + .120, Y - .060), (X + .060, Y - .160), (X - .060, Y - .160)])), pittura("rosa", 0, lucido=.5), .016, zp - .004, smusso=.007)
    for k, (u, v) in enumerate(((-.220, .110), (-.080, .200), (.080, .200), (.220, .110))):
        zz = pannello(ovale(.080, .090, 24), ne, .060, z + .002 * k, x=X + u, y=Y + v - .040, smusso=.026)
        pannello(ovale(.040, .046, 18), pittura("rosa", 0, lucido=.5), .010, zz - .003, x=X + u, y=Y + v - .044, smusso=.004)
    piatta("Gli Artigli", KNEWAVE, .560, -.060, z, 1.480, .300, pittura("crema", 0))
    piatta("moda donna · uomo", OSWALD, .560, -.480, z, 1.300, .150, pittura("fucsia", 0))


@insegna("maglie_2002")
def f():
    """Caffè: la moneta da due euro nuova di zecca: il caffè costava molto meno, allora."""
    strada((3.2, 1.9))
    x = -.920
    pannello(poligono(90, .620), metallo("acciaio", .1, .1, .08), .090, .014, x=x, smusso=.024)
    z = pannello(poligono(80, .460), metallo("ottone", .1, .1, .08), .014, .100, x=x, smusso=.005)
    for k in range(12):
        g = math.radians(30 * k)
        pannello(stella(x + .535 * math.cos(g), .535 * math.sin(g), 5, .036, .016), pittura("ardesia", 0), .006, .103, smusso=.001)
    co = pittura("cacao", 0, lucido=.6)
    sagomato([spostata(ovale(.110, .100, 30), x + .230, -.040), spostata(ovale(.064, .058, 30), x + .224, -.040)[::-1]], .024, co, z, .008)
    pannello(gi(curva([(x - .250, .100), (x + .250, .100), (x + .210, -.150), (x + .090, -.220), (x - .090, -.220), (x - .210, -.150)])), co, .034, z, smusso=.014)
    pannello(ovale(.320, .034, 36), co, .030, z, x=x, y=-.260, smusso=.012)
    for u in (-.110, 0, .110):
        tubo([(x + u, .150, z + .010), (x + u + .030, .210, z + .010), (x + u - .020, .270, z + .010), (x + u + .010, .330, z + .010)], .014, co)
    targa(.700, -.040, 1.440, .880, "blu", "giallo", (("2002", PIXEL, .110, 1.180, .290, "giallo"), ("caffè · cornetti · pasticciotti", OSWALD, -.230, 1.240, .125, "crema")))


@insegna("maglie_panino_dream")
def f():
    """Ristorante: il panino che dorme sul cuscino e sogna la mortadella."""
    strada((3.2, 1.9))
    x = -.820
    cu = stoffa("celeste")
    pannello(gi(curva([(x - .620, -.360), (x, -.300), (x + .620, -.360), (x + .580, -.560), (x + .620, -.780), (x, -.740), (x - .620, -.780), (x - .580, -.560)])), cu, .110, .014, smusso=.050)
    pa = granuloso((.86, .56, .24), (.72, .42, .14), 8, .005, .4)
    pannello(rett(.940, .190, .08), pa, .110, .070, x=x, y=-.350, smusso=.044)
    o = [(x - .500 + 1.000 * k / 20, -.240 + .034 * (1 if k % 2 else -1)) for k in range(21)]
    pannello(gi(o + [(x + .480, -.300), (x - .480, -.300)]), pittura("verde", 0, lucido=.5), .100, .084, smusso=.012)
    pannello(rett(.960, .060, .02), pittura("rosa", 0, lucido=.6), .120, .078, x=x, y=-.200, smusso=.020)
    z = pannello(gi(curva([(x - .480, -.160), (x - .420, .080), (x, .240), (x + .420, .080), (x + .480, -.160), (x, -.180)])), pa, .140, .070, smusso=.056)
    for s in (-1, 1):
        segno([(x + s * .150 - .070, .020), (x + s * .150, -.020), (x + s * .150 + .070, .020)], .022, pittura("marrone", 0), z)
    pannello(ovale(.034, .040, 18), pittura("bordeaux", 0), .005, z, x=x, y=-.090, smusso=.001)
    for u, v, q in ((.240, .300, .034), (.330, .400, .050)):
        pannello(poligono(22, q), pittura("bianco", 0), .030, .020, x=x + u, y=v, smusso=.012)
    for u, v, q in ((.100, .640, .150), (.300, .700, .160), (.460, .620, .140), (.260, .580, .160)):
        pannello(poligono(30, q), pittura("bianco", 0), .030, .020 + .001 * (q * 100 % 7), x=x + u, y=v, smusso=.012)
    zz = pannello(poligono(36, .130), pittura("rosa", 0, lucido=.7), .030, .050, x=x + .280, y=.640, smusso=.010)
    for u, v in ((-.050, .040), (.050, .050), (.020, -.050), (-.050, -.050)):
        sagomato([poligono(12, .016)], .003, pittura("crema", 0), zz, .0005, x + .280 + u, .640 + v)
    targa(.820, -.300, 1.220, .840, "notte", "giallo", (("Panino Dream", LECKERLI, .110, 1.060, .170, "giallo"), ("cucina salentina", OSWALD, -.190, 1.000, .135, "crema")), z=.030)


@insegna("maglie_loffledo")
def f():
    """Gioielleria: il diamante che soffia di freddo, con sciarpa e cappellino: «l'ho freddo»."""
    strada((3.2, 1.9))
    x = -.900
    fa = (([(-.56, .20), (-.30, .46), (0, .46), (-.22, .20)], (.70, .88, .98)), ([(0, .46), (.30, .46), (.56, .20), (.22, .20)], (.52, .78, .95)), ([(-.22, .20), (0, .46), (.22, .20)], (.88, .96, 1.)), ([(-.56, .20), (-.22, .20), (0, -.56)], (.50, .76, .94)), ([(-.22, .20), (.22, .20), (0, -.56)], (.72, .90, .99)), ([(.22, .20), (.56, .20), (0, -.56)], (.38, .66, .88)))
    for k, (a, c) in enumerate(fa):
        pannello(gi([(x + u, v - .100) for u, v in a]), liscio(c, .03, 1., .1), .100, .030 + .0006 * k, smusso=.014)
    z = .134
    occhi(x, -.040, .100, .052, z, (0, 0))
    segno([(x - .080, -.190), (x - .040, -.160), (x, -.190), (x + .040, -.160), (x + .080, -.190)], .020, pittura("blu", 0), z)
    la = pittura("carminio", .02, lucido=.1)
    pannello(gi([(x + .330 * math.cos(math.radians(g)), .350 + .300 * math.sin(math.radians(g))) for g in range(0, 181, 9)]), la, .120, .050, smusso=.046)
    pannello(rett(.720, .110, .05), pittura("crema", 0, lucido=.1), .140, .046, x=x, y=.360, smusso=.044)
    pannello(poligono(26, .090), pittura("crema", 0, lucido=.1), .110, .050, x=x, y=.690, smusso=.040)
    pannello(gi(raccorda([(x - .270, -.290), (x + .270, -.290), (x + .180, -.440), (x - .180, -.440)], .04)), la, .130, .040, smusso=.040)
    pannello(spostata(rett(.130, .380, .03), x + .190, -.560, 14), la, .070, .100, smusso=.026)
    for u, v in ((-.560, .480), (.560, .560), (.500, -.220), (-.480, -.480)):
        for k in range(3):
            pannello(spostata(rett(.150, .018, .006), x + u, v, 60 * k), pittura("bianco", 0), .012, .012 + .0006 * k, smusso=.003)
    targa(.720, -.040, 1.400, .880, "azzurro", "bianco", (("Loffledo", YESEVA, .110, 1.200, .250, "bianco"), ("oro · argento", YESEVA, -.225, .960, .130, "giallo")))


@insegna("maglie_amerie")
def f():
    """Ristorante: la ciliegia amarena che fa il tuffo nel piatto: il primo tuffo della stagione."""
    strada((3.2, 1.8))
    X, Y = -.740, -.400
    pannello(ovale(.700, .240, 60), pittura("bianco", .02, lucido=1.), .060, .014, x=X, y=Y - .100, smusso=.024)
    pannello(ovale(.540, .150, 56), pittura("bordeaux", 0, lucido=1.), .012, .073, x=X, y=Y - .080, smusso=.004)
    for g, l in ((60, .36), (82, .28), (104, .30), (126, .38)):
        a = spostata([(.160 + l, 0)], X, Y - .060, g)[0]
        pannello(goccia(0, 0, .110, .070, g), pittura("bordeaux", 0, lucido=1.), .040, .050, x=a[0], y=a[1], smusso=.018)
    for k, (dx, y, q) in enumerate(((-.300, .380, .210), (.220, .480, .210))):
        z = pannello(poligono(44, q), pittura("carminio", .0, lucido=1.), .120, .050 + .004 * k, x=X + dx, y=y, smusso=.054)
        occhi(X + dx, y + .030, .076, .044, z, (0, -.010))
        if k:
            segno([(X + dx - .060, y - .070), (X + dx, y - .100), (X + dx + .060, y - .070)], .018, pittura("crema", 0), z)
        else:
            sagomato([poligono(18, .034)], .004, pittura("bordeaux", 0), z, .001, X + dx, y - .080)
        tubo([(X + dx, y + q - .020, .090), (X + dx + .060 - .160 * k, y + q + .100, .080), (X + .040, .850, .070)], .016, pittura("verde", 0))
    pannello(gi(curva([(X + .040, .840), (X + .200, .880), (X + .380, .800), (X + .200, .760)])), pittura("bosco", 0, lucido=.5), .030, .070, smusso=.012)
    targa(.780, .060, 1.280, .880, "bordeaux", "crema", (("Amerie", DAFOE, .110, 1.060, .270, "crema"), ("cucina salentina", OSWALD, -.235, 1.040, .135, "giallo")))


@insegna("maglie_giolgio_santese")
def f():
    """Ottica: il monocolo col baffo del nonno Giolgio: sotto la lente il baffo è il doppio."""
    strada((3.2, 1.9))
    x = -.900
    sa = pittura("crema", .03, lucido=.3)
    z = pannello(ovale(.460, .620, 60), sa, .110, .020, x=x, y=.060, smusso=.050)
    for s in (-1, 1):
        pannello(poligono(28, .110), sa, .080, .018, x=x + s * .470, y=.060, smusso=.034)
        pannello(gi([(x + s * u, v) for u, v in curva([(.060, .380), (.200, .430), (.330, .360), (.200, .380)])]), pittura("marrone", 0), .016, z, smusso=.006)
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.110), (.160, -.060), (.330, -.110), (.440, .010), (.380, -.210), (.160, -.250), (0, -.200)])]), pittura("marrone", 0, lucido=.4), .050, z + (.002 if s > 0 else 0), smusso=.022)
    sagomato([poligono(24, .060)], .005, pittura("bianco", 0), z, .001, x - .180, .200)
    sagomato([poligono(20, .032)], .004, pittura("nero", 0), z + .005, .001, x - .176, .200)
    ot = metallo("ottone", .08, .1, .08)
    sagomato([spostata(poligono(56, .230), x + .190, .190), spostata(poligono(56, .186), x + .190, .190)[::-1]], .040, ot, z + .004, .014)
    zz = pannello(poligono(50, .190), pittura("bianco", 0, lucido=1.), .008, z + .002, x=x + .190, y=.190, smusso=.002)
    sagomato([poligono(40, .110)], .004, pittura("azzurro", 0), zz, .001, x + .196, .190)
    sagomato([poligono(30, .060)], .004, pittura("nero", 0), zz + .004, .001, x + .196, .190)
    sagomato([poligono(18, .022)], .004, pittura("bianco", 0), zz + .008, .001, x + .220, .220)
    tubo([(x + .410, .140, z), (x + .560, -.160, .080), (x + .480, -.560, .050), (x + .300, -.780, .040)], .010, ot)
    pannello(ovale(.060, .090, 24), pittura("salmone", 0), .050, z - .006, x=x, y=.020, smusso=.022)
    segno([(x - .070, -.340), (x, -.360), (x + .070, -.340)], .020, pittura("carminio", 0), z)
    targa(.740, -.040, 1.360, .900, "petrolio", "ocra", (("Giolgio", YESEVA, .240, 1.000, .200, "crema"), ("Santese", YESEVA, -.030, 1.060, .200, "giallo"), ("occhiali · lenti", OSWALD, -.310, 1.000, .125, "crema")))


@insegna("maglie_arancinelia_siciliana")
def f():
    """Rosticceria: l'arancino vulcano: dalla punta erutta il ragù."""
    strada((3.2, 1.9))
    x = -.920
    cr = granuloso((.92, .60, .20), (.72, .38, .08), 26, .014, .9)
    for k, (u, v, q) in enumerate(((-.300, .640, .060), (-.160, .780, .070), (.060, .840, .050), (.240, .720, .070), (.380, .560, .050))):
        pannello(poligono(22, q), pittura("carminio" if k % 2 else "arancio", 0, lucido=.9), .050, .020, x=x + u, y=v, smusso=.022)
    z = pannello(gi(curva([(x - .140, .440), (x + .140, .440), (x + .340, .040), (x + .520, -.420), (x + .400, -.740), (x, -.800), (x - .400, -.740), (x - .520, -.420), (x - .340, .040)])), cr, .140, .024, smusso=.058)
    pannello(gi(curva([(x - .170, .480), (x, .560), (x + .170, .480), (x + .230, .240), (x + .160, .060), (x + .110, .240), (x + .040, .020), (x - .030, .220), (x - .100, -.060), (x - .170, .160), (x - .230, .260)], True, 6)), pittura("carminio", 0, lucido=1.), .050, z - .020, smusso=.022)
    for u, v in ((-.080, .360), (.090, .380), (.010, .260)):
        pannello(poligono(20, .040), pittura("verde", 0, lucido=.6), .020, z + .024, x=x + u, y=v, smusso=.009)
    occhi(x, -.240, .140, .060, z, (0, .008))
    segno([(x - .130, -.420), (x, -.490), (x + .130, -.420)], .030, pittura("marrone", 0), z)
    targa(.700, -.040, 1.440, .920, "mattone", "giallo", (("Arancineria", SANCREEK, .250, 1.220, .210, "giallo"), ("Siciliana", SANCREEK, -.010, 1.000, .190, "crema"), ("pizze · rustici · panzerotti", OSWALD, -.310, 1.220, .120, "giallo")), legno=True)


@insegna("maglie_tlendy")
def f():
    """Abbigliamento: la freccia della moda che sale, cucita col filo di un rocchetto."""
    strada((3.2, 1.9))
    le = vero("oak_veneer_01", .5, tinge=(.82, .60, .38), luce=1.1)
    x = -1.120
    for y in (-.300, -.810):
        pannello(rett(.460, .110, .04), le, .130, .020, x=x, y=y, smusso=.036)
    for k in range(7):
        pannello(rett(.340 + .020 * (k % 2), .062, .028), pittura("carminio", 0, lucido=.6), .100, .024, x=x, y=-.740 + .062 * k, smusso=.026)
    p = [(x + .160, -.380), (-.800, -.120), (-.480, .140), (-.200, -.060), (.240, .560)]
    pannello(gi(riga(p, .100)), pittura("carminio", 0, lucido=.6), .060, .060, smusso=.026)
    for a, b in zip(p, p[1:]):
        n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / .1))
        for k in range(n):
            t0, t1 = (k + .2) / n, (k + .7) / n
            tubo([(a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0, .120), (a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1, .120)], .008, pittura("crema", 0), morbido=False)
    g = math.degrees(math.atan2(.62, .44))
    pannello(gi(spostata([(-.060, .180), (.220, 0), (-.060, -.180)], .260, .590, g)), pittura("carminio", 0, lucido=.6), .070, .062, smusso=.028)
    m = lambda p: gi(spostata(p, .900, .480, -52))
    sagomato([m([(-.380, .030), (-.340, .046), (-.200, .046), (.420, .000), (-.200, -.046), (-.340, -.046), (-.380, -.030)]), spostata(spostata(rett(.110, .034, .015), -.270, 0), .900, .480, -52)[::-1]], .040, metallo("acciaio", .05, .1, .08), .030, .012)
    tubo([(.420, .760, .070), (.560, .840, .080), (.734, .693, .085), (.860, .760, .060), (1.060, .700, .050), (1.240, .780, .040)], .010, pittura("carminio", 0))
    targa(.560, -.400, 1.720, .840, "nero", "carminio", (("Trendy", SHRIK, .110, 1.300, .270, "crema"), ("moda donna · uomo", OSWALD, -.215, 1.240, .130, "giallo")), z=.080)


@insegna("maglie_gioie_samalcanda")
def f():
    """Regali: il cammello carico di pacchi che arriva dalla via della seta, col fiocco in testa."""
    strada((3.2, 1.8))
    figura_("camel", -.860, -.080, .020, 1.240, pittura("ocra", .04, lucido=.4), d=.090)
    for k, (u, v, w, h, c, n) in enumerate(((-.980, .560, .340, .260, "carminio", "giallo"), (-.660, .540, .260, .220, "azzurro", "crema"), (-.820, .760, .220, .170, "verde", "giallo"))):
        z = pannello(rett(w, h, .015), pittura(c, 0, lucido=.6), .100, .060 + .006 * k, x=u, y=v, smusso=.022)
        scatola(.040, h * .96, .005, pittura(n, 0), u, v, z, 0)
        scatola(w * .96, .036, .004, pittura(n, 0), u, v, z, 0)
    targa(.720, -.060, 1.400, .920, "viola", "ocra", (("Gioie", LIMELIGHT, .250, None, .210, "giallo"), ("Samarcanda", LIMELIGHT, -.010, 1.200, .170, "crema"), ("idee regalo", YESEVA, -.300, .860, .130, "giallo")))


@insegna("maglie_holus")
def f():
    """Ristorante: l'occhio di Horus che guarda un piatto di orecchiette: il dio falco ha fame."""
    strada((3.2, 1.9))
    or_ = metallo("oro", .1, .1, .08)
    x, Y = -.840, .260
    pannello(gi(curva([(x - .560, Y + .040), (x - .240, Y + .280), (x + .140, Y + .280), (x + .600, Y + .040), (x + .140, Y - .190), (x - .240, Y - .190)])), pittura("crema", .02), .070, .020, smusso=.020)
    z = .090
    pannello(poligono(44, .190), pittura("blu", 0, lucido=.9), .040, z - .004, x=x, y=Y + .050, smusso=.018)
    sagomato([poligono(30, .096)], .006, pittura("nero", 0), z + .036, .002, x, Y + .050)
    sagomato([poligono(18, .032)], .004, pittura("bianco", 0), z + .042, .001, x + .040, Y + .090)
    for p, l in (([(x - .580, Y + .030), (x - .240, Y + .300), (x + .140, Y + .300), (x + .640, Y + .030)], .070), ([(x - .580, Y + .030), (x - .240, Y - .200), (x + .140, Y - .200), (x + .640, Y + .030)], .070), ([(x - .480, Y + .320), (x - .160, Y + .480), (x + .200, Y + .470), (x + .620, Y + .260)], .090)):
        pannello(gi(riga(curva(p, False, 10), l)), or_, .060, .060, smusso=.024)
    pannello(gi([(x - .060, Y - .190), (x + .060, Y - .190), (x + .020, Y - .560), (x - .060, Y - .560)]), or_, .060, .061, smusso=.022)
    s_ = [(x + .160, Y - .190)] + [(x + .420 + (.160 - .00030 * g) * math.cos(math.radians(g)), Y - .480 + (.160 - .00030 * g) * math.sin(math.radians(g))) for g in range(-80, 380, 20)]
    tubo([(u, v, .090) for u, v in s_], .034, or_)
    pannello(ovale(.560, .110, 54), pittura("bianco", .0, lucido=1.), .100, .030, x=x, y=-.740, smusso=.036)
    for k in range(9):
        pannello(spostata(ovale(.066, .050, 20), x - .340 + .085 * k, -.690 + .030 * (k % 3), 30 * k), pittura("giallo", .02, lucido=.4), .070, .070 + .003 * k, smusso=.026)
    targa(.760, -.040, 1.320, .880, "blu", "ocra", (("Horus", CINZEL, .110, 1.100, .270, "giallo"), ("cucina salentina", CINZEL, -.225, 1.080, .115, "crema")))


@insegna("maglie_whoreman")
def f():
    """Abbigliamento: il gentiluomo invisibile: cappello, baffi e papillon. Il resto è buona educazione."""
    strada((3.2, 1.9))
    x = -.920
    ne = pittura("nero", .03, lucido=.5)
    m = lambda p: gi(spostata(p, x + .030, .480, 10))
    pannello(m(raccorda([(-.270, 0), (.270, 0), (.300, .360), (-.300, .360)], .04)), ne, .130, .024, smusso=.044)
    pannello(m(spostata(rett(.580, .090, .01), 0, .060)), pittura("carminio", 0, lucido=.5), .136, .023, smusso=.030)
    pannello(m(curva([(-.500, .060), (-.300, -.020), (.300, -.020), (.500, .060), (.320, -.070), (-.320, -.070)])), ne, .160, .026, smusso=.030)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(0, .060), (.140, .130), (.290, .050), (.430, .190), (.400, -.030), (.160, -.090), (0, -.040)])]), ne, .070, .030 + (.002 if s > 0 else 0), smusso=.030)
        pannello(gi(raccorda([(x + s * .030, -.380), (x + s * .320, -.240), (x + s * .320, -.620), (x + s * .030, -.480)], .04)), pittura("carminio", .0, lucido=.5), .080, .030 + (.001 if s > 0 else 0), smusso=.034)
        pannello(gi([(x + s * .060, -.540), (x + s * .340, -.700), (x + s * .360, -.840), (x + s * .060, -.840)]), ne, .040, .014 + (.001 if s > 0 else 0), smusso=.014)
    pannello(rett(.120, .150, .04), pittura("carminio", .0, lucido=.5), .100, .030, x=x, y=-.430, smusso=.038)
    pannello(rett(.130, .300, .01), pittura("bianco", 0), .030, .012, x=x, y=-.690, smusso=.008)
    for v in (-.640, -.760):
        sagomato([poligono(16, .020)], .006, pittura("nero", 0), .042, .002, x, v)
    targa(.700, -.040, 1.440, .880, "crema", "nero", (("Gentleman", YESEVA, .110, 1.280, .220, "nero"), ("moda donna · uomo", YESEVA, -.215, 1.200, .115, "carminio")))


@insegna("maglie_la_dimora_della_pipa")
def f():
    """Tabaccheria: la pipa che è una casa: porta, finestra e il camino che fuma davvero."""
    strada((3.2, 1.9))
    le = vero("lacquered_cherry_wood", .8, tinge=(.60, .30, .14), lucido=.6)
    X = -1.000
    pannello(gi(riga(curva([(X + .200, -.620), (X + .700, -.560), (X + 1.060, -.420), (X + 1.480, -.330)], False, 12), .130)), pittura("nero", .0, lucido=.9), .090, .020, smusso=.040)
    z = pannello(gi(curva([(X - .360, .200), (X + .360, .200), (X + .400, -.200), (X + .340, -.620), (X + .100, -.800), (X - .140, -.800), (X - .340, -.620), (X - .400, -.200)])), le, .140, .030, smusso=.056)
    pannello(gi([(X - .480, .160), (X + .480, .160), (X + .200, .500), (X - .200, .500)]), pittura("mattone", .04), .160, .030, smusso=.030)
    pannello(rett(.140, .240, .01), pittura("terracotta", .05), .120, .024, x=X + .200, y=.500, smusso=.024)
    for k, (u, v, q) in enumerate(((.220, .680, .070), (.300, .760, .090), (.460, .800, .110), (.660, .800, .090))):
        pannello(poligono(26, q * .9), pittura("bianco", 0), .040, .016 + .002 * k, x=X + u, y=v, smusso=.017)
    pannello(gi([(X - .250, -.620), (X - .050, -.620)] + [(X - .150 + .100 * math.cos(math.radians(g)), -.300 + .100 * math.sin(math.radians(g))) for g in range(0, 181, 12)]), pittura("bosco", .03, lucido=.5), .012, z, smusso=.004)
    sagomato([poligono(14, .016)], .008, metallo("ottone"), z + .012, .002, X - .080, -.450)
    for u, v in ((.140, -.060), (.160, -.360), (-.150, -.020)):
        zz = pannello(rett(.190, .170, .01), pittura("crema", 0), .010, z, x=X + u, y=v, smusso=.003)
        LUCI.append(pannello(rett(.150, .130, .004), acceso((1., .76, .32), .9), .004, zz - .002, x=X + u, y=v, smusso=.001))
        scatola(.010, .130, .003, pittura("crema", 0), X + u, v, zz + .002, 0)
        scatola(.150, .010, .003, pittura("crema", 0), X + u, v, zz + .002, 0)
    targa(.700, .280, 1.440, .880, "bosco", "ocra", (("La Dimora", BERK, .240, 1.140, .230, "giallo"), ("della Pipa", BERK, -.040, 1.080, .200, "crema"), ("sali e tabacchi", BERK, -.305, 1.000, .125, "giallo")))


@insegna("maglie_powar")
def f():
    """Cartoleria: la matita coi muscoli che solleva un righello coi libri per pesi."""
    strada((3.2, 1.9))
    x = -.860
    gl = pittura("giallo", .02, lucido=.8)
    for s in (-1, 1):
        p = curva([(x + s * .120, .060), (x + s * .360, .020), (x + s * .400, .300), (x + s * .300, .560)], False, 8)
        pannello(gi(riga(p, .110)), gl, .080, .030 + .001 * s, smusso=.036)
        pannello(ovale(.110, .090, 26), gl, .090, .034, x=x + s * .340, y=.110, smusso=.038)
    pannello(gi([(x - .150, .300), (x + .150, .300), (x, .530)]), vero("oak_veneer_01", .3, tinge=(.90, .70, .46)), .100, .030, smusso=.030)
    pannello(gi([(x - .046, .460), (x + .046, .460), (x, .535)]), pittura("nero", 0), .110, .030, smusso=.020)
    z = pannello(rett(.300, .880, .01), gl, .120, .030, x=x, y=-.140, smusso=.034)
    pannello(rett(.310, .080, .01), metallo("acciaio", .1), .126, .028, x=x, y=-.560, smusso=.022)
    pannello(rett(.290, .140, .04), pittura("rosa", 0), .120, .030, x=x, y=-.650, smusso=.034)
    for s in (-1, 1):
        pannello(rett(.090, .140, .03), pittura("blu", 0), .070, .024, x=x + s * .080, y=-.770, smusso=.026)
    occhi(x, .060, .070, .042, z, (0, .008))
    segno([(x - .060, -.070), (x + .060, -.070)], .022, pittura("nero", 0), z)
    pannello(rett(1.140, .090, .01), pittura("crema", 0, lucido=.6), .050, .110, x=x, y=.620, smusso=.010)
    for k in range(18):
        scatola(.007, .040 if k % 3 else .060, .003, pittura("nero", 0), x - .480 + .0565 * k, .635, .160, 0)
    for s in (-1, 1):
        for k, c in enumerate(("carminio", "azzurro", "verde")):
            pannello(rett(.074, .400 - .060 * k, .01), pittura(c, 0, lucido=.5), .120, .040 + .002 * k, x=x + s * (.470 - .078 * k + .060), y=.640, smusso=.014)
    targa(.740, -.100, 1.360, .880, "carminio", "giallo", (("POWER", BANGERS, .110, 1.100, .290, "giallo"), ("cartoleria · scuola", OSWALD, -.230, 1.120, .135, "crema")))


@insegna("maglie_salvadore_caputo_shoes")
def f():
    """Calzature: la scarpa che si è messa la forma di legno col cappello: il signor Caputo in persona."""
    strada((3.2, 1.85))
    x = -.880
    cu = pittura("cacao", .03, lucido=1.)
    z = pannello(gi(curva([(x - .540, .160), (x - .160, .180), (x - .020, -.060), (x + .320, -.180), (x + .540, -.400), (x + .520, -.540), (x - .520, -.540), (x - .560, -.240)])), cu, .140, .040, smusso=.056)
    pannello(rett(1.080, .070, .02), pittura("nero", 0), .160, .040, x=x - .010, y=-.580, smusso=.018)
    pannello(rett(.300, .170, .02), pittura("nero", 0), .160, .041, x=x - .390, y=-.650, smusso=.022)
    for k in range(4):
        tubo([(x - .150 + .060 * k, .060 - .060 * k, z - .002), (x - .010 + .064 * k, .070 - .066 * k, z - .020)], .014, pittura("crema", 0), morbido=False)
    le = vero("oak_veneer_01", .5, tinge=(.84, .62, .38), luce=1.1)
    zl = pannello(gi(curva([(x - .480, .140), (x - .200, .140), (x - .170, .380), (x - .210, .560), (x - .470, .560), (x - .510, .380)])), le, .120, .036, smusso=.046)
    occhi(x - .340, .400, .070, .042, zl, (.008, 0))
    segno([(x - .400, .270), (x - .340, .245), (x - .280, .270)], .018, pittura("marrone", 0), zl)
    fe = pittura("bordeaux", .03, lucido=.3)
    pannello(gi(raccorda([(x - .480, .560), (x - .200, .560), (x - .220, .780), (x - .460, .780)], .05)), fe, .120, .044, smusso=.042)
    pannello(ovale(.270, .050, 40), fe, .150, .046, x=x - .340, y=.560, smusso=.024)
    tubo([(x + .140, .140, .030), (x + .200, .240, .030)], .014, pittura("giallo", 0), morbido=False)
    for s in (-1, 0, 1):
        pannello(spostata(rett(.110, .030, .012), x + .600, -.160 + .100 * s, 20 * s + 20), pittura("giallo", 0), .016, .012, smusso=.006)
    targa(.760, -.020, 1.300, .960, "bosco", "ocra", (("Salvadore", OLEO, .270, 1.080, .190, "crema"), ("Caputo Shoes", OLEO, .010, 1.120, .160, "giallo"), ("scarpe · borse", OSWALD, -.290, .960, .130, "crema")), legno=True)


@insegna("maglie_orazio_75")
def f():
    """Caffè: il cronometro di Orazio: 75 secondi per il caffè perfetto, non uno di più."""
    strada((3.2, 1.9))
    x = -.920
    ac = metallo("acciaio", .1, .1, .08)
    pannello(rett(.130, .170, .02), ac, .070, .014, x=x, y=.680, smusso=.026)
    pannello(rett(.240, .090, .04), ac, .090, .014, x=x, y=.790, smusso=.034)
    pannello(poligono(80, .640), ac, .130, .020, x=x, y=-.020, smusso=.050)
    z = pannello(poligono(80, .540), pittura("crema", 0, lucido=.6), .006, .149, x=x, y=-.020, smusso=.002)
    a = [(x, -.020)] + [(x + .500 * math.cos(math.radians(90 - g)), -.020 + .500 * math.sin(math.radians(90 - g))) for g in range(0, 271, 6)]
    pannello(gi(a), pittura("cacao", 0, lucido=.9), .010, z, smusso=.003)
    for k in range(20):
        g = math.radians(18 * k)
        sagomato([spostata(rett(.060 if k % 5 == 0 else .030, .012, .003), x + .505 * math.cos(g), -.020 + .505 * math.sin(g), 18 * k)], .003, pittura("carminio" if k % 5 == 0 else "ardesia", 0), z + .010, .0005)
    zz = pannello(poligono(40, .210), pittura("crema", 0), .010, z + .008, x=x, y=-.020, smusso=.003)
    piatta("75", ALFA, x, -.020, zz, None, .200, pittura("carminio", 0))
    targa(.700, -.040, 1.440, .880, "cacao", "ocra", (("Orazio 75", OLEO, .110, 1.240, .230, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.220, 1.240, .125, "giallo")))


@insegna("maglie_visionoddica_cillo")
def f():
    """Ottica: la civetta con le lenti da prova: la visione notturna è compresa nel prezzo."""
    strada((3.2, 1.9))
    x = -.920
    pi = pittura("marrone", .03, lucido=.3)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .340, .300), (x + s * .560, .000), (x + s * .500, -.460), (x + s * .360, -.620), (x + s * .300, -.200)])), pittura("cacao", .03, lucido=.3), .080, .020 + .001 * s, smusso=.034)
        pannello(gi([(x + s * .140, .600), (x + s * .400, .840), (x + s * .400, .440)]), pi, .080, .024, smusso=.028)
    z = pannello(gi(curva([(x - .400, .480), (x - .200, .660), (x + .200, .660), (x + .400, .480), (x + .440, -.100), (x + .340, -.620), (x, -.760), (x - .340, -.620), (x - .440, -.100)])), pi, .120, .030, smusso=.052)
    zp = pannello(ovale(.280, .370, 44), pittura("crema", 0, lucido=.2), .012, z - .006, x=x, y=-.320, smusso=.004)
    for j in range(4):
        for k in range(4 - (j % 2)):
            u = -.160 + .107 * k + (.053 if j % 2 else 0)
            segno([(x + u - .034, -.170 - .100 * j), (x + u, -.200 - .100 * j), (x + u + .034, -.170 - .100 * j)], .016, pi, zp)
    ne = pittura("nero", 0, lucido=.8)
    for s in (-1, 1):
        sagomato([spostata(poligono(50, .220), x + s * .225, .280), spostata(poligono(50, .165), x + s * .225, .280)[::-1]], .050, ne, z + .004, .016)
        zz = pannello(poligono(44, .170), pittura("giallo", 0, lucido=1.), .010, z + .002, x=x + s * .225, y=.280, smusso=.002)
        sagomato([poligono(34, .090)], .004, pittura("nero", 0), zz, .001, x + s * .225, .280)
        sagomato([poligono(18, .028)], .004, pittura("bianco", 0), zz + .004, .001, x + s * .225 + .034, .316)
        pannello(rett(.040, .070, .01), metallo("ottone"), .040, z + .010, x=x + s * .225, y=.520, smusso=.012)
        for k in range(3):
            pannello(ovale(.034, .060, 16), pittura("arancio", 0), .060, .040 + .001 * k, x=x + s * .160 - .060 + .060 * k, y=-.780, smusso=.018)
    pannello(gi([(x - .060, .180), (x + .060, .180), (x, .040)]), pittura("arancio", 0, lucido=.6), .060, z, smusso=.020)
    targa(.720, -.040, 1.400, .900, "notte", "giallo", (("Visione Ottica", JOSEFINO, .250, 1.200, .140, "crema"), ("Cillu", JOSEFINO, .010, None, .230, "giallo"), ("occhiali · lenti", JOSEFINO, -.270, 1.060, .125, "crema")))


@insegna("maglie_focacceria_capudo")
def f():
    """Panetteria: la testa di Capudo nella focaccia: olive per occhi, rosmarino per capelli."""
    strada((3.2, 1.9))
    x = -.900
    for k in range(13):
        g = 30 + 10 * k
        a = (x + .440 * math.cos(math.radians(g)), -.060 + .440 * math.sin(math.radians(g)))
        b = (x + (.720 + .060 * (k % 2)) * math.cos(math.radians(g)), -.060 + (.720 + .060 * (k % 2)) * math.sin(math.radians(g)))
        tubo([(*a, .050), (*b, .050)], .012, pittura("bosco", 0), morbido=False)
        for j in range(4):
            t = .25 + .22 * j
            o = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            for s in (-1, 1):
                pannello(gi(spostata([(0, .010), (.080, .006), (.080, -.006), (0, -.010)], o[0], o[1], g + s * 38)), pittura("verde", 0), .012, .044, smusso=.003)
    fo = granuloso((.92, .70, .36), (.74, .46, .16), 7, .012, .7)
    z = pannello(gi(curva([(x - .480, .060), (x - .340, .340), (x, .440), (x + .340, .340), (x + .480, .060), (x + .440, -.400), (x, -.720), (x - .440, -.400)])), fo, .130, .030, smusso=.056)
    for s in (-1, 1):
        sagomato([spostata(poligono(36, .090), x + s * .180, .060), spostata(poligono(36, .032), x + s * .180, .060)[::-1]], .050, pittura("nero", 0, lucido=1.), z - .006, .022)
    pannello(poligono(34, .100), pittura("carminio", .0, lucido=1.), .060, z - .006, x=x, y=-.140, smusso=.030)
    pannello(gi(curva([(x - .200, -.320), (x, -.380), (x + .200, -.320), (x + .100, -.480), (x - .100, -.480)])), pittura("viola", 0, lucido=.9), .020, z - .006, smusso=.008)
    targa(.720, -.040, 1.400, .900, "mattone", "crema", (("Focacceria", SANSITA, .250, 1.160, .200, "crema"), ("Capudo", SANSITA, -.010, 1.000, .210, "giallo"), ("pane · friselle · pizzi", OSWALD, -.310, 1.120, .120, "crema")), legno=True)


@insegna("maglie_prind_co")
def f():
    """Copisteria: il principe delle stampe: la corona esce dalla fotocopiatrice, in tre copie."""
    strada((3.2, 1.85))
    x = -.860
    gr = pittura("grigio", .04, lucido=.6)
    for k in range(3):
        m = lambda p: gi(spostata(p, x + .360 - .020 * k, .500 + .030 * k, -14 + 12 * k))
        zz = pannello(m(rett(.560, .560, .01)), pittura("bianco", 0, lucido=.1), .012, .020 + .016 * k, smusso=.002)
        co = [(-.180, -.120), (.180, -.120), (.220, .130), (.090, -.010), (0, .170), (-.090, -.010), (-.220, .130)]
        sagomato([m(co)], .004, pittura(("rosa", "arancio", "carminio")[k], 0), zz, .001)
    z = pannello(rett(1.260, .700, .05), gr, .150, .050, x=x, y=-.280, smusso=.040)
    pannello(rett(1.340, .130, .04), pittura("ardesia", .03, lucido=.6), .170, .050, x=x, y=.110, smusso=.036)
    pannello(rett(.800, .050, .01), pittura("nero", 0), .006, z - .001, x=x - .140, y=-.420, smusso=.001)
    occhi(x - .140, -.170, .130, .060, z, (.006, .010))
    for k, c in enumerate(("verde", "giallo", "carminio")):
        pannello(poligono(22, .038), pittura(c, 0, lucido=1.), .024, z - .002, x=x + .380, y=-.140 - .130 * k, smusso=.010)
    for s in (-1, 1):
        pannello(rett(.180, .160, .02), pittura("ardesia", .03), .130, .050, x=x + s * .460, y=-.690, smusso=.026)
    targa(.780, -.060, 1.280, .880, "carminio", "crema", (("PRINT&CO", PAYTONE, .110, 1.100, .190, "crema"), ("stampe · fototessere", OSWALD, -.210, 1.080, .130, "giallo")), z=.030)


@insegna("maglie_leopaldi")
def f():
    """Caffè: la siepe e la luna: sempre caro mi fu quest'ermo caffè."""
    strada((3.2, 1.9))
    z = pannello(rett(2.860, 1.020, .03), pittura("notte", .03, lucido=.4), .030, .012, y=.400, smusso=.010)
    for u, v, q in ((-1.160, .720, .030), (-.820, .560, .022), (-.400, .780, .028), (.140, .640, .022), (1.260, .480, .026), (.460, .800, .020)):
        pannello(stella(u, v, 5, q * 1.4, q * .6), pittura("giallo", 0), .005, z, smusso=.001)
    LUCI.append(pannello(poligono(50, .200), acceso((1., .92, .66), .9), .010, z, x=.860, y=.600, smusso=.003))
    ve = [pittura("bosco", .03, lucido=.4), pittura("verde", .03, lucido=.4), pittura("oliva", .03, lucido=.4)]
    r = random.Random(7)
    for k in range(34):
        u = -1.360 + 2.720 * (k % 17) / 16
        pannello(poligono(9, r.uniform(.100, .135)), ve[k % 3], .070, .050 + .0016 * k, x=u, y=.060 + .110 * (k // 17) + r.uniform(-.02, .03), smusso=.030)
    X = -.420
    ce = pittura("bianco", 0, lucido=1.)
    sagomato([spostata(ovale(.110, .100, 28), X + .260, .420), spostata(ovale(.062, .056, 28), X + .250, .420)[::-1]], .050, ce, .060, .018)
    zc = pannello(gi(curva([(X - .260, .580), (X + .260, .580), (X + .220, .300), (X + .100, .200), (X - .100, .200), (X - .220, .300)])), ce, .100, .050, smusso=.040)
    occhi(X, .460, .090, .044, zc, (.014, .012))
    segno([(X - .050, .340), (X, .330), (X + .050, .340)], .018, pittura("nero", 0), zc)
    targa(0, -.500, 2.860, .740, "bosco", "ocra", (("Leopaldi", PLAYBALL, .100, 1.680, .310, "crema"), ("caffè · cornetti · pasticciotti", YESEVA, -.225, 2.000, .125, "giallo")), legno=True, z=.030)


@insegna("maglie_pede_1979")
def f():
    """Calzature: il piedone che prova la scarpa da bambino: nel 1979 gli stava."""
    strada((3.2, 1.9))
    x = -.920
    pe = pittura("salmone", .02, lucido=.3)
    z = pannello(gi(curva([(x - .200, .700), (x, .820), (x + .220, .700), (x + .240, .300), (x + .330, -.060), (x + .300, -.320), (x, -.420), (x - .290, -.320), (x - .320, -.020), (x - .240, .300)])), pe, .120, .030, smusso=.054)
    for k, (u, v, q) in enumerate(((-.290, -.400, .130), (-.090, -.480, .090), (.070, -.480, .080), (.200, -.440, .072), (.310, -.370, .062))):
        zz = pannello(ovale(q, q * 1.15, 28), pe, .110, .036 + .002 * k, x=x + u, y=v, smusso=q * .4)
        pannello(ovale(q * .56, q * .46, 20), pittura("rosa", 0, lucido=1.), .008, zz - .002, x=x + u, y=v - q * .40, smusso=.002)
    occhi(x, .440, .100, .052, z, (0, -.014))
    segno([(x - .070, .270), (x, .300), (x + .070, .270)], .024, pittura("bordeaux", 0), z)
    sc = pittura("azzurro", 0, lucido=.9)
    Y = -.740
    pannello(gi(curva([(x - .230, Y + .130), (x - .060, Y + .130), (x - .020, Y + .030), (x + .170, Y - .010), (x + .230, Y - .090), (x - .240, Y - .090)])), sc, .090, .050, smusso=.034)
    pannello(rett(.490, .040, .012), pittura("bianco", 0), .100, .050, x=x - .004, y=Y - .100, smusso=.012)
    targa(.700, -.040, 1.440, .880, "cacao", "ocra", (("Pede 1979", SHRIK, .110, 1.260, .230, "crema"), ("scarpe · borse", OSWALD, -.220, 1.040, .140, "giallo")), legno=True)


@insegna("maglie_l_uomo_hairdlesser_toto")
def f():
    """Parrucchiere: l'uomo di profilo fatto da un pettine: i denti sono la frangia."""
    strada((3.2, 1.9))
    x = -.900
    ne = pittura("nero", .03, lucido=.6)
    a = gi(curva([(x - .300, .420), (x + .140, .480), (x + .300, .300), (x + .300, .140), (x + .420, -.040), (x + .320, -.100), (x + .340, -.200), (x + .290, -.250), (x + .310, -.340), (x + .200, -.460), (x + .020, -.460), (x + .040, -.760), (x - .400, -.760), (x - .360, -.300), (x - .440, .100)], True, 5))
    z = pannello(a, pittura("crema", .03, lucido=.3), .100, .020, smusso=.036)
    pannello(gi(curva([(x + .220, -.240), (x + .320, -.300), (x + .250, -.520), (x + .060, -.560), (x - .120, -.240), (x - .060, -.060), (x + .020, -.240)])), ne, .040, z - .010, smusso=.018)
    sagomato([ovale(.040, .030, 18)], .004, ne, z, .001, x + .200, .120)
    segno([(x + .110, .220), (x + .280, .230)], .030, ne, z)
    pannello(ovale(.070, .100, 24), pittura("salmone", 0), .030, z - .010, x=x - .110, y=.040, smusso=.013)
    m = lambda p: gi(spostata(p, x - .020, .560, -8))
    ro = pittura("carminio", .0, lucido=1.)
    pannello(m(rett(.980, .170, .06)), ro, .060, .100, smusso=.026)
    for k in range(13):
        pannello(m(spostata(rett(.036, .270, .014), -.420 + .070 * k, -.190)), ro, .050, .104, smusso=.014)
    targa(.700, -.040, 1.440, .900, "nero", "carminio", (("L'Uomo", PAYTONE, .230, None, .230, "crema"), ("Hairdresser", PAYTONE, -.050, 1.200, .160, "crema"), ("taglio · piega", OSWALD, -.310, .940, .130, "giallo")))


@insegna("maglie_prondo_bio")
def f():
    """Market: la cornetta del telefono è una banana: pronto, chi è? Il biologico."""
    strada((3.2, 1.9))
    x = -.880
    ve = pittura("verde", .03, lucido=.8)
    z = pannello(gi(curva([(x - .300, .160), (x + .300, .160), (x + .480, -.200), (x + .560, -.620), (x - .560, -.620), (x - .480, -.200)])), ve, .120, .020, smusso=.050)
    pannello(rett(1.160, .090, .04), pittura("bosco", .03, lucido=.6), .130, .020, x=x, y=-.640, smusso=.034)
    zd = pannello(poligono(60, .290), pittura("crema", 0, lucido=.6), .020, z - .010, x=x, y=-.230, smusso=.008)
    for k in range(10):
        g = math.radians(60 + 30 * k)
        pannello(poligono(20, .042), pittura(("carminio", "arancio", "viola", "verde", "giallo")[k % 5], 0, lucido=.9), .016, zd, x=x + .200 * math.cos(g), y=-.230 + .200 * math.sin(g), smusso=.007)
    pannello(goccia(0, 0, .190, .110, 60), pittura("verde", 0), .010, zd, x=x, y=-.230, smusso=.004)
    for s in (-1, 1):
        pannello(rett(.100, .130, .02), ve, .080, .020, x=x + s * .200, y=.200, smusso=.026)
    ba = pittura("giallo", .03, lucido=.6)
    zb = pannello(gi(curva([(x - .640, .220), (x - .400, .520), (x, .640), (x + .400, .520), (x + .640, .220), (x + .520, .200), (x + .300, .340), (x, .400), (x - .300, .340), (x - .520, .200)])), ba, .130, .060, smusso=.054)
    tubo([(x - .560, .290, zb - .030), (x - .300, .460, zb - .004), (x, .530, zb), (x + .300, .460, zb - .004), (x + .560, .290, zb - .030)], .008, pittura("ocra", 0))
    for s in (-1, 1):
        pannello(poligono(18, .050), pittura("marrone", 0), .080, .084, x=x + s * .600, y=.190, smusso=.020)
    targa(.760, -.040, 1.320, .900, "bosco", "giallo", (("Pronto Bio", LILITA, .110, 1.120, .210, "crema"), ("alimentari · casa", LILITA, -.215, 1.060, .130, "giallo")), legno=True)


costruisci_tutte()
