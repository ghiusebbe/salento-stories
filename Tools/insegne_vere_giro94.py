"""Le insegne di Nardò, nona parte (novantaquattresimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_di_giosue")
def f():
    """Frutta e verdura: la zucchina trombetta, coi pistoni. Giosuè la suona ogni mattina: le mura di Nardò stanno su, i clienti pure."""
    strada((3.2, 1.3))
    ve = [liscio(tinta(c), .30, .65, .04) for c in ("#5f8f3a", "#3f6d28")]
    a = curva([(-1.30, .00), (-.90, .05), (-.30, .14), (.50, .18), (.92, .24), (1.20, .42), (1.42, .56), (1.46, .10), (1.42, -.34), (1.20, -.22), (.92, -.10), (.50, -.17), (-.30, -.16), (-.90, -.11), (-1.30, -.08)], True, 8)
    a = [(x, y + .020) for x, y in verso_su(a)]
    z = pannello(a, ve[0], .130, .012, smusso=.055)
    for y0, y1 in ((.085, .40), (-.080, -.22)):
        tubo([(-1.10, y0 * .2 - .02, z - .030), (-.20, y0 * 1.2, z - .010), (.60, y0 * 1.6, z - .010), (1.10, (y0 + y1) / 2 * 1.2, z - .020)], .010, ve[1])
    sagomato([ovale(.060, .440, 50)], .150, liscio(tinta("#e8b73a"), .4, .5, .02), .014, .022, 1.420, .130)
    ot = metallo("ottone", .12)
    sagomato([rett(.110, .190, .03)], .100, ot, .014, .020, -1.360, -.020)
    for k in range(3):
        x = -.06 + .19 * k
        sagomato([rett(.070, .200, .012)], .070, ot, .040, .014, x, .290)
        sagomato([rett(.120, .050, .02)], .090, liscio(col("carminio"), .2, .8, .01), .036, .014, x, .410)
    tubo([(-.20, -.16, .050), (-.16, -.36, .050), (.10, -.42, .050), (.60, -.42, .050), (.76, -.34, .050), (.78, -.14, .050)], .030, ot)
    piatta("Di Giosuè", LOBSTER, .060, .030, z + .004, 1.34, .270, pittura("crema", .02))
    sul_muro("verdure di stagione", JOSEFINO, -.520, -.540, 1.56, .160, pittura("bordeaux", .05), peso=700)


@insegna("nardo_vizio_di_lusso")
def f():
    """Tabacchi: il bocchino lungo della diva, con le perle appese. La sigaretta dura due minuti, l'aria da contessa tutta la sera."""
    strada((3.2, 1.4))
    ne, oro = liscio((.05, .045, .055), .08, .95, .02), metallo("oro", .08)
    a = verso_su([(-1.44, .330), (-1.44, .390), (.60, .530), (.60, .190)])
    z = pannello(a, ne, .110, .030, smusso=.030)
    sagomato([rett(.130, .380, .02)], .140, oro, .024, .030, .610, .360)
    sagomato([rett(.560, .240, .02)], .110, liscio(col("bianco"), .8, .1, .02), .034, .040, .930, .360)
    sagomato([rett(.100, .244, .02)], .114, liscio(col("arancio"), .6, .3, .02), .032, .040, .730, .360)
    sagomato([rett(.090, .230, .03)], .100, granuloso((.30, .28, .27), (.16, .15, .15), 60, .010, .95), .036, .036, 1.240, .360)
    sagomato([rett(.030, .220, .01)], .110, acceso((1., .30, .05), 1.6), .036, .020, 1.205, .360)
    fu = liscio(tinta("#8b8580"), .9, .1, .02)
    tubo([(1.30, .42, .030), (1.38, .50, .030), (1.32, .57, .030), (1.42, .65, .030)], .018, fu)
    pe = liscio(tinta("#f6f0e4"), .06, .98, 0)
    for k in range(33):
        t = k / 32
        borchia(-1.20 + 1.62 * t, .30 + .10 * t - .36 * t * (1 - t), .070, .036, pe)
    scritta("Vizio di Lusso", LOBSTER, .0, -.110, .012, 2.50, .440, liscio(col("viola"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("tabacchi · giochi · ricariche", JOSEFINO, 0, -.530, 2.40, .180, pittura("bordeaux", .05), peso=700)


@insegna("nardo_l_angelicata")
def f():
    """Pasticceria: la nuvola di zucchero filato col suo stecco. È andata in Paradiso e, visto che lì non si vendeva niente, è tornata."""
    strada((3.2, 1.0))
    ro = [liscio(tinta(c), .9, .1, 0) for c in ("#f7c3d2", "#f4b3c6", "#fbd5df")]
    r = random.Random(12)
    for k in range(34):
        t = 2 * math.pi * k / 34
        x, y = -.240 + 1.06 * math.cos(t), .060 + .285 * math.sin(t)
        q = r.uniform(.105, .130)
        sagomato([cerchio(q, 36)], .090, ro[k % 3], .014 + .002 * (k % 4), .045, x, y)
    z = pannello(ovale(2.16, .620, 80), ro[0], .110, .020, x=-.240, y=.060, smusso=.060)
    tubo([(.84, .05, .060), (1.46, .02, .060)], .034, liscio(tinta("#f4ead2"), .7, .2, .02), morbido=False)
    piatta("L'Angelicata", LOBSTER, -.240, .070, z + .002, 1.66, .340, pittura("bordeaux", .02))
    sul_muro("pasticciotti · dolci salentini", JOSEFINO, -.060, -.400, 2.30, .150, pittura("bosco", .05), peso=700)


@insegna("nardo_giungla")
def f():
    """Ristorante: il machete per farsi strada nella misticanza. Il cameriere è partito per il tavolo sei martedì."""
    strada((3.2, 1.5))
    a = verso_su(raccorda([(-.62, -.10), (-.62, .24), (.60, .32), (1.26, .40), (1.45, .22), (1.36, -.08), (1.00, -.20), (.20, -.14), (-.62, -.10)], .05)[:-1])
    z = pannello(a, metallo("alluminio", .18, .1, .15), .040, .070, smusso=.012)
    le = vero("dark_wood", .4, luce=1.3)
    sagomato([verso_su(curva([(-.60, .28), (-.60, -.14), (-.90, -.10), (-1.20, -.14), (-1.42, -.20), (-1.46, .02), (-1.36, .16), (-1.00, .24)], True, 7))], .100, le, .050, .030)
    for x in (-.78, -1.02, -1.26):
        borchia(x, .05, .140, .026, metallo("ottone", .15))
    r = random.Random(6)
    V = [liscio(tinta(c), .45, .5, .02) for c in ("#3f7d34", "#6ea23c", "#2c5b2a", "#94b94a", "#7a2346")]
    for k in range(46):
        x = -1.40 + 2.80 * k / 45
        s = 1 if k % 2 else -1
        g = r.uniform(60, 120) if s > 0 else r.uniform(225, 315)
        if s < 0 and abs(x) < 1.0:
            s, g = 1, r.uniform(60, 120)
        l = r.uniform(.28, .42)
        y = .30 if s > 0 else -.06
        sagomato([goccia(x, y, min(l, .40) if s > 0 else l * .9, r.uniform(.12, .19), g)], .012, V[r.randrange(5) if k % 5 == 0 else k % 4], .014 + .0011 * k, .004)
    piatta("Giungla", LILITA, .360, .090, z + .002, 1.44, .290, pittura("bosco", .03))
    for x, l, g, c in ((-.50, .30, 330, 1), (1.40, .34, 250, 0)):
        sagomato([goccia(x, .30, l, .16, g)], .012, V[c], z + .004, .004)
    sul_muro("antipasti · primi · dolci", JOSEFINO, 0, -.540, 2.40, .210, pittura("bordeaux", .05), peso=700)


@insegna("nardo_nour")
def f():
    """Cafè: il cappello del detective nella luce della veneziana. Il caffè era nero. La notte, pure. Il conto lo pagò lei."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, 1.52, .02), liscio((.055, .055, .065), .5, .4, .03), .030, .012, smusso=.006)
    for k in range(6):
        y = .62 - .245 * k
        sagomato([verso_su([(-1.42, y - .06), (1.42, y + .02), (1.42, y + .12), (-1.42, y + .04)])], .002, liscio(tinta("#8f8a78"), .7, .2, .02), z, .0005)
    ne, ca = liscio((.022, .022, .026), .6, .4, .01), liscio(tinta("#c9c4b4"), .6, .3, .02)
    a = verso_su(curva([(-1.24, .02), (-.90, -.04), (-.30, -.02), (.30, -.02), (.90, -.04), (1.24, .06), (1.30, .16), (1.02, .17), (.70, .16), (.58, .50), (.30, .64), (.0, .56), (-.30, .64), (-.58, .50), (-.70, .16), (-1.02, .10)], True, 8))
    zc = pannello(a, ne, .120, z + .002, smusso=.045)
    sagomato([verso_su(curva([(-.68, .10), (-.30, .07), (.30, .07), (.69, .10), (.66, .25), (.30, .22), (-.30, .22), (-.66, .25)], True, 7))], .010, ca, zc - .004, .003)
    piatta("NOIR", LIMELIGHT, 0, -.330, z + .006, 1.76, .400, pittura("bianco", .02), grasso=.014)
    piatta("caffè · aperitivi", JOSEFINO, 0, -.660, z + .006, 1.50, .140, pittura("giallo", .03), peso=700)


@insegna("nardo_cristale")
def f():
    """Estetica: la scarpetta di Cenerentola. Calza a tutte, a patto di essere passate prima dalla pedicure."""
    strada((3.2, 1.6))
    ve, bo = liscio(tinta("#a9d6ea"), .03, 1., 0), liscio(tinta("#e3f4fb"), .03, 1., 0)
    a = verso_su(curva([(-1.42, .56), (-1.20, .60), (-1.10, .30), (-.80, .0), (-.40, -.20), (-.06, -.30), (.02, -.46), (-.10, -.58), (-.50, -.57), (-.80, -.44), (-1.10, -.10), (-1.24, -.02), (-1.30, -.34), (-1.31, -.60), (-1.39, -.60), (-1.43, -.20), (-1.47, .20)], True, 8))
    z = pannello(a, ve, .090, .012, smusso=.040)
    tubo([(-1.18, .54, z), (-1.07, .29, z), (-.78, .03, z), (-.40, -.15, z), (-.10, -.26, z)], .016, bo)
    for x, y, q in ((-.24, -.34, .075),):
        sagomato([poligono(8, q)], .030, bo, z - .010, .020, x, y)
    for x, y, l in ((-.50, .36, .13), (-.90, .62, .10), (-.16, .06, .09)):
        sagomato([[(x + q * math.cos(t), y + q * math.sin(t)) for t, q in [(math.pi / 4 * k, l if k % 2 == 0 else l * .22) for k in range(8)]]], .010, bo, .014, .002)
    scritta("Cristale", LOBSTER, .660, .220, .012, 1.50, .480, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("bellezza", JOSEFINO, .700, -.220, 1.00, .210, pittura("bordeaux", .05), peso=700)
    sul_muro("benessere", JOSEFINO, .700, -.510, 1.10, .200, pittura("bordeaux", .05), peso=700)


@insegna("nardo_amami")
def f():
    """Estetica: il bigliettino passato sotto al banco in terza media. Ha messo la croce su «sì», ma prima aveva messo quella su «forse»."""
    strada((3.2, 1.6))
    a = rotta(2.90, 1.48, .006, .09, 4)
    z = pannello(a, liscio(tinta("#f7f5ec"), .9, .1, .03), .010, .018, smusso=.002, gradi=-1)
    qu = liscio(tinta("#b7cfe0"), .9, .1, 0)
    for k in range(25):
        sagomato([rett(.005, 1.44, .001)], .0005, qu, z, .0001, -1.38 + .115 * k, 0, -1)
    for k in range(13):
        sagomato([rett(2.84, .005, .001)], .0005, qu, z + .0001, .0001, 0, -.69 + .115 * k, -1)
    for x in (-.49, .48):
        sagomato([rett(.012, 1.46, .002)], .0006, liscio(tinta("#d5d2c4"), .9, 0, 0), z + .0004, .0001, x, 0, -1)
    piatta("Amami", CAVEAT, 0, .380, z + .002, 1.66, .520, pittura("carminio", .05), peso=700, gradi=3, grasso=.010)
    bl = pittura("blu", .05)
    for x, t, segno in ((-.98, "sì", 1), (-.10, "no", 0), (.70, "forse", 2)):
        pr = [(x - .09, -.19), (x + .09, -.19), (x + .09, -.01), (x - .09, -.01)]
        tubo([(a_, b_, z + .003) for a_, b_ in pr], .007, liscio(tinta("#1c3f9a"), .7, .2, 0), True, morbido=False)
        piatta(t, CAVEAT, x + (.27 if t != "forse" else .36), -.100, z + .002, .50, .190 if t != "forse" else .210, bl, peso=700)
        if segno:
            for s in (-1, 1):
                tubo([(x - .11 * s, -.22, z + .006), (x + .12 * s, .04, z + .006)], .010 if segno == 1 else .007, liscio(tinta("#b3202a") if segno == 1 else tinta("#1c3f9a"), .6, .3, 0), morbido=False)
    tubo([(.50 + .05 * k, -.10 + .03 * (1 if k % 2 else -1), z + .007) for k in range(16)], .006, liscio(tinta("#1c3f9a"), .7, .2, 0))
    piatta("bellezza · benessere", JOSEFINO, 0, -.480, z + .002, 1.90, .190, pittura("viola", .05), peso=700)


@insegna("nardo_la_pagnottella")
def f():
    """Rosticceria: il fagotto di chi scappa di casa a otto anni, col bastone e una pagnotta. Torna per cena, che ci sono i panzerotti."""
    strada((3.2, 1.6))
    tubo([(-1.44, -.66, .060), (-.60, -.10, .064), (.30, .44, .064), (.66, .66, .060)], .040, vero("rough_wood", .3, luce=.9))
    ro = liscio(col("carminio"), .85, .15, .03)
    a = verso_su(curva([(.38, .40), (.20, .30), (-.08, .10), (-.26, -.16), (-.16, -.46), (.24, -.66), (.70, -.66), (1.10, -.50), (1.24, -.18), (1.04, .10), (.76, .30), (.58, .40)], True, 8))
    z = pannello(a, ro, .170, .020, smusso=.080)
    for x, y, g, l in ((.44, .42, 130, .36), (.50, .42, 62, .34), (.46, .40, 20, .40), (.44, .40, 168, .38)):
        sagomato([goccia(x, y, l, .190, g)], .040, ro, .100 + .0008 * l * g / 10, .016)
    borchia(.47, .41, .130, .090, ro)
    pu = [[(x + .042 * math.cos(t), y + .042 * math.sin(t)) for t in [2 * math.pi * k / 20 for k in range(20)]] for x, y in ((.20, .17), (.50, .22), (.80, .15), (-.08, -.02), (1.06, -.06), (-.04, -.40), (.16, -.56), (.48, -.59), (.80, -.56), (1.04, -.42))]
    ritaglia(pu, a, pittura("crema", .04), z, .001, -.060)
    piatta("La", LOBSTER, .50, .060, z + .004, .40, .200, pittura("crema", .03))
    piatta("Pagnottella", LOBSTER, .50, -.170, z + .004, 1.20, .290, pittura("crema", .03))
    piatta("pizze · rustici", JOSEFINO, .50, -.410, z + .004, .90, .125, pittura("giallo", .03), peso=700)
    sul_muro("panzerotti", JOSEFINO, -.880, .380, 1.06, .220, pittura("bosco", .05), peso=700)


@insegna("nardo_crosty")
def f():
    """Pizzeria: la crosta terrestre, quella vera: sotto c'è il mantello di pomodoro e, al centro del pianeta, mozzarella fusa."""
    strada((3.2, 1.6))
    def arco(r0, r1, n=60):
        y0 = -.740
        f_ = 1.42 / 1.44
        return [(r1 * f_ * math.cos(math.pi * k / n), y0 + r1 * math.sin(math.pi * k / n)) for k in range(n + 1)] + ([(r0 * f_ * math.cos(math.pi * k / n), y0 + r0 * math.sin(math.pi * k / n)) for k in range(n, -1, -1)] if r0 else [])
    sagomato([verso_su(arco(0, 1.44))], .100, granuloso((.86, .58, .26), (.60, .34, .10), 12, .022, .8), .012, .040)
    for r1, c, z, d in ((1.30, "#c2321d", .108, .010), (.98, "#e8792a", .116, .010), (.76, "#f6c445", .124, .010), (.42, "#fff6e0", .132, .012)):
        sagomato([verso_su(arco(0, r1))], d, liscio(tinta(c), .25, .7, .02), z, .004)
    for g, c in ((62, "verde"), (118, "verde"), (38, "bosco"), (142, "bosco")):
        t = math.radians(g)
        sagomato([goccia(1.10 * math.cos(t), -.74 + 1.12 * math.sin(t), .17, .090, g + 70)], .008, liscio(col(c), .4, .5, 0), .120, .002)
    zt = pannello(rett(2.10, .440, .06), liscio(col("crema"), .4, .5, .02), .030, .146, y=-.060, smusso=.008)
    piatta("CROSTY", CHANGO, 0, -.060, zt + .001, 1.84, .320, pittura("carminio", .03))
    piatta("pizze · calzoni", JOSEFINO, 0, -.560, .147, .72, .105, pittura("nero", .02), peso=700)


@insegna("nardo_lo_stile_e_tuo")
def f():
    """Parrucchiere: la sagoma da fiera, quella con il buco per la faccia. La testa ce la mettete voi, i capelli li abbiamo già fatti noi."""
    strada((3.2, 1.6))
    z = pannello(rett(2.92, 1.50, .03), liscio(tinta("#8fc7d6"), .7, .2, .05), .050, .012, smusso=.012)
    sagomato([rett(2.88, .340, .01)], .004, liscio(tinta("#e9d3a0"), .8, .1, .04), z - .002, .001, 0, -.560)
    for cx, c, c2, su in ((-.960, "#6e2a1a", "#8f3d24", 1), (.960, "#1f1a1a", "#3a3030", 0)):
        ca = [liscio(tinta(c), .5, .5, .02), liscio(tinta(c2), .5, .5, .02)]
        if su:
            p = [(-.34, -.30), (-.40, .0), (-.34, .22), (-.28, .50), (-.10, .66), (.12, .66), (.28, .50), (.34, .22), (.40, .0), (.34, -.30)]
        else:
            p = [(-.26, -.16), (-.32, .10), (-.34, .36), (-.24, .56), (.10, .64), (.44, .60), (.50, .44), (.34, .34), (.32, .10), (.26, -.16)]
        sagomato([verso_su([(x + cx, y) for x, y in curva(p, False, 8)])], .016, ca[0], z, .004)
        for k in range(3):
            sagomato([verso_su(spostata(ovale(.030, .22, 24), cx + (-.14 + .14 * k), .46, -12 + 12 * k))], .002, ca[1], z + .016, .0006)
        corpo = [(-.44, -.72), (-.40, -.42), (-.14, -.30), (.14, -.30), (.40, -.42), (.44, -.72)]
        sagomato([verso_su([(x + cx, y) for x, y in curva(corpo, False, 7)])], .014, liscio(col("fucsia" if su else "blu"), .6, .3, .03), z + .017, .004)
        sagomato([ovale(.185, .240, 50), ovale(.150, .205, 50)[::-1]], .012, liscio(col("crema"), .6, .3, .02), z + .018, .003, cx, .030)
        sagomato([ovale(.152, .207, 50)], .003, liscio((.03, .03, .035), .9, .0, 0), z + .018, .0005, cx, .030)
    piatta("Lo Stile", LOBSTER, 0, .440, z + .003, 1.00, .320, pittura("carminio", .03))
    piatta("è Tuo", LOBSTER, 0, .080, z + .003, .90, .330, pittura("carminio", .03))
    piatta("taglio", JOSEFINO, 0, -.240, z + .003, .62, .160, pittura("notte", .03), peso=700)
    piatta("piega", JOSEFINO, 0, -.500, z + .003, .56, .150, pittura("notte", .03), peso=700)


@insegna("nardo_eumetta")
def f():
    """Estetica: il bozzolo appeso al ramo, e la farfalla che ne è appena uscita. Il trattamento dura venti minuti, al massimo mezz'ora."""
    strada((3.2, 1.6))
    tubo([(-1.46, .60, .060), (-.60, .68, .060), (.30, .62, .060), (1.44, .70, .060)], .036, vero("rough_wood", .3, luce=.8))
    for x, y, g in ((-1.20, .62, 220), (1.16, .68, 320), (1.30, .69, 250)):
        sagomato([goccia(x, y, .30, .150, g)], .014, liscio(col("verde"), .5, .4, .01), .080 + .0001 * g, .004)
    tubo([(-.46, .66, .060), (-.48, .46, .060)], .012, liscio(tinta("#efe3c6"), .8, .1, 0), morbido=False)
    a = ovale(1.96, .900, 90)
    se = [liscio(tinta(c), .7, .3, .01) for c in ("#f0e2bd", "#e2cf9f", "#fbf2d8")]
    z = pannello(a, se[0], .140, .012, x=-.460, y=.030, smusso=.090)
    r = random.Random(3)
    for k in range(20):
        g = r.uniform(-24, 24)
        m = r.choice((-1, 1)) * r.uniform(.24, .36)
        p = [(-.460 + .80 * (t - .5) * 1.9 * (1 - abs(m) * .6), .03 + m + .10 * math.sin(g) * (t - .5) - .28 * m * (2 * t - 1) ** 2, z - .012 - .05 * (2 * t - 1) ** 2 - .05 * max(0, abs(m) - .28)) for t in [j / 10 for j in range(11)]]
        tubo(p, .006, se[1 + k % 2])
    piatta("Eumetta", LOBSTER, -.460, .050, z + .003, 1.34, .330, pittura("viola", .03))
    figura_("butterfly", 1.000, .120, .030, .84, liscio(col("fucsia"), .3, .6, .01), gradi=-16, d=.024)
    sul_muro("bellezza · benessere", JOSEFINO, 0, -.620, 2.10, .190, pittura("petrolio", .05), peso=700)


@insegna("nardo_il_miraggio")
def f():
    """Bar: il cartello piantato nella duna, che promette il bar a cento metri. Lo promette da cento metri, e pure da centouno."""
    strada((3.2, 1.6))
    sa = [granuloso(a, b, 60, .010, .95) for a, b in (((.90, .72, .42), (.80, .60, .32)), ((.82, .60, .32), (.70, .48, .23)))]
    sagomato([cerchio(.250, 60)], .016, liscio(col("arancio"), .4, .5, .01), .012, .004, 1.080, .480)
    sagomato([verso_su(curva([(-1.46, -.20), (-.90, .0), (-.20, -.22), (.50, -.30), (1.10, -.06), (1.46, -.16)], False, 8) + [(1.46, -.60), (-1.46, -.60)])], .040, sa[1], .014, .016)
    sagomato([rett(.110, .900, .01)], .060, vero("rough_wood", .4, luce=.8), .060, .012, -.240, -.040, 4)
    sagomato([verso_su(curva([(-1.46, -.34), (-.80, -.42), (-.10, -.26), (.60, -.14), (1.20, -.34), (1.46, -.30)], False, 8) + [(1.46, -.76), (-1.46, -.76)])], .100, sa[0], .050, .030)
    ta = spostata([(-1.10, -.25), (.86, -.25), (1.20, 0), (.86, .25), (-1.10, .25), (-1.02, .0)], -.240, .300, 4)
    z = pannello(verso_su(ta), vero("coated_pine_02", .9, luce=1.05), .050, .124, smusso=.012)
    piatta("Il Miraggio", LOBSTER, -.330, .295, z + .002, 1.60, .330, pittura("petrolio", .04), gradi=4)
    piatta("100 m", OSWALD, .640, .360, z + .002, .30, .110, pittura("carminio", .04), peso=700, gradi=4)
    piatta("caffè in ghiaccio · panini", JOSEFINO, 0, -.590, .154, 2.30, .190, pittura("bordeaux", .04), peso=700)
    for x, y in ((-1.18, -.18), (1.22, -.16)):
        v = liscio(col("bosco"), .6, .3, .02)
        tubo([(x, y - .16, .060), (x, y + .26, .060)], .050, v, morbido=False)
        for s, h in ((-1, .04), (1, .10)):
            tubo([(x, y + h - .05, .060), (x + s * .13, y + h - .04, .060), (x + s * .14, y + h + .12, .060)], .032, v)


@insegna("nardo_rosto")
def f():
    """Rosticceria: la schiumarola che tira su le pittule. Rostò scotta per mestiere, e ve lo dice quando ormai le avete in bocca."""
    strada((3.2, 1.05))
    ac = metallo("alluminio", .15, .1, .15)
    sagomato([ovale(.680, .440, 70)], .050, ac, .012, .020, -.960, .040)
    r = random.Random(4)
    for k in range(22):
        t, q = 2 * math.pi * k / 22, .84
        borchia(-.960 + .600 * q * 1. * math.cos(t) * .98, .040 + .380 * q * math.sin(t), .060, .018, liscio((.03, .03, .03), .9, 0, 0))
    pi = [granuloso((.90, .60, .22), (.66, .36, .09), 16, .018, .7), granuloso((.84, .50, .17), (.58, .30, .07), 16, .018, .7)]
    for x, y, q in ((-1.22, .06, .170), (-.90, .18, .175), (-.68, -.02, .165), (-.98, -.12, .180), (-1.28, -.14, .110)):
        e = [(q * math.cos(t) * (1 + .07 * math.sin(3 * t + x * 9)), q * .9 * math.sin(t) * (1 + .06 * math.cos(2 * t + y * 9))) for t in [2 * math.pi * k / 30 for k in range(30)]]
        sagomato([verso_su(e)], .130, pi[int(q * 1000) % 2], .060 + .010 * abs(y), .075, x, y)
    a = raccorda([(-.34, -.03), (.0, -.16), (1.30, -.16), (1.44, -.06), (1.44, .18), (1.30, .28), (.0, .28), (-.34, .11), (-.34, -.03)], .05)[:-1]
    z = pannello(verso_su(a), vero("dark_wood", .6, luce=1.0), .070, .030, smusso=.024)
    piatta("Rostò", LILITA, .660, .060, z + .002, 1.16, .310, pittura("crema", .03))
    sul_muro("pittule · panzerotti", JOSEFINO, .480, -.370, 1.80, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_crema_e_caramello")
def f():
    """Pasticceria: il crème caramel appena rovesciato nel piatto. Trema ancora: è la prima volta che esce dallo stampo."""
    strada((3.2, 1.6))
    sagomato([ovale(1.440, .210, 90)], .050, liscio(col("bianco"), .1, .95, .01), .012, .022, 0, -.470)
    ca = liscio(tinta("#8a3a0c"), .05, .98, .01)
    sagomato([verso_su(curva([(-1.18, -.44), (-.80, -.36), (0, -.34), (.80, -.36), (1.18, -.44), (.90, -.56), (.20, -.60), (-.50, -.57), (-1.00, -.54)], True, 7))], .010, ca, .060, .004)
    a = verso_su(raccorda([(-.78, .62), (.78, .62), (1.00, -.44), (-1.00, -.44), (-.78, .62)], .10)[:-1])
    z = pannello(a, liscio(tinta("#f3d488"), .15, .85, .01), .160, .070, smusso=.050)
    b = [(-.76, .62), (.76, .62), (.84, .30), (.78, .16), (.70, .30), (.60, .34), (.50, .22), (.42, .34), (.20, .36), (.08, .28), (-.04, .36), (-.30, .36), (-.38, .20), (-.48, .18), (-.56, .34), (-.70, .30), (-.80, .22), (-.84, .30)]
    ritaglia([verso_su(curva(b, True, 6))], a, ca, z - .002, .006, -.012)
    piatta("Crema", LOBSTER, -.040, .485, z + .006, .90, .200, pittura("crema", .02))
    piatta("e Caramello", LOBSTER, 0, .010, z + .002, 1.50, .300, pittura("bordeaux", .02))
    piatta("pasticciotti · fruttoni", JOSEFINO, 0, -.250, z + .002, 1.50, .140, pittura("marrone", .02), peso=700)


@insegna("nardo_casa_dolce_cosa")
def f():
    """Arredamento: il quadretto a punto croce della zia. Ha sbagliato l'ultima «a», e prima di disfarlo tutto ha cambiato mestiere."""
    strada((3.2, 1.6))
    le = vero("oak_veneer_01", .7, luce=.8)
    sagomato([rett(2.94, 1.52, .02), rett(2.72, 1.30, .01)[::-1]], .080, le, .012, .018)
    z = pannello(rett(2.74, 1.32, .004), granuloso((.95, .91, .80), (.88, .82, .69), 130, .003, .95), .030, .012, smusso=.002)
    G = {"C": "01110 10001 10000 10000 10000 10001 01110", "A": "01110 10001 10001 11111 10001 10001 10001", "S": "01111 10000 10000 01110 00001 00001 11110", "D": "11110 10001 10001 10001 10001 10001 11110", "O": "01110 10001 10001 10001 10001 10001 01110", "L": "10000 10000 10000 10000 10000 10000 11111", "E": "11111 10000 10000 11110 10000 10000 11111"}
    u = .0410
    fili = {c: liscio(tinta(v), .6, .3, .01) for c, v in (("r", "#b3202a"), ("b", "#1f4e79"), ("v", "#2f7a3a"), ("g", "#d99a1f"))}
    def punto(x, y, c):
        sagomato([rett(u * 1.18, u * .36, .005)], .006, fili[c], z, .002, x, y, 45)
        sagomato([rett(u * 1.18, u * .36, .005)], .006, fili[c], z + .003, .002, x, y, -45)
    for parola, x0, y0, c in (("CASA", -.980 * .5 - .46, .500, "r"), ("DOLCE", .22, .500, "b"), ("COSA", -.475, .100, "r")):
        for j, l in enumerate(parola):
            for riga, s in enumerate(G[l].split()):
                for k, v in enumerate(s):
                    if v == "1":
                        punto(x0 + (6 * j + k) * u, y0 - riga * u, c)
    for s in (-1, 1):
        for dx, dy, c in ((0, 0, "r"), (-1, 0, "r"), (1, 0, "r"), (-1, 1, "r"), (1, 1, "r"), (0, -1, "r"), (-2, 1, "r"), (2, 1, "r"), (-2, 0, "r"), (2, 0, "r"), (0, -3, "v"), (0, -4, "v"), (-1, -4, "v"), (1, -4, "v")):
            punto(s * .900 + dx * u, .02 + dy * u, c)
    for k in range(61):
        for y in (.600, -.600):
            punto(-1.290 + .043 * k, y, "v" if k % 2 else "g")
    piatta("mobili · arredo", JOSEFINO, 0, -.400, z + .002, 1.40, .200, pittura("bosco", .03), peso=700)


@insegna("nardo_il_goccetto")
def f():
    """Enoteca: la cravatta buona con la macchia di rosso. «Solo un goccetto», e il goccetto l'ha preso in parola."""
    strada((3.2, 1.4))
    st = stoffa("sabbia", .05, .03)
    sagomato([verso_su(raccorda([(-1.44, .30), (-1.44, -.08), (-1.14, -.02), (-1.14, .24), (-1.44, .30)], .03)[:-1])], .090, st, .020, .030)
    b = verso_su([(-1.16, .25), (1.14, .46), (1.45, .11), (1.14, -.24), (-1.16, -.03)])
    z = pannello(b, st, .050, .012, smusso=.016)
    ritaglia([verso_su([(-1.10 + .300 * k, -.5), (-1.05 + .300 * k, -.5), (-.75 + .300 * k, .7), (-.80 + .300 * k, .7)]) for k in range(9)], b, pittura("petrolio", .06), z, .0006, -.016)
    zt = pannello(rett(1.50, .330, .03), st, .003, z + .0008, x=.060, y=.115, smusso=.001)
    piatta("Il Goccetto", LOBSTER, .060, .115, zt + .001, 1.40, .300, pittura("bordeaux", .02))
    vi = liscio(tinta("#6d0f22"), .12, .9, 0)
    mx, my = 1.080, .110
    m = [(mx + (.150 + .030 * math.sin(5 * t) + .018 * math.cos(3 * t)) * math.cos(t), my + (.150 + .030 * math.sin(5 * t) + .018 * math.cos(3 * t)) * math.sin(t)) for t in [2 * math.pi * k / 40 for k in range(40)]]
    sagomato([verso_su(m)], .002, vi, z + .0010, .0006)
    for x, y, q in ((.90, .28, .026), (1.26, .00, .022), (1.00, -.10, .030), (1.24, .24, .018)):
        sagomato([cerchio(q, 20)], .002, vi, z + .0012, .0005, x, y)
    sul_muro("vini · taglieri", JOSEFINO, 0, -.480, 1.90, .240, pittura("bosco", .05), peso=700)


@insegna("nardo_l_incanto_del_grano")
def f():
    """Panificio: l'incantatore di serpenti, ma nel cesto c'è una spiga. Si alza, ondeggia, e a fine concerto diventa friselle."""
    strada((3.2, 1.6))
    ce = [vero("coated_pine_02", .3, luce=.8), vero("coated_pine_02", .3, luce=.55)]
    cx = -1.020
    for r_ in range(5):
        y = -.70 + .100 * r_
        w = .60 + .16 * math.sin(math.pi * (r_ + .8) / 5.6)
        for k in range(8):
            x = cx - w / 2 + w / 8 * (k + .5)
            sagomato([rett(w / 8 * 1.04, .104, .03)], .060 + .020 * ((k + r_) % 2), ce[(k + r_) % 2], .020, .024, x, y)
    sagomato([ovale(.370, .050, 50)], .110, ce[0], .018, .024, cx, -.235)
    g = [liscio(tinta(c), .5, .4, .02) for c in ("#e0aa35", "#c98d22")]
    p = curva([(cx, -.24), (cx + .16, -.06), (cx - .10, .14), (cx + .04, .34)], False, 9)
    tubo([(x, y, .070) for x, y in p], .024, g[1])
    for k in range(9):
        y = .30 + .048 * k
        for s in (-1, 1):
            sagomato([goccia(cx + .04, y, .165 - .006 * k, .080, 90 - s * 38)], .040, g[(k + (s > 0)) % 2], .050 + .003 * (k % 3) + .001 * s, .016)
            if k < 7:
                tubo([(cx + .04 + s * .09, y + .11, .070), (cx + .04 + s * .20, y + .24 if y + .24 < .75 else .75, .070)], .004, g[0], morbido=False)
    scritta("L'Incanto", LOBSTER, .400, .430, .012, 1.66, .420, liscio(col("viola"), .2, .7, .04), d=.042, smusso=.007)
    scritta("del Grano", LOBSTER, .400, .010, .012, 1.66, .400, liscio(tinta("#9a5f0e"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("pane · friselle · pizzi", JOSEFINO, .440, -.330, 1.84, .190, pittura("bordeaux", .05), peso=700)
    le = vero("dark_wood", .3, luce=1.4)
    sagomato([verso_su(raccorda([(-.40, -.56), (-.40, -.64), (1.10, -.67), (1.30, -.74), (1.30, -.46), (1.10, -.53), (-.40, -.56)], .015)[:-1])], .070, le, .016, .026)
    for k in range(6):
        borchia(-.04 + .18 * k, -.600, .086, .022, liscio((.03, .02, .02), .8, .1, 0))
    for k in range(3):
        sagomato([rett(.034, .150 - .02 * 0, .01)], .084, metallo("ottone", .12), .014, .010, -.22 + .66 * k, -.600)


@insegna("nardo_cin_cin")
def f():
    """Bar: il tappo dello spumante con la gabbietta. È partito un attimo fa, e il lampadario non l'ha visto arrivare."""
    strada((3.2, 1.5))
    su = granuloso((.80, .60, .38), (.58, .38, .20), 34, .010, .9)
    a = verso_su(curva([(-.60, .36), (-.20, .33), (.40, .36), (1.10, .48), (1.40, .34), (1.46, .04), (1.40, -.26), (1.10, -.40), (.40, -.28), (-.20, -.25), (-.60, -.28), (-.66, .04)], True, 8))
    z = pannello(a, su, .170, .012, smusso=.070)
    fi = metallo("alluminio", .15)
    sagomato([verso_su(curva([(-.50, .42), (-.74, .46), (-.98, .30), (-1.05, .04), (-.98, -.22), (-.74, -.38), (-.50, -.34)], True, 8))], .190, liscio(tinta("#b07a18"), .18, .85, .02), .014, .060)
    for y0, y1 in ((.38, .43), (.16, .17), (-.08, -.09), (-.30, -.35)):
        tubo([(-.56, y1, .195), (-.30, y0, .205), (-.02, y0 * .92, .200)], .016, fi)
    for x, h in ((-.52, .41), (-.02, .33)):
        tubo([(x, .04 + h * 1.0, .150), (x + .02, .04, .215), (x, .04 - h * 1.0, .150)], .018, fi)
    tubo([(-.02, .36, .160), (.10, .52, .160), (.20, .50, .160), (.12, .40, .160), (.0, .36, .160)], .014, fi)
    piatta("Cin Cin", LOBSTER, .680, .040, z + .002, 1.24, .380, pittura("bordeaux", .02))
    for k in range(3):
        y = .24 - .20 * k
        tubo([(-1.46, y, .020), (-1.16 - .04 * abs(k - 1), y, .020)], .018, liscio(col("carminio"), .6, .3, 0), morbido=False)
    r = random.Random(5)
    for k in range(18):
        borchia(r.uniform(-1.44, -.90), r.choice((r.uniform(.46, .68), r.uniform(-.62, -.42))), .014, r.uniform(.018, .040), liscio(tinta("#f6e7a8"), .08, .95, 0))
    sul_muro("cocktail · stuzzichini", JOSEFINO, .200, -.600, 2.00, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_ho_detto_puglia")
def f():
    """Ristorante: il cornetto acustico del bisnonno. «Da dove venite?» «Dalla Puglia.» «Dall'Umbria?» «HO DETTO PUGLIA!»"""
    strada((3.2, 1.6))
    ot = metallo("ottone", .12, .15, .12)
    a = verso_su(curva([(-1.44, -.50), (-1.36, -.40), (-1.10, -.34), (-.60, -.06), (.20, .30), (.90, .62), (1.20, .74), (1.40, .40), (1.46, -.06), (1.36, -.52), (1.14, -.62), (.70, -.50), (.0, -.48), (-.60, -.50), (-1.10, -.52), (-1.36, -.56)], True, 8))
    z = pannello(a, ot, .130, .012, smusso=.060)
    sagomato([ovale(.130, .690, 70)], .180, ot, .012, .040, 1.290, .070)
    sagomato([ovale(.085, .600, 70)], .006, liscio((.05, .04, .03), .6, .3, 0), .188, .002, 1.300, .070)
    sagomato([rett(.060, .230, .02)], .150, ot, .012, .024, -1.060, -.430)
    borchia(-1.43, -.53, .030, .060, liscio((.05, .045, .05), .3, .7, 0))
    zt = pannello(verso_su(curva([(-.56, -.18), (.10, .16), (.86, .42), (1.06, .30), (1.10, -.20), (.90, -.38), (.20, -.38), (-.50, -.40)], True, 7)), liscio(tinta("#5a1f22"), .3, .6, .02), .006, z - .002, smusso=.002)
    piatta("Ho Detto", LOBSTER, .480, .090, zt + .001, .94, .230, pittura("crema", .02), gradi=6)
    piatta("PUGLIA!", LILITA, .340, -.210, zt + .001, 1.30, .270, pittura("giallo", .02))
    sul_muro("cucina", JOSEFINO, -.900, .400, .90, .230, pittura("bosco", .05), peso=700)
    sul_muro("di casa", JOSEFINO, -.980, .100, .86, .200, pittura("bosco", .05), peso=700)


@insegna("nardo_pet_neretino")
def f():
    """Animali: la cuccia, col nome sul tetto. Dentro dorme Neretino: della bestia si vedono la coda e l'opinione che ha di noi."""
    strada((3.2, 1.6))
    le, sc = vero("coated_pine_02", .9, luce=.95), liscio((.03, .025, .025), .9, 0, 0)
    for k in range(5):
        sagomato([rett(2.20, .172, .01)], .070, le, .012, .010, 0, -.655 + .176 * k)
    sagomato([verso_su([(-.36, -.74), (.36, -.74)] + [(.36 * math.cos(t), -.34 + .34 * math.sin(t)) for t in [math.pi * k / 24 for k in range(25)]])], .006, sc, .082, .002, .560, 0)
    ne = [granuloso((.07, .06, .06), (.03, .026, .026), 60, .012, .9), liscio(tinta("#4a3a33"), .7, .2, 0)]
    for k, x in enumerate((.36, .74)):
        sagomato([ovale(.120, .085, 30)], .110, ne[0], .084, .050, x + .02, -.690)
        for d in (-.045, 0, .045):
            tubo([(x + .02 + d, -.77 + .010, .175), (x + .02 + d, -.72, .188)], .005, ne[1], morbido=False)
    a = verso_su([(-1.46, .10), (-.96, .74), (.96, .74), (1.46, .10)])
    z = pannello(a, liscio(col("carminio"), .5, .4, .05), .110, .060, smusso=.016)
    piatta("Pet Neretino", LOBSTER, 0, .430, z + .002, 1.90, .400, pittura("crema", .03))
    zt = pannello(rett(1.06, .440, .04), liscio(col("crema"), .6, .3, .03), .012, .084, x=-.470, y=-.330, smusso=.003)
    piatta("crocchette", JOSEFINO, -.470, -.235, zt + .001, .92, .150, pittura("bosco", .03), peso=700)
    piatta("toelettatura", JOSEFINO, -.470, -.430, zt + .001, .92, .140, pittura("bosco", .03), peso=700)
    sagomato([verso_su(raccorda([(1.16, -.60), (1.40, -.60), (1.47, -.76), (1.09, -.76), (1.16, -.60)], .02)[:-1])], .090, liscio(col("blu"), .2, .8, .02), .012, .020)


costruisci_tutte()
