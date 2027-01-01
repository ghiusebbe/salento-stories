"""Le insegne di Copertino, seconda parte (quarantaquattresimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("copertino_bonta")
def f():
    """Estetica: il vasetto di crema che sembra un dolce: cucchiaino, ciuffo e ciliegia."""
    strada((3.2, 1.8))
    x = -.900
    ve = liscio((.74, .88, .90), .05, 1., 0)
    pannello(rett(1.080, .620, .10), ve, .130, .014, x=x, y=-.480, smusso=.046)
    z = pannello(rett(.840, .380, .03), pittura("crema", 0), .008, .142, x=x, y=-.480, smusso=.003)
    figura_("rose", x, -.480, z, .300, pittura("fucsia", 0), d=.006)
    pannello(rett(.980, .120, .03), pittura("crema", .02, lucido=.9), .130, .016, x=x, y=-.130, smusso=.030)
    cr = pittura("rosa", 0, lucido=.9)
    for k, (w, h, y) in enumerate(((.440, .130, .010), (.340, .130, .180), (.220, .120, .340), (.110, .110, .470))):
        pannello(spostata(ovale(w, h, 44), x, y, 7), cr, .120, .020 + .006 * k, smusso=.050)
    pannello(poligono(30, .100), pittura("carminio", 0, lucido=1.), .100, .060, x=x, y=.640, smusso=.042)
    tubo([(x, .700, .110), (x + .040, .800, .100), (x + .120, .850, .090)], .010, pittura("bosco", 0))
    ac = metallo("acciaio", .1, .06, .06)
    tubo([(x + .240, .220, .110), (x + .560, .720, .070)], .022, ac, morbido=False)
    pannello(spostata(ovale(.110, .070, 26), x + .590, .770, 57), ac, .040, .056, smusso=.018)
    targa(.700, -.100, 1.44, .860, "bordeaux", "rosa", (("Bontà", LOBSTER, .110, 1.08, .310, "crema"), ("bellezza · benessere", LOBSTER, -.235, 1.20, .125, "rosa")))


@insegna("copertino_da_peppina")
def f():
    """Market: il paniere calato dal balcone: Peppina tira su la spesa senza scendere le scale."""
    strada((3.2, 1.9))
    x = -.900
    pi = granuloso((.90, .84, .70), (.80, .72, .56), 20, .004, .8)
    pannello(rett(1.160, .110, .02), pi, .170, .012, x=x, y=.460, smusso=.030)
    fe = pittura("notte", .06, lucido=.5)
    for k in range(9):
        u = -.520 + .130 * k
        tubo([(x + u, .500, .120), (x + u, .830, .120)], .013, fe, morbido=False)
    tubo([(x - .560, .840, .120), (x + .560, .840, .120)], .022, fe, morbido=False)
    for k, c in enumerate(("carminio", "fucsia", "carminio")):
        for j in range(5):
            pannello(poligono(14, .050), pittura(c, 0), .030, .140 + .002 * j, x=x + .300 + .080 * k + .03 * math.cos(j * 1.3), y=.560 + .03 * math.sin(j * 1.3), smusso=.013)
    tubo([(x - .240, .840, .140), (x - .250, .500, .150), (x - .200, .060, .090)], .012, corda_())
    X = x - .200
    vi = vero("oak_veneer_01", .25, tinge=(.78, .54, .28), luce=1.2)
    tubo([(X - .330, -.420, .070), (X - .260, -.080, .080), (X, .060, .086), (X + .260, -.080, .080), (X + .330, -.420, .070)], .024, vi)
    for u, v, w, h, c in ((-.180, -.300, .080, .200, "ocra"), (-.040, -.280, .090, .130, "carminio"), (.120, -.300, .110, .110, "verde"), (.230, -.330, .070, .090, "arancio")):
        pannello(spostata(ovale(w, h, 30), X + u, v, -12 * u / .2), pittura(c, .03, lucido=.5), .070, .030 + .004 * abs(u), smusso=.030)
    z = pannello(gi([(X - .390, -.410), (X + .390, -.410), (X + .310, -.800), (X - .310, -.800)]), vi, .140, .020, smusso=.044)
    for j in range(4):
        for k in range(8 - (j % 2)):
            sagomato([ovale(.040, .022, 12)], .008, pittura("marrone" if (k + j) % 2 else "ocra", 0), z, .002, X - .300 + .086 * k + .043 * (j % 2), -.480 - .082 * j)
    targa(.660, -.180, 1.50, .880, "verde", "crema", (("Da Peppina", LECKERLI, .110, 1.28, .240, "crema"), ("alimentari · casa", OSWALD, -.225, 1.10, .130, "giallo")), legno=True)


@insegna("copertino_anticaglia")
def f():
    """Caffè: il reperto: un'anfora col manico da tazzina, rotta tre volte e incollata con l'oro."""
    strada((3.2, 1.85))
    x = -.920
    te = pittura("terracotta", .06, lucido=.3)
    sagomato([spostata(ovale(.240, .260, 36), x + .400, .060), spostata(ovale(.150, .170, 36), x + .390, .060)[::-1]], .060, te, .030, .020)
    pannello(rett(.440, .080, .02), te, .120, .014, x=x, y=-.800, smusso=.030)
    a = gi(curva([(x - .200, .560), (x + .200, .560), (x + .220, .400), (x + .430, .160), (x + .430, -.200), (x + .180, -.720), (x - .180, -.720), (x - .430, -.200), (x - .430, .160), (x - .220, .400)]))
    z = pannello(a, te, .130, .020, smusso=.050)
    pannello(rett(.540, .090, .03), te, .150, .020, x=x, y=.590, smusso=.036)
    ne = pittura("nero", .03, lucido=.3)
    ritaglia([spostata(rett(1.2, .030, .001), x, y) for y in (.220, -.210, -.460)], largo_(a, -.044), ne, z, .002, 0)
    for k in range(5):
        u = x - .290 + .145 * k
        tubo([(u - .040, -.110, z + .003), (u - .040, .100, z + .003), (u + .060, .100, z + .003), (u + .060, -.050, z + .003), (u + .010, -.050, z + .003), (u + .010, .030, z + .003)], .009, ne, morbido=False)
    o = metallo("oro", .1, .1, .1)
    for p in ([(-.360, .140), (-.220, .300), (-.160, .440), (-.060, .530)], [(.120, -.300), (.200, -.420), (.120, -.560), (.160, -.660)], [(-.300, -.300), (-.180, -.380), (-.160, -.560)]):
        tubo([(x + u, v, z + .003) for u, v in p], .010, o)
    for k, u in enumerate((-.100, .080)):
        tubo([(x + u, .660, .060), (x + u + .04, .730, .060), (x + u - .02, .800, .060), (x + u + .02, .870, .060)], .018, pittura("bianco", 0))
    targa(.660, -.040, 1.50, .900, "bordeaux", "ocra", (("Anticaglia", CINZEL, .140, 1.28, .210, "crema"), ("caffè in ghiaccio", OSWALD, -.130, 1.00, .110, "giallo"), ("latte di mandorla", OSWALD, -.290, 1.00, .110, "giallo")))


@insegna("copertino_main_tail")
def f():
    """Pub: la sirena si è tuffata nel boccale: fuori è rimasta la coda."""
    strada((3.2, 1.9))
    x = -.960
    co = pittura("petrolio", .03, lucido=.9)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(.0, .600), (.120, .760), (.360, .880), (.400, .800), (.300, .620), (.100, .520)])]), co, .060, .050 + (.002 if s > 0 else 0), smusso=.026)
    zt = pannello(gi(curva([(x - .070, .620), (x + .070, .620), (x + .150, .300), (x + .220, .0), (x - .220, .0), (x - .150, .300)])), co, .110, .060, smusso=.046)
    for j in range(3):
        for k in range(j + 1):
            sagomato([spostata(poligono(20, .050), 0, 0), spostata(poligono(20, .036), 0, .004)[::-1]], .004, pittura("acqua", 0), zt - .008, .001, x - .050 * j + .100 * k, .440 - .090 * j)
    sagomato([spostata(rett(.340, .560, .14), x + .440, -.380), spostata(rett(.190, .400, .08), x + .430, -.380)[::-1]], .060, liscio((.86, .92, .92), .05, 1., 0), .024, .018)
    z = pannello(rett(.780, .960, .06), liscio((.92, .64, .16), .04, 1., .08), .120, .014, x=x, y=-.380, smusso=.036)
    for k, (u, v, q) in enumerate(((-.340, .080, .130), (-.190, .130, .130), (.190, .130, .130), (.340, .080, .130), (-.260, .010, .110), (.0, .050, .140), (.260, .010, .110))):
        pannello(poligono(30, q), pittura("crema", 0, lucido=.4), .120, .060 + .002 * k, x=x + u, y=v, smusso=.044)
    for u, v, q in ((-.240, -.300, .030), (.100, -.200, .022), (.220, -.480, .034), (-.100, -.560, .026), (-.020, -.380, .018)):
        pannello(poligono(20, q), liscio((1., .86, .50), .05, 1., .1), .010, z, x=x + u, y=v, smusso=.004)
    targa(.660, -.060, 1.50, .900, "carminio", "ocra", (("Main Tail", KNEWAVE, .120, 1.28, .270, "crema"), ("birre alla spina · musica", OSWALD, -.235, 1.28, .125, "giallo")))


@insegna("copertino_salvatemi")
def f():
    """Abbigliamento: una mano che esce dal mucchio dei vestiti, e il salvagente che arriva."""
    strada((3.2, 2.1))
    x = -.760
    pe = pittura("salmone", .02, lucido=.2)
    for k, (u, l, g) in enumerate(((-.120, .270, 14), (-.040, .320, 4), (.045, .310, -5), (.125, .250, -15))):
        pannello(spostata(rett(.070, l, .034), x + u - .0012 * g * l * 4, .560 + l / 2, g), pe, .060, .020 + .001 * k, smusso=.026)
    pannello(spostata(rett(.076, .260, .036), x - .250, .480, 52), pe, .060, .026, smusso=.026)
    pannello(gi(curva([(x - .170, .600), (x + .170, .600), (x + .150, .380), (x + .110, .0), (x - .110, .0), (x - .150, .380)])), pe, .080, .024, smusso=.030)
    pannello(rett(.290, .150, .03), stoffa("bianco"), .100, .020, x=x, y=.090, smusso=.034)
    for k, (p, c) in enumerate((([(-.640, -.300), (-.560, .020), (-.300, .120), (-.100, -.020), (-.200, -.300)], "azzurro"), ([(.100, -.300), (.080, -.020), (.300, .110), (.560, .010), (.640, -.300)], "fucsia"), ([(-.300, -.360), (-.240, -.040), (0, .030), (.240, -.060), (.280, -.360)], "giallo"), ([(-.700, -.420), (-.580, -.160), (-.300, -.120), (-.120, -.420)], "carminio"), ([(.080, -.420), (.200, -.160), (.500, -.120), (.720, -.420)], "verde"))):
        pannello(gi(curva([(x + u, v) for u, v in p])), stoffa(c), .090, .030 + .012 * k, smusso=.040)
    X, Y = .700, .400
    for k in range(8):
        a0, a1 = 45 * k, 45 * k + 45
        an = [(.400 * math.cos(math.radians(g)), .400 * math.sin(math.radians(g))) for g in range(a0, a1 + 1, 5)] + [(.220 * math.cos(math.radians(g)), .220 * math.sin(math.radians(g))) for g in range(a1, a0 - 1, -5)]
        pannello(gi(an), pittura("carminio" if k % 2 else "bianco", .03, lucido=.8), .100, .020, x=X, y=Y, smusso=.036)
    tubo([(X - .380, Y - .080, .090), (.200, .160, .070), (-.100, .400, .070), (-.420, .500, .090)], .014, corda_())
    targa(0, -.700, 2.800, .620, "bosco", "crema", (("Salvatemi", CHANGO, .080, 1.96, .240, "crema"), ("moda · accessori", OSWALD, -.195, 1.20, .125, "giallo")), z=.040)


@insegna("copertino_step_20")
def f():
    """Abbigliamento: lo schema del ballo, col piede sinistro che al passo venti sbaglia."""
    strada((3.2, 1.8))
    z = pannello(rett(2.860, 1.640, .03), pittura("cacao", .08, lucido=.3), .034, .012, filo=pittura("ocra", 0), dentro=.045, spesso=.014, smusso=.010)
    su = curva([(0, .130), (.046, .110), (.056, .040), (.034, -.030), (0, -.046), (-.034, -.030), (-.050, .040), (-.040, .110)], True, 5)
    ta = ovale(.036, .046, 18)
    P = [(-1.220, -.560, 10, "crema"), (-1.000, -.420, -14, "giallo"), (-1.160, -.060, 20, "crema"), (-.840, .060, -20, "giallo"), (-.980, .480, 40, "crema"), (-.620, .480, -66, "giallo")]
    P = [(u + .050, v, g, c) for u, v, g, c in P]
    for k, (u, v, g, c) in enumerate(P):
        m = pittura(c, 0)
        sagomato([gi(spostata(su, u, v, g))], .005, m, z, .001)
        q = spostata([(0, -.110)], u, v, g)[0]
        sagomato([spostata(ta, q[0], q[1], g)], .005, m, z, .001)
        piatta(str(k + 15), OSWALD, u + (.210 if k == 5 else .120 if k % 2 else -.120), v + .010, z, None, .070, pittura("ocra", 0))
    for a, b in zip(P, P[1:]):
        for t in (.36, .5, .64):
            sagomato([poligono(12, .011)], .003, pittura("ocra", 0), z, .0005, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    piatta("Step 20", CHANGO, .500, .190, z, 1.460, .290, pittura("crema", .02))
    piatta("abiti · maglie · jeans", OSWALD, .500, -.190, z, 1.440, .140, pittura("giallo", 0))
    piatta("(e si ricomincia)", CAVEAT, .500, -.500, z, None, .120, pittura("crema", 0), grasso=.003)


@insegna("copertino_pizzeria_la_ruoda")
def f():
    """Ristorante: la ruota del carretto: i raggi sono di legno, gli spicchi di pizza."""
    strada((3.2, 1.8))
    x = -.780
    le = vero("wood_table_worn", .9, tinge=(.60, .36, .18), luce=1.3)
    fe = metallo("acciaio", .3, .15, .1)
    pannello(poligono(80, .640), granuloso((.86, .58, .26), (.68, .38, .14), 7, .006, .8), .060, .012, x=x, smusso=.010)
    zp = pannello(poligono(80, .560), granuloso((.76, .15, .06), (.62, .10, .03), 14, .003, .4), .010, .070, x=x, smusso=.003)
    for k in range(8):
        g = math.radians(22.5 + 45 * k)
        for q, w in ((.400, .062), (.240, .040)):
            pannello(spostata(ovale(w, w * .8, 20), x + q * math.cos(g), q * math.sin(g), 40 * k), pittura("crema", 0, lucido=.6), .012, zp - .001, smusso=.005)
        g2 = g + .20
        pannello(spostata(ovale(.046, .024, 14), x + .480 * math.cos(g2), .480 * math.sin(g2), 30 * k), pittura("bosco", 0), .010, zp - .001, smusso=.004)
    for k in range(4):
        pannello(spostata(rett(1.240, .070, .01), x, 0, 45 * k), le, .060, .070 + .001 * k, smusso=.020)
    sagomato([spostata(poligono(80, .740), x, 0), spostata(poligono(80, .620), x, 0)[::-1]], .120, le, .014, .026)
    sagomato([spostata(poligono(80, .770), x, 0), spostata(poligono(80, .738), x, 0)[::-1]], .130, fe, .014, .008)
    pannello(poligono(40, .150), le, .150, .014, x=x, smusso=.040)
    pannello(poligono(30, .070), fe, .180, .014, x=x, smusso=.026)
    targa(.780, -.020, 1.320, .900, "bosco", "crema", (("Pizzeria", LOBSTER, .250, None, .190, "giallo"), ("La Ruota", LOBSTER, -.010, 1.10, .250, "crema"), ("cucina salentina", LOBSTER, -.310, 1.06, .125, "giallo")), legno=True)


@insegna("copertino_le_foglie")
def f():
    """Pub: lo spiedino: una bombetta, una foglia d'alloro, una bombetta, una foglia."""
    strada((3.2, 1.7))
    y = .420
    tubo([(-1.420, y, .070), (1.300, y, .070)], .016, metallo("acciaio", .1), morbido=False)
    sagomato([spostata(poligono(30, .090), 1.370, y), spostata(poligono(30, .062), 1.370, y)[::-1]], .024, metallo("acciaio", .1), .058, .008)
    ca = granuloso((.62, .30, .16), (.40, .17, .08), 9, .006, .5)
    for k in range(9):
        u = -1.140 + .285 * k
        if k % 2 == 0:
            z = pannello(rett(.250, .400, .10), ca, .130, .014, x=u, y=y, smusso=.052)
            for v in (-.100, 0, .100):
                tubo([(u - .100, y + v - .03, z - .012), (u, y + v, z + .002), (u + .100, y + v + .03, z - .012)], .010, pittura("crema", 0))
        else:
            ve = pittura("bosco" if k % 4 == 1 else "oliva", .03, lucido=.6)
            a = curva([(0, -.300), (.090, -.120), (.100, .060), (0, .330), (-.100, .060), (-.090, -.120)])
            z = pannello(gi(spostata(a, u, y, -12)), ve, .040, .050, smusso=.016)
            tubo([(q[0], q[1], z + .001) for q in spostata([(0, -.260), (0, .280)], u, y, -12)], .006, pittura("salvia", 0), morbido=False)
    targa(0, -.400, 2.700, .720, "cacao", "ocra", (("Le Foglie", SANCREEK, .090, 1.80, .290, "crema"), ("bombette · carne alla brace", SANCREEK, -.215, 1.90, .125, "giallo")), legno=True)


@insegna("copertino_brillo")
def f():
    """Barbiere: la testa pelata lucidata a specchio: brilla che si vede dalla provinciale."""
    strada((3.2, 1.85))
    x = -.920
    pe = pittura("salmone", .0, lucido=1.)
    for s in (-1, 1):
        pannello(ovale(.090, .140, 26), pe, .080, .020, x=x + s * .430, y=-.060, smusso=.034)
    z = pannello(gi(curva([(x - .420, .100), (x - .300, .480), (x, .600), (x + .300, .480), (x + .420, .100), (x + .360, -.360), (x + .160, -.640), (x - .160, -.640), (x - .360, -.360)])), pe, .130, .024, smusso=.056)
    ba = pittura("marrone", .03, lucido=.3)
    pannello(gi(curva([(x - .400, -.080), (x - .300, -.240), (x - .140, -.200), (x, -.170), (x + .140, -.200), (x + .300, -.240), (x + .400, -.080), (x + .380, -.460), (x + .180, -.780), (x, -.840), (x - .180, -.780), (x - .380, -.460)], True, 6)), ba, .050, z - .030, smusso=.022)
    pannello(gi(curva([(x - .120, -.340), (x, -.370), (x + .120, -.340), (x, -.440)])), pittura("carminio", 0), .016, z + .016, smusso=.006)
    occhi(x, .070, .150, .056, z, (0, .010))
    for s in (-1, 1):
        segno([(x + s * .080, .170), (x + s * .160, .200), (x + s * .230, .170)], .030, pittura("marrone", 0), z)
    for u, v, q in ((-.140, .390, .190), (.420, .700, .140), (-.460, .660, .100)):
        pannello(gi([(x + u + (q if k % 2 == 0 else q * .22) * math.cos(math.pi * k / 4), v + (q if k % 2 == 0 else q * .22) * math.sin(math.pi * k / 4)) for k in range(8)]), pittura("bianco" if u == -.140 else "giallo", 0, lucido=.9), .010, (z if u == -.140 else .012), smusso=.002)
    targa(.640, -.040, 1.540, .880, "verde", "giallo", (("Brillo", SHRIK, .110, 1.14, .310, "crema"), ("barba · capelli", SHRIK, -.235, 1.10, .130, "giallo")))


@insegna("copertino_principe_led")
def f():
    """Illuminazione: il principe: una lampadina con la corona, il mantello e lo sguardo acceso."""
    strada((3.2, 1.9))
    x = -.920
    ma = stoffa("bordeaux")
    pannello(gi(raccorda([(x, -.230), (x + .240, -.230), (x + .520, -.850), (x - .520, -.850), (x - .240, -.230)], .05)), ma, .050, .014, smusso=.022)
    for u in (-.330, -.190, .190, .330):
        tubo([(x + u * .6, -.330, .062), (x + u * 1.25, -.800, .062)], .010, pittura("bordeaux", 0), morbido=False)
    pannello(rett(1.020, .070, .03), pittura("crema", 0), .060, .016, x=x, y=-.840, smusso=.026)
    (pannello(gi(curva([(x - .160, -.260), (x - .220, -.060), (x - .400, .140), (x - .380, .440), (x, .600), (x + .380, .440), (x + .400, .140), (x + .220, -.060), (x + .160, -.260)])), pittura("giallo", 0, lucido=1.), .110, .030, smusso=.050))
    z = .140
    occhi(x, .220, .150, .058, z, (0, 0))
    segno([(x - .120, .070), (x, .020), (x + .120, .070)], .026, pittura("marrone", 0), z)
    ac = metallo("acciaio", .15, .1, .1)
    for k in range(4):
        pannello(spostata(rett(.340 - .020 * k, .070, .03), x, -.300 - .075 * k, 4), ac, .120, .030 + .001 * k, smusso=.030)
    pannello(rett(.140, .070, .02), plastica("nero", .05, .6), .090, .034, x=x, y=-.610, smusso=.026)
    o = metallo("oro", .1, .1, .1)
    pannello(gi([(x - .270, .520), (x + .270, .520), (x + .320, .800), (x + .150, .660), (x, .850), (x - .150, .660), (x - .320, .800)]), o, .070, .090, smusso=.022)
    for u, v, c in ((-.300, .800, "carminio"), (0, .850, "verde"), (.300, .800, "azzurro")):
        pannello(poligono(20, .034), pittura(c, 0, lucido=1.), .050, .096, x=x + u, y=v, smusso=.015)
    targa(.640, -.080, 1.540, .900, "marrone", "ocra", (("Principe Led", YESEVA, .120, 1.34, .220, "crema"), ("lampadari · lampade", YESEVA, -.225, 1.24, .125, "giallo")))


@insegna("copertino_901")
def f():
    """Caffè: il novecentouno: lo zero in mezzo è la tazzina vista da sopra, piena."""
    strada((3.2, 1.65))
    bo = pittura("bordeaux", .04, lucido=.8)
    for t, u in (("9", -.940), ("1", .880)):
        piatta(t, ALFA, u, .230, .014, None, .980, bo)
    bi = pittura("bianco", .02, lucido=.9)
    pannello(ovale(.480, .500, 60), bi, .040, .012, x=0, y=.230, smusso=.018)
    sagomato([spostata(rett(.220, .110, .04), .400, .350, 30)], .060, bi, .050, .018)
    sagomato([spostata(ovale(.350, .370, 60), 0, .230), spostata(ovale(.300, .320, 60), 0, .230)[::-1]], .100, bi, .050, .018)
    zc = pannello(ovale(.302, .322, 60), pittura("cacao", 0, lucido=1.), .070, .050, x=0, y=.230, smusso=.002)
    for k in range(3):
        sagomato([gi(riga([(.200 * math.cos(math.radians(g)) * (1 - .22 * k), .230 + .220 * math.sin(math.radians(g)) * (1 - .22 * k)) for g in range(40 + 110 * k, 220 + 110 * k, 12)], .020))], .002, pittura("ocra", 0), zc, .0005)
    targa(0, -.560, 2.500, .380, "bordeaux", "rosa", (("caffè · cornetti · pasticciotti", OSWALD, 0, 2.120, .170, "crema"),))


@insegna("copertino_nevica_collection")
def f():
    """Abbigliamento: la palla di vetro con la neve, e dentro il vestito della festa."""
    strada((3.2, 1.85))
    x = -.920
    pannello(gi([(x - .440, -.560), (x + .440, -.560), (x + .500, -.820), (x - .500, -.820)]), vero("lacquered_cherry_wood", .5, tinge=(.46, .22, .10), lucido=.6), .150, .012, smusso=.036)
    z = pannello(poligono(80, .640), liscio((.84, .92, .96), .04, 1., 0), .070, .012, x=x, y=.100, smusso=.020)
    q = spostata(poligono(80, .590), x, .100)
    zc = pannello(q, pittura("azzurro", 0, lucido=.9), .004, z, smusso=.001)
    ritaglia([gi([(x - .7, -.6), (x + .7, -.6)] + [(x + .7 - 1.4 * k / 30, -.250 + .030 * math.sin(k * .7)) for k in range(31)])], q, pittura("bianco", 0, lucido=.2), zc, .006, .002)
    ab = pittura("carminio", 0, lucido=.3)
    pannello(gi([(x - .110, .290), (x, .260), (x + .110, .290), (x + .120, .220), (x + .080, .090), (x + .300, -.260), (x - .300, -.260), (x - .080, .090), (x - .120, .220)]), ab, .034, zc + .004, smusso=.013)
    for s in (-1, 1):
        tubo([(x + s * .090, .280, zc + .020), (x + s * .070, .420, zc + .020)], .011, ab, morbido=False)
    pannello(rett(.180, .034, .01), pittura("giallo", 0), .012, zc + .034, x=x, y=.090, smusso=.004)
    r = random.Random(21)
    for k in range(34):
        g, d = r.uniform(0, 360), .55 * math.sqrt(r.uniform(.02, 1))
        u, v = d * math.cos(math.radians(g)), d * math.sin(math.radians(g))
        if v < -.28 or (abs(u) < .32 and v < .32):
            continue
        sagomato([poligono(12, r.uniform(.012, .026))], .008, pittura("bianco", 0), zc, .002, x + u, .100 + v)
    sagomato([gi(riga([(x - .470 * math.cos(math.radians(g)), .100 + .470 * math.sin(math.radians(g))) for g in range(20, 66, 6)], .034))], .002, pittura("bianco", 0, lucido=1.), zc + .010, .0005)
    targa(.680, -.040, 1.460, .880, "crema", "marrone", (("Nevica", PLAYBALL, .240, None, .260, "carminio"), ("Collection", YESEVA, -.030, 1.12, .170, "marrone"), ("moda · accessori", YESEVA, -.300, 1.10, .115, "marrone")))


@insegna("copertino_mirulli")
def f():
    """Panificio: il mattarello della nonna, infarinato, col nome scritto per il lungo."""
    strada((3.2, 1.55))
    le = vero("oak_veneer_01", .7, tinge=(.86, .66, .42), luce=1.15)
    for s in (-1, 1):
        pannello(gi([(s * 1.060, .160 - .05), (s * 1.060, .240 + .05), (s * 1.400, .255), (s * 1.400, .145)]), vero("lacquered_cherry_wood", .5, tinge=(.50, .22, .10), lucido=.6), .100, .040, smusso=.040)
    z = pannello(rett(2.200, .620, .10), le, .160, .012, y=.200, smusso=.070)
    for s in (-1, 1):
        pannello(rett(.030, .600, .01), pittura("marrone", 0), .004, z - .003, x=s * .960, y=.200, smusso=.001)
    piatta("Mirulli", LOBSTER, 0, .220, z, 1.460, .380, pittura("blu", .04))
    pa = pittura("panna", .0, lucido=.05)
    r = random.Random(8)
    zp = pannello(gi(curva([(-1.300, -.420), (-1.000, -.180), (-.400, -.120), (.300, -.140), (.900, -.100), (1.300, -.380), (1.140, -.660), (.400, -.700), (-.500, -.680), (-1.180, -.680)])), granuloso((.96, .88, .72), (.90, .80, .62), 8, .004, .8), .046, .012, smusso=.022)
    piatta("pane · friselle · pizzi", LOBSTER, 0, -.420, zp, 1.800, .180, pittura("marrone", .02))
    for k in range(20):
        sagomato([poligono(8, r.uniform(.008, .020))], .004, pa, .012, .001, r.choice((-1, 1)) * r.uniform(1.18, 1.44), r.uniform(-.700, -.020))


@insegna("copertino_l_orto_di_clarissa")
def f():
    """Ristorante: l'orto visto di taglio: sopra i ciuffi, sotto terra carote, ravanelli e cipolle."""
    strada((3.2, 1.85))
    te = granuloso((.34, .20, .11), (.22, .12, .06), 9, .006, .9)
    z = pannello(rett(2.860, 1.240, .03), te, .060, .012, y=-.240, smusso=.022)
    pannello(gi([(-1.440, .300)] + [(-1.440 + 2.880 * k / 60, .400 + .024 * (k % 2)) for k in range(61)] + [(1.440, .300)]), pittura("verde", .03, lucido=.2), .090, .014, smusso=.012)
    for u, t in ((-1.200, "c"), (-.900, "r"), (-.600, "c"), (.600, "r"), (.900, "c"), (1.200, "b")):
        for g in (-34, -12, 12, 34):
            pannello(gi(spostata(curva([(0, 0), (.040, .140), (.020, .330), (-.020, .330), (-.040, .140)]), u, .400, g)), pittura("bosco" if g % 24 else "verde", .03, lucido=.4), .024, .104 + .001 * (g + 34) / 11, smusso=.009)
        if t == "c":
            a, c = curva([(-.090, .260), (.090, .260), (.070, .040), (.0, -.300), (-.070, .040)]), "arancio"
        elif t == "r":
            a, c = curva([(-.060, .230), (.060, .230), (.130, .080), (.040, -.060), (0, -.200), (-.040, -.060), (-.130, .080)]), "fucsia"
        else:
            a, c = curva([(-.040, .250), (.040, .250), (.140, .080), (.080, -.070), (-.080, -.070), (-.140, .080)]), "panna"
        zz = pannello(gi([(u + p, v) for p, v in a]), pittura(c, .04, lucido=.6), .060, z - .010, smusso=.026)
        if t == "c":
            for v in (.170, .060):
                segno([(u - .050, v), (u + .010, v - .008)], .010, pittura("mattone", 0), zz - .002, .002)
    zt = pannello(rett(.940, .560, .02), vero("wood_table_worn", 1., tinge=(.84, .64, .40), luce=1.5), .050, z, x=0, y=.020, smusso=.014)
    piatta("L'Orto", LECKERLI, 0, .140, zt, None, .230, pittura("giallo", .02))
    piatta("di Clarissa", LECKERLI, 0, -.120, zt, .840, .180, pittura("crema", .02))
    piatta("cucina salentina", LECKERLI, 0, -.600, z, 1.760, .190, pittura("crema", 0))


@insegna("copertino_il_lume_del_greco")
def f():
    """Ristorante: la lucerna dei Greci, accesa, con la greca che le gira intorno."""
    strada((3.2, 1.9))
    te = pittura("terracotta", .06, lucido=.3)
    sagomato([spostata(ovale(.200, .170, 36), -.800, .420), spostata(ovale(.120, .100, 36), -.800, .420)[::-1]], .060, te, .030, .018)
    z = pannello(gi(curva([(-.660, .520), (-.300, .640), (.200, .620), (.520, .520), (.880, .580), (1.000, .500), (.900, .380), (.560, .260), (.300, .140), (-.300, .140), (-.620, .300)])), te, .130, .014, smusso=.050)
    pannello(rett(.560, .070, .02), te, .140, .014, x=0, y=.120, smusso=.030)
    pannello(ovale(.120, .040, 24), te, .100, .060, x=-.050, y=.660, smusso=.030)
    LUCI.append(pannello(goccia(0, 0, .250, .130, 90), acceso((1., .44, .08), 1.1), .050, .050, x=.950, y=.655, smusso=.022))
    LUCI.append(pannello(goccia(0, 0, .130, .066, 90), acceso((1., .86, .42), 1.2), .016, .098, x=.950, y=.625, smusso=.007))
    ne = pittura("nero", 0)
    for k in range(7):
        u = -.400 + .125 * k
        tubo([(u - .040, .300, z + .002), (u - .040, .440, z + .002), (u + .050, .440, z + .002), (u + .050, .350, z + .002), (u + .005, .350, z + .002), (u + .005, .395, z + .002)], .008, ne, morbido=False)
    targa(0, -.380, 2.840, .760, "carminio", "ocra", (("Il Lume del Greco", CINZEL, .100, 2.440, .230, "crema"), ("ciceri e tria · orecchiette", CINZEL, -.225, 1.940, .120, "giallo")), z=.030)


@insegna("copertino_io_e_nonna")
def f():
    """Abbigliamento: il maglione grande e quello piccolo, che si danno la manica."""
    strada((3.2, 1.8))
    def maglia(x, y, q, c, c2, s, d=0):
        m = lambda p: gi([(x + s * u * q, y + v * q) for u, v in p])
        ma = stoffa(c)
        pannello(m([(-.300, .380), (-.420, .260), (-.560, -.260), (-.420, -.300), (-.300, .060)]), ma, .060, .016 + d, smusso=.024)
        pannello(m([(.300, .380), (.420, .260), (.640, -.080), (.560, -.200), (.300, .060)]), ma, .060, .018 + d, smusso=.024)
        z = pannello(m([(-.300, .400), (-.120, .420), (0, .340), (.120, .420), (.300, .400), (.320, -.440), (-.320, -.440)]), ma, .080, .020 + d, smusso=.030)
        for v in (-.100, -.200):
            sagomato([m([(-.290, v), (.290, v), (.290, v + .050), (-.290, v + .050)])], .003, pittura(c2, 0), z, .0008)
        pannello(m([(-.330, -.400), (.330, -.400), (.330, -.480), (-.330, -.480)]), pittura(c2, 0), .090, .020 + d, smusso=.020)
        return z
    z = maglia(-.880, .060, 1.10, "viola", "lilla", 1)
    for s in (-1, 1):
        sagomato([spostata(poligono(34, .120), -.880 + s * .130, .260), spostata(poligono(34, .094), -.880 + s * .130, .260)[::-1]], .016, metallo("oro", .1, .1, .1), z + .002, .006)
        sagomato([poligono(18, .030)], .004, pittura("nero", 0), z + .001, .001, -.880 + s * .130, .250)
    segno([(-.980, .070), (-.880, .030), (-.780, .070)], .024, pittura("crema", 0), z)
    z = maglia(.0, -.240, .76, "giallo", "arancio", -1, .040)
    occhi(0, -.080, .090, .044, z, (-.010, .010))
    segno([(-.080, -.190), (0, -.230), (.080, -.190)], .022, pittura("carminio", 0), z)
    targa(.920, .260, 1.060, .900, "nero", "crema", (("Io e", OLEO, .240, None, .190, "crema"), ("Nonna", OLEO, .0, .84, .230, "giallo"), ("moda donna · uomo", OSWALD, -.290, .88, .110, "crema")))


@insegna("copertino_al_cannetto")
def f():
    """Trattoria: nel canneto c'è un airone che aspetta, con la forchetta infilata fra le canne."""
    strada((3.2, 1.85))
    x = -.920
    ve = [pittura("bosco", .04, lucido=.4), pittura("oliva", .04, lucido=.4)]
    for k, (u, h) in enumerate(((-.460, .700), (-.330, .840), (-.200, .640), (.330, .760), (.460, .600))):
        tubo([(x + u, -.780, .030), (x + u + .02, h, .030)], .014, ve[k % 2], morbido=False)
        pannello(rett(.072, .280, .034), pittura("marrone", .03, lucido=.1), .070, .020, x=x + u + .018, y=h - .120, smusso=.030)
        pannello(gi(curva([(x + u - .020, -.760), (x + u + .020, -.760), (x + u + .130 * (1 if k % 2 else -1), h - .500)], True, 5)), ve[1 - k % 2], .020, .014 + .001 * k, smusso=.007)
    bi = pittura("bianco", .02, lucido=.4)
    for u, p in ((-.020, 0), (.060, 1)):
        tubo([(x + u, -.300, .050), (x + u + .03 * p, -.540, .050), (x + u, -.780, .050)], .014, pittura("ocra", 0), morbido=False)
    pannello(gi(curva([(x + .220, -.020), (x + .080, .060), (x - .120, -.060), (x - .260, -.360), (x + .020, -.340), (x + .200, -.200)])), bi, .100, .050, smusso=.040)
    tubo([(x + .140, -.040, .100), (x + .220, .140, .100), (x + .080, .260, .100), (x + .060, .420, .100), (x + .120, .500, .100)], .042, bi)
    z = pannello(ovale(.090, .070, 26), bi, .080, .070, x=x + .130, y=.520, smusso=.032)
    pannello(gi([(x + .190, .555), (x + .190, .490), (x + .500, .470)]), pittura("arancio", 0), .034, .090, smusso=.012)
    sagomato([poligono(14, .018)], .004, pittura("nero", 0), z, .001, x + .140, .535)
    pannello(gi([(x + .060, .560), (x - .120, .500), (x - .100, .530)]), pittura("nero", 0), .020, .090, smusso=.004)
    o = [(x - .620 + 1.240 * k / 30, -.700 + .020 * math.sin(k * .9)) for k in range(31)]
    pannello(gi(o + [(x + .620, -.840), (x - .620, -.840)]), pittura("azzurro", .02, lucido=.9), .100, .014, smusso=.020)
    targa(.680, -.040, 1.460, .900, "verde", "crema", (("Al Cannetto", BERK, .120, 1.260, .230, "crema"), ("ciceri e tria", OSWALD, -.130, None, .115, "giallo"), ("orecchiette", OSWALD, -.300, None, .115, "giallo")), legno=True)


@insegna("copertino_concept_brigandi_lounge_bar")
def f():
    """Caffè: la tazzina brigante: cappellaccio a punta coi nastri e fazzoletto sul muso."""
    strada((3.2, 1.9))
    x = -.920
    bi = pittura("bianco", .03, lucido=.9)
    pannello(spostata(ovale(.540, .070, 44), x, -.800), bi, .100, .012, smusso=.030)
    sagomato([spostata(ovale(.190, .200, 34), x + .440, -.330), spostata(ovale(.110, .120, 34), x + .430, -.330)[::-1]], .050, bi, .030, .018)
    z = pannello(gi(curva([(x - .420, .060), (x + .420, .060), (x + .400, -.280), (x + .200, -.700), (x - .200, -.700), (x - .400, -.280)])), bi, .130, .020, smusso=.050)
    occhi(x, -.090, .150, .060, z, (.012, 0))
    for s in (-1, 1):
        segno([(x + s * .050, .010), (x + s * .240, .070)], .034, pittura("nero", 0), z)
    fa = pannello(gi(curva([(x - .410, -.220), (x, -.190), (x + .410, -.220), (x + .280, -.480), (x, -.740), (x - .280, -.480)])), stoffa("carminio"), .030, z - .004, smusso=.012)
    for u, v in ((-.230, -.300), (-.080, -.290), (.080, -.290), (.230, -.300), (-.150, -.410), (0, -.410), (.150, -.410), (-.070, -.530), (.070, -.530)):
        sagomato([poligono(14, .020)], .003, pittura("bianco", 0), fa, .001, x + u, v)
    ne = pittura("cacao", .05, lucido=.2)
    pannello(gi(curva([(x - .260, .200), (x - .150, .560), (x - .060, .860), (x + .060, .860), (x + .150, .560), (x + .260, .200)])), ne, .120, .040, smusso=.050)
    pannello(spostata(ovale(.580, .110, 50), x, .170, 3), ne, .160, .030, smusso=.050)
    for k, (c, y) in enumerate((("carminio", .320), ("giallo", .400), ("verde", .480))):
        w = .245 - .038 * k
        pannello(gi([(x - w, y - .028), (x + w, y - .028), (x + w * .94, y + .028), (x - w * .94, y + .028)]), stoffa(c), .130, .042, smusso=.018)
        tubo([(x + w, y, .120), (x + .400 + .04 * k, y - .05, .120), (x + .480 - .02 * k, y - .180, .130)], .016, pittura(c, 0))
    targa(.680, -.060, 1.460, .920, "marrone", "ocra", (("Briganti", SANCREEK, .240, 1.140, .250, "crema"), ("Lounge Bar", SANCREEK, -.030, 1.000, .160, "giallo"), ("caffè · cornetti · pasticciotti", OSWALD, -.310, 1.24, .110, "crema")), legno=True)


@insegna("copertino_san_sebastien")
def f():
    """Enoteca: la bottiglia martire, trafitta dai cavatappi, con l'aureola e il conto pagato."""
    strada((3.2, 1.9))
    x = -.900
    ve = liscio((.10, .24, .13), .04, 1., 0)
    b = gi(raccorda([(x, .720), (x + .090, .720), (x + .100, .340), (x + .270, .120), (x + .270, -.820), (x - .270, -.820), (x - .270, .120), (x - .100, .340), (x - .090, .720)], .05))
    ac = metallo("acciaio", .1, .08, .08)
    le = vero("lacquered_cherry_wood", .5, tinge=(.56, .26, .12), lucido=.5)
    for X, Y, s, g in ((-.250, .020, -1, 20), (.250, .060, 1, 24), (-.260, -.560, -1, -16), (.260, -.520, 1, -14)):
        c, d = math.cos(math.radians(g)), math.sin(math.radians(g))
        P = lambda l, e: (x + X + s * l * c, Y + l * d + e)
        tubo([(*P(.02 * k, .022 * math.sin(k * 1.35)), .080 + .022 * math.cos(k * 1.35)) for k in range(0, 14)], .010, ac)
        tubo([(*P(.250, 0), .080), (*P(.330, 0), .080)], .012, ac, morbido=False)
        q = P(.340, 0)
        pannello(spostata(rett(.060, .220, .028), q[0], q[1], s * g), le, .070, .050, smusso=.026)
    z = pannello(b, ve, .140, .020, smusso=.050)
    pannello(rett(.210, .190, .02), pittura("bordeaux", 0, lucido=.8), .144, .020, x=x, y=.640, smusso=.036)
    ze = pannello(rett(.460, .420, .01), pittura("crema", .05), .004, z, x=x, y=-.320, smusso=.001)
    for s in (-1, 1):
        sagomato([poligono(18, .030)], .003, pittura("nero", 0), ze, .0005, x + s * .090, -.260)
    segno([(x - .080, -.420), (x, -.380), (x + .080, -.420)], .022, pittura("nero", 0), ze)
    sagomato([spostata(ovale(.240, .050, 44), x, .850), spostata(ovale(.212, .028, 44), x, .850)[::-1]], .024, metallo("oro", .1, .1, .1), .050, .006)
    targa(.720, -.060, 1.380, .900, "bordeaux", "rosa", (("San", PLAYBALL, .260, None, .190, "rosa"), ("Sebastièn", PLAYBALL, .0, 1.160, .240, "crema"), ("negroamaro · primitivo", YESEVA, -.300, 1.160, .105, "rosa")))


@insegna("copertino_giardino")
def f():
    """Bar: lo steccato del giardino, coi fiori che passano in mezzo: il nome è sulle assi."""
    strada((3.2, 1.2))
    le = pittura("bianco", .08, lucido=.3)
    for y in (-.300, .190):
        pannello(rett(2.860, .080, .01), le, .030, .012, y=y, smusso=.012)
    for k in range(13):
        u = -1.350 + .225 * k
        pannello(gi([(u - .090, -.500), (u + .090, -.500), (u + .090, .330), (u, .430), (u - .090, .330)]), le, .034, .040, smusso=.012)
    z = .074
    cc = ("carminio", "giallo", "fucsia", "arancio", "viola", "giallo", "carminio", "fucsia")
    for k, (u, v) in enumerate(((-1.230, .270), (-1.020, .350), (-.800, .270), (-1.240, -.360), (.800, .270), (1.020, .350), (1.230, .270), (1.240, -.360))):
        for g in (30, 150):
            pannello(gi(spostata(curva([(.050, 0), (.130, .040), (.200, 0), (.130, -.040)]), u, v, g + 20 * k)), pittura("verde", 0), .016, z + .0004 * k, smusso=.006)
        for j in range(6):
            pannello(spostata(ovale(.050, .034, 14), u + .054 * math.cos(math.pi * j / 3), v + .054 * math.sin(math.pi * j / 3), 60 * j), pittura(cc[k], 0), .020, z + .012 + .0005 * j, smusso=.008)
        pannello(poligono(14, .028), pittura("ocra" if cc[k] != "giallo" else "marrone", 0), .018, z + .024, x=u, y=v, smusso=.007)
    zt = pannello(rett(2.000, .600, .03), pittura("blu", .05, lucido=.6), .034, z + .002, y=-.060, filo=pittura("bianco", 0), dentro=.030, spesso=.014, smusso=.010)
    piatta("Giardino", LECKERLI, 0, .030, zt, 1.400, .280, pittura("crema", 0))
    piatta("caffè · cornetti · pasticciotti", OSWALD, 0, -.240, zt, 1.560, .110, pittura("giallo", 0))


@insegna("copertino_la_antica_locanda")
def f():
    """Ristorante: la chiave della camera: al posto dei denti ha una forchetta."""
    strada((3.2, 1.8))
    ot = metallo("ottone", .25, .15, .1)
    y = .420
    sagomato([spostata(poligono(50, .290), -1.060, y), spostata(poligono(50, .190), -1.060, y)[::-1]], .070, ot, .020, .026)
    for g in (90, 180, 270):
        pannello(poligono(26, .070), ot, .060, .024, x=-1.060 + .330 * math.cos(math.radians(g)), y=y + .330 * math.sin(math.radians(g)) * .98, smusso=.026)
    tubo([(-.780, y, .056), (1.240, y, .056)], .046, ot, morbido=False)
    for u in (-.700, -.600, 1.240):
        pannello(rett(.056, .170, .02), ot, .090, .014, x=u, y=y, smusso=.024)
    pannello(rett(.440, .110, .03), ot, .050, .032, x=.960, y=y - .100, smusso=.020)
    for k in range(4):
        pannello(rett(.052, .260, .022), ot, .046, .034, x=.780 + .120 * k, y=y - .260, smusso=.018)
    tubo([(-1.060, y - .190, .070), (-1.030, .100, .080), (-.900, .050, .090)], .012, corda_())
    targa(0, -.370, 2.780, .760, "bordeaux", "ocra", (("L'Antica Locanda", BERK, .100, 2.260, .260, "crema"), ("cucina salentina", OSWALD, -.220, 1.300, .140, "giallo")), legno=True)


@insegna("copertino_la_sbiadita")
def f():
    """Lavanderia: la stessa maglietta dopo ogni lavaggio: alla quinta non c'è quasi più."""
    strada((3.2, 1.7))
    tubo([(-1.480, .720, .040), (-.700, .660, .040), (0, .650, .040), (.700, .660, .040), (1.480, .720, .040)], .010, corda_())
    for k, c in enumerate(((.20, .07, .42), (.38, .24, .58), (.56, .46, .72), (.75, .68, .84), (.93, .91, .95))):
        x = -1.160 + .580 * k
        m = liscio(c, .9, .0, .0)
        z = pannello(gi([(x - .130, .660), (x - .060, .620), (x + .060, .620), (x + .130, .660), (x + .270, .540), (x + .200, .420), (x + .150, .460), (x + .150, .080), (x - .150, .080), (x - .150, .460), (x - .200, .420), (x - .270, .540)]), m, .034, .030, smusso=.013)
        for s in (-1, 1):
            pannello(rett(.030, .110, .008), vero("oak_veneer_01", .4, tinge=(.80, .58, .34)), .060, .026, x=x + s * .110, y=.680, smusso=.008)
        if k < 4:
            for s in (-1, 1):
                sagomato([poligono(14, .018)], .002, pittura("bianco", 0), z, .0005, x + s * .050, .370)
            e = (.050, .020, -.010, -.040)[k]
            segno([(x - .060, .260 + e * .5), (x, .260 - e * .5), (x + .060, .260 + e * .5)], .016, pittura("bianco", 0), z, .002)
    targa(0, -.400, 2.840, .720, "viola", "lilla", (("lavaggio · stiro", SANSITA, -.215, 1.300, .130, "giallo"),))
    for k, (t, u) in enumerate((('L', -0.992), ('A', -0.787), ('S', -0.481), ('B', -0.27), ('I', -0.076), ('A', 0.128), ('D', 0.363), ('I', 0.561), ('T', 0.739), ('A', 0.955))):
        q = k / 9
        c = tuple(a + (b - a) * q for a, b in zip((1., .96, .86), (.40, .30, .58)))
        piatta(t, LILITA, u, -.300, .0465, None, .235, liscio(c, .5, .2, 0))


@insegna("copertino_taremi")
def f():
    """Abbigliamento: due remi incrociati, e la maglia da marinaio appesa ad asciugare."""
    strada((3.2, 1.9))
    x = -.900
    le = vero("oak_veneer_01", .6, tinge=(.76, .52, .28), luce=1.1)
    for s, z0 in ((1, .020), (-1, .056)):
        g = s * 38
        m = lambda p: gi(spostata(p, x, .0, g))
        pannello(m(rett(.064, 1.500, .02)), le, .036, z0, smusso=.016)
        pannello(m(curva([(-.050, -.420), (.050, -.420), (.110, -.700), (.100, -1.000), (-.100, -1.000), (-.110, -.700)])), le, .034, z0 + .001, smusso=.014)
        pannello(m(curva([(-.100, -.850), (.100, -.850), (.096, -.996), (-.096, -.996)])), pittura("carminio", .03), .037, z0 + .0012, smusso=.014)
        pannello(m(spostata(rett(.190, .060, .024), 0, .780)), le, .044, z0, smusso=.020)
    q = gi([(x - .190, .480), (x - .090, .420), (x + .090, .420), (x + .190, .480), (x + .440, .280), (x + .340, .120), (x + .240, .180), (x + .240, -.380), (x - .240, -.380), (x - .240, .180), (x - .340, .120), (x - .440, .280)])
    z = pannello(q, stoffa("bianco"), .050, .100, smusso=.018)
    ritaglia([spostata(rett(1.0, .050, .001), x, .300 - .110 * k) for k in range(6)], largo_(q, -.018), pittura("blu", 0, lucido=.1), z, .002, 0)
    figura_("anchor", x, -.050, z + .002, .190, pittura("carminio", 0), d=.008)
    targa(.700, -.060, 1.440, .880, "bordeaux", "crema", (("Taremì", SHRIK, .110, 1.140, .290, "crema"), ("abiti · maglie · jeans", OSWALD, -.230, 1.200, .125, "giallo")))


@insegna("copertino_la_golosona")
def f():
    """Pasticceria: la bocca spalancata sul pasticciotto: la Golosona non parla, mastica."""
    strada((3.2, 1.75))
    la = pittura("carminio", .02, lucido=1.)
    b = gi(curva([(-1.400, .060), (-.900, .520), (-.360, .760), (0, .640), (.360, .760), (.900, .520), (1.400, .060), (.800, -.560), (0, -.800), (-.800, -.560)], True, 8))
    d = gi(curva([(-1.120, .060), (-.640, .380), (0, .440), (.640, .380), (1.120, .060), (.640, -.360), (0, -.540), (-.640, -.360)], True, 8))
    pannello(largo_(d, .020), pittura("bordeaux", 0, lucido=.3), .030, .012, smusso=.002)
    sagomato([b, d[::-1]], .130, la, .014, .050)
    for k in range(8):
        u = -.610 + .1745 * k
        y = .370 - .22 * u * u
        pannello(gi(raccorda([(u - .078, y + .060), (u + .078, y + .060), (u + .070, y - .100), (u - .070, y - .100)], .03)), pittura("bianco", 0, lucido=1.), .050, .042 + .0005 * k, smusso=.018)
    piatta("La Golosona", LOBSTER, 0, .030, .044, 1.620, .290, pittura("crema", 0))
    piatta("pasticciotti · dolci salentini", LOBSTER, 0, -.240, .044, 1.260, .130, pittura("giallo", 0))
    pa = granuloso((.88, .60, .26), (.70, .40, .14), 9, .006, .5)
    z = pannello(spostata(ovale(.300, .200, 44, .85), 1.080, -.420, 18), pa, .140, .060, smusso=.056)
    for u, v, q in ((.850, -.400, .080), (.850, -.520, .070), (.900, -.290, .070)):
        pannello(poligono(24, q), pittura("giallo", 0, lucido=.7), .100, .1025 + .002 * (q * 10), x=u, y=v, smusso=.020)
    for u, v, q in ((.640, -.720, .026), (.780, -.740, .018), (.980, -.760, .022)):
        pannello(poligono(10, q), pa, .024, .012, x=u, y=v, smusso=.008)


@insegna("copertino_scarpette_rosse")
def f():
    """Abbigliamento: le scarpette rosse della favola, col nastro che balla da solo."""
    strada((3.2, 1.9))
    x = -.920
    ro = pittura("rosso", .02, lucido=.9)
    figura_("ballerina-shoes", x, -.040, .030, .880, ro, d=.070)
    tubo([(x + .100, .560, .050), (x + .300, .760, .050), (-.300, .600, .050), (.060, .740, .050), (.500, .620, .050), (.920, .760, .050), (1.300, .660, .050)], .016, ro)
    for u, v, q in ((-.240, .400, .046), (.280, .520, .036), (1.380, .480, .050)):
        pannello(stella(u, v, 5, q, q * .45), pittura("giallo", 0), .010, .012, smusso=.002)
    targa(.680, -.080, 1.460, .940, "crema", "rosso", (("Scarpette", PLAYBALL, .250, 1.140, .230, "rosso"), ("Rosse", PLAYBALL, -.020, None, .240, "rosso"), ("abiti · maglie · jeans", YESEVA, -.310, 1.160, .110, "marrone")))


@insegna("copertino_riro")
def f():
    """Parrucchiere: tre bigodini in fila che rotolano giù per la ciocca: ri, ri, rò."""
    strada((3.2, 1.7))
    ca = pittura("marrone", .03, lucido=.7)
    for k in range(5):
        y = .640 - .050 * k
        tubo([(-1.460, y, .020), (-.700, y + .040, .020), (.100, y - .010, .020), (.800, y + .030, .020), (1.460, y - .030, .020)], .030, ca)
    for k, (x, c) in enumerate(((-.920, "fucsia"), (0, "celeste"), (.920, "giallo"))):
        z = pannello(rett(.700, .400, .08), plastica(c, .1, .8), .150, .030, x=x, y=.400, smusso=.066)
        for i in range(6):
            for j in range(3):
                sagomato([poligono(16, .028)], .002, pittura("notte", 0, lucido=0), z, .0005, x - .250 + .100 * i, .310 + .090 * j)
        for s in (-1, 1):
            pannello(rett(.060, .440, .024), plastica(c, .1, .8), .160, .030, x=x + s * .350, y=.400, smusso=.026)
        tubo([(x - .380, .160, .160), (x, .130, .190), (x + .380, .160, .160)], .012, metallo("acciaio", .1))
    targa(0, -.400, 2.700, .760, "blu", "crema", (("Rirò", LECKERLI, .100, 1.140, .320, "crema"), ("taglio · piega", LECKERLI, -.215, 1.100, .130, "giallo")))


@insegna("copertino_le_buone_maniere")
def f():
    """Tabacchi: il sigaro d'altri tempi: si toglie il cilindro davanti alle signore."""
    strada((3.2, 1.9))
    x = -.920
    si = granuloso((.46, .27, .13), (.34, .18, .08), 12, .005, .7)
    LUCI.append(pannello(ovale(.160, .050, 30), acceso((1., .30, .05), .9), .090, .030, x=x - .040, y=.500, smusso=.030))
    z = pannello(rett(.400, 1.300, .10), si, .140, .020, x=x - .040, y=-.180, smusso=.060)
    zf = pannello(rett(.420, .180, .02), pittura("carminio", .02), .148, .020, x=x - .040, y=-.440, smusso=.050)
    pannello(poligono(30, .070), metallo("oro", .1, .1, .1), .010, zf - .002, x=x - .040, y=-.440, smusso=.003)
    occhi(x - .040, .240, .090, .044, z, (.014, 0))
    for s in (-1, 1):
        pannello(gi([(x - .040 + s * u, v) for u, v in curva([(0, .120), (.070, .140), (.150, .100), (.190, .170), (.200, .080), (.130, .030), (.050, .050), (0, .080)])]), pittura("nero", 0, lucido=.3), .024, z + (.002 if s > 0 else 0), smusso=.009)
        pannello(gi([(x - .040, -.110), (x - .040 + s * .150, -.040), (x - .040 + s * .150, -.180)]), pittura("bianco", 0), .040, z - .010 + (.002 if s > 0 else 0), smusso=.014)
    ne = pittura("nero", .0, lucido=.5)
    tubo([(x + .140, -.160, .080), (x + .400, .060, .080), (x + .420, .300, .090)], .026, ne)
    pannello(poligono(24, .060), pittura("bianco", 0), .070, .070, x=x + .420, y=.330, smusso=.028)
    tubo([(x - .220, -.160, .080), (x - .380, -.320, .080), (x - .200, -.500, .120)], .026, ne)
    m = lambda p: gi(spostata(p, x + .400, .540, -24))
    pannello(m(spostata(rett(.360, .340, .02), 0, .140)), ne, .110, .050, smusso=.034)
    pannello(m(spostata(rett(.364, .070, .01), 0, .020)), stoffa("carminio"), .114, .050, smusso=.020)
    pannello(m(spostata(ovale(.300, .044, 34), 0, -.040)), ne, .130, .048, smusso=.028)
    for k, u in enumerate((-.09, .02)):
        tubo([(x + u - .03, .560, .070), (x + u + .01, .660, .070), (x + u - .06, .760, .070), (x + u - .02, .860, .070)], .016, pittura("bianco", 0))
    targa(.680, -.180, 1.460, .920, "bosco", "ocra", (("Le Buone", YESEVA, .250, 1.000, .200, "crema"), ("Maniere", YESEVA, .010, None, .200, "giallo"), ("sali e tabacchi", YESEVA, -.300, 1.060, .125, "crema")))


@insegna("copertino_la_canna")
def f():
    """Ristorante: la canna da pesca piegata in due: all'amo ha abboccato un'orecchietta gigante."""
    strada((3.2, 1.3))
    ba = vero("oak_veneer_01", .4, tinge=(.80, .58, .28), luce=1.1)
    tubo([(-1.400, -.420, .050), (-1.120, .060, .060), (-.700, .420, .060), (-.100, .560, .060), (.500, .520, .050), (1.000, .340, .040)], .022, ba)
    for u, v, g in ((-1.350, -.330, 62), (-1.270, -.190, 60)):
        pannello(spostata(rett(.260, .080, .03), u, v, g), pittura("cacao", .03), .090, .020, smusso=.032)
    pannello(poligono(34, .100), metallo("acciaio", .1, .08, .08), .080, .060, x=-1.060, y=-.020, smusso=.028)
    tubo([(-1.060, -.020, .150), (-.940, -.090, .150)], .012, metallo("acciaio", .1), morbido=False)
    pannello(poligono(18, .030), pittura("carminio", 0, lucido=.9), .040, .140, x=-.935, y=-.092, smusso=.014)
    tubo([(1.000, .340, .040), (1.140, .180, .040), (1.150, .020, .050)], .006, pittura("grigio", 0))
    tubo([(1.150, .030, .060), (1.150, -.110, .060), (1.090, -.170, .070), (1.030, -.110, .090)], .012, metallo("acciaio", .05))
    or_ = granuloso((.94, .82, .56), (.84, .68, .40), 14, .005, .8)
    sagomato([spostata(ovale(.220, .200, 44), 1.090, -.290), spostata(ovale(.130, .112, 44), 1.075, -.280)[::-1]], .090, or_, .014, .038)
    z = pannello(ovale(.140, .122, 40), granuloso((.86, .72, .46), (.76, .58, .32), 18, .006, .9), .040, .012, x=1.075, y=-.280, smusso=.004)
    targa(-.050, -.090, 1.500, .800, "bordeaux", "crema", (("La Canna", SANSITA, .110, 1.280, .260, "crema"), ("ciceri e tria · orecchiette", OSWALD, -.215, 1.280, .120, "giallo")), z=.090)


@insegna("copertino_il_loggione")
def f():
    """Gioielleria: il loggione del teatro: in prima fila ci sono i gioielli, col binocolo."""
    strada((3.2, 1.9))
    ve = stoffa("carminio")
    for s in (-1, 1):
        for k in range(4):
            u = s * (1.400 - .105 * k)
            pannello(gi(curva([(u - .060, .860), (u + .060, .860), (u + .060 + s * .02 * k, .300), (u + s * .050 * k + .050, -.040), (u + s * .050 * k - .050, -.040), (u - .060, .300)])), ve, .060, .014 + .004 * (k % 2), smusso=.028)
    pannello(rett(2.880, .130, .03), metallo("oro", .2, .1, .1), .110, .012, y=.800, smusso=.030)
    pannello(rett(1.980, .740, .01), pittura("notte", .0, lucido=.2), .010, .012, y=.370, smusso=.002)
    o = metallo("oro", .1, .1, .1)
    for x, c in ((-.640, "celeste"), (0, "carminio"), (.640, "verde")):
        sagomato([spostata(poligono(44, .190), x, .200), spostata(poligono(44, .142), x, .200)[::-1]], .050, o, .030, .018)
        z = pannello(gi([(x - .110, .380), (x + .110, .380), (x + .170, .480), (x + .100, .580), (x - .100, .580), (x - .170, .480)]), pittura(c, 0, lucido=1.), .070, .040, smusso=.026)
        occhi(x, .490, .050, .030, z, (0, 0))
    ne = plastica("nero", .05, .9)
    for s in (-1, 1):
        pannello(poligono(28, .056), ne, .040, .108, x=s * .052, y=.490, smusso=.012)
        pannello(poligono(24, .036), liscio((.60, .80, .90), .04, 1., 0), .004, .148, x=s * .052, y=.490, smusso=.001)
    tubo([(.100, .470, .130), (.180, .380, .120)], .010, ne, morbido=False)
    z = pannello(gi(curva([(-1.420, .080), (0, -.000), (1.420, .080)], False, 10) + curva([(1.380, -.680), (0, -.800), (-1.380, -.680)], False, 10)), pittura("crema", .05, lucido=.5), .150, .016, smusso=.040)
    tubo([(-1.420, .060, .160), (-.700, .010, .176), (0, -.010, .180), (.700, .010, .176), (1.420, .060, .160)], .034, o)
    piatta("Il Loggione", YESEVA, 0, -.280, z, 1.980, .270, pittura("bordeaux", .02))
    piatta("gioielli · orologi", YESEVA, 0, -.600, z, 1.260, .125, pittura("nero", .0))


@insegna("copertino_vista_leone")
def f():
    """Ottica: il leone con gli occhiali da lettura: da lontano vedeva già benissimo."""
    strada((3.2, 1.25))
    x, y = -.980, 0
    for k in range(18):
        g = 20 * k
        pannello(gi(spostata(curva([(.240, .060), (.420, .070), (.540, .0), (.420, -.070), (.240, -.060)]), x, y, g)), pittura("mattone" if k % 2 else "arancio", .03, lucido=.3), .050, .014 + .010 * (k % 2) + .0004 * k, smusso=.022)
    for s in (-1, 1):
        pannello(poligono(26, .090), pittura("ocra", .02), .050, .060, x=x + s * .250, y=y + .260, smusso=.022)
    z = pannello(poligono(54, .340), pittura("ocra", .02, lucido=.4), .100, .050, x=x, y=y, smusso=.046)
    zm = pannello(ovale(.170, .120, 36), pittura("crema", 0), .024, z - .004, x=x, y=y - .150, smusso=.010)
    pannello(gi(curva([(x - .060, y - .070), (x + .060, y - .070), (x, y - .140)])), pittura("cacao", 0), .020, zm, smusso=.007)
    for s in (-1, 1):
        segno([(x, y - .140), (x + s * .050, y - .200), (x + s * .110, y - .180)], .014, pittura("cacao", 0), zm)
        for v in (-.02, .03):
            segno([(x + s * .180, y - .150 + v), (x + s * .340, y - .150 + v * 2.4)], .008, pittura("cacao", 0), z + .010)
        sagomato([ovale(.108, .092, 34)], .003, liscio((.92, .97, .98), .05, 1., 0), z + .002, .001, x + s * .140, y + .070)
        sagomato([poligono(18, .036)], .003, pittura("nero", 0), z + .005, .0005, x + s * .130, y + .066)
        sagomato([spostata(ovale(.136, .116, 34), x + s * .140, y + .070), spostata(ovale(.106, .088, 34), x + s * .140, y + .070)[::-1]], .024, plastica("blu", .05, 1.), z + .006, .009)
    targa(.460, 0, 1.860, .880, "blu", "crema", (("Vista Leone", BOWLBY, .110, 1.600, .210, "crema"), ("occhiali · lenti", OSWALD, -.215, 1.200, .140, "giallo")))


@insegna("copertino_sbuff_store")
def f():
    """Tabacchi: la nuvola di fumo che sbuffa: pure lei ha fatto la fila."""
    strada((3.2, 1.75))
    fu = pittura("bianco", .02, lucido=.2)
    c = [(-1.060, .020, .360), (-.720, .340, .400), (-.240, .440, .400), (.300, .460, .400), (.780, .300, .400), (1.080, -.040, .340), (.700, -.260, .400), (.200, -.330, .420), (-.320, -.320, .420), (-.780, -.240, .400), (0, .060, .560), (-.500, .060, .420), (.520, .060, .420)]
    r0 = []
    for k in range(180):
        g = math.radians(2 * k)
        d = 0
        for u, v, q in c:
            b = u * math.cos(g) + v * math.sin(g)
            e = q * q - (u * u + v * v - b * b)
            if e > 0:
                d = max(d, b + math.sqrt(e))
        r0.append((d * math.cos(g), d * math.sin(g)))
    z = pannello(gi(r0), fu, .100, .012, smusso=.046)
    for s in (-1, 1):
        segno([(-.800 + s * .190, .420), (-.800 + s * .070, .370)], .030, pittura("petrolio", 0), z)
        sagomato([poligono(24, .046)], .004, pittura("petrolio", 0), z, .001, -.800 + s * .130, .290)
    pannello(spostata(poligono(26, .080), -.800, .130), pittura("petrolio", 0), .006, z - .001, smusso=.002)
    for k, (u, v, q) in enumerate(((-1.120, .480, .080), (-1.280, .640, .050))):
        pannello(poligono(30, q), fu, .070, .014, x=u, y=v, smusso=.028)
    piatta("Sbuff", CHANGO, .280, .290, z, 1.320, .300, pittura("petrolio", .0))
    piatta("Store", CHANGO, .360, -.050, z, None, .220, pittura("mattone", .0))
    piatta("tabacchi · giochi · ricariche", OSWALD, 0, -.390, z, 1.700, .135, pittura("petrolio", .0))


@insegna("copertino_buonuomo")
def f():
    """Rosticceria: il buonuomo è un rustico tondo: bombetta, baffi e la mano sul cuore."""
    strada((3.2, 1.85))
    x = -.920
    sf = granuloso((.88, .62, .28), (.72, .42, .14), 8, .007, .5)
    for k in range(22):
        g = 2 * math.pi * k / 22
        pannello(poligono(18, .082), sf, .070, .014 + .0008 * ((k * 5) % 22), x=x + .450 * math.cos(g), y=-.220 + .450 * math.sin(g), smusso=.030)
    z = pannello(poligono(60, .440), sf, .130, .020, x=x, y=-.220, smusso=.052)
    occhi(x, -.120, .150, .058, z, (0, 0))
    for s in (-1, 1):
        pannello(poligono(24, .054), pittura("arancio", 0), .005, z - .001, x=x + s * .260, y=-.250, smusso=.001)
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.260), (.100, -.230), (.210, -.290), (.280, -.220), (.270, -.330), (.120, -.360), (0, -.310)])]), pittura("cacao", 0, lucido=.3), .026, z + (.002 if s > 0 else 0), smusso=.010)
    segno([(x - .080, -.420), (x, -.450), (x + .080, -.420)], .022, pittura("carminio", 0), z)
    ne = pittura("notte", .03, lucido=.4)
    pannello(gi(curva([(x - .260, .260), (x - .230, .560), (x, .680), (x + .230, .560), (x + .260, .260)])), ne, .130, .040, smusso=.054)
    pannello(rett(.530, .080, .01), stoffa("carminio"), .136, .040, x=x, y=.310, smusso=.022)
    pannello(spostata(ovale(.420, .056, 44), x, .240), ne, .160, .036, smusso=.034)
    for s in (-1, 1):
        pannello(gi([(x, -.760), (x + s * .190, -.670), (x + s * .190, -.850)]), stoffa("carminio"), .050, .030 + (.002 if s > 0 else 0), smusso=.018)
    targa(.640, -.060, 1.540, .880, "verde", "crema", (("Buonuomo", LOBSTER, .110, 1.320, .270, "crema"), ("rustici · parmigiana", LOBSTER, -.235, 1.220, .130, "giallo")), legno=True)


@insegna("copertino_gif_animata")
def f():
    """Abbigliamento: tre fotogrammi di una maglietta che balla: poi ricomincia da capo."""
    strada((3.2, 1.75))
    z = pannello(rett(2.880, .900, .03), pittura("nero", .05, lucido=.5), .034, .012, y=.380, smusso=.010)
    for k in range(18):
        for v in (.380 + .395, .380 - .395):
            sagomato([rett(.080, .054, .012)], .002, pittura("crema", 0), z, .0005, -1.360 + .160 * k, v)
    for k, (c, g, a, b) in enumerate((("giallo", -14, 40, -30), ("celeste", 0, 10, 10), ("rosa", 14, -30, 40))):
        x = -.930 + .930 * k
        zq = pannello(rett(.860, .620, .01), pittura(c, 0, lucido=.3), .003, z, x=x, y=.380, smusso=.001)
        m = lambda p: gi(spostata(p, x, .370, g))
        st = stoffa("carminio")
        for s, e in ((-1, a), (1, b)):
            pannello(m(spostata([(0, .060), (.190, .050), (.190, -.050), (0, -.070)] if s > 0 else [(0, .060), (-.190, .050), (-.190, -.050), (0, -.070)], s * .110, .110, s * e * .9)), st, .022, zq + .0005, smusso=.008)
        zz = pannello(m([(-.140, .190), (-.050, .170), (.050, .170), (.140, .190), (.150, -.220), (-.150, -.220)]), st, .030, zq, smusso=.011)
        for s in (-1, 1):
            q = spostata([(s * .050, .060)], x, .370, g)[0]
            sagomato([poligono(16, .022)], .003, pittura("bianco", 0), zz, .0008, *q)
        segno(spostata([(-.060, -.030), (0, -.070), (.060, -.030)], x, .370, g), .018, pittura("bianco", 0), zz, .003)
    targa(0, -.480, 2.840, .700, "notte", "crema", (("Gif Animata", AUDIO, .090, 2.060, .220, "crema"), ("moda · accessori", AUDIO, -.205, 1.440, .115, "giallo")), z=.014)


@insegna("copertino_le_mille_e_due_notti")
def f():
    """Fiori: il tappeto volante fa le consegne: a bordo un vaso di fiori, sopra la luna."""
    strada((3.2, 1.85))
    o = metallo("oro", .1, .1, .1)
    x = -.100
    onda = lambda u: .200 + .050 * math.sin(u * 3.1)
    su = [(-1.160 + 2.320 * k / 40, onda(-1.160 + 2.320 * k / 40) + .070) for k in range(41)]
    gi_ = [(u, v - .140) for u, v in su]
    z = pannello(gi(su + gi_[::-1]), stoffa("carminio"), .100, .030, smusso=.022)
    for k in range(13):
        u = -1.050 + .175 * k
        sagomato([spostata(poligono(4, .046), 0, 0)], .003, pittura("giallo" if k % 2 else "celeste", 0), z, .0008, u, onda(u))
    for s in (-1, 1):
        for k in range(5):
            v = onda(s * 1.160) - .050 + .026 * k
            tubo([(s * 1.150, v, .080), (s * 1.240, v - .020, .070), (s * 1.320, v + .020 * (k - 2), .060)], .009, pittura("giallo", 0))
    pannello(gi(curva([(x - .100, .560), (x + .100, .560), (x + .180, .420), (x + .110, .250), (x - .110, .250), (x - .180, .420)])), pittura("azzurro", .02, lucido=.9), .100, .050, smusso=.042)
    for k, (u, v, c) in enumerate(((-.180, .700, "fucsia"), (0, .780, "giallo"), (.180, .700, "arancio"), (-.080, .640, "bianco"), (.090, .630, "carminio"))):
        for j in range(6):
            pannello(spostata(ovale(.052, .034, 14), x + u + .054 * math.cos(math.pi * j / 3), v + .054 * math.sin(math.pi * j / 3), 60 * j), pittura(c, 0), .020, .070 + .006 * k + .0005 * j, smusso=.008)
        pannello(poligono(14, .028), pittura("ocra" if c != "giallo" else "marrone", 0), .018, .084 + .006 * k, x=x + u, y=v, smusso=.007)
    pannello(gi([(.980 + .190 * math.cos(math.radians(g)), .640 + .190 * math.sin(math.radians(g))) for g in range(50, 311, 10)] + [(1.050 + .156 * math.cos(math.radians(g)), .640 + .156 * math.sin(math.radians(g))) for g in range(290, 69, -10)]), o, .030, .012, smusso=.008)
    for u, v, q in ((-.980, .700, .070), (-.640, .600, .046), (.600, .700, .050), (1.240, .480, .046)):
        pannello(stella(u, v, 5, q, q * .45), pittura("giallo", 0), .010, .012, smusso=.002)
    targa(0, -.440, 2.860, .780, "blu", "ocra", (("Le Mille e Due Notti", BERK, .110, 2.420, .260, "crema"), ("fiori · piante", BERK, -.225, 1.140, .145, "giallo")))


@insegna("copertino_dello_sgabello")
def f():
    """Caffè: lo sgabello da bar che si è preso il posto della tazzina, e non si alza più."""
    strada((3.2, 1.9))
    x = -.960
    le = vero("lacquered_cherry_wood", .6, tinge=(.58, .30, .14), lucido=.5)
    for a, b, z0 in ((-.220, -.420, .030), (.220, .420, .030), (0, .0, .070)):
        pannello(gi([(x + a - .040, -.100), (x + a + .040, -.100), (x + b + .034, -.860), (x + b - .034, -.860)]), le, .060, z0, smusso=.022)
    for y, w in ((-.400, .300), (-.620, .360)):
        pannello(rett(w * 2, .050, .02), le, .040, .050, x=x, y=y, smusso=.016)
    pannello(rett(.860, .130, .06), stoffa("carminio"), .150, .014, x=x, y=-.030, smusso=.056)
    pannello(rett(.800, .050, .02), metallo("ottone", .1, .1, .1), .154, .014, x=x, y=-.110, smusso=.020)
    bi = pittura("bianco", .02, lucido=.9)
    pannello(spostata(ovale(.400, .046, 40), x, .090), bi, .120, .030, smusso=.026)
    sagomato([spostata(ovale(.150, .150, 30), x + .330, .380), spostata(ovale(.086, .088, 30), x + .325, .380)[::-1]], .044, bi, .050, .016)
    z = pannello(gi(curva([(x - .320, .580), (x + .320, .580), (x + .290, .320), (x + .130, .140), (x - .130, .140), (x - .290, .320)])), bi, .130, .034, smusso=.050)
    occhi(x, .420, .110, .050, z, (0, 0))
    segno([(x - .100, .290), (x, .250), (x + .100, .290)], .024, pittura("carminio", 0), z)
    for k, u in enumerate((-.120, .080)):
        tubo([(x + u, .640, .070), (x + u + .04, .710, .070), (x + u - .03, .790, .070), (x + u + .02, .870, .070)], .018, bi)
    targa(.640, -.060, 1.560, .880, "notte", "ocra", (("Dello Sgabello", OLEO, .110, 1.360, .220, "crema"), ("colazioni · centrifugati", OLEO, -.220, 1.300, .125, "giallo")), legno=True)


@insegna("copertino_ravioli_moda")
def f():
    """Abbigliamento: il raviolo in giacca: colletto, bottoni, cravatta di basilico e gruccia."""
    strada((3.2, 1.85))
    x = -.920
    tubo([(x, .480, .060), (x, .620, .060), (x + .080, .690, .060), (x + .070, .800, .060), (x - .020, .840, .060), (x - .090, .780, .060)], .020, metallo("acciaio", .1, .1, .1))
    pa = granuloso((.96, .84, .54), (.86, .70, .38), 12, .005, .7)
    o = []
    n = 9
    for a, b in (((-.5, -.5), (.5, -.5)), ((.5, -.5), (.5, .5)), ((.5, .5), (-.5, .5)), ((-.5, .5), (-.5, -.5))):
        nx, ny = (b[1] - a[1]), -(b[0] - a[0])
        for k in range(n * 2):
            t = k / (n * 2)
            e = .034 * (k % 2)
            o.append((x + 1.080 * (a[0] + (b[0] - a[0]) * t + nx * e), -.110 + 1.080 * (a[1] + (b[1] - a[1]) * t + ny * e)))
    pannello(gi(o), pa, .050, .012, smusso=.014)
    z = pannello(rett(.800, .800, .16), pa, .120, .030, x=x, y=-.110, smusso=.070)
    for s in (-1, 1):
        pannello(gi([(x + s * .030, .270), (x + s * .250, .270), (x + s * .300, .100), (x + s * .030, -.130)]), pittura("carminio", 0, lucido=.3), .020, z - .004, smusso=.007)
    pannello(gi([(x - .060, .250), (x + .060, .250), (x + .030, .170), (x + .070, -.200), (x, -.290), (x - .070, -.200), (x - .030, .170)]), pittura("bosco", 0, lucido=.4), .024, z + .012, smusso=.008)
    tubo([(x, .140, z + .037), (x, -.250, z + .037)], .004, pittura("salvia", 0), morbido=False)
    for s in (-1, 1):
        for v in (-.120, -.300):
            pannello(poligono(20, .038), pittura("cacao", 0, lucido=.8), .018, z - .002, x=x + s * .190, y=v, smusso=.007)
            for e in (-.011, .011):
                sagomato([poligono(8, .006)], .001, pittura("crema", 0), z + .016, .0002, x + s * .190 + e, v)
    targa(.660, -.060, 1.480, .880, "notte", "ocra", (("Ravioli Moda", SHRIK, .110, 1.300, .200, "crema"), ("moda · accessori", SHRIK, -.220, 1.160, .120, "giallo")))


@insegna("copertino_il_sapore_in_parte")
def f():
    """Ristorante: il sapore entra in scena: sipario, occhio di bue, e il peperoncino che recita."""
    strada((3.2, 1.85))
    ve = stoffa("carminio")
    z = pannello(rett(2.800, 1.060, .01), pittura("notte", 0, lucido=.1), .016, .012, y=.270, smusso=.002)
    sagomato([gi([(-.100, .790), (.100, .790), (.440, -.200), (-.440, -.200)])], .002, pittura("viola", 0), z, .0005)
    sagomato([ovale(.460, .070, 44)], .003, pittura("giallo", 0), z + .002, .0005, 0, -.190)
    for s in (-1, 1):
        for k in range(6):
            u = s * (1.380 - .120 * k)
            w = .560 * (k / 5) ** 1.4
            pannello(gi(curva([(u - .066, .800), (u + .066, .800), (u + .066 + s * w * .5, .260), (u + s * w * .9 + .050, -.240), (u + s * w * .9 - .050, -.240), (u - .066 + s * w * .5, .260)])), ve, .050, .034 + .006 * (k % 2) + .001 * k, smusso=.022) if abs(u + s * w * .9) < 1.43 else pannello(rett(.130, 1.040, .04), ve, .050, .034 + .006 * (k % 2) + .001 * k, x=u, y=.280, smusso=.022)
    for k in range(6):
        pannello(gi(curva([(-1.400 + .467 * k, .820), (-1.400 + .467 * (k + 1), .820), (-1.167 + .467 * k, .600)], True, 7)), ve, .070, .060 + .001 * k, smusso=.026)
    pe = gi(curva([(-.090, .430), (.090, .430), (.110, .200), (.070, -.020), (.150, -.190), (-.030, -.100), (-.110, .160)]))
    zp = pannello(pe, pittura("rosso", 0, lucido=1.), .090, .040, smusso=.038)
    pannello(gi(curva([(-.110, .440), (0, .500), (.110, .440), (.0, .390)])), pittura("verde", 0), .100, .040, smusso=.030)
    tubo([(0, .480, .090), (.030, .580, .090)], .016, pittura("verde", 0), morbido=False)
    occhi(0, .270, .046, .028, zp, (0, .008))
    sagomato([ovale(.030, .036, 18)], .003, pittura("nero", 0), zp, .0005, -.005, .160)
    for s, p in ((-1, [(-.090, .180), (-.240, .240), (-.330, .400)]), (1, [(.090, .180), (.210, .060), (.140, .020)])):
        tubo([(u, v, .080) for u, v in p], .013, pittura("rosso", 0))
    targa(0, -.560, 2.820, .640, "cacao", "ocra", (("Il Sapore in Parte", PLAYBALL, .080, 2.160, .260, "crema"), ("antipasti · primi · dolci", YESEVA, -.195, 1.560, .115, "giallo")), z=.080)


@insegna("copertino_over_the_tap")
def f():
    """Pizzeria: apri il rubinetto ed esce l'arcobaleno: in fondo c'è la pizza, non la pentola d'oro."""
    strada((3.2, 1.85))
    X, Y = -.060, -.120
    for k, c in enumerate(("carminio", "arancio", "giallo", "verde", "azzurro", "viola")):
        r1, r0 = .860 - .062 * k, .800 - .062 * k
        an = [(r1 * math.cos(math.radians(g)), r1 * math.sin(math.radians(g))) for g in range(4, 166, 3)] + [(r0 * math.cos(math.radians(g)), r0 * math.sin(math.radians(g))) for g in range(165, 3, -3)]
        pannello(gi(an), pittura(c, .02, lucido=.6), .050, .012 + .0006 * k, x=X, y=Y, smusso=.016)
    ot = metallo("ottone", .15, .1, .1)
    pannello(rett(.560, .200, .05), ot, .130, .016, x=-1.140, y=.320, smusso=.050)
    pannello(gi(raccorda([(-.960, .420), (-.560, .420), (-.420, .300), (-.420, .100), (-.680, .100), (-.680, .220), (-.960, .220)], .05)), ot, .140, .070, smusso=.050)
    pannello(rett(.300, .060, .02), ot, .160, .066, x=-.550, y=.090, smusso=.024)
    pannello(rett(.090, .180, .02), ot, .100, .040, x=-1.140, y=.480, smusso=.034)
    pannello(rett(.420, .090, .04), pittura("carminio", .02, lucido=.9), .110, .040, x=-1.140, y=.590, smusso=.036)
    x, y = .900, .020
    pannello(spostata(ovale(.520, .200, 60), x, y), granuloso((.86, .58, .26), (.60, .32, .10), 7, .008, .8), .110, .066, smusso=.044)
    z = pannello(spostata(ovale(.420, .136, 60), x, y + .020), granuloso((.76, .15, .06), (.62, .10, .03), 14, .003, .4), .008, .172, smusso=.002)
    for k, (u, v) in enumerate(((-.240, .010), (-.040, -.050), (.180, .0), (.040, .070), (.300, .030))):
        pannello(spostata(ovale(.060, .028, 20), x + u, y + .020 + v), pittura("crema", 0, lucido=.6), .010, z - .001, smusso=.004)
    targa(0, -.540, 2.820, .700, "notte", "crema", (("Over the Tap", LECKERLI, .100, 1.960, .260, "crema"), ("pizze · rustici · panzerotti", OSWALD, -.205, 1.760, .130, "giallo")), z=.030)


costruisci_tutte()
