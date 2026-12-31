"""Le insegne di Tuglie (ventiduesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("tuglie_luxi")
def f():
    """Parrucchiere: la piastra per i capelli, chiusa, con la ciocca liscia che esce."""
    strada((3.2, 1.3))
    r = random.Random(1)
    for k in range(16):
        y = -.150 + .019 * k
        tubo([(.60, y, .040), (1.00, y * 1.15 - .02, .044), (1.24, y * 1.5 - .12, .040), (1.42, y * 1.5 - .34 + r.uniform(-.03, .03), .030)], .013, liscio((.34 + .012 * k, .15 + .008 * k, .05), .25, .8, .05))
    ner = plastica("viola", .14, .9)
    a = raccorda([(-1.0, -.300), (.70, -.225), (.92, -.150), (.92, .150), (.70, .225), (-1.0, .300), (-1.34, .250), (-1.34, -.250), (-1.0, -.300)], .07)
    z = pannello(a, ner, .080, .012, smusso=.024)
    scatola(.720, .026, .0010, metallo("cromo", .15, .1, .1), .500, 0, z, 0)
    tubo([(-1.33, 0, .050), (-1.44, -.02, .050), (-1.44, -.40, .040), (-1.10, -.52, .030), (.20, -.50, .030)], .018, plastica("nero"))
    piatta("Luxi", YESEVA, -.500, .040, z + .001, .90, .300, pittura("panna", .03))
    piatta("taglio · piega", YESEVA, -.500, -.190, z + .001, .72, .085, pittura("rosa", .02))


@insegna("tuglie_fate_e_malefatte")
def f():
    """Abbigliamento: la bacchetta della fata, e dalla parte delle malefatte è già spezzata."""
    strada((3.2, 1.35))
    leg = vero("oak_veneer_01", .7, tinge=(.86, .70, .46), forza=.5, luce=1.4)
    tubo([(-1.00, .440, .040), (.52, .440, .040)], .022, leg, morbido=False)
    tubo([(.60, .430, .040), (1.38, .290, .040)], .022, leg, morbido=False)
    st = [((.270 if k % 2 == 0 else .120) * math.cos(math.radians(90 + 36 * k)), (.270 if k % 2 == 0 else .120) * math.sin(math.radians(90 + 36 * k))) for k in range(10)]
    pannello(largo_(st, .006), metallo("oro", .18, .1, .15), .040, .030, x=-1.140, y=.350, smusso=.010)
    for x, y, q in ((-.80, .56, .030), (-.70, .33, .022), (-1.38, .08, .024), (-.90, .10, .018)):
        sagomato([[(q * (1 if k % 2 == 0 else .35) * math.cos(math.radians(45 * k)), q * (1 if k % 2 == 0 else .35) * math.sin(math.radians(45 * k))) for k in range(8)]], .010, pittura("giallo", .03), .010, .002, x, y)
    z = pannello(rett(1.36, .620, .06), pittura("cipria", .08, lucido=.4), .030, .012, x=-.720, y=-.220, smusso=.006)
    piatta("Fate e", PARISIENNE, -.720, -.180, z, 1.02, .300, pittura("bordeaux", .02), grasso=.005)
    piatta("abiti · maglie", JOSEFINO, -.720, -.430, z, .74, .078, pittura("bordeaux", 0), peso=700)
    z = pannello(rett(1.36, .620, .06), pittura("notte", .14, lucido=.4), .030, .012, x=.720, y=-.250, gradi=-3, smusso=.006)
    piatta("Malefatte", KNEWAVE, .722, -.205, z, 1.14, .270, pittura("fucsia", .03), gradi=-3)
    piatta("jeans", JOSEFINO, .710, -.450, z, None, .085, pittura("cipria", 0), gradi=-3, peso=700)


@insegna("tuglie_la_sfilata")
def f():
    """Pizzeria: la fetta che si stacca, e la mozzarella che sfila."""
    strada((3.2, 1.3))
    imp = granuloso((.74, .46, .17), (.56, .30, .09), 10, .003, .8)
    sug = granuloso((.60, .085, .025), (.48, .05, .015), 14, .002, .5)
    moz = pittura("panna", .05, lucido=.5)
    for x0, y0, x1, y1, q in ((.30, .20, 1.00, .15, .050), (.36, .04, .96, .03, .034), (.34, -.10, .98, -.07, .042), (.28, -.24, 1.02, -.17, .028)):
        n = 14
        su = [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n - .035 * math.sin(math.pi * k / n), q * (.35 + .65 * abs(1 - 2 * k / n) ** 1.6)) for k in range(n + 1)]
        sagomato([[(x, y - h) for x, y, h in su] + [(x, y + h) for x, y, h in su[::-1]]], .020, moz, .036, .005)
    a = raccorda([(0, -.440), (.42, -.300), (.42, .300), (0, .440), (-1.26, .440), (-1.42, .20), (-1.42, -.20), (-1.26, -.440), (0, -.440)], .06)
    pannello(a, imp, .044, .010, smusso=.018)
    b = raccorda([(0, -.350), (.40, -.235), (.40, .235), (0, .350), (-1.20, .350), (-1.32, .15), (-1.32, -.15), (-1.20, -.350), (0, -.350)], .05)
    z = pannello(b, sug, .006, .053, smusso=.002)
    c = raccorda([(.92, -.200), (1.34, -.330), (1.43, -.10), (1.43, .10), (1.34, .330), (.92, .200), (.92, -.200)], .05)
    pannello(c, imp, .044, .010, smusso=.018)
    pannello(largo_(c, -.055), sug, .006, .053, smusso=.002)
    piatta("La Sfilata", LOBSTER, -.470, .060, z + .001, 1.36, .290, pittura("panna", .04))
    piatta("forno a legna", LOBSTER, -.470, -.215, z + .001, .84, .110, pittura("giallo", .02))


@insegna("tuglie_santu_pane")
def f():
    """Forno: la pagnotta in gloria, coi raggi d'oro come in chiesa."""
    strada((3.2, 1.6))
    oro_ = metallo("oro", .2, .12, .25)
    for k in range(36):
        g = 360 * k / 36
        q = (1.0, .82, .92, .82)[k % 4]
        x, y = math.cos(math.radians(g)), math.sin(math.radians(g))
        sagomato([[(.90 * x - .060 * y, .36 * y + .060 * x), (.90 * x + .060 * y, .36 * y - .060 * x), (1.44 * q * x, .72 * q * y)][::-1]], .014 + .003 * (k % 2), oro_, .010 + .004 * (k % 4), .003)
    z = pannello(ovale(1.08, .440, 90, .88), granuloso((.70, .40, .13), (.52, .25, .07), 6, .003, .7), .080, .030, smusso=.044)
    for s in (-1, 1):
        for k in range(2):
            sagomato([spostata(ovale(.030, .150, 24), s * (.800 + .110 * k), 0, -14)], .003, granuloso((.86, .68, .42), (.78, .56, .30), 20, .001, .9), z - .012 * k - .001, .001)
    piatta("Santu Pane", BERK, 0, .070, z, 1.40, .260, pittura("cacao", .06), grasso=.002)
    piatta("pane · friselle", BERK, 0, -.170, z, .82, .105, pittura("bordeaux", .03))


@insegna("tuglie_in_ritardo")
def f():
    """Orologeria: l'orologio si è sciolto ad aspettare, e cola giù dalla mensola."""
    strada((3.2, 1.6))
    oro_ = metallo("ottone", .18, .12, .2)
    a = curva([(-1.40, .480), (0, .600), (1.40, .480), (1.42, .220), (1.30, -.220), (1.16, -.640), (.98, -.560), (.90, -.240), (.50, -.300), (.20, -.520), (-.06, -.360), (-.50, -.260), (-.90, -.330), (-1.24, -.180), (-1.42, .180)])
    pannello(a, oro_, .054, .012, smusso=.022)
    z = pannello(largo_(a, -.055), pittura("panna", .08, lucido=.5), .002, .0645, smusso=.0005)
    for t, x, y, q, g in (("12", 0, .455, .110, 0), ("10", -.96, .340, .110, 8), ("2", .96, .345, .110, -8), ("9", -1.22, .100, .110, 14), ("3", 1.18, .040, .115, -18), ("6", .180, -.360, .090, 6), ("4", 1.10, -.440, .100, -10)):
        piatta(t, CINZEL, x, y, z, None, q, pittura("nero", .02), gradi=g, peso=800)
    piatta("In Ritardo", YESEVA, 0, .185, z, 1.46, .260, pittura("bordeaux", .04))
    piatta("orologi · preziosi", YESEVA, 0, -.060, z, .92, .095, pittura("notte", .02))


@insegna("tuglie_schianto")
def f():
    """Estetica: uno schianto vero, lo specchio con la crepa a stella. Porta bene lo stesso."""
    strada((3.2, 1.3))
    pannello(rett(2.88, 1.08, .06), pittura("fucsia", .10, lucido=.6), .050, .010, smusso=.012)
    v = rett(2.70, .900, .03)
    z = pannello(v, liscio((.62, .74, .80), .10, 1., .05), .004, .058, smusso=.001)
    r = random.Random(8)
    cx, cy = .960, .120
    cre = liscio((.16, .20, .24), .5, .3, 0)
    gg = [27.7 * k + r.uniform(-7, 7) for k in range(13)]
    linee = []
    for g in gg:
        p, l = [(cx, cy)], 0
        fine = r.uniform(.30, .40) if 110 < g < 250 else r.uniform(.40, .80)
        while l < fine:
            l += .12
            p.append((cx + l * math.cos(math.radians(g)) + r.uniform(-.034, .034), cy + l * math.sin(math.radians(g)) + r.uniform(-.034, .034)))
        linee.append(p)
        ritaglia([riga(p, .012)], v, cre, z, .0008)
    for q in (1, 2):
        for p, w in zip(linee, linee[1:] + linee[:1]):
            if r.random() < (.35, .72)[q - 1]:
                continue
            ritaglia([riga([p[q], w[q]], .006)], v, cre, z + .0001 * q, .0008)
    piatta("Schianto", SHRIK, -.440, .080, z + .001, 1.50, .300, pittura("bordeaux", .03))
    piatta("bellezza · benessere", SHRIK, -.440, -.250, z + .001, 1.20, .100, pittura("notte", .02))


@insegna("tuglie_danesina")
def f():
    """Estetica: la scatola blu dei biscotti danesi, quella dove dentro c'è sempre il cucito."""
    strada((3.2, 1.5))
    b_ = pittura("blu", .16, lucido=.6)
    pannello(ovale(1.42, .660, 110, .86), b_, .060, .010, smusso=.018)
    z = pannello(ovale(1.33, .580, 110, .86), b_, .012, .068, smusso=.005)
    bi = [granuloso((.84, .60, .28), (.74, .46, .17), 14, .002, .8), granuloso((.88, .66, .34), (.78, .52, .22), 14, .002, .8)]
    for k in range(20):
        t = 2 * math.pi * (k + .5) / 20
        x, y = 1.165 * math.copysign(abs(math.cos(t)) ** .86, math.cos(t)), .455 * math.copysign(abs(math.sin(t)) ** .86, math.sin(t))
        if k % 2:
            sagomato([ovale(.066, .066, 26), ovale(.026, .026, 18)[::-1]], .016, bi[0], z, .006, x, y)
        else:
            sagomato([smerlata(.130, .090, .016)], .016, bi[1], z, .005, x, y)
    pannello(ovale(.98, .325, 90, .9), pittura("panna", .06), .003, z, smusso=.0006, filo=pittura("oro", .02), dentro=.022, spesso=.009)
    piatta("Danesina", PLAYBALL, 0, .050, z + .003, 1.34, .260, pittura("carminio", .03), grasso=.004)
    piatta("bellezza · benessere", JOSEFINO, 0, -.165, z + .003, .98, .080, pittura("blu", 0), peso=700)


@insegna("tuglie_le_cucume")
def f():
    """Ristorante: le cucume di terracotta coi manici, a cuocere i legumi piano piano."""
    strada((3.2, 1.7))
    ter = vero("sandstone_cracks", .7, tinge=(.62, .26, .11), forza=.45, luce=1.25)
    sma = liscio((.36, .11, .035), .10, 1., .1)
    for k, (x, q) in enumerate(((-1.080, .86), (-.370, 1.0), (.380, .92), (1.090, .80))):
        y = -.160
        f_ = lambda p: [(x + q * a, y + q * b) for a, b in p]
        for s in (-1, 1):
            tubo([(x + s * q * .17, y + q * .66, .060), (x + s * q * .36, y + q * .62, .070), (x + s * q * .33, y + q * .38, .060)], .026 * q, ter)
        c = f_(curva([(-.20, 0), (.20, 0), (.33, .22), (.31, .46), (.19, .62), (.22, .74), (-.22, .74), (-.19, .62), (-.31, .46), (-.33, .22)]))
        pannello(c, ter, .080, .012, smusso=.036)
        ritaglia([[(x - .5, y + q * .56), (x + .5, y + q * .56), (x + .5, y + 1), (x - .5, y + 1)]], c, sma, .0900, .003, -.030)
        pannello(rett(.460 * q, .060 * q, .02), sma, .094, .010, x=x, y=y + q * .745, smusso=.014)
    z = pannello(rett(2.88, .520, .02), vero("wood_table_worn", 1.1, tinge=(.40, .23, .11), forza=.7, luce=1.3), .050, .024, y=-.440, smusso=.008)
    piatta("Le Cucume", OLEO, 0, -.375, z, 1.60, .240, pittura("crema", .08))
    piatta("ciceri e tria · orecchiette", OLEO, 0, -.605, z, 1.26, .095, pittura("ocra", .03))


@insegna("tuglie_lu_pizzicarulu")
def f():
    """Alimentari: la fila di salami, provoloni e caciotte appesa al bastone, com'era dal pizzicagnolo."""
    strada((3.2, 1.75))
    tubo([(-1.46, .700, .070), (1.46, .700, .070)], .026, vero("oak_veneer_01", .8, tinge=(.60, .38, .18), luce=1.2), morbido=False)
    sal = granuloso((.46, .13, .08), (.62, .34, .27), 16, .004, .8)
    prv = granuloso((.86, .64, .28), (.78, .53, .19), 6, .001, .4)
    spa = corda_()
    dati = ((-1.25, "s", .60), (-.94, "p", .44), (-.60, "s", .52), (-.28, "c", .34), (.06, "s", .60), (.38, "p", .46), (.70, "c", .34), (.98, "s", .54), (1.27, "p", .42))
    for k, (x, t, h) in enumerate(dati):
        tubo([(x, .710, .098), (x, .600, .070)], .008, spa)
        if t == "s":
            pannello(raccorda([(x, .610 - h), (x + .075, .610 - h), (x + .075, .600), (x - .075, .600), (x - .075, .610 - h), (x, .610 - h)], .060), sal, .056, .020, smusso=.024)
            for j in range(4):
                tubo([(x - .078, .560 - j * (h - .10) / 3, .060), (x, .550 - j * (h - .10) / 3, .081), (x + .078, .560 - j * (h - .10) / 3, .060)], .004, spa)
        elif t == "p":
            pannello(curva([(x, .600 - h), (x + .125, .650 - h), (x + .120, .800 - h), (x + .035, .560 - .06), (x + .060, .560), (x, .605), (x - .060, .560), (x - .035, .500), (x - .120, .800 - h), (x - .125, .650 - h)]), prv, .056, .020, smusso=.022)
        else:
            pannello(ovale(.130, .130, 36), granuloso((.80, .70, .50), (.70, .58, .36), 10, .002, .7), .050, .020, x=x, y=.440, smusso=.022)
    z = pannello(rett(2.86, .640, .03), pittura("bosco", .20, legno=True), .036, .070, y=-.360, filo=pittura("ocra", .06), dentro=.030, spesso=.010, smusso=.008)
    piatta("Lu Pizzicarulu", LOBSTER, 0, -.290, z, 2.10, .290, pittura("panna", .07))
    piatta("salumi · formaggi", LOBSTER, 0, -.545, z, .96, .110, pittura("ocra", .03))


@insegna("tuglie_si_o_no")
def f():
    """Macelleria: due frecce, una di qua e una di là. Ma si entra lo stesso."""
    strada((3.2, 1.45))
    fe = metallo("ferro")
    tubo([(0, -.660, .020), (0, .680, .020)], .030, fe, morbido=False)
    for s, t, c, y in ((-1, "Sì", "bosco", .340), (1, "No", "carminio", -.030)):
        a = freccia(1.50, .400, .26, 1.)
        a = a if s > 0 else [(-x, q) for x, q in a[::-1]]
        z = pannello(largo_(a, -.002), pittura(c, .18, lucido=.4), .026, .050, x=s * .640, y=y, filo=pittura("panna", .04), dentro=.022, spesso=.012, smusso=.005)
        piatta(t, BOWLBY, s * .600, y, z, None, .235, pittura("panna", .05))
        viti(.12, .24, z, metallo("acciaio"), .012, x=s * .02, y=y)
    zo = pannello(ovale(.130, .130, 40), pittura("ocra", .10), .020, .086, y=.155, smusso=.005)
    piatta("o", BOWLBY, 0, .165, zo, None, .110, pittura("nero", .03))
    zt = pannello(rett(1.90, .260, .03), pittura("panna", .14), .024, .052, y=-.440, smusso=.005)
    piatta("carne · fornello", BOWLBY, 0, -.437, zt, 1.50, .130, pittura("nero", .05))


@insegna("tuglie_il_mozzo")
def f():
    """Pizzeria: l'ancora coricata, col mozzo che non s'è visto."""
    strada((3.2, 1.05))
    fe = pittura("notte", .22, lucido=.4)
    pannello(spostata(rett(2.34, .120, .02), .050, 0), fe, .044, .012, smusso=.014)
    pannello(spostata(rett(.110, .600, .04), -1.020, 0), fe, .046, .018, smusso=.014)
    arco = [(.86 + .420 * math.cos(math.radians(g)), .400 * math.sin(math.radians(g))) for g in range(-90, 91, 6)]
    q = riga(arco, .120)
    pannello(q if area(q) > 0 else q[::-1], fe, .046, .015, smusso=.012)
    for s in (-1, 1):
        q = [(.62, s * .400), (.90, s * .250), (.94, s * .500)]
        pannello(q if area(q) > 0 else q[::-1], fe, .050, .020, smusso=.008)
    sagomato(sposta(anello(.115, .115, .036, 36), -1.260, 0), .040, fe, .014, .012)
    tubo([(-1.36, .02, .040), (-1.40, .30, .040), (-1.00, .40, .030), (-.50, .30, .030), (.10, .40, .030), (.52, .36, .030)], .022, corda_())
    z = pannello(rett(1.56, .440, .03), pittura("panna", .22, legno=True), .030, .058, x=-.140, y=-.020, filo=pittura("carminio", .05), dentro=.024, spesso=.010, smusso=.006)
    piatta("Il Mozzo", SHRIK, -.140, .040, z, 1.16, .220, pittura("carminio", .07))
    piatta("forno a legna", SHRIK, -.140, -.140, z, .80, .080, pittura("notte", .03))


@insegna("tuglie_matto_d_arte")
def f():
    """Parrucchiere: la tavolozza del pittore, coi colori ancora freschi e il pennello infilato."""
    strada((3.2, 1.6))
    leg = vero("oak_veneer_01", 1.1, tinge=(.74, .48, .24), forza=.55, luce=1.4, lucido=.3)
    a = curva([(-1.40, .040), (-1.22, .420), (-.70, .640), (0, .690), (.80, .620), (1.30, .340), (1.42, -.060), (1.26, -.420), (.96, -.500), (.70, -.380), (.40, -.420), (-.10, -.600), (-.80, -.560), (-1.24, -.340)])
    bu = spostata(ovale(.110, .080, 30), 1.090, -.250, 30)
    sagomato([a, bu[::-1]], .036, leg, .012, .010)
    z = .048
    r = random.Random(6)
    for k, (x, y, c) in enumerate(((-1.12, .230, "carminio"), (-.80, .450, "arancio"), (-.38, .540, "giallo"), (.06, .570, "verde"), (.50, .540, "azzurro"), (.90, .420, "blu"), (1.18, .180, "viola"))):
        sagomato([curva([(q * math.cos(t), .75 * q * math.sin(t)) for t, q in ((2 * math.pi * j / 9, r.uniform(.090, .130)) for j in range(9))])], .016, plastica(c, .10, 1.), z, .007, x, y)
    tubo([(1.06, -.300, .070), (1.28, -.620, .070)], .018, pittura("carminio", .08), morbido=False)
    piatta("Matto d'Arte", KNEWAVE, -.100, .110, z, 1.70, .280, pittura("notte", .04))
    piatta("taglio · piega", KNEWAVE, -.140, -.250, z, .96, .130, pittura("bordeaux", .03))


@insegna("tuglie_blandino")
def f():
    """Intimo: il cuscino di casa, col bordino e il nome ricamato."""
    strada((3.2, 1.4))
    a = curva([(-1.44, .600), (-.70, .500), (0, .480), (.70, .500), (1.44, .600), (1.34, .28), (1.32, 0), (1.34, -.28), (1.44, -.600), (.70, -.500), (0, -.480), (-.70, -.500), (-1.44, -.600), (-1.34, -.28), (-1.32, 0), (-1.34, .28)])
    z = pannello(a, stoffa((.62, .72, .80)), .100, .010, smusso=.055)
    tubo([(x, y, .050) for x, y in largo_(a, .002)], .013, pittura("panna", .05, lucido=0), chiuso=True, morbido=False)
    for s in (-1, 1):
        for k, g in enumerate((60, 90, 120)):
            sagomato([goccia(0, 0, .170, .050, g)], .0012, pittura("blu", .02, lucido=0), z + .0016 * k, .0002, s * 1.020, -.100)
    piatta("Blandino", PLAYBALL, 0, .080, z, 1.56, .320, pittura("blu", .03, lucido=0), grasso=.004)
    piatta("intimo · pigiami · casa", JOSEFINO, 0, -.245, z, 1.30, .100, pittura("bordeaux", .02, lucido=0), peso=700)


@insegna("tuglie_illillo")
def f():
    """Caffè: a leggerlo in fretta sembra un codice a barre. E allora."""
    strada((3.2, 1.3))
    z = pannello(rett(2.86, 1.10, .05), pittura("panna", .10), .026, .010, smusso=.005)
    ner = pittura("nero", .03, lucido=0)
    r = random.Random(17)
    x = -1.300
    while x < 1.300:
        q = r.choice((.010, .010, .018, .030))
        alto = .900
        if x < -.92 or x > .92:
            scatola(q, alto, .0008, ner, x + q / 2, .030, z, 0)
        x += q + r.choice((.012, .018, .026))
    for t, x, w in (("I", -.760, .085), ("L", -.560, .200), ("L", -.300, .200), ("I", -.100, .085), ("L", .100, .200), ("L", .360, .200), ("O", .650, .270)):
        if t == "I":
            scatola(.075, .452, .0008, ner, x, .110, z, 0)
        else:
            piatta(t, OSWALD, x, .110, z, w, .600, pittura("carminio", .04) if t == "O" else ner, peso=700)
    piatta("espressino · cornetti", "CourierPrime.ttf", 0, -.330, z, 1.50, .110, ner)
    piatta("8 000000 100100", "CourierPrime.ttf", 0, -.482, z, .84, .056, ner)


@insegna("tuglie_mazzimi")
def f():
    """Ferramenta: il metro a nastro, tirato fuori fino a dove arriva."""
    strada((3.2, 1.35))
    gia = pittura("giallo", .10, lucido=.4)
    zn = pannello(rett(1.92, .300, .01), gia, .012, .040, x=.460, y=-.360, smusso=.003)
    ner = pittura("nero", .02)
    for k in range(47):
        scatola(.005 if k % 5 else .008, .050 if k % 5 else .090, .0008, ner, -.440 + .040 * k, -.255 if k % 5 else -.275, zn, 0)
    pannello(rett(.040, .420, .01), metallo("acciaio"), .050, .020, x=1.420, y=-.380, smusso=.005)
    a = raccorda([(-1.00, -.560), (-.36, -.560), (-.36, .20), (-.56, .560), (-1.42, .560), (-1.42, -.560), (-1.00, -.560)], .12)
    zc = pannello(a, plastica("carminio", .2, .7), .110, .010, smusso=.034)
    zt = pannello(ovale(.390, .390, 60), pittura("nero", .10), .006, zc, x=-.910, y=.030, smusso=.002)
    sagomato(sposta(anello(.375, .375, .016, 60), -.910, .030), .001, pittura("giallo", .02), zt, .0002)
    piatta("5 m", BOWLBY, -.910, .030, zt, None, .190, pittura("giallo", .03))
    scritta("Mazzimi", BOWLBY, .570, .200, .012, 1.66, .330, pittura("carminio", .10), d=.026, smusso=.002)
    piatta("ferramenta · casalinghi", OSWALD, .480, -.425, zn, 1.44, .115, ner, peso=700)


@insegna("tuglie_tona")
def f():
    """Ottica: la tabella dell'oculista. Fino a dove arriva a leggere?"""
    strada((3.2, 1.7))
    z = pannello(rett(2.60, 1.50, .02), pittura("panna", .08), .030, .010, orlo=metallo("alluminio"), smusso=.004)
    ner = pittura("nero", .02, lucido=0)
    piatta("T  O  N  A", ALFA, 0, .400, z, 1.90, .400, ner)
    piatta("O C C H I A L I", ALFA, 0, .030, z, 1.50, .170, ner)
    piatta("L E N T I", ALFA, 0, -.225, z, .72, .115, ner)
    piatta("S E   L E G G E T E   F I N   Q U I", ALFA, 0, -.405, z, 1.10, .062, ner)
    piatta("S T A T E   B E N E   E   P O T E T E   A N D A R E", ALFA, 0, -.525, z, 1.10, .040, ner)
    for y, c in ((.150, "verde"), (-.125, "carminio")):
        scatola(2.20, .014, .0008, pittura(c, 0), 0, y, z, 0)


@insegna("tuglie_pianetarredo")
def f():
    """Arredamento: un pianeta di legno con l'anello, e ci gira attorno una poltrona."""
    strada((3.2, 1.7))
    leg = vero("smoked_walnut_veneer", .9, tinge=(.50, .27, .12), forza=.6, luce=1.3, lucido=.4)
    pannello(poligono(80, .700), leg, .080, .010, smusso=.050)
    for y, q in ((.38, .030), (.24, .016), (-.34, .024), (-.48, .040)):
        ritaglia([spostata(rett(2, q), 0, y)], poligono(80, .700), pittura("crema", .20), .0880, .0012, -.055)
    f_ = lambda a, b: [spostata([p], 0, 0, 7)[0] for p in ovale(a, b, 120)]
    sagomato([f_(1.44, .330), f_(1.36, .275)[::-1]], .020, metallo("ottone", .2, .15, .3), .060, .008)
    z = pannello(f_(1.28, .235), pittura("notte", .12, lucido=.5), .020, .092, smusso=.006)
    piatta("Pianetarredo", LILITA, -.008, .055, z, 1.90, .190, pittura("panna", .05), gradi=7)
    piatta("mobili · arredo", LILITA, .018, -.130, z, .90, .078, pittura("ocra", .02), gradi=7)
    pol = fusa(spostata(rett(.300, .150, .03), 0, -.02), spostata(rett(.200, .220, .05), 0, .09), spostata(rett(.070, .150, .03), -.150, .02), spostata(rett(.070, .150, .03), .150, .02), tondo=.006)
    pannello(pol, stoffa("arancio"), .040, .020, x=1.120, y=.560, gradi=-14, smusso=.012)
    for x, y, q in ((-1.20, .50, .030), (-.90, .66, .018), (-1.10, -.56, .022), (1.02, -.54, .030), (1.34, -.36, .016)):
        sagomato([[(q * (1.4 if k % 2 == 0 else .5) * math.cos(math.radians(45 * k)), q * (1.4 if k % 2 == 0 else .5) * math.sin(math.radians(45 * k))) for k in range(8)]], .010, pittura("ocra", .05), .008, .002, x, y)


@insegna("tuglie_la_bottega_dei_notai")
def f():
    """Market: l'atto notarile, con la carta da bollo, la firma e la ceralacca. Per due etti di mortadella."""
    strada((3.2, 1.65))
    a = rotta(2.80, 1.36, .008, .05, 5)
    z = pannello(a, pittura((.80, .70, .50), .14, lucido=0), .016, .012, smusso=.003)
    ner = pittura("cacao", .05, lucido=0)
    sagomato([rett(2.60, 1.16, .01), rett(2.585, 1.145, .01)[::-1]], .0008, ner, z, .0001)
    piatta("L'anno duemilaventisei, addì ogni giorno, compare", CAVEAT, 0, .465, z, 2.10, .085, ner)
    piatta("La Bottega", BERK, 0, .245, z, 1.50, .240, pittura("bordeaux", .05), grasso=.002)
    piatta("dei Notai", BERK, 0, -.040, z, 1.24, .230, pittura("bordeaux", .05), grasso=.002)
    piatta("alimentari · casa", BERK, 0, -.265, z, .96, .105, ner)
    piatta("letto, confermato e affettato", CAVEAT, -.420, -.450, z, 1.36, .105, ner)
    r = random.Random(3)
    cer = plastica("carminio", .16, .9)
    pannello(curva([((.190 + r.uniform(-.025, .025)) * math.cos(2 * math.pi * k / 13), (.190 + r.uniform(-.025, .025)) * math.sin(2 * math.pi * k / 13)) for k in range(13)]), cer, .026, z, x=1.020, y=-.420, smusso=.010)
    sagomato(sposta(anello(.130, .130, .014, 40), 1.020, -.420), .006, cer, z + .025, .002)
    figura_("ham-shank", 1.020, -.420, z + .025, .150, cer, d=.006)
    for s in (-1, 1):
        sagomato([[(1.020 + s * .02, -.56), (1.020 + s * .10, -.56), (1.020 + s * .13, -.76), (1.020 + s * .07, -.72), (1.020 + s * .02, -.76)][::s]], .006, plastica("bordeaux"), z - .004 + .002 * s, .001)


@insegna("tuglie_voglia_di_ciccia")
def f():
    """Macelleria: il pensierino fisso, dentro la nuvoletta dei fumetti."""
    strada((3.2, 1.7))
    nu = [spostata(ovale(q, q * .86, 40), x, y) for x, y, q in ((-1.02, .16, .36), (-.62, .40, .40), (-.06, .46, .42), (.50, .42, .42), (1.00, .20, .38), (.70, -.14, .38), (.14, -.20, .38), (-.44, -.18, .38), (-.90, -.10, .30))]
    a = fusa(*nu, spostata(rett(1.8, .5), 0, .10), tondo=.02)
    z = pannello(a, plastica("bianco", .25, .5), .036, .012, smusso=.010)
    filetto(a, .030, .016, plastica("nero"), z)
    for x, y, q in ((-.86, -.560, .110), (-1.12, -.700, .065)):
        zz = pannello(ovale(q * 1.3, q, 40), plastica("bianco", .25, .5), .036, .012, x=x, y=y, smusso=.008)
        sagomato(sposta(anello(q * 1.3 - .022, q - .022, .014, 40), x, y), .0008, plastica("nero"), zz, .0001)
    piatta("Voglia di", LOBSTER, 0, .440, z, 1.10, .200, pittura("nero", .04))
    piatta("Ciccia", LOBSTER, 0, .130, z, 1.40, .360, pittura("carminio", .05))
    piatta("carni fresche", LOBSTER, 0, -.225, z, .92, .120, pittura("nero", .02))


@insegna("tuglie_stretto_21")
def f():
    """Bar: due carte e fa ventuno, tenute strette."""
    strada((3.2, 1.5))
    for x, g, v, sm, c, zz in ((-1.120, 9, "A", "cuori", "carminio", .010), (-.700, -7, "K", "picche", "nero", .024)):
        zc = pannello(rett(.720, 1.10, .06), pittura("panna", .08, lucido=.5), .010, zz, x=x, y=0, gradi=g, smusso=.002)
        m = pittura(c, .02)
        for s in (-1, 1):
            q = spostata([(s * -.250, s * .400)], x, 0, g)[0]
            piatta(v, ALFA, q[0], q[1], zc, None, .150, m, gradi=g + (0 if s > 0 else 180))
        cuo = fusa(spostata(poligono(30, .098), -.082, .060), spostata(poligono(30, .098), .082, .060), [(-.166, .010), (.166, .010), (0, -.190)][::-1], tondo=.004)
        if sm == "picche":
            cuo = fusa([(-a, -b) for a, b in cuo], [(-.020, .0), (.020, .0), (.070, -.210), (-.070, -.210)][::-1], tondo=.004)
        sagomato([spostata(cuo, x, 0, g)], .0009, m, zc, .0001)
    z = pannello(rett(1.86, .800, .05), pittura("bosco", .14, lucido=.2), .036, .044, x=.500, filo=pittura("oro", .04), dentro=.030, spesso=.010, smusso=.008)
    piatta("Stretto", OSWALD, .240, .080, z, 1.00, .330, pittura("panna", .05), peso=700)
    piatta("21", ALFA, 1.080, .080, z, None, .330, pittura("giallo", .05))
    piatta("cocktail · stuzzichini", OSWALD, .500, -.240, z, 1.30, .110, pittura("ocra", .02), peso=600)


@insegna("tuglie_sfumatura")
def f():
    """Barbiere: la macchinetta per i capelli, coricata, col filo."""
    strada((3.2, 1.25))
    cro = metallo("cromo", .16, .1, .15)
    a = coricato([(-1.10, .200), (-.80, .250), (.20, .270), (.70, .310), (1.02, .330)])
    z = pannello(a, plastica("notte", .15, .9), .090, .010, smusso=.034)
    pannello([(1.00, -.330), (1.20, -.360), (1.20, .360), (1.00, .330)], cro, .070, .014, smusso=.010)
    for k in range(17):
        sagomato([[(1.19, -.352 + .044 * k - .012), (1.36, -.352 + .044 * k - .005), (1.36, -.352 + .044 * k + .005), (1.19, -.352 + .044 * k + .012)]], .030, cro, .040, .002)
    tubo([(-1.08, 0, .050), (-1.30, .02, .050), (-1.42, -.20, .040), (-1.26, -.46, .030), (-.70, -.52, .030), (.30, -.48, .030)], .020, plastica("nero"))
    for k, c in enumerate(((.05, .05, .06), (.16, .16, .18), (.32, .32, .34), (.52, .52, .53), (.74, .74, .72))):
        scatola(.052, .400, .0010, liscio(c, .4, .3, 0), .680 + .054 * k, 0, z, 0)
    piatta("Sfumatura", PAYTONE, -.260, .055, z + .001, 1.42, .230, pittura("panna", .04))
    piatta("taglio · barba", PAYTONE, -.260, -.145, z + .001, .80, .090, pittura("azzurro", .02))


@insegna("tuglie_liquida")
def f():
    """Pasticceria: la sac à poche coricata, con la crema che esce a ricci."""
    strada((3.2, 1.3))
    cre = granuloso((.92, .76, .40), (.86, .66, .28), 6, .001, .35)
    for k in range(5):
        sagomato([ovale(.105 - .010 * k, .150 - .016 * k, 30)], .060 - .004 * k, cre, .014, .026, .960 + .105 * k, -.030 * k)
    pannello([(.700, -.130), (.900, -.070), (.900, .070), (.700, .130)], metallo("cromo", .15, .1, .1), .070, .020, smusso=.012)
    a = curva([(-1.10, -.440), (-.40, -.380), (.20, -.270), (.72, -.150), (.72, .150), (.20, .270), (-.40, .380), (-1.10, .440), (-1.16, .20), (-1.13, 0), (-1.16, -.20)])
    z = pannello(a, stoffa("cipria"), .080, .012, smusso=.034)
    r = random.Random(5)
    pannello(curva([(-1.12, -.200), (-1.30, -.330), (-1.43, -.300), (-1.38, -.10), (-1.44, .05), (-1.39, .22), (-1.42, .36), (-1.28, .330), (-1.12, .200)]), stoffa("cipria"), .050, .012, smusso=.016)
    tubo([(-1.140, -.230, .060), (-1.145, 0, .092), (-1.140, .230, .060)], .022, corda_())
    piatta("Liquida", LOBSTER, -.360, .060, z, 1.24, .290, pittura("bordeaux", .04, lucido=0))
    piatta("pasticciotti · dolci salentini", LOBSTER, -.400, -.185, z, 1.14, .090, pittura("cacao", .02, lucido=0))


@insegna("tuglie_dolce_vite")
def f():
    """Pasticceria: una vite di zucchero, rosa e bianca. Dolce, la vite."""
    strada((3.2, 1.05))
    ro, bi = liscio(col("fucsia"), .10, 1., 0), liscio(col("panna"), .10, 1., 0)
    a = coricato([(-.98, .270), (.86, .270), (1.42, .010)], False)
    z = pannello(largo_(a, -.002), bi, .070, .012, smusso=.012)
    ritaglia([[(x, -.40), (x + .110, -.40), (x + .240, .40), (x + .130, .40)] for x in [-1.24 + .236 * k for k in range(12)]], a, ro, z - .0006, .0050, -.013)
    pannello(raccorda([(-1.20, -.420), (-.98, -.300), (-.98, .300), (-1.20, .420), (-1.42, .30), (-1.44, 0), (-1.42, -.30), (-1.20, -.420)], .05), ro, .100, .010, smusso=.034)
    scatola(.030, .420, .0015, bi, -1.270, 0, .1095, 0)
    zt = pannello(cartiglio(1.62, .430), pittura("panna", .06), .010, z + .004, x=-.060, smusso=.002, filo=pittura("bordeaux", .03), dentro=.022, spesso=.008)
    piatta("Dolce Vite", LOBSTER, -.060, .050, zt, 1.20, .200, pittura("bordeaux", .04))
    piatta("torte · pasta di mandorla", LOBSTER, -.060, -.125, zt, 1.00, .076, pittura("cacao", .02))


@insegna("tuglie_zia_carmela")
def f():
    """Trattoria: la presina all'uncinetto di zia, col suo anello per appenderla. Guai a chi la usa."""
    strada((3.2, 1.55))
    lan = [stoffa(c, .12) for c in ("carminio", "panna", "ocra", "carminio")]
    sagomato(sposta(anello(.110, .110, .040, 36), 0, .640), .024, lan[0], .010, .010)
    onda_ = lambda a, b, n, q: [((a + q * math.cos(n * t)) * math.cos(t), (b + q * math.cos(n * t)) * math.sin(t)) for t in (2 * math.pi * k / 480 for k in range(480))]
    for k, (a, b) in enumerate(((1.39, .600), (1.27, .510), (1.17, .430))):
        z = pannello(onda_(a, b, 40, .028), lan[k], .018, .010 + .016 * k, y=-.060, smusso=.006)
    z = pannello(ovale(1.06, .350, 100), stoffa("panna", .14), .010, z, y=-.060, smusso=.004)
    O.cuciti(spostata(ovale(1.02, .315, 100), 0, -.060), plastica("carminio", .7, 0), z, .050, .005)
    piatta("Zia Carmela", LECKERLI, 0, .000, z, 1.56, .240, pittura("carminio", .03, lucido=0))
    piatta("antipasti · primi · dolci", LECKERLI, 0, -.225, z, 1.12, .092, pittura("cacao", .02, lucido=0))


@insegna("tuglie_oligini")
def f():
    """Ristorante: la parete della grotta, con le mani e i cacciatori in ocra. La cucina salentina parte da lì."""
    strada((3.2, 1.55))
    roc = vero("sandstone_cracks", 1.6, tinge=(.66, .52, .36), forza=.85, luce=1.2)
    a = largo_(rotta(2.84, 1.28, .034, .11, 9), 0)
    z = pannello(a, roc, .060, .010, smusso=.010)
    oc = sbiadito((.38, .085, .030), (.60, .46, .30), .18, 14)
    def mano(x, y, q, g, s):
        d = [spostata(ovale(.085, .095, 24), 0, 0)]
        for k, (gx, l) in enumerate(((118, .20), (100, .235), (84, .240), (66, .205))):
            c, sn = math.cos(math.radians(gx)), math.sin(math.radians(gx))
            d.append(riga([(.05 * c, .05 * sn), (l * c, l * sn)], .038))
        d.append(riga([(.03, -.02), (.165, .050)], .040))
        m = fusa(*d, tondo=.010)
        sagomato([spostata([(s * u * q, v * q) for u, v in (m if s > 0 else m[::-1])], x, y, g)], .0008, oc, z, .0001)
    mano(-1.080, .200, 1.15, 14, 1)
    mano(-1.100, -.320, 1.0, -8, -1)
    mano(1.110, .260, 1.05, -12, -1)
    def omino(x, y, q):
        sagomato([fusa(spostata(poligono(16, .030), 0, .170), riga([(0, .15), (0, 0)], .022), riga([(0, 0), (-.06, -.13)], .020), riga([(0, 0), (.07, -.12)], .020), riga([(-.10, .06), (0, .10), (.12, .11)], .018), tondo=.003)], .0008, oc, z, .0001, x, y)
        sagomato([riga([(.12 + .05 * math.sin(math.radians(g)), .11 + .11 * math.cos(math.radians(g))) for g in range(0, 181, 15)], .010)], .0008, oc, z, .0001, x, y)
    omino(.880, -.330, 1)
    omino(1.180, -.360, 1)
    piatta("Origini", BERK, 0, .080, z, 1.34, .360, oc, grasso=.004)
    piatta("cucina salentina", BERK, 0, -.250, z, .98, .125, oc)


@insegna("tuglie_casa_e_corredo")
def f():
    """Arredamento: la cassapanca del corredo aperta, con le lenzuola piegate e la lavanda."""
    strada((3.2, 1.75))
    noc = vero("smoked_walnut_veneer", 1., tinge=(.36, .19, .085), forza=.65, luce=1.3, lucido=.35)
    pannello(raccorda([(0, .28), (1.38, .28), (1.38, .70), (1.10, .80), (-1.10, .80), (-1.38, .70), (-1.38, .28), (0, .28)], .04), noc, .030, .008, smusso=.010)
    for k, (c, w) in enumerate((("panna", 2.50), ("celeste", 2.40), ("panna", 2.46), ("cipria", 2.34), ("panna", 2.42))):
        zz = pannello(rett(w, .092, .040), stoffa(c), .060, .024 + .001 * k, y=.080 + .088 * k, smusso=.022)
        if k % 2 == 0:
            scatola(w - .10, .010, .002, plastica("azzurro", .6, 0), 0, .070 + .088 * k, zz - .001, .0005)
    for k in range(7):
        g = 60 + 10 * k
        tubo([(.60, .500, .096), (.60 + .28 * math.cos(math.radians(g)), .50 + .28 * math.sin(math.radians(g)), .096)], .006, pittura("salvia", 0))
        sagomato([ovale(.060, .022, 14)], .016, granuloso((.34, .20, .58), (.24, .12, .44), 40, .003, .9), .092 + .0012 * k, .005, .60 + .28 * math.cos(math.radians(g)), .50 + .28 * math.sin(math.radians(g)), g)
    z = pannello(rett(2.86, .800, .03), noc, .080, .020, y=-.400, smusso=.014)
    sagomato([spostata(rett(2.62, .580, .02), 0, -.400), spostata(rett(2.58, .540, .02), 0, -.400)[::-1]], .008, noc, z, .003)
    zs = pannello(scudo(.170, .180), metallo("ottone"), .008, z + .006, y=-.060, smusso=.003)
    sagomato([fusa(spostata(poligono(16, .018), 0, -.040), [(-.007, -.04), (-.016, -.100), (.016, -.100), (.007, -.04)], tondo=.001)], .0008, pittura("nero", 0), zs, .0001)
    piatta("Casa e Corredo", YESEVA, 0, -.370, z, 2.10, .235, pittura("bordeaux", .06))
    piatta("mobili · arredo", YESEVA, 0, -.590, z, .84, .090, pittura("cacao", .03))


costruisci_tutte()
