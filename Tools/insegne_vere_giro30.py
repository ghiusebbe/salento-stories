"""Le insegne di San Foca, seconda parte (trentesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("sanfoca_del_viale")
def f():
    """Caffè: i lampioni del viale, in fila, accesi anche di mattina."""
    strada((3.2, 1.6), alone=.12)
    fe = pittura("bosco", .14, lucido=.4)
    z = pannello(rett(2.88, .640, .03), pittura("bosco", .15, legno=True), .040, .010, y=-.440, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.009)
    for k in range(5):
        x = -1.160 + .580 * k
        tubo([(x, -.14, .030), (x, .340, .030)], .020, fe, morbido=False)
        for y, q in ((-.09, .040), (.10, .030), (.330, .050)):
            pannello(rett(q * 2, .034, .010), fe, .050, .010, x=x, y=y, smusso=.008)
        LUCI.append(pannello(poligono(44, .135), acceso((1., .74, .36), .8), .060, .012, x=x, y=.500, smusso=.040))
        pannello(gi([(x - .070, .620), (x + .070, .620), (x, .730)]), fe, .050, .012, smusso=.010)
        if k < 4:
            tubo([(x + .02, .250, .026), (x + .290, .140, .026), (x + .56, .250, .026)], .008, fe)
    piatta("Del Viale", PLAYBALL, 0, -.370, z, 1.60, .280, pittura("crema", .06), grasso=.004)
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.630, z, 1.60, .100, pittura("giallo", .03), peso=700)


@insegna("sanfoca_la_beddha_ca_varda_lu_mare")
def f():
    """Bar: lei è di spalle, col cappello largo, e guarda il mare. Non si gira."""
    strada((3.2, 1.6))
    q = rett(2.86, 1.40, .03)
    z = pannello(q, pittura("crema", .08, lucido=.2), .030, .010, smusso=.007)
    def b(p, c, k): ritaglia([gi(p)], q, pittura(c, .08, lucido=.3), z + .0011 * k, .0010, -.008)
    b([(-1.5, .9), (1.5, .9), (1.5, .020), (-1.5, .020)], "salmone", 0)
    b(spostata(poligono(50, .230), .980, .060), "giallo", 1)
    b([(-1.5, .020), (1.5, .020), (1.5, -.9), (-1.5, -.9)], "petrolio", 2)
    for k in range(4):
        y = -.060 - .110 * k
        b(riga([(.98 - .20 - .03 * k, y), (.98 + .20 + .03 * k, y)], .024), "giallo", 3)
    x = -.980
    pannello(gi(curva([(x - .380, -.690), (x - .340, -.420), (x - .120, -.330), (x + .120, -.330), (x + .340, -.420), (x + .380, -.690), (x, -.685)])), pittura("carminio", .06, lucido=.2), .030, z, smusso=.012)
    pannello(gi(curva([(x - .210, .050), (x - .250, -.180), (x - .330, -.400), (x - .230, -.560), (x - .060, -.520), (x + .080, -.590), (x + .250, -.540), (x + .310, -.380), (x + .240, -.180), (x + .210, .050)])), liscio((.085, .040, .020), .25, .8, .05), .024, z + .030, smusso=.012)
    pag = granuloso((.88, .70, .36), (.76, .56, .24), 40, .003, .9)
    zc = pannello(ovale(.440, .250, 60), pag, .030, z + .050, x=x, y=.140, smusso=.014)
    pannello(ovale(.250, .170, 50), pag, .040, zc - .002, x=x, y=.190, smusso=.022)
    sagomato([ovale(.262, .182, 50), ovale(.235, .155, 50)[::-1]], .012, pittura("carminio", .04), zc, .003, x, .185)
    zt = z + .0046
    piatta("La Beddha", LOBSTER, .290, .470, zt, 1.30, .250, pittura("bordeaux", .04))
    piatta("ca varda", LOBSTER, .160, .205, zt, None, .200, pittura("bordeaux", .04))
    piatta("lu Mare", LOBSTER, .180, -.190, zt, 1.06, .250, pittura("panna", .05))
    piatta("caffè · aperitivi", LOBSTER, .280, -.560, zt, 1.24, .125, pittura("panna", .03))


@insegna("sanfoca_terrazza_paletta")
def f():
    """Ristorante: la paletta da spiaggia, rossa, con la sabbia ancora attaccata."""
    strada((3.2, 1.35))
    ro = plastica("rosso", .18, .8)
    a = gi(curva([(.40, -.400), (-.20, -.480), (-.90, -.430), (-1.42, 0), (-.90, .430), (-.20, .480), (.40, .400), (.52, 0)]))
    z = pannello(a, ro, .060, .010, smusso=.022)
    pannello(rett(.700, .170, .05), ro, .090, .010, x=.760, smusso=.040)
    sagomato([gi(raccorda([(1.20, -.290), (1.42, -.250), (1.42, .250), (1.04, .290), (1.04, -.290), (1.20, -.290)], .08)), gi(raccorda([(1.22, -.160), (1.32, -.150), (1.32, .150), (1.15, .160), (1.15, -.160), (1.22, -.160)], .05))[::-1]], .090, ro, .010, .030)
    sa = granuloso((.90, .76, .48), (.78, .60, .32), 60, .006, .9)
    ritaglia([gi([(-1.6, -.6), (-1.02, -.6), (-1.10, -.30), (-1.00, -.10), (-1.14, .08), (-1.04, .28), (-1.12, .6), (-1.6, .6)])], a, sa, z - .001, .010, -.012)
    r = random.Random(3)
    for _ in range(60):
        sagomato([poligono(5, r.uniform(.006, .014))], .006, sa, z - .001, .002, r.uniform(-1.06, -.93), r.uniform(-.32, .32))
    piatta("Terrazza", LILITA, -.330, .150, z + .001, 1.08, .220, pittura("panna", .05))
    piatta("Paletta", LILITA, -.330, -.080, z + .001, .98, .220, pittura("giallo", .05))
    piatta("cucina salentina", LILITA, -.290, -.290, z + .001, 1.00, .105, pittura("panna", .03))


@insegna("sanfoca_il_rifugio_di_capitan_vongola")
def f():
    """Ristorante: la vongola socchiusa, col berretto da capitano: dentro si vedono solo gli occhi."""
    strada((3.2, 1.75))
    gu = granuloso((.78, .68, .52), (.62, .48, .32), 8, .003, .5)
    so = gi(curva([(-1.40, -.120), (-1.10, -.480), (-.60, -.740), (0, -.800), (.60, -.740), (1.10, -.480), (1.40, -.120), (0, -.060)]))
    su = gi(curva([(-1.40, .070), (-1.08, .330), (-.60, .480), (0, .530), (.60, .480), (1.08, .330), (1.40, .070), (0, .130)]))
    pannello(gi([(-1.32, -.16), (1.32, -.16), (1.32, .16), (-1.32, .16)]), pittura("nero", .02, lucido=0), .010, .010, smusso=.001)
    z = pannello(so, gu, .100, .012, smusso=.040)
    zu = pannello(su, gu, .100, .012, smusso=.040)
    bo = pittura("marrone", .02, lucido=.1)
    for k in (1, 2):
        ritaglia([gi(riga([(-1.5, .09)] + [(x, .135 + .125 * k - .10 * (x / 1.3) ** 2 * k) for x in [-1.3 + .13 * j for j in range(21)]], .012))], su, bo, zu - .001, .0016, -.05)
    for s in (-1, 1):
        pannello(ovale(.120, .084, 34), pittura("bianco", 0, lucido=.8), .020, .030, x=s * .180, y=.030, smusso=.008)
        sagomato([poligono(24, .046)], .004, pittura("nero", 0, lucido=1.), .050, .001, s * .180 + .030, .020)
    c = gi(curva([(-.430, .560), (-.52, .740), (-.20, .830), (.20, .830), (.52, .740), (.430, .560), (0, .530)]))
    pannello(c, pittura("bianco", .06), .070, .060, smusso=.022)
    pannello(rett(.90, .100, .03), pittura("notte", .08), .090, .060, y=.540, smusso=.014)
    figura_("anchor", 0, .690, .1305, .130, pittura("ocra", .0))
    piatta("Il Rifugio", SANCREEK, 0, -.240, z, 1.24, .170, pittura("notte", .04))
    piatta("di Capitan Vongola", SANCREEK, 0, -.440, z, 1.76, .170, pittura("notte", .04))
    piatta("cucina salentina", SANCREEK, 0, -.625, z, 1.06, .100, pittura("carminio", .02))


@insegna("sanfoca_la_grave_brace")
def f():
    """Braceria: il peso di ghisa da una tonnellata, poggiato sui carboni accesi."""
    strada((3.2, 1.6), alone=.14)
    gh = granuloso((.085, .082, .080), (.13, .125, .12), 40, .004, .4)
    r = random.Random(11)
    for k in range(40):
        x, y = -1.36 + 2.72 * ((k * .618) % 1), -.640 + r.uniform(-.05, .09)
        p = [(r.uniform(.06, .10) * math.cos(2 * math.pi * j / 7), r.uniform(.05, .08) * math.sin(2 * math.pi * j / 7)) for j in range(7)]
        if k % 3 == 0:
            LUCI.append(sagomato([p], .030, acceso((1., .16, .02), .9), .012 + .006 * (k % 4), .008, x, y))
        else:
            sagomato([p], .040, liscio((.05, .045, .042), .8, .1, .1), .010 + .007 * (k % 5), .010, x, y)
    sagomato([gi(curva([(-.300, .400), (-.340, .580), (-.20, .720), (.20, .720), (.340, .580), (.300, .400)])), gi(curva([(-.200, .400), (-.220, .540), (-.13, .620), (.13, .620), (.220, .540), (.200, .400)]))[::-1]], .070, gh, .020, .024)
    z = pannello(gi(raccorda([(0, -.540), (1.26, -.540), (1.00, .440), (-1.00, .440), (-1.26, -.540), (0, -.540)], .06)), gh, .110, .012, smusso=.040)
    piatta("La Grave", ALFA, 0, .250, z + .001, 1.20, .200, pittura("crema", .06))
    piatta("Brace", ALFA, 0, -.030, z + .001, 1.30, .290, pittura("arancio", .05))
    piatta("cucina salentina", ALFA, 0, -.300, z + .001, 1.20, .105, pittura("crema", .03))
    piatta("1000 kg", OSWALD, 0, -.445, z + .001, None, .080, pittura("grigio", .0), peso=700)


@insegna("sanfoca_arti_falina")
def f():
    """Rosticceria: il quadro moderno: un panzerotto appeso alla parete, con la targhetta."""
    strada((3.2, 1.45))
    le = pittura("nero", .08, lucido=.5)
    sagomato([rett(1.30, 1.24, .004), rett(1.20, 1.14, .002)[::-1]], .060, le, .010, .005)
    pannello(rett(1.21, 1.15, .002), pittura("bianco", .06, lucido=0), .010, .010, smusso=.001)
    pa = gi([(.440 * math.cos(math.radians(g)), .380 * math.sin(math.radians(g)) - .150) for g in range(0, 181, 5)])
    pannello(pa, granuloso((.82, .54, .22), (.64, .36, .10), 8, .004, .6), .060, .022, smusso=.030)
    for k in range(17):
        g = math.radians(180 * k / 16)
        tubo([(.380 * math.cos(g), .330 * math.sin(g) - .150, .078), (.440 * math.cos(g), .385 * math.sin(g) - .150, .052)], .012, granuloso((.70, .42, .15), (.54, .28, .08), 20, .002, .7), morbido=False)
    for s in (-1, 1):
        pannello(rett(.74, .960, .03), pittura("carminio" if s < 0 else "petrolio", .14), .030, .010, x=s * 1.050, smusso=.007)
    piatta("Arte e", BOWLBY, -1.050, .100, .040, .60, .200, pittura("panna", .05))
    piatta("Farina", BOWLBY, 1.050, .100, .040, .60, .200, pittura("panna", .05))
    for k, (x, t) in enumerate(((-1.050, "pizze"), (1.050, "rustici"))):
        piatta(t, BOWLBY, x, -.170, .040, None, .120, pittura("giallo", .03))
    zc = pannello(rett(.460, .110, .004), pittura("panna", .04), .004, .020, y=-.430, smusso=.0006)
    piatta("panzerotti", BOWLBY, 0, -.430, zc, .38, .062, pittura("nero", 0))


@insegna("sanfoca_il_capliccio")
def f():
    """Pasticceria: la giostra coi dolci al posto dei cavalli. Fare i capricci per salirci è normale."""
    strada((3.2, 1.8))
    te = gi([(-1.30, .300), (1.30, .300), (.16, .760), (-.16, .760)])
    z = pannello(te, pittura("panna", .08, lucido=.2), .060, .030, smusso=.014)
    for k in range(-4, 5, 2):
        ritaglia([gi([(k * .290 - .145, .28), (k * .290 + .145, .28), (k * .036 + .018, .78), (k * .036 - .018, .78)])], te, pittura("fucsia", .06, lucido=.2), z, .0014, -.010)
    pannello(poligono(20, .050), metallo("oro", .2, .1, .1), .060, .030, y=.800, smusso=.024)
    for k in range(13):
        x = -1.260 + .210 * k
        pannello(spostata(gi([(-.105 * math.cos(math.radians(g)), -.090 * math.sin(math.radians(g))) for g in range(0, 181, 15)]), x, .290), pittura("fucsia" if k % 2 else "panna", .06), .050, .050, smusso=.006)
    oro_ = metallo("oro", .2, .1, .1)
    for k in range(5):
        x = -1.080 + .540 * k
        y = (.010 if k % 2 else -.070)
        tubo([(x, .230, .030), (x, -.300, .030)], .013, oro_, morbido=False)
        if k % 2 == 0:
            pannello(ovale(.180, .100, 40), granuloso((.84, .56, .22), (.66, .38, .11), 9, .003, .6), .050, .044, x=x, y=y, smusso=.028)
        else:
            sagomato([poligono(36, .125), poligono(30, .046)[::-1]], .044, liscio(col("rosa" if k == 1 else "marrone"), .2, .8, .03), .044, .018, x, y)
    zp = pannello(rett(2.88, .560, .04), pittura("bordeaux", .14, lucido=.3), .090, .010, y=-.560, filo=pittura("ocra", .04), dentro=.028, spesso=.012, smusso=.010)
    piatta("Il Capriccio", LECKERLI, 0, -.490, zp, 1.70, .260, pittura("crema", .05))
    piatta("pasticciotti · dolci salentini", LECKERLI, 0, -.725, zp, 1.60, .110, pittura("giallo", .02))


@insegna("sanfoca_ossu_e_purpa")
def f():
    """Macelleria: l'ossobuco, che dentro ha l'osso e intorno la polpa: il nome è una ricetta."""
    strada((3.2, 1.35))
    a = gi(curva([(-1.42, .040), (-1.24, .400), (-.70, .540), (0, .480), (.70, .560), (1.26, .400), (1.43, 0), (1.20, -.420), (.60, -.540), (-.10, -.480), (-.80, -.560), (-1.28, -.360)]))
    pannello(a, liscio((.88, .80, .68), .35, .6, .04), .070, .010, smusso=.020)
    z = pannello(largo_(a, -.050), granuloso((.60, .075, .060), (.48, .045, .045), 5, .003, .4), .014, .070, smusso=.007)
    gr = liscio((.86, .70, .62), .35, .5, 0)
    for p in (((-1.20, .20), (-.96, .24), (-.80, .36)), ((-1.10, -.30), (-.84, -.34), (-.60, -.44)), ((1.20, .22), (1.06, .34), (.80, .42)), ((1.24, -.14), (1.10, -.28), (.90, -.36))):
        ritaglia([gi(riga(curva(list(p), False, 6), .022))], largo_(a, -.070), gr, z, .0010)
    zo = pannello(spostata(ovale(.350, .320, 60), -.720, .020), liscio((.90, .86, .76), .3, .6, .05), .034, z - .004, smusso=.014)
    sagomato([ovale(.210, .190, 50)], .0030, granuloso((.78, .52, .42), (.66, .38, .30), 30, .002, .5), zo, .001, -.720, .020)
    piatta("Ossu", ALFA, -.720, .020, zo + .003, .32, .130, pittura("bordeaux", .02))
    piatta("e Purpa", ALFA, .360, .090, z + .0012, 1.24, .290, pittura("panna", .05))
    piatta("carne · fornello", ALFA, .380, -.200, z + .0012, 1.16, .120, pittura("giallo", .03))


@insegna("sanfoca_nord_pizza")
def f():
    """Ristorante: l'iceberg: fuori dall'acqua se ne vede una punta, il grosso è la pizza."""
    strada((3.2, 1.7))
    q = rett(2.86, 1.50, .03)
    z = pannello(q, pittura("celeste", .10, lucido=.3), .026, .010, smusso=.006)
    ritaglia([gi([(-1.5, -.9), (1.5, -.9)] + [(1.5 - .1 * k, .260 + .016 * math.sin(1.1 * k)) for k in range(31)])], q, liscio(col("blu"), .1, 1., .03), z, .0010, -.006)
    b = gi([(-.52, .700), (-.20, .640), (.02, .720), (.30, .560), (.52, .270), (1.16, .180), (1.24, -.080), (.96, -.420), (.40, -.680), (-.30, -.700), (-.98, -.460), (-1.26, -.060), (-1.12, .190), (-.74, .270)])
    sagomato([b], .0040, liscio((.64, .84, .92), .1, 1., .05), z + .001, .001)
    ritaglia([gi([(-1.5, .262), (1.5, .262), (1.5, 1), (-1.5, 1)])], b, pittura("bianco", .05, lucido=.4), z + .005, .0016, -.002)
    for p in ([(-.20, .640), (-.06, .46), (-.16, .280), (-.34, .44)], [(.30, .560), (.16, .44), (.24, .280), (.44, .290)]):
        ritaglia([gi(p)], b, pittura("celeste", .04, lucido=.4), z + .0064, .0010, -.004)
    piatta("Nord Pizza", CHANGO, 0, .010, z + .006, 1.84, .280, pittura("blu", .04))
    piatta("cucina salentina", CHANGO, 0, -.290, z + .006, 1.30, .115, pittura("carminio", .02))


@insegna("sanfoca_sottovento_e_sottovuoto")
def f():
    """Trattoria: il vasetto con la guarnizione arancione, coricato: chiuso così, il vento non entra."""
    strada((3.2, 1.4))
    ve = liscio((.66, .80, .78), .06, 1., .03)
    pannello(rett(.090, .960, .03), plastica("arancio", .3, .6), .100, .012, x=.930, smusso=.030)
    a = gi(raccorda([(0, -.560), (.74, -.560), (.88, -.420), (.88, .420), (.74, .560), (-1.43, .560), (-1.43, -.560), (0, -.560)], .10))
    z = pannello(a, ve, .090, .010, smusso=.036)
    pannello(gi(raccorda([(1.06, -.440), (1.14, -.440), (1.30, -.300), (1.30, .300), (1.14, .440), (.98, .440), (.98, -.440), (1.06, -.440)], .06)), ve, .084, .012, smusso=.028)
    acc = metallo("acciaio", .2, .1, .1)
    tubo([(.74, .600, .050), (1.20, .560, .050), (1.42, .300, .060), (1.42, -.300, .060), (1.20, -.560, .050), (.74, -.600, .050)], .014, acc)
    tubo([(.86, -.10, .112), (1.20, -.10, .112), (1.42, -.05, .070)], .013, acc)
    tubo([(.86, .10, .112), (1.20, .10, .112), (1.42, .05, .070)], .013, acc)
    zt = pannello(rett(2.04, .860, .03), pittura("crema", .12, lucido=0), .004, z + .001, x=-.310, filo=pittura("bosco", .04), dentro=.030, spesso=.011, smusso=.001)
    piatta("Sottovento", OLEO, -.310, .230, zt, 1.50, .220, pittura("bosco", .04, lucido=0))
    piatta("e Sottovuoto", OLEO, -.310, -.040, zt, 1.64, .220, pittura("bosco", .04, lucido=0))
    piatta("cucina salentina", OLEO, -.310, -.290, zt, 1.10, .110, pittura("carminio", .02, lucido=0))


@insegna("sanfoca_punto_cieco")
def f():
    """Rosticceria: lo specchio tondo degli incroci, e quello che non si vedeva era la pizza."""
    strada((3.2, 1.7))
    x0 = -.700
    pannello(poligono(100, .760), plastica("arancio", .25, .6), .060, .010, x=x0, smusso=.024)
    c = spostata(poligono(90, .660), x0, 0)
    z = pannello(c, liscio((.62, .80, .90), .05, 1., 0), .010, .064, smusso=.005)
    def b(p, t, k): ritaglia([gi(p)], c, pittura(t, .06, lucido=.5), z + .0011 * k, .0010, -.006)
    b([(x0 - .8, -.06), (x0, .02), (x0 + .8, -.06), (x0 + .8, -.8), (x0 - .8, -.8)], "salvia", 0)
    b([(x0 - .44, -.8), (x0 + .44, -.8), (x0 + .060, .010), (x0 - .060, .010)], "ardesia", 1)
    b([(x0 - .8, -.10), (x0 - .30, .00), (x0 - .30, .30), (x0 - .8, .42)], "crema", 2)
    b([(x0 + .8, -.10), (x0 + .30, .00), (x0 + .30, .26), (x0 + .8, .36)], "mattone", 2)
    for y, h, w in ((-.56, .12, .040), (-.34, .09, .028), (-.18, .06, .018)):
        b(spostata(rett(w, h), x0, y), "panna", 3)
    zp = pannello(rett(1.50, .900, .04), pittura("notte", .15, lucido=.3), .034, .010, x=.690, smusso=.008)
    piatta("Punto", BOWLBY, .740, .240, zp, 1.00, .240, pittura("panna", .05))
    piatta("Cieco", BOWLBY, .740, -.040, zp, 1.00, .240, pittura("arancio", .05))
    piatta("pizze · rustici", BOWLBY, .740, -.250, zp, 1.06, .098, pittura("panna", .02))
    piatta("panzerotti", BOWLBY, .740, -.375, zp, None, .098, pittura("panna", .02))


@insegna("sanfoca_clispy")
def f():
    """Rosticceria: il sacchetto gonfio delle patatine, coi bordi saldati a dentini."""
    strada((3.2, 1.55))
    n = 24
    bs = [(-1.43 + .030 * (k % 2), -.620 + 1.24 * k / n) for k in range(n, -1, -1)]
    bd = [(1.43 - .030 * (k % 2), -.620 + 1.24 * k / n) for k in range(n + 1)]
    pannello(gi(bs + bd), liscio((.80, .60, .10), .16, 1., .05), .020, .010, smusso=.004)
    for s in (-1, 1):
        for k in range(4):
            scatola(.008, 1.20, .004, liscio((.58, .40, .05), .2, .9, 0), s * (1.385 - .030 * k), 0, .029, .001)
    a = gi(curva([(-1.26, -.600), (-1.28, 0), (-1.26, .600), (-.60, .630), (0, .620), (.60, .630), (1.26, .600), (1.28, 0), (1.26, -.600), (.60, -.630), (0, -.620), (-.60, -.630)]))
    z = pannello(a, liscio(col("giallo"), .14, 1., .05), .090, .012, smusso=.060)
    a2 = largo_(a, -.062)
    ritaglia([gi([(-1.5, -.9), (1.5, -.9), (1.5, -.260), (.5, -.180), (-.5, -.330), (-1.5, -.220)])], a2, pittura("carminio", .05, lucido=.7), z, .0012)
    piatta("Crispy", BANGERS, 0, .170, z + .0014, 1.90, .460, pittura("carminio", .04))
    piatta("pizze · rustici · panzerotti", BANGERS, 0, -.420, z + .0014, 1.90, .145, pittura("panna", .03))


@insegna("sanfoca_sfizi_di_oceano")
def f():
    """Ristorante: la maschera da sub, e nel vetro c'è il menù che nuota."""
    strada((3.2, 1.1))
    ne = plastica("nero", .3, .5)
    for s in (-1, 1):
        pannello(rett(.300, .200, .03), ne, .030, .010, x=s * 1.300, y=.020, smusso=.012)
    a = gi(curva([(-1.20, .100), (-1.10, .420), (-.50, .490), (0, .480), (.50, .490), (1.10, .420), (1.20, .100), (1.06, -.340), (.50, -.430), (.24, -.400), (.12, -.250), (0, -.210), (-.12, -.250), (-.24, -.400), (-.50, -.430), (-1.06, -.340)]))
    pannello(a, plastica("giallo", .2, .8), .090, .012, smusso=.030)
    v = largo_(a, -.060)
    z = pannello(v, liscio(col("petrolio"), .05, 1., 0), .004, .101, smusso=.001)
    ritaglia([gi([(-1.5, .6), (1.5, .6), (1.5, .330), (-1.5, .360)])], v, liscio(col("acqua"), .05, 1., 0), z, .0006)
    piatta("Sfizi", LOBSTER, -.640, .130, z + .001, .70, .230, pittura("panna", .05))
    piatta("dell'Oceano", LOBSTER, .400, .130, z + .001, 1.20, .230, pittura("panna", .05))
    piatta("cucina", LOBSTER, -.620, -.190, z + .001, None, .125, pittura("giallo", .02))
    piatta("salentina", LOBSTER, .620, -.190, z + .001, None, .125, pittura("giallo", .02))


@insegna("sanfoca_vecchia_salumeria_del_corso")
def f():
    """Market: la mortadella affettata, rosa, coi cubetti di lardo e i pistacchi."""
    strada((3.2, 1.6))
    ro = granuloso((.90, .58, .55), (.86, .52, .50), 24, .0015, .4)
    for k in (2, 1):
        pannello(ovale(1.43 - .03 * k, .700, 110, .9), ro, .012, .010 + .010 * (2 - k), x=.030 * k * (1 if k == 1 else -1), y=.010, smusso=.003)
    a = ovale(1.36, .700, 110, .9)
    pannello(a, liscio((.62, .26, .16), .4, .5, .05), .016, .036, smusso=.004)
    z = pannello(largo_(a, -.018), ro, .003, .050, smusso=.0006)
    r = random.Random(8)
    fatte = []
    for _ in range(500):
        x, y = r.uniform(-1.26, 1.26), r.uniform(-.62, .62)
        if not O.nel_pieno(x, y, [largo_(a, -.080)]) or (abs(x) < 1.02 and -.42 < y < .44) or any((x - u) ** 2 + (y - v) ** 2 < .014 for u, v in fatte):
            continue
        fatte.append((x, y))
        if len(fatte) % 4 == 0:
            sagomato([ovale(.032, .022, 16)], .0010, pittura("verde", .05), z, .0002, x, y, r.uniform(0, 180))
        else:
            sagomato([rett(r.uniform(.04, .07), r.uniform(.035, .055), .012)], .0010, liscio((.94, .86, .80), .4, .5, 0), z, .0002, x, y, r.uniform(0, 90))
    piatta("Vecchia Salumeria", OLEO, 0, .250, z, 1.90, .230, pittura("bordeaux", .04))
    piatta("del Corso", OLEO, 0, .000, z, None, .210, pittura("bordeaux", .04))
    piatta("alimentari · casa", OLEO, 0, -.270, z, 1.24, .125, pittura("bosco", .02))


@insegna("sanfoca_selfluit")
def f():
    """Frutta e verdura: la frutta che si fa la foto da sola, stretta stretta per entrarci tutta."""
    strada((3.2, 1.45))
    pannello(rett(2.86, 1.30, .14), plastica("nero", .15, .9), .060, .010, smusso=.022)
    q = spostata(rett(2.36, 1.14, .03), -.050, 0)
    z = pannello(q, pittura("celeste", .04, lucido=.7), .003, .069, smusso=.0006)
    sagomato([poligono(40, .110), poligono(40, .088)[::-1]], .004, plastica("grigio"), .069, .001, 1.280, 0)
    sagomato([poligono(40, .074)], .004, pittura("bianco", 0, lucido=.8), .069, .001, 1.280, 0)
    def b(p, c, k): ritaglia([gi(p)], q, pittura(c, .05, lucido=.5), z + .0011 * k, .0010)
    def occhi(x, y, k):
        for s in (-1, 1):
            b(spostata(ovale(.038, .046, 20), x + s * .060, y), "bianco", k); b(spostata(poligono(14, .018), x + s * .056, y + .008), "nero", k + 1)
        b(riga([(x - .07, y - .085), (x, y - .115), (x + .07, y - .085)], .018), "nero", k)
    b(curva([(-1.26, -.62), (-1.20, -.10), (-.94, .060), (-.66, -.10), (-.60, -.62)]), "carminio", 0); occhi(-.93, -.14, 1)
    b(spostata(goccia(0, 0, .20, .09, 50), -.93, .03), "verde", 2)
    b(curva([(.60, -.62), (.58, -.20), (.80, -.02), (1.02, .02), (1.20, -.10), (1.22, -.62)]), "arancio", 0); occhi(.88, -.20, 1)
    b(spostata(goccia(0, 0, .18, .08, 130), .90, -.01), "verde", 2)
    b(curva([(-.34, -.62), (-.30, -.26), (0, -.16), (.30, -.26), (.34, -.62)]), "viola", 0); occhi(0, -.34, 1)
    piatta("Self Fruit", LILITA, -.050, .250, z + .003, 1.80, .320, pittura("bordeaux", .04))
    piatta("frutta · verdura", LILITA, -.050, .010, z + .003, .96, .115, pittura("blu", .02))


@insegna("sanfoca_sacamfo")
def f():
    """Caffè: i bicchierini di carta infilati uno nell'altro, e l'ultimo porta il nome."""
    strada((3.2, 1.3))
    bi = [pittura(c, .06, lucido=.3) for c in ("panna", "carminio")]
    for k in range(8):
        x = -1.420 + .125 * k
        pannello(gi([(x, -.400), (x + .6, -.330), (x + .6, .330), (x, .400)]), bi[k % 2], .050 + .0045 * k, .010, smusso=.010)
        pannello(rett(.050, .880, .024), bi[0], .058 + .0045 * k, .010, x=x + .010, smusso=.020)
    a = gi([(-.440, -.420), (1.36, -.290), (1.36, .290), (-.440, .420)])
    z = pannello(a, pittura("carminio", .08, lucido=.3), .096, .010, smusso=.018)
    pannello(rett(.060, .930, .028), pittura("panna", .05), .110, .010, x=-.440, smusso=.024)
    ritaglia([gi([(-.36, -.5), (1.5, -.5), (1.5, -.215), (-.36, -.300)]), gi([(-.36, .5), (1.5, .5), (1.5, .215), (-.36, .300)])], a, pittura("panna", .05, lucido=.3), z, .0010, -.012)
    piatta("Sacamfò", PAYTONE, .500, .060, z + .001, 1.50, .250, pittura("panna", .05))
    piatta("caffè · cornetti · pasticciotti", PAYTONE, .510, -.145, z + .001, 1.46, .086, pittura("giallo", .02))


@insegna("sanfoca_spoirer")
def f():
    """Rosticceria: il finale è coperto dalle strisce nere, ma una parola è rimasta fuori."""
    strada((3.2, 1.5))
    z = pannello(rett(2.86, 1.24, .01), pittura("panna", .12, lucido=0), .022, .010, smusso=.003)
    ne = pittura("nero", .04, lucido=0)
    zs = pannello(rett(2.86, .400, .01), pittura("carminio", .10, lucido=.2), .006, z - .001, y=.420, smusso=.001)
    piatta("SPOILER", BOWLBY, 0, .425, zs, 1.90, .270, pittura("panna", .04))
    def testo(t, x, y, a=.110): piatta(t, "CourierPrime.ttf", x, y, z, None, a, ne, ancora="s", peso=700)
    testo("Alla fine", -1.300, .090)
    scatola(.780, .130, .0012, ne, .180, .104, z, 0)
    scatola(.560, .130, .0012, ne, .990, .104, z, 0)
    scatola(1.300, .130, .0012, ne, -.650, -.110, z, 0)
    testo("e poi", .060, -.120)
    scatola(.640, .130, .0012, ne, .880, -.108, z, 0)
    testo("si mangiano", -1.300, -.330)
    piatta("pizze · rustici · panzerotti", CAVEAT, .480, -.330, z, 1.66, .150, pittura("carminio", 0, lucido=0))
    piatta("fine", "CourierPrime.ttf", 0, -.520, z, None, .085, ne, peso=700)


@insegna("sanfoca_cose_di_dimora")
def f():
    """Bazar: il ferro da stiro di ghisa, di quelli che si scaldavano coi carboni."""
    strada((3.2, 1.6))
    gh = granuloso((.055, .060, .072), (.09, .095, .11), 40, .003, .35)
    a = gi(curva([(-1.43, -.560), (-1.16, -.240), (-.60, -.020), (.20, .080), (1.10, .100), (1.30, .020), (1.34, -.300), (1.32, -.600), (.5, -.610), (-.6, -.605)]))
    z = pannello(a, gh, .100, .012, smusso=.040)
    pannello(gi(raccorda([(0, -.700), (1.38, -.700), (1.38, -.600), (-1.36, -.600), (-1.45, -.700), (0, -.700)], .02)), metallo("acciaio", .2, .1, .2), .112, .010, smusso=.014)
    for x in (-.420, .880):
        pannello(gi(curva([(x - .070, .000), (x - .050, .300), (x - .070, .480), (x + .070, .480), (x + .050, .300), (x + .070, .000)])), gh, .050, .030, smusso=.018)
    pannello(spostata(gi(coricato([(-.74, .060), (-.60, .100), (-.10, .088), (.50, .100), (1.06, .100), (1.20, .060)])), 0, .560), vero("lacquered_cherry_wood", .6, tinge=(.52, .20, .07), forza=.5, luce=1.3, lucido=.6), .090, .020, smusso=.042)
    piatta("Cose di Dimora", YESEVA, .200, -.170, z + .001, 1.94, .240, pittura("crema", .05))
    piatta("casalinghi · regali", YESEVA, .160, -.430, z + .001, 1.40, .125, pittura("ocra", .03))


@insegna("sanfoca_la_boutique_dei_gusti")
def f():
    """Alimentari: i peperoncini appesi in fila alle mollette, come la collezione nuova."""
    strada((3.2, 1.5))
    tubo([(-1.44, .600, .030), (-.70, .560, .034), (0, .550, .034), (.70, .560, .034), (1.44, .600, .030)], .010, corda_())
    le = vero("oak_veneer_01", .3, tinge=(.84, .64, .38), luce=1.35)
    for k in range(11):
        x = -1.300 + .260 * k
        c = ("carminio", "arancio", "carminio", "bosco")[k % 4]
        s = 1 if k % 2 else -1
        pannello(gi(curva([(x - .050, .440), (x - .062, .300), (x - .030 + s * .02, .140), (x + s * .060, .020), (x + .034 + s * .020, .160), (x + .062, .300), (x + .050, .440)])), liscio(col(c), .10, 1., .03), .060, .014, smusso=.024)
        tubo([(x, .440, .044), (x + .01 * s, .520, .044)], .014, pittura("bosco", 0))
        pannello(rett(.044, .150, .006), le, .030, .046, x=x, y=.550, smusso=.005)
    z = pannello(rett(2.86, .640, .32), pittura("nero", .10, lucido=.6), .036, .010, y=-.360, filo=metallo("oro", .2, .1, .1), dentro=.030, spesso=.012, smusso=.009)
    piatta("La Boutique dei Gusti", PLAYBALL, 0, -.290, z, 2.20, .240, pittura("crema", .05), grasso=.004)
    piatta("prodotti tipici", JOSEFINO, 0, -.545, z, 1.00, .110, pittura("ocra", .02), peso=700)


costruisci_tutte()
