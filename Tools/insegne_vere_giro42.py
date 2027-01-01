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


@insegna("galatone_vale_la_pena")
def f():
    """Parrucchiere: la finestra della cella, con le sbarre piegate e la corda di trecce per scendere."""
    strada((3.2, 1.8))
    x = -.920
    pi = granuloso((.82, .78, .70), (.70, .66, .58), 26, .004, .9)
    pannello(rett(1.060, 1.100, .02), pi, .090, .012, x=x, y=.240, smusso=.026)
    z = pannello(rett(.820, .820, .01), pittura("notte", 0, lucido=0), .006, .100, x=x, y=.260, smusso=.001)
    sagomato([poligono(36, .100)], .004, pittura("giallo", 0), z, .001, x + .050, .480)
    fe = metallo("acciaio", .3, .15, .1)
    for u, c in ((-.300, 0), (-.120, -.130), (.120, .130), (.300, 0)):
        tubo([(x + u, -.160, .130), (x + u + c * .6, .060, .134), (x + u + c, .260, .136), (x + u + c * .6, .460, .134), (x + u, .680, .130)], .030, fe)
    pannello(rett(1.180, .100, .02), pi, .150, .012, x=x, y=-.250, smusso=.028)
    for k in range(6):
        for s in (-1, 1):
            pannello(spostata(ovale(.080, .050, 24), x + .030 * s, -.300 - .084 * k, 90 - s * 36), pittura("ocra" if s > 0 else "giallo", .03, lucido=.4), .060, .150 + .002 * k + .008 * (s > 0), smusso=.024)
    pannello(rett(.110, .040, .015), stoffa("carminio"), .070, .170, x=x, y=-.790, smusso=.016)
    targa(.640, -.020, 1.60, .900, "notte", "ocra", (("Vale la Pena", SANSITA, .120, 1.40, .260, "crema"), ("taglio · colore · piega", SANSITA, -.230, 1.34, .120, "giallo")))


@insegna("galatone_la_moda_di_ieri")
def f():
    """Abbigliamento: i pantaloni a zampa d'elefante. Passa un po', e vedi che tornano."""
    strada((3.2, 1.8))
    x = -.920
    je = stoffa("blu")
    for s in (-1, 1):
        m = lambda p: gi([(x + s * u, v) for u, v in p])
        z = pannello(m([(.004, .560), (.300, .600), (.290, .100), (.300, -.240), (.520, -.780), (.040, -.780), (.090, -.240), (.050, .200)]), je, .080, .012, smusso=.032)
        sagomato([m(riga([(.262, .540), (.250, .100), (.262, -.240), (.462, -.740)], .010))], .002, pittura("ocra", 0), z, .0005)
        sagomato([m(riga([(.070, -.720), (.490, -.720)], .010))], .002, pittura("ocra", 0), z, .0005)
        pannello(stella(x + s * .270, -.560, 8, .110, .060), pittura("giallo", .02), .008, z, smusso=.002)
        sagomato([poligono(20, .040)], .004, pittura("carminio", 0), z + .008, .001, x + s * .270, -.560)
        segno([(x + s * .060, .470), (x + s * .140, .380), (x + s * .260, .360)], .010, pittura("ocra", 0), z, .002)
    pannello(rett(.640, .110, .02), pittura("marrone", .08, lucido=.4), .100, .014, x=x, y=.640, smusso=.024)
    sagomato([rett(.170, .150, .03), rett(.100, .080, .015)[::-1]], .024, metallo("ottone", .15, .1, .1), .114, .008, x, .640)
    targa(.620, -.020, 1.64, .920, "arancio", "crema", (("La Moda", SHRIK, .240, 1.16, .220, "crema"), ("di Ieri", SHRIK, -.020, None, .220, "marrone"), ("moda donna · uomo", SHRIK, -.310, 1.30, .125, "marrone")))


@insegna("galatone_franco_e_sincero")
def f():
    """Gioielleria: la bilancia dell'orafo, in pari: da una parte l'oro, dall'altra l'argento."""
    strada((3.2, 1.8))
    ot = metallo("ottone", .2, .1, .1)
    tubo([(0, .000, .050), (0, .740, .050)], .034, ot, morbido=False)
    pannello(poligono(30, .060), ot, .080, .020, y=.800, smusso=.030)
    tubo([(-1.120, .600, .060), (-.560, .680, .064), (0, .660, .066), (.560, .680, .064), (1.120, .600, .060)], .028, ot)
    for s, me in ((-1, metallo("oro", .1, .08, .08)), (1, metallo("acciaio", .1, .06, .06))):
        x = s * 1.120
        for u in (-.270, 0, .270):
            tubo([(x, .600, .060), (x + u, .220, .060)], .007, ot, morbido=False)
        pannello(gi(curva([(x - .310, .220), (x + .310, .220), (x + .190, .100), (x - .190, .100)])), ot, .100, .020, smusso=.030)
        sagomato([spostata(poligono(44, .130), x - .060, .330), spostata(poligono(44, .096), x - .060, .330)[::-1]], .030, me, .034, .012)
        pannello(gi([(x + .020, .250), (x + .200, .250), (x + .170, .330), (x + .050, .330)]), me, .060, .034, smusso=.016)
    targa(0, -.420, 2.86, .800, "bosco", "ocra", (("Franco e Sincero", CINZEL, .100, 2.44, .240, "crema"), ("oro · argento", CINZEL, -.235, 1.20, .130, "giallo")))


@insegna("galatone_giardiniera")
def f():
    """Bar: il vaso della giardiniera: carote, peperoni, cetriolini, e la sediolina non c'entrava."""
    strada((3.2, 1.8))
    x = -.920
    z = pannello(rett(.920, 1.220, .14), liscio((.84, .92, .88), .05, 1., 0), .060, .012, x=x, y=-.140, smusso=.024)
    fo = spostata(rett(.840, 1.120, .11), x, -.150)
    zf = pannello(fo, liscio((.88, .86, .60), .08, .9, .02), .006, z, smusso=.002)
    k = 0
    for u, v, t, g in ((-.260, .260, "c", 20), (.030, .250, "p", 0), (.280, .250, "g", -30), (-.280, .020, "v", 0), (.0, .0, "c", -35), (.270, .010, "r", 0), (-.240, -.240, "g", 40), (.050, -.260, "v", 0), (.290, -.240, "c", 60), (-.270, -.500, "r", 0), (.010, -.500, "g", -10), (.260, -.500, "p", 0)):
        X, Y, zz = x + u, v, zf + .0006 * k
        k += 1
        if t == "c":
            zc = pannello(poligono(10, .105), pittura("arancio", .03, lucido=.6), .034, zz, x=X, y=Y, smusso=.012)
            sagomato([stella(0, 0, 7, .060, .030)], .003, pittura("giallo", 0), zc, .0005, X, Y)
        elif t in "pr":
            a = gi(curva([(X - .110, Y - .060), (X - .090, Y + .090), (X, Y + .060), (X + .090, Y + .100), (X + .120, Y - .050), (X + .040, Y - .110), (X - .040, Y - .100)]))
            pannello(a, pittura("giallo" if t == "p" else "rosso", .02, lucido=.9), .036, zz, smusso=.015)
        elif t == "g":
            pannello(spostata(ovale(.135, .060, 26, .8), X, Y, g), pittura("oliva", .04, lucido=.7), .046, zz, smusso=.020)
        else:
            for j in range(7):
                a = 2 * math.pi * j / 6
                q = (0, 0) if j == 6 else (.062 * math.cos(a), .062 * math.sin(a))
                pannello(poligono(16, .050), pittura("panna", .03, lucido=.2), .040, zz + .0003 * j, x=X + q[0], y=Y + q[1], smusso=.018)
    pannello(rett(.860, .170, .03), metallo("ottone", .2, .1, .1), .120, .012, x=x, y=.560, smusso=.030)
    for k in range(17):
        scatola(.012, .130, .004, pittura("ocra", 0), x - .384 + .048 * k, .560, .132, .001)
    targa(.620, -.040, 1.64, .880, "bosco", "crema", (("Giardiniera", SANSITA, .110, 1.40, .270, "crema"), ("caffè leccese · rustici", SANSITA, -.230, 1.32, .125, "giallo")), legno=True)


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


@insegna("galatone_la_pizzeria_mia")
def f():
    """Pizzeria: la pizza con la bandierina piantata in mezzo, come sulla luna. Mia, e basta."""
    strada((3.2, 1.8))
    x = -.860
    cr = granuloso((.86, .58, .26), (.60, .32, .10), 7, .008, .8)
    pannello(spostata(ovale(.680, .400, 70), x, -.300), cr, .090, .012, smusso=.040)
    z = pannello(spostata(ovale(.560, .300, 70), x, -.290), granuloso((.72, .13, .05), (.58, .09, .03), 14, .003, .4), .008, .096, smusso=.002)
    for k, (u, v) in enumerate(((-.340, .050), (-.120, -.190), (.180, -.150), (.360, .060), (.060, .170), (-.180, .160))):
        pannello(spostata(ovale(.090, .052, 10), x + u, -.290 + v, 20 * k), liscio((.94, .91, .84), .3, .6, 0), .012, z - .001, smusso=.005)
    tubo([(x - .020, -.290, .100), (x - .020, .800, .100)], .022, vero("oak_veneer_01", .5, tinge=(.76, .54, .32)), morbido=False)
    zb = pannello(gi(curva([(x, .780), (x + .260, .820), (x + .520, .740), (x + .680, .780)], False, 6) + curva([(x + .680, .400), (x + .520, .360), (x + .260, .440), (x, .400)], False, 6)), pittura("bosco", .04, lucido=.3), .020, .090, smusso=.007)
    piatta("mia!", CAVEAT, x + .340, .590, zb, None, .190, pittura("crema", 0), grasso=.006)
    targa(.680, -.140, 1.50, .980, "bordeaux", "crema", (("La Pizzerìa", LOBSTER, .250, 1.26, .230, "crema"), ("Mia", LOBSTER, -.050, None, .250, "giallo"), ("pizze · calzoni", LOBSTER, -.350, 1.10, .130, "crema")), z=.014)


@insegna("galatone_smoc_art")
def f():
    """Tabacchi: il cavalletto del pittore, e sulla tela c'è il fumo, che ogni tanto cambia da solo."""
    strada((3.2, 1.85))
    x = -.920
    le = vero("oak_veneer_01", .6, tinge=(.74, .52, .30), luce=1.1)
    for p in (((x, .860), (x - .420, -.860)), ((x, .860), (x + .420, -.860)), ((x, .860), (x, -.700))):
        tubo([(p[0][0], p[0][1], .030), (p[1][0], p[1][1], .030)], .030, le, morbido=False)
    pannello(rett(1.060, .070, .015), le, .110, .030, x=x, y=-.510, smusso=.020)
    z = pannello(rett(.960, 1.060, .01), stoffa("crema"), .050, .060, x=x, y=.060, smusso=.010)
    z2 = pannello(rett(.880, .980, .01), pittura("notte", .04, lucido=.1), .002, z, x=x, y=.060, smusso=.0005)
    for k, (c, u) in enumerate((("celeste", -.05), ("crema", .0), ("lilla", .05))):
        segno([(x - .100 + u, -.290), (x - .220 + u, -.100), (x + .100 + u, .060), (x - .120 + u, .240), (x + .060 + u, .400), (x + .020 + u, .500)], .034 - .006 * k, pittura(c, 0), z2 + .0012 * k, .003)
    scatola(.300, .060, .010, pittura("crema", 0), x - .050, -.330, z2 + .004, .002)
    LUCI.append(sagomato([rett(.050, .060, .008)], .010, acceso((1., .30, .08), 1.), z2 + .004, .002, x + .126, -.330))
    targa(.620, .0, 1.62, .900, "blu", "crema", (("Smoc Art", KNEWAVE, .110, 1.36, .290, "crema"), ("sali e tabacchi", KNEWAVE, -.240, 1.16, .130, "giallo")))
    for k, c in enumerate(("carminio", "giallo", "verde", "lilla")):
        pannello(gi(curva([(.080 + .36 * k, -.640), (.200 + .36 * k, -.600), (.300 + .36 * k, -.650), (.240 + .36 * k, -.730), (.120 + .36 * k, -.740)])), pittura(c, .0, lucido=1.), .026, .012, smusso=.011)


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


@insegna("galatone_la_martinica")
def f():
    """Salumeria: il salame giovane, appena arrivato dall'isola: cappello di paglia e fiore."""
    strada((3.2, 1.75))
    x = .960
    sa = granuloso((.68, .26, .18), (.90, .70, .62), 26, .005, .5)
    z = pannello(rett(.540, 1.440, .260), sa, .130, .014, x=x, y=-.060, smusso=.060)
    pa = granuloso((.92, .78, .46), (.80, .64, .32), 40, .005, .9)
    pannello(gi(curva([(x - .300, .440), (x - .260, .680), (x, .760), (x + .260, .680), (x + .300, .440)])), pa, .160, .016, smusso=.054)
    pannello(rett(.580, .090, .02), stoffa("carminio"), .166, .018, x=x, y=.470, smusso=.022)
    pannello(ovale(.500, .090, 44), pa, .170, .020, x=x, y=.385, smusso=.036)
    figura_("daisy", x - .210, .540, .182, .220, pittura("bianco", 0), d=.014)
    occhi(x, .190, .100, .048, z, (-.008, 0))
    segno([(x - .130, .010), (x, -.060), (x + .130, .010)], .026, pittura("bordeaux", 0), z)
    for k in range(9):
        u = x - .240 + .060 * k
        pannello(poligono(8, .042), pittura(("fucsia", "giallo", "bianco")[k % 3], .02), .030, z - .014 + .0007 * k, x=u, y=-.260 - .050 * math.sin(math.pi * k / 8), smusso=.010)
    for y in (-.520, -.650):
        tubo([(x - .260 + .08 * (y < -.6), y, .080), (x, y, .152), (x + .260 - .08 * (y < -.6), y, .080)], .011, corda_())
    targa(-.580, -.020, 1.66, .900, "verde", "giallo", (("La Martinica", SANCREEK, .120, 1.46, .270, "crema"), ("salumi · formaggi · pane", SANCREEK, -.230, 1.44, .120, "giallo")), legno=True)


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


@insegna("galatone_gioli")
def f():
    """Estetica: la paperella di gomma che si gode la schiuma, con l'asciugamano in testa."""
    strada((3.2, 1.7))
    x = -.880
    gi_ = pittura("giallo", .03, lucido=.9)
    pannello(gi(curva([(x - .520, .060), (x - .420, -.120), (x - .100, -.060), (x + .140, -.060), (x + .400, .060), (x + .420, -.240), (x + .240, -.480), (x - .300, -.480), (x - .500, -.240)])), gi_, .110, .020, smusso=.050)
    pannello(gi(curva([(x - .280, -.120), (x, -.110), (x + .060, -.260), (x - .140, -.360), (x - .300, -.280)])), pittura("ocra", .03, lucido=.8), .030, .124, smusso=.014)
    z = pannello(poligono(50, .300), gi_, .110, .034, x=x + .160, y=.200, smusso=.050)
    pannello(gi(curva([(x + .420, .240), (x + .600, .210), (x + .640, .140), (x + .540, .090), (x + .410, .110)])), pittura("arancio", .02, lucido=.8), .090, .030, smusso=.032)
    segno([(x + .180, .250), (x + .240, .210), (x + .310, .250)], .022, pittura("nero", 0), z - .004)
    asc = stoffa("celeste")
    pannello(gi(curva([(x - .140, .320), (x + .060, .460), (x + .300, .470), (x + .460, .330), (x + .420, .560), (x + .260, .700), (x + .020, .690), (x - .120, .540)])), asc, .130, .040, smusso=.050)
    pannello(spostata(ovale(.150, .090, 30), x + .020, .600, 40), asc, .060, .150, smusso=.026)
    r = random.Random(9)
    for k in range(30):
        u = -.540 + 1.08 * k / 29
        q = r.uniform(.080, .135)
        pannello(poligono(26, q), pittura("bianco", .0, lucido=.6), .070, .060 + .0011 * ((k * 7) % 30), x=x + u, y=-.600 + r.uniform(-.06, .10), smusso=.030)
    targa(.700, .040, 1.48, .840, "fucsia", "crema", (("Giolì", LECKERLI, .110, 1.06, .300, "crema"), ("bellezza · benessere", SANSITA, -.235, 1.22, .120, "giallo")))


@insegna("galatone_ideale_o_quasi")
def f():
    """Bar: la tazzina ideale, disegnata con la riga; e accanto quella vera, sbeccata e storta."""
    strada((3.2, 1.8))
    zc = pannello(rett(1.300, .980, .02), pittura("blu", .06, lucido=.1), .024, .012, x=-.760, y=.320, smusso=.006)
    cr = pittura("crema", 0)
    x, y = -.800, .330
    T = [(x - .330, y + .230), (x + .330, y + .230), (x + .260, y - .100), (x + .130, y - .230), (x - .130, y - .230), (x - .260, y - .100), (x - .330, y + .230)]
    tubo([(u, v, zc + .003) for u, v in T], .008, cr, morbido=False)
    tubo([(x + .300, y + .140, zc + .003), (x + .470, y + .140, zc + .003), (x + .470, y - .040, zc + .003), (x + .275, y - .040, zc + .003)], .008, cr, morbido=False)
    tubo([(x - .420, y - .300, zc + .003), (x + .420, y - .300, zc + .003)], .008, cr, morbido=False)
    for k in range(11):
        scatola(.008, .050, .002, pittura("celeste", 0), x, y + .400 - .080 * k, zc, 0)
    for s in (-1, 1):
        scatola(.008, .100, .002, cr, x + s * .330, y + .330, zc, 0)
    scatola(.660, .006, .002, cr, x, y + .340, zc, 0)
    X, Y = .760, .330
    bi = pittura("bianco", .05, lucido=.9)
    m = lambda p: gi(spostata(p, X, Y, -9))
    pannello(m(spostata(ovale(.460, .065, 40), 0, -.330)), bi, .080, .012, smusso=.028)
    sagomato([m(spostata(ovale(.150, .150, 30), .350, .030, 20)), m(spostata(ovale(.090, .095, 30), .345, .030, 20))[::-1]], .036, bi, .040, .016)
    z = pannello(m([(-.360, .270), (-.150, .280), (-.100, .200), (-.050, .240), (0, .190), (.040, .270), (.350, .260), (.320, .020), (.190, -.210), (.080, -.290), (-.120, -.290), (-.250, -.170), (-.340, .040)]), bi, .110, .020, smusso=.046)
    segno(spostata([(-.040, .180), (.030, .080), (-.030, .0), (.060, -.100)], X, Y, -9), .010, pittura("grigio", 0), z, .001)
    pannello(spostata(ovale(.080, .030, 14), X - .060, Y - .120, 30), pittura("marrone", .0), .002, z, smusso=.0005)
    for k, u in enumerate((-.14, .06)):
        tubo([(X + u, .660, .050), (X + u + .04, .710, .050), (X + u - .02, .770, .050), (X + u + .03, .840, .050)], .014, pittura("bianco", 0))
    targa(0, -.520, 2.86, .640, "bosco", "crema", (("Ideale o Quasi", OLEO, .080, 2.00, .250, "crema"), ("colazioni · aperitivi", OLEO, -.190, 1.40, .125, "giallo")), legno=True, z=.030)


@insegna("galatone_schiuma_e_vapore")
def f():
    """Lavanderia: la locomotiva a vapore, che dal camino butta bolle di sapone."""
    strada((3.2, 1.9))
    for y in (-.060, -.110):
        tubo([(-1.420, y, .030), (1.420, y, .030)], .012, metallo("acciaio", .3), morbido=False)
    figura_("steam-locomotive", .760, .360, .030, .980, pittura("petrolio", .05, lucido=.6), d=.070)
    r = random.Random(14)
    for k in range(20):
        t = k / 19
        x, y = .280 - 1.60 * t, .620 + .120 * math.sin(k * 1.5) - .1 * t
        q = .050 + .120 * t * r.uniform(.6, 1.)
        b = pannello(poligono(36, q), liscio((.90, .96, 1.), .04, 1., .02), .050, .020 + .006 * (k % 7) + .0004 * k, x=x, y=y, smusso=min(.022, q * .4))
        sagomato([spostata(ovale(q * .24, q * .10, 14), x - q * .40, y + q * .40, 45)], .002, pittura("celeste", 0), b, .0005)
    for k, (x, y, q) in enumerate(((.460, .740, .120), (.640, .770, .130), (.840, .780, .130), (1.020, .760, .120), (.740, .680, .110), (.930, .670, .110), (1.060, .620, .090), (1.090, .520, .080), (.350, .790, .115))):
        b = pannello(poligono(36, q), liscio((.90, .96, 1.), .04, 1., .02), .050, .104 + .003 * k, x=x, y=y, smusso=.022)
        sagomato([spostata(ovale(q * .24, q * .10, 14), x - q * .40, y + q * .40, 45)], .002, pittura("celeste", 0), b, .0005)
    for x, c in ((-1.060, "carminio"), (-.540, "giallo"), (-.020, "celeste")):
        pannello(rett(.460, .230, .03), vero("oak_veneer_01", .6, tinge=(.74, .52, .32)), .080, .030, x=x, y=.130, smusso=.022)
        pannello(ovale(.210, .080, 30), stoffa(c), .060, .024, x=x, y=.260, smusso=.026)
        for s in (-1, 1):
            pannello(poligono(30, .070), pittura("nero", .05), .090, .034, x=x + s * .130, y=-.000, smusso=.024)
    targa(0, -.480, 2.86, .660, "petrolio", "crema", (("Schiuma e Vapore", LILITA, .095, 2.30, .250, "crema"), ("lavanderia · stireria", LILITA, -.175, 1.50, .120, "giallo")), z=.030)


@insegna("galatone_del_viale")
def f():
    """Barbiere: il palo a strisce che di mestiere fa il lampione del viale."""
    strada((3.2, 1.9))
    x = -1.020
    fe = pittura("bosco", .08, lucido=.6)
    pannello(rett(.420, .100, .02), fe, .130, .012, x=x, y=-.870, smusso=.026)
    pannello(rett(.300, .100, .03), fe, .120, .012, x=x, y=-.770, smusso=.030)
    pa = spostata(rett(.190, .900, .02), x, -.290)
    z = pannello(pa, pittura("bianco", .02, lucido=.9), .100, .020, smusso=.034)
    for k in range(6):
        y = -.800 + .200 * k
        ritaglia([gi([(x - .12, y), (x + .12, y + .110), (x + .12, y + .175), (x - .12, y + .065)])], largo_(pa, -.030), pittura("carminio" if k % 2 else "blu", .02, lucido=.9), z, .002, 0)
    pannello(rett(.280, .080, .03), fe, .120, .012, x=x, y=.200, smusso=.030)
    for s in (-1, 1):
        tubo([(x + s * .060, .240, .060), (x + s * .200, .260, .060), (x + s * .240, .360, .060), (x + s * .160, .400, .060)], .020, fe)
    LUCI.append(pannello(gi([(x - .130, .290), (x + .130, .290), (x + .200, .640), (x - .200, .640)]), acceso((1., .78, .40), .9), .080, .020, smusso=.024))
    for u0, u1 in ((-.130, -.200), (0, 0), (.130, .200)):
        tubo([(x + u0, .280, .100), (x + u1, .650, .100)], .014, fe, morbido=False)
    pannello(gi([(x - .260, .640), (x + .260, .640), (x + .100, .800), (x - .100, .800)]), fe, .110, .014, smusso=.034)
    pannello(poligono(20, .044), fe, .070, .020, x=x, y=.840, smusso=.022)
    targa(.400, -.060, 1.94, .900, "bordeaux", "ocra", (("Del Viale", BERK, .120, 1.50, .290, "crema"), ("barba · capelli", BERK, -.230, 1.14, .135, "giallo")), legno=True)


@insegna("galatone_la_pernice")
def f():
    """Pizzeria: la pernice fatta di un calzone, ben pasciuta, e non vola più."""
    strada((3.2, 1.65))
    x = -.820
    cr = granuloso((.86, .58, .26), (.62, .34, .12), 7, .008, .8)
    for u in (-.060, .120):
        tubo([(x + u, -.400, .050), (x + u + .020, -.680, .050)], .020, pittura("arancio", .02), morbido=False)
        for g in (-30, 0, 30):
            tubo([(x + u + .020, -.680, .050), (x + u + .100, -.700 - .0016 * g, .050)], .014, pittura("arancio", .02), morbido=False)
    pannello(gi(curva([(x + .260, .000), (x + .300, .400), (x + .340, .600), (x + .480, .660), (x + .600, .560), (x + .600, .360), (x + .560, .060)])), pittura("marrone", .05, lucido=.3), .090, .030, smusso=.040)
    pannello(gi(curva([(x + .400, .480), (x + .480, .560), (x + .570, .500), (x + .560, .300), (x + .440, .280)])), pittura("crema", .02), .012, .116, smusso=.004)
    sagomato([poligono(18, .026)], .006, pittura("nero", 0), .128, .001, x + .490, .470)
    pannello(gi(curva([(x + .580, .520), (x + .720, .460), (x + .590, .420)])), pittura("carminio", .02, lucido=.6), .050, .040, smusso=.016)
    a = gi([(x - .600 + 1.20 * k / 24, .180 + .010 * math.sin(k)) for k in range(25)] + [(x + .600 * math.cos(math.radians(g)), .180 + .620 * math.sin(math.radians(g))) for g in range(-6, -180, -7)])
    z = pannello(a, cr, .120, .020, smusso=.052)
    for k in range(13):
        g = -8 - 13.6 * k
        pannello(spostata(ovale(.076, .050, 20), x + .565 * math.cos(math.radians(g)), .180 + .580 * math.sin(math.radians(g)), g + 30), cr, .060, .110 + .0012 * k, smusso=.022)
    for k, (u, v) in enumerate(((-.300, .0), (-.120, -.040), (.060, -.020))):
        pannello(gi(curva([(x + u - .090, v + .090), (x + u + .080, v + .070), (x + u + .050, v - .120), (x + u - .060, v - .110)])), pittura("mattone", .03), .010, z + .0008 * k, smusso=.003)
    for k in range(3):
        pannello(gi(spostata(curva([(0, 0), (.13, .050), (.24, 0), (.13, -.050)]), x - .500, .120, 150 + 18 * k)), pittura("marrone", .05), .024, .022 + .004 * k, smusso=.008)
    targa(.720, -.010, 1.36, .900, "marrone", "crema", (("La Pernice", LECKERLI, .110, 1.18, .260, "crema"), ("pizze · rustici", LECKERLI, -.160, 1.00, .115, "giallo"), ("panzerotti", LECKERLI, -.315, None, .115, "giallo")))


@insegna("galatone_unicorno")
def f():
    """Barbiere: l'unicorno col corno a strisce del barbiere, e i baffi curatissimi."""
    strada((3.2, 1.9))
    x = -.940
    bi = pittura("bianco", .03, lucido=.5)
    co = gi([(x - .085, .400), (x + .085, .400), (x + .008, .900), (x - .008, .900)])
    zc = pannello(co, pittura("panna", .0, lucido=.9), .080, .050, smusso=.020)
    for k in range(4):
        y = .400 + .125 * k
        ritaglia([gi([(x - .12, y), (x + .12, y + .070), (x + .12, y + .120), (x - .12, y + .050)])], largo_(co, -.012), pittura("carminio" if k % 2 == 0 else "blu", 0, lucido=.9), zc, .002, 0)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .140, .360), (x + s * .200, .640), (x + s * .320, .580), (x + s * .290, .340)])), bi, .070, .020, smusso=.028)
        pannello(gi(curva([(x + s * .190, .400), (x + s * .220, .570), (x + s * .280, .540), (x + s * .260, .390)])), pittura("rosa", .02), .010, .086, smusso=.003)
    for k, c in enumerate(("fucsia", "viola", "celeste", "fucsia", "viola")):
        pannello(gi(spostata(curva([(0, .06), (.22, .12), (.46, .0), (.20, -.06), (0, -.06)]), x - .220, .440 - .190 * k, 200 + 6 * k)), pittura(c, .03, lucido=.5), .040, .014 + .004 * k, smusso=.016)
    z = pannello(gi(curva([(x - .290, .380), (x, .460), (x + .290, .380), (x + .300, .100), (x + .210, -.300), (x + .220, -.620), (x, -.780), (x - .220, -.620), (x - .210, -.300), (x - .300, .100)])), bi, .110, .030, smusso=.048)
    zm = pannello(gi(curva([(x - .200, -.420), (x, -.360), (x + .200, -.420), (x + .200, -.620), (x, -.750), (x - .200, -.620)])), pittura("cipria", .03, lucido=.3), .020, z - .006, smusso=.008)
    for s in (-1, 1):
        sagomato([ovale(.024, .034, 16)], .003, pittura("bordeaux", 0), zm, .0005, x + s * .080, -.480)
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.560), (.110, -.530), (.240, -.570), (.340, -.480), (.370, -.560), (.260, -.680), (.100, -.650), (0, -.610)])]), pittura("nero", .02, lucido=.5), .024, zm + (.002 if s > 0 else 0), smusso=.010)
    for s in (-1, 1):
        sagomato([ovale(.044, .060, 24)], .005, pittura("nero", 0, lucido=.9), z, .001, x + s * .165, .120)
        sagomato([poligono(14, .015)], .002, pittura("bianco", 0), z + .005, .0005, x + s * .165 + .014, .145)
        for g in (30, 60, 90):
            segno([(x + s * (.165 + .040 * math.cos(math.radians(g))), .120 + .055 * math.sin(math.radians(g))), (x + s * (.165 + .085 * math.cos(math.radians(g))), .120 + .110 * math.sin(math.radians(g)))], .010, pittura("nero", 0), z, .003)
    targa(.640, .020, 1.60, .860, "viola", "rosa", (("Unicorno", OLEO, .110, 1.34, .280, "crema"), ("barba · capelli", OLEO, -.235, 1.06, .135, "rosa")))


@insegna("galatone_ristorati")
def f():
    """Trattoria: la flebo di rosso attaccata alla bistecca. Dopo mezz'ora si rialzano tutti."""
    strada((3.2, 1.85))
    ac = metallo("acciaio", .15, .1, .08)
    x = -1.240
    tubo([(x, -.820, .040), (x, .800, .040)], .024, ac, morbido=False)
    tubo([(x - .10, .760, .040), (x, .820, .040), (x + .340, .820, .040), (x + .360, .760, .040)], .020, ac)
    pannello(rett(.420, .050, .02), ac, .080, .012, x=x + .060, y=-.830, smusso=.018)
    X = x + .340
    z = pannello(gi(raccorda([(X, .740), (X + .200, .740), (X + .200, .260), (X + .060, .140), (X - .060, .140), (X - .200, .260), (X - .200, .740), (X, .740)], .06)), liscio((.88, .93, .94), .05, 1., 0), .070, .020, smusso=.026)
    zr = pannello(gi(curva([(X - .160, .560), (X, .580), (X + .160, .560)], False, 5) + [(X + .160, .280), (X + .050, .180), (X - .050, .180), (X - .160, .280)]), pittura("bordeaux", .0, lucido=1.), .012, z, smusso=.004)
    pannello(rett(.220, .130, .01), pittura("bianco", 0), .004, zr, x=X, y=.400, smusso=.001)
    piatta("13%", OSWALD, X, .400, zr + .004, None, .080, pittura("nero", 0), peso=600)
    tubo([(X, .140, .060), (X + .020, -.040, .060), (X - .140, -.160, .070), (X - .040, -.300, .100), (X + .060, -.360, .130)], .016, pittura("bordeaux", 0, lucido=.9))
    ca = granuloso((.62, .18, .13), (.50, .12, .08), 16, .004, .5)
    a = gi(curva([(X - .420, -.440), (X - .300, -.220), (X + .020, -.260), (X + .300, -.200), (X + .480, -.400), (X + .340, -.660), (X + .040, -.640), (X - .240, -.760), (X - .440, -.660)]))
    pannello(a, pittura("panna", .04, lucido=.4), .090, .020, smusso=.040)
    zc = pannello(largo_(a, -.050), ca, .012, .104, smusso=.005)
    pannello(spostata(rett(.250, .060, .02), X + .080, -.360, 25), pittura("salmone", 0), .008, zc + .012, smusso=.002)
    sagomato([spostata(poligono(30, .080), X - .220, -.520), spostata(poligono(30, .045), X - .220, -.520)[::-1]], .012, pittura("panna", 0), zc, .004)
    targa(.680, -.020, 1.50, .880, "mattone", "crema", (("Ristorati", LOBSTER, .110, 1.24, .300, "crema"), ("carne alla brace", LOBSTER, -.240, 1.10, .135, "giallo")), legno=True)


@insegna("galatone_federico_ii")
def f():
    """Parrucchiere: la corona dell'imperatore, a otto punte, che per denti ha quelli del pettine."""
    strada((3.2, 1.75))
    oro_ = metallo("oro", .15, .1, .1)
    x = -.900
    for k in range(17):
        u = -.400 + .050 * k
        h = .640 if k % 4 == 0 else .500
        pannello(gi([(x + u - .019, -.100), (x + u + .019, -.100), (x + u * 1.14 + .007, h), (x + u * 1.14 - .007, h)]), oro_, .050, .040, smusso=.012)
        if k % 4 == 0:
            pannello(poligono(24, .048), pittura("panna", 0, lucido=1.), .060, .040, x=x + u * 1.14, y=h + .020, smusso=.024)
    z = pannello(gi(curva([(x - .480, -.060), (x, -.130), (x + .480, -.060)], False, 8) + curva([(x + .440, -.440), (x, -.520), (x - .440, -.440)], False, 8)), oro_, .110, .020, smusso=.036)
    for k, (c, n) in enumerate((("carminio", 4), ("blu", 8), ("verde", 4), ("blu", 8), ("carminio", 4))):
        u = -.340 + .170 * k
        pannello(spostata(poligono(n, .064), x + u, -.290 + .08 * (u / .4) ** 2 - .020, 45 if n == 4 else 22.5), pittura(c, 0, lucido=1.), .036, z - .002, smusso=.015)
    pannello(gi(curva([(x - .460, -.480), (x, -.560), (x + .460, -.480), (x + .440, -.640), (x, -.720), (x - .440, -.640)])), stoffa("bordeaux"), .090, .016, smusso=.036)
    targa(.640, -.030, 1.60, .900, "bordeaux", "ocra", (("Federico II", CINZEL, .110, 1.36, .230, "crema"), ("taglio · piega", CINZEL, -.240, 1.06, .125, "ocra")))


@insegna("galatone_vitello")
def f():
    """Pasticceria: il vitello d'oro sul piedistallo di pan di spagna. Qui si adora, poi si mangia."""
    strada((3.2, 1.8))
    x = -.880
    figura_("cow", x, .340, .050, .980, metallo("oro", .12, .1, .1), d=.070)
    pannello(poligono(28, .070), pittura("carminio", 0, lucido=1.), .070, .060, x=x - .060, y=.640, smusso=.030)
    tubo([(x - .050, .690, .100), (x + .020, .740, .100)], .010, pittura("bosco", 0))
    pg = granuloso((.90, .70, .36), (.80, .58, .26), 20, .006, .8)
    pannello(rett(1.080, .140, .03), pittura("panna", .02, lucido=.7), .130, .012, x=x, y=-.070, smusso=.034)
    pannello(rett(1.000, .170, .02), pg, .110, .012, x=x, y=-.220, smusso=.024)
    pannello(rett(1.020, .060, .02), pittura("carminio", .02, lucido=.9), .114, .012, x=x, y=-.330, smusso=.020)
    pannello(rett(1.000, .170, .02), pg, .110, .012, x=x, y=-.440, smusso=.024)
    pannello(rett(1.020, .060, .02), pittura("panna", .02, lucido=.7), .114, .012, x=x, y=-.550, smusso=.020)
    pannello(rett(1.160, .170, .02), pg, .120, .012, x=x, y=-.660, smusso=.026)
    for k in range(7):
        pannello(ovale(.066, .070, 20), pittura("panna", .02, lucido=.7), .050, .100 + .0008 * k, x=x - .450 + .150 * k, y=-.140, smusso=.022)
    targa(.680, -.030, 1.50, .860, "marrone", "ocra", (("Vitello", SANSITA, .110, 1.10, .300, "giallo"), ("pasticciotti · fruttoni", SANSITA, -.235, 1.26, .125, "crema")))


@insegna("galatone_azalea")
def f():
    """Fiori: l'azalea in vaso col fiocco, tanto fiorita che le foglie chiedono permesso."""
    strada((3.2, 1.75))
    x = -.900
    r = random.Random(31)
    for k in range(16):
        g = 2 * math.pi * k / 16
        pannello(gi(spostata(curva([(0, 0), (.110, .060), (.220, 0), (.110, -.060)]), x + .400 * math.cos(g), .250 + .330 * math.sin(g), math.degrees(g))), pittura("bosco" if k % 2 else "verde", .04, lucido=.5), .020, .014 + .001 * k, smusso=.008)
    cc = [pittura(c, .03, lucido=.4) for c in ("fucsia", "rosa")]
    P = [(0, .270)] + [(.230 * math.cos(math.radians(60 * k + 10)), .270 + .200 * math.sin(math.radians(60 * k + 10))) for k in range(6)] + [(.430 * math.cos(math.radians(40 * k)), .270 + .360 * math.sin(math.radians(40 * k))) for k in range(9)]
    for j, (u, v) in enumerate(P):
        zz = .070 - .002 * j
        for k in range(5):
            g = 72 * k + 23 * j
            pannello(gi(spostata(curva([(.010, .020), (.090, .066), (.140, 0), (.090, -.066), (.010, -.020)]), x + u, v, g)), cc[j % 2], .024, zz + .0005 * k, smusso=.010)
        pannello(poligono(14, .026), pittura("giallo", 0), .018, zz + .020, x=x + u, y=v, smusso=.007)
    pannello(gi([(x - .300, -.220), (x + .300, -.220), (x + .220, -.760), (x - .220, -.760)]), pittura("celeste", .05, lucido=.8), .120, .014, smusso=.044)
    fi = stoffa("crema")
    pannello(rett(.560, .090, .02), fi, .134, .014, x=x, y=-.420, smusso=.022)
    for s in (-1, 1):
        pannello(gi(curva([(x, -.420), (x + s * .130, -.300), (x + s * .260, -.340), (x + s * .220, -.450)])), fi, .030, .146 + (.002 if s > 0 else 0), smusso=.013)
        pannello(gi([(x, -.430), (x + s * .050, -.420), (x + s * .170, -.640), (x + s * .090, -.650)]), fi, .012, .142 + (.002 if s > 0 else 0), smusso=.004)
    pannello(poligono(20, .046), fi, .050, .146, x=x, y=-.420, smusso=.020)
    targa(.640, -.020, 1.58, .860, "bosco", "rosa", (("Azalea", PLAYBALL, .110, 1.16, .320, "crema"), ("fiori · piante", YESEVA, -.235, 1.04, .130, "rosa")))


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


@insegna("galatone_eurocima")
def f():
    """Bazar: la cima conquistata, con la bandierina da un euro. Alla base, il campo scope."""
    strada((3.2, 1.9))
    x = -.780
    ro = granuloso((.50, .54, .62), (.38, .42, .50), 10, .005, .8)
    pannello(gi([(x + .020, -.840), (x + .640, -.840), (x + .400, -.120), (x + .320, -.060)]), ro, .050, .012, smusso=.016)
    a = gi([(x - .660, -.840), (x + .400, -.840), (x + .220, -.300), (x + .100, .060), (x - .060, .540), (x - .180, .240), (x - .300, .060), (x - .440, -.360)])
    z = pannello(a, ro, .090, .014, smusso=.024)
    ne = gi([(x - .300, .050), (x - .180, .230), (x - .060, .530), (x + .092, .066), (x + .030, -.040), (x - .020, .060), (x - .090, -.080), (x - .160, .050), (x - .230, -.060)])
    pannello(ne, pittura("bianco", .0, lucido=.3), .014, z - .002, smusso=.006)
    tubo([(x - .060, .500, .070), (x - .060, .900, .070)], .016, metallo("acciaio", .1), morbido=False)
    zb = pannello(gi(curva([(x - .050, .890), (x + .160, .900), (x + .360, .860)], False, 5) + curva([(x + .360, .600), (x + .160, .640), (x - .050, .620)], False, 5)), pittura("blu", .03, lucido=.3), .016, .066, smusso=.005)
    piatta("1 €", ALFA, x + .155, .760, zb, None, .130, pittura("giallo", 0))
    for u, c, g in ((-.560, "carminio", 8), (-.440, "giallo", -6), (.480, "verde", 6)):
        b = lambda p: gi(spostata(p, x + u, -.840, g))
        pannello(b([(-.014, .200), (.014, .200), (.014, .560), (-.014, .560)]), vero("oak_veneer_01", .5, tinge=(.76, .54, .32)), .026, .130, smusso=.007)
        pannello(b([(-.050, .220), (.050, .220), (.100, .010), (-.100, .010)]), plastica(c, .1, .6), .050, .120, smusso=.018)
    targa(.700, -.140, 1.44, .860, "blu", "giallo", (("Eurocima", PAYTONE, .110, 1.22, .220, "giallo"), ("casalinghi · regali", PAYTONE, -.220, 1.18, .120, "crema")))


@insegna("galatone_angora")
def f():
    """Pizzeria: la pizza col bordo di pelo d'angora, morbida e con le orecchie."""
    strada((3.2, 1.85))
    x = -.880
    pe = granuloso((.97, .95, .92), (.88, .85, .80), 50, .010, .95)
    for s in (-1, 1):
        pannello(spostata(ovale(.240, .100, 36), x + s * .220, .620, 90 - s * 14), pe, .070, .012, smusso=.030)
        pannello(spostata(ovale(.170, .050, 30), x + s * .220, .610, 90 - s * 14), pittura("rosa", .02, lucido=.1), .010, .078, smusso=.004)
    n = 30
    for k in range(n):
        g = 2 * math.pi * k / n
        pannello(poligono(20, .110), pe, .090, .014 + .0013 * ((k * 7) % n), x=x + .520 * math.cos(g), y=-.180 + .520 * math.sin(g), smusso=.040)
    z = pannello(poligono(60, .470), granuloso((.72, .13, .05), (.58, .09, .03), 14, .003, .4), .030, .090, x=x, y=-.180, smusso=.008)
    for k, (u, v) in enumerate(((-.260, .220), (.270, .200), (-.300, -.160), (.290, -.170), (0, -.330), (0, .330))):
        pannello(spostata(ovale(.078, .060, 9), x + u, -.180 + v, 33 * k), liscio((.94, .91, .84), .3, .6, 0), .014, z - .001, smusso=.005)
    occhi(x, -.110, .130, .058, z, (0, 0))
    pannello(gi(curva([(x - .050, -.230), (x + .050, -.230), (x, -.290)])), pittura("rosa", 0), .024, z, smusso=.009)
    for s in (-1, 1):
        segno([(x, -.290), (x + s * .050, -.345), (x + s * .110, -.320)], .014, pittura("nero", 0), z, .003)
    targa(.680, -.100, 1.50, .860, "bordeaux", "crema", (("Angorà", SHRIK, .120, 1.16, .270, "crema"), ("pizze · rustici", SHRIK, -.130, 1.00, .115, "giallo"), ("panzerotti", SHRIK, -.290, None, .115, "giallo")))


@insegna("galatone_fiesta_e_siesta")
def f():
    """Caffè: due maracas: una fa festa e l'altra dorme. A metà giornata si danno il cambio."""
    strada((3.2, 1.8))
    for s, c, c2, g in ((-1, "carminio", "giallo", 24), (1, "blu", "celeste", 78)):
        x, y = s * .860, (.260 if s > 0 else .380)
        m = lambda p: gi(spostata(p, x, y, -g if s > 0 else g))
        pannello(m(spostata(rett(.085, .560, .03), 0, -.420)), vero("oak_veneer_01", .5, tinge=(.76, .52, .30)), .070, .020, smusso=.028)
        b = m(ovale(.280, .340, 50))
        z = pannello(b, pittura(c, .03, lucido=.9), .120, .020, smusso=.052)
        ritaglia([m([(-.4, v), (.4, v), (.4, v + .050), (-.4, v + .050)]) for v in (-.200, .170)], largo_(b, -.050), pittura(c2, 0, lucido=.6), z, .003, 0)
        q = [spostata([(u, .030)], x, y, -g if s > 0 else g)[0] for u in (-.090, .090)]
        if s < 0:
            for u, v in q:
                sagomato([poligono(24, .046)], .005, pittura("bianco", 0), z, .001, u, v)
                sagomato([poligono(18, .024)], .004, pittura("nero", 0), z + .005, .001, u, v)
            segno(spostata([(-.090, -.070), (0, -.130), (.090, -.070)], x, y, g), .026, pittura("bianco", 0), z)
        else:
            for u in (-.090, .090):
                segno(spostata([(u - .050, .040), (u, .010), (u + .050, .040)], x, y, -g), .018, pittura("bianco", 0), z)
            sagomato([ovale(.030, .030, 18)], .004, pittura("bianco", 0), z, .001, *spostata([(0, -.090)], x, y, -g)[0])
    for k, (x, y, h) in enumerate(((1.120, .560, .100), (1.240, .680, .130), (1.390, .800, .150))):
        piatta("z", LILITA, x, y - .02, .012, None, h, pittura("blu", .02))
    for k, (x, y, g) in enumerate(((-1.330, .660, 140), (-1.400, .440, 178), (-.480, .700, 50), (-.430, .480, 10))):
        pannello(spostata(rett(.130, .034, .016), x, y, g), pittura("carminio", .02), .020, .012, smusso=.008)
    targa(0, -.460, 2.72, .760, "mattone", "giallo", (("Fiesta e Siesta", LECKERLI, .100, 2.20, .270, "crema"), ("caffè in ghiaccio · latte di mandorla", SANSITA, -.220, 2.20, .120, "giallo")), z=.040)


@insegna("galatone_denise_cuaffe")
def f():
    """Parrucchiere: la cotonatura di Denise, alta mezzo metro. Regge anche alla tramontana."""
    strada((3.2, 1.9))
    x = -.920
    ca = pittura("mattone", .05, lucido=.6)
    for k, (w, h, y) in enumerate(((.480, .260, .020), (.500, .260, .220), (.440, .240, .420), (.330, .210, .600), (.190, .150, .750))):
        zc = pannello(ovale(w, h, 50, .9), ca, .100, .020 + .006 * k, x=x, y=y, smusso=.046)
        if k < 4:
            tubo([(x - w * .76, y + .060, zc - .010), (x - w * .2, y + .110, zc + .004), (x + w * .4, y + .090, zc + .004), (x + w * .76, y + .030, zc - .010)], .008, pittura("marrone", 0))
    for s in (-1, 1):
        pannello(spostata(ovale(.110, .230, 30), x + s * .350, -.200, s * 10), ca, .080, .034, smusso=.034)
        pannello(poligono(20, .050), pittura("panna", 0, lucido=1.), .050, .110, x=x + s * .270, y=-.440, smusso=.022)
    z = pannello(gi(curva([(x - .280, .040), (x, .100), (x + .280, .040), (x + .270, -.300), (x + .130, -.540), (x, -.600), (x - .130, -.540), (x - .270, -.300)])), pittura("salmone", .03, lucido=.2), .070, .070, smusso=.030)
    ne = plastica("nero", .05, 1.)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .020, -.080), (x + s * .300, -.030), (x + s * .260, -.220), (x + s * .130, -.260), (x + s * .040, -.190)])), ne, .026, z - .002 + (.001 if s > 0 else 0), smusso=.010)
    pannello(gi(curva([(x - .090, -.400), (x - .035, -.370), (x, -.384), (x + .035, -.370), (x + .090, -.400), (x, -.460)])), pittura("carminio", 0, lucido=.9), .014, z - .002, smusso=.005)
    pannello(rett(.160, .220, .04), pittura("salmone", .03, lucido=.2), .050, .020, x=x, y=-.660, smusso=.020)
    pannello(gi(curva([(x - .420, -.860), (x - .300, -.720), (x, -.760), (x + .300, -.720), (x + .420, -.860)])), pittura("giallo", .04), .080, .016, smusso=.030)
    fi = pittura("giallo", .02, lucido=.6)
    for s in (-1, 1):
        pannello(gi(curva([(x, .330), (x + s * .130, .420), (x + s * .220, .340), (x + s * .130, .250)])), fi, .030, .146 + (.002 if s > 0 else 0), smusso=.013)
    pannello(poligono(20, .042), fi, .046, .148, x=x, y=.335, smusso=.018)
    targa(.640, -.040, 1.60, .900, "petrolio", "giallo", (("Denise", PLAYBALL, .250, None, .240, "crema"), ("Cuaffè", PLAYBALL, -.010, 1.06, .240, "giallo"), ("taglio · piega", YESEVA, -.310, 1.06, .125, "crema")))


@insegna("galatone_convinto")
def f():
    """Ristorante: il gallo col petto in fuori, e al collo la medaglia che si è dato da solo."""
    strada((3.2, 1.85))
    x = -.900
    pannello(rett(.900, .200, .02), pittura("crema", .05), .110, .012, x=x, y=-.760, smusso=.028)
    piatta("1", ALFA, x, -.760, .1222, None, .140, pittura("carminio", 0))
    figura_("rooster", x, .010, .030, 1.120, pittura("mattone", .05, lucido=.5), d=.070)
    tubo([(x + .190, .300, .110), (x + .290, .060, .122), (x + .400, .260, .110)], .020, pittura("blu", .02))
    zm = pannello(poligono(40, .130), metallo("oro", .1, .1, .1), .030, .104, x=x + .290, y=-.030, smusso=.012)
    piatta("io", ALFA, x + .290, -.030, zm, None, .100, pittura("bordeaux", 0))
    targa(.660, -.040, 1.54, .900, "bordeaux", "ocra", (("Convinto", ALFA, .110, 1.30, .250, "crema"), ("antipasti · primi · dolci", OSWALD, -.230, 1.30, .125, "giallo")))


@insegna("galatone_pianeta_pc")
def f():
    """Elettronica: il pianeta coi continenti di circuito stampato, e il mouse che gli orbita attorno."""
    strada((3.2, 1.75))
    x = -.860
    a = poligono(80, .500)
    z = pannello(a, pittura("blu", .05, lucido=.9), .100, .014, x=x, smusso=.046)
    b = spostata(poligono(80, .460), x, 0)
    co = [gi(curva(p)) for p in ([(x - .440, .300), (x - .160, .420), (x - .040, .220), (x - .200, .060), (x - .400, .020)], [(x + .060, .140), (x + .300, .260), (x + .460, .060), (x + .300, -.140), (x + .120, -.060)], [(x - .220, -.120), (x + .060, -.200), (x + .140, -.420), (x - .100, -.460), (x - .280, -.300)])]
    ritaglia(co, b, pittura("verde", .03, lucido=.6), z, .008, .002)
    zc = z + .009
    oro_ = metallo("oro", .1, .08, .08)
    for p in (((-.340, .200), (-.240, .200), (-.180, .280), (-.100, .280)), ((-.320, .100), (-.240, .100), (-.180, .150)), ((.140, .060), (.220, .060), (.280, .130), (.360, .130)), ((.200, -.040), (.300, -.040)), ((-.160, -.220), (-.060, -.220), (.0, -.300), (.060, -.300)), ((-.160, -.330), (-.080, -.390))):
        tubo([(x + u, v, zc) for u, v in p], .007, oro_, morbido=False)
        for u, v in (p[0], p[-1]):
            pannello(poligono(14, .020), oro_, .006, zc, x=x + u, y=v, smusso=.002)
    filo = [(x + .610 * math.cos(math.radians(g)), .24 * .610 * math.cos(math.radians(g)) * -1 + .190 * math.sin(math.radians(g)), .120 - .090 * math.sin(math.radians(g))) for g in range(168, 392, 8)]
    tubo(filo, .018, plastica("crema", .2, .7))
    X, Y = filo[0][0] + .020, filo[0][1] + .080
    zm = pannello(spostata(ovale(.100, .150, 30, .85), X, Y, 10), plastica("crema", .1, .9), .070, .100, smusso=.034)
    sagomato([gi(riga(spostata([(-.085, .030), (.085, .030)], X, Y, 10), .008))], .002, pittura("grigio", 0), zm - .001, .0005)
    sagomato([gi(riga(spostata([(0, .030), (0, .130)], X, Y, 10), .008))], .002, pittura("grigio", 0), zm - .001, .0004)
    targa(.700, -.020, 1.46, .880, "notte", "verde", (("Pianeta", AUDIO, .220, 1.16, .180, "crema"), ("PC", AUDIO, -.030, None, .210, "giallo"), ("elettronica · casa", AUDIO, -.300, 1.16, .105, "crema")))


@insegna("galatone_buoni_e_villani")
def f():
    """Arredamento: due sedie, una bianca con l'aureola e una nera con le corna. Il resto è western."""
    strada((3.2, 1.9))
    for s, c in ((-1, "bianco"), (1, "nero")):
        x = s * .940
        ma = pittura(c, .06, lucido=.6)
        for u in (-.240, .240):
            pannello(rett(.070, 1.060, .02), ma, .060, .012, x=x + u, y=.300, smusso=.022)
            pannello(rett(.080, .420, .02), ma, .080, .040, x=x + u * 1.14, y=-.020, smusso=.026)
        for v in (.720, .560, .400):
            pannello(rett(.460, .090, .03), ma, .044, .020, x=x, y=v, smusso=.018)
        pannello(rett(.700, .120, .04), stoffa("ocra" if s < 0 else "carminio"), .130, .030, x=x, y=.190, smusso=.044)
        if s < 0:
            sagomato(sposta(anello(.220, .050, .026, 44), x, .890), .022, metallo("oro", .1, .1, .1), .030, .009)
        else:
            for e in (-1, 1):
                pannello(gi(curva([(x + e * .200, .790), (x + e * .290, .800), (x + e * .330, .920), (x + e * .250, .900)])), pittura("carminio", .02, lucido=.9), .050, .020, smusso=.018)
    pannello(stella(0, .420, 5, .290, .125), metallo("ottone", .25, .15, .1), .040, .012, smusso=.016)
    targa(0, -.540, 2.86, .720, "marrone", "ocra", (("Buoni e Villani", SANCREEK, .090, 2.30, .290, "crema"), ("mobili · arredo", SANCREEK, -.220, 1.20, .130, "giallo")), legno=True, z=.030)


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


@insegna("galatone_emme_creazioni")
def f():
    """Maglificio: la emme lavorata a maglia, ancora sui ferri, col gomitolo che rotola via."""
    strada((3.2, 1.75))
    x = -.860
    la = [pittura("carminio", .02, lucido=.1), pittura("mattone", .02, lucido=.1)]
    def maglie(p0, p1, n, j):
        g = math.degrees(math.atan2(p1[1] - p0[1], p1[0] - p0[0]))
        for k in range(n):
            t = (k + .5) / n
            X, Y = p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t
            for r_ in (-1, 0, 1):
                for s in (-1, 1):
                    q = spostata([(0, r_ * .082 + s * .020)], X, Y, g)[0]
                    pannello(spostata(ovale(.050, .024, 14), q[0], q[1], g - s * 32), la[r_ == 0], .040, .020 + .020 * j + .0007 * k, smusso=.014)
    maglie((x - .440, -.580), (x - .400, .460), 14, 0)
    maglie((x + .440, -.580), (x + .400, .460), 14, 0)
    maglie((x - .340, .440), (x + .010, -.140), 9, 1)
    maglie((x + .340, .440), (x - .010, -.140), 9, 2)
    for s in (-1, 1):
        tubo([(x - s * .620, .420 - s * .060, .120 + .030 * s), (x + s * .600, .640, .120 + .030 * s)], .020, vero("oak_veneer_01", .5, tinge=(.78, .56, .34)), morbido=False)
        pannello(poligono(20, .044), pittura("petrolio", .02, lucido=.9), .060, .100 + .030 * s, x=x - s * .630, y=.420 - s * .060, smusso=.022)
    targa(.660, .060, 1.50, .860, "bosco", "crema", (("Emme", ALFA, .220, None, .220, "giallo"), ("Creazioni", ALFA, -.040, 1.24, .210, "crema"), ("maglie · abiti", ALFA, -.300, 1.00, .120, "giallo")))
    tubo([(x + .440, -.620, .040), (.0, -.700, .030), (.500, -.620, .030), (.800, -.700, .030), (1.160, -.640, .040)], .014, la[0])
    zg = pannello(poligono(40, .150), la[0], .110, .014, x=1.260, y=-.640, smusso=.050)
    for g in (20, 50, 80):
        c, s = .110 * math.cos(math.radians(g)), .110 * math.sin(math.radians(g))
        tubo([(1.260 - c, -.640 - s, zg - .010), (1.260, -.640, zg + .004), (1.260 + c, -.640 + s, zg - .010)], .010, la[1])


@insegna("galatone_dolci_pensioni")
def f():
    """Pasticceria: il pasticciotto in pensione, sulla sedia a dondolo, con la copertina."""
    strada((3.2, 1.75))
    x = -.880
    le = vero("lacquered_cherry_wood", .5, tinge=(.52, .28, .13), lucido=.5)
    tubo([(x - .560, -.600, .060), (x - .300, -.730, .060), (x + .100, -.750, .060), (x + .420, -.680, .060), (x + .620, -.540, .060)], .034, le)
    tubo([(x - .260, -.710, .060), (x - .300, -.340, .060)], .028, le, morbido=False)
    tubo([(x + .300, -.710, .060), (x + .340, -.100, .060), (x + .300, -.040, .060), (x - .060, -.020, .060)], .028, le, morbido=False)
    tubo([(x - .240, -.360, .040), (x - .440, .620, .040)], .034, le, morbido=False)
    for k in range(3):
        tubo([(x - .430 + .030 * k, .560 - .160 * k, .040), (x - .200 + .030 * k, .600 - .160 * k, .040)], .022, le, morbido=False)
    tubo([(x - .020, -.340, .040), (x - .210, .640, .040)], .034, le, morbido=False)
    pannello(spostata(rett(.720, .090, .03), x + .020, -.370, 3), le, .110, .020, smusso=.030)
    fr = granuloso((.86, .58, .26), (.70, .40, .14), 9, .006, .5)
    z = pannello(spostata(ovale(.300, .420, 50, .85), x - .010, .060, 8), fr, .120, .050, smusso=.054)
    for s in (-1, 1):
        segno([(x - .030 + s * .110 - .040, .200), (x - .030 + s * .110, .170), (x - .030 + s * .110 + .040, .200)], .016, pittura("nero", 0), z)
        sagomato([spostata(poligono(30, .074), x - .030 + s * .110, .190), spostata(poligono(30, .060), x - .030 + s * .110, .190)[::-1]], .012, metallo("oro", .1, .1, .1), z + .004, .004)
    segno([(x - .100, .070), (x - .030, .040), (x + .040, .070)], .016, pittura("nero", 0), z)
    b = gi(curva([(x - .320, -.040), (x, -.080), (x + .300, -.020), (x + .380, -.400), (x + .100, -.480), (x - .260, -.440)]))
    zc = pannello(b, stoffa("carminio"), .050, .150, smusso=.020)
    ritaglia([spostata(rett(.030, .8), x - .240 + .160 * k, -.26) for k in range(4)], largo_(b, -.020), pittura("giallo", 0, lucido=.1), zc, .002, 0)
    ritaglia([spostata(rett(.9, .030), x, -.140 - .140 * k) for k in range(3)], largo_(b, -.020), pittura("crema", 0, lucido=.1), zc + .002, .002, 0)
    for k, (u, v, h) in enumerate(((.200, .560, .090), (.300, .660, .120))):
        piatta("z", LILITA, x + u, v, .012, None, h, pittura("bordeaux", .02))
    targa(.700, -.020, 1.46, .920, "petrolio", "crema", (("Dolci", LOBSTER, .260, None, .220, "giallo"), ("Pensioni", LOBSTER, .0, 1.14, .250, "crema"), ("pasticciotti · dolci salentini", LOBSTER, -.310, 1.26, .110, "giallo")))


@insegna("galatone_gustava")
def f():
    """Ristorante: il piatto dopo: la scarpetta è passata, e di quello che c'era è rimasto il baffo."""
    strada((3.2, 1.5))
    x = -.800
    bi = pittura("bianco", .03, lucido=.9)
    z = pannello(poligono(90, .640), bi, .050, .012, x=x, smusso=.022)
    sagomato([spostata(poligono(80, .590), x, 0), spostata(poligono(80, .565), x, 0)[::-1]], .002, pittura("blu", 0), z, .0005)
    zf = pannello(poligono(80, .430), pittura("panna", .02, lucido=.9), .004, z, x=x, smusso=.0015)
    su = pittura("rosso", .02, lucido=.9)
    for k, (q, a0, a1, w) in enumerate(((.340, 190, 330, .060), (.230, 200, 300, .040), (.130, 210, 280, .024))):
        p = [(x + q * math.cos(math.radians(g)), -.010 + q * math.sin(math.radians(g))) for g in range(a0, a1 + 1, 10)]
        sagomato([gi(riga(p, w))], .002, su, zf + .0004 * k, .0005)
    for s in (-1, 1):
        sagomato([poligono(20, .034)], .003, pittura("nero", 0), zf, .0005, x + s * .130, .140)
    pannello(spostata(gi(curva([(-.200, -.060), (-.160, .080), (.0, .110), (.170, .080), (.210, -.060), (.0, -.100)])), x + .360, -.180, 30), granuloso((.84, .58, .28), (.60, .34, .12), 8, .008, .7), .070, zf + .003, smusso=.030)
    targa(.700, -.030, 1.46, .860, "bordeaux", "ocra", (("Gustava", OLEO, .110, 1.18, .300, "crema"), ("cucina salentina", OLEO, -.235, 1.14, .135, "giallo")))


@insegna("galatone_la_scossa")
def f():
    """Parrucchiere: la presa della corrente, coi capelli dritti. La piega è gratis."""
    strada((3.2, 1.9))
    x = -.840
    r = random.Random(17)
    co = [pittura("giallo", .02, lucido=.4), pittura("arancio", .02, lucido=.4)]
    for k in range(21):
        g = 24 + 6.6 * k
        l = r.uniform(.34, .48) * (1 if g < 60 or g > 120 else 1.05)
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        p = [(x + .300 * c, .060 + .260 * s)]
        for j in range(1, 5):
            e = .034 * (-1) ** j
            p.append((x + (.300 + l * j / 4) * c - e * s, .060 + (.260 + l * j / 4) * s + e * c))
        tubo([(u, min(v, .910), .040 + .010 * (k % 3)) for u, v in p], .020, co[k % 2], morbido=False)
    z = pannello(rett(.860, .860, .10), plastica("bianco", .08, .9), .110, .030, x=x, y=-.180, smusso=.046)
    zi = pannello(poligono(60, .330), plastica("panna", .05, .9), .010, z, x=x, y=-.160, smusso=.003)
    for s in (-1, 1):
        sagomato([poligono(30, .060)], .004, pittura("nero", 0, lucido=0), zi, .001, x + s * .130, -.090)
        segno([(x + s * .060, .050), (x + s * .140, .080), (x + s * .210, .050)], .020, pittura("nero", 0), zi, .003)
    sagomato([ovale(.070, .050, 26)], .004, pittura("nero", 0, lucido=0), zi, .001, x, -.320)
    pannello(gi([(.360, .860), (.560, .860), (.480, .660), (.600, .660), (.330, .340), (.410, .580), (.290, .580)]), pittura("giallo", .02, lucido=.9), .050, .014, smusso=.018)
    targa(.700, -.220, 1.46, .860, "bosco", "giallo", (("La Scossa", KNEWAVE, .110, 1.24, .280, "giallo"), ("taglio · piega", KNEWAVE, -.235, 1.00, .130, "crema")))


costruisci_tutte()
