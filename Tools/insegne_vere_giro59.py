"""Le insegne di Casarano rifatte, prima parte (cinquantanovesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("casarano_le_locante_di_toto")
def f():
    """Locanda: il cartellino da maniglia delle camere, steso per largo, col buco da una parte."""
    strada((3.2, 1.35))
    a = rett(2.88, 1.10, .12)
    buco = spostata(cerchio(.290), -1.010, 0)
    taglio = [(-1.60, .050), (-1.15, .110), (-1.15, -.110), (-1.60, -.050)]
    b = margine([a], 0, .01, meno=[buco, verso_su(taglio)])
    z0 = .010
    sagomato(b, .030, liscio(col("carminio"), .35, .5, .1), z0, .008)
    filetto(spostata(rett(2.00, .960, .06), .380, 0), 0, .010, pittura("oro", .05), .0408)
    tornito([(.0, 0), (.060, 0), (.060, .080), (.120, .100), (.150, .150), (.120, .190), (0, .205)], metallo("ottone", .18, .1, .2), -1.010, 0, .010, "Z", 40)
    piatta("La Locanda", PLAYBALL, .380, .235, .0408, 1.50, .250, pittura("crema", .03))
    piatta("di TOTÒ", LIMELIGHT, .380, -.080, .0408, 1.60, .270, pittura("oro", .03))
    piatta("cucina salentina", LIMELIGHT, .380, -.360, .0408, 1.20, .110, pittura("crema", .03))


@insegna("casarano_corte_iv")
def f():
    """Trattoria: la carta da gioco coricata, con la corona dritta sopra e quella a testa in giù sotto."""
    strada((3.2, 1.45))
    z = pannello(rett(2.80, 1.22, .10), liscio(col("bianco"), .3, .5, .1), .022, .010)
    filetto(rett(2.80, 1.22, .10), .070, .008, pittura("blu", .03), z)
    for s in (1, -1):
        g = 0 if s > 0 else 180
        figura_("queen-crown", 0, s * .420, z, .330, pittura("oro", .03), gradi=g)
        piatta("IV", CINZEL, -s * 1.120, s * .385, z, None, .180, pittura("carminio", .03), peso=900, gradi=g)
        figura_("hearts", -s * 1.120, s * .215, z, .120, pittura("carminio", .03), gradi=g)
    piatta("CORTE IV", CINZEL, 0, .060, z, 1.90, .300, pittura("blu", .03), peso=900)
    piatta("cucina salentina", CINZEL, 0, -.205, z, 1.30, .110, pittura("carminio", .03), peso=800)


@insegna("casarano_valente_ristorante_del_salen")
def f():
    """Ristorante: la cintura del campione dei pesi massimi, cuoio nero e piastre d'oro."""
    strada((3.2, 1.45))
    a = curva([(-1.47, .17), (-.80, .30), (0, .34), (.80, .30), (1.47, .17), (1.47, -.17), (.80, -.30), (0, -.34), (-.80, -.30), (-1.47, -.17)])
    z = pannello(verso_su(a), vero("brown_leather", .8, tinge=(.050, .035, .030), lucido=.4), .024, .010, smusso=.006)
    cuciti(largo_(verso_su(a), -.030), pittura("crema", .05), z, .050, .0035)
    oro = metallo("oro", .2, .1, .25)
    zo = pannello(ovale(.980, .640, 90, .9), oro, .030, z, smusso=.012)
    zr = pannello(ovale(.880, .545, 90, .9), pittura("carminio", .08, lucido=.6), .006, zo)
    for s in (-1, 1):
        zz = pannello(ovale(.190, .215, 40), oro, .020, z, x=s * 1.200, smusso=.008)
        figura_("lion", s * 1.200, 0, zz, .250, pittura("bordeaux", .03))
    piatta("VALENTE", ALFA, 0, .190, zr, 1.36, .260, pittura("crema", .03))
    piatta("Ristorante del Salentu", OLEO, 0, -.060, zr, 1.40, .150, pittura("oro", .02))
    piatta("cucina salentina", OSWALD, 0, -.265, zr, .96, .115, pittura("crema", .03), spazio=.04)


@insegna("casarano_malaho")
def f():
    """Trattoria esotica: canne di bambù legate con la corda, e le lettere intagliate storte."""
    strada((3.2, 1.45))
    r = random.Random(4)
    for k in range(7):
        y = -.480 + .160 * k
        m = granuloso((.62, .46, .18), (.50, .35, .12), 9, .003) if k % 2 else granuloso((.70, .54, .24), (.55, .40, .15), 9, .003)
        w = 1.38 + r.uniform(-.03, .07)
        pr, x = [(0, -w)], -w
        while x < w - .1:
            n = min(w, x + r.uniform(.42, .58))
            pr += [(.070, x + .002), (.076, x + .020), (.066, x + .045), (.066, n - .030)]
            x = n
        tornio_x(pr + [(.070, w), (0, w)], m, 0, y, .080)
    for x in (-1.12, 1.12):
        for k in range(4):
            tubo([(x + .030 * k, -.600, .060), (x + .030 * k + .01, -.560, .156), (x + .030 * k - .01, 0, .162), (x + .030 * k, .560, .156), (x + .030 * k, .600, .060)], .012, corda_())
    for l, x, al, m in in_fila("MALAHO", BOWLBY, 2.00, .520, .030):
        scritta(l, BOWLBY, x, .090, .160, None, al, pittura("petrolio", .15, legno=True), d=.030, smusso=.006, gradi=r.uniform(-6, 6))
    z = pannello(rotta(1.50, .190, .006, .07, 3), pittura("arancio", .15, legno=True), .020, .160, y=-.330)
    piatta("cucina salentina", BOWLBY, 0, -.330, z, 1.24, .110, pittura("cacao", .05))


@insegna("casarano_da_nonno_pino")
def f():
    """Pizzeria: il tronco del pino segato di sbieco, con la corteccia attorno e gli anelli degli anni."""
    strada((3.2, 1.5))
    f_ = lambda a, b: curva([(a * (1 + .018 * math.sin(5 * t) + .012 * math.sin(3 * t + 1)) * math.cos(t), b * (1 + .03 * math.sin(4 * t + 2)) * math.sin(t)) for t in (2 * math.pi * k / 26 for k in range(26))])
    sagomato([f_(1.44, .680)], .060, granuloso((.16, .085, .045), (.09, .045, .025), 30, .014), .010, .016)
    z = pannello(f_(1.36, .610), vero("oak_veneer_01", 1.8, tinge=(.76, .58, .36), forza=.5, luce=1.4), .008, .064)
    an = liscio((.50, .33, .17), .8, 0, 0)
    for k in (.95, .88, .80, .30, .22, .14, .07):
        b = f_(1.36 * k, .610 * k)
        sagomato([largo_(b, .004), b[::-1]], .0005, an, z, .0001)
    ver = pittura("bosco", .08)
    piatta("Da Nonno Pino", OLEO, 0, .110, z + .001, 2.02, .340, ver)
    piatta("pizze · rustici · panzerotti", OLEO, 0, -.240, z + .001, 1.50, .125, pittura("carminio", .05))
    figura_("curled-leaf", 0, .385, z + .001, .170, ver)


@insegna("casarano_su_castetthru")
def f():
    """Trattoria: il ponte levatoio visto di faccia, assi grosse, chiodi e le due catene che lo tirano su."""
    strada((3.2, 1.55))
    leg = vero("wood_planks_dirt", 1.0, tinge=(.40, .26, .15), forza=.6, luce=1.05)
    for k in range(5):
        scatola(2.66, .186, .040, leg, 0, -.540 + .192 * k, .010 + .001 * (k % 2), .006)
    fer = metallo("ferro", .5, .2, .3)
    for x in (-1.16, 1.16):
        scatola(.110, .960, .012, fer, x, -.155, .050, .003)
        for k in range(5):
            borchia(x, -.540 + .192 * k, .062, .022, fer)
        catena((x, .290, .080), (x * 1.22, .740, .050), fer, .085, .012)
    z = .0515
    piatta("Lu Casteddhru", GOTICO, 0, -.030, z, 1.96, .360, pittura("crema", .08))
    piatta("cucina salentina", GOTICO, 0, -.420, z, 1.50, .150, pittura("crema", .03))


@insegna("casarano_outside")
def f():
    """Bar: la cornice è vuota e il nome se ne sta andando fuori, lettera dopo lettera."""
    strada((3.2, 1.5))
    cornice(1.90, .90, [(0, 0), (0, .050), (.045, .065), (.085, .040), (.110, .040), (.110, 0)], metallo("oro", .25, .2, .3), -.440, .145, .010)
    col_ = ("blu", "blu", "blu", "azzurro", "azzurro", "arancio", "arancio")
    for k, (l, x) in enumerate(zip("OUTSIDE", (-1.050, -.620, -.235, .125, .440, .790, 1.240))):
        scritta(l, ARCHIVO, x, .145 + (0 if k < 5 else .030 * (k - 4)), .010 + (.075 if k >= 4 else 0), None, .400, pittura(col_[k], .1, lucido=.5), d=.040, smusso=.005, gradi=(0, 0, 0, 0, 0, -7, -16)[k])
    z = pannello(rett(2.10, .180, .02), pittura("blu", .12, lucido=.4), .018, .010, x=.340, y=-.600)
    piatta("caffè · cornetti · pasticciotti", MONT, .340, -.600, z, 1.86, .110, pittura("bianco", .03), peso=700)


@insegna("casarano_la_paolina")
def f():
    """Parrucchiera: il divanetto stile impero, velluto rosa e legno dorato, col nome sul sedile."""
    strada((3.2, 1.5))
    oro = metallo("oro", .25, .15, .25)
    a = curva([(-1.20, -.36), (-1.26, .05), (-1.44, .40), (-1.30, .60), (-1.08, .50), (-1.00, .16), (-.60, .10), (.55, .14), (.90, .26), (1.10, .56), (1.34, .58), (1.42, .36), (1.26, .05), (1.20, -.36)])
    a = verso_su(a)
    sagomato([largo_(a, .035)], .040, oro, .010, .010)
    z = pannello(a, stoffa("rosa", .3, .1), .040, .030, smusso=.020)
    for s in (-1, 1):
        ricciolo(s * 1.24, .440, z, .075, 1.4, oro, .010, s)
        tornito([(.050, 0), (.040, .05), (.022, .12), (.034, .17), (.018, .24)], oro, s * 1.06, -.660, .060)
    zb = pannello(rett(2.52, .170, .03), pittura("bordeaux", .1, lucido=.5), .030, .050, y=-.390)
    piatta("taglio · piega", JOSEFINO, 0, -.390, zb, .90, .125, pittura("crema", .02))
    piatta("La Paolina", PARISIENNE, 0, -.100, z, 1.84, .400, pittura("bordeaux", .03), grasso=.007)


@insegna("casarano_morum")
def f():
    """Vino sfuso: un grappolo coricato, e cinque acini grossi portano le lettere."""
    strada((3.2, 1.5))
    r = random.Random(6)
    vio = [liscio(c, .12, .9, .05) for c in ((.16, .035, .20), (.22, .05, .26), (.12, .025, .15))]
    for k in range(40):
        x = r.uniform(-1.20, 1.16)
        y = r.choice((-1, 1)) * r.uniform(.22, .48) * (1 - .35 * abs(x))
        sagomato([cerchio(.150, 30)], .080, vio[k % 3], .006 + .0006 * k, .035, x, y + .04)
    for l, x in zip("MORUM", (-1.140, -.570, 0, .570, 1.140)):
        sagomato([cerchio(.310, 50)], .120, vio[1], .012, .060, x, .050)
        scritta(l, CINZEL, x, .050, .1325, None, .270, pittura("crema", .03), d=.006, smusso=.002, peso=900)
    for s, g in ((-1, 150), (1, 30)):
        sagomato([goccia(0, 0, .42, .24, g)], .012, pittura("verde", .1), .120, .003, s * .10, .480)
    z = pannello(rett(1.90, .200, .10), pittura("bosco", .12, lucido=.4), .020, .110, y=-.520)
    piatta("vino sfuso · bottiglie", CINZEL, 0, -.520, z, 1.60, .115, pittura("crema", .03), peso=800)


@insegna("casarano_al_civico_7")
def f():
    """Trattoria: un sette solo, largo tre metri, e il nome corre dentro la sua stanga."""
    strada((3.2, 1.6))
    a = [(-1.44, .68), (1.44, .68), (1.44, .26), (.60, -.70), (.02, -.70), (.74, .16), (-1.44, .16)]
    z = pannello(verso_su(a), liscio(col("blu"), .12, .9, .08), .050, .010, smusso=.012)
    filetto(verso_su(a), .040, .012, pittura("bianco", .03), z)
    piatta("AL CIVICO", ARCHIVO, -.160, .420, z, 2.10, .290, pittura("bianco", .03))
    sul_muro("cucina salentina", ARCHIVO, -.730, -.100, 1.40, .140, pittura("blu", .05))
    figura_("knife-fork", -.740, -.420, .002, .340, pittura("blu", .05))


@insegna("casarano_rodolfo")
def f():
    """Bar: lettere marroni di legno, le corna della renna in cima e il naso rosso al posto dell'ultima O."""
    strada((3.2, 1.55))
    leg = pittura("cacao", .15, legno=True)
    for s in (-1, 1):
        for p in ([(.10, .10), (.30, .34), (.62, .46), (.90, .62)], [(.30, .34), (.26, .62)], [(.55, .43), (.52, .66)], [(.72, .52), (1.00, .46)]):
            tubo([(s * x * .9 - .05, y + .05, .050) for x, y in p], .030, leg)
    fila = in_fila("RODOLFO", LILITA, 2.84, .500, .025)
    for k, (l, x, al, m) in enumerate(fila):
        if k == 6:
            tornito([(m * 1.02, 0), (m * 1.0, .05), (m * .8, .12), (m * .4, .165), (0, .175)], liscio(col("rosso"), .06, 1., 0), x, -.170, .012, "Z", 50)
        else:
            scritta(l, LILITA, x, -.170, .012, None, al, pittura("mattone" if l != "O" else "cacao", .12, legno=True), d=.050, smusso=.008)
    sul_muro("colazioni · merende", LILITA, 0, -.580, 1.56, .150, pittura("bosco", .05))


@insegna("casarano_itaria")
def f():
    """Bar: il nastro tricolore che sventola per tutta la facciata, e sopra il corsivo blu."""
    strada((3.2, 1.35))
    g = lambda x: .100 * math.sin(x * 2.5 + .4)
    xs = [-1.45 + 2.90 * k / 80 for k in range(81)]
    for i, (c, y) in enumerate((("verde", .260), ("bianco", 0), ("rosso", -.260))):
        sagomato([[(x, y - .132 + g(x)) for x in xs] + [(x, y + .132 + g(x)) for x in xs[::-1]]], .024, pittura(c, .15, lucido=.5), .010, .005)
    scritta("Italia", KAUSHAN, -.05, .070, .036, 1.96, .640, pittura("crema", .04), d=.010, grasso=.032, smusso=.003)
    scritta("Italia", KAUSHAN, -.05, .070, .0465, 1.96, .640, pittura("blu", .06, lucido=.5), d=.018, smusso=.005)
    z = pannello(rett(1.50, .180, .09), pittura("blu", .1, lucido=.5), .018, .038, x=.30, y=-.455)
    piatta("caffè · aperitivi", KAUSHAN, .30, -.455, z, 1.16, .130, pittura("bianco", .03))


@insegna("casarano_lost_ffound")
def f():
    """Cocktail bar: l'etichetta della valigia smarrita, con lo spago, il timbro e una F di troppo."""
    strada((3.2, 1.45))
    a = spostata(raccorda([(0, -.52)] + [(-1.20, -.52), (-1.45, -.20), (-1.45, .20), (-1.20, .52), (1.30, .52), (1.30, -.52)] + [(0, -.52)], .05)[:-1], .02, 0, -2)
    car = vero("rough_linen", 1.4, tinge=(.78, .60, .36), forza=.7, luce=1.6)
    z = pannello(verso_su(a), car, .010, .014, smusso=.002)
    o = spostata([(-1.26, 0)], .02, 0, -2)[0]
    sagomato(anello(.075, .075, .030, 30), .006, pittura("mattone", .05), z, .001, *o)
    sagomato([cerchio(.046, 24)], .0006, liscio((.02, .015, .01), .9, 0, 0), z + .001, .0001, *o)
    tubo([(o[0], o[1], .030), (-1.38, .20, .050), (-1.30, .52, .040), (-1.42, .72, .020)], .009, corda_())
    bi, ro = sbiadito((.035, .03, .035), (.62, .46, .26), .12, 18), sbiadito(col("carminio"), (.62, .46, .26), .2, 16)
    piatta("LOST &", OVERPASS, .050, .210, z, 1.50, .270, bi, peso=900, gradi=-2)
    piatta("FFOUND", OVERPASS, .050, -.110, z, 1.70, .280, bi, peso=900, gradi=-2)
    piatta("cocktail · aperitivi", OVERPASS, .050, -.380, z, 1.50, .120, bi, peso=800, gradi=-2)
    sagomato(anello(.200, .200, .014, 50), .0006, ro, z + .0012, .0001, 1.060, .240, 14)
    figura_("martini", 1.060, .240, z + .0012, .210, ro, gradi=14)


@insegna("casarano_nonna_mia")
def f():
    """Trattoria: il grembiule della nonna, coi fiorellini, il tascone e i lacci ai lati."""
    strada((3.2, 1.5))
    a = verso_su(curva([(-1.15, .52), (-.4, .56), (.4, .56), (1.15, .52), (1.30, .0), (1.34, -.50), (.7, -.63), (0, -.66), (-.7, -.63), (-1.34, -.50), (-1.30, .0)]))
    for s in (-1, 1):
        tubo([(s * 1.12, .50, .022), (s * 1.30, .58, .034), (s * 1.44, .40, .026), (s * 1.36, .22, .030), (s * 1.46, .04, .022)], .018, stoffa("blu", .2))
    z = pannello(a, stoffa("blu", .35, .1), .016, .010, smusso=.005)
    for x in (k * .190 - 1.33 for k in range(15)):
        for j in range(7):
            p = (x + (.095 if j % 2 else 0), -.56 + .17 * j)
            ritaglia([spostata(cerchio(.020, 10), *p)], a, stoffa("crema", .2, .05), z, bordo=-.020)
    filetto(a, .030, .016, stoffa("rosso", .2, .05), z + .001)
    zt = pannello(raccorda([(0, .26), (-.98, .26), (-.90, -.36), (0, -.42), (.90, -.36), (.98, .26), (0, .26)], .08)[:-1], stoffa("crema", .35, .1), .012, z + .001, y=-.010, smusso=.004)
    cuciti(largo_(verso_su(raccorda([(0, .25), (-.98, .25), (-.90, -.37), (0, -.43), (.90, -.37), (.98, .25), (0, .25)], .08)[:-1]), -.030), pittura("rosso", .03), zt, .045, .0032)
    piatta("Nonna Mia", PACIFICO, 0, .040, zt, 1.50, .360, pittura("rosso", .04))
    piatta("ciceri e tria · orecchiette", PACIFICO, 0, -.250, zt, 1.36, .120, pittura("blu", .04))


@insegna("casarano_mxxds_cafe")
def f():
    """Bar: la scritta disturbata come un vecchio televisore, tagliata a fette che scappano di lato."""
    strada((3.2, 1.35))
    a = rett(2.90, 1.14, .03)
    z = pannello(a, liscio((.022, .016, .040), .2, .8, .05), .030, .010)
    b = [spostata(q, 0, .110) for q in lettere(testo="MXXDS", font=ARCHIVO, larg=2.16, alt=.500, tondo=.001)]
    tagli = [(-.16, -.02, .0), (-.02, .05, .085), (.05, .15, -.060), (.15, .20, .120), (.20, .28, -.02), (.28, .40, .045)]
    for c, d, k in (("menta", -.022, 0), ("fucsia", .022, 1), ("bianco", 0, 2)):
        for y0, y1, dx in tagli:
            p = margine(b, 0, .0004, dentro=[(-2, y0), (2, y0), (2, y1 - .004), (-2, y1 - .004)])
            if p:
                sagomato(p, .0006, liscio(col(c), .4, .3, 0), z + .0009 * k, .0001, dx * .42 + d, 0)
    piatta("CAFÈ", PIXEL, -.900, -.345, z, .74, .190, pittura("menta", .02))
    piatta("caffè · cornetti · pasticciotti", MONT, .420, -.355, z, 1.62, .100, pittura("bianco", .02), peso=700)


@insegna("casarano_la_conchiglia")
def f():
    """Gioielleria: un ventaglio di madreperla a coste, con una perla sola in fondo."""
    strada((3.2, 1.6))
    y0 = -.560
    toni = [liscio(c, .14, .9, .02) for c in ((.86, .66, .60), (.90, .76, .69), (.84, .60, .56))]
    for k in range(13):
        a0, a1 = math.pi * (.03 + .94 * k / 13), math.pi * (.03 + .94 * (k + 1) / 13)
        am = (a0 + a1) / 2
        R = lambda a, q=0: ((1.44 + q) * math.cos(a), y0 + (1.18 + q) * math.sin(a))
        sagomato([verso_su(curva([(.34 * math.cos(a0), y0 + .26 * math.sin(a0)), R(a0), R(am, .035), R(a1), (.34 * math.cos(a1), y0 + .26 * math.sin(a1))], True, 6))], .060, toni[k % 3], .010 + .004 * (k % 2), .010)
    z = pannello(ovale(1.02, .300, 90, .85), liscio((.93, .88, .82), .12, 1., .02), .026, .060, y=-.060, smusso=.012, filo=pittura("oro", .03), dentro=.030, spesso=.010)
    piatta("La Conchiglia", ITALIANA, 0, .040, z, 1.66, .230, pittura("petrolio", .03), grasso=.006)
    piatta("oro · argento", ITALIANA, 0, -.190, z, .90, .110, pittura("petrolio", .03), grasso=.004)
    tornito([(.150, 0), (.148, .03), (.120, .09), (.060, .135), (0, .148)], liscio((.90, .88, .84), .06, 1., 0), 0, -.560, .050, "Z", 40)


@insegna("casarano_fri_saund")
def f():
    """Strumenti: il manico di una chitarra steso per largo, coi tasti, le sei corde e i pallini di madreperla."""
    strada((3.2, 1.25))
    z = pannello([(-1.46, -.42), (1.46, -.50), (1.46, .50), (-1.46, .42)], vero("dark_wood", 1.0, tinge=(.17, .085, .050), forza=.5, luce=1.), .050, .010, smusso=.008)
    alu = metallo("alluminio", .2, .1, .2)
    for x in (-1.40, -1.02, -.62, -.20, .24, .70, 1.18):
        scatola(.022, .86 + .05 * (x / 1.46), .010, alu, x, 0, z, .003)
    for x in (-.82, .02, .94):
        for s in (-1, 1):
            sagomato([cerchio(.032, 20)], .0006, liscio(col("panna"), .1, .9, 0), z, .0001, x, s * .350)
    piatta("Fri Saund", OLEO, 0, .060, z + .0115, 2.10, .370, pittura("crema", .03))
    piatta("strumenti · corde", OLEO, 0, -.222, z + .0115, 1.24, .130, pittura("crema", .03))
    for k, y in enumerate((-.400, -.300, -.1400, .290, .345, .405)):
        tubo([(-1.46, y * .93, z + .016), (1.46, y * 1.06, z + .016)], .0042 - .0004 * k, metallo("ottone" if k < 3 else "alluminio", .2, .1, .1), morbido=False)


@insegna("casarano_san_paoro")
def f():
    """Bar: il tamburello della pizzica, pelle chiara, sonagli d'ottone e i nastri colorati."""
    strada((3.2, 1.6))
    for k, c in enumerate(("rosso", "giallo", "blu", "verde")):
        for s in (-1, 1):
            x0 = s * (.96 + .05 * k)
            sagomato([striscia(curva([(x0, -.28 + .05 * k), (x0 + s * .12, -.44), (x0 + s * .06, -.60), (x0 + s * .20, -.74)], False, 8), .050)[0]], .004, stoffa(c, .2, .05), .012 + .005 * k, .001)
    sagomato([ovale(1.28, .680, 120), ovale(1.16, .565, 120)[::-1]], .110, vero("lacquered_cherry_wood", .8, tinge=(.50, .13, .07), forza=.5), .010, .012)
    z = pannello(ovale(1.18, .585, 120), granuloso((.84, .74, .56), (.78, .67, .48), 6, .002), .060, .010)
    ott = metallo("ottone", .2, .15, .25)
    for k in range(12):
        t = 2 * math.pi * (k + .5) / 12
        for d in (.0, .018):
            sagomato([cerchio(.055, 24)], .006, ott, .122 + d, .002, 1.220 * math.cos(t) + d, .622 * math.sin(t))
    piatta("San Paolo", BERK, 0, .080, z, 1.72, .360, pittura("carminio", .06))
    piatta("caffè · aperitivi", BERK, 0, -.245, z, 1.12, .150, pittura("cacao", .05))


@insegna("casarano_l_artigiana_dei_vapori")
def f():
    """Trattoria: la targa della caldaia, rame e ottone bullonati, con due manometri che segnano al dente."""
    strada((3.2, 1.45))
    z = pannello(rett(2.90, 1.22, .10), metallo("rame", .32, .3, .5), .040, .010, smusso=.012)
    ott, ner = metallo("ottone", .2, .15, .25), pittura("nero", .05)
    for x, y, _ in perle([rett(2.78, 1.10, .06) + [rett(2.78, 1.10, .06)[0]]], .155):
        borchia(x, y, z, .018, ott)
    for s, g in ((-1, 40), (1, -60)):
        x = s * 1.090
        sagomato(anello(.225, .225, .034, 50), .034, ott, z, .010, x, .200)
        sagomato([cerchio(.200, 50)], .004, liscio(col("panna"), .2, .7, .05), z, .001, x, .200)
        for k in range(9):
            t = math.radians(-120 + 30 * k)
            scatola(.010, .034, .0006, ner, x + .165 * math.sin(t), .200 + .165 * math.cos(t), z + .0045, 0, 120 - 30 * k)
        t = math.radians(-g)
        scatola(.014, .150, .004, pittura("rosso", .03), x + .06 * math.sin(t), .200 + .06 * math.cos(t), z + .006, .001, g)
    zt = pannello(rett(1.64, .620, .03), ott, .012, z, y=.160, smusso=.003)
    piatta("L'ARTIGIANA", ALFA, 0, .280, zt, 1.46, .200, ner)
    piatta("DEI VAPORI", ALFA, 0, .030, zt, 1.36, .190, ner)
    zb = pannello(rett(2.20, .210, .02), pittura("bosco", .15, lucido=.5), .012, z, y=-.345)
    piatta("ciceri e tria · orecchiette", OSWALD, 0, -.345, zb, 1.86, .135, pittura("crema", .03), spazio=.03)


@insegna("casarano_nuovo_ranch")
def f():
    """Abbigliamento: la pelle di vacca distesa sul muro, a chiazze, col nome marchiato in mezzo."""
    strada((3.2, 1.6))
    m = [(0, .52), (.40, .50), (.84, .70), (1.02, .48), (1.00, .22), (1.30, .30), (1.46, .10), (1.38, -.16), (1.06, -.14), (1.06, -.36), (1.24, -.58), (.98, -.70), (.64, -.50), (.22, -.52), (0, -.66)]
    a = verso_su(curva(m + [(-x, y) for x, y in m[-2:0:-1]]))
    z = pannello(a, granuloso((.80, .72, .60), (.72, .63, .50), 50, .003), .016, .010, smusso=.005)
    mar = granuloso((.20, .095, .045), (.13, .06, .03), 50, .003)
    for x, y, q, e in ((-1.10, .32, .25, 1), (1.14, -.50, .22, 2), (1.10, .24, .17, 3), (-1.16, -.42, .19, 4), (-.66, .55, .13, 5), (.52, -.55, .17, 6), (.62, .55, .13, 7)):
        ritaglia([spostata(curva([(q * (1.1 + .25 * math.sin(3 * t + e)) * math.cos(t), q * (.9 + .2 * math.sin(2 * t + e)) * math.sin(t)) for t in (2 * math.pi * k / 14 for k in range(14))]), x, y)], a, mar, z, bordo=-.006)
    br = pittura((.055, .022, .012), .1)
    piatta("NUOVO", SANCREEK, 0, .250, z + .001, 1.00, .210, br)
    piatta("RANCH", SANCREEK, 0, -.030, z + .001, 1.74, .340, br)
    piatta("moda donna · uomo", RYE, 0, -.325, z + .001, 1.40, .120, pittura("mattone", .05))


@insegna("casarano_labrador")
def f():
    """Abbigliamento: il golf a rombi scozzesi, con le righe tratteggiate che si incrociano."""
    strada((3.2, 1.3))
    a = rett(2.88, 1.08, .05)
    z = pannello(a, stoffa("viola", .14, .1), .024, .010, smusso=.010)
    for k in range(9):
        for s in (-1, 1):
            x, y = -1.44 + .36 * k, (.27 if (k + (s > 0)) % 2 else -.27)
            ritaglia([spostata([(-.18, 0), (0, -.27), (.18, 0), (0, .27)], x, y)], a, stoffa("lilla" if s > 0 else "ocra", .14, .1), z + .0002 * (s > 0), bordo=-.006)
    fil = pittura("crema", .03)
    for k in range(-2, 11):
        for s in (-1, 1):
            p = [(-1.44 + .36 * k + .09, -.54), (-1.44 + .36 * k + .09 + .72, .54)]
            p = [(x, s * y) for x, y in p]
            n = 22
            for j in range(0, n, 2):
                u = [(p[0][0] + (p[1][0] - p[0][0]) * t / n, p[0][1] + (p[1][1] - p[0][1]) * t / n) for t in (j, j + 1)]
                if all(abs(x) < 1.41 for x, _ in u):
                    sagomato([riga(u, .008)], .0006, fil, z + .0012 + .0002 * (s > 0), .0001)
    zt = pannello(rett(2.10, .560, .02), stoffa("notte", .14, .1), .010, z + .001, smusso=.003)
    cuciti(rett(2.04, .500, .015), fil, zt, .045, .003)
    piatta("Labrador", SHRIK, 0, .070, zt, 1.70, .290, pittura("crema", .03))
    piatta("abiti · maglie · jeans", SHRIK, 0, -.170, zt, 1.24, .105, pittura("ocra", .03))


@insegna("casarano_geix")
def f():
    """Articoli sportivi: la pista d'atletica, sei corsie rosse che curvano, e il nome sulla linea di partenza."""
    strada((3.2, .95))
    a = rett(2.92, .800, .03)
    z = pannello(a, granuloso((.52, .13, .060), (.42, .095, .045), 60, .003), .026, .010)
    bia = pittura("bianco", .1)
    for k in range(6):
        y = -.34 + .136 * k
        ritaglia([riga(curva([(-1.6, y), (.55, y), (1.05, y + .06 + .01 * k), (1.60, y + .34 + .02 * k)], False, 10), .014)], a, bia, z + .0002 * k)
    for k in range(4):
        sagomato([rett(.036, .080, .001)], .0006, bia, z + .002, .0001, -1.36, -.27 + .18 * k)
    piatta("GEIX", RACING, -.300, .070, z + .003, 1.60, .440, pittura("nero", .03), grasso=.030)
    piatta("GEIX", RACING, -.300, .070, z + .0042, 1.60, .440, pittura("giallo", .03))
    zb = pannello(rett(1.40, .150, .01), pittura("nero", .05), .004, z + .003, x=-.300, y=-.275)
    piatta("articoli sportivi", RACING, -.300, -.275, zb, 1.16, .105, pittura("bianco", .03))


@insegna("casarano_da_tonnino")
def f():
    """Pesce: un tonno intero, blu sopra e argento sotto, col nome scritto sul fianco."""
    strada((3.2, 1.3))
    m = [(-1.46, .0), (-1.20, .20), (-.70, .36), (-.10, .40), (.50, .28), (.96, .10), (1.10, .07), (1.34, .44), (1.42, .46), (1.28, .04), (1.42, -.42), (1.34, -.42), (1.10, -.05), (.96, -.08), (.50, -.26), (-.10, -.40), (-.70, -.36), (-1.20, -.20)]
    a = verso_su(curva(m, True, 6))
    for p in ([(.05, .36), (.38, .58), (.34, .28)], [(.10, -.36), (.44, -.56), (.38, -.26)]):
        sagomato([verso_su(p)], .020, pittura("giallo", .1, lucido=.5), .012, .005)
    z = pannello(a, liscio(tinta("#aebcc4"), .18, .8, .05), .050, .010, smusso=.022)
    ritaglia([[(-1.6, .10), (-1.0, -.04), (0, -.08), (1.0, -.05), (1.6, -.04), (1.6, .8), (-1.6, .8)]], a, liscio(tinta("#1d3f6e"), .18, .8, .05), z + .0004, bordo=-.022)
    for k in range(6):
        for s in (-1, 1):
            sagomato([verso_su([(.52 + .085 * k, s * (.235 - .030 * k)), (.58 + .085 * k, s * (.235 - .030 * k)), (.60 + .085 * k, s * (.300 - .032 * k))])], .006, pittura("giallo", .05), .046, .001)
    sagomato([cerchio(.052, 30)], .006, liscio(col("bianco"), .1, .9, 0), z, .002, -1.160, .070)
    sagomato([cerchio(.028, 24)], .004, liscio(col("nero"), .1, .9, 0), z + .006, .001, -1.165, .070)
    sagomato([riga(curva([(-.93, .24), (-.87, .0), (-.95, -.24)], False, 8), .012)], .0006, pittura("notte", .05), z + .001, .0001)
    piatta("Da Tonnino", LOBSTER, -.160, .110, z + .0012, 1.34, .250, pittura("crema", .03))
    piatta("crudi · fritture di mare", LOBSTER, -.160, -.185, z + .0012, 1.14, .125, pittura("notte", .03))


@insegna("casarano_vanita_feriale")
def f():
    """Borse: la cerniera mezza aperta che attraversa il cuoio rosa; sopra Vanità, sotto Feriale."""
    strada((3.2, 1.45))
    a = rett(2.88, 1.22, .06)
    z = pannello(a, vero("brown_leather", .7, tinge=(.66, .25, .28), lucido=.4, luce=1.15), .030, .010, smusso=.010)
    bo = verso_su(curva([(-1.50, .028), (-.2, .030), (.6, .050), (1.50, .135), (1.50, -.135), (.6, -.050), (-.2, -.030), (-1.50, -.028)]))
    ritaglia([bo], a, liscio((.05, .012, .018), .8, 0, 0), z + .0004, bordo=0)
    ott = metallo("ottone", .2, .1, .2)
    for k in range(58):
        x = -1.41 + .0495 * k
        ap = .012 + (0 if x < 0 else .085 * (x / 1.45) ** 1.5)
        for s in (-1, 1):
            if x < .0 and s < 0:
                continue
            scatola(.026, .050, .012, ott, x, s * ap if x >= 0 else 0, z + .001, .003)
    sagomato([[(-.06, -.055), (.10, -.085), (.10, .085), (-.06, .055)]], .026, ott, z + .010, .006, .020, 0)
    sagomato([ovale(.060, .034, 24)], .012, ott, z + .018, .004, -.100, -.020, 12)
    cuciti(rett(2.78, 1.12, .05), pittura("crema", .03), z, .050, .0036)
    piatta("Vanità", PLAYFAIR, -.10, .310, z, 1.66, .330, pittura("crema", .03))
    piatta("Feriale", PLAYFAIR, .10, -.240, z, 1.50, .290, pittura("crema", .03))
    piatta("borse · accessori", JOSEFINO, .05, -.475, z, 1.20, .110, pittura("crema", .03))


@insegna("casarano_origliani")
def f():
    """Trattoria: la mascherina d'ottone della serratura, e dal buco qualcuno sta ascoltando."""
    strada((3.2, 1.3))
    z = pannello(cartiglio(2.90, 1.10), metallo("ottone", .28, .25, .4), .030, .010, smusso=.010)
    ner = liscio((.02, .014, .012), .7, .1, 0)
    bu = fusa(spostata(cerchio(.130), -.960, .110), [(-1.030, -.330), (-.890, -.330), (-.925, .060), (-.995, .060)], tondo=.008)
    sagomato([largo_(bu, .030), bu[::-1]], .014, metallo("ottone", .18, .1, .2), z, .005)
    sagomato([bu], .0008, ner, z, .0001)
    figura_("owl", -.960, .100, z + .001, .130, pittura("ocra", .02))
    for s in (-1, 1):
        bullone(s * 1.300, 0, z, .030, metallo("ferro", .4))
    piatta("Origliani", ABRIL, .250, .090, z, 1.60, .330, ner)
    piatta("cucina salentina", ABRIL, .250, -.215, z, 1.20, .130, ner)


@insegna("casarano_mica_male")
def f():
    """Abbigliamento: il foglio a righe del compito in classe, col nome in bella grafia e il voto in rosso."""
    strada((3.2, 1.45))
    a = spostata(rett(2.80, 1.18, .01), 0, 0, -1.5)
    z = pannello(a, liscio(col("bianco"), .7, .05, .15), .010, .012, smusso=.001)
    az, ros = pittura((.42, .58, .80), .05), pittura("rosso", .04)
    q = lambda x, y: spostata([(x, y)], 0, 0, -1.5)[0]
    for k in range(9):
        sagomato([rett(2.78, .006, .001)], .0005, az, z, .0001, *q(0, .440 - .115 * k), -1.5)
    sagomato([rett(.008, 1.16, .001)], .0005, ros, z + .0006, .0001, *q(-1.120, 0), -1.5)
    for k in range(3):
        sagomato([cerchio(.040, 20)], .0008, liscio((.10, .08, .06), .9, 0, 0), z + .0004, .0001, *q(-1.290, .38 - .38 * k))
    piatta("Mica male", PLAYBALL, *q(-.160, .080), z + .0012, 1.72, .420, pittura("blu", .04), gradi=-1.5)
    piatta("moda donna", PLAYBALL, *q(-.200, -.335), z + .0012, .96, .160, pittura("blu", .04), gradi=-1.5)
    piatta("7+", CAVEAT, *q(1.060, .230), z + .0014, None, .360, ros, gradi=8)
    sagomato([striscia(curva([(.86, -.02), (1.06, .01), (1.27, .00)], False, 8), .018)[0], striscia(curva([(.90, -.06), (1.10, -.03), (1.25, -.04)], False, 8), .014)[0]], .0006, ros, z + .0014, .0001)


@insegna("casarano_dulcinea")
def f():
    """Pasticceria: il centrino di carta sotto la torta, ovale e tutto bucherellato, col nome in cioccolato."""
    strada((3.2, 1.5))
    n = 44
    bo = [((1.38 + .050 * abs(math.cos(n * t / 2)) ** .6) * math.cos(t), (.600 + .050 * abs(math.cos(n * t / 2)) ** .6) * math.sin(t)) for t in (2 * math.pi * k / 440 for k in range(440))]
    buchi = []
    for k in range(n):
        t = 2 * math.pi * k / n
        buchi.append(spostata(cerchio(.026, 10), 1.345 * math.cos(t), .568 * math.sin(t)))
        if k % 2 == 0:
            g = math.degrees(math.atan2(.50 * math.sin(t), 1.24 * math.cos(t)))
            buchi.append(goccia(1.165 * math.cos(t), .450 * math.sin(t), .115, .050, g))
    sagomato(margine([bo], 0, .001, meno=buchi), .008, liscio(col("bianco"), .8, .05, .05), .016, .001)
    z = pannello(ovale(1.10, .415, 110, .95), liscio(col("bianco"), .8, .05, .05), .006, .020, smusso=.002)
    scritta("Dulcinea", GREAT, 0, .065, z, 1.66, .440, pittura((.075, .028, .014), .03, lucido=.6), d=.014, grasso=.011, smusso=.005)
    piatta("pasticciotti · dolci salentini", PLAYBALL, 0, -.265, z, 1.34, .120, pittura("carminio", .03))


@insegna("casarano_seconda_pagina")
def f():
    """Edicola: l'angolo della prima pagina già girato, e sotto si vede la seconda, rossa."""
    strada((3.2, 1.3))
    a = rett(2.88, 1.08, .008)
    sagomato([a], .010, liscio(col("carminio"), .6, .2, .1), .010, .001)
    b = [(-1.44, -.54), (.62, -.54), (1.44, .22), (1.44, .54), (-1.44, .54)]
    z = pannello(b, liscio(col("panna"), .75, .05, .2), .006, .022, smusso=.001)
    sagomato([verso_su(curva([(.62, -.54), (.70, -.18), (.84, .05), (1.44, .22)], False, 8))], .020, liscio((.72, .69, .60), .7, .1, .1), .027, .008)
    ner = pittura("nero", .05)
    for y in (.480, .330):
        scatola(2.74, .010, .0005, ner, 0, y, z, 0)
    piatta("giornali · riviste", OSWALD, 0, .405, z, 1.30, .095, ner, spazio=.04)
    piatta("SECONDA", ABRIL, -.340, .145, z, 1.96, .270, ner)
    piatta("PAGINA", ABRIL, -.440, -.195, z, 1.70, .270, pittura("carminio", .04))
    for c in range(2):
        for k in range(3):
            scatola(.84, .012, .0005, sbiadito((.05, .05, .05), (.7, .66, .56), .25), -.96 + .92 * c, -.400 - .040 * k, z, 0)
    piatta("2", ABRIL, 1.270, -.380, .0205, None, .230, pittura("crema", .03))


@insegna("casarano_scampoli")
def f():
    """Stoffe: pezze tutte diverse cucite insieme, a righe, a quadri e a pois."""
    strada((3.2, 1.45))
    r = random.Random(12)
    filo = pittura("crema", .03)
    x = -1.44
    for k, (w, c, c2, t) in enumerate(((.46, "petrolio", "crema", "righe"), (.38, "ocra", "mattone", "pois"), (.48, "carminio", "rosa", "quadri"), (.42, "bosco", "giallo", "pois"), (.36, "viola", "lilla", "righe"), (.42, "arancio", "crema", "quadri"), (.36, "blu", "celeste", "pois"))):
        for s in (-1, 1):
            cc, d2, tt = (c, c2, t) if s > 0 else (("blu", "crema", "quadri"), ("salmone", "carminio", "righe"), ("acqua", "blu", "pois"), ("lilla", "viola", "quadri"), ("giallo", "arancio", "pois"), ("petrolio", "menta", "righe"), ("rosso", "crema", "quadri"))[k]
            h = .58
            a = rett(w - .004, h - .004, .010)
            z = pannello(a, stoffa(cc, .2, .05), .014, .010 + .001 * ((k + (s > 0)) % 2), x=x + w / 2, y=s * .29, smusso=.004)
            pez = []
            if tt == "righe":
                pez = [spostata(rett(.018, h, .001), -w / 2 + .05 * (j + .5), 0) for j in range(int(w / .05))]
            elif tt == "quadri":
                pez = [spostata(rett(.030, h, .001), -w / 2 + .09 * (j + .5), 0) for j in range(int(w / .09) + 1)]
                for j in range(6):
                    ritaglia([spostata(rett(w, .030, .001), x + w / 2, s * .29 - .25 + .1 * j)], spostata(a, x + w / 2, s * .29), stoffa(d2, .2, .05), z + .0008)
            else:
                pez = [spostata(cerchio(.018, 10), -w / 2 + .05 + .075 * i, -.25 + .075 * j + (.0375 if i % 2 else 0)) for i in range(int(w / .075)) for j in range(7)]
            for p in pez:
                ritaglia([spostata(p, x + w / 2, s * .29)], spostata(a, x + w / 2, s * .29), stoffa(d2, .2, .05), z)
        x += w
    zt = pannello(rett(2.30, .620, .02), stoffa("crema", .3, .1), .010, .027, smusso=.003)
    cuciti(rett(2.24, .560, .015), pittura("carminio", .03), zt, .060, .0042)
    piatta("Scampoli", LILITA, 0, .080, zt, 1.80, .310, pittura("carminio", .03))
    piatta("stoffe · tende · corredi", LILITA, 0, -.180, zt, 1.50, .125, pittura("petrolio", .03))


@insegna("casarano_korea")
def f():
    """Caffè in ghiaccio: cinque cubetti di ghiaccio appena tolti dal freezer, con una lettera gelata in ognuno."""
    strada((3.2, 1.35))
    r = random.Random(9)
    for k, l in enumerate("KOREA"):
        x, g, y = -1.170 + .585 * k, r.uniform(-7, 7), .120 + r.uniform(-.02, .02)
        gh = liscio(((.62, .80, .88), (.70, .86, .92), (.58, .76, .86))[k % 3], .06, 1., 0)
        sagomato([rett(.540, .560, .07)], .140, gh, .010, .045, x, y, g)
        sagomato([rett(.420, .440, .05)], .006, liscio((.80, .92, .96), .10, 1., 0), .148, .003, x, y, g)
        piatta(l, RIGHTEOUS, x, y, .1545, None, .310, pittura("carminio" if k % 2 == 0 else "blu", .02), gradi=g)
    z = pannello(rett(2.30, .220, .11), pittura("cacao", .1, lucido=.6), .024, .030, y=-.420)
    piatta("caffè in ghiaccio · panini", RIGHTEOUS, 0, -.420, z, 1.96, .125, pittura("crema", .03))


@insegna("casarano_acher")
def f():
    """Elettronica: la scheda verde del computer, le piste di rame che portano tutte al chip col nome."""
    strada((3.2, 1.35))
    a = rett(2.88, 1.12, .02)
    z = pannello(a, liscio((.012, .115, .060), .25, .6, .1), .020, .010)
    oro, sta = metallo("oro", .25, .1, .1), liscio((.055, .25, .13), .25, .6, 0)
    for s in (-1, 1):
        for k in range(8):
            y = -.235 + .067 * k
            e = -.47 + .134 * k
            p = [(s * .98, y), (s * (1.06 + .018 * abs(k - 3.5)), y), (s * (1.15 + .018 * abs(k - 3.5)), e * .9), (s * 1.34, e * .9)]
            sagomato([riga(p, .016)], .0006, sta, z, .0001)
            sagomato(anello(.028, .028, .012, 20), .001, oro, z, .0002, s * 1.36, e * .9)
            scatola(.060, .034, .012, metallo("alluminio", .2, .1, .1), s * .985, y, z, .003)
    for k in range(12):
        x = -.88 + .16 * k
        for s in (-1, 1):
            sagomato([riga([(x, s * .320), (x, s * (.400 + .03 * (k % 3))), (x + .06, s * .520)], .014)], .0006, sta, z, .0001)
            sagomato(anello(.022, .022, .010, 16), .001, oro, z, .0002, x + .06, s * .515)
    zc = pannello(rett(1.90, .640, .015), liscio((.022, .022, .026), .45, .3, .05), .040, z, smusso=.008)
    sagomato([cerchio(.030, 20)], .0006, liscio((.07, .07, .08), .4, .3, 0), zc, .0001, -.870, -.240)
    piatta("ACHER", PIXEL, 0, .085, zc, 1.50, .260, pittura("menta", .02))
    piatta("elettronica · casa", OVERPASS, 0, -.190, zc, 1.16, .120, pittura("bianco", .03), peso=700)


@insegna("casarano_gran_convalescenza")
def f():
    """Bar: un cerotto lungo tre metri, coi forellini, attaccato al muro un po' storto."""
    strada((3.2, 1.35))
    a = spostata(rett(2.88, .940, .40), 0, 0, 2)
    z = pannello(a, liscio(tinta("#d9a273"), .55, .3, .12), .018, .008, smusso=.008)
    buc = liscio(tinta("#a87448"), .8, 0, 0)
    for s in (-1, 1):
        for i in range(5):
            for j in range(6):
                sagomato([cerchio(.014, 10)], .0005, buc, z, .0001, *spostata([(s * (1.00 + .075 * i), -.19 + .076 * j)], 0, 0, 2)[0])
    zg = pannello(spostata(rett(1.74, .800, .05), 0, 0, 2), granuloso((.84, .80, .72), (.76, .71, .62), 24, .004), .012, z - .002, smusso=.005)
    q = lambda y: spostata([(0, y)], 0, 0, 2)[0]
    piatta("Gran", OLEO, *q(.240), zg, .62, .190, pittura("rosso", .03), gradi=2)
    piatta("Convalescenza", OLEO, *q(.000), zg, 1.60, .240, pittura("rosso", .03), gradi=2)
    piatta("caffè leccese · rustici", OLEO, *q(-.255), zg, 1.34, .130, pittura("blu", .03), gradi=2)


@insegna("casarano_civico_sedici_bis")
def f():
    """Abbigliamento: la camicia piegata da vetrina, col colletto, i bottoni e il taschino numero 16 bis."""
    strada((3.2, 1.6))
    st = stoffa("celeste", .3, .1)
    z = pannello(rett(2.80, 1.20, .07), st, .040, .010, y=-.120, smusso=.016)
    a = rett(2.80, 1.20, .07)
    for k in range(36):
        ritaglia([spostata(rett(.016, 1.3, .001), -1.36 + .078 * k, -.120)], spostata(a, 0, -.120), stoffa("azzurro", .3, .1), z, bordo=-.016)
    for s in (-1, 1):
        sagomato([verso_su([(s * .02, .470), (s * .30, .660), (s * .62, .560), (s * .42, .230)])], .030, stoffa("bianco", .3, .1), z + .006, .008)
    scatola(.150, 1.02, .008, stoffa("bianco", .3, .1), 0, -.205, z + .001, .003)
    zt = pannello(rett(2.36, .560, .02), stoffa("bianco", .3, .1), .012, z + .010, y=-.170, smusso=.004)
    cuciti(spostata(rett(2.30, .500, .015), 0, -.170), pittura("blu", .03), zt, .050, .0032)
    piatta("Civico Sedici Bis", SANSITA, 0, -.095, zt, 2.00, .250, pittura("notte", .03))
    piatta("abiti · maglie · jeans", SANSITA, 0, -.325, zt, 1.34, .120, pittura("carminio", .03))
    for y in (.260, -.560):
        sagomato([cerchio(.042, 24)], .010, liscio(col("bianco"), .1, .9, 0), z + .009, .003, 0, y)
        for dx, dy in ((-.012, -.012), (.012, .012), (-.012, .012), (.012, -.012)):
            sagomato([cerchio(.006, 8)], .0005, liscio((.1, .1, .12), .6, 0, 0), z + .0195, .0001, dx, y + dy)


@insegna("casarano_susciamaki")
def f():
    """Sushi: un maki intero ancora da tagliare, l'alga nera fuori e il riso che si vede ai due capi."""
    strada((3.2, 1.3))
    riso = granuloso((.84, .82, .76), (.74, .71, .64), 34, .012)
    for s in (-1, 1):
        r = random.Random(3 + s)
        for k in range(90):
            t = r.uniform(0, 6.283)
            q = r.uniform(.2, 1) ** .5
            sagomato([ovale(.034, .016, 12)], .020, liscio((.86, .84, .78), .3, .5, 0), .040 + .05 * (1 - q) + .001 * (k % 9), .007, s * 1.24 + .17 * q * math.cos(t), .430 * q * math.sin(t), r.uniform(0, 180))
        sagomato([ovale(.16, .41, 40)], .040, riso, .010, .018, s * 1.24, 0)
        for dy, c in ((.11, "arancio"), (-.09, "verde")):
            sagomato([rett(.110, .150, .03)], .030, liscio(col(c), .3, .6, 0), .095, .010, s * 1.27, dy)
    a = verso_su(curva([(-1.18, -.50), (0, -.505), (1.18, -.50), (1.12, 0), (1.18, .50), (0, .505), (-1.18, .50), (-1.12, 0)], True, 6))
    z = pannello(a, granuloso((.016, .030, .020), (.030, .050, .034), 12, .004, .3), .130, .010, smusso=.060)
    piatta("Susciamaki", KNEWAVE, 0, .080, z + .001, 1.96, .380, pittura("bianco", .03))
    piatta("sushi · cucina giapponese", OSWALD, 0, -.230, z + .001, 1.60, .135, pittura("arancio", .03), spazio=.03)


@insegna("casarano_donna_co_gnata")
def f():
    """Abbigliamento: due metà a pois, una il contrario dell'altra, che non si parlano; in mezzo la & fa da paciere."""
    strada((3.2, 1.4))
    a = rett(2.90, 1.16, .02)
    z = pannello(a, stoffa("rosso", .3, .1), .026, .010)
    meta = [(.16, -.7), (1.6, -.7), (1.6, .7), (-.16, .7)]
    ritaglia([meta], a, stoffa("crema", .3, .1), z)
    for i in range(20):
        for j in range(8):
            x, y = -1.40 + .148 * i, -.52 + .148 * j + (.074 if i % 2 else 0)
            lim = -.16 * y / .7
            if abs(x - lim) > .05 and abs(y) < .55:
                ritaglia([spostata(cerchio(.028, 14), x, y)], a, stoffa("crema" if x < lim else "rosso", .3, .1), z + .0009, bordo=-.004)
    z += .0016
    for s, t, c, f_ in ((-1, "DONNA", "crema", "rosso"), (1, "CO.GNATA", "rosso", "crema")):
        zz = pannello(rett(1.10, .360, .01), stoffa(f_, .3, .1), .004, z, x=s * .850, y=.120, smusso=.001)
        piatta(t, BOWLBY, s * .850, .120, zz, .92, .240 if s < 0 else .200, pittura(c, .03))
    sagomato([cerchio(.300, 60)], .026, pittura("nero", .08, lucido=.5), z, .006, 0, .120)
    piatta("&", ABRIL, 0, .125, z + .0262, None, .400, pittura("crema", .03))
    zb = pannello(rett(1.90, .190, .01), pittura("nero", .08, lucido=.5), .010, z, y=-.390)
    piatta("moda donna · uomo", BOWLBY, 0, -.390, zb, 1.56, .110, pittura("crema", .03))


@insegna("casarano_sfizi_senza_vizi")
def f():
    """Cucina di casa: la tovaglietta a quadretti rossi, e la parola Vizi tirata via con un segno."""
    strada((3.2, 1.4))
    a = rett(2.88, 1.18, .01)
    z = pannello(a, stoffa("bianco", .3, .1), .012, .010, smusso=.002)
    qu = pittura((.80, .30, .28), .03)
    for k in range(18):
        ritaglia([spostata(rett(.080, 1.3, .001), -1.36 + .160 * k, 0)], a, qu, z, bordo=-.0005)
    for k in range(8):
        ritaglia([spostata(rett(3.0, .080, .001), 0, -.56 + .160 * k)], a, pittura((.70, .16, .15), .03), z + .0008, bordo=-.0005)
    zt = pannello(smussata(2.34, .880, .10), liscio(col("crema"), .7, .05, .15), .008, z + .0015, smusso=.002)
    piatta("SFIZI", ALFA, -.520, .190, zt, 1.10, .270, pittura("carminio", .03))
    piatta("senza", CAVEAT, .380, .200, zt, .52, .200, pittura("cacao", .03))
    piatta("VIZI", ALFA, -.120, -.095, zt, .90, .230, pittura("grigio", .03))
    sagomato([striscia(curva([(-.68, -.125), (-.2, -.075), (.44, -.095)], False, 8), .044)[0]], .0008, pittura("rosso", .03), zt + .0012, .0001)
    piatta("cucina di casa", CAVEAT, .0, -.330, zt, 1.10, .150, pittura("cacao", .03))
    figura_("chef-toque", .860, -.060, zt, .340, pittura("carminio", .03))


@insegna("casarano_corallina")
def f():
    """Borse: un ramo di corallo rosso cresciuto attorno al nome, su una lastra color acqua."""
    strada((3.2, 1.5))
    z = pannello(ovale(1.42, .600, 140, .8), liscio(col("petrolio"), .15, .8, .05), .030, .010, smusso=.012)
    cor = liscio((.62, .085, .050), .22, .8, .05)
    r = random.Random(15)
    def ramo(x, y, g, l, q, n):
        t = math.radians(g)
        m = (x + .5 * l * math.cos(t + .15), y + .5 * l * math.sin(t + .15))
        e = (x + l * math.cos(t), y + l * math.sin(t))
        tubo([(x, y, .062), (*m, .066), (*e, .062)], q, cor)
        borchia(*e, .058, q * 1.1, cor)
        if n:
            for d in (-34, 30):
                ramo(*e, g + d + r.uniform(-10, 10), l * .74, q * .76, n - 1)
    for s in (-1, 1):
        ramo(s * 1.15, -.46, 90 - s * 2, .28, .034, 3)
    piatta("Corallina", LECKERLI, 0, .060, z, 1.36, .330, pittura("crema", .03))
    piatta("borse · accessori", JOSEFINO, 0, -.270, z, 1.20, .135, pittura("crema", .03))


@insegna("casarano_preziosina")
def f():
    """Gioielleria: la collanina col nome, come quelle che si regalano alla comunione, però di tre metri."""
    strada((3.2, 1.45))
    z = pannello(ovale(1.44, .640, 140, .6), stoffa((.055, .018, .050), .2, .05), .040, .010, smusso=.024)
    oro = metallo("oro", .16, .05, .15)
    scritta("Preziosina", PARISIENNE, 0, -.060, z + .006, 1.96, .460, oro, d=.020, grasso=.012, smusso=.006)
    for s in (-1, 1):
        p = curva([(s * .785, -.020), (s * .96, .20), (s * .98, .40), (s * .80, .56)], False, 8)
        for a, b in zip(p[::4], p[4::4]):
            catena((*a, z + .010), (*b, z + .010), oro, .050, .0058)
    piatta("gioielli · orologi", CINZEL, 0, -.430, z, 1.24, .110, pittura("oro", .03), peso=800)


@insegna("casarano_dosetto")
def f():
    """Bar: il portafiltro della macchina del caffè, e il nome è sul manico."""
    strada((3.2, 1.3))
    cro = metallo("cromo", .2, .1, .2)
    sagomato([cerchio(.540, 80)], .090, cro, .010, .024, -.900, 0)
    sagomato([cerchio(.440, 80)], .008, granuloso((.085, .038, .018), (.040, .018, .009), 70, .010), .096, .002, -.900, 0)
    sagomato([verso_su([(-.44, -.13), (-.20, -.10), (-.20, .10), (-.44, .13)])], .070, cro, .020, .016)
    for s in (-1, 1):
        sagomato([rett(.16, .11, .02)], .040, cro, .020, .010, -.900, s * .570)
    a = verso_su(curva([(-.24, .15), (.20, .24), (.80, .26), (1.36, .24), (1.47, .0), (1.36, -.24), (.80, -.26), (.20, -.24), (-.24, -.15)]))
    z = pannello(a, liscio((.030, .024, .022), .25, .7, .05), .100, .010, smusso=.030)
    piatta("Dosetto", RIGHTEOUS, .640, .0, z, 1.30, .270, pittura("crema", .03))
    sul_muro("caffè · cornetti", FREDOKA, .640, -.380, 1.30, .125, pittura("cacao", .05))
    sul_muro("pasticciotti", FREDOKA, .640, -.545, .90, .125, pittura("cacao", .05))


@insegna("casarano_l_auretta")
def f():
    """Lavanderia: un lenzuolo solo, steso al filo e gonfio di vento, col nome blu."""
    strada((3.2, 1.3))
    tubo([(-1.48, .530, .040), (0, .495, .040), (1.48, .530, .040)], .008, corda_((.72, .70, .64)))
    bx = lambda u, v: -1.30 + 2.60 * u + .16 * (1 - v) ** 1.6
    by = lambda u, v: .480 - 1.00 * (1 - v) + .060 * math.sin(u * 9.5) * (1 - v) + .03 * (2 * u - 1) ** 2
    bor = [(bx(k / 40, 0), by(k / 40, 0)) for k in range(41)] + [(bx(1, j / 12), by(1, j / 12)) for j in range(1, 13)] + [(bx(1 - k / 40, 1), by(1 - k / 40, 1)) for k in range(1, 41)] + [(bx(0, 1 - j / 12), by(0, 1 - j / 12)) for j in range(1, 12)]
    z = pannello(bor, stoffa("bianco", .6, .1), .030, .012, smusso=.014)
    for u in (.10, .30, .52, .74, .92):
        q = verso_su([(bx(u - .006, .97), by(u, .97)), (bx(u + .006, .97), by(u, .97)), (bx(u + .050, 0), by(u + .03, 0) + .05), (bx(u + .022, 0), by(u, 0) + .05)])
        ritaglia([q], bor, stoffa((.70, .78, .86), .6, .05), z, bordo=-.014)
    for u in (.04, .35, .66, .96):
        scatola(.040, .130, .030, vero("coated_pine_02", .4, 90, luce=1.3), bx(u, 1), .500, .040, .004)
    pi = lambda x, y: (x, y + .050 * math.sin((x + 1.3) / 2.6 * 9.5))
    piatta("L'Auretta", PARISIENNE, .080, .070, z + .001, 1.90, .420, pittura("blu", .03), grasso=.010, piega=pi)
    piatta("lavaggio · stiro", JOSEFINO, .110, -.300, z + .001, 1.30, .140, pittura("azzurro", .03), piega=pi)


@insegna("casarano_soffitta_allagata")
def f():
    """Libri: le assi della soffitta con l'acqua già a metà delle lettere."""
    strada((3.2, 1.3))
    leg = vero("old_wooden_floor_02", 1.1, tinge=(.52, .37, .23), forza=.6, luce=1.2)
    for k in range(6):
        scatola(2.88, .176, .024, leg, 0, -.455 + .182 * k, .010 + .001 * (k % 2), .004)
    ct = pittura("crema", .05)
    piatta("SOFFITTA", STAAT, 0, .320, .0355, 1.90, .300, ct, spazio=.02)
    piatta("ALLAGATA", STAAT, 0, -.050, .0355, 2.10, .330, ct, spazio=.02)
    xs = [-1.44 + 2.88 * k / 70 for k in range(71)]
    w = lambda x: -.050 + .026 * math.sin(x * 8.5)
    sagomato([[(-1.44, -.545), (1.44, -.545)] + [(x, w(x)) for x in xs[::-1]]], .022, liscio((.10, .36, .56), .12, .9, .02), .038, .003)
    ac = liscio(tinta("#8cc8e2"), .2, .8, 0)
    al = [spostata(q, 0, -.050) for q in lettere(testo="ALLAGATA", font=STAAT, larg=2.10, alt=.330, tondo=.001)]
    sagomato(margine(al, 0, .0005, dentro=[(-1.44, -.5), (1.44, -.5)] + [(x, w(x) - .016) for x in xs[::-1]]), .0008, ac, .0601, .0001)
    sagomato([[(x, w(x) - .012) for x in xs] + [(x, w(x) + .012) for x in xs[::-1]]], .004, liscio((.80, .92, .96), .2, .8, 0), .060, .001)
    piatta("libri · eventi", STAAT, 0, -.370, .0605, 1.20, .150, pittura("bianco", .03), spazio=.03)
    sagomato([verso_su([(.98, .02), (1.28, .05), (1.24, -.06), (1.02, -.08)])], .010, liscio(col("giallo"), .6, .1, .05), .061, .002)
    sagomato([verso_su([(1.11, .03), (1.15, .03), (1.16, .20), (1.24, .04)])], .006, liscio(col("bianco"), .6, .1, .05), .060, .001)


costruisci_tutte()
