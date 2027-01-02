"""Le insegne di Nardò, sesta parte (novantunesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_pino_c_e")
def f():
    """Abbigliamento: il pinetto profumato, quello dello specchietto. Pino c'è, e si sente appena apri lo sportello."""
    strada((3.2, 1.6))
    ve = liscio(col("bosco"), .75, .2, .04)
    a = [(1.44, 0), (.84, -.40), (.92, -.22), (.18, -.60), (.26, -.42), (-.72, -.74), (-.66, -.18), (-1.10, -.18), (-1.10, .18), (-.66, .18), (-.72, .74), (.26, .42), (.18, .60), (.92, .22), (.84, .40)]
    a = raccorda(a + [a[0]], .035)[:-1]
    z = pannello(verso_su(a), ve, .050, .020, smusso=.010)
    sagomato([largo_(verso_su(a), -.045), largo_(verso_su(a), -.062)[::-1]], .001, pittura("crema", .04), z, .0002)
    sagomato([cerchio(.034, 24)], .004, liscio((.05, .04, .03), .9, 0, 0), z, .0005, 1.28, 0)
    tubo([(1.28, 0, z + .01), (1.38, .20, .050), (1.44, .50, .040), (1.38, .76, .030)], .010, corda_((.9, .86, .74)))
    piatta("Pino", LOBSTER, -.260, .060, z + .001, .74, .360, pittura("crema", .03))
    piatta("c'è", LOBSTER, .460, .060, z + .001, .56, .340, pittura("giallo", .03))
    piatta("moda · accessori", JOSEFINO, -.220, -.320, z + .001, .84, .120, pittura("crema", .03), peso=700)


@insegna("nardo_pizze_dovizie")
def f():
    """Pizzeria: la cornucopia dell'abbondanza, che versa spicchi. I calzoni sono in fondo, bisogna scavare."""
    strada((3.2, 1.6))
    vi = vero("oak_veneer_01", .6, luce=.85)
    for k in range(11):
        t = k / 10
        x, y = -1.40 + 1.20 * t, .52 - 1.02 * t ** 1.6 + .10 * t
        q = .050 + .360 * t ** 1.25
        g = -20 - 20 * t if k < 7 else -34 + 26 * (t - .6) * 2
        sagomato([spostata(ovale(.085, q, 40), x, y + .10, g)], .060 + .010 * k, vi, .012 + .002 * k, .028)
    sagomato([spostata(ovale(.100, .430, 60), -.180, .100 - .05, -12)], .030, vero("dark_wood", .5, luce=1.3), .140, .014)
    cr, mo = liscio(tinta("#c98a42"), .6, .4, .03), liscio(tinta("#ffe9a8"), .4, .5, .02)
    for k, (x, y, g, q) in enumerate(((.10, .36, 100, .44), (.14, .02, 70, .46), (.06, -.34, 48, .44), (.50, .24, 118, .40), (.52, -.22, 84, .44), (.86, -.46, 60, .40))):
        R_ = lambda a: [(x + u * math.cos(math.radians(g)) - v * math.sin(math.radians(g)), y + u * math.sin(math.radians(g)) + v * math.cos(math.radians(g))) for u, v in a]
        zz = .060 + .016 * (k % 3) + .03 * (k < 3)
        sagomato([verso_su(R_(raccorda([(-q * .32, q * .40), (q * .32, q * .40), (0, -q * .55), (-q * .32, q * .40)], .015)[:-1]))], .030, mo, zz, .006)
        sagomato([verso_su(R_([(a, b + q * .41) for a, b in rett(q * .72, .075, .034)]))], .050, cr, zz, .020)
        for u, v in ((-.10, .18), (.10, .22), (0, -.10)):
            c_ = R_([(u * q, v * q)])[0]
            sagomato([cerchio(.062 * q / .44 * .8, 20)], .006, liscio(col("carminio"), .3, .6, .02), zz + .030, .002, *c_)
    scritta("Pizze &", LOBSTER, .880, .580, .012, 1.10, .300, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    scritta("Dovizie", LOBSTER, -.970, -.460, .012, .96, .330, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("calzoni", JOSEFINO, 1.140, .080, .66, .170, pittura("bosco", .05), peso=700)


@insegna("nardo_dribring_sport")
def f():
    """Abbigliamento: i birilli dell'allenamento, e il pallone che li ha dribblati tutti. Tranne l'ultimo, che è il palo."""
    strada((3.2, 1.6))
    sagomato([rett(2.96, .440, .03)], .016, granuloso((.16, .45, .18), (.11, .36, .13), 30, .010, .95), .010, .003, 0, -.530)
    bi = liscio(col("bianco"), .6, .4, .01)
    X = (-1.10, -.52, .06, .64)
    pt = [(-1.46, -.55, .032)]
    for k, x in enumerate(X):
        pt += [(x, -.53 + (.16 if k % 2 == 0 else -.19), .034 if k % 2 == 0 else .150), (x + .29, -.53, .060)]
    c = curva([p[:2] for p in pt], False, 10)
    for k in range(0, len(c) - 3, 4):
        g = math.degrees(math.atan2(c[k + 2][1] - c[k][1], c[k + 2][0] - c[k][0]))
        sagomato([rett(.070, .022, .008)], .004, bi, .027, .001, (c[k][0] + c[k + 2][0]) / 2, (c[k][1] + c[k + 2][1]) / 2, g)
    ar = liscio(tinta("#f0641e"), .4, .5, .03)
    for x in X:
        sagomato([rett(.340, .060, .02)], .100, ar, .028, .012, x, -.560)
        sagomato([verso_su(raccorda([(x - .120, -.53), (x + .120, -.53), (x + .030, -.10), (x - .030, -.10), (x - .120, -.53)], .015)[:-1])], .090, ar, .034, .024)
        sagomato([verso_su([(x - .082, -.38), (x + .082, -.38), (x + .060, -.28), (x - .060, -.28)])], .096, bi, .034, .008)
    bx, by = 1.200, -.420
    sagomato([cerchio(.200, 60)], .140, liscio(col("bianco"), .25, .8, .03), .040, .080, bx, by)
    ne = pittura("nero", .03)
    sagomato([poligono(5, .072, 90)], .002, ne, .180, .0005, bx, by)
    for k in range(5):
        g = math.radians(90 + 72 * k)
        tubo([(bx + .07 * math.cos(g), by + .07 * math.sin(g), .180), (bx + .13 * math.cos(g), by + .13 * math.sin(g), .172)], .005, ne, morbido=False)
    scritta("Dribbling", RACING, -.460, .420, .012, 1.90, .400, liscio(col("blu"), .2, .7, .04), d=.042, smusso=.006)
    scritta("SPORT", RACING, 1.060, .400, .012, .80, .270, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.005)
    sul_muro("moda donna · uomo", JOSEFINO, 0, .080, 1.80, .160, pittura("bosco", .05), peso=700)


@insegna("nardo_intersper")
def f():
    """Supermercato: il nastro della cassa col divisorio. La spesa di qua è la tua, quella di là te la guardi e basta."""
    strada((3.2, 1.3))
    sagomato([rett(2.96, .620, .04)], .030, liscio((.055, .055, .06), .7, .2, .05), .010, .010, 0, -.320)
    for k in range(14):
        sagomato([rett(.008, .60, .002)], .002, liscio((.12, .12, .13), .6, .2, 0), .040, .0005, -1.36 + .21 * k, -.320)
    le = [liscio(col(c), .25, .7, .03) for c in ("carminio", "giallo", "blu", "bosco")]
    sagomato([rett(.250, .480, .03)], .100, le[1], .030, .018, -1.240, .170)
    sagomato([rett(.250, .180, .01)], .102, liscio(col("bianco"), .4, .5, .02), .030, .012, -1.240, .170)
    sagomato([rett(.180, .400, .05)], .100, le[3], .030, .040, -.980, .130)
    sagomato([rett(.070, .110, .02)], .070, le[3], .040, .014, -.980, .370)
    sagomato([rett(.160, .300, .03)], .100, metallo("alluminio", .15), .030, .030, -.770, .080)
    sagomato([rett(.162, .180, .01)], .102, le[0], .030, .030, -.770, .080)
    for x, c in ((.98, 2), (1.26, 0)):
        sagomato([rett(.240, .360 if c else .30, .03)], .100, le[c], .030, .018, x, .110 if c else .080)
        sagomato([cerchio(.070, 30)], .104, liscio(col("crema"), .4, .5, .02), .030, .010, x, .110)
    borchia(.760, .030, .060, .090, liscio(col("arancio"), .5, .4, .02))
    borchia(.660, .0, .060, .080, liscio(col("arancio"), .5, .4, .02))
    z = pannello(rett(2.50, .380, .03), liscio(col("bianco"), .2, .8, .03), .150, .030, y=-.290, smusso=.016)
    piatta("INTERSPER", ARCHIVO, 0, -.235, z + .002, 1.90, .210, pittura("blu", .03))
    piatta("spesa di tutti i giorni", JOSEFINO, 0, -.405, z + .002, 1.50, .100, pittura("carminio", .03), peso=700)


@insegna("nardo_il_antico_forno")
def f():
    """Panificio: il pane di Pompei, a otto spicchi, sfornato nel 79 dopo Cristo. Un po' bruciacchiato, ma croccante."""
    strada((3.2, 1.6))
    cr, sc = granuloso((.36, .20, .10), (.20, .10, .05), 18, .014, .85), liscio((.10, .05, .03), .9, 0, 0)
    a = [(1.44 * math.cos(t) * (1 + .015 * math.sin(8 * t + 1)), .74 * math.sin(t) * (1 + .02 * math.cos(8 * t))) for t in [2 * math.pi * k / 120 for k in range(120)]]
    n = 8
    for k in range(n):
        t0, t1 = 2 * math.pi * (k + .03) / n + .2, 2 * math.pi * (k + .97) / n + .2
        p = [(.06 * math.cos((t0 + t1) / 2), .04 * math.sin((t0 + t1) / 2))]
        for j in range(15):
            t = t0 + (t1 - t0) * j / 14
            r_ = 1 - .05 * abs(2 * j / 14 - 1) ** 3
            p.append((1.45 * r_ * math.cos(t), .745 * r_ * math.sin(t)))
        sagomato([verso_su(p)], .100, cr, .014 + .0005 * k, .034)
    sagomato([verso_su(largo_(a, -.10))], .060, sc, .012, .004)
    zc = pannello(ovale(1.06, .440, 80), granuloso((.62, .38, .18), (.46, .26, .11), 22, .008, .85), .030, .112, smusso=.014)
    piatta("L'Antico", CINZEL, 0, .200, zc + .001, 1.00, .210, pittura("nero", .04), grasso=.008)
    piatta("FORNO", CINZEL, 0, -.060, zc + .001, 1.40, .260, pittura("nero", .04), grasso=.010)
    piatta("pane · friselle · pizzi", JOSEFINO, 0, -.290, zc + .001, 1.20, .110, pittura("bordeaux", .02), peso=700)


@insegna("nardo_ofelia")
def f():
    """Profumeria: la coroncina di fiori che galleggia sul fiume. Ofelia è uscita dall'acqua, e le serviva solo un buon bagnoschiuma."""
    strada((3.2, 1.6))
    z = pannello(verso_su(curva([(-1.46, .0), (-1.30, .50), (-.70, .70), (.10, .66), (.80, .74), (1.36, .48), (1.47, .0), (1.30, -.50), (.70, -.72), (-.10, -.66), (-.90, -.74), (-1.38, -.46)], True, 9)), liscio(tinta("#5fa39a"), .06, .98, .01), .030, .012, smusso=.010)
    for x, y, l in ((-1.20, .40, .30), (1.14, .46, .30), (1.16, -.48, .34), (-1.16, -.46, .30), (.0, .60, .2)):
        tubo([(x - l / 2, y, z + .001), (x - l / 6, y + .02, z + .001), (x + l / 6, y - .01, z + .001), (x + l / 2, y + .012, z + .001)], .008, liscio(tinta("#cdeae4"), .2, .8, 0))
    r = random.Random(3)
    n = 26
    for k in range(n * 2):
        t = math.pi * k / n + .05
        x, y = 1.16 * math.cos(t), .470 * math.sin(t)
        sagomato([goccia(x, y, .19, .080, math.degrees(t) + r.choice((60, -60, 120, 0, 180)))], .010, liscio(col(("bosco", "salvia", "verde")[k % 3]), .5, .4, .02), .050 + .0015 * (k % 9), .003)
    for k in range(18):
        t = 2 * math.pi * k / 18
        x, y = 1.16 * math.cos(t), .470 * math.sin(t)
        c = ("crema", "viola", "rosa", "lilla", "carminio", "giallo")[k % 6]
        q = .090 + .020 * (k % 3 == 0)
        for j in range(6):
            sagomato([goccia(x, y, q, q * .7, 60 * j + 11 * k)], .012, liscio(col(c), .5, .4, .01), .072 + .002 * (j % 2), .004)
        borchia(x, y, .084, .026, liscio(col("giallo" if c != "giallo" else "marrone"), .5, .4, 0))
    piatta("Ofelia", PLAYBALL, 0, .080, z + .002, 1.34, .420, pittura("crema", .02), grasso=.006)
    piatta("cosmesi · profumi", JOSEFINO, 0, -.230, z + .002, 1.24, .125, pittura("crema", .02), peso=700)


@insegna("nardo_da_gabriello")
def f():
    """Pizzeria: il dischetto che si accende e vibra quando la pizza è pronta. L'annuncio, da sempre, lo porta Gabriello."""
    strada((3.2, 1.6))
    for s in (-1, 1):
        for k in range(3):
            tubo([(s * (1.20 + .10 * k) * math.cos(t), (.50 + .09 * k) * math.sin(t) * 1.0, .030) for t in [math.radians(-22 + 4 * j) for j in range(12)]], .020, liscio(col("carminio"), .3, .7, .02))
    e = ovale(1.14, .740, 110)
    z = pannello(e, liscio((.05, .05, .055), .25, .8, .03), .120, .014, smusso=.040)
    for k in range(26):
        t = 2 * math.pi * k / 26
        sagomato([cerchio(.032, 20)], .014, acceso((1., .12, .06), 1.5) if k % 2 else liscio(tinta("#5a0f0c"), .1, .9, 0), z - .004, .005, 1.030 * math.cos(t), .630 * math.sin(t))
    zc = pannello(ovale(.930, .530, 100), liscio(col("crema"), .3, .6, .03), .010, z - .002, smusso=.003)
    piatta("Da", LOBSTER, 0, .340, zc + .001, .50, .200, pittura("bordeaux", .03))
    piatta("Gabriello", LOBSTER, 0, .060, zc + .001, 1.50, .330, pittura("carminio", .03))
    piatta("pizze · calzoni", JOSEFINO, 0, -.240, zc + .001, 1.10, .145, pittura("bosco", .03), peso=700)


@insegna("nardo_la_bigne")
def f():
    """Pasticceria: il bignè tagliato in due, che la crema non ci sta più dentro. Al maschile o al femminile, non si offende."""
    strada((3.2, 1.6))
    pa = granuloso((.80, .52, .22), (.62, .36, .12), 9, .022, .7)
    so = verso_su(curva([(-1.26, .04), (-1.34, .30), (-1.06, .56), (-.60, .62), (-.20, .74), (.30, .70), (.70, .62), (1.10, .54), (1.34, .28), (1.26, .04), (.5, .0), (-.5, .0)], True, 8))
    gi = verso_su(curva([(-1.24, -.34), (-.5, -.28), (.5, -.28), (1.24, -.34), (1.20, -.58), (.80, -.72), (0, -.75), (-.80, -.72), (-1.20, -.58)], True, 8))
    cm = liscio(tinta("#ffeaa6"), .3, .7, .01)
    for k in range(11):
        sagomato([ovale(.175, .170, 40)], .110, cm, .020 + .002 * (k % 3), .070, -1.18 + .236 * k, -.165 + .02 * (k % 2))
    pannello(gi, pa, .110, .012, smusso=.050)
    z = pannello(so, pa, .130, .012, smusso=.060)
    zg = pannello(verso_su(curva([(-1.10, .22), (-1.16, .36), (-.90, .50), (-.20, .66), (.40, .62), (.96, .48), (1.18, .32), (1.08, .18), (.90, .10), (.70, .17), (.45, .08), (.15, .15), (-.15, .07), (-.45, .15), (-.75, .08), (-.95, .17)], True, 7)), liscio(tinta("#5a2d14"), .06, .98, .01), .016, z - .006, smusso=.007)
    piatta("La Bignè", LOBSTER, 0, .360, zg + .001, 1.50, .330, pittura("crema", .02))
    piatta("pasticciotti", JOSEFINO, -.540, -.520, .124, .96, .140, pittura("bordeaux", .03), peso=700)
    piatta("dolci salentini", JOSEFINO, .580, -.520, .124, 1.00, .140, pittura("bordeaux", .03), peso=700)


@insegna("nardo_offica")
def f():
    """Copisteria: la cucitrice d'ufficio, pesante, di ferro. Tiene insieme i fogli, e anche l'ufficio."""
    strada((3.2, 1.1))
    ro, ac = liscio(col("carminio"), .2, .8, .04), metallo("alluminio", .15, .1, .2)
    sagomato([verso_su(raccorda([(-1.46, -.50), (1.46, -.50), (1.46, -.40), (1.30, -.34), (-1.30, -.34), (-1.46, -.40), (-1.46, -.50)], .03)[:-1])], .130, liscio((.06, .06, .065), .4, .5, .03), .012, .014)
    sagomato([verso_su([(-1.34, -.34), (-1.34, .06), (-1.10, .10), (-.90, -.34)])], .090, ac, .012, .010)
    sagomato([spostata(rett(2.60, .110, .01), .100, -.070, -3.5)], .100, ac, .012, .012)
    sagomato([rett(.110, .150, .01)], .110, ac, .012, .012, 1.370, -.190)
    a = raccorda([(-1.40, .0), (-1.36, .42), (-1.10, .50), (1.20, .34), (1.46, .18), (1.44, -.10), (-1.40, .02)], .07)[:-1]
    z = pannello(verso_su(a), ro, .130, .014, smusso=.045)
    borchia(-1.22, .10, z - .006, .050, ac)
    piatta("OFFICE", ARCHIVO, -.060, .230, z + .002, 1.60, .250, pittura("crema", .03))
    piatta("stampe · fototessere", JOSEFINO, .040, .035, z + .002, 1.50, .105, pittura("giallo", .03), peso=700)
    for x, y, g in ((.20, -.285, 0), (.60, -.28, 8)):
        tubo([(x - .09, y - .05, .060), (x - .09, y + .02, .060), (x + .09, y + .02, .060), (x + .09, y - .05, .060)], .009, ac, morbido=False)


@insegna("nardo_teddi_bimbi")
def f():
    """Abbigliamento: la tutina da orso, col cappuccio e le orecchie. Dentro ci sta un bimbo, e non vuole più uscire."""
    strada((3.2, 1.6))
    pe, ch = granuloso((.56, .36, .20), (.42, .25, .12), 80, .009, .98), granuloso((.92, .80, .62), (.82, .68, .48), 80, .007, .98)
    cx = -.960
    for s in (-1, 1):
        sagomato([cerchio(.130, 40)], .070, pe, .012, .030, cx + s * .235, .640)
        sagomato([cerchio(.075, 30)], .010, ch, .080, .003, cx + s * .235, .635)
        sagomato([spostata(rett(.200, .560, .09), cx + s * .420, -.020, s * 38)], .070, pe, .012, .030)
        sagomato([spostata(rett(.220, .440, .09), cx + s * .170, -.520, s * 10)], .070, pe, .014, .030)
        sagomato([ovale(.110, .060, 30)], .080, ch, .016, .020, cx + s * .215, -.710)
        borchia(cx + s * .570, -.220, .060, .060, ch)
    sagomato([rett(.620, .800, .24)], .100, pe, .016, .045, cx, -.110)
    sagomato([ovale(.310, .270, 60)], .120, pe, .018, .050, cx, .440)
    sagomato([ovale(.215, .180, 60)], .006, liscio(tinta("#2a1710"), .95, 0, 0), .136, .001, cx, .410)
    sagomato([ovale(.205, .250, 60)], .010, ch, .114, .004, cx, -.160)
    for y in (.02, -.13, -.28):
        borchia(cx, y, .126, .028, liscio(col("carminio"), .2, .8, 0))
    scritta("Teddi", PAYTONE, .580, .400, .012, 1.36, .370, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("Bimbi", PAYTONE, .580, .0, .012, 1.36, .360, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("moda · accessori", JOSEFINO, .580, -.440, 1.60, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_mari_passione_in_fornelli")
def f():
    """Ristorante: la cucina a gas vista dall'alto, coi fuochi accesi. La passione è quella grande, in basso a sinistra."""
    strada((3.2, 1.6))
    ac = metallo("alluminio", .22, .1, .25)
    z = pannello(rett(2.94, 1.52, .08), ac, .060, .012, smusso=.014)
    ne = liscio((.03, .03, .035), .5, .4, .03)
    fi = acceso((.15, .42, 1.), 1.5)
    for x, y, q in ((-1.06, .400, .200), (-1.06, -.300, .280), (1.06, .400, .220), (1.06, -.300, .240)):
        for k in range(18):
            g = 20 * k
            t = math.radians(g)
            sagomato([goccia(x + q * .62 * math.cos(t), y + q * .62 * math.sin(t), q * .36, q * .17, g)], .010, fi, z + .010, .002)
        sagomato([cerchio(q * .64, 50)], .030, ne, z, .010, x, y)
        sagomato([cerchio(q * .40, 50)], .012, metallo("ottone", .25), z + .030, .004, x, y)
        for g in (0, 90):
            for s in (-1, 1):
                t = math.radians(g)
                sagomato([rett(q * .80, .026, .006)], .024, ne, z + .034, .006, x + s * q * .95 * math.cos(t), y + s * q * .95 * math.sin(t), g)
    piatta("Mari", LOBSTER, 0, .470, z + .001, .90, .310, pittura("blu", .03))
    piatta("PASSIONE", ANTON, 0, .150, z + .001, 1.24, .250, pittura("carminio", .03))
    piatta("ai fornelli", LOBSTER, 0, -.140, z + .001, 1.10, .250, pittura("blu", .03))
    piatta("cucina salentina", JOSEFINO, 0, -.390, z + .001, 1.20, .130, pittura("nero", .03), peso=700)
    for k in range(4):
        x = -.420 + .280 * k
        sagomato([cerchio(.066, 30)], .050, ne, z, .016, x, -.610)
        sagomato([spostata(rett(.014, .060, .003), x, -.590, 0)], .002, pittura("bianco", .02), z + .050, .0003)


@insegna("nardo_high_visiun")
def f():
    """Ottica: la mongolfiera, e nella cesta ci sono gli occhiali. Da lassù si vede tutto, tranne dove si atterra."""
    strada((3.2, 1.6))
    cx, cy = -.980, .210
    C = ("carminio", "crema", "petrolio", "crema", "carminio")
    e = [(cx + .500 * math.sin(t) * (1 if t < 2.0 else max(.25, 1 - .62 * (t - 2.0))), cy + .520 * math.cos(t) - (.0 if t < 2.0 else .12 * (t - 2.0))) for t in [math.pi * k / 40 for k in range(41)]]
    def fascia_(a, b):
        p = [(cx + (x - cx) * a, y) for x, y in e]
        q = [(cx + (x - cx) * b, y) for x, y in e]
        return verso_su(p + q[::-1])
    for k in range(5):
        a, b = -1 + .4 * k, -1 + .4 * (k + 1)
        sagomato([fascia_(a, b)], .070 + .030 * (1 - abs(k - 2) / 2), liscio(col(C[k]), .5, .4, .03), .014, .012)
    for s in (-1, 1):
        tubo([(cx + s * .110, -.400, .060), (cx + s * .120, -.560, .060)], .008, corda_((.5, .4, .26)), morbido=False)
    pannello(rett(.300, .180, .03), vero("oak_veneer_01", .3, luce=.8), .080, .014, x=cx, y=-.650, smusso=.016)
    ne = liscio(col("nero"), .15, .9, .01)
    for s in (-1, 1):
        sagomato([cerchio(.062, 30), cerchio(.044, 30)[::-1]], .020, ne, .096, .006, cx + s * .080, -.560)
        sagomato([cerchio(.046, 30)], .004, liscio(tinta("#bfe6f2"), .03, 1., 0), .100, .001, cx + s * .080, -.560)
    tubo([(cx - .02, -.55, .108), (cx, -.54, .110), (cx + .02, -.55, .108)], .008, ne)
    nu = liscio(tinta("#f4f7fa"), .8, .2, .01)
    for x, y in ((-.28, .62), (1.24, .64)):
        sagomato([verso_su(curva([(x - .20, y - .06), (x - .14, y + .05), (x - .02, y + .10), (x + .10, y + .06), (x + .20, y - .05), (x, y - .08)], True, 6))], .030, nu, .012, .012)
    scritta("High", RIGHTEOUS, .480, .400, .012, 1.00, .340, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.006)
    scritta("Vision", RIGHTEOUS, .480, .010, .012, 1.50, .350, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.006)
    sul_muro("occhiali · lenti", JOSEFINO, .480, -.420, 1.60, .200, pittura("carminio", .05), peso=700)


@insegna("nardo_under_gold")
def f():
    """Gioielleria: il cercametalli che ha trovato l'anello sotto la sabbia. È di un signore che quel giorno disse solo "l'ho perso"."""
    strada((3.2, 1.6))
    sa = granuloso((.93, .80, .54), (.84, .69, .42), 60, .010, .95)
    z = pannello(verso_su(curva([(-1.46, -.16), (-.9, -.10), (-.2, -.15), (.5, -.08), (1.1, -.13), (1.46, -.10)], False, 8) + [(1.46, -.75), (-1.46, -.75)]), sa, .060, .012, smusso=.012)
    ne = liscio((.07, .07, .075), .4, .6, .03)
    sagomato([ovale(.430, .090, 60), ovale(.300, .040, 60)[::-1]], .060, ne, .080, .016, -.900, .010)
    tubo([(-.900, .05, .110), (-.30, .34, .090), (.50, .56, .070), (1.20, .72, .060)], .030, metallo("alluminio", .12), morbido=False)
    sagomato([spostata(rett(.300, .170, .03), .560, .500, 17)], .090, liscio(col("giallo"), .3, .6, .03), .070, .016)
    sagomato([spostata(rett(.150, .080, .01), .550, .510, 17)], .004, acceso((.3, 1., .4), .8), .160, .001)
    sagomato([spostata(rett(.300, .080, .04), 1.220, .700, 17)], .070, ne, .040, .020)
    for k in range(3):
        tubo([(-.900 + (.10 + .09 * k) * math.cos(t), -.09 + (.07 + .07 * k) * math.sin(t), z + .004) for t in [math.radians(215 + 11 * j) for j in range(11)]], .009, liscio(col("carminio"), .4, .5, 0))
    oro = metallo("oro", .08)
    sagomato([cerchio(.120, 50), cerchio(.090, 50)[::-1]], .040, oro, z, .012, -.900, -.520)
    sagomato([poligono(8, .060, 22.5)], .050, liscio(tinta("#d5f2ff"), .02, 1., 0), z + .004, .020, -.900, -.380)
    piatta("Under Gold", RIGHTEOUS, .380, -.330, z + .002, 1.90, .300, pittura("bordeaux", .04))
    piatta("gioielli · orologi", JOSEFINO, .380, -.600, z + .002, 1.50, .150, pittura("bosco", .04), peso=700)
    sul_muro("bip! bip!", CAVEAT, -.980, .420, .80, .260, pittura("carminio", .05), peso=700, gradi=10)


@insegna("nardo_giuro_store")
def f():
    """Tessuti: la mano dietro la schiena, con le dita incrociate. È tutto puro lino, giuro."""
    strada((3.2, 1.6))
    pe = liscio(tinta("#eec09a"), .55, .35, .02)
    cx, cy = -1.000, -.02
    for x0, y0, x1, y1, zz in ((-.120, .0, .100, .640, .060), (.090, .0, -.090, .600, .110)):
        g = math.degrees(math.atan2(y1 - y0, x1 - x0)) - 90
        l = math.dist((x0, y0), (x1, y1))
        pannello(spostata(rett(.165, l + .10, .080), cx + (x0 + x1) / 2, cy + (y0 + y1) / 2, g), pe, .070, zz - .03, smusso=.034)
        u = spostata(rett(.085, .100, .035), cx + x1 + .0, cy + y1 - .02, g)
        sagomato([u], .006, liscio(tinta("#f8dccb"), .25, .7, 0), zz + .038, .002)
    sagomato([rett(.460, .480, .14)], .100, pe, .020, .045, cx, cy - .180)
    for k in range(2):
        pannello(spostata(rett(.150, .260, .070), cx + .090 + .130 * k, cy - .060 - .02 * k, -6), pe, .060, .110, smusso=.030)
    pannello(spostata(rett(.150, .360, .070), cx - .060, cy - .170, 62), pe, .070, .130, smusso=.032)
    st = stoffa("blu", .05, .03)
    pannello(rett(.560, .260, .03), st, .130, .012, x=cx, y=-.620, smusso=.020)
    for y in (-.66,):
        borchia(cx + .18, y, .142, .030, metallo("oro", .15))
    scritta("Giuro", LOBSTER, .480, .330, .012, 1.40, .470, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("STORE", ARCHIVO, .480, -.100, .012, 1.20, .220, liscio(col("notte"), .2, .7, .04), d=.036, smusso=.004)
    sul_muro("stoffe · tende · corredi", JOSEFINO, .480, -.490, 1.90, .165, pittura("bordeaux", .05), peso=700)


@insegna("nardo_vie_traverse")
def f():
    """Parrucchiere: due trecce che si incrociano come due strade. La precedenza ce l'ha chi ha l'appuntamento."""
    strada((3.2, 1.6))
    def treccia(x0, y0, x1, y1, ms, zz, n):
        g = math.atan2(y1 - y0, x1 - x0)
        l = math.dist((x0, y0), (x1, y1))
        for k in range(n):
            t = (k + .5) / n
            s = 1 if k % 2 else -1
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            x, y = x - s * .050 * math.sin(g), y + s * .050 * math.cos(g)
            sagomato([spostata(ovale(l / n * 1.15, .085, 30), x, y, math.degrees(g) - s * 34)], .070, ms[k % 2], zz + .003 * (k % 3), .036)
    bi, mo = [liscio(tinta(c), .35, .6, .02) for c in ("#e8b84a", "#d9a236")], [liscio(tinta(c), .35, .6, .02) for c in ("#6b3317", "#562811")]
    treccia(-1.34, -.60, 1.34, .60, bi, .012, 26)
    treccia(-1.34, .60, 1.34, -.60, mo, .070, 26)
    for x, y, c, m in ((1.36, .62, "carminio", bi), (1.36, -.62, "petrolio", mo), (-1.36, .62, "petrolio", mo), (-1.36, -.62, "carminio", bi)):
        borchia(x, y, .070, .080, liscio(col(c), .2, .8, .01))
    z = pannello(rett(2.00, .720, .06), liscio(col("blu"), .3, .6, .04), .030, .160, smusso=.008)
    sagomato([largo_(rett(2.00, .720, .06), -.028), largo_(rett(2.00, .720, .06), -.044)[::-1]], .001, pittura("bianco", .04), z, .0002)
    piatta("VIE TRAVERSE", OVERPASS, 0, .090, z + .001, 1.74, .230, pittura("bianco", .03), peso=800)
    piatta("taglio · colore · piega", JOSEFINO, 0, -.190, z + .001, 1.60, .130, pittura("giallo", .03), peso=700)


@insegna("nardo_signor_focaccia")
def f():
    """Panificio: la focaccia in abito da sera: papillon, e i pomodorini per bottoni. Si mangia in piedi, però con garbo."""
    strada((3.2, 1.6))
    cr = granuloso((.92, .70, .38), (.76, .50, .20), 12, .016, .75)
    a = verso_su(curva([(-1.44, -.60), (-1.47, 0), (-1.42, .58), (-.80, .68), (0, .64), (.80, .70), (1.42, .60), (1.47, .0), (1.43, -.62), (.70, -.70), (-.1, -.66), (-.80, -.72)], True, 9))
    z = pannello(a, cr, .100, .012, smusso=.045)
    r = random.Random(2)
    for k in range(20):
        x, y = r.uniform(-1.3, 1.3), r.choice((-1, 1)) * r.uniform(.44, .58)
        if abs(x) > .36 or y < 0:
            sagomato([ovale(.044, .034, 20)], .002, liscio(tinta("#c98d3a"), .15, .9, 0), z - .003, .0006, x, y)
    ne = liscio((.03, .03, .035), .25, .7, .02)
    for s in (-1, 1):
        pannello(verso_su(raccorda([(s * .02, .50), (s * .36, .70), (s * .40, .52), (s * .36, .32), (s * .02, .46)], .03)[:-1]), ne, .050, z - .006, smusso=.018)
    pannello(rett(.130, .150, .04), ne, .066, z - .006, y=.490, smusso=.022)
    for x in (-1.20, 1.20):
        for y in (.20, -.10, -.40):
            borchia(x, y, z - .006, .070, liscio(col("carminio"), .1, .9, .01))
    piatta("Signor", LOBSTER, 0, .150, z + .002, .94, .270, pittura("bordeaux", .03))
    piatta("Focaccia", LOBSTER, 0, -.180, z + .002, 1.70, .380, pittura("bordeaux", .03))
    piatta("pane · friselle · pizzi", JOSEFINO, 0, -.510, z + .002, 1.50, .140, pittura("bosco", .03), peso=700)


@insegna("nardo_mi_ma")
def f():
    """Gelateria: la coppetta a due gusti: MI a limone e MA a gelsi. Insieme è anche quello che risponde la nonna: "mi... ma!"."""
    strada((3.2, 1.6))
    for s, t, c, k in ((-1, "MI.", "#f7e27a", "bosco"), (1, "MA.", "#7a2650", "crema")):
        x = s * .560
        p = [(x + (.560 + .006 * math.sin(7 * q)) * math.cos(q), .190 + (.520 + .006 * math.cos(6 * q)) * math.sin(q)) for q in [2 * math.pi * j / 90 for j in range(90)]]
        zz = pannello(verso_su(p), granuloso(tinta(c), tuple(v * .85 for v in tinta(c)), 40, .008, .6), .150, .012 if s < 0 else .030, smusso=.080)
        piatta(t, TITAN, x, .290, zz + .002, .80, .380, pittura(k, .02))
    for x, c in ((-1.24, "fucsia"), (-1.16, "verde")):
        sagomato([spostata(rett(.060, 1.0, .028), x + .02, .20, 14)], .020, liscio(col(c), .3, .6, .02), .010, .006)
        sagomato([spostata(rett(.110, .260, .050), x - .09, .64, 14)], .024, liscio(col(c), .3, .6, .02), .010, .008)
    a = verso_su(raccorda([(-1.24, -.10), (1.24, -.10), (.94, -.74), (-.94, -.74), (-1.24, -.10)], .05)[:-1])
    z = pannello(a, liscio(col("carminio"), .4, .5, .03), .180, .016, smusso=.024)
    for k in range(12):
        x = -1.10 + .20 * k
        ritaglia([verso_su([(x - .045, -.08), (x + .045, -.08), (x * .77 + .034, -.76), (x * .77 - .034, -.76)])], a, pittura("crema", .03), z, .0006, -.030)
    zt = pannello(rett(1.60, .330, .06), liscio(col("crema"), .4, .5, .03), .010, z, y=-.420, smusso=.003)
    piatta("granite · gelati", JOSEFINO, 0, -.420, zt + .001, 1.36, .180, pittura("carminio", .03), peso=700)


@insegna("nardo_da_carletto")
def f():
    """Pizzeria: la bustina di carta del pizzaiolo, piegata dal giornale di ieri. Carletto la cambia ogni giorno, la ricetta mai."""
    strada((3.2, 1.0))
    ca = liscio(tinta("#f5f1e4"), .85, .1, .05)
    a = raccorda([(-1.40, -.06), (-.70, .40), (.0, .46), (.70, .40), (1.40, -.06), (-1.40, -.06)], .05)[:-1]
    z1 = pannello(verso_su(a), ca, .060, .012, smusso=.014)
    ne = pittura("ardesia", .15)
    for k in range(7):
        y = .33 - .050 * k
        w = 2 * (.66 + .70 * (.40 - y) / .46) - .24
        for s in (-1, 1):
            n = 2 + k // 2
            for j in range(n):
                sagomato([rett(w / n * .84, .014, .002)], .0006, ne, z1, .0002, s * (.02 + w / n * (j + .5)) * .98, y)
    sagomato([rett(.008, .50, .002)], .001, ne, z1, .0002, 0, .19)
    b = raccorda([(-1.47, .04), (1.47, .04), (1.36, -.46), (-1.36, -.46), (-1.47, .04)], .04)[:-1]
    z = pannello(verso_su(b), ca, .110, .012, smusso=.018)
    piatta("Da Carletto", LILITA, 0, -.125, z + .002, 1.90, .270, pittura("carminio", .04))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.360, z + .002, 1.90, .115, pittura("bosco", .04), peso=700)


@insegna("nardo_mangia_fuggi")
def f():
    """Paninoteca: il panino col razzo sotto, già partito. Il conto è rimasto sul tavolo, il cliente forse no."""
    strada((3.2, 1.1))
    pa = granuloso((.86, .58, .26), (.72, .42, .14), 14, .010, .6)
    so = verso_su(curva([(-.66, .10), (-.72, .30), (-.40, .48), (.30, .50), (.90, .42), (1.30, .24), (1.46, .08), (.4, .06)], True, 8))
    gi = verso_su(curva([(-.70, -.16), (.4, -.14), (1.40, -.10), (1.16, -.34), (.60, -.45), (-.20, -.46), (-.64, -.38)], True, 8))
    pannello(gi, pa, .120, .012, smusso=.045)
    sagomato([rett(2.04, .080, .03)], .130, liscio(col("carminio"), .2, .8, .02), .014, .016, .340, .020)
    sagomato([rett(2.00, .060, .02)], .136, liscio(col("giallo"), .2, .8, .02), .014, .014, .330, -.045)
    for k in range(9):
        sagomato([ovale(.160, .060, 24)], .140, liscio(col("verde"), .4, .5, .02), .014, .020, -.58 + .225 * k, -.110 - .012 * (k % 2))
    z = pannello(so, pa, .150, .012, smusso=.055)
    r = random.Random(1)
    for c, l, w in (("carminio", 1.0, .40), ("arancio", .76, .28), ("giallo", .50, .16)):
        p = [(-.66, w / 2 + .04), (-.66 - l * .5, w / 2 + .06), (-.66 - l * .36, w / 4), (-.66 - l * .82, w / 6 + .02), (-.66 - l * .6, 0), (-.66 - l * .82, -w / 5), (-.66 - l * .34, -w / 4), (-.66 - l * .5, -w / 2 - .06), (-.66, -w / 2 - .04)]
        sagomato([verso_su(p)], .030, liscio(col(c), .3, .6, 0), {"carminio": .030, "arancio": .064, "giallo": .098}[c], .008)
    piatta("Mangia & Fuggi", RACING, .300, .270, z + .002, 1.64, .250, pittura("bordeaux", .03))
    sul_muro("hamburger", JOSEFINO, -1.060, .420, .76, .140, pittura("bosco", .05), peso=700)
    sul_muro("panini", JOSEFINO, -1.100, -.420, .60, .160, pittura("bosco", .05), peso=700)


@insegna("nardo_da_pierpesce")
def f():
    """Pescheria: la chiave del paradiso, e l'impugnatura è un pesce. San Pietro, prima, faceva il pescatore."""
    strada((3.2, 1.1))
    oro = metallo("ottone", .14, .2, .2)
    a = verso_su(curva([(-1.28, .06), (-1.04, .32), (-.50, .45), (.10, .40), (.50, .22), (.78, .10), (.78, -.10), (.50, -.22), (.10, -.40), (-.50, -.45), (-1.04, -.32), (-1.28, -.06)], True, 9))
    z = pannello(a, liscio(tinta("#4f8fb0"), .10, .95, .03), .130, .012, smusso=.055)
    sagomato([largo_(a, .035), largo_(a, -.012)[::-1]], .060, oro, .040, .016)
    sagomato([rett(.860, .110, .03)], .100, oro, .024, .030, 1.040, 0)
    for x, h in ((1.30, .30), (1.42, .24), (1.18, .20)):
        sagomato([rett(.070, h, .008)], .080, oro, .032, .008, x, -.05 - h / 2)
    sagomato([rett(.060, .200, .02)], .120, oro, .020, .016, .800, 0)
    for s in (-1, 1):
        sagomato([goccia(-1.24, s * .02, .26, .150, 180 - s * 42)], .050, liscio(tinta("#37718f"), .15, .9, .02), .030 + .004 * s, .014)
    tubo([(.40, .22, z - .030), (.30, .08, z - .004), (.30, -.08, z - .004), (.40, -.22, z - .030)], .012, liscio(tinta("#2c5f7a"), .3, .6, 0))
    borchia(.470, .060, z - .008, .046, liscio((.02, .02, .02), .05, 1., 0))
    piatta("da PierPesce", LOBSTER, -.440, .070, z + .002, 1.34, .290, pittura("crema", .03))
    piatta("pesce fresco", JOSEFINO, -.440, -.190, z + .002, .96, .140, pittura("giallo", .03), peso=700)


costruisci_tutte()
