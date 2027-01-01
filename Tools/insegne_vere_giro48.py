"""Le insegne di Maglie, seconda parte (quarantottesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("maglie_i_feudi_di_magrie")
def f():
    """Ristorante: lo stemma del feudo: nei quattro quarti ci sono olio, vino, pane e pomodoro."""
    strada((3.2, 1.9))
    x = -.920
    sc = gi(curva([(x - .480, .560), (x, .600), (x + .480, .560), (x + .480, .020), (x + .320, -.480), (x, -.800), (x - .320, -.480), (x - .480, .020)], True, 7))
    pannello(largo_(sc, .050), metallo("ottone", .15, .1, .1), .070, .014, smusso=.026)
    z = pannello(sc, pittura("bordeaux", .04), .020, .080, smusso=.006)
    ritaglia([gi([(x, .0), (x + .6, .0), (x + .6, .7), (x, .7)]), gi([(x - .6, -.9), (x, -.9), (x, .0), (x - .6, .0)])], largo_(sc, -.012), pittura("crema", .03), z, .006, .002)
    z += .006
    vt = liscio((.10, .26, .12), .06, .9, 0)
    pannello(gi(curva([(x - .270, .500), (x - .210, .500), (x - .205, .380), (x - .130, .300), (x - .130, .080), (x - .350, .080), (x - .350, .300), (x - .275, .380)])), vt, .040, z, smusso=.016)
    pannello(goccia(0, 0, .300, .190, 90), pittura("ocra", 0, lucido=1.), .040, z, x=x + .220, y=.270, smusso=.018)
    pannello(spostata(ovale(.170, .110, 30), x - .210, -.220, 20), granuloso((.86, .58, .28), (.68, .40, .16), 8, .006, .7), .044, z, smusso=.018)
    for k in range(3):
        a = spostata([(-.080 + .070 * k, -.060), (-.050 + .070 * k, .070)], x - .210, -.220, 20)
        tubo([(*a[0], z + .042), (*a[1], z + .042)], .009, pittura("crema", 0), morbido=False)
    pannello(poligono(36, .125), pittura("carminio", 0, lucido=1.), .050, z, x=x + .190, y=-.220, smusso=.022)
    pannello(stella(x + .190, -.140, 5, .070, .026), pittura("verde", 0), .012, z + .044, smusso=.004)
    pannello(gi([(x - .340, .640), (x + .340, .640), (x + .420, .900), (x + .210, .760), (x, .920), (x - .210, .760), (x - .420, .900)]), metallo("oro", .1, .1, .08), .070, .030, smusso=.018)
    targa(.680, -.060, 1.480, .900, "bosco", "ocra", (("I Feudi", CINZEL, .240, None, .210, "giallo"), ("di Maglie", CINZEL, -.030, None, .190, "crema"), ("cucina salentina", CINZEL, -.305, 1.160, .110, "giallo")), legno=True)


@insegna("maglie_marden")
def f():
    """Abbigliamento: il tricheco in frac, che alle sfilate arriva sempre bagnato."""
    strada((3.2, 1.9))
    x = -.920
    co = pittura("tortora", .03, lucido=.5)
    pannello(gi(curva([(x - .340, -.060), (x + .340, -.060), (x + .480, -.500), (x + .460, -.860), (x - .460, -.860), (x - .480, -.500)])), pittura("nero", .03, lucido=.4), .110, .014, smusso=.046)
    pannello(gi([(x - .170, -.060), (x + .170, -.060), (x, -.700)]), pittura("bianco", 0), .020, .110, smusso=.007)
    z = pannello(gi(curva([(x - .380, .300), (x - .260, .660), (x, .780), (x + .260, .660), (x + .380, .300), (x + .300, .000), (x - .300, .000)])), co, .130, .030, smusso=.056)
    for s in (-1, 1):
        pannello(gi([(x + s * .070, .140), (x + s * .170, .140), (x + s * .130, -.280)]), pittura("crema", 0, lucido=1.), .060, z - .010, smusso=.022)
        zz = pannello(ovale(.170, .130, 34), pittura("sabbia", .0, lucido=.4), .070, z - .004, x=x + s * .130, y=.200, smusso=.032)
        for a, b in ((-.040, .030), (.040, .030), (0, -.040)):
            sagomato([poligono(12, .012)], .003, pittura("cacao", 0), zz, .0005, x + s * .130 + a, .200 + b)
        sagomato([poligono(24, .050)], .005, pittura("bianco", 0), z, .001, x + s * .130, .470)
        sagomato([poligono(18, .028)], .004, pittura("nero", 0), z + .005, .001, x + s * .130, .468)
        pannello(gi(raccorda([(x + s * .020, -.360), (x + s * .200, -.280), (x + s * .200, -.500), (x + s * .020, -.420)], .02)), pittura("carminio", 0, lucido=.6), .040, .130 + (.001 if s > 0 else 0), smusso=.016)
    pannello(ovale(.070, .048, 24), pittura("cacao", 0, lucido=.9), .050, z + .050, x=x, y=.310, smusso=.020)
    targa(.700, -.040, 1.440, .880, "petrolio", "crema", (("Marden", SHRIK, .110, 1.180, .270, "crema"), ("moda donna · uomo", OSWALD, -.230, 1.140, .135, "giallo")))


@insegna("maglie_accodo")
def f():
    """Caffetteria: le tazzine in coda come le paperelle: dalla più grande alla più piccina."""
    strada((3.2, 1.75))
    for k, (x, q, c) in enumerate(((-1.060, 1.0, "carminio"), (-.300, .80, "giallo"), (.310, .64, "verde"), (.800, .52, "azzurro"), (1.200, .42, "fucsia"))):
        y = .060
        ce = pittura(c, .02, lucido=1.)
        sagomato([spostata(ovale(.130 * q, .140 * q, 30), x - .330 * q, y + .330 * q), spostata(ovale(.075 * q, .084 * q, 30), x - .322 * q, y + .330 * q)[::-1]], .040, ce, .030, .012)
        z = pannello(gi(curva([(x - .310 * q, y + .580 * q), (x + .310 * q, y + .580 * q), (x + .270 * q, y + .210 * q), (x + .150 * q, y + .080 * q), (x - .150 * q, y + .080 * q), (x - .270 * q, y + .210 * q)])), ce, .110, .030, smusso=.050 * q)
        pannello(ovale(.240 * q, .034 * q, 30), pittura("cacao", 0, lucido=.8), .030, .132, x=x, y=y + .575 * q, smusso=.008)
        occhi(x + .060 * q, y + .380 * q, .080 * q, .050 * q, z, (.012 * q, 0))
        segno([(x - .010 * q, y + .230 * q), (x + .060 * q, y + .200 * q), (x + .130 * q, y + .230 * q)], .022 * q, pittura("bianco", 0), z)
        for s in (-1, 1):
            pannello(ovale(.080 * q, .034 * q, 20), pittura("arancio", 0, lucido=.6), .050, .060, x=x + s * .100 * q + .030 * q, y=y + .050 * q, smusso=.014 * q)
    targa(0, -.440, 2.820, .760, "blu", "crema", (("Accodo", PAYTONE, .100, 1.560, .290, "crema"), ("caffè · cornetti · pasticciotti", PAYTONE, -.225, 2.000, .130, "giallo")))


@insegna("maglie_la_cascima")
def f():
    """Ristorante: la cascina sul formaggio: il tetto è una fetta, la finestra un buco del cacio."""
    strada((3.2, 1.9))
    x = -.900
    ca = pittura("giallo", .03, lucido=.6)
    z = pannello(gi(raccorda([(x - .480, .060), (x + .480, .060), (x + .480, -.760), (x - .480, -.760)], .02)), pittura("crema", .06, lucido=.1), .100, .020, smusso=.022)
    zt = pannello(gi(raccorda([(x - .640, .060), (x + .640, .060), (x, .700)], .04)), ca, .150, .020, smusso=.022)
    for u, v, q in ((-.260, .180, .056), (.240, .190, .070), (.020, .500, .050), (-.060, .140, .034), (.420, .120, .034)):
        sagomato([poligono(26, q)], .003, pittura("ocra", 0), zt, .001, x + u, v)
    LUCI.append(pannello(poligono(36, .100), acceso((1., .76, .32), .9), .006, zt, x=x, y=.320, smusso=.002))
    scatola(.200, .014, .004, pittura("cacao", 0), x, .320, zt + .006, 0)
    scatola(.014, .200, .004, pittura("cacao", 0), x, .320, zt + .0065, 0)
    po = gi([(x - .150, -.760), (x + .150, -.760)] + [(x + .150 * math.cos(math.radians(g)), -.360 + .150 * math.sin(math.radians(g))) for g in range(0, 181, 10)])
    pannello(po, pittura("bosco", .04, lucido=.4), .014, z, smusso=.005)
    scatola(.010, .520, .003, pittura("nero", 0), x, -.490, z + .014, 0)
    for s in (-1, 1):
        pannello(rett(.170, .200, .01), pittura("azzurro", 0, lucido=.9), .008, z, x=x + s * .310, y=-.260, smusso=.003)
        for e in (-1, 1):
            pannello(rett(.060, .210, .006), pittura("bosco", .04), .016, z, x=x + s * .310 + e * .120, y=-.260, smusso=.005)
    for s in (-1, 1):
        for k in range(4):
            pannello(poligono(20, .070), pittura("verde" if k % 2 else "bosco", .03), .070, .110 + .001 * k, x=x + s * (.270 + .075 * k), y=-.780 + .030 * (k % 2), smusso=.030)
    targa(.700, -.040, 1.440, .900, "mattone", "giallo", (("La Cascina", LOBSTER, .110, 1.260, .250, "crema"), ("cucina salentina", LOBSTER, -.225, 1.100, .130, "giallo")), legno=True)


@insegna("maglie_puzzobio_sport")
def f():
    """Sport: la scarpa da corsa che puzza di allenamento: le nuvolette verdi fanno il tifo."""
    strada((3.2, 1.9))
    x = -.820
    co = pittura("arancio", .03, lucido=.5)
    for k, (u, v, q) in enumerate(((-.420, .560, .130), (-.060, .700, .160), (.300, .560, .120))):
        for a, b, c in ((-.7, -.1, .7), (.7, -.1, .7), (0, .3, .9)):
            zz = pannello(poligono(28, q * c), pittura("salvia", 0, lucido=.3), .060, .020 + .001 * k + .0004 * (b * 10), x=x + u + a * q, y=v + b * q, smusso=.026)
        occhi(x + u, v + .030, .060, .034, zz + .002, (0, 0))
        segno([(x + u - .040, v - .040), (x + u, v - .070), (x + u + .040, v - .040)], .014, pittura("bosco", 0), zz + .002)
    z = pannello(gi(curva([(x - .560, .320), (x - .400, .300), (x - .220, .340), (x - .060, .120), (x + .280, -.060), (x + .560, -.160), (x + .600, -.400), (x - .580, -.400), (x - .600, .000)])), co, .140, .040, smusso=.056)
    pannello(gi(raccorda([(x - .640, -.380), (x + .660, -.380), (x + .620, -.560), (x - .600, -.560)], .05)), pittura("bianco", .0, lucido=.5), .160, .040, smusso=.040)
    for k in range(9):
        scatola(.024, .100, .003, pittura("nero", 0), x - .480 + .120 * k, -.500, .2005, 0)
    for k in range(4):
        tubo([(x - .240 + .090 * k, .200 - .070 * k, z - .002), (x - .090 + .090 * k, .240 - .090 * k, z - .018)], .016, pittura("bianco", 0), morbido=False)
    for k in range(3):
        pannello(gi(riga([(x - .400 + .120 * k, -.320), (x - .280 + .120 * k, -.060)], .050)), pittura("bianco", 0), .008, z - .004, smusso=.002)
    targa(.820, -.060, 1.220, .900, "verde", "crema", (("Puzzobio", BANGERS, .230, 1.040, .220, "crema"), ("Sport", BANGERS, -.050, None, .190, "giallo"), ("articoli sportivi", OSWALD, -.310, .960, .125, "crema")), z=.030)


@insegna("maglie_sciuscie")
def f():
    """Abbigliamento: la cassetta del lustrascarpe, con la spazzola che soffia un vestito nuovo."""
    strada((3.2, 1.9))
    x = -.880
    le = vero("wood_table_worn", .8, tinge=(.66, .44, .28), luce=1.3)
    z = pannello(rett(1.140, .560, .02), le, .140, .020, x=x, y=-.540, smusso=.028)
    for k in range(5):
        pannello(spostata(rett(.056, .340, .01), x, -.540, 0), le, .006, z - .002, x=-.400 + .2 * k, smusso=.002)
    for s in (-1, 1):
        pannello(gi([(x + s * .440, -.280), (x + s * .540, -.280), (x + s * .340, .060), (x + s * .240, .060)]), le, .100, .030, smusso=.024)
    pannello(rett(.740, .090, .03), le, .150, .026, x=x, y=.080, smusso=.034)
    cu = pittura("nero", .0, lucido=1.)
    zs = pannello(gi(curva([(x - .300, .620), (x - .060, .640), (x + .010, .420), (x + .260, .330), (x + .380, .220), (x + .360, .150), (x - .310, .150), (x - .330, .360)])), cu, .130, .050, smusso=.050)
    pannello(gi(curva([(x - .020, .340), (x + .180, .300), (x + .100, .260), (x - .060, .290)])), pittura("bianco", 0), .004, zs - .002, smusso=.001)
    for k in range(3):
        tubo([(x - .100 + .040 * k, .540 - .070 * k, zs - .004), (x + .000 + .040 * k, .545 - .070 * k, zs - .016)], .011, pittura("grigio", 0), morbido=False)
    m = lambda p: gi(spostata(p, x + .380, .560, -36))
    pannello(m(spostata(rett(.420, .090, .03), 0, .060)), pittura("carminio", .02, lucido=.8), .100, .060, smusso=.034)
    for k in range(9):
        pannello(m(spostata(rett(.038, .110, .008), -.170 + .0425 * k, -.030)), pittura("sabbia", .0, lucido=.1), .080, .066, smusso=.010)
    for u, v, q in ((-.420, .720, .100), (.100, .820, .070)):
        pannello(gi([(x + u + (q if k % 2 == 0 else q * .2) * math.cos(math.pi * k / 4), v + (q if k % 2 == 0 else q * .2) * math.sin(math.pi * k / 4)) for k in range(8)]), pittura("giallo", 0), .010, .012, smusso=.002)
    piatta("lustro 1 lira", CAVEAT, x, -.540, z + .004, .700, .130, pittura("crema", 0), peso=700)
    targa(.720, -.040, 1.400, .880, "petrolio", "ocra", (("Sciuscià", OLEO, .110, 1.180, .270, "crema"), ("moda donna · uomo", OSWALD, -.230, 1.120, .135, "giallo")), legno=True)


@insegna("maglie_eulobar")
def f():
    """Caffè: le stelle d'Europa in tondo sulla bandiera: in mezzo, invece del niente, il caffè."""
    strada((3.2, 1.7))
    z = pannello(rett(2.880, 1.560, .04), pittura("blu", .05, lucido=.3), .050, .012, smusso=.014)
    x = -.740
    for k in range(12):
        g = math.radians(30 * k + 90)
        pannello(stella(x + .570 * math.cos(g), .010 + .570 * math.sin(g), 5, .096, .038), pittura("giallo", 0, lucido=.6), .034, z, smusso=.010)
    ce = pittura("bianco", 0, lucido=1.)
    sagomato([spostata(ovale(.100, .096, 28), x + .290, .040), spostata(ovale(.056, .054, 28), x + .284, .040)[::-1]], .050, ce, z, .018)
    zc = pannello(gi(curva([(x - .290, .190), (x + .290, .190), (x + .250, -.090), (x + .120, -.190), (x - .120, -.190), (x - .250, -.090)])), ce, .090, z, smusso=.040)
    pannello(ovale(.240, .034, 30), pittura("cacao", 0, lucido=.9), .020, zc - .010, x=x, y=.180, smusso=.006)
    pannello(ovale(.360, .034, 36), ce, .060, z, x=x, y=-.230, smusso=.014)
    piatta("Eurobar", PAYTONE, .680, .100, z, 1.260, .260, pittura("giallo", 0))
    piatta("caffè · cornetti · pasticciotti", OSWALD, .680, -.240, z, 1.260, .130, pittura("crema", 0))


@insegna("maglie_l_allegra_scotdona")
def f():
    """Ristorante: la scottona che balla col cappellino da festa e la trombetta in bocca."""
    strada((3.2, 1.9))
    x = -.900
    ma = pittura("marrone", .03, lucido=.3)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(.240, .360), (.400, .520), (.460, .480), (.420, .320), (.300, .240)])]), pittura("sabbia", 0, lucido=.6), .060, .020, smusso=.024)
        pannello(gi([(x + s * u, v) for u, v in curva([(.290, .220), (.560, .280), (.620, .160), (.460, .060), (.300, .080)])]), ma, .060, .026, smusso=.024)
    z = pannello(gi(curva([(x - .330, .340), (x, .420), (x + .330, .340), (x + .320, -.020), (x + .220, -.300), (x - .220, -.300), (x - .320, -.020)])), ma, .120, .034, smusso=.050)
    pannello(gi(curva([(x - .080, .380), (x + .080, .380), (x + .060, .100), (x + .120, -.100), (x - .120, -.100), (x - .060, .100)])), pittura("crema", 0), .008, z - .004, smusso=.002)
    occhi(x, .160, .160, .062, z, (0, .010))
    zm = pannello(ovale(.280, .180, 44), pittura("cipria", .0, lucido=.6), .050, z - .010, x=x, y=-.240, smusso=.022)
    for s in (-1, 1):
        sagomato([ovale(.028, .040, 18)], .003, pittura("bordeaux", 0), zm, .0005, x + s * .110, -.180)
    pannello(gi([(x - .190, .360), (x + .190, .360), (x + .020, .860), (x - .020, .860)]), pittura("fucsia", 0, lucido=.5), .100, .070, smusso=.030)
    for u, v, c in ((-.080, .450, "giallo"), (.080, .470, "azzurro"), (.0, .590, "giallo"), (.010, .720, "azzurro")):
        pannello(poligono(18, .030), pittura(c, 0), .012, .164, x=x + u, y=v, smusso=.005)
    pannello(poligono(22, .060), pittura("giallo", 0), .080, .080, x=x, y=.860, smusso=.028)
    m = lambda p: gi(spostata(p, x + .060, -.320, -24))
    pannello(m([(0, .034), (.420, .060), (.420, -.060), (0, -.034)]), pittura("azzurro", 0, lucido=.7), .060, zm - .010, smusso=.024)
    pannello(m(spostata(ovale(.050, .130, 26), .440, 0)), pittura("giallo", 0, lucido=.7), .080, zm - .014, smusso=.024)
    for u, v, c in ((-.520, .640, "giallo"), (.440, .700, "verde"), (-.560, -.300, "fucsia"), (-.380, -.560, "azzurro"), (.000, -.640, "giallo"), (.300, -.720, "carminio")):
        pannello(spostata(rett(.100, .040, .01), x + u, v, 90 * u + 30), pittura(c, 0), .014, .012, smusso=.004)
    targa(.720, -.040, 1.400, .900, "carminio", "giallo", (("L'Allegra", LOBSTER, .250, 1.000, .210, "crema"), ("Scottona", LOBSTER, -.020, 1.120, .230, "giallo"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "crema")))


@insegna("maglie_monia_hair_desugn")
def f():
    """Parrucchiere: la chioma che diventa matita, riga e compasso: il taglio si progetta."""
    strada((3.2, 1.9))
    x = -.880
    for k, (c, d) in enumerate((("viola", 0), ("fucsia", .085), ("arancio", .170), ("giallo", .255))):
        p = curva([(x - .160, .560 - d * .4), (x + .260 - d * .3, .480 - d * .6), (x + .420 - d, .100), (x + .340 - d, -.300), (x + .480 - d, -.620)], False, 10)
        pannello(gi(riga(p, .092)), pittura(c, .02, lucido=.7), .070, .020 + .002 * k, smusso=.032)
        a, b = p[-2], p[-1]
        g = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        pannello(gi(spostata([(0, .046), (0, -.046), (.130, 0)], *b, g)), vero("oak_veneer_01", .3, tinge=(.90, .70, .46)), .060, .022 + .002 * k, smusso=.018)
        pannello(gi(spostata([(.084, .018), (.084, -.018), (.140, 0)], *b, g)), pittura(c, 0), .064, .023 + .002 * k, smusso=.010)
    z = pannello(gi(curva([(x - .060, .520), (x - .300, .480), (x - .400, .240), (x - .460, .060), (x - .400, .020), (x - .410, -.120), (x - .330, -.240), (x - .160, -.240), (x - .140, -.480), (x + .080, -.480), (x + .120, -.100), (x + .140, .300)], True, 6)), pittura("salmone", .02, lucido=.2), .090, .040, smusso=.034)
    pannello(gi(curva([(x - .320, .440), (x - .160, .640), (x + .120, .600), (x + .240, .300), (x + .060, .340), (x - .120, .420)])), pittura("viola", .02, lucido=.7), .070, .080, smusso=.030)
    segno([(x - .330, .190), (x - .270, .160), (x - .210, .190)], .022, pittura("nero", 0), z)
    segno([(x - .380, -.110), (x - .300, -.130)], .026, pittura("carminio", 0), z)
    targa(.700, -.040, 1.440, .900, "viola", "giallo", (("Monica", PARISIENNE, .230, 1.060, .250, "crema"), ("Hair Design", JOSEFINO, -.050, 1.100, .140, "giallo"), ("taglio · piega", JOSEFINO, -.310, .960, .125, "crema")))


@insegna("maglie_ragmo")
def f():
    """Macelleria: il ragno che tesse la tela di salsiccia: la mosca può stare tranquilla."""
    strada((3.2, 1.9))
    x, Y = -.860, .040
    sa = pittura("mattone", .04, lucido=.8)
    for k in range(8):
        g = math.radians(45 * k + 22.5)
        tubo([(x, Y, .020), (x + .800 * math.cos(g), Y + .800 * math.sin(g), .020)], .010, corda_(), morbido=False)
    for j, q in enumerate((.400, .620)):
        for k in range(8):
            g0, g1 = math.radians(45 * k + 22.5), math.radians(45 * k + 67.5)
            a, b = (q * math.cos(g0), q * math.sin(g0)), (q * math.cos(g1), q * math.sin(g1))
            m = ((a[0] + b[0]) * .46, (a[1] + b[1]) * .46)
            p = curva([(x + a[0] * .97 + m[0] * .03, Y + a[1] * .97 + m[1] * .03), (x + m[0], Y + m[1]), (x + b[0] * .97 + m[0] * .03, Y + b[1] * .97 + m[1] * .03)], False, 6)
            tubo([(u, v, .060 + .001 * (k % 2)) for u, v in p[1:-1]], .040 if j else .034, sa)
    ne = pittura("nero", .0, lucido=.8)
    for s in (-1, 1):
        for k in range(4):
            g = math.radians((50, 16, -18, -52)[k])
            tubo([(x + s * .100 * math.cos(g), Y + .100 * math.sin(g), .130), (x + s * .290 * math.cos(g), Y + .070 + .260 * math.sin(g), .170), (x + s * .360 * math.cos(g), Y - .060 + .340 * math.sin(g), .110)], .016, ne)
    z = pannello(ovale(.190, .180, 40), ne, .120, .110, x=x, y=Y, smusso=.054)
    occhi(x, Y + .040, .070, .046, z, (0, .004))
    segno([(x - .060, Y - .060), (x, Y - .085), (x + .060, Y - .060)], .018, pittura("bianco", 0), z)
    targa(.740, -.040, 1.340, .880, "bordeaux", "crema", (("Ragno", ALFA, .110, 1.100, .260, "crema"), ("carne · fornello", OSWALD, -.225, 1.000, .140, "giallo")), legno=True, z=.030)


@insegna("maglie_lealcopy")
def f():
    """Copisteria: il cavaliere leale allo specchio: l'originale e la copia si giurano fedeltà."""
    strada((3.2, 1.9))
    for k, (x, c, e) in enumerate(((-1.140, "acciaio", 1), (-.480, "acciaio", -1))):
        ac = metallo("acciaio", .15, .1, .08) if k == 0 else pittura("grigio", .0, lucido=.3)
        pc = pittura("carminio" if k == 0 else "grigio", 0, lucido=.3)
        pannello(gi(curva([(x - .020, .540), (x + e * .060, .840), (x + e * .260, .800), (x + e * .300, .560), (x + e * .160, .660), (x + e * .060, .520)])), pc, .060, .018, smusso=.024)
        z = pannello(gi(raccorda([(x - .230, .420), (x - .120, .600), (x + .120, .600), (x + .230, .420), (x + .220, -.040), (x + .100, -.180), (x - .100, -.180), (x - .220, -.040)], .05)), ac, .120, .030, smusso=.048)
        pannello(rett(.360, .100, .03), pittura("nero", 0), .006, z - .002, x=x, y=.280, smusso=.001)
        occhi(x, .280, .080, .036, z + .004, (.010 * e, 0))
        for u in (-.080, 0, .080):
            sagomato([rett(.024, .110, .010)], .003, pittura("nero", 0), z, .0005, x + u, .060)
        pannello(gi(raccorda([(x - .270, -.220), (x + .270, -.220), (x + .300, -.800), (x - .300, -.800)], .04)), ac, .100, .020, smusso=.040)
        zz = pannello(gi(curva([(x - .150, -.300), (x, -.270), (x + .150, -.300), (x + .140, -.540), (x, -.700), (x - .140, -.540)])), pittura("blu" if k == 0 else "tortora", 0, lucido=.4), .030, .116, smusso=.011)
        piatta("L" if k == 0 else "C", ALFA, x, -.460, zz, None, .170, pittura("giallo" if k == 0 else "crema", 0))
    for k in range(10):
        pannello(rett(.016, .110, .004), pittura("ardesia", 0), .010, .012, x=-.810, y=-.780 + .175 * k, smusso=.002)
    targa(.760, -.040, 1.320, .880, "blu", "giallo", (("LealCopy", BERK, .110, 1.120, .240, "crema"), ("stampe · fototessere", OSWALD, -.225, 1.100, .130, "giallo")))


@insegna("maglie_malrie")
def f():
    """Ristorante: la mezzaluna da cucina che è la luna vera, e sotto trita le stelle col prezzemolo."""
    strada((3.2, 1.9))
    x = -.820
    z = pannello(poligono(70, .700), pittura("notte", .03, lucido=.3), .020, .012, x=x, y=.020, smusso=.006)
    for u, v, q in ((-.420, .420, .060), (.460, .360, .050), (.000, .600, .050), (-.630, .040, .036), (.630, .0, .036)):
        pannello(stella(x + u, v, 5, q, q * .42), pittura("giallo", 0), .006, z, smusso=.001)
    a = [(x + .560 * math.cos(math.radians(g)), .240 + .560 * math.sin(math.radians(g))) for g in range(190, 351, 5)]
    b = [(x + .480 * math.cos(math.radians(g)), .330 + .370 * math.sin(math.radians(g))) for g in range(345, 194, -5)]
    zl = pannello(gi(a + b), metallo("acciaio", .05, .08, .06), .040, z + .020, smusso=.014)
    le = vero("lacquered_cherry_wood", .4, tinge=(.58, .28, .14), lucido=.6)
    for s in (-1, 1):
        pannello(rett(.110, .290, .05), le, .090, z + .010, x=x + s * .510, y=.300, smusso=.038)
    ta = vero("oak_veneer_01", .7, tinge=(.82, .58, .34), luce=1.1)
    pannello(rett(1.380, .170, .04), ta, .120, .014, x=x, y=-.700, smusso=.034)
    r = random.Random(5)
    for k in range(16):
        u, v = -.480 + .064 * k, -.560 + r.uniform(-.03, .07)
        if k % 4 == 1:
            pannello(stella(x + u, v, 5, .056, .024), pittura("giallo", 0), .030, .080 + .001 * k, smusso=.006)
        else:
            pannello(gi(spostata(curva([(-.050, 0), (0, .030), (.050, 0), (0, -.030)]), x + u, v, r.uniform(0, 180))), pittura("verde" if k % 2 else "bosco", 0), .024, .070 + .001 * k, smusso=.008)
    targa(.760, -.040, 1.300, .880, "notte", "crema", (("Malriè", PLAYBALL, .110, 1.080, .290, "crema"), ("cucina salentina", YESEVA, -.235, 1.060, .125, "giallo")), z=.030)


@insegna("maglie_pizzeria_da_jelly")
def f():
    """Ristorante: la pizza gelatina che traballa: un budino rosso con la mozzarella in testa."""
    strada((3.2, 1.2))
    x = -1.020
    pannello(ovale(.420, .060, 44), pittura("bianco", 0, lucido=1.), .110, .014, x=x, y=-.470, smusso=.024)
    z = pannello(gi(curva([(x - .380, -.440), (x + .380, -.440), (x + .310, -.060), (x + .250, .260), (x + .120, .380), (x - .120, .380), (x - .250, .260), (x - .310, -.060)])), liscio((.90, .14, .10), .04, 1., .25), .140, .030, smusso=.058)
    pannello(gi(curva([(x - .220, .340), (x, .480), (x + .220, .340), (x + .240, .160), (x + .130, .220), (x + .040, .060), (x - .060, .210), (x - .150, .100), (x - .240, .200)], True, 6)), pittura("crema", 0, lucido=1.), .040, z - .016, smusso=.018)
    pannello(gi(spostata(curva([(-.080, 0), (0, .046), (.090, 0), (0, -.046)]), x + .020, .380, 30)), pittura("verde", 0), .020, z + .018, smusso=.008)
    occhi(x, -.060, .110, .056, z, (0, 0))
    segno([(x - .100, -.210), (x - .050, -.240), (x, -.210), (x + .050, -.240), (x + .100, -.210)], .022, pittura("bordeaux", 0), z)
    for s in (-1, 1):
        for q in (.430,):
            tubo([(x + s * q, -.240, .020), (x + s * (q + .030), -.100, .020), (x + s * q, .040, .020)], .012, pittura("carminio", 0))
    targa(.460, .0, 1.980, .920, "carminio", "giallo", (("Pizzeria", LECKERLI, .260, None, .170, "crema"), ("da Jelly", LECKERLI, -.010, 1.260, .240, "giallo"), ("cucina salentina", OSWALD, -.310, 1.240, .130, "crema")))


@insegna("maglie_da_albelto")
def f():
    """Macelleria: Albelto coi baffi a manubrio fatti di due coltelli e il cappello da macellaio."""
    strada((3.2, 1.9))
    x = -.900
    pe = pittura("salmone", .02, lucido=.2)
    for s in (-1, 1):
        pannello(poligono(26, .100), pe, .070, .020, x=x + s * .400, y=.160, smusso=.030)
    z = pannello(gi(curva([(x - .380, .400), (x + .380, .400), (x + .400, .100), (x + .320, -.240), (x, -.380), (x - .320, -.240), (x - .400, .100)])), pe, .120, .030, smusso=.052)
    bi = pittura("bianco", .02, lucido=.2)
    pannello(gi(curva([(x - .380, .440), (x - .460, .640), (x - .240, .800), (x, .840), (x + .240, .800), (x + .460, .640), (x + .380, .440)])), bi, .110, .034, smusso=.046)
    pannello(rett(.800, .150, .03), pittura("carminio", 0, lucido=.3), .136, .030, x=x, y=.420, smusso=.030)
    occhi(x, .210, .140, .056, z, (0, 0))
    pannello(ovale(.074, .062, 24), pittura("rosa", 0, lucido=.4), .060, z - .004, x=x, y=.080, smusso=.026)
    ac = metallo("acciaio", .06, .08, .06)
    for s in (-1, 1):
        q = lambda pts: gi([(x + s * (u - x), v) for u, v in spostata(pts, x + .020, -.060, 10)])
        pannello(q([(.0, .050), (.110, .060), (.110, -.050), (.0, -.050)]), pittura("nero", 0, lucido=.6), .050, z + (.002 if s > 0 else 0), smusso=.018)
        pannello(q(curva([(.110, .050), (.380, .080), (.560, .180), (.470, .000), (.300, -.070), (.110, -.060)])), ac, .030, z + .006, smusso=.011)
    segno([(x - .070, -.210), (x, -.230), (x + .070, -.210)], .024, pittura("carminio", 0), z)
    pannello(gi(raccorda([(x - .300, -.420), (x + .300, -.420), (x + .420, -.860), (x - .420, -.860)], .04)), bi, .090, .014, smusso=.036)
    for k in range(5):
        pannello(gi([(x - .230 + .100 * k, -.440), (x - .186 + .100 * k, -.440), (x - .270 + .130 * k + .04, -.845), (x - .330 + .130 * k + .04, -.845)]), pittura("carminio", 0), .004, .102, smusso=.001)
    targa(.700, -.040, 1.440, .880, "bordeaux", "crema", (("Da Albelto", SANCREEK, .110, 1.260, .230, "crema"), ("carne · fornello", SANCREEK, -.220, 1.100, .135, "giallo")), legno=True)


@insegna("maglie_bis")
def f():
    """Tabacchi: due bi, due is: la carta vincente pescata due volte, con l'asso che fa l'occhiolino."""
    strada((3.2, 1.85))
    for k, (x, g, c, sm) in enumerate(((-1.100, 12, "carminio", "cuori"), (-.640, -10, "nero", "fiori"))):
        m = lambda p: gi(spostata(p, x, .0, g))
        z = pannello(m(rett(.720, 1.140, .08)), pittura("bianco", .02, lucido=.6), .030, .020 + .034 * k, smusso=.010)
        q = lambda u, v: spostata([(u, v)], x, .0, g)[0]
        for e in (1, -1):
            o = q(-.260 * e, .440 * e)
            piatta("A", ALFA, o[0], o[1], z, None, .130, pittura(c, 0), gradi=g + (180 if e < 0 else 0))
        if sm == "cuori":
            cu = [(.018 * 16 * math.sin(t) ** 3, .018 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [2 * math.pi * i / 50 for i in range(50)]]
            zz = pannello(m(cu), pittura(c, 0, lucido=.8), .030, z, smusso=.012)
        else:
            for a, b in ((0, .140), (-.140, -.060), (.140, -.060)):
                zz = pannello(m(spostata(poligono(30, .140), a, b)), pittura(c, 0, lucido=.8), .030 + .002 * (a > 0) + .004 * (a == 0), z, smusso=.012)
            pannello(m([(-.030, .0), (.030, .0), (.100, -.290), (-.100, -.290)]), pittura(c, 0, lucido=.8), .029, z, smusso=.011)
        for s in (-1, 1):
            o = q(s * .090, .060)
            if k and s > 0:
                a, b, d = q(.040, .050), q(.090, .080), q(.140, .050)
                segno([a, b, d], .020, pittura("bianco", 0), zz + .001)
            else:
                sagomato([poligono(24, .048)], .005, pittura("bianco", 0), zz, .001, *o)
                sagomato([poligono(18, .026)], .004, pittura("nero", 0), zz + .005, .001, *o)
        segno([q(-.070, -.050), q(0, -.080), q(.070, -.050)], .020, pittura("bianco", 0), zz)
    targa(.820, -.020, 1.220, .880, "verde", "crema", (("BIS", CHANGO, .110, 1.000, .290, "crema"), ("sali e tabacchi", OSWALD, -.235, .980, .140, "giallo")), z=.030)


@insegna("maglie_momsal")
def f():
    """Profumeria: mamma Sal, il flacone panciuto col pennacchio, che tiene per mano i campioncini."""
    strada((3.2, 1.85))
    def boc(x, y, q, c, j):
        pannello(rett(.150 * q, .120 * q, .02), metallo("oro", .1, .1, .08), .070, .024 + .002 * j, x=x, y=y + .780 * q, smusso=.024 * q)
        pannello(poligono(34, .110 * q), pittura(c, 0, lucido=1.), .090, .024 + .002 * j, x=x, y=y + .910 * q, smusso=.040 * q)
        z = pannello(gi(curva([(x - .120 * q, y + .740 * q), (x + .120 * q, y + .740 * q), (x + .330 * q, y + .420 * q), (x + .300 * q, y + .100 * q), (x + .160 * q, y), (x - .160 * q, y), (x - .300 * q, y + .100 * q), (x - .330 * q, y + .420 * q)])), liscio(tuple(.55 + .45 * v for v in col(c)[:3]), .03, 1., .05), .130, .024 + .002 * j, smusso=.054 * q)
        occhi(x, y + .420 * q, .090 * q, .050 * q, z, (0, 0))
        segno([(x - .070 * q, y + .280 * q), (x, y + .240 * q), (x + .070 * q, y + .280 * q)], .022 * q, pittura(c, 0), z)
    boc(-1.060, -.800, 1.45, "fucsia", 2)
    boc(-.380, -.800, .72, "azzurro", 1)
    boc(.020, -.800, .54, "viola", 0)
    tubo([(-.640, -.460, .080), (-.580, -.560, .100), (-.560, -.540, .080)], .026, pittura("fucsia", 0))
    for k, (u, v) in enumerate(((-.460, .400), (-.340, .540), (-.480, .660))):
        pannello(goccia(0, 0, .100, .060, 200 - 20 * k), pittura("rosa", 0, lucido=1.), .024, .014, x=u, y=v, smusso=.010)
    targa(.640, .280, 1.560, .880, "fucsia", "crema", (("Momsal", DAFOE, .110, 1.240, .290, "crema"), ("cosmesi · profumi", JOSEFINO, -.235, 1.160, .130, "crema")))


@insegna("maglie_il_cantone_dei_golosi")
def f():
    """Caffè: il cantone di Svizzera fatto di torta: la fetta a montagna con la neve di panna."""
    strada((3.2, 1.9))
    x = -.900
    pannello(ovale(.620, .070, 50), pittura("bianco", 0, lucido=1.), .130, .014, x=x, y=-.760, smusso=.030)
    strati = [("cacao", -.700, -.500), ("crema", -.500, -.420), ("marrone", -.420, -.220), ("carminio", -.220, -.150), ("cacao", -.150, .060), ("crema", .060, .130), ("marrone", .130, .330)]
    me = lambda y: .540 * (.900 - y) / 1.600
    for k, (c, a, b) in enumerate(strati):
        pannello(gi([(x - me(a), a), (x + me(a), a), (x + me(b), b), (x - me(b), b)]), pittura(c, .02, lucido=.3), .120 + .006 * (c in ("crema", "carminio")), .024, smusso=.014)
    z = pannello(gi(curva([(x, .860), (x + .140, .560), (x + .260, .290), (x + .200, .200), (x + .130, .270), (x + .060, .180), (x - .030, .270), (x - .110, .190), (x - .180, .260), (x - .250, .220), (x - .140, .560)], True, 6)), pittura("bianco", 0, lucido=.5), .140, .028, smusso=.020)
    pannello(poligono(26, .080), pittura("carminio", 0, lucido=1.), .080, .100, x=x, y=.800, smusso=.034)
    occhi(x, .480, .060, .036, z, (0, 0))
    segno([(x - .050, .390), (x, .365), (x + .050, .390)], .016, pittura("cacao", 0), z)
    for s in (-1, 1):
        for k in range(2):
            X, h = x + s * (.470 + .130 * k), .300 - .070 * k
            pannello(gi([(X - .080, -.700), (X + .080, -.700), (X, -.700 + h)]), pittura("verde", .02, lucido=.3), .060, .100 + .002 * k, smusso=.022)
    targa(.720, -.040, 1.400, .920, "carminio", "crema", (("Il Cantone", SANSITA, .260, 1.080, .190, "crema"), ("dei Golosi", SANSITA, .010, 1.120, .200, "giallo"), ("caffè · cornetti · pasticciotti", OSWALD, -.300, 1.200, .120, "crema")))


@insegna("maglie_berami")
def f():
    """Ristorante: il cetriolino rubacuori col fiore all'occhiello: bell'amico della tavola."""
    strada((3.2, 1.9))
    x = -.920
    ve = pittura("verde", .03, lucido=.8)
    for s in (-1, 1):
        tubo([(x + s * .240, -.200, .070), (x + s * .460, -.300, .070), (x + s * (.380 if s < 0 else .520), (-.520 if s < 0 else -.060), .070)], .034, ve)
        pannello(rett(.120, .200, .04), pittura("nero", 0), .060, .024, x=x + s * .120, y=-.800, smusso=.026)
    z = pannello(gi(curva([(x - .200, .760), (x, .840), (x + .200, .760), (x + .290, .300), (x + .290, -.300), (x + .200, -.680), (x, -.740), (x - .200, -.680), (x - .290, -.300), (x - .290, .300)])), ve, .140, .030, smusso=.058)
    for u, v in ((-.190, .640), (.200, .560), (-.220, .220), (.220, .140), (.060, .700)):
        pannello(poligono(14, .020), pittura("salvia", 0), .012, z - .012, x=x + u, y=v, smusso=.005)
    sagomato([poligono(24, .060)], .005, pittura("bianco", 0), z, .001, x - .100, .420)
    sagomato([poligono(20, .034)], .004, pittura("nero", 0), z + .005, .001, x - .092, .420)
    segno([(x + .040, .410), (x + .100, .440), (x + .160, .410)], .024, pittura("nero", 0), z)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(0, .240), (.090, .270), (.200, .230), (.180, .190), (.060, .190)])]), pittura("nero", 0), .014, z + (.001 if s > 0 else 0), smusso=.005)
        pannello(gi([(x, -.200), (x + s * .140, -.120), (x + s * .140, -.280)]), pittura("carminio", 0, lucido=.6), .030, z - .004 + (.001 if s > 0 else 0), smusso=.011)
    segno([(x - .060, .110), (x + .020, .090), (x + .100, .140)], .024, pittura("carminio", 0), z)
    for k in range(5):
        pannello(poligono(18, .040), pittura("bianco", 0), .018, z - .014, x=x + .170 + .046 * math.cos(math.radians(72 * k)), y=-.380 + .046 * math.sin(math.radians(72 * k)), smusso=.007)
    pannello(poligono(16, .028), pittura("giallo", 0), .026, z - .010, x=x + .170, y=-.380, smusso=.010)
    targa(.700, -.040, 1.440, .880, "bosco", "crema", (("Bel Ami", PARISIENNE, .110, 1.140, .280, "crema"), ("cucina salentina", YESEVA, -.235, 1.120, .125, "giallo")))


@insegna("maglie_officima_della_birra")
def f():
    """Pub: la chiave inglese che avvita il boccale: revisione completa, schiuma compresa."""
    strada((3.2, 1.9))
    x = -.860
    sagomato([spostata(rett(.320, .520, .12), x + .340, -.340), spostata(rett(.190, .380, .07), x + .330, -.340)[::-1]], .070, liscio((.84, .92, .94), .04, 1., 0), .040, .026)
    z = pannello(rett(.640, .880, .05), liscio((.98, .66, .12), .05, 1., .1), .130, .030, x=x, y=-.380, smusso=.046)
    for s in (-1, 0, 1):
        pannello(rett(.054, .520, .025), pittura("giallo", 0, lucido=1.), .008, z - .002, x=x + s * .190, y=-.460, smusso=.003)
    for k, (u, v, q) in enumerate(((-.290, .060, .120), (-.100, .100, .140), (.110, .090, .130), (.290, .060, .120))):
        pannello(poligono(28, q), pittura("bianco", 0, lucido=.3), .130, .036 + .002 * k, x=x + u, y=v, smusso=.050)
    ac = metallo("acciaio", .1, .1, .08)
    pannello(poligono(6, .190), metallo("ottone", .15, .1, .08), .120, .050, x=x, y=.340, smusso=.026)
    m = lambda p: gi(spostata(p, x, .340, 24))
    a = [(.240, .050)] + [(.290 * math.cos(math.radians(g)), .290 * math.sin(math.radians(g))) for g in range(30, 151, 10)] + [(-.200, .200), (-.130, .150)] + [(.195 * math.cos(math.radians(g)), .195 * math.sin(math.radians(g))) for g in range(130, -131, -10)] + [(-.130, -.150), (-.200, -.200)] + [(.290 * math.cos(math.radians(g)), .290 * math.sin(math.radians(g))) for g in range(210, 331, 10)]
    pannello(m(a[1:]), ac, .080, .060, smusso=.010)
    pannello(m(raccorda([(.240, .080), (.960, .062), (.960, -.062), (.240, -.080)], .03)), ac, .078, .061, smusso=.026)
    targa(.760, -.220, 1.300, .920, "ardesia", "ocra", (("Officina", ALFA, .240, 1.020, .200, "giallo"), ("della Birra", ALFA, -.020, 1.080, .160, "crema"), ("birre · panini", OSWALD, -.310, .860, .130, "giallo")), z=.030)


@insegna("maglie_max_rispalmio")
def f():
    """Market: il salvadanaio gigante col bilanciere: il massimo del risparmio si allena."""
    strada((3.2, 1.9))
    x = -.860
    ro = pittura("rosa", .02, lucido=.9)
    for u in (-.300, .240):
        pannello(rett(.170, .260, .05), ro, .090, .024, x=x + u, y=-.660, smusso=.038)
    tubo([(x - .560, -.160, .060), (x - .680, -.080, .060), (x - .640, .000, .060), (x - .600, -.060, .060)], .020, ro)
    z = pannello(ovale(.560, .420, 60), ro, .150, .030, x=x, y=-.260, smusso=.060)
    for u in (.060, .400):
        pannello(gi(raccorda([(x + u - .090, .020), (x + u + .090, .000), (x + u + .010, .220)], .02)), ro, .090, .060, smusso=.032)
    zn = pannello(ovale(.150, .120, 32), pittura("salmone", 0, lucido=.9), .060, z - .010, x=x + .280, y=-.300, smusso=.026)
    for s in (-1, 1):
        sagomato([ovale(.022, .036, 16)], .003, pittura("bordeaux", 0), zn, .0005, x + .280 + s * .054, -.300)
    occhi(x + .270, -.110, .110, .050, z - .006, (0, .008))
    for s in (-1, 1):
        tubo([(x + s * .330 - .04, -.120, .150), (x + s * .500, .080, .150), (x + s * .400, .440, .150)], .050, ro)
    tubo([(x - .560, .480, .130), (x + .560, .480, .130)], .024, metallo("acciaio", .1, .1, .08), morbido=False)
    for s in (-1, 1):
        zz = pannello(poligono(50, .240), metallo("ottone", .1, .1, .08), .070, .100, x=x + s * .440, y=.500, smusso=.020)
        sagomato([spostata(poligono(40, .190), x + s * .440, .500), spostata(poligono(40, .172), x + s * .440, .500)[::-1]], .005, pittura("ocra", 0), zz, .002)
        piatta("€", ALFA, x + s * .440, .500, zz, None, .200, pittura("bordeaux", 0))
    targa(.800, -.040, 1.240, .920, "verde", "giallo", (("Massimo", PAYTONE, .250, 1.000, .180, "crema"), ("Risparmio", PAYTONE, .000, 1.060, .170, "giallo"), ("alimentari · casa", OSWALD, -.300, .980, .125, "crema")), z=.030)


@insegna("maglie_occhiari_ff")
def f():
    """Ottica: le due effe che si tengono a braccetto con gli occhiali in comune."""
    strada((3.2, 1.85))
    for k, (x, c, s) in enumerate(((-1.030, "carminio", -1), (-.570, "blu", 1))):
        a = [(-.160, -.720), (.000, -.720), (.000, -.100), (.200, -.100), (.200, .060), (.000, .060), (.000, .440), (.270, .440), (.270, .620), (-.160, .620)]
        a = gi([(x + s * u, v) for u, v in a])
        pannello(a, pittura(c, .02, lucido=.8), .110, .030, smusso=.034)
    ne = pittura("nero", 0, lucido=.9)
    for s in (-1, 1):
        X = -.800 + s * .250
        sagomato([spostata(poligono(50, .220), X, .280), spostata(poligono(50, .168), X, .280)[::-1]], .050, ne, .150, .018)
        zz = pannello(poligono(44, .172), pittura("bianco", 0, lucido=1.), .010, .150, x=X, y=.280, smusso=.002)
        sagomato([poligono(30, .070)], .004, pittura("nero", 0), zz, .001, X + .020, .280)
        sagomato([poligono(16, .022)], .004, pittura("bianco", 0), zz + .004, .001, X + .046, .306)
    tubo([(-.840, .320, .180), (-.800, .350, .186), (-.760, .320, .180)], .022, ne)
    segno([(-.900, -.300), (-.800, -.350), (-.700, -.300)], .034, pittura("carminio", 0), .012)
    targa(.700, -.040, 1.420, .880, "petrolio", "crema", (("Occhiali FF", YESEVA, .110, 1.240, .210, "crema"), ("occhiali · lenti", YESEVA, -.215, 1.060, .130, "giallo")))


@insegna("maglie_rimnel")
def f():
    """Estetica: il mascara che si guarda allo specchio e sbatte le ciglia, lunghe da fare vento."""
    strada((3.2, 1.9))
    x = -.860
    z = pannello(gi(curva([(x - .560, .160), (x - .240, .420), (x + .240, .420), (x + .560, .160), (x + .240, -.100), (x - .240, -.100)])), pittura("bianco", 0, lucido=.9), .060, .020, smusso=.020)
    zi = pannello(poligono(44, .210), pittura("viola", 0, lucido=1.), .030, z - .004, x=x, y=.170, smusso=.012)
    sagomato([poligono(30, .110)], .005, pittura("nero", 0), zi, .002, x, .170)
    sagomato([poligono(20, .038)], .004, pittura("bianco", 0), zi + .005, .001, x + .050, .220)
    ne = pittura("nero", 0, lucido=.8)
    for k in range(9):
        t = -1 + 2 * k / 8
        u0, v0 = x + .500 * t, .200 + .230 * (1 - t * t)
        l = .230 + .150 * (1 - abs(t))
        g = 90 - 32 * t
        u1, v1 = u0 + l * math.cos(math.radians(g)), v0 + l * math.sin(math.radians(g))
        pannello(gi(curva([(u0 - .034, v0), (u0 + .034, v0), ((u0 + u1) / 2 + .030 + .030 * t, (v0 + v1) / 2), (u1, v1), ((u0 + u1) / 2 - .020 + .030 * t, (v0 + v1) / 2)])), ne, .040, .024 + .001 * k, smusso=.014)
    pannello(gi(riga(curva([(x - .580, .150), (x - .260, .420), (x + .260, .420), (x + .580, .150)], False, 10), .060)), ne, .070, .030, smusso=.024)
    m = lambda p: gi(spostata(p, x, -.540, 12))
    pannello(m(spostata(rett(.560, .200, .05), -.300, 0)), pittura("fucsia", .0, lucido=1.), .110, .030, smusso=.046)
    pannello(m(spostata(rett(.060, .200, .01), .000, 0)), metallo("oro", .1, .1, .08), .114, .028, smusso=.024)
    pannello(m(spostata(rett(.300, .050, .02), .180, 0)), ne, .050, .060, smusso=.020)
    for k in range(9):
        pannello(m(spostata(rett(.026, .170 - .010 * abs(k - 4), .010), .270 + .036 * k, 0)), ne, .070, .050, smusso=.011)
    targa(.700, -.040, 1.440, .880, "viola", "crema", (("Rimmel", LIMELIGHT, .110, 1.160, .260, "crema"), ("bellezza · benessere", YESEVA, -.225, 1.180, .125, "rosa")))


@insegna("maglie_ci_sushi_asian_cibo")
def f():
    """Rosticceria: il maki che dice sì con la testa, tenuto dalle bacchette."""
    strada((3.2, 1.9))
    x = -.900
    for y0, y1, k in ((.780, .360, 0), (.560, .120, 1)):
        tubo([(x + .640, y0 + .060, .140), (x - .420, y1 + .020, .150)], .030, pittura("carminio", .0, lucido=.9), morbido=False)
    pannello(poligono(70, .520), pittura("nero", .02, lucido=.4), .100, .020, x=x, y=-.220, smusso=.034)
    z = pannello(poligono(64, .440), granuloso((.96, .94, .88), (.84, .80, .72), 30, .010, .8), .016, .116, x=x, y=-.220, smusso=.005)
    zz = pannello(poligono(50, .250), pittura("salmone", 0, lucido=.8), .020, z - .002, x=x, y=-.220, smusso=.008)
    occhi(x, -.170, .100, .054, zz, (0, 0))
    segno([(x - .090, -.300), (x, -.350), (x + .090, -.300)], .026, pittura("bordeaux", 0), zz)
    for s in (-1, 1):
        for q in (.580, .650):
            tubo([(x + s * (q - .020), -.380, .020), (x + s * q, -.220, .020), (x + s * (q - .020), -.060, .020)], .014, pittura("carminio", 0))
    piatta("sì!", LILITA, x - .440, .720, .012, None, .200, pittura("carminio", 0))
    targa(.740, -.040, 1.320, .900, "nero", "carminio", (("Sì Sushi", LILITA, .240, 1.100, .220, "crema"), ("Asian Food", LILITA, -.030, 1.000, .160, "giallo"), ("pizze · rustici · panzerotti", OSWALD, -.305, 1.120, .115, "crema")))


@insegna("maglie_topa")
def f():
    """Tabacchi: la topa col sigaro di liquirizia sul pezzo di formaggio: fumo zero, profumo tanto."""
    strada((3.2, 1.9))
    x = -.920
    gr = pittura("grigio", .03, lucido=.3)
    for s in (-1, 1):
        pannello(poligono(44, .230), gr, .070, .020 + .001 * s, x=x + s * .300, y=.500, smusso=.030)
        pannello(poligono(36, .150), pittura("rosa", 0), .010, .086 + .001 * s, x=x + s * .300, y=.500, smusso=.003)
    tubo([(x + .300, -.640, .050), (x + .620, -.560, .050), (x + .640, -.300, .050), (x + .540, -.200, .050)], .024, pittura("rosa", 0))
    z = pannello(gi(curva([(x - .300, .340), (x, .440), (x + .300, .340), (x + .280, .060), (x, -.160), (x - .280, .060)])), gr, .130, .030, smusso=.054)
    occhi(x, .200, .120, .058, z, (0, 0))
    pannello(ovale(.060, .050, 22), pittura("nero", 0, lucido=1.), .050, z - .010, x=x, y=.020, smusso=.022)
    for s in (-1, 1):
        for k in range(3):
            tubo([(x + s * .080, .000 - .020 * k, z), (x + s * .400, .060 - .080 * k, z - .040)], .006, pittura("nero", 0), morbido=False)
    tubo([(x + .030, -.070, z + .010), (x + .340, -.180, z + .020)], .026, pittura("nero", 0, lucido=.6), morbido=False)
    pannello(gi(raccorda([(x - .340, -.140), (x + .340, -.140), (x + .380, -.440), (x - .380, -.440)], .06)), pittura("carminio", .02), .100, .020, smusso=.040)
    zf = pannello(gi(raccorda([(x - .560, -.860), (x + .540, -.860), (x + .540, -.600), (x - .560, -.420)], .03)), pittura("giallo", .02, lucido=.6), .140, .040, smusso=.034)
    for u, v, q in ((-.400, -.640, .060), (-.100, -.720, .050), (.200, -.700, .064), (.400, -.780, .034), (-.240, -.800, .030)):
        sagomato([poligono(26, q)], .003, pittura("ocra", 0), zf, .001, x + u, v)
    targa(.700, -.040, 1.440, .880, "bordeaux", "giallo", (("Topà", LECKERLI, .110, None, .310, "crema"), ("sali e tabacchi", OSWALD, -.240, 1.080, .140, "giallo")))


@insegna("maglie_il_pasticci9")
def f():
    """Caffè: il nove fatto di pasticciotto: la pancia è la crostata, la coda la crema che scappa."""
    strada((3.2, 1.9))
    x = -.900
    cr = granuloso((.90, .66, .32), (.74, .48, .20), 10, .004, .6)
    pannello(gi(riga(curva([(x + .360, .340), (x + .360, -.160), (x + .160, -.560), (x - .240, -.720)], False, 12), .260)), cr, .110, .020, smusso=.026)
    pannello(spostata(ovale(.120, .070, 24), x - .245, -.715, 72), pittura("giallo", 0, lucido=1.), .110, .034, smusso=.030)
    for k in range(18):
        g = 20 * k
        pannello(poligono(20, .080), cr, .080, .026 + .001 * k, x=x + .440 * math.cos(math.radians(g)), y=.330 + .440 * math.sin(math.radians(g)), smusso=.032)
    z = pannello(poligono(60, .440), cr, .130, .030, x=x, y=.330, smusso=.050)
    zz = pannello(poligono(50, .220), pittura("giallo", 0, lucido=1.), .020, z - .004, x=x, y=.330, smusso=.008)
    occhi(x, .370, .080, .046, zz, (0, 0))
    segno([(x - .070, .270), (x, .230), (x + .070, .270)], .020, pittura("marrone", 0), zz)
    for u, v, q in ((-.360, -.780, .050), (-.480, -.700, .036), (-.460, -.560, .026)):
        pannello(poligono(20, q), pittura("giallo", 0, lucido=1.), .040, .020, x=x + u, y=v, smusso=.016)
    targa(.740, -.040, 1.360, .900, "cacao", "giallo", (("Il Pasticci9", SANSITA, .110, 1.200, .210, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.220, 1.180, .125, "giallo")))


@insegna("maglie_alda_group_supermelcati")
def f():
    """Supermercato: l'alba che sorge dal carrello della spesa, coi raggi a striscia."""
    strada((3.2, 1.9))
    X = -.560
    for k in range(9):
        g = 10 + 20 * k
        pannello(spostata(rett(.220 if k % 2 else .170, .070, .03), X + (.630 if k % 2 else .605) * math.cos(math.radians(g)), .180 + (.630 if k % 2 else .605) * math.sin(math.radians(g)), g), pittura("arancio" if k % 2 else "giallo", 0, lucido=.6), .036, .016, smusso=.015)
    z = pannello(gi([(X + .460 * math.cos(math.radians(g)), .180 + .460 * math.sin(math.radians(g))) for g in range(-20, 201, 6)]), pittura("giallo", .0, lucido=.8), .080, .020, smusso=.034)
    occhi(X, .380, .120, .056, z, (0, 0))
    segno([(X - .110, .260), (X, .215), (X + .110, .260)], .026, pittura("mattone", 0), z)
    ac = metallo("acciaio", .08, .1, .08)
    a, b, c, d = (X - .620, .160), (X + .520, .160), (X + .420, -.220), (X - .480, -.220)
    for p, q in ((a, b), (b, c), (c, d), (d, a)):
        tubo([(*p, .130), (*q, .130)], .024, ac, morbido=False)
    for k in range(1, 9):
        t = k / 9
        tubo([(a[0] + (b[0] - a[0]) * t, .160, .130), (d[0] + (c[0] - d[0]) * t, -.220, .130)], .010, ac, morbido=False)
    for t in (.33, .66):
        tubo([(a[0] + (d[0] - a[0]) * t, .160 - .380 * t, .132), (b[0] + (c[0] - b[0]) * t, .160 - .380 * t, .132)], .010, ac, morbido=False)
    tubo([(*b, .130), (X + .700, .320, .130), (X + .820, .320, .130)], .024, pittura("carminio", 0), morbido=False)
    targa(0, -.560, 2.820, .580, "azzurro", "bianco", (("Alba Group Supermercati", FREDOKA, .070, 2.480, .200, "bianco"), ("spesa di tutti i giorni", FREDOKA, -.175, 1.400, .115, "giallo")), z=.030)
    for u, v in ((.780, .560), (1.140, .300)):
        for a_, b_, q in ((-.110, 0, .080), (0, .040, .110), (.120, 0, .080)):
            pannello(poligono(26, q), pittura("bianco", 0), .030, .014 + .001 * (q * 100), x=u + a_, y=v + b_, smusso=.012)


@insegna("maglie_de_matdeis")
def f():
    """Abbigliamento: il manichino da sarto con gli spilli in testa e il metro al collo."""
    strada((3.2, 1.9))
    x = -.920
    le = vero("lacquered_cherry_wood", .5, tinge=(.52, .28, .14), lucido=.5)
    pannello(rett(.060, .360, .02), le, .060, .012, x=x, y=-.700, smusso=.022)
    for g in (-34, 34):
        pannello(spostata(rett(.460, .060, .024), x + (.160 if g < 0 else -.160), -.820, g * .5), le, .060, .014, smusso=.022)
    st = stoffa("sabbia")
    z = pannello(gi(curva([(x - .120, .640), (x + .120, .640), (x + .150, .520), (x + .360, .400), (x + .320, .060), (x + .240, -.220), (x + .320, -.540), (x - .320, -.540), (x - .240, -.220), (x - .320, .060), (x - .360, .400), (x - .150, .520)])), st, .140, .020, smusso=.056)
    pannello(ovale(.120, .040, 28), le, .110, .034, x=x, y=.660, smusso=.018)
    pannello(poligono(22, .060), le, .080, .040, x=x, y=.740, smusso=.028)
    tubo([(x, .440, z), (x, -.100, z + .002), (x, -.520, z - .006)], .006, pittura("cacao", 0))
    gl = pittura("giallo", .0, lucido=.5)
    for s in (-1, 1):
        p = curva([(x + s * .090, .560), (x + s * .190, .360), (x + s * .170, .000), (x + s * .190, -.300 + .140 * s)], False, 10)
        pannello(gi(riga(p, .070)), gl, .010, z - .002 + .001 * s, smusso=.003)
        for k in range(2, len(p) - 1, 3):
            scatola(.034, .006, .003, pittura("nero", 0), p[k][0], p[k][1], z + .009 + .001 * s, 0)
    for u, v, c in ((-.240, .300, "carminio"), (.250, .220, "azzurro"), (-.070, .140, "verde"), (.060, -.300, "carminio")):
        pannello(poligono(16, .024), pittura(c, 0, lucido=1.), .030, z - .004, x=x + u, y=v, smusso=.011)
    targa(.700, -.040, 1.440, .880, "bosco", "ocra", (("De Matdeis", PLAYBALL, .110, 1.260, .230, "crema"), ("moda donna · uomo", YESEVA, -.220, 1.160, .115, "giallo")))


@insegna("maglie_officime_cavour_bistrot")
def f():
    """Bar: il conte con gli occhialini e la barba di ingranaggi, e un caffè per pistone."""
    strada((3.2, 1.9))
    x = -.920
    pe = pittura("salmone", .02, lucido=.2)
    def ruota(X, Y, q, n, m, zz):
        a = []
        for k in range(n * 4):
            g = 2 * math.pi * k / (n * 4)
            r_ = q if (k % 4) in (0, 1) else q * .78
            a.append((X + r_ * math.cos(g), Y + r_ * math.sin(g)))
        sagomato([gi(a), spostata(poligono(24, q * .26), X, Y)[::-1]], .050, m, zz, .014)
    for k, (u, v, q, n) in enumerate(((-.340, .020, .190, 9), (.340, .020, .190, 9), (-.270, -.260, .200, 9), (.270, -.260, .200, 9), (0, -.400, .220, 10))):
        ruota(x + u, v, q, n, metallo("ottone" if k % 2 else "rame", .15, .1, .08), .060 + .012 * (k % 3))
    z = pannello(gi(curva([(x - .320, .460), (x, .560), (x + .320, .460), (x + .320, .100), (x + .170, -.140), (x - .170, -.140), (x - .320, .100)])), pe, .130, .030, smusso=.054)
    for s in (-1, 1):
        pannello(poligono(28, .140), pittura("marrone", 0, lucido=.3), .100, .024, x=x + s * .300, y=.480, smusso=.040)
        sagomato([spostata(poligono(36, .110), x + s * .140, .260), spostata(poligono(36, .088), x + s * .140, .260)[::-1]], .020, metallo("oro", .1, .1, .08), z + .002, .007)
    occhi(x, .260, .140, .056, z, (0, 0))
    tubo([(x - .034, .270, z + .012), (x, .284, z + .014), (x + .034, .270, z + .012)], .010, metallo("oro", .1, .1, .08))
    pannello(ovale(.060, .076, 22), pittura("rosa", 0), .050, z - .010, x=x, y=.130, smusso=.022)
    segno([(x - .080, -.010), (x, -.040), (x + .080, -.010)], .024, pittura("carminio", 0), z)
    for s in (-1, 1):
        pannello(gi(raccorda([(x + s * .020, -.700), (x + s * .200, -.620), (x + s * .200, -.840), (x + s * .020, -.760)], .02)), pittura("carminio", 0, lucido=.6), .060, .040 + (.001 if s > 0 else 0), smusso=.024)
    targa(.720, -.040, 1.400, .920, "notte", "ocra", (("Officine Cavour", ALFA, .250, 1.220, .140, "crema"), ("Bistrot", ALFA, -.000, 1.000, .200, "giallo"), ("caffè · aperitivi", OSWALD, -.310, 1.000, .130, "crema")))


@insegna("maglie_dibino")
def f():
    """Enoteca: il tralcio di vite sull'altare: il calice con l'aureola e due angioletti d'uva."""
    strada((3.2, 1.9))
    x = -.850
    sagomato([spostata(ovale(.270, .070, 50), x, .800), spostata(ovale(.225, .042, 50), x, .800)[::-1]], .030, metallo("oro", .08, .1, .08), .060, .012)
    ve = liscio((.86, .93, .94), .03, 1., 0)
    a = gi(curva([(x - .250, .640), (x + .250, .640), (x + .310, .360), (x + .230, .080), (x, -.040), (x - .230, .080), (x - .310, .360)]))
    z = pannello(a, ve, .070, .040, smusso=.028)
    zz = pannello(gi(curva([(x - .250, .360), (x + .250, .360), (x + .200, .120), (x, .010), (x - .200, .120)])), pittura("bordeaux", 0, lucido=1.), .012, z - .002, smusso=.004)
    occhi(x, .240, .080, .040, zz, (0, .008))
    segno([(x - .060, .150), (x, .120), (x + .060, .150)], .018, pittura("crema", 0), zz)
    pannello(rett(.050, .500, .02), ve, .060, .040, x=x, y=-.270, smusso=.022)
    pannello(ovale(.240, .050, 36), ve, .070, .040, x=x, y=-.540, smusso=.022)
    for s in (-1, 1):
        X = x + s * .420
        for j in range(3):
            pannello(gi([(X + s * u, v) for u, v in spostata(curva([(0, 0), (.110, .060), (.240, .010), (.110, -.030)]), .060, -.020 - .060 * j, 46 - 26 * j)]), pittura("bianco", 0, lucido=.2), .030, .020 + .004 * j + (.001 if s > 0 else 0), smusso=.011)
        k = 0
        for j, n in enumerate((4, 3, 2, 1)):
            for i in range(n):
                pannello(poligono(22, .070), pittura("viola" if (i + j) % 2 else "bordeaux", 0, lucido=1.), .080, .040 + .0014 * k, x=X + (i - (n - 1) / 2) * .110, y=-.140 - .100 * j, smusso=.032)
                k += 1
        pannello(gi(curva([(X - .100, -.040), (X, .060), (X + .100, -.040), (X, -.080)])), pittura("verde", 0), .024, .110, smusso=.010)
    pannello(rett(1.240, .130, .02), pittura("crema", .05, lucido=.2), .140, .014, x=x, y=-.680, smusso=.030)
    pannello(rett(1.060, .130, .02), pittura("crema", .05, lucido=.2), .110, .014, x=x, y=-.810, smusso=.026)
    targa(.740, -.040, 1.360, .880, "bordeaux", "ocra", (("Divino", CINZEL, .110, 1.120, .250, "crema"), ("vini del Salento", CINZEL, -.225, 1.100, .120, "giallo")), legno=True)


@insegna("maglie_tabas")
def f():
    """Bar: gli stuzzichini in fila sul tagliere, ognuno col suo stecchino e la sua faccia."""
    strada((3.2, 1.8))
    le = vero("wood_table_worn", 1., tinge=(.66, .44, .28), luce=1.3)
    pannello(rett(2.820, .170, .05), le, .150, .014, y=.040, smusso=.040)
    for k, (x, a, b, c) in enumerate(((-1.120, "giallo", "verde", "carminio"), (-.560, "crema", "arancio", "verde"), (0, "marrone", "rosa", "giallo"), (.560, "giallo", "carminio", "verde"), (1.120, "crema", "salmone", "nero"))):
        tubo([(x, .560, .090), (x, .820, .090)], .012, le, morbido=False)
        pannello(poligono(20, .034), pittura("carminio", 0), .050, .070, x=x, y=.820, smusso=.014)
        pannello(rett(.440, .130, .04), granuloso((.86, .58, .28), (.68, .40, .16), 8, .006, .7), .110, .034, x=x, y=.180, smusso=.040)
        pannello(gi(curva([(x - .250, .280), (x, .300), (x + .250, .280), (x + .200, .220), (x, .240), (x - .200, .220)])), pittura(b, 0, lucido=.5), .120, .036, smusso=.022)
        z = pannello(rett(.340, .190, .05), pittura(a, 0, lucido=.7), .110, .040, x=x, y=.370, smusso=.040)
        occhi(x, .390, .064, .036, z, (.006 * (k - 2), 0))
        segno([(x - .050, .330), (x, .310), (x + .050, .330)], .014, pittura("nero" if a != "marrone" else "crema", 0), z)
        pannello(ovale(.100, .080, 26), pittura(c, 0, lucido=1.), .090, .050, x=x, y=.520, smusso=.036)
    targa(0, -.460, 2.820, .760, "mattone", "crema", (("Tapas", LOBSTER, .100, 1.300, .310, "crema"), ("caffè · aperitivi", LOBSTER, -.225, 1.300, .135, "giallo")), legno=True)


@insegna("maglie_rosamma")
def f():
    """Lavanderia: nonna Rosa è la molletta che tiene stesa la camicia col sorriso."""
    strada((3.2, 1.9))
    x = -.880
    tubo([(-1.500, .440, .060), (-.880, .380, .060), (-.200, .440, .060)], .012, corda_())
    st = pittura("celeste", .0, lucido=.1)
    for s in (-1, 1):
        pannello(gi(raccorda([(x + s * .300, .260), (x + s * .580, -.140), (x + s * .420, -.240), (x + s * .240, -.020)], .03)), st, .050, .030 + .001 * s, smusso=.018)
    z = pannello(gi(raccorda([(x - .340, .280), (x + .340, .280), (x + .300, -.800), (x - .300, -.800)], .03)), st, .060, .034, smusso=.020)
    for v in (-.100, -.300, -.500, -.700):
        sagomato([poligono(16, .022)], .006, pittura("bianco", 0), z, .002, x, v)
    pannello(rett(.180, .190, .02), pittura("azzurro", 0, lucido=.1), .008, z, x=x + .160, y=-.180, smusso=.002)
    le = vero("oak_veneer_01", .5, tinge=(.84, .62, .38), luce=1.1)
    for s in (-1, 1):
        zz = pannello(gi(raccorda([(x + s * .012, .860), (x + s * .130, .820), (x + s * .140, .120), (x + s * .060, .080), (x + s * .012, .300)], .02)), le, .100, .080, smusso=.034)
    pannello(rett(.300, .050, .02), metallo("acciaio", .1), .116, .078, x=x, y=.380, smusso=.018)
    pannello(ovale(.190, .190, 40), pittura("salmone", 0, lucido=.3), .030, zz - .004, x=x, y=.610, smusso=.012)
    zf = zz + .026
    occhi(x, .640, .070, .042, zf, (0, 0))
    segno([(x - .060, .530), (x, .500), (x + .060, .530)], .018, pittura("carminio", 0), zf)
    for s in (-1, 1):
        pannello(ovale(.030, .020, 14), pittura("rosa", 0), .003, zf, x=x + s * .130, y=.570, smusso=.0005)
    for k in range(7):
        g = 10 + 26.6 * k
        pannello(poligono(20, .066), pittura("bianco", 0, lucido=.3), .060, .150 + .001 * k, x=x + .190 * math.cos(math.radians(g)), y=.660 + .170 * math.sin(math.radians(g)), smusso=.026)
    targa(.740, -.040, 1.340, .880, "rosa", "bordeaux", (("Rosamma", LOBSTER, .110, 1.140, .240, "bordeaux"), ("lavanderia · stireria", OSWALD, -.215, 1.120, .130, "bordeaux")))


@insegna("maglie_luigu_xiv")
def f():
    """Tabaccheria: il Re Sole dei tabacchi: la parrucca è di foglie arricciate, e fuma con etichetta."""
    strada((3.2, 1.9))
    x = -.920
    ta = [pittura("marrone", .03, lucido=.5), pittura("cacao", .03, lucido=.5)]
    k = 0
    for s in (-1, 1):
        for j in range(7):
            pannello(poligono(28, .140), ta[(j + (s > 0)) % 2], .090, .024 + .002 * k, x=x + s * (.300 + .050 * math.sin(j)), y=.500 - .170 * j, smusso=.040)
            tubo([(x + s * (.300 + .050 * math.sin(j)) + (.090 - .00016 * g) * math.cos(math.radians(g)), .500 - .170 * j + (.090 - .00016 * g) * math.sin(math.radians(g)), .116 + .002 * k) for g in range(0, 480, 30)], .008, pittura("ocra", 0))
            k += 1
    for u, v in ((-.160, .640), (0, .700), (.160, .640)):
        pannello(poligono(28, .150), ta[k % 2], .090, .030 + .002 * k, x=x + u, y=v, smusso=.040)
        k += 1
    z = pannello(ovale(.260, .360, 50), pittura("cipria", 0, lucido=.3), .120, .070, x=x, y=.220, smusso=.050)
    occhi(x, .290, .110, .050, z, (.010, 0))
    for s in (-1, 1):
        segno([(x + s * .060, .400), (x + s * .110, .420), (x + s * .160, .390)], .018, pittura("cacao", 0), z)
        pannello(ovale(.040, .030, 16), pittura("rosa", 0), .003, z - .001, x=x + s * .160, y=.170, smusso=.0005)
        pannello(gi([(x + s * u, v) for u, v in curva([(0, .100), (.060, .120), (.130, .100), (.060, .085)])]), pittura("cacao", 0), .010, z + (.001 if s > 0 else 0), smusso=.003)
    sagomato([poligono(12, .014)], .004, pittura("nero", 0), z, .001, x + .130, .090)
    segno([(x - .050, .020), (x, .005), (x + .050, .020)], .020, pittura("carminio", 0), z)
    for j, (w, y) in enumerate(((.300, -.260), (.380, -.400), (.300, -.540))):
        pannello(gi(curva([(x - w / 2, y + .080), (x + w / 2, y + .080), (x + w * .6, y - .060), (x, y - .100), (x - w * .6, y - .060)])), pittura("bianco", 0, lucido=.2), .060, .150 - .012 * j, smusso=.026)
    targa(.720, -.040, 1.400, .880, "blu", "ocra", (("Luigi XIV", CINZEL, .110, 1.220, .220, "giallo"), ("sali e tabacchi", CINZEL, -.225, 1.060, .125, "crema")))


@insegna("maglie_pasticceria_policalita")
def f():
    """Bar: la torta a tre piani con le ciliegine: le candeline sono due, una per il bis."""
    strada((3.2, 1.9))
    x = -.900
    pannello(ovale(.620, .060, 50), pittura("bianco", 0, lucido=1.), .150, .014, x=x, y=-.800, smusso=.026)
    k = 0
    for j, (w, y, h, c, g) in enumerate(((1.060, -.560, .380, "crema", "fucsia"), (.760, -.190, .340, "rosa", "bianco"), (.460, .140, .300, "crema", "carminio"))):
        z = pannello(rett(w, h, .05), pittura(c, 0, lucido=.4), .120, .030 + .002 * j, x=x, y=y, smusso=.044)
        n = int(w / .110)
        for i in range(n):
            u = -w / 2 + w * (i + .5) / n
            pannello(rett(w / n * .96, .090 + .070 * (i % 2), .040), pittura(g, 0, lucido=.9), .036, z - .012 + .001 * (i % 2), x=x + u, y=y + h / 2 - .050 - .030 * (i % 2), smusso=.015)
            if j < 2 and i % 2 == 0:
                pannello(poligono(20, .044), pittura("carminio", 0, lucido=1.), .070, .070 + .001 * i, x=x + u, y=y + h / 2 + .030, smusso=.020) if abs(u) > (.38 if j == 0 else .24) else None
    occhi(x, .110, .100, .046, z, (0, 0))
    segno([(x - .070, .040), (x, .010), (x + .070, .040)], .020, pittura("bordeaux", 0), z)
    for s in (-1, 1):
        tubo([(x + s * .060, .290, .090), (x + s * .070, .520, .090)], .022, pittura("azzurro" if s < 0 else "giallo", 0), morbido=False)
        LUCI.append(pannello(goccia(0, 0, .120, .070, 90), acceso((1., .66, .2), 1.), .024, .080, x=x + s * .070, y=.620, smusso=.010))
    targa(.720, -.040, 1.400, .920, "fucsia", "crema", (("Pasticceria", OLEO, .250, 1.080, .180, "crema"), ("Policalita", OLEO, -.000, 1.100, .210, "giallo"), ("pasticciotti · dolci salentini", OSWALD, -.305, 1.200, .115, "crema")))


@insegna("maglie_paiamo")
def f():
    """Macelleria: la bistecca in pigiama a righe col berretto da notte: la frollatura vuole sonno."""
    strada((3.2, 1.9))
    x = -.880
    a = gi(curva([(x - .480, .280), (x - .220, .480), (x + .260, .440), (x + .520, .140), (x + .440, -.340), (x + .100, -.700), (x - .300, -.620), (x - .520, -.220)]))
    zz = pannello(a, pittura("panna", .03, lucido=.5), .100, .020, smusso=.040)
    ci = largo_(a, -.060)
    z = pannello(ci, granuloso((.72, .18, .14), (.56, .12, .09), 16, .004, .5), .012, zz - .002, smusso=.004)
    for k in range(7):
        u = x - .480 + .160 * k
        ritaglia([gi([(u - .036, -.160), (u + .036, -.160), (u + .036, -.9), (u - .036, -.9)])], ci, pittura("bianco", 0), z, .005, .001)
    ritaglia([gi([(x - .7, -.130), (x + .7, -.130), (x + .7, -.9), (x - .7, -.9)])], ci, pittura("azzurro", 0, lucido=.1), z - .002, .004, .001)
    for s in (-1, 1):
        pannello(gi([(x, -.140), (x + s * .200, -.080), (x + s * .140, -.280)]), pittura("bianco", 0), .020, z + .004 + (.001 if s > 0 else 0), smusso=.007)
        segno([(x + s * .150 - .070, .130), (x + s * .150, .090), (x + s * .150 + .070, .130)], .024, pittura("bianco", 0), z)
    for v in (-.380, -.530):
        sagomato([poligono(18, .030)], .008, pittura("carminio", 0), z + .005, .002, x, v)
    pannello(ovale(.034, .044, 18), pittura("bordeaux", 0), .005, z, x=x, y=-.010, smusso=.001)
    be = pittura("azzurro", 0, lucido=.1)
    pannello(gi(curva([(x - .340, .380), (x - .160, .760), (x + .200, .840), (x + .560, .560), (x + .300, .640), (x + .240, .400)])), be, .090, .060, smusso=.036)
    pannello(rett(.680, .130, .05), pittura("bianco", 0, lucido=.1), .130, .050, x=x - .030, y=.390, smusso=.044)
    pannello(poligono(28, .090), pittura("bianco", 0, lucido=.1), .100, .060, x=x + .580, y=.520, smusso=.038)
    targa(.760, -.040, 1.300, .880, "bordeaux", "crema", (("Paiamo", LECKERLI, .110, 1.100, .250, "crema"), ("carne · fornello", OSWALD, -.230, 1.000, .140, "giallo")), legno=True, z=.030)


@insegna("maglie_coiffeor")
def f():
    """Parrucchiere: il barboncino appena uscito dal casco, tre pallette perfette."""
    strada((3.2, 1.9))
    x = -.900
    bi = granuloso((.98, .95, .94), (.88, .82, .82), 12, .016, .9)
    pe = pittura("crema", 0, lucido=.3)
    for s in (-1, 1):
        pannello(ovale(.150, .230, 36), bi, .100, .030 + .001 * s, x=x + s * .360, y=.100, smusso=.044)
    for k in range(9):
        g = 22.5 * k
        pannello(poligono(28, .150), bi, .110, .030 + .002 * k, x=x + .240 * math.cos(math.radians(g)), y=.460 + .220 * math.sin(math.radians(g)), smusso=.048)
    pannello(poligono(40, .250), bi, .130, .050, x=x, y=.480, smusso=.052)
    z = pannello(gi(curva([(x - .240, .300), (x, .340), (x + .240, .300), (x + .220, .020), (x + .110, -.160), (x - .110, -.160), (x - .220, .020)])), pe, .130, .060, smusso=.050)
    for s in (-1, 1):
        segno([(x + s * .110 - .060, .170), (x + s * .110, .130), (x + s * .110 + .060, .170)], .022, pittura("nero", 0), z)
    pannello(ovale(.060, .046, 22), pittura("nero", 0, lucido=1.), .040, z - .006, x=x, y=-.020, smusso=.018)
    segno([(x - .060, -.090), (x, -.110), (x + .060, -.090)], .018, pittura("nero", 0), z)
    pannello(rett(.340, .070, .03), pittura("fucsia", 0, lucido=.8), .130, .040, x=x, y=-.220, smusso=.030)
    for k in range(3):
        pannello(goccia(0, 0, .070, .050, 90), metallo("oro", .1, .1, .08), .030, .150, x=x - .100 + .100 * k, y=-.280, smusso=.012)
    for k in range(7):
        pannello(poligono(28, .160), bi, .100, .012 + .002 * k, x=x - .330 + .110 * k, y=-.640 - .050 * (k % 2), smusso=.046)
    pannello(ovale(.340, .250, 50), bi, .110, .030, x=x, y=-.470, smusso=.050)
    for s in (-1, 1):
        pannello(gi(raccorda([(x + .240 + s * .010, .720), (x + .240 + s * .150, .790), (x + .240 + s * .150, .630), (x + .240 + s * .010, .700)], .02)), pittura("fucsia", 0, lucido=.7), .050, .170 + (.001 if s > 0 else 0), smusso=.020)
    targa(.700, -.040, 1.440, .880, "fucsia", "crema", (("Coiffeur", PARISIENNE, .110, 1.180, .280, "crema"), ("taglio · piega", JOSEFINO, -.235, .980, .135, "crema")))


@insegna("maglie_eliodecnica_de_santis")
def f():
    """Cartoleria: il sole col compasso: fa il giro del foglio blu e disegna la pianta della scuola."""
    strada((3.2, 1.9))
    x = -.860
    z = pannello(rett(1.300, 1.560, .02), pittura("blu", .04, lucido=.1), .030, .012, x=x, smusso=.008)
    li = pittura("celeste", 0)
    for k in range(6):
        scatola(1.220, .004, .002, li, x, -.650 + .26 * k, z, 0)
        if k < 5:
            scatola(.004, 1.480, .002, li, x - .520 + .26 * k, 0, z, 0)
    bi = pittura("bianco", 0)
    for p in ([(-.480, -.620), (.480, -.620), (.480, -.260), (-.480, -.260), (-.480, -.620)], [(-.480, -.260), (0, .000), (.480, -.260)], [(-.080, -.620), (-.080, -.420), (.080, -.420), (.080, -.620)]):
        tubo([(x + u, v, z + .004) for u, v in p], .010, bi, morbido=False)
    for s in (-1, 1):
        tubo([(x + s * .280 + u, -.420 + v, z + .004) for u, v in ((-.070, -.070), (.070, -.070), (.070, .070), (-.070, .070), (-.070, -.070))], .008, bi, morbido=False)
    X, Y = x, .440
    for k in range(12):
        g = 30 * k
        pannello(gi(spostata([(.250, .046), (.370, 0), (.250, -.046)], X, Y, g)), pittura("arancio", 0, lucido=.6), .040, z + .010, smusso=.013)
    zs = pannello(poligono(50, .230), pittura("giallo", 0, lucido=.8), .060, z + .010, x=X, y=Y, smusso=.026)
    occhi(X, Y + .030, .080, .044, zs, (0, .006))
    segno([(X - .070, Y - .070), (X, Y - .100), (X + .070, Y - .070)], .020, pittura("mattone", 0), zs)
    ac = metallo("ottone", .1, .1, .08)
    tubo([(X + .640, .760, .100), (X + .330, -.060, .080)], .020, ac, morbido=False)
    tubo([(X + .640, .760, .100), (X + .600, -.100, .080)], .020, ac, morbido=False)
    pannello(poligono(24, .060), ac, .060, .080, x=X + .640, y=.770, smusso=.020)
    targa(.780, -.060, 1.280, .900, "giallo", "blu", (("Eliotecnica", JOSEFINO, .240, 1.100, .170, "blu"), ("De Sanctis", JOSEFINO, -.010, 1.060, .170, "carminio"), ("cartoleria · scuola", JOSEFINO, -.305, 1.060, .120, "blu")), z=.030)


@insegna("maglie_grand_goulmet")
def f():
    """Rosticceria: il rustico in alta uniforme: toque altissima, medaglia e posata d'ordinanza."""
    strada((3.2, 1.9))
    x = -.920
    cr = granuloso((.90, .64, .30), (.72, .44, .16), 9, .008, .7)
    for k in range(16):
        g = 22.5 * k
        pannello(poligono(20, .090), cr, .080, .024 + .001 * k, x=x + .440 * math.cos(math.radians(g)), y=-.300 + .440 * math.sin(math.radians(g)), smusso=.034)
    z = pannello(poligono(60, .440), cr, .130, .030, x=x, y=-.300, smusso=.052)
    occhi(x, -.220, .130, .056, z, (0, -.008))
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.350), (.100, -.310), (.240, -.360), (.280, -.280), (.230, -.420), (.080, -.420)])]), pittura("marrone", 0, lucido=.4), .026, z + (.001 if s > 0 else 0), smusso=.010)
    segno([(x - .050, -.490), (x, -.505), (x + .050, -.490)], .020, pittura("carminio", 0), z)
    bi = pittura("bianco", .0, lucido=.2)
    pannello(gi([(x - .240, .080), (x + .240, .080), (x + .270, .620), (x - .270, .620)]), bi, .110, .040, smusso=.036)
    for k, (u, v, q) in enumerate(((-.230, .660, .140), (-.080, .740, .150), (.090, .740, .150), (.240, .660, .140))):
        pannello(poligono(28, q), bi, .120, .042 + .002 * k, x=x + u, y=v, smusso=.046)
    for u in (-.120, 0, .120):
        tubo([(x + u, .160, .150), (x + u * 1.1, .560, .150)], .007, pittura("grigio", 0), morbido=False)
    pannello(rett(.540, .110, .02), pittura("carminio", 0, lucido=.5), .130, .038, x=x, y=.110, smusso=.030)
    pannello(stella(x, .110, 5, .046, .020), metallo("oro", .1, .1, .08), .012, .168, smusso=.003)
    targa(.700, -.040, 1.440, .900, "bordeaux", "ocra", (("Grand", LIMELIGHT, .240, None, .220, "giallo"), ("Gourmet", LIMELIGHT, -.030, 1.180, .220, "crema"), ("pizze · rustici · panzerotti", OSWALD, -.310, 1.240, .120, "giallo")))


@insegna("maglie_fericita")
def f():
    """Bar: il palloncino a sorriso che tira su la tazzina: la felicità pesa poco."""
    strada((3.2, 1.9))
    for k, (x, y, q, c) in enumerate(((-1.160, .480, .260, "azzurro"), (-.560, .500, .240, "carminio"), (-.860, .580, .300, "giallo"))):
        tubo([(x, y - q, .030), (-.860 + (x + .86) * .3, -.060, .040), (-.860, -.240, .050)], .008, corda_())
        pannello(gi([(x - .034, y - q * 1.16), (x + .034, y - q * 1.16), (x, y - q * .96)]), pittura(c, 0, lucido=1.), .050, .040, smusso=.016)
        z = pannello(ovale(q * .92, q * 1.05, 50), pittura(c, 0, lucido=1.), .120, .030 + .020 * k, x=x, y=y, smusso=.056)
    occhi(-.860, .640, .100, .050, z, (0, 0))
    segno([(-.980, .500), (-.860, .430), (-.740, .500)], .030, pittura("mattone", 0), z)
    x = -.860
    ce = pittura("bianco", 0, lucido=1.)
    sagomato([spostata(ovale(.130, .120, 30), x + .310, -.460), spostata(ovale(.076, .070, 30), x + .302, -.460)[::-1]], .050, ce, .040, .018)
    z = pannello(gi(curva([(x - .320, -.260), (x + .320, -.260), (x + .280, -.560), (x + .130, -.700), (x - .130, -.700), (x - .280, -.560)])), ce, .130, .040, smusso=.050)
    pannello(ovale(.270, .036, 34), pittura("cacao", 0, lucido=.8), .030, .156, x=x, y=-.270, smusso=.008)
    cu = [(.012 * 16 * math.sin(t) ** 3, .012 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [2 * math.pi * i / 50 for i in range(50)]]
    pannello(gi(spostata(cu, x, -.470)), pittura("carminio", 0, lucido=.9), .020, z - .004, smusso=.008)
    targa(.700, -.080, 1.440, .880, "azzurro", "bianco", (("Felicità", LECKERLI, .110, 1.180, .280, "bianco"), ("caffè · cornetti · pasticciotti", OSWALD, -.230, 1.240, .125, "giallo")))


@insegna("maglie_somi_vetelinaria")
def f():
    """Animali: la cagnetta col termometro e la borsa dell'acqua calda: è solo un raffreddore."""
    strada((3.2, 1.9))
    x = -.900
    ma = pittura("sabbia", .02, lucido=.3)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(.260, .420), (.460, .380), (.540, .040), (.440, -.180), (.320, -.060), (.280, .180)])]), pittura("marrone", .02, lucido=.3), .070, .060 + .001 * s, smusso=.030)
    z = pannello(gi(curva([(x - .340, .400), (x, .500), (x + .340, .400), (x + .360, .060), (x + .240, -.260), (x - .240, -.260), (x - .360, .060)])), ma, .130, .030, smusso=.054)
    occhi(x, .180, .130, .062, z, (.006, -.008))
    zm = pannello(ovale(.190, .150, 36), pittura("crema", 0, lucido=.3), .050, z - .010, x=x, y=-.100, smusso=.022)
    pannello(ovale(.070, .050, 22), pittura("rosso", 0, lucido=1.), .040, zm - .004, x=x, y=-.020, smusso=.018)
    segno([(x - .080, -.140), (x, -.170), (x + .080, -.140)], .018, pittura("nero", 0), zm)
    tubo([(x + .060, -.150, zm + .020), (x + .440, -.300, zm + .020)], .026, pittura("bianco", 0, lucido=1.), morbido=False)
    tubo([(x + .080, -.158, zm + .046), (x + .300, -.245, zm + .046)], .008, pittura("carminio", 0), morbido=False)
    bo = pittura("carminio", .02, lucido=.6)
    pannello(spostata(rett(.440, .270, .10), x, .600, 8), bo, .100, .050, smusso=.044)
    pannello(spostata(rett(.130, .100, .03), x + .270, .640, 8), bo, .070, .060, smusso=.026)
    pannello(rett(.620, .150, .06), pittura("azzurro", 0, lucido=.2), .120, .034, x=x, y=-.340, smusso=.046)
    pannello(spostata(rett(.150, .360, .03), x - .200, -.560, -8), pittura("azzurro", 0, lucido=.2), .070, .080, smusso=.026)
    for s, c in ((-1, 0), (1, 0)):
        pannello(goccia(0, 0, .080, .050, 90), pittura("celeste", 0, lucido=1.), .024, .012, x=x + s * .560, y=.420 - .08 * s, smusso=.010)
    zc = pannello(rett(.280, .280, .04), pittura("bianco", 0), .030, .014, x=x + .340, y=-.680, smusso=.010)
    for g in (0, 90):
        pannello(spostata(rett(.200, .066, .006), x + .340, -.680, g), pittura("verde", 0), .012 + .0006 * (g > 0), zc, smusso=.003)
    targa(.740, -.040, 1.340, .880, "verde", "crema", (("Soma", FREDOKA, .240, None, .220, "crema"), ("Veterinaria", FREDOKA, -.030, 1.060, .170, "giallo"), ("tutto per gli animali", OSWALD, -.305, 1.080, .120, "crema")))


@insegna("maglie_bar_caffetteria_bis")
def f():
    """BAR: la tazzina riflessa nel cucchiaino: il bis è già servito."""
    strada((3.2, 1.2))
    def tazza(x, y, q, c, j):
        ce = pittura(c, 0, lucido=1.)
        sagomato([spostata(ovale(.130 * q, .120 * q, 30), x + .300 * q, y + .020), spostata(ovale(.076 * q, .070 * q, 30), x + .292 * q, y + .020)[::-1]], .050, ce, .030, .018)
        pannello(ovale(.380 * q, .046 * q, 40), ce, .110, .016, x=x, y=y - .250 * q, smusso=.020)
        z = pannello(gi(curva([(x - .310 * q, y + .190 * q), (x + .310 * q, y + .190 * q), (x + .270 * q, y - .090 * q), (x + .130 * q, y - .220 * q), (x - .130 * q, y - .220 * q), (x - .270 * q, y - .090 * q)])), ce, .120, .030, smusso=.048)
        occhi(x, y + .040, .090, .046, z, (.014 * (1 - 2 * j), 0))
        segno([(x - .070, y - .070), (x, y - .105), (x + .070, y - .070)], .020, pittura("nero" if c == "bianco" else "crema", 0), z)
        for u in (-.080, .080):
            tubo([(x + u, y + .260, .040), (x + u + .030, y + .320, .040), (x + u - .010, y + .380, .040)], .016, pittura("bianco", 0))
    tazza(-1.120, -.140, .86, "bianco", 0)
    tazza(1.080, -.140, .86, "carminio", 1)
    targa(-.010, .0, 1.400, 1.040, "cacao", "ocra", (("Bar Caffetteria", OLEO, .300, 1.160, .160, "crema"), ("Bis", OLEO, .020, None, .250, "giallo"), ("caffè · cornetti · pasticciotti", OSWALD, -.330, 1.180, .115, "crema")), z=.030)


@insegna("maglie_luru_s")
def f():
    """Pub: il lupo Luru che ulula alla luna piena: la luna è una birra vista da sopra."""
    strada((3.2, 1.9))
    x = -.860
    z = pannello(poligono(70, .640), pittura("giallo", .02, lucido=.9), .050, .014, x=x + .060, y=.200, smusso=.018)
    r = random.Random(11)
    for k in range(18):
        q, g = .560 * math.sqrt(r.random()), r.uniform(0, 360)
        pannello(poligono(20, r.uniform(.016, .050)), pittura("crema", 0, lucido=.8), .014, z - .002 + .0003 * k, x=x + .060 + q * math.cos(math.radians(g)), y=.200 + q * math.sin(math.radians(g)), smusso=.005)
    sagomato([spostata(poligono(70, .640), x + .060, .200), spostata(poligono(70, .570), x + .060, .200)[::-1]], .024, pittura("bianco", 0, lucido=.3), z - .004, .009)
    lu = pittura("notte", .02, lucido=.4)
    pannello(gi(raccorda([(x - .420, -.860), (x + .300, -.860), (x + .220, -.420), (x + .160, -.060), (x + .300, .120), (x + .380, .520), (x + .300, .560), (x + .160, .360), (x + .060, .300), (x - .000, .470), (x - .110, .280), (x - .230, .400), (x - .240, .100), (x - .320, -.200), (x - .420, -.500)], .03)), lu, .100, .070, smusso=.018)
    segno([(x + .060, .190), (x + .120, .220), (x + .170, .200)], .022, pittura("giallo", 0), .171)
    for k in range(4):
        pannello(gi([(x - .400 + .05 * k, -.640 + .150 * k), (x - .500 + .06 * k, -.620 + .170 * k), (x - .380 + .05 * k, -.520 + .150 * k)]), lu, .070, .072 + .001 * k, smusso=.008)
    targa(.760, -.100, 1.320, .880, "notte", "giallo", (("Luru's", KNEWAVE, .110, 1.080, .280, "giallo"), ("birre · panini", OSWALD, -.235, .980, .140, "crema")), legno=True, z=.030)


@insegna("maglie_sotto_sotdo_intimo_toma")
def f():
    """Abbigliamento: le mutande a cuoricini stese sotto un ombrello: sotto sotto, siamo tutti uguali."""
    strada((3.2, 1.9))
    x = -.860
    for k in range(6):
        g0 = 180 - 30 * k
        a = [(x + .640 * math.cos(math.radians(g)), .240 + .560 * math.sin(math.radians(g))) for g in range(g0, g0 - 31, -5)]
        pannello(gi([(x, .250)] + a), pittura("fucsia" if k % 2 else "crema", 0, lucido=.5), .080 + .0006 * k, .020, smusso=.018)
    tubo([(x, .780, .070), (x, .870, .070)], .016, metallo("acciaio", .1), morbido=False)
    tubo([(x, .260, .050), (x, -.760, .050), (x + .060, -.850, .050), (x + .140, -.800, .050), (x + .140, -.740, .050)], .020, vero("lacquered_cherry_wood", .4, tinge=(.56, .28, .14)))
    tubo([(x - .560, .130, .080), (x, .080, .090), (x + .560, .130, .080)], .008, corda_())
    for s, c, t in ((-1, "bianco", "carminio"), (1, "azzurro", "bianco")):
        X = x + s * .290
        z = pannello(gi(curva([(X - .230, .090), (X + .230, .090), (X + .250, -.100), (X + .240, -.300), (X + .060, -.320), (X, -.200), (X - .060, -.320), (X - .240, -.300), (X - .250, -.100)], True, 6)) if s < 0 else gi(raccorda([(X - .230, .090), (X + .230, .090), (X + .240, -.060), (X + .080, -.240), (X - .080, -.240), (X - .240, -.060)], .03)), pittura(c, 0, lucido=.1), .060, .070, smusso=.024)
        pannello(rett(.470, .060, .02), pittura(t, 0, lucido=.2), .070, .068, x=X, y=.070, smusso=.022)
        cu = [(.0048 * 16 * math.sin(a_) ** 3, .0048 * (13 * math.cos(a_) - 5 * math.cos(2 * a_) - 2 * math.cos(3 * a_) - math.cos(4 * a_))) for a_ in [2 * math.pi * i / 30 for i in range(30)]]
        for u, v in ((-.130, -.070), (.130, -.070), (0, -.090)) if s > 0 else ((-.150, -.060), (.150, -.060), (0, -.050), (-.150, -.210), (.150, -.210)):
            sagomato([gi(spostata(cu, X + u, v))], .004, pittura(t, 0), z, .0005)
    for s in (-1, 1):
        for k in range(2):
            pannello(goccia(0, 0, .090, .050, 90), pittura("celeste", 0, lucido=1.), .024, .012, x=x + s * (.480 - .1 * k), y=-.440 - .180 * k, smusso=.010)
    targa(.760, -.060, 1.300, .920, "fucsia", "crema", (("Sotto Sotto", PAYTONE, .250, 1.100, .170, "crema"), ("Intimo Tona", PAYTONE, .010, 1.060, .150, "giallo"), ("moda donna · uomo", OSWALD, -.300, 1.060, .120, "crema")), z=.030)


@insegna("maglie_kemzia")
def f():
    """Bar: il cactus delle dune che tiene il cocktail in cima al braccio, con la sabbia fin nel bicchiere."""
    strada((3.2, 1.9))
    x = -.900
    sa = granuloso((.92, .74, .44), (.80, .58, .28), 30, .010, .95)
    pannello(gi(curva([(x - .570, -.560), (x - .300, -.440), (x + .100, -.560), (x + .500, -.460), (x + .590, -.600), (x + .550, -.830), (x - .540, -.830)], True, 6)), sa, .130, .060, smusso=.046)
    ve = pittura("verde", .03, lucido=.5)
    for s, h, y in ((-1, .380, -.140), (1, .160, .020)):
        p = curva([(x + s * .120, y), (x + s * .380, y + .020), (x + s * .420, y + h)], False, 10)
        pannello(gi(riga(p, .180)), ve, .100, .030 + .001 * s, smusso=.046)
        pannello(poligono(28, .088), ve, .100, .0315 + .001 * s, x=x + s * .420, y=y + h, smusso=.044)
    z = pannello(rett(.380, 1.180, .18), ve, .130, .036, x=x, y=.020, smusso=.056)
    for u, v in ((-.120, .460), (.110, .420), (-.130, -.100), (.120, -.160), (0, -.260), (-.100, -.360), (.100, .0)):
        for g in (30, 90, 150):
            pannello(spostata(rett(.060, .010, .004), x + u, v, g), pittura("crema", 0), .006, z - .002 + .0002 * g / 30, smusso=.001)
    occhi(x, .260, .090, .052, z, (0, 0))
    segno([(x - .080, .130), (x, .090), (x + .080, .130)], .024, pittura("nero", 0), z)
    for k in range(6):
        pannello(spostata(ovale(.070, .036, 18), x + .050 * math.cos(math.radians(60 * k)), .640 + .050 * math.sin(math.radians(60 * k)), 60 * k), pittura("fucsia", 0), .030, .090 + .001 * k, smusso=.012)
    X, Y = x + .420, .300
    vz = pannello(gi(raccorda([(X - .200, Y + .400), (X + .200, Y + .400), (X + .020, Y + .140), (X - .020, Y + .140)], .02)), liscio((.84, .93, .94), .03, 1., 0), .060, .070, smusso=.020)
    pannello(gi(raccorda([(X - .140, Y + .345), (X + .140, Y + .345), (X + .010, Y + .165), (X - .010, Y + .165)], .01)), pittura("arancio", 0, lucido=1.), .008, vz - .001, smusso=.002)
    pannello(rett(.030, .130, .01), liscio((.84, .93, .94), .03, 1., 0), .050, .070, x=X, y=Y + .090, smusso=.013)
    pannello(ovale(.100, .022, 24), liscio((.84, .93, .94), .03, 1., 0), .060, .070, x=X, y=Y + .020, smusso=.010)
    LUCI.append(pannello(poligono(40, .130), acceso((1., .74, .30), .9), .010, .012, x=x - .440, y=.640, smusso=.003))
    targa(.740, -.060, 1.340, .880, "mattone", "giallo", (("Kemzia", SHRIK, .110, 1.120, .260, "giallo"), ("caffè · aperitivi", OSWALD, -.230, 1.040, .140, "crema")))


@insegna("maglie_supermercati_dak")
def f():
    """Supermercato: il cassonetto chiaro della catena, con le stesse lettere blu e le due righe rosse."""
    strada((3.2, 1.3))
    pannello(rett(2.900, 1.140, .17), pittura("azzurro", .03, lucido=.8), .060, .012, smusso=.022)
    z = pannello(rett(2.800, 1.040, .13), plastica("bianco", .05, .5), .050, .050, smusso=.018)
    bl, ro = pittura("azzurro", 0), pittura("carminio", 0)
    piatta("DAK", SHRIK, -.620, .060, z, 1.260, .440, bl)
    for k in range(2):
        pannello(gi([(-1.260 + .040 * k, -.270 - .060 * k), (.060 + .020 * k, -.270 - .060 * k), (.050 + .020 * k, -.302 - .060 * k), (-1.270 + .040 * k, -.302 - .060 * k)]), ro, .005, z, smusso=.001)
    piatta("supermercati", SHRIK, .740, .200, z, 1.140, .150, ro)
    piatta("spesa di tutti", SHRIK, .740, -.050, z, 1.060, .140, bl)
    piatta("i giorni", SHRIK, .740, -.290, z, None, .140, bl)


@insegna("maglie_le_cafe_bis")
def f():
    """Caffè: la torre Eiffel in piedi nella tazzina, col croissant per luna: il bis di Parigi."""
    strada((3.2, 1.9))
    x = -.900
    fe = pittura("ardesia", .03, lucido=.5)
    for s in (-1, 1):
        pannello(gi(riga(curva([(x + s * .300, -.340), (x + s * .150, .020), (x + s * .060, .420), (x + s * .014, .800)], False, 12), .056)), fe, .050, .030 + .001 * s, smusso=.018)
    for y, w in ((-.060, .420), (.240, .260)):
        pannello(rett(w, .050, .01), fe, .070, .026, x=x, y=y, smusso=.016)
    for (a, b) in ((-.330, -.090), (-.030, .210), (.270, .460)):
        wa, wb = [.300 * ((.800 - v) / 1.14) ** 1.5 for v in (a, b)]
        for s in (-1, 1):
            tubo([(x - s * wa, a, .050 + .002 * s), (x + s * wb, b, .050 + .002 * s)], .010, fe, morbido=False)
    tubo([(x, .760, .050), (x, .890, .050)], .012, fe, morbido=False)
    ce = pittura("bianco", 0, lucido=1.)
    sagomato([spostata(ovale(.160, .150, 32), x + .440, -.520), spostata(ovale(.094, .088, 32), x + .430, -.520)[::-1]], .060, ce, .050, .020)
    z = pannello(gi(curva([(x - .440, -.300), (x + .440, -.300), (x + .390, -.620), (x + .200, -.780), (x - .200, -.780), (x - .390, -.620)])), ce, .140, .050, smusso=.054)
    for k, c in enumerate(("blu", "bianco", "carminio")):
        pannello(rett(.120, .200, .004), pittura(c if c != "bianco" else "crema", 0), .008, z - .004, x=x - .120 + .120 * k, y=-.520, smusso=.002)
    pannello(ovale(.580, .044, 44), ce, .130, .040, x=x, y=-.840, smusso=.020)
    figura_("croissant", x - .440, .540, .020, .420, pittura("ocra", .02, lucido=.6), d=.050)
    targa(.720, -.040, 1.400, .880, "blu", "crema", (("Le Cafè Bis", LIMELIGHT, .110, 1.200, .200, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.220, 1.200, .125, "giallo")))


costruisci_tutte()
