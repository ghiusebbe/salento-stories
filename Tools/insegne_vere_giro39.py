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


@insegna("cutrofiano_fogrie")
def f():
    """Fiori: la e commerciale che ha messo le foglie, che da quella parte prendeva il sole."""
    strada((3.2, 1.8))
    z = pannello(rett(2.20, .860, .05), pittura("bordeaux", .13, lucido=.35), .034, .010, x=.330, filo=pittura("ocra", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Foglie", PLAYBALL, .480, .120, z, 1.40, .330, pittura("crema", .05))
    piatta("fiori · piante", YESEVA, .480, -.240, z, 1.10, .125, pittura("ocra", .03))
    ve = [pittura(c, .05, lucido=.4) for c in ("verde", "bosco", "salvia", "oliva")]
    for k, (x, y, g, l) in enumerate(((-1.06, .540, 100, .30), (-.84, .540, 58, .30), (-.72, .360, 20, .26), (-1.24, .440, 150, .28), (-1.30, .0, 185, .24), (-1.28, -.330, 215, .30), (-1.02, -.540, 265, .26), (-.70, -.500, 305, .28), (-.56, -.160, 10, .22))):
        pannello(gi(spostata(curva([(0, 0), (l * .4, l * .24), (l, 0), (l * .4, -l * .24)]), x, y, g)), ve[k % 4], .020, .050 + .002 * k, smusso=.007)
    piatta("&", ALFA, -.960, .0, .080, None, 1.060, pittura("bosco", .05, lucido=.5), grasso=.010)


@insegna("cutrofiano_erre_gioielli")
def f():
    """Gioielleria: la lettera R d'oro massiccio, e per puntino un brillante."""
    strada((3.2, 1.6))
    pannello(rett(1.100, 1.420, .10), stoffa("notte"), .060, .010, x=-.920, smusso=.040)
    piatta("R", CINZEL, -.920, .060, .0702, .860, .880, metallo("oro", .2, .1, .1), grasso=.016)
    b = pittura("celeste", .0, lucido=1.)
    pannello(gi([(-.720, -.440), (-.660, -.370), (-.540, -.370), (-.480, -.440), (-.600, -.590)]), b, .050, .074, smusso=.018)
    targa(.620, -.020, 1.66, .860, "petrolio", "ocra", (("Erre", CINZEL, .200, None, .230, "crema"), ("Gioielli", CINZEL, -.060, 1.30, .220, "crema"), ("gioielli · orologi", CINZEL, -.310, 1.20, .095, "ocra")))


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


@insegna("cutrofiano_da_pippino")
def f():
    """Bar: la moka di Pippino, coi baffi e la visiera come lui."""
    strada((3.2, 1.75))
    x = -.930
    ac = metallo("acciaio", .15, .1, .1)
    z = pannello(gi([(x - .330, -.760), (x + .330, -.760), (x + .230, -.120), (x - .230, -.120)]), ac, .100, .012, smusso=.034)
    pannello(rett(.520, .090, .03), ac, .110, .012, x=x, y=-.090, smusso=.030)
    z = pannello(gi([(x - .230, -.040), (x + .230, -.040), (x + .330, .480), (x - .440, .480), (x - .320, .340)]), ac, .100, .012, smusso=.034)
    tubo([(x + .280, .420, .050), (x + .520, .400, .050), (x + .500, .060, .050), (x + .440, .0, .050)], .040, plastica("nero", .3, .8))
    occhi(x + .020, .300, .100, .050, z, (.006, -.006))
    for s in (-1, 1):
        pannello(gi([(x + .02 + s * u, .100 + v) for u, v in curva([(0, .040), (.11, .060), (.22, .130), (.26, .070), (.14, -.040), (0, -.030)])]), pittura("nero", .03, lucido=.4), .030, z + (.003 if s > 0 else 0), smusso=.012)
    pannello(gi(curva([(x - .340, .500), (x - .260, .700), (x, .780), (x + .250, .700), (x + .330, .500)], False, 8)), stoffa("bordeaux"), .100, .020, smusso=.036)
    pannello(gi(curva([(x - .360, .540), (x, .570), (x + .360, .540), (x + .300, .450), (x, .440), (x - .480, .430)])), stoffa("bordeaux"), .130, .020, smusso=.022)
    targa(.620, -.060, 1.66, .900, "petrolio", "crema", (("Da Pippino", LOBSTER, .130, 1.40, .300, "crema"), ("caffè leccese · rustici", LOBSTER, -.240, 1.30, .125, "giallo")), legno=True)


@insegna("cutrofiano_m_abbuffo")
def f():
    """Gelateria: la bocca aperta e un gelato da tre piani che ci sta entrando. Ci sta, ci sta."""
    strada((3.2, 1.6))
    x = -.820
    z = pannello(gi(curva([(x - .600, .100), (x - .300, .560), (x - .080, .500), (x + .080, .500), (x + .300, .560), (x + .600, .100), (x + .340, -.520), (x, -.660), (x - .340, -.520)])), pittura("carminio", .05, lucido=.8), .080, .012, smusso=.036)
    b = gi(curva([(x - .460, .080), (x - .220, .360), (x + .220, .360), (x + .460, .080), (x + .250, -.370), (x, -.460), (x - .250, -.370)]))
    zb = pannello(b, pittura("nero", 0, lucido=0), .004, z, smusso=.001)
    ritaglia([gi([(x - .6, .6), (x - .6, .190), (x + .6, .190), (x + .6, .6)])], largo_(b, -.02), pittura("bianco", 0, lucido=.9), zb, .014, 0)
    pannello(ovale(.250, .130, 30), pittura("salmone", .03, lucido=.6), .030, zb, x=x, y=-.310, smusso=.012)
    wa = granuloso((.88, .62, .30), (.74, .46, .18), 14, .005, .6)
    pannello(gi(spostata([(-.34, .0), (.0, .100), (.0, -.100)], x + .06, -.030, -35)), wa, .060, .050, smusso=.018)
    for k, c in enumerate(("rosa", "panna", "marrone")):
        u, v = x + .06 + (.05 + .150 * k) * math.cos(math.radians(-35)), -.030 + (.05 + .150 * k) * math.sin(math.radians(-35))
        pannello(poligono(40, .135 - .008 * k), pittura(c, .03, lucido=.6), .080, .050 + .010 * (2 - k), x=u, y=v, smusso=.036)
    targa(.640, -.030, 1.56, .880, "bordeaux", "crema", (("M'Abbuffo", LILITA, .120, 1.34, .260, "crema"), ("gelati · spumoni", LILITA, -.220, 1.20, .135, "giallo")))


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


@insegna("cutrofiano_delle_spine")
def f():
    """Bar: le pale di fico d'India coi frutti rossi, e la tazzina appoggiata con molta attenzione."""
    strada((3.2, 1.95))
    ve = pittura("verde", .08, lucido=.4)
    sp = pittura("crema", 0)
    P = ((-1.000, -.460, .250, .330, 0, .012), (-1.240, .060, .190, .270, 22, .022), (-.760, .060, .200, .280, -20, .026), (-1.020, .420, .170, .240, -4, .032))
    for x, y, a, b, g, z0 in P:
        z = pannello(spostata(ovale(a, b, 40), x, y, g), ve, .070, z0, smusso=.030)
        for u, v in ((0, 0), (.5, .3), (-.5, .3), (.4, -.4), (-.4, -.4), (0, .65), (0, -.7)):
            q = spostata([(u * a * .85, v * b * .9)], x, y, g)[0]
            for d in (40, 90, 140):
                tubo([(q[0], q[1], z), (q[0] + .034 * math.cos(math.radians(d)), q[1] + .034 * math.sin(math.radians(d)), z + .012)], .004, sp, morbido=False)
    for x, y, g in ((-1.360, .320, 26), (-.640, .340, -26), (-1.150, .650, 20)):
        pannello(spostata(ovale(.060, .090, 24), x, y, g), pittura("carminio", .04, lucido=.5), .060, .050, smusso=.024)
    bi = pittura("bianco", .02, lucido=.9)
    pannello(ovale(.190, .040, 30), bi, .060, .070, x=-.930, y=.660, smusso=.018)
    pannello(gi([(-1.030, .680), (-.830, .680), (-.780, .880), (-1.080, .880)]), bi, .080, .072, smusso=.022)
    sagomato([spostata(ovale(.075, .070, 24), -.770, .790), spostata(ovale(.042, .038, 24), -.770, .790)[::-1]], .026, bi, .080, .010)
    targa(.580, -.060, 1.72, .920, "bosco", "crema", (("Delle Spine", SANSITA, .140, 1.44, .290, "crema"), ("caffè in ghiaccio", SANSITA, -.160, None, .120, "giallo"), ("panini", SANSITA, -.320, None, .120, "giallo")), legno=True)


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


@insegna("cutrofiano_don_giovanni")
def f():
    """Abbigliamento: la mascherina nera, la rosa, e il catalogo delle conquiste che arriva a terra."""
    strada((3.2, 1.6))
    x = -.860
    a = gi(curva([(x, .300), (x + .260, .440), (x + .560, .420), (x + .620, .160), (x + .400, -.120), (x + .120, -.060), (x, .040), (x - .120, -.060), (x - .400, -.120), (x - .620, .160), (x - .560, .420), (x - .260, .440)]))
    o = [gi(curva([(x + s * .140, .160), (x + s * .290, .260), (x + s * .460, .220), (x + s * .320, .080)]))[::-1] for s in (-1, 1)]
    sagomato([a] + o, .050, stoffa("nero"), .020, .018)
    for s in (-1, 1):
        tubo([(x + s * .600, .250, .040), (x + s * .660, -.060, .030), (x + s * .600, -.340, .030)], .016, stoffa("bordeaux"))
    figura_("rose", x, -.420, .050, .560, pittura("carminio", .04, lucido=.5), d=.050)
    targa(.620, -.020, 1.66, .920, "nero", "ocra", (("Don", DAFOE, .250, None, .210, "giallo"), ("Giovanni", DAFOE, -.010, 1.40, .280, "crema"), ("moda · accessori", YESEVA, -.310, 1.14, .115, "ocra")))


@insegna("cutrofiano_idee_usate")
def f():
    """Telefonia: la lampadina dell'idea, di seconda mano: un cerotto, il cartellino, e va ancora."""
    strada((3.2, 1.75))
    x = -.960
    pannello(gi(curva([(x, .780), (x + .380, .560), (x + .400, .180), (x + .200, -.180), (x + .150, -.330), (x - .150, -.330), (x - .200, -.180), (x - .400, .180), (x - .380, .560)])), pittura("giallo", .02, lucido=1.), .110, .014, smusso=.050)
    for k in range(4):
        pannello(rett(.330 - .03 * (k == 3), .090, .035), metallo("acciaio", .3, .2, .2), .090, .014, x=x, y=-.400 - .088 * k, smusso=.030)
    ce = pittura("salmone", .04, lucido=.2)
    for k, g in enumerate((38, -52)):
        pannello(spostata(rett(.360, .110, .05), x + .120, .360, g), ce, .010, .124 + .010 * k, smusso=.004)
    tubo([(x + .140, -.300, .100), (x + .30, -.34, .100), (x + .36, -.42, .070)], .008, corda_())
    pannello(spostata(gi([(-.16, -.09), (.12, -.09), (.19, 0), (.12, .09), (-.16, .09)]), x + .330, -.560, 100), pittura("crema", .1, lucido=.1), .014, .060, smusso=.004)
    piatta("2ª", OSWALD, x + .330, -.590, .0742, None, .110, pittura("carminio", 0), peso=700)
    targa(.620, .0, 1.64, .900, "marrone", "crema", (("Idee Usate", PAYTONE, .120, 1.40, .250, "crema"), ("smartphone · ricariche", PAYTONE, -.220, 1.36, .115, "giallo")))


@insegna("cutrofiano_il_brigantino")
def f():
    """Tabacchi: il brigantino nella bottiglia. Come ci sia entrato, il tabaccaio non lo dice."""
    strada((3.2, 1.65))
    pannello(gi(raccorda([(-1.42, .2), (-1.42, .720), (.800, .720), (1.060, .320), (1.300, .320), (1.300, .080), (1.060, .080), (.800, -.320), (-1.42, -.320), (-1.42, .2)], .14)), liscio((.74, .86, .88), .05, 1., 0), .030, .010, smusso=.012)
    pannello(rett(.140, .200, .04), vero("oak_veneer_01", .6, tinge=(.78, .56, .34)), .060, .014, x=1.360, y=.200, smusso=.022)
    ma = pittura("blu", .05, lucido=.8)
    o = [(-1.34, -.240)] + [(-1.34 + 2.04 * k / 24, -.070 + .030 * (k % 2)) for k in range(25)] + [(.70, -.240)]
    pannello(gi(o), ma, .030, .042, smusso=.008)
    le = vero("lacquered_cherry_wood", .5, tinge=(.44, .20, .08), lucido=.5)
    pannello(gi(curva([(-.960, .100), (-.860, -.110), (.240, -.110), (.420, .140), (.200, .040), (-.700, .040)])), le, .050, .060, smusso=.018)
    tubo([(.34, .110, .080), (.600, .230, .080)], .012, le, morbido=False)
    for x in (-.580, .0):
        tubo([(x, .020, .070), (x, .660, .070)], .014, le, morbido=False)
        for y, w, h in ((.190, .440, .190), (.390, .380, .160), (.560, .280, .120)):
            pannello(gi(curva([(x - w / 2, y + h / 2), (x + w / 2, y + h / 2)], False, 2) + curva([(x + w / 2 + .03, y - h / 2), (x, y - h / 2 + .035), (x - w / 2 - .03, y - h / 2)], False, 6)), stoffa("crema"), .024, .080, smusso=.010)
        pannello(gi([(x, .690), (x, .620), (x - .150, .655)]), pittura("carminio", .02), .008, .070, smusso=.002)
    targa(0, -.560, 2.60, .460, "bordeaux", "ocra", (("Il Brigantino", BERK, .060, 1.50, .220, "crema"), ("tabacchi · giochi · ricariche", BERK, -.130, 1.60, .100, "giallo")), legno=True)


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


@insegna("cutrofiano_sbroglio")
def f():
    """Parrucchiere: un nodo di capelli tremendo, che passa dal pettine ed esce in riga."""
    strada((3.2, 1.45))
    r = random.Random(23)
    co = [pittura(c, .03, lucido=.5) for c in ("mattone", "marrone", "ocra", "cacao")]
    for k in range(13):
        y = -.480 + .080 * k
        p = [(-.985 + .400 * math.cos(r.uniform(0, 6.28)) * r.uniform(.5, 1.), .480 * math.sin(r.uniform(0, 6.28)) * r.uniform(.5, 1.), .030 + .008 * r.randrange(8)) for _ in range(7)]
        tubo(p + [(-.640, y * .9, .050), (-.400, y, .030), (.40, y, .026), (1.420, y, .026)], .017, co[k % 4])
    pl = plastica("nero", .2, .9)
    pannello(rett(.110, 1.340, .04), pl, .090, .050, x=-.440, smusso=.026)
    for k in range(14):
        pannello(rett(.300, .022, .008), pl, .030, .060, x=-.290, y=-.520 + .080 * k, smusso=.006)
    targa(.660, .0, 1.50, .760, "petrolio", "crema", (("Sbroglio", LOBSTER, .100, 1.20, .290, "crema"), ("taglio · piega", LOBSTER, -.220, .96, .130, "giallo")), z=.062)


@insegna("cutrofiano_didone")
def f():
    """Gioielleria: il cammeo della regina, con la corona e la cornice d'oro lavorata."""
    strada((3.2, 1.65))
    x = -.920
    oro_ = metallo("oro", .2, .1, .1)
    for k in range(28):
        g = 2 * math.pi * k / 28
        pannello(poligono(20, .052), oro_, .050, .014, x=x + .500 * math.cos(g), y=.660 * math.sin(g), smusso=.022)
    z = pannello(ovale(.510, .670, 70), oro_, .070, .012, x=x, smusso=.030)
    zc = pannello(ovale(.430, .590, 70), pittura("mattone", .06, lucido=.7), .020, z - .010, x=x, smusso=.008)
    bi = pittura("panna", .03, lucido=.6)
    pannello(gi(curva([(x + .020, .250), (x + .140, .180), (x + .170, .060), (x + .240, -.040), (x + .170, -.070), (x + .175, -.150), (x + .130, -.200), (x + .060, -.215), (x + .050, -.330), (x + .220, -.440), (x - .240, -.440), (x - .130, -.280), (x - .190, -.060), (x - .170, .140)])), bi, .024, zc - .002, smusso=.010)
    pannello(gi(curva([(x - .020, .260), (x - .200, .220), (x - .300, .060), (x - .290, -.180), (x - .190, -.300), (x - .130, -.180), (x - .100, .060), (x + .080, .170)])), bi, .032, zc + .001, smusso=.013)
    figura_("queen-crown", x - .030, .340, zc, .260, oro_, d=.026)
    targa(.600, -.020, 1.66, .860, "marrone", "ocra", (("Didone", CINZEL, .130, 1.30, .290, "crema"), ("gioielli · orologi", CINZEL, -.230, 1.24, .110, "ocra")))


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


@insegna("cutrofiano_maulo")
def f():
    """Pizzeria: la fetta che si stacca, e il filo di mozzarella che non vuole lasciarla andare."""
    strada((3.2, 1.45))
    cr = granuloso((.86, .58, .26), (.60, .32, .10), 7, .008, .8)
    po = granuloso((.72, .13, .05), (.58, .09, .03), 14, .003, .4)
    mo = liscio((.96, .92, .78), .3, .7, .02)
    sp = lambda x, q, a: gi([(x, 0)] + [(x + q * math.cos(math.radians(g)), q * math.sin(math.radians(g))) for g in range(180 - a, 181 + a, 3)])
    def fetta(x, a, spec):
        m = (lambda p: p) if not spec else (lambda p: gi([(2 * x - u, v) for u, v in p]))
        pannello(m(sp(x, 1.060, a)), cr, .070, .012, smusso=.026)
        return m, pannello(m(sp(x, .900, a - 2)), po, .008, .082, smusso=.002)
    m, zs = fetta(-.380, 33, False)
    for u, v, q in ((-.74, .20, .075), (-.66, -.20, .085), (-.40, .03, .070), (-.84, -.02, .050)):
        pannello(poligono(28, q), pittura("bordeaux", .05, lucido=.5), .014, zs - .001, x=-.380 + u, y=v, smusso=.005)
    for y0, y1, y2 in ((.020, -.120, .060), (-.02, -.24, -.06), (.05, -.02, .17), (-.08, -.36, -.18)):
        tubo([(-.620, y0 * 2, .090), (-.300, y0 - .02, .080), (-.060, (y1 + y2) / 2 - .03, .060), (.070, y2, .060)], .026, mo)
    targa(.780, .0, 1.26, .900, "marrone", "ocra", (("Maulo", LOBSTER, .120, 1.00, .300, "crema"), ("cucina salentina", LOBSTER, -.240, 1.02, .125, "giallo")), z=.030)


@insegna("cutrofiano_rosy_e_daria")
def f():
    """Estetica: la rosa col suo stelo, e il vento che le porta via due petali. Rosi, e d'aria."""
    strada((3.2, 1.6))
    figura_("rose", -1.060, .060, .030, .820, pittura("rosa", .05, lucido=.5), d=.050)
    ve = pittura("celeste", .04, lucido=.5)
    for y, x1, q in ((.560, .900, .110), (.400, 1.300, .090), (-.640, 1.000, .100)):
        tubo([(-.560, y, .030), (.1, y + .02, .030), (x1 - .1, y, .030), (x1 + q * .8, y + q * .5, .030), (x1 + q * .3, y + q * 1.6, .030), (x1 - q * .6, y + q, .030)], .020, ve)
    for x, y, g in ((.420, .640, 30), (1.240, .610, -20), (.300, -.540, 15)):
        pannello(gi(spostata(curva([(-.10, 0), (0, .060), (.11, .02), (.08, -.05), (0, -.055)]), x, y, g)), pittura("rosa", .03, lucido=.5), .020, .050, smusso=.007)
    targa(.480, -.110, 1.86, .760, "bordeaux", "rosa", (("Rosy e Daria", PLAYBALL, .100, 1.54, .280, "crema"), ("bellezza · benessere", YESEVA, -.210, 1.34, .110, "rosa")), z=.020)


@insegna("cutrofiano_draghetto")
def f():
    """Macelleria: il draghetto che cuoce la salsiccia a fiato, e risparmia sulla carbonella."""
    strada((3.2, 1.75))
    ve = pittura("verde", .07, lucido=.5)
    pa = pittura("giallo", .05, lucido=.4)
    pannello(gi(curva([(-1.100, .100), (-1.360, .560), (-1.220, .500), (-1.120, .620), (-1.000, .480), (-.880, .540), (-.900, .060)])), pittura("bosco", .06, lucido=.5), .030, .012, smusso=.012)
    tubo([(-1.000, -.500, .040), (-1.240, -.560, .040), (-1.400, -.400, .040), (-1.380, -.200, .036)], .052, ve)
    pannello(gi([(-1.460, -.180), (-1.300, -.180), (-1.380, .0)]), pittura("bosco", .05), .030, .020, smusso=.010)
    pannello(ovale(.280, .340, 44), ve, .100, .020, x=-.960, y=-.340, smusso=.044)
    z = pannello(ovale(.170, .240, 40), pa, .020, .116, x=-.900, y=-.360, smusso=.009)
    for k in range(4):
        scatola(.240 - .03 * abs(k - 1), .010, .002, pittura("ocra", 0), -.900, -.230 - .080 * k, z, 0)
    for x in (-1.090, -.820):
        pannello(ovale(.130, .070, 28), ve, .120, .020, x=x, y=-.690, smusso=.032)
    zt = pannello(gi(curva([(-1.160, .180), (-1.100, .420), (-.860, .480), (-.660, .340), (-.430, .290), (-.400, .120), (-.640, .020), (-.960, -.020)])), ve, .110, .040, smusso=.044)
    for x in (-1.080, -.960):
        pannello(gi([(x - .040, .420), (x + .040, .420), (x - .020, .580)]), pa, .050, .060, smusso=.018)
    occhi(-.780, .320, .055, .046, zt - .002, (.008, 0))
    sagomato([poligono(14, .016)], .004, pittura("bosco", 0), zt - .003, .001, -.480, .220)
    for c, s, zz in (("rosso", 1., .030), ("arancio", .76, .046), ("giallo", .5, .062)):
        pannello(gi([(-.380 + u * s, .170 + v * s) for u, v in curva([(0, 0), (.24, .17), (.46, .10), (.62, .23), (.70, .08), (.96, .02), (.68, -.06), (.50, -.17), (.24, -.12)])]), pittura(c, .03, lucido=.6), .022, zz, smusso=.008)
    sa = granuloso((.62, .22, .14), (.46, .12, .07), 20, .004, .35)
    for k in range(3):
        pannello(spostata(ovale(.150, .070, 30, .8), .760 + .280 * k, .170), sa, .090, .034 + .002 * k, smusso=.032)
    tubo([(.560, .170, .080), (1.440, .170, .080)], .010, metallo("acciaio", .1), morbido=False)
    targa(.500, -.430, 1.86, .760, "carminio", "crema", (("Draghetto", LILITA, .090, 1.44, .270, "crema"), ("bombette · salsiccia", LILITA, -.220, 1.34, .120, "giallo")))


@insegna("cutrofiano_o_non_essere")
def f():
    """Estetica: il teschio di Amleto con la maschera di bellezza e i cetrioli sugli occhi. Essere, e rilassarsi."""
    strada((3.2, 1.7))
    x = -.920
    os_ = pittura("panna", .05, lucido=.5)
    pannello(rett(.480, .300, .10), os_, .080, .014, x=x, y=-.520, smusso=.032)
    z = pannello(gi(curva([(x, .780), (x + .440, .600), (x + .520, .160), (x + .380, -.240), (x + .240, -.420), (x - .240, -.420), (x - .380, -.240), (x - .520, .160), (x - .440, .600)])), os_, .110, .020, smusso=.050)
    zm = pannello(gi(curva([(x, .560), (x + .380, .440), (x + .440, .140), (x + .300, -.180), (x, -.240), (x - .300, -.180), (x - .440, .140), (x - .380, .440)])), pittura("menta", .03, lucido=.5), .012, z - .003, smusso=.005)
    for s in (-1, 1):
        zc = pannello(poligono(40, .165), pittura("bosco", .03), .020, zm, x=x + s * .215, y=.180, smusso=.007)
        sagomato([poligono(40, .145)], .003, liscio((.78, .90, .62), .2, .8, .02), zc, .0008, x + s * .215, .180)
        for k in range(8):
            g = math.pi * k / 4
            sagomato([spostata(ovale(.022, .010, 12), x + s * .215 + .075 * math.cos(g), .180 + .075 * math.sin(g), math.degrees(g))], .002, pittura("crema", 0), zc + .003, .0004)
    sagomato([gi([(x - .050, -.140), (x + .050, -.140), (x, .0)])], .004, pittura("nero", 0), zm, .001)
    for k in range(5):
        scatola(.012, .170, .004, pittura("nero", 0), x - .160 + .080 * k, -.560, .094, 0)
    targa(.640, .100, 1.60, .820, "notte", "ocra", (("O Non Essere", BERK, .110, 1.44, .230, "crema"), ("bellezza · benessere", BERK, -.220, 1.30, .120, "ocra")))


@insegna("cutrofiano_kalorie")
def f():
    """Pizzeria: la bilancia del bagno con sopra una fetta. La lancetta ha già detto la sua."""
    strada((3.2, 1.6))
    x = -.860
    z = pannello(rett(1.160, 1.160, .20), pittura("celeste", .08, lucido=.8), .070, .012, x=x, y=-.060, smusso=.032)
    for k in range(5):
        scatola(.880, .016, .003, pittura("azzurro", 0), x, -.560 + .080 * k, z, 0)
    a = [(x + .380 * math.cos(math.radians(g)), .130 + .340 * math.sin(math.radians(g))) for g in range(0, 181, 10)]
    zq = pannello(gi(a + [(x - .380, .060), (x + .380, .060)]), pittura("bianco", .02, lucido=.7), .008, z, smusso=.002)
    for k in range(13):
        g = math.radians(12 + 13 * k)
        c = "carminio" if k < 4 else "nero"
        sagomato([gi(riga([(x + .285 * math.cos(g), .130 + .255 * math.sin(g)), (x + .350 * math.cos(g), .130 + .313 * math.sin(g))], .012))], .002, pittura(c, 0), zq, .0004)
    tubo([(x, .120, zq + .008), (x + .300, .200, zq + .008)], .011, pittura("carminio", 0), morbido=False)
    pannello(spostata(gi([(0, -.260), (.200, .160), (-.200, .160)]), x, -.340, 0), granuloso((.72, .13, .05), (.58, .09, .03), 14, .003, .4), .030, z + .004, smusso=.008)
    pannello(spostata(rett(.470, .090, .04), x, -.170), granuloso((.86, .58, .26), (.60, .32, .10), 7, .006, .8), .060, z + .004, smusso=.024)
    for u, v in ((-.07, -.27), (.08, -.30), (.0, -.42)):
        pannello(poligono(24, .046), liscio((.94, .91, .84), .3, .6, 0), .010, z + .033, x=x + u, y=v, smusso=.004)
    targa(.620, -.030, 1.60, .880, "bordeaux", "crema", (("Kalòrie", SANSITA, .120, 1.26, .290, "crema"), ("forno a legna", SANSITA, -.230, 1.04, .135, "giallo")))


@insegna("cutrofiano_tuera_ristorante_pizzeria")
def f():
    """Ristorante: la pignata di terracotta accanto al fuoco, che borbotta da stamattina."""
    strada((3.2, 1.75))
    x = -.940
    te = granuloso((.72, .34, .18), (.58, .24, .11), 8, .005, .6)
    for s in (-1, 1):
        tubo([(x + s * .300, .330, .050), (x + s * .520, .300, .050), (x + s * .500, .060, .050), (x + s * .400, .0, .050)], .044, te)
    a = gi(curva([(x - .250, .440), (x - .300, .330), (x - .440, .060), (x - .400, -.260), (x - .240, -.460), (x, -.480), (x + .240, -.460), (x + .400, -.260), (x + .440, .060), (x + .300, .330), (x + .250, .440), (x, .440)]))
    z = pannello(a, te, .130, .014, smusso=.056)
    b = largo_(a, -.050)
    ritaglia([gi([(x - .6, .6), (x + .6, .6)] + [(x + .6 - .1 * k, .080 + .040 * math.sin(k * 1.7)) for k in range(13)])], b, pittura("ocra", .06, lucido=.9), z - .0005, .002, 0)
    pannello(rett(.660, .080, .035), te, .150, .012, x=x, y=.450, smusso=.030)
    pannello(gi(curva([(x - .310, .490), (x - .180, .580), (x + .180, .580), (x + .310, .490)])), te, .110, .016, smusso=.030)
    pannello(poligono(24, .055), te, .090, .022, x=x, y=.620, smusso=.026)
    for u in (-.16, .02, .20):
        tubo([(x + u, .700, .030), (x + u + .03, .740, .030), (x + u - .01, .780, .030), (x + u + .03, .830, .030)], .012, pittura("bianco", 0))
    for k, (u, h, c) in enumerate(((-.40, .24, "rosso"), (-.20, .32, "arancio"), (.02, .26, "rosso"), (.22, .33, "arancio"), (.40, .23, "rosso"))):
        pannello(goccia(0, 0, h, .150, 90), pittura(c, .03, lucido=.6), .030, .150 + .004 * k, x=x + u, y=-.620, smusso=.011)
    targa(.620, -.040, 1.64, .960, "nero", "ocra", (("Tuera", YESEVA, .210, 1.14, .300, "crema"), ("ristorante pizzeria", YESEVA, -.080, 1.36, .135, "giallo"), ("cucina salentina", YESEVA, -.310, 1.10, .115, "crema")), legno=True)


@insegna("cutrofiano_john_e_i_nemici")
def f():
    """Animali: John, che sta in mezzo, e i nemici, che gli stanno attorno e fanno finta di niente."""
    strada((3.2, 1.6))
    figura_("sitting-dog", 0, .330, .030, .720, pittura("marrone", .05, lucido=.4), d=.050)
    for s in (-1, 1):
        figura_("cat", s * .920, .300, .030, .640, pittura("nero", .05, lucido=.4), d=.050)
    targa(0, -.400, 2.86, .700, "bosco", "crema", (("John e i Nemici", SHRIK, .090, 2.20, .270, "crema"), ("crocchette · toelettatura", SHRIK, -.210, 1.70, .125, "giallo")), z=.040)


costruisci_tutte()
