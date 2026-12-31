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
    piatta("moda donna · uomo", JOSEFINO, 0, -.330, .0905, .88, .084, pittura("crema", .02))


costruisci_tutte()
