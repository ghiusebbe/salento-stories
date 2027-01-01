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


@insegna("gallipoli_lena_market_di_rizzerro_lena")
def f():
    """Market: la balena Lena che fa la spesa: dallo sfiatatoio le escono arance, pane e latte."""
    strada((3.2, 1.9))
    x = -.780
    co = pittura("azzurro", .03, lucido=.8)
    pannello(gi(curva([(x + .480, -.240), (x + .700, -.060), (x + .680, .200), (x + .560, .100), (x + .400, .180), (x + .440, -.040)])), co, .080, .018, smusso=.032)
    z = pannello(gi(curva([(x - .620, -.260), (x - .520, .040), (x - .200, .160), (x + .200, .060), (x + .520, -.140), (x + .600, -.300), (x + .360, -.560), (x - .100, -.680), (x - .480, -.580)])), co, .130, .024, smusso=.054)
    pannello(gi(curva([(x - .580, -.340), (x - .200, -.360), (x + .200, -.440), (x + .120, -.560), (x - .120, -.620), (x - .440, -.540)])), pittura("crema", .02, lucido=.5), .014, z - .004, smusso=.005)
    sagomato([poligono(24, .056)], .005, pittura("bianco", 0), z, .001, x - .340, -.120)
    sagomato([poligono(20, .030)], .004, pittura("nero", 0), z + .005, .001, x - .332, -.116)
    for s in (-1, 1):
        tubo([(x - .200, .170, .060), (x - .200 + s * .060, .340, .060), (x - .200 + s * .220, .400, .060), (x - .200 + s * .300, .320, .060)], .022, pittura("celeste", 0, lucido=1.))
    pannello(poligono(30, .110), pittura("arancio", .02, lucido=.6), .080, .060, x=x - .420, y=.560, smusso=.036)
    pannello(spostata(rett(.400, .130, .06), x - .180, .740, 24), granuloso((.84, .56, .26), (.66, .38, .14), 8, .006, .7), .080, .060, smusso=.040)
    pannello(gi([(x + .010, .420), (x + .190, .420), (x + .190, .640), (x + .100, .740), (x + .010, .640)]), pittura("bianco", .02, lucido=.5), .080, .062, smusso=.018)
    scatola(.180, .070, .004, pittura("blu", 0), x + .100, .530, .142, 0)
    targa(.760, -.060, 1.320, .880, "blu", "crema", (("Lena Market", FREDOKA, .110, 1.140, .190, "crema"), ("alimentari · casa", FREDOKA, -.215, 1.060, .125, "giallo")))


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


@insegna("gallipoli_sant_angero")
def f():
    """Osteria: l'angelo col fiasco: con le ali bianche, l'aureola è il bordo del bicchiere."""
    strada((3.2, 1.9))
    x = -.900
    for s in (-1, 1):
        for k in range(4):
            m = [(.040, 0), (.240, .110), (.560, .060), (.600, .0), (.240, -.080)]
            pannello(gi([(x + s * (u - x), v) for u, v in spostata(curva(m), x, .060 - .060 * k, 38 - 24 * k)]), pittura(("bianco", "crema", "bianco", "crema")[k], .02, lucido=.3), .040, .020 + .008 * k + (.001 if s > 0 else 0), smusso=.016)
    z = pannello(gi(curva([(x - .070, .440), (x + .070, .440), (x + .080, .180), (x + .300, -.060), (x + .320, -.440), (x + .200, -.700), (x - .200, -.700), (x - .320, -.440), (x - .300, -.060), (x - .080, .180)])), liscio((.10, .26, .12), .06, .9, 0), .140, .050, smusso=.054)
    pannello(gi(curva([(x - .330, -.300), (x + .330, -.300), (x + .310, -.560), (x + .200, -.740), (x - .200, -.740), (x - .310, -.560)])), granuloso((.82, .62, .32), (.62, .42, .18), 20, .010, .9), .170, .044, smusso=.050)
    pannello(rett(.150, .130, .03), pittura("carminio", .02, lucido=.8), .110, .050, x=x, y=.480, smusso=.034)
    occhi(x, -.080, .100, .044, z, (0, .006))
    segno([(x - .070, -.190), (x, -.220), (x + .070, -.190)], .020, pittura("crema", 0), z)
    sagomato([spostata(ovale(.270, .080, 50), x, .700), spostata(ovale(.225, .046, 50), x, .700)[::-1]], .030, metallo("oro", .08, .1, .08), .060, .012)
    targa(.700, -.060, 1.440, .880, "crema", "bosco", (("Sant'Angelo", OLEO, .110, 1.240, .250, "bosco"), ("cucina salentina", OLEO, -.220, 1.100, .130, "carminio")))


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


@insegna("gallipoli_il_cattedrale")
def f():
    """Regali: la cattedrale impacchettata: la facciata è un pacco, il fiocco sta al posto della croce."""
    strada((3.2, 1.9))
    x = -.920
    pi = granuloso((.92, .80, .56), (.80, .66, .42), 24, .004, .9)
    a = gi([(x - .520, -.820), (x + .520, -.820), (x + .520, .060), (x + .440, .120), (x + .300, .200), (x + .270, .440), (x, .600), (x - .270, .440), (x - .300, .200), (x - .440, .120), (x - .520, .060)])
    z = pannello(a, pi, .100, .014, smusso=.022)
    for u in (-.400, -.200, .200, .400):
        pannello(rett(.050, .780, .008), pi, .020, z - .002, x=x + u, y=-.420, smusso=.008)
    pannello(rett(1.090, .070, .01), pi, .130, .014, x=x, y=.030, smusso=.018)
    na = pittura("carminio", 0, lucido=.6)
    pannello(rett(.110, 1.390, .004), na, .006, z, x=x, y=-.110, smusso=.001)
    pannello(rett(1.044, .100, .004), na, .112, .014, x=x, y=-.240, smusso=.004)
    for u in (-.300, .300):
        pannello(gi([(x + u - .080, -.800), (x + u + .080, -.800), (x + u + .080, -.540), (x + u, -.440), (x + u - .080, -.540)]), pittura("bosco", .04), .012, z, smusso=.004)
    sagomato([spostata(poligono(40, .140), x, .230), spostata(poligono(40, .100), x, .230)[::-1]], .024, pi, z + .004, .008)
    for s in (-1, 1):
        sagomato([gi([(x + s * u, v) for u, v in curva([(.020, .640), (.140, .840), (.320, .850), (.340, .680), (.180, .600)])]), gi([(x + s * u, v) for u, v in curva([(.110, .670), (.170, .770), (.270, .780), (.270, .690), (.180, .650)])])[::-1]], .050, na, .060 + (.002 if s > 0 else 0), .016)
    pannello(rett(.110, .110, .03), na, .080, .060, x=x, y=.640, smusso=.030)
    targa(.680, -.060, 1.480, .880, "bordeaux", "ocra", (("La Cattedrale", CINZEL, .110, 1.320, .190, "crema"), ("idee regalo", CINZEL, -.220, 1.000, .125, "giallo")))


@insegna("gallipoli_vecchia_farmacia")
def f():
    """Regali: il vaso della farmacia di una volta: medicina per chi ha dimenticato un compleanno."""
    strada((3.2, 1.9))
    x = -.920
    ma = pittura("bianco", .03, lucido=1.)
    z = pannello(gi(curva([(x - .260, .420), (x + .260, .420), (x + .240, .300), (x + .420, .120), (x + .420, -.240), (x + .300, -.600), (x + .340, -.800), (x - .340, -.800), (x - .300, -.600), (x - .420, -.240), (x - .420, .120), (x - .240, .300)])), ma, .140, .020, smusso=.054)
    bl = pittura("blu", 0, lucido=1.)
    for y, w in ((.340, .480), (-.640, .560)):
        pannello(rett(w, .050, .02), bl, .010, z - .006, x=x, y=y, smusso=.003)
    for s in (-1, 1):
        for k in range(3):
            pannello(gi([(x + s * (u - x), v) for u, v in spostata(curva([(0, 0), (.060, .034), (.140, 0), (.060, -.034)]), x + .120 + .060 * k, -.460 + .040 * k, 40 - 30 * k)]), bl, .006, z - .003 + .001 * k, smusso=.002)
    zc = pannello(rett(.800, .260, .02), pittura("giallo", .03, lucido=.8), .020, z - .002, x=x, y=-.120, smusso=.007)
    piatta("auguri", BERK, x, -.060, zc, .560, .110, pittura("blu", 0))
    piatta("1 al giorno", OSWALD, x, -.190, zc, .480, .070, pittura("blu", 0))
    pannello(ovale(.300, .070, 40), ma, .130, .024, x=x, y=.460, smusso=.036)
    na = pittura("carminio", 0, lucido=.6)
    for s in (-1, 1):
        sagomato([gi([(x + s * u, v) for u, v in curva([(.020, .560), (.160, .780), (.360, .800), (.380, .620), (.200, .530)])]), gi([(x + s * u, v) for u, v in curva([(.120, .600), (.190, .710), (.300, .720), (.300, .630), (.200, .590)])])[::-1]], .050, na, .060 + (.002 if s > 0 else 0), .016)
    pannello(rett(.120, .110, .03), na, .080, .060, x=x, y=.570, smusso=.030)
    targa(.680, -.060, 1.480, .900, "bosco", "ocra", (("Vecchia", BERK, .250, None, .200, "crema"), ("Farmacia", BERK, .000, 1.160, .230, "giallo"), ("idee regalo", BERK, -.310, .940, .130, "crema")), legno=True)


@insegna("gallipoli_dimola_muzio")
def f():
    """Ristorante: la chiave di casa col portone dentro il manico: la dimora è già aperta."""
    strada((3.2, 1.9))
    ot = metallo("ottone", .14, .1, .1)
    x = -.920
    sagomato([gi(curva([(x - .460, .240), (x - .340, .640), (x, .840), (x + .340, .640), (x + .460, .240), (x + .280, -.120), (x, -.200), (x - .280, -.120)])), gi(curva([(x - .350, .240), (x - .260, .560), (x, .720), (x + .260, .560), (x + .350, .240), (x + .210, -.030), (x, -.090), (x - .210, -.030)]))[::-1]], .090, ot, .016, .030)
    pannello(rett(.110, .680, .04), ot, .090, .018, x=x, y=-.510, smusso=.034)
    pannello(rett(.220, .060, .02), ot, .100, .019, x=x, y=-.240, smusso=.022)
    for y, w in ((-.800, .300), (-.640, .220)):
        pannello(rett(w, .090, .012), ot, .080, .020, x=x + w / 2, y=y, smusso=.024)
    po = gi([(x - .170, -.040), (x + .170, -.040)] + [(x + .170 * math.cos(math.radians(g)), .340 + .170 * math.sin(math.radians(g))) for g in range(0, 181, 9)])
    z = pannello(largo_(po, .050), granuloso((.92, .80, .56), (.80, .66, .42), 24, .004, .9), .050, .020, smusso=.014)
    z = pannello(po, pittura("bosco", .05, lucido=.5), .010, z, smusso=.003)
    scatola(.008, .480, .003, pittura("nero", 0), x, .230, z, 0)
    for s in (-1, 1):
        for y in (.060, .260):
            pannello(rett(.100, .150, .006), pittura("bosco", .05, lucido=.5), .010, z, x=x + s * .080, y=y, smusso=.004)
        pannello(poligono(14, .016), ot, .016, z, x=x + s * .024, y=.160, smusso=.006)
    targa(.660, -.060, 1.500, .880, "bordeaux", "ocra", (("Dimora Muzzio", YESEVA, .110, 1.320, .190, "crema"), ("cucina salentina", YESEVA, -.215, 1.120, .120, "giallo")))


@insegna("gallipoli_il_minuto_ortofrutta_da_alfr")
def f():
    """Frutta e verdura: il cronometro d'arancia: un minuto e la spesa è fatta."""
    strada((3.2, 1.9))
    x = -.920
    pannello(rett(.140, .180, .03), metallo("acciaio", .15, .1, .1), .070, .014, x=x, y=.660, smusso=.026)
    pannello(rett(.260, .100, .04), pittura("bosco", .03, lucido=.7), .090, .014, x=x, y=.780, smusso=.034)
    pannello(spostata(rett(.100, .180, .03), x + .440, .480, -42), metallo("acciaio", .15, .1, .1), .070, .012, smusso=.026)
    pannello(poligono(80, .620), pittura("arancio", .03, lucido=.5), .120, .020, x=x, y=-.020, smusso=.046)
    z = pannello(poligono(80, .530), pittura("crema", 0, lucido=.4), .006, .139, x=x, y=-.020, smusso=.002)
    for k in range(12):
        g0, g1 = 30 * k + 3, 30 * k + 27
        a = [(.090, (g0 + g1) / 2), (.460, g0), (.490, (g0 + g1) / 2), (.460, g1)]
        pannello(gi(raccorda([(x + q * math.cos(math.radians(g)), -.020 + q * math.sin(math.radians(g))) for q, g in a], .03)), pittura("ocra" if k != 2 else "carminio", .02, lucido=1.), .012, z, smusso=.005)
    le = pittura("notte", 0, lucido=.6)
    pannello(gi([(x - .026, -.110), (x + .026, -.110), (x + .008, .420), (x - .008, .420)]), le, .014, z + .014, smusso=.004)
    pannello(poligono(20, .050), le, .020, z + .014, x=x, y=-.020, smusso=.008)
    targa(.680, -.060, 1.480, .960, "bosco", "ocra", (("Il Minuto", PAYTONE, .270, 1.120, .200, "giallo"), ("Ortofrutta da Alfredo", PAYTONE, .010, 1.300, .120, "crema"), ("frutta · verdura", PAYTONE, -.290, 1.040, .130, "giallo")))


@insegna("gallipoli_you_cibo_e_piacele")
def f():
    """Ristorante: il cuore di spaghetti arrotolato sulla forchetta: amore al primo giro."""
    strada((3.2, 1.9))
    x = -.920
    ac = metallo("acciaio", .1, .08, .08)
    pannello(rett(.054, .760, .024), ac, .050, .016, x=x, y=.470, smusso=.022)
    pannello(gi(raccorda([(x - .050, .200), (x + .050, .200), (x + .190, .060), (x + .190, -.060), (x - .190, -.060), (x - .190, .060)], .04)), ac, .050, .017, smusso=.020)
    for k in range(4):
        pannello(rett(.040, .900, .018), ac, .044, .018, x=x - .168 + .112 * k, y=-.420, smusso=.016)
    cu = lambda q, dy=0: [(x + q * .034 * 16 * math.sin(t) ** 3 * .96, dy - .220 + q * .034 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [2 * math.pi * k / 60 for k in range(60)]]
    sp = pittura("giallo", .02, lucido=.6)
    pannello(gi(cu(.96)), pittura("ocra", .02, lucido=.4), .070, .030, smusso=.026)
    for k, q in enumerate((.94, .80, .66, .52, .38, .24, .10)):
        tubo([(u, v, .096 + .006 * k) for u, v in cu(q)], .036, sp, chiuso=True)
    pannello(goccia(0, 0, .260, .180, 90), pittura("carminio", 0, lucido=.9), .050, .130, x=x, y=-.240, smusso=.020)
    targa(.680, -.060, 1.480, .880, "carminio", "crema", (("Cibo e Piacere", LOBSTER, .110, 1.320, .220, "crema"), ("cucina salentina", LOBSTER, -.215, 1.100, .130, "giallo")))


@insegna("gallipoli_la_parma")
def f():
    """Bar: la palma nella tazzina: l'ombra c'è, il caffè pure, manca solo la sdraio."""
    strada((3.2, 1.2))
    x = -1.040
    tr = vero("wood_table_worn", .4, tinge=(.58, .38, .22), luce=1.3)
    for k in range(5):
        pannello(spostata(rett(.100 - .006 * k, .090, .02), x + .010 * k, -.080 + .078 * k, -6), tr, .060, .030 + .002 * k, smusso=.020)
    X, Y = x + .050, .300
    for k, g in enumerate((200, 165, 130, 90, 50, 15, -20)):
        l = .340 if g not in (90,) else .220
        m = [(0, .020), (l * .5, .080), (l, -.020), (l * .5, -.010), (0, -.020)]
        s = -1 if g > 90 else 1
        m = [(u, v * s) for u, v in m]
        pannello(gi(spostata(curva(m), X, Y, g)), pittura("bosco" if k % 2 else "verde", .03, lucido=.5), .030, .050 + .006 * k, smusso=.012)
    for s in (-1, 1):
        pannello(poligono(20, .046), pittura("cacao", .03), .050, .098, x=X + s * .050, y=Y - .040, smusso=.020)
    ce = pittura("bianco", .02, lucido=1.)
    sagomato([spostata(ovale(.110, .100, 30), x + .300, -.220), spostata(ovale(.060, .054, 30), x + .290, -.220)[::-1]], .040, ce, .030, .014)
    pannello(gi(curva([(x - .290, -.080), (x + .290, -.080), (x + .260, -.300), (x + .140, -.440), (x - .140, -.440), (x - .260, -.300)])), ce, .120, .030, smusso=.046)
    pannello(ovale(.400, .040, 40), ce, .100, .020, x=x, y=-.490, smusso=.018)
    targa(.460, -.040, 1.980, .820, "verde", "crema", (("La Palma", LECKERLI, .100, 1.380, .290, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.225, 1.560, .120, "giallo")), legno=True)


@insegna("gallipoli_zuccherino_vita")
def f():
    """Ristorante: la bella vita della melanzana: stesa sul piatto, occhiali da sole e parasole."""
    strada((3.2, 1.8))
    X, Y = -.700, -.060
    zp = pannello(ovale(.720, .480, 70), pittura("bianco", .02, lucido=1.), .050, .014, x=X, y=Y - .140, smusso=.020)
    pannello(ovale(.560, .350, 60), pittura("carminio", .02, lucido=.9), .012, zp, x=X, y=Y - .140, smusso=.004)
    m = lambda p: gi(spostata(p, X, Y - .080, 14))
    z = pannello(m(curva([(-.440, .060), (-.200, .180), (.200, .140), (.380, .060), (.380, -.060), (.200, -.140), (-.200, -.190), (-.440, -.080)])), pittura("viola", .02, lucido=1.), .110, zp + .010, smusso=.046)
    pannello(m([(.480, .030), (.380, .120), (.280, .090), (.320, .020), (.260, -.050), (.370, -.110), (.480, -.030)]), pittura("verde", .03, lucido=.5), .100, zp + .020, smusso=.030)
    for s in (-1, 1):
        pannello(m(spostata(rett(.100, .130, .04), .120, s * .078)), plastica("nero", .03, 1.), .024, z - .006, smusso=.009)
    segno([tuple(q) for q in spostata([(-.040, .070), (-.080, 0), (-.040, -.070)], X, Y - .080, 14)], .020, pittura("crema", 0), z)
    tubo([(X + .700, -.500, .120), (X + .300, .560, .120)], .018, vero("oak_veneer_01", .4, tinge=(.74, .52, .30)), morbido=False)
    for k in range(6):
        g0, g1 = 30 * k, 30 * k + 30
        m2 = lambda p: gi(spostata(p, X + .320, .480, 20))
        pannello(m2([(0, .020)] + [(.460 * math.cos(math.radians(g)), .340 * math.sin(math.radians(g))) for g in range(g0, g1 + 1, 6)]), pittura("giallo" if k % 2 else "bianco", .02, lucido=.3), .050, .130 + .0006 * k, smusso=.010)
    targa(.820, -.300, 1.220, .840, "petrolio", "crema", (("Bella Vita", LOBSTER, .110, 1.060, .240, "crema"), ("cucina salentina", LOBSTER, -.210, 1.000, .125, "giallo")), z=.060)


@insegna("gallipoli_primavela")
def f():
    """Panetteria: il girasole di pagnotte: petali di pane e semi veri in mezzo."""
    strada((3.2, 1.9))
    x = -.920
    tubo([(x, -.100, .030), (x + .030, -.500, .030), (x - .010, -.850, .030)], .030, pittura("verde", .03))
    for s, y in ((-1, -.560), (1, -.680)):
        pannello(gi([(x + s * u, v) for u, v in curva([(.010, y), (.160, y + .140), (.400, y + .130), (.260, y - .020)])]), pittura("bosco", .03, lucido=.5), .030, .030, smusso=.012)
    pa = granuloso((.88, .60, .28), (.68, .40, .14), 8, .006, .7)
    for k in range(12):
        g = 30 * k
        X, Y = x + .400 * math.cos(math.radians(g)), .240 + .400 * math.sin(math.radians(g))
        z = pannello(spostata(ovale(.190, .100, 26), X, Y, g), pa, .080, .030 + .002 * (k % 2) + .0006 * k, smusso=.034)
        for e in (-.050, .020, .090):
            a = spostata([(e - .016, -.050), (e + .016, .050)], X, Y, g)
            tubo([(*a[0], z - .004), (*a[1], z - .004)], .010, pittura("crema", 0), morbido=False)
    z = pannello(poligono(50, .280), pittura("cacao", .04), .090, .060, x=x, y=.240, smusso=.036)
    for k in range(60):
        q, g = .030 * math.sqrt(k + .5), k * 137.5
        if q < .235:
            pannello(spostata(goccia(0, 0, .046, .026, g), x + q * math.cos(math.radians(g)), .240 + q * math.sin(math.radians(g))), pittura("nero" if k % 3 else "ocra", 0), .010, z - .002, smusso=.003)
    targa(.700, -.060, 1.440, .880, "bosco", "giallo", (("Primavera", SANSITA, .110, 1.220, .250, "giallo"), ("prodotti tipici", SANSITA, -.220, 1.000, .135, "crema")), legno=True)


@insegna("gallipoli_scafud_oceano")
def f():
    """Ristorante: il palombaro: dietro l'oblò c'è un pesce che guarda fuori."""
    strada((3.2, 1.9))
    x = -.900
    ra = metallo("rame", .2, .12, .1)
    ot = metallo("ottone", .15, .1, .1)
    pannello(gi(raccorda([(x - .400, -.420), (x + .400, -.420), (x + .560, -.800), (x - .560, -.800)], .06)), ra, .120, .014, smusso=.040)
    for k in range(7):
        pannello(poligono(20, .036), ot, .040, .124, x=x - .420 + .140 * k, y=-.720, smusso=.016)
    for s in (-1, 1):
        pannello(poligono(40, .180), ot, .080, .014, x=x + s * .500, y=.060, smusso=.030)
    pannello(poligono(70, .560), ra, .150, .020, x=x, y=.120, smusso=.060)
    pannello(rett(.260, .110, .03), ot, .100, .020, x=x, y=.740, smusso=.034)
    sagomato([spostata(poligono(60, .410), x, .100), spostata(poligono(60, .320), x, .100)[::-1]], .050, ot, .168, .018)
    for k in range(8):
        g = math.radians(45 * k + 22)
        pannello(poligono(16, .028), ot, .018, .216, x=x + .365 * math.cos(g), y=.100 + .365 * math.sin(g), smusso=.008)
    z = pannello(poligono(60, .325), pittura("petrolio", 0, lucido=1.), .010, .168, x=x, y=.100, smusso=.002)
    pannello(gi(curva([(x - .220, .100), (x - .060, .240), (x + .120, .200), (x + .200, .100), (x + .120, .000), (x - .060, -.040)])), pittura("arancio", 0, lucido=.8), .030, z, smusso=.013)
    pannello(gi([(x - .190, .100), (x - .290, .200), (x - .270, .100), (x - .290, .000)]), pittura("arancio", 0, lucido=.8), .022, z + .001, smusso=.009)
    sagomato([poligono(22, .042)], .004, pittura("bianco", 0), z + .030, .001, x + .090, .130)
    sagomato([poligono(18, .022)], .004, pittura("nero", 0), z + .034, .001, x + .098, .130)
    for u, v, q in ((.140, .290, .028), (.190, .240, .020)):
        sagomato([spostata(poligono(20, q), x + u, v), spostata(poligono(20, q * .66), x + u, v)[::-1]], .004, pittura("bianco", 0), z, .001)
    targa(.680, -.060, 1.480, .900, "petrolio", "ocra", (("Scafud", BOWLBY, .250, 1.060, .200, "crema"), ("Oceano", BOWLBY, .000, 1.060, .200, "giallo"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "crema")))


@insegna("gallipoli_rupino")
def f():
    """Ristorante: il rubinetto dal quale gocciola un rubino: si chiude male, per fortuna."""
    strada((3.2, 1.9))
    X = -1.000
    ot = metallo("ottone", .12, .1, .08)
    pannello(rett(.120, .420, .03), ot, .120, .014, x=X - .400, y=.420, smusso=.034)
    pannello(gi(curva([(X - .380, .520), (X - .060, .540), (X + .240, .480), (X + .400, .280), (X + .400, .080), (X + .220, .080), (X + .200, .220), (X + .080, .320), (X - .120, .330), (X - .380, .320)], True, 6)), ot, .110, .020, smusso=.046)
    pannello(rett(.240, .070, .02), ot, .130, .020, x=X + .310, y=.080, smusso=.026)
    pannello(rett(.070, .220, .02), ot, .080, .030, x=X - .060, y=.620, smusso=.026)
    pannello(rett(.440, .090, .04), pittura("carminio", .03, lucido=.8), .090, .030, x=X - .060, y=.760, smusso=.036)
    def gemma(x, y, q):
        for k, (a, c) in enumerate((([(-.9, .25), (-.5, .7), (0, .7), (-.4, .25)], (.92, .12, .22)), ([(0, .7), (.5, .7), (.9, .25), (.4, .25)], (.76, .05, .14)), ([(-.4, .25), (0, .7), (.4, .25)], (1., .40, .46)), ([(-.9, .25), (-.4, .25), (0, -.9)], (.66, .03, .11)), ([(-.4, .25), (.4, .25), (0, -.9)], (.88, .09, .19)), ([(.4, .25), (.9, .25), (0, -.9)], (.52, .02, .08)))):
            pannello(gi([(x + u * q, y + v * q) for u, v in a]), liscio(c, .04, 1., .2), .060, .040 + .0005 * k, smusso=.008)
    gemma(X + .310, -.230, .250)
    gemma(X + .310, -.660, .140)
    gemma(X - .160, -.640, .170)
    targa(.700, -.060, 1.380, .880, "notte", "carminio", (("Rubino", LIMELIGHT, .110, 1.160, .270, "crema"), ("cucina salentina", YESEVA, -.220, 1.100, .120, "giallo")))


@insegna("gallipoli_il_principe_della_pizza")
def f():
    """Ristorante: il principe ranocchio incoronato: il bacio se lo fa dare dalla pizza."""
    strada((3.2, 1.9))
    x = -.900
    ve = pittura("verde", .03, lucido=.8)
    for s in (-1, 1):
        pannello(poligono(36, .170), ve, .110, .030, x=x + s * .250, y=.280, smusso=.046)
        sagomato([poligono(30, .100)], .006, pittura("bianco", 0), .139, .001, x + s * .250, .290)
        sagomato([poligono(24, .054)], .005, pittura("nero", 0), .145, .001, x + s * .235, .270)
    z = pannello(gi(curva([(x - .500, .060), (x - .300, .220), (x + .300, .220), (x + .500, .060), (x + .420, -.200), (x, -.320), (x - .420, -.200)])), ve, .130, .024, smusso=.054)
    segno([(x - .330, .000), (x - .160, -.120), (x, -.150), (x + .160, -.120), (x + .330, .000)], .030, pittura("bosco", 0), z)
    for s in (-1, 1):
        pannello(ovale(.050, .030, 18), pittura("rosa", 0), .004, z - .002, x=x + s * .330, y=.070, smusso=.001)
    pannello(gi([(x - .190, .400), (x + .190, .400), (x + .250, .760), (x + .110, .590), (x, .820), (x - .110, .590), (x - .250, .760)]), metallo("oro", .1, .1, .08), .080, .040, smusso=.018)
    pannello(ovale(.620, .250, 60), granuloso((.88, .60, .26), (.64, .36, .12), 7, .008, .8), .130, .060, x=x, y=-.560, smusso=.044)
    zp = pannello(ovale(.520, .180, 60), granuloso((.84, .22, .08), (.70, .14, .04), 14, .003, .4), .010, .189, x=x, y=-.550, smusso=.003)
    for u, v in ((-.300, -.520), (-.080, -.620), (.120, -.480), (.320, -.580)):
        pannello(ovale(.080, .044, 20), pittura("crema", 0, lucido=.6), .012, zp, x=x + u, y=v, smusso=.005)
    for s in (-1, 1):
        for k in range(3):
            pannello(spostata(ovale(.080, .034, 18), x + s * (.400 + .060 * k), -.370 - .020 * k, -s * (60 - 14 * k)), ve, .050, .170 + .002 * k, smusso=.022)
    targa(.720, -.060, 1.400, .900, "bosco", "ocra", (("Il Principe", LOBSTER, .250, 1.160, .220, "giallo"), ("della Pizza", LOBSTER, -.010, 1.060, .190, "crema"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "giallo")))


@insegna("gallipoli_il_porpo")
def f():
    """Ristorante: il polpo cameriere: con otto braccia porta tutta la sala da solo."""
    strada((3.2, 1.9))
    x = -.730
    vi = pittura("carminio", .03, lucido=.8)
    br = (((-.200, -.100), (-.440, -.040), (-.600, .160), (-.560, .400)), ((.200, -.100), (.440, -.040), (.560, .160), (.520, .380)),
          ((-.220, -.180), (-.420, -.240), (-.620, -.180), (-.680, -.060)), ((.220, -.180), (.400, -.260), (.560, -.220), (.620, -.080)),
          ((-.160, -.220), (-.320, -.460), (-.500, -.560), (-.620, -.480)), ((.160, -.220), (.300, -.460), (.480, -.580), (.600, -.500)),
          ((-.060, -.240), (-.120, -.560), (-.260, -.760), (-.380, -.720)), ((.060, -.240), (.120, -.560), (.260, -.760), (.380, -.720)))
    for k, b in enumerate(br):
        p = curva([(x + u, v) for u, v in b], False, 8)
        pannello(gi(riga(p, .096)), vi, .070, .024 + .0015 * k, smusso=.032)
    for k, (u, v) in enumerate(((-.560, .440), (.520, .420), (-.680, -.020), (.620, -.040))):
        pannello(ovale(.190, .036, 30), pittura("bianco", 0, lucido=1.), .100, .040, x=x + u, y=v, smusso=.016)
        pannello(ovale(.110, .070, 24), pittura(("giallo", "verde", "arancio", "viola")[k], .02, lucido=.6), .080, .046, x=x + u, y=v + .070, smusso=.032)
    z = pannello(gi(curva([(x - .220, -.160), (x - .260, .100), (x - .320, .380), (x - .180, .680), (x, .740), (x + .180, .680), (x + .320, .380), (x + .260, .100), (x + .220, -.160), (x, -.240)])), vi, .140, .034, smusso=.058)
    occhi(x, .220, .130, .064, z, (0, -.006))
    segno([(x - .100, .060), (x, .020), (x + .100, .060)], .028, pittura("crema", 0), z)
    for s in (-1, 1):
        pannello(gi([(x, -.080), (x + s * .130, -.020), (x + s * .130, -.140)]), pittura("nero", 0, lucido=.5), .024, z - .010 + (.001 if s > 0 else 0), smusso=.008)
    targa(.860, -.060, 1.140, .880, "notte", "crema", (("Il Polpo", CHANGO, .110, 1.000, .210, "crema"), ("cucina salentina", OSWALD, -.215, 1.000, .130, "giallo")), z=.030)


@insegna("gallipoli_rupino_enoteca")
def f():
    """Enoteca: il calice col rubino al posto del vino: la riserva più dura della cantina."""
    strada((3.2, 1.9))
    x = -.940
    ve = liscio((.86, .93, .94), .03, 1., 0)
    a = gi(curva([(x - .320, .780), (x + .320, .780), (x + .400, .440), (x + .300, .080), (x, -.080), (x - .300, .080), (x - .400, .440)]))
    z = pannello(a, ve, .060, .030, smusso=.026)
    pannello(rett(.060, .600, .02), ve, .060, .030, x=x, y=-.400, smusso=.024)
    pannello(ovale(.300, .060, 40), ve, .070, .030, x=x, y=-.740, smusso=.026)
    f6 = ([(-.9, .25), (-.5, .6), (0, .6), (-.4, .25)], [(0, .6), (.5, .6), (.9, .25), (.4, .25)], [(-.4, .25), (0, .6), (.4, .25)], [(-.9, .25), (-.4, .25), (0, -.8)], [(-.4, .25), (.4, .25), (0, -.8)], [(.4, .25), (.9, .25), (0, -.8)])
    co = ((.92, .12, .22), (.76, .05, .14), (1., .40, .46), (.66, .03, .11), (.88, .09, .19), (.52, .02, .08))
    for k in range(6):
        pannello(gi([(x + u * .320, .340 + v * .360) for u, v in f6[k]]), liscio(co[k], .04, 1., .2), .050, z + .0005 * k, smusso=.008)
    for u, v, q in ((.500, .760, .110), (-.480, .100, .080)):
        pannello(gi([(x + u + (q if k % 2 == 0 else q * .2) * math.cos(math.pi * k / 4), v + (q if k % 2 == 0 else q * .2) * math.sin(math.pi * k / 4)) for k in range(8)]), pittura("bianco", 0), .010, .012, smusso=.002)
    targa(.660, -.060, 1.500, .900, "bordeaux", "ocra", (("Rubino", LIMELIGHT, .230, 1.160, .240, "crema"), ("Enoteca", LIMELIGHT, -.050, .900, .150, "giallo"), ("vini del Salento", YESEVA, -.300, 1.060, .115, "crema")), legno=True)


@insegna("gallipoli_pubrrik")
def f():
    """Pub: la barra dei risultati: una birra, due birre, e al terzo sorso il logo balla."""
    strada((3.2, 1.75))
    vt = liscio((.98, .66, .12), .05, 1., .1)
    for k, (x, h) in enumerate(((-1.240, .520), (-.840, .780), (-.440, 1.060))):
        y0 = -.700
        sagomato([spostata(rett(.220, h * .56, .08), x + .150, y0 + h * .46), spostata(rett(.130, h * .56 - .090, .05), x + .140, y0 + h * .46)[::-1]], .050, liscio((.84, .92, .94), .04, 1., 0), .030, .018)
        z = pannello(rett(.310, h, .04), vt, .110, .020, x=x, y=y0 + h / 2, smusso=.036)
        for s in (-1, 0, 1):
            pannello(rett(.030, h * .68, .014), pittura("crema", 0, lucido=1.), .006, z - .002, x=x + s * .080, y=y0 + h * .45, smusso=.002)
        for j, (u, q) in enumerate(((-.120, .080), (-.020, .100), (.100, .086))):
            pannello(poligono(26, q), pittura("bianco", 0, lucido=.3), .120, .024 + .002 * j, x=x + u, y=y0 + h + .020, smusso=.040)
    targa(.700, .0, 1.440, .900, "nero", "ocra", (("PUBRRIK", BANGERS, .110, 1.240, .290, "giallo"), ("birre · panini", OSWALD, -.235, 1.000, .140, "crema")), legno=True)


@insegna("gallipoli_argento")
def f():
    """Ristorante: il vassoio d'argento con la campana: sotto, a sorpresa, una sarda."""
    strada((3.2, 1.75))
    x = -.820
    ac = metallo("acciaio", .05, .08, .06)
    m = lambda p: gi(spostata(p, x - .560, -.140, 18))
    pannello(m([(.560 + .560 * math.cos(math.radians(g)), .040 + .520 * math.sin(math.radians(g))) for g in range(0, 181, 5)]), ac, .130, .020, smusso=.058)
    pannello(m(spostata(rett(1.180, .070, .03), .560, .030)), ac, .150, .018, smusso=.030)
    q = spostata([(.560, .610)], x - .560, -.140, 18)[0]
    pannello(poligono(30, .070), ac, .110, .030, x=q[0], y=q[1], smusso=.034)
    pannello(gi(curva([(x - .300, -.300), (x + .100, -.200), (x + .380, -.260), (x + .480, -.330), (x + .380, -.410), (x + .100, -.440), (x - .300, -.370)])), pittura("grigio", .03, lucido=1.), .080, .060, smusso=.032)
    pannello(gi([(x - .250, -.335), (x - .440, -.230), (x - .390, -.335), (x - .440, -.440)]), pittura("grigio", .03, lucido=1.), .050, .070, smusso=.018)
    pannello(gi(curva([(x - .260, -.300), (x + .100, -.220), (x + .300, -.260), (x + .100, -.300)])), pittura("petrolio", .0, lucido=1.), .010, .136, smusso=.003)
    sagomato([poligono(20, .036)], .004, pittura("bianco", 0), .139, .001, x + .370, -.315)
    sagomato([poligono(16, .018)], .004, pittura("nero", 0), .143, .001, x + .374, -.312)
    pannello(ovale(.700, .070, 50), ac, .110, .020, x=x, y=-.530, smusso=.032)
    targa(.740, .0, 1.360, .900, "notte", "grigio", (("Argento", YESEVA, .110, 1.140, .250, "crema"), ("cucina salentina", YESEVA, -.230, 1.080, .120, "crema")))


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


@insegna("gallipoli_self_selvice_monia")
def f():
    """Lavanderia: la lavatrice che si serve da sola: con una mano carica, con l'altra saluta."""
    strada((3.2, 1.9))
    x = -.880
    bi = pittura("bianco", .03, lucido=.8)
    z = pannello(rett(.900, 1.240, .06), bi, .130, .020, x=x, y=-.140, smusso=.044)
    pannello(rett(.820, .190, .02), pittura("celeste", .02, lucido=.6), .008, z, x=x, y=.340, smusso=.002)
    occhi(x - .060, .340, .100, .052, z + .008, (0, 0))
    pannello(poligono(24, .052), pittura("carminio", 0, lucido=.8), .030, z + .006, x=x + .300, y=.340, smusso=.012)
    sagomato([spostata(poligono(60, .360), x, -.240), spostata(poligono(60, .280), x, -.240)[::-1]], .040, metallo("acciaio", .1, .1, .08), z - .002, .015)
    zo = pannello(poligono(60, .285), pittura("azzurro", 0, lucido=1.), .008, z - .002, x=x, y=-.240, smusso=.002)
    ritaglia([gi([(x - .4, -.220), (x - .15, -.170), (x + .1, -.230), (x + .4, -.180), (x + .4, -.6), (x - .4, -.6)])], gi([(x + .270 * math.cos(math.radians(g)), -.240 + .270 * math.sin(math.radians(g))) for g in range(0, 360, 8)]), pittura("celeste", 0, lucido=1.), zo - .001, .006, .002)
    segno([(x - .140, -.330), (x, -.400), (x + .140, -.330)], .030, pittura("bianco", 0), zo + .006)
    for u, v, q in ((-.120, -.120, .044), (.060, -.090, .030), (.150, -.160, .038)):
        pannello(poligono(22, q), pittura("bianco", 0, lucido=1.), .010, zo + .004, x=x + u, y=v, smusso=.004)
    tubo([(x + .440, .060, .080), (x + .580, .160, .080), (x + .560, .460, .080)], .038, bi)
    pannello(gi(curva([(x + .500, .460), (x + .480, .620), (x + .560, .700), (x + .640, .620), (x + .620, .460)])), pittura("giallo", .02, lucido=.6), .070, .050, smusso=.028)
    tubo([(x - .440, .060, .080), (x - .540, -.060, .080), (x - .500, -.240, .110), (x - .360, -.260, .180)], .038, bi)
    pannello(gi([(x - .440, -.180), (x - .260, -.160), (x - .240, -.420), (x - .340, -.370), (x - .460, -.440)]), pittura("fucsia", .02, lucido=.1), .030, z + .040, smusso=.012)
    for u, v, q in ((-.300, .640, .070), (-.100, .760, .090), (.140, .660, .060)):
        pannello(poligono(28, q), pittura("celeste", 0, lucido=1.), .060, .030, x=x + u, y=v, smusso=.026)
    targa(.720, -.060, 1.400, .900, "azzurro", "bianco", (("Self Service", FREDOKA, .250, 1.160, .170, "bianco"), ("Monica", FREDOKA, -.000, None, .240, "giallo"), ("lavanderia · stireria", FREDOKA, -.310, 1.160, .110, "bianco")))


@insegna("gallipoli_divini_gusti")
def f():
    """Trattoria: la nuvola dell'Olimpo con gli dèi della cucina: pomodoro, fiasco e cacio con l'aureola."""
    strada((3.2, 1.85))
    bi = pittura("bianco", .02, lucido=.2)
    for k, (u, v, q) in enumerate(((-1.060, -.060, .200), (-.720, .020, .250), (-.300, -.000, .240), (.120, .040, .260), (.540, .000, .240), (.880, .010, .220), (1.160, -.080, .180))):
        pannello(poligono(40, q), bi, .100, .030 + .002 * k, x=u, y=v, smusso=.050)
    def au(x, y):
        sagomato([spostata(ovale(.150, .046, 40), x, y), spostata(ovale(.118, .024, 40), x, y)[::-1]], .024, metallo("oro", .08, .1, .08), .150, .009)
    z = pannello(ovale(.230, .200, 44), pittura("carminio", .02, lucido=1.), .120, .090, x=-.700, y=.320, smusso=.052)
    pannello(stella(-.700, .490, 5, .110, .040), pittura("verde", 0), .020, z - .010, smusso=.007)
    occhi(-.700, .340, .080, .042, z, (.006, 0))
    segno([(-.760, .240), (-.700, .215), (-.640, .240)], .018, pittura("crema", 0), z)
    au(-.700, .690)
    z = pannello(gi(curva([(-.040, .720), (.040, .720), (.050, .560), (.180, .400), (.180, .180), (-.180, .180), (-.180, .400), (-.050, .560)])), liscio((.10, .26, .12), .06, .9, 0), .120, .090, smusso=.044)
    occhi(0, .360, .070, .038, z, (0, 0))
    segno([(-.050, .270), (0, .250), (.050, .270)], .016, pittura("crema", 0), z)
    au(0, .830)
    z = pannello(gi(raccorda([(.460, .180), (1.000, .180), (1.000, .320), (.480, .480)], .03)), pittura("giallo", .02, lucido=.6), .120, .090, smusso=.030)
    for u, v, q in ((.900, .250, .034), (.560, .240, .028), (.620, .400, .024)):
        sagomato([poligono(20, q)], .003, pittura("ocra", 0), z, .001, u, v)
    occhi(.740, .320, .070, .038, z, (-.006, 0))
    segno([(.690, .235), (.740, .215), (.790, .235)], .016, pittura("marrone", 0), z)
    au(.740, .600)
    targa(0, -.520, 2.840, .700, "azzurro", "giallo", (("Divini Gusti", CINZEL, .090, 2.120, .260, "crema"), ("cucina salentina", CINZEL, -.205, 1.440, .120, "giallo")), z=.050)


@insegna("gallipoli_i_gusti_dei_borgo_antico")
def f():
    """Market: la sporta della spesa col borgo dentro: torri, cupola e una baguette per campanile."""
    strada((3.2, 1.9))
    x = -.900
    pi = granuloso((.92, .80, .56), (.80, .66, .42), 24, .004, .9)
    for k, (u, w, h, t) in enumerate(((-.380, .240, .440, 0), (-.150, .220, .640, 1), (.110, .300, .500, 2), (.380, .220, .380, 0))):
        z = pannello(rett(w, h + .300, .008), pi, .060 + .006 * k, .020, x=x + u, y=h / 2 - .150, smusso=.012)
        if t == 1:
            pannello(gi([(x + u - .130, h), (x + u + .130, h), (x + u, h + .190)]), pittura("mattone", .05), .070, .022, smusso=.020)
        elif t == 2:
            pannello(gi([(x + u + .150 * math.cos(math.radians(g)), h + .190 * math.sin(math.radians(g))) for g in range(0, 181, 9)]), pittura("verde", .04, lucido=.9), .070, .022, smusso=.030)
        else:
            for s in (-1, 0, 1):
                pannello(rett(.056, .070, .004), pi, .060 + .006 * k, .020, x=x + u + s * .084, y=h + .030, smusso=.010)
        for v in (h - .130, h - .300):
            sagomato([rett(.054, .100, .01)], .003, pittura("notte", 0), z, .001, x + u, v)
    pannello(spostata(rett(.800, .150, .07), x + .440, .440, 68), granuloso((.86, .58, .28), (.68, .40, .16), 8, .006, .7), .090, .050, smusso=.046)
    zb = pannello(gi(raccorda([(x - .560, .080), (x + .560, .080), (x + .480, -.800), (x - .480, -.800)], .04)), pittura("sabbia", .05, lucido=.1), .120, .050, smusso=.036)
    for k in range(3):
        scatola(.980 - .050 * k, .046, .004, pittura("carminio", 0), x, -.130 - .100 * k, zb, 0)
    tubo([(x - .280, -.020, zb), (x - .220, -.450, zb + .020), (x, -.600, zb + .024), (x + .220, -.450, zb + .020), (x + .280, -.020, zb)], .022, corda_())
    targa(.720, -.060, 1.400, .960, "bosco", "ocra", (("I Gusti", BERK, .270, None, .230, "giallo"), ("del Borgo Antico", BERK, -.000, 1.220, .170, "crema"), ("alimentari · casa", BERK, -.295, 1.060, .130, "giallo")), legno=True)


@insegna("gallipoli_matdra")
def f():
    """Regali: la matrioska madre coi figli in fila: il regalo che ne contiene altri tre."""
    strada((3.2, 1.9))
    def ma(x, y, q, c, k):
        z = pannello(gi(curva([(x - .200 * q, y), (x - .330 * q, .260 * q + y), (x - .280 * q, .560 * q + y), (x - .220 * q, .760 * q + y), (x - .200 * q, .960 * q + y), (x, 1.140 * q + y), (x + .200 * q, .960 * q + y), (x + .220 * q, .760 * q + y), (x + .280 * q, .560 * q + y), (x + .330 * q, .260 * q + y), (x + .200 * q, y)])), pittura(c, .02, lucido=.9), .110, .014 + .004 * k, smusso=.050 * min(1, q + .15))
        pannello(ovale(.145 * q, .150 * q, 36), pittura("salmone", 0, lucido=.4), .006, z - .001, x=x, y=y + .880 * q, smusso=.002)
        for s in (-1, 1):
            pannello(gi([(x + s * u * q, y + v * q) for u, v in curva([(0, 1.020), (.110, .980), (.130, .880), (.060, .950)])]), pittura("marrone", 0), .006, z + .005 + (.001 if s > 0 else 0), smusso=.001)
            sagomato([poligono(14, .020 * q)], .003, pittura("nero", 0), z + .005, .0005, x + s * .055 * q, y + .880 * q)
        segno([(x - .040 * q, y + .810 * q), (x, y + .795 * q), (x + .040 * q, y + .810 * q)], .016 * q, pittura("carminio", 0), z + .005)
        zg = pannello(ovale(.190 * q, .230 * q, 36), pittura("crema", 0, lucido=.6), .006, z - .001, x=x, y=y + .360 * q, smusso=.002)
        for g in range(5):
            pannello(poligono(20, .056 * q), pittura("carminio", 0), .005, zg + .0003 * g, x=x + .076 * q * math.cos(math.radians(72 * g + 18)), y=y + (.380 + .076 * math.sin(math.radians(72 * g + 18))) * q, smusso=.001)
        pannello(poligono(18, .040 * q), pittura("giallo", 0), .006, zg + .002, x=x, y=y + .380 * q, smusso=.001)
        for s in (-1, 1):
            pannello(gi([(x + s * u * q, y + v * q) for u, v in curva([(0, .250), (.090, .290), (.140, .230), (.060, .210)])]), pittura("verde", 0), .005, zg + (.0005 if s > 0 else 0), smusso=.001)
    ma(-1.060, -.840, 1.380, "carminio", 3)
    ma(-.420, -.840, .900, "azzurro", 2)
    ma(.010, -.840, .600, "ocra", 1)
    ma(.300, -.840, .400, "verde", 0)
    targa(.500, .260, 1.720, .880, "viola", "giallo", (("Matdra", LOBSTER, .110, 1.260, .300, "giallo"), ("idee regalo", LOBSTER, -.235, .940, .140, "crema")))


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


@insegna("gallipoli_la_spulidate")
def f():
    """Trattoria: la scopa che ha appena spulito il piatto: resta una briciola, e sa di doverla prendere."""
    strada((3.2, 1.8))
    x = -.820
    zp = pannello(ovale(.620, .620, 70), pittura("bianco", .0, lucido=1.), .060, .014, x=x, y=-.080, smusso=.024)
    sagomato([spostata(poligono(60, .440), x, -.080), spostata(poligono(60, .415), x, -.080)[::-1]], .008, pittura("azzurro", 0, lucido=1.), zp, .002)
    m = lambda p: gi(spostata(p, x + .100, .060, 218))
    le = vero("oak_veneer_01", .5, tinge=(.76, .52, .30), luce=1.1)
    pannello(m(spostata(rett(.900, .062, .028), -.500, 0)), le, .060, zp + .020, smusso=.026)
    pa = granuloso((.90, .72, .32), (.74, .52, .18), 20, .010, .9)
    pannello(m([(-.060, .080), (.080, .120), (.400, .250), (.440, -.250), (.080, -.120), (-.060, -.080)]), pa, .080, zp + .012, smusso=.030)
    for k in range(7):
        a = spostata([(.060, -.090 + .030 * k), (.430, -.220 + .073 * k)], x + .100, .060, 218)
        tubo([(*a[0], zp + .092), (*a[1], zp + .088)], .007, pittura("marrone", 0), morbido=False)
    pannello(m(spostata(rett(.060, .250, .02), .050, 0)), pittura("carminio", 0, lucido=.6), .096, zp + .010, smusso=.014)
    X, Y = x + .300, -.260
    pannello(poligono(9, .070), granuloso((.84, .58, .30), (.68, .42, .18), 10, .006, .8), .050, zp, x=X, y=Y, smusso=.022)
    occhi(X, Y + .010, .030, .020, zp + .050, (-.003, .003))
    for u, v, q in ((-.260, .260, .080), (.060, -.460, .070)):
        pannello(gi([(x + u + (q if k % 2 == 0 else q * .2) * math.cos(math.pi * k / 4), v + (q if k % 2 == 0 else q * .2) * math.sin(math.pi * k / 4)) for k in range(8)]), pittura("giallo", 0), .008, zp, smusso=.002)
    targa(.720, .0, 1.400, .900, "bosco", "crema", (("La Spulidate", OLEO, .110, 1.240, .230, "crema"), ("cucina salentina", OLEO, -.225, 1.100, .130, "giallo")), legno=True)


@insegna("gallipoli_il_cantone_blu")
def f():
    """Ristorante: lo spigolo di palazzo tutto blu, col balcone, il lampione e la targa della via."""
    strada((3.2, 1.9))
    x = -.920
    bl = pittura("blu", .08, lucido=.2)
    az = pittura("azzurro", .08, lucido=.2)
    pi = granuloso((.92, .80, .56), (.80, .66, .42), 24, .004, .9)
    pannello(gi([(x, -.840), (x, .700), (x - .540, .560), (x - .540, -.700)]), az, .060, .012, smusso=.008)
    pannello(gi([(x, -.840), (x + .540, -.700), (x + .540, .560), (x, .700)]), bl, .061, .012, smusso=.008)
    for k in range(7):
        pannello(rett(.170 if k % 2 else .120, .200, .01), pi, .080, .012, x=x, y=-.720 + .212 * k, smusso=.014)
    pannello(gi([(x, .690), (x + .580, .540), (x + .580, .640), (x, .810), (x - .580, .640), (x - .580, .540)]), pi, .100, .014, smusso=.022)
    for s in (-1, 1):
        q = lambda u, v: (x + s * u, v - u * .26)
        pannello(gi([q(.200, .060), q(.400, .060), q(.400, .480), q(.200, .480)]), pittura("crema", .03), .012, .072, smusso=.004)
        pannello(gi([q(.225, .070), q(.375, .070), q(.375, .455), q(.225, .455)]), pittura("bosco", .04), .012, .082, smusso=.003)
        pannello(gi([q(.140, .000), q(.460, .000), q(.460, .060), q(.140, .060)]), pi, .060, .072, smusso=.012)
        for k in range(6):
            a, b = q(.160 + .056 * k, .060), q(.160 + .056 * k, .220)
            tubo([(*a, .124), (*b, .124)], .007, pittura("nero", 0), morbido=False)
        a, b = q(.140, .225), q(.460, .225)
        tubo([(*a, .124), (*b, .124)], .011, pittura("nero", 0), morbido=False)
        pannello(gi([q(.200, -.620), q(.400, -.620), q(.400, -.240), q(.300, -.170), q(.200, -.240)]), pittura("notte", 0), .006, .072, smusso=.002)
    targa(.700, -.060, 1.440, .880, "blu", "bianco", (("Il Cantone Blu", YESEVA, .110, 1.260, .190, "bianco"), ("cucina salentina", YESEVA, -.215, 1.140, .120, "giallo")))


@insegna("gallipoli_del_mer")
def f():
    """Café: il cavalluccio marino attaccato al cucchiaino, che gira il caffè come una giostra."""
    strada((3.2, 1.9))
    x = -.940
    ac = metallo("acciaio", .1, .08, .08)
    pannello(spostata(rett(.050, 1.300, .022), x + .020, .180, 0), ac, .050, .030, smusso=.020)
    pannello(ovale(.080, .050, 24), ac, .056, .029, x=x + .020, y=.820, smusso=.022)
    figura_("seahorse", x + .060, .360, .080, .620, pittura("arancio", .02, lucido=.8), d=.060)
    ce = pittura("bianco", .02, lucido=1.)
    sagomato([spostata(ovale(.170, .160, 32), x + .440, -.440), spostata(ovale(.100, .096, 32), x + .430, -.440)[::-1]], .060, ce, .060, .020)
    z = pannello(gi(curva([(x - .430, -.180), (x + .430, -.180), (x + .400, -.460), (x + .220, -.700), (x - .220, -.700), (x - .400, -.460)])), ce, .140, .060, smusso=.054)
    for j, y in enumerate((-.340, -.440)):
        tubo([(x - .340 + .020 * j + (.680 - .040 * j) * k / 14, y + .018 * math.sin(k * 1.35), z - .004) for k in range(15)], .014, pittura("azzurro", 0))
    pannello(ovale(.560, .050, 44), ce, .130, .050, x=x, y=-.780, smusso=.022)
    targa(.680, -.040, 1.480, .900, "azzurro", "crema", (("Del Mar", LECKERLI, .110, 1.120, .290, "crema"), ("cucina salentina", OSWALD, -.235, 1.120, .135, "giallo")))


@insegna("gallipoli_caro")
def f():
    """Bar: il conto appeso, lungo lungo: «Carò, è troppo». Ma c'è scritto solo un caffè."""
    strada((3.2, 1.9))
    x = -.960
    pannello(rett(.700, .130, .05), pittura("nero", .04, lucido=.5), .100, .014, x=x, y=.780, smusso=.030)
    a = [(x - .290, .760), (x + .290, .760)] + [(x + .290 - .580 * k / 14, -.820 + .050 * (k % 2)) for k in range(15)]
    z = pannello(gi(a), pittura("bianco", .02, lucido=.1), .020, .050, smusso=.003)
    piatta("CONTO", OSWALD, x, .600, z, .400, .100, pittura("nero", 0), peso=600)
    for k, (t, p) in enumerate((("CAFFÈ", "1"), ("SOLE", "0"), ("MARE", "0"), ("SIMPATIA", "0"), ("SEDIA", "0"))):
        piatta(t, OSWALD, x - .110, .430 - .160 * k, z, None, .078 if k else .094, pittura("ardesia", 0))
        piatta(p, OSWALD, x + .220, .430 - .160 * k, z, None, .078, pittura("ardesia", 0))
    scatola(.480, .010, .003, pittura("nero", 0), x, -.320, z, 0)
    piatta("TOT. 1", OSWALD, x, -.450, z, .400, .110, pittura("carminio", 0), peso=600)
    sagomato([spostata(poligono(40, .130), x + .120, -.650), spostata(poligono(40, .112), x + .120, -.650)[::-1]], .003, pittura("mattone", 0), z, .0005)
    targa(.620, -.040, 1.600, .900, "giallo", "nero", (("Carò", PAYTONE, .110, None, .320, "nero"), ("caffè · aperitivi", PAYTONE, -.240, 1.300, .135, "carminio")))


@insegna("gallipoli_la_vinaiglette")
def f():
    """Ristorante: olio e aceto che ballano il lento: si sa che non si mescolano, ma ci provano."""
    strada((3.2, 1.9))
    for k, (x, c, t, g) in enumerate(((-1.160, (.86, .74, .16), "olio", -8), (-.640, (.42, .06, .12), "aceto", 8))):
        m = lambda p: gi(spostata(p, x, -.100, g))
        z = pannello(m(curva([(-.060, .600), (.060, .600), (.070, .340), (.230, .120), (.240, -.560), (-.240, -.560), (-.230, .120), (-.070, .340)])), liscio(c, .04, 1., .05), .120, .030 + .004 * k, smusso=.050)
        pannello(m(spostata(rett(.150, .150, .03), 0, .670)), vero("oak_veneer_01", .3, tinge=(.72, .48, .26)), .100, .034, smusso=.034)
        q = lambda u, v: spostata([(u, v)], x, -.100, g)[0]
        for s in (-1, 1):
            o = q(s * .078, .060)
            sagomato([poligono(22, .046)], .005, pittura("bianco", 0), z, .001, *o)
            sagomato([poligono(18, .024)], .004, pittura("nero", 0), z + .005, .001, o[0] + .010 * (1 - 2 * k), o[1])
        segno([q(-.070, -.060), q(0, -.090), q(.070, -.060)], .020, pittura("crema", 0), z)
        pannello(m(spostata(rett(.340, .190, .02), 0, -.330)), pittura("crema", .02), .010, z - .004, smusso=.003)
        o = q(0, -.330)
        piatta(t, BERK, o[0], o[1], z + .006, .240, .090, pittura("nero", 0), gradi=g)
    ne = pittura("nero", 0, lucido=.5)
    tubo([(-.980, -.100, .160), (-.900, -.020, .170), (-.820, -.100, .164)], .022, ne)
    pannello(gi(spostata([(0, -.030), (-.060, .050), (-.030, .080), (0, .060), (.030, .080), (.060, .050)], -.900, .620)), pittura("carminio", 0), .030, .020, smusso=.010)
    targa(.700, -.040, 1.440, .900, "oliva", "crema", (("La Vinaigrette", LOBSTER, .110, 1.300, .220, "crema"), ("cucina salentina", LOBSTER, -.220, 1.100, .130, "giallo")))


@insegna("gallipoli_matle")
def f():
    """Ristorante: la chioccia seduta sulla pentola: cova il sugo della domenica."""
    strada((3.2, 1.9))
    x = -.800
    ro = pittura("terracotta", .03, lucido=.4)
    pannello(gi(curva([(x + .300, .100), (x + .560, .420), (x + .580, .640), (x + .420, .600), (x + .360, .440), (x + .180, .300)])), pittura("mattone", .03, lucido=.5), .080, .020, smusso=.034)
    z = pannello(gi(curva([(x - .380, .720), (x - .200, .740), (x - .120, .520), (x + .100, .340), (x + .440, .260), (x + .460, -.040), (x + .240, -.200), (x - .240, -.200), (x - .440, .020), (x - .480, .380), (x - .500, .600)])), ro, .130, .030, smusso=.056)
    pannello(gi(curva([(x - .080, .200), (x + .200, .220), (x + .400, .080), (x + .200, -.040), (x - .020, .020)])), pittura("mattone", .03, lucido=.5), .040, z - .012, smusso=.018)
    for k, (u, v) in enumerate(((-.420, .760), (-.320, .810), (-.220, .770))):
        pannello(poligono(22, .060), pittura("carminio", 0, lucido=.8), .060, .050 + .001 * k, x=x + u, y=v, smusso=.026)
    pannello(gi([(x - .480, .640), (x - .640, .560), (x - .470, .500)]), pittura("giallo", 0, lucido=.7), .070, .050, smusso=.022)
    pannello(ovale(.040, .066, 20), pittura("carminio", 0, lucido=.8), .040, .110, x=x - .460, y=.430, smusso=.018)
    sagomato([poligono(24, .050)], .005, pittura("bianco", 0), z, .001, x - .330, .590)
    sagomato([poligono(20, .026)], .004, pittura("nero", 0), z + .005, .001, x - .340, .590)
    ac = metallo("rame", .15, .1, .08)
    for s in (-1, 1):
        sagomato([spostata(rett(.240, .160, .06), x + s * .600, -.340), spostata(rett(.150, .076, .03), x + s * .600, -.340)[::-1]], .050, ac, .060, .020)
    pannello(gi(raccorda([(x - .560, -.180), (x + .560, -.180), (x + .520, -.820), (x - .520, -.820)], .10)), ac, .150, .050, smusso=.056)
    pannello(rett(1.180, .070, .03), ac, .170, .050, x=x, y=-.170, smusso=.030)
    targa(.780, -.040, 1.280, .900, "bordeaux", "crema", (("Matre", SHRIK, .110, 1.120, .290, "crema"), ("cucina salentina", OSWALD, -.235, 1.080, .135, "giallo")), legno=True)


@insegna("gallipoli_il_ghioddone")
def f():
    """Ristorante: il gatto col tovagliolo al collo: del pesce sono rimaste solo le lische."""
    strada((3.2, 1.9))
    x = -.900
    gr = pittura("ardesia", .03, lucido=.3)
    for s in (-1, 1):
        pannello(gi([(x + s * .120, .580), (x + s * .400, .840), (x + s * .420, .400)]), gr, .080, .020, smusso=.026)
        pannello(gi([(x + s * .210, .590), (x + s * .360, .730), (x + s * .370, .480)]), pittura("rosa", 0), .010, .096, smusso=.003)
    pannello(gi(raccorda([(x - .460, -.560), (x - .300, -.120), (x + .300, -.120), (x + .460, -.560)], .05)), gr, .080, .014, smusso=.030)
    z = pannello(ovale(.460, .400, 60), gr, .130, .030, x=x, y=.300, smusso=.056)
    for s in (-1, 1):
        sagomato([poligono(30, .096)], .006, pittura("giallo", 0), z, .001, x + s * .170, .390)
        sagomato([ovale(.026, .072, 22)], .005, pittura("nero", 0), z + .006, .001, x + s * .166, .392)
        pannello(ovale(.120, .090, 28), pittura("crema", .0, lucido=.2), .030, z - .006, x=x + s * .080, y=.170, smusso=.014)
        for k in range(2):
            tubo([(x + s * .200, .190 - .040 * k, z + .010), (x + s * .520, .230 - .110 * k, z - .030)], .007, pittura("crema", 0), morbido=False)
    pannello(gi([(x - .050, .250), (x + .050, .250), (x, .190)]), pittura("rosa", 0), .020, z + .020, smusso=.006)
    pannello(gi(curva([(x - .050, .080), (x + .050, .080), (x + .050, .000), (x, -.030), (x - .050, .000)])), pittura("carminio", 0, lucido=.8), .020, z - .010, smusso=.007)
    pannello(gi([(x - .320, -.090), (x + .320, -.090), (x, -.560)]), stoffa("crema"), .040, .100, smusso=.016)
    pannello(ovale(.620, .130, 54), pittura("bianco", .02, lucido=1.), .150, .030, x=x, y=-.700, smusso=.044)
    figura_("fishbone", x, -.700, .180, .400, pittura("ardesia", 0), d=.014)
    targa(.700, -.040, 1.440, .900, "arancio", "crema", (("Il Ghiottone", PAYTONE, .110, 1.260, .190, "crema"), ("cucina salentina", PAYTONE, -.220, 1.160, .125, "bordeaux")))


@insegna("gallipoli_il_pettorino")
def f():
    """Ristorante: le pettole che saltano dal pentolone dell'olio: l'ultima ha preso il sole per sé."""
    strada((3.2, 1.9))
    x = -.800
    pe = granuloso((.92, .68, .32), (.76, .46, .14), 8, .012, .7)
    for k, (u, v, q) in enumerate(((-.440, .060, .130), (-.200, .100, .150), (.060, .080, .140), (.320, .090, .150), (.500, .040, .110), (-.360, .380, .120), (.020, .420, .130), (.380, .400, .120), (-.160, .680, .110), (.240, .720, .120))):
        a = [(x + u + q * (1 + .10 * math.sin(3 * t + k) + .05 * math.sin(7 * t + 2 * k)) * math.cos(t), v + q * (1 + .10 * math.sin(3 * t + k) + .05 * math.sin(7 * t + 2 * k)) * math.sin(t)) for t in [2 * math.pi * i / 36 for i in range(36)]]
        z = pannello(gi(a), pe, .120, .040 + .003 * k, smusso=.046)
        if k in (6, 9):
            occhi(x + u, v + .020, .044, .028, z, (0, .003))
            segno([(x + u - .040, v - .040), (x + u, v - .060), (x + u + .040, v - .040)], .012, pittura("marrone", 0), z)
    for u, v in ((-.500, .300), (-.060, .260), (.200, .280), (.540, .260)):
        pannello(goccia(0, 0, .080, .046, 90), pittura("giallo", 0, lucido=1.), .030, .020, x=x + u, y=v, smusso=.013)
    fe = pittura("nero", .05, lucido=.6)
    for s in (-1, 1):
        sagomato([spostata(poligono(30, .110), x + s * .620, -.120), spostata(poligono(30, .066), x + s * .620, -.120)[::-1]], .040, fe, .050, .016)
    pannello(gi(curva([(x - .600, -.060), (x, -.050), (x + .600, -.060), (x + .560, -.400), (x + .320, -.680), (x, -.740), (x - .320, -.680), (x - .560, -.400)])), fe, .150, .060, smusso=.056)
    pannello(rett(1.260, .080, .03), fe, .170, .060, x=x, y=-.060, smusso=.032)
    targa(.780, -.040, 1.280, .900, "mattone", "crema", (("La Pettola", LECKERLI, .110, 1.160, .250, "crema"), ("cucina salentina", OSWALD, -.225, 1.080, .135, "giallo")), legno=True)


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


@insegna("gallipoli_sandave_by_tequila")
def f():
    """Ristorante: la bottiglia di tequila col sombrero, e il limone che le fa da maracas."""
    strada((3.2, 1.9))
    x = -.900
    z = pannello(gi(curva([(x - .070, .420), (x + .070, .420), (x + .080, .220), (x + .290, .020), (x + .300, -.780), (x - .300, -.780), (x - .290, .020), (x - .080, .220)])), liscio((.92, .72, .26), .04, 1., .05), .130, .030, smusso=.054)
    zc = pannello(rett(.560, .380, .02), pittura("crema", .03), .010, z - .004, x=x, y=-.480, smusso=.003)
    figura_("cactus", x, -.480, zc, .220, pittura("verde", 0), d=.008)
    for s in (-1, 1):
        sagomato([poligono(24, .054)], .005, pittura("bianco", 0), z, .001, x + s * .100, -.080)
        sagomato([poligono(18, .028)], .004, pittura("nero", 0), z + .005, .001, x + s * .100, -.082)
        pannello(gi([(x + s * u, v) for u, v in curva([(0, -.180), (.090, -.150), (.190, -.190), (.230, -.130), (.180, -.240), (.060, -.235)])]), pittura("nero", 0, lucido=.5), .020, z + (.001 if s > 0 else 0), smusso=.007)
    pg = granuloso((.92, .74, .36), (.76, .54, .20), 20, .006, .9)
    pannello(gi(curva([(x - .170, .440), (x - .130, .700), (x, .800), (x + .130, .700), (x + .170, .440)])), pg, .120, .040, smusso=.046)
    zs = pannello(gi(curva([(x - .600, .520), (x - .520, .380), (x, .320), (x + .520, .380), (x + .600, .520), (x + .440, .440), (x, .410), (x - .440, .440)])), pg, .160, .042, smusso=.030)
    for k in range(9):
        u = -.400 + .100 * k
        pannello(poligono(14, .022), pittura(("carminio", "verde", "azzurro")[k % 3], 0), .010, zs - .004, x=x + u, y=.368 + .30 * u * u, smusso=.004)
    pannello(rett(.290, .060, .01), pittura("carminio", 0), .010, .158, x=x, y=.520, smusso=.003)
    X, Y = x + .480, -.060
    tubo([(X - .060, Y - .220, .090), (X, Y, .090)], .022, vero("oak_veneer_01", .3, tinge=(.72, .50, .28)), morbido=False)
    pannello(poligono(40, .150), pittura("verde", 0, lucido=.6), .070, .070, x=X, y=Y + .080, smusso=.024)
    zl = pannello(poligono(40, .125), pittura("crema", 0), .005, .139, x=X, y=Y + .080, smusso=.001)
    for k in range(8):
        pannello(gi([(X + q * math.cos(math.radians(45 * k + g)), Y + .080 + q * math.sin(math.radians(45 * k + g))) for q, g in ((.020, 22), (.108, 5), (.114, 22), (.108, 40))]), pittura("salvia", 0, lucido=1.), .006, zl, smusso=.002)
    targa(.740, -.060, 1.300, .920, "bosco", "giallo", (("Sandavè", SANCREEK, .250, 1.080, .240, "giallo"), ("by Tequila", SANCREEK, -.010, .900, .160, "crema"), ("cucina salentina", OSWALD, -.310, 1.040, .125, "giallo")), legno=True)


@insegna("gallipoli_karis")
def f():
    """Bar: il cocktail in equilibrio sulla conchiglia, con l'ombrellino e l'oliva che fa il bagno."""
    strada((3.2, 1.9))
    x = -.900
    ve = liscio((.84, .93, .94), .03, 1., 0)
    z = pannello(gi(raccorda([(x - .500, .480), (x + .500, .480), (x + .040, -.020), (x - .040, -.020)], .03)), ve, .060, .030, smusso=.022)
    zq = pannello(gi(raccorda([(x - .370, .390), (x + .370, .390), (x + .020, .030), (x - .020, .030)], .03)), pittura("fucsia", 0, lucido=1.), .010, z - .001, smusso=.004)
    pannello(rett(.050, .440, .02), ve, .060, .030, x=x, y=-.220, smusso=.022)
    pannello(ovale(.260, .046, 36), ve, .070, .030, x=x, y=-.440, smusso=.020)
    zo = pannello(ovale(.110, .090, 30), pittura("verde", 0, lucido=.8), .050, zq - .004, x=x - .040, y=.300, smusso=.022)
    occhi(x - .050, .320, .036, .024, zo, (.003, 0))
    sagomato([poligono(16, .022)], .006, pittura("carminio", 0), zo - .004, .002, x + .050, .300)
    tubo([(x + .080, .160, zq + .010), (x + .360, .800, zq)], .012, vero("oak_veneer_01", .3, tinge=(.74, .52, .30)), morbido=False)
    for k in range(6):
        g0 = 30 * k
        pannello(gi(spostata([(0, .020)] + [(.300 * math.cos(math.radians(g)), .190 * math.sin(math.radians(g))) for g in range(g0, g0 + 31, 6)], x + .300, .640, -24)), pittura("giallo" if k % 2 else "arancio", 0, lucido=.3), .030, zq + .012 + .0006 * k, smusso=.008)
    co = pittura("salmone", .02, lucido=.9)
    pannello(rett(.240, .090, .03), co, .090, .024, x=x, y=-.800, smusso=.030)
    b = [(x, -.800)] + [(x + (.520 + .030 * math.cos(math.radians(g * 12))) * math.cos(math.radians(g)), -.800 + (.340 + .020 * math.cos(math.radians(g * 12))) * math.sin(math.radians(g))) for g in range(6, 175, 4)]
    zc = pannello(gi(b), co, .110, .026, smusso=.036)
    for g in range(20, 161, 20):
        tubo([(x + .060 * math.cos(math.radians(g)), -.780 + .04 * math.sin(math.radians(g)), zc - .004), (x + .450 * math.cos(math.radians(g)), -.800 + .290 * math.sin(math.radians(g)), zc - .008)], .010, pittura("crema", 0), morbido=False)
    targa(.700, -.040, 1.440, .880, "fucsia", "crema", (("Karis", DAFOE, .110, 1.100, .300, "crema"), ("caffè · aperitivi", OSWALD, -.235, 1.080, .135, "giallo")))


@insegna("gallipoli_brigandi")
def f():
    """Ristorante: il peperone brigante: cappellaccio, fazzoletto e due spiedini incrociati."""
    strada((3.2, 1.9))
    x = -.900
    for s in (-1, 1):
        g = 90 + s * 42
        m = lambda p: gi(spostata(p, x, -.280, g))
        pannello(m(spostata(rett(1.300, .026, .012), 0, 0)), metallo("acciaio", .1, .1, .1), .030, .020 + .002 * s, smusso=.011)
        for k, c in enumerate(("carminio", "giallo", "verde", "mattone")):
            pannello(m(spostata(rett(.100, .140, .03), -.600 + .115 * k, 0)), pittura(c, .03, lucido=.7), .070, .016 + .001 * k, smusso=.026)
    z = pannello(gi(curva([(x - .320, .220), (x, .260), (x + .320, .220), (x + .380, -.160), (x + .260, -.560), (x + .100, -.700), (x, -.640), (x - .100, -.700), (x - .260, -.560), (x - .380, -.160)])), pittura("carminio", .02, lucido=1.), .140, .050, smusso=.058)
    occhi(x, .060, .140, .060, z, (.010, 0))
    for s in (-1, 1):
        segno([(x + s * .060, .130), (x + s * .230, .180)], .030, pittura("nero", 0), z)
    pannello(gi(raccorda([(x - .350, -.060), (x, -.090), (x + .350, -.060), (x + .300, -.260), (x, -.520), (x - .300, -.260)], .03)), pittura("bosco", .02, lucido=.1), .024, z - .008, smusso=.009)
    for u, v in ((-.200, -.160), (0, -.180), (.200, -.160), (-.100, -.280), (.100, -.280), (0, -.390)):
        sagomato([poligono(16, .022)], .004, pittura("crema", 0), z + .016, .001, x + u, v)
    ne = pittura("nero", .04, lucido=.3)
    pannello(gi(curva([(x - .200, .300), (x - .120, .760), (x + .060, .840), (x + .200, .300)])), ne, .130, .050, smusso=.046)
    pannello(gi(curva([(x - .560, .360), (x - .300, .230), (x, .200), (x + .300, .230), (x + .560, .360), (x + .300, .330), (x, .310), (x - .300, .330)])), ne, .170, .050, smusso=.032)
    pannello(rett(.380, .060, .01), pittura("carminio", 0), .010, .176, x=x, y=.380, smusso=.003)
    pannello(gi(curva([(x + .140, .380), (x + .220, .640), (x + .420, .780), (x + .340, .560), (x + .200, .370)])), pittura("crema", .02), .030, .180, smusso=.012)
    targa(.700, -.060, 1.440, .880, "cacao", "ocra", (("Briganti", SANCREEK, .110, 1.240, .280, "giallo"), ("cucina salentina", SANCREEK, -.225, 1.140, .130, "crema")), legno=True)


@insegna("gallipoli_saponelia")
def f():
    """Pub: la saponetta che fa la schiuma nel boccale: pulizia interna garantita."""
    strada((3.2, 1.9))
    x = -.920
    sagomato([spostata(rett(.360, .560, .14), x + .400, -.380), spostata(rett(.220, .410, .09), x + .390, -.380)[::-1]], .070, liscio((.84, .92, .94), .04, 1., 0), .040, .026)
    z = pannello(rett(.760, .980, .06), liscio((.98, .66, .12), .05, 1., .1), .130, .030, x=x, y=-.360, smusso=.048)
    for s in (-1, 0, 1):
        pannello(rett(.060, .600, .028), pittura("giallo", 0, lucido=1.), .008, z - .002, x=x + s * .220, y=-.460, smusso=.003)
    r = random.Random(9)
    for k in range(16):
        u = -.400 + .800 * (k % 8) / 7
        pannello(poligono(28, r.uniform(.090, .140)), pittura("bianco", 0, lucido=.8), .130, .036 + .002 * k, x=x + u, y=.120 + .130 * (k // 8) + r.uniform(-.02, .03), smusso=.050)
    m = lambda p: gi(spostata(p, x - .020, .500, 14))
    zs = pannello(m(rett(.680, .360, .14)), pittura("rosa", .02, lucido=.9), .130, .070, smusso=.054)
    pannello(m(rett(.520, .210, .08)), pittura("salmone", 0, lucido=.9), .006, zs - .001, smusso=.002)
    q = lambda u, v: spostata([(u, v)], x - .020, .500, 14)[0]
    for s in (-1, 1):
        o = q(s * .110, .030)
        sagomato([poligono(24, .046)], .005, pittura("bianco", 0), zs + .005, .001, *o)
        sagomato([poligono(18, .024)], .004, pittura("nero", 0), zs + .010, .001, *o)
    segno([q(-.090, -.040), q(0, -.080), q(.090, -.040)], .022, pittura("bordeaux", 0), zs + .005)
    for u, v, c in ((.480, .560, .070), (.560, .360, .046), (-.500, .400, .060), (.420, .780, .050), (-.440, .720, .080)):
        pannello(poligono(28, c), pittura("celeste", 0, lucido=1.), .050, .020, x=x + u, y=v, smusso=.022)
    targa(.740, -.060, 1.320, .880, "petrolio", "crema", (("Saponeria", LILITA, .110, 1.140, .240, "crema"), ("birre · panini", LILITA, -.225, .960, .140, "giallo")))


@insegna("gallipoli_amu_pesce_restaurant_store")
def f():
    """Ristorante: l'amo che ha pescato un cuore di scaglie: chi ama pesce, abbocca."""
    strada((3.2, 1.9))
    x = -.920
    ac = metallo("acciaio", .08, .1, .08)
    tubo([(x + .300, .860, .060), (x + .300, .300, .060), (x + .290, -.300, .060), (x + .180, -.620, .060), (x - .060, -.740, .060), (x - .300, -.620, .060), (x - .380, -.400, .060), (x - .370, -.260, .060)], .042, ac)
    sagomato([spostata(poligono(30, .080), x + .300, .800), spostata(poligono(30, .042), x + .300, .800)[::-1]], .040, ac, .040, .014)
    pannello(gi([(x - .440, -.300), (x - .370, -.120), (x - .250, -.360), (x - .350, -.310)]), ac, .060, .040, smusso=.020)
    cu = lambda q: gi([(x - .060 + q * .031 * 16 * math.sin(t) ** 3, .060 + q * .031 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [2 * math.pi * k / 60 for k in range(60)]])
    z = pannello(cu(1.), pittura("azzurro", .02, lucido=.9), .110, .090, smusso=.044)
    c = cu(.84)
    for j in range(7):
        for i in range(8):
            u, v = x - .060 - .490 + .140 * i + (.070 if j % 2 else 0), .400 - .110 * j
            ritaglia([spostata(poligono(24, .068), u, v)], c, pittura(("celeste", "petrolio", "menta")[(i + j) % 3], 0, lucido=1.), z + .0006 * (7 - j), .008, .002)
    targa(.700, -.060, 1.440, .940, "blu", "crema", (("Amu Pesce", OLEO, .260, 1.220, .230, "crema"), ("Restaurant & Store", OSWALD, .010, 1.160, .130, "giallo"), ("cucina salentina", OLEO, -.290, 1.060, .130, "crema")))


@insegna("gallipoli_amo")
def f():
    """Ristorante: la parola «amo» scritta con l'amo da pesca: la «o» è il galleggiante."""
    strada((3.2, 1.9))
    nt = pittura("carminio", .02, lucido=.9)
    y = .180
    sagomato([spostata(poligono(50, .320), -.980, y), spostata(poligono(50, .180), -.980, y)[::-1]], .100, nt, .020, .036)
    ac = metallo("acciaio", .08, .1, .08)
    tubo([(-.640, .480, .090), (-.640, .300, .090), (-.640, -.040, .090), (-.560, -.170, .090), (-.420, -.140, .090), (-.370, -.010, .090)], .062, ac)
    sagomato([spostata(poligono(30, .096), -.640, .540), spostata(poligono(30, .050), -.640, .540)[::-1]], .050, ac, .065, .018)
    pannello(gi([(-.450, -.030), (-.360, .130), (-.290, -.070), (-.360, -.020)]), ac, .060, .070, smusso=.020)
    m = [(-.100, -.140), (-.100, .480), (.040, .480), (.040, .400), (.160, .490), (.290, .470), (.360, .380), (.480, .490), (.640, .480), (.730, .360), (.730, -.140), (.590, -.140), (.590, .310), (.540, .360), (.460, .340), (.390, .250), (.390, -.140), (.250, -.140), (.250, .310), (.200, .360), (.120, .340), (.040, .250), (.040, -.140)]
    pannello(gi(raccorda(m, .022)), nt, .100, .020, smusso=.034)
    X = 1.120
    pannello(rett(.044, .300, .018), pittura("nero", 0), .060, .030, x=X, y=.600, smusso=.018)
    pannello(gi([(X + .320 * math.cos(math.radians(g)), y + .020 + .320 * math.sin(math.radians(g))) for g in range(0, 181, 5)]), pittura("bianco", .02, lucido=1.), .110, .020, smusso=.044)
    pannello(gi([(X + .320 * math.cos(math.radians(g)), y - .010 + .320 * math.sin(math.radians(g))) for g in range(180, 361, 5)]), nt, .110, .020, smusso=.044)
    targa(0, -.560, 2.820, .500, "petrolio", "crema", (("cucina salentina", OLEO, .0, 2.000, .220, "crema"),))


@insegna("gallipoli_ritlo_restaurant")
def f():
    """Ristorante: il giradischi con la pizza sul piatto: gira a 33, come la cucina della nonna."""
    strada((3.2, 1.85))
    x = -.800
    z = pannello(rett(1.300, 1.160, .05), vero("lacquered_cherry_wood", .8, tinge=(.58, .32, .16), lucido=.6), .100, .014, x=x, smusso=.030)
    z = pannello(rett(1.180, 1.040, .03), pittura("crema", .04, lucido=.5), .012, z - .002, x=x, smusso=.004)
    X = x - .110
    zd = pannello(poligono(70, .470), pittura("nero", .02, lucido=.9), .030, z, x=X, y=0, smusso=.010)
    zc = pannello(poligono(60, .420), granuloso((.88, .60, .26), (.64, .36, .12), 7, .008, .8), .050, zd - .002, x=X, y=0, smusso=.022)
    zs = pannello(poligono(60, .350), granuloso((.84, .22, .08), (.70, .14, .04), 14, .003, .4), .008, zc - .002, x=X, y=0, smusso=.002)
    for q in (.300, .240, .180):
        tubo([(X + q * math.cos(math.radians(g)), q * math.sin(math.radians(g)), zs) for g in range(0, 360, 12)], .005, pittura("bordeaux", 0), chiuso=True)
    for g, q in ((20, .260), (100, .230), (165, .270), (230, .240), (300, .260)):
        pannello(spostata(ovale(.070, .050, 20), X + q * math.cos(math.radians(g)), q * math.sin(math.radians(g)), g), pittura("crema", 0, lucido=.6), .014, zs, smusso=.006)
    zl = pannello(poligono(40, .120), pittura("giallo", 0, lucido=.6), .016, zs, x=X, y=0, smusso=.003)
    pannello(poligono(16, .022), metallo("acciaio", .1), .026, zl, x=X, y=0, smusso=.008)
    ac = metallo("acciaio", .1, .1, .08)
    pannello(poligono(34, .100), ac, .050, z, x=x + .460, y=.360, smusso=.020)
    tubo([(x + .460, .360, z + .070), (x + .460, -.060, z + .084), (x + .250, -.260, zs + .040)], .020, ac)
    pannello(spostata(rett(.130, .070, .012), x + .220, -.290, 42), pittura("nero", 0, lucido=.5), .030, zs + .024, smusso=.010)
    for v in (-.240, -.380):
        pannello(poligono(26, .052), ac, .034, z, x=x + .480, y=v, smusso=.012)
    targa(.720, .0, 1.400, .920, "mattone", "giallo", (("Retrò", LIMELIGHT, .230, None, .250, "giallo"), ("Restaurant", LIMELIGHT, -.050, 1.120, .150, "crema"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "giallo")))


costruisci_tutte()
