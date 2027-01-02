"""Le insegne di Nardò, terza parte (ottantottesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_3_0_concetto")
def f():
    """Ristorante: la cloche d'argento che prende il wifi. Il piatto 3.0 è sotto, e si sta ancora scaricando."""
    strada((3.2, 1.6))
    ac, bl = metallo("alluminio", .10, .1, .1), liscio(col("petrolio"), .2, .8, .02)
    for k, q in enumerate((.17, .28, .39)):
        tubo([(q * math.cos(t), .36 + q * math.sin(t), .050) for t in [math.radians(48 + 7 * j) for j in range(13)]], .026, bl)
    a = [(1.20 * math.cos(t), -.400 + .760 * math.sin(t)) for t in [math.pi * k / 60 for k in range(61)]]
    z = pannello(verso_su(a), ac, .130, .012, smusso=.060)
    sagomato([cerchio(.075, 40)], .130, ac, .020, .050, 0, .400)
    sagomato([rett(2.56, .090, .040)], .150, ac, .012, .030, 0, -.400)
    pannello(ovale(1.46, .075, 90), liscio(col("bianco"), .1, .9, .02), .100, .010, y=-.505, smusso=.020)
    piatta("3.0", ALFA, 0, .110, z + .002, .70, .230, pittura("carminio", .03))
    piatta("CONCETTO", AUDIO, 0, -.170, z + .002, 1.80, .250, pittura("notte", .03))
    sul_muro("cucina salentina", JOSEFINO, 0, -.680, 1.70, .150, pittura("bordeaux", .05), peso=700)


@insegna("nardo_da_mattia")
def f():
    """Bar: la tapparella alzata a metà, e il sole che si infila sotto. Mattia apre alle cinque, e si vede dalla faccia."""
    strada((3.2, 1.6))
    sagomato([rett(2.90, 1.50, .02)], .020, liscio(tinta("#f9c978"), .7, .2, .02), .012, .004)
    for k in range(13):
        g = math.radians(6 + 14 * k)
        sagomato([verso_su([(.42 * math.cos(g - .05), -.70 + .42 * math.sin(g - .05)), (.66 * math.cos(g) * 1.6, -.70 + .52 * math.sin(g)), (.42 * math.cos(g + .05), -.70 + .42 * math.sin(g + .05))])], .010, liscio(col("arancio"), .4, .5, 0), .032, .002)
    sagomato([verso_su([(.38 * math.cos(t), -.72 + .38 * math.sin(t)) for t in [math.pi * k / 40 for k in range(41)]])], .020, liscio(col("limone"), .2, .7, 0), .046, .008)
    le = vero("dark_wood", .7, luce=1.3)
    for s in (-1, 1):
        pannello(rett(.120, 1.52, .01), le, .130, .012, x=s * 1.410, smusso=.010)
    pannello(rett(2.94, .110, .01), le, .130, .014, y=-.710, smusso=.010)
    ve = liscio(tinta("#2f6b4a"), .5, .5, .05)
    for k in range(9):
        sagomato([rett(2.70, .108, .024)], .060 , ve, .050, .020, 0, .690 - .112 * k)
    sagomato([rett(2.70, .050, .01)], .070, metallo("alluminio", .3), .050, .010, 0, -.290)
    sagomato([rett(.060, .220, .01)], .006, liscio(col("crema"), .8, .1, .05), .118, .002, 1.14, -.380)
    piatta("DA MATTIA", TITAN, 0, .380, .112, 2.10, .360, pittura("crema", .04))
    piatta("caffè leccese · rustici", JOSEFINO, 0, .0, .112, 1.90, .170, pittura("giallo", .04), peso=700)


@insegna("nardo_la_dispensa_dei_raccomantati")
def f():
    """Ristorante: la raccomandata con ricevuta di ritorno. Il tavolo c'è, però mi manda il cugino del postino."""
    strada((3.2, 1.6))
    sagomato([spostata(rett(2.86, 1.42, .02), .0, 0, -1.2)], .010, liscio(tinta("#c9bfa6"), .8, .1, .05), .010, .003)
    z = pannello(rett(2.86, 1.42, .02), liscio(tinta("#f6efdc"), .8, .1, .06), .018, .022, smusso=.003)
    vr = pittura("verde", .05)
    for k in range(20):
        for y in (.680, -.680):
            sagomato([verso_su([(-1.42 + .144 * k, y - .024), (-1.35 + .144 * k, y - .024), (-1.32 + .144 * k, y + .024), (-1.39 + .144 * k, y + .024)])], .001, vr if k % 2 else pittura("carminio", .05), z, .0002)
    zr = pannello(rett(.560, .380, .02), liscio(col("carminio"), .5, .4, .04), .004, z, x=-1.060, y=.400, smusso=.001)
    piatta("R", ALFA, -1.060, .440, zr + .0005, None, .200, pittura("crema", .03))
    piatta("n. 0001", OSWALD, -1.060, .270, zr + .0005, .40, .070, pittura("crema", .03), peso=700)
    r = random.Random(4)
    x = -1.33
    while x < -.80:
        w = r.choice((.006, .010, .016))
        sagomato([rett(w, .150, .001)], .001, pittura("nero", .03), z, .0002, x, .090)
        x += w + r.choice((.010, .016))
    piatta("La Dispensa dei", OLEO, .340, .440, z + .001, 1.80, .270, pittura("blu", .05))
    piatta("RACCOMANDATI", ANTON, .340, .130, z + .001, 2.00, .290, pittura("carminio", .05))
    piatta("cucina salentina", JOSEFINO, .340, -.180, z + .001, 1.50, .170, pittura("notte", .05), peso=700)
    sagomato([rett(2.50, .008, .001)], .001, pittura("ardesia", .1), z, .0002, 0, -.340)
    piatta("mi manda il cugino del postino", CAVEAT, .0, -.480, z + .001, 2.10, .170, pittura("blu", .05), peso=700, grasso=.003)


@insegna("nardo_oliviero")
def f():
    """Bar: l'oliva tonda col peperone dentro, tre metri, infilzata dallo stecchino. Il resto del cocktail è intorno: voi."""
    strada((3.2, 1.5))
    tubo([(-1.48, -.22, .100), (1.47, .22, .100)], .022, vero("oak_veneer_01", .4, luce=1.3), morbido=False)
    borchia(1.43, .208, .100, .060, liscio(col("carminio"), .1, .9, .02))
    a = ovale(1.16, .640, 110)
    z = pannello(a, liscio(tinta("#8a9a3b"), .12, .92, .03), .150, .012, smusso=.080)
    sagomato([[(x + .930, y + .060) for x, y in ovale(.110, .210, 50)]], .020, liscio(tinta("#5d6a22"), .4, .5, .02), z - .030, .006)
    sagomato([[(x + .940, y + .060) for x, y in ovale(.080, .170, 50)]], .050, liscio(tinta("#d6412b"), .15, .85, .02), z - .030, .030)
    piatta("Oliviero", LOBSTER, -.100, .100, z + .002, 1.60, .440, pittura("crema", .03))
    piatta("cocktail · stuzzichini", JOSEFINO, -.060, -.300, z + .002, 1.40, .145, pittura("bordeaux", .03), peso=700)


@insegna("nardo_ali_e_i_40_kebab")
def f():
    """Kebab: la roccia che si apre a dire la parola giusta. Dentro non c'è il tesoro dei quaranta ladroni: se l'erano già mangiato."""
    strada((3.2, 1.6))
    ro = vero("sandstone_cracks", 1.4, luce=.85)
    sagomato([rett(2.60, 1.36, .05)], .020, acceso((1., .68, .20), 1.1), .010, .004)
    for s in (-1, 1):
        p = [(s * 1.47, -.74), (s * 1.47, .30), (s * 1.36, .56), (s * 1.18, .68), (s * 1.02, .74), (s * .96, .48), (s * 1.06, .22), (s * .98, -.04), (s * 1.08, -.30), (s * 1.00, -.52), (s * 1.04, -.74)]
        pannello(verso_su(raccorda(p + [p[0]], .05)[:-1]), ro, .150, .014, smusso=.030)
    t = [(-1.10, .74), (1.10, .74), (1.02, .60), (.40, .66), (-.30, .62), (-1.02, .66)]
    pannello(verso_su(t), ro, .140, .016, smusso=.012)
    z = .034
    piatta("Alì", LOBSTER, -.560, .340, z, .70, .420, pittura("carminio", .02))
    piatta("e i 40", LOBSTER, .340, .330, z, .90, .330, pittura("carminio", .02))
    piatta("KEBAB", CHANGO, 0, -.120, z, 1.66, .370, pittura("bordeaux", .02))
    piatta("piadine · patatine", JOSEFINO, 0, -.500, z, 1.60, .170, pittura("bordeaux", .02), peso=700)


@insegna("nardo_arancione")
def f():
    """Gelateria: il semaforo coi gusti al posto delle luci, fermo sull'arancione da luglio. Il vigile dice che va bene così."""
    strada((3.2, 1.6))
    z = pannello(rett(2.90, 1.02, .30), liscio((.07, .085, .08), .3, .7, .04), .110, .012, y=.240, smusso=.030)
    C = (("#b23a55", .6), ("#ff9a1f", 1.), ("#7fbf86", .6))
    for k, x in enumerate((-.960, 0, .960)):
        q = .370 if k != 1 else .420
        sagomato([[(a + x, b + .240) for a, b in cerchio(q + .030, 60)], [(a + x, b + .240) for a, b in cerchio(q - .010, 60)][::-1]], .060, liscio((.04, .05, .045), .3, .7, .03), z - .002, .012)
        m = liscio(tinta(C[k][0]), .45, .5, .02) if k != 1 else liscio(tinta("#ff9a1f"), .3, .6, 0)
        sagomato([verso_su(curva([(x + (q * .90 + .012 * math.sin(3 * t)) * math.cos(t), .240 + (q * .90 + .012 * math.cos(4 * t)) * math.sin(t)) for t in [2 * math.pi * j / 16 for j in range(16)]], True, 4))], .090, m, z - .002, .070)
    for x, c in ((-.960, "#f6dfe5"), (.960, "#eaf6ea")):
        for k in range(6):
            g = math.radians(60 * k + 20)
            sagomato([rett(.060, .016, .007)], .006, liscio(tinta(c), .4, .5, 0), z + .086, .002, x + .17 * math.cos(g), .240 + .17 * math.sin(g), 40 * k)
    scritta("Arancione", LOBSTER, .0, -.440, .012, 2.10, .330, liscio(col("arancio"), .2, .7, .04), d=.038, smusso=.006)
    sul_muro("gelati", JOSEFINO, -1.200, -.480, .50, .190, pittura("bordeaux", .05), peso=700)
    sul_muro("spumoni", JOSEFINO, 1.180, -.480, .54, .150, pittura("bordeaux", .05), peso=700)


@insegna("nardo_le_4_cugine")
def f():
    """Ristorante: le quattro matrioske, dalla più grande alla più piccola. Stanno una dentro l'altra, come le cugine a Natale."""
    strada((3.2, 1.6))
    C = (("carminio", "giallo"), ("petrolio", "rosa"), ("viola", "limone"), ("arancio", "azzurro"))
    x = -1.160
    pe, ca = liscio(tinta("#f2cda8"), .2, .8, .01), liscio(tinta("#4a2a17"), .3, .6, .01)
    for k, (c1, c2) in enumerate(C):
        q = (1.0, .84, .70, .57)[k]
        b = -.74
        p = curva([(-.300, .0), (-.335, .36), (-.250, .74), (-.255, 1.06), (-.150, 1.36), (0, 1.43), (.150, 1.36), (.255, 1.06), (.250, .74), (.335, .36), (.300, .0)], False, 8)
        P = lambda a: [(x + u * q, b + v * q) for u, v in a]
        z = pannello(verso_su(P(p)), liscio(col(c1), .12, .9, .03), .110, .012 + .002 * k, smusso=.040 * q)
        sagomato([P([(u, v + 1.10) for u, v in ovale(.175, .190, 50)])], .012, pe, z - .004, .003)
        sagomato([verso_su(P(curva([(-.175, 1.12), (-.13, 1.27), (0, 1.30), (.13, 1.27), (.175, 1.12), (.08, 1.22), (0, 1.235), (-.08, 1.22)], True, 5)))], .006, ca, z + .008, .002)
        for s in (-1, 1):
            sagomato([P([(u + s * .065, v + 1.10) for u, v in cerchio(.018, 16)])], .003, ca, z + .008, .0005)
            sagomato([P([(u + s * .100, v + 1.045) for u, v in cerchio(.030, 16)])], .002, liscio(tinta("#f09a8a"), .5, .4, 0), z + .008, .0005)
        sagomato([P([(u, v + 1.015) for u, v in ovale(.040, .016, 20)])], .003, liscio(col("carminio"), .2, .7, 0), z + .008, .0005)
        sagomato([P([(u, v + .46) for u, v in ovale(.200, .260, 50)])], .006, liscio(col("crema"), .2, .8, .02), z - .002, .002)
        for j in range(6):
            g = 60 * j
            sagomato([P([(u, v + .46) for u, v in goccia(.02 * math.cos(math.radians(g)), .02 * math.sin(math.radians(g)), .140, .080, g)])], .004, liscio(col(c2), .3, .6, .01), z + .004, .001)
        borchia(x, b + .46 * q, z + .006, .030 * q, liscio(col(c1), .2, .7, 0))
        x += (.560, .470, .385, 0)[k]
    scritta("Le 4", LOBSTER, .900, .440, .012, .90, .390, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    scritta("Cugine", LOBSTER, .900, .010, .012, 1.08, .380, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("cucina di casa", JOSEFINO, 1.000, -.420, .92, .140, pittura("bosco", .05), peso=700)


@insegna("nardo_moretto")
def f():
    """Ottica: il gelato sullo stecco, al cioccolato, e il morso ha due buchi tondi: ci si vede attraverso. Fa bene agli occhi, dicono."""
    strada((3.2, 1.2))
    ci, pa = liscio(tinta("#4a2412"), .10, .95, .02), liscio(tinta("#fff3d6"), .6, .3, .01)
    sagomato([rett(.520, .180, .085)], .050, vero("oak_veneer_01", .4, luce=1.3), .030, .010, 1.220, 0)
    c = [(1.02, .50), (-1.00, .50), (-1.30, .42), (-1.44, .18), (-1.47, 0), (-1.44, -.18), (-1.30, -.42), (-1.00, -.50), (1.02, -.50)]
    z = pannello(verso_su(raccorda(c + [c[0]], .05)[:-1]), ci, .130, .012, smusso=.045)
    for s in (-1, 1):
        x = -.800 + s * .320
        sagomato([[(x + a, b + .020) for a, b in ovale(.270, .255, 60)]], .006, pa, z - .002, .002)
        sagomato([[(x + a, b + .020) for a, b in ovale(.225, .210, 60)]], .006, liscio(tinta("#bfe3ec"), .03, 1., 0), z + .003, .001)
        sagomato([spostata(rett(.030, .220, .012), x - .06, .060, -35)], .001, pittura("bianco", .02), z + .0095, .0002)
    piatta("Moretto", LOBSTER, .440, .090, z + .002, 1.16, .340, pittura("crema", .03))
    piatta("occhiali · lenti", JOSEFINO, .440, -.240, z + .002, 1.06, .135, pittura("giallo", .03), peso=700)


@insegna("nardo_pesco_mo")
def f():
    """Ristorante: il retino col pesce ancora dentro, che sgocciola. Pesco mo', cucino mo': tu siediti, che arrivo."""
    strada((3.2, 1.6))
    le = vero("oak_veneer_01", .5, luce=1.1)
    tubo([(-.46, .36, .060), (1.47, .62, .070)], .034, le, morbido=False)
    sagomato([rett(.300, .100, .04)], .080, liscio(col("carminio"), .5, .4, .03), .030, .030, 1.300, .600, 7.5)
    al = metallo("alluminio", .12)
    cx, cy = -.930, .300
    tubo([(cx + .480 * math.cos(t), cy + .150 * math.sin(t), .090) for t in [2 * math.pi * k / 30 for k in range(30)]], .020, al, True)
    sa = curva([(cx - .48, cy), (cx - .42, -.34), (cx - .16, -.68), (cx + .16, -.68), (cx + .42, -.34), (cx + .48, cy)], False, 9)
    sagomato([verso_su(sa)], .010, liscio(tinta("#cfe0d8"), .7, .2, .02), .012, .002)
    ps = liscio(tinta("#5f8fa8"), .12, .92, .02)
    gx, gy, g = cx - .02, -.20, -62
    t = math.radians(g)
    Q = lambda a, b: (gx + a * math.cos(t) - b * math.sin(t), gy + a * math.sin(t) + b * math.cos(t))
    sagomato([verso_su(curva([Q(.40, 0), Q(.26, .13), Q(0, .17), Q(-.28, .07), Q(-.38, .05), Q(-.56, .19), Q(-.50, 0), Q(-.56, -.19), Q(-.38, -.05), Q(-.28, -.07), Q(0, -.17), Q(.26, -.13)], True, 6))], .060, ps, .030, .034)
    borchia(*Q(.25, .05), .088, .024, liscio((.02, .02, .02), .1, .9, 0))
    re = liscio(tinta("#2f6f5f"), .8, .1, 0)
    for k in range(9):
        u = -.44 + .11 * k
        for s in (-1, 1):
            p = [(cx + u + s * .075 * j, cy - .10 - .10 * j, .100) for j in range(11)]
            p = [(x, y, zz) for x, y, zz in p if nel_pieno(x, y, [sa])]
            if len(p) > 1:
                tubo(p, .006, re, morbido=False)
    tubo([(x, y, .100) for x, y in sa[::3]], .010, re)
    scritta("Pesco mo'", LOBSTER, .560, .110, .012, 1.76, .460, liscio(col("blu"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("cucina", JOSEFINO, .560, -.320, .90, .190, pittura("bordeaux", .05), peso=700)
    sul_muro("di mare", JOSEFINO, .560, -.570, .90, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_elisabella")
def f():
    """Parrucchiere: la gorgiera della regina Elisabetta, pieghettata a mano. Sopra ci va la testa, che la pettiniamo noi."""
    strada((3.2, 1.5))
    bi = [liscio(tinta(c), .7, .3, .02) for c in ("#fbf9f2", "#e3dfd4")]
    n = 42
    for j, (a, b) in enumerate(((1.46, .700), (1.30, .580))):
        for k in range(n):
            t0, t1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            t = (t0 + t1) / 2
            p = [(a * .60 * math.cos(t), b * .50 * math.sin(t)), (a * .94 * math.cos(t0), b * .92 * math.sin(t0)), (a * math.cos(t), b * math.sin(t)), (a * .94 * math.cos(t1), b * .92 * math.sin(t1))]
            sagomato([verso_su(p)], .060, bi[(k + j) % 2], .012 + .026 * j + .0006 * (k % 3), .016)
    oro = metallo("oro", .14)
    z = pannello(ovale(1.02, .400, 90), liscio(col("bordeaux"), .3, .6, .03), .100, .030, smusso=.020)
    for k in range(40):
        t = 2 * math.pi * k / 40
        borchia(.965 * math.cos(t), .350 * math.sin(t), z - .006, .020, liscio(tinta("#fff8ea"), .1, .9, 0))
    piatta("Elisabella", PLAYBALL, 0, .060, z + .002, 1.56, .360, pittura("giallo", .02), grasso=.005)
    piatta("taglio · colore · piega", JOSEFINO, 0, -.190, z + .002, 1.20, .110, pittura("crema", .02), peso=700)


@insegna("nardo_foglia")
def f():
    """Bar: la foglia, e il bruco che ci ha già fatto l'aperitivo. È alla terza, e canta."""
    strada((3.2, 1.6))
    ve, sc, ch = (liscio(tinta(c), .5, .45, .03) for c in ("#3f8a3a", "#2c6a2c", "#8cc06a"))
    a = curva([(-1.46, -.10), (-1.10, .28), (-.50, .58), (.20, .62), (.80, .40), (1.20, .10), (1.46, -.04), (1.16, -.34), (.60, -.60), (-.10, -.70), (-.80, -.56), (-1.24, -.32)], True, 9)
    bu = [[(x + q * (1 + .12 * math.sin(3 * t)) * math.cos(t), y + q * .9 * math.sin(t)) for t in [2 * math.pi * k / 30 for k in range(30)]] for x, y, q in ((.90, .10, .100), (1.10, -.14, .070), (-.96, -.34, .090), (-1.14, -.10, .055))]
    sagomato([verso_su(a)] + [b[::-1] for b in bu], .050, ve, .030, .020)
    for s in (-1, 1):
        for k in range(5):
            x = -.90 + .36 * k
            tubo([(x, s * .36, .081), (x + .14, s * .50, .079)], .008, ch, morbido=False)
    piatta("FOGLIA", CHANGO, -.120, .090, .084, 1.60, .330, pittura("crema", .03))
    piatta("aperitivi · musica", JOSEFINO, -.120, -.230, .084, 1.40, .150, pittura("giallo", .03), peso=700)
    br = [liscio(tinta(c), .25, .7, .02) for c in ("#f0c23a", "#e88a2a")]
    for k in range(7):
        x = .46 + .135 * k
        y = .58 + .07 * math.sin(k * 1.2) - .035 * k
        sagomato([cerchio(.100 if k < 6 else .125, 40)], .080, br[k % 2], .060 + .004 * k, .050, x, y + (.03 if k == 6 else 0))
    for s in (-1, 1):
        borchia(1.27 + s * .045, .395, .164, .020, liscio((.02, .02, .02), .1, .9, 0))
        tubo([(1.27 + s * .04, .47, .120), (1.27 + s * .09, .60, .120)], .008, liscio(col("marrone"), .5, .3, 0), morbido=False)
        borchia(1.27 + s * .09, .61, .120, .020, liscio(col("carminio"), .3, .6, 0))


@insegna("nardo_alchimista")
def f():
    """Estetica: la barra di piombo che sta diventando oro. È a metà: per l'altra metà servono altre tre sedute."""
    strada((3.2, 1.3))
    pi, oro = metallo("ferro", .5, .3, .5), metallo("oro", .10, .1, .1)
    def barra(x0, x1, m, zz):
        sagomato([verso_su([(x0, -.56), (x1, -.56), (x1, .56), (x0, .56)])], .060, m, .012, .020)
        sagomato([verso_su([(x0 + (.14 if x0 < -1 else 0), -.42), (x1 - (.14 if x1 > 1 else 0), -.42), (x1 - (.14 if x1 > 1 else 0), .42), (x0 + (.14 if x0 < -1 else 0), .42)])], .070, m, .068, .018)
    barra(-1.46, -.10, pi, 0)
    barra(-.12, 1.46, oro, 0)
    r = random.Random(11)
    z = .138
    for k in range(26):
        y = r.uniform(-.40, .40)
        sagomato([verso_su(curva([(-.10, y - .05), (-.10 - r.uniform(.10, .34), y), (-.10, y + .05)], False, 5))], .003, oro, z, .001) if k % 2 else borchia(r.uniform(-.56, -.20), y, z, r.uniform(.010, .026), oro)
    zl = pannello(rett(2.30, .600, .06), liscio(col("viola"), .2, .8, .03), .016, z + .004, smusso=.005)
    piatta("Alchimista", LOBSTER, 0, .090, zl + .001, 1.86, .340, pittura("giallo", .02))
    piatta("bellezza · benessere", JOSEFINO, 0, -.200, zl + .001, 1.50, .130, pittura("crema", .02), peso=700)


@insegna("nardo_giesse")
def f():
    """Ottica: gli occhiali coi fondi di bottiglia, verdi, col numero del vetro. Ci si vede poco, ma si riconosce la vendemmia."""
    strada((3.2, 1.6))
    mo = liscio(tinta("#1d1a1c"), .12, .9, .02)
    for s, t in ((-1, "G"), (1, "S")):
        x, y = s * .760, .140
        sagomato([[(a + x, b + y) for a, b in cerchio(.600, 90)], [(a + x, b + y) for a, b in cerchio(.520, 90)][::-1]], .110, mo, .012, .024)
        for k, q in enumerate((.525, .420, .320)):
            sagomato([cerchio(q, 80)], .020, liscio(tinta(("#2f7a4a", "#3f9a5e", "#5cb87a")[k]), .03, 1., 0), .030 + .016 * k, .012, x, y)
        for k in range(36):
            g = math.radians(10 * k)
            borchia(x + .470 * math.cos(g), y + .470 * math.sin(g), .050, .018, liscio(tinta("#4fae6e"), .03, 1., 0))
        piatta(t, ALFA, x, y, .083, None, .420, pittura("crema", .03))
    tubo([(-.20, .22, .070), (0, .32, .080), (.20, .22, .070)], .040, mo)
    for s in (-1, 1):
        sagomato([rett(.170, .090, .02)], .090, mo, .012, .020, s * 1.400, .330)
    sul_muro("GIESSE", OSWALD, -.700, -.650, .90, .190, pittura("carminio", .05), peso=700)
    sul_muro("occhiali · lenti", JOSEFINO, .640, -.650, 1.40, .170, pittura("bosco", .05), peso=700)


@insegna("nardo_esseti")
def f():
    """Copisteria: il faldone dell'ufficio, coricato, col buco per il dito. Dentro ci sono le fotocopie delle fotocopie."""
    strada((3.2, 1.2))
    for k in range(7):
        sagomato([rett(.050, .96 - .02 * (k % 3), .004)], .100 - .006 * k, liscio(tinta(("#fffdf5", "#efe9d8")[k % 2]), .8, .1, .03), .012, .003, 1.24 + .034 * k, .01 * (k % 2))
    ma = granuloso((.16, .30, .52), (.09, .18, .36), 40, .008, .7)
    z = pannello(rett(2.70, 1.10, .02), ma, .120, .012, x=-.120, smusso=.014)
    an = [(x - 1.140, y) for x, y in cerchio(.140, 50)]
    sagomato([an], .004, liscio((.02, .02, .03), .9, 0, 0), z, .001)
    sagomato([[(x - 1.140, y) for x, y in cerchio(.165, 50)], [(x - 1.140, y) for x, y in cerchio(.132, 50)][::-1]], .014, metallo("alluminio", .1), z, .005)
    zt = pannello(rett(1.96, .780, .02), liscio(tinta("#fbf6e6"), .8, .1, .04), .006, z, x=.130, smusso=.001)
    sagomato([largo_(rett(1.96, .780, .02), -.030), largo_(rett(1.96, .780, .02), -.042)[::-1]], .001, pittura("carminio", .05), zt, .0002, .130, 0)
    piatta("ESSETÌ", RIGHTEOUS, .130, .110, zt + .001, 1.60, .330, pittura("notte", .04))
    piatta("stampe · fotocopie", JOSEFINO, .130, -.210, zt + .001, 1.50, .150, pittura("carminio", .04), peso=700)


@insegna("nardo_acromatica")
def f():
    """Ristorante: la zebra, vista così da vicino che sono solo strisce. Il sugo però è rosso, abbiate fede."""
    strada((3.2, 1.5))
    a = rett(2.92, 1.40, .24)
    z = pannello(a, liscio(tinta("#f4f1ea"), .8, .2, .03), .060, .012, smusso=.018)
    ne = pittura("nero", .03)
    for k in range(13):
        x0 = -1.62 + .262 * k
        q = [(x0 + .10 * math.sin(3.1 * v + k * .7) + .22 * v, v) for v in [-.72 + .072 * j for j in range(21)]]
        q2 = [(x + .070 + .050 * abs(math.sin(2.2 * v + k)), v) for x, v in q]
        ritaglia([verso_su(q + q2[::-1])], a, ne, z, .0006, -.010)
    zt = pannello(verso_su(curva([(-1.16, .0), (-1.06, .34), (-.5, .42), (.1, .38), (.6, .43), (1.10, .32), (1.18, -.02), (1.06, -.36), (.4, -.42), (-.2, -.38), (-.8, -.43), (-1.10, -.32)], True, 8)), liscio(tinta("#f4f1ea"), .7, .3, .02), .016, z, smusso=.005)
    piatta("ACROMATICA", RIGHTEOUS, 0, .110, zt + .001, 2.00, .290, ne)
    piatta("ciceri e tria · orecchiette", JOSEFINO, 0, -.190, zt + .001, 1.76, .145, pittura("carminio", .03), peso=700)


@insegna("nardo_buduar_1990")
def f():
    """Profumeria: la boccetta con la pompetta e il fiocco, del 1990. Una spruzzata, e mezza via sa di prima comunione."""
    strada((3.2, 1.6))
    oro = metallo("oro", .12)
    sagomato([rett(.300, .180, .04)], .100, oro, .020, .030, -.560, .560)
    sagomato([rett(.160, .090, .02)], .120, oro, .020, .020, -.770, .600)
    tubo([(-.42, .58, .070), (-.10, .70, .070), (.28, .66, .070), (.56, .48, .070)], .022, liscio(col("fucsia"), .7, .2, .02))
    pannello(ovale(.400, .250, 70), liscio(col("fucsia"), .6, .3, .02), .110, .016, x=.980, y=.440, smusso=.070)
    for k in range(9):
        t = -1 + .25 * k
        tubo([(.980 + .370 * t, .440 + .225 * math.sqrt(max(0, 1 - t * t)) * s * u, .128 + .006 * (1 - abs(t))) for s, u in ((1, 1), (1, .5), (1, 0), (-1, .5), (-1, 1))], .003, oro)
    for k in range(7):
        tubo([(1.34, .36 - .0 * k, .060), (1.36 + .012 * k, .20, .060), (1.28 + .030 * k, .02, .050)], .008, oro)
    a = raccorda([(-1.04, .46), (-.08, .46), (.50, .14), (1.30, -.02), (1.30, -.72), (-1.42, -.72), (-1.42, .04), (-1.04, .46)], .12)[:-1]
    z = pannello(verso_su(a), liscio(tinta("#c9a6dd"), .03, 1., 0), .140, .012, smusso=.045)
    piatta("Buduàr", LOBSTER, -.460, .020, z + .002, 1.44, .380, pittura("viola", .02))
    piatta("1990", MONOTON, .760, -.270, z + .002, .80, .230, pittura("viola", .02), grasso=.002)
    piatta("cosmesi · profumi", JOSEFINO, -.240, -.520, z + .002, 1.60, .150, pittura("bordeaux", .02), peso=700)


@insegna("nardo_polo_opposto")
def f():
    """Telefonia: la polo, ma al contrario: il colletto sta sotto. Il telefono è caduto dal taschino, e infatti qui li aggiustano."""
    strada((3.2, 1.6))
    st = granuloso((.10, .36, .62), (.06, .27, .50), 110, .004, .95)
    a = [(-.80, .72), (.80, .72), (.80, -.12), (1.06, .10), (1.44, -.20), (1.08, -.62), (.46, -.66), (.20, -.50), (-.20, -.50), (-.46, -.66), (-1.08, -.62), (-1.44, -.20), (-1.06, .10), (-.80, -.12)]
    z = pannello(verso_su(raccorda(a + [a[0]], .05)[:-1]), st, .060, .012, smusso=.020)
    bi = liscio(col("bianco"), .7, .3, .02)
    for s in (-1, 1):
        sagomato([verso_su([(s * .02, -.34), (s * .30, -.44), (s * .46, -.66), (s * .20, -.72), (s * .02, -.56)])], .016, bi, z, .005)
        sagomato([rett(.580, .050, .01)], .006, bi, z - .001, .002, s * 1.235, -.390, 49 * s)
    sagomato([rett(.120, .360, .01)], .006, bi, z - .001, .002, 0, -.300)
    for y in (-.20, -.33):
        borchia(0, y, z + .005, .022, liscio(col("carminio"), .2, .8, 0))
    piatta("POLO", ALFA, 0, .470, z + .001, 1.20, .280, pittura("crema", .03))
    piatta("OPPOSTO", ALFA, 0, .150, z + .001, 1.40, .250, pittura("giallo", .03))
    sagomato([rett(.250, .430, .03)], .030, liscio((.04, .04, .05), .1, .9, 0), .014, .010, -1.200, .420, 18)
    sagomato([rett(.210, .360, .01)], .002, acceso((.25, .65, 1.), .4), .0445, .0004, -1.200, .420, 18)
    sul_muro("smart", JOSEFINO, 1.160, .600, .50, .150, pittura("bordeaux", .05), peso=700)
    sul_muro("phone", JOSEFINO, 1.160, .430, .50, .150, pittura("bordeaux", .05), peso=700)
    sul_muro("ricariche", JOSEFINO, 1.160, .230, .52, .120, pittura("bosco", .05), peso=700)


@insegna("nardo_iogurteria")
def f():
    """Gelateria: il vasetto dello yogurt, col coperchio tirato su a metà. E il coperchio, si sa, si lecca per primo."""
    strada((3.2, 1.6))
    al = metallo("alluminio", .18, .05, .1)
    sagomato([verso_su(curva([(-1.20, .42), (-.90, .70), (-.30, .76), (.10, .62), (.04, .50), (-.50, .44)], True, 8))], .010, al, .100, .004)
    sagomato([verso_su(curva([(-1.24, .30), (-.60, .44), (.60, .44), (1.24, .30), (.60, .18), (-.60, .18)], True, 9))], .120, liscio(tinta("#fffaf0"), .3, .7, 0), .012, .030)
    for x, y, q in ((.50, .40, .090), (.74, .36, .075), (.30, .44, .070)):
        borchia(x, y, .110, q, liscio(tinta("#c7365f"), .15, .85, .01))
    tubo([(.98, .30, .130), (1.20, .58, .140), (1.34, .74, .130)], .030, al, morbido=False)
    a = raccorda([(-1.30, .30), (1.30, .30), (1.06, -.72), (-1.06, -.72), (-1.30, .30)], .07)[:-1]
    z = pannello(verso_su(a), liscio(col("bianco"), .15, .85, .02), .140, .020, smusso=.030)
    sagomato([rett(2.68, .070, .03)], .160, liscio(col("bianco"), .15, .85, .02), .016, .026, 0, .285)
    on = [(-1.14 + 2.28 * k / 40, -.40 + .050 * math.sin(k * .6)) for k in range(41)]
    ritaglia([verso_su(on + [(1.3, -.74), (-1.3, -.74)])], verso_su(a), pittura("fucsia", .03), z, .0006, -.030)
    piatta("Iogurteria", LILITA, 0, -.060, z + .002, 1.90, .370, pittura("fucsia", .02))
    piatta("gelato artigianale", JOSEFINO, 0, -.550, z + .002, 1.50, .145, pittura("crema", .02), peso=700)


@insegna("nardo_la_scialuppa")
def f():
    """Ristorante: la scialuppa arancione appesa alle gru. Prima le donne, i bambini, e chi ha prenotato."""
    strada((3.2, 1.6))
    bi = liscio(col("bianco"), .3, .6, .04)
    for s in (-1, 1):
        tubo([(s * 1.40, -.74, .060), (s * 1.40, .30, .060), (s * 1.34, .62, .060), (s * 1.10, .72, .060), (s * .90, .66, .060)], .040, bi)
        for d in (-.02, .02):
            tubo([(s * .90 + d, .64, .070), (s * .90 + d, .30, .080)], .008, corda_((.5, .42, .28)), morbido=False)
        sagomato([cerchio(.060, 30)], .060, metallo("ferro", .3), .050, .012, s * .90, .400)
    a = curva([(-1.24, .34), (-1.14, -.06), (-.86, -.40), (-.40, -.54), (.40, -.54), (.86, -.40), (1.14, -.06), (1.24, .34)], False, 9) + [(.9, .27), (-.9, .27)]
    z = pannello(verso_su(a), liscio(tinta("#f07a1c"), .2, .8, .04), .140, .014, smusso=.040)
    tubo([(-1.22, .33, .150), (-.90, .27, .160), (.90, .27, .160), (1.22, .33, .150)], .028, bi)
    for k in range(6):
        x = -.90 + .36 * k
        w = .16
        tubo([(x - w, .20, z + .004), (x - w * .6, .12, z + .012), (x, .09, z + .014), (x + w * .6, .12, z + .012), (x + w, .20, z + .004)], .011, liscio(col("crema"), .8, .1, .03))
    piatta("La Scialuppa", OLEO, 0, -.120, z + .002, 1.90, .290, pittura("crema", .03))
    piatta("cucina di casa", JOSEFINO, 0, -.400, z + .002, 1.10, .140, pittura("notte", .03), peso=700)


@insegna("nardo_via_lecce")
def f():
    """Bar: il guard-rail della via di Lecce, con l'ammaccatura. Quella curva la conoscono tutti, tranne uno."""
    strada((3.2, 1.3))
    zi = metallo("alluminio", .32, .3, .5)
    for x in (-1.08, 1.08):
        sagomato([rett(.160, 1.20, .01)], .050, zi, .012, .008, x, -.02)
    for y, h, d in ((.330, .150, .120), (.170, .190, .080), (-.010, .190, .060), (-.190, .190, .080), (-.350, .150, .120)):
        sagomato([rett(2.94, h, .05)], d, zi, .030, .034, 0, y)
    z = pannello(rett(2.30, .480, .03), liscio(col("blu"), .3, .6, .05), .014, .118, y=-.010, smusso=.003)
    sagomato([largo_(rett(2.30, .480, .03), -.022), largo_(rett(2.30, .480, .03), -.036)[::-1]], .001, pittura("bianco", .04), z, .0002, 0, -.010)
    piatta("VIA LECCE", OVERPASS, 0, .060, z + .001, 1.86, .250, pittura("bianco", .04), peso=800)
    piatta("caffè in ghiaccio · panini", JOSEFINO, 0, -.150, z + .001, 1.66, .115, pittura("giallo", .04), peso=700)
    for x in (-1.32, 1.32):
        sagomato([poligono(3, .100, 90)], .020, liscio(tinta("#e8452c"), .1, .9, 0), .140, .004, x, -.02)
    for x in (-1.08, 1.08):
        bullone(x, .330, .148, .034, zi)
        bullone(x, -.350, .148, .034, zi)


costruisci_tutte()
