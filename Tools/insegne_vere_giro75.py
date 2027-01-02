"""Le insegne di Cutrofiano rifatte, seconda parte (settantacinquesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


def cerchio(r, n=40):
    return poligono(n, r)


def verso_su(a):
    """La sagoma girata dalla parte giusta."""
    return a if area(a) > 0 else a[::-1]


@insegna("cutrofiano_putea_salenta")
def f():
    """Trattoria: la libretta della putea, nera coi bordi rossi, dove si segnava. Si paga a fine mese, forse."""
    strada((3.2, 1.5))
    sagomato([rett(2.76, 1.30, .05)], .070, liscio(col("carminio"), .5, .3, .05), .010, .010, .070, -.020)
    for k in range(5):
        sagomato([rett(2.72, 1.262, .04)], .004, liscio(col("panna" if k % 2 else "sabbia"), .7, .1, .04), .078 + .0045 * k, .001, .070 - .004 * k, -.018 + .003 * k)
    z = pannello(rett(2.78, 1.30, .07), liscio((.050, .050, .055), .45, .4, .06), .020, .104, x=.010, y=.010, smusso=.006)
    sagomato([rett(.300, 1.30, .05)], .006, stoffa("carminio", .08, .05), z - .002, .002, -1.230, .010)
    zt = pannello(scavata(2.10, .780, .10), liscio(col("crema"), .5, .3, .05), .004, z, x=.220, y=.060, smusso=.001)
    q = spostata(scavata(2.10, .780, .10), .220, .060)
    sagomato([largo_(q, -.030), largo_(q, -.046)[::-1]], .0008, pittura("carminio", .03), zt, .0002)
    piatta("Putea Salenta", LOBSTER, .220, .150, zt, 1.76, .290, pittura("notte", .03))
    piatta("cucina salentina", JOSEFINO, .220, -.160, zt, 1.24, .135, pittura("carminio", .03), peso=700)
    tubo([(-1.10, -.52, .140), (-.60, -.60, .140), (.10, -.46, .140), (.50, -.52, .140)], .009, corda_((.86, .80, .66)))
    tubo([(.50, -.520, .150), (1.22, -.440, .150)], .028, liscio(col("verde"), .25, .6, .04), morbido=False)
    tubo([(1.22, -.440, .150), (1.285, -.433, .150)], .020, vero("oak_veneer_01", .3, luce=1.3), morbido=False)


@insegna("cutrofiano_creisi")
def f():
    """Bar: la cannuccia matta, quella coi giri. Il succo arriva, ma ci pensa su."""
    strada((3.2, 1.6))
    ve = liscio((.95, .62, .25), .05, .9, 0)
    a = verso_su([(-1.42, .26), (-.74, .26), (-.84, -.72), (-1.32, -.72)])
    sagomato([a], .100, liscio((.82, .90, .92), .04, 1., 0), .012, .030)
    sagomato([verso_su([(-1.37, .08), (-.79, .08), (-.87, -.66), (-1.29, -.66)])], .006, ve, .111, .002)
    for x, y, g in ((-1.20, -.02, 14), (-.98, -.08, -20)):
        sagomato([rett(.160, .150, .03)], .020, liscio((.92, .97, .99), .03, 1., 0), .116, .010, x, y, g)
    p = [(-1.00, -.50), (-1.04, .10), (-1.02, .44)]
    c = [(-.66, .44, .20), (-.06, .46, .18), (.56, .44, .20), (1.10, .46, .18)]
    for cx, cy, q in c:
        for k in range(13):
            t = math.radians(200 + 30 * k)
            p.append((cx + q * math.cos(t) + .016 * k, cy + q * math.sin(t)))
    p += [(1.42, .42), (1.43, .18)]
    ca = liscio(col("fucsia"), .12, .9, .02)
    tubo([(x, y, .130 - .0004 * k + .030 * math.sin(k * .9)) for k, (x, y) in enumerate(p)], .026, ca)
    scritta("Creisi", BANGERS, .320, -.170, .012, 1.70, .440, liscio(col("petrolio"), .25, .6, .05), d=.040, smusso=.006)
    sul_muro("colazioni · aperitivi", JOSEFINO, .340, -.600, 1.80, .160, pittura("bordeaux", .05), peso=700)


@insegna("cutrofiano_centro_estetico_profumeria_n")
def f():
    """Profumeria: la nuova era, trovata nella vecchia: la lastra di pietra con l'ammonite."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", 1.1, forza=.5, luce=1.5)
    z = pannello(verso_su(rotta(2.90, 1.46, .030, .09, 7)), pi, .070, .010, smusso=.016)
    sc = granuloso((.46, .31, .19), (.30, .18, .10), 14, .010, .5)
    cx, cy = -.930, .060
    B = .150
    R_ = lambda u: .430 * math.exp(-B * u)
    for k in range(64):
        u = .30 * k
        q = R_(u)
        x, y = cx + q * math.cos(u - .6), cy + q * math.sin(u - .6)
        w = q * .31
        sagomato([ovale(w * 1.15, max(.008, w * .55), 18)], max(.010, w * .9), sc, z - .002 + .0002 * k, min(.03, w * .4), x, y, math.degrees(u - .6))
    piatta("Nuova Era", CINZEL, .420, .300, z, 1.60, .270, pittura("bordeaux", .05), peso=900)
    piatta("centro estetico", CINZEL, .420, .020, z, 1.44, .155, pittura("notte", .05), peso=800)
    piatta("profumeria", CINZEL, .420, -.190, z, 1.10, .155, pittura("notte", .05), peso=800)
    piatta("cosmesi · profumi", JOSEFINO, .100, -.520, z, 1.60, .140, pittura("bosco", .05), peso=700)


@insegna("cutrofiano_rossini")
def f():
    """Caseificio: la parrucca del maestro, tutta di mozzarelline. Il fiocco dietro è obbligatorio."""
    strada((3.2, 1.6))
    la = liscio(tinta("#fbf6e6"), .16, .8, .01)
    def boccia(x, y, q, z=.012):
        tornito([(0, 0), (q * .82, .0), (q, q * .30), (q * .86, q * .62), (q * .48, q * .84), (0, q * .90)], la, x, y, z, "Z", 30)
    for k in range(13):
        t = math.pi * k / 12
        boccia(.96 * math.cos(t), .10 + .44 * math.sin(t), .165, .012 + .004 * (k % 2))
    for k in range(9):
        t = math.pi * k / 8
        boccia(.62 * math.cos(t), .12 + .22 * math.sin(t), .160, .060 + .004 * (k % 2))
    for s in (-1, 1):
        for j in range(4):
            for i in range(2):
                boccia(s * (1.00 + .270 * i), .06 - .190 * j, .140, .030 + .004 * ((i + j) % 2))
    z = pannello(nastro(2.10, .440, .0, .0), stoffa("notte", .08, .03), .040, .180, y=-.130, smusso=.008)
    piatta("Rossini", PLAYBALL, 0, -.120, z, 1.44, .340, pittura("crema", .03), grasso=.010)
    fi = stoffa("notte", .08, .03)
    for s in (-1, 1):
        sagomato([verso_su([(s * .03, -.440), (s * .30, -.33), (s * .30, -.56)])], .040, fi, .040, .012)
    borchia(0, -.440, .060, .055, fi)
    sul_muro("ricotta · mozzarelle · giuncata", JOSEFINO, 0, -.665, 1.56, .115, pittura("bordeaux", .05), peso=700)


@insegna("cutrofiano_milo")
def f():
    """Caffè: il cornetto di Milo, marmo greco, secondo secolo. La punta l'ha persa a colazione."""
    strada((3.2, 1.6))
    ma = vero("plastered_wall", 1.4, tinge=(.92, .91, .87), forza=.35, luce=1.5)
    n = 13
    for k in range(n - 1):
        t = math.radians(172 - 160 * k / (n - 1))
        cx, cy = .92 * math.cos(t), .02 + .46 * math.sin(t)
        w = .115 + .150 * math.sin(math.pi * k / (n - 1))
        sagomato([ovale(.200, w * 1.06, 40)], .070 + .24 * w, ma, .012 + .010 * (5 - abs(k - 6)), .050, cx, cy, math.degrees(math.atan2(-.46 * math.cos(t), .92 * math.sin(t))))
    for w, h, y, d in ((2.50, .090, .030, .150), (2.34, .060, -.045, .130), (2.60, .100, -.690, .150)):
        sagomato([rett(w, h, .012)], d, ma, .012, .012, 0, y)
    z = pannello(rett(2.24, .600, .01), ma, .110, .012, y=-.360, smusso=.008)
    piatta("MILO", CINZEL, 0, -.290, z, 1.20, .300, pittura("bordeaux", .05), peso=900)
    piatta("caffè · cornetti · pasticciotti", CINZEL, 0, -.555, z, 2.00, .105, pittura("bordeaux", .05), peso=800)
    r = random.Random(4)
    for k in range(7):
        sagomato([poligono(5, r.uniform(.034, .050), r.uniform(0, 70))], .050 + .004 * k, ma, .100, .004, .98 + r.uniform(-.14, .22), .105 + .004 * k)


@insegna("cutrofiano_tarantolini")
def f():
    """Macelleria: la soppressata legata dalla tarantola: lo spago è una ragnatela, e tiene benissimo."""
    strada((3.2, 1.2))
    sa = granuloso((.50, .12, .08), (.36, .07, .05), 12, .010, .45)
    a = verso_su(coricato([(-1.28, .10), (-1.20, .34), (-.90, .46), (0, .49), (.90, .46), (1.20, .34), (1.28, .10)]))
    z = pannello(a, sa, .130, .012, smusso=.050)
    sp = corda_((.93, .89, .78))
    for k in range(12):
        t = 2 * math.pi * k / 12 + .13
        x, y = 1.20 * math.cos(t), .455 * math.sin(t)
        tubo([(.30 * math.cos(t), .12 * math.sin(t), z + .004), (x * .90, y * .90, z + .004), (x, y, z - .030)], .009, sp, morbido=False)
    for q in (.66, .80, .93):
        p = []
        for k in range(13):
            t = 2 * math.pi * k / 12 + .13
            p.append((1.20 * q * math.cos(t), .455 * q * math.sin(t), z + .006 - (.008 if q > .9 else 0)))
            if k < 12:
                u = t + math.pi / 12
                p.append((1.20 * q * .93 * math.cos(u), .455 * q * .90 * math.sin(u), z + .006 - (.008 if q > .9 else 0)))
        tubo(p, .008, sp)
    for s in (-1, 1):
        sagomato([verso_su([(s * 1.25, .06), (s * 1.46, .15), (s * 1.46, -.15), (s * 1.25, -.06)])], .050, sa, .040, .020)
        sagomato([rett(.050, .170, .02)], .100, sp, .030, .020, s * 1.270, 0)
    zt = pannello(ovale(.760, .235, 80, .7), liscio(col("crema"), .25, .6, .04), .014, z + .012, smusso=.004)
    piatta("Tarantolini", LECKERLI, 0, .040, zt, 1.24, .230, pittura("bordeaux", .03))
    piatta("carni fresche", JOSEFINO, 0, -.140, zt, .78, .095, pittura("bosco", .03), peso=700)


@insegna("cutrofiano_all_amicone")
def f():
    """Bar: il biliardino, due contro due. Chi perde paga il caffè, chi fa rullare pure."""
    strada((3.2, 1.6))
    le = vero("lacquered_cherry_wood", .9, forza=.5, luce=1.2)
    sagomato([rett(2.94, .880, .03)], .090, le, .012, .016, 0, .300)
    zc = pannello(rett(2.66, .640, .02), liscio(col("bosco"), .4, .4, .04), .002, .1022, y=.330, smusso=.0005)
    bi = pittura("bianco", .05)
    sagomato([rett(.014, .640, .001)], .0008, bi, zc, .0001, 0, .330)
    al_ = metallo("alluminio", .12, .1, .15)
    for k, n in enumerate((1, 2, 3, 3, 2, 1)):
        x = -1.10 + .44 * k
        tubo([(x, -.10, .170), (x, .72, .170)], .014, al_, morbido=False)
        tubo([(x, -.14, .170), (x, -.02, .170)], .030, liscio((.04, .04, .045), .4, .5, .03), morbido=False)
        c = liscio(col("carminio" if k % 2 == 0 else "blu"), .15, .8, .03)
        for j in range(n):
            y = .330 + (j - (n - 1) / 2) * .215
            sagomato([rett(.100, .120, .03)], .050, c, .150, .016, x, y)
            borchia(x, y + .078, .165, .038, liscio((.80, .55, .38), .3, .6, .02))
            sagomato([rett(.120, .050, .012)], .040, c, .150, .010, x + (.02 if k % 2 == 0 else -.02), y - .080)
    borchia(.14, .40, zc, .036, liscio(col("bianco"), .2, .8, .02))
    z = pannello(rett(2.94, .500, .03), le, .190, .012, y=-.400, smusso=.016)
    piatta("All'Amicone", ALFA, 0, -.330, z, 2.20, .250, pittura("crema", .03))
    piatta("caffè leccese · rustici", JOSEFINO, 0, -.560, z, 1.70, .115, pittura("giallo", .03), peso=700)
    for s in (-1, 1):
        sagomato([rett(.160, .110, .01)], .120, le, .012, .012, s * 1.300, -.695)


@insegna("cutrofiano_lirabar")
def f():
    """Bar: la gettoniera del distributore: inserire lire cento, aspettare, dare un colpetto di lato."""
    strada((3.2, 1.5))
    ac = metallo("alluminio", .16, .3, .35)
    z = pannello(rett(2.94, 1.38, .08), ac, .050, .012, smusso=.016)
    for x in (-1.37, 1.37):
        for y in (-.59, .59):
            bullone(x, y, z, .040, metallo("alluminio", .3))
    zt = pannello(rett(1.84, .880, .06), liscio(col("carminio"), .15, .8, .04), .012, z, x=-.420, y=.120, smusso=.004)
    piatta("Lirabar", LOBSTER, -.420, .210, zt, 1.56, .430, pittura("crema", .03))
    piatta("colazioni · aperitivi", JOSEFINO, -.420, -.140, zt, 1.50, .130, pittura("giallo", .03), peso=700)
    sagomato([cerchio(.260, 50)], .030, metallo("ottone", .18, .1, .2), z, .012, .990, .330)
    sagomato([rett(.050, .300, .024)], .003, liscio((.01, .01, .01), .9, 0, 0), z + .030, .001, .990, .330)
    sagomato([spostata(cerchio(.110, 40), 1.060, .330)], .016, metallo("alluminio", .1), z + .034, .005)
    piatta("100", OVERPASS, 1.072, .330, z + .0502, .14, .075, pittura("nero", 0), peso=900)
    piatta("LIRE", OVERPASS, .990, -.030, z, .32, .110, pittura("bordeaux", .03), peso=900)
    zz = pannello(rett(.560, .260, .05), liscio((.03, .03, .035), .6, .2, .03), .004, z, x=.990, y=-.370, orlo=metallo("alluminio", .1), largo=.030, smusso=.001)
    sagomato([cerchio(.085, 30)], .020, metallo("ottone", .2), zz, .006, .900, -.420)
    for k, c in enumerate(("giallo", "verde", "blu", "arancio")):
        sagomato([rett(.360, .150, .03)], .030, liscio(col(c), .1, .9, .03), z, .012, -1.120 + .440 * k, -.500)
        piatta(("lungo", "corto", "ghiaccio", "resto")[k], OVERPASS, -1.120 + .440 * k, -.500, z + .030, .26, .060, pittura("notte" if c in ("giallo", "arancio") else "crema", 0), peso=900)


@insegna("cutrofiano_eulo_bar")
def f():
    """Bar: il rotolo di monete della banca, incartato. Ne è scappata qualcuna, e si sa dove è andata."""
    strada((3.2, 1.3))
    ca = liscio(tinta("#d9c49a"), .6, .2, .05)
    z = pannello(rett(2.20, .760, .05), ca, .150, .012, x=-.340, y=.100, smusso=.040)
    for x in (-1.40, .720):
        sagomato([rett(.060, .700, .02)], .120, liscio(tinta("#c4ad80"), .6, .2, .05), .020, .030, x, .100)
    or_, ar = metallo("ottone", .15, .15, .25), metallo("alluminio", .13, .15, .25)
    def moneta(x, y, zz, t, q=.250):
        sagomato([cerchio(q, 60)], .030, or_, zz, .010, x, y)
        sagomato([cerchio(q * .72, 50)], .006, ar, zz + .029, .002, x, y)
        piatta(t, ARCHIVO, x, y, zz + .0352, q * .70, q * .86, pittura("ardesia", .05))
    for k in range(4):
        sagomato([rett(.050, .660, .02)], .110, or_ if k % 2 else ar, .024, .014, .780 + .052 * k, .100)
    moneta(1.160, .280, .070, "€")
    moneta(1.210, -.290, .012, "1")
    moneta(.700, -.440, .100, "2", .170)
    zt = pannello(rett(1.86, .560, .03), liscio(col("blu"), .3, .5, .05), .006, z, x=-.340, y=.100, smusso=.002)
    piatta("EURO BAR", ARCHIVO, -.340, .175, zt, 1.60, .260, pittura("giallo", .03))
    piatta("caffè · aperitivi", JOSEFINO, -.340, -.070, zt, 1.16, .120, pittura("crema", .03), peso=700)


@insegna("cutrofiano_fascion_3_0")
def f():
    """Abbigliamento: la cartuccia del videogioco. Se la moda non parte, si soffia nei contatti."""
    strada((3.2, 1.6))
    gr = plastica("grigio", .35, .4, .05)
    a = verso_su(raccorda([(-1.44, -.40), (-1.44, .72), (1.44, .72), (1.44, -.40), (1.18, -.40), (1.18, -.58), (-1.18, -.58), (-1.18, -.40), (-1.44, -.40)], .05)[:-1])
    sagomato([rett(2.16, .190, .01)], .040, liscio(col("bosco"), .3, .6, .04), .016, .004, 0, -.630)
    for k in range(20):
        sagomato([rett(.060, .120, .004)], .004, metallo("oro", .15, .1, .1), .055, .001, -.98 + .1032 * k, -.650)
    z = pannello(a, gr, .100, .012, smusso=.024)
    for k in range(6):
        for s in (-1, 1):
            sagomato([rett(.160, .030, .010)], .008, liscio((.16, .16, .17), .5, .3, .03), z - .004, .002, s * 1.290, .56 - .070 * k)
    zt = pannello(rett(2.20, .940, .05), liscio(col("viola"), .15, .8, .04), .008, z, y=.150, smusso=.003)
    q = spostata(rett(2.20, .940, .05), 0, .150)
    for k, c in enumerate(("fucsia", "arancio", "giallo")):
        ritaglia([[(-2, -.30 + .055 * k), (2, -.30 + .055 * k), (2, -.245 + .055 * k), (-2, -.245 + .055 * k)]], q, pittura(c, .03), zt, d=.0008, bordo=-.004)
    piatta("FASCION", PIXEL, 0, .400, zt, 1.90, .240, pittura("crema", .03))
    piatta("3.0", PIXEL, -.560, .080, zt, .76, .230, pittura("giallo", .03))
    piatta("moda · accessori", JOSEFINO, .440, .070, zt, 1.00, .140, pittura("crema", .03), peso=700)


@insegna("cutrofiano_lia_bella")
def f():
    """Intimo: la pila del corredo, stirata, piegata e legata col nastro di raso."""
    strada((3.2, 1.2))
    st = [("bianco", 2.50), ("cipria", 2.62), ("lilla", 2.46), ("menta", 2.58)]
    for k, (c, w) in enumerate(st):
        y = -.400 + .225 * k
        m = stoffa(c, .07, .02)
        sagomato([rett(w, .215, .105)], .120, m, .012 + .002 * k, .070, .02 * (-1) ** k, y)
        for d in (-.030, .035):
            sagomato([rett(w - .16, .008, .002)], .003, stoffa("tortora", .07, .02), .126, .0008, .02 * (-1) ** k + .04, y + d)
    ra = liscio(col("fucsia"), .15, .8, .02)
    for x in (-1.060, 1.060):
        sagomato([rett(.110, .950, .01)], .012, ra, .1335, .004, x, -.060)
    zt = pannello(rett(1.90, .560, .05), liscio(col("crema"), .3, .5, .03), .010, .1335, y=-.070, orlo=ra, largo=.014, smusso=.003)
    piatta("Lia Bella", LECKERLI, 0, .015, zt, 1.34, .310, pittura("fucsia", .03))
    piatta("intimo · pigiami · casa", JOSEFINO, 0, -.235, zt, 1.50, .115, pittura("notte", .03), peso=700)
    for s in (-1, 1):
        for g, l in ((28, .300), (-24, .240)):
            sagomato([goccia(1.060, .400, l, .140, g if s > 0 else 180 - g)], .024, ra, .140 + .005 * (g > 0) + .002 * (s > 0), .010)
    borchia(1.060, .400, .150, .044, ra)


@insegna("cutrofiano_il_miraggio")
def f():
    """Animali: la scritta nel deserto che si specchia in un'acqua che non c'è."""
    strada((3.2, 1.6))
    sagomato([cerchio(.330, 60)], .020, liscio(col("arancio"), .2, .7, .03), .010, .008, .860, .340)
    figura_("palm-tree", -1.060, .300, .012, .640, liscio(col("bosco"), .3, .5, .05), d=.030)
    sa = [granuloso(c, tuple(v * .84 for v in c), 30, .005, .9) for c in ((.86, .62, .30), (.92, .72, .42))]
    sagomato([verso_su([(-1.46, .02), (-1.20, .08), (-.70, .02), (.0, .05), (.60, .0), (1.10, .07), (1.46, .02), (1.46, -.14), (-1.46, -.14)])], .060, sa[0], .012, .012)
    ac = verso_su(curva([(-1.40, -.10), (0, -.08), (1.40, -.10), (1.46, -.26), (1.24, -.46), (.60, -.56), (-.50, -.57), (-1.24, -.46), (-1.46, -.26)], True, 8))
    z = pannello(ac, liscio((.34, .66, .74), .05, 1., 0), .040, .012, smusso=.008)
    scritta("Il Miraggio", OLEO, .180, .160, .062, 1.90, .340, liscio(col("bordeaux"), .25, .6, .04), d=.040, smusso=.006)
    b = lettere(testo="Il Miraggio", font=OLEO, larg=1.84)
    b = [[(x + .180 + .016 * math.sin(38 * y), -y * .60 - .270) for x, y in q][::-1] for q in b]
    sagomato(b, .0008, pittura((.60, .20, .24), .0), z, .0001)
    for x, y, w in ((-.9, -.500, .30), (.2, -.530, .40), (1.0, -.440, .26), (-1.2, -.160, .22)):
        sagomato([rett(w, .012, .005)], .0010, pittura("bianco", 0), z + .001, .0001, x, y)
    sul_muro("crocchette · toelettatura", JOSEFINO, 0, -.690, 2.20, .140, pittura("bosco", .05), peso=700)


@insegna("cutrofiano_arnords")
def f():
    """Bar: il tubo d'acciaio annodato a mani nude, mentre aspettava il caffè."""
    strada((3.2, 1.3))
    ac = metallo("alluminio", .08, .1, .15)
    p = [(-1.44, .30, .070), (-.80, .30, .070), (-.36, .28, .070), (.02, .10, .070), (.24, .16, .080), (.28, .40, .150), (.06, .54, .190), (-.20, .46, .180), (-.24, .24, .150), (-.04, .08, .150), (.22, .18, .190), (.40, .30, .120), (.80, .30, .070), (1.44, .30, .070)]
    tubo(p, .068, ac)
    for s in (-1, 1):
        sagomato([rett(.060, .200, .03)], .140, liscio(col("carminio"), .2, .7, .03), .002, .030, s * 1.440, .300)
    scritta("Arnords", ALFA, 0, -.170, .012, 2.30, .370, liscio(col("carminio"), .2, .7, .05), d=.060, smusso=.010)
    sul_muro("caffè · aperitivi", OSWALD, 0, -.520, 1.60, .150, pittura("notte", .05), peso=700)


@insegna("cutrofiano_da_giusina")
def f():
    """Parrucchiere: le mèche in posa, ogni ciocca nella sua stagnola, una lettera per cartina."""
    strada((3.2, 1.2))
    ca = ("#3a2014", "#c98a3c", "#e8c05a", "#8a4a22")
    r = random.Random(6)
    sagomato([rett(2.92, .070, .03)], .060, vero("dark_wood", .6, forza=.4, luce=1.6), .010, .016, 0, .530)
    st = metallo("alluminio", .22, .1, .6)
    for k, t in enumerate("GIUSINA"):
        x = -1.230 + .410 * k
        g = (-3, 2, -1, 3, -2, 1, -3)[k]
        m = [liscio(tinta(ca[(k + j) % 4]), .3, .7, .02) for j in range(2)]
        for j in range(12):
            u = -.110 + .220 * j / 11
            tubo([(x + u, .520, .040), (x + u * 1.02, .0, .034), (x + u * 1.1 + r.uniform(-.02, .02), -.37 + r.uniform(-.03, .03), .030)], .012, m[j % 2])
        z = pannello(spostata(rett(.360, .600, .008), x, .110, g), st, .016, .056, smusso=.004)
        sagomato([spostata(rett(.360, .070, .006), x, .110 - .262, g)], .010, st, z, .004)
        piatta(t, LILITA, x, .130, z, .26, .330, pittura("bordeaux", .02), gradi=g)
    sul_muro("da", LILITA, -1.240, -.490, .30, .150, pittura("bordeaux", .05))
    sul_muro("taglio · piega", JOSEFINO, .160, -.505, 1.60, .150, pittura("petrolio", .05), peso=700)


@insegna("cutrofiano_snooby")
def f():
    """Bar: i paletti d'ottone col cordone di velluto. Il caffè lo fanno a tutti, ma prima fanno la faccia."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .12, .1, .2)
    for s in (-1, 1):
        x = s * 1.260
        tubo([(x, -.62, .070), (x, .50, .070)], .050, ot, morbido=False)
        sagomato([ovale(.210, .060, 40)], .130, ot, .010, .030, x, -.655)
        tornito([(0, 0), (.07, .0), (.105, .05), (.09, .11), (.04, .15), (0, .16)], ot, x, .610, .010, "Z", 40)
        sagomato([rett(.190, .070, .02)], .130, ot, .010, .020, x, .420)
    ve = stoffa("carminio", .05, .03)
    tubo([(-1.20, .400, .110), (-.80, .22, .120), (0, .10, .120), (.80, .22, .120), (1.20, .400, .110)], .056, ve)
    for s in (-1, 1):
        sagomato([rett(.110, .130, .03)], .140, ot, .040, .024, s * 1.110, .360, s * 24)
    scritta("Snooby", PLAYBALL, 0, .470, .012, 1.50, .440, liscio(col("notte"), .2, .7, .04), d=.034, grasso=.012, smusso=.005)
    z = pannello(rett(1.60, .360, .05), liscio(col("crema"), .2, .7, .03), .024, .080, y=-.290, orlo=ot, largo=.020, smusso=.005)
    for s in (-1, 1):
        catena((s * .640, -.110, .100), (s * .640, .120, .110), ot, .050, .009)
    piatta("caffè · aperitivi", JOSEFINO, 0, -.240, z, 1.26, .140, pittura("bordeaux", .03), peso=700)
    piatta("su presentazione", PLAYBALL, 0, -.390, z, .84, .100, pittura("notte", .03))


@insegna("cutrofiano_la_pipa")
def f():
    """Tabacchi: la borsa del tabacco, di cuoio, srotolata: dentro c'è il trinciato, e qualche filo in giro."""
    strada((3.2, 1.45))
    cu, cs = vero("brown_leather", .9, forza=.5, luce=1.5), vero("brown_leather", .9, forza=.5, luce=.9)
    a = verso_su(raccorda([(-1.44, -.62), (.72, -.62), (.72, .62), (-1.44, .62), (-1.44, -.62)], .12)[:-1])
    b = verso_su(curva([(.56, .60), (1.10, .56), (1.40, .30), (1.47, 0), (1.40, -.30), (1.10, -.56), (.56, -.60)], False, 8))
    sagomato([b], .030, cs, .012, .010)
    r = random.Random(8)
    tb = [liscio(tinta(c), .7, .2, .03) for c in ("#8a4e1e", "#b06a2a", "#6a3814", "#c98838")]
    for k in range(190):
        x, y = .84 + r.uniform(-.14, .22), r.uniform(-.42, .42)
        if k % 9 == 0:
            x += .25
        g = r.uniform(0, 6.28)
        l = r.uniform(.06, .13)
        tubo([(x - l * math.cos(g), y - l * math.sin(g), .050 + .0003 * k), (x + .02, y + .02, .066 + .0003 * k), (min(1.45, x + l * math.cos(g)), y + l * math.sin(g), .050 + .0003 * k)], .007, tb[k % 4])
    z = pannello(a, cu, .070, .012, smusso=.028)
    cuciti(largo_(a, -.050), liscio(col("crema"), .6, .2, .02), z, .060, .006)
    sagomato([rett(.050, 1.10, .02)], .012, metallo("ottone", .2), z, .004, .640, 0)
    piatta("La Pipa", OLEO, -.420, .130, z, 1.60, .420, pittura("crema", .03))
    piatta("tabacchi · giochi · ricariche", JOSEFINO, -.420, -.270, z, 1.74, .125, pittura("giallo", .03), peso=700)
    borchia(1.300, 0, .042, .050, metallo("ottone", .2))


@insegna("cutrofiano_tark_line")
def f():
    """Telefonia: il walkie-talkie. Passo. Campo ce n'è sempre, passo. A chi chiami, non so, passo e chiudo."""
    strada((3.2, 1.2))
    vr = plastica("oliva", .35, .4, .06)
    ne = liscio((.035, .035, .04), .5, .3, .04)
    tubo([(-1.10, .300, .080), (-1.44, .300, .080)], .044, ne, morbido=False)
    sagomato([rett(.170, .190, .04)], .110, ne, .012, .030, -1.190, -.220)
    z = pannello(verso_su(raccorda([(-1.12, .48), (1.34, .48), (1.45, .36), (1.45, -.36), (1.34, -.48), (-1.12, -.48), (-1.12, .48)], .08)[:-1]), vr, .130, .012, smusso=.040)
    sagomato([rett(.620, .100, .03)], .120, liscio(col("arancio"), .3, .6, .04), .014, .030, -.420, .500)
    zt = pannello(rett(1.50, .640, .05), liscio(col("crema"), .3, .5, .04), .010, z, x=-.300, smusso=.003)
    piatta("Talk Line", BOWLBY, -.300, .100, zt, 1.34, .270, pittura("bosco", .03))
    piatta("smartphone · ricariche", JOSEFINO, -.300, -.170, zt, 1.34, .110, pittura("carminio", .03), peso=700)
    sagomato([cerchio(.360, 60)], .010, ne, z - .002, .004, .960, 0)
    for j in range(-4, 5):
        for i in range(-4, 5):
            x, y = .075 * i, .075 * j
            if x * x + y * y < .31 ** 2:
                sagomato([cerchio(.022, 12)], .004, metallo("alluminio", .2), z + .008, .001, .960 + x, y)


@insegna("cutrofiano_l_ortolano_furbo")
def f():
    """Fruttivendolo: lo zucchino in incognito, con gli occhiali e i baffi finti. Al chilo costa come due."""
    strada((3.2, 1.3))
    ve = granuloso((.13, .36, .10), (.09, .26, .07), 16, .006, .35)
    a = verso_su(curva([(-1.24, .0), (-1.20, .26), (-.90, .42), (-.2, .40), (.5, .44), (1.10, .48), (1.40, .32), (1.46, .0), (1.40, -.32), (1.10, -.48), (.5, -.46), (-.2, -.42), (-.90, -.40), (-1.20, -.24)], True, 8))
    z = pannello(a, ve, .150, .012, smusso=.110)
    for y0 in (.30, -.30):
        sagomato([riga([(-.10, y0), (.60, y0 * 1.10), (1.20, y0 * 1.04)], .030)], .002, liscio((.34, .56, .18), .3, .5, .03), z - .003, .0006)
    sagomato([verso_su([(-1.20, .15), (-1.40, .20), (-1.47, .12), (-1.47, -.10), (-1.38, -.17), (-1.20, -.13)])], .090, liscio((.44, .52, .22), .6, .2, .05), .030, .024)
    ne = liscio((.03, .03, .035), .15, .9, .02)
    for x in (-.990, -.610):
        sagomato([spostata(ovale(.165, .145, 50), x, .130), spostata(ovale(.118, .100, 50), x, .130)[::-1]], .034, ne, z, .010)
        sagomato([spostata(ovale(.120, .102, 50), x, .130)], .004, liscio((.72, .86, .92), .04, 1., 0), z, .001)
    sagomato([rett(.070, .036, .01)], .030, ne, z + .002, .008, -.800, .160)
    sagomato([verso_su(curva([(-.84, .10), (-.90, -.08), (-.80, -.14), (-.70, -.08), (-.76, .10)], True, 6))], .070, liscio((.86, .56, .42), .3, .6, .02), z + .004, .030)
    for s in (-1, 1):
        sagomato([verso_su(curva([(-.80, -.13), (-.80 + s * .14, -.11), (-.80 + s * .30, -.20), (-.80 + s * .18, -.24), (-.80, -.20)], True, 6))], .030, ne, z + .003 + .001 * s, .010)
    piatta("L'Ortolano", LILITA, .480, .150, z, 1.50, .250, pittura("crema", .03))
    piatta("Furbo", LILITA, .480, -.130, z, .96, .250, pittura("giallo", .03))
    sul_muro("verdure di stagione", JOSEFINO, .100, -.575, 1.80, .130, pittura("bordeaux", .05), peso=700)


@insegna("cutrofiano_filo_di_cuore")
def f():
    """Trattoria: il cuore di filo teso fra i chiodini, sulla tavola. Un filo solo, dall'inizio alla fine."""
    strada((3.2, 1.55))
    z = pannello(rett(2.94, 1.44, .03), vero("brown_planks_03", 1.2, forza=.6, luce=1.1), .040, .012, smusso=.010)
    cu = curva([(0, -.60), (-.34, -.28), (-.58, .04), (-.60, .32), (-.42, .50), (-.18, .48), (0, .30), (.18, .48), (.42, .50), (.60, .32), (.58, .04), (.34, -.28)], True, 9)
    cu = [(x - .820, y + .020) for x, y in cu]
    l = [0]
    for p, q in zip(cu, cu[1:] + cu[:1]):
        l.append(l[-1] + math.hypot(p[0] - q[0], p[1] - q[1]))
    N = 46
    P = []
    for k in range(N):
        s = l[-1] * k / N
        i = max(j for j in range(len(l) - 1) if l[j] <= s)
        u = (s - l[i]) / (l[i + 1] - l[i])
        p, q = cu[i], cu[(i + 1) % len(cu)]
        P.append((p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u))
    fi = [liscio(col(c), .4, .5, .02) for c in ("carminio", "fucsia", "arancio")]
    for k in range(N):
        for j, d in enumerate((17, 11, 1)):
            a, b = P[k], P[(k + d) % N]
            tubo([(*a, z + .026 + .004 * j), (*b, z + .026 + .004 * j)], .0055, fi[j], morbido=False)
    for x, y in P:
        tubo([(x, y, z), (x, y, z + .046)], .010, metallo("ottone", .2), morbido=False)
    piatta("Filo", LECKERLI, .620, .360, z, .80, .340, pittura("crema", .03))
    piatta("di Cuore", LECKERLI, .620, .010, z, 1.44, .340, pittura("crema", .03))
    piatta("carne alla brace", JOSEFINO, .620, -.360, z, 1.36, .150, pittura("giallo", .03), peso=700)
    tubo([(*P[0], z + .030), (-.50, -.62, z + .012), (.10, -.52, z + .010), (.60, -.62, z + .010), (1.30, -.54, z + .010)], .007, fi[0])


@insegna("cutrofiano_il_punto_rosa")
def f():
    """Fiori: il ditale della sarta, rosa, che fa da vaso. Punto per punto, è spuntato un giardino."""
    strada((3.2, 1.6))
    ro = liscio(col("rosa"), .12, .8, .03)
    a = verso_su(raccorda([(-1.06, .06), (1.06, .06), (1.30, -.66), (-1.30, -.66), (-1.06, .06)], .04)[:-1])
    r = random.Random(11)
    st = liscio((.10, .34, .08), .4, .4, .04)
    fi = ((-.90, .40, "fucsia"), (-.54, .56, "giallo"), (-.18, .42, "carminio"), (.18, .58, "viola"), (.54, .42, "arancio"), (.90, .52, "fucsia"))
    for k, (x, y, c) in enumerate(fi):
        tubo([(x * .90, .04, .040), (x * .96, .22, .044), (x, y, .050)], .016, st)
        for s in (-1, 1):
            sagomato([goccia(x * .93, .10 + .03 * s, .24, .100, 90 - s * 52)], .012, st, .030 + .004 * k + .002 * (s > 0), .004)
        m = liscio(col(c), .3, .5, .02)
        for g in range(8):
            t = 45 * g + 10 * k
            sagomato([goccia(x, y, .170, .100, t)], .012, m, .060 + .0016 * g, .004)
        borchia(x, y, .074, .046, liscio(col("giallo" if c != "giallo" else "marrone"), .5, .3, .02))
    z = pannello(a, ro, .150, .012, smusso=.040)
    for k in range(18):
        x = -1.02 + .12 * k
        for j in range(2):
            sagomato([cerchio(.028, 16)], .003, liscio(tuple(v * .62 for v in col("rosa")), .4, .4, 0), z - .001, .001, x + .06 * j if x + .06 * j < 1.03 else 1.02, -.020 - .085 * j)
    sagomato([rett(2.74, .110, .05)], .175, ro, .012, .030, 0, -.690)
    piatta("Il Punto Rosa", LOBSTER, 0, -.290, z, 1.90, .290, pittura("bordeaux", .03))
    piatta("fiori · piante", JOSEFINO, 0, -.540, z, 1.10, .125, pittura("bosco", .03), peso=700)


costruisci_tutte()
