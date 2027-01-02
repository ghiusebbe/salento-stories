"""Le insegne di Cutrofiano, prima parte (trentanovesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("cutrofiano_melcato_della_scarpa_di_luig")
def f():
    """Calzature: la bancarella del mercato, tendone a righe e scarpe in mostra."""
    strada((3.2, 1.75))
    for s in (-1, 1):
        tubo([(s * 1.300, -.300, .030), (s * 1.300, .700, .030)], .026, metallo("acciaio", .3), morbido=False)
    n = 12
    for k in range(n):
        x0, x1 = -1.40 + 2.80 * k / n, -1.40 + 2.80 * (k + 1) / n
        m = (x0 + x1) / 2
        p = [(x0 * .93, .800), (x0, .500)] + [(m + (x1 - x0) / 2 * math.cos(math.radians(g)), .500 + .085 * math.sin(math.radians(g))) for g in range(200, 341, 20)] + [(x1, .500), (x1 * .93, .800)]
        pannello(gi(p), stoffa("carminio" if k % 2 else "crema"), .070, .030, smusso=.014)
    for k, (f_, x, c) in enumerate((("ballerina-shoes", -.860, "carminio"), ("walking-boot", -.280, "marrone"), ("ballerina-shoes", .300, "petrolio"), ("walking-boot", .880, "notte"))):
        figura_(f_, x, .175, .030, .300 if k % 2 == 0 else .440, pittura(c, .04, lucido=.5), d=.036)
    targa(0, -.480, 2.86, .700, "petrolio", "crema", (("Mercato della Scarpa", OLEO, .090, 2.44, .240, "crema"), ("scarpe · borse", OLEO, -.210, 1.10, .130, "giallo")), legno=True)


@insegna("cutrofiano_glandi_firme")
def f():
    """Calzature: la stilografica coricata, che ha appena messo la firma."""
    strada((3.2, 1.45))
    oro_ = metallo("oro", .15, .1, .1)
    y = .400
    tornio_x([(0, -.50), (.120, -.50), (.150, -.40), (.160, .50), (.150, 1.10), (.090, 1.36), (0, 1.40)], pittura("bordeaux", .04, lucido=.9), 0, y, .060, .8)
    tornio_x([(0, -.10), (.168, -.10), (.168, -.02), (0, -.02)], oro_, 0, y, .060, .8)
    tornio_x([(0, -.90), (.085, -.90), (.110, -.50), (0, -.50)], pittura("nero", .05, lucido=.9), 0, y, .060, .8)
    z = pannello(gi(curva([(-1.400, y), (-1.160, y + .120), (-.880, y + .100), (-.880, y - .100), (-1.160, y - .120)])), oro_, .030, .050, smusso=.012)
    sagomato([gi(riga([(-1.380, y), (-1.080, y)], .010))], .002, pittura("nero", 0), z, .0005)
    sagomato([poligono(20, .026)], .002, pittura("nero", 0), z, .0005, -1.070, y)
    sul_muro("Grandi Firme", DAFOE, .060, -.130, 2.40, .400, pittura("notte", .04))
    tubo([(-1.390, y - .02, .030), (-1.400, .150, .014), (-1.360, -.100, .014), (-1.300, -.330, .014), (-.80, -.400, .014), (.20, -.360, .014), (1.30, -.400, .014)], .014, pittura("notte", .04))
    sul_muro("scarpe · borse", YESEVA, .100, -.560, 1.10, .135, pittura("bordeaux", .04))


@insegna("cutrofiano_sergione")
def f():
    """Calzature: la scarpa di Sergione, numero cinquantadue. Ci si entra in due."""
    strada((3.2, 1.6))
    a = gi(curva([(-1.360, .620), (-1.040, .680), (-.760, .600), (-.400, .330), (.100, .190), (.700, .150), (1.180, .020), (1.350, -.250), (1.330, -.440), (0, -.470), (-1.380, -.470), (-1.420, -.100)], True, 8))
    z = pannello(a, pittura("blu", .08, lucido=.5), .100, .012, smusso=.044)
    pannello(gi(curva([(-1.370, -.440), (0, -.440), (1.370, -.420), (1.350, -.640), (0, -.660), (-1.350, -.660)], True, 6)), plastica("bianco", .2, .6), .130, .010, smusso=.030)
    for k in range(5):
        x, y = -.640 + .190 * k, .470 - .085 * k
        tubo([(x - .060, y - .100, z - .002), (x + .020, y + .010, z + .014), (x + .060, y + .060, z - .030)], .022, pittura("bianco", .02))
    zt = pannello(poligono(40, .160), pittura("giallo", .05), .014, z - .002, x=-1.160, y=.330, smusso=.005)
    piatta("52", OSWALD, -1.160, .330, zt, None, .150, pittura("nero", 0), peso=700)
    piatta("Sergione", PAYTONE, -.100, -.080, z + .0004, 1.90, .300, pittura("panna", .05), grasso=.004)
    piatta("scarpe · borse", PAYTONE, -.100, -.330, z + .0004, 1.10, .115, pittura("giallo", .03))


@insegna("cutrofiano_franchina_blanca")
def f():
    """Boutique: il guanto bianco lungo, da sera, col bottone di perla."""
    strada((3.2, 1.3))
    st = stoffa("bianco")
    z = pannello(rett(2.10, .620, .05), st, .050, .012, x=.370, smusso=.022)
    pannello(gi(curva([(-.700, .300), (-1.000, .330), (-1.060, .0), (-1.000, -.290), (-.700, -.300)], False, 8)), st, .060, .013, smusso=.026)
    for y, l, g in ((.230, .340, 4), (.090, .440, 2), (-.060, .430, -1), (-.200, .340, -5)):
        pannello(spostata(rett(l, .125, .0620), -1.000 - l / 2 + .080, y, -g), st, .056, .014 + .001 * abs(g), smusso=.024)
    pannello(spostata(rett(.420, .140, .069), -.800, .420, 155), st, .050, .010, smusso=.024)
    for k in range(3):
        pannello(poligono(24, .032), pittura("panna", 0, lucido=1.), .030, z - .004, x=1.290, y=.160 - .160 * k, smusso=.013)
    for y in (.265, -.265):
        tubo([(-.60, y, z - .001), (1.36, y, z - .001)], .006, pittura("tortora", 0), morbido=False)
    piatta("Franchina Blanca", PLAYBALL, .290, .070, z + .0003, 1.66, .220, pittura("bordeaux", .04, lucido=0))
    piatta("moda donna", YESEVA, .290, -.165, z + .0003, .76, .105, pittura("nero", .03, lucido=0))


@insegna("cutrofiano_lampadari_melissa")
def f():
    """Illuminazione: il lampadario a bracci, e le gocce le fa a forma di ape. Melissa vuol dire ape."""
    strada((3.2, 1.6), alone=.12)
    ot = metallo("ottone", .2, .1, .1)
    tubo([(0, .760, .040), (0, .300, .040)], .022, ot, morbido=False)
    pannello(poligono(40, .130), ot, .090, .020, y=.360, smusso=.040)
    for s in (-1, 1):
        for x, y in ((.520, .330), (.960, .360), (1.330, .400)):
            tubo([(0, .330, .040), (s * x * .5, .100, .050), (s * x * .92, .140, .050), (s * x, y - .060, .050)], .018, ot)
            pannello(gi([(s * x - .080, y - .050), (s * x + .080, y - .050), (s * x + .050, y - .100), (s * x - .050, y - .100)]), ot, .060, .030, smusso=.016)
            pannello(rett(.056, .150, .01), pittura("panna", .03), .050, .030, x=s * x, y=y + .030, smusso=.018)
            LUCI.append(sagomato([goccia(0, 0, .170, .090, 90)], .020, acceso((1., .66, .24), 1.), .040, .008, s * x, y + .180))
    targa(0, -.300, 2.60, .640, "crema", "ocra", (("Lampadari Melissa", YESEVA, .080, 2.16, .220, "nero"), ("lampadari · lampade", YESEVA, -.180, 1.50, .125, "mattone")), z=.075)
    for s in (-1, 1):
        pannello(ovale(.095, .060, 30), pittura("giallo", .04, lucido=.7), .050, .040, x=s * .700, y=-.700, smusso=.022)
        for dx in (-.030, .030):
            scatola(.022, .100, .003, pittura("nero", 0), s * .700 + dx, -.700, .0885, 0)
        for g in (60, 115):
            pannello(spostata(ovale(.070, .034, 20), s * .700 + .06 * math.cos(math.radians(g)), -.660, g), liscio((.86, .92, .94), .05, 1., 0), .010, .030 + .0001 * g, smusso=.003)


@insegna("cutrofiano_dolce_parte")
def f():
    """Gelateria: il ghiacciolo doppio, quello con due stecchi, da spezzare e farne metà per uno."""
    strada((3.2, 1.45))
    for s, c, t in ((1, "viola", "Dolce"), (-1, "fucsia", "Parte")):
        y = s * .330
        z = pannello(gi([(-1.000, y - .300), (1.060, y - .300)] + [(1.060 + .300 * math.cos(math.radians(g)), y + .300 * math.sin(math.radians(g))) for g in range(-75, 76, 15)] + [(1.060, y + .300), (-1.000, y + .300)]), liscio(col(c), .12, .9, .04), .100, .014, smusso=.046)
        pannello(rett(.520, .130, .06), vero("oak_veneer_01", .5, tinge=(.90, .72, .48), luce=1.3), .034, .040, x=-1.170, y=y, smusso=.012)
        piatta(t, FREDOKA, .020 if s > 0 else -.140, y, z, None, .330, pittura("panna", .05), peso=700)
    piatta("granite", FREDOKA, .950, .330, .1142, None, .120, pittura("giallo", .02), peso=600)
    piatta("gelati", FREDOKA, .900, -.330, .1142, None, .130, pittura("giallo", .02), peso=600)


@insegna("cutrofiano_vecchietto")
def f():
    """Ottica: gli occhiali del nonno, coi sopraccigli bianchi sopra e i baffi sotto."""
    strada((3.2, 1.75))
    bi = granuloso((.96, .95, .92), (.84, .82, .78), 40, .008, .9)
    mo = metallo("ottone", .15, .1, .1)
    for s in (-1, 1):
        pannello(gi([(s * u, v) for u, v in curva([(.240, .560), (.560, .740), (1.020, .760), (1.300, .600), (1.060, .630), (.640, .590), (.300, .480)])]), bi, .060, .020, smusso=.026)
        sagomato([spostata(poligono(70, .440), s * .640, .120), spostata(poligono(70, .390), s * .640, .120)[::-1]], .050, mo, .040, .020)
        pannello(poligono(70, .392), liscio((.82, .90, .92), .04, 1., 0), .012, .044, x=s * .640, y=.120, smusso=.003)
        sagomato([poligono(30, .080)], .006, pittura("nero", 0), .0562, .001, s * .600, .100)
        tubo([(s * 1.060, .180, .060), (s * 1.280, .220, .050), (s * 1.420, .200, .020)], .022, mo)
    tubo([(-.220, .160, .060), (0, .250, .070), (.220, .160, .060)], .024, mo)
    z = pannello(gi(curva([(0, -.240), (.400, -.200), (.900, -.290), (1.300, -.190), (1.430, -.300), (1.200, -.620), (.600, -.790), (0, -.740), (-.600, -.790), (-1.200, -.620), (-1.430, -.300), (-1.300, -.190), (-.900, -.290), (-.400, -.200)])), bi, .070, .014, smusso=.030)
    piatta("Vecchietto", OLEO, 0, -.440, z + .002, 1.50, .250, pittura("bordeaux", .04))
    piatta("occhiali · lenti", OLEO, 0, -.655, z + .002, 1.00, .110, pittura("petrolio", .03))


@insegna("cutrofiano_ninfea")
def f():
    """Estetica: la ninfea rosa aperta sulle sue foglie, in mezzo allo stagno."""
    strada((3.2, 1.1))
    z = pannello(ovale(1.430, .440, 80, .9), pittura("petrolio", .10, lucido=.8), .030, .010, y=-.080, smusso=.010)
    for q in (.94,):
        sagomato([spostata(ovale(1.430 * q, .440 * q, 80, .9), 0, -.080), spostata(ovale(1.430 * q - .008, .440 * q - .008, 80, .9), 0, -.080)[::-1]], .0016, pittura("menta", 0), z, .0004)
    for x, y, a, b in ((-1.020, -.240, .260, .110), (-.560, -.310, .220, .080)):
        pannello(ovale(a, b, 40), pittura("verde", .06, lucido=.5), .016, z, x=x, y=y, smusso=.006)
    x = -.860
    ro = [pittura(c, .03, lucido=.5) for c in ("rosa", "cipria")]
    for k, (g, l) in enumerate(((20, .38), (160, .38), (42, .46), (138, .46), (66, .52), (114, .52), (90, .56))):
        pannello(gi(spostata(curva([(0, .03), (l * .5, l * .17), (l, 0), (l * .5, -l * .17), (0, -.03)]), x, -.130, g)), ro[k % 2], .026, .046 + .004 * k, smusso=.010)
    for g in (35, 62, 90, 118, 145):
        pannello(gi(spostata(curva([(0, .03), (.13, .060), (.27, 0), (.13, -.060), (0, -.03)]), x, -.170, g)), ro[1], .024, .078 + .0004 * abs(90 - g), smusso=.009)
    pannello(ovale(.090, .060, 24), pittura("giallo", .03), .040, .100, x=x, y=-.130, smusso=.018)
    piatta("Ninfea", PARISIENNE, .440, .050, z + .0003, 1.20, .330, pittura("panna", .04), grasso=.008)
    piatta("bellezza · benessere", YESEVA, .440, -.250, z + .0003, 1.06, .096, pittura("rosa", .02))


@insegna("cutrofiano_bassotto")
def f():
    """Telefonia: il bassotto: lungo, basso, e sempre in linea."""
    strada((3.2, 1.5))
    pe = pittura("mattone", .10, lucido=.5)
    sc = pittura("cacao", .08, lucido=.5)
    for x in (-.860, -.640, .660, .880):
        pannello(rett(.150, .360, .07), pe, .060, .012 + (.016 if x in (-.860, .880) else 0), x=x, y=-.440, smusso=.026)
        pannello(spostata(ovale(.120, .060, 24), x + .040, -.600), pe, .070, .012 + (.016 if x in (-.860, .880) else 0), smusso=.024)
    tubo([(-1.000, .080, .050), (-1.200, .200, .050), (-1.360, .460, .040)], .038, pe)
    z = pannello(rett(2.20, .580, .28), pe, .100, .020, x=-.020, y=-.090, smusso=.044)
    pannello(gi(curva([(.820, .060), (.860, .480), (1.060, .620), (1.220, .480), (1.440, .400), (1.440, .270), (1.200, .220), (1.080, .0), (.960, -.160)])), pe, .100, .026, smusso=.040)
    pannello(gi(curva([(.880, .560), (1.000, .540), (1.020, .220), (.940, .0), (.820, .060), (.800, .320)])), sc, .040, .118, smusso=.018)
    pannello(ovale(.050, .042, 20), pittura("nero", 0, lucido=.9), .050, .090, x=1.420, y=.390, smusso=.020)
    sagomato([poligono(18, .030)], .006, pittura("nero", 0, lucido=.9), .124, .002, 1.130, .470)
    tubo([(.800, .020, .120), (.860, -.130, .126), (1.000, -.140, .124), (1.110, .020, .110)], .022, pittura("blu", .03))
    piatta("Bassotto", LILITA, -.140, -.020, z + .0003, 1.40, .290, pittura("crema", .05))
    piatta("smartphone · ricariche", LILITA, -.140, -.265, z + .0003, 1.44, .110, pittura("giallo", .02))


@insegna("cutrofiano_l_osteria_vini_dibini")
def f():
    """Ristorante: la bottiglia coricata con l'aureola, e dal collo è scappata la grazia di Dio."""
    strada((3.2, 1.35))
    ve = liscio((.06, .20, .11), .08, 1., .02)
    z = pannello(gi(raccorda([(-1.42, .0), (-1.42, .400), (.520, .400), (.800, .130), (1.300, .130), (1.300, -.130), (.800, -.130), (.520, -.400), (-1.42, -.400), (-1.42, .0)], .10)), ve, .110, .012, smusso=.050)
    pannello(rett(.100, .330, .03), ve, .120, .010, x=1.250, smusso=.036)
    sagomato([spostata(ovale(.090, .230, 40), 1.060, 0, 0), spostata(ovale(.060, .195, 40), 1.060, 0, 0)[::-1]], .030, metallo("oro", .1, .1, .1), .120, .012)
    zp = pannello(rett(1.700, .660, .03), pittura("crema", .12, lucido=.1), .006, z - .001, x=-.400, filo=pittura("bordeaux", .03), dentro=.030, spesso=.010, smusso=.002)
    piatta("Osteria", BERK, -.400, .190, zp, None, .130, pittura("petrolio", .03))
    piatta("Divini Vini", BERK, -.400, -.010, zp, 1.40, .230, pittura("bordeaux", .04))
    piatta("cucina salentina", BERK, -.400, -.215, zp, 1.00, .105, pittura("petrolio", .03))
    for x, y, q in ((1.400, .060, .045), (1.440, .220, .030), (1.380, .380, .050), (1.300, .520, .034)):
        pannello(poligono(28, q), pittura("bordeaux", .02, lucido=.9), .050, .020, x=x, y=y, smusso=.020)


@insegna("cutrofiano_didi")
def f():
    """Pizzeria: due mezze pizze, che messe in piedi sono due D."""
    strada((3.2, 1.55))
    cr = granuloso((.86, .58, .26), (.60, .32, .10), 7, .008, .8)
    po = granuloso((.72, .13, .05), (.58, .09, .03), 14, .003, .4)
    arco = lambda x, q, u=0: gi([(x + u + q * math.cos(math.radians(g)), q * math.sin(math.radians(g))) for g in range(-90, 91, 5)])
    for k, x in enumerate((-1.440, -.420)):
        pannello(arco(x, .700), cr, .080, .012, smusso=.034)
        zs = pannello(arco(x, .560, .060), po, .008, .088, smusso=.002)
        for u, v, g in ((.16, .42, 20), (.46, .30, 60), (.50, -.26, 110), (.18, -.44, 150)):
            pannello(spostata(ovale(.075, .060, 9), x + u, v, g), liscio((.94, .91, .84), .3, .6, 0), .012, zs - .001, smusso=.005)
            pannello(spostata(ovale(.060, .026, 20), x + u + .05, v - .07 * (1 if v > 0 else -1), g + 40), pittura("bosco", .04), .010, zs + .003, smusso=.003)
        piatta("D", ALFA, x + .250, .0, zs + .001, None, .420, pittura("panna", .04), grasso=.004)
    piatta("i", ALFA, -1.440 + .840, -.020, .012, None, .500, pittura("carminio", .05), grasso=.004)
    piatta("ì", ALFA, -.420 + .840, -.020, .012, None, .500, pittura("carminio", .05), grasso=.004)
    sul_muro("forno", ALFA, 1.060, .110, .66, .190, pittura("bosco", .04))
    sul_muro("a legna", ALFA, 1.060, -.140, .76, .190, pittura("bosco", .04))


@insegna("cutrofiano_pizzeria_rosticceria_di_ripa")
def f():
    """Rosticceria: il cartone della pizza aperto, col nome intero scritto sul coperchio, che ci sta appena."""
    strada((3.2, 1.75))
    ca = granuloso((.80, .62, .42), (.72, .54, .35), 50, .002, .9)
    z = pannello(rett(2.60, .980, .03), pittura("crema", .08, lucido=.1), .030, .012, y=.330, filo=pittura("carminio", .05), dentro=.045, spesso=.016, smusso=.006)
    piatta("Pizzeria-Rosticceria", LOBSTER, 0, .530, z, 2.10, .220, pittura("carminio", .05))
    piatta("di Ripa Maulo", LOBSTER, 0, .220, z, 1.70, .250, pittura("bosco", .05))
    piatta("pizze · rustici · panzerotti", LOBSTER, 0, -.020, z, 1.60, .125, pittura("nero", .03))
    pannello(gi([(-1.30, -.180), (1.30, -.180), (1.42, -.700), (-1.42, -.700)]), ca, .040, .010, smusso=.010)
    pannello(spostata(ovale(1.120, .200, 60), 0, -.430), granuloso((.86, .58, .26), (.60, .32, .10), 7, .008, .8), .050, .046, smusso=.022)
    zs = pannello(spostata(ovale(.980, .145, 60), 0, -.425), granuloso((.72, .13, .05), (.58, .09, .03), 14, .003, .4), .008, .090, smusso=.002)
    r = random.Random(12)
    for k in range(11):
        x = -.80 + .16 * k
        pannello(spostata(ovale(.070, .030, 9), x, -.425 + .055 * (-1) ** k, r.uniform(-20, 20)), liscio((.94, .91, .84), .3, .6, 0) if k % 3 else pittura("bosco", .04), .010, zs, smusso=.004)
    pannello(rett(2.86, .130, .02), ca, .110, .012, y=-.745, smusso=.010)


@insegna("cutrofiano_il_passato")
def f():
    """Elettronica: il televisore col tubo e le antenne. Trasmette solo repliche."""
    strada((3.2, 1.95))
    for s in (-1, 1):
        tubo([(0, .480, .050), (s * .560, .860, .050)], .012, metallo("acciaio", .1), morbido=False)
        pannello(poligono(20, .030), metallo("acciaio", .1), .040, .030, x=s * .560, y=.855, smusso=.016)
        pannello(rett(.100, .180, .02), pittura("nero", .05), .060, .010, x=s * .980, y=-.800, smusso=.016)
    pannello(ovale(.180, .070, 30), plastica("nero", .2, .7), .070, .014, y=.520, smusso=.026)
    le = vero("lacquered_cherry_wood", .5, tinge=(.46, .22, .09), lucido=.6)
    z = pannello(rett(2.76, 1.240, .12), le, .110, .012, y=-.120, smusso=.046)
    zs = pannello(rett(2.06, 1.040, .20), pittura("nero", .03, lucido=.6), .012, z - .002, x=-.240, y=-.120, smusso=.006)
    b = spostata(rett(1.92, .900, .24), -.240, -.120)
    zv = pannello(b, liscio((.30, .42, .43), .08, .9, .02), .010, zs, smusso=.005)
    ritaglia([spostata(rett(3, .010), 0, -.56 + .052 * k) for k in range(18)], largo_(b, -.02), pittura("acqua", 0), zv, .0006, 0)
    piatta("Il Passato", OLEO, -.240, -.020, zv + .005, 1.56, .300, pittura("crema", .04))
    piatta("elettronica · casa", OLEO, -.240, -.350, zv + .005, 1.16, .125, pittura("nero", .02))
    for y in (.260, -.020):
        pannello(poligono(40, .125), metallo("ottone", .2, .15, .1), .040, z - .002, x=1.080, y=y, smusso=.016)
        scatola(.024, .170, .012, pittura("nero", 0), 1.080, y, z + .038, .004)
    for k in range(6):
        scatola(.240, .016, .003, pittura("nero", 0), 1.080, -.260 - .056 * k, z, 0)


costruisci_tutte()
