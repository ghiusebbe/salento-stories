"""Le insegne di Gallipoli, seconda parte (quarantaseiesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("gallipoli_meiju")
def f():
    """Ristorante: la barchetta di legno del sushi, col nome sulla fiancata e i passeggeri di riso."""
    strada((3.2, 1.15))
    for k, (u, c) in enumerate(((-.860, "arancio"), (-.520, "salmone"), (-.180, "nero"), (.160, "nero"), (.500, "arancio"), (.840, "salmone"))):
        if c == "nero":
            pannello(poligono(34, .135), pittura("nero", .02, lucido=.5), .090, .016, x=u, y=.170, smusso=.022)
            z = pannello(poligono(34, .112), pittura("bianco", 0), .008, .104, x=u, y=.170, smusso=.002)
            pannello(poligono(20, .050), pittura("rosso" if k == 2 else "verde", 0), .008, z, x=u, y=.170, smusso=.002)
        else:
            pannello(rett(.290, .120, .05), granuloso((.96, .94, .88), (.84, .80, .72), 26, .008, .8), .090, .016, x=u, y=.110, smusso=.034)
            z = pannello(gi(curva([(u - .165, .150), (u - .120, .250), (u + .110, .260), (u + .170, .150)])), pittura(c, .02, lucido=.9), .100, .018, smusso=.032)
            for s in (-.06, .0, .06):
                tubo([(u + s - .02, .170, z - .003), (u + s + .02, .235, z - .010)], .006, pittura("crema", 0), morbido=False)
    le = vero("oak_veneer_01", .8, tinge=(.86, .64, .40), luce=1.1)
    z = pannello(gi(raccorda([(-1.420, .220), (-1.300, .060), (1.300, .060), (1.420, .220), (1.240, -.480), (-1.240, -.480)], .05)), le, .090, .060, smusso=.030)
    piatta("Meiju", SHRIK, -.560, -.190, z, .900, .300, pittura("carminio", .02))
    piatta("cucina salentina", OSWALD, .560, -.190, z, 1.060, .140, pittura("notte", .02))


@insegna("gallipoli_la_giutecca")
def f():
    """Ristorante: le case del quartiere affacciate sul mare, coi panni stesi da una finestra all'altra."""
    strada((3.2, 1.15))
    for k, (w, h, c) in enumerate(((.400, .420, "crema"), (.360, .520, "celeste"), (.420, .360, "ocra"), (.360, .480, "rosa"), (.440, .400, "crema"), (.380, .520, "salmone"), (.400, .360, "menta"))):
        u = -1.210 + .404 * k
        z = pannello(rett(.398, h + .16, .008), pittura(c, .08, lucido=.1), .050 + .010 * (k % 3), .012, x=u, y=(h - .160) / 2, smusso=.010)
        for s in (-1, 1):
            pannello(rett(.072, .130, .006), pittura("bosco" if k % 2 else "azzurro", .03), .010, z, x=u + s * .095, y=h - .130, smusso=.003)
            scatola(.050, .104, .002, pittura("notte", 0), u + s * .095, h - .130, z + .010, 0)
    o = [(-1.440 + 2.880 * k / 60, -.060 + .018 * math.sin(k * .9)) for k in range(61)]
    z = pannello(gi(o + [(1.440, -.500), (-1.440, -.500)]), pittura("blu", .03, lucido=.9), .050, .070, smusso=.014)
    piatta("La Giudecca", LOBSTER, -.480, -.285, z, 1.640, .270, pittura("crema", 0))
    piatta("cucina salentina", OSWALD, .880, -.285, z, .960, .130, pittura("giallo", 0))
    for a, b, y in ((-1.140, -.300, .250), (.100, .900, .240)):
        tubo([(a, y, .092), ((a + b) / 2, y - .030, .094), (b, y, .092)], .006, corda_())
        for k in range(4):
            u = a + (b - a) * (k + .7) / 4.4
            pannello(rett(.110, .100 + .03 * (k % 2), .01), pittura(("bianco", "carminio", "giallo", "verde")[k], 0, lucido=0), .008, .088, x=u, y=y - .070 - .010 * (k in (1, 2)), smusso=.003)


@insegna("gallipoli_23_pizza_st")
def f():
    """Ristorante: il cartello della strada all'americana: 23esima angolo margherita."""
    strada((3.2, 1.85))
    pa = pittura("ardesia", .05, lucido=.5)
    pannello(rett(.090, 1.700, .03), pa, .080, .012, x=-.900, y=-.020, smusso=.030)
    vd = pittura("verde", .05, lucido=.6)
    z = pannello(rett(2.780, .480, .04), vd, .040, .096, x=0, y=.420, smusso=.012)
    sagomato([spostata(rett(2.700, .400, .03), 0, .420), spostata(rett(2.670, .370, .025), 0, .420)[::-1]], .004, pittura("bianco", 0), z, .001)
    piatta("23", OSWALD, -1.080, .420, z, None, .260, pittura("bianco", 0), peso=600)
    piatta("PIZZA ST.", OSWALD, .100, .420, z, 1.500, .250, pittura("bianco", 0), peso=600)
    cr = granuloso((.88, .60, .26), (.64, .36, .12), 7, .008, .8)
    a = gi([(-.900, -.800), (-1.330, -.080), (-.470, -.080)])
    z2 = pannello(a, granuloso((.95, .74, .30), (.86, .50, .16), 10, .004, .4), .060, .094, smusso=.020)
    pannello(rett(.960, .130, .06), cr, .110, .094, x=-.900, y=-.060, smusso=.046)
    for u, v in ((-1.100, -.250), (-.760, -.230), (-.930, -.460)):
        pannello(poligono(28, .084), pittura("carminio", .02, lucido=.8), .016, z2 - .002, x=u, y=v, smusso=.007)
    z3 = pannello(rett(1.700, .380, .04), pittura("blu", .05, lucido=.6), .040, .060, x=.500, y=-.340, smusso=.012)
    sagomato([spostata(rett(1.620, .300, .03), .500, -.340), spostata(rett(1.590, .270, .025), .500, -.340)[::-1]], .004, pittura("bianco", 0), z3, .001)
    piatta("CUCINA SALENTINA", OSWALD, .560, -.340, z3, 1.240, .130, pittura("bianco", 0), peso=500)


@insegna("gallipoli_sfolna")
def f():
    """Ristorante: la bocca del forno di pietra: sulla pala sta uscendo il nome, appena cotto."""
    strada((3.2, 1.9))
    pi = granuloso((.80, .68, .48), (.62, .50, .34), 18, .006, .95)
    fo = gi([(-.760, -.080), (.760, -.080)] + [(.760 * math.cos(math.radians(g)), -.080 + .660 * math.sin(math.radians(g))) for g in range(0, 181, 6)])
    pannello(fo, pittura("nero", 0, lucido=0), .010, .012, smusso=.002)
    for k in range(7):
        LUCI.append(pannello(goccia(0, 0, .320 + .140 * (1 - abs(k - 3) / 3), .170, 90), acceso((1., .36 + .05 * (k % 3), .06), 1.), .020, .024 + .001 * k, x=-.480 + .160 * k, y=.070, smusso=.008))
    for k in range(11):
        g = 8.2 + 16.36 * k
        pannello(spostata(rett(.220, .250, .02), .870 * math.cos(math.radians(g)), -.080 + .770 * math.sin(math.radians(g)), g), pittura("mattone" if k % 2 else "terracotta", .06, lucido=.1), .110, .014 + .001 * k, smusso=.022)
    for s in (-1, 1):
        for j, (u, w) in enumerate(((1.240, .380), (1.220, .400))):
            pannello(rett(w, .200, .02), pi, .090, .014, x=s * u, y=-.060 + .215 * j, smusso=.026)
    pannello(rett(2.880, .130, .02), pi, .150, .014, y=-.240, smusso=.030)
    le = vero("oak_veneer_01", .8, tinge=(.84, .62, .38), luce=1.1)
    z = pannello(gi(raccorda([(-1.320, -.240), (1.320, -.240), (1.380, -.540), (1.320, -.840), (-1.320, -.840), (-1.380, -.540)], .10)), le, .040, .170, smusso=.016)
    piatta("Sforna", LILITA, 0, -.440, z, 1.300, .290, pittura("carminio", .0))
    piatta("cucina salentina", LILITA, 0, -.725, z, 1.300, .135, pittura("cacao", 0))


@insegna("gallipoli_il_oceano_di_gallipoli")
def f():
    """Pescheria: l'oceano in scatoletta: il coperchio si arrotola e dentro le onde stanno in fila."""
    strada((3.2, 1.9))
    X, Y = 0, .320
    ac = metallo("acciaio", .1, .1, .08)
    a = rett(2.760, .980, .30)
    pannello(spostata(a, X, Y), ac, .090, .014, smusso=.036)
    z = pannello(spostata(rett(2.600, .820, .24), X, Y), pittura("petrolio", .0, lucido=1.), .006, .103, smusso=.002)
    cont = gi(spostata(rett(2.580, .800, .23), X, Y))
    for j, c in enumerate(("blu", "azzurro", "celeste")):
        o = [(-1.4 + 2.8 * k / 70, Y + .240 - .230 * j + .034 * abs(math.sin(k * .36 + j)) * 2) for k in range(71)]
        ritaglia([gi(o + [(1.4, Y - .6), (-1.4, Y - .6)])], cont, pittura(c, 0, lucido=.9), .109 + .010 * j, .010, .003)
    for k, (u, v) in enumerate(((-.720, -.100), (.020, -.180), (.700, -.060))):
        m = lambda p: gi(spostata(p, u, Y + v, (-8, 6, -4)[k]))
        pannello(m(curva([(-.240, .050), (.060, .090), (.250, .010), (.060, -.080), (-.240, -.050)])), pittura("grigio", .02, lucido=1.), .050, .138 + .001 * k, smusso=.022)
        pannello(m([(-.220, 0), (-.340, .090), (-.310, 0), (-.340, -.090)]), pittura("grigio", .02, lucido=1.), .040, .1385 + .001 * k, smusso=.016)
        q = spostata([(.160, .020)], u, Y + v, (-8, 6, -4)[k])[0]
        sagomato([poligono(18, .026)], .004, pittura("bianco", 0), .188 + .001 * k, .001, *q)
        sagomato([poligono(14, .013)], .004, pittura("nero", 0), .192 + .001 * k, .001, *q)
    pannello(rett(2.440, .170, .08), ac, .170, .030, x=0, y=.780, smusso=.070)
    for y in (.740, .780, .820):
        scatola(2.300, .006, .003, pittura("ardesia", 0), 0, y, .1995 if y == .780 else .190, 0)
    sagomato([spostata(poligono(30, .100), 1.290, .780), spostata(poligono(30, .056), 1.290, .780)[::-1]], .030, ac, .120, .012)
    targa(0, -.520, 2.840, .660, "blu", "crema", (("L'Oceano di Gallipoli", OLEO, .085, 2.440, .240, "crema"), ("pesce fresco", OLEO, -.195, 1.060, .130, "giallo")), z=.030)


@insegna("gallipoli_grotta_malinara")
def f():
    """Ristorante: la grotta col tavolino apparecchiato sull'acqua, e un granchio già seduto."""
    strada((3.2, 1.9))
    ro = granuloso((.72, .62, .46), (.48, .40, .30), 9, .022, .95)
    fu = [(-1.440, -.240), (-1.400, .300), (-1.160, .600), (-.720, .760), (-.240, .860), (.300, .820), (.800, .760), (1.200, .560), (1.420, .260), (1.440, -.240)]
    de = [(-1.000, -.240), (-1.040, .100), (-.860, .360), (-.620, .300), (-.480, .520), (-.100, .600), (.060, .440), (.240, .600), (.600, .500), (.740, .320), (.960, .260), (1.060, -.020), (1.000, -.240)]
    pannello(gi(de + [(1.100, -.3), (-1.100, -.3)]), pittura("notte", 0, lucido=.4), .006, .010, smusso=.001)
    pannello(gi(fu + de[::-1]), ro, .120, .012, smusso=.036)
    LUCI.append(pannello(poligono(40, .110), acceso((1., .86, .56), .9), .010, .018, x=.560, y=.280, smusso=.003))
    for j, c in enumerate(("petrolio", "azzurro")):
        o = [(-1.050 + 2.100 * k / 40, -.080 - .080 * j + .018 * math.sin(k * .9 + j)) for k in range(41)]
        pannello(gi(o + [(1.050, -.3), (-1.050, -.3)]), pittura(c, 0, lucido=1.), .020, .020 + .010 * j, smusso=.006)
    tubo([(0, -.140, .060), (0, .060, .060)], .018, pittura("cacao", 0), morbido=False)
    pannello(gi([(-.300, .110), (.300, .110), (.340, -.020), (.220, .010), (.110, -.020), (0, .010), (-.110, -.020), (-.220, .010), (-.340, -.020)]), pittura("carminio", 0, lucido=.1), .040, .062, smusso=.012)
    pannello(rett(.060, .130, .01), pittura("crema", 0), .030, .070, x=-.140, y=.180, smusso=.010)
    LUCI.append(pannello(goccia(0, 0, .100, .050, 90), acceso((1., .70, .24), 1.), .020, .074, x=-.140, y=.270, smusso=.007))
    figura_("crab", .130, .210, .070, .260, pittura("arancio", 0, lucido=.9), d=.030)
    targa(0, -.560, 2.860, .640, "petrolio", "crema", (("Grotta Marinara", LOBSTER, .080, 2.240, .260, "crema"), ("cucina salentina", LOBSTER, -.190, 1.180, .125, "giallo")), z=.040)


costruisci_tutte()
