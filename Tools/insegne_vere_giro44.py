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


costruisci_tutte()
