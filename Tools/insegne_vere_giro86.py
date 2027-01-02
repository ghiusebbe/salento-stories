"""Le insegne di Nardò, prima parte (ottantaseiesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_sestina")
def f():
    """Gioielleria: il porta-anelli di velluto, con sei anelli in fila. Il settimo l'ha provato una signora, e sta ancora provando."""
    strada((3.2, 1.5))
    ve, oro = stoffa("notte", .05, .02), metallo("oro", .12)
    z = pannello(rett(2.90, 1.40, .07), vero("dark_wood", .8, luce=1.2), .070, .012, smusso=.018)
    for k in range(5):
        sagomato([rett(2.66, .118, .056)], .040, ve, z - .004, .034, 0, .575 - .124 * k)
    G = ("carminio", "verde", "azzurro", "viola", "giallo", "fucsia")
    for k in range(6):
        x = -1.075 + .430 * k
        sagomato([ovale(.130, .140, 50), ovale(.098, .108, 50)[::-1]], .030, oro, z + .034, .010, x, .270)
        sagomato([poligono(8, .088, 22.5)], .050, liscio(col(G[k]), .03, 1., 0), z + .052, .022, x, .430)
        sagomato([poligono(8, .048, 22.5)], .003, liscio(tinta("#ffffff"), .03, 1., 0), z + .101, .001, x, .430)
    zt = pannello(rett(2.66, .600, .03), liscio(col("crema"), .5, .4, .03), .012, z, y=-.330, smusso=.003)
    piatta("SESTINA", CINZEL, 0, -.265, zt + .001, 2.10, .310, pittura("notte", .03), peso=700)
    piatta("oro · argento", JOSEFINO, 0, -.535, zt + .001, 1.20, .125, pittura("carminio", .03), peso=700)


@insegna("nardo_4_scaluni")
def f():
    """Osteria: il cartello dell'attenzione al gradino. I gradini sono quattro, e l'omino li sta facendo tutti insieme."""
    strada((3.2, 1.6))
    gi, ne = liscio(col("giallo"), .3, .6, .05), pittura("nero", .05)
    z = pannello(rett(2.90, 1.50, .12), gi, .030, .016, smusso=.006)
    a = rett(2.90, 1.50, .12)
    sagomato([largo_(a, -.040), largo_(a, -.066)[::-1]], .001, ne, z, .0002)
    p = [(-1.34, .22), (-1.02, .22), (-1.02, -.01), (-.78, -.01), (-.78, -.24), (-.54, -.24), (-.54, -.47), (-.30, -.47), (-.30, -.62), (-1.34, -.62)]
    sagomato([verso_su(p)], .001, ne, z, .0002)
    pz = [spostata(cerchio(.090, 40), -.400, .540)]
    for q, r in (([(-.50, .46), (-.66, .24)], .068), ([(-.52, .44), (-.24, .40), (-.12, .54)], .036), ([(-.54, .42), (-.80, .54)], .036), ([(-.65, .24), (-.40, .10), (-.38, -.10)], .046), ([(-.67, .25), (-.92, .33), (-1.10, .50)], .046)):
        for u, v in zip(q, q[1:]):
            g = math.degrees(math.atan2(v[1] - u[1], v[0] - u[0]))
            pz.append(spostata(rett(math.dist(u, v) + 2 * r, 2 * r, r * .98), (u[0] + v[0]) / 2, (u[1] + v[1]) / 2, g))
    sagomato([fusa(*pz)], .001, ne, z, .0002)
    piatta("4", ALFA, .640, .320, z + .001, None, .540, pittura("carminio", .05))
    piatta("SCALUNI", ANTON, .580, -.170, z + .001, 1.44, .320, ne)
    piatta("cucina di casa", JOSEFINO, .580, -.480, z + .001, 1.40, .170, ne, peso=700)


@insegna("nardo_oristano")
def f():
    """Bar: la stella della Sartiglia, infilzata al volo. Il cavallo l'hanno lasciato fuori, in divieto di sosta."""
    strada((3.2, 1.1))
    ac, oro = metallo("alluminio", .12, .1, .1), metallo("oro", .14)
    sagomato([verso_su([(-1.40, .300), (1.24, .300), (1.46, .350), (1.24, .400), (-1.40, .400)])], .016, ac, .040, .006)
    sagomato([rett(.050, .300, .02)], .040, oro, .030, .014, -1.060, .350)
    sagomato([rett(.300, .060, .02)], .044, liscio(col("carminio"), .5, .4, .03), .026, .016, -1.240, .350)
    borchia(-1.420, .350, .050, .046, oro)
    st = [((.300 if k % 2 == 0 else .160) * math.cos(math.pi / 2 + math.pi * k / 6) + .900, (.300 if k % 2 == 0 else .160) * math.sin(math.pi / 2 + math.pi * k / 6) + .230) for k in range(12)]
    sagomato([verso_su(st), [(x + .900, y + .230) for x, y in cerchio(.070, 40)][::-1]], .030, oro, .064, .008)
    for k, c in enumerate(("carminio", "giallo", "azzurro")):
        tubo([(.90 + .03 * (k - 1), -.06, .060), (.88 + .10 * (k - 1), -.22, .070), (.92 + .13 * (k - 1), -.34, .060), (.88 + .16 * (k - 1), -.48, .060)], .018, stoffa(c, .05, .02))
    scritta("ORISTANO", LILITA, -.300, -.010, .012, 1.76, .290, liscio(col("bosco"), .2, .7, .04), d=.036, smusso=.005)
    sul_muro("cocktail · stuzzichini", JOSEFINO, -.300, -.380, 1.76, .150, pittura("bordeaux", .05), peso=700)


@insegna("nardo_delle_erbacce")
def f():
    """Osteria: la lastra di pietra con le erbacce nelle crepe. Le hanno strappate ieri, sono tornate stamattina: clienti fissi."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", 1.2, luce=1.15)
    P = ([(-1.44, .50), (-.38, .56), (-.20, .10), (-.34, -.20), (-.16, -.66), (-1.42, -.68)], [(-.34, .56), (1.42, .50), (1.45, -.16), (.50, -.10), (-.28, -.22), (-.14, .10)], [(-.24, -.26), (.50, -.14), (1.45, -.20), (1.42, -.68), (-.10, -.67)])
    sagomato([rett(2.88, 1.20, .03)], .020, liscio(tinta("#4b3a25"), .9, 0, .1), .010, .004, 0, -.070)
    for p in P:
        z = pannello(verso_su(raccorda(p + [p[0]], .03)[:-1]), pi, .080, .012, smusso=.014)
    r = random.Random(21)
    ve = [liscio(tinta(c), .5, .4, .02) for c in ("#4f8a34", "#6fa83f", "#3c6e2c")]
    C = [(-.36, .52, 90), (-.24, .22, 60), (-.20, .0, 120), (-.27, -.24, 70), (-.20, -.50, 110), (.20, -.17, 90), (.56, -.12, 80), (1.00, -.15, 100), (1.36, -.18, 80), (-1.20, .52, 95), (.70, .52, 88), (1.18, .50, 80), (-.80, .53, 92)]
    for j, (x, y, g) in enumerate(C):
        su = y > .4
        for k in range(7):
            sagomato([goccia(x + r.uniform(-.03, .03), y, r.uniform(.14, .24) if su else r.uniform(.09, .15), .040, g - 60 + 20 * k + r.uniform(-8, 8))], .008, ve[(j + k) % 3], z + .002 + .004 * k, .003)
        if j % 3 == 0:
            for k in range(8):
                sagomato([goccia(x, y + (.13 if su else .03), .060, .022, 45 * k)], .006, liscio(col("giallo"), .5, .4, 0), z + .034 + .0006 * k, .002)
    piatta("Delle", OLEO, -.860, .130, z + .001, .86, .260, pittura("bordeaux", .08))
    piatta("ERBACCE", CHANGO, .600, .190, z + .001, 1.44, .290, pittura("bosco", .08))
    piatta("ciceri e tria", JOSEFINO, -.800, -.420, z + .001, .96, .150, pittura("bordeaux", .08), peso=700)
    piatta("orecchiette", JOSEFINO, .700, -.440, z + .001, 1.00, .170, pittura("bordeaux", .08), peso=700)


@insegna("nardo_il_gilone_dei_golosi")
def f():
    """Ristorante: l'inferno di Dante visto di taglio, a gironi. Ai golosi hanno dato quello più largo, e ne hanno chiesto un altro."""
    strada((3.2, 1.6))
    C = ("#7a1f1c", "#a5341f", "#c9531f", "#e07a22", "#f0a92e")
    L = ((2.90, .400), (2.30, .250), (1.70, .240), (1.10, .220), (.54, .220))
    y = .700
    F = []
    for k, (w, h) in enumerate(L):
        w2 = w - .22
        z = pannello(verso_su(raccorda([(-w / 2, y), (w / 2, y), (w2 / 2, y - h + .012), (-w2 / 2, y - h + .012), (-w / 2, y)], .03)[:-1]), liscio(tinta(C[k]), .5, .4, .05), .130 - .018 * k, .012, smusso=.014)
        F.append((y - h / 2, z))
        y -= h
    piatta("Il Girone dei", OLEO, 0, F[0][0] + .0, F[0][1] + .001, 2.20, .290, pittura("crema", .03))
    piatta("GOLOSI", ALFA, 0, F[1][0], F[1][1] + .001, 1.90, .205, pittura("giallo", .03))
    piatta("cucina", JOSEFINO, 0, F[2][0], F[2][1] + .001, 1.20, .165, pittura("crema", .03), peso=700)
    piatta("salentina", JOSEFINO, 0, F[3][0], F[3][1] + .001, .76, .130, pittura("bordeaux", .03), peso=700)
    sagomato([verso_su(curva([(-.14, -.62), (-.11, -.50), (-.05, -.56), (0, -.44), (.05, -.56), (.11, -.50), (.14, -.62), (0, -.68)], True, 6))], .010, liscio(col("carminio"), .3, .6, 0), F[4][1] - .002, .003)
    r = random.Random(6)
    for k, x in enumerate((-1.36, -1.24, 1.22, 1.37)):
        sagomato([goccia(x, -.10 + .16 * (k % 2), .26, .110, 90)], .020, liscio(col("arancio"), .2, .7, 0), .012, .006)
        sagomato([goccia(x, -.085 + .16 * (k % 2), .15, .060, 90)], .010, liscio(col("giallo"), .2, .7, 0), .032, .004)


@insegna("nardo_il_loggione")
def f():
    """Braceria: il biglietto del teatro, posto in piedi lassù in cima. Da lì non si vede niente, però arriva il fumo della brace."""
    strada((3.2, 1.3))
    bordo = []
    for k in range(7):
        c = .48 - .16 * k
        bordo += [(1.46 - .055 * math.sin(math.pi * j / 8), c + .055 * math.cos(math.pi * j / 8)) for j in range(9)]
    d = [(-1.46, .57), (1.46, .57)] + bordo + [(1.46, -.57), (-1.46, -.57)] + [(-x, -y) for x, y in bordo]
    z = pannello(verso_su(d), liscio(tinta("#f0dfb6"), .8, .1, .1), .020, .020, smusso=.003)
    ro = pittura("carminio", .08)
    c = rett(2.00, .980, .02)
    sagomato([largo_(c, 0), largo_(c, -.016)[::-1]], .001, ro, z, .0002, -.290, 0)
    for k in range(17):
        sagomato([rett(.014, .040, .003)], .001, pittura("ardesia", .1), z, .0002, .800, -.50 + .0625 * k)
    piatta("IL LOGGIONE", LIMELIGHT, -.290, .210, z + .001, 1.84, .290, ro, grasso=.003)
    piatta("bombette", JOSEFINO, -.290, -.060, z + .001, 1.00, .150, pittura("notte", .05), peso=700)
    piatta("carne alla brace", JOSEFINO, -.290, -.300, z + .001, 1.50, .150, pittura("notte", .05), peso=700)
    piatta("FILA", OSWALD, 1.090, .400, z + .001, .30, .090, pittura("notte", .05), peso=700)
    piatta("Z", ALFA, 1.090, .140, z + .001, None, .330, ro)
    piatta("IN PIEDI", OSWALD, 1.090, -.170, z + .001, .42, .100, pittura("notte", .05), peso=700)
    piatta("n. 0099", OSWALD, 1.090, -.380, z + .001, .36, .080, ro, peso=700)


@insegna("nardo_ricreativo")
def f():
    """Bar: il flipper del circolo ricreativo. Se lo scuoti va in tilt, come il barista alla terza ordinazione insieme."""
    strada((3.2, 1.6))
    pannello(rett(2.94, 1.50, .10), liscio(col("carminio"), .15, .85, .05), .120, .012, smusso=.030)
    z = pannello(rett(2.70, 1.26, .07), liscio(tinta("#1c2a5e"), .15, .9, .03), .008, .128, smusso=.003)
    r = random.Random(2)
    for k in range(14):
        sagomato([poligono(4, r.uniform(.010, .020), 0)], .001, pittura("giallo", .03), z, .0002, r.uniform(-1.25, 1.25), r.uniform(-.55, .55))
    for x, y, c, n in ((-1.06, .40, "carminio", "100"), (1.06, .40, "verde", "50"), (0, .44, "arancio", "500")):
        sagomato([cerchio(.170, 50)], .030, liscio(col("crema"), .2, .8, .02), z, .010, x, y)
        sagomato([cerchio(.140, 50)], .030, liscio(col(c), .1, .9, .02), z + .030, .012, x, y)
        piatta(n, OSWALD, x, y, z + .061, .20, .080, pittura("crema", .02), peso=700)
    al = metallo("alluminio", .08)
    for s in (-1, 1):
        sagomato([spostata(verso_su([(-.06, .062), (.44, .032), (.47, 0), (.44, -.032), (-.06, -.062), (-.10, 0)]), s * .700, -.420, -20 if s < 0 else 200)], .040, liscio(col("giallo"), .15, .85, .02), z + .004, .010)
        borchia(s * .700, -.420, z + .044, .030, al)
        tubo([(s * 1.30, -.10, z + .020), (s * 1.18, -.30, z + .020), (s * .84, -.44, z + .020)], .016, al, morbido=False)
    borchia(.06, -.300, z + .010, .060, al)
    piatta("RICREATIVO", RIGHTEOUS, 0, .030, z + .002, 1.80, .270, pittura("crema", .03))
    piatta("colazioni · aperitivi", JOSEFINO, 0, -.180, z + .002, 1.40, .130, pittura("giallo", .03), peso=700)


@insegna("nardo_nip")
def f():
    """Gioielleria: la pinza dell'orafo, che tiene il brillante per la collottola. Nip: il rumore che fa chiudendosi."""
    strada((3.2, 1.5))
    ac, go = metallo("alluminio", .16, .1, .2), liscio(col("carminio"), .2, .8, .04)
    for s in (-1, 1):
        sagomato([verso_su(curva([(.10, s * .05), (.10, s * .30), (.42, s * .32), (.80, s * .17), (1.02, s * .075), (1.00, s * .020), (.60, s * .050), (.30, s * .020)], True, 7))], .070, ac, .030, .018)
        m = curva([(.22, -s * .02), (-.10, s * .10), (-.50, s * .46), (-1.00, s * .58), (-1.46, s * .52)], False, 9)
        m2 = curva([(-1.46, s * .67), (-1.00, s * .735), (-.42, s * .62), (.06, s * .26), (.26, s * .16)], False, 9)
        sagomato([verso_su(m + m2)], .080, go, .026 + .004 * (s > 0), .026)
    sagomato([cerchio(.150, 50)], .110, ac, .020, .020, .200, 0)
    bullone(.200, 0, .128, .060, metallo("ottone", .2))
    di = [liscio(tinta(c), .02, 1., 0) for c in ("#dff3fb", "#a9d9ee", "#ffffff")]
    dx = 1.190
    sagomato([verso_su([(dx - .22, .0), (dx - .10, .20), (dx + .13, .20), (dx + .25, .0), (dx, -.30)])], .060, di[0], .030, .010)
    sagomato([verso_su([(dx - .08, .0), (dx + .09, .0), (dx, -.28)])], .004, di[2], .089, .001)
    sagomato([verso_su([(dx - .20, .0), (dx - .08, .0), (dx, -.28)])], .004, di[1], .089, .001)
    sagomato([verso_su([(dx - .08, .01), (dx + .09, .01), (dx + .12, .185), (dx - .09, .185)])], .004, di[1], .089, .001)
    scritta("NIP", GRAVITAS, -.860, .060, .012, 1.00, .440, liscio(col("notte"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("gioielli · orologi", JOSEFINO, -.840, -.300, 1.14, .130, pittura("notte", .05), peso=700)


@insegna("nardo_la_melacotogna")
def f():
    """Ristorante: la mela cotogna, gialla e bernoccoluta. Cruda non la morde nessuno, cotta finisce prima lei del secondo."""
    strada((3.2, 1.6))
    gi = liscio(tinta("#e8b92c"), .55, .4, .05)
    a = curva([(-1.02, .36), (-.60, .56), (-.10, .50), (.30, .55), (.86, .50), (1.28, .22), (1.34, -.16), (1.06, -.50), (.60, -.68), (.20, -.62), (-.30, -.70), (-.86, -.60), (-1.28, -.30), (-1.34, .08)], True, 9)
    z = pannello(verso_su(a), gi, .150, .012, smusso=.075)
    tubo([(.02, .48, .080), (.05, .64, .090), (-.02, .74, .090)], .034, liscio(tinta("#5d3c1f"), .8, .2, .05))
    ve = [liscio(tinta(c), .45, .4, .02) for c in ("#5f8f3c", "#7fae4e")]
    sagomato([goccia(.06, .590, .78, .220, 5)], .020, ve[0], .060, .007)
    tubo([(.08, .605, .082), (.74, .650, .082)], .007, ve[1], morbido=False)
    sagomato([goccia(-.02, .600, .60, .200, 173)], .020, ve[1], .066, .007)
    tubo([(-.04, .622, .088), (-.54, .665, .088)], .007, ve[0], morbido=False)
    r = random.Random(8)
    for k in range(16):
        x, y = r.uniform(-1.05, 1.05), r.choice((-1, 1)) * r.uniform(.33, .46)
        sagomato([cerchio(r.uniform(.006, .012), 10)], .001, liscio(tinta("#a87a18"), .9, 0, 0), z, .0002, x, y)
    piatta("La Mela", LOBSTER, -.0, .200, z + .002, 1.20, .300, pittura("bosco", .03))
    piatta("COTOGNA", CHANGO, 0, -.150, z + .002, 2.00, .310, pittura("bordeaux", .03))
    piatta("cucina di casa", JOSEFINO, 0, -.460, z + .002, 1.20, .135, pittura("bosco", .03), peso=700)


@insegna("nardo_parazzo_tafuri")
def f():
    """Ristorante: il battente del portone, con l'anello e la palla. Si bussa due volte: una per la fame, una per il tavolo."""
    strada((3.2, 1.6))
    le = vero("dark_wood", .9, luce=1.3)
    ot = metallo("ottone", .18, .3, .4)
    for k in range(3):
        z = pannello(rett(2.90, .470, .01), le, .050, .012, y=.488 - .488 * k, smusso=.008)
    for x in (-1.36, 1.36):
        for k in range(5):
            tornito([(0, .050), (.030, .034), (.046, .012), (.050, 0)], metallo("ferro", .4), x, .60 - .30 * k, z - .002, "Z", 20)
    cx = -.920
    sagomato([cerchio(.230, 60)], .030, ot, z - .002, .012, cx, .380)
    sagomato([cerchio(.160, 60)], .050, ot, z + .020, .024, cx, .380)
    borchia(cx, .380, z + .070, .060, ot)
    sagomato([[(cx + x, -.120 + y) for x, y in ovale(.300, .480, 70)], [(cx + x, -.120 + y) for x, y in ovale(.220, .395, 70)][::-1]], .060, ot, z + .050, .024)
    sagomato([cerchio(.110, 50)], .110, ot, z + .050, .050, cx, -.560)
    piatta("PALAZZO", CINZEL, .420, .330, z + .001, 1.60, .260, pittura("giallo", .04), peso=900)
    piatta("Tafuri", LOBSTER, .420, -.060, z + .001, 1.40, .400, pittura("crema", .04))
    piatta("cucina salentina", JOSEFINO, .420, -.460, z + .001, 1.50, .160, pittura("giallo", .04), peso=700)


@insegna("nardo_il_mignanello")
def f():
    """Ristorante: la mano col mignolo alzato, come quando la zia prende il caffè dalla suocera. Qui si mangia, ma con classe."""
    strada((3.2, 1.6))
    pe = liscio(tinta("#e8b48c"), .45, .5, .02)
    cx = -.960
    sagomato([verso_su(raccorda([(cx - .30, -.72), (cx + .16, -.72), (cx + .14, -.42), (cx - .28, -.42), (cx - .30, -.72)], .02)[:-1])], .070, liscio(col("bianco"), .6, .3, .02), .012, .014)
    borchia(cx + .08, -.58, .084, .030, metallo("oro", .14))
    sagomato([verso_su(raccorda([(cx - .26, -.46), (cx + .12, -.46), (cx + .22, -.10), (cx + .20, .16), (cx - .34, .16), (cx - .36, -.12), (cx - .26, -.46)], .08)[:-1])], .080, pe, .016, .034)
    for k, (x, y, l, g) in enumerate(((-.24, .12, .26, 84), (-.10, .16, .28, 88), (.05, .15, .27, 92))):
        sagomato([rett(.145, l, .070)], .100, pe, .030 + .003 * k, .034, cx + x, y, 0)
    sagomato([rett(.620, .130, .062)], .070, pe, .040, .030, cx + .255, .330, 70)
    sagomato([rett(.070, .090, .032)], .006, liscio(tinta("#f8dccb"), .15, .9, 0), .108, .003, cx + .340, .560, -20)
    sagomato([rett(.400, .130, .062)], .060, pe, .110, .030, cx - .060, -.050, -14)
    tubo([(cx - .14, -.10, .175), (cx - .15, .30, .165), (cx - .16, .46, .150)], .018, metallo("alluminio", .1), morbido=False)
    for d in (-.060, -.020, .020, .060):
        tubo([(cx - .16 + d * .7, .46, .150), (cx - .16 + d, .54, .150), (cx - .16 + d, .74, .150)], .010, metallo("alluminio", .1))
    scritta("Il", LOBSTER, .060, .440, .012, .30, .280, liscio(col("petrolio"), .2, .7, .04), d=.034, smusso=.005)
    scritta("Mignanello", LOBSTER, .560, .080, .012, 1.80, .400, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("antipasti · primi", JOSEFINO, .600, -.340, 1.40, .170, pittura("bosco", .05), peso=700)
    sul_muro("dolci", JOSEFINO, .600, -.580, .60, .160, pittura("bosco", .05), peso=700)


@insegna("nardo_del_viale")
def f():
    """Gelateria: il viale visto dall'alto, e gli alberi sono palline di gelato. In agosto il viale si accorcia."""
    strada((3.2, 1.6))
    sagomato([rett(2.92, 1.40, .10)], .020, liscio(tinta("#8fbf6a"), .9, .1, .04), .012, .006)
    z = pannello(rett(2.92, .620, .02), liscio(tinta("#6d6f74"), .9, .1, .06), .012, .030, smusso=.003)
    for s in (-1, 1):
        sagomato([rett(2.92, .030, .004)], .020, liscio(col("crema"), .6, .3, .03), .034, .004, 0, s * .325)
    G = ("#f6c6d3", "#8b5a35", "#bfe3b4", "#fff2cf", "#f7b25a", "#c6a4dc", "#f4efe6")
    r = random.Random(3)
    for j, s in enumerate((-1, 1)):
        for k in range(7):
            x, c = -1.235 + .412 * k, G[(k + 3 * j) % 7]
            m = liscio(tinta(c), .5, .5, .02)
            sagomato([verso_su(curva([(x + (.170 + .016 * math.sin(3 * t + k)) * math.cos(t), s * .520 + (.170 + .016 * math.cos(4 * t + k)) * math.sin(t)) for t in [2 * math.pi * q / 14 for q in range(14)]], True, 4))], .120, m, .030, .075)
            if k % 2 == j:
                borchia(x + .02, s * .520, .150, .034, liscio(col("carminio"), .1, .9, 0))
            else:
                for q in range(7):
                    t = r.uniform(0, 6.28)
                    sagomato([rett(.040, .012, .005)], .006, liscio(col(r.choice(("carminio", "azzurro", "giallo", "verde"))), .3, .6, 0), .150, .002, x + .07 * math.cos(t), s * .520 + .07 * math.sin(t), r.uniform(0, 180))
    piatta("Del Viale", LOBSTER, -.0, .060, z + .001, 2.00, .370, pittura("crema", .04))
    piatta("granite · gelati", JOSEFINO, 0, -.215, z + .001, 1.40, .120, pittura("giallo", .04), peso=700)


@insegna("nardo_la_valdostana")
def f():
    """Pasticceria: la cabina della funivia, che sale carica di torte. In vetta si arriva in quattro minuti e due chili."""
    strada((3.2, 1.6))
    fe = metallo("alluminio", .25, .1, .3)
    tubo([(-1.48, .56, .050), (1.48, .74, .050)], .014, fe, morbido=False)
    for x in (-.16, .16):
        sagomato([cerchio(.060, 30)], .040, liscio((.06, .06, .065), .5, .4, .03), .040, .010, x, .655 + x * .12 + .045)
    sagomato([rett(.440, .050, .02)], .030, fe, .070, .008, 0, .680, 7)
    sagomato([verso_su([(-.035, .68), (.035, .68), (.060, .44), (-.060, .44)])], .040, fe, .050, .008)
    a = raccorda([(-1.16, .44), (1.16, .44), (1.34, .0), (1.20, -.70), (-1.20, -.70), (-1.34, .0), (-1.16, .44)], .12)[:-1]
    z = pannello(verso_su(a), liscio(col("carminio"), .12, .9, .04), .140, .012, smusso=.040)
    for s in (-1, 0, 1):
        sagomato([rett(.680, .300, .05)], .004, liscio(tinta("#2b3b4a"), .1, .9, 0), z, .001, s * .740, .190)
    L = (("#f6d6a8", "#8b3d22"), ("#f7c6d5", "#fffaf0"), ("#6b3a22", "#f6e6c8"))
    for s in (-1, 0, 1):
        x, (c1, c2) = s * .740, L[s + 1]
        sagomato([rett(.420, .110, .02)], .020, liscio(tinta(c1), .5, .5, .02), z + .004, .008, x, .110)
        sagomato([rett(.440, .040, .018)], .024, liscio(tinta(c2), .4, .6, .02), z + .004, .008, x, .180)
        borchia(x, .225, z + .016, .028, liscio(col("carminio"), .1, .9, 0))
    sagomato([rett(2.58, .030, .01)], .012, pittura("crema", .03), z - .002, .003, 0, .005)
    piatta("La Valdostana", OLEO, 0, -.230, z + .002, 2.10, .310, pittura("crema", .03))
    piatta("torte · pasta di mandorla", JOSEFINO, 0, -.520, z + .002, 1.90, .140, pittura("giallo", .03), peso=700)


@insegna("nardo_diazino")
def f():
    """Caffè: la medaglia al valore, appuntata a chi si alza alle cinque per aprire il bar. Il nastro sa di espressino."""
    strada((3.2, 1.6))
    oro = metallo("oro", .16, .2, .2)
    cx = -.860
    st = [("verde", -.18), ("bianco", 0), ("carminio", .18)]
    for c, x in st:
        sagomato([verso_su([(cx + x - .092, .74), (cx + x + .092, .74), (cx + (x + .092) * .62, .18), (cx + (x - .092) * .62, .18)])], .020, stoffa(c, .03, .02), .020, .003)
    sagomato([rett(.660, .070, .02)], .050, oro, .020, .014, cx, .715)
    sagomato([cerchio(.060, 30), cerchio(.036, 30)[::-1]], .024, oro, .044, .008, cx, .170)
    st2 = [((.52 if k % 2 == 0 else .455) * math.cos(math.pi * k / 24), (.52 if k % 2 == 0 else .455) * math.sin(math.pi * k / 24)) for k in range(48)]
    sagomato([spostata(verso_su(st2), cx, -.280)], .030, oro, .016, .008)
    z = pannello([(cx + x, -.280 + y) for x, y in cerchio(.420, 80)], oro, .050, .020, smusso=.014)
    sagomato([cerchio(.370, 80), cerchio(.350, 80)[::-1]], .010, oro, z - .001, .004, cx, -.280)
    figura_("coffee-cup", cx, -.260, z + .001, .46, liscio(tinta("#5c3413"), .4, .5, .03), d=.014)
    scritta("Diazino", LOBSTER, .600, .200, .012, 1.66, .500, liscio(col("carminio"), .2, .7, .04), d=.044, smusso=.007)
    sul_muro("espressino", JOSEFINO, .600, -.280, 1.10, .190, pittura("bosco", .05), peso=700)
    sul_muro("cornetti", JOSEFINO, .600, -.540, .84, .180, pittura("bosco", .05), peso=700)


@insegna("nardo_sila")
def f():
    """Ristorante: la pigna della Sila, caduta di traverso. I pinoli li ha già mangiati il cuoco, e dice che non è stato lui."""
    strada((3.2, 1.6))
    br = [liscio(tinta(c), .7, .3, .05) for c in ("#7a4a25", "#8f5a30", "#653a1c")]
    cx, cy = -.760, -.02
    def largo(t):
        return .50 * math.sin(math.pi * min(1, .035 + .965 * t) ** .55) ** .8
    sagomato([verso_su([(cx - .66 + 1.30 * k / 30, cy + largo(k / 30) * .86) for k in range(31)] + [(cx - .66 + 1.30 * k / 30, cy - largo(k / 30) * .86) for k in range(30, -1, -1)])], .060, br[2], .012, .024)
    n = 0
    for j in range(11):
        t = 1 - j / 10.5
        x, w = cx - .66 + 1.24 * t, largo(t)
        m = max(1, int(w / .085))
        for k in range(m):
            y = cy + (k - (m - 1) / 2) * (2 * w / m) + (.0 if j % 2 else w / m * .35)
            q = .185 * (.6 + .4 * w / .5)
            sagomato([verso_su(curva([(x + q * .62, y), (x + q * .25, y + q * .52), (x - q * .5, y + q * .36), (x - q * .5, y - q * .36), (x + q * .25, y - q * .52)], True, 5))], .034, br[n % 3], .030 + .0085 * (10 - j) * .0 + .007 * j + .001 * (k % 2), .014)
            n += 1
    for g in (140, 165, 190, 215):
        for d in (-5, 5):
            t = math.radians(g + d)
            tubo([(cx - .58, cy, .030), (cx - .58 + .13 * math.cos(t) * 1.0, cy + .30 * math.sin(t), .050)], .010, liscio(col("bosco"), .5, .4, .03))
    scritta("Silà", LOBSTER, .700, .200, .012, 1.30, .560, liscio(col("bosco"), .2, .7, .04), d=.044, smusso=.007)
    sul_muro("cucina", JOSEFINO, .720, -.270, .90, .190, pittura("bordeaux", .05), peso=700)
    sul_muro("salentina", JOSEFINO, .720, -.520, 1.10, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_panama")
def f():
    """Abbigliamento: la nave nel canale di Panama, vista dall'alto. Ci passa per un pelo, come certi jeans a settembre."""
    strada((3.2, 1.4))
    sagomato([rett(2.94, 1.26, .03)], .020, liscio(tinta("#2f8fb0"), .08, .95, .03), .012, .004)
    ce = granuloso((.72, .70, .66), (.58, .56, .52), 20, .004, .9)
    for s in (-1, 1):
        pannello(rett(2.94, .140, .01), ce, .130, .012, y=s * .570, smusso=.008)
        for k in range(8):
            sagomato([cerchio(.024, 20)], .030, liscio(col("giallo"), .4, .5, .04), .140, .008, -1.26 + .36 * k, s * .570)
    a = [(-1.36, .36), (-1.42, .22), (-1.42, -.22), (-1.36, -.36), (1.02, -.38), (1.28, -.20), (1.44, 0), (1.28, .20), (1.02, .38)]
    z = pannello(verso_su(raccorda(a + [a[0]], .05)[:-1]), liscio(col("carminio"), .3, .6, .05), .090, .034, smusso=.018)
    z2 = pannello(largo_(verso_su(a), -.045), liscio(tinta("#d9cfc0"), .7, .2, .05), .004, z, smusso=.001)
    C = ("blu", "arancio", "petrolio", "giallo", "verde", "carminio")
    for k, t in enumerate("PANAMA"):
        x = -.800 + .300 * k
        sagomato([rett(.282, .600, .012)], .080, liscio(col(C[k]), .4, .5, .05), z2, .010, x, 0)
        piatta(t, ANTON, x, .010, z2 + .081, .22, .360, pittura("crema" if C[k] != "giallo" else "notte", .03))
    sagomato([rett(.220, .560, .03)], .110, liscio(col("bianco"), .4, .5, .03), z2, .016, -1.200, 0)
    piatta("abiti", JOSEFINO, 1.070, .170, z2 + .001, .22, .100, pittura("bordeaux", .03), peso=700)
    piatta("maglie", JOSEFINO, 1.090, .010, z2 + .001, .28, .100, pittura("bordeaux", .03), peso=700)
    piatta("jeans", JOSEFINO, 1.070, -.160, z2 + .001, .24, .100, pittura("bordeaux", .03), peso=700)


@insegna("nardo_promessa_marinara")
def f():
    """Bomboniere: la cima annodata a cuore, nodo di quelli che non si sciolgono. La promessa è marinara: vale anche col maestrale."""
    strada((3.2, 1.6))
    co = liscio(tinta("#d8b46a"), .8, .2, .05)
    q = [(0, -.66), (-.50, -.34), (-.98, -.04), (-1.24, .28), (-1.06, .60), (-.60, .66), (-.16, .48), (0, .28), (.16, .48), (.60, .66), (1.06, .60), (1.24, .28), (.98, -.04), (.50, -.34), (0, -.66)]
    c = curva(q[1:-1], False, 8)
    tubo([(x, y, .070) for x, y in c] + [(.10, -.60, .100), (-.20, -.72, .060)], .052, co)
    tubo([(-.50, -.34, .070), (-.10, -.60, .060), (.20, -.72, .060)], .052, co)
    sagomato([rett(.200, .150, .05)], .110, liscio(col("carminio"), .5, .4, .03), .030, .040, 0, -.600)
    for s in (-1, 1):
        for k in range(4):
            tubo([(s * .20, -.72, .060), (s * (.30 + .03 * k), -.745 + .03 * k, .070 - .01 * k)], .010, co, morbido=False)
    scritta("Promessa", PLAYBALL, 0, .180, .012, 1.64, .330, liscio(col("blu"), .2, .7, .04), d=.034, grasso=.008, smusso=.003)
    scritta("MARINARA", ABRIL, 0, -.110, .012, 1.30, .210, liscio(col("carminio"), .2, .7, .04), d=.034, smusso=.004)
    for x, y, cc, g in ((-1.32, -.42, "bianco", 30), (-1.12, -.56, "azzurro", -20), (-1.36, -.64, "rosa", 10), (1.32, -.42, "rosa", -30), (1.12, -.56, "bianco", 20), (1.36, -.64, "azzurro", -10)):
        sagomato([ovale(.085, .058, 40)], .060, liscio(col(cc), .15, .8, .01), .012, .048, x, y, g)
    sul_muro("bomboniere", JOSEFINO, 0, -.300, .74, .105, pittura("blu", .05), peso=700)


@insegna("nardo_le_spine")
def f():
    """Enoteca: la pala di fico d'India, con le spine al posto giusto. Il vino è buono, ma per prendere il bicchiere ci vogliono i guanti."""
    strada((3.2, 1.6))
    ve = [liscio(tinta(c), .5, .45, .03) for c in ("#5f9a4a", "#4d8440", "#73ad58")]
    for x, y, a, b, g, k in ((-1.00, .42, .36, .26, 28, 1), (1.02, .44, .34, .25, -30, 2), (.36, .56, .30, .20, 12, 1), (-.34, .58, .28, .18, -14, 2)):
        sagomato([ovale(a, b, 70)], .080, ve[k], .012 + .004 * k, .036, x, y - .060, g)
    for x, y, g in ((-1.24, .68, 30), (-.98, .72, 0), (-.34, .75, -10), (.38, .76, 10), (1.04, .735, -8), (1.28, .66, -35)):
        sagomato([ovale(.066, .060, 30)], .080, liscio(tinta("#c9372f"), .3, .6, .02), .020, .034, x, y - .075, g)
    a = [(1.44 * math.copysign(abs(math.cos(t)) ** .86, math.cos(t)), -.170 + .560 * math.copysign(abs(math.sin(t)) ** .90, math.sin(t))) for t in [2 * math.pi * k / 110 for k in range(110)]]
    z = pannello(a, ve[0], .140, .016, smusso=.060)
    sp = liscio(tinta("#f4ecd0"), .4, .5, 0)
    for x, y in ((-1.16, .06), (-1.22, -.22), (-1.04, -.46), (-.66, -.60), (-.16, -.655), (.30, -.655), (.76, -.58), (1.08, -.44), (1.22, -.20), (1.16, .08), (.84, .26), (.36, .335), (-.10, .34), (-.56, .31), (-.90, .22)):
        for g in (60, 90, 125):
            t = math.radians(g)
            tubo([(x, y, z - .012), (x + .085 * math.cos(t), y + .085 * math.sin(t), z + .050)], .007, sp, morbido=False)
        borchia(x, y, z - .012, .014, sp)
    piatta("Le Spine", LOBSTER, 0, -.110, z + .002, 1.80, .420, pittura("crema", .03))
    piatta("vini del Salento", JOSEFINO, 0, -.460, z + .002, 1.24, .140, pittura("giallo", .03), peso=700)


@insegna("nardo_fud_lover")
def f():
    """Rosticceria: la scatola a cuore dei cioccolatini, però dentro ci sono pittule e gamberi. A San Valentino c'è la fila."""
    strada((3.2, 1.6))
    cx = -.820
    def cuore(k, x0=cx, y0=.0):
        return verso_su([(x0 + k * .0435 * 16 * math.sin(t) ** 3, y0 + k * .0460 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) + .05) for t in [2 * math.pi * j / 90 for j in range(90)]])
    z = pannello(cuore(.92), liscio(col("carminio"), .15, .85, .03), .080, .012, smusso=.020)
    z = pannello(cuore(.82), liscio(col("crema"), .7, .2, .03), .006, z - .002, smusso=.002)
    fr = [granuloso(a, b, 22, .012, .8) for a, b in (((.88, .58, .24), (.62, .32, .10)), ((.93, .68, .32), (.72, .42, .14)))]
    r = random.Random(14)
    P = [(-.30, .30), (-.10, .18), (.12, .18), (.32, .30), (-.42, .10), (-.22, .00), (.0, -.02), (.22, .00), (.42, .10), (-.28, -.20), (-.08, -.22), (.13, -.22), (.30, -.18), (-.10, -.40), (.10, -.40)]
    for k, (x, y) in enumerate(P):
        sagomato([ovale(.110, .104, 30)], .012, liscio(tinta("#7a3b1e"), .5, .4, 0), z + .001 + .0008 * (k % 4), .004, cx + x, y + .06)
        if k in (3, 5, 11):
            tubo([(cx + x + .065 * math.cos(t), y + .06 + .060 * math.sin(t), z + .050) for t in [math.radians(200 - 32 * j) for j in range(8)]], .030, liscio(tinta("#f08a5d"), .3, .6, .02))
            sagomato([goccia(cx + x + .045, y + .035, .070, .060, -60)], .012, liscio(tinta("#d9532c"), .3, .6, .02), z + .050, .004)
        else:
            sagomato([verso_su(curva([(cx + x + .084 * r.uniform(.82, 1.1) * math.cos(2 * math.pi * j / 8), y + .06 + .080 * r.uniform(.82, 1.1) * math.sin(2 * math.pi * j / 8)) for j in range(8)], True, 5))], .060, fr[k % 2], z + .010, .036)
    scritta("FUD", TITAN, .720, .420, .012, 1.00, .380, liscio(col("carminio"), .2, .7, .04), d=.044, smusso=.007)
    scritta("Lover", LOBSTER, .720, -.010, .012, 1.20, .420, liscio(col("fucsia"), .2, .7, .04), d=.044, smusso=.007)
    sul_muro("fritti · pesce", JOSEFINO, .740, -.400, 1.20, .170, pittura("bordeaux", .05), peso=700)
    sul_muro("pittule", JOSEFINO, .740, -.630, .66, .160, pittura("bordeaux", .05), peso=700)


@insegna("nardo_san_giusebbe")
def f():
    """Trattoria: la pialla di San Giuseppe, col ricciolo di legno che esce. Il 19 marzo fa anche le zeppole, con quel ricciolo."""
    strada((3.2, 1.6))
    le, chiaro = vero("oak_veneer_01", .8, luce=1.0), vero("stained_pine", .5, luce=1.2)
    pannello(rett(2.94, .130, .01), vero("rough_wood", .9, luce=.9), .070, .012, y=-.680, smusso=.006)
    a = [(-1.36, -.58), (1.34, -.58), (1.38, -.50), (1.38, .02), (1.30, .12), (-1.28, .12), (-1.38, .02)]
    z = pannello(verso_su(raccorda(a + [a[0]], .05)[:-1]), le, .140, .014, smusso=.026)
    sagomato([verso_su(curva([(.62, .10), (.66, .40), (.56, .58), (.66, .70), (.84, .68), (.98, .44), (1.04, .10)], False, 7))], .090, le, .030, .026)
    tornito([(0, .100), (.080, .096), (.110, .060), (.090, .020), (.050, 0)], vero("dark_wood", .4, luce=1.2), -1.05, .270, .030, "Z", 30)
    sagomato([rett(.070, .200, .01)], .060, vero("dark_wood", .4, luce=1.2), .030, .014, -1.05, .180)
    sagomato([rett(.110, .660, .01)], .040, metallo("alluminio", .18), .060, .006, .130, .300, -24)
    sagomato([rett(.120, .420, .01)], .050, vero("dark_wood", .4, luce=1.1), .090, .010, .240, .250, -24)
    ri = []
    for k in range(46):
        t = k / 45
        g, q = math.radians(-60 + 760 * t), .250 * (1 - .74 * t)
        ri.append((-.30 + q * math.cos(g) - .10 * (1 - t), .400 + q * math.sin(g), .090))
    for dz in (0, .024, .048):
        tubo([(x, y, z_ + dz - .02) for x, y, z_ in ri], .013, liscio(tinta(("#e9c58e", "#f2d6a6", "#dcb478")[int(dz / .024)]), .6, .3, .02))
    piatta("San Giuseppe", OLEO, 0, -.130, z + .002, 2.20, .320, pittura("crema", .05))
    piatta("cucina salentina", JOSEFINO, 0, -.430, z + .002, 1.50, .145, pittura("giallo", .05), peso=700)


costruisci_tutte()
