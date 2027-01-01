"""Le insegne di Gallipoli, prima parte (quarantacinquesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("gallipoli_malea")
def f():
    """Ristorante: l'onda della marea che si arriccia, e sulla cresta porta una forchetta a fare il surf."""
    strada((3.2, 1.85))
    for k, (c, dx, dy) in enumerate((("azzurro", .10, .10), ("celeste", .0, .0))):
        o = curva([(-1.300, -.100), (-.900, .100), (-.520, .480), (-.060, .700), (.420, .640), (.640, .420), (.560, .260), (.400, .300), (.300, .380), (.100, .340), (.020, .160), (.200, .0), (.700, -.060), (1.280, -.040)], False, 8)
        pannello(gi([(u + dx * .5, v + dy) for u, v in o] + [(1.400, -.300), (-1.400, -.300)]), pittura(c, .03, lucido=.9), .080, .014 + .034 * k, smusso=.030)
    for u, v, q in ((.640, .420, .080), (.540, .290, .070), (.420, .620, .080), (.100, .720, .070), (.700, .560, .050), (-.240, .620, .060), (.820, .380, .036), (.780, .660, .030)):
        pannello(poligono(26, q), pittura("bianco", 0, lucido=.4), .060, .090 + .001 * (q * 100), x=u, y=v, smusso=.026)
    m = lambda p: gi(spostata(p, -.640, .520, 44))
    ac = metallo("acciaio", .1, .08, .08)
    pannello(m(rett(.620, .040, .018)), ac, .034, .110, smusso=.014)
    pannello(m(spostata(rett(.090, .150, .03), .330, 0)), ac, .036, .109, smusso=.014)
    for k in range(4):
        pannello(m(spostata(rett(.200, .022, .010), .440, -.057 + .038 * k)), ac, .032, .110, smusso=.009)
    targa(0, -.540, 2.840, .700, "petrolio", "crema", (("Marea", LOBSTER, .090, 1.420, .300, "crema"), ("cucina salentina", LOBSTER, -.215, 1.240, .130, "giallo")), z=.060)


@insegna("gallipoli_gusto_di_mare")
def f():
    """Trattoria: un cucchiaio pieno di mare, con la barchetta che ci naviga dentro."""
    strada((3.2, 1.75))
    ac = metallo("acciaio", .12, .08, .08)
    pannello(gi(curva([(-.200, .380), (.400, .400), (1.000, .440), (1.380, .420), (1.420, .340), (1.000, .310), (.400, .310), (-.200, .260)])), ac, .060, .050, smusso=.024)
    pannello(spostata(ovale(.700, .320, 70), -.740, .300), ac, .110, .014, smusso=.040)
    z = pannello(spostata(ovale(.600, .245, 70), -.740, .300), pittura("azzurro", 0, lucido=1.), .010, .120, smusso=.003)
    for y, a, b in ((.190, -1.120, -.360), (.110, -.980, -.500)):
        tubo([(a + (b - a) * k / 12, y + .018 * math.sin(k * 1.3), z) for k in range(13)], .010, pittura("bianco", 0))
    pannello(gi(curva([(-1.000, .300), (-.480, .300), (-.560, .190), (-.920, .190)])), pittura("carminio", .02, lucido=.6), .050, z, smusso=.020)
    tubo([(-.740, .280, z + .020), (-.740, .800, z + .020)], .012, vero("oak_veneer_01", .4, tinge=(.72, .5, .3)), morbido=False)
    pannello(gi(curva([(-.715, .780), (-.560, .600), (-.440, .380), (-.715, .370)])), pittura("crema", 0, lucido=.2), .020, z + .010, smusso=.008)
    pannello(gi(curva([(-.765, .720), (-.900, .520), (-.960, .380), (-.765, .370)])), pittura("giallo", 0, lucido=.2), .020, z + .011, smusso=.008)
    targa(0, -.440, 2.820, .760, "blu", "crema", (("Gusto di Mare", SANSITA, .100, 2.160, .270, "crema"), ("cucina salentina", SANSITA, -.220, 1.300, .135, "giallo")), legno=True)


@insegna("gallipoli_mojno")
def f():
    """Rosticceria: il calzone ormeggiato al molo, con la cima alla bitta e la mozzarella a rimorchio."""
    strada((3.2, 1.75))
    cr = granuloso((.86, .58, .26), (.64, .36, .12), 7, .008, .8)
    X, Y = -.400, .240
    a = gi([(X - .640 + 1.280 * k / 24, Y) for k in range(25)] + [(X + .640 * math.cos(math.radians(g)), Y + .480 * math.sin(math.radians(g))) for g in range(6, 180, 7)])
    z = pannello(a, cr, .130, .020, smusso=.054)
    for k in range(13):
        g = 8 + 13.6 * k
        pannello(spostata(ovale(.076, .050, 20), X + .605 * math.cos(math.radians(g)), Y + .445 * math.sin(math.radians(g)), g + 60), cr, .070, .104 + .0012 * k, smusso=.024)
    occhi(X + .200, Y + .190, .090, .044, z, (.012, 0))
    segno([(X + .120, Y + .090), (X + .200, Y + .060), (X + .280, Y + .090)], .020, pittura("marrone", 0), z)
    o = [(-1.440 + 2.300 * k / 40, .210 + .030 * math.sin(k * .9)) for k in range(41)]
    pannello(gi(o + [(.860, -.060), (-1.440, -.060)]), pittura("azzurro", .02, lucido=.9), .060, .110, smusso=.014)
    pannello(ovale(.120, .080, 26), pittura("bianco", 0, lucido=.9), .080, .050, x=-1.240, y=.290, smusso=.032)
    pi = granuloso((.84, .78, .64), (.70, .62, .46), 20, .004, .9)
    pannello(rett(.620, .460, .02), pi, .160, .014, x=1.130, y=.140, smusso=.030)
    gh = pittura("notte", .05, lucido=.5)
    pannello(gi(curva([(1.020, .360), (1.220, .360), (1.190, .480), (1.200, .580), (1.040, .580), (1.050, .480)])), gh, .110, .050, smusso=.036)
    pannello(rett(.300, .070, .03), gh, .130, .050, x=1.120, y=.600, smusso=.030)
    tubo([(1.050, .480, .170), (.700, .360, .120), (.400, .300, .150), (.220, .300, .160)], .018, corda_())
    targa(0, -.460, 2.840, .720, "mattone", "crema", (("Mojnò", KNEWAVE, .095, 1.300, .300, "crema"), ("pizze · rustici · panzerotti", OSWALD, -.215, 1.800, .130, "giallo")), z=.030)


@insegna("gallipoli_trattoria_molo_antico")
def f():
    """Osteria: il molo di legno: il nome è sulle assi, sotto ci sono i pali e l'acqua."""
    strada((3.2, 1.85))
    le = vero("wood_table_worn", 1., tinge=(.62, .42, .26), luce=1.3)
    pa = vero("wood_table_worn", .7, tinge=(.40, .26, .16), luce=1.2)
    for u in (-1.180, -.400, .400, 1.180):
        pannello(rett(.150, 1.500, .03), pa, .100, .012, x=u, y=-.080, smusso=.036)
        pannello(ovale(.095, .036, 22), pa, .110, .012, x=u, y=.680, smusso=.018)
    for k in range(4):
        z = pannello(rett(2.860, .215, .015), le, .060, .070 + .0015 * (k % 2), y=.430 - .224 * k, smusso=.014)
    piatta("Trattoria", BERK, -.740, .330, .1315, 1.060, .220, pittura("crema", .02))
    piatta("Molo Antico", BERK, .060, .000, .1315, 2.240, .330, pittura("giallo", .02))
    for j, (c, y) in enumerate((("celeste", -.400), ("azzurro", -.500))):
        o = [(-1.440 + 2.880 * k / 60, y + .030 * math.sin(k * .8 + 2 * j)) for k in range(61)]
        z = pannello(gi(o + [(1.440, -.840), (-1.440, -.840)]), pittura(c, .03, lucido=.9), .060, .140 + .020 * j, smusso=.012)
    piatta("cucina salentina", OSWALD, 0, -.690, z, 1.340, .140, pittura("crema", 0))
    for u, v, g in ((1.160, -.540, 0),):
        pannello(gi(spostata(curva([(-.120, 0), (0, .050), (.100, 0), (0, -.050)]), u - .05, v - .14, g)), pittura("arancio", 0, lucido=.6), .016, z, smusso=.006)
        pannello(gi([(u - .150, v - .140), (u - .220, v - .080), (u - .220, v - .200)]), pittura("arancio", 0, lucido=.6), .014, z, smusso=.005)
    tubo([(.700, .600, .100), (.760, .720, .090), (1.000, .700, .100), (1.080, .640, .130)], .018, corda_())


@insegna("gallipoli_del_vigo")
def f():
    """Osteria: il gatto del vicolo sul muretto, sotto il lampione, aspetta che escano gli avanzi."""
    strada((3.2, 1.85))
    x = -.920
    tu = granuloso((.88, .78, .56), (.76, .64, .42), 22, .004, .9)
    fo = gi([(x - .400, -.640), (x + .400, -.640)] + [(x + .400 * math.cos(math.radians(g)), .300 + .400 * math.sin(math.radians(g))) for g in range(0, 181, 9)])
    pannello(fo, pittura("viola", 0, lucido=.1), .010, .012, smusso=.002)
    for s in (-1, 1):
        for k in range(4):
            pannello(rett(.160, .220, .012), tu, .100, .014, x=x + s * .480, y=-.520 + .232 * k, smusso=.016)
    for k in range(9):
        g = 10 + 20 * k
        pannello(spostata(rett(.160, .158, .012), x + .480 * math.cos(math.radians(g)), .300 + .480 * math.sin(math.radians(g)), g), tu, .100, .0142 + .0004 * k, smusso=.016)
    z = pannello(rett(1.160, .200, .02), tu, .150, .014, x=x, y=-.710, smusso=.030)
    figura_("cat", x - .060, -.270, .030, .580, pittura("nero", 0, lucido=.4), d=.060)
    fe = pittura("ardesia", .05, lucido=.5)
    tubo([(x + .380, .360, .060), (x + .200, .420, .070), (x + .140, .360, .070)], .014, fe)
    LUCI.append(pannello(gi([(x + .080, .320), (x + .200, .320), (x + .170, .160), (x + .110, .160)]), acceso((1., .76, .34), 1.), .050, .040, smusso=.014))
    pannello(gi([(x + .060, .310), (x + .220, .310), (x + .140, .390)]), fe, .060, .038, smusso=.016)
    targa(.660, -.040, 1.500, .880, "notte", "ocra", (("Del Vico", YESEVA, .110, 1.220, .280, "crema"), ("cucina salentina", YESEVA, -.230, 1.160, .125, "giallo")), legno=True)


@insegna("gallipoli_la_sdazione")
def f():
    """Trattoria: l'orologio della stazione con le lancette di posate: segna sempre l'ora di pranzo."""
    strada((3.2, 1.85))
    x = -.860
    fe = pittura("notte", .05, lucido=.6)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .420, .480), (x + s * .560, .760), (x + s * .480, .860), (x + s * .380, .780), (x + s * .300, .560)])), fe, .050, .012, smusso=.020)
    pannello(rett(.900, .070, .02), fe, .070, .012, x=x, y=.840, smusso=.024)
    pannello(poligono(80, .680), fe, .130, .020, x=x, y=-.080, smusso=.046)
    z = pannello(poligono(80, .580), pittura("crema", .04, lucido=.9), .008, .146, x=x, y=-.080, smusso=.003)
    for k in range(12):
        g = math.radians(30 * k)
        m = .100 if k % 3 == 0 else .060
        sagomato([spostata(rett(m, .034 if k % 3 == 0 else .018, .002), x + (.540 - m / 2) * math.cos(g), -.080 + (.540 - m / 2) * math.sin(g), 30 * k)], .003, pittura("nero", 0), z, .0005)
    ac = pittura("carminio", 0, lucido=.8)
    m = lambda p: gi(spostata(p, x, -.080, 90))
    pannello(m(spostata(rett(.460, .034, .014), .120, 0)), ac, .016, z + .004, smusso=.006)
    pannello(m(spostata(rett(.060, .120, .02), .320, 0)), ac, .016, z + .0035, smusso=.006)
    for k in range(3):
        pannello(m(spostata(rett(.130, .024, .010), .400, -.048 + .048 * k)), ac, .016, z + .0042, smusso=.006)
    m = lambda p: gi(spostata(p, x, -.080, 30))
    pannello(m(curva([(-.120, .016), (.120, .018), (.160, .060), (.330, .050), (.380, 0), (.120, -.016), (-.120, -.016)], True, 5)), pittura("nero", 0, lucido=.6), .016, z + .022, smusso=.006)
    pannello(poligono(24, .044), metallo("ottone", .1, .1, .1), .024, z + .024, x=x, y=-.080, smusso=.010)
    targa(.680, -.060, 1.480, .900, "bordeaux", "crema", (("La Stazione", ALFA, .110, 1.300, .210, "crema"), ("cucina salentina", OSWALD, -.220, 1.100, .135, "giallo")))


@insegna("gallipoli_focaccia_olio_e_fantasia")
def f():
    """Ristorante: l'oliera che piove sulla focaccia, e da ogni buco spunta un pensiero."""
    strada((3.2, 1.9))
    fo = granuloso((.90, .68, .34), (.74, .46, .16), 7, .008, .7)
    pannello(gi(raccorda([(-1.360, .100), (1.360, .100), (1.400, -.120), (1.340, -.300), (-1.340, -.300), (-1.400, -.120)], .08)), fo, .130, .014, smusso=.050)
    z = .144
    for k in range(13):
        pannello(ovale(.050, .030, 18), pittura("ocra", 0, lucido=1.), .004, z - .002, x=-1.200 + .200 * k, y=-.030 - .100 * (k % 2), smusso=.001)
    for u, v, c in ((-.960, .190, "rosso"), (-.380, .180, "verde"), (.940, .190, "rosso"), (1.220, .170, "viola")):
        pannello(ovale(.100, .080, 24), pittura(c, 0, lucido=.9), .090, .040, x=u, y=v, smusso=.036)
    X, Y = .500, .620
    m = lambda p: gi(spostata(p, X, Y, 52))
    vt = liscio((.62, .68, .16), .04, 1., .04)
    pannello(m(curva([(-.060, .300), (.060, .300), (.080, .120), (.200, -.040), (.210, -.260), (-.210, -.260), (-.200, -.040), (-.080, .120)])), vt, .110, .050, smusso=.044)
    tubo([(*spostata([(.180, -.140)], X, Y, 52)[0], .080), (*spostata([(.330, -.080)], X, Y, 52)[0], .080), (*spostata([(.300, .140)], X, Y, 52)[0], .080), (*spostata([(.090, .160)], X, Y, 52)[0], .080)], .020, vt)
    tubo([(.220, .800, .090), (.100, .700, .100), (.060, .480, .110), (.050, .140, .140)], .026, pittura("giallo", 0, lucido=1.))
    for u, v, t in ((-1.060, .560, "stella"), (-.600, .680, "stella"), (-.300, .480, "stella"), (1.060, .480, "stella")):
        pannello(stella(u, v, 5, .070, .032), pittura("arancio", 0), .010, .012, smusso=.002)
    targa(0, -.600, 2.840, .620, "bosco", "crema", (("Focaccia Olio e Fantasia", LOBSTER, .080, 2.540, .230, "crema"), ("cucina salentina", LOBSTER, -.185, 1.160, .120, "giallo")), legno=True, z=.030)


@insegna("gallipoli_il_tramondo")
def f():
    """Ristorante: il sole che cala nel mare di Gallipoli, a strisce, come sulle cartoline."""
    strada((3.2, 1.9))
    c = [("giallo", .860), ("ocra", .680), ("arancio", .500), ("mattone", .320)]
    for k, (n, r1) in enumerate(c):
        a = [(r1 * math.cos(math.radians(g)), -.020 + r1 * math.sin(math.radians(g))) for g in range(0, 181, 5)]
        pannello(gi(a), pittura(n, .03, lucido=.5), .050, .012 + .014 * k, smusso=.014)
    for s in (-1, 1):
        for k, (y, l) in enumerate(((.160, .30), (.360, .22), (.560, .14))):
            pannello(rett(l, .050, .022), pittura("arancio", .02), .030, .012, x=s * (1.060 + .03 * k), y=y, smusso=.014)
    figura_("sailboat", .700, .200, .090, .300, pittura("bordeaux", 0), d=.020)
    for j, (n, y) in enumerate((("azzurro", .020), ("blu", -.100))):
        o = [(-1.440 + 2.880 * k / 60, y + .026 * math.sin(k * .8 + j * 2)) for k in range(61)]
        z = pannello(gi(o + [(1.440, -.840), (-1.440, -.840)]), pittura(n, .04, lucido=.9), .070, .070 + .024 * j, smusso=.014)
    piatta("Il Tramonto", PLAYBALL, 0, -.370, z, 2.100, .360, pittura("crema", 0))
    piatta("cucina salentina", YESEVA, 0, -.690, z, 1.300, .130, pittura("giallo", 0))


@insegna("gallipoli_il_candido_di_paola_fiorini")
def f():
    """Abbigliamento: il vestito bianco sul manichino, così pulito che fa le stelline."""
    strada((3.2, 1.9))
    x = -.900
    le = vero("lacquered_cherry_wood", .5, tinge=(.52, .28, .14), lucido=.5)
    pannello(rett(.060, .400, .02), le, .060, .012, x=x, y=-.700, smusso=.022)
    pannello(gi(curva([(x - .260, -.860), (x, -.800), (x + .260, -.860), (x, -.740)])), le, .070, .014, smusso=.020)
    pannello(poligono(26, .070), le, .090, .020, x=x, y=.800, smusso=.030)
    bi = pittura("bianco", 0, lucido=.2)
    pannello(rett(.130, .160, .03), pittura("crema", .02), .070, .018, x=x, y=.700, smusso=.028)
    z = pannello(gi(curva([(x - .230, .600), (x - .090, .620), (x, .540), (x + .090, .620), (x + .230, .600), (x + .210, .340), (x + .140, .120), (x + .300, -.240), (x + .500, -.560), (x, -.640), (x - .500, -.560), (x - .300, -.240), (x - .140, .120), (x - .210, .340)], True, 6)), bi, .120, .020, smusso=.050)
    for u0, u1 in ((-.080, -.280), (0, 0), (.080, .280)):
        tubo([(x + u0, .060, z - .006), (x + u1 * .6, -.260, z - .004), (x + u1, -.560, z - .014)], .009, pittura("tortora", 0))
    pannello(rett(.290, .060, .02), pittura("celeste", 0, lucido=.6), .024, z - .010, x=x, y=.120, smusso=.009)
    for u, v, q in ((.460, .560, .130), (-.480, .360, .100), (.460, -.060, .080)):
        pannello(gi([(x + u + (q if k % 2 == 0 else q * .22) * math.cos(math.pi * k / 4), v + (q if k % 2 == 0 else q * .22) * math.sin(math.pi * k / 4)) for k in range(8)]), pittura("giallo", 0), .010, .012, smusso=.002)
    targa(.660, -.060, 1.520, .900, "celeste", "bianco", (("Il Candido", PLAYBALL, .240, 1.240, .240, "blu"), ("di Paola", PLAYBALL, -.040, None, .220, "bianco"), ("moda donna · uomo", YESEVA, -.310, 1.240, .115, "blu")))


@insegna("gallipoli_mamamgi")
def f():
    """Ristorante: la mano a carciofo della nonna: ma mangi, sì o no?"""
    strada((3.2, 1.9))
    x = -.920
    pe = pittura("salmone", .02, lucido=.2)
    pannello(gi([(x - .220, -.860), (x + .220, -.860), (x + .200, -.420), (x - .200, -.420)]), pittura("petrolio", .04), .110, .014, smusso=.040)
    pannello(rett(.480, .120, .03), pittura("crema", .03), .130, .014, x=x, y=-.440, smusso=.034)
    pannello(gi(curva([(x - .180, -.380), (x + .180, -.380), (x + .280, -.040), (x + .180, .180), (x - .180, .180), (x - .280, -.040)])), pe, .100, .020, smusso=.044)
    un = pittura("carminio", 0, lucido=.9)
    for k, (u0, u1, v1, d) in enumerate(((-.190, -.060, .640, .0), (.190, .060, .640, .002), (-.080, -.020, .740, .030), (.080, .024, .720, .032))):
        y0 = .060
        g = math.degrees(math.atan2(v1 - y0, u1 - u0))
        l = math.hypot(v1 - y0, u1 - u0)
        q = spostata([(l / 2, 0)], x + u0, y0, g)[0]
        pannello(spostata(rett(l + .060, .130, .064), q[0], q[1], g), pe, .090, .030 + d, smusso=.046)
    pannello(spostata(rett(.460, .150, .074), x - .050, .170, 74), pe, .090, .084, smusso=.050)
    pannello(spostata(ovale(.064, .046, 22), x - .004, .330, 74), un, .012, .172, smusso=.004)
    for u0, u1, v1 in ((-.130, -.040, .700), (.0, .002, .760), (.130, .044, .700)):
        tubo([(x + u0, .120, .150), (x + (u0 + u1) / 2, .420, .150), (x + u1, v1, .146)], .010, pittura("terracotta", 0))
    for u, v in ((-.066, .640), (-.022, .745), (.026, .725), (.072, .640)):
        pannello(ovale(.024, .036, 16), un, .010, .146, x=x + u, y=v, smusso=.003)
    for s in (-1, 1):
        for q in (.360, .450):
            tubo([(x + s * q, .060, .030), (x + s * (q + .050), .200, .030), (x + s * (q + .010), .340, .030)], .014, pittura("carminio", 0))
    targa(.660, -.040, 1.500, .900, "mattone", "crema", (("Ma Mangi!", LILITA, .110, 1.280, .270, "crema"), ("cucina salentina", LILITA, -.235, 1.120, .130, "giallo")))


@insegna("gallipoli_yellow_scabece")
def f():
    """Ristorante: la tinozza della scapece: strati gialli di zafferano e i pesci che si affacciano."""
    strada((3.2, 1.85))
    x = -.880
    for k, (u, g) in enumerate(((-.360, 104), (-.120, 84), (.140, 98), (.380, 76))):
        m = lambda p: gi(spostata(p, x + u, .330, g))
        pannello(m(curva([(-.300, .080), (.060, .110), (.230, .030), (.240, -.020), (.060, -.100), (-.300, -.080)])), metallo("acciaio", .2, .1, .1) if k % 2 else pittura("grigio", .03, lucido=.9), .070, .030 + .006 * k, smusso=.030)
        q = spostata([(.130, .030)], x + u, .330, g)[0]
        sagomato([poligono(18, .030)], .004, pittura("bianco", 0), .102 + .006 * k, .001, *q)
        sagomato([poligono(14, .016)], .004, pittura("nero", 0), .106 + .006 * k, .001, *q)
    r = random.Random(4)
    mo = granuloso((.96, .74, .14), (.84, .56, .06), 10, .010, .9)
    for k in range(26):
        u = -.540 + 1.080 * (k % 13) / 12
        pannello(poligono(7, r.uniform(.070, .100)), mo, .100, .040 + .0016 * k, x=x + u, y=.120 + .070 * (k // 13) + r.uniform(-.02, .02), smusso=.030)
    le = vero("wood_table_worn", .8, tinge=(.60, .40, .24), luce=1.3)
    for k in range(9):
        u = -.520 + .130 * k
        pannello(gi([(x + u - .061, .110), (x + u + .061, .110), (x + u * .88 + .054, -.760), (x + u * .88 - .054, -.760)]), le, .120, .060 + .010 * (1 - abs(k - 4) / 4), smusso=.014)
    fe = metallo("acciaio", .3, .15, .1)
    for y, w in ((-.060, .580), (-.600, .530)):
        pannello(gi([(x - w, y - .040), (x + w, y - .040), (x + w + .008, y + .040), (x - w - .008, y + .040)]), fe, .140, .058, smusso=.010)
    targa(.700, -.060, 1.420, .900, "ocra", "bordeaux", (("Scapece", LOBSTER, .250, 1.100, .230, "bordeaux"), ("Gialla", LOBSTER, -.020, None, .250, "crema"), ("cucina salentina", LOBSTER, -.320, 1.060, .125, "bordeaux")))


@insegna("gallipoli_maravija_paninodderia")
def f():
    """Ristorante: il panino a bocca aperta, che si è appena visto allo specchio."""
    strada((3.2, 1.85))
    x = -.900
    pa = granuloso((.86, .56, .24), (.72, .42, .14), 8, .005, .4)
    z = pannello(gi(curva([(x - .560, .240), (x - .480, .560), (x, .760), (x + .480, .560), (x + .560, .240), (x, .200)])), pa, .150, .020, smusso=.060)
    for u, v, g in ((-.300, .580, 20), (-.120, .660, -10), (.060, .610, 30), (.240, .620, -20), (.370, .520, 10), (-.390, .470, 50)):
        pannello(spostata(ovale(.030, .016, 14), x + u, v, g), pittura("crema", 0), .012, z - .006, smusso=.005)
    for s in (-1, 1):
        sagomato([poligono(30, .100)], .006, pittura("bianco", 0), z, .001, x + s * .170, .420)
        pannello(stella(x + s * .170, .420, 5, .080, .036), pittura("giallo", 0), .006, z + .006, smusso=.001)
    o = [(x - .600 + 1.200 * k / 24, .140 + .040 * (1 if k % 2 else -1)) for k in range(25)]
    pannello(gi(o + [(x + .560, .020), (x - .560, .020)]), pittura("verde", .02, lucido=.5), .110, .030, smusso=.014)
    pannello(rett(.900, .320, .10), pittura("bordeaux", 0), .020, .012, x=x, y=-.120, smusso=.004)
    pannello(gi(curva([(x - .200, -.060), (x + .200, -.060), (x + .240, -.300), (x + .100, -.560), (x - .100, -.560), (x - .240, -.300)])), pittura("rosa", 0, lucido=.9), .050, .140, smusso=.022)
    for u in (-.360, .360):
        pannello(ovale(.170, .050, 28), pittura("rosso", 0, lucido=.9), .110, .032, x=x + u, y=-.240, smusso=.026)
    pannello(rett(1.060, .060, .02), pittura("giallo", 0, lucido=.7), .124, .030, x=x, y=-.300, smusso=.020)
    pannello(rett(1.100, .320, .12), pa, .116, .018, x=x, y=-.490, smusso=.046)
    targa(.700, -.040, 1.440, .920, "bordeaux", "giallo", (("Paninotteria", PAYTONE, .260, 1.120, .150, "crema"), ("Maraviglia", LOBSTER, -.000, 1.220, .250, "giallo"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "crema")))


@insegna("gallipoli_pizzeria_il_tramondo")
def f():
    """Ristorante: qui a tramontare nel mare è la pizza: bordo d'oro e riflessi di pomodoro."""
    strada((3.2, 1.9))
    cr = granuloso((.88, .60, .26), (.64, .36, .12), 7, .010, .8)
    an = lambda r1, y0=-.040: gi([(r1 * math.cos(math.radians(g)), y0 + r1 * math.sin(math.radians(g))) for g in range(0, 181, 4)])
    pannello(an(.880), cr, .100, .012, smusso=.044)
    z = pannello(an(.760), granuloso((.84, .22, .08), (.70, .14, .04), 14, .003, .4), .010, .104, smusso=.002)
    for k, (u, v) in enumerate(((-.460, .200), (-.200, .440), (.160, .520), (.440, .260), (.040, .220), (-.560, .040), (.600, .060))):
        pannello(spostata(ovale(.090, .070, 20), u, v, 31 * k), pittura("crema", 0, lucido=.6), .014, z - .001, smusso=.006)
    for u, v, g in ((-.300, .260, 30), (.280, .420, -40), (-.020, .400, 80), (.240, .120, 10)):
        pannello(gi(spostata(curva([(-.080, 0), (0, .040), (.080, 0), (0, -.040)]), u, v, g)), pittura("bosco", 0), .010, z + .003, smusso=.004)
    for s in (-1, 1):
        figura_("seagull", s * 1.120, .520, .012, .360, pittura("bianco", .02), d=.020)
    for j, (n, y) in enumerate((("celeste", .030), ("azzurro", -.090))):
        o = [(-1.440 + 2.880 * k / 60, y + .026 * math.sin(k * .8 + j * 2)) for k in range(61)]
        z = pannello(gi(o + [(1.440, -.840), (-1.440, -.840)]), pittura(n, .04, lucido=.9), .060, .110 + .020 * j, smusso=.014)
    piatta("Pizzeria Il Tramonto", LOBSTER, 0, -.370, z, 2.560, .300, pittura("crema", 0))
    piatta("cucina salentina", LOBSTER, 0, -.690, z, 1.240, .135, pittura("giallo", 0))


@insegna("gallipoli_il_candido")
def f():
    """Abbigliamento: la camicia bianca stesa che ha preso il volo come una colomba."""
    strada((3.2, 1.8))
    x = -.820
    bi = stoffa("bianco")
    for s in (-1, 1):
        for k in range(3):
            pannello(gi([(x + s * u, v) for u, v in curva([(.100, .300 - .110 * k), (.360, .640 - .170 * k), (.640, .760 - .250 * k), (.600, .600 - .230 * k), (.380, .380 - .150 * k), (.120, .140 - .090 * k)])]), bi, .040, .020 + .010 * k + (.001 if s > 0 else 0), smusso=.016)
    z = pannello(gi([(x - .190, .400), (x - .060, .440), (x, .380), (x + .060, .440), (x + .190, .400), (x + .200, -.140), (x + .300, -.620), (x, -.520), (x - .300, -.620), (x - .200, -.140)]), bi, .070, .050, smusso=.026)
    for s in (-1, 1):
        pannello(gi([(x, .360), (x + s * .060, .460), (x + s * .170, .400), (x + s * .090, .250)]), bi, .020, z - .004, smusso=.007)
    for v in (.200, .060, -.080, -.220):
        sagomato([poligono(14, .018)], .006, pittura("azzurro", 0), z, .002, x, v)
    tubo([(x - .100, .640, .050), (x, .580, .050), (x + .140, .640, .050)], .010, pittura("bosco", 0))
    for u, v, g in ((-.080, .670, 40), (.030, .630, -60), (.130, .680, 60)):
        pannello(gi(spostata(curva([(0, 0), (.040, .022), (.090, 0), (.040, -.022)]), x + u, v - .02, g)), pittura("verde", 0), .012, .050, smusso=.004)
    targa(.720, -.060, 1.400, .880, "azzurro", "bianco", (("Il Candido", PLAYBALL, .110, 1.220, .270, "bianco"), ("moda donna · uomo", YESEVA, -.225, 1.140, .115, "crema")))


@insegna("gallipoli_manna_cia")
def f():
    """Trattoria: mamma Pia col grembiule, la crocchia fermata con la forchetta e il mattarello pronto."""
    strada((3.2, 1.9))
    x = -.920
    ca = pittura("grigio", .03, lucido=.4)
    pannello(poligono(36, .170), ca, .110, .012, x=x, y=.700, smusso=.044)
    m = lambda p: gi(spostata(p, x, .720, 28))
    ac = metallo("acciaio", .1, .08, .08)
    pannello(m(rett(.560, .026, .012)), ac, .030, .120, smusso=.011)
    for k in range(3):
        pannello(m(spostata(rett(.120, .018, .008), .300, -.036 + .036 * k)), ac, .026, .121, smusso=.008)
    pannello(ovale(.400, .380, 50), ca, .100, .016, x=x, y=.280, smusso=.044)
    z = pannello(ovale(.310, .340, 50), pittura("salmone", .02, lucido=.2), .110, .030, x=x, y=.200, smusso=.044)
    occhi(x, .240, .120, .050, z, (0, .004))
    for s in (-1, 1):
        segno([(x + s * .050, .330), (x + s * .190, .350)], .024, pittura("grigio", 0), z)
        pannello(poligono(24, .050), pittura("rosa", 0), .004, z - .001, x=x + s * .190, y=.120, smusso=.001)
    segno([(x - .090, .050), (x, .010), (x + .090, .050)], .024, pittura("carminio", 0), z)
    pannello(gi(raccorda([(x, -.120), (x + .340, -.140), (x + .420, -.840), (x - .420, -.840), (x - .340, -.140)], .08)), pittura("bordeaux", .03), .090, .020, smusso=.036)
    zg = pannello(gi(raccorda([(x, -.240), (x + .220, -.240), (x + .280, -.820), (x - .280, -.820), (x - .220, -.240)], .05)), pittura("crema", .02), .018, .108, smusso=.006)
    c = curva([(0, .030), (.060, .110), (.130, .080), (.110, -.020), (0, -.130), (-.110, -.020), (-.130, .080), (-.060, .110)], True, 6)
    sagomato([gi(spostata(c, x, -.420))], .004, pittura("carminio", 0), zg, .001)
    le = vero("oak_veneer_01", .5, tinge=(.82, .60, .36), luce=1.15)
    pannello(spostata(rett(.700, .130, .05), x, -.660, 8), le, .090, .124, smusso=.040)
    for s in (-1, 1):
        q = spostata([(s * .430, 0)], x, -.660, 8)[0]
        pannello(spostata(rett(.180, .060, .028), q[0], q[1], 8), le, .060, .136, smusso=.024)
    targa(.700, -.040, 1.420, .900, "bosco", "crema", (("Mamma Pia", LECKERLI, .110, 1.220, .260, "crema"), ("cucina salentina", OSWALD, -.225, 1.100, .135, "giallo")), legno=True)


@insegna("gallipoli_la_lampara_pesce_lab")
def f():
    """Ristorante: il laboratorio del pesce: nella beuta c'è il mare, col pesce che legge l'etichetta."""
    strada((3.2, 1.9))
    x = -.900
    ve = liscio((.84, .93, .94), .04, 1., 0)
    a = gi(raccorda([(x, .700), (x + .130, .700), (x + .130, .240), (x + .560, -.640), (x + .480, -.800), (x - .480, -.800), (x - .560, -.640), (x - .130, .240), (x - .130, .700)], .05))
    z = pannello(a, ve, .090, .014, smusso=.030)
    pannello(rett(.360, .070, .03), ve, .110, .014, x=x, y=.710, smusso=.030)
    ac = largo_(a, -.050)
    o = [(x - .7 + 1.4 * k / 30, -.060 + .024 * math.sin(k * .9)) for k in range(31)]
    ritaglia([gi(o + [(x + .7, -.9), (x - .7, -.9)])], ac, pittura("azzurro", 0, lucido=1.), z - .001, .008, .002)
    zq = z + .008
    pannello(gi(curva([(x - .260, -.440), (x - .060, -.290), (x + .160, -.340), (x + .260, -.440), (x + .160, -.540), (x - .060, -.590)])), pittura("arancio", 0, lucido=.8), .040, zq, smusso=.018)
    pannello(gi([(x - .220, -.440), (x - .380, -.320), (x - .340, -.440), (x - .380, -.560)]), pittura("arancio", 0, lucido=.8), .030, zq + .001, smusso=.012)
    sagomato([poligono(20, .042)], .004, pittura("bianco", 0), zq + .038, .001, x + .130, -.410)
    sagomato([poligono(16, .022)], .004, pittura("nero", 0), zq + .042, .001, x + .138, -.410)
    sagomato([spostata(poligono(28, .070), x + .130, -.410), spostata(poligono(28, .054), x + .130, -.410)[::-1]], .012, metallo("oro", .1, .1, .1), zq + .040, .004)
    for u, v, q in ((.300, -.240, .030), (.240, -.160, .020), (-.100, -.160, .026), (-.020, .060, .030), (.040, .200, .022), (-.030, .360, .026)):
        sagomato([spostata(poligono(20, q), x + u, v), spostata(poligono(20, q * .7), x + u, v)[::-1]], .004, pittura("bianco", 0), zq, .001)
    for k in range(4):
        scatola(.110, .010, .003, pittura("carminio", 0), x - .300 - .060 * k + .02, -.240 - .130 * k, zq, 0)
    targa(.700, -.060, 1.440, .920, "petrolio", "giallo", (("La Lampara", YESEVA, .240, 1.200, .210, "giallo"), ("Pesce Lab", AUDIO, -.020, 1.060, .150, "crema"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "giallo")))


@insegna("gallipoli_f_k_bottega")
def f():
    """Regali: il pacco col nastro della censura: dentro c'è il regalo per chi sai tu."""
    strada((3.2, 1.85))
    x = -.900
    z = pannello(rett(.960, .860, .02), pittura("fucsia", .03, lucido=.6), .120, .014, x=x, y=-.340, smusso=.030)
    pannello(rett(.130, .860, .005), pittura("giallo", 0, lucido=.5), .004, z - .001, x=x, y=-.340, smusso=.001)
    pannello(rett(1.060, .190, .02), pittura("fucsia", .03, lucido=.6), .150, .014, x=x, y=.150, smusso=.030)
    pannello(rett(.134, .190, .005), pittura("giallo", 0, lucido=.5), .153, .014, x=x, y=.150, smusso=.030)
    fi = pittura("giallo", 0, lucido=.6)
    for s in (-1, 1):
        sagomato([gi([(x + s * u, v) for u, v in curva([(.020, .300), (.160, .640), (.400, .680), (.440, .440), (.240, .300)])]), gi([(x + s * u, v) for u, v in curva([(.130, .370), (.210, .540), (.340, .580), (.350, .450), (.240, .370)])])[::-1]], .050, fi, .050 + (.002 if s > 0 else 0), .016)
    pannello(rett(.140, .130, .03), fi, .080, .050, x=x, y=.300, smusso=.034)
    zn = pannello(spostata(rett(1.120, .200, .01), x, -.360, 7), pittura("nero", 0, lucido=.5), .016, z + .003, smusso=.005)
    piatta("CENSURATO", OSWALD, x, -.360, zn, .820, .120, pittura("bianco", 0), gradi=7, peso=600)
    targa(.700, -.060, 1.420, .880, "nero", "fucsia", (("F**k", BOWLBY, .210, None, .240, "fucsia"), ("Bottega", BOWLBY, -.050, 1.100, .180, "crema"), ("idee regalo", OSWALD, -.300, .800, .125, "giallo")))


@insegna("gallipoli_rosinerra")
def f():
    """Trattoria: la rosa nera, che per gambo ha una forchetta: le spine sono i rebbi."""
    strada((3.2, 1.9))
    x = -.920
    ac = metallo("acciaio", .12, .08, .08)
    pannello(rett(.056, .900, .024), ac, .050, .020, x=x, y=-.140, smusso=.022)
    pannello(gi(raccorda([(x, -.420), (x + .150, -.440), (x + .140, -.640), (x - .140, -.640), (x - .150, -.440)], .05)), ac, .050, .021, smusso=.020)
    for k in range(4):
        pannello(rett(.036, .300, .016), ac, .046, .022, x=x - .117 + .078 * k, y=-.720, smusso=.016)
    for s, y in ((-1, -.100), (1, -.240)):
        pannello(gi([(x + s * u, v) for u, v in curva([(.020, y), (.160, y + .140), (.380, y + .160), (.300, y - .000), (.140, y - .060)])]), pittura("bosco", .03, lucido=.5), .030, .030, smusso=.012)
    for k in range(5):
        g = 72 * k + 18
        pannello(spostata(ovale(.260, .220, 30), x + .190 * math.cos(math.radians(g)), .470 + .190 * math.sin(math.radians(g)), g), pittura("notte", .02, lucido=.6), .060, .040 + .003 * k, smusso=.028)
    for k in range(5):
        g = 72 * k + 54
        pannello(spostata(ovale(.170, .140, 28), x + .110 * math.cos(math.radians(g)), .470 + .110 * math.sin(math.radians(g)), g), pittura("ardesia", .02, lucido=.6), .060, .070 + .003 * k, smusso=.026)
    z = pannello(poligono(36, .130), pittura("notte", .02, lucido=.6), .060, .100, x=x, y=.470, smusso=.026)
    tubo([(x + (.100 - .00016 * g) * math.cos(math.radians(g)), .470 + (.100 - .00016 * g) * math.sin(math.radians(g)), z) for g in range(0, 560, 25)], .009, pittura("grigio", 0))
    targa(.640, -.040, 1.540, .880, "bordeaux", "ocra", (("Rosinerra", PLAYBALL, .110, 1.320, .290, "crema"), ("cucina salentina", YESEVA, -.235, 1.160, .125, "giallo")))


@insegna("gallipoli_xo_bis")
def f():
    """Abbigliamento: la partita a tris finita pari: allora si fa il bis."""
    strada((3.2, 1.75))
    x = -.900
    z = pannello(rett(1.160, 1.160, .05), pittura("crema", .05, lucido=.4), .040, .012, x=x, smusso=.014)
    li = pittura("nero", 0)
    for s in (-1, 1):
        pannello(rett(.034, 1.040, .014), li, .016, z, x=x + s * .180, smusso=.006)
        pannello(rett(1.040, .034, .014), li, .017, z, x=x, y=s * .180, smusso=.006)
    G = ("XOX", "XOO", "OXX")
    for j in range(3):
        for k in range(3):
            X, Y = x - .360 + .360 * k, .360 - .360 * j
            if G[j][k] == "X":
                for e, g in enumerate((45, -45)):
                    pannello(spostata(rett(.300, .064, .02), X, Y, g), pittura("carminio", .02, lucido=.8), .040 + .002 * e, z, smusso=.014)
            else:
                sagomato([spostata(poligono(36, .132), X, Y), spostata(poligono(36, .072), X, Y)[::-1]], .040, pittura("blu", .02, lucido=.8), z, .012)
    targa(.680, .0, 1.480, .900, "blu", "crema", (("Xò Bis", CHANGO, .110, 1.140, .290, "crema"), ("moda donna · uomo", OSWALD, -.230, 1.140, .130, "giallo")))


@insegna("gallipoli_da_clala")
def f():
    """Ristorante: l'uovo al tegamino che ride in padella: Clala, cioè Chiara, e pure il tuorlo."""
    strada((3.2, 1.7))
    fe = pittura("ardesia", .05, lucido=.5)
    X, Y = -.560, .060
    pannello(gi(raccorda([(X - .500, Y + .060), (X - .500, Y - .060), (-1.440, Y - .050), (-1.440, Y + .050)], .03)), vero("lacquered_cherry_wood", .5, tinge=(.50, .26, .12), lucido=.5), .070, .040, smusso=.026)
    sagomato([spostata(poligono(70, .640), X, Y), spostata(poligono(70, .560), X, Y)[::-1]], .100, fe, .014, .026)
    zp = pannello(poligono(70, .580), pittura("notte", .03, lucido=.9), .020, .014, x=X, y=Y, smusso=.004)
    o = []
    for k in range(40):
        g = 2 * math.pi * k / 40
        q = .430 + .050 * math.sin(3 * g + .6) + .030 * math.sin(5 * g)
        o.append((X + q * math.cos(g), Y + q * math.sin(g)))
    za = pannello(gi(curva(o, True, 3)), pittura("bianco", 0, lucido=1.), .034, zp, smusso=.016)
    zt = pannello(poligono(50, .240), pittura("giallo", 0, lucido=1.), .080, za - .004, x=X + .020, y=Y + .010, smusso=.046)
    occhi(X + .020, Y + .060, .080, .040, zt, (0, 0))
    segno([(X - .070, Y - .050), (X + .020, Y - .100), (X + .110, Y - .050)], .022, pittura("marrone", 0), zt)
    targa(.820, .0, 1.220, .880, "mattone", "crema", (("Da Clala", LOBSTER, .110, 1.040, .260, "crema"), ("cucina salentina", LOBSTER, -.220, 1.000, .125, "giallo")), z=.050)


@insegna("gallipoli_federe")
def f():
    """Gelateria: la federa ricamata col nome, e il gelato che ci ha appoggiato la testa."""
    strada((3.2, 1.85))
    st = stoffa("crema")
    a = gi(curva([(-1.400, .060), (-1.300, .120), (0, .060), (1.300, .120), (1.400, .060), (1.360, -.340), (1.400, -.760), (1.300, -.820), (0, -.760), (-1.300, -.820), (-1.400, -.760), (-1.360, -.340)], True, 8))
    z = pannello(a, st, .140, .014, smusso=.060)
    for s in (-1, 1):
        tubo([(s * 1.220, .030, z - .010), (s * 1.190, -.340, z), (s * 1.220, -.700, z - .010)], .008, pittura("rosa", 0))
    piatta("Federe", LECKERLI, 0, -.260, z, 1.560, .330, pittura("fucsia", .0))
    piatta("gelati · spumoni", LECKERLI, 0, -.600, z, 1.300, .140, pittura("bordeaux", 0))
    X, Y = -.120, .420
    ci = granuloso((.86, .62, .32), (.72, .46, .18), 14, .004, .7)
    pannello(gi([(X + .100, Y + .190), (X + .100, Y - .190), (X + .880, Y + .020)]), ci, .100, .030, smusso=.030)
    for k in range(4):
        u = X + .180 + .150 * k
        h = .170 * (1 - (u - X - .1) / .78)
        tubo([(u, Y + .010 - h, .124), (u + .050, Y + .010 + h, .124)], .006, pittura("marrone", 0), morbido=False)
    z = pannello(poligono(50, .300), pittura("rosa", 0, lucido=.7), .140, .040, x=X - .120, y=Y, smusso=.056)
    for k, g in enumerate((62, 30, 0, -30, -62)):
        pannello(poligono(24, .090), pittura("rosa", 0, lucido=.7), .110, .044 + .001 * k, x=X - .120 + .260 * math.cos(math.radians(g)), y=Y + .260 * math.sin(math.radians(g)), smusso=.036)
    for s in (-1, 1):
        segno([(X - .170, Y + s * .100 + .045), (X - .200, Y + s * .100), (X - .170, Y + s * .100 - .045)], .016, pittura("bordeaux", 0), z)
    segno([(X - .080, Y + .060), (X - .050, Y), (X - .080, Y - .060)], .018, pittura("bordeaux", 0), z)
    for k, (u, v, h) in enumerate(((-.640, .600, .110), (-.800, .690, .140), (-1.000, .770, .170))):
        piatta("z", LILITA, u, v, .012, None, h, pittura("azzurro", 0))


@insegna("gallipoli_we_grirr_braceria")
def f():
    """Ristorante: il barbecue a palla col grembiule, contento che la brace è venuta bene."""
    strada((3.2, 1.9))
    x = -.920
    ac = metallo("acciaio", .15, .1, .08)
    for a, b in ((-.240, -.420), (.240, .420), (0, .0)):
        tubo([(x + a, -.380, .040), (x + b, -.850, .040)], .026, ac, morbido=False)
    for s in (-1, 1):
        pannello(poligono(28, .080), pittura("nero", .05), .060, .030, x=x + s * .420, y=-.800, smusso=.022)
    ro = pittura("carminio", .04, lucido=.9)
    gi1 = gi([(x - .500, -.060), (x + .500, -.060)] + [(x + .500 * math.cos(math.radians(g)), -.060 + .420 * math.sin(math.radians(g))) for g in range(-6, -180, -7)])
    z = pannello(gi1, ro, .140, .020, smusso=.050)
    occhi(x, -.190, .150, .058, z, (0, .010))
    segno([(x - .140, -.320), (x, -.380), (x + .140, -.320)], .028, pittura("bianco", 0), z)
    for k in range(6):
        LUCI.append(pannello(goccia(0, 0, .190 + .060 * (k % 2), .100, 90), acceso((1., .42, .07), 1.), .030, .030 + .001 * k, x=x - .360 + .144 * k, y=.080, smusso=.012))
    pannello(rett(1.080, .050, .02), ac, .160, .020, x=x, y=-.040, smusso=.022)
    sa = pittura("mattone", .05, lucido=.8)
    for u, v in ((-.260, .060), (.200, .060)):
        tubo([(x + u - .150, v + .030, .110), (x + u, v, .116), (x + u + .150, v + .030, .110)], .048, sa)
    m = lambda p: gi(spostata(p, x + .100, .420, 16))
    pannello(m([(.480 * math.cos(math.radians(g)), .340 * math.sin(math.radians(g))) for g in range(0, 181, 6)]), ro, .110, .016, smusso=.046)
    pannello(m(spostata(rett(.220, .060, .028), 0, .390)), vero("oak_veneer_01", .4, tinge=(.72, .50, .28)), .080, .030, smusso=.026)
    targa(.680, -.060, 1.480, .900, "nero", "arancio", (("We Grill", SANCREEK, .220, 1.180, .240, "crema"), ("Braceria", SANCREEK, -.050, 1.000, .190, "arancio"), ("cucina salentina", OSWALD, -.310, 1.060, .125, "crema")), legno=True)


@insegna("gallipoli_al_pescadore")
def f():
    """Ristorante: il pescatore col cappello di cerata gialla, e nella barba un pesce che non vuole uscire."""
    strada((3.2, 1.9))
    x = -.920
    gc = pittura("giallo", .03, lucido=.8)
    z = pannello(ovale(.340, .360, 50), pittura("salmone", .02, lucido=.2), .110, .030, x=x, y=.060, smusso=.046)
    ba = pittura("bianco", .03, lucido=.1)
    zb = pannello(gi(curva([(x - .400, .080), (x - .220, -.040), (x, -.010), (x + .220, -.040), (x + .400, .080), (x + .440, -.300), (x + .280, -.660), (x, -.840), (x - .280, -.660), (x - .440, -.300)])), ba, .130, .040, smusso=.050)
    for s in (-1, 1):
        pannello(gi([(x + s * u, v) for u, v in curva([(0, .010), (.110, .050), (.240, -.000), (.280, -.090), (.120, -.090), (0, -.050)])]), ba, .030, zb - .006 + (.002 if s > 0 else 0), smusso=.013)
    pannello(ovale(.070, .060, 24), pittura("arancio", 0), .060, z, x=x, y=.070, smusso=.026)
    occhi(x, .190, .130, .050, z, (0, 0))
    pannello(gi(curva([(x - .320, .300), (x - .300, .600), (x, .740), (x + .300, .600), (x + .320, .300)])), gc, .130, .034, smusso=.052)
    pannello(gi(curva([(x - .560, .220), (x - .340, .380), (x, .440), (x + .340, .380), (x + .560, .220), (x + .320, .280), (x, .310), (x - .320, .280)])), gc, .160, .032, smusso=.036)
    m = lambda p: gi(spostata(p, x + .060, -.420, -14))
    pannello(m(curva([(-.170, 0), (0, .090), (.160, 0), (0, -.090)])), pittura("azzurro", 0, lucido=.8), .030, zb, smusso=.013)
    pannello(m([(-.140, 0), (-.260, .090), (-.230, 0), (-.260, -.090)]), pittura("azzurro", 0, lucido=.8), .024, zb + .001, smusso=.010)
    q = spostata([(.090, .020)], x + .060, -.420, -14)[0]
    sagomato([poligono(16, .018)], .004, pittura("nero", 0), zb + .029, .001, *q)
    targa(.660, -.060, 1.500, .880, "blu", "giallo", (("Al Pescatore", OLEO, .110, 1.340, .230, "crema"), ("cucina salentina", OLEO, -.225, 1.140, .130, "giallo")), legno=True)


@insegna("gallipoli_ortoflutta")
def f():
    """Frutta e verdura: la faccia fatta con la cassetta: pera per naso, piselli per sorriso."""
    strada((3.2, 1.9))
    x = -.900
    pannello(gi(curva([(x - .440, .300), (x, .480), (x + .440, .300), (x + .460, -.200), (x + .260, -.620), (x, -.740), (x - .260, -.620), (x - .460, -.200)])), pittura("salvia", .03, lucido=.3), .080, .012, smusso=.036)
    z = .092
    for k in range(9):
        g = 20 + 17.5 * k
        pannello(gi(spostata(curva([(0, .060), (.200, .100), (.420, 0), (.200, -.100), (0, -.060)]), x + .240 * math.cos(math.radians(g)), .300 + .120 * math.sin(math.radians(g)), g)), pittura("verde" if k % 2 else "bosco", .03, lucido=.5), .040, .030 + .002 * k, smusso=.017)
    for s in (-1, 1):
        pannello(poligono(36, .130), pittura("carminio", 0, lucido=.9), .070, z - .004, x=x + s * .190, y=.080, smusso=.032)
        sagomato([poligono(24, .072)], .005, pittura("bianco", 0), z + .066, .001, x + s * .190, .080)
        sagomato([poligono(18, .036)], .004, pittura("nero", 0), z + .071, .001, x + s * .184, .076)
        pannello(gi([(x + s * u, v) for u, v in curva([(.060, .250), (.200, .310), (.360, .230), (.200, .250)])]), pittura("viola", 0, lucido=.9), .050, z, smusso=.018)
        for k, (u, v) in enumerate(((.500, -.060), (.540, -.160), (.480, -.180), (.515, -.270))):
            pannello(poligono(22, .050), pittura("bordeaux", 0, lucido=1.), .070, .030 + .002 * k, x=x + s * u, y=v, smusso=.024)
    pannello(gi(curva([(x - .050, .120), (x + .050, .120), (x + .070, .0), (x + .130, -.140), (x, -.230), (x - .130, -.140), (x - .070, .0)])), pittura("giallo", .03, lucido=.6), .100, z - .004, smusso=.040)
    for k in range(9):
        u = -.240 + .060 * k
        pannello(poligono(20, .036), pittura("verde", 0, lucido=.8), .044, z + .0004 * k, x=x + u, y=-.400 + 1.4 * u * u, smusso=.016)
    pannello(gi(curva([(x - .080, -.540), (x + .080, -.540), (x + .040, -.760), (x, -.860), (x - .040, -.760)])), pittura("arancio", .03, lucido=.5), .060, z - .010, smusso=.024)
    targa(.700, -.040, 1.440, .880, "bosco", "crema", (("Ortofrutta", SANSITA, .110, 1.240, .250, "crema"), ("frutta · verdura", SANSITA, -.225, 1.080, .135, "giallo")), legno=True)


@insegna("gallipoli_absorut")
def f():
    """Abbigliamento: il punto esclamativo assoluto: sopra è un vestito, sotto è il bottone."""
    strada((3.2, 1.9))
    x = -.980
    ro = pittura("carminio", .02, lucido=.6)
    z = pannello(gi(curva([(x - .230, .640), (x - .100, .560), (x, .480), (x + .100, .560), (x + .230, .640), (x + .250, .480), (x + .150, .260), (x + .190, -.060), (x + .120, -.360), (x - .120, -.360), (x - .190, -.060), (x - .150, .260), (x - .250, .480)], True, 6)), ro, .110, .014, smusso=.044)
    pannello(rett(.330, .060, .02), pittura("nero", 0, lucido=.6), .020, z - .008, x=x, y=.260, smusso=.008)
    ac = metallo("acciaio", .05, .1, .08)
    tubo([(x - .300, .590, .050), (x, .740, .050), (x + .300, .590, .050)], .016, ac, morbido=False)
    tubo([(x, .740, .050), (x + .010, .790, .050), (x + .060, .830, .050), (x + .020, .880, .050), (x - .040, .860, .050)], .013, ac)
    for s in (-1, 1):
        tubo([(x + s * .190, .610, .090), (x + s * .200, .650, .070), (x + s * .200, .620, .040)], .018, ro)
    zb = pannello(poligono(50, .210), ro, .100, .014, x=x, y=-.620, smusso=.036)
    sagomato([spostata(poligono(50, .160), x, -.620), spostata(poligono(50, .140), x, -.620)[::-1]], .006, pittura("bordeaux", 0), zb, .002)
    for a in (-1, 1):
        for b in (-1, 1):
            sagomato([poligono(18, .026)], .003, pittura("nero", 0, lucido=0), zb, .0005, x + a * .052, -.620 + b * .052)
    targa(.520, -.040, 1.800, .900, "nero", "crema", (("Absorut", BOWLBY, .110, 1.500, .260, "crema"), ("moda donna · uomo", OSWALD, -.235, 1.240, .135, "giallo")))


@insegna("gallipoli_barbera_bottega_fernando")
def f():
    """Parrucchiere: il barbera in testa: i ricci sono acini d'uva, e il pettine fa la vendemmia."""
    strada((3.2, 1.9))
    x = -.920
    z = pannello(gi(curva([(x - .300, .160), (x, .220), (x + .300, .160), (x + .310, -.240), (x + .180, -.600), (x, -.700), (x - .180, -.600), (x - .310, -.240)])), pittura("crema", .02, lucido=.3), .100, .030, smusso=.044)
    occhi(x, -.060, .130, .054, z, (0, .010))
    segno([(x - .110, -.360), (x, -.410), (x + .110, -.360)], .026, pittura("carminio", 0), z)
    pannello(ovale(.046, .070, 20), pittura("cipria", 0), .030, z - .002, x=x, y=-.200, smusso=.014)
    uv = [pittura("viola", .02, lucido=1.), pittura("bordeaux", .02, lucido=1.)]
    k = 0
    for j, (n, y, w) in enumerate(((7, .140, .420), (6, .290, .420), (7, .430, .430), (5, .570, .320), (3, .690, .180))):
        for i in range(n):
            u = -w + 2 * w * i / (n - 1)
            pannello(poligono(26, .104), uv[(i + j) % 2], .100, .040 + .0014 * k, x=x + u, y=y - .10 * (abs(u) / .43) ** 2 * (j == 0), smusso=.042)
            k += 1
    for s in (-1, 1):
        for i, y in enumerate((.020, -.140, -.290)):
            pannello(poligono(26, .096 - .010 * i), uv[(i + s) % 2], .100, .030 + .002 * i, x=x + s * .400, y=y, smusso=.040)
    tubo([(x, .760, .070), (x + .040, .860, .070)], .020, pittura("marrone", 0), morbido=False)
    pannello(gi(spostata([(0, -.020), (.100, .080), (.140, .040), (.240, .080), (.220, 0), (.280, -.050), (.170, -.080), (.100, -.120)], x + .040, .800, -8)), pittura("verde", .02, lucido=.4), .030, .110, smusso=.011)
    targa(.700, -.060, 1.440, .960, "bosco", "ocra", (("Barbera", BERK, .270, 1.100, .240, "crema"), ("Bottega Fernando", BERK, -.010, 1.240, .160, "giallo"), ("taglio · piega", BERK, -.300, .960, .135, "crema")))


@insegna("gallipoli_la_frascela")
def f():
    """Macelleria: la frasca appesa fuori: in mezzo alle foglie è maturata la salsiccia."""
    strada((3.2, 1.75))
    tubo([(-1.360, .580, .050), (-.700, .640, .060), (0, .610, .060), (.700, .650, .060), (1.340, .600, .050)], .030, vero("wood_table_worn", .5, tinge=(.48, .30, .18), luce=1.2))
    r = random.Random(12)
    for k in range(34):
        u = -1.250 + 2.500 * k / 33
        y = .610 + .030 * math.sin(u * 3)
        g = (60 if k % 2 else -65) + r.uniform(-22, 22)
        pannello(gi(spostata(curva([(.010, 0), (.090, .050), (.220, 0), (.090, -.050)]), u, y, g)), pittura(("bosco", "oliva", "verde")[k % 3], .03, lucido=.6), .020, .040 + .0016 * ((k * 7) % 34), smusso=.008)
    sa = pittura("mattone", .05, lucido=.8)
    for X, n in ((-.900, 3), (.900, 3)):
        for k in range(n):
            pannello(spostata(rett(.300, .110, .054), X - .330 + .330 * k, .300 - .060 * (1 - abs(k - 1)), (-18, 0, 18)[k]), sa, .090, .050 + .002 * k, smusso=.042)
        for s in (-1, 1):
            tubo([(X + s * .470, .360, .080), (X + s * .440, .600, .070)], .008, corda_(), morbido=False)
    tubo([(0, .610, .080), (0, .480, .080)], .010, corda_(), morbido=False)
    a = gi(curva([(-.330, .320), (-.160, .480), (.120, .460), (.340, .300), (.240, .130), (-.040, .100), (-.260, .160)]))
    pannello(a, pittura("panna", .04, lucido=.4), .080, .050, smusso=.034)
    zc = pannello(largo_(a, -.040), granuloso((.66, .17, .12), (.52, .11, .08), 16, .004, .5), .010, .126, smusso=.004)
    sagomato([spostata(poligono(28, .062), -.130, .290), spostata(poligono(28, .034), -.130, .290)[::-1]], .010, pittura("panna", 0), zc, .003)
    targa(0, -.420, 2.820, .740, "bosco", "crema", (("La Frasca", LOBSTER, .100, 1.720, .300, "crema"), ("carne · fornello", LOBSTER, -.220, 1.280, .135, "giallo")), legno=True)


@insegna("gallipoli_del_viale")
def f():
    """Trattoria: il viale alberato: gli alberi sono broccoli, la strada è una tagliatella."""
    strada((3.2, 1.85))
    z = pannello(rett(2.860, 1.000, .03), pittura("celeste", .04, lucido=.3), .030, .012, y=.360, smusso=.010)
    pannello(gi([(-1.420, -.120)] + curva([(-1.420, .240), (-.700, .330), (0, .290), (.700, .340), (1.420, .230)], False, 8) + [(1.420, -.120)]), pittura("verde", .03, lucido=.2), .014, z - .001, smusso=.004)
    st = pittura("giallo", .02, lucido=.6)
    pannello(gi([(-.460, -.130), (.460, -.130), (.050, .300), (-.050, .300)]), st, .022, z + .008, smusso=.008)
    for k in range(4):
        u = -.300 + .200 * k
        tubo([(u, -.120, z + .030), (u * .12, .290, z + .030)], .005, pittura("ocra", 0), morbido=False)
    br = granuloso((.16, .42, .14), (.09, .28, .08), 18, .012, .9)
    for j, (u, y, q) in enumerate(((.170, .400, .30), (.340, .440, .50), (.620, .490, .76), (1.060, .500, 1.10))):
        for s in (-1, 1):
            zz = z + .016 + .012 * j + (.0006 if s > 0 else 0)
            pannello(gi([(s * u - .070 * q, y - .380 * q), (s * u + .070 * q, y - .380 * q), (s * u + .100 * q, y), (s * u - .100 * q, y)]), pittura("salvia", .03), .030, zz, smusso=.012)
            for i, (a, b, c) in enumerate(((-.170, .020, .130), (.170, .020, .130), (0, .100, .170), (-.110, .150, .120), (.110, .150, .120))):
                pannello(poligono(24, c * q), br, .050, zz + .010 + .0012 * i, x=s * u + a * q, y=y + b * q, smusso=.022 * min(1, q + .2))
    targa(0, -.540, 2.860, .660, "bosco", "ocra", (("Del Viale", YESEVA, .085, 1.660, .270, "crema"), ("cucina salentina", YESEVA, -.200, 1.240, .125, "giallo")), legno=True)


@insegna("gallipoli_labolatori_urbani")
def f():
    """Bar: la città in provetta: i palazzi sono tubi da laboratorio pieni di aperitivi."""
    strada((3.2, 1.85))
    for k, (h, c) in enumerate(((.620, "arancio"), (.860, "fucsia"), (.500, "giallo"), (.980, "azzurro"), (.720, "carminio"), (.560, "verde"), (.900, "ocra"), (.660, "viola"))):
        x = -1.190 + .340 * k
        y0 = -.200
        ve = liscio((.84, .92, .94), .04, 1., 0)
        zz = pannello(gi(raccorda([(x - .120, y0 + h), (x, y0 + h), (x + .120, y0 + h), (x + .120, y0), (x - .120, y0)], .004)), ve, .070, .030, smusso=.024)
        pannello(rett(.280, .046, .02), ve, .084, .030, x=x, y=y0 + h, smusso=.020)
        l = h * .74
        zl = pannello(rett(.180, l, .01), pittura(c, 0, lucido=1.), .004, zz - .0005, x=x, y=y0 + l / 2 + .04, smusso=.001)
        for j in range(int(l / .130)):
            for s in (-1, 1):
                sagomato([rett(.046, .060, .004)], .002, pittura("crema" if (j * 3 + k + s) % 4 else "notte", 0), zl, .0005, x + s * .042, y0 + .130 + .125 * j)
    pannello(rett(2.820, .110, .02), vero("oak_veneer_01", .7, tinge=(.74, .52, .30), luce=1.1), .140, .014, y=.020, smusso=.024)
    targa(0, -.480, 2.840, .760, "notte", "crema", (("Laboratori Urbani", AUDIO, .100, 2.380, .210, "crema"), ("caffè · aperitivi", AUDIO, -.215, 1.440, .125, "giallo")), z=.030)


@insegna("gallipoli_bomo")
def f():
    """Tabacchi: l'accendino col coperchio aperto: si dà le arie, ma è solo una fiammella."""
    strada((3.2, 1.9))
    x = -.820
    ac = metallo("ottone", .15, .1, .1)
    z = pannello(rett(.560, .760, .05), ac, .140, .014, x=x, y=-.440, smusso=.044)
    pannello(spostata(rett(.560, .420, .06), x - .440, .160, 78), ac, .140, .016, smusso=.044)
    pannello(rett(.400, .240, .02), metallo("acciaio", .15, .1, .1), .100, .030, x=x + .040, y=.050, smusso=.026)
    for j in range(2):
        for k in range(4):
            sagomato([poligono(16, .020)], .002, pittura("nero", 0, lucido=0), .130, .0005, x - .080 + .080 * k, .010 + .080 * j)
    pannello(poligono(20, .066), metallo("acciaio", .3), .080, .050, x=x + .180, y=.210, smusso=.020)
    LUCI.append(pannello(gi(curva([(x - .060, .190), (x - .140, .400), (x - .040, .640), (x + .020, .840), (x + .100, .560), (x + .120, .360), (x + .060, .190)])), acceso((1., .44, .06), 1.), .050, .040, smusso=.022))
    LUCI.append(pannello(goccia(0, 0, .300, .130, 90), acceso((1., .84, .36), 1.1), .014, .090, x=x, y=.380, smusso=.005))
    occhi(x, -.340, .120, .052, z, (0, .012))
    segno([(x - .090, -.560), (x + .010, -.590), (x + .110, -.540)], .026, pittura("nero", 0), z)
    targa(.680, -.060, 1.480, .880, "carminio", "ocra", (("Bomo", CHANGO, .110, 1.180, .300, "crema"), ("sali e tabacchi", OSWALD, -.235, 1.120, .140, "giallo")))


@insegna("gallipoli_avandgarde_raho")
def f():
    """Calzature: la scarpa d'avanguardia: un triangolo, un cerchio, un'asta, e guai a chi ride."""
    strada((3.2, 1.75))
    x = -.860
    z = pannello(rett(1.240, 1.400, .01), pittura("crema", .06, lucido=.2), .040, .012, x=x, smusso=.008)
    def p(a, c, d, k):
        pannello(gi([(x + u, v) for u, v in a]), pittura(c, 0, lucido=.6), d, z + .0015 * k, smusso=.010)
    p([(-.480, .420), (-.240, .420), (.240, -.200), (.460, -.340), (.460, -.440), (.160, -.440), (-.300, .080)], "carminio", .050, 0)
    p([(-.500, .440), (-.400, .440), (-.400, -.460), (-.440, -.460)], "nero", .060, 1)
    p([(-.240, .420), (.060, .420), (-.060, .190)], "giallo", .070, 2)
    pannello(poligono(40, .110), pittura("blu", 0, lucido=.6), .080, z + .006, x=x + .140, y=-.120, smusso=.014)
    p([(.120, -.440), (.520, -.440), (.520, -.500), (.120, -.500)], "nero", .050, 5)
    tubo([(x - .100, .560, z + .006), (x + .500, .560, z + .006)], .012, pittura("nero", 0), morbido=False)
    pannello(poligono(4, .080), pittura("blu", 0), .030, z + .008, x=x + .420, y=.380, smusso=.008)
    targa(.700, .0, 1.460, .920, "nero", "giallo", (("Avantgarde", JOSEFINO, .240, 1.240, .190, "crema"), ("Rahu", JOSEFINO, -.010, None, .210, "giallo"), ("scarpe · borse", JOSEFINO, -.310, 1.040, .130, "crema")))


@insegna("gallipoli_agadha")
def f():
    """Ristorante: il mistero del piatto vuoto: la lente ha trovato una lisca. Il colpevole è a tavola."""
    strada((3.2, 1.75))
    x = -.800
    le = vero("lacquered_cherry_wood", .6, tinge=(.46, .20, .10), lucido=.6)
    m = lambda p: gi(spostata(p, x + .110, .160, 226))
    pannello(m(spostata(rett(.640, .130, .05), .840, 0)), le, .100, .020, smusso=.044)
    pannello(m(spostata(rett(.100, .150, .02), .520, 0)), metallo("ottone", .1, .1, .1), .110, .018, smusso=.030)
    X, Y = x + .110, .160
    sagomato([spostata(poligono(70, .540), X, Y), spostata(poligono(70, .450), X, Y)[::-1]], .110, metallo("ottone", .12, .1, .1), .016, .030)
    z = pannello(poligono(70, .460), liscio((.86, .94, .94), .03, 1., 0), .034, .014, x=X, y=Y, smusso=.008)
    figura_("fishbone", X, Y, z, .640, pittura("notte", 0), d=.014)
    for u, v in ((-.260, -.240), (-.120, -.330), (.240, .280)):
        sagomato([ovale(.040, .028, 16)], .003, pittura("carminio", 0), z, .001, X + u, Y + v)
    piatta("?", YESEVA, X + .230, Y - .230, z, None, .200, pittura("carminio", 0))
    targa(.760, -.040, 1.320, .880, "notte", "ocra", (("Agadha", LIMELIGHT, .110, 1.100, .260, "crema"), ("cucina salentina", YESEVA, -.230, 1.080, .120, "giallo")))


@insegna("gallipoli_caffe_cattedrale")
def f():
    """Caffè: la cattedrale in tazza: il rosone sulla pancia, le guglie al posto della schiuma."""
    strada((3.2, 1.9))
    x = -.920
    pi = granuloso((.92, .80, .56), (.80, .66, .42), 24, .004, .9)
    for u, h in ((-.300, .560), (-.150, .680), (0, .860), (.150, .680), (.300, .560)):
        pannello(gi([(x + u - .064, .140), (x + u + .064, .140), (x + u + .064, h - .180), (x + u, h), (x + u - .064, h - .180)]), pi, .090, .020 + .004 * (.3 - abs(u)), smusso=.024)
        pannello(gi([(x + u - .020, h - .360), (x + u + .020, h - .360), (x + u + .020, h - .240), (x + u, h - .210), (x + u - .020, h - .240)]), pittura("notte", 0), .004, .1115, smusso=.001)
    sagomato([spostata(ovale(.200, .220, 36), x + .480, -.220), spostata(ovale(.120, .140, 36), x + .470, -.220)[::-1]], .060, pi, .030, .020)
    pannello(spostata(ovale(.600, .080, 44), x + .020, -.790), pi, .120, .014, smusso=.034)
    z = pannello(gi(curva([(x - .460, .160), (x + .460, .160), (x + .440, -.260), (x + .220, -.720), (x - .220, -.720), (x - .440, -.260)])), pi, .140, .024, smusso=.050)
    pannello(rett(.980, .070, .02), pi, .160, .024, x=x, y=.160, smusso=.028)
    zr = pannello(poligono(50, .230), pittura("notte", 0, lucido=.8), .008, z - .002, x=x, y=-.260, smusso=.003)
    for k in range(8):
        g = 45 * k
        pannello(spostata(ovale(.064, .034, 18), x + .130 * math.cos(math.radians(g)), -.260 + .130 * math.sin(math.radians(g)), g), pittura(("carminio", "azzurro", "giallo", "verde")[k % 4], 0, lucido=1.), .010, zr, smusso=.004)
    pannello(poligono(20, .044), pittura("giallo", 0, lucido=1.), .014, zr, x=x, y=-.260, smusso=.005)
    sagomato([spostata(poligono(50, .250), x, -.260), spostata(poligono(50, .218), x, -.260)[::-1]], .024, pi, z - .002, .008)
    targa(.700, -.060, 1.440, .920, "bordeaux", "ocra", (("Caffè", CINZEL, .260, None, .180, "giallo"), ("Cattedrale", CINZEL, .010, 1.260, .200, "crema"), ("caffè · cornetti · pasticciotti", OSWALD, -.290, 1.240, .110, "giallo")))


@insegna("gallipoli_malvin")
def f():
    """Rosticceria: Malvin, il panzerotto cantante: ciuffo, occhiali scuri e microfono."""
    strada((3.2, 1.9))
    x = -.900
    cr = granuloso((.88, .58, .24), (.66, .36, .12), 7, .008, .6)
    a = gi([(x + .520 * math.cos(math.radians(g)), -.260 + .560 * math.sin(math.radians(g)) * (1 if math.sin(math.radians(g)) > 0 else .860)) for g in range(0, 360, 6)])
    for k in range(20):
        g = 180 + 9.5 * k
        pannello(spostata(ovale(.070, .046, 18), x + .530 * math.cos(math.radians(g)), -.260 + .490 * math.sin(math.radians(g)), g + 50), cr, .060, .030 + .001 * k, smusso=.022)
    z = pannello(a, cr, .140, .020, smusso=.056)
    ne = pittura("nero", 0, lucido=.9)
    pannello(gi(curva([(x - .380, .160), (x - .460, .420), (x - .260, .680), (x + .160, .800), (x + .440, .680), (x + .340, .520), (x + .120, .480), (x + .340, .300), (x + .380, .140), (x + .100, .240), (x - .180, .220)])), ne, .120, .060, smusso=.046)
    for s in (-1, 1):
        pannello(gi(raccorda([(x + s * .030, .080), (x + s * .360, .110), (x + s * .320, -.140), (x + s * .080, -.140)], .04)), plastica("nero", .03, 1.), .030, z - .004 + (.001 if s > 0 else 0), smusso=.011)
    tubo([(x - .060, .060, z + .020), (x + .060, .060, z + .020)], .014, plastica("nero", .03, 1.), morbido=False)
    pannello(gi(curva([(x - .160, -.300), (x + .140, -.280), (x + .080, -.500), (x - .080, -.500)])), pittura("bordeaux", 0), .006, z - .001, smusso=.002)
    m = lambda p: gi(spostata(p, x + .320, -.500, 38))
    pannello(m(spostata(rett(.090, .340, .03), 0, -.170)), plastica("nero", .05, .6), .070, z - .020, smusso=.028)
    pannello(m(spostata(poligono(30, .100), 0, .060)), metallo("acciaio", .3, .2, .1), .100, z - .020, smusso=.042)
    for u, v, t in ((-.560, .420, "♪"), (.560, .300, "♪")):
        pannello(spostata(ovale(.050, .036, 18), x + u, v, 20), pittura("viola", 0), .020, .012, smusso=.008)
        tubo([(x + u + .044, v, .022), (x + u + .044, v + .190, .022), (x + u + .120, v + .140, .022)], .010, pittura("viola", 0), morbido=False)
    targa(.680, -.060, 1.460, .880, "viola", "giallo", (("Malvin", SHRIK, .110, 1.180, .290, "giallo"), ("pizze · rustici · panzerotti", OSWALD, -.230, 1.260, .125, "crema")))


@insegna("gallipoli_desen")
def f():
    """Gioielleria: la matita che disegna l'anello: metà è ancora riga, metà è già oro."""
    strada((3.2, 1.8))
    x = -.900
    z = pannello(rett(1.200, 1.440, .02), pittura("crema", .04, lucido=.1), .024, .012, x=x, smusso=.008)
    X, Y = x - .080, -.180
    an = lambda a, b: gi([(X + .380 * math.cos(math.radians(g)), Y + .380 * math.sin(math.radians(g))) for g in range(a, b + 1, 5)] + [(X + .300 * math.cos(math.radians(g)), Y + .300 * math.sin(math.radians(g))) for g in range(b, a - 1, -5)])
    pannello(an(90, 270), metallo("oro", .1, .1, .08), .060, z, smusso=.024)
    gr = pittura("ardesia", 0)
    for q in (.380, .300):
        for k in range(9):
            tubo([(X + q * math.cos(math.radians(g)), Y + q * math.sin(math.radians(g)), z + .002) for g in range(-86 + 20 * k, -73 + 20 * k, 4)], .006, gr)
    pannello(gi([(X - .150, .250), (X, .250), (X, .450), (X - .120, .450), (X - .210, .350)]), liscio((.66, .90, 1.), .02, 1., .2), .050, z, smusso=.016)
    tubo([(X, .250, z + .002), (X + .150, .250, z + .002), (X + .210, .350, z + .002), (X + .120, .450, z + .002), (X, .450, z + .002)], .006, gr, morbido=False)
    tubo([(X, .350, z + .002), (X + .210, .350, z + .002)], .005, gr, morbido=False)
    m = lambda p: gi(spostata(p, X + .390, Y + .060, 52))
    pannello(m([(.0, 0), (.060, .024), (.060, -.024)]), gr, .020, z + .020, smusso=.006)
    pannello(m([(.050, .020), (.160, .056), (.160, -.056), (.050, -.020)]), vero("oak_veneer_01", .3, tinge=(.88, .68, .44)), .060, z + .010, smusso=.016)
    pannello(m([(.160, .056), (.680, .056), (.680, -.056), (.160, -.056)]), pittura("carminio", .02, lucido=.9), .062, z + .010, smusso=.018)
    pannello(m([(.680, .058), (.750, .058), (.750, -.058), (.680, -.058)]), metallo("acciaio", .1), .064, z + .010, smusso=.014)
    targa(.680, .0, 1.480, .880, "bosco", "ocra", (("Desèn", JOSEFINO, .110, 1.060, .270, "crema"), ("oro · argento", JOSEFINO, -.235, 1.020, .135, "giallo")))


@insegna("gallipoli_le_garibardine")
def f():
    """Ristorante: i Mille gamberi: camicia rossa di natura, berretto e bandiera al vento."""
    strada((3.2, 1.9))
    for k, (x, y, q) in enumerate(((-1.020, .260, .620), (-.160, .360, .720), (.740, .260, .620))):
        figura_("shrimp", x, y, .030 + .010 * (k == 1), q, pittura("rosso", .03, lucido=.9), d=.070)
    le = vero("oak_veneer_01", .5, tinge=(.74, .52, .30))
    tubo([(1.160, -.040, .050), (1.160, .860, .050)], .018, le, morbido=False)
    for k, c in enumerate(("verde", "bianco", "rosso")):
        pannello(gi([(.880 + .090 * k, .820 - .018 * k), (.880 + .090 * (k + 1), .820 - .018 * (k + 1)), (.880 + .090 * (k + 1), .580 - .018 * (k + 1)), (.880 + .090 * k, .580 - .018 * k)]), pittura(c, 0, lucido=.2), .020, .050, smusso=.003)
    targa(0, -.460, 2.840, .760, "bordeaux", "ocra", (("Le Garibaldine", SANCREEK, .100, 2.260, .280, "crema"), ("cucina salentina", SANCREEK, -.220, 1.360, .135, "giallo")), legno=True)


@insegna("gallipoli_vecchia_trattoria_cucina_sal")
def f():
    """Ristorante: la pignata di terracotta accanto al fuoco, che borbotta dalla mattina presto."""
    strada((3.2, 1.9))
    x = -.920
    te = pittura("terracotta", .06, lucido=.5)
    for s in (-1, 1):
        sagomato([spostata(ovale(.170, .180, 32), x + s * .400, .100), spostata(ovale(.100, .110, 32), x + s * .390, .100)[::-1]], .050, te, .040, .018)
    for k in range(7):
        LUCI.append(pannello(goccia(0, 0, .220 + .080 * (k % 2), .120, 90), acceso((1., .40 + .05 * (k % 3), .07), 1.), .024, .182 + .001 * k, x=x - .360 + .120 * k, y=-.620, smusso=.012))
    z = pannello(gi(curva([(x - .260, .360), (x + .260, .360), (x + .300, .240), (x + .460, -.060), (x + .400, -.420), (x + .200, -.600), (x - .200, -.600), (x - .400, -.420), (x - .460, -.060), (x - .300, .240)])), te, .140, .040, smusso=.054)
    pannello(rett(.640, .080, .03), te, .160, .040, x=x, y=.380, smusso=.034)
    pannello(gi([(x - .280, .420), (x + .280, .420), (x + .120, .540), (x - .120, .540)]), te, .130, .050, smusso=.036)
    pannello(poligono(24, .056), te, .090, .060, x=x, y=.570, smusso=.026)
    for v, c in ((.130, "ocra"), (.060, "bosco")):
        tubo([(x - .380 + .760 * k / 16, v - .030 + .022 * (-1) ** k, z - .002) for k in range(1, 16)], .010, pittura(c, 0), morbido=False)
    for s, g in ((-1, 12), (1, -10)):
        pannello(spostata(rett(.800, .120, .04), x, -.790, g), vero("wood_table_worn", .6, tinge=(.44, .28, .17), luce=1.2), .100 + .004 * s, .020, smusso=.040)
    for k, u in enumerate((-.1, .1)):
        tubo([(x + u, .660, .060), (x + u + .04, .730, .060), (x + u - .03, .800, .060), (x + u + .02, .870, .060)], .018, pittura("bianco", 0))
    targa(.680, -.040, 1.480, 1.000, "mattone", "crema", (("Vecchia", BERK, .310, None, .210, "crema"), ("Trattoria", BERK, .050, 1.180, .230, "giallo"), ("cucina salentina", BERK, -.290, 1.180, .150, "crema")), legno=True)


costruisci_tutte()
