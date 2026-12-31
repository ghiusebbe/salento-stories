"""Le insegne di Frigole e di San Pancrazio Salentino (dodicesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


# --- Frigole
@insegna("frigole_da_ronzinu")
def f():
    """Pesce del canale e di fuori: assi dipinte mezze fuori e mezze sotto l'acqua, con l'asta che ne segna l'altezza."""
    strada((3.2, 1.1))
    for i, y in enumerate((.345, .115, -.115, -.345)):
        scatola(2.84, .222, .030, pittura("panna" if i < 2 else "petrolio", .32, legno=True), .02 * (-1) ** i, y, .012 + .001 * i, .004)
    z = .0462
    f_ = lambda x: .016 * math.sin(x * 9)
    xs = [-1.38 + 2.80 * k / 80 for k in range(81)]
    sagomato([[(x, -.02) for x in xs] + [(x, .040 + f_(x)) for x in xs[::-1]]], .0008, pittura("petrolio", .20, legno=True), z, .0001)
    sagomato([[(x, .044 + f_(x)) for x in xs] + [(x, .064 + f_(x)) for x in xs[::-1]]], .0008, pittura("menta", .15), z, .0001)
    zz = pannello(rett(.22, 1.00, .01), pittura("bianco", .30), .020, z, x=-1.215, smusso=.003)
    for k in range(10):
        w = .11 if k % 5 == 0 else .065
        scatola(w, .046, .0008, pittura("rosso" if k >= 5 else "nero", .2), -1.320 + w / 2, -.445 + .098 * k, zz, 0)
    for k, y in enumerate((-.300, .190)):
        piatta(str(k + 1), OSWALD, -1.170, y, zz, None, .110, pittura("nero", .15), peso=700)
    viti(.17, .94, zz, metallo("ferro"), .010, -1.215)
    piatta("Da Ronzinu", OLEO, .160, .270, z, 1.95, .290, pittura("notte", .12))
    piatta("pesce del canale e di fuori", OLEO, .160, -.225, z, 2.10, .165, pittura("crema", .10))


@insegna("frigole_brasserie_racor")
def f():
    """Birreria: cinque tappi a corona grandi come piatti, uno per lettera, sotto la fascia dello smalto."""
    strada((3.2, 1.1))
    z = pannello(rett(1.90, .190, .02), pittura("bordeaux", .20, lucido=.5), .020, .010, filo=pittura("oro", .1), dentro=.016, spesso=.006, y=.415, smusso=.004)
    piatta("BRASSERIE", BEBAS, 0, .415, z, 1.30, .120, pittura("crema", .08), spazio=.12)
    lat = metallo("alluminio", .30, .3, .4)
    for i, (l, c) in enumerate(zip("RACOR", ("bordeaux", "crema", "bosco", "crema", "bordeaux"))):
        x, y = (i - 2) * .578, .020
        gola = [((.272 + .013 * math.cos(21 * 2 * math.pi * k / 252)) * math.cos(2 * math.pi * k / 252), (.272 + .013 * math.cos(21 * 2 * math.pi * k / 252)) * math.sin(2 * math.pi * k / 252)) for k in range(252)]
        sagomato([gola], .050, lat, .010, .012, x, y)
        sagomato([poligono(80, .244)], .016, pittura(c, .22, lucido=.5), .056, .010, x, y)
        chiaro = c == "crema"
        sagomato(anello(.214, .214, .007, 80), .0008, pittura("bordeaux" if chiaro else "oro", .1), .0724, .0001, x, y)
        piatta(l, ALFA, x, y, .0726, None, .240, pittura("bordeaux" if chiaro else "crema", .10))
    z = pannello(rett(1.06, .150, .02), pittura("bordeaux", .20, lucido=.5), .016, .010, y=-.415, smusso=.004)
    piatta("birre · panini", BEBAS, 0, -.415, z, .82, .098, pittura("crema", .08), spazio=.06)


@insegna("frigole_uno_caffe")
def f():
    """«E poi basta»: una lamiera color latte quasi vuota, e per O la macchia lasciata dalla tazzina."""
    strada((3.2, 1.1))
    z = pannello(rett(2.86, .94, .03), pittura("panna", .18, lucido=.4), .026, .010, smusso=.006)
    caf = sbiadito((.105, .036, .012), col("panna"), .18, 14)
    x, y = -.190, .100
    r = random.Random(4)
    giro_ = lambda q, s: [((q + .006 * math.sin(3 * a + s) + .003 * math.sin(7 * a)) * math.cos(a), (q + .006 * math.sin(3 * a + s) + .003 * math.sin(7 * a)) * math.sin(a)) for a in (2 * math.pi * k / 120 for k in range(120))]
    sagomato([giro_(.200, 0), giro_(.158, 1)[::-1]], .0008, caf, z, .0001, x, y)
    for a, q, s in ((62, .250, .015), (50, .285, .008), (74, .290, .006), (205, .238, .006)):
        sagomato([poligono(14, s)], .0008, caf, z, .0001, x + q * math.cos(math.radians(a)), y + q * math.sin(math.radians(a)))
    piatta("UN", JOSEFINO, -.800, y, z, None, .390, pittura("cacao", .10))
    piatta("CAFFÈ", JOSEFINO, .720, y + .040, z, 1.16, .470, pittura("cacao", .10))
    piatta("e poi basta", CAVEAT, .890, -.300, z, .74, .140, pittura("mattone", .08))
    viti(2.72, .80, z, metallo("alluminio"), .012)


@insegna("frigole_vecchi_sapori")
def f():
    """Alimentari del borgo: una facciata della bonifica in piccolo, travertino a scalini e lettere squadrate di ferro."""
    strada((3.2, 1.4))
    pie = vero("sandstone_cracks", 1.5, tinge=(.72, .64, .50), forza=.75, luce=1.15)
    a = [(-1.43, -.62), (1.43, -.62), (1.43, .30), (1.02, .30), (1.02, .46), (.52, .46), (.52, .62), (-.52, .62), (-.52, .46), (-1.02, .46), (-1.02, .30), (-1.43, .30)]
    sagomato([a], .050, pie, .008, .006)
    z = .0584
    mat = vero("rough_linen", .30, tinge=(.40, .15, .08), forza=.8, luce=.9)
    for s in (-1, 1):
        for k in range(8):
            scatola(.250, .074, .016, mat, s * 1.265, -.545 + .100 * k, z, .004)
    ner = metallo("ferro", .5, .2, .3)
    figura_("wheat", 0, .450, z, .230, ner, d=.012)
    scritta("VECCHI SAPORI", STAAT, 0, .110, z, 1.96, .270, ner, d=.022, stacco=.010)
    scritta("DELLA BONIFICA", STAAT, 0, -.215, z, 1.96, .255, ner, d=.022, stacco=.010)
    piatta("prodotti tipici", STAAT, 0, -.470, z, .98, .115, pittura("bosco", .10), spazio=.05)


@insegna("frigole_non_solo_giornali")
def f():
    """Edicola: il cassonetto giallo di sempre, con attaccati i cartelli fluorescenti di quello che vende d'estate."""
    strada((3.2, 1.4), alone=.04)
    z = cassonetto_(2.86, .70, col("giallo"), metallo("alluminio"), 0, .180, .010, .110, .50, 3)
    piatta("GIORNALI", ARCHIVO, 0, .130, z, 2.42, .370, pittura("notte", .03))
    carta = lambda c: liscio(col(c), .8, 0, .15)
    def foglio(a, c, x, y, g, k):
        sagomato([a], .003, carta(c), z + .001 + .003 * k, .0006, x, y, g)
        return z + .0044 + .003 * k
    q = foglio(rotta(.92, .210, .003, .1, 3), "arancio", -.82, .500, 4, 6)
    piatta("NON SOLO", CAVEAT, -.82, .500, q, .76, .150, pittura("nero", 0), gradi=4)
    zc = pannello(rett(1.82, .250, .01), carta("panna"), .006, .010, x=-.18, y=-.420, gradi=-1.5, smusso=.001)
    piatta("anche costumi e palette", CAVEAT, -.18, -.420, zc, 1.62, .140, pittura("blu", 0), gradi=-1.5)
    ros = plastica("rosso", .35, .5)
    pal = fusa(rett(.050, .34, .02), spostata(rett(.150, .045, .02), 0, .16), spostata(curva([(-.105, .06), (.105, .06), (.110, -.10), (0, -.235), (-.110, -.10)]), 0, -.18), tondo=.012)
    sagomato([pal], .020, ros, .130, .008, 1.17, -.270, 14)
    cos = curva([(-.19, .07), (0, .055), (.19, .07), (.18, .0), (.04, -.105), (-.04, -.105), (-.18, .0)])
    sagomato([cos], .008, stoffa("acqua", .15), .016, .003, .930, -.420, -6)


@insegna("frigole_fratelli_lupelli")
def f():
    """Friggitoria: la carta gialla del fritto, unta e strappata, puntata sul legno verde acqua."""
    strada((3.2, 1.1))
    for i in range(3):
        scatola(2.86, .312, .026, pittura("petrolio", .42, legno=True), 0, .318 - .318 * i, .010 + .001 * i, .004)
    a = rotta(2.62, .80, .012, .06, 7)
    a = spostata(a, 0, .0, 1.)
    sagomato([a], .004, vero("rough_linen", .9, tinge=(.72, .50, .22), forza=.85, luce=1.25, sporco=.2), .040, .001)
    z = .0444
    unto = liscio((.40, .235, .070), .25, .4, 0)
    r = random.Random(9)
    for x, y, q in ((-1.02, -.22, .13), (-.86, -.30, .06), (1.05, .22, .11), (.92, .31, .05), (1.10, -.05, .035), (-1.17, .02, .04)):
        p = [((q + r.uniform(-.018, .018)) * math.cos(t), (q + r.uniform(-.018, .018)) * .8 * math.sin(t)) for t in (2 * math.pi * k / 12 for k in range(12))]
        sagomato([curva(p)], .0006, unto, z, .0001, x, y)
    figura_("double-fish", -.985, .015, z + .001, .390, pittura("petrolio", .10))
    piatta("Fratelli", YESTER, -.020, .230, z + .001, .98, .215, pittura("mattone", .08))
    piatta("LUPELLI", ALFA, .250, -.010, z + .001, 1.72, .270, pittura("petrolio", .10))
    piatta("fritture di paranza", YESTER, .250, -.275, z + .001, 1.26, .130, pittura("mattone", .08))
    for x, y in ((-1.24, .33), (1.24, .37), (-1.23, -.36), (1.25, -.33)):
        borchia(x, y, z + .002, .020, metallo("ottone", .2, .1, .2))


@insegna("frigole_caffe_tramonto")
def f():
    """Bar: mezzo sole a strisce di lamiera smaltata che va giù nel mare."""
    strada((3.2, 1.45))
    y0, R = -.150, .800
    fasce = [(.0, .150, "carminio"), (.172, .300, "rosso"), (.326, .440, "arancio"), (.472, .575, "ocra"), (.613, .800, "giallo")]
    for i, (b, t, c) in enumerate(fasce):
        t = min(t, R - .002)
        su = [(1.62 * math.sqrt(max(0, R * R - q * q)) * (1 if q < R - .003 else 0), q) for q in (b + (t - b) * k / 14 for k in range(15))]
        an = [(x, y0 + q) for x, q in su] + [(-x, y0 + q) for x, q in su[::-1] if x > .001]
        sagomato([an], .022, pittura(c, .22, lucido=.45), .012, .004)
    z = pannello([(x, y0 - .02 + .022 * math.sin(x * 11)) for x in (1.44 - 2.88 * k / 90 for k in range(91))] + [(-1.44, -.640), (1.44, -.640)], pittura("notte", .22, lucido=.45), .036, .012, smusso=.005)
    for x, y, w in ((-1.16, -.255, .30), (1.13, -.285, .34), (-1.18, -.505, .22), (1.18, -.490, .26)):
        scatola(w, .014, .0008, pittura("arancio", .1), x, y, z, 0)
    piatta("Caffè Tramonto", LOBSTER, 0, -.330, z, 1.86, .310, pittura("crema", .08))
    piatta("caffè · aperitivi", LOBSTER, 0, -.558, z, .82, .100, pittura("giallo", .05))


@insegna("frigole_tizzoni_e_abbracci")
def f():
    """Braceria: assi bruciate apposta, e le lettere con la brace viva dietro."""
    strada((3.2, 1.3), sole=.8, alone=.35)
    r = random.Random(5)
    leg = vero("black_painted_planks", 1.1, 90, tinge=(.060, .046, .038), forza=.7, luce=.75)
    for i in range(3):
        a = rotta(2.84 - .10 * (i % 2), .352, .007, .07, 20 + i)
        sagomato([a], .036, leg, .010 + .001 * i, .006, r.uniform(-.03, .03), .365 - .365 * i)
    z = .0485
    bra = acceso((1, .17, .015), 2.6)
    for k in range(24):                                                # le crepe accese sui bordi delle assi
        x, y = r.choice((-1, 1)) * r.uniform(1.04, 1.36), r.choice((.365, 0, -.365)) + r.uniform(-.12, .12)
        p = [(x, y)]
        for _ in range(3):
            p.append((max(-1.37, min(1.37, p[-1][0] + r.uniform(-.06, .06))), p[-1][1] + r.uniform(-.018, .018)))
        LUCI.append(sagomato([striscia(p, .005)[0]], .0008, bra, z + .0002 * k, .0001))
    fer = pittura("crema", .22, lucido=.1)
    retro("TIZZONI", RYE, 0, .285, z, 1.90, .310, fer, bra, d=.020, stacco=.028)
    retro("e abbracci", KAUSHAN, 0, -.090, z, 1.50, .320, fer, bra, d=.020, stacco=.028, grasso=.004)
    piatta("carne alla brace", RYE, 0, -.425, z, 1.16, .110, pittura("arancio", .08))


@insegna("frigole_braceria_de_sandris")
def f():
    """Macelleria: la tavola dei tagli del maiale, smaltata, come quella appesa dietro al banco."""
    strada((3.2, 1.3))
    ros = pittura("carminio", .16, lucido=.5)
    z = pannello(scavata(2.88, 1.10, .10), pittura("panna", .20, lucido=.5), .022, .010, filo=ros, dentro=.035, spesso=.012, smusso=.006)
    figura_("pig", -.850, .020, z, .900, ros)
    bia = pittura("panna", .05)
    corpo = [max(lettere(figura="pig", larg=.900, tondo=.0008), key=len)]
    for i, (a, b) in enumerate((((-.215, .5), (-.180, -.5)), ((-.020, .5), (-.020, -.5)), ((.175, .5), (.150, -.5)), ((-.20, -.015), (.17, -.015)))):
        p = [(a[0] + (b[0] - a[0]) * k / 40, a[1] + (b[1] - a[1]) * k / 40) for k in range(41)]
        for k in range(0, 40, 2):
            for s in O.margine([striscia([p[k], p[k + 1]], .009)[0]], 0, .0005, dentro=corpo[0]):
                sagomato([s], .0008, bia, z + .0010 + .0001 * i, .0001, -.850, .020)
    piatta("BRACERIA", ALFA, .500, .270, z, 1.42, .205, ros)
    piatta("De Sandris", PLAYBALL, .500, -.040, z, 1.50, .330, pittura("nero", .08), grasso=.004)
    piatta("carne · fornello", ALFA, .500, -.330, z, 1.08, .100, ros)


@insegna("frigole_zio_perdi")
def f():
    """Pizzeria: un gratta e vinci gigante. Si è grattato tutto, e sotto c'era il nome."""
    strada((3.2, 1.1))
    z = pannello(rett(2.86, .98, .04), plastica("bosco", .35, .5), .016, .010, smusso=.004)
    sagomato([rett(2.80, .92, .03), rett(2.76, .88, .025)[::-1]], .0008, pittura("giallo", .05), z, .0001)
    piatta("GRATTA E MANGIA", BUNGEE, -.42, .345, z, 1.62, .118, pittura("giallo", .05))
    w, h, x0, y0 = 2.02, .500, -.300, -.010
    arg = metallo("alluminio", .35, .2, .6)
    sagomato([rett(w, h, .02)], .0010, arg, z, .0002, x0, y0)
    r = random.Random(11)
    dente = lambda lato: [(-.90 + 1.80 * k / 34, lato * (.165 + (.045 if k % 2 else -.020) + r.uniform(-.018, .018))) for k in range(35)]
    g = max(margine([dente(-1) + dente(1)[::-1]], 0, .006), key=len)
    sagomato([g], .0008, liscio(col("panna"), .7, .1, .05), z + .0010, .0001, x0, y0)
    piatta("ZIO PERDI", BANGERS, x0, y0, z + .0020, 1.60, .300, pittura("rosso", .03), spazio=.03)
    for _ in range(46):                                                # i riccioli della vernice grattata
        sagomato([goccia(0, 0, r.uniform(.015, .035), .010, r.uniform(0, 360))], .003, arg, z + .001, .0004, x0 + r.uniform(-.95, .95), y0 - .275 + r.uniform(-.018, .012))
    piatta("pizze · rustici · panzerotti", MONT, x0, -.365, z, 1.50, .092, pittura("panna", .03), peso=700)
    x = 1.075
    for i, (y, t) in enumerate(((.255, "PIZZA"), (0, "PIZZA"), (-.255, "PIZZA"))):
        sagomato([rett(.440, .215, .02)], .0010, liscio(col("panna"), .7, .1, .05), z, .0002, x, y)
        fetta = [(-.075, .050), (.075, .050), (0, -.075)]
        sagomato(margine([fetta], 0, .006), .0008, pittura("giallo", 0), z + .0012, .0001, x - .110, y)
        scatola(.166, .026, .0010, pittura("mattone", 0), x - .110, y + .058, z + .0014, 0)
        for dx, dy in ((-.030, .026), (.026, .020), (.0, -.024)):
            sagomato([poligono(14, .012)], .0008, pittura("rosso", 0), z + .0022, .0001, x - .110 + dx, y + dy)
        piatta(t, MONT, x + .085, y, z + .0012, .200, None, pittura("bosco", 0), peso=800)


# --- San Pancrazio Salentino
@insegna("sanpancrazio_la_pantera")
def f():
    """Bar: vetro nero lucido con le orecchie, due occhi gialli mezzi chiusi e il nome."""
    strada((3.2, 1.4), alone=.08)
    ore = lambda s: curva([(s * 1.02, .300), (s * 1.16, .610), (s * .92, .640), (s * .62, .450)])
    a = fusa(spostata(ovale(1.44, .500, 160, .60), 0, -.120), ore(1), ore(-1), tondo=.05)
    z = pannello(a, liscio((.012, .012, .015), .10, 1., .05), .036, .012, smusso=.014)
    for s in (-1, 1):
        sagomato(margine([curva([(s * .98, .370), (s * 1.09, .535), (s * .95, .560), (s * .78, .455)])], 0, .004), .0008, pittura("bordeaux", .05), z, .0001)
        occ = curva([(s * .22, .095), (s * .44, .225), (s * .82, .235), (s * .70, .120), (s * .45, .060)])
        LUCI.append(sagomato([occ], .0030, luce("limone", 1.05), z, .0008))
        sagomato([ovale(.026, .078)], .0010, liscio((.010, .010, .010), .1, 1.), z + .0034, .0002, s * .52, .145, s * -6)
        for k in range(3):
            tubo([(s * (.98), -.110 - .060 * k, z + .001), (s * 1.18, -.095 - .075 * k, z + .001), (s * 1.36, -.110 - .085 * k, z + .001)], .0035, pittura("panna", 0))
    piatta("La Pantera", MOLLE, 0, -.190, z, 1.74, .330, metallo("oro", .22, .05, .2), grasso=.002)
    piatta("caffè · aperitivi", MONT, 0, -.470, z, .98, .092, pittura("crema", .03), peso=600)


@insegna("sanpancrazio_il_91")
def f():
    """Bistrot: la tombola finisce a novanta. Qui hanno aggiunto un numero, a mano."""
    strada((3.2, 1.35))
    z = pannello(rett(2.88, 1.14, .02), stoffa("bosco", .25, .2), .030, .010, orlo=vero("smoked_walnut_veneer", .8, 90, luce=1.2), largo=.050, alto=.020, smusso=.004)
    leg = vero("oak_veneer_01", .6, tinge=(.80, .62, .38), forza=.6, luce=1.25)
    def disco_(x, y, r, t, c, alt):
        tornito([(r, 0), (r, .012), (r - .008, .018), (r * .86, .018), (r * .84, .015), (0, .015)], leg, x, y, z, "Z", 60)
        piatta(t, PLAYFAIR, x, y, z + .0152, None, alt, c, peso=800)
    for i in range(6):
        disco_(-1.165 + .232 * i, .345, .098, str(85 + i), pittura("carminio", .05), .088)
    figura_("grapes", -.980, -.020, z, .330, pittura("rosa", .08))
    piatta("Il", PLAYFAIR, -.270, -.045, z, None, .420, pittura("crema", .08), peso=800)
    disco_(.640, .000, .490, "91", pittura("carminio", .06), .430)
    piatta("vini del Salento", PLAYFAIR, -.590, -.400, z, 1.26, .135, pittura("crema", .08), peso=700)


@insegna("sanpancrazio_giuanni")
def f():
    """Barbiere: un pannello blu insaponato, con la schiuma che gli fa la barba."""
    strada((3.2, 1.4))
    viso = arcata(2.60, .500, .150)[2:] + curva([(-1.30, -.060), (-1.18, -.250), (-.80, -.420), (0, -.500), (.80, -.420), (1.18, -.250), (1.30, -.060)], False, 6)
    z = pannello([(x, y + .120) if y > 0 else (x, y) for x, y in viso], pittura("notte", .20, lucido=.45), .034, .010, smusso=.008)
    sch, r = liscio((.86, .88, .88), .55, .25, .05), random.Random(8)
    bolle = [spostata(ovale(q, q * .85, 24), 1.26 * math.sin(t) + r.uniform(-.02, .02), -.420 + .440 * (1 - math.cos(t)) ** 1.3 + r.uniform(-.045, .045))
             for t, q in ((math.radians(-80 + 160 * k / 30), r.uniform(.090, .175)) for k in range(31))]
    sagomato([fusa(*bolle, spostata(ovale(.92, .160, 60), 0, -.420), tondo=.010)], .050, sch, z - .004, .022)
    zs = z + .0465
    piatta("Giuanni", LOBSTER, 0, .130, z, 1.62, .430, pittura("panna", .06))
    piatta("barba · capelli", LOBSTER, 0, -.420, zs, 1.10, .145, pittura("notte", .03))


@insegna("sanpancrazio_umbertino")
def f():
    """Ristorante: un francobollo del Regno grande come una porta, col timbro sopra."""
    strada((3.2, 1.45))
    a = smerlata(2.72, 1.26, .042)
    z = pannello(a, liscio((.78, .72, .58), .85, 0, .3), .014, .010, smusso=.003)
    vio = pittura("viola", .10, lucido=0, sporco=.15)
    z = pannello(rett(2.44, .98, .004), sbiadito((.225, .055, .165), (.55, .38, .44), .10, 20), .0008, z, smusso=.0002)
    cre = pittura("crema", .04, lucido=0)
    for q, s in ((.030, .010), (.055, .004)):
        sagomato([rett(2.44 - 2 * q, .98 - 2 * q), rett(2.44 - 2 * q - 2 * s, .98 - 2 * q - 2 * s)[::-1]], .0006, cre, z, .0001)
    figura_("imperial-crown", 0, .285, z, .300, cre)
    for s in (-1, 1):
        sagomato([poligono(60, .135), poligono(60, .122)[::-1]], .0006, cre, z, .0001, s * .960, .270)
        piatta("20", PLAYFAIR, s * .960, .285, z, None, .100, cre, peso=800)
        piatta("cent.", PLAYFAIR, s * .960, .200, z, None, .040, cre, peso=700)
    piatta("UMBERTINO", CINZEL, 0, -.030, z, 2.02, .260, cre, peso=800)
    piatta("cucina salentina", PLAYFAIR, 0, -.310, z, 1.26, .125, cre, peso=700)
    tim = sbiadito((.020, .020, .030), (.225, .055, .165), .45, 26)
    for k, q in enumerate((.300, .205)):
        sagomato([spostata(b, 0, 0) for b in anello(q, q, .010, 90)], .0006, tim, z + .0010 + .0002 * k, .0001, 1.03, -.300)


@insegna("sanpancrazio_klaru")
def f():
    """Fiori: il corsivo ritagliato nella lamiera rosa, e l'accento è una foglia."""
    strada((3.2, 1.3))
    verde = pittura("bosco", .14, lucido=.4)
    b = lettere(testo="Klaru", font=LECKERLI, larg=2.30, alt=.74, tondo=.0008)
    b = [spostata(q, -.120, .080) for q in b]
    con = max(margine([max(margine(b, .130, .030, unione=True), key=len)], -.068, .020), key=len)      # allargata e ristretta: chiude i vuoti fra le lettere
    top = max(p[1] for a in b for p in a if p[0] > .75)
    foglia = goccia(1.000, top + .070, .340, .165, 146)
    sagomato([con], .030, plastica("cipria", .4, .3), .012, .008)
    sagomato(b, .020, pittura("fucsia", .12, lucido=.5), .0425, .004)
    sagomato(margine([foglia], .022, .006), .018, pittura("cipria", .16, lucido=.4), .030, .005)
    sagomato(margine([foglia], 0, .004), .018, verde, .0485, .005)
    c, s = math.cos(math.radians(146)), math.sin(math.radians(146))
    tubo([(1.000 + c * t, top + .070 + s * t, .0675) for t in (.02, .16, .30)], .004, pittura("salvia", .05))
    z = pannello(rett(1.24, .160, .075), verde, .016, .012, x=-.05, y=-.500, smusso=.005)
    piatta("fiori · piante", LECKERLI, -.05, -.497, z, .90, .105, pittura("panna", .05))


@insegna("sanpancrazio_aviatore")
def f():
    """Bar: un pezzo d'ala di quelli della vecchia pista, coi rivetti e la punta gialla."""
    strada((3.2, 1.2))
    ala = [(-1.44, -.460), (.95, -.400)] + curva([(.95, -.400), (1.26, -.330), (1.42, -.130), (1.38, .110), (1.14, .270), (.86, .320)], False, 8)[1:] + [(-1.44, .440)]
    alu = metallo("alluminio", .36, .5, .6)
    sagomato([ala], .040, alu, .012, .012)
    z = .0524
    sagomato(dentro([[(.98, -.6), (1.6, -.6), (1.6, .6), (.90, .6)]], max(margine([ala], -.014, .002), key=len)), .0010, pittura("giallo", .45, sotto=(.45, .45, .46)), z, .0002)
    ver = pittura("oliva", .50, sotto=(.45, .45, .46), lucido=.05)
    sagomato(dentro([[(-1.6, -.30), (.955, -.30), (.915, .6), (-1.6, .6)]], max(margine([ala], -.014, .002), key=len)), .0010, ver, z, .0002)
    z += .0012
    fer = metallo("acciaio", .35, .4, .5)
    linee = [[(-1.40, -.345), (.94, -.315)], [(-1.40, .395), (.88, .285)], [(-1.395, -.40), (-1.395, .40)], [(.915, -.34), (.880, .29)]]
    for l in linee:
        for x, y, _ in O.perle([l], .058):
            borchia(x, y, z - .001, .0065, fer)
    sagomato([poligono(60, .150)], .0008, pittura("bianco", .25), z, .0001, -1.175, .030)
    figura_("airplane-departure", -1.175, .030, z + .001, .200, pittura("notte", .10))
    piatta("AVIATORE", BLACKOPS, -.050, .080, z, 1.80, .310, sbiadito(col("panna"), col("oliva"), .22, 12), spazio=.03)
    piatta("caffè · aperitivi", BLACKOPS, -.050, -.185, z, 1.12, .100, sbiadito(col("giallo"), col("oliva"), .15, 12), spazio=.03)


@insegna("sanpancrazio_la_civetta")
def f():
    """Pub: la civetta al neon sul fondo di vetro blu notte, accesa da quando fa buio."""
    strada((3.2, 1.35), sole=.35, cielo=.45, alone=.5)
    z = pannello(smussata(2.86, 1.14, .16), liscio((.012, .018, .045), .14, .9, .05), .040, .012, orlo=metallo("rame", .25, .3, .4), largo=.022, alto=.014, smusso=.006)
    neon_figura("owl", -.980, .010, z + .035, .640, "ocra", .0085, sotto=.05)
    scritta_neon("La Civetta", YESTER, .380, .085, z + .035, 1.70, "celeste", r=.0100, forza=3.)
    piatta("birre · panini", MONT, .380, -.330, z, 1.02, .110, pittura("crema", 0), peso=700)


@insegna("sanpancrazio_luna_nera")
def f():
    """Abbigliamento: l'eclissi. Un disco nero con la luce che gli scappa da dietro, e il nome che lo attraversa."""
    strada((3.2, 1.45), sole=.8, alone=.45)
    LUCI.append(sagomato([poligono(120, .600)], .010, acceso((1, .80, .52), 1.8), .030, .003))
    sagomato([poligono(120, .570)], .040, pittura("nero", .10, lucido=.1, sporco=.1), .050, .010)
    ott = metallo("ottone", .20, .1, .25)
    z = pannello(rett(2.84, .400, .004), liscio((.020, .018, .026), .3, .4, .1), .024, .100, smusso=.003)
    for s in (-1, 1):
        scatola(2.84, .014, .010, ott, 0, s * .193, z - .001, .002)
    scritta("LUNA NERA", ITALIANA, 0, .012, z, 2.40, .235, ott, d=.012, stacco=.0, grasso=.0065, spazio=.06)
    piatta("moda donna · uomo", JOSEFINO, 0, -.330, .0905, .74, .078, pittura("crema", .02))


@insegna("sanpancrazio_f_lli_buccari")
def f():
    """Pizzeria: una tavola tagliata sul contorno di due pizze, una per fratello, dipinta a mano."""
    strada((3.2, 1.25))
    r = random.Random(3)
    corpo = fusa(spostata(ovale(.560, .560, 70), -.86, 0), spostata(ovale(.560, .560, 70), .86, 0), rett(1.98, .86, .02), tondo=.004)
    z = pannello(corpo, pittura("ocra", .22, legno=True), .028, .010, smusso=.004)
    ross, moz, bas = pittura("mattone", .16), pittura("panna", .10), pittura("bosco", .10)
    for s in (-1, 1):
        cx, prese = s * .86, []
        sagomato([ovale(.480, .480, 70)], .0006, ross, z, .0001, cx, 0)
        for x, y, q in ((.25, .27, .078), (.38, .03, .070), (.24, -.22, .080), (.16, .02, .07)):
            sagomato([curva([(q * r.uniform(.8, 1.2) * math.cos(t), q * r.uniform(.8, 1.2) * math.sin(t)) for t in (2 * math.pi * j / 7 for j in range(7))])], .0006, moz, z + .0010, .0001, cx + s * x, y)
        for x, y, g in ((.34, .15, 40), (.36, -.13, -50), (.14, -.40, 200), (.16, .40, 100)):
            sagomato([goccia(0, 0, .11, .055, g)], .0006, bas, z + .0020, .0001, cx + s * x, y)
    z = pannello(rett(1.98, .80, .02), pittura("panna", .14), .0012, z + .0030, filo=pittura("rosso", .10), dentro=.040, spesso=.010, smusso=.0002)
    piatta("F.lli", LOBSTER, -.52, .235, z, None, .180, pittura("verde", .08))
    piatta("BUCCARI", ALFA, 0, -.015, z, 1.70, .290, pittura("rosso", .10))
    piatta("pizze · rustici · panzerotti", LOBSTER, 0, -.265, z, 1.48, .108, pittura("verde", .08))


@insegna("sanpancrazio_la_brace_del_corso")
def f():
    """Braceria: una graticola col manico tagliata in una lamiera sola, e la luce rossa che passa fra le stecche."""
    strada((3.2, 1.35), sole=.6, alone=.30)
    corpo = fusa(spostata(rett(2.36, 1.10, .07), -.24, 0), spostata(rett(.62, .110, .05), 1.17, 0), spostata(rett(.30, .30, .02), .93, 0, 45), tondo=.012)
    tagli = [spostata(rett(.066, .200, .030), -1.300 + .1325 * k, s * .400) for k in range(17) for s in (-1, 1)]
    for k, q in enumerate(tagli):                                      # il vetro dietro, più acceso in mezzo
        LUCI.append(sagomato([max(margine([q], .006, .002), key=len)], .002, acceso((1, .17 + .05 * (k % 3), .018), 1.5 + .35 * (k * 5 % 4)), .024, .0004))
    sagomato([corpo] + [q[::-1] for q in tagli] + [spostata(ovale(.030, .030, 24), 1.390, 0)[::-1]], .012, metallo("ferro", .5, .25, .4), .034, .003)
    z = .0464
    piatta("LA BRACE", ALFA, -.24, .120, z, 1.86, .260, pittura("panna", .12))
    piatta("del Corso · carne alla brace", OSWALD, -.24, -.150, z, 1.86, .150, pittura("ocra", .08), peso=500)


@insegna("sanpancrazio_lo_slargo")
def f():
    """Pub: una lamiera che parte stretta e si slarga, e le lettere con lei."""
    strada((3.2, 1.4))
    k_ = lambda x: .56 + .44 * (x + 1.45) / 2.9
    a = [(-1.45, -.60 * k_(-1.45)), (1.45, -.60), (1.45, .60), (-1.45, .60 * k_(-1.45))]
    z = pannello(margine([a], 0, .02)[0], pittura("bordeaux", .26, lucido=.4), .034, .010, filo=pittura("ocra", .1), dentro=.045, spesso=.012, smusso=.006)
    piatta("LO SLARGO", PAYTONE, -.040, .095, z, 2.30, .330, pittura("panna", .10), piega=lambda x, y: (x * (1 + .10 * x / 1.2), y * 1.55 * k_(x)))
    piatta("birre · panini", PAYTONE, .620, -.315, z, 1.16, .115, pittura("ocra", .06))


@insegna("sanpancrazio_joli")
def f():
    """Bar: la carta matta del mazzo, coricata, con le losanghe d'Arlecchino."""
    strada((3.2, 1.35))
    z = pannello(rett(2.84, 1.16, .10), liscio(col("panna"), .35, .4, .2), .016, .010, smusso=.004)
    col_ = [pittura(c, .06, lucido=.2) for c in ("carminio", "petrolio", "ocra")]
    dentro_ = rett(2.10, .98, .03)
    for i in range(-6, 7):
        for j in range(-4, 5):
            if (i + j) % 2 == 0:
                x, y = i * .175, j * .165
                for q in dentro([[(x - .175, y), (x, y - .165), (x + .175, y), (x, y + .165)]], dentro_):
                    sagomato([q], .0006, col_[i % 3], z, .0001)
    zz = pannello(ovale(.860, .330, 100, .85), liscio(col("panna"), .35, .4, .1), .008, z, filo=pittura("nero", 0), dentro=.022, spesso=.008, smusso=.002)
    piatta("Joli", LOBSTER, 0, .055, zz, 1.05, .400, pittura("carminio", .05))
    piatta("caffè · aperitivi", LOBSTER, 0, -.225, zz, .74, .088, pittura("nero", .03))
    for s in (-1, 1):
        piatta("J", ABRIL, s * 1.235, s * .400, z, None, .190, pittura("carminio", .04), gradi=0 if s < 0 else 180)
        figura_("crown", s * 1.235, s * .215, z, .135, pittura("ocra", .04), gradi=0 if s < 0 else 180)


@insegna("sanpancrazio_il_tempio")
def f():
    """Estetica: un tempietto di marmo col frontone, e fra le colonne il nome."""
    strada((3.2, 1.45))
    mar, sal = marmo((.80, .77, .72), (.40, .36, .34)), pittura("salvia", .12, lucido=.2)
    sagomato([rett(2.56, .80)], .016, sal, .008, .002, 0, -.120)
    sagomato([[(-1.46, .335), (1.46, .335), (0, .690)]], .070, mar, .010, .008)
    sagomato(margine([[(-1.46, .335), (1.46, .335), (0, .690)]], -.052, .004), .006, sal, .079, .002)
    figura_("laurels", 0, .455, .086, .165, metallo("oro", .25, .05, .2), d=.004)
    scatola(2.86, .085, .090, mar, 0, .285, .010, .006)
    for y, w in ((-.545, 2.70), (-.622, 2.90)):
        scatola(w, .074, .080 + (.02 if w > 2.8 else 0), mar, 0, y, .010, .006)
    for s in (-1, 1):
        for x in (1.24, .98):
            for k in range(5):
                tubo([(s * x + (k - 2) * .032, -.490, .050 + .012 * (2 - abs(k - 2))), (s * x + (k - 2) * .029, .215, .050 + .012 * (2 - abs(k - 2)))], .019, mar, morbido=False)
            for y in (-.495, .222):
                scatola(.215, .046, .085, mar, s * x, y, .012, .006)
    piatta("IL TEMPIO", CINZEL, 0, -.040, .0248, 1.58, .245, pittura("panna", .04), peso=800)
    piatta("bellezza · benessere", CINZEL, 0, -.340, .0248, 1.38, .092, pittura("panna", .03), peso=800)


@insegna("sanpancrazio_nuova_immagine")
def f():
    """Parrucchiere: la scritta stampata in tre colori fuori registro, come vista senza occhialini."""
    strada((3.2, 1.3), alone=.03)
    z = luminosa(rett(2.80, 1.06, .20), "bianco", metallo("alluminio"), .090, .78)
    for i, (c, dx, dy) in enumerate((("limone", .034, .026), ("acqua", -.034, .012), ("fucsia", .012, -.026), ("notte", 0, 0))):
        piatta("NUOVA", MONT, dx, .235 + dy, z + .0011 * i, 1.70, .270, liscio(col(c), .5, .1, 0), peso=900)
        piatta("IMMAGINE", MONT, dx, -.095 + dy, z + .0011 * i, 2.24, .270, liscio(col(c), .5, .1, 0), peso=900)
    piatta("taglio · piega", MONT, 0, -.385, z, 1.02, .105, liscio(col("notte"), .5, .1, 0), peso=600)


@insegna("sanpancrazio_da_bullettu")
def f():
    """Parrucchiere: il bigliettino del turno. Il numero è sempre troppo alto."""
    strada((3.2, 1.3))
    a, b, p = 1.42, .54, []
    for x0, y0, x1, y1 in ((-a, -b, a, -b), (a, -b, a, b), (a, b, -a, b), (-a, b, -a, -b)):
        n = 26 if x0 == x1 else 1
        for k in range(n):
            t = k / n
            p.append((x0 + (x1 - x0) * t + (.014 if k % 2 and n > 1 else 0) * (-1 if x0 > 0 else 1), y0 + (y1 - y0) * t))
    z = pannello(p, liscio(col("rosa"), .85, 0, .2), .012, .010, smusso=.001)
    ner = pittura("notte", .10, lucido=0)
    for k in range(17):
        scatola(.0075, .036, .0006, ner, .560, -.48 + .060 * k, z, 0)
    piatta("Da Bullettu", LOBSTER, -.440, .110, z, 1.66, .370, ner)
    piatta("taglio · piega", LOBSTER, -.440, -.260, z, 1.02, .135, ner)
    piatta("TURNO N.", OSWALD, .995, .370, z, .52, .098, ner, peso=600)
    piatta("87", ANTON, .995, .000, z, None, .460, pittura("carminio", .10, lucido=0))
    piatta("prego attendere", OSWALD, .995, -.370, z, .64, .070, ner, peso=500)


@insegna("sanpancrazio_epico")
def f():
    """Caffè: le lettere di pietra del titolo di un film coi gladiatori, sulla loro scalinata."""
    strada((3.2, 1.45))
    pie = vero("sandstone_cracks", .9, tinge=(.74, .54, .28), forza=.8, luce=1.25)
    scu = vero("sandstone_cracks", .9, tinge=(.42, .24, .12), forza=.8, luce=.8)
    f_ = lambda x, y: (x, y * (1 + .30 * (x / 1.3) ** 2) + .07 * (x / 1.3) ** 2)
    for k in range(6):                                                 # il titolo che viene avanti
        scritta("EPICO", ALFA, 0, .175 - .010 * (5 - k), .012 + .013 * k, 2.44, .560, scu if k < 5 else pie, d=.014 if k < 5 else .030, smusso=.004, piega=f_)
    for y, w, d in ((-.325, 2.44, .060), (-.500, 2.86, .090)):
        scatola(w, .172, d, pie, 0, y, .010, .010)
    piatta("caffè · cornetti · pasticciotti", ALFA, 0, -.500, .1008, 2.30, .100, pittura("cacao", .12))


@insegna("sanpancrazio_casuccia_arreda")
def f():
    """Arredamento: una casetta bassa di legno, col comignolo e una finestra accesa."""
    strada((3.2, 1.45), alone=.10)
    leg = vero("oak_veneer_01", 1.2, tinge=(.66, .44, .22), forza=.6, luce=1.15)
    scatola(.190, .210, .040, pittura("mattone", .25), -.880, .495, .010, .004)
    scatola(.240, .050, .055, pittura("cacao", .1), -.880, .610, .006, .004)
    z = pannello([(-1.30, -.60), (1.30, -.60), (1.30, .18), (0, .60), (-1.30, .18)], leg, .036, .014, smusso=.005)
    for s in (-1, 1):
        sagomato([striscia([(0, .655), (s * 1.45, .185)], .085)[0]], .070, pittura("mattone", .20), .012 + (.0004 if s > 0 else 0), .006)
    fin = (1.000, .000)
    LUCI.append(sagomato([rett(.270, .330, .01)], .0020, luce("ocra", 1.1), z, .0004, *fin))
    for w, h, x, y in ((.310, .034, 0, .172), (.340, .040, 0, -.180), (.034, .36, -.142, 0), (.034, .36, .142, 0), (.018, .33, 0, 0), (.27, .018, 0, .02)):
        scatola(w, h, .016, pittura("panna", .1), fin[0] + x, fin[1] + y, z, .002)
    piatta("Casuccia", LOBSTER, -.200, .030, z, 1.50, .345, pittura("cacao", .08))
    piatta("ARREDA", JOSEFINO, -.200, -.268, z, 1.30, .165, pittura("mattone", .08), spazio=.20)
    piatta("mobili · arredo", JOSEFINO, 0, -.495, z, 1.06, .095, pittura("cacao", .05))


@insegna("sanpancrazio_arianu")
def f():
    """Macelleria: la mannaia del banco, coricata, col nome sulla lama."""
    strada((3.2, 1.25))
    lama = curva([(-1.42, .30), (-1.36, .42), (-1.20, .45)], False, 6) + [(.62, .40), (.66, .30), (.66, .14), (.60, .05), (.56, -.44)] + curva([(.56, -.44), (-.40, -.485), (-1.40, -.46)], False, 8)[1:]
    sagomato(margine([lama + [(-1.44, -.10)]], 0, .010), .034, metallo("acciaio", .26, .10, .10), .020, .008)
    fuori = max(margine([lama + [(-1.44, -.10)]], -.016, .004), key=len)
    sagomato(dentro([[(-1.6, -.7), (.7, -.7), (.7, -.345), (-1.6, -.355)]], fuori), .0008, metallo("cromo", .14, .05, .1), .0543, .0002)
    sagomato([poligono(40, .062)], .0010, liscio((.015, .014, .014), .8), .0543, .0002, -1.250, .300)
    sagomato([poligono(40, .072), poligono(40, .060)[::-1]], .004, metallo("acciaio", .3), .0543, .001, -1.250, .300)
    man = curva([(.60, .345), (.92, .355), (1.22, .335), (1.42, .350), (1.46, .230), (1.40, .110), (1.18, .135), (.92, .115), (.60, .125)])
    zm = pannello(man, vero("lacquered_cherry_wood", .6, 90, tinge=(.24, .10, .05), forza=.6, lucido=.4), .062, .012, smusso=.022)
    for x in (.74, .98, 1.22):
        borchia(x, .236, zm, .026, metallo("ottone", .18, .1, .2))
    piatta("ARIANU", RYE, -.400, .045, .0545, 1.62, .370, pittura("carminio", .06))
    piatta("carne · fornello", RYE, -.400, -.245, .0545, 1.10, .100, pittura("nero", .05))


@insegna("sanpancrazio_la_cialda")
def f():
    """Bar: un cassonetto col bordo smerlato e la pellicola a quadretti, come un wafer."""
    strada((3.2, 1.50), alone=.05)
    a = smerlata(2.84, 1.12, .070, .012)
    z = luminosa(a, "ocra", metallo("alluminio"), .090, .80)
    interno, bru = max(margine([a], -.050, .004), key=len), liscio((.17, .055, .010), .5, .1, .05)
    for g in (-1, 1):
        for k in range(-13, 14):
            x = k * .172
            for q in dentro([striscia([(x - g * .70, -.70), (x + g * .70, .70)], .020)[0]], interno):
                sagomato([q], .0004, bru, z + (.0006 if g > 0 else 0), .0001)
    cio = liscio((.075, .026, .012), .35, .3, 0)
    b = lettere(testo="La Cialda", font=LOBSTER, larg=2.16, alt=.47, tondo=.004)
    sagomato([spostata(q, 0, .070) for q in margine(b, .045, .016, unione=True)], .0006, liscio(col("panna"), .4, .2, 0), z + .0014, .0001)
    sagomato([spostata(q, 0, .070) for q in b], .0006, cio, z + .0026, .0001)
    zm = pannello(rett(1.84, .165, .080), cio, .0006, z + .0014, y=-.375, smusso=.0001)
    piatta("caffè · cornetti · pasticciotti", LOBSTER, 0, -.372, zm, 1.60, .098, pittura("panna", 0))


@insegna("sanpancrazio_bella_vista")
def f():
    """Bar: la finestra spalancata, le persiane verdi e in mezzo il panorama."""
    strada((3.2, 1.4))
    w, h = 1.88, 1.14
    q = rett(w, h)
    sagomato([q], .010, pittura("celeste", .08), .010, .001)
    z = .0204
    sagomato([poligono(60, .125)], .0008, pittura("limone", .05), z, .0001, .640, .390)
    for i, (c, y0, am, fr, fa) in enumerate((("azzurro", -.200, .0, 1, 0), ("salvia", -.250, .045, 4.2, .6), ("oliva", -.330, .040, 5.1, 2.2))):
        xs = [-w / 2 + w * k / 50 for k in range(51)]
        sagomato([[(x, y0 + am * math.sin(fr * x + fa)) for x in xs] + [(w / 2, -h / 2), (-w / 2, -h / 2)]], .0008, pittura(c, .08), z + .0012 * (i + 1), .0001)
    piatta("Bella Vista", LECKERLI, 0, .090, z + .006, 1.66, .350, pittura("notte", .04))
    piatta("caffè · aperitivi", LOBSTER, 0, -.445, z + .006, 1.06, .120, pittura("panna", .04))
    O.cornice(w, h, [(0, 0), (0, .045), (.030, .050), (.055, .050), (.060, .040), (.060, 0)], pittura("panna", .20, legno=True), 0, 0, .008)
    for s in (-1, 1):
        persiana(.430, 1.22, pittura("bosco", .28, legno=True), s * 1.225, 0, .012)
        for y in (-.42, .42):
            scatola(.075, .034, .012, metallo("ferro"), s * 1.000, y, .058, .003)


@insegna("sanpancrazio_teste_d_autore")
def f():
    """Parrucchiere: la stessa testa stampata quattro volte in colori diversi, da quadro pop."""
    strada((3.2, 1.3))
    z = pannello(rett(2.88, 1.10), pittura("panna", .12), .026, .010, smusso=.003)
    viso = curva([(-.075, .055), (-.080, -.050), (-.050, -.110), (0, -.135), (.050, -.110), (.080, -.050), (.075, .055)])
    ciuffo = fusa(*[spostata(ovale(.074, .066, 30), .120 * math.cos(math.radians(g)), .030 + .115 * math.sin(math.radians(g))) for g in range(-35, 216, 25)], ovale(.105, .070, 30), tondo=.010)
    for i, (f_, c, v) in enumerate((("fucsia", "giallo", "panna"), ("acqua", "carminio", "cipria"), ("giallo", "viola", "panna"), ("arancio", "blu", "cipria"))):
        x, y = -1.155 + .485 * (i % 2), .245 - .490 * (i // 2)
        sagomato([rett(.470, .475)], .0008, pittura(f_, .06), z, .0001, x, y)
        sagomato([rett(.058, .16)], .0008, pittura(v, .04), z + .0010, .0001, x, y - .160)
        sagomato([spostata(ciuffo, 0, .035)], .0008, pittura(c, .05), z + .0020, .0001, x, y)
        sagomato([viso], .0008, pittura(v, .04), z + .0032, .0001, x, y - .005)
        for s in (-1, 1):
            sagomato([ovale(.012, .009, 20)], .0008, pittura("nero", 0), z + .0044, .0001, x + s * .034, y - .020)
        sagomato([ovale(.026, .010, 20)], .0008, pittura("rosso", 0), z + .0044, .0001, x, y - .092)
    piatta("TESTE", BOWLBY, .420, .270, z, 1.50, .290, pittura("nero", .06))
    piatta("d'Autore", DAFOE, .450, -.075, z, 1.56, .400, pittura("fucsia", .06), grasso=.004)
    piatta("taglio · piega", MONT, .450, -.400, z, 1.02, .105, pittura("nero", .04), peso=700)


@insegna("sanpancrazio_lettere_e_caffe")
def f():
    """Caffè: una busta della posta aerea, e sul francobollo c'è la tazzina."""
    strada((3.2, 1.1))
    a = rett(2.80, .98, .015)
    z = pannello(a, liscio((.84, .81, .72), .85, 0, .2), .014, .010, smusso=.002)
    bordo = max(margine([a], -.052, .002), key=len)
    for k in range(-24, 25):
        c = pittura("carminio" if k % 2 else "blu", .05, lucido=0)
        x = k * .125
        for q in O.margine([[(x - .060 - .05, -.6), (x + .002 - .05, -.6), (x + .002 + .05 + .30, .6), (x - .060 + .05 + .30, .6)]], 0, .0006, dentro=a, meno=[bordo]):
            sagomato([q], .0006, c, z, .0001)
    ner = pittura("notte", .08, lucido=0)
    piatta("Lettere e Caffè", DAFOE, -.380, .085, z, 1.80, .385, ner, grasso=.004)
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, -.330, -.260, z, 1.62, .100, ner)
    zf = pannello(smerlata(.440, .540, .022, .003), liscio(col("panna"), .8, 0, 0), .003, z, x=1.045, y=.100, smusso=.0006)
    sagomato([rett(.360, .460)], .0006, pittura("mattone", .05, lucido=0), zf, .0001, 1.045, .100)
    figura_("coffee-cup", 1.045, .100, zf + .0008, .290, pittura("panna", 0, lucido=0))
    tim = sbiadito((.020, .020, .030), (.84, .81, .72), .35, 26)
    sagomato(anello(.165, .165, .010, 70), .0006, tim, zf + .0020, .0001, .760, -.060)


@insegna("sanpancrazio_pane_dorato")
def f():
    """Panificio: una tavola segata a forma di pagnotta e dipinta, coi tagli sulla crosta."""
    strada((3.2, 1.35))
    p = curva([(-1.42, -.06), (-1.30, .24), (-.95, .42), (0, .50), (.95, .42), (1.30, .24), (1.42, -.06), (1.28, -.36), (.90, -.48), (0, -.52), (-.90, -.48), (-1.28, -.36)])
    z = pannello(p, pittura("cacao", .20, legno=True), .034, .010, smusso=.005)
    sagomato([max(margine([p], -.045, .01), key=len)], .0006, dipinto((.78, .44, .13), (.40, .20, .07), usura=.30, legno=True), z, .0001)
    for x in (-.92, -.46, 0, .46, .92):
        for f_, k, c in ((1.0, 0, "cacao"), (.80, 1, "crema")):
            sagomato([spostata(curva([(-.17 * f_, 0), (0, .038 * f_), (.17 * f_, 0), (0, -.038 * f_)]), x + .03, .345 - .10 * abs(x) ** 1.6, 26)], .0006, pittura(c, .14), z + .0010 + .0010 * k, .0001)
    piatta("Pane Dorato", OLEO, 0, .000, z + .001, 2.16, .360, pittura("cacao", .12))
    piatta("pane · friselle · pizzi", OLEO, 0, -.315, z + .001, 1.40, .125, pittura("cacao", .10))


@insegna("sanpancrazio_galeoni")
def f():
    """Ottica: un galeone che al posto delle vele ha le lenti."""
    strada((3.2, 1.5))
    leg = vero("stained_pine", 1.2, tinge=(.34, .16, .07), forza=.6, luce=1.2)
    scu, ott = pittura("cacao", .15, legno=True), metallo("ottone", .20, .1, .25)
    for x, h in ((-.72, .690), (0, .715), (.72, .690)):
        scatola(.036, h + .10, .030, scu, x, h - (h + .10) / 2, .010, .006)
    for i, (x, q) in enumerate(((-.72, .235), (0, .265), (.72, .235))):
        y = .400 if i != 1 else .405
        sagomato(anello(q * 1.18, q, .034, 80), .034, ott, .046, .010, x, y)
        sagomato([ovale(q * 1.18 - .030, q - .030, 80)], .010, liscio((.40, .62, .70), .06, 1., 0), .052, .002, x, y)
        sagomato([goccia(-.12, -.02, .20, .045, 52)], .0008, liscio((.80, .90, .93), .2, .5, 0), .0625, .0001, x, y)
    scafo = [(-1.44, .260), (-1.20, .215), (-1.10, .080), (-.60, .050), (.60, .050), (1.06, .080), (1.14, .200), (1.45, .270)] + curva([(1.45, .270), (1.30, -.180), (1.02, -.460), (.50, -.560), (-.60, -.560), (-1.08, -.470), (-1.32, -.150), (-1.44, .260)], False, 6)[1:-1]
    z = pannello(margine([scafo], 0, .012)[0], leg, .060, .084, smusso=.012)
    for y in (.0, -.500):
        for q in dentro([rett(3.0, .022) if y == 0 else [(-1.5, y - .011), (1.5, y - .011), (1.5, y + .011), (-1.5, y + .011)]], max(margine([scafo], -.016, .004), key=len)):
            sagomato([[(a, b) for a, b in q]], .010, ott, z - .002, .003)
    piatta("GALEONI", META, 0, -.190, z, 1.78, .240, pittura("oro", .04, lucido=.4), grasso=.005)
    piatta("occhiali · lenti", PLAYFAIR, 0, -.395, z, 1.02, .100, pittura("crema", .04), peso=700)


costruisci_tutte()
