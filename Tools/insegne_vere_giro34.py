"""Le insegne di Torre San Giovanni, seconda parte (trentaquattresimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("torresangiovanni_salentinissima")
def f():
    """Pelletteria: la borsetta buona, coi manici tondi e la chiusura a scatto."""
    strada((3.2, 1.7))
    cu = vero("lacquered_cherry_wood", .5, tinge=(.50, .20, .07), forza=.3, luce=1.2, lucido=.5)
    ot = metallo("ottone", .15, .1, .1)
    tubo([(-.62, .180, .040), (-.56, .520, .050), (-.30, .740, .050), (0, .790, .050), (.30, .740, .050), (.56, .520, .050), (.62, .180, .040)], .040, cu)
    a = gi(raccorda([(0, -.780), (1.40, -.780), (1.10, .260), (-1.10, .260), (-1.40, -.780), (0, -.780)], .12))
    z = pannello(a, cu, .100, .012, smusso=.036)
    O.cuciti(largo_(a, -.055), pittura("crema", 0), z - .002)
    pannello(rett(2.24, .110, .04), ot, .120, .012, y=.245, smusso=.020)
    for s in (-1, 1):
        pannello(poligono(30, .066), ot, .050, .100, x=s * .060, y=.330, smusso=.028)
        sagomato(sposta(anello(.075, .075, .016, 30), s * .62, .170), .024, ot, .120, .006)
    piatta("Salentinissima", PLAYBALL, 0, -.150, z + .0006, 1.94, .280, pittura("crema", .05), grasso=.005)
    piatta("borse · cinture", LILITA, 0, -.440, z + .0006, 1.20, .120, pittura("giallo", .03))
    piatta("portafogli", LILITA, 0, -.610, z + .0006, None, .110, pittura("giallo", .03))


@insegna("torresangiovanni_diran_1889")
def f():
    """Calzature: il calzascarpe di corno e ottone, come quello del nonno, lungo tre metri."""
    strada((3.2, 1.15))
    a = gi(curva([(-1.42, 0), (-1.30, .340), (-.90, .440), (-.20, .360), (.50, .200), (.96, .120), (.96, -.120), (.50, -.200), (-.20, -.360), (-.90, -.440), (-1.30, -.340)]))
    co = granuloso((.34, .17, .07), (.14, .055, .025), 3, .001, .25)
    z = pannello(a, co, .060, .012, smusso=.030)
    b = largo_(a, -.070)
    sagomato([b, largo_(a, -.082)[::-1]], .0016, metallo("oro", .2, .1, .1), z - .0005, .0003)
    ot = metallo("ottone", .15, .12, .1)
    tornio_x([(.88, 0), (.88, .110), (.94, .130), (1.00, .100), (1.06, .070), (1.14, .066), (1.20, .090), (1.30, .096), (1.38, .070), (1.42, .020), (1.42, 0)], ot, 0, 0, .060, .8)
    piatta("Diràn", YESEVA, -.560, .070, z + .0006, 1.00, .270, pittura("crema", .05))
    piatta("1889", YESEVA, .240, .060, z + .0006, None, .150, pittura("ocra", .03))
    piatta("scarpe · sandali", YESEVA, -.560, -.205, z + .0006, .94, .110, pittura("crema", .03))


@insegna("torresangiovanni_lando")
def f():
    """Abbigliamento: il landò, la carrozza scoperta della gente elegante."""
    strada((3.2, 1.7))
    no, oro_ = pittura("bordeaux", .08, lucido=.7), metallo("oro", .2, .1, .1)
    ne = pittura("nero", .06, lucido=.4)
    for s in (-1, 1):
        pannello(gi(curva([(s * .46, .240), (s * .70, .560), (s * 1.04, .640), (s * 1.28, .430), (s * 1.10, .200)])), ne, .060, .010, smusso=.024)
        for k in range(3):
            tubo([(s * (.60 + .14 * k), .250, .070), (s * (.80 + .12 * k), .560 - .03 * k, .072)], .008, pittura("grigio", 0), morbido=False)
    a = gi(curva([(-1.24, .260), (-1.06, -.060), (-.62, -.260), (0, -.310), (.62, -.260), (1.06, -.060), (1.24, .260), (.52, .220), (.30, .060), (-.30, .060), (-.52, .220)]))
    z = pannello(a, no, .090, .030, smusso=.026)
    sagomato([largo_(a, -.040), largo_(a, -.052)[::-1]], .0016, oro_, z - .001, .0003)
    tubo([(-1.16, -.330, .030), (-.60, -.420, .030), (0, -.360, .030), (.60, -.420, .030), (1.16, -.330, .030)], .022, ne)
    for x, q in ((-.860, .310), (.860, .310)):
        tubo([(x + q * math.cos(2 * math.pi * k / 50), -.480 + q * math.sin(2 * math.pi * k / 50), .140) for k in range(50)], .026, pittura("ocra", .06, lucido=.5), chiuso=True)
        for k in range(12):
            g = 2 * math.pi * k / 12
            tubo([(x + .05 * math.cos(g), -.480 + .05 * math.sin(g), .144), (x + q * math.cos(g), -.480 + q * math.sin(g), .140)], .011, pittura("ocra", .06, lucido=.5), morbido=False)
        pannello(poligono(30, .066), oro_, .040, .130, x=x, y=-.480, smusso=.018)
    piatta("Landò", LIMELIGHT, 0, -.110, z + .0006, .96, .230, pittura("crema", .05))
    sul_muro("moda", LIMELIGHT, 0, -.520, None, .125, pittura("notte", .04))
    sul_muro("donna · uomo", LIMELIGHT, 0, -.700, .86, .120, pittura("notte", .04))


@insegna("torresangiovanni_focaccia_olio")
def f():
    """Rosticceria: la focaccia intera, coi buchi fatti con le dita e l'olio che ci dorme dentro."""
    strada((3.2, 1.35))
    a = gi(raccorda([(0, -.560), (1.42, -.540), (1.40, .550), (-1.42, .560), (-1.40, -.550), (0, -.560)], .12))
    fo = granuloso((.90, .68, .36), (.74, .46, .18), 6, .007, .6)
    z = pannello(a, fo, .080, .012, smusso=.036)
    r = random.Random(15)
    ol = liscio((.74, .52, .06), .04, 1., 0)
    fatti = []
    for _ in range(700):
        x, y = r.uniform(-1.28, 1.28), r.uniform(-.43, .43)
        if (abs(x) < 1.10 and -.330 < y < .290) or any((x - u) ** 2 + (y - v) ** 2 < .024 for u, v in fatti):
            continue
        fatti.append((x, y))
        sagomato([poligono(24, .046), poligono(24, .034)[::-1]], .008, fo, z - .003, .003, x, y)
        sagomato([poligono(24, .036)], .0016, ol, z, .0004, x, y)
        if len(fatti) % 2:
            g = r.uniform(0, 180)
            sagomato([spostata(rett(.100, .014, .006), x + .060, y + .030, g)], .008, pittura("bosco", 0), z, .002)
    piatta("Focaccia & Olio", LILITA, 0, .110, z + .001, 2.06, .270, pittura("bordeaux", .05))
    piatta("pizze · rustici · panzerotti", LILITA, 0, -.200, z + .001, 1.86, .125, pittura("bosco", .03))


@insegna("torresangiovanni_petla_nera")
def f():
    """Ristorante: un ciottolo nero in mezzo a tutti quelli bianchi. Si nota."""
    strada((3.2, 1.5))
    r = random.Random(23)
    bi = [granuloso(c, d, 24, .002, .5) for c, d in (((.88, .86, .80), (.78, .75, .68)), ((.80, .77, .70), (.70, .66, .58)), ((.92, .90, .86), (.82, .80, .75)))]
    n = 26
    for k in range(n):
        g = 2 * math.pi * k / n
        x, y = 1.240 * math.cos(g), .560 * math.sin(g)
        pannello(spostata(ovale(r.uniform(.130, .170), r.uniform(.095, .125), 30, .88), 0, 0, r.uniform(-30, 30)), bi[k % 3], .060, .012 + .005 * (k % 3), x=x, y=y, smusso=.030)
    z = pannello(gi(curva([(-1.17, .0), (-.96, .340), (-.40, .480), (.30, .470), (.92, .380), (1.18, .040), (.98, -.330), (.40, -.480), (-.30, -.470), (-.90, -.370)])), granuloso((.045, .047, .052), (.075, .078, .085), 26, .002, .25), .100, .020, smusso=.044)
    piatta("Pietra Nera", CINZEL, 0, .080, z + .0006, 1.70, .250, pittura("crema", .05), peso=900)
    piatta("cucina salentina", CINZEL, 0, -.200, z + .0006, 1.30, .115, pittura("ocra", .02), peso=900)


@insegna("torresangiovanni_wirry_roger")
def f():
    """Ristorante: la bandiera dei pirati, però sotto al teschio si incrociano forchetta e coltello."""
    strada((3.2, 1.6))
    a = gi([(-1.300 + .0675 * k, .660 + .034 * math.sin(.33 * k)) for k in range(41)][::-1] + [(-1.300 + .0675 * k, -.600 + .034 * math.sin(.33 * k)) for k in range(41)])
    z = pannello(a, stoffa("nero"), .016, .030, smusso=.004)
    tubo([(-1.380, -.760, .040), (-1.380, .760, .040)], .030, vero("wood_table_worn", 1., tinge=(.44, .28, .15)), morbido=False)
    pannello(poligono(24, .046), metallo("ottone", .2), .070, .010, x=-1.380, y=.745, smusso=.026)
    for y in (.560, -.500):
        tubo([(-1.42, y, .050), (-1.380, y, .076), (-1.300, y, .050)], .010, corda_())
    bi = pittura("panna", .08, lucido=.1)
    x = -.800
    y = .130
    pannello(spostata(gi([(-.440, -.020), (.160, -.026), (.440, -.014), (.440, .030), (.160, .040), (-.440, .020)]), x, y - .210, 32), bi, .006, z, smusso=.002)
    pannello(spostata(rett(.700, .036, .01), x, y - .210, -32), bi, .006, z + .004, smusso=.002)
    for d in (-.046, -.015, .016, .047):
        pannello(spostata(rett(.190, .018, .006), x - .360 * math.cos(math.radians(32)) - d * .53, y - .210 + .360 * math.sin(math.radians(32)) - d * .85, -32), bi, .006, z + .004, smusso=.002)
    sagomato([gi(curva([(x - .130, y - .100), (x - .230, y + .060), (x - .200, y + .270), (x, y + .360), (x + .200, y + .270), (x + .230, y + .060), (x + .130, y - .100), (x + .100, y - .230), (x - .100, y - .230)]))], .010, bi, z + .012, .003)
    ne = pittura("nero", 0, lucido=0)
    for s in (-1, 1):
        sagomato([spostata(ovale(.062, .072, 26), x + s * .095, y + .070)], .002, ne, z + .0225, .0003)
        scatola(.008, .080, .002, ne, x + s * .030, y - .190, z + .0225, 0)
    sagomato([gi([(x - .030, y - .070), (x + .030, y - .070), (x, y - .010)])], .002, ne, z + .0225, .0003)
    piatta("Wirry", SANCREEK, .460, .340, z, None, .260, pittura("panna", .05, lucido=0))
    piatta("Roger", SANCREEK, .460, .010, z, None, .260, pittura("panna", .05, lucido=0))
    piatta("cucina salentina", SANCREEK, .460, -.330, z, 1.26, .130, pittura("giallo", .03, lucido=0))


@insegna("torresangiovanni_teadro")
def f():
    """Caffè: la prima fila del teatro, vista da dietro: le poltrone rosse, e una col cappello."""
    strada((3.2, 1.6))
    ve = stoffa("carminio")
    oro_ = metallo("oro", .2, .12, .1)
    pannello(poligono(40, .150), pittura("cacao", .02, lucido=.3), .070, .010, x=.590, y=.500, smusso=.034)
    pannello(rett(.520, .050, .02), pittura("nero", .05), .090, .010, x=.590, y=.585, smusso=.016)
    pannello(rett(.300, .170, .03), pittura("nero", .05), .080, .010, x=.590, y=.660, smusso=.018)
    for k in range(5):
        x = -1.180 + .590 * k
        pannello(gi([(x - .260, -.120), (x + .260, -.120)] + [(x + .260 * math.cos(math.radians(g)), .280 + .200 * math.sin(math.radians(g))) for g in range(0, 181, 8)]), ve, .080, .030, smusso=.030)
        tubo([(x - .215, -.060, .112), (x - .215, .280, .112)] + [(x + .215 * math.cos(math.radians(g)), .280 + .150 * math.sin(math.radians(g)), .112) for g in range(170, 0, -10)] + [(x + .215, .280, .112), (x + .215, -.060, .112)], .009, oro_)
        pannello(poligono(28, .060), oro_, .006, .110, x=x, y=.300, smusso=.002)
        piatta(str(k + 1), YESEVA, x, .300, .116, None, .060, pittura("nero", 0))
    z = pannello(rett(2.88, .600, .03), pittura("notte", .14, lucido=.4), .110, .020, y=-.420, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.012)
    piatta("Teatro", LIMELIGHT, -.560, -.420, z, 1.44, .300, pittura("crema", .05))
    piatta("cucina", LIMELIGHT, .760, -.330, z, None, .125, pittura("ocra", .03))
    piatta("salentina", LIMELIGHT, .760, -.510, z, None, .125, pittura("ocra", .03))


@insegna("torresangiovanni_spagheddi_espress")
def f():
    """Ristorante: il pacco di spaghetti sciolto, tenuto insieme dalla fascetta del corriere espresso."""
    strada((3.2, 1.35))
    r = random.Random(31)
    pa = [liscio(c, .35, .5, .02) for c in ((.90, .68, .26), (.84, .60, .20), (.94, .74, .34))]
    for k in range(40):
        y = -.370 + .740 * k / 39
        d = r.uniform(-.060, .060)
        tubo([(-1.380 + d, y * 1.28 + r.uniform(-.01, .01), .030 + .006 * (k % 4)), (-.60, y, .046 + .006 * (k % 3)), (.60, y, .046 + .006 * (k % 3)), (1.380 + d, y * 1.28 + r.uniform(-.01, .01), .030 + .006 * (k % 4))], .012, pa[k % 3], morbido=False)
    z = pannello(rett(1.84, .920, .04), pittura("rosso", .08, lucido=.5), .050, .040, smusso=.018)
    for s in (-1, 1):
        ritaglia([spostata(rett(1.84, .060), 0, s * .400)], rett(1.84, .920, .04), pittura("panna", .05), z, .0010, -.018)
    piatta("Spaghetti", LOBSTER, 0, .170, z, 1.30, .260, pittura("panna", .05))
    piatta("Espress", BANGERS, 0, -.110, z, 1.10, .210, pittura("giallo", .05))
    piatta("cucina salentina", LILITA, 0, -.300, z, 1.06, .095, pittura("panna", .02))


@insegna("torresangiovanni_blum_food_bir")
def f():
    """Ristorante: il boccale della birra, e dentro i tulipani. È sbocciato."""
    strada((3.2, 1.7))
    ve = pittura("bosco", .06, lucido=.3)
    x = -.980
    for k, (dx, y, c, g) in enumerate(((-.270, .420, "carminio", 14), (.0, .560, "giallo", 0), (.270, .430, "fucsia", -14))):
        tubo([(x + dx * .4, .10, .030), (x + dx * .8, y - .12, .030)], .016, ve)
        pannello(gi(spostata(curva([(-.02, -.02), (.16, .06), (.10, .24), (.05, .30), (.02, .20), (.0, .06)]), x + dx * .5, .120, g * 1.6 + (20 if dx < 0 else -20))), ve, .014, .020, smusso=.005)
        t = [(0, -.130), (.110, -.080), (.130, .050), (.110, .170), (.055, .080), (0, .185), (-.055, .080), (-.110, .170), (-.130, .050), (-.110, -.080)]
        pannello(gi(raccorda([spostata([p], x + dx, y, g)[0] for p in t + t[:1]], .02)), pittura(c, .05, lucido=.5), .050, .030 + .004 * k, smusso=.018)
    gl = liscio((.78, .86, .88), .05, 1., 0)
    sagomato([spostata(rett(.300, .460, .12), x - .400, -.300), spostata(rett(.170, .320, .07), x - .400, -.300)[::-1]], .050, gl, .030, .018)
    b = rett(.700, .860, .05)
    z = pannello(b, gl, .090, .014, x=x, y=-.300, smusso=.026)
    ritaglia([spostata(rett(.60, .62, .03), x, -.390)], spostata(b, x, -.300), liscio((.88, .52, .07), .06, 1., 0), z, .0016, -.020)
    for d in (-.190, 0, .190):
        scatola(.012, .560, .0032, pittura("giallo", 0, lucido=.6), x + d, -.390, z, 0)
    pannello(fusa(*[spostata(poligono(24, .085), x - .300 + .100 * k, .100 + .016 * (k % 2)) for k in range(7)], tondo=.01), pittura("panna", 0, lucido=.2), .100, .020, smusso=.030)
    zp = pannello(rett(1.84, .940, .05), pittura("bosco", .14, lucido=.4), .034, .010, x=.500, y=-.060, filo=pittura("giallo", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Blum", PAYTONE, .500, .180, zp, None, .260, pittura("crema", .05))
    piatta("Food & Bir", PAYTONE, .500, -.120, zp, 1.40, .230, pittura("giallo", .05))
    piatta("cucina salentina", PAYTONE, .500, -.380, zp, 1.20, .110, pittura("crema", .03))


@insegna("torresangiovanni_santa_scura")
def f():
    """Enoteca: un fiammifero acceso nel buio, giusto per leggere l'etichetta."""
    strada((3.2, 1.4), alone=.16)
    z = pannello(rett(2.88, 1.20, .03), pittura("nero", .10, lucido=.3), .034, .010, smusso=.008)
    le = vero("oak_veneer_01", .4, tinge=(.90, .72, .46), luce=1.4)
    pannello(rett(1.90, .066, .006), le, .040, z, x=.240, y=-.380, smusso=.008)
    sagomato([gi(curva([(-.60, -.380 - .036), (-.74, -.380 - .060), (-.84, -.380), (-.74, -.380 + .060), (-.60, -.380 + .036)]))], .046, pittura("carminio", .03, lucido=.1), z, .016)
    LUCI.append(sagomato([gi(curva([(-.960, -.360), (-1.060, -.140), (-1.000, .100), (-.900, .340), (-.800, .060), (-.700, -.120), (-.720, -.340), (-.840, -.420)]))], .010, acceso((1., .36, .05), .9), z + .016, .003))
    LUCI.append(sagomato([gi(curva([(-.900, -.330), (-.950, -.180), (-.880, .060), (-.800, -.160), (-.790, -.320), (-.840, -.370)]))], .008, acceso((1., .78, .30), 1.1), z + .030, .003))
    piatta("Santa Scura", BERK, .380, .220, z, 1.80, .330, pittura("crema", .05))
    piatta("vini · taglieri", BERK, .380, -.120, z, 1.16, .145, pittura("ocra", .03))


@insegna("torresangiovanni_estro_3_0")
def f():
    """Ristorante: l'aggiornamento della ricetta, fermo al novantanove per cento da stamattina."""
    strada((3.2, 1.5))
    gr = pittura((.60, .59, .56), .08, lucido=.2)
    z = pannello(rett(2.86, 1.30, .01), gr, .050, .010, smusso=.010)
    zt = pannello(rett(2.74, .230, .004), pittura("blu", .08, lucido=.3), .004, z, y=.500, smusso=.0006)
    piatta("aggiornamento della ricetta", PIXEL, -.260, .500, zt, 2.00, .090, pittura("panna", 0))
    zz = pannello(rett(.150, .150, .004), gr, .010, zt, x=1.250, y=.500, smusso=.005)
    piatta("x", PIXEL, 1.250, .500, zz, None, .066, pittura("nero", 0))
    piatta("Estrò 3.0", AUDIO, 0, .190, z, 1.90, .270, pittura("bordeaux", .04))
    pannello(rett(2.50, .210, .004), pittura("nero", 0, lucido=0), .003, z, y=-.140, smusso=.0005)
    pannello(rett(2.47, .180, .002), pittura("bianco", 0, lucido=.1), .004, z, y=-.140, smusso=.0005)
    for k in range(19):
        scatola(.104, .140, .0030, pittura("verde", 0), -1.155 + .1215 * k, -.140, z + .004, .0004)
    piatta("99%", PIXEL, 1.140, -.140, z + .004, None, .064, pittura("nero", 0))
    zb = pannello(rett(1.60, .220, .01), gr, .016, z, y=-.440, smusso=.008)
    piatta("cucina di casa", PIXEL, 0, -.440, zb, 1.30, .090, pittura("notte", 0))


@insegna("torresangiovanni_luna_storta")
def f():
    """Ristorante: la luna s'è svegliata storta, con la papalina in testa. Meglio portarle un primo."""
    strada((3.2, 1.6), alone=.05)
    x, y = -.860, -.080
    e = [(x + .600 * math.cos(math.radians(g)), y + .600 * math.sin(math.radians(g))) for g in range(50, 311, 6)]
    i = [(x + .270 + .480 * math.cos(math.radians(g)), y + .010 + .480 * math.sin(math.radians(g))) for g in range(283, 76, -6)]
    a = gi(spostata([(u - x, v - y) for u, v in e + i], x, y, 16))
    z = pannello(a, pittura("giallo", .07, lucido=.4), .070, .012, smusso=.022)
    ne = pittura("notte", 0)
    sagomato([gi(riga([(-1.300, .120), (-1.120, .060)], .024))], .003, ne, z, .0004)
    sagomato([poligono(18, .030)], .003, ne, z, .0004, -1.190, .010)
    sagomato([gi(riga(curva([(-1.200, -.290), (-1.110, -.240), (-1.020, -.290)], False, 6), .022))], .003, ne, z, .0004)
    pannello(gi(curva([(-1.340, .300), (-1.250, .560), (-.980, .720), (-.640, .690), (-.380, .480), (-.560, .540), (-.760, .500), (-.900, .420), (-1.000, .420)])), stoffa("carminio"), .060, .040, smusso=.024)
    pannello(spostata(rett(.560, .110, .05), -1.090, .380, 20), stoffa("panna"), .080, .036, smusso=.030)
    pannello(poligono(30, .075), stoffa("panna"), .070, .040, x=-.350, y=.440, smusso=.032)
    zp = pannello(rett(1.80, .720, .05), pittura("notte", .14, lucido=.4), .034, .010, x=.520, y=-.110, filo=pittura("giallo", .05), dentro=.032, spesso=.012, smusso=.008)
    piatta("Luna Storta", LECKERLI, .520, -.010, zp, 1.50, .260, pittura("crema", .05), gradi=-2)
    piatta("ciceri e tria · orecchiette", LECKERLI, .520, -.310, zp, 1.44, .115, pittura("giallo", .03))


@insegna("torresangiovanni_le_voglie_del_gusto")
def f():
    """Ristorante: la fragola, che è la voglia che hanno tutti da qualche parte."""
    strada((3.2, 1.55))
    a = gi(curva([(-1.16, .220), (-.90, .430), (-.40, .470), (0, .410), (.40, .470), (.90, .430), (1.16, .220), (1.04, -.160), (.60, -.520), (0, -.720), (-.60, -.520), (-1.04, -.160)]))
    z = pannello(a, liscio(col("rosso"), .16, .9, .03), .090, .012, smusso=.046)
    b = largo_(a, -.080)
    se = pittura("giallo", 0, lucido=.5)
    for j in range(8):
        for k in range(12):
            x, y = -1.10 + .200 * k + (.100 if j % 2 else 0), .360 - .135 * j
            if O.nel_pieno(x, y, [b]) and not (abs(x) < .90 and -.370 < y < .330):
                sagomato([spostata(goccia(0, 0, .060, .034, 90), x, y)], .006, se, z - .001, .002)
    fo = pittura("bosco", .07, lucido=.4)
    for k, (x, g) in enumerate(((-.560, 200), (-.300, 222), (.300, 318), (.560, 340), (0, 270), (-.160, 130), (.160, 50))):
        l = .360 if k < 5 else .200
        pannello(gi(spostata(curva([(0, .070), (l * .5, .100), (l, 0), (l * .5, -.100), (0, -.070)]), x * .5, .500, g)) if k != 4 else gi(spostata(curva([(0, .060), (.10, .080), (.170, 0), (.10, -.080), (0, -.060)]), 0, .500, g)), fo, .020, .090 + .004 * k, smusso=.008)
    tubo([(0, .500, .100), (.03, .640, .100), (.10, .750, .090)], .030, fo)
    piatta("Le Voglie", LOBSTER, 0, .140, z + .001, 1.28, .240, pittura("panna", .05))
    piatta("del Gusto", LOBSTER, 0, -.110, z + .001, 1.20, .220, pittura("panna", .05))
    piatta("cucina di casa", LOBSTER, 0, -.330, z + .001, .92, .110, pittura("giallo", .03))


@insegna("torresangiovanni_panino_tipico")
def f():
    """Paninoteca: la carta d'identità del panino. Segni particolari: molti."""
    strada((3.2, 1.55))
    z = pannello(rett(2.86, 1.36, .07), pittura("sabbia", .08, lucido=.3), .018, .010, smusso=.004)
    zt = pannello(rett(2.66, .180, .02), pittura("petrolio", .06), .0012, z, y=.520, smusso=.0003)
    piatta("paninoteca · documento di riconoscimento", JOSEFINO, 0, .520, zt, 2.40, .082, pittura("crema", 0), peso=700)
    zf = pannello(rett(.780, .860, .01), pittura("celeste", .04, lucido=.5), .003, z, x=-.900, y=-.060, smusso=.0006)
    sagomato([rett(.800, .880, .01), rett(.770, .850, .006)[::-1]], .0044, pittura("bianco", 0), z, .0006, -.900, -.060)
    x, y = -.900, -.060
    pa = granuloso((.84, .58, .28), (.68, .40, .14), 8, .003, .6)
    pannello(gi([(x - .290, y + .060)] + [(x + .300 * math.cos(math.radians(g)), y + .060 + .230 * math.sin(math.radians(g))) for g in range(180, -1, -10)]), pa, .030, zf, smusso=.014)
    pannello(gi(curva([(x - .32, y + .05), (x - .16, y - .01), (x, y + .03), (x + .16, y - .01), (x + .32, y + .05), (x, y + .09)])), pittura("verde", .04), .034, zf, smusso=.008)
    pannello(rett(.620, .070, .03), pittura("rosso", .04, lucido=.6), .032, zf, x=x, y=y - .030, smusso=.010)
    pannello(rett(.600, .100, .045), granuloso((.30, .13, .06), (.20, .08, .035), 24, .004, .8), .036, zf, x=x, y=y - .110, smusso=.014)
    pannello(rett(.580, .130, .05), pa, .030, zf, x=x, y=y - .225, smusso=.014)
    for s in (-1, 1):
        sagomato([poligono(16, .022)], .004, pittura("nero", 0), zf + .030, .001, x + s * .090, y + .190)
    sagomato([gi(riga(curva([(x - .07, y + .125), (x, y + .095), (x + .07, y + .125)], False, 6), .014))], .003, pittura("nero", 0), zf + .030, .0004)
    ne, et = pittura("notte", 0, lucido=0), pittura("petrolio", 0, lucido=0)
    for yy, e, t, h in ((.290, "nome", "Panino", .190), (-.020, "cognome", "Tipico", .190)):
        piatta(e, JOSEFINO, -.420, yy + .030, z, None, .050, et, ancora="s", peso=700)
        piatta(t, ALFA, .060, yy, z, None, h, pittura("bordeaux", .03, lucido=0), ancora="s")
        scatola(1.700, .006, .0008, et, .480, yy - .145, z, 0)
    piatta("professione", JOSEFINO, -.420, -.260, z, None, .060, et, ancora="s", peso=700)
    piatta("hamburger · panini", ALFA, .060, -.260, z, 1.10, .105, ne, ancora="s")
    piatta("segni particolari", JOSEFINO, -.420, -.440, z, .44, .060, et, ancora="s", peso=700)
    piatta("è più buono", CAVEAT, .100, -.440, z, None, .130, pittura("blu", 0, lucido=0), ancora="s")
    pannello(poligono(40, .140), pittura("carminio", .1, lucido=0), .0010, z, x=1.200, y=-.480, smusso=.0002)
    figura_("wheat", 1.200, -.480, z + .001, .130, pittura("sabbia", 0))


@insegna("torresangiovanni_minimus")
def f():
    """Abbigliamento: la gruccia è grande, la maglietta no. Taglia unica: minima."""
    strada((3.2, 1.5))
    le = vero("oak_veneer_01", .7, tinge=(.84, .62, .36), luce=1.3)
    tubo([(0, .420, .040), (0, .520, .040), (.090, .580, .040), (.100, .680, .040), (.010, .725, .040), (-.080, .670, .040)], .018, metallo("acciaio", .15, .1, .1))
    pannello(gi(curva([(-1.43, -.040), (-1.38, .060), (-.60, .330), (0, .440), (.60, .330), (1.38, .060), (1.43, -.040), (1.34, -.060), (.56, .190), (0, .290), (-.56, .190), (-1.34, -.060)])), le, .060, .020, smusso=.026)
    tubo([(-1.30, -.040, .050), (1.30, -.040, .050)], .020, le, morbido=False)
    m = [(-.080, .200), (-.170, .160), (-.250, .020), (-.170, -.030), (-.140, .020), (-.140, -.220), (.140, -.220), (.140, .020), (.170, -.030), (.250, .020), (.170, .160), (.080, .200), (.0, .165)]
    sagomato([gi(raccorda([(x, y - .220 - .010) for x, y in m + m[:1]], .012))], .020, stoffa("carminio"), .068, .006)
    figura_("hearts", 0, -.290, .088, .110, pittura("panna", 0))
    for s, t in ((-1, "MINI"), (1, "MUS")):
        sul_muro(t, LIMELIGHT, s * .800, -.290, .96 if s < 0 else .80, .290, pittura("petrolio", .05))
    sul_muro("moda · accessori", LIMELIGHT, 0, -.620, 1.50, .130, pittura("bordeaux", .04))


@insegna("torresangiovanni_terzano_club")
def f():
    """Bar: il jukebox coi tubi accesi. Il terzo disco lo offre la casa."""
    strada((3.2, 1.75), alone=.12)
    x = -.900
    def ar(w, h, y0): return gi([(x - w, y0), (x + w, y0)] + [(x + w * math.cos(math.radians(g)), y0 + h + w * .92 * math.sin(math.radians(g))) for g in range(0, 181, 6)])
    le = vero("lacquered_cherry_wood", .7, tinge=(.46, .14, .06), forza=.5, luce=1.3, lucido=.7)
    pannello(ar(.520, 1.120, -.790), le, .080, .010, smusso=.026)
    for q, c in ((.440, (1., .22, .05)), (.370, (1., .62, .12))):
        LUCI.append(tubo([(x - q, -.740, .098), (x - q, .330, .098)] + [(x + q * math.cos(math.radians(g)), .330 + q * .92 * math.sin(math.radians(g)), .098) for g in range(174, 0, -6)] + [(x + q, .330, .098), (x + q, -.740, .098)], .022, acceso(c, .95)))
    z = pannello(ar(.300, .440, -.110), pittura("crema", .06, lucido=.5), .010, .088, smusso=.003)
    pannello(poligono(60, .225), liscio((.03, .03, .035), .2, .8, 0), .008, z, x=x, y=.310, smusso=.003)
    sagomato([poligono(40, .080)], .002, pittura("carminio", 0), z + .008, .0003, x, .310)
    sagomato([poligono(16, .014)], .002, pittura("crema", 0), z + .010, .0003, x, .310)
    for j in range(2):
        for k in range(6):
            pannello(rett(.070, .050, .008), plastica("carminio" if (j + k) % 2 else "panna", .2, .7), .014, z - .004, x=x - .230 + .092 * k, y=-.030 + .070 * j, smusso=.005)
    for k in range(7):
        pannello(rett(.052, .480, .02), metallo("ottone", .15, .1, .1), .030, .086, x=x - .240 + .080 * k, y=-.440, smusso=.012)
    zp = pannello(rett(1.84, .920, .05), pittura("notte", .12, lucido=.5), .034, .010, x=.500, y=-.060, filo=pittura("fucsia", .05), dentro=.034, spesso=.013, smusso=.008)
    piatta("Terzano", LIMELIGHT, .520, .170, zp, 1.44, .270, pittura("crema", .05))
    piatta("Club", LIMELIGHT, .520, -.130, zp, None, .220, pittura("fucsia", .05))
    piatta("aperitivi · musica", LIMELIGHT, .520, -.380, zp, 1.20, .110, pittura("crema", .03))


@insegna("torresangiovanni_adliana")
def f():
    """Supermercato: la retina delle arance, coricata, con l'etichetta in testa."""
    strada((3.2, 1.35))
    ar = [granuloso(c, d, 60, .003, .45) for c, d in (((.96, .48, .05), (.88, .38, .03)), ((.98, .56, .09), (.90, .44, .04)))]
    r = random.Random(13)
    p = []
    for k in range(7):
        x = -.560 + .300 * k
        for j, y in enumerate((-.300, 0, .300)):
            xx = x + (.150 if j == 1 else 0)
            if xx < 1.30:
                p.append((xx, y))
    for k, (x, y) in enumerate(p):
        pannello(poligono(40, .190), ar[k % 2], .100, .012 + .006 * (k % 3), x=x + r.uniform(-.012, .012), y=y + r.uniform(-.012, .012), smusso=.060)
    re = pittura("carminio", 0, lucido=.3)
    def bordo(x): return .150 + .360 * min(1, max(0, (x + 1.00) / .36)) if x < 1.10 else .510 - .36 * ((x - 1.10) / .30) ** 2
    for d in (-1, 1):
        for k in range(20):
            x0 = -1.60 + .160 * k
            l = []
            for j in range(21):
                t = j / 20
                x = x0 + .90 * t
                y = d * (-.52 + 1.04 * t)
                if -.90 < x < 1.38 and abs(y) < bordo(x):
                    l.append((x, y, .126 if -.64 < x < 1.28 else .060))
            if len(l) > 2:
                tubo(l, .007, re, morbido=False)
    pannello(gi([(-1.00, -.110), (-.80, -.240), (-.80, .240), (-1.00, .110)]), re, .030, .012, smusso=.010)
    z = pannello(rett(.460, 1.000, .03), pittura("verde", .06, lucido=.5), .040, .020, x=-1.200, smusso=.012)
    figura_("fruit-tree", -1.200, .180, z, .330, pittura("panna", .0))
    piatta("2 kg", LILITA, -1.200, -.290, z, None, .120, pittura("giallo", 0))
    zp = pannello(rett(1.80, .560, .05), pittura("panna", .08, lucido=.3), .020, .134, x=.300, filo=pittura("verde", .04), dentro=.028, spesso=.011, smusso=.005)
    piatta("Adliana", LILITA, .300, .070, zp, 1.30, .250, pittura("bosco", .05))
    piatta("spesa di tutti i giorni", LILITA, .300, -.170, zp, 1.40, .110, pittura("carminio", .03))


@insegna("torresangiovanni_sogno_di_giovedi")
def f():
    """Abbigliamento: la mascherina per dormire, di raso, con le ciglia chiuse. Fino a venerdì."""
    strada((3.2, 1.4))
    el = stoffa("nero")
    for s in (-1, 1):
        pannello(gi([(s * 1.10, .060), (s * 1.44, .110), (s * 1.44, .250), (s * 1.10, .260)]), el, .020, .010, smusso=.006)
    a = gi(curva([(-1.24, .160), (-1.10, .480), (-.56, .580), (0, .540), (.56, .580), (1.10, .480), (1.24, .160), (1.06, -.300), (.62, -.500), (.28, -.400), (0, -.180), (-.28, -.400), (-.62, -.500), (-1.06, -.300)]))
    z = pannello(a, liscio(col("viola"), .32, .6, .04), .070, .014, smusso=.040)
    sagomato([largo_(a, -.050), largo_(a, -.064)[::-1]], .0024, pittura("lilla", 0), z - .003, .0004)
    for s in (-1, 1):
        x0 = s * .620
        ar_ = [(x0 + .230 * math.cos(math.radians(g)), -.130 + .120 * math.sin(math.radians(g))) for g in range(200, 341, 10)]
        sagomato([gi(riga(ar_, .020))], .004, pittura("crema", 0), z, .0006)
        for g in (215, 242, 270, 298, 325):
            c, n = math.cos(math.radians(g)), math.sin(math.radians(g))
            sagomato([gi(riga([(x0 + .230 * c, -.130 + .120 * n), (x0 + .300 * c, -.130 + .205 * n)], .014))], .004, pittura("crema", 0), z, .0006)
    piatta("Sogno di Giovedì", LOBSTER, 0, .290, z + .0005, 1.84, .230, pittura("crema", .05))
    piatta("abiti · maglie · jeans", LOBSTER, 0, .060, z + .0005, 1.40, .120, pittura("giallo", .03))


@insegna("torresangiovanni_cul_garden")
def f():
    """Ristorante: la fioriera di legno con l'orto dentro: il cactus, il basilico, i pomodori e il girasole."""
    strada((3.2, 1.7))
    ve = [pittura(c, .06, lucido=.3) for c in ("verde", "bosco", "salvia")]
    for dx, y, w, h in ((-1.10, .260, .220, .620), (-1.27, .330, .100, .230), (-.93, .400, .100, .230)):
        pannello(rett(w, h, w / 2 - .001), ve[1], .070, .014, x=dx, y=y, smusso=.032)
    for dx, y in ((-1.10, .0), (-1.10, .18), (-1.10, .36), (-1.16, .27), (-1.04, .09), (-1.04, .45)):
        figura_("daisy", dx, y + .06, .083, .030, pittura("panna", 0))
    for s, y in ((-1, .145), (1, .215)):
        pannello(rett(.130, .070, .030), ve[1], .050, .014, x=-1.10 + s * .135, y=y + .04, smusso=.020)
    r = random.Random(20)
    for k in range(17):
        x, y = -.380 + .290 * math.cos(2.4 * k) * (k / 17) ** .5, .230 + .250 * math.sin(2.4 * k) * (k / 17) ** .5
        pannello(gi(spostata(curva([(-.10, 0), (-.03, .055), (.05, .045), (.10, 0), (.05, -.045), (-.03, -.055)]), x, y, r.uniform(0, 180))), ve[k % 2], .014, .014 + .005 * (k % 5), smusso=.005)
    tubo([(-.38, -.10, .012), (-.38, .20, .012)], .014, ve[1], morbido=False)
    tubo([(.36, -.10, .020), (.36, .700, .020)], .012, vero("oak_veneer_01", .5), morbido=False)
    for k, (x, y) in enumerate(((.25, .500), (.47, .400), (.24, .260), (.46, .140), (.38, .620))):
        tubo([(.36, y + .05, .030), ((.36 + x) / 2, y + .08, .034), (x, y, .034)], .007, ve[1])
        pannello(poligono(28, .078), pittura("rosso", .03, lucido=.9), .056, .024, x=x, y=y - .050, smusso=.026)
        pannello(spostata(ovale(.100, .034, 20), .36 + (.10 if k % 2 == 0 else -.10), y + .11, 24 if k % 2 == 0 else 156), ve[k % 2], .012, .020, smusso=.004)
    tubo([(1.06, -.10, .020), (1.08, .300, .020)], .020, ve[1])
    for s in (-1, 1):
        pannello(spostata(ovale(.130, .050, 24), 1.06 + s * .120, .080 + .04 * s, s * 24), ve[0], .014, .020, smusso=.005)
    for k in range(14):
        g = 360 * k / 14
        pannello(spostata(goccia(0, 0, .170, .080, 0), 1.080 + .120 * math.cos(math.radians(g)), .440 + .120 * math.sin(math.radians(g)), g), pittura("giallo", .04), .016, .030 + .004 * (k % 2), smusso=.005)
    pannello(poligono(36, .135), granuloso((.26, .13, .05), (.16, .07, .03), 50, .005, .9), .040, .036, x=1.080, y=.440, smusso=.014)
    le = vero("wood_table_worn", 1., tinge=(.52, .34, .19), forza=.7, luce=1.3)
    for j in range(3):
        pannello(rett(2.86, .222, .01), le, .100, .012, y=-.190 - .228 * j, smusso=.012)
    zp = pannello(rett(2.20, .540, .04), pittura("crema", .12, legno=True), .018, .110, y=-.420, filo=pittura("bosco", .04), dentro=.028, spesso=.011, smusso=.005)
    piatta("Cul Garden", LILITA, 0, -.350, zp, 1.60, .240, pittura("bosco", .05))
    piatta("ciceri e tria · orecchiette", LILITA, 0, -.585, zp, 1.60, .110, pittura("carminio", .03))


@insegna("torresangiovanni_fablizio_napoli")
def f():
    """Pasticceria: la sfogliatella riccia, sfoglia per sfoglia, in onore del cognome."""
    strada((3.2, 1.55))
    r = random.Random(1)
    cr = [granuloso(c, d, 16, .004, .55) for c, d in (((.90, .64, .30), (.74, .44, .15)), ((.82, .54, .22), (.64, .35, .10)))]
    n = 11
    for k in range(n):
        t = k / (n - 1)
        x = -1.400 + .100 * k
        h = .620 * math.sin(math.radians(28 + 62 * t))
        b = gi(curva([(x, 0), (x + .10, h * .72), (x + .34, h), (x + .80, h * .96), (x + 1.10, h * .5), (x + 1.10, -h * .5), (x + .80, -h * .96), (x + .34, -h), (x + .10, -h * .72)]))
        pannello(b, cr[k % 2], .030, .012 + .009 * k, smusso=.012)
    z = pannello(gi(curva([(-.34, .0), (-.24, .440), (.10, .600), (.80, .600), (1.24, .440), (1.43, .0), (1.24, -.440), (.80, -.600), (.10, -.600), (-.24, -.440)])), pittura("panna", .08, lucido=.5), .030, .118, smusso=.010, filo=pittura("bordeaux", .04), dentro=.036, spesso=.012)
    for _ in range(60):
        x, y = r.uniform(-1.30, -.42), r.uniform(-.40, .40)
        if abs(y) < .24 + .22 * (x + 1.3):
            sagomato([poligono(6, r.uniform(.006, .014))], .004, pittura("bianco", 0, lucido=0), .050 + .09 * (x + 1.30) + .030, .001, x, y)
    piatta("Fablizio", LOBSTER, .560, .220, z, 1.20, .230, pittura("bordeaux", .05))
    piatta("Napoli", LOBSTER, .560, -.060, z, None, .250, pittura("bordeaux", .05))
    piatta("pasticciotti", LOBSTER, .560, -.285, z, None, .115, pittura("petrolio", .03))
    piatta("dolci salentini", LOBSTER, .560, -.440, z, None, .105, pittura("petrolio", .03))


@insegna("torresangiovanni_il_rione")
def f():
    """Pizzeria: le case del rione, tutte storte e tutte di un colore, appoggiate l'una all'altra."""
    strada((3.2, 1.1), alone=.06)
    x = -1.430
    for k, (w, h, c) in enumerate(((.380, .50, "ocra"), (.340, .62, "rosa"), (.420, .46, "celeste"), (.360, .66, "panna"), (.400, .54, "mattone"), (.340, .64, "menta"), (.380, .48, "giallo"), (.240, .58, "lilla"))):
        d = .012 * (-1) ** k
        z = pannello(gi([(x, -.140), (x + w, -.140), (x + w + d, -.140 + h), (x + d, -.140 + h)]), pittura(c, .16, lucido=.05), .040 + .010 * (k % 2), .010, smusso=.006)
        pannello(rett(w + .030, .034, .006), pittura("mattone" if c != "mattone" else "panna", .1), .060, .010, x=x + w / 2 + d, y=-.140 + h, smusso=.008)
        nn = 2 if w > .30 else 1
        for j in range(nn):
            for y in (.060, .260):
                if y + .10 < -.140 + h:
                    xx = x + w * (j + 1) / (nn + 1) + d * .5
                    if (j + k + int(y > .1)) % 3 == 0:
                        LUCI.append(sagomato([rett(.076, .110, .006)], .002, acceso((1., .68, .26), .8), z, .0004, xx, y))
                    else:
                        sagomato([rett(.076, .110, .006)], .002, pittura("notte", 0, lucido=.6), z, .0004, xx, y)
        x += w
    z = pannello(rett(2.86, .400, .03), pittura("bordeaux", .14, legno=True), .080, .012, y=-.290, filo=pittura("ocra", .05), dentro=.024, spesso=.011, smusso=.010)
    piatta("Il Rione", BERK, -.560, -.285, z, 1.34, .240, pittura("crema", .05))
    piatta("pizze · calzoni", BERK, .720, -.290, z, 1.06, .130, pittura("giallo", .03))


@insegna("torresangiovanni_nicolino")
def f():
    """Pizzeria: il berrettino a spicchi con l'elica. Gli spicchi, a guardarli, sono di pizza."""
    strada((3.2, 1.7))
    cu = [(1.000 * math.cos(math.radians(g)), .700 * math.sin(math.radians(g)) - .100) for g in range(0, 181, 4)]
    c = gi(cu)
    z = pannello(c, stoffa("giallo"), .080, .012, smusso=.044)
    for k, t in enumerate(("carminio", "giallo", "bosco", "giallo", "carminio")):
        if t != "giallo":
            a0, a1 = -1.0 + .4 * k, -.6 + .4 * k
            p = [(a0 * math.cos(math.radians(g)), .700 * math.sin(math.radians(g)) - .100) for g in range(0, 90, 6)] + [(0, .600)] + [(a1 * math.cos(math.radians(g)), .700 * math.sin(math.radians(g)) - .100) for g in range(84, -1, -6)]
            ritaglia([gi(p)], c, stoffa(t), z, .0016, -.040)
    for x, y in ((-.620, .090), (-.360, .330), (.0, .120), (.0, .400), (.620, .090), (.360, .330)):
        sagomato([poligono(24, .062)], .0030, pittura("mattone" if abs(x) < .5 and x else "carminio", .03, lucido=.5), z + .0016, .0008, x, y)
    ac = metallo("acciaio", .15, .1, .1)
    tubo([(0, .590, .050), (0, .710, .050)], .018, ac, morbido=False)
    for s in (-1, 1):
        pannello(gi(curva([(0, .720), (s * .16, .790), (s * .42, .800), (s * .52, .740), (s * .42, .690), (s * .16, .690)])), plastica("rosso" if s < 0 else "blu", .15, .8), .016, .044, smusso=.006)
    pannello(poligono(24, .040), plastica("giallo", .15, .8), .050, .030, y=.735, smusso=.016)
    zp = pannello(gi(raccorda([(0, -.740), (1.36, -.740), (1.43, -.400), (1.30, -.100), (-1.30, -.100), (-1.43, -.400), (-1.36, -.740), (0, -.740)], .08)), pittura("notte", .12, lucido=.4), .070, .060, smusso=.018)
    piatta("Nicolino", LILITA, 0, -.330, zp, 1.76, .290, pittura("crema", .05))
    piatta("pizze · rustici · panzerotti", LILITA, 0, -.610, zp, 1.76, .120, pittura("giallo", .03))


costruisci_tutte()
