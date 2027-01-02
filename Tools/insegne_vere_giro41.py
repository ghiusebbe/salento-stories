"""Le insegne di Galatone, prima parte (quarantunesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("galatone_antiquata")
def f():
    """Libreria: il calamaio e la penna d'oca, che non si scaricano mai."""
    strada((3.2, 1.8))
    x = -.980
    z = pannello(gi(raccorda([(x, -.060), (x + .160, -.060), (x + .380, -.380), (x + .380, -.740), (x - .380, -.740), (x - .380, -.380), (x - .160, -.060), (x, -.060)], .05)), liscio((.10, .16, .30), .05, 1., .02), .130, .012, smusso=.050)
    pannello(rett(.400, .080, .03), metallo("ottone", .2, .1, .1), .150, .012, x=x, y=-.040, smusso=.030)
    ze = pannello(rett(.440, .230, .02), pittura("crema", .08, lucido=.1), .006, z, x=x, y=-.520, smusso=.002)
    piatta("blu notte", CAVEAT, x, -.520, ze, .340, .100, pittura("notte", 0))
    pe = gi(curva([(x + .060, .080), (x + .020, .320), (x + .140, .640), (x + .440, .840), (x + .420, .560), (x + .300, .280), (x + .130, .080)]))
    pannello(pe, pittura("panna", .05, lucido=.1), .020, .090, smusso=.008)
    tubo([(x + .020, -.060, .090), (x + .090, .140, .112), (x + .230, .480, .114), (x + .420, .800, .108)], .012, pittura("ocra", 0))
    for k in range(6):
        u, v = x + .110 + .050 * k, .190 + .095 * k
        segno([(u + .010, v), (u + .060 - .004 * k, v + .080)], .006, pittura("tortora", 0), .110, .0015)
        segno([(u - .010, v + .020), (u - .030, v + .110)], .006, pittura("tortora", 0), .110, .0015)
    zc = pannello(rett(1.760, 1.000, .02), pittura("crema", .16, lucido=.1), .024, .012, x=.580, y=-.060, smusso=.008)
    for s in (-1, 1):
        tornio_x([(0, -.94), (.060, -.94), (.070, -.88), (.070, .88), (.060, .94), (0, .94)], pittura("panna", .10, lucido=.1), .580, -.060 + s * .500, .050, .8)
    piatta("Antiquata", CINZEL, .580, .080, zc, 1.44, .250, pittura("bordeaux", .04), grasso=.005)
    piatta("libri · eventi", CAVEAT, .580, -.260, zc, 1.00, .170, pittura("notte", .02), grasso=.003)


@insegna("galatone_scapriccio")
def f():
    """Ristorante: il bavaglino, che anche ai grandi ogni tanto serve. Il sugo è quello di oggi."""
    strada((3.2, 1.85))
    bi = stoffa("crema")
    a = gi(curva([(-1.000, .480), (-.560, .700), (-.380, .480), (0, .330), (.380, .480), (.560, .700), (1.000, .480), (1.340, .0), (1.260, -.540), (.700, -.800), (0, -.840), (-.700, -.800), (-1.260, -.540), (-1.340, .0)]))
    z = pannello(a, bi, .050, .014, smusso=.018)
    b = largo_(a, -.050)
    sagomato([b, largo_(a, -.085)[::-1]], .006, pittura("carminio", .03, lucido=.1), z, .002)
    for s in (-1, 1):
        tubo([(s * .520, .690, .040), (s * .340, .840, .040), (s * .120, .800, .040), (s * .010, .740, .050)], .024, stoffa("carminio"))
        tubo([(s * .010, .740, .050), (s * .180, .620, .044), (s * .100, .560, .040)], .020, stoffa("carminio"))
    pannello(poligono(24, .044), stoffa("carminio"), .070, .030, y=.740, smusso=.022)
    su = pittura("rosso", .02, lucido=.9)
    pannello(gi(curva([(.820, .420), (.960, .350), (1.080, .380), (1.100, .240), (1.020, .140), (.900, .190), (.780, .130), (.760, .280)])), su, .006, z + .0005, smusso=.002)
    for x, y, q in ((.680, .060, .034), (1.130, .070, .026), (.700, .440, .022), (-.960, -.420, .040), (-.880, -.500, .020)):
        pannello(poligono(20, q), su, .005, z + .0005, x=x, y=y, smusso=.002)
    piatta("Scapriccio", LECKERLI, -.060, -.080, z, 1.90, .390, pittura("bosco", .05))
    piatta("antipasti · primi · dolci", LECKERLI, 0, -.520, z, 1.50, .130, pittura("bordeaux", .03))


@insegna("galatone_la_chiazzetta")
def f():
    """Pizzeria: una chiazza di pomodoro, piccola non proprio. Sul bianco non va più via."""
    strada((3.2, 1.75))
    a = gi(curva([(-1.180, .060), (-1.340, .300), (-1.160, .460), (-.900, .400), (-.700, .620), (-.420, .500), (-.100, .660), (.200, .520), (.520, .700), (.760, .480), (1.060, .540), (1.200, .300), (1.420, .180), (1.240, -.060), (1.320, -.340), (1.060, -.460), (.800, -.420), (.620, -.660), (.400, -.520), (.060, -.640), (-.260, -.500), (-.520, -.700), (-.720, -.480), (-1.020, -.540), (-1.100, -.300), (-1.380, -.220)], True, 7))
    z = pannello(a, pittura("rosso", .04, lucido=1.), .060, .012, smusso=.028)
    for x, y, q in ((-1.420, .600, .060), (-1.260, -.680, .050), (1.380, .580, .070), (.180, .790, .040), (1.420, -.620, .040), (.900, -.700, .060)):
        pannello(poligono(28, q), pittura("rosso", .02, lucido=1.), .040, .012, x=x, y=y, smusso=.018)
    for x, y, g in ((-1.060, .300, 30), (1.060, -.260, -40)):
        for s in (-1, 1):
            pannello(spostata(ovale(.130, .050, 24), x + .09 * s * math.cos(math.radians(g)), y + .09 * s * math.sin(math.radians(g)), g + 30 * s), pittura("bosco", .04, lucido=.5), .016, z - .002 + (.002 if s > 0 else 0), smusso=.007)
    piatta("La Chiazzetta", LILITA, 0, .080, z, 1.90, .320, pittura("panna", .03))
    piatta("pizze · calzoni", LILITA, 0, -.280, z, 1.16, .150, pittura("giallo", .02))


@insegna("galatone_vamos")
def f():
    """Calzature: l'espadrilla con la suola di corda e i nastri, pronta per la fiesta."""
    strada((3.2, 1.6))
    st = stoffa("carminio")
    z = pannello(gi(curva([(-1.360, .100), (-1.380, .480), (-1.240, .640), (-1.060, .540), (-.900, .320), (-.500, .190), (-.060, .300), (.360, .400), (.860, .330), (1.240, .120), (1.380, -.140), (1.360, -.330), (0, -.340), (-1.340, -.330)])), st, .090, .014, smusso=.040)
    co = corda_()
    for k in range(5):
        y = -.370 - .062 * k
        tubo([(-1.400 + .006 * k, y, .070), (0, y - .006, .078), (1.400 - .006 * k, y, .070)], .036, co)
    for k in range(23):
        x = -1.340 + .1218 * k
        tubo([(x, -.290, .092), (x + .030, -.340, .112), (x + .060, -.370, .100)], .010, pittura("crema", 0))
    fi = stoffa("giallo")
    for s in (-1, 1):
        pannello(gi(curva([(.300, .380), (.300 + s * .140, .540), (.300 + s * .320, .500), (.300 + s * .240, .360)])), fi, .040, .090 + (.002 if s > 0 else 0), smusso=.018)
    pannello(poligono(24, .056), fi, .060, .092, x=.300, y=.400, smusso=.026)
    piatta("Vamos", CHANGO, .060, -.010, z, 1.50, .250, pittura("giallo", .04))
    piatta("scarpe · sandali", OSWALD, .060, -.235, z, 1.10, .110, pittura("crema", .02))


@insegna("galatone_ministampe")
def f():
    """Copisteria: la stampante piccola piccola, col foglio lungo lungo."""
    strada((3.2, 1.6))
    x = 1.120
    pl = plastica("crema", .15, .8)
    f1 = gi([(-1.420, -.520), (.960, -.420), (.960, .480), (-1.420, .560)])
    zf = pannello(f1, pittura("bianco", .03, lucido=.1), .014, .060, smusso=.004)
    for k in range(5):
        tubo([(-1.420, .480 - .22 * k, .060), (-1.440, .440 - .22 * k, .066), (-1.420, .400 - .22 * k, .060)], .004, pittura("grigio", 0))
    for s in (-1, 1):
        for k in range(18):
            u = -1.340 + .130 * k
            sagomato([poligono(12, .016)], .0015, pittura("grigio", 0), zf, .0003, u, (.020 + s * (.480 - .030 * (k / 18))) - (0 if s > 0 else -.020))
    pannello(rett(.560, 1.080, .07), pl, .120, .012, x=x, y=.030, smusso=.040)
    pannello(rett(.100, .960, .02), pittura("nero", .02, lucido=.3), .010, .128, x=x - .190, y=.030, smusso=.003)
    LUCI.append(sagomato([poligono(18, .026)], .010, acceso((.2, 1., .3), 1.), .132, .003, x + .130, .420))
    for k, c in enumerate(("carminio", "giallo", "blu")):
        pannello(poligono(20, .036), plastica(c, .1, .9), .014, .130, x=x + .130, y=.280 - .110 * k, smusso=.005)
    piatta("Ministampe", FREDOKA, -.260, .120, zf, 2.00, .290, pittura("bordeaux", .02), peso=700)
    piatta("stampe · fotocopie", FREDOKA, -.260, -.200, zf, 1.50, .150, pittura("blu", .02), peso=600)


costruisci_tutte()
