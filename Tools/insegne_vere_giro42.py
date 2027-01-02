"""Le insegne di Galatone, seconda parte (quarantaduesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("galatone_vico_107")
def f():
    """Bistrot: il vicolo in miniatura: due case storte, i panni stesi e il lampione acceso."""
    strada((3.2, 1.85))
    for s, c, w in ((-1, "ocra", .560), (1, "cipria", .600)):
        x = s * 1.130
        m = lambda p: gi([(x + s * u, v) for u, v in p])
        z = pannello(m([(-.290, -.880), (.290, -.880), (.290, .720), (-.230, .800)]), granuloso(col(c), tuple(v * .86 for v in col(c)), 30, .003, .9), .060, .012, smusso=.014)
        pannello(m([(-.270, .760), (.320, .680), (.320, .760), (-.270, .850)]), pittura("mattone", .08), .090, .012, smusso=.020)
        for u, v in ((-.110, .420), (.140, .400), (.140, -.080)):
            zf = pannello(rett(.150, .220, .01), pittura("notte", 0, lucido=.5), .004, z, x=x + s * u, y=v, smusso=.001)
            for e in (-1, 1):
                pannello(rett(.060, .230, .008), pittura("bosco", .05), .012, z, x=x + s * u + e * .100, y=v, smusso=.004)
        pannello(rett(.200, .360, .01), vero("wood_table_worn", 1., tinge=(.48, .28, .16), luce=1.2), .014, z, x=x - s * .110, y=-.690, smusso=.004)
    tubo([(-.870, .600, .050), (-.300, .500, .050), (.300, .500, .050), (.870, .600, .050)], .008, corda_())
    for x, y, c, t in ((-.560, .520, "carminio", 0), (-.220, .470, "celeste", 1), (.140, .460, "bianco", 0), (.480, .500, "giallo", 1)):
        if t:
            pannello(gi([(x - .110, y), (x + .110, y), (x + .120, y - .260), (x + .020, y - .260), (x, y - .120), (x - .020, y - .260), (x - .120, y - .260)]), stoffa(c), .014, .046, smusso=.005)
        else:
            pannello(gi([(x - .080, y), (x + .080, y), (x + .190, y - .080), (x + .140, y - .150), (x + .090, y - .110), (x + .090, y - .270), (x - .090, y - .270), (x - .090, y - .110), (x - .140, y - .150), (x - .190, y - .080)]), stoffa(c), .014, .046, smusso=.005)
    zt = pannello(rett(1.640, .760, .03), pittura("crema", .08, lucido=.7), .034, .030, y=-.240, filo=pittura("blu", .03), dentro=.030, spesso=.016, smusso=.008)
    piatta("Vico 107", ALFA, 0, -.150, zt, 1.34, .260, pittura("blu", .03))
    piatta("ciceri e tria · orecchiette", OSWALD, 0, -.460, zt, 1.36, .110, pittura("bordeaux", .02))


@insegna("galatone_eureka")
def f():
    """Panificio: la vasca d'Archimede, e dentro galleggia una pagnotta. Trovato: pane col peso giusto."""
    strada((3.2, 1.8))
    bi = pittura("panna", .06, lucido=.9)
    for x, y, q in ((-1.060, .660, .050), (-.860, .780, .030), (1.040, .700, .044), (.880, .800, .026)):
        pannello(poligono(24, q), pittura("celeste", .0, lucido=1.), .040, .012, x=x, y=y, smusso=.018)
    pa = granuloso((.84, .58, .28), (.58, .33, .12), 7, .008, .7)
    zp = pannello(gi(curva([(-.620, .260), (-.560, .560), (-.200, .740), (.260, .730), (.580, .540), (.640, .260)])), pa, .090, .030, smusso=.040)
    for k in range(3):
        u = -.260 + .250 * k
        tubo([(u - .05, .420, zp - .004), (u + .06, .660, zp - .010)], .018, pittura("crema", 0), morbido=False)
    o = [(-1.160, .100)] + [(-1.160 + 2.32 * j / 50, .350 + .030 * math.sin(j * .8)) for j in range(51)] + [(1.160, .100)]
    pannello(gi(o), pittura("celeste", .05, lucido=.9), .050, .076, smusso=.014)
    for s in (-1, 1):
        pannello(gi(curva([(s * .700, -.560), (s * .900, -.560), (s * .980, -.780), (s * .860, -.820), (s * .740, -.760)])), metallo("ottone", .2, .1, .1), .100, .014, smusso=.034)
    z = pannello(gi(raccorda([(0, .240), (1.340, .240), (1.200, -.300), (.860, -.640), (-.860, -.640), (-1.200, -.300), (-1.340, .240), (0, .240)], .16)), bi, .120, .014, smusso=.050)
    pannello(rett(2.86, .110, .05), bi, .150, .014, y=.250, smusso=.046)
    piatta("Eureka!", LILITA, 0, -.060, z, 1.40, .310, pittura("blu", .03))
    piatta("pane di grano duro · taralli", LILITA, 0, -.400, z, 1.56, .120, pittura("carminio", .02))


@insegna("galatone_le_buduar")
def f():
    """Boutique: il paravento, con una calza di seta appesa sopra. Un attimo che esco."""
    strada((3.2, 1.8))
    oro_ = metallo("oro", .2, .1, .1)
    for k in range(3):
        x = -.930 + .930 * k
        a = gi([(x - .440, -.760), (x + .440, -.760)] + [(x + .440 * math.cos(math.radians(g)), .440 + .260 * math.sin(math.radians(g))) for g in range(0, 181, 9)])
        z = pannello(a, vero("lacquered_cherry_wood", .5, tinge=(.44, .20, .10), lucido=.5), .060 + .020 * (k == 1), .012, smusso=.022)
        pannello(largo_(a, -.060), stoffa("bordeaux" if k == 1 else "cipria"), .010, z, smusso=.003)
    for s in (-1, 1):
        for y in (.300, -.500):
            pannello(rett(.050, .130, .01), oro_, .100, .014, x=s * .465, y=y, smusso=.012)
        figura_("rose", s * .930, -.440, .083, .340, pittura("bordeaux", .02), d=.010)
    ca = pittura("nero", .0, lucido=.3)
    pannello(gi(curva([(1.040, .760), (1.190, .760), (1.200, .300), (1.190, .080), (1.330, -.020), (1.300, -.110), (1.060, -.060), (1.050, .300)])), ca, .020, .094, smusso=.008)
    pannello(rett(.170, .090, .03), ca, .030, .092, x=1.115, y=.740, smusso=.010)
    targa(0, -.060, 2.10, .620, "nero", "ocra", (("Le Buduàr", PLAYBALL, .080, 1.60, .250, "crema"), ("moda donna", YESEVA, -.195, .84, .100, "ocra")), z=.110)


@insegna("galatone_il_quadrato")
def f():
    """Tabacchi: il disegno tecnico del quadrato, con le quote. Il lato è un metro, il resto è teoria."""
    strada((3.2, 1.75))
    z = pannello(rett(2.86, 1.580, .02), pittura("blu", .10, lucido=.1), .030, .012, filo=pittura("celeste", .0), dentro=.040, spesso=.010, smusso=.006)
    li = pittura("celeste", 0)
    for k in range(1, 18):
        scatola(.003, 1.480, .0004, li, -1.380 + .1533 * k, 0, z, 0)
    for k in range(1, 9):
        scatola(2.740, .003, .0005, li, 0, -.740 + .1644 * k, z, 0)
    cr = pittura("crema", 0)
    x, y, q = -.760, .060, .450
    sagomato([spostata(rett(2 * q, 2 * q, .001), x, y), spostata(rett(2 * q - .050, 2 * q - .050, .001), x, y)[::-1]], .004, cr, z + .0008, .0006)
    tubo([(x - q, y - q, z + .003), (x + q, y + q, z + .003)], .004, cr, morbido=False)
    for s in (-1, 1):
        sagomato([gi(riga([(x + s * (q - .120), y + s * (q - .03)), (x + s * (q - .120), y + s * (q - .120)), (x + s * (q - .03), y + s * (q - .120))], .012))], .003, cr, z + .001, .0004)
        pannello(gi([(x + s * q, y - q - .110), (x + s * (q - .070), y - q - .086), (x + s * (q - .070), y - q - .134)]), cr, .003, z + .001, smusso=.0005)
    scatola(2 * q - .1, .010, .003, cr, x, y - q - .110, z + .001, 0)
    piatta("1,00 m (circa)", CAVEAT, x, y - q - .205, z + .001, None, .100, pittura("giallo", 0), grasso=.003)
    pannello(spostata(rett(.560, .100, .01), x, y, 45), pittura("bianco", 0), .008, z + .008, smusso=.002)
    for u, l, c, k in ((.215, .130, "arancio", 1), (-.300, .040, "carminio", 2)):
        pannello(spostata(rett(l, .1006, .004), x + u * .7071, y + u * .7071, 45), pittura(c, 0), .0085 + .0004 * k, z + .008, smusso=.001)
    piatta("Il", JOSEFINO, .600, .430, z + .001, None, .160, cr, grasso=.006)
    piatta("Quadrato", JOSEFINO, .600, .130, z + .001, 1.34, .270, cr, grasso=.010)
    piatta("sali e tabacchi", JOSEFINO, .600, -.300, z + .001, 1.20, .150, pittura("giallo", 0), grasso=.005)


@insegna("galatone_valenti")
def f():
    """Parrucchiere: la freccia di Cupido, che dalla parte delle penne ha due pettini."""
    strada((3.2, 1.55))
    y = .120
    tubo([(-1.400, y, .040), (1.200, y, .040)], .032, metallo("oro", .15, .1, .1), morbido=False)
    pannello(gi([(1.440, y), (1.130, y + .170), (1.190, y), (1.130, y - .170)]), metallo("oro", .15, .1, .1), .060, .012, smusso=.024)
    pe = plastica("fucsia", .1, .9)
    for s in (-1, 1):
        for k in range(12):
            u = -1.380 + .050 * k
            pannello(gi([(u - .014, y + s * .030), (u + .014, y + s * .030), (u - .110 + .007, y + s * .330), (u - .110 - .007, y + s * .330)]), pe, .034, .030, smusso=.010)
        pannello(gi([(-1.420, y + s * .030), (-.800, y + s * .030), (-.820, y + s * .110), (-1.440, y + s * .110)]), pe, .050, .030, smusso=.014)
    c = gi(curva([(.120, .400), (.420, .700), (.860, .640), (.980, .300), (.760, -.120), (.120, -.640), (-.520, -.120), (-.740, .300), (-.620, .640), (-.180, .700)], True, 8))
    z = pannello(c, pittura("carminio", .06, lucido=.9), .110, .050, smusso=.050)
    piatta("Valentì", LOBSTER, .120, .180, z, 1.20, .360, pittura("crema", .04))
    piatta("taglio · piega", LOBSTER, .120, -.150, z, .80, .130, pittura("giallo", .02))


@insegna("galatone_miro_miro")
def f():
    """Caffetteria: il quadro astratto: a guardarlo bene c'è una tazzina, una luna e un cornetto."""
    strada((3.2, 1.75))
    z = pannello(rett(2.86, 1.560, .01), pittura("crema", .14, lucido=.1), .034, .012, smusso=.008)
    ne = pittura("nero", 0)
    d = .004
    def forma(p, c, k, x=0, y=0):
        sagomato([gi(p)], d, pittura(c, 0), z + .0009 * k, .0008, x, y)
    forma(curva([(-1.180, .020), (-.520, .060), (-.560, -.300), (-.820, -.460), (-1.100, -.320)]), "blu", 1)
    forma(curva([(-1.180, .020), (-.860, .040), (-.840, -.200), (-1.100, -.240)]), "carminio", 2)
    segno([(-.540, -.020), (-.340, .020), (-.320, -.180), (-.580, -.230)], .034, ne, z + .003)
    segno([(-1.300, -.540), (-.860, -.580), (-.340, -.520)], .030, ne, z)
    segno([(-.960, .100), (-1.060, .260), (-.880, .380), (-.980, .560)], .016, ne, z)
    segno([(-.780, .100), (-.700, .240), (-.820, .340)], .016, ne, z)
    forma(poligono(30, .090), "giallo", 1, -.980, .600)
    forma(curva([(-.420, .660), (-.240, .560), (-.200, .380), (-.300, .250), (-.300, .420), (-.460, .560)]), "giallo", 1)
    for x, y, q, c in ((1.240, .560, .080, "carminio"), (1.240, -.540, .050, "blu"), (.120, -.620, .040, "giallo"), (-.100, .100, .034, "nero")):
        forma(poligono(26, q), c, 1, x, y)
    segno([(1.240, .480), (1.300, .200), (1.200, .0), (1.300, -.300), (1.240, -.490)], .012, ne, z)
    for g in (0, 45, 90, 135):
        c, s = .085 * math.cos(math.radians(g)), .085 * math.sin(math.radians(g))
        sagomato([gi(riga([(.100 - c, .610 - s), (.100 + c, .610 + s)], .012))], d, ne, z + .0004 * g / 45, .0004)
    piatta("Mirò", KNEWAVE, .420, .270, z + .005, None, .310, pittura("nero", .0))
    piatta("Mirò", KNEWAVE, .640, -.110, z + .005, None, .310, pittura("carminio", .0))
    piatta("caffè · cornetti · pasticciotti", KNEWAVE, .480, -.420, z + .005, 1.24, .110, pittura("blu", .0))


costruisci_tutte()
