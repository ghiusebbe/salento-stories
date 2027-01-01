"""Le insegne di Copertino, prima parte (quarantatreesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("copertino_maniero")
def f():
    """Bar: il castello è una tazzina: i merli sull'orlo, il ponte levatoio davanti e il fumo dalla torre."""
    strada((3.2, 1.8))
    x = -.900
    pi = granuloso((.84, .74, .52), (.70, .60, .40), 26, .004, .9)
    pannello(spostata(ovale(.620, .090, 44), x + .030, -.700), pi, .110, .012, smusso=.034)
    sagomato([spostata(ovale(.190, .220, 36), x + .480, -.120), spostata(ovale(.110, .140, 36), x + .470, -.120)[::-1]], .060, pi, .024, .018)
    z = pannello(gi([(x - .500, .260), (x + .460, .260), (x + .420, -.300), (x + .260, -.620), (x - .300, -.620), (x - .460, -.300)]), pi, .120, .020, smusso=.036)
    for k in range(5):
        pannello(rett(.130, .170, .01), pi, .124, .020, x=x - .435 + .2075 * k, y=.320, smusso=.022)
    for y, n in ((.130, 0), (-.060, 1), (-.240, 0)):
        for k in range(5):
            scatola(.100, .008, .002, pittura("tortora", 0), x - .360 + .180 * k + .05 * n, y, z, 0)
    a = gi([(x - .170, -.560), (x + .130, -.560)] + [(x - .020 + .150 * math.cos(math.radians(g)), -.240 + .150 * math.sin(math.radians(g))) for g in range(0, 181, 12)])
    zp = pannello(a, vero("wood_table_worn", .8, tinge=(.44, .25, .14), luce=1.2), .016, z, smusso=.005)
    for u in (-.095, .055):
        scatola(.010, .430, .004, metallo("acciaio", .3), x + u, -.340, zp, .001)
    for k, u in enumerate((-.180, .120)):
        tubo([(x + u, .480, .050), (x + u + .05, .560, .050), (x + u - .03, .660, .050), (x + u + .04, .780, .050)], .020, pittura("bianco", 0))
    targa(.640, -.060, 1.58, .880, "blu", "ocra", (("Maniero", BERK, .110, 1.26, .290, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.235, 1.34, .115, "giallo")))


@insegna("copertino_hart_mod")
def f():
    """Abbigliamento: il cuore a bersaglio, come le spille sui giubbotti di una volta."""
    strada((3.2, 1.7))
    x = -.880
    c = gi(curva([(0, .340), (.200, .580), (.520, .560), (.600, .220), (.400, -.200), (0, -.620), (-.400, -.200), (-.600, .220), (-.520, .560), (-.200, .580)], True, 8))
    for k, (m, n) in enumerate((("crema", 0), ("blu", .070), ("crema", .170), ("carminio", .270))):
        b = spostata(largo_(c, -n) if n else c, x, 0)
        pannello(b, pittura(m, .03, lucido=.9), .100 if k == 0 else .012, .012 if k == 0 else .098 + .011 * k, smusso=.036 if k == 0 else .004)
    targa(.640, .020, 1.58, .860, "bordeaux", "crema", (("Hart Mod", CHANGO, .110, 1.32, .230, "crema"), ("moda · accessori", OSWALD, -.225, 1.12, .125, "giallo")))


@insegna("copertino_volersi_benino")
def f():
    """Estetica: lo specchio a mano che ti strizza l'occhio. Ogni tanto basta quello."""
    strada((3.2, 1.9))
    x = -.980
    ro = pittura("rosa", .04, lucido=.9)
    pannello(rett(.130, .640, .06), ro, .090, .020, x=x, y=-.560, smusso=.036)
    pannello(poligono(24, .070), ro, .090, .022, x=x, y=-.850, smusso=.030)
    z = pannello(ovale(.440, .520, 60), ro, .090, .024, x=x, y=.300, smusso=.036)
    v = pannello(ovale(.350, .430, 60), liscio((.74, .88, .92), .06, 1., 0), .008, z, x=x, y=.300, smusso=.003)
    sagomato([poligono(24, .052)], .003, pittura("bianco", 0), v, .0005, x - .130, .390)
    sagomato([poligono(24, .032)], .003, pittura("nero", 0), v + .003, .0005, x - .124, .390)
    segno([(x + .060, .390), (x + .130, .420), (x + .200, .390)], .022, pittura("nero", 0), v)
    for s in (-1, 1):
        pannello(poligono(24, .050), pittura("cipria", 0), .004, v, x=x + s * .210, y=.260, smusso=.001)
    segno([(x - .120, .200), (x, .130), (x + .120, .200)], .034, pittura("carminio", 0), v)
    c = curva([(0, .030), (.030, .066), (.072, .050), (.060, -.010), (0, -.070), (-.060, -.010), (-.072, .050), (-.030, .066)], True, 5)
    for u, w, q in ((.460, .760, 1.5), (.620, .560, 1.1)):
        pannello(gi([(x + u + q * a, w + q * b) for a, b in c]), pittura("carminio", .02, lucido=.9), .050, .012, smusso=.016)
    targa(.560, -.120, 1.76, .900, "notte", "rosa", (("Volersi", PLAYBALL, .240, None, .230, "crema"), ("Benino", PLAYBALL, -.010, 1.06, .250, "rosa"), ("bellezza · benessere", YESEVA, -.310, 1.30, .115, "crema")))


@insegna("copertino_sr_silver")
def f():
    """Gioielleria: il signor Silver: cilindro, baffi d'argento, e per monocolo un anello col brillante."""
    strada((3.2, 1.9))
    x = -.900
    ar = metallo("acciaio", .1, .06, .06)
    z = pannello(ovale(.360, .440, 50), pittura("crema", .03, lucido=.3), .090, .016, x=x, y=-.170, smusso=.036)
    pannello(rett(.560, .440, .02), ar, .130, .020, x=x, y=.560, smusso=.034)
    pannello(rett(.570, .080, .01), stoffa("bosco"), .134, .022, x=x, y=.390, smusso=.020)
    pannello(ovale(.460, .060, 40), ar, .150, .020, x=x, y=.310, smusso=.028)
    for s in (-1, 1):
        sagomato([poligono(18, .034)], .004, pittura("nero", 0), z, .001, x + s * .140, .020)
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.190), (.110, -.150), (.240, -.200), (.340, -.110), (.390, -.180), (.270, -.310), (.100, -.280), (0, -.240)])]), ar, .030, z + (.002 if s > 0 else 0), smusso=.013)
    pannello(ovale(.046, .070, 20), pittura("cipria", 0), .030, z - .002, x=x, y=-.090, smusso=.014)
    sagomato([spostata(poligono(40, .125), x + .140, .020), spostata(poligono(40, .096), x + .140, .020)[::-1]], .024, metallo("oro", .1, .1, .1), z + .010, .009)
    pannello(gi([(x + .140 - .075, .170), (x + .140 + .075, .170), (x + .140 + .110, .220), (x + .140 + .060, .262), (x + .140 - .060, .262), (x + .140 - .110, .220)]), liscio((.72, .92, 1.), .02, 1., .2), .034, z + .100, smusso=.012)
    tubo([(x + .260, -.020, z), (x + .360, -.180, .070), (x + .400, -.420, .050), (x + .320, -.600, .040)], .008, metallo("oro", .1, .1, .1))
    for s in (-1, 1):
        pannello(gi([(x, -.690), (x + s * .230, -.580), (x + s * .230, -.800)]), stoffa("bosco"), .050, .030 + (.002 if s > 0 else 0), smusso=.018)
    targa(.620, -.040, 1.60, .880, "bosco", "crema", (("Sr Silver", CINZEL, .110, 1.30, .240, "crema"), ("gioielli · orologi", CINZEL, -.230, 1.24, .115, "crema")))


@insegna("copertino_disfo_store")
def f():
    """Arredamento: la sedia smontata, ogni pezzo al suo posto, e una vite che avanza sempre."""
    strada((3.2, 1.8))
    le = vero("oak_veneer_01", .6, tinge=(.76, .54, .32), luce=1.1)
    x = -.860
    pannello(rett(.620, .140, .03), le, .050, .012, x=x, y=.740, smusso=.020)
    for s in (-1, 1):
        pannello(rett(.070, .520, .02), le, .050, .012, x=x + s * .260, y=.330, smusso=.020)
        pannello(rett(.070, .420, .02), le, .050, .012, x=x + s * .260, y=-.580, smusso=.020)
    pannello(rett(.380, .070, .02), le, .040, .012, x=x, y=.330, smusso=.016)
    pannello(rett(.720, .120, .03), stoffa("carminio"), .100, .012, x=x, y=-.120, smusso=.034)
    for s in (-1, 1):
        for y0 in (.630, .030, -.290):
            for k in range(3):
                sagomato([poligono(12, .012)], .004, pittura("notte", 0), .012, .001, x + s * .260, y0 - .036 * k + .03)
    ac = metallo("acciaio", .1, .1, .1)
    for X, Y, g in ((x + .560, .300, 35), (x - .540, -.440, -20)):
        m = lambda p: gi(spostata(p, X, Y, g))
        pannello(m(rett(.044, .200, .008)), ac, .040, .012, smusso=.014)
        for k in range(4):
            pannello(m(spostata(rett(.070, .014, .006), 0, -.080 + .040 * k)), ac, .046, .012, smusso=.005)
        pannello(m(spostata(poligono(24, .052), 0, .110)), ac, .050, .014, smusso=.016)
    piatta("?", ALFA, x + .560, .560, .012, None, .180, pittura("carminio", 0))
    targa(.700, -.140, 1.46, .860, "cacao", "ocra", (("Disfo Store", ALFA, .110, 1.24, .180, "crema"), ("mobili · arredo", OSWALD, -.210, 1.04, .130, "giallo")))


@insegna("copertino_venerdi")
def f():
    """Parrucchiere: il foglio del calendario, col venerdì cerchiato e l'angolo già sforbiciato."""
    strada((3.2, 1.85))
    z = pannello(gi([(-1.360, .620), (1.360, .620), (1.360, -.480), (1.060, -.820), (-1.360, -.820)]), pittura("crema", .06, lucido=.2), .034, .012, smusso=.008)
    pannello(gi([(1.350, -.480), (1.060, -.810), (1.130, -.500)]), pittura("tortora", 0), .020, z, smusso=.006)
    zt = pannello(rett(2.740, .300, .02), pittura("bosco", .05, lucido=.5), .060, .012, y=.600, smusso=.016)
    for k in range(9):
        u = -1.200 + .300 * k
        sagomato([poligono(16, .030)], .002, pittura("nero", 0), zt, .0005, u, .560)
        tubo([(u, .560, zt + .006), (u, .640, zt + .040), (u, .760, zt + .010), (u, .800, .040)], .014, metallo("acciaio", .1))
    for k, t in enumerate(("LUN", "MAR", "MER", "GIO", "VEN", "SAB", "DOM")):
        u = -1.140 + .380 * k
        piatta(t, OSWALD, u, .340, z, None, .100, pittura("carminio" if t == "VEN" else "grigio", 0))
    tubo([(.380 + .190 * math.cos(math.radians(g)) * (1 + .0006 * g), .335 + .115 * math.sin(math.radians(g)) * (1 + .0005 * g), z + .003) for g in range(20, 400, 14)], .010, pittura("carminio", 0))
    piatta("Venerdì", SHRIK, -.100, -.090, z, 1.96, .440, pittura("bosco", .03))
    piatta("taglio · piega", SHRIK, -.100, -.580, z, 1.30, .150, pittura("mattone", .02))


@insegna("copertino_martinella")
def f():
    """Ottica: la martinella, la campana, con gli occhiali sul naso: se non la vedi, la senti."""
    strada((3.2, 1.8))
    x = -.880
    br = metallo("ottone", .2, .12, .1)
    sagomato([spostata(poligono(30, .120), x, .700), spostata(poligono(30, .070), x, .700)[::-1]], .060, br, .030, .020)
    pannello(poligono(30, .110), br, .100, .012, x=x, y=-.660, smusso=.040)
    z = pannello(gi(curva([(x - .140, .600), (x + .140, .600), (x + .270, .380), (x + .320, -.100), (x + .520, -.480), (x + .520, -.580), (x - .520, -.580), (x - .520, -.480), (x - .320, -.100), (x - .270, .380)])), br, .130, .020, smusso=.050)
    for y, w in ((-.430, .440), (.340, .250)):
        tubo([(x - w, y, z - .012), (x, y - .020, z + .004), (x + w, y, z - .012)], .014, br)
    ne = plastica("carminio", .05, 1.)
    for s in (-1, 1):
        sagomato([spostata(ovale(.185, .150, 40), x + s * .215, .020), spostata(ovale(.140, .106, 40), x + s * .215, .020)[::-1]], .034, ne, z + .008, .012)
        sagomato([ovale(.142, .108, 40)], .004, liscio((.88, .95, .98), .05, 1., 0), z + .004, .001, x + s * .215, .020)
        sagomato([poligono(20, .044)], .003, pittura("nero", 0), z + .008, .0005, x + s * .195, .010)
    tubo([(x - .060, .050, z + .026), (x, .080, z + .030), (x + .060, .050, z + .026)], .016, ne)
    for s in (-1, 1):
        for q in (.580, .650):
            tubo([(x + s * q * .88, -.620, .030), (x + s * q * .97, -.500, .030), (x + s * q * .96, -.340, .030)], .014, pittura("ocra", 0))
    targa(.640, .100, 1.54, .860, "bordeaux", "ocra", (("Martinella", YESEVA, .110, 1.30, .230, "crema"), ("occhiali · lenti", YESEVA, -.225, 1.10, .125, "giallo")))


@insegna("copertino_foto_mossa")
def f():
    """Foto: la polaroid venuta mossa: tre facce, ma il sorriso è uno."""
    strada((3.2, 1.8))
    x = -.860
    z = pannello(spostata(rett(1.020, 1.320, .02), x, .000, 5), pittura("bianco", .03, lucido=.5), .040, .020, smusso=.010)
    q = spostata(rett(.860, .860, .01), x - .010, .130, 5)
    zq = pannello(q, pittura("celeste", 0, lucido=.9), .003, z, smusso=.001)
    for k, (u, c) in enumerate(((-.150, (.96, .80, .66)), (-.060, (.94, .74, .58)), (.040, (.92, .68, .50)))):
        m = liscio(c, .3, .3, 0)
        zz = zq + .004 * k
        ritaglia([spostata(ovale(.380, .300, 40), x + u, -.300)], q, pittura(("lilla", "viola", "viola")[k], 0), zz, .0035, .001)
        sagomato([ovale(.200, .250, 40)], .0036, m, zz + .0008, .001, x + u, .140)
        sagomato([gi(curva([(x + u - .220, .160), (x + u - .190, .380), (x + u, .440), (x + u + .190, .380), (x + u + .220, .160), (x + u + .120, .270), (x + u - .120, .270)]))], .0038, pittura("marrone", 0), zz + .0012, .0005)
    for u in (-.110, -.030, .060, .140):
        sagomato([ovale(.022, .030, 16)], .002, pittura("nero", 0), zq + .0135, .0004, x + u, .150)
    segno([(x - .060, .040), (x + .030, .000), (x + .130, .040)], .022, pittura("carminio", 0), zq + .0135, .002)
    piatta("ops", CAVEAT, x + .060, -.520, z, None, .150, pittura("nero", 0), gradi=5, grasso=.003)
    targa(.700, .0, 1.44, .880, "bordeaux", "crema", (("Foto", KNEWAVE, .230, None, .230, "crema"), ("Mossa", KNEWAVE, -.030, 1.00, .250, "giallo"), ("foto · stampe", KNEWAVE, -.320, .96, .120, "crema")))


@insegna("copertino_cotdon_pub")
def f():
    """Ristorante: il boccale dove al posto della schiuma è fiorito il cotone."""
    strada((3.2, 1.7))
    x = -.920
    vi = liscio((.94, .72, .24), .04, 1., .08)
    sagomato([spostata(rett(.360, .560, .14), x + .420, -.240), spostata(rett(.210, .410, .08), x + .410, -.240)[::-1]], .060, liscio((.86, .92, .92), .05, 1., 0), .024, .018)
    z = pannello(rett(.740, 1.000, .06), vi, .110, .012, x=x, y=-.260, smusso=.036)
    for k in range(4):
        pannello(rett(.090, .760, .04), liscio((.98, .82, .40), .04, 1., .1), .012, z - .002, x=x - .255 + .170 * k, y=-.290, smusso=.005)
    co = granuloso((.98, .97, .94), (.90, .88, .83), 60, .008, .95)
    for k, (u, v, q) in enumerate(((-.330, .260, .170), (-.120, .330, .200), (.130, .320, .200), (.340, .250, .170), (-.230, .480, .170), (.010, .540, .190), (.240, .480, .160), (-.400, .120, .100), (.410, .100, .110))):
        pannello(poligono(36, q), co, .120, .020 + .0016 * k, x=x + u, y=v, smusso=.054)
    for s in (-1, 0, 1):
        pannello(gi(spostata(curva([(0, .050), (.150, .070), (.270, .0), (.150, -.070), (0, -.050)]), x, .140, 90 + s * 62)), pittura("marrone", .05), .020, .148 + .001 * s, smusso=.008)
    targa(.660, -.040, 1.50, .860, "viola", "crema", (("Cotton Pub", SANCREEK, .110, 1.28, .260, "crema"), ("cucina salentina", SANCREEK, -.220, 1.10, .125, "giallo")), legno=True)


@insegna("copertino_latino_print")
def f():
    """Copisteria: la stampante fa uscire le lapidi: veni, vidi, stampai."""
    strada((3.2, 1.8))
    x = -.860
    ma = granuloso((.92, .90, .86), (.80, .78, .74), 8, .003, .5)
    zl = pannello(rett(.740, .880, .02), ma, .060, .030, x=x, y=.380, smusso=.016)
    for t, y in (("VENI", .680), ("VIDI", .520), ("STAMPAI", .360)):
        piatta(t, CINZEL, x, y, zl, None, .110, pittura("bordeaux", 0))
    z = pannello(rett(1.120, .560, .05), plastica("grigio", .1, .6), .130, .012, x=x, y=-.360, smusso=.040)
    pannello(rett(.920, .070, .02), plastica("nero", .05, .6), .150, .012, x=x, y=-.060, smusso=.020)
    pannello(rett(.800, .110, .02), plastica("ardesia", .05, .6), .020, z, x=x, y=-.440, smusso=.007)
    for k, c in enumerate(("verde", "giallo", "carminio")):
        pannello(poligono(20, .030), pittura(c, 0, lucido=.9), .012, z, x=x + .300 + .090 * k, y=-.220, smusso=.005)
    for s in (-1, 1):
        pannello(rett(.150, .100, .02), plastica("ardesia", .05, .6), .090, .012, x=x + s * .400, y=-.680, smusso=.020)
    targa(.700, -.060, 1.46, .860, "bordeaux", "ocra", (("Latino", CINZEL, .240, None, .190, "crema"), ("Print", CINZEL, .010, None, .190, "giallo"), ("stampe · fotocopie", OSWALD, -.270, 1.16, .125, "crema")))


@insegna("copertino_edu_restaurant")
def f():
    """Ristorante: la lavagna della maestra, col compito per casa: due primi più due secondi."""
    strada((3.2, 1.85))
    le = vero("wood_table_worn", 1., tinge=(.58, .36, .20), luce=1.3)
    z = pannello(rett(2.800, 1.480, .02), le, .050, .012, y=.080, smusso=.020)
    zl = pannello(rett(2.600, 1.280, .01), granuloso((.06, .17, .12), (.09, .21, .15), 4, .001, .9), .006, z, y=.080, smusso=.002)
    ge = pittura("crema", 0, lucido=.05)
    piatta("Edu Restaurant", CAVEAT, 0, .400, zl, 2.20, .320, ge, grasso=.006)
    piatta("cucina salentina", CAVEAT, -.300, .060, zl, 1.40, .170, pittura("giallo", 0, lucido=.05), grasso=.004)
    piatta("2 primi + 2 secondi = 1 pisolino", CAVEAT, -.160, -.270, zl, 2.00, .130, ge, grasso=.003)
    tubo([(-1.060, .220, zl), (-.300, .200, zl), (.600, .225, zl)], .006, ge)
    for a in (((.820, .100), (.820, -.060)), ((.900, .100), (.900, -.060)), ((.980, .100), (.980, -.060)), ((1.060, .100), (1.060, -.060))):
        tubo([(u, v, zl) for u, v in a], .006, ge, morbido=False)
    tubo([(.790, -.010, zl + .004), (1.090, .050, zl + .004)], .006, ge, morbido=False)
    pannello(rett(2.700, .060, .015), le, .130, .012, y=-.690, smusso=.020)
    pannello(rett(.300, .110, .02), stoffa("carminio"), .090, .020, x=-.900, y=-.605, smusso=.024)
    for k, c in enumerate(("bianco", "giallo", "celeste")):
        pannello(rett(.150, .034, .012), pittura(c, 0, lucido=.1), .034, .090, x=-.480 + .190 * k, y=-.643, smusso=.012)
    pannello(gi(curva([(1.000, -.420), (1.080, -.390), (1.170, -.450), (1.150, -.600), (1.050, -.665), (1.000, -.650), (.950, -.665), (.850, -.600), (.830, -.450), (.920, -.390)])), pittura("rosso", .02, lucido=.9), .100, .066, smusso=.040)
    tubo([(1.000, -.420, .130), (1.020, -.320, .130)], .012, pittura("marrone", 0))
    pannello(spostata(ovale(.070, .030, 18), 1.090, -.330, 24), pittura("verde", 0), .012, .124, smusso=.004)


@insegna("copertino_zoia")
def f():
    """Borse: la borsa contenta: il manico è una risata al contrario, il sorriso è la cerniera aperta."""
    strada((3.2, 1.75))
    x = -.880
    cu = pittura("mattone", .06, lucido=.5)
    tubo([(x - .300, .220, .060), (x - .280, .560, .060), (x, .740, .060), (x + .280, .560, .060), (x + .300, .220, .060)], .042, pittura("marrone", .05, lucido=.6))
    z = pannello(gi(raccorda([(x, .320), (x + .480, .320), (x + .580, -.640), (x - .580, -.640), (x - .480, .320)], .09)), cu, .130, .016, smusso=.046)
    for s in (-1, 1):
        sagomato([spostata(poligono(24, .060), x + s * .300, .220), spostata(poligono(24, .034), x + s * .300, .220)[::-1]], .020, metallo("oro", .1, .1, .1), z, .006)
    occhi(x, .010, .170, .070, z, (0, .012))
    b = gi(curva([(x - .340, -.180), (x, -.240), (x + .340, -.180), (x + .220, -.420), (x, -.500), (x - .220, -.420)]))
    zb = pannello(b, pittura("bordeaux", 0), .006, z - .002, smusso=.002)
    for k in range(11):
        u = -.270 + .054 * k
        scatola(.030, .040, .008, metallo("oro", .1, .1, .1), x + u, -.222 + .36 * u * u - .012, zb, .002)
    pannello(ovale(.120, .070, 24), pittura("rosa", 0), .006, zb, x=x, y=-.430, smusso=.002)
    targa(.660, -.060, 1.50, .860, "marrone", "ocra", (("Zoia", SHRIK, .110, 1.02, .310, "giallo"), ("borse · accessori", SHRIK, -.240, 1.18, .125, "crema")))


@insegna("copertino_oro_17_e_mezzo")
def f():
    """Gioielleria: l'anello preciso al mezzo carato, sotto la lente dell'orafo."""
    strada((3.2, 1.8))
    x = -.920
    o = metallo("oro", .1, .1, .08)
    sagomato([spostata(poligono(70, .520), x, -.220), spostata(poligono(70, .410), x, -.220)[::-1]], .090, o, .020, .030)
    for g in (40, 60, 80, 100, 120, 140):
        pannello(spostata(rett(.030, .100, .008), x + .470 * math.cos(math.radians(g)), -.220 + .470 * math.sin(math.radians(g)), g - 90), o, .100, .020, smusso=.008)
    pannello(gi([(x - .240, .360), (x + .240, .360), (x + .340, .520), (x + .200, .680), (x - .200, .680), (x - .340, .520)]), liscio((.70, .92, 1.), .02, 1., .2), .080, .030, smusso=.034)
    zf = pannello(gi([(x - .200, .390), (x + .200, .390), (x + .110, .640), (x - .110, .640)]), liscio((.86, .97, 1.), .02, 1., .2), .006, .108, smusso=.002)
    piatta("17", ALFA, x - .090, -.220, .012, None, .260, pittura("bordeaux", .02))
    piatta("½", OSWALD, x + .220, -.210, .012, None, .250, pittura("bordeaux", .02))
    targa(.640, -.060, 1.56, .880, "verde", "ocra", (("Oro 17 e Mezzo", CINZEL, .100, 1.36, .180, "crema"), ("oro · argento", CINZEL, -.200, 1.00, .125, "giallo")))


@insegna("copertino_non_m_amo")
def f():
    """Caffè: m'ama, non m'ama: la margherita col cuore di caffè, e i petali già caduti."""
    strada((3.2, 1.75))
    x, y = -.860, .140
    bi = pittura("bianco", .02, lucido=.5)
    for k in range(13):
        if k in (9, 10, 12):
            continue
        g = 360 / 13 * k + 20
        pannello(gi(spostata(curva([(.240, .050), (.420, .110), (.620, .060), (.660, 0), (.620, -.060), (.420, -.110), (.240, -.050)]), x, y, g)), bi, .040, .012 + .002 * (k % 3) + .0003 * k, smusso=.016)
    pannello(poligono(50, .300), pittura("giallo", .03, lucido=.9), .100, .034, x=x, y=y, smusso=.036)
    sagomato([spostata(poligono(50, .290), x, y), spostata(poligono(50, .240), x, y)[::-1]], .020, pittura("giallo", .03, lucido=.9), .130, .008)
    zc = pannello(poligono(50, .242), pittura("marrone", 0, lucido=1.), .006, .133, x=x, y=y, smusso=.002)
    c = curva([(0, .030), (.060, .110), (.130, .080), (.110, -.020), (0, -.130), (-.110, -.020), (-.130, .080), (-.060, .110)], True, 6)
    sagomato([gi(spostata(c, x, y))], .003, pittura("crema", 0), zc, .001)
    for u, v, g in ((-.440, -.640, 20), (.080, -.660, -15), (.560, -.560, 40)):
        pannello(gi(spostata(curva([(-.200, .040), (0, .100), (.180, .060), (.210, 0), (.180, -.060), (0, -.100), (-.200, -.040)]), x + u, v, g)), bi, .030, .012, smusso=.012)
    targa(.700, .060, 1.42, .860, "bordeaux", "crema", (("Non m'Amo", PLAYBALL, .110, 1.20, .250, "crema"), ("colazioni · centrifugati", YESEVA, -.225, 1.20, .110, "giallo")))


@insegna("copertino_vecchia_osteria")
def f():
    """Ristorante: la vecchia osteria in persona: un fiasco impagliato col fazzoletto e gli occhiali."""
    strada((3.2, 1.85))
    x = -.920
    ve = liscio((.10, .26, .14), .05, 1., 0)
    pannello(rett(.170, .500, .04), ve, .090, .030, x=x, y=.560, smusso=.036)
    pannello(rett(.120, .120, .02), granuloso((.80, .62, .40), (.60, .42, .24), 30, .004, .9), .070, .034, x=x, y=.830, smusso=.022)
    z = pannello(ovale(.430, .470, 60), ve, .130, .020, x=x, y=-.060, smusso=.054)
    pa = vero("oak_veneer_01", .3, tinge=(.90, .72, .38), luce=1.2)
    pannello(gi(curva([(x - .470, -.240), (x, -.300), (x + .470, -.240), (x + .440, -.600), (x + .300, -.820), (x - .300, -.820), (x - .440, -.600)])), pa, .150, .024, smusso=.044)
    for k in range(9):
        u = -.360 + .090 * k
        tubo([(x + u, -.300, .176), (x + u * .92, -.560, .180), (x + u * .78, -.780, .168)], .010, pittura("marrone", .05))
    for y, w in ((-.420, .430), (-.620, .390)):
        tubo([(x - w, y + .030, .168), (x, y - .020, .186), (x + w, y + .030, .168)], .016, corda_())
    fa = stoffa("carminio")
    pannello(gi(curva([(x - .380, .160), (x - .300, .420), (x, .540), (x + .300, .420), (x + .380, .160), (x + .240, .290), (x, .340), (x - .240, .290)])), fa, .050, .130, smusso=.020)
    for u, v in ((-.200, .380), (-.050, .440), (.110, .430), (.240, .350)):
        sagomato([poligono(16, .024)], .003, pittura("bianco", 0), .1802, .001, x + u, v)
    occhi(x, .100, .140, .060, z, (0, -.010))
    for s in (-1, 1):
        sagomato([spostata(poligono(34, .110), x + s * .140, .100), spostata(poligono(34, .086), x + s * .140, .100)[::-1]], .016, metallo("oro", .1, .1, .1), z + .006, .006)
    segno([(x - .100, -.110), (x, -.150), (x + .100, -.110)], .022, pittura("carminio", 0), z)
    targa(.620, -.040, 1.58, .940, "notte", "ocra", (("Vecchia", BERK, .260, None, .230, "crema"), ("Osteria", BERK, .0, None, .230, "giallo"), ("cucina salentina", OSWALD, -.310, 1.10, .130, "crema")), legno=True)


@insegna("copertino_gioielli_del_lago")
def f():
    """Gioielleria: il mostro del lago, che al collo ha un filo di perle e non lo molla."""
    strada((3.2, 1.7))
    ve = pittura("verde", .05, lucido=.6)
    pannello(gi(curva([(-1.160, -.100), (-1.140, .360), (-1.200, .600), (-1.060, .760), (-.780, .740), (-.640, .620), (-.720, .520), (-.900, .520), (-.880, .200), (-.800, -.100)])), ve, .100, .030, smusso=.044)
    for s, u in ((-1, -1.090), (1, -.970)):
        pannello(gi(curva([(u - .030, .720), (u + .030, .720), (u + .020, .830), (u - .020, .830)])), pittura("bosco", 0), .040, .050, smusso=.014)
    sagomato([poligono(20, .040)], .004, pittura("bianco", 0), .130, .001, -.960, .650)
    sagomato([poligono(16, .022)], .004, pittura("nero", 0), .134, .001, -.950, .650)
    segno([(-.800, .590), (-.740, .575), (-.680, .610)], .014, pittura("notte", 0), .124)
    for k in range(9):
        t = k / 8
        pannello(poligono(20, .034), pittura("panna", 0, lucido=1.), .050, .122 - .05 * abs(2 * t - 1) + .0005 * k, x=-1.150 + .270 * t, y=.300 - .110 * math.sin(math.pi * t), smusso=.016)
    for x, w, h in ((-.300, .300, .420), (.360, .260, .320), (.920, .180, .220)):
        a = gi([(x + w * math.cos(math.radians(g)), -.120 + h * math.sin(math.radians(g))) for g in range(0, 181, 9)] + [(x - w, -.200), (x + w, -.200)])
        pannello(a, ve, .090, .024, smusso=.040)
        for k in (-1, 0, 1):
            pannello(gi([(x + k * .110 - .050, -.120 + h * (.93 - .1 * abs(k))), (x + k * .110 + .050, -.120 + h * (.93 - .1 * abs(k))), (x + k * .110, .010 + h * (.96 - .1 * abs(k)))]), pittura("bosco", 0), .040, .016, smusso=.012)
    for j, (c, y) in enumerate((("celeste", .010), ("azzurro", -.070))):
        o = [(-1.400 + 2.800 * k / 70, y + .030 * math.sin(k * .9 + j * 2)) for k in range(71)]
        pannello(gi(o + [(1.400, -.190), (-1.400, -.190)]), pittura(c, .03, lucido=.9), .060, .080 + .020 * j, smusso=.012)
    targa(0, -.480, 2.860, .640, "petrolio", "crema", (("Gioielli del Lago", YESEVA, .050, 2.10, .220, "crema"), ("oro · argento", YESEVA, -.200, 1.00, .115, "giallo")), z=.030)


@insegna("copertino_donna_sole")
def f():
    """Parrucchiere: il sole ha appena fatto la piega: i raggi vanno tutti dalla stessa parte."""
    strada((3.2, 1.85))
    x, y = -.760, .0
    cc = [pittura("giallo", .03, lucido=.6), pittura("arancio", .03, lucido=.6)]
    for k in range(14):
        g = 360 / 14 * k
        pannello(gi(spostata(curva([(.300, .130), (.480, .100), (.640, -.020), (.680, -.170), (.740, -.060), (.640, .110), (.500, .220), (.330, .210)]), x, y, g)), cc[k % 2], .050, .012 + .010 * (k % 2) + .0004 * k, smusso=.022)
    z = pannello(poligono(60, .440), pittura("giallo", .02, lucido=.6), .120, .030, x=x, y=y, smusso=.050)
    for s in (-1, 1):
        segno([(x + s * .080, .070), (x + s * .160, .040), (x + s * .240, .080)], .020, pittura("marrone", 0), z)
        for d in (.0, .05, .1):
            segno([(x + s * (.130 + d), .048), (x + s * (.140 + d * 1.25), .0)], .010, pittura("marrone", 0), z + .0004, .003)
        pannello(poligono(24, .056), pittura("arancio", 0), .004, z - .001, x=x + s * .240, y=-.080, smusso=.001)
    pannello(gi(curva([(x - .130, -.170), (x - .050, -.130), (x, -.150), (x + .050, -.130), (x + .130, -.170), (x, -.260)])), pittura("carminio", 0, lucido=.9), .016, z - .002, smusso=.006)
    targa(.780, -.020, 1.32, .880, "marrone", "giallo", (("Donna", LOBSTER, .240, None, .240, "crema"), ("Sole", LOBSTER, -.020, None, .250, "giallo"), ("taglio · piega", LOBSTER, -.310, .98, .125, "crema")))


@insegna("copertino_ciokku_cafe")
def f():
    """Caffè: la tavoletta scartata a metà, e ogni quadretto è una lettera."""
    strada((3.2, 1.7))
    ci = pittura("cacao", .02, lucido=.8)
    pannello(rett(2.560, .860, .04), ci, .050, .012, x=-.060, y=.260, smusso=.018)
    for k, t in enumerate("CIOKKU"):
        x = -1.120 + .424 * k
        a = rett(.380, .740, .03)
        z = pannello(a, ci, .050, .060, x=x, y=.260, smusso=.030)
        piatta(t, LILITA, x, .260, z, None, .360, pittura("crema", .0))
    ca = metallo("oro", .5, .1, .1)
    o = [(-1.420 + 2.840 * k / 40, .020 - .070 * (k % 2) - .10 * math.sin(k * .25)) for k in range(41)]
    pannello(gi(o + [(1.420, -.760), (-1.420, -.760)]), ca, .110, .016, smusso=.014)
    o = [(-1.420 + 2.840 * k / 40, -.110 - .020 * math.sin(k * .8)) for k in range(41)]
    z = pannello(gi(o + [(1.430, -.740), (-1.430, -.740)]), pittura("fucsia", .05, lucido=.4), .024, .124, smusso=.008)
    piatta("Cafè", LECKERLI, -.820, -.440, z, None, .270, pittura("crema", 0))
    piatta("caffè · cornetti · pasticciotti", OSWALD, .480, -.440, z, 1.56, .130, pittura("giallo", 0))


@insegna("copertino_ritocco_d_arte")
def f():
    """Arredamento: la sedia ritoccata a pennello: metà vecchia, metà opera d'arte."""
    strada((3.2, 1.9))
    x = -.960
    gr = vero("wood_table_worn", .8, tinge=(.62, .44, .30), luce=1.3)
    def sedia(mat, s, d):
        m = lambda p: gi([(x + s * u, v) for u, v in p])
        pannello(m([(.240, -.060), (.320, -.060), (.300, .780), (.240, .780)]), mat, .060, .012 + d, smusso=.020)
        for v in (.700, .480, .260):
            pannello(m([(.0, v - .050), (.260, v - .050), (.260, v + .050), (.0, v + .050)]), mat, .044, .018 + d, smusso=.004)
        pannello(m([(.0, -.140), (.400, -.140), (.400, .0), (.0, .0)]), mat, .110, .014 + d, smusso=.006)
        pannello(m([(.270, -.820), (.350, -.820), (.370, -.140), (.280, -.140)]), mat, .070, .020 + d, smusso=.022)
        pannello(m([(.0, -.520), (.290, -.520), (.290, -.440), (.0, -.440)]), mat, .040, .024 + d, smusso=.004)
    sedia(gr, -1, 0)
    sedia(pittura("petrolio", .02, lucido=.9), 1, .001)
    for u, v in ((.060, -.070), (.200, -.070), (.340, -.070)):
        pannello(stella(x + u, v, 6, .044, .022), pittura("giallo", 0), .004, .125, smusso=.001)
    m = lambda p: gi(spostata(p, x + .560, .420, -40))
    pannello(m([(-.026, .060), (.026, .060), (.016, .640), (-.016, .640)]), vero("lacquered_cherry_wood", .5, tinge=(.60, .22, .12)), .044, .060, smusso=.016)
    pannello(m(rett(.080, .150, .01)), metallo("ottone", .1), .056, .056, smusso=.018)
    pannello(m(curva([(-.040, -.070), (.040, -.070), (.050, -.180), (.0, -.320), (-.050, -.180)])), pittura("petrolio", 0, lucido=1.), .050, .058, smusso=.020)
    targa(.660, -.300, 1.52, .900, "crema", "bordeaux", (("Ritocco", OLEO, .240, None, .220, "bordeaux"), ("d'Arte", OLEO, -.020, None, .230, "petrolio"), ("mobili · arredo", OLEO, -.310, 1.06, .130, "bordeaux")))


@insegna("copertino_pinguino_freddo")
def f():
    """Surgelati: il pinguino che ha freddo: sciarpa, cappello col pon pon e i denti che battono."""
    strada((3.2, 1.85))
    x = -.960
    ne = pittura("ardesia", .03, lucido=.6)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .340, .150), (x + s * .480, -.060), (x + s * .530, -.360), (x + s * .420, -.300), (x + s * .340, -.120)])), ne, .060, .016, smusso=.026)
        pannello(ovale(.170, .070, 26), pittura("arancio", .02, lucido=.7), .100, .016, x=x + s * .170, y=-.790, smusso=.030)
    z = pannello(gi(curva([(x - .300, .420), (x, .560), (x + .300, .420), (x + .400, -.100), (x + .400, -.520), (x + .220, -.780), (x - .220, -.780), (x - .400, -.520), (x - .400, -.100)])), ne, .120, .020, smusso=.050)
    pannello(gi(curva([(x - .200, .380), (x, .300), (x + .200, .380), (x + .250, .180), (x + .290, -.200), (x + .270, -.540), (x, -.710), (x - .270, -.540), (x - .290, -.200), (x - .250, .180)])), pittura("bianco", .02, lucido=.4), .014, z - .004, smusso=.006)
    z += .010
    occhi(x, .240, .110, .052, z, (0, 0))
    pannello(gi([(x - .080, .160), (x + .080, .160), (x, .050)]), pittura("arancio", 0, lucido=.8), .050, z, smusso=.020)
    sc = stoffa("carminio")
    pannello(gi(curva([(x - .370, .060), (x, -.030), (x + .370, .060), (x + .380, -.070), (x, -.170), (x - .380, -.070)])), sc, .050, z, smusso=.020)
    zz = pannello(spostata(rett(.150, .400, .02), x + .200, -.280, 8), sc, .030, z + .010, smusso=.012)
    for k in range(3):
        sagomato([spostata(rett(.146, .030, .002), x + .190 + .016 * k, -.180 - .110 * k, 8)], .002, pittura("crema", 0), zz - .0005, .0005)
    ca = stoffa("azzurro")
    pannello(gi(curva([(x - .290, .440), (x - .220, .660), (x, .740), (x + .220, .660), (x + .290, .440)])), ca, .110, .040, smusso=.044)
    pannello(rett(.620, .120, .05), stoffa("crema"), .140, .036, x=x, y=.450, smusso=.040)
    pannello(poligono(24, .080), stoffa("crema"), .100, .040, x=x, y=.790, smusso=.036)
    targa(.620, -.040, 1.62, .900, "azzurro", "crema", (("Pinguino", PAYTONE, .250, 1.16, .200, "crema"), ("Freddo", PAYTONE, .010, None, .200, "notte"), ("pesce · verdure · gelati", OSWALD, -.290, 1.34, .125, "crema")))
    for u, v in ((.060, .640), (.700, .700), (1.240, .600)):
        for g in (0, 60, 120):
            c, s = .080 * math.cos(math.radians(g)), .080 * math.sin(math.radians(g))
            tubo([(u - c, v - s, .020 + .0002 * g), (u + c, v + s, .020 + .0002 * g)], .009, pittura("bianco", 0), morbido=False)


@insegna("copertino_old_kiccen")
def f():
    """Ristorante: la cucina economica della nonna, di ghisa: il nome è sullo sportello del forno."""
    strada((3.2, 1.85))
    gh = pittura("notte", .08, lucido=.6)
    ot = metallo("ottone", .15, .1, .1)
    for s in (-1, 1):
        pannello(gi(curva([(s * 1.120, -.660), (s * 1.300, -.660), (s * 1.340, -.860), (s * 1.220, -.870), (s * 1.160, -.780)])), gh, .110, .014, smusso=.030)
    z = pannello(rett(2.680, 1.040, .05), gh, .120, .016, y=-.170, smusso=.030)
    pannello(rett(2.860, .110, .03), pittura("ardesia", .05, lucido=.7), .160, .014, y=.370, smusso=.030)
    tubo([(-1.340, .220, .190), (1.340, .220, .190)], .020, ot, morbido=False)
    zf = pannello(rett(1.820, .700, .04), pittura("crema", .08, lucido=.8), .024, z - .002, filo=pittura("blu", 0), dentro=.030, spesso=.014, x=-.260, y=-.240, smusso=.010)
    piatta("Old Kiccen", BERK, -.260, -.160, zf, 1.50, .250, pittura("blu", .04))
    piatta("ciceri e tria · orecchiette", OSWALD, -.260, -.440, zf, 1.52, .125, pittura("bordeaux", 0))
    pannello(rett(.460, .300, .03), pittura("ardesia", .05, lucido=.6), .020, z, x=.990, y=-.060, smusso=.008)
    LUCI.append(sagomato([rett(.060, .200, .02)], .006, acceso((1., .36, .06), 1.2), z + .020, .002, .870, -.060))
    for k in range(1, 4):
        LUCI.append(sagomato([rett(.060, .200, .02)], .006, acceso((1., .36, .06), 1.2), z + .020, .002, .870 + .080 * k, -.060))
    pannello(rett(.460, .240, .03), pittura("ardesia", .05, lucido=.6), .020, z, x=.990, y=-.440, smusso=.008)
    pannello(rett(.200, .036, .015), ot, .030, z + .018, x=.990, y=-.400, smusso=.012)
    ra = metallo("rame", .1, .1, .1)
    pannello(rett(.620, .330, .05), ra, .150, .016, x=-.720, y=.590, smusso=.040)
    pannello(rett(.680, .050, .02), ra, .160, .016, x=-.720, y=.760, smusso=.022)
    pannello(poligono(20, .040), ot, .060, .060, x=-.720, y=.820, smusso=.018)
    for s in (-1, 1):
        tubo([(-.720 + s * .300, .660, .090), (-.720 + s * .400, .660, .090), (-.720 + s * .400, .560, .090), (-.720 + s * .300, .560, .090)], .016, ot)
    pannello(rett(.220, .520, .02), gh, .120, .012, x=1.020, y=.640, smusso=.036)
    for k, u in enumerate((-.1, .1)):
        tubo([(.160 + u, .500, .050), (.200 + u, .580, .050), (.130 + u, .680, .050), (.190 + u, .790, .050)], .018, pittura("bianco", 0))


@insegna("copertino_fratelli_bevi")
def f():
    """Copisteria: due fratelli identici che brindano: uno a colori, l'altro è la fotocopia in bianco e nero."""
    strada((3.2, 1.8))
    def boccale(x, s, cb, cs, cv):
        sagomato([spostata(rett(.260, .440, .10), x + s * .330, .280), spostata(rett(.140, .310, .06), x + s * .320, .280)[::-1]], .050, pittura(cv, 0, lucido=.9), .024, .014)
        z = pannello(rett(.560, .700, .05), pittura(cb, .02, lucido=1.), .100, .014, x=x, y=.270, smusso=.034)
        for k, (u, v, q) in enumerate(((-.200, .640, .110), (-.040, .680, .130), (.140, .660, .120), (.240, .600, .080))):
            pannello(poligono(28, q), pittura(cs, 0, lucido=.3), .110, .020 + .001 * k, x=x + u, y=v, smusso=.040)
        occhi(x, .330, .110, .052, z, (-s * .012, 0))
        segno([(x - .120, .190), (x, .120), (x + .120, .190)], .028, pittura("nero", 0), z)
    boccale(-.720, -1, "ocra", "crema", "giallo")
    boccale(.720, 1, "grigio", "bianco", "tortora")
    for g, l in ((60, .2), (90, .24), (120, .2)):
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        tubo([(.110 * c, .520 + .110 * s, .030), (l * 1.2 * c, .520 + l * 1.2 * s, .030)], .014, pittura("carminio", 0), morbido=False)
    piatta("=", ALFA, 0, .280, .012, None, .160, pittura("notte", 0))
    targa(0, -.470, 2.820, .720, "notte", "crema", (("Fratelli Bevi", SANSITA, .090, 2.10, .270, "crema"), ("stampe · fotocopie", SANSITA, -.215, 1.40, .130, "giallo")))


@insegna("copertino_centlal_bar")
def f():
    """Bar: la linea della metropolitana, con una fermata sola che conta: quella del caffè."""
    strada((3.2, 1.05))
    z = pannello(rett(2.880, .920, .05), pittura("crema", .06, lucido=.8), .036, .012, filo=pittura("marrone", 0), dentro=.034, spesso=.014, smusso=.010)
    ca = pittura("carminio", 0, lucido=.6)
    scatola(2.560, .050, .006, ca, 0, .250, z, .002)
    for k, u in enumerate((-1.160, -.820, -.480, .480, .820, 1.160)):
        pannello(poligono(28, .060), ca, .010, z + .001, x=u, y=.250, smusso=.003)
        sagomato([poligono(24, .038)], .003, pittura("bianco", 0), z + .011, .001, u, .250)
    pannello(poligono(50, .170), ca, .014, z + .001, x=0, y=.250, smusso=.005)
    zc = pannello(poligono(50, .140), pittura("bianco", 0, lucido=.8), .006, z + .014, x=0, y=.250, smusso=.002)
    figura_("coffee-cup", 0, .250, zc, .190, pittura("marrone", 0), d=.006)
    piatta("Central Bar", ALFA, 0, -.080, z, 2.060, .230, pittura("marrone", .02))
    piatta("caffè · cornetti · pasticciotti", OSWALD, 0, -.315, z, 1.900, .110, pittura("carminio", 0))


@insegna("copertino_principessa_botter")
def f():
    """Pub: la principessa Botter: corona, trecce bionde e una pancia di cento litri."""
    strada((3.2, 1.9))
    x = -.920
    le = vero("wood_table_worn", .9, tinge=(.56, .34, .18), luce=1.3)
    for s in (-1, 1):
        for k in range(6):
            for e in (-1, 1):
                pannello(spostata(ovale(.072, .044, 20), x + s * (.480 + .010 * k) + e * .028, .180 - .100 * k, 90 - e * 34), pittura("giallo" if e > 0 else "ocra", .02, lucido=.5), .050, .020 + .002 * k + .004 * (e > 0), smusso=.020)
        pannello(rett(.110, .050, .015), stoffa("fucsia"), .070, .030, x=x + s * .540, y=-.440, smusso=.018)
    z = pannello(gi(curva([(x - .360, .460), (x + .360, .460), (x + .480, .0), (x + .480, -.300), (x + .360, -.780), (x - .360, -.780), (x - .480, -.300), (x - .480, .0)])), le, .140, .020, smusso=.054)
    for u in (-.300, -.150, 0, .150, .300):
        tubo([(x + u * .84, .420, z - .008), (x + u * 1.15, -.160, z - .002), (x + u * .84, -.740, z - .008)], .005, pittura("cacao", 0))
    fe = metallo("acciaio", .25, .15, .1)
    for y, w in ((.300, .410), (-.400, .460), (-.620, .400)):
        pannello(gi([(x - w, y - .035), (x, y - .050), (x + w, y - .035), (x + w, y + .035), (x, y + .020), (x - w, y + .035)]), fe, .030, z - .020, smusso=.006)
    occhi(x, .090, .140, .060, z, (0, 0))
    pannello(gi(curva([(x - .100, -.110), (x - .036, -.080), (x, -.094), (x + .036, -.080), (x + .100, -.110), (x, -.190)])), pittura("carminio", 0, lucido=.9), .016, z, smusso=.006)
    o = metallo("oro", .1, .1, .1)
    pannello(gi([(x - .280, .480), (x + .280, .480), (x + .340, .800), (x + .170, .640), (x, .860), (x - .170, .640), (x - .340, .800)]), o, .070, .060, smusso=.022)
    for u, v, c in ((-.340, .800, "fucsia"), (0, .860, "fucsia"), (.340, .800, "fucsia")):
        pannello(poligono(20, .040), pittura(c, 0, lucido=1.), .050, .070, x=x + u, y=v - .010, smusso=.018)
    targa(.640, -.080, 1.52, .920, "cacao", "ocra", (("Principessa", SANCREEK, .250, 1.26, .210, "crema"), ("Botter", SANCREEK, -.010, None, .240, "giallo"), ("birre · panini", SANCREEK, -.310, .96, .120, "crema")))


@insegna("copertino_incolto_store")
def f():
    """Abbigliamento: la gruccia lasciata all'aperto: ci è cresciuto il prato, coi fiori."""
    strada((3.2, 1.7))
    le = vero("oak_veneer_01", .5, tinge=(.74, .52, .30), luce=1.1)
    tubo([(0, .420, .060), (0, .540, .060), (.090, .610, .060), (.080, .730, .060), (-.030, .770, .060), (-.110, .700, .060)], .022, metallo("acciaio", .15, .1, .1))
    r = random.Random(43)
    for k in range(64):
        u = -1.240 + 2.480 * k / 63
        y = .400 - .300 * (abs(u) / 1.24) ** 1.3
        h = r.uniform(.12, .30)
        d = r.uniform(-.09, .09)
        pannello(gi([(u - .020, y - .02), (u + .020, y - .02), (u + d * .6 + .010, y + h * .6), (u + d, y + h)]), pittura(("verde", "bosco", "oliva")[k % 3], .02, lucido=.3), .020, .016 + .0009 * ((k * 11) % 64), smusso=.006)
    pannello(gi(curva([(-1.300, .100), (-.700, .320), (0, .450), (.700, .320), (1.300, .100), (1.280, -.010), (.700, .170), (0, .280), (-.700, .170), (-1.280, -.010)])), le, .070, .080, smusso=.030)
    for u, v, c in ((-.960, .440, "bianco"), (-.480, .600, "carminio"), (.420, .610, "giallo"), (.820, .510, "bianco"), (1.100, .380, "fucsia")):
        tubo([(u, v - .240, .085), (u, v, .085)], .008, pittura("bosco", 0), morbido=False)
        for k in range(6):
            pannello(spostata(ovale(.046, .030, 14), u + .050 * math.cos(math.pi * k / 3), v + .050 * math.sin(math.pi * k / 3), 60 * k), pittura(c, 0), .016, .090 + .0005 * k, smusso=.006)
        pannello(poligono(14, .026), pittura("ocra" if c != "giallo" else "marrone", 0), .016, .104, x=u, y=v, smusso=.006)
    targa(0, -.420, 2.700, .700, "cacao", "ocra", (("Incolto Store", LOBSTER, .090, 2.00, .260, "crema"), ("moda donna · uomo", LOBSTER, -.205, 1.40, .130, "giallo")), legno=True)


@insegna("copertino_malerba")
def f():
    """Erboristeria: la malerba nel vasetto: occhiali scuri, muso duro, e non muore mai."""
    strada((3.2, 1.85))
    x = -.920
    for k in range(9):
        g = 90 + (k - 4) * 26
        pannello(gi(spostata([(.100, -.050), (.260, -.090), (.330, -.030), (.430, -.060), (.480, .0), (.620, .0), (.480, .030), (.430, .070), (.330, .040), (.260, .090), (.100, .050)], x, .160, g)), pittura("bosco" if k % 2 else "verde", .04, lucido=.5), .030, .016 + .003 * (k % 3) + .0005 * k, smusso=.012)
    z = pannello(gi(curva([(x - .330, .180), (x - .200, .420), (x, .480), (x + .200, .420), (x + .330, .180), (x + .260, -.080), (x, -.160), (x - .260, -.080)])), pittura("verde", .04, lucido=.5), .090, .050, smusso=.040)
    ne = plastica("nero", .05, 1.)
    for s in (-1, 1):
        pannello(gi([(x + s * .010, .270), (x + s * .290, .310), (x + s * .260, .150), (x + s * .140, .120), (x + s * .040, .170)]), ne, .026, z - .002 + (.001 if s > 0 else 0), smusso=.009)
    segno([(x - .110, .010), (x + .020, .040), (x + .120, .010)], .026, pittura("notte", 0), z)
    tubo([(x + .100, .012, z + .010), (x + .260, -.030, z + .030)], .010, pittura("ocra", 0), morbido=False)
    pannello(gi([(x - .330, -.260), (x + .330, -.260), (x + .250, -.800), (x - .250, -.800)]), pittura("mattone", .06, lucido=.2), .130, .014, smusso=.046)
    pannello(rett(.780, .150, .03), pittura("mattone", .06, lucido=.2), .160, .014, x=x, y=-.210, smusso=.038)
    figura_("skull-crossed-bones", x, -.530, .144, .240, pittura("crema", 0), d=.006)
    targa(.640, -.040, 1.58, .900, "notte", "verde", (("Malerba", SANSITA, .110, 1.24, .290, "crema"), ("tisane · erbe · miele", SANSITA, -.240, 1.28, .125, "giallo")), legno=True)


@insegna("copertino_de_paolinis")
def f():
    """Ottica: il tabellone per la vista: il nome si legge riga per riga, se ci riesci."""
    strada((3.2, 1.85))
    z = pannello(rett(2.300, 1.720, .03), pittura("bianco", .03, lucido=.6), .060, .012, filo=pittura("nero", 0), dentro=.040, spesso=.012, smusso=.014)
    ne = pittura("nero", 0)
    for t, y, h, p in (("D E", .560, .340, .0), ("P A O L I", .140, .260, .0), ("N I S", -.200, .200, .0)):
        piatta(t, ALFA, -.100, y, z, None, h, ne)
    scatola(1.700, .012, .003, pittura("carminio", 0), -.100, -.370, z, 0)
    piatta("occhiali · lenti", ALFA, .070, -.480, z, 1.200, .130, pittura("carminio", 0))
    piatta("se leggi qui, sei già a posto", OSWALD, .300, -.690, z, 1.100, .080, ne)
    for k, (t, y) in enumerate((("1/10", .560), ("5/10", .140), ("8/10", -.200), ("10/10", -.490))):
        piatta(t, OSWALD, .960, y, z, None, .070, pittura("grigio", 0))
    oc = plastica("carminio", .05, 1.)
    for s in (-1, 1):
        sagomato([spostata(ovale(.250, .190, 40), -.990 + s * .270, -.690), spostata(ovale(.200, .140, 40), -.990 + s * .270, -.690)[::-1]], .040, oc, z + .020, .014)
    tubo([(-1.050, -.670, z + .050), (-.990, -.640, z + .055), (-.930, -.670, z + .050)], .020, oc)


@insegna("copertino_la_semidea")
def f():
    """Parrucchiere: il capitello ionico: le volute sono boccoli appena fatti."""
    strada((3.2, 1.9))
    x = -.920
    ma = granuloso((.92, .89, .82), (.82, .78, .70), 10, .003, .6)
    z = pannello(rett(.520, .960, .01), ma, .100, .014, x=x, y=-.340, smusso=.024)
    for k in range(5):
        pannello(rett(.060, .900, .028), pittura("tortora", 0, lucido=.1), .003, z - .001, x=x - .190 + .095 * k, y=-.340, smusso=.001)
    pannello(rett(.720, .110, .02), ma, .130, .014, x=x, y=-.840, smusso=.030)
    pannello(rett(.640, .090, .03), ma, .124, .014, x=x, y=.160, smusso=.034)
    bi = pittura("ocra", .03, lucido=.6)
    for s in (-1, 1):
        cx, cy = x + s * .380, .340
        zz = pannello(poligono(44, .240), bi, .110, .020, x=cx, y=cy, smusso=.040)
        sp = [(cx + s * (.225 - .00021 * g) * math.cos(math.radians(90 - g)), cy + (.225 - .00021 * g) * math.sin(math.radians(90 - g)), zz + .002) for g in range(0, 960, 20)]
        tubo(sp, .018, pittura("marrone", 0))
        tubo([(cx + s * .15, cy - .16, .060), (cx + s * .20, cy - .36, .060), (cx + s * .10, cy - .50, .060), (cx + s * .16, cy - .66, .060)], .030, bi)
    pannello(gi(curva([(x - .420, .590), (x, .500), (x + .420, .590), (x + .420, .440), (x, .330), (x - .420, .440)])), bi, .100, .024, smusso=.036)
    pannello(rett(1.060, .120, .02), ma, .140, .014, x=x, y=.670, smusso=.030)
    targa(.660, -.100, 1.50, .900, "notte", "ocra", (("La Semidea", CINZEL, .110, 1.28, .210, "crema"), ("taglio · colore · piega", CINZEL, -.220, 1.28, .100, "giallo")))


@insegna("copertino_i_glanai")
def f():
    """Ristorante: il covone infilzato sulla forchetta: dal granaio dritto al piatto."""
    strada((3.2, 1.3))
    ac = metallo("acciaio", .1, .08, .08)
    y = .060
    pannello(gi(curva([(-.620, y + .030), (-.620, y - .030), (-1.380, y - .060), (-1.440, y), (-1.380, y + .060)])), ac, .050, .130, smusso=.020)
    pannello(gi(raccorda([(-.480, y + .190), (-.480, y - .190), (-.640, y - .120), (-.700, y), (-.640, y + .120)], .06)), ac, .046, .131, smusso=.018)
    for k in range(4):
        pannello(rett(.560, .044, .020), ac, .040, .132, x=-.240, y=y - .168 + .112 * k, smusso=.014)
    gr = [pittura("giallo", .04, lucido=.3), pittura("ocra", .04, lucido=.3)]
    for k in range(13):
        a = -1 + 2 * k / 12
        tubo([(-.820 - .16 * (1 - abs(a)), y + .300 * a, .090 + .002 * (k % 4)), (-.480, y + .100 * a, .110 + .002 * (k % 4)), (-.100, y + .420 * a, .090 + .002 * (k % 4))], .018, gr[k % 2])
        g = math.degrees(math.atan2(.320 * a, .38))
        for j in range(4):
            for s in (-1, 1):
                q = spostata([(.060 * j, s * .026)], -.110, y + .420 * a, g)[0]
                pannello(spostata(ovale(.040, .018, 12), q[0], q[1], g + s * 28), gr[(j + k) % 2], .030, .080 + .0015 * k + .0002 * j, smusso=.010)
    targa(.820, .0, 1.160, .860, "bosco", "ocra", (("I Granai", OLEO, .110, .96, .240, "crema"), ("cucina salentina", OLEO, -.210, .98, .120, "giallo")), legno=True)


@insegna("copertino_tramontanina")
def f():
    """Pelletteria: la tramontana soffia, e le borse volano via con la cinghia al vento."""
    strada((3.2, 1.8))
    nu = pittura("bianco", .02, lucido=.3)
    for k, (u, v, q) in enumerate(((-1.280, .440, .140), (-1.140, .600, .190), (-.900, .670, .190), (-.680, .560, .170), (-1.220, .330, .140), (-.700, .340, .150), (-.960, .460, .310))):
        z = pannello(poligono(40, q), nu, .100, .012 + .004 * k, x=u, y=v, smusso=.040)
    for u in (-1.060, -.860):
        segno([(u - .060, .580), (u, .610), (u + .060, .580)], .022, pittura("notte", 0), z)
    for u in (-1.150, -.770):
        pannello(poligono(26, .056), pittura("rosa", 0), .004, z - .001, x=u, y=.470, smusso=.001)
    sagomato([spostata(poligono(30, .066), -.950, .380), spostata(poligono(30, .036), -.950, .380)[::-1]], .020, pittura("carminio", 0), z, .007)
    sagomato([poligono(24, .037)], .003, pittura("notte", 0), z, .0005, -.950, .380)
    for y, l, a in ((.560, .720, .040), (.400, .900, .030), (.240, .640, -.030)):
        tubo([(-.460, y * .7 + .13, .030), (-.360 + l * .33, y + a, .030), (-.360 + l * .66, y - a, .030), (-.360 + l, y + a, .030)], .014, pittura("celeste", 0))
    for X, Y, g, c, q in ((.700, .440, -24, "mattone", 1.), (1.190, .640, 18, "petrolio", .62)):
        m = lambda p: gi(spostata([(u * q, v * q) for u, v in p], X, Y, g))
        pannello(m(raccorda([(0, .160), (.260, .160), (.300, -.220), (-.300, -.220), (-.260, .160)], .05)), pittura(c, .04, lucido=.5), .100, .030, smusso=.034)
        zb = pannello(m(raccorda([(0, .170), (.270, .170), (.240, -.010), (0, -.070), (-.240, -.010), (-.270, .170)], .03)), pittura(c, .04, lucido=.5), .020, .126, smusso=.008)
        pannello(gi(spostata([(u * q, v * q - .050 * q) for u, v in rett(.080, .070, .012)], X, Y, g)), metallo("oro", .1, .1, .1), .012, zb, smusso=.004)
        p = spostata([(-.240 * q, .150 * q), (-.100 * q, .320 * q), (.180 * q, .300 * q), (.360 * q, .400 * q), (.560 * q, .330 * q)], X, Y, g)
        tubo([(u, min(v, .850), .060) for u, v in p], .020 * q, pittura("marrone", .02))
    targa(0, -.420, 2.820, .740, "cacao", "ocra", (("Tramontanina", SANSITA, .100, 2.20, .280, "crema"), ("borse · cinture · portafogli", SANSITA, -.215, 1.90, .130, "giallo")), legno=True)


@insegna("copertino_anaelle")
def f():
    """Estetica: la boccetta di profumo con le ali: si apre, e tutti si girano."""
    strada((3.2, 1.75))
    x = -.840
    for s in (-1, 1):
        for k in range(6):
            g = 62 - 20 * k
            l = .560 - .050 * k
            p = curva([(.060, .050), (l * .6, .090), (l, .030), (l * .95, -.040), (l * .5, -.060), (.060, -.050)])
            q = spostata(p, 0, 0, g)
            pannello(gi([(x + s * (.200 + u * .82), .080 + v) for u, v in q]), pittura("bianco", .02, lucido=.4), .034, .014 + .006 * k + (.001 if s > 0 else 0), smusso=.014)
    z = pannello(gi(raccorda([(x, .200), (x + .300, .200), (x + .360, -.600), (x - .360, -.600), (x - .300, .200)], .10)), pittura("rosa", .0, lucido=1.), .120, .050, smusso=.046)
    zt = pannello(rett(.400, .260, .02), pittura("crema", 0), .006, z, x=x, y=-.260, smusso=.002)
    piatta("elle", PLAYBALL, x, -.260, zt, None, .130, pittura("bordeaux", 0))
    o = metallo("oro", .1, .1, .1)
    pannello(rett(.200, .120, .02), o, .100, .060, x=x, y=.250, smusso=.030)
    pannello(poligono(40, .140), o, .100, .060, x=x, y=.420, smusso=.046)
    sagomato(sposta(anello(.190, .046, .022, 44), x, .720), .020, o, .040, .008)
    targa(.720, -.040, 1.40, .860, "bordeaux", "rosa", (("Anaelle", PLAYBALL, .110, 1.14, .280, "crema"), ("bellezza · benessere", YESEVA, -.235, 1.16, .110, "rosa")))


@insegna("copertino_storico_130")
def f():
    """Bar: il cartello del centotrenta, e la tazzina che passa a tavoletta."""
    strada((3.2, 1.75))
    x = -.920
    pannello(rett(.070, .500, .01), metallo("acciaio", .2), .050, .012, x=x, y=-.600, smusso=.020)
    z = pannello(poligono(70, .540), pittura("bianco", .05, lucido=.8), .050, .024, x=x, y=.240, smusso=.014)
    sagomato([spostata(poligono(70, .530), x, .240), spostata(poligono(70, .420), x, .240)[::-1]], .004, pittura("rosso", .04, lucido=.8), z, .001)
    piatta("130", OSWALD, x, .240, z, .640, .360, pittura("nero", 0), peso=700)
    X, Y = .760, .560
    bi = pittura("bianco", .03, lucido=.9)
    m = lambda p: gi(spostata(p, X, Y, -12))
    sagomato([m(spostata(ovale(.110, .100, 26), -.240, .0)), m(spostata(ovale(.060, .055, 26), -.235, .0))[::-1]], .030, bi, .030, .012)
    pannello(m(curva([(-.230, .120), (.230, .120), (.200, -.060), (.080, -.160), (-.080, -.160), (-.200, -.060)])), bi, .090, .024, smusso=.034)
    pannello(m(spostata(ovale(.290, .040, 30), 0, -.190)), bi, .060, .018, smusso=.020)
    for k, (y, l) in enumerate(((.680, .46), (.600, .62), (.520, .40), (.440, .56))):
        pannello(gi([(.440, y + .014), (.440, y - .014), (.440 - l, y)]), pittura("azzurro", 0), .016, .014, smusso=.004)
    for k, (u, v) in enumerate(((.700, .760), (.560, .800))):
        pannello(goccia(0, 0, .090, .050, 200), pittura("marrone", 0, lucido=1.), .030, .020, x=u, y=v, smusso=.012)
    targa(.620, -.220, 1.66, .860, "blu", "crema", (("Storico 130", LILITA, .110, 1.42, .230, "crema"), ("caffè · aperitivi", LILITA, -.220, 1.16, .130, "giallo")))


@insegna("copertino_ge_ne_rel")
def f():
    """Elettronica: il generale è una spina, col berretto, le medaglie e i baffi. Comanda la corrente."""
    strada((3.2, 1.9))
    x = -.920
    ac = metallo("acciaio", .1, .08, .08)
    tubo([(x, -.700, .060), (x, -.860, .050), (x + .140, -.890, .040), (x + .420, -.840, .040)], .040, plastica("nero", .1, .5))
    z = pannello(gi(raccorda([(x, .360), (x + .400, .360), (x + .440, -.300), (x + .200, -.740), (x - .200, -.740), (x - .440, -.300), (x - .400, .360)], .10)), plastica("crema", .06, .8), .130, .020, smusso=.050)
    occhi(x, .160, .150, .058, z, (0, 0))
    for s in (-1, 1):
        segno([(x + s * .060, .250), (x + s * .240, .290)], .034, pittura("grigio", 0), z)
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.040), (.120, -.010), (.240, -.040), (.330, .040), (.340, -.060), (.240, -.160), (.090, -.130), (0, -.090)])]), pittura("grigio", 0, lucido=.3), .026, z + (.002 if s > 0 else 0), smusso=.010)
    for k, c in enumerate(("carminio", "giallo", "azzurro")):
        u = x - .200 + .200 * k
        pannello(rett(.090, .100, .005), stoffa(c), .008, z, x=u, y=-.330, smusso=.003)
        pannello(stella(u, -.450, 5, .070, .032), metallo("oro", .1, .1, .1), .014, z, smusso=.004)
    ve = pittura("bosco", .03, lucido=.3)
    for u in (-.150, .150):
        pannello(rett(.070, .300, .02), ac, .050, .020, x=x + u, y=.760, smusso=.020)
    pannello(gi(curva([(x - .480, .440), (x - .520, .640), (x - .300, .760), (x, .790), (x + .300, .760), (x + .520, .640), (x + .480, .440)])), ve, .140, .040, smusso=.050)
    pannello(rett(.940, .100, .02), pittura("carminio", .02), .156, .040, x=x, y=.440, smusso=.020)
    pannello(gi(curva([(x - .440, .400), (x, .440), (x + .440, .400), (x + .260, .310), (x, .290), (x - .260, .310)])), plastica("nero", .04, 1.), .176, .040, smusso=.024)
    pannello(stella(x, .620, 5, .100, .046), metallo("oro", .1, .1, .1), .020, .178, smusso=.007)
    targa(.660, -.060, 1.50, .880, "verde", "crema", (("Ge.Ne.Rel.", ALFA, .110, 1.28, .190, "crema"), ("elettronica · casa", OSWALD, -.215, 1.14, .130, "giallo")))


@insegna("copertino_oro_matto")
def f():
    """Gioielleria: il cappello del giullare tutto d'oro, e al posto dei sonagli gli anelli."""
    strada((3.2, 1.85))
    x = -.840
    o = metallo("oro", .15, .1, .1)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(.060, -.160), (.100, .240), (.300, .520), (.520, .460), (.640, .200), (.560, .160), (.460, .260), (.400, .060), (.380, -.160)])]), pittura("fucsia" if s < 0 else "viola", .03, lucido=.6), .100, .020 + (.002 if s > 0 else 0), smusso=.044)
    pannello(gi(curva([(x - .230, -.160), (x - .200, .300), (x - .040, .760), (x + .040, .760), (x + .200, .300), (x + .230, -.160)])), o, .120, .034, smusso=.050)
    for u, v in ((-.560, .060), (.560, .060)):
        sagomato([spostata(poligono(36, .120), x + u, v), spostata(poligono(36, .084), x + u, v)[::-1]], .034, o, .060, .014)
        pannello(gi([(x + u - .050, v - .120), (x + u + .050, v - .120), (x + u + .070, v - .160), (x + u, v - .230), (x + u - .070, v - .160)]), pittura("celeste", 0, lucido=1.), .040, .060, smusso=.014)
    pannello(rett(.960, .170, .05), stoffa("crema"), .150, .020, x=x, y=-.170, smusso=.044)
    z = pannello(gi(curva([(x - .320, -.260), (x + .320, -.260), (x + .300, -.560), (x, -.800), (x - .300, -.560)])), pittura("crema", .02, lucido=.3), .090, .024, smusso=.038)
    occhi(x, -.390, .130, .056, z, (.014, .012))
    pannello(gi(curva([(x - .180, -.510), (x, -.560), (x + .180, -.510), (x + .080, -.660), (x - .080, -.660)])), pittura("carminio", 0), .006, z - .002, smusso=.002)
    targa(.740, -.060, 1.36, .880, "viola", "ocra", (("Oro Matto", LECKERLI, .110, 1.14, .250, "giallo"), ("gioielli · orologi", YESEVA, -.225, 1.12, .120, "crema")))


@insegna("copertino_la_yogurderia")
def f():
    """Caffè: il vasetto di yogurt con la linguetta di fuori, e sulla testa la fragola."""
    strada((3.2, 1.85))
    x = -.900
    bi = pittura("bianco", .02, lucido=.7)
    pannello(gi(curva([(x - .440, .260), (x - .400, .640), (x, .860), (x + .400, .640), (x + .440, .260)])), metallo("acciaio", .15, .1, .1), .024, .012, smusso=.008)
    z = pannello(gi(raccorda([(x, .260), (x + .460, .260), (x + .360, -.760), (x - .360, -.760), (x - .460, .260)], .07)), bi, .130, .030, smusso=.046)
    pannello(rett(1.000, .090, .03), bi, .160, .026, x=x, y=.260, smusso=.032)
    for k, (u, v, q) in enumerate(((-.240, .360, .130), (.000, .420, .170), (.240, .360, .130))):
        pannello(poligono(36, q), pittura("crema", 0, lucido=.8), .110, .030 + .002 * k, x=x + u, y=v, smusso=.046)
    fr = gi(curva([(x - .130, .600), (x, .640), (x + .130, .600), (x + .100, .440), (x, .340), (x - .100, .440)]))
    zf = pannello(fr, pittura("rosso", 0, lucido=.9), .080, .090, smusso=.034)
    for u, v in ((-.050, .540), (.050, .550), (0, .470), (-.040, .420), (.045, .440)):
        sagomato([ovale(.008, .013, 10)], .002, pittura("giallo", 0), zf, .0004, x + u, v)
    for g in (30, 90, 150):
        pannello(gi(spostata(curva([(0, .030), (.090, .030), (.130, 0), (.090, -.030), (0, -.030)]), x, .610, g)), pittura("verde", 0), .018, zf - .010 + .0005 * g / 30, smusso=.006)
    f_ = gi([(x - .416, .0), (x + .416, .0), (x + .376, -.420), (x - .376, -.420)])
    zb = pannello(f_, pittura("rosa", 0, lucido=.8), .004, z, smusso=.001)
    occhi(x, -.090, .140, .056, zb, (0, 0))
    segno([(x - .130, -.240), (x, -.290), (x + .130, -.240)], .024, pittura("bordeaux", 0), zb)
    pannello(gi(curva([(x - .010, -.285), (x + .100, -.270), (x + .090, -.400), (x + .010, -.390)])), pittura("carminio", 0), .014, zb, smusso=.005)
    targa(.640, -.060, 1.54, .880, "cacao", "ocra", (("La Yogurteria", SANSITA, .110, 1.34, .220, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.220, 1.34, .115, "giallo")))


@insegna("copertino_er_meno")
def f():
    """Caffè: la tazzina più piccola del mondo, che dietro fa un'ombra con due bicipiti così."""
    strada((3.2, 1.85))
    x = -.820
    om = pittura("petrolio", .0, lucido=.1)
    pannello(gi(curva([(x - .340, .660), (x + .340, .660), (x + .320, .100), (x + .180, -.240), (x - .180, -.240), (x - .320, .100)])), om, .012, .012, smusso=.003)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(.280, .360), (.420, .480), (.560, .420), (.540, .620), (.460, .700), (.480, .830), (.600, .850), (.680, .720), (.720, .400), (.640, .220), (.440, .180), (.300, .180)], True, 6)]), om, .012, .0125 + (.0003 if s > 0 else 0), smusso=.003)
    pannello(spostata(ovale(.350, .070, 40), x, .660), pittura("cacao", 0), .010, .019, smusso=.002)
    for s in (-1, 1):
        sagomato([poligono(24, .056)], .004, pittura("bianco", 0), .024, .001, x + s * .120, .400)
        sagomato([poligono(18, .026)], .003, pittura("nero", 0), .028, .0005, x + s * .112, .390)
        segno([(x + s * .050, .470), (x + s * .200, .520)], .030, pittura("notte", 0), .024)
    segno([(x - .120, .220), (x, .190), (x + .120, .220)], .030, pittura("bianco", 0), .024)
    bi = pittura("bianco", .02, lucido=.9)
    y = -.560
    pannello(spostata(ovale(.240, .036, 30), x, y - .150), bi, .080, .030, smusso=.020)
    sagomato([spostata(ovale(.070, .070, 24), x + .170, y + .020), spostata(ovale(.038, .038, 24), x + .168, y + .020)[::-1]], .024, bi, .050, .009)
    z = pannello(gi(curva([(x - .160, y + .110), (x + .160, y + .110), (x + .140, y - .030), (x + .060, y - .120), (x - .060, y - .120), (x - .140, y - .030)])), bi, .080, .050, smusso=.030)
    occhi(x, y + .030, .060, .028, z, (0, .004))
    segno([(x - .040, y - .050), (x + .050, y - .040)], .014, pittura("nero", 0), z)
    targa(.700, -.040, 1.44, .860, "petrolio", "crema", (("Er Meno", ALFA, .110, 1.20, .240, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.225, 1.24, .110, "giallo")))


@insegna("copertino_la_caffettiera")
def f():
    """Caffetteria: la moka sul fuoco col coperchio che balla: la pettegola del quartiere."""
    strada((3.2, 1.25))
    x = -.980
    al = metallo("acciaio", .15, .1, .08)
    ne = plastica("nero", .06, .9)
    for k in range(7):
        pannello(goccia(0, 0, .120, .060, 90), pittura("azzurro", 0, lucido=.8), .020, .014, x=x - .210 + .070 * k, y=-.530, smusso=.007)
    pannello(gi([(x - .270, -.440), (x + .270, -.440), (x + .210, -.110), (x - .210, -.110)]), al, .110, .016, smusso=.020)
    z = pannello(gi([(x - .210, -.060), (x + .210, -.060), (x + .270, .300), (x - .270, .300)]), al, .110, .016, smusso=.020)
    for u in (-.5, .5):
        for a, b, y0, y1 in ((.270, .210, -.440, -.110), (.210, .270, -.060, .300)):
            tubo([(x + u * a, y0 + .020, z), (x + u * b, y1 - .020, z)], .006, al, morbido=False)
    pannello(rett(.460, .060, .02), al, .130, .016, x=x, y=-.085, smusso=.020)
    pannello(gi([(x - .260, .300), (x - .260, .140), (x - .380, .300)]), al, .070, .020, smusso=.016)
    pannello(gi(raccorda([(x + .250, .260), (x + .450, .260), (x + .420, -.120), (x + .340, -.120), (x + .350, .170), (x + .250, .170)], .025)), ne, .060, .030, smusso=.022)
    m = lambda p: gi(spostata(p, x + .020, .400, 14))
    pannello(m([(-.270, -.030), (.270, -.030), (.060, .070), (-.060, .070)]), al, .110, .018, smusso=.024)
    pannello(m(spostata(rett(.080, .080, .02), 0, .100)), ne, .060, .034, smusso=.024)
    occhi(x, .160, .090, .042, z, (0, .006))
    segno([(x - .080, .050), (x, .010), (x + .080, .050)], .022, pittura("nero", 0), z)
    targa(.480, .010, 1.840, .880, "bosco", "ocra", (("La Caffettiera", OLEO, .110, 1.58, .260, "crema"), ("caffè leccese · dolci", OLEO, -.215, 1.30, .130, "giallo")), legno=True)


@insegna("copertino_teutonico")
def f():
    """Gelateria: il guerriero teutonico: per elmo ha il cono a punta, e la barba è panna."""
    strada((3.2, 1.9))
    x = -.920
    ci = granuloso((.86, .62, .32), (.74, .48, .20), 14, .004, .7)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(.300, .180), (.470, .200), (.600, .340), (.620, .560), (.520, .420), (.420, .340), (.300, .320)])]), pittura("crema", .04, lucido=.5), .070, .030, smusso=.030)
    z = pannello(poligono(60, .400), pittura("salmone", .02, lucido=.5), .120, .020, x=x, y=-.100, smusso=.050)
    co = gi([(x - .400, .140), (x + .400, .140), (x + .030, .880), (x - .030, .880)])
    zc = pannello(co, ci, .130, .030, smusso=.036)
    gr = []
    for k in range(-5, 8):
        for s in (-1, 1):
            gr.append(gi(riga([(x - .5 + .16 * k - s * .3, .0), (x - .5 + .16 * k + s * .3 + .3, .9)], .010)))
    for j, a in enumerate(gr):
        ritaglia([a], largo_(co, -.040), pittura("marrone", 0, lucido=.2), zc + .0003 * j / 10, .002, 0)
    pannello(rett(.920, .120, .04), metallo("acciaio", .2, .1, .1), .160, .030, x=x, y=.140, smusso=.030)
    for k in range(5):
        pannello(poligono(16, .024), metallo("oro", .1, .1, .1), .014, .188, x=x - .340 + .170 * k, y=.140, smusso=.006)
    occhi(x, -.060, .140, .056, z, (0, 0))
    ba = pittura("panna", 0, lucido=.6)
    for k, (u, v, q) in enumerate(((-.300, -.260, .130), (.300, -.260, .130), (-.220, -.440, .150), (.220, -.440, .150), (0, -.480, .170), (-.100, -.640, .130), (.110, -.640, .130), (0, -.780, .090))):
        pannello(poligono(32, q), ba, .120, .040 + .002 * k, x=x + u, y=v, smusso=.046)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.230), (.120, -.200), (.260, -.260), (.320, -.180), (.300, -.320), (.140, -.340), (0, -.290)])]), pittura("ocra", 0, lucido=.5), .030, .176 + (.002 if s > 0 else 0), smusso=.013)
    targa(.660, -.060, 1.50, .880, "bordeaux", "rosa", (("Teutonico", BERK, .110, 1.26, .260, "crema"), ("granite · gelati", BERK, -.230, 1.10, .135, "rosa")))


@insegna("copertino_origamo")
def f():
    """Pizzeria: l'origami fatto con la pizza: la gru di pasta, pomodoro e origano."""
    strada((3.2, 1.75))
    x = -.760
    po = granuloso((.80, .22, .10), (.70, .15, .06), 14, .003, .5)
    pa = granuloso((.90, .70, .40), (.78, .54, .26), 10, .004, .8)
    for p, m, z, d in (
        ([(-.060, -.100), (-.700, .480), (-.520, -.160)], pa, .020, .030),
        ([(-.060, -.100), (.160, .760), (.260, -.060)], pa, .022, .034),
        ([(-.180, -.160), (-.160, .700), (.160, -.080)], po, .040, .034),
        ([(-.620, -.160), (.300, -.060), (-.100, -.480)], po, .060, .040),
        ([(-.100, -.480), (.300, -.060), (.160, -.400)], pa, .062, .032),
        ([(.160, -.160), (.300, -.060), (.580, .440), (.520, .460)], po, .050, .036),
        ([(.520, .460), (.580, .440), (.760, .280), (.600, .340)], pa, .056, .030)):
        pannello(gi([(x + u, v) for u, v in p]), m, d, z, smusso=.010)
    for u, v, zz in ((-.120, .340, .0735), (-.080, .100, .0735), (-.300, -.200, .0995), (-.080, -.280, .0995), (.060, -.120, .0995)):
        pannello(ovale(.050, .036, 20), pittura("crema", 0, lucido=.6), .008, zz, x=x + u, y=v, smusso=.003)
    r = random.Random(3)
    for u, v, zz in ((-.100, .480, .0735), (-.040, .220, .0735), (-.440, -.170, .0995), (-.200, -.330, .0995), (-.160, -.140, .0995), (.160, -.090, .0995)):
        sagomato([spostata(ovale(.022, .010, 10), x + u, v, r.uniform(0, 180))], .004, pittura("bosco", 0), zz, .001)
    targa(.740, -.070, 1.32, .840, "petrolio", "crema", (("Origamo", JOSEFINO, .110, 1.12, .240, "crema"), ("pizze · calzoni", JOSEFINO, -.220, 1.02, .135, "giallo")))


costruisci_tutte()
